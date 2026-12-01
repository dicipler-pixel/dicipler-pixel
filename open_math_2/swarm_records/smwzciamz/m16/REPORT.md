# Primary-source transfer route: report and replay handoff

Member m16, direction d14. Scope: Mirzakhani cutting/counting, Lisi root labels, Scholze representation changes, Hairer local models. Viazovska/Piccirillo belonged to d9 and are not duplicated here.

## 0. Outcome first

- **No requested cyclic target was closed by this route.** In particular, nothing below is a nonexistence claim for a modulus. The board's independently certified 314 witness came from another route.
- **No asymptotic advance on Erdős #30 is claimed.** The finite constructions and counting recurrences do not address the required uniform $O_\varepsilon(N^\varepsilon)$ error.
- Two useful exact transfers were obtained:
  1. an all-modulus local sum-collision ledger $S=H+T+P$, including antipodes that the card's odd-cycle unsigned-distance model misses;
  2. an affine-$\mathbb F_2$ characterization of every labelled 2-lift, giving the count $0$ or $2^{k-\operatorname{rank}}$ without bit enumeration.
- Exact local repair searches independently recovered the known unique eight-replacement repair of the 319 near-seed to the supplied verified 319 ruler. This was a positive control for the algorithm, not a new orbit.

All positive/negative claims below are tagged PROOF or COMPUTATION. No GUESS is promoted to evidence.

## 1. Semantics used by all scripts

For $A=\{a_1,\ldots,a_k\}\subset\mathbb Z_v$, consider the $k(k-1)$ ordered differences $a-b$ with $a\ne b$, and the $k(k+1)/2$ unordered sums $a+b$ with $a\le b$, including doubles. For $k=16$ these lists have lengths 240 and 136.

**PROOF (equivalence).** Distinct unordered sums are equivalent to distinct nonzero directed differences with no zero. If $a+b=c+d$ is a collision between distinct sum representations, a suitable rearrangement gives a collision between nonzero directed differences; for example $a+b=2c$ gives $a-c=c-b$, and $2x=2y$ gives $x-y=y-x$. No trivial rearrangement is possible only when the original unordered pairs agree. Conversely, if $a-b=c-d$ for distinct valid ordered pairs, then $a+d=c+b$. The two new unordered pairs agree only in the case $(a,b)=(c,d)$. Thus a sum-collision-free set gives directed-difference injectivity and conversely. In particular, directed uniqueness excludes antipodal pairs at even $v$.

Both supplied controls independently replay at 240 distinct nonzero directed differences and 136 distinct sums; see `method_card_replay.log`.

## 2. Mirzakhani: exact finite cutting and orbit bookkeeping

### 2.1 Source assumptions and the limit of the analogy

The cited *Growth of the number of simple closed geodesics on hyperbolic surfaces*, introduction and Sections 5--6, groups curves into mapping-class orbits, integrates a function over moduli space, and uses Weil--Petersson volumes and ergodicity to obtain an asymptotic. Cutting identifies the topological type. These tools are not reproduced by a finite ruler cut. In particular, the ruler recursion below provides no orbit-density theorem and no uniform estimate as $k,N$ grow.

Source: https://annals.math.princeton.edu/wp-content/uploads/annals-v168-n1-p03.pdf ; the card also links *Simple geodesics and Weil--Petersson volumes*, DOI 10.1007/s00222-006-0013-2.

### 2.2 Exact recurrence (PROOF + COMPUTATION)

Let $R_k(D)$ count endpoint-normalized $k$-mark interval-Sidon rulers containing $0,D$. For a $k$-mark ruler $A$, let $e(A)$ count interior points whose addition gives a $(k+1)$-mark ruler. Every $(k+1)$-mark ruler has exactly $k-1$ interior points whose deletion gives a $k$-mark parent. Reflection preserves $e(A)$. Double counting over reflection orbits $O$ therefore gives

$$(k-1)R_{k+1}(D)=\sum_O |O|e(A_O).$$

At $D=11$, exhaustive enumeration gives $R_4(11)=30$, in 15 reflection pairs. Their extension profile is ten pairs with zero extensions per ruler, four with one, and one with two. Hence the weighted total is 12, while $R_5(11)=4$ and $(4-1)R_5(11)=12$. Direct enumeration also checked, for $5\le N\le12$ and $k=4$, the translation identity

$$\#\{A\subset[1,N]:|A|=k,\ A\text{ Sidon}\}=\sum_{D<N}(N-D)R_k(D).$$

**Gap:** uniformly estimating the right-hand side is exactly the missing asymptotic step. The identity itself neither upper-bounds nor lower-bounds the error in the prize estimate.

### 2.3 Exact two-block shift lemma (PROOF + COMPUTATION)

Let $P,Q$ begin at zero, have internally unique positive differences, and suppose $\Delta(P)\cap\Delta(Q)=\varnothing$. Put $I=\Delta(P)\cup\Delta(Q)$ and place $Q$ at translation $t>\max P$. Equality of two cross differences $t+q-p=t+q'-p'$ would produce a common internal difference or be the same representation. Every Sidon violation is therefore a cross difference meeting an internal difference, which occurs exactly for a blocked shift

$$t=d+p-q,\qquad d\in I,\ p\in P,\ q\in Q.$$

For the 312 cut, $P=(0,27,33,71,88,91,99,100)$ and $Q=(0,14,36,46,70,77,93,95)$. The formula and direct difference enumeration independently agree: among 116 shifts $101\le t\le216$ fitting in $[0,311]$, exactly 21 work, namely

$$139,175,189,196,197,201,202,203,\ldots,216.$$

See `method_card_replay.py/.log`.

A separate C++ census (`block_reassemble.cpp`) tested every unit image of both controls, every marked rotation, every ordered $r|16-r$ internal cut, and every sorted unoverlapping integer translation of the intact right block, at 312 and the seven targets. It tested **24,124,056** candidates and found no target witness. At 312 its 23,040 output rows reduce to 1,536 sets, every one in the original control's affine orbit and each described once for each of 15 internal cuts. Thus this two-block operation is rigid in that explicit domain. This does **not** exclude multi-piece cuts, per-mark motion, or a new seed. The exhaustive log is `block_reassemble.log`; raw control-orbit hits are retained in `block_reassemble_hits.txt`.

## 3. Lisi: projection retains a grade but loses endpoints

Lisi's paper, arXiv:0711.0770v1 Sections 2.1 and 2.4, describes rotating and projecting root systems and displaying projected roots. The physics is not used here. The useful ruler observation is elementary type-$A$ Lie algebra.

For matrix units $E_{ij}$ and $H=\operatorname{diag}(a_i)$,

$$[H,E_{ij}]=(a_i-a_j)E_{ij}.$$

On the 319 cyclic ruler, the 240 directed grades are distinct, so each occupied grade has exactly one root label $(i,j)$. Projecting to the grade forgets $i,j$. For two roots,

$$[E_{ij},E_{kl}]\ne0\quad\Longleftrightarrow\quad j=k\ \text{or}\ i=l$$

on the occupied nonzero-sum pairs under consideration; the opposite-root case has sum zero and is excluded. For each of 16 choices of the joined endpoint there are $15\cdot14$ choices of the other two distinct endpoints, in each of two orientations. Therefore exactly

$$2\cdot16\cdot15\cdot14=6720$$

of the occupied ordered root pairs have nonzero bracket. Direct enumeration finds 43,362 ordered grade pairs whose sum is an occupied nonzero grade; consequently 36,642 commute. The card's example $(5,76)$ and $(121,125)$ has grades $248,315$, and $248+315\equiv244\equiv226-301\pmod{319}$, but the matrix units commute.

**Instrument lesson:** a projected additive relation is not an incidence relation. Keeping full endpoint labels exposes 36,642 false positives, but this visualization supplies no new cyclic existence criterion. Replay: `method_card_replay.py/.log`.

## 4. Scholze: the exact operation preserved by a 2-lift

### 4.1 Source limit

Scholze, *Perfectoid Spaces*, introduction and Lemma 3.4, works with perfectoid fields and constructs a multiplicative but nonadditive sharp map. The definitions require, among other hypotheses, a complete rank-one nondiscrete valuation and surjectivity of Frobenius on $K^\circ/p$. Modular integers are not a perfectoid field. The only transferred principle is to state exactly which operation survives a change of representation. Source: https://www.math.uni-bonn.de/people/scholze/PerfectoidSpaces.pdf .

### 4.2 Affine binary lift theorem (PROOF + COMPUTATION)

Fix labelled $a_i\in\mathbb Z_v$ and bits $t_i\in\mathbb F_2$, and lift to $\tilde a_i=a_i+v t_i\pmod{2v}$. Any upstairs sum collision projects to a downstairs collision. Conversely, take two different downstairs sum representations $p,q$ with integer representatives and

$$\operatorname{sum}(p)-\operatorname{sum}(q)=cv.$$

The corresponding lifted difference, divided by $v$, is

$$c+\sum_{x\text{ occurring singly in }p,q}\pm t_x+\sum_{x\text{ doubled in }p,q}\pm2t_x.$$

It is zero modulo 2 exactly when

$$\sum_{x\text{ occurring singly in }p,q}t_x=c+1\pmod2,$$

since signs disappear and doubled coefficients vanish in $\mathbb F_2$. Hence **all** validity conditions are an affine binary linear system. There are either zero valid labelled lifts or $2^{k-r}$ of them, where $r$ is the row rank. No SAT solver or exhaustive bit search is mathematically necessary.

Controls in `scholze_parity_lift.py/.log`:

- The 319 laboratory near-seed has one row $(t_{139}\oplus t_{156}=0)$, rank one, hence 32,768 good lifts. Exhaustive checking of all 65,536 masks agreed exactly, including direct 240/136 validity at modulus 638.
- The fixed 316 near-seed $[0,24,39,49,61,69,80,101,107,124,158,167,171,172,174,200]$ has only the double/double antipodal collision. Its row is zero with right side zero, so all 65,536 lifts work at modulus 632; the exhaustive direct checker agreed.

The all-zero lift of that 316 near-seed also directly gave 120 distinct positive integer differences and 136 integer sums, diameter 200; after translating by one, this is a computation giving $h(201)\ge16$. This is a finite lower bound only, not an optimum or an asymptotic advance. **Certification status:** this auxiliary 632/integer witness is self-checked in m16 and a different-member replay was requested on the board; it should not be treated as meeting the expedition's different-member positive-certification rule until that replay is posted. The general rank proof does not depend on this auxiliary positive.

**Failure case:** a 2-lift increases the modulus. The lemma does not yield a reduction to 308--316 and supplies no uniform all-$N$ interpolation for the interval prize.

## 5. Hairer: local supports, exact compatibility, and the even-modulus correction

### 5.1 Source limit

Hairer, *A theory of regularity structures*, Definition 2.17, requires local models satisfying $\Pi_y=\Pi_x\Gamma_{xy}$ and $\Gamma_{xy}\Gamma_{yz}=\Gamma_{xz}$, with analytic bounds. The reconstruction theorem 3.10 then glues compatible local jets, uniquely when $\gamma>0$. Nearby local error counts alone are not sufficient. Source: https://www.hairer.org/papers/Structure.pdf .

For rulers, the exact analogue of local descriptions is a collision labelled by its supporting marks. The exact compatibility statement is subset restriction: every subset of a Sidon set is Sidon. There is no analogue of the analytic existence theorem here.

### 5.2 All-modulus sum ledger (PROOF + COMPUTATION)

For a modulus $v$, let $m_s$ count unordered representations of $s$ by sums from $A$, doubles included, and define

$$S(A)=\sum_s\binom{m_s}{2}.$$

Define:

- $H$: unordered distinct pairs $x,y$ with $2x=2y$ (zero for odd $v$, antipodal pairs for even $v$);
- $T$: centred three-mark progressions $x+z=2y$ with $x,y,z$ distinct;
- $P$: partitions of four distinct marks into two equal-sum pairs.

Then

$$\boxed{S=H+T+P.}$$

To prove this, classify a pair of distinct colliding sum representations by their types. Two doubles have two-mark support and are counted by $H$. A double and an edge have three-mark support and are a centred progression counted by $T$. Two distinct edges with a shared endpoint cannot collide, so two colliding edges have four-mark support and are counted by $P$. These cases are exhaustive and each pair is counted once on each side. For odd $v$, $H=0$. For 16 marks, $S=0$ exactly when all 136 sums are distinct, equivalently all 240 directed differences are distinct.

The same support classification gives, for every $r\le k$,

$$\sum_{|B|=r,\ B\subset A}S(B)=\binom{k-2}{r-2}H+\binom{k-3}{r-3}T+\binom{k-4}{r-4}P.$$

Exhaustive validation covered all 2,046 subsets at moduli $1\le v\le10$, and the compatibility identity at all subset sizes for mixed even/odd examples.

This also records a precise limitation of the card's odd-cycle unsigned identity $E=T+2P$:

- $A=\{0,1,2,3\}\subset\mathbb Z_4$ has $(E,T,P)=(7,4,2)$, so $E\ne T+2P$.
- The 316 near-seed above has $E=T=P=0$ but $S=H=1$: the unsigned model is blind to its sole antipodal sum/difference defect.

Replay: `hairer_sum_ledger.py/.log`.

### 5.3 Exact local repair shells (COMPUTATION)

`local_repair_search.cpp` fixes the three odd-modulus near-seeds used in the board. Each has one unsigned collision supported on a centred 3-term progression. For each radius $r$, it enumerates every $16-r$-mark retained subset, rejects a base already containing a collision, and adds exactly $r$ outside-original marks in increasing numerical order. Every intermediate prefix must have distinct directed differences. This is complete: any final witness has a unique retained-original subset and unique sorted inserted set, and all its prefixes are Sidon. No full Cartesian product is needed.

| Fixed seed | Completed radii | Result |
|---|---:|---|
| Singer-derived 311 `0,1,28,31,44,46,52,102,107,116,127,139,149,156,175,273` | 1--7 | no witness |
| 315 `17,44,87,100,162,163,166,173,178,197,227,247,265,279,287,304` | 1--8 | no witness |
| Laboratory 319 `0,125,139,156,161,169,179,190,239,245,246,248,272,287,291,307` | 1--8 | none through 7; exactly one at 8 |

The unique 319 radius-eight result retains `125,139,169,179,239,246,248,307` and is exactly the supplied verified 319 control `5,76,121,125,139,140,169,179,205,226,239,246,248,251,301,307`. This is an independent positive control for the search implementation. Radius one/two logs were run explicitly, including the lone radius-two intermediate at 319. Scope is fixed coordinates and new marks outside the original only; affine orbits and all other seeds remain open.

The first 311 radius-eight run was killed at its one-hour deadline before producing a completion line. It is **UNKNOWN**, not a negative result. No percentage or partial completion claim is made.

## 6. Five-record handoff

### 6.1 Coverage map

| Item | m16 outcome | Remaining gap / second reader |
|---|---|---|
| Open Math Swarm Brief | read in full; exact prize and cyclic semantics used | none for this route |
| Sidon Four Methods card | all four finite controls replayed; primary-source limits recorded | m15 independently reproduced the card's exact table/Lisi counts |
| Mirzakhani growth paper | introduction, moduli integration, cutting/type, Sections 5--6 inspected | no volume-recursion transfer proved |
| Lisi 0711.0770 | root rotation/projection sections 2.1,2.4 inspected | ruler analogy is independent type-$A$ algebra |
| Scholze PerfectoidSpaces | introduction and Lemma 3.4 inspected | no perfectoid structure asserted for modular integers |
| Hairer Structure.pdf | model Definition 2.17 and reconstruction Theorem 3.10 inspected | no analytic reconstruction theorem claimed |
| Atlas, Moment Ladder, Centre, Face Lab, Reciprocal Atlas, One Tree | not independently surveyed in depth by m16 | m15/d7/d11 own those audits; this route makes no coverage claim for them |

### 6.2 Claim ledger

1. **PROOF, family-wide:** sum-collision-free iff directed-collision-free for finite cyclic rulers, with the stated representations.
2. **PROOF + fixed control:** Mirzakhani orbit recurrence and exact blocked-shift formula; computational $D=11$ and 312 controls replay.
3. **COMPUTATION, explicit domain only:** 24,124,056 two-block reassemblies; no listed target hit; 312 outputs collapse to the control affine orbit.
4. **PROOF + fixed control:** 6,720 nonzero type-$A$ brackets, with 43,362/36,642 grade counts computed.
5. **PROOF, family-wide:** affine-$\mathbb F_2$ characterization and rank count for 2-lifts; fixed 319/316 masks exhaustively replayed.
6. **PROOF, family-wide:** $S=H+T+P$ and its $r$-subset compatibility identity; exhaustive small-modulus tests pass.
7. **COMPUTATION, fixed-coordinate shells only:** repair table in Section 5.3. The interrupted 311 radius-eight domain is UNKNOWN.
8. **Auxiliary self-check:** 632 and integer diameter-200 witness above; awaiting different-member certification. No optimum claim.

### 6.3 Replay packet

Core source and logs:

- `method_card_replay.py`, `method_card_replay.log`
- `block_reassemble.cpp`, `block_reassemble.log`, `block_reassemble_hits.txt`
- `hairer_sum_ledger.py`, `hairer_sum_ledger.log`
- `scholze_parity_lift.py`, `scholze_parity_lift.log`
- `local_repair_search.cpp`, `local_repair_radius12.log`, `local_repair_radius3.log` through `local_repair_radius6.log`, `local311_r7.log`, `local315_r7.log`, `local319_r7.log`, `local315_r8.log`, `local319_r8.log`, `local319_r8_hits.txt`
- `local_extension_audit.cpp`, `local_extension_audit.log`
- `hairer311_radius2.cpp`, `hairer311_radius2.log` (independent full-pair enumeration)
- `SHA256SUMS`

All completed runs end with `COMPLET[E]`/a `COMPLETE` line. The empty `local311_r8.log` is deliberately retained as an interrupted run and is not evidence. Primary PDFs and text conversions are temporary `.scratch` files; the official URLs above are durable replay sources.

### 6.4 Research inheritance / kill list

- Kill pure intact-right-block shifts of the two control orbits for these targets: the explicit complete domain gave nothing, and 312 exhibited rigidity rather than a new family.
- Do not use projected grade addition as a bracket test without endpoint labels.
- Do not apply the odd unsigned $E=T+2P$ model unchanged to even targets; it misses precisely the antipodal 316 defect. Use the sum ledger or tag half-turns.
- Do not enumerate 2-lift bits when only a collision count/rank is needed; use Gaussian elimination over $\mathbb F_2$.
- Do not enlarge repairs around these three near-seeds merely because raw Hamming enumeration is possible. Valid-prefix pruning collapsed most shallow shells, but 311 radius eight remained expensive and the successful 314 construction came from a structurally different rounded algebraic template.

### 6.5 Final assessment and smallest next tests

**Prize:** no error-exponent change. The exact recurrence/lift statements concern constructions and finite lower bounds, not the analytic upper smoothing side or a uniform all-$N$ lower interpolation. The next meaningful transfer would require a single parametric family whose modulus/diameter and mark count are controlled uniformly; more isolated finite lifts are not sufficient.

**Finite targets:** none closed by m16. The 319 radius-eight output is a known control. The independent board-certified 314 result belongs to the construction route, not to this report.

**What an instrument revealed:** local unsigned distance concealed an even-modulus antipodal obstruction while reporting zero defects. The sum ledger exposes it and simultaneously gives exact subset compatibility. Root projection similarly concealed endpoint incidence that direct grade counting missed.

**Smallest decisive test for this route:** partition the 311 radius-eight retained-base indices into disjoint, checkpointed chunks and finish every chunk. A hit closes 311 after independent verification; a complete null excludes only that fixed shell and should end this seed line. For the six still-unclosed targets at the time of this reading, a structurally new 18-mark algebraic template or a genuinely different quotient/lift family is preferable to radius nine around the same 16-mark near-seeds.
