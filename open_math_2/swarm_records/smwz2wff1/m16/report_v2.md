Read all 211 Atlas cards (D blob at byte 3057037 re-extracted, matches results/atlas_web.json). No Sidon/Golomb/difference-set content (both "Singer" hits are Atiyah-Patodi-Singer); bridges give templates only. Applicable on content: B138 (edge-budget proof = parity obstruction's mechanism), B104 (sharp finite certificate = the 240-difference check), B132 (witness-or-obstruction), B77 (threshold B(v) vs extremal C(v)). No prior-pass map in-repo; map: atlas_map.md.

PROOF: an integer Golomb ruler in [0,L], positive differences P, is a (v,k)-MGR for every L<v with v not in P+P; Gordon's Lemma 11 is the case v>=2L+1. G(16)=177, so that bound reaches only v>=355; the band needs this finer test.

Certificates (240/272/306 differences, 0 collisions, verify.py): C(255)>=16, C(273)>=17, C(307)>=18, so delta=0 at 255, 273, 307. Also C(308)>=15, C(319)>=15.

OBSTRUCTION EVIDENCE (not proof): the optimal 16-mark ruler (L=177) has 4-7 mirror collisions at each band modulus; 145M-move SA/repair runs per modulus stall at best cost 4-10 (v=319 best 6, v=315 best 4). Parity allows e in [4,12] of 17 splits and every mod-m budget is slack, so no structural obstruction exists. This is consistent with C(v)=15 (delta=3) at those moduli, i.e. with the target statement being false, but I have no nonexistence proof.

Commands: python3 verify.py 255 16 ... -> "directed differences: 240 (need 240), collisions: 0 PASS"; lean Sidon.lean -> exit 0, sorry-free.

Dead ends: 32640 affine images of the Bose-Chowla 16-mark set of Z_255 -> 0 admissible at any of the nine.

GAP: no 16-mark witness and no nonexistence proof for any of the nine; exhaustive canonicity DFS not runnable at load 25. A timeout is not a negative.
