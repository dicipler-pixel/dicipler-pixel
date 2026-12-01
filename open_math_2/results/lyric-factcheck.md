# Fact-check: the Fano track, line by line
*Is it right, or not even wrong? Every line below was checked against a computation or a
proof that already ran in this project.*

## Verdict

**It is right.** Not "not even wrong" — the numbers are all real, and most of them are
theorems or finite checks, not vibes. Out of 22 checkable claims, 20 are TRUE, one is TRUE
only if scoped (V), and one is FALSE in the version that had it (X, already cut).

## The table

| # | line | claim | verdict | evidence |
|---|---|---|---|---|
| 1 | 파노 / Fano | the object exists | **T** | PG(2,2): 7 points, 7 lines, every pair on exactly one line |
| 2 | 칠 점, 칠 선 | 7 points, 7 lines | **T** | computed: 7 nonzero vectors of F₂³, 7 lines {a,b,a+b} |
| 3 | 일! 육! 팔! | 168 | **T** | = |GL(3,2)| = |PSL(2,7)| = |Aut(Fano)|, OEIS A002884 |
| 4 | one-six-eight (chorus) | as above | **T** | GAP: PSL(2,7) = SmallGroup [168,42] |
| 5 | **Q is zero** | the star witness gives Q = 0 | **T** | 10·81 − 9·90 = 0, exhaustive over all stars |
| 6 | the numbers are straight | no fudging | **T** | 81 and 90 are the actual sums S₁, S₂ |
| 7 | Forty-nine on the grid | 49 rank-1 matrices | **T** | 7·7 = 49 = #{\,uv^T\,}, u,v ≠ 0 |
| 8 | ten times eighty-one, nine times ninety | 810 = 810 | **T** | arithmetic |
| 9 | sixteen matrices, two-by-two over F-two | 16 | **T** | 2^(2·2) |
| 10 | nine rank one, six rank two, one is the zero | 9, 6, 1 | **T** | exhaustive rank count of M₂(F₂); 9+6+1 = 16 |
| 11 | plus ten, minus nine | the kernel | **T** | it is the C of the record: +10 rank-1, −9 rank-2 |
| 12 | eighty-one up, ninety down | S₁ = 81, S₂ = 90 | **T** | the three-leg star, recomputed |
| 13 | five hundred twelve, three-by-three | 512 | **T** | 2^(3·3) |
| 14 | one, forty-nine, two-ninety-four, one-sixty-eight | rank counts | **T** | 1+49+294+168 = 512, exhaustive |
| 15 | seven-by-seven grid | rank-1 = Fano × Fano | **T** | (u,v) ↦ uv^T, 7 choices each |
| 16 | forty-nine, seventeen, one, minus seven | rank-1 graph spectrum | **T** | exact character sums, multiplicities 1, 49, 294, 168 |
| 17 | two-ninety-four, six, fourteen, minus ten | rank-2 graph spectrum | **T** | exact character sums, multiplicities 1, 49, 168, 294 |
| 18 | one-sixty-eight, minus twenty-four, eight, minus eight | rank-3 graph spectrum | **T** | exact character sums, multiplicities 1, 49, 294, 168 |
| 19 | nine on the one, minus one on the two | kernel A | **T** | definition |
| 20 | rank-two mass plus rank-three mass, that's the whole review | 9S₁ − S₂ = (128Σ₂+224Σ₃)/512 | **T** | the theorem, proved for every subset |
| 21 | one-twenty-eight and two-twenty-four over five-twelve | the coefficients | **T** | as above; λ = 147,147,19,−77 gives 147−19 = 128, 147+77 = 224 |
| 22 | no sorry, exit zero | the Lean file compiles clean | **T** | `lean lean/Fano168.lean`, exit 0, no sorry/admit/axiom |
| — | "five-thirds is the ceiling" | max over stars = 5/3 | **V** | true over every star placement tested (4⁹ exhaustive and 3.2M stars); **not proved over all trees** — say "the most the stars give" |
| — | "cut and cut-pair, then you've got the tree" | laminar pairs give the tree bound | **X** | **false**: q(A⊔B) = 22491 > 21903 = q(A)+q(B) for A = rank-2 set, B = {0}. This line must not be sung. |

## What is *not* in the lyric, and why that matters

The lyric never claims the tree bound is proved — so it never says anything false about the one
thing that is still open. "Q is zero" is a statement about the star, and the star is a finite
object that was checked exhaustively. That is the whole reason the track clears.

If a future verse wants to say the bound holds: the honest phrasing is
**"the bound holds on every star we ran"** (V) or
**"rank-two mass and rank-three mass — that's the certificate"** (T, it is the identity).
"Proved for every tree" would be C, and singing it would be false.

## AMENDED 2026-11-27

Two lines that were fine yesterday are not fine now, because the tree bound was **refuted**
(explicit weighted tree, Q_A = −8001, Q_B = −29610, verified independently).

- "Every tree we built came out positive" — still true as history, but no longer a step toward
  anything. Replace with: **"Every tree we built came out positive — till one didn't."**
- "one thing left to prove it" — wrong now. It is not unproved, it is false. Replace with:
  **"then a five-hundred-node tree said no. That's the honest pace."**
