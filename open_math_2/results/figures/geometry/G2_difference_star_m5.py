#!/usr/bin/env python3
"""G2 — THE DIFFERENCE STAR: exact radial geometry for Singer/Bose q=59.

One radial segment per unordered mark pair; its radius is the integer
separation. The index ring is explicitly not a mark-value scale. No axes,
ticks, grids, chart frames, keyed legend, optimisation or asymptotic claim.
"""
from __future__ import annotations

import argparse
import collections
import hashlib
import itertools
import json
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.lines import Line2D
from matplotlib.patches import Circle

SOURCE = Path("results/run_orders_v1_1/SINGER_BOSE_HOLDOUT/holdout_rulers.json")
STEM = "G2_difference_star_m5"
DPI = 200
BG = "#03050b"
INK = "#e9fbff"
MUTED = "#8da6b8"
DIM = "#506777"
COLOURS = {"singer": ("#55dcff", "#69a1ff"), "bose": ("#ff72bd", "#ffab6b")}


def project_root() -> Path:
    for parent in Path(__file__).resolve().parents:
        if (parent / SOURCE).is_file():
            return parent
    raise FileNotFoundError(f"Cannot find project root containing {SOURCE}")


def sha256(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def load_ruler(raw: dict, family: str) -> dict:
    found = [record for record in raw[family] if record.get("q") == 59]
    if len(found) != 1:
        raise ValueError(f"Expected exactly one {family} q=59 ruler; found {len(found)}")
    record = found[0]
    marks = record["marks"]
    k = len(marks)
    assert record["k"] == k
    assert all(type(x) is int for x in marks)
    assert marks[0] == 0 and marks[-1] == record["D"]
    assert all(a < b for a, b in zip(marks, marks[1:]))
    pairs = []
    for ordinal, (i, j) in enumerate(itertools.combinations(range(k), 2)):
        distance = marks[j] - marks[i]
        theta = math.pi / 2 - 2 * math.pi * (ordinal + 0.5) / (k * (k - 1) / 2)
        pairs.append({
            "ordinal": ordinal,
            "i": i,
            "j": j,
            "left": marks[i],
            "right": marks[j],
            "d": distance,
            "theta": theta,
            "x": distance * math.cos(theta),
            "y": distance * math.sin(theta),
        })
    census = collections.Counter(pair["d"] for pair in pairs)
    assert len(pairs) == k * (k - 1) // 2
    assert len(census) == len(pairs), f"{family}: repeated ruler distance"
    assert max(census.values()) == 1
    return {"record": record, "marks": marks, "k": k, "D": marks[-1],
            "pairs": pairs, "census": census}


def write_new_text(path: Path, text: str) -> None:
    with path.open("x", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


def glow_line(ax, end, colour: str) -> None:
    """Emphasise an already represented pair without inventing geometry."""
    for width, alpha in ((6.0, 0.025), (2.8, 0.07), (0.9, 0.88)):
        ax.add_line(Line2D([0, end[0]], [0, end[1]], color=colour,
                           linewidth=width, alpha=alpha, solid_capstyle="round",
                           zorder=4))


def draw_star(fig, bounds, ruler, family, common_D):
    k, D, pairs = ruler["k"], ruler["D"], ruler["pairs"]
    bright, warm = COLOURS[family]
    ax = fig.add_axes(bounds, facecolor=BG)
    ax.set_axis_off()
    ax.set_aspect("equal", adjustable="box")
    lim = common_D * 1.155
    ax.set_xlim(-lim, lim)
    ax.set_ylim(-lim, lim)

    # Every radial segment starts at zero. Its endpoint radius is exactly d.
    segments = [((0.0, 0.0), (p["x"], p["y"])) for p in pairs]
    cmap = LinearSegmentedColormap.from_list(
        f"{family}_separation", ["#6068ff", bright, "#78ffd9", "#fff2b0"])
    colours = [cmap((p["d"] - 1) / (common_D - 1)) for p in pairs]
    rays = LineCollection(segments, colors=colours, linewidths=0.31,
                          alpha=0.38, capstyle="round", zorder=2)
    ax.add_collection(rays)

    # A separate, plainly named index ring: vertices are ranks, not coordinates.
    ax.add_patch(Circle((0, 0), D, fill=False, edgecolor=bright,
                        linewidth=0.75, alpha=0.22, zorder=1))
    vertices = []
    for i in range(k):
        angle = math.pi / 2 - 2 * math.pi * i / k
        vertices.append((D * math.cos(angle), D * math.sin(angle)))
    xs, ys = zip(*vertices)
    ax.scatter(xs, ys, s=12.0, facecolors=BG, edgecolors=bright,
               linewidths=0.85, alpha=0.95, zorder=6)
    ax.scatter(xs, ys, s=2.3, color=INK, alpha=0.95, linewidths=0, zorder=7)

    longest = next(p for p in pairs if p["d"] == D)
    glow_line(ax, (longest["x"], longest["y"]), warm)
    ax.text(longest["x"] * 1.035, longest["y"] * 1.035,
            f"longest radius {D:,}\n{longest['left']:,} ↔ {longest['right']:,}",
            color=INK, fontsize=6.8, ha="left" if longest["x"] >= 0 else "right",
            va="bottom" if longest["y"] >= 0 else "top", linespacing=1.28,
            zorder=8)

    smallest_d = min(ruler["census"])
    smallest = next(p for p in pairs if p["d"] == smallest_d)
    # The tiny shortest radius is identified without enlarging its geometry.
    ax.text(-0.98 * common_D, -1.095 * common_D,
            f"shortest radius {smallest_d:,}  ·  marks {smallest['left']:,} ↔ {smallest['right']:,}",
            color=MUTED, fontsize=6.8, ha="left", va="center")
    ax.text(0.98 * common_D, -1.095 * common_D,
            f"{k} equally spaced index vertices  ·  ring radius = D = {D:,}",
            color=DIM, fontsize=6.5, ha="right", va="center")
    return ax


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path,
                        default=Path("results/figures/geometry"),
                        help="Fresh destination; existing outputs are never overwritten")
    args = parser.parse_args()
    root = project_root()
    source_raw = (root / SOURCE).read_bytes()
    source_sha = sha256(source_raw)
    print(f"INPUT {SOURCE.as_posix()} SHA-256 {source_sha}")
    source = json.loads(source_raw)
    rulers = {family: load_ruler(source, family) for family in ("singer", "bose")}
    common_D = max(r["D"] for r in rulers.values())

    matplotlib.rcParams.update({
        "font.family": "DejaVu Sans",
        "figure.facecolor": BG,
        "savefig.facecolor": BG,
        "savefig.edgecolor": BG,
        "svg.hashsalt": STEM,
    })
    fig = plt.figure(figsize=(18, 12), dpi=DPI, facecolor=BG)
    fig.text(0.045, 0.935, "THE DIFFERENCE STAR", color=INK,
             fontsize=31, fontweight="bold", ha="left", va="center")
    fig.text(0.045, 0.891, "Every mark pair leaves one ray. No distance repeats.",
             color="#94eaff", fontsize=16, ha="left", va="center")
    fig.text(0.045, 0.851,
             "ENCODING  radius = separation in mark units  ·  angle = lexicographic pair order (not magnitude)  ·  hue = separation",
             color=INK, fontsize=9.7, ha="left", va="center")
    fig.text(0.045, 0.824,
             "The outer circles are index rings: equally spaced rank vertices, not ruler coordinates. Both stars use the same radius scale.",
             color=MUTED, fontsize=8.4, ha="left", va="center")

    bounds = {"singer": [0.025, 0.210, 0.455, 0.583],
              "bose": [0.520, 0.210, 0.455, 0.583]}
    for family, x, label in (("singer", 0.045, "I"), ("bose", 0.540, "II")):
        r = rulers[family]
        n, unique = len(r["pairs"]), len(r["census"])
        fig.text(x, 0.790, f"{label}   {family.upper()}  q = 59",
                 color=COLOURS[family][0], fontsize=13, fontweight="bold",
                 ha="left", va="center")
        fig.text(x, 0.762,
                 f"{r['k']} marks  ·  span D = {r['D']:,}  ·  {n:,} unordered pairs",
                 color=INK, fontsize=9.2, ha="left", va="center")
        fig.text(x, 0.200,
                 f"{n:,} rays  /  {unique:,} distinct distances  /  maximum multiplicity = 1",
                 color=COLOURS[family][0], fontsize=9.0, ha="left", va="center")
        draw_star(fig, bounds[family], r, family, common_D)

    fig.text(0.045, 0.178,
             "HONESTY / SCOPE  Exact finite integer enumeration of the two supplied q=59 mark lists; the rings carry rank only, and rotation carries no measured magnitude.",
             color=INK, fontsize=8.0, ha="left", va="center")
    fig.text(0.045, 0.151,
             "GRADE  COMPUTATION (source-derived, independently re-counted here)  ·  no h(N), optimality, asymptotic, construction-validity or comparative-performance claim.",
             color=MUTED, fontsize=7.8, ha="left", va="center")
    fig.text(0.045, 0.116,
             "Credit: Jeromie Beasley — gap-conditioned (‘where the marks sit’) rows · moving cut · Face Lab · One Tree · One Ball · Sidon Reciprocal Atlas",
             color="#acc6d7", fontsize=7.5, ha="left", va="center")
    fig.text(0.045, 0.083, f"INPUT  {SOURCE.as_posix()}",
             color=MUTED, fontsize=7.0, family="DejaVu Sans Mono", ha="left", va="center")
    fig.text(0.045, 0.059, f"SHA-256  {source_sha}",
             color=MUTED, fontsize=7.0, family="DejaVu Sans Mono", ha="left", va="center")
    fig.text(0.045, 0.031,
             "Every pair endpoint and every exact integer census is recorded in the companion audit JSON. Black ground; no ruled frame, axes, ticks, grid or keyed legend.",
             color=DIM, fontsize=6.7, ha="left", va="center")

    outdir = root / args.output_dir if not args.output_dir.is_absolute() else args.output_dir
    outdir.mkdir(parents=True, exist_ok=True)
    png = outdir / f"{STEM}.png"
    audit_path = outdir / f"{STEM}_audit.json"
    caption_path = outdir / f"{STEM}.md"
    manifest_path = outdir / f"MANIFEST_{STEM}.sha256"
    for path in (png, audit_path, caption_path, manifest_path):
        if path.exists():
            raise FileExistsError(f"Refusing to overwrite {path}")

    fig.savefig(png, dpi=DPI, facecolor=BG, edgecolor=BG,
                metadata={"Software": STEM},
                pil_kwargs={"compress_level": 9, "optimize": False})
    plt.close(fig)
    png_raw = png.read_bytes()
    png_sha = sha256(png_raw)
    print(f"OUTPUT {png.relative_to(root).as_posix()} SHA-256 {png_sha}")

    audit = {
        "schema": "G2-difference-star-audit-v1",
        "plate": "G2 — THE DIFFERENCE STAR",
        "inputs": [{"path": SOURCE.as_posix(), "sha256": source_sha}],
        "geometry": {
            "units": "integer mark units",
            "ray_rule": "for pair ordinal t among N lexicographically ordered (i,j) pairs, theta=pi/2-2*pi*(t+0.5)/N and endpoint=(d*cos(theta),d*sin(theta))",
            "radius_rule": "Euclidean endpoint radius equals right_mark-left_mark exactly in model coordinates",
            "angle_rule": "pair order only; carries no magnitude",
            "common_panel_D": common_D,
            "index_ring_rule": "for rank i among k, theta=pi/2-2*pi*i/k and vertex=D*(cos(theta),sin(theta)); equal vertex angles encode rank only",
            "png_sha256": png_sha,
        },
        "panels": [],
    }
    for family in ("singer", "bose"):
        r = rulers[family]
        ds = sorted(r["census"])
        audit["panels"].append({
            "family": family,
            "source_family": r["record"]["family"],
            "q": 59, "k": r["k"], "D": r["D"], "marks": r["marks"],
            "pair_count": len(r["pairs"]),
            "distinct_distance_count": len(ds),
            "maximum_multiplicity": max(r["census"].values()),
            "shortest": sorted((p["left"], p["right"], p["d"]) for p in r["pairs"] if p["d"] == ds[0]),
            "longest": sorted((p["left"], p["right"], p["d"]) for p in r["pairs"] if p["d"] == ds[-1]),
            "distance_census": [{"distance": d, "multiplicity": r["census"][d]} for d in ds],
            "index_vertices": [
                {"i": i, "theta": math.pi / 2 - 2 * math.pi * i / r["k"],
                 "x": r["D"] * math.cos(math.pi / 2 - 2 * math.pi * i / r["k"]),
                 "y": r["D"] * math.sin(math.pi / 2 - 2 * math.pi * i / r["k"])}
                for i in range(r["k"])
            ],
            "rays": r["pairs"],
        })
    audit_text = json.dumps(audit, indent=2, ensure_ascii=False, sort_keys=True) + "\n"
    write_new_text(audit_path, audit_text)
    audit_sha = sha256(audit_text.encode("utf-8"))
    print(f"OUTPUT {audit_path.relative_to(root).as_posix()} SHA-256 {audit_sha}")

    singer, bose = rulers["singer"], rulers["bose"]
    code_path = Path("results/figures/geometry") / f"{STEM}.py"
    caption = f"""# G2 — The Difference Star

![The Difference Star]({STEM}.png)

Two unframed radial fields show every unordered pair of the supplied Singer and Bose q=59 rulers. **The drawing is the datum:** each ray starts at the common centre and its Euclidean radius is the exact positive difference between two marks in integer mark units. Rotation separates pairs in lexicographic `(i,j)` order and carries no magnitude. The two panels share one radius scale.

- **Singer q=59:** {singer['k']} marks, span D={singer['D']:,}, {len(singer['pairs']):,} rays and {len(singer['census']):,} distinct positive distances.
- **Bose q=59:** {bose['k']} marks, span D={bose['D']:,}, {len(bose['pairs']):,} rays and {len(bose['census']):,} distinct positive distances.
- Exhaustive integer re-enumeration gives maximum distance multiplicity **1** in each ruler. No repeated-distance ray exists.
- The equally spaced dots on each outer circle are **rank-index vertices**, not ruler coordinates and not angular measurements. The circle radius is D; exact vertex and ray coordinates are in `{STEM}_audit.json`.
- The brightest ray is the diameter pair `(0,D)`. The shortest pair is named beside each shape without altering its true, tiny radius. Hue redundantly follows separation; it is not a second numerical scale.

**Input (full digest, also printed by the generator and on the artwork):**

`{SOURCE.as_posix()}`  
SHA-256 `{source_sha}`

**Scope and grade: exact finite integer COMPUTATION.** The generator validates normalisation and strictly increasing integer marks, enumerates all pairs and checks the distance census. It does not independently prove the Singer/Bose constructions, global optimality, an asymptotic statement, or any h(N) statement. Angle is merely an ordered register; the index ring is not a wrapped ruler.

**Deterministic outputs:** PNG ({png_sha}); audit JSON ({audit_sha}). No timestamps, hand-copied mark arrays, random layout or adaptive sampling are used. Existing destination outputs are refused rather than overwritten.

**Independent byte reproduction (from the repository root, using a fresh directory):**

```sh
python3 {code_path.as_posix()} --output-dir .scratch/{STEM}_rerun
sha256sum {code_path.parent.as_posix()}/{STEM}.png .scratch/{STEM}_rerun/{STEM}.png
sha256sum {code_path.parent.as_posix()}/{STEM}_audit.json .scratch/{STEM}_rerun/{STEM}_audit.json
cmp {code_path.parent.as_posix()}/{STEM}.png .scratch/{STEM}_rerun/{STEM}.png
cmp {code_path.parent.as_posix()}/{STEM}_audit.json .scratch/{STEM}_rerun/{STEM}_audit.json
```

The caption and manifest are deterministic as well. `MANIFEST_{STEM}.sha256` covers all three generated data products; the generator is delivered separately beside them.

NEEDS: Independent hall review of the rendered image and a fresh-directory byte comparison; this agent checked the integer enumeration and local rerun.
FOR THE OWNER: Singer and Bose now stand side by side as pure geometry—one true-radius ray per pair, with no frame, axes or chart. The absent repeated radii state the finite Golomb property directly, with no optimality or asymptotic claim.
"""
    write_new_text(caption_path, caption)
    caption_sha = sha256(caption.encode("utf-8"))
    print(f"OUTPUT {caption_path.relative_to(root).as_posix()} SHA-256 {caption_sha}")
    lines = [f"{sha256((outdir / name).read_bytes())}  {name}" for name in
             (png.name, audit_path.name, caption_path.name)]
    write_new_text(manifest_path, "\n".join(lines) + "\n")
    print(f"OUTPUT {manifest_path.relative_to(root).as_posix()} SHA-256 {sha256(manifest_path.read_bytes())}")
    for family in ("singer", "bose"):
        r = rulers[family]
        print(f"CENSUS {family} q=59 k={r['k']} D={r['D']} pairs={len(r['pairs'])} distinct={len(r['census'])} maximum_multiplicity={max(r['census'].values())}")


if __name__ == "__main__":
    main()
