# Exact-search report for the band 307..342

## Outcome (computation, not an UNSAT claim)

There are independently verified 16-mark modular Golomb rulers at the 26 moduli

```
313, 317, 318, 320, 321, 322, 323, 324, 325, 326, 327, 328, 329,
330, 331, 332, 333, 334, 335, 336, 337, 338, 339, 340, 341, 342.
```

`witnesses26.json` lists the sets and `python3 verify_swarm_witnesses.py`
recomputes all 240 directed differences for each. Its last lines are

```
VERIFIED_MODULI=26/35
MISSING=308,309,310,311,312,314,315,316,319
```

Consequently **C(v) >= 16 = B(v)-2** and delta(v) <= 2 at these 26
values. This is a lower bound on C, not a claim that C is exactly 16.
At v=307 the given Singer difference set gives C(307)=18, delta=0.
Every value of B on 307..342 is 18 (`normalization_check.py`).

The nine values 308,309,310,311,312,314,315,316,319 remain undecided.
The least unresolved value is 308. The searches below give no proof that
C(308)<=15, and no deficit-3 example is asserted.

My independent exact-DFS runs also produced these two (already covered)
witnesses and checked them directly:

```
v=331: 0 1 5 7 15 18 27 64 105 136 155 187 216 239 263 293
v=337: 0 1 3 7 12 20 30 63 141 188 222 237 258 272 296 312
```

Both verification files report `directed_total=240
directed_distinct=240 collisions={}`.

## A complete unit-difference normalization at all nine holes

A 16-mark ruler has 240 distinct nonzero directed differences. If no pair
had a unit difference, all 240 would belong to the set of nonunit nonzero
residues, of size v-1-phi(v). The actual values, computed by
`normalization_check.py`, are

```
v                         308 309 310 311 312 314 315 316 319
v-1-phi(v)                187 104 189   0 215 157 170 159  38
```

All are below 240. Every 16-ruler at those moduli has a difference d with
gcd(d,v)=1. Translating its first mark to zero and multiplying the whole
set by d^{-1} gives an equivalent ruler containing {0,1}; no cases are
lost by this normalization. The affine image is then sorted in 0..v-1.
Reflection x -> 1-x (mod v) preserves {0,1} and permits the canonical
constraint a[2]+a[15] <= v+1. At even v an antipodal pair is forbidden:
its two ordered directions have the same difference v/2.

## Exact enumeration and its two rigorous prunes

For odd v, a set is a modular ruler iff its unordered pairs have distinct
circular distances min(|a-b|,v-|a-b|). For even v the same holds after
excluding antipodal pairs. The DFS enumerates sorted normalized sets,
adding a mark only if all its new distances are unused. Every candidate
therefore occurs in exactly one ascending branch.

Two additional prunes preserve completeness:

1. **Gap sums.** At partial depth r<16 with last mark L, put T=v-L and
   t=16-r+1. The t remaining cyclic gaps sum to T. Their circular
   distances are distinct and currently unused. A distance d can
   contribute d, or v-d when v-d<=T. If fewer than t distances are
   available, or T is outside the sum of the t smallest and t largest
   available representatives, reject. At depth 16 this test is skipped,
   because the closing gap is already included.
2. **Affine prefix canonicity.** For every unit-difference ordered pair
   of the partial set, map that pair to (0,1), sort the image, and reject
   if it is lexicographically smaller. Choose an affine-lex-minimal full
   ruler. If one of its prefixes had a smaller image under f, applying f
   to the full ruler gives a ruler whose sorted entries up to that prefix
   are coordinatewise no larger and somewhere strictly smaller: adding
   elements to a set can only lower its order statistics. This contradicts
   canonicality of the full ruler. Every prefix of a canonical complete
   ruler survives the tests.

This is the Gordon/Haanpaa affine-canonicity approach (D. M. Gordon,
arXiv:2408.16721v3, section III), with the unit-pair implementation and
the gap test checked in `exact_unit.cpp`.

## Exact commands and outputs

Build and run the strongest search at the least unresolved value:

```
g++ -O3 -std=c++17 -fopenmp -o exact_unit exact_unit.cpp
./exact_unit 308 16 2700 p308_exact.txt 4 > p308_exact.log 2>&1
```

Final output in `p308_exact.log`:

```
DFS_DONE v=308 k=16 normalized_0_1=1 reflection=lex threads=4 nodes=5728349370 canonical_prunes=2669650921 solutions=0 exhaustive_no_solution=0 timed_out=1 seconds=2700.06
```

Thus this was **not an exhaustive UNSAT result**. Other timed-out runs
include prime 311 (`p311_pruned.log`, 1101134423 nodes and no solution),
and CP-SAT (`p311_cp_small.log`, `CP_STATUS=UNKNOWN`, 207089 conflicts).
An earlier 3600-second process was killed by the tool cap and produced no
result. None of these no-hit searches is used as evidence of nonexistence.

To test the gap-prune implementation on a known positive case:

```
./exact_unit 337 16 30 p337_unit.txt 1
```

The canonical implementation was also regression-tested against
`p337_parallel_1t.log` (unpruned witness), `p337_pruned_fixed.log` (fixed
safe gap prune), and `debug_gap.cpp`. The final exact-unit run at 337 used
only 30 seconds and did not finish; the earlier fixed prune reproduced the
337 witness in 14,013,511 nodes versus 25,679,134 unpruned nodes.

## Remaining gap

A new verified 16-set at any of the nine holes, or a completed run with
`exhaustive_no_solution=1` (with the normalization proof above), would
settle that value. At present the certified result is 26/35 of 308..342;
all nine holes remain open and no counterexample to C(v)>=B(v)-2 is proved.
