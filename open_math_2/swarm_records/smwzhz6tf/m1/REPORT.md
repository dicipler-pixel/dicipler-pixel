# Independent replay and exact outside-wall/FFT audit

## Outcome and scope

**COMPUTATION, COMPLETE for the stated finite searches.** The packet replay matches every expected value. The 17-pair chart also reproduces exactly, but its numerical convention is **21 strict outside sites per side**, not padding 10. An exact integer NTT convolution agrees with naive convolution and direct unordered-sum enumeration on every raw placement in all 31 ambiguous families. The proposed identification of cross-wall loss with $\binom{c_1}{2}-c_2$ is false except under extra hypotheses; the exact relation is a decomposition into cross, left/left, and right/right conflicts.

No statement here is a uniform bound, an asymptotic claim, or an estimate for $h(N)$.

## 1. Verbatim packet replay

`run.py` is the code block copied verbatim from `attachments/so-i-do-a-60bb/Open_Math_Interval_Capacity_Expedition-2.md`. Its SHA-256 is

```
8e5be33f3da2dad9fbde6de60863098b0a0655930acb5e13b26e319bf19cf7d7
```

`python3 run.py` took 0.66 s in this VM (the different coordinator timing is not a numerical discrepancy) and produced `replay.out`:

- 66,457 normalized rulers, 66,426 spectra classes, 31 ambiguous families, histogram `{2: 31}`;
- padding rows $(p;\text{equal }c_1;\text{different }c_2;\text{probe-missed})$: $(5;18;8;7)$, $(10;21;14;13)$, $(15;23;16;15)$, $(20;20;16;13)$, $(25;22;20;17)$;
- probes `[(2,8),(3,14),(4,10),(1,8)]`, separating 14/14 training and 3/17 held-out pairs;
- hard witness $A=(0,2,7,18,22,31)$ with $c_2=0$, and $B=(0,2,15,20,24,31)$ with the unique compatible pair $(-6,34)$;
- original capacity controls, sharp-arity examples, and both cyclic-cut checks all passed;
- pilot rows `([36,0,0],1,1,5)` and `([35,0,0],2,2,5)` exactly as stated.

The census is complete only for normalized six-mark rulers of integer diameters 15 through 40. It is not a search outside that population.

## 2. Chart conventions and reproduction

The 17 pairs are precisely the packet families with $D>30$; none is sampled or reweighted. In `held_chart.md` they are held-out IDs 0--16, corresponding to global family IDs 14--30 in `fft_wall_spectrum.txt`.

For each ruler separately, with $\min A=0$ and $\max A=D$:

- left candidates are the 21 integers $x\in[-21,-1]$;
- right candidates are the 21 integers $y\in[D+1,D+21]$;
- placements are Cartesian/ordered left-right pairs $(x,y)$. Since the sides force $x<y$, this is also a unique ordering of each unordered pair $\{x,y\}$;
- both rulers of every homometric pair are counted separately, with no reflection or dilation quotient;
- $L,R$ are the subsets passing the respective singleton Sidon checks, and `both` means $|L|\,|R|$, pooled over the 34 rulers;
- joint placements are exact coordinate sets, not merely joint-count vectors;
- a coefficient at $x+y=s$ is used once for that placement. Old sums range over unordered pairs in $A$, doubles included. Sidonicity makes each old sum's responsible $(a,b)$ unique.

Under these conventions the complete held-out computation gives

$$
34\cdot21^2=14994,\qquad \sum |L||R|=2883,\qquad |J|_{\rm pooled}=1013,
$$

so the wall-killed total is $2883-1013=1870$. All 17 exact survivor maps differ. Exactly one pair has equal survivor counts at different locations: held-out ID 7/global 21,

$$
A=(0,4,5,18,26,35),\quad B=(0,4,21,22,30,35),
$$

with 23 survivors for each ruler. The full per-pair counts and both ruler tuples are in `held_chart.md`.

**Padding sensitivity / wording correction (COMPUTATION, COMPLETE at this window).** If padding 10 is used for this same strict-outside chart, the totals are instead 3,400 raw placements, 549 passing both singleton checks, 410 killed, and 139 survivors; only 16/17 survivor maps differ. The unsplit pair is held-out ID 0/global 14, $(0,2,5,14,24,31)$ versus $(0,2,9,12,26,31)$, with zero survivors on both sides. Thus padding 21 is the convention reproducing all collaborator totals; padding 10 cannot be silently attached to that chart.

## 3. Exact convolution and wall spectra

Let $f=1_L$, $g=1_R$, and

$$
H(s)=(f*g)(s)=\#\{(x,y)\in L\times R:x+y=s\}.
$$

For the one-left/one-right outside wall theorem, legal survivor and loss counts are

$$
J=\{(x,y)\in L\times R:x+y\notin A+A\},\qquad
K=|L||R|-|J|=\sum_{s\in A+A}H(s).
$$

`fft_wall.py` computes $H$ by a radix-2 number-theoretic Fourier transform modulo $998244353$. Every coefficient is at most 21, so its least nonnegative residue is the exact integer coefficient; no floating point or rounding is used. The coordinate convention is that convolution index $k$ represents $s=D-20+k$ at padding 21.

For **all 31 families/62 rulers**, the script checks the NTT against naive integer convolution and checks

$$
A\cup\{x,y\}\text{ is Sidon}
\iff x\in L,\ y\in R,\ x+y\notin A+A
$$

by direct unordered-sum enumeration for every raw $(x,y)$, including singleton-illegal placements. That is 27,342 placements at padding 21, of which 14,994 are held out. The held-out arithmetic is $2883=1870+1013$; the training arithmetic is $654=521+133$.

`fft_wall_spectrum.txt` lists, per ruler, every actually active wall term as

```
(sum s, responsible old marks (a,b), coefficient H(s))
```

and `fft_wall_data.json` additionally records the exact killed placements for each such term and all survivor coordinates. Active killing-sum supports differ between the two rulers for all 17 held-out homometric pairs; their coefficient multisets also differ. This is a scoped observation about these windows and pairs, not a general injectivity theorem.

Two pairs show separation by the cross-wall step even after identical singleton filters:

- global 18, $D=34$: both rulers have the same 11 odd negative left sites and 11 sites $D+1,D+3,\ldots,D+21$ on the right, but $(K,|J|)=(89,32)$ versus $(93,28)$;
- global 28, $D=38$: again identical 11-site left/right sets, but $(K,|J|)=(81,40)$ versus $(82,39)$.

## 4. Exact relation to $c_1,c_2$; proposed equality refuted

**PROOF.** Write $K_{LL}$ and $K_{RR}$ for incompatible pairs within $L$ and within $R$. If $c_1^{\rm out}=|L|+|R|$ and $c_2^{\rm out}$ counts all compatible two-element subsets of $L\cup R$, then

$$
\binom{c_1^{\rm out}}2-c_2^{\rm out}=K+K_{LL}+K_{RR}.
$$

The cross identity alone is $c_2^{LR}=|L||R|-K$; its denominator is $|L||R|$, not $\binom{|L|+|R|}{2}$. Equality between $K$ and total outside pair loss holds **iff** there are no same-side incompatible pairs.

For any larger set $U$ of individually legal sites in a padded window, $\binom{|U|}{2}-c_2(U)=|E_2|$, the number of pair obstructions. Every cross-killed pair is one such obstruction, so

$$
K=|\{e\in E_2:e=\{x,y\},\ x\in L,\ y\in R\}|\le |E_2|,
$$

with equality iff there are no other pair obstructions in $U$. Thus $K$ is exactly the size of a labelled subset of the forbidden-pair edge set used by the capacity certificates. A matching or hypergraph certificate may use those cross edges together with same-side and interior edges; the wall subset alone does not reproduce the full pair certificate. In particular, the replay's pilot minimal-obstruction counts 36 and 35 are precisely the hard controls' full padding-10 $|E_2|$ values below.

Same-side conflicts genuinely occur. For example, $-3$ and $-1$ are each individually legal additions to $\{0,2\}$, but jointly $-3+2=-1+0$. Thus the extra terms cannot be dropped in general.

**COMPUTATION, explicit refutation in the requested window.** At padding 10 the hard controls give

| ruler | $(|L|,|R|)$ | cross $(|L||R|,K,|J|)$ | outside-only pair loss | full-window $(c_1,c_2,|E_2|)$ |
|---|---|---|---|---|
| $A$ | $(2,3)$ | $(6,6,0)$ | $10$ | $(9,0,36)$ |
| $B$ | $(3,3)$ | $(9,8,1)$ | $14$ | $(9,1,35)$ |

The sole cross survivor for $B$ is $(-6,34)$, exactly the packet's capacity witness. Hence $K\ne|E_2|$ already here. At padding 21, no ruler in the 17 held-out pairs has either outside-only or full-window equality. Pooled per-ruler losses over those 34 rulers are

$$
K=1870,\quad K_{LL}=1024,\quad K_{RR}=1277,
$$

so total outside pair loss is $1870+1024+1277=4171$, while full padded-window pair loss is 8949. These pooled loss totals are sums of per-ruler losses, not a binomial applied to pooled $c_1$.

## 5. Replay commands and artifacts

Run from this directory, using only the Python standard library:

```bash
python3 run.py > replay.out
python3 fft_wall.py
python3 fft_wall.py --padding 10 \
  --json fft_wall_data_p10.json --text fft_wall_spectrum_p10.txt \
  > fft_wall_summary_p10.out
python3 test_fft_wall.py
```

The last command checks exhaustive small ternary NTT inputs, 79 seeded larger NTT cases, and a second, packet-difference-signature oracle on all 27,342 padding-21 placements. Its output is `test_fft_wall.out`. Main summaries are `fft_wall_summary.out` and `fft_wall_summary_p10.out`; `SHA256SUMS` records the delivered files.

**Negative scope.** These computations refute a general equality by explicit witnesses and test only the stated finite windows. They do not prove a uniform positive lower bound for same-side losses, a uniform wall-loss bound, or any asymptotic capacity statement.
