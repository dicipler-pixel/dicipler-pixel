# Exact deficit at square moduli v = m^2 (member m3, direction d14)

delta(v) = B(v) - C(v), B(v) = max{k : k(k-1) <= v-1}.

## Result (all values proved by the commands below)

    m :      2  3  4  5  6  7  8 |  9  10  11   12 | 13  14
    B(m^2) : 2  3  4  5  6  7  8 |  9  10  11   12 | 13  14
    C(m^2) : 2  3  4  5  6  7  8 |  8   9  10   11 | >=12 >=13
    delta  : 0  0  0  0  0  0  0 |  1   1   1    1 | <=1  <=1

So delta(m^2)=0 for m<=8 and delta(m^2)=1 exactly for m=9,10,11,12.
** v = m^2 is NOT a delta = 0 family: the claim "delta(q^2)=0 for all q" is false at q=9. **

For m>=3, m^2 is in none of the three known delta=0 families:
 m^2 = q^2-1 => q^2 = m^2+1 (no square);  m^2 = q(q-1) => 4m^2+1 = (2q-1)^2, only m=0;
 m^2 = q^2+q+1 => 4m^2-3 = (2q+1)^2, only m=1.  (checked in final_check.py)
Hence the exact values at 81, 100, 121, 144 are new (not implied by Singer/Bose-Chowla/Ruzsa).

## Engine (dfs.c): complete search
A[0]=0 by translation.  If additionally somedifference is a unit, scale it to 1: A[1]=1.
Incremental bitset of used differences; a new x must (i) create no used difference and
(ii) create pairwise distinct new differences (2x != A[j]+A[j'] mod v).
Nodes = partial Sidon sets visited.
Validated on known theorems: (43,7) UNSAT 4683 nodes = no projective plane of order 6
(Bruck-Ryser); (91,11) UNSAT 3,035,785 nodes and (111,11) UNSAT 28,679,741 nodes
= no projective plane of order 10 (Lam).  Independent engine: SAT encoding
(mksat.py, cadical) also returns UNSAT for (121,11) in 185 s.

## Completeness of the A[1]=1 normalisation in each UNSAT run
(81,9),(121,11): v = p^h.  If no difference is a unit, every difference is divisible by p,
so A lies in a coset of pZ = Z_{v/p} and a 9-set in Z_27 (72>26) resp. 11-set in Z_11
(110>10) is impossible by counting.  So a unit difference exists.
(100,10): let E,O be the parities.  If no unit difference, every difference is even or
divisible by 5, so all odd differences (2|E||O| of them) are odd multiples of 5 (10 values)
and all even differences (|E|(|E|-1)+|O|(|O|-1)) lie among the 49 nonzero even residues.
The two counts sum to 90, forcing 2|E||O| >= 90-49 = 41 > 10, contradiction.
(144,12): same with primes 2,3: odd differences must be odd multiples of 3 (24 values),
even differences among the 71 nonzero even residues, sum 132, forcing 2|E||O| >= 61 > 24.
Finally no k-set (k = m or m-1, m>=5) can lie in a proper subgroup: the largest proper
divisor of m^2 is m^2/2 and (m-1)(m-2) > m^2/2 - 1.

## Commands and output lines
gcc -O2 -o dfs dfs.c
 ./dfs 81 9  1 1  -> solutions=0 nodes=933553
 ./dfs 100 10 1 1 -> solutions=0 nodes=6539349
 ./dfs 121 11 1 1 -> solutions=0 nodes=81044625
 ./dfs 144 12 0 1 -> solutions=0 nodes=607758921
witness sets of size B-1 (verified by sidon.is_sidon):
 81: [2,25,30,32,38,41,59,63]
 100:[1,17,50,56,57,71,88,91,93]
 121:[4,12,47,54,56,68,71,72,94,105]
 144:[0,1,3,7,12,22,40,69,96,113,121]
 169:[0,1,3,7,12,59,76,89,109,130,144,154]
 196:[0,1,3,7,16,26,37,69,109,121,126,148,168]
and size-m witnesses for m = 2..8 (delta = 0):
 4:[0,1] 9:[0,1,3] 16:[0,1,3,7] 25:[0,1,3,7,12] 36:[0,1,3,8,23,27]
 49:[0,1,3,7,27,35,40] 64:[0,1,3,8,19,25,29,52]
