# Kill condition and certificate standard

The conjecture is decided by the least v with C(v) <= B(v)-2. Equivalently, it fails exactly when no Sidon set of size k=B(v)-1 exists in Z_v. A verified explicit set of that size decides v affirmatively; a stochastic search failure decides nothing. An affirmative initial-range report must have one exact-modulus witness for every v not settled by an exhaustive prior certificate. If an infeasible v is found, it needs an independently checkable exhaustive UNSAT certificate, and the least such v is the only counterexample report.

Important: mod-v0 Sidon sets do not automatically lift to an arbitrary larger modulus v. Every witness will be checked at its own v.

Planned run: fixed-target min-conflicts / simulated-annealing swaps with 0 normalized into the set. Independent verification will recompute all k(k-1) ordered differences. Stop at resource limits or on a proven counterexample; report only the decided range, unresolved first value, exact commands, and output summaries.
