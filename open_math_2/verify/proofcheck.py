"""Two decisive checks before writing any proof down.

(1) Is the laminar inequality true at all?
    A = rank-2 matrices, B = {0}.  Disjoint, so laminar.  Is q(A u B) <= q(A) + q(B)?
(2) Does the strong form hold: for a tree metric d, is chi^T (d^2) chi <= 0 for every
    nontrivial character chi?  If yes, the bound follows from the spectral decomposition.
"""
import numpy as np
from rank_scheme import rank
K = 512
rk = np.array([rank(m, 3) for m in range(K)], dtype=np.int16)
X = np.arange(K); Rp = rk[X[:, None] ^ X[None, :]]
CH = np.load("chars.npy").astype(np.int64)
C = {1: (9*(Rp==1) - (Rp==2)).astype(np.int64), 2: (6*(Rp==1) - (Rp==3)).astype(np.int64)}
rowsum = {j: int(C[j][0].sum()) for j in C}

def q(j, u):
    u = np.asarray(u, dtype=np.int64)
    return rowsum[j]*int(u.sum()) - int(u @ C[j] @ u)

A = (rk == 2).astype(np.int64)          # 294 rank-2 matrices
B = np.zeros(K, dtype=np.int64); B[0] = 1   # {0}
U = np.minimum(1, A + B)
print("(1) laminar check, A = rank-2 set, B = {0}, disjoint:", int((A*B).sum()) == 0)
for j in (1, 2):
    print(f"    kernel {j}: q(A u B) = {q(j,U)}   q(A)+q(B) = {q(j,A)+q(j,B)}   "
          f"{'HOLDS' if q(j,U) <= q(j,A)+q(j,B) else 'FAILS'}")

# ---- (2) characters vs tree metrics
def tree_dist(edges, n=K):
    adj = {}
    for p, c, w in edges:
        adj.setdefault(p, []).append((c, w)); adj.setdefault(c, []).append((p, w))
    D = np.zeros((K, K))
    for s in range(K):
        dist = {s: 0.0}; st = [s]
        while st:
            x = st.pop()
            for y, w in adj.get(x, []):
                if y not in dist: dist[y] = dist[x] + w; st.append(y)
        for t in range(K): D[s][t] = dist[t]
    return D

S2 = list(np.where(rk == 2)[0]); rest = [x for x in range(K) if rk[x] != 2 and x != 0]
edges = [(0, 512, 1)] + [(x, 512, 1) for x in rest] + [(513, 512, 1)] + [(x, 513, 1) for x in S2]
for name, E in (("adversarial tree", edges),):
    D = tree_dist(E); D2 = D*D
    forms = CH @ D2 @ CH.T
    diag = np.diag(forms)
    nz = diag[1:]
    print(f"(2) {name}: chi^T d^2 chi over the 511 nontrivial characters: max = {nz.max():.6g}, "
          f"min = {nz.min():.6g}, positives = {int((nz > 1e-9).sum())}")

import random
rng = random.Random(3)
worst = -1e18; bad = 0
for t in range(6):
    E = [(i, rng.randrange(i), 1 + rng.random()) for i in range(1, K)]
    D = tree_dist(E); D2 = D*D
    diag = np.diag(CH @ D2 @ CH.T)[1:]
    worst = max(worst, diag.max()); bad += int((diag > 1e-9).sum())
print(f"(2) 6 random spanning trees: largest chi^T d^2 chi = {worst:.6g}, positive entries = {bad}")
