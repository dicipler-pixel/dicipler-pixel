# Q-deficit protocol (frozen before response measurements)

Owner: m4, Front 4. 2026-11-28. No h(N), prize, optimality-redo, or priority claim.

## Definitions

For a sorted ruler A=(a_0,...,a_{k-1}), D=a_{k-1}-a_0 and integer w,
B_ij=1 iff i<j and a_j-a_i<w. C=BB^T-B^TB, Q=sum_ij C_ij^2,
Q_diag=sum_i C_ii^2, Q_off=Q-Q_diag. m=sum_ij B_ij and
T=sum_{i<j}(j-i)B_ij. Delta=k(k^2-1), X'=Q-12T^2/Delta.
Edges use strict distance < w; integer floor widths use isqrt(k^3).
The split excess is X_diag=Q_diag-12T^2/Delta, hence X'=X_diag+Q_off.
All these quantities are computed from scratch in Python integers/Fractions.
A bitset implementation and literal dense-matrix implementation must agree.

## Frozen tests

1. EXACT IDENTITIES. Verify Q=Q_diag+Q_off, trace Lambda C=-2T,
   X_diag>=0, the full-window formulas, Sidon distinct differences, and the
   (A,B) width-5 controls Q=14,4. Exhaustive census counts must be
   329108 candidates and 66457 reflection-normalized six-mark rulers,
   15<=D<=40, at fixed w=14=isqrt(6^3).

2. DIAMETER-INVARIANCE FENCE. For each k=5..11, retain the first k-1
   marks of the supplied optimal ruler and choose a sufficiently remote final
   mark, isolated in B(w). Translating only that final mark by t preserves
   B(w), hence m,Q,Q_diag,Q_off,T,X', for every t>=0. All but finitely many t
   give a Sidon ruler; emit explicit verified examples. Also record that if
   B(w) is connected then D<(k-1)w. Repeat at relative widths rho*D for
   integer dilation t*A. This tests whether Q determines or can upper-bound D;
   it is NOT misreported as an impossibility proof for every Q-based lower bound.

3. LOWER-ENVELOPE TESTS, not proofs of laws. Freeze the normalized candidates
   R_Q=D*k^2/Q, R_diag=D*k^2/Q_diag, R_off=D*k^2/Q_off (undefined parts NA),
   and R_X=D*k^2/X'. For any law D>=c Q/k^2, the largest universal c over a
   dataset is min R_Q; analogously for the other candidates. Report argmins
   and values on (i) the complete census and (ii) optimal k=5..11, both before
   and after stratifying by m on the census. Also report Spearman(D,Q | m)
   only as a diagnostic, not as a bound. No exponent is selected after looking
   at residuals: both Q and X' have full-window scale k^4.

4. NEAR-EXTREMAL TRANSFER. Freeze optimal-reference diameter D*_k from the
   supplied RULERS_01 k=5..11 rows (credited source, not re-proved here).
   Compute ratios of the lower-envelope coefficients on optimal rulers to the
   exhaustive k=6 coefficients, and exact Q/split/X'/m/T rows. A coefficient
   collapse of several orders, zero/NA components, or a wrong monotonic
   envelope rejects the corresponding simple normalized charge.

5. NEGATIVE CONTROL. For each census row, the exact integer counting bound
   D>=K=k(k-1)/2 and the one-window bound D>=w+K-m-1 are computed. Since Sidon
   gives m<=min(K,w-1), the latter cannot improve D>=K; this is reported as a
   baseline that Q must beat to count as new charging information.

## Missing owner data

REVERSED_Q_v1.csv, its replicate, and REVERSED_Q_01.py are not present in the
local Drive mirror. They are not guessed. Fresh computations use raw marks;
Front 1 owns the independent reversed-correlation replay.
