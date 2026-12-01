"""The 3x3 rank scheme: counts, spectra by character sums, and star metrics."""
import numpy as np, itertools
from rank_scheme import rank

N = 3
K = 512
rk = np.array([rank(m, N) for m in range(K)], dtype=np.int16)
print("rank counts 1,49,294,168 ->", np.bincount(rk))
R = rk[np.arange(K)[:, None] ^ np.arange(K)[None, :]]
Npairs = {k: int((R == k).sum() // 2) for k in range(4)}
print("unordered pairs by rank difference:", Npairs, " total", sum(Npairs.values()), "= C(512,2) =", K*(K-1)//2)

# ---- spectra of the rank-k graphs, exactly, by character sums
# eigenvalue of the rank-k Cayley graph at character W is sum_{rank X = k} (-1)^{<W,X>}
def inner(a, b):
    # tr(a^T b) mod 2 for 3x3 bitmatrices
    s = 0
    for i in range(3):
        for j in range(3):
            s ^= ((a >> (3*i+j)) & 1) & ((b >> (3*i+j)) & 1)
    return s
chars = np.array([[(-1)**inner(W, X) for X in range(K)] for W in range(K)], dtype=np.int32)
for k in (1, 2, 3):
    ev = chars[:, rk == k].sum(axis=1)
    print(f"rank-{k} graph spectrum (eigenvalue: multiplicity):",
          {int(v): int((ev == v).sum()) for v in sorted(set(ev.tolist()), reverse=True)})
np.save("chars.npy", chars); np.save("rk.npy", rk)
