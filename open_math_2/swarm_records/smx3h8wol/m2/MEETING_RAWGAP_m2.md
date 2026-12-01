# Raw-gap counterexample hunt — member m2

## Outcome

I exhaustively searched cyclic planar difference sets for **every integer parameter $2\le q\le13$**, where $v=q^2+q+1$ and $k=q+1$, with the normalization $\{0,1\}\subset D$. For each nonempty order, the run found one affine orbit and the following worst-unit raw gap $A(D)$. The orders $q=6,10,12$ yielded no cyclic planar difference set.

This is a finite counterexample census, not an asymptotic result. It contains no non-Singer affine orbit: for prime-power $q$, Singer's existence theorem identifies the unique orbit as the Singer orbit. No bounded-gap infinite family was found **or ruled out**, and the requested logarithmic growth remains **OPEN**.

Even a proof of the logarithmic raw-gap bound would improve only the lower construction, along its constructed sequence $N_q$, by a lower-order logarithmic term. It would not be the Erdős prize. Nothing in this report asserts an upper bound for $h(N)$ or an all-$N$ lower-bound conclusion.

## Exact census

Here `count` is the number of normalized representatives containing $\{0,1\}$, $R=A/(v/k)=Ak/v$, and $c_{\ln}=R/\ln k$. Integer and rational values are exact. The last column is a floating-point diagnostic only. Every emitted value of $\min_D A(D)$ equals $\max_D A(D)$ because there is one affine orbit.

| q | v | k | count | affine orbits | A | $R$ exact | $R$ decimal | $c_{\ln}$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2 | 7 | 3 | 2 | 1 | 4 | 12/7 | 1.7142857143 | 1.5604101028 |
| 3 | 13 | 4 | 4 | 1 | 7 | 28/13 | 2.1538461538 | 1.5536715825 |
| 4 | 21 | 5 | 2 | 1 | 10 | 50/21 | 2.3809523810 | 1.4793688918 |
| 5 | 31 | 6 | 10 | 1 | 14 | 84/31 | 2.7096774194 | 1.5122997623 |
| 6 | 43 | 7 | 0 | 0 | — | — | — | — |
| 7 | 57 | 8 | 12 | 1 | 22 | 176/57 | 3.0877192982 | 1.4848791064 |
| 8 | 73 | 9 | 8 | 1 | 28 | 252/73 | 3.4520547945 | 1.5710978432 |
| 9 | 91 | 10 | 12 | 1 | 36 | 360/91 | 3.9560439560 | 1.7180880603 |
| 10 | 111 | 11 | 0 | 0 | — | — | — | — |
| 11 | 133 | 12 | 36 | 1 | 48 | 576/133 | 4.3308270677 | 1.7428530235 |
| 12 | 157 | 13 | 0 | 0 | — | — | — | — |
| 13 | 183 | 14 | 40 | 1 | 56 | 784/183 | 4.2841530055 | 1.6233648877 |

The maximum observed ratio over all emitted sets and all their units is $576/133=4.330827067669\ldots$ at $q=11$. The new small-Singer values in this lane are $A=28$ at $q=8$ and $A=36$ at $q=9$. The values at $q=4,5,7,11,13$ reproduce the coordinator's corresponding entries.

Search-node diagnostics are in `rawgap_census.csv` and each `planar_q*.json`. In particular, the completed $q=12$ null search visited 2,231,703,270 nodes (166.897 seconds on its final four-thread run), and the completed $q=13$ search visited 21,867,982,922 nodes (2505.24 seconds). Runtime is environment-dependent and is not a mathematical datum.

A maximizing $q=13$ certificate is

$$D=\{0,1,3,16,23,28,42,76,82,86,119,137,154,175\},\qquad U=16,\qquad G=56.$$

The full 40 witnesses, their maximizing and minimizing units, and their affine canonical representatives are in `planar_q13.json`.

## Why the enumeration is complete — PROOF

1. A $(v,k,1)$ cyclic difference set has exactly one ordered pair $(b+1,b)$ with directed difference $1$. Translating by $-b$ gives a representative containing $0$ and $1$. Cyclic gaps are unchanged by translation. Moreover, within a fixed translation class this normalized representative is unique.
2. The C++ search enumerates increasing integer tuples $0<1<a_3<\cdots<a_k<v$. It therefore considers every normalized set once as a candidate, without imposing any multiplier or Singer assumption.
3. When adding $x$, it computes both directed differences $x-y$ and $y-x\pmod v$ for every existing point $y$. It rejects $x$ if any difference is zero, was already used, or occurs twice among the new pairs. The loop bound leaves enough larger residues for the remaining points.
4. At depth $k$, there are $k(k-1)=v-1$ distinct nonzero directed differences in a group with $v-1$ nonzero residues. Hence every nonzero residue occurs exactly once. Thus every and only the desired difference sets survive.

For each surviving $D$, a separate loop enumerates every $1\le U<v$ with $\gcd(U,v)=1$, sorts $\{Ua\bmod v:a\in D\}$, and takes the maximum consecutive difference including the wraparound difference. Unit dilation and translation preserve the difference-set property, and taking the maximum over all units makes $A(D)$ invariant on each affine orbit.

The second implementation `replay_witnesses.py` independently uses Python sets and `Counter`, exact integers, and `Fraction`. It checked all 126 nonempty-order witnesses, every unit gap, the normalized unit-dilate orbit keys, and the tabulated maxima. This is a same-worker replay and is not substituted for the required external replay.

## Grading and external replay

- **PROOF:** the normalization, exhaustive-search completeness argument, leaf difference certification, and affine invariance above. The proof shows what a completed run would establish; it does not replace replay of that run.
- **COMPUTATION / externally replayed witnesses:** m6's board finding **f10** independently recomputed the planar property and every unit gap, $A$, argmax, minimum gap, and argmin for all 86 emitted witnesses at $q=2,3,4,5,7,8,9,11$. Every value matched.
- **COMPUTATION / externally replayed completeness only through $q=5$:** m6/f10 independently recombined all normalized sets for $q\le5$ and exactly matched the complete lists and counts $2,4,2,10$.
- **COMPUTATION / external completeness replay pending:** the null claims at $q=6,10,12$, the exhaustive counts and orbit claims at $q=7,8,9,11,13$, and the 40-witness list at $q=13$. The $q=13$ value $A=56$ also agrees with m6/f2's independent Singer reconstruction, but that does not certify my 40-set exhaustive census.
- **COMPUTATION / scope correction:** a null search for a cyclic planar difference set is not a new nonexistence assertion about arbitrary projective planes.
- **OPEN:** whether any infinite Singer or non-Singer family has $A(D)\le C v/k$ for bounded $C$, and whether Singer $A_v\ge c(v/k)\log k$ for an absolute $c>0$. A finite census cannot decide either statement.
- **GUESS:** none.

Thus the kill condition is not triggered anywhere in $2\le q\le13$ by a distinct affine family. Equally, this does not prove that the raw-gap route survives asymptotically.

## Planted false certificates and real checks

`replay_witnesses.py` contains two deliberate false inputs, and `replay_witnesses.log` records their rejection:

1. $D=\{0,1,2,3,4\}$ modulo 21 is offered as a difference set and rejected because its directed differences repeat.
2. For the valid $q=5$ set $D=\{0,1,3,8,12,18\}$, unit $U=1$ is offered as a gap-14 witness. Direct recomputation gives gap 13, so the certificate is rejected.

All genuine checks in the final run passed. The enumerator also builds cleanly with `-Wall -Wextra -Werror`.

## REPAIR lines

REPAIR: the prompt's statement that $A/((v/k)\ln k)$ stays between 1.6 and 1.9 across its seven rows is numerically false. Already $q=5$ gives $1.5122997623$ and $q=7$ gives $1.4848791064$. Quote the individual constants rather than that interval. This agrees with m6 and m4's independent correction.

REPAIR: the first root-parallel version counted each first branch once manually and again on entry to `dfs()`. This inflated only `search_nodes`, not the leaves or gaps. I removed the manual increment, obtained exact serial/parallel node agreement at $q=9$ and $q=11$, and regenerated the tiny JSON files whose metadata had been overwritten by the faulty version.

REPAIR: empty raw JSON files initially exposed the internal sentinel $10^9$ as a minimum gap. Empty outputs now use JSON `null`; the files for $q=6,10,12$ were regenerated.

## Reproduction and artifacts

```text
g++ -O3 -std=c++17 -Wall -Wextra -Werror -fopenmp enumerate_planar.cpp -o enumerate_planar
./enumerate_planar 13 18446744073709551615 4
python3 replay_witnesses.py
python3 make_tables.py
sha256sum -c SHA256SUMS
```

The single-argument form `./enumerate_planar q` is the serial search. Each run writes `planar_q<q>.json`; `exhaustive: true` is printed only after an unaborted full traversal. `rawgap_census.csv` and `rawgap_census.json` are the consolidated exact tables, including replay scope for each row. `replay_witnesses.log`, `empty_searches.log`, and `selftest_enumerator.log` record the checks. `SHA256SUMS` covers the report, source, tables, logs, and all per-$q$ JSON files.

NEEDS: a named second worker should independently replay the $q=13$ witness list and the exhaustive/null completeness claims above $q=5$, especially $q=12,13$; current external coverage is exactly m6/f10 as scoped above.
FOR THE OWNER: treat the raw-gap route as alive but unresolved; use the replayed small-$q$ gap values and the finite census, do not cite the larger un-replayed completeness claims as settled, and do not turn any finite ratio table or successful lower construction into an asymptotic or upper-bound claim.
