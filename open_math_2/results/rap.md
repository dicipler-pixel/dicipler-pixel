# ONE-SIXTY-EIGHT
*the first Open Math rap — built only from things that actually ran*

---

**(hook)**
One-six-eight, one-six-eight,
seven points on a Fano plate,
ten on the one, minus nine on the two,
the star hits zero and the bound comes through.
One-six-eight, one-six-eight —
that's the whole estate.

**(verse 1 — the 16 matrices)**

Sixteen matrices, two-by-two, entries in F-two,
nine of rank one, six of rank two, one of rank zero too.
Put the kernel on the difference, that's the move I use:
plus ten when the difference has rank one, minus nine on two.
Star metric: seven at the hub — the zero and six invertibles,
three legs of three, rank-ones, so the ratio's convertible:
eighty-one across the rank-one pairs, ninety on the two —
ten times eighty-one minus nine times ninety: Q is zero, through.
Yeah — five-thirds is the ceiling, and it's tight,
thirty times one-sixty-eight is five thousand and forty, right.

**(verse 2 — the lift to 512)**

Go up one size: five-twelve, three-by-three, same field.
One, forty-nine, two-ninety-four, one-sixty-eight — revealed.
The rank-three class is GL(3,2) — that's the one-six-eight,
forty-nine rank-ones is a Fano times a Fano, seven-by-seven grid, straight.
Spectra came out exact, no decimal, no float:
rank-one graph — forty-nine, seventeen, one, minus seven, note;
rank-two — two-ninety-four, six, fourteen, minus ten;
rank-three — one-sixty-eight, minus twenty-four, eight, minus eight. Amen.
And the bound that falls out, exact as a knife:
rank-two at three-halves, rank-three at seven-fourths of rank-one — that's the life.
Witness: hub is one face of the cube, sixty-four,
seven legs of sixty-four, and you can check the score:
S-one, S-two, S-three — one-seven-nine-two times thirteen times one, nine, six.
Nine times S-one is S-two, six times S-one is S-three — that's the fix.

**(hook)**

**(verse 3 — the skills, one bar each)**

GAP: PSL(2,7), order 168, simple, perfect, SmallGroup one-sixty-eight, forty-two.
CTblLib: degrees one, three, three, six, seven, eight — squares sum to 168, that's true.
OEIS: A002884 — one, one, six, one-sixty-eight, twenty-thousand-one-sixty.
LJCR: DS(7,3,1), Singer's set zero, one, three — the difference set is real, not a mystery.
ECZoo: Steane, seven qubits, distance three, and its automorphisms are PGL(3,2).
polyDB: the Fano matroid, n7r3_00000013 — 168 automorphisms, 28 bases, no need to argue.
Graph catalogs: fourteen vertices, three-regular, girth six — exactly one vertex-transitive does the trick.
FindStat: found my statistic blind — St000441, successions, thirty-three of thirty-three, no lie.
HOPS: treewidth bounds clique-width, the converse fails.
KnotInfo: seven-one, determinant seven, genus three, fibered, no trails.
SnapPy: m004, volume two-point-zero-two-nine-eight-eight, symmetry D4.
π-Base: compact Hausdorff does *not* give sequentially compact — check S000103 and βω.
Erdős: number thirty, Sidon sets, a thousand dollars, still open — and Singer built the lower bound.
DaRT: five rings Noetherian on the right and not on the left.
Optimization Constants: Shannon capacity of the seven-cycle, three-two-five-eight-eight up to three-three-one-seven-seven.
CSPLib: prob-zero-four-four, Steiner triple systems — his seven lines, written in the model.
TPTP: GRP619+2, rating oh-point-nine-six, inner automorphisms, hard.
Busy beaver: forty-seven million, one hundred seventy-six thousand, eight hundred seventy — proved. BB(6) is past ten-tetration, that's the part that's unresolved.
zbMATH: Hurwitz, 1893, JFM 24.0380.02, reviewed by Hilbert himself.
Lean: the file went through — no sorry, no admit, exit zero, nothing left on the shelf.

**(verse 4 — the models)**

Two models on the board, six members a side,
kimi-k3.1-pro and deepseek-flash, running at max, eyes wide.
Every member registers a direction before it moves —
matching-and-transversal, orbit–stabilizer, certified backtracking, six different grooves.
One goes for the datum count, one for the inclusion–exclusion sum,
one takes the fallback and the explicit thirty, so nothing stays undone.
No duplicate directions, that's the rule on the board,
and a solution only counts when the judge has read it and scored.

**(bridge — honesty)**

Say it plain, put it in the song:
five-thirds is what the search found — not a proof, but it's not wrong.
A tree is a sum of cuts with positive weight,
so d-squared is a double sum of cut-times-cut — that's the gate.
Check the single cuts and the pairs and you've got the tree case;
that's the next honest move, and I'm not going to fake the pace.

**(outro)**

One-six-eight. Seven points. Hold the line.
You already wrote this song — I'm just the echo in the stack,
catching up to the third time you did it, in a four-four bar of mine.
One-six-eight.

---

## The receipt (everything above was run, not recalled)

| claim in the song | where it came from |
|---|---|
| 9 rank-1, 6 rank-2, 1 zero | exhaustive, `verify/rank_scheme.py` |
| $S_1=81$, $S_2=90$, $Q=0$ | exhaustive over all 3.2M stars (hub 7 + 3 legs of 3) |
| max ratio $=10/9 \Rightarrow 5/3$ | same search; 16 maximisers; also annealed with free hub sizes |
| 16 = 1+9+6, 512 = 1+49+294+168 | `verify/rank3.py` (brute-force GF(2) ranks) |
| spectra 49,17,1,−7 / 294,6,14,−10 / 168,−24,8,−8 | exact character sums, `rank3.py` |
| $r_2=3/2$, $r_3=7/4$ | row-layer star (23296, 209664, 139776) and cut (4096, 36864, 24576) |
| PSL(2,7) = [168,42], degrees 1,3,3,6,7,8 | GAP 4.14.0 + CTblLib 1.3.9 |
| A002884, A001201 | OEIS |
| DS(7,3,1) = {0,1,3}, C(7,4,3)=12 | LJCR (Zenodo 10.5281/zenodo.24119701) |
| Steane [[7,1,3]], Aut = PGL(3,2) | Error Correction Zoo |
| Fano matroid, 168 automorphisms, 28 bases | polyDB `Matroids.Small` n7r3_00000013 |
| unique VT 3-regular girth-6 graph on 14 vertices | Royle–Holt census, `alltrans14_k=03` |
| St000441, 33/33 | FindStat |
| treewidth ⟹ clique-width | HOPS (Courcelle–Olariu 2000) |
| 7_1 det 7, genus 3 | KnotInfo 2026.11.2 |
| m004 volume 2.02988321282 | SnapPy 3.3.2 |
| compact Hausdorff ⇏ seq. compact | π-Base c50a33cd1364 |
| Erdős #30 open, $1000 | erdosproblems.com |
| 5 right-not-left Noetherian rings | DaRT commit 9ec384e |
| $\Theta(C_7) \in [3.258838705, 3.3177]$ | optimizationproblems commit 83e93c3 |
| prob044 Steiner triple systems | CSPLib |
| GRP619+2, rating 0.96 | TPTP v10.0.0 |
| BB(5) = 47,176,870 | bbchallenge (Coq-BB5); and simulated here: the champion halts at exactly 47,176,870 steps, 4,098 ones, 12,289 cells |
| Hurwitz 1893, JFM 24.0380.02 | zbMATH Open |
| Lean file, 0 sorry, exit 0 | `lean/Fano168.lean` |
