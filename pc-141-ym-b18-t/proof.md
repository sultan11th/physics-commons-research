# An explicit string tension for three-dimensional U(1) lattice gauge theory at every coupling

## 0. Setting and results

**Model.** A free box $`B`$ is a product of three intervals with integer ends in $`\mathbb Z^3`$ (a side may have length 0). Each link $`l`$ carries an angle $`\theta_l`$. The weight is $`\prod_p \exp(b\cos\theta_p)`$ with $`b\gt 0`$, each plaquette counted once, times the uniform measure of the angles. $`C`$ is the boundary of a rectangle with integer sides $`R,T\ge1`$ in a coordinate plane, inside $`B`$. We write $`W=\langle\cos\theta_C\rangle_{B,b}`$. $`I_n=I_{|n|}(b)`$ is the modified Bessel function. $`v(0)`$ is the value at the origin of the Green function of $`-\Delta=6-(\text{sum over the 6 neighbours})`$ on $`\mathbb Z^3`$. It is half of the third Watson integral, $`v(0)=\frac{\sqrt6}{192\pi^3}\Gamma(\frac1{24})\Gamma(\frac5{24})\Gamma(\frac7{24})\Gamma(\frac{11}{24})=0.2527310\ldots`$. Only the upper bound $`v(0)\le0.252732`$ is used, and `verify.py` proves it from the heat kernel.

**Theorem 1.** For every $`b\gt 0`$, every free box and all $`R,T\ge1`$,

```math
0\le W\le \exp(-\sigma_1(b)RT),\qquad \sigma_1(b)=\operatorname{artanh}\Big(\frac{e^{-2b}}{1+b}\Big)e^{-\pi^2v(0)S(b)}\ \ge\ \frac{0.73}{1+b}\,e^{-(2+\pi^2v(0))b},
```

where $`S(b)=\sup_\theta\{-\partial_\theta^2\log(e^{b\cos\theta}-t e^{-b\cos\theta})\}`$, $`t=\tanh(\frac12\operatorname{artanh}\frac{e^{-2b}}{1+b})`$. Here $`2+\pi^2v(0)\lt 4.4944`$.

**Theorem 2 (better exponent).** For every $`b\gt 0`$, every free box and all $`R,T\ge1`$,

```math
W\le\exp(-\sigma_2(b)RT),\qquad \sigma_2(b)=0.003\,(1+b)^{-3/2}\,e^{-\lambda b},\qquad \lambda=1-\frac{\pi^2}{12}+\pi^2v(0)\lt 2.6720 .
```

A formula with free parameters that is better at finite $`b`$ is (5.3).

**Corollary 3.** Let $`G`$ be a closed subgroup of $`U(n)`$ that contains all scalars $`e^{i\alpha}`$, with weight $`\exp(\beta'\sum_p\mathrm{Re\,Tr}\,U_p)`$. Then $`|\langle\frac1n\mathrm{Tr}\,U_C\rangle|\le\exp(-\max(\sigma_1,\sigma_2)(n\beta')\,RT)`$ in every free box.

**Theorem 4 (other direction).** Let $`W_\infty(r,r)`$ be the limit of the loop over growing free boxes (it exists by Lemma 9) and $`\sigma(b)=\limsup_{r\to\infty}-r^{-2}\log W_\infty(r,r)`$. Then

```math
0.3215\le\liminf_{b\to\infty}\frac{-\log\sigma(b)}{b}\le\limsup_{b\to\infty}\frac{-\log\sigma(b)}{b}\le\lambda\lt 2.6720 .
```

There is no perimeter factor and no least size in Theorems 1 and 2. In the notation of the question $`c=0`$ and $`R_1(b)=1`$. Theorems 1 and 2 hold with the same proof for the boundary of any finite set $`Q`$ of plaquettes in one coordinate plane, with $`RT`$ replaced by $`|Q|`$, and for $`\langle\cos k\theta_C\rangle`$ with odd $`k`$ (put $`J=k`$ on $`Q`$ below).

## 1. Heights

The Fourier series $`e^{b\cos\theta}=\sum_nI_ne^{in\theta}`$ and the integration over the links give

```math
W=Z_C/Z_0,\qquad Z_0=\sum_h\prod_eI_{(dh)_e},\qquad Z_C=\sum_h\prod_eI_{(dh)_e+J_e}.
```

The sum is over $`h:\{\text{unit cubes of }B\}\to\mathbb Z`$, with $`h=0`$ outside $`B`$. Proof: integration over the links leaves the integer 2-chains $`n`$ on plaquettes with $`\partial n=0`$ (for $`Z_0`$) or $`\partial n=C`$ (for $`Z_C`$, after a choice of orientation, which does not matter since $`W`$ is even). A box has no second homology, so a 2-cycle is the boundary of a 3-chain $`h`$, and $`h`$ is unique because a 3-cycle in a box is 0. A plaquette $`p`$ is a dual bond $`e=(x,y)`$ between two cubes, or between a cube and the outside, or it has both ends outside (if $`B`$ is flat there). $`(dh)_e=h_y-h_x`$. $`J`$ is 1 on the plaquettes $`Q`$ of the rectangle, oriented along the third axis, which we call up, and 0 elsewhere. All sums converge absolutely, also with polynomial factors, since $`0\lt I_n\le(b/2)^{|n|}e^{b^2/4}/|n|!`$.

More general bond weights $`w(n)\gt 0`$, even in $`n`$ and with $`w(n)\le \mathrm{const}\cdot I_n`$, will be used. $`\langle\cdot\rangle_0`$ and $`\langle\cdot\rangle_C`$ are the averages without and with $`J`$. In the second case $`n_e=(dh)_e+J_e`$.

## 2. Two copies

**The bond kernel.** For integers $`A,D`$ of equal parity put $`M(A,D)=I_{(A-D)/2}I_{(A+D)/2}`$. With $`a=p-q`$, $`a'=p+q`$ and $`\cos a+\cos a'=2\cos p\cos q`$, averaging over the torus gives

```math
M(A,D)=\sum_{k\ge0}a_kc_k(A)c_k(D),\quad a_k=\frac{(2b)^k}{k!},\quad c_k(A)=\frac1{2\pi}\int_0^{2\pi}\cos^kp\,\cos(Ap)\,dp. \tag{2.1}
```

(The map $`(p,q)\mapsto(a,a')`$ of the torus onto itself preserves the uniform measure. The integrand $`e^{2b\cos p\cos q}\cos(Ap+Dq)`$ is a function of $`(a,a')`$ because $`A\equiv D`$. The terms with $`\sin`$ vanish by symmetry.) So $`M`$ is a positive kernel on even integers and on odd integers.

The weight may differ from bond to bond. We call a bond weight $`w`$ *admissible* if $`M_w(A,D)=w(\frac{A-D}2)w(\frac{A+D}2)`$ is a positive kernel on the even integers and on the odd integers, that is $`\sum F(A)F(D)M_w(A,D)\ge0`$ for finitely supported real $`F`$ on one parity class.

**The form.** Let $`h`$ be a configuration without $`J`$ and $`h'`$ one with $`J`$. Put $`n=dh`$, $`n'=dh'+J`$, $`u=h+h'`$, $`v=h'-h`$. Then

```math
A:=n+n'=du+J,\qquad D:=n'-n=dv+J .
```

The sheet enters $`A`$ and $`D`$ in the same way. The map $`(h,h')\mapsto(u,v)`$ is a bijection onto the pairs with $`u_x\equiv v_x`$ mod 2 for each cube. For real functions $`F,G`$ of polynomial growth put

```math
\mathcal B(F,G)=\frac1{Z_0Z_C}\sum_{(u,v)}F(u)G(v)\prod_ew(n_e)w(n'_e)=\langle F(h+h')\,G(h'-h)\rangle ,
```

the average over independent copies, $`h`$ without and $`h'`$ with the sheet.

**Lemma 1.** If the bond weights are admissible, $`\mathcal B`$ is a symmetric positive semidefinite form. Hence $`|\mathcal B(F,G)|\le\|F\|\,\|G\|`$ with $`\|F\|^2=\mathcal B(F,F)`$. The same holds with $`J=0`$ in both copies.

*Proof.* Fix the parity class $`\epsilon\in\{0,1\}^{\text{cubes}}`$ of $`u`$ and $`v`$. On this class $`A_e(u)\equiv A_e(v)`$ mod 2, and the weight is $`\prod_eM_w(A_e(u),A_e(v))`$, because $`D_e=A_e(v)`$ as a function of $`v`$. Each factor is the pull-back of a positive kernel, so it is a positive kernel in $`(u,v)`$. A product of positive kernels is positive (Schur). So the sum over $`u,v`$ in the class with $`F`$ cut off to a finite set is nonnegative. Let the cut-off go to infinity (absolute convergence) and add the classes. Symmetry holds because $`M_w(A,D)=M_w(D,A)`$. $`\square`$

**Characters.** For a real vector $`\xi`$ on bonds put $`X_\xi=\sum_e\xi_en_e`$ and $`s_\xi(u)=\sin(\frac12\sum_e\xi_eA_e)`$. Put $`N(\xi)=\langle\cos X_\xi\rangle_0-\langle\cos X_\xi\rangle_C`$.

**Lemma 2.** Let the weights be admissible. For all real $`\xi,\eta`$:

(a) $`N(\xi)=2\|s_\xi\|^2\ge0`$, and $`\langle n_e^2\rangle_C-\langle n_e^2\rangle_0=\|A_e\|^2\ge0`$.

(b) $`\langle\cos X_\xi\cos X_\eta\rangle_0\ge\langle\cos X_\xi\rangle_0\langle\cos X_\eta\rangle_0`$.

(c) $`\big|\langle\cos X_\xi\rangle_C\langle\cos X_\eta\rangle_0-\langle\cos X_\xi\rangle_0\langle\cos X_\eta\rangle_C\big|\le\sqrt{N(\xi+\eta)\,N(\xi-\eta)}`$.

*Proof.* Write $`X,Y`$ for the characters of $`\xi,\eta`$ in the first copy and $`X',Y'`$ in the second one. $`X+X'=\sum\xi_eA_e`$ and $`X'-X=\sum\xi_eD_e`$.
(a) $`\cos X-\cos X'=2\sin\frac{X+X'}2\sin\frac{X'-X}2=2s_\xi(u)s_\xi(v)`$. Also $`n'^2-n^2=AD`$.
(b) Take $`J=0`$ in both copies. The difference of the two sides is $`\frac12\langle(\cos X-\cos X')(\cos Y-\cos Y')\rangle=2\mathcal B(s_\xi s_\eta,s_\xi s_\eta)\ge0`$. (For integer charges, inequalities of this type are Ginibre inequalities. van Engelenburg and Lis (arXiv:2303.08596) obtain Ginibre inequalities for height functions through duality, see Lemma 5.2 and Appendix B there. The proof here is self-contained.)
(c) $`\cos X\cos Y'-\cos X'\cos Y=\frac12[\cos(X+Y')-\cos(X'+Y)]+\frac12[\cos(X-Y')-\cos(X'-Y)]`$. The first bracket is $`2\sin(\frac12\sum(\xi+\eta)A)\sin(\frac12\sum(\xi-\eta)D)`$ and the second one is $`2\sin(\frac12\sum(\xi-\eta)A)\sin(\frac12\sum(\xi+\eta)D)`$. The average is $`2\mathcal B(s_{\xi+\eta},s_{\xi-\eta})`$ by symmetry. Now use Lemma 1 and (a). $`\square`$

For one bond $`e`$ and an angle $`\alpha`$ write $`N_e(\alpha)=\langle\cos\alpha n_e\rangle_0-\langle\cos\alpha n_e\rangle_C`$.

## 3. The chain of half charges along a column

Fix a column of cubes through a plaquette of $`Q`$: $`x_0`$ (outside, below), $`x_1,\dots,x_m`$ (cubes), $`x_{m+1}`$ (outside, above), with vertical bonds $`e_j=(x_j,x_{j+1})`$, $`j=0,\dots,m`$. ($`m=0`$ is possible.) Let $`M\ge1`$ be an integer. For $`0\le k\le M`$ put

```math
X_{j,k}=\pi\sum_{i\lt j}n_{e_i}+\pi\tfrac kM\,n_{e_j},\qquad m_{j,k}=\langle\cos X_{j,k}\rangle_0,\qquad r_{j,k}=\langle\cos X_{j,k}\rangle_C/m_{j,k}.
```

We assume $`m_{j,k}\gt 0`$, which is shown in Sections 4 and 5. Then $`X_{j,M}=X_{j+1,0}`$. At the start $`X_{0,0}=0`$ and $`r=1`$. At the end $`X_{m,M}=\pi\sum_in_{e_i}`$, which is 0 without the sheet and $`\pi`$ (or $`\pi k`$ with odd $`k`$) with it, because the heights vanish outside. So $`r=-1`$ there.

Two neighbours in the chain have the sum $`X_{j,k-1}+X_{j,k}=2\pi(\text{integer})+2\pi\bar s_kn_{e_j}`$, $`\bar s_k=(k-\frac12)/M`$, and the difference $`\pi n_{e_j}/M`$. So Lemma 2(c), divided by $`m_{j,k-1}m_{j,k}`$, gives

```math
|r_{j,k}-r_{j,k-1}|\le\frac{\sqrt{N_{e_j}(2\pi\bar s_k)\,N_{e_j}(\pi/M)}}{m_{j,k-1}\,m_{j,k}},\qquad\text{and}\qquad 2\le\sum_{j,k}|r_{j,k}-r_{j,k-1}| . \tag{3.1}
```

## 4. Proof of Theorem 1

**Lemma 3 (range of negative parity coupling).** Let $`\tanh2K_0=e^{-2b}/(1+b)`$, $`K_0\gt 0`$. Then $`w_K(n)=I_ne^{K(-1)^n}`$ is admissible for $`-K_0\le K\le0`$.

*Proof.* If $`A,D`$ are odd, $`n=\frac{A-D}2`$ and $`n'=\frac{A+D}2`$ have different parity and the extra factor is 1. If $`A,D`$ are even, $`(-1)^n=(-1)^{n'}=X_AX_D`$ with $`X_A=(-1)^{A/2}`$, and the factor is $`\cosh2K+X_AX_D\sinh2K`$. So we need $`M-\tau XMX\ge0`$ on even integers for $`\tau=\tanh2|K|\le\tanh2K_0`$. Only even $`k`$ count in (2.1). Write $`k=2i`$, $`\alpha_i=(2b)^{2i}/(2i)!`$. For finitely supported $`F`$ on even integers let $`f_i=\sum_AF(A)c_{2i}(A)`$. The shift $`p\to p+\pi/2`$ gives $`(-1)^{A/2}c_{2i}(A)=\frac1{2\pi}\int\sin^{2i}p\,\cos(Ap)\,dp`$. Expand $`\sin^{2i}p=(1-\cos^2p)^i`$. So $`F`$ replaced by $`XF`$ gives $`f_k\to\sum_i(-1)^i\binom kif_i`$, and with $`g_i=\sqrt{\alpha_i}f_i`$

```math
\sum XFMXF=\sum_{i,j}\mathcal N_{ij}g_ig_j,\qquad \mathcal N_{ij}=(-1)^{i+j}\frac{\sum_k\alpha_k\binom ki\binom kj}{\sqrt{\alpha_i\alpha_j}},\qquad \sum FMF=\sum_ig_i^2 .
```

Here $`g\in\ell^2`$ since $`f_i`$ is bounded, and the sums may be rearranged since $`\sum_k\alpha_k4^k\lt \infty`$. The Schur test with $`\omega_j=\sqrt{\alpha_j}\,j!\,b^{-j}`$ bounds the norm of $`\mathcal N`$ on $`\ell^2`$: a symmetric matrix with $`\sum_j|\mathcal N_{ij}|\omega_j\le\Lambda\omega_i`$, $`\omega\gt 0`$, has norm at most $`\Lambda`$ (this holds for finite sections and passes to the limit). First $`\sum_{j\le k}\binom kjj!\,b^{-j}=k!\,b^{-k}\sum_{m\le k}b^m/m!\le k!\,b^{-k}e^b`$. Then

```math
\frac{\sum_j|\mathcal N_{ij}|\omega_j}{\omega_i}\le e^b\sum_{m\ge0}\frac{\alpha_{i+m}\binom{i+m}i(i+m)!\,b^{-m}}{\alpha_i\,i!}=e^b\sum_{m\ge0}\prod_{l=1}^m\frac{2b(i+l)}{l(2i+2l-1)} .
```

Each factor decreases in $`i`$. At $`i=0`$ the sum is $`\sum_m(2b)^m/(2m-1)!!=1+\sqrt{\pi b}\,e^b\operatorname{erf}\sqrt b`$. So $`\|\mathcal N\|\le e^b(1+\sqrt{\pi b}e^b\operatorname{erf}\sqrt b)`$. This is at most $`(1+b)e^{2b}`$: the function $`f(b)=1+b-e^{-b}-\sqrt{\pi b}\operatorname{erf}\sqrt b`$ has $`f(0)=0`$ and $`f'(b)=1-\frac{\sqrt\pi}{2\sqrt b}\operatorname{erf}\sqrt b\ge0`$, since $`\operatorname{erf}z\le2z/\sqrt\pi`$. So $`\tau\|\mathcal N\|\le1`$. $`\square`$

**Lemma 4 (parity mean).** For the weight $`w_{-K_0}`$ and every cube $`x`$, $`\langle(-1)^{h_x}\rangle_0\ge\exp(-\frac12\pi^2v(0)S(b))`$.

*Proof.* This is the case $`s=0`$ of Lemma 7 below with $`f(\theta)=\sum_nw_{-K_0}(n)e^{in\theta}=\cosh K_0\,e^{b\cos\theta}-\sinh K_0\,e^{-b\cos\theta}`$. This $`f`$ is positive, because $`\tanh K_0\lt \tanh2K_0\lt e^{-2b}`$. $`\square`$

*Proof of Theorem 1.* Let $`\Phi(K)=-\log(Z_C/Z_0)`$ for the weight $`w_K`$. At $`K=-K_0`$ the function $`f`$ is positive, so $`Z_C`$, the integral of $`\cos\theta_C\prod f(\theta_p)`$, is at most $`Z_0`$, and $`\Phi(-K_0)\ge0`$. $`Z_C\gt 0`$ since all bond weights are positive. This also gives $`W\ge0`$. Differentiation under the absolutely convergent sums gives $`\Phi'(K)=\sum_eN_e(\pi)`$, and all terms are $`\ge0`$ by Lemma 2(a). Take (3.1) with $`M=1`$. Then $`\bar s_1=\frac12`$ and both $`N`$'s are $`N_e(\pi)`$. The numbers $`m_{j,k}`$ are means $`\langle(-1)^{h_x}\rangle_0`$ or 1. By Lemma 2(b) they do not decrease in $`K`$, because their derivative is $`\sum_e(\langle(-1)^{h_x}\cos\pi n_e\rangle_0-\langle(-1)^{h_x}\rangle_0\langle\cos\pi n_e\rangle_0)`$. So they are at least $`\mu=\exp(-\frac12\pi^2v(0)S(b))`$, and $`2\le\mu^{-2}\sum_jN_{e_j}(\pi)`$ for each of the $`RT`$ columns. Hence $`\Phi'\ge2\mu^2RT`$ on $`[-K_0,0]`$ and $`\Phi(0)\ge2K_0\mu^2RT`$. This is the bound with $`\sigma_1`$.

For the closed form we use $`\operatorname{artanh}x\ge x`$, Lemma 5 and $`e^{-\pi^2v(0)/8}\ge0.73`$. $`\square`$

**Lemma 5.** $`S(b)\le b+\frac18`$ for all $`b\gt 0`$.

*Proof.* Put $`c=\cos\theta`$, $`z=bc+z_0`$, $`e^{-2z_0}=t`$. Differentiation gives, with $`y=te^{-2bc}=e^{-2z}`$,

```math
-\partial_\theta^2\log f=bc\,\coth z+b^2(1-c^2)/\sinh^2z .
```

With $`x=e^{-2b}/(1+b)=\tanh2K_0`$ and $`t=\tanh K_0`$ we have $`\tanh z_0=\frac{1-t}{1+t}=e^{-2K_0}=\sqrt{(1-x)/(1+x)}`$.

*Case $`b\le0.01`$.* $`1/x\ge1+3b`$, so $`\tanh z_0\ge\sqrt{(1-x)/2}\ge\sqrt{1.5b/(1+3b)}\ge1.206\sqrt b`$, and $`z\ge z_0-b\ge1.206\sqrt b-0.1\sqrt b=1.106\sqrt b`$. With $`\coth z\le1+1/z`$ and $`\sinh z\ge z`$ the expression is at most $`b+\sqrt b/1.106+b/1.106^2\le b+0.0905+0.0082`$.

*Case $`b\ge4`$.* $`x\le e^{-8}/5`$ and $`t=x/(1+\sqrt{1-x^2})\le0.5001x`$. If $`c\ge0`$ then $`y\le t\le x`$, so $`\coth z=1+\frac{2y}{1-y}\le1+2.01x`$, and $`1/\sinh^2z=4y/(1-y)^2\le4.01x`$. The excess over $`b`$ is at most $`2.01bx+4.01b^2x\le(2.01+4.01b)e^{-2b}\le0.0061`$. If $`c\lt 0`$ put $`\eta=1+c`$. Then $`y\le0.5001e^{-2b\eta}/(1+b)\le0.1001`$, so $`z\gt 0`$ and the first term is $`\le0`$. With $`1-c^2\le2\eta`$ and $`\eta e^{-2b\eta}\le1/(2eb)`$ the second term is at most $`\frac{4b^2\cdot0.5001\cdot2}{(1+b)(0.8999)^2}\cdot\frac1{2eb}\le0.91\frac b{1+b}\lt b`$.

*Case $`0.01\le b\le4`$.* `verify.py` covers the rectangle $`(b,c)\in[0.01,4]\times[-1,1]`$ by small rectangles and bounds the expression on each by interval arithmetic with outward rounding (Claim 1). $`\square`$

## 5. Proof of Theorem 2

The loss $`e^{-2b}`$ in Theorem 1 comes from moving the half charge from $`x`$ to $`y`$ in one step. Now it moves in $`M`$ small steps, and Cauchy-Schwarz in Lemma 2(c) replaces $`e^{-2b}`$ by its square root.

**Lemma 6 (multiplication by a cosine).** Let $`0\le\beta\le\pi/2`$ and $`C_\beta=e^{2b\sin\beta}\big(1+(1+2\sqrt{2b})\sin\beta\big)`$. For finitely supported real $`F`$ on one parity class,

```math
\sum_{A,D}F(A)\cos(\beta A)\,F(D)\cos(\beta D)\,M(A,D)\le C_\beta\sum_{A,D}F(A)F(D)M(A,D).
```

*Proof.* Let $`\mu_k=\sum_AF(A)c_k(A)`$. The right sum is $`\sum_ka_k\mu_k^2`$. Since $`A`$ is an integer, a shift of $`p`$ gives

```math
\cos(\beta A)c_k(A)=\frac1{2\pi}\int\cos(Ap)\,\tfrac12[\cos^k(p+\beta)+\cos^k(p-\beta)]\,dp .
```

The bracket with the factor $`\frac12`$ is a polynomial in $`\cos p`$, say $`\sum_lT_{kl}\cos^lp`$. So the left sum is $`\sum_ka_k(\sum_lT_{kl}\mu_l)^2`$. It is at most $`\|R\|^2\sum_la_l\mu_l^2`$ with $`R_{kl}=\sqrt{a_k/a_l}\,T_{kl}`$.

Let $`\mathcal F`$ be the Hilbert space of entire functions with $`\|f\|^2=\frac{2b}\pi\int_{\mathbb C}|f(z)|^2e^{-2b|z|^2}d^2z`$. The functions $`\sqrt{a_k}z^k`$ are an orthonormal basis, and $`|f(z)|^2\le e^{2b|z|^2}\|f\|^2`$. Define $`T`$ on polynomials by $`(Tf)(\cos\zeta)=\frac12[f(\cos(\zeta+\beta))+f(\cos(\zeta-\beta))]`$. Then $`T\sqrt{a_k}z^k=\sum_lR_{kl}\sqrt{a_l}z^l`$, so $`\|R\|`$ is the norm of $`T`$, and we show $`\|Tf\|^2\le C_\beta\|f\|^2`$ for polynomials.

Write $`\zeta=p+iy`$. The map $`\zeta\mapsto\cos\zeta`$ is a bijection of $`\{-\pi\lt p\le\pi,\ y\gt 0\}`$ onto $`\mathbb C\setminus[-1,1]`$, with $`|\cos\zeta|^2=\cos^2p+\sinh^2y`$ and $`d^2z=|\sin\zeta|^2dp\,dy`$, $`|\sin\zeta|^2=\sin^2p+\sinh^2y=|1-z^2|`$. Use $`|Tf|^2\le\frac12\sum_\pm|f(\cos(\zeta\pm\beta))|^2`$ and shift $`p`$ by $`\mp\beta`$ in each term. This gives

```math
\|Tf\|^2\le\frac{2b}\pi\int|f(\cos\zeta)|^2\,\tfrac12\sum_\pm e^{-2b(\cos^2(p\mp\beta)+\sinh^2y)}\big(\sin^2(p\mp\beta)+\sinh^2y\big)dp\,dy .
```

Now $`\cos^2(p\mp\beta)-\cos^2p=\sin^2p-\sin^2(p\mp\beta)=\pm\sin(2p\mp\beta)\sin\beta`$ has absolute value at most $`\sin\beta`$. So

```math
\|Tf\|^2\le e^{2b\sin\beta}\Big(\|f\|^2+\sin\beta\cdot\frac{2b}\pi\int_{\mathbb C}|f(z)|^2e^{-2b|z|^2}\frac{d^2z}{|1-z^2|}\Big).
```

Let $`0\lt r\lt 1`$. Where $`|1-z^2|\ge r`$ the last integral with its prefactor is at most $`\|f\|^2/r`$. Where $`|1-z^2|\lt r`$ use $`|f|^2e^{-2b|z|^2}\le\|f\|^2`$ and the variable $`w=1-z^2`$, $`d^2w=4|z|^2d^2z`$, $`|z|^2\ge1-r`$, with two preimages: $`\int_{|1-z^2|\lt r}\frac{d^2z}{|1-z^2|}\le\frac2{4(1-r)}\int_{|w|\lt r}\frac{d^2w}{|w|}=\frac{\pi r}{1-r}`$. With $`r=1/(1+\sqrt{2b})`$ the sum of the two parts is $`\frac1r+\frac{2br}{1-r}=1+2\sqrt{2b}`$ times $`\|f\|^2`$. $`\square`$

**Perturbed weights.** Let $`M\ge1`$, $`\gamma\gt 0`$, $`\kappa_1,\dots,\kappa_M\gt 0`$ and

```math
V(n)=\gamma\cos\frac{\pi n}M+\sum_{k=1}^M\kappa_k\cos(2\pi\bar s_kn),\qquad w_\lambda(n)=I_ne^{-(1-\lambda)V(n)},\quad0\le\lambda\le1 .
```

Write $`\varsigma=\sin\frac\pi{2M}`$, $`\varsigma_k=\sin\pi\bar s_k`$. Put

```math
\vartheta=2\gamma C(\varsigma)+2\sum_k\kappa_kC(\varsigma_k),\quad C(q)=e^{2bq}(1+(1+2\sqrt{2b})q),\qquad \tau_i=\gamma(2b\varsigma)^ie^{2b\varsigma}+\sum_k\kappa_k(2b\varsigma_k)^ie^{2b\varsigma_k}.
```

Assume $`\sinh\vartheta\le1`$. Note $`\tau_0\le\vartheta/2`$.

*(i) $`w_\lambda`$ is admissible.* With $`n,n'=\frac{A\mp D}2`$ we have $`\cos\alpha n+\cos\alpha n'=2\cos\frac{\alpha A}2\cos\frac{\alpha D}2`$. So $`M_{w_\lambda}=M\,e^{-(1-\lambda)G}`$ with $`G=2\sum_\alpha c_\alpha\cos\frac{\alpha A}2\cos\frac{\alpha D}2`$, where $`\alpha`$ runs over the angles of $`V`$ and $`c_\alpha`$ are its coefficients. If $`\alpha=2\pi\bar s_k\gt \pi`$ replace it by $`2\pi-\alpha`$, which does not change $`\cos\alpha n`$. Then Lemma 6 with $`\beta=\alpha/2`$ applies, and $`0\le MG^k\le\vartheta^kM`$ in the order of positive kernels, by induction. Hence $`Me^{-(1-\lambda)G}\ge M-\sum_{k\text{ odd}}\frac{\vartheta^k}{k!}M=(1-\sinh\vartheta)M\ge0`$.

*(ii) The dual weight at $`\lambda=0`$.* Let $`f_0(\theta)=\sum_nI_ne^{-V(n)}e^{in\theta}`$. Let $`\nu`$ be the measure on angles with $`V(n)=\int\nu(d\omega)e^{i\omega n}`$, that is mass $`c_\alpha/2`$ at $`\pm\alpha`$. Then $`f_0=e^{b\cos\theta}H(\theta)`$,

```math
H(\theta)=\sum_{j\ge0}\frac{(-1)^j}{j!}\int\nu(d\omega_1)\cdots\nu(d\omega_j)\,e^{\psi},\qquad\psi=b\cos(\theta+\omega_1+\dots+\omega_j)-b\cos\theta .
```

By $`|\cos(\theta'+\omega)-\cos\theta'|\le2|\sin\frac\omega2|`$ and the same bound for the sine, $`|\psi|`$ and $`|\psi'|`$ are at most $`Y=\sum_i2b|\sin\frac{\omega_i}2|`$, and $`\psi''=-\psi`$. So the $`j`$-th term is at most $`\tau_0^j/j!`$ in absolute value, and it has the sign $`(-1)^j`$. This gives $`H\ge1-\sinh\tau_0\gt 0`$, since $`\sinh\tau_0\lt \sinh\vartheta\le1`$. Also $`|H'|\le\sum_j\frac1{j!}\int Ye^Y=\tau_1e^{\tau_0}`$ and $`|H''|\le\sum_j\frac1{j!}\int(Y+Y^2)e^Y=(\tau_1+\tau_2+\tau_1^2)e^{\tau_0}`$. Therefore

```math
-(\log f_0)''\le S_0:=b+\delta,\qquad\delta=\Big(\frac{\tau_1e^{\tau_0}}{1-\sinh\tau_0}\Big)^2+\frac{(\tau_1+\tau_2+\tau_1^2)e^{\tau_0}}{1-\sinh\tau_0}. \tag{5.1}
```

**Lemma 7 (fractional half charges).** Let $`w\gt 0`$ be even with $`w(n)\le\mathrm{const}\,I_n`$, let $`f(\theta)=\sum_nw(n)e^{in\theta}`$ be positive and $`-(\log f)''\le S`$. For a bond $`e=(x,y)`$ and $`0\le s\le1`$ let $`X_s=\pi[(1-s)h_x+sh_y]`$, with $`h=0`$ outside. Then

```math
\langle\cos X_s\rangle_0\ge\exp\Big(-\frac{\pi^2S}2\Big(v(0)-\frac{s(1-s)}3\Big)\Big).
```

The ingredients are known. van Engelenburg and Lis (arXiv:2303.08596), Corollary 3.1, bound the variance of linear functions of such heights by the Green function through the same duality. Lemma 7 is the corresponding bound for the characteristic function, with a proof by Jensen's inequality.

*Proof.* Let $`\rho=\pi[(1-s)\delta_x+s\delta_y]`$ on $`\mathbb Z^3`$ (if an end lies outside, take the lattice site there). Let $`\Lambda`$ be the set of cubes of $`B`$, $`-\Delta_\Lambda`$ the operator $`6-(\text{neighbours in }\Lambda)`$, $`G_\Lambda`$ its inverse, $`\psi=G_\Lambda\rho`$ on $`\Lambda`$ and $`\psi=0`$ outside, $`\mathsf B=d\psi`$. Every cube has six faces in $`B`$, so $`\sum_e\mathsf B_e(dh)_e=\sum_{\Lambda}\rho_zh_z=X_s`$ for every $`h`$. Hence $`\sum_h\prod_ew((dh)_e)e^{iX_s}=\int\prod_pf(\theta_p+\mathsf B_p)`$, and

```math
\langle\cos X_s\rangle_0=\mathbb E\exp\sum_p[\log f(\theta_p+\mathsf B_p)-\log f(\theta_p)],
```

where $`\mathbb E`$ is the average with the positive weight $`\prod f(\theta_p)`$. Use Jensen's inequality and the symmetry $`\theta\to-\theta`$. The exponent becomes the average of $`\sum_p\{\frac12[\log f(\theta_p+\mathsf B_p)+\log f(\theta_p-\mathsf B_p)]-\log f(\theta_p)\}\ge-\frac S2\sum_p\mathsf B_p^2`$. Finally $`\sum\mathsf B^2=\langle\rho,G_\Lambda\rho\rangle\le\langle\rho,G\rho\rangle`$, where $`G`$ is the Green function on $`\mathbb Z^3`$. (Both are the supremum of $`2\langle\rho,g\rangle-\sum(dg)^2`$, over $`g`$ supported in $`\Lambda`$ or over all finitely supported $`g`$.) With $`G(x,y)=v(0)-\frac16`$ for neighbours, $`\langle\rho,G\rho\rangle=\pi^2[(1-s)^2v(0)+s^2v(0)+2s(1-s)(v(0)-\frac16)]=\pi^2[v(0)-\frac{s(1-s)}3]`$. $`\square`$

*(iii) The differential inequality.* Let $`\Phi(\lambda)=-\log(Z_C/Z_0)`$ for $`w_\lambda`$. $`f_0\gt 0`$ gives $`\Phi(0)\ge0`$. As in Section 4,

```math
\Phi'(\lambda)=\sum_e\Big[\gamma N_e(\tfrac\pi M)+\sum_k\kappa_kN_e(2\pi\bar s_k)\Big],
```

with all terms $`\ge0`$. The numbers $`m_{j,k}`$ do not decrease in $`\lambda`$ by Lemma 2(b). At $`\lambda=0`$ Lemma 7 with $`S=S_0`$ gives $`m_{j,k}\ge\underline m_k:=\exp(-\frac{\pi^2S_0}2(v(0)-\frac{s_k(1-s_k)}3))`$, $`s_k=k/M`$. (If both ends of the bond are outside, $`m_{j,k}=1`$.) For one column put $`a=\sum_{j,k}\kappa_kN_{e_j}(2\pi\bar s_k)`$ and $`d=\gamma\sum_jN_{e_j}(\pi/M)`$. By (3.1) and the Cauchy-Schwarz inequality

```math
4\le a\cdot\sum_{j,k}\frac{N_{e_j}(\pi/M)}{\kappa_k\underline m_{k-1}^2\underline m_k^2}=\frac{ad\,I}\gamma,\qquad I=\sum_{k=1}^M\frac1{\kappa_k\underline m_{k-1}^2\underline m_k^2}. \tag{5.2}
```

So $`a+d\ge2\sqrt{ad}\ge4\sqrt{\gamma/I}`$ for each of the $`RT`$ columns and each $`\lambda`$, and

```math
W\le\exp\big(-4\sqrt{\gamma/I}\,RT\big)\qquad\text{whenever }\sinh\vartheta\le1. \tag{5.3}
```

*(iv) The choice of the parameters.* Let $`M=\lceil\pi b\rceil`$, $`\gamma=0.02`$, $`K=0.09/(1+2b)^2`$, and

```math
\kappa_k=K\,\frac{E_k}{\sum_iE_i}\,e^{-2b\varsigma_k},\qquad E_k=\exp\Big(b\big[\sin\pi\bar s_k-\tfrac{\pi^2}3\bar s_k(1-\bar s_k)\big]\Big).
```

Since $`M\ge\pi b`$ and $`M\ge1`$ we have $`2b\varsigma\le1`$ and $`\varsigma\le1`$, so $`(1+2\sqrt{2b})\varsigma\le3`$ (if $`2b\le1`$ use $`\varsigma\le1`$, if $`2b\ge1`$ use $`\varsigma\le1/(2b)`$). So $`C(\varsigma)\le4e`$. For the other terms $`\sum\kappa_kC(\varsigma_k)\le K(2+2\sqrt{2b})`$ and $`\frac{1+\sqrt x}{(1+x)^2}\le1.2`$ for $`x=2b\ge0`$. (Indeed $`1.2(1+x)^2\ge1.2+2.4x\ge1+\sqrt x`$, since $`2.4q^2-q+0.2`$ has discriminant $`-0.92`$.) So $`\vartheta\le0.16e+0.432\lt 0.868`$ and $`\sinh\vartheta\lt 1`$. Next, with $`x/(1+x)^2\le\frac14`$ and $`x^2/(1+x)^2\le1`$,

```math
\tau_0\le0.02e+0.09,\qquad\tau_1\le0.02e+0.0225,\qquad\tau_2\le0.02e+0.09,
```

and (5.1) gives $`\delta\le0.32`$. We may use $`S_0=b+0.32`$ in Lemma 7. In (5.2), $`s_{k-1}(1-s_{k-1})+s_k(1-s_k)=2\bar s_k(1-\bar s_k)-\frac1{2M^2}`$, so

```math
\frac1{\underline m_{k-1}\underline m_k}=\exp\Big(\pi^2S_0\Big[v(0)-\frac{\bar s_k(1-\bar s_k)}3+\frac1{12M^2}\Big]\Big).
```

Replace $`S_0`$ by $`b`$ in the negative term. Then

```math
I\le\frac1K\Big(\sum_kE_k\Big)^2\exp\Big(2\pi^2S_0\Big[v(0)+\frac1{12M^2}\Big]\Big).
```

*The sum of the $`E_k`$.* With $`x_k=\bar s_k-\frac12`$ the bracket in $`E_k`$ is $`1-\frac{\pi^2}{12}-[(1-\cos\pi x_k)-\frac{\pi^2}3x_k^2]`$. For $`|x|\le\frac12`$ the function $`(1-\cos\pi x)/x^2`$ decreases in $`|x|`$ and equals 4 at the end, so the last bracket is at least $`(4-\frac{\pi^2}3)x_k^2\ge0.71x_k^2`$. The $`x_k`$ have spacing $`1/M`$. So

```math
\sum_kE_k\le e^{b(1-\pi^2/12)}\min\Big(M,\ 1+M\sqrt{\tfrac{\pi}{0.71b}}\Big)\le7\sqrt{1+b}\,e^{b(1-\pi^2/12)}.
```

The last step: for $`b\le4`$, $`M\lt 1+\pi b\le7\sqrt{1+b}`$, because $`(1+\pi b)^2-49(1+b)`$ is convex in $`b`$ and negative at 0 and 4. For $`b\ge4`$, $`1+(1+\pi b)\frac{2.1036}{\sqrt b}\le1+1.0518+6.6087\sqrt b`$, and $`7\sqrt{1+b}-6.6087\sqrt b\ge\sqrt{49-6.6087^2}\gt 2.30`$.

*The constant.* $`M\ge\max(1,\pi b)`$ gives $`S_0/M^2\le\frac1\pi+0.32`$. So with $`\sqrt K=0.3/(1+2b)\ge0.15/(1+b)`$,

```math
4\sqrt{\gamma/I}\ \ge\ \frac{4\sqrt{0.02}\cdot0.15}{7(1+b)^{3/2}}\exp\Big(-0.32\,\pi^2v(0)-\frac{\pi^2}{12}\Big(\frac1\pi+0.32\Big)\Big)e^{-\lambda b}\ \ge\ \frac{0.003}{(1+b)^{3/2}}e^{-\lambda b}. \qquad\square
```

## 6. Corollary 3

The comparison of groups that contain the scalars with $`U(1)`$ is due to Fröhlich (1979). We know it from Tomar (arXiv:2611.38488), who proves it as Proposition 9.1 and derives an area law for these groups in Corollary 1.3. There the $`U(1)`$ coupling is $`2n\beta'`$ and the unnormalised trace has the prefactor $`2n`$. New here is only the explicit rate, at coupling $`n\beta'`$ and without a prefactor.

**Lemma 8 (Ginibre's inequality with phases).** On a finite set of links and plaquettes let $`0\le J_p\le b_p`$ and $`\delta_p,c\in\mathbb R`$. Then for every integer 1-chain $`C`$, $`\langle\cos(\theta_C+c)\rangle_{J,\delta}\le\langle\cos\theta_C\rangle_{b,0}`$, where the weights are $`\exp\sum_pJ_p\cos(\theta_p+\delta_p)`$ and $`\exp\sum_pb_p\cos\theta_p`$.

*Proof.* Take $`\theta`$ with the second weight and an independent $`\theta'`$ with the first one. Then $`b_p\cos\theta_p+J_p\cos(\theta'_p+\delta_p)=\frac{b_p+J_p}2(\cos\theta_p+\cos(\theta'_p+\delta_p))+\frac{b_p-J_p}2(\cos\theta_p-\cos(\theta'_p+\delta_p))`$. Put $`\theta=x-y`$, $`\theta'=x+y`$ on each link with $`x,y`$ independent and uniform (this map of the torus preserves the measure). Then $`\cos\theta_p+\cos(\theta'_p+\delta_p)=2\cos(x_p+\frac{\delta_p}2)\cos(y_p+\frac{\delta_p}2)`$ and $`\cos\theta_p-\cos(\theta'_p+\delta_p)=2\sin(x_p+\frac{\delta_p}2)\sin(y_p+\frac{\delta_p}2)`$, and the same for $`C`$ and $`c`$. Expand the exponential. Each term of the average of $`(\cos\theta_C-\cos(\theta'_C+c))\exp(\dots)`$ is a nonnegative constant times $`\int g(x)g(y)=(\int g)^2\ge0`$. $`\square`$

*Proof of Corollary 3.* Write $`U_l=e^{i\alpha_l}V_l`$ with $`\alpha_l`$ uniform and $`V_l`$ Haar distributed in $`G`$, independent. This has the Haar law. Given $`V`$, the weight is $`\exp\sum_p\beta'|\mathrm{Tr}V_p|\cos(\alpha_p+\delta_p)`$ with $`|\mathrm{Tr}V_p|\le n`$, and $`\mathrm{Tr}U_C=e^{i\alpha_C}\mathrm{Tr}V_C`$. By Lemma 8 with $`b=n\beta'`$ and all $`c`$, $`|\langle e^{i\alpha_C}\rangle_V|\le\langle\cos\alpha_C\rangle_{n\beta'}`$. Since $`|\frac1n\mathrm{Tr}V_C|\le1`$, the claim follows from Theorems 1 and 2. $`\square`$

**Remark (all ranks, conditional).** Take $`U(N)`$ with weight $`\exp(2\beta\sum_p\mathrm{Re\,Tr}\,U_p)`$ at fixed $`\beta`$. For $`N\lt 32\beta`$ and for $`N=1`$ Corollary 3 applies at $`b=2\beta N\le b_*:=\max(2\beta,64\beta^2)`$, and $`\sigma_2`$ is decreasing. For $`N\ge\max(2,32\beta)`$ public issue #15428 states the bound $`2^{-RT}`$ in free boxes (its formula in three dimensions at $`2\beta/N\le1/16`$). Together they would give the rate $`\min(\log2,\sigma_2(b_*))\gt 0`$ for all $`N`$ at once. We did not check the proof of #15428, so this is not one of our claims.

**Lemma 9.** $`\langle\cos\theta_C\rangle_{B,b}`$ does not decrease when the box grows. (Lemma 8 with $`J_p=0`$ on the plaquettes outside the smaller box.) So the limit over free boxes exists.

## 7. Theorem 4

The upper bound $`\lambda`$ follows from Theorem 2, which holds in every box and for every $`r`$. For the lower bound fix $`\kappa=0.391`$ and let $`J=\max_\varphi[1-\cos\varphi-\frac\kappa2\varphi^2]`$. The value at $`\varphi=2.146`$ gives $`J\ge0.6434`$. Put $`g=\min(\frac J2,\frac{\pi^2\kappa}{12})\ge0.3215`$.

*Step 1, mixture.* By a theorem of Hartman and Watson (stated as Lemma 2.2 in arXiv:2611.38488) there is a probability measure $`\mu`$ on $`(0,\infty)`$ with $`I_n(b)/I_0(b)=\int e^{-n^2\tau/2}\mu(d\tau)`$. So $`W=\int\prod_p\mu(d\tau_p)Z(\tau)W^V(\tau)/\int\prod_p\mu(d\tau_p)Z(\tau)`$. Here $`Z(\tau)`$ is $`Z_0`$ and $`W^V(\tau)`$ is $`Z_C/Z_0`$ for the Villain weights $`e^{-\tau_pn_p^2/2}`$. These weights are admissible, since $`n^2+n'^2=\frac12(A^2+D^2)`$ makes the kernel a product. By Lemma 2(a), $`\partial_{\tau_p}(-\log W^V)=\frac12\|A_p\|^2\ge0`$, so $`W^V`$ does not increase in any $`\tau_p`$. $`Z(\tau)`$ does not increase in any $`\tau_p`$ either.

*Step 2, all $`\tau_p`$ small.* Let $`a=1/(\kappa b)`$. Under the law with density proportional to $`Z(\tau)`$ relative to $`\prod\mu`$, the conditional law of one $`\tau_p`$ given the others has a non-increasing density relative to $`\mu`$. So $`P(\tau_p\le a\,|\,\text{others})\ge\mu(\tau\le a)`$, and $`P(\text{all }\tau_p\le a)\ge(1-\epsilon_b)^{\#p}`$, $`\epsilon_b=\mu(\tau\gt a)`$. Hence $`W\ge(1-\epsilon_b)^{\#p}\,W^V(a,\dots,a)`$.

*Step 3, the tail.* Poisson summation gives $`e^{b\cos\varphi}=I_0(b)\int\mu(d\tau)\sum_ne^{-n^2\tau/2+in\varphi}`$ with $`\sum_ne^{-n^2\tau/2+in\varphi}=\sqrt{2\pi/\tau}\sum_ke^{-(\varphi+2\pi k)^2/(2\tau)}`$. For $`a\lt \tau\le1`$ the term $`k=0`$ is at least $`\sqrt{2\pi}e^{-\kappa b\varphi^2/2}`$. So $`\mu(a\lt \tau\le1)\le e^{b\cos\varphi+\kappa b\varphi^2/2}/(\sqrt{2\pi}I_0(b))`$ for every $`\varphi`$. For $`\tau\gt 1`$ take $`\varphi=\pi`$. The function $`\sum_n(-1)^ne^{-n^2\tau/2}=\prod_{m\ge1}(1-q^{2m})(1-q^{2m-1})^2`$, $`q=e^{-\tau/2}`$, increases in $`\tau`$ and is at least $`0.036`$ at $`\tau=1`$. So $`\mu(\tau\gt 1)\le e^{-b}/(0.036I_0(b))`$. For $`b\ge1`$, $`\cos\theta\ge1-\theta^2/2`$ on $`|\theta|\le b^{-1/2}`$ gives $`I_0(b)\ge\frac1\pi b^{-1/2}e^{b-1/2}`$. Since $`J\lt 2`$, $`\epsilon_b\le C\sqrt b\,e^{-Jb}`$ with an absolute constant $`C`$.

*Step 4, Villain in a slab.* Let $`l\ge1`$ be an integer and let the box have $`r\times r\times2l`$ cubes with the $`r\times r`$ sheet in the middle. Let $`\beta=1/a=\kappa b`$, so the weights are $`e^{-n^2/(2\beta)}`$. Poisson summation over the heights and completing the square with the minimiser $`\varphi^*`$ of $`E=\min_\varphi\sum_e((d\varphi)_e+J_e)^2`$ over real $`\varphi`$ give

```math
W^V=e^{-E/(2\beta)}\,\frac{\sum_q\cos(2\pi q\cdot\varphi^*)e^{-2\pi^2\beta q\cdot G_\Lambda q}}{\sum_qe^{-2\pi^2\beta q\cdot G_\Lambda q}},
```

with sums over integer charges $`q`$ on the cubes. For the trial field with $`\varphi+1_{\text{above the sheet}}`$ linear in the vertical direction, from 0 below to 1 above the slab, the vertical bonds give $`r^2/(2l+1)`$ and each of the $`8rl`$ lateral boundary bonds gives at most 1. So $`E\le\frac{r^2}{2l+1}+8rl`$. The operator $`-\Delta_\Lambda`$ is at most 12, so $`G_\Lambda-\frac1{12}\ge0`$. Hence $`e^{-2\pi^2\beta q(G_\Lambda-1/12)q}=\mathbb E_\psi e^{iq\cdot\psi}`$ for a centred Gaussian field $`\psi`$. The ratio is $`\mathbb E_\psi\prod_z\Theta(2\pi\varphi^*_z+\psi_z)/\mathbb E_\psi\prod_z\Theta(\psi_z)`$ with $`\Theta(y)=\sum_{m}\hat q^{m^2}\cos(my)`$, $`\hat q=e^{-\pi^2\beta/6}`$. (In the numerator $`\psi\to-\psi`$ and $`q\to-q`$ make the sum real.) By the product formula $`0\lt \Theta(\pi)\le\Theta(y)\le\Theta(0)`$. So the ratio is at least $`(\Theta(\pi)/\Theta(0))^{2lr^2}\ge e^{-10\hat q\,lr^2}`$ for small $`\hat q`$, because $`\Theta(\pi)/\Theta(0)=1-4\hat q+O(\hat q^2)`$.

*Step 5, conclusion.* The box has $`r^2(6l+1)+4rl`$ plaquettes. By Lemma 9, $`W_\infty(r,r)\ge W`$ in this box. Divide $`-\log W`$ by $`r^2`$ and let $`r\to\infty`$ with $`l`$ fixed. For large $`b`$

```math
\sigma(b)\le\frac1{2\kappa b(2l+1)}+10\,l\,e^{-\pi^2\kappa b/6}+2(6l+1)\epsilon_b .
```

Take $`l=\lceil e^{gb}\rceil`$. The first term is at most $`e^{-gb}`$ for large $`b`$. The other two are at most a constant times $`\sqrt b\,e^{gb-2gb}`$. So $`\liminf-\log\sigma(b)/b\ge g`$. $`\square`$

## 8. What is known and what is new

- The area law at every $`b`$ for this model, with sizes $`\ge R_1(b)`$ and a perimeter term, is due to Tomar (arXiv:2611.38488, Theorem 1.2), by the multiscale expansion of Goepfert and Mack. The tension there is explicit for large $`b`$ only, with exponent $`2.49436\,K`$, $`K\gt 377.38`$. Public issue #7432 lowers $`K`$ to 14.60, which is exponent 36.42. Theorem 2 has exponent 2.672, for every $`b`$, with an explicit constant.
- Public issue #15433 states $`W\le\exp(-\sigma RT)`$ for all $`R,T\ge1`$ in every free box, where $`\sigma`$ is the true tension of the free infinite volume limit. It says that it does not prove $`\sigma\gt 0`$ at every coupling. Together with Tomar's theorem it gives $`c=0`$ and $`R_1=1`$ at every $`b`$, with a tension that is not explicit. At strong coupling $`c=0`$ and $`R_1=1`$ were already stated in public issues #7343 and #8703 (the latter for $`b\le0.179`$). We read the statements of these issues and did not check their proofs. So $`c=0`$ and $`R_1=1`$ alone are not new here.
- New here are the explicit tension at every $`b`$, the exponent $`2.672`$, and a proof that does not use the multiscale expansion.
- For the Villain action Goepfert and Mack (Commun. Math. Phys. 82, 545) proved a lower bound with rate $`\pi^2v(0)=2.4944`$ per unit coupling. No proof of the rate for the Wilson action is known to us. $`\lambda`$ is larger than this reference by $`1-\pi^2/12=0.178`$. A fit to numerical data for the Wilson action gives the exponent $`2.561(22)`$ (Caselle and Mariani, arXiv:2503.05354, equation (5)). So the proved exponent $`2.672`$ is about $`0.11`$ above the numerical one. The fit is not used in any proof.
- Public issue #12793 bounds the tension from below by the Ising interface tension. It is better than both theorems here for small $`b`$ (0.5861 at $`b=0.5`$, 0.1124 at $`b=1`$, 0.0183 at $`b=1.3`$), but it stops at $`b=1.529`$.
- The use of a duplicated system and of a differential inequality for an interface free energy goes back to Ginibre and to Lebowitz and Pfister (Phys. Rev. Lett. 46, 1031). We could not open the second paper or later papers on random surfaces of the 1980s, so an earlier parity argument cannot be excluded.

**Open.** The exact exponent for the Wilson action. A tension that is uniform in $`N`$ for $`U(N)`$ at fixed coupling of $`\mathrm{Re\,Tr}`$: Corollary 3 has $`b=n\beta'`$ and is not uniform. The remark in Section 6 gives a uniform rate only if #15428 is correct.
