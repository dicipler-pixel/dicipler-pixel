# R2 one-inspection prefix — independent Checker result

**Result: DIG-8 misses; the fixed prefix hits. Score 0/1 versus 1/1.** This is a
separate adapted prefix audit, never pooled with R1's 64 inspections.

The unchanged DIG-8 v1 (`85d532...788e8`) was applied at budget one. R2 was
frozen at 2026-11-29T03:26:10Z and the selections at 2026-11-29T03:28:44Z.
m3 records a blinding caveat: m4 had published the expected census outcome
before m3 saw R2, so this verifies unchanged-priority computation, not a new
blind discovery.

Coordinates: `S01 = (0,1,4,5,7)`, five marks, diameter 7.

| method | only inspection | rank gap | exact length | global multiplicity | realizing intervals | verdict |
|---|---|---:|---:|---:|---|---|
| DIG-8 | `[3,4]`, marks (5,7) | 1 | 2 | 1 | only `[3,4]` | MISS |
| fixed | `[0,1]`, marks (0,1) | 1 | 1 | 2 | `[0,1]` and `[2,3]`, the latter marks (4,5) | HIT |

The rule interval's reflection is `[0,1]`; the fixed interval's reflection is
`[3,4]`. This orientation reversal is retained in the JSON rather than used to
erase the different actual multiplicities.

Input SHA-256: `ef29fd7c8e1d1565fa06367a92524f65e92c361305f73ad8cb6620d6248b9bbf`.
Prediction SHA-256: `f332ee4617574311c49e62536a6bcdeb618621f0b41f698743425ac8cd7144dd`.
The Checker used only the frozen selections and raw coordinates. Exact scorecard:
`unseen_linear_r2_budget1_scorecard.json`.

At full budget eight m4 separately reports a 6-versus-6 tie on this ruler; that
does not alter this budget-one result and is not counted here.

NEEDS: exhaustive replay of m4's prefix census before calling D=7 a global
prefix minimum within D<=15; this single-coordinate score establishes the hit
and miss, not minimality.

FOR THE OWNER: the smallest *inspection-count* failure now has a verified case:
one inspection, five marks, diameter 7, rule 0 versus fixed 1. It is a real
priority-order failure, but not fresh blind predictive evidence.
