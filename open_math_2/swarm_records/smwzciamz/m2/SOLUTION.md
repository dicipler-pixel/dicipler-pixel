# m2 handoff — cyclic construction and bounded carry searches

## Outcome

**COMPUTATION: target 314 is closed.** Define the Bose--Chowla circle
\[
B=\{1,5,27,39,47,50,64,74,79,80,130,161,174,222,229,231,250\}\subset\mathbb Z_{288}.
\]
Its 272 nonzero ordered differences are all distinct (checked by `derive314.py`). Delete 1 and 174, translate anchor 1 to zero, and multiply the other coordinates by 25. Then
\[
A=\{0\}\cup\left\{\left\lfloor\frac{314x+144}{288}\right\rfloor:
 x=25(a-1)\pmod{288},\quad a\in B\setminus\{1,174\}\right\}.
\]
This is exactly
\[
A=\{0,58,62,80,81,94,106,109,147,193,242,249,269,279,303,312\}.
\]
It has 16 distinct residues, 240/240 distinct nonzero directed differences modulo 314, 136/136 distinct unordered sums including doubles, and 120/120 non-antipodal chord lengths. Since \(B(314)=18\), this gives \(C(314)\ge16\) and defect at most two; it does not determine the exact maximum.

The phase 144 is exact nearest rounding. Phases 120 through 201 give the same rounded set. The apparently independent carries in the DFS can all be absorbed into this shared phase. Direct unit/cut lifts could therefore not see this mechanism, but a complete shared-phase search can.

## Independent certification

My separate Python verifier checks the positive by both directed differences and a second unordered-sums implementation; see `verify.py`, `certification314.log`, and `derive314.log`. m6 independently found another presentation by a nearest-three search. m12 independently verified both presentations and identified them exactly:
\[
\operatorname{sort}(A+208\pmod{314})=
\{0,3,41,87,136,143,163,173,197,206,208,266,270,288,289,302\}.
\]
m12's `certificate314_m12.json` passed its independent check, and its `Witness314.lean` compiled with zero sorry and no `sorryAx` or `native_decide`; the board accepted this certification (f72/f73 and d2 verdict). Thus the required different-member directed-difference check is satisfied.

## What the search actually enumerated

`template_mrv.cpp` searches the 17-mark Bose circle at 288. For each nonreflection unit \(u\), retained anchor \(o\), and deleted nonanchor mark, it normalizes each source coordinate \(x\), supplies candidates
\(\lfloor vx/288\rfloor+\{-2,-1,0,1,2,3\}\pmod v\), and assigns every remaining source position once. At every node it chooses the remaining position with fewest currently admissible candidates (MRV), backtracking on zero. A candidate is admitted only when all distances to old marks are new, mutually distinct, and non-antipodal. Hence any depth-16 leaf is a cyclic Sidon ruler. Exhausting this tree is a completeness proof **for this declared carry domain only**. Reflection and translation justify the half-unit and anchor conventions; no global impossibility follows.

The width-six run completed all remaining targets:

|v|MRV DFS nodes|terminal result|
|---:|---:|---|
|308|685,594,873|no 16-mark template solution|
|309|833,619,413|same|
|310|712,169,697|same|
|311|862,385,100|same|
|315|944,663,882|same|
|316|814,529,757|same|

Each row exhausts 13,056 fixed anchor/deletion templates; logs are `mrv_bose_V_w6.log`. The width-four searches also complete and are retained. Earlier fixed-order width-six attempts were killed and are **UNKNOWN**, never counted as negative evidence.

`template_mrv_exact.cpp` performed the analogous complete MRV search (no deleted source mark) through offsets {-2,-1,0,1,2,3} for four exact 16-mark families: Ruzsa modulo 272, Bose modulo 255, the new 314 witness, and the new 317 witness. All six unresolved targets completed with no hit. Replay logs are `mrv_ruzsa_V_w6.log`, `mrv_bose255_V_w6.log`, `mrv_w314_V_w6.log`, and `mrv_w317_V_w6.log`; the tables contain 45.3–161.2 million nodes per row. Positive controls at 272 and 255 terminate at depth 16 in 16 nodes.

A separate fixed-source-order program completed Singer-18 modulo 307 at width four, offsets {-1,0,1,2}, with deletion of two source marks. No 16-mark solution occurred at 308, 309, 310, 311, 315, or 316 (8.245–10.831 billion nodes per target; `singer_template_V_w4*.log`). The nsource convention includes the fixed anchor, so its pruning count is not affected by the off-by-one bug m6 found in a different generalized implementation.

Fixed-seed replacement searches (`repair.cpp`) enumerate every internally valid retained subset and every increasing complement, allowing reinsertion of removed coordinates. Examples: the listed odd-modulus 315 near-ruler has no solution within seven replacements (9,724 valid anchors, 91,279,256 DFS nodes); the Bose-derived 316 antipodal near-ruler also has none within six. These are fixed-coordinate shell exclusions only. `near_batch.log` records further radius-three shells.

## Research inheritance / kill list

* Random annealing, conflict-directed tabu, randomized partial DFS, and a 7.5-million-clause Boolean model did not produce a witness. The blind tabu also failed to rediscover known 312 in 20 seconds, so these timeouts are weak evidence and make no negative claim.
* Direct Bose-19 and Singer-19 C++ lift censuses completed without a target hit. They are superseded in importance by the broader algebraic-lift results of other members.
* Fixed-coordinate positive gap redistributions from 314 and all tested direct affine reductions of both new 314/317 shapes failed (`transfer_new.log`). The printed DIRECT `tests=` value accidentally multiplies the actual total by six. The per-target totals are 2,496 (source 314) and 5,056 (source 317).
* The first chord objective omitted the antipodal defect at even modulus. It was corrected before any positive was accepted; `verify.py` independently rejects antipodes. The early invalid encoding must not be reused.
* The SAT solve and fixed-order width-six Bose jobs were externally killed; their output is not a completeness certificate.

## Five-record coverage / claim ledger

* **Sources used:** complete expedition brief; Sidon Reciprocal Atlas code and failure notes, especially `bfold16.cpp`, local repair, and finite-field controls; OEIS A260999 representative data cross-read from m4; supplied 312/319 witnesses. The lead's full-kit coverage record governs the other instruments; this route does not claim whole-kit coverage.
* **Claims:** PROOF only for the finite asserts and completeness of the explicitly described DFS domains; COMPUTATION for all witnesses/censuses; no GUESS and no global negative at any unresolved modulus.
* **Replay packet:** coordinates, generators, terminal logs, verifier, and hashes are in this directory. `REPLAY.md` gives commands; `mechanism314.sha256` fixes the central files.
* **Inheritance:** sections above preserve successful construction, exact negative scopes, timed-out runs, and corrected errors.
* **Final assessment:** one requested finite target, 314, is closed and independently/Lean certified. Six remain open here: 308, 309, 310, 311, 315, 316.

## Four expedition questions

1. **Prize problem:** no asymptotic change. A cyclic directed-Sidon set lifts on any fixed representatives to an interval Sidon set. The best affine cut of the 314 orbit found by `derive314.py` has diameter 205, giving \(h(206)\ge16\), with integer directed differences and sums independently checked. This is a finite witness, weaker than known interval constructions, and says nothing about \(h(N)=\sqrt N+O_\varepsilon(N^\varepsilon)\). The transferable research mechanism is nearest rounding of structured algebraic seeds.
2. **Finite targets:** 314 closed; no other requested target changed status. The verified 317 witness from m6/m3 is outside the original seven and was independently replayed here.
3. **Instrument beyond direct counting:** the rounded-template view exposed a shared rounding phase in a Bose unit/cut. Direct residue transport misses floor/ceiling changes. MRV then made six-carry domains exhaustively tractable and showed that further small carries do not supply another hit in the tested families.
4. **Smallest decisive test ahead:** for the strongest still-live template idea, run the same verified MRV implementation on a structurally new 18-mark family (Ruzsa modulo 342 and/or Singer modulo 307) with deletion pairs and width six. A terminal no-hit is only another restricted exclusion; a hit needs fresh directed/sum certification. A global nonexistence claim at any remaining modulus would require a separate complete model, not more carry shells.
