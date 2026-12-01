# Eye 3 on the 16-mark object modulo 319

All computations below are reproduced by `charge_reader.py` (Python standard library; all assertions pass). Sort the given set as
\[
S=\{0,14,54,96,118,149,193,227,230,240,248,259,260,265,310,317\}.
\]
Write an ordered difference pair as `(a,b)`, meaning `b-a`.

## 1. What the unmodified and naive modular readers see

**Ordinary integer Eye 3: S is Sidon.** The 120 positive integer differences `b-a`, for `a<b` in the sorted list, are all distinct. Thus the original integer traces `2-4(b-a)^2` are all distinct. They do not detect the cyclic wraparound obstruction.

**Directed modular differences: 238 values.** The only collisions are
\[
54:\ (0,54),(265,0),\qquad 265:\ (0,265),(54,0).
\]
Their multiplicity histogram is `236 singleton classes + 2 double classes`. Equivalently, the unordered circular-distance collision is between `(0,54)` and `(0,265)`, both at distance 54.

**Naive reduction of the quadratic trace modulo 319: 79 values.** Its histogram is
`39 singleton classes + 39 double classes + 1 triple class`, accounting for 120 pairs. There are 40 non-singleton trace classes. In particular, trace 141 is shared by
`(0,54)`, `(0,265)`, and `(118,317)`. The repeated traces are listed exactly in `charge_reader.out`.

This is not a usable cyclic Sidon criterion. Since `319=11*29`, there are only 90 squares in `Z_319`, including zero, hence only 89 possible traces of nonzero differences (multiplication by `-4` and addition of `2` are bijective). Consequently **every** 16-mark set has at least `120-89=31` excess occurrences in its quadratic trace spectrum, even if it is genuinely cyclic Sidon. CRT permits `x^2=y^2 (mod 319)` with independent sign choices modulo 11 and 29, not just `x=±y` globally.

## 2. Odd powers do not solve the problem by themselves

Cubing is a permutation of `Z_319`: modulo each prime `p=11,29`, `gcd(3,p-1)=1`, so it permutes units and fixes zero; CRT combines these permutations. Therefore `2-4d^3 (mod 319)` merely relabels directed differences. It has 238 directed values for S, exactly as above.

On sorted integer pairs, cubic traces instead have 120 distinct values, so again miss the wraparound collision. More generally, no translation-invariant ordered-pair kernel `K(a,b)=f(b-a)` can distinguish two ordered pairs having the same directed difference: their traces are necessarily identical. A pair reader for unordered cyclic pairs must at least retain the symmetric circular-distance class, not collapse it further through quadratic residues.

## 3. A modified charge that does read cyclic Sidon correctly

Replace the straight-line second charge coordinate `-a` by a point on the unit circle,
\[
q_a=(1,u_a),\qquad u_a=\exp(2\pi i a/319),
\]
and use the same squared-distance trace law on the charge difference:
\[
\tau(a,b)=2-4|q_a-q_b|^2
=2-4|u_a-u_b|^2
=8\cos(2\pi(a-b)/319)-6.
\]
(The original `M` matrices were not specified, so this is explicitly a modified trace kernel, not a claim about the unmodified matrices.)

For an unordered pair define the circular distance `rho(a,b)=min((b-a) mod 319,(a-b) mod 319)`. It lies in `{1,...,159}` for distinct marks, and
\[
\tau(a,b)=8\cos(2\pi\rho(a,b)/319)-6.
\]
Cosine is strictly decreasing on `[0,pi]`, while `2*pi*rho/319<pi`; hence the trace is injective on all 159 possible undirected cyclic difference classes. Therefore a 16-mark subset of `Z_319` is directed-difference Sidon **if and only if** its 120 unordered-pair chord traces are distinct.

For S the spectrum has exactly 119 values: 118 singleton traces and one double trace. The doubled trace is
\[
\tau=8\cos(108\pi/319)-6\approx-2.1142515329930225,
\]
attained precisely by `(0,54)` and `(0,265)`. Thus this modified reader distinguishes S from every true cyclic Sidon set and names exactly the colliding unordered pairs, with no CRT coincidences.

An exact finite-ring alternative is `T(a,b)=2-4*rho(a,b)^3 (mod 319)`. Since cubing is a permutation, it also has exactly one double trace, namely 171, for the same two pairs. The chord version is more charge-geometric; this version avoids floating-point evaluation.

## 4. A higher-order integer reader

Let `r(d)` count ordered representations of `d` as `b-a`, including `r(0)=16`. The four-charge/additive-energy statistic is
\[
E=\sum_d r(d)^2=\frac1{319}\sum_{t=0}^{318}|\widehat S(t)|^4,
\qquad \widehat S(t)=\sum_{a\in S}e^{2\pi i t a/319}.
\]
Every 16-mark cyclic Sidon set has `E=16^2+240=496`; S has `E=256+236+2*4=500`. So this higher-order reader also separates S, but unlike the chord pair traces it does not by itself name the two pairs. The only nontrivial ordered three-term APs are `(54,0,265)` and `(265,0,54)`, another exact formulation of the sole defect.

**Status:** trace computations are COMPUTATION; the 89-square bound, cubing permutation, chord injectivity, and energy formulas above are PROOF. No 240/240 repair is claimed here.
