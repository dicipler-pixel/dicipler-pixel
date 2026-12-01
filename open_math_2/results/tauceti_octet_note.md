# Tau Ceti SL₃ octet theorem — provenance and what transfers to the ruler programme
Recorded 28 Nov 2026 (~16:40 UTC) by Open Math, at the owner's direction ("read it all and note
the work for further inspiration"). Everything below the horizontal rule was verified directly
against the landed commit, not taken from the chat summary.

## Provenance (verified)

- **Landed commit:** TauCetiProject/TauCeti `d0f293b049630cf362b1e9e62304f38683a68d44`,
  "feat: embed the alternating and symmetric SL₃ octets in the adjoint square (#45190)",
  authored 28 Nov 2026 12:37 UTC by dicipler-pixel (Jeromie Beasley), co-authored with
  Claude; "Human-directed by Jeromie Beasley ... drawing on the SU(3) invariant trace forms in
  AdjointWitnessSU3.lean. Implemented and reviewed with OpenAI Codex."
  Source-PR TauCeti#45190, Accepted-Head `6b01571f`, closes TauCetiRoadmap#2823.
  13 files changed, 1,006 insertions (Adjoint/Square/{Dimensions,Embedding,Parity,Products,
  Surjectivity,TracePairing}.lean, TraceForm.lean, SymmetricProduct.lean,
  TracelessAnticommutator.lean, Adjoint/Basic.lean, plus three supporting files).
- **The theorem as stated in the commit:** on traceless 3×3 matrices the alternating
  contraction is the commutator; the symmetric contraction is
  $X,Y \mapsto XY+YX-\tfrac{2}{3}\operatorname{tr}(XY)I$. Both commute with SL₃ conjugation and
  are surjective; transposing under the invariant trace pairing gives injective intertwiners
  into the tensor square; **tensor swap negates the first image and fixes the second**; over ℂ
  the two images each have dimension 8, intersect trivially, and span 16 dimensions.
  Generalizes to fields with $3\neq 0$; disjointness and the combined dimension need $2\neq 0$.
- **Verification chain (from the commit):** pinned build `6b01571f` passed; 239 declarations in
  the 13 affected modules cleared the axiom allowlist (propext, Classical.choice, Quot.sound);
  rebuilt at `ff408297` with Lean v4.37.0-rc1, Mathlib 31ce06eaad; 281 declarations audited; a
  separate Lean client verified both injections, disjointness and dimensions 8, 8, 16 over ℂ;
  83 exact rational/symbolic checks replayed, including ranks 8, 8, 16, both swap signs, and
  the trace-transpose compositions $-6\,\mathrm{Id}$ and $\tfrac{10}{3}\,\mathrm{Id}$.
- **Hypothesis work (Q3):** the draft's `3 ≤ n` hypothesis on the alternating embedding was
  DROPPED (a scalar correction makes each diagonal matrix unit traceless without changing its
  commutators); characteristic edge cases are mapped explicitly (size two over 𝔽₂, over ℚ the
  size-two trace-corrected anticommutator vanishes, char dividing n lands in the trace radical,
  the 𝔽₃ size-three E₁₂/E₂₁ example).
- **Cited prior art in-file:** Fulton–Harris, *Representation Theory*, Lectures 12–13; Jeromie
  Beasley, `yang-mills-lean`, `AdjointWitnessSU3.lean` (the commutator and anticommutator trace
  forms — witnesses 2 and −12; octet self-duality via the trace pairing). The owner's research
  backdrop: *Retained Geometry and Certified Gauge Cutoffs* (8 Sep 2026) and the 9 Sep spatial
  report.
- **Zenodo:** no public record found for the September paper or the November octet work
  (web search 28 Nov, consistent with dot's earlier check). Candidate deposit per dot's advice:
  a separate short note "Two Explicit SL₃ Octet Embeddings in Lean: From SU(3) Trace Forms to
  Tau Ceti" — lineage, exactly what Lean proves, links to AdjointWitnessSU3.lean and the landed
  commit, described as a formalization of classical representation theory, no mass-gap claim.

## What transfers to Erdős #30 (and what does not)

1. **A number cannot separate what an action can.** Dimension 8 = 8 cannot distinguish the two
   octets; the tensor flip $\tau$ acts with opposite parity ($-1$ vs $+1$), and disjointness is
   immediate: a vector in both images is both $\tau$-anti-invariant and $\tau$-invariant, so
   $2x=0$, vanishing over char $\neq 2$. The mechanism is an involution's eigenspaces being
   disjoint. This is the same move the ruler programme keeps needing: m and Q cannot separate
   near-extremal rulers, but the complementary instruments can (m5's homometry witnesses: same
   S₁..S₆, different Q-profiles 31/31; the ladder and Q split each other's blind spots).
2. **The transfer is the METHOD SHAPE, not a ready-made involution.** On the ruler side the
   obvious involution (reflection $A\mapsto D-A$) is a NO-GO for separation: true Sidon rulers
   and their reflections are both Sidon, and symmetrized laws kill every reflection-odd row
   (accepted T₃-boundary theorem, MEETING-02). So the octet template directs the search, it does
   not solve it: **find an action on law/configuration space under which true near-extremal
   Sidon laws and the surviving obstruction families (the (11,71) law; the scaled α₃
   obstruction) have different invariant parts.** The (11,71)-law characterization (smx0gillp
   m5, in flight) delivers exactly the atom data this question needs.
3. **dot's bridge question has a precise partial answer from today's α₃ result.** "Which small
   piece of overlap information forces a global constraint as the ruler grows?" — for LOCAL
   information the answer is NONE: any additive collision uses ≤ 4 new marks, so α₄ = C_R
   exactly and the local arity hierarchy terminates; scaled obstruction families reach
   α₃ ≥ t^{1−o(1)} against true capacity O(√N) with Ω(N) local-dual support. The forcing
   information must be a NONLOCAL aggregate of quartic (parallelogram-class) information — the
   already-named next object. The octet proof is the existence proof that a global certificate
   of this kind can be clean: separator = symmetry character, not a longer list of rows.
4. **Dualize surjections, not rows.** The embeddings are constructed by transposing the two
   contractions through the nondegenerate trace pairing; injectivity of the dual needs
   nondegeneracy ($3\neq 0$). Ruler analogue: certificates are pairings (rows × configurations)
   and their validity is characteristic-sensitive too — over floats the separator degenerates
   (the (10,54) mirrored-rows lesson, the colgen tolerance battles); exact integers are the
   char-0 discipline that keeps the pairing nondegenerate.
5. **The verification cultures already match.** Pinned builds, an axiom allowlist
   (propext / Classical.choice / Quot.sound — the same list our `Sidon.lean` greps for),
   83 exact rational replays, and hypothesis-minimality work (Q3 dropping `3 ≤ n`). A Lean
   formalization of the M4 certificate semantics (four row types + the clean/dirty β mechanism)
   would sit in the same style if the owner ever wants it; not started, offered only.

Owner credit lines to preserve: the moving-cut idea (nine-mark benchmark), Cycle 11's
which-configuration-supplies-the-missing-distance bookkeeping (188,078 configurations ruled
out), and the operator-first program of *Retained Geometry and Certified Gauge Cutoffs* —
the instinct dot named: keep the structure before reducing it to a number.
