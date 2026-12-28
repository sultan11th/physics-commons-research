# The decay rate of the weakest Stokes V signal at the resolution transition

## 0. Result

Notation of the question: $`s_L(\sigma)=\min_a\|G_\sigma*g_a\|_{L^2(\mathbb R)}`$ under $`\sum_{\ell=1}^L(\ell+1)a_\ell^2=1`$. The spin axis is $`k=(0,\sin i,\cos i)`$ with $`0\lt i\lt \pi/2`$. The question has $`i=\pi/3`$.

For $`B\gt 2`$ consider the cubic equation in $`A`$

```math
R(A,B)=B(B^2+6)A^3+(-3B^4-2B^3+14B^2-32B+32)A^2+(6B^4-30B^3-80B^2+80B-96)A-6B^4+16B^3-16B^2-224B=0. \tag{0.1}
```

**Theorem.**

1. For every $`B\gt 2`$ equation (0.1) has exactly one real root $`A=A(B)`$, and $`A(B)\gt B`$. The function

```math
T(B)=\frac{\sqrt{B^2-4}\,(B-2)(3B^2-4)\,\big[-(B^2+B+4)A^2+(3B^3+4B^2-8B+16)A-3B(B^2-4B-16)\big]}{64\sqrt{A^2-4}\,\big[A^2B^2-A^2B-A^2-AB^2+6AB-4A-B^2-4B+16\big]} \tag{0.2}
```

is a strictly increasing bijection from $`(2,\infty)`$ onto $`(0,\infty)`$.
2. For every fixed $`\tau\gt 0`$ and every fixed $`0\lt i\lt \pi/2`$ the limit $`\lim_{L\to\infty}-L^{-1}\log s_L(\tau/\sqrt L)`$ exists. It equals

```math
D(\tau)=\operatorname{arcosh}\frac A2-\frac{B(B-4)A^2-4(B^2-6B+4)A+8(B^2-2B+6)}{B(3B^2-4)\sqrt{A^2-4}},\qquad T(B)=\tau^2,\quad A=A(B). \tag{0.3}
```

3. $`D(\tau)\to\log(3+\sqrt8)`$ as $`\tau\to0`$, with $`D(\tau)-\log(3+\sqrt8)\sim\frac{7\sqrt2}{40}(80\sqrt2)^{2/7}\,\tau^{4/7}`$. As $`\tau\to\infty`$, $`D(\tau)=2\log\tau+\log108-1+\frac{4}{27}\tau^{-2}+O(\tau^{-4})`$.

So there is no failure of convergence at any $`\tau\gt 0`$.

The proof has five parts. Section 1 reduces the physical minimum to a scalar one. Section 2 writes the scalar minimum with determinants that are integrals of positive functions. Section 3 shows that a *certificate* (a solution of a free boundary problem) gives the limit. Section 4 collects exact algebra of one explicit curve. Section 5 builds the certificate from the curve for every $`\tau\gt 0`$. Section 6 evaluates the rate in closed form, and Section 7 treats the two ends.

What the program checks. Every statement marked [V1] to [V5] is an exact algebraic or interval statement checked by claim 1 to 5 of `verify.py`. Everything else is proved here by hand. Claim 6 of the program is a numerical consistency test only. Sections 1 to 3 and 5, which carry the limit theorem, rest on the written argument and are not checked by a machine.

Constants: $`C`$ is a constant that may change from line to line. It never depends on $`L,n,N`$.

## 1. Reduction to a scalar problem

The reduction follows Sections 4 to 7, 9, 12 and 13 of the text attached to the proposal (issue #10728). It is re-proved here because everything rests on it.

For a real polynomial $`Q`$ let $`|Q|_1`$ be the sum of the absolute values of its monomial coefficients. With $`r=\sqrt{1-x^2}`$ put $`f_Q(x)=rQ(r)`$ for $`|x|\lt 1`$ and $`f_Q=0`$ elsewhere. Define

```math
m_n(\sigma)=\min\{\|G_\sigma*f_Q\|_2:\ \deg Q\le n,\ |Q|_1=1\}.
```

**Lemma 1.1 (strip formula).** Let $`c=\cos i`$, $`s=\sin i`$, $`C_j=P_{j+1}'`$, $`\mathsf A=\sum_{\ell=1}^La_\ell C_\ell`$, $`\mathsf D=\sum_{\ell=1}^La_\ell C_{\ell-1}`$, $`w=\cos(\vartheta-i)`$. Then $`g_a(x)=rQ_a(r)`$ with

```math
Q_a(r)=\int_{-\pi/2}^{\pi/2}\cos\vartheta\,[\,r\cos\vartheta\,\mathsf A(rw)-c\,\mathsf D(rw)\,]\,d\vartheta=\sum_jU_j\mathsf A_jr^{j+1}-\sum_jV_j\mathsf D_jr^j,
```

where $`\mathsf A_j,\mathsf D_j`$ are monomial coefficients, $`U_j=\int\cos^2\vartheta\,w^j`$ and $`V_j=c\int\cos\vartheta\,w^j`$.

*Proof.* On the unit sphere, with $`t=k\cdot\omega`$ and $`\mu=\omega_z`$, the degree $`\ell`$ part of $`B`$ is $`a_\ell[(\ell+1)\omega P_\ell(t)-(k-t\omega)P_\ell'(t)]`$. Its $`z`$ component is $`a_\ell\{\mu[(\ell+1)P_\ell+tP_\ell']-cP_\ell'\}=a_\ell(\mu C_\ell-cC_{\ell-1})`$, because $`P_{\ell+1}'=(\ell+1)P_\ell+tP_\ell'`$. On the strip put $`y=r\sin\vartheta`$. Then $`\mu=r\cos\vartheta`$, $`dy=r\cos\vartheta\,d\vartheta`$ and $`t=sy+c\mu=rw`$. $`\square`$

**Lemma 1.2.** (a) $`U_j\ge V_{j+1}\ge0`$, and $`U_j\ge c_i(j+1)^{-1/2}`$ with $`c_i\gt 0`$. (b) Let $`\mathcal B`$ be the linear map with $`\mathcal BC_j=C_{j-1}`$, $`\mathcal BC_0=0`$. Every $`\mathcal Bt^m`$ has nonnegative monomial coefficients with sum at most 1, and degree at most $`m-1`$.

*Proof.* (a) Expand $`w^j=(c\cos\vartheta+s\sin\vartheta)^j`$. Only even powers of $`\sin\vartheta`$ survive in $`U_j`$ and $`V_j`$, so both are positive. Since $`\cos\vartheta=cw+sw'`$ with $`w'=-\sin(\vartheta-i)`$, integration by parts gives $`U_j-V_{j+1}=s\int\cos\vartheta\,w'w^j=\frac s{j+1}\int\sin\vartheta\,w^{j+1}\,d\vartheta`$. In the last integral only odd powers of $`s\sin\vartheta`$ survive, so it is nonnegative. For the lower bound put $`\eta_0=\frac12(\frac\pi2-i)\in(0,\frac\pi4)`$ and consider the window $`|\vartheta-i|\le\eta_0(j+1)^{-1/2}`$. In it $`-\eta_0\le\vartheta\le i+\eta_0=\frac\pi2-\eta_0`$, and $`\eta_0\lt \frac\pi2-\eta_0`$. So the window lies in $`(-\frac\pi2,\frac\pi2)`$ and $`\cos\vartheta\ge\sin\eta_0`$ there. Also $`w\ge1-\frac{\eta_0^2}{2(j+1)}\ge1-\frac1{2(j+1)}`$, so $`w^j\ge1-\frac j{2(j+1)}\ge\frac12`$ by Bernoulli's inequality. The window has length $`2\eta_0(j+1)^{-1/2}`$ and contributes at least $`\eta_0\sin^2\!\eta_0\,(j+1)^{-1/2}`$. The rest of the set $`\{w\ge0\}`$ contributes a nonnegative amount. The set $`\{w\lt 0\}`$ is $`-\frac\pi2\lt \vartheta\lt i-\frac\pi2`$. It has length $`i`$ and there $`|w|\le\sin i`$, so it contributes at least $`-i\sin^ji`$. Hence

```math
U_j\ge\eta_0\sin^2\!\eta_0\,(j+1)^{-1/2}-i\sin^ji .
```

Since $`\sin i\lt 1`$, the last term is at most half of the first one for all $`j\ge j_0(i)`$. For the finitely many $`j\lt j_0(i)`$ the expansion above gives $`U_j\ge c^j\int\cos^{j+2}\!\vartheta\,d\vartheta\gt 0`$. So $`c_i=\min\{\frac12\eta_0\sin^2\!\eta_0,\ \min_{j\lt j_0(i)}U_j(j+1)^{1/2}\}`$ is positive and has the stated property.

(b) Let $`NC_j=jC_j`$. The Legendre equation gives $`N(N+3)=(t^2-1)\partial_t^2+4t\partial_t`$ on polynomials. The recurrence $`(1-t^2)C_j'+jtC_j=(j+2)C_{j-1}`$ gives $`\mathcal B=[(1-t^2)\partial_t+tN](N+2)^{-1}`$. For $`\alpha,\beta\gt 0`$ one has $`\int_0^\infty\frac{\sqrt u\,du}{(u+\alpha^2)(u+\beta^2)}=\frac\pi{\alpha+\beta}`$. With $`\alpha=\frac12`$, $`\beta=j+\frac32`$ this gives

```math
(N+2)^{-1}=\frac1\pi\int_0^\infty\frac{\sqrt u}{u+1/4}\Big(N(N+3)+\frac94+u\Big)^{-1}du .
```

Let $`z\ge\frac94`$ and $`f=(N(N+3)+z)^{-1}t^m`$. Comparing coefficients, $`(k(k+3)+z)f_k-(k+2)(k+1)f_{k+2}=\delta_{km}`$. So $`f_m\gt 0`$ and $`f_{k-2}/f_k=\frac{k(k-1)}{(k-2)(k+1)+z}\in[0,1)`$ for $`2\le k\le m`$, since $`(k-2)(k+1)+z=k(k-1)+z-2`$. Hence $`v=(N+2)^{-1}t^m`$ has $`v_k\ge v_{k-2}\ge0`$. Because $`Nv=t^m-2v`$, the coefficient of $`t^{k-1}`$ in $`\mathcal Bt^m`$ is $`k(v_k-v_{k-2})\ge0`$ for $`k\le m`$, and the coefficient of $`t^{m+1}`$ is $`1-(m+2)v_m=0`$. Finally $`t^m`$ has a nonnegative expansion in the $`C_j`$, because $`(2j+3)tC_j=(j+1)C_{j+1}+(j+2)C_{j-1}`$. The values $`C_j(1)=(j+1)(j+2)/2`$ increase with $`j`$. So $`(\mathcal Bt^m)(1)\le t^m|_{t=1}=1`$. $`\square`$

**Lemma 1.3.** For each $`i`$ there is $`C`$ with, for all $`a`$ with $`\sum(\ell+1)a_\ell^2=1`$: $`1\le CL^{C}|Q_a|_1`$ and $`\max_{[-1,1]}|Q_a|\le CL^{C}`$. The map $`a\mapsto Q_a`$ is injective from $`\mathbb R^L`$ into the polynomials of degree at most $`L+1`$.

*Proof.* Lemma 1.1 with $`\mathsf D=\mathcal B\mathsf A`$ gives $`\mathsf A_j=Q_{j+1}/U_j+(V_{j+1}/U_j)(\mathcal B\mathsf A)_{j+1}`$. By Lemma 1.2 the last term is a linear map of $`\mathsf A`$ with $`\ell^1`$ norm at most 1 that lowers the degree by at least 2. So the inverse is a geometric series with at most $`L+1`$ terms, and $`|\mathsf A|_1\le C(L+1)^{3/2}|Q_a|_1`$. The $`C_j`$ are orthogonal for $`(1-t^2)dt`$ on $`[-1,1]`$ with squared norms $`h_j=\frac{2(j+1)(j+2)}{2j+3}\ge j+1`$. Hence $`1=\sum(\ell+1)a_\ell^2\le\int\mathsf A^2(1-t^2)dt\le\frac43|\mathsf A|_1^2`$. This is the first bound, and it also gives injectivity. For the second bound use the integral formula, $`|C_j|\le(j+1)^2`$ on $`[-1,1]`$ and Cauchy-Schwarz. $`\square`$

**Lemma 1.4 (signs of the minimiser).** Let $`\sigma\gt 0`$. Let $`H`$ be the Gram matrix of $`G_\sigma*f_{r^j}`$, $`0\le j\le n`$. All minors of $`H`$ with increasing indices are positive. With $`e_j=(-1)^j`$,

```math
m_n(\sigma)^2=\frac1{e^{\mathsf T}H^{-1}e}=\min\{\|G_\sigma*f_Q\|_2^2:\deg Q\le n,\ Q(-1)=1\},
```

and a minimiser $`Q`$ of $`m_n`$ satisfies, after a sign change, $`Q(-1)=|Q|_1=1`$ and $`\max_{[-1,1]}|Q|=1`$.

*Proof.* Since $`\langle G_\sigma*f,G_\sigma*g\rangle=\iint f(x)g(x')G_{\sqrt2\sigma}(x-x')`$ and the $`f`$ are even,

```math
H_{jl}=2\int_0^1\!\!\int_0^1r^{j+1}r'^{\,l+1}K(x,x')\,dx\,dx',\qquad K(x,x')=G_{\sqrt2\sigma}(x-x')+G_{\sqrt2\sigma}(x+x').
```

Here $`K(x,x')=c_\sigma e^{-(x^2+x'^2)/(4\sigma^2)}\cosh(xx'/(2\sigma^2))`$ with $`c_\sigma\gt 0`$. Expanding cosh in even powers with positive coefficients and using Cauchy-Binet, $`\det[K(x_i,x_k')]\gt 0`$ for $`0\lt x_1\lt \dots`$ and $`0\lt x_1'\lt \dots`$, because generalized Vandermonde determinants with increasing exponents and increasing positive points are positive. The Andreief identity writes a minor of $`H`$ of order $`m`$ as a positive multiple of the integral over ordered points of $`\det[r_i^{j_k+1}]\det[r_i'^{\,l_k+1}]\det K`$. The points $`r_i`$ decrease when $`x_i`$ increase, so each of the first two determinants has sign $`(-1)^{m(m-1)/2}`$, and the product is positive. So $`(H^{-1})_{jl}`$ has sign $`(-1)^{j+l}`$. Now $`|b|_1=\max_\delta\delta\cdot b`$ over sign vectors, so $`m_n^{-2}=\max_\delta\delta^{\mathsf T}H^{-1}\delta=e^{\mathsf T}H^{-1}e`$. The maximum is attained only for $`\delta=\pm e`$, and the minimiser is a multiple of $`H^{-1}e`$, which has alternating signs. $`\square`$

**Proposition 1.5.** Let $`\tau\gt 0`$ and suppose that for each fixed integer $`k_0`$

```math
-\tfrac1n\log m_{n+k_0}(\tau/\sqrt n)\to D\quad(n\to\infty). \tag{1.1}
```

Then $`-\frac1L\log s_L(\tau/\sqrt L)\to D`$ for every $`0\lt i\lt \pi/2`$.

*Proof.* Put $`\sigma=\tau/\sqrt L`$. By Lemma 1.3, $`s_L(\sigma)\ge m_{L+1}(\sigma)/(CL^{C})`$. This gives $`\limsup\le D`$.

For the other direction let $`Q`$ be the minimiser for $`n=L-3`$, normalised as in Lemma 1.4. The space of $`Q_a`$ has codimension 2 in the polynomials of degree at most $`L+1`$. So there is $`P(r)=b_0+b_1r^2+b_2r^4`$ with $`\max|b_j|=1`$ and $`PQ=Q_a`$ for some $`a\ne0`$. By Markov's inequality $`|Q|\ge\frac12`$ on $`J=[-1,-1+\frac1{2(n+1)^2}]`$. Lagrange interpolation at five equally spaced points of $`J`$ bounds the coefficients of $`P`$ by $`C(n+1)^8\max_J|P|`$, so $`\max_J|PQ|\ge cL^{-8}`$. By Lemma 1.3 the normalisation $`(\sum(\ell+1)a_\ell^2)^{1/2}`$ is at least $`cL^{-C}`$. Therefore $`s_L(\sigma)\le CL^{C}\|G_\sigma*f_{PQ}\|_2`$.

Let $`v=G_\sigma*f_Q`$, so $`\|v\|_2=m_{L-3}(\sigma)\ge e^{-C_1L}`$ by (1.1). As a function of $`x`$, $`P`$ is a polynomial of degree 4 with bounded coefficients. From $`G_\sigma'(u)=-uG_\sigma(u)/\sigma^2`$ we get $`G_\sigma*(xf)=(y+\sigma^2\partial_y)(G_\sigma*f)`$. So it is enough to show $`\|y^\alpha v^{(\beta)}\|_2\le CL^{C}\|v\|_2`$ for $`0\le\alpha,\beta\le4`$. In Fourier space the part $`|\xi|\le\kappa L`$ of $`v^{(\beta)}`$ costs at most $`(\kappa L)^\beta`$. On $`|\xi|\gt \kappa L`$ the multiplier $`|\xi|^\beta e^{-\tau^2\xi^2/(2L)}`$ is at most $`(\kappa L)^\beta e^{-\tau^2\kappa^2L/2}`$ for large $`L`$, which is below $`e^{-(C_1+1)L}`$ for a fixed large $`\kappa`$, while $`\|f_Q\|_2\le\sqrt2`$. This settles $`\alpha=0`$ and the part $`|y|\le L`$ for all $`\alpha`$. For $`|y|\gt L`$ the pointwise bound $`|v^{(\beta)}(y)|\le CL^{C}e^{-(|y|-1)^2L/(4\tau^2)}`$ makes the contribution smaller than $`e^{-(C_1+1)L}`$. So $`s_L(\sigma)\le CL^{C}m_{L-3}(\sigma)`$, and $`\liminf\ge D`$ follows. $`\square`$

## 2. Determinants

Fix $`\tau\gt 0`$. Put

```math
d=2\tau^2,\qquad h=\frac dn,\qquad \sigma=\frac\tau{\sqrt n}\quad(\text{so }2\sigma^2=h).
```

$`K`$ is now the kernel $`K(x,x')=(2\pi h)^{-1/2}[e^{-(x-x')^2/2h}+e^{-(x+x')^2/2h}]`$ on $`[0,\infty)`$. It is the reflected heat kernel of $`\partial_\theta u=\frac h2u_{xx}`$ at time $`\theta=1`$. Let $`K_\theta`$ be the kernel at time $`\theta`$.

For real $`\eta`$ let $`\omega_\eta(r)=r(1+r)^{\eta n}`$, let $`\Delta(r)=\prod_{i\lt j}(r_j-r_i)`$ with $`r_i=\sqrt{1-x_i^2}`$, and

```math
Z_N(\eta)=\int_{[0,1]^N}\!\int_{[0,1]^N}\Delta(r)\Delta(r')\prod_i\omega_\eta(r_i)\omega_\eta(r_i')\det[K(x_i,x_k')]\,dx\,dx'.
```

The integrand is nonnegative. Reordering the points shows this at once from Lemma 1.4. Let $`H_N`$ be the Gram matrix of $`f_{r^j}`$, $`0\le j\lt N`$, after smoothing, and $`\widetilde H_N`$ that of $`f_{(1+r)r^j}`$, $`0\le j\lt N`$. By Andreief,

```math
\det H_N=\frac{2^N}{N!^2}Z_N(0),\qquad\det\widetilde H_N=\frac{2^N}{N!^2}Z_N(1/n). \tag{2.1}
```

**Lemma 2.1.** $`m_N(\sigma)^2=\det H_{N+1}/\det\widetilde H_N`$. For fixed $`\sigma`$ the sequence $`m_N(\sigma)`$ is non-increasing in $`N`$. The function $`\eta\mapsto\log Z_N(\eta)`$ is convex. So for every $`\eta\geq 1/n`$

```math
\frac1{n\eta}\log\frac{Z_N(0)}{Z_N(-\eta)}\le\log\frac{Z_N(1/n)}{Z_N(0)}\le\frac1{n\eta}\log\frac{Z_N(\eta)}{Z_N(0)}. \tag{2.2}
```

*Proof.* A polynomial of degree at most $`N`$ with $`Q(-1)=1`$ is $`1+(1+r)P`$ with $`\deg P\le N-1`$. So the second formula of Lemma 1.4 is a squared distance, equal to the Gram determinant of $`1,(1+r)r^j`$ $`(j\lt N)`$ divided by that of $`(1+r)r^j`$ $`(j\lt N)`$. The first one is $`\det H_{N+1}`$ by a unimodular change of basis. The sets $`\{Q(-1)=1,\deg Q\le N\}`$ increase with $`N`$. $`Z_N(\eta)`$ is an integral of $`e^{\eta nS}`$, $`S=\sum\log(1+r_i)+\sum\log(1+r_i')`$, against a positive measure, so its logarithm is convex. (2.2) is convexity with the points $`-\eta,0,1/n,\eta`$. $`\square`$

## 3. A certificate gives the limit

**Definition.** A *certificate* for $`d`$ consists of $`X,\rho,u,\varphi`$ with the following properties. Write $`S=\{(\theta,x):0\lt \theta\lt 1,\ |x|\lt X(\theta)\}`$ and $`\bar S=\{0\le\theta\le1,\ |x|\le X(\theta)\}`$.

* (C1) $`X`$ is continuous on $`[0,1]`$, $`C^2`$ on $`(0,1)`$, $`X(0)=X(1)=1`$, $`X\ge1`$, $`X(1-\theta)=X(\theta)`$. The edge speed $`V(\theta)=\dot X(\theta)`$ satisfies $`\dot V\lt 0`$ on $`(0,1)`$.
* (C2) $`\rho\gt 0`$ and $`u`$ are smooth on $`S`$, $`\rho`$ is even and $`u`$ is odd in $`x`$, $`\rho_\theta+(\rho u)_x=0`$ and $`\int_0^{X}\rho\,dx=1`$. For each $`\delta\gt 0`$ they extend continuously to $`\bar S\cap\{\delta\le\theta\le1-\delta\}`$ with $`\rho=0`$, $`u=\pm V`$ at $`x=\pm X`$, and there $`\rho\ge c_\delta(X-|x|)^{1/2}`$, $`|\rho_x|+|u_x|\le C_\delta(X-|x|)^{-1/2}`$.
* (C3) $`\varphi`$ is continuous on $`\bar S`$, smooth on $`S`$, even in $`x`$, with $`\varphi_x=u`$ and $`\varphi_\theta+\frac12u^2=\frac12\pi^2d^2\rho^2`$ on $`S`$.
* (C4) $`\rho(\theta,x)\le C(1+|1-|x||^{-2/3})`$ on $`S`$. As $`\theta\to0`$ and as $`\theta\to1`$, $`\rho(\theta,x)\to\rho_0(x)`$ locally uniformly in $`|x|\lt 1`$, with the same $`\rho_0`$. So $`\rho_0`$ is continuous on $`(-1,1)`$. Let $`\mu`$ be the image of $`\rho_0\,dx`$ on $`(0,1)`$ under $`x\mapsto r`$. It is a probability measure on $`[0,1]`$ with a density in $`L^{5/4}(dr)`$. With $`G(z)=\int\log|z-s|\,d\mu(s)`$ there are constants $`c_0,c_1`$ with

```math
\varphi(0,x)=-dG(r)+dc_0,\qquad\varphi(1,x)=dG(r)+dc_1\qquad(|x|\le1). \tag{3.1}
```

* (C5) $`\iint_S(\rho^3+\rho u^2)\,dx\,d\theta\lt \infty`$.

Integrals over $`x`$ without limits below are over $`0\lt x\lt X(\theta)`$. Put

```math
E=\int G\,d\mu,\quad g=\int\log(1+r)\,d\mu,\quad\lambda=c_0-c_1,\quad e_0=-E+\lambda+\frac{\pi^2d}3\int_0^1\!\!\int\rho^3dx\,d\theta,
```

```math
J(s)=s^2E-\frac1{2d}\int_0^1\!\!\int\Big(s\rho u^2+\frac{s^3\pi^2d^2}3\rho^3\Big)dx\,d\theta.
```

**Lemma 3.1.** $`J(1)=e_0`$ and $`J'(1)=\lambda`$.

*Proof.* On $`(0,1)`$, $`\frac{d}{d\theta}\int\varphi\rho=\int\rho(\varphi_\theta+u\varphi_x)=\int(\frac12\rho u^2+\frac12\pi^2d^2\rho^3)`$. Boundary terms vanish since $`\rho=0`$ at $`x=X`$ and $`u=0`$ at $`x=0`$. Integrate over $`[\delta,1-\delta]`$ and let $`\delta\to0`$. By (C4) $`\rho(\theta,\cdot)\to\rho_0`$ in $`L^1`$, and $`\varphi`$ is bounded and continuous on $`\bar S`$. With (3.1), $`d(2E+c_1-c_0)=\iint(\frac12\rho u^2+\frac12\pi^2d^2\rho^3)`$. Insert this in $`J(1)`$ and in $`J'(1)=2E-\frac1{2d}\iint(\rho u^2+\pi^2d^2\rho^3)`$. $`\square`$

### 3.1 Upper bound

**Proposition 3.2.** There is $`C`$ such that, uniformly for $`\frac12\le N/n\le2`$ and $`|\eta|\le1`$,

```math
\log Z_N(\eta)\le n^2\Big[e_0+\lambda\Big(\frac Nn-1\Big)+2\eta g+C\eta^2\Big]+o(n^2).
```

*Step 1, extension of $`\varphi`$.* Fix $`0\lt \delta\lt \frac14`$. On $`[\delta,1-\delta]`$ the function $`V`$ is bounded and $`-\dot V`$ is bounded below by a positive number. Choose $`k\ge\max_{[\delta,1-\delta]}V^2/(2|\dot V|)`$. Let $`\varphi^e(\theta)=\varphi(\theta,X(\theta))`$. By (C2) and (C3) $`\varphi`$ is $`C^1`$ up to the edge, so $`\dot\varphi^e=\varphi_\theta+u\dot X=-\frac12V^2+V^2=\frac12V^2`$. For $`|x|\ge X(\theta)`$ set

```math
\hat\varphi(\theta,x)=\varphi^e(\theta)+V(\theta)\min(|x|-X(\theta),k),
```

and $`\hat\varphi=\varphi`$ on $`S`$. Put $`\hat\rho=\rho`$ on $`S`$ and $`\hat\rho=0`$ outside. Then $`\hat\varphi`$ is bounded and Lipschitz on $`[\delta,1-\delta]\times\mathbb R`$, and almost everywhere

```math
\hat\varphi_\theta+\tfrac12\hat\varphi_x^2\le\tfrac12\pi^2d^2\hat\rho^2. \tag{3.2}
```

On $`S`$ this is an equality. For $`0\lt |x|-X\lt k`$ the left side is $`\frac12V^2+\dot V(|x|-X)-V^2+\frac12V^2=\dot V(|x|-X)\le0`$. For $`|x|-X\gt k`$ it is $`\frac12V^2+\dot Vk\le0`$.

*Step 2, scaling and mollification.* For $`0\le\theta\le1`$ let

```math
\Phi(\theta,x)=\frac{1-2\delta}{(1-\delta)^2}\hat\varphi(\delta+(1-2\delta)\theta,(1-\delta)x),\qquad\rho_\delta(\theta,x)=\frac{1-2\delta}{1-\delta}\hat\rho(\delta+(1-2\delta)\theta,(1-\delta)x).
```

Then $`\Phi_\theta+\frac12\Phi_x^2=\frac{(1-2\delta)^2}{(1-\delta)^2}(\hat\varphi_\theta+\frac12\hat\varphi_x^2)\le W:=\frac12\pi^2d^2\rho_\delta^2`$ almost everywhere. $`W`$ is bounded with compact support. For $`|x|\le1`$ the point $`(1-\delta)x`$ lies inside the support, because $`X\ge1`$. Since $`\varphi`$ is uniformly continuous on $`\bar S`$, $`\sup_{|x|\le1}|\Phi(j,x)-\varphi(j,x)|\to0`$ as $`\delta\to0`$ for $`j=0,1`$.

Let $`g_h(x)=(\pi h)^{-1/4}e^{-x^2/(2h)}`$, $`\gamma_h=g_h^2`$, and $`\Phi^h=\Phi*\gamma_h`$, $`W^h=W*\gamma_h`$ (convolution in $`x`$). For almost every $`\theta`$ the derivative $`\Phi_\theta(\theta,x)`$ exists for almost every $`x`$. For such $`\theta`$, dominated convergence gives $`\Phi^h_\theta=\Phi_\theta*\gamma_h`$ for all $`x`$. By Jensen $`(\Phi_x*\gamma_h)^2\le(\Phi_x^2)*\gamma_h`$. Hence

```math
\Phi^h_\theta+\tfrac12(\Phi^h_x)^2\le W^h\quad\text{for all }x\text{ and almost every }\theta. \tag{3.3}
```

Also $`|\Phi^h-\Phi|\le C_\delta\sqrt h`$.

*Step 3, growth of a weighted norm.* Let $`F(x)=\Delta(r)\prod\omega_\eta(r_i)`$ for $`x\in[-1,1]^N`$, with $`r_i=\sqrt{1-x_i^2}`$, and $`F=0`$ elsewhere. $`F`$ is antisymmetric, even in each variable and bounded. Folding the integrals and using antisymmetry,

```math
Z_N(\eta)=N!\,2^{-N}\langle F,e^{\frac h2\Delta_N}F\rangle_{L^2(\mathbb R^N)}, \tag{3.4}
```

where $`\Delta_N`$ is the Laplacian. Let $`\beta_\theta(x)=\frac1h\sum_i\Phi^h(\theta,x_i)`$ and $`\Psi_\theta=e^{\beta_\theta}e^{\theta\frac h2\Delta_N}F`$. For $`\theta\gt 0`$ the function $`\Psi_\theta`$ is in all Sobolev spaces, since $`\beta_\theta`$ has bounded $`x`$ derivatives. Because $`\mathrm{Re}\langle\Psi,e^\beta\Delta_N e^{-\beta}\Psi\rangle=-\|\nabla\Psi\|^2+\|\,|\nabla\beta|\Psi\|^2`$, for almost every $`\theta`$

```math
\tfrac12\tfrac d{d\theta}\|\Psi_\theta\|^2=\Big\langle\Psi_\theta,\frac1h\sum_i\big[\Phi^h_\theta+\tfrac12(\Phi^h_x)^2+\tfrac{h^2}2\partial^2\big]_i\Psi_\theta\Big\rangle\le\frac1h\Big\langle\Psi_\theta,\sum_i(\mathsf a_\theta+\tfrac h4)_i\Psi_\theta\Big\rangle,
```

with the one-particle operator $`\mathsf a_\theta=W^h(\theta,\cdot)+\frac{h^2}2\partial^2-\frac h4`$. The function $`\Psi_\theta`$ is antisymmetric and even in each variable, so $`\langle\Psi_\theta,\sum_i(\mathsf a_\theta)_i\Psi_\theta\rangle\le\mathcal T_\theta\|\Psi_\theta\|^2`$, where $`\mathcal T_\theta`$ is the sum of the positive eigenvalues of $`\mathsf a_\theta`$ on even functions.

*Step 4, the trace.* Let $`\psi_{pq}(x)=e^{ipx/h}g_h(x-q)`$. As quadratic forms, $`\iint|\psi_{pq}\rangle\langle\psi_{pq}|\frac{dp\,dq}{2\pi h}=1`$, $`\iint W(q)|\psi_{pq}\rangle\langle\psi_{pq}|\frac{dp\,dq}{2\pi h}=W^h`$ and $`\iint p^2|\psi_{pq}\rangle\langle\psi_{pq}|\frac{dp\,dq}{2\pi h}=-h^2\partial^2+h^2\|g_h'\|^2=-h^2\partial^2+\frac h2`$. So

```math
\mathsf a_\theta=\iint\big(W(\theta,q)-\tfrac12p^2\big)|\psi_{pq}\rangle\langle\psi_{pq}|\frac{dp\,dq}{2\pi h}.
```

Let $`\Pi`$ be the projection on the span of the even eigenfunctions with positive eigenvalue, and $`P_+`$ the projection on even functions. Then $`\Pi\le P_+`$, and $`\langle\psi_{pq},P_+\psi_{pq}\rangle=\frac12(1+e^{-(p^2+q^2)/h})`$. Therefore

```math
\mathcal T_\theta=\mathrm{Tr}(\Pi\mathsf a_\theta)\le\iint\big(W-\tfrac12p^2\big)_+\frac{1+e^{-(p^2+q^2)/h}}2\frac{dp\,dq}{2\pi h}\le\frac1{4\pi h}\int_{\mathbb R}\frac{4\sqrt2}3W^{3/2}dq+\frac{\sup W}4.
```

With $`W=\frac12\pi^2d^2\rho_\delta^2`$ the first term is $`\frac{\pi^2d^3}{6h}\int_{\mathbb R}\rho_\delta^3=\frac{\pi^2d^3}{3h}\int_0^\infty\rho_\delta^3dx`$. Since $`h=d/n`$ and $`N\le2n`$, integration in $`\theta`$ gives

```math
\|\Psi_1\|\le\|\Psi_0\|\exp\Big(n^2\frac{\pi^2d}3\int_0^1\!\!\int_0^\infty\rho_\delta^3dx\,d\theta+O_\delta(n)\Big),\qquad\iint\rho_\delta^3\le(1-\delta)^{-4}\iint\rho^3 .
```

*Step 5, weighted Fekete bound.* We claim that uniformly for $`r_1,\dots,r_N\in[0,1]`$, $`N\le2n`$, $`|\eta|\le1`$,

```math
\log|\Delta(r)|-n\sum_iG(r_i)+\eta n\sum_i\log(1+r_i)\le n^2\big[-\tfrac12E+\eta g+C\eta^2\big]+o(n^2). \tag{3.5}
```

Let $`\epsilon=1/n`$ with $`n\ge4`$, let $`\nu_i`$ be the uniform measure on the circle $`|z-r_i|=\epsilon`$ and $`\nu=\sum\nu_i`$. Write $`I(\chi)=\iint\log|z-w|\,d\chi\,d\chi`$. Since $`\log|\cdot|`$ is subharmonic and $`I(\nu_i)=\log\epsilon`$, $`\log|\Delta(r)|\le\frac12I(\nu)+\frac N2\log\frac1\epsilon`$. Also $`\int G\,d\nu_i-G(r_i)=\int_{|s-r_i|\lt \epsilon}\log\frac\epsilon{|r_i-s|}d\mu(s)\in[0,C\epsilon^{1/5}]`$ by Hölder with $`5/4`$ and $`5`$. Let $`\mathcal L`$ be a real smooth function with compact support in $`\{|z-\frac12|\lt 1\}`$, equal to $`\log(1+\mathrm{Re}\,z)`$ near $`[0,1]`$. Then $`|\int\mathcal L\,d\nu_i-\log(1+r_i)|\le C\epsilon`$ and $`\int\mathcal L\,d\mu=g`$. With $`\chi=\nu-n\mu`$,

```math
\tfrac12I(\nu)-n\int G\,d\nu+\eta n\int\mathcal L\,d\nu=-\tfrac{n^2}2E+\eta n^2g+\tfrac12I(\chi)+\eta n\int\mathcal L\,d\chi .
```

Let $`m`$ be the uniform probability measure on $`|z-\frac12|=1`$. Its potential is 0 in the disc, which contains the support of $`\chi`$. So $`\chi'=\chi-\chi(\mathbb C)m`$ is neutral with $`I(\chi')=I(\chi)`$ and $`\int\mathcal L\,d\chi'=\int\mathcal L\,d\chi`$. For a neutral compactly supported measure of finite energy with potential $`\mathcal U=\int\log|z-w|d\chi'(w)`$ one has $`I(\chi')=-\frac1{2\pi}\|\nabla\mathcal U\|_2^2`$ and $`\int\mathcal L\,d\chi'=-\frac1{2\pi}\int\nabla\mathcal L\cdot\nabla\mathcal U`$. Hence $`\frac12I(\chi)+\eta n\int\mathcal L\,d\chi\le-\frac1{4\pi}\|\nabla\mathcal U\|^2+\frac{|\eta|n}{2\pi}\|\nabla\mathcal L\|\|\nabla\mathcal U\|\le\frac{\eta^2n^2}{4\pi}\|\nabla\mathcal L\|^2`$. This proves (3.5).

*Step 6, conclusion.* By (3.4), $`Z_N(\eta)\le N!\,\|e^{-\beta_1}F\|\,\|\Psi_1\|`$ and $`\Psi_0=e^{\beta_0}F`$. On $`[-1,1]^N`$ we have $`\frac1h\Phi^h(1,x)=\frac nd\varphi(1,x)+n\,o(1)=nG(r)+nc_1+n\,o(1)`$ and $`\frac1h\Phi^h(0,x)=-nG(r)+nc_0+n\,o(1)`$, where $`o(1)`$ is bounded by $`\epsilon(\delta)+C_\delta n^{-1/2}`$ with $`\epsilon(\delta)\to0`$. Since $`\log r_i\le0`$, (3.5) bounds each of the two norms, and

```math
\log Z_N(\eta)\le n^2\Big[-E+2\eta g+2C\eta^2+(c_0-c_1)\frac Nn+\frac{\pi^2d}{3(1-\delta)^4}\iint\rho^3+C\epsilon(\delta)\Big]+o_\delta(n^2).
```

Let $`n\to\infty`$, then $`\delta\to0`$. Since $`\log N!=o(n^2)`$, the proposition follows. $`\square`$

### 3.2 Lower bound

**Proposition 3.3.** Uniformly for $`\frac12\le N/n\le2`$, $`\log Z_N(0)\ge n^2J(N/n)-o(n^2)`$.

*Step 1, a variational inequality.* Let $`\mathcal C=\{0\lt x_1\lt \dots\lt x_N\}`$. With $`\eta=0`$ choose the sign of $`F`$ so that $`F\gt 0`$ in $`\mathcal C\cap(0,1)^N`$. Put $`\mathsf u_\theta(x)=\int_{\mathcal C}\det[K_\theta(x_i,x_k')]F(x')dx'`$, $`\mathsf u_0=F`$. Then

```math
Z_N(0)=N!^2\int_{\mathcal C}F\,\mathsf u_1\,dx .
```

The function $`\mathsf u`$ is the restriction to $`\mathcal C`$ of $`e^{\theta\frac h2\Delta_N}F`$. It is positive in $`\mathcal C`$, solves $`\partial_\theta\mathsf u=\frac h2\Delta_N\mathsf u`$, vanishes when two points meet and has zero normal derivative at $`x_1=0`$. As $`F`$ is continuous on $`\mathbb R^N`$ with compact support, because of the factor $`\prod r_i`$, $`\mathsf u_\theta\to F`$ uniformly as $`\theta\to0`$.

Let $`q_\theta`$, $`0\le\theta\le1`$, be the probability densities on $`\mathcal C`$ with velocity field $`v`$ that are built in Step 2. We use the following properties, which are proved there.

* (Q1) There are maps $`Y_\theta`$, continuous in all variables, and a fixed probability density $`p`$ on $`\{0\lt y_1\lt \dots\lt y_N\lt 1\}`$ with $`\int fq_\theta\,dx=\int f(Y_\theta(y))\,p(y)\,dy`$ for bounded continuous $`f`$. For fixed $`y`$, $`\theta\mapsto Y_\theta(y)`$ is $`C^1`$ with derivative $`v(\theta,Y_\theta(y))`$, and $`v`$ is bounded.
* (Q2) For each $`\theta`$, $`q_\theta`$ is continuous on $`\bar{\mathcal C}`$ with compact support. It is zero where two points meet and where $`x_N`$ is at or beyond the edge of the support. It is positive elsewhere in $`\mathcal C`$. Its first derivatives and the first derivatives of $`q_\theta v`$ are integrable, with integrals bounded in $`\theta`$.
* (Q3) $`v_1=0`$ at $`x_1=0`$, and $`\int_0^1\!\int|\nabla\sqrt{q_\theta}|^2dx\,d\theta\lt \infty`$.

For $`\epsilon\gt 0`$ put $`\ell=\log(\mathsf u+\epsilon)`$. Then $`\partial_\theta\ell=\frac h2(\Delta_N\ell+|\nabla\ell|^2)`$. Let $`0\lt \theta_1\lt 1`$. On $`[\theta_1,1]`$ the function $`\mathsf u`$ is smooth with bounded derivatives, so $`\ell`$ is too. By (Q1) we may differentiate $`\int\ell(\theta,Y_\theta(y))p(y)dy`$ under the integral, and

```math
\frac d{d\theta}\int q\,\ell=\int q\,(\partial_\theta\ell+v\cdot\nabla\ell)=\int q\,v\cdot\nabla\ell-\frac h2\int\nabla q\cdot\nabla\ell+\frac h2\int q|\nabla\ell|^2 .
```

The integration by parts of $`\int q\Delta_N\ell`$ is allowed by (Q2), because $`q`$ is continuous with integrable first derivatives. The boundary terms vanish, since $`q=0`$ where points meet and at the edge, and $`\partial_{x_1}\ell=0`$ at $`x_1=0`$. As $`q\gt 0`$ in the interior of its support, we can write $`\nabla q=q\nabla\log q`$ there and complete the square:

```math
\frac d{d\theta}\int q\,\ell\ge-\frac1{2h}\int q\Big|v-\frac h2\nabla\log q\Big|^2=-\frac1{2h}\int q|v|^2+\frac12\int v\cdot\nabla q-\frac h2\int|\nabla\sqrt q|^2 .
```

By (Q2) and (Q3) $`\int v\cdot\nabla q=-\int q\,\nabla\cdot v`$, again without boundary terms. Integrate over $`\theta\in(\theta_1,1)`$. Then let $`\theta_1\to0`$, using that $`\ell\to\log(F+\epsilon)`$ uniformly and (Q1). Then let $`\epsilon\to0`$ by monotone convergence. This gives

```math
\int q_1\log\mathsf u_1\ge\int q_0\log F-\mathcal K,\qquad\mathcal K=\int_0^1\Big[\frac1{2h}\int q|v|^2+\frac h2\int|\nabla\sqrt q|^2+\frac12\int q\,\nabla\cdot v\Big]d\theta .
```

By Jensen, $`\log\int_{\mathcal C}F\mathsf u_1\ge\int q_1(\log F+\log\mathsf u_1-\log q_1)`$. So

```math
\log\int_{\mathcal C}F\mathsf u_1\ge\int q_1\log F+\int q_0\log F-\int q_1\log q_1-\mathcal K. \tag{3.6}
```

*Step 2, the trial densities.* Fix $`0\lt \delta\lt \frac14`$, $`c=1/X(\delta)\le1`$, and for $`0\le\theta\le1`$

```math
\rho^\delta(\theta,x)=\tfrac1c\,\rho\big(\delta+(1-2\delta)\theta,\tfrac xc\big),\qquad u^\delta(\theta,x)=c(1-2\delta)\,u\big(\delta+(1-2\delta)\theta,\tfrac xc\big).
```

These satisfy the continuity equation. At $`\theta=0`$ and $`\theta=1`$ the support in $`x\ge0`$ is $`[0,1]`$ since $`X(1-\delta)=X(\delta)`$. Let $`\mathsf M(\theta,x)=\int_0^x\rho^\delta\in[0,1]`$. Let $`e_k(y)=\sqrt2\cos((k-\frac12)\pi y)`$, $`k=1,\dots,N`$. They are orthonormal on $`[0,1]`$ and vanish at $`y=1`$. Put $`\psi_k(x)=\sqrt{\rho^\delta}\,e_k(\mathsf M)`$, which are orthonormal on the support, and

```math
q_\theta(x)=\big|\det[\psi_k(x_i)]\big|^2=\big|\det[e_k(\mathsf M(\theta,x_i))]\big|^2\prod_i\rho^\delta(\theta,x_i)\quad\text{on }\mathcal C .
```

This is a probability density. Since $`\mathsf M_\theta+u^\delta\mathsf M_x=0`$, $`\mathsf M`$ is constant along the flow of $`u^\delta`$. So $`q_\theta`$ is transported by $`v_i=u^\delta(\theta,x_i)`$.

*Proof of (Q1) to (Q3).* Write $`X^\delta(\theta)=cX(\delta+(1-2\delta)\theta)`$ for the edge. By (C2) and scaling, for $`0\le x\le X^\delta`$ and uniformly in $`\theta\in[0,1]`$, $`\rho^\delta`$ and $`u^\delta`$ are continuous and bounded, $`\rho^\delta\gt 0`$ for $`x\lt X^\delta`$, $`\rho^\delta=0`$ at $`x=X^\delta`$, and $`|\rho^\delta_x|+|u^\delta_x|\le C_\delta(X^\delta-x)^{-1/2}`$.

(Q1) For $`0\le y\le1`$ let $`\mathsf x(\theta,y)`$ be the inverse of $`x\mapsto\mathsf M(\theta,x)`$. It exists and is continuous, because $`\mathsf M`$ is continuous and strictly increasing from 0 to 1. For $`y\lt 1`$ the implicit function theorem gives $`\partial_\theta\mathsf x=-\mathsf M_\theta/\mathsf M_x=u^\delta(\theta,\mathsf x)`$. For $`y=1`$ this is the edge equation $`\dot X^\delta=u^\delta(\theta,X^\delta)`$. Let $`Y_\theta(y)=(\mathsf x(\theta,y_i))_i`$ and $`p(y)=|\det[e_k(y_i)]|^2`$. The substitution $`y_i=\mathsf M(\theta,x_i)`$ gives (Q1).

(Q2) With $`\phi_i=\frac\pi2y_i`$ we have $`e_k(y_i)=\sqrt2\cos((2k-1)\phi_i)`$, which is $`\cos\phi_i`$ times a polynomial of degree $`k-1`$ in $`\cos^2\!\phi_i`$ with leading coefficient $`2^{2k-2}\sqrt2`$. So $`\det[e_k(y_i)]`$ is a nonzero constant times $`\prod_i\cos\phi_i\prod_{i\lt j}(\cos^2\!\phi_j-\cos^2\!\phi_i)`$. It is not zero for $`0\le y_1\lt \dots\lt y_N\lt 1`$ and it is zero when two $`y_i`$ agree. As $`\rho^\delta\gt 0`$ inside the support, this gives the statements on zeros and sign. Every first derivative of $`q_\theta`$ is a bounded function plus a bounded function times $`\rho^\delta_x(\theta,x_i)`$, and the derivatives of $`q_\theta v`$ contain in addition $`u_x^\delta(\theta,x_i)`$. The bound by $`(X^\delta-x_i)^{-1/2}`$ is integrable.

(Q3) $`u^\delta`$ is odd in $`x`$, so $`v_1=0`$ at $`x_1=0`$. The finiteness of the last integral is shown in (ii) below.

*Step 3, the terms of (3.6).* The one-point density of $`q_\theta`$ is $`\rho^\delta\kappa_N(\mathsf M)`$ with $`\kappa_N(y)=\sum_ke_k^2=N+\frac{\sin2N\pi y}{2\sin\pi y}`$. So $`0\le\kappa_N\le2N`$ and $`\kappa_N/N\to1`$ for $`0\lt y\lt 1`$.

(i) $`\frac1{2h}\int q|v|^2=\frac1{2h}\int\rho^\delta(u^\delta)^2\kappa_N(\mathsf M)dx`$. By dominated convergence its $`\theta`$ integral is $`\frac{nN}{2d}\iint\rho^\delta(u^\delta)^2+o(n^2)`$.

(ii) $`\int_{\mathcal C}|\nabla\sqrt q|^2=\sum_k\int\psi_k'^2dx`$, and $`\psi_k'=\frac{\rho^\delta_x}{2\sqrt{\rho^\delta}}e_k(\mathsf M)+(\rho^\delta)^{3/2}e_k'(\mathsf M)`$. First, $`\sum_ke_k'(y)^2=2\pi^2\sum(k-\frac12)^2\sin^2((k-\frac12)\pi y)`$ is at most $`\frac{2\pi^2}3N^3`$, and divided by $`N^3`$ it tends to $`\frac{\pi^2}3`$ for $`0\lt y\lt 1`$ by partial summation. So the second part contributes $`\frac{\pi^2}3N^3\iint(\rho^\delta)^3+o(N^3)`$. Second, $`|e_k(y)|^2=2\sin^2((k-\frac12)\pi(1-y))\le2(k\pi(1-y))^{2/3}`$. By (C2) and scaling, near the edge $`X^\delta=cX`$, $`(\rho^\delta_x)^2/\rho^\delta\le C_\delta(X^\delta-x)^{-3/2}`$ and $`1-\mathsf M\le C_\delta(X^\delta-x)^{3/2}`$. So $`\int\frac{(\rho^\delta_x)^2}{4\rho^\delta}e_k^2\le C_\delta k^{2/3}`$, and the sum over $`k`$ is $`O_\delta(N^{5/3})`$. The cross terms are $`O_\delta(N^{3/2}N^{5/6})`$ by Cauchy-Schwarz. Altogether $`\frac h2\iint|\nabla\sqrt q|^2=\frac{d\pi^2N^3}{6n}\iint(\rho^\delta)^3+o(n^2)`$.

(iii) $`|\int q\nabla\cdot v|\le2N\int\rho^\delta|u^\delta_x|dx=O_\delta(N)`$.

(iv) By Hadamard $`|\det e_k(y_i)|^2\le(2N)^N`$. So $`\int q_1\log q_1\le N\log2N+2N\int\rho^\delta\log^+\rho^\delta=O_\delta(n\log n)`$.

(v) The two-point density of a determinantal density is at most the product of the one-point densities, and $`\log|r-r'|\le0`$ on $`[0,1]^2`$. So for $`j=0,1`$

```math
\int q_j\log F\ge\frac12\iint\rho^\delta\kappa_N(\mathsf M)\,\rho'^{\,\delta}\kappa_N(\mathsf M')\log|r-r'|\,dx\,dx'+\int\rho^\delta\kappa_N(\mathsf M)\log r\,dx=\frac{N^2}2E(\mu^\delta_j)+o(n^2),
```

where $`\mu^\delta_j`$ is the image of $`\rho^\delta(j,\cdot)`$ under $`x\mapsto r`$ and $`E(\cdot)`$ is the logarithmic energy.

So $`\log Z_N(0)\ge N^2\frac{E(\mu_0^\delta)+E(\mu_1^\delta)}2-\frac{nN}{2d}\iint\rho^\delta(u^\delta)^2-\frac{\pi^2dN^3}{6n}\iint(\rho^\delta)^3-o_\delta(n^2)`$.

*Step 4, $`\delta\to0`$.* By scaling, $`\iint(\rho^\delta)^3=c^{-2}(1-2\delta)^{-1}\int_\delta^{1-\delta}\int\rho^3\to\iint\rho^3`$ and $`\iint\rho^\delta(u^\delta)^2=c^2(1-2\delta)\int_\delta^{1-\delta}\int\rho u^2\to\iint\rho u^2`$. For the energies, $`\rho^\delta(j,x)\le C(1+|1-x/c|^{-2/3})`$ by (C4), so these densities are bounded in $`L^{5/4}(0,1)`$, and they converge pointwise to $`\rho_0`$ on $`(0,1)`$. Indeed $`c\to1`$, so for fixed $`x`$ the points $`x/c`$ converge to $`x`$. The convergence in (C4) is locally uniform and $`\rho_0`$ is continuous, so $`\rho(\delta,x/c)\to\rho_0(x)`$, and the same holds at $`1-\delta`$. For $`x,x'\in(0,1)`$, $`|r-r'|=\frac{|x^2-x'^2|}{r+r'}\ge\frac12|x-x'||x+x'|`$, so $`|\log|r-r'||`$ is in $`L^{q}((0,1)^2)`$ for every finite $`q`$. By uniform integrability $`E(\mu^\delta_j)\to E(\mu)=E`$. The result is the claim for each limit point of $`N/n`$, and since $`J`$ is continuous it holds uniformly. $`\square`$

### 3.3 The rate

**Theorem 3.4.** If a certificate for $`d=2\tau^2`$ exists, then for each fixed integer $`k_0`$, $`-\frac1n\log m_{n+k_0}(\tau/\sqrt n)\to g-\frac\lambda2`$.

*Proof.* Let $`\sigma=\tau/\sqrt n`$ be fixed in terms of $`n`$, $`a_j=\log m_j(\sigma)^2`$ and $`N=n+k_0`$. By Lemma 2.1 $`a_j`$ is non-increasing in $`j`$, and $`a_j=\log\det H_{j+1}-\log\det\widetilde H_j`$. Let $`0\lt \varepsilon\lt \frac14`$ and $`M=\lfloor\varepsilon n\rfloor`$. Then

```math
Ma_N\ge\sum_{j=N}^{N+M-1}a_j=\log\frac{\det H_{N+M}}{\det H_N}-\sum_{j=N}^{N+M-1}\log\frac{Z_j(1/n)}{Z_j(0)} .
```

By Lemma 3.1, $`J(s)\ge e_0+\lambda(s-1)-C(s-1)^2`$ for $`|s-1|\le\frac12`$. Propositions 3.2, 3.3 and (2.1) give $`\log\frac{\det H_{N+M}}{\det H_N}\ge n^2(\lambda\varepsilon-C\varepsilon^2)-o(n^2)`$, as the factors $`2^N/N!^2`$ are $`e^{O(n\log n)}`$. By (2.2) with $`\eta=\varepsilon`$ and the same propositions, each term of the last sum is at most $`\frac1{n\varepsilon}[n^2(2\varepsilon g+C\varepsilon^2)+o(n^2)]=n(2g+C\varepsilon)+o_\varepsilon(n)`$. So $`a_N\ge n(\lambda-2g-C\varepsilon)-o_\varepsilon(n)`$.

In the same way $`Ma_N\le\sum_{j=N-M+1}^Na_j=\log\frac{\det H_{N+1}}{\det H_{N-M+1}}-\sum\log\frac{Z_j(1/n)}{Z_j(0)}`$. The upper bound for $`\det H_{N+1}`$, the lower bound for $`\det H_{N-M+1}`$ and the left inequality in (2.2) give $`a_N\le n(\lambda-2g+C\varepsilon)+o_\varepsilon(n)`$. Let $`n\to\infty`$ and then $`\varepsilon\to0`$. $`\square`$

## 4. The explicit curve

Let $`B\gt 2`$, $`0\lt b\lt 1`$ with $`B=b^2+b^{-2}`$, $`y=b^2`$. Let $`A=A(B)`$ and $`0\lt a\lt 1`$ with $`A=a^2+a^{-2}`$. The file `curve.json` contains polynomials $`\nu_0,\dots,\nu_3`$ and $`\mathcal N`$ in $`(A,y)`$ with integer coefficients. Define

```math
x(q)=\frac{q\,(\nu_0+\nu_1q^2+\nu_2q^4+\nu_3q^6)}{b\,\mathcal N\,(q^2+a^2)(q^2+a^{-2})(q^2-b^{-2})^2},\qquad\hat x(q)=x(1/q),\qquad w=\hat x-x .
```

**Lemma 4.1.** For every $`B\gt 2`$:

* (a) [V1] (0.1) has exactly one real root $`A(B)`$, and $`A(B)\gt B`$. So $`a\lt b`$. Also $`\mathcal N\ne0`$.
* (b) [V1] $`x(b)=1`$ and $`x-1`$ vanishes at $`q=b`$ to order at least 3.
* (c) [V1] $`\displaystyle w(q)=\kappa\,\frac{q(q^2-1)(q^4+Aq^2+1)}{(q^2-b^2)^2(q^2-b^{-2})^2}`$ with a real constant $`\kappa`$, and [V2] $`\kappa\lt 0`$.
* (d) [V2] $`\mathrm{Im}\,x\lt 0`$ on $`|q|=b`$, $`\mathrm{Im}\,q\gt 0`$. More precisely $`\mathrm{Im}\,x(be^{i\phi})=\sin^3\!\phi`$ times a function that is continuous and strictly negative on $`[0,\pi]`$.
* (e) [V2] $`\mathrm{Im}\,x\gt 0`$ on $`|q|=1/b`$, $`\mathrm{Im}\,q\gt 0`$. The coefficient of $`(q-1/b)^{-2}`$ in the Laurent series of $`x`$ at $`1/b`$ is positive.
* (f) [V3] Put $`d=-\lim_{q\to ia}w(q)x(q)`$. Then $`d=2T(B)\gt 0`$ with $`T`$ as in (0.2). $`T`$ is strictly increasing in $`B`$, and the bracket in the denominator of (0.2) is positive.
* (g) $`T(B)\to0`$ as $`B\to2`$ and $`T(B)\to\infty`$ as $`B\to\infty`$. So $`T`$ is a bijection of $`(2,\infty)`$ onto $`(0,\infty)`$.

*How the checks work.* On the curve every quantity is a polynomial $`\mathsf g(A(y),y)`$, $`0\lt y\lt 1`$. The discriminant of $`R`$ in $`A`$ has no root for $`0\lt y\lt 1`$ (Sturm count) and the leading coefficient does not vanish. So the number of real roots is constant, and it is 1 at $`y=\frac12`$. If the resultant in $`A`$ of $`R`$ and $`\mathsf g`$ has no root for $`0\lt y\lt 1`$, then $`\mathsf g(A(y),y)`$ has no zero, so it keeps its sign at $`y=\frac12`$. The latter is found with an isolating interval of width $`10^{-40}`$. Identities modulo (0.1) are divisions with remainder in $`\mathbb Q(y)[A]`$. For (d) and (e) put $`\mathsf X=4\sin^2\phi\in[0,4]`$. The numerator of $`\mathrm{Im}\,x/\sin\phi`$ over $`|\text{denominator}|^2`$ is $`\mathsf X`$ times a quadratic polynomial in $`\mathsf X`$, and all three of its Bernstein coefficients on $`[0,4]`$ have the stated strict sign for all $`0\lt y\lt 1`$. The denominator of $`x`$ has no zero on $`|q|=b`$, and on $`|q|=1/b`$ only at $`q=\pm1/b`$.

*Proof of (g).* At $`B=2`$ (0.1) reads $`20(A-6)(A+2)^2=0`$ [V4]. As $`B\to2`$, $`A(B)\gt B`$ stays bounded, because the leading coefficient of $`R`$ is not 0. So $`A\to6`$, and the bracket in the numerator of (0.2) is bounded while its denominator tends to $`64\sqrt{32}\cdot64\neq0`$ and the factor $`\sqrt{B^2-4}(B-2)`$ tends to 0. Hence $`T\to0`$. As $`B\to\infty`$ let $`\alpha=A/B\gt 1`$. Dividing (0.1) by $`B^6`$ gives $`\alpha^3-3\alpha^2+O(1/B)(1+\alpha^2)=0`$, so $`\alpha\to3`$. This root of the limit equation is simple, so $`\alpha`$ is analytic in $`1/B`$ near 0, and the series [V4] gives $`T/B\to\frac1{36}`$. $`\square`$

Consequences of (c). On $`|q|=1`$, $`q=e^{i\phi}`$, we have $`\hat x=\bar x`$ and $`w=2i\kappa\sin\phi\,\frac{A+2\cos2\phi}{(B-2\cos2\phi)^2}`$. So $`\mathrm{Im}\,x=-\frac12\mathrm{Im}\,w\gt 0`$ for $`0\lt \phi\lt \pi`$, and $`\mathrm{Im}\,x(e^{i\phi})/\sin\phi`$ has a positive limit at $`\phi=0`$, that is $`x'(1)\gt 0`$. The function $`w`$ is regular and zero at $`\pm ia`$. The pole of $`x`$ at $`ia`$ is simple and is really present, because $`d\ne0`$.

Symmetries: $`x`$ is odd with real coefficients, so $`x(-\bar q)=-\overline{x(q)}`$. The reflection $`\mathcal J(q)=1/\bar q`$ maps the upper half plane $`\mathbb H`$ to itself with $`x(\mathcal Jq)=\overline{\hat x(q)}`$, $`\hat x(\mathcal Jq)=\overline{x(q)}`$ and $`w(\mathcal Jq)=-\overline{w(q)}`$.

**Theorem 4.2.** For every $`B\gt 2`$ the curve gives a certificate for $`d=2T(B)`$.

Section 5 proves this. In it $`v=\mathrm{Im}\,x`$ and $`\hat v=\mathrm{Im}\,\hat x`$.

## 5. From the curve to the certificate

### 5.1 The arc $`\Gamma`$

Let $`\mathcal U=\{b\lt |q|\lt 1\}\cap\mathbb H`$. The poles of $`x`$ are $`\pm ia,\pm i/a,\pm1/b`$, and $`a\lt b`$. So $`x`$ is analytic near $`\overline{\mathcal U}`$. The function $`\hat x`$ is analytic near $`\overline{\mathcal U}`$ except for double poles at $`\pm b`$.

*Order at $`b`$.* By 4.1(d) $`\mathrm{Im}\,x(be^{i\phi})`$ behaves like a nonzero multiple of $`\phi^3`$ as $`\phi\to0`$. So $`x-1`$ vanishes at $`b`$ to order exactly 3. Let $`\zeta=\log(q/b)=\xi+i\psi`$. Then $`x=1+c_3\zeta^3+O(\zeta^4)`$ with real coefficients. On $`\xi=0`$, $`v=-c_3\psi^3+\dots\lt 0`$, so $`c_3\gt 0`$.

**Lemma 5.1.** The set $`\{v=0\}\cap\mathcal U`$ is one analytic arc $`\Gamma`$ that joins $`b`$ to $`-b`$. It contains no critical point of $`x`$. It leaves $`b`$ at angle $`60^\circ`$ with the positive real axis. It is symmetric under $`q\mapsto-\bar q`$. Along $`\Gamma`$ from $`b`$ to $`-b`$, $`x`$ decreases strictly from 1 to $`-1`$. Moreover $`x'\gt 0`$ on $`(b,1]`$, $`v\gt 0`$ in $`\mathcal U`$ outside $`\Gamma`$ and $`v\lt 0`$ in $`\mathcal U`$ inside $`\Gamma`$.

*Proof.* On the boundary of $`\mathcal U`$, $`v\gt 0`$ on the open arc $`|q|=1`$, $`v\lt 0`$ on the open arc $`|q|=b`$, and $`v=0`$ on the two real segments. $`v`$ is continuous on $`\overline{\mathcal U}`$. By the maximum principle every component of $`\{v\gt 0\}`$ in $`\mathcal U`$ has a boundary point with $`v\gt 0`$, so it reaches the arc $`|q|=1`$. Near this connected open arc $`v\gt 0`$. So $`\{v\gt 0\}`$ is connected. In the same way $`\{v\lt 0\}`$ is connected.

(i) No critical point of $`x`$ lies on $`\{v=0\}\cap\mathcal U`$. At such a point $`q_0`$ at least four sectors with alternating signs of $`v`$ meet. Join two positive sectors inside $`\{v\gt 0\}`$. This gives a Jordan curve in $`\{v\gt 0\}\cup\{q_0\}`$ that separates two negative sectors. One of them lies in the interior of the curve, which is contained in $`\mathcal U`$. Then $`\{v\lt 0\}`$ is not connected, a contradiction.

(ii) $`x'\gt 0`$ on $`(b,1]`$. We know $`x'(1)\gt 0`$ and $`x'\gt 0`$ just to the right of $`b`$. Suppose $`x'(q_0)=0`$ with $`q_0\in(b,1)`$, of order $`m-1\ge1`$. Above $`q_0`$ there are $`m`$ sectors of alternating sign. If $`m\ge3`$, two sectors of the same sign enclose one of the other sign, and joining them inside their component gives a contradiction as in (i). So every zero is simple and $`x'`$ changes sign there. Then there is an interval $`I\subset(b,1)`$ with $`x'\lt 0`$, so $`v\lt 0`$ just above $`I`$, and there are points of $`(b,1)`$ on both sides of $`I`$ with $`v\gt 0`$ just above them. Join $`I`$ to the arc $`|q|=b`$ inside $`\{v\lt 0\}`$. This crosscut of $`\mathcal U`$ separates the points just above the real axis between $`b`$ and $`I`$ from the arc $`|q|=1`$. So $`\{v\gt 0\}`$ is not connected, a contradiction.

(iii) By (i) $`\{v=0\}\cap\mathcal U`$ is a one-dimensional analytic manifold. By (ii) it does not approach $`(b,1]`$ or, by symmetry, $`[-1,-b)`$. It does not approach the open circular arcs. Near $`b`$ the expansion shows exactly one branch, tangent to angle $`60^\circ`$, in the corner $`0\lt \arg\zeta\lt 90^\circ`$. The same holds at $`-b`$. A closed loop is impossible by the maximum principle. So the set is one arc from $`b`$ to $`-b`$. On it $`x`$ is real with $`x'\neq0`$, so $`x`$ is strictly monotone from $`x(b)=1`$ to $`x(-b)=-1`$. $`\square`$

$`\Gamma`$ meets the imaginary axis exactly once, at $`q=is_0`$ with $`x(is_0)=0`$, since $`x`$ is imaginary on the imaginary axis and vanishes only once on $`\Gamma`$.

**Lemma 5.2.** $`\hat v\lt 0`$ in $`\mathcal U`$.

*Proof.* On $`|q|=1`$, $`\hat v=-v\lt 0`$. On $`|q|=b`$, $`\hat v(be^{i\phi})=\mathrm{Im}\,x(b^{-1}e^{-i\phi})\lt 0`$ by 4.1(e). On the real segments $`\hat v=0`$. Near $`b`$ write $`\hat x=c_2\zeta^{-2}+c_1\zeta^{-1}+O(1)`$, where the $`O(1)`$ term is analytic in $`\zeta`$ with real coefficients, and $`c_2\gt 0`$ by 4.1(e). So

```math
\hat v=-\psi\Big[\frac{2c_2\xi}{|\zeta|^4}+\frac{c_1}{|\zeta|^2}+O(1)\Big]. \tag{5.1}
```

On $`\xi=0`$ this is negative for all small $`\psi\gt 0`$, so $`c_1\ge0`$. Hence $`\hat v\le C\psi`$ near $`b`$ in $`\mathcal U`$ and $`\limsup\hat v\le0`$ at the corner. The same holds at $`-b`$. The maximum principle gives $`\hat v\le0`$, and the strong maximum principle gives $`\hat v\lt 0`$. $`\square`$

Let $`\mathcal U^+`$ be the part of $`\mathcal U`$ outside $`\Gamma`$, where $`v\gt 0`$. Put $`\Gamma'=\mathcal J\Gamma`$ and

```math
\Omega=\mathcal U^+\cup\{|q|=1,\ \mathrm{Im}\,q\gt 0\}\cup\mathcal J\,\mathcal U^+ .
```

$`\Omega`$ is a Jordan domain with boundary $`\Gamma\cup[b,1/b]\cup\Gamma'\cup[-1/b,-b]`$. By the symmetries of $`\mathcal J`$ and Lemma 5.2,

```math
v\gt 0,\qquad\hat v\lt 0\qquad\text{in }\Omega. \tag{5.2}
```

Also $`\hat v\lt 0`$ on $`\Gamma`$ and $`v\gt 0`$ on $`\Gamma'`$. By (5.2) and the Hopf lemma $`x'\gt 0`$ on $`(b,1/b)`$. Then $`\hat x'(q)=-q^{-2}x'(1/q)\lt 0`$ there, and $`w'=\hat x'-x'\lt 0`$ on $`(b,1/b)`$.

### 5.2 The family $`\Gamma_\theta`$

For $`0\lt \theta\lt 1`$ let $`x_\theta=(1-\theta)x+\theta\hat x=x+\theta w`$ and $`h_\theta=\mathrm{Im}\,x_\theta=(1-\theta)v+\theta\hat v`$.

**Lemma 5.3.** For $`0\lt \theta\lt 1`$ the function $`x_\theta`$ has exactly one critical point $`q_\theta`$ in $`(b,1/b)`$. It is a nondegenerate minimum. The set $`\{h_\theta=0\}\cap\Omega`$ is one analytic arc $`\Gamma_\theta`$ from $`q_\theta`$ to $`-q_\theta`$ without critical points of $`x_\theta`$. Along it $`x_\theta`$ decreases strictly from $`X(\theta):=x_\theta(q_\theta)\gt 0`$ to $`-X(\theta)`$.

*Proof.* $`h_\theta=\theta\hat v\lt 0`$ on $`\Gamma`$ and $`h_\theta=(1-\theta)v\gt 0`$ on $`\Gamma'`$. Near $`b`$ inside $`\Omega`$ we have $`\xi\ge c|\zeta|`$, as $`\Gamma`$ is tangent to $`60^\circ`$. There $`0\lt v\le C|\zeta|^2\psi`$, and by (5.1) with $`c_1\geq 0`$

```math
-\hat v\ge c\,\psi\,|\zeta|^{-3}. \tag{5.3}
```

So $`h_\theta\lt 0`$ in $`\Omega`$ near $`b`$. The same holds near $`-b`$. By $`\mathcal J`$, $`h_\theta\gt 0`$ in $`\Omega`$ near $`\pm1/b`$. On the real segments $`h_\theta=0`$. By the maximum principle every component of $`\{h_\theta\lt 0\}`$ in $`\Omega`$ comes near the connected set $`\Gamma\cup\{\pm b\}`$, near which $`h_\theta\lt 0`$. So $`\{h_\theta\lt 0\}`$ is connected. In the same way $`\{h_\theta\gt 0\}`$ is connected. As in the proof of Lemma 5.1 there is no critical point of $`x_\theta`$ on $`\{h_\theta=0\}\cap\Omega`$ and every critical point in $`(b,1/b)`$ is simple. Near $`b`$, $`h_\theta\lt 0`$ above the real axis, so $`x_\theta'\lt 0`$. Near $`1/b`$, $`x_\theta'\gt 0`$. If there were more than one sign change of $`x_\theta'`$ on $`(b,1/b)`$, there would be intervals with signs $`-,+,-,+`$ in this order. Joining the two negative ones inside $`\{h_\theta\lt 0\}`$ encloses the first positive one and separates it from $`\Gamma'`$, a contradiction. So there is one critical point, a nondegenerate minimum. The zero set is a one-dimensional manifold whose only ends are $`q_\theta`$ and $`-q_\theta`$, and it has no closed loops. Near $`q_\theta`$ it leaves vertically and $`x_\theta`$ decreases along it, because $`x_\theta''(q_\theta)\gt 0`$. Oddness gives the value at $`-q_\theta`$ and $`X(\theta)\gt 0`$. $`\square`$

Define on $`\Omega`$

```math
\vartheta=\frac v{v-\hat v}\in(0,1),\qquad\Psi(q)=(\vartheta(q),x_{\vartheta(q)}(q)). \tag{5.4}
```

The equation $`h_\theta(q)=0`$ is $`\theta=\vartheta(q)`$. So $`\Omega`$ is the disjoint union of the $`\Gamma_\theta`$, and by Lemma 5.3 $`\Psi`$ is a bijection from $`\Omega`$ onto $`S=\{0\lt \theta\lt 1,|x|\lt X(\theta)\}`$. The equation $`x(q)+\theta w(q)=x`$ with $`\partial_qx_\theta\ne0`$ on $`\Gamma_\theta`$ defines $`q`$ as a smooth function of $`(\theta,x)\in S`$.

*Boundary behaviour of $`\Psi`$.* The functions $`v/\mathrm{Im}\,q`$ and $`\hat v/\mathrm{Im}\,q`$ are real analytic up to the open real segments, with $`v/\mathrm{Im}\,q\to x'`$ and $`\hat v/\mathrm{Im}\,q\to\hat x'`$. So $`\vartheta`$ extends analytically to $`(b,1/b)`$ with

```math
\vartheta(q)=-\frac{x'(q)}{w'(q)}, \tag{5.5}
```

which means that $`q`$ is the critical point of $`x_{\vartheta(q)}`$. Near $`b`$ in $`\Omega`$, (5.3) and $`v\le C|\zeta|^2\psi`$ give

```math
0\le\vartheta\le C|\zeta|^5,\qquad|w|\le C|\zeta|^{-2},\qquad|x_\vartheta-1|\le C|\zeta|^3. \tag{5.6}
```

So $`\Psi`$ extends continuously to $`\overline\Omega`$ with $`b\mapsto(0,1)`$, and by $`\mathcal J`$ with $`1/b\mapsto(1,1)`$. $`\Gamma`$ goes to $`\{0\}\times(-1,1)`$ and $`\Gamma'`$ to $`\{1\}\times(-1,1)`$ bijectively, and $`(b,1/b)`$ goes to the curve $`x=X(\theta)`$ bijectively. So $`\Psi:\overline\Omega\to\bar S`$ is a homeomorphism, and $`X`$ is continuous on $`[0,1]`$ with $`X(0)=X(1)=1`$.

### 5.3 Definition of the certificate and (C1), (C2), (C3)

On $`S`$ let $`q=\Psi^{-1}(\theta,x)`$ and

```math
u-i\pi d\rho=w(q).
```

By (5.2) $`\rho=(v-\hat v)/(\pi d)\gt 0`$. Symmetry under $`q\mapsto-\bar q`$ gives $`u`$ odd and $`\rho`$ even. Under $`\mathcal J`$, $`x_{1-\theta}(\mathcal Jq)=\overline{x_\theta(q)}`$ and $`w(\mathcal Jq)=-\overline{w(q)}`$, so

```math
\rho(1-\theta,x)=\rho(\theta,x),\qquad u(1-\theta,x)=-u(\theta,x),\qquad X(1-\theta)=X(\theta). \tag{5.7}
```

Differentiating $`x(q)+\theta w(q)=x`$ gives $`\partial_xq=1/x_\theta'`$, $`\partial_\theta q=-w/x_\theta'`$, hence $`w_\theta+ww_x=0`$ as a function on $`S`$. The imaginary part is $`\rho_\theta+(\rho u)_x=0`$. Also $`\partial_\theta w=-\partial_x(\frac12w^2)`$, and $`S`$ is simply connected. So there is a smooth $`\varphi`$ on $`S`$ with

```math
\varphi_x=\mathrm{Re}\,w=u,\qquad\varphi_\theta=-\tfrac12\mathrm{Re}\,w^2=-\tfrac12u^2+\tfrac12\pi^2d^2\rho^2,\qquad\varphi(\tfrac12,0)=0. \tag{5.8}
```

It is even in $`x`$, and (5.7) gives $`\varphi(1-\theta,x)=-\varphi(\theta,x)`$.

*Edge.* $`q_\theta`$ is a smooth function of $`\theta`$, as the minimum is nondegenerate. $`X(\theta)=x_\theta(q_\theta)`$ gives $`V=\dot X=w(q_\theta)`$, which is the boundary value of $`u`$. Differentiating $`x'(q_\theta)+\theta w'(q_\theta)=0`$ gives $`\dot q_\theta=-w'(q_\theta)/x_\theta''(q_\theta)`$. So $`\dot V=w'(q_\theta)\dot q_\theta=-w'(q_\theta)^2/x_\theta''(q_\theta)\lt 0`$. So $`X`$ is concave, and $`X\ge1`$. This is (C1).

For $`\theta\in[\delta,1-\delta]`$ the point $`q`$ stays in a compact part of $`\overline\Omega\setminus\{\pm b,\pm1/b\}`$, so $`u,\rho`$ are continuous up to the edge and $`\rho=0`$ there. Near the edge $`x-X=\frac12x_\theta''(q_\theta)(q-q_\theta)^2(1+O(q-q_\theta))`$ and $`w(q)=w(q_\theta)+w'(q_\theta)(q-q_\theta)+\dots`$ with $`w'(q_\theta)\ne0`$, uniformly in $`\theta\in[\delta,1-\delta]`$. So $`\rho`$ is comparable to $`(X-|x|)^{1/2}`$ and $`|w_x|=|w'/x_\theta'|\le C_\delta(X-|x|)^{-1/2}`$. The mass $`\int_0^X\rho\,dx`$ is constant in $`\theta`$ by the continuity equation, because $`\rho=0`$ at $`X`$ and $`u=0`$ at 0. Its value is 1 by Lemma 5.4 below and (C4). This is (C2).

*Continuity of $`\varphi`$ on $`\bar S`$.* On $`\Omega`$ consider $`\varphi\circ\Psi`$. With $`dx=x_\vartheta'\,dq+w\,d\vartheta`$ along $`\Omega`$,

```math
d(\varphi\circ\Psi)=\mathrm{Re}\big[w\,dx-\tfrac12w^2d\vartheta\big]=\mathrm{Re}\big[w\,x_\vartheta'\,dq+\tfrac12w^2\,d\vartheta\big]. \tag{5.9}
```

Away from the corners $`\pm b,\pm1/b`$ everything on the right is bounded up to the boundary. Near $`b`$: $`v/\psi`$ is real analytic in $`(\xi,\psi)`$ and is $`O(|\zeta|^2)`$ with gradient $`O(|\zeta|)`$. $`(v-\hat v)/\psi`$ is at least $`c|\zeta|^{-3}`$ with gradient $`O(|\zeta|^{-4})`$. So $`|\nabla\vartheta|\le C|\zeta|^4`$. Also $`|w|\le C|\zeta|^{-2}`$ and $`|x_\vartheta'|\le|x'|+\vartheta|w'|\le C(|\zeta|^2+|\zeta|^5|\zeta|^{-3})\le C|\zeta|^2`$. So the right side of (5.9) is $`O(1)|dq|`$, and $`\varphi\circ\Psi`$ is Lipschitz near $`b`$. By $`\mathcal J`$ the same holds at the other corners. So $`\varphi`$ extends continuously to $`\bar S`$. With (5.8) this is (C3).

*(C5).* From $`dx-w\,d\theta=x_\theta'\,dq`$ the area elements satisfy $`|\mathrm{Im}\,w|\,d\theta\,dx=|x_\vartheta'|^2dA(q)`$. So $`\iint_S\rho|w|^2dx\,d\theta=\frac1{\pi d}\int_\Omega|w|^2|x_\vartheta'|^2dA`$. The integrand is bounded near the corners by the estimates above. Since $`\rho^3\le C\rho|w|^2`$ and $`\rho u^2\le\rho|w|^2`$, (C5) holds.

### 5.4 The boundary measure and (C4)

*Density bound.* Near the corner $`b`$, (5.6) gives $`\rho\le C|\zeta|^{-2}`$ and $`|x-1|\le C|\zeta|^3`$. So $`\rho\le C|x-1|^{-2/3}`$. With $`\mathcal J`$ and symmetry, $`\rho(\theta,x)\le C(1+|1-|x||^{-2/3})`$ on $`S`$. For $`|x|\lt 1`$ let $`\rho_0(x)=-\mathrm{Im}\,w(q)/(\pi d)`$ at the point $`q\in\Gamma`$ with $`x(q)=x`$. The function $`w`$ is continuous on $`\Omega\cup\Gamma`$, and $`\Psi`$ is a homeomorphism of $`\Omega\cup\Gamma`$ onto $`S\cup(\{0\}\times(-1,1))`$. So $`\rho`$, extended by $`\rho_0`$ at $`\theta=0`$, is continuous on this set. It is uniformly continuous on each compact set $`\{0\le\theta\le\frac12,\ |x|\le1-\epsilon\}`$, since $`X\ge1`$. Hence $`\rho(\theta,x)\to\rho_0(x)`$ as $`\theta\to0`$, uniformly on $`|x|\le1-\epsilon`$ for each $`\epsilon\gt 0`$. By (5.7) the same holds as $`\theta\to1`$.

**Lemma 5.4.** Let $`\mu`$ be the image of $`\rho_0dx`$ on $`(0,1)`$ under $`x\mapsto r=\sqrt{1-x^2}`$. Then $`\mu`$ is a probability measure with a density $`\mathsf m\in L^{5/4}(0,1)`$. Let $`D_0`$ be the interior of the Jordan curve $`\Gamma\cup\bar\Gamma\cup\{\pm b\}`$. There is a meromorphic function $`r(q)`$ on $`D_0`$ with $`r^2=1-x^2`$, $`r(0)=-1`$, and $`r\gt 0`$ on $`\Gamma\cup\bar\Gamma`$. With $`\mathcal R(z)=\int\frac{d\mu(s)}{z-s}`$,

```math
\mathcal R(r(q))=\frac{r(q)w(q)}{d\,x(q)}\qquad(q\in D_0). \tag{5.10}
```

*Proof.* (i) *Counting.* $`D_0`$ contains $`\{|q|\lt b\}`$, so it contains $`0`$ and $`\pm ia`$, and it contains no other pole of $`x`$. $`x`$ is real with values in $`[-1,1]`$ on $`\partial D_0`$. By the argument principle $`x`$ takes every value outside $`[-1,1]`$ exactly twice in $`D_0`$.

(ii) *$`x\ne\pm1`$ in $`D_0`$.* Suppose $`x(q_1)=1`$, $`q_1\in D_0`$. For small $`\epsilon\gt 0`$ the value $`1+\epsilon`$ is taken near $`q_1`$. It is also taken near $`b`$ at points with $`\arg(q-b)`$ close to $`\pm120^\circ`$, and these are in $`D_0`$, whose boundary leaves $`b`$ at $`\pm60^\circ`$. That makes three, a contradiction. For $`-1`$ use oddness.

(iii) *$`r(q)`$.* The function $`(1-x^2)(q^2+a^2)^2`$ is analytic and has no zero in the simply connected domain $`D_0`$. So $`1-x^2`$ has a meromorphic square root $`r`$ with simple poles at $`\pm ia`$ only. Choose $`r(0)=-1`$. Then $`r(-q)=r(q)`$ and $`r(\bar q)=\overline{r(q)}`$. On the segment from $`0`$ to $`is_0`$ $`x`$ is imaginary, so $`r`$ is real with $`|r|\ge1`$. It changes sign only at the simple pole $`ia`$. So $`r(is_0)=1`$. On $`\Gamma`$, $`r`$ is real and not 0, so $`r\gt 0`$ on $`\Gamma`$, and by conjugation on $`\bar\Gamma`$.

(iv) *Zeros of $`x`$.* For small $`\epsilon\gt 0`$ the value $`-i\epsilon`$ is taken once near $`is_0`$ in $`D_0`$, because $`v\lt 0`$ on the side of $`\Gamma`$ in $`D_0`$ and $`x'(is_0)\neq0`$. It is not taken near $`-is_0`$ in $`D_0`$. So by (i) the zeros of $`x`$ in $`D_0`$ have total multiplicity 1. So $`q=0`$ is the only zero and it is simple.

(v) *$`r`$ is two to one.* $`r`$ has two simple poles in $`D_0`$ and $`r(\partial D_0)=[0,1]`$. So each value outside $`[0,1]`$ is taken exactly twice, by $`q`$ and $`-q`$ (once with multiplicity 2 for $`r=-1`$, $`q=0`$). The value 0 is not taken in $`D_0`$ by (ii). The value 1 would need $`x=0`$, so by (iv) $`q=0`$, where $`r=-1`$. Suppose that a value $`r_1\in(0,1)`$ is taken at $`q_1\in D_0`$. Then $`q_1\ne0`$, and $`r(-q_1)=r_1`$ too. By the open mapping theorem all values near $`r_1`$ are taken near $`q_1`$ and also near $`-q_1`$. Let $`q_2\in\Gamma`$ be the point with $`r(q_2)=r_1`$ and $`x(q_2)=\sqrt{1-r_1^2}\ne0`$. There $`r'=-xx'/r\ne0`$, so $`r`$ maps the part of a small disc around $`q_2`$ that lies in $`D_0`$ onto a set that contains all values near $`r_1`$ on one side of the real axis. These values are taken at three different points of $`D_0`$ at least, a contradiction.

(vi) *The function.* $`\mathcal R_0(q)=\frac{rw}{dx}`$ is even. It is analytic in $`D_0`$: $`w`$ is analytic in $`D_0`$ by 4.1(c), $`x`$ vanishes only at 0 to first order and $`w(0)=0`$, and $`r/x`$ is regular at $`\pm ia`$. So $`\mathcal R_0`$ is an analytic function $`\mathcal R_1`$ of $`r\in\hat{\mathbb C}\setminus[0,1]`$ (the point $`r=-1`$ is removable). At $`q\to ia`$: $`r^2/x^2\to-1`$ and $`wx\to-d`$, so $`r\mathcal R_0=\frac{r^2}{x^2}\cdot\frac{wx}d\to1`$. So $`\mathcal R_1(r)\sim1/r`$ at infinity.

(vii) *Boundary values.* As $`r\to r_1\in(0,1)`$ from one side, $`q`$ tends to a point of $`\Gamma`$ or $`\bar\Gamma`$, and $`\mathcal R_1\to\frac{r_1w}{dx}`$. Its imaginary part is $`\mp\pi\rho_0(x)r_1/x`$ with $`x=\sqrt{1-r_1^2}`$, one sign on each side, with a sign that does not depend on $`r_1`$. Near $`r=0`$: $`|w|\le C|\zeta|^{-2}`$ and $`r^2=1-x^2`$ is comparable to $`|\zeta|^3`$, so $`|\mathcal R_1|\le C|r|^{-1/3}`$. Near $`r=1`$: $`|\mathcal R_1|\le C/|x|\le C|1-r|^{-1/2}`$. These singularities are integrable, so Cauchy's formula gives $`\mathcal R_1(z)=\int_0^1\frac{\mathsf m(s)ds}{z-s}`$ with $`\mathsf m(s)=\pm\rho_0(x)s/x`$. As $`z\mathcal R_1\to1`$, the sign is $`+`$ and $`\int\mathsf m=1`$. Because $`dx=-\frac rx\,dr`$, $`\mathsf m(r)dr`$ is the image of $`\rho_0dx`$. The two bounds give $`\mathsf m\in L^{5/4}`$. $`\square`$

*(3.1).* By (5.8) and continuity, $`\partial_x\varphi(0,x)=\mathrm{Re}\,w`$ on $`\Gamma`$ for $`|x|\lt 1`$. By (5.10) the principal value $`G'(r)=\mathrm{Re}\,\mathcal R`$ on $`(0,1)`$ is $`\frac{r\,\mathrm{Re}\,w}{dx}`$. So $`\frac d{dx}G(\sqrt{1-x^2})=-\frac xrG'(r)=-\frac1d\partial_x\varphi(0,x)`$ for $`0\lt x\lt 1`$. $`G`$ is continuous on $`[0,1]`$, as $`\mathsf m\in L^{5/4}`$. So $`\varphi(0,x)=-dG(r)+dc_0`$ on $`[-1,1]`$. By $`\varphi(1,x)=-\varphi(0,x)`$ the second formula holds with $`c_1=-c_0`$. This is (C4), and Theorem 4.2 is proved. $`\square`$

With Lemma 4.1(g), Theorem 3.4 and Proposition 1.5: **for every $`\tau\gt 0`$ the limit exists and equals $`g-\lambda/2`$ for the certificate with $`T(B)=\tau^2`$.**

## 6. Closed form

Since $`g=\int\log(1+s)d\mu=G(-1)`$ and $`\lambda=c_0-c_1=2G(1)+\frac{\varphi(0,0)-\varphi(1,0)}d`$ (take $`x=0`$, $`r=1`$ in (3.1)),

```math
D(\tau)=G(-1)-G(1)+\frac{\varphi(1,0)-\varphi(0,0)}{2d}=\int\log\frac{1+s}{1-s}\,d\mu(s)+\frac{\pi^2\tau^2}2\int_0^1\rho(\theta,0)^2d\theta. \tag{6.1}
```

Let $`\mathcal K`$ be an antiderivative of $`\hat x\,x'`$. Its derivative is odd in $`q`$. The residue of $`\hat x\,dx`$ at $`ia`$ equals that of $`w\,dx`$, as $`x\,dx`$ is exact. Since $`w\sim-d/x`$, this residue is $`d`$. By oddness it is $`d`$ at $`-ia`$ too. At $`\pm b`$, $`\hat x`$ has a double pole and $`x'`$ a double zero, so $`\hat xx'`$ is regular. The identity $`\hat x\,dx=d(x\hat x)-x\,d\hat x`$ and the substitution $`q\to1/q`$, which exchanges $`\hat x\,dx`$ and $`x\,d\hat x`$, show that the residues at $`\pm i/a`$ are $`-d`$ and those at $`\pm1/b`$ are 0. At $`q=\infty`$ the form is regular. So

```math
\mathcal K(q)=\mathcal K_r(q)+d\log\Big|\frac{q^2+a^2}{q^2+a^{-2}}\Big|,\qquad\mathcal K_r\text{ rational and even},\quad\mathcal K_r(\infty)=0, \tag{6.2}
```

where on the imaginary axis real logarithms are used. (All residues are real, so the real part of the antiderivative is single valued.)

*First term.* In $`D_0`$, $`dG(r(q))=\mathrm{Re}\,\mathcal R\,dr=\mathrm{Re}\frac{rw}{dx}\cdot\frac{-x\,dx}r=-\frac1d\mathrm{Re}(w\,dx)`$. So $`G(r(q))+\frac1d\mathrm{Re}(\mathcal K-\frac12x^2)`$ is constant on the connected set $`D_0\setminus\{\pm ia\}`$. Since $`r(0)=-1`$, $`r(is_0)=1`$ and $`x(0)=x(is_0)=0`$, $`G(-1)-G(1)=\frac1d[\mathcal K(is_0)-\mathcal K(0)]`$.

*Second term.* $`\Psi^{-1}(\theta,0)`$ runs on the imaginary axis from $`is_0`$ to $`i/s_0`$. There $`w`$ is imaginary and $`\theta=-x/w`$. By (5.8)

```math
\varphi(1,0)-\varphi(0,0)=\int-\tfrac12w^2d\theta=\Big[\tfrac12wx\Big]-\int x\,dw=\Big[\tfrac12wx+\tfrac12x^2\Big]-\int x\,d\hat x=-\int x\,d\hat x=\int\hat x\,dx .
```

Here $`wx+x^2=x\hat x`$ is zero at both ends. The result is $`\mathcal K(i/s_0)-\mathcal K(is_0)`$. The path does not meet a pole, because $`a\lt s_0`$.

*Sum.* $`D=\frac1{2d}[\mathcal K(is_0)+\mathcal K(i/s_0)]-\frac1d\mathcal K(0)`$. The derivative of $`\mathcal K(q)+\mathcal K(1/q)-x\hat x`$ is 0. At $`q\to0`$ its value is $`\mathcal K(0)+0-0`$. $`\mathcal K`$ is even, so $`\mathcal K(i/s_0)=\mathcal K(1/(is_0))`$, and $`x\hat x=0`$ at $`is_0`$. Hence $`\mathcal K(is_0)+\mathcal K(i/s_0)=\mathcal K(0)`$ and

```math
D(\tau)=-\frac{\mathcal K(0)}{2d}=2\log\frac1a-\frac{\mathcal K_r(0)}{4T}. \tag{6.3}
```

The point $`s_0`$ has dropped out. Finally $`2\log\frac1a=\operatorname{arcosh}\frac A2`$. The rational function $`\mathcal K_r`$ is given in `curve.json` as $`\mathcal K_r=\mathcal N^{-2}\,\mathsf U(p)/[(p^2+Ap+1)^2(p-1/y)^3]`$, $`p=q^2`$, with $`\deg\mathsf U\le6`$. [V3] checks the identity $`\mathcal K'=\hat xx'`$ in the variable $`p`$, that $`2T`$ in (0.2) is the coefficient of the logarithm, and that $`-\mathcal K_r(0)/(4T)`$ equals the algebraic term of (0.3) modulo (0.1). This proves part 2 of the Theorem.

## 7. The two ends

At $`B=2`$ the root $`A=6`$ of (0.1) is simple, so $`A`$ is analytic in $`\epsilon=B-2`$ near $`0`$. The exact series [V4] are $`T=\frac{\sqrt2}{160}\epsilon^{7/2}(1+O(\epsilon))`$ and $`D=\log(3+\sqrt8)+\frac{7\sqrt2}{40}\epsilon+O(\epsilon^2)`$. Eliminating $`\epsilon=(80\sqrt2\,\tau^2)^{2/7}(1+o(1))`$ gives the law in part 3. At $`B=\infty`$, $`A/B`$ is analytic in $`1/B`$ with value 3. The exact series [V4] give $`D-\log T=\log108-1+\frac{16}3B^{-1}+O(B^{-2})`$ and $`T=\frac B{36}+O(B^{-1})`$. So $`D=2\log\tau+\log108-1+\frac4{27}\tau^{-2}+O(\tau^{-4})`$. $`\square`$

## 8. Numbers

Interval arithmetic [V5] gives

* $`D(1/2)\in[2.835828818008,\ 2.835828818009]`$
* $`D(1)\in[3.828443764346,\ 3.828443764347]`$
* $`D(2)\in[5.105373831240,\ 5.105373831241]`$

## 9. Numerical tests

These tests are not part of the proof. They compare its intermediate statements with direct computation.

* Inequality (3.6) was evaluated with the certificate itself for $`N=1,2,3`$ and $`\tau^2=\frac14,1,4`$ (`src/lower_bound_test.py`). It holds in all 12 cases. At $`\tau=1`$, $`N=3`$ and $`\delta=10^{-3}`$ the two sides differ by $`0.15N^2`$ or less, so the inequality is not far from equality.
* The constant $`J(1)`$ of Proposition 3.3, extrapolated to $`\delta=0`$, agrees with $`\log Z_n(0)/n^2`$, extrapolated from exact determinants with $`n\le40`$, within $`5\cdot10^{-3}`$ at $`\tau^2=\frac14,1,4`$ (`runs/lower_bound_test.txt`).
* Formula (6.1) was evaluated by quadrature along the curve, without the algebra of Section 6. It agrees with (0.3) within $`10^{-10}`$ at $`\tau=\frac12,1,2`$, and the density of Lemma 5.4 has mass 1 to the same accuracy (claim 6 of the program).

## 10. What is used and what stays open

Only the hypotheses of the question are used: $`\tau\gt 0`$ fixed, $`0\lt i\lt \pi/2`$ fixed, natural logarithms, the full line. The convergence rate is not quantified. The finite rates suggest an expansion of $`-\frac1n\log m_n(\tau/\sqrt n)`$ in powers of $`1/n`$, but this is only seen in numbers. The case where $`\tau`$ depends on $`L`$ is not treated.
