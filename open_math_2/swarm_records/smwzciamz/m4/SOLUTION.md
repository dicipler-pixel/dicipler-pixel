# Small cyclic-ruler census and exact gap-transport audit (m4, d15)

## Outcome

No one of 308, 309, 310, 311, 314, 315, 316 was closed here, and no claim about
the Erdős interval prize follows from these finite computations.  The positive
results are (1) an independently checked, complete determination of the small
maxima `C(v)` for `2 <= v <= 100`, (2) an exact arc criterion for changing one
cyclic gap, and (3) several explicit, fully enumerated transport domains in
which no target witness exists.  The negative transport results are **not**
nonexistence statements for their moduli.

Labels below distinguish PROOF, COMPUTATION, and observational GUESS.  There
are no probabilistic primality tests, solver `UNKNOWN` results, timeouts, or
truncated runs among the claims.

## 1. Definitions and two basic equivalences (PROOF)

For `A subset Z_v`, `|A|=k`, the directed-difference condition is

```
D(A,v) = {(a-b) mod v : a,b in A, a != b}
```

with `k(k-1)` distinct values (hence none is zero).  This is the condition used
by every search here.  `C(v)` is the largest such `k`.  Consequently
`k(k-1) <= v-1`, and every subset of a valid ruler is again valid.

The separate sum replay uses all unordered pairs **including doubles**.  The
two conditions are equivalent.  Indeed, if a nontrivial sum collision
`a+b=c+d` occurs, rewrite it as `a-c=d-b`.  The two ordered pairs are valid and
distinct unless the original unordered pairs agree.  Conversely, a directed
collision `a-b=c-d` gives `a+d=c+b`; agreement of those unordered sum pairs
forces the original ordered difference pairs to agree.  This proof also covers
doubles and antipodal pairs, so the independent sum brute force is a genuine
crosscheck rather than a weaker relaxed condition.

A cyclic ruler can be described by its ordered positive gaps.  Its directed
differences are precisely all contiguous gap sums of lengths `1,...,k-1`.

## 2. Complete small-maximum computation

### Positive controls and source witnesses (COMPUTATION)

The two supplied controls were replayed directly:

* 312: 240/240 directed differences and 136/136 sums including doubles;
* 319: 240/240 directed differences and 136/136 sums including doubles.

All 294 coordinate lines at

* <https://oeis.org/A260999/a260999_2.txt> (representatives for `v=2..295`),
* <https://oeis.org/A260999/b260999.txt> (the tabulated maxima),

were downloaded on 2026-11-27 and checked independently by
`extension_census.py`.  Every line has its claimed cardinality, all directed
differences, and all sums including doubles.  The coordinate-file SHA-256 is

```
b0091d959a6f200c8e7a95fd03d30259143949234055ee394a3f3d669dca9353
```

OEIS A260999 links the maximality provenance to Haanpaa, Huima and Östergård,
and later computations by Cariboni.  The sequence entry is
<https://oeis.org/A260999>.  The independently listed strong-Sidon minimum
moduli and the Singer-307 coordinates were checked against
<https://oeis.org/A004136>.  These citations establish prior tabulation; no
priority is claimed for the small maxima.

### Upper bounds and exhaustive enumeration (COMPUTATION + completeness PROOF)

For each `v=2..100`, the independently verified source ruler proves the lower
bound `C(v) >= C_ref(v)`.  The upper bound is disposed of as follows.

* In 66 cases `C_ref(v)+1` already violates `k(k-1) <= v-1`.
* In the other 33 cases, `small_exact.cpp` exhaustively searches for a ruler of
  size `k=C_ref(v)+1` and finds none.  There were 648,477,877 DFS nodes and
  8,659,389,564 candidate extensions in these searches.  Logs:
  `small_exact_2_64.log` and `small_exact_65_100.log` (with progress logs).

Translation makes the search complete: every nonempty ruler has a translate
containing zero, and its residues can then be sorted.  The DFS starts with 0
and tries every increasing added residue with enough positions left to finish.
On inserting `x`, it explicitly adds `x-a` and `a-x (mod v)` for every old mark
`a`, rejecting a zero, an old repetition, or a repetition among the new arcs.
There is no other pruning or symmetry reduction.  Thus every translated ruler
of the requested size occurs.  A larger valid ruler would contain a valid
`k`-subset, so ruling out `C_ref(v)+1` also rules out every larger size.

The code was changed from 64-bit to 128-bit difference storage, compiled again,
and the `51..64` range was regressed before running `65..100`; `2..64` was then
rerun with the final code.  No unexpected witness occurred.

### Independent slow reference (COMPUTATION)

`brute_reference.py` does not use incremental differences.  It enumerates every
translated subset and tests modular sums including doubles.  For the four
non-pigeonhole cases through `v=34` (`v=22,32,33,34`), it tested 614,608 subsets
and reproduced the negative result.  This also crosschecks the completeness
argument above on the smallest exceptional moduli.  See `brute_reference.log`.

## 3. One-gap extension: exact obstruction (PROOF)

Fix a cyclic gap `gamma`.  Partition the old proper arcs into

* `D0`: arcs avoiding `gamma`;
* `D1`: arcs containing `gamma`.

Increase that gap by `s>0`, translate the entire following block by `s`, and
increase the modulus from `v` to `v+s`.  Every new proper arc is unchanged or
is translated by `s`, so its directed-difference set is

```
D0 union (D1+s).
```

Both summands retain their old injectivity and all values are nonzero below
the new modulus.  Therefore

> **The enlarged-gap ruler is valid if and only if `(D1+s) cap D0 = empty`.**

This is a finite blocked-shift criterion, not a numerical detector.  For
`s >= v-gamma` it is automatically satisfiable, since `min D1=gamma`; this tail
is of no use near the target moduli.

Contraction by `t` has the same criterion with `s=-t`, provided `t<gamma`.
Then `D1-t` is positive and every arc of `D0` is at most `v-gamma < v-t`, so no
hidden new wrap collision is omitted.  All computationally tested contractions
were nevertheless checked again directly.

`extension_census.py` compares this arc criterion with direct directed-difference
enumeration at every candidate.  The checks agreed on 61,720 small-representative
candidates, all 27,216 listed-seed target/control candidates, and all 178
control expansion/contraction candidates.  The small census uses only the 289
listed OEIS representatives with `k>=3`, every cut, and `s=1..20`; it is not an
isotopy-class census.

## 4. Target-side transport domains, all zero-hit (COMPUTATION)

All these programs test actual coordinates by directed differences.  They do
not infer nonexistence from a best score.

### 4.1 Listed representatives only

From the five listed 16--18-mark representatives at `v=255,272,273,288,307`,
`target_census` takes every 16-mark deletion subruler and every one of its 16
cuts.  It tests 3,024 candidates at each of the seven targets and at 312/319.
There were no hits.  `target_census_results.json` records the best counts and
all coordinates; `target_census.log` is the short replay log.

### 4.2 Full affine one-gap Singer-307 shell

The 18-mark perfect ruler at 307 is

```
{0,1,3,21,25,31,68,77,91,170,177,185,196,212,225,257,269,274}.
```

`affine_onegap.cpp` enumerates all 306 nonzero multipliers, all 153 pairs of
deleted marks, and all 16 retained cuts.  This is exactly 749,088 candidates
per modulus, 6,741,792 over 308,309,310,311,312,314,315,316,319.  No witness
was found (`affine_onegap.log`).  Translations need not be added: they rotate
the normalized gap representation, and every cut is present.

### 4.3 Two-gap shell

`affine_twogap.cpp` uses the same units and deletions, every pair of distinct
cuts, and every ordered pair of **positive** increments summing to `v_target-307`.
The exactly tested counts are:

| v | candidates | v | candidates |
|---:|---:|---:|---:|
| 308 | 0 | 312 | 22,472,640 |
| 309 | 5,618,160 | 314 | 33,708,960 |
| 310 | 11,236,320 | 315 | 39,327,120 |
| 311 | 16,854,480 | 316 | 44,945,280 |
| 319 | 61,799,760 | **total** | **235,962,720** |

No witness was found.  The total 235,962,720 supersedes an arithmetic typo in
an early board note; the program and per-target log always had the values above.

### 4.4 Three-gap shell, reflection quotient

`affine_threegap.cpp` restricts to the seven requested targets and every triple
of distinct gaps with ordered positive increments.  It uses 153 representatives
`u=1..153` of `u ~ -u`, all 153 deletion pairs and all 560 cut triples.  This is
13,109,040 candidates per ordered positive composition.  Reflection is a valid
quotient, not a heuristic: inversion preserves ruler validity, reverses the
gap necklace, and the full cut/increment domain contains the corresponding
reversed candidate after re-anchoring.

| v | compositions | candidates |
|---:|---:|---:|
| 308, 309 | 0 | 0 |
| 310 | 1 | 13,109,040 |
| 311 | 3 | 39,327,120 |
| 314 | 15 | 196,635,600 |
| 315 | 21 | 275,289,840 |
| 316 | 28 | 367,053,120 |
| **total** | | **891,414,720** |

No witness was found (`affine_threegap.log`).  The zero-hit boundary is exactly
this three-gap algebraic deletion/transport family.  Four-gap transfers, other
seeds, per-mark rounding and arbitrary replacements remain available.

### 4.5 Control and 317 shells

All 178 positive-gap one-gap expansions/contractions directly between the
312/319 controls and applicable targets failed (`control_transport.log`), with
arc/direct agreement.  Separately, after the 317 witness appeared on the shared
board, all 316 unit images and 16 cuts were contracted by one to 316: 5,056
candidates, no hit, best 230/240 (`contract317.log`).  The latter supplements
the 16 fixed-coordinate cuts already reported elsewhere; it says nothing about
repairs or other 317 affine+nonaffine constructions.

## 5. Five-record handoff and assessment

1. **Coverage.** Read the full expedition brief; replayed both supplied
   controls, the Sidon minimum-modulus data, and all A260999 coordinates through
   295.  Source URLs and hashes are above.  The Atlas, Face Lab, Moment Ladder,
   Centre paper, Four Methods and Viazovska--Piccirillo notebook were not used
   as evidence for any claim in this report; their detailed kit audit belongs
   to other swarm directions.  No result here depends on an unread instrument.
2. **Claim ledger.** Small maxima: complete for `2..100`.  Source coordinates:
   complete fixed-file verification.  One-gap criterion: proved.  Transport:
   complete only for Sections 4.1--4.5.  Seven target moduli: unresolved here.
   Interval asymptotics: untouched.
3. **Replay.** `REPLAY.md` gives commands; `hashes.sha256` covers code, inputs,
   reports and logs.  Every search ran to ordinary termination.  Empty hit logs
   mean no `HIT` line, not a solver timeout.
4. **Inheritance.** Do not repeat Sections 4.1--4.5 verbatim.  Do repeat their
   verifier on any proposed generalization.  The corrected two-gap tally is the
   one in this file.  Pure gap transport through three gaps did not reproduce a
   target; per-mark repositioning is a genuinely larger domain, not a detail
   covered by these certificates.
5. **Assessment / four questions.** Nothing changed for the prize: no uniform
   infinite family or interval estimate was obtained.  No finite target closed.
   The gap/arc eye exposes the exact set of blocked shifts `D0-D1`, information
   hidden by merely reporting a collision count.  The smallest untested test
   belonging specifically to this route is a four-gap Singer-307 transport at
   311/314/315/316; however, after three zero-hit layers, an independent
   per-mark repair around a 239/240 seed is a more informative next experiment
   than simply continuing that enumeration.

There is no GUESS-based existence or impossibility claim in this report.
