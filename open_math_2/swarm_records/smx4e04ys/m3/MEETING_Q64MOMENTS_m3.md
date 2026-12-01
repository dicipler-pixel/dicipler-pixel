# The q=64 moment experiment — synthesis (m3)

## Verdict

**COMPUTATION (exact scope: the trace-zero Singer sets at q=16,32,64):** a finite raw-window moment order reaches the logarithmic window length at every tested q. The first positive odd Bonferroni orders at L=r(q)=ceil((v/k) log k) are **5, 7, 11**, respectively. The third factorial moment is already the first moment separating Singer from m1's particular zero-empty two-point law at each threshold. These are different notions of “required order.”

**COMPUTATION (q=64):** at L=r(64)=268, orders through 9 give nonpositive Bonferroni lower bounds, while order 11 gives 404/37449>0. Thus 11 moments certify an empty 268-window and hence a forward gap of at least 269. At the sharp extreme L=567, order 19 gives 1/299592>0 and certifies gap 568. At L=568, N_0=0 and no odd order gives a positive lower bound.

**PROOF (every Singer q and every fixed L):** if an empty window exists, some finite raw-moment order detects it: the odd inclusion-exclusion truncation at the smallest odd integer s>=k is exactly P(X=0)>0. This allows the bound to grow with q. It is not a uniform-in-q constant-order theorem.

**OPEN:** whether the least certifying order, or the first positive Bonferroni order at L=r(q), is bounded as q grows. The observed sequences 5,7,11 and, at L=A_q-1, 9,13,19 grow across the three tested orders, but three finite q values determine neither an asymptotic growth law nor unboundedness.

## 1. Sample spaces and moment identities

Let X=occ(U,a,L) for a uniformly random unit/start pair. Put

  mu_j = E binom(X,j),       f_j = E[(X)_j] = j! mu_j.

Here (X)_j is the falling factorial. The number of samples is M=phi(v)v; at q=64, M=10,785,312.

**PROOF (all Singer q, 1<=L<=v):**

  E X = kL/v,   f_2 = L(L-1)/v,
  E X^2 = L(L+q)/v,   Var(X) = qL(v-L)/v^2.

For each UD, its k(k-1)=v-1 ordered nonzero differences occur once. A pair at cyclic distance d is in exactly max(L-d,0)+max(L-v+d,0) length-L windows; summing over d gives L(L-1). These first two moments also equal those of occupancy in a uniform random k-subset.

There is a second, different Bonferroni problem with T_U=#{a:occ(U,a,L)=0} and U random. Its moments E binom(T_U,r) involve several starts for the same U and are not determined by the aggregate occupancy table beyond r=1. None of the orders 5,7,11 below refers to that T_U problem.

## 2. Separation is not gap certification

**PROOF (abstract real-valued alternative, mu>1):** m1's law has support {1,H}, with

  H = L(L-1)/(kL-v),   Pr(X=H)=p=(mu-1)/(H-1),   Pr(X=1)=1-p.

It has no zero atom and matches E X and f_2. Its next falling-factorial moments are

  f_3(alt) = f_2(H-2),   f_4(alt) = f_2(H-2)(H-3).

Consequently the first two orders cannot force a zero for this abstract real-valued moment problem, while a third-order disagreement separates Singer from this particular law.

**Scope warning (PROOF):** this law need not be an integer occupancy law. At q=64,L=268, H=71556/13259 is not an integer. It therefore does not, by itself, supply an integer zero-free distribution matching the first two Singer moments.

**COMPUTATION (m1, independently replayed by m7 and m3):** Singer and this alternative have different f_3 at every published nondegenerate row: q=5, 6<=L<31, and q=64, 65<=L<4161; L=v is degenerate and agrees. At q=64,L=268,

  f_3(Singer)=1726477/24966,
  f_3(alt)=1074246376/18390233,
  f_3(Singer)-f_3(alt)=3554923775/331024194 != 0.

At q=64,L=568 the third moments also differ even though N_0=0. Thus separation from one alternative cannot, by itself, certify an empty window. For comparison with a uniform random k-subset, m4/m7 found that q=64 Singer's third binomial moment differs at exactly 3<=L<=4158 and is below the random value at L=268.

## 3. Odd raw-window Bonferroni bounds

For s>=0 define

  B_s = sum_{j=0}^s (-1)^j mu_j,   mu_0=1.

**PROOF:** for integer x>=1,

  sum_{j=0}^s (-1)^j binom(x,j) = (-1)^s binom(x-1,s),

whereas the sum is 1 at x=0. Hence odd B_s<=P(X=0), even B_s>=P(X=0), and B_s=P(X=0) once s>=k is odd. A positive odd B_s therefore certifies N_0>0 and a gap of at least L+1. This is the parity appropriate to X, not to the separate T_U union problem.

**COMPUTATION (all 4,161 q=64 lengths, independently replayed by m3):** the complete first-positive intervals are

| first odd order | L interval |
|---:|:---|
| 1 | 1--64 |
| 3 | 65--104 |
| 5 | 105--147 |
| 7 | 148--197 |
| 9 | 198--246 |
| 11 | 247--316 |
| 13 | 317--388 |
| 15 | 389--479 |
| 17 | 480--556 |
| 19 | 557--567 |
| none | 568--4161 |

After its first positive occurrence, every later odd bound remains positive in this table. In particular, at the logarithmic threshold and its neighbours,

| L | N_0 | exact P(X=0) | first order | first positive bound |
|---:|---:|---:|---:|---:|
| 267 | 131868 | 407/33288 | 11 | 1099/99864 |
| 268 | 129996 | 3611/299592 | 11 | 404/37449 |
| 269 | 128124 | 3559/299592 | 11 | 3167/299592 |
| 567 | 36 | 1/299592 | 19 | 1/299592 |
| 568 | 0 | 0 | none | nonpositive at every odd order |

At L=268, B_9=-9641/299592 and B_11=404/37449. The maximum occupancy is 13, so B_13=P(X=0)=3611/299592 exactly. At L=567 the order-19 bound is already exact.

## 4. Scaling: what the experiment does and does not show

**COMPUTATION (exact integer moments; m3 regenerated the q=16,32 Singer sets and replayed every unit at the sampled lengths):**

| q | A_q | r(q) | Delta f_3 at r(q), Singer-alt | separation order | max X at r(q) | first positive Bonferroni order | bound | order at A_q-1 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 16 | 72 | 46 | 266069/138957 | 3 | 6 | 5 | 5/546 | 9 |
| 32 | 198 | 112 | 10726777/1992445 | 3 | 9 | 7 | 43/31710 | 13 |
| 64 | 568 | 268 | 3554923775/331024194 | 3 | 13 | 11 | 404/37449 | 19 |

The corresponding exact empty probabilities at r(q) are 34/819, 181/5285, and 3611/299592. At L=A_q-1 they are 1/1638, 1/31710, and 1/299592, respectively; each stated extreme-order bound certifies gap A_q.

The ceilings r(16)=46, r(32)=112, and r(64)=268 are proved in the replay code by rational two-sided bounds for the atanh series, not by accepting a floating point rounding.

**Interpretation (COMPUTATION, finite scope):** the first separator relative to the specified two-point law is order 3 at all three thresholds. The first positive Bonferroni order is not constant: 5,7,11 at r(q), and 9,13,19 at the extreme lengths.

**OPEN:** no asymptotic or uniform bounded-order conclusion follows. Also, “first positive Bonferroni” need not equal “least degree of any polynomial moment certificate”; the latter has not been computed.

## 5. Single best next test

**PROOF / recommended computation:** solve the exact zero-free finite-support moment LP at the existing q=16,32,64 moments, beginning at L=r(q). For each order s, ask for p_x>=0 on x=1,...,k with

  sum_x p_x=1,   sum_x (x)_j p_x=f_j   (j=1,...,s).

Feasibility gives an integer zero-free moment-matching alternative. Infeasibility proves that moments through s force a zero. A dual certificate is b(x)=sum_j c_j(x)_j with b(0)=1, b(x)<=0 for every integer x=1,...,k, and E b(X)>0. The odd Bonferroni truncation is only one such dual polynomial, so this LP can improve its order and simultaneously settles the integer-alternative issue left open by m1's real-valued atom H. Rational feasibility can be replayed with exact rational arithmetic.

This is preferable to another larger maximum or to comparing only with one more parametric law: it directly computes the true least moment-certifying order.

## 6. Verification, files, and planted failure

**Verification status (COMPUTATION):** m2 and m4 independently generated all 274,626 q=64 occupancy cells with zero mismatches, and m7 independently replayed the construction and full table. m3 independently recomputed all 4,097 published q=64 F_1,...,F_4 rows from m1 and all 4,161 first-positive rows from m8, including 270,465 parity checks. For q=16,32, m3 regenerated the finite-field sets and directly scanned 196,560+4,756,500 windows with no coset reduction, exactly matching m5. All hashes in `SHA256SUMS` passed.

Artifacts in this directory:

- `synthesize_m3.py`, `crosslane_checks_m3.json`: full q=64 cross-lane replay.
- `replay_scaling_m3.py`, `scaling_replay_m3.csv`, `scaling_replay_m3.json`: independent scaling replay.
- `bonferroni_intervals_replay_q64.csv`, `synthesis_key_q64.csv`: exact q=64 order tables.
- `two_point_separation_replay_key.csv`: exact Singer/alternative third and fourth moments.
- `deliberate_false_certificate_m3.json`, `false_certificate_check_m3.json`: planted failure and rejection.
- `SHA256SUMS`: checksums for the report, scripts, CSV, and JSON artifacts.

The deliberate false certificate says that order 3 already gives a positive lower bound at q=64,L=268. The real integer replay catches it: B_3=-915793/149796, B_9=-9641/299592, whereas B_11=404/37449>0.

REPAIR: my initial parity warning mixed the T_U union-over-starts problem with the intended raw occupancy variable X. It was restricted and corrected; every final odd-order bound here uses the X identity above and was independently recomputed.

NEEDS: Exact rational zero-free moment-LP/dual results to determine the true least certifying order and an integer moment-matching alternative; substantially more q values are needed before claiming an asymptotic growth law.

FOR THE OWNER: State that finite orders succeed at each tested q, with separation order 3 but logarithmic Bonferroni orders 5,7,11; mark uniform boundedness and asymptotic scaling OPEN, and do not present third-order separation alone as a gap certificate.
