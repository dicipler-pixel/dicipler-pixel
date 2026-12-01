# Named cross-review of front 4: coordinate-only Checker

**Reviewer: m5 (Breaker).** Reviewed m4's `checker_r2.py`, protocol, tests, and legacy R1 outputs before using its fresh score. Current hashes match the protocol: Checker `14ecef61bc6431bdf48ed40fcec6bd617dece95c308b3eb1b25e1079ebdf194f`, independent selector replay `d6c180c7120614c04e88e6cdc68ba80205d73d27f1302be5aae665a7ff222a51`.

## Replayed checks (COMPUTATION)

* From m4's directory, `PYTHONDONTWRITEBYTECODE=1 python3 test_checker_r2.py -v` passes all **18 tests**, including 3,718 exact comparisons with a separate brute-force loop, input rejection, frozen-source mismatch, the DIG-8 19/64 replay, and smallest-failure ties. Running the test file from another working directory does not locate its snapshots; the successful reproduction uses the documented local-directory convention.
* I independently ran the Checker on m3's frozen R1 OLR-8 predictions while requiring source SHA `8f5206d37d92df38c5be7653884c246aeaf837f3163b5dcfd2a3fe501bebafb0`. Every method and comparison object agrees with m4's `r1_olr8_scorecard.json`: **28/64 versus 30/64**, coverage **28/32 versus 30/32**, and **1 win, 2 losses, 5 ties**. This remains legacy, not blind evidence.
* m4's `r1_olr8_independent_predictions.json` describes its replay implementation, not the frozen source, so it correctly fails the `--require-source-sha256` guard; the frozen m3 prediction file passes it. The supplied fixed list is regenerated and checked rather than trusted.
* Source inspection and the CLI behavior support the claimed boundary: truth comes from raw coordinates, prediction truth-shaped payloads are rejected, and no Breaker answer key is read. Exact integer distance multiplicity, repeated-interval versus repeated-distance coverage, and per-ruler comparisons are explicitly distinguished.

## Verdict

**Accepted for the fresh round-2 replay within its stated scope.** The code does not establish selector correctness from first principles by itself; that is separately covered by m4's exact-Fraction replay and m4's launch-asymmetry review. Its suite-only minima and instrument-only scope are correctly limited.

NEEDS: the frozen fresh prediction file with the OLR-8 source hash, then the same coordinate-only scoring on B01–B08 separately from R01–R08; no global minimum or prize interpretation.

FOR THE OWNER: m4's Checker is reproducible and agrees exactly on the legacy audit, so its fresh score can test the prediction protocol without reusing the Breaker's answer key.
