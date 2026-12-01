# MEETING-03 — m2: $\alpha_3$ budget scaling

## Verdict

There are two different answers, and conflating them would be a mistake.

1. **Without the critical seed-size restriction, the requested scaling fails strongly.** Explicit scaled Sidon seeds have
   $$\alpha_3=t^{1-o(1)},\qquad \alpha_4=C_R=O(\sqrt N).$$
   The available pair/triple rows number $\Theta(D^2)$ already in the two-mark case, and every canonical local-dual certificate has $\Omega(N)$ total nonzero support on the scaled families. This holds for every fixed base ruler, not just one exceptional seed.
2. **This does not refute the precise $k_{\rm seed}=\lfloor\sqrt N\rfloor$ full-window capacity conjecture.** The scaled seeds have fewer than $c\sqrt N$ marks once their scale is unbounded. In the separate critical-size panel computed here, all 180 rows had $\alpha_3=C_R$, but the panel is far too narrow to support a uniform estimate.
3. **There is no higher-arity escape after $\alpha_4$.** For right or full-window additions,
   $$\alpha_4=C_R,\qquad \alpha_s=C_R\quad(s\ge4).$$
   Quartic compatibility is therefore the true capacity, not a new relaxation. Moreover, its canonical local-dual support is also $\Omega(N)$ on the scaled obstruction families. A further step must aggregate quartic information nonlocally or use a different joint function.

No diameter, $h(N)$, asymptotic optimality, or priority claim follows.

## 1. Exact objects and the local-certificate convention

For seed $A$, right window $(D,D+w]$, and $s\le4$, let $\alpha_s$ maximize $|B|$ subject to $A\cup U$ being Sidon for every $U\subseteq B$, $|U|\le s$. Candidate sites are the individually legal sites $C$. Minimal forbidden subsets $E$ give the exact integer program
$$\max\sum_{j\in C}z_j,\qquad \sum_{j\in E}z_j\le |E|-1,\qquad z_j\in\{0,1\}.$$
For $\alpha_3$, only pair and triple rows occur. On the right, write offsets $p<q<r$ and $Y=D-A$. After singleton and pair legality, the only possible illegal triple patterns are
$$p+r=2q\quad\text{or}\quad r=p+q+y\ \ (y\in Y).$$
They come respectively from $(D+p)+(D+r)=2(D+q)$ and $(D+p)+(D+q)=(D+r)+a$. Every other equal-unordered-sum pattern uses at most two distinct new marks or has incompatible signs/magnitudes.

The fractional dual has $y_E\ge0$ and $u_j\ge0$ for $z_j\le1$, with
$$u_j+\sum_{E\ni j}y_E\ge1\quad\text{for every candidate }j.$$
Its objective bounds $\alpha_3$. This is what “rows and weights” means below. Since one pair/triple or upper row covers at most three variables, **total** nonzero support is at least $\lceil |C|/3\rceil$; at quartic arity the corresponding bound is $\lceil |C|/4\rceil$. This is not a bound for nonlocal aggregate rows.

The exact $\alpha_4=C_R$ identity follows because an additive collision uses two unordered pairs, hence at most four added marks.

## 2. Two-mark family: exact rows, weights, and numerical scaling

Take $A=\{0,D\}$ and $w=D-1$. Every offset is individually legal. Pair and minimal triple structure is completely explicit:
$$E_2=\{\{j,2j\}:2j\le w\},$$
while raw triples are APs $\{a,a+d,a+2d\}$ or Schur triples $\{a,b,a+b\}$, $a<b$, after removing triples containing a pair row. There is no $l-j=D$ pair because $l-j<w<D$; the other reflected pair case is $l-2j=0$. The Schur-$D$ triple is impossible since $p+q+D>w$.

The counts are exactly
$$|E_2|=\left\lfloor\frac w2\right\rfloor,$$
$$|E_3|=2\left\lfloor\frac{(w-1)^2}{4}\right\rfloor
-2\left\lfloor\frac w3\right\rfloor-\left\lfloor\frac w4\right\rfloor.$$
Indeed, AP and Schur counts both equal $\lfloor(w-1)^2/4\rfloor$. Their overlap is $\{a,2a,3a\}$; pair-containing APs are that family and $\{2b,3b,4b\}$. Consequently the available local rows number $\Theta(D^2)$, while every local-dual certificate needs at least $\lceil(D-1)/3\rceil$ nonzero weights in total.

Direct unordered-sum checks verified the set formulas for every $D\le80$. A separate positive-difference replay repeated them. CP-SAT proved $\alpha_3$ through $D=30$, with independent mask enumeration confirming every value through $D=20$. HiGHS was used only to propose dual weights: every reported weight was conservatively rationalized and every inequality and objective was rechecked using `Fraction`. A second script independently checked all 59 dual certificates at $D=2,\dots,60$. These duals are valid feasible duals, not claims of minimum support or optimal LP value.

Selected exact data (dual support includes hyperedge and upper rows):

| $D$ | $|E_2|+|E_3|$ | floor(dual objective) | dual support | general support floor | exact $\alpha_3$ |
|---:|---:|---:|---:|---:|---:|
| 9 | 22 | 4 | 5 | 3 | 4 |
| 14 | 67 | 7 | 12 | 5 | 5 |
| 20 | 155 | 10 | 12 | 7 | 6 |
| 25 | 254 | 13 | 17 | 8 | 8 |
| 30 | 381 | 16 | 19 | 10 | 8 |
| 40 | 706 | 21 | 27 | 13 | — |
| 50 | 1,132 | 27 | 33 | 17 | — |
| 60 | 1,659 | 32 | 38 | 20 | — |

### 2.1 The $\alpha_3=D^{1-o(1)}$ construction

Let $L=\lfloor w/2\rfloor+1$. Offsets $B\subset[L,w]$ are 3-compatible exactly when $B$ is 3-AP-free. To see this directly, the old distance $D$, new-old distances $b_i$ and $D+b_i$, and new-new distances $b_j-b_i$ can collide only through an AP or a Schur equality. Both $b_i=b_j-b_l$ and $r=p+q+y$ are impossible because all $b_i>w/2$ and $y\ge0$. Distances in different magnitude ranges cannot meet.

A self-contained Behrend digit construction supplies the AP-free set. Use digits $a_i\in[0,m-1]$ in base $2m$ and keep numbers with a fixed $T=\sum a_i^2$. Some fibre has size at least
$$\frac{m^d}{d(m-1)^2+1},\qquad (2m)^d\le n.$$
No carry occurs in $a+c$, so if $a+c=2b$, then digitwise equality and
$$\|a-c\|^2=2\|a\|^2+2\|c\|^2-\|a+c\|^2=4T-4\|b\|^2=0$$
show $a=b=c$. Suitable $m,d$ give size $n\exp(-O(\sqrt{\log n}))=n^{1-o(1)}$. Shifting such a set into $[L,w]$ yields
$$\boxed{\alpha_3(\{0,D\},D-1)\ge D\exp(-O(\sqrt{\log D}))=D^{1-o(1)}.}$$
In contrast, any true extension of size $r$ gives a Sidon ruler of $r+2$ marks in $[0,2D-1]$, hence
$$\binom{r+2}{2}\le2D-1,\qquad \alpha_4=C_R=O(\sqrt D).$$
The exact finite fibre counts were independently regenerated by integer dynamic programming. For example, at $D=10^{12}$ the tabulated explicit construction gives
$$\alpha_3\ge4{,}345{,}740>1{,}999{,}998\ge C_R.$$
The right side is only the elementary capacity upper bound, not an exact capacity value.

## 3. Scaling removes the fixed-base exception

Fix any Sidon base $A_0$ with $D_0=\max A_0\ge2$, set $A=tA_0$, $D=tD_0$, and $w=t(D_0-1)$. Since $\Delta(A)=t\Delta(A_0)$, every $j\notin t\mathbb Z$ is silent, and $tj$ is silent iff $j$ is silent for the base. Thus
$$\boxed{S=(t-1)(D_0-1)+S_0,}$$
where $S_0$ is the base singleton count at width $D_0-1$.

Now take a Behrend AP-free set in the upper half $[L,w]$, delete multiples of $t$, and retain at most one member per residue modulo $t$. The retained set $B$ is 3-compatible:

* $l-j\in t\Delta(A_0)$ requires equal residues, which cannot occur;
* $l-2j<0$ in the upper half, so the reflected pair case is impossible;
* $r=p+q+y$ with $y\in t(D_0-A_0)$ is impossible because $p+q>w$ and $y\ge0$;
* APs were removed by construction.

Deleting multiples loses $O_{A_0}(1)$ points and each residue class has $O_{A_0}(1)$ points. Therefore
$$\boxed{\alpha_3(tA_0,w)\ge t\exp(-O_{A_0}(\sqrt{\log t}))=t^{1-o(1)}.}$$
With $N=D+w+1=t(2D_0-1)+1$, true full-window capacity is $O(\sqrt N)$ by the same binomial distance count. Also $S=\Theta_{A_0}(N)$, so $\alpha_3$ local-dual support is $\Omega(N)$ and quartic support is $\Omega(N)$. This also places the obstruction in a full $W_N$, not only in the original right-window formalism.

Forty-two explicit scaled witnesses (six base rulers, $t=2,3,4,8,16,32,64$) were checked through every singleton, pair, and triple. The independent positive-difference replay regenerated every singleton count and witness.

### Parameter map toward the critical regime

Whenever a base family has $k_0\sim\sqrt{D_0}$, choose $t=D_0^\lambda$ for fixed $\lambda>0$. Then
$$N\asymp D_0^{\lambda+1},\qquad k=k_0\sim N^{1/(2(\lambda+1))},\qquad
\alpha_3\ge N^{\lambda/(\lambda+1)-o(1)}.$$
Equivalently, for every fixed $\beta<1/2$ there are families with $k\sim N^\beta$ and a fixed-power $\alpha_3$ obstruction, of exponent $1-2\beta$. As $\beta\to1/2$ this exponent tends to zero. **This is exactly where the negative construction stops:** it supplies no counterexample at the owner's seed size $\lfloor\sqrt N\rfloor$.

## 4. Full-window critical-size computation

The separate diagnostic used all applicable supplied rulers. At $N=D+1$, with $s=\lfloor\sqrt N\rfloor\le k$, it took prefix, suffix, and evenly spaced $s$-mark subsets (duplicate seeds removed), gave 180 seeds through $N=3216$ and $k\le62$. Every individually legal site in all of $W_N=\{0,\dots,N-1\}$ was enumerated. All pair/triple rows came from direct sum collisions.

Results:

* $\alpha_3=C_R$ on **180/180** rows; both values were proved optimal.
* $|C|\le12$ on every row; 36 rows had pair rows and only one had a minimal triple row.
* All 63 rows with $N\ge1000$ had no pair or triple rows: the only individually legal candidates were the original removed marks, so already $\alpha_1=\alpha_3=C_R=k-s$.

The independent replay regenerated every candidate, brute-forced every $\alpha_3$ hypergraph, exhibited each capacity witness, and excluded every $(C_R+1)$-subset of candidates. These results are a reproducible finite check, not evidence for an all-seed exponent: candidate sets and capacities are tiny, the seeds come from known extension constructions, and no random or adversarial critical-size seed population was exhausted.

## 5. Consequence and next required object

The original 199,432-row $\alpha_3=C_R$ statement is a narrow-width phenomenon; it cannot be read as a budget-scaling result. The new construction shows that $\alpha_3$ can have almost-linear capacity while true capacity has square-root scale, and that even quartic local certificates are not compact in general.

But $\alpha_4$ is already exact, and no $\alpha_5$ level exists. Nor does substituting $\alpha_4$ make the critical claim easier: a seed-uniform subpolynomial full-window bound at $s=\lfloor\sqrt N\rfloor$ is the desired capacity statement itself. The next meaningful experiment is therefore **a nonlocal aggregate of quartic/parallelogram information**, tested for both its numerical budget and support on (i) the scaled obstruction family and (ii) adversarial seeds with exactly $\lfloor\sqrt N\rfloor$ marks. More tightness at $k\le11$, or another local arity hierarchy, does not address this gap.

## Reproduction and artifacts

Dependencies: Python 3, NumPy/SciPy (LP proposal only), and OR-Tools (integer optimization). All certified row counts, objectives, witnesses, and reported optima use exact integers or exact rational post-verification.

```bash
python3 alpha3_scaling.py --direct-max-D 80 --exact-max-D 30 \
  --lp-max-D 60 --seconds 10 --out alpha3_two_mark > alpha3_two_mark.out
python3 full_window_scaling.py --max-q 30 --seconds 10 \
  --out full_window > full_window.out
python3 scaled_seed_checks.py > scaled_seed_checks.out
python3 verify_alpha3_scaling.py > independent_verification.out
```

The last run printed `ALL_INDEPENDENT_ALPHA3_REPLAYS_PASS`: direct structure through $D=80$, brute optima through $D=20$, 59 exact duals, 71 Behrend rows, 180 full-window rows, and 42 scaled rows.

* `PREREGISTRATION.md`, `SCALED_TEST.md`: frozen hypotheses and replay criteria.
* `alpha3_two_mark_rows.csv`, `alpha3_two_mark_duals.json`: all two-mark data and exact weights.
* `full_window_rows.csv`: all 180 critical-size records, witnesses, rows, and supports.
* `scaled_seed_rows.csv`: all 42 scaled witnesses and exact singleton/support counts.
* `independent_verification.out`, `independent_verification_summary.json`: independent replay results.
* `SHA256SUMS`: hashes of the report, code, raw outputs, and data.
