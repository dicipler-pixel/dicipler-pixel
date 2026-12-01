# m3 preregistration — frozen before test runs

No proposal below is a claim about h(N) or the prize. “Kill” concerns the defined object and stated test, not all future mathematics.

## A. Fixed-cardinality cubic support row

Object. For anchored configurations {0,D} union S, S subset of {1,...,D-1}, |S|=k-2, let F_{k,D} be an arbitrary real multilinear polynomial of degree at most three in the interior occupancy bits, with a k,D-dependent constant. It certifies the parallelogram-only residual class P_{k,D}={A: U(A)=T_AP(A)=0, Phat(A)>0} if F(A)<=0 for every anchored Sidon k-set and F(A)>0 for every A in P_{k,D}. A point mass at any residual A then contradicts E[F]<=0.

First test. At the smallest arity, k=6 (four interior marks), scan D=8,...,17 and select the smallest D having both classes nonempty. Solve the normalization |each coefficient|<=1, maximize t subject to F<=-t on Sidon sets and F>=t on the residual class. The two-sided margin prevents a constant-only triviality. Also run the one-sided certificate stated above. Any returned certificate must be rationalized and checked by Fraction over both complete classes before acceptance.

KILL: exact infeasibility of the one-sided system at the selected cell, or failure of the best numerical candidate to survive exact rational verification. A negative at only this cell is a local kill, not a new arity theorem.

Nearest fence/crack. The arity theorem quantifies over one common polynomial vanishing on anchored Sidon sets of varying cardinality. This object changes the constant with (k,D), restricts validity to exact k, and uses an inequality rather than a common zero polynomial. Rank-only relabeling and adding a fourth occupancy degree do not occur.

## B. Ordered minimum hitting cores (certificate side)

Object. For a Golomb ruler A and modulus N, let Delta(A) be its integer distances and p_d the unique unordered mark pair realizing d. For each wrap pair {d,N-d} contained in Delta(A), form the labelled hitting edge E_d=p_d union p_{N-d}. Let H_N(A) be the set of distinct E_d. A rho-core is a subhypergraph C of H_N(A) whose transversal number equals that of H_N(A), namely rho_N(A). The certificate is (C,X), where X is a deletion set of size rho hitting every edge of H_N(A); exhaustive small-subset hitting checks or a verified ILP prove tau(C)=rho. This is a certificate-side compressed ordered invariant, not a scalar summary and not a new deletion rule.

First test. Independently reconstruct the N=24 matched pair and confirm rho=1 versus 2 and a three-edge core for the second. For the 20 holdout Singer/Bose cuts, derive H, solve the hitting problem, then greedily deletion-reduce H to a rho-core, using only exact subset checks when k<=24 and verified exact ILP otherwise. Record full edges, core edges, incidence nonzeros, runtime, and the deletion witness. Freeze the same deterministic smallest-edge-first order in advance.

KILL: the N=24 reconstruction fails, or at least 18 of 20 holdout cores have no fewer edges than their original hypergraphs, or the 20-cut computation exceeds two hours. A core is not advertised as an asymptotic bound.

Nearest fence/crack. Scalar/counting instruments cannot determine rho, while this object retains exactly the mark incidence named as missing by that fence. Natural deletion is already position-aware; this does not seek a smaller rho or use affine/per-mark relabeling, but compresses the proof of its value.

## C. Ordered additive/vertex lift for S9

Object. Fix two symmetric unit-mass kernels K_G,K_L on the same support {0,...,H-1}, with c_s=sum_x K_s(x)^2 and C_st(d)=sum_x K_s(x)K_t(x+d). For a fixed label sequence lab(1),...,lab(k), the pair-channel energy is E=k_Gc_G+k_Lc_L+2 sum_{a>b} C_lab(a),lab(b)(x_a-x_b). The ordered additive relaxation U_T optimizes this linearized energy over binary distance-assignment variables y_{ab,delta}, one distance per pair, all distances globally distinct, together with x_1<...<x_k integers and sum_delta delta*y_{ab,delta}=x_a-x_b for every a>b. The selected triangle set T consists of consecutive rank triples; the moment equations enforce (a-b)=(a-c)+(c-b) for all {a,b,c} in T and both remaining rank orientations. Retaining every triple and full order makes this an exact finite ruler model; dropping triangle constraints recovers the S9 labelled-edge assignment relaxation.

First test. Use H=4, K_G=(2/5,1/10,1/10,2/5), K_L=(1/4,1/4,1/4,1/4), k=5, diameter bound Dmax=14, and every one-majority label pattern modulo global swap (ten patterns). Enumerate all anchored rulers with D<=14 directly, filter integer Sidon configurations, and compare the true maximum E with B_fix=1+(k-1)min(c_G,c_L)=2 and the S9 majority allocation value V=2.18. This exact enumeration is the strongest possible vertex consistency; if it does not reduce the maximum, no intermediate triangle relaxation can do so.

KILL: every label pattern has exact maximum at least B_fix, or the baseline C and expansion disagree by exact rational arithmetic. Success is only a smallest-instance signal: a pattern with maximum below B_fix, after independent direct-convolution replay. No asymptotic gain is inferred.

Nearest fence/crack. S9 fixes label totals plus pair/distance injectivity and explicitly leaves vertex-consistent geometry open. This object retains positions and additive rank relations; it is not a signed lambda equality lift and not a third kernel.

## Frozen reproducibility rule

Numerical optimization is discovery only. Reported exclusions, rho values, and energy comparisons must use exhaustive integer enumeration or exact rational recomputation. Timeout or floating infeasibility alone is UNKNOWN, not a mathematical no-go.


## A2. Second-cell replication (added after A passed, before any (7,25) computation)

Object and row are exactly A, now at the known seven-mark optimum (k,D)=(7,25), with degree at most two. Enumerate every C(24,5)=42,504 anchored configuration (interior positions 1,...,24; an initial arithmetic typo naming C(23,5) was corrected after the run, without changing the intended cell). Use reweighted L1 only as a discovery heuristic for a two-sided separator F<=-1 on every Sidon ruler and F>=1 on every U=T_AP=0,Phat>0 residual.

KILL: no such quadratic system is feasible, the best candidate fails exact rational verification, or the exact verified separator needs more than D=25 nonzero terms (including its constant). Success means an exact rational row within that support budget plus an independent full-cell value replay. This tests replication of the finite procedure, not transfer of the specific D=17 coefficients and not an asymptotic law.


## D. Aliased signed parallelogram characters (added before D computation)

Object. For a parallelogram pi=(p,q,r,s), p<q<r<s and p+s=q+r, and modulus L, retain the compressed integer tensor C^L_pi(A)[u,v,w]=#{pi in A:(p,q,r)=(u,v,w) mod L}. Its signed character readouts are P^L_chi(A)=sum_pi chi(p,q,r) C^L_pi(A)[p mod L,q mod L,r mod L], for every nonconstant character chi of (Z/L)^3; the constant character is the original positive count and is kept separately. There are 224 stored bucket entries jointly at L=2,3,4,5 (the per-L character totals sum to the same bucket total); all nonconstant readouts vanish on Sidon sets. Unlike unit P, coefficients may cancel and order is retained. Unlike a nonnegative price certificate, a nonzero readout by itself excludes nothing.

First test. Evaluate the 42 accepted scaled-seed B witnesses plus the 22 residual (6,17) configurations and 200 residual (7,25) configurations. After an initial applicability assertion failed, the scope was corrected before any silence measurement: 18 scaled rows have |B|<=3 and P(B)=0, so they are zero-applicability controls rather than residual non-Sidon examples; only the 24 active P>0 rows enter the silence test. For each L and each B with a parallelogram, check exactly whether every nonconstant character vanishes: by Fourier orthogonality this is equivalent to the L^3 bucket counts all being equal. Joint silence means this uniformity for every L=2,3,4,5. Record per-L silence and active compressed incidence; directly verify P(B)>0 and B is 3-AP-free for the scaled witnesses.

KILL: any tested non-Sidon residual configuration is jointly silent for all four moduli, or any active P>0 scaled witness fails its direct 3-AP-free premise. Survival is only a finite non-silence measurement; it supplies no diameter conversion and no uniform completeness theorem.

Nearest fence/crack. The canonical aggregate's flag covers unit weights and positive distance compression. This object uses non-unit order/position characters and can compress to fixed residue support, at the explicit cost of cancellation. Its prize obligation remains a separate valid conversion inequality, so it cannot be promoted on readouts alone.
