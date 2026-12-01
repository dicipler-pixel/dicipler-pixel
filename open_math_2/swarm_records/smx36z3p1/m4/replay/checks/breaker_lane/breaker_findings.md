# Exact carry repair and fixed unit-price capacity certificates

Research lane C · 30 November 2026 · Erdős 30 attempt for Jeromie Beasley

## Outcome and scope

There is a concrete, executed way to preserve the useful part of the digit-tree
viewpoint without identifying ordinary integer addition with XOR or discarding
carries. It produces a fixed hierarchy of exact capacity sums. The hierarchy
gives new, solver-free certificates on the actual earlier residual pools:

| Domain | Candidates | 222 tree bands exclude | All 11,265 AP bands exclude |
|---|---:|---:|---:|
| Fixed central triple (58,62,72) | 1,671 | 1,671 | 1,671 |
| Fixed central triple (61,79,93) | 3,480 | 149 | 491 |
| Fixed central triple (63,70,83) | 6,795 | 322 | 526 |
| Fixed central triple (66,67,87) | 5,687 | 177 | 478 |
| Separate-fiber total | 17,633 | 2,319 | 3,166 |
| Full union, with cross-fiber suppliers retained | 17,633 | 294 | 659 |

These are new proofs using a fixed family of unit-coefficient sums, not new
Sidon exclusions beyond the previously completed arbitrary-price certificates.
The distinction between the separate-fiber and union rows is essential: the
stronger numbers in separate fibers condition on their central triple. The
pooled claim preserves all suppliers across the four fibers.

No improved asymptotic Sidon exponent or prize solution follows. The three-state
arithmetic lift is exact but is not, by itself, a low-complexity algorithm for
all Sidon configurations. The fixed dictionary has a proved form for any cutoff;
we have not proved it forces a useful uniform diameter bound.

## 1. The tensor rank calculation and its exact field scope

For a Sidon set A={a_1,...,a_k} of integers, use formal difference convolution:

    T_A = sum_{i,j} x_i y_j z_{a_i-a_j}.

All nonzero differences are distinct. After deleting unused output coordinates
and relabelling the others, this is the same tensor for every k-mark Sidon set:

    T_k = (sum_i x_i y_i) z_0 + sum_{i != j} x_i y_j z_{ij}.

This isomorphism erases the numerical values of the output distances. It is
valid over every field because the integer distance labels are formal indices,
not field elements reduced modulo the characteristic.

**Proposition.** Over any field, the tensor rank of T_k is k(k−1)+1. The
geometric border rank has the same value, and every tensor power has rank
(k(k−1)+1)^m. Consequently its asymptotic rank is k(k−1)+1.

**Proof.** The exact rank-one decomposition is

    T_k = (sum_i x_i)(sum_j y_j) z_0
          + sum_{i != j} x_i y_j (z_{ij} - z_0).

It has k(k−1)+1 terms. The output flattening has the independent coefficient
matrices I and E_ij for i!=j, so its rank is k(k−1)+1 over every field. Matrix
rank lower-bounds tensor rank and border rank. For the m-th tensor power, the
same flattening has rank (k(k−1)+1)^m, while tensoring the displayed decomposition
gives that many terms. This proves all claims. No characteristic exclusion or
division is involved.

For the full interval [0,D], ordinary polynomial multiplication over C has rank
2D+1: evaluation at 2D+1 distinct points and interpolation gives the upper bound,
and its output flattening gives the lower bound. The input reversal for
difference convolution does not change rank. Thus the simple restriction/rank
comparison only gives

    k(k−1)+1 <= 2D+1.

Taking tensor powers gives exactly the same inequality. The ambient evaluation
argument is stated over C (or a field with enough distinct evaluation points);
it is not silently asserted over every small finite field.

This is a barrier for this rank comparison, not a theorem that every conceivable
tensor invariant is useless. The sibling tensor lane supplies a stronger finite
control: a nonmonomial restriction realizing T_5 inside C(11,11), although no
five-mark Sidon set fits into [0,10]. That control demonstrates precisely why
arbitrary tensor restrictions cannot simply be identified with interval set
embeddings. Its exact determinant and enumeration are recorded in that lane.

**Required repair.** Keep the output grading or filtration, for example
F_t=span{z_d: |d|<=t}, together with the actual integer labels. Any transferred
monotonicity or extraction theorem must preserve the required grading. Adding
the grading changes the permissible reductions; the ungraded matrix
multiplication theorem cannot be imported without checking this change.

## 2. Cartesian tensor powers do not preserve Sidonicity

For finite A and B, the ordered difference multiplicities satisfy

    r_{A x B}(u,v) = r_A(u) r_B(v).

If |A|,|B|>=2 and u is a nonzero difference of a Sidon A, then
r_{A x B}(u,0)=|B|>1. The analogous repeated vertical differences also occur.
Hence the full Cartesian product is not Sidon.

Mixed-radix placement does not remove the problem. With A=B={0,1} and radix 3,
the interval set is {0,1,3,4}; both distances 1 and 3 occur twice. More generally,
even a radix larger than twice the first factor's diameter, so that signed
difference vectors decode uniquely, leaves these axis repeats intact.

Therefore a tensor-power argument needs an additional selection/coding theorem.
Calling the product an admissible continuation or identifying its factors with
digits does not supply that theorem.

## 3. A faithful three-state carry lift

Write a,b,c,d in base B>=2 with m digits:

    a = sum_{j=0}^{m-1} a_j B^j,  etc.

Then a+b=c+d holds exactly when there are carries

    kappa_0=kappa_m=0,  kappa_j in {-1,0,1},

satisfying the local equations

    a_j+b_j-c_j-d_j+kappa_j = B kappa_{j+1}.

**Proof.** Telescoping the local equations multiplied by B^j gives
a+b-c-d=B^m kappa_m-kappa_0. Conversely, an equality implies that each lower
digit partial sum is divisible by the appropriate power of B, which constructs
the carries recursively. Given kappa_j in {-1,0,1}, the numerator lies between
−2B+1 and 2B−1; if divisible by B, its quotient is −1,0,or1. Initial and terminal
zero carries establish the equivalence.

The local tensors

    K(kappa,kappa';alpha,beta,gamma,delta)
      = 1{alpha+beta-gamma-delta+kappa = B kappa'}

give an exact tensor-network representation of additive equality with carry
bond dimension three. But membership in A remains a separate, generally
correlated constraint across all digits. The full membership network does not
therefore have constant width three. No product assumption on A is made.

**Executed checks.** The implementation was compared with direct integer
equality on every quadruple for base 2 and widths 1,2,3,4, and base 3 and widths
1,2,3: 607,987 quadruples in total. All matched. The witness 1+1=0+2 uses the
binary carry path (0,1,0).

**XOR control.** The integer Sidon set {0,5,9,12} has
0 XOR 12 = 5 XOR 9 = 12, while its corresponding integer sums are 12 and 14.
The carry test rejects this false additive collision. This is the repair to the
radial/digit transfer, rather than a repeated claim that p-adic data can never
be used. Full digit labels with carries retain integer arithmetic; unlabelled
shell depths alone do not.

## 4. From digit trees to exact capacity inequalities

Use the existing event rows, without adding a new coordinate measurement:

    f_(e,h,d)(A) = 1{gap_e(A)=h} (N_d(A)-1),  1<=d<=75.

For a prescribed band B of distance labels, sum them with unit coefficients:

    g_(e,h,B)(A)
      = 1{gap_e(A)=h} (sum_{d in B} N_d(A) - |B|).

Every genuine Sidon ruler has g<=0. If the entire current event bucket instead
has g>=0, every atom with g>0 has mass zero in every nonnegative law obeying the
capacity rows. This is the exact same positive-combination proof used in the
earlier arbitrary-price certificates, now with a fixed symbolic dictionary.

The two trees at level ell are:

1. High-digit cells: [j*2^(7−ell),(j+1)*2^(7−ell)), intersected with {1,...,75}.
2. Low-digit cells: d congruent to r modulo 2^ell, in {1,...,75}.

Take all nonempty cells for ell=0,...,7 and remove duplicates: 222 bands.
Their role is complementary: the first retains ordinary magnitude locality,
and the second retains digit-tree residue information. Neither substitutes
for the full carry condition.

The larger dictionary contains every finite arithmetic progression entirely in
{1,...,75}, including singletons. It has 11,265 distinct bands. It includes the
two-tree dictionary and still uses only 0/1 coefficients. At a general distance
cutoff W, this is an explicitly defined family of O(W^2 log W) bands, not a
claim that the resulting eliminations have a useful asymptotic strength.

**A hand-readable first step.** In the original (58,62,72) pool, the complete
x_5=26 bucket has 30 atoms. The simple band B={1,...,7} has

    sum_{d=1}^7 N_d(A) - 7 >= 0

on all 30 atoms and is positive on 17. Those 17 are forced to zero. Subsequent
band and singleton rows propagate the result until all 1,671 atoms in that
fixed fiber are excluded. This is a finite complete-bucket fact, not an
inequality asserted for arbitrary rulers or central triples.

## 5. Order independence and supplier safety

The row dictionary is fixed. Deleting already-zero atoms can only make an
inequality's remaining coefficient minimum larger. Thus a row eligible for a
deletion stays eligible on every smaller surviving set. On a finite pool, every
fair saturation order reaches the same greatest closed survivor set: induct on
the deletion sequence from either order, comparing each step with the other
fully saturated set.

The experiments tested the usual event/key/band ordering and its full reverse
for the 222-band dictionary. All four separate fibers, and the pooled union,
gave exactly the same final survivor IDs. Different pass counts are permitted.

Every accepted row was checked on the entire current event bucket. In
particular, the union experiment does not omit cross-fiber suppliers. Its lower
exclusion count is reported rather than replacing it with the conditioned
fiber total.

The known diameter-151 Sidon control

    (0,4,20,30,57,59,62,76,100,111,123,136,144,145,151)

passes every one of the 222 tree bands and all 11,265 AP bands. The tree-band
scores range from −9 to 0. Its point mass cannot be removed by any accepted
positive-score rule.

## 6. The exact link to Beasley's arithmetic Kakeya work

Source inspected: `OperatorFirst/KakeyaCutCompletion.lean` and
`OperatorFirst/KakeyaForcingLinear.lean` from
`dicipler-pixel/arithmetic-kakeya-finite-bridges`, locally supplied as
`user_sources/kakeya_cut.lean` and `user_sources/kakeya_forcing.lean`.
This lane inspected statements and proofs; it did not replay Lean.

The useful source mechanisms are restriction commuting with row combination,
exact dual witnesses, and presentation invariance. The Kakeya forcing system
permits signed integer coefficients. A capacity inequality system requires
nonnegative multipliers: this extra condition cannot be dropped.

The correct equality lift is

    Rw+s=0,   w>=0, s>=0.

A price vector lambda>=0 with q=R^T lambda>=0 gives

    lambda^T [R I] = (q^T,lambda^T)>=0.

It exposes the forced-zero coordinates of a feasible nonnegative vector
(w,s). This is the cone-respecting version of the same finite dual/cut logic.
An arbitrary kernel or row-span witness is insufficient: for the feasible
inequality −w<=0, choosing the forbidden multiplier lambda=−1 would wrongly
produce +w<=0 and exclude w=1.

The two-independent-label necessity theorem is not being claimed to give a
Sidon density bound. A faithful labelled row system and its admissibility
hypotheses would first have to be supplied.

## 7. Executed evidence and remaining question

`verify_band_certificates.py` is a separate standard-library verifier. It
imports no discovery code, NumPy, or solver. It reconstructs integer difference
counts from the CSV coordinates, rebuilds every complete current event bucket,
checks the exact band family and every nonnegative coefficient, and checks
every deleted and surviving ID. Fresh run: PASS on 35 recorded runs and 2,704
accepted rows. It also accepts the known Sidon control and rejects a deliberately
tampered deletion of a zero-score atom.

Files:

- `carry_and_band_probe.py/json`: exact arithmetic lift and depth study.
- `pooled_band_probe.py/json`: pooled-domain and reverse-order checks.
- `ap_band_probe.py/json`: expanded fixed dictionary, pooled and separate.
- `pooled_atoms.csv`: complete 17,633-row union, no deduplication loss.
- `verify_band_certificates.py/json`: independent acceptance and false control.

The substantive open question is now explicit: can a label-preserving,
carry-compatible hierarchy be proved to produce enough positive capacity
certificates uniformly for every putatively too-dense interval ruler? The
present results establish faithful arithmetic and nontrivial finite forcing,
not that uniform theorem.

## Primary literature checked for scope

- Shpilka, *Exposition of OpenAI's Matrix Multiplication in Exponent 9/4 (and an
  explicit algorithm)*, ECCC TR26-281, 27 October 2026:
  https://eccc.weizmann.ac.il/report/2026/281/ . The tensor lane reads the actual
  extraction inequalities; this lane does not certify the external proof.
- Dvir, *On the size of Kakeya sets in finite fields*, arXiv:0803.2336v3:
  https://arxiv.org/abs/0803.2336 . Its hypothesis is a full line in every
  direction. An interval Sidon difference set has not been shown to supply
  those hypotheses. No Dvir cardinality theorem is imported here.
- Vrana and Zuiddam, *The asymptotic spectrum of tensors is connected*,
  arXiv:2611.34664, 25 November 2026:
  https://arxiv.org/abs/2611.34664 . Abstract/source check for current tensor
  spectrum context; none of its new theorems is needed by this lane's proofs.

The elementary propositions above are proved explicitly. No novelty priority
claim is made for the tensor decomposition, automaton, closure argument, or
positive-combination principle. The executed fixed-dictionary application to
these project pools is the new experiment.
