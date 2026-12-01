"""Structured star families on the 512 3x3 matrices; ratios r_k = (S_k/N_k)/(S_1/N_1)."""
import numpy as np, itertools
from rank_scheme import rank

N, K = 3, 512
rk = np.array([rank(m, N) for m in range(K)], dtype=np.int16)
X = np.arange(K)
Rp = rk[X[:, None] ^ X[None, :]]
Np = {k: (K * int((rk == k).sum())) // 2 for k in (1, 2, 3)}
print("pairs N1,N2,N3 =", Np)

def out3(u, v):
    m = 0
    for i in range(3):
        for j in range(3):
            if ((u >> i) & 1) and ((v >> j) & 1): m |= 1 << (3*i+j)
    return m
R1u = {u: [out3(u, v) for v in range(1, 8)] for u in range(1, 8)}
R1v = {v: [out3(u, v) for u in range(1, 8)] for v in range(1, 8)}

def rows(m): return [(m >> (3*i)) & 7 for i in range(3)]
def cols(m): return [(m >> i) & 1 | (((m >> (3+i)) & 1) << 1) | (((m >> (6+i)) & 1) << 2) for i in range(3)]

def Svec(lab):
    a = np.asarray(lab, dtype=np.int16)
    hub = a == 0
    w = np.zeros((K, K))
    w[np.ix_(hub, ~hub)] = 1.0
    w[np.ix_(~hub, hub)] = 1.0
    w[(a[:, None] > 0) & (a[None, :] > 0) & (a[:, None] != a[None, :])] = 4.0
    return np.array([0.5 * float(((Rp == k) * w).sum()) for k in (1, 2, 3)])

def ratios(S):
    return tuple(float(S[k-1] / Np[k] / (S[0] / Np[1])) for k in (2, 3))

hubs = {
 "rank!=1":     [m for m in range(K) if rk[m] != 1],
 "rank<=1":     [m for m in range(K) if rk[m] <= 1],
 "rank==2":     [m for m in range(K) if rk[m] == 2],
 "rank==3":     [m for m in range(K) if rk[m] == 3],
 "singular":    [m for m in range(K) if rk[m] <= 2],
 "zero row":    [m for m in range(K) if 0 in rows(m)],
 "zero col":    [m for m in range(K) if 0 in cols(m)],
 "zero row|col":[m for m in range(K) if 0 in rows(m) or 0 in cols(m)],
 "first row 0": [m for m in range(K) if rows(m)[0] == 0],
 "trace 0":     [m for m in range(K) if (m & 1) ^ ((m >> 4) & 1) ^ ((m >> 8) & 1) == 0],
 "zero diag":   [m for m in range(K) if (m & 1) == (m >> 4 & 1) == (m >> 8 & 1) == 0],
}
legfns = {
 "first row (7)":      lambda m: rows(m)[0] if rows(m)[0] else 0,
 "second row (7)":     lambda m: rows(m)[1] if rows(m)[1] else 0,
 "third row (7)":      lambda m: rows(m)[2] if rows(m)[2] else 0,
 "first col (7)":      lambda m: cols(m)[0] if cols(m)[0] else 0,
 "rank (3)":           lambda m: rk[m] if rk[m] else 0,
 "second row mod 3":   lambda m: 1 + rows(m)[1] % 3,
 "u-class of rank-1":  lambda m: next((u for u in range(1, 8) if m in R1u[u]), 0),
 "v-class of rank-1":  lambda m: next((v for v in range(1, 8) if m in R1v[v]), 0),
 "m mod 7":            lambda m: 1 + m % 7,
 "row1+row2 (7)":      lambda m: (rows(m)[0] ^ rows(m)[1]) if (rows(m)[0] ^ rows(m)[1]) else 0,
}
res = []
for hn, H in hubs.items():
    hset = set(H)
    for ln, f in legfns.items():
        lab = np.array([0 if m in hset else f(m) for m in range(K)])
        if lab.max() > 0:
            S = Svec(lab); r2, r3 = ratios(S)
            res.append((r2, r3, hn, ln, len(H), S))
for r2, r3, hn, ln, h, S in sorted(res, key=lambda t: -(t[0] + t[1]))[:14]:
    print(f"r2={r2:7.4f} r3={r3:7.4f}  hub={hn:12s}({h:3d})  legs={ln:20s} S={S}")
