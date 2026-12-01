# Obstruction syntax and higher-arity separation

All claims below concern ordinary integer Sidon sets: all unordered pair sums, including doubles, are distinct. The computational claims are replayed by `certify.py`; its output is `certificates.txt`.

## 1. Exact algebraic classification (PROOF)

Let `A` be Sidon and let `U` be all sites in the given window for which `A ∪ {u}` is Sidon. Consider an inclusion-minimal forbidden `T ⊂ U`. Minimality implies that every colliding pair of sums uses every element of `T`: otherwise deleting an unused element would leave a smaller forbidden subset. There are only four endpoint occurrences in two unordered sums.

For `|T|=2`, the possible equations are exactly

* `u+v = a+b` with `a,b ∈ A` (a sum obstruction);
* `u+a = v+b` with `a,b ∈ A` (a difference obstruction);
* `2u = v+a`, or the same with `u,v` reversed, with `a ∈ A` (a double obstruction).

The equation `2u = a+b` and a collision between `u+a` and two old pairs are already excluded by individual legality.

For `|T|=3`, there are exactly two possibilities:

* **T_old:** `u+v = w+a` for some `a ∈ A`;
* **T_AP:** `2u = v+w`, with `u,v,w` distinct.

For `|T|=4`, there is exactly one possibility:

* **Q_balanced:** `u+v = w+x`, with all four added marks distinct.

No other pattern can use all three or four new marks in only four endpoint occurrences. In particular this proves the packet's support bound `|T|≤4`, and the `{0,2}` unit test proves that arity four cannot be lowered.

Every minimal higher obstruction is a clique in the compatibility graph `G` on `U`, where `uv ∈ G` means that `A ∪ {u,v}` is Sidon. Conversely:

* an additive triple of either displayed form whose three pairs lie in `G` is a minimal obstruction;
* a balanced additive quadruple is minimal precisely when it is a clique in `G` and none of its four triples is a higher obstruction.

This gives a complete arithmetic characterization of the stored higher edges. It also gives an exact criterion for the **hypergraph**, not merely its independence number, to equal its 2-shadow: `G` must contain no T_old or T_AP triangle and no balanced additive four-clique. Under the no-triangle condition, every such four-clique is automatically minimal. Independence numbers can still tie when higher edges exist but do not remove every maximum pair-independent set.

## 2. A sumset form of the full compatibility test (PROOF)

Write `S+S = {x+y : x,y ∈ S}` with repetitions allowed, and `S+A = {x+a : x∈S, a∈A}`. For every `S ⊂ U`, the following are equivalent:

1. `A ∪ S` is Sidon;
2. all three conditions hold:
   * `S` is independent in the pair-conflict shadow (equivalently, a clique in `G`);
   * `S` itself is Sidon, including doubles;
   * `(S+S) ∩ (S+A) = ∅`.

To see this, singleton and pair compatibility dispose of every collision having at most two new marks. After that, a collision within `S+S` says exactly that `S` is not Sidon. A collision between `S+S` and `S+A` has the form `u+v=w+a`; if `u=v` it is a pair obstruction, and otherwise it is T_old. The remaining T_AP and Q_balanced relations are precisely the three- and four-mark ways that `S` can fail to be Sidon. All other sum-collision categories involve at most two added marks.

Then higher-arity control can be split into two genuinely different resources: additive relations internal to `S`, and cross relations between `S+S` and `S+A`. A pair-only model is valid exactly when those resources create no additional restriction on the relevant pair-independent sets.

## 3. Strict, realizable arity stages (COMPUTATION)

These examples use the **entire** legal candidate set `U` in the stated interval, not a hand-selected subset of candidates. Each stage's alpha is the largest subset avoiding the indicated obstructions. Exact direct enumeration of `A ∪ S` independently confirms the final capacity.

### T_old strictly helps

`A={0,8}`, `W=[0,8]`, `U={1,2,3,5,6,7}`:

* pair-shadow alpha: `3`, witnessed by `{1,5,6}`;
* after the two T_old edges: `2`, witnessed by `{1,3}`;
* direct full capacity: `2`.

The pair witness is a T_old edge because `0+6=1+5`. There are seven minimal pair obstructions, two T_old edges, no T_AP edges, and no quadruple edges.

### T_AP strictly helps after T_old

`A={0,9}`, `W=[0,9]`, `U={1,2,3,4,5,6,7,8}`:

* pair-shadow alpha: `4`;
* after T_old edges: `3`, witnessed by `{1,4,7}`;
* after both kinds of triple: `2`, witnessed by `{1,3}`;
* direct full capacity: `2`; there are no quadruple edges.

The set `{1,4,7}` survives every pair and T_old obstruction, but `1+7=4+4`. There are ten pair, twelve T_old, and two T_AP obstructions. Thus pure arithmetic-progression obstructions can strictly improve a model already containing every old-endpoint triple.

### Arity four strictly helps after every pair and triple

`A={0,14}`, `W=[0,14]`, with
`U={1,2,3,4,5,6,8,9,10,11,12,13}`:

* pair-shadow alpha: `5`;
* after all T_old and T_AP triples: `4`, witnessed by `{1,3,8,10}`;
* full hypergraph alpha: `3`, witnessed by `{1,3,8}`;
* direct full capacity: `3`.

Every proper subset of `{1,3,8,10}` is compatible, but `1+10=3+8`. There are eighteen pair, thirty T_old, eight T_AP, and six balanced-quadruple obstructions. This is a full-window realization of the necessity of arity four, stronger than an abstract hypergraph or selected-candidate example.

In all three examples the verifier exhaustively checks the sumset equivalence on every subset of `U`: respectively `64`, `256`, and `4096` subsets. It also reproduces the hard controls' obstruction counts `(36,0,0)` and `(35,0,0)` and capacities `1` and `2`, and both packet unit tests.

## 4. Consequence for the matching instrument (COMPUTATION)

The exact disjoint-obstruction matching bounds in the three examples remain respectively `3`, `4`, and `6`, even after adding all higher obstructions; the corresponding exact capacities are `2`, `2`, and `3`. The higher-arity drops above are therefore invisible to the matching bound in these instances. The detailed intermediate matching values are in `certificates.txt`.

This is a witnessed failure mode, not a universal negative theorem. It shows that a bound which only packs disjoint obstructions cannot certify the strict T_old, T_AP, and Q_balanced gains witnessed here.

## 5. Scope

The algebraic classification and sumset equivalence are proved uniformly for every finite integer seed and window. The three numerical examples are exact finite computations. They do **not** supply a seed-uniform capacity bound, an asymptotic estimate for `h(N)`, or a uniform quantification over the sum in direction 4. No cyclic witness or graph on a finite modulus is used. The search scripts and all arithmetic are standard-library Python with exact integers.
