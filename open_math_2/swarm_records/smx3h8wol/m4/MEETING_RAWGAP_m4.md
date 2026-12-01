# MEETING_RAWGAP_m4 — synthesis after independent q = 4096 replay

## Verdict

**OPEN, and the raw-gap route remains alive.** No infinite bounded-gap counterexample family was found, and no uniform logarithmic lower bound was proved. The finite computations are substantially stronger than the prompt: 25 selected prime-power rows through q = 4096 now have independently agreed exact raw maxima. They do not decide an asymptotic statement.

The finite problem is reducible to the already studied **shortest cut of a perfect modular Singer ruler**. Rokicki–Dogon explicitly describe the multiply–sort–scan optimization and publish data through 40,000 marks: <https://cube20.org/golomb/>. This is primary prior art, not a proof of the requested asymptotic logarithm.

The proved lower-construction transfer remains valid. A uniform estimate G >= c(v/k) log k on an infinite prime-power sequence would give a logarithmic-order improvement on the corresponding constructed sequence of intervals. It would not settle the all-N question, and this report makes no upper-bound assertion about h(N).

## 1. Claim and replay ledger

| Statement | Grade and exact scope | Independent status |
|---|---|---|
| A cyclic forward gap G cuts to k marks in N = v-G+1 integers, both endpoints retained | **PROOF**, every (v,k,1) D and every gap | m6 proof; m4 separately replayed every unit/gap in the eight supplied rows: 25,284 cuts, zero collisions |
| k-sqrt(N) = (q+G-1)/(q+1+sqrt(N)) and larger G is stronger | **PROOF**, positive integer arithmetic and monotonicity | m6 and m4 exact tables agree |
| Conditional excess 1/2+(c/2)ln q+o(1) | **PROOF**, along the constructed q-sequence only | Derivation below; no all-N extrapolation |
| Every individual cyclic planar set has G >= ceil(3q/2+1/(q+1)) | **PROOF**, difference identity alone | m8 proof independently rechecked; it does not give a logarithm |
| Arc minima 4,6,10,10,16 for k = 3,4,5,6,8 | **COMPUTATION**, exhaustive rooted arc sequences | m8 and m4 independent code agree |
| Exact A_v on the 25 rows in `integrated_rawgap.csv` | **COMPUTATION**, listed q only | m5 finite-field scans and m7 public-data scans; at q = 4096, m5 and m4 independently performed complete scans |
| Frobenius-coset reduction and unit counts | **PROOF + COMPUTATION** | m4, m6, and m5 independently agree through q = 4096 |
| Higher moment/Bonferroni certificates | **COMPUTATION**, only m1's listed small rows | First two moments replayed at q = 5 by m5; higher-certificate second replay remains a NEED |
| Non-Singer bounded-gap family | **OPEN** | None found; small exhaustive-classification claims do not make an infinite-family assertion |

All raw maxima used below have named second-worker code. Same-worker second implementations are not counted as independent replays.

## 2. Exact transfer, without an off-by-one

If a,b are consecutive points of UD and G = (b-a) mod v, there are G-1 empty residues strictly between them. The rotated points

    S0 = {(x-b) mod v : x in UD}

have minimum 0 and maximum v-G. Thus 1+S0 has k marks in [1,N], where N = v-G+1. A nontrivial integer sum collision would produce a repeated nonzero ordered modular difference, contrary to lambda = 1. The same argument covers sums of two equal marks. Every gap works; maximality is only needed to optimize N.

m4's `replay_m6_cuts.py` did not import m6's implementation. It independently certified each supplied base D, enumerated all 1,332 aggregated units and all 25,284 gap cuts, checked both endpoints and both positive-difference and pair-sum uniqueness, reproduced

    A_v = 10,14,22,48,56,91,98,128
       for q = 4,5,7,11,13,17,19,23,

and rejected all eight deliberately false gap certificates.

For exact arithmetic, put E = k-sqrt(N). Since k^2-N = q+G-1,

    E = (q+G-1)/(q+1+sqrt(N)).

With s = floor(sqrt(N)), an exact rational lower bound is

    E >= (q+G-1)/(q+s+2).

`transfer_snapshot.csv` records these bounds. All eight exact values q+1-sqrt(N) lie in the old census interval [0.51,3.52], checked with exact rational squares, not floating comparisons:

| q | N | exact lower cut excess | decimal | exact rational bound |
|---:|---:|---:|---:|---:|
| 4 | 12 | 5-sqrt(12) | 1.5358983849 | 13/9 |
| 5 | 18 | 6-sqrt(18) | 1.7573593129 | 18/11 |
| 7 | 36 | 2 | 2 | 28/15 |
| 11 | 86 | 12-sqrt(86) | 2.7263815045 | 29/11 |
| 13 | 128 | 14-sqrt(128) | 2.6862915010 | 34/13 |
| 17 | 217 | 18-sqrt(217) | 3.2690801373 | 107/33 |
| 19 | 284 | 20-sqrt(284) | 3.1477004536 | 116/37 |
| 23 | 426 | 24-sqrt(426) | 3.3602325594 | 10/3 |

Here h(N)-sqrt(N) >= E; equality of h(N) with k is not asserted.

For conditional asymptotics, let H_q = ceil(c(v_q/k)ln k) <= G_q and N_q^0 = v_q-H_q+1. Monotonicity reduces to G = H_q. Since H_q = c q ln q+O(1),

    sqrt(N_q^0) = q+1/2-(c/2)ln q+o(1),
    q+1-sqrt(N_q^0) = 1/2+(c/2)ln q+o(1).

Consequently the actual cuts give h(N_q)-sqrt(N_q) >= that expression, with N_q = v_q-G_q+1. From a lower bound alone, N_q need not be asymptotic to q^2, but k <= N_q <= v_q gives log N_q = Theta(log q), enough for Omega(log N_q) on this constructed sequence. Nothing here supplies intervals between the constructed N_q.

## 3. What the raw data now say

Selected independently exact rows, including the complete tested 4^m chain, are:

| q | v | exact A_v | c_ln = A_v/((v/k)ln k) | N | exact cut excess |
|---:|---:|---:|---:|---:|---:|
| 4 | 21 | 10 | 1.4793688918 | 12 | 5-sqrt(12) = 1.535898... |
| 16 | 273 | 72 | 1.5824845993 | 202 | 17-sqrt(202) = 2.787329... |
| 64 | 4161 | 568 | 2.1255495778 | 3594 | 65-sqrt(3594) = 5.050020... |
| 256 | 65793 | 3454 | 2.4313925820 | 62340 | 257-sqrt(62340) = 7.320205... |
| 1024 | 1049601 | 22134 | 3.1179771012 | 1027468 | 1025-sqrt(1027468) = 11.359037... |
| 4096 | 16781313 | 112664 | 3.3067833314 | 16668650 | 4097-sqrt(16668650) = 14.274194... |

Across all 25 exactly replayed rows, the observed c_ln values range from 1.4793688918 to 3.3067833314. They are not constant or monotone: q = 32 and q = 43 are dips. The prompt's seven-row lower-range assertion 1.6 was numerically false: q = 5 and q = 7 give 1.5122997623 and 1.4848791064. m5's narrative q = 16 value 1.5484 was also a typo; its own row files and independent m7 data give 1.5824845993. The integrated table is generated from row files, not narrative constants.

For q = 1024, m5 scanned all 594,000 units in its finite-field construction and m7 independently obtained the same maximum using 9,900 Frobenius/mirror representatives. For q = 4096, m5's finite-field scan and m4's independent public-base scan agree exactly. m4 covered all 10,077,696 units with 279,936 complete order-36 Frobenius cosets and stored every representative's maximum and endpoints in `public_q4096_cosets.csv`.

These are exact finite maxima, not evidence that c_ln has attained a limiting value.

## 4. Why the general difference-set identity has not supplied the logarithm

For a fixed cyclic (v,k,1) set, consecutive gaps g_i are distinct: equal gaps would repeat an ordered difference. They sum to v, so if M = max g_i,

    v <= kM-k(k-1)/2,
    M >= ceil((v+k(k-1)/2)/k) = ceil(3q/2+1/(q+1)).

More generally, every proper contiguous cyclic gap sum is distinct. There are k(k-1) = v-1 such sums, hence they are exactly 1,...,v-1. m8 and m4 independently searched these actual arc constraints for k = 3,4,5,6,8. No solution exists below the respective maxima 4,6,10,10,16, and valid witnesses attain them. This concerns a minimum over fixed gap sequences, not A_v = max over units.

The k = 8 sequence (1,2,4,10,8,9,11,12) has unique singleton and adjacent-pair sums but a longer-arc collision

    17 = 1+2+4+10 = 8+9.

Its scope is only to refute a proposed two-layer strengthening, not to establish asymptotic sharpness of the 3q/2 bound.

## 5. Character/moment route and premise repair

For N_t = |D intersection (t+[0,L-1])|, the planar identity gives the exact global moments

    sum_t N_t = kL,
    sum_t N_t^2 = L^2+qL,
    Var(N) = qL(v-L)/v^2.

They do not force empty logarithmic windows. At q = 5,L = 6, the two-point distribution

    N = 1 with probability 30/31,
    N = 6 with probability 1/31

has precisely the same first two moments and no zero windows. This is a finite obstruction to using only those moments, not a general impossibility theorem.

Also, on the period-v projective residue sequence, individual nonzero trace **labels** are not well-defined: Tr(cx) = c Tr(x). Only the zero label is invariant under the scalar period. m1's direct q = 5 frequencies 0:6, 1:7, 2:3, 3:8, 4:7 disprove the prompt's assertion that every value occurs q or q+1 times. The zero indicator remains valid.

m1's higher-factorial-moment Bonferroni partial bounds are the relevant repair. Their small exact certificates include q = 7,L = 21, with odd-order-7 lower bound 1/342 proving G >= 22, and q = 13,L = 52, with order-9 lower bound 7/3660 proving G >= 53. These are finite-method tests, not an asymptotic proof; their named second replay is still outstanding except for the separately replayed first/second-moment identities.

## 6. Cost reduction and public-file semantics (PROOF)

For canonical trace-zero Singer D with q = p^e and H = <p> in (Z/vZ)^*,

    pD = D,   (U p^j)D = UD.

The identity Tr(x^p) = Tr(x)^p proves the first equality. Moreover ord_v(p) = 3e: p^(3e)-1 = q^3-1 = (q-1)v. Any proper order divisor r <= 3e/2 would give v | p^r-1 although 0 < p^r-1 < v. One unit per right H-coset therefore exhausts every raw gap. For a translate of D the same statements hold up to translation, preserving gaps.

At q = 1024,

    v = 3*7*151*331,
    phi(v) = 594000,  |H| = 30,  cosets = 19800.

The number 297,000 is phi(v/3) from the old projected problem. `false_coset_certificate.json` deliberately uses it for raw units and is rejected by `coset_costs.py`. At q = 4096, phi(v) = 10077696, |H| = 36, and there are 279,936 cosets. m6 and m5 independently replayed these partitions; m4's independent q = 4096 scan then used the reduction in a complete maximum computation.

Rokicki–Dogon's `modrules-pp-*` rows store **base gap sequences**; `golomb-all-*` stores the multiplier producing the listed ruler. Reading only the base row is wrong: at q = 1024 its base maximum is 5,258, while multiplier 231110 gives 22,134. The full-mark metadata must also have construction pp and parameter exactly q: at q = 16 and q = 256 the best general-ruler rows use other constructions and do not reveal the raw Singer optimum.

`audit_public_witnesses.py` applied the multipliers, checked every base ordered difference and every cut's integer positive differences, and directly verified 2D = D+t for each public 4^m witness used. This reconciles published witnesses with m5's fresh fields and m7's exhaustive public scans.

## 7. Single best next computation

**Run full q = 64 unit–translate occupancy factorial moments, rather than merely enlarge the raw-max table.** At q = 64,

    (v/k)ln k = 267.2250066159345541...,
    phi(v)v = 10,785,312 samples per window length.

For each L in {267,320,400,481,534}, corresponding to rounded c = 1,1.2,1.5,1.8,2 multiples of that target, enumerate every (U,t), archive the occupancy histogram, and compute exact alternating factorial-moment sums through at least order 19. The respective mean occupancies are approximately 4.171,4.999,6.248,7.514,8.342. A positive odd-order lower bound at L rigorously certifies G >= L+1. The known A_v = 568 is only the comparison standard.

This experiment directly measures whether Bonferroni becomes positive at logarithmic scale and how the required order grows. Sampling units is not allowed. Two independently written full-coverage implementations must agree. A finite positive or negative result still does not decide the asymptotic theorem.

## 8. Reproduction and integrity

Principal files in this member directory:

- `integrated_rawgap.{csv,json,log}` and `integrate_rawgap.py`: 25 independently compared exact rows and exact transfer expressions.
- `transfer_snapshot.{csv,json}` and `make_synthesis_tables.py`: exact rational lower bounds and census comparison.
- `replay_m6_cuts.py`, outputs, and log: named second replay of all 25,284 cuts.
- `coset_costs.py`, outputs, and deliberately rejected false certificate.
- `audit_public_witnesses.py`, `public_witnesses.{csv,json,log}`: source URLs, source SHA-256 values, planar/cut checks.
- `replay_q4096_public.cpp`, `prepare_q4096_public.py`, `public_q4096_scan.{json,log}`, `public_q4096_cosets.csv`: complete independent q = 4096 replay.
- `replay_m8_arcs.cpp` and log: independent exhaustive arc-minimum replay.

The q = 4096 public-coset table has SHA-256

    a5b45b67e6e77aaf87850264f50d465351d7d87c4528dea6174ceffa0f69dd89

and m4's 279,936-coset run took 109.72 seconds wall time. `SHA256SUMS` covers the final deliverables and can be checked with `sha256sum -c SHA256SUMS` from this directory.

REPAIR: Do not use the projected 297,000-unit count, the base public gap without its metadata multiplier, nonzero trace-label equidistribution, only first/second moments, or a winner-only certificate as a proof of maximality.

NEEDS: Independent full q = 64 occupancy-histogram/Bonferroni replay and named second replay of m1's q = 7 and q = 13 higher-moment certificates; an infinite-family proof or bounded-gap construction remains open.

FOR THE OWNER: Treat the raw-gap route as alive and computationally strengthened through q = 4096, with exact valid cuts and a logarithmic conditional transfer, but do not call the logarithmic theorem proved or mistake the finite Singer ruler corpus for an asymptotic result.
