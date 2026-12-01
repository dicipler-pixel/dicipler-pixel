#!/usr/bin/env python3
"""Open Math driver for ORDER 2 (main run): SCOUT_FP_PARITY at k=10, L=54.
New file (house rule: post new files only). The run() logic is byte-copied from the team's
SCOUT_FP_PARITY.py except that the combinations iterator is chunked by the first chosen index
(the orders allow 'positivity ... in parallel chunks'); the coarse/fine filters, the parity
ladder and the kill line are unchanged. Calibration gate passed separately at run(9,43)
(26,978,328 / 4,588 / killed {2:4081,3:415,5:63,7:23,11:5,23:1} / alive []) on this VM."""
import itertools, json, os, sys, time
from multiprocessing import Pool
import numpy as np
from sympy.polys.galoistools import gf_factor
from sympy.polys.domains import ZZ

PRIMES = (2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97)
K, L = 10, 54

def coeffs(k,S,L):
    c=[0]*(2*L+1); c[L]=k
    for d in S: c[L+d]+=1; c[L-d]+=1
    return c[::-1]
def selfrec(f,p):
    r=f[::-1]
    if r[0]%p==0: return False
    inv=pow(r[0],p-2,p); r=[(x*inv)%p for x in r]
    return r==[x%p for x in f]
def parity_ok(c,p):
    lc,facs=gf_factor([x%p for x in c],p,ZZ)
    return all(not(e%2 and selfrec(f,p)) for f,e in facs)

def chunk_run(first_val, coarse=801, fine=40001, block=20000):
    """run()'s exact logic restricted to missing-distance tuples whose first element is first_val."""
    miss=L-K*(K-1)//2
    th=np.linspace(0,np.pi,coarse); C=np.cos(np.outer(np.arange(L+1),th)).astype(np.float32)
    full=(K+2*C[1:].sum(0)).astype(np.float32)
    keep=[]; n=0
    it=itertools.combinations(range(first_val+1,L),miss-1)
    it=((first_val,)+t for t in it)
    while True:
        blk=np.array(list(itertools.islice(it,block)),dtype=np.int16)
        if len(blk)==0: break
        n+=len(blk); v=full[None,:]-2*C[blk].sum(1); keep.extend(blk[v.min(1)>-1e-4].tolist())
    thf=np.linspace(0,np.pi,fine); Cf=np.cos(np.outer(np.arange(L+1),thf)); fullf=K+2*Cf[1:].sum(0)
    keep=[M for M in keep if (fullf-2*Cf[list(M)].sum(0)).min()>-1e-9]
    killed={}; alive=[]
    for M in keep:
        S=set(range(1,L+1))-set(M); c=coeffs(K,S,L); dead=None
        for p in PRIMES:
            if not parity_ok(c,p): dead=p; break
        killed[dead]=killed.get(dead,0)+1
        if dead is None: alive.append(M)
    return first_val,n,len(keep),killed,alive

def _selftest():
    '''chunk-path must reproduce the script's recorded small outputs before the main run.'''
    global K,L,PRIMES
    import math
    assert sum((math.comb(53-fv,8) if 53-fv>=8 else 0) for fv in range(1,54))==math.comb(53,9)
    for (k,l,exp) in [(6,16,dict(lists=15,positive=0)),(7,24,dict(lists=1771,positive=41)),
                      (8,33,dict(lists=201376,positive=565))]:
        K=k; L=l
        tot=pos=0
        with Pool(2) as pool:
            for fv,n,kp,kl,al in pool.imap_unordered(chunk_run, range(1,L), chunksize=1):
                tot+=n; pos+=kp
        assert (tot,pos)==(exp['lists'],exp['positive']), (k,l,tot,pos,exp)
        print(f'selftest k={k} L={l}: lists={tot} positive={pos} MATCH')
    K,L=10,54

if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='test':
        _selftest(); sys.exit(0)
    t0=time.time()
    total=n_pos=0; killed={}; alive=[]
    with Pool(4) as pool:
        for fv,n,kp,kl,al in pool.imap_unordered(chunk_run, range(1,L), chunksize=1):
            total+=n; n_pos+=kp
            for p,c in kl.items(): killed[p]=killed.get(p,0)+c
            alive.extend(al)
            print(f'chunk first={fv}: lists={n} positive={kp} elapsed={time.time()-t0:.0f}s',flush=True)
    killed={k:v for k,v in sorted(killed.items(),key=lambda x:(x[0] is None,x[0]))}
    out=dict(k=K,L=L,primes=list(PRIMES),lists=total,positive=n_pos,killed=killed,
             alive=alive,elapsed_s=time.time()-t0,
             calibration='run(9,43) reproduced on this VM: 26978328 lists, 4588 positive, killed {2:4081, 3:415, 5:63, 7:23, 11:5, 23:1}, alive []',
             kill_line='if any list survives positivity and parity at every prime up to 97, the ladder fails this way at 10 marks; a list passing the exact integer factor test too would contradict the optimum 55, so stop: bug')
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','SCOUT_FP_PARITY_k10_OPENMATH.json'),'w') as f:
        json.dump(out,f,indent=1)
    print('TOTAL',total,'positive',n_pos,flush=True)
    print('killed',killed,flush=True)
    print('alive',len(alive),alive[:5],flush=True)
    print('KILL LINE:','LADDER FAILED (alive lists exist - run integer factor test)' if alive else 'not fired - no list survived positivity+parity through 97',flush=True)
