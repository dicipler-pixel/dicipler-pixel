# MEETING-02 CAP — m1: exact one-supplier slack, pair loss, and the arity boundary

28 Nov 2026. Front 1. All finite computations use exact integers. All statements below refer to **right-window mark-extension capacity**, not to a different full-interval capacity statistic. No asymptotic upper estimate or $h(N)$ claim is made.

## 1. The one-supplier bound, exactly

Let $A\subset\mathbb Z$ be Sidon, normalized by $0=\min A$ and $D=\max A$. Put

$$\Delta(A)=\{b-a:a,b\in A,\ a<b\},\qquad Y^+=\{D-c:c\in A,\ c<D\}.$$

For an integer width $w\ge1$, define the holes and their count by

$$\mathfrak H(A,w)=\{1\le j\le w:j\notin\Delta(A)\},\qquad H=|\mathfrak H(A,w)|.$$

For $x=D+j>D$, the new--old differences $x-a$ are automatically distinct from one another. A collision with an old distance $c-d$ splits into two cases:

* $c=D$ gives $j=a-d\in\Delta(A)$;
* $c<D$ gives $j+(D-c)=a-d\in\Delta(A)$.

There are no new--new collisions for one added mark. Hence $A\cup\{D+j\}$ is Sidon exactly when $j$ belongs to the **silent set**

$$\mathcal J(A,w)=\{j\in\mathfrak H(A,w):(j+Y^+)\cap\Delta(A)=\varnothing\}.$$

Write $S=|\mathcal J|$, and let $T=H-S$ count holes killed by reflected-offset (tail) echoes. If $C_R(A,w)$ is the maximum number of marks that can be added simultaneously in $(D,D+w]$, then every added mark must be individually legal, so

$$\boxed{C_R\le S=H-T\le H.}$$

The last inequality is the one-supplier missing-distance bound. The identity $H-C_R=T+(S-C_R)$ separates reflected-position loss from joint-extension loss.

## 2. A pair refinement—and why it is not the whole capacity

Form a graph $G$ on $\mathcal J$: $\{i,j\}$ is an edge when the two corresponding one-mark extensions cannot be taken together. Let $\alpha(G)$ be its independence number and $\nu(G)$ its maximum matching size. Every true extension is an independent set, and at most one endpoint of each matched edge can occur. Therefore

$$\boxed{C_R\le\alpha(G)\le S-\nu(G)\le S.}$$

The graph has an explicit algebraic description. For $i<j$ in $\mathcal J$,

$$\boxed{\{i,j\}\text{ is an edge}\quad\Longleftrightarrow\quad j-i\in\Delta(A)\quad\text{or}\quad D+2i-j\in A.}$$

Indeed, with $x=D+i$ and $y=D+j$, inspection of unordered sums (doubles included) leaves only $x+a=y+b$, giving $j-i=a-b\in\Delta(A)$, and $2x=y+a$, giving $a=D+2i-j$. A relation $x+y=a+b$ is impossible because its left side exceeds $2D$, while the right is at most $2D$; the remaining mixed-double cases are impossible or covered by individual legality.

The generator checks this formula against direct unordered-sum Sidon tests for every silent pair. The independent Python replay constructs the graph directly from unordered sums.

### Higher-order loss is real

Pairwise compatibility does not characterize right capacity. The correct decomposition is

$$\boxed{H-C_R=\underbrace{H-S}_{\text{tail}}
+\underbrace{S-\alpha(G)}_{\text{pair loss}}
+\underbrace{\alpha(G)-C_R}_{\text{higher-order loss}}.}$$

The smallest-$D$ residual in the complete six-mark census at $w=14$ is

$$A=\{0,1,4,11,16,29\},\qquad \mathcal J=\{6,8,9,14\}.$$

Here $S=4$, $\alpha=3$, but $C_R=2$. The pairwise-independent choice $\{6,8,14\}$ is not jointly feasible:

$$35+37=43+29=72.$$

Every proper subextension is Sidon. This rules out exact pair-only closure even for right additions.

More generally, a sum collision involves at most four new marks. Taking the marks from the putative extension occurring in two colliding unordered sum-pairs gives a forbidden subextension of size at most four. Consequently, if $\mathcal F$ is the collection of inclusion-minimal forbidden subsets $E\subseteq\mathcal J$, then $|E|\in\{2,3,4\}$ and

$$C_R=\max\Big\{\sum_{j\in\mathcal J}z_j:z_j\in\{0,1\},\quad \sum_{j\in E}z_j\le|E|-1\ \ (E\in\mathcal F)\Big\}.$$

This is an exact joint-occupancy characterization, not an LP or average bound.

Arity four cannot be removed universally. For the two-mark seed $A=\{0,9\}$, take right offsets $\{2,3,7,8\}$. All singleton, pair, and triple subextensions are Sidon, but

$$11+17=12+16=28.$$

The search in `higher_order_witnesses.py` proves $D=9$ minimal among two-mark seeds when all offsets $1,\dots,D-1$ are allowed. Thus exact right-window rows need patterns through arity four. In contrast, the $k=6,w=14$ census has no minimal four-new obstruction: all 395,280 forbidden four-subsets in rows with $C_R<S$ were checked. That finite negative statement is not a general theorem.

## 3. Complete six-mark census

### Domain and verification

The domain is every normalized ruler $A=(0,a_1,a_2,a_3,a_4,D)$ with $15\le D\le40$, lexicographically at most its reflection. There are exactly **66,457** reflection representatives. Both orientations were evaluated, giving **132,914** oriented rulers, at $w=6,12,14$; the last is $\lfloor6^{3/2}\rfloor$. This gives **398,742 ruler-width rows** and **4,253,248 candidate sites**.

The C++ generator uses the sum--difference characterization, direct unordered-sum checks on every silent singleton and pair, exact independent-set search, exact general-graph matching by subset recurrence, and exhaustive capacity DFS. The independent Python validator:

1. regenerates the complete domain using unordered sums including doubles;
2. checks every candidate site's singleton legality directly;
3. recomputes $H,S,\alpha,C_R,\nu$ and every capacity witness for all 398,742 rows;
4. recomputes and compares the global and per-$D$ summaries.

It passes in about 20 seconds. These are complete computations on the stated domain.

### Aggregate slack

All entries are integers; `pair ind.` is $\alpha(G)$ and `higher` is $\alpha-C_R$.

| $w$ | $H$ | $S$ | pair ind. | $C_R$ | tail $H-S$ | pair $S-\alpha$ | higher | $C_R<H$ | $\alpha<S$ | $C_R<\alpha$ | max $C_R$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 6 | 367,474 | 139,381 | 98,575 | 98,542 | 228,093 | 40,806 | 33 | 127,059 | 35,336 | 33 | 2 |
| 12 | 785,788 | 348,837 | 175,460 | 173,231 | 436,951 | 173,377 | 2,229 | 132,886 | 96,696 | 2,228 | 3 |
| 14 | 937,644 | 435,800 | 202,913 | 197,614 | 501,844 | 232,887 | 5,299 | 132,904 | 108,254 | 5,298 | 3 |

At $w=14$, in particular,

$$937,644-197,614=740,030=501,844+232,887+5,299.$$

The matching inequality improves the raw count $S$ on all 108,254 rows containing a pair edge, but $C_R<S-\nu$ still holds on 53,111 rows. It is a valid cheap row, not an exact substitute for the forbidden hypergraph.

The first $D$ having higher-order loss is 36 at $w=6$, 30 at $w=12$, and 29 at $w=14$. At $w=14$, all 5,299 higher-loss units occur at $D=29,\dots,40$. Pairwise closure is exact for the entire tested $D\le28$ subdomain, but not for the seed-uniform domain.

### Near-extremal cells at $w=14$

| $D$ | oriented rulers | $H$ | $S$ | $\alpha$ | $C_R$ | tail | pair | higher | $C_R<H$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 17 | 8 | 10 | 4 | 4 | 4 | 6 | 0 | 0 | 4 |
| 18 | 8 | 16 | 6 | 5 | 5 | 10 | 1 | 0 | 8 |
| 19 | 40 | 102 | 19 | 17 | 17 | 83 | 2 | 0 | 38 |
| **17--19** | **56** | **128** | **29** | **26** | **26** | **99** | **3** | **0** | **50** |

Hence, on these near-extremal cells, 99 of the 102 units of one-supplier slack are tail/reflected-position information. Pairwise joint rows recover three; higher-order rows recover none. A pair-only lift cannot address the dominant residual here.

## 4. `RULERS_01` seeds

All 61 supplied rulers were checked at both the archived rounded width (reproduced with exact integer square roots) and $\lfloor k^{3/2}\rfloor$.

| convention | total $H$ | total $S$ | total $\alpha$ | total $C_R$ | tail | pair | higher | rows $C_R<H$ | max $C_R$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| rounded $k^{3/2}$ | 302 | 15 | 10 | 10 | 287 | 5 | 0 | 43 | 1 |
| floor $k^{3/2}$ | 299 | 13 | 9 | 9 | 286 | 4 | 0 | 42 | 1 |

For the rounded convention, by family:

| family | rows | $H$ | $S$ | $C_R$ | tail | pair | higher |
|---|---:|---:|---:|---:|---:|---:|---:|
| Golomb optimal | 13 | 29 | 4 | 2 | 25 | 2 | 0 |
| Singer | 15 | 1 | 1 | 1 | 0 | 0 | 0 |
| Bose | 15 | 74 | 1 | 1 | 73 | 0 | 0 |
| Ruzsa | 15 | 164 | 9 | 6 | 155 | 3 | 0 |
| cyclic16 | 3 | 34 | 0 | 0 | 34 | 0 | 0 |

The four rounded rows with $C_R<S$ are the optimal $k=4$, optimal $k=6$, Ruzsa $p=37$, and Ruzsa $p=59$ rulers. Every one is explained by pair loss; none needs a higher-order row. The replay agrees with the predecessor ledger on all 122 ruler-width $H,S$ values and all 61 rounded exact capacities (19,836 width sites).

## 5. Consequence for the multi-supplier design

The tested obstruction is specific. A multi-supplier row family that stops at pair occupancy can tighten $S$, sometimes substantially, but it is not an exact capacity certificate. A universal exact family must retain reflected offsets for the tail term and forbidden joint patterns through arity four for simultaneous additions. Near-extremal success does not supply the required seed-uniform statement: the first six-mark higher-order failures occur only after the near-extremal cells.

No mixture experiment was run. Every proposed pair, matching, and higher-arity constraint was checked pointwise on actual Sidon seeds; exact capacities use direct exhaustive feasibility, not inferred mixture scores.

## 6. Reproduction and artifacts

From this member directory:

```bash
g++ -O3 -std=c++17 right_capacity_census_v2.cpp -o right_capacity_census_v2
./right_capacity_census_v2 > census_run.out
python3 validate_right_capacity.py > independent_validation.out
python3 higher_order_witnesses.py > higher_order_witnesses.out
```

* `census_summary.txt`: global totals and complete $(H,S,\alpha,C_R)$ histograms.
* `summary_by_D.csv`: all per-$D$ aggregates.
* `right_capacity_rows.csv`: all 398,742 rows and maximum witnesses.
* `strict_cap_silent.csv`: every strict row, with silent sites, a pair-independent witness, an exact capacity witness, and pair-conflict count.
* `rulers01_capacity.csv`: all 122 curated ruler-width rows.
* `independent_validation.out`: complete independent replay and predecessor cross-check.
* `higher_order_witnesses.out`: the triple and pure-quartic certificates and the finite four-set scan.
