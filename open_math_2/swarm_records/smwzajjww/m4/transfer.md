# Piccirillo transfer: distance records are not extension states

## Scope and result

This note proves a strong form of the notebook's homometric-ruler example and
turns it into a precise requirement for any change of representation.  It does
**not** assert nonexistence of a 16-mark Sidon set in `Z_319`, and it does not
use an approximate wall clearance as evidence.

Put
\[
 A=(0,1,4,10,12,17),\qquad B=(0,1,8,11,13,17).
\]
For an integer ruler `C`, let `D(C)` be its set of positive pairwise distances,
let `S(C)=C+D(C)`, and let `X_x(C)=x-C`.  All rulers below are ordinary linear
rulers, with candidate marks larger than every existing mark.

The main conclusion is:

* `A` and `B` have the same distance set **and the same first-step extension
  predicate for every possible mark**, not merely for 31.
* After the common valid prefix 31, their second-step extension predicates
  differ at exactly six marks: 49, 50, 51, 52, 54, and 58.
* The exact extra information needed for the two-step predicate is the shadow
  `x-C` (equivalently, in the second-step formula, the reflected mark set
  `2x-C`).  A distance record alone is not a state that can be updated under
  extension.

## 1. Exact extension lemma (PROOF)

Let `C` be a linear Sidon (Golomb) ruler, put `D=D(C)`, and take
`M<candidate`, where `M=max C`.  For one new mark `x>M`, put `X=x-C`.  Its
elements are positive and pairwise distinct.  The old distances are pairwise
distinct by assumption, so
\[
 C\cup\{x\}\text{ is Sidon}\quad\Longleftrightarrow\quad X\cap D=\varnothing.
\]
Moreover `(x-a)=d` for some `a in C`, `d in D` is exactly `x=a+d`.  Hence
\[
 C\cup\{x\}\text{ is Sidon}\quad\Longleftrightarrow\quad x\notin C+D=S(C).
 \tag{1}
\]
This already identifies `S(C)`, rather than just `D(C)`, as the one-step
observable supplied by original coordinates.

Now append two marks `M<x<y`.  Write
\[
 X=x-C,\qquad Y=y-C,\qquad \delta=y-x.
\]
The new positive distances are `X`, `Y`, and the singleton `{delta}`.  Both `X`
and `Y` are internally duplicate-free.  The cross-collision condition is
\[
 X\cap Y\ne\varnothing
 \iff \exists a,b\in C:\ x-a=y-b
 \iff \delta=b-a\in D.
\]
Conversely, if `delta=v-u` for `u,v in C`, then `x-u=y-v`.  Also
`delta notin Y`, since `delta=y-a` would force `a=x`, whereas `x notin C`.
Collecting every possible collision proves
\[
 C\cup\{x,y\}\text{ is Sidon}
 \iff X\cap D=Y\cap D=\varnothing,\quad
       \delta\notin D,\quad \delta\notin X.
 \tag{2}
\]
Notice that `delta in D` accounts both for `delta` hitting an old distance and
for `X` hitting `Y`; these are not omitted from the test.

Assume the prefix `C∪{x}` is already valid.  Translating (2) into candidate
coordinates gives the complete second-step rejection set
\[
 \boxed{\quad \operatorname{Bad}_2(C,x)
   =(C+D)\ \cup\ (x+D)\ \cup\ (2x-C).\quad}
 \tag{3}
\]
Explicitly, a candidate `y>x` is rejected exactly when it belongs to this
finite set.  The three terms respectively mean: some `y-c` hits an old
distance; `y-x` hits an old distance (equivalently, the two new shadows meet);
or `(c,x,y)` is a three-term arithmetic progression, so `x-c=y-x`.

Consequently, even if two rulers have the same `D` and the same `C+D`, their
second-step futures can differ only through `2x-C`.  This is the precise
non-Markov mechanism in the example.

## 2. Complete computations for the two rulers (COMPUTATION)

Exact integer enumeration, independently implemented in Python and Lean, gives
\[
 D(A)=D(B)=\{1,2,\ldots,13,16,17\}
\]
and
\[
 A+D(A)=B+D(B)=\{1,2,\ldots,30,33,34\}.
\]
Therefore (1) yields, for **every** `x>17`,
\[
 A\cup\{x\}\text{ Sidon}\iff B\cup\{x\}\text{ Sidon}
 \iff x\in\{31,32\}\text{ or }x\ge35.
 \tag{4}
\]
No finite search cutoff is involved in this statement: beyond the maximum 34
of the common obstruction set, (1) accepts automatically.

At the common prefix `x=31`, the new-distance shadows are
\[
\begin{aligned}
 X_A&=31-A=\{14,19,21,27,30,31\},\\
 X_B&=31-B=\{14,18,20,23,30,31\}.
\end{aligned}
\]
Both are disjoint from the common old distance set, so both prefixes are
Sidon, but their distance records are already different.

Substitution in (3) gives the following rejection sets among `32<=y<=62`:
\[
\begin{aligned}
 \operatorname{Bad}_2(A,31)&=
   \{32,\ldots,45,47,48,50,52,58,61,62\},\\
 \operatorname{Bad}_2(B,31)&=
   \{32,\ldots,45,47,48,49,51,54,61,62\}.
\end{aligned}
\]
Every `y>62` is accepted by both: then `y>max S`, `y-x>max D`, and
`y-x>x>=max X`.  The table of split decisions is complete:

| second mark `y` | after `A,31` | after `B,31` | distinguishing obstruction |
|---:|:---:|:---:|---|
| 49 | accepts | rejects | `49=2*31-13`; `49-31=31-13=18` |
| 50 | rejects | accepts | `50=2*31-12`; `50-31=31-12=19` |
| 51 | accepts | rejects | `51=2*31-11`; difference 20 |
| 52 | rejects | accepts | `52=2*31-10`; difference 21 |
| 54 | accepts | rejects | `54=2*31-8`; difference 23 |
| 58 | rejects | accepts | `58=2*31-4`; difference 27 |

All other second decisions agree.  Thus the notebook's `(31,49)` witness is
one of exactly six split continuations after this prefix, not an isolated
numerical observation.

For an additional direct check of endpoint incidence, form for each mark the
star consisting of the distances to all other marks, then sort the six stars.
The resulting unlabelled star multisets for `A` and `B` are different; both
are printed in `transfer_results.json`.  This separates the representatives
without using their vertex names.  The proof above, however, uses the sharper
extension-specific data `X` and `2x-C`, rather than claiming that stars alone
are a universal extension state.

## 3. Transfer criterion for a new representation (PROOF)

Equations (1)--(3) give the following test.  If a proposed representation
`Phi(C)` is to preserve a two-step extension computation, it must at least
allow reconstruction of the relevant shadows and obstruction sets.  For a
fixed proposed path `(x,y)`, a sufficient exact record is
`(D, x-C, y-C, y-x)`; direct application of (2) then decides validity.  For
an ongoing unrestricted search, retaining the integer gap vector and its
anchor is sufficient and lets one recompute every such record.  Preserving
only `D(C)`, or even preserving the entire one-step predicate `S(C)`, does not
suffice, as (4) and the table demonstrate.

This also distinguishes two different claims about the reciprocal gap map.
For fixed `C0>0`, on strictly positive gap vectors,
\[
 R(g)_i=C0/g_i,\qquad R(R(g))=g.
\]
So the exact componentwise map itself loses **no** coordinate, endpoint, or
cyclic information: the inverse recovers the ordered gaps, and their sum
recovers the cyclic wrap constraint.  What is not preserved is the *same set
of linear wall equations*.  Writing `h=R(g)`, so `g_i=C0/h_i`, an original
equality `u·g=v·g` becomes, after cancelling `C0` and clearing denominators,
\[
 \sum_i u_i\prod_{j\ne i}h_j=\sum_i v_i\prod_{j\ne i}h_j,
\]
not generally `u·h=v·h`.  Dropping this pullback, using real instead of
integer data, or rounding an inverse can lose validity even though `R` itself
is injective.

Therefore a reciprocal-coordinate proposal transfers to the cyclic problem
only after all of the following checks:

1. invert with the same `C0`, retaining the gap order and chosen starting mark;
2. require positive **integer** gaps whose sum is exactly 319;
3. reconstruct cyclic marks by partial sums (the last partial sum wraps to the
   starting mark);
4. independently check all 240 directed differences modulo 319 for a 16-mark
   candidate.

An exact collision-free point for the pulled-back equations survives inversion
as a collision-free real gap vector; it becomes an integer cyclic Sidon ruler
only if the four checks above also pass.  An approximate high-clearance real
point need not round to one.  There is no additional mysterious wrap-around
loss in the exact bijection, but neither does wall clearance replace these
return checks.

## 4. Verification and evidence labels

* **PROOF:** equations (1), (2), and (3), and the involutive/injective statement
  for the reciprocal map, are proved above for all inputs satisfying their
  stated hypotheses.
* **COMPUTATION:** every displayed finite set and all acceptance decisions were
  recomputed with exact integers by `transfer_check.py`; its assertions cover
  the formulas and redundant direct distance enumeration through candidates
  500.  `Transfer.lean` independently checks the finite set identities and the
  complete split set by `native_decide`.  It compiles with Lean 4 and contains
  no `sorry` or added axioms.  Outputs are in `transfer_results.json`.
* **GUESS:** none.  No statement about Hamming-4/5 rigidity or global existence
  in `Z_319` is inferred from this finite linear-ruler example.
