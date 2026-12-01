# Finite-geometry and CRT construction report (m3 / d6)

## Outcome

No witness was found at any of the seven requested moduli 308, 309, 310,
311, 314, 315, 316. No global impossibility is claimed either. The completed
work is a set of exact, restricted algebraic-lift and algebraic-neighbourhood
censuses, with two reproducible close misses and a new verified 16-mark Ruzsa
ruler modulo 272. The interval prize problem is unchanged.

The strongest completed negative domains are:

* no one-replacement repair around **any** direct 16-mark affine Singer17 or
  Bose17 representative tested below;
* no set obtained by at most three arbitrary additions to **any valid** 13-mark
  canonical affine subset of the chosen 18-point Singer seed at 307 or 17-point
  Bose seed at 288;
* no repair within five replacements of any of the 14 best direct seeds, and
  none within six replacements of the best Bose seed at 316;
* no independent binary carry lift of any of those 14 best seeds.

All statements below are **PROOF** for the displayed elementary deductions or
**COMPUTATION**, with the exact finite domain stated. There is no unsupported
**GUESS**.

## Independent control replay

`independent_verify.py` checks directed differences by direct ordered pairs and
again by all proper contiguous cyclic arc sums. It separately checks unordered
sums including doubles with `combinations_with_replacement`.

Both supplied controls replay at 16 marks, 240/240 directed differences (and
240/240 arc sums), no zero difference, and 136/136 sums. The new Ruzsa ruler
modulo 272 also passes 240/240 and 136/136. Full coordinates, counts, and
coordinate hashes are in `independent_verify.json`.

The two principal near misses replay as follows:

| target | source | distinct directed | distinct sums | obstruction |
|---|---|---:|---:|---|
| 311 | Singer17 | 238/240 | 135/136 | residues 155 and 156 each occur twice |
| 316 | Bose17 | 239/240 | 135/136 | only residue 158 occurs twice; 0 and 158 are antipodal |

Their exact coordinates are in the JSON and logs.

## Constructions implemented

### Singer17 (proof of the seed criterion)

Over GF(17^3), let x be primitive and
`D={i mod 307 : Tr(x^i)=0}`, where
`Tr(y)=y+y^17+y^289`. Multiplication by a nonzero GF(17) scalar changes an
exponent by a multiple of 307, so the condition is well defined modulo 307.
The trace-zero projective line has 18 points. The implemented primitive
relation is `x^3=3+2*x^2` over F_17, giving

```
D = [3,18,42,44,45,51,100,111,121,129,134,151,165,215,253,278,290,306].
```

The program also checks directly that every nonzero residue modulo 307 occurs
exactly once as an ordered difference. Thus every subset remains modular Sidon.

### Bose--Chowla17

In GF(17^2), with primitive x satisfying `x^2=3+4*x`, select the 17 exponents
for which `x^i-x` lies in F_17. The resulting ruler modulo 288 is

```
B = [1,5,27,39,47,50,64,74,79,80,130,161,174,222,229,231,250].
```

It is directly audited at 272/272 directed differences and 153/153 sums before
any deletion or lift.

### Ruzsa / CRT (short proof)

For prime p and primitive root g modulo p, define

```
A_g = {(i,g^i) : i in Z_(p-1)} subset Z_(p-1) x F_p.
```

If two unordered pair sums agree, their first coordinates give equality of the
products `g^i g^j`; their second coordinates give equality of `g^i+g^j`.
Consequently the two unordered pairs are roots of the same quadratic, hence
are identical. This also handles doubles. CRT identifies the product group
with the cyclic group of order p(p-1).

At p=17, g=3 this produces the verified 16-mark ruler modulo 272

```
[5,29,42,75,132,134,140,152,159,162,163,201,206,215,241,256].
```

At p=19, g=2 it produces 18 marks modulo 342. Changing the primitive root does
not enlarge the direct orbit searched here: if `u=r^(-1) mod (p-1)` and
`u=1 mod p`, multiplication by the CRT unit u sends A_g to A_(g^r).

The construction context and multiply/sort/scan method were checked against
Rokicki--Dogon, *Possibly Optimal Golomb Rulers Calculated for 160 to 40,000
Marks*, https://cube20.org/golomb/ and its continuation
https://cube20.org/golomb/indexp2.html . Their pages distinguish standard and
modular rulers and describe Singer, affine/Bose, and Ruzsa constructions; the
implementation and computations here are my own.

## Direct canonical-residue censuses (all COMPLETE)

For every source seed, vary all stated deletions, every unit multiplier in the
source modulus, and one cut at each retained mark. Cuts in an interval between
consecutive retained marks give the same raw differences up to common
translation. Then audit all 240 directed differences and, on a directed hit,
all 136 sums at the target modulus.

| family | source | deletions | units | cuts/source | candidates per target | best directed over seven targets |
|---|---:|---:|---:|---:|---:|---|
| Singer17 | 307, 18 marks | 153 pairs | 306 | 16 | 749,088 | 236,236,237,238,236,236,237 |
| Bose17 | 288, 17 marks | 17 singles | 96 | 16 | 26,112 | 234,236,236,236,238,236,239 |
| Ruzsa17 | 272, 16 marks | none | 128 | 16 | 2,048 | 231,234,235,234,235,234,235 |
| Ruzsa19 | 342, 18 marks | 153 pairs | 108 | 16 | 264,384 | 226,228,228,226,232,230,228 |

The best-directed entries are ordered as 308,309,310,311,314,315,316. Every
entry in every table row has `hits=0`. Exact witnesses for the best scores,
multipliers, cuts, and extractor source lines are in the corresponding logs.

These are not conclusions about rounded, repositioned, repaired, carried, or
unrelated rulers.

## Exact repairs of the 14 best direct Singer/Bose seeds

One replacement means deleting one mark and inserting one residue. The
one-replacement shell of every best seed was checked separately (`singer17_repair1.py`,
`bose17_repair1.py`): no hits. The generic C++ enumerator then used the exact
hereditary prune: any subset of a directed-Sidon set must itself be directed
Sidon, so a colliding intermediate cannot be fixed by adding marks.

For each of the 14 seeds, exhaustive radii 2,3,4,5 all finished with zero hits.
The combined logs are `algebraic_repair2.log`, `algebraic_repair_r3_all.log`,
`algebraic_repair_r4_all.log`, `algebraic_repair_r5_all.log` (with case 13 run
individually at radii 3 and 4 as well). At the best Bose seed at 316, radius 6
also finished with zero hits:

```
valid 10-mark bases:                   5,005
candidates tested at size 11:       1,531,530
candidates tested at size 12:      26,955,493
candidates tested at size 13:     107,478,863
candidates tested at size 14:      74,722,022
candidates tested at size 15:       8,471,750
candidates tested at size 16:         821,315
directed-valid 16-mark candidates:            0
```

Scope: fixed input coordinates and replacement radius only; this is not local
rigidity under affine maps, carries, or arbitrary simultaneous reshaping.

## Whole-family exact hybrid censuses

These enlarge the repair search from 14 representatives to the full direct
families.

1. **One addition after deleting one source mark.** For each direct 16-mark
   representative, each deletion giving a valid 15-mark base, and every possible
   inserted residue, the final 16-mark object was checked. Complete per target:
   26,112 Bose sources and 749,088 Singer sources, zero hits. Full base/extension
   counts are in `family_repair1_bose.log` and `family_repair1_singer.log`.

2. **Two arbitrary additions to every algebraic 14-mark base.** Complete per
   target: 913,920 Bose bases and 13,109,040 Singer bases, zero hits. Pruning
   was done after the first addition. Full counts are in
   `family_extend2_bose.log` and `family_extend2_singer.log`.

3. **Three arbitrary additions to every algebraic 13-mark base.** Complete per
   target: 2,970,240 Bose bases and 34,083,504 Singer bases, zero hits. Added
   residues were enumerated in increasing order, so no final set is lost;
   colliding 14/15-mark intermediates were pruned exactly.

   Across the seven targets, the number of directed-valid 15-mark intermediates
   ranged as follows (duplicates across different bases included):

   | family | minimum | maximum | full 16-mark checks minimum | maximum |
   |---|---:|---:|---:|---:|
   | Bose17 | 2,164 | 11,764 | 323,414 | 1,575,608 |
   | Singer17 | 11,352 | 35,796 | 1,372,986 | 4,604,556 |

   Every full check had a collision. Exact per-target counts and termination
   status are in `family_extend3_bose.log`, `family_extend3_singer.log`.

Completeness argument for this restricted domain: any final object in such a
shell contains one of the enumerated algebraic bases. Its added residues have a
unique sorted order. Every proper prefix is a subset of a Sidon final object,
hence valid, so that sorted branch is never incorrectly pruned. Enumerating
units and all mark cuts covers the stated canonical affine source family. A
cut translation changes only the final object's coordinates by a common shift,
which preserves both certificates and is covered by the unrestricted added
residues. Nothing outside this source-and-radius domain is excluded.

## Independent carries (all COMPLETE)

For each best seed with source modulus n, independently choose for each mark
`a` either representative `a` or `a+n`, then reduce modulo target v. This moves
a mark by 0 or n-v and is not a shared rounding phase. All 2^16=65,536 carry
patterns were tested for each of the 14 seeds: zero hits. In every case the
best directed score was attained by carry mask zero (the original direct lift).
See `carry_lift_census.cpp` and `carry_lift_census.log`.

## Terminated / incomplete attempt

A four-addition extension from every Bose 12-mark affine subset was compiled
with `_GLIBCXX_ASSERTIONS` and run by

```
./family_extend4_census 0 > family_extend4_bose.log
```

The call was killed at the 600-second tool limit. Its log is empty: no hit was
printed before timeout, but no target census in this run completed. This is
**UNKNOWN**, not a negative certificate. The Singer four-addition domain was not
run. The empty log and source are retained to prevent presenting the attempt as
complete. No process remained after the tool timeout (checked with `ps`).

## Research inheritance / decisive next test

The algebraic constructions repeatedly produce near misses, but neither very
close collision count nor moderate repair radius predicts success. The most
compressed example, the single antipodal collision at 316, has no repair within
six replacements. Whole-family three-addition search also fails. A successor
should not rerun these terminated domains.

The smallest unfinished test on this exact route is the already coded Bose
12-base/four-addition census, partitioned by target and base index and carrying
periodic progress counters. It needs an honest completion bound or a smarter
meet-in-the-middle extension before another whole-family run is worthwhile.
The timed run establishes feasibility neither of the census nor of a witness.

For the interval prize, these cyclic computations provide no new asymptotic
upper or lower bound. Singer/Bose/Ruzsa give modular Sidon mechanisms, but the
failed lift/replacement shells do not imply a uniform way to control linear
positive differences after reassembly. No atlas eye is claimed here: the useful
instrument on this route was the hereditary directed-difference test itself,
which made very large but exact algebraic neighbourhood searches possible.

## Replay map

Core generators/censuses:

* `singer17.py`, `singer17_census.cpp`, `singer17_census.log`
* `bose17.py`, `bose17_census.py`, `bose17_census.log`
* `ruzsa.py`, `ruzsa_census.cpp`, `ruzsa_census.log`
* `family_repair1_census.cpp` and both corresponding logs
* `family_extend2_census.cpp` and both corresponding logs
* `family_extend3_census.cpp` and both corresponding logs
* `algebraic_repair_radius.cpp` and radius logs
* `carry_lift_census.cpp`, `carry_lift_census.log`
* `independent_verify.py`, `independent_verify.json`

Representative commands (run in this directory):

```
python3 independent_verify.py > independent_verify.json
python3 singer17.py
python3 bose17.py
python3 ruzsa.py
g++ -O3 -std=c++17 singer17_census.cpp -o singer17_census
./singer17_census > singer17_census.log
g++ -O3 -std=c++17 family_extend3_census.cpp -o family_extend3_census
./family_extend3_census 0 > family_extend3_bose.log
./family_extend3_census 1 > family_extend3_singer.log
g++ -O3 -std=c++17 carry_lift_census.cpp -o carry_lift_census
./carry_lift_census > carry_lift_census.log
```

The longest completed Singer three-addition run took about 268 seconds in this
VM. No negative result above depends on a solver returning UNKNOWN, a stochastic
stopping rule, or the timed-out four-addition attempt. Source/log hashes are in
`SHA256SUMS`.
