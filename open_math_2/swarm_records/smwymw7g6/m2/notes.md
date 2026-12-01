# Direction d6: analytic obstructions

## Kill condition (fixed before computations)
The conjecture is decided by the least `v` for which `C(v) <= B(v)-2`. I will report either that exact `v` with a certificate that no Sidon set of size `B(v)-1` exists in `Z_v`, or the largest initial range for which my argument decides all cases. Heuristic failure alone is not a counterexample.

## Normalization
A k-subset A of Z_v is Sidon iff its k(k-1) ordered differences a-b (a != b) are pairwise distinct. Since differences occur in +/- pairs, this is equivalent to the binomial(k,2) absolute difference pairs filling distinct non-self-inverse +/- classes. Hence k(k-1) <= v-1. When v is even, NO unordered pair can have difference v/2: its two ordered differences would both equal v/2.

Target: k=B(v)-1. A size-k witness proves C(v)>=B(v)-1.

WARNING: C(v) is not known to be monotone, and fixed-residue embedding into every larger modulus is false. Example: {0,1,5} is Sidon in Z_7 but not in Z_8 (the antipodal pair 1,5 has two ordered differences 4). A fixed A in Z_w does embed into any multiple of w. It also embeds into Z_v for v>=2w-1: signed integer differences lie in [-(w-1),w-1], so equality modulo v forces equality over Z, hence modulo w. More generally v>2*diam(A)+1 suffices after choosing a diameter-minimizing lifting.
