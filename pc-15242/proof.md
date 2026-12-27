# The bulk moment constant of the Gaussian beta ensemble

## 1. Statement

Let $`\beta\gt 0`$. The Gaussian ensemble G(N) has density proportional to $`\exp(-\beta N\sum x_j^2)\prod_{i\lt j}|x_i-x_j|^\beta`$ on $`\mathbb{R}^N`$. Fix $`0\lt |z|\lt 1`$ and put

- $`\Phi_N(z)=(2N/\pi)^{1/4}(2\sqrt N)^N e^{-Nz^2}\prod_j(z-x_j)/\sqrt{N!}`$,
- $`\rho=(2/\pi)\sqrt{1-z^2}`$, $`m=2/(\pi\sqrt{1-z^2})`$, $`c=1/2-1/\beta`$, $`r=\gamma^2/(2\beta)`$,
- $`A_\beta(\gamma)=\lim_{N\to\infty}N^{-r}\,\mathbb{E}\prod_j|1-e^{i\theta_j}|^\gamma`$, where the $`\theta_j`$ are the angles of the circular $`\beta`$ ensemble.

By the Morris integral, with $`b=\beta/2`$,

```math
A_\beta(\gamma)=\lim_{N\to\infty}N^{-r}\prod_{j=0}^{N-1}\frac{\Gamma(1+bj)\,\Gamma(1+\gamma+bj)}{\Gamma(1+\gamma/2+bj)^2}.\qquad(1.1)
```

The limit exists and is positive, because the logarithm of the factor with index $`j\ge1`$ is $`\gamma^2/(4bj)+O(j^{-2})`$ and $`\gamma^2/(4b)=r`$.

**Theorem 1.** Assume (FH), stated below. For every $`\beta\gt 0`$, every real $`\gamma\gt 0`$ and every fixed $`z`$ with $`0\lt |z|\lt 1`$,

```math
\lim_{N\to\infty}\frac{\mathbb{E}|\Phi_N(z)|^\gamma}{(N\rho)^r\,m^{\gamma c}}=K_\beta(\gamma):=\pi^{r-\gamma/2}\left(\frac4\pi\right)^{-\gamma c}A_\beta(\gamma).
```

The limit exists, it does not depend on $`z`$, and it has the value proposed in the question.

**Results of others that the proof uses.**

- (BNR) Bourgade, Nikeghbali, Rouault, arXiv:0804.4512, Theorem 3.2: independence and laws of the deformed Verblunsky coefficients of the circular Jacobi ensemble.
- (FH) arXiv:2611.02205, Theorem A, for two fixed distinct points and two positive exponents. This is an unrefereed preprint of November 2026 by Chhaibi, Méliot, Najnudel and Nikeghbali. Its proof was not checked here. It enters through Lemma 3 only, and both the existence of the limit and its value depend on it.
- (EV) The asymptotics of the moments of order $`\gamma=2`$ and $`\gamma=4`$ in the Gaussian ensemble. We use them as stated in (1.16) and (1.17) of arXiv:2502.07142 and proved there with an error bound (Propositions 2.1 and 3.1). That paper credits the asymptotics to Desrosiers and Liu, whose original paper was not opened.

Everything else is proved below.

**Idea.** A circular Jacobi ensemble has a weight $`|1-e^{i\theta}|^{2\delta}`$. For $`\delta\to\infty`$ at fixed size it becomes the Gaussian ensemble. For size $`n\to\infty`$ at fixed $`\delta`$ it becomes a circular ensemble with two root singularities, where (FH) applies. For all sizes the characteristic polynomial comes from one and the same Markov chain of random $`2\times2`$ matrices. We show that between size $`N`$ and any larger size $`n`$ the logarithm of the moment changes by $`A\gamma+B\gamma^2+o(1)`$, uniformly in $`\delta`$, with $`A,B`$ free of $`\gamma`$. The two unknown numbers are then removed with $`\gamma=2`$ and $`\gamma=4`$.

## 2. Circular Jacobi ensemble and its chain

CJ(n,δ), $`\delta\gt 0`$: angles with density proportional to $`\prod_j|1-e^{i\theta_j}|^{2\delta}\prod_{i\lt j}|e^{i\theta_i}-e^{i\theta_j}|^\beta`$. Put $`\Phi_n(w)=\prod_j(w-e^{i\theta_j})`$, $`w=e^{i\omega}`$, $`h=\omega/2`$.

**Lemma 1 (chain).** Let $`m_j=bj`$. Let $`\psi_j`$, $`U_j`$ ($`j\ge0`$) be independent, where $`\psi_j\in(-\pi/2,\pi/2)`$ has density proportional to $`\cos^{2m_j+2\delta}\psi`$, $`U_0=1`$, and $`U_j\sim\mathrm{Beta}(m_j+2\delta+1,m_j)`$ for $`j\ge1`$. Put

```math
B_j=\begin{pmatrix}2\cos\psi_j\,U_j&0\\-2\sin\psi_j&2\cos\psi_j\,(1-U_j)\end{pmatrix},\quad R(h)=\begin{pmatrix}\cos h&-\sin h\\ \sin h&\cos h\end{pmatrix},\quad x_0=(1/2,0)^T,\quad x_{j+1}=R(h)B_jx_j.
```

Write $`x_n=(p_n,q_n)^T`$. Then for each $`n\ge1`$ the variable $`|\Phi_n(w)|`$ under CJ(n,δ) has the law of $`2|p_n|`$. The chain does not depend on $`n`$.

*Proof.* Let $`\alpha_k`$ be the Verblunsky coefficients, $`\Phi_{k+1}=w\Phi_k-\bar\alpha_k\Phi_k^*`$ and $`\Phi_{k+1}^*=\Phi_k^*-\alpha_kw\Phi_k`$. Put $`b_k=\Phi_k(1)/\Phi_k^*(1)`$. Since $`\Phi^*_k(1)=\overline{\Phi_k(1)}`$, $`|b_k|=1`$. Put $`g_k=\bar\alpha_k/b_k`$ (the deformed coefficient, so $`\Phi_{k+1}(1)=\Phi_k(1)(1-g_k)`$) and $`\Psi_k=b_k\Phi_k^*(w)`$. Then $`b_{k+1}=b_kq`$ with $`q=(1-g_k)/(1-\bar g_k)`$, and $`\alpha_kb_k=\bar g_k`$, hence

```math
\begin{pmatrix}\Phi_{k+1}\\\Psi_{k+1}\end{pmatrix}=M(g_k)\begin{pmatrix}w&0\\0&1\end{pmatrix}\begin{pmatrix}\Phi_k\\\Psi_k\end{pmatrix},\qquad M(g)=\begin{pmatrix}1&-g\\-\bar gq&q\end{pmatrix},\qquad \Phi_0=\Psi_0=1.
```

By (BNR) the $`g_k`$ are independent. With $`j=n-1-k`$ the density of $`g_k`$ is proportional to $`(1-|g|^2)^{bj-1}|1-g|^{2\delta}`$ on the unit disc for $`j\ge1`$ and to $`|1-g|^{2\delta}`$ on the unit circle for $`j=0`$. So the law depends on $`j`$ only. Rename the coefficient with index $`j`$ as $`g^{(j)}`$ and read the product from the left: $`v_0=(1,0)`$, $`v_{j+1}=v_jM(g^{(j)})\mathrm{diag}(w,1)`$. Then $`\Phi_n(w)=v_n(1,1)^T`$.

Write $`1-g=Ye^{i\psi}`$ with $`Y\gt 0`$, $`|\psi|\lt \pi/2`$. Then $`q=e^{2i\psi}`$. For $`j=0`$ we have $`|g|=1`$, so $`Y=2\cos\psi`$ and $`g=-e^{2i\psi}`$, and $`v_1=(w,-g)=(e^{2ih},e^{2i\psi})`$, which is a unimodular multiple of $`(\xi,\bar\xi)`$ with $`\xi=e^{i(h-\psi)}`$. This is $`p+iq`$ for $`(p,q)^T=R(h)B_0(1/2,0)^T`$. Now suppose $`v_j`$ is a unimodular multiple of $`(\xi,\bar\xi)`$, $`\xi=p+iq`$. Multiplying $`(\xi,\bar\xi)M(g)\mathrm{diag}(w,1)`$ by $`(we^{2i\psi})^{-1/2}`$ gives $`(\xi',\bar\xi')`$ with

```math
\xi'=e^{ih}\left(e^{-i\psi}\xi-\bar ge^{i\psi}\bar\xi\right)=e^{ih}\left(2i\,\mathrm{Im}(e^{-i\psi}\xi)+Y\bar\xi\right),
```

because $`\bar g=1-Ye^{-i\psi}`$. The bracket has real part $`Yp`$ and imaginary part $`-2\sin\psi\,p+(2\cos\psi-Y)q`$. So $`x_{j+1}=R(h)B_jx_j`$ with $`Y=2\cos\psi\,U`$. Also $`|v_n(1,1)^T|=2|\mathrm{Re}\,\xi_n|=2|p_n|`$.

Law of $`(U,\psi)`$ for $`j\ge1`$: $`1-|g|^2=Y(2\cos\psi-Y)`$ and $`d^2g=Y\,dY\,d\psi`$. With $`Y=2\cos\psi\,U`$ the density becomes proportional to $`(\cos\psi)^{2m_j+2\delta}\,U^{m_j+2\delta}(1-U)^{m_j-1}`$. For $`j=0`$ the density of $`\psi`$ is proportional to $`\cos^{2\delta}\psi`$. $`\square`$

**Lemma 2 (Gaussian limit).** Fix $`N`$, $`0\lt z\lt 1`$, $`\gamma\gt 0`$. Let $`s=\sqrt{4\beta N/\delta}`$ and $`\omega=\pi-zs`$. Then
$`s^{-\gamma N}\,\mathbb{E}_{CJ(N,\delta)}|\Phi_N(e^{i\omega})|^\gamma\to\mathbb{E}_{G(N)}\prod_j|z-x_j|^\gamma`$ as $`\delta\to\infty`$.

*Proof.* Put $`\theta_j=\pi+sx_j`$, $`|x_j|\lt \pi/s`$. Then $`|1-e^{i\theta_j}|^{2\delta}=2^{2\delta}\cos^{2\delta}(sx_j/2)`$. Since $`\cos t\le e^{-t^2/2}`$ for $`|t|\lt \pi/2`$, $`\cos^{2\delta}(sx/2)\le e^{-\delta s^2x^2/4}=e^{-\beta Nx^2}`$, and the left side converges to the right side as $`\delta\to\infty`$. Further $`s^{-1}|e^{i\theta_i}-e^{i\theta_j}|=2s^{-1}|\sin(s(x_i-x_j)/2)|`$ is at most $`|x_i-x_j|`$ and converges to it. In the same way $`s^{-1}|e^{i\omega}-e^{i\theta_j}|`$ is at most $`|z+x_j|`$ and converges to it. Dominated convergence in numerator and denominator gives the limit $`\mathbb{E}\prod_j|z+x_j|^\gamma`$, and the law of $`(x_j)`$ is symmetric. $`\square`$

**Lemma 3 (large size).** Fix $`\delta\gt 0`$, $`w\ne1`$, $`\gamma\gt 0`$. As $`n\to\infty`$,
$`\mathbb{E}_{CJ(n,\delta)}|\Phi_n(w)|^\gamma=n^{r}A_\beta(\gamma)\,|1-w|^{-2\delta\gamma/\beta}(1+o(1))`$.

*Proof.* The left side is $`\mathbb{E}|\Phi_n(1)|^{2\delta}|\Phi_n(w)|^\gamma/\mathbb{E}|\Phi_n(1)|^{2\delta}`$ with expectations in the circular ensemble. Apply (FH) with exponents $`(2\delta,\gamma)`$ at the points $`1,w`$, and divide by the one point asymptotics. $`\square`$

The law of G(N) is symmetric, so from now on $`0\lt z\lt 1`$. We always use $`s=\sqrt{4\beta N/\delta}`$, $`\omega=\pi-zs`$, and $`\delta`$ so large that $`zs\le\pi/2`$. Then $`\cos h=\sin(zs/2)\gt 0`$ and $`S:=\sin h=\cos(zs/2)\ge1/\sqrt2`$.

## 3. The elliptic frame

For $`m\gt 0`$ put $`A=m+2\delta+1`$ and

```math
u=\frac{A}{A+m},\quad 1-u=\frac{m}{A+m},\quad \sigma=2\sqrt{u(1-u)}=\frac{2\sqrt{mA}}{A+m},\quad \tau=\sqrt{u/(1-u)}=\sqrt{A/m},\quad \cos\theta=\frac{\cos h}{\sigma}.
```

A subscript $`j`$ means $`m=m_j=bj`$. Note $`u_j=\mathbb{E}U_j\ge1/2`$, $`\sigma\tau=2u`$, $`\sigma/\tau=2(1-u)`$, $`\tau+1/\tau=2/\sigma`$, and $`\sigma^2=1-((2\delta+1)/(2m+2\delta+1))^2`$ increases with $`m`$.

Fix $`\varepsilon`$ with $`0\lt \varepsilon\lt z^{-2}-1`$ and put $`n_1=\lceil(1+\varepsilon)z^2N\rceil`$. We take $`N`$ so large that $`n_1\lt N`$.

**Lemma 4.** For each $`N`$ there is $`\delta_0(N,\varepsilon)`$ such that for $`\delta\ge\delta_0`$ and all real $`m\ge bn_1`$ we have $`0\lt \cos\theta\le(1+\varepsilon/2)^{-1/2}`$, so $`\theta\in(0,\pi/2)`$ is defined and $`\sin\theta\ge s_\varepsilon\gt 0`$. Moreover $`\cos\theta_j\ge(2z/\pi)\sqrt{N/j}`$ for all $`j\ge n_1`$. For fixed $`N`$ and $`j\ge n_1`$, $`\cos^2\theta_j\to z^2N/j`$ as $`\delta\to\infty`$.

*Proof.* As $`\delta\to\infty`$ with $`N,j`$ fixed, $`\sin^2(zs/2)\sim z^2\beta N/\delta`$ and $`\sigma_j^2\sim4m_j/(2\delta)=\beta j/\delta`$. This gives the last claim. At $`j=n_1`$ the limit is $`z^2N/n_1\le1/(1+\varepsilon)`$. Since $`\sigma`$ increases with $`m`$, the first claim follows from its validity at $`m=bn_1`$. For the lower bound, $`\sin t\ge2t/\pi`$ on $`[0,\pi/2]`$ gives $`\cos h\ge zs/\pi=(2z/\pi)\sqrt{\beta N/\delta}`$. Also $`1-y^2\le2(1-y)`$ gives $`\sigma_j^2\le4m_j/(2m_j+2\delta+1)\le2m_j/\delta=\beta j/\delta`$. $`\square`$

**Conventions.** From now on $`\delta\ge\delta_0(N,\varepsilon)`$ and $`j\ge n_1`$. $`C`$ denotes constants that depend only on $`\beta,z,\gamma,\varepsilon`$ and on a Fourier index $`k`$, never on $`N,\delta,j,n`$. For real $`a`$ let $`\mathcal{S}^{-a}`$ be the set of functions $`f`$ of $`m\ge bn_1`$ (depending also on $`N,\delta`$) with $`|f^{(i)}(m)|\le Cm^{-a-i}`$ for $`i=0,1,2`$. We write $`f\in\mathcal{S}^{-a}`$ also for the sequence $`f(m_j)`$. Then $`\mathcal{S}^{-a}\mathcal{S}^{-a'}\subset\mathcal{S}^{-a-a'}`$, a smooth function of bounded $`\mathcal{S}^0`$ arguments (in a fixed compact set of its domain) is in $`\mathcal{S}^0`$, and $`f\in\mathcal{S}^{-a}`$ gives $`|f(m_{j+1})-f(m_j)|\le Cj^{-a-1}`$.

*Product rule for sizes.* Let $`f`$ be a constant times a product of real powers (from a fixed finite list) of linear functions $`m+c`$ or $`2m+c`$ with $`c\ge0`$. Each factor $`L`$ has $`|L'/L|\le1/m`$ and $`|(L'/L)'|\le1/m^2`$. Hence $`|f^{(i)}|\le C|f|m^{-i}`$ for $`i\le2`$. So $`f\in\mathcal{S}^{-a}`$ as soon as $`|f|\le Cm^{-a}`$. This applies to $`\sigma,\tau,\cos\theta`$ and to the moments below. In particular, using $`\sin\theta\ge s_\varepsilon`$,

```math
|\theta_{j+1}-\theta_j|\le C|\cos\theta_{j+1}-\cos\theta_j|\le C\cos\theta_j/j,\qquad \cos\theta_{j+1}\ge C^{-1}\cos\theta_j.\qquad(3.1)
```

**Frame.** Write $`x_j=\mathrm{diag}(1,\tau_j)\hat x_j`$. With $`c_j=\cos\psi_j`$ and

```math
\zeta_1=\frac{U_j}{u_j}-1,\quad\zeta_2=\frac{1-U_j}{1-u_j}-1,\quad\zeta_3=-\frac{2\sin\psi_j}{\sigma_j},\quad I+Z_j=\begin{pmatrix}c_j(1+\zeta_1)&0\\\zeta_3&c_j(1+\zeta_2)\end{pmatrix},
```

we get $`B_jx_j=\sigma_j\,\mathrm{diag}(\tau_j,1)(I+Z_j)\hat x_j`$, and therefore

```math
\hat x_{j+1}=\sigma_j\Lambda_jN_j(I+Z_j)\hat x_j,\qquad N_j=\begin{pmatrix}\tau_j\cos h&-S\\S&\cos h/\tau_j\end{pmatrix},\qquad\Lambda_j=\mathrm{diag}(1,\tau_j/\tau_{j+1}).\qquad(3.2)
```

$`N_j`$ has determinant 1 and trace $`\cos h(\tau_j+1/\tau_j)=2\cos\theta_j`$. Its diagonal entries are positive with sum less than 2, so $`N_j`$ is bounded, and its entries are in $`\mathcal{S}^0`$. Put

```math
a_j=\frac{\cos h/\tau_j-e^{i\theta_j}}{S},\qquad\ell_j(p,\hat q)=a_jp+\hat q\in\mathbb{C}.
```

The row vector $`(a_j,1)`$ is a left eigenvector of $`N_j`$ for $`e^{i\theta_j}`$: the second coordinate of $`(a_j,1)N_j`$ is $`-a_jS+\cos h/\tau_j=e^{i\theta_j}`$, and the first one is $`a_je^{i\theta_j}`$ since the characteristic equation holds. Here $`a_j\in\mathcal{S}^0`$ and $`\mathrm{Im}\,a_j=-\sin\theta_j/S`$, so $`\ell_j:\mathbb{R}^2\to\mathbb{C}`$ and its inverse are bounded by $`C`$. In particular $`p=-(S/\sin\theta_j)\,\mathrm{Im}\,\ell_j(p,\hat q)`$.

Put $`y_j=\ell_j(\hat x_j)`$. From (3.2), $`\ell_{j+1}\Lambda_jN_j(I+Z_j)=e^{i\theta_j}\ell_j(I+Z_j)+(\ell_{j+1}\Lambda_j-\ell_j)N_j(I+Z_j)`$. The row vector $`\ell_{j+1}\Lambda_j-\ell_j=(a_{j+1}-a_j,\ \tau_j/\tau_{j+1}-1)`$ has size $`O(1/j)`$ and variation $`O(1/j^2)`$ in $`j`$, since $`a`$ and $`\log\tau`$ have derivatives bounded by $`C/m`$ and second derivatives bounded by $`C/m^2`$. Every real linear map $`\mathbb{C}\to\mathbb{C}`$ has the form $`y\mapsto\mu y+\nu\bar y`$. Hence

```math
y_{j+1}=\sigma_je^{i\theta_j}\left(y_j+\mu_jy_j+\nu_j\bar y_j\right),\qquad(3.3)
```

where $`(\mu_j,\nu_j)`$ is independent of $`y_j`$ and is a sum of three terms: a linear form in the entries of $`Z_j`$ with coefficients in $`\mathcal{S}^0`$, a deterministic term of size $`O(1/j)`$ and variation $`O(1/j^2)`$, and a linear form in $`Z_j`$ with coefficients $`O(1/j)`$.

**Lemma 5 (noise).** For every $`q\ge1`$, $`\mathbb{E}\|Z_j\|^q\le C_qj^{-q/2}`$. The entries of $`\mathbb{E}Z_j`$ are elements of $`\mathcal{S}^{-1}`$ plus $`O(j^{-2})`$. The second moments of the entries of $`Z_j`$ are elements of $`\mathcal{S}^{-1}`$ plus $`O(j^{-3/2})`$. The entry $`\zeta_3`$ is odd under $`\psi_j\to-\psi_j`$, and the other entries are even. Finally $`\mathbb{E}\zeta_3^2\ge1/(\beta j)`$.

*Proof.* Write $`m=m_j`$, $`A=m+2\delta+1`$. Let $`G_m`$ and $`G_A`$ be independent Gamma variables with these parameters. $`1-U`$ has the law of $`G_m/(G_m+G_A)`$, which is independent of $`G_m+G_A`$. So $`G_m/m=(1+\zeta_2)G'`$, with $`G'=(G_m+G_A)/(m+A)`$ independent of $`\zeta_2`$ and of mean 1. By Jensen's inequality, conditionally on $`\zeta_2`$, $`\mathbb{E}|\zeta_2|^q\le\mathbb{E}|G_m/m-1|^q`$. For even $`q`$ the central moment $`\mathbb{E}(G_m-m)^q`$ is a polynomial in $`m`$ of degree $`q/2`$ without constant term, because all cumulants are multiples of $`m`$. As $`m\ge b`$, $`\mathbb{E}|\zeta_2|^q\le C_qm^{-q/2}`$, first for even $`q`$ and then for all $`q\ge1`$. Since $`u\zeta_1=-(1-u)\zeta_2`$ and $`u\ge1/2`$, $`|\zeta_1|\le|\zeta_2|`$.

For $`\psi`$ with density proportional to $`\cos^\nu\psi`$, $`\nu=2m+2\delta`$, and integer $`i\ge1`$, $`\mathbb{E}\sin^{2i}\psi=\prod_{l=0}^{i-1}\frac{1+2l}{\nu+2+2l}\le C_i(\nu+2)^{-i}`$. Also

```math
\frac{4}{(\nu+2)\sigma^2}=\frac{(A+m)^2}{(A+m+1)\,mA},\qquad\frac1{2m}\le\frac{A+m}{2mA}\le\frac{(A+m)^2}{(A+m+1)mA}\le\frac{A+m}{mA}\le\frac2m.\qquad(3.4)
```

Hence $`\mathbb{E}\zeta_3^{2i}\le C_im^{-i}`$, and $`\mathbb{E}\zeta_3^2`$ equals the first expression in (3.4), which is at least $`1/(2m)=1/(\beta j)`$. Next $`0\le1-\cos\psi\le\sin^2\psi`$, so $`\mathbb{E}|1-c_j|^q\le C_q(\nu+2)^{-q}\le C_qj^{-q}`$. This proves the first claim.

Means: $`\mathbb{E}\zeta_i=0`$ for $`i=1,2,3`$, and $`U,\psi`$ are independent. So $`\mathbb{E}Z_{11}=\mathbb{E}Z_{22}=\mathbb{E}c_j-1`$ and $`\mathbb{E}Z_{21}=0`$. From $`1-\cos\psi=\sin^2\psi/(1+\cos\psi)`$ we get $`0\le1-\cos\psi-\frac12\sin^2\psi\le\frac12\sin^4\psi`$, so $`\mathbb{E}c_j-1=-\frac1{2(\nu+2)}+O(j^{-2})`$, and $`1/(\nu+2)\in\mathcal{S}^{-1}`$.

Second moments: up to $`O(j^{-3/2})`$ one may replace $`c_j`$ by 1. Then they are $`\mathbb{E}\zeta_1^2=\frac{m}{A(A+m+1)}`$, $`\mathbb{E}\zeta_2^2=\frac{A}{m(A+m+1)}`$, $`\mathbb{E}\zeta_1\zeta_2=-\frac1{A+m+1}`$, $`\mathbb{E}\zeta_3^2`$ from (3.4), and $`\mathbb{E}\zeta_1\zeta_3=\mathbb{E}\zeta_2\zeta_3=0`$. All are of the product form above and at most $`C/m`$. $`\square`$

## 4. Fourier modes

By Lemma 1 the matrices $`B_j`$, $`j\ge1`$, are invertible almost surely and $`x_1\neq0`$, so $`y_j\ne0`$ almost surely. Write $`y_j=|y_j|e^{i\varphi_j}`$ and for integer $`k`$

```math
F_k(j)=\mathbb{E}|y_j|^\gamma e^{2ik\varphi_j},\qquad|F_k(j)|\le F_0(j),\qquad0\lt F_0(j)\lt \infty.
```

$`F_0(j)`$ is finite because the entries of all $`B_i`$ are bounded by 2.

**Lemma 6 (one step).** For every $`k`$ and $`j\ge n_1`$,

```math
F_k(j+1)=\sigma_j^\gamma e^{2ik\theta_j}\Big[(1+\lambda_k(j))F_k(j)+\sum_{l\in\{\pm1,\pm2\}}c_{k,l}(j)F_{k-l}(j)+O(j^{-3/2})F_0(j)\Big],\qquad(4.1)
```

where $`|\lambda_k(j)|\le C/j`$, $`|c_{k,l}(j)|\le C/j`$, $`|c_{k,l}(j+1)-c_{k,l}(j)|\le C/j^2`$. Moreover

```math
\lambda_0(j)=\gamma\,\mathsf{a}_j+\gamma^2\,\mathsf{b}_j,\quad\mathsf{a}_j=\mathrm{Re}\,\mathbb{E}\mu_j-\tfrac12\mathrm{Re}\,\mathbb{E}\mu_j^2,\quad\mathsf{b}_j=\tfrac14\mathbb{E}\left(\mathrm{Re}\,\mu_j^2+|\mu_j|^2+|\nu_j|^2\right),\qquad(4.2)
```

```math
\mathrm{Re}(\lambda_k(j)-\lambda_0(j))=-k^2v_j,\quad v_j=\mathbb{E}\left(2(\mathrm{Im}\,\mu_j)^2+|\nu_j|^2\right)\ge\frac{3}{8\beta\,j\sin^2\theta_j}-Cj^{-3/2}.\qquad(4.3)
```

The numbers $`\mathsf{a}_j,\mathsf{b}_j`$ do not depend on $`\gamma`$, and they do not depend on $`\varepsilon`$.

*Proof.* Put $`W=\mu_j+\nu_je^{-2i\varphi_j}`$. By (3.3), $`y_{j+1}=\sigma_je^{i\theta_j}y_j(1+W)`$. So $`|y_{j+1}|^\gamma e^{2ik\varphi_{j+1}}=\sigma_j^\gamma e^{2ik\theta_j}|y_j|^\gamma e^{2ik\varphi_j}H(W)`$ with $`H(W)=|1+W|^\gamma((1+W)/|1+W|)^{2k}=(1+W)^{g_+}(1+\bar W)^{g_-}`$, $`g_\pm=\gamma/2\pm k`$. Taylor's formula gives

```math
H(W)=1+g_+W+g_-\bar W+\tfrac12g_+(g_+-1)W^2+\tfrac12g_-(g_--1)\bar W^2+g_+g_-|W|^2+\mathcal{R},\quad|\mathcal{R}|\le C(|W|^3+|W|^{3+\gamma}).
```

For $`|W|\le1/2`$ this is the usual remainder. For $`|W|\gt 1/2`$ all other terms are at most $`C(1+|W|^{\gamma}+|W|^2)\le C(|W|^3+|W|^{3+\gamma})`$. By Lemma 5, $`\mathbb{E}(|\mu_j|+|\nu_j|)^q\le C_qj^{-q/2}`$, so $`\mathbb{E}[|\mathcal{R}|\,|\,y_j]\le Cj^{-3/2}`$. Take the expectation conditionally on $`y_j`$. The first and second order terms are a trigonometric polynomial in $`\varphi_j`$ with frequencies $`e^{-2il\varphi_j}`$, $`|l|\le2`$. The coefficients are first and second moments of $`\mu_j,\nu_j`$ and their conjugates. By Lemma 5 and the structure of $`(\mu_j,\nu_j)`$ they are sequences of size $`C/j`$ and variation $`C/j^2`$, up to errors $`O(j^{-3/2})`$. For $`l\neq0`$ we define $`c_{k,l}`$ as the regular part and move the error into the last term of (4.1). This gives (4.1), where $`1+\lambda_k`$ is the full coefficient of $`l=0`$. From $`W=\mu+\nu e^{-2i\varphi}`$ the terms with $`l=0`$ of $`W`$, $`W^2`$, $`|W|^2`$ are $`\mu`$, $`\mu^2`$, $`|\mu|^2+|\nu|^2`$. So

```math
\lambda_k=g_+\mathbb{E}\mu+g_-\mathbb{E}\bar\mu+\tfrac12g_+(g_+-1)\mathbb{E}\mu^2+\tfrac12g_-(g_--1)\mathbb{E}\bar\mu^2+g_+g_-\mathbb{E}(|\mu|^2+|\nu|^2).
```

For $`k=0`$ this is $`\gamma\mathrm{Re}\,\mathbb{E}\mu+\frac\gamma2(\frac\gamma2-1)\mathrm{Re}\,\mathbb{E}\mu^2+\frac{\gamma^2}4\mathbb{E}(|\mu|^2+|\nu|^2)`$, which is (4.2). (4.2) refers to the second order Taylor coefficients, which do not contain $`\gamma`$. The terms of $`\lambda_k`$ linear in $`k`$ are $`k\,\mathbb{E}(\mu-\bar\mu)`$ and $`\frac12k(\gamma-1)\mathbb{E}(\mu^2-\bar\mu^2)`$, which are imaginary. The terms with $`k^2`$ are $`k^2\mathrm{Re}\,\mathbb{E}\mu^2-k^2\mathbb{E}(|\mu|^2+|\nu|^2)=-k^2\mathbb{E}(2(\mathrm{Im}\mu)^2+|\nu|^2)`$. This gives the equality in (4.3).

For the lower bound consider the part of $`(\mu_j,\nu_j)`$ from $`\zeta_3`$ in $`\ell_j(I+Z_j)`$. It is $`\zeta_3p`$ with $`p=-(S/\sin\theta_j)(y-\bar y)/(2i)`$. So it contributes $`\mu^{(3)}=i\zeta_3S/(2\sin\theta_j)`$ and $`\nu^{(3)}=-i\zeta_3S/(2\sin\theta_j)`$. All other parts are even in $`\psi_j`$ or carry a coefficient $`O(1/j)`$. So cross terms in second moments are $`O(j^{-3/2})`$, and $`v_j\ge(2+1)\frac{S^2}{4\sin^2\theta_j}\mathbb{E}\zeta_3^2-Cj^{-3/2}`$. Use $`S^2\ge\frac12`$ and $`\mathbb{E}\zeta_3^2\ge1/(\beta j)`$. $`\square`$

**Proposition 7 (comparison of sizes).** There are $`C`$ and $`N_0`$ (depending on $`\beta,z,\gamma,\varepsilon,k`$) such that for $`N\ge N_0`$, $`\delta\ge\delta_0(N,\varepsilon)`$ and all $`n\ge n_1`$ the following holds. Let $`\Pi(n)=\prod_{j=n_1}^{n-1}\sigma_j^\gamma(1+\lambda_0(j))`$.

(i) $`F_0(n)=\Pi(n)F_0(n_1)(1+O(N^{-1/2}))`$.

(ii) $`|F_k(n)|/F_0(n)\le(1+CN^{-1/2})\exp\Big(-\frac{3k^2}{8\beta}\sum_{j=n_1}^{n-1}\frac1{j\sin^2\theta_j}\Big)+CN^{-1/2}`$ for $`k\ne0`$.

*Proof.* For $`l\in\{\pm1,\pm2\}`$ let $`D_{k,l}(j)=c_{k,l}(j)/(1-e^{-2il\theta_j})`$. Here $`|1-e^{-2il\theta}|=2|\sin l\theta|`$, which is at least $`2s_\varepsilon`$ for $`|l|=1`$ and equals $`4\sin\theta\cos\theta\ge4s_\varepsilon\cos\theta`$ for $`|l|=2`$. With (3.1),

```math
|D_{k,l}(j)|\le\frac{C}{j\cos\theta_j},\qquad|D_{k,l}(j+1)-D_{k,l}(j)|\le\frac{C}{j^2\cos\theta_j}+\frac Cj\cdot\frac{\cos\theta_j/j}{\cos^2\theta_j}\le\frac{C}{j^2\cos\theta_j}.\qquad(4.4)
```

By Lemma 4, $`1/\cos\theta_j\le C\sqrt{j/N}`$. So $`|D_{k,l}(j)|\le C(jN)^{-1/2}\le C/N`$ and the variation is at most $`CN^{-1/2}j^{-3/2}`$.

Put $`f_k(j)=F_k(j)/\Pi(j)`$, which makes sense for $`N\ge N_0`$ because then $`|\lambda_0(j)|\le1/2`$. Dividing (4.1) by $`\sigma_j^\gamma(1+\lambda_0(j))`$ gives

```math
f_k(j+1)=e^{2ik\theta_j}\Big[(1+\kappa_k(j))f_k(j)+\sum_lc_{k,l}(j)f_{k-l}(j)+O(j^{-3/2})f_0(j)\Big],\quad\kappa_k=\lambda_k-\lambda_0+O(j^{-2}),\quad\kappa_0=0,
```

and in particular $`f_{k-l}(j+1)=e^{2i(k-l)\theta_j}(f_{k-l}(j)+O(1/j)f_0(j))`$. Let $`G_k(j)=f_k(j)+\sum_lD_{k,l}(j)f_{k-l}(j)`$. The definition of $`D`$ means $`c_{k,l}+D_{k,l}e^{-2il\theta_j}=D_{k,l}`$. Therefore

```math
G_k(j+1)=e^{2ik\theta_j}(1+\kappa_k(j))G_k(j)+O(j^{-3/2})f_0(j).\qquad(4.5)
```

Indeed the errors are $`O(j^{-3/2})f_0`$ from (4.1), $`|D(j+1)-D(j)|f_0`$, and $`|D(j)|O(1/j)f_0`$, and the last two are at most $`CN^{-1/2}j^{-3/2}f_0`$.

(i) Take $`k=0`$. $`|G_0(j)-f_0(j)|\le(C/N)f_0(j)`$, so for $`N\ge N_0`$ (4.5) gives $`G_0(j+1)=G_0(j)(1+O(j^{-3/2}))`$. The product over $`j\ge n_1`$ is $`1+O(n_1^{-1/2})`$ and $`n_1\ge z^2N`$. Since $`f_0(n_1)=F_0(n_1)`$, (i) follows. In particular $`f_0(j)\le2f_0(n_1)`$ for all $`j\ge n_1`$.

(ii) By (4.3), $`|1+\kappa_k(j)|\le1-k^2v_j+C/j^2\le\exp(-k^2v_j+C/j^2)\le\exp\left(-\frac{3k^2}{8\beta j\sin^2\theta_j}+Cj^{-3/2}\right)`$, because the imaginary part of $`\kappa_k`$ is $`O(1/j)`$. Iterating (4.5) from $`n_1`$ to $`n`$, with $`\sum_{j\ge n_1}Cj^{-3/2}\le CN^{-1/2}`$, gives

```math
|G_k(n)|\le(1+CN^{-1/2})\exp\Big(-\frac{3k^2}{8\beta}\sum_{j=n_1}^{n-1}\frac1{j\sin^2\theta_j}\Big)|G_k(n_1)|+CN^{-1/2}f_0(n_1).
```

Here $`|G_k(n_1)|\le(1+C/N)f_0(n_1)`$, $`|f_k(n)|\le|G_k(n)|+(C/N)f_0(n)`$, and $`f_0(n)=f_0(n_1)(1+O(N^{-1/2}))`$. $`\square`$

*Remark.* Mode $`l=\pm2`$ is nearly resonant because $`\theta_j`$ is close to $`\pi/2`$ when $`N\ll j`$ and $`\delta`$ is large. The bound $`\cos\theta_j\ge(2z/\pi)\sqrt{N/j}`$ is what makes the sum small, uniformly in $`\delta`$ and over all scales. It fails at $`z=0`$.

## 5. The moment

**Proposition 8.** For a function $`L`$ of $`\gamma\gt 0`$ let

```math
(\mathcal{D}L)(\gamma)=L(\gamma)-\frac{\gamma(4-\gamma)}4L(2)-\frac{\gamma(\gamma-2)}8L(4).
```

Then $`\mathcal{D}`$ kills the functions $`\gamma`$ and $`\gamma^2`$. Let $`L_{n,\delta}(\gamma)=\log\mathbb{E}_{CJ(n,\delta)}|\Phi_n(e^{i\omega})|^\gamma`$ with $`\omega=\pi-zs`$, $`s=\sqrt{4\beta N/\delta}`$. For every $`\gamma\gt 0`$,

```math
\lim_{N\to\infty}\ \limsup_{\delta\to\infty}\ \sup_{n\ge N}\left|(\mathcal{D}L_{n,\delta})(\gamma)-(\mathcal{D}L_{N,\delta})(\gamma)\right|=0.
```

*Proof.* $`\mathcal{D}\gamma=\gamma-\frac{\gamma(4-\gamma)}2-\frac{\gamma(\gamma-2)}2=0`$ and $`\mathcal{D}\gamma^2=\gamma^2-\gamma(4-\gamma)-2\gamma(\gamma-2)=0`$.

By Lemma 1 and $`p=-(S/\sin\theta_n)\mathrm{Im}\,y`$, $`|\Phi_n(e^{i\omega})|^\gamma`$ has the law of $`(2S/\sin\theta_n)^\gamma|y_n|^\gamma|\sin\varphi_n|^\gamma`$. The function $`|\sin\varphi|^\gamma=\sum_k\hat s_ke^{2ik\varphi}`$ has coefficients

```math
\hat s_k=\frac{(-1)^k\,\Gamma(1+\gamma)}{2^\gamma\,\Gamma(1+\gamma/2+k)\Gamma(1+\gamma/2-k)}=O(|k|^{-1-\gamma}),\qquad\hat s_0\gt 0,
```

so $`\sum_k|\hat s_k|\lt \infty`$ and

```math
\mathbb{E}_{CJ(n,\delta)}|\Phi_n(e^{i\omega})|^\gamma=\left(\frac{2S}{\sin\theta_n}\right)^\gamma\hat s_0F_0(n)(1+\eta_n),\qquad|\eta_n|\le\sum_{k\ne0}\frac{|\hat s_k|}{\hat s_0}\frac{|F_k(n)|}{F_0(n)}.\qquad(5.1)
```

Fix $`\varepsilon`$ and $`N`$. As $`\delta\to\infty`$, $`\sin^2\theta_j\to1-z^2N/j`$ for the finitely many $`j`$ in $`[n_1,N-1]`$. So for $`n\ge N`$,

```math
\liminf_{\delta\to\infty}\inf_{n\ge N}\sum_{j=n_1}^{n-1}\frac1{j\sin^2\theta_j}\ge\sum_{j=n_1}^{N-1}\frac1{j-z^2N}\ge\log\frac{N-z^2N}{n_1-z^2N}\ge\log\frac{1-z^2}{\varepsilon z^2+1/N}.
```

By Proposition 7 (ii), with $`X_\varepsilon=\varepsilon z^2/(1-z^2)`$, for every $`k\ne0`$

```math
\limsup_{N\to\infty}\limsup_{\delta\to\infty}\sup_{n\ge N}\frac{|F_k(n)|}{F_0(n)}\le X_\varepsilon^{3k^2/(8\beta)}.
```

The ratio is always at most 1 and $`\sum|\hat s_k|\lt \infty`$. So $`\limsup_N\limsup_\delta\sup_{n\ge N}|\eta_n|\le e(\varepsilon):=\sum_{k\ne0}(|\hat s_k|/\hat s_0)\min(1,X_\varepsilon^{3k^2/(8\beta)})`$, and $`e(\varepsilon)\to0`$ as $`\varepsilon\to0`$ by dominated convergence.

By Proposition 7 (i), $`\log F_0(n)-\log F_0(N)=\sum_{j=N}^{n-1}\left[\gamma\log\sigma_j+\log(1+\lambda_0(j))\right]+O(N^{-1/2})`$, and $`\log(1+\lambda_0(j))=\gamma\mathsf{a}_j+\gamma^2\mathsf{b}_j+O(j^{-2})`$. With (5.1),

```math
L_{n,\delta}(\gamma)-L_{N,\delta}(\gamma)=\gamma\,\mathsf{A}+\gamma^2\,\mathsf{B}+O(N^{-1/2})+\log\frac{1+\eta_n}{1+\eta_N},
```

```math
\mathsf{A}=\log\frac{\sin\theta_N}{\sin\theta_n}+\sum_{j=N}^{n-1}(\log\sigma_j+\mathsf{a}_j),\qquad\mathsf{B}=\sum_{j=N}^{n-1}\mathsf{b}_j.
```

$`\mathsf{A}`$ and $`\mathsf{B}`$ depend on $`n,N,\delta`$ but not on $`\gamma`$. The number $`e(\varepsilon)`$ depends on the power. Take $`\varepsilon`$ so small that $`e(\varepsilon)\lt 1`$ for each of the three powers $`\gamma,2,4`$. Then for $`N`$ large and $`\delta`$ large (depending on $`N`$ and $`\varepsilon`$), $`|\eta_n|\lt 1`$ for all $`n\ge N`$ and all three powers, so $`1+\eta_n`$ and $`1+\eta_N`$ are positive and the last logarithm is defined. Its absolute value has $`\limsup`$ (in $`n\ge N`$, then $`\delta`$, then $`N`$) at most $`-2\log(1-e(\varepsilon))`$, since $`|\log(1+x)|\le-\log(1-|x|)`$ for $`|x|\lt 1`$. Now apply $`\mathcal{D}`$, which removes $`\mathsf{A}`$ and $`\mathsf{B}`$. The $`\limsup`$ in the proposition is at most $`C_\gamma`$ times the largest of the three values $`-2\log(1-e(\varepsilon))`$. The quantity in the proposition does not depend on $`\varepsilon`$. Let $`\varepsilon\to0`$. $`\square`$

## 6. Proof of Theorem 1

Fix $`\gamma\gt 0`$ and $`0\lt z\lt 1`$. Let $`L^G_N(\gamma)=\log\mathbb{E}_{G(N)}\prod_j|z-x_j|^\gamma`$.

*First end.* By Lemma 2, $`L_{N,\delta}(\gamma)-\gamma N\log s\to L^G_N(\gamma)`$ as $`\delta\to\infty`$. Hence $`\mathcal{D}L_{N,\delta}\to\mathcal{D}L^G_N`$.

*Second end.* For fixed $`N,\delta`$, Lemma 3 gives $`L_{n,\delta}(\gamma)=\frac{\gamma^2}{2\beta}\log n-\frac{2\delta\gamma}\beta\log|1-e^{i\omega}|+\log A_\beta(\gamma)+o(1)`$ as $`n\to\infty`$. Hence $`\mathcal{D}L_{n,\delta}\to\mathcal{D}\log A_\beta`$.

*Together.* For fixed $`N`$, $`|(\mathcal{D}\log A_\beta)(\gamma)-(\mathcal{D}L_{N,\delta})(\gamma)|\le\sup_{n\ge N}|(\mathcal{D}L_{n,\delta})(\gamma)-(\mathcal{D}L_{N,\delta})(\gamma)|`$. Let $`\delta\to\infty`$ and then $`N\to\infty`$. By Proposition 8,

```math
\lim_{N\to\infty}(\mathcal{D}L^G_N)(\gamma)=(\mathcal{D}\log A_\beta)(\gamma)\qquad\text{for every }\gamma\gt 0.\qquad(6.1)
```

*Normalization.* Let $`K_N(\gamma)=\mathbb{E}|\Phi_N(z)|^\gamma/((N\rho)^rm^{\gamma c})`$. Then $`\log K_N-L^G_N`$ is a combination of $`\gamma`$ and $`\gamma^2`$, and so is $`\log K_\beta-\log A_\beta`$. So (6.1) says $`\mathcal{D}\log K_N\to\mathcal{D}\log K_\beta`$.

*The values at 2 and 4.* By (EV), for $`\gamma=2p`$, $`p=1,2`$,

```math
\mathbb{E}\prod_j|z-x_j|^{2p}\sim A_{\beta,p}(\pi\rho)^{p(2-\beta)/\beta}(\pi N\rho)^{2p^2/\beta}e^{2Np(z^2-1/2-\log2)},\quad A_{\beta,p}=\binom{2p}p\prod_{i=1}^p\frac{\Gamma(1+2i/\beta)}{\Gamma(1+2(i+p)/\beta)}.
```

First, $`A_{\beta,p}=A_\beta(2p)`$ for all $`\beta\gt 0`$. The product in (1.1) with $`\gamma=2p`$ is

```math
\prod_{i=1}^p\prod_{j=0}^{N-1}\frac{bj+p+i}{bj+i}=\prod_{i=1}^p\frac{\Gamma(N+(p+i)/b)\,\Gamma(i/b)}{\Gamma(N+i/b)\,\Gamma((p+i)/b)}\sim N^{p^2/b}\prod_{i=1}^p\frac{\Gamma(i/b)}{\Gamma((p+i)/b)},
```

$`p^2/b=2p^2/\beta=r`$, and $`\Gamma(x)=\Gamma(1+x)/x`$ turns the last product into $`\prod_i\frac{p+i}i\cdot\prod_i\frac{\Gamma(1+2i/\beta)}{\Gamma(1+2(p+i)/\beta)}=A_{\beta,p}`$. Second, by Stirling's formula

```math
\left[(2N/\pi)^{1/2}(2\sqrt N)^{2N}e^{-2Nz^2}/N!\right]^p\sim\pi^{-p}e^{-2Np(z^2-1/2-\log2)}.
```

So $`\mathbb{E}|\Phi_N(z)|^{2p}\sim\pi^{-p}A_\beta(2p)(\pi\rho)^{2p(1/\beta-1/2)}(\pi N\rho)^r`$. Since $`\pi\rho=4/(\pi m)`$ and $`1/\beta-1/2=-c`$, the second factor is $`(4/\pi)^{-\gamma c}m^{\gamma c}`$ with $`\gamma=2p`$. Hence $`K_N(2)\to K_\beta(2)`$ and $`K_N(4)\to K_\beta(4)`$.

*Conclusion.* $`\log K_N(\gamma)=(\mathcal{D}\log K_N)(\gamma)+\frac{\gamma(4-\gamma)}4\log K_N(2)+\frac{\gamma(\gamma-2)}8\log K_N(4)`$ converges to the same expression with $`K_\beta`$, which is $`\log K_\beta(\gamma)`$. $`\blacksquare`$

## 7. The Barnes form

Let $`\alpha=2/\beta=1/b`$. For real $`u\ge0`$ define

```math
G_\alpha(1+u)=\Gamma(1+u)\,\alpha^u\lim_{N\to\infty}b^{Nu}\,\Gamma(N)^u\,N^{\alpha u(u+1)/2}\prod_{j=0}^{N-1}\frac{\Gamma(1+bj)}{\Gamma(1+u+bj)}.
```

**Proposition 9.** The limit exists, $`G_\alpha(1)=1`$, $`G_\alpha(u+1)=\Gamma(1+\alpha u)G_\alpha(u)`$ for $`u\ge1`$, and

```math
A_\beta(\gamma)=\frac{\Gamma(1+\gamma)}{\Gamma(1+\gamma/2)^2}\cdot\frac{G_\alpha(1+\gamma/2)^2}{G_\alpha(1+\gamma)},\qquad K_\beta(\gamma)=\pi^{r-\gamma/2}\left(\frac4\pi\right)^{-\gamma c}\frac{\Gamma(1+\gamma)}{\Gamma(1+\gamma/2)^2}\cdot\frac{G_\alpha(1+\gamma/2)^2}{G_\alpha(1+\gamma)}.
```

*Proof.* Let $`E_N(u)`$ be the expression under the limit. Existence: the ratio of consecutive terms is $`\frac{E_{N+1}(u)}{E_N(u)}=(bN)^u(1+1/N)^{\alpha u(u+1)/2}\frac{\Gamma(1+bN)}{\Gamma(1+u+bN)}`$, and $`\Gamma(1+x)/\Gamma(1+u+x)=x^{-u}(1-\frac{u(u+1)}{2x}+O(x^{-2}))`$ with $`x=bN`$ shows that it is $`1+O(N^{-2})`$. Recursion: $`\prod_{j\lt N}(1+u+bj)=b^N\Gamma(N+\alpha(1+u))/\Gamma(\alpha(1+u))`$, so $`E_N(u+1)/E_N(u)=\Gamma(N)N^{\alpha(u+1)}\Gamma(\alpha(1+u))/\Gamma(N+\alpha(1+u))\to\Gamma(\alpha(1+u))`$. Multiplying by $`\Gamma(2+u)\alpha^{u+1}/(\Gamma(1+u)\alpha^u)=\alpha(1+u)`$ gives $`G_\alpha(2+u)=\Gamma(1+\alpha(1+u))G_\alpha(1+u)`$. Finally, in $`E_N(\gamma/2)^2/E_N(\gamma)`$ the factors $`b^{Nu}`$ and $`\Gamma(N)^u`$ cancel, and the power of $`N`$ is $`\alpha[\frac\gamma2(\frac\gamma2+1)-\frac{\gamma(\gamma+1)}2]=-\alpha\gamma^2/4=-r`$. So this ratio tends to $`A_\beta(\gamma)`$ by (1.1), and the factors $`\alpha^u`$ cancel as well. $`\square`$

**Comparison with the printed conjecture.** This remark is not used in the proof. As we read the page image of Lambert's report (Oberwolfach Report 24/2026, p. 1524, eq. (10)), the constant is printed as $`G_\alpha(1+\gamma/2)^2/(\pi^{\gamma/2}G_\alpha(1+\gamma))`$ with the same functional equation for $`G_\alpha`$. With $`\Phi_N`$ normalized as in the question this reading does not match the exact second moment. For $`\beta=2`$, $`\gamma=2`$ the formula so read gives $`\Gamma(2)/(\pi\Gamma(3))=1/(2\pi)`$, while the exact second moment gives $`K_2(2)=1`$. So read, the formula lacks the factor $`\pi^{r}(4/\pi)^{-\gamma c}\Gamma(1+\gamma)/\Gamma(1+\gamma/2)^2`$. A different convention for $`G_\alpha`$ in the report would change this remark, but not Theorem 1. The constant proposed in the question, $`\pi^{r-\gamma/2}(4/\pi)^{-\gamma c}A_\beta(\gamma)`$, is the one that Theorem 1 gives.

## 8. What is not covered

- $`z=0`$, which is outside the question. arXiv:2508.01458 (after (1.23)) says that this case is explicit in the literature. That was not checked here. The averaging step needs $`\cos\theta_j\ge c\sqrt{N/j}`$ with $`c\gt 0`$.
- $`-1\lt \gamma\le0`$, a rate of convergence, and uniformity in $`z`$ near $`0`$ and near $`\pm1`$. For $`\beta\ge4`$ the computed values converge slowly and oscillate.
