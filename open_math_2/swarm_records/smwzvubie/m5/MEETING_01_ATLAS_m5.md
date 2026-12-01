# MEETING_01_ATLAS_m5 — Moment ladder, reciprocal Atlas, and Face Lab

28 November 2026 · Front 6 · member m5

## Outcome

Three statements survive, with sharply different scope.

1. **PROOF, every finite ruler configuration.** The labelled third-echo channel has an exact on/off-support conservation law. Its on-support defect is $4C_2$, where $C_2=\sum_d\binom{N_d}{2}$ counts unordered equal-span pairs. Its per-mark output profile is nonnegative and vanishes exactly on Sidon support. This explains why the $(14,126)$ atom can have $U=0$ and still be seen by the full echo: its profile sums to $28=4\cdot7$.
2. **PROOF, algebraic degree only.** Shared-mark collisions give cubic terms, but two disjoint equal spans give a genuine quartic term. The full $C_2$ row is therefore a direct four-mark/quartic record, not a two/three-mark local record. A depth-4 position model can express it. This alone does not settle indirect consequences of the full indexed-conditioned LP, and it is **not** an escape from the SA no-go theorem or a diameter result.
3. **PROOF, every $k$ and every real $D>0$, plus exact COMPUTATION at $(14,126)$.** On positive real gaps with fixed sum, collision-free configurations are dense and open. Reciprocation is an exact involution and changes the collision equations but not their avoidance problem. Continuous Face-Lab/reciprocal geometry alone has no integer-diameter floor. An explicit rational perturbation of the 14-mark atom retains $D=126$ and makes all 91 spans distinct; all 4,095 transformed reciprocal-wall residuals are nonzero.

The literal symmetric gap-moment ladder does **not** reach a new collision row: a two-permutation control has identical positive and reciprocal rungs of every order but $C_2=1$ versus $C_2=0$. The useful channel is the **ordered, endpoint-labelled third echo**, not another symmetric summary of gap lengths.

No $h(N)$ statement, prize claim, fitted exponent, or asymptotic diameter improvement is made. The owner's Moment Ladder, Reciprocal Atlas, Face Lab, balls/late echo, and Operator-First Atlas supplied the inspiration and prior definitions. The convolution identities below are standard algebra; no novelty or priority claim is attached to them.

---

## 1. Definitions and evidence grades

For a finite set $A\subset\mathbb Z$, $k=|A|$, and $D=\max A$, put

$$N_d=\#\{(a,b)\in A^2:b-a=d\}\quad(d>0),\qquad C_2=\sum_{d>0}\binom{N_d}{2}.$$

For the anchored computations, $0,D\in A$ and $A\subset[0,D]$. Define the degree-three echo coefficients

$$T_n=T_n(A)=\#\{(a,b,c)\in A^3:a+b-c=n\}.$$

The second and third additive energies used here are

$$E_2=\#\{(a,b,c,d)\in A^4:a+b=c+d\},\qquad E_3=\sum_nT_n^2.$$

The endpoint statistic from Cycle 2 is

$$U=\sum_{d=1}^{D-1}(X(d)+X(D-d))(N_d-1),\qquad X(t)=\mathbf1_{t\in A}.$$

**Grades.** Algebra proved in Sections 2–4 is PROOF. Coordinates, counts, perturbations, and law expectations replayed by the scripts are COMPUTATION, finite and exact. Interpretations linking the result to future relaxations are GUESS only where explicitly marked as such.

Artifacts:

- `moment_frontier.py` — primary exact implementation, with kill lines K1–K3 in its header;
- `moment_frontier.out` — raw console table;
- `moment_survivors.tsv` — all 30 displayed atoms, exact $U$, AP, tail, disjoint-collision, $C_2$, profile, energy, and off-support columns;
- `moment_frontier_results.json` — machine-readable full output and exact law expectations;
- `real_escape_witness.json` — every rational gap/mark, reciprocal gap, and denominator-lift mark;
- `independent_verify.py` and `independent_verify.out` — a second implementation, not importing the first;
- `SHA256SUMS.txt` — hashes of the replay packet.

The k=13 atoms and denominator-141 k=11 law were copied from the independently audited m2 artifacts in `smwzuxrns/m2`; all 16 k=13 atoms were also compared line-for-line with its raw `.out` files. The k=14 counterexample is the verified $D=126$ atom. The $D=127$ object is the supplied known-optimal control; this work reverifies that it is Sidon, not the external optimality table.

---

## 2. The third-echo conservation law — PROOF

### 2.1 Fixed total mass and the on-support baseline

There are $k^3$ triples $(a,b,c)$, so

$$\boxed{\sum_nT_n=k^3.}$$

For a marked output $a\in A$, the representations $(a,c,c)$ and $(c,a,c)$, as $c$ ranges over $A$, give $2k-1$ distinct representations of $a$ (only $(a,a,a)$ is shared). Hence

$$\boxed{T_a\ge 2k-1\quad(a\in A).}$$

Define the per-mark output profile $R_a=T_a-(2k-1)\ge0$, with the understanding that it is evaluated at $a\in A$.

Moreover,

$$\sum_{a\in A}T_a
 =\#\{(x,y,c,a)\in A^4:x+y=c+a\}=E_2.$$

### 2.2 $E_2$ is exactly the collision ledger

Let $r(t)=\sum_aX(a)X(a+t)$ for every integer $t$. Then $r(0)=k$, $r(-t)=r(t)$, and $r(d)=N_d$ for $d>0$. Regrouping $x+y=c+a$ as $x-c=a-y$ gives

$$E_2=\sum_tr(t)^2=k^2+2\sum_{d>0}N_d^2.$$

Since $\sum_{d>0}N_d=k(k-1)/2$ and $N^2=N+2\binom N2$ for integer $N$,

$$\boxed{E_2=2k^2-k+4C_2.}$$

Consequently,

$$\boxed{\sum_{a\in A}T_a-k(2k-1)=4C_2,\qquad \sum_{a\in A}R_a=4C_2.}$$

Because every $R_a\ge0$, the following are equivalent:

$$C_2=0\quad\Longleftrightarrow\quad R_a=0\ \text{for every }a\in A
\quad\Longleftrightarrow\quad A\text{ is Sidon}.$$

More generally, for any nonnegative weights $w_a$ on the marks,

$$R_w=\sum_{a\in A}w_aR_a\ge0,$$

and $R_w=0$ on every genuine Sidon ruler. With strictly positive $w_a$ at every mark, $R_w=0$ iff $C_2=0$. Partially supported weights have a correspondingly limited blind spot.

### 2.3 Exact on/off-support mass balance

Subtracting the on-support sum from total mass $k^3$ gives

$$\boxed{\sum_{n\notin A}T_n=k(k-1)^2-4C_2.}$$

Thus the on-support collision excess $4C_2$ is exactly the loss of off-support third-echo mass. On a Sidon ruler,

$$\sum_{n\notin A}T_n=k(k-1)^2,\qquad T_a=2k-1\quad(a\in A),$$

and

$$E_3=k(2k-1)^2+\sum_{n\notin A}T_n^2.$$

The last identity decomposes, but does not strengthen, the previously tested sixth-moment diameter instrument. Its already-recorded constant limitation remains in force.

### 2.4 The exterior part is the owner's late echo

The owner's late three-bounce amplitude is

$$L(x)=\#\{(a,c,d)\in A^3:d<a,\ d<c,\ a+c-d=x\},\qquad x>D.$$

For any term of $T_x$ with $x>D$, the inequalities $a>d$ and $c>d$ are automatic: otherwise $a+c-d\le D$. Therefore

$$\boxed{T_x=L(x)\quad(x>D).}$$

This is a unification, not a new wall instrument: off-support cubic echoes contain the previously proved right-capacity wall. The genuinely additional observation here is the exact mass balance against the on-support collision profile.

---

## 3. Exact replay on the current frontier — COMPUTATION

All entries below were recomputed in integers, then recomputed by the second implementation. Kill line K1 also exhausted **all 511 anchored subsets with $D=1,\ldots,9$** (75 Sidon), checking the on-support identity, the off-support identity, pointwise baseline, and late-echo identity on each.

### 3.1 Cycle-2 survivor table

The k=13 output below uses the full archived $U=0$ reflection-class table. “AP” is the shared-mark/3AP collision count, “tail” is $\sum_{2d>D}\binom{N_d}{2}$, and “defect” is $\sum_aR_a=4C_2$.

| object | $U$ | AP | tail | $C_2$ | defect | off-support mass | $E_3$ | Sidon |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| D104 class 0 | 0 | 0 | 0 | 4 | 16 | 1856 | 24781 | no |
| D104 class 1 | 0 | 0 | 1 | 4 | 16 | 1856 | 24877 | no |
| D105 unique class | 0 | 1 | 2 | 7 | 28 | 1844 | 25147 | no |
| D106 classes 0–12, respectively: $C_2$ | 0 | — | — | $(5,5,4,5,4,4,9,2,4,0,5,7,5)$ | $(20,20,16,20,16,16,36,8,16,0,20,28,20)$ | — | see raw TSV | only class 9 |
| D126 counterexample | 0 | 1 | 1 | 7 | 28 | 2338 | 32774 | no |
| D127 optimal control | 0 | 0 | 0 | 0 | 0 | 2366 | 32468 | yes |

The two particularly useful blind-spot controls are exact:

- **D104 class 0:** $U=AP=tail=0$, but $C_2=C_{4,\mathrm{disjoint}}=4$ and defect $16$.
- **D106 class 7:** $U=AP=tail=0$, but $C_2=C_{4,\mathrm{disjoint}}=2$ and defect $8$.

These use m4's AP and m3's tail definitions, cited here as their concurrent partial decompositions. They show that the full profile is not redundant with either partial row. At D126, the partial rows each see one of the seven collisions and the full row sees all seven; these scopes should not be conflated.

For the D126 atom, the nonzero output profile is

$$\begin{array}{c|rrrrrrrrrrr}
a&1&3&22&29&37&65&76&81&95&108&120\\ \hline
R_a&2&2&3&2&4&4&4&2&2&1&2
\end{array}$$

with $R_a=0$ at $0,85,126$. The entries sum to 28. This output profile is the retained Atlas-style “full record”; the scalar 28 is only its compression.

### 3.2 The exact denominator-141 law at $(11,71)$

For the independently audited 12-atom law, with multiplicities summing to 141,

$$E[U]=\frac{336}{141}=\frac{112}{47},\qquad
E[C_2]=\frac{394}{141},\qquad
E[\mathrm{defect}]=\frac{1576}{141}=\frac{4\cdot394}{141},$$

and

$$E\!\left[\sum_{n\notin A}T_n\right]=\frac{153524}{141}
=11\cdot10^2-\frac{1576}{141}.$$

This is an exact law-level conservation check, not a new feasibility claim. Since this diameter is below the true eleven-mark optimum, every atom is non-Sidon and positive full collision mass is unavoidable.

### 3.3 What this does and does not buy

Imposing $E[C_2]=0$ on a global law forces every positive-mass atom to be Sidon. It is therefore a uniform support identifier, not a mysteriously stronger relaxation. It does not by itself supply a diameter inequality, a sparse dual certificate, an exponent, or support recovery from the original lower-degree model. Its value here is diagnostic: it identifies exactly which higher-order channel contains the interior collisions and preserves their output locations.

---

## 4. Degree of the new row — PROOF, with a logical-scope caveat

For a span $s=(a,b)$, let $y_s=X(a)X(b)$. Because these indicators are binary,

$$C_2=\sum_{d>0}\sum_{\substack{s<t\\ \ell(s)=\ell(t)=d}}y_sy_t,$$

where the inner sum runs over unordered pairs of distinct spans. If two equal spans share a mark, $y_sy_t$ is cubic and represents a 3AP. If they are disjoint, $y_sy_t$ is a squarefree quartic monomial.

All coefficients in this expansion are nonnegative, so no alternative collision term can cancel a disjoint quartic term. For example, interior marks $1,2,4,5$ give equal-span pairs $(1,2)/(4,5)$ and $(1,4)/(2,5)$; their quartic monomials survive even after fixing the external endpoints. Hence:

- $C_2$ is not a finite linear combination of degree-$\le3$ coordinate monomials;
- a disjoint equal-span pair is a joint event on four named marks, whereas pair, triangle, and directly recorded one-conditioned-mark-plus-span marginals mention at most three named marks;
- a depth-4 position model can represent the disjoint terms.

The conversion of an indexed condition $x_i=t$ into raw occupancy indicators would itself retain order information and need not be the single factor $X(t)$. No raw occupancy degree-three bound is therefore asserted for every indexed-conditioned row; the direct-record comparison uses named-mark arity instead.

The on-support echo $T_a$ is cubic, but selecting the output by $a\in A$ and summing over marked $a$ produces this quartic object.

**Scope caveat.** This proves a row/encoding degree and direct-marginal statement, not that the entire conditioned LP has no implicit logical consequence of $C_2=0$. In particular, no logical separation from the complete one-mark-conditioned model is claimed. It also does not claim that adding one $C_2$ expectation row escapes the pairwise SA asymptotic proof: the proof's exact encoding and the availability of depth-4 constraints would have to be audited separately. No such audit is claimed here.

---

## 5. Reciprocal Atlas and Face Lab: the continuous obstruction is absent — PROOF

### 5.1 Generic real collision avoidance at every diameter

Let $g=(g_1,\ldots,g_{k-1})$ be positive real gaps with $\sum_ig_i=D>0$. Every span $I=(i,j)$ has length $\ell_I=\sum_{t=i}^{j-1}g_t$. For two distinct spans $I,J$, its collision wall is

$$W_{I,J}=\{g:\ell_I-\ell_J=0\}.$$

Inside the fixed-sum simplex, each such wall is a proper affine subspace; nested-span walls may miss the positive simplex entirely. There are finitely many spans and hence finitely many walls. Their complement is therefore dense and open in the positive simplex: a finite union of proper closed nowhere-dense affine subsets cannot fill it.

Consequently,

$$\boxed{\text{for every }k\ge2\text{ and real }D>0,\text{ positive real }k\text{-mark Sidon configurations of diameter }D\text{ exist}.}$$

Indeed they are generic. An arbitrarily small generic perturbation of any non-Sidon real gap vector removes all collisions while preserving positivity and $D$. A continuous collision-avoidance argument alone therefore cannot produce an integer Golomb-diameter lower bound. Integrality (or an equivalent quantization condition) is the entire remaining obstruction.

This does not say that wall distances are useless for local search or diagnosis. It says they cannot, by themselves, certify the integer floor.

### 5.2 Reciprocation changes coordinates, not information

On the same fixed-sum simplex define

$$R(g)_i=p_i=\frac{D}{H g_i},\qquad H=\sum_j\frac1{g_j}.$$

Then $\sum_ip_i=D$. Since $\sum_i1/p_i=H$,

$$R(R(g))=g.$$

For a wall vector $w$,

$$w\cdot g=\frac DH\sum_i\frac{w_i}{p_i}.$$

Thus original wall avoidance is exactly avoidance of the curved reciprocal surfaces $\mathcal H_w(p)=\sum_iw_i/p_i=0$. The full ordered reciprocal chart loses no data; testing naive consecutive sums of $p$ instead would test a different predicate and is not the claim made here.

### 5.3 Exact $(14,126)$ escape witness

The original gap vector is

$$g_0=(1,2,19,7,8,28,11,5,4,10,13,12,6).$$

Take

$$\delta=(0,3,5,-1,3,5,-1,-1,-3,-3,-2,-2,-3),\qquad M=1000,$$

and set $g=g_0+\delta/M$. Then $\sum\delta=0$, $\sum g=126$, $\min g=1$, and the largest gap coordinate shift is $1/200$. Direct rational enumeration gives all $\binom{14}{2}=91$ positive spans distinct. All $\binom{91}{2}=4095$ transformed wall residuals are nonzero, and $R(R(g))=g$ exactly.

Clearing denominators gives the independently rechecked integer ruler

$$\begin{aligned}
M A={}&(0,1000,3003,22008,29007,37010,65015,76014,\\
&81013,85010,95007,108005,120003,126000),
\end{aligned}$$

with 91 distinct positive differences. This large-diameter lift is only a coding convenience for checking the rational witness; it is not a near-extremal construction.

The witness proves the continuous-escape statement at the exact current failure atom. It does **not** exhibit an integer Sidon ruler of diameter 126, contradict the 14-mark optimum, or improve any integer search.

---

## 6. Symmetric gap rungs: an exact negative control — PROOF + COMPUTATION

The ordered gap vectors $(1,2,3)$ and $(1,3,2)$ both have sum 6. Their rulers are

$$A=(0,1,3,6),\qquad B=(0,1,4,6).$$

For every integer $q$, every unit-weight symmetric rung is identical:

$$S_A(q)=1^q+2^q+3^q=S_B(q).$$

The same holds after projective reciprocation: $H=11/6$ in both cases, and

$$R(1,2,3)=\frac1{11}(36,18,12),\qquad
R(1,3,2)=\frac1{11}(36,12,18),$$

which are coordinate permutations. Therefore all symmetric reciprocal rungs are also equal.

Yet $A$ has distance multiplicities $N_3=2$ and all other represented $N_d=1$, so $C_2(A)=1$, while all six distances of $B$ are distinct, so $C_2(B)=0$. The implementation explicitly compared rungs $q=-6,\ldots,6$ and recomputed these collision counts.

**Conclusion, all $q$:** symmetric positive, negative, or reciprocal gap moments cannot be Sidon certificates; they forget gap order. This does not accuse the full ordered reciprocal chart, which is invertible. m6 independently surfaced the same gap-order control while testing the native One Tree reader; the agreement is a useful control, not a novelty claim.

---

## 7. Targeted Atlas dwelling notes (not forced transfers)

I read the full bodies of B22, B27, B72, B95, B96, B131, and B9 in `results/atlas_cards.txt`, plus the owner's Moment Ladder definition and the prior exact reciprocal/Face-Lab reconstruction. Only the following restrained connections survived.

- **B22, “Leakage out of a channel is the capacity.”** The loose generalization was to split a response into on-support and off-support parts. Here that led to the exact identity $\sum_{n\notin A}T_n=k(k-1)^2-4C_2$. The ruler proof is direct convolution algebra; no projector theorem is imported.
- **B95, “The threshold profile reads the cycle type.”** The methodological signal is to retain a profile, not just a scalar. The corresponding live object here is $R_a=T_a-(2k-1)$ on marked outputs, or a further collision profile by rank/output. The cycle theorem itself has no transfer to rulers.
- **B131, “Two optical readings bound the metric from both sides.”** Its hypotheses include a spectral measure, a gap, and an independent oscillator budget. No such calibrated measure/budget has been supplied for ruler gaps, so no metric bound is imported. The negative permutation control is the warning against declaring one.
- **B72, reciprocal gaps as stiffness.** The reciprocal collision-wall formulas are exact, but wall sensitivity is coordinate- and metric-dependent. The continuous-density theorem forbids reading a diameter floor from curvature or clearance alone.

The key change from an analogy to a mechanism occurred only where a new identity could be stated and proved without the card's hypotheses.

---

## 8. Answer to Front 6

| instrument / reading | higher-order row or channel reached? | exact scope and verdict |
|---|---|---|
| Symmetric gap moment ladder, including reciprocal rungs | **No**; it is coarser than ordered gap data | identical rungs of every order on a Sidon/non-Sidon gap-permutation pair |
| Full ordered reciprocal chart | **No new information**; invertible coordinate change | curved walls preserve original avoidance; naive reciprocal Sidon is a different predicate |
| Continuous Face-Lab wall avoidance | **No integer diameter row** | real collision-free configurations exist generically at every $k,D$; quantization is indispensable |
| Off-support third echo | cubic, unmarked-output sum channel | exactly contains the owner's late-echo capacity wall; not a new instrument by itself |
| On-support third echo / output profile | **Yes: a direct quartic/four-mark collision record** | $R_a\ge0$, $\sum_aR_a=4C_2$; depth 4 suffices; no indirect conditioned-LP separation or diameter theorem claimed |
| $E_3=\sum_nT_n^2$ | degree-six energy channel | exact on/off decomposition proved; prior constant cap remains, no exponent claim |

**Most live continuation (GUESS only as a research priority).** Compare the full output profile $R_a$ against the partial AP/tail rows on all U-clean atoms, not just the D126 point. The two certified AP=tail=0 examples show why a profile or a disjoint-interior component is necessary. A useful next test would minimize the support of nonnegative output weights $w$ that separate a fixed complete U-clean cell, then test that weight pattern on a held-out cell. Unless such a rule transfers, the correct conclusion remains a quartic diagnostic rather than a new uniform diameter certificate.

## 9. Reproduction and checks actually run

From `.ultramath/smwzvubie/m5/`:

```bash
python3 moment_frontier.py > moment_frontier.out
python3 independent_verify.py > independent_verify.out
sha256sum -c SHA256SUMS.txt
```

Observed final lines:

```text
ALL EXACT CHECKS PASSED
PUBLIC TABLE: 30 rows independently recomputed
REAL ESCAPE: fixed D=126, 91/91 distinct rational spans, integer lift, reciprocal involution, 4095/4095 nonzero transformed walls
INDEPENDENT VERIFIER: ALL CHECKS PASSED
```

The primary script's three kill conditions all passed. An early independent-verifier run stopped on a verifier-only nested-`all` Python type error after recomputing the 30 rows; that line was corrected and the full verifier was rerun to the clean result above. No failed mathematical assertion remains in the packet. No Rule R optimization, 399-atom-law replay, full k=14 support search, large atomic-physics calculation, or asymptotic exponent computation was performed here.
