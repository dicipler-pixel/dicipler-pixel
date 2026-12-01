# Independent census, homometry, and probe audit

Member `m8`, direction `d9`. Every search below is **COMPLETE** within its stated finite scope. Arithmetic is exact integer arithmetic. “Pair sums” always means unordered sums with doubles included.

## 1. Two independent complete enumerations

For each diameter $D$ with $15\le D\le40$, the direct enumerator tests every ruler

$$A=(0,a_1,a_2,a_3,a_4,D),\qquad 0<a_1<a_2<a_3<a_4<D.$$

It requires all $\binom72=21$ unordered sums to be distinct. It then keeps the lexicographic minimum of $A$ and its reflection $D-A$. There are **656,006 tuples** before the Sidon and reflection filters and **132,914 legal rulers** before reflection. This leaves **66,457 normalized rulers**.

The second enumerator does not inspect or import the packet's code. It generates marks in increasing order and maintains a bitset of sums already used. Adding a largest new mark $t$ is accepted exactly when none of the new sums $t+a$ or $2t$ meets that bitset or repeats another new sum. It finishes at the required endpoint $D$. The two implementations produce exactly the same set of normalized rulers, not merely the same count.

Grouping by the exact positive-difference indicator $(\mathbf1[d\in A-A]:1\le d\le D)$ gives **66,426 classes**, **31 non-singleton classes**, and class-size histogram **{2:31}**. These match the packet. Per-diameter normalized counts, all 31 representatives, and all spectra are in `census_audit.json`. In particular the count is zero at $D=15,16$ and starts at four for $D=17$.

**COMPUTATION (complete).** No exception, timeout, sampling, probabilistic hash, or external classification output is used. `python3 census_audit.py` replays the search and all assertions in about four seconds in this VM.

For six distinct marks, distinct positive differences and distinct unordered sums (doubles included) are equivalent. A repeated sum $a+b=c+d$ between different unordered pairs gives a nonzero repeated difference after rearrangement; reversing this rearrangement turns a repeated positive difference into a repeated sum between different unordered pairs. The script also checks this equivalence on every legal ruler.

## 2. What “homometric” means here — and what it does not

The packet's ambiguous spectrum is the **multiset of positive differences**. Since a Sidon ruler's positive differences are distinct, this is equivalently its positive-difference support. It is not the literal sum multiset $A+A$.

**PROOF: the full sum set already identifies a normalized Sidon ruler.** Let $0=\min A$, let $D=\max A$, and define

$$F(z)=\sum_{a\in A}z^a=\sum_{n=0}^D f_nz^n,\qquad Q(z)=\sum_{s\in A+A}z^s=\sum_{n=0}^{2D}q_nz^n.$$

Sidonicity makes every coefficient of $Q$ equal to $0$ or $1$; multiplicities are not needed. Counting unordered pairs and doubles gives the exact polynomial identity

$$2Q(z)=F(z)^2+F(z^2).$$

Also $f_0=1$, and $\max(A+A)=2D$ recovers $D$. Write $\varepsilon_n=1$ for even $n$ and $0$ otherwise. Comparing coefficients at degree $n\ge1$ yields

$$f_n=q_n-\frac12\left(\sum_{i=1}^{n-1}f_if_{n-i}+\varepsilon_n f_{n/2}\right).$$

Every term on the right was determined at earlier steps (for even $n$, $n/2<n$). Hence all coefficients $f_n$, and therefore $A$, are uniquely recoverable from the support $A+A$. The division by two is exact for data arising from a ruler; the implementation checks this and checks $f_n\in\{0,1\}$.

Consequently, **two distinct finite Sidon sets normalized to have minimum zero cannot have the same sum set $A+A$**. More generally, the same recursion shows that for any finite set containing zero, the unordered-sum **multiset** (allowing multiplicities for a non-Sidon set) determines the set. The stronger support statement uses Sidonicity.

The script performs this reconstruction for every one of the 66,457 rulers and recovers the original ruler each time. It also independently groups by the literal sum multiset: there are **66,457 classes and zero ambiguous families**. None of the 31 positive-difference-homometric pairs has equal literal sum multisets.

**Scope of the consequence.** This is a finite-seed reconstruction statement, not an upper bound on $h(N)$, not a uniform wall-loss estimate, and not a claim that one triangle probe or one outside placement reconstructs a seed. A wall experiment explicitly querying membership $x+y\in A+A$ uses additive data on which these seeds are not homometric. Whether a restricted set of wall queries supplies useful capacity information is a separate question.

## 3. Triangle-probe audit

For $\operatorname{tri}(A,u,w)=\#\{x:x,x+u,x+w\in A\}$, the script directly searches ordered integer triples using set membership, independently of the difference spectrum. It uses the reflection-symmetrized response

$$R_{u,w}(A)=\operatorname{sort}(\operatorname{tri}(A,u,w),\operatorname{tri}(A,-u,-w)).$$

Greedy training on the 14 ambiguous difference-spectrum pairs with $D\le30$, over $1\le u<w\le30$, with score equal to newly split pairs and tie-breaking by smaller $w$ then smaller $u$, chooses

$$[(2,8),(3,14),(4,10),(1,8)].$$

The steps split respectively **6, 5, 2, and 1** of the previously unresolved training pairs, hence all **14/14**. Exactly **3/17** held-out pairs with $D>30$ are split by at least one frozen probe. All per-pair responses and the identities of the three held-out separations are recorded in `census_audit.json`. This reproduces the packet; it does not turn the statistic into a predictor of $c_2$.

## 4. Hard witness and exact capacity check

For $A=\{0,2,7,18,22,31\}$ and $B=\{0,2,15,20,24,31\}$ in $[-10,41]$, the script confirms equal positive-difference spectra and nine individually legal sites for each seed. Exhaustively testing all $2^9$ subsets of those sites gives:

- $A$: no legal pair, maximum one added mark, maximum total size **7**;
- $B$: exactly one legal pair, $\{-6,34\}$, maximum two added marks, maximum total size **8**, with that pair as the unique maximizer.

These are capacities with each seed held fixed inside $[-10,41]$. They are not unrestricted values of $h(52)$.

## Files

- `census_audit.py`: standalone independent enumerator, reconstruction, probes, and capacity search.
- `census_audit.out`: complete summary output from the successful replay.
- `census_audit.json`: all per-diameter counts, ambiguous representatives and spectra, probe responses, and hard-witness certificates.
