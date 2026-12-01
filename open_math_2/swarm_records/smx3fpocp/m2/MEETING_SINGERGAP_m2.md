# Singer-gap package audit — small-census numerical replay (m2)

## Outcome and exact scope

**COMPUTATION (m2; named second-worker replay pending).** A fresh construction and unreduced unit enumeration reproduce all 16 eligible Appendix E preferred rows with $q\le 50$. Every printed integer in the columns $q,d^*,n,s,M(q),r,T_{d^*}(r),\varphi(d^*)$ agrees with the replay (16/16 rows, 128/128 printed entries). There is no printed-row correction to propose in this scope.

The replay also establishes the following finite, enumerated facts:

- all 23 prime powers $2\le q\le50$ were constructed, and every resulting $D$ passed the full $(v,k,1)$ ordered-difference test;
- the seven values $q=2,3,5,8,17,27,41$ have prime $v=q^2+q+1$ and no proper projection row; the other 16 supply the Appendix E rows;
- all 48 proper projections in the 16 eligible cases were checked, with no stabilizer or reflection reduction: 3,608 unit projections and 125,976 sorted occupied support points (counted with multiplicity over units);
- $d^*=v/p_{\min}(v)$ is the **unique** proper divisor attaining $M(q)$ in each of these 16 cases;
- $T_{d^*}(r)\ge\varphi(d^*)$ in every case; $T-\varphi=0$ at $q=4$, and all other displayed margins are positive;
- the exact crossing integers $R=\max\{x:T_{d^*}(x)\ge\varphi(d^*)\}$ were computed in order to check the descriptive ratios.

The full 35-page source PDF (SHA-256 `cf51a735fe5a9a23ee70e7e5fa2948114260cca91bc852c1c88b0b20bc02f5a1`) was read first. The requested `pdf_extract` tool is not present in this session, so `pdftotext -layout` produced the complete 1,811-line text in `audit.txt`; both extracted segments were read through page 35.

## Independent method

The implementation is `small_census.py`, uses only the Python standard library, and does not import any census or audit implementation.

1. For $q=p^e$, it constructs a polynomial model of $\mathbb F_q$. A base polynomial is accepted only after exact polynomial gcd tests exclude every possible factor degree at most $e/2$.
2. A cubic defining $\mathbb F_{q^3}$ is accepted only after exhaustive evaluation shows it has no root in $\mathbb F_q$; a cubic with no root is irreducible.
3. A candidate $\alpha$ is accepted only when $\alpha^v\in\mathbb F_q^*$ and $\alpha^{v/\ell}\notin\mathbb F_q$ for every prime $\ell\mid v$. **PROOF:** these are exactly the tests that the image of $\alpha$ in $\mathbb F_{q^3}^*/\mathbb F_q^*$, a group of order $v$, has order $v$.
4. It records the exponents with $\operatorname{Tr}(\alpha^i)=0$, evaluating the trace independently as $a+a^q+a^{q^2}$. Before any projection is used, it checks $|D|=q+1$ and enumerates every ordered pair $x\ne y$ in $D$: each nonzero residue modulo $v$ must occur exactly once as $x-y$.
5. For every proper $d\mid v$ and every unit $u$, it directly sorts $uP$, computes all cyclic forward gaps, and aggregates exact integer histograms. If $r$ is a proposed gap threshold, it independently uses
   $$T_d(r)=\sum_{u\in U(d)}\sum_g(g-r+1)_+.$$
   Consequently $M(q)$ is recomputed as a maximum over **all** proper projections, not inferred from the preferred row.
6. The output `replay_out/small_all_projections.csv` supplies the nonpreferred rows needed for the global-maximum and uniqueness checks.

Different projective generators may unit-dilate the identity support. The replay compares only generator-independent quantities; no identity-gap or canonical-support equality is assumed.

## Exact logarithm and ratio certificates

**PROOF of the certificate formula.** Put $e=\lfloor\log_2 k\rfloor$ and $t=(k-2^e)/(k+2^e)$, so $0\le t<1/3$ and $k=2^e(1+t)/(1-t)$. Thus
$$\log k=e\log2+2\operatorname{atanh}t,\qquad \log2=2\operatorname{atanh}(1/3).$$
For $0\le x<1$, let $A_N(x)=2\sum_{j=0}^{N-1}x^{2j+1}/(2j+1)$. Then
$$A_N(x)\le2\operatorname{atanh}x\le A_N(x)+\frac{2x^{2N+1}}{(2N+1)(1-x^2)},$$
with strict inequalities when $x>0$; at $x=0$ the value and both bounds are zero. Multiplying the resulting bounds for $\log k$ by $d/k$ gives exact `Fraction` bounds for $L=(d/k)\log k$. A ceiling is accepted only when both bounds have the same integer ceiling. One to three series terms suffice for all 16 threshold rows; these are in `small_log_certificates.json`.

For the descriptive decimals, longer exact intervals bound $M/L$ between $M/L_{\rm upper}$ and $M/L_{\rm lower}$, and similarly for $R/L$. Rounding both rational interval endpoints to nine decimal places must give the same integer. Nine terms suffice for both displayed cases:

| $q$ | $R$ | certified $M/L$ | certified $R/L$ | PDF match |
|---:|---:|---:|---:|:---:|
| 16 | 17 | 1.252800308 | 1.120926591 | yes |
| 47 | 5 | 1.219598637 | 1.016332197 | yes |

These certify the displayed values at $q=16,47$, not the PDF's larger-range assertions that these are minima over all 98 rows. The bounding fractions are stored in `small_descriptive_ratios.json`; no floating-point logarithm or ratio is an input.

## Preferred-row replay

Here $M$ is the freshly computed global maximum, $R$ is an additional replay statistic, and `margin` means $T-\varphi$. Commas are omitted to keep every entry machine-readable as an integer.

| q | d* | n | s | M | r | T | phi | R | margin | printed row |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|:---:|
| 4 | 7 | 3 | 4 | 3 | 3 | 6 | 6 | 3 | 0 | MATCH |
| 7 | 19 | 3 | 7 | 8 | 5 | 48 | 18 | 7 | 30 | MATCH |
| 9 | 13 | 7 | 7 | 5 | 3 | 30 | 12 | 4 | 18 | MATCH |
| 11 | 19 | 7 | 9 | 6 | 4 | 42 | 18 | 5 | 24 | MATCH |
| 13 | 61 | 3 | 13 | 20 | 12 | 204 | 60 | 15 | 144 | MATCH |
| 16 | 91 | 3 | 16 | 19 | 16 | 192 | 72 | 17 | 120 | MATCH |
| 19 | 127 | 3 | 19 | 28 | 20 | 342 | 126 | 23 | 216 | MATCH |
| 23 | 79 | 7 | 21 | 15 | 11 | 96 | 78 | 11 | 18 | MATCH |
| 25 | 217 | 3 | 25 | 48 | 28 | 972 | 180 | 36 | 792 | MATCH |
| 29 | 67 | 13 | 24 | 13 | 8 | 150 | 66 | 9 | 84 | MATCH |
| 31 | 331 | 3 | 31 | 62 | 36 | 2892 | 330 | 52 | 2562 | MATCH |
| 32 | 151 | 7 | 31 | 24 | 16 | 690 | 150 | 22 | 540 | MATCH |
| 37 | 469 | 3 | 37 | 84 | 45 | 4644 | 396 | 71 | 4248 | MATCH |
| 43 | 631 | 3 | 43 | 111 | 55 | 7980 | 630 | 88 | 7350 | MATCH |
| 47 | 61 | 37 | 34 | 6 | 5 | 114 | 60 | 5 | 54 | MATCH |
| 49 | 817 | 3 | 49 | 130 | 64 | 12432 | 756 | 98 | 11676 | MATCH |

## Deliberate false certificate and real rejection

`replay_out/false_witness.json` deliberately claims that at $q=4,d=7,u=1$ the residues $1,2,3$ form an empty three-window and hence witness a gap of four. The replayed support is $\{0,1,2,4\}$. The checker rejects the certificate for two independent, actually computed reasons: residues $1,2$ in the alleged window are occupied, and the true maximum gap is three, not four. A control that always returns “match” would fail this test.

**REPAIR:** replace that false gap-four witness with an actual maximum-gap-three successor pair from the replayed support; specifically, in $uP=\{0,1,2,4\}\subset\mathbb Z/7$, the forward pair $4\to0$ has gap three and empty interior $\{5,6\}$.

## Reproduction, grading, and limits

From this member directory:
```sh
python3 -m py_compile small_census.py
python3 small_census.py --out replay_out > replay_run.log 2>&1
sha256sum -c SHA256SUMS
```
The script completed successfully, and a second clean output-directory rebuild by m2 was byte-identical. This is a determinism check, **not** the required independent-worker replay.

**COMPUTATION (m2 only):** every enumerated construction/table result above, with the exact finite scopes stated. **PROOF:** the projective-order test, the no-root cubic test, the gap/T formulas, and the logarithm/ratio bound derivations; code exhaustively executes their finite inputs. **GUESS:** none. **OPEN:** every statement beyond $q=50$, including a uniform logarithmic gap bound and a general preferred-divisor argmax theorem. This report audits numerical census evidence only; it does not audit theorem (A), addendum (B), or the seven repairs, and it makes no $h(N)$ claim.

Artifacts: `small_census.py`; `replay_out/singer_sets.json`; `small_all_projections.csv`; `small_dstar_comparison.csv`; `small_log_certificates.json`; `small_descriptive_ratios.json`; `summary.json`; `constructor.log`; `false_witness.json`; and `replay_run.log`.

NEEDS: named second worker m8 to reconstruct/replay the 48 proper-projection rows with independently written code and post a verdict; until then the census computations remain m2-only and do not count as independently replayed.
FOR THE OWNER: the small Appendix E census and its displayed special ratios are internally consistent under a fresh exact construction, but this is finite evidence only, with no uniform logarithmic conclusion and no upper-bound consequence for $h(N)$.
