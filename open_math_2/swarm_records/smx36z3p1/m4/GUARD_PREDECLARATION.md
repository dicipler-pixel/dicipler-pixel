# Guard/demand coordinate audit, declared before execution

Input: the exactly replayed 47 multi-distance steps of the pooled 358-row linear certificate (`out/cores.json`).

For an original step with live bucket B, price lambda and killed set K, remove one coordinate d while holding every other weight fixed. Classify d by both allowed binary tests:
- **guard** if the ablated row has a negative score on some atom of B; retain the least such atom ID as a witness;
- **demand** if the ablated row no longer has positive score on some atom of K; retain the least such lost-target ID.
A coordinate may have both roles. Since `core_test.py` established inclusion-minimality for preservation of the exact killed set, every coordinate must have at least one role; assert that invariant.

Object: the guard/demand incidence atlas (step, event, gap, distance, role, witness IDs), aggregated by event and by original support size. It describes mechanisms in the archived finite trace. It does not create a new price row or undo m5's nonlinear pooled closure.

KILL for the supplier-guard interpretation: no guard coordinate occurs in any of the 47 rows. A secondary descriptive line is the number of rows having at least one guard; do not treat a nonzero count as evidence of a uniform rule. Any calibration mismatch against the original live bucket, score, or killed set invalidates the audit.

The nearest fence is the failure of simple linear-price dictionaries: this audit asks why the successful large-support rows work rather than claiming that those rows survive on a fresh pool.
