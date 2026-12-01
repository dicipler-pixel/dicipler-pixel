#!/usr/bin/env python3
"""P3: exact q=59 distance lattices and crowding arrow fields.

The script is deliberately new-file-only. Use --output-dir with a fresh directory
for an independent rerun; no delivered file is overwritten.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import itertools
import json
import math
import shutil
from collections import Counter
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.ticker import MaxNLocator

PLATE_ID = "P3"
SLUG = "distance_lattice"
Q_FOCUS = 59  # panel selector, not plotted data
BASE = Path("results/run_orders_v1_1/SINGER_BOSE_HOLDOUT")
INPUT_RELS = {
    "rulers": BASE / "holdout_rulers.json",
    "pairs": BASE / "try3_lengths_spans.csv",
    "crowding": BASE / "try4_crowding_ledger.csv",
}
PNG_NAME = f"plate_{PLATE_ID}_{SLUG}.png"
MD_NAME = f"plate_{PLATE_ID}_{SLUG}.md"
DATA_NAME = f"plate_{PLATE_ID}_{SLUG}_plotdata.json"
INDEX_NAME = "INDEX.md"
MANIFEST_NAME = "MANIFEST_m3.sha256"


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def project_root() -> Path:
    """Find the source checkout without assuming the caller's cwd."""
    starts = [Path.cwd().resolve(), Path(__file__).resolve()]
    for start in starts:
        for p in (start, *start.parents):
            if all((p / rel).is_file() for rel in INPUT_RELS.values()):
                return p
    raise FileNotFoundError("Could not locate the project root containing all P3 inputs")


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def fmt_int(value: int) -> str:
    return f"{value:,}"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path(__file__).resolve().parent,
        help="fresh destination (default: directory containing this script)",
    )
    args = parser.parse_args()
    out = args.output_dir.resolve()
    out.mkdir(parents=True, exist_ok=True)

    root = project_root()
    paths = {key: root / rel for key, rel in INPUT_RELS.items()}
    input_shas = {key: sha256(path) for key, path in paths.items()}
    for key in ("rulers", "pairs", "crowding"):
        print(f"INPUT {key}: {paths[key]} SHA256 {input_shas[key]}")

    # Consume the raw sources only after their real hashes have been printed.
    rulers_json = json.loads(paths["rulers"].read_text(encoding="utf-8"))
    pair_rows = read_csv(paths["pairs"])
    ledger_rows = read_csv(paths["crowding"])

    selected: dict[str, dict] = {}
    for family_key in ("singer", "bose"):
        matches = [r for r in rulers_json[family_key] if int(r["q"]) == Q_FOCUS]
        if len(matches) != 1:
            raise ValueError(f"Expected one {family_key} q={Q_FOCUS} ruler, got {len(matches)}")
        selected[family_key] = matches[0]

    lattice_data: dict[str, dict] = {}
    for family_key, ruler in selected.items():
        family = ruler["family"]
        marks = [int(x) for x in ruler["marks"]]
        k = int(ruler["k"])
        D = int(ruler["D"])
        if k != len(marks) or D != marks[-1] - marks[0] or marks[0] != 0:
            raise ValueError(f"Inconsistent archived ruler metadata for {family}")

        rows = [r for r in pair_rows if r["family"] == family]
        actual = sorted(
            (int(r["i"]), int(r["j"]), int(r["length"]), int(r["span"]))
            for r in rows
        )
        expected = sorted(
            (i, j, marks[j] - marks[i], j - i)
            for i, j in itertools.combinations(range(k), 2)
        )
        if actual != expected:
            raise ValueError(f"Pair CSV does not reconstruct from the mark list for {family}")
        if any(int(r["q"]) != Q_FOCUS or int(r["k"]) != k for r in rows):
            raise ValueError(f"Pair CSV metadata mismatch for {family}")

        coordinate_multiplicity = Counter((length, span) for _, _, length, span in actual)
        length_multiplicity = Counter(length for _, _, length, _ in actual)
        if set(length_multiplicity.values()) != {1}:
            raise ValueError(f"{family} is not Golomb in the archived pair table")
        points = [
            {"length": length, "span": span, "multiplicity": mult}
            for (length, span), mult in sorted(coordinate_multiplicity.items())
        ]
        lattice_data[family_key] = {
            "family": family,
            "q": Q_FOCUS,
            "k": k,
            "D": D,
            "marks": marks,
            "pair_count": len(rows),
            "distinct_length_count": len(length_multiplicity),
            "length_multiplicities": sorted(length_multiplicity.values()),
            "points": points,
        }

    crowding_data: dict[str, dict] = {}
    for family_key, ruler in selected.items():
        family = ruler["family"]
        marks = lattice_data[family_key]["marks"]
        k = lattice_data[family_key]["k"]
        D = lattice_data[family_key]["D"]
        rows = [r for r in ledger_rows if r["family"] == family]
        expected_radii = {math.isqrt(k ** 3), D // k}
        radii = sorted({int(r["radius"]) for r in rows})
        if set(radii) != expected_radii:
            raise ValueError(f"Unexpected radius set for {family}: {radii}")
        by_radius: dict[str, list[dict[str, int]]] = {}
        for radius in radii:
            rr = [r for r in rows if int(r["radius"]) == radius]
            if [int(r["mark"]) for r in rr] != marks:
                raise ValueError(f"Crowding marks differ from ruler marks for {family}, r={radius}")
            clean: list[dict[str, int]] = []
            for r in rr:
                item = {
                    "mark": int(r["mark"]),
                    "L": int(r["L"]),
                    "Rt": int(r["Rt"]),
                    "imbalance": int(r["imbalance"]),
                    "count": int(r["count"]),
                }
                if item["Rt"] - item["L"] != item["imbalance"]:
                    raise ValueError(f"imbalance != Rt-L for {family}, r={radius}")
                if item["L"] + item["Rt"] != item["count"]:
                    raise ValueError(f"count != L+Rt for {family}, r={radius}")
                if int(r["q"]) != Q_FOCUS or int(r["k"]) != k or int(r["D"]) != D:
                    raise ValueError(f"Crowding metadata mismatch for {family}, r={radius}")
                clean.append(item)
            by_radius[str(radius)] = clean
        crowding_data[family_key] = {
            "family": family,
            "q": Q_FOCUS,
            "k": k,
            "D": D,
            "radii": by_radius,
        }

    total_pairs = sum(d["pair_count"] for d in lattice_data.values())
    total_ledger_rows = sum(
        len(rows) for d in crowding_data.values() for rows in d["radii"].values()
    )
    title = (
        f"Every q={Q_FOCUS} mark-pair distance occurs once; "
        "the crowding ledger gives exact left/right counts at every mark"
    )

    # Geometry only: point fields, ruler baselines/ticks, and directed arrows.
    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "font.size": 10,
        "axes.edgecolor": "black",
        "axes.labelcolor": "black",
        "axes.linewidth": 0.8,
        "xtick.color": "black",
        "ytick.color": "black",
        "figure.facecolor": "white",
        "axes.facecolor": "white",
        "savefig.facecolor": "white",
    })
    fig = plt.figure(figsize=(16, 10))
    gs = fig.add_gridspec(3, 4, height_ratios=[1.32, 1.0, 1.0])
    family_colors = {"singer": "#175b8c", "bose": "#8b3a62"}
    up_color = "#006d77"
    down_color = "#9b2226"
    lattice_axes = {}

    for col, family_key in enumerate(("singer", "bose")):
        d = lattice_data[family_key]
        ax = fig.add_subplot(gs[0, 2 * col:2 * col + 2])
        lattice_axes[family_key] = ax
        x = [p["length"] for p in d["points"]]
        y = [p["span"] for p in d["points"]]
        mult = [p["multiplicity"] for p in d["points"]]
        # Marker AREA is a fixed display scale times the exact multiplicity.
        areas = [14.0 * m for m in mult]
        ax.scatter(x, y, s=areas, c=family_colors[family_key], alpha=0.72,
                   edgecolors="none", marker="o")
        ax.set_xlim(0, d["D"])
        ax.set_ylim(0, d["k"])
        ax.set_xlabel(r"separation $\delta$ (mark units)")
        ax.set_ylabel(r"rank gap $j-i$ (marks)")
        ax.yaxis.set_major_locator(MaxNLocator(integer=True))
        ax.set_title(
            f"(a{col + 1}) {d['family']}: k={d['k']}, D={d['D']} mark units\n"
            f"{fmt_int(d['pair_count'])} pairs; {fmt_int(d['distinct_length_count'])} distinct distances; "
            f"multiplicity set {{{', '.join(map(str, sorted(set(d['length_multiplicities']))))}}}",
            loc="left", fontsize=11, fontweight="bold",
        )
        handles = []
        for m in sorted(set(mult)):
            handles.append(plt.scatter([], [], s=14.0 * m, color=family_colors[family_key],
                                       alpha=0.72, edgecolors="none",
                                       label=f"multiplicity {m} (area ∝ {m})"))
        ax.legend(handles=handles, loc="upper left", frameon=False, fontsize=8)
        ax.text(0.995, 0.035,
                "one raw point per (δ, rank gap)\nno smoothing or interpolation",
                transform=ax.transAxes, ha="right", va="bottom", fontsize=8)

    # Row 1 is Singer and row 2 Bose; the two columns are the two file-verified radii.
    for row, family_key in enumerate(("singer", "bose"), start=1):
        d = crowding_data[family_key]
        k, D = d["k"], d["D"]
        radius_order = [math.isqrt(k ** 3), D // k]
        for col, radius in enumerate(radius_order):
            ax = fig.add_subplot(gs[row, 2 * col:2 * col + 2])
            rows = d["radii"][str(radius)]
            marks = [r["mark"] for r in rows]
            max_count = max(max(r["L"], r["Rt"]) for r in rows)
            ax.axhline(0, color="black", lw=0.85, zorder=1)
            ax.vlines(marks, -0.16, 0.16, color="black", lw=0.5, zorder=2)
            for r in rows:
                x = r["mark"]
                if r["Rt"]:
                    ax.annotate("", xy=(x, r["Rt"]), xytext=(x, 0),
                                arrowprops=dict(arrowstyle="-|>", color=up_color,
                                                lw=0.62, mutation_scale=5.2,
                                                shrinkA=0, shrinkB=0), zorder=3)
                if r["L"]:
                    ax.annotate("", xy=(x, -r["L"]), xytext=(x, 0),
                                arrowprops=dict(arrowstyle="-|>", color=down_color,
                                                lw=0.62, mutation_scale=5.2,
                                                shrinkA=0, shrinkB=0), zorder=3)
            ax.set_xlim(0, D)
            ax.set_ylim(-1.18 * max_count - 0.5, 1.18 * max_count + 0.5)
            ax.set_xlabel("mark coordinate (mark units)")
            ax.set_ylabel("signed pair count (pairs)")
            ax.yaxis.set_major_locator(MaxNLocator(integer=True, nbins=5))
            radius_formula = r"$\lfloor k^{3/2}\rfloor$" if col == 0 else r"$\lfloor D/k\rfloor$"
            max_imbalance = max(abs(r["imbalance"]) for r in rows)
            ax.set_title(
                f"(b{(row - 1) * 2 + col + 1}) {d['family']}: r={radius} mark units "
                f"= {radius_formula}; max |Rt−L|={max_imbalance} pairs",
                loc="left", fontsize=10.5, fontweight="bold",
            )
            if row == 1:
                ax.legend(handles=[
                    Line2D([0], [0], color=up_color, lw=1.0, marker="^",
                           markersize=5, label="up arrow: Rt"),
                    Line2D([0], [0], color=down_color, lw=1.0, marker="v",
                           markersize=5, label="down arrow: −L"),
                ], loc="upper right", frameon=False, fontsize=8, ncol=2)
            ax.text(0.995, 0.035,
                    f"Rt+L totals {sum(r['count'] for r in rows)} pair incidences; "
                    "arrow asymmetry = Rt−L",
                    transform=ax.transAxes, ha="right", va="bottom", fontsize=7.8)

    fig.suptitle(title, x=0.06, y=0.992, ha="left", va="top",
                 fontsize=15, fontweight="bold")
    provenance_face = (
        f"P3 | COMPUTATION (exhaustive q={Q_FOCUS} finite tabulation) | "
        f"{INPUT_RELS['pairs']} @ {input_shas['pairs'][:12]}; "
        f"{INPUT_RELS['crowding']} @ {input_shas['crowding'][:12]}; "
        f"{INPUT_RELS['rulers']} @ {input_shas['rulers'][:12]}"
    )
    fig.text(0.06, 0.018, provenance_face, ha="left", va="bottom", fontsize=7.7)
    fig.subplots_adjust(left=0.06, right=0.985, top=0.90, bottom=0.09,
                        hspace=0.58, wspace=0.42)

    # Refuse all overwrites before emitting any deliverable.
    script_source = Path(__file__).resolve()
    script_dest = out / script_source.name
    targets = [out / PNG_NAME, out / MD_NAME, out / DATA_NAME,
               out / INDEX_NAME, out / MANIFEST_NAME]
    if script_dest != script_source:
        targets.append(script_dest)
    conflicts = [str(p) for p in targets if p.exists()]
    if conflicts:
        raise FileExistsError("New-file-only rule; refusing to overwrite: " + ", ".join(conflicts))

    # Exact underlying plotted values make the PNG independently auditable.
    plot_data = {
        "plate": PLATE_ID,
        "grade": "COMPUTATION",
        "title": title,
        "q": Q_FOCUS,
        "inputs": {
            key: {"path": str(INPUT_RELS[key]), "sha256": input_shas[key]}
            for key in INPUT_RELS
        },
        "lattices": lattice_data,
        "crowding": crowding_data,
        "display": {
            "lattice_marker_area_points_squared_per_multiplicity": 14.0,
            "smoothing": "none",
            "arrow_rule": "up endpoint=+Rt, down endpoint=-L; zero-length arrows omitted",
        },
    }
    data_path = out / DATA_NAME
    data_path.write_text(json.dumps(plot_data, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    source_table = "\n".join(
        f"| `{INPUT_RELS[key]}` | `{input_shas[key]}` |"
        for key in ("rulers", "pairs", "crowding")
    )
    lattice_lines = []
    for family_key in ("singer", "bose"):
        d = lattice_data[family_key]
        radii = sorted(int(r) for r in crowding_data[family_key]["radii"])
        lattice_lines.append(
            f"- **{d['family']}**: q={d['q']}, k={d['k']}, D={d['D']} mark units; "
            f"{fmt_int(d['pair_count'])} raw mark-pair rows and "
            f"{fmt_int(d['distinct_length_count'])} distinct nonzero distances. "
            f"Both distance multiplicity and (distance, rank-gap) cell multiplicity are exactly 1. "
            f"Crowding radii: {', '.join(map(str, radii))} mark units "
            f"(file-checked against floor(k^(3/2)) and floor(D/k))."
        )
    caption = f"""# {PLATE_ID} — Distance lattice and crowding arrows

![{PLATE_ID} distance lattice]({PNG_NAME})

**What is true.** {title}.

**Scope and grade: COMPUTATION.** This is an exhaustive finite replot of the two archived q={Q_FOCUS} rulers: {fmt_int(total_pairs)} pair rows and {fmt_int(total_ledger_rows)} crowding-ledger rows. It is not a claim or proof about other q values, other rulers, or asymptotic behaviour.

- Panels (a1)–(a2) plot every raw pair at x=`length` = marks[j]−marks[i] and y=`span` = j−i. Marker area is proportional to the exact multiplicity at an identical (distance, rank-gap) coordinate. There is no binning.
{chr(10).join(lattice_lines)}
- Panels (b1)–(b4) draw every ledger row on its ruler. An upward arrow ends at +`Rt`; a downward arrow ends at −`L`. Therefore the vertical arrow-length asymmetry is exactly `Rt−L = imbalance`. Zero-length arrows are omitted, while every mark remains visible as a black tick. The horizontal zero line carries data meaning; there are no gridlines.
- All `count = L + Rt` and `imbalance = Rt − L` identities are checked before plotting. All pair rows are independently reconstructed from the archived mark lists and compared exactly, including i, j, length, and span. Any mismatch aborts the script.
- Raw values only: no smoothing, interpolation, jitter, or value-changing aggregation. The sole multiplicity operation is an exact count of identical coordinates.

**Source files and SHA-256 (prefixes also appear on the figure face):**

| Project-relative input | SHA-256 |
|---|---|
{source_table}

**Files.** [{PNG_NAME}]({PNG_NAME}) is rendered at 200 dpi from [{script_source.name}]({script_source.name}). [{DATA_NAME}]({DATA_NAME}) contains every coordinate, multiplicity, and arrow endpoint underlying the PNG for hall-monitor comparison with the source CSVs. [{INDEX_NAME}]({INDEX_NAME}) and [{MANIFEST_NAME}]({MANIFEST_NAME}) carry hashes of the deliverables.

**Reproduction (fresh directory required).** From the plate directory:

```sh
python3 {script_source.name} --output-dir rerun_{PLATE_ID}
cd rerun_{PLATE_ID} && sha256sum -c {MANIFEST_NAME}
```

The script prints the absolute path and full SHA-256 of every source input it consumes and refuses to overwrite existing deliverables. No erratum or post-hoc value is plotted.

NEEDS: Hall-monitor rerun and independent comparison of the plot-data JSON against the named source files.

FOR THE OWNER: These panels establish only the exact finite q={Q_FOCUS} geometry shown; no h(N), prize, or unrestricted optimality claim is made.
"""
    (out / MD_NAME).write_text(caption, encoding="utf-8")

    # Copy the generator for self-contained fresh-directory reruns.
    if script_dest != script_source:
        shutil.copy2(script_source, script_dest)

    png_path = out / PNG_NAME
    fig.savefig(png_path, dpi=200, metadata={
        "Title": title,
        "Description": provenance_face,
        "Source": f"{DATA_NAME} contains the exact plotted values",
    })
    plt.close(fig)

    index = f"""# Figure index — member m3 ({PLATE_ID})

| Plate | What is true | Grade | Generator | Figure | Caption | Exact plotted data |
|---|---|---|---|---|---|---|
| {PLATE_ID} | Both q={Q_FOCUS} rulers are Golomb; all {fmt_int(total_ledger_rows)} q={Q_FOCUS} crowding rows are drawn as exact L/Rt arrow fields at both archived radii | COMPUTATION | [{script_source.name}]({script_source.name}) | [{PNG_NAME}]({PNG_NAME}) | [{MD_NAME}]({MD_NAME}) | [{DATA_NAME}]({DATA_NAME}) |

## Inputs and SHA-256

| Project-relative input | SHA-256 |
|---|---|
{source_table}

The checksum manifest covers the generator, PNG, caption, exact plot-data JSON, and this index.
Run `sha256sum -c {MANIFEST_NAME}` in this directory.

NEEDS: Aggregation with the other plate families into the project-wide master index after hall-monitor acceptance.

FOR THE OWNER: No numbers in this plate are manually transcribed; all are read or exact-derived from the three files above.
"""
    (out / INDEX_NAME).write_text(index, encoding="utf-8")

    manifest_files = [script_dest, png_path, out / MD_NAME, data_path, out / INDEX_NAME]
    manifest_text = "".join(f"{sha256(p)}  {p.name}\n" for p in manifest_files)
    (out / MANIFEST_NAME).write_text(manifest_text, encoding="utf-8")

    print(f"PLOTTED pair_rows={total_pairs} crowding_rows={total_ledger_rows}")
    for family_key in ("singer", "bose"):
        d = lattice_data[family_key]
        print(
            f"LATTICE {d['family']} k={d['k']} D={d['D']} "
            f"pairs={d['pair_count']} distinct_lengths={d['distinct_length_count']} "
            f"multiplicities={sorted(set(d['length_multiplicities']))}"
        )
        print(f"RADII {d['family']} {sorted(int(r) for r in crowding_data[family_key]['radii'])}")
    for p in [*manifest_files, out / MANIFEST_NAME]:
        print(f"OUTPUT {p} SHA256 {sha256(p)}")


if __name__ == "__main__":
    main()
