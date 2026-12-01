# SCRIPT: BREATHING_BALLS_01
# Idea credit: Jeromie Beasley (breathing balls, pump/suck room, clock lag, Bruggeman third, outer layer).
# KILL LINE (written before the run): if no ball-dynamics variant beats the integer
# min-conflicts baseline by more than 1.5x in success rate at equal distance-set
# evaluations, at BOTH 8 and 9 marks, the breathing dynamics adds nothing as a
# ruler-finding instrument at this size and this setup (one setup only - not a death).
import numpy as np, itertools, json, time
OPT = {7:25, 8:34, 9:44}

def incidence(n):
    P = list(itertools.combinations(range(n),2))
    A = np.zeros((len(P),n))
    for a,(i,j) in enumerate(P): A[a,j]=1; A[a,i]=-1
    return A, P

def sidon_ok(X, L):
    R = np.rint(X).astype(int)
    R[:,0]=0; R[:,-1]=L
    Rs = np.sort(R,axis=1)
    n = R.shape[1]
    i,j = np.triu_indices(n,1)
    D = np.sort(Rs[:,j]-Rs[:,i],axis=1)
    return (D[:,0]>0) & np.all(np.diff(D,axis=1)!=0,axis=1)

def run_dyn(n, B=512, steps=2000, breath=False, inertia=False, swap=None,
            kicks=None, seed=0):
    rng = np.random.default_rng(seed)
    L = OPT[n]; A,P = incidence(n); m=len(P)
    X = np.sort(rng.uniform(0,L,(B,n)),axis=1); X[:,0]=0; X[:,-1]=L
    V = np.zeros_like(X)
    s0, amp, om = 0.5, 0.5, 2*np.pi/100
    phase = np.arange(n)*0.7          # clock lag between neighbouring balls
    pi_, pj_ = np.array([p[0] for p in P]), np.array([p[1] for p in P])
    noise = np.full(n, 0.15)
    if kicks=='outer': noise = 0.15*(0.3+1.4*np.abs(np.arange(n)-(n-1)/2)/((n-1)/2))
    if kicks=='inner': noise = 0.15*(1.7-1.4*np.abs(np.arange(n)-(n-1)/2)/((n-1)/2))
    noise[0]=noise[-1]=0
    hit = np.full(B, -1)
    for t in range(steps):
        if breath:
            br = np.sin(om*t+phase)
            sa = s0*(1+amp*(br[pi_]+br[pj_])/2)
        else:
            sa = np.full(m, s0)
        S2 = ((sa[:,None]+sa[None,:])/2)**2
        D = X@A.T
        diff = D[:,:,None]-D[:,None,:]
        K = np.exp(-diff**2/(2*S2)); np.einsum('bii->bi',K)[:]=0
        Gd = -(diff/S2*K).sum(2)       # d(energy)/d(distance)
        g = Gd@A                       # d(energy)/d(mark position)
        gaps = np.diff(X,axis=1)
        bar = np.clip(1-gaps,0,None)
        gb = np.zeros_like(X); gb[:,1:] += -2*bar; gb[:,:-1] += 2*bar
        G = g+3*gb; G[:,0]=0; G[:,-1]=0
        kick = rng.normal(0,1,X.shape)*noise
        if inertia:
            V = 0.8*V - 0.05*G + kick*0.5
            X = X+V
        else:
            X = X-0.05*G+kick
        X = np.clip(X,0,L); X[:,0]=0; X[:,-1]=L
        if swap is not None and t%5==0:
            gaps = np.diff(X,axis=1); mg = L/(n-1)
            k = rng.integers(0,n-2,B)
            gk = gaps[np.arange(B),k]
            ok = (gk<mg/3) if swap=='third' else (gk>2*mg/3) if swap=='opposite' else np.ones(B,bool)
            ok &= rng.random(B)<0.5
            bidx = np.where(ok)[0]
            X[bidx,k[bidx]+1] = X[bidx,k[bidx]] + gaps[bidx,k[bidx]+1]
        X = np.sort(X,axis=1)
        ok = sidon_ok(X,L)
        new = ok & (hit<0); hit[new]=t
    return hit

def run_minconf(n, B=512, evals=2000, seed=0):
    rng = np.random.default_rng(seed); L=OPT[n]
    X = np.zeros((B,n),int)
    for b in range(B):
        X[b,1:-1]=np.sort(rng.choice(np.arange(1,L),n-2,replace=False)); X[b,-1]=L
    hit = np.full(B,-1); used=0
    cand = np.arange(1,L)
    while used+len(cand)<=evals:
        k = rng.integers(1,n-1,B)
        best = np.zeros(B,int); bestc=np.full(B,10**9)
        for c in cand:
            Y = X.copy(); Y[np.arange(B),k]=c
            Ys=np.sort(Y,axis=1); i,j=np.triu_indices(n,1)
            D=np.sort(Ys[:,j]-Ys[:,i],axis=1)
            cost=(np.diff(D,axis=1)==0).sum(1)+ (D[:,0]==0)*5
            better = (cost<bestc)|((cost==bestc)&(rng.random(B)<0.3))
            best[better]=c; bestc[better]=cost[better]
        X[np.arange(B),k]=best; used+=len(cand)
        new=(bestc==0)&(hit<0); hit[new]=used
    return hit

out={}
t0=time.time()
variants = {
 'V1 flow (no breath, control)': dict(),
 'V2 breathing balls': dict(breath=True),
 'V3 breathing + vibrating': dict(breath=True,inertia=True),
 'V4 + charge crosses below Bruggeman third': dict(breath=True,inertia=True,swap='third'),
 'V4o opposite: crosses above two-thirds': dict(breath=True,inertia=True,swap='opposite'),
 'V5 + outer layer fast kicks': dict(breath=True,inertia=True,swap='third',kicks='outer'),
 'V5o opposite: inner layer kicks': dict(breath=True,inertia=True,swap='third',kicks='inner'),
}
for n in (8,9):
    h = run_minconf(n); out[(n,'V0 integer min-conflicts baseline')]=float((h>=0).mean())
    for name,kw in variants.items():
        h = run_dyn(n,**kw); out[(n,name)]=float((h>=0).mean())
    print('n',n,'done',round(time.time()-t0,1),'s')
for k,v in out.items(): print(k[0],'|',k[1],'|',round(v,4))
json.dump({f'{k[0]}|{k[1]}':v for k,v in out.items()},open('BREATHING_BALLS_01.json','w'),indent=1)
