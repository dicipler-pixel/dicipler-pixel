# MEETING 06 — m1: the Dot correspondence on the projection side

## Scope, answer, and prize path

**Prize path.** The fixed-projection bridge needs a uniform bound on $R(N,M)$ in a thin modulus window. This front asks whether position-aware deletion or projection changes can reduce that deletion burden and move $T(N)$ toward $\sqrt N+O(N^\varepsilon)$. I find no such free reduction:

1. natural deletion already optimizes over all position-conditioned choices of deleted marks;
2. no global affine relabeling of residues can reduce the exact deletion number, and every unit-affine map preserves it;
3. fully arbitrary per-mark relabeling does reduce some finite deletion numbers, but it changes the instrument so drastically that the resulting tradeoff is exactly $h(N)$, with no new upper bound.

These are proofs about precisely defined instrument classes, supported by finite exact computations. I do **not** prove a growth law for $R$, a value of $T(N)$ away from the degenerate model, or an asymptotic obstruction to the prize.

**Bottom line on Dot.** The useful correspondence is “scalar/position-blind summaries lose necessary incidence information.” The stronger statement that the growing hitting-set size is the *same theorem* as Dot's growing-rows obstruction is not established. In particular, the original deletion optimum is already position-aware, whereas Dot's escape concerns enlarging a restricted certificate-rule class.

## 1. Four instruments that must not be conflated

Let $A$ be a $k$-mark integer Golomb ruler and let $\pi_M(a)=a\bmod M$. Full validity means that all ordered nonzero directed differences of the retained residues are distinct.

**(a) Scalar or position-blind summary.** An instrument is given only a statistic $I(A,M)$, such as $k$, difference-representation counts, wrap-pair counts, edge-size histograms, or matching number. It does not receive the labelled realization of those collisions. This is my operational projection-side analogue of “plain”; I do not attribute this exact definition to Dot.

**(b) Natural labelled deletion (the actual bridge).** Define
$$\rho_M(A)=\min\{|S|:S\subseteq A,\ \pi_M(A\setminus S)\text{ is fully valid}\}.$$
A rule choosing $S$ may inspect every mark, label, position, and collision. There is no position-blindness restriction in this definition.

**(c) Global residue symmetry.** For $\gcd(u,M)=1$, put $\phi(x)=ux+t\pmod M$. I compare the modular marked parents $A/M$ and $\phi(A/M)$. Unwrapping the latter need not give an integer Golomb ruler, so this is not a claim of invariance over the integer ruler census.

**(d) Arbitrary per-mark relabeling.** After deleting $S$, allow an arbitrary map $\psi_{A,S}:A\setminus S\to\mathbb Z_M$, depending on all positions, subject only to full validity of its image. Write $\widetilde\rho_M(A)$ for its minimum deletion count and $\widetilde R(N,M)=\max_A\widetilde\rho_M(A)$. Pair-specific choices of residues that do not define one image of each retained mark are still farther outside the set-projection bridge and require a new bridge theorem.

For an original Golomb ruler, each repeated modular difference class gives collision edges consisting of the endpoints of pairs of realizations. A deletion leaves full validity exactly when it hits every such edge. Hence, with this labelled hypergraph $H_M(A)$,
$$\boxed{\rho_M(A)=\tau(H_M(A)).}$$
The implementation constructs an edge for every pair of realizations, including the $M/2$ self-collision; this also makes the equivalence valid for general modular parents.

## 2. Position-conditioned deletion cannot beat the natural optimum

**Grade: PROOF.**

Any deterministic rule $S=f(A,M)$ using complete labelled positions supplies one feasible subset in the minimum defining $\rho_M(A)$. It can find or certify the optimum, but cannot define a strictly smaller value of that same optimum. Randomized or adaptively chosen deletion sets do not change the minimum either. Choosing a different optimal hitting set likewise changes only the witness, not $\rho$.

Thus the accepted $\rho$ values already incorporate the proposed “condition the deletion on mark positions” escape. What remains genuinely hard is computing or bounding the labelled hypergraph transversal number uniformly. In the stated domain $M\ge N$, distinct marks of $A\subseteq[0,N-1]$ already occupy distinct residues. Replacing $a$ by another lift $a+\ell M$ leaves its projection unchanged; choosing a different colliding realization to survive is just another deletion subset; and renaming marks merely relabels the hypergraph vertices. None supplies a new minimization domain.

The accepted $N=24$ pair shows the narrower, correct separation for scalar instruments. For
$$A=\{0,1,4,12,17,19\},\qquad B=\{0,2,3,8,15,19\},$$
the complete directed-difference vectors modulo 24 are equal, as are the other listed scalar summaries, but
$$\rho_{24}(A)=1,\qquad \rho_{24}(B)=2.$$
Therefore those summaries cannot determine the exact value. This does not show that labelled deletion is blind; it shows precisely why labelled incidence is needed.

## 3. Global affine position changes cannot reduce $\rho$

**Grade: PROOF, plus exact finite replay.**

For any retained $B$,
$$\phi(a)-\phi(b)\equiv u(a-b)\pmod M.$$
Multiplication by the unit $u$ permutes residues, and $t$ cancels. Two directed differences collide before applying $\phi$ exactly when their images collide. Full validity and deletion cardinality are consequently unchanged:
$$\boxed{\rho_M(A/M)=\rho_M(\phi(A/M))}.$$
Translations, reflection, and every other unit-affine representative change are included. Non-unit linear maps cannot offer an improvement either. More generally, for any $u,t\in\mathbb Z_M$, define $\rho_{M,u}(A)$ using the projection $a\mapsto ua+t\pmod M$ (the translation does not affect validity). If an image retained set is fully valid, the original retained set must already have been fully valid: every collision before the map persists after it. Therefore
$$\rho_{M,u}(A)\ge\rho_M(A),\qquad \min_{u,t}\rho_{M,u}(A)=\rho_M(A),$$
with equality throughout the unit-affine group and with $u=1$ attaining the minimum. A non-unit map may add collisions or merge marks, but cannot remove an old collision.

I independently exhausted **16,836** unit-affine maps, recomputing the collision hypergraph and optimum for every transformed parent. Every map preserved $\rho$. The 16,836 total comprises 16,284 maps over all 21 Singer cuts with $q\le7$ and 552 over the four $N=14,24$ separation rulers. All small values were also checked by direct enumeration of deletion subsets and raw directed modular differences, without using the hitting-set criterion.

Selected exact results are:

| ruler | $N$ | $k$ | $C(N)$ | natural $\rho_N$ | unit-affine maps tested | arbitrary-relabel $\widetilde\rho_N$ |
|---|---:|---:|---:|---:|---:|---:|
| $N=14$ first separation ruler | 14 | 5 | 4 | 1 | 84 | 1 |
| $N=14$ second separation ruler | 14 | 5 | 4 | 2 | 84 | 1 |
| $N=24$ ruler $A$ | 24 | 6 | 5 | 1 | 192 | 1 |
| $N=24$ ruler $B$ | 24 | 6 | 5 | 2 | 192 | 1 |
| Singer $q=5$, gap 2 | 30 | 6 | 5 | 2 | 240 | 1 |
| Singer $q=7$, gap 8 | 50 | 8 | 7 | 3 | 1000 | 1 |
| Singer $q=7$, gap 16 | 42 | 8 | 6 | 2 | 504 | 2 |

The arbitrary-relabel values in this table use the accepted exact $C(M)$ witnesses. I independently exhausted $C(4),C(5),C(6)$, which were needed for small cuts but absent from the supplied table beginning at $M=7$. All 21 small Singer values agree with the separated reference values; the solver inputs contain no earlier $\rho$ or deletion fields.

## 4. Arbitrary relabeling makes the tradeoff degenerate

**Grade: PROOF.**

Fix $A$ with $k$ marks. Any fully valid arbitrary image has at most $C(M)$ marks, so at least $\max(0,k-C(M))$ deletions are necessary. Conversely, the definition of $C(M)$ supplies a fully valid set $B\subseteq\mathbb Z_M$ of that cardinality. If $k\ge C(M)$, retain any $C(M)$ marks and biject them to $B$; if $k<C(M)$, biject all marks to a $k$-subset of $B$. Therefore
$$\boxed{\widetilde\rho_M(A)=\max(0,k-C(M)).}$$
Taking the maximum over integer rulers gives
$$\boxed{\widetilde R(N,M)=\max(0,h(N)-C(M)),}$$
and hence
$$\boxed{C(M)+\widetilde R(N,M)=\max(C(M),h(N)).}$$
At $M=N$, $C(N)\le h(N)$: choose representatives in $[0,N-1]$ for a maximum cyclic set, and note that equal positive integer differences would give equal directed modular differences. Thus $C(N)+\widetilde R(N,N)=h(N)$. Since $\max(C(M),h(N))\ge h(N)$ for every $M$, minimizing over any modulus set containing $N$ yields
$$\boxed{\widetilde T(N):=\min_M[C(M)+\widetilde R(N,M)]=h(N).}$$

So arbitrary relabeling does not close the bound gap. At $M=N$ it merely replaces $\rho$ by the unknown gap $h(N)-C(N)$ and turns the bridge into $h(N)\le h(N)$. The finite improvements $2\to1$ above are real **in this enlarged model**, but the model has discarded the wrap geometry that made the bridge informative.

## 5. The $q=53$ cut/representative test

**Grade: COMPUTATION, explicitly finite; MILP-certified optima, not a formal proof.**

To test whether choosing a different cut or representative eliminates the high natural deletion values, I independently solved all 54 staged Singer cuts at $q=53$. For each cut I rebuilt the perfect difference set and translation, checked the integer ruler, rebuilt labelled collision edges from raw marks, and solved the binary hitting problem with SciPy/HiGHS. Every returned deletion set was replayed by raw directed differences. Every solve had status `Optimal`, zero reported MIP gap, and dual bound strictly greater than $\rho-1$, excluding every smaller integer objective within the solver's certification model. Total: 8,699 branch nodes; zero mismatches with the separated reference values.

The exact integer histogram over the 54 cuts is

| $\rho$ | 0 | 15 | 16 | 17 | 18 | 19 | 20 | 21 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| cuts | 1 | 5 | 11 | 12 | 5 | 9 | 7 | 4 |

The sole zero is the unit-gap cut at $N=2863$. **Every nontrivial cut has $\rho\ge15$.** Four cuts attain $\rho=21$, at
$$N=2706,\ 2739,\ 2775,\ 2820.$$
Consequently the high values are not an accident of one deletion witness, label naming, or one nontrivial cut in this finite table. This is not a statement that all these lower bounds occur at one fixed $N$—different cuts have different $N$—nor is it an asymptotic theorem or an exact computation of the universal $R(N)$.

## 6. What corresponds to Dot, and what does not

The requested `00_LEAD_NOTE_v10.md` and Dot's exact construction are not staged in the accessible artifacts. I used only the summary supplied in the task; the older `results/meeting01/drive/LEAD_v10.md` is not that construction. Accordingly:

* **Supported analogy.** Position-blind/scalar rules can miss labelled incidence; the $N=24$ pair proves this for exact $\rho$. A growing minimum hitting-set size resembles the summary's growing number of required rows at prize density.
* **Not an exact correspondence.** A transversal cardinality is not a count of simultaneous certificate rows, and no map from Dot's construction, hypotheses, or lower bound is available. The original $\rho$ optimization already uses full position awareness, unlike the restricted plain-rule class.
* **Projection-side answer.** Position-aware *deletion selection* does not remove the accepted growth data, admissible affine symmetries preserve it, and every nontrivial $q=53$ cut remains high in the finite replay. Fully position-dependent *relabeling* can erase collisions only by degenerating the bridge as proved above.

Dot's position-aware certificate experiment may succeed on its own side; nothing here disputes that separate experiment. It does not transfer a lower-bound theorem to $\rho$ or an escape to $T(N)$ without a new argument.

## 7. Named cross-reviews of Fronts 2 and 5

My independent review is in `CROSS_REVIEW_FRONT2_m3.md`, with code and exact integer output. I confirm m3's per-ruler Singer conclusion at all 54 $q=53$ cuts:
$$\min_M[C(M)+\rho_M(A)]=\min_M[P(M)+\rho_M(A)]=q+1,$$
with $M=v=q^2+q+1$ a witness. There is one typo to repair: $k-\rho\le C(M)\le P(M)$ gives $C(M)+\rho\ge k$ and $P(M)+\rho\ge k$ separately, not $C(M)+\rho\ge P(M)+\rho$.

This also sharpens the quantifier warning relevant here: these are per-ruler choices of a favourable modulus, whereas $T(N)=\min_M[C(M)+\max_A\rho_M(A)]$. The minimum and maximum cannot be exchanged, so the per-ruler value $q+1$ does not close the uniform tradeoff gap.

Separately, I independently re-derived m5/d5/f7's two-half deletion bound and replayed its construction with raw directed differences on all 75 staged Singer cuts and four separation rulers (`review_free_half.py`, `cross_review_free_half.json`). Both halves were valid in all 79 cases and the larger retained at least $\lceil k/2\rceil$ marks. This reviews the construction only, not the separate accepted control equalities $R=\lfloor h/2\rfloor$.

## 8. Named second-worker review of this front

m5/d5/f11 filed `../m5/CROSS_REVIEW_FRONT3_m1.md`, explicitly confirming both algebraic conclusions, including the non-unit affine extension. With code importing none of mine and using neither the collision hypergraph nor MILP, m5 independently recomputed all 25 small records and all 16,836 unit-affine maps by literal deletion-subset exhaustion and raw directed differences, with zero mismatches. It also recomputed every required $C(M)$ by fresh exact DFS rather than reading my table; in particular, $C(43)=6$ was certified after exhausting 47,761 nodes at target seven. Arbitrary-relabel images were independently checked.

That review covers the proof and complete small/affine table. It explicitly **does not replay the $q=53$ HiGHS computations** and makes no judgment about Dot's absent construction or any asymptotic claim. The $q=53$ section is therefore presented as my independent replay of the already coordinator-verified cut census, not as a new asymptotic result.

## 9. Reproduction and artifact map

Environment used: Python 3.12, SciPy 1.18.1/HiGHS, NumPy 2.5.3. From this directory:

```bash
python3 prepare_inputs.py > prepare_inputs.out
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  python3 position_instrument_audit.py small > small_position_audit.out
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 \
  python3 position_instrument_audit.py q53 --workers 4 --time-limit 300 > q53_run.out
OPENBLAS_NUM_THREADS=1 python3 review_front2_family.py > cross_review_front2_q53.out
python3 review_free_half.py > cross_review_free_half.out
sha256sum -c SHA256SUMS
```

`prepare_inputs.py` records source paths and hashes and separates solver-blind inputs from reference answers. `position_instrument_audit.py` contains the raw difference tests, exact small search, affine-orbit audits, arbitrary-relabel certificates, and independent MILP. `small_position_audit.json` contains every small witness and orbit result; `q53_independent_results.jsonl` contains every large-cut witness, bound, status, and node count; `q53_summary.json` is the compact histogram. `review_front2_family.py`, `cross_review_front2_q53.json`, and the Markdown review contain the Front 2 replay; `review_free_half.py` and `cross_review_free_half.json` contain the additional two-half construction replay. `input_provenance.json` records all upstream hashes. Rerun logs can differ in timing and completion order; the integer values and certificates are the reproducible content.

NEEDS: m5/d5/f11 has now independently confirmed the algebra and complete small/affine table; a separate named replay remains appropriate for my $q=53$ HiGHS run, and the lead should stage Dot's exact v10 construction before anyone claims a theorem-level correspondence.
FOR THE OWNER: Position-aware deletion and affine residue changes do not reduce the fixed-projection obstruction, while arbitrary relabeling makes the tradeoff exactly $h(N)$; this rules out that naive escape but settles neither the asymptotic $R$ growth nor whether the true modulus-window gaps close.
