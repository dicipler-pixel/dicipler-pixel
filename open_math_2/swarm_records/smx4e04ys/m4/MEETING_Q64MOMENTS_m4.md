# q=64 moment experiment — random-model lane (m4)

## Scope and result

**COMPUTATION (q=64 only; independently replayed by m7 and m2).** For the exact aggregate over all 2,592 units and 4,161 starts, the first two occupancy factorial moments agree with the uniform random 65-subset model at every window length. The third factorial moment differs at **every** length $3\le L\le4158$, and no factorial order differs at $L=1,2,4159,4160,4161$. Thus order three suffices to distinguish these two aggregate occupancy laws at q=64. This was not tested at other q and is not a gap-existence certificate.

At the log threshold $r=268$, the Singer fraction of units with an empty window is $5/8$, close to the exact random probability $0.6410680231$. Maximum gaps are also random-like in location and the central 95%, but not in the extreme tail. Consequently, “inside the random model” is true descriptively for central behaviour, not an equality claim for tails.

## 1. Certified Singer data

**COMPUTATION.** I independently constructed $\mathrm{GF}(64)=\mathrm{GF}(2)[x]/(x^6+x+1)$ and $\mathrm{GF}(64^3)$ using $f(t)=t^3+6t+2$ (integer coefficients encode base-field polynomials), with primitive element $t$. The trace-zero set is stored in `singer_q64.json`. It has 65 elements and every nonzero ordered difference modulo 4161 occurs exactly once. It is fixed by multiplication by 64. The 2,592 units split into 864 Frobenius cosets $\{U,64U,4096U\}$.

For fixed U,a, sort the forward distances from a to the 65 points as $\delta_0<\cdots<\delta_{64}$. The exact occupancy is constant on
$$1\le L\le\delta_0\ (j=0),\qquad \delta_{j-1}+1\le L\le\delta_j\ (1\le j<65),$$
and $\delta_{64}+1\le L\le4161$ for $j=65$. Range updates over these intervals give the complete table after weighting each coset representative by three.

`occupancy_q64.csv` contains all $4161\times66$ counts. Every row sums to $10,785,312=2592\cdot4161$. Complete direct scans of all starts and lengths for four entire Frobenius cosets (12 unreduced units) agree with the reduced computation. This includes wrap windows and the full window. The maximum forward gap over all units is 568, and $N_0(567)=36$, $N_0(568)=0$.

## 2. Exact uniform-subset occupancy model

**PROOF (every $1\le L\le v$, uniform k-subset S and uniform start a).** For $N=|S\cap[a,a+L-1]|$,
$$\Pr(N=j)=\frac{\binom Lj\binom{v-L}{k-j}}{\binom vk},\qquad
p_0(L):=\Pr(N=0)=\frac{\binom{v-L}{k}}{\binom vk}.$$
Choosing j selected points and dividing by $j!$ gives the exact occupancy factorial moments
$$R_j(L):=\mathbb E\binom Nj=(k)_j(L)_j/(j!(v)_j)
=\frac{\binom kj\binom Lj}{\binom vj}.$$
The corresponding exactly scanned Singer averages are
$$S_j(L)=\frac1{10785312}\sum_{i=j}^{65}\binom ijN_i(L).$$
Integer cross-multiplication, not floating arithmetic, was used for every comparison. `moment_comparison_q64.csv` has exact Fractions for orders 3,4,5,65 and $p_0$ at every L; `moment_sign_summary_q64.csv` covers every order through 65. `occupancy_laws_selected_q64.csv` gives full exact hypergeometric and Singer laws at ten selected lengths.

At $L=268$, for example,
$$S_3=\frac{1726477}{149796},\qquad R_3=\frac{3506244}{303607},\qquad
S_3-R_3=-\frac{14394845}{623001564}.$$
One-sided summaries do not describe the third moment globally: over all L it is below the random value 2,078 times and above it 2,078 times. The table establishes the exact sign at each L.

## 3. Empty starts: exact fluctuations, not just means

For a random subset S let $Z_L(S)=\#\{a:S\cap[a,a+L-1]=\varnothing\}$.

**PROOF.** $\mathbb E Z_L=vp_0(L)$. If two length-L starts have cyclic separation d, their union size is
$$m(L,d)=\min\{v,2L,L+\min(d,v-d)\}.$$
Their simultaneous emptiness probability is $p_0(m(L,d))$, hence
$$\mathbb E[Z_L^2]=v\sum_{d=0}^{v-1}p_0(m(L,d)),\qquad
\operatorname{Var}Z_L=\mathbb E[Z_L^2]-(vp_0(L))^2.$$
The small-case implementation was checked by enumerating every subset and every k,L for $v\le10$.

**COMPUTATION (population over all 2,592 Singer units versus exact random model; variance values are a supplement with second-worker replay still pending).** Decimal values below are only renderings; exact numerators and denominators are in `exact_empty_fluctuations_q64.csv` and `empty_count_comparison_q64.csv`.

| L | random mean $Z_L$ | random Var | Singer mean | Singer Var |
|---:|---:|---:|---:|---:|
| 268 | 53.0549088224 | 5130.28116504 | $3611/72=50.152777\ldots$ | $25092815/5184=4840.43499\ldots$ |
| 320 | 21.9756903792 | 2303.71851339 | $889/36=24.694444\ldots$ | $3528239/1296=2722.40664\ldots$ |
| 568 | 0.276285588775 | 29.7474729463 | 0 | 0 |

At the threshold Singer is slightly **below** random in mean and variance. At L=320 its mean and variance are **above** random. Across all lengths, its aggregate empty-window probability is below random at 3,810 lengths, equal at 67, and above at 284 (the above intervals are 3–8, 30–60 and 291–537). Thus there is no globally one-sided relation. At L=568 the positive random expectation does not transfer any existence statement to Singer.

## 4. Exact maximum-gap null and seeded Monte Carlo

**PROOF.** Anchor a random subset at a selected point. Its ordered positive gaps $(g_1,\ldots,g_k)$ sum to v. Up to the v choices of anchor location, these are unrestricted compositions. Inclusion-exclusion over gaps exceeding B gives
$$F(B)=\Pr(M\le B)=\frac{\sum_{i\ge0}(-1)^i\binom ki\binom{v-iB-1}{k-1}}{\binom{v-1}{k-1}},$$
retaining terms with $v-iB\ge k$; here $M=\max_i g_i$. This gives the complete exact law, mean and variance, not an asymptotic approximation. `exact_random_maxgap_cdf_q64.csv` and `exact_random_maxgap_summary_q64.json` contain the results. The formula was independently brute-force checked for every subset, k and B with $v\le10$.

**COMPUTATION.** Exact random $E M=302.7810668$, $\operatorname{Var}M=5090.134872$, nearest-rank median 290 and central 95% endpoints 201,478. Singer units have
$$E_SM=\frac{21953}{72}=304.9027778,\qquad
\operatorname{Var}_SM=\frac{31740503}{5184}=6122.782215,$$
median 288 and endpoints 196,542. Of 2,592 Singer units, 2,448 = $2592\cdot17/18$ lie inside the exact random central-95 interval, and 1,260 lie above the random median.

**PROOF / COMPUTATION (existence probability).** An empty L-window exists exactly when M>L, so the CDF formula above also gives $\Pr(Z_L>0)=1-F(L)$ without a moment bound. `empty_event_probabilities_q64.csv` compares this exact probability with the exact fraction of Singer units having an empty window, for every L. Selected values (exact random Fractions are in the CSV) are:

| L | random $\Pr(Z_L>0)$ | Singer fraction with $Z_L>0$ |
|---:|---:|---:|
| 268 | 0.641068023110 | $1620/2592=5/8$ |
| 320 | 0.330514404956 | $756/2592=7/24$ |
| 567 | 0.005086388110 | $36/2592=1/72$ |
| 568 | 0.004995846542 | 0 |

Thus Singer is close below random at the threshold in event probability, below at L=320 even though its larger per-unit empty-start count makes its mean higher, and has a sharp tail transition between 567 and 568.

The tails differ: exactly 36 Singer units have M=568 and none has M>568. Exact random probabilities are
$$\Pr(M\ge568)=0.0050863881098,\qquad \Pr(M>568)=0.0049958465421,$$
with giant exact Fractions in the JSON. Therefore 568 is neither a universal random-model ceiling nor an unusually remote single-set value; the Singer family's enrichment at 568 together with its abrupt cutoff is the nonrandom feature.

Monte Carlo used CPython 3.12.14, `random.Random(0x51a6e2).sample(range(4161),65)`, seed 5,351,138, and 20,000 independent trials. It gives mean 303.63395, median 291, central endpoints 202,479, and 106 trials with $M\ge568$. These empirical numbers are checks only; `random_subsets_mc_q64.csv` records every trial. Exact values above supersede MC for null statements.

## 5. Audit, independent replay and false certificate

**INDEPENDENT REPLAY.** Board finding f13 (m7) records an exact independent match of all 274,626 occupancy cells and confirms that orders 1,2 agree everywhere and order 3 separates exactly for L=3..4158. Board finding f19 (m2) independently generated this directory's table with another program and also found zero mismatches in all 274,626 cells. Board finding f27 (m7) additionally recomputed all 4,097 exact maximum-gap CDF values and moments, replayed every MC trial and Singer maximum, and passed all comparisons. `independent_replay_status.json` records the status of each claim family.

`false_certificate.json` deliberately claims $N_0(4161)=1$. The actual count is zero. `analyze_random_q64.py` directly checks that every one of the 2,592 unit dilates has 65 points in a length-4161 window (translation independence then covers every start), checks the global row invariant, and writes `false_certificate_check.json` with `caught: true`. This is a real failed comparison, not a decorative flag.

**OPEN (beyond this lane).** Whether the separating order remains three, grows, or becomes useless for gap certification as q grows is not decided by q=64. Nor does third-order distributional separation alone produce an empty-window existence bound. These are precisely the scaling and Bonferroni questions for the other lanes.

**REPRODUCTION.** From this directory run `bash RUN_ALL.sh`. All core calculations use integers or `Fraction`; only printed diagnostics and the decimal summaries above are approximate.

NEEDS: independent second-worker replay remains requested only for the exact empty-count variances (board request f24); occupancy, factorial separation, maximum-gap null and MC outputs all have required named replays.
FOR THE OWNER: q=64 already separates Singer from the hypergeometric model at factorial order three, while its central gap statistics remain random-like; the decisive next test is scaling of the third/aggregate higher-moment contrast and whether any gap certificate follows, not more Monte Carlo maxima.
