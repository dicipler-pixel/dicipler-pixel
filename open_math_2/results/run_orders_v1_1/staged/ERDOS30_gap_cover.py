from collections import defaultdict
from functools import lru_cache
import sys
f=open(sys.argv[1])
ps=f.readline().strip().split()[1:]
targets=list(map(int,f.readline().split()[1:]))
group=defaultdict(list);misses=defaultdict(list)
for line in f:
    z,*args=line.split()
    if z=='total':
        print('input records',*args)
        break
    m=int(args[0]);group[z].append(m)
    if len(args)>1:misses[z].append(list(map(int,args[1:])))
def bits(m):
    while m:
        x=m&-m;yield x;m-=x
group["pooled"]=[m for rows in group.values() for m in rows]
for z,M in group.items():
    U=[]
    for m in sorted(set(M),key=int.bit_count):
        if not any(m&n==n for n in U):U.append(m)
    @lru_cache(None)
    def cover(ms,h):
        if not ms:return 0
        if h==0:return None
        chosen=0;lb=0
        for m in ms:
            if not m&chosen:
                chosen|=m;lb+=1
        if lb>h:return None
        r=ms[0]
        for v in sorted(bits(r),key=lambda v:-sum(bool(m&v) for m in ms)):
            ans=cover(tuple(m for m in ms if not m&v),h-1)
            if ans is not None:return ans|v
        return None
    for h in range(len(ps)+1):
        c=cover(tuple(U),h)
        if c is not None:
            assert all(c&m for m in M)
            print(z,len(M),[sum(bool(x&m) for m in M) for x in targets],h,[ps[v.bit_length()-1] for v in bits(c)], misses[z][:1],len(U))
            break
