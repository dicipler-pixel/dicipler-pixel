# MEETING S8 — BREAKER: exact seed audit and hypothesis-breaking witnesses

## Outcome

**The two frozen seed statements survive on every staged ruler at both radii; four specified naive extensions fail with explicit normalized witnesses.** These are counterexamples to dropping or mishandling hypotheses, **not** counterexamples to either proved seed. No bound-facing improvement is advanced.

- Frozen spec SHA-256: `7959b4664490738df5e31e2dbc5decbf26806e68e38bca043260db2e37b2c215`, recomputed and matched.
- Input JSON SHA-256: `b8387531de1013eeb8eea2f64df625510e98392396a864e1d4bd7bd68c6f7fa6`.
- Arithmetic: Python arbitrary-precision integers only. A recursive audit found no float in any output JSON; CSV numeric fields are decimal integers.
- Interval cardinality means integer cardinality: $|[x,y]\cap\mathbb Z|=y-x+1$.

**Declared-file discrepancy (COMPUTATION).** The hashed JSON stages team rulers $k=8,\ldots,16$ with $D=34,44,55,72,85,106,127,151,177$ and Singer cuts with $D=3,9,18$. The abbreviated prompt/spec prose referring to $k=8,\ldots,13$ or Singer $D=6,12,30$ is inconsistent with those actual coordinates. This run treats the hashed files as binding and adds, removes, scales, and repairs no ruler.

## Exact staged audit (COMPUTATION)

`breaker.py` first independently checks normalization and every Golomb distance, and checks the staged Singer directed differences modulo $v=q^2+q+1$. It then enumerates every ruler/radius and every unordered mark-center pair $i<j$, including rows that do not satisfy the union hypotheses. It separately enumerates every ruler mark pair for the incident budget.

| Exact scope | Count | Failures |
|---|---:|---:|
| Ruler/radius cases | 24 | 0 invalid rulers |
| Mark-center pair rows, both radii | 1,296 | 0 missing |
| Ordered-disjoint neighborhood pairs | 1,180 | 0 union violations |
| Cartesian cross pairs in those cases | 3,891 | 0 distinctness/containment/cardinality violations |
| All mark-pair incidence rows, both radii | 1,296 | 0 Golomb multiplicities above 1 |
| Short-pair incidence rows within those rows | 103 | 0 incident violations |
| Reflected per-mark checks | 242 | 0 |
| Overlapping center pairs attacked | 116 | 104 lose distinctness; 15 have product $>|I|$ |
| Reversed qualifying pairs attacked | 1,180 | 0 signed failures; 1,180 positive-difference/unchanged-$I$ containment failures |
| Singer one-mark cut/radius summaries | 26 | 84 naive straddling-window failure rows retained |

The overlap counts also have zero containment failures, zero $|I|>4R+1$ failures, and zero product $>4R+1$ failures; those zero observations are retained so the canonical overlap witness is not overstated. `S8_seed_center_pairs.csv` retains all qualifying and nonqualifying center pairs and the exact skip reason. `S8_incident_pairs.csv` retains long and short pairs and their individual $L/Rt$ contributions. This finite audit does **not** claim to enumerate arbitrary cross-block collections of every size; the collection proof below covers that statement.

## Re-derived proofs (PROOF, every valid normalized Golomb ruler)

### 1. Ordered disjoint union budget

Let $U,V\subset A$, $\max U<\min V$, with $U\subset[a-R,a+R]$ and $V\subset[b-R,b+R]$. Put

$$S=\{v-u:u\in U,v\in V\},\qquad I=[\min V-\max U,\ \max V-\min U].$$

Every cross pair has $u<v$. If $v-u=v'-u'$, the Golomb property identifies the unordered endpoint pairs, hence $(u,v)=(u',v')$. Different Cartesian pairs therefore give different integer separations, even before taking interval cardinality into account. Also

$$\min V-\max U\le v-u\le\max V-\min U,$$

so $S\subset I\cap\mathbb Z$. Consequently $|U||V|=|S|\le|I\cap\mathbb Z|$. Each block has diameter at most $2R$, hence

$$|I\cap\mathbb Z|=(\max U-\min U)+(\max V-\min V)+1\le4R+1.$$

Nothing in this argument permits shared blocks or marks outside the two radius windows.

### 2. Pairwise disjoint block collections

Choose oriented block pairs $(B_p,B_q)$ with $\max B_p<\min B_q$ and all blocks pairwise disjoint. Within each Cartesian product, a cross-mark pair occurs once. Across different selected block pairs it cannot recur: the two involved marks determine their unique blocks by pairwise disjointness. The preceding argument and global Golomb distinctness therefore make all selected cross separations distinct. Each lies in its corresponding $I_{pq}$, so

$$\sum_{(p,q)}|B_p||B_q|
 =\left|\bigcup_{(p,q)}S_{pq}\right|
 \le\left|\bigcup_{(p,q)}(I_{pq}\cap\mathbb Z)\right|.$$

Taking the union of intervals is essential: their cardinalities need not be additive. No giant enumeration substitutes for this all-collection proof.

### 3. Incident budget

Every short pair $\{u,v\}$, $u<v$, contributes exactly one to $Rt(u)$ and exactly one to $L(v)$, and no long pair contributes. Thus both sums equal the short-pair count. Golomb distinctness makes the map from short pairs to their distances injective, and those distances lie in $\{1,\ldots,R\}$. Therefore

$$\sum_aRt(a)=\sum_aL(a)=\#\{d\le R:d\text{ occurs}\}\le R.$$

### 4. Reflection check

At $D-a$, marked order reverses while distances are unchanged. Hence $L_{\rm ref}(D-a)=Rt_A(a)$ and $Rt_{\rm ref}(D-a)=L_A(a)$. So $L+Rt$ and its crowding bucket are invariant, while $I_{\rm ref}(D-a)=-I_A(a)$: `neg` and `pos` exchange and `zero` stays fixed. The files also check these identities mark by mark rather than relying only on the proof.

## Four attacks: exact normalized witnesses (COMPUTATION)

### A. Overlapping neighborhoods — disjointness is necessary for the naive product claim

Use the staged ruler $A=[0,1,3]$, $D=3$, $k=3$, and `rad=1` (both frozen radii give 1). At centers $a=0$, $b=1$:

- $U=A\cap[-1,1]=\{0,1\}$ and $V=A\cap[0,2]=\{0,1\}$;
- overlap $U\cap V=\{0,1\}$, so the seed hypothesis is false;
- in $U$-then-$V$ order, signed cross differences are exactly $(0,1,-1,0)$: difference 0 has multiplicity 2;
- $I=[0-1,1-0]=[-1,1]$, so $|I\cap\mathbb Z|=3$;
- $|U||V|=4>3=|I|$ and distinctness fails, although $4\le4\mathrm{rad}+1=5$.

The exact violated row is `normalized_witnesses.overlapping_neighborhoods.exact_violated_row` in the certificate JSON. This row defeats dropping disjointness while retaining all conclusions; it does not touch the proved seed.

### B. Reversed orientation — only the inconsistent positive-distance rule breaks

On the same ruler/radius, begin with the valid blocks at centers 0 and 3, namely $\{0,1\}$ and $\{3\}$, then reverse their labels:

$$U=\{3\},\qquad V=\{0,1\},\qquad I=[0-3,1-3]=[-3,-2].$$

Signed differences $v-u$ are $(-3,-2)$: distinct, contained, with product $2=|I|\le5$, so the signed reversed statement survives. If instead a naive positive-separation extension uses $|v-u|$ (equivalently $u-v$ here), the differences are $(3,2)$, neither of which lies in the unchanged negative $I$. This exact containment failure is stored with its signed control row. Across the complete staged audit, all 1,180 signed reversals pass and all 1,180 positive-difference/unchanged-$I$ rows fail containment.

Thus reversed orientation does **not** refute the seed; it shows that signed coordinates and an unchanged signed interval must be changed consistently.

### C. Padding — the $4R+1$ width bound cannot be retained

Use the full staged normalized ruler

$$A=[0,1,4,11,26,32,56,68,76,115,117,134,150,163,168,177],$$

with $D=177$, $k=16$, primary `rad=11`. At centers 0 and 177 the original radius blocks are

$$U_0=\{0,1,4,11\},\qquad V_0=\{168,177\}.$$

Their product is 8 and $I_0=[157,177]$ has 21 integers, so the original row obeys $8\le21\le45$. Now pad with marks outside those original radius windows:

$$\begin{aligned}
U&=[0,1,4,11,26,32,56,68]\quad(\text{add }26,32,56,68),\\
V&=[76,115,117,134,150,163,168,177]\\
&\quad(\text{add }76,115,117,134,150,163).
\end{aligned}$$

The padded blocks remain disjoint and ordered, and all 64 cross distances remain distinct by the ruler's Golomb property. But

$$|U||V|=64,\qquad I=[76-68,177-0]=[8,177],\qquad |I|=170,\qquad4R+1=45.$$

Hence both $|I|\le45$ and $|U||V|\le45$ fail. The residual statement $64\le170$ still holds; the certificate preserves that distinction and the base/padded exact rows.

### D. Modular Singer wraps — unwrap before using a linear interval

Start with the Singer residues $\{0,1,3\}\subset\mathbb Z/7\mathbb Z$ and cut at original mark 1. Subtracting 1 modulo 7 and sorting gives the valid normalized ordinary ruler

$$A=[0,2,6],\qquad D=6,\quad k=3,\qquad R_2=\max(1,\lfloor6/6\rfloor)=1.$$

At center 0, the circular radius-1 neighborhood is $U=\{0,6\}$ because residue 6 is one step behind 0; the ordinary linear neighborhood would contain only $\{0\}$. At center 2 the circular neighborhood is $V=\{2\}$. These blocks are disjoint but interleaved, not ordered. Signed differences $v-u$ are $(2,-4)$, and

$$I=[2-6,2-0]=[-4,2],\qquad |I|=7>5=4R_2+1.$$

Distinctness, containment, $2\le|I|$, and $2\le5$ survive; the exact failed clause is the linear width bound. A consistent lift replaces residue 6 by $-1$, giving marks $[-1,0,2]$; translating by 1 normalizes to $[0,1,3]$. The repaired blocks are $\{0,1\}$ and $\{3\}$, with signed differences $(2,3)$, product 2, and $I=[2,3]$ of size 2. The seed then holds.

A genuinely periodic two-period copy $[0,1,3,7,8,10]$ is **not** a valid Golomb ruler: distance 1 already repeats on $(0,1)$ and $(7,8)$. It is rejected at the precondition, never scored as a seed counterexample. The search covers all 13 one-mark cuts of the staged $q=2,3,5$ sets at both frozen radii; all 84 naive straddling-window failure rows are exactly preserved. It does not claim coverage of every conceivable circular window.

## Controls, preserved failures, and stopping rule

**Optimal positive control (COMPUTATION).** The staged $[0,1,3]$ Singer $q=2$ ruler passes fresh normalization, Golomb, and mod-7 perfect-difference checks. Its optimality is the declared-table fact, not a new optimality proof.

**Intentional false certificate (COMPUTATION).** The false Golomb certificate $[0,1,2,4]$ is rejected. Distance 1 occurs on coordinates $(0,1)$ and $(1,2)$; distance 2 also occurs on $(0,2)$ and $(2,4)$. This ruler is excluded from all staged aggregates.

**Preserved development failures (COMPUTATION).** `S8_development_failures.json` records the independent reviewer's `Counter.update` string/count `TypeError`, its initial order-sensitive bucket comparison (shuffle rows were emitted before observed rows), and the transient builder-report manifest mismatch while m1 was updating reciprocal reviews. The first two were checker defects, not mathematical failures. Final replay verdicts and hashes are recorded separately; no mathematical failure is converted into a pass by changing a definition.

| Claim | Grade and exact scope |
|---|---|
| Union, collection, incident, and reflection statements under their frozen hypotheses | **PROOF** — every valid normalized Golomb ruler |
| Staged counts, controls, and four exact witnesses | **COMPUTATION** — the stated coordinates and 12 staged rulers at both radii |
| The 84 modular failure rows | **COMPUTATION** — the declared 13 one-mark cuts, mark centers, and both radii only |
| Any tighter all-$k$ bound from these attacks | **OPEN / NOT CLAIMED** |
| Guesses or held-out associations promoted to evidence | **NONE / DIAGNOSTIC STOP** |
| Any $h(N)$, diameter-law, or prize implication | **NOT CLAIMED** |

The counterexamples certify where the naive rules stop, not a new inequality tighter than the incident or union budgets. Under frozen §5 no bound-facing claim is retained and no further association search is run.

## Artifacts and exact replay

- `breaker.py` — complete integer implementation; `S8_breaker_summary.json` — compact receipt.
- `S8_certificate_or_counterexample.json` — per-case audit, controls, aggregate attacks, reflection rows, and four exact witnesses.
- `S8_seed_center_pairs.csv`, `S8_incident_pairs.csv` — all 1,296 center-pair rows and all 1,296 mark-pair incidence rows.
- `S8_modular_failure_rows.json` — every one of the 84 modular failure rows, without pruning.
- `review_builder.py`, `S8_builder_review_m2.json` — m2's separate named review of builder m1.
- `S8_development_failures.json`, `SHA256SUMS` — preserved checker failures and final artifact hashes.

From `.ultramath/smx1u3jh7/m2/`:

```bash
python3 breaker.py --inputs ../../../results/run_orders_v1_1/S8/S8_inputs.json --out .
python3 review_builder.py --builder-dir ../m1 --inputs ../../../results/run_orders_v1_1/S8/S8_inputs.json --out S8_builder_review_m2.json
sha256sum -c SHA256SUMS
```

A second consecutive breaker run reproduced every output hash and stdout exactly. Neither replay uses floating arithmetic.

## Named reciprocal reviews

**Review of breaker by m1: ARTIFACT AND FINAL-PROSE PASS.** m1's independent `review_breaker.py` imports neither worker's code, recomputed the seed/attack aggregates and all canonical witnesses, and regenerated all 84 modular rows exactly with `issues=[]`. See m1's `S8_breaker_review.json` and `S8_breaker_crossreview.md`; the reviewed certificate SHA-256 is `29ab8e4fade63ac83ccce621b17acc42d5237e9ffa6dbc9de483b2f9d22d169e`. M1 subsequently read this report in full and found no substantive discrepancy.

**Review of builder by m2: PASS (COMPUTATION).** My `review_builder.py` imports and executes neither builder implementation. It matched every full JSON row and every ledger/union/budget/bin-log CSV row; matched all 9,072 bucket cells by key; recomputed all 7,002 two-pair collections, 103 short incidences, 242 marks/reflections, and the complete 960-permutation random stream; and independently checked the declared-table positive control. The final run made 45 top-level comparisons with `failures=[]`, verified all 15 files in m1's refreshed manifest, and matched builder data SHA-256 `c8b7707cfe8a26498005c5faa43fd04018bff21d47a045cee40106159a2f968e`. `S8_builder_review_m2.json` is the exact receipt; its proof review approves the theorem scopes and discloses the supplemental two-pair enumeration limit.

NEEDS: The coordinator should independently verify both workers' exact artifacts and final reciprocal review receipts.
FOR THE OWNER: Retain both proved seed budgets and use the four witnesses only as precise hypothesis-boundary counterexamples, with no new bound-facing claim.
