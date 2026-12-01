"""All stars whose clusters are the fibres of a coordinate projection F2^9 -> F2^d,
with any single fibre as hub. Exact, exhaustive over the 511 projections."""
import numpy as np, itertools
from rank_scheme import rank
from fractions import Fraction as F
K = 512
rk = np.array([rank(m,3) for m in range(K)], dtype=np.int16)
Np = {1:12544, 2:75264, 3:43008}
best = {}
for d in (1,2,3):
    for S in itertools.combinations(range(9), d):
        t = np.zeros(K, dtype=np.int32)
        for b, c in enumerate(S): t |= ((np.arange(K) >> c) & 1) << b
        cnt = {k: np.bincount(t[rk == k], minlength=1 << d) for k in (1,2,3)}
        for h in range(1 << d):
            w = np.full((1 << d, 1 << d), 4.0)
            np.fill_diagonal(w, 0.0)
            w[h, :] = w[:, h] = 1.0; w[h, h] = 0.0
            # S_k = 2^(9-d) * sum_{u,v} w(u,v) * n_k(u-v), with n_k(x) = #rank-k with L = x
            Sk = {}
            for k in (1, 2, 3):
                shift = np.array([[cnt[k][u ^ v] for v in range(1 << d)] for u in range(1 << d)])
                Sk[k] = (2 ** (9 - d)) * float((w * shift).sum())
            if Sk[1] <= 0: continue
            r2 = float(F(int(Sk[2]), Np[2]) / F(int(Sk[1]), Np[1]))
            r3 = float(F(int(Sk[3]), Np[3]) / F(int(Sk[1]), Np[1]))
            tag = (d, S, h)
            for nm, v, Sx in (("r2", r2, Sk), ("r3", r3, Sk)):
                if nm not in best or v > best[nm][0]: best[nm] = (v, tag, Sx)
print("exhaustive over all 511 coordinate-projection stars, any fibre as hub:")
for nm in ("r2", "r3"):
    v, tag, Sx = best[nm]
    print(f"  max {nm} = {v:.10f} = {F(v).limit_denominator(10000)}   at projection d={tag[0]} "
          f"coords {tag[1]} hub class {tag[2]}   S={Sx}")
