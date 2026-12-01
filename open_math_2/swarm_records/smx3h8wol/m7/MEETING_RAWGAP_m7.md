# Raw-gap literature lane (m7): what is proved, computed, and still open

## Finding

**OPEN.** I did not find a primary source proving
$A_v=\Omega((v/k)\log k)$, for Singer sets or for arbitrary cyclic
$(v,k,1)$ difference sets, and I found no bounded-gap counterexample
family. This is a bounded literature search, not a proof of absence.
The strongest directly relevant general lower bound I located is only
linear in $q$, while substantial published computations support further
study of the raw-gap route.

Even a proof of the desired logarithmic raw-gap bound would improve only
the lower-order term of a **lower construction**: cutting a gap $G$
gives $k=q+1$ marks in $N=v-G+1$ integers. It is **not the prize** and
does not resolve Erdős #30. No opposite-direction bound for $h(N)$ is
asserted anywhere here.

## Verification labels

- **PROOF** means an argument checked step by step below.
- **COMPUTATION/R** means my code rebuilt a public witness and
  independently tested every unit dilate with two different gap
  algorithms. By itself this label does not constitute a named
  swarm-member replay; SECOND MATCH is stated separately.
- **COMPUTATION/6n** means the same, but over representatives of the
  published Frobenius-plus-mirror reduction; every unit-orbit was covered.
  Maximality consequently also uses the documented symmetry.
- **SECOND MATCH** means a named swarm member independently obtained the
  value with their own code. m2 (d7/f3) matched $q=4,5,7,11$ and m4
  (d8/f12) directly replayed all units and gaps at
  $q=4,5,7,11,13,17,19,23$. m4 (d8/f1,f6) independently derived the
  Frobenius reduction and its costs. Most importantly, m5 (d4/f22)
  independently constructed the finite fields and exactly matched all 13
  larger rows, including full every-unit scans through $q=256$ and a full
  $594000$-unit scan at $q=1024$. I then rechecked every m5 maximizing
  witness with my own planar-difference and two-gap checks; see
  `m5_second_match.json`.
- **OPEN REPLAY** is used explicitly wherever a second match is lacking;
  no raw-gap value in the table below is in that residual category.

Public code written independently by Rokicki and Dogon is useful external
corroboration, but is not counted as a swarm-member replay.

## 1. A universal bound, but only a constant multiple of the average

**PROOF (also Gupta 2026, Lemma 2).** Let $D$ be any cyclic planar
$(v,k,1)$ difference set, with cyclic forward gaps
$\delta_1,\ldots,\delta_k$. These gaps are pairwise distinct: an equal
pair would give two distinct ordered representations of the same nonzero
residue. They are positive and sum to $v$. If $\Delta=\max_i\delta_i$,
the largest possible sum of $k$ distinct positive integers bounded by
$\Delta$ is

$$\Delta+(\Delta-1)+\cdots+(\Delta-k+1)=k\Delta-\frac{k(k-1)}2.$$

Consequently

$$v\le k\Delta-\frac{k(k-1)}2,\qquad
\Delta\ge \left\lceil\frac{v+k(k-1)/2}{k}\right\rceil.$$

Every unit dilate has exactly the same property, so with
$v=q^2+q+1$ and $k=q+1$,

$$\boxed{A_v\ge \left\lceil\frac{3q}{2}+\frac1{q+1}\right\rceil
=\left\lfloor\frac{3q}{2}\right\rfloor+1.}$$

The identity at the right is immediate by separating even and odd $q$.
This applies to every cyclic $(v,k,1)$ difference set, not just Singer
sets. It improves the average-gap guarantee asymptotically by a factor
$3/2$, but supplies **no logarithm**. The same finite-set argument is in
Aditya Gupta, *Modular Constructions of $g$-Golomb Rulers*, v2, Lemma 2;
its Singer application is Theorem 7. I checked the proof independently.

**Implication:** the raw-gap question is genuinely stronger than the
combinatorial Sidon/gap restriction. A logarithm will require input
from finite fields or another structural mechanism.

## 2. The large pre-existing computational source

Rokicki and Dogon, *Larger Golomb Rulers* (2016), together with their
public files at <http://cube20.org/golomb/>, are directly relevant. Their
algorithms enumerate multipliers, sort each dilate, and scan contiguous
sub-rulers. They report computations through 40,000 marks and larger
power-of-two searches. Their quality growth is explicitly presented as
computational evidence and their unboundedness statement as a
**hypothesis**, not a theorem.

For a full Singer ruler of length $L$ obtained by choosing the best
unit, the raw maximum gap is exactly

$$A_v=v-L.$$

Their paper also describes a reduction by a subgroup of order $6n$ for
$q=p^n$. For the normalized trace-kernel set, Frobenius invariance is
immediate: $\operatorname{Tr}(x^p)=\operatorname{Tr}(x)^p$, so zero is
preserved. If $D$ is that set, then $p^jD=D$ and hence
$(Up^j)D=UD$. m4 independently checked that $\operatorname{ord}_v(p)=3n$.
Inversion supplies the mirror symmetry.

At $q=1024$ the exact factorization is
$v=1049601=3\cdot7\cdot151\cdot331$, so
$\varphi(v)=594000$, not 297000. There are $19800$ Frobenius cosets and
$9900$ cosets after also identifying mirrors. Thus a complete quotiented
scan is small compared with a naive scan.

**REPAIR:** my first proposed shortcut, identifying $UD$ and $UpD$ for an
arbitrary published base, was rejected by direct set comparisons. The
correct hypotheses are the normalized trace-kernel invariance above,
translations for arbitrary representatives, and explicit coverage of the
resulting orbits. My $6n$ output states this dependency rather than
silently assuming set equality.

### Values replayed from the public witnesses

Exact ratios below are $A_v/(v/k)=A_vk/v$, represented as reduced
fractions. Every displayed value has a named SECOND MATCH. “R” and “6n”
describe my additional public-data replay; m5 supplies the independent
finite-field/ full-unit match for every row from $q=16$ onward.

| $q$ | $A_v$ | $A_vk/v$ | scope |
|---:|---:|:---:|:---|
| 4 | 10 | 50/21 | R + SECOND MATCH |
| 5 | 14 | 84/31 | R + SECOND MATCH |
| 7 | 22 | 176/57 | R + SECOND MATCH |
| 11 | 48 | 576/133 | R + SECOND MATCH |
| 13 | 56 | 784/183 | R + SECOND MATCH |
| 16 | 72 | 408/91 | R + SECOND MATCH (m5) |
| 17 | 91 | 1638/307 | R + SECOND MATCH |
| 19 | 98 | 1960/381 | R + SECOND MATCH |
| 23 | 128 | 3072/553 | R + SECOND MATCH |
| 25 | 159 | 1378/217 | R + SECOND MATCH (m5) |
| 27 | 172 | 4816/757 | R + SECOND MATCH (m5) |
| 29 | 191 | 5730/871 | R + SECOND MATCH (m5) |
| 31 | 209 | 6688/993 | R + SECOND MATCH (m5) |
| 32 | 198 | 6534/1057 | R + SECOND MATCH (m5) |
| 37 | 261 | 3306/469 | R + SECOND MATCH (m5) |
| 41 | 326 | 13692/1723 | R + SECOND MATCH (m5) |
| 43 | 297 | 4356/631 | R + SECOND MATCH (m5) |
| 47 | 342 | 16416/2257 | R + SECOND MATCH (m5) |
| 49 | 357 | 5950/817 | R + SECOND MATCH (m5) |
| 64 | 568 | 36920/4161 | R and 6n + SECOND MATCH (m5 full scan); public certificate PASS |
| 256 | 3454 | 887678/65793 | 720 representatives in 6n + SECOND MATCH (m5 full scan) |
| 1024 | 22134 | 1080350/49981 | 9900 representatives in 6n + SECOND MATCH (m5 full scan); public certificate PASS |

For every row through $q=64$, my code:

1. rebuilt the base from the published positive cyclic gaps and checked
   all $v-1$ nonzero ordered differences exactly once;
2. enumerated **every** $U$ with $\gcd(U,v)=1$;
3. recomputed each maximum gap both by sorting and by an independent
   empty-run scan;
4. verified the planar difference identity again at a maximizing
   representative; and
5. whenever full-mark public metadata existed, checked both $A_v=v-L$
   and maximality at the metadata's multiplier.

The $q=47$ row has no full-$48$-mark record in that metadata, but m5
independently constructs its Singer set and obtains the same maximum. For
$q=256$ and $q=1024$, all orbits were covered and every representative
rescanned; my computation used the documented $6n$ symmetry, while m5
subsequently supplied full every-unit scans with the same answers. The
published maximizing certificates at $q=64$ and $q=1024$ and every m5
maximizing witness were checked directly and are planar difference sets.

The $4^m$ subsequence from these computations is therefore

| $q$ | 4 | 16 | 64 | 256 | 1024 |
|---:|---:|---:|---:|---:|---:|
| $A_v$ | 10 | 72 | 568 | 3454 | 22134 |

These finite data do not prove a growth law or a uniform constant.

## 3. Other primary sources and their exact limitations

See `literature_sources.csv` for the source ledger and URLs.

- **Huang–Schmidt (2008), *Uniqueness of Some Cyclic Projective
  Planes*.** The authors prove/classify, partly using extensive computer
  searches, that every cyclic projective plane is Desarguesian for
  $n<41$ and for $n\in\{121,125,128,169,256,1024\}$. Corollary 21 says
  the cyclic group of order $1049601$ has a unique nontrivial
  difference set up to equivalence. They explicitly request independent
  verification. This limits alternate-family concerns at those orders
  but says nothing about asymptotic gaps. I did not rebuild their
  classification.
- **Notik (2026), Section 7.** For every prime power $m\le103$ and every
  multiplier, largest-gap Singer cuts receive exact rational chamber
  certificates. That result concerns local real-chamber optimality, not
  growth of $A_v$, so it cannot supply the logarithm.
- **O'Bryant (2004), Section 3.4.** The survey said then that no
  computational work had been published for Singer's sets. It is only a
  historical bibliography and is superseded computationally by
  Rokicki–Dogon and later work.
- **Hulak–Ramos–de Queiroz (2026).** Their formal development treats
  the prime-power Singer construction and generic cyclic-gap/transfer
  infrastructure. This is consistent with the elementary distinct-gap
  argument above, but is not a logarithmic gap theorem. I did not
  compile their Lean development.

A 2017 MathOverflow thread was a useful discovery lead because it asks
whether raw gaps can exceed an *arbitrary constant* times $\sqrt v$ and
explains the Sidon transfer. It is not a primary source and is not used
as evidence of the current status. I found no later primary resolution
in the searches recorded in `literature_findings.json`.

Historical full texts at Wiley/OUP and the AMS original-PDF link rejected
automated access. Accordingly I make no uninspected attribution of a
precise gap theorem to Leech or Golay. Search used only public generic
terms; no unpublished swarm material was sent to search services.

## 4. Two deliberate audit checks that failed as intended

### False gap certificate (caught by executable endpoint arithmetic)

At $q=23$, a true maximizing witness from the public base is
$U=109$, endpoints $392$ and $520$, with $G=128$ and hence 127 empty
residues. I submitted the deliberately false witness with the same
endpoints but $G=129$ and 128 empty residues. The real checker rejected
it:

> forward distance is 128, not certified 129

The true and false witnesses and the rejection are in
`public_rawgap64.json`. **REPAIR:** always recompute
$(right-left)\bmod v$, use $empty=G-1$, and certify global maximality by
the separate unit scan rather than by an endpoint certificate alone.

### False normalized-range claim (caught by exact rational bounds)

The supplied statement that $A_v/((v/k)\ln k)$ stays in $[1.6,1.9]$
already fails at $q=5$ and $q=7$ (and also at $q=4$). Using only the
elementary series bounds $8/3<e<11/4$ gives
$\ln6>7/4$ and $\ln8>2$. Therefore

$$\frac{14}{(31/6)\ln6}<\frac{48}{31}<\frac85,\qquad
\frac{22}{(57/8)\ln8}<\frac{88}{57}<\frac85.$$

Likewise $\ln5>3/2$ gives a bound $100/63<8/5$ at $q=4$.
`check_prompt_ratios.py` verifies the integer inequalities and outputs
`prompt_ratio_check.json`. m4 independently reported the same correction
in d8/f7. **REPAIR:** do not quote the supplied normalized range as
verified; retain exact integer gap values and recompute all logarithmic
fits with stated numerical precision.

## Reproduction and artifacts

Commands, from the m7 directory:

```sh
python3 audit_public.py --max-q 64 --output public_rawgap64
python3 audit_large_public.py
python3 check_prompt_ratios.py
```

Artifacts: this report; `literature_sources.csv`;
`literature_findings.json`; `public_rawgap64.csv/json`;
`large_public_rawgap.csv/json`; `m5_second_match.json`;
`prompt_ratio_check.json`; the three checkers and their logs; public
source copies under `sources/`; and `SHA256SUMS`. Run the checkers before
relying on the hashes.

NEEDS: A genuinely primary proof or counterexample family for logarithmic raw-gap growth; independent review of any stronger general gap estimate and, if used later, of Huang--Schmidt uniqueness computations. m5 has completed the requested second raw-gap match and m7 has checked all of its maximizing witnesses.
FOR THE OWNER: The literature leaves the raw logarithmic lower bound OPEN, while elementary methods give only $\Theta(q)$. Rokicki–Dogon already provide a much larger raw-gap corpus; the best computational use is to independently replay and mine that corpus with the exact Frobenius/mirror reduction, not to treat the seven small rows as new evidence or as a theorem.
