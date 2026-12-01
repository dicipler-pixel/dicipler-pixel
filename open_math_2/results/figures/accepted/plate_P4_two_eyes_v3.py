#!/usr/bin/env python3
"""P4 — THE TWO EYES. Exact, file-backed geometry; no smoothed values.

Run from any directory. By default, outputs are created beside this script.
Use --output-dir NEW_DIRECTORY for an independent hall-monitor rerun.
Existing files are never overwritten.
"""
from __future__ import annotations

import argparse
import collections
import csv
import hashlib
import io
import json
import math
import os
from pathlib import Path
import re

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator

PLATE_STEM = "plate_P4_two_eyes_v3"
MANIFEST_NAME = "m4_v3.sha256"
INDEX_NAME = "INDEX.m4.v3.md"
INPUT_REL = {
    "rulers": Path("results/run_orders_v1_1/SINGER_BOSE_HOLDOUT/holdout_rulers.json"),
    "lengths": Path("results/run_orders_v1_1/SINGER_BOSE_HOLDOUT/try3_lengths_spans.csv"),
    "ledger": Path("results/run_orders_v1_1/SINGER_BOSE_HOLDOUT/try4_crowding_ledger.csv"),
    "eye1": Path("results/run_orders_v1_1/SINGER_BOSE_HOLDOUT/eye1_readings.json"),
    "eye2": Path("results/run_orders_v1_1/SINGER_BOSE_HOLDOUT/eye2_readings.json"),
    "meeting": Path("results/meeting01/MEETING_01_OPENMATH.md"),
}


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def find_project_root() -> Path:
    here = Path(__file__).resolve()
    for candidate in (Path.cwd().resolve(), *here.parents):
        if all((candidate / rel).is_file() for rel in INPUT_REL.values()):
            return candidate
    raise FileNotFoundError("Could not locate the project root containing all six named inputs")


def exclusive_text(path: Path, text: str) -> None:
    with path.open("x", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project-root", type=Path, default=None)
    parser.add_argument("--output-dir", type=Path, default=Path(__file__).resolve().parent)
    args = parser.parse_args()
    root = args.project_root.resolve() if args.project_root else find_project_root()
    outdir = args.output_dir.resolve()
    outdir.mkdir(parents=True, exist_ok=True)

    raw: dict[str, bytes] = {}
    source_records: list[dict[str, str]] = []
    for name, rel in INPUT_REL.items():
        path = root / rel
        raw[name] = path.read_bytes()
        digest = sha256(raw[name])
        source_records.append({"role": name, "path": rel.as_posix(), "sha256": digest})
        print(f"INPUT {rel.as_posix()} sha256={digest}", flush=True)

    holdout = json.loads(raw["rulers"])
    eye1 = json.loads(raw["eye1"])
    eye2 = json.loads(raw["eye2"])
    meeting = raw["meeting"].decode("utf-8")

    def short_key(family: str) -> str:
        return family.replace("-cut-", "-")

    rulers: dict[str, dict] = {}
    for family_group, group_rulers in holdout.items():
        for record in group_rulers:
            key = short_key(record["family"])
            assert key not in rulers
            rulers[key] = {**record, "family_group": family_group}
    assert set(rulers) == set(eye1) == set(eye2)
    assert len(rulers) == sum(len(group) for group in holdout.values())

    # Read every mark-pair row and verify it against the actual ruler coordinates.
    pair_rows: dict[str, list[dict[str, int]]] = collections.defaultdict(list)
    lengths_text = raw["lengths"].decode("utf-8-sig")
    for row in csv.DictReader(io.StringIO(lengths_text, newline="")):
        key = short_key(row["family"])
        i, j = int(row["i"]), int(row["j"])
        length, span = int(row["length"]), int(row["span"])
        ruler = rulers[key]
        marks = ruler["marks"]
        assert int(row["q"]) == ruler["q"] and int(row["k"]) == ruler["k"]
        assert 0 <= i < j < len(marks)
        assert length == marks[j] - marks[i] and span == j - i
        pair_rows[key].append({"length": length, "span": span, "i": i, "j": j})

    # A near-collision is an unordered pair of mark pairs whose lengths differ by w.
    # These rulers are Golomb, so sorting by unique length makes adjacent scanning exact for w=1.
    near_collisions: list[list] = []
    summaries: list[dict] = []
    for key, ruler in rulers.items():
        rows = sorted(pair_rows[key], key=lambda row: row["length"])
        k, q = ruler["k"], ruler["q"]
        assert len(rows) == k * (k - 1) // 2
        assert len({row["length"] for row in rows}) == len(rows)
        w = eye1[key]["w"]
        assert w == 1, "Adjacent-pair enumeration in this plate is specialized to the archived w=1"
        collisions = []
        for left, right in zip(rows, rows[1:]):
            if right["length"] - left["length"] == w:
                dy = abs(right["span"] - left["span"])
                x = (left["length"] + right["length"]) / 2
                item = [key, q, k, left["length"], right["length"],
                        left["span"], right["span"], x, dy]
                near_collisions.append(item)
                collisions.append(item)
        nc = len(collisions)
        equal_count = sum(item[-1] == 0 for item in collisions)
        assert nc > 0 and nc == eye1[key]["NC"]
        equal_frac = equal_count / nc
        mean_span_diff = math.fsum(item[-1] for item in collisions) / nc
        assert math.isclose(equal_frac, eye1[key]["equal_frac"], rel_tol=0, abs_tol=1e-15)
        assert math.isclose(mean_span_diff, eye1[key]["mean_span_diff"], rel_tol=0, abs_tol=1e-15)
        summaries.append({
            "key": key, "family": ruler["family_group"], "q": q, "k": k,
            "D": ruler["D"], "w": w, "NC": nc, "equal_count": equal_count,
            "equal_frac": equal_frac, "mean_span_diff": mean_span_diff,
        })

    # The only completed comparator archived in the accessible record is this ledger checkpoint.
    # Parse, never retype, its reported values. Other comparator cells in eye1 are null.
    comparator_pattern = re.compile(
        r"First comparator\s*\(Singer q=(\d+) vs (\d+) random-DFS rulers at matched k/D\):"
        r"\s*cut\s+([0-9]+(?:\.[0-9]+)?)/([0-9]+(?:\.[0-9]+)?)"
        r"\s+vs\s+random\s+([0-9]+(?:\.[0-9]+)?)/([0-9]+(?:\.[0-9]+)?)",
        re.MULTILINE | re.IGNORECASE,
    )
    match = comparator_pattern.search(meeting)
    if not match:
        raise ValueError("The disclosed random-DFS checkpoint was not found in the meeting ledger")
    q_text, n_text, cut_eq_text, cut_mean_text, random_eq_text, random_mean_text = match.groups()
    comparator_key = f"singer-q{int(q_text)}"
    cut_summary = next(item for item in summaries if item["key"] == comparator_key)

    def rounded_source_matches(value: float, source_text: str) -> bool:
        decimals = len(source_text.partition(".")[2])
        return f"{value:.{decimals}f}" == source_text

    assert rounded_source_matches(cut_summary["equal_frac"], cut_eq_text)
    assert rounded_source_matches(cut_summary["mean_span_diff"], cut_mean_text)
    comparator = {
        "cut_key": comparator_key, "q": int(q_text), "random_ruler_count": int(n_text),
        "random_equal_frac": float(random_eq_text),
        "random_mean_span_diff": float(random_mean_text),
        "reported_cut_equal_frac": cut_eq_text,
        "reported_cut_mean_span_diff": cut_mean_text,
        "status": "single ledger checkpoint; random values rounded in source; raw random rulers unavailable",
    }
    assert all(item.get("random_equal_frac") is None for item in eye1.values())
    assert all(item.get("random_mean_span_diff") is None for item in eye1.values())

    # Recompute both Eye 2 curves from the per-mark ledger. Capacity is in mark-rank positions.
    ledger_rows: dict[tuple[str, int], list[dict[str, str]]] = collections.defaultdict(list)
    ledger_text = raw["ledger"].decode("utf-8-sig")
    for row in csv.DictReader(io.StringIO(ledger_text, newline="")):
        ledger_rows[(short_key(row["family"]), int(row["radius"]))].append(row)

    crowding: list[dict] = []
    for key, ruler in rulers.items():
        z = eye2[key]
        k, rad, diameter = ruler["k"], z["rad"], ruler["D"]
        assert rad == math.isqrt(k ** 3)  # exact integer form of floor(k**1.5)
        rows = ledger_rows[(key, rad)]
        assert len(rows) == k
        rank = {mark: a for a, mark in enumerate(ruler["marks"])}
        actual_terms, predicted_terms = [], []
        for row in rows:
            mark = int(row["mark"])
            a = rank[mark]
            capacity = min(a, rad) + min(k - 1 - a, rad)
            count = int(row["count"])
            assert int(row["q"]) == ruler["q"] and int(row["k"]) == k
            assert int(row["D"]) == diameter and capacity > 0
            actual_terms.append(1 - count / capacity)
            density_count = (k - 1) * 2 * rad / diameter
            predicted_terms.append(1 - density_count / capacity)
        actual = math.fsum(actual_terms) / k
        predicted = math.fsum(predicted_terms) / k
        saturated = sum(int(row["count"]) == min(rank[int(row["mark"])], rad)
                        + min(k - 1 - rank[int(row["mark"])], rad) for row in rows)
        max_count = max(int(row["count"]) for row in rows)
        assert math.isclose(actual, z["mean_slack"], rel_tol=0, abs_tol=1e-15)
        assert math.isclose(predicted, z["density_pred_slack"], rel_tol=0, abs_tol=1e-15)
        assert saturated == z["saturated_marks"] and max_count == z["max_count"]
        crowding.append({
            "key": key, "family": ruler["family_group"], "q": ruler["q"], "k": k,
            "D": diameter, "radius": rad, "mean_slack": actual,
            "density_pred_slack": predicted, "residual": actual - predicted,
            "saturated_marks": saturated, "max_count": max_count,
        })

    families = list(holdout)
    colors = {"singer": "#1764ab", "bose": "#b44e12"}
    markers = {"singer": "o", "bose": "^"}
    assert set(families) == set(colors)
    plt.rcParams.update({
        "font.family": "DejaVu Sans", "font.size": 8.5,
        "axes.facecolor": "white", "figure.facecolor": "white",
        "axes.edgecolor": "black", "axes.linewidth": 0.7,
        "axes.titlecolor": "black", "text.color": "black",
        "xtick.color": "black", "ytick.color": "black",
        "xtick.direction": "out", "ytick.direction": "out",
        "savefig.facecolor": "white", "savefig.edgecolor": "white",
    })
    fig = plt.figure(figsize=(12, 7.5), facecolor="white")
    grid = fig.add_gridspec(2, 3, left=0.055, right=0.985, bottom=0.105, top=0.845,
                            wspace=0.31, hspace=0.42, height_ratios=[1.12, 1])
    ax_field = fig.add_subplot(grid[0, :])
    ax_eye1 = fig.add_subplot(grid[1, 0])
    ax_slack = fig.add_subplot(grid[1, 1])
    ax_residual = fig.add_subplot(grid[1, 2])
    axes = (ax_field, ax_eye1, ax_slack, ax_residual)
    for ax in axes:
        ax.grid(False)
        ax.set_facecolor("white")
        for spine in ax.spines.values():
            spine.set_color("black")
            spine.set_linewidth(0.7)

    ruler_count = len(rulers)
    collision_count = len(near_collisions)
    residual_values = [item["residual"] for item in crowding]
    residual_min, residual_max = min(residual_values), max(residual_values)
    assert all(value > 0 for value in residual_values)
    title = (f"{ruler_count} algebraic cuts: near-collisions cross mark spans; "
             "density alone underpredicts crowding slack")
    fig.suptitle(title, x=0.055, y=0.967, ha="left", fontsize=14, fontweight="bold")
    fig.text(0.055, 0.920,
             f"{collision_count:,} raw near-collisions, exact ruler summaries, and per-mark slack reconstruction; "
             "connectors join readings without smoothing",
             ha="left", va="center", fontsize=9.2)

    # (a) Full raw near-collision field: one point for every pair of mark pairs.
    for family in families:
        points = [item for item in near_collisions if item[0].startswith(family + "-")]
        ax_field.scatter([item[7] for item in points], [item[8] for item in points],
                         s=6, marker=markers[family], c=colors[family], alpha=0.42,
                         linewidths=0, label=f"{family.capitalize()} cuts")
    ax_field.axhline(0, color="black", linewidth=0.75, zorder=4)
    ax_field.set_xlabel("near-collision length midpoint (coordinate units; paired lengths differ by 1)")
    ax_field.set_ylabel(r"$|\Delta(j-i)|$ between the two mark pairs (marks)")
    ax_field.set_title(f"(a) All {collision_count:,} near-collisions; equal-span cases lie on the zero line",
                       loc="left", fontsize=10.5)
    ax_field.yaxis.set_major_locator(MaxNLocator(integer=True, nbins=7))
    ax_field.margins(x=0.012, y=0.10)
    ax_field.legend(loc="upper right", frameon=False, fontsize=8, markerscale=2)

    # (b) Exact cut summaries in a phase-like plane; one separate, rounded comparator checkpoint.
    equal_values = [item["equal_frac"] for item in summaries]
    band_low, band_high = min(equal_values), max(equal_values)
    ax_eye1.axhspan(band_low, band_high, color="0.82", alpha=0.65, zorder=0)
    for family in families:
        points = sorted((item for item in summaries if item["family"] == family), key=lambda z: z["k"])
        ax_eye1.scatter([z["mean_span_diff"] for z in points], [z["equal_frac"] for z in points],
                        s=34, marker=markers[family], c=colors[family], edgecolors="black",
                        linewidths=0.45, alpha=0.9, label=f"{family.capitalize()} cuts", zorder=3)
    ax_eye1.scatter([cut_summary["mean_span_diff"]], [cut_summary["equal_frac"]],
                    s=92, marker="o", facecolors="none", edgecolors="black", linewidths=0.9, zorder=4)
    ax_eye1.scatter([comparator["random_mean_span_diff"]], [comparator["random_equal_frac"]],
                    s=66, marker="X", c="white", edgecolors="black", linewidths=0.9,
                    label="random-DFS checkpoint", zorder=4)
    ax_eye1.annotate("", xy=(cut_summary["mean_span_diff"], cut_summary["equal_frac"]),
                     xytext=(comparator["random_mean_span_diff"], comparator["random_equal_frac"]),
                     arrowprops={"arrowstyle": "->", "color": "black", "lw": 0.75,
                                 "linestyle": ":", "shrinkA": 7, "shrinkB": 7})
    ax_eye1.annotate(f"random, n={comparator['random_ruler_count']}\n(ledger-rounded)",
                     (comparator["random_mean_span_diff"], comparator["random_equal_frac"]),
                     xytext=(7, 6), textcoords="offset points", fontsize=7.2, ha="left")
    ax_eye1.annotate(f"matched Singer q={comparator['q']} cut",
                     (cut_summary["mean_span_diff"], cut_summary["equal_frac"]),
                     xytext=(8, -15), textcoords="offset points", fontsize=7.2, ha="left")
    ax_eye1.text(0.98, band_high, f" {ruler_count}-cut equal-fraction range ",
                 transform=ax_eye1.get_yaxis_transform(), ha="right", va="bottom", fontsize=7.1,
                 bbox={"facecolor": "white", "edgecolor": "none", "pad": 0.6, "alpha": 0.8})
    ax_eye1.set_xlabel(r"mean $|\Delta(j-i)|$ per ruler (marks)")
    ax_eye1.set_ylabel("equal-span fraction (dimensionless)")
    ax_eye1.set_title("(b) Checkpoint outside the cut band", loc="left", fontsize=10)
    ax_eye1.margins(x=0.17, y=0.18)
    ax_eye1.legend(loc="upper right", frameon=False, fontsize=6.8)

    # (c) Exact measured and density-predicted slack, with every raw summary point shown.
    for family in families:
        points = sorted((item for item in crowding if item["family"] == family), key=lambda z: z["k"])
        ks = [z["k"] for z in points]
        ax_slack.plot(ks, [z["mean_slack"] for z in points], color=colors[family], lw=1.15,
                      marker=markers[family], ms=3.7, mec="black", mew=0.3,
                      label=f"{family.capitalize()} measured")
        ax_slack.plot(ks, [z["density_pred_slack"] for z in points], color=colors[family], lw=1.0,
                      ls="--", marker=markers[family], ms=3.5, mfc="white", mec=colors[family], mew=0.7,
                      label=f"{family.capitalize()} density prediction")
    ax_slack.set_xlabel("marks per ruler, k (marks)")
    ax_slack.set_ylabel("mean slack, 1 − count/capacity (fraction)")
    ax_slack.set_title(f"(c) Measured slack is higher on all {ruler_count} cuts", loc="left", fontsize=10)
    ax_slack.xaxis.set_major_locator(MaxNLocator(nbins=6))
    ax_slack.yaxis.set_major_locator(MaxNLocator(nbins=5))
    ax_slack.margins(x=0.04, y=0.17)
    ax_slack.legend(loc="lower right", frameon=False, fontsize=6.5, ncol=1)

    # (d) Signed residual: the density shortfall, with an explicit zero reference.
    ax_residual.axhline(0, color="black", linewidth=0.85, zorder=1)
    for family in families:
        points = sorted((item for item in crowding if item["family"] == family), key=lambda z: z["k"])
        ax_residual.plot([z["k"] for z in points], [z["residual"] for z in points],
                         color=colors[family], lw=1.15, marker=markers[family], ms=3.8,
                         mec="black", mew=0.3, label=f"{family.capitalize()} residual")
    ax_residual.set_xlabel("marks per ruler, k (marks)")
    ax_residual.set_ylabel("measured − predicted slack (fraction)")
    ax_residual.set_title("(d) All residuals are positive", loc="left", fontsize=10)
    ax_residual.text(0.04, 0.95, f"observed range {residual_min:.4f} to {residual_max:.4f}",
                     transform=ax_residual.transAxes, ha="left", va="top", fontsize=7.5,
                     bbox={"facecolor": "white", "edgecolor": "none", "pad": 1.0, "alpha": 0.9})
    ax_residual.xaxis.set_major_locator(MaxNLocator(nbins=6))
    ax_residual.yaxis.set_major_locator(MaxNLocator(nbins=5))
    ax_residual.set_ylim(bottom=0)
    ax_residual.margins(x=0.04, y=0.15)
    ax_residual.legend(loc="upper right", frameon=False, fontsize=7)

    source_prefixes = "; ".join(f"{rec['role']}={rec['sha256'][:12]}" for rec in source_records)
    fig.text(0.055, 0.047,
             f"COMPUTATION · Scope: {ruler_count} verified holdouts. Random comparison is only the disclosed "
             f"q={comparator['q']} checkpoint; full comparator data are OPEN/unavailable.",
             ha="left", va="center", fontsize=7.5)
    fig.text(0.055, 0.020, "Sources (SHA-256 prefixes): " + source_prefixes,
             ha="left", va="center", fontsize=6.2)

    data_doc = {
        "plate": PLATE_STEM,
        "grade": "COMPUTATION",
        "inputs": source_records,
        "near_collision_columns": ["key", "q", "k", "length_a", "length_b",
                                    "span_a", "span_b", "x_length_midpoint", "y_abs_span_diff"],
        "near_collision_definition": "pairs of mark pairs with length_b-length_a=w=1; x=(length_a+length_b)/2; y=abs(span_b-span_a)",
        "near_collisions": near_collisions,
        "ruler_summaries": summaries,
        "comparator_checkpoint": comparator,
        "crowding_definition": "capacity_a=min(a,r)+min(k-1-a,r); measured=mean_a(1-count_a/capacity_a); density=mean_a(1-((k-1)*2*r/D)/capacity_a); residual=measured-density",
        "crowding": crowding,
    }
    data_path = outdir / f"{PLATE_STEM}_data.json"
    exclusive_text(data_path, json.dumps(data_doc, ensure_ascii=False, separators=(",", ":")) + "\n")

    caption = f"""# P4 — The Two Eyes

**Grade: COMPUTATION. Scope:** the {ruler_count} Singer/Bose holdout rulers in the named holdout file. No asymptotic, optimality, $h(N)$, or prize claim is made.

![P4 — The Two Eyes]({PLATE_STEM}.png)

## What is plotted

- **(a) Exact raw field.** All {collision_count:,} near-collisions are drawn individually. For two mark pairs with $|\\Delta\\text{{length}}|=w=1$, $x=(L_1+L_2)/2$ coordinate units and $y=|\\Delta(j-i)|$ marks. Points are not binned, aggregated, smoothed, or value-adjusted.
- **(b) Exact cut summaries plus one scoped comparator.** The {ruler_count} cut symbols are recomputed from the raw pair CSV and agree with `eye1_readings.json`. The grey horizontal band is their observed equal-span-fraction range. The only random-DFS symbol is the disclosed Singer q={comparator['q']} checkpoint aggregating {comparator['random_ruler_count']} matched-$k/D$ random rulers; its values are rounded in the meeting source. The cut symbol uses the exact CSV-derived reading. No random point field is available, and all other random fields in the eye JSON are null. **OPEN:** the full comparator set and raw random rulers.
- **(c,d) Recomputed crowding readings.** At $r=\\lfloor k^{{3/2}}\\rfloor$, capacity for mark-rank $a$ is $\\min(a,r)+\\min(k-1-a,r)$. Measured slack is $\\operatorname{{mean}}_a(1-c_a/\\text{{capacity}}_a)$. The archived density rule is $\\operatorname{{mean}}_a[1-((k-1)2r/D)/\\text{{capacity}}_a]$. Both formulas reproduce `eye2_readings.json` from `try4_crowding_ledger.csv` for every ruler. Residual $=$ measured $-$ predicted; the observed residual range is {residual_min:.12f} to {residual_max:.12f}. Every residual is positive. Lines merely connect the exact readings.

The plate demonstrates these finite computations, not separation of algebraic cuts from random rulers in general. The coordinator-specified eye definitions remain scoped to this archive.

## Audit trail

`{PLATE_STEM}_data.json` contains every plotted raw point and summary in a documented schema. Run `sha256sum -c m4_v3.sha256` from this directory. For an isolated rerun, use `python3 {PLATE_STEM}.py --output-dir NEW_DIRECTORY`; existing outputs are never overwritten.

### Inputs consumed (project-root-relative paths and full SHA-256)

""" + "\n".join(f"- `{rec['path']}`  \n  `{rec['sha256']}`" for rec in source_records) + """

**NEEDS:** Hall-monitor rerun and source-value audit; a full raw random-DFS comparator artifact before any broader comparator claim.

**FOR THE OWNER:** The raw geometry shows where equal-span and unequal-span near-collisions sit, and the residual panel shows the exact density shortfall instead of hiding it in prose.
"""
    caption_path = outdir / f"{PLATE_STEM}.md"
    exclusive_text(caption_path, caption)

    png_path = outdir / f"{PLATE_STEM}.png"
    metadata = {
        "Title": title,
        "Description": f"COMPUTATION; {collision_count} exact near-collisions and {ruler_count} recomputed crowding summaries",
        "SourceData": data_path.name,
        "InputSHA256": source_prefixes,
    }
    with png_path.open("xb") as handle:
        fig.savefig(handle, dpi=200, format="png", facecolor="white", edgecolor="white", metadata=metadata)
    plt.close(fig)

    script_path = Path(__file__).resolve()
    output_paths = [script_path, png_path, caption_path, data_path]
    manifest_lines = []
    for path in output_paths:
        digest = sha256(path.read_bytes())
        manifest_lines.append(f"{digest}  {os.path.relpath(path, outdir)}")
        print(f"OUTPUT {path} sha256={digest}", flush=True)
    manifest_path = outdir / MANIFEST_NAME
    exclusive_text(manifest_path, "\n".join(manifest_lines) + "\n")
    print(f"OUTPUT {manifest_path} sha256={sha256(manifest_path.read_bytes())}", flush=True)

    index_text = f"""# P4 index contribution — v3 (final layout)

- `{PLATE_STEM}.py` / `.png` / `.md` / `_data.json` — **COMPUTATION**; {collision_count:,} exact near-collisions and {ruler_count} recomputed crowding readings. Single rounded random-DFS checkpoint only; broader comparison OPEN.
- Manifest: `m4_v3.sha256`.

## Inputs and SHA-256

""" + "\n".join(f"- `{rec['path']}` — `{rec['sha256']}`" for rec in source_records) + "\n"
    index_path = outdir / INDEX_NAME
    exclusive_text(index_path, index_text)
    print(f"OUTPUT {index_path} sha256={sha256(index_path.read_bytes())}", flush=True)
    print(f"PASS: {collision_count} raw near-collisions and {ruler_count} Eye-1/Eye-2 summaries validated.", flush=True)


if __name__ == "__main__":
    main()
