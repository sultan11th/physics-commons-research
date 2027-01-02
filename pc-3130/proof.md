# Primary operators of degree N and zero modes in the Kraichnan model: full statement and proof

## 0. Setting, definitions and results

### 0.1 The ideal problem

Fix $`d\ge 2`$, $`N\ge 2`$, $`0\lt \xi\lt 2`$. Put $`\gamma=2-\xi`$. Translation-invariant functions of $`N`$ points are functions on $`V=(\mathbb R^d)^N/\mathbb R^d`$, a space of dimension $`D=(N-1)d\ge2`$, with norm $`|x|^2=\min_c\sum_n|x_n-c|^2`$. Write $`x_{ij}=x_i-x_j`$, $`\rho(x)=\min_{i\lt j}|x_{ij}|`$, $`\Sigma=\{\rho=0\}`$ (the coincidence set), $`B_r=\{|x|\lt r\}`$ and $`Q_r=(-r^{\gamma},0)\times B_r`$. The gradient of a function on $`V`$ is a vector $`a=(a_1,\dots,a_N)`$ with $`\sum_n a_n=0`$.

Let $`K^{ij}(k)=c\,|k|^{-d-\xi}(\delta^{ij}-k^ik^j/|k|^2)`$ and $`d^{ij}(r)=\int(1-\cos k\cdot r)K^{ij}(k)\,dk`$. This is the increment covariance $`D_1[(d-1+\xi)\delta^{ij}r^\xi-\xi r^ir^jr^{\xi-2}]`$. The inertial operator is $`M=-\sum_{n\lt m}d^{ij}(x_{nm})\partial_{n,i}\partial_{m,j}`$. As $`d^{ij}`$ is divergence free and $`\sum a_n=0`$, one has $`M=\nabla\cdot A\nabla`$ with

```math
A(x)[a,a]=\tfrac12\int c|k|^{-d-\xi}\Big|\Pi_k\sum_n a_ne^{ik\cdot x_n}\Big|^2dk,\qquad \Pi_k=1-\hat k\hat k^T. \tag{1}
```

$`A`$ is homogeneous of degree $`\xi`$ and continuous. The ideal evolution of equal-time correlation functions without forcing is $`\partial_tC=MC`$.

**Zero modes.** $`W_{loc}`$ is the set of $`u\in L^2_{loc}(V)`$ with $`\nabla u\in L^1_{loc}(V\setminus\Sigma)`$ and $`A^{1/2}\nabla u\in L^2_{loc}(V)`$. Equations are understood weakly, $`\int A\nabla u\cdot\nabla\phi=-\int g\phi`$ for $`Mu=g`$ and $`\phi\in C_c^\infty(V)`$. A function is *generalised homogeneous* if it lies in a finite-dimensional dilation-invariant space of functions on which $`u\mapsto u(\lambda\cdot)`$ is continuous in $`\lambda`$. (Such functions are finite sums of terms $`|x|^z\log^k|x|\,\varphi(x/|x|)`$.) Let

- $`F`$ = the space of generalised homogeneous $`f\in W_{loc}`$ for which there are $`f=f_0,f_1,\dots,f_k=0`$ in $`W_{loc}`$ with $`Mf_j=f_{j+1}`$,
- $`Z=\{f\in F:Mf=0\}`$, the zero modes.

$`E`$ denotes the generator of dilations, $`f(\lambda x)=(\lambda^Ef)(x)`$. $`F_z`$ and $`Z_z`$ are the generalised eigenspaces of $`E`$ for the degree $`z`$, $`F_{\lt s}=\bigoplus_{\mathrm{Re}z\lt s}F_z`$, and $`F_{\ge s}`$ is defined in the same way. Theorem 1 shows that the class $`F`$ is exactly the class of locally bounded solutions. This is the regularity of stationary scalar moments, which are bounded functions. The elements of $`F`$ outside $`Z`$ are the slow modes of Bernard, Gawedzki and Kupiainen.

The groups $`S_N`$ and $`O(d)`$ act on $`V`$ and commute with $`M`$ and $`E`$. For one scalar field only $`S_N`$-symmetric functions occur. For $`N`$ different scalars in the same flow every $`S_N`$ sector occurs. Every statement below holds for the whole space and for each sector, because every construction commutes with $`\Gamma=S_N\times O(d)`$.

### 0.2 The regularised theory and local operators

Products of derivatives of $`\theta`$ at one point need a smooth theory. Let $`\chi`$ be a radial function, $`0\le\chi\le1`$, $`1-\chi(k)=O(|k|^2)`$ at $`0`$, $`\chi(k)\le Ce^{-c_0|k|}`$ with $`c_0\gt 0`$. Let $`\kappa\gt 0`$. For $`\varepsilon\gt 0`$ let

```math
A^\varepsilon(x)[a,a]=\kappa\varepsilon^\xi|a|^2+\tfrac12\int c|k|^{-d-\xi}\chi(\varepsilon k)\Big|\Pi_k\sum_na_ne^{ik\cdot x_n}\Big|^2dk,\qquad M^\varepsilon=\nabla\cdot A^\varepsilon\nabla . \tag{2}
```

This is the model with molecular diffusivity proportional to $`\varepsilon^\xi`$ and a velocity spectrum cut off exponentially at wave number $`1/\varepsilon`$. The ratio of the viscous and the diffusive scale is fixed and arbitrary. The dissipation scale is $`\varepsilon`$. By scaling $`A^\varepsilon(x)=\varepsilon^\xi A^1(x/\varepsilon)`$. Since $`\sum a_n=0`$, the integral in (2) equals $`-\frac12\sum_{n,m}a_nd_\chi(x_{nm})a_m`$ with $`d_\chi(r)=\int(1-\cos k\cdot r)K\chi(\varepsilon\cdot)\,dk`$. This is real analytic in $`r`$ because of the exponential decay. So $`M^\varepsilon`$ is uniformly elliptic on bounded sets with real-analytic coefficients.

**No infrared cutoff.** As in the source, the velocity has the spectrum $`K`$ down to $`k=0`$. It is defined through its increments, and only $`d_\chi`$ enters (2). A finite integral scale $`L`$ changes the increment covariance at distance $`r`$ by a term of relative size $`(r/L)^{2-\xi}`$. That model is not treated here.

**States.** A state is a homogeneous random field $`\theta_0`$ (or $`N`$ fields), bounded with bounded derivatives, independent of the velocity. Its $`N`$-point function $`C`$ is a bounded function on $`V`$. In the regularised theory the $`N`$-point function at time $`t`$ is $`C^\varepsilon(t)=e^{tM^\varepsilon}C`$ (the closed equation of the Kraichnan model). It is smooth for $`t\gt 0`$ and

```math
\Big\langle\prod_{n=1}^N\partial^{\alpha_n}\theta_t(x)\Big\rangle=\Big(\prod_n\partial^{\alpha_n}_{x_n}C^\varepsilon(t)\Big)(0). \tag{3}
```

A local polynomial of degree $`N`$ is $`P=\sum_{|\alpha|\le m}p_\alpha\prod_n\partial^{\alpha_n}\theta`$, and $`\langle P\rangle=(P(\partial)C^\varepsilon(t))(0)`$. Total derivatives have average zero, so local polynomials are considered modulo total derivatives, as in the source, where the derivatives of an operator are not counted as primaries.

**Definition (renormalised local operators).** Let $`P_\varepsilon`$ be local polynomials of degree $`N`$ with a fixed order $`m`$ and coefficients $`|p_\alpha(\varepsilon)|\le C\varepsilon^{-q}`$ for some $`q`$. Suppose that $`\Theta(C,t)=\lim_{\varepsilon\to0}\langle P_\varepsilon\rangle`$ exists for all states and all $`t\gt 0`$. Then $`\Theta`$ is called a renormalised local operator of degree $`N`$. $`\mathcal O_N`$ is the vector space of all of them.

Two structures act on $`\mathcal O_N`$. The time derivative is $`(\partial_t\Theta)(C,t)=\frac{d}{dt}\Theta(C,t)`$. The scale transformation is the one of the source, in which $`\theta`$ has dimension $`-\gamma/2`$. It is defined on states. With $`\theta_0`$ also $`\lambda^{-\gamma/2}\theta_0(\lambda x)`$ is a state, and its $`N`$-point function is $`C^{(\lambda)}(x)=\lambda^{-N\gamma/2}C(\lambda x)`$. Put $`(S_\lambda\Theta)(C,t)=\Theta(C^{(\lambda)},\lambda^{-\gamma}t)`$. This uses no property of $`\Theta`$. (Because $`M`$ is homogeneous of degree $`-\gamma`$, the ideal evolution of $`C^{(\lambda)}`$ at time $`\lambda^{-\gamma}t`$ is $`\lambda^{-N\gamma/2}C(t,\lambda x)`$, where $`C(t,x)`$ is the ideal evolution of $`C`$.) Formula (4) below shows that $`S_\lambda`$ maps $`\mathcal O_N`$ to itself. $`\Theta`$ has dimension $`d_a`$ if $`(S_\lambda-\lambda^{d_a})^k\Theta=0`$ for some $`k`$ and all $`\lambda`$. So $`\partial_t`$ raises the dimension by $`\gamma=2-\xi`$.

**Descendants and primaries.** The source says that operators form strings, "each with the primary operator $`\Theta_a`$ with the lowest dimension $`d_a`$ and its descendants with the dimensionalities $`d_a+n(2-\xi)`$". The operation which raises the dimension by $`2-\xi`$ is $`\partial_t`$. In the expansion it is dual to the slow-mode relation $`Mf_{a,n+1}=f_{a,n}`$ (see (5) below). So the descendants are $`\partial_t\mathcal O_N`$ and the space of primaries is $`\mathrm{Prim}_N=\mathcal O_N/\partial_t\mathcal O_N`$.

### 0.3 Results

**Theorem 1 (ideal problem).** For every real $`s`$ the space $`F_{\lt s}`$ is finite-dimensional. $`F`$ consists of locally bounded functions, so $`\mathrm{Re}\,z\ge0`$ for all degrees. Conversely every generalised homogeneous, locally bounded function $`f_0`$ which solves a finite chain $`Mf_j=f_{j+1}`$, $`f_k=0`$, on $`V\setminus\Sigma`$ with locally bounded $`f_j\in H^1_{loc}(V\setminus\Sigma)`$ lies in $`F`$. The map $`M:F_{z+\gamma}\to F_z`$ is onto for every $`z`$.

**Theorem 2 (crossover).** Let no degree have real part $`s`$. Let $`G^\varepsilon_{\lt s}`$ be the space of solutions of $`\partial_tw=M^\varepsilon w`$ on $`(-\infty,0)\times V`$ whose mean square over $`Q_R`$ is $`O(R^{2s})`$. Then $`\dim G^\varepsilon_{\lt s}=\dim F_{\lt s}`$, also in each sector. The elements of $`G^\varepsilon_{\lt s}`$ are polynomials in $`t`$, and $`G^\varepsilon_{\lt s}`$ converges to $`F_{\lt s}`$ as $`\varepsilon\to0`$ in the sense of (13).

**Theorem 3 (local operators).** For every ideal trajectory, $`t\gt 0`$ and $`s`$ as above there is a unique $`\pi_sC(t)\in F_{\lt s}`$ with $`C(t,x)=\pi_sC(t)(x)+O(|x|^{s'})`$ in mean square for some $`s'\gt s`$. For each linear functional $`\ell`$ on $`F`$ that vanishes on some $`F_{\ge s}`$ put $`\Theta_\ell(C,t)=\ell(\pi_sC(t))`$. Then $`\ell\mapsto\Theta_\ell`$ is a linear bijection from the graded dual $`F^\vee=\bigoplus_zF_z^*`$ onto $`\mathcal O_N`$, and

```math
\partial_t\Theta_\ell=\Theta_{\ell\circ M},\qquad S_\lambda\Theta_\ell=\Theta_{\ell\circ\lambda^{E-N\gamma/2}}. \tag{4}
```

**Theorem 4 (the correspondence).** Restriction of $`\ell`$ to $`Z`$ induces an isomorphism $`\mathrm{Prim}_N\cong Z^\vee=\bigoplus_\zeta Z_\zeta^*`$, equivariant under $`\Gamma`$ and under dilations. Hence, in every sector, the primaries of dimension $`d_a`$ and the zero modes of degree $`\zeta_a`$ are in bijection with

```math
d_a=\zeta_a-\frac{N(2-\xi)}2=-\Delta_a ,
```

with equal algebraic and equal geometric multiplicities. $`\mathcal O_N`$ is a free $`\mathbb C[\partial_t]`$-module. So each primary heads a full infinite tower of dimensions $`d_a+n(2-\xi)`$ without relations. There are bases $`\{f_{a,n}\}`$ of $`F`$ and $`\{\Theta_{a,n}\}`$ of $`\mathcal O_N`$, with $`a`$ running over a basis $`f_{a,0}=f_a`$ of zero modes, such that

```math
\langle\theta(x_1)\cdots\theta(x_N)\rangle=\sum_{a,n}f_{a,n}(x)\,\langle\Theta_{a,n}\rangle,\qquad Mf_{a,n}=f_{a,n-1},\quad \Theta_{a,n}=\partial_t^n\Theta_{a,0}, \tag{5}
```

as an asymptotic expansion for $`x\to0`$.

**Theorem 5 (forcing).** Let $`\theta`$ be forced by a Gaussian field, white in time, with smooth bounded covariance $`\Phi`$ with bounded derivatives. Let $`\mathcal O^\Phi_{\le N}`$ be the space of renormalised limits of local polynomials of degrees $`N,N-2,\dots`$ in the forced theory. Then $`\mathcal O^\Phi_{\le N}/\mathcal O^\Phi_{\le N-2}\cong\mathcal O_N`$, compatibly with $`\partial_t`$, and $`\mathcal O^\Phi_{\le N}/(\mathcal O^\Phi_{\le N-2}+\partial_t\mathcal O^\Phi_{\le N})\cong Z^\vee`$. Stationary states whose moments are locally bounded uniformly in $`\varepsilon`$ are covered, along subsequences, by Corollary 5.1. This uniform bound is a hypothesis there.

No statement assumes real degrees, simple degrees, absence of resonances, small $`\xi`$ or large $`d`$.

**Notation.** $`C`$ and $`c\gt 0`$ are constants that may change and do not depend on $`\varepsilon\in[0,1]`$. $`A^0=A`$, $`M^0=M`$. $`L^2`$ spaces are complex. $`\|u\|`$ is the norm of $`H=L^2(Q_1)`$. $`(D_\lambda u)(t,x)=u(\lambda^\gamma t,\lambda x)`$.

## 1. Form bounds

**Lemma 1.** (a) $`c\rho(x)^\xi|a|^2\le A(x)[a,a]\le C|x|^\xi|a|^2`$.
(b) $`|A^\varepsilon-A|\le C\varepsilon^\xi`$.
(c) $`A^\varepsilon\ge\lambda_0A+\frac\kappa2\varepsilon^\xi`$ with some $`\lambda_0\in(0,1]`$.
(d) $`A(x)[\nabla h(|x_{ij}|),\nabla h(|x_{ij}|)]\le C|x_{ij}|^\xi|h'(|x_{ij}|)|^2`$.

*Proof.* (a) Upper bound. With $`c`$ the centroid, $`|\sum a_ne^{ik\cdot x_n}|=|\sum a_n(e^{ik\cdot(x_n-c)}-1)|\le C|a|\min(1,|k||x|)`$. Insert this in (1). Lower bound. Let $`\rho=\rho(x)\gt 0`$, fix $`j`$ and a unit vector $`e`$. Let $`\varphi\in C_c^\infty(B)`$ with $`B`$ the ball of radius $`1/2`$ in $`\mathbb R^d`$ and $`\varphi=1`$ near $`0`$. The field $`\psi^i(y)=(d-1)^{-1}\partial_l[(e^iy^l-e^ly^i)\varphi(y)]`$ is divergence free by antisymmetry, supported in $`B`$, and $`\psi(0)=e`$. As $`|x_n-x_j|\ge\rho`$ for $`n\ne j`$,

```math
a_j\cdot e=\sum_na_n\cdot\psi\Big(\frac{x_n-x_j}\rho\Big)=\frac{\rho^d}{(2\pi)^{d}}\int\hat\psi(\rho k)\cdot\Pi_k\sum_na_ne^{ik\cdot x_n}\,e^{-ik\cdot x_j}dk .
```

By Cauchy-Schwarz $`|a_j\cdot e|\le C\rho^d\big(\int|\hat\psi(\rho k)|^2|k|^{d+\xi}dk\big)^{1/2}A(x)[a,a]^{1/2}=C\rho^{-\xi/2}A(x)[a,a]^{1/2}`$.
(b) The difference is $`\kappa\varepsilon^\xi|a|^2`$ minus an integral bounded by $`C|a|^2\int|k|^{-d-\xi}(1-\chi(\varepsilon k))dk=C'\varepsilon^\xi|a|^2`$. The last integral converges at $`0`$ because $`1-\chi=O(|k|^2)`$ and $`\xi\lt 2`$.
(c) Write $`A^\varepsilon=\kappa\varepsilon^\xi+A_\chi`$ with $`A_\chi\ge0`$ and $`A_\chi\ge A-C'\varepsilon^\xi`$. For $`\lambda_0=\min(1,\kappa/(2C'))`$ we get $`A_\chi\ge\lambda_0A_\chi\ge\lambda_0A-\frac\kappa2\varepsilon^\xi`$.
(d) The gradient has $`a_i=-a_j=h'\hat x_{ij}`$ and the other components vanish. So $`A[a,a]=a_i\cdot d(x_{ij})a_i\le C|x_{ij}|^\xi|h'|^2`$. $`\square`$

Lower bounds of this kind are known. See Hakulinen (Theorems 4.7 and 4.9) and Titov (public issue 796).

**Lemma 2 (density).** Let $`u\in L^2`$ have compact support in an open set $`\Omega\subset V`$, with $`A^{1/2}\nabla u\in L^2`$. Then there are $`u_j\in C_c^\infty(\Omega)`$ with $`u_j\to u`$ and $`A^{1/2}\nabla u_j\to A^{1/2}\nabla u`$ in $`L^2`$.

*Proof.* Truncation $`\max(-k,\min(u,k))`$ (of real and imaginary part) converges to $`u`$ in this norm, so let $`u`$ be bounded. Let $`h(\tau)=0`$ for $`\tau\le1`$, $`1`$ for $`\tau\ge2`$, smooth and monotone, and $`\chi_\delta=\prod_{i\lt j}h(|x_{ij}|/\delta)`$. By Lemma 1(d) and since each factor is at most one, $`A[\nabla\chi_\delta,\nabla\chi_\delta]^{1/2}\le C\sum_{i\lt j}\delta^{\xi/2-1}1_{|x_{ij}|\lt 2\delta}`$. Over a bounded set the integral of the square is at most

```math
C\delta^{\xi-2+d}\to0, \tag{6}
```

because $`d\ge2`$ and $`\xi\gt 0`$. So $`\chi_\delta u\to u`$ in the norm. $`\chi_\delta u`$ is supported in a compact subset of $`\Omega\setminus\Sigma`$, where $`A`$ is bounded above and below, and usual mollification applies. $`\square`$

**Lemma 3 (no mass on coincidences).** There is $`g_0\gt 0`$ such that for $`u\in C_c^\infty(B_2)`$ and $`0\lt \delta\le1`$

```math
\int_{\rho\lt \delta}|u|^2\le C\delta^{g_0}\Big(\int|u|^2+\int\rho^\xi|\nabla u|^2\Big). \tag{7}
```

Hence (7) holds for the functions of Lemma 2 with $`\Omega=B_2`$, with $`A\nabla u\cdot\nabla\bar u`$ in place of $`\rho^\xi|\nabla u|^2`$.

*Proof.* *Directions.* Let $`M_0=N(N-1)/2+1`$. Choose $`\omega^1,\dots,\omega^{M_0}\in V`$ with $`0\lt |\omega^m_{ij}|\le1`$ for all pairs and such that for each pair the unit vectors $`\hat\omega^m_{ij}`$, $`m=1,\dots,M_0`$, are distinct. This holds for generic choices since $`d\ge2`$. Let $`\beta`$ be smaller than half of every angle between $`\hat\omega^m_{ij}`$ and $`\hat\omega^{m'}_{ij}`$. Given $`x\notin\Sigma`$ and a pair, at most one $`m`$ has $`-x_{ij}`$ within angle $`\beta`$ of $`\omega^m_{ij}`$. There are more indices than pairs, so some $`m`$ is bad for no pair. For this $`m`$ the law of cosines gives, for all pairs and $`\tau\ge0`$,

```math
|x_{ij}+\tau\omega^m_{ij}|\ge c_1(|x_{ij}|+\tau) \tag{8}
```

with $`c_1\in(0,1)`$ depending only on the chosen vectors. Let $`E_m`$ be the set of $`x\notin\Sigma`$ with (8) for all pairs and all $`\tau\ge0`$. So $`\bigcup_mE_m=V\setminus\Sigma`$. If $`x\in E_m`$ and $`\sigma\ge0`$ then $`x+\sigma\omega^m\in E_m`$, because $`|x_{ij}+(\sigma+\tau)\omega_{ij}|\ge c_1(|x_{ij}|+\sigma+\tau)\ge c_1(|x_{ij}+\sigma\omega_{ij}|+\tau)`$.

*One line.* Let $`l`$ be a line in direction $`\omega^m`$ that meets $`E_m`$. By the last remark $`E_m\cap l`$ is a half line $`\{z_0+\sigma\omega^m\}`$ with $`\sigma\gt 0`$ or $`\sigma\ge0`$. It is not the whole line, since (8) from the point $`x-S\omega^m`$ with $`\tau=S`$ reads $`|x_{ij}|\ge c_1(|x_{ij}-S\omega_{ij}|+S)`$, which fails for large $`S`$. By (8), applied from points near the end, $`\rho(\sigma)\ge c_1\sigma`$ on this half line. Put $`\bar\xi=\max(\xi,3/2)\in(1,2)`$. Let $`0\lt T_0\le1`$ and $`T\in[T_0,2T_0]`$. Then $`|u(\sigma)|^2\le2|u(\sigma+T)|^2+2\big(\int_\sigma^{\sigma+T}|u'|\big)^2`$ and

```math
\Big(\int_\sigma^{\sigma+T}|u'|\Big)^2\le\int_\sigma^{\sigma+2T_0}\rho^{\bar\xi}|u'|^2dz\int_\sigma^\infty(c_1z)^{-\bar\xi}dz\le C\sigma^{1-\bar\xi}\int_\sigma^{\sigma+2T_0}\rho^{\bar\xi}|u'|^2dz .
```

Integrate over $`\sigma\gt 0`$ and exchange the integrals. Since $`\bar\xi\lt 2`$, $`\int_{\max(0,z-2T_0)}^z\sigma^{1-\bar\xi}d\sigma\le CT_0^{2-\bar\xi}`$. This gives $`CT_0^{2-\bar\xi}\int\rho^{\bar\xi}|u'|^2dz`$. In the first term we only need $`\sigma`$ with $`\rho(\sigma)\lt \delta`$, so $`\sigma\lt \delta/c_1`$. Its average over $`T\in[T_0,2T_0]`$ is at most $`2\delta(c_1T_0)^{-1}\int|u|^2dz`$.

Integrate over all lines in direction $`\omega^m`$ and sum over $`m`$. On $`B_2`$ we have $`\rho^{\bar\xi}\le C\rho^\xi`$. With $`T_0=\delta^{1/2}`$ this is (7) with $`g_0=\min(\frac12,1-\frac{\bar\xi}2)`$. The last sentence follows from Lemma 1(a) and Lemma 2. $`\square`$

**Lemma 4 (Sobolev).** There is $`q\gt 2`$ with $`\|u\|_{L^q}^2\le C(\int|u|^2+\int A\nabla u\cdot\nabla\bar u)`$ for $`u`$ as in Lemma 2 with $`\Omega=B_2`$.

*Proof.* Summing (7) over dyadic $`\delta`$ gives $`\int\rho^{-g}|u|^2\le C(\dots)`$ for $`0\lt g\lt g_0`$. Decompose $`V\setminus\Sigma`$ into Whitney cubes $`U`$ of side $`\ell_U`$ comparable with $`\rho`$ on $`U`$ (the distance to $`\Sigma`$ is comparable with $`\rho`$). The Sobolev inequality on $`U`$ for $`2\lt q\le2D/(D-2)`$ (any $`q\gt 2`$ if $`D=2`$) gives

```math
\|u\|^2_{L^q(U)}\le C\ell_U^{-D(1-2/q)}\Big(\ell_U^2\int_U|\nabla u|^2+\int_U|u|^2\Big)\le C\ell_U^{-D(1-2/q)}\Big(\ell_U^{2-\xi}\int_U\rho^\xi|\nabla u|^2+\ell_U^{g}\int_U\rho^{-g}|u|^2\Big).
```

Only cubes with $`\ell_U\le C`$ matter. Choose $`q\gt 2`$ with $`D(1-2/q)\le\min(g,2-\xi)`$ and sum, using $`\|u\|_{L^q}^2\le\sum_U\|u\|^2_{L^q(U)}`$. $`\square`$

## 2. Solutions, compactness and convergence

For $`0\le\varepsilon\le1`$ let $`X^\varepsilon(Q_r)`$ be the set of $`u\in L^2(Q_r)`$ with $`(A^{\varepsilon})^{1/2}\nabla u\in L^2_{loc}`$ on $`(-r^\gamma,0)\times B_r`$ and $`\iint(-u\,\partial_t\phi+A^\varepsilon\nabla u\cdot\nabla\phi)=0`$ for all $`\phi\in C_c^\infty((-r^\gamma,0)\times B_r)`$. Write $`X^\varepsilon=X^\varepsilon(Q_1)`$. Scaling gives

```math
D_\lambda X^\varepsilon(Q_r)=X^{\varepsilon/\lambda}(Q_{r/\lambda}). \tag{9}
```

**Lemma 5 (local energy bounds).** Let $`0\lt r\lt r'\le1`$ and $`u\in X^\varepsilon(Q_{r'})`$. Then

```math
\sup_{-r^\gamma\lt t\lt 0}\int_{B_r}|u|^2+\iint_{Q_r}A^\varepsilon\nabla u\cdot\nabla\bar u+\iint_{Q_r}|\partial_tu|^2\le C(r,r')\iint_{Q_{r'}}|u|^2,
```

and $`\partial_tu\in X^\varepsilon(Q_r)`$.

*Proof.* The coefficients do not depend on $`t`$. So the average $`u_h(t)=\int u(t-\tau)j_h(\tau)d\tau`$ with a smooth $`j_h\ge0`$ supported in $`(0,h)`$ is again a solution on $`(-r'^\gamma+h,0)`$, smooth in $`t`$ up to $`t=0`$ with values in the local energy space. At each time $`\int\partial_tu_h\phi+\int A^\varepsilon\nabla u_h\cdot\nabla\phi=0`$ for $`\phi\in C_c^\infty(B_{r'})`$, hence by Lemma 2 (for $`\varepsilon\gt 0`$ by usual density) for compactly supported $`\phi`$ of finite energy. Let $`\eta(t,x)`$ be a smooth cutoff, $`1`$ on $`Q_r`$, zero near $`|x|=r'`$ and near $`t=-r'^\gamma`$, not cut at $`t=0`$. Since $`A^\varepsilon\le C`$ on $`B_1`$, $`\phi=\eta^2\bar u_h`$ gives the first two bounds on the left in the usual way. For the third, use the result on an intermediate cylinder and $`\phi=\eta^2\partial_t\bar u_h`$:

```math
\iint\eta^2|\partial_tu_h|^2+\tfrac12\int\eta^2A^\varepsilon\nabla u_h\cdot\nabla\bar u_h\Big|_{t=0}=\iint\eta\eta_tA^\varepsilon\nabla u_h\cdot\nabla\bar u_h-2\,\mathrm{Re}\iint\eta\,\partial_t\bar u_h\,A^\varepsilon\nabla u_h\cdot\nabla\eta .
```

The last term is at most $`\frac12\iint\eta^2|\partial_tu_h|^2+C\iint_{\mathrm{supp}\eta}A^\varepsilon\nabla u_h\cdot\nabla\bar u_h`$. Let $`h\to0`$. The derivative of a solution is a solution by the same averaging. $`\square`$

**Lemma 6 (compactness and limits).** Let $`\varepsilon_j\in[0,1]`$, $`u_j\in X^{\varepsilon_j}`$, $`\|u_j\|\le1`$.
(a) $`(u_j)`$ is precompact in $`L^2(Q_r)`$ for each $`r\lt 1`$.
(b) If $`\varepsilon_j\to0`$ and $`u_j\rightharpoonup u`$ weakly in $`H`$, then $`u\in X^0`$.
(c) $`X^\varepsilon`$ is a closed subspace of $`H`$.

*Proof.* (a) By Lemma 5 and Lemma 1(c), $`\partial_tu_j`$ and $`A^{1/2}\nabla u_j`$ are bounded in $`L^2(Q_{r'})`$, $`r\lt r'\lt 1`$. Apply (7) at almost every time to $`\eta u_j`$ with a spatial cutoff $`\eta`$. This gives $`\iint_{Q_r\cap\{\rho\lt \delta\}}|u_j|^2\le C\delta^{g_0}`$. On compact subsets of $`\{\rho\ge\delta\}`$ the $`u_j`$ are bounded in $`H^1`$ in space and time by Lemma 1(a). Rellich's theorem and a diagonal sequence finish the proof.
(b) $`A^{1/2}\nabla u_j`$ is bounded in $`L^2_{loc}`$, so it converges weakly along a subsequence. Off $`\Sigma`$ the limit is $`A^{1/2}\nabla u`$, and $`\Sigma`$ has measure zero. For a test function $`\phi`$

```math
\Big|\iint(A^{\varepsilon_j}-A)\nabla u_j\cdot\nabla\phi\Big|\le C\varepsilon_j^{\xi}\Big(\iint_{\mathrm{supp}\phi}|\nabla u_j|^2\Big)^{1/2}\|\nabla\phi\|_{L^2}\le C\varepsilon_j^{\xi/2}\to0,
```

since $`\frac\kappa2\varepsilon_j^\xi|\nabla u_j|^2\le A^{\varepsilon_j}\nabla u_j\cdot\nabla\bar u_j`$ has bounded local integral. (If $`\varepsilon_j=0`$ the left side is zero.) And $`\iint A\nabla u_j\cdot\nabla\phi=\iint A^{1/2}\nabla u_j\cdot A^{1/2}\nabla\phi`$ converges.
(c) The same argument with constant $`\varepsilon_j`$. $`\square`$

**Lemma 7 (recovery).** For each $`u\in X^0`$ and $`\varepsilon_j\to0`$ there are $`u_j\in X^{\varepsilon_j}`$ with $`u_j\to u`$ strongly in $`H`$.

*Proof.* $`D_\lambda u\to u`$ in $`H`$ as $`\lambda\uparrow1`$, and $`D_\lambda u\in X^0(Q_{1/\lambda})`$. By a diagonal argument we may assume $`u\in X^0(Q_{1+3\delta})`$ with a small $`\delta\gt 0`$ and $`1+3\delta\lt 2`$. Let $`\eta`$ be a smooth cutoff, $`1`$ on $`Q_{1+\delta}`$, zero unless $`|x|\lt 1+2\delta`$ and $`t\gt -(1+2\delta)^\gamma`$, not cut at $`t=0`$. Let $`S=2^\gamma`$ and $`U=\eta u`$ on $`(-S,0)\times B_2`$. Then $`\partial_tU-MU=\mathcal F`$ weakly, with

```math
\mathcal F(\phi)=\iint\big(F_0\phi+F_1\cdot A^{1/2}\nabla\phi\big),\qquad F_0=u\,\partial_t\eta-A\nabla u\cdot\nabla\eta,\quad F_1=uA^{1/2}\nabla\eta .
```

$`F_0,F_1\in L^2`$ by Lemma 5, and both vanish on $`Q_{1+\delta}`$. Let $`W_0^\varepsilon`$ be the closure of $`C_c^\infty(B_2)`$ in the norm $`(\|v\|^2_{L^2}+\int A^\varepsilon\nabla v\cdot\nabla\bar v)^{1/2}`$. By Lemma 1(c) $`\mathcal F`$ is bounded on $`L^2(-S,0,W_0^\varepsilon)`$ uniformly in $`\varepsilon`$. By the theorem of Lions there is a unique $`U^\varepsilon\in L^2(-S,0,W_0^\varepsilon)`$ with $`\partial_tU^\varepsilon-M^\varepsilon U^\varepsilon=\mathcal F`$ and $`U^\varepsilon(-S)=0`$, and $`\sup_t\|U^\varepsilon\|_{L^2}`$ and $`\iint A^\varepsilon\nabla U^\varepsilon\cdot\nabla\bar U^\varepsilon`$ are bounded uniformly. Test functions in $`C_c^\infty([-S,0)\times B_2)`$ include the initial condition. As in Lemma 6(b), each weak limit point $`\tilde U`$ of $`U^{\varepsilon_j}`$ lies in $`L^2(-S,0,W_0^0)`$ and solves the limit problem with zero initial value. $`U`$ solves the same problem and lies in the same space by Lemma 2. The solution is unique, so $`U^{\varepsilon_j}\rightharpoonup U`$. On $`Q_{1+\delta}`$ the $`U^{\varepsilon_j}`$ are solutions without source, so by Lemma 6(a) (scaled) they converge strongly in $`L^2(Q_1)`$ to $`U=u`$. $`\square`$

**Proposition 8 (convergence in operator norm).** Let $`\Pi_\varepsilon`$ be the orthogonal projection of $`H`$ onto $`X^\varepsilon`$, $`D=D_{1/2}`$ and $`T_\varepsilon=D\Pi_\varepsilon:H\to H`$. Then $`T_\varepsilon`$ is compact, $`T_\varepsilon H\subset X^{2\varepsilon}`$, $`T_\varepsilon=D`$ on $`X^\varepsilon`$, and $`\|T_\varepsilon-T_0\|\to0`$ as $`\varepsilon\to0`$.

*Proof.* Compactness is Lemma 6(a), and the next two statements are (9). First, $`\Pi_{\varepsilon_j}g\to\Pi_0g`$ strongly for $`g\in H`$ and $`\varepsilon_j\to0`$. A weak limit point $`p`$ of $`\Pi_{\varepsilon_j}g`$ lies in $`X^0`$ by Lemma 6(b). For $`v\in X^0`$ take $`v_j\to v`$ from Lemma 7. Then $`0=\langle g-\Pi_{\varepsilon_j}g,v_j\rangle\to\langle g-p,v\rangle`$. So $`p=\Pi_0g`$, and $`\|\Pi_{\varepsilon_j}g\|^2=\langle g,\Pi_{\varepsilon_j}g\rangle\to\langle g,p\rangle=\|p\|^2`$ gives strong convergence. Now suppose $`\|(T_{\varepsilon_j}-T_0)h_j\|\ge c\gt 0`$ with $`\|h_j\|=1`$, $`\varepsilon_j\to0`$ and $`h_j\rightharpoonup h`$. For $`g\in H`$, $`\langle\Pi_{\varepsilon_j}h_j,g\rangle=\langle h_j,\Pi_{\varepsilon_j}g\rangle\to\langle h,\Pi_0g\rangle`$. So $`\Pi_{\varepsilon_j}h_j\rightharpoonup\Pi_0h`$, and by Lemma 6(a) $`D\Pi_{\varepsilon_j}h_j\to D\Pi_0h`$ strongly. Also $`T_0h_j\to T_0h`$ strongly. This is a contradiction. $`\square`$

This argument gives no rate of convergence. None is needed below.

## 3. The ideal problem: proof of Theorem 1

$`T_0`$ is compact, so it has finitely many eigenvalues outside each disc around zero. For $`\lambda\in(0,1]`$ put $`T^{(\lambda)}=D_\lambda\Pi_0`$. Since $`D_\lambda X^0\subset X^0|_{Q_1}`$, $`T^{(\lambda)}T^{(\lambda')}=T^{(\lambda\lambda')}`$. Let $`s`$ be such that $`T_0=T^{(1/2)}`$ has no eigenvalue of modulus $`2^{-s}`$. Let $`P`$ be the spectral projection of $`T_0`$ for the eigenvalues of modulus larger than $`2^{-s}`$, $`Q=1-P`$, and $`\mathcal P_{\lt s}=PH`$. It is finite-dimensional and contained in $`T_0H\subset X^0`$. $`P`$ commutes with all $`T^{(\lambda)}`$ and with $`\Gamma`$. On $`\mathcal P_{\lt s}`$ the maps $`D_\lambda`$ form a multiplicative semigroup, continuous in $`\lambda`$ and equal to one at $`\lambda=1`$. So $`D_\lambda=\lambda^{E}`$ with a matrix $`E`$ whose eigenvalues satisfy $`\mathrm{Re}z\lt s`$. Hence each $`u\in\mathcal P_{\lt s}`$ extends uniquely to a generalised homogeneous solution on $`(-\infty,0)\times V`$, by $`u=D_\lambda(\lambda^{-E}u)`$ on $`Q_{1/\lambda}`$. For $`u\in X^0`$

```math
\|D_\lambda(u-Pu)\|\le C\lambda^{s'}\|u\|,\qquad 0\lt \lambda\le1, \tag{10}
```

with some $`s'\gt s`$, because the spectral radius of $`T_0`$ on $`QH`$ is smaller than $`2^{-s}`$. (10) determines $`Pu`$: if $`g\in\mathcal P_{\lt s}`$ and $`\|D_\lambda g\|=O(\lambda^{s'})`$ then $`g=0`$.

**Structure of $`\mathcal P_{\lt s}`$.** From $`\partial_tD_\lambda=\lambda^\gamma D_\lambda\partial_t`$ and Lemma 5, $`\partial_t`$ maps the generalised eigenspace $`\mathcal P_z`$ of $`E`$ into $`\mathcal P_{z-\gamma}`$. (A finite-dimensional space of elements of $`X^0`$ on which $`D_\lambda=\lambda^{E'}`$ is contained in the sum of the generalised eigenspaces of $`T_0`$.) Each $`u\in L^2(Q_1)`$ satisfies $`\|D_\lambda u\|\le\lambda^{-(D+\gamma)/2}\|u\|`$, so $`\mathcal P_z=0`$ for $`\mathrm{Re}z\lt -(D+\gamma)/2`$. So $`\partial_t`$ is nilpotent on $`\mathcal P_{\lt s}`$ and

```math
u(t,x)=\sum_j\frac{t^j}{j!}f_j(x),\qquad Mf_j=f_{j+1}. \tag{11}
```

Here $`f_0=u(0,\cdot)`$ and $`f_0=0`$ implies $`u=0`$. Each $`f_j\in W_{loc}`$ by Lemma 5. Conversely, a chain $`f_0,\dots,f_k=0`$ as in the definition of $`F`$ defines by (11) a generalised homogeneous element of $`X^0`$. The span of its dilates is finite-dimensional because $`f_0`$ determines the chain and dilations map chains to chains (up to the factors $`\lambda^{\gamma j}`$). So $`u\mapsto u(0,\cdot)`$ is an isomorphism of $`\mathcal P_{\lt s}`$ onto $`F_{\lt s}`$. It commutes with $`E`$ and $`\Gamma`$ and turns $`\partial_t`$ into $`M`$. **We identify $`\mathcal P_{\lt s}`$ with $`F_{\lt s}`$.** In particular $`\dim F_{\lt s}\lt \infty`$, and the admissible $`s`$ are exactly those which are not the real part of a degree.

**$`M`$ is onto.** First, $`\int_{B_1}|v|^2\le C\int A\nabla v\cdot\nabla\bar v`$ for $`v\in W_0(B_1)`$, the closure of $`C_c^\infty(B_1)`$ in the energy norm. Otherwise there are $`v_j`$ of $`L^2`$ norm one with energy tending to zero. By (7) and Rellich a subsequence converges in $`L^2`$ to some $`v`$ of norm one with $`\nabla v=0`$ off $`\Sigma`$, extended by zero outside $`B_1`$. $`V\setminus\Sigma`$ is connected because $`\Sigma`$ has codimension $`d\ge2`$. So $`v`$ is constant, hence zero, a contradiction. Now let $`g\in F_z`$ with extension $`g(t)`$ as in (11), and let $`u_0\in W_0(B_1)`$ solve $`Mu_0=g(0)`$ in $`B_1`$ (Lax-Milgram). Put $`U(t)=u_0+\int_0^tg(\tau)d\tau`$. Then $`MU(t)=g(0)+\int_0^t\partial_\tau g\,d\tau=g(t)=\partial_tU`$, so $`U\in X^0`$. Take an admissible $`s\gt \mathrm{Re}z`$ such that also $`s+\gamma`$ is admissible. By (10) with $`s+\gamma`$ in place of $`s`$ and some $`s'\gt s`$, $`\|D_\lambda(U-PU)\|\le C\lambda^{s'+\gamma}`$. By Lemma 5 $`R=\partial_t(U-PU)`$ satisfies $`\|D_\lambda R\|=\lambda^{-\gamma}\|\partial_tD_\lambda(U-PU)\|\le C\lambda^{-\gamma}\|D_{2\lambda}(U-PU)\|\le C\lambda^{s'}`$. But $`R=g-\partial_tPU\in\mathcal P_{\lt s}`$, so $`R=0`$ and $`\partial_tPU=g`$. The component of $`PU`$ in $`\mathcal P_{z+\gamma}`$ is mapped to $`g`$. $`\square`$ (surjectivity)

**Boundedness.** Let $`\varepsilon\gt 0`$ and $`u\in X^\varepsilon`$ real. It is smooth in the interior. For $`\beta\ge1`$, $`v=|u|^\beta`$ is a subsolution, and testing with $`\eta^2v`$ gives, for $`\frac12\le r\lt r'\le1`$, $`\sup_t\int_{B_r}v^2+\iint_{Q_r}A^\varepsilon\nabla v\cdot\nabla v\le C(r'-r)^{-2}\iint_{Q_{r'}}v^2`$ with $`C`$ independent of $`\beta`$ and $`\varepsilon`$. By Lemma 4 and Hoelder's inequality, $`\int|w|^{p}\le(\int|w|^2)^{1-2/q}\|w\|_{L^q}^2`$ with $`p=4-4/q\gt 2`$ for $`w=\eta v`$. So $`\big(\iint_{Q_r}v^{p}\big)^{2/p}\le C(r'-r)^{-C}\iint_{Q_{r'}}v^2`$. Moser's iteration with $`\beta=(p/2)^k`$ and radii $`\frac12+2^{-k-1}`$ gives $`\sup_{Q_{1/2}}|u|\le C\|u\|`$, uniformly in $`\varepsilon`$. By Lemma 7 the same bound holds for $`u\in X^0`$. So elements of $`\mathcal P_{\lt s}`$ are bounded on $`Q_{1/2}`$, by homogeneity they are locally bounded, and no degree with $`\mathrm{Re}z\lt 0`$ exists.

**Converse.** Let $`f_0,\dots,f_k=0`$ be locally bounded, in $`H^1_{loc}(V\setminus\Sigma)`$, with $`Mf_j=f_{j+1}`$ on $`V\setminus\Sigma`$. Test with $`\eta^2\chi_\delta^2\bar f_j`$, with $`\chi_\delta`$ from Lemma 2. This gives $`\int\eta^2\chi_\delta^2A\nabla f_j\cdot\nabla\bar f_j\le C\int|f_j|^2A[\nabla(\eta\chi_\delta),\nabla(\eta\chi_\delta)]+C\int\eta^2|f_j||f_{j+1}|`$, bounded as $`\delta\to0`$ by (6). So $`f_j\in W_{loc}`$. For a test function $`\phi`$ on $`V`$, insert $`\chi_\delta\phi`$. The extra term $`\int\phi A\nabla f_j\cdot\nabla\chi_\delta`$ is at most $`C\delta^{(d+\xi-2)/2}\to0`$. So the equations hold across $`\Sigma`$. If $`f_0`$ is generalised homogeneous, then $`f_0\in F`$. This proves Theorem 1. $`\blacksquare`$

## 4. Perturbed dichotomy

Fix an admissible $`s`$. Put $`p=2^{-s}`$ and choose $`p_-\lt p'\lt p\lt p_+`$ such that $`T_0`$ has no eigenvalue with modulus in $`[p_-,p_+]`$. Write $`p'=2^{-s'}`$, $`s'\gt s`$. There is an equivalent norm on $`H`$, again written $`\|\cdot\|`$, with $`\|h\|=\max(\|Ph\|,\|Qh\|)`$, $`\|T_0h\|\ge p_+\|h\|`$ on $`PH`$ and $`\|T_0h\|\le p_-\|h\|`$ on $`QH`$. We use it in this section. Let $`T`$, $`T'`$, $`T_j`$ denote bounded operators at distance at most $`\eta`$ from $`T_0`$, where $`\eta`$ is so small that

```math
p_+-\eta\ge p,\quad p_-+2\eta\le p',\quad \kappa_0:=(p_-+\eta)(1+\eta/p)/p\lt 1 .
```

Let $`\mathcal K=\{h:\|Qh\|\le\|Ph\|\}`$. A *graph* is a space $`G=\{v+\Phi v:v\in PH\}`$ with $`\Phi:PH\to QH`$ linear, $`\|\Phi\|\le1`$.

**Lemma 9.** (a) If $`h\in\mathcal K`$ then $`Th\in\mathcal K`$ and $`\|PTh\|\ge p\|Ph\|`$.
(b) If $`Th\notin\mathcal K`$ then $`\|Th\|\le p'\|h\|`$.
(c) $`T`$ maps each graph bijectively onto a graph. If $`TG_i=\tilde G_i`$ with maps $`\Phi_i`$, $`\tilde\Phi_i`$ ($`i=1,2`$), then $`\|\tilde\Phi_1-\tilde\Phi_2\|\le\kappa_0\|\Phi_1-\Phi_2\|`$. If $`TG=\tilde G`$ and $`T'G=\tilde G'`$, then $`\|\tilde\Phi-\tilde\Phi'\|\le C\|T-T'\|`$.

*Proof.* (a) For $`h\in\mathcal K`$, $`\|h\|=\|Ph\|`$, so $`\|PTh\|\ge(p_+-\eta)\|Ph\|`$ and $`\|QTh\|\le(p_-+\eta)\|Ph\|\le\|PTh\|`$.
(b) $`\|Th\|=\|QTh\|\le p_-\|Qh\|+\eta\|h\|\le p'\|h\|`$.
(c) The first statement follows from (a) and equality of dimensions. Let $`g+\Phi_1g`$ and $`g'+\Phi_2g'`$ have images with the same $`P`$-part $`\tilde g`$. Put $`e=g-g'`$ and $`b=(\Phi_1-\Phi_2)g`$. The difference of the two elements is $`b+e+\Phi_2e`$. Since $`PT_0b=0`$, $`p\|e\|\le\|PT(e+\Phi_2e)\|=\|PTb\|\le\eta\|b\|`$. So $`\|(\tilde\Phi_1-\tilde\Phi_2)\tilde g\|=\|QT(b+e+\Phi_2e)\|\le(p_-+\eta)(1+\eta/p)\|b\|`$, and $`\|b\|\le\|\Phi_1-\Phi_2\|\,\|\tilde g\|/p`$. For the last statement let $`PT(g+\Phi g)=PT'(g'+\Phi g')=\tilde g`$. With $`e=g-g'`$, $`p\|e\|\le\|PT(e+\Phi e)\|=\|P(T'-T)(g'+\Phi g')\|\le\|T-T'\|\,\|\tilde g\|/p`$, and the $`Q`$-parts differ by at most $`(p_-+\eta)\|e\|+\|T-T'\|\,\|\tilde g\|/p`$. $`\square`$

**Lemma 10 (growth).** Let $`(T_j)_{j\le0}`$ be given. Let $`G`$ be the set of $`h\in H`$ that have a backward orbit $`h_0=h`$, $`h_j=T_jh_{j-1}`$ ($`j\le0`$), with $`\|h_j\|=O(2^{s|j|})`$. Then $`G`$ is a graph. The backward orbit is unique, stays in the corresponding graphs and satisfies $`\|h_j\|\le2^{s|j|}\|h\|`$.

*Proof.* Let $`G_{j,i}=T_jT_{j-1}\cdots T_{i+1}(PH)`$ for $`i\lt j`$. By Lemma 9(c) these are graphs, and $`\Phi_{j,i}`$ is a Cauchy sequence as $`i\to-\infty`$ with limit $`\Phi_j`$, whose graph is called $`G_j`$. So $`T_jG_{j-1}=G_j`$. Each $`h\in G_0`$ has a backward orbit in the $`G_j`$, and $`\|h_{j-1}\|\le p^{-1}\|h_j\|`$ by Lemma 9(a). Conversely let $`(h_j)`$ be a backward orbit with the growth bound. Let $`g_j`$ be the backward orbit in the $`G_j`$ with $`Pg_0=Ph_0`$, and $`y_j=h_j-g_j`$. Then $`y_0\in QH`$. If $`y_0\ne0`$, then $`y_0\notin\mathcal K`$, by Lemma 9(a) no $`y_j`$ is in $`\mathcal K`$, and by Lemma 9(b) $`\|y_j\|\ge p'^{-|j|}\|y_0\|=2^{s'|j|}\|y_0\|`$. This contradicts $`\|y_j\|=O(2^{s|j|})`$. So $`h_0=g_0`$. The same argument with $`h_0=0`$ gives uniqueness. $`\square`$

**Lemma 11 (decomposition).** Let $`T_1,\dots,T_J`$ be given ($`J\le\infty`$), $`\eta_j=\|T_j-T_0\|`$, and let $`G_0`$ be a graph with map $`\Phi_0`$. Put $`G_j=T_jG_{j-1}`$. For $`h_0\in H`$ and $`h_j=T_jh_{j-1}`$ there is $`g_0\in G_0`$ with orbit $`g_j=T_jg_{j-1}`$ such that

```math
\|h_j-g_j\|\le C2^{-s'j}\|h_0\|\ (0\le j\le J),\qquad\|Pg_0-Ph_0\|\le C\sum_{j=1}^J\eta_j2^{-(s'-s)j}\|h_0\| . \tag{12}
```

Explicitly $`g_0=(1+\Phi_0)Ph_0+\sum_{j=1}^J(T_j\cdots T_1|_{G_0})^{-1}(1+\Phi_j)PT_jr_{j-1}`$, with $`r_0=Qh_0-\Phi_0Ph_0`$ and $`r_j=QT_jr_{j-1}-\Phi_jPT_jr_{j-1}`$. For $`J=\infty`$, $`g_0`$ is the only element of $`G_0`$ with $`\|h_j-g_j\|=O(2^{-s'j})`$.

*Proof.* All $`r_j`$ are in $`QH`$ and $`T_jr_{j-1}=(1+\Phi_j)PT_jr_{j-1}+r_j`$. As $`PT_0Q=0`$, $`\|PT_jr_{j-1}\|\le\eta_j\|r_{j-1}\|`$, and $`\|r_j\|\le(p_-+2\eta)\|r_{j-1}\|\le p'\|r_{j-1}\|`$. So $`\|r_j\|\le2p'^j\|h_0\|`$. By Lemma 9(a) the inverse of $`T_j\cdots T_1`$ on $`G_0`$ has norm at most $`p^{-j}`$. The $`j`$-th term of the sum has norm at most $`Cp^{-j}\eta_jp'^{j}\|h_0\|`$, which gives the second bound (the $`P`$-part of $`(1+\Phi_0)Ph_0`$ is $`Ph_0`$). By construction $`h_j-g_j=r_j-\sum_{i\gt j}(T_i\cdots T_{j+1}|_{G_j})^{-1}(1+\Phi_i)PT_ir_{i-1}`$, of norm at most $`2p'^j\|h_0\|+C\sum_{i\gt j}p^{-(i-j)}p'^{i}\|h_0\|\le C'p'^j\|h_0\|`$. Uniqueness: the orbit of a nonzero element of $`G_0`$ has norm at least $`p^j`$ times its norm. $`\square`$

## 5. Crossover: proof of Theorem 2

Choose $`\varepsilon_*\in(0,1]`$ such that $`\|T_\varepsilon-T_0\|\le\eta`$ for $`0\lt \varepsilon\le\varepsilon_*`$ (Proposition 8). Note $`T_{2\varepsilon}T_\varepsilon=D_{1/4}\Pi_\varepsilon`$.

Let $`0\lt \varepsilon\le\varepsilon_*`$ and apply Lemma 10 to $`T_j=T_{2^{j-1}\varepsilon}`$, $`j\le0`$. An orbit $`h_j\in X^{2^{j}\varepsilon}`$ with $`Dh_{j-1}=h_j`$ is the same as a solution $`w`$ on $`(-\infty,0)\times V`$ at level $`\varepsilon`$, with $`w=D_{2^{j}}h_j`$ on $`Q_{2^{|j|}}`$, that is, $`h_j=D_{2^{|j|}}w|_{Q_1}`$. (A backward orbit automatically lies in these spaces since $`h_j\in T_jH`$.) The growth bound is the one in the definition of $`G^\varepsilon_{\lt s}`$. So restriction to $`Q_1`$ is an isomorphism of $`G^\varepsilon_{\lt s}`$ onto a graph with map $`\Phi_\varepsilon`$. Hence $`\dim G^\varepsilon_{\lt s}=\dim PH=\dim F_{\lt s}`$. Since $`D_\lambda G^\varepsilon_{\lt s}=G^{\varepsilon/\lambda}_{\lt s}`$ for all $`\lambda\gt 0`$, this holds for all $`\varepsilon\gt 0`$. Everything commutes with $`\Gamma`$, so $`v\mapsto v+\Phi_\varepsilon v`$ is an isomorphism of representations. Moreover

```math
\|\Phi_\varepsilon\|\to0\quad(\varepsilon\to0),\qquad \|D_Rw\|\le CR^s\|w\|\ \text{ for }w\in G^\varepsilon_{\lt s},\ R\ge1,\ \varepsilon\le\varepsilon_* . \tag{13}
```

For the first, Lemma 9(c), applied to $`T_{\varepsilon/2}`$ with the graph of $`\Phi_{\varepsilon/2}`$ and then compared with $`T_0PH=PH`$, gives $`\|\Phi_\varepsilon\|\le\kappa_0\|\Phi_{\varepsilon/2}\|+C\|T_{\varepsilon/2}-T_0\|`$. So $`\sigma(\delta)=\sup_{\varepsilon\le\delta}\|\Phi_\varepsilon\|`$ satisfies $`\sigma(\delta)\le\kappa_0\sigma(\delta)+C\sup_{\varepsilon\le\delta}\|T_\varepsilon-T_0\|`$. The second is Lemma 10 for $`R=2^i`$, and follows for other $`R`$ since $`\|D_{\lambda}v\|\le C\|v\|`$ for $`\frac12\le\lambda\le1`$.

Polynomials in $`t`$: for $`w\in G^\varepsilon_{\lt s}`$, $`\partial_tw`$ is a solution and for large $`R`$ Lemma 5 gives $`\|D_R\partial_tw\|=R^{-\gamma}\|\partial_tD_Rw\|\le CR^{-\gamma}\|D_{2R}w\|=O(R^{s-\gamma})`$. After $`k`$ steps the growth exponent is below $`-(D+\gamma)/2`$. Then $`\int_{Q_R}|\partial_t^kw|^2=R^{D+\gamma}\|D_R\partial_t^kw\|^2\to0`$, so $`\partial_t^kw=0`$. $`\blacksquare`$

**Lemma 12 (jets separate).** There are an order $`m`$ and a constant $`c\gt 0`$ such that $`\sum_{|\alpha|\le m}|\partial^\alpha w(0,0)|\ge c\|w\|_{L^2(Q_1)}`$ for all $`w\in G^1_{\lt s}`$, with spatial derivatives only.

*Proof.* $`w(t,x)=\sum_{j\lt k}\frac{t^j}{j!}(M^1)^jw_0(x)`$, $`w_0=w(0,\cdot)`$ smooth, and $`(M^1)^kw_0=0`$. $`(M^1)^k`$ is elliptic of order $`2k`$ with real-analytic coefficients, so $`w_0`$ is real analytic (theorem of Petrowsky and of Morrey and Nirenberg). If all derivatives of $`w_0`$ at $`0`$ vanish, then $`w_0=0`$ and $`w=0`$. So the spaces $`\{w\in G^1_{\lt s}:\partial^\alpha w(0,0)=0,|\alpha|\le m\}`$ decrease to $`\{0\}`$ as $`m\to\infty`$. They are finite-dimensional, so one of them is zero. All norms on $`G^1_{\lt s}`$ are equivalent, and $`\|w\|_{L^2(Q_1)}`$ is a norm on it by analyticity. $`\square`$

## 6. Evolution of states

Let $`\psi(x)=(1+|x|^2)^{\gamma/4}`$ and $`\mathcal Y=L^2(V,e^{-2\psi}dx)`$. Bounded functions are in $`\mathcal Y`$. Since $`|\nabla\psi|\le C(1+|x|)^{\gamma/2-1}=C(1+|x|)^{-\xi/2}`$ and $`A^\varepsilon\le C(1+|x|)^\xi`$, we have $`A^\varepsilon[\nabla\psi,\nabla\psi]\le C`$.

**Lemma 13.** For $`0\le\varepsilon\le1`$ and $`C\in\mathcal Y`$ there is a unique solution $`C^\varepsilon(t)=e^{tM^\varepsilon}C`$ of $`\partial_tC=M^\varepsilon C`$ with value $`C`$ at $`t=0`$ in the energy class of $`\mathcal Y`$. It satisfies $`\|C^\varepsilon(t)\|_{\mathcal Y}\le e^{Kt}\|C\|_{\mathcal Y}`$ with $`K`$ independent of $`\varepsilon`$. For $`t\gt 0`$ and $`r^\gamma\lt t`$, $`C^\varepsilon(t+\cdot)\to C^0(t+\cdot)`$ in $`L^2(Q_r)`$ as $`\varepsilon\to0`$. On $`L^2(V)`$, $`e^{tM^\varepsilon}`$ is the self-adjoint contraction semigroup of the form $`\int A^\varepsilon\nabla u\cdot\nabla\bar u`$.

*Proof.* The form $`a_\varepsilon(u,\phi)=\int A^\varepsilon\nabla u\cdot\nabla(\bar\phi e^{-2\psi})`$ on the closure of $`C_c^\infty(V)`$ in the norm $`(\int(|u|^2+A^\varepsilon\nabla u\cdot\nabla\bar u)e^{-2\psi})^{1/2}`$ is bounded, and $`\mathrm{Re}\,a_\varepsilon(u,u)\ge\frac12\int A^\varepsilon\nabla u\cdot\nabla\bar ue^{-2\psi}-K\int|u|^2e^{-2\psi}`$, by $`A^\varepsilon[\nabla\psi,\nabla\psi]\le C`$. The theorem of Lions gives existence, uniqueness and the bound. For $`\varepsilon\to0`$ the solutions are bounded in the energy norm. Weak limits solve the ideal problem with the same initial value, as in Lemma 6(b), so they equal $`C^0`$. Lemma 6(a) gives strong convergence on $`Q_r`$. For $`C\in L^2(V)\subset\mathcal Y`$ the $`L^2`$ semigroup is a solution in the energy class of $`\mathcal Y`$, so both agree. $`\square`$

For an ideal trajectory, $`t\gt 0`$ and $`r^\gamma\lt t`$ let $`\pi_sC(t)\in F_{\lt s}`$ be the $`g`$ with $`D_rg=P(D_rC(t+\cdot)|_{Q_1})`$. By (10) the difference $`C(t+\cdot)-g`$ is $`O(\lambda^{s'})`$ in mean square on $`Q_\lambda`$. So $`g`$ does not depend on $`r`$. This is the expansion in Theorem 3. (By the sup bound of Section 3, applied to $`C(t+\cdot)-g`$, it also holds uniformly in $`x`$.)

**Lemma 14 (states separate).** For each $`t\gt 0`$ the elements $`\pi_sC(t)`$, where $`C`$ runs over the $`N`$-point functions of states, span $`F_{\lt s}`$ (for one scalar: the symmetric part of $`F_{\lt s}`$).

*Proof.* *Density.* Let $`g_1,\dots,g_N\in C_c^\infty(\mathbb R^d)`$ and $`I(x)=\int\prod_jg_j(x_j+y)dy`$, a function in $`C_c(V)`$. Averaging over the diagonal maps $`C_c(\mathbb R^{Nd})`$ continuously onto $`C_c(V)`$, and sums of products are dense in $`C_c(\mathbb R^{Nd})`$. So the functions $`I`$ span a dense subspace of $`\mathcal Y`$. Let $`g_j^\Lambda`$ be the $`\Lambda`$-periodic sum of $`g_j`$ and $`y`$ uniform on the torus $`[0,\Lambda]^d`$. For $`N`$ scalars, $`\theta_0^{(j)}(x)=g_j^\Lambda(x+y)`$ is a state with $`N`$-point function $`\Lambda^{-d}I^\Lambda`$, and $`I^\Lambda`$ is bounded uniformly in $`\Lambda`$ and equals $`I`$ for $`|x|\le c\Lambda`$ with $`\Lambda`$ large. So $`I^\Lambda\to I`$ in $`\mathcal Y`$. For one scalar take $`\theta_0=\sum_j\tau_jg_j^\Lambda(x+y)`$ with real $`\tau_j`$. By polarisation the coefficient of $`\tau_1\cdots\tau_N`$, which is the symmetrisation of $`\Lambda^{-d}I^\Lambda`$, is a linear combination of $`N`$-point functions of states. So the span $`\mathcal S`$ of $`N`$-point functions of states is dense in $`\mathcal Y`$ (in the symmetric part).

*Reduction.* Let a functional $`\ell`$ on $`F_{\lt s}`$ vanish on all $`\pi_sC(t)`$, $`C\in\mathcal S`$. $`C\mapsto\pi_sC(t)`$ is continuous on $`\mathcal Y`$, so $`\ell(\pi_sC(t))=0`$ for all $`C\in\mathcal Y`$. Replacing $`C`$ by $`e^{\tau M}C`$ gives $`\ell(\pi_sC(t'))=0`$ for all $`t'\ge t`$. For $`C\in L^2(V)`$ the map $`t'\mapsto e^{t'M}C`$ is real analytic on $`(0,\infty)`$ with values in $`L^2(V)`$, so $`t'\mapsto\pi_sC(t')`$ is real analytic (locally in $`t'`$ with a fixed $`r`$). So $`\ell(\pi_sC(t'))=0`$ for all $`t'\gt 0`$.

*Small times.* Let $`f\in F_{\lt s}`$ with extension $`f(t)`$ from (11), now for all real $`t`$. Let $`C=\eta f`$ with $`\eta\in C_c^\infty(V)`$ invariant under $`\Gamma`$, $`\eta=1`$ on $`B_1`$. $`C`$ is in the form domain. Then $`y(t)=e^{tM}C-f(t)`$ for $`0\lt t\lt 1`$ and $`y(t)=0`$ for $`-1\lt t\le0`$ defines a solution on $`(-1,1)\times B_1`$, because $`y(t)\to0`$ in $`L^2(B_1)`$ as $`t\downarrow0`$ and the energy is locally square integrable in time. So $`\|y(t+\cdot)\|_{L^2(Q_{1/2})}\to0`$ as $`t\downarrow0`$, and $`P`$ applied to it (on $`Q_{1/2}`$) tends to zero. Time translates of $`f(\cdot)`$ are again in $`\mathcal P_{\lt s}`$ by (11). So $`\pi_s C(t)=f(t)+o(1)\to f`$. Here $`\pi_sC(t)`$ is computed from $`Q_{1/2}`$ for the continuation by $`f(\cdot)`$, which is the same as from a smaller cylinder inside positive times by uniqueness in (10). Hence $`\ell(f)=0`$. $`\square`$

## 7. Local operators: proof of Theorem 3

Let $`s`$ be admissible, $`\varepsilon_*`$ as in Section 5, and let $`\|\cdot\|`$ be the norm of $`L^2(Q_1)`$. Fix an initial state (or any $`C\in\mathcal Y`$), $`t\gt 0`$ and $`r=2^{-i}`$ with $`r^\gamma\lt t`$. Let $`u^\varepsilon(\tau,x)=C^\varepsilon(t+\tau,x)`$ on $`Q_r`$.

**Step 1 (uniform expansion).** There is $`w^\varepsilon\in G^\varepsilon_{\lt s}`$ such that for small $`\varepsilon`$

```math
\|D_{\varepsilon}(u^\varepsilon-w^\varepsilon)\|_{L^2(Q_1)}\le C\varepsilon^{s'},\qquad w^\varepsilon|_{Q_1}\to\pi_sC(t)\ \text{ in }L^2(Q_1). \tag{14}
```

Apply Lemma 11 to $`h_0=D_ru^\varepsilon\in X^{\varepsilon/r}`$, $`T_j=T_{2^{j-1}\varepsilon/r}`$ and $`G_0=G^{\varepsilon/r}_{\lt s}|_{Q_1}`$, with $`J`$ the largest integer with $`2^{J}\varepsilon/r\le\varepsilon_*`$. So $`h_j=D_{2^{-j}r}u^\varepsilon`$. Let $`g_0`$ be the result and $`w^\varepsilon=D_{1/r}g_0\in G^\varepsilon_{\lt s}`$ (extended solution). Then $`\|D_{2^{-J}r}(u^\varepsilon-w^\varepsilon)\|\le C2^{-s'J}\le C\varepsilon^{s'}`$. Since $`2^{-J}r\ge\varepsilon/\varepsilon_*\ge\varepsilon`$ and the quotient $`2^{-J}r/\varepsilon`$ is at most $`2/\varepsilon_*`$, the first part of (14) follows. For the second, $`\eta_j=\|T_{2^{j-1}\varepsilon/r}-T_0\|`$ tends to zero as $`\varepsilon\to0`$ for each fixed $`j`$ and is at most $`\eta`$. So the sum in (12) tends to zero by dominated convergence. With $`h_0\to D_rC^0(t+\cdot)`$ (Lemma 13) and $`\Phi_{\varepsilon/r}\to0`$ we get $`D_rw^\varepsilon|_{Q_1}=g_0\to P D_rC^0(t+\cdot)=D_r\pi_sC(t)`$. By (13) $`w^\varepsilon`$ is bounded in $`L^2(Q_1)`$. By $`\Phi_\varepsilon\to0`$ and $`\dim PH\lt \infty`$ each sequence has a subsequence with $`w^\varepsilon|_{Q_1}\to v\in F_{\lt s}`$, and $`D_rv=D_r\pi_sC(t)`$ gives $`v=\pi_sC(t)`$.

**Step 2 (every $`\Theta_\ell`$ is a renormalised local operator).** Let $`\ell`$ be a functional on $`F_{\lt s}`$. For $`y\in G^1_{\lt s}`$ put $`\lambda_\varepsilon(y)=\ell\big(P(D_{1/\varepsilon}y|_{Q_1})\big)`$. Here $`D_{1/\varepsilon}y\in G^\varepsilon_{\lt s}`$. By (13), applied at level $`\varepsilon_*`$ to $`D_{1/\varepsilon_*}y`$, $`|\lambda_\varepsilon(y)|\le C\varepsilon^{-s}\|y\|`$. By Lemma 12 the map from $`G^1_{\lt s}`$ to jets of order $`m`$ is injective. Fix a linear left inverse. Then there are numbers $`c_\alpha(\varepsilon)`$ with

```math
\lambda_\varepsilon(y)=\sum_{|\alpha|\le m}c_\alpha(\varepsilon)\,\partial^\alpha y(0,0)\quad(y\in G^1_{\lt s}),\qquad|c_\alpha(\varepsilon)|\le C\varepsilon^{-s}. \tag{15}
```

Define $`P_\varepsilon=\sum_\alpha c_\alpha(\varepsilon)\varepsilon^{|\alpha|}\partial^\alpha`$. Since $`\partial^\alpha(D_\varepsilon w)(0,0)=\varepsilon^{|\alpha|}\partial^\alpha w(0,0)`$, we have $`P_\varepsilon w(0,0)=\ell(P(w|_{Q_1}))`$ for all $`w\in G^\varepsilon_{\lt s}`$. By (14) $`P_\varepsilon w^\varepsilon(0,0)\to\ell(\pi_sC(t))`$. The function $`D_\varepsilon(u^\varepsilon-w^\varepsilon)`$ solves the equation of level one on $`Q_1`$, where the coefficients are smooth and uniformly parabolic. Interior regularity on backward cylinders gives $`|\partial^\alpha D_\varepsilon(u^\varepsilon-w^\varepsilon)(0,0)|\le C_\alpha\|D_\varepsilon(u^\varepsilon-w^\varepsilon)\|\le C\varepsilon^{s'}`$. So

```math
|P_\varepsilon u^\varepsilon(0,0)-P_\varepsilon w^\varepsilon(0,0)|\le C\varepsilon^{s'-s}\to0 . \tag{16}
```

Together $`\langle P_\varepsilon\rangle=P_\varepsilon C^\varepsilon(t)(0)\to\Theta_\ell(C,t)`$. The coefficients are bounded by a power of $`1/\varepsilon`$ and do not depend on $`C`$ or $`t`$. By (3) $`P_\varepsilon`$ is a combination of products $`\prod\partial^{\alpha_n}\theta`$. By averaging over $`\Gamma`$ it can be chosen in the same sector as $`\ell`$. So $`\Theta_\ell\in\mathcal O_N`$.

**Step 3 (there are no others).** Let $`\Theta\in\mathcal O_N`$ come from $`P_\varepsilon=\sum_{|\alpha|\le m}p_\alpha(\varepsilon)\partial^\alpha`$ with $`|p_\alpha(\varepsilon)|\le C\varepsilon^{-q}`$. Choose an admissible $`s\gt q+m`$. With $`w^\varepsilon`$ from Step 1, $`|P_\varepsilon(u^\varepsilon-w^\varepsilon)(0,0)|\le C\varepsilon^{-q-m+s'}\to0`$. Define the functional $`\ell_\varepsilon(v)=P_\varepsilon(w_v)(0,0)`$ on $`F_{\lt s}=PH`$, where $`w_v\in G^\varepsilon_{\lt s}`$ has $`w_v|_{Q_1}=v+\Phi_\varepsilon v`$. Then $`\langle P_\varepsilon\rangle=\ell_\varepsilon(Pw^\varepsilon|_{Q_1})+o(1)`$ and $`Pw^\varepsilon|_{Q_1}\to\pi_sC(t)`$. By Lemma 14 choose $`C_1,\dots,C_K\in\mathcal S`$ (the span of the states) such that the $`\pi_sC_i(t)`$ are a basis of $`F_{\lt s}`$. For small $`\varepsilon`$ the corresponding $`Pw_i^\varepsilon|_{Q_1}`$ are also a basis, close to the first one. The numbers $`\ell_\varepsilon(Pw_i^\varepsilon|_{Q_1})`$ converge, so $`\ell_\varepsilon`$ converges to some $`\ell`$. Hence $`\Theta(C,t')=\ell(\pi_sC(t'))`$ for all states and all $`t'\gt 0`$, because $`\ell_\varepsilon`$ does not depend on $`t'`$. So $`\Theta=\Theta_\ell`$.

**Step 4 (injectivity and (4)).** If $`\Theta_\ell=0`$ then $`\ell=0`$ by Lemma 14. $`\ell`$ is extended to $`F`$ by zero on $`F_{\ge s}`$. This is consistent for different $`s`$ because the component of $`\pi_{s_2}C(t)`$ in $`F_{\lt s_1}`$ is $`\pi_{s_1}C(t)`$ for $`s_1\lt s_2`$, by (10). The trajectory is smooth in $`t`$, $`\partial_tC`$ is a trajectory, and $`\pi_s\partial_tC(t)`$ equals the $`F_{\lt s}`$-component of $`M\pi_{s+\gamma}C(t)`$, by Lemma 5 as in the proof of surjectivity in Section 3. So $`\partial_t\Theta_\ell=\Theta_{\ell\circ M}`$. Finally, the ideal evolution of $`C^{(\lambda)}`$ at time $`\lambda^{-\gamma}t`$ is $`\lambda^{-N\gamma/2}C(t,\lambda x)`$ (Section 0.2), and $`\pi_s`$ of it is $`\lambda^{-N\gamma/2}\lambda^E\pi_sC(t)`$. This is the second formula in (4). $`\blacksquare`$

**Remark 1 (independence of the regularisation).** By Theorem 3 the space $`\mathcal O_N`$ with its actions does not depend on $`\kappa`$ or $`\chi`$.

**Remark 2 (size of the mixing constants).** In (15) the constants may grow like $`\varepsilon^{-s}`$. If $`s`$ is just above $`\mathrm{Re}\,\zeta_a`$ this is the expected size $`\varepsilon^{-\zeta_a}`$ up to an arbitrarily small power.

**Remark 3 (earlier fields).** The average in a state may carry a weight that depends on other fields at the initial time, because the argument is linear in $`C`$ and allows signed combinations of states. So (5) holds inside such correlation functions as well.

## 8. The correspondence: proof of Theorem 4

By Theorem 3, $`\mathcal O_N\cong F^\vee=\bigoplus_zF_z^*`$ and $`\partial_t`$ is the transpose $`M^T`$, which maps $`F_z^*`$ to $`F_{z+\gamma}^*`$. In finite dimensions the range of a transpose is the annihilator of the kernel. So $`\mathrm{Prim}_N=\bigoplus_zF_z^*/M^T(F_{z-\gamma}^*)=\bigoplus_zF_z^*/(\ker M|_{F_z})^\perp=\bigoplus_zZ_z^*`$, by restriction of $`\ell`$ to $`Z`$. This commutes with $`\Gamma`$ and with dilations. By (4) $`S_\lambda`$ acts on $`Z_\zeta^*`$ as the transpose of $`\lambda^{E-N\gamma/2}`$, with the only eigenvalue $`\lambda^{\zeta-N\gamma/2}`$. So the dimension is $`d_a=\zeta_a-N(2-\xi)/2=-\Delta_a`$.

*Multiplicities.* $`\dim Z_\zeta^*=\dim Z_\zeta`$ is the algebraic multiplicity. A matrix and its transpose have the same Jordan form, so the number of independent strictly homogeneous zero modes of degree $`\zeta`$ equals the number of independent primary classes that scale strictly with $`\lambda^{d_a}`$. *Sectors.* As a representation of $`\Gamma`$, $`Z_\zeta^*`$ is the dual of $`Z_\zeta`$. All irreducible representations of $`S_N`$ and $`O(d)`$ are real, hence self-dual. So every irreducible representation has the same multiplicity in both. Within a sector a Jordan basis of zero modes and the dual basis of primary classes give the bijection $`f_a\leftrightarrow\Theta_a`$.

*Towers.* By Theorem 1 $`M`$ is onto, so $`M^T=\partial_t`$ is injective on $`\mathcal O_N`$. It raises $`\mathrm{Re}z`$ by $`\gamma\gt 0`$ and $`\mathrm{Re}z\ge0`$ on $`F`$. Choose a graded complement $`B`$ of $`\partial_t\mathcal O_N`$. By induction on $`\mathrm{Re}z`$, $`\mathcal O_N=\bigoplus_{n\ge0}\partial_t^nB`$. So $`\mathcal O_N`$ is free with basis $`\Theta_{a,n}=\partial_t^n\Theta_{a,0}`$, where $`\Theta_{a,0}`$ is a graded basis of $`B`$ whose classes are dual to the zero modes $`f_a`$. Let $`f_{a,n}`$ be the dual basis of $`F`$. Each $`F_z`$ is finite-dimensional, so this is a basis. From $`\Theta_{b,m}(Mf_{a,n})=\Theta_{b,m+1}(f_{a,n})=\delta_{ab}\delta_{m+1,n}`$ we get $`Mf_{a,n}=f_{a,n-1}`$ and $`Mf_{a,0}=0`$. The $`f_{a,0}`$ are in $`Z`$ and dual to the classes of $`\Theta_{a,0}`$, so $`f_{a,0}=f_a`$. Expanding $`\pi_sC(t)`$ in this basis gives (5). $`\blacksquare`$

**Remark 4 (resonances).** If $`\zeta_b=\zeta_a+n(2-\xi)`$ for two zero modes, dilations on $`F_{\zeta_b}`$ may have a Jordan block that joins $`f_b`$ and $`f_{a,n}`$. Then $`f_{a,n}`$ or the representative $`\Theta_{b,0}`$ carries a logarithm. The primary class $`[\Theta_b]`$ in the quotient, its dimension and its multiplicity are not affected. This is why primaries are defined as classes modulo descendants.

**Remark 5 (N=2).** For $`N=2`$ and angular momentum $`l`$ there is one zero mode $`r^{\zeta}Y_l`$, $`\zeta=\frac12[-(d-2+\xi)+\sqrt{(d-2+\xi)^2+4l(l+d-2)(d-1+\xi)/(d-1)}]`$. So there is one primary for each component of $`Y_l`$. In the rotation-invariant sector it is $`\theta^2`$ alone, as said in the source. In this normalisation some primaries with $`l\gt 0`$ have positive dimension. The word "negative" in the source applies to the anomalous ones with $`\Delta_a\gt 0`$. The relation $`d_a=-\Delta_a`$ holds for all.

## 9. Forcing: proof of Theorem 5

With forcing, the $`n`$-point functions ($`n=N,N-2,\dots`$, down to $`1`$ or $`0`$) satisfy

```math
\partial_tC_n=M_n^\varepsilon C_n+\mathcal K_\Phi C_{n-2},\qquad(\mathcal K_\Phi C_{n-2})(x)=\sum_{i\lt j}\Phi(x_i-x_j)\,C_{n-2}(\hat x_{ij}), \tag{17}
```

where $`\hat x_{ij}`$ is $`x`$ without $`x_i,x_j`$. $`C_0=1`$, and $`C_1`$ is a constant. For $`n\le1`$ the space $`V_n`$ is a point, $`M_n=0`$, and $`F^{(n)}`$ is the constants. An upper index $`(n)`$ marks the objects of the previous sections for $`n`$ points. Let $`\mathbf H=\bigoplus_nL^2(Q_1^{(n)})`$. Removing points does not increase $`|x|`$, and the map $`x\mapsto\hat x_{ij}`$ is linear and onto. So $`\|\mathcal K_\Phi v\|\le C|\Phi|_\infty\|v\|`$ with $`|\Phi|_\infty`$ the supremum over $`|y|\le2`$.

**Solutions with a source.** For $`\varepsilon\in[0,1]`$, $`r\le1`$ and $`f\in L^2(Q_r)`$ we say that $`u`$ *solves with source $`f`$* on $`Q_r`$ if $`u\in L^2(Q_r)`$, $`(A^\varepsilon)^{1/2}\nabla u\in L^2_{loc}((-r^\gamma,0)\times B_r)`$ and $`\iint(-u\,\partial_t\phi+A^\varepsilon\nabla u\cdot\nabla\phi)=\iint f\phi`$ for all $`\phi\in C_c^\infty((-r^\gamma,0)\times B_r)`$. For $`f\in H`$ let $`\mathcal W_\varepsilon f`$ be the solution in $`L^2(-1,0,W_0^\varepsilon(B_1))`$ with source $`f`$ on $`Q_1`$ and zero value at $`t=-1`$ (Lions). Here $`W_0^\varepsilon(B_1)`$ is the space of the proof of Lemma 7 with $`B_1`$ in place of $`B_2`$.

**Lemma 15.** (a) Let $`0\lt r\lt r'\le1`$ and let $`u`$ solve with source $`f`$ on $`Q_{r'}`$. Then

```math
\sup_{-r^\gamma\lt t\lt 0}\int_{B_r}|u|^2+\iint_{Q_r}A^\varepsilon\nabla u\cdot\nabla\bar u+\iint_{Q_r}|\partial_tu|^2\le C(r,r')\iint_{Q_{r'}}(|u|^2+|f|^2).
```

(b) Let $`\varepsilon_j\in[0,1]`$ and let $`u_j`$ solve with source $`f_j`$ on $`Q_{r'}`$ at level $`\varepsilon_j`$, with $`u_j`$ and $`f_j`$ bounded in $`L^2(Q_{r'})`$. Then $`(u_j)`$ is precompact in $`L^2(Q_r)`$ for $`r\lt r'`$. If moreover $`\varepsilon_j\to0`$, $`u_j\rightharpoonup u`$ and $`f_j\rightharpoonup f`$ weakly in $`L^2(Q_{r'})`$, then $`u`$ solves with source $`f`$ at level $`0`$.
(c) $`\|\mathcal W_\varepsilon f\|\le\|f\|`$ for $`\varepsilon\in[0,1]`$. If $`\varepsilon_j\to0`$ and $`f_j\rightharpoonup f`$ weakly in $`H`$, then $`\mathcal W_{\varepsilon_j}f_j\to\mathcal W_0f`$ weakly in $`H`$ and strongly in $`L^2(Q_r)`$ for each $`r\lt 1`$.
(d) Let $`\mathbf C^\varepsilon`$ be the solution of (17) whose initial values are the correlation functions of a bounded state. For each $`T`$ the $`C_n^\varepsilon`$ are bounded on $`(0,T)\times V_n`$ uniformly in $`\varepsilon\in[0,1]`$. As $`\varepsilon\to0`$, $`C_n^\varepsilon\to C_n^0`$ weak-* in $`L^\infty((0,T)\times V_n)`$, and $`C_n^\varepsilon(t+\cdot)\to C_n^0(t+\cdot)`$ strongly in $`L^2(Q_r)`$ for $`r\lt 1`$, $`r^\gamma\lt t`$.
(e) In (d), $`\partial_t\mathbf C^\varepsilon`$ solves (17) with the entry $`0`$ for $`n=0`$. It is bounded in $`L^2`$ on $`Q_r`$ (as a function of $`t+\cdot`$) uniformly in $`\varepsilon\in[0,1]`$ and in $`t`$ from a compact subset of $`(r^\gamma,\infty)`$, and $`\partial_tC_n^\varepsilon(t+\cdot)\to\partial_tC_n^0(t+\cdot)`$ strongly in $`L^2(Q_r)`$.

*Proof.* (a) Take $`u_h`$, $`f_h`$ and $`\eta`$ as in the proof of Lemma 5. The coefficients do not depend on $`t`$, so $`u_h`$ solves with source $`f_h`$, and at each time $`\int\partial_tu_h\phi+\int A^\varepsilon\nabla u_h\cdot\nabla\phi=\int f_h\phi`$ for compactly supported $`\phi`$ of finite energy. With $`\phi=\eta^2\bar u_h`$ the identity of Lemma 5 gets the extra term $`\mathrm{Re}\iint\eta^2f_h\bar u_h\le\frac12\iint\eta^2(|f_h|^2+|u_h|^2)`$. This gives the first two bounds. With $`\phi=\eta^2\partial_t\bar u_h`$ the extra term is $`\mathrm{Re}\iint\eta^2f_h\partial_t\bar u_h\le\frac14\iint\eta^2|\partial_tu_h|^2+\iint\eta^2|f_h|^2`$. The gradient term of Lemma 5 is at most $`\frac14\iint\eta^2|\partial_tu_h|^2+C\iint_{\mathrm{supp}\,\eta}A^\varepsilon\nabla u_h\cdot\nabla\bar u_h`$. Both multiples of $`\iint\eta^2|\partial_tu_h|^2`$ are absorbed on the left. Let $`h\to0`$.

(b) By (a) and Lemma 1(c), $`\partial_tu_j`$ and $`A^{1/2}\nabla u_j`$ are bounded in $`L^2(Q_{r''})`$ for $`r''\lt r'`$. The proof of Lemma 6(a) uses only these two bounds. For the limit, the proof of Lemma 6(b) applies to the left side of the weak equation, because it uses only the local energy bound. The right side $`\iint f_j\phi`$ converges to $`\iint f\phi`$.

(c) Let $`W=\mathcal W_\varepsilon f`$. The energy identity is $`\frac12\|W(t)\|^2+\int_{-1}^t\!\int A^\varepsilon\nabla W\cdot\nabla\bar W=\mathrm{Re}\int_{-1}^t\!\int f\bar W`$. It gives $`\frac{d}{dt}\|W\|^2\le2\|f(t)\|\|W\|`$ for almost every $`t`$, hence $`\|W(t)\|\le\int_{-1}^t\|f(\tau)\|d\tau\le\|f\|`$. Hence $`\|W\|\le\|f\|`$, and the energy integral is at most $`\|f\|^2`$. Now let $`W_j=\mathcal W_{\varepsilon_j}f_j`$. By Lemma 1(c) $`W_j`$ is bounded in $`L^2(-1,0,W_0^0(B_1))`$. This is a Hilbert space, so a subsequence converges weakly in it to some $`W`$. For test functions in $`C_c^\infty([-1,0)\times B_1)`$, which include the zero initial value, the limit in the weak equation is taken as in Lemma 6(b), here with the bound on the whole of $`Q_1`$. So $`W`$ solves the problem that defines $`\mathcal W_0f`$. Its solution in $`L^2(-1,0,W_0^0(B_1))`$ is unique by Lions. So $`W=\mathcal W_0f`$, and the whole sequence converges weakly. Part (b) gives strong convergence in $`L^2(Q_r)`$.

(d) *Bound.* Let $`u`$ be real, in the energy class of Lemma 13, with $`\partial_tu=M^\varepsilon u+g`$, $`g`$ bounded and $`u(0)`$ bounded. Put $`m(t)=\sup|u(0)|+\int_0^t\sup|g(\tau)|d\tau\ge0`$ and $`v=(u-m)^+`$. If $`u_j\in C_c^\infty(V)`$ tends to $`u(t)`$ in the energy norm, the functions $`(u_j-m)^+`$ are Lipschitz with compact support, because $`m\ge0`$, have bounded energy norm, and converge to $`v(t)`$ in $`\mathcal Y`$. So $`v(t)`$ lies in the energy space. Testing with $`ve^{-2\psi}`$ gives

```math
\tfrac12\tfrac{d}{dt}\int v^2e^{-2\psi}=-\int A^\varepsilon\nabla v\cdot\nabla(ve^{-2\psi})+\int(g-\sup|g|)\,ve^{-2\psi}\le K\int v^2e^{-2\psi},
```

by the lower bound of the form in the proof of Lemma 13. As $`v(0)=0`$, Gronwall's inequality gives $`v=0`$. The same holds for $`-u`$, so $`|u|\le m`$. Now use induction in $`n`$. For $`n\le1`$, $`C_n`$ is a constant that does not depend on $`\varepsilon`$ or $`t`$. For $`n\ge2`$ the source is bounded by $`\binom n2\sup|\Phi|\sup|C^\varepsilon_{n-2}|`$.

*Convergence.* Again use induction. The case $`n\le1`$ is trivial. Let $`C^\varepsilon_{n-2}\to C^0_{n-2}`$ weak-*. For $`\varphi\in L^1((0,T)\times V_n)`$, integration over the fibres of the linear surjection $`x\mapsto\hat x_{ij}`$ turns $`\iint\varphi\,\Phi(x_i-x_j)C^\varepsilon_{n-2}(t,\hat x_{ij})`$ into the integral of $`C^\varepsilon_{n-2}`$ against a function in $`L^1((0,T)\times V_{n-2})`$, by Fubini. So the sources converge weak-*. As $`e^{-\psi}\in L^2(V_n)`$, they also converge weakly in $`L^2(0,T,\mathcal Y)`$. The $`C^\varepsilon_n`$ are bounded in the energy norm of Lemma 13. Each weak limit point is in the ideal energy class and solves the ideal equation with the limit source and the same initial value, as in Lemma 6(b). This solution is unique, so $`C_n^\varepsilon\rightharpoonup C_n^0`$. Since the $`C_n^\varepsilon`$ are bounded, the convergence is also weak-*. Strong convergence on $`Q_r`$ is part (b) on a cylinder $`Q_{r'}`$ with $`r\lt r'\lt 1`$, $`r'^\gamma\lt t`$.

(e) Let $`r\lt r''\lt r'\lt 1`$ with $`r'^\gamma\lt t`$. By (a) and (d), $`\partial_tC^\varepsilon_n`$ is bounded in $`L^2(Q_{r''})`$ uniformly in $`\varepsilon`$, for every $`n`$. The difference quotients $`(C_n^\varepsilon(t)-C_n^\varepsilon(t-\tau))/\tau`$ solve with the source $`\mathcal K_\Phi`$ of the difference quotients for $`n-2`$. Their $`L^2`$ norms on a slightly smaller cylinder are bounded by those of $`\partial_tC^\varepsilon_n`$, and the sources by those of $`\partial_tC^\varepsilon_{n-2}`$. By (a) their local energies are bounded uniformly in $`\tau`$. Let $`\tau\to0`$. So $`\partial_tC_n^\varepsilon`$ has finite local energy and solves with source $`\mathcal K_\Phi\partial_tC^\varepsilon_{n-2}`$. By (b) the family $`\partial_tC_n^\varepsilon`$ is precompact in $`L^2(Q_r)`$. By (d) it converges to $`\partial_tC^0_n`$ as a distribution, so it converges strongly. All constants are uniform for $`t`$ in a compact set. $`\square`$

**Solution spaces.** $`\mathbf X^{\varepsilon,\Phi}\subset\mathbf H`$ is the space of local solutions $`(u_n)`$ of (17) on the $`Q_1^{(n)}`$. By Lemma 15(c) $`\mathcal W_\varepsilon`$ is bounded on $`H`$ uniformly in $`\varepsilon\in[0,1]`$. Define $`\mathbf E_{\varepsilon,\Phi}:\mathbf H\to\mathbf X^{\varepsilon,\Phi}`$ by recursion in $`n`$,

```math
u_n=\Pi^{(n)}_\varepsilon(h_n-k_n)+k_n,\qquad k_n=\mathcal W_\varepsilon\mathcal K_\Phi u_{n-2}.
```

If $`h\in\mathbf X^{\varepsilon,\Phi}`$ then, by induction, $`u_{n-2}=h_{n-2}`$, $`h_n-k_n\in X^\varepsilon`$ and $`u_n=h_n`$. So $`\mathbf E`$ is a projection onto $`\mathbf X^{\varepsilon,\Phi}`$. It is block triangular ($`u_n`$ depends on $`h_{n'}`$ with $`n'\le n`$ only), and $`\|\mathbf E_{\varepsilon,\Phi}-\bigoplus_n\Pi_\varepsilon^{(n)}\|\le C|\Phi|_\infty`$ for $`|\Phi|_\infty\le1`$, uniformly in $`\varepsilon`$. For fixed $`\Phi`$ it converges on convergent arguments in the following sense: $`\mathbf T_{\varepsilon,\Phi}:=D\mathbf E_{\varepsilon,\Phi}\to\mathbf T_{0,\Phi}`$ in operator norm as $`\varepsilon\to0`$. To see this, let $`h_j\rightharpoonup h`$. We show by induction in $`n`$ that $`u_{n,j}`$ converges to $`u_n`$ weakly in $`L^2(Q_1)`$ and strongly in $`L^2(Q_r)`$, $`r\lt 1`$, where $`(u_n)=\mathbf E_{0,\Phi}h`$. For $`n\le1`$, $`u_n=\Pi^{(n)}h_n`$ is a projection on constants and this is clear. Suppose it holds for $`n-2`$. The operator $`\mathcal K_\Phi`$ is linear and bounded in $`L^2`$, so $`\mathcal K_\Phi u_{n-2,j}\rightharpoonup\mathcal K_\Phi u_{n-2}`$. By Lemma 15(c) $`k_{n,j}\to k_n=\mathcal W_0\mathcal K_\Phi u_{n-2}`$ weakly in $`L^2(Q_1)`$ and strongly in $`L^2(Q_r)`$. So $`h_{n,j}-k_{n,j}\rightharpoonup h_n-k_n`$, and the proof of Proposition 8 shows that $`\Pi_{\varepsilon_j}(h_{n,j}-k_{n,j})`$ converges to $`\Pi_0(h_n-k_n)`$ weakly in $`L^2(Q_1)`$ and, by Lemma 6(a), strongly in $`L^2(Q_r)`$. The sum is $`u_{n,j}`$. With $`r=\frac12`$ this gives $`\mathbf T_{\varepsilon_j,\Phi}h_j\to\mathbf T_{0,\Phi}h`$ strongly whenever $`h_j\rightharpoonup h`$. The same argument with $`\varepsilon_j=0`$ gives $`\mathbf T_{0,\Phi}h_j\to\mathbf T_{0,\Phi}h`$. So $`\|(\mathbf T_{\varepsilon_j,\Phi}-\mathbf T_{0,\Phi})h_j\|\ge c\gt 0`$ is impossible for unit vectors $`h_j`$, and the norms converge.

**Zoom.** $`D_\lambda\mathbf X^{\varepsilon,\Phi}\subset\mathbf X^{\varepsilon/\lambda,\Phi_\lambda}`$ for $`\lambda\le1`$, with $`\Phi_\lambda(y)=\lambda^\gamma\Phi(\lambda y)`$. All $`C^m`$ norms of $`\Phi_\lambda`$ on bounded sets are at most $`C_m\lambda^\gamma`$. So forcing disappears under zoom.

**Dichotomy.** $`\mathbf T_0=\bigoplus_nT_0^{(n)}`$ is compact. Take $`s`$ admissible for all $`n\le N`$, $`\mathbf P=\bigoplus P^{(n)}`$, $`\mathbf F_{\lt s}=\bigoplus_nF^{(n)}_{\lt s}=\mathbf P\mathbf H`$, and norms and $`\eta`$ as in Section 4. Fix $`r_0=2^{-i_0}`$, $`r_0^\gamma\lt t`$, so small that, for $`\varepsilon\le\varepsilon_*`$ and $`r\le r_0`$, $`\|\mathbf T_{\varepsilon,\Phi_r}-\mathbf T_0\|\le\eta`$. Put $`\varepsilon_j=2^j\varepsilon/r_0`$, $`\Phi_j=\Phi_{2^{-j}r_0}`$, $`\mathbf T_j=\mathbf T_{\varepsilon_{j-1},\Phi_{j-1}}`$ for $`1\le j\le J`$, with $`J`$ the largest integer with $`\varepsilon_J\le\varepsilon_*`$, and $`G_0=\bigoplus_nG^{(n),\varepsilon_0}_{\lt s}|_{Q_1}`$. (The elements of $`G_0`$ solve the unforced equations. The first step maps them to $`G_1\subset\mathbf X^{\varepsilon_1,\Phi_1}`$.) For a trajectory $`\mathbf C^\varepsilon`$ of (17), $`h_0=D_{r_0}\mathbf C^\varepsilon(t+\cdot)\in\mathbf X^{\varepsilon_0,\Phi_0}`$ and $`h_j=\mathbf T_jh_{j-1}=D_{2^{-j}r_0}\mathbf C^\varepsilon(t+\cdot)`$. Lemma 11 gives $`g_0\in G_0`$ with $`\|h_J-g_J\|\le C2^{-s'J}\|h_0\|`$.

**Convergence.** By Lemma 15(d) $`\mathbf C^\varepsilon(t+\cdot)\to\mathbf C^0(t+\cdot)`$ strongly in $`L^2(Q_{r_0})`$, and the norms are bounded uniformly in $`\varepsilon`$. So $`h_0`$ converges as $`\varepsilon\to0`$. For each fixed $`j`$, $`\mathbf T_j`$ converges in norm, the graph map $`\Psi_0`$ of $`G_0`$ tends to zero by (13), and the terms in the explicit formula of Lemma 11 are dominated by $`C2^{-(s'-s)j}`$. So $`\mathbf Pg_0`$ converges to a limit, which is the element given by Lemma 11 with $`J=\infty`$ for the ideal operators $`\mathbf T_{0,\Phi_{j-1}}`$ and $`G_0=\mathbf F_{\lt s}`$. Call it $`\pi^\Phi_s\mathbf C(t)\in\mathbf F_{\lt s}`$ (in the coordinates of $`Q_1`$ after the zoom by $`r_0`$). It depends linearly and continuously on $`h_0`$. As all operators are block triangular with the unforced operators on the diagonal, so is $`h_0\mapsto\pi^\Phi_s`$. In particular, if $`C_{n'}=0`$ for $`n'\lt n`$, then $`(\pi_s^\Phi\mathbf C)_{n'}=0`$ for $`n'\lt n`$ and $`(\pi^\Phi_s\mathbf C)_n=D_{r_0}\pi_sC_n(t)`$.

**Local polynomials.** *Jets separate $`G_J`$ for small $`\varepsilon`$:* there are $`m`$ and $`c\gt 0`$ with

```math
\sum_{n}\sum_{|\alpha|\le m}|\partial^\alpha g_n(0,0)|\ge c\|g\|\qquad(g\in G_J). \tag{18}
```

Let $`G'_J=\bigoplus_nG^{(n),\varepsilon_J}_{\lt s}|_{Q_1}`$, which is the image of $`G_0`$ under the unforced operators. Let $`\Psi_j`$ and $`\Psi_j'`$ be the graph maps of $`G_j`$ and $`G_j'`$. By Lemma 9(c) $`\|\Psi_j-\Psi'_j\|\le\kappa_0\|\Psi_{j-1}-\Psi'_{j-1}\|+C2^{-\gamma j}`$, because the forced and the unforced operator at step $`j`$ differ by at most $`C|\Phi_{j-1}|_\infty\le C2^{-\gamma j}`$. So $`\|\Psi_J-\Psi_J'\|\to0`$ as $`J\to\infty`$, that is, as $`\varepsilon\to0`$. For $`v\in\mathbf F_{\lt s}`$ let $`g\in G_J`$, $`g'\in G_J'`$ be the elements over $`v`$. Let $`g''\in\mathbf X^{\varepsilon_J,\Phi_J}`$ be given by $`g''_n=g'_n+\mathcal W\mathcal K g''_{n-2}`$ with forcing covariance $`\Phi_J`$. The levels $`\varepsilon_J`$ lie in $`[\varepsilon_*/2,\varepsilon_*]`$, where the equations are uniformly parabolic with uniformly smooth coefficients. Interior regularity, by induction in $`n`$, bounds the derivatives at $`(0,0)`$ of $`g''_n-g'_n`$ by $`C2^{-\gamma J}\|v\|`$, and those of $`g-g''\in\mathbf X^{\varepsilon_J,\Phi_J}`$ by $`C\|g-g''\|\le C(\|\Psi_J-\Psi_J'\|+2^{-\gamma J})\|v\|`$. For $`g'`$ the estimate (18) holds uniformly for levels in $`[\varepsilon_*/2,\varepsilon_*]`$ by Lemma 12 and scaling. So (18) holds for small $`\varepsilon`$.

Let $`\ell`$ be a functional on $`\mathbf F_{\lt s}`$. The functional $`g_J\mapsto\ell(\mathbf Pg_0)`$ on $`G_J`$ has norm at most $`C2^{sJ}`$ by Lemma 9(a). By (18) it is a combination of derivatives at $`(0,0)`$ with coefficients at most $`C2^{sJ}`$. After undoing the zoom by $`2^{-J}r_0`$ this is a local polynomial $`\mathbf P_\varepsilon=\sum_nP_\varepsilon^{(n)}`$ with coefficients bounded by a power of $`1/\varepsilon`$. On $`h_J-g_J\in\mathbf X^{\varepsilon_J,\Phi_J}`$ it is at most $`C2^{sJ}2^{-s'J}\to0`$. So

```math
\langle\mathbf P_\varepsilon\rangle=\ell(\mathbf Pg_0)+o(1)\to\ell(\pi_s^\Phi\mathbf C(t))=:\Theta^\Phi_\ell . \tag{19}
```

The trajectory was used on $`Q_{r_0}`$, which needs $`t\gt r_0^\gamma`$. For a smaller $`t\gt 0`$ the same $`\mathbf P_\varepsilon`$ works. Choose $`i`$ with $`(2^{-i}r_0)^\gamma\lt t`$ and start Lemma 11 at step $`i`$, with the graph $`G_i`$ of the sequence above and with $`h_i=D_{2^{-i}r_0}\mathbf C^\varepsilon(t+\cdot)`$. It gives an element $`g_i\in G_i`$, and $`g_i=\mathbf T_i\cdots\mathbf T_1g_0`$ with a unique $`g_0\in G_0`$. Again $`\|h_J-g_J\|\le C_i2^{-s'J}\|h_i\|`$ and $`\mathbf Pg_0`$ converges, so (19) holds with $`\pi_s^\Phi\mathbf C(t):=\lim\mathbf Pg_0`$. For $`t\gt r_0^\gamma`$ this is the previous definition by the uniqueness in Lemma 11, and the block triangular form is the same.

**Conclusion.** The span of the vectors $`(C_N,C_{N-2},\dots)`$ of states contains $`(C_N,0,\dots,0)`$ and in general vectors with one nonzero entry (replace $`\theta_0`$ by $`a\theta_0`$ and take the coefficient of $`a^n`$). By the triangular form and Lemma 14 for each $`n`$, the vectors $`\pi_s^\Phi\mathbf C(t)`$ span $`\mathbf F_{\lt s}`$. The argument of Step 3 in Section 7 then shows that every element of $`\mathcal O^\Phi_{\le N}`$ is a $`\Theta^\Phi_\ell`$ with a unique $`\ell=(\ell_N,\ell_{N-2},\dots)`$. Map $`\Theta^\Phi_\ell`$ to its restriction to initial data $`(C_N,0,\dots,0)`$. These evolve without forcing terms, and the restriction is $`\Theta_{\ell_N}`$ up to the dilation by $`r_0`$. So the map $`\mathcal O^\Phi_{\le N}\to\mathcal O_N`$ is well defined and onto. Its kernel is $`\{\ell_N=0\}`$. By the triangular form these are the functionals of the system truncated to degrees at most $`N-2`$, that is, $`\mathcal O^\Phi_{\le N-2}`$. For $`\partial_t`$: by Lemma 15(e) $`\partial_t\mathbf C^\varepsilon`$ solves (17) and converges in $`L^2(Q_r)`$. The derivation of (19) used only these two properties of the trajectory. So $`\frac{d}{dt}\langle\mathbf P_\varepsilon\rangle=\mathbf P_\varepsilon\,\partial_t\mathbf C^\varepsilon(t)|_0\to\ell(\pi_s^\Phi\partial_t\mathbf C(t))`$, with bounds that are uniform for $`t`$ in compact subsets of $`(0,\infty)`$. The limit is continuous in $`t`$, because $`\tau\mapsto\partial_t\mathbf C^0(\tau+\cdot)`$ is continuous with values in $`L^2(Q_r)`$ and $`\pi_s^\Phi`$ is continuous. Integrate in $`t`$ and let $`\varepsilon\to0`$. By dominated convergence $`\Theta^\Phi_\ell`$ is differentiable in $`t`$, and its derivative is the limit of $`\mathbf P_\varepsilon\,\partial_t\mathbf C^\varepsilon|_0=\mathbf P_\varepsilon(\mathbf M^\varepsilon+\mathcal K_\Phi)\mathbf C^\varepsilon|_0`$. This is the average of a local polynomial of degrees at most $`N`$ with coefficients bounded by a power of $`1/\varepsilon`$. So $`\partial_t`$ acts on $`\mathcal O^\Phi_{\le N}`$, and on the quotient it is $`\partial_t`$ of $`\mathcal O_N`$. With Theorem 4, $`\mathcal O^\Phi_{\le N}/(\mathcal O^\Phi_{\le N-2}+\partial_t\mathcal O^\Phi_{\le N})\cong\mathcal O_N/\partial_t\mathcal O_N\cong Z^\vee`$. $`\blacksquare`$

**Corollary 5.1 (stationary states).** Let $`\mathbf C^\varepsilon`$ be stationary (time-independent) solutions of (17), for a sequence $`\varepsilon\to0`$, which are bounded in $`L^2(B_1)`$ uniformly in $`\varepsilon`$. Then along a subsequence they converge in $`L^2_{loc}(B_1)`$ to an ideal stationary solution $`\mathbf C`$, and $`\langle\mathbf P_\varepsilon\rangle\to\ell(\pi_s^\Phi\mathbf C)`$ for the same local polynomials. *Proof.* Use induction in $`n`$. The sources $`\mathcal K_\Phi C^\varepsilon_{n-2}`$ are bounded in $`L^2(Q_1)`$, and along a subsequence they converge weakly. Lemma 15(b) gives a further subsequence along which $`C_n^\varepsilon`$ converges strongly in $`L^2(B_r)`$, $`r\lt 1`$, to a solution of the ideal equation with the limit source. The derivation of (19) used only that the trajectory solves (17) on $`Q_{r_0}`$ and converges in $`L^2(Q_{r_0})`$. $`\square`$

The uniform bound in Corollary 5.1 is assumed, not proved.

## 10. What is used and what is not claimed

Textbook results used without proof: the theorem of Lions on parabolic problems, Lax-Milgram, Rellich and Sobolev, the spectral theory of compact operators, Moser iteration, interior regularity of parabolic equations with smooth coefficients, analyticity of solutions of elliptic equations with analytic coefficients, and the closed equations (3) and (17) of the Kraichnan model.

Not claimed: that degrees are real or simple, that no logarithms occur at resonances, rates of convergence, and convergence of the infinite sum in (5). The expansion is asymptotic. Operators are classified modulo total derivatives, in homogeneous states.

Relation to earlier work. The finite-order expansion of ideal correlation functions, in other words the finiteness of $`F_{\lt s}`$ and (10), was obtained before by Titov (public issue 796) with a Mellin pencil, also with forcing and spectator points. Section 3 is an independent short proof. That work states that it does not classify renormalised local products and gives no uniform passage from positive diffusivity. Towers of slow modes were derived by Bernard, Gawedzki and Kupiainen under assumptions on analytic continuation and absence of resonances. New here are Sections 4, 5, 7, 8 and 9: the passage from the smooth theory (Theorem 2), the construction and the complete classification of the renormalised local operators (Theorem 3), the duality of primaries and zero modes with multiplicities (Theorem 4) and its forced version (Theorem 5).

Relation to Liouville-type theorems. Theorem 2 counts solutions of polynomial growth of one operator by those of its limit at infinity. Results of this kind are known for other classes. Li and Wang (Ann. of Math. 152, 2000, math/0009254) report two of them. For uniformly elliptic operators in divergence form with Lipschitz periodic coefficients, Avellaneda and Lin showed that solutions of polynomial growth are polynomials with periodic coefficients and correspond linearly to harmonic polynomials. F.-H. Lin treated asymptotically conic elliptic operators by G-convergence and obtained finite dimensions. Li and Wang themselves count solutions for uniformly elliptic operators with measurable coefficients. Lin and Zhang (arXiv 1712.04091) show that ancient solutions of the heat equation with polynomial growth are polynomials in time and form a finite-dimensional space, under a volume doubling condition and a mean value inequality. These theorems do not apply as stated. Here $`A`$ vanishes on the coincidence set $`\Sigma`$ like $`\rho^\xi`$ in some directions and grows like $`|x|^\xi`$, so neither $`M`$ nor $`M^\varepsilon`$ is uniformly elliptic on $`V`$, and the limit operator is degenerate along cones that reach infinity. We also need equality of dimensions with multiplicities and convergence of the solution spaces, not only a bound on a dimension. Section 4 gives this from norm convergence of $`T_\varepsilon`$ alone.
