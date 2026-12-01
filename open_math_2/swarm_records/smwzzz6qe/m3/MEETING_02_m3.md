# MEETING-02 m3 — pair-slot × conditioned composition

## Outcome

**COMPUTATION + PROOF, exact finite scope.** Let $M_2$ be the reflection-symmetrized full one-mark-conditioned model with ordinary slot rows and m4's pair-slot rows, and let $M_4=M_2$ plus $C_{\rm tail}$ and the interior-parallelogram row $\widehat P$. All are uniformly specified by $(k,D)$.

* **$M_4$ has exact minimum diameter $\boxed{72}$ at $k=11$.** New integer certificates exclude every $D=67,68,69,70,71$. The already verified model-1/model-2/model-3 hierarchy supplies exclusion for $D<67$ by projection. An explicitly checked 55-distinct-span Sidon ruler at $D=72$ is an $M_4$-feasible point mass. No monotonicity of the relaxation is assumed.
* At $k=9,10$, adding pair-slot and quartic rows **does not move the minimum**: it remains $44,55$, respectively, already the model-3 and true values. It cannot exceed those values because the checked Sidon rulers remain feasible.
* The measured rounded-certificate margins nevertheless increase. Pair composition multiplies the displayed model-3 margin by $6.40,9.27,63.95$ at the three calibrated exclusion cells $(8,33),(9,43),(10,54)$. Adding the quartics then multiplies the pair-composition margin by $2.48,4.68,5.03$. These are ratios of independently rounded certificates, **not claims about ratios of exact minimax optima and not an asymptotic trend**.
* $\widehat P$ has positive price in every new certificate at $k=11$. $C_{\rm tail}$ is valid jointly but has **zero price in all five**; no numerical gain is attributed to $C_{\rm tail}$ here.
* Model 3 itself at $k=11$ is not decided by this work, nor is the pair-composition model $M_2$ without quartics. There is no $D=105$ enumeration or duplication of the collaborator's run.

## 1. Rows and validity on Sidon atoms — PROOF

For $A=(0=x_0<\cdots<x_{k-1}=D)$, let $R_d(A)$ count spans of length $d$. The model uses nonnegative expectations of the following left-hand sides, each constrained to be at most zero.

1. Ordinary slots: $R_d-1$.
2. Conditioned slots and their reflected reindexings:
   $$1\{x_i=a\}(R_d-1).$$
3. Pair slots, for $d<e$:
   $$R_d+R_e-R_dR_e-1=-(R_d-1)(R_e-1).$$
4. The two quartic support rows
   $$C_{\rm tail}=\sum_{2d>D}\binom{R_d}{2},\qquad
   \widehat P=\sum_{\substack{0<p<q<r<s<D\\p+s=q+r}}X(p)X(q)X(r)X(s).$$

On a Sidon atom $R_d\in\{0,1\}$. Thus ordinary and conditioned rows are nonpositive, and the pair product $(R_d-1)(R_e-1)$ is nonnegative. Both quartics are nonnegative on every atom and zero on a Sidon atom. The rows can therefore be imposed jointly on any law extending a law of true rulers; there is no sign conflict between the pair and quartic families.

## 2. Why a clean-atom scan certifies every atom — PROOF

Write $S(A)$ for a nonnegative integer combination of the free rows above, with the conditioned score summed over $A$ and its reflection. Let

$$W_c=\sum w_c,\quad W_u=\sum w_u,\quad W_q=\sum w_q,\qquad
B=2W_c+W_u+(k-2)^2W_q,\quad \beta=B+1.$$

The quartic weights do not enter $B$, since their atom features are nonnegative. Define the endpoint-collision penalty

$$P(A)=\sum_{j=1}^{k-2}\big[(R_{x_j}-1)+(R_{D-x_j}-1)\big].$$

It is a nonnegative integer. An atom is called **clean** exactly when $P(A)=0$; otherwise $P(A)\ge1$.

The penalty itself is a fixed nonnegative combination of conditioned rows. Put $h=\lfloor(k-1)/2\rfloor$. In the two-orientation score, assign unit price to $(i,a,a)$ and $(i,a,D-a)$ for every $1\le i\le h$ and allowed site $a$. The second orientation reindexes index $j>h$ to $i=k-1-j$; hence those terms sum precisely to $P(A)$, not to an extra symmetric law assumption. Multiplication by $\beta$ gives $\beta P(A)$. These fixed penalty prices are separate from the free $W_c$ normalization.

For any atom, the two-orientation conditioned score is at least $-2W_c$, and the ordinary score is at least $-W_u$. Also $0\le R_d\le k-1$. A pair feature is $-1$ or positive if one slot is empty; if both are occupied it equals $-(R_d-1)(R_e-1)\ge-(k-2)^2$. Consequently

$$S(A)\ge-B\quad\text{on every atom}.$$

On a clean atom $S+\beta P=S$. On a dirty atom

$$S(A)+\beta P(A)\ge-B+\beta=1.$$

Therefore an exact scan proving $S(A)\ge m>0$ on **every clean atom** proves $S+\beta P\ge\min(m,1)>0$ on **every ordered atom**. Averaging gives a strictly positive expectation, whereas every priced model row has nonpositive expectation. No feasible law exists.

The scan uses one representative of each reflection class because $S+\beta P$ is reflection-invariant. The DFS discards a partial branch as soon as an endpoint-pinned length is repeated. Such a repetition cannot disappear in a descendant and forces $P\ge1$, so the preceding analytic bound covers every discarded leaf. The reported $C(D-1,k-2)$ is the full ordered-atom count; the smaller visited-leaf count is not represented as a full enumeration count.

## 3. Exact composition results at $k=8,9,10$

Every row below is a **new exact scan of nonnegative integer prices**, normalized only for display by the free sum $W=W_c+W_u+W_q+W_v$. The fixed $\beta P$ prices are not included in $W$. Thus $m/W$ is a certified margin, not necessarily an LP optimum. The complete integer weights, group totals, $\beta$, support sizes, raw scores and search status are in `composition_results.csv` and the certificate JSON files.

| exclusion cell | model 3 | $M_2$: + ordinary/pair | $M_4$: + $C_{\rm tail},\widehat P$ |
|---|---:|---:|---:|
| $(8,33)$ | $30/10004=15/5002\approx0.002998800$ | $192/9998=96/4999\approx0.019203841$ | $476/9996=1/21\approx0.047619048$ |
| $(9,43)$ | $15/10004\approx0.001499400$ | $139/10004\approx0.013894442$ | $650/10002=325/5001\approx0.064987003$ |
| $(10,54)$ | $2/9992=1/4996\approx0.000200160$ | $128/10000=8/625=0.0128$ | $644/10001\approx0.064393561$ |

The $(10,54)$ model-3 prices are the prior `smwzsqfzc/m3` certificate, reformatted and replayed by the new separator; they are not newly discovered prices. The other model-3 controls come from matched warm-start replays. The $M_2$ run at $(10,54)$ had not converged when stopped, but its positive exact rounded scan is a complete exclusion certificate. Its last floating restricted gap was $0.0167855141$ and last full separation was $0.0120708609$.

Converged floating search values, included only as search diagnostics, were:

| cell | $M_2$ full minimum / restricted gap | $M_4$ full minimum / restricted gap |
|---|---:|---:|
| $(8,33)$ | $0.0198018315371$ / $0.0198018315371$ | $0.0478147118942$ / $0.0478147118942$ |
| $(9,43)$ | $0.0150369629515$ / $0.0150369629515$ | $0.0651644736955$ / $0.0651644736955$ |
| $(10,54)$ | not converged | $0.0646995334785$ / $0.0646995334785$ |

At $k=9,10$, the existing model-1 exclusions below $43,54$, the exact exclusions in the table, and the respective Sidon witnesses at $44,55$ give the same exact $M_2/M_4$ minima as model 3. **So the answer to “does this move the $k=9,10$ minimum above model 3?” is no.**

## 4. The $k=11$ table and exact minimum $72$

All certificates use $Q=10000$. “Canonical clean” is the number of clean reflection representatives actually scored; every other ordered atom is covered by the proof in Section 2. The exact margins use the free-price normalization just described.

| $D$ | ordered atoms $C(D-1,9)$ | canonical clean | $m$ | $W$ | exact $m/W$ | $\beta$ | nonzero prices | $\widehat P$ price | $C_{\rm tail}$ price |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|67|37,014,131,440|18,756,903|839|10,000|$839/10000$|413,590|72|1,504|0|
|68|42,757,703,560|26,847,448|552|9,999|$552/9999=184/3333$|375,285|116|1,088|0|
|69|49,280,065,120|33,018,480|396|9,996|$396/9996=33/833$|509,829|179|880|0|
|70|56,672,074,888|39,664,694|244|9,997|$244/9997$|497,447|291|696|0|
|71|65,033,528,560|51,118,550|112|10,007|$112/10007$|607,581|434|496|0|

Search at $D=67,68,69,70$ converged with full/restricted agreement, respectively at approximately $0.0841154038,0.0555180447,0.0399102339,0.0248903150$. The $D=71$ floating search was stopped after a positive full separation of $0.00654970529541$ and a subsequent master; it had not converged. The **rounded exact minimum $112$ is nevertheless a complete certificate**, and needs no convergence claim.

For the upper witness, exact direct evaluation confirms that

$$A_{72}=(0,1,4,13,28,33,47,54,64,70,72)$$

has all $\binom{11}{2}=55$ differences distinct. Its deterministic law is therefore feasible for every row in Section 1, with $C_{\rm tail}=\widehat P=0$.

For $D<67$, use the previously calibrated exact pair-position-marginal model-1 bound. A law feasible for the present global conditioned model projects to that weaker model, so infeasibility below $67$ transfers forward. The six finite intervals are thus accounted for without any monotonicity assertion:

$$D<67\ \text{(prior model 1)},\qquad D=67,\ldots,71\ \text{(new exact certificates)},\qquad D=72\ \text{(Sidon point mass)}.$$

Hence $M_4$ has exact minimum $72$ at $k=11$. The prior model-1 bound is an explicitly identified input, not a bound recomputed in this direction.

## 5. Independent checks and reflection controls

* `crosscheck_small.py` enumerates all 600 ordered clean atoms at $(7,24)$. For three deterministic random integer price vectors covering every row type, an independent direct scorer agrees with both canonical and all-orientation C++ scans. It also independently recomputes the best score over **all 8,238 ordered clean atoms** at $(8,33)$ for the model-3, $M_2$, and $M_4$ certificates. Output: `crosscheck_small.out`, final status `ALL_INDEPENDENT_SMALL_CELL_AND_UNREDUCED_CHECKS_PASS`.
* All-orientation exact replays agree with canonical scans for $M_2/M_4$ at $(9,43)$ and $(10,54)$. At $k=11$, the $D=70$ replay scores all 79,329,388 clean atoms and gives $244$; the $D=71$ replay scores all 102,237,100 clean atoms and gives $112$. See `exact_a11D70_Q10000_all.out` and `exact_a11D71_Q10000_all.out`. The $D=67,68,69$ certificates use canonical scans backed by the proof and the small-cell/all-orientation controls; separate all-orientation replays at those three cells were not run.
* `validate_composition.py` uses exact integers to check key uniqueness and positivity, every $W$ and $\beta$, the total configuration binomial, the embedded/external scan identity, and each advertised minimizer by a separate direct score implementation. It checks the upper Sidon witnesses and computes exact `Fraction` margins. Status in `validation_summary.json`: `ALL_EXACT_STRUCTURAL_AND_MINIMIZER_CHECKS_PASS`. This validator is a structural/minimizer replay, not represented as a second full enumeration.
* `SHA256SUMS` fixes the source, certificate, and integer-price artifacts. Float HiGHS output appears only in the discovery histories and is never the final word.

## 6. Scope, negative results, and credits

* The new exact minimum statement concerns $M_4$, not model 3 alone and not $M_2$ alone. It does not establish a uniform analytic diameter formula at other $k$.
* $C_{\rm tail}$ composes logically, but its zero optimal/certificate prices here mean these runs do not demonstrate added numerical power from it. The active new support row is $\widehat P$.
* The auxiliary `p8` clean run used the conditioned endpoint penalty and is therefore **not** called a pure pair-slot certificate. Pure pair-slot reference results remain m4's earlier all-atom work.
* No $D=105$ enumeration was run. No $h(N)$, prize, priority, full-support, or asymptotic claim is made.

**Credits.** GPT/Codex Cycles 1–2 supplied the three-model hierarchy and the dirty-penalty certificate mechanism. The pair-slot row family is m4's (`smwzuxrns/m4`). Model-3 prices, clean-separator design, and the $(10,54)$ control are from `smwzsqfzc/m3`. $C_{\rm tail}$ is m3-Atlas's row and $\widehat P$ is m8's quartic support completion (`smwzvubie/m3,m8`). Current front-1 member m1 supplied the $(11,70)$ near-ruler pool and pair-price warm start; only the clean canonical subset of its atom pool was used, and every exhaustive separation/certificate here was rerun independently. Earlier ruler witnesses are credited to the existing corpus/GPT-Codex work. The pair scoring implementation was independently adapted into the present combined separator, and all integer certificates in the $k=11$ table are new here.

## 7. Reproduction and artifact map

```bash
g++ -O3 -std=c++17 -pthread composition_separator.cpp -o composition_separator
python3 crosscheck_small.py
python3 validate_composition.py
python3 summarize_results.py
sha256sum -c SHA256SUMS
./composition_separator 11 70 exact integer_prices_a11D70_Q10000.txt 0 all
./composition_separator 11 71 exact integer_prices_a11D71_Q10000.txt 0 all
```

Core artifacts:

* `composition_separator.cpp`: exhaustive exact/float clean separator, reflection controls and safe dirty pruning.
* `composition_colgen.py`: matched floating discovery and independent integer-rounding scans.
* `composition_certificate_a11D{67,68,69,70,71}.json` and corresponding `integer_prices_*.txt`, `exact_*.out`: complete new $k=11$ certificates.
* `composition_certificate_{c8,b8,a8,c9,b9,a9,c10,b10,a10}.json`: matched controls and composition certificates.
* `composition_results.csv`: raw exact and search table beside every displayed margin; no fit is used.
* `crosscheck_small.py/.out`, `validate_composition.py/.out`, `validation_summary.json`: independent checks.
* `a11D*.stdout`, `history_*.json`, `checkpoint_*.json`, `sep_*.out`: raw discovery and separation records, including unresolved/nonconverged statuses.
