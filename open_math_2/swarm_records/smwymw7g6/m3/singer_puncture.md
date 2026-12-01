# Singer puncturing: a rigorous infinite family

Let `B(v)=floor(sqrt(v-3/4)+1/2)`.

## Counting-band calculation

For an integer `k >= 1`,

`B(v)=k  <=>  k^2-k+1 <= v <= k^2+k`.

Indeed, `B(v) >= k` is equivalent to
`v-3/4 >= (k-1/2)^2 = k^2-k+1/4`, hence (integrality of `v`)
to `v >= k^2-k+1`. Similarly `B(v) < k+1` is equivalent to
`v-3/4 < (k+1/2)^2`, hence to `v <= k^2+k`.

## Construction

Let `q` be a prime power and put `v=q^2+q+1`. A Singer planar
difference set is a set

`D subset Z_v`, `|D|=q+1`,

such that every nonzero residue modulo `v` occurs exactly once among
the ordered differences `a-b` with `a,b in D` and `a != b`.

Choose any `x in D` and set `A=D\{x}`. Every ordered difference of two
distinct elements of `A` is one of the ordered differences of `D`, so these
differences are still distinct. Also `|A|=q`. By the counting-band
calculation, `B(v)=q+1`, since `v=(q+1)^2-(q+1)+1`. Therefore

`C(v) >= q = B(v)-1`.

(In fact Singer and the elementary counting upper bound give
`C(v)=q+1=B(v)` before puncturing; puncturing proves exactly the lower
side requested in the problem.) Taking `q` to range over the primes gives
an unconditional infinite family.

There is no hidden change of modulus in this argument: all residues and all
differences remain in the original group `Z_(q^2+q+1)`. In particular, this
does not assert that reducing or enlarging the modulus preserves a Singer
set, which is false in general.
