# SCRIPT: hidden_rectangle
# Kill universal single-mark-conditioned support recognition if every sample is non-Sidon and all one-mark conditional slot loads are <=1.
from itertools import product,combinations
from collections import Counter,defaultdict
from fractions import Fraction as F
def run(q):
    scale=2*q+1
    atoms=[]
    for u,v,w in product(range(q),repeat=3):
        z=v+w-u
        if 0<=z<q:atoms.append((0,10*scale+u,12*scale+v,17*scale+w,19*scale+z,50*scale))
    counts=[Counter(y-x for x,y in combinations(a,2)) for a in atoms]
    assert all(max(c.values())>=2 for c in counts)
    for depth in range(3):
        groups=defaultdict(list)
        for j,a in enumerate(atoms):
            for ids in combinations(range(1,5),depth):
                groups[ids,tuple(a[i] for i in ids)].append(j)
        maxload=F(0);dupmax=F(0); arg=None
        for key,ids in groups.items():
            c=sum((counts[i] for i in ids),Counter())
            for d,n in c.items():
                load=F(n,len(ids));maxload=max(maxload,load)
                if min(abs(d-base*scale) for base in (2,7))<=q-1 and load>dupmax:dupmax=load;arg=key,d
        print(q,len(atoms),depth,maxload,dupmax,arg)
        assert (maxload<=1)==(depth<2)
if __name__=='__main__':
    for q in [3,4,7]:run(q)
