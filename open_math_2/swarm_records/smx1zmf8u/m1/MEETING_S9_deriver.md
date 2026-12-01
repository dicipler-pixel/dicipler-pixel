# S9 — deriver report (m1)

**Outcome: NO-GO for a certified gain in the frozen common-boundary, pair-channel relaxation.** The exact two-kernel expansion is valid, but its envelope cannot improve the better fixed constituent with the same boundary. Under the explicit, asymptotically automatic majority-pair condition in Section 4, a quota-respecting adversarial allocation also saturates the S8 incident budget while retaining at least the fixed-kernel energy bound. No adaptive parameter optimization was run after this obstruction.

This is not a claim that every conceivable mark-dependent smoothing method is impossible. It applies to two equal-support symmetric kernels, a common boundary weight, and the stated Sidon/incident/pair-count relaxation. Stronger vertex-consistent geometry remains explicitly open.

## 1. Exact fixed-kernel baseline [PROOF + exact COMPUTATION]

Use Hou–Zhao's normalization with integers $m,L\ge1$, $n=Lm$, $h\ge1$, and $H=mh$. A symmetric probability vector $p$ gives

$$K_{ih+j}=p_i/h\qquad(0\le i<m,\ 0\le j<h),$$

with all other entries zero. Its boundary vector satisfies $w_j=1$ for $j\ge n$ and

$$\sum_{0\le i<m}p_iw_{q+i}\ge1\qquad(0\le q\le n). \tag{1}$$

Define

$$a=m\sum_{i=0}^{m-1}p_i^2,\qquad
 b=1+2\left(\frac1m\sum_{j=0}^{n-1}w_j^2-L\right). \tag{2}$$

For a Sidon set $A\subset[0,N-1]$, $k=|A|$, $\Delta(A)=\{a-b:a,b\in A,\ a>b\}$, and $C(d)=\sum_xK_xK_{x+d}$,

$$\|1_A*K\|_2^2=kC(0)+2\sum_{d\in\Delta(A)}C(d)
 \le kC(0)+2\sum_{d\ge1}C(d)=1+(k-1)a/H. \tag{3}$$

Thus $\delta=0$ is kept separate and $C(0)=a/H$. If $N\ge2LH$, the paper's left/right weight $Q$ has **exactly**

$$\|Q\|_2^2=N+H-1-2LH+2h\sum_{j=0}^{n-1}(w_j^2-1)
=N+bH-1. \tag{4}$$

Consequently $k^2\le(N+bH-1)(1+a(k-1)/H)$, including the $-1$ and both endpoint regions. Hou–Zhao's scale choice then gives coefficient $\sqrt{ab}$, with the same $O(1)$ error control as their Theorem 2.1.

### Explicit certified scalar pair

The certificate uses $m=32$, $L=4$, $h=1$ and the exact first kernel $p^{(1)}$ in the paper's eight-pair ancillary file (source SHA-256 `957a5afadd849ac4f97c2b71252abb5c796c2db3c91a608ab35097e3c49292a8`). Its half-vector is embedded in `S9_certificate.json`; normalization, symmetry, and nonnegativity are checked exactly. A rational starting boundary is additively repaired by the paper's Lemma 3.2 until all 129 scalar covering inequalities hold. The numerical starting vector has no evidentiary role, and no optimality is claimed.

The exact values are

$$a_G=\frac{6209423875823964593033}{3906250000000000000000},$$

$$\eta_{\rm single}=\frac{2857165543}{11853824162500000000000},$$

$$b_{\rm single}=
\frac{317271485426668608551301599802972072664671893}{562052589101875305625000000000000000000000000}.$$

The baseline coefficient is exactly $C_0=\sqrt{P_0/Q_0}$, where

$$P_0=1970073136726491090022041706552199690346346238272656255192218721469,$$

$$Q_0=2195517926179200412597656250000000000000000000000000000000000000000.$$

Exact comparisons give $C_0^2>(9435/10000)^2$ and $C_0^2>8/9$. In particular, no sub-$2\sqrt2/3$ margin is asserted. The paper's exploratory scalar-table entry is not treated as an exact constant.

**Source-weight failure preserved.** The paper's actual joint $W^{(1)}$ is not scalar-feasible: exactly 68 rows fail, with least slack

$$-\frac{6056383932103238053}{125000000000000000000}.$$

Using its exact minimum common repair gives the valid but weak value

$$C^2=\frac{19861214400107486797647563904023508508097797860822022968103697}{7629394531250000000000000000000000000000000000000000000000000}.$$

It is therefore not silently substituted for $C_0$.

### Stronger independently replayed ordinary baseline (m2)

The hostile reviewer independently certified the original $R=1$ optimizer kernel, normalizing the published `ORIGINAL_HALF` decimal strings as exact rationals and exactly repairing its rounded boundary. This is a different, stronger scalar baseline, not an optimality claim. Its exact coefficient squared is

$$\gamma_R^2=\frac{874213589878367485598965373916205864865356408485826734447}{976562500000000000000000000000000000000000000000000000000}.$$

My reciprocal replay of m2's `exact_baseline.py` verified every covering row and

$$\frac{236536825361751}{250000000000000}\le\gamma_R<
\frac{189229460289401}{200000000000000}.$$

Exact cross-comparison gives $\gamma_R^2<C_0^2$ and $\gamma_R^2<a_Lb$ for the common-boundary comparator below. The adaptive conclusion is therefore also worse than this stronger ordinary baseline.

## 2. S8 labels and the exact two-kernel energy [PROOF]

The primary hard label is frozen: $rad=\max(1,\lfloor D/k\rfloor)$; a mark is **ground** if $L(a)+Rt(a)\ge2$ and **light** otherwise. The standard assignment gives ground marks $K_G$ and light marks $K_L$. The opposite assignment swaps only the kernels. A separately predeclared signed variant gives positive $Rt-L$ marks $K_G$, zero/negative marks $K_L$, and also tests the swap. There is no soft mixing or search parameter.

Both kernels are unit-mass, nonnegative, supported in $[0,H-1]$, and symmetric about $(H-1)/2$. Define, with signed $d$ retained,

$$C_{st}(d)=\sum_xK_s(x)K_t(x+d),\qquad s,t\in\{G,L\}. \tag{5}$$

For ordered marks $a>b$, let $\delta=a-b$ and $n_{st}(\delta)$ count those whose high mark has label $s$ and low mark label $t$. If $g,\ell$ are the numbers assigned $G,L$, then the **complete exact expansion** is

$$\mathcal E:=\left\|\sum_{a\in A}K_{\operatorname{lab}(a)}(\cdot-a)\right\|_2^2
=gc_G+\ell c_L+2\sum_{\delta\ge1}\sum_{s,t}n_{st}(\delta)C_{st}(\delta), \tag{6}$$

where $c_s=C_{ss}(0)=a_s/H$. There is no $C_{GL}(0)$ diagonal. For each unordered pair, both ordered terms contribute $C_{st}(\delta)$, producing exactly the factor 2. At every nonzero separation,

$$\sum_{s,t}n_{st}(\delta)\le1. \tag{7}$$

The hard labels also imply the global pair quotas

$$\sum_\delta n_{GG}(\delta)=\binom g2,\qquad
\sum_\delta n_{LL}(\delta)=\binom\ell2,\qquad
\sum_\delta(n_{GL}+n_{LG})=g\ell. \tag{8}$$

These quotas include pairs with $\delta\ge H$, whose correlations are all zero.

**Symmetry lemma.** Reflection $x\mapsto H-1-x-d$ in (5) proves

$$C_{GL}(d)=C_{LG}(d),\qquad C_{st}(-d)=C_{st}(d). \tag{9}$$

Hence $GL$ and $LG$ are not different orientation advantages for these kernels; changing to the signed-imbalance labels can only change their pair counts. Every channel has full signed mass one. In particular,

$$2\sum_{\delta\ge1}C_{ss}(\delta)=1-c_s. \tag{10}$$

The verifier independently computes $\mathcal E$ by direct convolution and by (6), for all 12 rulers and all four assignments, using exact rational arithmetic.

## 3. Lower and upper bounds for the same energy [PROOF]

With $u=\sum_aK_{\operatorname{lab}(a)}(\cdot-a)$, its mass is $k$ and its support has $N+H-1$ points. Thus always

$$\frac{k^2}{N+H-1}\le\mathcal E. \tag{11}$$

If a common $Q$ satisfies (1) separately for each $p_G,p_L$ and $N\ge2LH$, then summing the two label-specific covering inequalities gives $k\le\langle Q,u\rangle$, so the sharper lower bound with every boundary term is

$$\frac{k^2}{N+H-1-2LH+2h\sum_{j}(w_j^2-1)}
=\frac{k^2}{N+bH-1}\le\mathcal E. \tag{12}$$

The common boundary in the replay has

$$b=\frac{29925522774372581823051728296286530612896637053}{30211858380796035449284000000000000000000000000},$$

and the better fixed constituent has

$$a_L=\frac{1963049595391280894177}{1953125000000000000000},$$

$$a_Lb=\frac{58745285374104658436716738531951090962298091630568923529174070140381}{59007535899992256736882812500000000000000000000000000000000000000000}.$$

These are feasible fixed comparators, not claims of optimal boundary design.

For the upper side, set $M(\delta)=\max_{s,t}C_{st}(\delta)$. Equations (6)–(7) give

$$\mathcal E\le U_{\rm env}:=gc_G+\ell c_L+2\sum_{\delta=1}^{H-1}M(\delta). \tag{13}$$

Put $c_*=\min(c_G,c_L)$, $c_{\max}=\max(c_G,c_L)$, $a_*=Hc_*$, and $a_{\max}=Hc_{\max}$; let $n_{\rm high}$ be the number of marks using the larger-$c_s$ kernel. Since the envelope dominates either full self-correlation,

$$U_{\rm env}\ge B_{\rm fix}+n_{\rm high}(c_{\max}-c_*),
\qquad B_{\rm fix}=1+(k-1)c_*. \tag{14}$$

Equivalently, the full-envelope parameter $A_{\rm env}=H(U_{\rm env}-1)/(k-1)$ satisfies $A_{\rm env}\ge a_*+n_{\rm high}(a_{\max}-a_*)/(k-1)$. The quota-respecting argument in Section 4 separately covers tighter relaxations that may lie below $U_{\rm env}$. The frozen positive-$\delta$ envelope trap should therefore be written $2\sum M\ge1-c_s$, not $\sum_{\delta>0}M\ge1$; the latter fails for delta kernels, while the signed sum including zero does have mass at least one.

## 4. S8 coupling content and the adversarial allocation [PROOF]

The proved incident identity is

$$\sum_aRt(a)=\sum_aL(a)=S:=\#\{d\in\Delta(A):d\le rad\}\le rad. \tag{15}$$

Exact replay finds $S=rad$ on all 24 staged ruler/radius rows. More generally, as an $n$-only inequality it is literally $\sum_{\delta\le rad}\sum_{s,t}n_{st}(\delta)\le rad$, already obtained by summing (7) over the short distances; it adds no feasible-set cut without additional vertex/degree relations. In the full-distance envelope allocation every $1\le d\le rad$ has one pair, so (15) holds with equality. The S8 union budget is valid for its disjoint ordered neighborhoods, but it is not converted here into a claim about $n_{st}$ beyond (7)–(8).

The obstruction below also respects the global hard-label quotas (8).

### Quota-respecting dual obstruction — POST-HOC addition after the finite replay

Let $r=\max(g,\ell)$, let $s$ be the majority label and $t$ the minority label, and put $q=k-r$. Assume

$$\binom r2\ge H-1,\qquad rad\le H-1. \tag{16}$$

Allocate one $ss$ pair to every $1\le\delta\le H-1$. Allocate the remaining same-majority pairs and every minority-involving pair to distinct $\delta\ge H$. All of those remaining correlations vanish. There are enough slots because a Sidon ruler has $D\ge\binom k2$ and (16) holds. If oriented cross totals are prescribed, split the zero-correlation cross pairs between $GL,LG$ accordingly.

This allocation obeys (7), all of (8), and has $rad$ short slots, hence saturates (15). Its exact value is

$$\begin{aligned}
V&=gc_G+\ell c_L+2\sum_{\delta=1}^{H-1}C_{ss}(\delta)
 =1+(r-1)c_s+qc_t\\
 &=B_{\rm fix}+(r-1)(c_s-c_*)+q(c_t-c_*)
 \ge B_{\rm fix}. \tag{17}
\end{aligned}$$

Therefore the maximum $\mathscr U$ of the certified pair-channel relaxation satisfies $\mathscr U\ge V\ge B_{\rm fix}$. Converting it to $A=H(\mathscr U-1)/(k-1)$ gives $A\ge a_*$, with an additional nonnegative label penalty shown in (17). A common $Q$ is feasible for the $a_*$ kernel alone, so

$$\sqrt{Ab}\ge\sqrt{a_*b}. \tag{18}$$

This is the adversarial allocation required by the stop rule: the proposed gain vanishes without relying on pointwise-envelope looseness. It rules out a label-driven advantage over the two kernels' own fixed comparator; discovering a better fixed kernel would change that comparator independently of adaptivity. For the certified $P^{(1)},P^{(7)}$ pair, m2's stronger scalar baseline also dominates the adaptive common-$Q$ comparators exactly.

For asymptotic scope, the exact conditions (16) are what matter. In any regime with $\binom r2/H\to\infty$ and $rad/H\to0$, they are eventual. Near the Sidon scale $k\asymp N^{1/2}$ and $H\asymp N^{3/4}$, one has $r\ge k/2$ and $rad\asymp N/k$, so both hold. If instead $\binom r2=O(H)$ at this scale, then $k=O(N^{3/8})$, and the second-order upper-bound question is vacuous in that complementary range.

## 5. Exact computational replay and scope grades

- **PROOF:** Equations (1)–(18), including both ordered orders, $\delta=0$, tail weights, both endpoint regions, and the $-1$ in (4).
- **COMPUTATION:** `S9_rational_verifier.py` uses only integers and `fractions.Fraction`; `S9_replay.json` records the exact rational outputs. All 48 direct/expanded ruler-variant energies agree, all mass and symmetry checks pass, and the lower bounds and envelope hold.
- **COMPUTATION:** The quota-respecting construction is instantiated and re-costed on 10 of the 48 small $H=32$ variants; the other 38 are explicitly reported as outside (16), not silently counted. The asymptotic proof uses (16), not those finite counts.
- **GUESS (not used):** the paper's exploratory $R=1$ decimal table entry as a standalone exact constant; it enters only through m2's separately checked exact-rational repair above.
- **OPEN:** a stronger vertex-consistent crowding/separation coupling, a label-dependent boundary argument for the same total norm, or a genuinely realizable ruler allocation beating (18).
- **POST-HOC:** the adversary in Section 4 was added after seeing the finite replay; no kernel, width, or label rule was changed as a result.

The all-one boundary positive control passes with $a=b=1$. The deliberate false certificate obtained by replacing the common repair $\eta$ by $\eta-1$ is rejected with negative covering slack. Two replay implementation failures were also preserved in development: indexing $C[d]$ at $d=H$ caused a `KeyError`, and initially summing pair quotas only for $d<H$ caused `global hard-label pair quotas failed`; the final verifier handles zero correlations and all-pair quotas correctly.

**Verdict on the frozen question:** no improvement over the ordinary fixed-kernel baseline is certified; the analytic gain is zero under the stated relaxation. Consequently no exact rational adaptive optimization is justified or run. This gives no new mechanism toward $D\ge k^2-O(k^{3/2-\eta})$, $\eta>0$; it is an obstruction to this upper-bound derivation, not a theorem about ruler constructions.

## 6. Replay

From this directory:

```bash
python3 S9_rational_verifier.py --output S9_replay.json
sha256sum -c SHA256SUMS
```

Files: `MEETING_S9_deriver.md`, `S9_rational_verifier.py`, `S9_certificate.json`, `S9_replay.json`, and `SHA256SUMS`. The original ancillary source is retained as `houzhao_certificate_source.py` with the published hash. Reciprocal checks are preserved in `m2_baseline_replay.out`, `m2_review_replay.out`, `s9_staged_audit.csv`, and `hz_source_replay.out`.

## 7. Named cross-review — COMPLETE

**m2 reviewing m1: PASS.** m2 independently regenerated `S9_replay.json` byte-for-byte (SHA-256 `2789688baf70c85e2d82959675aa44d77f3c86ddede486080aec7b930b11a1d6`) and separately reconstructed both kernels and boundary repairs, all 48 finite rows, the source-W1 failure, and all 10 finite adversary instances. Its review is stored at `.ultramath/smx1zmf8u/m2/S9_crossreview_deriver.md`; it requires no computational or algebraic correction and repeats the scope reservations stated here.

**m1 reviewing m2: PASS with scope reservation.** I ran `python3 ../m2/exact_baseline.py` and `python3 ../m2/s9_review_verify.py` from this directory. Both exited successfully; exact transcripts are `m2_baseline_replay.out` and `m2_review_replay.out`. Its mixed-order false certificate and boundary false certificate both reject, its 24 incident rows and 1,180 union cases replay, and its sharper labelled-edge adversary is explicitly constructed and scored on all 72 applicable test variants.

I independently checked the sharper adversary's algebra. If $t$ is the majority label, $k_t,k_u$ are the two label counts, and all positive distances supporting $C_{tt}$ are used, it gives

$$\mathcal E_{\rm adv}\ge gc_G+\ell c_L+1-c_t
=B_{\rm fix}+(k_t-1)(c_t-c_*)+k_u(c_u-c_*)\ge B_{\rm fix}.$$

It genuinely fixes every ordered labelled mark pair and relaxes only its distance, thereby preserving all channel totals. This strengthens, and does not contradict, the allocation in Section 4. The reservation is essential: these assignments satisfy the certified edge/distance relaxation, but are not asserted to be realizable as positions of an actual Sidon ruler. The review reports are `.ultramath/smx1zmf8u/m2/MEETING_S9_reviewer.md` and `.ultramath/smx1zmf8u/m2/S9_no-go_or_certificate.md`.

The published Hou–Zhao ancillary verifier was also rerun here and matched its source hash and exact constants; the transcript is `hz_source_replay.out`.

NEEDS: The coordinator should require a new position–label–separation lemma before treating any future adaptive proposal as reopened.
FOR THE OWNER: Both named workers find no certified gain and recommend stopping adaptive optimization on this common-boundary S8 route.
