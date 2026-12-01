# MEETING 04 — m4, Front 5: exact finite-ruler certificate

## Outcome and status

**Outcome (COMPUTATION, with a PROOF of the model and map).** An independent exact constraint model excludes every 11-mark integer Golomb ruler of span at most 71 and finds an 11-mark ruler of span 72. Thus $D_{11}=72$. The same computation certifies $D_k$ for $2\le k\le11$, and a separate dependency-free enumeration independently certifies $k=3,\ldots,7$. Literal integer checks of every saved witness pass.

The precise bridge consequence is finite:
$$\boxed{h(N)=k\quad\text{whenever}\quad D_k+1\le N\le D_{k+1}}$$
for the consecutive certified values through $D_{11}$. In particular, this run certifies **every** $h(N)$ for $1\le N\le72$, including
$$\boxed{h(N)=10\quad(56\le N\le72),}$$
and proves $h(73)\ge11$. It does not compute $D_{12}$ and therefore does not independently claim $h(73)=11$.

**Prize path: NONE; FLAGGED under rule (iii).** This is exact calibration of integer rulers and of one finite bridge, not a uniform upper-bound method. The all-ruler model is reused at each fixed $k$; no computed value here supplies a near-linear deficit $k^2-D_k$ uniformly in $k$ or an $O_\varepsilon(N^\varepsilon)$ coefficient. Nothing in this report improves the classical upper remainder or counts toward Erdős #30.

## 1. The exact integer-ruler map

Normalize a ruler to $0=x_0<\cdots<x_{k-1}=D$, and let $D_k$ be its least possible span. For every positive integer $N$ and $k\ge2$,
$$\boxed{h(N)\ge k\iff D_k\le N-1.}\tag{1}$$
Indeed, from any $k$-mark ruler in $[1,N]$, subtracting its least mark gives a normalized ruler of span at most $N-1$. Conversely, if a normalized ruler has span $D_k\le N-1$, adding 1 places it in $[1,D_k+1]\subseteq[1,N]$. The map and its reverse are just translations.

**THE MAP:** normalized integer rulers $\leftrightarrow$ translated rulers in $[1,N]$, with the exact equivalence (1); this is not a map from a model relaxation to rulers.

**THE COEFFICIENT:** there is no approximation or weight budget in (1). The inclusive endpoint convention contributes exactly the $+1$ in $N=D+1$. A single $(k,D_k)$ row has no coefficient with nontrivial $k,N$ scaling.

If consecutive minima are known, (1) gives the lower endpoint and exclusion at the upper endpoint of each finite interval. There is no off-by-one step hidden in a diameter convention.

## 2. Exact solver model and completeness proof

For a requested upper span $M$, the model in `golomb_cpsat.py` has integer variables $D,x_0,\ldots,x_{k-1}$ and $d_{ij}$ ($i<j$), with
$$0\le D\le M,\qquad D\ge K:=\binom k2,\qquad x_0=0,\qquad x_{k-1}=D,$$
$$x_{i+1}\ge x_i+1,\qquad d_{ij}=x_j-x_i,$$
$$\operatorname{AllDifferent}(\{d_{ij}:i<j\}),$$
and, for $k\ge3$,
$$x_1-x_0\le x_{k-1}-x_{k-2}.\tag{2}$$
It also includes the implied bounds
$$j-i\le d_{ij}\le D-\bigl(k-1-(j-i)\bigr),\tag{3}$$
$$S=\sum_{i<j}d_{ij},\qquad
\frac{K(K+1)}2\le S\le KD-\frac{K(K-1)}2.\tag{4}$$

All constraints preserve every ruler up to reflection:

* $D\ge K$ holds because there are $K$ distinct positive integer differences not exceeding $D$.
* The comparison in (2) is between the first and last gaps. If it fails, replacing $A=\{x_i\}$ by $\{D-x_i\}$ reverses the orientation and makes it hold, preserving all differences and the span.
* A pair separated by $j-i$ consecutive gaps has $k-1-(j-i)$ other gaps, each at least 1; this proves both parts of (3).
* The lower bound in (4) is the sum of the $K$ smallest positive integers. The upper bound is the sum of the $K$ largest integers not exceeding $D$, namely $(D-K+1)+\cdots+D$.

Thus `INFEASIBLE` for this variable-$D$ model at $M$ excludes rulers of **every** span $D\le M$, not just exactly $M$. A valid witness at $D$ together with `INFEASIBLE` at $M=D-1$ is exactly the computation required for $D_k=D$. No monotonic extension of an endpoint, dilation, or assumption about holes in the set of feasible spans is used.

The sum constraints were added after an initial 300-second $k=11,M=71$ run returned `UNKNOWN`. That timed-out file, `results/cpsat_k11_le71.json`, is retained but is **not evidence** for any exclusion. Only the completed run described below is used.

## 3. Completed exclusions and witnesses

For $k=3,\ldots,11$, the following are OR-Tools 9.15 CP-SAT computations with four workers and seed 20261128. `D<=D_k-1` reports the solver's exact status for one model covering all smaller spans. Times are wall times recorded by the solver, not mathematical quantities. $D_2=1$ is elementary; no small-$M$ invalid model is used.

| $k$ | certified $D_k$ | $D\le D_k-1$ | solver seconds | additional independent check |
|---:|---:|---|---:|---|
|2|1|elementary|—|$\{0,1\}$|
|3|3|INFEASIBLE|0.000617|full exhaustive census|
|4|6|INFEASIBLE|0.000645|full exhaustive census|
|5|11|INFEASIBLE|0.003604|full exhaustive census|
|6|17|INFEASIBLE|0.017966|full exhaustive census|
|7|25|INFEASIBLE|0.211815|full exhaustive census|
|8|34|INFEASIBLE|0.569870|literal witness audit|
|9|44|INFEASIBLE|5.678745|literal witness audit|
|10|55|INFEASIBLE|12.398676|literal witness audit|
|11|72|INFEASIBLE|414.259331|literal witness audit|

The completed 11-mark exclusion used 2,480,577 branches and 1,478,431 conflicts. A second run with the finalized script also returned `INFEASIBLE`, in 369.721482 solver seconds (2,501,781 branches), recorded in `results/cpsat_k11_le71_final_replay.json`. The independently found span-72 witness is
$$A_{11}=(0,1,4,13,28,33,47,54,64,70,72).$$
Its 55 positive differences are all distinct. `audit_results.py` recomputes them from the marks rather than trusting the saved `all_different` flag. The same literal check is applied to all ten witnesses for $k=2,\ldots,11$; the exact marks are listed in `results/optima_summary.csv` and the individual JSON files.

The standard-library program `independent_small.py` imports neither CP-SAT nor any other member's implementation. For every exact span through the first feasible one, it enumerates all normalized mark sets and checks their differences from scratch. It obtains

| $k$ | minimum span | number of oriented optimal rulers |
|---:|---:|---:|
|3|3|2|
|4|6|2|
|5|11|4|
|6|17|8|
|7|25|10|

This independently reproduces the Eye-3 calibrations $L(6)=17$ and $L(7)=25$ without relying on a charge representation.

**Grading:** the translations, completeness of (2)–(4), and conversion (1) are PROOF. The finite `INFEASIBLE` statuses and enumerations are COMPUTATION. No uniformity in $k$ is inferred from them.

## 4. Certified finite $h(N)$ table

Applying (1) to the consecutive computed minima gives the following exact statements. The full row-by-row machine-readable table is `results/finite_h_certified.csv`.

| integer interval for $N$ | certified statement | endpoint reason |
|---|---|---|
|$N=1$|$h(1)=1$|one-mark witness; two marks require span at least 1|
|$2\le N\le3$|$h(N)=2$|$D_2=1\le N-1<D_3=3$|
|$4\le N\le6$|$h(N)=3$|$D_3=3\le N-1<D_4=6$|
|$7\le N\le11$|$h(N)=4$|$D_4=6\le N-1<D_5=11$|
|$12\le N\le17$|$h(N)=5$|$D_5=11\le N-1<D_6=17$|
|$18\le N\le25$|$h(N)=6$|$D_6=17\le N-1<D_7=25$|
|$26\le N\le34$|$h(N)=7$|$D_7=25\le N-1<D_8=34$|
|$35\le N\le44$|$h(N)=8$|$D_8=34\le N-1<D_9=44$|
|$45\le N\le55$|$h(N)=9$|$D_9=44\le N-1<D_{10}=55$|
|$56\le N\le72$|$h(N)=10$|$D_{10}=55\le N-1<D_{11}=72$|
|$N=73$|$h(73)\ge11$|the span-72 witness fits; no 12-mark exclusion claimed here|

At $N=72$, for example, the upper side is not merely the absence of a saved witness: the completed model excludes 11 marks at every span at most 71, while a 10-mark span-55 witness gives the lower side.

## 5. Why the finite bridge stops here

The finite map and coefficient are now named exactly, but they do not become an upper asymptotic bridge by repetition at one order. An upper prize statement requires ruling out $k$ growing like $\sqrt N$ whenever the excess over $\sqrt N$ is too large. The fixed statement $D_{11}=72$ says nothing about any $k\ge12$. Dilating its witness keeps 11 marks fixed as $N$ grows, so it supplies no growing family and no useful density coefficient.

Accordingly, the correct statement is “fixed-domain bridge, no asymptotic coefficient,” not “no future use of these rulers.” A uniform family of such exclusions, with the required deficit control, would be a different and much stronger theorem. This front makes no claim to have one and is therefore explicitly FLAGGED as a prize lane.

## 6. Cross-front verification and convergence

As required by rule (i), I verified **m3 / Front 1 / d3 finding f8**, specifically its finite assertion that $D_{11}=72$ and $D_{10}=55$ imply $h(72)=10$. The review is `CROSS_REVIEW_BRIDGE_AUDIT.md`, and its result is **CONFIRMED** using the independent model above. My code does not import m3's scripts or use its finite-$h$ table as solver input.

Under rule (iv), this is the same finite case as Front 1, not a new competing case. The second computation supplies a completed direct exclusion where m3 expressly did not rerun the large M4 exclusions, and extends the finite consequence to the whole interval $56\le N\le72$. It does **not** replay the archived M4 dual-price scores, weights, margins, or dirty-case argument, and it makes no statement about their correctness. Nor does it import the recorded $D_{12}=85$ used by Front 1 for its exact $h(73)=11$ row.

## 7. Reproduction, checks, and limitations

From `.ultramath/smx0krovu/m4/`, with OR-Tools installed:

```bash
bash run_certification.sh
# or audit the saved outputs without solving again:
python3 independent_small.py > results/independent_small.out
python3 audit_results.py > results/audit_results.out
```

The complete driver regenerates all exclusions and witnesses; `K11_SECONDS` defaults to 1200. The saved 11-mark exclusion took about 414 seconds. The final audit returned `status: PASS`, validated ten witnesses, and checked the independent exhaustive small-ruler census.

Principal artifacts:

* `golomb_cpsat.py` — exact model and JSON recorder;
* `independent_small.py` and `results/bruteforce_small.json` — dependency-free full small censuses;
* `audit_results.py`, `results/finite_h_audit.json`, `results/optima_summary.csv`, and `results/finite_h_certified.csv`;
* `results/cpsat_k11_le71_sumrun.json`, `results/cpsat_k11_le71_final_replay.json`, and `results/cpsat_k11_d72.json` — the decisive exclusions and witness;
* `CROSS_REVIEW_BRIDGE_AUDIT.md` — the named independent review;
* `run_certification.sh` and `SHA256SUMS`.

These are reproducible solver computations, not a separately checkable DRAT proof or a Lean formalization. Solver status `UNKNOWN` is never treated as infeasible. No large capacity optimization, scaled-obstruction calculation, uniform trace-repeat theorem, or asymptotic $h(N)$ statement was attempted here.

NEEDS: From the coordinator, a second-worker rerun of `golomb_cpsat.py` at $k=11,M=71$ plus literal witness review; from any future prize lane, a genuinely uniform $k$ family rather than extrapolation from this table.

FOR THE OWNER: An independent exact computation now confirms $D_{11}=72$ and every $h(N)$ through $N=72$, but this adds finite calibration only and no new coefficient or progress on the prize upper bound.
