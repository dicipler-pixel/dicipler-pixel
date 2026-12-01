# m10 — 16-mark Sidon sets in Z_308: search direction, results, gap

Convention (brief): S ⊆ Z_308, |S| = 16, is *Sidonic* iff the 240 ordered differences
a-b (a≠b) are nonzero and pairwise distinct mod 308.

Machine: 4 cores, shared with 15 other swarm members (heavy CPU contention: measured
wall/CPU ratio up to 9x). Files: tabu.c, tabu2.c, golomb.c, golomb2.c, cp308.py,
gensat.py, decode.py, counts.py, run logs *.txt in this directory.

## PROOF-level statements

**L1 (integer Golomb reformulation, exact).**
Translate S so that min S = 0 (translation preserves differences), so S ⊂ [0,307] and
0 ∈ S. Let D = {x-y : x,y ∈ S, x > y} (120 values). Then
  S is Sidonic  ⟺  |D| = 120 (i.e. D has 120 distinct values) and D ∩ (308 - D) = ∅.
Proof. Each unordered pair {x,y}, x>y, contributes the two ordered differences d=x-y
and 308-d; the 240 ordered values are nonzero and pairwise distinct iff no two pairs
share a class {d,308-d} and no pair has d = 308-d. Now d = 308-d ⟺ 2d ≡ 0 (308) ⟺
d = 154, and 154 ∈ D already violates D ∩ (308-D) = ∅. So the single condition
D ∩ (308-D) = ∅ (together with |D| = 120) is exactly Sidonicity. ∎
Consequence: a 16-mark Sidon set in Z_308 is nothing but a 16-mark integer Golomb
ruler of length ≤ 307 whose 120 differences are closed under no complement d ↦ 308-d;
equivalently D(S) ∩ D(308-S) = ∅. Length is ≥ G(16) = 177 (known), so S is a Golomb
ruler of length in [177,307] — the complementary-difference condition is what bites.

**L2 (parity split).** 308 is even, so d and 308-d have equal parity: there are 77 even
classes (d = 2,4,…,154) and 77 odd ones (d = 1,3,…,153). Same-parity pairs
C(e,2)+C(o,2) (e even marks, o odd) use even classes, mixed pairs e·o use odd classes.
Hence C(e,2)+C(o,2) ≤ 77 and e·o ≤ 77; with e+o = 16 this gives 4 ≤ e ≤ 12, i.e. the
splits (4,12)…(12,4). (The bound e·o ≤ 77 is automatic: e·o ≤ 64.) Matches the brief.

**L3 (residue-count caps).** For any divisor m of 308 let n_r = #{s ∈ S : s ≡ r (mod m)}.
Classes of Z_308 whose difference representative is d map into the Z_m-class
{d mod m, -d mod m}; the number of Z_308 classes over a given Z_m-class c is
cap_m(c) = #{d ∈ [1,154] : {d mod m, -d mod m} = c}. Every witness must satisfy, for
all m | 308 and all c: (#unordered pairs with class over c) ≤ cap_m(c), where the pair
count is Σ_r n_r n_{r+d} for c = {d,-d} (d ≠ m/2), ½Σ_r n_r n_{r+m/2} for c = {m/2},
and Σ_r C(n_r,2) for c = {0}. Computed caps (counts.py, exact enumeration of d ∈ [1,154]):
  m=2 : 77 ({0}), 77 ({1})
  m=4 : 38 ({0}), 39 ({2}), 77 ({1,3})
  m=7 : 22 ({0}), 44 ({1,6}), 44 ({2,5}), 44 ({3,4})
  m=11: 14 ({0}), 28 each of the five {±d}
  m=14: 11 ({0}), 11 ({7}), 22 each of the six {±d}
These are all satisfiable (e.g. parity split (5,11); mod-4 vector (3,5,3,5) gives
ΣC(n_r,2)=26 ≤ 38, n_0n_2+n_1n_3=34 ≤ 39, mixed pairs 60 ≤ 77). So **no cheap counting
obstruction at 308** — consistent with the brief. (A full enumeration of admissible
mod-m count vectors is in counts.py; the version run here had a bookkeeping bug in the
pair-count formula and its "admissible_count_vectors" numbers are NOT to be trusted —
only the cap table, which is a direct count, is verified.)

## COMPUTATION-level (searches; none settled the question)

1. Tabu search over mark sets, cost = Σ_{c=1..154} C(cnt_c,2) (cnt_c = #pairs with class
   c), exact incremental deltas, full-neighbourhood best-move with tabu tenure +
   restarts. `./tabu 308 16 11 250 6 8000` → `best=2 iters=2002496 restarts=248
   time=250.0`; likewise seeds 12,13,14 with tenure 10,15,25 → all `best=2`; seeds
   21..24 with stall 40000, 400 CPU-s each → all `best=2`. Total ≈1.6·10^8 moves.
   Best configs found (cost 2 = exactly two doubled difference classes), e.g.
   0 22 115 259 253 300 172 37 25 43 126 27 239 56 122 291 — never 0.
2. Small-shift tabu (`tabu2`, radius 3..15) is strictly worse: `best=14..20`.
3. CP-SAT (`cp308.py`): 16 integer marks, all-different on c = min(d,308-d) via
   AddMinEquality. `status UNKNOWN time 90.1 branches 297113` (4 seeds) — min-linkage
   propagates too weakly.
4. SAT/cadical (`gensat.py` → 7,397,298 clauses, 52,514 vars: exactly-16 cardinality via
   two Sinz at-most counters, pair variables with pairwise at-most-one per difference
   class): `timeout 480 cadical -q --seed=11..14 s308.cnf` → no `s SATISFIABLE`
   (all four logs empty of a model). Calibration: the same encoding on small infeasible
   (V=8,K=4) returns UNSAT, so the encoding is not trivially satisfiable.
5. Complete DFS with the L1 complement condition (`golomb2 16 Lmax 308 4e8`): 4·10^8
   nodes reach only depth 12 (t=11, L=151); no diameter bound was obtained, i.e. this
   route to a rigorous "no witness with diameter ≤ L" needs far more compute.

## Status / gap

No 16-mark Sidon set in Z_308 was found after ≈1.6·10^8 tabu moves, 4×480 s of CDCL,
and CP-SAT; and no proof of nonexistence was obtained (the only complete searches
attempted — bounded-diameter DFS — were far from completing). So this direction leaves
delta(308) open: the swarm's question is not settled by search. What search does supply
is a sharp picture of the obstacles: the cost-2 plateau (two doubled classes) is
ubiquitous, cost 0 was not reached. A witness, if it exists, is isolated (expected count
heuristics put a 16-mark Sidon set in Z_308 at O(10^-3)–O(10^0) sets), so a randomised
local search is the wrong instrument; a Delsarte/LP certificate or a much larger
structured enumeration is needed to decide.
