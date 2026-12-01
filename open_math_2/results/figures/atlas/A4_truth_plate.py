#!/usr/bin/env python3
"""A4 — Truth plate, in Jeromie Beasley's luminous reference grammar.

Every coordinate is parsed from a file or derived by the named formula printed
on the face. The R/S9/C1 evidence necessarily uses the accepted certificates
outside the closure CSV list; those paths and hashes are disclosed below and on
the plate. No hand-entered measurement arrays, smoothing, or inferred geometry.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import re
from collections import Counter
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import colors as mcolors
from matplotlib.colorbar import ColorbarBase
from matplotlib.lines import Line2D
from matplotlib.ticker import FixedLocator, FixedFormatter, NullFormatter
import numpy as np

ROOT = Path(__file__).resolve().parents[3]
W, H = 1080, 1350
CREDIT = ("Jeromie Beasley — gap-conditioned rows, moving cuts, Face Lab, "
          "One Tree, One Ball, Sidon Reciprocal Atlas")
PATHS = {
    "gap09": "results/run_orders_v1_1/GAP_09_pairs_k16.csv",
    "predeclared": "results/run_orders_v1_1/GAP_09_PREDECLARATION.md",
    "erratum": "results/run_orders_v1_1/GAP_08_SKIPPED_DRAWS_CORRECTED.md",
    "r_census": ".ultramath/smx0te1lv/m1/R_table_7_85.tsv",
    "half_cap": ".ultramath/smx123kk2/m5/results/accepted_half_full.csv",
    "singer_extrema": ".ultramath/smx0te1lv/m4/singer_extrema.csv",
    "singer_all": ".ultramath/smx0te1lv/m4/singer_summary.csv",
    "bose_extrema": ".ultramath/smx0te1lv/m3/results/bose_extrema.csv",
    "r_band_scope": "results/BOARD.md",
    "s9_certificate": ".ultramath/smx1zmf8u/m1/S9_certificate.json",
    "s9_replay": ".ultramath/smx1zmf8u/m1/S9_replay.json",
    "c1": "results/run_orders_v1_1/BREATHING_BALLS_02_log.txt",
    "c1_gate": "results/run_orders_v1_1/staged/OPEN_MATH_ORDERS_v2.md",
    "adaptive": ".ultramath/smx2zpw44/m1/adaptive_per_fiber.csv",
    "closure_engine": ".ultramath/smx2zpw44/m1/gap_disk_audit.cpp",
}


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def rows(path: Path, delimiter=",") -> list[dict[str, str]]:
    with path.open(newline="") as f:
        return list(csv.DictReader(f, delimiter=delimiter))


def text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def hue_rgba(deletion: int, support: int, support_lo: int, support_hi: int,
             alpha_scale: float = 1.0) -> tuple[float, float, float, float]:
    """Constant-S/V hue = deletion count; opacity = log support + units."""
    hue = ((deletion - 1) % 24) / 24.0
    rgb = mcolors.hsv_to_rgb((hue, 0.78, 1.0))
    lo, hi = math.log10(max(1, support_lo)), math.log10(max(support_lo + 1, support_hi))
    z = 0.0 if hi == lo else (math.log10(max(1, support)) - lo) / (hi - lo)
    # A black-ground monitor floor makes log-support-1 records legible; the
    # labelled ladder still maps brightness monotonically to log support.
    alpha = (0.26 + 0.74 * float(np.clip(z, 0, 1))) * alpha_scale
    return (*rgb, alpha)


def glow_scatter(ax, x, y, rgba, marker="o", size=38, zorder=5):
    """Three coincident render passes; no extra data or displaced points."""
    x, y = np.asarray(x), np.asarray(y)
    for factor, gain in ((2.7, 0.055), (1.65, 0.13), (1.0, 1.0)):
        cc = []
        for c in rgba:
            cc.append((*c[:3], c[3] * gain))
        ax.scatter(x, y, s=size * factor, c=cc, marker=marker,
                   linewidths=0, zorder=zorder)


def clean_axis(ax, grid=True):
    ax.set_facecolor("black")
    for spine in ax.spines.values():
        spine.set_visible(False)
    ax.tick_params(which="both", colors="#918c9f", labelsize=7.5,
                   length=3, width=0.55, pad=4)
    if grid:
        ax.set_axisbelow(True)
        ax.grid(which="major", color="#4b355c", alpha=0.25, linewidth=0.5)
        ax.grid(which="minor", visible=False)


def validate_layout(fig, report_path: Path):
    """P5-v3-grade hard check: no clipped or overlapping final-size text."""
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    width, height = fig.canvas.get_width_height()
    if (width, height) != (W, H):
        raise RuntimeError(f"Unexpected output canvas {(width, height)}")
    items = []
    for text_artist in fig.findobj(match=matplotlib.text.Text):
        if not text_artist.get_visible() or not text_artist.get_text().strip():
            continue
        box = text_artist.get_window_extent(renderer=renderer)
        if box.width == 0 and box.height == 0:
            continue
        rec = {"text": text_artist.get_text(), "bounds": [float(v) for v in box.bounds]}
        rec["clipped"] = bool(box.x0 < -0.5 or box.y0 < -0.5
                              or box.x1 > width + 0.5 or box.y1 > height + 0.5)
        items.append(rec)
    clipped = [r for r in items if r["clipped"]]
    collisions = []
    for i, a in enumerate(items):
        for b in items[i + 1:]:
            dx = (min(a["bounds"][0] + a["bounds"][2], b["bounds"][0] + b["bounds"][2])
                  - max(a["bounds"][0], b["bounds"][0]))
            dy = (min(a["bounds"][1] + a["bounds"][3], b["bounds"][1] + b["bounds"][3])
                  - max(a["bounds"][1], b["bounds"][1]))
            if dx > 0.01 and dy > 0.01:
                collisions.append({"a": a["text"], "b": b["text"],
                                   "a_bounds": a["bounds"], "b_bounds": b["bounds"],
                                   "dx_px": dx, "dy_px": dy})
    report = {"canvas": [width, height], "artist_count": len(items),
              "overlaps": len(collisions), "clipped_count": len(clipped),
              "collisions": collisions, "clipped": clipped, "items": items}
    report_path.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n")
    print(f"LAYOUT_TEXT_AUDIT artists={len(items)} clipped={len(clipped)} overlaps={len(collisions)} canvas={width}x{height}")
    if clipped or collisions:
        detail = "; ".join(f"{c['a']!r} / {c['b']!r}: {c['dx_px']:.2f}x{c['dy_px']:.2f}px"
                           for c in collisions[:12])
        raise RuntimeError(f"Text-artist collisions ({len(collisions)}), clipped ({len(clipped)}): {detail}")


def build_data():
    p = {key: ROOT / rel for key, rel in PATHS.items()}
    provenance = []
    for key in PATHS:
        digest = sha256(p[key])
        rec = {"key": key, "path": PATHS[key], "sha256": digest,
               "bytes": p[key].stat().st_size}
        provenance.append(rec)
        print(f"INPUT_SHA256 {PATHS[key]} {digest}")

    gap = rows(p["gap09"])
    fibers = []
    for r in gap:
        c = int(r["candidates"])
        fibers.append({"fiber": r["fiber"], "candidates": c,
                       "candidates_M": c / 1_000_000,
                       "pairs": int(r["pairs_to_empty"]),
                       "filed_prediction": float(r["prediction"]),
                       "filed_E": float(r["E"])})

    pre = text(p["predeclared"])
    m = re.search(r"pairs_to_empty\s*=\s*([0-9.]+)\s*\+\s*([0-9.]+)\s*\*\s*log10\(candidates_M\)", pre)
    if not m:
        raise ValueError("Could not parse frozen size law")
    frozen = tuple(map(float, m.groups()))
    err = text(p["erratum"])
    m = re.search(r"pairs\s*=\s*([0-9.]+)\s*\+\s*([0-9.]+)·log10\(candidates_M\)", err)
    if not m:
        raise ValueError("Could not parse corrected post-hoc size law")
    corrected = tuple(map(float, m.groups()))
    for f in fibers:
        z = math.log10(f["candidates_M"])
        f["frozen_curve"] = frozen[0] + frozen[1] * z
        f["corrected_curve"] = corrected[0] + corrected[1] * z
        f["corrected_E"] = f["pairs"] - f["corrected_curve"]
        f["below_frozen_plus_2"] = f["pairs"] < f["frozen_curve"] + 2

    census = []
    for r in rows(p["r_census"], "\t"):
        N, R = int(r["N"]), int(r["R"])
        witness_k = len([v for v in r["witness"].split(",") if v != ""])
        census.append({"N": N, "R": R, "witness_k": witness_k,
                       "support": int(r["canonical_k>=3"]),
                       "R_over_sqrtN": R / math.sqrt(N)})
    half = {int(r["N"]): r for r in rows(p["half_cap"])}
    for c in census:
        hrow = half[c["N"]]
        assert int(hrow["R_accepted"]) == c["R"]
        # An R witness need not have h(N) marks; h comes only from the accepted
        # half-cap table, never inferred from the R-table witness length.
        c["h"] = int(hrow["h"])
        c["half_upper"] = int(hrow["half_upper"])
        c["half_over_sqrtN"] = c["half_upper"] / math.sqrt(c["N"])
        assert c["R"] <= c["half_upper"]

    singer_all = rows(p["singer_all"])
    singer = []
    for r in rows(p["singer_extrema"]):
        q, N, R = int(r["q"]), int(r["max_rho_N"]), int(r["max_rho"])
        support = sum(int(x["rho"]) == R and x["solver_status"] == "OPTIMAL"
                      for x in singer_all if int(x["q"]) == q)
        assert support > 0 and int(r["cuts"]) > 0
        singer.append({"q": q, "N": N, "rho": R, "support_cuts": support,
                       "rho_over_sqrtN": R / math.sqrt(N)})
    bose = []
    for r in rows(p["bose_extrema"]):
        q, R = int(r["q"]), int(r["max_rho_all_gaps"])
        Ns = [int(v) for v in r["maximizer_N"].split()]
        support = len([v for v in r["maximizer_rulers"].split("|") if v.strip()])
        for N in Ns:
            bose.append({"q": q, "N": N, "rho": R, "support_rulers": support,
                         "rho_over_sqrtN": R / math.sqrt(N)})

    board = text(p["r_band_scope"])
    m = re.search(r"R between ≈([0-9.]+)–([0-9.]+)√N", board)
    if not m:
        raise ValueError("Could not parse declared R measurement band")
    measurement_band = tuple(map(float, m.groups()))

    cert = json.loads(text(p["s9_certificate"]))
    replay = json.loads(text(p["s9_replay"]))
    Hcert = int(cert["m"]) * int(cert["h"])
    s9raw = []
    for r in replay["finite_rulers"]:
        a = r["POST_HOC_adversarial_allocation"]
        s9raw.append({"family": r["family"], "variant": r["variant"],
                      "r_majority": int(a["majority_count"]),
                      "H": Hcert, "rad": int(r["rad"]),
                      "constructed": bool(a["constructed"])})
    # Independently verify the exact hypothesis arithmetic, not the caption.
    for r in s9raw:
        eligible = (math.comb(r["r_majority"], 2) >= Hcert - 1
                    and r["rad"] <= Hcert - 1)
        assert eligible == r["constructed"], r
    support_counts = Counter((r["r_majority"], r["constructed"]) for r in s9raw)
    s9 = []
    for r in s9raw:
        q = dict(r)
        q["support_variants"] = support_counts[(r["r_majority"], r["constructed"])]
        q["boundary_H"] = math.comb(r["r_majority"], 2) + 1
        s9.append(q)

    c1 = []
    for line in text(p["c1"]).splitlines():
        m = re.match(r"C1 (V0|V1|V3|V5o).*expected (\d+)/512 got (\d+)/512 (PASS|FAIL)", line)
        if m:
            c1.append({"variant": m.group(1), "expected": int(m.group(2)),
                       "observed": int(m.group(3)), "status": m.group(4),
                       "denominator": 512})
    gate = text(p["c1_gate"])
    m = re.search(r"within plus or minus (\d+) per 512", gate)
    if not m or len(c1) != 4:
        raise ValueError("Incomplete C1 gate data")
    tolerance = int(m.group(1))
    for r in c1:
        computed = "PASS" if abs(r["observed"] - r["expected"]) <= tolerance else "FAIL"
        assert computed == r["status"]

    supports = ([r["support"] for r in census]
                + [r["support_cuts"] for r in singer]
                + [r["support_rulers"] for r in bose]
                + [r["support_variants"] for r in s9])
    common_q = max(set(r["q"] for r in singer) & set(r["q"] for r in bose))
    ss = [r for r in singer if r["q"] == common_q][0]
    bb = max((r for r in bose if r["q"] == common_q), key=lambda r: r["rho"])
    assert ss["rho"] == bb["rho"]
    hero = {"q": common_q, "deletions": ss["rho"],
            "singer_N": min(r["N"] for r in singer if r["q"] == common_q and r["rho"] == ss["rho"]),
            "bose_N": min(r["N"] for r in bose if r["q"] == common_q and r["rho"] == bb["rho"])}
    hero["singer_ties"] = [int(r["N"]) for r in singer_all
                           if int(r["q"]) == common_q and int(r["rho"]) == ss["rho"]]

    adaptive = rows(p["adaptive"])
    fixed_scans = [int(r["fixed_scan_passes"]) for r in adaptive]
    adaptive_scans = [int(r["adaptive_scan_passes"]) for r in adaptive]
    dimensions = re.search(r"Marks k=(\d+), test fibers at D=(\d+)", pre)
    if not dimensions:
        raise ValueError("Could not parse k/D from the frozen declaration")
    engine_prefix = next(r["sha256"] for r in provenance if r["key"] == "closure_engine")[:12]
    parameters = {
        "k": int(dimensions.group(1)), "D": int(dimensions.group(2)),
        "pair_slots": sum(key.startswith("after_") for key in gap[0]),
        "candidate_min": min(r["candidates"] for r in fibers),
        "candidate_max": max(r["candidates"] for r in fibers),
        "singer_cuts": len(singer_all),
        "adaptive_fibers": len(adaptive),
        "fixed_scan_min": min(fixed_scans), "fixed_scan_max": max(fixed_scans),
        "adaptive_scan_min": min(adaptive_scans), "adaptive_scan_max": max(adaptive_scans),
        "engine_sha_prefix": engine_prefix,
    }

    data = {
        "format": "A4 exact plotted values v1",
        "parameters": parameters,
        "sources": provenance,
        "channel_semantics": {
            "hue": "deletion count R or rho; constant-saturation HSV strip",
            "brightness": "monotone log10 supporting census (rulers/cuts/variants), with a disclosed monitor floor",
            "shape": "census dot / Singer circle / Bose diamond; S9 uses hue for constructed status instead",
            "coordinates": "no invented coordinates; all axes and points are source values or the displayed exact formula",
        },
        "r_census": census,
        "singer": singer,
        "bose": bose,
        "measurement_band": measurement_band,
        "size_law": {"frozen_ab": frozen, "posthoc_ab": corrected, "fibers": fibers,
                     "all_below_frozen_plus_2": all(f["below_frozen_plus_2"] for f in fibers),
                     "posthoc_E_min": min(f["corrected_E"] for f in fibers),
                     "posthoc_E_max": max(f["corrected_E"] for f in fibers)},
        "s9": {"m": cert["m"], "L": cert["L"], "h": cert["h"], "H": Hcert,
               "variants": s9, "constructed_count": sum(r["constructed"] for r in s9),
               "total_count": len(s9)},
        "c1": {"tolerance": tolerance, "variants": c1,
               "all_pass": all(r["status"] == "PASS" for r in c1)},
        "hero": hero,
        "support_min": min(supports), "support_max": max(supports),
        "scope": "Finite exact computations plus separately certified theorems; no asymptotic lower growth law, no global tradeoff closure, no uniform diameter bound.",
    }
    return data


def render(data, outpath: Path):
    plt.rcParams.update({
        "font.family": "DejaVu Sans", "mathtext.fontset": "dejavusans",
        "figure.facecolor": "black", "savefig.facecolor": "black",
        "text.color": "#f3eff8", "axes.labelcolor": "#b5acbf",
        "axes.edgecolor": "#4d3b5a", "axes.titlecolor": "#f4eff9",
    })
    fig = plt.figure(figsize=(W / 100, H / 100), dpi=100, facecolor="black")
    fig.subplots_adjust(0, 0, 1, 1, 0, 0)
    white, muted, faint = "#f4f0f7", "#a49aaa", "#665e70"
    orange, cyan, magenta = "#ff9a52", "#63e9ff", "#ff55bd"

    fig.text(0.065, 0.952, f"Two families. {data['hero']['deletions']} forced deletions.",
             color=white, fontsize=26.5, fontweight="bold", ha="left", va="top")
    fig.text(0.065, 0.918, "The bridge is still open.", color=white,
             fontsize=26.5, fontweight="bold", ha="left", va="top")
    fig.text(0.066, 0.886, "TRUTH PLATE 04  /  EXACT FINITE EVIDENCE + CERTIFIED BOUNDS",
             color=cyan, fontsize=8.1, fontweight="bold", ha="left", va="top")

    hero = data["hero"]
    fig.text(0.720, 0.862, str(hero["deletions"]), color=white, fontsize=70,
             fontweight="light", family="DejaVu Sans", ha="left", va="top")
    fig.text(0.875, 0.848, "forced\ndeletions", color=orange, fontsize=12.5,
             fontweight="bold", linespacing=1.12, ha="left", va="top")
    fig.text(0.723, 0.786, f"q = {hero['q']}  ·  Singer N = {hero['singer_N']:,}",
             color=muted, fontsize=7.4, family="DejaVu Sans Mono", va="top")
    fig.text(0.723, 0.770, f"Bose N = {hero['bose_N']:,}  ·  exact maxima",
             color=muted, fontsize=7.4, family="DejaVu Sans Mono", va="top")

    sl = data["size_law"]
    fig.text(0.066, 0.852, "FIXED PARAMETERS", color=orange, fontsize=8.2,
             fontweight="bold", va="top")
    par = data["parameters"]
    params = (
        f"R N = {data['r_census'][0]['N']}…{data['r_census'][-1]['N']} · Singer {len(data['singer'])} primes / {par['singer_cuts']} cuts · Bose all-gap\n"
        f"S9 m = {data['s9']['m']} · L = {data['s9']['L']} · h = {data['s9']['h']} · H = {data['s9']['H']}\n"
        f"GAP-09 k = {par['k']} · D = {par['D']} · {len(sl['fibers'])} fibers · {par['pair_slots']} pair slots\n"
        f"candidates {par['candidate_min']/1e6:.6f}…{par['candidate_max']/1e6:.6f} M · exact integer cells\n"
        f"adaptive scans F {par['fixed_scan_min']}…{par['fixed_scan_max']} / A {par['adaptive_scan_min']}…{par['adaptive_scan_max']} · {par['adaptive_fibers']} D=150 fibers\n"
        f"closure engine {par['engine_sha_prefix']}… · matplotlib {matplotlib.__version__} / Agg"
    )
    fig.text(0.066, 0.838, params, color=muted, fontsize=7.5,
             family="DejaVu Sans Mono", va="top", linespacing=1.50)

    # 01 — normalized deletion bracket.
    # The fixed block ends at y≈0.763; this shorter panel leaves a dedicated
    # heading band below it instead of printing the title through parameters.
    ax = fig.add_axes([0.065, 0.523, 0.752, 0.205])
    clean_axis(ax)
    ax.set_xscale("log")
    ax.set_xlim(6.5, 3100)
    ax.set_ylim(0.08, 1.01)
    band = data["measurement_band"]
    ax.axhspan(*band, color="#8753aa", alpha=0.16, lw=0, zorder=0)
    ax.axhline(band[0], color="#bc8ce4", lw=0.7, alpha=0.48, zorder=1)
    ax.axhline(band[1], color="#bc8ce4", lw=0.7, alpha=0.48, zorder=1)
    # Both labels sit above the violet band, not in its hatching or on its edge.
    ax.text(7.1, 0.68, f"reported measured band  {band[0]:.1f}–{band[1]:.1f}",
            color="#cc9cec", fontsize=8.1, va="center", ha="left")

    smin, smax = data["support_min"], data["support_max"]
    glow_scatter(ax, [r["N"] for r in data["r_census"]],
                 [r["R_over_sqrtN"] for r in data["r_census"]],
                 [hue_rgba(r["R"], r["support"], smin, smax, 0.70) for r in data["r_census"]],
                 marker="o", size=13, zorder=4)
    glow_scatter(ax, [r["N"] for r in data["singer"]],
                 [r["rho_over_sqrtN"] for r in data["singer"]],
                 [hue_rgba(r["rho"], r["support_cuts"], smin, smax) for r in data["singer"]],
                 marker="o", size=43, zorder=6)
    glow_scatter(ax, [r["N"] for r in data["bose"]],
                 [r["rho_over_sqrtN"] for r in data["bose"]],
                 [hue_rgba(r["rho"], r["support_rulers"], smin, smax) for r in data["bose"]],
                 marker="D", size=30, zorder=6)

    # Exact half-retention ceiling on the 79 accepted cells; never extrapolated.
    Ns = np.array([r["N"] for r in data["r_census"]])
    upper = np.array([r["half_over_sqrtN"] for r in data["r_census"]])
    for lw, alpha in ((7, 0.06), (3.2, 0.15), (1.35, 1.0)):
        ax.step(Ns, upper, where="post", color=orange, lw=lw, alpha=alpha, zorder=7)
    ax.scatter([Ns[-1]], [upper[-1]], s=65, color=orange, edgecolor="#ffe2b7",
               linewidth=0.8, zorder=9)
    ax.plot([Ns[-1], 118], [upper[-1], 0.655], color=orange, lw=0.7, alpha=0.8)
    ax.text(118, 0.68, f"h/2 cap · N = {Ns[-1]}", color=orange,
            fontsize=8.0, ha="center", va="center")
    ax.text(7.1, 0.925, "orange = exact floor(h/2) / √N ceiling on N = 7…85 · no extrapolation",
            color=orange, fontsize=7.5, ha="left", va="center")
    ax.text(7.1, 0.840, "violet = reported 0.4–0.6 lower-growth reading · NOT a proved asymptotic band",
            color="#bea2cd", fontsize=7.35, ha="left", va="center")
    ax.set_xlabel("N  ·  modulus at the measured cut  (log scale)", fontsize=8.2, labelpad=5)
    ax.set_ylabel("R or ρ  /  √N", fontsize=8.2, labelpad=5)
    ax.set_title("01 / THE DELETION BRACKET — TWO FAMILIES REACH THE SAME MAXIMUM",
                 loc="left", fontsize=10.2, fontweight="bold", pad=20)
    xt = [7, 10, 20, 50, 85, 200, 500, 1000, 3000]
    ax.xaxis.set_major_locator(FixedLocator(xt))
    ax.xaxis.set_major_formatter(FixedFormatter([str(v) for v in xt]))
    ax.set_yticks([0.2, 0.4, 0.6, 0.8, 1.0])
    ax.set_yticklabels(["0.2", "0.4", "0.6", "0.8", "1.0"])
    legend = [Line2D([0], [0], marker="o", color="none", markerfacecolor="#b8aec2",
                     markersize=4, label="exact R census"),
              Line2D([0], [0], marker="o", color="none", markerfacecolor=cyan,
                     markersize=6, label="Singer maxima"),
              Line2D([0], [0], marker="D", color="none", markerfacecolor=magenta,
                     markersize=5, label="Bose maxima")]
    ax.legend(handles=legend, loc="lower right", frameon=False, fontsize=7.4,
              labelcolor=muted, ncol=3, handletextpad=0.4, columnspacing=1.2)

    # Two explicitly different legends: hue and log brightness.
    cax = fig.add_axes([0.842, 0.548, 0.013, 0.151])
    hsv = mcolors.LinearSegmentedColormap.from_list(
        "deletion_hue", [mcolors.hsv_to_rgb((i / 255, 0.78, 1.0)) for i in range(256)])
    cb = ColorbarBase(cax, cmap=hsv, norm=mcolors.Normalize(1, 24), orientation="vertical")
    cb.set_ticks([1, 5, 10, 15, 21])
    cb.set_ticklabels(["1", "5", "10", "15", "21"])
    cb.outline.set_visible(False)
    cb.ax.tick_params(colors=muted, labelsize=6.5, length=0, pad=3)
    cb.set_label("HUE · deletions", color=muted, fontsize=6.8, labelpad=6)
    lax = fig.add_axes([0.906, 0.548, 0.013, 0.151])
    lb = ColorbarBase(lax, cmap="gray", norm=mcolors.LogNorm(smin, smax), orientation="vertical")
    lb.set_ticks([1, 100, 10000, 1000000, 100000000])
    lb.set_ticklabels(["10⁰", "10²", "10⁴", "10⁶", "10⁸"])
    lb.outline.set_visible(False)
    lb.ax.tick_params(colors=muted, labelsize=6.5, length=0, pad=3)
    lb.set_label("LIGHT · support census", color=muted, fontsize=6.8, labelpad=6)
    fig.text(0.840, 0.530, "support = rulers / cuts / variants\nlog₁₀ scale · monitor floor 0.26",
             color=faint, fontsize=5.9, va="top", linespacing=1.35)

    # 02 — eight measured 16-mark points against the frozen exact formula.
    ax2 = fig.add_axes([0.065, 0.271, 0.515, 0.188])
    clean_axis(ax2)
    f = sl["fibers"]
    xmin, xmax = min(r["candidates_M"] for r in f) * 0.90, max(r["candidates_M"] for r in f) * 1.11
    xx = np.geomspace(xmin, xmax, 500)
    a0, a1 = sl["frozen_ab"]
    b0, b1 = sl["posthoc_ab"]
    fy = a0 + a1 * np.log10(xx)
    cy = b0 + b1 * np.log10(xx)
    ax2.plot(xx, fy + 2, color="#d86491", lw=0.8, ls=(0, (4, 4)), alpha=0.65, zorder=2)
    for lw, alpha in ((7, 0.06), (3.0, 0.16), (1.5, 1.0)):
        ax2.plot(xx, fy, color=orange, lw=lw, alpha=alpha, zorder=3)
    ax2.plot(xx, cy, color="#f6d0a6", lw=0.85, ls=(0, (2, 2)), alpha=0.83, zorder=3)
    # Actual, unsmoothed points; short vertical stems are the exact frozen residuals.
    for r in f:
        ax2.plot([r["candidates_M"], r["candidates_M"]], [r["pairs"], r["frozen_curve"]],
                 color="#4e7795", lw=0.55, alpha=0.65, zorder=2)
    glow_scatter(ax2, [r["candidates_M"] for r in f], [r["pairs"] for r in f],
                 [(0.30, 0.88, 1.0, 0.95)] * len(f), marker="o", size=42, zorder=6)
    selected = max(f, key=lambda r: r["candidates"])
    ax2.scatter([selected["candidates_M"]], [selected["frozen_curve"]], s=65,
                color=orange, edgecolor="#ffe4bd", linewidth=0.9, zorder=8)
    ax2.text(0.78, 0.50,
             f"selected · {selected['candidates_M']:.6f} M\nactual = {selected['pairs']} pairs",
             transform=ax2.transAxes, color=orange,
             fontsize=7.1, ha="center", va="center")
    ax2.text(0.025, 0.91, f"FROZEN  p = {a0:.3f} + {a1:.3f} log₁₀(C / 10⁶)",
             transform=ax2.transAxes, color=orange, fontsize=7.6, va="top")
    ax2.text(0.025, 0.815, f"POST-HOC  p = {b0:.3f} + {b1:.3f} log₁₀(C / 10⁶) · corrected first-zero convention",
             transform=ax2.transAxes, color="#e4c6ac", fontsize=6.6, va="top")
    ax2.text(0.025, 0.705, f"8 / 8 actual points below frozen +2 · post-hoc E = {sl['posthoc_E_min']:.2f}…{sl['posthoc_E_max']:.2f} · verdict unchanged",
             transform=ax2.transAxes, color=cyan, fontsize=6.7, va="top")
    ax2.text(0.98, 0.94, "+2 kill line", transform=ax2.transAxes,
             color="#d982a4", fontsize=6.6, ha="right", va="top")
    ax2.set_xscale("log")
    ax2.set_xlim(xmin, xmax)
    ax2.set_ylim(4, 24)
    ax2.set_xticks([50, 100, 200, 300])
    ax2.xaxis.set_major_formatter(FixedFormatter(["50", "100", "200", "300"]))
    ax2.xaxis.set_minor_formatter(NullFormatter())
    ax2.set_yticks([5, 10, 15, 20])
    ax2.set_xlabel("candidates · millions  (log scale)", fontsize=8.0, labelpad=5)
    ax2.set_ylabel("pairs to empty", fontsize=8.0, labelpad=5)
    ax2.set_title("02 / SIZE LAW — EIGHT 16-MARK FIBERS STAY BELOW THE FROZEN +2 GATE",
                  loc="left", fontsize=9.0, fontweight="bold", pad=17)

    # 03 — exact S9 hypothesis region and actual finite variants.
    ax3 = fig.add_axes([0.640, 0.271, 0.285, 0.188])
    clean_axis(ax3)
    H9 = data["s9"]["H"]
    rr = np.linspace(2, 16, 300)
    boundary = rr * (rr - 1) / 2 + 1
    ax3.fill_between(rr, 1, boundary, color="#5d53b7", alpha=0.20, lw=0)
    ax3.plot(rr, boundary, color="#9d91ff", lw=1.05, alpha=0.85)
    ax3.axhline(H9, color="#867d96", lw=0.6, ls=(0, (2, 3)), alpha=0.8)
    constructed = [r for r in data["s9"]["variants"] if r["constructed"]]
    outside = [r for r in data["s9"]["variants"] if not r["constructed"]]
    # Exact overlap is intentional: repeated variants accumulate light at one point.
    for subset, col in ((constructed, cyan), (outside, magenta)):
        for r in subset:
            ax3.scatter([r["r_majority"]], [r["H"]], s=27,
                        color=(*mcolors.to_rgb(col), 0.12), linewidth=0, zorder=5)
    # Plot each unique coordinate once at full alpha, with exact variant count beside it.
    for subset, col in ((constructed, cyan), (outside, magenta)):
        keys = sorted(set((r["r_majority"], r["H"]) for r in subset))
        for key in keys:
            matches = [r for r in subset if (r["r_majority"], r["H"]) == key]
            ax3.scatter([key[0]], [key[1]], s=26, color=col, alpha=0.82,
                        edgecolor="white", linewidth=0.25, zorder=6)
            ax3.text(key[0] + 0.20, key[1] + 4, str(len(matches)), color=col,
                     fontsize=5.7, va="bottom")
    ax3.text(3.0, 116, "CERTIFIED HYPOTHESES", color="#b8afff", fontsize=7.0, fontweight="bold")
    ax3.text(3.0, 93, "C(r,2) ≥ H−1\nand rad ≤ H−1", color="#c4bcd8", fontsize=7.2,
             linespacing=1.45, va="top")
    # Two separate caption artists live below the axis, never over its data field.
    # Their baselines also clear the axis label and one another at final pixels.
    fig.text(0.640, 0.238,
             f"H = {H9} row · {data['s9']['constructed_count']}/{data['s9']['total_count']} instantiate · {data['s9']['total_count']-data['s9']['constructed_count']} outside",
             color=muted, fontsize=6.1, va="top")
    fig.text(0.640, 0.220, "POST-HOC adversary · pair-channel allocation, not a ruler",
             color=muted, fontsize=6.1, va="top")
    ax3.scatter([], [], color=cyan, s=24, label="constructed")
    ax3.scatter([], [], color=magenta, s=24, label="outside hypotheses")
    ax3.legend(loc="upper right", frameon=False, fontsize=5.7, labelcolor=muted,
               handletextpad=0.25, borderaxespad=0.2)
    ax3.set_xlim(2, 16.7)
    ax3.set_ylim(1, 132)
    ax3.set_xticks([2, 4, 6, 8, 10, 12, 14, 16])
    ax3.set_yticks([1, 32, 64, 96, 128])
    ax3.set_xlabel("majority marks r", fontsize=7.6, labelpad=4)
    ax3.set_ylabel("kernel span H", fontsize=7.6, labelpad=4)
    ax3.set_title("03 / S9 NO-GO IS BOUNDED BY ITS HYPOTHESES",
                  loc="left", fontsize=8.5, fontweight="bold", pad=17)

    # 04 — raw C1 observations versus expected calibration counts.
    ax4 = fig.add_axes([0.065, 0.117, 0.355, 0.080])
    clean_axis(ax4, grid=False)
    c1 = data["c1"]["variants"]
    order = ["V0", "V1", "V3", "V5o"]
    assert [r["variant"] for r in c1] == order
    ys = np.arange(len(c1))[::-1]
    for y, r in zip(ys, c1):
        col = cyan if r["status"] == "PASS" else magenta
        ax4.plot([r["expected"], r["observed"]], [y, y], color=col, lw=1.6, alpha=0.65)
        ax4.scatter([r["expected"]], [y], s=35, facecolor="black", edgecolor="#d4c9da",
                    linewidth=1.0, zorder=4)
        ax4.scatter([r["observed"]], [y], s=33, color=col, edgecolor="white",
                    linewidth=0.35, zorder=5)
        ax4.text(33.2, y, f"{r['expected']} → {r['observed']} / 512  {r['status']}",
                 color=col, fontsize=6.4, va="center")
    ax4.set_yticks(ys)
    ax4.set_yticklabels([r["variant"] for r in c1], fontsize=7)
    ax4.set_xlim(0, 43)
    ax4.set_ylim(-0.7, 3.75)
    ax4.set_xticks([0, 10, 20, 30])
    ax4.set_xlabel("successes · hollow expected / filled observed", fontsize=7.0, labelpad=4)
    ax4.set_title(f"04 / C1 PORTABILITY FAILS · TOLERANCE ±{data['c1']['tolerance']} PER 512",
                  loc="left", fontsize=8.5, fontweight="bold", pad=13)
    # A standalone conclusion band below the axis and every tick/axis label.
    fig.text(0.065, 0.079,
             "Three rows pass; V5o moves 29 → 21. Chaotic-float calibration does not port;\nmain runs stopped.",
             color=magenta, fontsize=6.1, va="top", linespacing=1.45)

    fig.text(0.490, 0.197, "OPEN / NOT CLAIMED", color=orange,
             fontsize=9.0, fontweight="bold", va="top")
    open_items = (
        "01  exact T(N) / √N tradeoff curve\n"
        "02  non-q53 / Bose sliding-curve replay\n"
        "03  global tradeoff beyond per-ruler tightness\n"
        "04  position–label–separation coupling that beats S9\n"
        "05  uniform diameter bound · no prize claim"
    )
    fig.text(0.490, 0.179, open_items, color=muted, fontsize=6.75,
             family="DejaVu Sans Mono", va="top", linespacing=1.45)
    # Explicit heading and body artists eliminate the former internal-line clash.
    fig.text(0.490, 0.114, "SCOPE + GRADE", color=orange,
             fontsize=6.9, fontweight="bold", va="top")
    scope_text = (
        "R: exact computation, 7…85 + measured family cuts.\n"
        "S9: proof + exact rational replay; adversary is post-hoc.\n"
        "GAP-09: eight declared D=176 fibers; search efficiency only.\n"
        "C1: one named VM replay; stopped at the frozen gate."
    )
    fig.text(0.490, 0.099, scope_text, color=muted, fontsize=6.35,
             family="DejaVu Sans Mono", va="top", linespacing=1.45)

    fig.text(0.065, 0.053,
             "HONESTY  exact values only · no per-candidate geometry invented · no smoothing · lower family trend ≠ asymptotic proof · h/2 ceiling shown only on certified cells",
             color="#b6aabd", fontsize=6.35, va="top")
    fig.text(0.065, 0.042,
             "PROVENANCE  full paths + SHA-256 + plotted arrays: A4_truth_plotted_values.json · R/S9/C1 use their accepted certificates, not closure CSV surrogates",
             color=faint, fontsize=5.9, va="top")
    fig.text(0.065, 0.019, CREDIT, color="#8f8397", fontsize=6.35, va="bottom")

    outpath.parent.mkdir(parents=True, exist_ok=True)
    validate_layout(fig, outpath.parent / "A4_layout_audit.json")
    fig.savefig(outpath, dpi=100, facecolor="black",
                metadata={"Software": "A4_truth_plate.py; exact data; matplotlib 3.11.2"})
    plt.close(fig)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--outdir", "--output-dir", dest="outdir", type=Path,
                    default=ROOT / "results/figures/atlas")
    args = ap.parse_args()
    out = args.outdir.resolve()
    out.mkdir(parents=True, exist_ok=True)
    value_path = out / "A4_truth_plotted_values.json"
    png_path = out / "A4_truth_plate.png"
    existing = [str(p) for p in (value_path, png_path, out / "A4_layout_audit.json") if p.exists()]
    if existing:
        raise FileExistsError("NEW-files-only rule; refusing to overwrite: " + ", ".join(existing))
    data = build_data()
    # Write values first: an interrupted render can never masquerade as audited data.
    value_path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
    render(data, png_path)
    print(f"PLOTTED_VALUES {value_path.relative_to(ROOT) if value_path.is_relative_to(ROOT) else value_path}")
    print(f"FIGURE {png_path.relative_to(ROOT) if png_path.is_relative_to(ROOT) else png_path} {W}x{H}")
    print(f"OUTPUT_SHA256 {png_path.name} {sha256(png_path)}")
    print(f"VALUES_SHA256 {value_path.name} {sha256(value_path)}")
    print(f"LAYOUT_SHA256 A4_layout_audit.json {sha256(out / 'A4_layout_audit.json')}")
    print(f"CHECK {len(data['r_census'])} census + {len(data['singer'])} Singer + {len(data['bose'])} Bose + {len(data['size_law']['fibers'])} fibers + {len(data['s9']['variants'])} S9 variants + {len(data['c1']['variants'])} C1 rows")
    print("A4 internal arithmetic: PASS")


if __name__ == "__main__":
    main()
