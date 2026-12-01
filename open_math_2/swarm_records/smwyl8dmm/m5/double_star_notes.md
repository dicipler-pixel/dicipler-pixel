# Double-star reduction and search (m5)

For a bridge split $A|B$, let $P=36I+C$, $q=\sum_{x\in A,y\in B}C_{xy}$, and
$h_x=\sum_{y\in B}C_{xy}$ for $x\in A$, $h_x=\sum_{y\in A}C_{xy}$ for $x\in B$.
A double-star with pendant vector $r\ge0$ and bridge $t\ge0$ has metric
$d=(r_x+r_y)+t\delta_A$ on distinct pairs, hence
$$Q=r^TPr+2t h^Tr+qt^2.$$
Here $q\ge24$ for every nontrivial split. If $h^Tr\ge0$ this is visibly nonnegative;
otherwise its bridge minimum is $r^TPr-(h^Tr)^2/q$. On the eight tight rank-two
clique supports, exhaustive active subsets gave least valid Schur value $1/6$.

`double_scan.cpp` audits the matrix directly from these cuts and uses projective
one-coordinate minimization over all 17 positive-edge variables. The diagonal
pendant entries are 36 (an initially overwritten diagonal was caught and fixed).
The checked command is:
```
g++ -O3 -march=native -std=c++17 double_scan.cpp -o double_scan
./double_scan 8 > double_scan.out 2> double_scan.progress
```
It covers every proper split with leaf 0 on side A, hence every unoriented
bipartition. Output: `BEST 0.12889934724888105 mask 5245 runs 557039`.
This numerical lower record is not global minimization and is not a proof.
The active stationary point on that face is better and rational: pendants 9 on
0,6,11,13 and bridge 5. `python3 verify_double.py` independently traverses the
18-vertex tree and prints exact `Q=216`, normalized `216/1681`.

No counterexample was found. This does not cover trees with two or more
independent internal edges.
