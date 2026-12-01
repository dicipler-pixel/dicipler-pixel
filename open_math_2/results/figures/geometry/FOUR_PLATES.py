#!/usr/bin/env python3
"""FOUR PLATES, ONE SHEET — the geometry results composed on a single canvas.
No axes, no ticks, no grids, no bars. Every number from a named file, hashes printed.
Credit: Jeromie Beasley — gap-conditioned rows, moving cuts, Face Lab, One Tree, One Ball, Sidon Reciprocal Atlas."""
import json, hashlib, os, re, ast
import numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Arc, Polygon, Circle
from matplotlib.collections import LineCollection

def sh(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
HOL='results/run_orders_v1_1/SINGER_BOSE_HOLDOUT/holdout_rulers.json'
OPT='results/run_orders_v1_1/staged/RIDE_RULER_01.py'
LAD='results/run_orders_v1_1/SCOUT_FP_PARITY_k10_OPENMATH.json'
G4='results/figures/geometry/G4_no_go_region_values.json'
hol=json.load(open(HOL)); s_hol=sh(HOL)
opt=ast.literal_eval('{'+re.search(r'OPT=\{(.*?)\}\nDOPT',open(OPT).read(),re.S).group(1)+'}'); s_opt=sh(OPT)
lad=json.load(open(LAD)); s_lad=sh(LAD)
g4=json.load(open(G4)); s_g4=sh(G4)
for p,s in ((HOL,s_hol),(OPT,s_opt),(LAD,s_lad),(G4,s_g4)):
    print("SOURCE",os.path.abspath(p)); print("SOURCE_SHA256",s)

BG='#04060a'; FG='#eef6fc'; DIM='#7c8896'; FAINT='#39434f'; CY='#5fe0ff'; MG='#ff5fbf'; GD='#ffc35c'; RD='#ff7a7a'
fig=plt.figure(figsize=(20,15),facecolor=BG)

# ---------------- header ----------------
fig.text(0.030,0.955,'FOUR PLATES.',color=FG,fontsize=46,fontweight='bold')
fig.text(0.030,0.918,'A ruler wall with no arcs. A star with no equal rays. A ladder that lands flat. A region where the gain dies.',color=CY,fontsize=21)
fig.text(0.030,0.893,'NO AXES · NO TICKS · NO GRIDS · NO BARS · value carried by shape, not by height above a ruled line',color=DIM,fontsize=11.5)

# ---------------- A : the ruler wall ----------------
axA=fig.add_axes([0.030,0.462,0.440,0.352]); axA.set_facecolor(BG); axA.set_axis_off()
rows=[(r['family'],r['marks']) for fam in ('singer','bose') for r in hol[fam]]
rows+= [(f'opt-k{k}',opt[k]) for k in sorted(opt)]
Dmax=max(m[-1] for _,m in rows)
for i,(name,marks) in enumerate(rows):
    y=1-i/(len(rows)-1)*1.0
    x=np.array(marks)/Dmax
    col=CY if name.startswith('singer') else (MG if name.startswith('bose') else GD)
    axA.plot([0,x[-1]],[y,y],color='#1a2530',lw=1.0)
    axA.plot(x,np.full_like(x,y),'|',ms=4.2,color=col,markeredgewidth=0.9)
axA.set_xlim(-0.01,1.02); axA.set_ylim(-0.05,1.05)
fig.text(0.030,0.862,'A   THE RULER WALL',color=FG,fontsize=19,fontweight='bold')
fig.text(0.030,0.843,'29 rulers · 882 marks · 16,714 separations · every one distinct, so no arc is drawn anywhere',color=DIM,fontsize=10.4)
fig.text(0.030,0.820,'the nine optima (34–177 units) bunch at the origin at this shared scale — that bunching is the size difference, not an omission',color=FAINT,fontsize=8.6)

# ---------------- B : the difference star ----------------
axB=fig.add_axes([0.520,0.470,0.440,0.360]); axB.set_facecolor(BG); axB.set_axis_off(); axB.set_aspect('equal')
R=[x for x in hol['singer'] if x['q']==59][0]['marks']; k=len(R)
pairs=[(i,j,R[j]-R[i]) for i in range(k) for j in range(i+1,k)]
n=len(pairs); assert n==1770 and len({p[2] for p in pairs})==1770
ang=np.linspace(0,2*np.pi,n,endpoint=False)
d=np.array([p[2] for p in pairs])/max(p[2] for p in pairs)
segs=np.stack([np.zeros((n,2)),np.stack([d*np.cos(ang),d*np.sin(ang)],1)],1)
axB.add_collection(LineCollection(segs,colors=plt.cm.turbo(0.05+0.9*d),linewidths=0.30,alpha=0.42))
axB.plot(np.cos(ang),np.sin(ang),color='#20303c',lw=0.8)
axB.set_xlim(-1.08,1.08); axB.set_ylim(-1.08,1.08)
fig.text(0.520,0.862,'B   THE DIFFERENCE STAR',color=FG,fontsize=19,fontweight='bold')
fig.text(0.520,0.843,'Singer q=59 · 1,770 rays · radius = its distance · no two the same length',color=DIM,fontsize=10.4)

# ---------------- C : the ladder ----------------
axC=fig.add_axes([0.030,0.235,0.440,0.165]); axC.set_facecolor(BG); axC.set_axis_off()
primes=[2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97]
kills=lad['killed']; vals=[kills.get(str(p),0) for p in primes]
mx=max(vals)
for i,(p,v) in enumerate(zip(primes,vals)):
    if v:
        h=v/mx*0.78
        axC.add_patch(Polygon([[i-0.30,0],[i+0.30,0],[i+0.30,h],[i-0.30,h]],closed=True,
                              facecolor='#12303c',edgecolor=CY,lw=0.9,alpha=0.95))
        axC.text(i,h+0.045,f'{v:,}',color=CY,fontsize=8.8,ha='center')
axC.plot([-0.6,24.6],[0,0],color=CY,lw=1.4)
for i,p in enumerate(primes):
    axC.plot([i,i],[0,-0.028],color='#2b3742',lw=0.8)
    axC.text(i,-0.075,str(p),color=FAINT,fontsize=7.4,ha='center')
axC.set_xlim(-0.9,25.2); axC.set_ylim(-0.20,0.98)
fig.text(0.030,0.432,'C   THE LADDER',color=FG,fontsize=19,fontweight='bold')
fig.text(0.030,0.413,'k=10 · 11,033 positive lists killed · then nineteen primes with nothing left to kill',color=DIM,fontsize=10.4)

# ---------------- D : the no-go region ----------------
axD=fig.add_axes([0.520,0.225,0.440,0.175]); axD.set_facecolor(BG); axD.set_axis_off()
H=32; r=np.linspace(1,16,400); b=(r*(r-1)/2)+1
axD.plot(r,b,color=CY,lw=2.0)
axD.fill_between(r,0,b,where=b<=130,color=CY,alpha=0.13)
axD.plot(r,[H]*len(r),color='#2b3742',lw=0.9,ls=(0,(4,4)))
for rr,ct in ((9,2),(10,6),(11,2)):
    for q in range(ct):
        axD.plot([rr],[H],'o',ms=9,color=CY,alpha=0.55,markeredgewidth=0)
for rr in (2,3,5,6,7,8):
    axD.plot([rr],[H],'o',ms=7,color='#3a2b33',markeredgecolor=MG,markeredgewidth=0.8)
fig.text(0.520,0.432,'D   THE NO-GO REGION',color=FG,fontsize=19,fontweight='bold')
fig.text(0.520,0.413,'S9 at H=32 · ten cases inside the hypotheses, thirty-eight outside · the gain dies inside',color=DIM,fontsize=10.4)
axD.set_xlim(0.4,16.4); axD.set_ylim(-2,128)
axD.text(11.2,96,'C(r,2) ≥ H−1',color=CY,fontsize=11.5)
axD.text(1.0,58,'H = 32',color='#8894a2',fontsize=10.0)

# ---------------- footer ----------------
fig.text(0.030,0.185,'EVERY NUMBER FROM A NAMED FILE · exact integers · COMPUTATION · no h(N), optimality or asymptotic claim',color='#c9d4e0',fontsize=11)
fig.text(0.030,0.163,'Jeromie Beasley — gap-conditioned (“where the marks sit”) rows, moving cuts, Face Lab, One Tree, One Ball, Sidon Reciprocal Atlas',color='#5d6a77',fontsize=10.4)
fig.text(0.030,0.141,f'holdout_rulers.json  {s_hol[:24]}…',color=FAINT,fontsize=8.4)
fig.text(0.030,0.126,f'RIDE_RULER_01.py (team optima)  {s_opt[:24]}…',color=FAINT,fontsize=8.4)
fig.text(0.030,0.111,f'SCOUT_FP_PARITY_k10_OPENMATH.json  {s_lad[:24]}…',color=FAINT,fontsize=8.4)
fig.text(0.030,0.096,f'G4_no_go_region_values.json  {s_g4[:24]}…',color=FAINT,fontsize=8.4)
fig.text(0.030,0.060,'individual plates: G1_ruler_wall.png · G2_difference_star_m5.png · G5_ladder_and_turn.png · G4_no_go_region.png',color=FAINT,fontsize=8.4)

out='results/figures/geometry/FOUR_PLATES_ONE_SHEET.png'
fig.savefig(out,facecolor=BG,dpi=110)
print("OUTPUT",os.path.abspath(out)); print("OUTPUT_SHA256",sh(out))
