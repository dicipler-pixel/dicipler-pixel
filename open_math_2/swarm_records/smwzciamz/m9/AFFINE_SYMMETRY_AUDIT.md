# Affine-symmetry obstruction at the seven cyclic targets

**Status: PROOF (reduction) + COMPUTATION (exhausted finite branches), independently reproduced by m9. This is not new relative to the kit's atlas; it is an independent representation and rerun.**

## Claim

For every
\[
 v\in\{308,309,310,311,314,315,316\},
\]
every 16-element set \(A\subset\mathbb Z/v\mathbb Z\) whose 240 directed nonzero differences are distinct has **trivial affine stabilizer**
\[
\{(u,b):\gcd(u,v)=1,\ uA+b=A\}=\{(1,0)\}.
\]
This excludes an entire globally defined family of hypothetical witnesses. It neither proves nor disproves existence and says nothing about exact maxima or the interval prize.

## Distance and sum conventions

For an unordered pair of marks, put its unsigned circular distance in the class \(\{d,v-d\}\). Distinct unsigned distances, with zero and \(v/2\) forbidden, are equivalent to distinct directed differences. The two orientations of one mark pair account for its two directed differences; at an antipode they coincide.

Likewise, for any fixed set of distinct residues, directed-difference Sidonicity is equivalent to uniqueness of all unordered sums, doubles included. If \(a+b=c+d\) for different sum multisets, then \(a-c=d-b\) gives a collision of distinct directed pairs; the alternative would make the original sum multisets agree. Conversely \(a-b=c-d\) gives \(a+d=c+b\), and equality of those sum multisets would force the two directed pairs to agree. Thus checking unsigned distances in the search and separately checking both directed differences and sums at leaves uses the brief's convention exactly.

## Complete reduction to finite searches

Every nontrivial finite affine stabilizer contains an element of prime order. Write it \(f(x)=ax+b\).

### Odd order

A nonconstant translation of odd prime order \(p\) cannot preserve 16 marks when \(p\nmid16\). Otherwise the order of \(a\) is \(p\).

If \(p>16\), every mark is fixed by \(f\). The fixed residues form a coset of a proper additive subgroup \(K\), with \(|K|\le v/2\le158\). Differences between fixed marks remain in \(K\), but 16 Sidon marks would require 240 distinct nonzero differences. Hence \(|K|\ge241\), impossible.

If odd \(p\le16\), the permutation of 16 marks has a fixed mark. Translating that mark to zero conjugates \(f\) to \(x\mapsto ax\), and puts zero in the ruler. An invariant ruler is now a union of fixed singletons and moving \(p\)-orbits. If it has \(s\) fixed marks inside a fixed subgroup of size \(F\), then
\[
s\ge1,\qquad 16-s\equiv0\pmod p,\qquad s(s-1)\le F-1.
\]
The last bound rules out \(s=16\), so every remaining case has a moving orbit.

### Order two

For an involution, \(a^2=1\) and \((a+1)b=0\). A pure translation involution \(x\mapsto x+v/2\) creates antipodal pairs and is immediately impossible. For \(a\ne1\), translation reduces \(b\) modulo \(F=\gcd(a-1,v)\).

Let \(s\) be the number of fixed marks. Then \(s\) is even. If \(b=0\), the fixed subgroup has size \(F\) and \(s(s-1)\le F-1\); if \(b\ne0\), there are no fixed residues, so \(s=0\). Two independent necessary capacities remain.

* The \(16-s\) ordered displacements within moving pairs lie in \(b+\operatorname{im}(a-1)\). After deleting self-inverse displacements, there must be at least \(16-s\) available. Both orientations lie in this coset because \((a+1)b=0\) implies \(2b=(1-a)b\).
* Each moving pair and fixed singleton supplies one distinct unordered sum \(x+f(x)\). These \((16+s)/2\) sums lie in \(b+\operatorname{im}(a+1)\), whose size is \(v/\gcd(a+1,v)\).

`affine_graph_audit.py` exhaustively evaluates these arithmetic conditions for every involution. Its complete surviving table is:

| \(v\) | surviving \((a,b,s)\) |
|---|---|
| 308 | \((111,0,4)\) |
| 315 | \((244,0,0),\ (244,0,2)\) |
| 309, 310, 311, 314, 316 | none |

`involution_sieves.json` is the machine-readable independent output.

## Exact orbit-union representation

For a normalized map \(x\mapsto ax\), `orbit_dfs.py` builds every fixed singleton and moving orbit. An object is rejected if its internal unsigned distances repeat or contain an antipode. For two objects it precomputes all cross-distances, rejecting any repetition within that cross block.

At each DFS node, `used` is the bitset of all distances already occupied. Adding object \(j\) is allowed exactly when its internal block and all its cross blocks with previously selected objects are disjoint from `used` and from one another. Inductively this is precisely the condition that every new unordered mark pair receives a fresh distance. Completions select the required number of moving orbits and fixed singletons; there is no probabilistic pruning and no time-limited result in the consolidated certificate.

### Normalization without loss

The maps \(T(x)=ux+t\), with \(u\) a unit and \(at=t\), commute with \(x\mapsto ax\) and preserve all distance collisions. The code enumerates centralizer orbits of internally admissible moving orbits. Any hypothetical invariant ruler contains a moving orbit, which can be mapped to one listed representative; its whole transformed ruler is then covered by the DFS branch with that representative forced. Discarding an internally colliding orbit before normalization is safe because centralizer maps preserve that collision.

### Positive control

`orbit_positive_control.log` records two successful runs. At \(v=13\), each order-three multiplier \(a=3,9\) recovers the invariant four-mark perfect difference set \(\{0,1,3,9\}\), with one moving orbit and one fixed singleton. Thus the harness can produce and certify a positive leaf.

## Exhausted record totals

| \(v\) | involution DFS branches | odd trivial exclusions | odd DFS branches | DFS node attempts | witnesses |
|---:|---:|---:|---:|---:|---:|
| 308 | 2 | 4 | 6 | 7,923,555 | 0 |
| 309 | 0 | 0 | 2 | 644,360 | 0 |
| 310 | 0 | 0 | 6 | 184,620 | 0 |
| 311 | 0 | 0 | 4 | 4,464 | 0 |
| 314 | 0 | 0 | 2 | 663,930 | 0 |
| 315 | 6 | 8 | 22 | 288,150,965 | 0 |
| 316 | 0 | 0 | 2 | 510,490 | 0 |

An odd trivial exclusion means fewer internally admissible moving orbits exist than the required orbit count. Every listed DFS branch finished. The complete 64-record ledger is `affine_symmetry_summary.json`; it contains no UNKNOWN solver result.

## Replay map and hashes at consolidation

* Arithmetic sieve and involution cases: `affine_graph_audit.py`, `involution_sieves.json`.
* Independent orbit search: `orbit_dfs.py`, `odd_orbit_runner.py`.
* Involution results: `orbit_dfs308.json`, `orbit_dfs315.log`, `orbit_dfs315_last.json`.
* Odd-order results: `odd_orbit_results.json`, `odd_orbit_runner.log`.
* Positive control: `orbit_positive_control.log`.
* Consolidation: `affine_symmetry_summary.json` (SHA-256 `fbc608603100b34f6189f00c76780d3783bf47401b903126dd322cc8f99cd019`).

The 315 log's first five completed branches were preserved when a shell time limit stopped the batch; the sixth was run separately to COMPLETE in `orbit_dfs315_last.json`. That earlier batch timeout is not itself part of any exclusion. Earlier exploratory CP formulations with UNKNOWN outcomes are not used in the consolidated claim.
