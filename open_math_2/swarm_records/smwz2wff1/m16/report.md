Read all 211 Atlas cards (bodies parsed; D blob at byte 3057037 re-extracted, nodes/links/stats equal to results/atlas_web.json). The Atlas has zero Sidon/Golomb/difference-set content — its two "Singer" hits are Atiyah–Patodi–Singer — so bridges give templates only. Applicable on content: B138 (edge-budget proof = the parity obstruction's mechanism), B104 (sharp finite certificate = the 240-difference check), B132 (witness-or-obstruction dichotomy), B77 (threshold B(v) vs extremal C(v)), B198 (arithmetic non-balance), B95/B147 (difference censuses). No previous-pass map exists in the repo, so these are named on substance. Map: atlas_map.md, 211 rows.

PROOF: an integer Golomb ruler in [0,L] with positive differences P is a (v,k)-MGR for every L<v with v not in P+P; Gordon's Lemma 11 is the case v>=2L+1. G(16)=177, so the ruler bound reaches only v>=355: the band needs exactly this finer test (m6's condition, proved).

Certificates (240/272/306 directed differences, zero collisions): C(255)>=16, C(273)>=17, C(307)>=18, hence delta=0 at 255, 273, 307 — two exact values beyond the known 307. Also C(308)>=15, C(319)>=15.

NEGATIVE: parity allows e in [4,12] of 17 splits and every mod-m budget (m|v, m<=13) is slack at all nine moduli; no structural obstruction exists.

Commands: python3 verify.py 255 16 0 1 3 7 15 26 31 53 63 98 107 127 140 176 197 215 -> "directed differences: 240 (need 240), collisions: 0 PASS". lean Sidon.lean -> exit 0, sorry-free (k(k-1)<=v-1, the three certificates, B=18 on 307..342).

Dead ends: Bose–Chowla 16-mark set of Z_255 under all 32640 affine images -> 0 admissible images for any of the nine; puncturing the perfect 18-mark set of Z_307 -> ~93 expected collisions; doubling/CRT fail counting; lifting gives nothing.

GAP: no 16-mark witness, no nonexistence proof for any of the nine. SA/tabu/min-conflicts stall at cost 3-8; 15 marks easy. A timeout is not a negative.
