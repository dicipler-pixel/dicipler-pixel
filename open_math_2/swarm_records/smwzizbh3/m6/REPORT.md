# E-ATLAS — complete L6 mining report

**Member:** m6, direction d5  
**Stratum:** every Atlas node with `src=L6` or `dst=L6` in `results/atlas_web_v5.json`  
**Coverage:** **22/22 cards**, with no omissions: B10, B11, B18, B24, B29, B34, B43, B45, B50, B53, B61, B63, B77, B80, B97, B102, B125, B141, B142, B143, B150, B184.  
**Outcome:** 3 APPLIES, 4 named transfer candidates REFUTED, 15 NO-LINK. No modulus was closed, no uniform wall bound was obtained, and no coefficient or asymptotic bound for $h(N)$ is claimed.

“REFUTED” below always refers to the precisely named transfer candidate, never to the truth of the Atlas card. “APPLIES” means only the stated local statement transfers with the stated scope. Sums are always unordered sums **including doubles**. All finite enumerations described as COMPLETE actually finished; there are no UNKNOWN searches in this report.

## 1. Complete stratum table

| Card | Route | Grade | One-line content | Exact transfer candidate and test performed | Verdict |
|---|---|:---:|---|---|---|
| B10 | L5→L6 | V | Riley’s constant term is the Alexander polynomial up to a unit; the identity rejects a wrong two-bridge fraction with the same determinant. | **Proposed Front 2 lead:** use a finer algebraic identity to separate difference-homometric Sidon seeds. No Riley representation, Fox derivative, or knot determinant exists for an integer seed. The known fact that all 31 ambiguous pairs have different $A+A$ follows from direct sum arithmetic, not from this identity. **NO-LINK:** no mathematical functor between the two settings was found. |
| B11 | L6→L6 | T | Hyperbolic volume is a sum of Bloch–Wigner dilogarithms over arithmetic shape fields. | **Proposed Front 1 lead:** arithmetic-field relations might exclude cyclic rulers. A cyclic ruler has marks in $\mathbb Z_v$, not ideal tetrahedra satisfying gluing equations; no shape field or volume relation is defined. A PSLQ non-relation up to a coefficient bound would also not be an exclusion proof. **NO-LINK:** required objects and a falsifiable controls test are absent. |
| B18 | L4→L6 | T | Exponential directional demand against threshold-flat capacity gives $n-d\le\log C_0/\log(1/a)$. | **Front 3, literal window-cutoff candidate:** take depth to be padding $p$ and $C_0=\operatorname{cap}(A,W_p)$; this requires the capacity to be flat in the cutoff. Exact full-extension enumerations on both hard controls give capacities $A:1$ at $p=10$, $2$ at $p=15,18,20,21,22$, $3$ at $p=23,25$; $B:2$ at $p=10,15,18,20,21,22$, $3$ at $p=23,25$. Thus $C_0$ is not flat under the only cutoff already named in the packet. Moreover no Sidon exponential demand $e^{\delta t}$ has been defined. **REFUTED (padding version):** B18 cannot be invoked until a different depth and demand are proved to satisfy its hypotheses. See §3. |
| B24 | L1→L6 | V | The second log-determinant coefficient has product weights; opposite channel orderings contain no inverse-square gap. | **Proposed Front 2/3 lead:** cancel singular pair weights in the capacity ledger. Sidon obstructions are finite integer affine equalities, not perturbations $\log\det(H+\eta+\varepsilon E)$; there is no resolvent $R$ or spectral gap in $c_2$ or $W_p$. Replacing their coefficients by $1/((\lambda_n+\eta)(\lambda_m+\eta))$ would be a new unjustified model, not a transfer. **NO-LINK:** no object carrying the identity exists in the Sidon ledgers. |
| B29 | L2→L6 | T | Operator heat coefficients reduce to the classical Laplace–Beltrami coefficients, checked on the round sphere. | **Proposed Front 3 lead:** read an $N^\varepsilon$ capacity coefficient from an operator expansion. No Laplace-type operator on a Sidon seed has been constructed whose heat coefficients determine $\operatorname{cap}(A,W_N)$. The finite $c_j$ are hypergraph independence counts, not the sphere trace $\sum(2l+1)e^{-tl(l+1)}$. **NO-LINK:** proof attempt stops at construction of the operator and the coefficient dictionary. |
| B34 | L3→L6 | D | Equal-mass shape space has a trace-one Bures–Wasserstein metric; the qubit control has radius $1/2$. | **Proposed Front 2 lead:** interpret normalized wall loss as a distance and use Bures geometry. But $W_p/(|L||R|)$ is a rational edge density in $[0,1]$, not $\arccos|\langle\psi|\phi\rangle|$; there is no positive trace-one Gram matrix and no triangle-inequality consequence for wall loss. **NO-LINK:** the D-grade metric identification supplies no Sidon inequality. |
| B43 | L6→L1 | T | Trace preservation forces the congruence coefficient $c=2$, and the volume potential’s cubic form fixes the connection. | **Proposed Front 2 lead:** force an otherwise free coefficient in the pair-loss ledger. The deduction is specifically $\operatorname{tr}(TH+HT)=2\operatorname{tr}(TH)$ and $\operatorname{tr}G=1$. No analogous congruence operator $A(H)$ acts on seed extensions. The known loss coefficients must instead be counted from affine collision templates. **NO-LINK:** equal number-theoretic coefficients would be merely postulated. |
| B45 | L1→L6 | T | Spectral-band curvatures sum to zero because the complete projector sum is constant. | **Front 1 exclusion candidate:** identify the sum rule with $\sum_{a\ne b}(a-b)\equiv0\pmod v$ and use it to reject non-rulers. The identity holds for **every** marked set. On the invalid negative control $A=\{0,\ldots,15\}$ at $v=312,319,314$, it also holds, while only $30/240$ directed differences and $31/136$ unordered sums are distinct. The three genuine controls pass $240/240+136/136$. **REFUTED:** this scalar sum rule has no exclusion power; no curvature or projector transfer was established. |
| B50 | L5→L6 | V | Which factor terminates an SU(2) arc, rather than a size threshold, determines the knot class. | **Proposed Front 2 lead:** use wall location/endpoint data rather than raw loss size. The wall theorem already gives exact locations directly from $x+y\in A+A$; there are no Riley roots, reducible endpoints, or torsion factors. The B102 example independently confirms that a scalar ratio loses location data, but it does not transfer the knot classification mechanism. **NO-LINK:** useful wall-location practice does not inherit B50’s mathematics. |
| B53 | L5→L6 | C | Alexander and A-polynomial data are two limits/shadows of one coloured-Jones family. | **Proposed Front 2 lead:** derive $A+A$ and $A-A$ from a common refined Sidon invariant. They are trivially both computed from $A$, but no coloured parameter, Habiro sum, or classical limit is present. The complete census check $66,457$ rulers / $66,426$ difference classes / $31$ homometric pairs does not supply such a family. **NO-LINK:** C-grade analogy yields not even a new computational invariant. |
| B61 | L0→L6 | T | The Bohr radius is inversely proportional to mass when $\hbar,c,\alpha$ are fixed. | **Proposed Front 2 scaling law:** transfer inverse size/mass scaling to seed diameter and capacity/window. Sidon sets are instead invariant under nonzero integer affine transport of the seed and placements, while integer site counts in a fixed absolute window do not dilate. Direct obstruction support $F(A)\subseteq[-D,2D]$ scales with $+D$, not $1/D$. **NO-LINK:** there is no conserved dimensionless product corresponding to $a_0m$. |
| B63 | L6→L7 | H | Dimensionless rescaling has no power-law channel; the proposed remaining channel is logarithmic running. | **Front 2 growth candidate:** predict logarithmic rather than algebraic wall growth under padding. The proved fixed-seed law is $W_p=mp+B_A$ for $p\ge2D$, $m=|A+A|$. Exact direct enumeration for both hard seeds gives $W_{62},W_{63},W_{64}=575,596,617$ and $589,610,631$, respectively; every increment is $m=21$. **REFUTED (logarithmic-wall candidate):** the H-grade running analogy contradicts the exact integer law. It does not refute the physical rescaling statement. |
| B77 | L4→L6 | C | At the $60^\circ$ threshold, channel counting becomes a kissing-packing problem; exact extremal records move. | **Proposed Front 2 scope transfer:** replace the near-extremal threshold class by exact finite records. No kissing configuration encodes $W_p$, $k_s$, or $\operatorname{cap}$. Quantifier audit instead leaves the original requirement intact: one must still name $\eta,C,D_0,p(D)$ and whether the bound concerns average or maximum loss. **NO-LINK:** useful methodological warning, but no mathematical transfer; C-grade yields at most a computation lead and none was found. |
| B80 | L4→L6 | V | Under a uniform entanglement-level density, census depth and entropy give the same rate $dN/d\Lambda=(6/\pi^2)S$. | **Proposed Front 2 rate transfer:** predict the wall increment from an entropy. No occupation $\nu$, binary entropy $H(\nu)$, or Gaussian level density exists in the integer wall model. As a check of the only possible “two ledgers” reading, direct killed placements and old-sum diagonals both give increments $21$ on the hard controls at $p=62,63,64$. This verifies wall arithmetic, not B80’s coefficient. **NO-LINK:** no entropy formula or new asymptotic bound follows. |
| B97 | L7→L6 | T | The Cayley/Smith coordinate $\Gamma=(I'-I)/(I'+I)$ reversibly records a positive ratio; an anchor records scale. | **Front 2:** for outside legal $x<0<y>D$ and $a,b\in A$, put $P=a-x>0$, $Q=y-b>0$. Then $\Gamma=(P-Q)/(P+Q)=0\iff P=Q\iff x+y=a+b$. Direct full-joint Sidon enumeration agreed with this exact wall criterion on **8,576** placements over all 62 ambiguous rulers at $p=10,21,23$; denominators stayed positive and each killed placement had exactly one responsible old sum pair. **APPLIES — PROOF + COMPLETE finite tests**, with scope limited to one left/one right outside pairs; see §2.2. |
| B102 | L6→L5 | T | Ratios reconstruct a threshold ladder only with one absolute anchor; ratios alone retain shape, not scale. | **Front 2 normalized-loss information statement:** $r_p=W_p/(|L||R|)$ alone cannot determine raw loss, scale, or the killed map. At $D=19,p=21$, seeds $(0,1,4,11,17,19)$ and $(0,1,7,11,16,19)$ both have $r_p=5/6$, but $(|L|,|R|,W_p)=(2,3,5)$ and $(3,4,10)$, and their killed sets differ. Both also have $\max_s k_s=2$ and exact full capacity 2, so this is **not** a capacity-separation claim. **APPLIES — exact limitation/counterexample:** normalized loss is a valid functional to bound, but deriving raw or capacity conclusions requires an anchor such as $(p,|L|,|R|)$ and often location data; see §2.3. |
| B125 | L2→L6 | C | An imported form-space trace-log action starts with $3\beta R$, reproducing an Einstein coefficient after choosing $\beta$. | **Proposed Front 3 lead:** extract the capacity asymptotic coefficient from a trace-log expansion. No curvature operator on $\Lambda^0\oplus\Lambda^1\oplus\Lambda^2$, Planck scale, or analytic log branch is associated with the Sidon independence complex. Choosing $\beta$ to match a desired capacity coefficient would reverse the logic. **NO-LINK:** imported C-grade action supplies no Sidon computation. |
| B141 | L4→L6 | V | A gapped census has boundary-sized support, independent of infrared region size; a gap sets the correlation length. | **Front 2/3 singleton-band statement:** let $F(A)=\{b+c-a:a,b,c\in A\}\cup\{(a+b)/2:a,b\in A,\ a+b\text{ even}\}$. Direct sum algebra proves $F(A)\subseteq[-D,2D]$ and $U(A,W)=W\setminus F(A)$, hence $c_1=N-|W\cap F(A)|$: all one-mark obstruction support is in a band of $3D+1$ sites. The replay checked the band on all $66,457$ rulers and the direct formula at $p=10$ in **3,784,532** candidate tests; hard controls have $|F|=66$ and exact $c_1=9,28,214$ at $p=10,31,124$. **APPLIES — independent elementary PROOF + COMPLETE finite tests**, but only to singleton legality, not to pair/higher obstructions or capacity; see §2.1. |
| B142 | L6→L6 | T | The $-\log\det G$ Hessian metric has Christoffel data $C/2$ and explicit positive-cone geodesics. | **Proposed Front 1 search/exclusion lead:** geodesically optimize over seed space. Marks are finite integers modulo $v$, not points of the open positive matrix cone with $\det G>0$; rounding a geodesic would not preserve any proved distance-to-Sidon relation. No map from $G(t)$ to directed differences was found. **NO-LINK:** the closed form is mathematically unrelated to the exhausted discrete repairs. |
| B143 | L6→L3 | T | One vanishing Gram eigenvalue gives rates $\varepsilon^{-1}$ and $\varepsilon^{-1/2}$; two merge them at the divisor corner. | **Proposed Front 2 exponent transfer:** predict singularity classes or exponents of wall loss near near-extremal seeds. There is no continuous Gram eigenvalue $\varepsilon$ approaching zero, no congruence operator $C_0$, and no frame eigen-direction in the hypergraph. Exact integer wall growth at large $p$ is linear with slope $m$, not a $\varepsilon^{-1/2}$ divergence. **NO-LINK:** no identified parameter on which to run an exponent test. |
| B150 | L6→L7 | T | Trace-free Einstein equations plus matter conservation force $R+\kappa T$ to be an integration constant $4\Lambda$. | **Proposed Front 3 quantifier transfer:** identify $C_\varepsilon$ with a recovered integration constant. Bianchi conservation supplies no inequality involving seed extensions; the value $\Lambda$ is explicitly not predicted by the trace-free law. Likewise, merely naming $C_\varepsilon$ does not produce a bound uniform over $N$ and all $\lfloor\sqrt N\rfloor$-mark seeds. **NO-LINK:** only a generic reminder about constants, not a proof mechanism. |
| B184 | L2→L6 | T | Connection energy and its opposite split a fixed Frobenius budget; their difference is an indefinite signed trace form. | **Front 1 exclusion candidate:** use the fixed $16\cdot15=240$ ordered slots or the zero signed sum as a global ledger that rejects non-rulers. Both budgets exist for every 16-mark set before checking collisions. At each of $v=312,319,314$, the invalid set $\{0,\ldots,15\}$ has 240 raw ordered differences, 136 raw unordered sums, signed difference sum zero, but only 30 and 31 distinct values. **REFUTED:** raw budget/signed-trace data alone cannot exclude it; a graph transport operator with unitary edge blocks has not been constructed from the cyclic condition. |

## 2. The three verified transfers, with exact scope

### 2.1 B141 — finite one-mark obstruction band (APPLIES, not a capacity theorem)

For an $s$-mark normalized Sidon seed $A\subseteq[0,D]$ with $0,D\in A$, define $F(A)$ as above. For any integer $z\notin A$, a one-mark extension fails exactly through

$$
z+a=b+c\quad\Longleftrightarrow\quad z=b+c-a,
\qquad\text{or}\qquad 2z=a+b.
$$

Thus $A\cup\{z\}$ is Sidon iff $z\notin F(A)$; choosing $a=b=c=z$ also shows $A\subseteq F(A)$. The bounds $0\le a,b,c\le D$ give $-D\le b+c-a\le2D$, while all half-sums lie in $[0,D]$. Therefore

$$
F(A)\subseteq[-D,2D],\qquad |F(A)|\le \frac{s^2(s+1)}2+\frac{s(s+1)}2=\frac{s(s+1)^2}{2}.
$$

For every $N$-site integer window $W$,

$$
U(A,W)=W\setminus F(A),\qquad c_1(A,W)=N-|W\cap F(A)|.
$$

This is the precise and independently provable content behind the “boundary/correlation-length” reading. In the complete six-mark census, the observed maximum was $|F|=94$, below the general six-mark bound $147$. At symmetric padding $p\ge D$ it gives the exact affine formula $c_1=2p+D+1-|F|$.

**Scope fence:** $c_1$ counts only individually legal vertices. Pair edges and minimal triple/quadruple obstructions remain. In particular this card gives neither $\operatorname{cap}(A,W_N)\le C_\varepsilon N^\varepsilon$ nor a uniform bound on $W_p/(|L||R|)$. For $s=\Theta(\sqrt N)$, the crude $|F|=O(s^3)$ estimate is only $O(N^{3/2})$, so it must not be advertised as a sublinear complement bound.

### 2.2 B97 — exact Smith coordinate for the outside wall (APPLIES)

For individually legal outside placements $x<0$, $y>D$, only the collision $x+y=a+b$ can kill the joint extension. Given old witnesses $a,b$, set $P=a-x$, $Q=y-b$. Outside geometry gives $P,Q>0$, so division is legitimate and

$$
\frac{P-Q}{P+Q}=0
\iff P=Q
\iff a-x=y-b
\iff x+y=a+b.
$$

Consequently $\Gamma=0$ detects the wall exactly; its converse is not a separate obstruction. Retaining $(P,Q)$ or $(a,b)$ retains the responsible marks, whereas merely storing the zero scalar does not.

The replay used direct eight-mark unordered-sum tests independently of this equivalence. Over the 62 rulers in the 31 homometric pairs it checked:

| padding | individually legal placements checked | killed | survivors |
|---:|---:|---:|---:|
| 10 | 604 | 460 | 144 |
| 21 | 3,537 | 2,391 | 1,146 |
| 23 | 4,435 | 2,940 | 1,495 |
| **total** | **8,576** | **5,791** | **2,785** |

Every killed placement had exactly one responsible unordered old sum pair, doubles included. This is PROOF-grade local material from a T-grade mechanism, but it was already implicit in the outside-wall theorem and gives no loss asymptotic by itself.

### 2.3 B102 — normalized loss needs an anchor for raw/location conclusions (APPLIES as a limitation)

At $D=19$, $p=21$, define

$$
A=(0,1,4,11,17,19),\qquad B=(0,1,7,11,16,19).
$$

Exact direct enumeration gives

$$
(l_A,r_A,W_A)=(2,3,5),\qquad(l_B,r_B,W_B)=(3,4,10),
$$

so

$$
\frac{W_A}{l_Ar_A}=\frac56=\frac{W_B}{l_Br_B}.
$$

Nevertheless $W_A\ne W_B$, and their killed-placement maps differ. Explicitly,

$$
K_A=\{(-21,39),(-21,40),(-20,31),(-20,39),(-20,40)\},
$$

while $K_B$ consists of $(-21,33),(-21,39),(-21,40),(-20,36),(-20,39),(-20,40)$ and $(-13,y)$ for $y\in\{33,36,39,40\}$. Both examples happen to have $\max_s k_s=2$ and full capacity 2 in the same whole padded window; their exact full extension spectra are respectively $1+5z+2z^2$ and $1+7z+2z^2$.

This proves a narrow but useful statement: **a normalized-loss bound is its own legitimate Front 2 target, but the scalar $W/(lr)$ cannot be promoted into raw-loss, ruler-identification, or capacity information without additional anchored data.** The capacity equality is recorded expressly to prevent reading this as a “same ratio, different capacity” example.

## 3. Refuted B18 padding transfer and the remaining live test

The literal attempt to use $p$ as the B18 cutoff fails on exact capacities:

| padding $p$ | cap for $(0,2,7,18,22,31)$ | cap for $(0,2,15,20,24,31)$ |
|---:|---:|---:|
| 10 | 1 | 2 |
| 15 | 2 | 2 |
| 18 | 2 | 2 |
| 20 | 2 | 2 |
| 21 | 2 | 2 |
| 22 | 2 | 2 |
| 23 | 3 | 3 |
| 25 | 3 | 3 |

Each row is a COMPLETE enumeration of the full legal-extension complex, not merely a lower-bound witness. For example at $p=23$, the spectra are respectively $1+19z+29z^2+z^3$ and $1+19z+33z^2+2z^3$.

This does not exhaust all possible B18 formulations. The **smallest decisive remaining test** is to define, on just these two controls, a depth $t$ other than padding and a separated-demand quantity $D_t$ satisfying both (i) $D_t\ge e^{\delta t}$ for the proposed deficit $\delta$ and (ii) a capacity/certificate $C_0$ genuinely constant in $t$. If either fails, stop; if both hold, only then does the elementary inequality $\delta\le\log C_0/t$ become relevant. No such $D_t$ or $t$ is supplied by the Atlas card or current Sidon packet.

## 4. Smallest decisive tests suggested by the still-live mechanisms

These are proposed next tests, not completed claims.

| Card | Smallest test that could decide usefulness |
|---|---|
| B18 | On the two hard controls, construct a non-padding depth $t$ and verify exponential separated demand plus $t$-flat capacity as in §3. Failure of either hypothesis terminates this route immediately. |
| B77 | Before any larger census, fix $\eta,C,D_0$, a window law such as $p(D)=D$ (only an example), and one functional ($W/(lr)$ or $\max_s k_s$). Enumerate the smallest allowed near-extremal class and test that exact statement; do not substitute best-known exact $h(D)$ records. |
| B80 | If an entropy rate is still proposed, define an integer-seed level density and independently derive a predicted value of $W_{p+1}-W_p$. It must reproduce the already known exact slope $m=|A+A|$ on the hard controls before any asymptotic calculation. |
| B97 | For fixed $\eta,C$ and a named $p(D)$, compute the full exact diagonal spectrum $\{k_s:s\in A+A\}$ on the smallest near-extremal census. Test the desired bound on $\max_s k_s$ directly; Smith coordinates detect collisions but do not themselves reduce their multiplicity. |
| B102 | Retain $(D,p,l,r,(k_s)_s)$ alongside $W/(lr)$. On the displayed $5/6$ collision, verify that any proposed conversion to raw loss uses $lr$ and $p$ and that any claimed seed separation uses locations, not the normalized scalar. |
| B141 | Move one step beyond singleton legality on a small near-extremal sample: enumerate all pair and higher minimal obstructions and test whether the finite $F(A)$ band yields any additional uniform bound after those edges are included. A successful $c_1$ formula alone is not evidence for this stronger step. |

B45, B63, and B184 have produced witnessed negative controls rather than live tests: their literal exclusion/growth candidates already failed. All other NO-LINK rows first need a mathematical dictionary; running more controls without one would not be a decisive test.

## 5. Standalone replay and integrity

`replay_l6.py` uses only the Python standard library and no input files. Run from this directory:

```bash
python3 replay_l6.py --json replay_l6_results.json > replay_l6.out
sha256sum -c SHA256SUMS
```

The successful full run took about 8 seconds here and established:

- all three cyclic controls at $240/240$ directed differences and $136/136$ unordered sums including doubles, plus invalid negative controls for the automatic invariants;
- COMPLETE enumeration of $66,457$ normalized rulers, $66,426$ positive-difference classes and 31 homometric pairs for $15\le D\le40$;
- B141 band checks on every ruler and the exact singleton formula in $3,784,532$ direct candidate tests at padding 10;
- B97 direct joint tests on all 8,576 individually legal outside placements described above;
- the B102 exact ratio/scale/location witness and both full capacities;
- every B18 capacity row; and
- exact large-padding wall rows $575,596,617$ and $589,610,631$ with increments 21.

The machine-readable output is `replay_l6_results.json`; `l6_cards.txt` contains the full extracted text of all 22 assigned cards used for this audit. The checksum file covers the script, text output, and JSON results.

**Bottom line.** L6 yields three rigorous but bounded connections: the singleton obstruction band (B141), the exact Smith wall coordinate (B97), and an anchor/no-reconstruction limitation for normalized wall loss (B102). The naive B18, B45, B63, and B184 transfers fail explicit tests. None of these results closes one of the six moduli, bounds normalized near-extremal wall loss uniformly, or advances the $h(N)$ coefficient/prize estimate.
