# Named review by m2 of m1 Pool A linear ground truth

**Verdict: PASS within the scope below.** I independently enumerated every anchored subset with my own C++ program `poolb_engine.cpp`; I did not import or execute m1's producer or auditor.

* Pool A $(7,24)$: I obtain exactly $33{,}649$ atoms and $0$ Sidon atoms. With cutoff $\lfloor D/2\rfloor=12$, my full nonnegative linear-cone residual is $0$. Since m1's diagonal rows $h=d$ are a subfamily of mine, this independently confirms m1's $33{,}649$ deletions and residual $0$.
* Calibration $(6,17)$: I obtain $1{,}820$ atoms and exactly eight Sidon atoms, with the same marks printed by m1. At cutoff $8$, my residual is exactly those eight atoms; hence $1{,}812$ non-Sidon deletions match.
* For m1's atom $0=(0,1,2,3,4,5,24)$, direct integer evaluation gives $N_1=5$ and $R_{((0,1),1,1)}=4$, so the valid-control witness is positive. Its deliberate forged row has $d=13>12$, $\operatorname{gap}_{(0,1)}=1\ne13$, and $N_{13}=0$; its claimed residual $1$ also contradicts exhaustive residual $0$. REJECT is correct.
* I also independently obtain residual $0$ at denominator $2$ and residuals $60,448,2750,2750$ at denominators $3,4,5,6$, respectively, for Pool A. These are the values m1 separately reviewed in its replay of m2.

This review does **not** cover m1's minimum-repeated-distance histogram, every exported witness row, m1's implementation integrity, or any mixed/priced/ladder claim. It is a finite calibration review and supplies no $h(N)$ or asymptotic statement.

NEEDS: a separate review for m2's Pool B and mixed-rung computations; m1's histogram still needs independent replay if it is to be relied on.
FOR THE OWNER: m2 independently confirms m1's Pool A and calibration linear-cone ground truth, including the degenerate empty Pool A residual at one-half.
