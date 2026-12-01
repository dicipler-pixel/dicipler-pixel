# MEETING-01: structural limits from the two conditioned-price breakers

**Member m2, direction d4.** Credit for the models and planted constructions is to GPT/Codex in `GPT_CYCLE_1.md`, `slot_geometry.md`, `hidden_band.py`, and `Codex_Multilift_v1.md`. The shared-profile price table tested below is m4's work. All finite assertions here were rebuilt and checked with exact integers or `Fraction`s; the expanded JSON was then checked by a second script with independent aggregation code.

## Outcome and scope

- **PROOF (dual algebra, every finite support):** every model-3-feasible law imposes a nonpositive expected score for every nonnegative conditioned price vector. Consequently a pointwise-strict dual separator cannot be positive on every atom of such a law.
- **PROOF (moving-parallelogram family):** the sharpest general conditional load on a duplicate band is exactly $4/(q+1)$, not merely an upper bound observed on samples. This gives a quantitative inequality for every nonnegative price vector.
- **PROOF (bounded zero-extensions):** a price family zero-extended with bounded physical position support or bounded physical length support cannot give strictly positive scores on all physical scalings of a fixed non-Sidon ruler. In the former case the scaled score is zero; in the latter it is nonpositive.
- **EXACT COMPUTATION:** m4's actual shared-profile transfer, with support $a\le20$, $d\le16$, scores zero on every atom in ten mover cells and zero on the exact Bose multiple-copy witness below. This is compatible with model-3 feasibility, so it does **not** invalidate m4's $(8,33)$ certificate or a future fixed-cell $(9,43)$ test. It does mean that the transfer supplies no positive separating charge on these planted instances; the mover stress test is vacuous for this zero-extension.
- **EXACT COMPUTATION / partial positive example:** a single duplicate-slot price has strictly negative mover mean for every $q>3$ and score $+1$ on the multiple-copy witness. Thus sparse prices are not ruled out algebraically in general. This one-price functional is not a global infeasibility certificate and gives no diameter bound by itself.

This member did not compute a new model-3 minimum diameter. These results concern generalization mechanisms, not the truth of the finite $(9,43)$ LP.

## 1. Exact dual criterion

Let $\Omega$ be any finite set of ordered rulers with the same $(k,D)$. For an interior-mark event $E=(i,a)$, write

$$A_{E,d}(X)=\mathbf 1_{\{x_i=a\}}(R_d(X)-1),\qquad
S_p(X)=\sum_{E,d}p_{E,d}A_{E,d}(X),\quad p_{E,d}\ge0.$$

Model 3 asks for $\mu_X\ge0$, $\sum_X\mu_X=1$, with $\sum_X\mu_XA_{E,d}(X)\le0$ for every $E,d$. A sufficient exact infeasibility certificate is therefore

$$\min_{X\in\Omega}S_p(X)>0.$$

(Farkas also gives necessity over the complete finite configuration set, but only sufficiency is used here.) For every model-3-feasible $\mu$,

$$\mathbb E_\mu S_p=\sum_{E,d}p_{E,d}\,\mathbb E_\mu A_{E,d}\le0,
\qquad\text{hence}\qquad \min_{X\in\operatorname{supp}\mu}S_p(X)\le0. \tag{1}$$

This is the correct stress test. It does **not** say that a valid dual must be nonpositive on every individual non-Sidon atom: positive atom scores may be balanced by negative ones. Nor does a deterministic non-Sidon multiple-copy atom have to obey (1), because that atom violates the model-3 budgets.

## 2. Moving parallelogram: exact load theorem

The construction starts with $(0,10,12,17,19,50)$. To put the repeats beyond a prescribed finite rank band, insert rational dummy marks between 17 and 19 avoiding every new repeated base length, as in GPT's construction. Clear denominators and take a sufficiently large common scale $C$. Jitter the four coordinates as

$$10C+u,\quad12C+v,\quad17C+w,\quad19C+z,
\qquad 0\le u,v,w,z<q,\quad u+z=v+w,$$

with the uniform law on the solutions. Every atom has exactly two repeated lengths,

$$2C+(v-u)\quad\text{and}\quad7C+(w-u),$$

each of multiplicity two, and no other repeats. Increasing $C$ keeps all other physical base-length bands disjoint. The supplied scale also makes both pointwise subset tails hold; my finite replay checked those tails directly.

### Atom and fiber counts

Let $r_s$ be the number of pairs in $[0,q)^2$ with sum $s$. The atom count is exactly

$$N_q=\sum_s r_s^2=\frac{q(2q^2+1)}3.$$

After fixing any one of $u,v,w,z$, the minimum fiber size is exactly

$$f_q=\frac{q(q+1)}2.$$

For fixed $u$ this is the sliding sum $\sum_{s=u}^{u+q-1}r_s$; symmetry gives the other coordinates.

Now fix also one duplicated displacement, either $v-u$ or $w-u$. Together with $u+z=v+w$, these equations leave at most $q$ atoms in the fiber. Each contributes load two at that physical length. Hence the conditional expected load is at most $2q/f_q=4/(q+1)$. Equality occurs at $u=0$, physical length $2C$: the fiber has $f_q$ atoms and exactly $q$ have $v=0$, giving total load $2q$. Thus

$$\max_{E:\Pr(E)>0}\ \max_{\text{duplicate }d}\mathbb E[R_d\mid E]=\frac4{q+1}, \tag{2}$$

with the same $4/(q+1)$ as an upper bound for every realized event and duplicate length. The maximum conditional load over all events and distances is at most one when $q\ge3$.

### Consequence for every price family

Let $\Delta_q$ be the set of lengths in either duplicate band. For $d\notin\Delta_q$, $R_d\le1$ atomwise. Therefore every nonnegative price vector obeys

$$\boxed{\quad
\mathbb E_\mu S_p\le-\frac{q-3}{q+1}
\sum_{\substack{E,d\\d\in\Delta_q}}p_{E,d}\Pr_\mu(E)\le0.
\quad} \tag{3}$$

In particular, a scale-invariant or rank-pattern formula giving the same positive score on every mover atom is impossible. More generally, strict positivity on every mover atom contradicts (1), regardless of sparsity or rank window.

### A nonzero algebraic survivor

Put one unit price on $E=\{u=0\}$ and $d=2C$. Then

$$\Pr(E)=\frac{3(q+1)}{2(2q^2+1)},\qquad
\mathbb E_\mu S_p=\frac{3(3-q)}{2(2q^2+1)}. \tag{4}$$

The atom scores range from $-1$ to $+1$; the mean is zero at $q=3$ and strictly negative for $q>3$. This illustrates why a positive score on selected dirty atoms is not, by itself, a certificate.

## 3. Bounded physical zero-extensions cannot be universal atom separators

Let a transfer rule use only prices at positions $a\le A$ or only prices at lengths $d\le L$, independently of $D$. Start with any fixed non-Sidon ruler $Y$ and scale every coordinate by an integer $\lambda$.

- **Bounded position support:** once all its interior positions exceed $A$, no priced event occurs, so $S_p(\lambda Y)=0$.
- **Bounded length support:** for $\lambda>L$, every positive priced $d\le L$ is absent from $\lambda Y$. Every summand is $-p_{E,d}\mathbf1_E\le0$, so $S_p(\lambda Y)\le0$.

Thus neither kind of physical zero-extension can give a positive score on every scaled non-Sidon atom. A successful scale-uniform family must let its physical support move or grow, or else argue only at carefully restricted finite cells rather than claim universal support recognition.

## 4. Multiple-copy witness: related but logically different breaker

Using Codex's `Bose_p251` cyclic Sidon seed, I independently checked all $251\cdot250=62{,}750$ ordered modular differences and regenerated the shortest stride-five arc at cyclic start 120 (zero-based). Copying its two selected offsets gives the exact ruler in `m2_multicopy_bose251_b3_t2.json`, with

$$K=253,\qquad D=63{,}299,\qquad K^2-D=710.$$

Its only repeated lengths are

$$R_{299}=R_{63000}=2,$$

with duplicate rank-length pairs $(1,5)$ and $(247,251)$ respectively. Both pointwise tails pass, each having exact minimum doubled slack zero. This is the finite $b=3,t=2$ example credited to Codex.

A deterministic law on this atom violates the unconditioned, hence also the conditioned, slot budgets. It is therefore **not** a model-3-feasible mixture counterexample. Its role is to kill price schemes that rely only on bounded-rank exclusions or that claim positive pointwise separation while pricing no repeated length.

For any price table whose lengths are confined to $d\le16$, every priced factor on this atom has $R_d\le1$, so its score is nonpositive. The actual m4 shared-profile score is exactly zero. In contrast, one unit price at zero-based event $(i,a)=(1,37)$ and $d=299$ gives score $+1$. Together with equation (4), this shows that sparse prices can respond appropriately in each construction. These are instance-specific functionals, not one common transfer rule and not a global diameter certificate.

Codex's uniform multiple-copy ceiling $2/\sqrt{b(b+2)}$ remains a statement about that construction. Nothing here improves or weakens it, and no asymptotic $h(N)$ assertion is made.

## 5. Exact replay tables (raw values; no fits)

All mover rows below have every atom non-Sidon, maximum conditional load over every event and distance at most one, both pointwise tails satisfied, and m4 transfer score identically zero. `mean` is for the one-price example in equation (4).

| rank separation $r$ | $q$ | $k$ | $D$ | atoms | max duplicate load | mean | min/max atom score |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 4 | 7 | 3,000 | 44 | $4/5$ | $-1/22$ | $-1,1$ |
| 2 | 4 | 8 | 7,400 | 44 | $4/5$ | $-1/22$ | $-1,1$ |
| 3 | 4 | 9 | 18,000 | 44 | $4/5$ | $-1/22$ | $-1,1$ |
| 4 | 4 | 10 | 43,200 | 44 | $4/5$ | $-1/22$ | $-1,1$ |
| 8 | 4 | 14 | 640,000 | 44 | $4/5$ | $-1/22$ | $-1,1$ |
| 1 | 3 | 7 | 2,800 | 19 | $1$ | $0$ | $-1,1$ |
| 1 | 5 | 7 | 3,200 | 85 | $2/3$ | $-1/17$ | $-1,1$ |
| 1 | 7 | 7 | 3,600 | 231 | $1/2$ | $-2/33$ | $-1,1$ |
| 1 | 10 | 7 | 4,200 | 670 | $4/11$ | $-7/134$ | $-1,1$ |
| 1 | 12 | 7 | 4,600 | 1,156 | $4/13$ | $-27/578$ | $-1,1$ |

The fully expanded $(r,q)=(1,4)$ certificate contains 44 rational-weight atoms, 17 realized interior-mark events, and 1,055 realized event-distance rows. The independent verifier recomputed every conditional load from the atoms and weights, checked all 1,055 slacks, and obtained maximum load $1$ and maximum duplicate load $4/5$. Zero-probability events and absent distances are vacuous and need not be listed.

For the multiple-copy row, the exact values are $(K,D,N)=(253,63299,1)$, deterministic maximum conditional load $2$, one-price score $1$, and m4 transfer score $0$. The complete marks and duplicate edges are in the JSON.

There are no fitted parameters in this direction, so there are no fit tables. Raw rows are reproduced in `m2_breaker_table.csv` and `m2_breaker_raw.json`.

## 6. Consequence for the meeting verdict

Under the fixed verdict criterion, this direction is **partial and does not change the verdict by itself**. It neither certifies model-3 infeasibility at a new $(k,D)$ with $D=\operatorname{true\ min}-1$, nor resolves $(9,43)$. It also does not close the encoding: the breakers delimit universal support recognition, not near-minimum finite infeasibility.

For future price extraction, the useful screening rules are:

1. report $\min_X S_p(X)$ and $\mathbb E_\mu S_p(X)$ separately on every planted law;
2. do not call nonpositive mover means a failure of a valid dual, and do not call a zero score a successful separation;
3. require any claimed scale-uniform pointwise family to specify how its physical position and length support changes under scaling;
4. test near-dense multiple-copy atoms separately, because their deterministic laws are not model-3 feasible and need not obey inequality (1).

## 7. Reproduction and artifact inventory

Run from this member directory:

```bash
python3 conditioned_breaker_audit.py
python3 verify_breaker_certificates.py
```

Observed output: both pass; the second prints `PASS_INDEPENDENT_EXACT_REPLAY`.

- `conditioned_breaker_audit.py` — exact generator and first full checker; `# SCRIPT:` contract on line one.
- `verify_breaker_certificates.py` — separate exact aggregation and JSON verifier.
- `m2_mover_certificate_b1_q4.json` — all atoms, uniform rational weight, every realized conditional row and slack.
- `m2_multicopy_bose251_b3_t2.json` — complete multiple-copy ruler, duplicate edges, tails and price scores.
- `m2_breaker_raw.json`, `m2_breaker_table.csv`, `m2_breaker_report.out` — raw results for the table above.
- `m2_independent_verification.json` — second-check summary and SHA-256 hashes.

The m4 table actually tested had SHA-256 `bdf7068900814e485accebba700855753848ca49e795698e5ec6dc2c45ed6d57`. Its finite $(8,33)$ exact certificate is credited to m4; only the proposed zero-extended transfer is evaluated here.
