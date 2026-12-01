# The 3x3 cut search (finished)

`verify/cut_witness.py`, exact integer arithmetic, all 512 matrices.

**Every single-entry cut is tight.** For all nine coordinates i, the cut
`{X : X_i = 0} | {X : X_i = 1}` gives

    (S1, S2, S3) = (4096, 36864, 24576) = 4096 * (1, 9, 6)

so S2 = 9 S1 and S3 = 6 S1 exactly, i.e.

    r2 = (S2/N2)/(S1/N1) = 3/2      r3 = (S3/N3)/(S1/N1) = 7/4

with N1, N2, N3 = 12544, 75264, 43008. Not one lucky coordinate: all nine.

**Arbitrary cuts do not beat them.** Annealing over general (non-linear)
cuts, 40k moves x 4 seeds:

    best r2 = 1.0913   (S = 5771, 37788, 21688; split 273/239)
    best r3 = 1.1204   (S = 5770, 37502, 22164; split 246/266)

Well below 3/2 and 7/4. So within cuts the extremum sits on the linear ones.

## What this gives, and what it does not

Every tree metric is `d = sum_e w_e * 1_e` over its edge cuts with `w_e > 0`,
so `d^2 = sum_{e,f} w_e w_f 1_e 1_f` and

    Q(d) = sum_{e,f} w_e w_f Q(e,f),   Q(e,f) = sum_pairs C(A-B) 1_e 1_f.

Hence Q >= 0 for all trees would follow from Q >= 0 on all single cuts and all
*pairs* of cuts. Single cuts: checked for the linear ones (tight at 9/6) and
searched for general ones (strictly below). Cut pairs: not checked.

Status: the bound 3/2 and 7/4 is exact at the witnesses and beaten by nothing
searched — evidence, not proof. The cut-pair check is the honest next step.
