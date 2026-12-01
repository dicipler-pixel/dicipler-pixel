# Cyclic Fourier norms: research handoff (member m5, direction d9)

## Outcome and scope

No witness for 308, 309, 310, 311, 314, 315 or 316 was found in this
investigation, and there is no new asymptotic statement about Erdos #30.
The contribution is threefold:

1. a complete **binary conjugate-factor** formulation of cyclic Sidon
   realizability, with exact low-order norm filters;
2. a certified positive-power spectrum at modulus 312 which has the right
   0/1 autocorrelation coefficients and mass but **cannot come from any mark
   set**, together with an infinite dilation family;
3. an exact fixed-coordinate replacement census at modulus 311 around a
   Singer-derived near-ruler, complete through seven replacements.

PROOF, COMPUTATION and exploratory floating-point work are separated below.

## 1. Exact representation

Let `P` contain one representative `p` from each pair `{d,v-d}` used by a
proposed 16-mark cyclic difference ledger. For even `v`, the antipodal bin
`v/2` is excluded. Define, in `Z[z]/(z^v-1)`,

```
R_P(z) = 16 + sum_{p in P} (z^p + z^(v-p)).
```

A valid modular Golomb ruler has `|P|=120`; then `R_P` has central
coefficient 16, 240 unit off-centre coefficients, and `R_P(1)=256`.
Conversely these coefficient conditions record simple directed differences.
They say nothing by themselves about factorization into marks.

**PROOF (binary factor criterion).** A proposed `R_P` comes from a mark set
if and only if there is `F in Z[z]` of degree below `v` with

```
R_P(z) = F(z) F(z^(-1))  (mod z^v-1).
```

Indeed, write `F(z)=sum f_a z^a`. Evaluation at 1 gives `F(1)^2=256`; after
an overall sign choice, `sum f_a=16`. The constant coefficient of the
product is `sum f_a^2=16`, because both exponents are reduced modulo `v`.
Thus

```
sum_a f_a(f_a-1) = sum f_a^2 - sum f_a = 0.
```

Every integer summand is nonnegative, so every `f_a` is 0 or 1. These 16
unit coefficients are the marks, and multiplication back gives the directed
difference condition. This is complete; positivity at roots is only the
much weaker request that the conjugate evaluations be nonnegative reals.

The coefficient argument is kernel-checked as `binary_of_coefficient_sums`
in `NormCertificates.lean` (zero `sorry`, and no `sorryAx` in the printed
axioms).

### Small-character norm filters

These are necessary tests on a proposed 0/1 difference ledger, including one
for which no mark counts are yet known.

* **PROOF, `2|v`.** If `O` is the number of odd bins in `P`, then
  `R_P(-1)=256-4O`. If an actual ruler has `e` even and `o=16-e` odd marks,
  then `O=eo`, hence `R_P(-1)=(e-o)^2`. Therefore
  `R_P(-1)` belongs to the finite list
  `{0,4,16,36,64,100,144,196,256}`. Both the identity and the exhaustive
  list are checked in `NormCertificates.lean`.
* **PROOF, `4|v`.** If `N_r` counts bins `p=r mod 4`, then
  `R_P(i)=16+2(N_0-N_2)`. For the actual residue counts `n_0,...,n_3`, this
  must equal `(n_0-n_2)^2+(n_1-n_3)^2`, not merely be nonnegative.
  `character_filters.py` exhaustively generates the realizable values.
* **PROOF, `3|v`.** If `N_0` counts bins divisible by 3, then
  `R_P(omega)=3N_0-104`, `omega=exp(2 pi i/3)`. For actual residue counts,
  put `x=n_0-n_2`, `y=n_1-n_2`; the same value is the Eisenstein norm
  `x^2-xy+y^2`. Equivalently `N_0=sum binom(n_i,2)`.

At the 312 control the three readings are respectively 16, 20 and 13, with
mod-4 counts `(5,4,1,6)` and mod-3 counts `(7,6,3)`. Both controls have an
independent row/column plus `Counter` replay at 240 directed differences and
136 sums including doubles (`cyclic_fourier.py`, `control_replay.log`).
The character identities are replayed in `character_filters.log`.

## 2. A root-positive 0/1 spectrum with no ruler

**PROOF + COMPUTATION.** Let `P` be the 120-bin undirected distance set of
the verified 312 control and define

```
Q = (P minus {1}) union {42}.
```

The script asserts that this is a replacement, so `|Q|=120`, the central
coefficient is 16, and the total directed mass is 240. The control has 60
odd bins; deleting 1 and adding 42 leaves 59. Consequently

```
R_Q(-1) = 256 - 4*59 = 20.
```

The finite parity theorem rules out every 16-mark binary factor. No search
over marks is needed and this is not a heuristic negative. The quartic
reading is 18, which is genuinely norm-feasible as `3^2+3^2`, so the parity
test is doing specific work. `counterexample_parity_not_binary` is the
kernel-checked arithmetic rejection.

The remaining positivity claim was checked by a separate computation:

* all 157 evaluations for `j=0,...,156` (the other half is conjugate) have
  strictly positive directed-interval enclosures at 300 decimal digits;
* the smallest lower endpoint is about `0.6274984859352223` at `j=131`;
* independently, for every divisor `d>1` of 312, the integer coefficient
  polynomial has nonzero remainder modulo `Phi_d(z)`. One primitive root
  per `d` suffices because the others are Galois conjugates. This guards
  against mistaking an exact zero for a small floating residual.

Reproduction: `certify_swap_1_42.py` and `certify_swap_1_42.log`.
This counterexample concerns a **spectral relaxation at 312**, not the 312
ruler itself, which remains a verified positive control.

**PROOF (infinite family).** For every odd positive `t`, put `v=312t` and
`Q_t={tq:q in Q}`. These are again 120 legal non-antipodal bins. At every
`v`-th root,

```
16 + 2 sum_{q in Q} cos(2 pi j*tq/(312t))
  = 16 + 2 sum_{q in Q} cos(2 pi jq/312),
```

so positivity is exactly the certified base positivity. Since `t` is odd,
there are still 59 odd bins and the parity intensity is still 20. Thus
root-positive, central-16, mass-256, 0/1 autocorrelation data with no binary
factor occur at every modulus `312t`, `t` odd. This is a family at fixed
mark count 16, not an asymptotic family at `k ~ sqrt(v)`.

For research inheritance only, the full 4,200 single-bin swap neighborhood
was first scouted numerically. There were 477 apparently root-positive
swaps, of which 260 failed a parity or quartic norm filter. Those aggregate
counts use floating-point shortlisting and are **not** used in any certified
claim. The exact `1 -> 42` certificate above supersedes that need for the
main theorem.

## 3. Fixed Singer-seed rigidity at 311

**COMPUTATION, fixed input only.** m3's Singer-derived seed is

```
A = (0,1,28,31,44,46,52,102,107,116,127,139,149,156,175,273),  v=311.
```

Independent replay gives 238/240 directed differences, repeated residues
155 and 156 (each multiplicity two), and 135/136 sums, with sole sum
collision 1.

There is no valid 16-mark ruler within **seven replacements** of these fixed
coordinates. A replacement removes one mark and inserts one new residue.

* radii 1 and 2: independently implemented Python enumeration; radius 1
  tests all 4,720 candidates, radius 2 tests all 120 deletion pairs, retains
  42 valid 14-mark bases, and completes 9,154 insertion pairs;
* radii 3 through 7: C++ enumeration of every retained mask, followed by
  every increasing insertion tuple. Every base and intermediate must itself
  be directed-Sidon; this pruning is exact because every subset of a valid
  ruler is valid;
* recursive nodes at radii 3,4,5,6,7 were respectively
  `1241, 13504, 161266, 2848224, 72405106`, with zero completed witnesses.

The radius-8 command did not finish within its 300-second allowance and is
**UNKNOWN**, not an eighth exclusion. Reproduction files are `repair_near.py`,
`repair2_near.py`, `repair_k.cpp`, `repair_radius.cpp` and the corresponding
logs (`repair_near.log`, `repair2_near.log`, `repair3_near.log`,
`repair45_near.log`, `repair678_near.log`). This says nothing about the
seed's whole affine orbit, other seeds, four-or-more-piece constructions, or
nonexistence modulo 311.

## 4. What the primary sources did and did not transfer

* Viazovska, *The sphere packing problem in dimension 8*, Sections 2, 4 and
  5 (<https://arxiv.org/html/1603.04246>): the Cohn--Elkies hypotheses are
  global inequalities on an admissible function and its Fourier transform;
  equality forces shell zeros and double zeros, but Section 5 still proves
  global signs. The transferred lesson is to separate equality/zero data,
  sign data, and realization. The cyclic norm theorem above adds the binary
  common-support condition. No modular forms or sphere-packing bound are
  used here.
* Piccirillo, *The Conway knot is not slice*, Sections 3 and 4
  (<https://arxiv.org/html/1808.02923>): sharing a zero-trace is exact, while
  the partner invariant `s(K')=2` carries the obstruction. The useful
  discipline is to check which target property survives a representation
  change. Positive autocorrelation values do not preserve the binary-factor
  property. There is no further knot-theoretic analogy in the finite proof.
* Buratti--Stinson, *New Results on Modular Golomb Rulers...*, Lemma 2.1
  (<https://arxiv.org/html/2007.01908>): an ordinary length-`L` ruler works
  modulo every `v >= 2L+1`. Below that threshold, positive and negative
  directed differences can meet; all seven targets require this genuinely
  cyclic wrap analysis. This is a source check, not a priority claim for the
  standard lemma.

Kit coverage on this route: the complete brief, the Sidon Four Methods file,
the finite-transfer portions and method bibliography of the
Viazovska--Piccirillo notebook, the Reciprocal Atlas sections on parity
curvature, reciprocal factorization and folded histograms, and Atlas cards
B35/B132 were read before the new computations. Other kit files were
surveyed structurally for their contents and headings but are not relied on
for any deduction here. Earlier kit observations, especially the ordinary
integer reciprocal-factor criterion, are prior work rather than claimed
novelty of this report.

## 5. Assessment and next test

1. **Prize:** unchanged. The finite examples address the upper-bound
   methodology only by identifying a requirement a successful relaxation
   must retain: a common integral binary phase/norm, not just nonnegative
   power. No quantitative `N`-dependent bound follows. The primary statement
   remains <https://www.erdosproblems.com/30>.
2. **Finite targets:** none of the seven was closed here. The controls were
   independently replayed; the only negative is about a precisely listed
   replacement neighborhood at 311 and the precisely listed synthetic
   spectral profiles, not any modulus-wide claim.
3. **Instrument:** the norm at `-1` sees an integer-square condition which
   direct 0/1 coefficient counting and every root-positivity check miss.
   Direct counting would accept the synthetic ledger as a valid difference
   histogram; the factor norm shows that no mark set can underlie it.
4. **Smallest decisive local test:** finish the fixed-coordinate radius-8
   shell around the 311 seed with checkpointed enumeration. A witness would
   close 311 immediately; exhausting it would show that this structured
   seed's first possible repair is at least nine replacements.
**Claim labels:** the binary criterion, character identities, dilation
mechanism and parity rejection are PROOF; controls, interval enclosures,
cyclotomic remainders and replacement censuses are COMPUTATION; aggregate
floating census numbers are exploratory only. There are no GUESS-labelled
existence or nonexistence claims in this report.
