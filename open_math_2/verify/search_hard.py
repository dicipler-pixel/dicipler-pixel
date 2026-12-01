"""Hard search for extremal tree metrics: stars with free hub size, plus general trees."""
import numpy as np, random, math, sys
from rank_scheme import rank
from fractions import Fraction as F

def setup(n):
    K = 1 << (n*n)
    rk = np.array([rank(m, n) for m in range(K)], dtype=np.int16)
    X = np.arange(K)
    Rp = rk[X[:, None] ^ X[None, :]]
    Np = {k: (K * int((rk == k).sum())) // 2 for k in range(1, n*n+1)}
    return K, rk, Rp, Np

def pairs(Rp, K):
    iu = np.triu_indices(K, 1)
    return iu[0], iu[1], Rp[iu]

def S_from_lab(lab, pi, pj, pr, n):
    w = np.where((lab[pi] == 0) != (lab[pj] == 0), 1.0,
        np.where(lab[pi] != lab[pj], 4.0, 0.0))
    return {k: float(w[pr == k].sum()) for k in range(1, n*n+1)}

def ratios(S, Np, n):
    return {k: float(F(int(round(S[k])), Np[k]) / F(int(round(S[1])), Np[1]))
            for k in range(2, n*n+1) if Np[k] > 0}

def rand_tree_metric(K, rng):
    """random weighted tree on a random subset of K points, d = tree distance"""
    import itertools
    # random binary tree over K leaves via iterative joining with random weights
    nodes = [(i,) for i in range(K)]
    d = np.zeros((K, K))
    while len(nodes) > 1:
        a = rng.randrange(len(nodes)); A = nodes.pop(a)
        b = rng.randrange(len(nodes)); B = nodes.pop(b)
        wt = 1 + rng.random()*3
        for x in A:
            for y in B: d[x, y] = d[y, x] = d[x, y] + wt if False else d[x, y]
        nodes.append(A + B)
    return None

def random_tree_pairs(K, rng):
    """Build a uniformly random labelled tree (Pruefer) with iid Exp weights, return distance matrix."""
    if K == 1: return np.zeros((1,1))
    seq = [rng.randrange(K) for _ in range(K-2)]
    deg = [1]*K
    for s in seq: deg[s] += 1
    edges = []
    import heapq
    leaves = [i for i in range(K) if deg[i] == 1]
    heapq.heapify(leaves)
    for s in seq:
        leaf = heapq.heappop(leaves)
        edges.append((leaf, s)); deg[leaf] -= 1; deg[s] -= 1
        if deg[s] == 1: heapq.heappush(leaves, s)
    u, v = [i for i in range(K) if deg[i] == 1][:2]
    edges.append((u, v))
    w = [rng.expovariate(1.0) for _ in edges]
    # BFS distance matrix
    adj = [[] for _ in range(K)]
    for (a, b), ww in zip(edges, w):
        adj[a].append((b, ww)); adj[b].append((a, ww))
    D = np.zeros((K, K))
    for s in range(K):
        dist = [-1.0]*K; dist[s] = 0.0; st = [s]
        while st:
            x = st.pop()
            for y, ww in adj[x]:
                if dist[y] < 0:
                    dist[y] = dist[x] + ww; st.append(y)
        D[s] = dist
    return D

def S_from_tree(D, Rp, K, n):
    iu = np.triu_indices(K, 1)
    d2 = (D[iu] ** 2)
    pr = Rp[iu]
    return {k: float(d2[pr == k].sum()) for k in range(1, n*n+1)}

if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    K, rk, Rp, Np = setup(n)
    print(f"n={n} K={K} pairs N={Np}")
    rng = random.Random(0)
    best = {}
    for trial in range(int(sys.argv[2]) if len(sys.argv)>2 else 60):
        D = random_tree_pairs(K, rng)
        S = S_from_tree(D, Rp, K, n)
        if S[1] <= 0: continue
        r = ratios(S, Np, n)
        for k, v in r.items():
            if k not in best or v > best[k][0]:
                best[k] = (v, dict(S))
    for k in sorted(best):
        print(f"  random trees: max r{k} = {best[k][0]:.6f}   (S = {best[k][1]})")
