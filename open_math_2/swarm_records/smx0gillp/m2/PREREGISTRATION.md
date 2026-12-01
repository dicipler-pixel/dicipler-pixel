# Frozen test — α3 budget scaling (28 Nov 2026)

No result table was generated when this file was written.

## Objects

For a Sidon seed A with diameter D, right offsets J={1,...,w}, and
C_R(A,w)=max{|B|:B subset D+J, A union B Sidon}, define
α_s(A,w)=max{|B|: every at-most-s-mark subfamily of B gives a Sidon union}.
Sidon is tested by distinct unordered pair sums, doubles included (equivalently,
distinct positive distances between distinct marks). N for the full-window
experiments means W_N={0,...,N-1}.

## Frozen hypotheses and tests

H1 (fixed-k numerical fence). For A={0,D}, w=D-1, the upper-half offsets
B subset {floor(w/2)+1,...,w} are 3-compatible exactly when B has no 3-term
arithmetic progression. A Behrend digit construction therefore gives
α_3(A,w) >= w^{1-o(1)} (with an explicit finite lower bound at every tested D),
whereas C_R=α_4 has the elementary O(sqrt(D)) upper bound from counting all
positive distances in [0,D+w]. If the direct checker finds any forbidden
singleton, pair, or non-AP triple in such a shifted AP-free B, H1 is false.

H2 (local-certificate row fence). For the same family, the only minimal
pair rows are {j,2j}; every minimal triple row is either {a,a+d,a+2d}
or {a,b,a+b}, a<b. Their exact counts, after deleting triples containing a
pair row, are respectively E2=floor(w/2) and
E3=2*floor((w-1)^2/4)-2*floor(w/3)-floor(w/4).
The script generates the edges independently by direct sum tests for
D<=80 and compares these formulas. For every fractional dual certificate
using these rows plus x_j<=1, each nonzero row covers at most three candidate
variables, so support >= ceil(w/3). This is a support lower bound, not a claim
that the available row count E2+E3 is minimal.

H3 (LP test). HiGHS will be used only to propose dual weights. Every reported
weight will be converted to an exact Fraction and independently checked for
nonnegativity, coverage u_j+sum_{E contains j}y_E >= 1, and its exact objective.
No floating objective is a certificate. Raw E2+E3, nonzero row support, and
nonzero upper-bound weights will be reported separately. A time-limited CP-SAT
value is reported only on OPTIMAL status; a feasible incumbent is only a lower
bound.

H4 (scope test). Full-window measurements use candidate sites throughout
W_N, not merely right additions. Required-seed diagnostics use k_seed=floor(sqrt(N))
when enough marks are available, with deterministic prefix, suffix, and evenly
spaced subsets frozen before seeing α3. These measurements cannot prove or
refute an all-seed asymptotic statement.

## Interpretation fixed in advance

* A fixed-k polynomial lower bound on α3 kills only an unqualified uniform-in-k
  O_epsilon(N^epsilon) budget. It does not settle the open regime k~sqrt(N).
* Since α_4=C_R exactly and α_s=C_R for every s>=4, α4 is the last arity level;
  calling it a new relaxation would be wrong. A seed-uniform subpolynomial α4
  bound in the full-window k=floor(sqrt(N)) regime is equivalent to the desired
  capacity statement, not an easier empirical consequence.
* Finite fits are descriptive only. No h(N), prize, asymptotic optimality, or
  priority claim will be made.
