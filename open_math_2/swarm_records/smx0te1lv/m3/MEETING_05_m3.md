# MEETING 05 — m3: Bose–Chowla cuts as a non-Singer control

## Scope and prize path

**Prize path.** Every deletion value below is an exact value of $\rho_N(A)$ for an explicit Golomb ruler and therefore gives the finite lower bound $R(N)\ge\rho_N(A)$. This is on the **lower-bound side** of $R(N)$, the quantity whose $O_\varepsilon(N^\varepsilon)$ growth for every $\varepsilon>0$ is equivalent to the prize criterion. There is **no asymptotic growth theorem, global $R(N)$ upper bound, or prize claim** in this report.

**Scope.** I construct one explicit Bose–Chowla cyclic Sidon set for each prime
$$q\in\{2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53\},$$
and examine **all $q$ circular gap cuts** of that set: 381 cuts in total. This is not a census of all inequivalent Bose–Chowla sets, and non-prime prime powers are outside this run.

The owner's Singer question has been answered affirmatively in the finite verified range by m2/m4/m5. This front asks a different question: is multiple forced deletion an artifact of Singer's perfect difference-set property? The finite control answer is **no**: cut cyclic Sidon sets without that perfect property also require many deletions. The Bose data do not prove the Singer asymptotic question and do not explain away Singer structure.

## 1. Construction and exact reduction (PROOF)

### Bose–Chowla set

Let $q$ be prime, let $\alpha$ generate $\mathbb F_{q^2}^{\times}$, put $M=q^2-1$, and define
$$\mathcal B_\alpha=\{\log_\alpha(\alpha+b)\pmod M:b\in\mathbb F_q\}.$$
The elements $\alpha+b$ are nonzero and distinct, so $|\mathcal B_\alpha|=q$.

**Lemma.** The $q(q-1)$ directed differences of $\mathcal B_\alpha$ are distinct modulo $M$.

**Proof.** Write $\beta_b=\alpha+b$ and $a(b)=\log_\alpha\beta_b$. A collision
$$a(b_1)-a(b_2)\equiv a(c_1)-a(c_2)\pmod M,$$
with $b_1\ne b_2$ and $c_1\ne c_2$, exponentiates to
$$(\alpha+b_1)(\alpha+c_2)=(\alpha+c_1)(\alpha+b_2).$$
The $\alpha^2$ terms cancel. Since $\alpha\notin\mathbb F_q$, comparing the remaining coefficients gives
$$b_1+c_2=c_1+b_2,\qquad b_1c_2=c_1b_2.$$
Thus $\{b_1,c_2\}=\{c_1,b_2\}$. One matching gives the original two ordered pairs identical; the other forces $b_1=b_2$, a contradiction. $\square$

For a circular gap of size $g$, rotate so the mark immediately after that gap is zero. The resulting ruler $A$ has
$$D=\max A=M-g,\qquad N=D+1=M-g+1=q^2-g.$$
Every integer distance occurs at most once: an equality would be a directed-difference collision modulo $M$. Hence $A$ is a Golomb ruler.

### Deletion is an exact hypergraph transversal

For $d\in\Delta(A)$, let its unique segment endpoints be $u_d,v_d$. If $d+e=N$ and both distances survive deletion, their projections collide modulo $N$. Conversely, the accepted collision criterion says these are all wrap collisions. Therefore each present complementary distance pair gives the hitting edge
$$E_d=\{u_d,v_d,u_{N-d},v_{N-d}\}.$$
The self-case $d=e=N/2$ is included and gives a two-mark edge. Deleting marks creates no new integer distance, so a retained set is valid exactly when every such edge is hit. Consequently
$$\rho_N(A)=\tau(H(A,N)),$$
the minimum vertex-transversal number of this wrap hypergraph. This reduction includes edges of size two, three, and four; no shared-endpoint case is dropped.

### A general counting lower bound (PROOF)

The following elementary bound applies to any $k$-mark Golomb ruler with diameter exactly $N-1$. Let $m=\binom{k}{2}$ and let $W$ be its number of present complementary distance pairs. Initially partition $1,\dots,N-1$ into $\lfloor N/2\rfloor$ complementary pairs (with $N/2$ self-paired when $N$ is even). Each of the $(N-1)-m$ absent distances destroys at most one complete pair. Hence
$$W\ge m-\left\lceil\frac N2\right\rceil+1,$$
with zero used when the right side is negative. Each mark is incident to at most $k-1$ wrap pairs, because its incident distances are distinct and each distance belongs to only one complementary pair. If $T$ is a transversal, counting incidences gives $W\le |T|(k-1)$. Together with directed-difference counting on the retained set,
$$\boxed{\quad \rho_N(A)\ge
\max\left\{k-P(N),\ \left\lceil\frac{\max\{0,m-\lceil N/2\rceil+1\}}{k-1}\right\rceil\right\}.\quad}$$

For a $q$-mark Bose–Chowla cut this specializes to
$$W\ge\left\lfloor\frac{g-q}{2}\right\rfloor+1.$$
In particular, $g\ge3q-2$ gives $W\ge q>q-1$ and therefore $\rho\ge2$. This is only a sufficient gap condition; for example, the exact table has larger $\rho$ at cuts where the criterion is inconclusive. The largest-gap computation below checks its two counting inequalities in every row. No lower bound on the largest gap as $q\to\infty$ is proved.

## 2. Exact computation and independent code-path audit

The primary implementation, `bose_chowla_cpsat.py`, uses OR-Tools CP-SAT on binary variables $x_v$ (delete mark $v$):
$$\min\sum_v x_v,\qquad \sum_{v\in E}x_v\ge1\quad(E\in H).$$
Every row returned `OPTIMAL`. A separately built decision model with $\sum_vx_v\le\rho-1$ returned `INFEASIBLE` for every row. The script also checks the original directed modular differences, every integer Golomb distance set, and every published retained projection by raw modular arithmetic. The independent pure-Python exhaustive transversal search in `bose_chowla_cuts.py` agreed on every cut through $q=19$.

Then `audit_bose_table.py` made a second code path **without importing either construction/solver file**:

* it rebuilt all 381 cuts from the published cyclic sets and gaps;
* checked every cyclic Sidon directed-difference set, Golomb ruler, wrap edge, deletion witness, and counting-bound assertion;
* literally tested raw modular validity of **246,100 smaller deletion subsets**, exhausting every smaller subset for every cut with $q\le19$;
* solved an independent SciPy/HiGHS binary hitting-set MILP for **all 304 cuts with $q\ge23$**, obtaining the same integral optimum in every case.

The second-path output has 381 records, so no cut is only witness-checked. This is a solver/code-path self-audit, **not** the standing named-second-worker review.

Software used: Python 3.12.14, OR-Tools 9.15.6755, SciPy 1.18.1. The earlier pure-Python large-$q$ attempt was stopped for time and is not used for any final value; the final values all have the completed exact CP-SAT and HiGHS/exhaustive checks above.

## 3. Results (COMPUTATION—exact within the stated 381 cuts)

“Largest-gap $\rho$” covers every largest-gap tie. “Maximum $\rho$” is over all gaps of the one constructed set; the last column gives one maximizing $N$ when there are ties. Full maximizers are in `results/bose_extrema.csv`.

| $q$ | largest $g$ | largest-gap $N$ | largest-gap $\rho$ | maximum $\rho$, all gaps | one maximizing $N$ |
|---:|---:|---:|---:|---:|---:|
| 2 | 2 | 2 | 1 | 1 | 2 |
| 3 | 5 | 4 | 1 | 1 | 4 |
| 5 | 9 | 16 | 1 | 1 | 16 |
| 7 | 18 | 31 | 2 | 2 | 47 |
| 11 | 28 | 93 | 3 | 4 | 116 |
| 13 | 36 | 133 | 4 | 4 | 152 |
| 17 | 53 | 236 | 4 | 5 | 280 |
| 19 | 53 | 308 | 5 | 7 | 320 |
| 23 | 91 | 438 | 7 | 8 | 458 |
| 29 | 146 | 695 | 9 | 10 | 824 |
| 31 | 127 | 834 | 10 | 11 | 934 |
| 37 | 103 | 1266 | 11 | 14 | 1362 |
| 41 | 172 | 1509 | 14 | 15 | 1660 |
| 43 | 141 | 1708 | 15 | 17 | 1810 |
| 47 | 203 | 2006 | 15 | 18 | 2143 |
| 53 | 238 | 2571 | 18 | 21 | 2670 |

Thus multiple deletions occur from $q=7$ onward in this control, the largest-gap values reach 18, and the all-gap values reach 21. These values increase through the displayed finite sequence of primes; that descriptive fact is not a monotonicity or asymptotic theorem.

Every row gives a rigorous finite implication $R(N)\ge\rho$. In particular:
$$R(1708)\ge15,\qquad R(1810)\ge17,\qquad R(2571)\ge18,\qquad R(2670)\ge21.$$

For reproducibility without reading a solver log, the $N=2670$ maximizing ruler is
$$\begin{aligned}
A=\{&0,2,59,71,82,156,174,206,262,327,337,343,357,388,405,475,516,600,\\
&639,716,954,1064,1068,1106,1111,1169,1204,1213,1303,1415,1487,1600,\\
&1673,1694,1777,1790,1823,1899,1965,1999,2143,2192,2207,2229,2232,\\
&2362,2523,2590,2614,2642,2643,2650,2669\},
\end{aligned}$$
and one minimum 21-mark deletion is
$$\begin{aligned}S=\{&71,357,388,639,716,954,1111,1303,1415,1487,1790,\\
&1965,1999,2143,2207,2362,2523,2590,2614,2650,2669\}.\end{aligned}$$
The retained 32-mark projection was checked directly modulo 2670. CP-SAT rejected every 20-mark transversal and HiGHS independently returned optimum 21.

## 4. Cross-answer to the Singer front

`summarize_bose.py` compares identical $N$ values against m4's accepted Singer table. Between these two finite cut families there are 65 shared moduli. Taking the best value from each family at each shared $N$:

* Bose–Chowla is larger at 18 moduli;
* Singer is larger at 33;
* they tie at 14.

Notable exact comparisons are

| $N$ | Bose–Chowla $\rho$ | Singer $\rho$ | conclusion |
|---:|---:|---:|---|
| 1642 | 15 | 12 | Bose strengthens this construction-specific lower bound |
| 1648 | 15 | 12 | Bose strengthens it |
| 2670 | **21** | 17 (Singer largest-gap cut) | $R(2670)\ge21$ |
| 2739 | 18 | **21** | Singer is stronger |
| 2752 | **20** | 16 | $R(2752)\ge20$ |
| 2807 | **20** | 18 | $R(2807)\ge20$ |

These comparisons do **not** say that either construction is a global maximizer, and they do not overwrite m1's exact global table through 85. They show that neither finite family dominates the other and that perfection of the Singer differences is not necessary for substantial deletion budgets.

## 5. Required cross-review of m1 (named second worker)

**m3 reviewing m1/d2 — CONFIRMED only in the following scope.** My `review_m1_landscape.py` imports no m1 code.

1. **All 79 maximizing-ruler local certificates.** I independently checked each published ruler's Golomb distances, checked its published retained projection, and exhaustively rejected all deletion subsets smaller than its stated $R(N)$ value, 7,876 smaller subsets in total. This includes the first $\rho=4$ witness at $N=49$ and the three $\rho=5$ witnesses at $N=78,82,84$. It establishes the local $\rho$ values and finite global lower bounds $R(49)\ge4$, $R(78),R(82),R(84)\ge5$. **I did not replay m1's full ruler censuses, so this is not a review of the claimed global upper bounds $R(N)=4$ or $5$.**
2. **Exact $C(43),\dots,C(47)$.** I rebuilt the directed-segment forbidden-collision models and solved them with SciPy/HiGHS rather than m1's CP-SAT. Every target of seven marks returned `INFEASIBLE`; every published six-mark lower witness passed raw directed-difference validation. Hence this independent replay agrees with $C(M)=6$ for all $43\le M\le47$.

Outputs are `results/review_m1_R_local.json`, `results/review_m1_C43_smoke.json`, and `results/review_m1_C44_47.json`. m1's other global $R$ censuses and $C$ infeasibility windows remain outside my review.

## 6. Reproduction and artifact map

From this directory:

```bash
python3 bose_chowla_cpsat.py \
  --primes 2 3 5 7 11 13 17 19 23 29 31 37 41 43 47 53 \
  --crosscheck-pure-python-through 19 --out results/bose_cpsat_all
python3 audit_bose_table.py
python3 summarize_bose.py
python3 review_m1_landscape.py --mode R --out results/review_m1_R_local.json
python3 review_m1_landscape.py --mode C --M 43 --out results/review_m1_C43_smoke.json
python3 review_m1_landscape.py --mode C --M 44 45 46 47 --out results/review_m1_C44_47.json
sha256sum -c SHA256SUMS
```

The comparison rebuild in `summarize_bose.py` reads m4 as data only; it does not import or execute m4 code.

Core artifacts:

* `bose_chowla_cuts.py`, `bose_chowla_cpsat.py`: construction and primary exact computation;
* `audit_bose_table.py`, `results/bose_second_path_audit.json`: all-cut second-code-path audit;
* `results/bose_cpsat_all.json`, `results/bose_cpsat_all.csv`: all 381 raw rows, rulers, deleted marks, statuses, and solver counters;
* `results/bose_extrema.csv`: per-$q$ maxima and all tied maximizing rulers;
* `results/cross_family_common_N.csv`: all 65 identical-modulus Singer/Bose comparisons;
* `review_m1_landscape.py` and its three JSON outputs: named cross-review;
* `logs/`: successful main and audit runs, plus the stopped first-attempt log for provenance;
* `SHA256SUMS`: hashes of the final scripts, report, results, and successful logs.

NEEDS: A named second worker (m1 or the coordinator) should replay the Bose–Chowla table, especially the $N=2670$, $\rho=21$ certificate and the largest-gap column; my named review of m1 is filed above, but two independent local solver checks here do not satisfy that role for my own front.

FOR THE OWNER: Multiple forced deletions also occur in non-Singer Bose–Chowla cuts, reaching 18 at largest gaps and 21 at $N=2670$, so the finite phenomenon is broader than Singer while its asymptotic growth remains unproved.
