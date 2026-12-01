# m3 report: exact split diagnostics and deep-tree search

## Status

No exact negative tree and no general proof were obtained. Numerical minima at roundoff are reported as zero. The searches below are evidence, not a proof.

## Exact split data

For a cut split $S|X\setminus S$, put $q(S)=Q(\delta_S)$. A tree with splits $S_e$ and weights $w_e$ has
$$Q=\sum_e q(S_e)w_e^2+2\sum_{e<f}H(S_e,S_f)w_ew_f,$$
where $2H(S,T)=q(S)+q(T)-q(S\triangle T)$.

`search_deep.py` computes all 32768 canonical split values by Walsh characters and checks values directly. The kernel's Walsh eigenvalues are 36 (trivial), 28 (nine rank-1 characters), and -48 (six rank-2 characters). Every nontrivial cut has q >= 24; only the empty cut has q=0. `check_pairs.cpp` examines all 21,425,058 compatible unordered split pairs in 0.37 s in the audited run: 889,872 have H<0, min H=-68, and max -H/sqrt(q(S)q(T))=3/4. Thus termwise positivity is impossible, but every compatible 2-edge block is PSD.

Commands:
```
python3 search_deep.py
QALL-generation command (in shell history): qall.bin <- QALL.astype('<i4')
g++ -O3 -march=native -std=c++17 check_pairs.cpp -o check_pairs
./check_pairs
```
Output includes `compatible unordered split pairs: 21425058`, `negative mixed coefficients: 889872`, `minimum mixed coefficient: -68`, and normalized worst ratio `0.75`.

## Counterexample searches

All active-support tests form the KKT system on the stated support, reject stationary points having a negative weight, and recompute Q. A negative support would extend to a positive-weight tree by continuity and rational scaling. Random topology sampling is not exhaustive.

| Test | Random binary trees | Solved systems / descents | Result |
|---|---:|---:|---|
| 4-edge supports | 20,000 | 353,610,071 | no negative; best 1.82197082465 |
| 5-edge supports | 5,000 | 525,706,624 | no negative; best 0.128342245989 |
| 6-edge supports | 700 | 317,351,933 | no negative; best 0.626529669822 |
| full 29-edge optimization | 100,000 | 4,000,000 descents | no negative; best +6.55e-17, therefore ZERO |

Commands and logs:
```
./search_support 20000 20261127 > run4_20k.log
./search_support5 5000 314159 > run5_5k.log
./search_support6 700 271828 > run6_700.log
./anneal_full 100000 40 987654 > full100k.log
```
The last log ends `NO NEGATIVE FULL TREE FOUND runs=100000 starts=40 best=6.5485811189929682054e-17`. `anneal_full.cpp` uses exact projective one-coordinate minimizers of Q/(sum w)^2, allowing support activation/deactivation. `target_family.py` also tried every compatible one-split extension and one-split replacement descent around the best 4/5/6-edge families; no negative and no improved replacement was found (`target.log`).

## Exact zero boundary example

The best full numerical zero simplified to splits 50, 1284, 28663 with equal weights 1/3. Their exact split matrix is
```
 48 -24 -24
-24  48 -24
-24 -24  48
```
Hence equal integer weights give Q=0 exactly. The splits are compatible. All other pendant weights in the limiting support are zero, so this is a boundary pseudometric, not a positive-edge metric equality witness and certainly not a counterexample.

## Literature route

Two primary-source candidates were checked and do not supply the theorem:

* Doust and Weston, *Enhanced negative type for finite metric trees*, arXiv:0705.0411, proves strict 1-negative-type/enhanced inequalities and strict p-negative type for p in an interval containing 1. These are scalar vertex-weight inequalities for powers of distance, not positivity for this arbitrary pair kernel applied to squared leaf distances; no p=2 implication was found.
* Bapat, *Squared distance matrix of a weighted tree*, arXiv:1810.06182, gives determinant and inverse formulas. These statements do not assert a sign for <C,D∘D> for a fixed pair kernel C. Negative-type/hypermetric statements for D likewise cannot simply be squared.

URLs: https://arxiv.org/abs/0705.0411 and https://arxiv.org/abs/1810.06182 . No applicable published theorem was found; this was not an exhaustive literature review.
