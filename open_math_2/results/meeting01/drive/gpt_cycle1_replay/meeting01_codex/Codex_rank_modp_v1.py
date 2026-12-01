# SCRIPT: Codex_rank_modp_v1
# Kill a prize upper estimate derived solely from within-rank distinctness if ordered integer examples at quarter-power deficit satisfy it.
from math import isqrt
from collections import Counter
from itertools import combinations

def check(p):
    assert p%4 == 3 and all(p%i for i in range(2,isqrt(p)+1))
    g = p-isqrt(3*p)+2
    a = [i*g+i*i%p for i in range(p)]
    assert a[0] == 0 and a[-1] == (p-1)*g+1
    assert all(x<y for x,y in zip(a,a[1:]))
    for h in range(1,p):
        assert len({a[i+h]-a[i] for i in range(p-h)})==p-h
    copies=Counter(y-x for x,y in combinations(a,2))
    return p,g,a[-1],p*p-a[-1],sum(c-1 for c in copies.values()),min(y-x for x,y in zip(a,a[1:]))

print('k gap_slope D deficit excess_repetitions minimum_gap')
for p in (7,11,19,31,43,59,127,251,503,1019):
    print(*check(p))
