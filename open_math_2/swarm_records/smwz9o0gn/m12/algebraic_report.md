# Structured 16-mark constructions modulo 319 (m12)

## Scope and outcome

No 16-mark Sidon witness (240 distinct directed differences) was found in any
of the finite construction families below. These are **finite-family negative
computations, not a global impossibility theorem for Z_319**, and this report
does not replace the separate exact repair certificate for the supplied S.

Every candidate mentioned in a positive or "near" statement was checked as a
set of residues modulo 319. All searches tag the transformed parameters, not
just a best score, so every claimed hit would be independently reproducible.

## 1. Direct lifts of finite-field modular rulers

For a parent Sidon set A in Z_N, the search selects a 16-mark subset (where
indicated), chooses a retained point c as a cut, and enumerates every unit u
modulo N:

    D = { (u*(a-c) mod N) : a in A_subset }.

If N>319, only D contained in {0,...,318} is lifted. Since the original set
is modular Sidon, equal ordinary positive differences are already excluded.
After direct embedding, a new collision can only identify e with 319-e, i.e.
two positive differences e,f with e+f=319. The implementations nevertheless
use direct directed-differences checks before accepting any zero-score case.
An earlier orientation error (`(D[j]-D[i]) % N` instead of `abs(D[j]-D[i])`)
was corrected before these final logs were generated.

The parent constructors and checks are in `direct_lifts.py` and `singer16.py`;
further scans are in `search_more_lifts.py` and `welch17_all.py`. The searches
assert the parent's full directed-difference count. Results:

| family | retained/deletion rule | fitting parameter variants tested | best loss from 240 |
|---|---:|---:|---:|
| Bose-Chowla q=16, N=255 | 16 of 16 | 2,048 | 4 |
| Welch/Ruzsa p=17, N=272 | each of 8 primitive roots, 16 of 16 | 2,048 per root | 4 |
| Bose-Chowla q=17, N=288 | delete 1 of 17 | 26,112 | 2 |
| Singer q=16, N=273 | delete 1 of 17 | 39,168 | 2 |
| Welch/Ruzsa p=19, N=342 | delete 2 of 18 | 94,572 | 12 |
| Bose-Chowla q=19, N=360 | delete 3 of 19 | 247,224 | 8 |

No row produced score zero. See `logs/direct_lifts.log`,
`logs/welch17_all.log`, `logs/singer_lifts.log`,
`logs/welch19_lifts.log`, and `logs/bose19_lifts.log`.

## 2. CRT projections of the 28-point Welch family modulo 29

For every primitive root g modulo 29 and every nonzero vertical scale c, two
orientations of the projected graph were tested. For the first orientation,

    A_i = CRT_11,29(i mod 11, c*g^i mod 29),    i in Z_28,

and the dual is A_i=CRT_29,11(i, (c*g^i mod 29) mod 11).
For each fixed collection {A_i}, a 16-subset collision exists precisely when
all vertices supporting two equal directed differences are selected. Every
such 3- or 4-vertex support was encoded as a finite Boolean constraint; CP-SAT
then imposed subset sum 16. All 12*28=336 models in each orientation (672 in
total) returned INFEASIBLE. This rules out 16-subsets only of these explicitly
projected graphs. Code and logs: `crt_cpsat_scaled.py`, `logs/crt_scaled_0.log`,
and `logs/crt_scaled_1.log`.

## 3. Published ordinary Golomb-ruler subfamilies

`subruler_search.cpp` enumerates every 16-mark subset of the published best
ordinary rulers with 16 through 25 marks listed below (hard-coded in the C++
source), reduces the selected marks modulo 319, and counts both d and 319-d
for each positive difference. It tested 3,124,550 subsets and found no
240-difference example. The only order-16 parent in that file gives 238
distinct directed differences. The separately checked lexicographically first
optimal order-16 ruler (OEIS A079467) gives only 230.

Data provenance: Rokicki and Dogon's `rulers-all-00.zip` at
https://cube20.org/golomb/rulers-all-00.zip (described at
https://cube20.org/golomb/), SHA-256
`46882140622d84b005b98423d293d44e156992850b59140994b2bfe63f3cad02`.
Raw scan output is `subruler_search.log`.

## 4. Exact <=3-mark neighbourhoods of seven near-lifts

The closest lifted examples include three inequivalent-looking 238/240
objects (their directed difference multisets are verified independently):

* Bose17b: `[0,33,47,57,63,68,70,113,128,132,154,157,166,174,205,206]`;
* Singer16: `[0,11,32,33,60,68,75,77,80,106,131,147,161,165,171,184]`;
* Rokicki16: `[0,3,11,13,28,44,76,83,112,113,118,132,136,158,170,179]`.

`near_repair_audit.py` exhaustively proves that none of these three, nor four
additional 236/240 algebraic lifts listed in its `CANDIDATES`, has a Sidon
16-set reachable by changing at most three marks.

Completeness argument for each stated candidate B: for r in {1,2,3}, every
r-subset R of B is removed. If K=B\R is not already Sidon, no completion can
repair a collision wholly inside K and it is discarded. Otherwise every x
outside K for which K+{x} is Sidon is enumerated. At r=1 this checks every
completion. At r=2 every pair in this candidate list is checked. At r=3 every
pair is checked and then every triple in the candidate list is checked. Any
set T at distance <=r appears under R=B\T, so no case is omitted.

For all seven candidates the final JSON has zero `candidate_points` at level
1, zero `candidate_pairs` at level 2, and zero `candidate_triples` at level 3.
See `near_repair_audit.json` for exact core/extension counts.

## Reproduction

From this directory:

```sh
python3 direct_lifts.py
python3 welch17_all.py
python3 search_more_lifts.py singer
python3 search_more_lifts.py welch19
python3 search_more_lifts.py bose19
python3 crt_cpsat_scaled.py 0
python3 crt_cpsat_scaled.py 1
g++ -O3 -std=c++17 subruler_search.cpp -o subruler_search
./subruler_search
python3 near_repair_audit.py
```

The first seven no-result claims are computations over explicitly enumerated
families. The <=3-neighbourhood claims have the short completeness argument
above. No global C(319)<16 conclusion follows.
