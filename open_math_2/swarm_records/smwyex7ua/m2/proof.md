# Maximal ("saturated") Sidon sets in [N]: exact criterion, exact values, verified bounds

**Scope, stated first.** This note is about a *different* extremal function from the one in
Erdős problem 30. Erdős 30 concerns `h(N)` = the maximum size of a Sidon subset of {1,...,N}.
Here I study

  mu(N) = the *minimum* size of an **inclusion-maximal** Sidon subset of {1,...,N}
        = min{ |A| : A ⊆ [N] Sidon, and no x ∈ [N]∖A can be added while keeping A Sidon }.

This is exactly the quantity of **Erdős–Sárközy–Sós problem #156** (erdosproblems.com/156,
verified open 2026-11-27): *does there exist a maximal Sidon set A ⊂ {1,...,N} of size
O(N^{1/3})?* Known there: every maximal Sidon set has size ≫ N^{1/3} ("easy"), and Ruzsa
[Ru98b] constructed maximal Sidon sets of size ≪ (N log N)^{1/3}. Nothing below improves
either bound; see "What is and is not established" at the end. **Nothing here bears on
Erdős 30's h(N).**

Notation: [N] = {1,...,N}; A+A = {a+b : a,b ∈ A}; A+A−A = {a+b−c : a,b,c ∈ A};
2A = {2a : a ∈ A}. A set A is *Sidon* if all sums a+b with a ≤ b are distinct, equivalently
if all nonzero differences a−b (a≠b) are distinct.

## Lemma 1 (addability criterion)

Let A ⊆ [N] be Sidon and x ∈ [N]∖A. Then

  A ∪ {x} is Sidon  ⟺  x ∉ A+A−A  and  2x ∉ A+A.

*Proof.* A ∪ {x} is Sidon iff its multiset of nonzero differences has no repetition. Its
differences are the differences of A (distinct by hypothesis) together with ±(x−a), a ∈ A.
So a repetition occurs exactly when one of the following holds:
(i) x−a = x−a′ with a ≠ a′ ∈ A — impossible;
(ii) x−a = a′−x with a,a′ ∈ A, i.e. 2x = a+a′, i.e. 2x ∈ A+A;
(iii) x−a = b−c with a,b,c ∈ A, b ≠ c, i.e. x = a+b−c ∈ A+A−A
      (the sign −(x−a) = b−c gives the same condition with b,c interchanged).
As x ∉ A, x−a ≠ 0. Hence no repetition ⟺ 2x ∉ A+A and x ∉ A+A−A. ∎

**Corollary 1 (maximality).** A ⊆ [N] Sidon is inclusion-maximal ⟺

  [N] ⊆ A ∪ (A+A−A) ∪ {x : 2x ∈ A+A}.

**Machine check.** `scripts/check_criterion.py` tests the criterion against the definition on
*every* pair (A,x) with A ⊆ [N] Sidon, x ∈ [N]∖A, for all N ≤ 16: 65334 pairs, **0 mismatches**
(the weaker criterion without the "2x ∈ A+A" clause fails on 4456 of them).

## Lemma 2 (lower bound)

For every maximal Sidon A ⊆ [N] of size k:

  N ≤ |A| + |A+A−A| + |{x : 2x ∈ A+A}| ≤ k + k·|A+A| + |A+A| ≤ k + k(k+1)^2/2,

because |A+A| = k(k+1)/2 for a Sidon set. Hence any k with k + k(k+1)^2/2 < N is too small:

  mu(N) ≥ min{ k : k + k(k+1)^2/2 ≥ N } = (2N)^{1/3} (1 − o(1)),

which is the "easy ≫ N^{1/3}" direction of #156. Also mu(N) ≤ h(N) trivially (extend any
Sidon set to a maximal one; a maximum Sidon set is maximal).

## Exact values (exhaustive, certified)

`scripts/mu_exact.c` (C, DFS over Sidon sets with iterative deepening, difference bitset, and
the coverage test of Corollary 1) exhaustively decides, for each N, whether some maximal Sidon
set of size k exists, for k = 1,2,3,... It is exact: the search enumerates all Sidon k-subsets
of [N] up to the first k that works. Node counts are recorded (the exhaustive 6-element search at N = 88 totals 2.35*10^8 nodes).

Result: mu(N) = 1 for N=1; 2 for 2≤N≤4; 3 for 5≤N≤10; 4 for 11≤N≤22; 5 for 23≤N≤42;
6 for 43≤N≤67; 7 for 68≤N≤88. Full table: `scripts/exact_mu_1_88.txt`.

Equivalently, with C(k) := max{N : some maximal Sidon k-set lies in [N]}:
C(1..6) = 1, 4, 10, 22, 42, 67.

**Cross-check (not my computation).** These 88 values agree, with zero mismatches, with OEIS
A382397 (checked against its b-file, n ≤ 183). A382397's comment records "Maximum n having
a(n)=k: 0, 1, 4, 10, 22, 42, ..." and adds that there are "insufficient known terms ... to
distinguish from other sequences"; my independent computation supplies the next term, 67.
So the exact values are **not new**: they reproduce known data with a different algorithm.

## Verified upper bounds beyond the published exact range

The exact table stops at n = 183 (a(183) = 9). I construct explicit maximal Sidon sets
(decreasing-greedy on the coverage derived from Corollary 1, completed by ruin-and-recreate)
for larger N; every set is certified by `scripts/verify.py`, which checks Sidon-ness and
maximality straight from the definitions (no use of Lemma 1). Table in
`scripts/upper_bounds_table.md`, e.g.

  mu(200) ≤ 10, mu(500) ≤ 16, mu(1000) ≤ 22, mu(10^4) ≤ 59, mu(10^5) ≤ 152, mu(3·10^5) ≤ 234.

The ratio |A|/(N log N)^{1/3} rises from 0.98 (N=200) to 1.50 (N=3·10^5), so these
constructions are consistent with Ruzsa's (N log N)^{1/3} and **do not remove the log**.
My search is weak: the best local search I obtained with 9 elements at N = 183 leaves 2 values
of [183] uncovered and is 1-swap locally optimal, although a 9-element maximal set for N = 183
is known to exist (A382397). So none of these bounds should be read as sharp.

## What is and is not established

Established (proof): Lemmas 1 and 2 above; exhaustive verification of Lemma 1 for N ≤ 16.
Established (computation, certified): the exact mu(N) for N ≤ 88; the explicit maximal Sidon
sets and hence the bounds above.

**Not** established, and not claimed: any exact mu(N) for N > 88; any improvement of Ruzsa's
(N log N)^{1/3} or of the N^{1/3} lower bound; any statement about h(N) or about Erdős 30.
The data says only that at small N the trivial lower bound's shape is nearly attained
(mu(N) ≈ (3N)^{1/3} to within a factor 1.19 at N = 68..88) and that my constructions drift
above (N log N)^{1/3}.
