"""The pair-of-cuts check, done right: only LAMINAR pairs arise as edges of a tree.

Tree metric: d = sum over edges e of w_e * 1_e (w_e >= 0), so
   Q(d) = sum_{e,f} w_e w_f Q(e,f),
and any two edges of a tree have laminar cuts (one of S^T, S&T^c, S^c&T, S^c&T^c empty).
So Q >= 0 on trees follows from Q(e,f) >= 0 on laminar pairs.
"""
import numpy as np, random
from rank_scheme import rank
K = 512
rk = np.array([rank(m, 3) for m in range(K)], dtype=np.int16)
X = np.arange(K); Rp = rk[X[:, None] ^ X[None, :]]
CH = np.load("chars.npy").astype(np.int64)
C = {1: (9 * (Rp == 1) - (Rp == 2)).astype(np.int64), 2: (6 * (Rp == 1) - (Rp == 3)).astype(np.int64)}
rowsum = {j: int(C[j][0].sum()) for j in C}

def q(j, u):
    u = np.asarray(u, dtype=np.int64)
    return rowsum[j] * int(u.sum()) - int(u @ C[j] @ u)

def qc(j, u):
    uh = CH @ np.asarray(u, dtype=np.int64)
    return (128 * int((uh[rk == 2] ** 2).sum()) + (224 if j == 1 else 160) * int((uh[rk == 3] ** 2).sum())) // 512

def laminar(a, b):
    """a, b boolean masks; laminar iff one of the four cells is empty"""
    return (not (a & b).any()) or (not (a & ~b).any()) or (not (~a & b).any()) or (not (~a & ~b).any())

def Q_pair(j, u, v, w):
    """Q(e,f) for cuts with indicators u,v and symmetric-difference indicator w"""
    return (q(j, u) + q(j, v) - q(j, w)) // 2

cut = {f: np.array([bin(f & m).count('1') & 1 for m in range(K)]) for f in range(512)}
lin = {f: cut[f].astype(bool) for f in range(512)}
qv = {j: {f: qc(j, cut[f]) for f in range(512)} for j in (1, 2)}
print("q on the 512 linear cuts, kernel A: distinct values", sorted(set(qv[1].values()))[:6], "...")
print("   number of linear cuts with q = 0:", sum(1 for f in qv[1] if qv[1][f] == 0))

print("\n[1] ALL laminar pairs of linear cuts, exhaustive")
for j in (1, 2):
    viol = 0; mn = 10**9; cnt = 0
    for f in range(512):
        for g in range(f, 512):
            if not laminar(lin[f], lin[g]): continue
            cnt += 1
            val = (qv[j][f] + qv[j][g] - qv[j][f ^ g]) // 2   # q(complement)=q, so xor is fine
            mn = min(mn, val)
            if val < 0: viol += 1
    print(f"    kernel {j}: laminar pairs {cnt}, violations {viol}, min {mn}")

print("\n[2] random laminar pairs of general subsets (nested / disjoint)")
rng = random.Random(5); viol = 0; mn = 10**9
for _ in range(2000):
    u = np.array([rng.randrange(2) for _ in range(K)], dtype=np.int64)
    kind = rng.randrange(2)
    if kind == 0:                                  # disjoint
        keep = np.array([rng.randrange(2) for _ in range(K)])
        v = u * 0 + (np.array([rng.randrange(2) for _ in range(K)])) * (1 - u)
    else:                                          # nested: v <= u
        v = u * np.array([rng.randrange(2) for _ in range(K)])
    w = np.abs(u - v)
    for j in (1, 2):
        val = Q_pair(j, u, v, w); mn = min(mn, val)
        if val < 0: viol += 1
print("    violations:", viol, " min:", mn)

print("\n[3] tree metrics, built explicitly, 300 random weighted trees")
iu = np.triu_indices(K, 1); ii, jj = iu[0], iu[1]
def tree_metric_cuts(rng):
    """random tree on a random subset of the 512 points: list of (cut indicator, weight)"""
    pts = rng.sample(range(K), rng.randrange(3, 12))
    edges = []
    for i in range(1, len(pts)):
        edges.append((pts[i], pts[rng.randrange(i)], 0.2 + rng.random()))
    # each edge gives the cut separating that subtree
    adj = {p: [] for p in pts}
    for a, b, w in edges:
        adj[a].append((b, w)); adj[b].append((a, w))
    out = []
    for idx, (a, b, w) in enumerate(edges):
        # bfs from a without crossing (a,b)
        seen = {a}; st = [a]
        while st:
            x = st.pop()
            for y, _ in adj[x]:
                if (x, y) in ((a, b), (b, a)) or y in seen: continue
                seen.add(y); st.append(y)
        mask = np.zeros(K, dtype=bool); mask[list(seen)] = True
        out.append((mask, w))
    return out
worst = 10**9; bad = 0
for _ in range(300):
    T = tree_metric_cuts(rng)
    for j in (1, 2):
        tot = 0
        for (m1, w1) in T:
            for (m2, w2) in T:
                u = m1.astype(np.int64); v = m2.astype(np.int64)
                w = (u != v).astype(np.int64)
                tot += w1 * w2 * Q_pair(j, u, v, w)
        worst = min(worst, tot)
        if tot < 0: bad += 1
print("    negative Q(d) over 300 random weighted trees x 2 kernels:", bad, " min:", worst)
