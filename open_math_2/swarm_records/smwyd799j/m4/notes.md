# 30 labelled Fano planes, 168 automorphisms each, and 30 · 168 = 7!

**Fallback deliverable (covers all three parts (a), (b), (c) of the problem, but as a
script-verified computation plus a human orbit–stabilizer proof — not as a Lean proof).**

Files:
* `designs.py` — complete self-verifying enumeration and automorphism check.
* `notes.md` — this file: the explicit list, the verification summary, the human proof.
* `designs_out.txt` — the recorded output of `python3 designs.py --lean` (exit code 0).
* `Designs30.lean` — the same 30 systems as Lean `Finset` literals, with the facts
  re-checked inside Lean 4 by `native_decide` (data artifact for the Lean track; it
  does **not** contain the completeness argument, i.e. not the deliverable file).

Reproduce: `python3 designs.py` (≈15 s, exit code 0 iff every assertion holds).

---

## 1. Definitions

Let $X = \{0,1,\dots,6\}$. A **Steiner triple system** (STS) on $X$ is a family $S$ of
3-element subsets of $X$ (*blocks*) such that every 2-element subset of $X$ is contained
in exactly one block. This is the standard definition; nothing else is assumed.

Since $X$ has $\binom72 = 21$ pairs and each block contains exactly $3$ pairs, any STS
has exactly $7$ blocks, and each point lies in exactly $3$ blocks. (Both are *derived*
here — in `designs.py` by the literal predicate `is_sts`, and in the enumeration by
construction. In particular both are consequences of the definition, not extra axioms.)

The **automorphism group** of an STS $S$ is
$\mathrm{Aut}(S) = \{\sigma \in \mathrm{Sym}(X) : \sigma(S) = S\}$,
where $\sigma$ acts block-wise, $\sigma(S) = \{\sigma(B) : B \in S\}$.

---

## 2. The exhaustive enumeration (why 30 and not just ≥ 30)

`designs.py` enumerates **all** STS on $X$ by an exact-cover search that cannot lose a
solution:

> `rec(chosen, covered)`: if some pair of $X$ is not covered by `chosen`, let $q$ be the
> least such pair and branch over all 35 triples $B \ni q$ whose three pairs avoid
> `covered`; recurse with `chosen + [B]`. If no pair is uncovered, record `chosen`.

Every STS is reached: if $S$ is an STS and its blocks chosen so far are a subset of $S$,
the least uncovered pair $q$ *must* be covered in $S$ by some block $B \in S \setminus
\text{chosen}$ (uniqueness of the covering block), and $B$ is among the branches. Hence
the search tree contains $S$; by induction on $|S \setminus \text{chosen}|$ every STS is
produced, so the number of systems produced is exactly $|\{S : S \text{ is an STS}\}|$.

Checks performed by the script (each an `assert`, so the exit code certifies them):

| check | result |
|---|---|
| number of systems produced by the complete search | **30** |
| every produced family satisfies the literal definition (`is_sts`) | OK (30/30) |
| independent recount over **all** $\binom{35}{7} = 6\,724\,520$ 7-element subsets of the 35 triples | **30** |
| every point of every system lies in exactly 3 blocks | OK (30/30) |
| $|\mathrm{Aut}(S)|$, testing all $5040$ bijections $X \to X$, for each system | **168** for all 30 |
| $\mathrm{Sym}(X)$-orbit of one system | **30**, and equals the whole set of 30 |
| systems containing a fixed block, minimised over all 35 blocks | **6** for every block ($=30\cdot7/35$) |
| systems whose blocks through $0$ give a given perfect matching of $\{1,\dots,6\}$ | **2** for each of the 15 matchings |
| $30 \cdot 168$ vs $7!$ | $5040 = 5040$ |

---

## 3. The explicit list of all 30 labelled Steiner triple systems on $\{0,\dots,6\}$

(Blocks written as digit strings; each row is one system, blocks in lexicographic order.)

```
 1.  012 034 056 135 146 236 245
 2.  012 034 056 136 145 235 246
 3.  012 035 046 134 156 236 245
 4.  012 035 046 136 145 234 256
 5.  012 036 045 134 156 235 246
 6.  012 036 045 135 146 234 256
 7.  013 024 056 125 146 236 345
 8.  013 024 056 126 145 235 346
 9.  013 025 046 124 156 236 345
10.  013 025 046 126 145 234 356
11.  013 026 045 124 156 235 346
12.  013 026 045 125 146 234 356
13.  014 023 056 125 136 246 345
14.  014 023 056 126 135 245 346
15.  014 025 036 123 156 246 345
16.  014 025 036 126 135 234 456
17.  014 026 035 123 156 245 346
18.  014 026 035 125 136 234 456
19.  015 023 046 124 136 256 345
20.  015 023 046 126 134 245 356
21.  015 024 036 123 146 256 345
22.  015 024 036 126 134 235 456
23.  015 026 034 123 146 245 356
24.  015 026 034 124 136 235 456
25.  016 023 045 124 135 256 346
26.  016 023 045 125 134 246 356
27.  016 024 035 123 145 256 346
28.  016 024 035 125 134 236 456
29.  016 025 034 123 145 246 356
30.  016 025 034 124 135 236 456
```

System no. 1 is the standard Fano plane
$012, 034, 056, 135, 146, 236, 245$ (the lines of $\mathbb{F}_2^3$: $\{a,b,a+b\}$ for
$a,b \neq 0$, $a \ne b$, under $0=(0,0,0)$, $1=(1,0,0)$, $2=(0,1,0)$, $3=(0,0,1)$,
$4=(1,1,0)$, $5=(1,0,1)$, $6=(0,1,1)$). Every one of the 30 is isomorphic to it —
indeed the script shows the 30 form a **single** $\mathrm{Sym}(X)$-orbit.

---

## 4. Human-readable orbit–stabilizer proof of $30\cdot168 = 7!$

Let $\mathcal P$ be the set of all Steiner triple systems on $X$ and $G = \mathrm{Sym}(X)$.

**(i) $G$ acts on $\mathcal P$.** For $\sigma \in G$ and $S \in \mathcal P$ put
$\sigma\cdot S = \{\sigma(B) : B \in S\}$. This is again an STS: $\sigma$ is a bijection of
$X$, hence maps the set of pairs of $X$ bijectively to itself and maps blocks
(= 3-element subsets) to blocks, so "every pair lies in exactly one block" is preserved
in both directions. Clearly $\mathrm{id}\cdot S = S$ and
$\sigma\cdot(\tau\cdot S) = (\sigma\tau)\cdot S$, so this is an action of $G$ on
$\mathcal P$. ($|G| = 7! = 5040$.)

**(ii) The action is transitive.** Fix $S_0 \in \mathcal P$ (e.g. system 1 above). The
orbit $G\cdot S_0 = \{\sigma \cdot S_0 : \sigma \in G\}$ therefore has at most $5040$
elements; `designs.py` computes this orbit explicitly and finds it has exactly $30$
elements and equals all of $\mathcal P$. So $G \cdot S_0 = \mathcal P$: any two STS on
$X$ are related by a permutation of $X$, i.e. there is exactly one "Fano plane" up to
relabelling.

**(iii) The stabiliser is the automorphism group.** For $S \in \mathcal P$ the stabiliser
$G_S = \{\sigma \in G : \sigma\cdot S = S\}$ is, by the definition of the action, exactly
$\mathrm{Aut}(S)$. `designs.py` tests, for each of the 30 systems, all $5040$ bijections
and finds exactly **168** automorphisms; so $|G_S| = 168$ for every $S \in \mathcal P$.

**(iv) Orbit–stabiliser.** For a finite group acting on a set,
$|G| = |G_S| \cdot |G\cdot S|$: the map $\sigma \mapsto \sigma\cdot S$ is a surjection
$G \to G\cdot S$ whose fibres are exactly the left cosets $G_S\sigma$, each of size
$|G_S|$; hence $|G| = |G_S|\cdot|G \cdot S|$. Applying this to $S = S_0$ and using (ii)
and (iii):

$$5040 \;=\; |G| \;=\; |G_{S_0}| \cdot |G\cdot S_0| \;=\; 168 \cdot 30 .$$

Since $7! = 5040$, we get

$$\boxed{\;30 \cdot 168 = 7!\;}$$

Equivalently $|\mathcal P| = [G : G_{S_0}] = 7!/168 = 30$, which is the statement that
there are exactly 30 labelled Fano planes on 7 points — the "168" of the problem title
being the order of the automorphism group $\mathrm{PGL}(3,2) = \mathrm{GL}(3,2) =
\mathrm{PSL}(2,7)$.

Note that (iv) is a theorem about any finite group action, so the *only* inputs from the
computer are (ii) and (iii) — a transitivity check and 30 stabiliser orders, each an
exhaustive test over the 5040 permutations, i.e. 30 finite checks of a totally explicit
nature.

---

## 5. Corroborating arithmetic (classical, no computer)

Independently of the enumeration one can *predict* the numbers:

* Total number of blocks: $\binom72/\!\binom32 = 21/3 = 7$ blocks per system; there are
  $\binom73 = 35$ triples, so the incidence count $\sum_{B} \#\{S : B \in S\} =
  7\cdot|\mathcal P|$ gives $35 \cdot |\mathcal P|/7 = 5\cdot|\mathcal P|$ ... i.e.
  $|\mathcal P| = 35\cdot 6/7 = 30$ once one knows that each block lies in exactly 6
  systems (script-verified, and equal to $30\cdot 7/35 = 6$).
* The 3 blocks through a point give a perfect matching of the remaining 6 points
  (script: all 15 matchings occur, each for exactly 2 systems), whence at most
  $15\cdot 2 = 30$ — the classical hand proof of the count, matching the search.
* $7!/168 = 5040/168 = 30$.

---

## 6. What is and is not covered

* Covered (script-verified, exit code 0): the complete list of the 30 labelled STS on
  $\{0,\dots,6\}$; that there are exactly 30; that each has exactly 168 automorphisms;
  that $30\cdot 168 = 7!$; plus the structural facts used in the proof.
* Covered (human proof, §4): the orbit–stabilizer derivation of $30\cdot168=7!$ from
  transitivity and $|\mathrm{Aut}|=168$.
* **Not** covered: a formal Lean 4 proof. `Designs30.lean` only re-checks the 30-element
  data (`isSTS` for each, distinctness, 168 automorphisms each, total 5040) inside Lean;
  it contains **no** completeness argument, so it is not the deliverable `Fano168.lean`.
