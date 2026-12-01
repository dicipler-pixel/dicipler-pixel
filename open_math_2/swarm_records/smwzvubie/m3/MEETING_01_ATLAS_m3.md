# MEETING-01 ATLAS — member m3, Front 3 (trees / corrected ledger)

## Outcome

The end-block and interior-collision pictures **do compose into one exact instrument**, but not into a boundary-only rule. The common object is the cross-sum histogram and its circular collision energy. It gives:

1. a proof that the persistent linear collisions and the ring-wrap term add, with no cancellation;
2. a uniform end-block row which is zero on every genuine Sidon ruler and positive on the named 14-mark counterexample;
3. an exact alternative finite certificate at 13 marks: endpoint uniqueness, the new tail row, and **one** selected short slot recover $D\ge106$ on the already enumerated support, replacing the two selected slots $27,63$;
4. negative controls showing why the end-block row cannot replace the interior ledger in general.

The new row is quartic, not degree $\le3$. The full $(14,126)$ support is **UNKNOWN**. There is no new asymptotic diameter claim, no $h(N)$ claim, and no Rule R feasibility claim.

All computations below use exact integers. The owner's ring/seam, tail-tip and $U$ instruments are prior work; the Atlas cards are used for orientation, not as a transfer theorem.

## 1. Definitions

Let $A=\{a_0<\cdots<a_{k-1}\}\subset[0,D]$ be an anchored integral configuration, with $0,D\in A$. It need not be Sidon. Its positive spans are indexed by $(i,j,d,r)$, where $d=a_j-a_i$ and $r=j-i$. Put

$$N_d=\#\{i<j:a_j-a_i=d\},\qquad C(A)=\sum_{d=1}^D\binom{N_d}{2}.$$

Define the left/right cross-sum multiplicities

$$M_s=\#\{(x,y)\in A\times(D-A):x+y=s\},\qquad 0\le s<D.$$

For $m>D$, let $n_r(m)$ count **ordered** directed differences $(a,b)$, $a\ne b$, with $a-b\equiv r\pmod m$, and define

$$E_A(m)=\sum_{r=1}^{m-1}\binom{n_r(m)}{2},\qquad W_A(m)=(N*N)(m).$$

Here $E_A(m)=0$ exactly when $A$ is directed-difference Sidon in $\mathbb Z/m\mathbb Z$. The first $m>D$ with $W_A(m)=0$ is denoted $m_{\rm wrap}$ below. On a genuine linear Sidon ruler it is the tree worker's $m_{\min}$; on an arbitrary relaxed atom it must not itself be called a cyclic-Sidon modulus.

## 2. PROOF — the three pictures are one histogram

### 2.1 Cross sums reverse the distance histogram

For every $1\le d\le D$,

$$\boxed{N_d=M_{D-d}}.\tag{1}$$

Indeed, a span $x<D-y$ in $A$ has length $d=(D-y)-x$ exactly when its two end offsets satisfy $x+y=D-d$. This is the owner's tail-as-tip-sums identity, retained with multiplicities.

The endpoint statistic has the equivalent anchored-sum form

$$\boxed{U(A)=\sum_{s=1}^{D-1}\bigl(\mathbf1_{s\in A}+\mathbf1_{s\in D-A}\bigr)(M_s-1)}.\tag{2}$$

This is just substitution of $d=D-s$ in the original definition. Every term is nonnegative: $s\in A$ supplies the cross pair $(s,0)$ and $s\in(D-A)$ supplies $(0,s)$. Thus **$U$ audits cross sums at anchored locations only**. A repeated cross sum at an unanchored $s$ is invisible. This is another exact statement of the known endpoint-uniqueness/two-sum-free reading, not a replacement for it.

Split the complete collision energy by scale:

$$C=C_{\rm tail}+C_{\rm core},\qquad
\boxed{C_{\rm tail}=\sum_{2d>D}\binom{N_d}{2}
=\sum_{2s<D}\binom{M_s}{2}}.\tag{3}$$

If $s<D/2$, every cross pair summing to $s$ has both offsets below $D/2$. Hence $C_{\rm tail}$ is **entirely determined by the two end blocks**. The residual $C_{\rm core}$ is not certified by those blocks. Both rows are nonnegative integers and vanish on every genuine Sidon ruler.

### 2.2 Linear and wrap collisions add exactly

For $m>D$ and $1\le r<m$, reversing a span gives the identity $n_r(m)=N_r+N_{m-r}$, with $N_x=0$ outside $[1,D]$. Consequently

$$\boxed{E_A(m)=2C(A)+W_A(m)}.\tag{4}$$

The two terms are nonnegative. Existing repeated spans therefore survive at every modulus; a wrap-free hole cannot cancel them. For a genuine ruler $C=0$, recovering the tree worker's ring reading. For a relaxed atom, equation (4) is the required correction.

Combining (1) and the definition of $W$ gives, for $0\le s<D$,

$$\boxed{W_A(2D-s)=(M*M)(s)}.\tag{5}$$

Since $M_0=1$, the triangular recurrence

$$M_s=\frac12\left(W_A(2D-s)-\sum_{t=1}^{s-1}M_tM_{s-t}\right)\tag{6}$$

decodes the cross-sum multiplicities. For $2s<D$, only high-seam coefficients whose moduli satisfy $2(2D-s)>3D$, together with earlier decoded end-block multiplicities, are used. Thus the high seam determines every long-distance multiplicity $N_d$ with $2d>D$, and hence $C_{\rm tail}$. Shorter multiplicities require lower ring coefficients; the high end-block seam alone does not decode them.

The $N$-form of the same full decode, checked independently by the script, is $N_D=1$ and

$$N_d=\frac12\left(W_A(D+d)-\sum_{e=d+1}^{D-1}N_eN_{D+d-e}\right).\tag{7}$$

**Degree scope.** $M_s$ is quadratic in mark indicators. Therefore $U$ is cubic, while $C_{\rm tail}$, $W$ and $E$ are quartic. No degree-three strengthening is claimed here.

## 3. COMPUTATION — the named 14-mark atom

Let

$$A=(0,1,3,22,29,37,65,76,81,85,95,108,120,126).$$

Direct integer enumeration recomputed $U=0$, 91 spans, 84 distinct lengths, $C=7$, and all seven collision pairs at rank separation two. Their cross-sum reading is:

| doubled $d$ | tip sum $s=D-d$ | channel | rank separation |
|---:|---:|:---|---:|
| 19 | 107 | core | 2 |
| 28 | 98 | core | 2 |
| 36 | 90 | core | 2 |
| 39 | 87 | core | 2 |
| 43 | 83 | core | 2 |
| 44 | 82 | core | 2 |
| 73 | 53 | **tail** | 2 |

Thus

$$C_{\rm core}=6,\qquad\boxed{C_{\rm tail}=1},\qquad N_{27}=N_{63}=1.$$

The tail collision is exact:

$$73=126-(3+50)=126-(22+31),\qquad3+50=22+31=53,$$

with spans $[3,76]$ and $[22,95]$ (zero-based mark indices $(2,7)$ and $(3,10)$). The two old selected slots miss it; the uniform end-block row kills the atom **and its reflection**, since reflection preserves $N_d$ and hence $C_{\rm tail}=1$.

This is deliberately narrower than the rank-gap-two row: $C_{\rm tail}$ sees one of seven collisions, while $C_2=7$ sees all of them. The new point is that the tree/end-block instrument is not blind to all seven; it sees precisely the long one.

### Ring cross-sections

The script's first wrap-free modulus for the atom is $m_{\rm wrap}=235$. Equation (4), rather than the wrap-free condition alone, gives:

| atom $A$, $D=126$ | $m=127$ | 190 | 235 | 242 | 252 | 253 |
|:---|---:|---:|---:|---:|---:|---:|
| $2C$ | 14 | 14 | 14 | 14 | 14 | 14 |
| $W(m)$ | 64 | 21 | 0 | 4 | 1 | 0 |
| direct/decomposed $E(m)$ | 78 | 35 | **14** | 18 | 15 | 14 |

At $m=235$ the seam is closed, but the seven interior collisions remain as $E=14$. For comparison, the optimal/Singer 14-mark ruler in `RULERS_01.txt`,

$$(0,4,6,20,35,52,59,77,78,86,89,99,122,127),$$

has $C=C_{\rm tail}=U=0$, first wrap-free $m_{\min}=183$, and $E(183)=0$. The optimal 13-mark control has $D=106$, $m_{\min}=206$, and $E(206)=0$.

**No-new-count-bound caveat.** On honest rulers (4) reduces to the already assessed ring term. On arbitrary configurations, requiring $E=0$ at the trivial modulus $2D+1$ is exactly requiring $C=0$. The identity explains the obstruction; it is not presented as a new relaxed diameter inequality.

## 4. COMPUTATION — complete archived finite panels and negative controls

`tail_collision_panel.py` recomputed every row from coordinates in the coordinator-accepted m2 audit artifact `k13_survivor_table.json` (SHA-256 `a9aa58b4b5d78d5268ad0b065b0a2adc567bb4d4dcad0eae041c84fe0fadef92`) and the complete $k=11$ output. The decisive short-diameter rows are:

| panel / reflection class | $U$ | $C$ | $C_{\rm tail}$ | short doubled lengths | long doubled lengths | $N_{21}$ | $N_{27}$ | $N_{63}$ |
|:---|---:|---:|---:|:---|:---|---:|---:|---:|
| $k=11,D=71$, orientation 1 | 0 | 2 | **0** | 21,31 | none | 2 | 1 | 0 |
| $k=11,D=71$, orientation 2 | 0 | 2 | **0** | 21,31 | none | 2 | 1 | 0 |
| $k=13,D=104$, class 1 | 0 | 4 | **0** | 19,21,27,41 | none | 2 | 2 | 1 |
| $k=13,D=104$, class 2 | 0 | 4 | **1** | 17,26,37 | 63 | 1 | 1 | 2 |
| $k=13,D=105$ | 0 | 7 | **2** | 23,27,29,38,43 | 63,74 | 1 | 2 | 2 |
| $k=14,D=126$ named atom | 0 | 7 | **1** | 19,28,36,39,43,44 | 73 | 1 | 1 | 1 |

The two $k=11$ rows are the two orientations of one reflection pair. The archived complete 13-mark search has no $U=0$ classes at $D=94,\dots,103$. The first-three-ranks argument excludes smaller $D$ in the fixed band-one/two-pointwise-tail base model. Therefore the table proves, on that exact model,

$$\boxed{\mathbb E[U]=0,\quad \mathbb E[C_{\rm tail}]=0,\quad \mathbb E[N_{27}]\le1
\quad\Longrightarrow\quad D\ge106.}\tag{8}$$

The known genuine ruler at $D=106$ satisfies all three, so the minimum is 106. This replaces the two physical caps $N_{27},N_{63}$ by one physical cap and one uniform scale-selected end-block row. At $D=106$, four reflection classes survive (one genuine, three non-Sidon), so (8) is **not** a rigidity or support-classification claim.

The controls prevent over-reading this finite success:

- Tail alone fails at $k=11,D=71$: both atoms have $C_{\rm tail}=0$.
- Tail alone also fails on the first $k=13,D=104$ atom.
- A generic core row would close these gaps only by imposing more of the actual Sidon support condition; it is not advertised as a cheap new relaxation.
- The tail row kills the **named** 14-mark atom, not all possible $(14,126)$ atoms.

## 5. Scope refinement for $m_{\min}$ and the “stretch” wording

**PROOF + exact counterexamples.** A first wrap-free hole need not be a terminal hole:

- Optimal/Singer $k=14,D=127$: $W(183)=0$, but $W(191)=16$, $W(244)=3$, and $W(254)=1$.
- The $D=126$ atom: $W(235)=0$, but $W(242)=4$ and $W(252)=1$.

Also $2\cdot183<3\cdot127$, so the optimal 14-mark ruler's first hole lies outside the high-tip regime $2m>3D$ where the four-tip identity alone controls every representation. Thus $c=2D-m_{\min}$ remains a well-defined finite statistic, but is **not generally a contiguous terminal uncovered stretch**, and is not universally proved end-block-only by that identity. This does not challenge the reported $k=8,\dots,11$ correlations; those census objects were not re-run here. It narrows the interpretation and warns against applying a ruler definition unchanged to relaxed atoms.

## 6. Atlas reading, without a forced transfer

The full bodies, not the truncated JSON, were read in `results/atlas_cards.txt`.

- **B17, “Overflow builds the wall it overflows.”** Here the algebraic overflow is literal multiplicity $M_s>1$ (equivalently $N_d>1$), and $(M*M)$ is the ring wall. The first-hole scalar discards most of that multiplicity information; the triangular decode retains it. This is an analogy suggested by the card, while equations (1)–(7) are the actual proof. No optical rank or capacity theorem is imported.
- **B141, “A gapped census obeys an area law…”** The card itself makes the gap load-bearing. There is no spectral gap or fermion projector in this ruler calculation, so no area law transfers. The useful warning is boundary completeness: the exact scale split $C=C_{\rm tail}+C_{\rm core}$, the two $k=11$ controls, and the all-short $D=104$ atom explicitly defeat a tip-only census on those panels.

The composition that survived is therefore algebraic and scoped, not an Atlas-to-ruler theorem by analogy.

## 7. Verification ledger and reproduction

**COMPUTATION scope.** `compose_collision_ring.py` exhaustively checked every anchored configuration with $1\le D\le12$ (4,095 configurations):

- 49,152 direct ordered-modular-difference identities for equation (4);
- full wrap-to-histogram decoding for every configuration;
- for every configuration, equation (1), the cross-sum form (2) of $U$, equation (3), and all $D$ coefficients in equation (5);
- high-only decoding on the named atom and optimal controls;
- 455, 335 and 436 ordered four-tip wrap representations respectively for the atom and the optimal 14-/13-mark controls.

The script compares direct definitions with independently evaluated formulas and terminates with assertions on mismatch; both scripts exited 0. Raw JSON tables are in the `.out` files. There is no FFT, floating point, LP rounding, or probabilistic certificate.

Run from this member directory:

```bash
python3 compose_collision_ring.py > compose_collision_ring.out
python3 tail_collision_panel.py > tail_collision_panel.out
```

The panel script reads, without modifying, the prior m2 artifacts under `.ultramath/smwzuxrns/m2/`. The named 14-mark atom and its rank dissection originate in GPT/Codex Cycle 2 and the accepted m6 audit; all values used here were recomputed locally.

### Grade summary

| Claim | Grade and exact scope |
|:---|:---|
| Cross-sum dictionary, anchored-$U$ form, tail/core split | **PROOF**, every anchored integral configuration |
| $E=2C+W$, high-seam convolution/decode | **PROOF**, every anchored integral configuration and stated modulus range |
| $C_{\rm tail}=1$ on the named atom/reflection | **COMPUTATION**, exact integers, those two configurations |
| Alternative $D\ge106$ certificate (8) | **PROOF modulo the archived exhaustive finite panel**, independently re-evaluated row by row |
| Full $(14,126)$ exclusion or optimum | **UNKNOWN** |
| Universal terminal-stretch/end-block interpretation of $m_{\min}$ | **FALSE as a general interpretation**, exact counterexamples above |
| Any asymptotic deficit, Rule R margin, or prize consequence | **NOT CLAIMED** |

## 8. Minimal next experiment

On $(14,126)$, enumerate or otherwise certify the full base-model support with $U=0$ **after** imposing $C_{\rm tail}=0$, without reinstating the two old slots. If it is empty, (8)'s uniform tail mechanism has a genuine held-out diameter certificate. If it is nonempty, tabulate the survivors' core collision sums $s\ge D/2$ and rank separations: those configurations, rather than the named atom, are the correct minimal target for the interior row. Until that test, the defensible conclusion is the exact composition plus the finite panel results above.
