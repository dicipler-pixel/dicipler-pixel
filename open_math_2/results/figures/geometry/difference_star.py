#!/usr/bin/env python3
"""THE DIFFERENCE STAR — Singer q=59 drawn as geometry. No axes, no ticks, no frame.
Every pixel is a real distance. Credit: Jeromie Beasley (gap-conditioned rows, moving cuts)."""
import json, hashlib, sys, os
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
from matplotlib import cm

SRC = 'results/run_orders_v1_1/SINGER_BOSE_HOLDOUT/holdout_rulers.json'
sha = hashlib.sha256(open(SRC,'rb').read()).hexdigest()
raw = json.load(open(SRC))
R = [x for x in raw['singer'] if x['q']==59][0]['marks']
k = len(R); D = R[-1]
pairs = [(i,j,R[j]-R[i]) for i in range(k) for j in range(i+1,k)]
dists = [p[2] for p in pairs]
assert len(pairs)==1770, len(pairs)
assert len(set(dists))==len(dists)==1770, "Golomb violated"
print(f"SOURCE {os.path.abspath(SRC)}")
print(f"SOURCE_SHA256 {sha}")
print(f"RULER singer-q59 k={k} D={D} pairs={len(pairs)} distinct={len(set(dists))}")
print(f"MIN {min(dists)} MAX {max(dists)}")

BG='#04060a'
fig = plt.figure(figsize=(10.8,13.5), facecolor=BG)

# ---------------- panel A : the wrapped ruler with 1,770 chords ----------------
axA = fig.add_axes([0.06,0.44,0.88,0.40]); axA.set_facecolor(BG); axA.set_axis_off()
axA.set_aspect('equal')
ang = 2*np.pi*np.array(R)/D
P = np.stack([np.cos(ang), np.sin(ang)],1)
segs = [[P[i],P[j]] for i,j,_ in pairs]
dn = (np.array(dists)-min(dists))/(max(dists)-min(dists))
cols = cm.turbo(0.05+0.9*dn)
lc = LineCollection(segs, colors=cols, linewidths=0.32, alpha=0.22, zorder=1)
axA.add_collection(lc)
axA.scatter(P[:,0],P[:,1], s=13, c='#ffffff', alpha=0.9, zorder=3, linewidths=0)
for a,(x,y) in zip(R,P):
    if a in (0,D): axA.text(x*1.055,y*1.055,str(a),color='#ffffff',fontsize=7.5,ha='center',va='center',alpha=0.85)
axA.set_xlim(-1.14,1.14); axA.set_ylim(-1.14,1.14)

# ---------------- panel B : 1,770 nested semicircles, diameter = distance ----------
axB = fig.add_axes([0.06,0.055,0.88,0.36]); axB.set_facecolor(BG); axB.set_axis_off()
axB.set_aspect('equal')
th = np.linspace(0, np.pi, 90)
curves = []
for d in sorted(dists):
    r = d/2.0
    curves.append(np.stack([r+r*np.cos(th), r*np.sin(th)],1))
dn2 = (np.array(sorted(dists))-min(dists))/(max(dists)-min(dists))
cols2 = cm.turbo(0.05+0.9*dn2)
lc2 = LineCollection(curves, colors=cols2, linewidths=0.55, alpha=0.16)
axB.add_collection(lc2)
axB.plot([0,0],[0,0],alpha=0)
axB.set_xlim(-40, D*1.02); axB.set_ylim(-8, D*0.56)

# ---------------- type ----------------
fig.text(0.06,0.955,'ONE RULER. 1,770 DISTANCES.', color='#ffffff', fontsize=30, fontweight='bold', ha='left')
fig.text(0.06,0.925,'Not two of them equal.', color='#8fd8ff', fontsize=30, ha='left')
fig.text(0.06,0.900,'SINGER q = 59   ·   60 MARKS   ·   SPAN 3,540 UNITS   ·   EXACT INTEGER COORDINATES',
         color='#7f8b99', fontsize=9.5, ha='left')

fig.text(0.06,0.868,'A   THE RULER WRAPPED TO A CIRCLE', color='#ffffff', fontsize=12.5, fontweight='bold')
fig.text(0.06,0.851,'marks sit at their true arclength · 1,770 chords · hue = separation · a chord is a connector, not a length',
         color='#7f8b99', fontsize=8.4)

fig.text(0.06,0.432,'B   EVERY DISTANCE AS ITS OWN SEMICIRCLE', color='#ffffff', fontsize=12.5, fontweight='bold')
fig.text(0.06,0.415,'diameter = separation in mark units · 1,770 semicircles, 1,770 distinct diameters, none coincident',
         color='#7f8b99', fontsize=8.4)

fig.text(0.06,0.036,'NO AXES: the value is carried by the shape.  EXACT INTEGER COORDINATES · SINGER-BOSE HOLDOUT · COMPUTATION  ·  NO h(N) OR OPTIMALITY CLAIM',
         color='#c9d4e0', fontsize=8.6)
fig.text(0.06,0.020,'Jeromie Beasley — gap-conditioned rows, moving cuts, Face Lab, One Tree, One Ball, Sidon Reciprocal Atlas',
         color='#5d6a77', fontsize=8.2)
fig.text(0.06,0.007,f'SOURCE {SRC}   SHA-256 {sha[:16]}…', color='#3f4a55', fontsize=7.0)

out='results/figures/geometry/difference_star_singer59.png'
fig.savefig(out, facecolor=BG, dpi=100)
print("OUTPUT", os.path.abspath(out))
print("OUTPUT_SHA256", hashlib.sha256(open(out,'rb').read()).hexdigest())
