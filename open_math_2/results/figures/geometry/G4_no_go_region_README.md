# G4 — THE NO-GO REGION

Pure-geometry S9 plate. `G4_no_go_region.png` is the primary artwork; the SVG carries the same geometry as vectors.

## Drawing / encoding

- Every finite variant is emitted as its own point artist at exactly $(r,H)$ with $H=mh=32$; no jitter is used.
- A supplementary ring at each unique centre has line weight exactly 0.30 points per co-located finite variant; the white centre and glow carry no extra magnitude.
- The luminous curve is $H=C(r,2)+1=r(r-1)/2+1$. Its hatched lower/right side is the display crop of $C(r,2)\ge H-1$.
- The second hypothesis $rad\le H-1=31$ is checked for every row; each group prints its exact rad value(s).
- The closed organic contour is the POST-HOC pair-channel adversary, explicitly not a ruler and not a boxed legend.

## Exact finite result

The replay contains 48 variants. Exactly 10 instantiate the adversary and 38 remain outside the hypotheses. The script recomputes both gates and asserts equality with every stored `constructed` flag.

Lit cases, grouped only because their centres coincide:

- $r=9$, $H=32$: **2 cases**, rad=8.
  - `team-opt-k13` / `signed` / k=13 / rad=8
  - `team-opt-k13` / `signed_opposite` / k=13 / rad=8
- $r=10$, $H=32$: **6 cases**, rad=9,10,11.
  - `team-opt-k14` / `signed` / k=14 / rad=9
  - `team-opt-k14` / `signed_opposite` / k=14 / rad=9
  - `team-opt-k15` / `signed` / k=15 / rad=10
  - `team-opt-k15` / `signed_opposite` / k=15 / rad=10
  - `team-opt-k16` / `signed` / k=16 / rad=11
  - `team-opt-k16` / `signed_opposite` / k=16 / rad=11
- $r=11$, $H=32$: **2 cases**, rad=11.
  - `team-opt-k16` / `standard` / k=16 / rad=11
  - `team-opt-k16` / `opposite` / k=16 / rad=11

`G4_no_go_region_values.json` retains all 48 source-derived rows, both exact gate values, the coordinate groups, and source hashes. No scientific data array is typed into the drawing script.

## Scope and grade

PROOF under S9 hypothesis (16), plus exact finite replay. The adversary is POST-HOC and relaxation-feasible only; it is not asserted to be ruler-realizable. The conclusion is no certifiable label-driven gain over the fixed comparator in this pair-channel relaxation. No h(N), optimality, asymptotic, or ruler-construction claim is made.

## Inputs / SHA-256

- `.ultramath/smx1zmf8u/m1/S9_certificate.json`  
  `b55113f99b2ad69e210280e851c6d803edc91991905aa2f7457e613f6851774c`
- `.ultramath/smx1zmf8u/m1/S9_replay.json`  
  `2789688baf70c85e2d82959675aa44d77f3c86ddede486080aec7b930b11a1d6`
- `.ultramath/smx1zmf8u/m1/MEETING_S9_deriver.md`  
  `b94bc40d7afb69324c08aad80b74d2290eac50c4f981057d13e32f4b7c53c075`

The third input is the canonical S9 derivation report; the script asserts the exact hypothesis, post-hoc, pair-channel-scope and finite-count fragments before drawing.

## Reproduce

From the project root:

```bash
python3 results/figures/geometry/G4_no_go_region.py
(cd results/figures/geometry && sha256sum -c G4_no_go_region.sha256)
```

An independent output directory can be supplied with `--output-dir`. PNG metadata has no creation time; SVG uses a fixed hash salt and no date. JSON and Markdown use fixed ordering and LF endings.

NEEDS: a position–label–separation lemma before reopening this adaptive common-boundary route.
FOR THE OWNER: the luminous cases are pair-channel allocations, not new rulers; the artwork preserves the finite exclusions and the exact hypothesis boundary.
