# Erdős 30: an exact test of the OpenAI tensor transfer

Date: 2026-11-30. Research lane A. This is a mathematical transfer audit and executed finite counterexample, not a proof of Erdős 30.

## Sources and what was actually read

The current `openai/math` repository was pinned at commit `3344da59991ed94f9ba711217b29c1d760badfa6` (the November 25 merge of the November 24 release). The full 730-manuscript `CONTENTS.md` was fetched and searched: no case-insensitive match for `Sidon` or `Golomb` and no explicit Erdős 30 catalogue entry was found. This is a catalogue search, not a search of every proof file.

Fetched and read the October 2 upper-bound paper's complete LaTeX file, including the definitions, shared-leg separation and entropy lemma, determinant filtration, shifted tripling, and diagonal-growth proof. Also fetched and inspected the November 24 tensor-geometry introduction and price calculus and the matrix lower-bound introduction, price calculus, list-distinctness and obstruction sections. The additional width and diagonal source files are retained as sources but were not fully audited. No Lean compilation or full proof validation of these external papers was performed.

Primary paths at that pin:

- `preprints/Matrix-Multiplication-Nine-Fourths-October-2-2026/build/paper.tex`
- `preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/{intro,prices,width,diagonal}.tex`
- `preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/build/{intro,prices,list,obstruction}.tex`
- Independent exposition: Amir Shpilka, ECCC TR26-281, https://eccc.weizmann.ac.il/report/2026/281/ . The parent also read this source in the preceding turn.
- Current Sidon primary paper: Carter–O'Bryant–Tao, https://arxiv.org/abs/2610.36207 . It gives explicit coefficient improvements at the `N^(1/4)` error scale; it does not claim an exponent below 1/4.

## 1. The actual mechanism in the matrix upper bound

For finite tensors, a spectral point `lambda` is additive on full direct sums, multiplicative on tensor products, normalized on a scalar tensor, and monotone under arbitrary local linear substitutions. This is not a matrix eigenvalue or an arbitrary positive numerical score.

The proof uses polynomial multiplication

`C(a,b) = sum_{0<=i<a, 0<=j<b} x_i y_j z_(i+j)`.

Interpolation gives tensor rank `a+b-1`. Its main separation result applies only to tensor blocks sharing one leg while having matched disjoint sectors on both other legs. It proves a shared-leg entropy inequality of the form

`lambda(T) >= exp(p_X H(q)) product_i lambda(T_i)^(q_i)`.

A symmetrized profile `P(a,b)` formed from all six permutations of a spectral point then satisfies:

1. `P(a,b)=P(b,a)>0` and `P(1,b)=b`;
2. `2P(a,b) >= P(a,b-1)+P(a,b+1)`;
3. `P(a,3h+a-1) >= 3P(a,h)`;
4. `P(a,b) <= (a+b-1)^(1/t)`.

The first three imply `P(a,a)>=a^(4/3)`. One explicit recurrence is, with `D_a=P(a,a)` and `H_a=2D_a/(3a-1)`,

`H_a >= (1+1/[3(a-1)]) H_(a-1)`.

The rank bound then forces `t<=3/4`, and the spectral comparison yields exponent at most `9/4`.

**Transfer obligation:** A proposed Sidon capacity profile must actually satisfy these structural operations and inequalities, or prove appropriate replacements. Calling a score a spectral price does not establish any of them. In particular, the primitive objects and the permissible substitutions matter.

## 2. The faithful initial Sidon encoding

For `A={a_1,...,a_k} subset {0,...,D}`, form

`T_A = sum_(i,j) x_i y_j z_(a_i-a_j)`.

It is a restriction of `C(D+1,D+1)`: put the first input on degrees `a_i`, the second on degrees `D-a_j`, and shift output labels by `D`.

When A is Sidon, every off-diagonal difference has a unique ordered pair. Relabeling the output basis gives the canonical tensor

`Q_k = z_0 sum_i x_i y_i + sum_(i != j) z_(i,j) x_i y_j`.

Thus the abstract tensor orbit retains k but forgets the locations of its distinct nonzero differences. Its output flattening has rank `k(k-1)+1`. The other research lane supplies the matching elementary rank decomposition, so this is also its exact rank and border/asymptotic rank. The interval embedding is extra information.

This warning is stronger than a verbal analogy objection. The next section constructs a false converse exactly.

## 3. Executed obstruction: an unrealizable five-mark ruler becomes a valid linear tensor restriction

**Proposition.** Over Q, `Q_5` is a local linear restriction of `C(11,11)`, although no five-element Sidon set is contained in `{0,...,10}`.

### Construction

Put

`P(t) = product_(r=1)^20 (t-r)`.

Use these five ten-element root subsets:

```
S0 = [5,6,7,8,11,14,17,18,19,20]
S1 = [4,5,7,8,10,12,13,15,18,19]
S2 = [1,2,4,6,7,9,10,11,17,18]
S3 = [3,4,8,9,10,13,14,16,19,20]
S4 = [3,6,9,10,11,12,14,15,19,20]
```

Define `p_i(t)=product_(r in S_i)(t-r)` and `q_i(t)=P(t)/p_i(t)`. Both have degree 10, and `p_i q_i=P` for every i.

Restrict the two polynomial inputs to

`p(t)=sum_i x_i p_i(t)` and `q(t)=sum_j y_j q_j(t)`.

Their product is

`P(t) sum_i x_i y_i + sum_(i != j) p_i(t) q_j(t) x_i y_j`.

The 21 polynomials consisting of P and all 20 off-diagonal products form a basis of polynomials of degree at most 20. This was checked by an independent integer, fraction-free Bareiss determinant of their coefficient matrix. The determinant is

```
-27385311940397205585295560455667019028601898356012487632498886252630138487417224728986460897195086177063110873242397438277516022776743519038996480000000000000000000
```

and is `351100 modulo 1000003`, so it is nonzero. An invertible rational change of output basis therefore turns this restricted multiplication into exactly `Q_5`.

Separately, all `binomial(11,5)=462` integer five-subsets of `{0,...,10}` were checked; none has ten distinct positive differences. The positive control `{0,1,4,9,11}` does have all ten differences distinct.

### Interpretation

The candidate necessary condition

`Q_k is a local linear restriction of C(D+1,D+1)`

is strictly weaker than the existence of an interval Sidon ruler. At `(k,D)=(5,10)` every invariant monotone under the allowed linear restrictions must accept this tensor comparison, even though the desired ruler is impossible.

This does not refute any OpenAI matrix theorem. It refutes the direct converse needed to use that comparison as an exact Sidon model. It is a finite obstruction, not a proof that every conceivable asymptotic tensor approach fails.

A broader exploratory sweep found the same kind of full-rank polynomial construction at `D=k(k-1)/2` for k=3,4,5,6,7,8, with exact ranks 7,13,21,31,43,57 modulo 1000003. Only k=5 was independently rebuilt with an integer determinant and exhaustive integer-ruler comparison. The sweep is not a uniform construction theorem.

## 4. A precise repair, and the cost of that repair

A natural repair is to keep the integer degree of every basis element and only allow maps preserving that degree. Give `x_i` grade i, `y_j` grade j and `z_l` grade -l. Every term of C has total grade zero. With one-dimensional degree spaces, degree-preserving local maps cannot mix different integer addresses: they only rescale or remove modes.

This invalidates the polynomial-divisor witness above: its inputs mix degrees 0 through 10 and its output map mixes all 21 degrees.

But the rank model changes too. A homogeneous simple tensor of total degree zero has homogeneous factors. In these one-dimensional degree spaces it occupies only one coefficient `(i,j,i+j)`. Hence the minimum number of homogeneous simple summands in `C(a,b)` is exactly `ab`, its number of supported terms, rather than `a+b-1`.

Consequently, one cannot retain the OpenAI interpolation rank bound unchanged while simultaneously demanding this strict degree preservation. The numerical saving in interpolation uses precisely the linear mixing that exact grading forbids.

A potentially useful intermediate construction is **block grading with explicit carries**: allow mixing within a degree interval but keep the interval index and the carry when adding two degrees. That is a defined research direction. It needs its own monotonicity and composition theorem; the ungraded theorem does not automatically supply one. The independent breaker lane is constructing the exact carry-state representation, while the capacity lane is testing hierarchical prices on the existing actual pools.

## 5. What the new Euclidean prices say about the user's load and geometry ideas

The November paper assigns a price `H(T;x)` to a tensor whose parties are placed at sites. Tensor products add these prices; local maps cannot increase them. A shared q-valued label at sites S has price `W(S) log_2 q`, with W the normalized mean width. On a line, W(S) is just `max S-min S`.

This supplies a mathematically explicit sense in which a common label can have a cost determined by the whole configuration rather than a sum of isolated local costs. It does not identify a physical spacetime metric, a mass gap, or the user's Hessian with that price. Here the Euclidean placement and spectral point axioms are part of the source hypotheses.

For a complete graph of independent binary wires placed at ordered marks `a_0<...<a_(k-1)`, the source formula reduces exactly to

`H = sum_(i<j) (a_j-a_i) = sum_i (2i-k+1) a_i`.

The two sets

`A={0,1,3,7}` and `B={0,2,4,7}`

both have this price 23, cardinality 4, and diameter 7. A is Sidon; B repeats the difference 2. This control was checked exactly. The aggregate wire price therefore loses a collision distinction. Keeping the separate distance labels would retain it, but then those labels must survive every later operation.

Within one fixed ordering chamber this particular wire price is linear, so its ordinary Hessian is zero. An obstruction Hessian cannot be inferred from this price merely by renaming it; additional nonlinear functionals or wall structure must be specified.

## 6. Why list-distinctness hardness is not yet a Sidon bound

The new matrix lower bound invokes the complexity of testing arbitrary lists for distinctness, uniformly over independent batches. A Sidon test feeds it the list of differences `a_j-a_i`, but those inputs are highly constrained: for ordered triples,

`d_ij + d_jl = d_il`.

There are only k generating marks but `k(k-1)/2` difference records. A lower bound for the function on all independent lists need not survive restriction to this special input family. To import the source theorem one needs an explicit reduction preserving the independent inputs and its resource model; none has been established here. Merely observing that both tasks test collisions is insufficient.

## 7. Executed files and present result

- `tensor_relaxation_probe.py`: exact finite-field exploratory search.
- `tensor_relaxation_probe.json`: complete successful small-case constructions.
- `verify_nonmonomial_witness.py`: independently reconstructed integer polynomials, Bareiss determinant, all 462 integer configurations, and wire-price control.
- `nonmonomial_witness_verified.json`: PASS receipt and full integer coefficient matrices.
- Pinned source files retained in this lane for inspection.

**Established in this lane:** a faithful initial encoding; exact identification of where labels are forgotten; a Q-linear forbidden-ruler counterexample to the direct tensor comparison; an exact graded repair with its rank cost; and a clear statement of the remaining block/carry composition problem.

**Not established:** a new uniform Sidon bound, an exponent improvement, a prize solution, a full validation of the external matrix papers, or literature novelty of the counterexample construction.

## 8. Bounded constructive follow-up: what survives with grades

A useful part of the source construction **does** preserve an existing degree label. In finite separation, the source variables `x_a^(r), y_(h,b)^(r), z_(h,c)^(r)` are mapped to sums of variables carrying the same respective original index a,b,c. The added registers r,g,u,v and sector-copy labels can all have degree zero. Thus the substitutions and the final degeneration preserve the original degree of each coefficient. Algebraically the Fourier label filter is

`u-v+2(g-h)=0`,

and the total degeneration weight is

`g^2+hu-h^2-hv=(g-h)^2`.

The weight-zero part is exactly `g=h,u=v`. This extends the finite separation identity to graded tensors, with degree-zero auxiliary registers. An exact combinatorial implementation checked M=1,...,8, retaining respectively M^2 sector/dot-product labels. The general calculation above is the proof; these checks are finite implementation controls.

This gives a legitimate label-management adapter. It does not restore the ungraded interpolation-rank bound or automatically provide a useful Sidon spectral point.

One concrete graded spectral point can be constructed as follows. For a tensor of total grade zero, flatten the output against the other inputs and let `r_d(T)` be the matrix rank of its degree-d block. For any positive real q,

`F_q(T)=sum_d r_d(T) q^d`

is additive under full direct sum, multiplicative under tensor product, and monotone under degree-preserving local maps. Multiplicativity holds because degree blocks combine by convolution, while each pair of blocks has a Kronecker-product flattening. The scalar tensor at grade zero has value one.

For the abstract pair-distinctness tensor with the actual difference grades retained, its rank profile is

`R_A(z)=1+sum_(i != j) z^(a_i-a_j)`.

The ambient difference capacity is

`B_D(z)=sum_(d=-D)^D z^d`.

The original Sidon condition is the coefficientwise inequality `R_A <= B_D`. Applying any of the positive multiplicative scalarizations gives the necessary inequalities `R_A(q)<=B_D(q)` for q>0.

**Exact control showing why one must keep the coefficient ledger:** for the non-Sidon set B={0,2,4,7},

`B_7(q)-R_B(q) = q^6+q^(-6)+q+q^(-1)-q^2-q^(-2)`.

This is strictly positive for every q>0: writing q=exp(t) gives `2cosh(t)+2cosh(6t)-2cosh(2t)>0`. Nevertheless B repeats difference 2. Thus **the whole one-parameter family** of these multiplicative graded flattening prices accepts this non-Sidon configuration. It is not just a poor choice of q. `graded_transfer_check.py` verifies the coefficient identity and seven exact rational evaluations; the cosh inequality proves the statement for every positive q.

This bounded attempt produces a valid algebraic adapter and a precise failure of its simplest scalar price family. It supports keeping the user's separately addressed capacity rows and their joint prices. A successful uniform theorem still requires a composition rule which retains these rows without collapsing them to a scalar summary. No such uniform theorem was proved in this lane.
