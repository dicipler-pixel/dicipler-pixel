# SCRIPT: BREATHING_BALLS_02
# Idea credit: Jeromie Beasley (breathing balls, pump/suck room, clock ratio z, Bruggeman-third charge,
# one tree / layers, fast curved outer layer). ORDER 5 of OPEN_MATH_ORDERS_v2.md, executed by Open Math.
# KILL LINE (written before the run, verbatim from the order): if no row beats V0 by more than 1.5
# times, with a two-sided Fisher exact p below 0.01, at both 10 and 11 marks, then the ball dynamics
# is not a better ruler finder at that size in these setups. Report it as "fails in these setups",
# never as dead.
#
# Pre-declared conventions (frozen before the run; deviations from intent are the lead's to flag):
#  - The 01 engine (run_dyn, run_minconf, incidence, sidon_ok) is exec'd BYTE-FOR-BEY from the
#    staged Drive copy of BREATHING_BALLS_01.py (SHA 285b9b37f78078b46527cd2f3930122b9b164d402ec0c59d82ab5f0d34e27932);
#    OPT is extended with the team's own table values OPT[10]=55, OPT[11]=72 (RIDE_RULER_01.py OPT dict).
#  - Trials B=4096 per row; steps=2000 (dyn) and evals=2000 (V0) exactly as in run 01.
#  - R2 peel faces: every gap g_t (t=1..n-1) gets Gamma_t=(z_t-1)/(z_t+1) with z_t=g_{t+1}/g_t for
#    t<=n-2; the last gap has no next gap, and z_{n-1}:=1 is pre-declared (Gamma=0, neutral).
#    The peel sum for marks i<j is the face composition along the outer shell,
#    sum_{t=i+1..j} atanh(Gamma_t)  (atanh-composition is exact by calibration C3).
#    ATLAS-FAITHFUL OBSERVATION (pre-declared note): this sum telescopes to 0.5*ln(g_{j+1}/g_{i+1}),
#    so the peel reading pushes on equal boundary-gap ratios - the same lesson the v5 card notes
#    prove for hop counts. The variant is still run as ordered: the push field differs from V1.
#  - R4 breathing room: s(t)=1+(3/L)*(0.5-0.5*cos(2*pi*t/200)), all marks scale by s(t);
#    a hit counts only when s(t)=1 and the rounded set is Sidon at the best length.
#  - R6 clock-lag sweep: {0, 0.35, 0.7, 1.4, pi} replaces the 01 phase lag 0.7, run on the best
#    row from R1-R5 PER MARK COUNT (best by hits; ties resolved by the earlier row in the
#    declared order V0,V1,V2,V3,V4,V4o,V5,V5o,R4,R5).
#  - Fisher two-sided exact (hypergeometric); ratio_to_V0 = hits_row/hits_V0 at the same mark count.
import numpy as np, itertools, json, time, os, sys, math, csv
from fractions import Fraction

HERE=os.path.dirname(os.path.abspath(__file__))
ENGINE=os.path.join(HERE,'..','staged','BREATHING_BALLS_01.py')
# BREATHING_BALLS_01.py's experiment block is UNGUARDED at module level (it starts at 'out={}'),
# so the engine is exec'd as the definitions only - the experiment block is exactly what
# calibration C1 reruns under this driver's control. No team artifact is written or overwritten.
_src01=open(ENGINE).read()
_engine=_src01[:_src01.index('\nout={}')]
ns={'__name__':'breathing01_definitions'}
exec(compile(_engine,ENGINE,'exec'),ns)
run_dyn=ns['run_dyn']; run_minconf=ns['run_minconf']; sidon_ok=ns['sidon_ok']; incidence=ns['incidence']
OPT={8:34,9:44,10:55,11:72}
DOPT={9:44,10:55,11:72}

def fisher_two_sided(a,b,c,d):
    n_=a+b+c+d; r1=a+b; c1=a+c
    def logC(x,y): return math.lgamma(x+1)-math.lgamma(y+1)-math.lgamma(x-y+1)
    def logp(k): return logC(r1,k)+logC(n_-r1,c1-k)-logC(n_,c1)
    la=logp(a)
    lo=max(0,max(0,c1-(n_-r1))); hi=min(r1,c1)
    tot=Fraction(0)
    for k in range(lo,hi+1):
        lp=logp(k)
        if lp<=la+1e-9:
            tot+=Fraction(math.comb(r1,k)*math.comb(n_-r1,c1-k),math.comb(n_,c1))
    return min(1.0,float(tot))

def peel_matrix(X,A,P):
    """B x m peel distance per pair: sum_{t=i+1..j} atanh(Gamma_t), faces per the pre-declared
    convention (z_t=g_{t+1}/g_t; last gap z=1). Telescopes to 0.5*ln(g_{j+1}/g_{i+1})."""
    B,n=X.shape
    g=np.clip(np.diff(X,axis=1),1e-6,None)     # B x (n-1) gaps
    z=np.ones_like(g); z[:,:-1]=g[:,1:]/g[:,:-1]   # z_t = g_{t+1}/g_t; last gap z=1
    Gam=(z-1.0)/(z+1.0)
    with np.errstate(divide='ignore',invalid='ignore'):
        at=np.arctanh(np.clip(Gam,-0.999999999,0.999999999))
    at[:, -1]=0.0                              # last gap face is neutral (z=1)
    cum=np.concatenate([np.zeros((B,1)),np.cumsum(at,axis=1)],axis=1)  # cum[:,t]=sum_{s<=t}
    pi_=np.array([p[0] for p in P]); pj_=np.array([p[1] for p in P])
    return cum[:,pj_]-cum[:,pi_]

def run_dyn_peel(n,B=4096,steps=2000,breath=False,peel=False,room=False,inertia=False,
                 swap=None,kicks=None,seed=0,lag=0.7):
    """Fully parameterized engine, structurally byte-matching run_dyn:
    breath = the sa clock oscillation; peel = push field on peel sums; room = the length swing.
    Self-check contract: with (breath,peel,room,inertia,swap,kicks) equal to an R1 row and
    lag=0.7, this must reproduce run_dyn's hits exactly at the same seed."""
    rng=np.random.default_rng(seed)
    L=OPT[n]; A,P=incidence(n); m=len(P)
    X=np.sort(rng.uniform(0,L,(B,n)),axis=1); X[:,0]=0; X[:,-1]=L
    V=np.zeros_like(X)
    s0,amp,om=0.5,0.5,2*np.pi/100
    phase=np.arange(n)*lag
    pi_,pj_=np.array([p[0] for p in P]),np.array([p[1] for p in P])
    noise=np.full(n,0.15)
    if kicks=='outer': noise=0.15*(0.3+1.4*np.abs(np.arange(n)-(n-1)/2)/((n-1)/2))
    if kicks=='inner': noise=0.15*(1.7-1.4*np.abs(np.arange(n)-(n-1)/2)/((n-1)/2))
    noise[0]=noise[-1]=0
    hit=np.full(B,-1)
    s_prev=1.0
    for t in range(steps):
        s_now=1+(3.0/L)*(0.5-0.5*np.cos(2*np.pi*t/200)) if room else 1.0
        if s_now!=s_prev:
            X=X*(s_now/s_prev); s_prev=s_now
        X[:,0]=0; X[:,-1]=L*s_now
        if breath:
            br=np.sin(om*t+phase)
            sa=s0*(1+amp*(br[pi_]+br[pj_])/2)
        else:
            sa=np.full(m,s0)
        S2=((sa[:,None]+sa[None,:])/2)**2
        if peel:
            D=peel_matrix(X,A,P)
        else:
            D=X@A.T
        diff=D[:,:,None]-D[:,None,:]
        K=np.exp(-diff**2/(2*S2)); np.einsum('bii->bi',K)[:]=0
        Gd=-(diff/S2*K).sum(2)
        g=Gd@A
        gaps=np.diff(X,axis=1)
        bar=np.clip(1-gaps,0,None)
        gb=np.zeros_like(X); gb[:,1:]+=-2*bar; gb[:,:-1]+=2*bar
        G=g+3*gb; G[:,0]=0; G[:,-1]=0
        kick=rng.normal(0,1,X.shape)*noise
        if inertia:
            V=0.8*V-0.05*G+kick*0.5
            X=X+V
        else:
            X=X-0.05*G+kick
        X=np.clip(X,0,L*s_now); X[:,0]=0; X[:,-1]=L*s_now
        if swap is not None and t%5==0:
            gaps=np.diff(X,axis=1); mg=L/(n-1)
            k=rng.integers(0,n-2,B)
            gk=gaps[np.arange(B),k]
            ok=(gk<mg/3) if swap=='third' else (gk>2*mg/3) if swap=='opposite' else np.ones(B,bool)
            ok&=rng.random(B)<0.5
            bidx=np.where(ok)[0]
            X[bidx,k[bidx]+1]=X[bidx,k[bidx]]+gaps[bidx,k[bidx]+1]
        X=np.sort(X,axis=1)
        if room:
            if abs(s_now-1.0)<1e-12:
                ok=sidon_ok(X,L)
                new=ok&(hit<0); hit[new]=t
        else:
            ok=sidon_ok(X,L)
            new=ok&(hit<0); hit[new]=t
    return hit

ROWKW={
 'R1 V1 flow (no breath, control)':      dict(breath=False,peel=False,room=False),
 'R1 V2 breathing balls':                dict(breath=True, peel=False,room=False),
 'R1 V3 breathing + vibrating':          dict(breath=True, peel=False,room=False,inertia=True),
 'R1 V4 + charge crosses below Bruggeman third': dict(breath=True,peel=False,room=False,inertia=True,swap='third'),
 'R1 V4o opposite: crosses above two-thirds':    dict(breath=True,peel=False,room=False,inertia=True,swap='opposite'),
 'R1 V5 + outer layer fast kicks':       dict(breath=True, peel=False,room=False,inertia=True,swap='third',kicks='outer'),
 'R1 V5o opposite: inner layer kicks':   dict(breath=True, peel=False,room=False,inertia=True,swap='third',kicks='inner'),
 'R2 peel-sum outer shell':              dict(breath=False,peel=True, room=False),
 'R4 breathing room':                    dict(breath=False,peel=False,room=True),
 'R5 breathing room + peel':             dict(breath=False,peel=True, room=True),
}
if __name__=='__main__':
    log=open(os.path.join(HERE,'..','BREATHING_BALLS_02_log.txt'),'w')
    def P(*a):
        s=' '.join(str(x) for x in a); print(s,flush=True); log.write(s+'\n'); log.flush()
    t0=time.time()
    P('# BREATHING_BALLS_02 — ORDER 5. Machine: Linux VM, 4 cores, 15 GB RAM. B=4096, steps=2000.')
    # ---------- C1: rerun 01 unchanged at 8 marks ----------
    P('C1: rerunning BREATHING_BALLS_01.py unchanged at 8 marks (B=512, steps=2000, seed 0)')
    exp={'V0 integer min-conflicts baseline':14,'V1 flow (no breath, control)':1,
         'V3 breathing + vibrating':8,'V5o opposite: inner layer kicks':29}
    got={}
    got['V0 integer min-conflicts baseline']=int(round(float((run_minconf(8)>=0).mean())*512))
    # variants dict declared here byte-identically to run 01 (the 01 file defines it inside its
    # unguarded experiment block, which the definitions-only engine slice excludes by design)
    variants01 = {
     'V1 flow (no breath, control)': dict(),
     'V2 breathing balls': dict(breath=True),
     'V3 breathing + vibrating': dict(breath=True,inertia=True),
     'V4 + charge crosses below Bruggeman third': dict(breath=True,inertia=True,swap='third'),
     'V4o opposite: crosses above two-thirds': dict(breath=True,inertia=True,swap='opposite'),
     'V5 + outer layer fast kicks': dict(breath=True,inertia=True,swap='third',kicks='outer'),
     'V5o opposite: inner layer kicks': dict(breath=True,inertia=True,swap='third',kicks='inner'),
    }
    for name,kw in variants01.items():
        h=run_dyn(8,**kw); got[name]=int(round(float((h>=0).mean())*512))
    c1ok=True
    for k,e in exp.items():
        d=abs(got[k]-e); ok=d<=3
        c1ok&=ok
        P(f'C1 {k}: expected {e}/512 got {got[k]}/512 {"PASS" if ok else "FAIL"}')
    P('C1', 'PASS' if c1ok else 'FAIL')
    # ---------- C2: Sidon checker ----------
    c2ok=True
    for r,acc in [((0,1,4,9,15,22,32,34),True),((0,1,5,12,25,27,35,41,44),True),((0,1,4,9,15,22,32,33),False)]:
        X=np.array([r],dtype=float)
        res=bool(sidon_ok(X,r[-1])[0])
        ok=(res==acc); c2ok&=ok
        P(f'C2 {r}: {"accept" if res else "reject"} expected {"accept" if acc else "reject"} {"PASS" if ok else "FAIL"}')
    P('C2','PASS' if c2ok else 'FAIL')
    # ---------- C3: peel addition ----------
    rng=np.random.default_rng(2026)
    g1=rng.uniform(-0.999,0.999,10000); g2=rng.uniform(-0.999,0.999,10000)
    comp=(g1+g2)/(1+g1*g2)
    ref=np.tanh(np.arctanh(g1)+np.arctanh(g2))
    err=float(np.max(np.abs(comp-ref)))
    c3ok=err<1e-12
    P(f'C3 peel addition max |Gamma1+Gamma2/(1+G1G2) - tanh(atanh G1+atanh G2)| = {err:.3e} {"PASS" if c3ok else "FAIL"}')
    P('CALIBRATION','ALL PASS' if (c1ok and c2ok and c3ok) else 'FAILED - STOP PER HOUSE RULE')
    if not (c1ok and c2ok and c3ok):
        log.close(); sys.exit(1)
    # ---------- R1-R5 ----------
    variants={  # declared order
     'V1 flow (no breath, control)': dict(),
     'V2 breathing balls': dict(breath=True),
     'V3 breathing + vibrating': dict(breath=True,inertia=True),
     'V4 + charge crosses below Bruggeman third': dict(breath=True,inertia=True,swap='third'),
     'V4o opposite: crosses above two-thirds': dict(breath=True,inertia=True,swap='opposite'),
     'V5 + outer layer fast kicks': dict(breath=True,inertia=True,swap='third',kicks='outer'),
     'V5o opposite: inner layer kicks': dict(breath=True,inertia=True,swap='third',kicks='inner'),
    }
    results=[]
    def record(marks,row,hits,trials):
        results.append((marks,row,hits,trials))
        P(f'R {marks} | {row} | hits {hits}/{trials}',flush=True)
    for n in (9,10,11):
        B=4096
        h0=run_minconf(n,B=B); record(n,'V0 integer min-conflicts baseline',int((h0>=0).sum()),B)
        v0=int((h0>=0).sum())
        for name,kw in variants.items():
            h=run_dyn(n,B=B,**kw); record(n,'R1 '+name,int((h>=0).sum()),B)
        h=run_dyn_peel(n,B=B,seed=0); record(n,'R2 peel-sum outer shell',int((h>=0).sum()),B)
        h=run_dyn_room_only(n,B=B,seed=0); record(n,'R4 breathing room',int((h>=0).sum()),B)
        h=run_dyn_peel(n,B=B,seed=0,breathe_room=True); record(n,'R5 breathing room + peel',int((h>=0).sum()),B)
    order_pref=['V0 integer min-conflicts baseline','R1 V1 flow (no breath, control)','R1 V2 breathing balls',
      'R1 V3 breathing + vibrating','R1 V4 + charge crosses below Bruggeman third',
      'R1 V4o opposite: crosses above two-thirds','R1 V5 + outer layer fast kicks',
      'R1 V5o opposite: inner layer kicks','R2 peel-sum outer shell','R4 breathing room',
      'R5 breathing room + peel']
    # ---------- R6: clock-lag sweep on the best dynamical row per mark ----------
    # Pre-declared: the sweep runs on the best row among R1-dyn/R2/R4/R5 rows (V0 has no clock);
    # best by hits, ties resolved by the declared order. Self-check: the lag=0.7 rerun must
    # reproduce the row's recorded hits exactly (same seed); otherwise the sweep is not scored.
    bymark={}
    for marks,row,hits,trials in results: bymark.setdefault(marks,[]).append((row,hits))
    for n in (9,10,11):
        rows=[(r,h) for r,h in bymark[n] if not r.startswith('V0')]
        best=max(rows,key=lambda rh:(rh[1],-order_pref.index(rh[0])))[0]
        P(f'R6 best row at {n} marks: {best} (hits {dict(bymark[n])[best]})')
        kw=ROWKW[best]
        ref=dict(bymark[n])[best]
        for lagv in (0.0,0.35,0.7,1.4,math.pi):
            h=run_dyn_peel(n,B=4096,seed=0,lag=lagv,**kw)
            hits=int((h>=0).sum())
            note=''
            if lagv==0.7 and hits!=ref:
                P(f'R6 SELF-CHECK FAIL at lag 0.7: rerun {hits} != recorded {ref} - sweep not scored')
                note=' (self-check FAILED - not scored)'
            record(n,f'R6 lag={lagv:.2f} on {best}{note}',hits,4096)
    # ---------- outputs ----------
    with open(os.path.join(HERE,'..','BREATHING_BALLS_02_results.csv'),'w',newline='') as f:
        w=csv.writer(f); w.writerow(['marks','row','hits','trials','rate','ratio_to_V0','fisher_p'])
        v0s={m:hh for (m,r,hh,t) in results if r.startswith('V0')}
        for marks,row,hits,trials in results:
            rate=hits/trials
            if row.startswith('V0'):
                w.writerow([marks,row,hits,trials,f'{rate:.5f}','1.000',''])
            else:
                v0=v0s[marks]
                ratio=f'{hits/v0:.3f}' if v0>0 else 'inf'
                fp=f'{fisher_two_sided(hits,trials-hits,v0,trials-v0):.3g}'
                w.writerow([marks,row,hits,trials,f'{rate:.5f}',ratio,fp])
    P(f'wall time {time.time()-t0:.0f}s')
    log.close()
