# Refutation of both 3x3 tree bounds

Both claims are false.  The file `refute_tree.py` in this directory contains an explicit tree and a standalone exact verifier.  It uses only Python's standard library and has no input files.

## Tree and edge cuts

Partition the 512 matrix integers into the six explicit sets `C0,...,C5` named `CLUSTERS` in `refute_tree.py` (their sizes are respectively 264, 56, 8, 152, 1, 31).  Six backbone vertices `v0,...,v5` carry these classes: every matrix `x` in `Ci` is a leaf attached to `vi` by an edge of weight 1.  Thus there are 518 vertices and 512 pendant edges, with singleton edge cuts `{x}`, all of weight 1.

The five backbone edges, together with the matrix-side cut they induce, are:

| backbone edge | weight | matrix side of the cut (up to complement) |
|---|---:|---|
| `v0-v2` | 1 | `C1 union C2` |
| `v0-v3` | 392 | `C3` |
| `v0-v5` | 448 | `C4 union C5` |
| `v1-v2` | 420 | `C1` |
| `v4-v5` | 1 | `C4` |

All 517 edge weights are strictly positive.  The graph is connected and has one fewer edge than vertices, so it is a tree.  The distances induced by these edge cuts are the metric used below.

## Exact verification

Command, from this directory:

```text
python3 refute_tree.py
```

Output:

```text
cluster sizes: (264, 56, 8, 152, 1, 31)
actual tree: 518 nodes, 517 edges, connected; all weights positive (minimum 1)
pendant cuts: 512 singleton cuts, each weight 1
internal cuts ((backbone endpoints), weight, number of matrices on listed side):
  ((0, 2), 1, 448)
  ((0, 3), 392, 360)
  ((0, 5), 448, 480)
  ((1, 2), 420, 56)
  ((4, 5), 1, 1)
A direct BFS Q = -8001 ; independent 517-cut reconstruction Q = -8001
B direct BFS Q = -29610 ; independent 517-cut reconstruction Q = -29610
REFUTED: both exact Q values are strictly negative
```

The first calculation does an all-origins BFS on the actual 518-node tree and sums the kernels directly over all 130816 matrix pairs.  The second independently enumerates all 517 edge cuts, reconstructs every distance, asserts equality pair by pair, and recomputes both sums.  Rank is recomputed by GF(2) elimination on row bitmasks; every arithmetic operation is exact integer arithmetic.

As an additional check, the supplied `check512.py` functions `build_tree` and `tree_Q`, run on the same `edges` list, also returned:

```text
Q(A) = -8001  Q(B) = -29610
```

No part of either original tree claim remains open: there is one fully positive weighted tree that refutes both simultaneously.
