# SCRIPT: CAPACITY-GAP-08
# Lead lane, Erdos problem 30, 29 Nov 2026 (order: 00_LEAD_NOTE_v14 'Next'). Same model, rule and code as CAPACITY-GAP-07,
# carried to k = 15 marks, D = 150 (optimum 151, checked against the team optimum table OPT15 below).
# Credit: the gap-conditioned ("where the marks sit") rows and the moving-cut idea are Jeromie Beasley's.
# PAIR ORDER (declared before the run; the GAP-07 order mirrored for k=15, j -> 14-j):
#   (1,2),(12,13),(2,3),(11,12),(1,3),(11,13),(3,4),(10,11),(2,4),(10,12),(4,5),(9,10),(1,4),(10,13)
# FIBERS (declared before the run): seed 2026; draw central triples (x6,x7,x8) with x7 uniform in 60..90 and gaps
#   x7-x6, x8-x7 uniform in 1..30, triple Sidon; enumerate; keep the first 8 non-empty fibers with at most 3,000,000
#   candidates (memory cap; larger draws are skipped and listed as skipped).
# POSITIVE CONTROL: optimal ruler OPT15 in its fiber D=151, triple (62,76,100): must survive every step, else stop (bug).
# SHUFFLED CONTROL (declared before the run, unlike GAP-07): on every fiber, window events plus the first 4 gap pairs with
#   each gap key array independently permuted (seed 99). Real rows must remove clearly more than shuffled rows.
# KILL CONDITION (written before the run): if most fibers (5 or more of 8) need more than 6 pairs to empty, fixed-gap
#   selection is not cheaper than the general bound in this regime.
import numpy as np, time, csv, random, sys
from array import array
K=15
PAIRS=[(1,2),(12,13),(2,3),(11,12),(1,3),(11,13),(3,4),(10,11),(2,4),(10,12),(4,5),(9,10),(1,4),(10,13)]
OPT15=(0,4,20,30,57,59,62,76,100,111,123,136,144,145,151)
def enum_fiber(k,D,triple,cap=None):
    # incremental version of the CAPACITY-PAIRS-01 recursion: same order, same bounds, same pin test;
    # keeps distance counts q[d] and pinned counts p[d]; a placement is rejected if some touched d has
    # p[d]>=1 and q[d]>=2 (exactly the original count() test, restricted to the distances that changed)
    m=(k-1)//2; H=D//2; K=k
    A=[None]*K; A[0]=0; A[K-1]=D; A[m-1],A[m],A[m+1]=triple
    W1={0,m-2,m-1,m,m+1,K-1}; W2={0,m-1,m,m+1,m+2,K-1}; single=set(range(2,K-2))
    def pin(i,j):
        i,j=min(i,j),max(i,j)
        return ((i==0 or j==K-1) and (i in single or j in single)) or (i in W1 and j in W1) or (i in W2 and j in W2)
    P=[[pin(i,j) for j in range(K)] for i in range(K)]
    q=[0]*(H+1); p=[0]*(H+1); placed=[]
    def add(i):
        ch=[]; bad=False; a=A[i]
        for j in placed:
            d=abs(a-A[j])
            if d>H: continue
            pf=P[i][j]; q[d]+=1
            if pf: p[d]+=1
            ch.append((d,pf))
        for d,_ in ch:
            if p[d] and q[d]>=2: bad=True; break
        placed.append(i)
        return ch,bad
    def undo(ch):
        placed.pop()
        for d,pf in ch:
            q[d]-=1
            if pf: p[d]-=1
    for i in [0,K-1,m-1,m,m+1]:
        ch,bad=add(i)
        if bad: return np.zeros((0,K),np.int32),np.zeros((0,H+1),np.int16),(m-2,m+2),H
    free=[i for i in range(1,K-1) if i not in (m-1,m,m+1)]
    order=sorted(free,key=lambda i:(abs(i-m),i)); out=array('i'); L=len(order)
    def go(t):
        if t==L:
            out.extend(A)
            if cap and len(out)>cap*K: raise MemoryError('cap')
            return
        i=order[t]; l=i-1; r=i+1
        while A[l] is None: l-=1
        while A[r] is None: r+=1
        for a in range(A[l]+i-l, A[r]-(r-i)+1):
            A[i]=a; ch,bad=add(i)
            if not bad: go(t+1)
            undo(ch)
        A[i]=None
    go(0)
    X=np.frombuffer(out,dtype=np.int32).reshape(-1,K).copy()
    C=np.zeros((len(X),H+1),dtype=np.int16)
    rows=np.arange(len(X))
    for i in range(K):
        for j in range(i+1,K):
            d=X[:,j]-X[:,i]; msk=d<=H
            np.add.at(C,(rows[msk],d[msk]),1)
    return X,C,(m-2,m+2),H

def zero_supplier_close(C,keys_list,alive):
    # iterate the zero-supplier rule over every event partition until nothing more is deleted
    alive=alive.copy()
    while True:
        killed=np.zeros(len(alive),bool)
        idx=np.nonzero(alive)[0]
        if len(idx)==0: return alive
        Ca=C[idx]; Z=(Ca==0); R2=(Ca>=2)
        for keys in keys_list:
            _,inv=np.unique(keys[idx],return_inverse=True)
            sup=np.zeros((inv.max()+1,C.shape[1]),bool)
            np.logical_or.at(sup,inv,Z)
            bad=(~sup[inv]) & R2
            bad[:,0]=False
            killed[idx[bad.any(axis=1)]]=True
        if not killed.any(): return alive
        alive&=~killed


def run_fiber(label,D,tr,opt=None,X=None,C=None,wj=None):
    t0=time.time()
    if X is None: X,C,wj,H=enum_fiber(K,D,tr,cap=4_000_000)
    win=[X[:,wj[0]].astype(np.int64),X[:,wj[1]].astype(np.int64)]
    io=None
    if opt is not None:
        hit=np.nonzero((X==np.array(opt,np.int32)).all(axis=1))[0]
        assert len(hit)==1,'optimal ruler not found exactly once in its fiber'; io=hit[0]
    alive=zero_supplier_close(C,win,np.ones(len(X),bool))
    surv=[int(alive.sum())]; first=None; keys=list(win)
    for s,(j1,j2) in enumerate(PAIRS,1):
        keys.append((X[:,j2]-X[:,j1]).astype(np.int64)); alive=zero_supplier_close(C,keys,alive); surv.append(int(alive.sum()))
        if io is not None and not alive[io]: raise RuntimeError('BUG: optimal ruler deleted at step %d' % s)
        if first is None and surv[-1]==0: first=s
        if surv[-1]==0: break
    while len(surv)<len(PAIRS)+1: surv.append(0)
    rng=np.random.default_rng(99); ks=list(win)
    for (j1,j2) in PAIRS[:4]:
        g=(X[:,j2]-X[:,j1]).astype(np.int64); rng.shuffle(g); ks.append(g)
    shuf=int(zero_supplier_close(C,ks,np.ones(len(X),bool)).sum())
    print(label,'candidates',len(X),'window-only',surv[0],'by step',surv[1:],'first empty',first,'shuffled-4',shuf,'%.0fs'%(time.time()-t0),flush=True)
    return dict(label=label,n=len(X),surv=surv,first=first,shuf=shuf,opt_alive=(None if io is None else bool(alive[io])))

def is_sidon(S):
    d=[b-a for a in S for b in S if b>a]; return len(d)==len(set(d))

if __name__=='__main__':
    res=[run_fiber('control D=151 (62-76-100)',151,(62,76,100),OPT15)]
    rnd=random.Random(2026); kept=[]; skipped=[]; tried=0
    while len(kept)<8 and tried<200:
        tried+=1; x7=rnd.randint(60,90); x6=x7-rnd.randint(1,30); x8=x7+rnd.randint(1,30); tr=(x6,x7,x8)
        if not is_sidon((0,)+tr+(150,)): continue
        try: X,C,wj,H=enum_fiber(K,150,tr,cap=3_000_000)
        except MemoryError: skipped.append(tr); print('skipped (over cap)',tr,flush=True); continue
        if len(X)==0: continue
        kept.append(tr); res.append(run_fiber('-'.join(map(str,tr)),150,tr,X=X,C=C,wj=wj))
    with open('CAPACITY_GAP_08_pairs_k15.csv','w',newline='') as f:
        w=csv.writer(f); w.writerow(['fiber','candidates','window_only']+['after_%d_pairs'%s for s in range(1,len(PAIRS)+1)]+['pairs_to_empty','shuffled_4_survivors','note'])
        for r in res:
            note=('optimal ruler survives every step' if r['opt_alive'] else '') if r['opt_alive'] is not None else ''
            w.writerow([r['label'],r['n']]+r['surv']+[r['first'] if r['first'] else 'not emptied by 14 pairs',r['shuf'],note])
    need=[r['first'] for r in res[1:]]; over6=sum(1 for x in need if x is None or x>6)
    print('skipped over cap:',skipped)
    print('fibers needing more than 6 pairs (or never emptied):',over6,'of',len(need)); print('KILL CONDITION','MET' if over6>=5 else 'NOT MET')
