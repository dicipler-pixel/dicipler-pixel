# Exact tripod-slack reduction (partial, not a proof of the main conjecture)

For a rank-2 pair `(x,y)`, exactly six vertices `z` satisfy `rank(x-z)=rank(y-z)=1`. In a tree, let `t` be the projection of `z` to the path from `x` to `y`, and put `a=d(x,t)`, `b=d(t,y)`, `h=d(t,z)`. Then

```
d(x,z)=a+h, d(y,z)=b+h, d(x,y)=a+b,
r_xyz := 2(d(x,z)^2+d(y,z)^2)-d(x,y)^2
       = (a-b)^2 + 4h(a+b+h) >= 0.
```

Summing over all 48 rank-2 pairs and their six common neighbours, every rank-1 pair occurs EIGHT times (the two possible orientations of the rank-2 edge in the rank triangle each give four possibilities). If `R=sum r_xyz`, then

```
R = 16 S1 - 6 S2,
Q = 10 S1 - 9 S2 = (5R - 42 S2)/8.
```

Therefore the main conjecture is exactly `R >= (42/5) S2`. Plain triangle averaging gives only `R>=0`, and is equality for the non-tree metric D_2. The already-known weaker tree bound `3 S2 <= 4 S1` says `R>=6 S2`; the additional four-point slack required is the improvement from 6 to 42/5=8.4. No such improvement is proved here.

Verifier: `python3 common_neighbour.py` prints
`PASS: 20 integer path trees; 288 common-neighbour incidences per tree; R=16*S1-6*S2 and 8Q=5R-42*S2`.

The rank graph also has an explicit 4-by-4 rook model. Its row cliques are `(0,6,11,13),(1,7,10,12),(2,4,9,15),(3,5,8,14)` and column cliques are `(0,7,9,14),(1,6,8,15),(2,5,11,12),(3,4,10,13)`. Rank-two pairs are exactly pairs sharing a row or column.
