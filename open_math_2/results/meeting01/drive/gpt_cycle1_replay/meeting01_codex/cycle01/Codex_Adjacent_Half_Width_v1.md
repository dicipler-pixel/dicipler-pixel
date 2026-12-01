# How much joint information is needed to recover the nine-mark endpoint charge?
27 November 2026, Cycle 01, Codex flux collaborator. Upper side of Erdős 30.

**Preregistered kill condition.** An ordered integer configuration in [0,48] with endpoints fixed and L>32 that passes every collision test between pairs of ranks at separation ≤b disproves that proposed b-window implication. Reject the capacity identity if it fails on any standard control or on the periodic phase family.

## Exact charge and diameter

**PROOF, every integer configuration.** At rank h, let m_h(d) count spans of length d. For a set of ranks J, occupation of a short interval I of length slots satisfies Σ_(d in I,h in J) m_h(d) ≤ |I| for Sidon rulers. The singleton-slot inequalities are equivalent to distinctness in that rank window. For two adjacent ranks the exact overlap charge (assuming same-rank uniqueness) is Σ_d m_h(d)m_(h+1)(d). In a non-Sidon object, for each d list the ranks of its occurrences, sorted with multiplicity. Each consecutive pair accounts for one duplicate, giving an exact nonnegative decomposition of total duplicate occurrences according to the separation of successive ranks. The sum of all these charges on I is occurrences minus occupied slots.

The distinct *pair* count admits an additional useful identity. Put H=⌊D/2⌋ and select any subset of allowed rank separations. Let P_s be the number of unordered pairs of equal spans of common length ≤H satisfying these separations. Let P_f count the subset whose two starting marks are more than H apart. Then the total number of equal-span pairs in the selected separation classes is **P_s+P_f**.

Write the repeated spans as x_s−x_i=x_t−x_j=d, with i<j and s<t. The companion spans satisfy x_j−x_i=x_t−x_s=δ. These companions have the same absolute rank separation: |(s−i)−(t−j)|=|(j−i)−(t−s)|. Since x_t−x_i=d+δ≤D, d>H implies δ≤H. Swapping d and δ is involutive and identifies each long collision with exactly one short collision whose starts are more than H apart. This proves the formula, including triple incidences and fixed points (which can occur only in the short-short sector). In particular **all-diameter collision tests can be replaced by half-diameter tests at exactly the same rank separation**. The underlying additive-quadruple switch is elementary; no originality claim. General background on the classical difference-sum equivalence: A. Dimitromanolakis, 2002, https://www.cs.toronto.edu/~apostol/golomb/ .

This uses actual labelled span incidences. Aggregating them into a single non-normality score discards information the identity needs.

## Finite stress test

**COMPUTATION, all nine-mark integer configurations with endpoints 0 and 48.** For adjacent gaps g_i let L=2(g₁+g₈)+g₂+g₇. Enumerating all seven-element subsets of the 47 interior sites gives 62,891,499 cases. Enforce distinctness of every same-rank pair and of every pair of lengths whose rank separation is at most b.

| b | configurations left | with L>32 | max L |
|---:|---:|---:|---:|
| 0 | 852396 | 503766 | 65 |
| 1 | 2506 | 750 | 51 |
| 2 | 110 | 4 | 34 |
| 3 | 80 | 0 | 32 |
| 4 through 7 | 80 each | 0 | 32 |

The rank masks are exact 64-bit bitsets; a within-rank repetition rejects all widths and the first overlap across distinct rank masks decides the maximum valid width. The search retains all configurations independently of their endpoint score. For each L>32 object passing same-rank tests, a separate calculation records the shortest colliding distance among eligible cross-rank pairs.

At b=2, [0,5,9,17,19,20,35,41,48] attains 34. At b=3 full testing gives L≤32; restricting to d≤24 gives the same conclusion, by the general identity. The witness [0,1,11,24,27,29,33,41,48] passes every same-rank test and, even across all ranks, passes every cross-rank test through d=23 with L>32. Consequently 24 is the least sufficient cutoff, and 3 the least sufficient rank separation at full width. This is a finite theorem by exhaustive computation; the census does not establish such thresholds in other orders.

**COMPUTATION, 250 standard control rows.** All zero duplicate charge. Independently count every duplicate pair and its companion charge at each rank separation. Verify the half-width equality. Run the same checks on all phases at the eight prime moduli listed in the controls output. At p=251 the adjacent-rank duplicate-occurrence charge ranges from 4,117 to 4,333 per phase, the two-away charge from 0 to 4. No more remote charge appears. The measured range concerns duplicate entries rather than unordered pairs. Adjacent-rank tests reject every tested phase while admitting 750 other finite counterexamples to the proposed implication L≤32 at k=9,D=48.

**Decision.** Width three and half diameter suffice for this endpoint test. They have no demonstrated implication for the asymptotic prize coefficient. A candidate uniform lower bound on short collisions must charge the same joint information on compressed rulers beyond this finite case.

**Replay.** Run Codex_adjacent_capacity_v1.py (system C++17 compiler) and Codex_adjacent_controls_v1.py (uses MEETING_01_Codex_v1.py and its ruler files from the parent directory). Raw outputs are beside both scripts. No FFT or floating-point decisions enter the collision tests.

## Sharpness across arbitrary diameters

**PROOF, every k≥3, with D free.** Start with any (k−1)-mark Sidon ruler A with endpoints 0,d. Adjoin 2d. New distances are 2d−a for a∈A; they all exceed d except for the one involving d. Thus the sole repeated distance equals d=D/2. Its spans have ranks k−2 and 1, separation k−3. No smaller uniform rank window or strictly smaller half-diameter cutoff detects every violation even when the other parameter is unrestricted. No nontrivial equal span has rank k−1, so k−3 is also the largest possible rank separation. Appending this tip to asymptotically dense base rulers gives D/k²→2. This does not exclude smaller sufficient rank windows under the stronger density hypothesis D/k²→1. The controls script verifies the planted tip on every standard control.

## Dense counterexamples to every sublinear rank window

**PROOF, upper-side obstruction for a diagnostic, infinitely many orders.** Fix any nonnegative integer function b(K)=o(K). There are ordered K-mark integer configurations of diameter D with D/K²→1 which pass every rank-separation test up to b(K) but have exactly two repeated positive lengths. This shows that asymptotically optimal *leading density* alone does not validate any sublinear rank cutoff.

Begin with a cyclic Sidon set A of k marks in Z_v. For an index j with 1≤j<k, choose a shortest circular j-gap arc, and rotate the marks so its start is 0. In the sorted representatives in [0,v), its endpoint t has index j. Each cyclic elementary gap occurs in precisely j candidate arcs, so t≤jv/k. Adjoin the two marks v and v+t to get K=k+2, D=v+t.

Any equal positive lengths reduce modulo v to equal ordered differences. If the residue difference is nonzero, the ordered pair of residues is unique by cyclic Sidon. For two distinct spans with that same integer length, the endpoints with each residue must both be copied and both shift by the same multiple of v. The only copied residues are 0 and t; hence the equal spans are the two of length t. If the residue difference is zero, the only such spans have length v and come from 0 and t. Each of these lengths occurs exactly twice. Their span-rank separations are respectively |j−1| and |k−(k+1−j)|, both j−1.

Use the classical Singer sets (v=k²−k+1 for prime-power k−1). Set j=b(k+2)+2; eventually j<k. Both repeats lie outside the tested rank window. Moreover v≤D≤v(1+j/k) gives D/K²→1. If b=o(√K) then D=K²+o(K^(3/2)), but the construction supplies no bound D≤K²−cK^(3/2) with fixed positive c. The parent modular Sidon construction is classical; see the Martin–O’Bryant construction reference in the controls generator, https://doi.org/10.1016/j.jcta.2005.04.011 .

**COMPUTATION.** Codex_double_lift_v1.py checks the finite construction directly on Singer, Bose and Ruzsa seed tables, at up to three j-values per seed: 459 planted configurations. At Singer p=251 the output K=254, v=63,253, j=17, t=2,331 has D=65,584 and exactly the two predicted repeated lengths, both at rank separation 16. Raw table and script are in this directory.
