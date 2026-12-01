# Higher-arity outside-wall stress test

## Scope and conventions

**COMPUTATION/PROOF, not an asymptotic estimate.** Every set below is a set of
integers. “Sidon” means that distinct unordered 2-multisets have distinct sums;
doubles are included. The seed $A$ is Sidon, $0,D\in A\subseteq[0,D]$,
$L\subset(-\infty,0)$, and $R\subset(D,\infty)$. Elements denoted by
$x,x',x''$ are in $L$, those denoted by $y,y',y''$ are in $R$, and $a,b$ are
in $A$. This note tests *several* outside additions. It does not dispute the
correct one-left/one-right wall theorem, and it makes no claim about $h(N)$.

## 1. Exact classification after the two halves are legal

### Theorem (PROOF)

Assume that both half-extensions

$$H_L=A\cup L,\qquad H_R=A\cup R$$

are Sidon. Then $A\cup L\cup R$ is Sidon **if and only if none** of the following
six nontrivial sum equalities holds.

| name | collision | interpretation |
|---|---|---|
| $W$ | $x+y=a+b$ | the original seed wall, $(a,b)$ unordered with doubles |
| $T_L$ | $x+y=x'+a$ | left triangle; necessarily $x'>x$ |
| $T_R$ | $x+y=y'+a$ | right triangle; necessarily $y'<y$ |
| $C_L$ | $x+y=x'+x''$ | cross sum equals a left pair sum |
| $C_R$ | $x+y=y'+y''$ | cross sum equals a right pair sum |
| $E$ | $x+y=x'+y'$ | two distinct left-right pairs have equal sums |

In $T_L$ and $T_R$, the primed and unprimed marks on the common side are
necessarily distinct. In $E$, $(x,y)$ and $(x',y')$ are distinct ordered
left-right pairs; equivalently, a nonzero difference is shared:
$x-x'=y'-y$.

### Proof

Classify an unordered pair sum by its blocks:
$AA,LA,LL$ lie in $H_L$, while $AA,RA,RR$ lie in $H_R$. Equalities inside either
half are excluded by hypothesis. Cross-half comparisons not involving an $LR$
pair are also impossible or already excluded:

* $LA=RA$ would give $y-x=a-b$, although $y-x>D$ and $|a-b|\le D$.
* $LL<0$, $0\le AA\le2D<RR$, $LA<D$, and $RA>D$, eliminating the remaining
  cross-half sign/range comparisons.
* Comparisons such as $AA=LA$ or $AA=RA$ lie inside a legal half.

Thus a remaining collision must contain an $LR$ pair. Comparing it with
$AA,LA,RA,LL,RR,LR$ gives precisely $W,T_L,T_R,C_L,C_R,E$, respectively.
No index coincidences have been silently discarded. If $x'=x$ in $T_L$, then
$y=a$, impossible; hence $y-a=x'-x>0$. Likewise $y'=y$ in $T_R$ is impossible,
and $x-a=y'-y<0$. Conversely, each displayed equality supplies two distinct
unordered 2-multisets with the same sum. □

### Window corollary (PROOF)

Suppose $L\subseteq[-p,-1]$ and $R\subseteq[D+1,D+q]$. Then $C_L$ implies

$$D+1\le y=x'+x''-x\le -1-1+p=p-2,$$

so $p\ge D+3$. Similarly $C_R$ implies

$$-1\ge x=y'+y''-y\ge2(D+1)-(D+q)=D-q+2,$$

so $q\ge D+3$. In particular, with padding $p=q=21$ and diameter $D>30$, the
wide-cap families $C_L,C_R$ cannot occur. The families $T_L,T_R,E$ can still
occur and are not removed by narrow windows.

### Original two-mark theorem as a corollary (PROOF)

For $L=\{x\}$ and $R=\{y\}$, the two half hypotheses are exactly the stated
individual legality hypotheses. The triangle and rectangle families need
multiple marks on a side, while $C_L$ would read $x+y=2x$ and $C_R$ would read
$x+y=2y$, both impossible. Only $W:x+y=a+b$ remains.

## 2. What changes on one side before the halves are legal

**PROOF.** If one assumes only that every $A\cup\{x\}$ ($x\in L$) is
individually Sidon, the possible additional collisions within $A\cup L$ are

$$S_1:x+a=x'+b,\qquad S_2:x+x'=x''+a,\qquad
S_3:x+x'=x''+x''',$$

where the compared unordered pair representations are distinct. Indeed,
without an $LL$ term only a new $S_1$ can involve two different left marks;
comparisons with just one new mark are covered by individual legality. An $LL$
term cannot equal an $AA$ term by sign, leaving $S_2$ and $S_3$. The right-side
normal forms are identical after replacing $x$ by $y$.

**COMPUTATION / explicit same-side witness.** Take $A=\{0,1\}$. Both
$A\cup\{-3\}$ and $A\cup\{-2\}$ are Sidon, but their union is not:

$$-3+1=-2+0=-2.$$

This is $S_1$. Requiring legal left and right halves is not redundant.

## 3. Pairwise joint checks cannot be iterated

### Arity-three witness (COMPUTATION, directly checked by sums)

Use

$$A=\{0,1\},\qquad L=\{-6,-4\},\qquad R=\{3\}.$$

The following three extensions are all Sidon:

$$A\cup L,\qquad A\cup\{-6,3\},\qquad A\cup\{-4,3\}.$$

More strongly, **every proper subset** of the three outside marks gives a
Sidon extension. The full extension nevertheless has

$$-6+3=-4+1=-3,$$

which is $T_L$. No pairwise joint-placement test, however thorough, detects
this before all three outside marks are present.

### Arity-four witness using no seed mark in the collision (COMPUTATION)

Use

$$A=\{0,1\},\qquad L=\{-5,-3\},\qquad R=\{8,10\}.$$

Both half-extensions are Sidon, and all four sets $A\cup\{x,y\}$ with
$x\in L,y\in R$ are Sidon. Their cross sums are $3,5,5,7$, none belonging to
$A+A=\{0,1,2\}$, so the original wall test specifically passes every pair.
Again every proper outside subset is Sidon, but the full set is not:

$$-5+10=-3+8=5.$$

This is $E$, a genuine arity-four obstruction. The replay exhaustively checks
all these statements with exact integer pair-sum tables.

## 4. Corrected joint model and the FFT limitation

**PROOF.** Let $V$ be any finite set of individually legal outside candidates.
Define $\mathcal F_A(V)$ to be the inclusion-minimal subsets $T\subseteq V$
such that $A\cup T$ is not Sidon. Every such $T$ has $2\le |T|\le4$: lower
bound follows from individual legality, and an equality of two pair sums uses
at most four outside entries. For every $Z\subseteq V$,

$$A\cup Z\text{ is Sidon}\quad\Longleftrightarrow\quad
\text{no }T\in\mathcal F_A(V)\text{ satisfies }T\subseteq Z.$$

If $A\cup Z$ is not Sidon, a collision inside $Z$ restricts to a non-Sidon
subset of at most four outside marks, which contains a minimal such subset;
conversely, any forbidden subset already makes its superset non-Sidon. Thus the
exact higher-arity object is a nonuniform hypergraph of arity at most four, and
legal joint extensions are its independent sets.

The replay computes minimal forbidden edges

$$\{(-6,-4,3)\}\quad\text{and}\quad\{(-5,-3,8,10)\}$$

for the two examples. Hence a pairwise compatibility graph, even one including
all same-side and wall edges, is insufficient in this generalized setting.

**Scoped FFT conclusion.** The indicator convolution exactly counts the binary
$W$ losses for the original one-left/one-right experiment. It does not, without
additional higher-arity terms, count independent sets of the hypergraph above
or certify iterated additions. This is a failure of naive iteration, not a
failure of the original FFT identity for pairwise placements.

## 5. Replay and finite validation

Run from this directory:

```bash
python3 higher_walls.py
```

The script uses only the Python standard library and exact integers. It checks
Sidon legality directly from all unordered pair sums, including doubles, and
independently compares the six-family predicate with that direct definition.

**COMPUTATION, COMPLETE only in this stated finite scope:** for every
$D=1,2,3,4$, seed $A=\{0,D\}$, every left set of size at most three in $[-5,-1]$
and every right set of size at most two in $[D+1,D+5]$ having individually
legal candidates and Sidon half-extensions, there were 217 admitted $(A,L,R)$
configurations and 0 predicate/direct mismatches. All six families occurred in
this finite audit. This is not an exhaustive claim for other seeds or windows.
The displayed witnesses are the first returned by the script’s explicit finite
lexicographic searches; no global-minimality claim is needed or made.
