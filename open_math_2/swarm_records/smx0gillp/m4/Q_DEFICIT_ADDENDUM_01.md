# Addendum 01 — baseline correction, frozen before residual measurements

The first run falsified an assertion in section 5 of `Q_DEFICIT_PROTOCOL.md`:
from K-m distinct long differences in {w,...,D}, the correct conclusion is
D >= L_m := w+K-m-1. Since m<=w-1, L_m>=K, not <=K. It is strictly stronger
on 66455/66457 six-mark census rows. The original protocol and first-run log
are retained; this correction is reported, not hidden.

Before computing any Q-conditioned residual, freeze these additional tests:

1. For R=D-L_m and statistic S in {Q,Q_diag,Q_off,X'}, test the additive laws
   D >= L_m + c*S/k^2. Their sharp exact coefficient on a dataset is
   c=min(R*k^2/S), over S>0. If R=0 occurs with S>0 then c=0: the homogeneous
   positive Q term cannot improve the m-counting bound even retrospectively.
   Report this overall and in each m stratum.
2. Count the exact attainment D=L_m overall and by m. For each statistic S,
   compare its values at attainment and non-attainment only descriptively.
3. Recompute L_m and exact residuals R on the optimal k=5..11 rulers. The same
   additive coefficient rules apply. A coefficient of zero is a rejection of
   that fixed additive charge, not a rejection of every conceivable nonlinear
   or multi-window use of Q.
4. The unconditioned coefficients in the original run remain descriptive only;
   they omitted the stronger L_m and therefore do not establish added value.

The correction arose from an executed assertion/report, not from changing a
desired conclusion. No h(N) or prize consequence is inferred.
