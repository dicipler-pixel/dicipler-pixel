# Divisibility rigidity: no congruence-compatible graph construction reaches 16 marks in Z_308

STATUS: PROOF (elementary, self-contained). Numerically double-checked (see `rigidity_check.txt`).

## Setting

308 = m·p with gcd(m,p) = 1, so Z_308 ≅ Z_m × Z_p (CRT). The three frames are
(m,p) = (44,7), (28,11), (77,4).

A **graph** in such a frame is S = {(x, f(x)) : x ∈ A} with A ⊆ Z_m, f : Z_m → Z_p.
Call f **p-congruence-compatible** if

  (∗)  p | (x − x′)  ⟹  f(x) ≡ f(x′) (mod p).

Every integer polynomial (in particular f(x) = ax² + bx + c mod p, the "parabola
graph" family) satisfies (∗), because p | (x−x′) implies p | (x^k − x′^k).

## Theorem

Let S = {(x,f(x)) : x ∈ A} ⊆ Z_m × Z_p with |A| = k and f satisfying (∗).
If S is a Sidon set in Z_308 (all k(k−1) ordered differences distinct and nonzero),
then

  C_p(k) := min { Σ_{r∈Z_p} C(m_r,2) : m_r ≥ 0, Σ_r m_r = k,
                   m_r ≤ #{x ∈ Z_m : x ≡ r mod p} }  ≤  N_p(m),

where N_p(m) = #{ classes {t,−t} of Z_m ∖ {0} with p | t }.

### Proof

Let x, x′ ∈ A with x ≠ x′ and x ≡ x′ (mod p). Put t = x − x′ ∈ Z_m. Since
gcd(m,p) = 1, "p | t" is well defined on Z_m (replacing t by t − jm changes
t mod p by −jm ≡ 0 iff p | j). By (∗), f(x) − f(x′) ≡ 0 (mod p), so in
Z_m × Z_p the difference of the two graph points is (t, 0) and its class is
({t,−t}, {0}). This class is *determined by the Z_m-class {t,−t} alone*.

All such classes lie among the N_p(m) classes of Z_m that contain an element
divisible by p. Distinct pairs of graph points must occupy distinct classes
(Sidon), hence

  #{pairs x,x′ ∈ A with x ≡ x′ mod p} = Σ_r C(m_r,2) ≤ N_p(m),

where m_r = #{x ∈ A : x ≡ r mod p} and Σ m_r = k. Since this holds for every
choice of A, it holds for the minimum C_p(k). ∎

## Numbers for 308

| frame (m,p) | N_p(m) | C_p(16) | verdict at k=16 | max k allowed |
|---|---|---|---|---|
| (44,7)  | 6  | 11 | IMPOSSIBLE | 13 |
| (28,11) | 2  |  5 | IMPOSSIBLE | 13 |
| (77,4)  | 19 | 24 | IMPOSSIBLE | 14 |

So **no congruence-compatible graph in any CRT frame of Z_308 has 16 marks**
(the caps are 13, 13, 14), in particular no polynomial-graph family and
specifically not the parabola family f(x) = ax²+bx mod 7 in Z_44 × Z_7.

Concretely in the (44,7) frame: any 16-subset A of Z_44 has at least
11 pairs with x ≡ x′ (mod 7) — the minimum of Σ C(m_r,2) over 7 classes —
while only 6 classes {t,−t} of Z_44 are available for p-divisible differences
(t ∈ {7,14,21,28,35,42}), giving classes {2,7,9,14,16,21}. Pigeonhole: two of
those ≥ 11 pairs collide, so the set is not Sidon. Random 16-subsets give
12, 15, 18 such pairs — always far above 6.

## Consequence

Any 16-mark Sidon set in Z_308 is necessarily *non-algebraic*: it is not the
graph of any congruence-compatible function in any CRT frame. This also explains
why the classical Sidon/MGR constructions (Bose–Chowla (q²−1,q), Ruzsa
(p²−p,p−1), Singer (q²+q+1,q+1)) are structurally unavailable at 308:
308 is not of the form q²−1, p²−p or q²+q+1 (16²−1 = 255, 17²−17 = 272,
17²−17+1 = 307), and in Z_308 the prime factors 7 and 11 are the *value* groups
of the CRT frames, not the domain, which is exactly the configuration (∗)
excludes for the parabola/Bose-type graph.
