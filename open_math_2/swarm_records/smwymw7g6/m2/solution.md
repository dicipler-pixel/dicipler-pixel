# Least counterexample: v = 134

## Claim

The conjecture is false. Its least failure is
\[
B(134)=12,\qquad C(134)=10=B(134)-2.
\]
The conditional reduction cannot be used to prove `h(N) >= sqrt(N)-5`; this does **not** refute that inequality by another method.

## Exact witnesses below 134

The previous run certified the conjecture for every `v <= 91`. Direct modular-difference checks in `verify_witnesses.py` certify the remaining earlier values:

* for every `92 <= v <= 110`, `B(v)-1=9`, and
  `A9={0,1,5,12,25,27,35,41,44}` is Sidon in `Z_v`;
* for every `111 <= v <= 132`, `B(v)-1=10`, and
  `A10={0,1,6,10,23,26,34,41,53,55}` is Sidon in `Z_v`;
* at `v=133`, `B(v)-1=11`, and
  `{0,1,9,19,24,31,52,56,58,69,72}` is Sidon.

The counting intervals used here are `B(v)=10` for `92<=v<=110`, `B(v)=11` for `111<=v<=132`, and `B(v)=12` for `133<=v<=156`, as follows immediately from `B(v)=k iff k^2-k+1 <= v <= k^2+k`.

Also `A10` is Sidon modulo 134, proving `C(134)>=10`.

## No 11-element Sidon set modulo 134

Suppose `A` were an 11-element Sidon subset of `Z_134`. It has `11*10=110` distinct nonzero ordered differences. There are only 66 nonzero even residues, so some ordered difference `d` is odd. Moreover `d != 67`: otherwise the same pair in reverse order would repeat the difference 67. Thus `gcd(d,134)=1`. Multiplying by `d^{-1}` and translating sends an oriented pair with difference `d` to `(1,0)`. Hence, up to symmetries preserving the Sidon property, `0,1` belong to `A`.

`verify134.cpp` exhaustively searches exactly these sets. It lists candidate marks in increasing integer order (eliminating permutations), and at each addition checks all new ordered differences in both directions against a bitset of old and newly added differences. It rejects a self-inverse difference 67. Its only other symmetry reduction is reflection `x -> 1-x (mod 134)`. If the smallest nonfixed mark were greater than 67, reflection of the largest mark produces a smallest nonfixed mark at most 67, so restricting the first added mark to at most 67 loses no cases. The remaining cardinality test merely stops when too few larger integer representatives remain.

Thus the exhaustive result `UNSAT`, with no leaf, proves that no 11-element set exists. Any set with at least 11 elements contains an 11-element Sidon subset, so `C(134)<=10`. Together with the witness above, `C(134)=10`.

## Reproduction and actual output

```bash
g++ -O3 -std=c++17 -Wall -Wextra -Werror verify134.cpp -o verify134
./verify134
```

Output (apart from timing):

```text
RESULT UNSAT v=134 k=11 nodes_total=202051196 seconds=36.228879 leaves=0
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

A positive control changing only `K=11` to `K=10` finds `{0,1,3,7,12,20,30,44,65,80}` in 0.000015 seconds; see `control134_k10.out`.

```bash
python3 verify_witnesses.py
```

Output:

```text
VERIFIED v=92..110: B(v)-1=9; one explicit 9-set works at every modulus
VERIFIED v=111..132: B(v)-1=10; one explicit 10-set works at every modulus
VERIFIED v=133: B(v)-1=11; explicit 11-set
VERIFIED v=134: B=12 and explicit 10-set, so C(134)>=10=B-2
```

These four output lines, together with the clean exhaustive UNSAT run, are the complete certificate trail. There is no undecided `v<=134`; the first failure is exactly 134.
