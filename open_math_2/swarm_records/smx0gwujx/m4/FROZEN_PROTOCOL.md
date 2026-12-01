# Front 4 frozen protocol: one-footprint channels

Scope: finite measurements only. No asymptotic, h(N), prize, or priority claim. All channel counts and law expectations are exact integers/Fractions.

For an anchored ordered atom A=(0=x_0<...<x_{k-1}=D), define R_d(A)=#{i<j:x_j-x_i=d}, K=binomial(k,2), and N_1(A)=#{1<=d<=D:R_d(A)=1}. Also record Z_0=#{d:R_d=0}, U=#{d:R_d>=1}, V=#{d:R_d>=2}, E=sum_d(R_d-1)_+, maximum R_d, and the occupancy set {d:R_d=1}.

Primary literal test (genuine rulers): independently re-read raw marks, check R_d<=1, and test the identities N_1=K, U=K, V=E=0, Z0=D-K, and max occupied distance=D. Record the frontier deficit Delta=k^2-D=k^2-K-Z0. On the complete 66,457-row six-mark census also use the diameter excess delta=D-17 (the supplied optimal reference), so Z0=delta+2, Delta=21-Z0=19-delta, and N_1 has zero variance. Do not report a Pearson/Spearman coefficient for a constant predictor. Test the same identities on every RULERS_01 row and the 11 additional tabulated optimal rulers k=17..27. Pooling different k is not a diameter correlation; residualize only the trivial exact value N_1-K.

Location check: tabulate exact occupancy counts by physical length and diameter for the complete census and, separately, for D=17,18,19 near-extremal cells. These are descriptions of the difference set, not a new singleton-multiplicity signal. Do not select a location score after seeing its association with delta.

Mixture-level secondary test (different question, because genuine rulers make N_1 constant): for arbitrary atoms derive and verify N_1=K-E-V and N_1<=K-2 on every non-Sidon atom. Read only exact certified laws, with integer atom multiplicities and weights summing to one: the 21-atom unconditional law at (8,33), the 12-atom unconditional law at (11,71), and genuine optimal point masses at (8,34),(11,72). Recompute every atom's R_d and every exact expectation from raw marks. Report support size, N_1 range/distribution, E[N_1], E[E], E[V], and Sidon support mass. Compare only within the same k and explicitly label the below-optimum laws as non-Sidon pseudo-laws, not rulers or new feasible stronger-model witnesses. Check their advertised slot-demand sums E[R_d]<=1.

Certified-minimizer diagnostics: tabulate N_1,K,E,V for the M4 argmin atoms at (8,33),(9,43),(10,54),(11,67..71) and pair-slot argmins at (11,55),(11,60). They are selected non-Sidon atoms, so no correlation or population prediction is inferred from them.

Independent verification: a second implementation will regenerate every R_d by unordered pair sums including doubles, compare all identities and exact expectations, and test non-Sidon controls including one-double (N_1=K-2) and a repeated/empty mixed case. Source files are read-only; every output is written in this member directory.
