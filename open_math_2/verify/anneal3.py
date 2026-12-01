"""Local search over star metrics on the 512 3x3 matrices.

A star: hub (cluster 0) + m legs, d^2 = 1 hub-leg, 4 leg-leg.
Objective: maximise a ratio of the S_k (rank-k sums of d^2).
"""
import numpy as np, random, math
from rank_scheme import rank

N, K = 3, 512
rk = np.array([rank(m, N) for m in range(K)], dtype=np.int16)
X = np.arange(K)

def outer(u, v):
    m = 0
    for i in range(3):
        for j in range(3):
            if ((u >> i) & 1) and ((v >> j) & 1): m |= 1 << (3*i+j)
    return m
R1 = {(u, v): outer(u, v) for u in range(1, 8) for v in range(1, 8)}

W = {(0, 0): 0.0}
for c1 in range(9):
    for c2 in range(9):
        if c1 == 0 and c2 == 0: continue
        W[(c1, c2)] = 1.0 if (c1 == 0) != (c2 == 0) else (4.0 if c1 != c2 else 0.0)

def Svec(lab):
    a = np.asarray(lab)
    wmat = np.zeros((K, K))
    hub = a == 0
    wmat[np.ix_(hub, ~hub)] = 1.0
    wmat[np.ix_(~hub, hub)] = 1.0
    both = (a[:, None] > 0) & (a[None, :] > 0) & (a[:, None] != a[None, :])
    wmat[both] = 4.0
    R = rk[X[:, None] ^ X[None, :]]
    return np.array([0.5 * float(((R == k) * wmat).sum()) for k in (1, 2, 3)])

def anneal(lab0, m, iters=200000, obj="S2/S1", seed=0, T0=0.6):
    rng = random.Random(seed)
    lab = list(lab0); lab = np.array(lab)
    S = Svec(lab)
    def score(S):
        if obj == "S2/S1": return S[1] / S[0]
        if obj == "S3/S1": return S[2] / S[0]
        if obj == "S3/S2": return S[2] / S[1]
        if obj == "mix":   return (S[1] + S[2]) / S[0]
    best = (score(S), lab.copy(), S.copy())
    for it in range(iters):
        T = T0 * (1 - it / iters) + 1e-4
        x = rng.randrange(K)
        c = lab[x]
        c2 = rng.randrange(m + 1)
        if c2 == c: continue
        vecw = np.array([W[(c2, lab[y])] - W[(c, lab[y])] for y in range(K)]) if False else None
        w_old = np.where(lab == 0, W[(c, 0)] if c else 0.0, 0.0)  # unused
        # incremental: delta of each S_k
        labx = lab.copy(); labx[x] = c2
        d = np.array([W[(c2, lab[y])] - W[(c, lab[y])] for y in range(K) if y != x])
        kod = rk[x ^ np.array([y for y in range(K) if y != x])]
        dS = np.array([float(d[kod == k].sum()) for k in (1, 2, 3)])
        Snew = S + dS
        if Snew[0] <= 0: continue
        sc, sc0 = score(Snew), score(S)
        if sc >= sc0 or rng.random() < math.exp((sc - sc0) / max(T, 1e-9)):
            lab, S = labx, Snew
            if sc > best[0]:
                best = (sc, lab.copy(), S.copy())
    return best

# seeds
def seed_legs_u():
    lab = np.zeros(K, dtype=int)
    for u in range(1, 8):
        for v in range(1, 8): lab[R1[(u, v)]] = u
    return lab          # hub = rank != 1 automatically (legs only cover rank-1)

for m in (2, 3, 7):
    if m == 7: lab0 = seed_legs_u()
    else:
        lab0 = np.zeros(K, dtype=int)
        for i, (u, v) in enumerate(sorted(R1)):
            lab0[R1[(u, v)]] = 1 + (i % m)
    for obj in ("S2/S1", "S3/S1"):
        sc, lab, S = anneal(lab0, m, iters=60000, obj=obj, seed=hash((m, obj)) % 1000)
        print(f"m={m} legs  obj={obj:6s}  best = {sc:.6f}   S = {S}   "
              f"hub size {int((lab==0).sum())}  leg sizes {sorted(np.bincount(lab[lab>0])[1:], reverse=True)[:8]}")
