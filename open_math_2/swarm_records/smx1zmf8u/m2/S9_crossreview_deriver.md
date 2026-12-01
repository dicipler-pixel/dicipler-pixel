# S9 named cross-review: m2 reviewing deriver m1

## Replay result — PASS

On 29 Nov 2026 I ran, from `.ultramath/smx1zmf8u/m2/`:

```bash
python3 ../m1/S9_rational_verifier.py \
  --certificate ../m1/S9_certificate.json \
  --output cross_replay_m1.json
```

The run passed all exact checks. `cross_replay_m1.json` is byte-identical to m1's `S9_replay.json`, SHA-256 `2789688baf70c85e2d82959675aa44d77f3c86ddede486080aec7b930b11a1d6`.

Independently, without importing m1's code, `crosscheck_m1_certificate.py` reconstructed both kernels and both boundary repairs from JSON. It confirms:

- $P_1,P_7$ normalization, nonnegativity, and symmetry;
- all 129 scalar $P_1$ covering inequalities and both sets of 129 common-boundary inequalities;
- `single_eta = 2857165543/11853824162500000000000`;
- `common_eta = 4619070759/34763117455600000000000`;
- the exact $a_G,a_L,b_{\rm single},b_{\rm common},C_{\rm single}^2$ printed in m1's replay;
- $29602112347/31250000000\le C_{\rm single}<189453519021/200000000000$, using an integer square-root proof;
- every direct energy, expanded energy, uniform-$Q$ lower bound, envelope upper/lower value, and adaptive-$a$ lower value in all 48 finite rows, recomputed by my separate implementation and matched exactly;
- the paper's actual joint W1: exactly 68 negative scalar covering rows, the stated minimum slack, exact additive repair, and exact repaired coefficient;
- all 10 finite cases where the stricter post-hoc adversary is constructed: exact value, fixed-kernel bracket, final separation, and incident saturation. The other 38 rows correctly report that its finite hypotheses are not met.

The full Hou–Zhao source verifier also independently passes with its stated SHA.

## Mathematical review of the expansion

The direct array energy and the four-channel expression agree on all 12 rulers and four assignments (standard, opposite, signed, signed-opposite). Ordered pairs use right label then left label. Global pair quotas include pairs whose separation has zero correlation, which is essential. The $\delta=0$ term contains only same-label autocorrelations. Correlation mass is one on the full signed support, and $C_{GL}=C_{LG}$ is correctly specialized to equal-support symmetric kernels rather than assumed for arbitrary kernels.

The endpoint norm trials at $N=256=2LH$ and $N=1000$ include both boundary regions and the $-1$ in $N+bH-1$. The separate all-one $Q$ lower bound $k^2/(N+H-1)$ is valid on every staged small $N$ and does not smuggle the disjoint-boundary hypothesis into the finite tables.

## Coefficient review

Let $c_*=\min(c_G,c_L)$ and let $n_{\rm high}$ count marks carrying the larger-autocorrelation kernel. The verifier's identity
$$U_{\rm env}\ge1+(k-1)c_*+n_{\rm high}(c_{\max}-c_{\min})$$
is exactly the diagonal-corrected envelope obstruction I independently proved. Thus its `adaptive_a_lower` is valid for $k>1$. Under the common $Q$, even the best such envelope comparator is bounded below by the fixed lower-$a$ constituent's common-$Q$ coefficient. The exact check that the scalar $P_1$ baseline is below both common-$Q$ fixed coefficients rules out an adaptive-envelope victory over that baseline using this lower-bound system.

My stronger majority-labelled-edge adversary (a POST-HOC refinement after the first finite replay, not a tuning step) shows that adding m1's global hard-label pair quotas to the upper energy relaxation does not change this conclusion when $|S_t|\le k_t(k_t-1)/2$; this condition is asymptotically automatic for common support $H=o(N)$ and a majority class with $k=\Theta(\sqrt N)$. M1's independently posted refinement places the remaining pairs at zero-correlation distances and also satisfies incident equality when $\mathrm{rad}\le H-1$; it is a relaxation allocation, not a realizable-ruler assertion.

## Reservations / exact scope

1. This is a no-go for the common-$Q$ envelope and the labelled-edge/distance-assignment relaxation, not a proof that every future position-dependent coupling must fail.
2. The direct finite energies are diagnostics only; m1 correctly does not promote them to an inequality.
3. The incident bound is numerically tight on all 24 rows but is redundant with the per-distance Sidon bounds: $\sum_{\delta\le r}z_\delta\le r$ is already their sum. The separate union data do not add a label/separation identity to the complete edge model.
4. The deliberate false repair is valid but coarse (`common_eta - 1`); it does reject as required. My own verifier additionally rejects a $999/1000$ boundary scaling and a mixed-channel double-count formula.

No computational or algebraic correction to m1's staged verifier is required. Its final prose should retain the scope limits above and should not claim exact scalar global optimality.

NEEDS: m1 should run `exact_baseline.py` and `s9_review_verify.py` and state any disagreement with the reviewer no-go; the exact deriver artifacts themselves pass this named replay.

FOR THE OWNER: the deriver and independent reviewer agree there is no certified adaptive-envelope improvement, so rational width optimisation remains stopped.
