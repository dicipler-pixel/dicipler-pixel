#!/usr/bin/env python3
"""G4 — THE NO-GO REGION. Pure geometry; deterministic Agg output.

All scientific values are read from the accepted S9 certificate/replay. The
only free numbers in this file are canvas, typography, colour, sampling and
label-placement choices. Case coordinates are never jittered.
"""
from __future__ import annotations

import argparse
import collections
import hashlib
import json
import os
from pathlib import Path

os.environ.setdefault("SOURCE_DATE_EPOCH", "0")
os.environ.setdefault("MPLBACKEND", "Agg")

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import patheffects
from matplotlib.lines import Line2D
from matplotlib.patches import PathPatch
from matplotlib.path import Path as MplPath
import numpy as np

ROOT = Path(__file__).resolve().parents[3]
SOURCE_NAMES = (
    ".ultramath/smx1zmf8u/m1/S9_certificate.json",
    ".ultramath/smx1zmf8u/m1/S9_replay.json",
    ".ultramath/smx1zmf8u/m1/MEETING_S9_deriver.md",
)
STEM = "G4_no_go_region"
BG = "#05070B"
WHITE = "#ECF8FF"
MUTED = "#92A8B8"
CYAN = "#5CF2FF"
BLUE = "#7D92FF"
MAGENTA = "#E77AC0"
SHORT_VARIANT = {
    "standard": "standard",
    "opposite": "opposite",
    "signed": "signed",
    "signed_opposite": "signed-opposite",
}


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def write_text(path: Path, text: str) -> None:
    path.write_text(text, encoding="utf-8", newline="\n")


def comma_ints(values: list[int]) -> str:
    return ",".join(str(v) for v in values)


def build_data():
    source_paths = [ROOT / name for name in SOURCE_NAMES]
    source_bytes = [path.read_bytes() for path in source_paths]
    inputs = [
        {"path": name, "sha256": hashlib.sha256(raw).hexdigest(), "bytes": len(raw)}
        for name, raw in zip(SOURCE_NAMES, source_bytes)
    ]
    cert = json.loads(source_bytes[0])
    replay = json.loads(source_bytes[1])
    report = source_bytes[2].decode("utf-8")
    for fragment in (
        r"$$\binom r2\ge H-1,\qquad rad\le H-1. \tag{16}$$",
        "POST-HOC addition after the finite replay",
        "certified pair-channel relaxation",
        "instantiated and re-costed on 10 of the 48",
    ):
        assert fragment in report, f"S9 report fragment missing: {fragment}"

    m, L, h = int(cert["m"]), int(cert["L"]), int(cert["h"])
    H = m * h
    rows = replay["finite_rulers"]
    variants = []
    for row in rows:
        allocation = row["POST_HOC_adversarial_allocation"]
        r = int(allocation["majority_count"])
        rad = int(row["rad"])
        assert r == max(int(row["G_count"]), int(row["L_count"]))
        assert rad == int(row["incident_budget_rad"])
        pair_count = r * (r - 1) // 2
        gate_pairs = pair_count >= H - 1
        gate_rad = rad <= H - 1
        constructed = bool(allocation["constructed"])
        assert constructed == (gate_pairs and gate_rad), (
            row["family"], row["variant"], r, rad, H
        )
        if constructed:
            assert allocation["scope"] == "pair-channel relaxation allocation, not a ruler"
        variants.append({
            "family": row["family"],
            "k": int(row["k"]),
            "variant": row["variant"],
            "r_majority": r,
            "H": H,
            "rad": rad,
            "same_majority_pairs_C_r_2": pair_count,
            "pair_gate_C_r_2_at_least_H_minus_1": gate_pairs,
            "rad_gate_at_most_H_minus_1": gate_rad,
            "constructed": constructed,
            "majority_label": allocation.get("majority"),
            "allocation_scope": allocation.get("scope", allocation.get("reason")),
            "allocation_value_V": allocation.get("value_V"),
            "last_separation": allocation.get("last_separation"),
        })

    grouped = collections.defaultdict(list)
    for row in variants:
        grouped[(row["r_majority"], row["H"])].append(row)
    groups = []
    for (r, group_H), members in sorted(grouped.items()):
        assert all(v["constructed"] == members[0]["constructed"] for v in members)
        groups.append({
            "r_majority": r,
            "H": group_H,
            "case_count": len(members),
            "rad_values": sorted({v["rad"] for v in members}),
            "constructed": members[0]["constructed"],
            "ring_line_weight_points": round(0.30 * len(members), 6),
            "k_values": sorted({v["k"] for v in members}),
            "variant_names": sorted({v["variant"] for v in members}),
            "members": [
                {"family": v["family"], "k": v["k"], "variant": v["variant"],
                 "rad": v["rad"], "r_majority": v["r_majority"], "H": v["H"]}
                for v in members
            ],
        })

    constructed_count = sum(v["constructed"] for v in variants)
    assert (len(variants), constructed_count) == (48, 10)
    assert sum(g["case_count"] for g in groups if g["constructed"]) == 10
    assert sum(g["case_count"] for g in groups if not g["constructed"]) == 38
    assert collections.Counter(
        g["r_majority"] for g in groups if g["constructed"] for _ in range(g["case_count"])
    ) == collections.Counter({9: 2, 10: 6, 11: 2})
    return {
        "schema": "G4 S9 no-go geometry values v1",
        "inputs": inputs,
        "parameters": {"m": m, "L": L, "h": h, "H": H, "H_minus_1": H - 1},
        "definitions": {
            "r": "POST_HOC_adversarial_allocation.majority_count; checked equal to max(G_count,L_count)",
            "position": "each group's exact centre is (r,H); coincident positions are not jittered",
            "boundary": "H = C(r,2)+1 = r(r-1)/2+1; hypothesis (16a) is C(r,2) >= H-1",
            "second_gate": "rad <= H-1; checked exactly for every variant and printed by coordinate group",
            "ring_line_weight": "0.30 points per co-located variant; summary rings supplement, never replace, case points",
            "case_points": "one emitted point artist per finite variant at its exact (r,H); overlaps are exact, never jittered",
            "adversary": "POST-HOC quota-respecting pair-channel allocation; relaxation-feasible, not asserted ruler-realizable",
        },
        "counts": {
            "finite_variants": len(variants),
            "constructed": constructed_count,
            "outside_hypotheses": len(variants) - constructed_count,
            "unique_coordinate_groups": len(groups),
        },
        "coordinate_groups": groups,
        "finite_variants": variants,
        "canvas": {
            "curve_samples": 720,
            "curve_sample_rule": "numpy.linspace over the display crop; rendering samples, not observed data",
            "display_crop_r": [2.0, 12.0],
            "display_crop_H": [1.0, 67.0],
            "jitter": False,
            "axes": False,
            "engine": "matplotlib Agg",
        },
    }


def add_glow_line(ax, xs, ys, colour=CYAN):
    for width, alpha in ((9.0, 0.025), (4.0, 0.065), (2.2, 0.18)):
        ax.add_line(Line2D(xs, ys, color=colour, lw=width, alpha=alpha,
                           solid_capstyle="round", zorder=3))
    ax.add_line(Line2D(xs, ys, color=colour, lw=1.15, alpha=0.96,
                       solid_capstyle="round", zorder=4))


def text_halo(text, width=2.5):
    text.set_path_effects([patheffects.withStroke(linewidth=width, foreground=BG)])
    return text


def adversary_loop(ax, H_minus_1: int):
    # A single closed cubic contour, not a boxed legend and not a ruler.
    verts = [
        (0.50, 0.97),
        (0.80, 1.04), (0.99, 0.87), (0.94, 0.64),
        (0.99, 0.42), (0.89, 0.12), (0.66, 0.055),
        (0.43, -0.015), (0.14, 0.025), (0.075, 0.25),
        (-0.015, 0.43), (0.035, 0.75), (0.18, 0.85),
        (0.30, 0.96), (0.39, 0.93), (0.50, 0.97),
        (0.50, 0.97),
    ]
    codes = [MplPath.MOVETO] + [MplPath.CURVE4] * 15 + [MplPath.CLOSEPOLY]
    path = MplPath(verts, codes)
    for width, alpha in ((12, 0.025), (6, 0.06), (3.0, 0.16)):
        ax.add_patch(PathPatch(path, facecolor="none", edgecolor=CYAN,
                               lw=width, alpha=alpha, zorder=1))
    ax.add_patch(PathPatch(path, facecolor="#091620", edgecolor=CYAN,
                           lw=1.25, alpha=0.98, zorder=2))
    ax.text(0.50, 0.82, "POST-HOC  /  ADVERSARY", color=CYAN,
            fontsize=10.0, fontweight="bold", ha="center", va="center", zorder=3)
    ax.text(0.50, 0.665,
            f"one majority pair at each\ndistance δ = 1, …, {H_minus_1}",
            color=WHITE, fontsize=9.3, ha="center", va="center",
            linespacing=1.5, zorder=3)
    ax.text(0.50, 0.485,
            f"all remaining pairs → distinct δ ≥ {H_minus_1 + 1}\n"
            "their nonzero-support correlations vanish",
            color=MUTED, fontsize=7.9, ha="center", va="center",
            linespacing=1.6, zorder=3)
    ax.text(0.50, 0.345, "V = 1 + (r−1)cₛ + q·cₜ  ≥  Bfix\nq = k − r",
            color=WHITE, fontsize=8.7, family="DejaVu Sans Mono",
            ha="center", va="center", linespacing=1.55, zorder=3)
    ax.text(0.50, 0.175, "PAIR-CHANNEL ALLOCATION\nNOT A RULER",
            color=MAGENTA, fontsize=9.1, fontweight="bold",
            ha="center", va="center", linespacing=1.45, zorder=3)


def render(data):
    p = data["parameters"]
    H, hminus = p["H"], p["H_minus_1"]
    counts = data["counts"]
    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "font.size": 9,
        "text.color": WHITE,
        "svg.hashsalt": "g4-s9-no-go-region-v1",
        "svg.fonttype": "none",
        "savefig.facecolor": BG,
        "savefig.edgecolor": BG,
    })
    fig = plt.figure(figsize=(18, 12), facecolor=BG)
    fig.text(0.045, 0.958, "S9  /  EXACT FINITE REPLAY  /  GEOMETRY PLATE 04",
             color=CYAN, fontsize=9.2, fontweight="bold", va="top")
    fig.text(0.045, 0.918, "THE NO-GO REGION", color=WHITE,
             fontsize=31, fontweight="bold", va="top")
    fig.text(0.045, 0.870,
             "One curved boundary. Ten lit cases. Thirty-eight left outside.",
             color=MUTED, fontsize=12.0, va="top")
    fig.text(0.738, 0.948,
             f"m = {p['m']}  ·  L = {p['L']}  ·  h = {p['h']}",
             color=MUTED, fontsize=10.0, family="DejaVu Sans Mono", va="top")
    fig.text(0.738, 0.909, f"H = mh = {H}", color=WHITE,
             fontsize=22, fontweight="light", va="top")
    fig.text(0.738, 0.870, f"H − 1 = {hminus}", color=CYAN,
             fontsize=11.0, family="DejaVu Sans Mono", va="top")
    fig.text(0.045, 0.833,
             "ENCODING   centre = (r,H)   ·   ring line weight = co-located case count (0.30 pt each)   ·   "
             "hatch = C(r,2) ≥ H−1   ·   labels carry rad   ·   ONE POINT PER CASE / NO JITTER",
             color="#BDD2DF", fontsize=8.8, family="DejaVu Sans Mono", va="top")

    ax = fig.add_axes([0.045, 0.315, 0.655, 0.485], facecolor=BG)
    ax.set_axis_off()
    ax.set_xlim(1.25, 12.55)
    ax.set_ylim(0.0, 69.0)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.grid(False)

    r_curve = np.linspace(2.0, 12.0, data["canvas"]["curve_samples"])
    h_curve = r_curve * (r_curve - 1.0) / 2.0 + 1.0
    # Closed display crop of the unbounded hypothesis side H <= C(r,2)+1.
    region_xy = [(2.0, 1.0)] + list(zip(r_curve, h_curve)) + [(12.0, 1.0), (2.0, 1.0)]
    region = PathPatch(
        MplPath(region_xy, [MplPath.MOVETO] + [MplPath.LINETO] * (len(region_xy) - 2) + [MplPath.CLOSEPOLY]),
        facecolor="#173655", edgecolor="none", alpha=0.31, zorder=0)
    ax.add_patch(region)
    hatch = PathPatch(region.get_path(), facecolor="none", edgecolor="#62B6D7",
                      lw=0.0, hatch="////", alpha=0.18, zorder=1)
    ax.add_patch(hatch)
    add_glow_line(ax, r_curve, h_curve, BLUE)

    ax.text(2.05, 61.0, "DARK SIDE  /  HYPOTHESIS (16a) FAILS",
            color=MAGENTA, fontsize=8.2, fontweight="bold", va="top")
    ax.text(2.05, 56.8,
            f"{counts['constructed']} / {counts['finite_variants']} INSTANTIATE  ·  {counts['outside_hypotheses']} / {counts['finite_variants']} OUTSIDE\n"
            "exact (r,H) positions; no outside case is counted",
            color=MUTED, fontsize=8.2, va="top", linespacing=1.6)
    text_halo(ax.text(6.8, 13.2, "CERTIFIED SIDE", color=CYAN,
                      fontsize=12.2, fontweight="bold", ha="center"))
    text_halo(ax.text(6.8, 8.8, "C(r,2) ≥ H−1\n+ rad ≤ H−1 at each lit ring",
                      color=WHITE, fontsize=8.4, ha="center", va="top",
                      linespacing=1.6))

    # Boundary label and one non-axis leader ending exactly on the curve.
    leader_r = 10.2
    leader_h = leader_r * (leader_r - 1.0) / 2.0 + 1.0
    ax.add_line(Line2D([leader_r, 9.70], [leader_h, 57.0], color=BLUE,
                       lw=0.75, alpha=0.72, zorder=4))
    text_halo(ax.text(9.56, 59.0, "BOUNDARY   H = C(r,2)+1\n= r(r−1)/2 + 1",
                      color="#C0C9FF", fontsize=8.2, family="DejaVu Sans Mono",
                      ha="right", va="bottom", linespacing=1.55))

    outside_groups = [g for g in data["coordinate_groups"] if not g["constructed"]]
    inside_groups = [g for g in data["coordinate_groups"] if g["constructed"]]
    outside_index = 0
    for group in data["coordinate_groups"]:
        r, group_H = group["r_majority"], group["H"]
        n = group["case_count"]
        constructed = group["constructed"]
        colour = CYAN if constructed else MAGENTA
        alpha = 0.98 if constructed else 0.58
        # One actual point artist per source variant; exact ties intentionally coincide.
        for member in group["members"]:
            ax.scatter([member["r_majority"]], [member["H"]],
                       s=34 if constructed else 25, facecolors=colour,
                       edgecolors="none", linewidths=0,
                       alpha=0.10 if constructed else 0.035, zorder=5)
        ax.scatter([r], [group_H], s=105 if constructed else 76,
                   facecolors=BG, edgecolors=colour,
                   linewidths=group["ring_line_weight_points"], alpha=alpha, zorder=7)
        ax.scatter([r], [group_H], s=9, color=WHITE if constructed else colour,
                   alpha=0.95 if constructed else 0.50, linewidths=0, zorder=8)
        rad_text = comma_ints(group["rad_values"])
        if not constructed:
            dy = 3.0 + 3.05 * (outside_index % 3)
            text_halo(ax.text(r, group_H + dy,
                              f"r={r} · ×{n}\nrad={rad_text}",
                              color=colour, fontsize=6.8, family="DejaVu Sans Mono",
                              ha="center", va="bottom", linespacing=1.45, alpha=0.88),
                      width=2.0)
            outside_index += 1

    # Different annotation heights keep exact, unjittered centres legible.
    annotation_heights = {9: 24.6, 10: 18.0, 11: 25.6}
    for group in inside_groups:
        r, group_H = group["r_majority"], group["H"]
        y = annotation_heights[r]
        ax.add_line(Line2D([r, r], [group_H - 0.8, y + 2.1], color=CYAN,
                           lw=0.65, alpha=0.40, zorder=5))
        variants = " + ".join(SHORT_VARIANT[v] for v in group["variant_names"])
        label = (f"r={r}, H={group_H} · {group['case_count']} CASES\n"
                 f"k={comma_ints(group['k_values'])} · rad={comma_ints(group['rad_values'])}\n"
                 f"{variants}")
        text_halo(ax.text(r + 0.12, y, label, color=CYAN, fontsize=7.1,
                          family="DejaVu Sans Mono", ha="center", va="top",
                          linespacing=1.55), width=2.8)
    ax.text(1.40, H - 1.8, f"finite-replay row: H = {H}",
            color="#A8BAC8", fontsize=7.4, family="DejaVu Sans Mono",
            ha="left", va="top")

    adv = fig.add_axes([0.742, 0.415, 0.218, 0.365], facecolor=BG)
    adv.set_axis_off()
    adv.set_xlim(0, 1)
    adv.set_ylim(0, 1)
    adv.set_xticks([])
    adv.set_yticks([])
    adv.grid(False)
    adversary_loop(adv, hminus)

    fig.text(0.742, 0.383,
             "GRADE  PROOF under (16) + exact finite replay\n"
             "POST-HOC adversary · relaxation-feasible, not ruler-realizable",
             color=WHITE, fontsize=8.1, va="top", linespacing=1.65)
    fig.text(0.742, 0.326,
             "SCOPE  no certifiable label-driven gain over the fixed\n"
             "comparator in this pair-channel relaxation. The ten lit\n"
             "cases instantiate the allocation; 38 fail a hypothesis.\n"
             "No h(N), optimality, or asymptotic claim.",
             color=MUTED, fontsize=7.7, va="top", linespacing=1.60)

    fig.text(0.045, 0.267,
             "NEEDS:  position–label–separation geometry beyond arbitrary pair-channel distance assignment.",
             color=WHITE, fontsize=8.5, va="top")
    fig.text(0.045, 0.241,
             "FOR THE OWNER:  the lit cases certify an obstruction inside the stated hypotheses — not ten new rulers; "
             "the outside cases stay outside.",
             color=MUTED, fontsize=8.4, va="top")

    fig.text(0.045, 0.205, "PROVENANCE  /  FULL INPUT PATHS + SHA-256",
             color=CYAN, fontsize=7.5, fontweight="bold", va="top")
    for idx, source in enumerate(data["inputs"]):
        fig.text(0.045, 0.182 - 0.025 * idx,
                 f"{source['path']}\nSHA-256 {source['sha256']}",
                 color="#8EA4B4", fontsize=6.7, family="DejaVu Sans Mono",
                 va="top", linespacing=1.40)
    fig.text(0.045, 0.077,
             "OWNER / JEROMIE BEASLEY  ·  gap-conditioned ‘where the marks sit’ rows  ·  moving cut  ·  "
             "Face Lab  ·  One Tree  ·  One Ball  ·  Sidon Reciprocal Atlas",
             color="#B3C2CD", fontsize=7.1, va="top")
    fig.text(0.045, 0.052,
             "HONESTY  /  boundary is an exact algebraic curve; hatch shows a display crop; ring centres are exact; "
             "coincident variants share positions; raster glow has no quantitative meaning.",
             color=MUTED, fontsize=7.0, va="top")
    fig.text(0.045, 0.028,
             "NEW G4 FILES  /  deterministic Agg  /  no axes, frames, ticks, grids, bars or boxed legends",
             color="#627988", fontsize=6.7, family="DejaVu Sans Mono", va="top")
    return fig


def make_readme(data) -> str:
    p, c = data["parameters"], data["counts"]
    lines = [
        "# G4 — THE NO-GO REGION",
        "",
        "Pure-geometry S9 plate. `G4_no_go_region.png` is the primary artwork; the SVG carries the same geometry as vectors.",
        "",
        "## Drawing / encoding",
        "",
        f"- Every finite variant is emitted as its own point artist at exactly $(r,H)$ with $H=mh={p['H']}$; no jitter is used.",
        "- A supplementary ring at each unique centre has line weight exactly 0.30 points per co-located finite variant; the white centre and glow carry no extra magnitude.",
        "- The luminous curve is $H=C(r,2)+1=r(r-1)/2+1$. Its hatched lower/right side is the display crop of $C(r,2)\\ge H-1$.",
        f"- The second hypothesis $rad\\le H-1={p['H_minus_1']}$ is checked for every row; each group prints its exact rad value(s).",
        "- The closed organic contour is the POST-HOC pair-channel adversary, explicitly not a ruler and not a boxed legend.",
        "",
        "## Exact finite result",
        "",
        f"The replay contains {c['finite_variants']} variants. Exactly {c['constructed']} instantiate the adversary and {c['outside_hypotheses']} remain outside the hypotheses. The script recomputes both gates and asserts equality with every stored `constructed` flag.",
        "",
        "Lit cases, grouped only because their centres coincide:",
        "",
    ]
    for g in data["coordinate_groups"]:
        if not g["constructed"]:
            continue
        lines.append(f"- $r={g['r_majority']}$, $H={g['H']}$: **{g['case_count']} cases**, rad={comma_ints(g['rad_values'])}.")
        for member in g["members"]:
            lines.append(f"  - `{member['family']}` / `{member['variant']}` / k={member['k']} / rad={member['rad']}")
    lines += [
        "",
        "`G4_no_go_region_values.json` retains all 48 source-derived rows, both exact gate values, the coordinate groups, and source hashes. No scientific data array is typed into the drawing script.",
        "",
        "## Scope and grade",
        "",
        "PROOF under S9 hypothesis (16), plus exact finite replay. The adversary is POST-HOC and relaxation-feasible only; it is not asserted to be ruler-realizable. The conclusion is no certifiable label-driven gain over the fixed comparator in this pair-channel relaxation. No h(N), optimality, asymptotic, or ruler-construction claim is made.",
        "",
        "## Inputs / SHA-256",
        "",
    ]
    for source in data["inputs"]:
        lines.append(f"- `{source['path']}`  ")
        lines.append(f"  `{source['sha256']}`")
    lines += [
        "",
        "The third input is the canonical S9 derivation report; the script asserts the exact hypothesis, post-hoc, pair-channel-scope and finite-count fragments before drawing.",
        "",
        "## Reproduce",
        "",
        "From the project root:",
        "",
        "```bash",
        "python3 results/figures/geometry/G4_no_go_region.py",
        "(cd results/figures/geometry && sha256sum -c G4_no_go_region.sha256)",
        "```",
        "",
        "An independent output directory can be supplied with `--output-dir`. PNG metadata has no creation time; SVG uses a fixed hash salt and no date. JSON and Markdown use fixed ordering and LF endings.",
        "",
        "NEEDS: a position–label–separation lemma before reopening this adaptive common-boundary route.",
        "FOR THE OWNER: the luminous cases are pair-channel allocations, not new rulers; the artwork preserves the finite exclusions and the exact hypothesis boundary.",
        "",
    ]
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path,
                        default=ROOT / "results" / "figures" / "geometry")
    args = parser.parse_args()
    out = args.output_dir.resolve()
    out.mkdir(parents=True, exist_ok=True)
    data = build_data()
    for source in data["inputs"]:
        print(f"INPUT  {source['path']}  SHA-256 {source['sha256']}")

    fig = render(data)
    png = out / f"{STEM}.png"
    svg = out / f"{STEM}.svg"
    fig.savefig(png, dpi=160, facecolor=BG, edgecolor="none",
                metadata={"Software": f"G4_no_go_region.py / matplotlib {matplotlib.__version__}",
                          "Creation Time": None})
    fig.savefig(svg, facecolor=BG, edgecolor="none",
                metadata={"Date": None, "Creator": "G4_no_go_region.py"})
    plt.close(fig)

    values = out / f"{STEM}_values.json"
    readme = out / f"{STEM}_README.md"
    write_text(values, json.dumps(data, ensure_ascii=False, indent=2, sort_keys=True) + "\n")
    write_text(readme, make_readme(data))
    outputs = [Path(__file__).resolve(), png, svg, values, readme]
    checksum_path = out / f"{STEM}.sha256"
    checksum_text = "".join(f"{sha256(path)}  {path.name}\n" for path in outputs)
    write_text(checksum_path, checksum_text)
    outputs.append(checksum_path)
    for path in outputs:
        print(f"OUTPUT {path.relative_to(out) if path.parent == out else path}  SHA-256 {sha256(path)}")
    c = data["counts"]
    print(f"CHECK  finite={c['finite_variants']}  constructed={c['constructed']}  outside={c['outside_hypotheses']}  both_gates_match_all_rows=PASS")
    print("NEEDS: position–label–separation geometry beyond arbitrary pair-channel distance assignment.")
    print("FOR THE OWNER: ten lit cases are allocations, not rulers; 38 finite exclusions remain explicit.")


if __name__ == "__main__":
    main()
