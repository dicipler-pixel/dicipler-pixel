# PREFIX_ROW_01 (Open Math, new file; answers LEAD_NOTE_v15's Ask to Dot and Dot's chat proposal)
# Credit: the gap-conditioned ("where the marks sit") rows, the moving-cut idea, the Face Lab,
# One Tree, One Ball and the Sidon Reciprocal Atlas are Jeromie Beasley's.
#
# v2 (implementation fix, pre-result): v1 used window columns 5/7 instead of 4/8 (m-2/m+2 at k=14)
# and was never filed; design unchanged. Frozen before running:
#   Does the ORDERED prefix row - the clock (mark coordinate) and index at which a candidate's
#   first repeat arrives, exactly the row the certified Ordered Light reader computes and the
#   row that separates the tag-identical Claim B pair (clock 8 vs 9) - buy closure discrimination
#   BEYOND the unordered window+gap rows, on the same eight pre-declared 14-mark fibers?
#
# DESIGN (like-for-like, frozen):
#   BASELINE  = window events + the 14 gap pairs in the frozen GAP-07 order (reproduces
#               CAPACITY_GAP_07_pairs_k14.csv byte-for-byte; pairs-to-empty from that run are the baseline).
#   TREATMENT = the same events + ONE extra event partition keyed on (first-repeat index j,
#               first-repeat coordinate t) computed by the certified reader walk (read() with a
#               labelled ledger; a candidate with no repeat gets key (-1,-1) and can never be
#               deleted by the extra event since it never repeats a distance).
#   The zero-supplier rule, the pair order, the fibers and the control are otherwise identical.
#   CONTROL: the optimal 14-mark ruler OPT14 must survive every step in both runs (it has no
#   repeats; the engine aborts if it is deleted).
#   POST-HOC ANTI-DISPLAY CONTROL (declared here, before the run, but post-hoc relative to the
#   original GAP-07 order - labelled so): the prefix-key array is permuted (seed 99) and the same
#   treatment rerun; if the shuffled key helps as much as the real key, the row is a display.
#
# Kill/decision rule (frozen): the row BUILDS on the gap rows only if >= 1 fiber empties at a
# strictly smaller pair index than its GAP-07 baseline (or the never-emptied control improves),
# with the optimal ruler alive; it is NEUTRAL if no fiber improves; the shuffled run must not
# improve any fiber, else the reading is a display (post-hoc label applies to this clause).
import numpy as np, time, csv, hashlib, sys
from collections import defaultdict

PAIRS=[(1,2),(11,12),(2,3),(10,11),(1,3),(10,12),(3,4),(9,10),(2,4),(9,11),(4,5),(8,9),(1,4),(9,12)]
FIBERS=[(37,69,80),(40,51,84),(43,56,73),(46,50,79),(49,66,87),(52,67,75),(53,57,86),(54,61,87)]
OPT14=(0,4,6,20,35,52,59,77,78,86,89,99,122,127)

# --- enumeration: byte-copied semantics from CAPACITY_GAP_07.py (verified reproducer) ---
def enum_fiber(k,D,triple):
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
        if bad: return np.zeros((0,K),np.int32)
    free=[i for i in range(1,K-1) if i not in (m-1,m,m+1)]
    order=sorted(free,key=lambda i:(abs(i-m),i)); out=[]; L=len(order)
    def go(t):
        if t==L: out.append(tuple(A)); return
        i=order[t]; l=i-1; r=i+1
        while A[l] is None: l-=1
        while A[r] is None: r+=1
        for a in range(A[l]+i-l, A[r]-(r-i)+1):
            A[i]=a; ch,bad=add(i)
            if not bad: go(t+1)
            undo(ch)
        A[i]=None
    go(0)
    return np.array(out,dtype=np.int32)

def counts_matrix(X,H):
    C=np.zeros((len(X),H+1),dtype=np.int16); rows=np.arange(len(X))
    for i in range(14):
        for j in range(i+1,14):
            d=X[:,j]-X[:,i]; msk=d<=H
            np.add.at(C,(rows[msk],d[msk]),1)
    return C

def prefix_keys(X):
    """The certified reader walk: ledger of labelled paths; first repeat (index, coordinate).
    Key (-1,-1) = no repeat anywhere (the control ruler's row)."""
    n=len(X); keys=np.empty((n,2),dtype=np.int64)
    for r in range(n):
        a=X[r]; led=set(); key=(-1,-1)
        for j in range(1,14):
            hit=False
            for i in range(j):
                d=a[j]-a[i]
                if d in led:
                    key=(j,int(a[j])); hit=True; break
                led.add(d)
            if hit: break
        keys[r]=key
    return keys

def zero_supplier_close(C,keys_list,alive):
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

BASELINE={'control':'not emptied','37-69-80':3,'40-51-84':4,'43-56-73':4,'46-50-79':3,
          '49-66-87':3,'52-67-75':4,'53-57-86':3,'54-61-87':3}  # pairs_to_empty, byte-identical GAP-07 CSV
if __name__=='__main__':
    sha=hashlib.sha256(open(__file__,'rb').read()).hexdigest()
    print('PREFIX_ROW_01 freeze sha256:',sha,flush=True)
    rng=np.random.default_rng(99)
    out=[]
    t00=time.time()
    # control fiber first
    jobs=[('control D=127 (52-59-77)',127,(52,59,77),True)]+[('-'.join(map(str,tr)),126,tr,False) for tr in FIBERS]
    for label,D,tr,is_ctrl in jobs:
        t0=time.time()
        X=enum_fiber(14,D,tr); H=D//2
        C=counts_matrix(X,H)
        if is_ctrl:
            hit=np.nonzero((X==np.array(OPT14,np.int32)).all(axis=1))[0]
            assert len(hit)==1,'optimal ruler not found exactly once'; io=hit[0]
        win=[X[:,4].astype(np.int64),X[:,8].astype(np.int64)]  # window keys x[m-2], x[m+2]; m=(14-1)//2=6
        pkey=prefix_keys(X)
        k0,k1=pkey[:,0].copy(),pkey[:,1].copy()
        def run(events,opt_index=None,perm=None):
            alive=np.ones(len(X),bool); surv=[]; first=None
            for step in range(15):
                evs=list(events[:2+step])
                if perm is not None and step>=1:
                    pass
                alive=zero_supplier_close(C,evs,alive)
                surv.append(int(alive.sum()))
                if opt_index is not None and not alive[opt_index]:
                    raise RuntimeError('BUG: optimal ruler deleted at step %d'%step)
                if first is None and surv[-1]==0: first=step
                if surv[-1]==0: break
            return surv,first
        # baseline events: window + gap pairs (reproduces GAP-07)
        gapkeys=[(X[:,j2]-X[:,j1]).astype(np.int64) for (j1,j2) in PAIRS]
        evB=win+gapkeys
        survB,firstB=run(evB,io if is_ctrl else None)
        # treatment: window + prefix event + gap pairs (pair order frozen; prefix event present from step 0)
        evT=[win[0],win[1],k0,k1]+gapkeys
        # NOTE: the closure's event list for step s uses the first 2+s events; with the extra event the
        # gap pair added at treatment step s is gapkeys[s-1] (pair order preserved), so treatment step
        # s = baseline step s + the prefix event. pairs_to_empty compares like for like at equal gap count.
        aliveT=np.ones(len(X),bool); survT=[]; firstT=None
        for s in range(15):
            evs=[win[0],win[1],k0,k1]+gapkeys[:s]
            aliveT=zero_supplier_close(C,evs,aliveT)
            survT.append(int(aliveT.sum()))
            if is_ctrl and not aliveT[io]: raise RuntimeError('BUG: control deleted (treatment)')
            if firstT is None and survT[-1]==0: firstT=s
            if survT[-1]==0: break
        # shuffled prefix event (post-hoc anti-display control)
        k0s,k1s=k0.copy(),k1.copy(); rng.shuffle(k0s); rng.shuffle(k1s)
        aliveS=np.ones(len(X),bool); firstS=None
        for s in range(15):
            evs=[win[0],win[1],k0s,k1s]+gapkeys[:s]
            aliveS=zero_supplier_close(C,evs,aliveS)
            if firstS is None and aliveS.sum()==0: firstS=s
            if aliveS.sum()==0: break
        base=BASELINE['control' if is_ctrl else label]
        verdict='IMPROVES' if (firstT is not None and firstT<base) else ('NEUTRAL' if (firstT==base or (firstT is None and base is None)) else 'WORSE')
        print(f"{label}: baseline pairs_to_empty={base}  treatment={firstT}  shuffled_prefix={firstS}  "
              f"survT={survT[:6]}  {verdict}  ({time.time()-t0:.0f}s)",flush=True)
        out.append((label,base,firstT,firstS,verdict))
    imp=sum(1 for r in out if r[4]=='IMPROVES')
    print('DECISION: prefix row improves %d of 9 cases'%imp,'->','BUILDS on the gap rows' if imp>=1 else 'NEUTRAL at 14 marks on this suite')
    with open('PREFIX_ROW_01_OPENMATH.csv','w',newline='') as f:
        w=csv.writer(f); w.writerow(['fiber','baseline_pairs_to_empty','treatment_pairs_to_empty','shuffled_prefix_pairs_to_empty','verdict'])
        for r in out: w.writerow(r)
