# Diffusion on a slowly moving disordered chain is faster than linear in the rate

## 0. Statement

Model: $`H(g)=-\Delta+Wg`$ on $`\ell^2(\mathbb Z)`$, $`(H\psi)(x)=-\psi(x+1)-\psi(x-1)+Wg_x\psi(x)`$, $`i\partial_t\psi=H(g(\Omega t))\psi`$, $`\psi_0=\delta_0`$. The $`g_x`$ are independent stationary copies of $`dg=p\,ds`$, $`dp=-(g+p)ds+\sqrt2\,dB`$. $`D^-(\Omega,W)`$ is the lower limit as $`\eta\to0`$ of $`D_\eta=\frac{\eta^2}{2}\int_0^\infty e^{-\eta t}\,\mathbb E\sum_xx^2|\psi_t(x)|^2dt`$.

**Theorem.** For every $`W\gt 0`$ there are $`C\lt \infty`$ and $`\Omega_0\gt 0`$ such that for $`0\lt \Omega\le\Omega_0`$

```math
D^-(\Omega,W)\ \ge\ \Omega\,\ln\tfrac1\Omega\ \exp\!\Big(-C\sqrt{\ln\ln\tfrac1\Omega}\Big).
```

In particular $`\lim_{\Omega\to0+}D^-(\Omega,W)/\Omega=\infty`$ for every $`W\gt 0`$.

So the statement asked about is true. An explicit form is (8.4). A version for every damping of the oscillator is in Section 9.

**Idea.** $`D_\eta`$ is a resolvent matrix element of a generator $`S-G_a`$ with $`S\ge0`$ and $`G_a`$ antisymmetric. This gives a variational lower bound in which every test operator $`f`$ yields a bound (Section 2). The test operator describes a stationary current of the top eigenstate of a box. The current carries the state from a high site $`A`$ to a site $`A+d`$ by raising $`g_{A+d}`$ above $`g_A`$ and then lowering $`g_A`$. Since $`\Omega\to0`$, distances $`d`$ up to almost $`\ln(1/\Omega)`$ are allowed, and the sum over $`d`$ makes the ratio gain$`^2`$/cost grow.

**Conventions.** $`\gamma(g)=e^{-g^2/2}/\sqrt{2\pi}`$. $`\mathbb E`$ on functions of $`(g,p)`$ is the product Gaussian measure. $`\partial_x=\partial/\partial g_x`$. For a field $`u=(u_x)`$ put $`\operatorname{div}u=\sum_x(\partial_x-g_x)u_x`$, so $`\mathbb E\operatorname{div}u=0`$ and $`\mathbb E[\phi\operatorname{div}u]=-\mathbb E\sum_xu_x\partial_x\phi`$ for smooth functions of polynomial growth. $`\|\cdot\|_{HS}`$ is the Hilbert-Schmidt norm. $`C`$ denotes constants that depend only on $`W`$ and may change from line to line.

## 1. Covariant operators and the formula for $`D_\eta`$

A random operator $`f`$ with kernel $`f(x,y)(\omega)`$, $`\omega=(g_x,p_x)_x`$, is covariant if $`f(x+1,y+1)(\omega)=f(x,y)(\tau\omega)`$ with $`(\tau\omega)_z=\omega_{z+1}`$. Let $`\mathcal H`$ be the Hilbert space of covariant $`f`$ with

```math
\langle f,h\rangle=\mathbb E\sum_x\overline{f(x,0)}\,h(x,0)=\mathbb E\langle f\delta_0,h\delta_0\rangle .
```

*Mass transport.* If $`m(x,y)(\omega)\ge0`$ is jointly covariant, then $`\mathbb E\sum_xm(x,0)=\mathbb E\sum_xm(0,x)`$, because $`\mathbb E\,m(x,0)=\mathbb E\,m(0,-x)`$. The same holds for absolutely summable $`m`$. Hence $`\|f\|=\|f^*\|`$ and $`\|Bf\|,\|fB\|\le\|B\|_\infty\|f\|`$ for bounded covariant $`B`$.

A **nice** operator is a covariant $`f`$ of finite range whose entries $`f(x,y)`$ are $`C^\infty`$ functions of the $`(g_z,p_z)`$ with $`|z-x|\le\rho`$ for some $`\rho`$, with all derivatives polynomially bounded. Nice operators are dense in $`\mathcal H`$ (truncate the range, then approximate finitely many entries by smooth cylinder functions).

Let

```math
X=\sum_x(p_x\partial_{g_x}-g_x\partial_{p_x}),\qquad N=-\sum_x(\partial_{p_x}^2-p_x\partial_{p_x}),\qquad L=X-N .
```

$`L`$ is the generator of the noise in slow time. On nice operators put

```math
G_af=i[H,f]+\Omega Xf,\qquad S=\Omega N,\qquad G=G_a-S,\qquad G^\dagger=-G_a-S .
```

They map nice operators to nice operators. $`S`$ is symmetric with $`\langle f,Sf\rangle=\Omega\sum_x\|\partial_{p_x}f\|^2`$. $`G_a`$ is antisymmetric: for $`X`$ by Gaussian integration by parts, for $`i[H,\cdot]`$ by mass transport.

**Propagator.** $`V(t)=Wg(\Omega t)`$ is diagonal and continuous in $`t`$ at each site. After the gauge transformation $`e^{i\int V}`$ the hopping term is bounded by 2 and strongly continuous in time, so there is a unique unitary propagator $`U_t`$. For each site $`u`$, $`t\mapsto U_t^*\delta_u`$ is $`C^1`$ in norm with derivative $`iU_t^*H_t\delta_u`$. $`U_t`$ is covariant under a joint shift of the path. For nice $`h`$ and then for $`h\in\mathcal H`$ put $`F_h(t)=U_t^*h(\omega_{\Omega t})U_t`$ and

```math
P_th=\mathbb E[F_h(t)\,|\,\omega_0].
```

By mass transport, stationarity and unitarity of $`U_t`$,

```math
\mathbb E\|F_h(t)\delta_0\|^2=\mathbb E\sum_x|(hU_t)(x,0)|^2=\mathbb E\sum_x|(hU_t)(0,x)|^2=\mathbb E\sum_x|h(0,x)(\omega_{\Omega t})|^2=\|h\|^2. \tag{1.1}
```

So $`P_t`$ is a contraction. It is a semigroup by the Markov property and the cocycle rule for $`U`$.

**Itô formula.** For nice $`k`$ and $`\mathcal F_t`$ the filtration of the noise (with $`\omega_0`$ in $`\mathcal F_0`$),

```math
F_k(t)\delta_0=k(\omega_0)\delta_0+\int_0^tF_{Gk}(u)\delta_0\,du+\mathcal M^k_t,\qquad \mathbb E[\mathcal M^k_t|\mathcal F_0]=0,\quad \mathbb E\|\mathcal M^k_t\|^2=2t\langle k,Sk\rangle. \tag{1.2}
```

*Proof.* Let $`k_n(u,v)=k(u,v)1(|u|,|v|\le n)`$. Then $`U_t^*k_nU_t\delta_0=\sum_{u,v}U_t^*\delta_u\,k_n(u,v)(\omega_{\Omega t})\,U_t(v,0)`$ is a finite sum of products of $`C^1`$ functions and a semimartingale. The Itô product rule gives (1.2) for $`k_n`$, with drift $`U^*(i[H,k_n]+\Omega Lk_n)U\delta_0`$ and martingale part $`\sqrt{2\Omega}\int_0^tU_u^*\sum_x(\partial_{p_x}k_n)U_u\delta_0\,dB_x`$ (Brownian motions in the time $`t`$). The difference between $`i[H,k_n]+\Omega Lk_n`$ and $`Gk`$ is a finite range operator that acts only on sites $`|v|\ge n-c`$, with entries bounded by a polynomial $`q_v`$ in the variables near $`v`$. Its contribution at time $`u`$ has squared norm at most $`\mathbb E\sum_{|v|\ge n-c}q_v(\omega_{\Omega u})^2|U_u(v,0)|^2`$ up to a constant. The full sum over $`v`$ equals $`\mathbb E q_0^2\lt \infty`$ by mass transport, so the tail tends to 0 for each $`u`$ and is dominated by a constant. The same argument applies to the martingale part. Its second moment is $`2\Omega\int_0^t\sum_x\|\partial_{p_x}k\|^2du=2t\langle k,Sk\rangle`$ by (1.1). $`\square`$

By (1.2), $`P_tk-k=\int_0^tP_uGk\,du`$ for nice $`k`$. Hence $`P_t`$ is strongly continuous on nice operators, and on $`\mathcal H`$ by density and contraction. Let $`\mathcal G`$ be its generator. Nice operators are in $`D(\mathcal G)`$ and $`\mathcal Gk=Gk`$.

**Time reversal.** For $`h\in D(\mathcal G)`$ and nice $`k`$,

```math
\langle\mathcal Gh,k\rangle=\langle h,G^\dagger k\rangle. \tag{1.3}
```

*Proof.* Let $`\theta(g,p)=(g,-p)`$ and $`(\theta f)(\omega)=f(\theta\omega)`$. The path $`\tilde\omega_s=\theta\omega_{\Omega t-s}`$, $`0\le s\le\Omega t`$, has the law of the stationary process, since $`\theta L\theta=-X-N`$ is the adjoint of $`L`$. The operators $`\tilde U_s=U_{t-s}U_t^*`$ solve $`\partial_s\tilde U_s=iH(\tilde\omega_{\Omega s})\tilde U_s`$ because $`H`$ does not depend on $`p`$. So $`\tilde U`$ is the propagator of $`-H`$ along $`\tilde\omega`$, and $`\tilde U_t=U_t^*`$. By mass transport

```math
\langle P_th,k\rangle=\mathbb E\langle h(\omega_{\Omega t})U_t\delta_0,U_tk(\omega_0)\delta_0\rangle=\mathbb E\langle h(\omega_{\Omega t})\delta_0,U_tk(\omega_0)U_t^*\delta_0\rangle=\langle\theta h,\tilde P_t\theta k\rangle,
```

where $`\tilde P_t`$ is the semigroup built with $`-H`$. The Itô formula for $`\tilde P`$ gives $`\langle P_th,k\rangle-\langle h,k\rangle=\int_0^t\langle\theta h,\tilde P_u\tilde G\theta k\rangle du`$ with $`\tilde G=-i[H,\cdot]+\Omega L`$. Divide by $`t`$ and let $`t\to0`$. Then $`\langle\mathcal Gh,k\rangle=\langle\theta h,\tilde G\theta k\rangle=\langle h,(-i[H,\cdot]-\Omega X-\Omega N)k\rangle`$. $`\square`$

**Formula for $`D_\eta`$.** Let $`J=i[H,\mathbf x]`$ with $`\mathbf x`$ the position operator. $`J`$ is bounded and nice, $`J(x,y)=iH(x,y)(y-x)`$. With $`\mathbf x_n=\max(-n,\min(n,\mathbf x))`$ the operators $`i[H,\mathbf x_n]`$ are bounded by 2 and converge strongly to $`J`$. From $`U_t^*\mathbf x_nU_t\delta_0=\int_0^tU_u^*i[H,\mathbf x_n]U_u\delta_0du`$ and $`n\to\infty`$,

```math
\sum_xx^2|\psi_t(x)|^2=\Big\|\int_0^tF_J(u)\delta_0\,du\Big\|^2 .
```

For $`u\lt u'`$ the Markov property and mass transport give $`\mathbb E\langle F_J(u)\delta_0,F_J(u')\delta_0\rangle=\langle J,P_{u'-u}J\rangle`$. So the mean square displacement is $`2\operatorname{Re}\int_0^t(t-u)\langle J,P_uJ\rangle du`$, and since $`\int_0^\infty e^{-\eta t}\int_0^t(t-u)c(u)du\,dt=\eta^{-2}\int_0^\infty e^{-\eta u}c(u)du`$,

```math
D_\eta=\operatorname{Re}\langle J,\chi_\eta\rangle,\qquad\chi_\eta=\int_0^\infty e^{-\eta t}P_tJ\,dt=(\eta-\mathcal G)^{-1}J\in D(\mathcal G). \tag{1.4}
```

## 2. The variational lower bound

**Lemma 1 (energy inequality).** For $`h\in D(\mathcal G)`$ and nice $`k`$: $`-\operatorname{Re}\langle h,\mathcal Gh\rangle\ge2\operatorname{Re}\langle h,Sk\rangle-\langle k,Sk\rangle`$.

*Proof.* Let $`Y=\mathcal M^k_t`$ from (1.2) and $`v=F_h(t)\delta_0-(P_th)(\omega_0)\delta_0`$. The conditional mean of $`F_h(t)\delta_0`$ given $`\mathcal F_0`$ is $`(P_th)(\omega_0)\delta_0`$, so $`\|h\|^2-\|P_th\|^2=\mathbb E\|v\|^2\ge2\operatorname{Re}\mathbb E\langle v,Y\rangle-\mathbb E\|Y\|^2`$. Since $`\mathbb E[Y|\mathcal F_0]=0`$, $`v`$ may be replaced by $`F_h(t)\delta_0`$ in the first term. By (1.2), (1.1) and the Markov property

```math
\mathbb E\langle F_h(t)\delta_0,Y\rangle=\langle h,k\rangle-\langle P_th,k\rangle-\int_0^t\langle P_{t-u}h,Gk\rangle du .
```

Divide by $`t`$ and let $`t\to0`$: $`-2\operatorname{Re}\langle h,\mathcal Gh\rangle\ge2\operatorname{Re}(-\langle\mathcal Gh,k\rangle-\langle h,Gk\rangle)-2\langle k,Sk\rangle`$. By (1.3), $`-\langle\mathcal Gh,k\rangle-\langle h,Gk\rangle=-\langle h,(G^\dagger+G)k\rangle=2\langle h,Sk\rangle`$. $`\square`$

$`N`$ acts on polynomials in $`p`$. Level $`n`$ is the span of the Hermite polynomials of total degree $`n`$ in $`p`$ with coefficients that depend on $`g`$. There $`N=n`$, and different levels are orthogonal. All operators below are of degree at most 3 in $`p`$.

**Proposition 1.** Let $`f`$ be nice, a polynomial in $`p`$, and such that $`G_af`$ has no component of level 0. Then

```math
D^-\ \ge\ \frac{(\operatorname{Re}\langle J,f\rangle)^2}{Q(f)},\qquad Q(f)=\langle f,Sf\rangle+\langle G_af,S^{-1}G_af\rangle ,
```

where $`S^{-1}=1/(\Omega n)`$ on level $`n\ge1`$, provided $`Q(f)\gt 0`$.

*Proof.* If $`D^-=\infty`$ there is nothing to prove. Take $`\eta_j\to0`$ with $`D_{\eta_j}\to D^-\lt \infty`$ and write $`\chi=\chi_{\eta_j}`$. By (1.3), $`\langle J,f\rangle=\langle(\eta-\mathcal G)\chi,f\rangle=\langle\chi,(\eta-G^\dagger)f\rangle=\eta\langle\chi,f\rangle+\langle\chi,Sf+G_af\rangle`$. Let $`k=f+S^{-1}G_af`$, which is nice. Then $`Sk=Sf+G_af`$. By (1.4), $`D_\eta=\operatorname{Re}\langle(\eta-\mathcal G)\chi,\chi\rangle=\eta\|\chi\|^2-\operatorname{Re}\langle\chi,\mathcal G\chi\rangle`$. Contractivity gives $`-\operatorname{Re}\langle\chi,\mathcal G\chi\rangle\ge0`$, so $`\eta\|\chi\|^2\le D_\eta`$ and $`\eta|\langle\chi,f\rangle|\le\sqrt{\eta D_\eta}\,\|f\|\to0`$. Lemma 1 with $`\lambda k`$, $`\lambda\in\mathbb R`$, gives

```math
D_\eta\ge2\lambda\operatorname{Re}\langle\chi,Sk\rangle-\lambda^2\langle k,Sk\rangle=2\lambda\operatorname{Re}(\langle J,f\rangle-\eta\langle\chi,f\rangle)-\lambda^2\langle k,Sk\rangle .
```

Let $`j\to\infty`$ and take $`\lambda=\operatorname{Re}\langle J,f\rangle/\langle k,Sk\rangle`$. Finally $`\langle k,Sk\rangle=\langle f,Sf\rangle+2\operatorname{Re}\langle f,G_af\rangle+\langle G_af,S^{-1}G_af\rangle=Q(f)`$, because $`G_a`$ is antisymmetric. $`\square`$

**Levels.** Let $`f=f^0+\sum_xp_xf^1_x+\sum_{x,y}(p_xp_y-\delta_{xy})f^2_{xy}`$, where $`f^0,f^1_x,f^2_{xy}=f^2_{yx}`$ depend on $`g`$ only. A direct computation gives $`G_af=\rho^0+\sum_yp_y\rho^1_y+\sum(p_xp_y-\delta_{xy})\rho^2_{xy}+\sum{:}p_xp_yp_z{:}\,\rho^3_{xyz}`$ with

```math
\rho^0=i[H,f^0]+\Omega\operatorname{div}f^1, \tag{2.1}
```

```math
\rho^1_y=i[H,f^1_y]+\Omega\partial_yf^0+2\Omega\sum_x(\partial_x-g_x)f^2_{xy}, \tag{2.2}
```

```math
\rho^2_{xy}=i[H,f^2_{xy}]+\tfrac\Omega2(\partial_yf^1_x+\partial_xf^1_y), \tag{2.3}
```

```math
\rho^3_{xyz}=\Omega\,\partial_zf^2_{xy}\quad\text{(to be symmetrized)}. \tag{2.4}
```

Here $`{:}p_xp_yp_z{:}=p_xp_yp_z-\delta_{xy}p_z-\delta_{xz}p_y-\delta_{yz}p_x`$. The squared norms of the levels are $`\sum\|f^1_x\|^2`$, $`2\sum\|f^2_{xy}\|^2`$, and at most $`6\sum\|\rho^3_{xyz}\|^2`$. So if $`\rho^0=0`$,

```math
Q(f)\le\Omega\sum_x\|f^1_x\|^2+\frac1\Omega\sum_y\|\rho^1_y\|^2+4\Omega\sum_{x,y}\|f^2_{xy}\|^2+\frac1\Omega\sum_{x,y}\|\rho^2_{xy}\|^2+2\Omega\sum_{x,y,z}\|\partial_zf^2_{xy}\|^2 . \tag{2.5}
```

$`J`$ has level 0, so $`\langle J,f\rangle=\langle J,f^0\rangle`$.

*Remark (literature).* A bound of this form is standard. Dhar, Venkateshan and Lebowitz, arXiv:1009.3212, Eq. (25), state the variational formula $`\langle\mathcal J,(z-L)^{-1}\mathcal J\rangle=\sup_u\{2\langle u,\mathcal J\rangle-\langle(z-\lambda S)u,u\rangle-\langle(z-\lambda S)^{-1}Au,Au\rangle\}`$ for a generator $`A+\lambda S`$, attribute its use to Bernardin (2008) and refer to Sethuraman (2000) for a derivation. They insert a test function to bound a heat conductivity from below. We do not rely on that formula. Lemma 1 proves the inequality needed here directly, for the unbounded potential on the infinite chain, and Proposition 1 includes the limit $`\eta\to0`$.

## 3. Removing a small residual at level 0

**Lemma 2 (Gaussian divergence).** Let $`e`$ be nice, depend on $`g`$ only, and $`\mathbb Ee(x,y)=0`$ for all $`x,y`$. Then there is a nice field $`u=(u_z)`$ with $`\operatorname{div}u=-e`$ and

```math
\sum_z\|u_z\|^2\le\|e\|^2,\quad\sum_{z,y}\|\partial_yu_z\|^2\le\|e\|^2,\quad\sum_z\|[H,u_z]\|^2\le C\|e\|^2 .
```

*Proof.* Let $`\mathcal N=-\sum_z(\partial_z-g_z)\partial_z`$, entry by entry. It is the Ornstein-Uhlenbeck number operator. On mean-zero functions $`\mathcal N\ge1`$, and $`v=\mathcal N^{-1}e=\int_0^\infty e^{-s\mathcal N}e\,ds`$. By Mehler's formula $`(e^{-s\mathcal N}e)(g)=\mathbb E_{g'}e(e^{-s}g+\sqrt{1-e^{-2s}}g')`$, so $`v`$ is smooth in the same finitely many variables, with polynomially bounded derivatives. (The integrand is $`O(e^{-s})`$ times a polynomial because the mean of $`e`$ is 0.) Put $`u_z=\partial_zv`$. Then $`\operatorname{div}u=-\mathcal Nv=-e`$, $`\sum_z\|u_z\|^2=\langle v,\mathcal Nv\rangle=\langle e,\mathcal N^{-1}e\rangle\le\|e\|^2`$, and $`\sum_{z,y}\|\partial_y\partial_zv\|^2=\langle v,\mathcal N(\mathcal N-1)v\rangle\le\|\mathcal Nv\|^2=\|e\|^2`$. For a function $`\phi`$, $`g_x\phi=\partial_x\phi-(\partial_x-g_x)\phi`$ and $`\|(\partial_x-g_x)\phi\|^2=\|\partial_x\phi\|^2+\|\phi\|^2`$, so $`\|g_x\phi\|^2\le4\|\partial_x\phi\|^2+2\|\phi\|^2`$. Therefore, for each fixed offset between $`x`$ and the entry, $`\sum_z\|g_xu_z\|^2\le6\|e\|^2`$. The entry $`(x,y)`$ of $`[H,u_z]`$ is a hopping part of norm at most $`4\|u_z\|`$ plus $`W(g_x-g_y)u_z(x,y)`$. This gives the last bound. $`\square`$

**Lemma 3 (parity).** Let $`\Pi`$ act by $`(\Pi f)(x,y)(g,p)=f(-x,-y)(\hat g,\hat p)`$, $`\hat g_x=g_{-x}`$, $`\hat p_x=p_{-x}`$. Let $`f`$ be nice with $`f^0=iZ`$, $`Z`$ real and antisymmetric, and let $`f_-=\frac12(f-\Pi f)`$. Then the level-0 part $`\rho^0_-`$ of $`G_af_-`$ satisfies $`\mathbb E\rho^0_-(x,y)=0`$ for all $`x,y`$. Moreover $`\langle J,f_-\rangle=\langle J,f\rangle`$, and each norm on the right side of (2.5), and $`\|\rho^0\|`$, does not increase when $`f`$ is replaced by $`f_-`$.

*Proof.* $`\Pi`$ is unitary and commutes with $`X`$, $`N`$ and $`i[H,\cdot]`$. It maps $`J`$ to $`-J`$. This gives the last sentence. A divergence has mean 0. So $`\mathbb E\rho^0_-(x,y)=\mathbb E\,i[H,iZ_-](x,y)=-\mathbb E[H,Z_-](x,y)=:c(x-y)`$, a function of $`x-y`$ by covariance. $`Z_-`$ is real antisymmetric and $`H`$ real symmetric, so $`[H,Z_-]`$ is symmetric and $`c(n)=c(-n)`$. It is odd under $`\Pi`$, so $`c(-n)=-c(n)`$. Hence $`c=0`$. $`\square`$

**Consequence.** Let $`f`$ be as in Lemma 3 with level-0 residual $`\rho^0=\Omega e`$. Apply Lemma 2 to $`e_-`$ and add $`\sum_zp_zu_z`$ to $`f_-`$. The new operator satisfies the hypothesis of Proposition 1. It has the same $`\operatorname{Re}\langle J,f\rangle`$. In (2.5) $`f^1`$ changes by a field of norm at most $`\|e\|`$, $`\rho^1`$ by a field of norm at most $`C\|e\|`$, and $`\rho^2`$ by a field of norm at most $`\Omega\|e\|`$.

## 4. The top eigenvector of a box

Fix $`a=4/W`$ and $`\ell\ge a+5`$. For a finite interval $`\Lambda`$ let $`H_\Lambda`$ be the restriction of $`H`$, $`E`$ its largest eigenvalue, $`\psi`$ the normalized eigenvector, $`P^\Lambda=|\psi\rangle\langle\psi|`$. $`H_\Lambda`$ is a Jacobi matrix, so $`E`$ is simple for every $`g`$ and $`P^\Lambda`$ is a smooth function of $`g`$. Conjugation by $`(-1)^x`$ turns the hopping $`-1`$ into $`+1`$ and does not change absolute values of entries. In this section the hopping is $`+1`$ and $`\psi\gt 0`$.

*Assumption (K).* $`\{A,B\}\subset\Lambda`$, $`3\le d=B-A\le r`$, both at distance at least $`R`$ from the ends of $`\Lambda`$ (counted to the edge site), $`g_x\in[-\ell,\ell-a]`$ for $`x\in\Lambda\setminus\{A,B\}`$, $`g_A,g_B\in[-\ell,\ell+3]`$, $`\max(g_A,g_B)\ge\ell`$.
*Assumption (K1).* The same with a single exceptional site $`A`$, $`g_A\in[\ell,\ell+3]`$.

In both cases $`E\ge W\ell`$ and $`E-Wg_x\ge Wa=4`$ for non-exceptional $`x`$. Let $`\cosh\mu=2`$ and $`\cosh\mu'=\frac32`$, so $`\mu=1.3169...`$ and $`\mu'=0.9624...`$.

**Lemma 4.** (i) Under (K), $`\psi(x)\le e^{-\mu|x-A|}+e^{-\mu|x-B|}`$. Under (K1), $`\psi(x)\le e^{-\mu|x-A|}`$, and $`q=\sum_xx\psi(x)^2`$ satisfies $`|q-A|\le\frac16`$.
(ii) Under (K) the distance $`E-E_2`$ to the second eigenvalue is at least $`\frac23\Upsilon^{-(d-1)}\ge\delta:=\frac23\Upsilon^{-r}`$ with $`\Upsilon=2W\ell+3W+2`$. Under (K1) it is at least 2.
(iii) Let $`T_\perp=(E-H_\Lambda)^{-1}(1-P^\Lambda)`$ be the reduced resolvent. Under (K) or (K1), for an edge site $`x`$ of $`\Lambda`$ and every $`y\in\Lambda`$, $`|T_\perp^2(x,y)|\,\psi(y)\le8\delta^{-2}e^{-\mu'R}`$.

*Proof.* (i) Let $`s(x)=e^{-\mu|x-A|}+e^{-\mu|x-B|}`$. For $`x\ne A,B`$, $`s(x+1)+s(x-1)=4s(x)`$, and $`\psi(x+1)+\psi(x-1)=(E-Wg_x)\psi(x)\ge4\psi(x)`$ with $`\psi=0`$ outside $`\Lambda`$. So $`v=s-\psi`$ satisfies $`v(x+1)+v(x-1)\le4v(x)`$ for $`x\in\Lambda\setminus\{A,B\}`$. Moreover $`v\ge0`$ at $`A,B`$ and outside $`\Lambda`$. At a negative minimum $`x`$ of $`v`$ we would have $`2v(x)\le4v(x)`$, a contradiction. (K1) is the same with one term. Then $`|q-A|\le2\sum_{n\ge1}ne^{-2\mu n}=\frac1{\cosh2\mu-1}=\frac16`$.

(ii) Under (K1) remove the site $`A`$. The remaining matrix is at most $`W(\ell-a)+2=W\ell-2`$, and by interlacing $`E_2\le W\ell-2\le E-2`$. Under (K) let $`\mathcal Q=\Lambda\setminus\{A,B\}`$. Again $`H_{\mathcal Q}\le W\ell-2`$. If $`E_2\lt W\ell-1`$ then $`E-E_2\gt 1`$ and we are done, since $`\Upsilon\ge10`$. Let $`E_2\ge W\ell-1`$. For $`z\ge W\ell-1`$ let $`F(z)=H_{\{A,B\}}+K^*(z-H_{\mathcal Q})^{-1}K`$, a $`2\times2`$ matrix, with $`K`$ the coupling. As $`d\ge3`$, $`A`$ and $`B`$ have no common neighbour and $`\|K\|^2\le2`$. As $`z-H_{\mathcal Q}\ge1`$, $`-2\le F'(z)\le0`$. A number $`z\ge W\ell-1`$ is an eigenvalue of $`H_\Lambda`$ exactly if it is one of $`F(z)`$. Let $`\lambda_1(z)\ge\lambda_2(z)`$ be the eigenvalues of $`F(z)`$. Both are nonincreasing and have slope at least $`-2`$. $`\lambda_1(z)-z`$ is strictly decreasing, so it has one zero. This zero is $`E`$: if $`E=\lambda_2(E)\lt \lambda_1(E)`$, then $`\lambda_1(z)=z`$ would have a root above $`E`$. Hence $`E_2=\lambda_2(E_2)`$, and

```math
E-E_2=\lambda_1(E)-\lambda_2(E)+\lambda_2(E)-\lambda_2(E_2)\ge2|F_{AB}(E)|-2(E-E_2).
```

Only the segment between $`A`$ and $`B`$ contributes to $`F_{AB}(E)=\langle A+1|(E-H_{(A,B)})^{-1}|B-1\rangle=1/\det(E-H_{(A,B)})`$ (cofactor formula with all hoppings 1). The matrix is positive definite, so by Hadamard's inequality its determinant is at most $`\prod(E-Wg_x)\le\Upsilon^{d-1}`$, since $`E\le W(\ell+3)+2`$ and $`g_x\ge-\ell`$. So $`3(E-E_2)\ge2\Upsilon^{-(d-1)}`$.

(iii) Let $`\sigma(x)=e^{-\mu'|x-A|}+e^{-\mu'|x-B|}+e^{-\mu'|x-y|}`$ (without the $`B`$ term under (K1)). *Comparison:* if $`(E-H_\Lambda)u=F`$, $`|F|\le b\sigma`$ and $`\sup|u|\le m`$, then $`|u|\le\max(m,b)\sigma`$. Indeed, let $`c=\max(m,b)`$. At exceptional sites $`c\sigma\ge c\ge|u|`$. At the other sites $`\sigma(x+1)+\sigma(x-1)\le3\sigma(x)`$, so $`4c\sigma(x)-c\sigma(x+1)-c\sigma(x-1)\ge c\sigma(x)\ge|F(x)|`$, while $`(E-Wg_x)|u(x)|\le|u(x+1)|+|u(x-1)|+|F(x)|`$. For $`v=c\sigma-|u|`$ at a negative minimum $`x`$: $`(E-Wg_x)v(x)\ge v(x+1)+v(x-1)\ge2v(x)`$ with $`E-Wg_x\ge4`$, a contradiction. Apply this to $`u_1=T_\perp\delta_y`$: $`(E-H_\Lambda)u_1=\delta_y-\psi(y)\psi`$, which is at most $`2\sigma`$ in absolute value, and $`\|u_1\|\le\delta^{-1}`$. As $`\delta\le1`$, $`|u_1|\le2\delta^{-1}\sigma`$. Then $`u_2=T_\perp u_1`$ satisfies $`(E-H_\Lambda)u_2=u_1`$, $`\|u_2\|\le\delta^{-2}`$, so $`|u_2|\le2\delta^{-2}\sigma`$. For an edge site $`x`$, $`\sigma(x)\psi(y)\le2e^{-\mu'R}+e^{-\mu'|x-y|}(e^{-\mu'|y-A|}+e^{-\mu'|y-B|})\le4e^{-\mu'R}`$, by (i), $`\psi\le1`$ and the triangle inequality. $`\square`$

**Lemma 5 (two boxes).** Let $`\Lambda_0\subset\Lambda`$ be intervals, and let (K1) hold for both with the same site $`A`$. Then $`\|P^{\Lambda_0}-P^\Lambda\|_{HS}\le2e^{-\mu R}`$, and $`\le e^{-\mu R}`$ if they share one end.

*Proof.* Let $`\psi_0,E_0`$ belong to $`\Lambda_0`$, with $`\psi_0`$ extended by 0. $`(H_\Lambda-E_0)\psi_0`$ lives on the at most two sites next to $`\Lambda_0`$, and its norm is at most $`\sqrt2e^{-\mu R}`$ ($`e^{-\mu R}`$ for one end). $`E_0\ge W\ell`$ and all eigenvalues of $`H_\Lambda`$ except the top one are at most $`W\ell-2`$. So the component of $`\psi_0`$ orthogonal to $`\psi`$ has norm $`\sin\vartheta\le\frac12\sqrt2e^{-\mu R}`$, and $`\|P^{\Lambda_0}-P^\Lambda\|_{HS}=\sqrt2\sin\vartheta`$. $`\square`$

**The operators $`Z_y`$.** For $`y\in\Lambda`$ let $`V_y=\partial_yH_\Lambda=W|y\rangle\langle y|`$ and

```math
Z_y=P^\Lambda V_yT_\perp^2-T_\perp^2V_yP^\Lambda .
```

$`Z_y`$ is real and antisymmetric. Since $`T_\perp(E-H_\Lambda)=1-P^\Lambda`$ and $`T_\perp P^\Lambda=0`$,

```math
[H_\Lambda,Z_y]=P^\Lambda V_yT_\perp+T_\perp V_yP^\Lambda=\partial_yP^\Lambda \tag{4.1}
```

(the last step is first order perturbation theory). Under (K) or (K1), for $`x,y\in\Lambda`$,

```math
\|Z_y\|\le2W\delta^{-2},\qquad\|\partial_xP^\Lambda\|\le2W\delta^{-1},\qquad\|\partial_xZ_y\|\le52W^2\delta^{-3}. \tag{4.2}
```

The first two follow from $`\|T_\perp\|\le\delta^{-1}`$, $`\|V_y\|=W`$ and (4.1). For the third, $`T_\perp^2=-\frac1{2\pi i}\oint(z-H_\Lambda)^{-1}(z-E)^{-2}dz`$ on the circle $`|z-E|=\delta/2`$, where $`\|(z-H_\Lambda)^{-1}\|\le2/\delta`$. Differentiate under the integral with the circle held fixed. As $`|\partial_xE|\le W`$, $`\|\partial_xT_\perp^2\|\le\frac\delta2\big(W(2/\delta)^4+2W(2/\delta)^4\big)=24W\delta^{-3}`$. Hence $`\|\partial_xZ_y\|\le2(2W\delta^{-1}\cdot W\delta^{-2}+W\cdot24W\delta^{-3})=52W^2\delta^{-3}`$. By Lemma 4 (i) and (iii) the rows and columns of $`P^\Lambda`$ and $`Z_y`$ at the edge sites have norms at most

```math
2e^{-\mu R}\quad\text{and}\quad10W\delta^{-2}e^{-\mu'R}. \tag{4.3}
```

## 5. One-dimensional profiles

Let $`b=a+2`$. Let $`\beta(u)=c\,e^{-1/(u(1-u))}`$ on $`(0,1)`$ and $`\beta=0`$ elsewhere, with $`\int\beta=1`$.

*Bounds for $`\beta`$:* $`c\le150`$, $`\beta\le3`$ and $`|\beta'|\le12`$. With $`v=2u-1`$, $`1/c=\int_0^1e^{-4/(1-v^2)}dv`$. By Jensen's inequality on $`[v_1,v_2]`$, $`\int_{v_1}^{v_2}e^{-4/(1-v^2)}dv\ge(v_2-v_1)\exp\big(-4\,\frac{\operatorname{artanh}v_2-\operatorname{artanh}v_1}{v_2-v_1}\big)`$. The intervals $`[0,0.3]`$, $`[0.3,0.6]`$, $`[0.6,0.8]`$ give $`1/c\ge0.0067\gt 1/150`$. The maximum of $`\beta`$ is $`ce^{-4}\le2.75`$ at $`u=\frac12`$. With $`s=1/(u(1-u))\ge4`$ we have $`|\beta'|=c\,s^2\sqrt{1-4/s}\,e^{-s}`$. The logarithmic derivative in $`s`$ vanishes exactly if $`s^2-6s+6=0`$, and the root above 4 is $`s=3+\sqrt3`$. The value there is at most $`150\cdot0.0776\le11.7`$. (The computed maxima are about 2.605 and 11.04.)

Define with respect to the Gaussian measure:

- $`h(g)=\beta(g-\ell)/N_1`$ and $`h_+(g)=\beta(g-\ell-2)/N_2`$ with $`\int h\,\gamma=\int h_+\gamma=1`$.
- $`\theta(g)=\int_{-\infty}^{g+\ell}\beta\cdot\int_{-\infty}^{\ell-a-g}\beta`$, $`t=\theta/\int\theta\gamma`$. The support of $`t`$ is $`[-\ell,\ell-a]`$, and $`\theta=1`$ on $`[-\ell+1,\ell-a-1]`$.
- $`\Phi_1,\Phi_2,\Phi_3,\Phi_t`$ by $`\Phi(g)=\gamma(g)^{-1}\int_{-\infty}^gk\gamma`$ with $`k=t-h_+`$, $`k=h-t`$, $`k=h_+-h`$, $`k=1-t`$.

In each case $`\int k\gamma=0`$ and

```math
(\partial-g)\Phi=k. \tag{5.1}
```

The supports of $`\Phi_1,\Phi_2,\Phi_3`$ lie in $`[-\ell,\ell+3]`$, $`[-\ell,\ell+1]`$, $`[\ell,\ell+3]`$. The function $`\Phi_t`$ is smooth on $`\mathbb R`$. For $`|g|\gt \ell`$ it is up to sign the Mills ratio, so $`|\Phi_t|\le\sqrt{\pi/2}`$ and $`|g\Phi_t|\le1`$ there.

Let $`\varpi`$ be the Gaussian measure of the complement of $`[-\ell+1,\ell-a-1]`$, and

```math
M=144e^7(\ell+4)^3e^{4\ell},\qquad q=44\,\ell^3e^{2(a+1)\ell}\gamma(\ell).
```

**Lemma 6.** For $`\ell\ge a+5`$, with norms in $`L^2(\gamma)`$:
(i) $`\varpi\le2\gamma(\ell)e^{(a+1)\ell}`$, $`\int\theta\gamma\ge1-\varpi`$. If $`\varpi\le\frac12`$, then $`1\le\|t\|^2\le1+2\varpi`$ and $`\|t'\|^2\le36\varpi`$.
(ii) If $`\varpi\le\frac12`$, the squared norms of $`h,h',h_+,h_+',\Phi_i,\Phi_i'`$ $`(i=1,2,3)`$ are at most $`M/\gamma(\ell)`$.
(iii) If $`\varpi\le\frac12`$, $`\|\Phi_t\|^2,\|\Phi_t'\|^2\le q`$.

*Proof.* (i) $`\varpi\le2\int_{\ell-a-1}^\infty\gamma\le2\gamma(\ell-a-1)\le2\gamma(\ell)e^{(a+1)\ell}`$. $`\|t\|^2\ge(\int t\gamma)^2=1`$, and $`\|t\|^2\le(\int\theta\gamma)^{-1}\le(1-\varpi)^{-1}\le1+2\varpi`$. $`\theta'`$ is bounded by 3 and vanishes on $`[-\ell+1,\ell-a-1]`$ (its two pieces have disjoint supports), so $`\|t'\|^2\le4\cdot9\varpi`$.
(ii) $`N_1\ge\gamma(\ell+1)`$, so $`\|h\|^2\le\sup h\le3/\gamma(\ell+1)`$ and $`\|h'\|^2\le144\gamma(\ell)/\gamma(\ell+1)^2=144e^{2\ell+1}/\gamma(\ell)`$. $`N_2\ge\gamma(\ell+3)`$, so $`\|h_+\|^2\le3/\gamma(\ell+3)=3e^{3\ell+4.5}/\gamma(\ell)`$ and $`\|h_+'\|^2\le144\gamma(\ell+2)/\gamma(\ell+3)^2=144e^{4\ell+7}/\gamma(\ell)`$. For $`g\lt 0`$ only $`t\le2`$ contributes and $`|\Phi_i|\le2\sqrt{\pi/2}`$. For $`0\le g\le\ell+3`$, $`|\Phi_i|\le1/\gamma(g)`$. So $`\|\Phi_i\|^2\le2\pi+\int_0^{\ell+3}\gamma^{-1}\le(\ell+4)/\gamma(\ell+3)`$, as $`1/\gamma(\ell+3)\ge2\pi`$. From $`\Phi_i'=g\Phi_i+k`$, $`\|\Phi_i'\|^2\le3(\ell+3)^2\|\Phi_i\|^2+3\cdot(\text{two of }\|t\|^2,\|h\|^2,\|h_+\|^2)\le3(\ell+4)^3/\gamma(\ell+3)`$, because $`(\ell+4)^3-(\ell+3)^2(\ell+4)=(\ell+4)(2\ell+7)\ge6`$. All these are below $`M/\gamma(\ell)`$.
(iii) $`t\ge1`$ on $`[-\ell+1,\ell-a-1]`$, and $`\int(1-t)\gamma=0`$, so $`|\int_{-\infty}^g(1-t)\gamma|\le\int(1-t)_+\gamma\le\varpi`$. Thus $`\int_{-\ell}^\ell\Phi_t^2\gamma\le2\ell\varpi^2/\gamma(\ell)`$ and $`\int_{|g|\gt \ell}\Phi_t^2\gamma\le\frac\pi2\varpi`$. Also $`\Phi_t'=g\Phi_t+1-t`$, $`\|1-t\|^2\le4\varpi^2+\varpi`$ (note $`|1-t|\le1`$, and $`|1-t|\le2\varpi`$ on $`[-\ell+1,\ell-a-1]`$), so $`\|\Phi_t'\|^2\le2(2\ell^3\varpi^2/\gamma(\ell)+\varpi)+2(4\varpi^2+\varpi)\le4\ell^3\varpi^2/\gamma(\ell)+8\varpi`$. Insert (i): both are at most $`(16\ell^3e^{2(a+1)\ell}+16e^{(a+1)\ell})\gamma(\ell)\le q`$. $`\square`$

## 6. The test operator

**Parameters.** Given $`\Omega`$ small, let $`R=\lceil2\ln(1/\Omega)\rceil`$, $`r=\lfloor R/\ln R\rfloor`$, and let $`\ell\gt b`$ be the solution of

```math
R=e^{\ell^2/2-b\ell}=\frac{e^{-b\ell}}{\sqrt{2\pi}\,\gamma(\ell)} . \tag{6.1}
```

Then $`\ell=b+\sqrt{b^2+2\ln R}\le2b+\sqrt{2\ln R}`$ and $`\ell\to\infty`$ as $`\Omega\to0`$. By Lemma 6 (i), $`R\varpi\le\frac2{\sqrt{2\pi}}e^{(a+1-b)\ell}\le e^{-\ell}`$. We take $`\Omega`$ so small that $`r\ge6`$, $`\ell\ge a+5`$ and $`\varpi\le\frac12`$. Every power of $`1/\gamma(\ell+3)`$, $`e^\ell`$, $`R`$ is at most $`R^C`$. By $`\ln(1/\delta)=\ln\frac32+r\ln\Upsilon\le C\frac{R\ln\ln R}{\ln R}=o(R)`$, for every $`\epsilon\gt 0`$

```math
R^C\delta^{-C}\le\Omega^{-\epsilon}\quad\text{for small }\Omega,\qquad e^{-\mu R}\le e^{-\mu'R}\le\Omega^{2\mu'}\le\Omega^{1.92}. \tag{6.2}
```

**Pieces.** Let $`\mathcal D=\{d\in\mathbb Z:r/2\lt d\le r\}`$, $`\Lambda_0=[-R,R]`$, $`\Lambda_d=[-R,d+R]`$, $`T_d=\prod_{x\in\Lambda_d\setminus\{0,d\}}t(g_x)`$. For $`d\in\mathcal D`$ (so $`d\ge3`$ as $`r\ge6`$) define scalar fields $`w^{(1)},w^{(2)},w^{(3)}`$ with one nonzero component each:

1. raise $`g_d`$: $`w^{(1)}_d=h(g_0)\Phi_1(g_d)T_d`$,
2. lower $`g_0`$: $`w^{(2)}_0=\Phi_2(g_0)h_+(g_d)T_d`$,
3. lower $`g_d`$ from $`[\ell+2,\ell+3]`$ to $`[\ell,\ell+1]`$: $`w^{(3)}_d=t(g_0)\Phi_3(g_d)T_d`$.

By (5.1) their divergences are $`h(g_0)(t-h_+)(g_d)T_d`$, $`(h-t)(g_0)h_+(g_d)T_d`$, $`t(g_0)(h_+-h)(g_d)T_d`$, with sum

```math
m_d^{\rm in}-m_d^{\rm out},\qquad m_d^{\rm in}=h(g_0)\prod_{x\in\Lambda_d\setminus0}t(g_x),\quad m_d^{\rm out}=h(g_d)\prod_{x\in\Lambda_d\setminus d}t(g_x). \tag{6.3}
```

On the supports of $`w^{(1)},w^{(2)},w^{(3)}`$ assumption (K) holds for $`\Lambda_d`$ with $`A=0`$, $`B=d`$. In 1 and 2, $`\max(g_0,g_d)\ge\ell`$ because $`g_0\ge\ell`$, respectively $`g_d\ge\ell+2`$. In 3, $`g_d\ge\ell`$. On the supports of $`m^{\rm in}_d`$ and $`m^{\rm out}_d`$ (K1) holds.

*Window pieces.* Let $`m_0=h(g_0)\prod_{x\in\Lambda_0\setminus0}t(g_x)`$ and $`z_i=R+i`$, $`1\le i\le d`$, the sites of $`\Lambda_d\setminus\Lambda_0`$. Put $`w^{(4)}_{z_i}=m_0\prod_{j\lt i}t(g_{z_j})\,\Phi_t(g_{z_i})`$. Then $`\operatorname{div}w^{(4)}=m_0\sum_i\prod_{j\lt i}t(g_{z_j})(1-t(g_{z_i}))=m_0-m_d^{\rm in}`$. In the same way there is a field $`w^{(5)}`$ on the $`d`$ sites of $`\Lambda_d\setminus(d+\Lambda_0)`$ with $`\operatorname{div}w^{(5)}=-(m_0^{[d]}-m^{\rm out}_d)`$, where $`m_0^{[d]}`$ is $`m_0`$ translated by $`d`$.

**Definition.** For a local operator $`\varphi`$ let $`\Sigma\varphi`$ denote the sum of its translates by all $`n\in\mathbb Z`$, which is covariant. Let $`P^{(d)}=P^{\Lambda_d}`$ and $`Z^{(d)}_y`$ be the operators of Section 4 for $`\Lambda_d`$. For the window pieces we use the boxes $`\Lambda_0`$ and $`d+\Lambda_0`$. Write $`P^{[k]}`$, $`Z^{[k]}_y`$ ($`k=1,\dots,5`$) for the projection and the operators $`Z_y`$ of the box that belongs to piece $`k`$, with $`Z_y=0`$ for $`y`$ outside this box. Define $`f`$ by

```math
f^1=\Sigma\sum_{d,k}w^{(k)}P^{[k]},\qquad f^0=i\Omega\,\Sigma\sum_{d,k}\sum_xw^{(k)}_xZ^{[k]}_x,\qquad f^2_{xy}=\frac{i\Omega}2\Sigma\sum_{d,k}\big(w^{(k)}_xZ^{[k]}_y+w^{(k)}_yZ^{[k]}_x\big).
```

(For the fields, $`\Sigma`$ also shifts the indices.) All entries are smooth. All coordinates except the $`g_{z_i}`$ of the window pieces have compact support, and in those $`\Phi_t`$ and its derivatives have polynomial growth. So $`f`$ is nice. $`f^0=iZ`$ with $`Z`$ real antisymmetric. For $`k=4,5`$ the moving sites lie outside the box, so these pieces do not contribute to $`f^0`$.

**Residual at level 0.** Let $`H_\Lambda`$ be the box Hamiltonian of a piece. By (4.1), $`i[H_\Lambda,i\Omega w_xZ_x]=-\Omega w_x\partial_xP`$, and $`\operatorname{div}(wP)=(\operatorname{div}w)P+\sum_xw_x\partial_xP`$. So $`\rho^0=\Omega e`$ with

```math
e=\Sigma\sum_d\Big\{\sum_{k\le3}\sum_xi[H-H_{\Lambda_d},iw_x^{(k)}Z^{(d)}_x]+(m_d^{\rm in}-m_d^{\rm out})P^{(d)}+(m_0-m_d^{\rm in})P^{\Lambda_0}-(m_0^{[d]}-m^{\rm out}_d)P^{d+\Lambda_0}\Big\}.
```

The terms $`m_0P^{\Lambda_0}`$ and $`m_0^{[d]}P^{d+\Lambda_0}`$ are translates of each other and cancel in $`\Sigma`$. What remains is

```math
e=\Sigma\sum_d\Big\{\sum_{k\le3}\sum_xi[H-H_{\Lambda_d},iw_x^{(k)}Z^{(d)}_x]+m_d^{\rm in}(P^{(d)}-P^{\Lambda_0})-m_d^{\rm out}(P^{(d)}-P^{d+\Lambda_0})\Big\}. \tag{6.4}
```

**Gain.** Let $`\mathbf x`$ be restricted to $`\Lambda_d`$ and $`q_d(g)=\operatorname{tr}(\mathbf xP^{(d)})`$. For an operator $`\varphi`$ supported on $`\Lambda_d\times\Lambda_d`$, $`\langle J,\Sigma\varphi\rangle=\mathbb E\operatorname{tr}(J\varphi)=\mathbb E\operatorname{tr}(i[H_{\Lambda_d},\mathbf x]\varphi)=-\mathbb E\operatorname{tr}(\mathbf x\,i[H_{\Lambda_d},\varphi])`$. Hence

```math
\langle J,f\rangle=\Omega\sum_d\mathbb E\sum_{k\le3}\sum_xw_x^{(k)}\partial_xq_d=-\Omega\sum_d\mathbb E\,q_d(m_d^{\rm in}-m_d^{\rm out})=\Omega\sum_d\big(\mathbb E[m_d^{\rm out}q_d]-\mathbb E[m_d^{\rm in}q_d]\big).
```

$`m^{\rm in}_d`$ and $`m^{\rm out}_d`$ are probability densities. By Lemma 4 (i), $`|q_d|\le\frac16`$ on the support of $`m_d^{\rm in}`$ and $`|q_d-d|\le\frac16`$ on that of $`m_d^{\rm out}`$. $`\mathcal D`$ has at least $`r/2`$ elements with mean at least $`3r/4`$, so for $`r\ge6`$

```math
\langle J,f\rangle\ge\Omega\sum_{d\in\mathcal D}(d-\tfrac13)\ge\Omega\,\frac r2\Big(\frac{3r}4-\frac13\Big)\ge\frac{\Omega r^2}3 . \tag{6.5}
```

## 7. The leading cost

For a covariant field, $`\sum_z\|F_z\|^2=\mathbb E\|F_0\|_{HS}^2`$, where $`F_0`$ is the full operator with index $`z=0`$ (use covariance and sum over $`z`$). So we count all pieces whose moving site is 0. Let

```math
\mathcal L=\sum_x\|f_x^1\|^2+\sum_{x,y}\Big\|\Sigma\sum_{d,k}\partial_yw_x^{(k)}P^{[k]}\Big\|^2 .
```

**Lemma 7.** For small $`\Omega`$, $`\mathcal L\le81\,r\,M^2/\gamma(\ell)^2`$.

*Proof.* Products of factors $`t`$ in different variables: the squared norm of a product of at most $`|\Lambda_d|\le4R`$ factors $`t`$ is at most $`(1+2\varpi)^{4R}\le e^{8R\varpi}\le e^{8e^{-\ell}}\le2`$. Replacing one $`t`$ by $`t'`$ and summing over the site gives at most $`2\cdot4R\cdot36\varpi\le288e^{-\ell}\le2`$ (as $`\|t\|\ge1`$ and $`\ell\ge5`$). Projections have $`\|P\|_{HS}=1`$. By $`(\sum_{k=1}^5a_k)^2\le5\sum a_k^2`$ we treat the five families separately. Write $`\Gamma=M/\gamma(\ell)`$.

*Family 1.* Moving site 0, high site $`-d`$: $`h(g_{-d})\Phi_1(g_0)\times(\text{factors }t)\times P`$. For $`d\ne d'`$ in $`\mathcal D`$ the term with $`d'`$ contains the factor $`t(g_{-d})`$, since $`-d`$ is in its window ($`r\lt R`$) and is not one of its two special sites. The supports of $`h`$ and $`t`$ are disjoint. So the terms with different $`d`$ have disjoint supports in $`g`$, also after a derivative in any $`g_y`$. Hence the squared norms add. For one $`d`$: the value gives at most $`2\Gamma^2`$, the derivatives in the two special sites $`2\Gamma^2+2\Gamma^2`$, the derivatives in the other sites $`2\Gamma^2`$. The total is at most $`8r\Gamma^2`$.

*Family 2.* Moving site 0, high site $`d`$: $`\Phi_2(g_0)h_+(g_d)\cdots`$. The same argument gives $`8r\Gamma^2`$.

*Family 3.* $`t(g_{-d})\Phi_3(g_0)\cdots`$. By the triangle inequality over at most $`r`$ values of $`d`$: $`r^2\cdot(2+2+2)\Gamma=6r^2\Gamma`$.

*Families 4 and 5.* Moving site 0, high site at distance $`R+i`$, $`1\le i\le r`$. For different $`i`$ the supports are disjoint, because the high site of one term is in the window $`\Lambda_0`$ (translated) of the other. For fixed $`i`$ there are at most $`r`$ values of $`d`$. So each family gives at most $`r\cdot r^2\cdot(2+2+2+2)\Gamma q=8r^3\Gamma q`$.

Together $`\mathcal L\le80r\Gamma^2+30r^2\Gamma+80r^3\Gamma q`$. By $`r\le R`$ and (6.1), $`r\le e^{-b\ell}/\gamma(\ell)`$, so $`30r^2\Gamma\le30r\Gamma^2/M`$ and $`80r^3\Gamma q\le80r\Gamma\cdot44\ell^3e^{2(a+1-b)\ell}/\gamma(\ell)=80\cdot44\,\ell^3e^{-2\ell}\,r\Gamma^2/M`$. Both are below $`r\Gamma^2/2`$, since $`M\ge10^5`$. $`\square`$

## 8. The remainders and the end of the proof

**Lemma 8.** For every $`\epsilon\gt 0`$ and small $`\Omega`$ the operator $`f`$ of Section 6 satisfies

```math
\|e\|\le\Omega^{1.92-\epsilon},\qquad\Big(\sum_y\|\rho^1_y\|^2\Big)^{1/2}\le\Omega^{1.92-\epsilon}+\Omega^{2-\epsilon},
```

```math
\Big(\sum_{x,y}\|f^2_{xy}\|^2\Big)^{1/2}\le\Omega^{1-\epsilon},\qquad\Big(\sum_{x,y,z}\|\partial_zf^2_{xy}\|^2\Big)^{1/2}\le\Omega^{1-\epsilon},
```

```math
\rho^2_{xy}=\frac\Omega2\,\Sigma\sum_{d,k}\big(\partial_yw^{(k)}_x+\partial_xw^{(k)}_y\big)P^{[k]}+\tilde\rho_{xy},\qquad\Big(\sum\|\tilde\rho_{xy}\|^2\Big)^{1/2}\le\Omega^{2.92-\epsilon}.
```

*Proof.* *Step 1, counting.* A piece lives on a box of at most $`4R`$ sites. Up to translation there are at most $`5r`$ pieces, and each index of a piece takes at most $`4R`$ values. For a local operator $`\varphi`$ on $`\Lambda\times\Lambda`$, Cauchy-Schwarz over the at most $`|\Lambda|`$ translates that meet a given site gives $`\|\Sigma\varphi\|^2\le|\Lambda|\,\mathbb E\|\varphi\|_{HS}^2`$. The same holds for fields when one index is held fixed. The HS norm is at most $`(4R)^{1/2}`$ times the operator norm. So the norm of a sum over all pieces, indices and translates is at most a fixed power of $`R`$ times the largest operator norm of one term.

*Step 2, the scalar factors.* $`|w^{(k)}_x|`$, $`|\partial_yw^{(k)}_x|`$ and $`|g_xw_x^{(k)}|`$ are at most $`R^C`$. Indeed, products of factors $`t\le(1-\varpi)^{-1}`$ are at most 2. $`h`$, $`h_+`$, $`\Phi_i`$ and their first derivatives are at most $`C\ell\,\gamma(\ell+3)^{-2}`$. $`|\Phi_t|\le\varpi/\gamma(\ell)\le2e^{(a+1)\ell}`$ for $`|g|\le\ell`$, and for $`|g|\gt \ell`$ the bounds after (5.1) hold. By (6.1) all these are at most $`R^C`$. The densities $`m_0,m_d^{\rm in},m_d^{\rm out}`$ are also at most $`R^C`$.

*Step 3, edges.* For an operator $`\varphi`$ on $`\Lambda\times\Lambda`$, $`[H-H_\Lambda,\varphi]`$ contains only the two hops across the ends of $`\Lambda`$. Its norm is at most twice the sum of the norms of the edge rows and columns of $`\varphi`$. For $`\varphi=P`$ and $`\varphi=Z_y`$ these are bounded in (4.3).

*Step 4, the terms.* Let $`\kappa`$ stand for a factor of at most $`R^C`$, which may differ from place to place. The last column is the square of the norm times the weight in (2.5), divided by $`\Omega`$, that is, the contribution to $`Q/\Omega`$.

| Term | Source | One piece | Norm | Contribution to $`Q/\Omega`$ |
|---|---|---|---|---|
| $`f^1`$ | main | $`wP`$ | $`\mathcal L_1^{1/2}`$ | $`\mathcal L_1`$ |
| main part of $`\rho^2`$ | (2.3) | $`\frac\Omega2(\partial_yw_x+\partial_xw_y)P`$ | $`\Omega\mathcal L_2^{1/2}`$ | $`\mathcal L_2`$ |
| $`i[H,f^1_y]`$ | (2.2) | $`w_y\,i[H-H_\Lambda,P]`$ | $`\kappa e^{-\mu R}`$ | $`\kappa\Omega^{-2}e^{-2\mu R}`$ |
| $`\Omega\partial_yf^0`$ | (2.2) | $`i\Omega^2\partial_y(w_xZ_x)`$ | $`\kappa\Omega^2\delta^{-3}`$ | $`\kappa\Omega^2\delta^{-6}`$ |
| $`2\Omega\sum_x(\partial_x-g_x)f^2_{xy}`$ | (2.2) | $`i\Omega^2(\partial_x-g_x)(w_xZ_y+w_yZ_x)`$ | $`\kappa\Omega^2\delta^{-3}`$ | $`\kappa\Omega^2\delta^{-6}`$ |
| $`f^2`$ | $`4\Omega\sum\Vert f^2\Vert^2`$ | $`\frac{i\Omega}2(w_xZ_y+w_yZ_x)`$ | $`\kappa\Omega\delta^{-2}`$ | $`\kappa\Omega^2\delta^{-4}`$ |
| $`\partial_zf^2`$ | $`2\Omega\sum\Vert\partial f^2\Vert^2`$ | $`\frac{i\Omega}2\partial_z(w_xZ_y+w_yZ_x)`$ | $`\kappa\Omega\delta^{-3}`$ | $`\kappa\Omega^2\delta^{-6}`$ |
| $`\tilde\rho`$ | (2.3) | $`i[H-H_\Lambda,\frac{i\Omega}2(w_xZ_y+w_yZ_x)]`$ | $`\kappa\Omega\delta^{-2}e^{-\mu'R}`$ | $`\kappa\delta^{-4}e^{-2\mu'R}`$ |
| $`e`$, first part | (6.4) | $`i[H-H_\Lambda,iw_xZ_x]`$ | $`\kappa\delta^{-2}e^{-\mu'R}`$ | through $`u`$ |
| $`e`$, second part | (6.4) | $`m(P-P')`$ | $`\kappa e^{-\mu R}`$ | through $`u`$ |
| $`u`$, added to $`f^1`$ | Lemma 2 | | $`\Vert e\Vert`$ | $`\Vert e\Vert^2`$ |
| $`i[H,u_y]`$, added to $`\rho^1`$ | Lemma 2 | | $`C\Vert e\Vert`$ | $`C\Omega^{-2}\Vert e\Vert^2`$ |
| $`\Omega\,\partial u`$, added to $`\rho^2`$ | Lemma 2 | | $`\Omega\Vert e\Vert`$ | $`\Vert e\Vert^2`$ |

Terms that add up inside one norm in (2.5) are combined with the triangle inequality in (8.1). By (6.2), $`\kappa\delta^{-C}\le\Omega^{-\epsilon}`$, $`e^{-\mu'R}\le\Omega^{1.92}`$ and $`e^{-\mu R}\le\Omega^{2.6}`$. So every contribution other than $`\mathcal L_1`$ and $`\mathcal L_2`$ is at most $`\Omega^{1.8}`$ for small $`\Omega`$. The largest are the edge terms with $`\Omega^{-2}\Vert e\Vert^2\le\Omega^{1.84-\epsilon}`$. The entries of the column "Norm" are the statements of the Lemma.

*Step 5, why the entries hold.* Rows 4 to 7: use (4.2) and Step 2. In $`(\partial_x-g_x)f^2_{xy}`$ the factor $`g_x`$ meets either $`w_x`$, which is covered by Step 2, or $`w_yZ_x`$ with $`x`$ in the box, where $`|g_x|\le\ell+3`$. Row 3: $`P`$ commutes with $`H_\Lambda`$, so $`i[H,w_yP]=w_yi[H-H_\Lambda,P]`$, and Step 3 with (4.3) applies. Rows 8 and 9: Step 3 with (4.3). Row 10: Lemma 5, since (K1) holds for both boxes on the supports of $`m_d^{\rm in}`$ and $`m_d^{\rm out}`$. Rows 2 and 8 together are (2.3): by (4.1), $`i[H_\Lambda,\frac{i\Omega}2(w_xZ_y+w_yZ_x)]=-\frac\Omega2(w_x\partial_yP+w_y\partial_xP)`$. For $`y`$ outside the box both $`Z_y`$ and $`\partial_yP`$ vanish. These terms cancel the derivatives of $`P`$ in $`\frac\Omega2(\partial_y(w_xP)+\partial_x(w_yP))`$. What is left is the main part and $`\tilde\rho`$. $`\square`$

**End of the proof.** Let $`\hat f`$ be $`f_-`$ plus the correction of Section 3. Then $`\langle J,\hat f\rangle=\langle J,f\rangle\ge\Omega r^2/3`$ and $`\rho^0(\hat f)=0`$. By (2.5), Lemma 3, the Consequence in Section 3, and Lemma 8 with $`\epsilon=0.02`$,

```math
Q(\hat f)\le\Omega\Big[\big(\mathcal L_1^{1/2}+\Omega^{1.9}\big)^2+\big(\mathcal L_2^{1/2}+2\Omega^{1.9}\big)^2+C\Omega^{-2}\Omega^{3.8}+4\Omega^{1.96}+2\Omega^{1.96}\Big],\qquad\mathcal L_1+\mathcal L_2=\mathcal L . \tag{8.1}
```

The first two brackets are the terms with $`f^1`$ and $`\rho^2`$ (symmetrization does not increase the norm, so the main term of $`\rho^2`$ has norm at most $`\Omega\mathcal L_2^{1/2}`$, and the changes are at most $`\Omega^{1.9}`$ after division by $`\Omega`$). The third is $`\Omega^{-2}\sum\|\rho^1_y\|^2`$. As $`\mathcal L\le R^C`$, for small $`\Omega`$

```math
Q(\hat f)\le\Omega(\mathcal L+1)\le82\,\Omega\,rM^2/\gamma(\ell)^2 . \tag{8.2}
```

Proposition 1 gives

```math
D^-\ge\frac{\Omega^2r^4/9}{82\,\Omega\,rM^2/\gamma(\ell)^2}=\Omega\,\mathcal B_W,\qquad\mathcal B_W=\frac{r^3\gamma(\ell)^2}{738\,M^2}. \tag{8.3}
```

By (6.1), $`\ell^2=2\ln R+2b\ell`$. So $`\ln\mathcal B_W=3\ln r-\ell^2-\ln(2\pi)-\ln738-2\ln M`$, and with $`r\ge\frac{R}{\ln R}-1`$ for small $`\Omega`$

```math
\ln\mathcal B_W\ \ge\ \ln R-3\ln\ln R-(2b+8)\ell-6\ln(\ell+4)-35,\qquad b=\frac4W+2 . \tag{8.4}
```

(The constant is $`\ln(2\pi)+\ln738+2\ln144+14=32.38...`$, and the rest covers the integer part in $`r`$.) Since $`\ell\le2b+\sqrt{2\ln R}`$ and $`R\ge2\ln(1/\Omega)`$, the right side is at least $`\ln\ln(1/\Omega)-C\sqrt{\ln\ln(1/\Omega)}`$ for small $`\Omega`$ (the function $`\ln R-C\sqrt{\ln R}`$ is increasing for large $`R`$). This is the Theorem. $`\blacksquare`$

The order of limits is the one in the question. In Proposition 1 the limit $`\eta\to0`$ is taken at fixed $`\Omega`$ on the infinite chain, and only then $`\Omega\to0`$. Boxes appear only inside the test operator.

## 9. Every damping, and the relation to earlier formulas

**Corollary.** Let $`\omega,\zeta\gt 0`$ and let the noise be $`dg=\omega p\,ds`$, $`dp=-(\omega g+\zeta p)ds+\sqrt{2\zeta}\,dB`$. The Theorem holds, with $`C`$ and $`\Omega_0`$ that depend on $`W,\omega,\zeta`$.

*Proof.* Now $`L=\omega X-\zeta N`$. The measure is the same, and the time reversal $`p\to-p`$ works as before. So Sections 1 and 2 hold with $`G_a=i[H,\cdot]+\Omega\omega X`$ and $`S=\Omega\zeta N`$. Put $`\Omega'=\Omega\omega`$. Formulas (2.1) to (2.4) hold with $`\Omega'`$ in place of $`\Omega`$. In (2.5) the terms with $`f^1`$, $`f^2`$ get the factor $`\zeta/\omega`$ and the other terms the factor $`\omega/\zeta`$, relative to the formula with $`\Omega'`$. The same test operator with $`\Omega'`$ gives $`D^-\ge\Omega'\mathcal B_W/\max(\zeta/\omega,\omega/\zeta)`$, with $`R=\lceil2\ln(1/\Omega')\rceil`$. $`\square`$

- *Paul and Amir, arXiv:1812.04166.* Same Hamiltonian with hopping $`T`$ and noise strength $`W`$, noise $`m\ddot x+\eta\dot x+kx=`$ white noise. Their parameters give $`\omega=c/\tau`$ and $`\zeta=(c^2+1)/\tau`$ with $`c\ge1`$, so their noise is covered by the Corollary (after division of the energies by $`T`$, with $`\Omega\propto1/\tau`$). Their approximate formula counts Landau-Zener crossings of nearest neighbours and tends to $`c/(\pi\tau)`$ for $`\tau\to\infty`$. So it predicts a bounded $`D\tau`$. The Corollary shows that $`D\tau\to\infty`$ as $`\tau\to\infty`$ at fixed $`T`$, $`W`$ and $`c`$. There is no conflict with their numerics, which stop at finite $`\tau`$.
- *Relaxation-time formula, arXiv:1505.02686, Eq. (24).* If $`\tau_{\rm in}=c/\Omega`$ with fixed $`c`$, it gives a finite limit of $`D/\Omega`$. This cannot be the true asymptotics for the present model.
- *Fröhlich and Schenker, arXiv:1506.01921, Section IV.* There the disorder is static and the noise is a separate weak term of strength $`g`$. Upper and lower bounds linear in $`g`$ hold. Here the disorder itself moves, and the linear upper bound fails.
- *Tcheremchantsev, mp_arc 97-570, published in Commun. Math. Phys. 196, 105 (1998).* For the Anderson model with Markov potentials he proves $`0\lt C_1\le D(z)\le C_2\lt \infty`$ in $`d=1`$, uniformly in $`z\in(0,1/3]`$, where $`z`$ plays the role of $`\eta`$. This is an earlier rigorous lower bound on the averaged diffusion constant. He assumes a self-adjoint generator with discrete spectrum and a bounded potential. The present noise has a generator that is not self-adjoint, and the potential is unbounded. His statement does not give the dependence of $`C_1`$ on the rate of the noise, and a remark in the paper concerns fast noise only.
- *Borgonovi and Shepelyansky, Phys. Rev. E 51, 1026 (1995).* They report $`D\propto\omega^{2/3}`$ from a heuristic argument and numerics. The divergence is therefore a known prediction. The Theorem proves the divergence. It does not decide between a power law and $`\Omega`$ times a power of $`\ln(1/\Omega)`$.

**What is not claimed.** The exponent of the logarithm is not claimed to be sharp. No upper bound on $`D^+`$ is proved. The spread within one lattice time, $`\mathbb E\sum_xx^2|\psi_{s/\Omega}(x)|^2`$ at fixed $`s`$ (Milestone 2 of the problem), is a separate statement and is not treated. The mechanism used (rare high sites) is a proof device. $`\mathcal B_W`$ exceeds 1 only at extremely small $`\Omega`$, so the estimate says nothing about simulations at accessible rates.
