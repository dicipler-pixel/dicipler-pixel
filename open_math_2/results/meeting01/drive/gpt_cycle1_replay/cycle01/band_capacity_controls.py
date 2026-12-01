# SCRIPT: band_capacity_controls
# Reject the oscillation bound as a standalone obstruction if the old quadratic family can pass it.
from fractions import Fraction as F
from pathlib import Path
import sys,os,io,contextlib
base=Path(__file__).resolve().parents[1]/'meeting01_codex'
sys.path.insert(0,str(base))
import MEETING_01_Codex_v1 as ctrl
def test(a):
    k=len(a);n=k-1
    g=F(a[-1]-a[0],n)
    jitter=[x-a[0]-i*g for i,x in enumerate(a)]
    B=max(jitter)-min(jitter)
    bound,t=max((F((t+1)*n-t*(t+1)//2-t*g-1,2),t) for t in range(n))
    return B,bound,t
def main():
    os.chdir(base);old=ctrl.measure;rows=[]
    def wrapper(name,f,a):
        rows.append((name,a));return old(name,f,a)
    ctrl.measure=wrapper
    try:
        with contextlib.redirect_stdout(io.StringIO()):ctrl.main()
    finally:ctrl.measure=old
    print('name k actual_oscillation necessary_minimum rank_offset')
    for name,a in rows:
        b,f,t=test(a);assert b>=f;print(name,len(a),b,f,t)
    for s in range(251):
        a=[i*234+(i+s)**2%251-s**2%251 for i in range(252)]
        b,f,t=test(a); print('adversary'+str(s),len(a),b,f,t)
    print('controls',len(rows))
if __name__=='__main__':main()
