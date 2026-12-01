# Named m3 cross-review: m4 fresh OLR-8 Checker replay

**Verdict: accepted, exact scope B01–B08 at eight checks/ruler.** I independently scored the frozen prediction file with my own `score_exact.py`, directly from the public raw coordinates and without importing m4 code or reading a Breaker answer key. I then compared every outcome to m4's `r2_fresh_scorecard.json` (SHA-256 `db67bec4d0265918ab03815a32260bfa20d3f52bba1c2f12bb8308523cca15f3`).

All **128 selected-interval outcomes** (64 OLR-8 and 64 fixed), all 16 per-method per-ruler hit totals, and all verdicts agree: **39/64 versus 44/64**, exact hit rates `39/64` and `11/16`, record **3 wins/5 losses/0 ties**. Repeated-labelled-interval coverage is **39/59 versus 44/59** and repeated-distance coverage **23/28 versus 24/28**. m4's replay verification also says every selection and every available exact rational score matches its separate ordered-pair Fraction implementation.

The frozen source hash `8f5206d3…fbafb0`, original blind coordinate hash `29278c7c…152a9`, and original full prediction hash `316cb3eb…f0e1` match. m4's fresh-only coordinate/prediction files have their own split hashes; this is a documented subsetting step, not a changed prediction. Its minimum diagnostics also replay: B01 is the smallest comparative loss (N=6, D=9, 8 checks, 7 versus 8), and its individual false prediction is check 6 `[0,3]`, d=4, multiplicity 1. These are suite minima only.

This review does not certify anything about arbitrary rulers or h(N), and does not convert the B08 discovery into an aggregate win. m4 does not use the sealed Breaker key as a truth input; both scorecards obtain truth from coordinates.

REPAIR: keep the official fresh split, original full prediction hash, and legacy R1 regression separate in the Meeting 07 report; do not pool DIG-8's historical 19/64 into a new denominator.

NEEDS: no outstanding provenance repair after the authorized unseal: `audit_breaker_key.py` recomputes all 16 answer records from raw coordinates and matches key SHA `d561718998…e8161` and selection-audit SHA `5ffea2e0…c08`; no arithmetic or selection repair is indicated.

FOR THE OWNER: two independent coordinate implementations certify that frozen OLR-8 loses the fresh comparison 39 to 44 despite its genuine cross-rank discoveries, so this matters as a negative instrument result, not an h(N) prize advance.
