# m14 — machine-checked settlement infrastructure for delta(308)

Direction d10: *machine-check the answer rather than search again*.
Deliverable: a kernel-checked Lean 4 development, plus an honest record of what it
does and does not settle.

## What is PROVED (Lean 4 + Mathlib, kernel-checked, no sorry / admit / axiom)

File: `Sidon308.lean` (68 lines).  Exact command and output:

```
$ cd <this dir> && lean Sidon308.lean
KERNEL CHECK OK: exit 0, no diagnostics        (16.9 s, LEAN_PATH=/opt/mathlib…)
$ grep -n "sorry\|admit\|axiom" Sidon308.lean
5:  Kernel-checked, no sorry / admit / axiom.  (comment only)
```

Contents:

1. `Sidon S` — definition: for `a b c d ∈ S`, `a - b = c - d` forces
   `(a = c ∧ b = d)` or `(a = b ∧ c = d)`.  This is the correct formulation
   (a zero difference does not pin the pair down).
2. `Sidon.subset` — a subset of a Sidon set is Sidon.
3. `sidon_counting_bound` — for any finite abelian group `G` and Sidon `S ⊆ G`:
   `#S * #S ≤ (Fintype.card G - 1) + #S`, i.e. `k(k-1) ≤ v-1`.
   Proof: the off-diagonal difference map `(a,b) ↦ a - b` is injective
   (`Finset.offDiag_card`), its image avoids `0`, so `k(k-1) ≤ #(univ.erase 0)`.
4. `B308` — **any Sidon set in `ZMod 308` has at most 18 elements**, i.e. `B(308) ≤ 18`
   is now a theorem, not a computation.
5. `classes308` — the 307 nonzero residues of `Z_308` fall into 154 classes `{d,-d}`
   (representatives 1…154; class `{154}` is self-inverse).
6. Two kernel-checked positive instances showing the `decide` checker works:
   `Sidon {0,2,9,10} ⊆ Z_13` and `Sidon {0,1,4,14,16} ⊆ Z_21` (8-mark/5-mark
   Singer-type perfect difference sets).

Reusable recipe for **any** candidate witness (16 marks `m` in `Z_308`):

```lean
example : Sidon ({m_0, …, m_15} : Finset (ZMod 308)) := by unfold Sidon; decide
```

`decide` must be preceded by `unfold Sidon` (instance search does not unfold the
definition), which was the only technical trap.

## What is NOT settled here

`delta(308) ≤ 2` (an explicit 16-mark Sidon set) is **not** proved in this file: no
witness was obtained in this run.  Every search I ran failed, with these runs recorded:

| command | result |
|---|---|
| `./sidon 308 16 307 1 7` (randomised DFS, class bitmask, restarts) | no hit in 20 s |
| `python3 cpsat.py 308 16 240 0` (CP-SAT, 47278 pair vars, 154 at-most-one) | UNKNOWN 240 s |
| `python3 cpsat2.py 308 16 250 7` (CP-SAT, 136 sums + AllDifferent) | UNKNOWN 250 s |
| `cadical -t 240 s308.cnf` (CNF: 99382 vars / 292121 clauses) | UNKNOWN 240 s |
| `./mcs3 308 16 60000000 s …` (min-conflicts + exhaustive 2-move repair) | best F = 3, never 0 |
| `./gr2 308 190|205|225|255 16` (anneal inside Golomb rulers, diameter ≤ L) | best F = 11 |
| `./lift 308 177 16` (exhaustive small-diameter rulers) | timeout |

Calibration (exact enumeration, `./count`): solution counts at the same pairs/classes
ratio 0.78 are *above* the Poisson heuristic — (v,k) = (40,6) 256320, (54,7) 1000188,
(72,8) 3421440, (92,9) 7687152 — so 16 marks at 308 are plausibly numerous
(≳1e7) while the density among 16-subsets is ~1e-19: the instance is hard for
generic solvers, not empty.

## Honest conclusion

- PROOF (Lean): `B(308) ≤ 18`; the counting and class data are machine-checked.
- COMPUTATION (recorded above): 308 is not reachable by DFS / CP-SAT / CDCL /
  min-conflicts at the budgets spent here; this is *not* a negative result.
- Remaining gap: an explicit 16-mark Sidon set in `Z_308` (then delta(308) ≤ 2
  follows by one `decide` line) or a completeness proof of nonexistence.
