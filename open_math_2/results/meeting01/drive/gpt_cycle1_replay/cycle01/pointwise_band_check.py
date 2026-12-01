# SCRIPT: pointwise_band_check
"""Independent checks. Positive witnesses: compute exact arrays directly. Small cases: flat combinations including both orientations, all D tested after elementary lower bound."""
from pathlib import Path
from itertools import combinations, accumulate
from collections import defaultdict
import argparse

def check(a,b):
    D=a[-1];ranks=defaultdict(list);allvals=[]
    for i,j in combinations(range(len(a)),2):
        d=a[j]-a[i]
        ranks[d].append(j-i);allvals.append(d)
    for li in ranks.values():
        r=sorted(li)
        if any(y-x<=b for x,y in zip(r,r[1:])):return False
    for z in [allvals, [D+1-v for v in allvals]]:
        if any(s<m*(m+1)//2 for m,s in enumerate(accumulate(sorted(z)),1)):return False
    return True

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--brute-through',type=int,default=0)
    args=parser.parse_args()
    for p in sorted(Path(__file__).parent.glob('pointwise_min_[0-9]*_[12].out')):
        rows=[row.split() for row in p.read_text().splitlines()]
        if not rows or rows[-1][3]!='FEASIBLE':continue
        k,b,D=map(int,rows[-1][:3]);a=list(map(int,rows[-1][6:]))
        assert len(a)==k and a[0]==0 and a[-1]==D and all(x<y for x,y in zip(a,a[1:]))
        assert check(a,b)
        table={int(r[2]):r[3]=='FEASIBLE' for r in rows}
        assert list(table)==list(range(min(table),D+1))
        # Optional expensive independent search with no shared pruning code.
        if k<=args.brute_through:
            for d,reported in table.items():
                feasible=any(check((0,*sub,d),b) for sub in combinations(range(1,d),k-2))
                assert feasible==reported
        spans=[y-x for x,y in combinations(a,2)]
        print(k,b,D,len(spans)-len(set(spans)), 'witness and contiguous diameter log passed')
if __name__=='__main__':main()
