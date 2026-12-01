# Global outside-wall signature census

## Result

**COMPUTATION, COMPLETE for the stated finite census.** The wall reading does more than separate the packet's 31 positive-difference-homometric families, but at the collaborator's effective padding 21 it is not a complete seed identifier. Among all 66,457 normalized six-mark rulers there are exactly nine additional collisions of the full killed-placement map. Smith's responsible-mark labels remove five of these, leaving four. At padding 22 the corresponding numbers are four and two. At padding 23 both readings are injective.

The same conclusions hold after quotienting the readings by reflection. Padding 23 is the exact minimum for injectivity on this finite census. This is a finite seed-identification statement, not a capacity result, an asymptotic result, or a uniform statement for near-extremal rulers.

## Fixed conventions

* A seed is `A=(0,...,D)`, with six marks, `15<=D<=40`, all 21 unordered sums including doubles distinct, and `A` lexicographically at most its reflection `D-A`. There are 66,457 such seeds and 66,426 positive-difference spectra, in 66,395 singleton classes and 31 classes of size two.
* For integer padding `p>=1`, `L` is the set of individually legal marks in `[-p,-1]`, and `R` is the set of individually legal marks in `[D+1,D+p]`.
* A placement is one ordered left/right pair `(x,y)` in `L x R`. It is counted once. Different placements with the same `x+y` remain different.
* The exact integer convolution is `c[s]=#{(x,y) in L x R:x+y=s}`. A placement is killed precisely when `x+y=s` for some `s in A+A`; its contribution is `c[s]`. Doubles `a+a` belong to `A+A`.
* `LR=(D,L,R)` is the one-mark baseline.
* The **placement signature** is `(D,L,R,K)`, where `K` is the sorted tuple of all killed `(x,y)`. The surviving legal-joint map is `L x R minus K`.
* The **spectrum signature** replaces `K` by the sorted positive-multiplicity pairs `(s,c[s])` with `s in A+A`.
* The **Smith signature** replaces `K` by sorted records `(x,y,a,b)`, where `a<=b` and `(a,b)` is the unique unordered old pair, doubles allowed, with `a+b=x+y`.
* A reflection-normalized signature is the lexicographic minimum of the signature and its reflected image. Reflection exchanges the sides via `x,y,a,b -> D-y,D-x,D-b,D-a`; a sum `s` becomes `2D-s`.

## Complete class counts

Each entry below is the number of exact signature classes out of 66,457. `raw/reflected` denotes coordinate-fixed and reflection-normalized readings. The spectrum class count equaled the placement class count in every run; since placement refines spectrum by definition, they induce the same partition on each tested finite population. This does not assert a general reconstruction of placements from spectra.

| padding | LR raw/reflected | placement (=spectrum) raw/reflected | Smith raw/reflected |
|---:|---:|---:|---:|
| 10 | 40,303 / 34,443 | 49,605 / 46,070 | 54,099 / 52,346 |
| 21 | 66,261 / 66,220 | 66,448 / 66,448 | 66,453 / 66,453 |
| 22 | 66,299 / 66,268 | 66,453 / 66,453 | 66,455 / 66,455 |
| 23 | 66,334 / 66,312 | **66,457 / 66,457** | **66,457 / 66,457** |
| 24 | 66,354 / 66,337 | 66,457 / 66,457 | 66,457 / 66,457 |
| 25 | 66,361 / 66,348 | 66,457 / 66,457 | 66,457 / 66,457 |
| 31 | 66,404 / 66,399 | 66,457 / 66,457 | 66,457 / 66,457 |
| 42 | 66,420 / 66,420 | 66,457 / 66,457 | 66,457 / 66,457 |

Injectivity at the larger listed paddings is a set of separate complete computations, not a monotonicity theorem. Even at padding 42 the LR-only one-mark baseline is not injective, so the padding-23 wall injectivity is not inherited from singleton legality.

For the original 31 homometric families, LR separates 24 at padding 10 and 28 at padding 21; placement and Smith separate 28 at padding 10 and all 31 at padding 21. At padding 21 there are therefore three original homometric families with identical full LR sets but different wall maps.

## Exact failure witnesses

All nine placement collisions at padding 21 join seeds with **different** positive-difference spectra, so none is one of the original 31 homometric pairs:

```
D=20  (0,2,8,13,17,20)    vs (0,2,12,13,17,20)
D=21  (0,1,4,14,16,21)    vs (0,1,6,14,17,21)    [also Smith]
D=21  (0,2,3,10,15,21)    vs (0,2,3,11,15,21)    [also Smith]
D=21  (0,2,8,17,18,21)    vs (0,2,11,17,18,21)
D=21  (0,3,4,14,16,21)    vs (0,3,9,16,17,21)
D=22  (0,1,3,10,18,22)    vs (0,1,3,12,18,22)    [also Smith]
D=23  (0,3,5,15,16,23)    vs (0,3,12,16,18,23)
D=25  (0,1,8,19,21,25)    vs (0,2,13,20,21,25)
D=28  (0,3,9,11,21,28)    vs (0,3,9,17,21,28)    [also Smith]
```

At padding 22 the remaining placement collisions are the two `D=21` pairs differing only at 10/11 or 8/11, together with the displayed `D=22` and `D=28` pairs. Only the last two remain Smith collisions.

For example, at padding 22 the two diameter-22 rulers

```
A=(0,1,3,10,18,22), B=(0,1,3,12,18,22)
```

have exactly the same `L=(-13)`, `R=(38,42)`, and only one killed placement, with identical Smith record `(-13,38,3,22)`. Both placements `(-13,38)` and `(-13,42)` are individually legal; the first is killed by `-13+38=3+22=25`, and the second survives. Thus neither unlabeled nor responsible-mark wall data distinguishes these two seeds in that window. Full coordinate and witness data for every collision are in `critic21_23.json` and `wall21.json`/`wall22.json`.

## Why padding 23 is the finite minimum

**PROOF, using the complete computations above.** At padding 22 there is an explicit raw placement collision and an explicit raw Smith collision. For any `p<=22`, restriction commutes with the signature:

```
L_p = L_22 intersect [-p,-1],
R_p = R_22 intersect [D+1,D+p],
K_p = K_22 intersect (L_p x R_p).
```

Smith records restrict in the same way, and reflection commutes with restriction. Hence each padding-22 collision remains a collision at every smaller padding (possibly with empty side sets). The complete padding-23 computations find no raw or reflection-normalized collisions. Therefore 23 is the exact minimum for this census, for both readings and both orientation conventions. No claim is made that every padding above 23 works for every ruler population.

## Independent replay and checks

`wall_signature_census.py` generates the census, computes all signatures, checks singleton legality independently in sum and distance forms, and verifies the full joint unordered-sum answer for every both-individually-legal placement. At padding 21 this includes 2,791,194 singleton tests and 2,357,077 joint placements.

`critic_signature_census.py` does not import the builder. It reconstructs the census by direct unordered-sum tests, forms the integer convolution independently, and performs a fresh full Sidon enumeration on every joint placement. It checked 2,357,077 placements at padding 21, 2,713,884 at padding 22, and 3,102,556 at padding 23: **8,175,517 direct joint checks in total**. All class counts and all saved collision witnesses agree exactly (`crosscheck.out`). The three-padding critic run took 32.4 seconds here.

Replay from this directory:

```bash
python3 wall_signature_census.py --padding 21 --output replay21.json > replay21.out
python3 wall_signature_census.py --padding 22 --output replay22.json > replay22.out
python3 wall_signature_census.py --padding 23 --output replay23.json > replay23.out
python3 critic_signature_census.py --paddings 21 22 23 --output critic_replay.json
```

`signature_summary.tsv` contains all eight paddings' machine-readable headline counts. `SHA256SUMS` covers the two scripts, summary, and independent critic data.

## Scope and interpretation

**Negative, exact scope:** at paddings 21 and 22 the wall and Smith readings are not complete seed identifiers on the normalized six-mark census; the explicit pairs above certify this. **Positive, exact scope:** at padding 23 they are complete identifiers on that census, and materially improve on LR alone. These computations do not show that the wall reading escapes an asymptotic pair-data barrier, bounds homogeneous near-extremal loss, or estimates `h(N)`. Full `A+A` is radically more informative than the positive-difference spectrum; the present experiment queries only its finite window-relevant slice. Padding 23 is selected after examining this fixed population and must not be promoted to a diameter-independent rule.
