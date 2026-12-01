# SCRIPT: Codex_parity_mean_v1
# Kill a claimed uniform improvement if classwise distinct-label mixtures realize the same constant-gap obstruction.
from fractions import Fraction
from math import ceil
from random import Random
rng=Random(30)
def label_min(count, residue):
    return count*(count-1)+(2 if residue==0 else 1)*count

def prefixes(k,mask):
    ranks=list(range(1,k))
    odd=[((mask^(mask>>r)) % (1<<(k-r))).bit_count() for r in ranks]
    return [[k-r-o for r,o in zip(ranks,odd)],odd]

def cert(k,mask,gmod):
    ds=(k-1)*gmod%2
    if ((mask^(mask>>(k-1)))&1)!=ds: return None
    bound=1
    classes=prefixes(k,mask)
    for p,counts in enumerate(classes):
        n=R=0
        for r,c in enumerate(counts,1):
            n+=c
            R+=c*r
            if R: bound=max(bound,(label_min(n,p)+R-1)//R)
        n=R=0
        for z,c in enumerate(reversed(counts)):
            n+=c
            R+=c*z
            val=label_min(n,(ds+1-p)%2)-n
            if R: bound=max(bound,(val+R-1)//R)
            else: assert val<=0
    return bound+(bound-gmod)%2

def verify(k,mask,G):
    D=(k-1)*G
    for p,counts in enumerate(prefixes(k,mask)):
        n=sum(counts)
        assert n<=(D+(p==1))//2
        running=0
        for i,v in enumerate((G*r for r,c in enumerate(counts,1) for _ in range(c)),1):
            running+=v
            assert running>=label_min(i,p)
        running=0
        for i,v in enumerate((1+G*z for z,c in enumerate(reversed(counts)) for _ in range(c)),1):
            running+=v
            assert running>=label_min(i,(D+1-p)%2)
    assert D%2==((mask^(mask>>(k-1)))&1)

for k in [8,16,32,64,128,256,512,1024]:
    best=None
    for trial in range(64):
        bits=rng.getrandbits(k-1)<<1
        for gm in (0,1):
            if (G:=cert(k,bits,gm)) is not None:
                if best is None or G<best[0]: best=(G,bits)
    G,bits=best
    verify(k,bits,G)
    D=(k-1)*G
    print(k,G,D,k*k-D,hex(bits))
