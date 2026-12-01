# SCRIPT: RIDE_RULER_01
# Erdos 30, 29 Nov 2026. Jeromie Beasley's One Tree, One Ball reading carried to Golomb rulers: every step is read from the
# ball it stands on (ride frame), every gap step sits on an arm, and the wall of each loop comes from the angle between arms.
# Built every way at once (his instruction): 6 arm rules x 3 arm geometries x 2 frames, plus the scalar baseline and a Snell readout.
#
# STEP: z_t = g_{t+1}/g_t (fixed frame).  Ride frame: z'_t = z_t / z_{t-1}  (the step seen from the ball it lands on).
# Each step is a boost of rapidity ln z along its arm.  Two consecutive steps on arms at angle gamma close their loop iff
#   sinh(|a|/2) sinh(|b|/2) sin(gamma) < 1   (closed form tr[A,B] = 2 - 4 sinh^2(a/2) sinh^2(b/2) sin^2 gamma, calibrated to 2e-13
#   on 2000 random SL(2,C) pairs in cell 1; equal steps at 90 deg give Peels Theorem 1).  Same arm: steps commute, loop closes.
# WORD FRAME: M = product of boosts, M = H U (polar).  d = 2 ln sigma_max(M) (distance from the start ball), L = sum |ln z|,
#   signed turn = rotation vector of U projected on the normalised sum of the three arm vectors, per step.
#
# CHARTS, calibrated on every new face before any reading (kill if any check misses by more than 1e-10):
#   SMITH  S1: Gamma(z1 z2) = Gamma(z1) (+) Gamma(z2), and the ride step Gamma(z') = Gamma(z_t) (-) Gamma(z_{t-1}).
#   SNELL  S4: a face between media n1 = g_t, n2 = g_{t+1}: Fresnel TE amplitude = -Gamma(transverse impedance ratio),
#          R + T = 1 with T = 1 - |r|^2 from the transmitted power; normal incidence gives R = Gamma(z)^2.
#   SNELL readout: theta_half = incidence angle (light from the smaller gap into the larger) where the face reflects half
#          the TE power; faces with z >= 3+2 sqrt2 already reflect more than half at normal incidence (theta_half = 0).
#
# KILL CONDITIONS, written before the run:
#   K1 (pruning rule): a variant prunes only if NO optimal ruler (8..16 marks) has an open loop.  Otherwise "failed this way".
#   K2 (discovery, short vs long): among all Golomb rulers with 8 marks and length 34..42 and 9 marks and length 44..52,
#       a variant's summary must separate the shortest lengths (D <= Dopt+2) from the longest (D >= Dopt+6) with
#       |AUC - 0.5| >= 0.15 AND beat the 95th percentile of a control where each ruler's gap ORDER is shuffled (40 shuffles).
#   K3 (Sidon vs one repeat): same summaries, Golomb rulers against near-misses (one interior mark of an enumerated ruler moved
#       by 1..3 so that exactly one distance repeats; same mark count and length); |AUC - 0.5| >= 0.15 required.  A reading that only marks repeats after counting them is a display.
import numpy as np, itertools, json, random, time
W=3+2*2**0.5
OPT={8:[0,1,4,9,15,22,32,34],9:[0,1,5,12,25,27,35,41,44],10:[0,1,6,10,23,26,34,41,53,55],
 11:[0,1,4,13,28,33,47,54,64,70,72],12:[0,2,6,24,29,40,43,55,68,75,76,85],
 13:[0,2,5,25,37,43,59,70,85,89,98,99,106],14:[0,4,6,20,35,52,59,77,78,86,89,99,122,127],
 15:[0,4,20,30,57,59,62,76,100,111,123,136,144,145,151],16:[0,1,4,11,26,32,56,68,76,115,117,134,150,163,168,177]}
DOPT={k:v[-1] for k,v in OPT.items()}
phi=(1+5**.5)/2
GEOM={"right angle (octahedral arms)":np.eye(3),
      "tetrahedral arms (109.47 deg)":np.array([[1,1,1],[1,-1,-1],[-1,1,-1]],float),
      "icosahedral arms (63.43 deg)":np.array([[0,1,phi],[0,-1,phi],[1,phi,0]],float)}
for g in GEOM: GEOM[g]=GEOM[g]/np.linalg.norm(GEOM[g],axis=1)[:,None]

def arms(A,rule):
    A=np.asarray(A); g=np.diff(A); n=len(g)-1      # one arm per step t (between gap t and t+1)
    if rule=="gap size mod 3": return (g[1:]%3)
    if rule=="start mark mod 3 (where the step sits)": return (A[1:-1]%3)
    if rule=="landing mark mod 3": return (A[2:]%3)
    if rule=="gap rank tercile": r=np.argsort(np.argsort(g)); t=(3*r)//len(g); return t[1:]
    if rule=="cyclic i-j-k by position": return np.arange(n)%3
    if rule=="turn pattern (grow/shrink)":
        z=g[1:]/g[:-1]; up=z>1; prev=np.r_[up[0],up[:-1]]
        return np.where(up&prev,0,np.where(~up&~prev,1,2))
RULES=["gap size mod 3","start mark mod 3 (where the step sits)","landing mark mod 3","gap rank tercile","cyclic i-j-k by position","turn pattern (grow/shrink)"]

def gam(z): return (z-1)/(z+1)
def oplus(a,b): return (a+b)/(1+a*b)

# ---------- charts: Smith and Snell, calibrated on every face they are used on ----------
CAL={"smith_S1":0.0,"smith_ride":0.0,"snell_S4":0.0,"snell_RT":0.0,"faces":0}
def snell_te(n1,n2,th):
    ci=np.cos(th); st=n1*np.sin(th)/n2; ct=np.sqrt(1-st**2+0j)
    r=(n1*ci-n2*ct)/(n1*ci+n2*ct); return r,ct
def calibrate(A):
    g=np.diff(np.asarray(A,float)); z=g[1:]/g[:-1]
    if len(z)>=2:
        CAL["smith_S1"]=max(CAL["smith_S1"],np.max(np.abs(gam(z[1:]*z[:-1])-oplus(gam(z[1:]),gam(z[:-1])))))
        CAL["smith_ride"]=max(CAL["smith_ride"],np.max(np.abs(gam(z[1:]/z[:-1])-oplus(gam(z[1:]),-gam(z[:-1])))))
    n1,n2=g[:-1],g[1:]
    for th in (0.0,0.3,0.7,1.1):
        r,ct=snell_te(n1,n2,th)
        zt=(n2*ct)/(n1*np.cos(th))
        CAL["snell_S4"]=max(CAL["snell_S4"],np.max(np.abs(r+ (zt-1)/(zt+1))))
        T=(n2*ct.real)/(n1*np.cos(th))*np.abs(1+r)**2
        ok=np.abs(ct.imag)<1e-12
        if ok.any(): CAL["snell_RT"]=max(CAL["snell_RT"],np.max(np.abs(np.abs(r[ok])**2+T[ok]-1)))
    CAL["faces"]+=len(z)
def theta_half(z):
    # light from the smaller gap into the larger: n1=1, n2=z>=1. TE reflectance rises from Gamma^2 at 0 to 1 at grazing.
    z=np.maximum(z,1/z); out=np.zeros_like(z); m=gam(z)**2<0.5
    lo=np.zeros(m.sum()); hi=np.full(m.sum(),np.pi/2-1e-12); zz=z[m]
    for _ in range(60):
        mid=(lo+hi)/2; r,_=snell_te(1.0,zz,mid); big=np.abs(r)**2>0.5
        hi=np.where(big,mid,hi); lo=np.where(big,lo,mid)
    out[m]=(lo+hi)/2; return out

# ---------- readings ----------
def boosts(etas,ns):
    c=np.cosh(etas/2)[:,None,None]; s=np.sinh(etas/2)[:,None,None]
    s1=np.array([[0,1],[1,0]],complex); s2=np.array([[0,-1j],[1j,0]]); s3=np.array([[1,0],[0,-1]],complex)
    P=ns[:,0,None,None]*s1+ns[:,1,None,None]*s2+ns[:,2,None,None]*s3
    return c*np.eye(2)+s*P
def read(A,rule,geom,frame):
    g=np.diff(np.asarray(A,float)); z=g[1:]/g[:-1]; ar=arms(A,rule)
    if frame=="ride": z=z[1:]/z[:-1]; ar=ar[1:]
    eta=np.log(z); V=GEOM[geom]; ns=V[ar]
    # loops between consecutive steps
    sg=np.sqrt(np.clip(1-np.sum(ns[1:]*ns[:-1],1)**2,0,1))
    openl=np.sinh(np.abs(eta[1:])/2)*np.sinh(np.abs(eta[:-1])/2)*sg>1
    # word frame
    M=np.eye(2,dtype=complex)
    for B in boosts(eta,ns): M=M@B
    U_,S,Vh=np.linalg.svd(M); d=2*np.log(S[0]); L=np.sum(np.abs(eta))
    U=U_@Vh                                         # unitary part of the polar decomposition M = H U
    U=U/np.sqrt(np.linalg.det(U))
    w=np.real(np.trace(U))/2; w=np.clip(w,-1,1); ang=2*np.arccos(w)
    s1=np.array([[0,1],[1,0]],complex); s2=np.array([[0,-1j],[1j,0]]); s3=np.array([[1,0],[0,-1]],complex)
    ax=np.array([np.imag(np.trace(U@s)) for s in (s1,s2,s3)])
    ax=-ax/ (np.linalg.norm(ax)+1e-300)
    hand=V.sum(0); hand/=np.linalg.norm(hand)
    turn=ang*(ax@hand)/max(1,len(eta))
    return dict(open_share=float(openl.mean()) if len(openl) else 0.0, any_open=bool(openl.any()), dL=float(d/L) if L>0 else 0.0, turn=float(turn))
def scalar_read(A):
    g=np.diff(np.asarray(A,float)); z=g[1:]/g[:-1]; zz=np.maximum(z,1/z)
    return dict(open_share=float((zz>W).mean()), any_open=bool((zz>W).any()), snell=float(np.mean(theta_half(z))))

# ---------- data ----------
def golomb_all(k,Dmax,Dmin):
    out=[]
    def go(A,used):
        if len(A)==k:
            if Dmin<=A[-1]<=Dmax: out.append(tuple(A))
            return
        last=A[-1]; left=k-len(A)
        for x in range(last+1,Dmax-(left-1)+1):
            ds=[x-a for a in A]
            if any(d in used for d in ds): continue
            go(A+[x],used|set(ds))
    go([0],set())
    # canonical: keep one of each mirror pair (lexicographically smaller gap tuple)
    keep=[]
    for A in out:
        g=tuple(np.diff(A));
        if g<=g[::-1]: keep.append(A)
    return keep
def one_repeat(base,n,rng):
    # near-misses: every way to move one interior mark of an enumerated ruler by 1..3 so that exactly one distance
    # repeats (same mark count, same length); all distinct ones are listed, then n are drawn (or all, if fewer)
    out=set()
    for B in base:
        for i in range(1,len(B)-1):
            for dx in (-3,-2,-1,1,2,3):
                A=list(B); A[i]+=dx; A=tuple(sorted(A))
                if len(set(A))<len(A) or A[0]!=0 or A[-1]!=B[-1]: continue
                ds=[y-x for x,y in itertools.combinations(A,2)]
                if len(ds)-len(set(ds))==1: out.add(A)
    out=sorted(out); return out if len(out)<=n else rng.sample(out,n)
def auc(pos,neg):
    from scipy.stats import rankdata
    pos=np.asarray(pos,float); neg=np.asarray(neg,float); r=rankdata(np.r_[pos,neg])
    return (r[:len(pos)].sum()-len(pos)*(len(pos)+1)/2)/(len(pos)*len(neg))

# ---------- batch versions (same definitions, all rulers of one mark count at once) ----------
SIG=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.array([[1,0],[0,-1]],complex)]
def arms_b(A,rule):
    g=np.diff(A,axis=1)
    if rule=="gap size mod 3": return g[:,1:]%3
    if rule=="start mark mod 3 (where the step sits)": return A[:,1:-1]%3
    if rule=="landing mark mod 3": return A[:,2:]%3
    if rule=="gap rank tercile":
        r=np.argsort(np.argsort(g,axis=1),axis=1); return ((3*r)//g.shape[1])[:,1:]
    if rule=="cyclic i-j-k by position": return np.broadcast_to(np.arange(g.shape[1]-1)%3,(len(A),g.shape[1]-1))
    if rule=="turn pattern (grow/shrink)":
        z=g[:,1:]/g[:,:-1]; up=z>1; prev=np.concatenate([up[:,:1],up[:,:-1]],1)
        return np.where(up&prev,0,np.where(~up&~prev,1,2))
def read_b(A,rule,geom,frame):
    A=np.asarray(A,float); g=np.diff(A,axis=1); z=g[:,1:]/g[:,:-1]; ar=arms_b(A.astype(int),rule)
    if frame=="ride": z=z[:,1:]/z[:,:-1]; ar=ar[:,1:]
    eta=np.log(z); V=GEOM[geom]; ns=V[ar]                 # (N,T,3)
    sg=np.sqrt(np.clip(1-np.sum(ns[:,1:]*ns[:,:-1],2)**2,0,1))
    openl=np.sinh(np.abs(eta[:,1:])/2)*np.sinh(np.abs(eta[:,:-1])/2)*sg>1
    P=sum(ns[...,i,None,None]*SIG[i] for i in range(3))
    B=np.cosh(eta/2)[...,None,None]*np.eye(2)+np.sinh(eta/2)[...,None,None]*P
    M=np.broadcast_to(np.eye(2,dtype=complex),(len(A),2,2)).copy()
    for t in range(B.shape[1]): M=M@B[:,t]
    U_,S,Vh=np.linalg.svd(M); d=2*np.log(S[:,0]); L=np.abs(eta).sum(1)
    U=U_@Vh; U=U/np.sqrt(np.linalg.det(U))[:,None,None]
    w=np.clip(np.real(np.trace(U,axis1=1,axis2=2))/2,-1,1); ang=2*np.arccos(w)
    ax=-np.stack([np.imag(np.trace(U@s,axis1=1,axis2=2)) for s in SIG],1)
    ax=ax/(np.linalg.norm(ax,axis=1)[:,None]+1e-300)
    hand=V.sum(0); hand/=np.linalg.norm(hand)
    return dict(open_share=openl.mean(1), any_open=openl.any(1), dL=np.where(L>0,d/np.maximum(L,1e-300),0), turn=ang*(ax@hand)/eta.shape[1])
def scalar_b(A):
    A=np.asarray(A,float); g=np.diff(A,axis=1); z=g[:,1:]/g[:,:-1]; zz=np.maximum(z,1/z)
    th=theta_half(z.ravel()).reshape(z.shape)
    return dict(open_share=(zz>W).mean(1), any_open=(zz>W).any(1), snell=th.mean(1))
if __name__=='__main__':
    t0=time.time(); data={}
    for k in (8,9):
        data[k]=golomb_all(k,DOPT[k]+8,DOPT[k])
        assert tuple(OPT[k]) in data[k] or tuple(DOPT[k]-np.array(OPT[k][::-1])) in data[k], "positive control: optimum missing"
    print("Golomb rulers enumerated:",{k:len(v) for k,v in data.items()},round(time.time()-t0,1),"s")
    for k in OPT: calibrate(OPT[k])
    for k in data:
        for A in data[k]: calibrate(A)
    print("chart calibration (worst miss):",CAL)
    assert max(CAL["smith_S1"],CAL["smith_ride"],CAL["snell_S4"],CAL["snell_RT"])<1e-10, "chart calibration failed"
    rng=random.Random(2026)
    reps={k:np.array(one_repeat(data[k],len(data[k]),rng)) for k in data}
    D={k:np.array(data[k]) for k in data}
    Sm={k:D[k][D[k][:,-1]<=DOPT[k]+2] for k in D}; Lg={k:D[k][D[k][:,-1]>=DOPT[k]+6] for k in D}
    rr=np.random.default_rng(7); SH=[]
    for _ in range(40):
        def shuf(X):
            g=np.diff(X,axis=1); g=np.take_along_axis(g,np.argsort(rr.random(g.shape),axis=1),1)
            return np.concatenate([np.zeros((len(X),1),int),np.cumsum(g,1)],1)
        SH.append(({k:shuf(Sm[k]) for k in D},{k:shuf(Lg[k]) for k in D}))
    print("short/long counts:",{k:(len(Sm[k]),len(Lg[k])) for k in D})
    variants=[("scalar wall (the first test)",None,None,None)]+[(f"{r} | {g} | {f}",r,g,f) for r in RULES for g in GEOM for f in ("fixed","ride")]
    rows=[]
    for name,r,g,f in variants:
        summ=(lambda X: scalar_b(X)) if r is None else (lambda X,r=r,g=g,f=f: read_b(X,r,g,f))
        k1=int(sum(bool(summ(np.array([OPT[k]]))["any_open"][0]) for k in OPT))
        row={"variant":name,"K1_optimal_rulers_with_open_loop":k1,"K1":"pruning holds" if k1==0 else "failed this way"}
        keys=["open_share","snell"] if r is None else ["open_share","dL","turn"]
        SS={k:summ(Sm[k]) for k in D}; LL={k:summ(Lg[k]) for k in D}; GG={k:summ(D[k]) for k in D}; RR={k:summ(reps[k]) for k in D}
        SHS=[({k:summ(a[k]) for k in D},{k:summ(b[k]) for k in D}) for a,b in SH]
        for key in keys:
            cat=lambda X: np.concatenate([X[k][key] for k in D]).astype(float)
            a=auc(cat(SS),cat(LL)); q95=float(np.quantile([abs(auc(cat(x),cat(y))-0.5) for x,y in SHS],0.95))
            a3=auc(cat(GG),cat(RR))
            row[f"K2_{key}_AUC"]=round(float(a),3); row[f"K2_{key}_shuffle95"]=round(q95,3); row[f"K3_{key}_AUC"]=round(float(a3),3)
            row[f"K2_{key}"]="held" if (abs(a-0.5)>=0.15 and abs(a-0.5)>q95) else "failed this way"
            row[f"K3_{key}"]="held" if abs(a3-0.5)>=0.15 else "failed this way"
        rows.append(row); print(row,flush=True)
    json.dump(dict(calibration={k:float(v) for k,v in CAL.items()},counts={k:len(v) for k,v in data.items()},rows=rows),open("RIDE_RULER_01.json","w"),indent=1)
    print("done",round(time.time()-t0,1),"s")
