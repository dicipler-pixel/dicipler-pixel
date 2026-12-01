#!/usr/bin/env python3
"""A3 — luminous, true-scale ruler atlas.

Every geometric coordinate and encoded integer is loaded from the staged inputs.
The script refuses to overwrite an existing atlas deliverable. Run from anywhere;
the project root is discovered from this file or the cwd.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import re
import shutil
from collections import defaultdict
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib import patheffects
from matplotlib.patches import Arc
from matplotlib.ticker import FuncFormatter
from PIL import Image

W, H, DPI = 1080, 1350, 100
BLACK = "#030408"
WHITE = "#edf5ff"
MUTED = "#8290a6"
DIM = "#536075"
GRID = "#172132"
ORANGE = "#ffad5c"
MINT = "#86f7d4"
CYAN = "#2bcfff"       # L > Rt / ruler A
VIOLET = "#b48aff"     # L = Rt
MAGENTA = "#ff3d9a"    # Rt > L / ruler B
ATTRIBUTION = ("Jeromie Beasley — gap-conditioned rows, moving cuts, Face Lab, "
               "One Tree, One Ball, Sidon Reciprocal Atlas")
IMAGE_NAMES = [
    "A3_singer_ruler_atlas.png",
    "A3_bose_ruler_atlas.png",
    "A3_optima_ruler_atlas.png",
    "A3_claim_b_first_repeat.png",
    "A3_ruler_atlas_contact.png",
]
AUX_NAMES = ["A3_plotted_values.csv", "A3_provenance.json"]
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 9,
    "text.color": WHITE, "axes.labelcolor": MUTED,
    "xtick.color": MUTED, "ytick.color": MUTED,
    "axes.facecolor": BLACK, "figure.facecolor": BLACK,
    "savefig.facecolor": BLACK, "axes.unicode_minus": False,
})


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def find_root(explicit: str | None) -> Path:
    if explicit:
        return Path(explicit).expanduser().resolve()
    starts = [Path.cwd().resolve(), Path(__file__).resolve().parent]
    for start in starts:
        for p in [start, *start.parents]:
            if (p / "results/run_orders_v1_1/SINGER_BOSE_HOLDOUT").is_dir():
                return p
    raise FileNotFoundError("Could not locate project root; pass --project-root")


def project_relative(path: Path, root: Path) -> str:
    try:
        return path.resolve().relative_to(root.resolve()).as_posix()
    except ValueError:
        return str(path.resolve())


def make_figure() -> plt.Figure:
    return plt.figure(figsize=(W / DPI, H / DPI), dpi=DPI, facecolor=BLACK)


def no_spines(ax: plt.Axes) -> None:
    ax.set_facecolor(BLACK)
    for spine in ax.spines.values():
        spine.set_visible(False)


def rgb_for(hex_color: str, count: float, cmax: int) -> tuple[float, float, float]:
    """Positive counts use log brightness; zero is separately drawn hollow."""
    base = matplotlib.colors.to_rgb(hex_color)
    if count <= 0:
        return tuple(0.055 * x for x in base)
    t = 1.0 if cmax <= 1 else 0.25 + 0.75 * math.log(count) / math.log(cmax)
    return tuple(float(np.clip(t * x, 0, 1)) for x in base)


def glow_line(ax: plt.Axes, xs, ys, color, width=1.1, alpha=0.9, zorder=5):
    """Layered strokes; all central coordinates remain exact input values."""
    for scale, a in [(7.0, 0.025), (3.6, 0.055), (1.8, 0.12)]:
        ax.plot(xs, ys, color=color, lw=width * scale, alpha=alpha * a,
                solid_capstyle="round", zorder=zorder - 2)
    return ax.plot(xs, ys, color=color, lw=width, alpha=alpha,
                   solid_capstyle="round", zorder=zorder)[0]


def glow_points(ax: plt.Axes, x, y, color, size=23, zorder=8):
    for mult, alpha in [(6.5, 0.022), (3.4, 0.05), (1.8, 0.12)]:
        ax.scatter([x], [y], s=size * mult, color=color, alpha=alpha,
                   linewidths=0, zorder=zorder - 2)
    ax.scatter([x], [y], s=size, color=color, edgecolors="none", zorder=zorder)


def add_header(fig: plt.Figure, kicker: str, title_lines: list[str], subtitle: str):
    fig.text(0.06, 0.962, kicker, color=ORANGE, fontsize=8.5,
             fontweight="bold", family="DejaVu Sans Mono", va="top")
    y = 0.929
    for line in title_lines:
        fig.text(0.06, y, line, color=WHITE, fontsize=25.5,
                 fontweight="normal", va="top")
        y -= 0.037
    fig.text(0.06, y - 0.002, subtitle, color=MUTED, fontsize=9.2, va="top")


def add_state(fig: plt.Figure, number: str, unit: str, secondary: str,
              parameters: list[str]):
    fig.text(0.06, 0.793, number, color=WHITE, fontsize=42,
             fontweight="light", va="top")
    fig.text(0.061, 0.742, unit, color=ORANGE, fontsize=8.2,
             fontweight="bold", family="DejaVu Sans Mono", va="top")
    fig.text(0.31, 0.785, secondary, color=WHITE, fontsize=11.0,
             family="DejaVu Sans Mono", va="top")
    fig.text(0.60, 0.792, "FIXED PARAMETERS", color=MUTED, fontsize=7.2,
             fontweight="bold", family="DejaVu Sans Mono", va="top")
    for i, line in enumerate(parameters):
        fig.text(0.60, 0.775 - i * 0.014, line, color=MUTED, fontsize=6.8,
                 family="DejaVu Sans Mono", va="top")


def add_law(fig: plt.Figure, xs: list[int], ys: list[int], current: int,
            xlabel: str, title: str, note: str) -> plt.Axes:
    ax = fig.add_axes([0.615, 0.595, 0.325, 0.093])
    no_spines(ax)
    ax.plot(xs, ys, color=ORANGE, lw=1.0, alpha=0.78, zorder=3)
    ax.scatter(xs, ys, s=10, color=ORANGE, alpha=0.58, zorder=4)
    idx = xs.index(current)
    glow_points(ax, xs[idx], ys[idx], ORANGE, size=30, zorder=6)
    ax.set_title(title, color=MUTED, fontsize=7.2, loc="left", pad=5,
                 family="DejaVu Sans Mono")
    ax.set_xlabel(xlabel, fontsize=6.7, labelpad=2, family="DejaVu Sans Mono")
    ax.tick_params(axis="both", labelsize=6.2, length=2, pad=2, colors=DIM)
    ax.grid(axis="y", color=GRID, lw=0.45, alpha=0.6)
    ax.margins(x=0.07, y=0.24)
    ax.set_xticks([xs[0], xs[len(xs) // 2], xs[-1]])
    ax.text(0.0, -0.43, note, transform=ax.transAxes, color=DIM, fontsize=5.9,
            family="DejaVu Sans Mono", va="top")
    return ax


def add_count_legend(fig: plt.Figure, cmax: int, entries: list[tuple[str, str]],
                     ticks: list[int], count_name: str,
                     rect=(0.065, 0.105, 0.47, 0.060),
                     title="HUE = imbalance sign   /   BRIGHTNESS = crowding count c"):
    """Vertical category=hue; horizontal log ladder=brightness."""
    ax = fig.add_axes(list(rect))
    no_spines(ax)
    n, samples = len(entries), 512
    u = np.linspace(0, 1, samples)
    counts = np.exp(u * math.log(cmax)) if cmax > 1 else np.ones(samples)
    image = np.zeros((n, samples, 3))
    for row, (_, color) in enumerate(entries):
        image[row, :, :] = np.array([rgb_for(color, max(1, c), cmax) for c in counts])
    ax.imshow(image, extent=(0, 1, 0, n), origin="lower", aspect="auto",
              interpolation="bilinear", zorder=2)
    positions = [math.log(t) / math.log(cmax) if cmax > 1 else 0 for t in ticks]
    ax.set_xticks(positions, [str(t) for t in ticks])
    ax.set_yticks(np.arange(n) + 0.5, [x[0] for x in entries])
    ax.tick_params(axis="x", labelsize=6.6, colors=MUTED, length=2, pad=3)
    ax.tick_params(axis="y", labelsize=6.6, colors=MUTED, length=0, pad=5)
    ax.set_xlim(0, 1); ax.set_ylim(0, n)
    ax.set_title(title, color=MUTED, fontsize=6.8, loc="left", pad=6,
                 family="DejaVu Sans Mono")
    ax.set_xlabel(f"LOG LADDER · c = {count_name} · zero counts are hollow",
                  color=DIM, fontsize=6.0, labelpad=3, family="DejaVu Sans Mono")
    return ax


def add_footer(fig: plt.Figure, honesty: str, caption: str, source_lines: list[str]):
    assert len(source_lines) <= 2
    fig.text(0.06, 0.075, honesty, color=MINT, fontsize=6.35,
             family="DejaVu Sans Mono", va="top")
    fig.text(0.06, 0.058, caption, color=MUTED, fontsize=6.35,
             family="DejaVu Sans Mono", va="top")
    for i, line in enumerate(source_lines):
        fig.text(0.06, 0.041 - i * 0.015, line, color=DIM, fontsize=5.25,
                 family="DejaVu Sans Mono", va="top")
    fig.text(0.94, 0.008, ATTRIBUTION, color="#8d857a", fontsize=5.75,
             ha="right", va="bottom")


def draw_ruler_field(ax: plt.Axes, rulers: list[dict], cmax: int,
                     row_gap: float, row_pad: float, x_tick: int,
                     left_label, right_label=True):
    """True shared x scale; exact vertical counts; no normalized lengths."""
    n = len(rulers)
    dmax = max(int(r["D"]) for r in rulers)
    centers = [(n - 1 - i) * row_gap for i in range(n)]
    ax.set_xlim(-0.155 * dmax, 1.155 * dmax)
    ax.set_ylim(-row_pad, centers[0] + row_pad)
    no_spines(ax); ax.set_yticks([])
    ax.set_xticks(np.arange(0, dmax + 1, x_tick))
    ax.xaxis.set_major_formatter(FuncFormatter(lambda x, pos: f"{x:,.0f}"))
    ax.tick_params(axis="x", labelsize=6.8, colors=MUTED, length=2, pad=4)
    ax.grid(axis="x", color=GRID, lw=0.45, alpha=0.38)
    ax.set_xlabel("INTEGER COORDINATE · SHARED HORIZONTAL SCALE (UNITS)",
                  fontsize=6.7, labelpad=5, family="DejaVu Sans Mono")
    for ruler, yc in zip(rulers, centers):
        D = int(ruler["D"])
        ax.plot([0, D], [yc, yc], color="#395066", alpha=0.42, lw=0.65, zorder=1)
        ax.text(-0.018 * dmax, yc + row_gap * 0.22, left_label(ruler),
                ha="right", va="center", color=WHITE, fontsize=7.1,
                family="DejaVu Sans Mono", linespacing=1.35)
        if right_label:
            ax.text(D + 0.014 * dmax, yc + row_gap * 0.20,
                    f"D={D:,}\nr={int(ruler['radius'])}", ha="left", va="center",
                    color=MUTED, fontsize=6.1, family="DejaVu Sans Mono",
                    linespacing=1.4)
        for j, mark in enumerate(ruler["marks"]):
            L, Rt = int(ruler["L"][j]), int(ruler["Rt"][j])
            imb, count = int(ruler["imbalance"][j]), int(ruler["count"][j])
            hue = CYAN if imb < 0 else MAGENTA if imb > 0 else VIOLET
            color = rgb_for(hue, count, cmax)
            if count == 0:
                ax.scatter([mark], [yc], s=17, facecolors="none",
                           edgecolors="#607086", linewidths=0.65, zorder=7)
            else:
                glow_points(ax, mark, yc, color, size=18)
            if Rt > 0:
                glow_line(ax, [mark, mark], [yc, yc + Rt], color, width=0.85,
                          alpha=0.46 + 0.45 * math.sqrt(count / cmax), zorder=4)
                ax.scatter([mark], [yc + Rt], marker="^", s=10, color=color,
                           edgecolors="none", zorder=7)
            if L > 0:
                glow_line(ax, [mark, mark], [yc, yc - L], color, width=0.85,
                          alpha=0.46 + 0.45 * math.sqrt(count / cmax), zorder=4)
                ax.scatter([mark], [yc - L], marker="v", s=10, color=color,
                           edgecolors="none", zorder=7)
    return centers


def ordered_read(a):
    ledger_d = defaultdict(list)
    steps = []
    for j, coordinate in enumerate(a):
        collisions, arrivals = [], []
        for i in range(j):
            item = (i, j, coordinate - a[i], j - i)
            for previous in ledger_d[item[2]]:
                collisions.append((previous, item))
            arrivals.append(item)
            ledger_d[item[2]].append(item)
        steps.append(dict(j=j, coordinate=coordinate, arrivals=arrivals,
                          collisions=collisions))
    return steps


def load_and_validate(root: Path):
    holdout_dir = root / "results/run_orders_v1_1/SINGER_BOSE_HOLDOUT"
    paths = {
        "holdout": holdout_dir / "holdout_rulers.json",
        "ledger": holdout_dir / "try4_crowding_ledger.csv",
        "eye2": holdout_dir / "eye2_readings.json",
        "s8": root / ".ultramath/smx1u3jh7/m1/S8_pairs.csv",
        "face_lab": root / "results/run_orders_v1_1/staged/Face_Lab_Ordered_Light_v1_1.html",
    }
    hashes = {key: sha256_file(path) for key, path in paths.items()}
    print("INPUT SHA-256 (verbatim files used for every plotted value):")
    for key, path in paths.items():
        print(f"  {project_relative(path, root)}\n    {hashes[key]}  [{key}]")
    holdout = json.loads(paths["holdout"].read_text())
    eye2 = json.loads(paths["eye2"].read_text())
    with paths["ledger"].open(newline="") as f:
        ledger = list(csv.DictReader(f))
    with paths["s8"].open(newline="") as f:
        s8 = list(csv.DictReader(f))

    selected, audit_rows = {"singer": [], "bose": []}, []
    for family in ("singer", "bose"):
        cuts = holdout[family]
        assert len(cuts) == 10, (family, len(cuts))
        for cut in cuts:
            q, k, D = int(cut["q"]), int(cut["k"]), int(cut["D"])
            marks = [int(x) for x in cut["marks"]]
            assert len(marks) == k and marks[0] == 0 and marks[-1] == D
            assert all(a < b for a, b in zip(marks, marks[1:]))
            differences = [marks[j] - marks[i] for j in range(k) for i in range(j)]
            assert len(set(differences)) == len(differences), f"non-Sidon {cut['family']}"
            radius = int(eye2[f"{family}-q{q}"]["rad"])
            rows = [r for r in ledger if r["family"] == cut["family"]
                    and int(r["radius"]) == radius]
            assert len(rows) == k, (cut["family"], radius, len(rows), k)
            L, Rt, imbalance, count = [], [], [], []
            for j, (r, mark) in enumerate(zip(rows, marks)):
                assert int(r["mark"]) == mark
                assert int(r["q"]) == q and int(r["k"]) == k and int(r["D"]) == D
                lv, rv = int(r["L"]), int(r["Rt"])
                iv, cv = int(r["imbalance"]), int(r["count"])
                assert iv == rv - lv and cv == lv + rv
                L.append(lv); Rt.append(rv); imbalance.append(iv); count.append(cv)
                audit_rows.append(dict(
                    plate=f"A3_{family}", record_type="mark", family=cut["family"],
                    q=q, k=k, D=D, radius=radius, mark_index=j, mark=mark,
                    L=lv, Rt=rv, imbalance=iv, count=cv, new_returns="",
                    repeated_delay="", source=project_relative(paths["ledger"], root)))
            selected[family].append(dict(
                family=cut["family"], q=q, k=k, D=D, radius=radius, marks=marks,
                L=L, Rt=Rt, imbalance=imbalance, count=count))
        assert all(min(r["imbalance"]) < 0 < max(r["imbalance"])
                   for r in selected[family]), f"sign title false for {family}"

    primary = defaultdict(list)
    for r in s8:
        if r["family"].startswith("team-opt-k") and r["radius_name"] == "PRIMARY":
            primary[r["family"]].append(r)
    optima = []
    for k in range(8, 17):
        family = f"team-opt-k{k}"
        rows = sorted(primary[family], key=lambda r: int(r["mark_index"]))
        assert len(rows) == k, (family, len(rows))
        D, radius = int(rows[0]["D"]), int(rows[0]["rad"])
        marks = [int(r["mark"]) for r in rows]
        assert marks[0] == 0 and marks[-1] == D
        assert all(int(r["k"]) == k and int(r["D"]) == D for r in rows)
        L = [int(r["l"]) for r in rows]
        Rt = [int(r["rt"]) for r in rows]
        imbalance = [int(r["imbalance"]) for r in rows]
        count = [int(r["crowding_count"]) for r in rows]
        for j, r in enumerate(rows):
            assert imbalance[j] == Rt[j] - L[j] and count[j] == L[j] + Rt[j]
            if r["reflected_mark"]:
                assert int(r["reflected_mark"]) == D - marks[j]
            audit_rows.append(dict(
                plate="A3_optima", record_type="mark", family=family, q="", k=k, D=D,
                radius=radius, mark_index=j, mark=marks[j], L=L[j], Rt=Rt[j],
                imbalance=imbalance[j], count=count[j], new_returns="",
                repeated_delay="", source=project_relative(paths["s8"], root)))
        optima.append(dict(family=family, q="", k=k, D=D, radius=radius, marks=marks,
                           L=L, Rt=Rt, imbalance=imbalance, count=count))
    assert len(optima) == 9

    # Claim B is outside try4. Read the owner's arrays and replay Ordered Light.
    html = paths["face_lab"].read_text()
    match = re.search(r"const memoryA=\[([0-9,]+)\],memoryB=\[([0-9,]+)\]", html)
    if not match:
        raise ValueError("Claim B memory arrays not found in Face Lab source")
    memory = [[int(x) for x in group.split(",")] for group in match.groups()]
    assert len(memory[0]) == len(memory[1]) == 9
    reads = [ordered_read(a) for a in memory]
    tags = [sorted((j - i, m[j] - m[i]) for j in range(len(m)) for i in range(j))
            for m in memory]
    assert tags[0] == tags[1] and len(tags[0]) == 36
    first = []
    for label, a, steps in zip(("A", "B"), memory, reads):
        colliding_step = next(s for s in steps if s["collisions"])
        events = []
        for previous, new in colliding_step["collisions"]:
            delay = new[2]
            assert delay == a[new[1]] - a[new[0]] == a[previous[1]] - a[previous[0]]
            events.append(dict(delay=delay,
                               previous_pair=[a[previous[0]], a[previous[1]]],
                               new_pair=[a[new[0]], a[new[1]]]))
        assert len(events) == 2
        first.append(dict(label=label, coordinate=colliding_step["coordinate"],
                          step=colliding_step["j"], collisions=events))
        delay_text = ";".join(str(e["delay"]) for e in events)
        for j, (mark, step) in enumerate(zip(a, steps)):
            audit_rows.append(dict(
                plate="A3_claim_b", record_type="mark", family=f"memory-{label}", q="",
                k=len(a), D=a[-1] - a[0], radius="", mark_index=j, mark=mark,
                L="", Rt="", imbalance="", count="", new_returns=len(step["arrivals"]),
                repeated_delay=delay_text if j == colliding_step["j"] else "",
                source=project_relative(paths["face_lab"], root)))
    assert first[0]["coordinate"] == 8 and first[1]["coordinate"] == 9
    return dict(paths=paths, hashes=hashes, selected=selected, optima=optima,
                memory=memory, reads=reads, tags=tags, first=first,
                audit_rows=audit_rows)


def source_lines(data, keys: list[str], root: Path) -> list[str]:
    del root  # basenames are enough on-artwork; full paths/hashes go in JSON + stdout.
    parts = [f"{data['paths'][k].name}·{data['hashes'][k][:10]}…" for k in keys]
    split = (len(parts) + 1) // 2
    lines = ["SOURCES " + " | ".join(parts[:split]),
             "        " + " | ".join(parts[split:])]
    return [line for line in lines if line.strip()]


def make_family_plate(family: str, rulers: list[dict], data, root: Path,
                      path: Path) -> dict:
    pretty, hero = family.upper(), rulers[-1]
    cmax = max(max(r["count"]) for r in rulers)
    fig = make_figure()
    add_header(fig, f"A3 / RULER ATLAS / {pretty}",
               [f"TEN {pretty} CUTS, TRUE SCALE.",
                "Left- and right-heavy marks occur on every ruler."],
               "Stored integer coordinates; selected crowding radius; no invented positions.")
    add_state(fig, f"{hero['D']:,}", f"INTEGER UNITS · SPAN D AT q={hero['q']}",
              f"{hero['k']} MARKS\nq={hero['q']}  r={hero['radius']}",
              [f"k={rulers[0]['k']}…{hero['k']} · {len(rulers)} stored cuts",
               f"q={rulers[0]['q']}…{hero['q']} · eye2 radii",
               "x=coordinate · y=L,Rt [marks]",
               f"ledger sha {data['hashes']['ledger'][:10]}…",
               f"rulers sha {data['hashes']['holdout'][:10]}…",
               f"eye2 sha {data['hashes']['eye2'][:10]}…"])
    ax = fig.add_axes([0.075, 0.185, 0.865, 0.492])
    draw_ruler_field(ax, rulers, cmax, row_gap=34, row_pad=19, x_tick=500,
                     left_label=lambda r: f"q={r['q']}\nk={r['k']}")
    ax.set_title("UP = Rt   /   DOWN = L   /   ARROW LENGTH = NEARBY MARKS WITHIN RADIUS r",
                 loc="left", color=MUTED, fontsize=6.9, pad=9,
                 family="DejaVu Sans Mono")
    add_law(fig, [r["k"] for r in rulers], [r["D"] for r in rulers], hero["k"],
            "marks k", "EXACT DISCRETE READING · SPAN D(k)",
            "stored points · dot=q59 · connectors are not a fit")
    add_count_legend(fig, cmax, [("Rt > L", MAGENTA), ("Rt = L", VIOLET),
                                  ("L > Rt", CYAN)], [1, 2, 5, 10, 20],
                     "nearby marks in radius r")
    fig.text(0.61, 0.144, "READING THE FIELD", color=MUTED, fontsize=6.9,
             family="DejaVu Sans Mono", fontweight="bold")
    fig.text(0.61, 0.126,
             "x is never normalized: long cuts really are longer.\n"
             "Vertical shafts are counts, not geometric distances.\n"
             "Colour gives Rt−L sign; brightness gives c=L+Rt.",
             color=MUTED, fontsize=6.65, va="top", linespacing=1.65,
             family="DejaVu Sans Mono")
    honesty = ("EXACT INTEGER COORDINATES + LEDGER COUNTS · VERIFIED SIDON HOLDOUT / "
               "DESCRIPTIVE ONLY · NO h(N) OR OPTIMALITY BOUND CLAIMED")
    caption = (f"SCOPE {len(rulers)} {family} cuts at the eye2-selected radii · GRADE verified rulers, "
               "descriptive crowding · one shared horizontal unit scale; vertical count units.")
    add_footer(fig, honesty, caption, source_lines(data, ["holdout", "ledger", "eye2"], root))
    fig.savefig(path, dpi=DPI, facecolor=BLACK, edgecolor="none")
    plt.close(fig)
    return {"plate": family, "image": path.name,
            "state": {"D": hero["D"], "k": hero["k"],
                      "radius": hero["radius"], "q": hero["q"]},
            "curve_points": [{"k": r["k"], "D": r["D"]} for r in rulers],
            "crowding_count_max": cmax}


def make_optima_plate(rulers: list[dict], data, root: Path, path: Path) -> dict:
    hero = rulers[-1]
    cmax = max(max(r["count"]) for r in rulers)
    fig = make_figure()
    add_header(fig, "A3 / RULER ATLAS / DECLARED OPTIMA",
               ["NINE OPTIMA, ONE EXACT SCALE.",
                "Primary-radius crowding remains sparse and local."],
               "All nine k=8…16 mark arrays reconstructed from the S8 PRIMARY ledger slice.")
    add_state(fig, f"{hero['D']:,}", f"INTEGER UNITS · SPAN D AT k={hero['k']}",
              f"{hero['k']} MARKS\nPRIMARY  r={hero['radius']}",
              [f"k=8…16 · {sum(r['k'] for r in rulers)} mark rows",
               "PRIMARY slice · SECONDARY excluded",
               "x=coordinate · y=L,Rt [marks]",
               f"S8 sha {data['hashes']['s8'][:10]}…",
               "source label team-opt-k8…k16",
               "no interpolation / no rescaling"])
    ax = fig.add_axes([0.075, 0.185, 0.865, 0.492])
    draw_ruler_field(ax, rulers, cmax, row_gap=10, row_pad=5.5, x_tick=25,
                     left_label=lambda r: f"k={r['k']}\nD={r['D']}", right_label=True)
    ax.set_title("UP = Rt   /   DOWN = L   /   PRIMARY RADIUS SHOWN AT EACH RIGHT END",
                 loc="left", color=MUTED, fontsize=6.9, pad=9,
                 family="DejaVu Sans Mono")
    add_law(fig, [r["k"] for r in rulers], [r["D"] for r in rulers], hero["k"],
            "marks k", "EXACT DISCRETE READING · OPTIMUM SPAN D(k)",
            "stored points · dot=k16 · optimality not re-proved here")
    add_count_legend(fig, cmax, [("Rt > L", MAGENTA), ("Rt = L", VIOLET),
                                  ("L > Rt", CYAN)], [1, 2, 3],
                     "nearby marks in radius r")
    fig.text(0.61, 0.144, "READING THE FIELD", color=MUTED, fontsize=6.9,
             family="DejaVu Sans Mono", fontweight="bold")
    fig.text(0.61, 0.126,
             "One radius per ruler, exactly the PRIMARY row in S8.\n"
             "Hollow marks have c=0; positive counts use log brightness.\n"
             "All 108 mark rows are plotted; no coordinates supplied by hand.",
             color=MUTED, fontsize=6.65, va="top", linespacing=1.65,
             family="DejaVu Sans Mono")
    honesty = ("EXACT INTEGER COORDINATES + S8 COUNTS · OPTIMALITY IS THE VERIFIED TEAM SOURCE LABEL, "
               "NOT A NEW PROOF · NO ASYMPTOTIC BOUND CLAIMED")
    caption = ("SCOPE declared team-opt k=8…16 at PRIMARY radii · GRADE verified coordinate/ledger replay, "
               "descriptive · arrow shafts are mark counts, not physical vectors.")
    add_footer(fig, honesty, caption, source_lines(data, ["s8"], root))
    fig.savefig(path, dpi=DPI, facecolor=BLACK, edgecolor="none")
    plt.close(fig)
    return {"plate": "optima", "image": path.name,
            "state": {"D": hero["D"], "k": hero["k"], "radius": hero["radius"]},
            "curve_points": [{"k": r["k"], "D": r["D"]} for r in rulers],
            "crowding_count_max": cmax}


def draw_claim_line(ax, a: list[int], steps: list[dict], first: dict,
                    yc: float, hue: str, cmax=8, draw_all_labels=True,
                    repeat_label=True):
    D = a[-1] - a[0]
    ax.plot([0, D], [yc, yc], color=hue, lw=0.7, alpha=0.26, zorder=1)
    for j, (mark, step) in enumerate(zip(a, steps)):
        count = len(step["arrivals"])
        color = rgb_for(hue, count, cmax)
        if count == 0:
            ax.scatter([mark], [yc], s=52, facecolors="none", edgecolors=hue,
                       linewidths=0.65, alpha=0.55, zorder=5)
        else:
            glow_points(ax, mark, yc, color, size=48, zorder=6)
        if draw_all_labels:
            ax.text(mark, yc - 0.36, str(mark), color=WHITE, fontsize=7.8,
                    ha="center", va="top", family="DejaVu Sans Mono")
    j = first["step"]
    glow_line(ax, [first["coordinate"], first["coordinate"]], [yc - 0.18, yc + 0.32],
              rgb_for(hue, j, cmax), width=1.8, alpha=0.95, zorder=8)
    if repeat_label:
        ax.text(first["coordinate"], yc + 0.46,
                f"FIRST REPEAT / {first['label']} at {first['coordinate']}",
                color=hue, fontsize=8.0, fontweight="bold", ha="center", va="bottom",
                family="DejaVu Sans Mono")


def make_claim_b_plate(memory, reads, first, data, root: Path, path: Path) -> dict:
    fig = make_figure()
    add_header(fig, "A3 / RULER ATLAS / CLAIM B DETAIL",
               ["SAME 36 TAGS. A DIFFERENT FIRST REPEAT.",
                "The ordered reader separates A at 8 from B at 9."],
               "Two nine-mark arrays from the owner's Face Lab; ordered collisions recomputed exactly.")
    add_state(fig, "36", "SHARED (RANK, DELAY) TAGS · EACH RULER",
              "FIRST REPEAT\nA: 8   /   B: 9",
              ["k=9 · D=21 · two stored arrays",
               "hue=A/B · brightness=new returns",
               "arc width=delay · all 4 collisions",
               f"Face Lab sha {data['hashes']['face_lab'][:10]}…",
               "A: d=7,1  /  B: d=7,2",
               "no crowding field for this pair"])
    hues = [CYAN, MAGENTA]
    cmax = max(len(s["arrivals"]) for steps in reads for s in steps)
    ax = fig.add_axes([0.09, 0.485, 0.84, 0.18])
    no_spines(ax)
    ax.set_xlim(-1.4, 22.4); ax.set_ylim(-2.45, 2.65)
    ax.set_yticks([]); ax.set_xticks(range(0, 22, 3))
    ax.tick_params(axis="x", labelsize=6.6, length=2, pad=3)
    ax.grid(axis="x", color=GRID, lw=0.45, alpha=0.5)
    ax.set_xlabel("INTEGER MARK COORDINATE · FULL RULERS / SHARED TRUE SCALE",
                  fontsize=6.5, family="DejaVu Sans Mono")
    ax.set_title("FULL CLAIM B PAIR · DOT BRIGHTNESS = NUMBER OF NEW (RANK, DELAY) RETURNS AT THAT MARK",
                 loc="left", color=MUTED, fontsize=6.8, pad=8, family="DejaVu Sans Mono")
    for a, steps, f, yc, hue in zip(memory, reads, first, [1.35, -1.35], hues):
        draw_claim_line(ax, a, steps, f, yc, hue, cmax)
        ax.text(-0.55, yc, f["label"], color=hue, fontsize=16, ha="center", va="center",
                fontweight="bold")

    zx = fig.add_axes([0.105, 0.225, 0.81, 0.18])
    no_spines(zx)
    zx.set_xlim(-0.8, 10.3); zx.set_ylim(-2.35, 2.65)
    zx.set_yticks([]); zx.set_xticks(range(0, 11))
    zx.tick_params(axis="x", labelsize=7, length=2, pad=3)
    zx.grid(axis="x", color=GRID, lw=0.45, alpha=0.5)
    zx.set_xlabel("MAGNIFIED COORDINATES 0…10 · ARC WIDTH = REPEATED DELAY; ARC HEIGHT IS DISPLAY ONLY",
                  fontsize=6.35, family="DejaVu Sans Mono")
    zx.set_title("COLLISION GEOMETRY · NO CROWDING ARROWS ARE INVENTED FOR CLAIM B",
                 loc="left", color=MUTED, fontsize=6.8, pad=8, family="DejaVu Sans Mono")
    for a, steps, f, yc, hue in zip(memory, reads, first, [1.25, -1.25], hues):
        draw_claim_line(zx, a, steps, f, yc, hue, cmax, draw_all_labels=False,
                        repeat_label=False)
        for mark in a:
            if mark <= 10:
                zx.text(mark, yc - 0.32, str(mark), color=WHITE, fontsize=7.3,
                        ha="center", va="top", family="DejaVu Sans Mono")
        events = sorted(f["collisions"], key=lambda e: -e["delay"])
        for event_index, event in enumerate(events):
            height = 1.25 - 0.55 * event_index
            label_y = 0.72 - 0.32 * event_index
            for pair in [event["previous_pair"], event["new_pair"]]:
                x1, x2 = pair
                width = x2 - x1
                arc = Arc(((x1 + x2) / 2, yc), width=2 * width, height=height,
                          theta1=0, theta2=180, color=hue, lw=1.4, alpha=0.9, zorder=8)
                arc.set_path_effects([patheffects.withStroke(linewidth=5,
                                                            foreground=hue, alpha=0.08)])
                zx.add_patch(arc)
                zx.text((x1 + x2) / 2, yc + label_y, f"d={width}", color=hue, fontsize=7,
                        ha="center", va="bottom", family="DejaVu Sans Mono")
        zx.text(-0.52, yc, f["label"], color=hue, fontsize=15, ha="center", va="center",
                fontweight="bold")

    law = fig.add_axes([0.615, 0.095, 0.325, 0.070])
    no_spines(law)
    js = list(range(9)); arrivals = js
    law.plot(js, arrivals, color=ORANGE, lw=1.0, alpha=0.82)
    law.scatter(js, arrivals, color=ORANGE, s=9, alpha=0.58)
    glow_points(law, 4, 4, ORANGE, size=26)
    law.set_title("EXACT READ LAW · NEW RETURNS = j", loc="left", color=MUTED,
                  fontsize=6.8, pad=4, family="DejaVu Sans Mono")
    law.set_xlabel("read step j · dot=first-repeat step", fontsize=6.0, labelpad=2,
                   family="DejaVu Sans Mono")
    law.tick_params(labelsize=5.8, length=2, pad=2, colors=DIM)
    law.set_xticks([0, 2, 4, 6, 8]); law.set_yticks([0, 2, 4, 6, 8])
    law.grid(axis="y", color=GRID, lw=0.4)
    add_count_legend(fig, cmax, [("ruler B", MAGENTA), ("ruler A", CYAN)],
                     [1, 2, 4, 8], "new returns at read step j",
                     rect=(0.065, 0.105, 0.44, 0.040),
                     title="HUE = ruler label   /   BRIGHTNESS = exact new-return count")
    honesty = ("ORDERED REPLAY · CLAIM B IS NOT A SIDON PAIR · REPEATS ARE THE PHENOMENON · "
               "NO CROWDING OR h(N) CLAIM")
    caption = ("SCOPE owner's two Claim B arrays · GRADE exact integer recomputation / computational witness · "
               "both collisions at each first-repeat step drawn; 36-tag equality is unordered.")
    add_footer(fig, honesty, caption, source_lines(data, ["face_lab"], root))
    fig.savefig(path, dpi=DPI, facecolor=BLACK, edgecolor="none")
    plt.close(fig)
    return {"plate": "claim_b", "image": path.name,
            "state": {"shared_tags": len(data["tags"][0]),
                      "first_repeat_coordinates": [f["coordinate"] for f in first]},
            "first_repeat": first, "curve_points": [{"j": j, "new_returns": j} for j in js],
            "new_return_count_max": cmax}


def write_audit_csv(rows: list[dict], path: Path) -> None:
    fields = ["plate", "record_type", "family", "q", "k", "D", "radius",
              "mark_index", "mark", "L", "Rt", "imbalance", "count",
              "new_returns", "repeated_delay", "source"]
    with path.open("x", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader(); writer.writerows(rows)


def write_contact(paths: list[Path], out: Path) -> None:
    contact = Image.new("RGB", (W, H), BLACK)
    positions = [(0, 0), (W // 2, 0), (0, H // 2), (W // 2, H // 2)]
    for p, xy in zip(paths, positions):
        im = Image.open(p).convert("RGB")
        assert im.size == (W, H)
        im = im.resize((W // 2, H // 2), Image.Resampling.LANCZOS)
        contact.paste(im, xy)
    contact.save(out, format="PNG", optimize=True)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project-root", help="repository root (otherwise discovered)")
    parser.add_argument("--output-dir", help="default: <root>/results/figures/atlas")
    args = parser.parse_args()
    root = find_root(args.project_root)
    out = Path(args.output_dir).resolve() if args.output_dir else root / "results/figures/atlas"
    assert matplotlib.__version__.startswith("3.11."), matplotlib.__version__
    collisions = [name for name in [*IMAGE_NAMES, *AUX_NAMES] if (out / name).exists()]
    if collisions:
        raise FileExistsError(f"NEW-files-only refusal: existing outputs {collisions} in {out}")
    out.mkdir(parents=True, exist_ok=True)
    data = load_and_validate(root)
    print("Validated 20 holdout cuts, 9 PRIMARY optima, and the Claim B ordered replay.")
    print(f"Intermediate plotted-value rows: {len(data['audit_rows'])}")
    image_paths = {name: out / name for name in IMAGE_NAMES}
    summaries = [
        make_family_plate("singer", data["selected"]["singer"], data, root,
                          image_paths[IMAGE_NAMES[0]]),
        make_family_plate("bose", data["selected"]["bose"], data, root,
                          image_paths[IMAGE_NAMES[1]]),
        make_optima_plate(data["optima"], data, root, image_paths[IMAGE_NAMES[2]]),
        make_claim_b_plate(data["memory"], data["reads"], data["first"], data, root,
                           image_paths[IMAGE_NAMES[3]]),
    ]
    for name in IMAGE_NAMES[:4]:
        with Image.open(image_paths[name]) as im:
            assert im.size == (W, H), (name, im.size)
    write_contact([image_paths[n] for n in IMAGE_NAMES[:4]], image_paths[IMAGE_NAMES[4]])
    write_audit_csv(data["audit_rows"], out / AUX_NAMES[0])
    script_dest = out / "A3_ruler_atlas.py"
    if Path(__file__).resolve() != script_dest.resolve():
        if script_dest.exists():
            raise FileExistsError(f"NEW-files-only refusal: {script_dest}")
        shutil.copyfile(__file__, script_dest)
    provenance = {
        "deliverable": "A3 — THE RULER ATLAS",
        "render": {"width": W, "height": H, "dpi": DPI,
                   "matplotlib": matplotlib.__version__, "numpy": np.__version__,
                   "backend": "Agg", "new_files_only": True},
        "project_root": str(root),
        "inputs": [{"key": key, "path": project_relative(path, root),
                    "absolute_path": str(path.resolve()), "sha256": data["hashes"][key]}
                   for key, path in data["paths"].items()],
        "source_scope_note": ("Face_Lab_Ordered_Light_v1_1.html is a supplemental named input "
                              "required specifically for the owner's Claim B arrays; it is hashed "
                              "and its coordinates are replayed, never transcribed by hand."),
        "channels": {
            "holdout_and_optima": "hue=sign(Rt-L); positive-count brightness=log(c), c=L+Rt; c=0 hollow",
            "claim_b": "hue=ruler A/B; positive brightness=log(new return count); zero hollow",
            "orange": "exact discrete law panels only; no smoothing or fitted curve",
        },
        "plates": summaries,
        "claim_b_tags_equal": data["tags"][0] == data["tags"][1],
        "claim_b_tag_count": len(data["tags"][0]),
        "claim_b_shared_tags": [{"rank": rank, "delay": delay} for rank, delay in data["tags"][0]],
        "plotted_value_csv": AUX_NAMES[0],
        "plotted_value_rows": len(data["audit_rows"]),
        "checks": [
            "20/20 holdout mark arrays equal the selected-radius ledger arrays",
            "20/20 holdout rulers have all pair differences distinct",
            "392 Singer + 382 Bose selected mark rows: imbalance=Rt-L and count=L+Rt",
            "108/108 optimum PRIMARY mark rows loaded and cross-checked",
            "36/36 Claim B (rank,delay) tags match; ordered first repeats are 8 and 9",
            "All four source plates exactly 1080x1350 pixels",
        ],
    }
    outputs = []
    for name in [*IMAGE_NAMES, AUX_NAMES[0], "A3_ruler_atlas.py"]:
        p = out / name
        outputs.append({"path": project_relative(p, root), "sha256": sha256_file(p)})
    provenance["output_sha256"] = outputs
    with (out / AUX_NAMES[1]).open("x") as f:
        json.dump(provenance, f, indent=2, ensure_ascii=False); f.write("\n")
    print("OUTPUT SHA-256:")
    for row in outputs + [{"path": project_relative(out / AUX_NAMES[1], root),
                           "sha256": sha256_file(out / AUX_NAMES[1])}]:
        print(f"  {row['path']}\n    {row['sha256']}")
    print(f"A3 COMPLETE · {len(data['audit_rows'])} intermediate values · {len(outputs)+1} outputs")


if __name__ == "__main__":
    main()
