# Target A — independent critic audit

## Independence and source reconstruction

I wrote `TargetA-critic-statement.md` before opening any builder Lean proof. I independently regenerated `v15-regenerated.txt` from the project PDF and verified SHA-256 `4548c89f89c6c9fa81227f1a2bf33db2c2db7ef49f61f2bb5fe739ef6f7fb107`, exactly matching `/tmp/v15.txt`. Lines 2766–2776 and 3186–3193 establish `q₁=q₂=2`, `r=1`, common row `B=(1,1)/sqrt2`, spectra `(0,2)` and `(1,1)`, `Q=4`, equal moments at orders 0 and 1, and unequal second moments/kernels.

The independently derived statement is equality of all real-time kernels iff the moments agree for every `n<q₁+q₂`. Necessity holds at every order. The block identity includes `n=0`, and finite sufficiency follows by Cayley–Hamilton plus the exponential series.

## Builder declaration audit

After completing the source audit, I inspected and rebuilt the builder's `TargetACore.lean`, `TargetAAnalytic.lean`, and `TargetABlock.lean` in this directory, without modifying the builder's files. The generic theorem `MomentRecovery.two_channel_moment_recovery` proves both directions for arbitrary finite complex matrices and arbitrary conformable right maps `C₁,C₂`. Its horizon is `Fintype.card (q₁⊕q₂)`.

`TargetACriticFinCorollary.lean` specializes it to `Fin q₁`, `Fin q₂` and `C_i=B_iᴴ`; `simpa` yields exactly the numerical bound `n<q₁+q₂`. The closing equivalence and the exact specialization compiled with the VM's actual `Lean 4.35.0` and full Mathlib. `AuditBlock.log` records no dependencies outside `propext`, `Classical.choice`, and `Quot.sound` for the main theorem, block identities, transfer silence, Cayley–Hamilton propagation, exponential sufficiency, and analytic necessity. The necessity argument is valid: entrywise complex power series, zeroes at `1/(k+1)`, the identity principle, and removal of the nonzero factorial multiplier.

## Positive sharpness certificates

- `TargetACriticPaperExample.lean` proves the normalized paper computation itself, including both normalized kernel values `+1` and `-1` at `π`.
- `TargetACriticEndpoint.lean` proves a separate rational-entry endpoint example: moments at `n=0,1,2` agree, third moments are `0` and `-4704`, and kernels at `π/2` are `0` and `-48I/25`.

This separation is necessary. The paper example cannot alone falsify the stronger `n<Q-1=3` criterion because its second moments differ. The rational example does falsify that criterion. Every reported axiom closure in both certificates contains only the three permitted axioms.

## Expected-failure controls and replay

`TargetAControlQ1.lean`, `TargetAControlQMinus1.lean`, and `TargetAControlWrongDirection.lean` all fail to elaborate at their intended contradictions, not at missing imports or tactics. The first two end at `False` after the proved kernel values `0` and `-48I/25`; the wrong-direction control ends at an impossible moment self-inequality. Their positive premises are independently proved by the certificates above.

`TargetA.lean` aggregates the audited general proof, exact adjoint/`Fin` corollary, and both positive examples. `TargetA.md` gives the plain block/Cayley–Hamilton principle before the capacity/Erdős reading, retains the official $1000 [Erdős Problem #30](https://www.erdosproblems.com/30) link, and makes no new Sidon or capacity-bound claim.

Full replay:

```sh
./VerifyTargetA.sh
```

It rebuilds every module from source, reruns all controls, checks their failure signatures, and parses all axiom reports. Latest result:

```text
Positive endpoint and normalized paper certificates compiled with allowed axioms; all three controls failed at their intended contradictions.
All reported axiom closures contain only propext, Classical.choice, and Quot.sound.
Target A replay and all expected-failure controls passed.
```
