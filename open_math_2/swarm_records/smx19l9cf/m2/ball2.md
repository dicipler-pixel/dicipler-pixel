# Ball 2: labelled rank-gap layer

**Grade: COMPUTATION (exact integers/Fraction), six control rulers only.**

Ranks are zero based. No FFT or floating point is used. The ordinary linear map and the cyclic modulo-$N$ control map are separate.

## Control separation

### N24-A versus N24-B (cyclic)

- Ordinary linear distance vector equal: **False**; multiplicity spectrum equal: **True**.
- Selected-mode keyed vector equal: **True**; multiplicity spectrum equal: **True**.
- Repeated-fiber rank-gap layer separates: **True**.
- Repeated-fiber full labelled incidence separates: **True**.
- First repeated-fiber rank-gap divergence: `{"distance_or_residue": 7, "left": [-4, 2], "right": [-4, 1]}`.

### N14-C versus N14-D (cyclic)

- Ordinary linear distance vector equal: **False**; multiplicity spectrum equal: **True**.
- Selected-mode keyed vector equal: **False**; multiplicity spectrum equal: **True**.
- Repeated-fiber rank-gap layer separates: **True**.
- Repeated-fiber full labelled incidence separates: **True**.
- First repeated-fiber rank-gap divergence: `{"distance_or_residue": 2, "left": [-3, 1], "right": null}`.

### L11-E versus L11-F (linear)

- Ordinary linear distance vector equal: **True**; multiplicity spectrum equal: **True**.
- Selected-mode keyed vector equal: **True**; multiplicity spectrum equal: **True**.
- Repeated-fiber rank-gap layer separates: **True**.
- Repeated-fiber full labelled incidence separates: **True**.
- First repeated-fiber rank-gap divergence: `{"distance_or_residue": 2, "left": [1, 2], "right": [1, 1]}`.

## Reproduction

Run `python3 ball2.py --json ball2_audit.json --html ball2.html --markdown ball2.md`.
Run `python3 -m unittest -v test_ball2.py` for independent formula/control assertions.

One prediction inspection is one labelled linear interval `[i,j]`; a hit means exact linear distance multiplicity at least two.
The accepted cyclic controls must not be scored as though their modular collisions were ordinary linear collisions.
