# Atlas notes (m15). Source read: attachments/so-i-do-a-60bb/operator_first_atlas_continuous_v5-2.html

## Extraction check (before trusting results/atlas_web.json)
`const D=` at char/byte offset 3057037 (same on both byte and char count; file is 3,182,434 chars).
Extracted with json.JSONDecoder().raw_decode(html.unescape(tail)); saved to results/atlas_web_verified.json.
Compare with results/atlas_web.json: nodes 211 vs 211, links 638 vs 638, stats identical
{T 153, V 34, D 6, C 10, H 8, internal 37, crossing 174, joins 53}, and node-by-node + link-by-link JSON equality: 0 differences.
=> reference extraction verified. Link kinds: builds on 190, pairs with 146, feeds 109, same form as 97, contrasts 50, extends 19, sharpens 18, cites 7 (+2 singletons). No isolated node.

## Reading
All 211 hero lines read (dumped in full). Card bodies: 211 <section class="card"> extracted to results/atlas_cards.txt
(211 sections, 498,047 chars of text; mean 2360, min 1680, max 9246). Each card carries route, grade, hero, formula,
why-it-holds, witness, and "Links"/"Linked from".

## Keyword census over the full 498 KB of card text (case-insensitive, substring)
ZERO hits: sidon, golomb, "difference set", "constant-weight", delsarte, "association scheme", laminar, copositive,
matroid, design, subgroup, F2, "tree metric", "packing number" as a phrase, coder/cyclic-code.
False positives checked by reading context: "singer" = Atiyah-Patodi-Singer (B93, B163); "finite field" = finite field
energy of a Dirac zero mode (B164) and field amplitude (B189); "modular" = quantum modularity (B49), modular evaluation
(B106), unimodular (B150, B194), modulus of a local factor (B196); "cyclic" = cyclic (transient) behaviour (B167).
Hits that are real: packing 4 cards (B16,B18,B76,B77); dictionary 5 (B16,B18,B61,B76,B77); permutation 10
(B16,B37,B94,B95,B116,B117,B146,B147,B178,B185); coboundary / complete complex 4 (B94,B95,B146,B147);
thickness 5, biplanar 3 (B16,B115,B138); vertex 9 (B67,B137,B138,B146,B183,B184,B187,B192,B194).

## Verdict: the Atlas contains no Sidon / difference-set / Golomb-ruler / coding-theory bridge
Two-way link hunt from the 25 closest cards: ring-1 = 51 nodes, all spectral/geometric; not one card anywhere in the
web states a combinatorial packing or difference-count result. So there is no Atlas bridge a Sidon construction can be
*derived* from. What can be tied are four analogies, stated explicitly as analogies:
- B77 (L4>L6, C) "The dictionary's extremal limit is a packing number": with the threshold fixed (sin^2 theta >= 3/4,
  i.e. pairwise |<u,v>| <= 1/2) the census becomes an extremal packing number (kissing numbers); the card's own content
  is that "threshold statements are safe; extremal ones sit on a moving floor". This is exactly our situation: the
  threshold bound B(v) (k(k-1) <= v-1) is closed-form and safe; C(v) is an extremal packing number and is a record.
  A Sidon set S in Z_v is literally a packing: the v cyclic translates of S pairwise meet in at most one point, so C(v)
  is a packing number in B77's sense, and delta(v) = B(v) - C(v) <= 2 says the packing number stays within 2 of the
  threshold bound.
- B16 (L1>L4, T) "A direction costs one channel" + B18 (L4>L6, T) "A capped capacity forces full dimension": counting
  distinguishable directions at a threshold; the budget argument. Analogy only: the "budget" here is the v-1 nonzero
  residues against the k(k-1) ordered differences.
- B37 (L4>L7, T) "A finite count makes it finite" + B132 (L0>L1, T) probe-certificate dichotomy + B104/B126: the
  finite-certificate pattern (a finite set of readings either certifies the target or leaves an invisible perturbation).
  This is the honest formal analogue of "an explicit 16-mark witness + 240 directed differences certifies C(v) >= 16".
- B138 (L4>L4, T) "Join edges force thickness three": a genuine counting obstruction (triangle-free subgraph of a
  biplanar graph has <= 4N-8 edges, C_n[K_r] overflows it). Counting-obstruction *style* only; nothing about Z_v.
No card mentions a finite field, a subgroup, Singer, Bose, Golomb, or a difference set.
