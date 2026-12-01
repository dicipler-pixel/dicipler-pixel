#!/usr/bin/env python3
"""THE COLLAPSE SPIRAL — each turn of the spiral is one pair-test. No axes, no ticks, no frame."""
import csv, hashlib, os
import numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection

SRC='results/run_orders_v1_1/GAP_09_pairs_k16.csv'
sha=hashlib.sha256(open(SRC,'rb').read()).hexdigest()
rows={r['fiber']:r for r in csv.DictReader(open(SRC))}
FIB='71-75-85'
r=rows[FIB]
stages=['window_only']+[f'after_{i}_pairs' for i in range(1,15)]
vals=[int(r[s]) for s in stages]
print("SOURCE",os.path.abspath(SRC)); print("SOURCE_SHA256",sha)
print("FIBER",FIB,"stages",vals)
BG='#04060a'; FG='#e8f1f8'; DIM='#7f8b99'
fig=plt.figure(figsize=(10.8,13.5),facecolor=BG)
fig.text(0.055,0.962,'EACH TURN IS ONE PAIR-TEST.',color=FG,fontsize=28,fontweight='bold')
fig.text(0.055,0.933,'The ruler walks in, and the field empties around it.',color='#8fd8ff',fontsize=22)
fig.text(0.055,0.910,'radius = log of the surviving candidates · angle = stage · the spiral reaches the centre exactly at the first zero',
         color=DIM,fontsize=9)
fig.text(0.055,0.890,f'fiber {FIB} · k = 16 · D = 176 · 306,339,225 candidates · exact integer closure',color=DIM,fontsize=8.6)

ax=fig.add_axes([0.04,0.10,0.92,0.77]); ax.set_facecolor(BG); ax.set_axis_off(); ax.set_aspect('equal')

# radial map: log survivors, normalised; final zero at r=0
lv=[np.log10(max(v,1)) for v in vals]
lmax=np.log10(max(vals))
R=np.array([x/lmax for x in lv])
turns=len(vals)-1
cmap=plt.get_cmap('turbo')
PREC=0.62                      # precession per turn so stage marks do not stack on one angle
segs=[]
for s in range(turns):
    t=np.linspace(0,2*np.pi+PREC,220)
    th0=s*(2*np.pi+PREC)
    rr=R[s]+(R[s+1]-R[s])*(t/(2*np.pi+PREC))
    segs.append(np.stack([rr*np.cos(th0+t), rr*np.sin(th0+t)],1))
lc=LineCollection(segs,colors=[cmap(0.08+0.86*s/max(turns-1,1)) for s in range(turns)],
                  linewidths=2.0,alpha=0.95)
ax.add_collection(lc)
def fmt(v):
    if v==0: return '0'
    if v>=1e6: return f'{v/1e6:.1f}M'
    if v>=1e3: return f'{v/1e3:.1f}k'
    return str(v)
for s in range(turns+1):
    ang=s*(2*np.pi+PREC)
    x=R[s]*np.cos(ang); y=R[s]*np.sin(ang)
    ax.plot([x],[y],'o',ms=5.0,color='#ffffff',zorder=5,mew=0)
    if R[s]>=0.28:
        lr=R[s]*1.11
        ax.plot([R[s]*np.cos(ang),lr*np.cos(ang)],[R[s]*np.sin(ang),lr*np.sin(ang)],
                color='#3a4652',lw=0.7,zorder=2)
        ha='left' if np.cos(ang)>-0.2 else 'right'
        ax.text(lr*np.cos(ang),lr*np.sin(ang),fmt(vals[s]),color='#cfe6f5',fontsize=9.0,
                ha=ha,va='center')
ax.set_xlim(-1.42,1.42); ax.set_ylim(-1.42,1.42)
ax.plot([0],[0],'o',ms=8,color='#ff5f5f',zorder=6)
ax.text(0.09,-0.10,'first zero',color='#ff8a8a',fontsize=8.2)

chain='  →  '.join(fmt(v) for v in vals if True)
fig.text(0.055,0.118,'the full census, stage by stage:',color='#8fd8ff',fontsize=9.2)
fig.text(0.055,0.100,chain,color='#cfe6f5',fontsize=9.0)
fig.text(0.055,0.075,'NO AXES · radius carries the count, angle carries the stage · exact integers, no smoothing',color='#c9d4e0',fontsize=8.5)
fig.text(0.055,0.058,'COMPUTATION · one declared fiber · no h(N) or optimality claim',color=DIM,fontsize=8.3)
fig.text(0.055,0.040,'Jeromie Beasley — gap-conditioned rows, moving cuts, Face Lab, One Tree, One Ball, Sidon Reciprocal Atlas',color='#5d6a77',fontsize=8.0)
fig.text(0.055,0.020,f'SOURCE {SRC}  SHA-256 {sha[:16]}…',color='#3f4a55',fontsize=7.0)
fig.text(0.055,0.006,'the spiral ends at the centre: after 13 pair-tests, zero candidates survive',color='#ff8a8a',fontsize=9.4)

out='results/figures/geometry/collapse_spiral.png'
fig.savefig(out,facecolor=BG,dpi=100)
print("OUTPUT",os.path.abspath(out)); print("OUTPUT_SHA256",hashlib.sha256(open(out,'rb').read()).hexdigest())
