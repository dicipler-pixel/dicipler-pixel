#!/usr/bin/env python3
"""GAP_09 clock arm (pre-registered in GAP_09_PREDECLARATION.md): the two-lamp clock row as ONE
extra closure event on the same eight fibers + control. Real key and shuffled key (seed 99,
reset per fiber). Staged survivors compared beside the frozen baseline pairs_to_empty."""
import random, subprocess, os, numpy as np, time, csv, json
HERE=os.path.dirname(os.path.abspath(__file__)); W=os.path.join(HERE,'..','staged','work')
EXE=os.path.join(W,'gap09_clock')
d=json.load(open(os.path.join(HERE,'..','GAP_09_OPENMATH.json')))
fibers=[(f['triple'],f['first']) for f in d['fibers']]
fibers.append(((56,68,76),None))  # the control at D=177
rows=[]; t0=time.time()
for tr,base in fibers:
    D=177 if tr==(56,68,76) else 176
    a,b,c=tr
    kd=os.path.join(W,f'clk_{a}_{b}_{c}.bin')
    n=int(subprocess.check_output([EXE,'16',str(D),str(a),str(b),str(c),'clockdump',kd],cwd=W,text=True).strip())
    r_real=subprocess.check_output([EXE,'16',str(D),str(a),str(b),str(c),'clockrun'],cwd=W,text=True).strip()
    # shuffled control: permute the clock keys (seed 99 fresh per fiber), keep atom order
    arr=np.fromfile(kd,dtype=np.uint32)
    rng=np.random.default_rng(99); rng.shuffle(arr); arr.tofile(kd)
    r_shuf=subprocess.check_output([EXE,'16',str(D),str(a),str(b),str(c),'clockshuf',kd],cwd=W,text=True).strip()
    os.remove(kd)
    seq_real=list(map(int,r_real.split(','))); seq_shuf=list(map(int,r_shuf.split(',')))
    def first(seq): return next((j for j,v in enumerate(seq[1:],1) if v==0),None)
    fr,fs=first(seq_real),first(seq_shuf)
    rows.append((tr,n,base,fr,fs))
    print(f"{tr}: cand {n:,} baseline {base} clock-arm {fr} shuffled-clock {fs} [{time.time()-t0:.0f}s]",flush=True)
with open(os.path.join(HERE,'..','GAP_09_CLOCK_ARM_OPENMATH.csv'),'w',newline='') as f:
    w=csv.writer(f); w.writerow(['fiber','candidates','baseline_pairs_to_empty','clock_arm_pairs_to_empty','shuffled_clock_pairs_to_empty'])
    for tr,n,base,fr,fs in rows:
        w.writerow(['-'.join(map(str,tr)),n,base if base else 'not emptied',fr if fr is not None else 'not emptied',fs if fs is not None else 'not emptied'])
imp=sum(1 for tr,n,base,fr,fs in rows if base and fr is not None and fr<base)
print(f'CLOCK ARM: improves {imp} of 8 test fibers (baseline {sum(1 for r in rows if r[2])} emptiable)',flush=True)
