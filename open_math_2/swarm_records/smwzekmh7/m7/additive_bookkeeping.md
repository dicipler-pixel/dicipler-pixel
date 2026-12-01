# Additive sum/difference bins for interval capacity

## Result and scope

**PROOF.** For every integer Sidon seed \(A\) and legal-candidate universe \(U\), the integer bound \(B(A,U)\) below is a valid upper bound on the number of candidates that can be added simultaneously. It uses only \(A,U\) and the **legal candidate pairs**; it does not enumerate triples or quadruples. Taking \(\min(B,|U|-\nu)\), where \(\nu\) is any matching number of the full obstruction hypergraph, uniformly preserves and can strictly improve the packet matching bound. On the two hard controls this combined bound is exact: \(1,2\) rather than \(5,5\).

The computation also shows that this additive bound detects some genuinely higher-order obstructions through collisions of available sum/difference bins. There are, however, exact realizable examples where it is worse than matching. No universal domination of matching by \(B\), and no asymptotic improvement to \(h(N)\), is claimed.

All computations use exact integer arithmetic and unordered sums including doubles.

## 1. Definitions

Let \(s=|A|\), and let \(U\) consist of individually legal candidates (or be a specified candidate universe in a unit example). Define
\[
P=\{\{x,y\}\subset U:x<y,\ A\cup\{x,y\}\text{ is Sidon}\},\qquad p=|P|.
\]
Construct the possible-resource sets
\[
\begin{aligned}
R_+&=\{a+x:a\in A,x\in U\},&
D_+&=\{2x:x\in U\},&
Q_+&=\{x+y:\{x,y\}\in P\},\\
R_\Delta&=\{|a-x|:a\in A,x\in U\},&
Q_\Delta&=\{y-x:\{x,y\}\in P,y>x\}.&&
\end{aligned}
\]
Write
\[
r_+=|R_+|,\quad q_+=|Q_+|,\quad t_+=|D_+\cup Q_+|,\quad
v_+=|R_+\cup D_+\cup Q_+|,
\]
and \(r_\Delta=|R_\Delta|\), \(q_\Delta=|Q_\Delta|\), \(v_\Delta=|R_\Delta\cup Q_\Delta|\).

Define \(B\) to be the largest \(j\in\{0,\dots,|U|\}\) satisfying all of
\[
\begin{array}{r@{\quad}r@{\quad}r}
js\le r_+,& js\le r_\Delta,&\\[2pt]
\binom j2\le p,&\binom j2\le q_+,&\binom j2\le q_\Delta,\\[2pt]
\binom{j+1}2\le t_+,&
js+\binom{j+1}2\le v_+,&
js+\binom j2\le v_\Delta .
\end{array}\tag{1}
\]
The left sides are nondecreasing, so the feasible integers form an initial interval.

## 2. Proof

Let \(S\subset U\) be fully compatible with \(A\), with \(|S|=j\). Every pair of distinct elements of \(S\) belongs to \(P\).

The unordered sums in \(A\cup S\), doubles included, split into the three disjoint groups
\[
A+A,\qquad A+S,\qquad S+S.
\]
Their cardinalities are \(\binom{s+1}2\), \(js\), and \(\binom{j+1}2\). The new groups lie respectively in \(R_+\) and \(D_+\cup Q_+\), and their union lies in \(R_+\cup D_+\cup Q_+\). Restricting \(S+S\) to pairs of distinct elements gives \(\binom j2\) distinct sums in \(Q_+\). Finally, all \(\binom j2\) selected pairs must be among the \(p\) legal pairs. This proves the five sum/pair inequalities.

For differences, first note that if two distinct unordered endpoint pairs with \(a>b\) and \(c>d\) satisfy \(a-b=c-d\), then \(a+d=c+b\). The two sum-pairs \(\{a,d\}\) and \(\{c,b\}\) must also be distinct: equality of those pairs, together with \(a>b,c>d\), forces the original difference-pairs to coincide. Sidonicity including doubles means every positive difference occurs for only one unordered endpoint pair. Thus the \(js\) differences between \(A\) and \(S\), and the \(\binom j2\) differences within \(S\), are all new and mutually distinct. They lie in the stated difference bins, proving the remaining three inequalities. Therefore capacity is at most \(B\). \(\square\)

### Computation cost and interpretation

The data require \(O(|U|^2)\) candidate-pair tests, each a finite exact Sidon check, plus integer set unions. The bound is uniform in the sense that the proof applies to every seed and interval; its numerical value uses cheap data specific to that seed. The bins contain more information than the abstract 2-shadow graph: in particular, multiplicities in \(Q_+,Q_\Delta\) and overlaps in \(R_+\cup D_+\cup Q_+\) can witness triple or quadruple collisions without listing those obstructions.

## 3. Hard controls and the two supplied arity systems

The following table gives the data in the order
\((p,r_+,q_+,t_+,v_+,r_\Delta,q_\Delta,v_\Delta)\). The first two rows use the full legal candidate set in \(W=[-10,41]\). The last two are exactly the candidate systems displayed in the packet, not claims about additional candidates in an unspecified window.

| Seed/system | Bin data | \(B\) | Exact | 2-shadow | Full matching |
|---|---|---:|---:|---:|---:|
| Hard \(A=\{0,2,7,18,22,31\}\) | \((0,34,0,9,43,20,0,20)\) | **1** | 1 | 1 | 5 |
| Hard \(B=\{0,2,15,20,24,31\}\) | \((1,35,1,9,44,20,1,21)\) | **2** | 2 | 2 | 5 |
| \(A=\{0,3\},U=\{1,7,8\}\) | \((3,6,3,6,11,6,3,7)\) | **2** | 2 | 3 | 2 |
| \(A=\{0,2\},U=\{8,9,12,13\}\) | \((6,8,5,9,17,8,4,12)\) | **3** | 3 | 4 | 3 |

For hard \(A\), \(j=2\) already requires one legal pair but \(p=q_+=q_\Delta=0\). For hard \(B\), \(j=3\) requires three pairs, while \(p=q_+=q_\Delta=1\). Thus (1) is exact on both hard controls.

For the triple system, \(j=3\) requires \(2\cdot3+\binom42=12\) new integer sums, but the corresponding union has only \(v_+=11\) slots. (Also, the new differences require \(9>v_\Delta=7\).) The collision is \(0+8=1+7\). For the quadruple system, \(j=4\) requires six distinct strict-pair sums, whereas \(q_+=5\); the repeated value is \(8+13=9+12=21\). These are exact higher-order detections from candidate-level resource counts.

## 4. Additional real higher-arity examples

These are full legal-candidate universes in the displayed intervals, independently recomputed by `named_examples.py`.

| \(A\), interval | \(B\) | Exact capacity | 2-shadow | Full matching |
|---|---:|---:|---:|---:|
| \(\{0,2\}\subset[0,8]\) | 2 | 2 | 3 | 3 |
| \(\{0,8\}\subset[0,8]\) | 2 | 2 | 3 | 3 |
| \(\{0,9\}\subset[0,9]\) | 2 | 2 | 4 | 4 |
| \(\{0,14\}\subset[0,14]\) | 3 | 3 | 5 | 6 |

The last three respectively involve an old-endpoint triple, an arithmetic-progression triple, and an essential quadruple. The additive count is exact without building their higher-edge lists.

The method is not complete. On \(A=\{0,2,6\}\) and \(\{0,4,6\}\), both in \([0,17]\), it gives \(B=3\) while exact capacities are respectively \(2,3\). On \(A=\{0,1,11\}\) and \(\{2,7,14\}\), also in \([0,17]\), it gives \(B=3\) while capacities are respectively \(3,2\). It therefore does not separate these same-pair-count adversarial pairs.

## 5. Complete finite comparisons and the matching failure mode

### Small-interval census — COMPLETE

For every Sidon seed \(A\subset[0,16]\) with \(2\le|A|\le4\), there are **2,064** seeds. The script computes exact capacity, exact 2-shadow capacity, exact maximum full-hypergraph matching, and \(B\):

- \(B<\) matching on **1,238**; \(B=\) matching on **826**; \(B>\) matching on **0**;
- \(B=\) exact capacity on **1,532**;
- \(B<2\)-shadow on **160**;
- the pair-bin bound using \(\binom j2\le p\) alone is strictly weakened by the full system (1) on **680** seeds.

This census also automatically checks \(B\ge\) exact capacity on every instance.

### Normalized six-mark census — COMPLETE for the stated comparison

Take every six-mark Sidon ruler of diameter \(15\le D\le30\), first mark \(0\), last mark \(D\), retaining only the lexicographically smaller of the ruler and its reflection. Use \(W=[-10,D+10]\). There are **6,606** seeds:

- \(B<\) exact matching bound on **1,962**;
- \(B=\) matching on **4,642**;
- \(B>\) matching on **2**.

Exact capacity is not asserted for this whole census; it is computed for the witnesses below. This search kills the small-census impression that \(B\) might always dominate matching.

The two witnessed failures are:

| \(A\), interval | \(U\) | \(B\) | Exact | 2-shadow | Matching |
|---|---|---:|---:|---:|---:|
| \(\{0,3,18,23,25,29\}\subset[-10,39]\) | \(\{-10,-9,37,39\}\) | 3 | 2 | 2 | 2 |
| \(\{0,1,16,18,25,30\}\subset[-10,40]\) | \(\{-10,-3,22,38\}\) | 3 | 2 | 2 | 2 |

In each, the three legal pairs form a three-edge path. The resource counts permit a fictitious triangle, so \(B=3\), while two disjoint forbidden pairs certify capacity at most \(2\). Hence the valid uniformly dominating certificate is the **minimum** of \(B\) and the matching bound, not \(B\) alone.

## 6. Reproduction

From this directory:

```bash
python3 run.py                         # packet replay, about 2 s
python3 additive_capacity.py           # controls + complete [0,16] census, about 57 s here
python3 compare_six.py                 # complete normalized D=15..30 comparison, about 4 s
python3 named_examples.py              # higher-arity and failure witnesses, under 1 s
```

All were run with exit status 0. Corresponding saved outputs are `replay.txt`, `additive_capacity.out`, `compare_six_15_30_p10.out`, and `named_examples.out`. Every original packet value reproduced exactly, including \(66457/66426/31/\{2:31\}\), all padding/probe rows, both hard controls, all unit assertions, and both cyclic-cut assertions.

These are seed-wise certificates only. Converting a capacity statement into an upper estimate for \(h(N)\) requires the appropriate quantification over every relevant ruler/seed; a single trapped seed implies no global asymptotic statement.
