# Exact Hamming-shell rigidity around the 238/240 ruler

## Result

Let

\[
S=\{0,14,54,96,118,149,193,227,230,240,248,259,260,265,310,317\}\subset\mathbb Z_{319}.
\]

Define the exact Hamming shell of radius \(k\) by

\[
\mathcal H_k=\{A\subset\mathbb Z_{319}: |A|=16,\ |A\setminus S|=k\}.
\]

Because both sets have 16 elements, \(A\in\mathcal H_k\) also satisfies
\(|S\setminus A|=k\) and \(|A\cap S|=16-k\).

**COMPUTATION, with the completeness proof below.** There is no directed-difference
Sidon set in any \(\mathcal H_k\) for \(1\le k\le8\). Since \(S\) itself is not
Sidon, its distance to every 16-mark Sidon set is at least 9. Equivalently, every
16-mark Sidon set \(A\) has \(|A\cap S|\le7\).

The requested Hamming-4 and Hamming-5 cases were additionally checked by an
independent direct enumeration and by zero-`sorry` Lean `native_decide` finite
computations. No Hamming-9 search was completed, so this does **not** assert that
radius 9 suffices, that a global Sidon set does not exist, or a global upper bound.

## Exact search

For a putative \(A\in\mathcal H_k\), put

\[
F=S\cap A,\qquad R=A\setminus S.
\]

Then \(|F|=16-k\), \(|R|=k\), and \(R\subset\mathbb Z_{319}\setminus S\).
`hamming_search.cpp` enumerates every removed \(k\)-subset \(S\setminus F\) by a
16-bit mask. It rejects a non-Sidon \(F\), which cannot extend to a Sidon \(A\).
For each remaining \(F\), it constructs exactly

\[
C_F=\{x\notin S:F\cup\{x\}\text{ is Sidon}\}.
\]

Every solution's replacement set \(R\) is a \(k\)-subset of \(C_F\), since
Sidon is hereditary. This already proves the Hamming-1/2/3 cases: the maximum
initial candidate-set sizes are respectively 0, 1, and 2.

### Compatibility is necessary and sufficient

For a Sidon partial set \(T\), store its directed differences

\[
D(T)=\{u-v:u,v\in T,\ u\ne v\}
\]

and all ordered pair sums \(P(T)=\{u+v:u,v\in T\}\). For \(x\notin T\),
the new directed differences are \(\pm(x-t)\), \(t\in T\). Thus \(T\cup\{x\}\)
is Sidon exactly when

1. \(x-t\notin D(T)\) for every \(t\in T\); and
2. \(2x\notin P(T)\).

Indeed, rule 1 excludes collisions with old differences. Two new differences of
the same sign cannot coincide unless their endpoints coincide. Opposite signs
collide precisely when \(x-t_i=t_j-x\), or \(2x=t_i+t_j\), which is rule 2.
The implementation stores both orientations, so testing `diff[x-t]` tests both
orientations. Pair sums include \(t+t\); because 319 is odd, this also rejects a
duplicate \(x=t\).

### Ordered DFS completeness

The DFS considers replacement marks in increasing numerical order. After choosing
\(x\), it retains precisely those later candidates compatible with the enlarged
partial set. Induction on the number \(r\) of marks still to choose shows:

* **soundness:** every generated leaf is Sidon, by the compatibility criterion;
* **completeness:** if \(r\) further marks can extend the current set, sort them.
  The least one occurs in the current candidate vector, and all larger ones
  survive every subsequent filter, because a subset of a Sidon extension is
  itself Sidon. Thus the DFS reaches that extension.

A root with \(|C_F|<k\) is soundly skipped. Every exact shell is represented by a
unique \(F\), and every ordered replacement set is generated once.

### Search-tree audit

`solutions=0` in every row. `compatibility_tests` includes root-candidate
construction. Runtimes below are from the `-O3` build on this VM and are not part
of the mathematical claim.

| \(k\) | masks | Sidon \(F\) | initial candidates | initially pruned | DFS calls | additions | compatibility tests | time (s) |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 16 | 3 | 0 | 3 | 0 | 0 | 909 | <0.01 |
| 2 | 120 | 42 | 1 | 42 | 0 | 0 | 12,726 | <0.01 |
| 3 | 560 | 274 | 62 | 274 | 0 | 0 | 83,022 | <0.01 |
| 4 | 1,820 | 1,105 | 2,728 | 847 | 725 | 467 | 336,591 | <0.01 |
| 5 | 4,368 | 3,081 | 35,376 | 42 | 29,663 | 26,624 | 1,136,003 | 0.01 |
| 6 | 8,008 | 6,292 | 204,571 | 0 | 749,335 | 743,043 | 8,908,715 | 0.18 |
| 7 | 11,440 | 9,724 | 654,643 | 0 | 22,212,364 | 22,202,640 | 217,141,489 | 4.72 |
| 8 | 12,870 | 11,583 | 1,304,515 | 0 | 681,854,872 | 681,843,289 | 6,549,366,373 | 268.18 |

The fixed-set counts have an independent arithmetic check. Non-Sidon retained
sets are precisely those retaining all of \(\{0,54,265\}\), so their number is
\(\binom{13}{k}\), and the Sidon-fixed count is
\(\binom{16}{k}-\binom{13}{k}\). Also, `DFS calls - additions` equals the number
of roots actually entered: respectively \(0,0,0,258,3039,6292,9724,11583\).
Both identities hold in the table.

No affine change of coordinates was used. An affine map applied to \(A\) alone
does not preserve its intersection with the fixed numerical set \(S\); applying
one to the pair \((S,A)\) would require enumerating transformed copies of \(S\).
The direct masks make that extra bookkeeping and potential loss of completeness
unnecessary.

## Independent direct Hamming-4/5 enumeration

`independent_direct.py` uses neither the midpoint criterion nor the DFS. It tests
Sidon by constructing every ordered directed difference in a fresh Python set.
For each \(F\), it constructs \(C_F\) by testing \(F\cup\{x\}\) directly and then
uses `itertools.combinations` to test every \(k\)-subset \(R\subset C_F\), again
directly. Its completed first run reported:

```text
direct k=4 retained=1820 sidon_fixed=1105 candidates=2728 candidate_tuples=2872 tested=2872 solutions=0 seconds=2.147
direct k=5 retained=4368 sidon_fixed=3081 candidates=35376 candidate_tuples=8091547 tested=8091547 solutions=0 seconds=70.528
```

Thus 2,872 Hamming-4 and 8,091,547 Hamming-5 candidate tuples were all rejected
without relying on the main DFS. A later repeat under swarm CPU load reproduced
the Hamming-4 line (in `independent_direct_rerun_k4.log`) but the combined repeat
hit its 180-second command limit before finishing Hamming-5; this did not undo or
alter the completed run above.

## Lean finite certificates

`HammingDirect.lean` defines the same direct enumeration independently of C++,
using a 319-bit `Nat` for the directed-difference set. The following elaborated
and ran successfully with Lean 4/Mathlib and no `sorry`:

```lean
theorem direct_hamming4 : directCheck 4 = true := by native_decide
theorem direct_hamming5 : directCheck 5 = true := by native_decide
```

The file also evaluates `sidon source` to `false` and `directCheck 3` to `true`.
The full command took 724.91 seconds and 6,308,392 KB maximum RSS in this run;
allow at least 8 GB RAM and 15 minutes to reproduce it. Lean records these finite Boolean equalities using compiler-trusted `native_decide`
(`Lean.ofReduceBool`), not kernel-only `decide`; there is no `sorry` or added custom
axiom. The short identification of those enumerations with
\(\mathcal H_4\) and \(\mathcal H_5\) is the completeness argument above, not a
separately encoded `∀ A, ...` Lean theorem.

## Further implementation checks

* `test_small.py`: exhaustively compared the DFS with brute-force enumeration of
  all final 4-subsets for **every** one of the 715 possible 4-mark source sets in
  \(\mathbb Z_{13}\), at every radius 0 through 4. All outputs matched; there were
  37,180 shell witnesses across all sources. This tests both positive and negative
  branches on a small model where 4-mark Sidon sets exist.
* An `-O0` Hamming-5 build reproduced all optimized counters.
* AddressSanitizer plus UndefinedBehaviorSanitizer completed Hamming-5 with the
  same counters and no diagnostic (`implementation_checks.log`).
* A separate global CP-SAT model returned **UNKNOWN**, not INFEASIBLE, after 120
  seconds for radius at most 4. It is not used as evidence for the result.

## Reproduce

Run from `.ultramath/smwzajjww/m1/`:

```bash
g++ -O3 -std=c++20 -Wall -Wextra -Wpedantic hamming_search.cpp -o hamming_search
for k in 1 2 3 4 5 6 7 8; do ./hamming_search "$k" 0; done
python3 independent_direct.py 4 5
python3 test_small.py
lean HammingDirect.lean  # expensive: see resources above
```

The C++ program returns status 0 when the exhaustive shell has no solution and 1
if it finds one. Printed `SOLUTION` lines are witnesses, not a stopping condition;
with zero solutions all cases have been traversed.
