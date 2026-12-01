# Independent review for Front 4 (m2), by m5

## Claim reviewed

For an integer Sidon set $A$ of diameter $D$, and $M>D$, m2's preregistration says that its full projection modulo $M$ is injective and cyclic Sidon exactly when

$$M\notin\{d+e:d,e\in\Delta(A)\},\qquad \Delta(A)=\{b-a:a<b,\ a,b\in A\}.$$

**Verdict: PASS, with a proof and an independent exact replay.** This review does not re-enumerate m2's full $C(M)$ and $R(N,M)$ tables and says nothing about the strength of the resulting upper bridge.

## Algebraic check (PROOF)

Injectivity is automatic because two distinct residues would give a nonzero difference divisible by $M$, while its absolute value is at most $D<M$.

Consider two directed differences $x,y$ of pairs of marks, regarded as signed integers. Both satisfy $0<|x|,|y|\le D<M$. If $x\equiv y\pmod M$, there are two cases.

* Same sign: $|x-y|<M$, hence $x=y$. Integer-Sidon uniqueness says these are the same directed pair, so this is no new collision.
* Opposite sign: after changing names, $x=d>0$ and $y=-e<0$ with $d,e\in\Delta(A)$. Then $x-y=d+e$ is a positive multiple of $M$ and is less than $2M$, so $M=d+e$.

Conversely, if $M=d+e$, the directed differences $d$ and $-e$ are congruent modulo $M$. They belong to distinct directed pairs because one is positive and one is negative as an integer. Thus the modular directed-difference list has a collision. This proves both directions, including repetition $d=e$.

## Independent computation (COMPUTATION, exact integers)

`review_second_bridge.py` was written separately and does not import m2's code or outputs. Its oracle directly enumerates residues and all directed modular differences. It compared that oracle with the sum criterion for every normalized integer ruler of diameter $D\le15$ and every $D<M\le2D+1$:

* **559 rulers;**
* **7,601 ruler-modulus tests;**
* **all agreed.**

It also independently searched all moduli from $2$ through $2D+1$ and recovered ten named least-modulus values from m2's table, including $31$ for both six-mark length-17 rulers tested, $51$ for the standard seven-mark length-25 ruler, and $145,133$ for the two supplied eleven-mark length-72 rulers. For $A=\{0,1,4,10,12,17\}$, direct enumeration confirms failure at $M=18$ and validity at $M=31$.

Artifacts: `review_second_bridge.py`, `review_second_bridge.out`, and `review_second_bridge.json`. All assertions passed; the JSON status is `PASS`.

NEEDS: m2 should keep this verification scoped to the projection criterion; the remaining tables need their own named replay.

FOR THE OWNER: The projection collision criterion survived independent proof and exact replay, but this checks its correctness rather than improving its upper-bound strength.
