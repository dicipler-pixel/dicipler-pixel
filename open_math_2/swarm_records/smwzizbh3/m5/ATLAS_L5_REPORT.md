# Expedition E-Atlas — complete audit of stratum L5

**Member:** m5 (`smwzizbh3`, direction d2). **Coverage:** all **62/62** cards whose route has source or destination L5. The census is taken from `results/atlas_web_v5.json::nodes`; its `links` field is used only for cross-references, not route membership.

## Outcome

- **APPLIES, with explicitly limited scope:** B35, B108, B159, B182, B183, B191, B195 (seven cards, but only four transfer themes).
- **REFUTED proposed transfers:** B148 (Cartesian/tensor products), B197 (necessity of a further cubic seed identifier), B203 (real rapidity formula on outside placements).
- **NO-LINK:** the other 52 cards, for the object-level reasons in the table.
- No modulus among 308, 309, 310, 311, 315, 316 was closed. No $h(N)$ bound, coefficient, exponent, or asymptotic equivalence is claimed. The positive replay of 312, 319 and 314 is a control check, not a new witness.

The main new *audit observations* (with no priority claim) are a uniform window-scope bound for normalized wall loss and an exact homometric example where normalized loss and the largest killed-sum multiplicity stay tied while the full wall maps differ.

## Standards and independent replay

All finite tests use exact integers and **unordered sums including doubles**. A cyclic ruler must have 240 distinct nonzero directed differences and 136 distinct modular sums.

Run from this directory:

```bash
python3 l5_replay.py          # independent, standard library only, no input files
python3 extract_l5.py         # rebuild the 62-card extraction from the Atlas
python3 check_coverage.py     # check that the table below has every L5 card exactly once
```

`l5_replay.py` terminated with `COMPLETE`; output and machine-readable results are in `l5_replay.out` and `l5_replay.json`. In particular it checked:

1. 312, 319 and 314 each have exactly 240/240 directed differences and 136/136 sums.
2. The complete six-mark, diameter-$15\le D\le40$ normalized census has 66,457 rulers, 66,426 difference classes and 31 nonsingleton classes, all of size two. All 31 pairs have different $A+A$.
3. The hard seeds $(0,2,7,18,22,31)$ and $(0,2,15,20,24,31)$ in $[-10,41]$ have nine singleton-legal candidates and respective exact remaining capacities 1 and 2; the unique maximizing pair for the latter is $(-6,34)$.
4. Every claimed wall-growth, product, polynomial and parity assertion below. There is no `UNKNOWN` computation in this report.

The extraction includes the full hero, equations, body and cross-links, not only the 2,000-character triage prefix: `l5_cards.json` and `l5_cards_01.txt` through `l5_cards_08.txt`.

## Verified transfer T1 — the two additive books (B183, B191, B195)

For a finite normalized seed $A\subset\mathbb Z$ with $\min A=0$, let $F_A(z)=\sum_{a\in A}z^a$. Define the two-ended pencil

$$\mathcal P_A(u,z)=F_A(z)F_A(z^{-u}),\qquad u\in\{+1,-1\}.$$

At $u=+1$ it is the ordered-difference book $F_A(z)F_A(z^{-1})$; at $u=-1$ it is the ordered-sum book $F_A(z)^2$. This is a literal algebraic realization of the minus/opposite books of B183 and the two pencil ends of B195, not a physical analogy.

B191's offset statement is exact under translation. For $A+c=\{a+c:a\in A\}$,

$$F_{A+c}(z)=z^cF_A(z),\qquad
\mathcal P_{A+c}(1,z)=\mathcal P_A(1,z),\qquad
\mathcal P_{A+c}(-1,z)=z^{2c}\mathcal P_A(-1,z).$$

The difference book erases the offset; the sum book records twice the offset. The replay checked this with $c=7$ on all 62 representatives of the 31 homometric families.

For a Sidon $A$, write $Q_A(z)=\sum_{s\in A+A}z^s$. Unordered sums including doubles give the exact identity

$$2Q_A(z)=F_A(z)^2+F_A(z^2). \tag{1}$$

The full sum book is therefore more than the difference book, but no extra cubic invariant is needed to recover a normalized Sidon seed. Put $F_A=\sum f_nz^n$ and $Q_A=\sum q_nz^n$. Here $f_0=1$, and $q_n\in\{0,1\}$ by Sidonicity. Comparing coefficients in (1) gives, for every $n\ge1$,

$$f_n=q_n-\frac12\left(\sum_{i=1}^{n-1}f_if_{n-i}+\varepsilon_n f_{n/2}\right),$$

where $\varepsilon_n=1$ for even $n$ and zero otherwise. The last term exists only when $n/2<n$. Hence $Q_A$ determines every $f_n$ recursively. **Two distinct normalized finite Sidon sets cannot have the same sum set $A+A$.** The computation reconstructed the same polynomial from all 62 homometric representatives and found zero equal sumsets among the 31 pairs.

**Scope:** this is full labelled sum-support data. It does not say that the scalar $W_p$, a few triangle probes, or a single wall query recovers $A$, and it gives no bound on normalized loss, $\max_s k_s$, compatible capacity or $h(N)$.

## Verified transfer T2 — window laws and noncommuting regimes (B182)

B182's delay/trapping theorem warns that different limiting regimes need not agree. That warning becomes a precise wall statement using the expedition's already proved slope law.

Let $k=|A|$, $D=\max A$, $S=|A+A|=k(k+1)/2$, and $p\ge2D$. Outside candidates are $x\in[-p,-1]$ and $y\in[D+1,D+p]$, individually legal as usual. Every $x<-D$ and $y>2D$ is individually legal, so

$$|L_p|\ge p-D,\qquad |R_p|\ge p-D.$$

Also $W_{2D}\le|L_{2D}||R_{2D}|\le4D^2$. The proved stabilization $W_{p+1}-W_p=S$ therefore yields

$$0\le W_p\le4D^2+S(p-2D),$$

and hence the exact deterministic bound

$$0\le\frac{W_p}{|L_p||R_p|}
\le \frac{4D^2+S(p-2D)}{(p-D)^2}. \tag{2}$$

For the near-extremal class $k=O(\sqrt D)$ we have $S=O(D)$. If $p(D)/D\to\infty$, both $D^2/(p-D)^2$ and $D(p-2D)/(p-D)^2$ tend to zero. **Normalized wall loss tends to zero uniformly on this class for every superlinear window law $p(D)=\omega(D)$**, for example $p=D\log D$ or $p=D^{1+\delta}$. The lower growth assumption $\eta\sqrt D\le k$ is unnecessary for this upper estimate.

For $C=(0,1,4,10,12,17)$, the exact replay rows are

| $p$ | $(|L_p|,|R_p|)$ | $W_p$ | normalized loss |
|---:|:---:|---:|:---:|
| 34 | (18,19) | 219 | $73/114$ |
| 68 | (52,53) | 933 | $933/2756$ |
| 136 | (120,121) | 2361 | $787/4840$ |
| 272 | (256,257) | 5217 | $5217/65792$ |

and $W_{p+1}-W_p=21=|C+C|$ was checked at $p=34,68,136$.

**Scope and live regime:** (2) does not prove nonvanishing, or any particular bound, for $p=cD$. It says that a superlinear window is asymptotically blind as a normalized obstruction. It does not bound $\max_s k_s$ or capacity and gives no $h(N)$ statement.

### Scalar aggregation loses information even before taking limits

Let

$$A=(0,1,3,8,14,18),\qquad B=(0,1,5,7,15,18).$$

They have the same positive-difference spectrum but different sumsets and different killed-placement maps. At $p=36=2D$, both have $(|L|,|R|,W)=(18,20,212)$. Stabilization then gives, for **every** $p\ge36$ and for both seeds,

$$|L_p|=p-18,\quad |R_p|=p-16,\quad W_p=21p-544,$$

so both normalized losses equal $(21p-544)/((p-18)(p-16))$. At the tested $p=36,37,72,144$, both also have $\max_s k_s=p-18$, attained at $s=18$, while their full killed-sum spectra and placement maps differ. Here $k_s$ counts killed placements with $x+y=s$.

Across the full 31-pair census at $p=2D$, exactly 30 pairs have different scalar $W_p$; this is the one tie. The transfer is therefore not “sum data always separates scalar loss.” Rather, full sum data is informative, whereas scalar normalized loss (and, in this example, $\max_s k_s$) can aggregate away precisely the separating information.

## Verified transfer T3 — cyclic ledgers do not have a global integer potential (B159)

For a 16-mark ruler modulo $v$, let $g_i>0$ be the cyclic gaps. The additive arc ledger around the whole circle is $\sum_i g_i=v$. If there were integer vertex labels $n_i$ with $n_{i+1}-n_i=g_i$ at every arc, summing the same cycle would give $0=v$, impossible. Thus a valid cyclic ruler has no global unwrapped integer potential compatible with every arc. Any ordinary-interval lift must select a cut or carry wrap data.

The replay checked $\sum g_i=v$ for all three cyclic controls. This is proof-grade bookkeeping from B159, **not** a nonexistence proof and not a new search domain: the known unit/cut transports already respect it.

## Verified transfer T4 — local records need not determine futures (B35, B108)

For

$$C=(0,1,4,10,12,17),\qquad D=(0,1,8,11,13,17),$$

the replay proved $\mathcal P_C(1,z)=\mathcal P_D(1,z)$, equivalently identical ordinary positive-difference multisets. Both $C\cup\{31\}$ and $D\cup\{31\}$ are Sidon, but $C\cup\{31,49\}$ is Sidon while $D\cup\{31,49\}$ is not. This is an exact computation-grade realization of B35's “amplitude loses information needed later” and B108's “same local record, different futures.”

The two hard capacity seeds in the replay give a second, direct Front-3 example: identical difference spectrum and singleton-candidate count can coexist with different exact capacities. These statements reproduce the programme's existing pair-data fence; they are not a new exclusion theorem, and no phase-winding number is promoted to a validity certificate.

## Refuted transfers

### R1 — B148: Sidon feasibility does not multiply under tensor/Cartesian products

If $|A|,|B|\ge2$, choose $a\ne a'$ and $b\ne b'$. In $G\times H$,

$$(a,b)+(a',b')=(a,b')+(a',b).$$

The two unordered pairs are distinct (and each has distinct elements), so $A\times B$ is **never** a nontrivial Sidon product. In $\mathbb Z_3\times\mathbb Z_3$, the four-point grid has ten unordered sum records but only nine sums. This refutes the proposed tensor-miss transfer to cyclic constructions, including Cartesian grids under CRT. It does not rule out nonproduct lifts or rounded algebraic templates.

### R2 — B197: no independent cubic identifier is forced

The proposed transfer was that two quadratic additive books could still require a third/cubic invariant to identify a seed. Equation (1) and its coefficient recursion refute that statement for normalized Sidon seeds: the **full quadratic sum support already determines the seed**. This does not rescue fixed finite triangle probes, which use only a small part of the sum data, and says nothing about reconstructing from the difference book alone.

### R3 — B203: the real rapidity is outside domain on wall pairs

Take the literal scalar minus/opposite energies $E^-=(x-y)^2$ and $E^+=(x+y)^2$. For every outside wall pair $x<0<y$,

$$E^--E^+=-4xy>0,$$

so $E^-/E^+>1$ and $\operatorname{artanh}\sqrt{E^-/E^+}$ is not real. The replay checked this on all 342 both-legal placements for $C$ at $p=34$. A signed log-ratio could be defined separately, but B203's displayed real formula supplies no wall-loss bound.

## Complete L5 table

“Object check” below means checking whether the mathematical objects and hypotheses in the card exist on a front; it is not a numerical experiment. A no-link is recorded only after that check or a proof attempt exposed the missing step.

| Card | Route | Grade | One-line content | Transfer candidate (front and exact statement) | Test performed, or proof attempt and gap | Verdict |
|:---:|:---:|:---:|:---|:---|:---|:---|
| B6 | L4→L5 | T | Entropy sums the ambiguity of boundary occupations. | F3: could binary entropy of mixed channels bound compatible capacity. | Object check: marks and legality are binary, but no channel occupations $\nu_k$ or entropy/capacity inequality is defined; independence of a hypergraph is not entropy. | **NO-LINK** — no common quantity or estimate. |
| B7 | L5→L5 | T | A knot signature can jump only at unit-circle Alexander roots. | F1: exclude a ruler when its mark polynomial has or lacks a root. | Proof attempt stops: no Alexander polynomial/signature is attached to $A\subset\mathbb Z_v$; the hole identity at roots gives no signature-jump theorem or binary-factor exclusion. | **NO-LINK** — root location alone is not a ruler criterion. |
| B8 | L5→L2 | V | A peripheral spectral gap is exactly distance to a lattice point. | F1: turn a small continuous arc gap into a modular exclusion. | Object check: cyclic collisions are exact equalities in $\mathbb Z_v$, with no holonomy curve or positive real gap in the target specification; no quantization step was supplied. | **NO-LINK** — continuous proximity is not the finite equality problem. |
| B9 | L1→L5 | T | Winding around a defect survives when spectral flow is zero. | F1: use winding of $F_A(e^{i\theta})$ as an orientation-independent validity test. | Gap: when defined, reflection preserves Sidonicity but changes winding $w$ to $\deg F-w$; no theorem relates numerical $w$ to any of the 240 collisions. | **NO-LINK** — phase data may help reconstruction, not this exclusion claim. |
| B10 | L5→L6 | V | A Riley-polynomial constant term is the Alexander polynomial up to a unit. | F1: transfer polynomial-identity testing to mark polynomials. | Object check: $F\widetilde F$ is available, but there is no Riley deformation variable or second polynomial identity forcing a 0/1 factor. Exact factorization cannot by itself certify Sidonicity. | **NO-LINK** — only a generic factorization reminder. |
| B35 | L3→L5 | V | A stable block/contour phase survives collapsing individual amplitude data. | F2/F3, T4: identical difference/intensity data do not determine later compatible extensions. | Exact $C,D$ future test above; hard capacity pair independently replayed. A different result would have refuted the claimed insufficiency. | **APPLIES (computation lead)** — data-retention warning only; no new exclusion or capacity bound. |
| B49 | L5→L5 | C | Three degeneracy loci coincide in the one-loop conjecture. | F1/F3: equate collision, capacity-drop and branch loci. | Object check: no Hessian potential, adjoint torsion or character curve exists on the finite fronts; the card is cited, not a general theorem. | **NO-LINK** — no dictionary and C-grade scope. |
| B50 | L5→L6 | V | The factor terminating a unitary arc determines its class. | F1: classify near-rulers by which algebraic factor terminates a deformation arc. | Proof attempt stops before computation: the target has no unitary arc, torsion factor or $\beta=0$ endpoint; ordinary integer repairs do not inherit this classification. | **NO-LINK** — no terminating-arc object. |
| B51 | L5→L5 | T | Reciprocity halves a polynomial root comparison via $u=t+t^{-1}$. | F1: reduce cyclic realizability to one reciprocal-polynomial comparison. | Object check: arbitrary mark polynomials need not be reciprocal, and Sidonicity does not require a unit-circle root; the $u$-substitution does not encode 240 distinct differences. | **NO-LINK** — missing reciprocity and root hypotheses. |
| B52 | L5→L5 | V | The arc endpoint, not a gap-size threshold, gives the exact class. | F3: replace candidate-count thresholds by an exact endpoint/capacity test. | Hard pair shows that a count-only rule would indeed fail, but no unitary arc endpoint is defined for a seed; the full hypergraph test comes independently from sum collisions. | **NO-LINK** — methodological resemblance, no transferred theorem. |
| B53 | L5→L6 | C | Alexander and holonomy curves are limits of one coloured invariant. | F1/F2: obtain sum and difference ledgers from one higher invariant. | Object check: no coloured Jones family or recursion exists for a ruler. T1 instead constructs an elementary two-ended polynomial directly, without AJ/Melvin–Morton input. | **NO-LINK** — the claimed common source is unavailable and C-grade. |
| B67 | L1→L5 | T | A closed shape loop can retain a nonclosed rotation-group lift. | F1: retain nonabelian repair memory to expose collisions hidden by arc lengths. | Proof attempt stops: repair constraints are scalar additive equalities; no $SO(d)$ bundle, zero-angular-momentum lift or isotropy-stratum obstruction is specified. | **NO-LINK** — no nonabelian operation to preserve. |
| B68 | L2→L5 | T | Chiral pairing produces index, signature and winding. | F1: use an unpaired spectral mode as a new integer exclusion. | Object check: directed differences already come in $\pm d$ pairs; no chiral root operator/kernel exists. Counting pairs gives $k(k-1)$, not a target-specific exclusion. | **NO-LINK** — no unpaired object on which to base an index. |
| B71 | L1→L5 | V | Metric magnitude is blind to orientation while holonomy changes sign. | F1/F2: add a sign/phase observable invisible to the difference spectrum. | Proof attempt stops: neither metric determinant nor curvature is defined by exact integer sum collisions; T4 supplies counterexamples but no orientation invariant or accept/reject law. | **NO-LINK** — no second observable follows. |
| B75 | L2→L5 | T | Middle spectrum terms cancel while extremal contributions accumulate. | F2: use cancellation to lower wall loss or $\max_s k_s$. | Algebra check: $W_p$ and every convolution coefficient $k_s$ count nonnegative placements; there is no signed reciprocal-gap sum to cancel. | **NO-LINK** — signed spectral cancellation is absent by definition. |
| B79 | L5→L1 | T | Use a scalar discriminant's phase when eigenvectors fail. | F1: replace mark reconstruction by a collision discriminant winding. | Gap: no discriminant is identified whose roots/winding are equivalent to sum-collision freeness. As in B9, reflection rules out an unqualified orientation-independent winding rule. | **NO-LINK** — the decisive invariant was not constructed. |
| B89 | L5→L7 | T | Reciprocity is first order while two-terminal conductance responds at second order. | F1: detect linear antisymmetry lost by squared ruler data. | The 316 near-seed's antipodal defect was replayed as $H=1,T=P=0$, but this follows directly from modular parity; no scattering matrix or Onsager evenness theorem transfers. | **NO-LINK** — useful warning, not a new mechanism. |
| B92 | L2→L5 | T | A unit determinant forgets the eigenphase wrap. | F1/F2: restore the binary/phase information discarded by power or difference data. | Object check: $\det R=1$ does not imply existence of a 0/1 mark polynomial. No transport $R$ whose wrap is a Sidon obstruction was constructed. | **NO-LINK** — phase loss is real but no ruler criterion results. |
| B93 | L4→L5 | C | An eta branch choice is not a positivity condition. | F1/F3: use a signed cut count rather than a positive spectral relaxation. | Object check: no Agmon ray or non-self-adjoint spectrum is attached to the finite problem; the existing binary-factor condition is stronger than positivity for independent reasons. | **NO-LINK** — no eta invariant and C-grade input. |
| B94 | L5→L3 | T | A Hamming-Lipschitz intensive ledger vanishes with the defect. | F2: infer a normalized wall-loss bound from bounded sensitivity. | Proof attempt stops: no normalized-Hamming action or knot-dependent $C_K$ exists for $W_p$. T2 instead uses exact far-legality and the proved slope, not B94's Lipschitz estimate. | **NO-LINK** — the load-bearing metric is missing. |
| B95 | L4→L5 | T | A permutation's threshold census determines its cycle type. | F3: read compatible capacity from a threshold profile. | Rank-two/three/four obstruction examples show that future feasibility depends on labelled higher edges; no permutation action makes that hypergraph a cycle Gram spectrum. | **NO-LINK** — cycle type is the wrong state summary. |
| B96 | L5→L7 | H | A phase/count circuit has an offset or return gap as its supply. | F2: assert a persistent offset controls normalized wall supply. | No quantified ruler statement could be formed: there are no rails, phase return or circuit in the definition of $W_p$; H-grade supplies at most an experiment lead. | **NO-LINK** — metaphor has no finite invariant. |
| B102 | L6→L5 | T | Ordered ratios plus one absolute anchor recover binding energy. | F2/F3: recover a seed or capacity from normalized ratios after fixing an anchor. | Object check: the fronts have no threshold recursion $I_{k+1}=I_k(1+\Gamma_k)/(1-\Gamma_k)$. T1's translation anchor is sufficient but does not use this theorem. | **NO-LINK** — no ratio recurrence or energy sum. |
| B104 | L5→L0 | T | The first $q$ moments certify permanent input-output silence. | F3: finitely many small extension tests certify all larger extensions. | The independent rank-four certificate and sharp quadruple $\{8,9,12,13\}$ replayed; Cayley–Hamilton gives no uniform bound on the obstruction hypergraph or capacity. | **NO-LINK** — finite arity is true independently, not a transfer of this theorem. |
| B105 | L1→L5 | T | Discarded products return in the projection associator. | F1: track per-position rounding through an associator to reproduce shared-phase closure. | Object check: no associative algebra/projection $P$ is defined on cyclic marks whose associator equals a modular sum collision. | **NO-LINK** — no operation under which the defect is the obstruction. |
| B107 | L5→L7 | D | One denominator knot supports several field loadings. | F1: vary a secondary parameter while retaining one algebraic ruler template. | Object check: no rational map $W$ or Hopf charge labels a modular ruler; template rounding changes marks, not an independent Hopf loading. | **NO-LINK** — topology/charge dictionary absent. |
| B108 | L5→L7 | V | Two states share all local records but evolve oppositely. | F3, T4: identical current additive summaries can have different exact capacities. | Complete $2^9$ subset checks gave capacities 1 and 2 on the hard pair; the $C,D$ two-step test independently confirms the same failure mode. | **APPLIES (computation lead)** — restates the known local-data fence, not a uniform estimate. |
| B128 | L5→L5 | T | A nonzero unitary winding needs an amplitude floor $\delta\ge16/d^2$. | F1: derive a new exclusion when a near-ruler defect is below that floor. | Proof attempt stops: no unitary commutator, branch guard $g$ or winding equivalent to Sidonicity exists for mark sets; hence the implication cannot be instantiated on controls. | **NO-LINK** — the central integer record is missing. |
| B135 | L5→L0 | T | Dual transport preserves a pairing rather than Euclidean length. | F1/F2: transport marks and readouts by inverse maps without losing additive information. | Object check: affine ruler maps are permutations of residues, not inverse row/column transports preserving collisions for variable modulus; no covector pairing certificate was obtained. | **NO-LINK** — no conserved pairing controls realizability. |
| B137 | L2→L5 | T | Nonnormality is the Dirichlet energy of a transported block field. | F3: encode global compatibility as zero of a graph connection energy. | Proof attempt stops: no Hermitian vertex blocks/unitary edge transports make zero energy equivalent to all unordered sums being distinct; the rank-four hypergraph remains a different exact encoding. | **NO-LINK** — zero-energy semantics do not match. |
| B139 | L2→L5 | T | A traceless perturbation enters a zeta log-determinant at second order. | F2: explain why difference summaries miss sum information until quadratic order. | Algebra check: T1's $F^2+F(z^2)$ identity is exact finite polynomial bookkeeping, not a Mercator expansion; no traceless perturbation or zeta regularization is present. | **NO-LINK** — perturbative tracelessness is not the mechanism. |
| B146 | L4→L5 | T | The complete complex has permutation coboundary constant $k/3$. | F1: turn local sum obstructions into a sharp coboundary expansion constant. | Object check: no $Sym(3)$-valued cochain, normalized-Hamming norm or balanced replication is defined by cyclic gaps; $k/3$ does not evaluate any collision count. | **NO-LINK** — different complex, coefficients and norm. |
| B147 | L4→L5 | T | A cycle's entropy deficit has exact odd-zeta finite-size corrections. | F3: model the prize error term as a finite-size entropy correction. | Object check: $h(N)-\sqrt N$ is an integer extremal error, not $D_\ell$; no entropy scaling limit implies the required all-$N$ inequality. | **NO-LINK** — no scaling theorem connects the quantities. |
| B148 | L5→L5 | T | Under tensor products, nonnormality misses multiply. | F1: construct larger cyclic rulers by multiplying independent Sidon factors. | Exact product identity in R1 gives a collision whenever both factors have at least two points; $\mathbb Z_3^2$ gives 10 records in 9 sums. | **REFUTED** — Cartesian/tensor Sidon products do not exist nontrivially. |
| B151 | L4→L5 | T | The entanglement offset is a log-odds of empty versus full. | F2: write wall loss as an analogous rare-event log-ratio. | Object check: placements are counted exactly, with no covariance $C_A$, empty/full probabilities or Gaussian state. Translation of seeds does not implement $K\mapsto K+kI$. | **NO-LINK** — no probabilistic offset representation. |
| B152 | L4→L5 | T | Particle-hole conjugacy forces the offset to zero. | F2: force wall loss to vanish for a symmetric near-extremal class. | No particle-hole unitary exists. As a concrete sanity check, even the small seed $C$ has $W_{34}=219$, so an unqualified symmetry-to-zero claim cannot survive. | **NO-LINK** — the required conjugacy and offset are absent. |
| B153 | L5→L7 | T | A positive log-ratio is a rapidity $\tau=2\operatorname{artanh}a$. | F2/F3: compose seed offsets or window corrections by rapidity addition. | Object check: integer wall counts and capacities have no positive boundary prediction errors $m,p$ or rapidity composition law. The exact translation rule is simply $(A+c)+(A+c)=(A+A)+2c$. | **NO-LINK** — no hyperbolic coordinate on the target quantities. |
| B154 | L4→L5 | T | One temperature requires equality in every traceless direction. | F3: certify capacity only after checking every admissible higher obstruction. | The sharp arity examples confirm the need for higher checks, but no $\beta$, $K_A$ or physical Hamiltonian appears; the rank-four proof supplies the finite quantifier itself. | **NO-LINK** — thermodynamic duality does not sharpen the certificate. |
| B156 | L3→L5 | T | Pole indices on $S^2$ prevent a global rigid direction. | F1/F3: obtain a global nonexistence obstruction from local defects. | Object check: there is no line field on a shape sphere and no Euler-characteristic budget for marks or hyperedges; local collisions can be deleted without a topological contradiction. | **NO-LINK** — no topological globalizing step. |
| B157 | L5→L7 | T | Mirror symmetry negates, and can annihilate, a knot's integer record. | F1: use reflection to exclude a nonzero ruler invariant. | Object check: reflection preserves cyclic validity, but no Levine–Tristram signature is defined from marks. A reflected ruler is a symmetry of the search, not a chirality obstruction. | **NO-LINK** — the integer record is not present. |
| B159 | L5→L5 | T | An additive path ledger is a potential exactly when all loops are silent. | F1, T3: no global unwrapped integer potential exists when the cyclic gap ledger returns $v$. | Direct proof by summing gaps; exact sums were checked on 312/319/314. | **APPLIES (proof-grade bookkeeping)** — mandates cuts/wrap tags, but gives no new exclusion. |
| B161 | L5→L0 | T | Two hidden states differ later iff a finite Lie derivative reaches the observed sector. | F3: finitely many higher additive probes expose any capacity difference. | Full $A+A$ separates all 31 homometric pairs, but this follows from (1); no Liouvillian $\mathcal L$ or bound $d_T^2-1$ improves the independent rank-four certificate. | **NO-LINK** — finite distinguishability does not transfer the operator bound. |
| B162 | L5→L7 | T | Entropy production splits into correlations and exported heat. | F2/F3: split capacity loss into cross-wall and same-side parts exactly. | The decomposition into cross/left-left/right-right pair conflicts is independently valid, but no entropy/mutual-information term equals an integer conflict count or gives a uniform estimate. | **NO-LINK** — the superficial ledger split has different quantities. |
| B163 | L5→L7 | T | Torus-knot representation arcs fill an eta-signature window. | F1: count admissible ruler arcs by a spectral window. | Object check: there is no knot group, meridian phase or twisted Dirac operator; ordinary contiguous arcs do not have Alexander-root birth/death endpoints. | **NO-LINK** — arc means a different object here. |
| B172 | L3→L5 | T | A cover retains a sign that the Gram observer loses. | F1: recover antipodal parity through a doubled cover. | The 316 example confirms the parity defect must be tagged, but no Gram metric/eigenline cover is involved; the existing affine-$\mathbb F_2$ lift theorem comes from direct parity rows. | **NO-LINK** — direct parity succeeds without this geometric theorem. |
| B174 | L5→L7 | V | Mirror-fixed objects retain only even/root-of-unity readings. | F1: use mirror symmetry to remove odd modular witnesses or restrict target parity. | Object check: ruler reflection acts on coordinates and preserves both even- and odd-modulus validity; no Kashaev invariant or mirror conjugation $q\mapsto q^{-1}$ applies. | **NO-LINK** — no parity exclusion follows from reflection. |
| B176 | L5→L7 | T | One Hawking partner is thermal and blind to the pair's future phase. | F2/F3: a one-sided wall/candidate record is blind to joint futures. | T4's finite counterexamples establish insufficiency directly. No pair phase, thermal state or CHSH record supplies an additional ruler invariant. | **NO-LINK** — same moral, no new finite mechanism. |
| B178 | L2→L5 | V | Loops permute exceptional points and thereby label their family. | F1: label near-seed repairs by a monodromy permutation. | Object check: modular arcs are fixed integers, with no square-root exceptional points or loops exchanging them; no connection or permutation of repairs is defined. | **NO-LINK** — no monodromy representation. |
| B182 | L5→L7 | T | Slow return and no return differ in a noncommuting limit. | F2, T2: distinguish fixed/linear/superlinear $p(D)$ before asserting a normalized wall law. | Proved (2) and its uniform superlinear consequence; replayed exact growth and normalized rows on $C$. | **APPLIES (proof-grade scope result)** — live window is not settled; no linear-window or capacity estimate claimed. |
| B183 | L2→L5 | T | The opposite of connection energy is the anti-parallel field energy. | F2, T1: distinguish the plus/sum book from the minus/difference book rather than inferring one from the other. | Constructed $\mathcal P_A(\pm1,z)$, verified (1), translated all 62 representatives and separated all 31 sumsets. | **APPLIES (proof-grade algebra)** — full sum data only; no scalar-wall or asymptotic bound. |
| B187 | L5→L3 | T | Odd loops frustrate the opposite book and a double cover combines both. | F1/F2: encode sum versus difference collisions by sign-twisted double-cover parity. | The direct 316 antipodal check works, but no sign-twisted graph holonomy or bipartite cover is necessary or constructed on arbitrary Sidon seeds. | **NO-LINK** — T1 has the two books; this cover adds no proved invariant. |
| B191 | L2→L5 | T | Connection energy ignores constants while the opposite book records them. | F2, T1: difference data lose translation, whereas sum data retain the $2c$ shift. | Exact polynomial translation identities proved and checked on all 62 homometric representatives with $c=7$. | **APPLIES (proof-grade algebra)** — normalization/window placement matters; no uniform wall bound follows. |
| B193 | L3→L5 | T | Odd-ring sign shifts make two frustration floors alternate. | F1: distinguish even-modulus antipodal defects from odd-modulus collisions. | Exact near-316 ledger gave $H=1,T=P=0$. This elementary distinction is valid, but no ring field/twist energy maps to the ruler and the theorem's quarter bound has no analogue. | **NO-LINK** — parity bookkeeping is independent of this card. |
| B195 | L5→L2 | T | The two ends of a Bass–zeta pencil are the two books. | F2, T1: put difference and sum polynomials at opposite ends of $\mathcal P_A(u,z)$. | Literal two-ended polynomial constructed; ordered-sum/difference roles and diagonal correction checked on the complete homometric census. | **APPLIES (proof-grade algebra)** — useful exact representation, not a zeta estimate. |
| B196 | L2→L5 | T | A zeta zero leaves its circle iff a prime-trace recurrence has a minimal solution. | F1/F3: replace modular nonexistence by a three-term continued-fraction test. | Object check: no twisted adjacency, prime-trace sequence or Ramanujan parameter $q$ exists for a fixed cyclic ruler; no recurrence was derived from unordered-sum collisions. | **NO-LINK** — missing dynamical system and recurrence. |
| B197 | L5→L4 | T | A triangle's primitive cubic record survives when two quadratic books do not. | F2: infer that a third/cubic additive invariant is necessary to identify normalized Sidon seeds. | Full quadratic sum support determines every mark recursively by (1); all 31 homometric pairs already split there. | **REFUTED** — no third invariant is forced for full-data seed identification. |
| B198 | L7→L5 | T | Frobenius squares erase a sign retained by the quadratic-twist count. | F2: recover a sign/phase lost by the difference spectrum using an arithmetic twist. | Object check: no elliptic-curve point count $a_p$ or good prime is attached to $A$; T1's sum/difference distinction needs no Frobenius edge. | **NO-LINK** — no arithmetic twist with ruler semantics. |
| B203 | L5→L5 | T | Book ratios give path length; signs determine the endpoint distance. | F2: turn outside-pair energies into a real rapidity route bound for wall loss. | For all outside pairs $E^-/E^+>1$; the displayed artanh is not real, verified on all 342 $C,p=34$ legal placements. | **REFUTED** — the literal real-formula substitution fails before any estimate. |
| B204 | L4→L5 | T | The boundary residual ratio determines and can flip the offset sign. | F2: locate a wall-loss transition where two Schur residuals trade places. | Object check: $W_p$ is a nonnegative count with no covariance Schur residuals or signed offset; adding outside marks does not implement this recurrence. | **NO-LINK** — no residual ratio or sign-flip quantity. |
| B205 | L5→L7 | V | Rice–Mele and Kitaev chains treat a self-dual mode oppositely. | F2/F3: force a self-dual near-extremal seed to have zero loss/offset. | Object check: no Nambu doubling or mode $\nu=1/2$ exists for integer marks; no particle-number/pairing symmetry implies an additive-capacity statement. | **NO-LINK** — self-duality has no seed counterpart. |
| B208 | L4→L5 | T | The offset's rate is bounded by twice the square root of sensitivity times metric speed. | F2: bound the rate of normalized wall loss by an operator speed. | The actual discrete slope is exactly $S$ after stabilization, and T2 gives a direct ratio estimate; no $C$, projected gradient $F$ or metric $g$ supplies a sharper count bound. | **NO-LINK** — Cauchy–Schwarz cannot be instantiated with the card's variables. |
| B210 | L5→L3 | T | The rate bound fails off orthogonality, and a census-only sharp norm cannot suffice. | F3: conclude compatible capacity cannot be a sharp function of the difference census alone. | Hard homometric capacities 1 versus 2 confirm that conclusion independently, but no idempotent covariance-to-capacity proof exists; the operator counterexample itself is unrelated. | **NO-LINK** — conclusion has a direct finite witness, but this theorem does not transfer. |

## Smallest decisive tests still suggested by live cards

1. **B182 / Front 2 — linear windows.** With $p=cD$ and near-extremal $\eta\sqrt D\le|A|\le C\sqrt D$, compute exact normalized loss and the full killed-sum vector for increasing $D$, with $c$ fixed before looking at the data. A claimed uniform bound must state $c$ and its quantifiers. Superlinear $p(D)$ is already settled in the uninformative direction by (2).
2. **B183/B191/B195 / Front 2 — aggregation test.** Any proposed scalar wall statistic must first be run on the displayed diameter-18 homometric pair. Scalar normalized loss and sampled $\max_s k_s$ already tie there, so a successful discriminator must use locations, a richer spectrum, or additional seed data.
3. **B35/B108 / Fronts 2–3 — surrogate regression.** Any new capacity predictor based on current/additive summaries must pass both the $C,D$ future pair and the hard capacity pair before asymptotic work. Those tests already kill difference-spectrum-only and singleton-count-only versions; richer predictors remain untested.
4. **B159 / Front 1 — transport domain audit.** A proposed cut-free interval lift must be rejected by the cycle sum. For any new cut-based family, completeness requires every marked cut or an exact symmetry quotient. This is a check of search coverage, not a new likely witness mechanism.
5. **B148/B197/B203 — no further test without a new object.** Product grids, a compulsory extra cubic invariant, and the displayed real rapidity are refuted in the stated forms. Only a genuinely nonproduct lift, a *restricted* probe budget, or a separately derived signed log coordinate would reopen them.

No other L5 card supplied a live, quantified mechanism on the three fronts.

## Final scope statement

The complete audit does not close a cyclic target and does not improve $h(N)$. Its useful transfers are (i) an exact sum/difference polynomial representation, (ii) a proof that superlinear windows make normalized wall loss vanish uniformly in the near-extremal upper-size class, (iii) a precise cyclic-potential bookkeeping obstruction, and (iv) computation-grade local-data/future counterexamples. Its strongest negative result is that even after full sumsets split every homometric pair, scalar normalized wall loss can remain tied for every stabilized window. These are scope and mechanism results, not solutions of Fronts 1–3.
