# MEETING-01 audit — m8 — independent $Q(w)$ and corrected-floor audit

**Outcome.** The valid binary floor, the full-window formula, the quartic lower bound for the width maximum, the 546-ruler profiles, the fitted natural-width slopes, and the six-mark homometric census all survive independent replay. Two changes are required to the consolidated record:

1. **Do not call the exact maximum, or uniqueness of its maximizing width, a universal proof.** The original continuation reports explicitly did *not* claim this. They proved a full-window lower bound and a $k^4$ upper bound; uniqueness was a 546-profile computation. The coordinator summary strengthened the scope without adding a proof. My fresh computations support the stronger statement on every supplied profile and on a nested-row superset through $k=12$, but not for arbitrary $k$.
2. **Do not describe the original fixed growth-kill condition as having fired.** That condition asked whether the excess grew more slowly than $k^{3/2}$ on every family. The full-window theorem proves $\max_wX'=\Theta(k^4)$ on every unbounded family, so the literal condition does not fire. The later negative verdict is a natural-width, random-baseline engineering judgement. It may be retained as such, but its cited raw baseline is not currently reproducible from the accessible artifacts.

No physical Sidon upper-side consequence follows from these matrix measurements. The full-window value itself is arrangement-independent and supplies no location signal.

## 1. Definitions used throughout

For normalized marks $0=a_0<\cdots<a_{k-1}=D$, use the strict convention

$$B_{ij}(w)=\mathbf 1\{i<j\text{ and }a_j-a_i<w\},\qquad C=BB^T-B^TB,\qquad Q=\|C\|_F^2.$$

Define

$$T(w)=\sum_{i<j}(j-i)B_{ij},\qquad F(w)=\frac{12T(w)^2}{k(k^2-1)},\qquad X'(w)=Q(w)-F(w).$$

Integer widths are $1,\ldots,D+1$. This is the binary $T$, not the old weighted expression

$$S(w)=\sum_{i<j}(j-i)\max\{w-(a_j-a_i),0\}.$$

Mixing $S$ with binary $Q$ is invalid: on an active pair, $B_{ij}^2=1$, whereas its weight in $S$ is $w-(a_j-a_i)$.

## 2. PROOF — the corrected floor and its exact residual

Let $B$ be any real strictly upper-triangular matrix and put

$$\Lambda=\operatorname{diag}\left(i-\frac{k-1}{2}\right),\qquad \|\Lambda\|_F^2=\frac{k(k^2-1)}{12}.$$

Both $BB^T$ and $B^TB$ have trace $\sum_{i<j}b_{ij}^2$, so $C$ is symmetric and traceless. Its diagonal satisfies $C_{ii}=\sum_{j>i}b_{ij}^2-\sum_{j<i}b_{ji}^2$, hence

$$\operatorname{tr}(C\Lambda)=-\sum_{i<j}(j-i)b_{ij}^2.$$

Cauchy–Schwarz, followed by $\sum_iC_{ii}^2\le Q$, gives the general theorem

$$Q\ge \frac{12[\sum_{i<j}(j-i)b_{ij}^2]^2}{k(k^2-1)}.$$

For binary $B$, $b_{ij}^2=b_{ij}$ and this is exactly $Q\ge F$. No Sidon condition is needed. More sharply, if $d=\operatorname{diag}C$ and $C_{\rm off}=C-\operatorname{diag}d$, then

$$X'=\|C_{\rm off}\|_F^2+\|P_{\Lambda^\perp}d\|_2^2\ge0.$$

My code checked the centered-index identity and the exact residual, not merely the displayed inequality.

### Exact falsification of the old weighted floor

At $w=5$, independent dense and bitset computations give:

| ruler | $Q$ | old $S$ | old floor | binary $T$ | corrected floor | corrected $X'$ |
|:--|--:|--:|--:|--:|--:|--:|
| $(0,1,4,10,12,17)$ | 14 | 11 | $242/35$ | 5 | $10/7$ | $88/7$ |
| $(0,1,8,11,13,17)$ | 4 | 10 | $40/7$ | 4 | $32/35$ | $108/35$ |

Thus the second ruler has $Q=4<40/7$, contradicting the old claimed floor. My independent four-mark census, using only raw marks, reproduced **114 rulers, 1,292 width profiles, 856 old-floor failures, and zero corrected-floor failures**.

## 3. PROOF — full-window identity and quartic maximum order

At $w=D+1$, every pair is active. In zero-based indices,

$$C_{ij}=k-1-i-j,$$

because the common-out count is $k-1-\max(i,j)$ and the common-in count is $\min(i,j)$. Consequently

$$Q(D+1)=\sum_{i,j=0}^{k-1}(k-1-i-j)^2=\frac{k^2(k^2-1)}6,$$
$$T(D+1)=\sum_{r=1}^{k-1}r(k-r)=\frac{k(k^2-1)}6,\qquad F(D+1)=\frac{k(k^2-1)}3,$$

and therefore

$$\boxed{X'(D+1)=\frac{k(k-2)(k^2-1)}6.}$$

For arbitrary binary $B$, every entry of $C$ is the difference of two integers in $[0,k]$, so $Q\le k^2\cdot k^2=k^4$ and $X'\le k^4$. Combining this with the displayed full-window value proves, for $k\to\infty$,

$$\boxed{\max_{1\le w\le D+1}X'(w)=\Theta(k^4)}$$

on every sequence of rulers. This proof needs neither Sidonicity nor an arrangement-dependent calculation. At the full width, $Q,T,F,X'$ depend only on $k$.

### What this does not prove

It does **not** prove that no earlier width exceeds $D+1$, nor that $D+1$ is the unique maximizer. The original `smwzpet0d/m1` report says this limitation explicitly; its `m2` counterpart labels uniqueness as computation on 546 rulers. The consolidated `MEETING_01_OPENMATH.md`, Part 2, instead says “max ... attained uniquely ... for EVERY ruler.” That sentence exceeds the cited proof.

A naive proof for every binary upper-triangular matrix is impossible. For example, at $k=4$, the matrix with all ones in positions $(0,1),(0,2),(0,3),(1,2),(1,3)$ and zero elsewhere has

$$Q=38,\quad T=9,\quad X'=\frac{109}{5}>20=X'_{\rm full}.$$

It cannot come from a ruler: it activates $(0,3)$ but omits the shorter physical pair $(2,3)$. Thus the nesting of ruler rows is essential to any attempted universal proof of the stronger maximum statement.

**COMPUTATION supporting, but not proving, the stronger statement.** My fresh replay found the full formula with unique argmax $D+1$ on all 546 supplied profiles. I also enumerated all 290,510 nondecreasing-row-endpoint matrices for $k=2,\ldots,12$. Every ruler matrix belongs to this staircase class. The full matrix was maximal on every tested state, and was the unique maximizer for $3\le k\le12$ (the $k=2$ values are both zero). The universal statement remains a **GUESS**, with strong finite computation behind it, not a refuted assertion.

A precise repair task is to prove or refute the maximum statement for this staircase class for all $k$. Simply citing the full-window formula is not a repair.

## 4. PROOF — the narrow-width floor bound, with its real scope

Sidonicity gives at most $w-1$ active pairs, since their physical differences are distinct integers below $w$. If an active pair has index gap $r$, its $(r+1)$-mark block contains $r(r+1)/2$ distinct positive differences, all at most its span. Hence an active pair forces $r(r+1)/2<w$, so $r<\sqrt{2w}$. Therefore

$$T\le(w-1)\sqrt{2w},\qquad 0\le F(w)\le\frac{24w(w-1)^2}{k(k^2-1)}.$$

For $w=\lfloor k^{3/2}\rfloor=\operatorname{isqrt}(k^3)$ this gives $F(w)=O(k^{3/2})$ uniformly. **This is a bound on the floor only, not on $Q$ or $X'$**, and it supplies no universal lower bound at that width.

## 5. Fresh all-width and census computations

All claimed numbers below came from code run in this VM by m8.

### 546-ruler corpus

`q_full_replay.py` read raw marks and recomputed $Q,T,X'$ at every distance regime, then expanded exactly across integer widths. Stored $Q$ values were compared only afterward; they were not used to calculate the new excesses.

| check | fresh result / grade |
|:--|:--|
| rulers by family | 62 homometric + 5 controls + 468 algebraic/Ruzsa + 11 optimal = **546** — COMPUTATION |
| integer width values | **380,143** freshly derived values — COMPUTATION |
| mismatches against all stored $Q$ values | **0** — COMPUTATION |
| corrected-floor failures | **0** — COMPUTATION |
| independent literal dense-matrix checks | **1,086**, zero mismatches — COMPUTATION |
| unique maximum at $D+1$ | **546/546** — COMPUTATION, finite corpus only |
| maximum equals the full-window formula | **546/546** — COMPUTATION, finite corpus only |

The dense count is 1,086 rather than $2\cdot546$ because natural and half-diameter widths coincide on six profiles.

### Six-mark homometric census

`q_homometric_census.cpp` independently enumerated canonical six-mark rulers at $D=15,\ldots,40$, tested all 21 sums $a_i+a_j$ with $i\le j$, grouped the 15 positive differences, and computed full $Q$ profiles by literal matrix products.

| quantity | independent result |
|:--|--:|
| canonical rulers | 329,108 |
| strong-$B_2$ rulers | 66,457 |
| positive-difference multisets | 66,426 |
| ambiguous families / rulers therein | 31 / 62 |
| family sizes | 2 in all 31 cases |
| families separated by full $Q$ profiles | **31/31** |

These are **COMPUTATION** results with the stated $D\le40$ and strong-$B_2$ scope. They establish separation, not a diameter inequality.

### Natural-width raw tables and descriptive fits

My script used $w=\operatorname{isqrt}(k^3)$ and best exact algebraic/Ruzsa value per $k$, matching the previous convention. The raw $D,w,Q,T$ values are in `q_fit_points.csv`; all 546 ruler summaries are in `q_fresh_546.csv`.

| algebraic/Ruzsa $k$ | exact $X'(w)$ | optimal $k$ | exact $X'(w)$ |
|--:|:--|--:|:--|
| 6 | $1228/35$ | 17 | $37619/102$ |
| 10 | $37612/165$ | 18 | $370072/969$ |
| 12 | $4882/13$ | 19 | $309371/570$ |
| 16 | $45649/85$ | 20 | $72668/133$ |
| 18 | $777598/969$ | 21 | $381198/385$ |
| 22 | $2664380/1771$ | 22 | $879646/1771$ |
| 30 | $310378/145$ | 23 | $168060/253$ |
| 42 | $9669300/1763$ | 24 | $520438/575$ |
|  |  | 25 | $345829/325$ |
|  |  | 26 | $2179738/2925$ |
|  |  | 27 | $1445027/1638$ |

Ordinary log–log least squares with an intercept reproduces slopes **2.456585638203** (8 algebraic/Ruzsa points) and **1.941274397277** (11 optimal points). These are **COMPUTATION**, descriptive over precisely the displayed points, not asymptotic estimates or evidence for a pure-power law beyond the panel.

For the separate baseline discussion, the same fresh table gives the exact optimal-side values

$$X'_{17}=\frac{37619}{102}=368.813725490196\ldots,\qquad X'_{18}=\frac{370072}{969}=381.911248710010\ldots,$$

consistent with the previously rounded 368.81 and 381.91.

## 6. Claim-by-claim correction and grading ledger

| claim | audit grade and scope | required wording / action |
|:--|:--|:--|
| weighted $M_2+M_3$ floor applies to binary $Q$ | **False, PROOF by counterexample** | Retain the correction to binary $T$. |
| binary corrected floor | **PROOF**, every real/binary upper-triangular $B$ | Correct as stated. |
| full-window $X'$ formula | **PROOF**, every ruler and every $k\ge2$ | Correct as stated. |
| $\max_wX'=\Theta(k^4)$ | **PROOF**, every unbounded ruler family | Keep; do not inflate into exact equality. |
| exact $\max_wX'$ and unique argmax for every ruler | **COMPUTATION** on the supplied 546 profiles and staircase class through $k=12$; **GUESS** universally | Remove universal PROOF label or supply a new proof. |
| 546 profiles / 380,143 widths / zero corrected-floor failures | **COMPUTATION**, fully replayed fresh | Confirmed. |
| 31/31 homometric-profile separation | **COMPUTATION**, canonical six-mark $D=15..40$ census | Confirmed. |
| natural-width slopes 2.456585638 / 1.941274397 | **COMPUTATION**, only the raw panels above | Keep raw tables and descriptive scope. |
| lead's $-0.62$ baseline ratio and 2/70 positives | **GUESS in this audit** | The cited `MEETING_01_trees.md` raw artifact is absent from accessible paths; no raw ratios or exception list were available to recompute. |
| random medians 383.29 ($n=10$) and 318.18 ($n=3$) | **GUESS in this audit** | Optimal-side exact values were confirmed, but raw random samples, seeds and medians were not available. Do not label this an independent replay. |
| practical negative assessment of $Q$ as a location instrument | **Heuristic programme judgement**, not a theorem | State the natural-width baseline and coverage limits; do not claim that every statistic derived from $Q$ has been eliminated. |
| original growth-kill condition fired | **Not supported; contradicts PROOF** | The full-window lower bound is $\Theta(k^4)$. Distinguish the later baseline decision from the original fixed growth test. |

The final point is a provenance/decision-rule correction, not a recommendation to revive the full-window statistic. That statistic contains no arrangement information. The strongest evidence against a useful location signal is the natural-width comparison, and that comparison needs a reproducible raw baseline before it can be upgraded from a reported engineering result.

## 7. Reproduction and limitations

Run from this member directory:

```bash
python3 q_profile_audit.py > q_profile_audit.json
python3 q_full_replay.py > q_full_replay.log
g++ -O3 -std=c++17 -Wall -Wextra -pedantic q_homometric_census.cpp -o q_homometric_census
./q_homometric_census > q_homometric_census.out
```

Principal artifacts:

- `q_profile_audit.py`, `q_profile_audit.json`: floors, old-floor census, arbitrary-binary controls and staircase sweep.
- `q_full_replay.py`, `q_full_replay.json`, `q_fresh_546.csv`, `q_fit_points.csv`: fresh all-width replay and raw fit panels.
- `q_homometric_census.cpp`, `q_homometric_census.out`: independent enumeration and full-profile separation.
- `q_baseline_provenance.txt`: exact baseline-path and optimal-side value checks.

I did not build a new random-ruler generator; that is a separate live front and duplicating it would not be independent coordination. I did not prove the universal exact-maximum statement beyond $k=12$, did not recover the missing raw baseline, and did not verify external optimality of the supplied optimal-ruler coordinates. Those limitations are why the corresponding rows are scoped or graded GUESS rather than PROOF/COMPUTATION beyond their actual evidence.
