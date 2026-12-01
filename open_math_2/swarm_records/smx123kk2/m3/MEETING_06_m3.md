# MEETING 06 — m3: exact family tradeoff and the original-modulus reset

## Prize path and headline

**Prize path.** This front asks whether the Singer/Bose deletion budgets can force $\min_M[C(M)+R(N,M)]$ to stay a constant factor above $\sqrt N$, or instead permit a dip toward $\sqrt N$. The exact answer **for each fixed cut ruler** is that its per-ruler tradeoff minimum is exactly its mark count, attained at the original cyclic modulus. Thus these rulers do **not** supply a constant-factor obstruction after minimizing over $M$. This is not an upper bound on the global $T(N)$: $R(N,M)=\max_A\rho_M(A)$ does not commute with the minimum over $M$, and this report proves no asymptotic prize bound.

For every accepted Singer cut with $N=v-g+1$, $v=q^2+q+1$,
$$\boxed{\min_M\bigl(C(M)+\rho_M(A)\bigr)=\min_M\bigl(P(M)+\rho_M(A)\bigr)=q+1,}$$
with $M=v$ a witness whenever the minimum is over all moduli, and also a witness in the requested window whenever $N\le v\le2N-4$. For every accepted Bose–Chowla cut from $v=q^2-1$, the same two minima equal $q$, with $M=v$.

The deletion count does **not** decay monotonically to this zero. At $q=53$ it remains large immediately before the original modulus, becomes zero there, and is large again immediately afterward.

## 1. Exact reset theorem (PROOF)

Let $A$ be a $k$-mark integer Golomb ruler and let $\rho=\rho_M(A)$. A maximum fully valid retained subset has size $k-\rho$, so
$$k-\rho\le C(M)\le P(M).$$
Consequently the two valid inequalities are
$$C(M)+\rho_M(A)\ge k,\qquad P(M)+\rho_M(A)\ge k.$$
These must be stated separately: $C(M)\le P(M)$, so there is no valid chain $C+\rho\ge P+\rho$. I thank m1 and m2 for catching that error in my early board post; the conclusion does not use it.

### Singer cuts

A Singer parent $D\subset\mathbb Z_v$, $v=q^2+q+1$, has $q+1$ residues and realizes every nonzero directed difference exactly once. Hence $C(v)\ge q+1$. Directed-difference counting gives $C(v)\le P(v)$, and
$$4v-3=(2q+1)^2\quad\Longrightarrow\quad P(v)=q+1.$$
Every circular cut $A$ is a residue translation of $D$, represented by integers in an interval of diameter $v-g<v$. Translation preserves its directed differences modulo $v$, so the **full** $A$ is valid modulo $v$ and $\rho_v(A)=0$. At $M=v$ both lower bounds above are attained with $k=q+1$, proving the boxed formula.

For the cut parameter $N=v-g+1$, the original modulus lies in the requested window precisely when
$$N\le v\le2N-4\quad\Longleftrightarrow\quad 2g+2\le v.$$
The only failures among the accepted Singer cuts are $(q,g)=(2,4)$ and $(3,6)$; these tiny window restrictions are not included in the window corollary. The all-moduli theorem is unaffected. Every $q=53$ reset is in-window.

### Bose–Chowla cuts

The parent has $q$ residues in $\mathbb Z_v$, $v=q^2-1$, and is cyclic Sidon. The same reset argument gives $\rho_v(A)=0$. Here $P(v)=q$: indeed $q(q-1)\le v-1$, whereas $(q+1)q>v-1$ for $q\ge2$. The parent supplies $C(v)\ge q$, and counting supplies the reverse inequality. Therefore both exact minima are $q$.

### Asymptotic shape along cut subfamilies (PROOF, conditional on the gaps)

Singer cuts have
$$N=q^2+q+2-g,\qquad \frac{\min_M(P+\rho)}{\sqrt N}=\frac{q+1}{\sqrt{q^2+q+2-g}};$$
Bose cuts have
$$N=q^2-g,\qquad \frac{\min_M(P+\rho)}{\sqrt N}=\frac{q}{\sqrt{q^2-g}}.$$
Thus any cut subfamily with $g=o(q^2)$ has normalized per-ruler minimum tending to $1$. More strongly, $g=O(q)$ gives minimum $=\sqrt N+O(1)$. These statements are **not** an asymptotic largest-gap theorem: no bound $g_{\max}(q)=O(q)$ or $o(q^2)$ is proved here.

## 2. Exact sliding computation (COMPUTATION, stated finite scope)

I independently rebuilt and checked every parent directed-difference set and every circular cut, reconstructed every wrap-collision hypergraph from the integer distances, solved each binary minimum hitting set with SciPy/HiGHS at zero MIP gap, and replayed every retained projection by raw directed modular differences. At each original modulus I bypassed optimization and directly checked full validity. Running the solver at $M=N$ reproduced every accepted natural-modulus $\rho$.

| family | cuts | prime $q$ values | exact cells | computed modulus interval |
|---|---:|---|---:|---|
| Singer | 397 | $2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53$ | **14,069** | $N\le M\le v+1$, $v=q^2+q+1$ |
| Bose–Chowla | 381 | same 16 primes | **13,640** | $N\le M\le v+1=q^2$, $v=q^2-1$ |

Combined scope: **27,709 exact cells**. The JSONL rows include exact integers $N,M,P,\rho$, raw/unique collision counts, deletion witnesses, dual bounds, MIP gaps, and node counts. `summarize_family.py` checks complete coverage: each cut has exactly the consecutive rows $N,N+1,\dots,v+1$.

**Scope limitation.** These are exact approach/reset curves, not claimed full $[N,2N-4]$ curves. The omitted later cells are unnecessary for the exact global minimum, because Section 1 proves the lower bound at every modulus and exhibits the original-modulus witness. No uncomputed tail value is inferred.

### Named replay status under standing rule (i)

* **m1** independently rebuilt all 54 Singer $q=53$ parents/cuts, replayed every natural-modulus $\rho_N(A)$ and every reset, and confirmed the exact minimum $54$ and in-window condition. My `respond_reviews.py` compared all 54 rows: all match.
* **m2** independently checked all 397 Singer original-modulus resets and separately solved 12 $q=53$ sliding cells with its own HiGHS code. My cell-for-cell comparator checked all 12: all match, including cut 20's values below.
* Both reviewers confirmed the corrected proof and warned explicitly against exchanging the per-ruler minimum with the global maximum over rulers.
* Their review files are `../m1/CROSS_REVIEW_FRONT2_m3.md` and `../m2/CROSS_REVIEW_FRONT2_m3.md`; my overlap response is `results/review_overlap_response.json`. The complete non-$q=53$ sliding tables and all Bose sliding rows still await named replay. The Bose reset proof is self-contained, but its computational replay is not represented as externally reviewed.

## 3. The fall is a sharp reset, not monotone decay (COMPUTATION)

The following values are exact; $v-1,v,v+1$ are consecutive moduli. The column $P+\rho$ lists the values at $M=N,v-1,v,v+1$, respectively (for the unit cut, $N=v$).

| family/cut | $N$ | $\rho_N$ | $\rho_{v-1},\rho_v,\rho_{v+1}$ | $P+\rho$ at $N,v-1,v,v+1$ | exact minimum |
|---|---:|---:|---:|---|---:|
| Singer cut 20, gap 125 | 2739 | 21 | $21,0,21$ | $73,74,54,75$ | **54**, at $M=2863$ |
| Singer cut 48, gap 194 | 2670 | 17 | $15,0,16$ | $69,68,54,70$ | **54**, at $M=2863$ |
| Singer cut 15, gap 158 | 2706 | 21 | $19,0,19$ | $73,72,54,73$ | **54**, at $M=2863$ |
| Singer unit cut 33 | 2863 | 0 | — | $54$ at $N=v$, then $72$ at $v+1$ | **54**, at $M=2863$ |
| Bose cut 25, gap 139 | 2670 | 21 | $19,0,19$ | $73,72,53,72$ | **53**, at $M=2808$ |

Across all 53 non-unit Singer $q=53$ cuts, $\rho_{v-1}$ ranges from 15 to 21 with median 17; across all 54 cuts, $\rho_{v+1}$ ranges from 16 to 21. There are 867 strict one-step increases and 856 decreases in the displayed consecutive $q=53$ Singer curves. These counts include the original-reset steps, but the cut-20 sequence alone rules out monotonicity.

The normalized exact minima for the largest-gap Singer cuts are:

| $q$ | $N$ | $\rho_N$ | $\rho_{v-1}$ | $\rho_{v+1}$ | $(q+1)/\sqrt N$ |
|---:|---:|---:|---:|---:|---:|
| 5 | 20 | 2 | 1 | 1 | 1.341640786500 |
| 7 | 42 | 2 | 2 | 2 | 1.234426799697 |
| 11 | 102 | 4 | 2 | 2 | 1.188177051572 |
| 13 | 136 | 5 | 3 | 3 | 1.200490095998 |
| 17 | 258 | 6 | 4 | 4 | 1.120631051456 |
| 19 | 326 | 6 | 5 | 5 | 1.107697551243 |
| 23 | 474 | 8 | 6 | 6 | 1.102356509219 |
| 29 | 776 | 9 | 8 | 8 | 1.076937237927 |
| 31 | 886 | 10 | 8 | 9 | 1.075061025093 |
| 37 | 1262 | 13 | 11 | 11 | 1.069680106809 |
| 41 | 1517 | 14 | 11 | 11 | 1.078341948523 |
| 43 | 1670 | 16 | 12 | 12 | 1.076699325311 |
| 47 | 2062 | 15 | 13 | 13 | 1.057053349966 |
| 53 | 2670 | 17 | 15 | 16 | 1.045052549617 |

Thus the finite per-ruler curve does dip below $1.2$ and, in these large cuts, approaches the vicinity of $1$. It is not monotone in $q$, and the finite table is not an asymptotic largest-gap claim. The full Singer/Bose largest-gap and maximum-at-$N$ tables, including exact squared ratios, are `results/family_selected.csv` and `results/family_selected_bose.csv`.

## 4. Cross-answer to the global tradeoff front

The family result removes one possible obstruction argument: a fixed Singer/Bose cut with large $\rho_N(A)$ cannot, by itself, force $\min_M(P(M)+\rho_M(A))$ to remain above $c|A|$ for a constant $c>1$. Its own minimum is exactly $|A|$.

It does **not** show that the actual bridge gaps close. At a fixed $N,M$, the global $R(N,M)$ takes a maximum over all rulers; a different ruler may be the maximizer at each $M$. Therefore
$$\min_M\bigl(P(M)+\max_A\rho_M(A)\bigr)
\quad\text{cannot be replaced by}\quad
\max_A\min_M\bigl(P(M)+\rho_M(A)\bigr)$$
in an upper-bound argument.

This agrees with m2's global small-$N$ finding that $R(N,M)$ itself can increase as $M$ increases. m2 reports zero/one integer bridge gaps through $N=50$, but no ratio below $6/5$ and no asymptotic closing theorem. My required named cross-review, detailed in `CROSS_REVIEW_FRONT1_m2.md`, independently reran the full global curve at $N=7,\dots,12$ and replayed all 1,254 local deletion optima and argmin certificates through $N=50$; it did not rerun the large global censuses at $N=13,\dots,50$.

## 5. Reproduction and artifacts

The accepted source tables are treated as data and copied unchanged:
`data/singer_cuts_source.json` has SHA256 `c62f46c62f3b01263302c7fea9838dc31a61eef54bdd78048c9e72ec1c59a460`; `data/bose_cuts_source.json` has SHA256 `7d35674e13404d91a9e9409e2205000effac1cde7a5d82c7ecd017d90d27bdae`.

Core code and data:

* `all_cuts_highs.py`: Singer parent/cut validation, wrap hypergraphs, exact HiGHS solving, raw projection replay;
* `bose_cuts_highs.py`: the independent-family Bose control;
* `results/sliding_q*.jsonl`, `results/bose_sliding_q*.jsonl`: all 27,709 exact rows;
* `summarize_family.py`, `results/family_summary*.json`, `results/family_selected*.csv`: coverage audit and compact tables;
* `audit_final_tables.py`, `results/final_audit.json`, `final_audit.out`: second packaging pass over all 27,709 rows, including raw retained projections, 778 accepted natural-modulus controls, 778 original resets, exact $P$, zero MIP gaps, and dual bounds equal to every $\rho$;
* `respond_reviews.py`, `results/review_overlap_response.json`: response to both named reviews;
* `review_front1_m2.py`, `results/review_front1_m2.json`, `CROSS_REVIEW_FRONT1_m2.md`: independent Front-1 review;
* successful `sliding_q*.log` and `bose_sliding_q*.log` files. The stopped CP-SAT experiment in `singer_sliding.log` and `results/singer_sliding.json` is incomplete historical work and is not evidence for the final table.

From this directory:
```bash
for q in 2 3 5 7 11 13 17 19 23 29 31 37 41 43 47 53; do
  python3 all_cuts_highs.py --q "$q" --output "results/sliding_q${q}.jsonl" > "sliding_q${q}.log" 2>&1
  python3 bose_cuts_highs.py --q "$q" --output "results/bose_sliding_q${q}.jsonl" > "bose_sliding_q${q}.log" 2>&1
done
python3 summarize_family.py --family singer
python3 summarize_family.py --family bose
python3 audit_final_tables.py
python3 respond_reviews.py
python3 review_front1_m2.py
sha256sum -c SHA256SUMS
```
The scripts resume existing JSONL rows without solving them again; delete or redirect those outputs for a fresh timing run.

NEEDS: A named worker should replay the full non-$q=53$ and Bose sliding tables, while the actual prize-facing question now requires a uniform bound on $\max_A\rho_M(A)$ rather than more per-ruler minima; m2's large global censuses also still need the scoped reviews stated in `CROSS_REVIEW_FRONT1_m2.md`.
FOR THE OWNER: The large Singer/Bose deletion budgets disappear at the original modulus, so these families cannot prove a persistent constant-factor tradeoff gap, but their resets do not control the global maximum over rulers and therefore do not move the conditional prize bound itself.
