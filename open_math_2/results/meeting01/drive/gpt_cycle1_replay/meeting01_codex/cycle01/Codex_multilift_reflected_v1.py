# SCRIPT: Codex_multilift_reflected_v1
# Reject the two-state certificate unless BOTH tail systems on the exact doubled means and all per-sample rank exclusions hold.
from pathlib import Path
from itertools import combinations
import numpy as np
root=Path(__file__).resolve().parent.parent
table={l.split()[0]:l.split()[3] for l in (root/'Codex_supplement_v1.txt').read_text().splitlines() if '_p251 ' in l}
for line in (Path(__file__).with_name('Codex_multilift_affine_v1.out')).read_text().splitlines():
    name,*r=line.split(); rec=dict(zip(r[::2],r[1::2]))
    b,t,v=(int(rec['b']),int(rec['t']),{'Singer':63253,'Bose':63000,'Ruzsa':62750}[name.split('_')[0]])
    a=np.array(list(map(int,table[name].split(','))),dtype=np.int64)
    ar=np.sort((a*int(rec['unit'])-int(rec['root']))%v)
    xs=np.r_[ar,v+ar[:(b+2)*(t-1)+1:b+2]];K=len(xs);D=int(xs[-1])
    assert D==v+int(rec['arc']) and K*K-D==int(rec['gain'])
    ii,jj=np.triu_indices(K,1); lens=xs[jj]-xs[ii]
    vals,cnts=np.unique(lens,return_counts=True);repeated=vals[cnts>1]
    for d in repeated:
        ranks=np.sort((jj-ii)[lens==d]);assert np.all(np.diff(ranks)>b)
    dbl=xs+(D-xs[::-1]);ds=np.sort(dbl[jj]-dbl[ii])
    m=len(ds);T2=np.arange(1,m+1,dtype=np.int64)*np.arange(2,m+2,dtype=np.int64)
    lower=np.cumsum(ds)-T2;upper=np.cumsum(2*(D+1)-ds[::-1])-T2
    passed=lower.min()>=0 and upper.min()>=0
    print(name,'b',b,'t',t,'K',K,'D',D,'gain',K*K-D,'individual_tail',rec['tails'],'mixture_tail',int(passed),'min_slack_twice',lower.min(),upper.min())
