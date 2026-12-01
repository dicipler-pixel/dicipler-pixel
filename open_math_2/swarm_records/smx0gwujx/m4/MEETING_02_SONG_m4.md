# MEETING 02 — SONG / m4: one-footprint channels

## Outcome

**The literal trick-5 application collapses on genuine rulers.** For a $k$-mark Golomb/Sidon ruler, every occurring positive distance has multiplicity one. Therefore

$$N_1(A):=\#\{d:R_d(A)=1\}=\binom{k}{2}=:K.$$

This is not a small or insignificant correlation: it is a **zero-variance predictor**, so its Pearson/Spearman correlation with diameter or frontier deficit is undefined. I verified this on the complete 66,457-row six-mark census and on all 72 curated/optimal seed records. The report below does not substitute a hand-picked location statistic to rescue the proposed correlation.

Two exact distinctions are useful to the team.

1. The **other book is the holes**, $Z_0=\#\{d:R_d=0\}=D-K$. Hence the frontier deficit $\Delta=k^2-D$ obeys the tautological identity $\Delta=k^2-K-Z_0$. It is $Z_0$, not $N_1$, that records diameter count information.
2. On non-Sidon atoms and pseudo-laws, $N_1$ does vary. There one must distinguish **tight mean load** $\mathbb E[R_d]=1$ from **always singleton** $\Pr(R_d=1)=1$. The exact below-optimum laws at $(8,33)$ and $(11,71)$ have tight/always counts $21/1$ and $26/15$, respectively. These are exact finite support facts, not a diameter law.

No $h(N)$, prize, asymptotic, or priority claim is made.

## 1. Exact bookkeeping

For an anchored ordered atom $A=(0=x_0<\cdots<x_{k-1}=D)$, let

$$R_d(A)=\#\{(i,j):i<j,\ x_j-x_i=d\},\qquad K=\binom{k}{2}.$$

Define

$$N_1=\sum_d\mathbf 1[R_d=1],\quad U=\sum_d\mathbf 1[R_d\ge1],\quad V=\sum_d\mathbf 1[R_d\ge2],$$

$$E=\sum_d(R_d-1)_+,\qquad Z_0=\sum_{d=1}^D\mathbf 1[R_d=0].$$

Since $\sum_dR_d=K$, we have $E=K-U$. Consequently

$$\boxed{N_1=U-V=K-E-V},\qquad \boxed{Z_0=D-U=D-K+E}.$$

A genuine Golomb/Sidon ruler has $E=V=0$, hence $N_1=U=K$ and $Z_0=D-K$. For the frontier deficit,

$$\boxed{\Delta=k^2-D=k^2-K-Z_0.}$$

On a non-Sidon atom, $E\ge1$ and $V\ge1$, so

$$\boxed{N_1\le K-2.}$$

The bound is sharp: $A=(0,1,2,5)$ has exactly one doubled distance, $K=6$, and $N_1=4=K-2$.

More generally, if a law has Sidon support mass $s$, then

$$\boxed{\mathbb E[N_1]\le sK+(1-s)(K-2)=K-2+2s.}$$

Thus $\mathbb E[N_1]>K-2$ forces $s>0$, and $\mathbb E[N_1]=K$ forces $s=1$. The converse is false: a small $\mathbb E[N_1]$ does not estimate diameter or deficit. Imposing $\mathbb E[N_1]=K$ would simply enforce genuine Sidon support, not supply a new low-order relaxation.

### Singleton channels really are invisible to the named pair/tail rows

The pair-slot feature factors as

$$P_{de}=R_d+R_e-R_dR_e-1=(1-R_d)(R_e-1).$$

Therefore $R_d=1$ implies $P_{de}=0$ for every $e$. Likewise $\binom{R_d}{2}=0$ when $R_d=1$, so a singleton channel contributes zero to $C_{\rm tail}$. This confirms the song's local bookkeeping observation exactly. It does **not** say that the mark configuration is otherwise unconstrained.

On a genuine ruler, all occupied channels aresingleton, and $P_{de}$ is $-1$ exactly when both $d,e$ are holes and $0$ otherwise. This is another reason the occupied-singleton count supplies no extra pair-row information.

Finally, $N_1$ is not a linear slot statistic. Edges of one fixed length form paths on the ordered marks, so $0\le R_d\le k-1$, and its per-channel indicator can be written

$$\mathbf 1[r=1]=r\prod_{s=2}^{k-1}\frac{r-s}{1-s},\qquad r\in\{0,\ldots,k-1\},$$

a degree-$(k-1)$ polynomial in $R_d$ (with the empty product at $k=2$). Exact singleton bookkeeping is therefore high-order support information, not an overlooked ordinary-budget row.

## 2. Complete census and genuine seeds — the literal test

The main script independently regenerated every reflection-normalized six-mark candidate with $15\le D\le40$, using unordered pair sums including doubles as an independent Sidon test. It compared the resulting set with all raw marks in the 66,457-row census. The separately written verifier repeated the regeneration and all identities.

| dataset | rows | scope | exact result |
|---|---:|---|---|
| six-mark census | 66,457 | $D=17,\ldots,40$ | $N_1=K=15$ on every row; no repeated channels |
| near-optimal census, $D=17$ | 4 | reflection representatives | $N_1=15$, $Z_0=2$ |
| near-optimal census, $D=18$ | 4 | reflection representatives | $N_1=15$, $Z_0=3$ |
| near-optimal census, $D=19$ | 20 | reflection representatives | $N_1=15$, $Z_0=4$ |
| `RULERS_01` | 61 | $k=4,\ldots,62$ | $N_1=K$ on every row |
| additional optimal references | 11 | $k=17,\ldots,27$ | $N_1=K$ on every row |
| combined optimal reference panel | 24 | $k=4,\ldots,27$ | $N_1=K$ on every row |

Across the census there are exactly $66{,}457\times15=\boxed{996{,}855}$ singleton-channel incidences. Both $N_1$ and $N_1-K$ have zero variance. The same holds after adjusting for $k$ on the curated seeds. No diameter correlation is fitted to these constants; pooling different $k$ would only correlate $K$ with scale and would not be a diameter test.

For the near-extremal cells, with diameter excess $\delta=D-17$ and frontier deficit $\Delta=36-D$:

| $D$ | $\delta$ | $\Delta$ | $N_1$ | $Z_0$ | identity check |
|---:|---:|---:|---:|---:|---|
| 17 | 0 | 19 | 15 | 2 | $\Delta=21-Z_0=19-\delta$ |
| 18 | 1 | 18 | 15 | 3 | $\Delta=21-Z_0=19-\delta$ |
| 19 | 2 | 17 | 15 | 4 | $\Delta=21-Z_0=19-\delta$ |

This answers “do the channels predict the deficit?” literally: **the singleton count does not; the hole count determines it by algebra.**

### Do their locations form a pattern?

The occupied singleton locations are precisely the ordinary difference set $\Delta(A)$, so this is not a new channel subset. There is nevertheless exact nonuniformity worth recording.

The first table below conditions at each $d$ on census rows with $D\ge d$. The near-cell column conditions on the 28 reflection representatives with $D=17,18,19$ and $D\ge d$.

| $d$ | full-census occupied/eligible | near cells occupied/eligible |
|---:|---:|---:|
| 1 | $38507/66457$ | $28/28$ |
| 2 | $35915/66457$ | $27/28$ |
| 3 | $37394/66457$ | $27/28$ |
| 4 | $34568/66457$ | $27/28$ |
| 5 | $35346/66457$ | $26/28$ |
| 6 | $33275/66457$ | $20/28$ |
| 7 | $34107/66457$ | $26/28$ |
| 17 | $26995/66457$ | $21/28$ |
| 18 | $25189/66453$ | $13/24$ |
| 19 | $25878/66449$ | $20/20$ |

The universal near-cell occurrence of length 1 is a real finite pattern; the universal occurrence of 19 in the last row is just the endpoint distance in the $D=19$ stratum. The full histogram is not monotone ($d=3$ exceeds $d=2$, and $d=7$ exceeds $d=6$). No new location score or threshold was selected after inspection. Full exact tables for every $D,d$ are supplied in the artifacts.

## 3. The nontrivial mixture version — exact certified pseudo-laws

I next asked the different question on which $N_1$ can vary: what happens on exact laws supported by non-Sidon atoms? The sources are the independently audited 21-orbit unconditional law at $(8,33)$ and 12-orbit denominator-141 law at $(11,71)$. Every mark tuple, mass, load and statistic was recomputed from raw data using `Fraction`. Reflection changes no $R_d$, so orbit weights suffice.

“Tight” below means $\mathbb E[R_d]=1$; “always singleton” means $\Pr(R_d=1)=1$ over the stated law.

| law | support orbits | frontier deficit | atomwise $N_1$ range | exact $\mathbb E[N_1]$ | tight lengths | always-singleton lengths | Sidon mass |
|---|---:|---:|---:|---:|---:|---:|---:|
| unconditional pseudo-law, $(8,33)$ | 21 | 31 | 14–24 | $13954233505/735694488\approx18.967429731511$ | 21 | 1 | 0 |
| genuine optimal point mass, $(8,34)$ | 1 | 30 | 28 | $28$ | 28 | 28 | 1 |
| unconditional pseudo-law, $(11,71)$ | 12 | 50 | 47–51 | $6967/141\approx49.411347517730$ | 26 | 15 | 0 |
| genuine optimal point mass, $(11,72)$ | 1 | 49 | 55 | $55$ | 55 | 55 | 1 |

Both pseudo-laws satisfy $\mathbb E[R_d]\le1$ for every $d$ and have zero Sidon support. Their low singleton expectations are therefore support diagnostics, not explanations of the one-unit diameter differences. In particular, neither supplies a regression from $N_1$ to $\Delta$.

### The tight/always distinction, explicitly

At $(8,33)$, the tight lengths are $1,\ldots,20,33$. Only length $33$ is always singleton; every length $1,\ldots,20$ is tight in mean but has non-singleton realizations.

At $(11,71)$, the always-singleton lengths are

$$\{1,2,3,4,5,6,7,9,12,13,16,18,22,24,71\}.$$

The 11 additional tight-but-not-always-singleton lengths are

$$\{14,15,17,19,20,21,25,27,28,29,31\}.$$

Thus a tight averaged channel can indeed hide several atomwise futures, but that statement concerns the **law**, not a genuine ruler. At this cell every atom has maximum multiplicity two, and the exact $N_1$ distribution is

$$\Pr(N_1=47)=43/141,\qquad \Pr(N_1=49)=26/141,\qquad \Pr(N_1=51)=24/47.$$

Consequently $N_1=55-2V$ atomwise here. This parity pattern is specific to the certificate, not asserted as a general law.

## 4. Certified-minimizer diagnostics, kept separate

The M4 and pair-slot argmins below-optimum are non-Sidon atoms, not near-extremal genuine rulers. They are useful checks of $N_1=K-E-V$, not an independent random sample. No population correlation is inferred from them.

| certificate argmin | $K$ | $N_1$ | $E$ | $V$ |
|---|---:|---:|---:|---:|
| M4 $(8,33)$ | 28 | 24 | 2 | 2 |
| M4 $(9,43)$ | 36 | 30 | 3 | 3 |
| M4 $(10,54)$ | 45 | 41 | 2 | 2 |
| M4 $(11,67)$ | 55 | 45 | 5 | 5 |
| M4 $(11,68)$ | 55 | 45 | 5 | 5 |
| M4 $(11,69)$ | 55 | 49 | 3 | 3 |
| M4 $(11,70)$ | 55 | 46 | 5 | 4 |
| M4 $(11,71)$ | 55 | 49 | 3 | 3 |
| pair-slot $(11,55)$ | 55 | 16 | 20 | 19 |
| pair-slot $(11,60)$ | 55 | 24 | 16 | 15 |

The five M4 $k=11$ values $45,45,49,46,49$ are not monotone in $D=67,\ldots,71$. This reinforces the negative predictive verdict without turning a selected argmin panel into a statistical ensemble.

## 5. What front 4 contributes

- **Literal answer:** every genuine ruler has exactly $K$ one-footprint channels. Their locations are its difference set. Their count cannot predict shortness or deficit.
- **Correct adjacent measurement:** zero-footprint holes satisfy $\Delta=k^2-K-Z_0$. This is an identity and a baseline, not a new bound.
- **Pair/tail anatomy:** a singleton length contributes exactly zero to every pair-slot feature involving it and to the tail binomial. The proposed invisibility is exact.
- **Useful song trick for future certificate audits:** record both $\mathbb E[R_d]$ and $\Pr(R_d=1)$, and record the two collision books $E,V$. A tight mean load need not be a per-realization singleton. The supplied CSVs make that audit mechanical.
- **Negative result retained:** the two pseudo-laws and ten selected minimizers do not produce a diameter or deficit law. No forced fit was made.

## 6. Reproduction and verification

Run from this member directory:

```bash
python3 song_singletons.py > singleton_run.log
python3 verify_singletons.py | tee independent_verification.log
```

Observed terminal statuses:

```text
ALL_LITERAL_CENSUS_SEED_LAW_AND_MINIMIZER_CHECKS_PASS
ALL_INDEPENDENT_SINGLETON_VERIFICATIONS_PASS
```

The independent verifier checked all 8,191 anchored subsets of diameters at most 13 (7,898 non-Sidon), including 105,530 direct singleton/pair-row zero checks; regenerated all 66,457 census rulers and every saved occupancy table; rechecked all 61 raw `RULERS_01` marks, all 11 raw additional optimal marks and all ten minimizer rows; and independently recomputed both pseudo-laws' masses, per-distance loads, singleton probabilities, exact expectations and support bounds. The sharp $(0,1,2,5)$ witness was checked explicitly.

### Artifacts

- `FROZEN_PROTOCOL.md` — definitions and tests fixed before the response measurements; later notation records both frontier deficit and diameter excess without changing the test.
- `song_singletons.py`, `singleton_run.log` — main exact computation and complete output.
- `verify_singletons.py`, `independent_verification.log` — separately written checks and successful output.
- `singleton_summary.json` — exact summary, input SHA-256 hashes, per-law distributions and tight/always channel lists.
- `census_by_diameter.csv` — all 24 diameter cells, singleton/hole counts and both deficit conventions.
- `census_length_occupancy.csv`, `census_occupancy_by_D_length.csv` — exact location histograms with explicit eligible denominators.
- `rulers_singletons.csv` — all 72 curated/optimal records and their exact singleton sets.
- `exact_law_atoms.csv`, `exact_law_channel_probabilities.csv` — every pseudo-law atom, exact weight, collision anatomy, $\mathbb E[R_d]$ and $\Pr(R_d=1)$.
- `certified_minimizer_singletons.csv` — the ten selected M4/pair-slot argmin diagnostics.

### Scope limits

The additional $k=17,\ldots,27$ rulers are the previously sourced tabulated optimal references; this run verifies their marks and distinct differences, not their optimality from scratch. The two exact pseudo-laws are case studies, not a sample of all possible laws. The ten minimizers are selected certificate argmins. No optimality, margin-shape, capacity, or asymptotic claim is transferred from these finite observations.
