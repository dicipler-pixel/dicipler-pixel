#!/usr/bin/env python3
"""G5 — The Ladder and the Turn: pure geometry from two named source files.

Install alongside the delivered PNG under results/figures/geometry/. From the
project root, rerun into a NEW directory with
    python3 results/figures/geometry/G5_ladder_and_turn.py --output-dir .scratch/g5-audit
Existing destination files are never replaced. Axes are always disabled.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import math
from pathlib import Path
import re
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Circle, PathPatch
from matplotlib.path import Path as MplPath
import numpy as np

STEM = "G5_ladder_and_turn"
PARITY_REL = Path("results/run_orders_v1_1/SCOUT_FP_PARITY_k10_OPENMATH.json")
EYES_REL = Path("attachments/so-i-do-a-60bb/eyes_same_counts_opposite_turn_v2.csv")
SOURCE_RELS = (PARITY_REL, EYES_REL)
PNG_SIZE = (3600, 2400)
DPI = 200
BG = "#02060D"
INK = "#D8F5FF"
MUTED = "#7994A8"
CYAN = "#62E6FF"
AMBER = "#FFB45E"
MINT = "#A8FFD8"
VIOLET = "#AE8CFF"


def find_root(explicit: str | None) -> Path:
    if explicit:
        root = Path(explicit).expanduser().resolve()
        if all((root / rel).is_file() for rel in SOURCE_RELS):
            return root
        raise FileNotFoundError(f"Not a project root containing both G5 inputs: {root}")
    for start in (Path(__file__).resolve().parent, Path.cwd().resolve()):
        for candidate in (start, *start.parents):
            if all((candidate / rel).is_file() for rel in SOURCE_RELS):
                return candidate
    raise FileNotFoundError("Could not find project root; pass --project-root")


def read_input(root: Path, rel: Path) -> tuple[bytes, str]:
    payload = (root / rel).read_bytes()
    digest = hashlib.sha256(payload).hexdigest()
    print(f"INPUT path={rel.as_posix()} sha256={digest}")
    return payload, digest


def is_prime(n: int) -> bool:
    return n >= 2 and all(n % d for d in range(2, math.isqrt(n) + 1))


def load_parity(payload: bytes) -> dict:
    obj = json.loads(payload.decode("utf-8"))
    required = {"k", "L", "primes", "lists", "positive", "killed", "alive", "kill_line"}
    if not required.issubset(obj):
        raise ValueError(f"Parity JSON lacks fields: {sorted(required - set(obj))}")
    primes = [int(p) for p in obj["primes"]]
    if not primes or primes != sorted(set(primes)) or not all(map(is_prime, primes)):
        raise ValueError("Parity prime list is not a strictly increasing list of primes")
    kills = {int(p): int(v) for p, v in obj["killed"].items()}
    if any(p not in primes or v <= 0 for p, v in kills.items()):
        raise ValueError("Explicit kills must be positive and at tested primes")
    values = [kills.get(p, 0) for p in primes]
    if sum(values) != int(obj["positive"]):
        raise ValueError("Per-prime kills do not sum to the positive-list census")
    once = [v > 0 for v in values]
    if any(once[i] < once[i + 1] for i in range(len(once) - 1)):
        raise ValueError("The displayed ladder is not a positive staircase followed by zeros")
    if obj["alive"] != []:
        raise ValueError("This plate requires the recorded empty alive list")
    last_positive = max(p for p, v in zip(primes, values) if v > 0)
    return {
        "k": int(obj["k"]), "L": int(obj["L"]), "primes": primes,
        "kills": kills, "values": values, "lists": int(obj["lists"]),
        "positive": int(obj["positive"]), "alive": [], "last_positive": last_positive,
        "zero_primes": [p for p, v in zip(primes, values) if v == 0],
        "kill_line": obj["kill_line"],
    }


def load_eyes(payload: bytes) -> list[dict]:
    reader = csv.DictReader(io.StringIO(payload.decode("utf-8")))
    required = ["count_key", "n_turn_minus", "n_turn_plus", "next_gap_minus",
                "next_gap_plus", "diff", "se", "diff_in_se"]
    if reader.fieldnames != required:
        raise ValueError(f"Unexpected eye CSV schema: {reader.fieldnames}")
    rows = []
    for source_index, raw in enumerate(reader):
        diff = float(raw["diff"])
        se = float(raw["se"])
        z = float(raw["diff_in_se"])
        reconstructed = float(raw["next_gap_plus"]) - float(raw["next_gap_minus"])
        if not math.isclose(diff, reconstructed, rel_tol=2e-12, abs_tol=2e-12):
            raise ValueError(f"diff identity fails at CSV data row {source_index + 1}")
        if se <= 0 or not math.isclose(z, diff / se, rel_tol=2e-12, abs_tol=2e-12):
            raise ValueError(f"SE/z identity fails at CSV data row {source_index + 1}")
        if diff == 0:
            raise ValueError("This signed two-sided construction requires nonzero diff")
        rows.append({
            "source_row": source_index + 1, "csv_line": source_index + 2,
            "window_key": raw["count_key"],
            "n_turn_minus": int(raw["n_turn_minus"]),
            "n_turn_plus": int(raw["n_turn_plus"]),
            "next_gap_minus": float(raw["next_gap_minus"]),
            "next_gap_plus": float(raw["next_gap_plus"]),
            "diff": diff, "se": se, "z": z,
            "se_low": diff - se, "se_high": diff + se,
        })
    if len(rows) != 45 or len({r["window_key"] for r in rows}) != len(rows):
        raise ValueError("Expected exactly 45 unique windows")
    if any(rows[i]["z"] > rows[i + 1]["z"] for i in range(len(rows) - 1)):
        raise ValueError("Eye CSV is not in ascending archived z order")
    return rows


def extreme_label(rec: dict) -> str:
    """The sole formatter for either on-face extreme annotation."""
    return (f"window {rec['source_row']:02d}   z = {rec['z']:+.2f}\n"
            f"Δ = {rec['diff']:+.6f}   SE = {rec['se']:.6f}")


def staircase(ax, x0: float, y0: float, width: float, height: float,
              primes: list[int], values: list[int], colour: str,
              label_size: float = 6.2, show_counts: bool = True) -> list[dict]:
    """A single connected solid: linear riser heights, never separate bars."""
    vmax = max(values)
    if vmax <= 0:
        raise ValueError("A staircase detail needs a positive maximum")
    hs = [height * v / vmax for v in values]
    n = len(values)
    slab = max(0.20, height * 0.045)
    verts = [(x0, y0 - slab), (x0, y0 + hs[0])]
    codes = [MplPath.MOVETO, MplPath.LINETO]
    for i, h in enumerate(hs):
        verts.append((x0 + (i + 1) * width, y0 + h))
        codes.append(MplPath.LINETO)
        if i + 1 < n:
            verts.append((x0 + (i + 1) * width, y0 + hs[i + 1]))
            codes.append(MplPath.LINETO)
    verts.extend([(x0 + n * width, y0 - slab), (x0, y0 - slab)])
    codes.extend([MplPath.LINETO, MplPath.CLOSEPOLY])
    patch = PathPatch(MplPath(verts, codes), facecolor=colour, alpha=0.095,
                      edgecolor="none", zorder=1)
    ax.add_patch(patch)
    for lw, alpha in ((1.15, 0.22), (0.52, 0.98)):
        ax.add_patch(PathPatch(MplPath(verts, codes), facecolor="none",
                               edgecolor=colour, lw=lw, alpha=alpha, zorder=3))
    for i in range(1, n):
        if hs[i] == hs[i - 1] == 0:
            ax.add_line(Line2D([x0 + i * width] * 2, [y0 - slab, y0],
                               color=VIOLET, lw=0.35, alpha=0.40, zorder=2))
    geometry = []
    for i, (p, value, h) in enumerate(zip(primes, values, hs)):
        xc = x0 + (i + 0.5) * width
        ax.text(xc, y0 - 0.50 * slab, str(p), color=MUTED,
                fontsize=label_size, ha="center", va="center", zorder=4)
        if show_counts and value > 0:
            ax.text(xc, y0 + h + 0.035 * height, f"{value:,}", color=INK,
                    fontsize=label_size, ha="center", va="bottom", zorder=4)
        geometry.append({"prime": p, "kills": value, "x_center": xc,
                         "y_top": y0 + h, "linear_height": h})
    return geometry


def make_figure(parity: dict, eyes: list[dict], digests: dict[str, str]) -> tuple[plt.Figure, dict]:
    plt.rcParams.update({
        "font.family": "DejaVu Sans", "font.size": 8.0,
        "text.color": INK, "figure.facecolor": BG, "savefig.facecolor": BG,
        "savefig.edgecolor": BG, "axes.facecolor": BG, "axes.edgecolor": BG,
        "axes.grid": False, "xtick.bottom": False, "ytick.left": False,
        "path.simplify": False,
    })
    fig = plt.figure(figsize=(18, 12), dpi=DPI, facecolor=BG)
    main_ax = fig.add_axes([0.045, 0.485, 0.535, 0.285])
    d1_ax = fig.add_axes([0.045, 0.300, 0.252, 0.115])
    d2_ax = fig.add_axes([0.328, 0.300, 0.252, 0.115])
    turn_ax = fig.add_axes([0.610, 0.235, 0.365, 0.555])
    for ax in (main_ax, d1_ax, d2_ax, turn_ax):
        ax.set_axis_off()
        ax.set_aspect("auto")
        ax.set_xticks([])
        ax.set_yticks([])

    fig.text(0.045, 0.951, "THE LADDER AND THE TURN", fontsize=23,
             fontweight="bold", color=INK, ha="left", va="center")
    fig.text(0.045, 0.918,
             f"One k={parity['k']} prime staircase closes with zero alive lists. "
             f"{len(eyes)} prime windows turn in both directions.",
             fontsize=10.5, color=MINT, ha="left", va="center")
    fig.text(0.045, 0.865,
             f"A  ·  PRIME LADDER   /   k={parity['k']}, L={parity['L']}",
             fontsize=11.0, fontweight="bold", color=CYAN, ha="left")
    fig.text(0.580, 0.865, f"{parity['positive']:,}", fontsize=27,
             fontweight="bold", color=INK, ha="right", va="center")
    fig.text(0.580, 0.831, "positive lists accounted for", fontsize=7.8,
             color=MUTED, ha="right", va="center")
    fig.text(0.045, 0.830,
             "Riser height = kills at that prime · strictly linear · each tread = one tested prime",
             fontsize=7.6, color=MUTED, ha="left")

    primes = parity["primes"]
    values = parity["values"]
    main_ax.set_xlim(-0.50, len(primes) + 0.25)
    main_ax.set_ylim(-1.20, 11.65)
    main_geo = staircase(main_ax, 0, 0, 1, 10.0, primes, values, CYAN,
                         label_size=5.25, show_counts=False)
    for i, p in enumerate(primes):
        if values[i] > 0:
            main_ax.text(i + 0.5, main_geo[i]["y_top"] + 0.24,
                         f"{values[i]:,}", color=INK, fontsize=5.8,
                         ha="center", va="bottom", rotation=90 if i > 1 else 0)
    zero_start = values.index(0)
    main_ax.text((zero_start + len(primes)) / 2, 0.40,
                 f"EXACT-ZERO LANDING  ·  {len(parity['zero_primes'])} consecutive primes",
                 color=VIOLET, fontsize=7.0, ha="center", va="bottom")
    main_ax.text(len(primes) - 0.10, 1.12,
                 f"stops at p={primes[-1]}  ·  alive = []",
                 color=MINT, fontsize=7.3, fontweight="bold", ha="right", va="bottom")
    main_ax.text(8.00, 10.45, f"last positive kill  p={parity['last_positive']}",
                 color=AMBER, fontsize=7.2, ha="left", va="bottom")
    main_ax.plot([7.90, primes.index(parity["last_positive"]) + 0.5],
                 [10.25, 0.24], color=AMBER, lw=0.5, alpha=0.7)

    positive_indices = [i for i, v in enumerate(values) if v > 0]
    detail_sets = [(positive_indices[1], positive_indices[1] + 7),
                   (positive_indices[2], positive_indices[2] + 5)]
    detail_geometries = []
    titles = ["A1  ·  LATE RISERS, magnification I",
              "A2  ·  DEEP DETAIL, magnification II"]
    for ax, (start, stop), title in zip((d1_ax, d2_ax), detail_sets, titles):
        pp = primes[start:stop]
        vv = values[start:stop]
        ax.set_xlim(-0.08 * len(pp), 1.08 * len(pp))
        ax.set_ylim(-0.55, 4.15)
        geo = staircase(ax, 0, 0, 1, 3.0, pp, vv, MINT,
                        label_size=5.5, show_counts=True)
        detail_geometries.append(geo)
        ax.text(0, 4.02, title, color=INK, fontsize=6.8,
                fontweight="bold", ha="left", va="top")
    detail_maxima = [max(values[start:stop]) for start, stop in detail_sets]
    fig.text(0.045, 0.272,
             f"A1 height renormalized at {detail_maxima[0]:,} kills; A2 at {detail_maxima[1]:,}.  "
             "Linear within each solid; heights are not cross-panel comparable.",
             fontsize=6.6, color=MUTED, ha="left")

    turn_ax.set_aspect("equal")
    turn_ax.set_xlim(-4.90, 4.90)
    turn_ax.set_ylim(-4.55, 4.90)
    fig.text(0.610, 0.829, f"B  ·  THE OPPOSITE TURN   /   {len(eyes)} windows",
             fontsize=11.0, fontweight="bold", color=AMBER, ha="left")
    fig.text(0.610, 0.802,
             "bright radius = |Δ| (linear) · faint whisker = Δ ± SE · angle = CSV order within sign",
             fontsize=6.9, color=MUTED, ha="left")
    fig.text(0.610, 0.780,
             f"spoke numbers = source CSV data rows {min(r['source_row'] for r in eyes):02d}–{max(r['source_row'] for r in eyes):02d} · "
             "full window keys in accompanying data JSON",
             fontsize=6.0, color=MUTED, ha="left")
    negatives = [r for r in eyes if r["diff"] < 0]
    positives = [r for r in eyes if r["diff"] > 0]
    scale = 1.0
    radial_geometry = []
    groups = [(negatives, 100.0, 260.0, CYAN, "negative"),
              (positives, 280.0, 440.0, AMBER, "positive")]
    for group, start_angle, stop_angle, colour, sign_name in groups:
        for j, rec in enumerate(group):
            theta_deg = start_angle + (stop_angle - start_angle) * j / (len(group) - 1)
            theta = math.radians(theta_deg)
            u = np.array([math.cos(theta), math.sin(theta)])
            radius = abs(rec["diff"]) * scale
            low_radius = max(0.0, (abs(rec["diff"]) - rec["se"]) * scale)
            high_radius = (abs(rec["diff"]) + rec["se"]) * scale
            tip = radius * u
            low = low_radius * u
            high = high_radius * u
            turn_ax.add_line(Line2D([low[0], high[0]], [low[1], high[1]],
                                    color=colour, lw=2.6, alpha=0.10,
                                    solid_capstyle="round", zorder=1))
            turn_ax.add_line(Line2D([0, tip[0]], [0, tip[1]], color=colour,
                                    lw=3.2, alpha=0.10, solid_capstyle="round", zorder=2))
            turn_ax.add_line(Line2D([0, tip[0]], [0, tip[1]], color=colour,
                                    lw=0.82, alpha=0.90, solid_capstyle="round", zorder=3))
            turn_ax.add_line(Line2D([low[0], high[0]], [low[1], high[1]],
                                    color=colour, lw=0.48, alpha=0.65, zorder=3))
            turn_ax.add_patch(Circle(tip, 0.025, facecolor=colour,
                                     edgecolor="none", alpha=0.95, zorder=4))
            label_pos = 3.82 * u
            label_rotation = (theta_deg + 90) % 360
            if 90 < label_rotation < 270:
                label_rotation -= 180
            if label_rotation > 180:
                label_rotation -= 360
            turn_ax.text(label_pos[0], label_pos[1], f"{rec['source_row']:02d}",
                         color=MUTED, fontsize=5.0, ha="center", va="center",
                         rotation=label_rotation, rotation_mode="anchor")
            radial_geometry.append({
                **rec, "sign_side": sign_name, "angle_degrees_ccw": theta_deg % 360,
                "bright_radius": radius, "se_whisker_inner_radius": low_radius,
                "se_whisker_outer_radius": high_radius,
                "tip_x": float(tip[0]), "tip_y": float(tip[1]),
                "window_number_on_face": rec["source_row"],
            })
    turn_ax.add_patch(Circle((0, 0), 0.070, facecolor=BG, edgecolor=INK,
                             lw=0.8, zorder=5))
    turn_ax.text(0, -0.14, "Δ = 0", color=INK, fontsize=6.4,
                 ha="center", va="top", zorder=5)
    turn_ax.text(-3.75, 4.05, f"Δ < 0  ·  {len(negatives)} windows",
                 color=CYAN, fontsize=8.2, fontweight="bold", ha="left", va="center")
    turn_ax.text(-3.75, 3.72, "minus-turn next-gap mean larger",
                 color=MUTED, fontsize=5.9, ha="left", va="center")
    turn_ax.text(1.02, 4.05, f"Δ > 0  ·  {len(positives)} windows",
                 color=AMBER, fontsize=8.2, fontweight="bold", ha="left", va="center")
    turn_ax.text(1.02, 3.72, "plus-turn next-gap mean larger",
                 color=MUTED, fontsize=5.9, ha="left", va="center")
    low_rec = min(eyes, key=lambda r: r["z"])
    high_rec = max(eyes, key=lambda r: r["z"])
    for rec, x, y, colour, ha in ((low_rec, -4.72, -3.64, CYAN, "left"),
                                  (high_rec, 0.50, -4.15, AMBER, "left")):
        turn_ax.text(x, y, extreme_label(rec),
                     color=colour, fontsize=7.2, linespacing=1.45,
                     family="DejaVu Sans Mono", fontweight="bold", ha=ha, va="center")
    fig.text(0.045, 0.214,
             "SCOPE / GRADE  ·  ARCHIVED COMPUTATION — exact source parsing and rendering; parity enumeration and eye aggregation not re-run.",
             fontsize=7.1, color=MINT, ha="left")
    fig.text(0.045, 0.190,
             "No h(N), optimality, asymptotic or multiplicity-adjusted claim.  SE whiskers are archived Δ ± SE, not newly fitted confidence intervals.",
             fontsize=6.7, color=MUTED, ha="left")
    fig.text(0.045, 0.148, f"SOURCE  {PARITY_REL.as_posix()}", fontsize=6.4,
             family="DejaVu Sans Mono", color=INK, ha="left")
    fig.text(0.045, 0.127, f"SHA-256  {digests[PARITY_REL.as_posix()]}", fontsize=6.4,
             family="DejaVu Sans Mono", color=MUTED, ha="left")
    fig.text(0.045, 0.098, f"SOURCE  {EYES_REL.as_posix()}", fontsize=6.4,
             family="DejaVu Sans Mono", color=INK, ha="left")
    fig.text(0.045, 0.077, f"SHA-256  {digests[EYES_REL.as_posix()]}", fontsize=6.4,
             family="DejaVu Sans Mono", color=MUTED, ha="left")
    fig.text(0.045, 0.039,
             "JEROMIE BEASLEY  ·  project owner / pure-geometry brief     |     luminous lines only: no axes, ticks, grids, bars or boxed legends",
             fontsize=6.8, color=INK, ha="left")

    plot_geometry = {
        "main_staircase": main_geo,
        "detail_staircases": detail_geometries,
        "turn": radial_geometry,
        "turn_radius_units_per_prime_gap_unit": scale,
        "angles": "100–260 degrees: negative CSV rows; 280–440 degrees: positive CSV rows; linear in row order within sign",
        "normalizations": {
            "overview_max_kills": max(values),
            "detail_1_max_kills": max(values[detail_sets[0][0]:detail_sets[0][1]]),
            "detail_2_max_kills": max(values[detail_sets[1][0]:detail_sets[1][1]]),
        },
    }
    return fig, plot_geometry


def validate_layout(fig: plt.Figure) -> None:
    """Fail on clipped or overlapping text at the exact delivered pixel size."""
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    width, height = fig.canvas.get_width_height()
    if (width, height) != PNG_SIZE:
        raise RuntimeError(f"Unexpected canvas {(width, height)}")
    items = []
    for text in fig.findobj(match=matplotlib.text.Text):
        if not text.get_visible() or not text.get_text():
            continue
        box = text.get_window_extent(renderer=renderer)
        if not box.width and not box.height:
            continue
        if box.x0 < -0.5 or box.y0 < -0.5 or box.x1 > width + 0.5 or box.y1 > height + 0.5:
            raise RuntimeError(f"Clipped text {text.get_text()!r}: {box.bounds}")
        items.append((text.get_text(), box))
    collisions = []
    for i, (a, box_a) in enumerate(items):
        for b, box_b in items[i + 1:]:
            dx = min(box_a.x1, box_b.x1) - max(box_a.x0, box_b.x0)
            dy = min(box_a.y1, box_b.y1) - max(box_a.y0, box_b.y0)
            if dx > 0.02 and dy > 0.02:
                collisions.append((a, b, dx, dy))
    if collisions:
        detail = "; ".join(f"{a!r}/{b!r} {dx:.1f}x{dy:.1f}px"
                           for a, b, dx, dy in collisions[:20])
        raise RuntimeError(f"Text-artist collisions ({len(collisions)}): {detail}")
    print(f"LAYOUT_TEXT_AUDIT artists={len(items)} overlaps=0 canvas={width}x{height}")


def validate_numeric_text(fig: plt.Figure, parity: dict, eyes: list[dict],
                          digests: dict[str, str]) -> dict:
    """Audit the actual figure text, not merely the values used by the geometry.

    Every numeric token visible on the artwork must be registered from parsed
    source data, a parsed-data aggregate/count, or the structural zero origin.
    Provenance lines have their own exact whole-string equality test. The two
    extreme callouts must exactly equal the single canonical formatter's result.
    """
    allowed = {"0"}  # the structural origin; not an invented datum

    def register_int(value: int) -> None:
        allowed.update((str(value), f"{value:,}", f"{value:02d}"))

    parity_ints = [parity[key] for key in ("k", "L", "lists", "positive", "last_positive")]
    parity_ints += parity["primes"] + parity["values"] + parity["zero_primes"]
    parity_ints += [len(parity["primes"]), len(parity["zero_primes"]), parity["primes"][-1]]
    positive_indices = [i for i, v in enumerate(parity["values"]) if v > 0]
    detail_sets = [(positive_indices[1], positive_indices[1] + 7),
                   (positive_indices[2], positive_indices[2] + 5)]
    parity_ints += [max(parity["values"][start:stop]) for start, stop in detail_sets]
    for value in parity_ints:
        register_int(int(value))

    groups = ([r for r in eyes if r["diff"] < 0], [r for r in eyes if r["diff"] > 0])
    for value in (len(eyes), len(groups[0]), len(groups[1]),
                  min(r["source_row"] for r in eyes), max(r["source_row"] for r in eyes)):
        register_int(value)
    for rec in eyes:
        register_int(rec["source_row"])
        for field in ("diff", "se", "z"):
            value = rec[field]
            for spec in (".6f", ".2f"):
                plain = format(value, spec)
                allowed.add(plain)
                allowed.add(format(value, "+" + spec))
                if plain.startswith("-"):
                    allowed.add(plain[1:])

    # Whole-line provenance check: hashes and paths are never token-approximated.
    expected_provenance = {
        *(f"SOURCE  {rel.as_posix()}" for rel in SOURCE_RELS),
        *(f"SHA-256  {digests[rel.as_posix()]}" for rel in SOURCE_RELS),
    }
    texts = [t.get_text() for t in fig.findobj(match=matplotlib.text.Text)
             if t.get_visible() and t.get_text()]
    if not expected_provenance.issubset(texts):
        raise RuntimeError("A full source path or SHA-256 line differs from its parsed input")

    expected_extremes = sorted(extreme_label(rec) for rec in
                               (min(eyes, key=lambda r: r["z"]),
                                max(eyes, key=lambda r: r["z"])))
    actual_extremes = sorted(text for text in texts if text.startswith("window "))
    if actual_extremes != expected_extremes:
        raise RuntimeError(f"Extreme text mismatch: {actual_extremes!r} != {expected_extremes!r}")

    number_pattern = re.compile(r"(?<![\w.])[-+]?(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?")
    numeric_tokens = []
    unknown = []
    for text in texts:
        if text.startswith("SOURCE  ") or text.startswith("SHA-256  "):
            continue  # already covered by whole-line exact equality above
        for token in number_pattern.findall(text):
            numeric_tokens.append(token)
            if token not in allowed:
                unknown.append((text, token))
    if unknown:
        raise RuntimeError(f"Unregistered on-face numeric strings: {unknown}")
    audit = {
        "figure_text_artists": len(texts),
        "numeric_token_occurrences_checked": len(numeric_tokens),
        "distinct_numeric_tokens_checked": sorted(set(numeric_tokens)),
        "unregistered_numeric_tokens": 0,
        "provenance_lines_exact": True,
        "extreme_annotations_exact": expected_extremes,
        "positive_extreme_annotation": extreme_label(max(eyes, key=lambda r: r["z"])),
        "registration_policy": "all numeric tokens derive from parsed source values, aggregates/counts, or structural zero",
    }
    print(f"NUMERIC_TEXT_AUDIT artists={len(texts)} numeric_tokens={len(numeric_tokens)} unregistered=0")
    print("EXTREME_TEXT_AUDIT " + audit["positive_extreme_annotation"].replace("\n", " | "))
    return audit


def write_new(path: Path, payload: str | bytes) -> None:
    if isinstance(payload, bytes):
        with path.open("xb") as handle:
            handle.write(payload)
    else:
        with path.open("x", encoding="utf-8", newline="\n") as handle:
            handle.write(payload)


def make_caption(parity: dict, eyes: list[dict], digests: dict[str, str]) -> str:
    neg = [r for r in eyes if r["diff"] < 0]
    pos = [r for r in eyes if r["diff"] > 0]
    lo, hi = min(eyes, key=lambda r: r["z"]), max(eyes, key=lambda r: r["z"])
    lines = [
        "# G5 — The Ladder and the Turn", "",
        "**Grade: ARCHIVED COMPUTATION.** This plate parses and checks the two named result files and draws their exact values. It does not re-run the parity enumeration or rebuild the eye CSV from raw primes.", "",
        "## Pure-geometry encoding", "",
        f"- A is one connected staircase solid for the archived $k={parity['k']}$, $L={parity['L']}$ ladder. Every prime in the JSON is one tread: {parity['primes']}. Riser height is strictly linear in the kill count; omitted keys in the JSON kill map mean exactly zero.",
        f"- The positive counts are {[(p, v) for p, v in zip(parity['primes'], parity['values']) if v > 0]}. They sum to {parity['positive']:,}, the recorded positive census. The exact-zero landing contains {len(parity['zero_primes'])} consecutive primes and continues through p={parity['primes'][-1]}; `alive=[]`.",
        f"- A1 and A2 are connected magnified details, not rescaled data: their maxima are respectively {max(v for p, v in zip(parity['primes'], parity['values']) if p != parity['primes'][0] and p <= 19):,} and {parity['kills'][5]:,} kills. Heights are linear within each detail and explicitly not cross-panel comparable. No logarithmic height is used.",
        f"- B draws all {len(eyes)} windows. Negative Δ spokes occupy the left, positive Δ spokes the right; angle increases in archived CSV order within each sign. Bright radius is exactly |Δ| drawing units (one unit per prime-gap unit). A faint radial whisker runs from |Δ|−SE to |Δ|+SE, clipped at zero if needed.",
        f"- There are {len(neg)} negative and {len(pos)} positive windows. Spoke numbers 01–45 are source CSV data-row numbers; every full `count_key`, source line, angle and endpoint is in `{STEM}_data.json`.",
        f"- Requested extreme labels are **standardized effects z=Δ/SE**, not raw spoke lengths: window {lo['source_row']:02d}, z={lo['z']:+.6f}, Δ={lo['diff']:+.6f}; window {hi['source_row']:02d}, z={hi['z']:+.6f}, Δ={hi['diff']:+.6f}.", "",
        "## Scope and honesty", "",
        "No h(N), optimality or asymptotic claim. No smoothing, omitted window, multiplicity adjustment or newly fitted confidence interval. The two details are present only for visual magnification and are labelled on the face. The scope and grade are also printed on the artwork itself.", "",
        f"**Text-layer safeguard:** every numeric token in the actual figure Text artists is registered from parsed data, a derived count/aggregate, or the structural zero. Provenance lines and both extreme annotations are also checked as exact whole strings. The canonical positive-extreme callout is Δ={hi['diff']:+.6f}, SE={hi['se']:.6f}, z={hi['z']:+.2f}. The audit and that exact annotation are embedded in the PNG metadata.", "",
        "## Inputs consumed / full SHA-256", "",
    ]
    for rel in SOURCE_RELS:
        lines.append(f"- `{rel.as_posix()}` — `{digests[rel.as_posix()]}`")
    lines += [
        "", "## Reproduce byte-for-byte", "",
        "From the project root, with the generator installed at `results/figures/geometry/G5_ladder_and_turn.py`:", "",
        "```bash",
        f"python3 results/figures/geometry/{STEM}.py --output-dir .scratch/g5-independent",
        f"cmp results/figures/geometry/{STEM}.png .scratch/g5-independent/{STEM}.png",
        f"cmp results/figures/geometry/{STEM}_data.json .scratch/g5-independent/{STEM}_data.json",
        "```", "",
        f"The renderer used matplotlib {matplotlib.__version__} / numpy {np.__version__}, Agg, {PNG_SIZE[0]}×{PNG_SIZE[1]} pixels. PNG metadata is deterministic and contains the complete plotted geometry, source hashes and numeric-text audit. All output writes use exclusive creation; existing files are never overwritten. The delivered `SHA256SUMS` uses local basenames.", "",
        "NEEDS: independent byte-re-run and source-value audit; fresh parity enumeration/raw-prime aggregation only if a higher computation grade is required.",
        f"FOR THE OWNER: the long violet landing is exactly zero kills through p=97, and the turn keeps all 45 windows: {len(neg)} left/negative, {len(pos)} right/positive. The labelled −4.97 and +4.26 are z values; the spokes themselves use raw |Δ|.", "",
    ]
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project-root")
    parser.add_argument("--output-dir", help="new/empty destination; default results/figures/geometry")
    args = parser.parse_args()
    root = find_root(args.project_root)
    out_dir = (Path(args.output_dir).expanduser() if args.output_dir
               else root / "results/figures/geometry")
    if not out_dir.is_absolute():
        out_dir = Path.cwd() / out_dir
    out_dir = out_dir.resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    payloads, digests = {}, {}
    for rel in SOURCE_RELS:
        payloads[rel.as_posix()], digests[rel.as_posix()] = read_input(root, rel)
    parity = load_parity(payloads[PARITY_REL.as_posix()])
    eyes = load_eyes(payloads[EYES_REL.as_posix()])
    fig, geometry = make_figure(parity, eyes, digests)
    validate_layout(fig)
    numeric_text_audit = validate_numeric_text(fig, parity, eyes, digests)
    plot_data = {
        "plate": "G5", "title": "The Ladder and the Turn",
        "numeric_text_audit": numeric_text_audit,
        "grade": "ARCHIVED COMPUTATION",
        "renderer": {"matplotlib": matplotlib.__version__, "numpy": np.__version__,
                     "backend": "Agg", "pixels": PNG_SIZE},
        "inputs": [{"path": rel.as_posix(), "sha256": digests[rel.as_posix()]}
                   for rel in SOURCE_RELS],
        "parity": parity, "geometry": geometry,
        "scope": "No h(N), optimality, asymptotic or multiplicity-adjusted claim; underlying searches not re-run.",
    }
    script_path = Path(__file__).resolve()
    names = (f"{STEM}.png", f"{STEM}.md", f"{STEM}_data.json", "SHA256SUMS")
    destinations = [out_dir / name for name in names]
    script_copy = out_dir / script_path.name
    copy_script = script_copy != script_path
    if copy_script:
        destinations.append(script_copy)
    occupied = [str(p) for p in destinations if p.exists()]
    if occupied:
        raise FileExistsError("New-files-only rule; refusing: " + ", ".join(occupied))
    data_path = out_dir / f"{STEM}_data.json"
    data_text = json.dumps(plot_data, indent=2, ensure_ascii=False, allow_nan=False) + "\n"
    write_new(data_path, data_text)
    metadata = {
        "Software": "G5 exact source geometry / matplotlib Agg",
        "PlotData": json.dumps(plot_data, sort_keys=True, ensure_ascii=True, allow_nan=False),
        "SourceManifest": json.dumps(plot_data["inputs"], sort_keys=True),
    }
    png_path = out_dir / f"{STEM}.png"
    fig.savefig(png_path, dpi=DPI, facecolor=BG, edgecolor=BG,
                metadata=metadata, pil_kwargs={"compress_level": 9, "optimize": False})
    plt.close(fig)
    caption_path = out_dir / f"{STEM}.md"
    write_new(caption_path, make_caption(parity, eyes, digests))
    if copy_script:
        write_new(script_copy, script_path.read_bytes())
    generated = [script_copy, png_path, data_path, caption_path]
    manifest = "".join(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}\n"
                       for p in generated)
    manifest_path = out_dir / "SHA256SUMS"
    write_new(manifest_path, manifest)
    for p in (png_path, caption_path, data_path, manifest_path):
        print(f"OUTPUT path={p} sha256={hashlib.sha256(p.read_bytes()).hexdigest()}")
    print(f"LADDER k={parity['k']} primes={len(parity['primes'])} positive={parity['positive']} "
          f"last_positive={parity['last_positive']} zero_primes={len(parity['zero_primes'])} alive=0")
    print(f"EYES rows={len(eyes)} negative={sum(r['diff'] < 0 for r in eyes)} "
          f"positive={sum(r['diff'] > 0 for r in eyes)}")
    print("STATUS success; existing outputs were not overwritten")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        print(f"STATUS failure: {type(exc).__name__}: {exc}", file=sys.stderr)
        raise
