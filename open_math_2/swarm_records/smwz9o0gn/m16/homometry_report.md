# Exact homometric rigidity of the displayed object

**Status.** The normalization and completeness arguments below are proofs.
The finite leaf enumeration is a computation, run twice with independent
state representations. This is a homometry result; it does not assert
unrestricted nonexistence of a 16-mark Sidon set modulo 319.

## Statement

For a 16-subset `A` of `Z_319`, let

```
D_A(d) = # { (a,b) in A^2 : a != b and b-a = d (mod 319) }.
```

Let `S={0,54,265,193,118,260,96,230,259,227,317,149,14,248,240,310}`.
Then every 16-subset `A` with `D_A = D_S` has the form `S+c` or `-S+c`
for some `c in Z_319`. In other words, the complete directed difference
multiset determines `S` up to translation and reflection.

The same statement holds if only the multiset of 120 undirected circular
pair distances is given: in an odd cyclic group it determines each
`D_A(d)` by pairing the two orientations.

## Exact spectrum and normalization

Direct exact enumeration gives

```
D_S(54) = D_S(265) = 2,
D_S(d) = 1 for 236 other residues,
D_S(d) = 0 otherwise.
```

The pairs at `+54` are `0 -> 54` and `265 -> 0`. The opposite class `265`
contains their reverses. Multiplication by

```
u = 54^(-1) = 65 (mod 319)
```

normalizes the doubled difference to `1`. The normalized set is

```
T = 65*S
  = {0,1,14,53,81,104,115,170,179,189,247,272,276,288,312,318}.
```

Its only repeated directed classes are `+1` and `-1`, both twice.

Now let `D_A=D_S`, and select its two ordered pairs with difference `54`.
If they have the same initial point, or the same terminal point, they are
the same ordered pair. If they share only a cross endpoint, their union is
a three-term arithmetic progression. If they share both cross endpoints,
then `2*54=0 mod 319`, impossible.

The remaining possibility is two disjoint pairs `(a,a+54)` and `(c,c+54)`.
But then the four points also give

```
(a,c) and (a+54,c+54),
```

two ordered pairs with difference `c-a`. For four distinct points this
class is not `+54` or `-54`, so it would be a second undirected doubled
class, contrary to `D_A=D_S`. Hence only the three-term-progression case
can occur.

Translating the progression's middle point to zero and multiplying by 65
therefore reduces every homometric `A` to a set containing the common base

```
B = {-1,0,1} = {318,0,1}.
```

This normalization loses no cases.

## Exhaustive normalized search

The base already uses the two classes `+1` and `-1` twice, and uses `+2`
and `-2` once. Every other present target class has capacity one.
Consequently, after choosing the base, a new mark `x` is admissible exactly
when all the directed differences

```
{x-a, a-x},  a in current_set
```

lie in the 238-class target support and are pairwise fresh relative both
to one another and to all previously used singleton classes.

There are 136 vertices admissible relative to the initial base. The search
adds 13 further vertices in strictly increasing numerical order. At each
node it computes all admissible subsequent vertices and prunes only if
fewer remain than the number of marks still required. Every vertex of a
complete solution passes the test at every prefix (freshness is monotone),
so increasing-order induction visits every normalized solution. At a
16-mark leaf, all 240 directed pairs have respected the target capacities;
their total cardinality therefore forces exact equality with the target
spectrum.

The persistent-bitset implementation visited exactly 982817 nodes and
reached exactly two leaves:

```
-T = {0,1,7,31,43,47,72,130,140,149,204,215,238,266,305,318};
 T = {0,1,14,53,81,104,115,170,179,189,247,272,276,288,312,318}.
```

Reversing the normalization proves the stated `S+c` / `-S+c` classification.

As an additional check of the endpoint case split, `homometry_all.cpp`
explicitly tested all 316 normalized four-point bases `{0,1,x,x+1}`,
`x=2,...,317`, for the disjoint configuration. All violate the target
multiplicities. Its aggregate output is:

```
CASES 317 VALID_BASES 1 TOTAL_NODES 982817 TOTAL_SOLUTIONS 2
```

## Reproduction and independent checks

From this directory:

```
g++ -O3 -march=native -std=c++17 homometry.cpp -o homometry
./homometry 20 > homometry_solutions.txt 2> homometry.log

g++ -O3 -march=native -std=c++17 homometry_bitset.cpp -o homometry_bitset
./homometry_bitset > homometry_bitset_solutions.txt 2> homometry_bitset.log

g++ -O3 -march=native -std=c++17 homometry_all.cpp -o homometry_all
./homometry_all > homometry_all_solutions.txt 2> homometry_all.log
```

The first program uses mutable multiplicity counters. The second instead
uses persistent bitsets and explicitly recomputes the full spectrum at
every leaf. Their solution files are byte-identical; both have SHA-256

```
0b6f342d8d3be3e1bfe39c88c92275dd3be9780a8586c3572a02eb7744a6da3f.
```

Both independently visit 982817 nodes. A slower Python persistent-set
cross-check was started twice but did not finish within its 120-second
limits; it is not used as evidence.

## Interpretation for Eye 3 / Face Lab

A full center-lifted or root-of-unity chord-trace multiset encodes the 120
undirected circular distances. The classification therefore also says that
this particular complete trace multiset has only the two normalized
realizations above. A true Sidon set necessarily has a different profile
(all 120 undirected classes simple). This is a spectral/homometric rigidity
statement about the supplied object, not a selection rule for repairing it.
