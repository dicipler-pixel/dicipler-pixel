#!/usr/bin/env python3
"""P1: true-scale rulers and exhaustive equal-distance collision arcs.

Reads only named project files, verifies the displayed integer geometry, prints
input paths and SHA-256 digests, and writes a PNG, caption, and audit JSON.
Existing output files are never overwritten; use a fresh --output-dir to rerun.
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
from matplotlib.patches import PathPatch
from matplotlib.path import Path as MplPath

TEAM_REL = Path("results/run_orders_v1_1/S8/S8_inputs.json")
HOLDOUT_REL = Path("results/run_orders_v1_1/SINGER_BOSE_HOLDOUT/holdout_rulers.json")
CLAIM_REL = Path("results/run_orders_v1_1/staged/Face_Lab_Ordered_Light_v1_1.html")
DPI = 200
FIGSIZE = (8, 5)  # 1600 x 1000 pixels at DPI
SINGER_COLOUR = "#1764ab"
BOSE_COLOUR = "#b43a32"
FIRST_COLOUR = "#111111"
ARC_COLOURS = (
    "#2166ac", "#b2182b", "#1b7837", "#7570b3", "#e66101",
    "#02818a", "#8c510a", "#ce1256", "#4d4d4d", "#8073ac",
)


def find_project_root() -> Path:
    for parent in Path(__file__).resolve().parents:
        if all((parent / rel).is_file() for rel in (TEAM_REL, HOLDOUT_REL, CLAIM_REL)):
            return parent
    raise FileNotFoundError("Could not locate the project root containing the three P1 inputs")


def read_input(root: Path, rel: Path) -> tuple[bytes, str]:
    raw = (root / rel).read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    print(f"INPUT {rel.as_posix()}  SHA256 {digest}")
    return raw, digest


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


def verify_normalised_ruler(record: dict) -> None:
    marks = record["marks"]
    assert len(marks) == record["k"], record["family"]
    assert marks[0] == 0 and marks[-1] == record["D"], record["family"]
    assert all(a < b for a, b in zip(marks, marks[1:])), record["family"]


def first_clocks(marks: list[int]) -> tuple[int, int]:
    """Minimum second-arrival landing coordinate from left and reflected right."""
    diameter = marks[-1]
    left_candidates: list[int] = []
    right_candidates: list[int] = []
    for distance, spans in spans_by_distance(marks).items():
        landings = sorted(right for _, right in spans)
        if len(landings) >= 2:
            left_candidates.append(landings[1])
            right_candidates.append(diameter + distance - landings[-2])
    return min(left_candidates), min(right_candidates)


def collision_arcs(marks: list[int]) -> list[dict]:
    """Every unordered pair of distinct spans having exactly equal length."""
    arcs: list[dict] = []
    for distance, spans in spans_by_distance(marks).items():
        for pair_index, (span_u, span_v) in enumerate(itertools.combinations(spans, 2)):
            assert span_u != span_v
            assert span_u[1] - span_u[0] == span_v[1] - span_v[0] == distance
            mid_u = (span_u[0] + span_u[1]) / 2
            mid_v = (span_v[0] + span_v[1]) / 2
            arcs.append({
                "distance": distance,
                "span_u": list(span_u), "span_v": list(span_v),
                "midpoint_u": mid_u, "midpoint_v": mid_v,
                "pair_index_within_distance": pair_index,
            })
    assert len(arcs) == sum(
        len(spans) * (len(spans) - 1) // 2
        for spans in spans_by_distance(marks).values()
    )
    return arcs


def repeated_distances(marks: list[int]) -> list[int]:
    return [d for d, spans in spans_by_distance(marks).items() if len(spans) > 1]


def draw_ruler_axis(ax, records: list[dict], family: str) -> None:
    ys = list(range(len(records) - 1, -1, -1))
    for y, record in zip(ys, records):
        marks = record["marks"]
        colour = SINGER_COLOUR if family == "singer" else BOSE_COLOUR
        ax.hlines(y, 0, record["D"], color=colour, linewidth=0.65, zorder=2)
        ax.vlines(marks, y - 0.19, y + 0.19, color=colour, linewidth=0.48, zorder=3)
        ax.plot([marks[0], marks[-1]], [y, y], linestyle="none", marker="|",
                markersize=4.3, markeredgewidth=0.9, color=colour, zorder=4)
    if family == "team":
        labels = [f"k={r['k']}  D={r['D']} u" for r in records]
        ax.set_ylabel("archived team-table ruler\n(mark count k; span D)", fontsize=6)
        title = f"(a) All {len(records)} team-table rulers are Golomb: no equal-distance collision arcs exist"
    else:
        labels = [f"{r['family'][0].upper()} q={r['q']}  k={r['k']}  D={r['D']} u"
                  for r in records]
        ax.set_ylabel("holdout ruler, ordered by k\n(S = Singer; B = Bose)", fontsize=6)
        title = f"(b) All {len(records)} Singer/Bose holdout rulers are Golomb on one true coordinate scale"
    ax.set_yticks(ys, labels=labels, fontsize=4.7)
    ax.set_ylim(-0.65, len(records) - 0.35)
    ax.set_xlim(left=0)
    ax.set_xlabel("mark coordinate x (integer units; common origin)", fontsize=6)
    ax.set_title(title, loc="left", fontsize=7.1, fontweight="bold", pad=3)
    ax.tick_params(axis="x", labelsize=5.4, width=0.55, length=2.4)
    ax.tick_params(axis="y", width=0.45, length=1.8, pad=2)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    for side in ("left", "bottom"):
        ax.spines[side].set_color("black")
        ax.spines[side].set_linewidth(0.55)
    ax.grid(False)
    annotation_y = 0.975 if family == "holdout" else 0.025
    ax.text(0.995, annotation_y, "ticks = marks; exact-repeat arcs = 0", transform=ax.transAxes,
            ha="right", va="top" if family == "holdout" else "bottom",
            fontsize=4.9, color="black")


def quad_arc(ax, x0: float, x1: float, y: float, height: float,
             colour: str, linewidth: float, sign: int, zorder: int) -> None:
    path = MplPath(
        [(x0, y), ((x0 + x1) / 2, y + sign * 2 * height), (x1, y)],
        [MplPath.MOVETO, MplPath.CURVE3, MplPath.CURVE3],
    )
    ax.add_patch(PathPatch(path, fill=False, edgecolor=colour, linewidth=linewidth,
                           capstyle="round", zorder=zorder))


def draw_claim_axis(ax, claim: dict[str, list[int]], arcs: dict[str, list[dict]],
                    colours: dict[int, str], clocks: dict[str, tuple[int, int]]) -> None:
    base_y = {"A": 0.88, "B": -0.88}
    signs = {"A": 1, "B": -1}
    all_repeated = sorted(set(arc["distance"] for arc in arcs["A"]))
    for name in ("A", "B"):
        marks = claim[name]
        y = base_y[name]
        sign = signs[name]
        ax.hlines(y, 0, marks[-1], color="black", linewidth=0.85, zorder=5)
        ax.vlines(marks, y - 0.065, y + 0.065, color="black", linewidth=0.85, zorder=7)
        by_distance = spans_by_distance(marks)
        for distance in repeated_distances(marks):
            colour = colours[distance]
            for left, right in by_distance[distance]:
                ax.hlines(y + sign * 0.035, left, right, color=colour,
                          linewidth=1.5, alpha=0.8, zorder=6)
        for arc in arcs[name]:
            distance = arc["distance"]
            pair_index = arc["pair_index_within_distance"]
            height = 0.075 + 0.0055 * distance + 0.047 * pair_index
            first_pair = (
                arc["span_v"][1] == clocks[name][0]
                and arc["span_u"][1] < arc["span_v"][1]
            )
            quad_arc(ax, arc["midpoint_u"], arc["midpoint_v"], y + sign * 0.07,
                     height, FIRST_COLOUR if first_pair else colour,
                     1.05 if first_pair else 0.48, sign, 9 if first_pair else 4)
            arc["plotted_bezier_control_height"] = height
            arc["plotted_ruler_y"] = y
            arc["plotted_sign"] = sign
            arc["is_first_arrival_pair"] = first_pair
        first_x = clocks[name][0]
        ax.scatter([first_x], [y], s=25, facecolor="white", edgecolor=FIRST_COLOUR,
                   linewidth=1.05, zorder=12)
        ax.axvline(first_x, ymin=0.08, ymax=0.9, color=FIRST_COLOUR,
                   linewidth=0.45, linestyle=(0, (2, 2)), zorder=1)
        ax.text(first_x, y - sign * 0.13,
                f"first repeat at x={first_x}; clocks L/R={clocks[name][0]}/{clocks[name][1]}",
                ha="center", va="top" if sign == 1 else "bottom", fontsize=5.6,
                fontweight="bold", color=FIRST_COLOUR)
    ax.set_yticks([base_y["A"], base_y["B"]], labels=["A", "B"], fontsize=5.8)
    text_right = max(marks[-1] for marks in claim.values()) + 0.65
    for name in ("A", "B"):
        ax.text(text_right, base_y[name], f"{name} = ({', '.join(map(str, claim[name]))})",
                ha="left", va="center", fontsize=4.65)
    ax.set_ylim(-1.63, 1.63)
    ax.set_xlim(-0.45, max(claim["A"][-1], claim["B"][-1]) + 6.25)
    ax.set_xticks(range(0, max(claim["A"][-1], claim["B"][-1]) + 1))
    ax.set_xlabel("mark coordinate x (integer units)", fontsize=6)
    ax.set_ylabel("Claim B rulers\n(full mark lists)", fontsize=6)
    ax.set_title(
        f"(c) Identical {sum(tag_counter(claim['A']).values())} rank-gap/distance tags, "
        f"different placement; {len(arcs['A'])} exact-repeat arcs per ruler",
        loc="left", fontsize=7.1, fontweight="bold", pad=3,
    )
    ax.tick_params(axis="x", labelsize=5.1, width=0.55, length=2.4)
    ax.tick_params(axis="y", width=0.45, length=1.8, pad=2)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    for side in ("left", "bottom"):
        ax.spines[side].set_color("black")
        ax.spines[side].set_linewidth(0.55)
    ax.grid(False)
    handles = []
    for distance in all_repeated:
        spans_a = spans_by_distance(claim["A"])[distance]
        spans_b = spans_by_distance(claim["B"])[distance]
        assert len(spans_a) == len(spans_b)
        handles.append(Line2D([0], [0], color=colours[distance], linewidth=0.85,
                              label=f"d={distance}: {len(spans_a)} spans"))
    ax.legend(handles=handles, loc="center", bbox_to_anchor=(0.5, 0.49),
              ncol=len(handles), frameon=False, fontsize=4.4, handlelength=1.2,
              columnspacing=0.65, borderaxespad=0)


def write_new_text(path: Path, text: str) -> None:
    with path.open("x", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=None,
                        help="Fresh directory for PNG/MD/audit JSON (default: project results/figures)")
    args = parser.parse_args()
    root = find_project_root()
    output_dir = args.output_dir if args.output_dir is not None else root / "results/figures"
    output_dir.mkdir(parents=True, exist_ok=True)
    if any((output_dir / f"plate_P1_rulers{suffix}").exists()
           for suffix in (".png", ".md", "_audit.json")):
        raise FileExistsError("P1 output already exists; choose a fresh --output-dir (never overwrite)")

    team_raw, team_sha = read_input(root, TEAM_REL)
    holdout_raw, holdout_sha = read_input(root, HOLDOUT_REL)
    claim_raw, claim_sha = read_input(root, CLAIM_REL)
    all_team = json.loads(team_raw)["inputs"]
    team = [r for r in all_team if r["family"].startswith("team-opt-k")]
    team.sort(key=lambda r: r["k"])
    assert len(team) == len({r["k"] for r in team})
    for record in team:
        verify_normalised_ruler(record)
        assert len(spans_by_distance(record["marks"])) == record["k"] * (record["k"] - 1) // 2
        assert not repeated_distances(record["marks"])
        assert record["check"] == "exact-golomb-ok"

    holdout_json = json.loads(holdout_raw)
    assert set(holdout_json) == {"singer", "bose"}
    holdout: list[dict] = []
    for family in ("singer", "bose"):
        for original in holdout_json[family]:
            record = dict(original)
            record["family"] = family
            verify_normalised_ruler(record)
            assert record["q"] == int(original["family"].rsplit("q", 1)[1])
            assert len(spans_by_distance(record["marks"])) == record["k"] * (record["k"] - 1) // 2
            assert not repeated_distances(record["marks"])
            holdout.append(record)
    holdout.sort(key=lambda r: (r["k"], r["family"]))
    assert len(holdout) == sum(len(records) for records in holdout_json.values())

    match = re.search(rb"const memoryA=\[([^\]]+)\],memoryB=\[([^\]]+)\]", claim_raw)
    if match is None:
        raise ValueError("Face Lab memoryA/memoryB declaration not found")
    claim = {
        name: [int(value) for value in match.group(index).split(b",")]
        for name, index in (("A", 1), ("B", 2))
    }
    for marks in claim.values():
        assert marks[0] == 0 and all(a < b for a, b in zip(marks, marks[1:]))
    assert tag_counter(claim["A"]) == tag_counter(claim["B"])
    reflected_a = [claim["A"][-1] - x for x in reversed(claim["A"])]
    assert claim["B"] != claim["A"] and claim["B"] != reflected_a
    arcs = {name: collision_arcs(marks) for name, marks in claim.items()}
    assert len(arcs["A"]) == len(arcs["B"])
    assert repeated_distances(claim["A"]) == repeated_distances(claim["B"])
    clocks = {name: first_clocks(marks) for name, marks in claim.items()}
    colours = {d: ARC_COLOURS[i % len(ARC_COLOURS)]
               for i, d in enumerate(repeated_distances(claim["A"]))}

    audit = {
        "grade": "COMPUTATION",
        "scope": "Exact integer checks and geometry for the displayed finite rulers; no optimality proof.",
        "figure": {"dpi": DPI, "figsize_inches": list(FIGSIZE),
                   "pixels": [round(side * DPI) for side in FIGSIZE]},
        "inputs": [
            {"path": TEAM_REL.as_posix(), "sha256": team_sha},
            {"path": HOLDOUT_REL.as_posix(), "sha256": holdout_sha},
            {"path": CLAIM_REL.as_posix(), "sha256": claim_sha},
        ],
        "team": [{**r, "plotted_y": len(team) - 1 - i,
                  "unique_positive_distances": len(spans_by_distance(r["marks"])),
                  "exact_repeat_arc_count": len(collision_arcs(r["marks"]))}
                 for i, r in enumerate(team)],
        "holdout": [{**r, "plotted_y": len(holdout) - 1 - i,
                     "unique_positive_distances": len(spans_by_distance(r["marks"])),
                     "exact_repeat_arc_count": len(collision_arcs(r["marks"]))}
                    for i, r in enumerate(holdout)],
        "claim_b": {
            "same_rank_gap_distance_multiset": True,
            "noncongruent_by_translation_or_reflection": True,
            "tag_count": sum(tag_counter(claim["A"]).values()),
            "A": {"marks": claim["A"], "clocks_left_right": clocks["A"], "arcs": arcs["A"]},
            "B": {"marks": claim["B"], "clocks_left_right": clocks["B"], "arcs": arcs["B"]},
        },
    }

    plt.rcParams.update({
        "font.family": "DejaVu Sans", "font.size": 6, "axes.edgecolor": "black",
        "axes.labelcolor": "black", "text.color": "black", "xtick.color": "black",
        "ytick.color": "black", "figure.facecolor": "white", "axes.facecolor": "white",
        "savefig.facecolor": "white", "axes.grid": False,
    })
    fig = plt.figure(figsize=FIGSIZE, dpi=DPI, facecolor="white")
    grid = fig.add_gridspec(3, 1, height_ratios=[0.83, 1.95, 1.22],
                            left=0.155, right=0.985, top=0.925, bottom=0.145, hspace=0.45)
    ax_team = fig.add_subplot(grid[0])
    ax_holdout = fig.add_subplot(grid[1])
    ax_claim = fig.add_subplot(grid[2])
    draw_ruler_axis(ax_team, team, "team")
    draw_ruler_axis(ax_holdout, holdout, "holdout")
    draw_claim_axis(ax_claim, claim, arcs, colours, clocks)
    team_max = max(r["D"] for r in team)
    holdout_max = max(r["D"] for r in holdout)
    ax_team.set_xlim(0, team_max * 1.015)
    ax_holdout.set_xlim(0, holdout_max * 1.015)
    # Explicit in-range ticks prevent an automatic tick beyond the true-scale endpoint.
    ax_team.set_xticks(range(0, team_max + 1, 25))
    ax_holdout.set_xticks(range(0, holdout_max + 1, 500))
    ax_holdout.legend(handles=[
        Line2D([0], [0], color=SINGER_COLOUR, linewidth=0.8, label="Singer"),
        Line2D([0], [0], color=BOSE_COLOUR, linewidth=0.8, label="Bose"),
    ], loc="lower right", frameon=False, fontsize=5.0, ncol=2, borderaxespad=0.1)
    fig.suptitle(
        "Distinct distances make valid rulers; identical tags do not make identical rulers",
        fontsize=9.2, fontweight="bold", x=0.155, ha="left", y=0.978,
    )
    fig.text(
        0.155, 0.047,
        "COMPUTATION | exact integer enumeration; no optimality proof.  "
        "(a,b) no exact repeats, hence no collision arcs.  "
        "(c) every exactly equal-distance span pair is arced.",
        fontsize=4.4, ha="left", va="bottom",
    )
    fig.text(
        0.155, 0.026,
        "No subjective near-equal cutoff.  Sources: "
        f"S8_inputs.json {team_sha[:12]}; holdout_rulers.json {holdout_sha[:12]}.",
        fontsize=4.4, ha="left", va="bottom",
    )
    fig.text(
        0.155, 0.005,
        f"Face_Lab_Ordered_Light_v1_1.html {claim_sha[:12]}.",
        fontsize=4.4, ha="left", va="bottom",
    )

    png_buffer = io.BytesIO()
    fig.savefig(png_buffer, format="png", dpi=DPI, facecolor="white",
                metadata={"Software": "P1 exact ruler geometry"})
    plt.close(fig)
    png_path = output_dir / "plate_P1_rulers.png"
    with png_path.open("xb") as handle:
        handle.write(png_buffer.getvalue())
    audit_path = output_dir / "plate_P1_rulers_audit.json"
    write_new_text(audit_path, json.dumps(audit, indent=2, sort_keys=True) + "\n")

    caption = f"""# P1 — The rulers themselves

![P1 ruler geometry](plate_P1_rulers.png)

**Title truth:** {len(team) + len(holdout)} displayed valid rulers have no repeated positive distance, while the {len(claim)} Claim B rulers have the same {audit['claim_b']['tag_count']} `(rank gap, distance)` tags but are non-congruent and have different first-arrival clocks.

**Scope and grade: COMPUTATION.** This plate is an exact integer rendering and independent enumeration of the finite displayed rulers. It verifies normalized marks, `D=max(marks)`, within-ruler Golomb distinctness for panels (a,b), equality of the Claim B tag multisets, non-congruence by translation/reflection, and the arrival clocks. It does **not** independently prove that the archived team-table lengths are globally optimal, and it makes no asymptotic, h(N), or prize claim.

- **(a)** The {len(team)} archived `{team[0]["family"]}` through `{team[-1]["family"]}` rulers are drawn at a common true coordinate scale. Each vertical tick is one source mark. Exact enumeration finds zero repeated-distance pairs, hence zero collision arcs.
- **(b)** All {len(holdout)} holdout rulers ({sum(r['family']=='singer' for r in holdout)} Singer, {sum(r['family']=='bose' for r in holdout)} Bose) are ordered by k and drawn on one common true scale; Singer is blue and Bose is red. Exact enumeration again finds zero repeated-distance pairs. Small rulers are intentionally not stretched: their compressed appearance is the scale comparison.
- **(c)** A and B are parsed directly from the Face Lab's `memoryA`/`memoryB` declaration. Every unordered pair of distinct spans whose lengths are exactly equal receives one quadratic Bezier arc between the two span midpoints. A distance with three spans therefore contributes three arcs; there are {len(arcs['A'])} arcs for each ruler. Coloured underlays show the participating spans, and black arcs mark the pairs attaining the first left arrival. The first left/right clock pairs are A `{clocks['A']}` and B `{clocks['B']}`. No smoothing or interpolation of data is used.

**About “near-equal”:** no numerical near-equality tolerance is supplied by the source files. This plate does not invent one or portray a one-unit difference as a collision. The arcs are exhaustive for **exactly equal** distances; panels (a,b) consequently have none. Near-collision measurements belong to their separately sourced eye/crowding analyses, not to an arbitrary tolerance introduced here.

**Reading the audit:** `plate_P1_rulers_audit.json` records every source mark, plotted y coordinate, unique-distance count, clock, arc endpoint pair, arc midpoint, and display geometry. It is the machine-readable data behind the PNG and can be checked without relying on this caption.

**Sources consumed (the script prints full paths and full SHA-256 values):**

- `{TEAM_REL.as_posix()}` — SHA-256 `{team_sha}`
- `{HOLDOUT_REL.as_posix()}` — SHA-256 `{holdout_sha}`
- `{CLAIM_REL.as_posix()}` — SHA-256 `{claim_sha}`

**Output:** `plate_P1_rulers.png`, {FIGSIZE[0]}×{FIGSIZE[1]} in at {DPI} dpi ({audit['figure']['pixels'][0]}×{audit['figure']['pixels'][1]} px), white background, black axes, no gridlines, no smoothing. The generator refuses to overwrite an existing PNG/caption/audit file.

**Reproduction (fresh directory required):**

```sh
python3 plate_P1_rulers.py --output-dir rerun_P1
```

The script prints every project-relative input path with its full SHA-256. `MANIFEST_m1.sha256` covers this plate's delivered files; check it from its own directory with `sha256sum -c MANIFEST_m1.sha256`.

NEEDS: Hall-monitor rerun, SHA verification, and independent comparison of the plotted marks/arcs against the three named sources before aggregate acceptance.

FOR THE OWNER: This is exact finite ruler geometry, not an optimality proof or a near-collision analysis; no h(N), asymptotic, or prize claim is made.
"""
    write_new_text(output_dir / "plate_P1_rulers.md", caption)
    print(f"WROTE {png_path}")
    print(f"WROTE {audit_path}")
    print(f"WROTE {output_dir / 'plate_P1_rulers.md'}")
    print(f"P1 VERIFIED team={len(team)} holdout={len(holdout)} "
          f"claim_tags={audit['claim_b']['tag_count']} arcs_per_claim_ruler={len(arcs['A'])} "
          f"clocks={clocks}")


if __name__ == "__main__":
    main()
