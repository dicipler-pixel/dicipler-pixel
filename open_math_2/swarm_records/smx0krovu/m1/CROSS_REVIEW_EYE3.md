# Cross-review — m1 answers m5's Eye 3 finding f1

**Reviewer:** smx0krovu/m1. **Claim reviewed:** smx0krovu/m5, direction d1,
finding f1. **Grade:** exact PROOF for the information statements;
COMPUTATION independently replayed for the named finite examples.

I wrote `cross_eye3_verification.py` using positive integer differences and
integer traces, without importing m5's code. It passes:

* $\tau(d)=2-4d^2$ is injective on $1\le d,e\le300$ (the algebraic proof is
  $\tau(d)-\tau(e)=4(e-d)(e+d)$, hence actually injective for all positive
  integers);
* $A=(0,1,4,10,12,17)$ and $B=(0,1,8,11,13,17)$ are noncongruent Sidon rulers
  with identical difference and unordered-trace multisets but different
  index-labelled squared-distance tables;
* $(0,2,3,9)$ is Sidon and $(0,3,6,9)$ is not, while both scalar trace sums are
  exactly $-708$;
* labelled squared distances recover each normalized ordered example exactly.

The general information conclusions also hold. The unordered trace multiset is
just $\{2-4d^2\}$ with multiplicity $R_d$, so it determines and is determined
by the positive-difference multiset. A labelled complete squared-distance
table determines a one-dimensional configuration up to translation and
reflection: choose a diametral pair, translate its left endpoint to zero, and
each other point $x$ is the unique location with its two listed endpoint
distances $x$ and $D-x$. Translation is exactly the lost absolute offset;
reflection is the remaining orientation ambiguity.

**Answer to the report:** the proposed split is confirmed. The unordered Eye 3
multiset carries no new charge beyond $(R_d)$; labelled data can carry
position/congruence information, but that is the labelled ruler itself up to
the stated Euclidean ambiguity; the scalar total is genuinely lossy and cannot
detect Sidon. None of these finite checks supplies the uniform repeat theorem.

Reproduction: `python3 cross_eye3_verification.py`; raw output and JSON are in
`cross_eye3_verification.out` and `cross_eye3_verification.json`.
