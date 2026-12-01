# Target A — independent statement audit (written before reading builder Lean)

## Source and exact ranks

Source: `/tmp/v15.txt`, lines 2730–2738 and 2766–2776, with the direct calculation at lines 3186–3193. The retained output is scalar in the example. Each hidden block is **two-dimensional**: `q1 = q2 = 2`, `r = 1`, and both observation maps are the `1 × 2` row `B = (1,1)/sqrt(2)`. The two Hermitian hidden operators are diagonal with spectra `(0,2)` and `(1,1)`. Thus `Q = q1+q2 = 4`; these are not rank-one channels.

For arbitrary finite hidden dimensions, write

- `M_i(n) = B_i D_i^n B_i*`, an `r × r` complex matrix;
- `K_i(t) = B_i exp(-i*t*D_i) B_i*`;
- `D = diag(D1,D2)`, `B = (B1,-B2)`, and `C = (B1,B2)*` (a column block).

Then `B D^n C = M_1(n)-M_2(n)` for every natural `n`, including `n=0`.

## Independently derived statement

For finite `q1,q2,r`, Hermitian `D1,D2`, and complex matrices `B1,B2` of the indicated shapes,

```
(∀ t : ℝ, K₁(t) = K₂(t)) ↔ (∀ n < q1+q2, M₁(n) = M₂(n)).
```

The converse actually has the stronger conclusion that *all* moments agree. For the forward implication, put `Q=q1+q2`. The block transfer-silence lemma needed is, for an arbitrary `Q × Q` complex matrix `D` and conformable `B,C`,

```
B (zI-D)⁻¹ C = 0 (as a rational/formal resolvent at infinity)
   ↔ ∀ j < Q, B D^j C = 0.
```

Sufficiency follows from Cayley–Hamilton: vanishing of the first `Q` moments propagates to every moment, and the exponential series then gives `B exp(-itD) C=0`. Necessity follows either from the Laurent expansion at infinity or by repeated differentiation of the exponential kernel at `t=0`. Care is needed not to quantify the displayed inverse over eigenvalues; a formal Laurent series or an invertibility hypothesis is a clean Lean statement.

## What the paper's example proves

For the paper's two channels, direct calculation gives

```
M1(0)=M2(0)=1, M1(1)=M2(1)=1,
M1(2)=2, M2(2)=1,
K1(pi)=1, K2(pi)=-1.
```

So it refutes sufficiency using only moments `n<2` (equivalently threshold `q1` in the square case `q1=q2=2`). **It does not by itself refute the stronger criterion using all `n<Q-1=3`**, because its second moments differ. Any audit/control claiming otherwise is incorrect.

## Stronger endpoint control (computed)

The threshold `Q=4` is nevertheless optimal for `q1=q2=2`. Keep channel 1 as above, and replace channel 2 by

```
B2 = (2/sqrt(5), 1/sqrt(5)),  spec(D2) = (3/2, -1).
```

Then both channels have moments `(1,1,2)` at orders `0,1,2`, while at order `3` they are respectively `4` and `13/5`. At `t=2*pi`,

```
K1(2*pi)=1,  K2(2*pi)=-4/5+1/5=-3/5.
```

Hence equality for every `n<Q-1` does not imply equal kernels. This, rather than the paper's simpler example, is a valid concrete control against the endpoint `Q-1`.

## Required declaration/axiom audit

The eventual main artifact must prove both directions (not merely a resolvent equivalence), split the signed block moments at `n=0` as well as positive `n`, and establish the paper example with `q1=q2=2`. `#print axioms` output for every main declaration and every computed example must contain no dependency other than `propext`, `Classical.choice`, and `Quot.sound`; in particular, no `sorryAx` or new axioms. False controls should fail for their intended mathematical reason, and a separate positive proof of the strengthened endpoint counterexample is advisable so the `Q-1` control is not just a deliberately broken elaboration.
