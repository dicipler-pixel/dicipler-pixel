# m11 report: certified range for delta<=2 and two dead ends

## Verified computation (positive, label: computation)
`cert_157_240.json` holds 80 explicit witnesses: for every v in [157,240] except
{211,212,213,214} a Sidon set of size B(v)-2 in Z_v, each re-checked by an
independent verifier (function `verify`, written from scratch in final2.py/fill.py,
which recomputes all ordered differences and rejects any repeat or zero).

Commands and output lines:
* `python3 final2.py` -> `CERTIFIED off2: 157 .. 240 count 77 fails [211,212,213,214,215,216,218]`
* `python3 fill.py`   -> `count 80 missing [211, 212, 213, 214] all verified True`
* `python3 final.py`  -> `off1 sharp: [(169,12),(177,12),(179,12),(180,12),(181,12),(182,12)]`

Consequence (computation): delta(v) <= 2 for the 80 moduli in [157,240]\{211,212,213,214};
additionally delta(v) <= 1 at v = 169,177,179,180,181,182 (witnesses of size B(v)-1).

## Dead ends (proof)
1. Symmetric (antipodal) Sidon sets: if S = -S and b in S, b != 0, then -b in S and
   0-b and -b-0 are the same difference from two different ordered pairs. So |S| <= 2.
   Brute force in pm.py: max symmetric Sidon size is 1 for odd v, 2 for even v.
   Hence no +- structured route exists; a Sidon set also contains no 3-term AP.
2. The lambda-fold shortcut fails (computation): for lambda=2 the random greedy does
   not reach B_2(v) = max{k : k(k-1) <= 2(v-1)} at v = 22,23,29,30,37,... (lfold.py),
   i.e. extremal B_2[lambda] sets are exactly as tight as Sidon sets; lambda >= 2 is
   not an easier problem.
3. The integer-ruler bound C(v) <= A(v-1) = max{k : G(k) <= v-1} is vacuous because
   G(k) <= k(k-1) for k <= 17 (optimal Golomb ruler lengths), while B(v) needs
   k(k-1) <= v-1.

## Correction to the problem statement (computation)
"delta = 0 exactly at planar difference set moduli" is false: v=12, B(12)=3 and
{0,1,10} is Sidon in Z_12, so delta(12)=0 although 12 is not q^2+q+1.

## Remaining gap
v = 211,212,213,214 (search weakness only, no obstruction found), all v > 240, and the
conjecture itself. No UNSAT or exhaustive claim is made anywhere in this report.
