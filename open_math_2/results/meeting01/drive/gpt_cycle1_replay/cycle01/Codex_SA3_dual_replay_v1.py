# SCRIPT: Codex_SA3_dual_replay_v1
# Reject every dual row whose originating forbidden tuple cannot be reconstructed.
import json,sys
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
from collections import defaultdict
from Codex_SA3_k8_projection_v1 import projection
def replay(D,filename):
    k=8;atoms,index,children,eq,matrix=projection(k,D)
    if 'symmetric' in str(filename):
        refl=[index[tuple(sorted((k-1-i,D-k+1-a) for i,a in c))] for c in atoms]
        eq.extend([[(i,1),(j,-1)] for i,j in enumerate(refl) if i<j])
    cert=json.loads(Path(filename).read_text());total=defaultdict(F)
    for i,p in cert['y'].items():
        for j,a in eq[int(i)]:total[j]+=F(p)*a
    for row,p in cert['U']:
        price=F(p);assert price<=0
        positive=[idx for idx,value in row if value==1]
        negative=[(idx,value) for idx,value in row if value<0]
        assert len(positive)+len(negative)==len(row)
        merged={}
        for idx in positive:
            for i,a in atoms[idx]:
                assert i not in merged or merged[i]==a
                merged[i]=a
        if len(positive)>1:
            ((ci,weight),)=negative;assert weight==1-len(positive)
            c=dict(atoms[ci])
            for idx in positive:
                assert all(dict(atoms[idx]).get(i)==a for i,a in c.items())
                assert len(atoms[idx])==len(c)+1
            assert len(merged)==len(c)+len(positive)
        else:assert not negative and len(positive)==1
        pos={0:0,k-1:D,**{i:i+a for i,a in merged.items()}}
        bad=any(i+1 in pos and pos[i]>=pos[i+1] for i in pos)
        bylength={}
        for i,j in combinations(sorted(pos),2):
            dist=pos[j]-pos[i];h=j-i
            ranks=bylength.setdefault(dist,[])
            if any(abs(h-b)<=1 for b in ranks):bad=True
            ranks.append(h)
        assert bad,(D,row)
        for j,a in row:total[j]+=price*a
    gap=total[0]+sum(max(F(0),x) for j,x in total.items() if j!=0)
    assert gap<0
    print(D,'rational exclusion checked','dual_eq',len(cert['y']),'dual_ub',len(cert['U']))
if __name__=='__main__':
 for filename in sys.argv[1:]:
    d=int(Path(filename).name.split('_D')[1].split('_')[0]);replay(d,filename)
