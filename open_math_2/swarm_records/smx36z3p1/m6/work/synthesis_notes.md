# m6 working notes (not the deliverable)

## Evidence established locally
- Read Moment Ladder, all requested Atlas bridge cards, report §§1–11, One Tree README/build/eyes/records.
- Extracted all 131 embedded replay files to `work/replay/`; every embedded SHA verified.
- `python3 work/replay/verify_all.py`: all 8 jobs PASS in 3.311 s; log `work/replay_verify_run.log`.
- Data directly available: `work/replay/checks/pooled_capacity/pooled_atoms.csv` (17,633 atoms), `local_quantitative_remaining.csv` (15,116), band and price scripts, 2,490 hard-atom certificate, tensor and carry controls.

## Exact quotes available for shortlist sources
- Moment Ladder, What it says: “A light probe can go silent while the tensor stays finite, because the tensor adds the same transitions with positive weights and cannot cancel.”
- Moment Ladder links: “an even quantity cannot tell order. Rung −3 is the first rung that measures lag.”
- B105: “Discarded products return as an associator”; “The formula names the information that must be carried if repeated reduction is to remain associative.”
- B110: “A silent direction can change the next response”; “Silence is a statement at one order and for one readout; retaining the operator records the conditions for the next response.”
- B159: “A path ledger is a potential exactly when every loop is silent”; “If some loop reads nonzero, no labelling exists and the honest object is the path ledger itself.”
- B202: “Both books are blind to which way an edge runs; the resolvent is not.”
- B37: “A bounded operator composed with a finite-rank projection is finite rank, hence trace class, whatever the spectrum it came from.”
- B105 exact formula: `(x⋆y)⋆z−x⋆(y⋆z)=P[xQ(yz)−Q(xy)z]`, `Q=I−P`.
- Report §5.4: “The return term and any outside supplier must remain. Dropping them changes the problem and can manufacture a false gap.”
- Report §7.3: “Keeping the separate coefficient inequalities detects it immediately; compressing them into every price in this family does not.”
- Report §8: “the successful finite certificates use addressed, nonmonotone combinations of distance counts.”
- Report §9: “The full nonnegative pair (C,B) is a better default than forcing every row into a one-state Markov interpretation.”
- One Tree `build_v2.py` bFlt: “So this reader keeps totals and cannot see order, and it has no wall. The ball reads order, and the wall at 3 + 2√2 is where its loop stops closing as a turn.”
- One Tree v2_eyes: “untried: how much the chain turns; the loop gaps along it.”

## Signed-lift cross-review (m1)
Report §6 already states `λ^T[R I]=(q^T,λ^T)≥0`. On Rw+s=0, (w,s)≥0, slack coordinates force λ≥0. Signed λ is not admissible from equality lifting alone. Minimal R=[−1], lift −w+s=0; λ=−1 yields (1,−1), whose slack coefficient is negative. Additional actual-ruler constraints or a different lift are mandatory before comparing with S9. Posted f3/f4.

## Ranking rubric
For each candidate: Prize 0–3 (0 no path / finite display only; 1 could expose a uniform mechanism but no named coefficient bridge; 2 supplies a new uniform certificate family plus explicit bridge test; 3 directly attacks required all-size gap). Test 0–2 (0 >2h/inputs missing; 1 bounded but substantial or code absent; 2 bundled data + explicit tiny run). Fence 0–2 (0 invalid/duplicates fence; 1 formally outside but may merely rename; 2 genuinely new information/constraints and explicit validity test). Total /7. Do not let exotic terminology compensate for missing object or coefficient bridge.

## Likely rejection filters
- Signed price with unchanged Rw+s=0: invalid unless net slack multiplier nonnegative.
- Coefficientwise vector price alone: just restates original N_d≤1 / existing LP; needs new composition or row family.
- Another scalar/ordered statistic alone: cannot determine rho; needs mechanism into C(M)+R(N,M), not merely N=24 separation.
- Another adaptive ordering: TIE fence unless object changes rows, not order.
- Integer moment rung: dominated; noninteger/interpolated moment must state new bound and test against trivial sqrt(2D).
- Unit-weight nonlocal quartic: already flagged; data-dependent weight must not reencode same aggregate or blow up support.
- A finite N=24 or {0,2,4,7} separation is only a sanity control, not prize relevance.

## Board cross-reviews so far
- m1/d5 f7 independently matches the m6 screen, and strengthens it by Farkas: on unchanged W={w≥0:Rw≤0}, W_j={w:w_j>0} is empty iff some ν≥0 has Rᵀν≥e_j. Therefore every valid signed-lift exclusion already has a nonnegative certificate. Signed lifting must not appear in the positive shortlist; only a NEW ruler-only inequality that rejects the majority allocation could reopen it.
- m5/d6 f5: Q=−R_(e,h,d)R_(e,h,d′) has a correct Sidon sign proof and a clean finite kill test. It evades the five report templates, but expansion is local quartic (≤4 marks), so α₄=C_R/local support still fences any prize bridge. It can rank only as finite pruning, not as a leading prize candidate, unless later work adds nonlocal compressed structure.
