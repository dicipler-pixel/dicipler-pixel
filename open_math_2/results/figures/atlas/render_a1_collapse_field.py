#!/usr/bin/env python3
"""A1 — THE COLLAPSE FIELD. Exact, stage-indexed, with no candidate geometry.

Measurements: GAP_09_pairs_k16.csv only.
Run metadata: GAP_09_PREDECLARATION.md and the named closure-engine source.
The default output is the requested project results/figures/atlas directory;
an explicit --output-dir supports isolated rendering and independent audits.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import os
import re
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.colors as mcolors
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import Rectangle, Wedge
import numpy as np
from PIL import Image

W, H = 1080, 1350
FIBER_DEFAULT = "71-75-85"
CURRENT_DEFAULT = 10
ORANGE = "#ffad66"
WHITE = "#f2f5f7"
MUTED = "#8d99a6"
DIM = "#3b4754"
CYAN = "#7de8f2"


def find_project_root() -> Path:
    here = Path(__file__).resolve()
    for p in here.parents:
        if (p / "results/run_orders_v1_1/GAP_09_pairs_k16.csv").is_file():
            return p
    raise FileNotFoundError("Cannot locate project root containing GAP_09_pairs_k16.csv")


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def atomic_write(path: Path, data: bytes) -> None:
    tmp = path.with_name(path.name + ".tmp")
    with tmp.open("wb") as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, path)


def comma(n: int) -> str:
    return f"{n:,}"


def scientific(n: int) -> str:
    return f"$10^{{{int(round(math.log10(n)))}}}$"


def load_data(csv_path: Path, predecl_path: Path, engine_path: Path,
              fiber: str, current: int):
    with csv_path.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    matches = [r for r in rows if r["fiber"] == fiber]
    if len(matches) != 1:
        raise ValueError(f"Expected exactly one CSV row for {fiber!r}; found {len(matches)}")
    row = matches[0]
    stages = list(range(15))
    survivors = [int(row["window_only"])] + [int(row[f"after_{s}_pairs"]) for s in range(1, 15)]
    first_zero = next(s for s in range(1, 15) if survivors[s] == 0)
    if int(row["pairs_to_empty"]) != first_zero:
        raise ValueError("GAP_09 convention check failed: pairs_to_empty is not first-zero")
    if not 0 <= current <= 14:
        raise ValueError("current stage must be in 0..14")
    eliminated = [int(row["candidates"]) - survivors[0]] + [survivors[s - 1] - survivors[s] for s in range(1, 15)]
    if any(v < 0 for v in eliminated):
        raise ValueError("Non-monotone survivor census")
    predecl = predecl_path.read_text(encoding="utf-8")
    m = re.search(r"Marks k=(\d+), test fibers at D=(\d+)", predecl)
    if not m:
        raise ValueError("Could not read k and D from frozen pre-declaration")
    k, diameter = map(int, m.groups())
    if f"k{k}" not in csv_path.name:
        raise ValueError("CSV filename k suffix disagrees with pre-declaration")
    scan_match = re.search(r"(exact global two-scan disk engine)", predecl)
    if not scan_match:
        raise ValueError("Two-scan engine declaration not found")
    provenance = []
    for role, path in [("measurements", csv_path), ("run_metadata", predecl_path), ("engine_source", engine_path)]:
        provenance.append({"role": role, "path": str(path), "sha256": sha256(path)})
    source_columns = {"candidates": "candidates", "survivors[0]": "window_only",
                      "pairs_to_empty_first_zero": "pairs_to_empty",
                      "prediction_frozen": "prediction", "E": "E"}
    source_columns.update({f"survivors[{s}]": f"after_{s}_pairs" for s in range(1, 15)})
    values = {
        "fiber": fiber,
        "declared_test_fibers": len(rows),
        "k": k,
        "D": diameter,
        "selected_stage": current,
        "stages": stages,
        "survivors": survivors,
        "eliminated_at_stage": eliminated,
        "plotted_arrays": {"stages": stages, "survivors": survivors,
                           "eliminated_at_stage": eliminated},
        "plotted_values": [{"stage": s, "survivors": n,
                            "source_column": source_columns[f"survivors[{s}]"]}
                           for s, n in zip(stages, survivors)],
        "source_row_selector": {"fiber": fiber},
        "source_columns": source_columns,
        "candidates": int(row["candidates"]),
        "window_only": int(row["window_only"]),
        "pairs_to_empty_first_zero": int(row["pairs_to_empty"]),
        "prediction_frozen": float(row["prediction"]),
        "E": float(row["E"]),
        "scan_model": scan_match.group(1),
        "input_provenance": provenance,
    }
    return row, values


def stage_hue(stage: int) -> float:
    # A one-way cyan→blue→violet→magenta scale; orange is reserved for exact law.
    return 0.50 + 0.43 * stage / 14.0


def value_fraction(count: int, vmax: int) -> float:
    if count <= 0:
        return 0.0
    return math.log10(count) / math.log10(vmax)


def stage_colour(stage: int, count: int, vmax: int, floor: float = 0.14) -> tuple[float, float, float]:
    # H is stage, V is a strictly monotonic log-count channel. Floor is display only.
    v = 0.0 if count <= 0 else floor + (1.0 - floor) * value_fraction(count, vmax)
    return tuple(mcolors.hsv_to_rgb((stage_hue(stage), 0.76, v)))


def tpos(count: int) -> float:
    """Plot coordinate for the small law panel: zero has its own baseline."""
    return 0.0 if count == 0 else 1.0 + math.log10(count)


def setup_fonts():
    candidates = [
        "/usr/share/fonts/truetype/lato/Lato-Regular.ttf",
        "/usr/share/fonts/truetype/lato/Lato-Light.ttf",
        "/usr/share/fonts/truetype/lato/Lato-Bold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
    ]
    for p in candidates:
        if Path(p).is_file():
            font_manager.fontManager.addfont(p)
    plt.rcParams.update({
        "font.family": "Lato",
        "text.color": WHITE,
        "axes.labelcolor": MUTED,
        "xtick.color": MUTED,
        "ytick.color": MUTED,
        "figure.facecolor": "black",
        "axes.facecolor": "black",
        "savefig.facecolor": "black",
        "axes.unicode_minus": False,
    })


def glow_line(ax, x, y, colour, core=1.2, zorder=8):
    for lw, alpha in [(9.0, 0.025), (5.0, 0.045), (2.8, 0.09)]:
        ax.plot(x, y, color=colour, lw=lw, alpha=alpha, solid_capstyle="round", zorder=zorder - 1)
    ax.plot(x, y, color=colour, lw=core, alpha=0.95, solid_capstyle="round", zorder=zorder)


def render(values: dict, output_png: Path):
    setup_fonts()
    stages = np.array(values["stages"], dtype=int)
    survivors = np.array(values["survivors"], dtype=np.int64)
    eliminated = np.array(values["eliminated_at_stage"], dtype=np.int64)
    current = values["selected_stage"]
    vmax = int(survivors.max())
    current_n = int(survivors[current])
    empty = values["pairs_to_empty_first_zero"]

    fig = plt.figure(figsize=(W / 100, H / 100), dpi=100, facecolor="black")

    fig.text(0.058, 0.965, "S I D O N   R E C I P R O C A L   A T L A S", color=CYAN,
             fontsize=10.5, fontweight="bold", va="top")
    fig.text(0.942, 0.965, "A1  /  CLOSURE FIELD", color=MUTED, fontsize=9,
             family="DejaVu Sans Mono", ha="right", va="top")
    fig.text(0.058, 0.928, f"{comma(values['candidates'])} candidates.", color=WHITE,
             fontsize=29, fontweight="bold", va="top")
    fig.text(0.058, 0.891, f"{empty} pair-tests. Zero survivors.", color=WHITE,
             fontsize=29, fontweight="bold", va="top")
    fig.text(0.058, 0.855,
             f"FIBER {values['fiber'].replace('-', ' · ')}   /   k = {values['k']}   /   EXACT INTEGER CLOSURE",
             color=MUTED, fontsize=10.5, family="DejaVu Sans Mono", va="top")
    fig.lines.append(plt.Line2D([0.058, 0.15], [0.836, 0.836], transform=fig.transFigure,
                                color=CYAN, lw=1.5))

    fig.text(0.058, 0.804, comma(current_n), fontsize=65, color=WHITE,
             fontweight=250, va="top")
    fig.text(0.060, 0.733, "S U R V I V O R S", color=CYAN, fontsize=11.5,
             fontweight="bold", va="top")
    state_line = f"PAIR {current} OF 14   ·   {comma(int(eliminated[current]))} REMOVED BY THIS CUT"
    if current == 0:
        state_line = f"WINDOW ONLY   ·   {comma(int(eliminated[current]))} REMOVED BY WINDOW"
    fig.text(0.060, 0.710, state_line, color=MUTED, fontsize=10.5,
             family="DejaVu Sans Mono", va="top")
    fig.text(0.800, 0.789, "INSTANT / EXACT CENSUS", color=MUTED, fontsize=8.5,
             family="DejaVu Sans Mono", ha="right", va="top")
    fig.text(0.800, 0.768, f"FIRST ZERO  →  PAIR {empty}", color=WHITE, fontsize=11,
             family="DejaVu Sans Mono", ha="right", va="top")
    fig.text(0.800, 0.747, f"FROZEN E  =  {values['E']:+.2f}", color=MUTED, fontsize=9.5,
             family="DejaVu Sans Mono", ha="right", va="top")

    fig.text(0.058, 0.696, "THE COLLAPSE FIELD", color=WHITE, fontsize=12,
             fontweight="bold", va="top")
    fig.text(0.058, 0.676,
             "x = applied pair index   ·   y = survivor census (log above 1)   ·   each column = one exact census",
             color=MUTED, fontsize=8.9, va="top")

    ax = fig.add_axes([0.066, 0.408, 0.725, 0.245])
    ax.set_facecolor("black")
    ax.set_yscale("symlog", linthresh=1, linscale=1.0, base=10)
    ax.set_ylim(0, 7.5e8)
    ax.set_xlim(-0.72, 14.72)
    ax.set_xticks(stages)
    ax.set_xticklabels(["W" if s == 0 else str(s) for s in stages], fontsize=8.5,
                       family="DejaVu Sans Mono")
    yt = [0, 1, 10**2, 10**4, 10**6, 10**8]
    ax.set_yticks(yt)
    ax.set_yticklabels(["0"] + [scientific(v) for v in yt[1:]], fontsize=8.5)
    ax.set_xlabel("APPLIED PAIR INDEX     /     W = WINDOW ONLY", fontsize=8.5,
                  color=MUTED, labelpad=9, family="DejaVu Sans Mono")
    ax.set_ylabel("SURVIVORS  /  CANDIDATES", fontsize=8.5, color=MUTED,
                  labelpad=11, family="DejaVu Sans Mono")
    ax.grid(axis="y", color="#23313d", lw=0.55, alpha=0.65)
    ax.set_axisbelow(True)
    for spine in ax.spines.values():
        spine.set_visible(False)
    ax.tick_params(axis="both", length=0, pad=6)

    width = 0.72
    for s, n in zip(stages, survivors):
        s, n = int(s), int(n)
        if n == 0:
            ax.scatter([s], [0], s=37, facecolors="black", edgecolors=[DIM],
                       linewidths=1.0, zorder=9)
            ax.text(s, 0.065, "EMPTY", ha="center", va="bottom", fontsize=6.5,
                    color=MUTED, family="DejaVu Sans Mono", zorder=10)
            continue
        rgb = stage_colour(s, n, vmax)
        rect = Rectangle((s - width / 2, 0), width, n, facecolor=rgb,
                         edgecolor="none", alpha=1.0, zorder=3)
        ax.add_patch(rect)
        for dx in np.linspace(-width * 0.42, width * 0.42, 11):
            ax.plot([s + dx, s + dx], [0, n], color=rgb, lw=0.35, alpha=0.23, zorder=4)
        edge = mcolors.hsv_to_rgb((stage_hue(s), 0.48, 1.0))
        glow_line(ax, [s - width / 2, s + width / 2], [n, n], edge, core=0.8, zorder=7)
        if s == current:
            ax.add_patch(Rectangle((s - width / 2, 0), width, n, facecolor="none",
                                   edgecolor=WHITE, lw=0.75, alpha=0.8, zorder=10))
            ax.annotate(f"PAIR {s}\n{comma(n)}", xy=(s, n), xytext=(s + 0.25, n * 4.0),
                        color=WHITE, fontsize=8.2, family="DejaVu Sans Mono",
                        ha="left", va="center",
                        arrowprops=dict(arrowstyle="-", color=ORANGE, lw=0.8), zorder=12)
        elif s in (0, 12):
            ax.text(s, n * 1.35, comma(n), ha="center", va="bottom", fontsize=7.1,
                    color=MUTED, family="DejaVu Sans Mono")

    cax = fig.add_axes([0.835, 0.453, 0.105, 0.190])
    vals = np.linspace(0, 1, 320)
    counts = 10 ** (vals * math.log10(vmax))
    legend = np.ones((len(vals), 15, 3))
    for j in range(15):
        for i, c in enumerate(counts):
            legend[i, j] = stage_colour(j, int(c), vmax)
    cax.imshow(legend, origin="lower", aspect="auto", interpolation="nearest",
               extent=[0, 14, 0, math.log10(vmax)])
    cax.set_xticks([0, 7, 14])
    cax.set_xticklabels(["0", "7", "14"], fontsize=7, family="DejaVu Sans Mono")
    cax.set_yticks([0, 2, 4, 6, 8])
    cax.set_yticklabels([scientific(10**i) for i in [0, 2, 4, 6, 8]], fontsize=7)
    cax.yaxis.tick_right()
    cax.tick_params(length=0, pad=4)
    for spine in cax.spines.values():
        spine.set_visible(False)
    cax.set_xlabel("PAIR-TEST HUE", fontsize=7.2, color=MUTED, labelpad=7,
                   family="DejaVu Sans Mono")
    cax.set_title("BRIGHTNESS = SURVIVORS\nlog candidates", color=WHITE, fontsize=8.2,
                  pad=10, family="DejaVu Sans Mono")

    fig.text(0.058, 0.350, "THE EXACT DECAY / CENSUS LAW", color=WHITE, fontsize=11,
             fontweight="bold", va="top")
    fig.text(0.058, 0.330, "Orange is the law. The dot is pair " + str(current) + ". No smoothing; zero has its own floor.",
             color=MUTED, fontsize=8.6, va="top")
    lax = fig.add_axes([0.066, 0.158, 0.495, 0.145])
    ylaw = np.array([tpos(int(n)) for n in survivors])
    lax.set_facecolor("black")
    lax.set_xlim(-0.6, 14.6)
    lax.set_ylim(-0.35, 10.2)
    lax.fill_between(stages, 0, ylaw, color=ORANGE, alpha=0.045, zorder=1)
    for lw, alpha in [(10, 0.025), (5, 0.06)]:
        lax.plot(stages, ylaw, color=ORANGE, lw=lw, alpha=alpha, zorder=2)
    lax.plot(stages, ylaw, color=ORANGE, lw=1.55, zorder=4)
    lax.scatter(stages, ylaw, s=17, color=ORANGE, edgecolors="black", linewidths=0.5, zorder=5)
    for sz, alpha in [(140, 0.04), (90, 0.09)]:
        lax.scatter([current], [ylaw[current]], s=sz, color=ORANGE, alpha=alpha, zorder=6)
    lax.scatter([current], [ylaw[current]], s=72, color=ORANGE, edgecolors=WHITE,
                linewidths=1.0, zorder=8)
    lax.annotate(f"{comma(current_n)}  /  PAIR {current}", (current, ylaw[current]),
                 xytext=(current + 0.75, ylaw[current] + 1.45), color=WHITE,
                 family="DejaVu Sans Mono", fontsize=7.7,
                 arrowprops=dict(arrowstyle="-", color=ORANGE, lw=0.7))
    lax.set_xticks([0, 2, 4, 6, 8, 10, 12, 14])
    lax.set_xticklabels(["W", "2", "4", "6", "8", "10", "12", "14"], fontsize=7.5,
                        family="DejaVu Sans Mono")
    lawticks = [0, 1, 3, 5, 7, 9]
    lax.set_yticks(lawticks)
    lax.set_yticklabels(["0", scientific(1), scientific(100), scientific(10000),
                         scientific(1000000), scientific(100000000)], fontsize=7.2)
    lax.grid(axis="y", color="#23313d", lw=0.5, alpha=0.6)
    lax.set_axisbelow(True)
    lax.tick_params(length=0, pad=5)
    for spine in lax.spines.values():
        spine.set_visible(False)
    lax.set_xlabel("APPLIED PAIR INDEX", fontsize=7.5, color=MUTED,
                   family="DejaVu Sans Mono", labelpad=7)
    lax.set_ylabel("SURVIVORS / log + zero floor", fontsize=7.5, color=MUTED,
                   family="DejaVu Sans Mono", labelpad=8)

    wax = fig.add_axes([0.626, 0.280, 0.115, 0.115])
    wax.set_aspect("equal")
    wax.axis("off")
    for s in range(15):
        rgb = tuple(mcolors.hsv_to_rgb((stage_hue(s), 0.76, 0.95)))
        wax.add_patch(Wedge((0, 0), 1.0, 90 - (s + 1) * 24, 90 - s * 24,
                            width=0.30, facecolor=rgb, edgecolor="black", lw=0.5))
        a = math.radians(90 - (s + 0.5) * 24)
        wax.text(0.84 * math.cos(a), 0.84 * math.sin(a), "W" if s == 0 else str(s),
                 color="black", fontsize=5.1, ha="center", va="center", fontweight="bold")
    wax.text(0, 0.07, "HUE", ha="center", va="center", color=WHITE, fontsize=7.5,
             fontweight="bold")
    wax.text(0, -0.13, "KILL STAGE", ha="center", va="center", color=MUTED, fontsize=5.5,
             family="DejaVu Sans Mono")
    wax.set_xlim(-1.15, 1.15)
    wax.set_ylim(-1.15, 1.15)
    zero_stages = "–".join(map(str, [int(stages[i]) for i in np.flatnonzero(survivors == 0)]))
    fig.text(0.626, 0.281, f"W = window only · {zero_stages} = zero", color=MUTED, fontsize=6.8,
             family="DejaVu Sans Mono")

    px, py = 0.780, 0.350
    fig.text(px, py, "FIXED RUN PARAMETERS", color=WHITE, fontsize=8.5,
             fontweight="bold", va="top")
    params = [
        ("k", f"{values['k']} marks"),
        ("D", str(values["D"])),
        ("candidates", comma(values["candidates"])),
        ("scans", "two · exact global"),
        ("engine", values["input_provenance"][2]["sha256"][:8] + "…"),
        ("selected", "pair " + str(current)),
    ]
    for i, (key, val) in enumerate(params):
        y = py - 0.024 - i * 0.020
        fig.text(px, y, key.upper(), color=MUTED, fontsize=7.3,
                 family="DejaVu Sans Mono", va="top")
        fig.text(0.942, y, val, color=WHITE, fontsize=7.3,
                 family="DejaVu Sans Mono", va="top", ha="right")

    fig.text(0.058, 0.113,
             f"EXACT INTEGER CLOSURE  ·  {values['declared_test_fibers']} DECLARED D={values['D']} FIBERS; ONE SHOWN  ·  SEARCH-EFFICIENCY RESULT  ·  NO BOUND CLAIMED",
             color=CYAN, fontsize=8.0, family="DejaVu Sans Mono", va="top")
    caption = (
        f"SCOPE  {values['declared_test_fibers']} declared k={values['k']} test fibers, one draw stream; "
        f"fiber {values['fiber']} shown at pair {current}.  "
        "GRADE  COMPUTATION / exact integer disk closure.\n"
        "FIELD  x is applied pair index (W is window-only); y is the exact survivor census on a symmetric-log axis "
        "(log above 1, zero on its own baseline). Hue identifies the pair-test; brightness is survivor count on the labelled log scale.\n"
        "Columns are censuses, not candidate coordinates. Width and raster lines only separate stages. "
        "No per-candidate positions are stored in the input and none are invented. Zero stages carry no luminous field.\n"
        "The orange raw census points are unsmoothed; straight connectors are not intermediate measurements. "
        "Run metadata (k, D, two-scan model) comes from the frozen pre-declaration; all plotted counts come from the CSV."
    )
    fig.text(0.058, 0.092, caption, color=MUTED, fontsize=7.35, va="top", linespacing=1.42)
    fig.text(0.058, 0.033,
             "Jeromie Beasley — gap-conditioned rows, moving cuts, Face Lab, One Tree, One Ball, Sidon Reciprocal Atlas",
             color=WHITE, fontsize=8.2, va="top")
    src = values["input_provenance"][0]
    fig.text(0.058, 0.014,
             f"SOURCE  results/run_orders_v1_1/GAP_09_pairs_k16.csv  ·  SHA-256 {src['sha256']}",
             color=DIM, fontsize=6.7, family="DejaVu Sans Mono", va="top")

    metadata = {
        "Title": f"A1 exact closure fiber {values['fiber']}",
        "Description": "Exact stage-indexed survivor-count field; no per-candidate geometry.",
        "SourceSHA256": src["sha256"],
        "Software": f"matplotlib {matplotlib.__version__}",
    }
    tmp_png = output_png.with_name(output_png.stem + ".tmp.png")
    try:
        fig.savefig(tmp_png, dpi=100, facecolor="black", edgecolor="none", metadata=metadata)
        plt.close(fig)
        with Image.open(tmp_png) as im:
            if im.size != (W, H):
                raise RuntimeError(f"Bad PNG dimensions: {im.size}")
            if im.getpixel((0, 0))[:3] != (0, 0, 0):
                raise RuntimeError("Canvas is not black at the corner")
        os.replace(tmp_png, output_png)
    finally:
        plt.close(fig)
        if tmp_png.exists():
            tmp_png.unlink()


def make_caption(values: dict, png_sha: str) -> str:
    p = values["input_provenance"]
    stages = values["stages"]
    surv = values["survivors"]
    return f"""# A1 — The Collapse Field

**Fact:** fiber `{values['fiber']}` has {values['candidates']:,} candidates; its first zero is after pair {values['pairs_to_empty_first_zero']}. The selected instant is pair {values['selected_stage']}, with {surv[values['selected_stage']]:,} survivors.

**Scope:** {values['declared_test_fibers']} declared k={values['k']} test fibers at D={values['D']}, one draw stream; one fiber shown. **Grade:** COMPUTATION / exact integer global two-scan disk closure. This is a search-efficiency result, not a bound or a prize claim.

**Axes and channels:** x = applied pair index (W/0 = window-only); y = exact survivor census on a symmetric-log axis (log above 1; zero on a separate baseline). Hue = which pair-test produced the census. Brightness = survivor count, logarithmic, in candidates. Columns are exact censuses; their widths and raster lines are display spacing only. **No per-candidate positions are stored or invented.** The exact-law panel uses raw unsmoothed integers; straight connectors are not intermediate observations.

## Inputs and SHA-256

- Measurements: `{p[0]['path']}`\n  `{p[0]['sha256']}`
- Fixed run metadata only: `{p[1]['path']}`\n  `{p[1]['sha256']}`
- Engine identity only: `{p[2]['path']}`\n  `{p[2]['sha256']}`

All measured counts come from the first input. k, D and the two-scan wording come from the frozen pre-declaration because those fields are absent from the CSV; the engine source supplies only its SHA prefix.

## Exact intermediate array (audit target)

| stage | {stages[0]} (window) | """ + " | ".join(str(s) for s in stages[1:]) + " |\n|---:|---:|" + "---:|" * 14 + "\n| survivors | " + " | ".join(f"{n:,}" for n in surv) + " |\n\n" + f"""Eliminated at selected stage: {values['eliminated_at_stage'][values['selected_stage']]:,}. Frozen prediction: {values['prediction_frozen']:.1f}; E: {values['E']:+.2f}. PNG SHA-256: `{png_sha}`.

## Reproduce

```bash
python3 render_a1_collapse_field.py --output-dir results/figures/atlas
```

The three deliverable paths must be new; the script refuses to overwrite any of them. Use a fresh `--output-dir` for an independent rerun. Each run prints every input path and full SHA-256, then the exact arrays and output hashes.

Jeromie Beasley — gap-conditioned rows, moving cuts, Face Lab, One Tree, One Ball, Sidon Reciprocal Atlas.
"""


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--project-root", type=Path, default=find_project_root())
    ap.add_argument("--output-dir", type=Path,
                    default=find_project_root() / "results/figures/atlas")
    ap.add_argument("--fiber", default=FIBER_DEFAULT)
    ap.add_argument("--current-stage", type=int, default=CURRENT_DEFAULT)
    args = ap.parse_args()
    root = args.project_root.resolve()
    csv_path = root / "results/run_orders_v1_1/GAP_09_pairs_k16.csv"
    predecl_path = root / "results/run_orders_v1_1/GAP_09_PREDECLARATION.md"
    engine_path = root / "results/run_orders_v1_1/staged/gap_disk_audit.cpp"
    out = args.output_dir.resolve()
    out.mkdir(parents=True, exist_ok=True)
    png = out / "A1_collapse_field.png"
    manifest = out / "A1_collapse_field_plotted_values.json"
    caption_path = out / "A1_collapse_field_caption.md"
    targets = [png, manifest, caption_path]
    existing = [str(p) for p in targets if p.exists()]
    if existing:
        raise FileExistsError("Refusing to overwrite existing deliverables: " + ", ".join(existing))

    _, values = load_data(csv_path, predecl_path, engine_path, args.fiber, args.current_stage)
    print("INPUT PROVENANCE (path + SHA-256)", flush=True)
    for item in values["input_provenance"]:
        relative = str(Path(item["path"]).resolve().relative_to(root))
        item["project_relative_path"] = relative
        print(f"INPUT_SHA256 {relative} {item['sha256']}", flush=True)
        print(f"{item['role']}: {item['path']}\n  SHA-256 {item['sha256']}", flush=True)
    values["source"] = {
        "path": values["input_provenance"][0]["project_relative_path"],
        "sha256": values["input_provenance"][0]["sha256"],
        "row_selector": values["source_row_selector"],
        "columns": values["source_columns"],
    }
    print("EXACT ARRAYS", flush=True)
    print(json.dumps({"stages": values["stages"], "survivors": values["survivors"],
                      "eliminated_at_stage": values["eliminated_at_stage"]}, indent=2), flush=True)

    render(values, png)
    values["output_png_sha256"] = sha256(png)
    values["script_path"] = Path(__file__).name
    values["script_sha256"] = sha256(Path(__file__).resolve())
    values["canvas_px"] = [W, H]
    caption_bytes = make_caption(values, values["output_png_sha256"]).encode("utf-8")
    atomic_write(caption_path, caption_bytes)
    values["output_caption_sha256"] = sha256(caption_path)
    manifest_bytes = (json.dumps(values, indent=2, sort_keys=True) + "\n").encode("utf-8")
    atomic_write(manifest, manifest_bytes)
    print(f"OUTPUT: {png}\n  SHA-256 {values['output_png_sha256']}", flush=True)
    print(f"OUTPUT: {manifest}\n  SHA-256 {sha256(manifest)}", flush=True)
    print(f"OUTPUT: {caption_path}\n  SHA-256 {values['output_caption_sha256']}", flush=True)
    print(f"Verified PNG: {W}x{H}; black ground; first zero {values['pairs_to_empty_first_zero']}; selected count {values['survivors'][values['selected_stage']]}.", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
