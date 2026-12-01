# Front 4 preregistration: the second bridge

Definitions are fixed before running the enumeration. An integer Golomb ruler is a finite set with distinct positive pairwise differences. A cyclic Sidon set $B\subset\mathbb Z_M$ has all $k(k-1)$ directed differences $a-b$ ($a,b\in B$, $a\ne b$) distinct; equivalently its sums $a+b$, including doubles, are distinct up to order. Let $C(M)$ be its maximum size, $h(N)$ the maximum size of an integer ruler in $[1,N]$, and
$$P(M)=\max\{k\ge1:k(k-1)\le M-1\}.$$

For an integer ruler $A$, a *full valid projection* modulo $M$ requires both injectivity of $a\mapsto a\bmod M$ and cyclic Sidon validity of the image. Let $\mu(A)$ be the least $M\ge2$ giving a full valid projection. Let $\rho_M(A)$ be the minimum number of marks deleted from $A$ so that the retained marks have a full valid projection modulo $M$, and
$$R(N,M)=\max\{\rho_M(A):A\subset[0,N-1]\text{ is an integer Golomb ruler}\},$$
with $R(N)=R(N,N)$. Translation of $A$ to minimum zero is legitimate: it stays in the interval and is a translation modulo every $M$, which preserves projection validity.

Claims to prove, not merely test:
1. $C(M)\le P(M)$ and $C(N)\le h(N)$.
2. Exact full-projection collision criterion in terms of the positive distance set $\Delta(A)$; for $M>D=\operatorname{diam}A$, validity is equivalent to $M\notin\{d+e:d,e\in\Delta(A)\}$ (repetition allowed), and $M>2D$ always suffices.
3. $h(N)\le C(M)+R(N,M)\le P(M)+R(N,M)$ for every $M$; in particular $R(N,2N-1)=0$ and $h(N)\le C(2N-1)\le P(2N-1)$. The latter recovers only $D\ge k(k-1)/2$, not the Erdős–Turán bound.
4. Compute exact small-$N$ values of $C(N)$, $h(N)$, and $R(N)$, with witnesses. Separately compute $\mu(A)$ for supplied optimal rulers and exhaustively for small diameters. Same-scale $R(N)=0$ is not assumed: exhibit every failure found, and do not extrapolate.

The prize path is exactly the conditional statement that a uniform $R(N)=O_\varepsilon(N^\varepsilon)$ bound for every $\varepsilon>0$ would imply $h(N)=\sqrt N+O_\varepsilon(N^\varepsilon)$. No such bound is asserted. If the computations do not determine a value, it will be reported as a bound, not an exact value. All enumeration uses exact integer arithmetic and independent brute-force replays on a smaller range.
