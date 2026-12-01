# Lean verification for cyclic Sidon sets at modulus 319

Files: `Transport.lean`, `Witness319.lean`, `Audit.lean`.
Everything is proved in Lean 4.35.0 with **zero `sorry`, `admit`, or added `axiom`**. The concrete finite facts use `by decide`, not `native_decide`.

## 1. Transport theorem (PROOF)

For a mark `a : ZMod 319`, `a.val` is its canonical representative in `[0,318]`. Define the signed lift and integer distance by

- `x(a,b) = (a.val : Int) - b.val`;
- `d(a,b) = x(a,b).natAbs`.

`bounded_zmod319_eq` proves that two integers in `(-319,319)` with equal images modulo 319 are equal or differ by `319` in either direction. `directed_difference_collision` applies this to directed differences.

The sharp consequences are:

- `collision_signed_eq_or_wrap`: if `a-b = c-d` in `ZMod 319`, then `x(a,b)=x(c,d)` or `d(a,b)+d(c,d)=319`.
- `sameCircularDifference_iff`: after allowing reversal of each pair, equality of the circular classes `{a-b,b-a}` and `{c-d,d-c}` is **equivalent** to `d(a,b)=d(c,d)` or `d(a,b)+d(c,d)=319`.

Reversal matters: absolute distance alone does not preserve orientation. The file makes the reversed equations explicit rather than identifying them with directed collisions.

For `marks : Fin k -> ZMod 319`, `difference` is the map on ordered pairs of distinct indices. Three proved formulations are available:

1. `injective_difference_iff` gives the usual four-index Sidon proposition.
2. `difference_injective_iff_integer` is an exact equivalence with injectivity of all oriented signed integer differences plus exclusion of both `x(p)=x(q)+319` and `x(p)+319=x(q)` (`NoSignedWrap`).
3. `difference_injective_of_integer` gives the sufficient classical-lift form: if signed integer differences are injective and no two pair distances sum to 319, directed modular differences are injective.

These are representation theorems; they do not assert that the reciprocal-gap map preserves any of them.

## 2. Supplied object (COMPUTATION, checked by Lean `decide`)

`Witness319.lean` uses the sorted indexing

`S319 = ![0,14,54,96,118,149,193,227,230,240,248,259,260,265,310,317]`.

Proved facts:

- `S319_marks_injective`: all 16 marks are distinct.
- `offDiag16_card`: exactly 240 ordered off-diagonal pairs.
- `S319_difference_card`: exactly 238 distinct directed differences.
- `p54a_value`, `p54b_value`: `(0,265)` and `(54,0)` both give 54.
- `p265a_value`, `p265b_value`: `(0,54)` and `(265,0)` both give 265.
- `S319_collision_classification`: **full** collision relation. Two pairs with equal directed difference are either identical or one of the four ordered cross-representative comparisons for the classes 54 and 265.
- `S319_fiber54`, `S319_fiber265`: those fibers are exactly the displayed doubletons.
- `S319_other_fibers`: every other directed-difference fiber is trivial.
- `S319_not_sidon`: directed-difference injectivity fails.
- `S319_signedDifference_injective`: all oriented signed integer differences are distinct, so the set is a classical integer Golomb ruler before reduction.
- `S319_wrap_witness`: `pairDistance(0,265) + pairDistance(54,0) = 265+54 = 319`, explicitly violating the no-wrap hypothesis.

The full classification is stronger than the count 238 alone: a cardinality count would not by itself exclude some other pattern with two lost multiplicities.

## 3. Reproduction and axiom audit

Run from `.ultramath/smwzajjww/m10/`:

```bash
lean -o Transport.olean Transport.lean
export LEAN_PATH="$PWD:$LEAN_PATH"
lean -o Witness319.olean Witness319.lean
lean Audit.lean | tee audit.txt
```

The commands completed with exit status 0. `audit.txt` contains `#print axioms` output. The proof dependencies are only Lean's standard `propext`, `Classical.choice`, and `Quot.sound` (some elementary results use only a subset). In particular there is no `Lean.ofReduceBool` from `native_decide`.

## 4. Scope

This work verifies the transport criterion and the supplied near-Sidon object. It does **not** exhibit a 16-mark Sidon set in `Z_319`, prove its nonexistence, or extend the established Hamming-3 rigidity result. Any such claim must come from another direction and can be checked by the definitions here.
