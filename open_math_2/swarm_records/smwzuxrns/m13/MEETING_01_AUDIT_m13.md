# MEETING-01 audit — m13 — Operator-First Atlas mining

28 November 2026. Front 12. Method: read, dwell, make a loose generalization, then stop when the analogy loses its hypotheses. No apply/refute ledger is used.

## Bottom line

Two results are worth keeping.

1. **The card corpus itself needs a source correction (COMPUTATION).** `atlas_cards_v5.json` is not a complete extraction of the card bodies: 170 of its 211 bodies stop at exactly 2,000 characters. Forty-one omit the `Witness` section and seven omit `Why it holds`; all 211 have `grade = "?"` and `hero = "?"`. The full card bodies are in `results/atlas_cards.txt`, and the clean metadata are in `results/atlas_web_v5.json`. Mining only the JSON would discard exactly the proof/witness material needed for an audit.
2. **The strongest live mechanism is position-sensitive information beyond a distance histogram (COMPUTATION, small exact cells).** At six marks and diameter 14, two configurations have precisely the same distance-load vector, hence the same value on every unconditional slot row, but one has $U=0$ and the other $U=2$. This independently exhibits the information captured by the GPT Cycle-2 $U$ statistic. It does not establish a new bound or a new uniform rule.

The other useful cards mostly impose discipline: a finite margin is not an asymptotic exponent; a finite moment list needs a closure theorem; a local record need not determine a joint future; and an equality of objective values is not support recovery. Several tempting transfers are redundant or unnecessary and are recorded as such rather than forced into new experiments.

## 0. Scope and grade convention

- **COMPUTATION** below means code run in this VM, with raw output in `atlas_checks.out`. Counts are exhaustive only over the stated finite set.
- **PROOF** means a self-contained algebraic argument in this report, restricted to the stated hypotheses. The exact SymPy examples are checks, not substitutes for those arguments.
- **GUESS** means a methodological analogy or a proposed question. It is not a mathematical implication for rulers.
- Atlas `T/V/D/C/H` grades are source labels, not my grades. I did not re-run the Atlas's knot, physics, or random-matrix witness suites. I checked only the identities and examples explicitly listed below.
- The current Rule R, v7, and Cycle-2 certificates were read only to locate live mechanisms. They were not re-verified on this front.

## 1. Source-integrity audit

### 1.1 What reconciles (COMPUTATION)

The script parsed all 211 full-text sections and joined them to the web metadata. It verified:

- 211 cards, with source grades $T=153$, $V=34$, $D=6$, $C=10$, $H=8$;
- 37 internal and 174 crossing cards, 53 occupied stratum joins, and 638 links;
- every card route and grade label; `D` corresponds to the full-text label `derived`;
- every hero string after ignoring extraction whitespace (the visible differences are mathematical spacing in B176 and B198);
- unique, in-range link triples and `have = [1,…,211]`.

Artifact hashes, sizes, and raw checks are in `atlas_checks.out`. `atlas_inventory.tsv` has one row for every card, including its full-text line span and JSON truncation flags.

### 1.2 Correction list (COMPUTATION)

1. Change any operational description of `atlas_cards_v5.json` from “all card bodies” to “card-body prefixes, at most 2,000 characters.” Use `atlas_cards.txt` for full bodies.
2. Join `atlas_web_v5.json` when a clean grade or hero is needed; the cards JSON contains placeholders for both fields.
3. Do not present “196 unopened” as a machine-derived property of these artifacts. Neither file has an opened/read status field. The count may be a historical labour estimate, but it is not reproducible from the corpus. The same `MASTER_PLAN.md` also names B63 in its triage discussion, so any exact opened count needs a curated definition.
4. Preserve the full-text source in any future extraction test. A body ending in the middle of `Why it holds` or `Witness` is a truncation, not evidence that the card has no proof or control.

These are reproducibility corrections, not criticisms of the mathematical content of the cards.

## 2. First dwelling: margins, finite panels, and the instrument

Cards B20, B52, B168, B169, B182, and B209 reward being read together.

### 2.1 Better precision does not remove structural collinearity (PROOF; B20's linear-algebra scope)

For a design matrix $J$ and diagonal precision vector $\sigma$, let $F_\sigma=J^T\Sigma^{-2}J$. For $s>0$,

$$F_{s\sigma}=s^{-2}F_\sigma,\qquad C_{s\sigma}=F_{s\sigma}^{-1}=s^2C_\sigma.$$

Thus every correlation $C_{ab}/\sqrt{C_{aa}C_{bb}}$ is unchanged. The script checks this exactly on a rational $3\times2$ example with $s=7$. It does not check the Atlas's particular screening-yield fit.

**Loose generalization (GUESS).** If two dual directions or two explanatory parameters are structurally indistinguishable, smaller floating residuals do not create the missing row. This is a reason to separate solver accuracy from model inadequacy. It is not a proof that Rule R has any such parameter collinearity.

### 2.2 A margin is a diagnostic, not the decision (PROOF about the current LP; B52/B182/B209 are analogies)

The current `colgen.py` normalizes prices by $\sum p=1$ and maximizes the minimum configuration score. Under $p\mapsto\lambda p$ with $\lambda>0$, the minimum score scales by $\lambda$, while feasibility or infeasibility of the underlying row model does not change. The exact integer verifier checks certificates already rescaled to the convention “minimum score at least 1.” The decision therefore must remain the exact feasible/infeasible certificate, not the numerical size of $t$.

B182 supplies an exact model in which eventual exit differs at $b=0$ from every $b>0$, although finite-time readings can be arbitrarily close. The script checks its Laplace-transform identities:

$$\widehat F(s)=\frac{\kappa(s+b)}{s^2+(\kappa+a+b)s+\kappa b},\qquad
\widehat F(0)=1\quad(b>0),$$

with mean $(1+a/b)/\kappa$, while direct substitution at $b=0$ gives limiting total $\kappa/(\kappa+a)$. This proves only that model's noncommuting limits. Its loose reading here is that a shrinking finite margin does not identify the limiting discrete decision.

B209 adds a complementary stop: saturation depends on direction as well as scalar size. In Rule R terms, the dual support and active configurations are objects to inspect; a scalar margin alone does not explain mechanism. B168/B169 similarly warn against treating values obtained at different $k$ as repeated samples from one stationary measurement law.

**Discipline, not a Rule R result (GUESS).** Keep raw margins and their $\sum p=1$ normalization beside any analysis, but do not fit an exponent to them or infer the next cell. The fixed Rule R kill condition remains exact feasibility at the decisive cell.

## 3. Second dwelling: what the old record cannot see

Cards B106, B108, B110, B114, B202, B206, and B211 form the strongest connection to the current row mechanisms.

### 3.1 An exact ruler example: equal slot records, different $U$ (COMPUTATION)

For $0,D\in A$, write $N_d$ for the number of unordered pairs at length $d$. The GPT Cycle-2 statistic is

$$U(A)=\sum_{d=1}^{D-1}\bigl(\mathbf1_{d\in A}+\mathbf1_{D-d\in A}\bigr)(N_d-1).$$

The script exhaustively enumerated reflection-canonical six-mark configurations for every integral $D=5,\ldots,14$. The first distance-multiset class containing both a zero-$U$ and a positive-$U$ atom occurs at $D=14$:

| atom | repeated loads | $(U_L,U_R,U)$ |
|---|---|---|
| $(0,1,3,8,10,14)$ | $N_2=N_7=2$, all other $N_d\le1$ | $(0,0,0)$ |
| $(0,1,7,9,11,14)$ | same full load vector | $(1,1,2)$ |

Their complete common vector, indexed by $d=0,\ldots,14$, is

$$(0,1,2,1,1,1,1,2,1,1,1,1,0,1,1).$$

Consequently every unconditional atom score $N_d-1$ agrees on these two configurations. Their $U$ values do not. Structurally, the repeated length 7 touches both endpoints in the second atom; in the first, both repetitions are hidden from the endpoint indicators.

This is a complete finite computation, not an illustration sampled from a larger search. It makes B202's “the aggregate is blind to direction” and B106's “a finer record splits a merged census” concrete on actual rulers. It also confirms, independently of the larger Cycle-2 search, why $U$ is not merely a scalar function of the distance histogram.

A second exact computation at $D=17$ found eight oriented six-mark Sidon rulers, four reflection classes, and three distance-multiset classes. The one homometric pair is

$$(0,1,4,10,12,17)\quad\text{and}\quad(0,1,8,11,13,17),$$

with load 1 at distances $1,\ldots,13,16,17$ and zero at 14 and 15. Both have $U=0$. This control prevents an overreading of the $D=14$ example: position-sensitive statistics can distinguish records without that distinction having any adverse significance for genuine rulers.

### 3.2 Splitting $U$ by endpoint does not strengthen its zero row (PROOF, all anchored integral configurations)

Define

$$U_L=\sum_{d=1}^{D-1}\mathbf1_{d\in A}(N_d-1),\qquad
U_R=\sum_{d=1}^{D-1}\mathbf1_{D-d\in A}(N_d-1).$$

Then $U=U_L+U_R$. If $d\in A$, the pair $(0,d)$ forces $N_d\ge1$; if $D-d\in A$, the pair $(D-d,D)$ forces $N_d\ge1$. Hence $U_L,U_R\ge0$ term by term. Therefore

$$\mathbb E[U]=0\quad\Longleftrightarrow\quad \mathbb E[U_L]=\mathbb E[U_R]=0.$$

So merely replacing the zero-$U$ row by its two endpoint components adds no strength. Directed, positively priced versions could be different rows, but that is a **GUESS** requiring a finite test, and full one-mark-conditioned budgets already imply the necessary endpoint constraints. B202 is a prompt to check directionality, not a licence to claim an improvement.

### 3.3 Joint and higher-order records (B108/B110/B114/B206)

The script verifies B108's exact two-state example: both one-site reduced states are $I/2$, while the later imbalances are $\pm\sin(2gt)$. It also verifies B206's two cosine lists with identical first overlap but different higher records, and the triple projector traces $(1\pm i)/4$.

The careful generalization is **GUESS**: when one-mark or pairwise records leave two joint laws indistinguishable, inspect a low-degree joint functional before adding more copies of the old rows. Cycle-2's degree-three $U$ and v7's triangle table are already two different embodiments of this idea. B110/B114 add that silence at one order need not imply silence at the next.

The corresponding audit question is sharper than “add cubic rows”: **which proposed joint functional is linearly or conically independent of the existing $U$, triangle, and conditioned-budget rows?** Without that check, a new name can simply repeat an old constraint.

B211 supplies the final caution. The script verifies its scalar idempotent dilation and its Jordan example, where algebraic multiplicity does not supply independent eigenvectors. In the ruler programme, the analogous discipline is to keep fleetwide multiplicity, support recovery, and objective optimality separate. A law attaining the correct objective is not thereby supported on genuine rulers.

## 4. Third dwelling: finite certificates need closure and the right cone

### 4.1 Finite moments: B104/B161 (PROOF in a linear-system model; GUESS outside it)

If $BD^jC=0$ for $j=0,\ldots,q-1$, Cayley–Hamilton writes every higher $D^j$ in terms of those powers, so the transfer $B(zI-D)^{-1}C$ vanishes identically. Conversely, fewer than $q$ moments need not suffice. The script constructs the exact five-state shift with readings $0,0,0,0,1$ and $D^5=0$.

There is no automatic ruler corollary. A finite list of degree-$r$ moment rows acquires such a completion theorem only after one specifies a finite-dimensional propagation operator whose characteristic polynomial closes the list. Finding such an operator for a uniform ruler rule is a **GUESS**, not an established construction. Until then, “all moments through degree $r$ vanish” must retain its finite-degree scope.

### 4.2 Averaged/Lipschitz readings: B94 (PROOF of the elementary principle)

If $|F(A)-F(B)|\le C\,d(A,B)$ and admitted perturbations have $d(A,B)\to0$, then the change in $F$ also tends to zero. Such an $F$ cannot have a fixed positive floor along that perturbation family. This is the part of B94 relevant here; its knot-specific constants were not audited.

The loose connection to averaged distinctness is **GUESS**, but a useful one: an intensive average can be controlled even while a finite number of collisions or a worst-case overload carries the obstruction. A replacement should be judged first on whether it preserves per-atom/worst-case information, not merely whether it adds another aggregate equation.

### 4.3 Nonnegative prices and finite probe sets: B123/B126 (PROOF of the LP principle)

For rows $a_j(x)\le0$, a contradiction from $\sum_j p_j a_j(x)>0$ requires the valid cone, in particular $p_j\ge0$ for these $\le$ inequalities. Dropping that sign premise and using an arbitrary signed identity can reverse an inequality. This mirrors B123's warning that a bound can depend on the restricted orthogonal family, not just on the algebraic form.

B126's finite-probe discussion adds a completeness question: a selected finite certificate proves its stated target when every configuration has been checked; agreement on a restricted workset alone does not prove the unseen directions benign. That is already the exact-scan discipline in the Rule R machinery, not a new certificate family.

## 5. Places where the tempting transfer stops

### 5.1 B159: longer span cycles are redundant once additivity is present (PROOF)

On a genuine ordered configuration, spans are potentials: $y_{ij}=x_j-x_i$. If adjacent or triple additivity has already been imposed, every longer cycle identity is a linear sum of those identities; it is not a new independent row. The script checks the elementary eight-cycle potential example with sum zero and a one-edge defect with sum one.

Thus B159 suggests auditing closure and consistency, not adding all polygon loops to v7. Such loops would be redundant where V2 additivity is imposed exactly. This is a useful non-application: it saves a large LP from a nominal enlargement with no enlarged feasible-set cutting power.

### 5.2 B115/B174: reflection blindness is not automatically a defect (PROOF of scope)

The exact B115 triangle check has common squared side lengths $5,13,16$ and opposite doubled signed areas $8,-8$. That is genuine orientation loss. But the ruler diameter and the models discussed here are reflection-invariant, and unordered span distances are the intended object. An orientation sign is therefore not missing information for the diameter question. It would matter only for an additional claim that itself distinguishes a configuration from its reflection.

The same caution applies to B174's even-under-mirror readings. No new oriented row family is justified from these cards alone.

## 6. Shortlist for the next reader

This is a reading list, not an apply/refute table.

| Cards | Mechanism worth dwelling on | What this audit established |
|---|---|---|
| B20, B169 | precision versus structural degeneracy | exact Fisher-scale identity checked; ruler transfer remains a GUESS |
| B52, B168, B182, B209 | scalar margin, changing panel, active direction | exact return-channel identities checked; no margin extrapolation |
| B106, B202 | finer records and directional information | exact homometric ruler computations show why $U$ can see beyond slot loads |
| B108, B110, B114, B206 | local silence versus joint/higher-order response | exact B108/B206 controls checked; independence against existing rows is the next question |
| B211 | multiplicity versus independent support; objective versus census | exact idempotent/Jordan controls checked |
| B94 | Lipschitz averages cannot keep a fixed floor under vanishing defects | elementary principle stated; knot witness not audited |
| B104, B161 | finite moments become complete only through closure | exact shift control checked; no ruler propagation operator supplied |
| B123, B126 | hypotheses and probe completeness | mapped to nonnegative cones and full exact scans |
| B159 | path ledger versus potential | longer cycles are redundant under exact span additivity |
| B115, B174 | orientation and mirror-even records | reflection check passed; no diameter-row addition follows |

Previously flagged B18/B141/B17/B72/B73/B77/B102/B95/B117/B131, and the earlier B35/B55/B9/B27/B132 readings, were not re-mined merely to repeat `MASTER_PLAN.md`.

## 7. One disciplined follow-up

**COMPUTATION proposal, not a claimed result:** on an already available small configuration panel, quotient atoms first by the full unconditional load vector $R$, then by the one-mark-conditioned row signature, and only then inspect candidate joint features. The $D=14$ pair above is the expected nontrivial first quotient: equal $R$, different $U$. A new bit should be chosen because it splits a surviving equivalence class, not because it happened to work at one order.

Before running a larger LP, test every proposed cycle or joint row for exact linear/conical independence from V2 additivity, $U$, and the conditioned budgets. If it is dependent, stop without a large-cell run. This follows directly from the dwelling above and changes none of the lead's fixed kill conditions.

## 8. Reproduction and unaudited scope

Run from this member directory:

```bash
python3 atlas_audit.py > atlas_checks.out
```

The current run ends in `ALL_CHECKS_PASS`. It writes `atlas_inventory.tsv`. The script uses exact Python integers and SymPy rationals/symbolic matrices for all certificate-like checks; there is no floating LP and no fitted curve.

Not audited here: the original empirical witnesses throughout the Atlas, the 196-card labour estimate, Rule R's large configuration streams, the v7 witness set, and the Cycle-2 high-order survivor counts. The finite ruler computations in this report stand on their own and are deliberately narrower than those certificates.

## Source credit

- Jeromie Beasley, **Operator-First Atlas v5**, cards named above; local full text, cards JSON, and web JSON.
- Tree worker: Rule R and `CERT_STRUCTURE_v1.md`; coordinator: the column-generation and exact-scan machinery read for its normalization and verification contract.
- GPT/Codex Cycle 2 and the ball worker: the definition and prior finite use of $U$ and the endpoint budgets. The $D=14$ and $D=17$ enumerations here are independent, small-cell computations from the definitions.
- LEAD_v7 and the v7 replay workers: the triangle/additivity context. No v7 numerical witness is reused in this report.
