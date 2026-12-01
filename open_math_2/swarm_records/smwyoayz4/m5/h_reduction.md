# Consequences of a uniform deficit bound for linear Sidon sets

**Superseded by `h_consequences.md`: the t=0 case already gives `h(N)>=C(N)`, and `B(N)=floor(sqrt(N)+1/2)` exactly, yielding the stronger bound `h(N)>=B(N)-D`. The estimates below are correct but nonoptimal.**

Assume there is an integer `D >= 0` such that `C(v) >= B(v)-D` for every `v`, where
`B(v)=floor(sqrt(v-3/4)+1/2)`. I use the stated reduction
`h(v-t) >= C(v)-floor(C(v)t/v)`; a proof is included below.

## A sharp additive constant from the reduction

Write `s=sqrt(v)`. Since `floor(x)>x-1`,

`B(v) > sqrt(v-3/4)-1/2 >= sqrt(v)-1`.

The last inequality follows because
`sqrt(v)-sqrt(v-3/4) = (3/4)/(sqrt(v)+sqrt(v-3/4)) <= 1/2`
for `v >= 1`. Consequently `C(v) > sqrt(v)-(D+1)`.
Also the counting upper bound gives
`C(v) <= B(v) < sqrt(v)+1/2`.

Now fix `N >= 1`, put `t=floor(sqrt(N)/2)` and `v=N+t`. If `N<4`, then `t=0`. If `N>=4`, write `n=sqrt(N) >= 2`; the two inequalities above yield

`C(v)t/v < (n/2)(sqrt(v)+1/2)/v = n/(2 sqrt(v)) + n/(4v) < 1/2 + 1/(4n) <= 5/8 < 1`.

Hence `floor(C(v)t/v)=0`. The reduction with `N=v-t` therefore gives

`h(N) >= C(v) > sqrt(v)-(D+1) > sqrt(N)-(D+1)`.

For `N<4`, the t=0 case of the same reduction gives this directly. Thus, in particular,

**If delta(v)<=2 for every v, then h(N)>sqrt(N)-3 for every N>=1.**
Since h is integral, equivalently `h(N) >= floor(sqrt(N)-3)+1`.
This is stronger than the requested sufficient bound `h(N)>=sqrt(N)-6`.
More generally, a uniform bound `delta(v)<=D` gives `h(N)>sqrt(N)-D-1`.

If the uniform deficit bound is known only for `v<=V`, the same argument applies whenever `N+floor(sqrt(N)/2)<=V`; for N below the smallest modulus where the bound starts, one must check separately. In particular, the already stated certification through V=156 with D=2 gives the bound for all `N<=150`, since `150+floor(sqrt(150)/2)=156` and `151+floor(sqrt(151)/2)=157`. This finite-range consequence is not an asymptotic result.

A single modulus with deficit at least 3 falsifies the uniform D=2 premise but gives no upper or lower bound on h(N). An eventual uniform bound still gives the same asymptotic additive bound, ignoring finitely many small N; a global bound D gives the displayed global bound.

## Proof of the reduction (for completeness)

Let A be a cyclic Sidon set of size k in Z_v, and let 0<=t<v. Among the v arcs of t consecutive residues, choose one I containing the fewest points of A. Averaging gives

`|A intersect I| <= floor(kt/v)`.

The remaining points lie in the complementary arc of `v-t` consecutive residues. After a translation, their representatives lie in `{0,...,v-t-1}`. Two equal integer differences among them would be equal modulo v, so the cyclic Sidon property makes the ordered pairs coincide. The remaining set is a linear Sidon set contained in an interval of length `v-t`, proving `h(v-t)>=k-floor(kt/v)`.

## Single exceptional modulus

If delta(v0)>=3, no conclusion about h(N) follows from that fact alone: the reduction only converts lower bounds on C into lower bounds on h, and does not convert a lower bound on the deficit into an upper bound on C or h. It only prevents quoting the universal D=2 argument without modification.
