# E-COUPLE prior-art and source audit (m5)

Query date: 2026-11-27. This direction checks publication status and source scope; it does not derive or certify a new one-charge inequality.

Status labels: **SOURCE-VERIFIED** means the cited statement and quantifiers were checked in the named primary record or full text, not independently reproved; **COMPUTATION—COMPLETE** means an exact run exhausted its explicitly stated finite scope; **UNKNOWN** marks an unresolved question. No statement below is a GUESS.

## Outcome and kill conditions

- **Broad novelty is killed (SOURCE-VERIFIED).** Joint inequalities over several smoothing scales/windows, with LP or exact finite-cover coupling, are published. In particular Hou–Zhao use a genuinely vector-valued joint cover and reach $0.94349\,N^{1/4}$; Carter–Hunter–O’Bryant previously used several windows and an LP. Thus “the first coupled multi-scale Sidon inequality” is not a defensible claim.
- **Exact narrow novelty is UNKNOWN.** In the sources and searches below I did not find the audit's precise location-labelled index-gap rule in which every physical missing distance is charged at most once across all scale blocks. This is not evidence of absence. Make no priority claim for that precise rule without a fuller search and a formal comparison with the works below.
- **The “also Cantor–Mills” attribution is killed for Zbl 0201.33802.** The publisher's abstract shows that paper is about intersection-cardinality determination/coin weighing, not Lindström's ruler inequality.
- **Coefficient comparison must not be confused with a new theorem.** COT and Hou–Zhao already go below both $0.965925826\ldots$ and the explicit all-$k$ COT number $0.945$, by other methods. None of these results improves the $k^{3/2}$ diameter / $N^{1/4}$ cardinality error exponent.

## 1. Classical and improved diameter bounds

### Lindström: one index-gap scale (SOURCE-VERIFIED)

Bernt Lindström, *An inequality for $B_2$-sequences*, J. Combinatorial Theory 6 (1969), 211–212. **Zbl 0172.01403**, zbMATH id 3273894, doi:10.1016/S0021-9800(69)80124-9. The zbMATH review states the theorem exactly as
$$F_2(n)<n^{1/2}+n^{1/4}+1.$$
Balogh–Füredi–Roy reproduce the proof: for one $\ell$, sum the differences of order at most $\ell$, use distinctness for a triangular lower bound, and telescoping for the upper bound. This is the single-scale ancestor of the audit's $M_t,S_t$ argument.

### Balogh–Füredi–Roy: one-scale slack plus a separate method (SOURCE-VERIFIED)

J. Balogh, Z. Füredi, S. Roy, *An upper bound on the size of Sidon sets*, Amer. Math. Monthly 130(5) (2023), 437–445. **Zbl 1520.11034**, doi:10.1080/00029890.2023.2176667, arXiv:2103.15850v2. For sufficiently large $n$ they prove at most $\sqrt n+0.998\,n^{1/4}$ elements. Section 2.1 names Lindström's packing slack $C(A,\ell)$; Section 4 combines that with the Ruzsa/Johnson route. It is not an all-scales one-charge theorem.

### O’Bryant: missing-small-distance identity and de-duplication (SOURCE-VERIFIED)

K. O’Bryant, *On the size of finite Sidon sets*, Ukr. Math. J. 76(8) (2025), 1352–1368; Ukr. Mat. Zh. 76(8) (2024), 1192–1206. **Zbl 1571.11023**, doi:10.1007/s11253-024-02392-x, arXiv:2207.07800. Theorem 4 gives, for every finite Sidon $\mathcal A$ and positive integer $T$, an exact diameter identity containing
$$S(\mathcal A,T)=\sum_{\substack{1\le r<T\\r\notin\mathcal A-\mathcal A}}(T-r)$$
and a window-count variance $V(\mathcal A,T)$. The subsequent proof uses several subsets and explicitly counts differences “that haven’t been counted already.” This is relevant prior art for missing-distance ledgers and de-duplication, though not the audit's index-gap block LP. The paper states, for sufficiently large $n$, $R_2(n)<\sqrt n+0.99703\,n^{1/4}$.

### Carter–Hunter–O’Bryant: multi-window LP (SOURCE-VERIFIED)

D. Carter, Z. Hunter, K. O’Bryant, *The diameter of finite Sidon sets*, Acta Math. Hungar. 175(1) (2025), 108–126. **Zbl 1574.11059**, doi:10.1007/s10474-024-01499-8, arXiv:2310.20032. The reviewed result is
$$\operatorname{diam}(\mathcal A)\ge k^2-1.96365\,k^{3/2}-O(k),$$
equivalently at most $\sqrt n+0.98183\,n^{1/4}+O(1)$ elements. The human-verifiable variant has diameter deficit $1.99058\,k^{3/2}$. Section 2 introduces a second window $T'<T$. Sections 3.1–3.2 use four windows and linear programming, and explicitly say more windows can be employed. This is a published multi-scale coupled argument, but it couples Erdős–Turán window identities, not the audit's $P_t,E_u$ blocks.

### Hou–Zhao: genuinely joint finite covering (SOURCE-VERIFIED; closest analogue)

J. Hou, H. Zhao, *An Improved Upper Bound for Finite Sidon Sets via Vector-Valued Smoothing*, arXiv:2607.01169v3 (1 July 2026; v3 4 September 2026), zbMATH id 903092490. Theorem 1.2 proves
$$F(N)\le \sqrt N+\gamma_0N^{1/4}+O(1),\qquad \gamma_0=0.94349\ldots<0.9435.$$
For symmetric probability kernels $p^{(r)}$, mixing weights $\lambda_r\ge0$ summing to one, and boundary vectors $w^{(r)}$, their displayed finite covering inequalities (2) are
$$\sum_r\lambda_r\sum_{i=0}^{m-1}p_i^{(r)}w_{q+i}^{(r)}\ge1
\qquad(0\le q\le Lm).$$
Only the weighted combination need be feasible. Their exact eight-pair rational certificate has every pair violating at least one scalar covering inequality. Proposition 2.2 proves that averaging pairs which are each scalar-feasible cannot improve the best constituent: $\sqrt{ab}\ge\min_{r:\lambda_r>0}\sqrt{a_rb_r}$. The source attributes the gain to complementary boundary deficits. This kills broad novelty for joint multi-scale covers, but no identification with the location-labelled index-gap one-charge LP has been proved here.

### Carter–O’Bryant–Tao: exact COT quantifiers (SOURCE-VERIFIED)

D. Carter, K. O’Bryant, T. Tao, *On the diameter and distribution of Sidon sets*, arXiv:2610.36207v1 (26 October 2026), zbMATH id 903228754. Corollary 1.1 states, for a Sidon set with $k\ge2$ elements,
$$\operatorname{diam}(\mathcal A)\ge k^2\left(\frac1{1+0.945/\sqrt k}-\frac{0.945}{\sqrt k}\right)-1
\ge k^2-1.89\,k^{3/2}.$$
For $\mathcal A\subseteq[1,N]$, it gives
$$|\mathcal A|\le\sqrt N+0.945\,N^{1/4}+0.447.$$
Corollary 1.2 states, for $k\ge483$,
$$\operatorname{diam}(\mathcal A)\ge k^2-1.88607\,k^{3/2},
\qquad |\mathcal A|\le\sqrt N+0.94304\,N^{1/4}+0.44466.$$
These are preprint statements checked in the primary HTML, not results reproved in this direction. COT uses random-function/WT-triple smoothing, a different method from the index-gap charging family. The text also cites Hou–Zhao's $0.9435$ announcement. Among the checked sources, COT's $0.94304$ is the smaller large-$k$ coefficient; no exhaustive “current world record” assertion is made.

## 2. Cantor–Mills correction

D. G. Cantor and W. H. Mills, *Determination of a subset from certain combinatorial properties*, Canad. J. Math. 18 (1966), 42–48. **Zbl 0201.33802**, doi:10.4153/CJM-1966-007-2. Cambridge's abstract defines a determining collection by the cardinalities $|S_i\cap T|$ and describes the problem as coin weighing. It does not state or prove Lindström's Sidon diameter bound. Therefore this exact bibliographic item must not be cited as “also Cantor–Mills” for the single-scale argument. If another Cantor–Mills item was intended, it needs a separate citation.

## 3. Bekir–Golomb / collision-free turnpike uniqueness

A. Bekir and S. W. Golomb, *There are no further counterexamples to S. Piccard's theorem*, IEEE Trans. Inf. Theory 53(8) (2007), 2864–2867. **Zbl 1329.05032**, doi:10.1109/TIT.2007.899468. The zbMATH summary records Bloom's six-mark counterexample and says Bekir–Golomb use the polynomial method to prove that no additional counterexamples are possible. Bloom's paper is **Zbl 0366.05010**, doi:10.1016/0097-3165(77)90013-9.

For exact theorem scope, Ranieri et al., arXiv:1308.3058v2, Theorem 1, explicitly quoting Bekir–Golomb, states: if finite point sets $X,Y$ have difference sets with no repeated elements, the turnpike solution is unique except for a single infinite parametric family with six elements. After suitable ordering, that family is
$$X=\{0,p_1,p_2-2p_1,2p_2-2p_1,2p_2,3p_2-p_1\},$$
$$Y=\{0,p_1,2p_1+p_2,p_1+2p_2,2p_2-p_1,3p_2-p_1\}.$$
The classic pair is $p_1=1,p_2=6$. Consequently collision-free turnpike reconstruction is unique when $N\ne6$, and in particular every integer Sidon ruler with at least seven marks is determined by its full difference set up to the usual translation/reflection conventions. The six-mark homometric controls therefore test lost location information; they do not contradict this classification.

**Access qualification.** OpenAlex and Semantic Scholar mark the IEEE paper closed, and the publisher PDF returned HTTP 418. I did not read the original PDF line by line. The article metadata/scope is source-verified through zbMATH; the displayed exceptional family and $N\ne6$ formulation are verified through Ranieri et al.'s later theorem quoting it, not falsely claimed as direct IEEE full-text verification.

## 4. Database checks and their limits

- Erdős Problems skill, #30 (<https://www.erdosproblems.com/30>): open as understood by human readers, updated 2025-08-31, prize $1000; statement $h(N)=\sqrt N+O_\epsilon(N^\epsilon)$ for every $\epsilon>0$. Its remarks still stop at CHO's $0.98183$ and are therefore not an up-to-date coefficient source after the July/October 2026 preprints.
- OEIS skill: A003022 is the shortest Golomb-ruler length (offset 2,2; terms through 28 marks shown), and A143824 is the maximum Sidon-subset size in $\{1,\ldots,n\}$. These identify the finite objects; their comments are not used as current asymptotic citations.
- ZbMATH queries included `au:Lindstrom py:1969` (8 records, the target shown in full), `au:Cantor au:Mills` (1), `ti:diameter ti:Sidon` (4), `ti:Sidon ab:smoothing` (1: Hou–Zhao), `ti:Piccard` (17; Bekir–Golomb and Bloom shown), and targeted title/author searches above. A broad `ti:Sidon` search returned 361 records; only the first 100 were scanned, so it is not an exhaustive census.
- Keyword misses `ti:Sidon ab:scale` and `ti:Sidon ab:missing` returned no records; web phrase searches did not locate “Sidon one-charge.” Per database semantics, a no-result is not evidence that no paper exists.

## 5. Mandatory packet replay (COMPUTATION, COMPLETE for the stated finite scopes)

All scripts use integer, rational, or symbolic exact arithmetic.

1. `audit_replay.py` reproduces diameter lower-bound ceilings $57{,}909$ at $(k,U)=(256,24)$, $16{,}274{,}370$ at $(4096,99)$, and $98{,}075{,}287$ at $(10000,154)$.
2. `continuum_replay.py` proves symbolically
   $$C(p)^2=\frac{(p+2)(2p+3)}{2(p+1)(p+3)},\qquad C(\sqrt3)^2=\frac{2+\sqrt3}{4},$$
   so $C=\sqrt{2+\sqrt3}/2=0.9659258262890683\ldots$. It also checks the rational profile values $15/16,14/15,2716/2911$.
3. `capacity_replay.py` completely enumerates the stated six-mark band: $66{,}457$ normalized rulers, $66{,}426$ spectra, and 31 ambiguous families, all of size two. In $[-10,41]$, both hard seeds have nine legal singleton additions. $A=\{0,2,7,18,22,31\}$ has $c_2=0$; $B=\{0,2,15,20,24,31\}$ has $c_2=1$ with unique witness $\{-6,34\}$. Full output is `capacity_replay.out`.
4. `homometric_replay.py` independently finds 31 pairs and separates 31/31 by the integer width profile; at width 5 the classic pair gives charges 14 and 4.
5. `dense_replay.py` reproduces the size/check table $(6,18),(10,180),(12,360),(16,1008),(18,1512),(22,2970),(30,8190),(42,23940)$, total $38{,}178$, and 21 checks for the diameter-205 interval transport of the 314 cyclic witness.
6. `weighted_replay.py` passes 12 weighted finite certificates and three exact profile coefficients.

These are complete finite replays, not a proof of asymptotic sharpness or of any one-charge statement.

## 6. Consequence for the expedition

The defensible literature framing is: **the precise location-labelled one-charge LP may be a new formulation (UNKNOWN), but coupled multi-scale Sidon inequalities and joint finite covers are not new.** Any improvement must be stated strictly relative to the audit's own $P_t,E_u$ charging family. It cannot be advertised as the first route past $0.965926$, since Hou–Zhao and COT already prove smaller coefficients by other methods, and it cannot address the Erdős #30 exponent unless it proves a separate $o(k^{3/2})$ diameter-deficit estimate.
