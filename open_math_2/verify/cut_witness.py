"""Direct verification of the single-entry cut witness, plus a hard anneal over general cuts."""
import numpy as np, random, math
from rank_scheme import rank
from fractions import Fraction as F
K = 512
rk = np.array([rank(m,3) for m in range(K)], dtype=np.int16)
X = np.arange(K); Rp = rk[X[:,None]^X[None,:]]
Np = {1:12544, 2:75264, 3:43008}
iu = np.triu_indices(K,1); pi, pj, pr = iu[0], iu[1], Rp[iu]

def S_of_cut(mask):
    cross = mask[pi] != mask[pj]
    return {k: int(cross[pr==k].sum()) for k in (1,2,3)}

# the single-coordinate cuts
for c in range(9):
    mask = ((np.arange(K) >> c) & 1).astype(bool)
    S = S_of_cut(mask)
    print(f"cut X[{c}] : S = {S}   S2/S1 = {F(S[2],S[1])}   S3/S1 = {F(S[3],S[1])}")
print()
best = {}
for c in range(9):
    mask = ((np.arange(K) >> c) & 1).astype(bool)
    S = S_of_cut(mask)
    for k in (2,3):
        r = float(F(S[k], Np[k]) / F(S[1], Np[1]))
        if k not in best or r > best[k][0]: best[k] = (r, c, S)
for k in (2,3):
    print(f"best single-entry cut: r{k} = {best[k][0]:.10f} = {F(best[k][0]).limit_denominator(1000)}  (bit {best[k][1]})")

# ---- anneal over arbitrary cuts
def anneal_cut(iters, seed, T0=0.4, target=2):
    rng = random.Random(seed)
    mask = np.zeros(K, dtype=bool)
    S = S_of_cut(mask)
    def sc(S): return (S[target]/Np[target])/(S[1]/Np[1]) if S[1] else 0
    b = (sc(S), mask.copy(), dict(S))
    for it in range(iters):
        T = T0*(1-it/iters)+1e-7
        x = rng.randrange(K)
        old = mask[x]; mask[x] = not old
        S2 = S_of_cut(mask)
        a, c0 = sc(S2), sc(S)
        if S2[1] and (a >= c0 or rng.random() < math.exp((a-c0)/max(T,1e-9))):
            S = S2
            if a > b[0]: b = (a, mask.copy(), dict(S2))
        else:
            mask[x] = old
    return b

for target in (2,3):
    bb = None
    for seed in range(4):
        r = anneal_cut(40000, seed, target=target)
        if bb is None or r[0] > bb[0]: bb = r
    print(f"anneal over general cuts, target r{target}: {bb[0]:.6f}  S={bb[2]}  cluster sizes {int(bb[1].sum())}/{int((~bb[1]).sum())}")
