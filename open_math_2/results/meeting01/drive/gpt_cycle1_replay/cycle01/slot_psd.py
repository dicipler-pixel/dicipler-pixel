# SCRIPT: slot_psd
# Reject a pseudo-law as PSD if the exact principal quadratic form of (1,total occupancy) has negative determinant.
from fractions import Fraction as F
from pathlib import Path
import os,sys
from itertools import combinations
from collections import Counter
import contextlib,io
base=Path(__file__).resolve().parents[1]/'meeting01_codex'
sys.path.insert(0,str(base))
import MEETING_01_Codex_v1 as controls
def matrix(s):return s-s*s
def main():
    os.chdir(base)
    panel=[];old=controls.measure
    def collect(name,f,a):panel.append((name,a));return old(name,f,a)
    controls.measure=collect
    try:
        with contextlib.redirect_stdout(io.StringIO()):controls.main()
    finally:controls.measure=old
    for n,a in panel:
        counts=Counter(b-a0 for a0,b in combinations(a,2))
        assert all(matrix(v)>=0 for v in counts.values())
    print('honest controls',len(panel),'all occupied slots pass')
    for p,G in [(7,6),(251,234)]:
        a=[i*G+(i*i)%p for i in range(p+1)]
        by=Counter(y-x for x,y in combinations(a,2))
        bad=[d for d,t in by.items() if matrix(t)<0]
        print('quadratic p',p,'failed ideal-squarefree slot tests',len(bad))
    for k,q in [(257,12),(65537,12)]:
        s=F(k-3,q*(q-1))
        print('jitter',k,'interior rank-one occupancy',s,'compressed moment determinant',matrix(s))
        assert matrix(s)<0
if __name__=='__main__': main()
