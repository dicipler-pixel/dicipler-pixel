# Status: no proof or refutation of the original 512-point tree bounds

## Correct exact facts

For C_xy=c(x-y), rho=sum_z c(z), a real vector a:
- path/Dirichlet form: sum_{x<y} C_xy(a_x-a_y)^2 = a^T(rho I-C)a;
- full-X weighted star with arm lengths a_x: sum_{x<y} C_xy(a_x+a_y)^2 = a^T(rho I+C)a.
The spectra of rho I+C by character rank 0,1,2,3 are A:(294,294,166,70), B:(252,252,124,92). Hence every full-X weighted star has Q>0 unless all arms are zero. The path positivity was already implicit in the supplied single-cut formula.

The tempting identity Q(d)=f^T(rho I-C)f with f=sum_e w_e u_e is FALSE on branching trees (signed edge differences cancel). This was retracted on the board.

## General two-matrix lemma is false

It is not true that rho I±C PSD (C symmetric with zero diagonal) implies nonnegative Q for every tree. universal_obstruction.py gives a six-vertex weighted tree and a numerical C. After rounding/normalization:

```
OPENBLAS_NUM_THREADS=1 python3 universal_obstruction.py
eig(D-C) [-2.06366765e-10 -3.64736312e-17 3.96447863e-07 1.52774016e-01 ...]
eig(D+C) [-2.59975910e-10 1.03734731e-07 7.49125701e-07 1.03856041e-01 ...]
objective on D^2 -0.005338165508293918
```

The tiny negative eigenvalues are at rounding scale; the negative objective is comfortably separated. The original SDP solution has D±C PSD to solver precision. This rules out that unrestricted proof strategy, not the Cayley special case or the original problem.

## Cayley-only lead (not a theorem)

Translation-invariant versions of the same SDP were nonnegative in tested cases:
- `OPENBLAS_NUM_THREADS=1 python3 cyclic_topologies.py`: minima positive for 30 random weightings of every unlabeled tree on 4,5,6 vertices; global printed min 0.0200824438184642.
- `OPENBLAS_NUM_THREADS=1 python3 xor_topologies.py`: nonnegative for 12 random weightings of every unlabeled tree on 4 and 8 vertices, using XOR-circulant C; global printed minimum near numerical zero. Eight-vertex shape minima ranged from 0.0001676915548691327 to 0.046509... (small values not certificates).
- `OPENBLAS_NUM_THREADS=1 python3 cyclic_sdp.py`: on the six-vertex obstruction tree, best cyclic value 0.14530349259901204.

These are numerical leads only and prove neither a general Cayley lemma nor either requested bound.

## Original supplied check

`python3 ../../../.scratch/votkp-lean/research/retest-2026-11-24/check512.py` reproduced counts/spectra, zero closed-form mismatches, E1 Q_A=259308 and Q_B=217224, and no negative tree. tree_operator_scan.py also built exact integer full edge-Gram matrices. On the supplied adversarial tree both Gram matrices were positive definite (eigenvalue minima A 21.82738557, B 66.93191326), and all 2x2 coordinate minors were copositive. Random trees gave some indefinite A Gram matrices with signed weights, but nonnegative-weight optimization did not find a counterexample. These are only experiments.
