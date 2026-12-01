# MEETING 01 — ATLAS free dwelling (m7)

## Outcome

Three web/source connections were tested without forcing them into the U or Rule-R columns.

1. **B110 → B114 gives a non-transfer, not a higher-order statistic.** Under the natural all-real-span extension, U is locally constant at every endpoint-clean configuration. Small real perturbations, and hence every finite local jet, remain silent. **PROOF**, with one exact rational **COMPUTATION**.
2. **B115 ↔ B197 ↔ B206 suggests a directed cubic cycle.** On the owner's 31 six-mark homometric pairs, the integer \(T_3(A)=\sum_{a,b,c\in A}(a+b-2c)^3\) separates **31/31**, including the **4/31** that the owner's right-capacity echo does not separate. **COMPUTATION on that panel only**; the algebraic identities are **PROOF**.
3. **B95's threshold-profile/cycle-type lens gives a collision-relation census.** The two principal k=13/k=14 U-clean atoms each have one shared-mark (3AP) relation and six disjoint four-point relations, all with rank gap two. A third U-clean witness instead has 13 relations and rank gaps \(2,3,4\); importantly, it **fails the lower pointwise tail**, so it is not a full-base counterexample. **COMPUTATION, three configurations**.

No diameter law, asymptotic exponent, \(h(N)\) statement, or prize claim is made. The Atlas web, homometric controls, and ball/tree instruments are the owner's prior work and inspiration; no novelty or priority claim is attached to the arithmetic tested here.

Artifacts:

- `atlas_web_dwelling.py` — independent exact enumeration and checks, with `# SCRIPT:` header and predeclared kill conditions.
- `atlas_web_dwelling.out` — complete raw 31-pair table, tied-pair coordinates, rational witness, and relation-by-relation collision tables. It ends `ALL EXECUTED CHECKS PASSED`.

## Source audit

`results/atlas_web_v5.json` contains 211 nodes and 638 typed links. Every Atlas edge asserted below was checked against that file by the script. There are no `.ipynb` or `.nb` notebooks in the project. The available source artifacts are HTML/JavaScript, Python zip archives, `results/rap.md`, and `results/lyric-factcheck.md`.

The lyric fact-check preserves two useful restraints: a cut/pair identity does not by itself prove the tree case, and the proposed tree bound was subsequently refuted. This was read as an instruction to retain seam/cross terms when composing instruments, not as evidence about Sidon rulers.

## 1. Silent directions: local jets cannot repair U

**Atlas edge.** B110 (`feeds`) B114: a direction silent at one order can affect a later response; the first surviving derivative is still tangent.

Let \(A\subset\mathbb R\) be finite, ordered, with endpoints \(0,D\). Use the natural extension of the Cycle-2 combinatorial statistic to all real spans:

\[
U_{\rm nat}(A)=\sum_d (1_{d\in A}+1_{D-d\in A})(N_d-1),
\]

where \(d\) ranges over the positive span lengths and \(N_d\) is their multiplicity.

**PROOF (scope: this declared real extension).** Endpoint cleanliness is equivalent to the absence of relations \(a+b=c\) in \(A\setminus\{0\}\) and in \((D-A)\setminus\{0\}\), including \(a=b\). For an endpoint-clean \(A\), each finitely many expression \(a+b-c\) is a nonzero continuous function of the marks. There is therefore a neighborhood in which none crosses zero and the order/endpoints remain fixed. Throughout that neighborhood both translates remain sum-free and \(U_{\rm nat}=0\). Consequently every derivative along every smooth path through \(A\) vanishes: no finite jet distinguishes the base configuration from its small perturbations. The original model is integral and supplies no smooth realification; this is a limit on transferring B110/B114, not a claim about every conceivable real extension.

**Exact witness.** Starting at the verified k=14, D=126 atom, interior marks were moved by the displayed integer numerators over 1000 (maximum movement \(41/1000\)). The perturbed ruler has 91 distinct positive spans, neither endpoint translate has an additive relation, and \(U_{\rm nat}=0\). Since each base residual is a nonzero integer and movement is below \(1/3\) per mark, no residual can cross zero. All checks use `Fraction`. During this run m5's moment front also produced an independent explicit fixed-diameter continuous escape; the contribution here is the general local-constancy statement, not priority for a continuous witness.

**Next experiment.** Forget Taylor continuation in the integer model. On the one-mark \(\pm1\) move graph around the k=14 atom, enumerate paths and record the first wall-crossing event: an endpoint additive relation, a rank-band violation, or a tail violation. Test whether that event vocabulary predicts which paths reach D=127. Not run.

## 2. A directed cubic cycle closes the four homometric capacity ties

**Existing Atlas edges.** B197 `pairs with` B115 and B206 `pairs with` B197. The transfer used here is only an analogy: pairwise/quadratic records can miss information retained by a directed cubic cycle.

For a ruler \(A\), define the full directed-cycle histogram and its third power sum

\[
H_A(z)=\#\{(a,b,c)\in A^3:a+b-2c=z\},\qquad
T_3(A)=\sum_z z^3H_A(z).
\]

Write \(k=|A|\), \(S_q=\sum_{a\in A}a^q\), and \(M_3=\sum_{a\in A}(a-S_1/k)^3\). Expansion gives the exact identities

\[
T_3(A)=-6\left(k^2S_3-3kS_1S_2+2S_1^3\right)=-6k^2M_3.
\]

Thus \(T_3(A+t)=T_3(A)\) and \(T_3(D-A)=-T_3(A)\). These are **PROOFS for all finite real A**. Under scaling by \(\lambda\), it scales by \(\lambda^3\); no scale-free law is inferred.

**Independent panel regeneration.** The script exhaustively regenerated the owner's six-mark census for D=15..40, obtaining exactly 31 homometric pairs, all with 15 distinct positive differences and 21 distinct pairwise sums including doubles. Each pair has the same D and the same centered second moment. Right capacity was recomputed directly: a site \(x>D\) is free exactly when every \(x-a\) avoids the old positive difference set. This reproduced the owner's **27/31** separation count and identified ties at indices **0, 1, 18, 22**.

| pair | D | capacities A/B | \(T_3(A)\) | \(T_3(B)\) |
|---:|---:|---:|---:|---:|
| 0 | 17 | 2 / 2 | -73104 | 43536 |
| 1 | 18 | 2 / 2 | -168576 | -158016 |
| 18 | 34 | 19 / 19 | -584832 | 348288 |
| 22 | 36 | 20 / 20 | -1348608 | -1264128 |

The full raw table shows that \(T_3\) and the complete \(H_A\) histogram each differ on **all 31 pairs**. Translation and reflection identities were checked exactly on all 62 rulers.

**Scope.** This is a finite homometric-separation result, not a Sidon-validity row and not evidence that \(T_3\) detects near-extremality. In particular, skewness can take arbitrary values on honest and dishonest rulers.

**Next experiment.** Freeze this exact 31-pair test as a control, then compare \(T_3/D^3\) on near-extremal rulers against other rulers matched on both k and D. Do not optimize a cut or threshold on the same homometric panel. That matched baseline has not been run.

## 3. Read collision relations, not only their scalar multiplicity

**Atlas neighborhood.** B16/B95/B116 links census thresholds to Gram/cycle/permutation structure. The corresponding ruler object used here is the exact census of equal-span relations, not a literal identification with the Atlas's matrices.

Let \(N_d\) be positive-span multiplicities and \(C_2=\sum_d\binom{N_d}{2}\). Each unordered pair counted by \(C_2\) is exactly one of:

- **shared:** two distinct equal spans sharing a mark; equivalently a three-term progression;
- **disjoint:** two equal spans on four distinct marks; a four-point additive parallelogram.

Its **rank gap** is the absolute difference of the two spans' numbers of elementary gaps. This yields a finite relation profile rather than another averaged distinctness scalar.

**Exact results.**

| configuration | U | shared | disjoint | rank-gap census | lower tail |
|---|---:|---:|---:|---|---|
| k=13, D=105 principal atom | 0 | 1 | 6 | gap 2: 7 | passes |
| k=14, D=126 principal atom | 0 | 1 | 6 | gap 2: 7 | passes |
| alternate k=14, D=126 U-clean witness | 0 | 1 | 12 | gap 2: 10; gap 3: 2; gap 4: 1 | **fails at m=11, max deficit 145** |

The principal 3AP at \((22,65,108)\) uses spans of ranks 3 and 5, so it does **not** violate the band-one rank condition. The alternate witness has a length occurring three times, explaining why it has 12 extra spans but 13 pair-relations. Complete coordinates and all 27 relation rows are in the output. These computations corroborate the existing dissections; they do not replace the rank-aware front or the moment-ladder front.

**Next experiment.** Enumerate the **tail-passing** U-clean support at k=14, tabulate \((C_2,\text{shared/disjoint},\text{rank-gap profile})\), and test any proposed row on that support with the old two atoms held out. The alternate witness above must remain labelled tail-failing and cannot be used as a full-base counterexample. Exhaustive full-support enumeration was not run.

## Parked lead

B150/B168–B169/B208–B209 suggests replacing extrapolation of the Rule-R margins with exact dual-certificate projection across adjacent k. The raw artifacts contain no runnable cross-k transport check, and the native Rule-R certificates were not available in a form this direction could audit independently. **Not run; no Rule-R verdict.**

## What was and was not verified

- Ran: `python3 atlas_web_dwelling.py > atlas_web_dwelling.out`; exit 0. Exact integers and `Fraction` throughout. The second full run, including the held-out profile, took about 6.6 seconds in this VM.
- Independently regenerated all 31 controls rather than importing the archived generator; reproduced its control counts and the known 27/31 capacity split.
- Did not run Rule R at (9,43), did not enumerate all k=14 full-base configurations, did not test \(T_3\) as an extremality classifier, and did not fit any exponent.
