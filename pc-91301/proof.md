# No pure spin-9/2 state has order 3, and how close one can get

## 1. Statement

Let $`|\psi\rangle=\sum_{k=0}^{9}\sqrt{\binom9k}\,x_k\,|m=\tfrac92-k\rangle`$ be a normalised pure state of spin 9/2.
It has order $`t`$ if $`\langle\psi|(n\cdot J)^k|\psi\rangle`$ does not depend on the unit vector $`n`$ for $`k=1,\dots,t`$.
Let $`\rho_t`$ be the reduced state of $`t`$ of the nine spin-1/2 constituents and $`\mathcal A_t=\frac{t+1}{t}(1-\mathrm{Tr}\,\rho_t^2)`$.
Then $`0\le\mathcal A_3\le1`$, and $`\mathcal A_3=1`$ holds exactly for order 3.

**Theorem 1.** No pure spin-9/2 state has order 3.

**Theorem 2.** Every pure spin-9/2 state of order 2 satisfies

```math
\mathcal A_3\le\frac{11623+40\sqrt{42}}{11907}=0.99791967\ldots\lt 1 .
```

Equality holds for $`\Psi_-=\frac1{\sqrt6}(|\tfrac92\rangle+|-\tfrac92\rangle)-\frac1{\sqrt3}(|\tfrac32\rangle+|-\tfrac32\rangle)`$, which has order 2.

**Theorem 3.** Every pure spin-9/2 state satisfies $`\mathrm{Tr}\,\rho_3^2\gt 0.251436`$, so $`\mathcal A_3\lt 0.99808534`$.
Some state has $`\mathcal A_3\gt 0.99808495`$.

Theorem 2 and Theorem 3 each imply Theorem 1. Theorem 1 also has its own, shorter certificate, which uses rational numbers only.
The three proofs share Sections 2 and 3 and use different certificates.

## 2. Forms, transvectants and the star map

A form of order $`m`$ is a vector $`F=(F_0,\dots,F_m)`$, read as $`\sum_i\binom mi F_i\,u^{m-i}v^i`$.
For forms $`F,G`$ of orders $`m,k`$ and $`0\le r\le\min(m,k)`$ put $`M=m-r`$, $`K=k-r`$ and

```math
(F,G)_r[w]=\binom{M+K}{w}^{-1}\sum_{i+q=w}\binom Mi\binom Kq\sum_{s=0}^r(-1)^s\binom rs F_{i+s}\,G_{q+r-s},\qquad 0\le w\le M+K .
```

This is the $`r`$-th transvectant, a form of order $`m+k-2r`$. For a form $`F`$ of order $`m`$ define $`F^*_k=(-1)^k\,\overline{F_{m-k}}`$.

**Lemma 1.**
(a) $`(G,F)_r=(-1)^r(F,G)_r`$.
(b) $`F^{**}=(-1)^mF`$.
(c) $`((F,G)_r)^*=(F^*,G^*)_r`$.
(d) $`(F,F^*)_m=(-1)^m\sum_s\binom ms|F_s|^2`$, and for two forms of order $`m`$, $`(F,G^*)_m=(-1)^m\sum_s\binom msF_s\overline{G_s}`$.

*Proof.* (a) Replace $`s`$ by $`r-s`$ and exchange $`i`$ and $`q`$.
(b) $`F^{**}_k=(-1)^k\overline{F^*_{m-k}}=(-1)^k(-1)^{m-k}F_k`$.
(c) In $`(F^*,G^*)_r[w]`$ the summand contains $`F^*_{i+s}G^*_{q+r-s}=(-1)^{i+q+r}\,\overline{F_{m-i-s}G_{k-q-r+s}}`$ and $`i+q=w`$.
Put $`i'=M-i`$, $`q'=K-q`$, $`s'=r-s`$. Then $`m-i-s=i'+s'`$ and $`k-q-r+s=q'+r-s'`$.
Moreover $`(-1)^s=(-1)^r(-1)^{s'}`$, and the binomial coefficients do not change. The total sign is $`(-1)^{w}`$, so the sum is $`(-1)^w\overline{(F,G)_r[M+K-w]}`$.
(d) Here $`M=K=0`$. The sum is $`\sum_s(-1)^s\binom ms F_sG^*_{m-s}=\sum_s(-1)^s(-1)^{m-s}\binom msF_s\overline{G_s}`$. $`\square`$

From now on $`f=(x_0,\dots,x_9)`$ and $`g=f^*`$. In the checker $`f`$ and $`g`$ are independent variables. An identity between polynomials in $`(f,g)`$ then holds in particular for $`g=f^*`$. Put

```math
N=(f,g)_9,\qquad T_L=(f,g)_{9-L}\ (L=1,2,3),\qquad t_L=(-1)^L(T_L,T_L)_{2L}.
```

By Lemma 1(d), $`N=-\sum_k\binom9k|x_k|^2=-\langle\psi|\psi\rangle`$.
By (c), (b) and (a), $`T_L^*=(g,-f)_{9-L}=-(-1)^{9-L}T_L=(-1)^LT_L`$. So by (d)

```math
t_L=(T_L,T_L^*)_{2L}=\sum_s\binom{2L}s|T_L[s]|^2\ge0 .
```

**Covariants of two copies and two conjugate copies.** Let $`Q_a(f)=(f,f)_a`$ for $`a=0,2,4,6,8`$, of order $`o_a=18-2a`$.
For even $`J`$, $`\sigma=\pm1`$ (written S and D) and a pair $`(a,b)`$ with $`|o_a-o_b|\le J\le o_a+o_b`$ put $`r=(o_a+o_b-J)/2`$ and

```math
H_{ab}=(Q_a(f),Q_b(g))_r+\sigma(-1)^r(Q_b(f),Q_a(g))_r .
```

**Lemma 2.** For $`g=f^*`$ one has $`H_{ab}^*=\sigma H_{ab}`$. For every real symmetric positive semidefinite matrix $`X`$, indexed by pairs with the same $`(J,\sigma)`$,

```math
\sum_{p,p'}X_{pp'}\,\sigma\,(H_p,H_{p'})_J\ \ge0 .
```

*Proof.* By Lemma 1(c), $`Q_a(f)^*=Q_a(g)`$. Since $`o_a`$ is even, $`Q_a(g)^*=Q_a(f)`$ by Lemma 1(b).
So $`((Q_a(f),Q_b(g))_r)^*=(Q_a(g),Q_b(f))_r=(-1)^r(Q_b(f),Q_a(g))_r`$. This gives $`H_{ab}^*=\sigma H_{ab}`$.
Hence $`\sigma(H_p,H_{p'})_J=(H_p,H_{p'}^*)_J=\sum_s\binom Js H_p[s]\overline{H_{p'}[s]}`$ by Lemma 1(d), because $`J`$ is even.
For each $`s`$ the sum over $`p,p'`$ with a real positive semidefinite $`X`$ is nonnegative. $`\square`$

## 3. Order, multipoles and purity

**Lemma 3.** For a normalised state and $`t\in\{1,2,3\}`$: order $`t`$ holds if and only if $`T_L=0`$ for $`1\le L\le t`$.
For $`t=3`$ this is equivalent to the system $`R_{ab}:=\sum_l\binom6l x_{a+l}\overline{x_{b+l}}=\delta_{ab}/(4\binom3a)`$, $`0\le a,b\le3`$.

*Proof (by exact linear algebra, Claim 1).* In the coordinates $`x`$ the operators act by $`(J_+x)_{k-1}=(10-k)x_k`$, $`(J_-x)_{k+1}=(k+1)x_k`$, $`(J_zx)_k=(\tfrac92-k)x_k`$, and the inner product has weights $`\binom9k`$.
Write $`n\cdot J=zJ_z+\frac12(n_-J_++n_+J_-)`$ with $`n_\pm=n_x\pm in_y`$ and $`z=n_z`$.
Then $`F_k(n)=\langle\psi|(n\cdot J)^k|\psi\rangle`$ is a polynomial of degree at most $`k\le 3`$ in $`(n_+,n_-,z)`$. Its coefficients are linear forms in the 100 products $`\overline{x_i}x_j`$.

Let $`\mathcal P`$ be the space of polynomials of degree at most 3 restricted to the complex quadric $`n_+n_-+z^2=1`$.
Using $`z^2=1-n_+n_-`$, it is spanned by $`n_+^an_-^bz^c`$ with $`c\in\{0,1\}`$ and $`a+b+c\le3`$, so $`\dim\mathcal P\le16`$.
The checker takes 36 rational points of the quadric and finds that the matrix of monomials at these points has rank 16.
So $`\dim\mathcal P=16`$, and the value at any point $`n`$ is a linear combination of the values at the chosen points $`n_i`$. The coefficients sum to 1 because constants belong to $`\mathcal P`$.
Therefore $`F_k(n)-F_k(n_0)`$ always lies in the span of the linear forms $`F_k(n_i)-F_k(n_0)`$.
On the real unit sphere the polynomials of degree at most 3 also form a space of dimension $`1+3+5+7=16`$, by spherical harmonics. So restriction from $`\mathcal P`$ to the sphere is injective, and a function of $`\mathcal P`$ that is constant on the sphere is constant on the quadric.
Hence order $`t`$ holds exactly when all forms $`F_k(n_i)-F_k(n_0)`$ with $`k\le t`$ vanish at the state.
The checker verifies that these forms and the components of $`T_1,\dots,T_t`$ span the same space, of dimension $`t(t+2)`$: both ranks and the joint rank are $`t(t+2)`$.

In the same way the 16 forms $`R_{ab}-\delta_{ab}\langle\psi|\psi\rangle/(4\binom3a)`$ have rank 15 and span the same space as the components of $`T_1,T_2,T_3`$. $`\square`$

**Lemma 4.** $`\mathrm{Tr}\,\rho_3^2=\frac14N^2+\frac9{10}t_1+\frac32t_2+t_3`$ for normalised states.

*Proof.* In the Dicke basis of three constituents $`\rho_3`$ has the entries $`\sqrt{\binom3a\binom3b}\,R_{ab}`$. This follows from splitting the Dicke states,
$`|D^9_k\rangle\binom9k^{1/2}=\sum_a\binom3a^{1/2}\binom6{k-a}^{1/2}|D^3_a\rangle|D^6_{k-a}\rangle`$, and tracing out six constituents.
So $`\mathrm{Tr}\,\rho_3^2=\sum_{a,b}\binom3a\binom3bR_{ab}R_{ba}`$. The stated formula is then an identity between polynomials in $`(f,g)`$, and Claim 1 expands it in monomials. $`\square`$

Since $`N^2=1`$ and $`t_L\ge0`$, Lemma 4 gives $`\mathcal A_3=1-\frac43(\frac9{10}t_1+\frac32t_2+t_3)`$. So $`\mathcal A_3=1`$ exactly when $`T_1=T_2=T_3=0`$.

## 4. Theorem 1

Let $`A_i`$ ($`i=0,\dots,14`$) be the 15 cubic covariants $`((f,f)_a,f)_c`$ with the pairs $`(a,c)`$ listed under `cubics` in `certificate.json`. Let
$`h_1(f)=((f,f)_0,(f,f)_2)_{11}`$ and $`h_2(f)=((f,f)_0,(f,f)_4)_9`$. Both have order 10. For $`g=f^*`$ Lemma 1 gives $`h_a(g)=h_a(f)^*`$.
For $`L`$, $`i`$, $`j`$ let $`q_{Lij}=(A_i(f),A_j(g))_c`$, with $`c`$ chosen so that the order is $`2L`$. Let $`\mathrm{sw}`$ exchange $`f`$ and $`g`$.

**Certificate A.** There are rational numbers $`u_{Lij}`$ (85 of them, in the file) and rational $`p,q,l`$ with

```math
N^4=p\,(h_1(f),h_1(g))_{10}+q\,[(h_1(f),h_2(g))_{10}+(h_2(f),h_1(g))_{10}]+l\,(h_2(f),h_2(g))_{10}+\sum u_{Lij}(1+\mathrm{sw})(T_L,q_{Lij})_{2L}.
```

The matrix 
```math
\begin{pmatrix}p&q\\q&l\end{pmatrix}
```
 is negative definite. Here $`l=-5000`$.

Claim 2 proves the identity by expanding both sides in monomials of the 20 variables with integers, and it checks the two pivots of the negated matrix.

*Proof of Theorem 1.* Let $`\psi`$ be a state of order 3. By Lemma 3, $`T_1=T_2=T_3=0`$ at $`(f,g)=(f,f^*)`$.
The exchanged terms contain $`(g,f)_{9-L}=\pm T_L`$, so they vanish too. By Lemma 1(d) the rest is

```math
\langle\psi|\psi\rangle^4=\sum_s\tbinom{10}s\left(p|h_1[s]|^2+2q\,\mathrm{Re}\,h_1[s]\overline{h_2[s]}+l|h_2[s]|^2\right)\le0 .
```

This contradicts $`\langle\psi|\psi\rangle=1`$. $`\square`$

## 5. Theorem 2

Put $`\lambda=\frac{71-10\sqrt{42}}{3969}\gt 0`$ (indeed $`71^2=5041\gt 4200`$).

**Certificate B.** There are seven classes $`(J,\sigma)`$, namely 2D, 4S, 6S, 8S, 10D, 12D, 14D, with lists of pairs, matrices $`V_b`$, $`Z_b`$ and numbers $`u_{Lij}`$ (68 of them, $`L=1,2`$ only). All entries are in $`\mathbb Q(\sqrt{42})`$, and

```math
t_3N^2-\lambda N^4=\sum_b\sum_{p,p'}(V_b^TZ_bV_b)_{pp'}\,\sigma_b(H_p,H_{p'})_{J_b}+\sum u_{Lij}(1+\mathrm{sw})(T_L,q_{Lij})_{2L}.
```

Each $`Z_b`$ is positive definite.

Claim 3 checks the identity by expansion. The part without $`\sqrt{42}`$ and the part with $`\sqrt{42}`$ are two separate rational identities.
It checks $`Z_b\gt 0`$ by symmetric elimination over $`\mathbb Q(\sqrt{42})`$, where the sign of $`a+b\sqrt{42}`$ is decided by comparing $`a^2`$ and $`42b^2`$.

*Proof of Theorem 2.* For an order-2 state $`T_1=T_2=0`$, so the last sum vanishes. By Lemma 2 the first sum is nonnegative.
So $`t_3\ge\lambda`$ for a normalised state, and Lemma 4 gives $`\mathcal A_3=1-\frac43t_3\le1-\frac43\lambda=\frac{11623+40\sqrt{42}}{11907}`$.
For $`\Psi_-`$ take $`x_0=x_9=1`$, $`x_3=x_6=-1/\sqrt{42}`$ and all other $`x_k=0`$, with norm squared 6.
(Indeed $`\sqrt{\binom93}/\sqrt{42}=\sqrt2`$, which is the ratio of $`1/\sqrt3`$ to $`1/\sqrt6`$.)
Claim 3 computes $`T_1=T_2=0`$, $`T_3\ne0`$ and the exact value of $`\mathcal A_3`$. It equals the bound. $`\square`$

Certificate B was found on the kernel of the Gram matrices at $`\Psi_-`$. This plays no role in the proof.

## 6. Theorem 3

**Certificate C.** There are twelve classes $`(J,\sigma)`$ with $`J\le18`$ and symmetric positive definite matrices $`X_b`$ with entries in $`2^{-150}\mathbb Z`$. With $`\lambda'=0.251436`$ the polynomial

```math
E=\left(\tfrac14N^2+\tfrac9{10}t_1+\tfrac32t_2+t_3\right)N^2-\lambda'N^4-\sum_b\sum_{p,p'}(X_b)_{pp'}\,\sigma_b(H_p,H_{p'})_{J_b}-\epsilon N^4
```

has very small coefficients. Here $`\epsilon`$ is a positive rational number of about $`1.9\cdot10^{-7}`$.

*Proof of Theorem 3.* Let $`\psi`$ be normalised. Then $`\binom9k|x_k|^2\le1`$, so $`|x_k|\le1`$ and $`|g_k|=|x_{9-k}|\le1`$.
Every monomial has absolute value at most 1, so $`|E|\le e`$, where $`e`$ is the sum of the absolute values of the coefficients of $`E`$.
Claim 4 computes $`e\lt 10^{-29}`$ exactly as a rational number and checks $`e\lt \epsilon`$. With $`N^2=1`$, Lemma 2 and Lemma 4,

```math
\mathrm{Tr}\,\rho_3^2-\lambda'\ \ge\ \epsilon-e\ \gt 0 .
```

So $`\mathcal A_3\lt \frac43(1-0.251436)=0.998085333\ldots\lt 0.99808534`$.
For the lower end take $`x_0=x_9=1`$, $`x_3=x_6=-0.149536`$ and all other $`x_k=0`$. Claim 4 computes $`\mathcal A_3`$ of this state as a rational number, which exceeds $`0.99808495`$. $`\square`$

This state is not of order 2. It lies in the same family as $`\Psi_-`$, with a slightly different ratio of the two amplitudes.

## 7. Consequences for the published statements

- The conjecture of Björk, Grassl, de la Hoz, Leuchs and Sánchez-Soto (2015), and the unproved assertion in arXiv:1909.08355, that no order-3 state exists are correct.
- The entry "order 3" for spin 9/2 in Table 4 of arXiv:2106.11680 is wrong. The state listed there is $`\Psi_-`$. It has order 2, and it is an order-2 state with the largest $`\mathcal A_3`$. Whether it is the only one up to rotations is open (Section 8).
- arXiv:1909.08355, Eq. (65), gives a family with $`\mathcal A_3=2347/2352=0.99787414\ldots`$ as the order-2 states with the largest $`\mathcal A_3`$. This is not the maximum. $`\Psi_-`$ has a larger value (Claim 5).
For Eq. (65) the levels differ by 4. The forms $`R_{ab}`$, $`T_1`$ and $`T_2`$ contain only products $`\overline{x_i}x_j`$ with $`|i-j|\le3`$. So they depend only on the weights $`13/64`$, $`15/32`$, $`21/64`$ and not on the phase, and $`R`$ is diagonal. Claim 5 checks $`T_1=T_2=0`$ and the value of $`\mathcal A_3`$ for the whole family.

## 8. What stays open

- Whether $`\Psi_-`$ is the only maximiser in Theorem 2 up to rotations.
- The exact maximum over all states in Theorem 3. The numerical maximum is $`0.998084955768`$.
- A proof of Theorem 1 that needs no computer algebra.
