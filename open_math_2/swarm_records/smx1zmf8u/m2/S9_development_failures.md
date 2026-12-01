# S9 preserved development failures (m2)

1. **Ill-conditioned exact active-set solve — REJECTED.** For the rounded 32-point scalar kernel, an exact 112-constraint dual solve produced numerators/denominators with thousands of decimal digits. The numerical Gram matrix also failed Cholesky factorization (`LinAlgError: Matrix is not positive definite`) because of conditioning, despite the formal QP being positive definite. This was not used in any certificate. It was replaced by rational rounding plus Hou–Zhao's exact common feasibility repair; only the subsequently checked feasible inequalities and exact $a,b$ are claimed.

2. **Positive-separation mass claim — CERTIFIED FALSE.** The assertion $\sum_{\delta>0}\max_{s,t}C_{st}(\delta)\ge1$ is false. Take both kernels to be the unit delta at zero: every positive-separation correlation is exactly zero. Correct statements are $\sum_{\delta\in\mathbb Z}\max C_{st}(\delta)\ge1$ (zero included) and the channel lower bounds stated in the no-go file.

3. **Mixed-channel transposition — INTENTIONAL FALSE CERTIFICATE, REJECTED.** On $A=[0,1,3]$, labels $[G,L,G]$, and the exact unequal kernels in `s9_review_verify.py`, replacing a physical pair contribution $2C_{st}$ by $2(C_{st}+C_{ts})$ gives a different rational energy. The script asserts that direct and incorrect expressions differ, while direct and correct four-channel expressions coincide.

4. **Ledger tightness is not extra LP content — RETAINED AS A SCOPE CORRECTION.** The first computation found `short_pairs == rad` on all 24 rows. It would be incorrect to infer an additional cut: $\sum_{\delta\le r}z_\delta\le r$ is already the sum of the constraints $z_\delta\le1$. This distinction is retained in the final verdict.

5. **Finite opposite-label improvements are NOT promoted.** With the two fixed identity-test kernels, the opposite crowding assignment has lower actual energy than either actual fixed-kernel energy on 2 of 24 staged rows. These exact signs are recorded only as counterexamples to an over-broad claim that every labelled energy must be worse pointwise; they are not an asymptotic certificate and triggered no tuning.

6. **Bad symmetry positive control — REJECTED TEST DATA.** The first added check used `(1/2,1/4,1/4)` as an allegedly symmetric kernel. It is not palindromic, so its cross-correlations correctly violated the symmetric reflection identity. This was a bug in the reviewer's control data, not in m1's lemma. The vector was corrected to `(1/4,1/2,1/4)`, and the script now checks that equality exactly alongside unit correlation masses.

NEEDS: no further compute is requested on these failed routes.

FOR THE OWNER: each discarded step is separated from the exact results that survived replay.
