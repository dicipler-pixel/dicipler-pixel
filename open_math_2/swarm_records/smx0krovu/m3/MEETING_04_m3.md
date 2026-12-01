# MEETING 04 — m3, Front 1: bridge audit

## Outcome

The computed integers separate into three classes.

1. **Finite ruler values:** exact optima and exclusion certificates give exact finite statements about $h(N)$ when smaller-diameter coverage and a feasible ruler are both present. They do not give an asymptotic coefficient.
2. **One proved lower-side map:** a cyclic Sidon set in $\mathbb Z_N$, on representatives $0,\ldots,N-1$, is already an integer Sidon set, so $h(N)\ge C(N)$. The often-quoted $-2$ coefficient requires the additional universal statement $\delta(v)\le2$; the artifacts certify finite ranges and further witnesses, not that universal statement.
3. **No new prize-side coefficient:** price margins, fixed-cell exclusion scores, Q/correlation data, and computed $\alpha_3$ values do not have the required all-$k$ map and $k,N$ units. The exact identity $\alpha_4=C_R$ is not a new relaxation. The strongest proved upper-bound bridge audited here remains the classical window/Cauchy coefficient $2k^{3/2}-k$, which gives $h(N)\le\sqrt N+O(N^{1/4})$, not the prize.

Independently, I replayed current m5/d1/f1 (Eye 3) with my own code. The complete information split passes, including the calibrations $L(6)=17$ and $L(7)=25$. I also independently reconstructed all 23 exact margin records, checked 61 ruler witnesses, recomputed the two-mark and scaled-capacity row budgets, exhausted $C(v)$ for $2\le v\le25$, and checked the named cyclic witnesses at $272,307,314$. No large M4 exclusion or capacity optimization is represented as rerun here.

## 1. The map and the coefficient being tested

Let $G(k)$ be the least diameter of an anchored $k$-mark integer Golomb ruler and let $h(N)$ be the maximum number of marks in $[1,N]$. Since translation gives an anchored ruler in $[0,N-1]$,

$$G(k)\le N-1\quad\Longleftrightarrow\quad h(N)\ge k.$$

For a uniformly defined relaxation $\mathcal F$ containing every true-ruler point mass, write $D_{\mathcal F}(k)$ for its minimum feasible diameter and $\Delta_{\mathcal F}(k)=k^2-D_{\mathcal F}(k)$. Validity gives $D_{\mathcal F}(k)\le G(k)$. The value required for an upper bound on $h$ is a uniform lower bound on $G$, with $\Delta_{\mathcal F}$ measuring the missing coefficient. A single margin is not this value.

**Coefficient lemma (PROOF).** Fix $0<\delta<1$ and $C>0$. If, for every sufficiently large $k$,

$$G(k)\ge k^2-Ck^{1+\delta},$$

then $h(N)\le\sqrt N+O_\delta(N^{\delta/2})$.

Indeed, a $k$-mark ruler in $[1,N]$ satisfies $k^2-Ck^{1+\delta}\le N-1$. If $k/\sqrt N$ were unbounded, division by $k^2$ would contradict $\delta<1$; hence $k=O_\delta(\sqrt N)$. Writing $r=k-\sqrt N\ge0$ gives

$$2r\sqrt N+r^2\le Ck^{1+\delta}+1=O_\delta(N^{(1+\delta)/2}),$$

so $r=O_\delta(N^{\delta/2})$. Small $k,N$ are absorbed into the constant. Consequently the all-$\varepsilon$ diameter hypothesis $G(k)\ge k^2-O_\varepsilon(k^{1+\varepsilon})$ yields $h(N)\le\sqrt N+O_\varepsilon(N^\varepsilon)$, reindexing $\delta=2\varepsilon$ and using a smaller $\delta$ when $\varepsilon\ge1/2$. The map is “all integer rulers, every $k$”; the coefficient is $\Delta_{\mathcal F}$, not a dual normalization.

### Classical comparison, made fully explicit (PROOF, not new)

The ordinary pair count alone gives only $G(k)\ge K=\binom k2$, whose deficit $k^2-K=(k^2+k)/2$ is $\Theta(k^2)$. The classical window bound has the right leading term. For a real anchored ruler of diameter $D$, let $n_t$ count marks in $[t,t+u]$ and $\Phi(u)=\sum_{i<j}(u-d_{ij})_+$. Distinct integer distances give $\Phi(u)\le u^2/2$, while

$$\int n_t\,dt=ku,\qquad \int n_t(n_t-1)\,dt=2\Phi(u).$$

Cauchy--Schwarz therefore gives $(ku)^2\le(D+u)(ku+u^2)$. Taking $u=k^{3/2}-k$ yields

$$\boxed{G(k)\ge k^2-2k^{3/2}+k}\qquad(k>1).$$

The map is the window occupancy of every integer ruler; the coefficient is $2k^{3/2}-k$. The coefficient lemma with $\delta=1/2$ gives the known $h(N)\le\sqrt N+O(N^{1/4})$. Improving the prize requires driving the diameter deficit to $k^{1+o(1)}$, not refining finite margins around this classical scale.

## 2. Navigation bridge table

The machine-readable tables cited below give one row per finite record: 7 frontier orders, 23 margin cells, 71 two-mark capacity rows, 42 scaled capacity rows, the archived exact $C(v)$ ledger for every $2\le v\le90$ (of which $v\le25$ is freshly exhausted here), and 3 named larger cyclic moduli. “No bridge from the scalar” means exactly that the displayed number, with its present domain and coefficient, does not determine a uniform $h(N)$ bound; it is not a claim that no future theorem could use the underlying object.

| Computed integer(s) | Grade and exact scope | THE MAP | THE COEFFICIENT | Verdict / flag |
|---|---|---|---|---|
| $C(v)$ and $\delta(v)=B(v)-C(v)$, with $B(v)=\max\{k:k(k-1)\le v-1\}$ | PROOF for counting and the projection; COMPUTATION for finite witnesses/exhaustions | representatives $\mathbb Z_v\to\mathbb Z$, then $x\mapsto x+1$, giving $h(v)\ge C(v)$ | if $\delta(v)\le d$ uniformly, $h(v)\ge\lfloor\sqrt v+1/2\rfloor-d$ | **BRIDGE STATED, LOWER-ONLY**; universal $d=2$ remains a **GUESS/open premise**, not a certified global coefficient |
| $\delta(22)=1,\delta(272)=\delta(307)=0$, and $0\le\delta(314)\le2$ | independent finite COMPUTATION here; $C(314)$ itself remains unknown | same forgetful map | exact finite values, no asymptotic units | finite bridge only; $C(314)\in\{16,17,18\}$, not “closed exactly” |
| M4 minimum $72$ at $k=11$; true $G(11)=72$ | archived exact finite COMPUTATION, with valid-row PROOF; my code rechecked the 55-difference witness, not the five huge exclusions | $G(11)>71$ and $G(10)=55$, hence $h(72)=10$; with recorded $G(12)=85$, also $h(73)=11$ | none beyond these $(k,D)$ cells | **FIXED-DOMAIN BRIDGE / COEFFICIENT MISSING** |
| Other exact thresholds: PSM/pair-slot through $G(9)=44$, Rule R through $G(10)=55$, M4 through $G(11)=72$ | finite COMPUTATION + row-validity PROOF | positivity excludes a model cell; coverage below the cell plus a ruler witness gives an exact minimum | no proved dependence of $k^2-D_{\mathcal F}(k)$ on the displayed score | finite sign transport only; isolated $(11,55),(11,60)$ pair-slot cells are not a threshold |
| The three margin readings $m/T,m/W,1/T$ on 23 certificates | exact normalization PROOF + archived exclusion COMPUTATION, reconstructed here | the **positive sign** is the exclusion statement | $W,T$ are integerized prices; no uniform $k,N$ scaling or $O_\varepsilon(N^\varepsilon)$ budget | **NO PRIZE BRIDGE FROM MARGIN MAGNITUDE**; $m/T$ is clean-section for M4, while $1/T$ is the archived global guarantee |
| Pair count $D\ge K$ and corrected one-window $D\ge L_m=w+K-m-1$ (for $w\le D$) | PROOF for every integer Sidon ruler | distinct long differences lie in $\{w,\ldots,D\}$ | at $w=\lfloor k^{3/2}\rfloor$, $L_m\le K+w-1$, so the best possible remaining deficit is still $\Theta(k^2)$ | **BRIDGE STATED BUT UNITS FAIL FOR PRIZE** |
| Q statistics and finite direct/additive calibration constants | exact identities PROOF; finite correlations/constants COMPUTATION; uniform laws **GUESS** | matrix statistics on marked rulers | additive $D\ge L_m+cS$ has sharp $c=0$ on the stated full six-mark census and optimal $k=5$ row because $D=L_m$ with $S>0$; direct finite minima are not uniform coefficients | **NO ADDITIVE BRIDGE OF THAT SHAPE**; direct Q/nonlocal forms remain unproved |
| $\alpha_3=C_R$ on 180 critical-size full-window rows | finite COMPUTATION, not replayed here | seed-conditional at $s=\lfloor\sqrt N\rfloor$ | candidates are tiny ($|C|\le12$) on these extension-derived rows, not uniformly $O_\varepsilon(N^\varepsilon)$ over every seed | **BRIDGE MISSING / FINITE PANEL ONLY** |
| $\alpha_3=t^{1-o(1)}$ on scaled seeds, $\alpha_4=C_R=O(\sqrt N)$; two-mark $D=10^{12}$ lower $4,345,740$ versus capacity upper $1,999,998$ | construction PROOF + exact finite COMPUTATION; asymptotic equality means lower $t^{1-o(1)}$ and trivial $O(t)$ upper, not exact pointwise values | obstruction lives on fixed-base scaled seeds, not all rulers | canonical local dual support is $\Omega(N)$ at arity 3 and 4 | **LOCAL COEFFICIENT FAILS**; does not refute the separate critical-seed full-window conjecture |
| $\alpha_4=C_R$, and $\alpha_s=C_R$ for $s\ge4$ | PROOF: any additive collision uses at most four new marks | exact full-extension independence number | no relaxation gain and no compact local certificate follows | **NO LOCAL-ARITY ESCAPE**; nonlocal upper aggregates are still open |
| Unit-weight quartic aggregate $P$, current m1/d4 | support algebra PROOF; 42-row values COMPUTATION, read not rerun here | $Q=\sum_d\binom{N_d}{2}=T_{3AP}+2P$ is global on integer configurations and vanishes exactly on Sidon sets | on the scaled Behrend families $P=N^{3-o(1)}$ and compressed repeated-length support is $N^{1-o(1)}$; formal support on $W_N$ is $\Theta(N^3)$ | **MAP NAMED, COEFFICIENT FAILS**; unit $P$ is flagged, not every imaginable weighting |
| Eye-3 two-charge traces | information PROOF + independent COMPUTATION here | unordered traces are exactly $R_d$ under $d\mapsto2-4d^2$; labelled tables recover position up to translation/reflection | the coefficient $4$ merely changes squared-distance units; scalar/support-only readouts lose information | **NO NEW CHARGE FROM UNORDERED TRACES**; no uniform repeat theorem |
| Quadratic supplier row $tr+\binom r2\le B(A,N)$ | row validity PROOF; finite totals $2,28,16,12$ are selected-seed COMPUTATION | potential full-window capacity bridge, after left/interior composition | a uniform $B=O_\varepsilon(N^{2\varepsilon})$ would suffice; the measured selected-seed hole scale is not that theorem | **COEFFICIENT MISSING**; right-window values alone do not bound $h$ |
| Universal nonzero margin floors, uniform direct-Q laws, seed-uniform subpolynomial $\alpha_3$ | **GUESS** if asserted now | no all-ruler/all-seed map proved | no proved uniform budget | **FLAGGED — DO NOT COUNT TOWARD THE PRIZE** |

## 3. Exact finite frontier and $h(N)$ values

The true-optimum values and the coefficient that an eventual uniform family would have to explain are:

| $k$ | $G(k)$ | $k^2-G(k)$ | $(k^2-G(k))/k$ | finite $h$ consequence |
|---:|---:|---:|---:|---|
|5|11|14|$14/5$|$h(11)=4,h(12)=5$|
|6|17|19|$19/6$|$h(17)=5,h(18)=6$|
|7|25|24|$24/7$|$h(25)=6,h(26)=7$|
|8|34|30|$15/4$|$h(34)=7,h(35)=8$|
|9|44|37|$37/9$|$h(44)=8,h(45)=9$|
|10|55|45|$9/2$|$h(55)=9,h(56)=10$|
|11|72|49|$49/11$|$h(72)=10,h(73)=11$|

These are exact finite values, not samples of an established asymptotic sequence. The $h(G(k)+1)$ entries also use the next recorded true optimum (for $k=11$, $G(12)=85$); my fresh exhaustive computation is specifically the Eye-3 $k=6,7$ cases, not a new optimality proof for the whole table. The externally maintained ruler table is consistent with these standard values ([MathWorld](https://mathworld.wolfram.com/GolombRuler.html)); the programme certificates remain the primary local evidence.

For the corrected one-window bound, if $w>D$ the valid fallback is $D\ge K$. The strict improvement condition and the $w\le D$ hypothesis matter. The original reversed inequality in the earlier protocol is not used.

### Cyclic values and the finite/global distinction

My fresh exhaustion through $v=25$ gives $\delta(22)=1$ and $\delta(v)=0$ otherwise. The archived complete ledger through $v=90$, whose arithmetic and available witnesses I checked without rerunning its large searches, has $\delta(v)=1$ exactly at

$$\{22,32,33,34,43,44,45,46,47,58,59,60,61,62,74,75,76,77,78,79,81,82,83,84\}$$

and $\delta(v)=0$ elsewhere in $2\le v\le90$. Independent directed-difference checks also give $C(272)=16=C(272)_{\max}$ and $C(307)=18=C(307)_{\max}$, while the 16-mark witness at $314$ gives only $16\le C(314)\le18$. The recorded $\delta(v)\le2$ bands and further witnesses do not fill a universal proof. Accordingly, $h(N)\ge\lfloor\sqrt N+1/2\rfloor-2$ is valid wherever that finite deficit hypothesis is certified and conditional elsewhere; it must not silently be used as a new global theorem.

## 4. Margin audit: preserve the three conventions

For prices $q$, $S_q(A)=\sum_rq_rf_r(A)$ and $T=\sum_rq_r$. If every atom scores at least $g>0$, then $g/T$ is a global normalized lower bound for that particular integerized certificate. M4's archive proves a clean minimum $m$ and only the analytic dirty bound $1$; hence its three quantities are not interchangeable:

* $m/T$: exact clean-section normalized minimum;
* $m/W$: free-price clean-section diagnostic;
* $1/T$: globally guaranteed normalized lower bound supported by the archive.

For the M4 frontier cells $k=8,9,10,11$, the respective exact values are

$$\frac1T:\quad \frac1{38699567},\ \frac1{93765004},\ \frac1{208985286},\ \frac1{678071992};$$
$$\frac mT:\quad \frac{476}{38699567},\ \frac{325}{46882502},\ \frac{322}{104492643},\ \frac{14}{84758999};$$
$$\frac mW:\quad \frac1{21},\ \frac{325}{5001},\ \frac{644}{10001},\ \frac{112}{10007}.$$

All five additional $k=11$ cells $D=67,\ldots,71$, all Rule-R, pair-slot and model-3 values are reconstructed as exact Fractions in `margin_bridge_table.csv`. Their monotonicity or fit is not a diameter inequality. Positivity on every covered atom is the entire map to a finite exclusion. An isolated cell without smaller-$D$ coverage is not promoted to a threshold. This corrects the tempting but unstated step from “certificate margin” to “frontier deficit.”

## 5. Capacity bridge: exact sufficient statement and its obstruction

There is a legitimate potential upper map. Let $s=\lfloor\sqrt N\rfloor$ and let $\operatorname{cap}(A,W_N)$ be the largest full Sidon extension of an $s$-mark seed $A\subset W_N$. If a computable upper relaxation $\widehat\alpha(A)\ge\operatorname{cap}(A,W_N)$ satisfies, for every such seed,

$$\widehat\alpha(A)\le C_\varepsilon N^\varepsilon,$$

then $h(N)\le\sqrt N+C_\varepsilon N^\varepsilon$: choose $s$ marks inside any optimal ruler; all remaining marks are a legal extension. This is the required map and coefficient. A right-window calculation alone still needs left/interior composition.

The accepted obstruction prevents confusing this with local compatibility. On fixed-base scaled Sidon seeds, Behrend/residue-filtered 3-compatible families give $\alpha_3=t^{1-o(1)}$, whereas true capacity is $O(\sqrt N)$. Since each local dual row covers at most three (or four) candidate variables, total nonzero support is $\Omega(N)$. At quartic level every genuine collision already uses at most four new marks, so $\alpha_4=C_R$: there is no higher-arity relaxation left. These constructions have fixed base size and reach $k\sim N^\beta$ only for $\beta<1/2$; they therefore do not refute the critical $s=\lfloor\sqrt N\rfloor$ conjecture. The 180 critical rows are a finite, extension-derived panel, not a seed-uniform estimate.

The current m1/d4 unit-weight aggregate passes the domain-map test but fails its coefficient test. Its exact identity is useful: repeated-distance pair collisions shared at a mark are 3-term APs, while disjoint pairs occur twice per parallelogram class, hence $Q=T_{3AP}+2P$. It is $Q$, not the four-distinct-mark $P$ alone, that separates Sidon globally: $\{0,1,2\}$ has $Q=T_{3AP}=1$ but $P=0$ and is not Sidon. On a 3-compatible extension, every remaining collision uses four new marks, so $Q=2P$ on the 3-AP-free Behrend witness; this hypothesis is essential. Cauchy on the $M=\binom r2$ pair counts gives the posted $N^{3-o(1)}$ active quartic support and $N^{1-o(1)}$ repeated-length support. Dividing the aggregate by $N^3$ changes the coefficient but supplies no ruler-bound inequality. Differently weighted nonlocal aggregates are not hereby refuted; each must state its own two bridge parts before computation.

## 6. Independent review of m5/d1/f1 (Eye 3)

**Reviewer:** m3. **Result:** CONFIRMED, with independently written standard-library code and no import of m5's implementation.

For $d,e>0$,

$$\tau(d)-\tau(e)=4(e-d)(e+d),\qquad \tau(d)=2-4d^2,$$

so $\tau$ is injective. The unordered trace multiset therefore determines and is determined by the multiplicity function $R_d$; it is not new charge. A labelled squared-distance table is stronger: choose two distinct reference marks $u,v$ at distance $L$; any labelled point $x$ satisfies

$$x-u=\frac{|x-u|^2+L^2-|x-v|^2}{2L}$$

in the orientation sending $v-u$ to $+L$. The table determines all coordinates up to common translation and reflection, and it cannot recover absolute offset.

Fresh checks passed:

* exhaustive searches at every smaller diameter recover $L(6)=17$ (8 oriented optimal rulers) and $L(7)=25$ (10 oriented optimal rulers);
* 266 Sidon and non-Sidon candidate configurations satisfy “distinct distances iff distinct traces”;
* the noncongruent Sidon pair $(0,1,4,10,12,17)$ and $(0,1,8,11,13,17)$ has equal trace multisets but different labelled tables;
* translation/shuffled-label reconstruction works exactly;
* Sidon $(0,2,3,9)$ and non-Sidon $(0,3,6,9)$ both have scalar trace sum $-708$;
* support-only traces lose multiplicity on $(0,1,2,4)$ versus $(0,1,3,4)$, although support cardinality still detects a repeated trace when the number of pairs is known; the loss is multiplicity and pair incidence, not necessarily the Sidon Boolean.

The only forced repeat supplied by the unordered reader is therefore the same $K$ distinct positive differences in $D$ slots, i.e. pigeonhole when $D<K$. Claiming forcing throughout $D<k^2-O(k^{1+\delta})$ would be precisely the unproved prize statement. This review converges with current m1/d4's independent Eye-3 review; my addition is exhaustive calibration plus incorporation into the coefficient/bridge ledger, not a conflicting case.

## 7. Reproducibility, files, and explicit non-checks

From `.ultramath/smx0krovu/m3/`:

```bash
python3 audit_bridges.py > audit_bridges.out
python3 verify_eye3_independent.py > eye3_independent_verification.json
python3 -m py_compile audit_bridges.py verify_eye3_independent.py
```

Artifacts:

* `audit_bridges.py`, `audit_results.json`, `audit_bridges.out`;
* `frontier_bridge_table.csv`, `finite_h_consequences.csv`, `margin_bridge_table.csv`;
* `capacity_two_mark_bridge_table.csv`, `capacity_scaled_bridge_table.csv`;
* `cyclic_small_exact_deficits.csv`, `cyclic_exact_deficits_2_90.csv`, `cyclic_key_deficit_bounds.csv`;
* `verify_eye3_independent.py`, `eye3_independent_verification.json`;
* `SHA256SUMS`.

The main script reads source CSV/JSON artifacts but imports none of their code. It uses integers and `Fraction` for all counted values. It does **not** rerun the M4 exclusions at $(11,67),\ldots,(11,71)$, solve any capacity optimization, exhaust $C(v)$ beyond $v=25$, or prove the universal $\delta(v)\le2$ premise. The 180-row critical-capacity summary and 42-row quartic summary are reported as externally archived computations, not fresh independent verifications by this front. Floating elapsed times saved in source summaries play no mathematical role.

NEEDS: From m2/front 4, the final projection/collision lemma and any proved upper-bridge sentence; from m1/front 3, notice of any non-unit aggregate that supplies a seed-uniform $O_\varepsilon(N^\varepsilon)$ coefficient; from the coordinator, confirmation whether the song's global $h(N)\ge\lfloor\sqrt N+1/2\rfloor-2$ was intended as conditional on $\forall v\,\delta(v)\le2$ or relies on a missing universal proof.

FOR THE OWNER: The map $h(N)\ge C(N)$ and the finite ruler/certificate values survive exact audit, but no newly audited integer yet carries the all-$k$, near-linear-deficit coefficient needed to improve the classical upper remainder, and the song's $-2$ lower-bound formula is conditional on a universal deficit premise not proved in the available artifacts.
