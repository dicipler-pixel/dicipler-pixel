# Erdős problem 30 (Sidon sets), upper-bound constant: what I verified, and what remains

*All numbers below are produced by `run_all.sh` in this directory; the raw output is
`results.txt`. Nothing in this file is a proof of the Erdős conjecture, and I do not claim
one.*

## 0. The quantity the whole question is about

Write `D_k` for the minimal diameter of a `k`-element Sidon set, and

```
b_inf := limsup_{k->inf} (k^2 - D_k) / k^{3/2}          (0 <= b_inf by Singer)
```

`b_inf` is the honest measure of the `N^{1/4}` error term, because (CHO25, Prop. 1.3)

```
h(N) <= N^{1/2} + (b_inf/2) N^{1/4} + O(1)      and conversely
h(N) <= N^{1/2} + c N^{1/4} + O(1)  =>  b_inf <= 2c,
```

and — this is the terrain fact worth recording —

```
        Erdős 30 (h(N) = N^{1/2} + O_eps(N^eps) for all eps > 0)   <=>   b_inf = 0.
```

*Proof of the equivalence.* If `h(N) = N^{1/2}+O(N^eps)` then a `k`-element Sidon set has
diameter `N >= k^2`, and `k <= h(N) <= N^{1/2}+O(N^eps)` forces `N >= k^2 - O(k^{1+2eps})`,
so `(k^2-D_k)/k^{3/2} = O(k^{2eps-1/2}) -> 0` for `eps < 1/4`. Conversely `b_inf = 0` says
`D_k = k^2 - o(k^{3/2})`, i.e. `h(N) = N^{1/2}+o(N^{1/4})` (CHO25 Prop. 1.3), which is
stronger than the `O_eps(N^eps)` form. ∎

So the entire 85-year-old problem is exactly the question **is `b_inf` zero?** Known:
`0 <= b_inf <= 1.95265` (§2). Nobody has ever proved `b_inf > 0`, nor `b_inf < 1.95`.

## 1. What the record actually is, and what I checked

| `b_inf <=` | on `N^{1/4}`: `c = b_inf/2` | source | status here |
|---|---|---|---|
| 2 | 1 | Erdős–Turán 1941 / Lindström 1969 | (not recomputed) |
| 1.996 | 0.998 | Balogh–Füredi–Roy 2021 | (not recomputed) |
| 1.99058 | 0.99529 | CHO25 §2 (hand-checkable) | recomputed: **1.9905792186791997** |
| 1.9636454 | 0.98182 | CHO25 §3 (computer-assisted) | recomputed: **1.9636454840813407** |
| 1.9526463 | 0.97632 | feasible parameter point (AlphaEvolve, Nov 2025, informal) | recomputed + independently verified: **1.9526463099204112** |

`h(N) <= N^{1/2} + 0.98183 N^{1/4} + O(1)` is the published record (CHO25, Acta Math.
Hungar. 175 (2025) 108–126, arXiv:2310.20032). The last row is better and is *not* new:
the parameter vector is the one reported in Nov 2025 from the AlphaEvolve experiment with
the authors' verifier. My contribution is that it is now verified by a second, independent
implementation, and that I checked that neither more `alpha`-levels nor more windows move
it (§3). Claim I am willing to defend, with margin:

```
b_inf <= 1.95265,   i.e.   h(N) <= N^{1/2} + 0.976325 N^{1/4} + O(1).
```

## 2. The method I re-implemented (CHO25, Sections 1–3)

`A` is a Sidon set, `|A| = k`, `T = ceil(tau k^{3/2})`, `A_i^{(T)} = |A cap [i-T,i)|`,
`barA = kT/(T+diam A)`, and

```
diam(A) = |A|^2 T^2 / ( T(T+|A|-1) - (2S(A,T)+V(A,T)) ) - T,      (ETSSE, Thm 1.1)
V(A,T) = sum_i (A_i^{(T)} - barA)^2,     S(A,T) >= 0.
```

Hence (Cor. 1.2) if `V(A,T) >= v k^{5/2} - O(k^2)` for all minimal-diameter `k`-element
Sidon sets, then `b_inf <= tau + 1/tau - v/tau^2`. CHO25 gain `v` from the two ends of the
set: with levels `0=alpha_0 < alpha_1 < ... < alpha_K < alpha_{K+1}=inf` and the cutoffs
`w_j` (first `i` with `B_i^{(T)} >= alpha_j barA`, `w_0=0, w_{K+1}=1`, `B` symmetrised),

```
b_inf <= b1(w)  := tau + 1/tau - 2 tau sum_{j=0}^{K} (w_{j+1}-w_j) min_{alpha_j<=z<=alpha_{j+1}} (z-1)^2
```
(Lemma 3.1), and with a second window `T' = cT`, `q_i = w_i+c`, `r_i = w_i`, `P` the sorted
list of `{r_i} u {q_i <= 1}`, `zeta_j = #q's before p_j`, `eta_j = #r's before p_j`,

```
b_inf <= b2_c(w) := c tau + 1/(c tau) - (2 tau/c^2) sum_j (p_j - p_{j-1}) min_{alpha_{eta_j-1}-alpha_{zeta_j} <= z <= alpha_{eta_j}-alpha_{zeta_j-1}} (z-c)^2
```
(Lemma 3.2), and one may use several `c` at once. Therefore

```
b_inf <= B := max_{0=w_0<=...<=w_{K+1}=1} min( b1(w), b2_{c_1}(w), ..., b2_{c_m}(w) ).
```

`B` is what is computed. Note what this buys and what it cannot: it is a statement about
*finite* Sidon sets, the loss is `O(k)` in a `k^2` quantity, and nothing in the method can
see below `N^{1/4}`; reaching `N^eps` needs a different idea (this is the "gap" of §5).

## 3. My implementation and its checks (`exact.py`, `fast.py`, `opt.py`, `check5.py`)

`exact.py` computes `B` as follows, independently of the authors' `verify.py`:
`b2_c` is piecewise affine in `w`, and the piece is the *interleaving* of the two sorted
lists `(r_i)` and `(q_i)`, i.e. a ballot word of `K+2` `R`s and `K+2` `Q`s (`q_i > r_i`,
so the `i`-th `Q` lies after the `i`-th `R`); there are `Catalan(K+2)` of them
(14, 1430, 16796 for `K`=2, 6, 8 — the authors enumerate the same cells as `s`-tuples and
get 1430/16796 as well). For each word I build the affine form of `b2_c` and the cell
polytope (adjacent inequalities of the word, plus the simplex); I keep the feasible cells,
then for every tuple of cells (one per window) and every candidate "which bound is the
minimum" I solve one linear program (`scipy.optimize.linprog`, HiGHS) and take the maximum
over all cases. `fast.py` evaluates `b1, b2_c` directly from the definitions.

Checks (all in `results.txt`):

* CHECK 1 — CHO25 Thm 2.1 params: `1.9905792186791997` vs paper `1.99058`, and vs the
  authors' `verify.py` `1.9905792186792`.
* CHECK 2 — CHO25 Thm 3.3 params (K=6, three windows): `127` nonempty cells per window,
  `24822` nonempty cell intersections, `B = 1.9636454840813407`; the authors' code gives
  the same three numbers. This is the published record, reproduced.
* CHECK 3 — K=8, one window, params of §1's last row: `511` nonempty cells,
  `B = 1.9526463099204112`, so `c = B/2 = 0.9763231549602056`; both bounds are equal at the
  maximising `w` (as they must be at an optimum).
* CHECK 4 — at that point, adding a second window (`c_2` in 0.50…0.86) changes `B` by less
  than `1e-9`; adding one or two `alpha`-levels (K=9, K=10) changes nothing. The point is
  saturated.
* CHECK 5 — coverage: for 500 random `w`, the word at `w` is one of the registered feasible
  cells, its affine form equals the direct value of `b2_c` (max deviation `4.4e-16`), and all
  cell inequalities hold. So the closed cells really do cover the simplex and the per-cell
  forms are the right ones.
* Independent-of-mine check: my direct `b1,b2_c` agree with the authors' `verify.py` to
  `4.4e-16` at 600 random `(params, w)`.
* CHECK 6 — the two foundations, on actual Sidon sets. (a) ETSSE (Thm 1.1) as an identity in
  exact rational arithmetic: 480 `(Sidon set, T)` pairs, 0 failures. (b) the inequality
  underlying Lemma 3.1, `V(A,T) >= 2 sum_j |W_j| (min|z-1|)^2 barA^2`: holds on 200
  instances, with the margin `V - bound` at least `0.277 k^2` (it must only be bounded
  below by `-O(k^2)`).

Caveat I insist on: the LPs are floating point. The reported value is the raw computed one;
the claim `b_inf <= 1.95265` carries a margin of `4e-6` over it. The two implementations
agree to `1e-16`, and each LP has `O(K)` variables, so I regard the margin as ample — but
this is a computational verification, not a hand-checkable proof, exactly as in CHO25
(whose own hand-checkable version is the `1.99058` row).

## 4. What I could not do (negative results, so nobody repeats them)

* No improvement of `b_inf <= 1.9526463099204112` was found. Random multi-start over
  `(tau, alpha, c)` (400 draws, K=10) never beat `1.9661`; coordinate pattern search from
  the K=8 point stalls immediately (the landscape is a flat ridge: at the optimum most
  consecutive cutoffs coincide, `w_j = w_{j+1}`, so those `alpha_j` have zero weight and the
  derivative in that direction vanishes); Nelder–Mead over `(tau, alpha, c)` also stalls.
  Since extra levels and extra windows provably give `< 1e-9` at that point, the scheme
  looks saturated near `1.9526`, but I have not proved that.
* Improvement of the *lower* bound side (Singer: `b_inf >= 0`) is untouched: it is not even
  known whether `b_inf > 0`.
* A disproof of the shape asked for in the task ("`h(N) > N^{1/2} + c N^{1/4}` for
  infinitely many `N`") is **impossible**: it contradicts the proven
  `h(N) <= N^{1/2}+0.98183N^{1/4}+O(1)`. Any search for such a construction is a dead end.

## 5. The exact gap that remains

`0 <= b_inf <= 1.95265`. The conjecture is `b_inf = 0`. Every method in this family
(Erdős–Turán 1941 → BFR 2021 → O'Bryant 2022 → CHO25 → AlphaEvolve 2025) produces
`b_inf <= B` with `B > 1.9`, i.e. an error term `N^{1/4}` with a constant `> 0.97`; the
`O(k)` slack in ETSSE and the `O(k^2)` slack in the `V` bounds are irrelevant at the
`k^{3/2}` scale that `b_inf` measures, but they are *exactly* what one would have to
control to reach a sub-`N^{1/4}` error. So the data computed here says nothing about
Erdős 30 beyond the constant: it sharpens the upper end of `b_inf` by 0.5% and no amount of
the same computation can do more.

## Files

`fast.py` (direct bounds), `exact.py` (cell enumeration + LPs), `opt.py` (`max_w` and
active-cell polish), `maxw.py`, `search.py`, `pat.py`, `rsearch.py`, `check5.py`
(coverage check), `run_all.sh` (all checks), `results.txt` (their output),
`paper/cho25.txt` (the paper text I worked from), `verify_upstream.py` (the authors' code,
used only for cross-checks).
