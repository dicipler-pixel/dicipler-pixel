#!/usr/bin/env python3
"""P5: exact prime-ladder and opposite-turn geometry from named source files.

Default output: the script-local results/figures directory when installed there
(otherwise the project results/figures directory). Existing files are never
replaced. For an isolated audit, pass --output-dir .scratch/p5-audit.
"""
from __future__ import annotations

import argparse
import ast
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
from matplotlib import gridspec
from matplotlib.ticker import FixedLocator, FuncFormatter
import numpy as np

PLATE = "P5"
STEM = "plate_P5_prime_ladder_and_eyes_v3"
MANIFEST_NAME = "SHA256SUMS.m5.v3"
PARITY_REL = Path("results/run_orders_v1_1/SCOUT_FP_PARITY_k10_OPENMATH.json")
ENGINE_REL = Path("results/run_orders_v1_1/staged/SCOUT_FP_PARITY.py")
EYES_REL = Path("attachments/so-i-do-a-60bb/eyes_same_counts_opposite_turn_v2.csv")
SOURCE_RELS = (PARITY_REL, ENGINE_REL, EYES_REL)


def find_root(explicit: str | None) -> Path:
    if explicit:
        root = Path(explicit).expanduser().resolve()
        if all((root / p).is_file() for p in SOURCE_RELS):
            return root
        raise FileNotFoundError(f"Not a project root containing all P5 inputs: {root}")
    starts = (Path(__file__).resolve().parent, Path.cwd().resolve())
    for start in starts:
        for candidate in (start, *start.parents):
            if all((candidate / p).is_file() for p in SOURCE_RELS):
                return candidate
    raise FileNotFoundError("Could not locate project root; pass --project-root explicitly")


def read_input(root: Path, rel: Path) -> tuple[bytes, str]:
    path = root / rel
    payload = path.read_bytes()
    digest = hashlib.sha256(payload).hexdigest()
    print(f"INPUT path={rel.as_posix()} sha256={digest}")
    return payload, digest


def parse_recorded_engine(source: str) -> tuple[list[int], dict[int, dict]]:
    """Read, never transcribe, the frozen recorded-output comments and run defaults."""
    tree = ast.parse(source)
    run_node = next(n for n in ast.walk(tree)
                    if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and n.name == "run")
    # run(k, L, primes=..., coarse=..., fine=..., block=...)
    primes = list(ast.literal_eval(run_node.args.defaults[0]))
    pattern = re.compile(
        r"#\s*(?P<k>[789])\s+(?P<L>\d+):\s+"
        r"(?P<lists>\d+)\s+lists,\s+(?P<positive>\d+)\s+positive,\s+"
        r"killed\s+\{(?P<kills>[^}]*)\},\s+alive\s+\[\]"
    )
    records: dict[int, dict] = {}
    for match in pattern.finditer(source):
        k = int(match.group("k"))
        kills = {int(p): int(v) for p, v in
                 re.findall(r"(\d+)\s*:\s*(\d+)", match.group("kills"))}
        records[k] = {
            "k": k,
            "L": int(match.group("L")),
            "lists": int(match.group("lists")),
            "positive": int(match.group("positive")),
            "kills": kills,
            "alive_count": 0,
            "recorded_primes": primes[:],
        }
    if not records:
        raise ValueError("No k=7..9 recorded-output rows found in SCOUT_FP_PARITY.py")
    return primes, records


def load_ladders(parity_bytes: bytes, engine_bytes: bytes):
    parity = json.loads(parity_bytes.decode("utf-8"))
    common_primes, records = parse_recorded_engine(engine_bytes.decode("utf-8"))
    k10 = int(parity["k"])
    k10_primes = [int(p) for p in parity["primes"]]
    if not set(common_primes).issubset(k10_primes):
        raise ValueError("The k=10 JSON does not cover the common recorded prime range")
    records[k10] = {
        "k": k10,
        "L": int(parity["L"]),
        "lists": int(parity["lists"]),
        "positive": int(parity["positive"]),
        "kills": {int(p): int(v) for p, v in parity["killed"].items()},
        "alive_count": len(parity["alive"]),
        "recorded_primes": k10_primes,
    }
    for rec in records.values():
        if rec["alive_count"] != 0:
            raise ValueError(f"Unexpected live certificates for k={rec['k']}")
        if sum(rec["kills"].values()) != rec["positive"]:
            raise ValueError(f"Kill total != positive total for k={rec['k']}")
        if any(p not in rec["recorded_primes"] for p in rec["kills"]):
            raise ValueError(f"Kill prime outside recorded test list for k={rec['k']}")
        if any(v <= 0 for v in rec["kills"].values()):
            raise ValueError(f"Non-positive value in explicit kill map for k={rec['k']}")
    return common_primes, records, parity


def load_eyes(payload: bytes) -> list[dict]:
    rows = []
    reader = csv.DictReader(io.StringIO(payload.decode("utf-8")))
    required = {"count_key", "n_turn_minus", "n_turn_plus", "next_gap_minus",
                "next_gap_plus", "diff", "se", "diff_in_se"}
    if set(reader.fieldnames or ()) != required:
        raise ValueError(f"Unexpected eye CSV schema: {reader.fieldnames}")
    for source_index, raw in enumerate(reader):
        diff = float(raw["diff"])
        se = float(raw["se"])
        z = float(raw["diff_in_se"])
        reconstructed_diff = float(raw["next_gap_plus"]) - float(raw["next_gap_minus"])
        if not math.isclose(diff, reconstructed_diff, rel_tol=2e-12, abs_tol=2e-12):
            raise ValueError(f"Eye diff identity fails at source data row {source_index}")
        if not math.isclose(z, diff / se, rel_tol=2e-12, abs_tol=2e-12):
            raise ValueError(f"Eye z identity fails at source data row {source_index}")
        if se <= 0:
            raise ValueError(f"Non-positive SE at source data row {source_index}")
        rows.append({
            "source_data_row": source_index,
            "csv_line": source_index + 2,
            "window_key": raw["count_key"],
            "n_turn_minus": int(raw["n_turn_minus"]),
            "n_turn_plus": int(raw["n_turn_plus"]),
            "next_gap_minus": float(raw["next_gap_minus"]),
            "next_gap_plus": float(raw["next_gap_plus"]),
            "diff": diff,
            "se": se,
            "z": z,
            "segment_low": diff - se,
            "segment_high": diff + se,
        })
    if not rows or len({r["window_key"] for r in rows}) != len(rows):
        raise ValueError("Eye rows must be nonempty with unique window keys")
    if any(rows[i]["z"] > rows[i + 1]["z"] for i in range(len(rows) - 1)):
        raise ValueError("Eye CSV is not in the expected ascending-z source order")
    return rows


def write_new(path: Path, payload: str | bytes) -> None:
    mode = "wb" if isinstance(payload, bytes) else "x"
    kwargs = {} if isinstance(payload, bytes) else {"encoding": "utf-8"}
    with path.open(mode, **kwargs) as handle:
        handle.write(payload)


def project_display_path(root: Path, path: Path) -> str:
    try:
        return path.resolve().relative_to(root.resolve()).as_posix()
    except ValueError:
        return path.resolve().as_posix()


def _make_figure_rejected_layout(common_primes, records, parity, eyes, digests):
    plt.rcParams.update({
        "font.family": "DejaVu Sans", "font.size": 7.2,
        "axes.facecolor": "white", "figure.facecolor": "white",
        "axes.edgecolor": "black", "axes.linewidth": 0.65, "axes.grid": False,
        "xtick.color": "black", "ytick.color": "black", "text.color": "black",
        "savefig.facecolor": "white", "savefig.edgecolor": "white",
        "legend.frameon": False,
    })
    fig = plt.figure(figsize=(8, 5), dpi=200)
    gs = gridspec.GridSpec(
        3, 2, figure=fig, height_ratios=[1.35, 0.35, 2.15],
        left=0.13, right=0.988, top=0.895, bottom=0.15,
        hspace=0.34, wspace=0.33,
    )
    ax = fig.add_subplot(gs[0, :])
    zero_ax = fig.add_subplot(gs[1, :], sharex=ax)
    eye_axes = [fig.add_subplot(gs[2, 0]), fig.add_subplot(gs[2, 1])]

    ks = sorted(records)
    colors = dict(zip(ks, ("#111111", "#225a8d", "#a13e2b", "#236447")))
    markers = dict(zip(ks, ("o", "s", "^", "D")))
    max_kill = max(max(r["kills"].values()) for r in records.values())
    min_kill = min(min(r["kills"].values()) for r in records.values())
    for k in ks:
        rec = records[k]
        values = np.array([float(rec["kills"].get(p, 0)) for p in common_primes])
        positive_values = np.where(values > 0, values, np.nan)
        deepest = max(rec["kills"])
        ax.step(common_primes, positive_values, where="post", color=colors[k],
                lw=1.15, alpha=0.95,
                label=rf"$k={k}$: last kill at $p={deepest}$")
        ax.plot(common_primes, positive_values, linestyle="none",
                marker=markers[k], ms=3.0, mew=0.65, mec=colors[k],
                mfc="white", color=colors[k])
    ax.set_yscale("log")
    max_power = int(math.ceil(math.log10(max_kill)))
    min_power = int(math.floor(math.log10(min_kill)))
    decades = [10.0 ** power for power in range(min_power, max_power + 1)]
    ax.yaxis.set_major_locator(FixedLocator(decades))
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{int(v):,}"))
    ax.set_ylim(min_kill / 1.7, max_kill * 2.8)
    ax.set_xlim(min(common_primes) - 0.8, max(common_primes) + 5.3)
    ax.set_ylabel("lists killed at $p$ (count; log scale)", labelpad=5)
    ax.set_title(f"A  ALL {len(records)} RECORDED PRIME LADDERS END WITH ZERO ALIVE LISTS",
                 loc="left", fontsize=8.8, fontweight="bold", pad=5)
    ax.tick_params(axis="x", labelbottom=False, length=3, width=0.55)
    ax.tick_params(axis="y", length=3, width=0.55, labelsize=7)
    ax.legend(loc="upper right", ncol=2, fontsize=7.0, handlelength=2.6,
              borderaxespad=0.25, columnspacing=1.3)
    later_max = max(parity["primes"])
    later = [p for p in parity["primes"] if p > max(common_primes)]
    if later and all(int(parity["killed"].get(str(p), 0)) == 0 for p in later):
        ax.text(0.995, 0.025,
                rf"$k={int(parity['k'])}$: zero kills continue through $p={later_max}$",
                transform=ax.transAxes, ha="right", va="bottom", fontsize=6.5)

    # Exact zeros cannot be placed on a logarithmic ordinate: separate rail.
    zero_ys = {k: len(ks) - 1 - i for i, k in enumerate(ks)}
    for k in ks:
        rec = records[k]
        for p in common_primes:
            if rec["kills"].get(p, 0) == 0:
                zero_ax.scatter([p], [zero_ys[k]], marker="x", s=15,
                                linewidths=0.7, color=colors[k], zorder=3)
    zero_ax.set_ylim(-0.7, len(ks) - 0.3)
    zero_ax.set_yticks([zero_ys[k] for k in ks], [f"$k={k}$" for k in ks])
    zero_ax.set_ylabel("zero kills", rotation=90, ha="center", va="center",
                       labelpad=8, fontsize=6.5)
    zero_ax.set_xticks(common_primes)
    zero_ax.set_xlabel("prime modulus $p$   (× above = exactly zero kills; not a log ordinate)",
                       labelpad=2)
    zero_ax.tick_params(axis="both", length=3, width=0.55, labelsize=6.7)
    for side in ("top", "right"):
        zero_ax.spines[side].set_visible(False)

    # Two panels retain every row and the archived ascending-z order.
    split_at = (len(eyes) + 1) // 2
    eye_groups = (eyes[:split_at], eyes[split_at:])
    all_low = min(r["segment_low"] for r in eyes)
    all_high = max(r["segment_high"] for r in eyes)
    data_span = all_high - all_low
    xlim = (all_low - 0.22 * data_span, all_high + 0.20 * data_span)
    for panel_index, (eye_ax, group) in enumerate(zip(eye_axes, eye_groups)):
        for row_index, rec in enumerate(group):
            color = "#225a8d" if rec["diff"] < 0 else "#a13e2b"
            eye_ax.hlines(row_index, rec["segment_low"], rec["segment_high"],
                          color=color, lw=0.75, zorder=2)
            eye_ax.plot(rec["diff"], row_index, "o", ms=1.65, color=color, zorder=3)
            if abs(rec["z"]) >= 3.0:
                if rec["z"] < 0:
                    xy = (rec["segment_low"] - 0.018 * data_span, row_index)
                    ha = "right"
                else:
                    xy = (rec["segment_high"] + 0.018 * data_span, row_index)
                    ha = "left"
                eye_ax.annotate(f"z={rec['z']:+.2f}", xy=xy, ha=ha, va="center",
                                fontsize=5.6, color=color)
        labels = ["·".join(rec["window_key"][i:i + 3]
                           for i in range(0, len(rec["window_key"]), 3))
                  for rec in group]
        eye_ax.set_yticks(range(len(group)), labels, fontsize=5.0)
        eye_ax.set_ylim(len(group) - 0.4, -0.6)
        eye_ax.set_xlim(*xlim)
        tick_step = 2
        major_ticks = np.arange(math.ceil(xlim[0] / tick_step) * tick_step,
                                xlim[1], tick_step)
        eye_ax.xaxis.set_major_locator(FixedLocator(major_ticks))
        eye_ax.axvline(0, color="black", lw=0.75, zorder=1)
        eye_ax.set_xlabel("signed next-gap effect $\\Delta$ = plus − minus (prime-gap units)",
                          fontsize=6.8, labelpad=3)
        eye_ax.set_ylabel("window key", fontsize=6.8, labelpad=3)
        start = 1 if panel_index == 0 else split_at + 1
        stop = start + len(group) - 1
        eye_ax.set_title(f"B{panel_index + 1}  source rows {start}–{stop}"
                         " (ascending archived $z$)",
                         loc="left", fontsize=7.2, fontweight="bold", pad=4)
        eye_ax.tick_params(axis="x", labelsize=6.2, length=3, width=0.55)
        eye_ax.tick_params(axis="y", length=2.5, width=0.5, pad=2)
        if panel_index == 0:
            eye_ax.text(0.012, 0.012, "negative: minus-turn next-gap mean is larger",
                        transform=eye_ax.transAxes, color="#225a8d", fontsize=5.5,
                        ha="left", va="bottom")
        for side in ("top", "right"):
            eye_ax.spines[side].set_visible(False)

    fig.suptitle(
        f"PRIME LADDERS CLOSE AT $k={min(ks)}$–${max(ks)}$; "
        f"{len(eyes)} PRIME WINDOWS SHOW BOTH EFFECT SIGNS",
        fontsize=10.2, fontweight="bold", y=0.975)
    fig.text(0.13, 0.058,
             "Eye: segment = archived $\\Delta$ ± SE; dot = $\\Delta$; $z=\\Delta$/SE. "
             "No smoothing or multiplicity-adjusted claim. COMPUTATION; parity searches not re-run.",
             fontsize=5.6, ha="left", va="center")
    fig.text(0.13, 0.022,
             f"Source SHAs: parity JSON [{digests[PARITY_REL.as_posix()][:12]}]; "
             f"parity engine [{digests[ENGINE_REL.as_posix()][:12]}]; "
             f"eye CSV [{digests[EYES_REL.as_posix()][:12]}]. Full paths in caption.",
             fontsize=5.6, ha="left", va="center")
    return fig


def make_figure(common_primes, records, parity, eyes, digests):
    """Rebuilt layout after judge rejection: separate text bands, readable zero table."""
    plt.rcParams.update({
        "font.family": "DejaVu Sans", "font.size": 7.2,
        "axes.facecolor": "white", "figure.facecolor": "white",
        "axes.edgecolor": "black", "axes.linewidth": 0.65, "axes.grid": False,
        "xtick.color": "black", "ytick.color": "black", "text.color": "black",
        "savefig.facecolor": "white", "savefig.edgecolor": "white",
        "legend.frameon": False,
    })
    fig = plt.figure(figsize=(8, 5), dpi=200)
    # Explicit rectangles reserve non-overlapping bands for all four text systems.
    ax = fig.add_axes([0.13, 0.730, 0.858, 0.165])
    zero_ax = fig.add_axes([0.13, 0.595, 0.858, 0.105], sharex=ax)
    eye_gap = 0.13
    eye_width = (0.858 - eye_gap) / 2
    eye_axes = [
        fig.add_axes([0.13, 0.140, eye_width, 0.320]),
        fig.add_axes([0.13 + eye_width + eye_gap, 0.140, eye_width, 0.320]),
    ]
    ks = sorted(records)
    colors = dict(zip(ks, ("#111111", "#225a8d", "#a13e2b", "#236447")))
    markers = dict(zip(ks, ("o", "s", "^", "D")))
    max_kill = max(max(r["kills"].values()) for r in records.values())
    min_kill = min(min(r["kills"].values()) for r in records.values())
    for k in ks:
        rec = records[k]
        values = np.array([float(rec["kills"].get(p, 0)) for p in common_primes])
        positive_values = np.where(values > 0, values, np.nan)
        deepest = max(rec["kills"])
        ax.step(common_primes, positive_values, where="post", color=colors[k],
                lw=1.15, alpha=0.95, label=rf"$k={k}$: last kill at $p={deepest}$")
        ax.plot(common_primes, positive_values, linestyle="none",
                marker=markers[k], ms=3.0, mew=0.65, mec=colors[k],
                mfc="white", color=colors[k])
    ax.set_yscale("log")
    decades = [10.0 ** power for power in range(
        int(math.floor(math.log10(min_kill))), int(math.ceil(math.log10(max_kill))) + 1)]
    ax.yaxis.set_major_locator(FixedLocator(decades))
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{int(v):,}"))
    ax.set_ylim(min_kill / 1.7, max_kill * 2.8)
    ax.set_xlim(min(common_primes) - 0.8, max(common_primes) + 5.3)
    ax.set_ylabel("kills (count; log)", fontsize=7.4, labelpad=16)
    ax.set_title(f"A  ALL {len(records)} PRIME LADDERS END WITH ZERO ALIVE LISTS",
                 loc="left", fontsize=8.8, fontweight="bold", pad=5)
    ax.tick_params(axis="x", labelbottom=False, length=3, width=0.55)
    ax.tick_params(axis="y", length=3, width=0.55, labelsize=7, pad=4)
    ax.legend(loc="upper right", ncol=2, fontsize=6.8, handlelength=2.4,
              borderaxespad=0.20, columnspacing=1.2)
    later_max = max(parity["primes"])
    later = [p for p in parity["primes"] if p > max(common_primes)]
    if later and all(int(parity["killed"].get(str(p), 0)) == 0 for p in later):
        ax.text(0.995, 0.025,
                rf"$k={int(parity['k'])}$: zero kills continue through $p={later_max}$",
                transform=ax.transAxes, ha="right", va="bottom", fontsize=6.4)

    # A table-like strip, not a cramped conventional axis. Each row has generous
    # vertical space and its k label is printed inside the right-hand key column.
    zero_ys = {k: len(ks) - 1 - i for i, k in enumerate(ks)}
    for k in ks:
        rec = records[k]
        for p in common_primes:
            if rec["kills"].get(p, 0) == 0:
                zero_ax.scatter([p], [zero_ys[k]], marker="x", s=19,
                                linewidths=0.8, color=colors[k], zorder=3)
        zero_ax.text(max(common_primes) + 1.15, zero_ys[k], f"$k={k}$",
                     color=colors[k], fontsize=7.0, ha="left", va="center")
    zero_ax.axvline(max(common_primes) + 0.45, color="black", lw=0.5)
    zero_ax.set_ylim(-0.65, len(ks) - 0.35)
    zero_ax.set_yticks([])
    zero_ax.set_xticks(common_primes)
    zero_ax.set_xlabel("prime modulus $p$   (× = exactly zero kills; $k$ keys at right; separate from log axis)",
                       fontsize=6.8, labelpad=4)
    zero_ax.tick_params(axis="x", length=3, width=0.55, labelsize=6.7, pad=3)
    for side in ("left", "top", "right"):
        zero_ax.spines[side].set_visible(False)

    split_at = (len(eyes) + 1) // 2
    eye_groups = (eyes[:split_at], eyes[split_at:])
    all_low = min(r["segment_low"] for r in eyes)
    all_high = max(r["segment_high"] for r in eyes)
    data_span = all_high - all_low
    xlim = (all_low - 0.22 * data_span, all_high + 0.20 * data_span)
    for panel_index, (eye_ax, group) in enumerate(zip(eye_axes, eye_groups)):
        for row_index, rec in enumerate(group):
            color = "#225a8d" if rec["diff"] < 0 else "#a13e2b"
            eye_ax.hlines(row_index, rec["segment_low"], rec["segment_high"],
                          color=color, lw=0.75, zorder=2)
            eye_ax.plot(rec["diff"], row_index, "o", ms=1.65, color=color, zorder=3)
            if abs(rec["z"]) >= 3.0:
                if rec["z"] < 0:
                    xy, ha = (rec["segment_low"] - 0.018 * data_span, row_index), "right"
                else:
                    xy, ha = (rec["segment_high"] + 0.018 * data_span, row_index), "left"
                eye_ax.annotate(f"z={rec['z']:+.2f}", xy=xy, ha=ha, va="center",
                                fontsize=4.75, color=color)
        labels = ["·".join(rec["window_key"][i:i + 3]
                           for i in range(0, len(rec["window_key"]), 3)) for rec in group]
        eye_ax.set_yticks(range(len(group)), labels, fontsize=4.85)
        eye_ax.set_ylim(len(group) - 0.4, -0.6)
        eye_ax.set_xlim(*xlim)
        eye_ax.xaxis.set_major_locator(FixedLocator(np.arange(
            math.ceil(xlim[0] / 2) * 2, xlim[1], 2)))
        eye_ax.axvline(0, color="black", lw=0.75, zorder=1)
        eye_ax.set_xlabel("$\\Delta$ = plus − minus (prime-gap units)", fontsize=6.8, labelpad=4)
        eye_ax.set_ylabel("window key", fontsize=6.8, labelpad=4)
        eye_ax.tick_params(axis="x", labelsize=6.2, length=3, width=0.55, pad=3)
        eye_ax.tick_params(axis="y", length=2.5, width=0.5, pad=3)
        for side in ("top", "right"):
            eye_ax.spines[side].set_visible(False)

    # Short headings occupy their own band; no long subtitles cross the centre.
    fig.text(0.13, 0.478, f"B1 — WINDOWS 1–{split_at} (ascending $z$)",
             fontsize=8.2, fontweight="bold", ha="left", va="center")
    fig.text(0.13 + eye_width + eye_gap, 0.478,
             f"B2 — WINDOWS {split_at + 1}–{len(eyes)} (ascending $z$)",
             fontsize=8.2, fontweight="bold", ha="left", va="center")
    fig.suptitle(
        f"PRIME LADDERS CLOSE AT $k={min(ks)}$–${max(ks)}$; "
        f"{len(eyes)} PRIME WINDOWS SHOW BOTH EFFECT SIGNS",
        fontsize=10.2, fontweight="bold", y=0.975)
    fig.text(0.13, 0.058,
             "Eye: segment = archived $\\Delta$ ± SE; dot = $\\Delta$; $z=\\Delta$/SE. "
             "No smoothing or multiplicity-adjusted claim. COMPUTATION; parity searches not re-run.",
             fontsize=5.6, ha="left", va="center")
    fig.text(0.13, 0.022,
             f"Source SHAs: parity JSON [{digests[PARITY_REL.as_posix()][:12]}]; "
             f"parity engine [{digests[ENGINE_REL.as_posix()][:12]}]; "
             f"eye CSV [{digests[EYES_REL.as_posix()][:12]}]. Full paths in caption.",
             fontsize=5.6, ha="left", va="center")
    return fig


def validate_layout(fig) -> None:
    """Hard-fail clipping or ANY pairwise text overlap at the final pixel size."""
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    width, height = fig.canvas.get_width_height()
    if (width, height) != (1600, 1000):
        raise RuntimeError(f"Unexpected output canvas: {(width, height)}")
    items = []
    for text in fig.findobj(match=matplotlib.text.Text):
        if not text.get_visible() or not text.get_text():
            continue
        box = text.get_window_extent(renderer=renderer)
        if box.width == 0 and box.height == 0:
            continue
        if box.x0 < -0.5 or box.y0 < -0.5 or box.x1 > width + 0.5 or box.y1 > height + 0.5:
            raise RuntimeError(f"Clipped text {text.get_text()!r}: {box.bounds}")
        items.append((text.get_text(), box))
    collisions = []
    for i, (label_a, box_a) in enumerate(items):
        for label_b, box_b in items[i + 1:]:
            dx = min(box_a.x1, box_b.x1) - max(box_a.x0, box_b.x0)
            dy = min(box_a.y1, box_b.y1) - max(box_a.y0, box_b.y0)
            if dx > 0.01 and dy > 0.01:
                collisions.append((label_a, label_b, dx, dy))
    if collisions:
        detail = "; ".join(f"{a!r} / {b!r}: {dx:.2f}x{dy:.2f}px"
                           for a, b, dx, dy in collisions[:12])
        raise RuntimeError(f"Text-artist collisions ({len(collisions)}): {detail}")
    print(f"LAYOUT_TEXT_AUDIT artists={len(items)} overlaps=0 canvas={width}x{height}")


def make_caption(root, out_dir, common_primes, records, parity, eyes, digests):
    script_dir = Path(__file__).resolve().parent
    script_rel = project_display_path(root, Path(__file__).resolve())
    figure_dir_rel = project_display_path(root, script_dir)
    # Reproduction instructions describe the delivered generator, never the temporary output.
    audit_rel = project_display_path(root, script_dir.parent.parent / ".scratch" / "p5-audit-v3")
    ks = sorted(records)
    negative = sum(r["diff"] < 0 for r in eyes)
    positive = sum(r["diff"] > 0 for r in eyes)
    zero = len(eyes) - negative - positive
    negative_extremes = [r for r in eyes if r["z"] <= -3]
    positive_extremes = [r for r in eyes if r["z"] >= 3]
    lines = [
        "# P5 — The prime ladder and the eyes on primes", "",
        "**Grade: COMPUTATION.** The figure script checks only source parsing, archived arithmetic identities and exact rendering; it does **not** re-run the underlying parity enumerations or regenerate the eye CSV from raw primes.", "",
        "**Revision v3:** The archived values and plotting definitions are unchanged from v2. v3 responds to a layout-only rejection by giving B1/B2 short headings in a separate band, replacing the cramped zero-axis labels with an internal row-key table strip, shortening and padding the count-axis title, and hard-failing on any pairwise text-artist overlap at final size. Earlier drafts are failure records only and must not enter the master INDEX.", "",
        "## What is true in the plotted scope", "",
        f"- All {len(records)} archived ladders ($k={', '.join(map(str, ks))}$) report `alive = []`; the sum of per-prime kills equals the archived positive-list total for every $k$.",
        f"- The common displayed prime range is $p={common_primes[0]}$ through $p={common_primes[-1]}$. Positive counts are drawn as steps on a logarithmic count axis. Every exact zero is an × on the separate categorical rail; no zero is shifted to a positive pseudo-value.",
        f"- For $k={int(parity['k'])}$, the JSON records zero kills for every subsequent tested prime through $p={max(parity['primes'])}$; those later zeros are stated on the figure and here rather than squeezed into the common $x$-range.",
        f"- The eye CSV contributes all {len(eyes)} unique windows in its archived ascending-$z$ order: {negative} negative differences, {positive} positive differences and {zero} exact-zero differences. Each segment is the archived $\\Delta\\pm\\mathrm{{SE}}$ interval and each dot is $\\Delta$ itself.",
        f"- The {len(negative_extremes)} labelled negative extremes have " + ", ".join(
            f"window {r['window_key']} at $z={r['z']:.6f}$" for r in negative_extremes
        ) + ". The labelled positive extreme(s): " + ", ".join(
            f"window {r['window_key']} at $z={r['z']:.6f}$" for r in positive_extremes
        ) + ". These are archived standardized differences, not multiplicity-adjusted significance claims.", "",
        "## Definitions and scope limits", "",
        "$\\Delta=$ `next_gap_plus` $-$ `next_gap_minus`; `diff_in_se` is checked against $\\Delta/$`se` for every row, and `diff` is checked against the two archived next-gap means. A negative $\\Delta$ therefore means that the minus-turn next-gap mean is larger. Window labels preserve the CSV's four three-digit `count_key` fields. Horizontal segments show one archived SE on each side, not a newly fitted confidence interval. There is no smoothing and no omitted window.", "",
        "The $k=7,8,9$ kill maps are parsed directly from the frozen **Recorded output** comments in `SCOUT_FP_PARITY.py`; they are not fresh calculations in this plate. The $k=10$ map is parsed from its result JSON. Consequently, the plate grades the archived computational results and rendering, not an independent proof or replay.", "",
        "## Inputs consumed (each is read and its full SHA-256 printed by the script)", "",
    ]
    for rel in SOURCE_RELS:
        lines.append(f"- `{rel.as_posix()}` — SHA-256 `{digests[rel.as_posix()]}`")
    lines += [
        "", "## Reproduce and audit", "",
        "From the project root, generate into a NEW directory (existing files are never overwritten); the second command verifies the current delivered files:", "", "```bash",
        f"python3 {script_rel} --output-dir {audit_rel}",
        f"cd {figure_dir_rel} && sha256sum -c {MANIFEST_NAME}", "```", "",
        f"`{STEM}_data.json` records every plotted ladder coordinate, zero-rail value and eye segment endpoint, plus source CSV line numbers and input hashes. The three source SHAs above, the same full plot-data object and the source manifest are also embedded in the PNG metadata.", "",
        f"Delivered manifest: `{figure_dir_rel}/{MANIFEST_NAME}`. Its entries are local basenames, so it verifies from its own directory.", "",
        "NEEDS: Hall-monitor re-run and source-value audit; independent replay of the $k=7,8,9$ parity runs if fresh-computation status is required.",
        "FOR THE OWNER: The log staircase includes the interspersed zero at $p=5$ for $k=7$, the late $p=23$ kill for $k=9$, and both signs among the prime-window effects; the drawing does not hide either complication.", "",
    ]
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project-root", help="project root containing the named source files")
    parser.add_argument("--output-dir", help="new/empty output directory; default results/figures")
    args = parser.parse_args()
    root = find_root(args.project_root)
    script_dir = Path(__file__).resolve().parent
    default_out = (script_dir if script_dir.name == "figures" and script_dir.parent.name == "results"
                   else root / "results/figures")
    out_dir = Path(args.output_dir).expanduser() if args.output_dir else default_out
    if not out_dir.is_absolute():
        out_dir = (Path.cwd() / out_dir).resolve()
    out_dir = out_dir.resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    payloads, digests = {}, {}
    for rel in SOURCE_RELS:
        payloads[rel.as_posix()], digests[rel.as_posix()] = read_input(root, rel)
    common_primes, records, parity = load_ladders(
        payloads[PARITY_REL.as_posix()], payloads[ENGINE_REL.as_posix()])
    eyes = load_eyes(payloads[EYES_REL.as_posix()])
    fig = make_figure(common_primes, records, parity, eyes, digests)
    validate_layout(fig)

    script_path = Path(__file__).resolve()
    if not script_path.is_file():
        raise FileNotFoundError(script_path)
    output_names = (f"{STEM}.png", f"{STEM}.md", f"{STEM}_data.json", MANIFEST_NAME)
    destinations = [out_dir / name for name in output_names]
    script_copy = out_dir / script_path.name
    copy_script = script_copy != script_path
    if copy_script:
        destinations.append(script_copy)
    occupied = [str(path) for path in destinations if path.exists()]
    if occupied:
        raise FileExistsError("New-files-only rule; refusing existing output(s): " + ", ".join(occupied))

    midpoint = (len(eyes) + 1) // 2
    plot_data = {
        "plate": PLATE, "grade": "COMPUTATION",
        "inputs": [{"path": rel.as_posix(), "sha256": digests[rel.as_posix()]}
                   for rel in SOURCE_RELS],
        "ladder": {
            "common_primes": common_primes, "log_y_positive_kills": True,
            "zero_rail_is_categorical_not_log_ordinate": True,
            "records": [
                {
                    **{key: rec[key] for key in
                       ("k", "L", "lists", "positive", "alive_count", "recorded_primes")},
                    "points": [
                        {"prime": p, "kills": rec["kills"].get(p, 0),
                         "on_log_panel": rec["kills"].get(p, 0) > 0,
                         "on_zero_rail": rec["kills"].get(p, 0) == 0}
                        for p in common_primes
                    ],
                }
                for k in sorted(records) for rec in (records[k],)
            ],
        },
        "eyes": [
            {**rec, "panel": 1 if i < midpoint else 2,
             "panel_y_coordinate": i if i < midpoint else i - midpoint,
             "centre_colour": "#225a8d" if rec["diff"] < 0 else "#a13e2b",
             "has_z_label": abs(rec["z"]) >= 3.0}
            for i, rec in enumerate(eyes)
        ],
    }
    data_path = out_dir / f"{STEM}_data.json"
    write_new(data_path, json.dumps(plot_data, indent=2, ensure_ascii=False) + "\n")
    png_path = out_dir / f"{STEM}.png"
    metadata = {
        "Software": "P5 exact source-data geometry; no smoothing",
        "PlotData": json.dumps(plot_data, sort_keys=True, ensure_ascii=True),
        "SourceManifest": json.dumps(plot_data["inputs"], sort_keys=True, ensure_ascii=True),
    }
    fig.savefig(png_path, dpi=200, facecolor="white", edgecolor="white", metadata=metadata)
    plt.close(fig)
    caption_path = out_dir / f"{STEM}.md"
    write_new(caption_path, make_caption(root, out_dir, common_primes, records,
                                         parity, eyes, digests))

    if copy_script:
        write_new(script_copy, script_path.read_bytes())
    generated = [png_path, caption_path, data_path]
    manifest_lines = []
    for path in [script_copy, *generated]:
        manifest_lines.append(
            f"{hashlib.sha256(path.read_bytes()).hexdigest()}  {path.name}\n")
    manifest_path = out_dir / MANIFEST_NAME
    write_new(manifest_path, "".join(manifest_lines))

    print(f"PLOT_DATA path={project_display_path(root, data_path)}")
    print(f"PNG path={project_display_path(root, png_path)} dpi=200")
    print(f"CAPTION path={project_display_path(root, caption_path)}")
    print(f"MANIFEST path={project_display_path(root, manifest_path)}")
    print(f"LADDER_RECORDS k={','.join(str(k) for k in sorted(records))} "
          f"common_primes={common_primes}")
    print(f"EYE_ROWS count={len(eyes)} negative={sum(r['diff'] < 0 for r in eyes)} "
          f"positive={sum(r['diff'] > 0 for r in eyes)}")
    print("STATUS success; existing outputs were not overwritten")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        print(f"STATUS failure: {type(exc).__name__}: {exc}", file=sys.stderr)
        raise
