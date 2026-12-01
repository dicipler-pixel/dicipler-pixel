# Least counterexample: v = 134

**Result.** The conjecture is false, and its least failure is
\(v=134\).  In fact
\[
B(134)=12,\qquad C(134)=10=B(134)-2.
\]
Every \(v\le 133\) satisfies \(C(v)\ge B(v)-1\): \(v\le91\) is the
previously certified range, and the explicit certificates below cover
\(92\le v\le133\).

## Counting band

For every positive integer \(k\), comparison of squares gives
\[
B(v)=k\quad\Longleftrightarrow\quad k^2-k+1\le v\le k^2+k.
\]
Consequently \(B(134)=12\), so the feasibility target is \(11\) marks.

## Letting the search contain 0 and 1

Suppose an 11-element Sidon set \(X\subset\mathbb Z_{134}\) exists.  Its 110
ordered differences are distinct and nonzero.  There are only 66 nonzero
even residues, so some difference \(d=a-b\) is odd.  Also \(d\ne67\), because
otherwise the reversed ordered pair would repeat \(67=-67\).  Hence
\(\gcd(d,134)=1\).  Multiplication by \(d^{-1}\), followed by translation,
preserves the Sidon property and sends the ordered pair \((a,b)\) to
\((1,0)\).  Thus it suffices to test sorted sets containing \(0,1\).

The remaining symmetry \(x\mapsto1-x\pmod{134}\) preserves \(\{0,1\}\).
If the third mark exceeds 67, this reflection makes the next mark after 1
at most 67.  Therefore the DFS may impose \(a_2\le67\).  Numeric ordering
removes permutations.

`certificates/verify134.cpp` recursively appends a mark only when both
orientations of every new difference are nonzero and distinct from all old
and newly added differences.  It exhausts this normalized search space.
I compiled it with warnings as errors and reran it:

```sh
g++ -O3 -std=c++17 -Wall -Wextra -Werror \
  certificates/verify134.cpp -o .scratch/verify134_m1
.scratch/verify134_m1
```

Output (also in `certificates/verify134_m1.out`):

```text
RESULT UNSAT v=134 k=11 nodes_total=202051196 seconds=35.056872 leaves=0
nodes_depth_2=1
nodes_depth_3=64
nodes_depth_4=5256
nodes_depth_5=193389
nodes_depth_6=3699670
nodes_depth_7=33206409
nodes_depth_8=103373218
nodes_depth_9=59836726
nodes_depth_10=1736463
nodes_depth_11=0
```

Thus no 11-element Sidon set exists and \(C(134)\le10\).

## Explicit lower-bound and earlier-range certificates

Use
\[
\begin{aligned}
A_9&=\{0,1,5,12,25,27,35,41,44\},\\
A_{10}&=\{0,1,6,10,23,26,34,41,53,55\},\\
A_{11}&=\{0,1,9,19,24,31,52,56,58,69,72\}.
\end{aligned}
\]
Direct modular-difference checks show that \(A_9\) works at every modulus
92..110, \(A_{10}\) at 111..132 and at 134, and \(A_{11}\) at 133.
In particular \(C(134)\ge10\), proving the exact value \(C(134)=10\).

The independent script was run as

```sh
python3 certificates/verify_witnesses.py
```

with output (also in `certificates/verify_witnesses_m1.out`):

```text
VERIFIED v=92..110: B(v)-1=9; one explicit 9-set works at every modulus
VERIFIED v=111..132: B(v)-1=10; one explicit 10-set works at every modulus
VERIFIED v=133: B(v)-1=11; explicit 11-set
VERIFIED v=134: B=12 and explicit 10-set, so C(134)>=10=B-2
SETS
92..110 [0, 1, 5, 12, 25, 27, 35, 41, 44]
111..132 and 134 [0, 1, 6, 10, 23, 26, 34, 41, 53, 55]
133 [0, 1, 9, 19, 24, 31, 52, 56, 58, 69, 72]
```

Together with the previously certified \(v\le91\), this proves minimality
of the failure at 134.

## Independent literature corroboration

Marco Buratti and Douglas R. Stinson, *New results on modular Golomb
rulers, optical orthogonal codes and related structures*, Ars Mathematica
Contemporanea 20 (2021), 1–27, Theorem 2.3(9), determines
\(\mathrm{MGR}(11)=\{120,133\}\cup\{v:v\ge135\}\), independently excluding
\((134,11)\).  Official source:
https://doi.org/10.26493/1855-3974.2374.9ff ; preprint:
https://arxiv.org/abs/2007.01908 .  The self-contained DFS above, rather
than reliance on that published computer search, is the certificate used
here.

## Effect on the reduction

The previous implication “if \(C(v)\ge B(v)-1\) for all \(v\), then
\(h(N)\ge\sqrt N-5\) for all \(N\)” now has a false hypothesis, so it gives
no lower-bound theorem for \(h\).  This counterexample does **not** show
that the asserted bound on \(h(N)\) itself is false.  No larger \(v\) is
needed for the kill condition or for refuting the cyclic conjecture.
