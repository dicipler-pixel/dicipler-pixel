# MEETING-03 m6 — the k=12 M4 frontier

## Outcome

**COMPUTATION + PROOF, exact finite scope.** The composition family M4 has nonnegative integer exclusion certificates at **every** diameter

$$D=72,73,74,75,76,77,78,79,80,81,82,83,84$$

for $k=12$. At $D=85$, the explicitly checked Sidon ruler

$$A_{85}=(0,2,6,24,29,40,43,55,68,75,76,85)$$

has all $\binom{12}{2}=66$ differences distinct and is feasible as a point mass for every M4 row.

Thus the previously untested k=12 composition-M4 frontier reaches the **near-optimal band** through the true-optimum exclusion cell D=84. This is not yet the statement “the M4 minimum is 85”: this direction did not test D<72, and no monotonicity in D is assumed. It is also not a pair-slot-only result: conditioned rows and $\widehat P$ have positive prices.

The fixed transport of the archived (11,71) checkpoint dual works after integer rounding at D=72..78, then fails exactly at D=79 with minimum -1. The checkpoint is only a search seed; the new k=12 exclusions do not depend on its k=11 certification status. Fresh column generation inside the same row family succeeds at every D=79..84. At D=84, seven complete floating minimizations were needed before the first positive full separation; rounding gives exact minimum 15. **No new row type was needed through D=84.** $C_{\rm tail}$ has zero price in every certificate; $\widehat P$ has positive price in every certificate.

## 1. Rows and the exact dirty-atom reduction

For an ordered ruler $A=(0=x_0<\cdots<x_{11}=D)$ let $R_d(A)$ count pairs at distance $d$. M4 imposes nonnegative expectations of the following left-hand sides, each at most zero:

1. ordinary rows $R_d-1$;
2. two-orientation conditioned rows $\mathbf1\{x_i=a\}(R_d-1)$ and their reflected reindexings;
3. pair rows $R_d+R_e-R_dR_e-1=-(R_d-1)(R_e-1)$ for $d<e$;
4. $C_{\rm tail}=\sum_{2d>D}\binom{R_d}{2}$ and the interior-parallelogram row
   $$\widehat P=\sum_{\substack{0<p<q<r<s<D\\p+s=q+r}}X(p)X(q)X(r)X(s).$$

On a Sidon atom all $R_d\in\{0,1\}$, so the first three families are nonpositive and both support rows vanish. On arbitrary atoms $0\le R_d\le11$, $C_{\rm tail},\widehat P\ge0$.

Let $S(A)$ be a nonnegative integer combination of the free rows, with conditioned rows scored in both orientations. Write $W_c,W_u,W_q$ for the conditioned, ordinary and pair price sums and put

$$B=2W_c+W_u+10^2W_q,\qquad \beta=B+1.$$

The free score satisfies $S(A)\ge-B$: the two conditioned orientations lose at most $2W_c$, ordinary rows at most $W_u$, a pair feature is at least $-10^2$, and quartic features are nonnegative.

Define the endpoint penalty

$$P(A)=\sum_{j=1}^{10}\big[(R_{x_j}-1)+(R_{D-x_j}-1)\big].$$

It is a nonnegative integer, and is itself a fixed nonnegative combination of conditioned rows: in the two orientations, give unit price to the endpoint-distance rows at every interior rank. An atom is called **clean** when $P(A)=0$; otherwise $P(A)\ge1$. Therefore

* on every clean atom, $S+\beta P=S$;
* on every dirty atom, $S+\beta P\ge-B+\beta=1$.

Consequently a complete integer scan with $S\ge m>0$ on all clean atoms proves $S+\beta P\ge\min(m,1)>0$ on **every ordered atom**. Expectation of the left side is positive, while every priced model row has nonpositive expectation, so no feasible law exists. Reflection invariance permits scanning one member of each reflection class.

## 2. Exact results

“Canonical clean” is the number of clean reflection representatives actually scored. $W$ is the free integer weight sum, including quartics but excluding the fixed $\beta P$ penalty. The margin is exactly $m/W$; it is a property of the rounded certificate, not a claim about the exact minimax optimum.

| D | exact clean minimum m | W | margin m/W | canonical clean | nonzero prices | $\beta$ |
|---:|---:|---:|---:|---:|---:|---:|
|72|44|987|$44/987$|60,524,900|358|73,760|
|73|72|987|$24/329$|56,507,400|358|73,760|
|74|49|987|$7/141$|83,175,858|358|73,760|
|75|44|987|$44/987$|102,056,946|358|73,760|
|76|48|987|$16/329$|153,012,960|358|73,760|
|77|37|987|$37/987$|160,442,338|358|73,760|
|78|28|987|$4/141$|227,747,809|358|73,760|
|79|77|1000|$77/1000$|261,495,624|17|47,721|
|80|117|1000|$117/1000$|380,278,078|37|53,598|
|81|21|998|$21/998$|441,447,138|36|54,449|
|82|61|1002|$61/1002$|547,393,224|55|44,090|
|83|22|999|$22/999$|666,050,494|108|52,858|
|84|15|999|$5/333$|944,661,045|164|61,819|

The D=84 full ordered domain has $\binom{83}{10}=2,432,332,329,570$ configurations. The scan visits 1,889,322,090 clean orientations and scores 944,661,045 canonical clean representatives; the analytic penalty covers every other configuration. Its exact minimizer is

$$(0,1,8,15,26,29,32,45,49,72,82,84),$$

whose direct integer score is 15.

All 13 complete integer weight vectors and embedded scans are in `certificate_k12_D72.json` through `certificate_k12_D84.json`. The independent validator re-parses every price, directly recomputes every minimizer score, checks clean/P=0, W, B, $\beta$, total binomial counts, and computes exact `Fraction` margins. Status: `ALL_13_EXACT_CERTIFICATES_AND_MINIMIZERS_PASS`.

## 3. Frozen transport and reweighting record

The exact protocol and its time-stamped amendments are in `PROTOCOL.md`. Floating LP output was used only to discover prices. Each positive claim above comes from a separate full integer scan.

* **D=72..78:** the same nearest-even transport $x\mapsto\operatorname{round}(xD/71)$ of the archived (11,71) checkpoint, rounded with Q=1000, gives 358 positive integer prices. No per-D reweighting was used. The source is only a search seed, not a logical input to the new certificates.
* **D=79:** that fixed transport is **not** a certificate: its exact full minimum is -1 at $(0,3,11,12,19,35,48,53,58,73,75,79)$. One master update gives full separation 0.07758620689655; independent rounding gives m=77.
* **D=80:** the compact D=79 transport first gives exact minimum -60. Two further full minimizations reach full separation 0.11767726204605; rounding gives m=117.
* **D=81:** initial full minimum -0.023; one update reaches 0.02038547610953; exact m=21.
* **D=82:** full minima -0.1302605210, -0.07381647664, -0.01378831629, then +0.06130814919830; exact m=61.
* **D=83:** full minima -0.05489021956, -0.5457450852, -0.1059634171, -0.009191382912, then +0.02076878464840; exact m=22.
* **D=84:** full minima -0.05405405405, -2.0524179215, -0.2392959636, -0.09251965154, -0.07315850212, -0.02657826485, then +0.01483836671863. Exact rounding gives m=15. Negative intermediate floating scores and positive restricted-master gaps are not certificates; all are retained in the logs.

This is evidence against simply extrapolating a dual by coordinate scaling. It is not evidence that M4 fails: fresh nonnegative combinations of the same frozen rows close every cell tested.

The rounded support sizes at D=79..84 are 17, 37, 36, 55, 108, 164. This is a six-point certificate-size measurement, not an exponent or asymptotic budget estimate. The margins are nonmonotone; no trend fit is made.

## 4. Independent enumeration controls

`fast_separator` pre-commits each new mark’s distances to both endpoints. It prunes a branch as soon as an endpoint-pinned distance must be repeated; it does **not** prune merely for an interior collision. At a leaf all distances have been counted exactly once. This enumerates the same clean set while discarding dirty branches earlier.

Controls before the new runs:

| cell | original clean orientations / canonical | fast clean orientations / canonical | common exact result |
|---|---:|---:|---:|
|(8,33)|8,238 / 4,119|8,238 / 4,119|minimum 476|
|(9,43)|108,114 / 54,057|108,114 / 54,057|minimum 650|
|(11,71)|102,237,100 / 51,118,550|102,237,100 / 51,118,550|minimum 112|

At the new (12,72) cell, the original independently coded enumerator scanned the complete domain in 290 seconds and reproduced clean=121,049,800, canonical=60,524,900, the same minimizer, and exact minimum 44. `validate_k12.py` is a separate direct scorer for every advertised minimizer. The D=73..84 certificates have not each received a second full-enumerator replay; their complete fast scans and independent direct minimizer checks are supplied for coordinator reverification.

## 5. Scope and prioritized next experiments

1. **Close the lower band explicitly.** Test D<72 with a stated projection or complete certificates before upgrading the band result to “M4 min-D=85.” No such upgrade is made here.
2. **Test the no-tuning transfer, not just nonnegative reweighting.** Freeze a stripped transport rule on D=72..84, then test it at the next order. The raw nearest-even transports already fail at D=79 and again on later steps, so raw coefficient transfer is not the answer.
3. **Compact and characterize the D=84 dual.** It has 164 priced rows (23 conditioned, 12 ordinary, 128 pair, one $\widehat P$). Remove only weights that are identically redundant on the residual support, and test whether their structural pattern, rather than their raw values, recurs.
4. **Run pair-slot-only at k=12 separately.** This report uses the composition M4 and does not determine the unconditioned ordinary+pair floor.
5. **Do not read the shrinking D=81..84 margins as an asymptotic law.** The next-order held-out certificate and its certificate size are the relevant measurements.

No h(N), prize, priority, uniform-k, or asymptotic claim is made.

## Reproduction and artifacts

```bash
g++ -O3 -std=c++17 -pthread fast_separator.cpp -o fast_separator
g++ -O3 -std=c++17 -pthread composition_separator.cpp -o composition_separator
python3 validate_k12.py
sha256sum -c SHA256SUMS
M3_THREADS=4 ./fast_separator 12 84 exact integer_prices_k12D84cert_Q1000.txt 0
M3_THREADS=4 ./composition_separator 12 72 exact integer_prices_k12D72cert_Q1000.txt 0
```

Core artifacts: `PROTOCOL.md`; `fast_separator.cpp`; `k12_colgen.py`; `make_warm.py`; `transport_certificate.py`; `validate_k12.py`; `validation_summary.json`; the 13 uniform certificates; raw search/exact outputs; and `SHA256SUMS`. The original composition machinery and pair-slot algebra are credited to the prior m3/m4 work cited in the ledger. The k=12 searches, transported/fresh exact certificates, fast endpoint-precommit enumeration, and independent validation in this report are new to m6.
