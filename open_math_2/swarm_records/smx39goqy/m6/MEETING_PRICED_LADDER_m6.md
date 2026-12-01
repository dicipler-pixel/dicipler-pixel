# Priced quadratic certificate: independent algebra and ladder fitting (m6)

**Direction:** d5 identities and Step 3b fitting; no pool enumerator or exact-LP solver is claimed here.  
**Source:** Jeromie Beasley, *Count Me as One, with the Dirac Anchor Recovered*, v4, 20 Nov 2026, DOI [10.5281/zenodo.24403983](https://doi.org/10.5281/zenodo.24403983). I downloaded the TeX source, not the task summary. Its 109909 bytes have MD5 `a458d47be0f06c402c117c96877b85cb` (matching Zenodo) and SHA256 `26fadae242f4bf7760604ccaa9ad4912d7fe21c9c438f1b42125d5d69975c271`.

## Kill line, recorded before fitting any pool-derived price vector

The ladder reading fails on two independent pools if (i) every $T\in\{1,2,3,6,34,35\}$ deletes no atom all-ones does not, and (ii) the optimal price vector's per-step $T_n$ are not constant. This m6 report records that test verbatim; only synthetic sequence controls have been run at this point. A pool death verdict requires the constructive worker's replayed table **and** the actual declared-order LP dual, not an analogy with those controls.

## Scope bullets

- **PROOF:** all polynomial identities and the order-two Apéry recurrence below, including an all-$n$ creative-telescoping certificate.
- **COMPUTATION:** exact-integer/Fraction tables in `LADDER_TABLE_m6.csv`, `SQUARING_TABLE_m6.csv`, `APERY_TABLE_m6.csv`, `IDENTITY_CHECKS_m6.csv`, and the synthetic `FIT_*_m6` files.
- **OPEN:** no claim is made from this direction about either pool's deletion count, its LP optimum, or its actual optimal-dual fit until those data arrive and are independently replayed.
- **NO $h(N)$ CLAIM:** nothing here bounds optimum Golomb-ruler sizes. A003022 and pool exhaustion are calibration, not prize progress.

## 1. What the paper itself says, and what I re-derived

Paper K18 defines $t_0=2$, $t_1=T$, $t_{k+1}=Tt_k-t_{k-1}$. K21 displays the $T=1,3,6$ ladders. K22 cites the fact that $\lambda^2-34\lambda+1$ is Apéry's limiting polynomial. K23 states the Catalan factorisation, the saddle-unit identities, and the middle-coefficient factorisation. Crucially, the paper's own **Scope** paragraph says that the external Catalan and Apéry transports are “recorded and cited, not proved here.” I therefore do not attribute the binomial-sum recurrence proof below to that paper.

I independently recomputed K18/K21, all three K23 items, and the squaring law. I did not re-derive any knot geometry or the paper's Lean repository. The source does not print $u_n=\sum_k\binom nk^2\binom{n+k}k^2$ or its variable-coefficient recurrence; those come from the experiment statement and are proved anew below.

The recomputed ladders include

$$L(1)=2,1,-1,-2,-1,1,2,\qquad L(3)=2,3,7,18,47,123,322,$$

and $L(6)=2,6,34,198,1154$, with the exact entries in `LADDER_TABLE_m6.csv`. Also $L_n(2)=2$ for every $n$.

## 2. The recurrence that really appears twice

### 2.1 Squaring law — PROOF in any commutative ring

Assume $x^2-Tx+1=0$ and put $S=T^2-2$. Polynomial division gives the identity

$$x^4-Sx^2+1=(x^2-Tx+1)(x^2+Tx+1).$$

Despite its triviality, this is the entire mechanism. Hence $x^2$ satisfies $\lambda^2-(T^2-2)\lambda+1=0$. Independently, the recurrence immediately gives $t_2(T)=T^2-2$. Thus $6\mapsto34=t_2(6)$ and $3\mapsto7=t_2(3)$. Exact residuals for all six requested source $T$ values are zero in `SQUARING_TABLE_m6.csv`. There is no need to assert that the displayed quadratic is a *minimal* polynomial in degenerate cases.

### 2.2 Apéry sum and recurrence — PROOF for every $n$

Let $F(n,k)=\binom nk^2\binom{n+k}k^2$ and $u_n=\sum_{k\in\mathbb Z}F(n,k)$, with binomials zero outside their natural range. Define

$$R(n,k)=\frac{4k^4(2n+3)(2k^2-3k-4n^2-12n-8)}{(n+1-k)^2(n+2-k)^2},\qquad G=RF.$$

The following exact rational-function identity holds for the forward shifts:

$$(n+1)^3F(n,k)-(34n^3+153n^2+231n+117)F(n+1,k)+(n+2)^3F(n+2,k)=G(n,k+1)-G(n,k).$$

This is independently checkable without a summation package after dividing by $F(n,k)$, using

$$\frac{F(n+1,k)}{F(n,k)}=\left(\frac{n+1+k}{n+1-k}\right)^2,$$

$$\frac{F(n+2,k)}{F(n,k)}=\left(\frac{(n+1+k)(n+2+k)}{(n+1-k)(n+2-k)}\right)^2,\qquad
\frac{F(n,k+1)}{F(n,k)}=\left(\frac{(n-k)(n+k+1)}{(k+1)^2}\right)^2.$$

`verify_identities.py` expands the resulting residual to zero symbolically, with exact coefficients. Boundary handling matters: $R$ has poles at $k=n+1,n+2$, and simply declaring $RF=0$ there is **not** a valid proof (an initial boundary test correctly rejected that shortcut). Instead, sum the identity only over the pole-free interior $0\le k<n$. Since $G(n,0)=0$, this gives $\sum_{0\le k<n}L(n,k)=G(n,n)$, where $L(n,k)$ is the left side.

To include the three remaining atoms, put $B=F(n,n)=\binom{2n}{n}^2$ and $G(n,n)=gB$, where

$$g=-n^4(2n+3)(2n^2+15n+8).$$

Write $r_{j,m}=F(n+j,m)/B$ for the shifted terms that are nonzero. Binomial ratios give

$$r_{1,n}=(2n+1)^2,\qquad r_{2,n}=((n+1)(2n+1))^2,$$

$$r_{1,n+1}=\left(\frac{2(2n+1)}{n+1}\right)^2,\quad
r_{2,n+1}=\left(\frac{2(2n+1)(2n+3)}{n+1}\right)^2,\quad
r_{2,n+2}=\left(\frac{4(2n+1)(2n+3)}{(n+1)(n+2)}\right)^2.$$

With $a_0=(n+1)^3$, $a_1=-(34n^3+153n^2+231n+117)$, and $a_2=(n+2)^3$, the full residual divided by $B$ is exactly

$$g+a_0+a_1r_{1,n}+a_2r_{2,n}+a_1r_{1,n+1}+a_2r_{2,n+1}+a_2r_{2,n+2}=0.$$

The script factors this expression to zero, independently evaluates all 28 pole-free interior checks for $0\le n<8$ over integer/Fraction arithmetic, and directly checks the summed recurrence there. Terms outside $0\le k\le n+2$ vanish. This boundary-corrected summation proves

$$(n+1)^3u_n-(34n^3+153n^2+231n+117)u_{n+1}+(n+2)^3u_{n+2}=0.$$

Replacing $n$ by $n-1$ gives, for $n\ge1$,

$$(n+1)^3u_{n+1}=(34n^3+51n^2+27n+5)u_n-n^3u_{n-1}.$$

Direct binomial sums give $u_0,u_1,\ldots=1,5,73,1445,33001,819005,21460825,584307365,\ldots$; the displayed recurrence residuals at $n=1,\dots,6$ are exactly zero.

At the formal constant-growth limit, dividing the dominant balance by $n^3u_n$ gives $\lambda-34+\lambda^{-1}=0$, hence $\lambda^2-34\lambda+1=0$. This proves the **formal limiting characteristic polynomial**, not by itself a convergence theorem for the ratio. Exact polynomial arithmetic also gives

$$(1+\sqrt2)^4=17+12\sqrt2,\qquad (17+12\sqrt2)^2-34(17+12\sqrt2)+1=0.$$

### 2.3 Catalan and middle-coefficient identities — PROOF

Direct expansion proves, for indeterminate $a$,

$$\lambda^3-a\lambda^2+a\lambda-1=(\lambda-1)(\lambda^2-(a-1)\lambda+1),$$

so $a=35$ yields the unit mode and the trace parameter $34$. Also

$$34n^3+51n^2+27n+5=(2n+1)(17n^2+17n+5).$$

Finally, modulo $t^2+2t-1$, both $t^4(t+2)^4-1$ and $t^4+(t+2)^4-34$ reduce to zero. These checks include K23 item 2, not only the task summary's selected factors.

**Exact conclusion about “twice.”** The same quadratic occurs as Apéry's formal limiting polynomial, as the non-unit Catalan factor, and as the squared $T=6$ ladder polynomial. Those are genuine algebraic incarnations, not independent Sidon evidence. The middle coefficient also factorises exactly as printed in K23. However, no second copy of the **full variable-coefficient Apéry recurrence** is established: the nonzero Catalan sequence residuals in Section 3 distinguish that cubic transport from Apéry's recurrence. Also note the index distinction: Catalan $a=35$ gives quadratic trace $a-1=34$; it does **not** by itself justify injecting the trace ladder $T=35$.

## 3. Exact fitting conventions (Step 3b apparatus)

`fit_prices.py` accepts only a header `n,price`, consecutive indices $0,\dots,N$, and integer or `numerator/denominator` syntax. Decimal/scientific notation is rejected. The caller must state the order (`--order-description`); changing order is changing the tested sequence. For an interior $n$, write $A_n=p_{n-1}+p_{n+1}$. The trace equation is $A_n=Tp_n$, and when $p_n\ne0$,

$$T_n=\frac{p_{n+1}+p_{n-1}}{p_n}.$$

A declared-$T$ residual is $A_n-Tp_n$. The fit status is `EXACTLY_ONE_T`, `NO_SINGLE_T`, `NO_T`, or `UNDETERMINED`; it is not inferred from approximate numerical closeness. All defined $T_n$ must agree, and zero-denominator constraints must also admit that $T$.

**Sparse-dual lemma — PROOF.** Suppose $p_n\ge0$, some interior $p_n=0$, and some entry is positive. Choose a positive entry and a nearest interior zero. The zero has a positive neighbour on the path toward that chosen positive entry, so $A_n>0=p_nT$ is impossible for every $T$. Thus no constant-$T$ fit exists. The all-zero vector alone is `UNDETERMINED`. Zero prices therefore cannot be dropped to manufacture a ladder fit.

The two additional sequence residuals are declared, not left implicit:

$$A^{(\mathrm{Apery})}_n=(n+1)^3p_{n+1}-(34n^3+51n^2+27n+5)p_n+n^3p_{n-1},$$

$$C_n=p_{n+2}-35p_{n+1}+35p_n-p_{n-1}.$$

The latter tests the recurrence whose characteristic polynomial is the palindromic cubic. It is a different kind of test from evaluating that cubic at a number. A squaring residual requires a second fitted sequence $q$: $S_n=T_n(q)-(T_n(p)^2-2)$. Without a partner it is reported `NOT_APPLICABLE`; a tautological $T^2-2=t_2(T)$ is not advertised as price evidence.

**Control, not a pool result.** The Apéry integers themselves have trace ratios

$$T_1=74/5,\quad T_2=1450/73,\quad T_3=33074/1445,\quad T_4=13450/541,$$

so they are not a constant trace ladder even though every Apéry recurrence residual is zero. Their first cubic sequence residuals are $-936,-15024,-285528,-6050760,-138189336$. This cleanly separates “has Apéry's variable-coefficient recurrence” from “satisfies $p_{n+1}+p_{n-1}=Tp_n$.” See `APERY_TABLE_m6.csv` and `FIT_APERY_m6_summary.json`.

## 4. Consequences for constructive ladder injection

These are algebraic facts, not substitutes for the two-pool experiment:

1. **$T=2$ is structurally inert relative to all-ones:** its injected prices are $2,2,2,\ldots$, exactly a positive scalar multiple of all-ones.
2. **$T=1$ has no positive normalisation by scaling:** its raw rungs include both signs. An affine shift, absolute value, clipping, or other positiveification would be a new, separately declared price family, not $L_d(1)$ under positive scaling.
3. **$T=34$ is directly licensed by squaring $T=6$; $T=35$ is not licensed by the Catalan factorisation in the same trace units.** These distinctions must survive any claim of inertness or success.

## 5. Checks run and false certificate

Commands run from this member directory:

```bash
python3 -m unittest -v test_fit_prices.py
python3 verify_identities.py
python3 fit_prices.py PRICE_EXAMPLE_T6_m6.csv FIT_T6_m6 \
  --order-description 'synthetic T=6 ladder, not a pool price vector' --claimed-T 6
python3 fit_prices.py PRICE_EXAMPLE_APERY_m6.csv FIT_APERY_m6 \
  --order-description 'synthetic Apéry integers, not a pool price vector'
python3 fit_prices.py PRICE_EXAMPLE_SPARSE_m6.csv FIT_SPARSE_m6 \
  --order-description 'synthetic zero-denominator control'
python3 fit_prices.py PRICE_EXAMPLE_T6_m6.csv FIT_SQUARING_T6_TO_T34_m6 \
  --order-description 'synthetic T=6 ladder paired with its squared T=34 ladder; not pool data' \
  --claimed-T 6 --square-partner PRICE_EXAMPLE_T34_m6.csv
```

All six unit tests passed; the identity script printed `ALL EXACT IDENTITY CHECKS PASS; deliberate false certificate CAUGHT`. The paired synthetic $T=6/T=34$ run also has common-$T$ and every local squaring residual exactly zero (`FIT_SQUARING_T6_TO_T34_m6_steps.csv`). The deliberate false certificate labels $2,6,34,198$ as $T=7$. Exact residuals at the two interior rungs are $-6$ and $-34$, and both are marked `CAUGHT` in `FALSE_CERTIFICATE_m6.csv`. This is a false algebraic ladder certificate; mixed-slack rule soundness is a separate audit owned by the constructive/hostile directions.

### Named independent review

**COMPUTATION / REVIEW BY m5, exact scope stated.** Worker m5 independently implemented `review_identities.py`, checked the paper's TeX MD5, recomputed the Apéry binomial sums, recurrence residuals, trace ratios, Catalan/squaring polynomial identities and false-$T=7$ residual, and reproduced the synthetic Apéry fitting table. Their `identity_replay.csv` records `PASS_SYMBOLIC_PLUS_20_INTEGER_SCOPES` for the repaired all-$n$ singular-boundary certificate and `NONCONSTANT` for the trace fit. Their board findings f21/f26 also correctly rejected my initial natural-$G=0$ shortcut and supplied an independent boundary repair with $G(0,1)=-108$, $G(0,2)=-288$. The current m6 proof uses the equivalent explicit-upper-atom correction above. **m5's final review f29 is PASS after the f20 repair**, with the upper-atom ratios independently checked and no remaining boundary objection to the current file. This review covers the algebraic identities and synthetic controls, **not** any pool fit or pool deletion claim. Review artifacts: `.ultramath/smx39goqy/m5/review_identities.py`, `.ultramath/smx39goqy/m5/identity_replay.csv`, and `.ultramath/smx39goqy/m5/synthetic_apery_fit_replay.csv`.

## 6. Prize path, limitation, and repair

The only possible prize path is a **$k,D$-uniform** distance-indexed price or rule scheme, ideally proved parametrically to delete a quantified residual family as $N$ grows. A finite searched dual, a synthetic Apéry sequence, and repeated occurrences of $34$ give no asymptotic theorem and no $h(N)$ statement. At present this direction supplies no such uniform Sidon rule and makes no claim that one exists.

REPAIR: if the actual ordered dual is nonconstant or zero-degenerate, do not fit a nonlinear trend to arbitrary LP basis order. First prove a deterministic dual-selection rule and test index-invariant aggregations (distance only, then atom-minimum-repeated-distance only) with a predeclared index origin. A win still requires a parametric $k,D$ rule, not another finite fit.

NEEDS: m3's actual optimal dual CSVs with declared orders before any pool fitting verdict is entered here; m5's named independent review covers the algebra and synthetic controls, not pool data.

FOR THE OWNER: The number 34 really does recur by an exact squaring mechanism, but no algebraic identity in this report puts a Sidon certificate on that ladder or advances the $h(N)$ prize bound.
