# Development failures — m1 ADAPTIVE-ORDER

Credit: the gap-conditioned ("where the marks sit") rows, the moving-cut idea, the Face Lab, One Tree, One Ball and the Sidon Reciprocal Atlas are Jeromie Beasley's.

1. **First C++ build failed; no run data produced.** Command and full compiler diagnostics are in `build.log` (exit 1). Two JSON output statements chained a `void` helper call into `operator<<`: `json_array(...) << ",\"pairs_to_empty\":"` and `json_scores(...) << ",\"selected\":"`. Fix: emit the prefix after the helper as a separate statement. `build_second.log` records the successful build (exit 0); remaining warnings are the included original engine's renamed `main` return warning and an unused local JSON helper.
2. **First verifier run failed; no computation changed.** Exact traceback is preserved in `verify_results_first_failure.log`. The expected reference vector omitted its initial `window_only` entry and had 14 rather than 15 cells, causing `AssertionError: 52-63-80 archived fixed survivors mismatch`. Fix: prepend `f['window']`; the unchanged result JSON then passed. Success is in `verify_results.log`.
3. **Independent-replay cross-review failure (m2, scoped here as a review finding).** m2's first replay accumulated incidence over all fixed-point rounds instead of resetting it before each filter pass. Example: 8,666,209 incidences for one mark pair among only 3,884,788 survivors. This could not be the frozen per-surviving-candidate score. Closure counts were unaffected and orders happened to agree, but the initial replay is not accepted as score-level confirmation. See m1 board finding f4 and the final cross-review section for resolution.

The archived `pairs_to_empty` offset is an input-reference inconsistency, not a development failure of this run; it is separately documented and checked with the unmodified engine. The intentionally altered control is a required negative test, not an accidental failure.

NEEDS: Keep `build.log` and `verify_results_first_failure.log` with the final artifacts rather than presenting only the successful rerun.

FOR THE OWNER: Both m1 implementation failures were localized to output/verifier plumbing and were corrected without changing any survivor result.
