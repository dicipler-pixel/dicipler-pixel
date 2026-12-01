"""Star metrics on the 512 3x3 matrices: S_k = sum of d^2 over rank-k pairs."""
import numpy as np, itertools, random
from rank_scheme import rank

N, K = 3, 512
rk = np.array([rank(m, N) for m in range(K)], dtype=np.int16)
IDX = np.arange(K)
R = rk[IDX[:, None] ^ IDX[None, :]]

# rank-1 matrices as (u,v): X = u v^T with u,v nonzero 3-bit ints
def outer(u, v):
    m = 0
    for i in range(3):
        for j in range(3):
            if ((u >> i) & 1) and ((v >> j) & 1): m |= 1 << (3*i+j)
    return m
R1 = {(u, v): outer(u, v) for u in range(1, 8) for v in range(1, 8)}
assert len(set(R1.values())) == 49 and all(rk[m] == 1 for m in R1.values())

def Svec(lab):
    """lab[i] = cluster index; weight 1 for hub(0)-leg, 4 for leg-leg, 0 inside."""
    a = np.asarray(lab)
    hub = (a == 0)
    W = np.zeros((K, K))
    W[np.ix_(hub, ~hub)] = 1.0; W[np.ix_(~hub, hub)] = 1.0
    legs = a[:, None] * a[None, :]
    W = np.where((a[:, None] > 0) & (a[None, :] > 0) & (a[:, None] != a[None, :]), 4.0, W)
    S = [0.5 * float(((R == k) * W).sum()) for k in (1, 2, 3)]
    return S

def star_from_legs(legsets):
    lab = np.zeros(K, dtype=int)
    for i, L in enumerate(legsets, 1):
        for x in L: lab[x] = i
    return lab

hubA = [m for m in range(K) if rk[m] != 1]
print("hub = rank != 1 :", len(hubA), " ranks:", np.bincount(rk[hubA]))
# (a) 7 legs by u
legs_u = [[R1[(u, v)] for v in range(1, 8)] for u in range(1, 8)]
Sa = Svec(star_from_legs(legs_u))
print("(a) hub={rank!=1}, 7 legs by left factor u   S1,S2,S3 =", Sa)
# (b) 7 legs by v (transpose image of (a))
legs_v = [[R1[(u, v)] for u in range(1, 8)] for v in range(1, 8)]
Sb = Svec(star_from_legs(legs_v))
print("(b) hub={rank!=1}, 7 legs by right factor v  S1,S2,S3 =", Sb)
# (c) 3 legs of 16/16/17 (split the 49 rank-1 by a coarse invariant)
lab = np.zeros(K, dtype=int)
for i, (u, v) in enumerate(itertools.product(range(1, 8), repeat=2)):
    lab[R1[(u, v)]] = 1 + (i % 3)
Sc = Svec(lab)
print("(c) hub={rank!=1}, 3 legs of 49/3 (spread)   S1,S2,S3 =", Sc)
# (d) hub = rank <= 1, legs = 7 by something of rank-2/3
hubD = [m for m in range(K) if rk[m] <= 1]
print("hub rank<=1:", len(hubD))
lab = np.zeros(K, dtype=int)
for m in range(K):
    if rk[m] >= 2: lab[m] = 1 + (m % 7)
print("(d) hub={rank<=1}, 7 legs by m mod 7       S1,S2,S3 =", Svec(lab))
# (e) hub = all matrices with a zero row
lab = np.zeros(K, dtype=int)
def rows(m): return [(m >> (3*i)) & 7 for i in range(3)]
for m in range(K):
    if 0 in rows(m): lab[m] = 0
    else: lab[m] = 1 + (rows(m)[0] % 7)
print("(e) hub={zero row}, 7 legs by first row     S1,S2,S3 =", Svec(lab))
print("    hub size", int((lab == 0).sum()))
