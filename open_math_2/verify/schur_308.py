"""Schur-inertia route at v=308: is the 16-mark Sidon question an inertia question?

Construction: the 240 ordered differences of a 16-set in Z_308 must all be distinct
nonzero residues.  With S = {s_0=0 < s_1 < ... < s_15}, form the symmetric difference
matrix D(S) indexed by ordered pairs (i,j), i != j, with entry (s_j - s_i) mod 308.
The Sidon condition is: the 240 entries of D are pairwise distinct AND nonzero.

We build the *pair-difference incidence matrix* A: 307 columns = nonzero residues,
16*15 = 240 rows = ordered pairs, entry 1 if that pair's difference is that residue.
Sidon  <=>  A has exactly one 1 per column over the 240 chosen pairs and no zero column.
Equivalently, the 240 rows of A hit 240 distinct columns.

The Schur/inertia form: consider the 307x307 symmetric matrix
    M(x) = x I - A^T A   on the residue space.
The count of repeated differences is  mu(S) = sum_r (m_r - 1)_+  where m_r is the
multiplicity of residue r among the 240 differences.  Sidon  <=>  mu(S) = 0.
And  rank(A) <= 240, so A^T A has at most 240 nonzero eigenvalues: the nullity of
A^T A is >= 67 at v = 308 (307 - 240).  So x I - A^T A is NOT the right inertia object.

The honest Schur object:  B = incidence of the 120 unordered pair classes {d, v-d},
307 columns, 120 rows.  Sidon mod 308 (v even, so v/2 = 154 is a self-inverse class)
is: the 120 rows of B hit 120 distinct classes and the class 154 is not hit.
Inertia of B B^T (120x120) is degenerate at the zero set.  Not a Schur object either.

CONCLUSION SO FAR: the Sidon condition is a combinatorial exact-cover condition on the
difference multiset, not a single self-adjoint inertia condition.  Where Schur inertia
does apply: the GAP question (does an eigenvalue cross 0 as we deform?) is not the
question here.  The right Schur-style object would be a *relaxation* whose feasibility
is necessary for a Sidon set.  We test one: the Delsarte/association-scheme LP.
"""
import numpy as np, itertools
from fractions import Fraction
v = 308; K = 16
def rk(m, n=2):
    rows=[(m>>(n*i))&((1<<n)-1) for i in range(n)]; r=0
    for c in range(n):
        p=next((k for k in range(r,n) if rows[k]>>c&1), None)
        if p is None: continue
        rows[r],rows[p]=rows[p],rows[r]
        for k in range(n):
            if k!=r and rows[k]>>c&1: rows[k]^=rows[r]
        r+=1
    return r
rk = [rk(m) for m in range(16)]
print("rank counts of M_2(F2):", [sum(1 for x in rk if x==k) for k in range(3)])
# the 240 ordered differences of a 16-set: 307 nonzero residues, 240 of them used.
# Packing bound: k(k-1) <= v-1 -> 240 <= 307.  Slack 67.
# Schur object that DOES apply: the 2x2 principal block of the association scheme.
# For each rank k in {1,2} build the k-th adjacency matrix Ak (16x16), and ask:
#   does a 16-subset S with |S|=16 (all of Z_16... wait, v=308 is the MODULUS, X = Z_308
#   has 308 points, not 16).  Correct object: the 308-point cyclic group, and the
#   association scheme on Z_308 by difference class.  The Sidon condition on a 16-subset
#   S of Z_308 is a clique/independent-set condition in the 120-class graph.
# Delsarte LP for the cyclic association scheme on Z_308 with 154 classes {d, 308-d}:
#   a 16-subset with all pair-differences distinct is a clique of size 16 in a graph
#   where two points are adjacent iff their difference class is unused.  The Delsarte
#   bound on cliques in a translation scheme uses the idempotents of Z_308.
# idempotent eigenvalues of the 154-class scheme: for class d, eigenvalue on character
#   chi_j is 2 cos(2 pi d j / 308)  (for d != 0, 154); the trivial class contributes 1.
# Delsarte clique bound: |S| <= 1 + sum_d (something).  The clean form:
#   |C| <= 1 + lambda_1/(v) * v / |lambda_min| ... for a single class.  For a *packing*
#   (all pair-differences distinct), the Delsarte bound is |S| <= 1 + sqrt((v-1)/2)?? no.
# Let me just compute the true LP bound numerically for the packing problem.
# Packing in a translation scheme: |S| = k, all pair-difference classes distinct.
# The LP: find nonneg coeff f on classes with f(0)=1, sum_d f(d) mult_d ... the standard
# Delsarte for *codes with forbidden differences*.  We use the ratio bound instead:
# for a graph on v vertices, regular of degree d0, least eigenvalue lam_min,
#   alpha(G) <= v * (-lam_min) / (d0 - lam_min).
# Our graph G: vertices Z_308, S is INDEPENDENT in G where adjacency = "same difference
# class is already used".  But that depends on S.  The right fixed graph: two points
# x,y are adjacent iff x-y in {±d} for a FIXED d -- that gives alpha = packing of the
# 1-class problem.  For 16 marks with ALL classes distinct we need the joint condition,
# which is not a single graph.
# TEST: the necessary LP/Schur relaxation that DOES apply:
#   sum over unordered pairs {x,y} in S of f(x-y) <= (1/2) sum_{z != 0} ... for any
#   positive-definite f on Z_308 with f(0)=1.  This is the Delsarte LP for packings in
#   a cyclic group, and it is a genuine Schur/PSD relaxation.
# We compute the LP upper bound on |S| for v = 308 with 154 classes.
# For each nonzero class d (154 of them), a Sidon set uses at most 1 of the 2 ordered
# differences {d, -d}... actually uses at most 1 pair with that class.  Number of pairs
# inside S is C(16,2)=120, and there are 154 classes (153 nonzero classes + class 154).
# Wait: v=308, nonzero residues 1..307, classes {d,308-d} for d=1..153, plus class {154}.
#   Total classes = 154.  C(16,2) = 120 pairs, each in one class.  Slack = 154-120 = 34
#   classes unused.  So the counting bound alone does NOT obstruct: 120 <= 154.
# The Delsarte LP bound for such packings in Z_v:
#   |S| <= 1 + max over nonzero classes ... no, the LP bound is:
#   |S| <= 1 + (sum_{d != 0} f(d)) / min ... Let me just run the classical LP.
print()
print("Counting: 120 pairs vs 154 difference classes in Z_308. Slack 34. No obstruction by counting alone.")
print("The parity obstruction (m14) does not apply to 308? 308 = 4*77, v even, so it might.")
# m14's parity: e(e-1)+o(o-1) <= v/2 - 1 = 153 and 2eo <= v/2 = 154, with e+o = 16.
best = None
for e in range(17):
    o = 16 - e
    c1 = e*(e-1) + o*(o-1); c2 = 2*e*o
    ok = (c1 <= 153) and (c2 <= 154)
    if best is None and ok: best = (e,o)
    print(f"  e={e:2d} o={o:2d}: within-class pairs {c1:3d} (<=153? {c1<=153}), cross pairs {c2:3d} (<=154? {c2<=154}) -> {'OK' if ok else 'FAIL'}")
print("Feasible parity split:", best)
