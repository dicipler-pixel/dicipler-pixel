# m15 / d7 -- mixed-radix (near-transversal) construction; certified delta(v)<=2 for all v<=240

## Lemma (lift, elementary)
If R = {r_0<...<r_{m-1}} is an integer Golomb ruler (all m(m-1) ordered differences distinct),
then R is Sidon in Z_v for every v >= 2*r_{m-1}+1 (distinct integers in (-v,v) stay distinct mod v).
Verified rulers (0 marked, re-checked by final_verify.py):
  k=11, length 72: 0 1 4 13 28 33 47 54 64 70 72      => C(v)>=11 for v>=145
  k=12, length 85: 0 2 6 24 29 40 43 55 68 75 76 85   => C(v)>=12 for v>=171
(commands: ./gr 11 72 ; ./gr 12 85)

## Main construction (this direction)
Block structure: B(v)=q+1 iff q^2+q+1 <= v <= q^2+3q+2, i.e. v=q^2+s with s in [q+1,3q+2];
for s in [1,q], B(q^2+s)=q.  So delta<=2 on a whole block follows from ONE Sidon set of
size q-1 in each Z_{q^2+s}, s in [1,3q+2].

Near-transversal ansatz: A(q,s,f) = { q*x + f(x) : x = 0,...,q-2 }, f: {0..q-2} -> [0,q).
Exhaustive DFS (all f, f(0)=0 WLOG by translation):
  q=2..12, s=1..3q+2 : every case SOLVED (253 certificates in cert_q2_12.txt)
  => delta(v) <= 2 for every v <= 182   (and delta(v) <= 1 for v=q^2+s, s<=q)
  q=13: 7 of the 41 values of s admit NO such f (exhaustive; FAIL q=13 s=1 v=170 nodes=7005279,
        s=2 v=171, s=3 v=172, s=5 v=174, ...). So the ansatz itself dies at q=13.
Plain transversals (q marks, one per coset of qZ_{q^2}) exist only for q<=5 (exhaustive
for q<=11: ./transv.py).  The quadratic sub-ansatz f=x^2+bx works only for q<=6.

## Certification delta(v) <= 2 for all v <= 240 (independent re-check: python3 final_verify.py)
 * v <= 182: 253 near-transversal witnesses (cert_q2_12.txt)
 * 183 <= v <= 210: lift of the k=12 ruler (B(v)=14, 12 = B-2)
 * v = 211,212: 13-mark sets found by randomized DFS (./gen 211 13 ; ./gen 212 13)
 * 213 <= v <= 240: 13-mark witnesses found by ./sweep 213 306 (28 OK lines in sweep.txt)
 final_verify.py output:
   rulers verified: k=11 L=72, k=12 L=85
   v with no certificate: [(2,-1),(3,0),(4,0)]      (B(v)-2 <= 0 there, trivial)
   delta(v)<=2 verified for all v<=240: (no missing v)

## Gap
v >= 241 (B(v)>=16) not certified here; needs 14 marks for v in [241,272], 15 for [273,306],
and the sweep for 241..306 did not finish inside the time budget.  delta>=3 remains open:
it requires C(v) <= B(v)-3, equivalently (from B(v)=max{k:k(k-1)<=v-1}) C(v)^2+5C(v)+7 <= v.
