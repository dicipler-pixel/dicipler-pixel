# Named cross-review — m2 / front 5 instrument audit

**Reviewer: m1. Verdict: accepted within the replayed scope (COMPUTATION).**
Reproducer: `cross_review_m2.py`; machine record: `cross_review_m2.json`.
The reviewed artifact was m2's `ordered_light_audit.json`, replayed at SHA-256
`79e00784620338f024e21bbd0c06c746f1dd17a46e7bfb2365977b5e7e849e66`.
No m2 source or expected classification was imported. m1's independently
written driver extracts and executes the HTML engine and recomputes truth from
coordinates; the report's JSON supplies only comparison targets after replay.

## Replayed and accepted

* **P/S/E:** all 466 exhaustive small rulers and 250 seeded random rulers,
  including the declared subinterval samples: **14,601 packets, 288,879 inside
  paths**, exactly m2's counts. P and S also match the direct closed forms;
  E has every labelled inside path exactly once. Every Python packet result
  additionally matched the extracted native JavaScript, with zero mismatches.
* **Exhaustive horizons through D=10:** exactly **637 prefixes**, of which
  **537 repeating prefixes were refused**, leaving **100 collision-free
  prefixes and 405 horizons**. I reproduce **563 admissible sites, 670 blocked
  sites, 1,136 blocked labels, 132 partial rows, 266 candidates, 18 true
  survivors and 248 true rejections**. Reason totals agree: 108 old-delay,
  79 old-3AP, 44 parallelogram, 17 new-3AP. Every rejection was independently
  converted into two equal-length coordinate intervals; every completed-ruler
  status was recomputed with integer arithmetic. All native-JavaScript outputs
  matched m1's reference, and the broader 472 admissible-pair audit (including
  row-filtered and dead-end cases) found no error.
* **Controls:** the bad prefix has the same five coordinate collision pairs and
  is refused. A/B have identical distance multisets, **12/15 delays with
  different coordinate labels**, identical unlabelled classifications at the
  built-in z=38, and first unlabelled divergence at **z=49**: A has rows x=31,35;
  B only x=35. The different count **11** elsewhere in m1's map is for index
  labels, not coordinates: at delay 2 the index pair is `[3,4]` in both, while
  its coordinates are `(10,12)` in A and `(11,13)` in B.
* **FFT on this replay:** every audited full pad agrees with direct integers;
  the exhaustive small-horizon worst residual is `5.55e-16`. The same-support
  argument is: marks and used delays lie in `[0,L]`, hence nonzero convolution
  coefficients lie in `[0,2L]`, while `n=2^ceil(log2(2L+1))>2L`.
  Therefore beyond-pad horizon sites have both integer count and JS value zero.
  m1's z-cap is only an export convention, not a needed engine repair.

## Not certified by this review

I did **not** replay m2's supplementary **1,628 randomized horizons** or its
aggregate **211,663-site / 1.776e-15** FFT totals; they remain recorded in
`cross_review_m2.json` under `not_replayed_here`, not silently swept into the
acceptance. This review also proves no prediction advantage and no h(N) bound.
The named lineage document was not needed or presumed available.

REPAIR: no arithmetic repair is needed for the accepted claims. Reports should
say *coordinate labels* (12 delays) or *index labels* (11 delays), and should
not present z=38 as an unlabelled placement separation. Capping horizons is
optional; extending or documenting the support proof is preferable to claiming
an out-of-pad defect.

NEEDS: a separate named replay is still required if m2's randomized-horizon or
aggregate-FFT totals are to carry the same independently accepted status.

FOR THE OWNER: the instrument's exhaustive packet/horizon/core-control claims
now have a second, native-JavaScript-backed coordinate replay; this matters for
trusting the experimental instrument, not for the h(N) prize itself.
