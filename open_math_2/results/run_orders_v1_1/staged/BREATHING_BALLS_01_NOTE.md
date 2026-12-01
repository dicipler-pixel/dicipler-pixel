# BREATHING_BALLS_01 — the ball builds put on a ruler (lead note, 28 Nov 2026)

Idea credit: Jeromie Beasley — breathing balls, the pump/suck space between, the clock ratio z as spacing, charge crossing past Bruggeman's third, the photon that "just knows layers", the fast curved outer layer on each jump to the next ball.

## The ball builds and the reason behind each

1. One ball (Light at the Hypersurface, Mixer v2, Surprise v1). The ball is a measuring frame. Light comes in from the edge, and the ball shows what is inside it as faces.
2. Series of balls, then two linked, then three on the field, then the flock. One ball can only measure itself. Once a second ball is there, the walls between them carry the signal. That is why the six caps of the old ball were dropped: they were standing in for neighbours, and "there are no more walls but the balls themselves".
3. Flock of clocks. Each ball has its own clock, timed to the next one by the ratio z. The spacing is the clock ratio, r = ln z, and the face is Γ = (z−1)/(z+1). So the spacing comes out of the math; it is never a knob.
4. Breathing (hydrogen in a row). One ball breathes out, and the next one grabs it while breathing in. The energy moves because the phases are offset.
5. The space between works like a pump or a suck. Squeeze two balls together and the gap has to change with them. The room is fixed, so compressing one place opens another, and friction brings heat.
6. Charge crossing. Electrons fill the gaps, and charge carries only once a gap fills past Bruggeman's third.
7. One tree, one ball. A photon going through the row sees one ladder of layers; the balls are only the outside view. The chain ends closer to the centre than its path length.
8. The outer layer, from this request. The fast curved path is always the outer shell, taken on each jump to the next ball.

## How each was put on a ruler

The marks are the balls. They sit on a line from 0 to L with both ends fixed, so the room is fixed and the pump comes for free. The "field" is the energy of repeated distances: every pair of equal distances pushes. When the energy reaches zero and the marks are rounded, the result is a Sidon set (Golomb ruler) of the best known length.

- V1: plain flow, with no breath. This is the control.
- V2: breathing. Each ball's field width swings in and out, and each ball's clock lags its neighbour's by 0.7 rad.
- V3: breathing plus vibrating. The balls carry momentum, damped.
- V4: V3 plus charge crossing. Two neighbouring gaps may trade places only when one gap is below a third of the mean gap.
  - V4o (the opposite): they trade only when the gap is above two-thirds of the mean.
- V5: V4 plus outer-layer kicks. The shaking is strongest at the outer balls.
  - V5o (the opposite): the shaking is strongest at the inner balls.
- V0: the baseline, a plain integer search with no balls ("min-conflicts"). Its budget is the same 2,000 distance-set checks per trial.

The kill line was written before the run. If no variant beats the baseline by more than 1.5 times at both 8 and 9 marks, the dynamics adds nothing at this size, in this one setup.

## Results

512 trials per row; the number is the share that reached a best-length ruler (34 for 8 marks, 44 for 9).

| variant | 8 marks | 9 marks |
|---|---|---|
| V0 baseline | 14/512 | 1/512 |
| V1 flow | 1/512 | 1/512 |
| V2 breathing | 3/512 | 1/512 |
| V3 breathing + vibrating | 8/512 | 1/512 |
| V4 cross below a third | 3/512 | 0 |
| V4o cross above two-thirds | 11/512 | 0 |
| V5 outer kicks | 3/512 | 0 |
| V5o inner kicks | 29/512 | 1/512 |

The kill line fired for this setup. At 8 marks, only V5o, the inner-kick opposite, beat the baseline (2.1 times). At 9 marks every row is 0 or 1 out of 512, which is too few to tell anything apart.

What the numbers do say:
- Breathing helps compared with plain flow: 1, then 3, then 8 hits as breath and then vibration are added.
- At 8 marks, each of the two rules from this request lost to its own opposite: 3 against 11, and 3 against 29.

## The reason the opposite may have won

On a ruler, the outer balls are the two fixed ends. Shaking "the outer layer" therefore shakes the marks next to the ends, and those are already pinned in place by long distances. Most likely this means the mapping put "outer layer" in the wrong place, not that the idea is wrong. In the ball builds, the outer layer is the shell of each ball (its surface), not the balls at the end of the row. The next build needs that reading: every jump from mark i to mark j travels along the outer shell, adding peel steps (Γ ⊕ Γ ⊕ …), not straight lengths.

Not yet built:
- the room that grows and shrinks, with L itself breathing;
- the outer-shell reading of the jump.

Both are in Open Math Order 5.
