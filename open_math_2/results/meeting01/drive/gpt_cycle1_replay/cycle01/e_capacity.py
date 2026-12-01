# SCRIPT: CODEX_CYCLE_E_CAPACITY
"""Standard-library exact replay. Run from any directory; --input overrides packet.
All integer widths 1..D+1 checked via sorted-prefix dominance, including the last.
Cut offsets refer to the sorted supplied ruler. Results always use the original window.
Kill: reject a proposed upper bound if the independent unordered-sum test disagrees.
"""
from argparse import ArgumentParser
from collections import Counter
from itertools import combinations, combinations_with_replacement
from math import isqrt
from pathlib import Path
import json

def pairs(A):
    return [b-a for a,b in combinations(sorted(A),2)]

def sums_legal(A):
    k=len(A)
    return len({a+b for a,b in combinations_with_replacement(A,2)})==k*(k+1)//2

def measure(name, view, D, A, left=0):
    W=set(range(left,left+D+1)); A=tuple(sorted(A))
    assert set(A)<=W and sums_legal(A)
    used=set(pairs(A)); holes=sorted(set(range(1,D+1))-used)
    costs={v:tuple(abs(v-a) for a in A) for v in sorted(W-set(A))}
    costs={v:c for v,c in costs.items() if len(set(c))==len(A) and used.isdisjoint(c)}
    U=sorted(costs); assert len(U)<=16
    good={0}; edges=[]; poly=Counter(); best=(); graph=prefix=combined=0
    for r in range(1+len(U)):
        for idx in combinations(range(len(U)),r):
            S=tuple(U[i] for i in idx); mask=sum(1<<i for i in idx)
            if mask==0: poly[0]=1; continue
            # A clique in the allowed pair graph might violate higher edges.
            pairgood=not any(e.bit_count()==2 and mask&e==e for e in edges)
            # Only additions' distances consume a hole; charge each separately.
            need=sorted([d for v in S for d in costs[v]]+pairs(S))
            rankok=len(need)<=len(holes) and all(d>=h for d,h in zip(need,holes))
            if rankok:prefix=max(prefix,r)
            legal=used.isdisjoint(need) and len(need)==len(set(need))
            if r==2 and legal:graph=max(graph,r)
            if r==2 and not legal:pairgood=False
            if r!=2 and pairgood:graph=max(graph,r)
            if pairgood and rankok:combined=max(combined,r)
            assert legal==sums_legal(A+S)
            if len(A)<=6:
                is_widthok=all(sum(d<w for d in need)<=sum(d<w for d in holes)
                               for w in range(1,D+2))
                assert rankok==is_widthok
            if legal:
                assert rankok and pairgood
                good.add(mask);poly[r]+=1
                if len(best)<r:best=S
            elif all(mask^(1<<i) in good for i in idx):
                assert 2<=r<=4
                edges.append(mask)
    assert all((mask in good)==all(mask & edge != edge for edge in edges) for mask in range(1<<len(U)))
    assert len(best)<=combined<=min(graph,prefix)
    return dict(name=name,view=view,N=D+1,s=len(A),floor=isqrt(D+1),
                q=len(U),cap=len(best),pair=graph,short=prefix,both=combined,
                c=[poly[j] for j in range(1+len(best))],witness=best,
                forbidden=[sum(x.bit_count()==r for x in edges) for r in (2,3,4)],
                edges=[[v for i,v in enumerate(U) if e>>i&1] for e in edges],
                candidates=U,seed=A)
def main():
    parser=ArgumentParser()
    parser.add_argument('--input',type=Path,default=Path(__file__).resolve().parent.parent/'meeting01_codex/RULERS_01.txt')
    args=parser.parse_args(); result=[]
    for line in args.input.read_text().splitlines():
        if not line.strip() or line.startswith('#'):continue
        n,k,D,vals=line.split();k,D=int(k),int(D)
        A=tuple(map(int,vals.split(',')));assert len(A)==k and A[0]==0 and A[-1]==D
        s=isqrt(D+1)
        result.append(measure(n,'full',D,A))
        for off in range(k-s+1):
            result.append(measure(n,'consecutive_'+str(off),D,A[off:off+s]))
        if s<k:
            assert 2<=s
            # Keep both endpoints and a consecutive interior block.
            for off in range(1,k-s+2) if s>2 else [1]:
                result.append(measure(n,'both_ends_'+str(off),D,(A[0],)+A[off:off+s-2]+(A[-1],)))
    for n,A,d,left in [('triple',(0,2),8,0),('P',(0,2,6),17,0),('Q',(0,4,6),17,0),
                     ('fourwall',(0,1),15,-5),('wrong_floor',(0,5),11,0),('floor_hole',(0,3,20,32,33),33,0),
                     ('hardA',(0,2,7,18,22,31),51,-10),('hardB',(0,2,15,20,24,31),51,-10)]:
        result.append(measure(n,'control',d,A,left))
    for z in result:print(json.dumps(z,separators=(',',':')))
if __name__=='__main__':main()
