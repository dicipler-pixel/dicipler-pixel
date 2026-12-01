#!/usr/bin/env python3
"""P2: exact fixed/adaptive closure traces, scan costs, and the +1 erratum.

All plotted observations are parsed from the named project files. The PNG's
SourceData metadata contains the exact point coordinates used in each panel.
No existing output is overwritten; use --output-dir for an isolated rerun.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.ticker import MaxNLocator

PLATE = "plate_p2_collapse_curves"
K16_CSV = "results/run_orders_v1_1/GAP_09_pairs_k16.csv"
K16_JSON = "results/run_orders_v1_1/GAP_09_OPENMATH.json"
K15_CSV = "results/run_orders_v1_1/CAPACITY_GAP_08_pairs_k15.csv"
SKIPPED_CSV = "results/run_orders_v1_1/GAP_08_SKIPPED_DRAWS_OPENMATH.csv"
ADAPTIVE_CSV = ".ultramath/smx2zpw44/m1/adaptive_per_fiber.csv"
STAGES_CSV = ".ultramath/smx2zpw44/m1/adaptive_scan_stages.csv"
DATA_FILES = (K16_CSV, K16_JSON, K15_CSV, SKIPPED_CSV, ADAPTIVE_CSV, STAGES_CSV)


def find_root() -> Path:
    """Find the repository by data presence, independently of the output path."""
    starts = (Path(__file__).resolve(), Path.cwd().resolve())
    for start in starts:
        candidates = start.parents if start.is_file() else (start, *start.parents)
        for candidate in candidates:
            if all((candidate / name).is_file() for name in DATA_FILES):
                return candidate
    raise FileNotFoundError("Could not locate the project root containing all six inputs")


ROOT = find_root()
INPUT_SHA: dict[str, str] = {}
INPUT_ABSOLUTE: dict[str, str] = {}


def consume_bytes(relative: str) -> bytes:
    path = ROOT / relative
    raw = path.read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    previous = INPUT_SHA.setdefault(relative, digest)
    assert previous == digest, relative
    INPUT_ABSOLUTE[relative] = str(path.resolve())
    print(f"INPUT path={path.resolve()} SHA256={digest}", flush=True)
    return raw


def read_csv(relative: str) -> list[dict[str, str]]:
    """Read rectangular CSVs; preserve the capacity file's disclosed raggedness.

    Eight capacity rows omit after_14_pairs (a post-zero padding cell).  Re-align
    the three following fields by header position and leave after_14 empty: no
    survivor value is invented.  Every row used here already has an earlier zero.
    """
    text = consume_bytes(relative).decode("utf-8-sig")
    reader = csv.reader(io.StringIO(text))
    header = next(reader)
    rows = []
    for values in reader:
        if len(values) != len(header):
            assert relative == K15_CSV and len(values) == len(header) - 1, (relative, len(values))
            missing_index = header.index("after_14_pairs")
            row = dict(zip(header[:missing_index], values[:missing_index]))
            row["after_14_pairs"] = ""
            row.update(dict(zip(header[missing_index + 1:], values[missing_index:])))
            row["_missing_trailing_cell"] = "after_14_pairs"
        else:
            row = dict(zip(header, values))
        rows.append(row)
    assert rows, relative
    return rows


def after_columns(rows: list[dict[str, str]]) -> list[str]:
    columns = [c for c in rows[0] if re.fullmatch(r"after_\d+_pairs", c)]
    columns.sort(key=lambda c: int(re.search(r"\d+", c).group()))
    indices = [int(re.search(r"\d+", c).group()) for c in columns]
    assert indices == list(range(1, len(columns) + 1))
    return columns


def first_zero(sequence: list[int]) -> int | None:
    """Return the first zero AFTER pair zero; later zeroes are padding."""
    return next((i for i, value in enumerate(sequence) if i > 0 and value == 0), None)


def fixed_curves(rows: list[dict[str, str]], source: str, k: int, group: str) -> list[dict]:
    columns = after_columns(rows)
    curves = []
    for row_number, row in enumerate(rows, start=2):
        sequence = [int(row["window_only"])]
        missing_after = None
        for column in columns:
            value = row[column]
            if value in (None, ""):
                missing_after = column
                break
            sequence.append(int(value))
        assert all(v >= 0 for v in sequence)
        zero = first_zero(sequence)
        if zero is not None:
            assert all(v == 0 for v in sequence[zero:])
        # Missing post-zero padding is allowed; no non-empty trace may be truncated.
        assert missing_after is None or zero is not None, row["fiber"]
        fiber = row["fiber"]
        match = re.fullmatch(r"control D=(\d+) \(([^)]+)\)", fiber)
        identity = match.group(2) if match else fiber
        curves.append({
            "fiber": identity,
            "archived_fiber_label": fiber,
            "control": match is not None,
            "control_D": int(match.group(1)) if match else None,
            "k": k,
            "group": group,
            "source": source,
            "source_csv_row": row_number,
            "candidates": int(row["candidates"]),
            "window_only": int(row["window_only"]),
            "sequence": sequence,
            "first_zero": zero,
            "missing_trailing_cell": missing_after,
            "archived_pairs_to_empty": row["pairs_to_empty"],
        })
    return curves


def k_from_name(relative: str) -> int:
    match = re.search(r"_k(\d+)\.csv$", relative)
    assert match, relative
    return int(match.group(1))


def positive_xy(curve: dict) -> tuple[list[int], list[int]]:
    stop = curve["first_zero"]
    values = curve["sequence"] if stop is None else curve["sequence"][:stop]
    return list(range(len(values))), values


def digest_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main(output_dir: Path) -> None:
    # Consume and cross-check every data source before creating any output.
    k16_rows = read_csv(K16_CSV)
    k16_json = json.loads(consume_bytes(K16_JSON))
    capacity_rows = read_csv(K15_CSV)
    skipped_rows = read_csv(SKIPPED_CSV)
    adaptive_rows = read_csv(ADAPTIVE_CSV)
    stage_rows = read_csv(STAGES_CSV)

    k16 = k_from_name(K16_CSV)
    k15 = k_from_name(K15_CSV)
    curves16 = fixed_curves(k16_rows, K16_CSV, k16, "sixteen")
    capacity = fixed_curves(capacity_rows, K15_CSV, k15, "capacity")
    skipped = fixed_curves(skipped_rows, SKIPPED_CSV, k15, "skipped")
    adaptive_by = {row["fiber"]: row for row in adaptive_rows}
    assert len(adaptive_by) == len(adaptive_rows) == len(skipped)

    # The JSON is an independent duplicate encoding of the k=16 observations.
    json_by_fiber = {"-".join(str(x) for x in item["triple"]): item for item in k16_json["fibers"]}
    assert set(json_by_fiber) == {c["fiber"] for c in curves16}
    for curve in curves16:
        item = json_by_fiber[curve["fiber"]]
        assert item["cand"] == curve["candidates"]
        assert item["win"] == curve["window_only"]
        assert [item["win"], *item["seq"]] == curve["sequence"]
        assert item["first"] == curve["first_zero"]
        assert int(curve["archived_pairs_to_empty"]) == curve["first_zero"]

    controls = [c for c in capacity if c["control"]]
    sampled = [c for c in capacity if not c["control"]]
    assert len(controls) == 1
    control = controls[0]
    assert control["first_zero"] is None
    has_ragged_capacity = any(c["missing_trailing_cell"] is not None for c in capacity)
    for curve in sampled:
        assert int(curve["archived_pairs_to_empty"]) == curve["first_zero"]

    # Fixed/adaptive survivor overlays and the archived-field erratum.
    adaptive_curves = []
    erratum = []
    for curve in skipped:
        row = adaptive_by[curve["fiber"]]
        fixed_sequence = [int(v) for v in row["fixed_survivors_after_0_to_14"].split(";")]
        adaptive_sequence = [int(v) for v in row["adaptive_survivors_after_0_to_14"].split(";")]
        assert fixed_sequence == curve["sequence"]
        assert int(row["candidates"]) == curve["candidates"]
        assert int(row["window_only"]) == curve["window_only"]
        adaptive_zero = first_zero(adaptive_sequence)
        assert adaptive_zero is not None
        assert adaptive_zero == int(row["adaptive_applied_pairs"])
        assert curve["first_zero"] == int(row["fixed_applied_pairs"])
        assert int(row["archived_fixed_pairs_field"]) == int(curve["archived_pairs_to_empty"])
        adaptive_curves.append({
            "fiber": curve["fiber"], "k": k15, "group": "adaptive",
            "source": ADAPTIVE_CSV, "sequence": adaptive_sequence,
            "first_zero": adaptive_zero,
        })
        true_zero = curve["first_zero"]
        archived = int(curve["archived_pairs_to_empty"])
        erratum.append({
            "fiber": curve["fiber"], "source": SKIPPED_CSV,
            "true_first_zero": true_zero, "archived_pairs_to_empty": archived,
            "offset": archived - true_zero,
        })
    offsets = sorted({item["offset"] for item in erratum})
    assert len(offsets) == 1

    # Stage rows exclude the common window charge; recover it per fibre/arm as
    # terminal total minus stage-row sum, then build exact cumulative paths.
    stages = defaultdict(list)
    for row in stage_rows:
        if row["fiber"] in adaptive_by:
            stages[(row["fiber"], row["arm"])].append(row)
    for key in stages:
        stages[key].sort(key=lambda r: int(r["stage"]))
        assert [int(r["stage"]) for r in stages[key]] == list(range(1, len(stages[key]) + 1))
    scan_paths = []
    initial_charges = set()
    initial_by_fiber = {}
    for adaptive in adaptive_curves:
        fiber = adaptive["fiber"]
        summary = adaptive_by[fiber]
        for arm in ("fixed", "adaptive"):
            rows = stages[(fiber, arm)]
            assert len(rows) == int(summary[f"{arm}_applied_pairs"])
            assert len({r["D"] for r in rows}) == 1
            increments = [int(r["scan_passes"]) for r in rows]
            terminal = int(summary[f"{arm}_scan_passes"])
            initial = terminal - sum(increments)
            assert initial >= 0
            survivors = [int(summary["window_only"])] + [int(r["after"]) for r in rows]
            arm_sequence = summary[f"{arm}_survivors_after_0_to_14"].split(";")
            assert survivors == [int(v) for v in arm_sequence[:len(survivors)]]
            assert survivors[-1] == 0
            charges = [initial]
            for increment in increments:
                charges.append(charges[-1] + increment)
            assert charges[-1] == terminal
            initial_charges.add(initial)
            if arm == "fixed":
                initial_by_fiber[fiber] = initial
            else:
                assert initial_by_fiber[fiber] == initial
            scan_paths.append({
                "fiber": fiber, "arm": arm, "D": int(rows[0]["D"]),
                "source": STAGES_CSV, "applied_pairs": list(range(len(charges))),
                "cumulative_scan_passes": charges, "initial_charge": initial,
                "terminal_pairs": len(rows), "terminal_scans": terminal,
            })

    total_pairs = {arm: sum(int(row[f"{arm}_applied_pairs"]) for row in adaptive_rows)
                   for arm in ("fixed", "adaptive")}
    total_scans = {arm: sum(int(row[f"{arm}_scan_passes"]) for row in adaptive_rows)
                   for arm in ("fixed", "adaptive")}
    assert total_pairs["fixed"] == total_pairs["adaptive"]
    outcomes = Counter()
    for row in adaptive_rows:
        delta = int(row["adaptive_applied_pairs"]) - int(row["fixed_applied_pairs"])
        outcome = "ADAPTIVE_FEWER" if delta < 0 else "ADAPTIVE_MORE" if delta > 0 else "EQUAL_PAIRS"
        assert outcome == row["pair_outcome"]
        outcomes[outcome] += 1

    output_dir.mkdir(parents=True, exist_ok=True)
    source_script = Path(__file__).resolve()
    output_script = (output_dir / source_script.name).resolve()
    png_path = output_dir / f"{PLATE}.png"
    caption_path = output_dir / f"{PLATE}.md"
    index_path = output_dir / "INDEX_P2.md"
    manifest_path = output_dir / "SHA256SUMS_m2"
    new_paths = [png_path, caption_path, index_path, manifest_path]
    if output_script != source_script:
        new_paths.append(output_script)
    collisions = [str(p) for p in new_paths if p.exists()]
    if collisions:
        raise FileExistsError("Refusing to overwrite existing file(s): " + ", ".join(collisions))

    # Colour identity is shared across panels and arms; line style identifies arm.
    tab = plt.get_cmap("tab10")
    skip_colors = {c["fiber"]: tab(i % tab.N) for i, c in enumerate(skipped)}
    neutral = "#666666"
    dark = "#111111"
    control_colour = "#00703c"
    error_colour = "#b2182b"
    plt.rcParams.update({
        "font.family": "DejaVu Sans", "font.size": 10,
        "axes.edgecolor": "black", "axes.labelcolor": "black",
        "xtick.color": "black", "ytick.color": "black",
        "axes.linewidth": 0.8, "lines.solid_capstyle": "round",
        "figure.facecolor": "white", "axes.facecolor": "white",
        "savefig.facecolor": "white",
    })
    fig = plt.figure(figsize=(16, 10), constrained_layout=True)
    grid = fig.add_gridspec(2, 2, height_ratios=(1.35, 1.0))
    ax_a = fig.add_subplot(grid[0, :])
    ax_b = fig.add_subplot(grid[1, 0])
    ax_c = fig.add_subplot(grid[1, 1])

    # (a) Positive values use a true log scale. Exact zeroes are separate marks.
    all_fixed = capacity + skipped + curves16
    positive_values = []
    fixed_zero_rail_fraction = 0.025
    adaptive_zero_rail_fraction = 0.085
    for curve in all_fixed:
        x, y = positive_xy(curve)
        positive_values.extend(y)
        if curve["group"] == "sixteen":
            colour, width = dark, 0.85
        elif curve["control"]:
            colour, width = control_colour, 1.4
        elif curve["group"] == "capacity":
            colour, width = neutral, 0.85
        else:
            colour, width = skip_colors[curve["fiber"]], 1.0
        ax_a.plot(x, y, color=colour, lw=width, marker=".", ms=3.0,
                  solid_capstyle="butt", zorder=3 if curve["control"] else 2)
        if curve["first_zero"] is not None:
            ax_a.plot([curve["first_zero"]], [fixed_zero_rail_fraction], marker="x",
                      ms=4.4, mew=0.8, color=colour, ls="none", clip_on=False,
                      transform=ax_a.get_xaxis_transform(), zorder=4)
    for curve in adaptive_curves:
        x, y = positive_xy(curve)
        colour = skip_colors[curve["fiber"]]
        ax_a.plot(x, y, color=colour, lw=0.9, ls=(0, (3, 2)), marker=".", ms=2.5,
                  dash_capstyle="butt", zorder=2)
        ax_a.plot([curve["first_zero"]], [adaptive_zero_rail_fraction], marker="^",
                  ms=3.8, mew=0.7, mfc="none", color=colour, ls="none", clip_on=False,
                  transform=ax_a.get_xaxis_transform(), zorder=4)
    ax_a.set_yscale("log")
    ax_a.set_ylim(bottom=min(positive_values) / 2)
    ax_a.set_xlim(left=0)
    ax_a.xaxis.set_major_locator(MaxNLocator(integer=True))
    ax_a.set_xlabel("Applied gap pair (0 = window-only closure)")
    ax_a.set_ylabel("Surviving candidates (count; logarithmic)")
    ax_a.set_title(
        f"(a) Every non-control fibre reaches exact zero; the k={k15} control retains "
        f"{control['sequence'][-1]} survivor through pair {len(control['sequence']) - 1}",
        loc="left", fontsize=13, pad=9,
    )
    legend_a = [
        Line2D([0], [0], color=neutral, lw=1, marker=".", ms=3,
               label=f"k={k15}: {len(sampled)} sampled fixed"),
        Line2D([0], [0], color=dark, lw=1, marker=".", ms=3,
               label=f"k={k16}: {len(curves16)} fixed"),
        Line2D([0], [0], color=skip_colors[skipped[0]["fiber"]], lw=1,
               label=f"k={k15}: {len(skipped)} skipped fixed"),
        Line2D([0], [0], color=skip_colors[skipped[0]["fiber"]], lw=1, ls=(0, (3, 2)),
               label="adaptive: same fibre colour"),
        Line2D([0], [0], color=control_colour, lw=1.4, marker=".", ms=3,
               label=f"control {control['fiber']}"),
        Line2D([0], [0], color=dark, lw=0, marker="x", ms=4,
               label="fixed first zero (zero rail)"),
        Line2D([0], [0], color=dark, lw=0, marker="^", mfc="none", ms=4,
               label="adaptive first zero (zero rail)"),
    ]
    ax_a.legend(handles=legend_a, loc="upper right", ncol=2, fontsize=8.3,
                frameon=True, edgecolor="black", fancybox=False, framealpha=1)
    zero_note = "exact-zero rail (axis-fraction marks, not log ordinates)"
    if has_ragged_capacity:
        zero_note += "\nomitted capacity post-zero padding is not imputed"
    ax_a.text(0.005, 0.02, zero_note,
              transform=ax_a.transAxes, fontsize=8, va="bottom")

    # (b) Exact cumulative per-stage scan curves; terminal totals tie in pairs.
    for item in scan_paths:
        is_fixed = item["arm"] == "fixed"
        ax_b.plot(item["applied_pairs"], item["cumulative_scan_passes"],
                  color=skip_colors[item["fiber"]], lw=0.9,
                  ls="-" if is_fixed else (0, (3, 2)),
                  marker="o" if is_fixed else "^", ms=2.5,
                  mfc="none", dash_capstyle="butt")
    ax_b.set_xlim(left=0)
    ax_b.set_ylim(bottom=0)
    ax_b.xaxis.set_major_locator(MaxNLocator(integer=True))
    ax_b.yaxis.set_major_locator(MaxNLocator(integer=True))
    ax_b.set_xlabel("Applied pairs to first zero (count)")
    ax_b.set_ylabel("Cumulative scan_passes (count)")
    ax_b.set_title(f"(b) Applied pairs tie at {total_pairs['fixed']} = {total_pairs['adaptive']}; scans do not",
                   loc="left", fontsize=12, pad=8)
    summary_text = (
        f"fixed: {total_pairs['fixed']} pairs; {total_scans['fixed']} scans\n"
        f"adaptive: {total_pairs['adaptive']} pairs; {total_scans['adaptive']} scans\n"
        f"per fibre: {outcomes['ADAPTIVE_FEWER']} fewer / "
        f"{outcomes['ADAPTIVE_MORE']} more / {outcomes['EQUAL_PAIRS']} equal-pair"
    )
    ax_b.text(0.98, 0.05, summary_text, transform=ax_b.transAxes,
              ha="right", va="bottom", fontsize=8.5,
              bbox={"facecolor": "white", "edgecolor": "black", "lw": 0.6,
                    "boxstyle": "square,pad=0.35"})
    ax_b.legend(handles=[
        Line2D([0], [0], color=dark, lw=1, marker="o", ms=3, label="fixed"),
        Line2D([0], [0], color=dark, lw=1, ls=(0, (3, 2)), marker="^", mfc="none",
               ms=3, label="adaptive"),
    ], loc="upper left", frameon=False, fontsize=8.5)
    charge_text = (f"pair 0 charges the common window closure ({next(iter(initial_charges))} scans)"
                   if len(initial_charges) == 1 else
                   "pair 0 charges each fibre's common window closure")
    ax_b.text(0.02, 0.72, charge_text, transform=ax_b.transAxes, fontsize=8,
              ha="left", va="center")

    # (c) Discrete raw values shown by parallel step lines, not interpolated data.
    record_x = list(range(len(erratum)))
    true_zeroes = [item["true_first_zero"] for item in erratum]
    archived_values = [item["archived_pairs_to_empty"] for item in erratum]
    ax_c.vlines(record_x, true_zeroes, archived_values, color=error_colour, lw=0.7)
    ax_c.step(record_x, true_zeroes, where="mid", color=dark, lw=1.0,
              marker="o", ms=4, label="TRUE first zero in after_1…after_14")
    ax_c.step(record_x, archived_values, where="mid", color=error_colour, lw=1.0,
              marker="s", ms=3.5, label="ARCHIVED pairs_to_empty (erratum)")
    ax_c.set_xticks(record_x, [item["fiber"] for item in erratum], rotation=38, ha="right")
    ax_c.yaxis.set_major_locator(MaxNLocator(integer=True))
    ax_c.set_ylim(min(true_zeroes) - 0.6, max(archived_values) + 0.6)
    ax_c.set_xlabel(f"Skipped-fibre record (k={k15})")
    ax_c.set_ylabel("Pair index (integer count)")
    ax_c.set_title(
        f"(c) ERRATUM: archived = true first zero + {offsets[0]} on "
        f"{len(erratum)}/{len(erratum)} rows", loc="left", fontsize=12, pad=8,
    )
    ax_c.legend(loc="lower right", frameon=True, edgecolor="black", fancybox=False,
                fontsize=8.2, framealpha=1)
    ax_c.text(0.02, 0.04, "Use the zero in after_1…after_14, not the archived field.",
              transform=ax_c.transAxes, fontsize=8.3, va="bottom")

    fig.suptitle("Exact fibre closures: non-controls empty; adaptive ties total applied pairs",
                 fontsize=17, x=0.02, ha="left")
    fig.text(0.02, 0.002,
             "COMPUTATION • finite archived fibres only • exact integer observations and raw points; no smoothing • "
             "input paths + SHA-256 in the caption and PNG metadata",
             fontsize=9, ha="left", va="bottom")

    # Exact plotted coordinates travel inside the PNG for independent audit.
    plot_data = {
        "panel_a_fixed": [{**{k: v for k, v in c.items() if k not in ("sequence",)},
                           "positive_stage": positive_xy(c)[0],
                           "positive_survivors": positive_xy(c)[1],
                           "zero_rail_axis_fraction": fixed_zero_rail_fraction}
                          for c in all_fixed],
        "panel_a_adaptive": [{**{k: v for k, v in c.items() if k not in ("sequence",)},
                              "positive_stage": positive_xy(c)[0],
                              "positive_survivors": positive_xy(c)[1],
                              "zero_rail_axis_fraction": adaptive_zero_rail_fraction}
                             for c in adaptive_curves],
        "panel_b_scan_paths": scan_paths,
        "panel_b_totals": {"pairs": total_pairs, "scans": total_scans,
                           "outcomes": dict(outcomes)},
        "panel_c_erratum": erratum,
    }
    metadata = {
        "Title": "P2 exact collapse curves, adaptive scan paths, and archived +1 erratum",
        "Grade": "COMPUTATION",
        "InputSHA256": json.dumps(INPUT_SHA, sort_keys=True),
        "InputAbsolutePaths": json.dumps(INPUT_ABSOLUTE, sort_keys=True),
        "SourceData": json.dumps(plot_data, sort_keys=True, separators=(",", ":")),
    }
    fig.savefig(png_path, dpi=200, metadata=metadata)
    plt.close(fig)

    input_rows = "\n".join(
        f"| `{name}` | `{INPUT_SHA[name]}` |" for name in DATA_FILES
    )
    initial_note = (f"The common initial window charge is {next(iter(initial_charges))} scan passes per arm."
                    if len(initial_charges) == 1 else
                    "Initial per-fibre window charges are recovered individually and asserted equal between arms.")
    ragged_capacity = [c for c in capacity if c["missing_trailing_cell"] is not None]
    missing_cells = sorted({c["missing_trailing_cell"] for c in ragged_capacity})
    ragged_note = (f"**Archive-format caveat:** {len(ragged_capacity)} already-empty capacity rows omit "
                   f"{', '.join(missing_cells)} post-zero padding. Their remaining fields are re-aligned by header "
                   "position and the missing cell is never imputed; every plotted trace reaches zero before it."
                   if ragged_capacity else "All capacity rows are rectangular.")
    caption = f"""# P2 — The collapse curves

![P2 collapse curves]({PLATE}.png)

**Grade: COMPUTATION.** Scope is only the {len(all_fixed)} fixed archived traces in panel (a)
({len(capacity)} at k={k15} from the capacity file, {len(skipped)} skipped k={k15} fibres,
and {len(curves16)} at k={k16}), the {len(adaptive_curves)} adaptive overlays on the skipped fibres,
and their fixed/adaptive scan accounting. No theorem, extrapolation, h(N), or prize claim is made.

{ragged_note}

## What is true

- **Panel (a):** every non-control trace reaches an exact zero; the control {control['fiber']}
  retains {control['sequence'][-1]} survivor through pair {len(control['sequence']) - 1}. All positive observations are plotted
  at integer pair indices as raw points on a logarithmic axis. Padding after termination is not
  drawn as extra applied work. The x-marks and open triangles below the log data are exact-zero
  rails, not invented logarithmic ordinates. Fixed skipped-fibre and adaptive curves share colour.
- **Panel (b):** adaptive and fixed both apply {total_pairs['fixed']} pairs in total; per fibre,
  adaptive is fewer on {outcomes['ADAPTIVE_FEWER']}, more on {outcomes['ADAPTIVE_MORE']}, and equal
  on {outcomes['EQUAL_PAIRS']}. This is the pair-count TIE. Their terminal scan_passes totals are
  {total_scans['fixed']} fixed and {total_scans['adaptive']} adaptive, so scan cost is not called a tie.
  Curves are cumulative sums of per-stage `scan_passes`. {initial_note} Every recovered
  cumulative endpoint is asserted equal to `adaptive_per_fiber.csv`.
- **Panel (c), ERRATUM:** for all {len(erratum)} skipped rows, the archived `pairs_to_empty`
  is the true first-zero pair index + {offsets[0]}. The true index is computed from the first zero
  in `after_1_pairs` through `after_{len(after_columns(skipped_rows))}_pairs`; the erroneous archived
  field is drawn separately in red. The survivor cells themselves are cross-checked against the
  fixed adaptive-comparator arm.

No smoothing, fitted curve, interpolated observation, or hand-entered data array is used.
Step lines in panel (c) merely connect discrete records and carry raw point markers.
The PNG embeds all plotted coordinates in its `SourceData` JSON metadata and all input hashes
in `InputSHA256`.

## Inputs and SHA-256

| Project-relative input | SHA-256 |
|---|---|
{input_rows}

The generator prints each absolute input path and full SHA-256 when run. Source CSV row numbers
are included in the embedded panel (a) data. The script asserts the k={k16} CSV/JSON equality,
all fixed/archive survivor identities, adaptive/fixed first-zero totals, pair outcome labels,
scan-stage continuity, and terminal scan arithmetic before rendering.

## Reproduction and integrity

Run `python3 {PLATE}.py --output-dir NEW_DIRECTORY`. Outputs are created with a strict
no-overwrite guard. From that new directory, run `sha256sum -c SHA256SUMS_m2`.
The default output is `results/figures/` beneath this member's directory. The generated PNG is
200 dpi; its geometry remains legible when reduced to 1600×1000.

NEEDS: Hall-monitor isolated rerun, source-hash verification, and at least ten direct PNG-metadata/source spot-checks before acceptance.
FOR THE OWNER: The visible findings are scoped collapse, an exact {total_pairs['fixed']}/{total_pairs['adaptive']} applied-pair tie with separate scan totals, and a uniform archived +{offsets[0]} indexing erratum—not a general bound.
"""
    caption_path.write_text(caption, encoding="utf-8")

    if output_script != source_script:
        output_script.write_bytes(source_script.read_bytes())

    script_hash = digest_file(output_script)
    png_hash = digest_file(png_path)
    caption_hash = digest_file(caption_path)
    index = f"""# Figure index — m2-owned entry

| Plate | What is true | Grade | Generator | PNG | Caption | Inputs + SHA-256 |
|---|---|---|---|---|---|---|
| P2 — collapse curves | {len(all_fixed)} fixed traces plus {len(adaptive_curves)} adaptive overlays; pair totals {total_pairs['fixed']}/{total_pairs['adaptive']}; uniform archived +{offsets[0]} erratum | COMPUTATION | `{output_script.name}` (`{script_hash}`) | `{png_path.name}` (`{png_hash}`) | `{caption_path.name}` (`{caption_hash}`) | {'<br>'.join(f'`{name}` — `{INPUT_SHA[name]}`' for name in DATA_FILES)} |

This is the m2-owned index shard for aggregation into the project-wide master index.
Every observation is generated from the inputs above; see the caption for exact scope.
"""
    index_path.write_text(index, encoding="utf-8")
    index_hash = digest_file(index_path)

    manifest_entries = [
        (output_script.name, script_hash),
        (png_path.name, png_hash),
        (caption_path.name, caption_hash),
        (index_path.name, index_hash),
    ]
    manifest_path.write_text("".join(f"{digest}  {name}\n" for name, digest in manifest_entries),
                             encoding="utf-8")
    for path in (output_script, png_path, caption_path, index_path, manifest_path):
        print(f"OUTPUT path={path.resolve()} SHA256={digest_file(path)}", flush=True)
    print(f"PASS P2 generated {len(all_fixed)} fixed + {len(adaptive_curves)} adaptive traces; "
          f"{len(scan_paths)} scan paths; {len(erratum)} erratum rows", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path,
                        default=Path(__file__).resolve().parent,
                        help="new output directory (default: directory containing this script)")
    args = parser.parse_args()
    try:
        main(args.output_dir.resolve())
    except Exception as exc:
        print(f"FAIL P2: {type(exc).__name__}: {exc}", file=sys.stderr, flush=True)
        raise
