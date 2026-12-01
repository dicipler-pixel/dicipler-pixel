# Ordered rho-core, structural direction (m3)

## Outcome and exact scope

**PROOF — the current prompt's literal `one_sided` object has no sublinear-edge or sublinear-incidence cores on any sequence of integer Golomb rulers with $k\to\infty$.** In particular the predeclared linear-growth kill applies to the Singer and Bose families and every verified dilation, without extrapolation or a core solve. For $k\ge3$,

$$\frac{e_{\min}}k\ge\frac1{32}-\frac1{16k(k-1)},\qquad
\frac{i_{\min}}k\ge\frac1{16}-\frac1{8k(k-1)}.$$

**Convention warning:** archived Part 73 used a different, `both_required` object. The linear theorem above is not claimed for it. I reproduce its 29-edge $q=19$ headline separately and provide holdout matching witnesses, but larger legacy exact cores are `OPEN` in this directory. This report makes no $h(N)$ or $R(N)$ upper-bound claim.

## Operative predeclaration

The owner supplied the kill before this run: file a kill if core edges or incidences grow linearly on both independent larger families, or if no recurrence survives independently. A recurrent $o(k)$ core with a fitted law and residual would have been a win only as a compression diagnostic, never as an $h(N)$ bound. m2 independently froze the numerical growth protocol before larger-$q$ output. No new outcome-dependent threshold is used here; the main one-sided result is a direct proof of the predeclared linear alternative.

## The two hypergraphs must not be pooled

At modulus $N=\max A$, `one_sided` forms $E_d$ whenever at least one of $d,N-d$ is a realized distance; `both_required` discards the class unless both are realized. In each case $H$ is a **set** of nonempty edges, so duplicate vertex sets are deduplicated. Superset reduction is a subsequent, separate operation.

The supplied 20 ruler arrays all pass an independently coded integer-Golomb check. Structural reconstruction gives:

| convention | family | $q$ | unique raw edges | strict-superset removal leaves | ranks $(n_2,n_3,n_4)$ | duplicate classes |
|---|---|---:|---:|---:|---:|---:|
| one_sided | Singer | 19 | 140 | 130 | (111,19,10) | 10 |
| one_sided | Bose | 19 | 121 | 110 | (92,19,10) | 10 |
| both_required | Singer | 19 | 29 | 29 | (0,19,10) | 10 |
| both_required | Bose | 19 | 29 | 29 | (0,19,10) | 10 |
| one_sided | Singer | 59 | 1355 | 1235 | (1167,75,113) | 113 |
| one_sided | Bose | 59 | 1328 | 1218 | (1154,70,104) | 104 |
| both_required | Singer | 59 | 188 | 188 | (0,75,113) | 113 |
| both_required | Bose | 59 | 174 | 174 | (0,70,104) | 104 |

Thus the archived Bose $q=19$ 29-edge count is exactly `both_required`; the current wording gives 121 for that same ruler. The named $N=24$ control also belongs to the legacy interpretation in the independent m2/m4 control reports. No convention satisfies both the literal wording and that legacy control.

All 40 rows (20 cuts times two conventions) are in [structural_holdout_scan.csv](structural_holdout_scan.csv), built by [structural_scan.py](structural_scan.py).

## 1. Exact structural reductions

### Antichain reduction — PROOF

If $E\subsetneq F$ are edges, every transversal meeting $E$ also meets $F$. Deleting $F$ therefore preserves $\tau$. Repeating leaves the inclusion-minimal antichain and preserves minimum core edges and incidences. A core attaining either minimum is $\tau$-critical: deleting any one of its edges would otherwise leave a smaller core with the same $\tau$.

### Every rank-four edge occurs exactly twice — PROOF, both conventions

Sort the four marks as $a<b<c<d$. Two disjoint constituent pairs cannot be $\{a,b\},\{c,d\}$, since their distance sum is

$$(b-a)+(d-c)=(d-a)-(c-b)<N.$$

The other two matchings, $\{a,c\},\{b,d\}$ and $\{a,d\},\{b,c\}$, have the same distance sum $(d-a)+(c-b)$. If one supplies a wrap class summing to $N$, so does the other. Integer-Golomb distinctness makes their four pair distances distinct, hence the two wrap classes are different. The first matching is impossible, so there are exactly two generators of the same four-set.

This is why every staged row has `full_rank4 == duplicate_edge_classes`. These four-sets also exclude the global endpoints $0,N$ (the same distance equation otherwise creates a repeated Golomb difference). The independent exhaustive check covered all 2,342 normalized integer Golomb rulers with $N\le20$, including 32 rank-four edges, with no exception.

## 2. Universal linear kill for `one_sided` — PROOF

Let $n_r$ count unique edges of size $r$, $m=n_2+n_3+n_4=|H_N(A)|$, and

$$L=\binom k2-1$$

be the number of positive ruler distances below $N$. Charging each such distance to its wrap class and using the duplication theorem gives the exact integer identity

$$L=n_2+2n_3+4n_4,\qquad\text{so }m\ge L/4.$$

For each mark $x$, each of its $k-1$ incident mark pairs determines one distance and hence one wrap class whose edge contains $x$. Therefore $\deg_H(x)\le k-1$.

Take a maximum matching $M$ in $H$, of size $\nu(H)$. It is maximal, so its saturated set $U=\bigcup_{E\in M}E$ meets every edge; otherwise an edge disjoint from $U$ could be added. Also $|U|\le4\nu(H)$. Consequently

$$m\le\sum_{x\in U}\deg_H(x)\le4\nu(H)(k-1),$$

and

$$\tau(H)\ge\nu(H)\ge\frac{m}{4(k-1)}
\ge\frac{L}{16(k-1)}=\frac{k}{32}-\frac1{16(k-1)}.$$

Integrality gives the displayed ceiling lower bound. For **any** core $C$, choosing one vertex from each edge proves $|C|\ge\tau(C)=\tau(H)$, and $\sum_{E\in C}|E|\ge2|C|$. Hence every core, not just a minimum one, has

$$|C|\ge\left\lceil\frac{k}{32}-\frac1{16(k-1)}\right\rceil,\qquad
\sum_{E\in C}|E|\ge2\left\lceil\frac{k}{32}-\frac1{16(k-1)}\right\rceil.$$

Dividing by $k$ proves the opening inequalities and their limits $1/32$ and $1/16$. The executable checks verify the charging identity and degree bound on all 40 staged convention cases and on the exhaustive small-ruler sample. This is a structural result about an explicitly inconsistent current object, not an empirical fit.

## 3. General minimum-core bounds — PROOF for rank at most four

Let $\rho=\tau(H)$. For every minimum-edge or minimum-incidence core $C$, $\tau$-criticality supplies, for each edge $E_i$, a transversal $T_i$ of $C\setminus\{E_i\}$ with $|T_i|=\rho-1$. Then $E_i\cap T_i=\varnothing$ and $E_i\cap T_j\ne\varnothing$ for $i\ne j$. Padding the $E_i$ to four vertices and applying the Bollobas set-pairs inequality yields

$$\rho\le e_{\min}\le\binom{\rho+3}{4}.$$

For completeness, the uniform set-pairs inequality follows by a random permutation: the event that all of $A_i$ precedes all of $B_i$ has probability $\binom{r+s}{r}^{-1}$, and the cross-intersections make these events disjoint.

Since every edge has size between two and four,

$$2e_{\min}\le i_{\min}\le4e_{\min}.$$

Indeed, the left side uses an incidence-minimizer and $e_{\min}\le e(C)$; the right compares it with an edge-minimizer. Edge and incidence sublinearity are therefore equivalent. Also $\rho=o(k^{1/4})$ would be sufficient for an $o(k)$ core, while $\rho=\Omega(k)$ forces the linear kill. These general upper bounds do not weaken the stronger universal one-sided lower bound above.

## 4. Portable matching certificates on the supplied holdout

**COMPUTATION, supplied $q=19,\dots,59$ only; independent-second-worker replay still required.** A disjoint-edge matching directly proves $\rho\ge\nu$, regardless of whether $\rho$, $\nu$, or any core is optimal. Every displayed matching was checked edge by edge for disjointness.

For every `one_sided` holdout cut, the two-mark subgraph contains an explicit matching of size $\lfloor k/2\rfloor-1$. Hence, on those 20 supplied cuts only,

$$\rho\ge\lfloor k/2\rfloor-1,\quad e_{\min}/k\ge(\lfloor k/2\rfloor-1)/k,\quad i_{\min}/k\ge2(\lfloor k/2\rfloor-1)/k.$$

For the separate legacy `both_required` series, exact CP-SAT set packing found the following maximum matchings. Only their directly verifiable lower-bound role is needed for a kill certificate.

| $q$ | Singer $k$ | Singer matching | Bose $k$ | Bose matching |
|---:|---:|---:|---:|---:|
| 19 | 20 | 4 | 19 | 4 |
| 23 | 24 | 6 | 23 | 6 |
| 29 | 30 | 7 | 29 | 7 |
| 31 | 32 | 7 | 31 | 7 |
| 37 | 38 | 10 | 37 | 9 |
| 41 | 42 | 9 | 41 | 10 |
| 43 | 44 | 12 | 43 | 11 |
| 47 | 48 | 12 | 47 | 11 |
| 53 | 54 | 14 | 53 | 12 |
| 59 | 60 | 15 | 59 | 13 |

For example, legacy $q=53$ Bose gives $\rho\ge12$, $e_{\min}\ge12$, and $i_{\min}\ge24$ without relying on a failed 60-second exact-$\tau$ attempt. At $q=59$ the corresponding exact fractions are $e_{\min}/k\ge1/4$ (Singer) and $13/59$ (Bose).

Full witnesses and exact-Fraction bounds are in [holdout_matching_witnesses.json](holdout_matching_witnesses.json) and [holdout_matching_bounds.csv](holdout_matching_bounds.csv). These are holdout diagnostics, not substituted larger-family measurements.

## 5. Larger samples: structurally replayed but NOT COMPARABLE

m4 subsequently emitted 155 larger rulers at $q=61,67,71,73,79,83,89,97,101,103$, with 6–10 distinct dilations per $q$ in each family. Its calibration record says all 20 exact staged-coordinate comparisons failed. Accordingly every file and claim in this section is `NOT_COMPARABLE`; these are independent larger Golomb samples, not calibrated continuations of Part 73.

**COMPUTATION, m4 construction with named m3 structural replay; second replay of the matching tables still required.** [structural_larger_scan.py](structural_larger_scan.py) independently rechecked directed modular-Sidon and integer-Golomb properties and produced 310 structural rows and 310 explicit disjoint-edge witnesses. Results across **every** larger sample are:

| convention | quantity | Singer minimum | Bose minimum |
|---|---|---:|---:|
| one_sided | pair-matching size | $\lfloor k/2\rfloor-1$ on all 78 | $\lfloor k/2\rfloor-1$ on all 77 |
| one_sided | minimum $\nu/k$ | $15/31$ at $q=61$ | $29/61$ at $q=61$ |
| both_required | minimum greedy-packing $\nu/k$ | $13/72$ at $q=71$ | $13/73$ at $q=73$ |

The legacy larger packings are the best of 17 deterministic greedy orders and are **not claimed maximum**. Optimality is unnecessary: every displayed disjoint edge family directly implies $e_{\min}\ge\rho\ge\nu$ and $i_{\min}\ge2\nu$. Thus the linear-kill alternative holds numerically on both actual larger generated families under both conventions, with positive per-sample lower ratios. It does **not** cure the failed field-coordinate calibration. The full rows are [structural_larger_NOT_COMPARABLE.csv](structural_larger_NOT_COMPARABLE.csv), [larger_matching_bounds_NOT_COMPARABLE.csv](larger_matching_bounds_NOT_COMPARABLE.csv), and [larger_matching_witnesses_NOT_COMPARABLE.json](larger_matching_witnesses_NOT_COMPARABLE.json).

## 6. Verification and deliberately false certificate

[verify_structure.py](verify_structure.py) reconstructed all 40 CSV hypergraphs through a separate distance-loop implementation, brute-checked antichains, checked the rank-four identities, and independently generated the matching witnesses with exact CP-SAT. [structure_verification_summary.json](structure_verification_summary.json) records `PASS`, 40 reconstructed rows, 40 disjoint-edge witnesses, and 2,342 exhaustive small rulers.

The planted certificate [deliberately_false_certificate_m3.json](deliberately_false_certificate_m3.json) claims that eight marks hit one-sided Singer $q=19$. The real full-edge coverage check found 51 missed edges; an explicit nine-edge pair matching independently makes every eight-mark hitter impossible. The rejection is recorded in [false_certificate_verdict_m3.json](false_certificate_verdict_m3.json). Failed constructions and their fixes are in [REPAIR_m3.md](REPAIR_m3.md).

## 7. Graded gate decision

- **PROOF / all finite normalized integer Golomb rulers under `one_sided`:** linear edges and incidences for every core; asymptotic constants at least $1/32$ and $1/16$. The literal-current-object kill does not depend on two larger samples, a recurrence fit, or a claimed optimal core.
- **COMPUTATION / 20 supplied cuts, both conventions kept separate:** raw counts, antichain reductions and matching witnesses above. They are not labelled independently confirmed until a named second worker replays them with separate code.
- **COMPUTATION / 155 larger but NOT-COMPARABLE m4 rulers, named m3 structural replay:** all samples have the linear matching lower bounds in Section 5. This establishes the measured kill on those actual rulers, not calibration to the staged family convention.
- **OPEN / staged-coordinate calibration and exact larger `both_required` rho or minimum cores:** the field builder did not reproduce the 20 staged cuts. Greedy packings are lower witnesses only, not fitted exact-core data.
- **Not a win and not an $h(N)$ result:** the one-sided kill rules out the requested $o(k)$ interpretation. Any remaining compression percentage on the legacy object is only a diagnostic.

NEEDS: a named second worker's independent-code replay of the holdout/larger scan and matching witnesses; recovery of the 20 staged field coordinates before calling the larger families calibrated; exact larger legacy rho/core data only if minimization beyond the linear-kill witnesses is required.
FOR THE OWNER: kill the $R(N)$ interpretation for the prompt's literal one-sided rho-core by the universal linear-bound proof; do not mix it with Part-73 `both_required`, and retain any legacy compression solely as a diagnostic with no $h(N)$ claim.
