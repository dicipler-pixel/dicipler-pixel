# No 18-mark Sidon set in Z_308 — and what that does to delta(308)

**Result (PROOF).** There is no Sidon set of size 18 in `Z_308`. Equivalently

  * every Sidon subset of `Z_308` has at most 17 elements, i.e. **C(308) <= 17 and delta(308) >= 1**;
  * the counting bound `B(308) = 18` (from `18*17 = 306 <= 307 = v-1`) is **not attained** at `v = 308`.

Consequence for the swarm's question: at `v = 308` the top of the band is closed. `C(308) >= B(308)-2 = 16`
is now *equivalent* to the existence of a 16-mark Sidon set; no 17- or 18-mark set can exist to make the
statement easier. So the "corrected conjecture" `C(v) >= B(v)-2` survives at 308 with margin at most 1,
and it can only be *supported* (not improved) by a 16-mark witness.

Everything below is self-contained; the only external input is Kronecker's theorem
(an algebraic integer all of whose conjugates have modulus <= 1 is 0 or a root of unity).
A completely computational proof of the same statement, with no algebraic number theory, is Step 6.

---

## Step 1. The difference profile of a hypothetical 18-mark set is forced

Let `S ⊂ Z_308`, `|S| = 18`, be Sidon: all `18*17 = 306` ordered differences `a-b` (`a != b`) are
distinct and nonzero. Put

  `m(x) = #{(a,b) in S^2 : a-b = x}`   (`m(0) = 18`, `m(x) in {0,1}` for `x != 0`).

Then `sum_{x != 0} m(x) = 306`, and `m(x) = m(-x)` (swap `a,b`). Hence the uncovered set
`R = {x != 0 : m(x) = 0}` is symmetric of size `307 - 306 = 1`. A symmetric singleton is a fixed point
of `x -> -x`, and in `Z_308` the only nonzero such point is `154` (`2x ≡ 0 mod 308`, `x != 0`).
Therefore

  `(*)  m(x) = 1 for all x in Z_308 \ {0, 154},  m(154) = 0`.

## Step 2. Character identity

For every character `chi` of `Z_308` (the identity is verified numerically in `verify_identity`),

  `|sum_{a in S} chi(a)|^2 = sum_{a,b} chi(a-b) = 18 + sum_{x != 0} m(x) chi(x)`,
  so by `(*)`, for nontrivial `chi`:
  `|chat(chi)|^2 = 18 + sum_{x != 0} chi(x) - chi(154) = 17 - chi(154)`   (using `sum_{x != 0} chi(x) = -1`).

Note `chi(154) = +-1` always. In particular for `p = 11` (which divides `154 = 2*7*11`):

  `chi(154) = 1` for every character of order dividing 11, hence **`|chat m(j)|^2 = 16` for all `j != 0`**,

where `m: Z_11 -> Z_{>=0}` is now the *mod-11 count vector* `m(j) = #{a in S : a ≡ j mod 11}`,
`sum_j m(j) = 18`, and `chat m(j) = sum_a zeta_11^{ja} = chat(chi_j)`.

## Step 3. Autocorrelation

With `R(j) = sum_i m(i) m(i+j)` the autocorrelation of `m` (the number of ordered pairs of marks
whose difference is `≡ j mod 11`), Fourier inversion gives

  `R(j) = (1/11) [ 18^2 + 16 * sum_{j' != 0} zeta_11^{-jj'} ] = (324 - 16)/11 = 28` for `j != 0`,
  `R(0) = sum_i m(i)^2 = (324 + 10*16)/11 = 44`.

So necessarily

  `(**)  m in Z_{>=0}^{11},  sum m = 18,  sum m_i^2 = 44,  sum_i m_i m_{i+j} = 28 for all j != 0.`

## Step 4. Pass to the group ring of Z_11

Let `X = sum_i m(i) [i]` in the group ring `Z[Z_11]` and `X^* = sum_i m(i) [-i]`. Then

  `X X^* = sum_j R(j)[j] = 44[0] + 28 (J - [0]) = 16[0] + 28 J`,  where `J = sum_{j in Z_11}[j]`.

Take `c = 2`, which is a root of `lambda - 2 c k + c^2 p = 28 - 2*2*18 + 4*11 = 0`
(`11c^2 - 36c + 28 = 0` has roots `2` and `14/11`), and set

  `Y = X - 2J`,  so `Y_i = m_i - 2` and `sum_i Y_i = 18 - 22 = -4`.

Using `XJ = 18J`, `J^2 = 11J`:

  `Y Y^* = XX^* - 2XJ - 2JX^* + 4J^2 = (16[0]+28J) - 36J - 36J + 44J = 16[0]`.

## Step 5. Kronecker finishes it

`Y Y^* = 16[0]` says `sum_i Y_i Y_{i+j} = 16 if j = 0, 0 otherwise`. Taking the DFT,
`|Yhat(j)|^2 = 16` for **every** `j`. For each `j`, `Yhat(j) = sum_i Y_i zeta_11^{ij}` is an
algebraic integer in `Q(zeta_11)`; its conjugates are `sigma_t(Yhat(j)) = Yhat(jt)`, all of modulus 4.
By Kronecker, `Yhat(j)/4` is a root of unity, and the roots of unity of `Q(zeta_11)` are
`+-zeta_11^t`. Galois consistency (`Yhat(j) = sigma_j(Yhat(1))`) then forces a single sign and a single
exponent, so

  `Yhat(j) = 4 eps zeta_11^{tj}` for all `j`, i.e. (inverse DFT) `Y = 4 eps [t]`, `eps = +-1`.

Now compare with `Y_i = m_i - 2`: `Y = -4[t]` would give `m_t = -2 < 0`, impossible.
`Y = +4[t]` gives `m_t = 6` and `m_i = 2` otherwise, hence `sum m = 6 + 10*2 = 26 != 18`,
contradicting `sum m = 18`.

**Both cases are impossible, so no 18-mark Sidon set exists in `Z_308`.**  ∎

## Step 6. Same statement without algebraic number theory (finite check only)

The passage to Kronecker can be replaced by a finite verification of `(**)`. There are exactly
**250305** vectors `m in Z_{>=0}^{11}` with `sum m = 18` and `sum m_i^2 = 44` (complete enumeration),
and **none** of them satisfies `sum_i m_i m_{i+j} = 28` for all `j != 0`:

```
$ python3 theorem18.py
R(0) target = 44  R(j!=0) target = 28
check: lambda - 2*c*k + c^2*p = 0  (want 0);  R(0)-lambda = 16 (want k-2=16)
check: c roots of 11c^2-36c+28: [2.0, 1.2727272727272727]
eps=-1: m_t = 2-4 = -2 <0 ;  eps=+1: sum m = 26 != 18
finite check: candidates with sum=18,sumsq=44: 250305  satisfying R(j)=28 (j!=0): 0
```

So the theorem is also a complete finite computation over 250305 explicitly generated candidates;
`theorem18.py` is self-contained (the `dfs` there enumerates all vectors with the two sum constraints by
exhaustive branching with pruning, so the enumeration is provably complete).

## Step 7. Sanity checks (the argument must not kill what exists)

* **The machinery is exact on a known object.** For Singer's 17-mark perfect difference set in `Z_273`
  (`q = 16`), the same computation must hold with `p = 13` (`13 | 273`):
  `sum m = 17`, `sum m_i^2 = (17^2+12*16)/13 = 37`, `R(j) = (17^2-16)/13 = 21` for `j != 0`, and
  `|chat(chi)|^2 = 16` for every nontrivial `chi`. All four are confirmed in `val273.py`:
  ```
  perfect difference set in Z_273: True
  |hat 1_D(chi)|^2 = k-1 = 16 for every nontrivial chi: True
  mod-13 counts: [5,1,1,1,1,1,1,1,1,1,1,1,1]  sum = 17  sum of squares = 37 (predicted 37)
  autocorrelation off zero: [21,...,21] (predicted 21)
  ```
  Note the profile: `(5,1,...,1) = 1*1 + 4*e_t`, i.e. **exactly the monomial form `c*1 + s*e_t` that
  Step 5 forces**, with `c = (k-s)/p = (17-4)/13 = 1`, `s = sqrt(k-1) = 4`, and `pc + s = 13+4 = 17 = k`.
  So the Kronecker step is not a trick: it is the exact structure of perfect difference sets. Whether a
  `k`-set can exist at `v = k^2-k+2` is decided by whether `pc +- s = k` has an admissible integer
  solution — at `v = 308`, `p = 11`, `k = 18`, `s = 4` it does not (`11c +- 4 = 18` has no integer `c`).

* `v = 307`: an 18-mark perfect difference set **does** exist (Singer, `q = 17`). Reconstructed here from
  `F_{17^3}`: `D = {23,39,49,64,76,77,81,84,120,143,149,167,189,198,200,219,282,296}`,
  306 ordered differences, all distinct and nonzero (`singer2.py`). For this set `|chat(chi)|^2 = 17`
  for all nontrivial `chi`, i.e. `lambda = 1`: the Step 2 value `16` is specific to `v = 308` (exactly one
  missing difference), which is what makes the argument bite there.
* `v = 14`, `k = 4` (`4*3 = 12 = 14-2`, the same "one missing difference" shape): a 4-mark Sidon set
  **does** exist, e.g. `{0,1,4,6}` (differences: all of `Z_14 \ {0,7}`). The obstruction needs `k-2 = s^2`
  and an integer solution of `pc +- s = k` with `p | v/2`; for `(k,v) = (4,14)` we have `s^2 = 2` and
  `p = 7`: `7c +- sqrt(2) = 4` has no integer solution — hmm, but here the set *does* exist, so let us be
  precise: for `k = 4` the group-ring element `XX^* = R(0)[0] + lambda J` reads `4[0] + 2J`, and
  `Y = X - cJ` with `c = 2` gives `YY^* = (4-2)[0] + (2 - 2*2*4 + 4*7)J = 2[0] + 26J`, which is *not*
  `s^2[0]`; the coalescence of the `J`-coefficient fails, so Kronecker is not applicable. So the
  obstruction is arithmetically conditioned, not generic — it fires exactly when `k-2` is a square and
  `pc +- s = k` is solvable in `c` with `p | v/2`.

## Step 8. The general statement behind it

The same computation gives, for `s^2 = k-2`, `v = k^2-k+2` and a prime `p` with `p | v` and `p | v/2`:

* `|chat m(j)|^2 = k-2 = s^2` for all nontrivial characters of order dividing `p` (as `chi(v/2) = 1`),
* `XX^* = s^2[0] + lambda J` with `lambda = v/p`, since `R(0) - lambda = k-2 = s^2` identically,
* for **every** root `c` of `lambda - 2ck + c^2 p = 0`, i.e. `c = (k +- s)/p`, the element
  `Y = X - cJ` satisfies `Y Y^* = s^2[0]`, so Kronecker forces `Y = eps * s * [t]`, i.e.
  `m = c*1 + eps*s*e_t` with `pc + eps*s = k`.

Hence the necessary condition: one of `(k+s)/p`, `(k-s)/p` must be an integer `c` for which
`c*1 + eps*s*e_t` is a nonnegative integer vector summing to `k`, for `eps = +1` or `-1`.
For `(k,p) = (18,11)`: `s = 4`, roots `c_1 = 22/11 = 2`, `c_2 = 14/11` (not an integer).
With `c = 2`: `eps = +1` gives `sum m = 26 != 18`; `eps = -1` gives `m_t = 2-4 = -2 < 0`. So **no
18-mark Sidon set exists in `Z_308`**.
For `(k,p) = (6,2)` (`v = 32`, `s = 2`): roots `c_1 = 4`, `c_2 = 2`; `c = 4`, `eps = -1` gives
`m = 4*1 - 2*e_t = (2,4...)`, a nonnegative vector — the necessary condition is satisfied, so the
argument is silent there: this is the arithmetic boundary of the method.
For `(k,p) = (11,7)` (`v = 112`, `s = 3`): roots `c_1 = 14/7 = 2`, `c_2 = 8/7` not integral; with `c = 2`,
`eps = -1` gives `m_t = 2-3 = -1 < 0`, so no 11-mark Sidon set exists in `Z_112`, i.e. `delta(112) >= 1`
(consistent with known `delta <= 1` for `v <= 133`, where it predicts `delta(112) = 1`).

The shape of the mechanism: at `v = k^2-k+2` the difference profile is forced to be "everything except
`v/2`", which pins the Fourier moduli of the mod-`p` counts to a rational integer `k-2 = s^2`; subtracting
the right multiple of `J` makes the group-ring element **perfect** (`Y Y^* = s^2[0]`), and Kronecker's
theorem then says an element with constant Fourier modulus must be a monomial. The monomial is exactly
what the count `sum m = k` forbids.

## Files

* `theorem18.py` — full self-contained proof check (arithmetic + complete finite enumeration).
* `singer2.py` — reconstructs the Singer perfect difference set in `Z_307` and verifies it (Step 7).
* `verify17.py`, `dbg.py`, `prod16.py` — the failed product-construction check reported on the board
  (Sidon sets are *not* closed under direct products).

## Step 9. The method never over-reaches; one more verified data point

* `v = 32`, `k = 6` (`32 = 6^2-6+2`, again exactly one missing difference): the necessary condition of
  Step 8 is **satisfied** (`p = 2`, `s = 2`, `c = 4`, `2*4 - 2 = 6 = k`, `m = (4,2) = 4*1 - 2e_1`
  nonnegative), so the argument is silent — yet exhaustive search over all `C(32,6) = 906192` six-subsets
  (`k6v32.c`) returns **none**. So `delta(32) >= 1` and the obstruction is a one-sided test: it only
  concludes *nonexistence* when the necessary condition fails, and it never concludes nonexistence for a
  case where a set exists. That is the correct logic: a set *implies* the condition; the condition failing
  at `(18, 11)` therefore excludes 18 marks at 308.

Summary of what is proved and what is not:

| statement | status |
|---|---|
| no 18-mark Sidon set in `Z_308` | **PROVED** (Steps 1-5), and independently by complete finite check (Step 6) |
| `C(308) <= 17`, `delta(308) >= 1` | **PROVED** (immediate) |
| Singer 18-mark perfect set in `Z_307`, 17-mark in `Z_273` | reconstructed and verified (`singer2.py`, `bc16.py`) |
| existence of a 17-mark set in `Z_308` | **OPEN** here (my theorem only gives `<= 17`) |
| existence of a 16-mark set in `Z_308` | **OPEN** here (not touched); note `C(308) >= 16` is exactly `C(308) >= B(308)-2` |
| d1's product construction of 16 marks | **FALSE** (see `dbg.py`; posted to the board) |
