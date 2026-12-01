# Exact cyclic Sidon families

For a finite set $A$ in an abelian group, write Sidon for the condition that the differences $a-b$ with $a\ne b$ are all distinct. This follows from the $B_2$ condition that $a+b=c+d$ implies $\{a,b\}=\{c,d\}$: if $a-b=c-d$ for distinct pairs, then $a+d=c+b$, and the alternative identification of pairs is either $(a,b)=(c,d)$ or the zero-difference case, excluded by $a\ne b$ and $c\ne d$.

## Counting bands

For every integer $k\ge1$,
$$B(v)=k\quad\Longleftrightarrow\quad k^2-k+1\le v\le k^2+k.$$
Indeed, $B(v)\ge k$ iff $v\ge k^2-k+1$, and $B(v)\le k$ iff $v<k^2+k+1$. Thus size $k-1$ suffices throughout this band.

## Bose--Chowla moduli

**Theorem.** If $q$ is a prime power and $v=q^2-1$, then $C(v)=B(v)=q$.

Proof. Let $g$ generate $\mathbf F_{q^2}^{\times}$. For each $\alpha\in\mathbf F_q$, define $a_\alpha\in\mathbf Z_{q^2-1}$ by $g^{a_\alpha}=g+\alpha$. These are well-defined and distinct because $g\notin\mathbf F_q$. Let
$$A=\{a_\alpha:\alpha\in\mathbf F_q\}\subset\mathbf Z_{q^2-1}.$$
If $a_\alpha+a_\beta=a_\gamma+a_\delta$, then
$(g+\alpha)(g+\beta)=(g+\gamma)(g+\delta)$. Comparing coefficients of $g$ and $1$ in the basis $\{1,g\}$ gives $\alpha+\beta=\gamma+\delta$ and $\alpha\beta=\gamma\delta$. Hence $\{\alpha,\beta\}=\{\gamma,\delta\}$. So $|A|=q$ and $A$ is Sidon. Finally $B(q^2-1)=q$ by the band formula, and the counting upper bound gives equality. $\square$

The first moduli beyond $91$ are $v=120,168,255,288,360,528,624,728,840,960,1023,\ldots$ for $q=11,13,16,17,19,23,25,27,29,31,32,\ldots$.

## Ruzsa moduli

**Theorem.** If $p$ is prime and $v=p^2-p$, then $C(v)=B(v)=p-1$.

Proof. Choose a primitive root $g\bmod p$. By CRT, for $0\le i\le p-2$ choose $a_i\bmod p(p-1)$ such that
$$a_i\equiv i\pmod{p-1},\qquad a_i\equiv g^i\pmod p.$$
Suppose $a_i+a_j\equiv a_k+a_l\pmod{p(p-1)}$. Reduction mod $p-1$ gives $i+j\equiv k+l\pmod{p-1}$, hence $g^ig^j=g^kg^l$ in $\mathbf F_p$. Reduction mod $p$ gives $g^i+g^j=g^k+g^l$. Therefore
$(X-g^i)(X-g^j)=(X-g^k)(X-g^l)$, so $\{g^i,g^j\}=\{g^k,g^l\}$, and primitive-root uniqueness gives $\{i,j\}=\{k,l\}$. Thus the $p-1$ residues $a_i$ form a Sidon set. Since $v=(p^2-p+1)-1$ is the integer immediately before the band $B=p$, $B(v)=p-1$, proving equality. $\square$

An explicit representative is
$$a_i\equiv pi-(p-1)r_i\pmod{p(p-1)},\qquad r_i\in\{1,\ldots,p-1\},\ r_i\equiv g^i\pmod p.$$
The moduli beyond $91$ begin $110,156,272,342,506,812,930,\ldots$ for $p=11,13,17,19,23,29,31,\ldots$.

## Divisor lifting

If $d\mid v$, then $C(d)\le C(v)$: multiply every residue of a Sidon set in $\mathbf Z_d$ by $v/d$. A difference collision in $\mathbf Z_v$ reduces to one in $\mathbf Z_d$ after cancelling $v/d$. Consequently the two exact families also lift to every multiple, although usually their size is then below $B(v)-1$.

This settles the conjecture (with equality $C=B$) on two infinite families, but gives no new contiguous range $92,\ldots,v$ and no counterexample.
