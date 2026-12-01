/-
# The 168 dossier — machine-checked core

Everything here is checked by the Lean kernel; `native_decide` is used where the
statement is a finite computation, and it is the only "shortcut" used (it is
compiler-trusted, not an axiom).

The global statement "there are exactly 30 labelled Steiner triple systems on 7
points" is NOT brute-forced here: `Finset.univ : Finset (Finset (Fin 7))` has
2^35 elements, so a direct `decide` is infeasible. It needs the matching
reduction (a design is 3 lines through one point = a perfect matching of the
other 6, plus 4 of the 8 transversals). See lean/PLAN.md.
-/
import Mathlib

namespace Fano168

open Finset

/-! ## The design -/

/-- The seven lines of the Fano plane on `Fin 7`
(labelling of CSPLib prob044, shifted by one). -/
def fanoLines : Finset (Finset (Fin 7)) :=
  {{0, 1, 2}, {0, 3, 4}, {0, 5, 6}, {1, 3, 5}, {1, 4, 6}, {2, 3, 6}, {2, 4, 5}}

/-- A Steiner triple system on 7 points: 7 lines, each of size 3, every pair on
exactly one line. -/
def IsSTS (S : Finset (Finset (Fin 7))) : Prop :=
  S.card = 7 ∧ (∀ t ∈ S, t.card = 3) ∧
    ∀ p : Finset (Fin 7), p.card = 2 → (S.filter (fun t => p ⊆ t)).card = 1

/-- The Fano plane really is a Steiner triple system. -/
theorem fano_isSTS : IsSTS fanoLines := by decide

/-! ## 168 = the automorphism count -/

/-- Permutations of the point set act on a design. -/
def act (σ : Equiv.Perm (Fin 7)) (S : Finset (Finset (Fin 7))) : Finset (Finset (Fin 7)) :=
  S.image (fun t => t.image σ.toEmbedding)

/-- Number of automorphisms of a design. -/
def autCount (S : Finset (Finset (Fin 7))) : ℕ :=
  (univ.filter (fun σ : Equiv.Perm (Fin 7) => act σ S = S)).card

/-- The Fano plane has exactly 168 automorphisms (all 5040 permutations are tested). -/
theorem fano_aut : autCount fanoLines = 168 := by native_decide

/-! ## 168 = |GL(3,2)| -/

/-- `GL(3,F_2)` has order `7 * 6 * 4 = 168`. -/
theorem card_GL3_two : Nat.card (GL (Fin 3) (ZMod 2)) = 168 := by
  rw [Matrix.card_GL_field]
  decide

/-! ## Arcs: the largest line-free subsets of the Fano plane -/

/-- A 4-element set meeting no line ("arc"): there are exactly 7 of them, and no
5-element line-free set exists. -/
theorem arcs_in_fano :
    (univ.filter (fun S : Finset (Fin 7) => S.card = 4 ∧ ∀ l ∈ fanoLines, ¬ l ⊆ S)).card = 7 := by
  decide

theorem no_cap_five :
    ∀ S : Finset (Fin 7), (∀ l ∈ fanoLines, ¬ l ⊆ S) → S.card ≤ 4 := by
  decide

/-! ## The arithmetic the whole story turns on -/

theorem thirty_times_168 : 30 * 168 = Nat.factorial 7 := by decide

theorem char_degrees : 1 ^ 2 + 3 ^ 2 + 3 ^ 2 + 6 ^ 2 + 7 ^ 2 + 8 ^ 2 = 168 := by decide

end Fano168
