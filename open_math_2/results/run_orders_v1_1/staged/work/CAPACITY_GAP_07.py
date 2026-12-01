# SCRIPT: CAPACITY-GAP-07
# Lead lane, Erdos problem 30 (Sidon sets), 29 Nov 2026. Order: 00_LEAD_NOTE_v12 section 4.
# Question: at k=14, D=126, how many gap rank pairs (added one at a time in a fixed order) does each
# pre-declared fiber need before the zero-supplier closure empties it?
# Model (same as CAPACITY-PAIRS-01 / CAPACITY-GAP-06-LIGHT): marks x0=0<...<x13=D; central triple fixed at
# indices (m-1,m,m+1), m=(k-1)//2; window events keyed by x[m-2] and by x[m+2]; single-site events 2..k-3;
# distances d<=D//2; a pinned distance (endpoint with single-site index, or inside a window) may not repeat.
# Rule (zero-supplier only): in each event (window event or gap event with key x[j2]-x[j1]), a distance d
# that no candidate in the event misses deletes every candidate of the event that repeats d. Iterate to a
# fixed point. Valid on genuine Sidon rulers: such a ruler has every count <= 1 so is never deleted.
# PAIR ORDER (pre-declared, lead note v12 / order v12 section 4):
#   (1,2),(11,12),(2,3),(10,11),(1,3),(10,12),(3,4),(9,10),(2,4),(9,11),(4,5),(8,9),(1,4),(9,12)
# FIBERS (pre-declared subset of the CAPACITY-GAP-06 seed-2026 draw, D=126):
#   (37,69,80),(40,51,84),(43,56,73),(46,50,79),(49,66,87),(52,67,75),(53,57,86),(54,61,87)
# POSITIVE CONTROL: optimal ruler 0,4,6,20,35,52,59,77,78,86,89,99,122,127 in its fiber D=127, triple
# (52,59,77); it must survive at every step. If it is ever deleted the script stops (bug).
# CALIBRATION (declared): candidates, window-only and two-pair survivors must equal CAPACITY_GAP_06_k14.csv.
# KILL CONDITION (written before the run): if most fibers (5 or more of 8) need more than 8 pairs to empty,
# fixed-gap selection is not cheaper than the general bound in this regime.
import numpy as np, time, csv
from array import array

PAIRS=[(1,2),(11,12),(2,3),(10,11),(1,3),(10,12),(3,4),(9,10),(2,4),(9,11),(4,5),(8,9),(1,4),(9,12)]
FIBERS=[(37,69,80),(40,51,84),(43,56,73),(46,50,79),(49,66,87),(52,67,75),(53,57,86),(54,61,87)]
OPT14=(0,4,6,20,35,52,59,77,78,86,89,99,122,127)
GAP06={'control':(183390,179667,10750),(37,69,80):(111555,110133,4427),(40,51,84):(178305,175108,7905),
       (43,56,73):(195571,191121,10553),(46,50,79):(74255,71562,3299),(49,66,87):(70726,66995,1721),
       (52,67,75):(153404,139489,8368),(53,57,86):(74918,73015,3064),(54,61,87):(63212,59785,1635)}

def enum_fiber(k,D,triple):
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
        if t==L: out.extend(A); return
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

def run_fiber(label,D,tr,opt=None):
    t0=time.time()
    X,C,wj,H=enum_fiber(14,D,tr)
    te=time.time()-t0
    win=[X[:,wj[0]].astype(np.int64),X[:,wj[1]].astype(np.int64)]
    io=None
    if opt is not None:
        hit=np.nonzero((X==np.array(opt,np.int32)).all(axis=1))[0]
        assert len(hit)==1, 'optimal ruler not found exactly once in its fiber'
        io=hit[0]
    alive=zero_supplier_close(C,win,np.ones(len(X),bool))
    surv=[int(alive.sum())]; first=None; keys=list(win)
    for s,(j1,j2) in enumerate(PAIRS,1):
        keys.append((X[:,j2]-X[:,j1]).astype(np.int64))
        alive=zero_supplier_close(C,keys,alive)
        surv.append(int(alive.sum()))
        if io is not None and not alive[io]:
            raise RuntimeError('BUG: optimal ruler deleted at pair step %d in %s' % (s,label))
        if first is None and surv[-1]==0: first=s
        if surv[-1]==0: break
    while len(surv)<len(PAIRS)+1: surv.append(0)
    print(label,'candidates',len(X),'window-only',surv[0],'by step',surv[1:],'first empty',first,
          'enum %.0fs total %.0fs' % (te,time.time()-t0),flush=True)
    return dict(label=label,n=len(X),surv=surv,first=first,opt_alive=(None if io is None else bool(alive[io])))

if __name__=='__main__':
    res=[run_fiber('control D=127 (52-59-77)',127,(52,59,77),OPT14)]
    for tr in FIBERS: res.append(run_fiber('-'.join(map(str,tr)),126,tr))
    # calibration against CAPACITY_GAP_06_k14.csv
    for r,key in zip(res,['control']+FIBERS):
        exp=GAP06[key]; got=(r['n'],r['surv'][0],r['surv'][2])
        print('calibration',r['label'],'expected',exp,'got',got,'OK' if got==exp else 'MISMATCH')
    with open('CAPACITY_GAP_07_pairs_k14.csv','w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['fiber','candidates','window_only']+['after_%d_pairs' % s for s in range(1,len(PAIRS)+1)]+['pairs_to_empty','note'])
        for r in res:
            note=('optimal ruler survives every step' if r['opt_alive'] else '') if r['opt_alive'] is not None else ''
            w.writerow([r['label'],r['n']]+r['surv']+[r['first'] if r['first'] else 'not emptied by 14 pairs',note])
    need=[r['first'] for r in res[1:]]
    over8=sum(1 for x in need if x is None or x>8)
    print('fibers needing more than 8 pairs (or never emptied):',over8,'of',len(need))
    print('KILL CONDITION', 'MET' if over8>=5 else 'NOT MET')
    # SHUFFLED CONTROL (added after the main result was seen, so it is a post-hoc control, labelled so):
    # same window events, the first 4 gap pairs, but each gap key array independently permuted
    # (same event sizes, geometry destroyed), seed 99. If shuffled partitions also empty the fibers,
    # the result says nothing about where the marks sit.
    rng=np.random.default_rng(99); sh=[]
    for tr in FIBERS:
        X,C,wj,H=enum_fiber(14,126,tr)
        keys=[X[:,wj[0]].astype(np.int64),X[:,wj[1]].astype(np.int64)]
        for (j1,j2) in PAIRS[:4]:
            g=(X[:,j2]-X[:,j1]).astype(np.int64); rng.shuffle(g); keys.append(g)
        a=zero_supplier_close(C,keys,np.ones(len(X),bool))
        sh.append(('-'.join(map(str,tr)),len(X),int(a.sum())))
        print('shuffled 4 pairs',sh[-1],flush=True)
    with open('CAPACITY_GAP_07_shuffled_k14.csv','w',newline='') as f:
        w=csv.writer(f); w.writerow(['fiber','candidates','survivors_window_plus_4_shuffled_gap_partitions'])
        for r in sh: w.writerow(r)
