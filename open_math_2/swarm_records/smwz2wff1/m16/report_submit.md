Read all 211 Atlas cards (D blob at byte 3057037 re-extracted, matches results/atlas_web.json). Zero Sidon/Golomb/difference-set content (both "Singer" hits are Atiyah-Patodi-Singer): bridges give templates only. Applicable on content: B138 (edge-budget proof = parity obstruction's mechanism), B104 (sharp finite certificate = the 240-difference check), B132 (witness-or-obstruction), B77 (threshold B(v) vs extremal C(v)). No prior-pass map in-repo. Map: atlas_map.md.

PROOF: an integer Golomb ruler in [0,L] with positive differences P is a (v,k)-MGR for every L<v with v not in P+P; Gordon's Lemma 11 is the case v>=2L+1. G(16)=177, so that bound reaches only v>=355; the band needs this finer test (proved).

Certificates (240/272/306 differences, 0 collisions): C(255)>=16, C(273)>=17, C(307)>=18, so delta=0 at 255, 273, 307. Also C(308)>=15, C(319)>=15.

NEGATIVE: parity allows e in [4,12] of 17 splits and every mod-m budget (m|v, m<=13) is slack at all nine moduli: no structural obstruction exists.

Commands: python3 verify.py ... -> "directed differences: 240 (need 240), collisions: 0 PASS"; lean Sidon.lean -> exit 0, sorry-free (k(k-1)<=v-1, certificates, B=18 band).

Dead ends: 32640 affine images of the Bose-Chowla 16-mark set of Z_255 -> 0 admissible among the nine; puncturing the 18-mark perfect set of Z_307 -> ~93 expected collisions; doubling/CRT fail counting.

GAP: no 16-mark witness, no nonexistence proof for any of the nine. SA/tabu stall at cost 3-8; 15 marks easy. A timeout is not a negative.
