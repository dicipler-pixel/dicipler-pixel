# Frozen scaled-seed replay

Written after the first witness generator ran, before the independent replay.
No numerical trend claim depends on the greedy witness sizes.

Theorem to test independently. Fix a Sidon A0 with D0=max A0>=2, set A=tA0,
D=tD0 and w=t(D0-1). Then exactly (t-1)(D0-1)+S0 offsets are silent, where
S0 is the base silent count at width D0-1: every nonmultiple of t is silent,
and a multiple tj is silent iff j is silent for A0.

Take any 3AP-free C in L=floor(w/2)+1,...,w. Delete multiples of t and then
keep at most one point per residue modulo t. The remaining B is 3-compatible:
same-residue differences are required for l-j to lie in t Delta(A0);
l-2j<0 in the upper half; and r=p+q+y is impossible because p+q>w and y>=0.
APs are excluded by subsetting C. Thus a Behrend fibre proves
alpha_3(A,w)>=t exp(-O_A0(sqrt(log t))) as t grows, while alpha_4=C_R=O(sqrt N)
for N=D+w+1 by counting all distances of the final ruler.

The canonical local-dual support with all at-most-s forbidden-set rows and
upper rows z_j<=1 is at least ceil(S/s), for s=3 and s=4 (every variable must
be covered, and one row covers at most s variables). This is a support count,
not the number of available rows and not a lower bound for nonlocal aggregates.

Independent replay criteria: use positive differences, not the generator's
unordered sums; regenerate every silent offset exactly; validate every output
alpha_3 witness through arity three; and prove the reported full-window
capacities by exhibiting the witness and excluding every (capacity+1)-subset.
