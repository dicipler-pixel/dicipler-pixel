# MEETING 02 — m8, Front 6: the directed-cubic boundary

## Outcome

Two general obstructions sharply limit the proposed $T_3$ route.

1. **Reflection-odd expectation rows cannot change existence in a reflection-closed linear-law model.** Symmetrizing any old-feasible law makes every such expectation zero. This applies to $T_3$ itself and to $T_3$ conditioned on a reflection-even event. **PROOF.**
2. **Every local directed odd moment is blind to precisely the two collision motifs.** A 3AP and an additive four-mark parallelogram are each reflection-symmetric as their own finite set. Hence their directed residual histogram is even and every odd moment, including $T_3$, vanishes. Charging an AP/parallelogram by its local $T_3$, $|T_3|$, or $T_3^2$ is identically zero. **PROOF.**

The fourth-power repair is valid and explicit: local $T_4$ gives nonnegative, Sidon-zero AP and parallelogram rows of occupancy degree three and four. But these rows have exactly the same zero-support effect as the corresponding complete motif-count rows. On the available six-atom $U=0$ seed panel they therefore add **no new frontier exclusion** to $T_{\rm AP},\widehat P$. **PROOF + exact COMPUTATION.** This is not a theorem against every conceivable reflection-even signed inequality using global $T_3$ and other data; that narrower possibility remains untested.

No new diameter closure, certificate margin, $h(N)$ statement, or priority claim is made. I did not run or extend the collaborator's 13-mark enumeration. Prior work used here is m7-Atlas's $T_3$ definition/homometric census, my earlier collision-anatomy/arity report (smwzvubie m8), and its six recorded frontier seed configurations. B115/B197/B206 were motivation, not evidence.

## 1. Directed moments and reflection

For a finite $A\subset\mathbb R$ define

$$H_A(z)=\#\{(a,b,c)\in A^3:a+b-2c=z\},\qquad
T_r(A)=\sum_z z^rH_A(z)=\sum_{a,b,c\in A}(a+b-2c)^r.$$

Let $\rho(A)=D-A$ when $0,D$ are the endpoints. The involution $(a,b,c)\mapsto(D-a,D-b,D-c)$ sends $a+b-2c$ to its negative, so

$$T_{2r+1}(\rho A)=-T_{2r+1}(A),\qquad T_{2r}(\rho A)=T_{2r}(A).$$

In particular, m7's $T_3$ is reflection-odd.

### Reflection-law no-go — PROOF, existential linear models

Consider any feasibility model whose constraints are linear expectations and whose feasible configuration universe and old rows are reflection-invariant. Let $F(\rho A)=-F(A)$. If $\mu$ is feasible for the old model, put

$$\widetilde\mu=\frac{\mu+\rho_*\mu}{2}.$$

Reflection invariance and convexity make $\widetilde\mu$ old-feasible, while

$$\mathbb E_{\widetilde\mu}[F]=\tfrac12(\mathbb E_\mu[F]-\mathbb E_\mu[F])=0.$$

Consequently:

* adding $\mathbb E[F]\le0$, or $\mathbb E[F]\le B$ with $B\ge0$, cannot turn an old-feasible model infeasible;
* the pair $\mathbb E[F]\le B$, $\mathbb E[-F]\le B$ with $B\ge0$ is likewise existentially redundant;
* if $B<0$, that pair cannot hold on a reflection-closed set of honest rulers: on each ruler one of $F,-F$ is nonnegative.

This is a statement about **existence of a law**, not about which non-symmetric representative a primal solver displays. For endpoint conditioning, the no-go applies directly when the gate itself is reflection-even. A left/right-conditioned proposal must be checked separately rather than assumed covered.

The conceptual consequence is that useful reflected structure must enter through an even functional or a genuinely new reflection-paired signed inequality; a one-sided odd $T_3$ row alone is not such an inequality.

## 2. Collision motifs kill every local odd moment — PROOF

Take $B$ with minimum $m$ and maximum $M$, and reflect internally by $\tau(x)=m+M-x$. The same calculation as above shows that, whenever $\tau(B)=B$, its histogram satisfies $H_B(z)=H_B(-z)$. Therefore

$$\boxed{\tau(B)=B\quad\Longrightarrow\quad T_{2r+1}(B)=0\ \text{for every integer }r\ge0.}$$

Both collision motifs satisfy this hypothesis:

* a 3AP $B=\{p,q,r\}$, $p+r=2q$, is symmetric under $x\mapsto p+r-x$;
* a parallelogram $B=\{p,q,r,s\}$, $p+s=q+r$, is symmetric under $x\mapsto p+s-x$.

This is why the local directed-cycle idea fails at the collision itself, even though global $T_3$ separates m7's 31/31 homometric pairs: the separation is global orientation information, whereas the bad local motifs have no orientation.

For every $A$, and every fixed odd $r$, the tested local charge families therefore collapse literally:

$$\sum_{B\subset A:\ B\ \mathrm{is\ AP}}T_r(B)=0,
\qquad
\sum_{B\subset A:\ B\ \mathrm{is\ a\ parallelogram}}T_r(B)=0.$$

Any function $f(T_3(B))$ with $f(0)=0$ has the same local blindness. This includes the natural even repairs $|T_3(B)|$ and $T_3(B)^2$. A **global** product such as $T_3(A)^2P(A)$ need not vanish, but it is a nonnegative collision-support row and cannot logically improve on the complete $P$ row; if a non-Sidon $A$ has $T_3(A)=0$ it is strictly weaker.

## 3. The valid fourth-power rows and their exact scope — PROOF

Write

$$T_4(B)=\sum_{a,b,c\in B}(a+b-2c)^4.$$

Exact expansion on normalized motifs gives the following identities.

For $B=p+\{0,d,2d\}$, $d>0$,

$$T_4(B)=972d^4.$$

For $B=p+\{0,u,u+v,2u+v\}$, $u,v>0$ (the general parallelogram parameterization),

$$\boxed{T_4(B)=288\bigl(5u^4+10u^3v+9u^2v^2+4uv^3+v^4\bigr).}$$

Both are strictly positive. Define the integer rows

$$Q_{\rm AP}(A)=\sum_{\substack{p<q<r\ \mathrm{in}\ A\\p+r=2q}}T_4(\{p,q,r\}),$$

$$Q_P(A)=\sum_{\substack{p<q<r<s\ \mathrm{in}\ A\\p+s=q+r}}T_4(\{p,q,r,s\}).$$

These are nonnegative on every configuration and zero on every Sidon ruler. Their coordinate weights are quartic, while their **occupancy degrees** are respectively three and four. Thus the parallelogram row is consistent with, rather than an exception to, my earlier degree-$\le3$ occupancy boundary.

For any probability law $\mu$,

$$\mathbb E_\mu[Q_{\rm AP}]\le0\iff Q_{\rm AP}=0\ \text{on every support atom}\iff T_{\rm AP}=0\ \text{there},$$

and similarly $Q_P$ enforces precisely $P=0$. Therefore the weighted rows are valid but support-equivalent to the complete unweighted AP/parallelogram rows. On the $U=0$ residual class all surviving parallelograms are interior, so $Q_P$ has no zero-support gain over the existing $\widehat P$ row either. They may change arithmetic magnitudes, but no additional feasibility conclusion follows from that observation alone.

### A scaling constraint on asymmetry-versus-deficit bounds — PROOF

The honest ruler $B=\{0,2,5,6\}$ has $T_3(B)=972$, and $tB$ remains Sidon for every integer $t\ge1$. Since $T_3(tB)=972t^3$ and $T_3(tB)^2=944784t^6$, any bound of the form

$$|T_3(A)|\le\beta(k,D)+G(A),\qquad G=0\ \text{on Sidon rulers},$$

must have $972t^3\le\beta(4,6t)$ for every $t$. The analogous $T_3^2$ bound requires $944784t^6\le\beta(4,6t)$. This does not rule out a location-dependent baseline; it proves that a collision-deficit correction with a smaller baseline cannot be valid.

Also, $|T_3|$ is not uniformly positive on honest rulers. The two distinct Sidon rulers

$$A=(0,3,9,26,27,34),\qquad \rho A=(0,7,8,25,31,34)$$

both have exactly $T_3=0$ and $T_4=480972492$. Their 15 positive distances are

$$1,3,6,7,8,9,17,18,23,24,25,26,27,31,34.$$

Thus even the fallback claim that nonzero asymmetry is necessary for Sidonicity is false.

## 4. Exact frontier-seed values — COMPUTATION, six recorded atoms only

$Q_{\rm AP}$ and $Q_P$ below are the unnormalized integer $T_4$ charges from Section 3. The two local-$T_3$ charge columns are identically zero as proved above.

| atom | $U$ | $T_{\rm AP}$ | $P$ | global $T_3$ | local $T_3$ AP/P | $Q_{\rm AP}$ | $Q_P$ |
|:--|--:|--:|--:|--:|:--:|--:|--:|
| $(11,71)$ A | 0 | 0 | 1 | $-29727864$ | 0 / 0 | 0 | $688148640$ |
| $(11,71)$ reflected A | 0 | 0 | 1 | $29727864$ | 0 / 0 | 0 | $688148640$ |
| $(13,104)$ class 1 | 0 | 0 | 2 | $100094292$ | 0 / 0 | 0 | $1928296512$ |
| $(13,104)$ class 2 | 0 | 0 | 2 | $137806596$ | 0 / 0 | 0 | $10095665472$ |
| $(13,105)$ | 0 | 1 | 3 | $153582012$ | 0 / 0 | $3323074572$ | $20262834144$ |
| $(14,126)$ | 0 | 1 | 3 | $72985824$ | 0 / 0 | $3323074572$ | $15706897344$ |

The two $Q_{\rm AP}$ entries agree exactly with $972\cdot43^4$ for the displayed APs $(5,48,91)$ and $(22,65,108)$. Complete per-motif values, global $T_3P$ and $T_3^2P$ values, $C_2$, and $C_{\rm tail}$ are in `t3_frontier.tsv` and `t3_motifs.tsv`; these are raw tables, not fits.

**Power verdict.** The odd local rows have no value at all. The even $T_4$ rows mark exactly the already identified AP/parallelogram supports: $Q_{\rm AP}>0$ only on the last two rows, while $Q_P>0$ on all six. No additional atom is excluded, and no full-support claim is made because this six-atom panel is not exhaustive.

## 5. Verification and reproduction

`t3_rows.py` uses stdlib-only exact integers. I ran

```bash
# SCRIPT: exhaustive identities, motif formulas, honest zero-skew example, and seed table.
python3 t3_rows.py > t3_rows.json
```

It completed successfully with `all_executed_assertions_passed = true` and independently recomputed:

* **8,191/8,191** anchored configurations through $D=13$: direct/formula $T_3$ agreement, reflection identities for $T_3,T_4$, and $C_2=T_{\rm AP}+2P$; zero mismatches. Scaling by 2 and 3 was checked directly through $D=10$.
* **60 AP motifs and 192 parallelograms**, including nonzero translations: residual histograms even, $T_1=T_3=T_5=0$, both displayed $T_4$ formulas exact.
* both members of the honest zero-skew pair, all motif coordinates on the six-atom panel, and all table entries.

Artifacts: `t3_rows.py` (source), `t3_rows.json` (complete machine-readable checks), `t3_frontier.tsv` and `t3_motifs.tsv` (raw exact tables), `SHA256SUMS`.

## Grading summary

* **PROOF:** reflection-law no-go; odd-moment collision blindness; $T_4$ positivity and zero-support equivalence; exact scaling constraints. Scope is stated in each section.
* **COMPUTATION:** the finite checks and six-atom raw tables above, all exact integers.
* **GUESS:** none. A new reflection-even signed global-$T_3$ inequality is not claimed to exist or to be impossible; the experiments here found no such row.
