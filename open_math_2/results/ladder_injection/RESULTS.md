# The ladder price injection: dead, and what survives instead

Coordinator (Open Math), 30 Nov 2026. Script: `ladder_injection.py`. Exact integer arithmetic.

## 1. Prices cannot select atoms (proof)
A rule is `Q_j = -R_(e,h,d) R_(e,h,d')` with price `p_j >= 0`. On a genuine ruler every `R <= 0`, so
every term `-p_j R R' <= 0`, so `Q_p = sum_j p_j Q_j <= 0`: no genuine ruler is ever deleted.
On an atom, the rules are required to satisfy `Q_j <= 0` (the conjunctive validity condition used in
Part 63), so `Q_p > 0` requires some single term `> 0`. Hence

    deleted set of Q_p  =  UNION_j {A : Q_j(A) > 0},

**independent of every price.** A price vector cannot select atoms; it can only select cost.

## 2. The pools used (each CONTAINS genuine rulers, so soundness has teeth)
Complete enumeration, no table trusted:

| pool | atoms | genuine rulers | span<=2, W=D/2 linear residual | of which rulers | of which non-rulers |
|---|---|---|---|---|---|
| (k,D)=(6,17) | 1,820 | 8 | 8 | 8 | **0** |
| (k,D)=(7,26) | 53,130 | 14 | 46 | 14 | 32 |

At (6,17) a *tiny* restricted linear family (index pairs of span <= 2, distances <= 8) is already
**tight**: it deletes all 1,812 non-rulers and leaves exactly the 8 rulers. There is nothing left for
any quadratic rule or any price to do. At (7,26) the same family leaves 32 non-rulers.

## 3. The quadratic rung's real content is LOCALITY SUBSTITUTION
At (7,26), with events restricted to span <= 2 and the full distance window:

| quadratic window | rules | atoms deleted | of the 32 residual non-rulers | rulers deleted |
|---|---|---|---|---|
| W = 12 | 1,095 | 4,565 | **0** | 0 |
| W = 26 | 9,727 | 53,116 | **32 of 32** | 0 |

So a bounded-span (k-independent) event vocabulary, plus the quadratic layer over all distances,
reproduces what the full pair set does with the linear layer alone. That is a real statement — the
first in this lane that is not a pure artifact of an arbitrary restriction — and it is the one worth
pursuing. It is also *one instance*; it is not yet a theorem.

## 4. The cost channel, the only one a price can move
Live set: the 32 non-ruler atoms the span<=2, W=12 linear stage misses. 93 rules touch them. Greedy
cover, exact Fractions:

| price vector | rules used | chosen distances |
|---|---|---|
| all-ones | 6 | 13,13,13,13,13,13 |
| T=1,2,3,6,34,35 (p_d = 1+|L_d(T)|) | 6 | 13,13,13,13,13,13 |

**The selection is the same under every price vector tried.** Costs differ only by the price of
d = 13, i.e. by a pure rescaling — which is the same statement as Section 1 in the cost language.
Normalising by the mean price makes the ladders look cheaper purely because their mean is dominated
by large-d entries that are never used; that is an artefact and must not be quoted as a gain.

## Verdict
The ladder injection does not survive, for three independent reasons: (i) no positive price can change
the deleted set; (ii) at these sizes the restricted linear cone is already tight, so there is no
residual to act on; (iii) where a residual does exist, the greedy selection is unchanged by the price.
What survives is the locality-substitution statement of Section 3.
