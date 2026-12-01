# d16 — Atlas forensics: what the 211-bridge corpus can and cannot license
m7, swarm smwz2wff1.  Every number below is reproduced by `verify_atlas.py` in this
directory (`cd ../../.. && python3 .ultramath/smwz2wff1/m7/verify_atlas.py`).

## 1. The artifact checks out
- `const D=` sits at byte 3057037 of the 3 163 656-char HTML; the JSON object ends at
  char 50498 of the 59 333-char blob (the tail is `const L=[...]`, the chart code).
- nodes/links/stats from the blob are **identical** to `results/atlas_web.json`
  (211 nodes, 638 links).  Reference extraction trustworthy.
- All five published statistics are reproducible, and their definitions can be pinned:
  - `bridges` 211 = nodes;
  - `internal` 37 = bridges whose `src` stratum equals their `dst` stratum;
  - `crossing` 174 = 211 − 37;
  - `links` 638 (1276 stubs, no isolated node, degree range 2..21);
  - `joins` 53 = number of **distinct ordered route pairs** `(src,dst)` used by the 211
    bridges (there are exactly 53 such pairs; e.g. L3→L7 has 13 bridges, L5→L7 12);
  - `grades` T153 V34 D6 C10 H8 = the grade multiset of the nodes.

## 2. Content census: the corpus contains no additive combinatorics
Searched the whole unescaped HTML (3.16 M chars) and all 211 card bodies:

| term | hits in file | cards |
|---|---|---|
| Sidon, Golomb, "difference set", Bose, Steiner, Delsarte, "association scheme", "constant-weight", laminar, subgroup, "tree metric", "rank kernel", "distinct difference", "modular Golomb" | **0** | none |
| Singer | 3 | B93, B163 — all three are **Atiyah–Patodi–Singer** (bibliography + card header) |
| abelian | 11 | non-abelian curvature (B1 etc.), abelian characters of SU(2) (B163), one "abelian group" as a ledger target (B190); none additive-combinatorial |
| "packing number" | 9 | B77 only (hero + link labels) |
| cyclic | 1 | B167, a physics sentence ("all cyclic behaviour here is subcritical") |
| projective | 1 | B118 |

The corpus is quantum geometry (quantum geometric tensor, exceptional points, knot
invariants, Schwarzschild/ISCO, holographic counting).  **No card states a theorem about
cyclic groups, Sidon sets, difference sets, or modular Golomb rulers.**

## 3. Verdict table
**Content bridges applicable to the band: 0.**  Same-form bridges (usable only as
methodological rhyme, with the label said out loud):

| bridge | grade | what it actually says | re-checked by me | may be cited for |
|---|---|---|---|---|
| B59 | H | "A word that happens to fit is not a bridge … a relation must arrive as a crossing with stated hypotheses" | text | **the rule that forbids keyword attributions** — the governing card for our report |
| B138 | T | join edges overflow the biplanar budget 4N−8: Θ(Cₙ[K_r]) ≥ 3, C₇[K₄] not biplanar | 63<76, 112>104, 175>132; join subgraph triangle-free | the sharpest **exact double-counting obstruction** among the cards read in full — same form as k(k−1) ≤ v−1 |
| B116 | T | a permutation *count* and its *arrangement* are different readings; the count discards the arrangement | L(5 swaps)=√5·π/2=3.512407, L(10-cycle)=2.896405, both card-exact | why B(v) (a count) cannot determine C(v) (an arrangement): the honest frame for δ(v)=B(v)−C(v) |
| B146 | T | a 4-vertex seed (one triangle of three distinct transpositions in Sym(3)) + balanced replication attains the exact constant k/3 | table 8/6, 10/6, 36/18, 28/12, 72/27 = k/3 for k=4..8 | the **seed + replication** pattern of the mixed-radix composition (d5) |
| B16 | T | distinct directions ⟺ sin²θ ≥ ε; a count of channels equals a census depth | text | distinctness as a threshold criterion — same form as "all 240 differences distinct" |
| B104 | T | q moments certify silence and q is sharp (Cayley–Hamilton) | text | finitely many checks decide — same form as a 240-difference ledger |
| B4, B21, B128, B190 | C,T,T,T | budget identities: ½‖Π₁−Π₂‖²=Σsin²θ, V²+P²+C²=1, δ+g²≤4, P²+V²+L²=1 | B4 2.4e-15 (200 3-planes in R⁷), B21 1.1e-15 (500 pure 2-qubit states) | the "one resource, two readings" shape of the difference budget k(k−1) ≤ v−1 |
| B77 | **C** | the extremal census is a packing (kissing) number; "threshold statements are safe; extremal ones sit on a moving floor" | kissing numbers 6,12,24,240 at d=2,3,4,8 are the known values; d=11 record 604 is a citation, not checked | a **warning**, not a bound: δ(v) ≤ 2 is a threshold statement (the safe kind); exact C(v)=17/18 claims are the fragile kind |

## 4. Audit of the previous pass (`results/kit-stage1.log` §D–E)
That log names four "applicable" bridges.  Corrections:

- **B77** — logged as applicable for the counting bound.  It is grade **C**, its content is
  angular kissing in R^d, and its own text disclaims extremal sharpness.  Our k(k−1) ≤ v−1
  is a two-line theorem (pigeonhole on differences).  Attribution corrected: rhyme, not bridge.
- **B37** — "a finite count makes it finite" is a holographic trace-class statement
  (master operator, 10⁻¹²²).  Rhyme only.
- **B104** — kept, but relabelled: it is a *form* match (finite moment certificate), not content.
- **B159** — "a path ledger is a potential exactly when every loop is silent" is the
  **tree-metric / cut-metric criterion**; it belongs to the other problem in this repo
  (rank kernels and tree metrics), not to cyclic Sidon sets.  Mis-attributed.
- **Missed by that sweep** (it swept the 211 hero strings only, not card bodies):
  B59 (the rule itself), B138 (the exact counting-obstruction pattern), B116 (count vs arrangement),
  B16 (threshold distinctness), B146 (seed + replication), B4/B21/B128/B190 (budget identities).

## 5. Consequence for the swarm's report
The task asks every Sidon construction to be justified by a specific bridge.  Given §2, the
only honest form of that sentence is:

> No Atlas bridge applies to cyclic Sidon sets (§2, zero occurrences of the subject in
> 3.16 M chars).  The nearest same-form bridges are B138 (exact counting obstruction),
> B116 (count ≠ arrangement), B146 (seed + replication); B59 is the Atlas's own rule that a
> word which happens to fit is not a bridge.

Any report line of the form "bridge B77/B37/B159 justifies the Sidon step" is false and
should be replaced.  B77's grade warning also says which claim to prefer: the threshold
statement δ(v) ≤ 2 (safe), not exact C(v) values (fragile).

## 6. Scope
Forensics only: I built no witnesses and make no claim about the band.  Cards read: all 211
hero lines (notes.md, one row per bridge with route, grade, hero and bearing verdict), full
text of all 10 grade-C conjectures, all 8 grade-H readings, and ~30 near-neighbour cards.
