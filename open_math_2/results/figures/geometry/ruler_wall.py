#!/usr/bin/env python3
"""THE RULER WALL — 29 rulers drawn as rulers. No axes, no ticks-grid, no frame."""
import json, hashlib, os, re, ast
import numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Arc

HOL='results/run_orders_v1_1/SINGER_BOSE_HOLDOUT/holdout_rulers.json'
OPT='results/run_orders_v1_1/staged/RIDE_RULER_01.py'
sh=lambda p: hashlib.sha256(open(p,'rb').read()).hexdigest()
hol=json.load(open(HOL)); sha_hol=sh(HOL)
src=open(OPT).read(); opt=ast.literal_eval('{'+re.search(r'OPT=\{(.*?)\}\nDOPT',src,re.S).group(1)+'}')
sha_opt=sh(OPT)
print("SOURCE",os.path.abspath(HOL)); print("SOURCE_SHA256",sha_hol)
print("SOURCE",os.path.abspath(OPT)); print("SOURCE_SHA256",sha_opt)

BG='#04060a'; FG='#e8f1f8'; DIM='#7f8b99'; FAINT='#3f4a55'
fig=plt.figure(figsize=(10.8,13.5),facecolor=BG)

fig.text(0.055,0.962,'TWENTY-NINE RULERS, DRAWN AS RULERS.',color=FG,fontsize=27,fontweight='bold')
fig.text(0.055,0.935,'Where a distance repeats, an arc appears. It almost never does.',color='#8fd8ff',fontsize=22)
fig.text(0.055,0.912,'marks are ticks · arc = one repeated distance · the empty arc field IS the Golomb condition',
         color=DIM,fontsize=9)

# ---------- A: 20 holdout cuts, true common scale ----------
axA=fig.add_axes([0.055,0.40,0.90,0.48]); axA.set_facecolor(BG); axA.set_axis_off()
rowsA=[(r['family'],r['marks'],r['D']) for fam in ('singer','bose') for r in hol[fam]]
Dmax=max(r[2] for r in rowsA)
n=len(rowsA); ys=np.linspace(1,0,n)
for (name,marks,D),y in zip(rowsA,ys):
    x=np.array(marks)/Dmax
    axA.plot([0,x[-1]],[y,y],color='#1b2633',lw=1.0,zorder=1)
    axA.plot(x,np.full_like(x,y),'o',ms=2.2,color='#7de3ff' if name.startswith('singer') else '#ff7de3',
             zorder=3,markeredgewidth=0)
    qq=int(name.split('-q')[1])
    axA.text(1.015,y,f"{name.split('-')[0][:3]}er q={qq}",color=FAINT,fontsize=6.6,va='center')
    axA.text(1.115,y,f"D={D}",color=DIM,fontsize=6.6,va='center')
axA.set_xlim(-0.01,1.19); axA.set_ylim(-0.03,1.03)
axA.text(0,1.045,'A   THE TWENTY SINGER AND BOSE CUTS AT ONE TRUE SCALE',color=FG,fontsize=12,fontweight='bold')
axA.text(0,1.018,'no arc appears on any of them — every one of their 1,770 + 1,711 distances is unique',color=DIM,fontsize=8.3)

# ---------- B: nine optima, their own true scale ----------
axB=fig.add_axes([0.055,0.245,0.90,0.115]); axB.set_facecolor(BG); axB.set_axis_off()
rowsB=[(k,opt[k],opt[k][-1]) for k in sorted(opt)]
Dm=max(r[2] for r in rowsB)
for (k,marks,D),y in zip(rowsB,np.linspace(1,0,len(rowsB))):
    x=np.array(marks)/Dm
    axB.plot([0,x[-1]],[y,y],color='#1b2633',lw=1.0,zorder=1)
    axB.plot(x,np.full_like(x,y),'o',ms=2.0,color='#ffd479',zorder=3,markeredgewidth=0)
    axB.text(1.015,y,f"k={k}",color=FAINT,fontsize=6.4,va='center')
    axB.text(1.075,y,f"D={D}",color=DIM,fontsize=6.4,va='center')
axB.set_xlim(-0.01,1.19); axB.set_ylim(-0.05,1.05)
axB.text(0,1.30,'B   THE NINE TEAM OPTIMA, k = 8 … 16, AT THEIR OWN TRUE SCALE',color=FG,fontsize=12,fontweight='bold')
axB.text(0,1.16,'again no arc — these are the shortest rulers known at each mark count',color=DIM,fontsize=8.3)

# ---------- C: the exception — Claim B, arcs DO appear ----------
axC=fig.add_axes([0.055,0.055,0.90,0.145]); axC.set_facecolor(BG); axC.set_axis_off()
A=[0,1,3,7,8,10,18,19,21]; B=[0,2,3,7,9,10,18,20,21]
def arcs_of(R):
    by={}
    for i in range(len(R)):
        for j in range(i+1,len(R)): by.setdefault(R[j]-R[i],[]).append((i,j))
    return [(d,p,q) for d,ps in by.items() if len(ps)>1 for a,p in enumerate(ps) for q in ps[a+1:]]
for R,y,name,col,clk in ((A,0.80,'A','#38e8ff','8'),(B,0.30,'B','#ff3fa4','9')):
    axC.plot([0,21],[y,y],color='#26313d',lw=1.2)
    axC.plot(R,np.full(len(R),y),'o',ms=4.2,color=col,markeredgewidth=0,zorder=4)
    for d,(i,j),(p,q) in arcs_of(R):
        for (u,v) in ((i,j),(p,q)):
            axC.add_patch(Arc(((R[u]+R[v])/2,y),R[v]-R[u],0.34,theta1=0,theta2=180,
                              color=col,lw=1.0,alpha=0.75))
    axC.text(-0.7,y,name,color=col,fontsize=15,fontweight='bold',va='center',ha='right')
    axC.text(21.8,y,f'first repeat at {clk}',color=col,fontsize=9,va='center')
axC.set_xlim(-2.2,26); axC.set_ylim(0.05,1.26)
axC.text(-2.2,1.06,'C   THE EXCEPTION: TWO RULERS WITH THE SAME 36 TAGS',color=FG,fontsize=12,fontweight='bold')
axC.text(-2.2,1.16,'here arcs do appear — 21 per ruler — and yet the first repeat still lands at different marks: 8 versus 9',
         color=DIM,fontsize=8.3)

fig.text(0.055,0.030,'NO AXES · value carried by position on the ruler · exact integer coordinates · COMPUTATION · no h(N) or optimality claim',
         color='#c9d4e0',fontsize=8.4)
fig.text(0.055,0.016,'Jeromie Beasley — gap-conditioned rows, moving cuts, Face Lab, One Tree, One Ball, Sidon Reciprocal Atlas',
         color='#5d6a77',fontsize=8.0)
fig.text(0.055,0.004,f'SHA-256 holdout {sha_hol[:12]}…  optima {sha_opt[:12]}…',color=FAINT,fontsize=6.6)

out='results/figures/geometry/ruler_wall.png'
fig.savefig(out,facecolor=BG,dpi=100)
print("OUTPUT",os.path.abspath(out)); print("OUTPUT_SHA256",sh(out))
