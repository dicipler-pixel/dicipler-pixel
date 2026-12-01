# Verification report: the doubled class at 319

## Outcome

**No set obtained from the displayed 16-mark set by changing one, two, or three
marks is a directed-difference Sidon set modulo 319.** This is a complete finite
computation, with a short proof that the cases omitted by the reduced table are
irrelevant. It is not a claim that an unrestricted 16-mark Sidon set modulo 319
does not exist, and it implies nothing about the other open moduli.

There is no probabilistic component and no guess in the negative result.

## 1. What is doubled?

Write

\[
A=(0,14,54,96,118,149,193,227,230,240,248,259,260,265,310,317).
\]

Direct enumeration gives 240 ordered off-diagonal pairs and 238 directed
difference residues. The only repeated residues are

\[
\begin{aligned}
54 &: 0-265=54-0=54 \pmod {319},\\
265 &: 0-54=265-0=265 \pmod {319}.
\end{aligned}
\]

These are the two orientations of one undirected collision: both `{0,54}` and
`{0,265}` have circular distance 54. Thus 236 directed residues occur once and
two occur twice.

`CyclicSidon.lean` defines the index type of ordered off-diagonal pairs and the
map to directed differences. It proves the equivalence with the usual
four-index quantification, kernel-evaluates the cardinality 240 and the image
cardinality 238, and certifies the first collision. It uses `by decide`, not
`native_decide`, and contains no `sorry`. A positive smoke test certifies that
`{0,1,3}` is cyclic Sidon modulo 7. The command

```sh
lean CyclicSidon.lean
```

exits successfully.

## 2. Complete enumeration for every 1--3 mark replacement

For an exact `r`-mark repair, let `R` be the `r` removed marks, let
`K=S\R`, and let `B` be the `r` genuinely new marks, so `B` is disjoint from
`S`. If `K union B` is Sidon, then, because the Sidon property is hereditary,

1. `K` is Sidon;
2. for every `a in B`, `K union {a}` is Sidon.

Consequently, if `E(K)` is the set of **genuinely new** one-mark Sidon
extensions of `K`, a completion requires `|E(K)| >= r`.

`repair_audit.py` enumerates every one of the 16, 120, and 560 possible removed
subsets, tests every retained core by a generic full directed-difference
predicate, and tests all 303 marks outside `S` singly. No collision-vertex or
symmetry filter is used. Its exact results are:

| r | Sidon cores K | histogram of `|E(K)|` | total | maximum | required |
|---|---:|---|---:|---:|---:|
| 1 | 3 | `0:3` | 0 | 0 | 1 |
| 2 | 42 | `0:41, 1:1` | 1 | 1 | 2 |
| 3 | 274 | `0:215, 1:56, 2:3` | 62 | 2 | 3 |

The unique size-two core with one new extension is `R=(54,149)`,
`E(K)={40}`. The three size-three cores with two new extensions are

```text
R=(14,54,317), E(K)={145,191}
R=(54,149,193), E(K)={40,184}
R=(54,149,240), E(K)={40,217}
```

In every case `|B|=r` exceeds `|E(K)|`, a contradiction. This proves that no
completion exists. It also covers all repairs using fewer than three marks;
the unmodified `r=0` object is already known to collide.

The run exits successfully and prints

```text
certificate_sha256 8dafd67ad35c5db67fc41d62416bb00a36bb285cfd22c60baa2393295d747f69
COMPLETENESS: max allowed counts 0,1,2 < r=1,2,3; no replacement exists
```

`repair_certificate.json` records all 319 Sidon-core rows and their allowed
sets. An independent recursive final-pair enumeration by member m5 also found
zero completions (d1/f2), agreeing with this shorter common-extension argument;
that independent run is reproduced in `full_recursion_crosscheck.out`.

Reproduce with:

```sh
python3 repair_audit.py
```

## 3. Face Lab: the cyclic shape ball is not a rigidity proof

The sorted cyclic gaps are

\[
g=(14,40,42,22,31,44,34,3,10,8,11,1,5,45,7,2),\qquad \sum g_i=319.
\]

A cyclic 16-mark object has 16 gaps and hence a fixed-sum tangent space of
dimension 15. Fixing the wrap gap `g15=2` leaves the brief's literal
15-gap, dimension-14 model. Both were checked. Among `C(120,2)=7140`
pair-comparison walls, 5339 have nonnested mixed-sign supports; the rest are
impossible equalities in positive gap coordinates.

The unique active wall is

\[
g_0+g_1-g_{13}-g_{14}-g_{15}=54-54=0.
\]

It is precisely the `{0,54}` versus `{0,265}` defect. Its Euclidean distance
is zero. In the full model its projected squared norm is `79/16`; in the
fixed-diameter model it is `4`. The nearest nonzero walls have respective
distances approximately `0.2773500981` and `0.2839809171`.

For the full model, the projected active-wall normal lifts to

\[
v=(17,17,1,1,1,1,1,1,1,1,1,1,1,-15,-15,-15),\qquad \sum v_i=0,
\]

with active residual derivative `w.v=79`. Exact ray enumeration gives a new
wall first at `t=1/48` on `+v` and at `t=1/49` on `-v`. Therefore

\[
0<t<1/48 \quad\text{or}\quad -1/49<t<0
\]

leaves the active wall without crossing any wall. In the fixed-diameter model
the analogous intervals are `0<t<1/60` and `-1/45<t<0`.

Thus there are genuine, explicit local collision-free directions. However,
none of these intervals contains an integer-gap deformation along that normal:
integer parameters have spacing 1 in the full model and `1/15` in the
fixed-diameter model. Real wall steering therefore does not supply a repair.

The separate LP request to increase the distance to **every** wall has zero
positive margin in these computations. This is not an avoidance criterion. If
coordinate walls are included, literal all-wall distance increase is already
impossible because all gap derivatives would be positive while their sum is
zero. Even for collision walls alone, decreasing some nonzero distances does
not mean crossing them. Hence a zero all-wall-increase margin must not be
promoted into a local-rigidity theorem. The impossibility result comes only
from the complete discrete enumeration above.

See `face_shape_crosscheck.out`, generated by independently rerunning the exact
wall/ray implementation, for the wall totals, normals, distances, and ray
endpoints.

## 4. Eye 3: which reader sees the modular defect?

**Ordinary integer reader.** On the sorted integer marks, all 120 positive
integer differences are distinct. Consequently the original traces
`2-4(b-a)^2` are all distinct: Eye 3 sees an integer Sidon ruler and misses
the cyclic wraparound defect.

**Naive quadratic reduction modulo 319.** The 120 unordered-pair traces have
only 79 values, with multiplicities `39x1,39x2,1x3`. In particular trace 141
belongs to `(0,54)`, `(0,265)`, and `(118,317)`. This reader cannot certify any
16-mark cyclic Sidon set: there are only 90 squares modulo `319=11*29`
including zero, hence only 89 traces from nonzero differences. Every such
120-trace spectrum must have at least 31 excess occurrences.

**Odd-power modification alone.** Cubing permutes `Z_319`, since
`gcd(3,11-1)=gcd(3,29-1)=1`. Cubic traces of directed modular differences
therefore merely relabel the original 238 residues; they do not repair the
reader.

**A charge assignment that does separate it.** Use

\[
q_a=\bigl(1,e^{2\pi i a/319}\bigr),\qquad
\tau(a,b)=2-4|q_a-q_b|^2
       =8\cos\bigl(2\pi(a-b)/319\bigr)-6.
\]

For an unordered pair, let
`rho=min((a-b) mod 319,(b-a) mod 319)`. Distinct marks give
`1 <= rho <= 159`, so cosine is strictly injective on all these circular
distance classes. A 16-mark set is directed-difference cyclic Sidon if and only
if all 120 chord traces are distinct.

For `S`, there are exactly 119 traces: 118 singletons and one double at
`rho=54`, precisely for `{0,54}` and `{0,265}`. The doubled real trace is
approximately `-2.1142515329930225`. An entirely exact alternative is
`2-4*rho^3 mod 319`, whose doubled value is 171.

At the four-charge level, additive energy also separates the object:

\[
E(S)=16^2+236+2\cdot 2^2=500,
\qquad E(\mathrm{Sidon})=16^2+240=496.
\]

The trace counts and exact trace 171 were rerun successfully; see
`reader_crosscheck.out`.

## Status classification

* **PROOF:** the hereditary-extension completeness argument, chord-trace
  injectivity, the 89-trace bound, the energy identity, and the explanation
  why real wall avoidance is not integer rigidity.
* **COMPUTATION:** exhaustive core/extension table, Lean kernel decisions,
  exact wall/ray computations, and trace spectra.
* **GUESS:** none.
