# CRT projections and exact finite-field lifts at modulus 319

## Outcome and evidence labels

No 16-mark Sidon set modulo 319 was found, and nothing here proves global
nonexistence.  The main new result is a deterministic construction of **two
new affine classes of 238/240 rulers**, both **7-rigid** by complete bounded-
Hamming enumeration.  `PROOF` below marks finite mathematical arguments;
`COMPUTATION` marks exhaustive programs.  The only `GUESS` is none: no failure
of these searches is extrapolated to a global theorem.

## 1. CRT projection bounds (PROOF, then COMPUTATION)

Let `A` be a 16-mark modular Sidon set and, for `q in {11,29}`, let `c_r` count
its marks in residue `r mod q`.  The 240 ordered pairs of distinct marks have
distinct nonzero differences modulo 319.  Reducing a difference modulo `q`
leaves `319/q` lifts in a nonzero class.  In class zero, removing the 16
diagonal pairs leaves only `319/q-1` nonzero lifts.  Consequently

```
sum_r c_r*c_(r+d) <= 319/q                  (d != 0),
sum_r c_r*(c_r-1) <= 319/q - 1.
```

In particular, modulo 29 the off-diagonal zero-class budget is 10: at most one
triple residue and at most five repeated pairs in the multiplicity histogram.

`crt_projection.py` enumerates every multiplicity histogram allowed by the
zero-class bound and uses CP-SAT to test all nonzero-class inequalities.
**COMPUTATION:** all 9 histogram types modulo 29 and all 42 modulo 11 are
feasible (`OPTIMAL`, no `UNKNOWN`), with explicit examples in `crt29.log` and
`crt11.log`.  Therefore these projection inequalities alone provide no
exclusion certificate.

## 2. Exact smaller-modulus lift test (PROOF)

Every Bose/Ruzsa base used below was first accepted by a direct ordered-
difference check, not merely by invoking the construction.  Let `B` be a
16-subset of `{0,...,M-1}`, Sidon modulo `M`, where `M<319`.  Its raw directed
differences lie in `[-M+1,M-1]`.  Two raw directed differences congruent
modulo 319 either are equal as integers (already impossible for distinct
ordered pairs) or are oppositely signed and differ by 319.  Thus, if `P` is
the set of 120 ordinary positive differences, then

```
B is Sidon modulo 319  iff  no p,q in P satisfy p+q=319.
```

Since `2M<638`, there are no further wrap cases.  This test was cross-checked
against direct directed-difference enumeration on random affine examples.
Every prospective zero-collision answer was also checked directly; none
occurred in these three finite families.

## 3. Bose-Chowla and Ruzsa affine searches (COMPUTATION)

`generate_bose.py` constructs GF(256) and GF(289), tries every non-subfield
`theta`, removes duplicate Bose-Chowla bases, and directly checks all 240 or
272 base differences.  `ruzsa_lift.py` checks the CRT formula
`a_t=t (mod p-1), a_t=theta^t (mod p)` by the same direct method (formula
checked against K. O'Bryant, *A Complete Annotated Bibliography of Work
Related to Sidon Sequences*, EJC 11 (2004), DS11, sec. 3.2).

For each base, every modular unit and translation was applied before taking
representatives in `[0,M-1]`; the modulus-288 search also tries every deleted
mark of each 17-mark base.

| family | M | bases | deletions | units | translations | exact candidates | best directed wrap score |
|---|---:|---:|---:|---:|---:|---:|---:|
| Bose q=16 | 255 | 15 | 1 | 128 | 255 | 489,600 | 4 (two bad sums) |
| Bose q=17, choose 16 | 288 | 16 | 17 | 96 | 288 | 7,520,256 | 2 (one bad sum) |
| Ruzsa p=17 | 272 | 8 | 1 | 128 | 272 | 278,528 | 4 (two bad sums) |

The directed wrap score counts both `p` and `q` in every bad sum `p+q=319`.
All candidates in the stated families were exhausted; none is Sidon modulo
319.  Reproducers and logs: `bose_lift.py`, `bose17_lift.cpp`,
`bose17_lift.log`, `ruzsa_lift.py`, `ruzsa_lift.log`.

## 4. Two new 238/240 affine classes (COMPUTATION; object facts also Lean)

All 8,000 modulus-288 representatives attaining the minimum score 2 were
retained.  A separate script verified every row has 240 directed differences
and exactly 238 distinct values.  Deduplication gives 250 exact sets, four
translation classes, and only **two full affine classes** over all 280 units
and 319 translations.  Logs: `bose17_near_all.log`,
`near_translation_classes.txt`, `near_affine_classes.txt`.

One convenient representative is

```
B = (0,13,53,78,79,94,99,102,111,113,141,163,170,208,214,245).
```

Its only doubled directed classes are

```
0-111 = 208-0 = 111,      0-208 = 111-0 = 208.
```

A representative of the second class is in `affine_class_2.txt`; its unique
undirected wrap collision is `113+206=319`.

Exhaustive canonicalization over all 89,320 unit/translation pairs proves
these two classes and the supplied `S` are pairwise affine-inequivalent
(`inequivalence.log`).  Their canonical representatives are respectively

```
S:  (0,1,2,8,32,44,48,73,131,141,150,205,216,239,267,306)
B:  (0,1,2,21,58,72,80,98,108,121,183,207,238,267,273,276)
A2: (0,1,2,8,12,45,50,121,136,150,167,237,246,262,265,297)
```

`NearObjects.lean` independently verifies the 16-mark/no-duplicate facts,
240 directed differences, and exactly 238 distinct directed values for `S`
and `B`, using `native_decide` with zero `sorry`.  It compiled successfully
with `lean NearObjects.lean`; `lean_check.log` is empty.

## 5. Complete Hamming-rigidities through radius 7

### DFS completeness (PROOF)

`replace_near.cpp` considers every removed `k`-subset `R`.  If the core
`B\R` already has a difference collision it can be discarded, since no
superset removes that collision.  Every possible added mark outside `B` is
kept only if it is individually compatible with the core; every addition in
a valid final ruler must pass this test.  Increasing-index DFS then
enumerates every combination of the survivors.  A candidate is rejected only
when one of its new directed differences collides with an old difference or
another difference incident to that candidate; such a collision persists in
every completion.  Hence exhaustion proves absence of **every exact-`k`
replacement**.  Running all `k<=7` proves absence at every Hamming distance
at most 7.

### First Bose class (`B`; `replace1.log` through `replace7.log`)

| k | removal sets | Sidon cores | filtered additions | DFS nodes | addition tests |
|---:|---:|---:|---:|---:|---:|
| 1 | 16 | 3 | 0 | 0 | 909 |
| 2 | 120 | 42 | 5 | 0 | 12,726 |
| 3 | 560 | 274 | 135 | 17 | 83,046 |
| 4 | 1,820 | 1,105 | 3,370 | 2,826 | 341,970 |
| 5 | 4,368 | 3,081 | 38,077 | 95,601 | 1,446,423 |
| 6 | 8,008 | 6,292 | 211,654 | 2,545,833 | 28,650,283 |
| 7 | 11,440 | 9,724 | 666,753 | 80,590,157 | 1,326,212,852 |

No solution was found at any radius.  The radius-7 run completed in 216.909
CPU-observed seconds.

### Second Bose class

`affine_rigidity_1_6.log` and `affine_class_2_k7.log` contain the complete
runs.  It too has no exact-`k` escape for any `k<=7`.  At radius 7 the totals
are 11,440 removal sets, 9,724 Sidon cores, 659,505 filtered additions,
78,286,983 DFS nodes, and 1,260,845,848 addition tests (252.639 seconds).
Affine invariance means these two representatives certify both entire Bose
affine classes.

### Cross-checks

`reference_replace.py` is a separate simple Python checker that rebuilds full
difference lists and uses `itertools.combinations`, not the C++ search state.
It independently confirmed both `S` and `B` through radius 4, including all
core and filter totals (`reference_new.log`, `reference_original.log`,
`cpp_original.log`).  This also reproduces the supplied object's established
3-rigidity.  A planted positive test at modulus 288 found a valid replacement
whose 240 directed differences were independently verified
(`planted_result.txt`).  An unpruned Python radius-5 check exceeded its 300s
limit and is not used as evidence; radius 5--7 claims rest on the C++
exhaustion and its completeness argument.

## Reproduction status

All source files and logs cited above are in this directory.  The principal
source hashes are in `checksums.sha256`.  No truth certificate is claimed for
radius 8 or higher, for arbitrary rulers outside the explicit finite-field
families, or for global nonexistence of a 16-mark Sidon set in `Z_319`.
