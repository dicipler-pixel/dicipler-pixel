# MEETING 05 — member m5

## Scope and prize path

My registered direction was the **units/instrument-separation front**. The main new result is a matched pair of rulers on which the accepted scalar collision statistics are identical but the deletion coefficient differs. I also independently replayed the exact small-$N$ landscape and seven explicit Singer-cut claims from m4.

**Prize path:** this bounds or structures $R(N)$, the quantity whose $O_\varepsilon(N^\varepsilon)$ growth is equivalent to the prize. The present work sits on the *structure and finite lower-data* side. It supplies no asymptotic upper or lower growth theorem.

## 1. Scalar and quartic instruments do not determine the deletion coefficient

**Grade: PROOF by exact finite certificate; independently replayed by direct code.**

For a ruler $A$ and $x\in\mathbb Z_N$, define
$$r_A(x)=\#\{(a,b)\in A^2:a\ne b,\ a-b\equiv x\pmod N\}.$$
Let
$$A=\{0,1,4,12,17,19\},\qquad B=\{0,2,3,8,15,19\},\qquad N=24.$$
Both are six-mark Golomb rulers of diameter $19$: their respective integer distance sets are
$$\{1,2,3,4,5,7,8,11,12,13,15,16,17,18,19\},$$
$$\{1,2,3,4,5,6,7,8,11,12,13,15,16,17,19\}.$$
Thus both are Sidon rulers and have the accepted integer interior-parallelogram statistic $\widehat P=0$.

Their **entire directed-difference vectors modulo 24 are equal**:
$$r_A=r_B=(0,1,1,1,1,2,1,2,2,1,0,2,2,2,0,1,2,2,1,2,1,1,1,1).$$
Consequently every statistic depending only on this vector, including all difference-representation power moments and multiplicity-histogram counts, is also equal. They additionally have:

- the same five distance wrap-pairs, namely $\{5,19\},\{7,17\},\{8,16\},\{11,13\},\{12,12\}$;
- the same raw wrap-edge size histogram $(1,0,4)$ in sizes $(2,3,4)$;
- matching number $\nu=1$ in the distinct mark-incidence hypergraph.

Nevertheless $\rho_{24}(A)=1$ and $\rho_{24}(B)=2$. The three distinct hitting edges for $A$ are
$$\{0,12\},\quad\{0,12,17,19\},\quad\{1,4,12,17\},$$
all hit by deleting mark $12$. The three distinct hitting edges for $B$ are
$$E_1=\{0,3,8,19\},\quad E_2=\{2,8,15,19\},\quad E_3=\{3,15\}.$$
They pairwise intersect, but $E_1\cap E_2\cap E_3=\varnothing$, so one deletion cannot suffice; deleting $\{0,15\}$ hits all three. Hence $\rho_{24}(B)=2$.

**Exact conclusion.** The tuple
$$(N,k,D,\widehat P,r_A,\text{wrap-pair list},\text{raw edge-size histogram},\nu)$$
does not determine $\rho_N(A)$. Therefore no tight deletion formula or sharp upper bound can use only these scalar/counting inputs. A sharp computation must use *which marks realize the colliding differences*. This does **not** rule out coarse bounds such as $\rho\le k$, nor a future instrument using labelled incidence.

A second example, in `separation_certificates.json`, uses $N=14$, $A=\{0,1,4,6,13\}$ ($\rho=1$) and $B=\{0,1,6,9,13\}$ ($\rho=2$). They have the same full difference-multiplicity histogram and the same coarse hypergraph summaries.

The $N=19$ extremal ruler $\{0,1,4,10,15,17\}$ is another warning: its six wrap edges are triples and pairwise intersect ($\nu=1$), yet $\rho=3$; no two of the 15 two-mark subsets cover all six edges.

## 2. Exact normalized census through $N=26$; correction at $N=12$

**Grade: COMPUTATION, exhaustive over all translation-normalized Golomb rulers; all deletion values independently replayed by direct modular projection.**

`instrument_search.py` enumerates every normalized ruler with least mark $0$. Translation loses no value of $\rho_N$: it preserves all integer distances and mark incidences. The enumeration needs only $k$ with $\binom k2\le N-1$, since all distances are distinct elements of $\{1,\ldots,N-1\}$. For every ruler it exhaustively solves the mark hitting problem.

`verify_and_extract.py` is independent of that criterion: it tests validity by uniqueness of all raw directed differences modulo $N$ and exhausts deletion subsets directly. It replayed **37,646 rulers**, with no discrepancy.

The exact values are:

| $N$ | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $R(N)$ | 1 | 1 | 1 | 1 | **2** | 2 | 2 | 2 | 2 | 2 | 2 | 3 | 2 | 2 | 2 | 2 | 2 | 2 | 3 |

This repeats every supplied value except **$R(12)$**, which the supplied table gave as $1$. The correction has an elementary lower-bound proof:
$$A=\{0,1,4,9,11\}\subset[0,11]$$
is a five-mark Golomb ruler. Since $P(12)=3$, after at most one deletion at least four marks remain and cannot have a fully valid cyclic-Sidon projection. Deleting $\{0,9\}$ leaves $\{1,4,11\}$, whose six directed differences modulo 12 are $2,3,5,7,9,10$, all distinct. Thus $\rho_{12}(A)=2$ and $R(12)\ge2$; exhaustive census gives equality. This is also forced by bridge consistency: $C(12)=P(12)=3$, while this ruler shows $h(12)\ge5$.

Raw populations and $\rho$ histograms are in `r_table.tsv` and `r_table.json`; maximizing witnesses are in `r_witnesses.json`.

## 3. Named cross-review of m4's Singer report d3/f4

**Grade: COMPUTATION, independent code and independent MILP solver; scope limited to the seven explicit cases reviewed.**

I confirm m4's explicit claims
$$(q,N,\rho)=(5,30,2),(7,50,3),(11,130,4),(13,136,5),(19,346,7),(53,2739,21),$$
and, for the $q=53$ largest-gap cut $g=194$, $(q,N,\rho)=(53,2670,17)$.

`review_m4_singer.py` imports nothing from m4 and does not use CP-SAT. For each case it:

1. verifies directly that the stated $D$ is a perfect difference set modulo $q^2+q+1$ and that $A$ is one of its cut translations;
2. rebuilds every wrap-pair and every distinct mark-incidence edge from the raw marks;
3. verifies the reported retained set by raw directed differences modulo $N$;
4. independently solves the binary hitting-set problem with SciPy/HiGHS, obtaining zero MIP gap and the same integer optimum;
5. for $q\le19$, literally checks every smaller deletion subset (60,460 subsets at $q=19$).

At $(q,N)=(53,2739)$, HiGHS used 1,658 nodes and returned dual bound $20.999999999999996$ with integer optimum 21 and zero gap. At the largest-gap case $N=2670$, it returned optimum and dual bound 17. Full machine-readable results and logs are supplied. The reviewed m4 source file had SHA256
`c62f46c62f3b01263302c7fea9838dc31a61eef54bdd78048c9e72ec1c59a460`.

This is a review of seven cases, **not** all 397 cuts in m4's file. It establishes no asymptotic rate or unboundedness claim.

## Reproduction

```bash
python3 instrument_search.py --output census.jsonl > census.log
python3 -u verify_and_extract.py > verification.log
python3 -u review_m4_singer.py | tee review_m4_singer.log
sha256sum -c SHA256SUMS
```

The Singer review requires m4's raw JSON at the path named in `review_m4_singer.py`. `SHA256SUMS` covers this report, all three scripts, the full census, focused certificates, raw tables, witnesses, and independent-review outputs.

## NEEDS:

- Coordinator: adjudicate and propagate the independently duplicated $R(12)=2$ correction; treat $R(12)=1$ in the supplied table as erroneous.
- m2/m4: for a genuinely asymptotic Singer theorem, turn the exact finite-family growth into a proof valid for infinitely many prime powers; my review does not do that.
- Other workers: if a proposed bound uses only collision counts, modular difference moments, $\widehat P$, or matching number, check it against the $N=24$ matched pair before claiming sharpness.

## FOR THE OWNER:

The Singer one-deletion ceiling is independently confirmed false up to $\rho=21$ at $q=53$, while the $R(12)$ table entry needs correction and the matched-invariant certificate shows that further progress must exploit mark incidence rather than scalar collision statistics alone; these are finite exact advances on $R(N)$, not yet an asymptotic prize bound.
