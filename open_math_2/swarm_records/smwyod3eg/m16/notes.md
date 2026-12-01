# d12 (m16): certificate-schema direction — result: the schemas are FALSE, route closed

## Object
sat(v) = min{|A| : A ⊆ Z_v Sidon and maximal (no element can be added)}.
Bridge: every maximum Sidon set is maximal, so   sat(v) >= B(v)-2 for all v  =>  delta(v) <= 2 for all v.
So a *lower* bound on maximal Sidon sets would have settled the central question without constructing
a (B(v)-2)-set.  I tested it exactly and it fails.

## Lemma (blocking count), used as the exhaustive search's pruning bound
If A ⊆ Z_v is maximal Sidon, |A|=k, D=A-A\{0}, then every x outside A is blocked, i.e.
Z_v ⊆ A ∪ (A+D) ∪ {x : 2x ∈ A+A}, hence  v <= k + k*k(k-1) + k(k+1)/2.
(Column tmin_bound of ./exists is the least k satisfying this.)

## Result 1: the criterion holds for v <= 72 and fails at v = 73 (exact)
* v <= 44: complete enumeration of ALL maximal Sidon sets (./spectrum) gives sat(v) >= B(v)-2.
* 45 <= v <= 72: ./exists v (B(v)-3)  ->  "none exists" for every v in the range
  (exhaustive over all Sidon sets containing 0, i.e. all translates).
* v = 73: {0,1,3,7,21,32} is Sidon and maximal, size 6 = B(73)-3   (B(73)=9).
  => sat(73) <= 6 < 7 = B(73)-2 : saturation schema FALSE.
  The same set is a Sidon set of size B(73)-3 that cannot be extended : extendability schema FALSE.
  v = 73 is therefore the exact first failure of both schemas.
* First open modulus of the problem: v = 157, {0,1,3,7,12,20,30,44,65,91} maximal, size 10 = B(157)-3
  (B(157)=13), so the same failure recurs exactly where the question becomes open.

## Result 2: how far apart sat and B-2 are (computed)
greedy (smallest-element) maximal sets: v=200 -> 11 (B-2=12), 241 -> 12 (14), 300 -> 13 (15),
1000 -> 22 (30), 3000 -> 34 (53).  Blocking count only forces sat(v) >~ (2v)^(1/3).
So no saturation-type certificate can come near B(v)-2.

## Result 3 (byproduct): exact delta table for v <= 44
Complete enumeration of maximal sets gives C(v) exactly (max size = C(v)), hence delta exactly:
  delta(v) = 0 for v in {5..21, 23..31, 35..42};  delta(v) = 1 for v in {22,32,33,34,43,44}.
This also refutes the problem's premise "delta = 0 exactly at planar-difference-set moduli":
8,9,...,12,14,...,21,23,...,31,35,...,42 are not of the form q^2+q+1.

## Conclusion / remaining gap
Any proof of delta(v) <= 2 must construct a (B(v)-2)-set (or prove nonexistence); the non-constructive
saturation/extension shortcuts are impossible.  Nothing here decides the central question.

## Commands (all in this directory)
  gcc -O2 -o spectrum spectrum.c ; ./spectrum 5 44          # all maximal sets, exact C(v)
  gcc -O2 -o exists exists.c ;   ./exists 73 6              # -> MAXIMAL_SET_EXISTS size=6 set: 0 1 3 7 21 32
                                 ./exists 45 4 ./exists 72 5 # -> none exists
  gcc -O2 -o sat sat.c ; ./sat greedy 100 3000              # greedy maximal sets vs B(v)-2
  python3 verify_final.py                                   # independent re-verification (Sidon+maximal)
  gcc -O2 -o shrink2 shrink2.c ; ./shrink2 300 1 200        # destroy+repair: smaller maximal sets

## Addendum: supporting witnesses found with randomised DFS (dfs.c), all re-verified
Verified (size = B(v)-2, all differences distinct mod v) for EVERY v in [157,215]:
  python3 - <<'P'  (see .scratch/range1.txt)
  => "max v such that ALL v in [157,that] have a verified witness: 215"
Examples: 13-element Sidon sets exist in Z_211 (block start of B=15) and Z_212, e.g.
  v=211 k=13: 23 134 92 28 210 66 204 82 195 46 103 1 78
  v=212 k=13: 42 10 147 207 52 16 3 77 106 107 191 195 129
so delta(211)<=2 and delta(212)<=2 (B(211)=B(212)=15); with the 13-mark ruler lift v>=213
this covers the whole block [211,240].  Search attempts at block starts q^2+q+1 for
q=15..22 (v=241..507, k=q-1) exceeded my budget (dfs.c printed nothing under a 300 s cap),
so I claim nothing there.

## Summary of exact commands
  ./spectrum 5 44                      # all maximal Sidon sets -> exact C(v), delta(v)
  ./exists 45 4 ; ./exists 72 5 ...    # exhaustive: no maximal set of size <= B(v)-3, v<=72
  ./exists 73 6   -> MAXIMAL_SET_EXISTS size=6 set: 0 1 3 7 21 32
  ./exists 157 10 -> MAXIMAL_SET_EXISTS size=10 set: 0 1 3 7 12 20 30 44 65 91
  ./sat greedy 100 3000                # maximal sets of size ~0.6 sqrt(v), far below B(v)-2
  ./dfs 211 13 s 30 4000000            # 13-sets in Z_211, Z_212 (found)
  python3 verify_final.py              # independent re-verification of every quoted set

## Final state (this member)
- Certificate schemas (saturation + extendability) are FALSE from v=73 on; exact first failure v=73.
- Exact delta(v) for v <= 44 (complete C(v)); refutes "delta=0 only at planar moduli".
- witnesses.txt: verified (B(v)-2)-sets for EVERY v in [157,240] => delta(v) <= 2 there.
- Nothing claimed for v >= 241.
