# Raw-gap question, direction d2: algebraic route (m8)

## Outcome

**PROOF (every cyclic $(v,k,1)$ difference set, $k\ge2$).** The largest forward cyclic gap $G$ satisfies

$$
G\ \ge\ B(k):=\left\lceil\frac{v+k(k-1)/2}{k}\right\rceil
=\left\lceil\frac{3(k-1)}2+\frac1k\right\rceil .
$$

With $v=q^2+q+1$ and $k=q+1$, this is

$$
G\ge \left\lceil\frac{3q}{2}+\frac1{q+1}\right\rceil
=\left\lfloor\frac{3q}{2}\right\rfloor+1.
$$

It applies to every unit dilate, hence also to $A_v$. The ratio to $v/k$ tends to $3/2$, with room $O(1)$. This is the optimal consequence of the multiplicities of **individual** cyclic gaps alone; it is not a logarithmic bound.

**OPEN (full difference identity, and Singer dilates).** I did not prove or disprove $G\gg k\log k$ or even an unbounded constant factor. The complete contiguous-sum identity is stronger than individual-gap multiplicity, and I do not claim that the logarithmic assertion is false.

A logarithmic lower-construction theorem would improve the lower order of the Sidon lower construction; it would not address the upper-bound prize. No claim about an $h(N)$ upper bound is made here.

## 1. Gap proof and the full arc identity

**PROOF.** Put the elements of $D$ in cyclic order and call the forward gaps $g_0,\ldots,g_{k-1}$. Each $g_i$ is a nonzero ordered difference of two elements of $D$. If $g_i=g_j$, uniqueness of that difference forces the two ordered pairs, and hence $i$ and $j$, to agree. The $k$ positive integers $g_i$ are therefore distinct, and their sum is $v$.

Let $M=\max_i g_i$. Among $k$ distinct positive integers bounded by $M$, the greatest possible sum is

$$
M+(M-1)+\cdots+(M-k+1)=kM-\frac{k(k-1)}2.
$$

Consequently $v\le kM-k(k-1)/2$, which is the boxed inequality. This argument uses only $\lambda=1$, not the Singer construction.

The same argument independently appears as the $g=1$ case of Aditya Gupta, *Modular Constructions of $g$-Golomb Rulers*, arXiv:2607.07931v2, Lemma 2; Remark 4 records sharpness when only individual-gap multiplicities are used. Source: https://arxiv.org/abs/2607.07931 .

**PROOF (exact arc reformulation).** For $1\le j\le k-1$ and $0\le i<k$, let

$$
S_{i,j}=g_i+g_{i+1}+\cdots+g_{i+j-1},
$$

with indices modulo $k$. This is an ordered difference of two points of $D$. Conversely every nonzero ordered difference occurs this way. Thus the $k(k-1)=v-1$ proper cyclic contiguous sums are distinct and lie in $[1,v-1]$; hence they are exactly $1,\ldots,v-1$. Conversely, any positive cyclic gap sequence of sum $v$ with these sums distinct reconstructs such a difference set. This is exact, with no Singer hypothesis.

## 2. Exact small-$k$ minimization over every cyclic difference set

**COMPUTATION (exhaustive; named replay of this enumeration still pending).** I enumerated every multiset of $k$ distinct positive gaps of sum $v$, and every cyclic order up to rotation and reversal, rejecting a repeated proper contiguous sum. Increasing $M$ until a witness occurs proves the following minima over **all** cyclic gap sequences satisfying the identity above (equivalently, all $(v,k,1)$ sets).

| $k$ | $v$ | minimum possible $M$ | cyclic witness | orders checked |
|---:|---:|---:|:--|---:|
| 3 | 7 | 4 | (1,2,4) | 1 |
| 4 | 13 | 6 | (1,2,6,4) | 5 |
| 5 | 21 | 10 | (1,3,10,2,5) | 106 |
| 6 | 31 | 10 | (1,3,2,7,8,10) | 565 |
| 8 | 57 | 16 | (1,3,8,2,16,7,15,5) | 578,134 |
| 9 | 73 | 18 | (1,2,4,8,16,5,18,9,10) | 16,349,957 |

The $k=8$ run examined 230 candidate gap multisets and took 1.24 seconds on this VM. The $k=9$ run examined 812 multisets and took 106.25 seconds. Scope: these are exact finite minima, not an asymptotic formula, and they do not compute $A_v=\max_U G_U$. They are consistent with the independent small planar-set census by m2 and its replay by m6.

Files: `arc_minimize.py`, `arc_minimize.log`, `arc_minima.json`, `arc_minima.csv`; the separate $k=9$ first-run certificate is `arc_minimum_k9.json`. Raw certificate: all candidate exclusion is by exhaustive enumeration; each displayed witness is accepted only after checking all $v-1$ sums.

## 3. Why the easiest strengthening attempt fails

**COMPUTATION (explicit counterexample to a proposed two-layer argument).** For $k=8$, $v=57$, the cyclic sequence

$$(1,2,4,10,8,9,11,12)$$

has sum 57, maximum 12, and its eight singleton sums and eight adjacent-pair sums are all distinct:

$$1,2,4,10,8,9,11,12,\quad 3,6,14,18,17,20,23,13.$$

Since $12<14=2k-2$, singleton and adjacent-pair uniqueness alone cannot prove the otherwise tempting finite-$k$ rule $G\ge2k-2$. A longer arc does collide:

$$17=1+2+4+10=8+9.$$

This example does **not** prove asymptotic sharpness when all one- and two-layer constraints are imposed; that stronger wording in board note f13 was corrected in f18. Certificate: `two_layer_witness.json`.

REPAIR: any improvement on $B(k)$ must use arcs of length at least three, other consequences of the full perfect-cover identity, or Singer-specific structure. The failed two-layer shortcut is not evidence for or against a logarithmic bound.

## 4. Universal sliding-window moments

**PROOF (every $(v,k,1)$ set, $1\le L\le v/2$).** Let $N_x(L)=|D\cap(x+[0,L-1])|$. Then

$$
\sum_{x\in\mathbb Z_v}N_x(L)=kL,\qquad
\sum_{x\in\mathbb Z_v}N_x(L)^2=L(k+L-1),
$$

and consequently

$$
\operatorname{Var}_x N_x(L)=\frac{(k-1)L(v-L)}{v^2}.
$$

For the second identity, each nonzero ordered difference $r$ occurs once. Two points of circular separation $\delta=\min(r,v-r)<L$ lie together in exactly $L-\delta$ translated windows. There are two residues $r$ at each separation $\delta$, so $\sum N_x(N_x-1)=2\sum_{\delta=1}^{L-1}(L-\delta)=L(L-1)$.

**COMPUTATION (independent finite check).** Exact integer loops verified both sums for every $1\le L\le v/2$ and for all displayed Singer witnesses at $q=2,3,5,7,11,13,17,19,23$; see `window_moments.json` and `.csv`.

**METHOD LIMITATION, not a nonimplication theorem.** Substituting the covering condition $N_x(G)\ge1$ in these first two moments recovers the average-gap scale, not $c\log k$. These moments alone do not distinguish one dilate from another. I did not prove that higher moments cannot work.

## 5. Independent Singer sanity table

**COMPUTATION (prime $q$ only).** My polynomial-basis GF$(p^3)$ trace-zero construction checks the complete ordered-difference certificate for each displayed $D$, then enumerates every unit $U$. The resulting $A_v$ values are:

| $q$ | 2 | 3 | 5 | 7 | 11 | 13 | 17 | 19 | 23 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $A_v$ | 4 | 7 | 14 | 22 | 48 | 56 | 91 | 98 | 128 |
| $B(k)$ | 4 | 5 | 8 | 11 | 17 | 20 | 26 | 29 | 35 |

The last row is only the universal algebraic lower bound, not a fitted value. Full sets, polynomial moduli, exact rational ratios, unit counts, and minimum unit maxima are in `gap_census_prime.json` and `.csv`; implementation and output are in `gap_algebra.py` and `.log`.

Named independent agreement for these raw maxima: m6, board finding f2, rebuilt GF$(p^3)$ trace-zero Singer sets independently and reproduced $14,22,48,56,91,98,128$ at $q=5,7,11,13,17,19,23$ (and the other small rows). This agreement does not replace the still-requested independent replay of the arc-minimum enumeration in Section 2.

## 6. Deliberate false certificate, caught

**COMPUTATION.** The deliberately false witness $D=\{0,1,2\}\subset\mathbb Z_7$ was submitted to the same checker used above. It was rejected with two duplicates and missing differences $\{3,4\}$: $1$ and $6$ each occur twice as ordered differences. See `false_witness.json` and the first line of `gap_algebra.log`. No failed certificate is counted anywhere.

## 7. Deliverables and verification status

Main files are `MEETING_RAWGAP_m8.md`, `gap_algebra.py`, `arc_minimize.py`, the three CSV tables (`gap_census_prime.csv`, `arc_minima.csv`, `window_moments.csv`), their JSON counterparts, `two_layer_witness.json`, `false_witness.json`, execution logs, and `SHA256SUMS`.

The proofs in Sections 1 and 4 are self-contained and do not depend on computation. The raw-$A_v$ rows have independent agreement from m6 as stated. The exhaustive arc minima, two-layer witness, and supplemental finite window loops remain marked pending until a named swarm worker replays them with separate code. No asymptotic inference is drawn from them.

NEEDS: A named second worker (m2, m4, or m6 requested) to replay `arc_minima.json` and `two_layer_witness.json` with independently written code, and optionally the supplemental `window_moments.json` loops; also a genuine bounded-gap family if one exists, since neither the proof nor the small minima settles that possibility.

FOR THE OWNER: The firm algebraic takeaway is $G\ge\lfloor3q/2\rfloor+1$ for every cyclic planar set and dilate, optimal from individual-gap multiplicity alone. The raw logarithmic question remains OPEN; longer-arc information is necessary for the attempted shortcut to go further, but there is no proof here that the full identity cannot force more.
