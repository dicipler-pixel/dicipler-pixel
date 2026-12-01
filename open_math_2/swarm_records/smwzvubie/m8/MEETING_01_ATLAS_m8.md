# MEETING 01 — m8: the exact boundary of the cubic $U$ rule

## Outcome

The natural cubic repair of the owner's endpoint statistic is not enough. Every collision has the exact decomposition

$$\boxed{C_2:=\sum_d\binom{N_d}{2}=T_{\rm AP}+2P},$$

where $T_{\rm AP}$ counts three-term arithmetic progressions and $P$ counts four-mark parallelograms. The $(13,105)$ and $(14,126)$ failure atoms both have $(C_2,T_{\rm AP},P)=(7,1,3)$. Thus a cubic AP row kills those two displayed atoms, but this is accidental: both $(13,104)$ survivors and both oriented $(11,71)$ survivors have $U=T_{\rm AP}=0$ and only parallelogram collisions.

There is a matching degree theorem in the occupancy encoding: a uniform polynomial of degree at most three which vanishes on every anchored Sidon set must vanish on the entire class $U=T_{\rm AP}=0$. Four interior marks are exactly the next arity. The quartic $P$ row completes the support test. This is a statement about $U$-style occupancy polynomials and zero-on-rulers support cuts, not about every possible encoding or every fixed-$k$ budget inequality.

The owner's $U$ statistic and ring/tail instruments are prior work. No novelty, asymptotic $h(N)$, or prize claim is made.

## 1. Definitions and exact collision anatomy — PROOF, all anchored integral configurations

Write $A=\{0=x_0<\cdots<x_{k-1}=D\}$, let $X(t)=1_{t\in A}$, and let $N_d$ count spans of length $d$. Recall the owner's cubic statistic

$$U(A)=\sum_{d=1}^{D-1}(X(d)+X(D-d))(N_d-1).$$

Define

$$T_{\rm AP}(A)=\#\{p<q<r\text{ in }A:p+r=2q\},$$

$$P(A)=\#\{p<q<r<s\text{ in }A:p+s=q+r\}.$$

Every unordered pair of distinct equal-length spans uses either three or four marks. In the first case the only possible repetition is $q-p=r-q$, so the three marks form one AP. In the second case, writing the marks as $p<q<r<s$, equality is equivalent to $p+s=q+r$. Such a parallelogram supplies exactly two collision pairs,

$$q-p=s-r,\qquad r-p=s-q,$$

namely a short pair and its companion long pair. This proves $C_2=T_{\rm AP}+2P$.

The rank labels of the two pairs have the same separation. If the mark indices are $i<j<k<\ell$, put $a=j-i$ and $b=\ell-k$. The short ranks differ by $b-a$, while the long ranks differ by $(b+(k-j))-(a+(k-j))=b-a$. This explains why all seven collision pairs in the principal 13/14-mark atoms have rank separation exactly two; it is not a universal restriction on all configurations.

If an endpoint participates in a repeated span, $U>0$. If two interior spans share a mark, their union is an AP and $T_{\rm AP}>0$. Consequently,

$$\boxed{U=T_{\rm AP}=0\quad\Longrightarrow\quad C_2=2P,}$$

and every residual collision object is a parallelogram made from **four interior marks**. In that class a parallelogram's short repeated length is below $D/2$; its long companion may be on either side of $D/2$.

## 2. The cubic support-cut boundary — PROOF, with stated scope

Let $F$ be one common polynomial of degree at most three in $X(1),\ldots,X(D-1)$, defined on anchored subsets of $[0,D]$ of every cardinality. Assume $F(B)=0$ for every anchored Sidon set $B$. Then

$$\boxed{U(A)=T_{\rm AP}(A)=0\quad\Longrightarrow\quad F(A)=0.}$$

**Proof.** Take $A$ in that class and any $S\subseteq A\setminus\{0,D\}$ with $|S|\le3$. The trim $B=\{0,D\}\cup S$ still has $U(B)=T_{\rm AP}(B)=0$, since these zero conditions are hereditary. It cannot have a residual collision: Section 1 shows that one would require four interior marks. Hence every such $B$ is Sidon and $F(B)=0$.

Restrict $F$ to the interior coordinates of $A$. Its multilinear expansion has degree at most three. Evaluation on the empty trim kills its constant, singleton trims kill its linear coefficients, pair trims kill its quadratic coefficients, and triple trims kill its cubic coefficients. The restricted polynomial is therefore identically zero, including on $A$ itself. ∎

No sign assumption on the polynomial coefficients is needed. Rank-labelled refinements with a common expansion do not evade the argument: distinct ordered marks satisfy $X(t)=\sum_i y_i(t)$, which does not increase degree after substitution. The theorem does **not** cover a different polynomial fitted separately at each fixed $k$, budget inequalities not normalized to zero on rulers, or a different algebraic encoding.

The next support row is exact and quartic:

$$\widehat P(A)=\sum_{\substack{0<p<q<r<s<D\\p+s=q+r}}X(p)X(q)X(r)X(s).$$

It vanishes on rulers and is positive on the residual parallelogram atoms. Moreover,

$$U=T_{\rm AP}=\widehat P=0\quad\Longleftrightarrow\quad A\text{ is Sidon}.$$

The $(11,71)$ witnesses below show that four is the exact minimum degree for this uniform occupancy-polynomial support completion: their $U=T_{\rm AP}=0$, but $\widehat P=1$.

## 3. Exact finite panel — COMPUTATION, original base on every listed row

Every row below was independently recomputed with exact integers and passes the adjacent-rank exclusions and both pointwise sorted-span tails. `C_tail` is m3's uniform quartic row $\sum_{2d>D}\binom{N_d}{2}$, included here to locate precisely what the end-block instrument sees.

| cell / orientation or class | $U$ | $T_{\rm AP}$ | $P$ | $C_2$ | $C_{\rm tail}$ | distinct spans | $N_{27}$ | $N_{63}$ |
|:---|---:|---:|---:|---:|---:|---:|---:|---:|
| $11,71$, A | 0 | 0 | 1 | 2 | 0 | 53/55 | — | — |
| $11,71$, reflected A | 0 | 0 | 1 | 2 | 0 | 53/55 | — | — |
| $13,104$, class 1 | 0 | 0 | 2 | 4 | 0 | 74/78 | 2 | 1 |
| $13,104$, class 2 | 0 | 0 | 2 | 4 | 1 | 74/78 | 1 | 2 |
| $13,105$ | 0 | 1 | 3 | 7 | 2 | 71/78 | 2 | 2 |
| $14,126$, named atom | 0 | 1 | 3 | 7 | 1 | 84/91 | 1 | 1 |

The coordinates are:

* $11,71$: $A=(0,1,6,13,22,30,32,53,57,68,71)$, parallelogram $(1,22,32,53)$; its reflection is $(0,3,14,18,39,41,49,58,65,70,71)$, parallelogram $(18,39,49,70)$. Both double lengths $21$ and $31$.
* $13,104$: class 1 is $(0,1,11,18,39,53,59,68,72,80,99,102,104)$ with parallelograms $(18,39,59,80)$ and $(53,72,80,99)$. Class 2 is $(0,1,14,22,38,55,64,70,74,81,99,101,104)$ with parallelograms $(1,38,64,101)$ and $(38,55,64,81)$. Both classes have no AP.
* $13,105$: AP $(5,48,91)$ and parallelograms $(1,28,64,91)$, $(5,28,79,102)$, $(35,64,73,102)$.
* $14,126$: AP $(22,65,108)$ and parallelograms $(1,29,37,65)$, $(3,22,76,95)$, $(37,76,81,120)$. The doubled lengths $19,73$ are companions on one four-set; $28,36$ on another; $39,44$ on the third.

### What the minimal tests establish

1. **Cubic AP repair — dead as a uniform repair.** The AP statistic itself is cubic in occupancy indicators and has value one on the named 13/14 atoms. But it has value zero on every $11,71$ and $13,104$ row above, so those atoms survive $U=T_{\rm AP}=0$. The theorem shows that this cannot be repaired by another common cubic support polynomial.
2. **Why the old 13-mark two-slot certificate worked.** On that finite residual panel, $N_{27}$ and $N_{63}$ cover the surviving parallelogram companions. They do not describe a universal endpoint mechanism; at the named 14-mark atom both multiplicities are one.
3. **Composition with the tree/tail instrument.** The tail row sees long companions: it is positive on class 2 at $D=104$, at $D=105$, and on the named $D=126$ atom. It remains blind to class 1 at $D=104$ and to both $11,71$ atoms. This agrees with m3's independently accepted composition: at 13 marks the tail row plus $N_{27}$ can replace the two selected caps. It still leaves the full $(14,126)$ support unknown.
4. **Uniform all-short residual.** The all-short class 1 at $(13,104)$ is the clean minimal target after the tail row. The all-short $11,71$ pair is an even smaller held-out counterexample to any claim that AP or tail alone completes $U$.

## 4. Reproduction and raw checks

All source files below are in this member directory. Exact integer arithmetic is used; there is no fitted exponent or floating certificate.

```bash
# SCRIPT: build the independent exact enumerator.
g++ -O3 -std=c++17 -Wall -Wextra -pedantic u_enum.cpp -o u_enum

# SCRIPT: exhaustive original-base enumeration at the minimal separating cell.
./u_enum 11 71 0 40 > enum_u_11_71.out
./u_enum 11 71 1 40 > enum_noap_11_71.out

# SCRIPT: independent brute-force agreement on 40 small cells.
python3 u_crosscheck.py > u_crosscheck.out

# SCRIPT: collision identities, sum-free equivalence, seed ledgers and raw JSON.
python3 u_algebra.py > u_algebra_checks.out
```

The C++ search uses the two sum-free conditions equivalent to $U=0$, the adjacent-rank exclusions, and valid tail inequalities on every partial ruler. At $(11,71)$ the original-base run completed with 9,417,076 nodes, 18 leaves, and two passing configurations. The no-AP run completed with 8,442,474 nodes, eight leaves, and the **same two** passing configurations. Independent Python verification gave zero base violations and no tail violation on both.

The enumerator and a direct Python brute-force implementation agree on all 40 small cells in `u_crosscheck.out`. `u_algebra.py` checked $C_2=T_{\rm AP}+2P$ and the sum-free/$U=0$ equivalence on all 8,191 anchored subsets through $D=13$, with zero mismatches. It also checked that every residual $U=T_{\rm AP}=0$ collision requires an interior parallelogram. The complete seed table and coordinates are in `u_algebra_checks.json`.

Artifacts:

* `u_enum.cpp`, `u_frontier.py`, `u_crosscheck.py` — exact enumeration and independent checks.
* `u_algebra.py`, `u_algebra_checks.out`, `u_algebra_checks.json` — identities and all seed ledgers.
* `enum_u_11_71.out`, `enum_noap_11_71.out`, `u_crosscheck.out` — raw finite-search tables.
* `no_ap_tail_cut.out`, `no_ap_tail_cut.json` — the honest unfinished 14-mark CP-SAT attempt.

## 5. Limits and next experiment

A corrected CP-SAT model for $U=0$, adjacent-rank exclusions, no APs, and generated tail cuts at $(14,126)$ returned `UNKNOWN` after 240.21 seconds, with no passing witness and no infeasibility certificate. I did not prove the full no-AP support at 14 marks. The complete archived 13-mark support table was used only as prior accepted input; my new exhaustive search claim is specifically $(11,71)$.

The minimal next machine experiment is therefore **not** another cubic decoration. Run the quartic residual row $\widehat P$, or the cheaper short-companion restriction, on the existing $(11,71)$ and $(13,104/105)$ panels first; then impose m3's $C_{\rm tail}=0$ and test whether any full $(14,126)$ survivor has only core parallelograms. On honest rulers $\widehat P=C_2=0$, so this is a support-completeness mechanism, not by itself a new relaxed diameter bound. Any diameter or asymptotic consequence remains to be proved separately.
