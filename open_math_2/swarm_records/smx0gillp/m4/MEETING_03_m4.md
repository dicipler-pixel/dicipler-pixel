# MEETING 03 — m4, Front 4: the Q–deficit connection

**Outcome.** No Q-based diameter certificate with near-linear deficit is proved
here. The exact one-window pair-count bound is stronger than the baseline used
at the start of this run, and a nonnegative Q term added *after* that bound has
sharp coefficient zero on both the complete six-mark census and the optimal
$k=5,\ldots,11$ set. A different form, the direct law $D\ge cQ$, survives the
finite stress tests without its coefficient collapsing, but remains an
unproved schema and does not supply the bridge's leading coefficient or a
uniform deficit. The off-diagonal part, not the diagonal part, has the more
promising empirical scaling on the supplied optimal corpus.

All arithmetic behind the stated identities and bounds is exact. No $h(N)$,
prize, asymptotic, or priority claim is made. The lead's reversed-Q design and
Jeromie Beasley's moving-cut benchmark are credited; this report does not redo
Front 1's independent correlation replay.

## 1. Definitions and an exact split

For sorted marks $A=(a_0,\ldots,a_{k-1})$, set $D=a_{k-1}-a_0$ and, for an
integer or rational threshold $w$,

$$B_{ij}=\mathbf 1[i<j\ \text{and}\ a_j-a_i<w],\qquad C=BB^T-B^TB.$$

I used

$$Q=\sum_{i,j}C_{ij}^2,\quad Q_{\rm diag}=\sum_iC_{ii}^2,\quad
Q_{\rm off}=Q-Q_{\rm diag},\quad m=\sum_{i<j}B_{ij},\quad
T=\sum_{i<j}(j-i)B_{ij}.$$

Thus $Q_{\rm diag}$ is the squared out-degree-minus-in-degree part and
$Q_{\rm off}$ is the shared-neighbour part. With
$\Delta=k(k^2-1)$, $X'=Q-12T^2/\Delta$. Define analogously
$X'_{\rm diag}=Q_{\rm diag}-12T^2/\Delta$. If
$\Lambda=\operatorname{diag}(i-(k-1)/2)$, then literal multiplication gives
$\operatorname{tr}(\Lambda C)=-2T$ and
$\sum_i\Lambda_i^2=\Delta/12$. Consequently

$$X'=Q_{\rm off}+X'_{\rm diag},\qquad X'_{\rm diag}\ge0,$$

where the last inequality is exactly Cauchy--Schwarz. This is the corrected
binary floor; $T$ is **binary**, not the historical distance-weighted $S$.
The width-five controls give $Q=14$ and $Q=4$ for
$(0,1,4,10,12,17)$ and $(0,1,8,11,13,17)$. Bitset and literal dense
implementations agree. At $w=D+1$, the checks also reproduce
$Q=k^2(k^2-1)/6$, $T=k(k^2-1)/6$, and
$X'=k(k-2)(k^2-1)/6$.

## 2. The exact counting baseline was initially mis-stated

Let $K=\binom{k}{2}$ and suppose $w\le D$. There are $K-m$ distinct long
positive differences in $\{w,w+1,\ldots,D\}$, a set of size $D-w+1$. Hence

$$\boxed{D\ge L_m:=w+K-m-1.}\tag{1}$$

Also $m\le\min(K,w-1)$, so $L_m\ge K$; if $m<w-1$ it strictly improves on the
ordinary pair-count bound. If $w>D$, all pairs are short and the valid fallback
is $D\ge K$. Equation (1) is immediate and universal for integer Sidon rulers,
not a fitted law.

At $(k,w)=(6,14)$, the complete census contains 329,108 reflection-canonical
candidates and 66,457 Sidon rulers. Equation (1) strictly improves on $D\ge K$
on **66,455/66,457** rows. Exactly one row attains $D=L_m$:
$A=(0,1,4,10,15,17)$, with $m=11$, $Q=46$, and $D=L_m=17$.

The original `Q_DEFICIT_PROTOCOL.md` reversed this inequality. The executed
first run caught the error; `Q_DEFICIT_ADDENDUM_01.md` records it before the
residual tests. A later $k=4$ run also caught the $w>D$ domain condition; its
invalid negative residual is preserved in the files ending `domain_bug_v1`
and is not used here. These changes are corrections of mistakes, not
post-hoc removal of unfavourable results.

Most importantly, $L_m\le K+w-1$. At $w=\lfloor k^{3/2}\rfloor$ this is only
about $k^2/2+k^{3/2}$. Any Q charge aspiring to the prize-side bridge must
therefore replace a $\Theta(k^2)$ amount of missing information, not merely
polish an $o(k^2)$ residual.

## 3. Exact natural-window measurements on optimal $k=5,\ldots,11$

Here $w=\lfloor k^{3/2}\rfloor=\mathop{\mathrm{isqrt}}(k^3)$. The supplied
optimal-reference marks were revalidated as Sidon; optimality itself was not
re-proved in this lane.

| $k$ | $D$ | $w$ | $m$ | $L_m$ | $D-L_m$ | $Q$ | $Q_{\rm diag}$ | $Q_{\rm off}$ | $X'$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|5|11|11|9|11|0|50|26|24|$122/5$|
|6|17|14|13|15|2|92|40|52|$1868/35$|
|7|25|18|14|24|1|52|24|28|$831/28$|
|8|34|22|19|30|4|114|42|72|$1089/14$|
|9|44|27|24|38|6|128|48|80|$1244/15$|
|10|55|31|30|45|10|198|66|132|$22588/165$|
|11|72|36|31|59|13|198|62|136|$17019/110$|

For $S\in\{Q,Q_{\rm diag},Q_{\rm off},X'\}$, two different candidate laws
were frozen at different stages:

$$D\ge cS\quad\text{(direct)},\qquad D\ge L_m+cS\quad\text{(additive charge)}.$$

On any listed finite set, the largest admissible $c$ is respectively
$\min D/S$ or $\min(D-L_m)/S$. These are retrospective calibration constants,
not theorems outside the listed set.

| finite set | direct $c_Q$ | direct $c_{Q_{\rm off}}$ | direct $c_{X'}$ | additive $c_Q$ |
|---|---:|---:|---:|---:|
|census, 66,457 rows|$17/92$|$17/52$|$105/344$|**0**|
|optimal $k=5..11$|$17/92$|$17/52$|$595/1868$|**0**|
|optimal $k=6..11$|$17/92$|$17/52$|$595/1868$|$1/52$|
|all 61 `RULERS_01` rows|$3/20$|$3/10$|$3/10$|**0**|
|468 algebraic rows|$73/259$|$219/604$|$5621/18839$|$1/16$|
|39,000 greedy rows|$107/212$|$107/140$|$535/952$|$21/80$|

The zero additive constants are caused by actual $D=L_m$ rows with positive
$Q$, $Q_{\rm off}$, and $X'$, both in the census and at $k=5$. They reject the
simple positive additive form, not every nonlinear or multi-window use of Q.
The all-61 direct minima occur at $k=4$; they are displayed rather than
silently dropping that small-order row.

## 4. Scaling, support, and the diagonal/off-diagonal distinction

The 468 algebraic rows (Ruzsa cuts, $k=6,10,12,16,18,22,30,42$) were rebuilt
from raw marks. Every Sidon difference set, diameter, natural-window Q and T
was recomputed; only Q was compared to the earlier saved value. The minimum
$D/Q$ by order was

$$0.625,\ 0.34836,\ 0.30939,\ 0.41696,\ 0.38015,\ 0.28185,\ 0.38889,\ 0.30373.$$

Thus the direct schema has no observed power-law coefficient collapse on that
corpus. It is still only a finite-family observation. In particular, none of
these minima proves $Q=\Omega(k^2)$ uniformly on near-extremal rulers.

On the 24 optimal-reference rulers $k=4,\ldots,27$, diagnostic log--log
least-squares exponents for the statistics themselves were

| statistic | exponent against $k$ | range of $D/S$ |
|---|---:|---:|
|$Q$|1.8512|0.1500 to 0.6181|
|$Q_{\rm diag}$|1.3631|0.3000 to 2.5429|
|$Q_{\rm off}$|2.1047|0.3000 to 0.8929|
|$X'$|2.1751|0.3000 to 0.8424|

These are descriptive short-range fits on selected rulers, not asymptotic
estimates. They nevertheless distinguish two questions: both parts can carry
statistical shortness information (Front 1's result), while a direct
$\Theta(k^2)$ charge appears more plausibly assigned to $Q_{\rm off}$ or $X'$
than to $Q_{\rm diag}$ in this corpus. That is a target for a proof attempt,
not evidence that the required theorem is true.

### The random ensemble does not cover the near-extremal case

As a second stress ensemble, I parsed all 39,000 raw geometric-gap greedy
rulers produced independently by Front 1, rechecked every Sidon set and every
floor-natural-window $(m,Q,Q_{\rm diag},Q_{\rm off})$, and recomputed $T,X'$.
At **every** $k=8,\ldots,20$, the optimal natural-window $m$ is strictly above
the greedy maximum. For example:

| $k$ |8|9|10|11|12|16|20|
|---|---:|---:|---:|---:|---:|---:|---:|
|optimal $m$|19|24|30|31|40|57|88|
|greedy maximum $m$|15|18|20|22|25|34|43|

Therefore the reversed fixed-$m$ correlation and the greedy direct-law tests
cannot be extrapolated to optimal rulers. This is an out-of-support warning,
not a refutation of the optimal measurements. It is also why the apparently
stronger constants in the last row of the previous table do not settle the
near-extremal question.

## 5. Exact diameter-invariance fences

### Fixed absolute windows

Take any Sidon prefix $P$ of $k-1$ marks and put a final mark $x$ at distance
at least $w$ from every prefix mark. Translating only this final mark by
$t\ge0$ preserves $B(w)$ exactly. All cross differences remain at least $w$,
so every one of $m,T,Q,Q_{\rm diag},Q_{\rm off},X'$ is unchanged while $D$
grows by $t$. Only prefix differences lie in a fixed finite set; cross
differences are pairwise distinct for distinct prefix marks and can collide
with that old set for only finitely many $t$. Thus all but finitely many $t$
still give Sidon rulers.

An explicit verified example at $w=14$ is

$$A_0=(0,1,4,10,12,248),\qquad A_{1000}=(0,1,4,10,12,1248),$$

both Sidon, with identical $(m,Q,Q_{\rm diag},Q_{\rm off})=(10,100,40,60)$
and $X'=540/7$, but diameters 248 and 1248. Seven such pairs, based on orders
$k=5,\ldots,11$, passed independent literal-matrix verification.

### Relative windows

For integer dilation $tA$ and any finite list of relative thresholds $\rho D$,
$ta_j-ta_i<\rho(tD)$ iff $a_j-a_i<\rho D$. Hence the complete relative-Q
profile is dilation invariant. On the optimal six-mark ruler, multipliers
$1,2,7$ give diameters $17,34,119$ but identical values at $\rho=1/3,1/2,3/4$.
All seven optimal rows $k=5,\ldots,11$ passed the same test.

These constructions prove that fixed-window or relative-window Q does not
determine or upper-bound diameter. They are **not** misrepresented as an
impossibility proof for every Q-based lower bound. For completeness, if $w$ is an integer and the
short-edge graph $B(w)$ is connected, every adjacent mark gap must be $<w$;
for integer marks this gives the elementary upper bound
$D\le(k-1)(w-1)$.

## 6. What the deficit connection must do next

The tested additive form is closed **only in the precise sense that its sharp
nonnegative coefficient is zero on the stated sets**. The direct form remains
an open empirical hypothesis. To become a bridge ingredient, it needs two
separate uniform ingredients:

1. a structural inequality charging $D$ against Q (most plausibly
   $Q_{\rm off}$ or $X'$ from this diagnostic), with a leading term of order
   $k^2$ on the ruler class being controlled;
2. a quantitative remainder of the exact form required by the bridge—finite
   positive minima $D/S$ do not supply either ingredient.

The immediate discriminating experiment is therefore not another unconditioned
correlation. It should generate or exhaustively enumerate **high-$m$,
near-extremal rulers**, compute Q-residuals in support, and test a frozen
uniform direct inequality with its remainder. If no such derivation exists,
a multi-window occupancy law is structurally better motivated than adding a
single-window Q term to $L_m$, because $L_m$ itself loses roughly half of the
needed $k^2$ scale before Q is introduced.

## 7. Reproduction and verification

Run from `.ultramath/smx0gillp/m4/`:

```bash
python3 q_deficit.py > q_deficit_run.log
python3 q_scaling.py > q_scaling_run.log
python3 q_stress.py > q_stress_run.log
python3 verify_q_deficit.py > q_independent_verification.log
```

The first three scripts use exact integer/Fraction metrics. The last imports
none of them. It regenerated all 329,108 candidates and evaluated literal
$B,C=BB^T-B^TB$ on every one of the 66,457 census rows and all 61 supplied
rulers. It also checked all 11 tabulated $k=17,\ldots,27$ rulers and all seven
absolute-width invariance pairs. Final status: **PASS**.

Artifacts:

- `Q_DEFICIT_PROTOCOL.md`, `Q_DEFICIT_ADDENDUM_01.md`, `_02.md`, `_03.md`:
  frozen tests and disclosed corrections.
- `q_deficit.py`, `q_scaling.py`, `q_stress.py`;
  `q_census_66457.csv` and three `*_results.json` files.
- `verify_q_deficit.py`, `q_independent_verification.json` and `.log`.
- `q_deficit_run_v1.log` and files suffixed `domain_bug_v1`: retained failed-
  expectation/domain runs; not sources for any accepted result above.

The advertised `REVERSED_Q_v1.csv`, its replicate, and `REVERSED_Q_01.py` were
not present in the local Drive mirror. No contents were inferred from their
names. Front 1 owns the fresh-generator reversal replay; this report uses its
raw marks only as the separately disclosed stress ensemble.
