"""Is there a TREE with Q(d) < 0?  Build one containing the dangerous pair."""
import numpy as np, itertools
from rank_scheme import rank
K = 512
rk = np.array([rank(m, 3) for m in range(K)], dtype=np.int16)
X = np.arange(K); Rp = rk[X[:, None] ^ X[None, :]]
C = (9 * (Rp == 1) - (Rp == 2)).astype(np.int64)   # kernel A
iu = np.triu_indices(K, 1); ii, jj = iu[0], iu[1]

S = np.where(rk == 2)[0]                 # 294 rank-2 matrices
R = np.where(rk != 2)[0]; R = R[R != 0]  # the rest: 217 points, excludes 0
print("|S| =", len(S), " |rest| =", len(R), " 0 in S?", 0 in S)

def treeQ(a, b, c, d):
    """star-of-stars: root r; rest-leaves weight a; subtree S via weight b; S-leaves weight c; leaf {0} weight d"""
    D = np.zeros((K, K))
    pos = np.zeros(K)
    # handle leaves: 0 at distance d from r; rest at a; S-points at b + c
    for x in range(K):
        if x == 0: pos[x] = d
        elif rk[x] == 2: pos[x] = b + c
        else: pos[x] = a
    # pairwise distance: if both in S, 2c ; else |pos_x - pos_y| with the caveat that
    # two distinct rest leaves are 2a apart, stated directly:
    for i in range(K):
        for j in range(i+1, K):
            if rk[i] == 2 and rk[j] == 2: v = 2*c
            elif rk[i] == 2 or rk[j] == 2: v = pos[i] + pos[j]
            else: v = pos[i] + pos[j]
            D[i, j] = D[j, i] = v
    return float((C[ii, jj] * D[ii, jj]**2).sum())

print("\nQ for unit weights (a,b,c,d = 1,1,1,1):", treeQ(1, 1, 1, 1))
best = None
rng = np.random.default_rng(0)
for _ in range(20000):
    w = rng.random(4) * 3 + 0.05
    v = treeQ(*w)
    if best is None or v < best[0]: best = (v, w.copy())
print("min over 20000 random weightings:", best[0], " at (a,b,c,d) =", np.round(best[1], 4))

# the exact 4x4 matrix of pair values for these four edge types
labels = ["rest-leaf(a)", "e1: S(b)", "S-leaf(c)", "e2: {0}(d)"]
print("\nedge counts: rest leaves =", len(R), " S leaves =", len(S))
