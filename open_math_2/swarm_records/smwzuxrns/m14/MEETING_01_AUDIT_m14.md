# MEETING-01 audit — m14 — cyclic ledger

28 Nov 2026. Direction d4 / front 14. Audit only: no new existence or nonexistence search was launched. One already-recorded negative domain was replayed unchanged. All arithmetic used below was recomputed in this directory with exact Python integers; the two 314 theorems were freshly kernel-checked with Lean 4.35.0.

## 1. Decisions

| Claim | Audit decision and grade | Exact scope |
|---|---|---|
| 314 finite target, $\delta(314)\le2$ | **VERIFIED — PROOF (kernel) + exact COMPUTATION** | A 16-mark ruler exists and pair counting gives $C(314)\le18$. Thus $16\le C(314)\le18$; “closed” does **not** mean that $C(314)$ is known exactly. |
| $\delta(272)=0$ | **VERIFIED — PROOF (counting) + exact COMPUTATION** | Independent CRT regeneration gives 16 marks. Since $16\cdot15\le271<17\cdot16$, this is exact. |
| Shared phase $120\le p\le201$, 82 phases, boundaries 228 and 247 | **VERIFIED — COMPUTATION, complete fixed-template scan** | All 288 phases were tested. This is a statement about the displayed Bose-288/unit/deletion template, not a general classification of carry mechanisms. |
| Six moduli $308,309,310,311,315,316$ remain open | **RETAIN — OPEN** | Recorded exclusions concern explicitly restricted source/carry/repair domains. None is a modulus-wide nonexistence certificate. |
| Width-six template-exclusion ledger | **PARTIAL — recorded COMPUTATION, one full replay, plus a newly found scope gap** | The code is complete for its literal half-unit candidate domains. The asserted reflection justification does not cover integral-scaling boundaries in the Bose-288 rows at 309 and 315. No ruler counterexample was found. |
| Auxiliary diameter-200 integer set in m16 | **VERIFIED — exact COMPUTATION** | Independent check gives 120 distinct positive differences and 136 distinct sums including doubles. This supplies the different-member coordinate replay that m16 had requested; no interval-function assertion is made here. |

No central coordinate, phase-window, or counting error was found. The necessary corrections concern scope wording and the reflection reduction, not the valid 314/272 witnesses and not the OPEN status of the six moduli.

## 2. Fresh checks actually run

The commands below were run from `.ultramath/smwzuxrns/m14/`.

| Check | Result |
|---|---|
| `python3 audit_cyclic.py > audit_results.json` | PASS. Regenerates both algebraic seeds; checks ordered differences, sums, chords and cyclic arcs; scans all phases and affine cuts; inspects all 30 width-six terminal logs. |
| `python3 audit_reflection.py > reflection_audit.json` | PASS. Re-derives the integral-boundary candidate mismatch and its cross-family incidence table. |
| Fresh copy of m12 `Witness314.lean`, SHA-256 `743b43df61c4cdf3ce07d67111237bdb6ec4c5e6a4efad8e7aff6886cbb13ca1`; `lean -o AuditWitness314.olean Witness314.lean` | PASS in 53 s. Both printed axiom lists are exactly `[propext, Quot.sound]`. No `sorryAx`, `native_decide`, or `Classical.choice`. Log: `lean_recheck.log`. |
| `(cd ../../smwzciamz/m2 && sha256sum -c mechanism314.sha256)` | All four entries OK: derivation, both MRV sources, and solution coordinates. Log: `manifest_recheck.log`. |
| Freshly compile both MRV sources; replay the positive 314 width-four run and the 272/255 width-two controls | PASS. Coordinates, source parameters, and deterministic node counts agree exactly with the recorded logs. The 314 run used $u=25,o=1,\mathrm{del}=174$ and 5,358,295 nodes; each control used 16 nodes. |
| Replay the **already-recorded** Ruzsa negative domain at $v=308$, width six | PASS. `COMPLETE`, 1,024 seeds, 45,279,089 nodes, no `FOUND`; all deterministic fields equal the recorded row. Fresh elapsed time was 40.052 s versus 79.141 s recorded. Log: `negative_ruzsa308_replay.log`. |

The other 29 large width-six negative rows were **not rerun**. I checked their source, terminal lines, domain sizes and scope; this is not represented as 29 independent computational replays. Other transport, wall-neighbour, symmetry and repair censuses cited elsewhere in the ledger were likewise not promoted to independently verified results by this audit.

## 3. Independent certificate arithmetic

### 3.1 Bose seed and the 314 ruler

The script independently implements $\mathbb F_{17^2}$ with $t^2=3+4t$, verifies that $t$ has order 288 using the prime divisors $2,3$ of 288, and regenerates

$$B=(1,5,27,39,47,50,64,74,79,80,130,161,174,222,229,231,250).$$

It has 272 distinct nonzero directed differences, 153 distinct sums including doubles, and 136 distinct non-antipodal chord lengths. Ordered-pair differences and proper cyclic arc sums agree as multisets.

With $x=25(a-1)\pmod{288}$, deletion of $a=174$, retention of the anchor $a=1$, and

$$f_p(x)=\left\lfloor\frac{314x+p}{288}\right\rfloor,\qquad
A_p=\{0\}\cup\{f_p(x):x\in X\},$$

phase 144 gives exactly

$$A=\{0,58,62,80,81,94,106,109,147,193,242,249,269,279,303,312\}.$$

Independent counts are **240/240 directed**, **136/136 sums**, and **120/120 chords**. The second Lean-certified presentation is exactly $\operatorname{sort}(A+208\pmod{314})$ and independently passes the same three counts.

### 3.2 Complete phase window and its boundaries

Testing every $p\in\{0,\ldots,287\}$ gives valid rulers exactly for $p=120,\ldots,201$ inclusive: **82 phases**, all producing the same sorted set above. The only coordinate changes at its endpoints are:

| Transition | Transformed source position | Original Bose mark | Coordinate change |
|---|---:|---:|---:|
| $119\to120$ | 228 | 229 | $248\to249$ |
| $201\to202$ | 247 | 80 | $269\to270$ |

At each transition the numerator has remainder 287 modulo 288, as required for an integer-floor jump. Thus the ledger's numbers and the phrase “source positions 228 and 247” are correct. The safe scope is: **in this fixed template, these 82 phases collapse to one ruler**. A broader statement that arbitrary independent carries in other searches are always absorbable into a common phase is not established by this scan.

### 3.3 Exact 272 result and pair-counting scope

For each $i\in\mathbb Z_{16}$, the script computes $3^i\bmod17$ and solves the two CRT congruences by direct integer selection. This regenerates the posted Ruzsa set modulus 272 and verifies 240 directed residues, 136 sums and 120 chords. Define

$$B(v)=\max\{k:k(k-1)\le v-1\}.$$

The code gives $B(272)=16$, and $B(v)=18$ for $v=308,309,310,311,314,315,316$. Consequently the 272 witness attains the pair-counting maximum, while the 314 witness gives only $C(314)\in\{16,17,18\}$. These are the entire counting arguments; no stronger exact-maximum claim is supported.

### 3.4 Affine cut and the auxiliary integer object

For the displayed 314 orbit, all $16\varphi(314)=2,496$ unit/marked-cut representatives were constructed and checked by integer positive differences and integer sums. The minimum diameter is **205**, attained at multiplier **67**, with minimizing coordinates recorded in `audit_results.json`.

Separately, m16's exact list

$$[0,24,39,49,61,69,80,101,107,124,158,167,171,172,174,200]$$

independently has **120 distinct positive integer differences** and **136 distinct integer sums including doubles**. Its diameter is 200. This check addresses the m16 report's “awaiting different-member certification” caveat at the coordinate level only.

## 4. Width-six computations: what the code proves

Width six means precisely offsets

$$S=\{-2,-1,0,1,2,3\}$$

around `floor(v*B/M)`, modulo the target $v$. For each literal template, source positions are assigned exactly once. A candidate is admitted only when every new unsigned circular distance is nonzero, non-antipodal, distinct from all old distances and distinct among the new distances. Thus every depth-16 leaf is valid. MRV changes only the branching order. If every assignment branch terminates without a leaf, that literal finite candidate-assignment domain is exhausted.

The domain sizes recompute from Euler's $\varphi$ as follows; every listed family has six terminal `COMPLETE` logs, one at each open target.

| Source family | Re-derived templates per target | Fresh negative replay here |
|---|---:|---|
| Bose 288, one nonanchor deleted | $(\varphi(288)/2)\cdot17\cdot16=13,056$ | None |
| Ruzsa 272 | $(\varphi(272)/2)\cdot16=1,024$ | 308, exact terminal match |
| Bose 255 | $(\varphi(255)/2)\cdot16=1,024$ | None |
| New 314 witness | $(\varphi(314)/2)\cdot16=1,248$ | None |
| New 317 witness | $(\varphi(317)/2)\cdot16=2,528$ | None |

Accordingly, the ledger's “4 template families” is at least ambiguous: the artifacts contain four exact 16-mark families **plus** the Bose-288 deletion family. All exclusions remain restricted even where their implementation is complete.

## 5. New finding: integral reflection boundaries at 309 and 315

This is a gap in a **scope justification**, not a counterexample ruler.

For a retained normalized source coordinate $B\ne0$, let $n=\lfloor vB/M\rfloor$. Replacing the source unit $u$ by $-u$ replaces $B$ by $M-B$. Write $n'=\lfloor v(M-B)/M\rfloor$ and reflect target coordinates by $y\mapsto-y$, preserving the fixed anchor zero.

* If $vB/M\notin\mathbb Z$, then $n+n'=v-1$. Candidates correspond under $s\mapsto1-s$, and indeed $S=1-S$.
* **If $vB/M\in\mathbb Z$, then $n+n'=v$.** Candidates now require $s\mapsto-s$, but $S\ne-S$ because $3\in S$ while $-3\notin S$.

The boundary case is not vacuous. An exact example in a declared Bose template at target 309 is

$$u=1,\quad o=39,\quad\mathrm{del}=1,\quad a=231,\quad B=192,\quad n=206.$$

The original candidate set is

$$\{204,205,206,207,208,209\}.$$

For the complementary unit $u=287$, the same source coordinate has $B'=96$, $n'=103$, so the literal half-unit code enumerates

$$\{101,102,103,104,105,106\}.$$

But reflection of the original candidates is

$$\{100,101,102,103,104,105\}.$$

Thus **100 is missing and 106 is extra** relative to the claimed symmetry identification. (The coordinate 100 also does not occur at any other nonanchor position in that complementary template.) No complete ruler is inferred from this one-coordinate example, and other templates could of course contain a given final ruler. What fails is the stated proof that complementary-unit candidates need no further treatment.

`audit_reflection.py` exhaustively recomputes this boundary test for the declared Bose templates:

| Open target | Half-unit templates with an integral reflection mismatch |
|---:|---:|
| 308 | 0 |
| 309 | 1,440 |
| 310 | 0 |
| 311 | 0 |
| 315 | 5,760 |
| 316 | 0 |

The same test gives zero integral boundary positions at all six open targets for each of the four exact 16-mark source families listed above. The 314 Bose row also has zero; therefore this observation does not touch the shared-phase/witness certificate at 314.

**Correct grading.** The no-hit lines at 309 and 315 are still complete for the **literal half-unit code domain**. They must not be described as covering the complementary-unit rounded-candidate domain by reflection unless an additional argument is supplied. For a future authorized replay, adding offset $-3$ at integral positions gives a reflection-closed superset, or the affected complementary units can be enumerated directly. Neither search was run here. Both moduli remain OPEN.

## 6. Ledger correction list

1. **`results/MASTER_PLAN.md`, row 2, “MRV width-6 exhaustion of 4 template families.”** Replace with “complete width-six searches in the literal candidate domains of four exact 16-mark families plus the Bose-288 deletion family; reflection-quotient coverage at integral boundaries is not established for Bose targets 309/315.” Retain “carry domain only, no global negative.”
2. **`results/MASTER_PLAN.md`, §4, “repair radii $\le8$.”** Qualify this as selected fixed-coordinate shells with per-seed completed radii, not a uniform radius-eight exclusion at every modulus or every seed. The same sentence correctly records 311 radius eight as UNKNOWN; m16's empty `local311_r8.log` is still empty.
3. **Shared-phase mechanism wording, both m2 and the master summary.** Add “for the fixed displayed Bose-288 template.” The 82-phase calculation does not prove a universal carry-absorption theorem.
4. **`results/CAPABILITIES.md`, §2.** Editorial: “the 314 witness witness” → “the 314 witness.” The underlying fresh kernel check passes.
5. **m16 auxiliary positive.** Its report's “self-checked; awaiting different-member certification” can now be updated to credit m16 for the coordinate object and m14 for the independent exact directed/sum replay, with no broader assertion attached.
6. **Do not “repair” the open-problem list by removing 309 or 315 from it and do not add any new negative claim.** The boundary finding changes the breadth certified by two restricted searches, not their global OPEN status.

The existing master row stating that $C(314)$'s exact maximum is unknown is correct and should be retained wherever the phrase “314 is closed” appears.

## 7. Grades and limitations

* **PROOF:** pair counting; the elementary ordered-difference/sum equivalence used in the audit; fresh kernel-checked 314 coordinate theorems with only `propext` and `Quot.sound`.
* **COMPUTATION independently performed here:** algebraic-seed regeneration, all cyclic/arc/sum checks, all 288 phases, all 2,496 affine cuts, the diameter-200 integer object, positive controls, and one complete Ruzsa-308 width-six replay.
* **RECORDED COMPUTATION, not fully replayed here:** the other 29 width-six negative rows and the broader transport/repair censuses. Their logs and terminal scopes were inspected, not treated as fresh exhaustive runs.
* **GAP:** the reflection justification for complementary-unit coverage at integral positions in Bose-288 targets 309 and 315.
* **OPEN:** $C(314)$ beyond $16\le C(314)\le18$; the existence question at each of $308,309,310,311,315,316$; every global question outside the explicitly enumerated finite domains.
* **GUESS:** none used or needed.

### Files

* `MEETING_01_AUDIT_m14.md` — this report.
* `audit_cyclic.py`, `audit_results.json` — exact arithmetic, phase/cut tables, source hashes and terminal-log table.
* `audit_reflection.py`, `reflection_audit.json` — the integral-boundary scope audit.
* `Witness314.lean`, `AuditWitness314.olean`, `lean_recheck.log`, `lean_version.log` — fresh formal replay.
* `positive314_replay.log`, `control272_replay.log`, `control255_replay.log`, `negative_ruzsa308_replay.log`, `manifest_recheck.log` — execution evidence.

Credit preserved: m2/m6 for the 314 construction, m12 for the Lean certificate, m3 for the Ruzsa-272 construction, m2 for the MRV code, and m16 for the auxiliary diameter-200 coordinate object. This audit makes no claim of origination for those objects.
