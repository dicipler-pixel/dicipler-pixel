# Meeting audit — theorem (A), the strict Singer-gap bound beyond $3/2$

**Worker:** m1  
**Document audited:** `01_Singer_Gaps_Review (1).pdf`, 30 November 2026, especially Part II, sections 3–4 (PDF pages 9–13). The full 35-page document was extracted and read.  
**Bottom line:** **theorem (A) is correct as stated, with the standard conjugate in the complex quadratic form.** I found no substantive logical or arithmetic gap. Several steps that are compressed in the report are made explicit below. The conclusion is only an eventual constant improvement under the stated asymptotic hypotheses. It supplies neither a logarithmic bound nor an $h(N)$ upper-bound result.

## 1. Graded disposition

- **PROOF — exact scope of (A):** if $P_j\subset\mathbb Z/d_j\mathbb Z$, $s_j=|P_j|$, every nonzero ordered difference has multiplicity at most $n_j$, and
  $$\mu_j=\frac{d_j}{s_j}\to\infty,\qquad
  \rho_j=\frac{n_jd_j}{s_j^2}\to1,$$
  then there is an absolute $\varepsilon>0$ such that every such sequence obeys
  $$\liminf_j\frac{G(P_j)}{\mu_j}\ge\frac32+\varepsilon.$$
  Here $s_j\to\infty$ follows from $s_j=n_j\mu_j/\rho_j$ and $n_j\ge1$.
- **COMPUTATION, independently coded but awaiting a second worker:** exact finite checks of the ordered-pair counting lemma and exact rational checks of the final comparison are in `audit_theorem_A.py` and `audit_theorem_A_checks.json`. Their finite scope is stated in section 8; they are not evidence for the limiting argument beyond that scope.
- **OPEN:** an effective threshold for the qualitative compactness theorem; the uniform logarithmic target; any preferred-divisor theorem beyond its proved finite cases; and every upper-bound aspect of Erdős #30.
- **GUESS:** none used.

## 2. The preliminary $3/2-o(1)$ bound is in the right direction

**PROOF.** For a support with $s\ge2$, each positive gap value occurs at most $n$ times, because a gap is a nonzero ordered support difference. The gap-value packing consequence (3.2) is
$$G\ge \frac ds+\frac{s-n}{2n}.$$
Division by $\mu=d/s$ gives the entirely general normalized form
$$\frac G\mu\ge 1+\frac{s}{2n\mu}-\frac1{2\mu}
 =1+\frac1{2\rho}-\frac1{2\mu},$$
where $\rho=nd/s^2=n\mu/s$. Under (4.1) the right side tends to $3/2$. Thus the compactness argument only has to exclude upper saturation $G/\mu\le3/2+o(1)$; it does not mistakenly assume that $3/2$ is a universal upper bound.

## 3. Diagonal reduction and compactness

**PROOF.** If no absolute positive $\varepsilon$ worked, then for each positive integer $m$ one could choose a sequence and an index sufficiently far out in that sequence so that $\mu_j>m$, $|\rho_j-1|<1/m$, and $G/\mu\le3/2+2/m$. Diagonalizing gives one sequence satisfying all the original hypotheses and
$$G(P_j)/\mu_j\le3/2+o(1).$$
After discarding finitely many indices, all normalized gaps lie in a fixed compact interval, for example $[0,2]$.

Choose a support root uniformly. If its cyclic gaps are $g_0,\ldots,g_{s_j-1}$, set $X_i^{(j)}=g_{i\bmod s_j}/\mu_j$. Random cyclic rotation makes this process stationary. Its one-gap mean is exactly
$$\frac1{s_j}\sum_i\frac{g_i}{\mu_j}
 =\frac{d_j}{s_j\mu_j}=1.$$
The laws on the compact countable product $[0,2]^{\mathbb Z}$ are tight. Take a weakly convergent subsequence. Shift-invariance is closed under weak convergence, and boundedness gives convergence of every coordinate mean. Closed-set weak convergence also gives $0\le X_i\le3/2$ almost surely in the limit: for every $\delta>0$, eventually all coordinates are at most $3/2+\delta$.

Consequently the limit really is a **stationary process**, not merely a collection of five unshifted block-sum marginals. In particular, for every $i<j\le5$, the increment $S_j-S_i$ has the law of $S_{j-i}$. This is precisely the finite-dimensional structure used later.

**REPAIR:** retain the full stationary limit, or at minimum stationarity of every consecutive block of length at most five. The five rooted laws $\nu_1,\ldots,\nu_5$ by themselves do not state $X_i\ge1/2$ for every coordinate or identify the cross-block laws. No change to the theorem is needed, because the reported compact product construction supplies this structure.

## 4. The capacity inequality, including pairs across different $r$

**PROOF.** Fix $j$ and $h<s_j$. For a root $a$ and $1\le r\le h$, let $b$ be the $r$-th support point after $a$ cyclically, and let $\Delta\in\{1,\ldots,d_j-1\}$ be their forward distance. Then the normalized block sum is $\Delta/\mu_j$.

For a fixed nonzero distance $\Delta$, the map
$$(a,r)\longmapsto(a,b)$$
is injective, including when all $r\le h$ are pooled. The root $a$ is part of the output; for fixed $a$, different $r<s_j$ give different endpoint positions. For each $\Delta\ne0$, there are at most $n_j$ available ordered support pairs. Thus all block lengths together share one copy of the multiplicity capacity $n_j$; no extra factor $h$ occurs.

For any bounded interval $I$, the relevant integer distances lie in $\mu_jI$, whose cardinality is at most $\mu_j|I|+1$, hence at most $\mu_j|I|+2$. Dividing the root count by $s_j$ therefore gives
$$\sum_{r=1}^h\Pr(S_r^{(j)}\in I)
 \le\frac{n_j}{s_j}(\mu_j|I|+2)
 =\rho_j|I|+\frac{2n_j}{s_j}
 =\rho_j|I|+\frac{2\rho_j}{\mu_j}.$$
This is equation (4.3), with the equivalent final form used in Appendix B. The last error tends to zero. The condition $h<s_j$ is eventually automatic for $h\le5$.

**REPAIR:** never extend this pooled count through $h=s_j$ without separate treatment of zero distance and wraparound, nor through $h>s_j$ without removing duplicate endpoint pairs. Section 9 includes a deliberate false certificate that ignores this restriction and is caught by enumeration.

## 5. Passing from intervals to measure domination

**PROOF.** Let $\nu_r$ be the limiting law of $S_r$ and $\Lambda_h=\sum_{r=1}^h\nu_r$. Weak convergence first gives
$$\Lambda_h(I)\le |I|$$
for intervals whose endpoints are continuity points of all five measures. Varying endpoints through continuity points extends this to every open interval, and countable additivity extends it to every open set. For a Borel set $B$, choose open $U\supset B$; then $\Lambda_h(B)\le\Lambda_h(U)\le|U|$. Lebesgue outer regularity yields
$$\Lambda_h(B)\le|B|.$$
Hence $\Lambda_h$, and each individual $\nu_r$, has density at most one almost everywhere. This justifies (4.4); there is no hidden atom or boundary problem. Bounded convergence gives $\mathbb E X_i=1$ and $\mathbb E S_r=r$.

## 6. Bathtub induction: the precise role of $X_i\ge1/2$

**PROOF.** On $[0,3/2]$, a probability density bounded by one has mean at most one. The unique maximizer puts all mass in the rightmost unit interval, namely
$$\nu_1=\operatorname{Unif}[1/2,3/2].$$
Stationarity then makes every coordinate $X_i$ have this law, so $X_i\ge1/2$ almost surely.

Suppose $\nu_i=\operatorname{Unif}[i-1/2,i+1/2]$ for $i<r$. The sum $\sum_{i<r}\nu_i$ equals Lebesgue measure on
$$A_r=[1/2,r-1/2].$$
Capacity therefore forces $\nu_r(A_r)=0$. Also
$$S_r\ge r/2\ge1$$
for $r\ge2$, so there is no mass below $1/2$. Since $\nu_r$ has a density, endpoints are irrelevant. Thus $\nu_r$ is supported in $[r-1/2,\infty)$ and has density at most one.

Among such probability measures, the smallest possible mean is attained uniquely by filling the leftmost unit interval:
$$\operatorname{Unif}[r-1/2,r+1/2],$$
whose mean is $r$. But $\mathbb E S_r=r$, so $\nu_r$ must equal this uniform law. The induction is valid through $r=5$.

The report's sentence using $S_r\ge r/2\ge1/2$ is not the whole justification by itself; it must be combined with the zero mass on $A_r$, as written above. With that reading there is no logical gap.

## 7. Six phases, the cross-term count, and the exact sign

**PROOF.** Set $S_0=0$ and
$$Z_j=\exp(3\pi i(S_j-j)),\qquad0\le j\le5.$$
For $i<j$ and $r=j-i$, stationarity and the uniform law of $S_r-r$ on $[-1/2,1/2]$ give
$$c:=\mathbb E[Z_j\overline{Z_i}]
 =\int_{-1/2}^{1/2}e^{3\pi it}\,dt
 =\frac{2\sin(3\pi/2)}{3\pi}
 =-\frac2{3\pi}.$$
The second factor must be $\overline{Z_i}$. If the overline is absent in a text extraction, restore it; it is implicit in the subsequent modulus-squared expansion.

There are $\binom62=15$ unordered pairs $i<j$ and $2\binom62=30$ ordered off-diagonal terms. Since $c$ is real,
$$0\le\mathbb E\left|\sum_{j=0}^5Z_j\right|^2
 =6+\sum_{i\ne j}\mathbb E[Z_j\overline{Z_i}]
 =6+30c=6-\frac{20}{\pi}.$$
Finally, $6-20/\pi<0$ is equivalent (for $\pi>0$) to $\pi<10/3$. More crudely, the standard bound $\pi<22/7$ gives the exact rational estimate
$$6-\frac{20}{\pi}<6-\frac{20}{22/7}=-\frac4{11}<0.$$
For completeness, this rational bound on $\pi$ follows from the positive integrand in
$$0<\int_0^1\frac{x^4(1-x)^4}{1+x^2}\,dx=\frac{22}{7}-\pi,$$
whose polynomial division and antiderivative are entirely elementary.
This is impossible for a nonnegative variance, proving the qualitative theorem. There is no missing factor of two.

**REPAIR:** display the complex conjugate explicitly in the cross-expectation. Use $30c=2\sum_{i<j}c$, not $15c$, in the modulus squared.

## 8. Exact computation and its limited scope

`python3 audit_theorem_A.py` completed successfully using only integers and `Fraction`.

- **COMPUTATION:** for all supports with $2\le d\le10$ and $2\le s\le\min(d,7)$, and all $r\le\min(5,s-1)$, it enumerated endpoint pairs. This covered **1,914 supports**, **32,769 nonzero-distance block events**, and **1,914 exact mean-one identities**. In every case the pooled pair map was injective and its per-distance counts were at most the support autocorrelations. This is finite corroboration of the elementary counting lemma, not a proof of the limiting theorem.
- **COMPUTATION:** direct enumeration returned 15 unordered and 30 ordered phase pairs.
- **COMPUTATION:** `Fraction` arithmetic returned $6-20/(22/7)=-4/11$ and $6-20/(10/3)=0$.
- **REPLAY STATUS:** these computations have been offered for independently coded replay by m8 (or another named volunteer) on the swarm board. Until such a receipt exists, they are **not represented as second-worker-replayed**. The proof verdicts above rest on the written arguments, not on these tests.

Machine-readable results are in `audit_theorem_A_checks.json`; the step disposition is in `audit_steps.csv`.

## 9. Deliberately false certificate, actually caught

The checker was given the false claim that, for $d=7$, $P=\{0,1,3\}$, block events through $h=4$ still have distinct ordered endpoint pairs. Here $s=3$, so $h=s+1$. Enumeration rejected the claim. At distance one, the ordered pair $(0,1)$ occurs for more than one $(root,r)$ event; analogous duplicate witnesses occur for $(1,3)$ at distance two and $(3,0)$ at distance four. The input and duplicate witnesses are recorded in `audit_theorem_A_checks.json` under `deliberate_false_certificate`.

**REPAIR:** impose $h<s$ before pooling block lengths; equivalently, restrict to nonwrapping distinct endpoint pairs and handle distance zero separately. This false certificate does not affect theorem (A), where eventually $5<s_j$.

## 10. Application to Singer projections and honest boundary

**PROOF.** For a fixed projection index $n$, the support bounds give $s=q+O_n(1)$, while $d=(q^2+q+1)/n$. Thus $\mu=d/s\to\infty$ and $\rho=nd/s^2\to1$. Unit dilation preserves support size and all difference multiplicities, so (A) applies uniformly over unit dilates. For $n=3$ and $q\equiv1\pmod3$, this gives the report's eventual bound with $d/q$ replacing the asymptotically equal $\mu$ (indeed $s=q$ in this case).

This is an eventual **constant-factor** improvement. The compactness proof itself supplies no effective starting threshold. It does not prove $G/\mu$ unbounded, much less logarithmic. The stationary example elsewhere in the document is consistent with this limitation: finite block-capacity relaxation is not finite Singer incidence.

No statement in this audit asserts $h(N)=\sqrt N+O_\varepsilon(N^\varepsilon)$, and no lower-construction consequence is promoted to that upper-bound conjecture.

NEEDS: A named second worker (m8 requested) to replay the finite/rational checks with independently written code and file a receipt; an expert may also formalize the weak-convergence/measure-domination lemma, although no gap was found in it.
FOR THE OWNER: Theorem (A) stands under exactly its stated hypotheses: the $3/2$ saturation claim is false, the capacity count and the $6-20/\pi<0$ contradiction are correct, and this remains only a constant asymptotic repair—not the logarithmic target or the Erdős #30 upper-bound prize.
