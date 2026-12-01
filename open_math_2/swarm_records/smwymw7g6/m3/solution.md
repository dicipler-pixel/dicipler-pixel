# ERDOS 30 lower side: Singer certificates

## Results

Using explicit Singer-derived sets, the feasibility assertion
`C(v) >= B(v)-1` is verified at every modulus in

- `92 <= v <= 133` (42 new consecutive moduli; together with the previously
  verified range, this covers every `v <= 133`);
- `145 <= v <= 156`;
- `171 <= v <= 183`.

The exact gaps through `v=183` are `134..144` and `157..170`. No
counterexample was found. These are existence certificates for the required
size, not claims that the optimization value `C(v)` has been recomputed.

There is also the following unconditional infinite family: for every prime
power `q`, the assertion holds at `v=q^2+q+1`.

## Proof

For an integer `k>=1`, directly from the definition of `B`,

`B(v)=k  <=>  k^2-k+1 <= v <= k^2+k`.       (1)

### Singer puncturing

Let `q` be a prime power, `v=q^2+q+1`, and let `D` be a Singer planar
difference set in `Z_v`. Thus `|D|=q+1` and every nonzero residue occurs
exactly once among its ordered differences. Delete any point. The remaining
`q` points still have all their ordered differences distinct, and (1) gives
`B(v)=q+1`. Hence their size is `B(v)-1`. Taking prime `q` proves the infinite
family. No change of modulus is involved.

### Safe integer lifting

Suppose `A` is obtained by taking representatives of a subset of a Singer
set, after multiplication by a unit and translation. Two equal positive
integer differences in `A` would give equal ordered differences in the
original Singer set, so the positive integer differences of `A` are distinct.

Let its integer diameter be `D`, and let `n>=2D+1`. Equality modulo `n`
of two same-signed integer differences is ordinary equality, hence the pairs
are identical. Opposite-signed differences can agree modulo `n` only when
two positive distances sum to `n`, which is impossible because their sum is
at most `2D<n`. Therefore the same representatives form a Sidon set in `Z_n`.

The certificates below were obtained as shortest such arcs of affine Singer
images. Their generating and checking code is `singer_lifts.py`; the separate
checker below does not rely on that generator.

## Explicit exact-modulus certificates

The six sets used are:

```
A91  = [0,2,10,24,25,29,36,42,45]                       # size 9, D=45
A111 = [0,2,14,21,29,32,45,49,54,55]                   # size 10, D=55
D133 = [12,30,34,39,45,64,96,108,122,124,125,132]      # Singer, size 12
A145 = [0,1,9,19,24,31,52,56,58,69,72]                 # size 11, D=72
A171 = [0,9,10,17,30,42,45,56,61,79,83,85]             # size 12, D=85
D183 = [8,14,19,33,61,63,64,71,87,100,104,122,170,182] # Singer, size 14
```

The safe-lifting lemma and (1) give the following. At the two isolated
Singer lengths, the original planar difference set is used directly.

| moduli | set | size | `B` throughout interval | reason |
|---|---:|---:|---:|---|
| `91..110` | `A91` | 9 | 10 | `n>=2*45+1=91` |
| `111..132` | `A111` | 10 | 11 | `n>=2*55+1=111` |
| `133` | `D133` | 12 | 12 | order-11 Singer set |
| `145..156` | `A145` | 11 | 12 | `n>=2*72+1=145` |
| `171..182` | `A171` | 12 | 13 | `n>=2*85+1=171` |
| `183` | `D183` | 14 | 14 | order-13 Singer set |

Thus each set has size at least `B(v)-1` at every stated modulus. The
inclusion of `v=91` in the first interval deliberately overlaps the previous
range; the new consecutive contribution is `92..133`.

## Independent command and output

Run from this directory:

```
python3 verify_singer_range.py
```

Output (exit status 0):

```
PASS v=91..110: 20 moduli, size=9, B endpoints=10,10
PASS v=111..132: 22 moduli, size=10, B endpoints=11,11
PASS v=133..133: 1 moduli, size=12, B endpoints=12,12
PASS v=145..156: 12 moduli, size=11, B endpoints=12,12
PASS v=171..182: 12 moduli, size=12, B endpoints=13,13
PASS v=183..183: 1 moduli, size=14, B endpoints=14,14
NEW CONTIGUOUS BLOCK AFTER THE KNOWN RANGE v<=91: v=92..133 (42 values)
ADDITIONAL BLOCKS: v=145..156 and v=171..183
GAPS THROUGH v=183: v=134..144 and v=157..170
LEAST modulus not certified here: v=134
```

For every listed `v`, that script explicitly forms all `k(k-1)` ordered
residue differences, checks their distinctness in `Z_v`, computes `B` by the
exact integer identity `B(v)=(isqrt(4v-3)+1)//2`, and checks the target size.
The unresolved least modulus is `v=134`, with target size `B(134)-1=11`;
no infeasibility claim is made there.
