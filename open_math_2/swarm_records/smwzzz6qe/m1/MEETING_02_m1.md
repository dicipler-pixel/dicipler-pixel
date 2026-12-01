# MEETING-02 m1 — pair-slot at k=11: exact cells D=55,60; open D=65,70

## Outcome

**PROOF / exact finite COMPUTATION:** the ordinary + unconditioned pair-slot model is infeasible at **(k,D)=(11,60)**. A nonnegative integer certificate with total price 9993 has score at least **1151** on **every one of the 12,565,671,261 ordered configurations**. This was checked without support filtering or symmetry reduction, and independently repeated on one representative of every reflection orbit. The exact total-price-one margin is

    1151/9993 = 0.115180626438507... .

A second exact certificate excludes the model at **(11,55)**: minimum **223,114,725,802**, total price **10^12**, checked on all **2,658,968,130** reflection representatives. Its normalized margin is **111,557,362,901/500,000,000,000 = 0.223114725802**.

Neither statement is a model-threshold claim: pair-slot feasibility monotonicity was not proved here, and D=56,...,59 were not exhaustively checked. No k=11 true-optimum statement follows from these two cells alone.

**Not solved:** D=65 and D=70. The D=65 exhaustive replay was killed by the one-hour command limit before emitting a final count/minimum, so its positive local-search scores are not a certificate. At D=70 the restricted floating search had not converged. There is no claimed D=65/D=70 exclusion or feasible law.

## 1. Model and certificate proof — PROOF

For an ordered atom 0=x_0<...<x_10=D, let R_d count its pairs at physical distance d. The rows are

    R_d-1                  (1<=d<=D),
    R_d+R_e-R_d R_e-1      (1<=d<e<=D).

The second expression is -(R_d-1)(R_e-1). On a Sidon atom each R_d is 0 or 1, so this expression is at most zero pointwise: it is -1 exactly when both slots are empty and zero otherwise. The model allows arbitrary probability laws on all ordered atoms and imposes nonpositive expectation on every row. Non-Sidon atoms are included in both the model and the scans; positivity is not assumed atomwise for the rows away from Sidon atoms.

Let u_d and q_de be the nonnegative integers in the certificate. Define

    S(A) = sum_d u_d(R_d-1)
           + sum_(d<e) q_de(R_d+R_e-R_d R_e-1).

The exhaustive computation proves S(A)>=1151 at D=60 (respectively >=223,114,725,802 at D=55). If a feasible probability law existed, every nonpositive row would give E[S(A)]<=0, whereas exhaustive positivity would give E[S(A)]>0. This contradiction proves model infeasibility at those cells. Floating LP output played no role in this implication.

## 2. Exact replay data

| k | D | ordinary active | pair active | total integer price | configurations touched | scores evaluated | exact minimum | normalized margin |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|11|55|29|49|1,000,000,000,000|5,317,936,260|2,658,968,130 (canonical)|223,114,725,802|223114725802/10^12|
|11|60|32|70|9,993|12,565,671,261|6,282,847,506 (canonical)|1,151|1151/9993|
|11|60|32|70|9,993|12,565,671,261|12,565,671,261 (full)|1,151|1151/9993|

The D=60 argmin is

    (0,2,6,16,25,28,37,43,54,58,60).

The D=55 argmin is

    (0,2,6,15,22,27,32,40,49,53,55).

Python arbitrary-precision recomputation from the definition of R_d gives exactly the reported score at both argmins and at their reflections. `certificate_audit.json` records these checks, counts, active-row totals, exact margins, and hashes.

### Reflection reduction — PROOF + cross-checked COMPUTATION

Reflection preserves every R_d, hence every ordinary and pair-slot score. No row mirroring or reflection-symmetrized law is needed. The canonical predicate chooses one orientation, retaining equality orbits.

For k=11 there are nine interior marks. At even D, a reflection-fixed set has the central mark D/2 plus four pairs selected from (D-2)/2 mirror pairs. Thus, with N=C(D-1,9),

    fixed = C((D-2)/2,4)     (D even),       fixed = 0 (D odd),
    representatives = (N+fixed)/2.

At D=60 this is (12,565,671,261+C(29,4))/2 = (N+23,751)/2 = 6,282,847,506, exactly the scanner count. The full D=60 run is the decisive unreduced check and agrees in minimum and argmin.

The machinery was also tested at (9,43): my full and canonical scans both gave minimum 803, and a separately compiled copy of m4's direct `quadratic_verify_exact.cpp` independently gave 803 on all 26,978,328 configurations. Logs are `check_9_43_full.out`, `check_9_43_canonical.out`, and `independent_9_43_full.out`. This is the required small-cell unreduced control, not a new (9,43) result.

### Integer overflow scope

The final `pair_stream.cpp` uses signed 64-bit scores, not floating point. With M=C(11,2)=55, every R_d lies in [0,M]. A uniform absolute bound on the sum of all ordinary and pair-row terms is mass*(M+1)^2. The verifier computes and checks this bound before scanning. At D=60 it is 31,338,048; at D=55 it is 3,136,000,000,000,000, both far below int64 range. Python checks use arbitrary-precision integers. m4's independent small-cell verifier uses signed `__int128`.

## 3. Search provenance — floating COMPUTATION only

m15's low-collision atom generator supplied initial pools. A sparse dual LP (SciPy/HiGHS) proposed nonnegative prices, and a steepest single-mark local separator proposed new columns. Dropping low-score search columns changes only the search pool, never the exact verifier's domain. Decimal `ROUND_HALF_EVEN` generated integer proposals at several scales; `rounding_panel_11_60.out` scores those proposals with exact Python integers on the saved pool. Coarse scale 10^4 reduced the D=60 certificate to 32+70 nonzero rows while retaining a large positive margin.

Search records (not global optimality claims):

| D | last restricted floating z | local status | exact status |
|---:|---:|---|---|
|55|0.22333570701023492|no fresh atom in final local round|integer canonical certificate passed|
|60|0.11642096015829023|no fresh atom in final local round|integer full and canonical certificates passed|
|65|0.029220882424315087 (round 29, iteration cap)|still finding fresh atoms|proposal timed out during exhaustive replay; UNSOLVED|
|70|0.00168648181095805 (round 11)|877 fresh violated atoms in last round|no exhaustive certificate attempt after nonconvergence; UNSOLVED|

For D=65, after integer rounding, a 5,000-restart local search visited 16,083 states and found best score 268 and no negative scores. This is deliberately not promoted to an exclusion. `integer_local_11_65.out` and the nonconverged `scg_11_65_log.jsonl` preserve the distinction. `timeout_11_65.txt` records the 3,600-second incomplete run.

The D=55/D=60 normalized margins are certificate data at two isolated D values. They are not a fit, monotone margin law, or asymptotic estimate.

## 4. Artifacts and reproduction

Core proof inputs and outputs:

- `integer_prices_11_60_q10000.txt`; `exact_11_60_full.out`; `exact_11_60_canonical.out`.
- `integer_prices_11_55_q1e12.txt`; `exact_11_55_canonical.out`.
- `pair_stream.cpp`: exhaustive direct-R_d integer scorer, full/canonical.
- `audit_certificates.py`; `certificate_audit.json`: independent Python integer schema/count/argmin audit.
- `verify_independent.cpp`; `independent_9_43_full.out`: m4 direct verifier and executed small-cell control.
- `check_9_43_full.out`; `check_9_43_canonical.out`.
- `SHA256SUMS`.

Search-only sources and raw tables are retained: `gen_atoms.cpp`, `pair_cg_scipy.py`, `pair_local.cpp`, `round_prices.py`, `rounding_panel.py`, `rounding_panel_11_60.out`, `rounding_panel_11_65.out`, `scg_11_{55,60,65,70}_driver.out`, `scg_11_{55,60,65,70}_log.jsonl`, and associated pool/price files. Earlier search implementations are also retained but are not part of the proof chain.

Main replay (about 25 minutes on the recorded four-thread VM):

    bash reproduce.sh
    python3 audit_certificates.py

Credit: pair-slot rows, the original exact verifier, and the (9,43) reference certificate are m4's (`smwzuxrns/m4`). The low-collision atom generator is m15's (`smwzuxrns/m15/scripts/gen_atoms.cpp`), copied with its script header. This run's k=11 certificates, full/canonical D=60 scans, D=55 scan, rounding panel, search implementation, and Python audit were produced here. No 13-mark/D=105 enumeration was run or extended. No h(N), prize, or priority claim is made.
