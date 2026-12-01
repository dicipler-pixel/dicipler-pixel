# Aggregate distance slots and single-mark conditioning

28 November 2026. For eight marks with endpoints fixed at 0 and D, three finite relaxations first become feasible at D=32, 33 and 34, respectively. An actual optimal eight-mark ruler has diameter 34. These finite comparisons concern the labelled endpoint problem.

|Feasibility test|Minimum D for k=5|Minimum D for k=8|
|---|---:|---:|
|Ordered positions; slot caps omitted|4|7|
|Locally consistent pair-position marginals and aggregate slot caps|11|32|
|One globally realizable law and aggregate slot caps|11|33|
|One globally realizable law and all single-interior-mark conditional slot caps|11|34|

The local model uses one probability law for each endpoint pair (i,j). Its support satisfies x_j−x_i≥j−i, unary supports reflect strict order and fixed endpoints, and both unary marginals agree with the corresponding mark laws across every pair. The globally realizable model uses a single probability law on strict ordered integer tuples. In both models the aggregate load is E R_d, where R_d counts positive pairs of distance d. The conditional version requires E[1_{x_i=s}(R_d−1)]≤0 for all interior i, positions s and d. Each sample may repeat distances whenever its positive mass is offset by unused slots elsewhere.

## Exact marginal comparisons

Let t be the minimum possible maximum expected slot load. The full finite lower and upper certificates below use rational arithmetic.

|k|D|Pair-local t|Global t|
|---|---:|---:|---:|
|5|9|17/14|17/14|
|5|10|16/15|16/15|
|5|11 and 12|1|1|
|8|28|303/262| |
|8|29|315/283| |
|8|30|323/301| |
|8|31|173/167| |
|8|32|1|≥94608/94579|
|8|33|1|1|
|8|34|1|1|

A uniform capacity forces D≥k(k−1)/2 by total mass. Endpoints alone give load one at lag D. Omitting capacities allows any strict deterministic tuple as soon as D≥k−1. For k=5, an honest ruler at D=11 is (0,1,4,9,11). At k=8,D=34 use (0,1,4,9,15,22,32,34). Direct integer differences are all distinct in both examples. The global D=32 entry is a strict lower certificate; the precise minimax optimum at that cell was not needed.

For any D'≥D, choose U uniform on [0,1) independent of the position law and use T(x)=floor((D'/D)x+U) across all positions. It preserves strict order, endpoints and, within the pair-local model, shared unaries. For an original lag d, the transition probability to j is (1−|j−(D'/D)d|)_+. The centers are spaced at least 1 apart, hence at most two tents contribute at j, with total ≤1. Thus an unconditional global or local capacity-one model stays feasible as D increases. This also supplies exact feasibility at (8,33) and (8,34) in the local model when rational reconstruction of the solver's particular primal point failed. At (8,33) restriction of the explicit global mixture also works directly.

## Why D=32 separates the local and global models

The file b_slots_joint_lower_8_32.json provides nonnegative integer prices per lag, totaling 94,579. Every one of the 736,281 choices of six positions strictly between 0 and 32 has total multiplicity-weighted price ≥94,608. A law with all aggregate loads at most one would spend ≤94,579 in expectation. The exact rational pair-local certificate nevertheless attains t=1.

At D=33, 21 explicit tuples with rational weights form a global feasible law. Its total mass is 1 and all 33 expected counts are at most 1. This same mixture has P(x_3=11)=6412/59147 (zero-based indices) and E[R_19 | x_3=11]=2.

## Why every global law at D=33 fails one-mark conditional capacities

The event x_i=s guarantees one occurrence each of distances s and 33−s. Conditional capacity forces both counts to be exactly 1 on its support. Of the 906,192 ordered tuples, exactly 8,238 meet that necessary condition for every interior mark.

The short-price certificate b_slots_conditioned_8_33.json supplies 185 nonnegative integer coefficients w_(i,s,d) totaling 8,391. For a tuple A and its reflection A', form the sum S of w_(i,s,d)(R_d−1) over conditions x_i=s in A and A'. Every one of the 8,238 remaining tuples gives S≥1. Under any feasible law, both the original and reflected conditional rows have expectation ≤0. Reflection here just reindexes the tests; it does not assume symmetry of the original law.

There is also one inequality covering all tuples directly. Set P(A)=Σ_i[(R_(x_i)−1)+(R_(33−x_i)−1)] over interior marks. Every summand is nonnegative and tuples outside the reduced support have P≥1. The elementary lower bound S≥−2Σw now gives S+16783P≥1 on all 906,192 tuples. The same one-mark conditional rows require its expectation to be ≤0. The original 208-price certificate is included separately.

## Reproduction

Run python b_slots_verify.py in the extracted directory. It uses the standard library to check the rational pair primal/dual supports, the five-mark global laws, the eight-mark global D=32 exclusion, the D=33 mixture, and the D=33 conditioned price exclusion. The script b_slots.py records the finite LP construction; SciPy only discovers the certificates. The C++ file b_slot_price.cpp separately computes the D=32 minimum for input integer costs.

The D=33 conditional certificate concerns laws on entire tuples. A hierarchy imposing only local three-position consistency needs its own certificate. No uniform asymptotic bound for the interval Sidon problem follows from these finite thresholds.
