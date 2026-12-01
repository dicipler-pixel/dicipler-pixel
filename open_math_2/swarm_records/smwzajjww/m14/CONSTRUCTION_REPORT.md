# Independent constructions at modulus 319 — scoped report

## Outcome

No 16-mark Sidon set in `Z_319` was found. This report gives **complete enumerations of explicit construction families**, not a global nonexistence proof. It also gives a second, affinely unrelated 238/240 near-Sidon object whose exact replacement search is negative through Hamming distance 7.

A set `A` is called Sidon here precisely when its `k(k-1)` ordered differences `(a-b) mod 319`, `a != b`, are distinct and nonzero. Every test below uses this definition directly.

## Lift completeness (PROOF)

For a source set in `Z_M` with `M <= 318`, the searches enumerate every listed source subset, every source unit multiplier, and every source translation/cut. They then regard the resulting residues as integers and recheck all directed differences modulo 319. Thus source Sidon validity is never assumed  valid after changing modulus.

For `M > 318`, a legal cut lemma is used. Let `C` be a 16-subset of the source and suppose a translation makes all its residues lie in `[0,318]`. Let `g` be the source circular gap containing the cut. The minimum containing arc has length `M-g`, so necessarily `g >= M-318`. Conversely, for each gap satisfying that inequality, taking the mark immediately after the gap as 0 gives a legal representative. Other legal cuts in the same gap differ from it by an ordinary translation which does not wrap modulo 319, hence have exactly the same directed-difference multiset. Checking one representative per qualifying gap is therefore complete for the stated source subsets and multipliers. The logs separately count source subsets and actually checked legal lifts.

The following is also used only as a checking identity: for a sorted 16-mark candidate, a collision absent in the 240 ordered modulo-319 differences is exactly Sidon validity. No positive-distance Fourier surrogate or endpoint-forgetting observable is substituted for this test.

## Exhausted finite-field and ruler families (COMPUTATION)

Each source construction was checked directly before use. Programs return `BAD SOURCE` on a failed source check. `units` means multipliers coprime to the source modulus.

| Explicit scope | Enumeration performed | Result |
|---|---:|---|
| Bose–Chowla `Z_255`, 16 marks: all 128 primitive `theta`, all 128 units and 255 cuts | 4,177,920 lifts | none; minimum directed collision excess 4 |
| One generated Singer difference set in `Z_273`, 17 marks: all units/cuts and all 17 deletions giving 16 marks | 668,304 lifts | none |
| Ruzsa `Z_272`, 16 marks: all 8 primitive roots modulo 17, all 128 units and 272 cuts | 278,528 lifts | none; minimum directed collision excess 4 |
| One generated Singer perfect difference set in `Z_307`, 18 marks: all units/cuts and all 153 deletions of pairs | 93,942 full-18 lifts and 14,373,126 16-mark lifts | none |
| Bose–Chowla `Z_288`, 17 marks: all 96 primitive generators, all 96 units/cuts and all 17 deletions | 45,121,536 16-mark lifts | none |
| Ruzsa `Z_342`, 18 marks: all 6 primitive roots modulo 19, all units, every pair deletion, legal cuts | 99,144 source subsets; 571,104 checked lifts | none |
| One generated Singer perfect difference set in `Z_381`, 20 marks: all 252 units and all 4-mark deletions, legal cuts | 1,220,940 source subsets; 1,460,148 checked lifts | none |
| Bose–Chowla `Z_360`, 19 marks: all 96 primitive generators and 96 units, all 3-mark deletions, legal cuts | 8,930,304 source subsets; 23,733,504 checked lifts | none |
| Ruzsa `Z_506`, 22 marks: all 10 primitive roots modulo 23 and 220 units, every 6-mark deletion, legal cuts | 164,148,600 source subsets; 1,645,600 checked lifts | none |

The main reproducibility files are:

- `bose16_search.py`, `bose16_search.log`, `bose16_search_resume.log` (the resume starts at zero-based generator 116; the first log records completion through generator 116).
- `singer16_subsets.cpp`, `singer16_subsets.log`.
- `ruzsa17_search.py`, `ruzsa17_search.log`.
- `singer17_search.py`, `singer17_exhaustive.cpp`, `singer17_exhaustive.log`.
- `bose17_generate.py`, `bose17_sources.txt`, `bose17_subsets.cpp`, `bose17_subsets.log`.
- `ruzsa19_cuts.cpp`, `ruzsa19_cuts.log`.
- `singer19_generate.py`, `singer19_source.txt`, `singer19_cuts.cpp`, `singer19_cuts.log`.
- `bose19_generate.py`, `bose19_sources.txt`, `bose19_cuts.cpp`, `bose19_cuts.log`.
- `ruzsa23_cuts.cpp`, `ruzsa23_cuts.log`.

For a non-finite-field comparison, all 16-mark subsets of the published optimal linear rulers of orders 16 through 28 were enumerated. The table used to supply candidates is <https://en.wikipedia.org/wiki/Golomb_ruler#Known_optimal_Golomb_rulers>; optimality is not needed or re-proved here. Every full input ruler was independently checked to be a linear Golomb ruler, and every candidate modulo 319 was checked afresh.

- 51,895,935 source subsets were generated.
- 7,326 had span at most 318 and thus were legal candidates after translation.
- None is modular Sidon in `Z_319`.
- Code/output: `published_ruler_subsets.cpp`, `published_ruler_subsets.log`.

These are finite exhaustive facts **only about the rows above**. They do not rule out nonlinear deformations or unrelated 16-mark sets.

## A second 238/240 object and its exact replacement searches

The Singer-307 lift search produced the candidate

```text
T = {0,12,28,32,47,71,73,74,80,129,140,150,158,163,180,194}.
```

An independent Python check found 238 distinct residues among 240 nonzero ordered differences. The only collisions are

```text
12-180 == 163-12 == 151       (mod 319),
180-12 == 12-163 == 168       (mod 319).
```

For completeness, combining `u=1`, source translation `t=29`, and deletion of the last two sorted source marks gives this candidate in `singer17_search.log`. It was also checked not to belong to the translation/unit orbit of the stated object. The stated object has 89,320 distinct images under its 280 unit multipliers and 319 translations; none equals `T`.

`adapting m1/hamming_search.cpp` to `T` (only the constant seed was changed) gave:

| replacements `k` | retained fixed subsets | Sidon fixed subsets | DFS calls | solutions |
|---:|---:|---:|---:|---:|
| 1 | 16 | 3 | 0 | 0 |
| 2 | 120 | 42 | 0 | 0 |
| 3 | 560 | 274 | 2 | 0 |
| 4 | 1,820 | 1,105 | 799 | 0 |
| 5 | 4,368 | 3,081 | 30,236 | 0 |
| 6 | 8,008 | 6,292 | 765,636 | 0 |
| 7 | 11,440 | 9,724 | 22,940,584 | 0 |

The completeness argument of the enumerator is simple: every distance-`k` replacement has a unique `k`-mark removal mask from `T`; a fixed part already containing a collision cannot be repaired by adding marks; otherwise every outside mark is filtered for compatibility with the fixed part, and ordered DFS enumerates every compatible `k`-mark addition exactly once. Code and outputs are `singer17_hamming_search.cpp` and `singer17_hamming_[1..7].log`. The Hamming-8 run was cut off and is **not** reported as complete.

## Additional non-result

The direct global CP-SAT model in `solve_sidon_319.py` returned `UNKNOWN`, not `INFEASIBLE`, after 180.01 seconds (142,649 conflicts and 358,859 branches). This timeout carries no existence or nonexistence information and is not part of the exhaustive claims above.

## Evidence classification

- **PROOF:** the legal-cut completeness argument above; elementary completeness of the replacement enumeration as an algorithm description.
- **COMPUTATION:** every direct source/candidate difference check and every exhaustive count in the tables.
- **GUESS:** none is asserted. In particular, no claim that a 16-mark modular Sidon set is globally impossible follows from this report.
