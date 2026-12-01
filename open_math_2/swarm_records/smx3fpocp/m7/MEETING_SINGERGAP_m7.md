# Hostile audit of repair package (C)

**Worker:** m7  
**Document:** *Erdős 30: Singer-gap proof audit and exact census*, 30 November 2026. The full 35-page PDF was extracted and read before the checks.  
**Audited items:** the seven repairs specified for direction (d7), plus the PDF's additional preferred-divisor repair and the staged holdout rulers.

## Verdict and status

**All seven specified repairs survive independent checking.** I found no false counterexample or incorrect gcd-stratum formula. Three qualifications matter:

1. The gap-packing lower bound itself is valid; what fails is treating an extremal gap-value list as a certificate that all consecutive-block/pair constraints can be met.
2. Unit labels such as $u=1,4$ in the $q=7$ example depend on the primitive-generator coordinate. The printed support itself gives exactly the printed values $18,20$, so there is no numerical error.
3. The holdout Singer records are genuine cyclic difference sets and integer Sidon cuts, but **none of the ten recorded wrap cuts is a maximum cyclic gap**. This is not a defect in an arbitrary-cut ruler file; it bars using those diameters as maximum-gap witnesses.

The general assertions below are graded **PROOF** only with the displayed hypotheses. Finite machine results are **COMPUTATION** with their exact finite domains, not asymptotic evidence. A second-worker receipt is required before those computations are counted as independently replayed; see the status section near the end. **No GUESS is used. The uniform logarithmic bound and every upper-error $h(N)$ assertion remain outside this audit.**

### Input identities

- PDF SHA-256: `cf51a735fe5a9a23ee70e7e5fa2948114260cca91bc852c1c88b0b20bc02f5a1`.
- Holdout SHA-256: `6536962c9fd9e24ba0688d40f37db3b944969d1e91988724659ccdd8d2802297`.
- All arithmetic in `audit_c.py` and the result tables is exact integer arithmetic. There are no floating-point operations.
- `audit_c.py` constructs fresh finite fields and Singer trace-zero sets for $q=4,7,9,16,32,243$, verifies the projective-order test directly, and then rechecks every nonzero ordered difference modulo $v=q^2+q+1$.

## 1. Support size: the fiber hypothesis is essential — VALID

**PROOF — all $(v,k,1)$ Singer difference sets and all proper projections.** Let $f(x)=\#\{a\in D:a\bmod d=x\}$, $n=v/d$, $k=q+1$, and $s=\#\{f>0\}$. Projection of the difference-set property gives
$$
A_f(0)=q+n,\qquad A_f(t)=n\quad(t\ne0),
$$
and therefore
$$
\sum_x f(x)=k,\qquad \sum_x\binom{f(x)}2=\frac{n-1}{2}.
$$
Since $j-1\le\binom j2$ for every integer $j\ge1$, with equality throughout the occupied fibers exactly when every $j\le2$,
$$
s=k-\sum_{f(x)>0}(f(x)-1)\ge k-\frac{n-1}{2}.
$$
Thus $s=k-(n-1)/2$ is equivalent to the all-occupied-fibers-size-at-most-two condition, not a general identity.

**COMPUTATION — six independently constructed Singer sets, each fully difference-checked.**

| $q$ | $d$ | $n$ | actual $s$ | naive formula | largest fiber | explicit colliding fiber modulo $d$ |
|---:|---:|---:|---:|---:|---:|---|
| 4 | 7 | 3 | 4 | 4 | 2 | $7,14$ |
| 7 | 19 | 3 | 7 | 7 | 2 | $19,38$ |
| 9 | 13 | 7 | 7 | 7 | 2 (three doubles) | $1,27$; $3,81$; $9,61$ |
| 16 | 39 | 7 | **15** | **14** | 3 | $117,195,234$ |
| 32 | 151 | 7 | **31** | **30** | 3 | $151,302,604$ |
| 243 | 4561 | 13 | **241** | **238** | 4 | $0,4561,13683,41049$ |

At $q=32$, one triple and thirty singleton fibers account for $33$ points and $s=31$. At $q=243$, one quadruple and 240 singletons account for $244$ points and $s=241$. These are precisely the reported failures. Coordinates are recorded in `audit_c_results.json`; exact summary rows are in `exceptional_projections.csv`.

**REPAIR:** state the collision-sum identity first and impose maximum occupied fiber $\le2$ before using the equality.

## 2. Flat autocorrelation belongs to $f$, not $1_P$ — VALID

**PROOF — general projected Singer scope.** The identities for $A_f$ above are not identities for $A_P$ in general. Since $1_P(x)\le f(x)$, one only has the universal support cap $A_P(t)\le n$ for $t\ne0$. The Fourier statement follows from the same identities: at every nonzero frequency,
$$
|\widehat f(\xi)|^2=q+n+n\sum_{t\ne0}\chi_\xi(t)=q,
$$
whereas no corresponding constant-magnitude assertion for $\widehat{1_P}$ follows.

For any radius $r$, $C_u(a)=\sum_{i=0}^{r-1}f(u^{-1}(a+i))$ satisfies
$$
\sum_a C_u(a)=kr,\qquad \sum_a C_u(a)^2=(q+n)r+nr(r-1)=qr+nr^2.
$$
This translation-averaged multiset moment is unit-independent. Spatially located support-window moments need not be.

**COMPUTATION — exact $q=7,d=19$ checks.** For the report's explicit support
$$P=\{0,8,10,12,13,15,18\},\qquad f=1_P+\delta_0,$$
and $N_u(a)=|uP\cap\{a,a+1\}|$, direct summation returns
$$
\sum_a N_1(a)^2=18,\qquad \sum_a N_4(a)^2=20.
$$
The printed support is a unit relabeling of my fresh construction (multipliers $10,13,15$ all work). My own coordinates return the same two values $18,20$ over the 18 units, but the value $20$ occurs at different unit labels; this is expected coordinate dependence. Separately, all **360** unit/radius cells verify the two multiset moment formulas above.

**REPAIR:** quantify quadratic invariance as translation-averaged forms in $f$; never infer it for the support indicator or for point/local quadratic statistics.

## 3. Gap-value packing is strictly weaker than full pair capacity — VALID, WITH SCOPE CARE

**PROOF — general cyclic support scope.** A gap is one ordered support difference, so each positive gap value has multiplicity at most $n$. This justifies the packing lower bound. Consecutive blocks of length $2,3,\ldots$ are also ordered differences, and all their events compete for the same per-distance capacity. Consequently feasibility of a list under the gap-value cap does not imply feasibility under the full pair constraints.

**COMPUTATION — deliberate small logical witness, not a Singer example.** Take
$$P=\{0,1,3,6\}\subset\mathbb Z/10\mathbb Z.$$
Its cyclic gaps are $1,2,3,4$, each occurring once, so the gap-value cap with $n=1$ passes. Nevertheless
$$A_P(3)=A_P(5)=A_P(7)=2,$$
so the full nonzero-difference cap $n=1$ fails. The exact difference table is in `audit_c_results.json` under `gap_relaxation_toy_witness`.

This witness proves the logical distinction only. It is not a substitute for the asymptotic $3/2+\varepsilon$ theorem audited in direction (d1), and this report does not reprove that theorem.

**REPAIR:** call packing a relaxation and a valid lower-bound device, not a completion theorem or a ceiling for all pair information.

## 4. Frobenius order and full support stabilizers — VALID

**PROOF — every $d\mid v$.** From $q^3-1=(q-1)v$ follows $q^3\equiv1\pmod d$, hence
$$\operatorname{ord}_d(q)\mid3.$$
If $d>3$, the order is exactly three: order one would imply
$$d\mid\gcd(q-1,q^2+q+1)\mid3,$$
and order two is excluded by divisibility of three. If $d=3$, then $q\equiv1\pmod3$ and the order is one.

For the trace-zero Singer construction, Frobenius trace invariance gives $pD=D$ and $qD=D$. After projection,
$$\langle p\bmod d\rangle\subseteq\operatorname{Stab}(f)\subseteq\operatorname{Stab}(P).$$
Thus $\operatorname{ord}_d(p)$ divides $3m$ when $q=p^m$; divisibility is all that is forced. The entire stabilizer need not be generated by $p$.

**COMPUTATION.**

- $q=4,d=7$: $\operatorname{Stab}(P)=\{1,2,4\}$, size $3$, whereas $3m=6$; $\operatorname{ord}_7(4)=\operatorname{ord}_7(2)=3$.
- $q=9,d=13$: $\operatorname{Stab}(P)=\{1,3,4,9,10,12\}$, size $6$, while $\operatorname{ord}_{13}(3)=3$ and $\operatorname{ord}_{13}(9)=3$.
- Additional computed orders $(q,d;\operatorname{ord}_d(p),\operatorname{ord}_d(q))$ are $(16,39;12,3)$, $(32,151;15,3)$, and $(243,4561;15,3)$.

**REPAIR:** distinguish $\langle p\rangle$, $\operatorname{Stab}(f)$, $\operatorname{Stab}(P)$, and stabilizers modulo translation; never assert size $3m$ universally.

## 5. The empty-window indicator requires support or a correction — VALID

**PROOF — every finite support.** The Boolean empty-window expression is
$$
\prod_{i=0}^{r-1}\bigl(1-1_P(a+i)\bigr).
$$
Replacing $1_P$ by $f$ is not Boolean at a collision: $1-f=-1$ when $f=2$. Already at $r=1$,
$$
\sum_a(1-1_P(a))=d-s,\qquad \sum_a(1-f(a))=d-k,
$$
which differ whenever a collision exists. A character expansion of a weighted $f$-product is therefore a different statistic unless multiplicity corrections are supplied. Its nonzero off-diagonal coefficient is $n$, not an unqualified $k^2/d$ replacement.

For support correlations at prime $d$ and $t\ne0$, unit dilation averages the nonzero support differences transitively:
$$
\frac1{d-1}\sum_{u\in U(d)}A_{uP}(t)=\frac{s(s-1)}{d-1},
$$
again not a universal $k^2/d$ expression.

**COMPUTATION.** At $q=7,d=19$, $d-s=12$ but $d-k=11$; at the double fiber the one-factor product $1-f$ is $-1$. The direct gap identity
$$W_\ell(Q)=\sum_{g\text{ gap of }Q}(g-\ell)_+$$
was also checked for every nonempty support with $2\le d\le8$, every unit, and every $1\le\ell\le d$.

**REPAIR:** use $1_P$ for emptiness, or expand the actual support correlations; reserve the flat spectrum for the explicitly weighted $f$ statistic.

## 6. Unit-covering dual: gcd strata are necessary and correct — VALID

**PROOF — every nonempty $P\subset\mathbb Z/d\mathbb Z$.** Let $B_t=\{u\in U(d):t\in uP\}$. For any interval $I$, the exact tautology is
$$
\exists u\in U(d):uP\cap I=\varnothing
\quad\Longleftrightarrow\quad \bigcup_{t\in I}B_t\ne U(d).
$$
No independence or randomness is involved.

For $t\ne0$, put $g=(t,d)$, $m=d/g$, and
$$P_g=\{p/g\bmod m:p\in P,(p,d)=g\}.$$
Only this stratum can solve $up=t\pmod d$. Reduction $\rho_m:U(d)\to U(m)$ is surjective by CRT, with equally sized fibers of size $\varphi(d)/\varphi(m)$. Consequently
$$
B_t=\rho_m^{-1}\bigl((t/g)P_g^{-1}\bigr),\qquad
|B_t|=\frac{\varphi(d)}{\varphi(m)}|P_g|.
$$
At zero, $B_0=U(d)$ if $0\in P$ and $B_0=\varnothing$ otherwise.

**COMPUTATION — advertised finite domains independently rerun.**

| Check | Exact scope | Cells | Result |
|---|---|---:|---|
| Singleton congruence/direct vs (D2) | every $2\le d\le45$, all $p,t$ | **31,394** | PASS |
| (D1), every support/window | every nonempty $P$, $2\le d\le8$, all starts,lengths | **25,901** | PASS |
| (D2), every support/residue | same supports, every $t$ | **3,549** | PASS |
| (D1), reconstructed Singer supports | $q=4,7,9,16$, every proper $d$, start,length | **11,116** | PASS |

In the highlighted example $d=9,P=\{3\},t=3$, direct enumeration gives $B_3=\{1,4,7\}$. Here $g=3,m=3,P_g=\{1\}$, and the formula selects precisely the units reducing to $1$ modulo $3$.

**REPAIR:** never write $tP^{-1}$ without first separating zero and every nonunit gcd stratum.

## 7. Ramanujan divisor-count bound is false; the repair is exact — VALID

**PROOF.** The exact evaluation is
$$c_d(t)=\sum_{e\mid(d,t)}e\,\mu(d/e)
=\mu(d/g)\frac{\varphi(d)}{\varphi(d/g)},\qquad g=(d,t).
$$
The corrected bound $|c_d(t)|\le g$ follows because, with $h=d/g$,
$$
\frac{\varphi(gh)}{g\varphi(h)}
=\prod_{\ell\mid g,\ \ell\nmid h}(1-1/\ell)\le1.
$$
No divisor-count bound $\tau(d)$ follows.

**COMPUTATION — exact integer formulas.** Since $(91,13)=13$, the divisors in the sum are $1,13$, and
$$c_{91}(13)=1\cdot\mu(91)+13\cdot\mu(7)=1-13=-12,$$
whereas $\tau(91)=4$. Both exact formulas and the gcd bound were independently compared in all **125,250** cells $1\le n\le500$, $0\le t<n$.

**REPAIR:** replace $\tau(d)$ by the gcd bound, or use the exact closed form when more precision is required.

## Additional PDF repair: divisor refinement, not automatic argmax — VALID

**PROOF.** If $d_1\mid d_2\mid v$, every unit modulo $d_1$ lifts to a unit modulo $d_2$. An empty interval in the smaller projection lifts to an empty interval in the larger one, so $M_{d_1}\le M_{d_2}$. A global maximizer therefore occurs among maximal proper divisors. Nothing in this argument compares incomparable maximal proper divisors. **REPAIR:** use the census for its finite argmax claim; a uniform preferred-divisor theorem remains **OPEN**.

## Staged holdout audit

**COMPUTATION — exact file scope only.**

- All **20/20** rows (10 Bose and 10 Singer) have the declared cardinality and diameter and pass integer Sidon uniqueness of positive differences.
- All **10/10** Singer rows, rewrapped modulo $v=q^2+q+1$, are full cyclic $(v,q+1,1)$ difference sets.
- Across every proper $d>1$ in those ten Singer rows (**20 projections**), the complete $A_f$ identities, collision-sum identity, support relation, and $A_P(t)\le n$ cap pass.
- The file contains none of the exceptional small moduli $7,13,19,39,151,4561$ and does not address $d=9$ or $c_{91}(13)$. It therefore supplements, but cannot independently establish, those repair witnesses.

| $q$ in Singer holdout | recorded wrap gap | actual maximum cyclic gap |
|---:|---:|---:|
| 19 | 6 | 65 |
| 23 | 1 | 84 |
| 29 | 1 | 76 |
| 31 | 40 | 121 |
| 37 | 46 | 157 |
| 41 | 1 | 237 |
| 43 | 30 | 187 |
| 47 | 73 | 218 |
| 53 | 1 | 247 |
| 59 | 1 | 198 |

**REPAIR:** if a maximum-gap construction is wanted, recut at the actual maximum gap; do not silently identify `D` in this file with $v-M+1$ or infer a maximum-gap statistic from an arbitrary cut.

## Deliberate false certificate — included and caught

`false_witness.json` deliberately certifies $B_3=\{1\}$ for $d=9,P=\{3\},t=3$. The real unit-congruence check rejects it because the actual set is $\{1,4,7\}$. This tests precisely the CRT-fiber omission that the gcd repair prevents. The same caught witness is recorded in `audit_c_results.json`, and the Ramanujan checker separately rejects $|c_{91}(13)|\le4$.

## Reproduction and second-worker status

Run, from this directory:
```bash
python3 audit_c.py
python3 make_tables.py
sha256sum -c SHA256SUMS
```
The completed first-party log is `audit_c_run.log`; full sets, field polynomials, generators, witnesses and counters are in `audit_c_results.json`; exact compact tables are the four CSV files.

**REPLAY STATUS: PARTIAL PASS.** m8's independently written `second_replays_more.py` expressly imports no m7 code. Its receipt `../m8/second_replays_more.json` passes the singleton gcd-stratum congruences (31,394), all-support (D1) windows (25,901), $d=9$ witness and false-certificate rejection, Ramanujan formulas/bound (125,250 cells), and the holdout's 20 integer Sidon rows, ten cyclic difference sets and 20 projection identities. m2's separate constructor and `replay_out/small_all_projections.csv` independently corroborate the support sizes at $q=4,7,9,16,32$.

The receipt does **not** yet cover the fresh field certificates as a whole, $q=243$, the two stabilizer sets, the $q=7$ moment calculations, the general-support (D2) and Singer-window enumerations, the packing toy, or the holdout maximum-gap table. Those remain first-party **COMPUTATION — replay pending**, not independently replayed facts. The **PROOF** labels rest on the explicit mathematical arguments, not on machine coverage.

NEEDS: Residual independently coded replay from m8 or m2 for the field/stabilizer/$q=243$ and moment witnesses, the remaining dual/window checks, packing toy, and holdout maximum-gap table; the passed m8 scopes need no further calculation.
FOR THE OWNER: All seven (C) repairs check out, including $s=31$ at $q=32$, $s=241$ at $q=243$, both stabilizer exceptions, $B_3=\{1,4,7\}$, and $c_{91}(13)=-12$; retain the qualifications on packing, coordinates, and holdout cuts, and make no logarithmic or $h(N)$ prize claim.
