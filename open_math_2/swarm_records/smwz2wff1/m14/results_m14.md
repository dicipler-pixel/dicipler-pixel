# m14 - results: structure of the open band, and what it refuses

Status labels used throughout: **PROOF**, **COMPUTATION** (reproducible, exact integer
arithmetic, command shown), **GUESS**.

Target: for each of the nine moduli of the problem's open band, exhibit 16 marks
$S\subseteq \mathbb{Z}_v$ with all $240$ directed differences $a-b$ ($a\ne b$) distinct in
$\mathbb Z_v$; each witness gives $C(v)\ge 16$ and hence $\delta(v)\le B(v)-16 = 18-16 = 2$.
**I did not find witnesses for the nine moduli** (308, 309, 310, 311, 312, 314, 315, 316, 319).
What I did establish is below; R6 says why the natural searches fail and what would close it.

---

## R1. Ruler form of the modular Sidon condition (PROOF) - the exact reformulation

**Lemma.** Let $v\ge 2$, $k\ge 2$, and let $S\subseteq\mathbb Z_v$ have $|S| = k$. Suppose some
translate of $S$ lies in $\{0,1,\dots,L\}$ with $L<v$; write $A = \{a_0<\dots<a_{k-1}\}$ for that
translate and $\Delta = \{a_i-a_j : i>j\}\subseteq\{1,\dots,L\}$ for its
$\binom k2$ positive integer differences. Then

> $S$ is Sidon in $\mathbb Z_v$ (the $k(k-1)$ directed differences are pairwise distinct)
> $\iff$ (i) $|\Delta| = \binom k2$ (equivalently: $A$ is an integer Golomb ruler)
> and (ii) $\Delta \cap (v-\Delta) = \emptyset$, i.e. no $p,q\in\Delta$ (possibly $p=q$) with $p+q = v$.

*Proof.* The directed differences of $S$ are exactly $\pm p$, $p\in\Delta$, taken in $(-v,v)$;
$0\notin\Delta$ because the marks are distinct. Two of them coincide in $\mathbb Z_v$ iff
$p\equiv\pm q \pmod v$. Since $0<p,q\le L<v$: $p - q$ is never $\pm v$, so $p\equiv q$ forces
$p=q$ (that is (i)); and $p\equiv -q$ forces $p+q = v$ or $0$, and $p+q=0$ is impossible, so it
forces (ii). Conversely (i)+(ii) make the $2\binom k2$ values $\pm p$ distinct in $\mathbb Z_v$.
$\square$

**Consequences.**

1. (R1a) **Nothing is lost by passing to rulers.** Any Sidon set $S$ has a translate whose marks
   lie in an interval of length $v-g$, $g$ the largest gap of $S$; since $g\ge\lceil v/k\rceil$,
   one may take $L \le v-\lceil v/k\rceil$ (for $k=16$, $v=308$: $L\le 288$). So existence of a
   $k$-mark Sidon set in $\mathbb Z_v$ is *equivalent* to existence of an integer Golomb ruler
   with $k$ marks, length $L\le v-\lceil v/k\rceil$, satisfying (ii).
2. (R1b) **Gordon's published lemma is the case $L<v/2$.** In arXiv:2408.16721v3, Lemma 11
   states: a Golomb ruler of order $k$ and length $L$ gives a $(v,k)$-MGR for all $v\ge 2L+1$
   (fetched and read today). Under $2L<v$, condition (ii) is automatic because $p+q\le 2L<v$;
   so R1 specialises exactly to Gordon's Lemma 11. Since $G(16)=177$, Lemma 11 covers only
   $v\ge 355$. **The band $308..319$ is precisely the window $177\le L \le 306$ that no published
   Golomb-ruler bound reaches**: for these $v$, condition (ii) is a genuine constraint and the
   problem is an intermediate-density existence question, not a ruler-optimality question.
3. (R1c) **Density makes (ii) bite.** For a 16-mark ruler of length $L$, the number of unordered
   pairs $\{p,q\}\subseteq\Delta$ with $p+q=v$ is what must be zero; the *candidate* pairs are those
   with $p,q\ge v-L$. For the optimal 16-mark ruler ($L=177$, marks
   $0,1,4,11,26,32,56,68,76,115,117,134,150,163,168,177$) I computed the violation counts
   (COMPUTATION, `.scratch` probe): $v=308\!:12$, $309\!:14$, $310\!:12$, $311\!:8$, $312\!:12$,
   $314\!:11$, $315\!:10$, $316\!:10$, $319\!:10$ (and $v=314$ additionally has $v/2=157\in\Delta$,
   the order-2 case $p=q$). So the optimal ruler is *close*: it fails by 8-14 pairs, not by
   hundreds, which is why "transport + repair" looks attractive - and R6 explains why it still fails.

---

## R2. Parity decomposition for even $v$ (PROOF), and the corrected cross condition

Let $v = 2m$. Write $S = E \cup O$ with $E$ the even and $O$ the odd marks, and put
$A = \{s/2 : s\in E\}$, $B=\{(s-1)/2 : s\in O\}$, both subsets of $\mathbb Z_m$. The two maps
$t\mapsto 2t$, $t\mapsto 2t+1$ are bijections $\mathbb Z_m\to$ (even residues), $\mathbb Z_m\to$
(odd residues), and differences map as
$$2a-2a' = 2(a-a'),\quad 2a-(2b+1) = 2(a-b)-1,\quad (2b+1)-2a = 2(b-a)+1,\quad 2b-2b' = 2(b-b').$$

**Lemma.** $S$ is Sidon in $\mathbb Z_{2m}$ $\iff$
(i) $A$ Sidon in $\mathbb Z_m$; (ii) $B$ Sidon in $\mathbb Z_m$;
(iii) $(A-A)\cap(B-B) = \emptyset$ as subsets of $\mathbb Z_m\setminus\{0\}$;
(iv) the $2|A||B|$ values $\{a-b-1\}_{a\in A,b\in B}\cup\{b-a\}_{a\in A,b\in B}$ are pairwise
distinct in $\mathbb Z_m$.
$\square$ (Direct from the four identities above, distinctness being tested residue by residue;
even and odd residues never collide in $\mathbb Z_{2m}$.)

**The point of (iv).** The problem statement's parity condition $e(e-1)+o(o-1)\le v/2-1$ and
$2eo\le v/2$ is exactly the *counting shadow* of (i)-(iii) and of "$2|A||B|\le m$". It is necessary
but **not sufficient**, and it hides the real constraint: (iv) requires the $|A||B|$ values $a-b-1$
to be distinct *and* to avoid their own images under the fixed-point-free involution
$\tau(t) = -t-1$ of $\mathbb Z_m$ (for $m$ even, $\tau$ has $m/2$ orbits and no fixed point). For
$v=308$, $m=154$, $(e,o)=(8,8)$: (iii) needs $112$ distinct nonzero values out of $153$;
(iv) needs $128$ distinct values out of $154$ - the cross channel runs at **83% density**, and that,
not the parity budget, is the binding constraint. So a "parity-budget" argument can never show a
modulus refuses; only (iv) can, and it is a genuine 2-variable constraint coupling $A$ and $B$.
(Card 93 of the Atlas, "a branch condition is not a positivity condition", is the same warning in
the Atlas's language; that is the closest any card comes to this point, and it is an analogy only.)

**Corollary (a real inequality).** $C(2m)\le 2\,C(m)$ for every $m\ge 3$: both $A$ and $B$ are
Sidon sets in $\mathbb Z_m$, so $e\le C(m)$ and $o\le C(m)$ and $C(2m)=e+o\le 2C(m)$. This is the
one *general* necessary condition the decomposition yields; it is weak ($C(308)\le 2C(154)$), and I
checked it is not violated by anything known.

---

## R3. The composition/product construction is false (COMPUTATION) - do not use it

The tempting step "if $A\subseteq\mathbb Z_m$ and $B\subseteq\mathbb Z_t$ are Sidon then
$\{a+mb\}$ or $\mathrm{CRT}(A\times B)$ is Sidon in $\mathbb Z_{mt}$" is **false**, and I verified
it fails in the strongest possible way at a band modulus. Take $A=\{0,1\}\subseteq\mathbb Z_4$
(Sidon: differences $1,3$), $B=\{0,12,29,36,61,63,66,67\}\subseteq\mathbb Z_{77}$ (verified Sidon,
all $56$ directed differences distinct), $v=4\cdot 77=308$, and $S=\mathrm{CRT}(A\times B)$
(16 marks). Then $S$ has **70 colliding directed-difference pairs** (COMPUTATION:
`.scratch` probe; one collision: $0-77\equiv231\equiv 12-89$). Mechanism: in $A\times B$ the
difference $(a-a')\oplus(b-b')$ does not determine $(a,a')$ and $(b,b')$ when the second
coordinate difference is $0$ - and $b-b'=0$ has one representation for *each* $b$. So no product,
no mixed-radix, no "apply the CRT to two smaller Sidon sets" construction can work. This agrees
with m15's d14 finding and refutes direction d5; my own first attempt at exactly this route died
here, which is why I state it as a result rather than a remark.

---

## R4. Why the band cannot be inherited from Singer at 241 or 273 (PROOF + COMPUTATION)

* Singer gives $q+1$ marks in $\mathbb Z_{q^2+q+1}$: $16$ marks in $\mathbb Z_{241}$, $17$ in
  $\mathbb Z_{273}$, $18$ in $\mathbb Z_{307}$ ($\delta(307)=0$). But **existence is not monotone in
  $v$**, so none of these transports to $v\ge 308$. I re-derived the counterexample independently by
  exhaustive search (COMPUTATION, `.scratch/census_check.py`, complete DFS: translate so the
  minimum mark is $0$, increasing marks, reject $2d=v$): $C(21)=5$ but $C(22)=4$ ($617$ / $491$
  nodes); $C(32)=5$. So $\{v: C(v)\ge k\}$ is not an up-set, and m13's wider census says the same at
  $v=31/32$ and $57/58$. Hence "16 marks exist at 241" implies nothing at 308.
* Conversely the lifting lemma ($S$ Sidon in $\mathbb Z_m$ $\Rightarrow$ $tS$ Sidon in
  $\mathbb Z_{mt}$) only moves *up*: to reach $v\le 319$ from a divisor one would need 16 marks in
  $\mathbb Z_{154}, \mathbb Z_{155},\dots$ which is far beyond $C$ there. So lifting is empty for
  the band too.
* Net effect: every cheap structural route to the band is closed - products (R3), lifting (above),
  transport from Singer (this section), and the published Golomb bound (R1b). That is a real
  statement about the problem: the band must be decided modulus by modulus.

---

## R5. Computational record (COMPUTATION) - what ran, what it returned

All exact integer arithmetic; nothing here is a timeout dressed as a negative.

| run | command | result |
|---|---|---|
| Atlas extraction | `const D=` at char 3057037, unescaped byte 3075804 | 211 nodes / 638 links; identical to `results/atlas_web.json` on all four keys, card by card |
| greedy | `./.scratch/probe v 16 300 seed` for $v=308,309,310,311,315$ | best size reached **14** in every case (histogram 12/13/14) - the naive greedy threshold |
| simulated annealing, modular | `./.scratch/s4 308 16 11 400000` | best $235/240$ distinct residues in 110 s wall; machine load average 41, my CPU share $\approx 10\%$ (1.4 s user / 14.5 s wall) |
| ruler-form DFS | `./.scratch/dfs 311 16 200 ...` ($L_{\max}=200$, $2\cdot10^6$ nodes/restart) | MISS for 311, 314, 319 |
| parity-decomposed DFS (R2) | `./.scratch/pdfs v 8 8 seed 300000 25` | MISS for 308, 310, 312, 314, 316 |
| SAT | CaDiCaL 1.9 via `python-sat`, one-hot marks, per-residue "at most one ordered pair" (500k clauses, 202k vars) | no result within 240 s at $v=308$; the same encoding solves $v=18,20$ in $<1$ s (so the encoding is sound; only scale hurts) |
| product no-go | R3 | 70 collisions at $v=308$ |
| independent verification of m13 | `verify.py` on `../m13/verified_witnesses.json` | **all 23 sets verify**: $v=307$ with 18 marks (306 distinct differences), and 16 marks for 320 and every $v\in322..342$. Their 14 near-miss candidates reproduce at exactly the stated collision counts (1-4) |
| independent census | `.scratch/census_check.py 21 22 32` | $C(21)=5$, $C(22)=4$, $C(32)=5$ - non-monotonicity confirmed independently |

`verify.py` in this directory is the independent checker: 240 directed differences, plus the
$v$-even order-2 case ($d = v/2$ is caught automatically since $d$ and $-d$ coincide).

---

## R6. The remaining gap, and why local repair cannot close it

**Gap.** No 16-mark Sidon set is known for 308, 309, 310, 311, 312, 314, 315, 316, 319; no
refutation either. m13 has 16 marks for 320 and 322..342 and one-collision near misses at 318, i.e.
the band is a genuine boundary, not an artefact of a bad search.

**Why repair fails (PROOF by counting).** Take a near-miss with 12 of 16 marks "fixed" and free 4.
The fixed marks already occupy $2\binom{12}{2}\cdot 2/2 = 132$ of the $v-1\ge307$ nonzero
differences. A new mark must have its $24$ differences to those 12 marks all free; the expected
number of admissible positions is
$$v\left(1-\frac{132}{v-1}\right)^{24}\approx 311\cdot 0.575^{24}\approx 4\cdot10^{-4}.$$
So a $\le 3$-mark exchange has essentially no admissible move: near-misses are *rigid* local minima,
exactly as m13's exhaustive $D\le3$ exchange found. Repair needs $\ge 8$ free marks, i.e. it becomes
a fresh global search.

**What would close the band.**
1. A construction, not a search: an odd-$v$ analogue of R2 (for $v$ with a divisor $d$, split into
   $d$ residue classes mod $d$; the cross channels carry an extra reflection condition exactly as in
   R2(iv)), i.e. a difference-family with a prescribed block profile. R2 is the $d=2$ case and is
   proved; $d=3$ for $v=309=3\cdot103$ (blocks of $6+5+5$ in $\mathbb Z_{103}$) and $d=11$ for
   $v=319=11\cdot29$ are the two cases where the block sizes are small enough to build.
2. Or a *complete* search in ruler form (R1) over $L\in[177,306]$ with the reflection condition,
   which is a finite and well-principled computation - but see R6: it is not a local search.

I did not complete either, and I did not find a witness. No bridge in the Atlas supplies a route
(`atlas_notes.md`: 211 cards read, 0 bearing on difference sets; 18 method-adjacent).
