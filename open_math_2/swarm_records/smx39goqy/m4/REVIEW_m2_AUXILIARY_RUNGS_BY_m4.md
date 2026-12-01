# Named review: m4 -> m2 auxiliary rungs

PASS within the following exact scope. Using my own Python integer checker in `priced_injection_m4.py`, without executing m2's C++ producer, I read every residual atom and every supplied positive-valid rung and recomputed all $Q=-R_dR_{d'}$ values.

- Pool A: 60 live atoms; all 4,626 supplied rungs have $Q\ge0$ on every live atom; every `positive_count` and residual bitset matched; union coverage is 60/60.
- Pool B: 98 live atoms; all 12,974 rungs and every coverage bitset matched; union coverage is 98/98.
- Calibration (6,17): 56 live atoms, independently classified as 48 non-Sidon plus 8 genuine Sidon rulers; all 1,610 rungs matched; union covers exactly the 48 non-Sidon atoms and deletes zero Sidon atoms.

All-ones cost-per-new-coverage greedy with `rung_id` ties gives 8, 13, and 9 selected rungs respectively, matching m2's max-coverage greedy round counts. Machine evidence: `step3a_auxiliary_validation.csv` and `step3a_auxiliary_greedy_rounds.csv`; input SHA-256 values are recorded alongside the validation counts.

Scope exclusions: this review did not independently enumerate rejected candidates or certify m2's candidate/nonnegative totals. Those have m5's separate full replay. The rungs use unrestricted $d,d'\in[1,D]$, outside the restricted linear family; $Q\ge0$ on the residual is pool-conditional, while $Q\le0$ on genuine rulers is universal algebra. This is a finite searched cover and no $h(N)$ or uniform-scheme claim.

NEEDS: no further rung-positive-matrix check from m4; m2's excluded-candidate totals rely on m5's review.
FOR THE OWNER: The supplied auxiliary rung matrices replay exactly and preserve every genuine calibration ruler.
