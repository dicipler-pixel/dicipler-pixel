# The $B_2[g]$ hierarchy $h_g(N)$: exact values, two proved lemmas, and where the Sidon case $g=1$ sits

Member m5, direction d5.  Nothing here is a proof, disproof or improvement of Erdos problem 30;
the $g=1$ column below is that problem (Sidon numbers $h(N)$), and for it I only *reproduce*
known values up to $N=42$.  The content is the $g$-parameterised family that contains it.
Every statement is labelled PROOF, COMPUTATION or GUESS.

## 1. Definition and conventions

For integers $N\ge1$, $g\ge1$ let

  $h_g(N)=\max\{|A| : A\subseteq\{1,\dots,N\},\ \#\{(a,a')\in A^2: a\le a',\ a+a'=s\}\le g \ \text{for every } s\}$.

$h_1$ is exactly the Sidon number $h(N)$ of Erdos problem 30 (Sidon = all sums $a+a'$, $a\le a'$,
distinct).  In the ordered-representation convention of Martin-O'Bryant, *Constructions of generalized
Sidon sets*, JCTA 113 (2006) 591-607, arXiv:math/0408081 (abstract read directly), a set has
"at most $g'$ solutions of $k=s_1+s_2$" and classical Sidon is the case $g'=2$; so my $h_g$ is their
$R(2g,\cdot)$.  (Definition-level citation only; I use none of their constants.)

## 2. Two lemmas, with proofs

**Lemma 1 (counting bound).  PROOF.**  $h_g(N)\,(h_g(N)+1)/2 \le g\,(2N-1)$, hence
$h_g(N) < 2\sqrt{gN}+1$.
*Proof.*  The map $(a,a')\mapsto a+a'$ is defined on the $\binom{m+1}{2}=m(m+1)/2$ pairs with
$a\le a'$ of $A$ and takes values in $\{2,\dots,2N\}$, which has $2N-1$ elements; by hypothesis each
value has at most $g$ preimages.  So $m(m+1)/2\le g(2N-1)$, and
$m \le \big(\sqrt{1+8g(2N-1)}-1\big)/2 < 2\sqrt{gN}+1$. $\square$
Checked numerically at every computed point (section 5.D).

**Lemma 2 (the diagonal).  PROOF.**  For $N\ge2$: $h_g(N)=N \iff g\ge \lceil N/2\rceil$.
*Proof.*  $A=[1,N]$ has $|A|=N$; the number of pairs $a\le a'$ with $a+a'=s$ is
$\lfloor s/2\rfloor-\max(1,s-N)+1$ when positive, whose maximum over $s$ is $\lceil N/2\rceil$,
attained at $s=N+1$ ($=N/2$ pairs for $N$ even, $(N+1)/2$ for $N$ odd).
So $[1,N]$ is admissible iff $g\ge\lceil N/2\rceil$; and $h_g(N)\le N$ always. $\square$
Verified on all 249 computed values (section 5.E).

**Lemma 3 (staircase).  PROOF (trivial).**  $h_g$ is non-decreasing in $N$, so with
$N_g(M)=\min\{N: h_g(N)\ge M\}$ one has $h_g(N)=\max\{M : N_g(M)\le N\}$.

**Lemma 4 (interleaving construction).  PROOF.**  Let $S\subseteq[1,M]$ be a Sidon set, $g\ge1$,
$T=2M+1$, $A=\bigcup_{j=0}^{g-1}(S+jT)$.  Then $A$ is a $B_2[g]$ set, $|A|=g|S|$, and
$A\subseteq[1,(g-1)T+\max S]\subseteq[1,2gM]$ whenever $g-1\le M$.  Hence $h_g(2gM)\ge g\,h_1(M)$, and
with Singer's $h_1(M)\ge(1-o(1))\sqrt M$ (quoted from the problem statement, not re-derived)
$h_g(N)\ge(1-o(1))\sqrt{gN/2}$.
*Proof.*  $T>2M$, so a sum $a+a'=(s+jT)+(s'+j'T)=\sigma+(j+j')T$ has its quotient $j+j'$ and remainder
$\sigma=s+s'\in[2,2M]$ determined by its value.  As $S$ is Sidon, $\sigma$ determines the multiset
$\{s,s'\}$.  The representations of a fixed sum are thus the unordered pairs $\{s+jT,s'+j'T\}$ with
$s,s'$ and $j+j'$ fixed: at most $g$ of them (at most $\min(g,j+j'+1)$, resp. $\lceil g/2\rceil$ when
$s=s'$). $\square$
(COMPUTATION: the multiplicity bound was checked on 18,970 instances -- every Sidon
$S\subseteq[1,M]$, $M\le12$, $g\le7$, two choices of $T$ -- with 0 violations; and $|A|=g|S|$,
$\max A=\max S+(g-1)T$ exactly.)

**Consequence (PROOF + quoted input): a bracket valid for every fixed $g\ge1$**
$$(1-o(1))/\sqrt2 \;\le\; \liminf_{N}\frac{h_g(N)}{\sqrt{gN}} \;\le\; \limsup_{N}\frac{h_g(N)}{\sqrt{gN}} \;\le\; 2 ,$$
Lemma 1 giving the right side and Lemma 4 with Singer the left.  For $g=1$ the true limit is $1/2$
(ET/CHO upper, Singer lower); the bracket is therefore *not* sharp, and at $g=1$ its lower end
$0.707$ exceeds the truth.

## 3. What the exact data look like

$N_g(M)$ (least $N$ carrying a $B_2[g]$ set of size $M$), each entry certified by a completed
exhaustive search at $N_g(M)-1$:
- $g=1$: $M{=}1..8$: $1,2,4,7,12,18,26,35$  (these are $G(k)+1$ for the known optimal Golomb ruler
  lengths $G=0,1,3,6,11,17,25,34$, an external check of the implementation)
- $g=2$: $M{=}1..14$: $1,2,3,4,6,8,11,14,18,22,27,31,37,44$
- $g=3$: $M{=}1..17$: $1,2,3,4,5,6,8,10,12,14,17,20,24,28,32,36,41$
- $g=4$: $M{=}1..19$: $1,2,3,4,5,6,7,8,10,12,14,16,18,21,24,27,30,34,38$
- $g=6$: $M{=}1..23$: $1,\dots,12$ (identity up to $M=12$), then $14,16,18,20,22,24,26,28,31,33,36$
- $g=8$: $M{=}1..28$: $1,\dots,16$ (identity up to $M=16$), then $18,20,22,24,26,28,30,32,34,36,38,40$
(the identity stretches are Lemma 2: $g\ge\lceil M/2\rceil$.)

249 exact values in total: ranges of $N$ are $g=1$: $1..42$; $g=2$: $1..48$; $g=3$: $1..41$;
$g=4$: $1..39$; $g=6$: $1..38$; $g=8$: $1..41$ (raw tables with witnesses and per-$N$ certificate
node counts in `res_g1_og.txt`, `res_g2.txt`, `res_g3.txt`, `res_g4.txt`, `res_g6.txt`, `res_g8.txt`).

## 4. The observation (COMPUTATION + interpretation)

The counting bound of Lemma 1 is $2\sqrt{gN}$.  Exact values at the top of each range:

| $g$ | $N$ | $h_g(N)$ | $2\sqrt{gN}$ | $h_g/(2\sqrt{gN})$ | max of that ratio over $N$ in range |
|----|----|----|----|----|----|
| 1 | 42 | 8  | 12.96 | 0.617 | 0.756 ($N=7$) |
| 2 | 48 | 14 | 19.60 | 0.714 | 0.762 ($N=31$) |
| 3 | 41 | 17 | 22.18 | 0.766 | 0.775 ($N=20$) |
| 4 | 39 | 19 | 24.98 | 0.761 | 0.776 ($N=30$) |
| 6 | 38 | 23 | 30.20 | 0.762 | 0.782 ($N=36$) |
| 8 | 41 | 28 | 36.22 | 0.773 | 0.783 ($N=40$) |

- $g=1$ is the *extreme* member of the family: there the limit of $h_1/(2\sqrt N)$ is exactly $1/2$,
  by Erdos-Turan/BFR/Carter-Hunter-O'Bryant ($h(N)\le\sqrt N+0.98183N^{1/4}+O(1)$, quoted from the
  problem statement, not re-derived) and Singer ($h(N)\ge(1-o(1))\sqrt N$).  So for $g=1$ the counting
  bound fails by exactly a factor 2 in the leading term, and the entire open content is the $O(N^\varepsilon)$ error.
- For $g\ge2$ nothing I can prove pins the leading constant; the data only gives
  $h_g(N)\ge 1.43\sqrt{gN}$ ($g=2,N=48$), $1.55\sqrt{gN}$ ($g=8,N=41$).  GUESS: the ratio
  $h_g/\sqrt{gN}$ is strictly increasing in $g$ at fixed large $N$, and for each fixed $g\ge2$ it
  still grows with $N$ in the computed range.
- Mechanism (COMPUTATION): the engine of the whole Sidon upper-bound theory is "all differences
  distinct".  In the extremal sets found, the maximum multiplicity of a difference is
  $1$ ($g=1$), $6$ ($g=2,N=48$), $8$ ($g=3$), $10$ ($g=4$), $18$ ($g=6$), $23$ ($g=8$), while the
  sum-multiplicity is exactly $g$.  So the difference structure is unconstrained as soon as $g\ge2$:
  $g=1$ is exactly the boundary where the ET/CHO mechanism is available.

## 5. Certification detail

Method (COMPUTATION, exhaustive): depth-first search over strictly increasing $A\subseteq[1,N]$ with
counters $cnt[s]$; element $x$ is admitted iff $cnt[x+a]<g$ for all $a\in A$ and $cnt[2x]<g$; prunes
are (i) multiplicity, (ii) remaining pairs $\binom{M+1}{2}-\binom{t+1}{2}$ against the number of free
slots in $[\text{last}+1+\min A,\,2N]$.  For each $N$, $M$ is increased until the search fails; the
failure is a completed exhaustive search, and its node count is printed.  13,612,487,683 search nodes
in total.  The script `validate.py` re-checks every printed witness against the raw definition
(0 failures) and compares $h_g$ with brute force over *all* subsets of $[1,N]$ for $N\le14$
($g\le3$; $N\le12$ for $g=4$) — agreement everywhere.

## 6. What this does NOT give

No statement about Erdos 30 beyond $h_1(N)$ for $N\le42$ (which agrees with the known
optimal-Golomb-ruler values).  No upper bound better than Lemma 1.  No determination of the leading
constant for any $g\ge2$.  Lemma 2 and the identity stretches are exact but elementary.

## 7. Reproduction

```
gcc -O2 -o bg2 bg2.c ; gcc -O2 -o og og.c
./og 1 42 > res_g1_og.txt
./bg2 2 1 48 > res_g2.txt          # ~10 min;  ./bg2 3 1 41, ./bg2 4 1 39, ./bg2 6 1 38, ./bg2 8 1 41 likewise
python3 validate.py ; python3 analyse.py
```
