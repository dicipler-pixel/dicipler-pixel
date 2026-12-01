# SCRIPT: Codex_flux_rank_spread_v1
# Kill a deterministic flat-mean interpretation if genuine rulers average to the same means.
# Reject the spread inequality if any standard Sidon control violates it.
from fractions import Fraction as F
from itertools import combinations
import MEETING_01_Codex_v1 as base

old = base.measure
def measure(name, family, marks):
    k = len(marks)
    assert len({b-a for a,b in combinations(marks,2)}) == k*(k-1)//2
    mean_i = F(k-1,2)
    mean_a = F(sum(marks),k)
    slope = sum((i-mean_i)*(a-mean_a) for i,a in enumerate(marks))/sum((i-mean_i)**2 for i in range(k))
    res = [a-mean_a-slope*(i-mean_i) for i,a in enumerate(marks)]
    observed = sum(t*t for t in res)
    floor = F((k-1)*(k-2)*(k+1),48)
    assert observed >= floor
    print('spread',name,k,observed,floor)
    return old(name,family,marks)

if __name__ == '__main__':
    base.measure = measure
    base.main()
    actual = [(0,1,3,7,12),(0,5,9,11,12)]
    assert all(len({b-a for a,b in combinations(v,2)})==10 for v in actual)
    assert all(F(sum(v[j]-v[i] for v in actual),2)==3*(j-i) for i,j in combinations(range(5),2))
    print('witness',actual,'all 10 mean spans equal the corresponding spans of the flat ruler')
