#!/usr/bin/env python3
"""GAP_09 driver — executes the FROZEN pre-declaration (GAP_09_PREDECLARATION.md, SHA 22bafb2b...).
Draw: fresh random.Random(2026); x7 uniform 70..105; x6=x7-U(1..30); x8=x7+U(1..30); triple must be
Sidon with (0,*,*,*,176); keep the FIRST 8 non-empty fibers, no candidate cap, tried<400 safety stop.
Secondary clause: if all 8 land within one half-decade of candidates, extend the same stream until
>=2 fibers exceed 20M candidates. Kill line (frozen): E = pairs - (2.673+7.026*log10(cand_M));
>=5 fibers with E>+2 -> SCALING KILLS; <=1 -> SIZE-STABLE; else UNDECIDED.
Clock arm: pre-registered, run separately after this baseline (it cannot affect the kill line)."""
import random, subprocess, os, math, csv, time, json

HERE=os.path.dirname(os.path.abspath(__file__)); EXE=os.path.join(HERE,'..','staged','work','gap09_run')
def is_sidon(x):
    d=[b-a for j,b in enumerate(x) for a in x[:j]]
    return len(d)==len(set(d))

rnd=random.Random(2026)
kept=[]; tried=0
t0=time.time()
def sizes():
    return [r['cand'] for r in kept]
while tried<400:
    tried+=1
    x7=rnd.randint(70,105); a=rnd.randint(1,30); b=rnd.randint(1,30)
    x6=x7-a; x8=x7+b
    if not is_sidon((0,x6,x7,x8,176)): continue
    p=subprocess.run([EXE,'16','176',str(x6),str(x7),str(x8)],capture_output=True,text=True,cwd=os.path.dirname(EXE))
    if p.returncode!=0:
        print('DRAW FAIL rc',p.returncode,(x6,x7,x8),p.stderr[-200:],flush=True); continue
    cells=list(map(int,p.stdout.strip().split(',')))
    if cells[0]==0: continue
    seq=cells[1:]  # window, after1..after14
    first=next((j for j,v in enumerate(seq) if v==0),None)
    kept.append(dict(tried=tried,triple=(x6,x7,x8),cand=cells[0],win=seq[0],seq=seq[1:],first=first))
    print(f'draw {tried} ({x6},{x7},{x8}): cand {cells[0]:,} window {seq[0]:,} pairs_to_empty {first} [{time.time()-t0:.0f}s]',flush=True)
    # secondary size-spread clause (frozen): need >=2 fibers >20M candidates
    big=sum(1 for c in sizes() if c>20_000_000)
    decade = max(sizes())/min(sizes()) < 10**0.5 if len(sizes())>=2 else True
    if len(kept)>=8 and big>=2: break
    if len(kept)>=8 and not decade and big<2:
        continue  # extend the same stream until >=2 fibers >20M
    if len(kept)>=8 and big>=2: break
print('draw complete:',len(kept),'fibers, tried',tried,f'[{time.time()-t0:.0f}s]',flush=True)
# kill-line evaluation (frozen)
a,b=2.673,7.026
above=0; rowsE=[]
for r in kept:
    pred=a+b*math.log10(r['cand']/1e6)
    E=r['first']-pred if r['first'] is not None else None
    rowsE.append(E)
    if E is not None and E>2: above+=1
    print(f"  fiber {r['triple']}: cand {r['cand']:,} pairs {r['first']} prediction {pred:.1f} E {E if E is None else round(E,2)}",flush=True)
if above>=5: verdict='SCALING KILLS - fixed-gap selection is not size-stable at 16 marks'
elif above<=1: verdict='SIZE-STABLE - the pairs count follows the 15-mark size law through 16 marks'
else: verdict='UNDECIDED - 2-4 fibers above +2; one more size class at 17 marks decides'
print('KILL LINE:',verdict,f'({above} of {len(kept)} fibers with E>+2)',flush=True)
with open(os.path.join(HERE,'..','GAP_09_pairs_k16.csv'),'w',newline='') as f:
    w=csv.writer(f)
    w.writerow(['fiber','candidates','window_only']+['after_%d_pairs'%s for s in range(1,15)]+['pairs_to_empty','prediction','E'])
    for r,E in zip(kept,rowsE):
        w.writerow(['-'.join(map(str,r['triple'])),r['cand'],r['win']]+r['seq']+
                   [r['first'] if r['first'] else 'not emptied',
                    f"{a+b*math.log10(r['cand']/1e6):.1f}", (f"{E:.2f}" if E is not None else 'inf')])
json.dump(dict(fibers=[dict(r) for r in kept],tried=tried,above=above,verdict=verdict,
               fit='pairs = 2.673 + 7.026*log10(candidates_M), frozen in GAP_09_PREDECLARATION.md'),
          open(os.path.join(HERE,'..','GAP_09_OPENMATH.json'),'w'),indent=1)
print('wrote GAP_09_pairs_k16.csv and GAP_09_OPENMATH.json',flush=True)
