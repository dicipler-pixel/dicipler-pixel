#!/usr/bin/env python3
"""S6 completion: seed-99 first-four gap-key shuffles for the NINE skipped GAP-08 fibers.
Convention (documented in the team's final-shuffles addendum): fresh numpy default_rng(99) per
fiber; window keys left alone; exact shuffle read via the engine's dump/shuffle modes."""
import numpy as np, subprocess, os, tempfile, csv, time
HERE=os.path.dirname(os.path.abspath(__file__))
EXE=os.path.join(HERE,'..','staged','gap_disk_v2')
FIBERS=[('52-63-80',3913133),('61-79-93',5294296),('66-85-103',4860479),('65-84-99',4141359),
        ('66-67-87',7203559),('58-62-72',3694557),('65-81-103',4035469),('63-70-83',7133717),
        ('45-71-84',3860866)]
out=[]
t0=time.time()
for lab,cand in FIBERS:
    a,b,c=map(int,lab.split('-'))
    with tempfile.TemporaryDirectory(dir=os.path.dirname(EXE)) as td:
        keys=os.path.join(td,'keys.bin')
        n=int(subprocess.check_output([EXE,'15','150',str(a),str(b),str(c),'dump',keys],cwd=os.path.dirname(EXE),text=True).strip())
        assert n==cand,(lab,n,cand)
        arr=np.memmap(keys,mode='r+',dtype=np.uint8,shape=(n,4))
        rng=np.random.default_rng(99)          # fresh per fiber (documented convention)
        for j in range(4):
            g=arr[:,j].astype(np.int64); rng.shuffle(g); arr[:,j]=g
        arr.flush(); del arr
        got,surv=map(int,subprocess.check_output([EXE,'15','150',str(a),str(b),str(c),'shuffle',keys],cwd=os.path.dirname(EXE),text=True).split(','))
        assert got==n
    out.append((lab,n,surv))
    print(f'{lab}: candidates {n:,} shuffled-4 survivors {surv:,} (removed beyond window {n-surv}) [{time.time()-t0:.0f}s]',flush=True)
with open(os.path.join(HERE,'..','S6_skipped_shuffles_OPENMATH.csv'),'w',newline='') as f:
    w=csv.writer(f); w.writerow(['fiber','candidates','survivors_window_plus_4_shuffled_gap_partitions'])
    for r in out: w.writerow(r)
print('S6 shuffle manifest complete',flush=True)
