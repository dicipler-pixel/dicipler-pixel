# Target A — independent derivation and fence note

Status: mathematical derivation checked from v15 lines 2766–2776. Formal audit of the builder's file is pending. The VM actually reports **Lean 4.35.0** (`lean --version`), not the 4.33.1 named in the expedition brief; all replay records must state the version actually used.

## General principle (before Lean)

For a finite hidden system `(D,B,C)`, the entire observable history is determined by the finite list of moments `BD^jC`, `j < dim D`. Cayley–Hamilton makes every later power a linear combination of those powers. Conversely, the moments are the Taylor coefficients of the kernel and the coefficients at infinity of the resolvent, so no observable identity can erase a nonzero moment. The dimension of the hidden space, not the number of parameters or the degree of an individually guessed polynomial, is the data horizon.

More generally, if `a_n` is the observable sequence associated with a square matrix `D` of size `q`, then every matrix polynomial identity `p(D)=0` gives the corresponding linear recurrence for `a_n`. The characteristic polynomial supplies one universal identity of degree `q`. This statement needs no Hermitian hypothesis.

### Block derivation of the two-channel theorem

Let `μᵢ,n = BᵢDᵢ^nBᵢ*` and `M_n = μ₁,n − μ₂,n`. Put

`D = diag(D₁,D₂)`, `B = (B₁, −B₂)`, `C = (B₁,B₂)*`.

Then `B D^n C = M_n` for every `n`. If `K₁(t)=K₂(t)` for every real `t`, the exponential series gives

`0 = K₁(t)−K₂(t) = Σ_n (−it)^n/n! M_n`.

Uniqueness of power-series coefficients gives `M_n=0` for all `n`. A concrete recursive formulation, useful for auditing necessity, is: `M₀=0` from `t=0`; after proving `M_j=0` for `j<n`, divide the series by `t^n` and take `t→0` to isolate `M_n` up to the nonzero factor `(−i)^n/n!`.

Conversely, if `M_n=0` for `n<q₁+q₂`, Cayley–Hamilton for the block matrix, or reduction of `X^n` modulo its characteristic polynomial, proves `M_n=0` for every `n`. The same exponential series then gives `K₁=K₂`. Thus the equivalence is

`K₁=K₂  ↔  ∀ n < q₁+q₂, μ₁,n=μ₂,n`.

The backward implication is genuinely finite-dimensional; no boundedness, normality, or Hermitian assumption is needed. The forward implication proves all moments, not merely those below the horizon.

### Transfer-silence version and endpoint sharpness

At infinity,

`B(zI−D)⁻¹C = Σ_j BD^jC / z^(j+1)`.

Thus identical vanishing is equivalent to vanishing of every moment, and Cayley–Hamilton reduces this to `j<q`. For the size-`q` lower shift `D e_k=e_(k+1)` (`k+1<q`), with `B=e₁*` and `C=e_q`, one has `BD^jC=0` for `j<q−1` and `BD^(q−1)C=1`. Hence `q−1` initial moments cannot suffice in general.

The paper's separate two-channel example has `B=(1,1)/√2`, `D₁=diag(0,2)`, `D₂=diag(1,1)`. It gives `μ₁,₀=μ₂,₀=1`, `μ₁,₁=μ₂,₁=1`, but `μ₁,₂=2` while `μ₂,₂=1`. The kernels are `(1+e^(−2it))/2` and `e^(−it)`, respectively, hence `1` and `−1` at `t=π`. This example alone proves only that moments `0,1` are insufficient at horizon four; endpoint sharpness comes from the shift example.

## Verification requirements for the builder's Lean file

1. The final statement must quantify over the actual matrix exponential for all real `t`, with the two hidden dimensions adding to `q₁+q₂`; a statement only about resolvents or an abstract recursively closed sequence is a lemma, not the requested corollary.
2. The exponential-series bridge must be present in both directions (or an equivalent analytic argument). Invoking the resolvent equivalence without this bridge leaves a gap.
3. The block power and block observation identities must be proved for all `n`, including `n=0`; conjugate-transpose signs must yield `M_n`, not `μ₁,n+μ₂,n`.
4. Cayley–Hamilton must reduce all exponents, not merely `n=q₁+q₂`.
5. The sharp shift must prove both silence below `q−1` and a nonzero moment at `q−1`; the spectral example must prove both initial equalities and kernel inequality at `π`.
6. Every declaration needs `#print axioms`; only `propext`, `Classical.choice`, and `Quot.sound` are accepted. Source and comments are scanned for placeholders and custom axioms.
7. Following the house repository at commit `d6016ec`, false controls have two layers: a wrong statement with an honest proof attempt that Lean rejects for a mathematical reason, and a compiling file proving the negation by a concrete counterexample. A tactic failure alone is not enough.

**PROOF** labels: the convergence argument, Cayley–Hamilton reduction, and sharpness identities above are symbolic proofs.

**COMPUTATION** labels: the moments and kernels of the `(0,2)/(1,1)` example are explicit computations; their Lean transcriptions still require proof.

## Erdős data-threshold fence (scope discipline)

For any capacity certificate based on two finite hidden channels, the certificate must state the moment order it consumes and that order must reach the dimension bound appropriate to the proposed comparison. A lower-order record is not, merely by agreeing, a certificate of equal futures. This packages the general reason behind enumerated failures such as sum-reconstruction, equal-normalized-loss pairs, and identical-book pairs: those examples witness missing data, while the theorem supplies the exact finite horizon at which the corresponding two-channel comparison becomes complete.

This is an identifiability fence, not a claim that every Erdős record is literally a two-channel memory kernel. Applying it to a proposed capacity certificate requires an explicit encoding of that certificate's data and candidate hidden systems. It makes no `h(N)` assertion and no prize-solution assertion.
