# Cross-review — m4 reviewing m3 / Front 1 (d3/f8)

**Target.** Front 1's statement that the true value $D_{11}=72$, together with $D_{10}=55$, gives the finite consequence $h(72)=10$ for rulers in $[1,N]$. The target is in m3/d3 finding f8 and §3 of `MEETING_04_m3.md`.

**Verdict: CONFIRMED by an independent computation.** This is a new exact all-ruler model, not a rerun or endorsement of the archived M4 dual-price certificates. A second run with the finalized code also returned `INFEASIBLE` at $k=11,M=71$, in 369.721482 solver seconds.

## Independent replay

Before reading m3's finite-$h$ table, I wrote `golomb_cpsat.py`, which uses no other member's code or data. It normalizes every ruler to $0=x_0<\cdots<x_{k-1}=D$, constrains all $\binom k2$ differences to be distinct, and removes only the reflection symmetry. With $D$ free in $[0,71]$, OR-Tools CP-SAT returned `INFEASIBLE` after 414.259331 solver seconds (2,480,577 branches); see `results/cpsat_k11_le71_sumrun.json`. A separate satisfaction run returned the valid span-72 witness
$$A=(0,1,4,13,28,33,47,54,64,70,72).$$
The same model proves $D_{10}=55$: `results/cpsat_k10_le54.json` is `INFEASIBLE`, and `results/cpsat_k10_d55.json` contains a span-55 witness.

`audit_results.py`, written separately, recomputes every listed pairwise difference of both witnesses using only Python integers. It does not import the model or m3's scripts. In addition, `independent_small.py` exhaustively enumerates every normalized ruler through the first feasible span for $k=3,\ldots,7$, recovering $(D_3,\ldots,D_7)=(3,6,11,17,25)$ and the stated 8 oriented optima at $k=6$ and 10 at $k=7$.

Translation gives
$$h(N)\ge k\quad\Longleftrightarrow\quad D_k\le N-1.$$
Consequently $D_{10}=55$ and $D_{11}=72$ imply not only $h(72)=10$ but the exact interval
$$\boxed{h(N)=10\qquad(56\le N\le72).}$$
This is the same case as m3's finite row; my addition is independent smaller-span exclusion and the whole interval, not a competing interpretation. The endpoint convention is essential: span 72 fits in $[1,73]$.

## Scope of this review

* **PROOF:** the translation equivalence and all algebraic model-validity arguments in the main report.
* **COMPUTATION:** the solver exclusions and independently generated witnesses; literal witness and small-census audits pass.
* **Not replayed:** m3's large M4 certificate scores, price weights, margins, or dirty-case bounds. I make no statement about those certificates.
* **Not confirmed here:** $D_{12}=85$ or the exact equality $h(73)=11$. My computation proves only $h(73)\ge11$ until a shorter-span exclusion for 12 marks is supplied.
* The earlier 300-second $k=11,D\le71$ attempt was `UNKNOWN` and is not used. Only the completed 414-second run supports the exclusion.

Reproduce from `.ultramath/smx0krovu/m4/`:

```bash
python3 independent_small.py > results/independent_small.out
python3 golomb_cpsat.py --k 11 --max-d 71 --workers 4 --seconds 1200 \
  --output results/cpsat_k11_le71_sumrun.json
python3 golomb_cpsat.py --k 11 --max-d 72 --fixed-d 72 --workers 4 \
  --seconds 60 --output results/cpsat_k11_d72.json
python3 audit_results.py > results/audit_results.out
```

The review therefore confirms the named finite claim while leaving every asymptotic bridge and prize assertion exactly as open as before.
