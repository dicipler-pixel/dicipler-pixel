# MEETING-02 CAP — m2: several suppliers and the exact extension arity

**Outcome.** Two exact multi-supplier constructions strengthen the one-supplier wall.

1. Counting distances supplied by several terminal seed marks, together with distances between future marks, gives a family of quadratic-in-$r$ capacity rows. Already the terminal two-level row replaces $C_R\le H$ by $\binom{C_R+1}{2}\le H$.
2. Legality of right additions has an exact four-added-mark formulation:
   $$C_R=\alpha_4\le\alpha_3\le\alpha_2\le\alpha_1=S.$$
   Here $\alpha_s$ retains families every $\le s$-mark subfamily of which is legal. Pair compatibility alone is not exact. Triple compatibility was exact on every measured census/curated row, but an explicit whole-window counterexample shows that this is not a universal identity; four is sharp.

All arithmetic and all reported enumerations are exact. This is finite capacity work, not an $h(N)$ or asymptotic claim.

## 1. Baseline and notation

Let $A$ be a normalized Sidon seed, $\min A=0$, $\max A=D$, and write
$$\Delta(A)=\{b-a:a<b,\ a,b\in A\},\qquad H(A,v)=|[1,v]\setminus\Delta(A)|.$$
For $B\subset(D,D+w]$, call $B$ legal when $A\cup B$ is Sidon. Put
$$C_R(A,w)=\max\{|B|:B\subset(D,D+w]\text{ is legal}\}.$$
The individually legal sites are $D+\mathcal S(A,w)$, with $S=|\mathcal S|$. The existing late-echo wall is
$$C_R\le S=H-T\le H.$$
Its first count uses only the $r$ distances from the old endpoint $D$ to the $r$ future marks. The two constructions below use additional suppliers.

## 2. Terminal-supplier distance budgets — PROOF

### 2.1 The general row

Choose any $C\subseteq A$ with $D\in C$, and put
$$t=|C|,\qquad g=D-\min C.$$
For a legal $B$ with $|B|=r$, consider all distances having at least one endpoint in $B$ and the other in $B\cup C$. There are exactly
$$tr+\binom r2$$
such pairs: $tr$ cross pairs and $\binom r2$ future/future pairs. Their distances are all distinct because $A\cup B$ is Sidon. None belongs to $\Delta(A)$. Since every relevant distance is positive and at most
$$(D+w)-\min C=w+g,$$
they form a subset of $[1,w+g]\setminus\Delta(A)$. Consequently
$$\boxed{\quad tr+\binom r2\le H(A,w+g).\quad} \tag{1}$$

This uses no expectation and no mixture. It is pointwise on every Sidon atom $A\cup B$. It is the capacity-level joint occupancy condition that the single-endpoint count discards.

For arbitrary $C$ with a fixed $g$, adding every available seed mark in $[D-g,D]$ only increases $t$ and leaves the window unchanged. It therefore suffices to retain the terminal suffixes
$$C_g=A\cap[D-g,D],\qquad g\in\{D-a:a\in A\}.$$
Define the exact integer bound
$$\rho_t(H)=\max\{r\in\mathbb Z_{\ge0}:tr+\binom r2\le H\}.$$
Then
$$\boxed{\quad C_R(A,w)\le\min\left(S,\ \min_{g}\rho_{t_g}(H(A,w+g))\right).\quad} \tag{2}$$

### 2.2 The first new row

The one-mark suffix $C=\{D\}$ has $t=1,g=0$. Equation (1) becomes
$$\boxed{\quad \binom{r+1}{2}=r+\binom r2\le H(A,w).\quad} \tag{3}$$
The old bound counts only the $r$ edges $D$--$B$. The new row also charges the $\binom r2$ edges inside $B$. These two sets of distances are disjoint in a legal extension, so their cardinalities add.

**Smallest loose-wall example.** For $A=\{0,1,4,6\},w=8$, the holes and silent offsets are both $\{7,8\}$. Thus $H=S=2$, while $C_R=1$: adding both 13 and 14 repeats distance 1. Equation (3) excludes $r=2$ because $\binom32=3>H=2$, so it immediately gives the exact value 1. Both the bound and witness were recomputed.

## 3. The exact compatibility hierarchy — PROOF

### 3.1 Pair rows in occupancy form

Write $Y=D-A$ (including $0$). For $x=D+j$, $y=D+l$, $0<j<l\le w$, suppose both singleton extensions are legal. Their new cross-distance sets are
$$P_x=j+Y,\qquad P_y=l+Y.$$
Then $A\cup\{x,y\}$ is Sidon if and only if
$$\boxed{\quad l-j\notin\Delta(A),\qquad l-2j\notin Y.\quad} \tag{4}$$
Indeed, $P_x\cap P_y\ne\varnothing$ exactly when $l-j$ is a difference of two elements of $Y$, equivalently an element of $\Delta(A)$. The future/future distance $l-j$ meets an old distance under the same condition. It meets $P_x$ exactly when $l-j=j+y$ for some $y\in Y$; it cannot meet $P_y$, since $l-j<l$.

Thus the one-supplier silent-site set has a genuine pairwise joint-occupancy refinement. To make the pair-slot analogy explicit, write $R_d(A)=\mathbf1_{d\in\Delta(A)}$ and $h_d=1-R_d$ on the Sidon seed. The singleton and pair legality indicators are
$$s_j=h_j\prod_{y\in Y\setminus\{0\}}h_{j+y},\qquad
 q_{jl}=s_j\,s_l\,h_{l-j}\,\mathbf1_{l-2j\notin Y}.$$
A pairwise-compatible family has $q_{jl}=1$ on every pair. This is the deterministic capacity analogue of a product of missing-slot indicators; unlike the original one-window count, it also prices the shifted tail and the future/future slot. For every tested pair, formula (4) was also checked against an independent direct Sidon test.

### 3.2 Four added marks suffice, and are necessary

For $s\ge1$, define
$$\alpha_s(A,w)=\max\left\{|B|:B\subset(D,D+w],\ \forall U\subseteq B,\ |U|\le s,\ A\cup U\text{ is Sidon}\right\}.$$
A legal extension is $s$-compatible for every $s$, so
$$C_R\le\alpha_s,\qquad \alpha_1=S,\qquad \alpha_{s+1}\le\alpha_s.$$
Conversely, if $A\cup B$ is not Sidon, two distinct unordered pairs have the same positive distance. Each pair contains at most two members of $B$, so those pairs together contain at most four members of $B$. Choosing just those future marks already gives an illegal at-most-four-mark subfamily. Therefore
$$\boxed{\quad C_R=\alpha_4\le\alpha_3\le\alpha_2\le\alpha_1=S.\quad} \tag{5}$$
This is an exact zero-collision/joint-occupancy representation of capacity, not only a relaxation.

**Sharpness and failure of the triple conjecture.** Take $A=\{0,9\},w=8$. All eight right sites $10,\ldots,17$ are individually legal. The family
$$B=\{11,12,16,17\}$$
has every proper subfamily legal, but the full quadruple is illegal:
$$12-11=17-16=1,\qquad 16-11=17-12=5.$$
Exhausting all 256 subsets of the right window gives
$$\alpha_3=4>C_R=3=\alpha_4.$$
Hence the empirical triple collapse below cannot be promoted to a general theorem, even in the regime $w<D$. Four-wise compatibility is the sharp general statement.

The verifier also has a separate triple-only collision: for $A=\{0,10\}$ and $B=\{12,18,30\}$, every pair is legal but the triple repeats $30-18=12-0=12$.

## 4. Exact computations

### 4.1 Domain and independent verification

The census domain is exactly the established 66,457 reflection/translation-canonical six-mark Sidon rulers with $15\le D\le40$. Each was evaluated at $w=6,12,15$. All 61 `RULERS_01` rulers were evaluated at $w=\lfloor k^{3/2}\rfloor$. The total is
$$3(66,457)+61=199,432\text{ rows}.$$

The generator uses positive differences, complete increasing-order DFS for $C_R$, and an independent direct check of every pair edge. The separate verifier does not import it. It uses unordered pair sums for Sidon tests and exhausts every candidate subset. It reports:

- **199,432** rows and **3,466,732** candidate subsets exhausted;
- **977,171** legal extensions, including empty extensions;
- **865,538** direct pair-legality tests;
- **5,864,700** pointwise suffix-row checks on legal Sidon atoms (every suffix on every legal extension, not merely maximum witnesses);
- $\alpha_4=C_R$ on every row, plus the explicit $\alpha_3>C_R$ false control.

No mixture test was used; the proposed rows were validated pointwise first.

### 4.2 Capacity tightness

Here $U_{\rm suf}$ is the minimum suffix bound in (2), and “pair + suffix” means $\min(\alpha_2,U_{\rm suf})$.

| scope | rows | $C_R<S$ | $C_R<\alpha_2$ | pair + suffix $=C_R$ | $\alpha_2>\alpha_3$ | $\alpha_3=C_R$ |
|---|---:|---:|---:|---:|---:|---:|
| census, $w=6$ | 66,457 | 23,595 | 32 | 66,457 | 32 | **66,457** |
| census, $w=12$ | 66,457 | 55,215 | 1,846 | 64,829 | 1,846 | **66,457** |
| census, $w=15$ | 66,457 | 61,214 | 5,453 | 61,061 | 5,453 | **66,457** |
| RULERS_01 | 61 | 3 | 0 | 61 | 0 | **61** |

Thus triple compatibility repairs **all 7,331** pair overestimates in this panel. The residual of pair + suffix is 1,628 rows at $w=12$ and 5,396 at $w=15$; those are also repaired when triple rows replace pair rows. These are measured facts on this panel only; the $\{0,9\}$ control above refutes universality.

### 4.3 Strictness of the new distance budgets

| scope | endpoint row (3) $<H$ | some suffix row improves endpoint row | $\min(S,U_{\rm suf})<S$ |
|---|---:|---:|---:|
| census, $w=6$ | 60,331 | 2,329 | 12,997 |
| census, $w=12$ | 66,414 | 7,425 | 33,728 |
| census, $w=15$ | 66,456 | 4,329 | 45,367 |
| RULERS_01 | 41 | 28 | 1 |

So the extra future/future suppliers and the extra terminal suffixes both contribute independently. On the curated near-extremal panel $S$ is already very small (maximum 3), which is why the hierarchy, rather than the hole-cardinality budget, supplies most of the remaining tightening there.

## 5. What this does and does not supply

The one-supplier row is a projection of two exact structures: the distance-incidence budget (1) and the four-local compatibility hypergraph (5). The quadratic histogram feature is now used inside each Sidon atom, while (4) supplies the deterministic pair joint-occupancy pattern. Triple and quadruple rows capture respectively the three-new-mark cross collisions and four-new-mark parallelograms that a pair graph cannot see.

The exactness of (5) does **not** make its optimization cheap, and the measurements do **not** bound $\alpha_3$, $\alpha_4$, $H$, or $C_R$ uniformly over the prefix seeds and completion windows required by the capacity reformulation. No diameter exponent, $h(N)$ bound, or prize claim follows. The useful next analytic question is whether a seed-uniform bound can be proved for the three-/four-supplier hypergraph without enumerating its independent sets.

## 6. Reproduction

From `.ultramath/smx0ep4c6/m2/`:

```bash
python3 multi_supplier_capacity.py --prefix multi_supplier_verified --pair-checks > multi_supplier_verified.out
python3 verify_multi_supplier.py multi_supplier_verified_rows.csv > verify_multi_supplier.out
sha256sum -c SHA256SUMS
```

Artifacts:

- `multi_supplier_capacity.py`: exact generator, suffix budgets, pair formula, clique bound, full-capacity DFS.
- `multi_supplier_verified_summary.json`: aggregate counts and strongest examples.
- `multi_supplier_verified_rows.csv`: all 199,432 rows, witnesses and active rows.
- `verify_multi_supplier.py`, `verify_multi_supplier.out`: independent exhaustive verification, $\alpha_3/\alpha_4$ hierarchy and false controls.
- `SHA256SUMS`: hashes of the code, report, data and verification output.
