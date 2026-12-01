# Finite cyclic-to-interval controls for the outside wall

## Outcome and exact scope

**COMPUTATION, COMPLETE over the stated finite searches.** All three supplied
16-mark cyclic controls have $136/136$ distinct unordered residue sums
(doubles included) and $240/240$ distinct directed nonzero differences.  Every
unit multiplier and every cut was enumerated.  The minimum interval diameters
are $203$, $214$, and $205$ for moduli $312$, $319$, and $314$, respectively,
reproducing the three values in the brief.  For each modulus there are exactly
two minimizing normalized cuts, and they are one reflection pair.

The outside wall is **vacuous at padding 10** on every minimizing transport:
there are no individually legal left or right candidates.  More strongly, no
one-mark addition is legal anywhere in $[-61,D+61]$ for any of the six
oriented minimizing transports.  Each seed is inclusion-maximal within its own
interval $[0,D]$ (no interior mark can be added), but I have **not** proved it
cardinality-maximal or computed $h(D+1)$.

A non-vacuous scaled-window experiment with $p=D$ finds hundreds of wall
collisions.  Thus the padding 10 zero loss must not be described as high joint
compatibility.  Conversely, these six examples do not prove or refute any
general uniform-loss bound: such a claim needs its seed class and window law
specified first.

There is no asymptotic, quarter-power, prize, or upper-bound claim here.  The
six moduli $308,309,310,311,315,316$ were not touched.  I did not replay the
separately attributed Lean certificate for modulus 314; all assertions below
come from the standalone exact computations in this directory.

## Conventions

For $A\subset[0,D]$ with $\min A=0$ and $\max A=D$, padding $p$ means
$$L_p=\{-p,\ldots,-1:A\cup\{x\}\text{ is Sidon on the left}\},$$
$$R_p=\{D+1,\ldots,D+p:A\cup\{y\}\text{ is Sidon on the right}\}.$$
A placement is $(x,y)\in L_p\times R_p$.  Since $x<0<D<y$, this ordered
left/right notation counts each unordered outside pair $\{x,y\}$ exactly once.
Same-side pairs are outside this experiment's scope.  Sidon always means all
unordered sums $a+b$, $a\le b$, including doubles, are distinct.

If $C=L_p*R_p$ is the exact integer coefficient convolution, then
$$K=\sum_{s\in A+A}C_s$$
is the killed-placement count, and $|L_p||R_p|-K$ is the survivor count.  This
is a cross-side count, **not** the full outside-pair loss and not the
unrestricted capacity $c_2$.

At $p=D$ the window contains every potentially individually illegal outside
position.  Indeed, for $x<-D$, all sums $x+a$ and $2x$ are negative and
separate, whereas old sums are nonnegative; hence $x$ is legal.  Similarly,
every $y>2D$ is legal.  This does **not** make the $p=D$ joint-placement census
complete on the infinite line: infinitely many further legal pairs exist.  It
is simply the fixed finite window used here.

## Complete transport enumeration

For each unit $u\in(\mathbb Z/v\mathbb Z)^\times$, form the sorted scaled
residues and cut at each of their 16 marks, unwrap, and translate the first mark
to zero.  Diameter is $\max A$.  Equivalently, for a fixed unit, the minimum
cut diameter is $v-g$, where $g$ is the largest circular gap.  The second
formula was used by the independent critic.

The searches covered $\varphi(v)\cdot16$ labelled unit/cut choices:

| modulus $v$ | $\varphi(v)$ | labelled choices | distinct normalized cuts | least diameter | maximum gap |
|---:|---:|---:|---:|---:|---:|
| 312 | 96 | 1536 | 1536 | 203 | 109 |
| 319 | 280 | 4480 | 4480 | 214 | 105 |
| 314 | 156 | 2496 | 2496 | 205 | 109 |

The lexicographically first minimizing transport in each reflection pair is:

```text
v=312, D=203, unit=53, sorted start index=2, start residue=128:
A=(0,5,15,29,55,61,63,88,99,106,127,168,180,181,184,203)

v=319, D=214, unit=314, sorted start index=11, start residue=251:
A=(0,6,7,11,43,81,89,101,104,114,128,130,149,158,180,214)

v=314, D=205, unit=247, sorted start index=1, start residue=109:
A=(0,5,11,25,38,80,87,90,116,124,133,148,164,183,187,205)
```

Their reflections $A'=(D-a)_{a\in A}$, sorted increasingly, are respectively

```text
(0,19,22,23,35,76,97,104,115,140,142,148,174,188,198,203)
(0,34,56,65,84,86,100,110,113,125,133,171,203,207,208,214)
(0,18,22,41,57,72,81,89,115,118,125,167,180,194,200,205)
```

The full provenance for the reflected cuts is in the JSON and printed output.

**PROOF (transfer, with scope).** Multiplication by a unit preserves distinct
modular sums.  Any normalized cut is an injective integer lift of the 16
residues.  An integer unordered-sum collision would reduce to a modular sum
collision; uniqueness modulo $v$ forces the same unordered pair of residues,
and injectivity of the lift forces the same pair of integer marks.  Therefore
every cut is an ordinary interval Sidon set, doubles included.  The scripts
also check this directly for all 8512 normalized transports.

## Narrow-window degeneracy

At $p=10$, all six oriented transports have
$$|L_{10}|=|R_{10}|=0,\qquad \text{tested}=\text{survivors}=K=0.$$
There are zero direct joint checks in this regime because there are no joint
placements to check.  The nearest individually legal outside marks in the two
orientations are:

| modulus, diameter | left/right distances, first orientation | left/right distances, reflection | least padding with both sides nonempty |
|---|---|---|---:|
| 312, $D=203$ | 95 / 67 | 67 / 95 | 95 |
| 319, $D=214$ | 105 / 62 | 62 / 105 | 105 |
| 314, $D=205$ | 109 / 109 | 109 / 109 | 109 |

These distances are exact: the candidate lists at $p=D$ were exhaustively
computed, and every position outside that window is individually legal by the
proof above.  Since every listed distance exceeds 61, the stronger no-addition
statement for $[-61,D+61]$ follows.  In particular, padding 21 (the convention
that reproduces the collaborator's main chart totals elsewhere in this swarm)
would be just as vacuous on these controls as padding 10.

## Non-vacuous wall spectra at $p=D$

For the lexicographically first transport of each pair:

| modulus | $D$ | $|L_D|$ | $|R_D|$ | tested | survivors | killed $K$ | active sums in $A+A$ |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 312 | 203 | 32 | 34 | 1088 | 499 | 589 | 100 |
| 319 | 214 | 45 | 71 | 3195 | 1496 | 1699 | 111 |
| 314 | 205 | 34 | 41 | 1394 | 626 | 768 | 87 |

Reflection exchanges the left and right counts ($32,34\leftrightarrow34,32$,
etc.) and leaves the other totals unchanged.  Active sum means a pair sum
$s=a+b$ whose convolution coefficient is nonzero.  Since each transported seed
is Sidon, each such $s$ has exactly one responsible unordered old-mark pair
$(a,b)$.

For every one of the $2(1088+3195+1394)=11354$ placements at $p=D$, counting
both orientations, the wall verdict equals a direct test of
$A\cup\{x,y\}$.  The JSON stores, for every active sum, its exact coefficient,
all killed $(x,y)$ placements, and the responsible $(a,b)$.  It also stores
all surviving placements.  In difference form each stored collision satisfies
$a-x=y-b$; the independent critic checked these equalities as well.

**Failure mode (COMPUTATION, exact finite scope).** A near-extremal-looking
control can have zero narrow-window wall loss solely because $L$ and $R$ are
empty.  At the scaled window $p=D$, the same seeds instead lose respectively
$589/1088$, $1699/3195$, and $768/1394$ of their individually legal cross-side
placements.  These numbers are not bounds for other seeds or windows; they
show why the words “near-extremal,” “padding,” and “loss” need explicit
quantifiers before a uniform statement can be inferred.

## Reproduction and independent criticism

Run, with Python 3 and no third-party packages:

```bash
python3 cyclic_controls.py
python3 cyclic_controls_critic.py
```

On this VM the commands took approximately 0.24 s and 0.16 s.  The first uses
unordered sums and enumerates all labelled cuts.  The second is a genuinely
independent implementation: it uses distinct positive differences for interval
Sidonicity and the maximum-gap formula for minimum cuts, then recomputes every
saved candidate, survivor, spectrum coefficient, and responsible pair.  Both
completed with exit status 0.

Files:

* `cyclic_controls.py`: construction and exact integer wall convolution;
* `cyclic_controls.out`: complete summary, marks, provenance, and totals;
* `cyclic_controls_spectra.json`: all per-sum witnesses and placements;
* `cyclic_controls_critic.py` and `.out`: independent replay.

No search was stopped early.  The only exhaustive populations claimed are the
explicitly listed unit/cut searches, one-mark candidate windows, and finite
cross-side placement products above.  All broader extrapolation remains
unknown, not negative.
