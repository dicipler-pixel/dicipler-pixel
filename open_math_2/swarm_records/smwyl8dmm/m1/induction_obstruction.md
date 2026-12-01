# Obstruction to pendant-star induction

For a tree with pendant lengths `p`, let `star(p)` be the ordinary star with those pendant lengths. The proposed induction `Q(T) >= Q(star(p))` is false.

`delta_opt.py` found a topology and an active two-edge face. In the saved basis (one pendant edge, one internal edge), with weights `(a,b)`, the exact matrices are

```
Q(T) matrix       = [[36,-27],[-27,86]]
Q(T)-Q(star(p))   = [[ 0,-27],[-27,86]].
```

(The off-diagonal is stored so that `w' M w` includes `2*M01*a*b`.) The stationary point on `a+b=1` is

```
a=113/140, b=27/140,
Q(T)-Q(star(p)) = -729/140 = -5.207142857142857... .
```

Both actual forms are positive: `Q(star(p))=36a^2`, and hence `Q(T)=36*(113/140)^2-729/140 >0`. This is not a counterexample to the main question. It does prove that neither one-edge contraction monotonicity nor comparison to the pendant-star value can be the induction step.

Commands:

```
python3 delta_opt.py 300 10
# BEST 0 0 -5.207142857411816 ... NEGATIVE -5.207142857411816
python3 contraction_test.py
# best Q-Qcontract and data (-2502, (-2502, 7475426, 7477928, 13, 9))
```

The numerical candidate was re-derived symbolically from the active matrix using SymPy, yielding exactly the values above. `delta_counterexample.npz` stores the topology, active matrix and numerical weights.
