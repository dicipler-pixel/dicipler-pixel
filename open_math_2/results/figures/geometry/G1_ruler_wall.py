#!/usr/bin/env python3
"""G1 — THE RULER WALL: exact finite Golomb geometry, without chart furniture.

All plotted marks and arc endpoints are computed from three named source files.
The default output is results/figures/geometry/. Existing files are never
overwritten; use --output-dir with a fresh directory for a byte-comparison run.
"""
from __future__ import annotations

import argparse
import collections
import hashlib
import io
import itertools
import json
import re
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Arc, Circle
import matplotlib.patheffects as path_effects

HOLDOUT_REL = Path("results/run_orders_v1_1/SINGER_BOSE_HOLDOUT/holdout_rulers.json")
TEAM_REL = Path("results/run_orders_v1_1/S8/S8_inputs.json")
CLAIM_REL = Path("results/run_orders_v1_1/staged/Face_Lab_Ordered_Light_v1_1.html")
INPUT_RELS = (HOLDOUT_REL, TEAM_REL, CLAIM_REL)

BASENAME = "G1_ruler_wall"
PNG_NAME = f"{BASENAME}.png"
SCRIPT_NAME = f"{BASENAME}.py"
AUDIT_NAME = f"{BASENAME}_audit.json"
CAPTION_NAME = f"{BASENAME}.md"
MANIFEST_NAME = f"{BASENAME}_SHA256SUMS.txt"
OUTPUT_NAMES = (PNG_NAME, SCRIPT_NAME, AUDIT_NAME, CAPTION_NAME, MANIFEST_NAME)

DPI = 200
FIGSIZE = (32.0, 34.0)  # 6400 x 6800 px: the smallest rulers remain inspectable.
BG = "#03060B"
INK = "#EAFBFF"
MUTED = "#91A8B4"
TEAM = "#FFD166"
SINGER = "#45E6FF"
BOSE = "#FF6B9D"
WHITE = "#FFFFFF"

# Presentation constants only. Source values are never listed in this script.
RC = {
    "font.family": "DejaVu Sans", "font.size": 9, "text.color": INK,
    "axes.facecolor": BG, "figure.facecolor": BG, "savefig.facecolor": BG,
    "axes.grid": False, "xtick.bottom": False, "xtick.top": False,
    "ytick.left": False, "ytick.right": False, "path.simplify": False,
}


def sha256_bytes(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def find_root(explicit: str | None) -> Path:
    if explicit:
        root = Path(explicit).expanduser().resolve()
        if all((root / rel).is_file() for rel in INPUT_RELS):
            return root
        raise FileNotFoundError(f"Not all three G1 inputs are under {root}")
    candidates = [Path.cwd().resolve(), *Path(__file__).resolve().parents]
    for root in candidates:
        if all((root / rel).is_file() for rel in INPUT_RELS):
            return root
    raise FileNotFoundError("Could not locate the project root containing the G1 inputs")


def project_path(path: Path, root: Path) -> str:
    try:
        return path.resolve().relative_to(root).as_posix()
    except ValueError:
        return path.resolve().as_posix()


def read_inputs(root: Path) -> tuple[dict[str, bytes], dict[str, str]]:
    raw, hashes = {}, {}
    print("INPUT PATHS AND SHA-256 (all plotted values derive from these bytes):")
    for rel in INPUT_RELS:
        raw[rel.as_posix()] = (root / rel).read_bytes()
        hashes[rel.as_posix()] = sha256_bytes(raw[rel.as_posix()])
        print(f"  {rel.as_posix()}\n    {hashes[rel.as_posix()]}")
    return raw, hashes


def spans_by_distance(marks: list[int]) -> dict[int, list[tuple[int, int]]]:
    result: dict[int, list[tuple[int, int]]] = collections.defaultdict(list)
    for i, j in itertools.combinations(range(len(marks)), 2):
        result[marks[j] - marks[i]].append((marks[i], marks[j]))
    for spans in result.values():
        spans.sort(key=lambda lr: (lr[1], lr[0]))
    return dict(sorted(result.items()))


def tag_counter(marks: list[int]) -> collections.Counter[tuple[int, int]]:
    return collections.Counter(
        (j - i, marks[j] - marks[i])
        for i, j in itertools.combinations(range(len(marks)), 2)
    )


def verify_ruler(record: dict, require_golomb: bool = True) -> None:
    marks = record["marks"]
    assert len(marks) == record["k"], record["family"]
    assert marks[0] == 0 and marks[-1] == record["D"], record["family"]
    assert all(a < b for a, b in zip(marks, marks[1:])), record["family"]
    if require_golomb:
        expected = record["k"] * (record["k"] - 1) // 2
        assert len(spans_by_distance(marks)) == expected, record["family"]
        assert not collision_arcs(marks), record["family"]


def collision_arcs(marks: list[int]) -> list[dict]:
    """One true semicircle for every unordered pair of distinct equal spans.

    Arc endpoints are the two span midpoints. Equal, distinct spans cannot share
    a midpoint, so every radius is positive. One extra unit of midpoint separation
    adds exactly one half unit of radius.
    """
    arcs: list[dict] = []
    for distance, spans in spans_by_distance(marks).items():
        for pair_index, (span_u, span_v) in enumerate(itertools.combinations(spans, 2)):
            assert span_u != span_v
            assert span_u[1] - span_u[0] == span_v[1] - span_v[0] == distance
            mid_u = (span_u[0] + span_u[1]) / 2
            mid_v = (span_v[0] + span_v[1]) / 2
            assert mid_u < mid_v
            arcs.append({
                "distance": distance, "pair_index_within_distance": pair_index,
                "span_u": list(span_u), "span_v": list(span_v),
                "midpoint_u": mid_u, "midpoint_v": mid_v,
                "center": (mid_u + mid_v) / 2, "radius": (mid_v - mid_u) / 2,
            })
    expected = sum(len(spans) * (len(spans) - 1) // 2
                   for spans in spans_by_distance(marks).values())
    assert len(arcs) == expected
    return arcs


def ordered_read(marks: list[int]) -> list[dict]:
    """Replay new marks from left to right, retaining exact collision events."""
    ledger: dict[int, list[tuple[int, int, int, int]]] = collections.defaultdict(list)
    steps: list[dict] = []
    for j, coordinate in enumerate(marks):
        collisions, arrivals = [], []
        for i in range(j):
            item = (i, j, coordinate - marks[i], j - i)
            for previous in ledger[item[2]]:
                collisions.append((previous, item))
            arrivals.append(item)
            ledger[item[2]].append(item)
        steps.append({"j": j, "coordinate": coordinate,
                      "arrivals": arrivals, "collisions": collisions})
    return steps


def load_data(raw: dict[str, bytes]) -> dict:
    holdout_json = json.loads(raw[HOLDOUT_REL.as_posix()])
    assert set(holdout_json) == {"singer", "bose"}
    wall: list[dict] = []
    all_team = json.loads(raw[TEAM_REL.as_posix()])["inputs"]
    team = [dict(r, series="team") for r in all_team
            if r["family"].startswith("team-opt-k")]
    team.sort(key=lambda r: r["k"])
    assert len(team) == 9 and len({r["k"] for r in team}) == 9
    for record in team:
        verify_ruler(record)
        assert record["check"] == "exact-golomb-ok"
        wall.append(record)

    holdout: list[dict] = []
    for series in ("singer", "bose"):
        for original in holdout_json[series]:
            record = dict(original, series=series)
            verify_ruler(record)
            assert record["q"] == int(original["family"].rsplit("q", 1)[1])
            holdout.append(record)
    assert len(holdout) == 20
    wall.extend(sorted(holdout, key=lambda r: (r["series"], r["q"])))
    assert len(wall) == 29

    match = re.search(rb"const memoryA=\[([0-9,]+)\],memoryB=\[([0-9,]+)\]",
                      raw[CLAIM_REL.as_posix()])
    if match is None:
        raise ValueError("Face Lab memoryA/memoryB declaration not found")
    claim_marks = {name: [int(value) for value in match.group(index).split(b",")]
                   for name, index in (("A", 1), ("B", 2))}
    assert len(claim_marks["A"]) == len(claim_marks["B"])
    assert tag_counter(claim_marks["A"]) == tag_counter(claim_marks["B"])
    reflected_a = [claim_marks["A"][-1] - x for x in reversed(claim_marks["A"])]
    assert claim_marks["B"] != claim_marks["A"] and claim_marks["B"] != reflected_a

    claim: dict[str, dict] = {}
    for name, marks in claim_marks.items():
        steps = ordered_read(marks)
        first_step = next(step for step in steps if step["collisions"])
        first_events = []
        for previous, new in first_step["collisions"]:
            previous_pair = [marks[previous[0]], marks[previous[1]]]
            new_pair = [marks[new[0]], marks[new[1]]]
            assert previous[2] == new[2] == previous_pair[1] - previous_pair[0] == new_pair[1] - new_pair[0]
            first_events.append({"distance": new[2], "previous_pair": previous_pair,
                                 "new_pair": new_pair})
        arcs = collision_arcs(marks)
        for arc in arcs:
            arc["is_first_landing"] = any(
                arc["distance"] == event["distance"]
                and {tuple(arc["span_u"]), tuple(arc["span_v"])}
                == {tuple(event["previous_pair"]), tuple(event["new_pair"])}
                for event in first_events)
        assert sum(arc["is_first_landing"] for arc in arcs) == len(first_events)
        claim[name] = {
            "marks": marks, "k": len(marks), "D": marks[-1],
            "tag_count": sum(tag_counter(marks).values()), "arcs": arcs,
            "first_landing": first_step["coordinate"], "first_mark_index": first_step["j"],
            "first_events": first_events,
        }
    # Requested checks, not hand-entered drawing data.
    assert claim["A"]["first_landing"] == 8 and claim["B"]["first_landing"] == 9
    assert len(claim["A"]["arcs"]) == len(claim["B"]["arcs"])
    return {"wall": wall, "claim": claim}


def add_line(ax, xs, ys, color, lw, alpha=1.0, zorder=2):
    line = Line2D(xs, ys, color=color, linewidth=lw, alpha=alpha,
                  solid_capstyle="round", zorder=zorder)
    ax.add_line(line)
    return line


def draw_wall_ruler(ax, record: dict, y: float) -> None:
    colour = {"team": TEAM, "singer": SINGER, "bose": BOSE}[record["series"]]
    marks, diameter = record["marks"], record["D"]
    add_line(ax, [0, diameter], [y, y], colour, 7.0, 0.055, 1)
    add_line(ax, [0, diameter], [y, y], colour, 2.0, 0.32, 2)
    add_line(ax, [0, diameter], [y, y], colour, 0.72, 0.98, 3)
    for index, mark in enumerate(marks):
        endpoint = index in (0, len(marks) - 1)
        half_height = 0.31 if endpoint else 0.20
        add_line(ax, [mark, mark], [y - half_height, y + half_height], colour,
                 1.12 if endpoint else 0.66, 1.0, 4)
    label_x, horizontal = diameter + 38, "left"
    if diameter > 3300:
        label_x, horizontal = diameter - 24, "right"
    ax.text(label_x, y + 0.29, f"D = {diameter} units", color=colour,
            fontsize=8.0, fontfamily="DejaVu Sans Mono", ha=horizontal, va="bottom")


def draw_wall(ax, wall: list[dict]) -> dict:
    ax.set_axis_off()
    ax.set_xlim(-660, 3780)
    ax.set_ylim(-4.7, 30.5)
    positions: dict[str, float] = {}
    groups = [("team", 28.4, "NINE ARCHIVED TEAM ‘OPT’ RULERS"),
              ("singer", 17.3, "TEN SINGER HOLDOUT RULERS"),
              ("bose", 5.3, "TEN BOSE HOLDOUT RULERS")]
    for series, start_y, heading in groups:
        records = [r for r in wall if r["series"] == series]
        colour = {"team": TEAM, "singer": SINGER, "bose": BOSE}[series]
        pair_count = sum(r["k"] * (r["k"] - 1) // 2 for r in records)
        ax.text(-620, start_y + 1.25, heading, color=colour, fontsize=10.2,
                fontweight="bold", ha="left", va="center")
        ax.text(3650, start_y + 1.25,
                f"{pair_count:,} pairs / {pair_count:,} distinct separations / 0 collision arcs",
                color=MUTED, fontsize=8.2, fontfamily="DejaVu Sans Mono",
                ha="right", va="center")
        for row, record in enumerate(records):
            y = start_y - row
            positions[record["family"]] = y
            label = (f"T  k={record['k']:02d}" if series == "team"
                     else f"{series[0].upper()}  q={record['q']:02d} / k={record['k']:02d}")
            ax.text(-620, y, label, color=INK, fontsize=8.4,
                    fontfamily="DejaVu Sans Mono", ha="left", va="center")
            draw_wall_ruler(ax, record, y)
    assert len(positions) == len(wall)
    return positions


def draw_claim(ax, claim: dict[str, dict]) -> dict[str, float]:
    ax.set_axis_off()
    ax.set_aspect("equal", adjustable="box")
    ax.set_xlim(-4.5, 64.0)
    ax.set_ylim(-3.5, 11.4)
    offsets = {"A": 0.0, "B": 37.0}
    colours = {"A": SINGER, "B": BOSE}
    for name in ("A", "B"):
        item, offset, colour = claim[name], offsets[name], colours[name]
        marks = item["marks"]
        add_line(ax, [offset, offset + item["D"]], [0, 0], colour, 9, 0.07, 1)
        add_line(ax, [offset, offset + item["D"]], [0, 0], colour, 1.1, 0.95, 8)
        for index, mark in enumerate(marks):
            h = 0.43 if index in (0, len(marks) - 1) else 0.28
            add_line(ax, [offset + mark, offset + mark], [-h, h], INK,
                     1.15 if index in (0, len(marks) - 1) else 0.75, 1, 10)
        for arc in sorted(item["arcs"], key=lambda a: a["radius"], reverse=True):
            linewidth = 2.05 if arc["is_first_landing"] else 0.82
            alpha = 1.0 if arc["is_first_landing"] else 0.64
            arc_colour = WHITE if arc["is_first_landing"] else colour
            ax.add_patch(Arc((offset + arc["center"], 0), 2 * arc["radius"], 2 * arc["radius"],
                             theta1=0, theta2=180, fill=False, edgecolor=arc_colour,
                             linewidth=linewidth + (4.0 if arc["is_first_landing"] else 1.8),
                             alpha=0.10 if arc["is_first_landing"] else 0.055,
                             capstyle="round", zorder=3))
            ax.add_patch(Arc((offset + arc["center"], 0), 2 * arc["radius"], 2 * arc["radius"],
                             theta1=0, theta2=180, fill=False, edgecolor=arc_colour,
                             linewidth=linewidth, alpha=alpha, capstyle="round", zorder=5))
        first_x = offset + item["first_landing"]
        ax.add_patch(Circle((first_x, 0), 0.58, facecolor=BG, edgecolor=WHITE,
                            linewidth=1.0, alpha=0.95, zorder=12))
        ax.add_patch(Circle((first_x, 0), 0.20, facecolor=WHITE, edgecolor=WHITE,
                            linewidth=0.8, zorder=13))
        first_distances = sorted({event["distance"] for event in item["first_events"]})
        distance_text = " + ".join(f"d={d}" for d in first_distances)
        ax.text(offset + item["D"] / 2, -2.35,
                f"FIRST REPEAT  x={item['first_landing']}  ·  {distance_text}",
                color=WHITE, fontsize=9.4, fontweight="bold", ha="center", va="center")
        ax.text(offset + item["D"], -0.95, f"D={item['D']}", color=colour,
                fontsize=8.0, fontfamily="DejaVu Sans Mono", ha="right", va="top")
        ax.text(offset, 10.25, f"{name}  ·  {item['k']} marks  ·  {len(item['arcs'])} collision arcs",
                color=colour, fontsize=10.5, fontweight="bold", ha="left", va="center")
        for arc in item["arcs"]:
            if arc["is_first_landing"]:
                ax.text(offset + arc["center"], arc["radius"] + 0.24, f"d={arc['distance']}",
                        color=WHITE, fontsize=7.6, fontfamily="DejaVu Sans Mono",
                        ha="center", va="bottom", zorder=15,
                        path_effects=[path_effects.withStroke(linewidth=2.2, foreground=BG)])
    return offsets


def render(data: dict, hashes: dict[str, str]):
    plt.rcParams.update(RC)
    fig = plt.figure(figsize=FIGSIZE, dpi=DPI, facecolor=BG)
    total_pairs = sum(r["k"] * (r["k"] - 1) // 2 for r in data["wall"])
    fig.text(0.035, 0.970, "THE RULER WALL", color=INK, fontsize=31,
             fontweight="bold", ha="left", va="center")
    fig.text(0.035, 0.943,
             f"{len(data['wall'])} GOLOMB RULERS  /  {total_pairs:,} MARK PAIRS  /  NO REPEATED SEPARATION  /  THE ARC FIELDS ARE EMPTY",
             color=INK, fontsize=13.3, fontfamily="DejaVu Sans Mono", ha="left", va="center")
    encoding = ("ENCODING — ruler length = D in one shared integer-mark scale; tick = mark; "
                "collision-arc radius = ½ midpoint separation (a 1-mark increase adds ½ unit); no repeated distance ⇒ no arc.")
    fig.text(0.035, 0.919, encoding, color=MUTED, fontsize=9.7,
             fontfamily="DejaVu Sans Mono", ha="left", va="center")
    wall_ax = fig.add_axes([0.035, 0.345, 0.93, 0.558])
    positions = draw_wall(wall_ax, data["wall"])

    fig.text(0.035, 0.315, "MAGNIFIED CLAIM B INSET  /  WHERE ARCS DO APPEAR",
             color=INK, fontsize=13.2, fontweight="bold", ha="left", va="center")
    fig.text(0.035, 0.291,
             f"Same {data['claim']['A']['tag_count']} (rank-gap, distance) tags; different placement. One semicircle joins the midpoints of each equal-length span pair; white arcs land at the first repeat.",
             color=MUTED, fontsize=9.2, fontfamily="DejaVu Sans Mono", ha="left", va="center")
    claim_ax = fig.add_axes([0.04, 0.133, 0.92, 0.143])
    offsets = draw_claim(claim_ax, data["claim"])

    fig.text(0.035, 0.108,
             "SCOPE + GRADE: COMPUTATION — exact finite enumeration for these 29 rulers and Claim B only; archived optimality is a source label, not re-proved; no h(N), asymptotic, or global optimality claim.",
             color=INK, fontsize=8.6, fontfamily="DejaVu Sans Mono", ha="left", va="center")
    fig.text(0.035, 0.087,
             "OWNER / GEOMETRY: JEROMIE BEASLEY — gap-conditioned rows · moving cut · Face Lab · One Tree · One Ball · Sidon Reciprocal Atlas.",
             color=TEAM, fontsize=8.4, fontfamily="DejaVu Sans Mono", ha="left", va="center")
    for index, rel in enumerate(INPUT_RELS):
        fig.text(0.035, 0.063 - 0.022 * index,
                 f"SOURCE {rel.as_posix()}  ·  SHA-256 {hashes[rel.as_posix()]}",
                 color=MUTED, fontsize=6.7, fontfamily="DejaVu Sans Mono", ha="left", va="center")
    return fig, positions, offsets


def build() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project-root", default=None,
                        help="Project root; otherwise autodetected from cwd/script parents")
    parser.add_argument("--output-dir", type=Path, default=None,
                        help="Fresh output directory (default: PROJECT/results/figures/geometry)")
    args = parser.parse_args()
    root = find_root(args.project_root)
    output_dir = (args.output_dir.expanduser().resolve() if args.output_dir
                  else root / "results/figures/geometry")
    output_dir.mkdir(parents=True, exist_ok=True)
    existing = [name for name in OUTPUT_NAMES if (output_dir / name).exists()]
    if existing:
        raise FileExistsError(f"NEW files only; refusing to overwrite: {existing}")

    raw, hashes = read_inputs(root)
    data = load_data(raw)
    fig, positions, offsets = render(data, hashes)
    fig.canvas.draw()
    frame = fig.bbox
    outside = []
    texts = list(fig.texts) + [text for ax in fig.axes for text in ax.texts]
    for text in texts:
        box = text.get_window_extent(fig.canvas.get_renderer())
        if box.x0 < frame.x0 - 1 or box.x1 > frame.x1 + 1 or box.y0 < frame.y0 - 1 or box.y1 > frame.y1 + 1:
            outside.append(text.get_text())
    assert not outside, f"Figure text outside canvas: {outside}"

    buffer = io.BytesIO()
    fig.savefig(buffer, format="png", dpi=DPI, facecolor=BG, edgecolor="none",
                metadata={"Software": "G1_ruler_wall.py — exact finite geometry"})
    plt.close(fig)
    png_bytes = buffer.getvalue()
    png_sha = sha256_bytes(png_bytes)
    generator_bytes = Path(__file__).read_bytes()
    generator_sha = sha256_bytes(generator_bytes)

    wall_audit = []
    for record in data["wall"]:
        arcs = collision_arcs(record["marks"])
        pair_count = record["k"] * (record["k"] - 1) // 2
        wall_audit.append({**record, "plotted_y": positions[record["family"]],
                           "mark_pair_count": pair_count,
                           "unique_positive_distance_count": len(spans_by_distance(record["marks"])),
                           "collision_arc_count": len(arcs), "collision_arcs": arcs})
    audit = {
        "plate": "G1 — THE RULER WALL", "grade": "COMPUTATION",
        "scope": ("Exact integer rendering and exhaustive finite difference enumeration for the 29 displayed "
                  "wall rulers and the two Claim B rulers. Archived team optimality is not independently proved; "
                  "no h(N), asymptotic, or global optimality claim."),
        "encoding": {
            "wall": "One shared horizontal integer-mark scale; no per-row normalization. Ticks are source marks; D=max(marks).",
            "collision_arcs": ("One upper true semicircle per unordered pair of distinct equal-length spans. "
                               "Its endpoints are the span midpoints and radius=midpoint_separation/2. "
                               "Equal aspect in the inset; white identifies arcs attaining the first ordered landing."),
            "empty_arc_field": "collision_arc_count=0, equivalently all positive pairwise distances are unique",
        },
        "inputs": [{"path": rel.as_posix(), "sha256": hashes[rel.as_posix()]} for rel in INPUT_RELS],
        "generator": {"path": f"results/figures/geometry/{SCRIPT_NAME}", "sha256": generator_sha},
        "figure": {"pixels": [round(FIGSIZE[0] * DPI), round(FIGSIZE[1] * DPI)],
                   "dpi": DPI, "background": BG, "axes_off": True, "claimed_png_sha256": png_sha},
        "totals": {"wall_rulers": len(wall_audit), "wall_marks": sum(r["k"] for r in wall_audit),
                   "wall_mark_pairs": sum(r["mark_pair_count"] for r in wall_audit),
                   "wall_collision_arcs": sum(r["collision_arc_count"] for r in wall_audit)},
        "wall": wall_audit,
        "claim_b": {"same_rank_gap_distance_multiset": True,
                    "noncongruent_by_translation_or_reflection": True,
                    "shared_horizontal_and_vertical_unit_scale": True,
                    "offsets": offsets, "rulers": data["claim"]},
        "sources_printed_on_face": True, "attribution_on_face": "Jeromie Beasley",
    }
    assert audit["totals"] == {"wall_rulers": 29, "wall_marks": 882,
                               "wall_mark_pairs": 16714, "wall_collision_arcs": 0}
    audit_bytes = (json.dumps(audit, indent=2, sort_keys=True, ensure_ascii=False) + "\n").encode("utf-8")
    source_md = "\n".join(f"- `{rel.as_posix()}` — SHA-256 `{hashes[rel.as_posix()]}`"
                          for rel in INPUT_RELS)
    caption = f"""# G1 — THE RULER WALL

![The ruler wall]({PNG_NAME})

**Drawing:** {len(data['wall'])} physical rulers on one shared integer-mark scale: nine archived team `opt` rulers, ten Singer holdout rulers, and ten Bose holdout rulers. Exact enumeration covers **16,714 unordered mark pairs** and finds **16,714 distinct positive separations**. Consequently there are **zero collision arcs** on the wall. The Claim B inset has {len(data['claim']['A']['arcs'])} arcs on each ruler; the first left-to-right repeat lands at **x={data['claim']['A']['first_landing']}** for A and **x={data['claim']['B']['first_landing']}** for B.

**Encoding:** ruler length is the source `D` in true integer units, with no per-row normalization; a tick is a source mark. For every unordered pair of distinct spans with exactly equal length, the inset draws one upper semicircle joining their midpoints. Its radius is exactly half the midpoint separation, with equal horizontal and vertical display scales, so a one-mark increase in midpoint separation adds exactly half a unit of radius. White arcs are the collisions attained at the first ordered landing. No arc is drawn merely for a near-equality.

**Scope and grade: COMPUTATION.** The generator re-parses every mark and exhaustively enumerates all finite differences and collision pairs. It also checks the Claim B equality of `(rank gap, distance)` multisets, non-congruence by translation/reflection, and ordered first landings. The archived team lengths' optimality is a source label and is **not independently re-proved**. No h(N), asymptotic, or global optimality claim is made.

**Data audit:** [{AUDIT_NAME}]({AUDIT_NAME}) records every source mark, wall-row coordinate, unique-distance count, collision span pair, midpoint, centre, radius, and first-landing flag. [{MANIFEST_NAME}]({MANIFEST_NAME}) covers the four principal outputs. The PNG is 6400×6800 px; full input paths and full SHA-256 values are printed both by the script and on the face of the artwork.

**Sources consumed:**

{source_md}

**PNG SHA-256:** `{png_sha}`

**Deterministic reproduction (fresh output directory):**

```sh
python3 results/figures/geometry/{SCRIPT_NAME} --output-dir .scratch/G1-rerun
sha256sum results/figures/geometry/{PNG_NAME} .scratch/G1-rerun/{PNG_NAME}
cmp results/figures/geometry/{PNG_NAME} .scratch/G1-rerun/{PNG_NAME}
```

The script writes new files only and refuses to overwrite an existing plate. Matplotlib uses Agg, fixed fonts, fixed figure geometry, fixed metadata, and no timestamps.

NEEDS: independent source/hash verification and visual inspection at full resolution; archive the wall as exact finite geometry, not as an optimality certificate.

FOR THE OWNER: the empty arc fields are the statement; the only arcs are the exhaustive Claim B collisions, and the 8-versus-9 landing is geometry rather than a plotted series.
"""
    payloads = {PNG_NAME: png_bytes, SCRIPT_NAME: generator_bytes,
                AUDIT_NAME: audit_bytes, CAPTION_NAME: caption.encode("utf-8")}
    manifest = "".join(f"{sha256_bytes(payloads[name])}  {name}\n" for name in sorted(payloads))
    payloads[MANIFEST_NAME] = manifest.encode("ascii")
    for name in OUTPUT_NAMES:
        with (output_dir / name).open("xb") as handle:
            handle.write(payloads[name])
    print("OUTPUT PATHS AND SHA-256:")
    for name in OUTPUT_NAMES:
        print(f"  {project_path(output_dir / name, root)}\n    {sha256_bytes(payloads[name])}")
    print("G1 VERIFIED: 29 wall rulers; 882 marks; 16,714 pairs; 16,714 distinct separations; 0 wall arcs.")
    print(f"CLAIM B VERIFIED: A first={data['claim']['A']['first_landing']}, "
          f"B first={data['claim']['B']['first_landing']}; arcs/ruler={len(data['claim']['A']['arcs'])}; "
          f"tags/ruler={data['claim']['A']['tag_count']}.")


if __name__ == "__main__":
    build()
