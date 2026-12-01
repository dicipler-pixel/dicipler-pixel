# MEETING-03 m5 — the (11,71) survivor and the next row

## Outcome and status

**Exact result:** the natural successor for the parallelogram-only survivor class is
$$U_{\widehat P}:\quad \mathbb E[\widehat P]\le0,\qquad
\widehat P(A)=\#\{0<p<q<r<s<D:\ p,q,r,s\in A,\ p+s=q+r\}.$$
It is nonnegative on every ordered atom and zero on every Sidon ruler. On each of the two recorded no-AP atoms at (11,71), direct integer evaluation gives $\widehat P=1$, $C_{\rm tail}=0$, and doubled lengths 21 and 31. Thus **this single new row kills each of those two point masses**, while $C_{\rm tail}$ does not. The parallelograms are $(1,22,32,53)$ and $(18,39,49,70)$. Adding the row cannot invalidate an honest ruler's point mass.

**Important limitation:** the lead's exact mixture itself is not present in the staged artifacts. I reconstructed a new, independent numerical candidate but did **not** exactify it. Therefore this report does not claim a third exact feasible-law checker and does not claim that the displayed floating aggregate is an exact law.

## Independent reconstruction: numerical candidate, not a certificate

Using the literal Rule R rows (all ordinary budgets, and $1\{x_i=a\}(R_d-1)$ for zero-based $i=2,\ldots,8$, $d\le35$), reflection averaging, low-collision atom generation, and 17 targeted pricing rounds produced a 1,322-orbit candidate. The stored positive weights have

* mass $1.0000000000925988$;
* minimum displayed weight $5.2135\times10^{-7}$;
* maximum independently recomputed Rule R row load $2.264\times10^{-11}$, at $(i,a,d)=(6,47,16)$;
* 11 collision-excess-2 atoms, 65 excess-3 atoms, 257 excess-4 atoms and 260 excess-5 atoms among 1,322 support orbits (the others are listed in `support17_anatomy.json`).

HiGHS IPM without crossover was decisive computationally: about five minutes per large restricted master, versus hours for the dual-simplex restarts. Its minimax fell from $1.130656\times10^{-3}$ (round 1) to $-0.0$ (round 17). Floating zero is not an exact theorem.

The exactification attempts are retained rather than hidden. Common-denominator rounding at $Q=10^3,10^4,\ldots,10^{11}$ all failed; at $Q=10^8$, 558 rows were positive and the largest integer load was 18. Bounded integer repairs also timed out without a solution. `exactify_trials.json`, `milp_repair.out`, and `milp_repair2.out` record these failures. The next exact step is to solve the nearly tight row equations as a rational linear system, not to increase LP time blindly.

## Anatomy relevant to the successor

For the floating candidate only, $\widehat P>0$ on 96.056% of the mass and its displayed expectation is 2.701268. This strongly motivates testing $\widehat P$ against the original exact law, but is not evidence about that law's exact expectation. The largest displayed pair-row violation is $(d,e)=(1,2)$ at 0.100915; end-conditioned rows also survive as candidates. These are discovery measurements.

The exact special-atom table is in `noAP_seed_anatomy_17.json`. The two atoms are
$$(0,1,6,13,22,30,32,53,57,68,71),$$
$$(0,3,14,18,39,41,49,58,65,70,71).$$
Their pair algebra has positive entries, so pair rows remain useful, but no individual pair row is promoted here as a kill for the unknown original mixture.

## No-regret through k=11

`verify_phat.py` independently recomputed all differences and all interior four-mark sums on the stored optimal rulers. For every $k=5,6,\ldots,11$, the ruler has exactly $k(k-1)/2$ distinct differences and $\widehat P=0$. Hence adding $\widehat P$ preserves each true optimum previously attained: prior lower-cell exclusions can only strengthen, and the optimal-ruler point mass remains feasible. This is a validity argument, not an asymptotic claim.

The accepted $(11,71)$ M4 certificate assigns price **496** to $\widehat P$ and **zero** to $C_{\rm tail}$, independently consistent with the special-atom diagnosis. I checked these price totals and the witness/zero-row facts; I did not re-stream its 51,118,550 clean reflection classes.

## Reproduction and files

* `MEETING_03_m5.md` — this report.
* `support17_anatomy.json`, `noAP_seed_anatomy_17.json` — candidate and exact special-atom analyses.
* `phat_verification.json`, `verify_phat.py` — exact ruler and certificate-price checks, PASS.
* `m5_ipm11D71_s17_master.json`, `m5_ipm11D71.out` — floating discovery source and full trajectory.
* `exactify_law.py`, `exactify_law.out`, `exactify_trials.json` — exact integer verifier and failed common-denominator trials.
* `milp_repair_law.py`, `milp_repair.out`, `milp_repair2.out` — unsuccessful bounded integer repairs.
* `warm_loop_ipm.py`, `local_ruleR.cpp`, `gen_atoms_m5` — discovery machinery. Generator/local-search/discovery formulation credits: earlier m1/m4 Rule R tools; row provenance: m4 pair slots, m8's $\widehat P$, m3's M4 composition. No h(N), prize, priority, or uniform-k claim is made.

## Priority next action

First obtain or reconstruct the exact active-system solution of the candidate law and verify every multiplicity/row load with `exactify_law.py`. Then evaluate the original law under $\widehat P$ and under the top pair/end-conditioned rows. Until that happens, the proved statement is the special-atom/no-regret result above, not a complete characterization of the original mixture.
