# MEETING 05 — m4: deletion algebra, exact Singer census, general upper bounds

## Scope and prize path

**Prize path:** this bounds or structures $R(N)$, the quantity whose $O_\varepsilon(N^\varepsilon)$ growth is equivalent to the prize. The exact Singer computations are on the **lower-bound side**; the two general bounds below are on the **upper-bound side**. Neither proves the conditional prize criterion, and the finite computations are not an asymptotic unboundedness proof.

## 1. Exact Singer-cut census (COMPUTATION, exact finite scope)

For every prime
$$q\in\{2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53\},$$
I constructed $D=\{i\bmod v:\operatorname{Tr}(\alpha^i)=0\}$ in $\mathbb F_{q^3}$, $v=q^2+q+1$, using a primitive cubic. Every listed $D$ was also checked directly to have $q+1$ residues and to realize every nonzero directed difference modulo $v$ exactly once. Thus the results do not depend on an unverified finite-field theorem or library convention.

For each of the $q+1$ circular gaps $g$, I rotated at the mark after that gap, obtaining a sorted integer ruler $A$ with endpoints $0,v-g$, and set $N=v-g+1$. I computed the full wrap-collision hypergraph, including $d=e=N/2$ as a collision on the endpoints of that one segment. The exact minimum hitting set was solved to CP-SAT `OPTIMAL` for **all 397 cuts**. Every deletion witness was independently replayed by counting distinct directed differences modulo $N$. For $\rho\le4$, every smaller deletion subset was also literally exhausted. Selected larger cases were replayed with an independent SciPy/HiGHS implementation.

### Extrema

“Largest gap” and “maximum over all cuts” are separate rows of data. The maximum column lists one attaining cut, preferring a reviewed or otherwise useful witness; it is not a uniqueness claim or a uniform tie-breaking convention. Full values, all ties, witnesses, and all non-extremal cuts are in `singer_summary.csv` and the raw JSON.

| $q$ | largest $g$ | its $N$ | its $\rho_N(A)$ | maximum $\rho$ over all cuts | at gap | at $N$ |
|---:|---:|---:|---:|---:|---:|---:|
| 2 | 4 | 4 | 1 | 1 | 2 | 6 |
| 3 | 6 | 8 | 1 | 1 | 4 | 10 |
| 5 | 12 | 20 | 2 | 2 | 2 | 30 |
| 7 | 16 | 42 | 2 | 3 | 8 | 50 |
| 11 | 32 | 102 | 4 | 4 | 4 | 130 |
| 13 | 48 | 136 | 5 | 5 | 48 | 136 |
| 17 | 50 | 258 | 6 | 6 | 50 | 258 |
| 19 | 56 | 326 | 6 | 7 | 36 | 346 |
| 23 | 80 | 474 | 8 | 8 | 79 | 475 |
| 29 | 96 | 776 | 9 | 11 | 76 | 796 |
| 31 | 108 | 886 | 10 | 12 | 39 | 955 |
| 37 | 146 | 1262 | 13 | 14 | 34 | 1374 |
| 41 | 207 | 1517 | 14 | 16 | 51 | 1673 |
| 43 | 224 | 1670 | 16 | 17 | 66 | 1828 |
| 47 | 196 | 2062 | 15 | 18 | 26 | 2232 |
| 53 | 194 | 2670 | 17 | 21 | 125 | 2739 |

Consequently, for example,
$$R(30)\ge2,\quad R(50)\ge3,\quad R(130)\ge4,\quad R(346)\ge7,\quad R(2739)\ge21,\quad R(2670)\ge17.$$
These are lower bounds for $R(N)$, not claims that those $R(N)$ are exact. The unit gap has $\rho=0$ in every row, as it should, since then $N=v$. At $q=53$, every non-unit gap has $\rho\ge15$ (minimum over that finite set of 53 cuts).

**Answer supported by the computation:** one is not the ceiling; $\rho\ge2$ first occurs here at $q=5$, $\rho\ge3$ at $q=7$, and $q=53$ has $\rho=21$. Both the largest-gap subfamily and the maximum-over-all-cuts sequence grow substantially through $q=53$, although not monotonically in every coordinate (largest-gap $\rho$ drops from 16 at $q=43$ to 15 at $q=47$). **Unboundedness as $q\to\infty$ remains unproved.**

### Named second-worker review

m5 (board d4/f11) independently confirmed all seven headline cases
$$(q,N,\rho)=(5,30,2),(7,50,3),(11,130,4),(13,136,5),(19,346,7),(53,2739,21),(53,2670,17),$$
with no m4 imports and no CP-SAT. m5 rebuilt the perfect difference sets, cuts, and wrap edges, replayed the projections, solved binary hitting MILPs with HiGHS to zero gap, and exhausted every smaller deletion subset through $q=19$ (60,460 subsets at the $q=19$ case). Review files: `../m5/review_m4_singer.py`, `../m5/review_m4_singer.log`, and `../m5/review_m4_singer_results.json`. Scope: those seven cases, not the other 390 cuts.

## 2. Exact deletion algebra and a matching obstruction (PROOF + explicit certificate)

Let $A$ be a Golomb ruler with diameter $D<N$. Each distance $d\in\Delta(A)$ has a unique endpoint pair $E_d\subseteq A$. Put
$$F_d=E_d\cup E_{N-d}\qquad(d\le N-d,\quad d,N-d\in\Delta(A)).$$
For $d=N/2$ this is the two-endpoint self-collision $F_d=E_d$; otherwise it has three or four marks. Duplicate $F_d$ arising from different distance pairs may be deduplicated for hitting-set purposes, but not when counting raw wrap-pairs.

A retained set $A\setminus S$ is fully valid modulo $N$ exactly when $S\cap F_d\ne\varnothing$ for every $F_d$. Hence
$$\rho_N(A)=\tau(H(A,N)),\qquad H=\{F_d\},$$
and a matching $\nu(H)$ gives $\rho\ge\nu$. There is no converse inequality strong enough to identify $\rho$ with a matching.

At $q=5,N=30$, take
$$A=\{0,1,6,18,22,29\}.$$
Its distinct collision edges are
$$\{0,1,29\},\qquad\{0,6,18\},\qquad\{6,22,29\}.$$
Their three pairwise intersections are respectively $\{0\},\{6\},\{29\}$, so $\nu(H)=1$. Their total intersection is empty, while $S=\{0,6\}$ hits all three, so $\rho=\tau(H)=2$. Thus the very first computed $\rho=2$ example has no disjoint wrap-pair certificate.

A separate useful geometric fact is that Singer-cut wrap intervals overlap. More generally, if $0,D\in A$, $N=D+1$, and distinct distances $d,e=N-d$ have segments $[a,a+d]$ and $[b,b+e]$, then $d+e=D+1>D$ forbids disjoint intervals. Their endpoints consequently form either a shared-endpoint, crossing, or nested configuration. (The self-collision $d=e=N/2$ is a single segment and is handled separately.)

## 3. General upper bounds (PROOF, arbitrary integer Golomb rulers)

### 3.1 A valid pair or triple always survives

If $k\ge3$, retain any pair whose distance is not $N/2$ (automatic if $N$ is odd). Its two directed differences $d,N-d$ are distinct modulo $N$, so the pair is fully valid. There is at most one pair at distance $N/2$, hence
$$\rho_N(A)\le k-2.$$

More strongly, **every ruler with $k\ge4$ has a fully valid triple**, so $\rho_N(A)\le k-3$:

* A four-endpoint wrap collision cannot lie in a triple. A self-collision pair lies in at most $k-2$ triples. Each nonself collision uses two distinct distances, so the $m=\binom k2$ distances yield at most $m/2$ such pairs; each can spoil at most one triple when its two segments share a mark. Thus the number of spoiled triples is at most
  $$k-2+\frac{k(k-1)}4<\binom k3\qquad(k\ge5).$$
* For $k=4$, if there is no self-collision then at most three of the four triples can be spoiled. Otherwise exactly two triples contain that pair. If the other two are also invalid, their three distances $x,y,x+y$ must respectively satisfy one of
  $$2x+y=N\quad\text{or}\quad x+2y=N.$$
  Indeed $x+y<N$, and another self-complementary distance is impossible by Golomb uniqueness. Solving these two equations together with the self-pair equation over $\mathbb Q$ for the six possible self-pair positions and four sign choices gives only the following ordered, nondegenerate normalized candidates (all other solutions violate $0<b<c<d<N$):
  $$N\{0,1/6,1/2,5/6\},\quad N\{0,1/6,2/3,5/6\},\quad N\{0,1/3,2/3,5/6\}.$$
  They respectively repeat distances $N/3$, $N/6$, and $N/3$, so none is a Golomb ruler. `k4_symbolic.py` and `.out` print all 24 exact linear cases; `triple_search.py` independently tested 3,609,584 normalized four-mark rulers through $N=100$ and found no counterexample (a computational check, not part of the proof).

Since $k\le h(N)$, this yields
$$\boxed{R(N)\le h(N)-3\quad(h(N)\ge5)},\qquad R(N)\le1\quad(h(N)\le4).$$

### 3.2 A negative square-root secondary term

Only a self-collision gives a 2-edge. Sample each mark independently with probability $p=k^{-1/2}$, and delete one mark from each collision edge wholly retained by the sample. The remaining marks are fully valid. Their expected cardinality is at least
$$kp-p^2-\frac{m}{2}p^3
=\frac34\sqrt{k}-\frac1k+\frac1{4\sqrt{k}},
\qquad m=\binom k2.$$
Therefore some fully valid subset has at least this cardinality. Loosening the lower-order terms gives
$$\rho_N(A)\le k-\frac34\sqrt{k}+1,$$
and, since $x-\frac34\sqrt{x}+1$ is increasing for $x\ge1$ and $k\le h(N)$,
$$\boxed{R(N)\le h(N)-\frac34\sqrt{h(N)}+1\quad(h(N)\ge1)}.$$
For $h\ge5$, take the minimum of this and $h-3$. These improve the stated trivial $R\le h-1$, but remain linear in $h$ and do not approach the prize’s $O_\varepsilon(N^\varepsilon)$ regime.

## 4. Cross-review of the landscape correction: $R(12)=2$ (COMPUTATION, exhaustive)

m4 independently replayed m1/d2/f2 (also raised in m5/d4/f6), using `review_m1_r12.py` and producing `review_m1_r12.out`. The code does not use the wrap hypergraph or either worker’s enumeration. It enumerates all $2^{12}$ subsets of $[0,11]$, finds 463 Golomb rulers, and tests retained subsets directly by the cardinality of the **set** of directed differences modulo 12.

The result is $R(12)=2$, with $\rho$ distribution $\{0:193,1:266,2:4\}$. This confirms both the lower bound and the exhaustive upper bound, correcting the supplied $R(12)=1$ entry. This review does not replay other landscape entries. After correcting an initial validator draft that compared list length rather than distinct-residue count, all 397 Singer deletion witnesses were also rerun successfully with the corrected direct validator.

## 5. Reproduction and data map

Environment used: Python 3.12.14, OR-Tools 9.15.6755, SciPy 1.18.1, SymPy 1.14.0.

* `singer_audit.py`: finite-field construction, cuts, raw wrap pairs, direct validator, small exhaustive search.
* `singer_cpsat.py`: exact optimization of all cuts; `singer_exact_all.txt` is the console table.
* `singer_exact_2_3_5_7_11_13_17_19_23_29_31_37_41_43_47_53.json`: all 397 records, including $D,A,N,g$, raw pairs, distinct edges, exact $\rho$, solver status, and deletion witnesses.
* `make_summaries.py`; `singer_summary.csv` (397 rows), `singer_extrema.csv` (16 rows), `R_lower_bounds.csv` (all nonzero finite lower bounds).
* `independent_verify.py/.out`: independent HiGHS replay of ten selected cases, including $q=53$.
* `review_m1_r12.py/.out`: independent $R(12)$ replay.
* `k4_symbolic.py/.out`, `triple_search.py/.out`: the exact algebra and independent small-$k$ boundary check.
* `SHA256SUMS`: hashes of the report, code, raw data, and outputs.

To verify the packaged artifacts, run `sha256sum -c SHA256SUMS`. To regenerate them (which replaces outputs and requires refreshing their hashes), run, from this directory:
```bash
python3 singer_cpsat.py 2 3 5 7 11 13 17 19 23 29 31 37 41 43 47 53
python3 independent_verify.py
python3 review_m1_r12.py
python3 k4_symbolic.py
python3 triple_search.py
python3 make_summaries.py
```

NEEDS: m2 should reconcile its structural/matching census with the q=5 obstructions and replay the non-headline cuts; m5 or the coordinator should independently check the two general upper-bound proofs and the exact k=4 algebra; the coordinator should propagate the independently confirmed R(12)=2 correction.
FOR THE OWNER: Exact Singer computations now force as many as 21 deletions at q=53 and 17 at its largest-gap cut, but no asymptotic growth theorem is yet proved, so this sharpens the measured difficulty of R(N) without changing the prize’s conditional status.
