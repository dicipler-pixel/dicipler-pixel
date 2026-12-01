# POSITION_LABEL_SEPARATION_SCOPING.md — a scoping memo for review (NOT a dispatched order)

Credit: the gap-conditioned ("where the marks sit") rows, the moving-cut idea, the Face Lab,
One Tree, One Ball and the Sidon Reciprocal Atlas are Jeromie Beasley's.
Drafted 30 Nov by Open Math at the owner's direction ("draft the position–label–separation order
as a scoping memo for review"). Nothing here is claimed; this memo scopes what a future order
would have to prove for the adaptive lane S9 closed to reopen.

## 1. Where S9 left the door (the exact boundary of the no-go)

The S9 no-go (Part 50) obstructs the certified two-kernel relaxation using ONLY three constraint
families: (7) Sidon uniqueness per separation, (8) the global hard-label pair quotas, and (15)
the incident budget. Its adversary assigns distances to label pairs ARBITRARILY subject to those
three — explicitly NOT as positions of an actual ruler. Both workers named the opening precisely:
**position–label–separation geometry beyond arbitrary Sidon distance assignment.**

So the reopened lane needs exactly one new object: a proved lemma constraining WHICH separations
can realize WHICH label pairs, given where the labelled marks sit — a constraint the arbitrary
assignment does not satisfy, strong enough to beat the adversary, and verifiable in exact
arithmetic.

## 2. Candidate lemma classes (scoped candidates, none proved — this is what review is for)

(a) **Adjacency/word-structure constraints.** The label sequence along the mark order is a WORD
over {G,L}. The shortest separations are realized by ADJACENT marks; the minimal distance of the
ruler is an adjacent pair, so n_st(δ_min) is determined by the word's transitions, not free. More
generally, for δ ≤ (min gap)·t, only mark pairs at index distance ≤ t can realize δ — the label
word's local structure (runs, transitions) pins the small-δ channel counts. The S9 adversary
ignores this entirely: it places the H−1 short slots on majority–majority pairs regardless of
where the majority marks sit in the word.

(b) **Degree/endpoint constraints.** The incident budget is per-mark: L(a)+Rt(a) with L,Rt ≤
(radius window) and the endpoint marks have L(0)=0, Rt(D)=0. The label word's ENDPOINT structure
(Try 1: nearly every near-best ruler has a gap of 1 at the very end) may force endpoint label
classes that the arbitrary assignment treats as free.

(c) **Union-budget as a label-conditioned cross-block constraint.** The proved union budget
(|U||V| ≤ |⋃I|) is label-blind in S9's use; conditioning the blocks on label runs (a run of G
marks as a block) turns it into a constraint on Σn_st over RANGES of δ, not just per-δ.

(d) **The count identity Σ_δ n_st(δ) = C(label-class sizes, 2)-shaped quotas** are already in (8);
the word structure adds WHICH δ-ranges the runs can reach (a run of ℓ consecutive G marks
contributes C(ℓ,2) GG pairs all at separations ≤ (run span), and the run span is bounded by the
gaps inside it).

## 3. What review must decide (the questions this memo poses, not answers)

1. Is any candidate class strong enough to beat the S9 adversary — i.e., does it constrain the
   ALLOCATION (which δ gets which label pair), not just the totals? Test: does the S9 adversary's
   allocation violate the candidate constraint on the staged rulers?
2. Is the constraint TRUE of all valid rulers (proof-grade), and is it exact-integer verifiable?
3. Does it bind beyond the Sidon budget on the staged 12 rulers (compute, don't assume — the S9
   lesson: the incident budget looked binding at 24/24 and was redundant)?
4. If a coupling passes 1–3, the rational optimisation lane reopens under the S9 stop/go; if none
   does, the lane closes with the obstruction upgraded from "arbitrary assignment" to "all
   word-structure-respecting assignments we can prove".

## 4. Reconciliation item (blocking for the growth reading, flagged by the owner's five-tries)

**The Try-2 pairs-to-empty numbers disagree with the coordinator's verified run on the same nine
fibers.** Owner's report: 6,6,7,7,8,6,6,7,6 (four above six; pooled median 6, range 4–8).
Coordinator's run (GAP_08_SKIPPED_DRAWS, the team's UNMODIFIED gap_disk_audit.cpp engine, raw
counts matching the published table row-for-row): 7,8,7,7,8,8,7,9,7 — NINE of nine above six.
The difference is systematic (−1) — consistent with a stage-indexing convention difference
(window counted as a pair stage) or a different closure event set — NOT with sampling noise.
Both runs claim to reproduce the published RAW counts. **Reconciliation needs the agent's script
and per-stage survivor sequences** (the coordinator's per-stage sequences are in
GAP_08_SKIPPED_DRAWS_OPENMATH.csv). The S6 stop/go reading ("six-pair behavior does not
transfer") holds under either convention for 4–9 of 9 fibers; but the growth-rate reading
(~+2.5 pairs per mark, from the control's 2/4/7 at 13/14/15 marks) shifts by one convention
unit and must be stated in one convention before it goes in any report.

## 5. Related instrument items from the owner's five-tries (routed, not scoped here)
- Try 4: the crowding-at-k^1.5 test belongs at Singer/Bose cuts 20–60 marks (density confound at
  small sizes) — matches the deferred-giant re-dispatch need (≥42 GB disk).
- Try 5: the placement readings help only under the Ordered-Light fixed-end horizon counting
  (9–11% shorter than greedy at 40 marks, 2% at 80) — the horizon lane stays tied to the
  certified reader.
- Try 3: near-collision spread separates ruler families only at larger sizes — same 20–60-mark
  holdout.
- The eyes-on-primes data (45-window turn-eye CSV, raw primes to 1e7, Balls B instrument) is the
  twin-prime track: staged, not scoped here.
