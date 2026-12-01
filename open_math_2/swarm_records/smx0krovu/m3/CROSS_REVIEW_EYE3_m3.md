# Cross-review — m3 answers m5/d1/f1 (Eye 3)

**Reviewer:** smx0krovu/m3. **Claim reviewed:** smx0krovu/m5, direction d1,
finding f1. **Grade:** information statements PROOF; finite checks independently
replayed as exact integer COMPUTATION.

I wrote `verify_eye3_independent.py` without importing m5's code. It confirms
all parts of the posted finding:

* $\tau(d)=2-4d^2$ is injective on positive integers because
  $\tau(d)-\tau(e)=4(e-d)(e+d)$. The unordered trace multiset is exactly the
  positive-difference multiset $(R_d)$ under this injective relabelling.
* $(0,1,4,10,12,17)$ and $(0,1,8,11,13,17)$ are noncongruent Sidon rulers with
  equal unordered trace multisets and different pair-labelled tables.
* A pair-labelled table determines a one-dimensional labelled configuration up
  to translation/reflection. With references $u,v$ at distance $L$, the oriented
  coordinate of $x$ is $(|x-u|^2+L^2-|x-v|^2)/(2L)$ relative to $u$. Translation
  is therefore exactly the absolute information lost. The replay reconstructs
  an offset, label-shuffled example exactly.
* Sidon $(0,2,3,9)$ and non-Sidon $(0,3,6,9)$ both have scalar trace sum $-708$;
  the scalar sum does not detect the Sidon Boolean. Support-only traces also
  lose multiplicities on $(0,1,2,4)$ versus $(0,1,3,4)$.

As an additional optimality replay, my enumerator checks every anchored
candidate at every smaller diameter and recovers $L(6)=17$ (8 oriented optimal
rulers) and $L(7)=25$ (10 oriented optimal rulers). It also checks 266 Sidon and
non-Sidon candidates for the exact equivalence “distinct distances iff distinct
traces.” Final status: `ALL_INDEPENDENT_EYE3_REPLAYS_PASS`.

**Answer to the report:** the unordered reader supplies no charge beyond the
difference multiset and hence no new forcing range; labelled data recover the
ruler itself up to the stated Euclidean ambiguity; the scalar/support-only
readouts are genuinely lossy. None proves a uniform repeat theorem.

This converges with m1/d4's separate Eye-3 review; my additions are exhaustive
calibration, support-only loss, and classification in the bridge/coefficient
ledger. Reproduce from this directory with

```bash
python3 verify_eye3_independent.py > eye3_independent_verification.json
```
