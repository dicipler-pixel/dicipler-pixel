# SCRIPT: instruments
# Kill a proposed diameter charge if it only recognizes collisions already in a fixed input.
# Kill prime-as-equality if exact rulers give modular collisions. Kill order-free cap if reordering exceeds 32.
from collections import Counter,defaultdict
from itertools import combinations,permutations
from math import comb
from pathlib import Path
import sys,os,io,contextlib
home=Path(__file__).resolve().parents[1]/'meeting01_codex'
sys.path.insert(0,str(home))
import MEETING_01_Codex_v1 as ctrl

def measures(a):
    D=a[-1]; k=len(a)
    labels=defaultdict(list)
    buckets=[set() for _ in a]
    for i,j in combinations(range(k),2):
        d=a[j]-a[i]
        if 2*d<=D:
            labels[d].append(j-i); buckets[j-i].add(d)
    # Walsh sign bit cross term. No FFT, periodic wrapping, or rounding.
    same=walsh=cross=0
    for ranks in labels.values():
        same+=sum(comb(n,2) for n in Counter(ranks).values())
        cross+=comb(len(ranks),2)-sum(comb(n,2) for n in Counter(ranks).values())
        for bit in range((k-1).bit_length()):
            ones=sum(r>>bit&1 for r in ranks)
            walsh+=ones*(len(ranks)-ones)
    assert (walsh==0)==(cross==0)
    # Each residue set is the root set of the corresponding rank polynomial mod p.
    ps=[p for p in range(2,2*k+1) if all(p%i for i in range(2,int(p**.5)+1))]
    residues=[(p,[{d%p for d in B} for B in buckets]) for p in ps]
    complete=undecided=clashes=0
    for i in range(1,k-1):
        if not buckets[i] or not buckets[i+1]:continue
        if any(not sets[i]&sets[i+1] for _,sets in residues):
            complete+=1
            assert not buckets[i]&buckets[i+1]
        else:
            undecided+=1;clashes+=len(buckets[i]&buckets[i+1])
    return same,cross,walsh,complete,undecided,clashes

def gap_order():
    genuine=set()
    def extend(a,used):
        if len(a)==8:
            genuine.add(tuple(sorted(y-x for x,y in zip(a,a[1:]+(48,)))))
            return
        for x in range(a[-1]+1,48-(7-len(a))):
            ds=[x-y for y in a]+[48-x]
            if len(set(ds))==len(ds) and not used.intersection(ds):
                extend(a+(x,),used|set(ds))
    extend((0,),{48})
    maxL=0;example=None
    # Rearrangement gives the maximum over every gap permutation exactly.
    for gaps in sorted(genuine):
        val=2*sum(gaps[-2:])+sum(gaps[-4:-2])
        if val>maxL:maxL=val;example=gaps
    print('gap_multisets',len(genuine),'orders_max',maxL,'example',example)
    assert maxL>32

def main():
    os.chdir(home); data=[]
    old=ctrl.measure
    def save(n,f,a):
        data.append((n,a));return old(n,f,a)
    ctrl.measure=save
    try:
        with contextlib.redirect_stdout(io.StringIO()):ctrl.main()
    finally:ctrl.measure=old
    print('name same_rank_pairs cross_rank_pairs Walsh_weight certified_adjacent_polynomial_pairs unresolved_pairs confirmed_common_lengths')
    tot=[0]*6
    for n,a in data:
        r=measures(a);assert r[:3]==(0,0,0)
        print(n,*r);tot=[i+j for i,j in zip(tot,r)]
    print('controls',len(data),'sum',*tot)
    for p,G in [(7,6),(251,234)]:
        a=tuple(i*G+(i*i)%p for i in range(p+1)); print('quadratic',p,*measures(a))
    a=(0,1,3,7,12,19,27,37,48);print('reflection',*measures(a))
    gap_order()
if __name__=='__main__':main()
