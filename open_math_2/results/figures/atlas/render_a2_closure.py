#!/usr/bin/env python3
"""A2 — exact discrete closure animation, rendered in the Atlas grammar.

Every scientific value is read from GAP_09_pairs_k16.csv. Run metadata is
checked against the frozen pre-declaration and lead package; mark-index arcs
are parsed, not guessed, from the SHA-matched closure engine. The 16 states
(census, window, pairs 1..14) each receive exactly 30 frames. No count,
marker position, arc endpoint, or colour luminance is interpolated.

Default: write a NEW 1080x1350 H.264 MP4 (480 frames, 30 fps, 16 s), the
pair-10 poster (the A1 instant), an intermediate-value ledger, an encoder fallback script,
and a provenance/validation manifest beside this script. Existing artifacts
are never overwritten.
"""
from __future__ import annotations

import argparse
import ast
import csv
import hashlib
import json
import math
from pathlib import Path
import re
import shlex
import shutil
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1080, 1350
FPS = 30
FRAMES_PER_STATE = 30
NFRAMES = 16 * FRAMES_PER_STATE
POSTER_FRAME = 330  # pair 10: 13,354 survivors; the same instant as A1
FIBER = "71-75-85"  # the same declared fiber as A1 — THE COLLAPSE FIELD
ORANGE = (255, 172, 82)
WHITE = (239, 240, 244)
MUTED = (142, 143, 157)
BLACK = (0, 0, 0)


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def repo_root() -> Path:
    p = subprocess.run(
        ["git", "rev-parse", "--show-toplevel"],
        check=True, capture_output=True, text=True,
    )
    return Path(p.stdout.strip()).resolve()


def font(size: int, bold: bool = False, mono: bool = False) -> ImageFont.FreeTypeFont:
    if mono:
        name = "DejaVuSansMono-Bold.ttf" if bold else "DejaVuSansMono.ttf"
    else:
        name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    path = Path("/usr/share/fonts/truetype/dejavu") / name
    if not path.exists():
        raise FileNotFoundError(f"required deterministic font is missing: {path}")
    return ImageFont.truetype(str(path), size=size)


F = {
    "overline": font(12, bold=True, mono=True),
    "title": font(38, bold=True),
    "subtitle": font(16),
    "huge": font(58),
    "state": font(18, bold=True, mono=True),
    "delta": font(13, mono=True),
    "section": font(12, bold=True, mono=True),
    "body": font(13),
    "small": font(11),
    "tiny": font(9),
    "tiny_mono": font(9, mono=True),
    "param": font(12, mono=True),
    "param_bold": font(12, bold=True, mono=True),
    "credit": font(12),
    "honesty": font(12, bold=True, mono=True),
}


def text(draw: ImageDraw.ImageDraw, xy, value: str, face="body", fill=WHITE, anchor="lt"):
    draw.text(xy, value, font=F[face], fill=fill, anchor=anchor)


def composite(base: Image.Image, layer: Image.Image) -> None:
    base.alpha_composite(layer)


def scaled(rgb, value: float):
    return tuple(int(round(max(0.0, min(1.0, value)) * c)) for c in rgb)


# Discrete hue is an event label. Peak RGB value separately encodes log10(count).
HUES = [
    (164, 177, 195),  # C: census, pre-filter
    (202, 157, 255),  # W: the two window filters
    (105, 239, 255),  # pair 1
    (76, 207, 255),
    (82, 157, 255),
    (113, 119, 255),
    (151, 91, 250),
    (192, 79, 244),
    (229, 76, 213),
    (249, 78, 171),
    (250, 86, 124),
    (247, 113, 100),
    (226, 151, 96),
    (186, 207, 96),
    (108, 224, 154),
    (78, 224, 204),   # pair 14
]
EVENT_NAMES = ["C", "W"] + [str(i) for i in range(1, 15)]
UNITS = ["CANDIDATES", "SURVIVORS"] + ["SURVIVORS"] * 14


def safe_index(expr: str, k: int, m: int) -> int:
    """Evaluate only integer constants, k/m, + and - in an engine index."""
    node = ast.parse(expr.strip(), mode="eval").body

    def visit(n):
        if isinstance(n, ast.Constant) and type(n.value) is int:
            return n.value
        if isinstance(n, ast.Name) and n.id in {"k", "m"}:
            return {"k": k, "m": m}[n.id]
        if isinstance(n, ast.BinOp) and isinstance(n.op, (ast.Add, ast.Sub)):
            a, b = visit(n.left), visit(n.right)
            return a + b if isinstance(n.op, ast.Add) else a - b
        if isinstance(n, ast.UnaryOp) and isinstance(n.op, (ast.UAdd, ast.USub)):
            a = visit(n.operand)
            return a if isinstance(n.op, ast.UAdd) else -a
        raise ValueError(f"non-integer index expression in engine: {expr!r}")

    ans = visit(node)
    if not isinstance(ans, int) or not 0 <= ans < k:
        raise ValueError(f"bad mark index {ans} from {expr!r}")
    return ans


def parse_events(engine_text: str, k: int) -> list[tuple[int, int]]:
    match = re.search(r"events=\{\{(.*?)\}\};", engine_text, flags=re.S)
    if not match:
        raise ValueError("could not locate engine events table")
    m = (k - 1) // 2
    pairs = []
    for item in match.group(1).split("},{"):
        u, v = item.split(",")
        pairs.append((safe_index(u, k, m), safe_index(v, k, m)))
    expected = [
        (0, 5), (0, 9), (1, 2), (13, 14), (2, 3), (12, 13),
        (1, 3), (12, 14), (3, 4), (11, 12), (2, 4), (11, 13),
        (4, 5), (10, 11), (1, 4), (11, 14),
    ]
    if pairs != expected or len(pairs) != 16:
        raise AssertionError(f"engine event order differs from checked GAP-09 order: {pairs}")
    return pairs


def load_inputs(root: Path):
    relative = {
        "csv": Path("results/run_orders_v1_1/GAP_09_pairs_k16.csv"),
        "predeclaration": Path("results/run_orders_v1_1/GAP_09_PREDECLARATION.md"),
        "run_report": Path("results/run_orders_v1_1/GAP_09_PACKAGE_FOR_THE_LEAD.md"),
        "engine": Path("results/run_orders_v1_1/staged/gap_disk_audit.cpp"),
    }
    paths = {key: (root / rel).resolve() for key, rel in relative.items()}
    hashes = {}
    for key, path in paths.items():
        if not path.is_file():
            raise FileNotFoundError(path)
        hashes[key] = sha256(path)
        print(f"INPUT path={path} sha256={hashes[key]}", flush=True)

    with paths["csv"].open(newline="") as f:
        rows = list(csv.DictReader(f))
    matches = [r for r in rows if r["fiber"] == FIBER]
    if len(matches) != 1:
        raise ValueError(f"expected exactly one {FIBER} row, got {len(matches)}")
    row = matches[0]
    values = [int(row["candidates"]), int(row["window_only"])] + [
        int(row[f"after_{i}_pairs"]) for i in range(1, 15)
    ]
    if len(values) != 16 or any(type(v) is not int or v < 0 for v in values):
        raise AssertionError("state vector must contain 16 nonnegative integers")
    if any(b > a for a, b in zip(values, values[1:])):
        raise AssertionError("closure survivor vector is not monotone nonincreasing")
    first_zero = next((i for i, v in enumerate(values[2:], start=1) if v == 0), None)
    if first_zero != int(row["pairs_to_empty"]):
        raise AssertionError("CSV pairs_to_empty disagrees with first zero in its stage columns")
    if first_zero is None:
        raise ValueError("selected fiber does not close; refusing to animate it as closure")

    pre = paths["predeclaration"].read_text()
    report = paths["run_report"].read_text()
    engine_text = paths["engine"].read_text()
    km = re.search(r"Marks k=(\d+), test fibers at D=(\d+)", pre)
    seed_match = re.search(r"random\.Random\((\d+)\)", pre)
    if not km or not seed_match:
        raise ValueError("frozen k, D, or draw seed not found")
    k, D, seed = int(km.group(1)), int(km.group(2)), int(seed_match.group(1))
    if (k, D, seed) != (16, 176, 2026):
        raise AssertionError("metadata differs from the verified A2 design")
    if "exact global two-scan disk engine" not in pre:
        raise AssertionError("two-scan engine declaration is missing")
    reported_sha = re.search(r"gap_disk_audit\.cpp \(SHA ([0-9a-f]+)…", report)
    if not reported_sha or not hashes["engine"].startswith(reported_sha.group(1)):
        raise AssertionError("actual engine SHA does not match the run report")
    events = parse_events(engine_text, k)
    arcs = [[]] + [[events[0], events[1]]] + [[events[j + 1]] for j in range(1, 15)]

    deltas = [None] + [a - b for a, b in zip(values, values[1:])]
    # Fixed log ladder 0..9: value is log10(count)/9, with exact zero=black.
    peak_values = [(math.log10(v) / 9.0 if v > 0 else 0.0) for v in values]
    states = []
    for i, (value, delta, arcs_i) in enumerate(zip(values, deltas, arcs)):
        pair = 0 if i < 2 else i - 1
        if i == 0:
            event_label = "RAW CENSUS · 00 OF 14 PAIRS"
        elif i == 1:
            event_label = "WINDOW ONLY · 00 OF 14 PAIRS"
        else:
            event_label = f"PAIR {pair:02d} OF 14" + (" · EMPTY" if value == 0 else "")
        states.append({
            "index": i, "event": EVENT_NAMES[i], "pair": pair,
            "survivors": value, "unit": UNITS[i], "delta_removed": delta,
            "arcs": [list(a) for a in arcs_i], "peak_rgb_value": peak_values[i],
            "frame_start": i * FRAMES_PER_STATE,
            "frame_end_exclusive": (i + 1) * FRAMES_PER_STATE,
            "label": event_label,
        })
    print(f"DATA fiber={FIBER} candidates={values[0]} first_zero_pair={first_zero} states={values}", flush=True)
    return {
        "relative": {k: str(v) for k, v in relative.items()}, "paths": paths,
        "hashes": hashes, "row": row, "rows": rows, "states": states,
        "k": k, "D": D, "seed": seed, "events": events,
        "first_zero": first_zero, "engine_sha_prefix": reported_sha.group(1),
    }


# Main exact-state field geometry. Zero is deliberately on a separate shelf.
MAIN_X0, MAIN_DX = 95, 49
MAIN_Y9, MAIN_Y0, MAIN_YZERO = 355, 745, 787


def main_x(state_index: int) -> int:
    return MAIN_X0 + MAIN_DX * state_index


def main_y(count: int) -> int:
    if count == 0:
        return MAIN_YZERO
    return int(round(MAIN_Y0 - (MAIN_Y0 - MAIN_Y9) * math.log10(count) / 9.0))


def curve_xy(state_index: int, count: int) -> tuple[int, int]:
    x = 620 + state_index * 25
    if count == 0:
        y = 1107
    else:
        y = int(round(1100 - 91 * math.log10(count) / 9.0))
    return x, y


def arc_box(pair: tuple[int, int]) -> tuple[int, int, int, int, int]:
    u, v = sorted(pair)
    x0, x1 = 70 + 31 * u, 70 + 31 * v
    baseline = 1100
    height = 10 + 9 * (v - u)
    # Upper semicircle with both endpoints exactly on the mark-index baseline.
    return x0, baseline - height, x1, baseline + height, baseline


def glow_dot(base: Image.Image, xy, rgb, radius=5, value=1.0, orange=False):
    x, y = xy
    halo = Image.new("RGBA", base.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(halo)
    color = ORANGE if orange else scaled(rgb, value)
    d.ellipse((x - radius * 3, y - radius * 3, x + radius * 3, y + radius * 3),
              fill=tuple(color) + (150,))
    halo = halo.filter(ImageFilter.GaussianBlur(radius * 1.6))
    composite(base, halo)
    d = ImageDraw.Draw(base)
    d.ellipse((x - radius, y - radius, x + radius, y + radius), fill=tuple(color) + (255,))


def build_base(data) -> Image.Image:
    states = data["states"]
    base = Image.new("RGBA", (W, H), BLACK + (255,))
    draw = ImageDraw.Draw(base)

    text(draw, (62, 38), "SIDON RECIPROCAL ATLAS  /  GAP-09  /  EXACT CLOSURE", "overline", (169, 136, 206))
    text(draw, (60, 70), f"{data['first_zero']} pair-tests empty this {data['k']}-mark fiber.", "title", WHITE)
    fiber_tuple = "(" + ", ".join(data["row"]["fiber"].split("-")) + ")"
    text(draw, (62, 123), f"{states[0]['survivors']:,} candidates  →  {states[-1]['survivors']} survivors   ·   fiber {fiber_tuple}   ·   D = {data['D']}",
         "subtitle", (183, 181, 195))

    # Fixed parameter block. Nothing in this block is frame dependent.
    px, py = 704, 173
    text(draw, (px, py), "FIXED RUN / DECLARED FIBER", "param_bold", (169, 136, 206))
    params = [
        f"k              {data['k']}",
        f"D              {data['D']}",
        f"fiber          {fiber_tuple}",
        f"candidates     {data['states'][0]['survivors']:,}",
        "tests          14 gap pairs + 2 windows",
        "scans          2 global / event",
        f"engine SHA     {data['engine_sha_prefix']}",
        f"draw           Random({data['seed']})",
    ]
    for j, line in enumerate(params):
        text(draw, (px, py + 25 + 18 * j), line, "param", (150, 149, 165))

    # Main field label and quiet axes (no card, frame, or border).
    text(draw, (61, 320), "THE CLOSURE FIELD / AGGREGATE STATES ONLY", "section", (189, 181, 203))
    text(draw, (829, 320), "white ring = current exact state", "tiny", MUTED, anchor="rt")
    text(draw, (61, 338), "luminous ribbons terminate at the exact state; fixed display halos are not observations",
         "tiny", MUTED)
    # Main log grid and zero shelf.
    superscripts = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")
    for power in range(10):
        y = MAIN_Y0 - (MAIN_Y0 - MAIN_Y9) * power / 9
        y = int(round(y))
        draw.line((82, y, 829, y), fill=(20, 17, 28, 255), width=1)
        text(draw, (74, y), f"10{str(power).translate(superscripts)}",
             "tiny_mono", (99, 96, 113), anchor="rt")
        draw.line((81, y, 86, y), fill=(87, 79, 100, 255), width=1)
    draw.line((82, MAIN_YZERO, 829, MAIN_YZERO), fill=(48, 39, 55, 255), width=1)
    text(draw, (74, MAIN_YZERO), "0", "tiny_mono", (151, 132, 157), anchor="rt")
    for i, name in enumerate(EVENT_NAMES):
        x = main_x(i)
        draw.line((x, MAIN_Y9 - 6, x, MAIN_Y0 + 3), fill=(13, 12, 20, 255), width=1)
        text(draw, (x, 808), name, "tiny_mono", (105, 102, 120), anchor="mt")

    # Field: hue=event; peak value=log10(count)/9; zero=black.
    for state in states:
        i, count, value = state["index"], state["survivors"], state["peak_rgb_value"]
        x, y = main_x(i), main_y(count)
        rgb = scaled(HUES[i], value)
        if count > 0:
            halo = Image.new("RGBA", base.size, BLACK + (0,))
            hd = ImageDraw.Draw(halo)
            hd.line((x, y, x, MAIN_Y0), fill=rgb + (155,), width=34)
            hd.ellipse((x - 27, y - 27, x + 27, y + 27), fill=rgb + (195,))
            halo = halo.filter(ImageFilter.GaussianBlur(11))
            composite(base, halo)
            draw = ImageDraw.Draw(base)
            # Constant-value ribbon + narrow exact filament; both derive from the same count.
            draw.line((x, y, x, MAIN_Y0), fill=rgb + (62,), width=24)
            draw.line((x, y, x, MAIN_Y0), fill=rgb + (180,), width=2)
            draw.ellipse((x - 5, y - 5, x + 5, y + 5), fill=rgb + (255,))
        # At zero there is intentionally no data-coloured mark; the exact-law dot remains visible.

    # Labelled log brightness ladder, independent of the hue strip.
    cbx0, cbx1, cby0, cby1 = 900, 920, MAIN_Y9, MAIN_Y0
    grad = np.zeros((cby1 - cby0 + 1, cbx1 - cbx0 + 1, 3), dtype=np.uint8)
    for j in range(grad.shape[0]):
        val = int(round(255 * (1.0 - j / (grad.shape[0] - 1))))
        grad[j, :, :] = val
    cb = Image.fromarray(grad).convert("RGBA")
    base.alpha_composite(cb, (cbx0, cby0))
    draw = ImageDraw.Draw(base)
    for power in range(10):
        y = int(round(cby1 - (cby1 - cby0) * power / 9))
        draw.line((cbx1 + 4, y, cbx1 + 10, y), fill=(107, 101, 116, 255), width=1)
        text(draw, (cbx1 + 14, y), f"10{str(power).translate(superscripts)}", "tiny_mono", (124, 119, 135), anchor="lm")
    text(draw, (887, 337), "PEAK VALUE", "tiny_mono", (158, 148, 170), anchor="rt")
    text(draw, (887, 352), "log10 candidates", "tiny", MUTED, anchor="rt")
    text(draw, (887, 367), "unit: candidates", "tiny", MUTED, anchor="rt")
    text(draw, (cbx0, 758), "0 = black", "tiny_mono", (152, 132, 158))
    text(draw, (cbx0, 777), "zero shelf", "tiny", MUTED)

    # Discrete hue legend; full-strength swatches define hue only, not value.
    text(draw, (61, 838), "HUE = CLOSURE EVENT / KILL STAGE", "section", (169, 136, 206))
    text(draw, (829, 839), "C census · W windows · 1–14 applied pair-tests", "tiny", MUTED, anchor="rt")
    sx0, sx1 = 95, 830
    sw = (sx1 - sx0) / 16
    for i, rgb in enumerate(HUES):
        left = int(round(sx0 + i * sw))
        right = int(round(sx0 + (i + 1) * sw))
        draw.rectangle((left, 857, right - 1, 866), fill=rgb + (255,))
        text(draw, ((left + right) // 2, 875), EVENT_NAMES[i], "tiny_mono", rgb, anchor="mt")

    text(draw, (61, 899), "x = closure event · y = log10 candidates remaining (zero on separate shelf) · peak RGB value = log10(count) / 9",
         "small", (144, 139, 155))
    text(draw, (61, 919), "Counts are aggregate CSV states. No per-candidate coordinates were stored, inferred, or invented.",
         "small", (170, 151, 172))

    # Mark-index arcs: exact endpoints from the engine, equal spacing, not ruler geometry.
    text(draw, (61, 958), "MARK-INDEX TEST ORDER", "section", (189, 181, 203))
    text(draw, (61, 978), "arcs = applied pairs · equal index spacing · not ruler scale", "tiny", MUTED)
    all_arcs_glow = Image.new("RGBA", base.size, BLACK + (0,))
    ag = ImageDraw.Draw(all_arcs_glow)
    for i, state in enumerate(states):
        value = state["peak_rgb_value"]
        if state["survivors"] == 0:
            continue
        for pair in state["arcs"]:
            box = arc_box(pair)
            ag.arc(box[:4], 180, 360, fill=scaled(HUES[i], value) + (180,), width=10)
    all_arcs_glow = all_arcs_glow.filter(ImageFilter.GaussianBlur(5))
    composite(base, all_arcs_glow)
    draw = ImageDraw.Draw(base)
    for i, state in enumerate(states):
        if state["survivors"] == 0:
            continue
        for pair in state["arcs"]:
            draw.arc(arc_box(pair)[:4], 180, 360, fill=scaled(HUES[i], state["peak_rgb_value"]) + (220,), width=2)
    draw.line((64, 1100, 558, 1100), fill=(48, 43, 59, 255), width=1)
    for i in range(16):
        x = 70 + 31 * i
        draw.ellipse((x - 2, 1098, x + 2, 1102), fill=(111, 105, 124, 255))
        text(draw, (x, 1110), str(i), "tiny_mono", (110, 105, 125), anchor="mt")

    # Exact survivor law in orange. Step holds preserve discrete states exactly.
    text(draw, (601, 958), "EXACT STATE LAW", "section", ORANGE)
    text(draw, (601, 978), "orange = exact step law · dot = current state", "tiny", MUTED)
    # Curve guide ticks.
    for power, yy in [(8, int(round(1100 - 91 * 8 / 9))), (5, int(round(1100 - 91 * 5 / 9))),
                      (2, int(round(1100 - 91 * 2 / 9))), (0, 1107)]:
        draw.line((614, yy, 1000, yy), fill=(20, 16, 24, 255), width=1)
        text(draw, (607, yy), "0" if power == 0 and yy == 1107 else f"10{str(power).translate(superscripts)}", "tiny_mono", (95, 86, 103), anchor="rt")
    law_glow = Image.new("RGBA", base.size, BLACK + (0,))
    lg = ImageDraw.Draw(law_glow)
    # Horizontal exact holds and vertical event jumps, all connecting raw CSV vertices.
    points = [curve_xy(s["index"], s["survivors"]) for s in states]
    step_points = []
    for i, p in enumerate(points):
        if i == 0:
            step_points.append(p)
        else:
            step_points.append((p[0], points[i - 1][1]))
            step_points.append(p)
    lg.line(step_points, fill=ORANGE + (105,), width=7, joint="curve")
    for p in points:
        lg.ellipse((p[0] - 5, p[1] - 5, p[0] + 5, p[1] + 5), fill=ORANGE + (130,))
    law_glow = law_glow.filter(ImageFilter.GaussianBlur(5))
    composite(base, law_glow)
    draw = ImageDraw.Draw(base)
    draw.line(step_points, fill=ORANGE + (240,), width=2, joint="curve")
    for i, p in enumerate(points):
        draw.ellipse((p[0] - 2, p[1] - 2, p[0] + 2, p[1] + 2), fill=ORANGE + (255,))
        if i in [0, 1, 2, 4, 6, 8, 10, 12, 14, 15]:
            text(draw, (p[0], 1124), EVENT_NAMES[i], "tiny_mono", (106, 96, 108), anchor="mt")
    text(draw, (997, 1124), "closure event", "tiny", MUTED, anchor="rt")

    # Scope, grade, honesty, attribution, and provenance are part of the artwork.
    text(draw, (61, 1153), f"SCOPE  one declared k={data['k']}, D={data['D']} test fiber · GRADE  exact integer computation / search efficiency · no ruler bound claimed",
         "small", (161, 151, 166))
    text(draw, (61, 1180), f"HONESTY  exact global two-scan closure · first zero at pair {data['first_zero']} · pairs {data['first_zero'] + 1}–14 remain zero · no per-candidate geometry invented",
         "honesty", (194, 166, 190))
    text(draw, (61, 1204), "Arc endpoints are mark indices from the engine; equal arc spacing is schematic. The field plots counts, never candidate positions.",
         "small", MUTED)
    text(draw, (61, 1240), "Jeromie Beasley — gap-conditioned rows, moving cuts, Face Lab, One Tree, One Ball, Sidon Reciprocal Atlas",
         "credit", (200, 192, 207))
    text(draw, (61, 1274), f"DATA  results/run_orders_v1_1/GAP_09_pairs_k16.csv   SHA-256 {data['hashes']['csv'][:16]}…",
         "tiny_mono", (121, 114, 132))
    text(draw, (61, 1293), f"ENGINE  gap_disk_audit.cpp {data['hashes']['engine'][:16]}…   PREDECL {data['hashes']['predeclaration'][:16]}…   30 fps · 16 states × 30 exact-hold frames",
         "tiny_mono", (101, 96, 111))
    return base


def draw_current_arc(base: Image.Image, state) -> None:
    # White outline is explicitly a selection indicator; the data arc beneath it
    # retains hue=stage and peak value=log10(count), including zero=black.
    for pair in state["arcs"]:
        box = list(arc_box(pair)[:4])
        box[1] -= 5
        box[3] -= 5
        halo = Image.new("RGBA", base.size, BLACK + (0,))
        hd = ImageDraw.Draw(halo)
        hd.arc(tuple(box), 180, 360, fill=(225, 219, 235, 95), width=6)
        halo = halo.filter(ImageFilter.GaussianBlur(4))
        composite(base, halo)
        ImageDraw.Draw(base).arc(tuple(box), 180, 360, fill=(221, 211, 232, 220), width=1)


def render_frame(base: Image.Image, data, state_index: int) -> Image.Image:
    state = data["states"][state_index]
    frame = base.copy()
    draw = ImageDraw.Draw(frame)
    # Dynamic live readout; all integers are held for exactly 30 frames.
    value = state["survivors"]
    text(draw, (62, 169), f"{value:,}", "huge", WHITE)
    text(draw, (64, 238), state["unit"], "overline", (158, 148, 171))
    text(draw, (64, 261), state["label"], "state", HUES[state_index])
    delta = state["delta_removed"]
    delta_line = "baseline census / no prior event" if delta is None else f"{delta:,} candidates removed at this event"
    text(draw, (64, 289), delta_line, "delta", (134, 125, 145))

    # Current exact-state ring in the main panel and orange current dot on the law.
    x, y = main_x(state_index), main_y(value)
    halo = Image.new("RGBA", frame.size, BLACK + (0,))
    hd = ImageDraw.Draw(halo)
    hd.ellipse((x - 15, y - 15, x + 15, y + 15), outline=(228, 220, 239, 115), width=5)
    halo = halo.filter(ImageFilter.GaussianBlur(4))
    composite(frame, halo)
    draw = ImageDraw.Draw(frame)
    draw.ellipse((x - 10, y - 10, x + 10, y + 10), outline=(221, 211, 233, 220), width=1)
    draw_current_arc(frame, state)
    cx, cy = curve_xy(state_index, value)
    glow_dot(frame, (cx, cy), HUES[state_index], radius=4, orange=True)

    if state_index == 0:
        status = "CENSUS / no pair applied"
    elif state_index == 1:
        status = "WINDOW / (0,5) + (0,9)"
    else:
        pair = state["arcs"][0]
        status = f"PAIR {state['pair']:02d} / MARK INDICES ({pair[0]},{pair[1]})"
    text(ImageDraw.Draw(frame), (70, 1138), status + "  ·  white outline = current", "tiny_mono", (175, 151, 187))
    return frame.convert("RGB")


def write_ledger(path: Path, data) -> None:
    columns = ["state_index", "event", "applied_pair", "frame_start", "frame_end_exclusive",
               "survivors", "unit", "delta_removed", "arc_u", "arc_v", "hue_rgb", "peak_rgb_value"]
    with path.open("x", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=columns)
        writer.writeheader()
        for s in data["states"]:
            arcs = s["arcs"] or [("", "")]
            for arc in arcs:
                writer.writerow({
                    "state_index": s["index"], "event": s["event"], "applied_pair": s["pair"],
                    "frame_start": s["frame_start"], "frame_end_exclusive": s["frame_end_exclusive"],
                    "survivors": s["survivors"], "unit": s["unit"],
                    "delta_removed": "" if s["delta_removed"] is None else s["delta_removed"],
                    "arc_u": arc[0], "arc_v": arc[1],
                    "hue_rgb": "-".join(map(str, HUES[s["index"]])),
                    "peak_rgb_value": format(s["peak_rgb_value"], ".12f"),
                })


def ffmpeg_command(output: Path, frames_pattern: Path) -> list[str]:
    return [
        "ffmpeg", "-hide_banner", "-n", "-framerate", str(FPS),
        "-start_number", "0", "-i", str(frames_pattern), "-frames:v", str(NFRAMES),
        "-an", "-c:v", "libx264", "-preset", "slow", "-crf", "14",
        "-pix_fmt", "yuv420p", "-profile:v", "high", "-level:v", "4.1",
        "-g", "30", "-keyint_min", "30", "-sc_threshold", "0",
        "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
        "-movflags", "+faststart", "-metadata", f"title=Exact GAP-09 closure — fiber {FIBER}",
        "-metadata", "artist=Jeromie Beasley — Sidon Reciprocal Atlas",
        "-metadata", f"comment=Exact GAP-09 states; fiber {FIBER}; 30-frame discrete holds",
        str(output),
    ]


def raw_ffmpeg_command(output: Path) -> list[str]:
    return [
        "ffmpeg", "-hide_banner", "-loglevel", "warning", "-n",
        "-f", "rawvideo", "-pixel_format", "rgb24", "-video_size", f"{W}x{H}",
        "-framerate", str(FPS), "-i", "pipe:0", "-frames:v", str(NFRAMES),
        "-an", "-c:v", "libx264", "-preset", "slow", "-crf", "14",
        "-pix_fmt", "yuv420p", "-profile:v", "high", "-level:v", "4.1",
        "-g", "30", "-keyint_min", "30", "-sc_threshold", "0",
        "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
        "-movflags", "+faststart", "-metadata", f"title=Exact GAP-09 closure — fiber {FIBER}",
        "-metadata", "artist=Jeromie Beasley — Sidon Reciprocal Atlas",
        "-metadata", f"comment=Exact GAP-09 states; fiber {FIBER}; 30-frame discrete holds",
        str(output),
    ]


def probe(path: Path) -> dict:
    p = subprocess.run([
        "ffprobe", "-v", "error", "-select_streams", "v:0",
        "-show_entries", "stream=codec_name,profile,width,height,pix_fmt,r_frame_rate,avg_frame_rate,nb_frames,duration:format=duration,size",
        "-of", "json", str(path),
    ], check=True, capture_output=True, text=True)
    return json.loads(p.stdout)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=Path(__file__).resolve().parent)
    parser.add_argument("--poster-only", action="store_true", help="render only the pair-10 poster and ledgers")
    parser.add_argument("--frames-dir", type=Path, help="also write every lossless frame as NEW PNGs here")
    parser.add_argument("--no-encode", action="store_true", help="force PNG sequence fallback; requires --frames-dir")
    args = parser.parse_args()
    if args.no_encode and not args.frames_dir:
        parser.error("--no-encode requires --frames-dir")

    root = repo_root()
    data = load_inputs(root)
    out = args.output_dir.resolve()
    out.mkdir(parents=True, exist_ok=True)
    video = out / "A2_closure_animation.mp4"
    poster = out / "A2_closure_poster.png"
    ledger = out / "A2_closure_values.csv"
    manifest_path = out / "A2_closure_manifest.json"
    fallback_path = out / "encode_a2_closure.sh"
    targets = [poster, ledger, manifest_path, fallback_path] + ([] if args.poster_only else [video])
    for path in targets:
        if path.exists():
            raise FileExistsError(f"NEW-files-only rule; refusing to overwrite {path}")
    if args.frames_dir:
        args.frames_dir = args.frames_dir.resolve()
        args.frames_dir.mkdir(parents=True, exist_ok=True)
        if any(args.frames_dir.iterdir()):
            raise FileExistsError(f"frame sequence directory is not empty: {args.frames_dir}")

    print(f"ENGINE check ffmpeg={shutil.which('ffmpeg') or 'MISSING'}", flush=True)
    if shutil.which("ffmpeg"):
        version = subprocess.run(["ffmpeg", "-version"], check=True, capture_output=True, text=True).stdout.splitlines()[0]
        print(version, flush=True)
    else:
        version = None
    encoders = ""
    if shutil.which("ffmpeg") and not args.no_encode:
        encoders = subprocess.run(["ffmpeg", "-hide_banner", "-encoders"], check=True, capture_output=True, text=True).stdout
    direct_encode = not args.poster_only and not args.no_encode and "libx264" in encoders
    if not args.poster_only and not direct_encode and not args.frames_dir:
        args.frames_dir = out / "A2_frames"
        args.frames_dir.mkdir(exist_ok=False)
        print("CODEC FALLBACK: libx264 unavailable; writing PNG frames and exact ffmpeg fallback command", flush=True)

    base = build_base(data)
    process = None
    raw_command = None
    if direct_encode:
        raw_command = raw_ffmpeg_command(video)
        print("FFMPEG " + shlex.join(raw_command), flush=True)
        process = subprocess.Popen(raw_command, stdin=subprocess.PIPE)

    # Reuse each immutable frame for exactly 30 ticks; there is no numerical interpolation.
    for i in range(16):
        frame = render_frame(base, data, i)
        if i == POSTER_FRAME // FRAMES_PER_STATE:
            frame.save(poster, format="PNG", optimize=True)
        if args.frames_dir:
            sequence_frame = frame.copy()
        for j in range(FRAMES_PER_STATE):
            absolute_frame = i * FRAMES_PER_STATE + j
            if process is not None:
                process.stdin.write(frame.tobytes())
            if args.frames_dir:
                sequence_frame.save(args.frames_dir / f"frame_{absolute_frame:04d}.png", optimize=False)
        print(f"RENDER state={EVENT_NAMES[i]} frames={i * FRAMES_PER_STATE}-{(i + 1) * FRAMES_PER_STATE - 1} survivors={data['states'][i]['survivors']}", flush=True)
    if process is not None:
        process.stdin.close()
        rc = process.wait()
        if rc != 0:
            raise RuntimeError(f"ffmpeg failed with status {rc}")

    write_ledger(ledger, data)
    frames_pattern = args.frames_dir / "frame_%04d.png" if args.frames_dir else out / "A2_frames" / "frame_%04d.png"
    fallback_cmd = ffmpeg_command(out / "A2_closure_animation.mp4", frames_pattern)
    fallback_text = "#!/usr/bin/env bash\nset -euo pipefail\n# Exact fallback after: python3 render_a2_closure.py --no-encode --frames-dir A2_frames\n" + shlex.join(fallback_cmd) + "\n"
    with fallback_path.open("x") as f:
        f.write(fallback_text)
    fallback_path.chmod(0o755)

    probe_data = None
    if direct_encode:
        probe_data = probe(video)
        stream = probe_data["streams"][0]
        assert stream["codec_name"] == "h264"
        assert (stream["width"], stream["height"]) == (W, H)
        assert stream["r_frame_rate"] == "30/1"
        assert int(stream["nb_frames"]) == NFRAMES
        assert abs(float(probe_data["format"]["duration"]) - NFRAMES / FPS) < 0.001
        poster_check = Image.open(poster)
        assert poster_check.size == (W, H) and poster_check.mode == "RGB"
        expected_poster = render_frame(base, data, POSTER_FRAME // FRAMES_PER_STATE)
        assert np.array_equal(np.asarray(poster_check), np.asarray(expected_poster))
        print("VIDEO CHECK PASS " + json.dumps(probe_data), flush=True)
        print(f"OUTPUT path={video} sha256={sha256(video)}", flush=True)

    manifest = {
        "deliverable": "A2 — THE CLOSURE ANIMATION",
        "scope": "one declared k=16 D=176 fiber; exact integer computation; search-efficiency result; no ruler bound claimed",
        "fiber": FIBER,
        "inputs": {
            key: {"path": str(data["paths"][key]), "relative_path": data["relative"][key], "sha256": data["hashes"][key]}
            for key in data["paths"]
        },
        "k": data["k"], "D": data["D"], "draw_seed": data["seed"],
        "engine_sha_prefix_from_run_report": data["engine_sha_prefix"],
        "first_zero_pair": data["first_zero"],
        "state_definition": "0=candidates/raw census; 1=window_only survival; 2..15=after_1_pairs..after_14_pairs",
        "visual_encoding": {
            "x": "closure event C,W,1..14", "y": "log10 candidates remaining; exact zero on separate shelf",
            "hue": "closure event / kill stage as labelled in discrete strip",
            "brightness": "peak RGB value=log10(count)/9 on fixed 10^0..10^9 ladder; exact zero black",
            "orange": "exact discrete state law and current-state dot",
            "white_outline": "current event only; not a data channel",
            "arcs": "exact mark-index endpoints from engine; equal spacing, not ruler coordinates",
            "halo": "fixed display point-spread only; no per-candidate geometry or additional observations",
        },
        "fps": FPS, "frames_per_state": FRAMES_PER_STATE, "frame_count": NFRAMES,
        "duration_seconds": NFRAMES / FPS, "poster_frame": POSTER_FRAME,
        "poster_state": data["states"][POSTER_FRAME // FRAMES_PER_STATE],
        "states": data["states"],
        "ffmpeg_version": version,
        "ffmpeg_raw_command": raw_command,
        "ffmpeg_png_fallback_command": fallback_cmd,
        "codec_check": "libx264 available and used" if direct_encode else "PNG sequence; fallback command supplied",
        "ffprobe": probe_data,
        "outputs": {},
        "graphics_environment": {"python": sys.version.split()[0], "numpy": np.__version__, "Pillow": Image.__version__},
    }
    for path in [poster, ledger, fallback_path] + ([video] if direct_encode else []):
        manifest["outputs"][path.name] = {"path": str(path), "sha256": sha256(path)}
    script_path = Path(__file__).resolve()
    manifest["renderer"] = {"path": str(script_path), "sha256": sha256(script_path)}
    with manifest_path.open("x") as f:
        json.dump(manifest, f, indent=2)
        f.write("\n")
    print(f"OUTPUT path={poster} sha256={sha256(poster)}", flush=True)
    print(f"OUTPUT path={ledger} sha256={sha256(ledger)}", flush=True)
    print(f"OUTPUT path={manifest_path} sha256={sha256(manifest_path)}", flush=True)
    print("A2 COMPLETE — exact counts, exact arc endpoints, no interpolated scientific values", flush=True)


if __name__ == "__main__":
    main()
