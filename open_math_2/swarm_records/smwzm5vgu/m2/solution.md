# Finite one-charge semantics and its coefficient fence

**Status.** The finite cover and nesting argument below are PROOFS for every integer Sidon ruler and all nonnegative finite scale weights. The structured-profile evaluations are exact COMPUTATIONS. The global optimum over scale distributions with atoms is **UNKNOWN** here. No exponent improvement is claimed.

## 1. Verification and kill conditions

Before extending the audit, I ran `replay2.py`, obtaining the exact ceilings 57,909 at `(k,U)=(256,24)`, 16,274,370 at `(4096,99)`, and the exact continuum value `C^2=(2+sqrt(3))/4`. `dense_replay.py` passed all 38,178 dense scale tests and 21 tests on the 16-mark diameter-205 ruler. `weighted_replay.py` passed its 12 certificates and three exact profile checks. `packet_controls.py` found 66,457 normalized sideway-reduced six-mark rulers, exactly 31 homometric pairs, the hard A/B extension counts `(c1,c2)=(9,0)/(9,1)`, and B's unique compatible pair `{-6,34}`.

The kill condition for the packing test was a counterexample to the simultaneous omitted-length charge or endpoint telescoping. `finite_ledger.py` instead passed 4,094 exhaustive length sets and 256,327 endpoint identities. The kill condition for the proposed cover was a violation of any fixed-scale fractional packing bound, frontier cost bound, or final coupled inequality. `one_charge_check.py` passed 138 exact rational component certificates, covering every member of the 31 pairs, both hard controls, and the diameter-205 ruler with two weight profiles at each `U=3,...,8`.

## 2. Exact packing ledger

Let `L` be a set of `M` distinct positive integer lengths, `I=[1,M]`, `Z=I\L`, and `X=L\I`. Put

`P=sum(L)-T(M)`, where `T(M)=M(M+1)/2`.

Then `|X|=|Z|`, every `x in X` is at least `M+1`, and cancellation gives

`P=sum(X)-sum(Z) >= |Z|(M+1)-sum(Z) = sum_{z in Z}(M+1-z)`. (1)

Consequently, for any set `R` of positive actual lengths disjoint from `L`,

`P >= sum_{d in R}(M+1-d)`. (2)

No positive-part truncation is needed on the left: terms with `d>M` are nonpositive. More generally, if `0<=alpha_d<=1`, then

`P >= sum_{d in R} alpha_d(M+1-d)`. (3)

Indeed, low slots have nonnegative charge and coefficient at most one; high lengths have nonpositive charge and nonnegative coefficient. The right side is bounded by the unreweighted low-slot charge in (1). This is exactly the fractional-cover statement, not only an integral disjoint-block statement.

These finite-set statements and the two-scale budget algebra are machine-checked in `SidonLedger.lean`; `lean SidonLedger.lean` exits successfully. In particular it includes `fractional_omitted_length_charge` and `two_scale_from_budgets`.

## 3. A precise location-labelled one-charge LP

For marks `a_1<...<a_k`, let `D=a_k-a_1`, fix `U<=k/2`, and use the audit's

`M_t=kt-T(t)`, `P_t=S_t-T(M_t)`, `E_t=T(t)D-S_t`, `Q_t=P_t+E_t=T(t)D-T(M_t)`.

Also put

`L_m=(a_m-a_1)+(a_k-a_{k-m+1})`, `E_u=sum_m (u-m+1)_+L_m`.

A located pair `e=(i,m)`, `1<=i<m<=U`, denotes both

`d^L_e=a_m-a_i` and `d^R_e=a_{k+1-i}-a_{k+1-m}`.

Its gap is `g(e)=m-i`. The two endpoint halves are disjoint because `U<=k/2`. Give every such pair a variable `z_{t,e}` for every scale `1<=t<g(e)`. For `w_t>=0`, define

`G_m=sum_{u=m}^U w_u(u-m+1)`.

The **one-charge polytope** `Z_1(w)` consists of nonnegative `z` satisfying

* one charge per physical distance: `sum_t z_{t,e}<=1` for every `e`;
* endpoint supply: `sum_{t,i} w_t z_{t,(i,m)} <= G_m` for every `m`.

The **repeated-charge polytope** `Z_rep(w)` replaces the first constraint by `z_{t,e}<=1` and retains the second. Thus `Z_1(w)` is a subset of `Z_rep(w)`. The fractional one-charge constraints are a relaxation of choosing disjoint integral block pairs.

**Finite coupled inequality (PROOF).** For every ruler and every `w>=0`,

`sum_t w_t Q_t >= 2 max_{z in Z_1(w)} sum_{t,e} w_t(M_t+1)z_{t,e}`. (4)

The same statement holds with `Z_rep` in place of `Z_1`.

Proof. At a fixed scale `t`, Sidonicity makes all selected left/right lengths distinct, and all have gap greater than `t`, so they are omitted from that scale. The prefix/suffix locations also prevent repetition within a scale. Apply (3) separately to every physical length, with coefficient `z_{t,e}`, multiply by `w_t`, and sum over locations:

`sum_e w_t z_{t,e}[(M_t+1-d^L_e)+(M_t+1-d^R_e)] <= w_tP_t`.

At frontier `m`, `d^L_e+d^R_e<=L_m`. The endpoint supply constraint gives

`sum_{t,e at m} w_tz_{t,e}(d^L_e+d^R_e) <= G_mL_m`.

Summing and using `sum_tw_tE_t=sum_mG_mL_m`, then adding the packing inequalities, cancels all length terms and leaves (4).

## 4. Nesting already forbids an improvement

Let `R_1(w)` and `R_rep(w)` denote the two maxima in (4). Since `Z_1(w)` is contained in `Z_rep(w)`,

`R_1(w)<=R_rep(w)` for every `w>=0`.

Write `A(w)=sum_tw_tT(t)` and `B_0(w)=sum_tw_t(T(t)k^2-T(M_t))`. Solving (4) for `D` gives

`D >= k^2-(B_0(w)-2R(w))/A(w)`.

A smaller reward gives a weaker diameter lower bound. Hence, after optimizing scale weights and taking the same asymptotic normalization as the audit, the one-charge diameter-deficit coefficient is **at least** the repeated-charge one. The audit proves that the infimum of the repeated-charge cardinality coefficient is

`C_rep=sqrt(2+sqrt(3))/2=0.965925826...`.

Therefore

`C_1 >= C_rep > 0.945`.

So the one-charge restriction alone cannot beat the barrier and cannot reach COT's 0.945. This conclusion does not depend on a simultaneous-saturation configuration: location labels do not evade the finite LP nesting. Any improvement would require a genuinely new joint packing/order inequality, not just one-charge allocation in (4). The exact infimum over atomic profiles and the binary-saturation question itself remain outside this proof.

## 5. Structured bounded-density profiles: exact degeneration

Use the audit normalization `U~ell*sqrt(k)`, `w_t=U*nu(bin_t)`, with `nu` having a bounded density. Then `w_t=O(1)`. Also `M_t+1<=kU+1`, and the one-charge constraints imply `sum_t z_{t,e}<=1` at each of the `O(U^2)` located pairs. Consequently the one-charge reward satisfies

`R_1=O(kU^3)`, whereas the repeated-charge leading reward has order `kU^4`.

Since `A(w)=Theta(U^3)`, the one-charge reward changes `D` only at order `k`, and after inversion changes the cardinality bound only at `O(1)`. Thus its normalized limiting reward is `F_1=0`. The audit coefficient formula remains valid as **bookkeeping**, with `F` replaced by the actual limiting one-charge reward; its repeated-charge evaluation and sharp variational attainment do **not** carry over.

For bounded densities the limiting coefficient is therefore

`C_1^2 = S_1S_3/S_2^2 >= 1`, (5)

by Cauchy--Schwarz `S_2^2<=S_1S_3`; a non-atomic density gives strict inequality. Here `S_j=integral s^j d nu`.

For the tail-density family `d nu=p(1-s)^(p-1)ds` on `[0,1]`, beta integrals give

`S_j=j!/(p+1)_j`, so `C_1^2=3(p+2)/(2(p+3))`.

At the repeated-charge optimizer `p=sqrt(3)`, exact simplification gives

`C_1^2=(3+sqrt(3))/4 = C_rep^2+1/4`, and `C_1=sqrt(3+sqrt(3))/2 = 1.0876638735805...`.

This is a COMPLETE exact result for bounded-density profiles. Atomic profiles can retain leading-order one-charge rewards, so (5) does not apply to them; their global optimum remains UNKNOWN. No result here supplies the requested sub-`k^(3/2)` diameter defect.

## Files

* `SidonLedger.lean`: Lean proofs of the finite and fractional packing ledgers and two-scale budget algebra (prefix geometry itself is not formalized).
* `finite_ledger.py`: exhaustive exact finite checks.
* `one_charge_check.py`: exact rational finite certificates for the location-labelled cover.
* `bounded_profile.py`: exact beta-moment and bounded-density coefficient checks, including the `p=sqrt(3)` evaluation.
* `replay2.py`, `dense_replay.py`, `weighted_replay.py`, `packet_controls.py`: reproduced packet controls.
