# MEETING-02 CAP — m3: multi-seed composition

## Outcome

For the natural **common-extension** interpretation of several seeds, the exact joint capacity is never sharper than the capacity of the union seed. It can be strictly larger, even after optimizing over every balanced partition. Joint feasibility is nevertheless informative about the obstruction: when it is looser, the missing rows are precisely additive relations whose old-mark support crosses the seed supports. A multi-seed model must retain those cross relations to recover one-seed strength.

This is a finite structural result and an exact census computation. It is **not** an $h(N)$ estimate or a claim that all possible multi-seed algebra is useless.

## 1. Definitions and the exact comparison theorem

All sets below are integer Sidon sets: equivalently, their positive differences are distinct, or their unordered pair sums with doubles included are distinct. For a finite right window $W$ lying beyond every old mark, define
$$
\mathcal F_W(A)=\{S\subseteq W:A\cup S\text{ is Sidon}\},\qquad
\operatorname{cap}(A,W)=\max_{S\in\mathcal F_W(A)}|S|.
$$
For a finite family of seeds $\mathcal A=\{A_1,\ldots,A_m\}$, define their common capacity by
$$
\operatorname{cap}_{\rm common}(\mathcal A,W)
 =\max\Bigl\{|S|:S\in\bigcap_{i=1}^m\mathcal F_W(A_i)\Bigr\}.
$$
Thus each $A_i\cup S$ must separately be Sidon. Write $U=\bigcup_iA_i$.

### Theorem (capacity sandwich)

Whenever $U$ is Sidon,
$$
\boxed{\ \operatorname{cap}(U,W)
 \le \operatorname{cap}_{\rm common}(\mathcal A,W)
 \le \min_i\operatorname{cap}(A_i,W).\ }
$$
If one seed contains all the others, in particular if $A_j=U$ or the family is nested, then the common term equals $\operatorname{cap}(A_j,W)$. For a pair with $A\subseteq B$, this gives
$\operatorname{cap}_{\rm common}(A,B)=\operatorname{cap}(B)$.

**Proof.** If $U\cup S$ is Sidon, every subset $A_i\cup S$ is Sidon, proving the first inclusion
$\mathcal F_W(U)\subseteq\bigcap_i\mathcal F_W(A_i)$. The second inclusion is immediate from membership in the intersection. Taking maxima proves the displayed inequalities. Under nesting, the intersection is the feasible family of the largest seed. $\square$

The first inequality is the decisive point for capacity upper bounds. A bound on common capacity is sufficient to bound union capacity, but the exact common quantity is a **weaker**, not a stronger, numerical invariant. Since the certified seed-uniform capacity formulation already quantifies over $U$ itself, common-extension composition does not strengthen its exact seed quantifier.

### Non-amalgamation when the union is not Sidon

Take
$$
A=\{0,2\},\qquad B=\{1,3\},\qquad S=\{8\}.
$$
Both $A\cup S=\{0,2,8\}$ and $B\cup S=\{1,3,8\}$ are Sidon, but $A\cup B=\{0,1,2,3\}$ is not: $0+2=1+1$. Hence common-extension counts need not count rulers containing both old seeds. Any double count intended to control an amalgamated ruler must include the union-seed obstruction; this again returns to the one-seed formulation.

## 2. Exact cross-seed obstruction

Consider $U=A\cup B$ and a set $S$ feasible for $A$ and $B$ separately. If $U\cup S$ has an additive collision, its old endpoints cannot all lie in $A$, for then $A\cup S$ would already have the collision; similarly they cannot all lie in $B$. Therefore the collision's old-mark support must meet both $A\setminus B$ and $B\setminus A$. In particular,
$$
\mathcal F_W(U)
 =\{S\in\mathcal F_W(A)\cap\mathcal F_W(B):
   U\cup S\text{ has no cross-seed collision}\}.
$$
For one candidate $x$, such a collision has the form $x+a=b+c$, with $a,b,c\in U$. It is invisible to both individual legal-site tests exactly when its old support is contained in neither $A$ nor $B$.

This identifies the required multi-seed content: intersecting separate feasibility rows discards cross-seed additive relations. Keeping those relations can be a useful **proof decomposition** of $\operatorname{cap}(U)$, but taking their common feasible set alone cannot tighten the exact capacity bound.

## 3. Worked strict example, including the one-supplier wall

Let
$$
R=\{0,1,4,10,12,17\},\quad A=\{0,1,4\},\quad B=\{10,12,17\},
$$
and $W=(17,23]=\{18,19,20,21,22,23\}$. Exact computation gives
$$
\begin{array}{c|c|c}
\text{quantity}&\text{legal/common sites}&\text{capacity and witness}\\
\hline
A&\{18,19,20,21,22,23\}&2,\ \{18,20\}\\
B&\{18,20,21,23\}&2,\ \{18,21\}\\
\text{common}(A,B)&\{18,20,21,23\}&1,\ \{18\}\\
R=A\cup B&\varnothing&0.
\end{array}
$$
The short differences $1,\ldots,6$ all occur in $R$, so the one-supplier input is $H(R,6)=0$, already forcing $\operatorname{cap}(R,W)=0$.

The four common-but-not-union candidates have explicit cross collisions:
$$
18+0=1+17,\quad 20+0=10+10,\quad
21+0=4+17,\quad 23+1=12+12.
$$
In every equation the old support meets both $A$ and $B$ but lies wholly in neither. These are exactly the relations lost by separate seed tests.

This example is not repaired by choosing another balanced split. In the partition order used by the script, the ten common capacities are
$$
1,2,2,2,2,3,1,2,2,2.
$$
Thus
$$
\min_{A\sqcup B=R,\ |A|=|B|=3}\operatorname{cap}_{\rm common}(A,B,W)
 =1>0=\operatorname{cap}(R,W).
$$

## 4. Complete finite ledger

The primary script regenerated all reflection-normalized six-mark Sidon rulers with $15\le D\le40$, confirming $329{,}108$ canonical rulers tested and $66{,}457$ Sidon atoms. Every atom and its subseeds passed direct Sidon checks. For each atom, all ten unordered $3+3$ partitions were evaluated, giving $664{,}570$ exact pair computations in $W=(D,D+6]$.

| exact event over the $664{,}570$ pairs | count |
|---|---:|
| common candidate set strictly larger than union candidate set | 663,885 |
| $\operatorname{cap}(R)<\operatorname{cap}_{\rm common}$ | 639,667 |
| $\operatorname{cap}_{\rm common}<\min(\operatorname{cap}A,\operatorname{cap}B)$ | 105,325 |
| both preceding capacity inequalities strict simultaneously | 95,047 |

Observed maxima were
$$
\max\operatorname{cap}A=\max\operatorname{cap}B
 =\max\operatorname{cap}_{\rm common}=3,
 \qquad \max\operatorname{cap}R=2.
$$
The sandwich held at every pair, with no exceptions. Percentages are descriptive only; for example the strict union/common rate is $639667/664570\approx96.252765\%$.

Taking the best of all ten balanced partitions separately for each ruler gives:

| $\operatorname{cap}R\ \to\ \min_{\rm splits}\operatorname{cap}_{\rm common}$ | rulers |
|---|---:|
| $0\to1$ | 3,070 |
| $0\to2$ | 11,017 |
| $1\to1$ | 5,143 |
| $1\to2$ | 42,760 |
| $2\to2$ | 4,467 |

Consequently the union/common inequality remains strict for **every** balanced split on $56{,}847$ of the $66{,}457$ rulers ($85.539522\%$ approximately), and best-split equality occurs on $9{,}610$. Every candidate-set comparison was also strict for every split on $65{,}791$ rulers.

The 61 curated `RULERS_01` atoms were also tested with disjoint prefix/suffix seeds and width $6$. There were $22$ strict union/common rows and $4$ rows with both capacity inequalities strict. Sixty-one nested controls all gave the predicted equality. The curated and nested rows total the $122$ entries recorded in the JSON.

## 5. Scope and usable consequence

The computation supports three precise conclusions:

1. **No exact strengthening by common extensions.** The union capacity is already a lower and tighter upper-certificate value than common capacity. Even the best balanced split fails to recover it on most of this census.
2. **Nested composition is redundant.** It is exactly the largest seed's one-supplier capacity.
3. **The live row is the cross relation.** A multi-seed argument intended to help must charge additive relations with old support in several seeds. Merely combining individual occupancy/capacity bounds discards the strict examples above.

The third item is a possible way to organize a proof of a union-seed bound, not a new uniform bound and not a claim to have improved $N^{1/4}$ or obtained $N^\varepsilon$. Non-common multi-seed invariants are outside the theorem's scope; no assertion about them is made.

## 6. Artifacts and reproduction

From this member directory:

```bash
python3 multiseed_capacity.py > multiseed_capacity.out
python3 multiseed_best_split.py > multiseed_best_split.out
python3 verify_multiseed.py > verify_multiseed.stdout
```

The first two runs completed in `52.11 s` and `51.04 s`, respectively. They use only exact integers and difference-bitset DFS. The raw summaries are `multiseed_summary.json` and `multiseed_best_split.json`; explicit examples and cross collisions are in `multiseed_examples.tsv`.

`verify_multiseed.py` is independent of the DFS implementation. It uses unordered sums including doubles and exhaustive subsets, and passed: $122$ curated rows, eight summary-example records, and all ten balanced splits of the worked seed. Its output is `verify_multiseed.out`; the terminal replay is `verify_multiseed.stdout`. No mixture tests were used or needed: every proposed inequality was evaluated directly on Sidon atoms first.
