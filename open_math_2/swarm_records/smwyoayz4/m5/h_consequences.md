# Exact consequence of a deficit bound for `h(N)`

## 1. Cyclic Sidon sets are linear Sidon sets

Let `A={a_1,...,a_k}` be a cyclic Sidon set in `Z_N`, with representatives chosen in `{0,...,N-1}`. Then A is already an ordinary Sidon set. Indeed, if

`a+b=c+d` (as integers, or even just modulo N),

then `a-c=d-b (mod N)`. If these differences are nonzero, uniqueness of directed nonzero differences forces `(a,c)=(d,b)`, hence `{a,b}={c,d}`. If one difference is zero, then `a=c` and immediately `b=d`. The same argument applies to a doubled sum (`c=d`). Thus all integer sums `a+b`, with repetition allowed, have only the trivial coincidences. Translating by 1 puts A in `{1,...,N}`. Consequently

**`h(N) >= C(N)` without any deletion or averaging loss.**

This is the `t=0` case of the reduction stated in the problem. An exhaustive sanity check tested every cyclic Sidon subset of `Z_N` for `N<=17` and confirmed that its representatives form an ordinary Sidon set (3990 sets, including the empty set).

## 2. Exact formula for the counting bound

For integer `N>=1`,

**`B(N)=floor(sqrt(N)+1/2)`.**

Proof: `B(N)=m` exactly when

`m-1/2 <= sqrt(N-3/4) < m+1/2`,

which, after squaring and using integrality of N, is exactly

`m^2-m+1 <= N <= m^2+m`.

The same interval characterizes `floor(sqrt(N)+1/2)=m`, since

`(m-1/2)^2=m^2-m+1/4` and `(m+1/2)^2=m^2+m+1/4`.

In particular `B(N)>sqrt(N)-1/2`.

## 3. Deficit-to-h implication

If `delta(v)<=D` for every `v`, then directly

**`h(N) >= C(N) >= B(N)-D = floor(sqrt(N)+1/2)-D`**

for every N. In particular, a universal deficit bound `delta(v)<=2` implies

**`h(N) >= floor(sqrt(N)+1/2)-2 > sqrt(N)-5/2`.**

This is stronger than both `h(N)>=sqrt(N)-6` and the more elaborate averaging estimate in the earlier note `h_reduction.md`.

If the deficit bound is certified only on an initial interval `1<=v<=V`, then this exact bound holds for all `1<=N<=V`. For example, the reported literature certification through V=306 with maximum deficit at most 2 would, once independently checked, give `h(N)>=B(N)-2` throughout `N<=306`. This finite-range conclusion is not an asymptotic result.

## 4. Optional use of the nontrivial reduction

The averaging reduction remains useful for propagating a lower bound at one modulus to smaller N, but is unnecessary for a uniform initial-interval bound because of section 1. It can also be strengthened by choosing a short arc. Fix N, put `t=floor(sqrt(N)/2)` and `v=N+t`. Since `C(v)<sqrt(v)+1/2`, for `N>=4`, writing `n=sqrt(N)`,

`C(v)t/v < n/(2 sqrt(v))+n/(4v) < 1/2+1/(4n) <= 5/8`.

Thus the deleted count is zero and `h(N)>=C(v)`. Together with `B(v)>sqrt(v)-1/2`, a uniform deficit bound D again gives `h(N)>sqrt(N)-D-1/2`, now with the slightly larger modulus v.

## 5. What one counterexample does not imply

A single modulus with `delta(v0)>=3` falsifies the universal `D=2` premise. It gives no upper bound on `h(N)` and no lower bound on `h(N)`; in particular it does not refute any previously proved linear-Sidon lower bound. It only blocks quoting the universal argument above without modification. An eventual uniform deficit bound would still imply the same additive lower bound for all sufficiently large N.

## Checks

Run from this member directory:

```sh
python3 verify_h.py
```

The script checks the averaging inequalities and the square-root/nearest-integer identities numerically; these are sanity checks, not substitutes for the proofs above. A separate exhaustive enumeration checked the modular-to-linear implication for all subsets through modulus 17:

```text
EXHAUSTIVE_MODULAR_TO_LINEAR_OK v<=17 sets= 3990
B_EQUALS_NEAREST_INTEGER_SQRT_OK v<=9999
```
