# MEETING-01 — m4 — full-body Operator-First Atlas mining

28 November 2026. Front 5. Method: read the recovered bodies, dwell on the common mechanism, and stop where its hypotheses stop. No new $h(N)$ statement and no asymptotic or prize claim is made.

## Bottom line

1. **The missing bodies are now available as a mining dossier (COMPUTATION).** I recovered all 41 cards whose JSON prefixes omit `Witness` (including all seven that also omit `Why it holds`), all 21 cards flagged by m13, and five current-frontier cards. The union is 64 complete sections. See `atlas_recovered_cards.md`, `atlas_recovered_fields.tsv`, and `atlas_mining_checks.out`.
2. **One live finite mechanism surfaced: shared-endpoint collisions supply a cubic row (PROOF + COMPUTATION).** Every collision pair is either a three-mark arithmetic progression or a four-mark collision. On the verified $k=14,D=126,U=0$ failure atom the seven collision pairs split as $1+6$. The single cubic arithmetic-progression row therefore excludes that atom, while its blind spot—the other six collisions—is explicit.
3. **This is not yet a uniform successor to $U$ (scope).** The report proves validity on every genuine Sidon ruler and gives the exact point exclusion. It does not decide the full-support $(14,126)$ model. A separate exact example shows that 3AP count adds information to the distance histogram and $U$, but also that the full Rule R conditioned scores already separate that example. No independence from the conditioned hierarchy is claimed.
4. **The other recovered bodies mainly sharpen instrument design.** Keep the absolute counting anchor beside signed or centered moments (B102/B150/B184/B191); stratify active dual directions instead of fitting one margin law (B143/B209/B210); and do not import B48's Schur-complement seam without a native ruler block operator. These are proposals or stop conditions, not proved ruler transfers.

## 1. Source recovery and grades

The source is Jeromie Beasley's **Operator-First Atlas v5**. The complete text used here is `results/atlas_cards.txt`, SHA-256
`784e832874df6d424e8efbee36cd5d978876ecbb8028f1a6b7872ded4381e7cd`.
The previous JSON SHA-256 is `5ee5c0391432fdcad0b597801c2ec9c02a2abfab3db5aa5c4b37fd823ebd691c`; m13's inventory SHA-256 is `d158f2f8046ff316ba5be241690aeff9784c65e08714c11b22f67a5ee45d7bf0`.

The recovery script checks 211 full-text sections and parses `Why it holds` and `Witness` on every selected card. Its raw log ends `ALL_RECOVERY_CHECKS_PASS`. The five added frontier cards are B17, B18, B102, B131, and B141. Source line spans and the compact recovered proof/witness fields are in the TSV.

- **PROOF** below is a self-contained ruler argument under the stated hypotheses.
- **COMPUTATION** means exact integer enumeration in this VM, exhaustive only over the stated finite panel. Raw output is in `atlas_mechanism_probes.out`.
- **GUESS** marks a proposed reading or experiment. Atlas `T/V/D/C/H` labels and numerical witnesses were read as source material, not re-certified as ruler results. I did not rerun the Atlas's knot, physics, or random-matrix suites.

## 2. The cubic record inside the collision budget

### 2.1 What the recovered cards actually say

B184's full body splits two quadratic books into a fixed budget and a signed trace form, but expressly warns that the budget is fixed only while the field is fixed. B197's recovered ending shows a triangle's cubic holonomy surviving when the two quadratic books are constant; it also warns that the representation must be declared, since a scalar phase can act trivially. B206 gives another exact three-overlap example in which first-order data do not determine the later record. B106 supplies the useful census reading: one more coordinate can resolve a class that the old coordinates merge.

These cards do **not** prove a ruler theorem. Their common suggestion is to look for the simplest joint record left after pair data, and then to test it on a merged class. For rulers, the following direct construction needs no operator or holonomy hypothesis.

### 2.2 Exact decomposition (PROOF, every finite anchored configuration)

Let $A\subset\{0,\ldots,D\}$ contain $0,D$, with coordinate indicators $X_x=\mathbf1_{x\in A}$. Write

$$N_d=\sum_{x=0}^{D-d}X_xX_{x+d},\qquad C(A)=\sum_{d=1}^{D}\binom{N_d}{2}.$$

Thus $C$ counts unordered pairs of distinct equal-length positive spans. Define the translation-invariant three-AP count

$$T(A)=\sum_{y=1}^{D-1}\ \sum_{h=1}^{\min(y,D-y)}X_{y-h}X_yX_{y+h},$$

and let $F(A)$ count collision pairs whose two spans have four distinct endpoints. Then

$$\boxed{C(A)=T(A)+F(A)},\qquad
\boxed{\sum_{d=1}^{D}N_d(N_d-1)=2T(A)+2F(A)}.$$

**Proof.** Two distinct positive spans cannot share two endpoints. If they share one endpoint and have the same length, they must be $(x,y)$ and $(y,z)$ with $x<y<z$ and $y-x=z-y$; this is precisely one 3AP, and each 3AP gives precisely that shared-endpoint collision pair. Otherwise their four endpoints are distinct, giving $F$. Summing over all distances proves the first identity. The second follows from $N_d(N_d-1)=2\binom{N_d}{2}$. $\square$

The formula for $T$ has degree three in the coordinate indicators. Four-mark collision indicators have degree four. Consequently the full quadratic-load/second-moment budget contains a genuinely cubic shared-endpoint component; this is the narrow ruler analogue worth keeping from B184/B197.

Every genuine Sidon ruler has $C=0$, hence $T=F=0$. Therefore

$$\mathbb E[T]\le 0$$

is a valid row for laws supported on genuine rulers, and $\mathbb E[T]=0$ on every such law. On a relaxed atom, $T>0$ witnesses non-Sidon support.

### 2.3 Exact evaluation on the fourteen-mark failure (COMPUTATION)

For

$$A=(0,1,3,22,29,37,65,76,81,85,95,108,120,126),$$

the independent script recomputes $U=0$ and the following complete collision table. “Rank” is the difference of the two mark indices in a span.

| length | spans and ranks | endpoint intersection |
|---:|---|---|
| 28 | $(1,4)$ rank 3; $(5,6)$ rank 1 | four-mark |
| 36 | $(1,5)$ rank 4; $(4,6)$ rank 2 | four-mark |
| 19 | $(2,3)$ rank 1; $(7,10)$ rank 3 | four-mark |
| 73 | $(2,7)$ rank 5; $(3,10)$ rank 7 | four-mark |
| 43 | $(3,6)$ rank 3; $(6,11)$ rank 5 | **one shared mark** |
| 39 | $(5,7)$ rank 2; $(8,12)$ rank 4 | four-mark |
| 44 | $(5,8)$ rank 3; $(7,12)$ rank 5 | four-mark |

Hence

$$U=0,\qquad C=7,\qquad T=1,\qquad F=6,\qquad
\sum_dN_d(N_d-1)=14=2+12.$$

The unique 3AP is $(22,65,108)$, with mark-index triple $(3,6,11)$. Thus the valid cubic row $\mathbb E[T]=0$ excludes this point mass. The table also states the limitation exactly: six four-mark collision pairs have no reason to move $T$. This complements, rather than replaces, m8's rank-aware search, m5's full second-echo identity, and m3's tail/ring decomposition.

### 2.4 An anchored-triangle addition would have been redundant (PROOF)

There is a representation trap in the phrase “add a cubic triangle row.” If nonzero marks $a,b,c\in A$ satisfy $a+b=c$, then length $b$ has both the endpoint span $(0,b)$ and the interior span $(a,c)$. Therefore $N_b\ge2$ and the endpoint coefficient in $U$ is positive. Every nonzero term of $U$ is nonnegative, so $U\ge1$.

Accordingly, $U=0$ already forbids all **origin-anchored** additive triples. Adding their count after the zero-$U$ row contributes nothing. The row above is different: it counts **translation-invariant** equal-gap triples, and the $D=126$ atom proves that these can survive $U=0$. B197's instruction to declare the representation is therefore not cosmetic.

### 2.5 The minimal next test

On the complete old-support model at $(14,126)$, before changing any other row, tabulate $(U,T,F)$ and apply $\mathbb E[T]=0$:

- count the old survivors with $T>0$ and remove exactly those;
- solve the unchanged remaining model once;
- report any $U=0,T=0$ atoms with interior collision excess, since these are the new row's unavoidable blind class.

If old survivors with $T=0$ remain, the cubic row is only a partial strengthening. If the bound does not move, the point exclusion has not transferred to a model improvement. Neither outcome is prejudged here.

## 3. Probe completeness: what the new coordinate does and does not resolve

B95's recovered `Closed when` is unusually relevant: its threshold profile is blind to placement, while per-cell demand reads placement and is blind to cycle type. B202 similarly separates direction-blind quadratic books from a directed resolvent. B132 gives the linear-algebra dichotomy “reconstructible or an invisible perturbation,” but also warns that exact zeros on a positive boundary can carry extra information. For ruler atoms this means an actual quotient experiment is preferable to either a linear-rank assertion or an analogy.

### 3.1 A distance-load/$U$ class split by 3AP (COMPUTATION)

The script exhaustively scanned six-mark cells through $D=24$ and seven-mark cells $D=13,\ldots,24$. The first class with a common complete load vector $R=(N_0,\ldots,N_D)$ and common $U$, but different $T$, occurs at $k=7,D=24$:

| atom | $U$ | $T$ |
|---|---:|---:|
| $(0,2,4,10,14,18,24)$ | 12 | 4 |
| $(0,2,10,14,16,20,24)$ | 12 | 2 |
| $(0,4,8,10,14,22,24)$ | 12 | 2 |
| $(0,6,10,14,20,22,24)$ | 12 | 4 |

The common vector is

$$R=(0,0,2,0,3,0,2,0,2,0,3,0,1,0,3,0,1,0,1,0,1,0,1,0,1).$$

Thus $R$ and $U$ genuinely do not determine the shared-endpoint collision record, even in this small exact cell. This is the “one more color” mechanism made concrete.

**Essential negative control.** These four atoms have different full Rule R score signatures. Each signature has 709 integer entries and 45 nonzero entries; the six pairwise numbers of differing scores are $(66,22,66,66,22,66)$ in the table order. Stable SHA-256 digests and the raw comparisons are in the output. Consequently this example establishes independence from the **load/$U$ description only**, not from one-mark-conditioned budgets. It also has $U=12$, not $U=0$.

In the bounded zero-$U$ control, no common-$R$ class with mixed $T$ occurred among 4,100 six-mark atoms ($D=5\ldots24$) or 1,224 seven-mark atoms ($D=13\ldots24$). This is only a finite negative observation; it is not a uniqueness theorem, and it does not weaken the $D=126$ example with $U=0,T=1$.

The same scan makes the partial row's blind class concrete. The first six-mark atom with $U=0,T>0$ is $(0,1,4,7,10,12)$ at $D=12$, with $(C,T,F)=(4,2,2)$. But at $D=14$,
$$B=(0,1,3,8,10,14)$$
has $U=0$ and two four-mark collision pairs (lengths 2 and 7), hence $(C,T,F)=(2,0,2)$: the cubic row misses it entirely. The first seven-mark such blind atom in the declared panel is $(0,2,7,8,17,18,21)$ at $D=21$, again with $(C,T,F)=(2,0,2)$. These are zero-$U$ non-Sidon counterexamples to any claim that $T$ replaces the full collision family.

### 3.2 Design rule retained (GUESS with exact finite controls)

Quotient surviving atoms first by the old signature, then ask which proposed row splits a class. Use separate quotients for $R$, $R+U$, and the full conditioned scores; do not conflate them. A new name with no newly split surviving class is not a new instrument. B132's zero-boundary caveat also means that conic/nonnegative independence should be tested, not merely real linear rank.

## 4. Anchors, centered ledgers, and the moment ladder

The recovered B150 shows that trace-free equations omit a constant which conservation later recovers. B191 gives the companion warning: a constant can be invisible to one energy and visible to its opposite, and “the background must be declared before balances are compared.” B102 states the same design issue in ladder form—ratios need one absolute anchor. B184 warns that its budget changes when the field changes.

For rulers, one anchor is already exact:

$$\sum_{d=1}^{D}N_d=\binom{k}{2}$$

on every atom. Section 2 supplies the uncentered second-moment companion

$$\sum_dN_d(N_d-1)=2T+2F.$$

**PROOF scope:** these are the counting and collision identities above. **GUESS scope:** they may be useful audits for the odd signed-moment ladder. In particular, a centered rung should record which multiple of $N_d-1$ was removed, and cancellation in signed rungs should not be allowed to erase the absolute anchor silently. This is not an objection to m5's exact echo identity; it is a reproducibility check to place beside it.

**Concrete first experiment:** on the same small support used for the moment ladder, print the raw triple

$$\left(\sum_dN_d,\ \sum_dN_d(N_d-1),\ T\right)$$

before any centering or odd-part projection. Check algebraically that the signed rung plus the retained anchor reconstructs the uncentered quantity. Stop if no closed reconstruction is claimed; finite moment silence alone still needs the propagation/closure hypothesis identified in B104/B161.

## 5. Boundary and margin readings after the full bodies

### 5.1 Active direction rather than a scalar margin law (GUESS)

B143's recovered proof has different boundary rates for one smooth divisor direction and a two-direction corner. B209's equality condition depends on alignment with a projected direction, not merely scalar size. B210's recovered witness includes a near-extremal exact-slack example where a nearby numerical reading is not the sharp bound. Together with m13's normalization warning, these suggest an **active-contact census** for Rule R, not an exponent fit to $0.0354,0.0039,0.0007$.

**Concrete first experiment:** on the already certified small Rule R duals, record for each dual-supported atom (i) its active rows, (ii) how many simultaneous contacts occur, and (iii) whether those contacts are endpoint, conditioned, or unconditional. Compare supports at $k=6,7,8$ before looking at a fitted margin. This is a diagnostic proposal only. I did not run it and make no prediction for $(9,43)$.

### 5.2 The Schur seam has a hypothesis the ruler identity does not supply

B48's full body gives

$$K_\Sigma=D_\Sigma-CA^{-1}B-GE^{-1}F,\qquad
\delta K_\Sigma=GE^{-1}(\delta E)E^{-1}F,$$

and explicitly says that $A,E$ must be invertible and that identifying the physical interface with this block form is a hypothesis. Its extended notes retain signed Schur data and hidden initial-state forcing.

The owner's exact integer seam/ring-defect identity needs no such inverse, positivity, or block operator. Therefore **no Schur-complement ruler theorem follows at present**. The only disciplined possible experiment is conditional: if the trees instrument already supplies a native invertible block model, eliminate its end blocks and check whether the scalar seam identity is recovered exactly and the interior collisions appear as the reduced residual. If that native model is absent, building one merely to make B48 fit would be forcing the transfer. B48 is a reading to keep, not a new certificate.

## 6. Other places where the reading stops

- **B7/B9:** unit-circle jump loci rhyme with the ring modulus changing only at wrap collisions. The trees instrument already proves the sharper ruler statement $m=d+d'$; no additional row results.
- **B187/B195/B197:** odd-loop and zeta-holonomy results require a declared graph connection/representation. No natural unitary ruler connection was supplied. Only the independently proved 3AP construction is retained.
- **B104/B161:** finite moment closure uses Cayley–Hamilton for a specified finite-dimensional propagation operator. No such ruler operator is constructed here.
- **B115/B174:** mirror signs do not add diameter information for a reflection-invariant ruler model.
- **B159:** longer span cycles remain redundant under exact potential additivity, as m13 proved.
- **B175/B199:** passivity and trace-form walls have no identified ruler hypotheses; they were not converted into margin criteria.
- **B17/B18/B141:** their useful content is the capacity/gap/uniformity obligation, not a quick diameter inference. In particular, threshold-flat capacity over all relevant near-extremal seeds is still an input, agreeing with the corrected balls ledger rather than closing it.

## 7. Reproduction and unaudited scope

Run from `.ultramath/smwzvubie/m4`:

```bash
python3 atlas_fullbody_mine.py > atlas_mining_checks.out
python3 atlas_mechanism_probes.py > atlas_mechanism_probes.out
```

The first run ends `ALL_RECOVERY_CHECKS_PASS`; the second ends `ALL_MECHANISM_PROBES_PASS`. The latter checks the decomposition on 15,504 six-mark configurations ($D=5\ldots20$), checks the anchored-additive implication on that panel, recomputes the full fourteen-mark collision table, and reproduces all quotient examples using exact Python integers. No floating LP or fitted curve is used.

Artifacts:

- `atlas_recovered_cards.md` — 64 complete Atlas sections, including recovered extensions.
- `atlas_recovered_fields.tsv` — compact `Why`/`Witness`/`Reference` fields and source line spans.
- `atlas_fullbody_mine.py`, `atlas_mining_checks.out` — recovery code and raw log.
- `atlas_mechanism_probes.py`, `atlas_mechanism_probes.out` — exact ruler checks and raw tables.

Not audited here: the original empirical witnesses throughout the Atlas, the unrestricted full-support $(14,126)$ LP, the decisive Rule R $(9,43)$ stream, and any asymptotic exponent. The established new ruler result is deliberately finite and algebraic: the $C=T+F$ decomposition, the validity of the cubic $T$ row, and its exact value on the stated failure atom.

## Source credit

Jeromie Beasley's Operator-First Atlas and balls/shapes/trees instruments are the owner's prior work and the inspiration for this report. GPT/Codex Cycle 2 supplied the $U$ statistic and fourteen-mark atom; m6 previously verified its seven collisions; m13 supplied the truncation inventory and quotient discipline. The 3AP decomposition, its degree-three formulation, the exact blind-class computations, and all outputs here were independently derived and run on this front. No novelty claim beyond this scoped derivation is made.
