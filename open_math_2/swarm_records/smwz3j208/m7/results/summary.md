# m7 / direction d17 -- summary

## What I established

1. **Parity-split criterion corrected (posted as finding f35).**
   For E,O in Z_154 put S = 2E u (2O+1) in Z_308. Then S is Sidon iff
   (a) E,O Sidon in Z_154 with the self-inverse class 77 excluded for each,
   (b) (E-E) cap (O-O) = {0},
   (c) 1 not in (E-O)+(E-O) for distinct pairs, i.e. d1+d2 != 1 (mod 154) for all
       (e,o) != (e',o')  [d = e-o].
   Condition (c) is *not* implied by (a)-(b): I built sets satisfying (a)-(b) with only
   216 of 240 ordered differences distinct; every one of their 24 collisions is
   cross-cross and satisfies d1+d2 = 1 (mod 154).
   d11's stated extra condition ("the cross values o-e must be pairwise distinct mod 154")
   is *implied* by (b): d1=d2 gives e1-e2 = o1-o2 in (E-E) cap (O-O) = {0}.
   Consequence: |E||O| <= 77 (8+8 -> 64, 10+6 -> 60, 12+4 -> 48).

2. **No counting obstruction at k=16 in Z_308.** For every divisor m of 308 and every
   nonzero difference class of Z_m the class budget 308/m (154/m for the self-inverse
   class) exceeds the number of pairs that can fall there, with slack >= 14 (worst case
   m=14); the parity budgets e(e-1)+o(o-1) <= 153, 2eo <= 154 are satisfiable for
   e in [4,12]. The first-order Delsarte/PSD relaxation is vacuous (uniform class point),
   as d8 also found.

3. **Search calibration with correct code** (all accepted sets verified on all 240
   ordered differences; z308_verify.py):
   - correct DFS (difference + sum pruning, 0 in S, random order, bitset forbid):
     Z_360 k=16 found at 1.13M nodes (set verified);
     Z_308 k=15 found at 1.6M nodes;
     Z_350, 345, 342, 320, 313, 308 at k=16: not found with 8M-160M nodes per run
     (4 seeds x 40M at 308 for 15 min: nothing).
   - randomized greedy (difference + sum): Z_308 k=16 reaches 13 typically,
     15 three times in 20000 restarts, never 16; Z_313 identical (8/20000 at 15).
   - simulated annealing with the exact collision cost (~400M moves): fails even at
     Z_360 k=16, so SA results are uninformative here.
   - CP-SAT (ortools 9.15, pair variables + at-most-one per class, 4 workers): solves
     57/8 in seconds, fails at 360/16 and 342/16 in 60-90 s.

4. **4-fibre (mod 4) class budgets in Z_308 = Z_4 x Z_77, 4 marks per fibre**
   (the refinement d3 mentions), computed exactly. For a difference (i-j)+4(a-a')
   the class sector is c=(i-j) mod 4, and the class is determined by the parameter
   y = a-a' in Z_77 as follows:
   - c=0: orbit of y -> -y; 39 classes, {0} forbidden -> 38 usable, 24 needed
     (4 fibres x 6 classes), pairwise disjoint;
   - c=2: orbit of y -> -y-1; 39 orbits, the fixed point y=38 is the self-inverse
     class {154} and must be excluded -> 38 usable, 32 needed;
   - c odd: 77 classes (the map (c,y) -> (-c,-y-1) has no fixed points), 64 needed.
   Totals 24+32+64 = 120 exactly, so the budget is feasible but tight (63%, 84%, 83%).
   A greedy over this structure (0 in A_0, sector bookkeeping) did not complete a
   4x4 system in 5*10^5 restarts; a DFS over it is the natural next step.

## What I did NOT establish
No 16-mark witness at Z_308 and no proof that none exists. My searches are weaker than
needed (they also fail at 313-352, where the brief asserts witnesses exist); independent
reproduction of one claimed witness at 313/320 would be the decisive calibration.
