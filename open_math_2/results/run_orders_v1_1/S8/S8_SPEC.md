# S8_SPEC.md — the crowding-ledger pilot, frozen before any run (29 Nov, Open Math staging)

Credit: the gap-conditioned ("where the marks sit") rows, the moving-cut idea, the Face Lab,
One Tree, One Ball and the Sidon Reciprocal Atlas are Jeromie Beasley's. Source order:
OPEN_MATH_BIG_ORDERS_2026-11-29.md (S8). This spec freezes the expression BEFORE the runs;
changes after seeing results are labelled post-hoc. This file's SHA-256 is its freeze stamp
(S8_SPEC.sha256).

## Frozen expression
For a valid normalized ruler A of k marks, diameter D (marks 0=a_0<...<a_{k-1}=D, all
C(k,2) distances distinct — verified at staging):
- PRIMARY radius R = max(1, floor(D/k)); SECONDARY radius R2 = max(1, floor(D/(2k))).
- For each mark a: L(a) = #{i<a : a−a_i ≤ R} (short distances ENDING at a);
  Rt(a) = #{j>a : a_j−a ≤ R} (short distances STARTING at a). Code names the radius `rad`
  and the right-count `rt` — never the same identifier.
- Signed imbalance I(a) = Rt(a) − L(a). On reflection: crowding buckets are invariant, the
  imbalance sign flips (checked, not assumed).
- Crowding bucket of a: count c(a)=L(a)+Rt(a) → {"0-1", "2", ">=3"}; imbalance class
  {neg, zero, pos}.
- JOINT SHUFFLE CONTROL: within a ruler, permute the labels (L,Rt) across marks of the same
  boundary class, jointly (pairs moved together), 40 shuffles, seed FIXED AT STAGING = 8301,
  logged bin sizes before any scoring. Counts of (crowding bucket × imbalance class) cells
  reported including EMPTY cells.

## Frozen seed statements to verify (these are baselines, not claimed new literature)
1. UNION BUDGET: if U=A∩[a−R,a+R] and V=A∩[b−R,b+R] are disjoint and ordered (all of U left
   of all of V), all |U||V| cross separations are distinct (Golomb) and lie in
   I=[minV−maxU, maxV−minU], so |U||V| ≤ |I| ≤ 4R+1. For any collection of cross-block pairs
   using PAIRWISE DISJOINT ORDERED blocks: Σ|U_p||U_q| over the chosen block pairs ≤
   |⋃ I_pq|. Each unordered mark pair counted at most once.
2. INCIDENT BUDGET: Σ_a Rt(a) = Σ_a L(a) = #{distinct short distances ≤ R} ≤ R
   (each short positive distance belongs to exactly one mark pair).
Both are PROOF-grade for valid rulers; the pilot verifies them by exact enumeration on every
staged ruler at both radii and by re-deriving the proofs.

## Declared input set (S8_inputs.json — every ruler verified at staging)
9 team-table optima k=8..13 (D=34,44,55,72,85,106) + verified Singer cuts q=2,3,5
(k=3,4,6; D=6,12,30). Tabulated Singer q≥7 and ALL candidate Bose cuts FAILED exact
verification at staging and were DROPPED (not patched); GF constructions are a declared
amendment. The lead's 61-ruler archive is not staged here — the lead's 58,171-case check is
answered by the same statements verified on THIS declared set, not by matching case counts.

## Breaker attacks (declared, on purpose)
Try to break naive extensions of the union budget: (a) OVERLAPPING neighborhoods;
(b) REVERSED orientation (V left of U); (c) PADDING (blocks padded with marks outside the
radius); (d) MODULAR sets with wraps converted to ordinary rulers (Singer cuts read mod v,
wrapped copies). Every false rule returns a normalized witness + the exact violated row.
The two seed statements themselves are attacked too: any violation on a valid ruler is a
counterexample to report, never to hide.

## Stop/go (frozen)
Retain a bound-facing claim only if it yields an explicit all-k inequality tighter on a
defined feasible regime than the incident and cross-block union budgets, or a certified
obstruction explaining why these labels cannot yield that gain. Held-out association only →
mark DIAGNOSTIC and stop escalating compute.

## Post
S8_spec (this file), S8_pairs (per-ruler/per-radius ledger + budget checks), 
S8_certificate_or_counterexample, exact replay, and a NAMED SECOND CHECK (builder and breaker
cross-review each other; the coordinator re-verifies independently).
