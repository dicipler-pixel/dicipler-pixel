# Exact commands and output lines (all run in .ultramath/smwz3j208/m11/.scratch)

## 1. Mod-4 profile enumeration (proof.md Lemma 2)
$ python3 - <<'PY'  (enumerate s_0+..+s_3=k, s_a>=0, (i)<=38, (ii)<=38, (iii)<=77, symmetrize)
k=16: 303 raw profiles, 46 up to symmetry
k=17: 184 raw profiles, 27 up to symmetry
k=18: 8 raw profiles, 1 up to symmetry
   n=(2, 4, 5, 7)  internal=38/38  two=38/38  odd=77/77 TIGHT
Sanity check of the brief's parity claim (e,o)=(4,12): profile (0,6,4,6) gives
   internal 36/38, two 36/38, odd 48/77 -> feasible, so (4,12) is alive (as stated).

## 2. Folding criterion validation (proof.md Lemma 3)
$ python3 - <<'PY'   on S = {52,106,81,123,47,43,187,74,31,7,257,224,243,136,46}
Sidon: True k= 15
distinct projections: 15
max multiplicity: 2 over 73 classes
equations: 32 rank: 15 consistent: True

## 3. Validated positive controls for the DFS (./s.c)
$ for pair in "21 5" "31 6" "57 8" "91 10" "133 11"; do timeout 25 ./s $1 $2 $(($2-1)) 1 100000000 1; done
FOUND 21 5: 0 19 14 11 15   (att=2)
FOUND 31 6: 0 7 15 25 26 29 (att=1 totnodes=16)
FOUND 57 8: 0 6 23 35 37 48 53 56 (att=1 totnodes=4714)
FOUND 91 10: 0 12 14 50 51 56 60 73 76 84 (att=1 totnodes=857574)
FOUND 133 11: 0 17 31 53 68 71 87 91 92 98 100 (att=1 totnodes=925966)
$ python3 verify.py 57 0 6 23 35 37 48 53 56
('OK', 57, 'k=8', 'distinct directed differences=56')

## 4. Negatives at 308 (and controls)
$ time ./s 308 16 15 1 20000000 1
NONE 308 16 attempts=1 nodes=20000001        (20M nodes, no solution)
$ for N in 313 317 318 320 342 309 310 311 312 314 315 316 319 308; do ./s $N 16 15 1 10000000 1; done
NONE for every N (including 342 and 320, which are known to have witnesses) -> the DFS is
not a usable discriminator at this density.
$ timeout 400 ./ils2 308 16 3 22000000 0.6 0.02 150000 16
NONE 308 16 best=5: 93 48 237 195 94 113 84 79 261 221 16 148 107 36 9 199
$ timeout 200 ./ils2 342 16 5 9000000 0.7 0.01 150000 16
NONE 342 16 best=1: 182 173 50 99 200 315 140 65 199 251 34 193 137 55 239 69
$ python3 -u repair.py 342 16 182 173 50 99 200 315 140 65 199 251 34 193 137 55 239 69
conflicts: [(82, [(315, 55), (137, 55)])]   involved marks: [55, 137, 315]
R=3: NONE (3968 nodes)   R=4: NONE (cap 450003)   R=5: NONE (cap 450003)

## 5. 15-mark witness in Z_308 (validated)
{7,31,43,46,47,52,74,81,106,123,136,187,224,243,257}
$ python3 verify.py 308 7 31 43 46 47 52 74 81 106 123 136 187 224 243 257
('OK', 308, 'k=15', 'distinct directed differences=210')
