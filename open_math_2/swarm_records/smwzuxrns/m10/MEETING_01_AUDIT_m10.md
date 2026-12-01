# MEETING-01 audit — m10 — lower-side transfer and interpolation

## Outcome

1. **PROOF (external-ingredient scope):** the BHP transfer is correct. A self-contained Bose–Chowla construction and the transfer below give cardinality-error exponent $21/80$ and fixed diameter-excess exponent $61/40$. BHP's analytic proof is used as a published theorem, not replayed here.
2. **Quantifier correction:** there is **no fixed-exponent all-$k$ interpolation gap**. The same prime-gap argument proves a diameter bound for every $k$ at $\theta=0.525$. What remains unproved is the family for **every arbitrarily small** error parameter. A finite template search is not needed for the fixed-exponent corollary.
3. **Li v8:** the source really does assert a prime in $[x-x^{0.52},x]$ for all sufficiently large $x$, and its Theorem 14 separately states the $13/50$ Sidon consequence. The transfer arithmetic is correct: $0.52/2=13/50$. **GUESS / UNVERIFIED SOURCE ASSERTION** is the appropriate programme grade for using Li as an unconditional input, under the audit's three-label rule; the implication from Li's theorem is **PROOF (conditional)**. This is a verification grade, not a counterexample.
4. **COMPUTATION:** two reproducibility/presentation weaknesses in Li v8 were confirmed: the displayed final loss arithmetic gives equality $0.996$, not strict ${}<0.996$; and the two $\theta=0.52$ lower-bound ancillary programs perform no numerical calculation as shipped on Linux. Neither observation disproves the theorem, but neither is a certificate for it.

No asymptotic upper-side, award, or literature-priority assertion is made here.

## 1. Definitions and grade convention

Let
$$F(N)=\max\{|A|:A\subseteq\{0,\ldots,N-1\}\text{ is Sidon}\},$$
and let $g(k)$ be the least diameter $\max A-\min A$ of a $k$-element integer Sidon set. Translation gives the exact finite relation
$$g(k)\le N-1\quad\Longleftrightarrow\quad F(N)\ge k.$$

“PROOF (external-ingredient)” below means that the construction and transfer are checked here, while the named prime-interval theorem is an input. “COMPUTATION” means code run in this VM or direct source-file inspection. Li's unrefereed analytic argument was not promoted to PROOF merely because its statement was located.

## 2. Prime-interval inputs: exact statements

**BHP — PROOF (published external theorem).** Baker, Harman and Pintz, *The difference between consecutive primes, II*, Theorem 1, states that for all $x>x_0$, the interval
$$[x-x^{0.525},x]$$
contains prime numbers. The original paper was downloaded and its Theorem 1 inspected. It also notes that $x_0$ could in principle be made effective. No effective threshold is needed for an asymptotic $O$-bound.

**Li v8 — source assertion only for this audit.** Runbo Li, arXiv:2308.04458v8 (16 October 2025), Theorem 1 states that for all sufficiently large $x$,
$$[x-x^{0.52},x]$$
contains prime numbers. The abstract page lists a 44-page paper and no journal reference; v2 is marked withdrawn, while v8 is the current version inspected here. These are bibliographic facts, not assessments of later versions' correctness.

It is convenient to write $P(\theta)$ for the assertion that there are $C,x_0$ such that every $x\ge x_0$ has a prime in $[x-Cx^\theta,x]$. BHP gives $P(0.525)$ with $C=1$; Li asserts $P(0.52)$ with $C=1$. Either form implies a consecutive-prime gap $O(p^\theta)$.

## 3. Bose–Chowla construction: self-contained algebra

**PROOF.** For a prime $q$, let $\mathbb F_{q^2}$ be a quadratic extension of $\mathbb F_q$, and let $\gamma$ generate its cyclic multiplicative group. Put $n=q^2-1$ and
$$B=\{b\in\mathbb Z/n\mathbb Z:\gamma^b=\gamma+c\text{ for some }c\in\mathbb F_q\}.$$
There is exactly one $b$ for each $c$, so $|B|=q$.

Suppose $b_1+b_2=b_3+b_4\pmod n$, with $\gamma^{b_i}=\gamma+c_i$. Multiplying gives
$$(\gamma+c_1)(\gamma+c_2)=(\gamma+c_3)(\gamma+c_4),$$
hence
$$\gamma(c_1+c_2-c_3-c_4)=c_3c_4-c_1c_2.$$
If $c_1+c_2\ne c_3+c_4$, this displays $\gamma$ as an element of $\mathbb F_q$, impossible. Thus the two unordered pairs have the same sum and product, so $\{c_1,c_2\}=\{c_3,c_4\}$, and then $\{b_1,b_2\}=\{b_3,b_4\}$. Therefore $B$ is a modular Sidon set, including doubles among the sums.

Choose representatives $0\le b<q^2-1$. An equality of integer sums reduces modulo $n$, so these representatives form an ordinary integer Sidon subset of $\{0,\ldots,q^2-2\}$. In particular its diameter is at most $q^2-2$.

**COMPUTATION (finite examples only).** `scripts/audit_lower_transfer.py` independently built these sets in $\mathbb F_{q^2}$ for $q=3,5,7,11$. It found primitive elements, constructed all $q$ logarithms, and checked all $q(q+1)/2$ unordered modular sums including doubles and all $q(q-1)$ nonzero directed differences. Every check passed. The exact marks and counts are in `artifacts/lower_transfer.out`. These examples illustrate, but do not replace, the proof above.

Attribution-safe wording for this ingredient is **Bose–Chowla with the Chowla modular-to-integer transfer**. Hou–Zhao's introduction credits Singer and Bose together with Chowla's transfer; Balasubramanian–Dutta's Theorem B uses Bose. “Singer/Bose + BHP” is understandable shorthand but omits the transfer step.

## 4. The two transfers

### 4.1 Cardinality scale — PROOF modulo $P(\theta)$

For large $N$, apply $P(\theta)$ at $x=\sqrt N$. There is a prime $q$ with
$$\sqrt N-CN^{\theta/2}\le q\le\sqrt N.$$
The construction in Section 3 fits inside $\{0,\ldots,N-1\}$, since $q^2\le N$. Therefore
$$F(N)\ge q\ge\sqrt N-CN^{\theta/2}.$$
All sufficiently small $N$ are absorbed into the implied constant. Thus
$$\text{prime-interval exponent }\theta
\quad\Longrightarrow\quad
\text{cardinality-error exponent }\theta/2.$$

This direct argument uses only one prime just below $\sqrt N$; it does not interpolate rulers between successive algebraic orders.

### 4.2 Diameter scale, for every $k$ — PROOF modulo $P(\theta)$

The consecutive-gap form of $P(\theta)$ says that the least prime $q\ge k$ satisfies $q=k+O(k^\theta)$, uniformly for all large $k$. Taking any $k$ marks from the $q$-mark construction gives
$$g(k)\le q^2-2=k^2+O(k^\theta)(k+q)+O(k^{2\theta})
=k^2+O(k^{1+\theta}),$$
because $0<\theta<1$. Small $k$ are absorbed into the constant. Thus the fixed diameter consequence already holds **for every $k$**:
$$\theta\quad\Longrightarrow\quad g(k)=k^2+O(k^{1+\theta}).$$

### 4.3 Exact exponent ledger

`Fraction` arithmetic in the run script produced:

| Input | $\theta$ | Cardinality exponent $\theta/2$ | Diameter excess $1+\theta$ | Grade of transfer |
|---|---:|---:|---:|---|
| BHP | $21/40=0.525$ | $21/80=0.2625$ | $61/40=1.525$ | PROOF (BHP input) |
| Li v8 assertion | $13/25=0.52$ | $13/50=0.26$ | $38/25=1.52$ | PROOF (conditional on Li) |

The cardinality-exponent difference is exactly
$$\frac{21}{80}-\frac{13}{50}=\frac1{400}.$$
These equalities are **COMPUTATION**; their transfer column has the scopes stated above.

## 5. What the interpolation gap actually is

Consider the two uniform families, with implied constants allowed to depend on $\eta$:
$$\text{(A)}\qquad F(N)\ge\sqrt N-O_\eta(N^\eta)
\quad\text{for every }\eta>0,$$
$$\text{(B)}\qquad g(k)\le k^2+O_\eta(k^{1+2\eta})
\quad\text{for every }k\text{ and every }\eta>0.$$

**PROOF (equivalence by scaling).** If (A) holds, choose $N=k^2+Ck^{1+2\eta}$ (rounded up), with $C$ large compared with the error constant. Then $F(N)\ge k$, so $g(k)\le N-1$. Conversely, if (B) holds, choose $k=\sqrt N-CN^\eta$ (rounded), again with $C$ large enough that $g(k)\le N-1$; then $F(N)\ge k=\sqrt N-O(N^\eta)$. Floors, ceilings, additive $1$, and finitely many small cases are absorbed into the constants. This is the same fixed-$\eta$ scaling argument as in `cycle_f.md`, with the parameter quantifiers made explicit.

Consequently:

- BHP proves (B) at the **fixed** $\eta=21/80$ and hence at every larger fixed $\eta$ by weakening.
- Li would prove it at the fixed $\eta=13/50$, conditionally on Li Theorem 1.
- Neither fixed value proves (B) for **every** $\eta>0$. That all-small-$\eta$ statement is the unresolved interpolation target.
- Failure of a particular split-and-compress template family does not affect the fixed-exponent BHP corollary.

**Ledger grade:** the statement “the programme has obtained no all-small-$\eta$ interpolation theorem” is consistent with the artifacts inspected. A statement lacking the $\forall\eta>0$ quantifier and saying only that no all-$k$ bound was obtained would be too strong: Section 4.2 supplies one at $61/40$.

## 6. Li v8: exactly what was and was not verified

### 6.1 Statements confirmed by source inspection — COMPUTATION

- Theorem 1 is exactly the all-large-$x$, $0.52$ interval assertion quoted above.
- Theorem 2, as displayed, instead has interval length $x^{\theta+\varepsilon}$ on both the prime-count difference and its numerator, for $0.52\le\theta\le0.525$ and $\varepsilon>0$.
- Section 5 ends with the explicit exact-$0.52$ assertion
  $$\pi(x)-\pi(x-x^{0.52})\ge0.004\,\frac{x^{0.52}}{\log x}.$$
- Section 7 says that $\varepsilon$ is ignored because the same method works slightly below $0.52$, for example at $0.52-10^{-100}$.
- Theorem 14 states, in the paper's notation,
  $$S_n=n^{1/2}+O(n^{13/50}),$$
  and calls the first part a direct corollary of Theorem 1. It points to Ding's Lemma 2.3 for the analogous $0.525$ argument.

Thus the programme quoted Li's claimed exponent correctly. Moreover, the $13/50$ Sidon application is explicitly present in v8; it is not merely our extrapolation. Section 4 above nevertheless gives the transfer independently rather than relying on Theorem 14.

### 6.2 Presentation and reproducibility findings — COMPUTATION, limited scope

**(i) Theorem 2 is not, by itself, a formal proof of Theorem 1.** Setting $\theta=0.52$ in the displayed Theorem 2 proves occupancy of the longer interval of length $x^{0.52+\varepsilon}$, not necessarily of $[x-x^{0.52},x]$. The exact-$0.52$ assertion is instead made separately in Section 5 and supported by the “slightly smaller $\theta$” remark in Section 7. This is a quantifier/presentation issue in the derivation “Theorem 1 is a direct corollary of Theorem 2,” not a counterexample to Theorem 1. Similar suppression-of-$\varepsilon$ conventions occur in sieve arguments, so the underlying method would have to be checked before treating this as more than a presentation gap.

**(ii) The displayed final margin arithmetic is not strict.** At the end of Section 5 the total loss is written as
$$2\times0.241+0.514<0.996.$$
Exact rational replay gives
$$2(0.241)+0.514=0.996=\frac{249}{250},
\qquad 1-0.996=0.004=\frac1{250}.$$
The displayed decimals therefore do not justify the strict ${}<0.996$ step. Unrounded estimates could repair the presentation, but they are not certified by this display. The paper's table also says $LB(0.520)>0.004$ while the final displayed conclusion is $\ge0.004$. No conclusion about the true unrounded loss is drawn here.

**(iii) The two supplied lower-bound programs do not reproduce a number as shipped.** The unmodified ancillary files `LB_520_160_1.cpp` and `LB_520_160_2.cpp` were compiled with `g++ -std=c++17 -O2 -pthread`. In each `main`, the integration calls and their `cout` statements are commented out; `system("pause")` remains. Each run produced only
```text
sh: 1: pause: not found
```
and returned status 0 because the `system` return value is ignored. Some earlier floating-point results are preserved in comments, but the shipped `main` functions perform no check. The scripts and logs are in `scripts/check_li_ancillary.sh` and `artifacts/LB_520_160_*.log`.

These are audit findings about the numerical exposition, not a refutation of the sieve lemmas.

### 6.3 Logical status for the programme

- **GUESS / UNVERIFIED SOURCE ASSERTION:** Li's $0.52$ theorem as an unconditional programme input. Its 44-page analytic argument, new arithmetic information, and numerical sieve bounds were not independently proved here.
- **PROOF (conditional):** if Li Theorem 1 holds, then Sections 4.1–4.2 give exponents $13/50$ and $38/25$ respectively.
- **COMPUTATION:** the paper states both the prime theorem and the $13/50$ Sidon consequence; the exponent arithmetic and the three presentation findings above were checked locally.

No inference is made from a preprint's existence to either truth or falsity.

## 7. Ledger corrections and wording recommendations

| Location | Finding | Recommended correction |
|---|---|---|
| `results/meeting01/drive/GPT_CYCLE_1.md`, Section F | “$g(k)\le\ldots$ for every $k$” is immediately followed by “We obtained no such theorem,” while the $\forall\eta>0$ parameter quantifier is not in that sentence. Read literally, it conflicts with the fixed $61/40$ corollary. | Say: “Direct interpolation **for every $\eta>0$** was not obtained. BHP already gives the fixed bound $g(k)=k^2+O(k^{61/40})$ for every $k$; Li v8 would give exponent $38/25$ conditionally.” |
| `results/meeting01/STATUS.md`, “Nothing better is known unconditionally” | This is a literature-wide status assertion beyond the local verification evidence, and it obscures the precise status of Li's assertion. | Use a programme-scoped sentence: “No sharper unconditional input has been independently verified by this programme; Li v8 asserts $\theta=0.52$, with conditional consequence $13/50$.” |
| `results/meeting01/LIT_CHECK_v1.md`, row 5a | CONFIRMED is valid for the $O(N^{21/80})$ statement. Balasubramanian–Dutta's printed Lemma 2 proof starts from $p_{k+1}-p_k\ll p_k^{0.525}$ but then suppresses the implied constant while stating a unit-constant inequality. | Keep the ledger in big-$O$ form. Do not infer a universal constant $1$ from that gap-proof paragraph alone. BHP Theorem 1's exact unit-length interval statement is the cleaner input for the direct proof in Section 4.1. |
| `results/meeting01/MEETING_01_PLAN.md` and `results/MASTER_PLAN.md` lower-side lines | “An all-$k$ diameter theorem” must include the all-small-parameter quantifier; otherwise BHP already supplies such a theorem at a fixed exponent. | Write “an all-$k$ diameter theorem **for every arbitrarily small error parameter**,” or name the fixed exponent intended. |
| Attribution shorthand | “Singer + BHP” is not the complete mechanism used in the elementary proof here. | Credit Singer/Bose–Chowla constructions, Chowla transfer, and BHP; credit Runbo Li only for the separately labelled $0.52$ assertion. Hou–Zhao records the $21/80$ consequence in its introduction. |

`cycle_f.md` already has the crucial “for every $\eta>0$” wording and correctly labels Li as not independently reproduced. Those parts survive this audit.

## 8. Reproducibility package and limits

Run from this member directory:

```bash
python3 scripts/audit_lower_transfer.py > artifacts/lower_transfer.out
bash scripts/check_li_ancillary.sh
```

`scripts/fetch_sources.sh` records the public-source download commands. `artifacts/source_sha256.txt` fixes the exact PDFs and ancillary files inspected. The Li PDF SHA-256 is
`b16c709be1c33506bf9877a1770ab5209664d7460bab9b015e58e2f1095cc816`.

Primary/reference texts inspected:

- Baker–Harman–Pintz (2001), Theorem 1, [DOI](https://doi.org/10.1112/plms/83.3.532); [paper copy](https://www.cs.umd.edu/~gasarch/BLOGPAPERS/BakerHarmanPintz.pdf).
- Balasubramanian–Dutta, [arXiv:2409.01986v2](https://arxiv.org/abs/2409.01986v2), Theorems B–C and Lemma 2.
- Hou–Zhao, [arXiv:2607.01169](https://arxiv.org/abs/2607.01169), introduction, including the stated $F(N)$ lower bound and construction/transfer attribution.
- Runbo Li, [arXiv:2308.04458v8](https://arxiv.org/abs/2308.04458v8), Theorems 1–2 and 14, end of Section 5, start of Section 7, and the two ancillary source files named above.

Not checked: BHP's analytic proof, Li's analytic proof, Mathematica notebooks, interval-arithmetic validation of Li's floating-point integrations, or the finite split-template census. No numerical result from the unaudited template census is used in the transfer proofs.

## Bottom line

Keep $21/80$ as the programme's verified BHP-based exponent, with the fixed all-$k$ diameter exponent $61/40$ stated alongside it. Replace the ambiguous interpolation wording by the all-small-$\eta$ quantifier. Keep Li's $13/50$ consequence explicitly conditional: its source statement and transfer are confirmed, but its analytic proof is not independently verified, and the inspected numerical material is not an executable certificate as shipped.
