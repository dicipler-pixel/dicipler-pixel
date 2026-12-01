# CRT necessary conditions for a 16-mark Sidon set modulo 319

**Status: proof of the general inequalities; exact computation for the supplied object. This is not a nonexistence proof.**

Let $A\subset\mathbb Z_{319}$ be a directed-difference Sidon set: its 240 ordered nonzero differences are distinct. Write $319=11\cdot29$ and let $a_i$ be the number of marks in residue $i\pmod{11}$ and $b_j$ the number in residue $j\pmod{29}$.

For every nonzero $h\in\mathbb Z_{29}$ there is exactly one $d\in\mathbb Z_{319}$ with $d\equiv0\pmod{11}$ and $d\equiv h\pmod{29}$. Every ordered pair within one mod-11 fibre has its difference in this list, and full Sidon uniqueness implies
$$\sum_i a_i(a_i-1)\le 28.$$
There is no pair with full difference zero, which accounts for excluding $h=0$. Reducing these inequalities to residue sums of squares,
$$16\le\sum_i a_i^2\le44.$$
Similarly, the ordered pairs within mod-29 fibres inject into the ten nonzero residues divisible by 29, so
$$\sum_j b_j(b_j-1)\le10,\qquad16\le\sum_j b_j^2\le26.$$

These are also the coefficient bounds obtained from $r_A(d)=|\{(x,y)\in A^2:x-y=d\}|$: $r_A(0)=16$ and $r_A(d)\le1$ for $d\ne0$. Summing $r_A$ over a divisor class gives the same inequalities. They do not imply $C(319)\le15$.

For the supplied $S=\{0,54,265,193,118,260,96,230,259,227,317,149,14,248,240,310\}$, direct integer enumeration gives
$$\sum_i a_i^2=36,\qquad \sum_j b_j^2=24,$$
so both necessary conditions hold. The mod-11 fibre sizes (sorted) are $(4,2,2,2,2,1,1,1,1)$, and the mod-29 fibre sizes are $(3,2,1,1,1,1,1,1,1,1,1)$.

The nonzero ordered differences have multiplicities
$$r_S(54)=r_S(265)=2,$$
and all other 236 represented nonzero residues have multiplicity one; 80 nonzero residues are absent. Explicitly, the only colliding pairs are
$$54-0=0-265=54,\qquad0-54=265-0=265.$$
Thus the unique undirected defect is precisely the 3-term progression $\{-54,0,54\}=\{265,0,54\}$. In particular, descriptions saying there is only one doubled **directed residue** are imprecise: in an odd group, inverse symmetry makes the second directed residue double as well.

Bibliographic check: Buratti and Stinson, *New Results on Modular Golomb Rulers, Optical Orthogonal Codes and Related Structures*, arXiv:2007.01908v2 (2020), Section 3. Its displayed nonexistence theorems concern moduli $k^2-k+2\ell$ close to $k^2-k$ and impose no exclusion at $k=16,v=319$.
