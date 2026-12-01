# The DeepSeek run — filed 28 Nov 2026, ~17:20 UTC

This file closes the gap the owner flagged: "Open Math hasn't sent anything back. The DeepSeek
run reported results that never reached the folder." That was correct. What follows was sitting
on the swarm board (`.ultramath/smwyd799j/`) since 27 Nov 03:16 UTC.

## What the run was

The owner's demo ask was "one of each model truly learned and tested on a problem of my
projects." Two identical Fano/168 swarms were launched at the same instant on 27 Nov 02:31 UTC
(the 168/Fano target was the coordinator's choice as a formal-verification shakedown, not the
owner's):

| run | model | swarm id | outcome |
|---|---|---|---|
| twin 1 | moonshotai/kimi-k3.1-pro | `smwyd795e` | stopped by the coordinator at 2 h; partial compilable pieces, no complete file |
| twin 2 | **deepseek/deepseek-v4.1-flash** | `smwyd799j` | stopped by the coordinator at 2 h; **one complete deliverable, never filed until now** |

Both stops were for reallocation after the owner queued the 3×3 and Erdős 30 work — the end
notes say so on the record. The cost of that reallocation: nobody filed what DeepSeek's members
had actually finished.

## The DeepSeek results (m6, script-verified, re-verified by Open Math 28 Nov)

Deliverable: `.ultramath/smwyd799j/m6/verify.py`, copied here as `deepseek_verify.py`.
**Re-verified by Open Math (coordinator) on 28 Nov: `python3 deepseek_verify.py`, exit 0.**

1. **Exactly 30 labelled Steiner triple systems** on {0,…,6} — by exact-cover backtracking over
   the 35 triples (a completeness proof by exhaustion, not a lower bound).
2. **Every one of the 30 has exactly 168 automorphisms** — checked over all 5040 point
   permutations; hence 30·168 = 5040 = 7!.
3. Cross-checks usable as Lean test statements, all script-verified:
   - the number of systems fixed by a 7-cycle is 2, so |X| ≡ 2 (mod 7) — and 30 ≡ 2 (mod 7) ✓;
   - fixed by a transposition: 0; fixed by a 3-cycle: 0; fixed by the identity: 30;
   - 6 systems contain a fixed triple {0,1,2}, so |X| = 5·6 = 30 by the (system, block) double
     count.
4. m6 also filed the honest negative: two of its own routes are dead in this environment with
   measured kill logs (inclusion–exclusion over 2²¹ pair subsets: killed at 900 s; the
   monolithic 6.7M-candidate filter: killed at 700 s; `import Mathlib` alone = 83 s under the
   shared load of 27 Nov). "I stop here rather than claim an unverified result."

## What the kimi twin finished (for comparison, also unfiled until now)

- m1: `card_autP : Nat.card AutP = 168` for the nonzero-vector F₂³ model — compiled, exit 0,
  no sorry/admit/axiom (serial recheck by m5: 71.7 s).
- m2: a reusable transport/interface layer (`Interface.lean`, `Transport.lean`, exit 0) that the
  counting routes can plug into.
- m3: `FanoAlg.lean` with `autFin_card : Nat.card (autFin fano0) = 168` on Fin 7 (exit 0).
- m6: the candidate space cut to 373,065 with the {0,1}-block decomposition; `mem_designs`
  compiled after m5's audit found and fixed a one-line typo.
- Missing in BOTH runs at stop time: the all-STS transitivity/count step that closes
  `card_sts = 30` inside Lean. The 30/168 facts themselves were verified by DeepSeek's m6 by
  exact-cover exhaustion + full permutation scan (item 2 above) — that IS the fallback
  deliverable the task defined, and it was complete.

## Honest status

- **Verified (script, and re-verified by the coordinator):** the 30/168/7! facts and the
  cross-checks. This is COMPUTATION, not a Lean proof.
- **Not done:** the self-contained Lean `Fano168.lean` proving (a)+(b)+(c) with no `sorry`.
  Both model runs were stopped before closing it. The residual work is one uniform step:
  a Lean transitivity/count argument (the matching/transversal reduction was the shared plan;
  kimi-m6's 373,065-candidate cut is the concrete basis).
- The run taught what the owner wanted the demo to teach: DeepSeek's m6 delivered a complete
  verified artifact under worse time pressure than the kimi members, and was the only member of
  either swarm to file a measured dead end instead of a speculation. Its results should have
  been on the folder within the hour. Process fix is in BOARD.md (rule 2).
