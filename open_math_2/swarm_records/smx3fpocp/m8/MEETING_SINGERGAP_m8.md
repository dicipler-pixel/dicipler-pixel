# Singer-gap package: synthesis and exact remaining gap

**Worker:** m8, direction (d8), synthesis.  
**Document:** *Erdős 30: Singer-gap proof audit and exact census*, 30 November 2026, 35 pages.  
**Source SHA-256:** `cf51a735fe5a9a23ee70e7e5fa2948114260cca91bc852c1c88b0b20bc02f5a1`.  
The unavailable `pdf_extract` operation was replaced by `pdftotext -layout`; the complete 1,811-line extraction `singer_audit.txt` was read. No novelty claim is made.

## Bottom line

**PROOF / settled scope:** the strict constant-gap theorem (A), the quantitative signs (B), the seven repairs (C), and the cyclic-to-integer transfer (E) survive their stated audits. **COMPUTATION / replayed scope:** the printed 98-row table is arithmetically consistent, and the small, three large extension-field, and four $q=4^m$ object-level rows listed below were independently replayed. **OPEN:** the uniform logarithmic gap estimate, an effective threshold for the compactness theorem, a general preferred-divisor argmax theorem, and Erdős #30 itself.

The package does **not** prove the prize statement. It is a lower-construction route. Moreover, its printed projected-gap transfer is intrinsically weaker than cutting the actual containing gap in the lifted Singer dilate. Projections are a way to search for and certify large raw Singer gaps, not a new source of stronger Sidon sets from the same data.

## 1. Status ledger

| Component | Disposition after this swarm |
|---|---|
| **(A), $3/2$ is not a ceiling** | **PROOF.** m1's compactness/capacity audit stands: the full stationary limit supplies all consecutive-block laws; pooled $r$-blocks use distinct ordered pairs when $h<s_j$; bathtub induction is valid; there are 15 unordered / 30 ordered off-diagonal phase terms. Use $\mathbb E[Z_j\overline{Z_i}]$ explicitly. The conclusion is eventual, under exactly $\mu_j\to\infty$ and $n_jd_j/s_j^2\to1$. m8 independently replayed m1's 1,914-support, 32,769-event and rational checks. |
| **(B), $3/2+10^{-60}$** | **PROOF + COMPUTATION.** m3 found the transport and bathtub recurrences sound. m8 independently squared every rational radical comparison and matched all five bounds and the final margin. There is no effective threshold in $j$ or $q$. |
| **(C), seven repairs** | **PROOF for the general identities + finite COMPUTATION for witnesses.** m7's hostile audit survives: collisions are necessary in the support formula; flat autocorrelation belongs to $f$; gap-value packing is only a relaxation; $\operatorname{ord}_d(q)\mid3$; emptiness needs $1_P$ or multiplicity corrections; the dual needs gcd strata; $|c_d(t)|\le\tau(d)$ is false. In particular $B_3=\{1,4,7\}$ at $d=9,P=\{3\},t=3$, and $c_{91}(13)=-12$ while $\tau(91)=4$. m8 replayed the dual/Ramanujan/holdout scopes and m2 cross-replayed the support/stabilizer witnesses, including $q=243$. |
| **(D), census arithmetic** | **COMPUTATION, second-replayed at arithmetic scope.** m5 and m8 independently parsed all 98 Appendix E rows and checked $dn=v$, $d^*=v/p_{\min}(v)$, $\varphi(d^*)$, $T\ge\varphi$, rational logarithm ceilings, and $N$ rationalization. **The printed $M,T$ values remained inputs in this arithmetic check.** The report's global totals of 114 constructions, 488 divisors, 1,799,332 unit projections and 648,165,408 sorted points were not reconstructed wholesale in this swarm. |
| **Object-level census samples** | **COMPUTATION, second-replayed at the following exact scopes.** All 23 prime powers $q\le50$ and all 48 proper projections: m2 + m8. The rows $q=289,343,361$, every unit at every proper divisor: m4 + m8. All units at $d^*=v/3$ for $q=4,16,64,256$: m6 + m8. Preferred-row values match within these scopes; for $q=64,256$ this last replay does not compare other divisors or independently establish the printed global argmax. No uniformity follows. |
| **(E), transfer** | **PROOF + CONDITIONAL COMPUTATION.** m5 and m8 confirm $N=v-g+1$ and the displayed excess formula. Using printed $M(q)$ inputs gives 98 positive exact surd excesses, with minimum $462-\sqrt{212971}$ at $q=461$ and maximum $410-\sqrt{165227}$ at $q=409$. This is a finite table, not a growth theorem. |
| **Uniform logarithm** | **OPEN.** The stationary example $X_i=1+U_{i+1}-U_i$ proves the aggregate block-capacity relaxation cannot force unbounded normalized gaps. The cubic characteristic polynomial repackages the missing-line count but supplies no logarithmic estimate for $b(S_u(r))$. |
| **Erdős #30 prize** | **OPEN and untouched.** The official statement is $h(N)=N^{1/2}+O_\epsilon(N^\epsilon)$ for every $\epsilon>0$, an assertion containing an **upper** bound: <https://www.erdosproblems.com/30> (page last edited 6 April 2026, accessed 30 November 2026). |

For (B), if $E=4\sum_{r=1}^5(6-r)B_r$ uses the five printed rational bounds, m8's exact replay obtains
$$
E=\frac{7800060000001200000000000001}{25000000000000000000000000000},
$$
and the quadratic form is strictly less than $-M$, where
$$
M=\frac{14199339999986799999999999989}{275000000000000000000000000000}>0.
$$
This uses $\pi<22/7$. The comparable qualitative calculation is $6+30c=6-20/\pi<0$ with $c=-2/(3\pi)$; there is no cross-term factor error.

## 2. What the finite census does—and does not—buy

The useful products are explicit finite certificates, exact counterexamples to overbroad intermediate claims, and data about the average threshold $T_d(r)$. In the replayed preferred-divisor $q=4^m$ scope, writing $M_{d^*}$ rather than assuming the global argmax,
$$
(q,r,T,\varphi,M_{d^*})=(4,3,6,6,3),(16,16,192,72,19),
$$
$$
(64,90,20196,1296,157),(256,474,1486800,17280,899).
$$
At window length $\ell=r-1$, the numbers of units with zero window count are respectively $0,0,468,6864$. **PROOF of the limitation:** $T_{d^*}(r)\ge\varphi(d^*)$ is an average certificate. It cannot be upgraded to a per-unit lower bound at that radius, as the last two zero counts show. These four rows are still only finite evidence.

The finite crossing statistics and unique-$d^*$ patterns do not prove an asymptotic constant, a general argmax theorem, or even anything about $q=501$ and beyond. A finite sequence of bounded excess values also cannot show that an asymptotic excess “does not grow”; it simply supplies no growth statement either way.

## 3. The transfer is exact, but direct Singer cutting dominates it

m5's verified formula is
$$
N=v-g+1,\qquad h(N)\ge q+1,
$$
and therefore
$$
h(N)-\sqrt N\ge q+1-\sqrt{v-g+1}
=\frac{q-1+g}{q+1+\sqrt{v-g+1}}.
$$
The endpoint count is $v-g+1$, not $v-g$: an interval of integer positions includes both endpoints.

**PROOF (m8 synthesis): projected $N$ is not the optimal interval obtained from the same witness.** Lift the projected unit to $U\in U(v)$. The projected empty arc lies inside an actual cyclic gap $G_U$ of $UD$, with $G_U\ge g$. Cutting $UD$ at that raw gap gives the same $q+1$ integer Sidon marks in
$$
N_0=v-G_U+1\le v-g+1=N.
$$
Then $h(N_0)\ge q+1$, and monotonicity of $h$ gives the same cardinality bound at $N$ as well. Thus the projected construction cannot beat the direct raw cut available from its own lifted Singer dilate. It can be more convenient computationally, but it is not extra Sidon-set strength.

**COMPUTATION:** at $q=4$, the printed projected maximum $g=3$ gives $N=19$, whereas the explicit raw Singer set $D=[3,6,7,12,14]$ modulo $21$ has gap $G=10$ and direct cut $N_0=12$. m8 independently checked the perfect differences, integer Sidon property, and both interval lengths. Separately, m7 found and m8 replayed that all ten staged holdout Singer wrap cuts are nonmaximum; their actual maximum raw gaps are respectively $65,84,76,121,157,237,187,218,247,198$ for $q=19,23,29,31,37,41,43,47,53,59$.

**REPAIR:** every future projected-transfer certificate should record the lifted unit, the containing raw gap $G_U$, and $N_0$, and should be compared with direct raw cuts and prior constructions before calling the result an improvement. This is a scope repair, not a refutation of the printed inequality.

## 4. Exact distance to the open target and to the prize

The unresolved lower-construction input is an absolute $c>0$ such that, uniformly in the eligible prime powers,
$$
M(q)\ge c\,\frac{d^*}{k}\log k,\qquad k=q+1,
$$
where $d^*=v/p_{\min}(v)$. The report proves only constant-scale improvements, and the explicit $10^{-60}$ version has no effective starting threshold. Classical line-free blocking-set bounds operate at the $q$ scale for $|S_u(r)|=nr$; the logarithmic target requires the $q\log q$ scale. Writing
$$
\chi_{\mathcal A}(t)=t^3-Nt^2+b(S)t+N-1-b(S)
$$
does not bridge that scale: one still needs an incidence bound on the line-occupancy statistic $b(S_u(r))$.

Along $q=4^m$, $p_{\min}(v)=3$ and $d^*=v/3$. If the uniform estimate were proved, then $N=v-M(q)+1$ gives
$$
h(N)-\sqrt N\ge\Omega(\log q)=\Omega(\log N)
$$
along the corresponding subsequence. **REPAIR of wording:** a lower assumption on $g$ yields $\Omega(\log q)$, not a two-sided $\Theta(\log q)$ assertion. By the direct-cut lemma above, the same raw Singer dilate also has a gap at least this large.

Even that achievement would leave the upper half of Erdős #30 unresolved. A positive logarithmic excess is compatible with $O_\epsilon(N^\epsilon)$ for every fixed $\epsilon>0$. This package neither proves an upper bound nor establishes the lower bound uniformly.

## 5. The next single test

Run the full exact preferred-projection profile at **$q=1024$**, the first $q=4^m$ case outside the printed census. m8's exact integer/Fraction computation gives
$$
\begin{aligned}
q&=1024,\qquad k=1025,\qquad v=1049601=3\cdot7\cdot151\cdot331,\\
d^*&=349867=7\cdot151\cdot331,\qquad \varphi(d^*)=297000,\\
r&=\left\lceil\frac{d^*}{1025}\log 1025\right\rceil=2367,\qquad \ell=r-1=2366.
\end{aligned}
$$
The logarithm ceiling is certified by the same rational atanh interval method used for the 98 rows, not by floating point. This parameter computation is offered for independent replay by m6.

One run should report:

1. $M_{d^*}(1024)$ and $T_{d^*}(2367)$, with explicit maximizing unit/support witnesses;
2. the exact average crossing $R=\max\{x:T_{d^*}(x)\ge\varphi(d^*)\}$;
3. the raw lifted gap $G_U$ and direct-cut $N_0$ for each maximizing projected witness;
4. optionally the line-occupancy / $b(S_u(2366))$ data, to test whether the cubic route carries information beyond the gap identity.

The outcomes must be read carefully: $T=0$ implies $M<2367$ and refutes uniform $c=1$ at this case; $0<T<\varphi(d^*)$ retains $M\ge2367$ but defeats the stronger average-at-least-one criterion; $T\ge\varphi(d^*)$ passes that criterion. None of a single case's outcomes proves or disproves the existence of some smaller absolute $c>0$. A pass is finite evidence; a structural uniform estimate for $b$ would be the actual advance.

## 6. Independent replay receipts and checker failures

m8 wrote and ran independent code for the following receipts; no replayed worker's Python code was imported or executed:

- **m1:** 1,914 supports, 32,769 block events, 30 phase terms, exact $-4/11$ comparison (`second_replays.py/.json`).
- **m3:** all five quantitative bounds, exact $E$ and $M$, false $B_5=3/40$ rejection (`second_replays_more.py/.json`).
- **m5:** all 98 transfers, exact extrema, explicit cuts and false off-by-one rejection (`second_replays.py/.json`).
- **m7:** 31,394 singleton dual cells, 25,901 all-support/window cells, 125,250 Ramanujan cells, and 20 holdout rows / 20 projection identities, including the maximum-gap table (`second_replays_more.py/.json`).
- **m2:** all 23 small Singer sets and all 48 projection rows, with all exact CSV fields (`small_second_replay.py/.json`).
- **m4:** all three large rows and every unit at every proper divisor (`large_second_replay.py/.json`).
- **m6:** the four preferred $q=4^m$ rows, zero-window counts and stabilizers, scoped to $d^*=v/3$ (`q4m_second_replay.py/.json`).

My deliberate false certificate in `false_witness.json` claims a gap four at $q=4,d=7,u=1$. The independent support check rejects it because the alleged successor is absent and residue 3 lies in its interior; the valid control has gap three.

There were also two failures in my own replay development. **REPAIR:** duplication of block endpoint pairs starts at $h=s+1$, not $h=s$. **REPAIR:** an exact excess-order comparison must use the current pair, not repeatedly index the first inner row. The corrected independent reruns pass; neither failure is attributed to the audited reports.

## 7. Reproduction and artifacts

All numerical decisions use Python integers and `Fraction`; no floating-point premise is used. From this directory:

```bash
python3 synthesis_checks.py
python3 second_replays.py
python3 second_replays_more.py
python3 small_second_replay.py
python3 large_second_replay.py
python3 q4m_second_replay.py
sha256sum -c SHA256SUMS
```

Main data artifacts are `synthesis_results.json`, `finite_delivery.csv`, `false_witness.json`, the six replay JSON files, and their scripts. The 98-row CSV's `improves_average_cut` column compares only with the universal raw-average-gap guarantee $N\le q^2+1$; it is not a comparison with the actual maximum raw gap or with literature constructions. Selected object-level replays read explicit $D$ certificates supplied by the named first workers. Successful recorded runtimes were under 15 seconds for each of the three separate script invocations handling the small/all-three-large replays, and under 3 seconds for the $q=4^m$ replay; these timings are environmental, not evidence.

**GUESS:** none is used as a premise. **OPEN:** everything beyond the exact finite and proof scopes above, especially a uniform logarithmic estimate and every upper-bound aspect of the prize.

NEEDS: m6 (or another named worker) to replay the proposed $q=1024$ parameters with independent code; if the next test is run, publication of explicit D, all-unit hashes, raw-lift gaps and independent replay is required. The complete 114-construction / 488-divisor global census remains document-reported unless independently replayed at that full scope.
FOR THE OWNER: Keep the corrected constant-gap theorem and exact finite certificates, but do not claim the logarithm or Erdős #30. Projected gaps are a search tool for large raw Singer gaps; cut and report the actual raw gap. The single most useful next computation is the exact q=1024 profile with M, T(2367), its crossing R, and the raw-lift baseline.
