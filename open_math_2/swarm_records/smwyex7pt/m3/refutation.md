# Exact refutation of both 3x3 tree bounds

Both claims are false. The counterexample has six backbone vertices \(0,\ldots,5\), with backbone edges and positive integer lengths
\[
(0,2;1),\quad(0,3;392),\quad(0,5;448),\quad(1,2;420),\quad(4,5;1).
\]
Each of the 512 matrices is a distinct leaf. The leaf \(x\) is attached by a weight-1 pendant edge to backbone vertex \(\operatorname{cl}(x)\). The six attachment classes \(C_0,\ldots,C_5\), of sizes \(264,56,8,152,1,31\), are listed verbatim as `CLUSTERS` in `independent_refute.py`. They form a partition of \(\{0,\ldots,511\}\).

This is a connected tree with 518 vertices and 517 edges, and every edge weight is a positive integer. For distinct leaves \(x,y\), let \(B\) denote backbone distance. Then
\[
d(x,y)=2+B_{\operatorname{cl}(x),\operatorname{cl}(y)}.
\]
The checker computes \(B\) by exact integer Floyd--Warshall, independently recomputing rank by highest-bit GF(2) row-basis reduction.

For an explicit edge-cut presentation, take all 512 singleton cuts with weight 1 and the following five cuts (the complementary side may equally be used):

| backbone edge | weight | listed side |
|---|---:|---|
| (0,2) | 1 | \(C_0\cup C_3\cup C_4\cup C_5\) |
| (0,3) | 392 | \(C_0\cup C_1\cup C_2\cup C_4\cup C_5\) |
| (0,5) | 448 | \(C_0\cup C_1\cup C_2\cup C_3\) |
| (1,2) | 420 | \(C_1\) |
| (4,5) | 1 | \(C_4\) |

The checker asserts, for every one of the 130816 unordered leaf pairs, that summing the weights of separating cuts gives exactly the same distance as the formula above. It then evaluates the original pair sums using exact Python integers. The results are
\[
Q_A(d)=-8001<0,\qquad Q_B(d)=-29610<0.
\]
They also agree exactly with the separate 518-node BFS computation in `../m6/refute_tree.py`.

## Reproduction

From this directory run:

```text
$ python3 independent_refute.py
clusters: (264, 56, 8, 152, 1, 31) ; rank counts: [1, 49, 294, 168]
tree: six backbone vertices + 512 leaves, 5 internal + 512 pendant edges; all 517 weights > 0
all 130816 leaf pairs: six-class distance formula == 517-cut reconstruction
A direct exact Q = -8001 ; independent cut Q = -8001
B direct exact Q = -29610 ; independent cut Q = -29610
VERDICT: exact tree metrics refute both claimed bounds
```

No positivity statement for either kernel remains to be proved; only optional simplification/minimization of this counterexample remains.
