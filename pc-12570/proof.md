# Normal linear stability of the planar interface in Active Model B+

## 0. Setting and results

Let $`K\gt 0`$, $`a\lt 0\lt b`$, let $`\lambda,\zeta`$ be any finite real numbers, and put $`\nu=\lambda-\zeta/2`$, $`f(\phi)=a\phi^2/2+b\phi^4/4`$. The equation is

```math
\partial_t\phi=\partial_x^2\big[f'(\phi)-K\phi_{xx}+\nu\phi_x^2\big].
```

A planar profile is a stationary solution $`\phi_0`$ with two different limits $`\phi_-,\phi_+`$ at $`x=\mp\infty`$. The linearization at $`\phi_0`$ is

```math
u_t=Lu,\qquad L=\partial_x^2A,\qquad Au=f''(\phi_0)u-Ku''+2\nu\phi_0'u'.
```

$`L`$ acts in $`L^2(\mathbb R)`$ with domain $`H^4(\mathbb R)`$. Notation used throughout:

```math
g=\phi_0',\qquad w=e^{-2\nu\phi_0/K},\qquad D_\pm=f''(\phi_\pm).
```

**Theorem 1 (profile).** For every real $`\nu`$ a planar profile exists. It is unique up to translation and reflection $`x\to-x`$. It is strictly monotone, $`D_\pm\gt 0`$, and $`\phi_0-\phi_\pm`$ and all derivatives of $`\phi_0`$ tend to zero exponentially.

The reflection leaves the equation unchanged, so we take $`\phi_0`$ increasing, that is $`g\gt 0`$.

**Theorem 2 (spectrum).** For all finite $`\lambda,\zeta`$ the spectrum of $`L`$ in $`L^2(\mathbb R)`$ is exactly $`(-\infty,0]`$. There is no eigenvalue, real or complex, outside $`(-\infty,0]`$.

**Theorem 3 (no algebraic growth).** Let $`N(u_0)=\|u_0\|_{L^2}+\|(1+|x|)u_0\|_{L^1}\lt \infty`$ and let $`c=\int u_0/(\phi_+-\phi_-)`$. There is a constant $`C`$, depending only on $`K,a,b,\nu`$, such that for all $`t\ge1`$ and all $`p\in[2,\infty]`$

```math
\|e^{tL}u_0-c\phi_0'\|_{L^p}\le C t^{-1/2}N(u_0).
```

For $`0\le t\le1`$ one has $`\|e^{tL}u_0\|_{L^2}\le C\|u_0\|_{L^2}`$. In particular a localized perturbation with zero integral has $`c=0`$ and decays at least like $`t^{-1/2}`$ in every $`L^p`$ norm, $`2\le p\le\infty`$, for $`t\ge1`$.

So the linearized dynamics admits no growth, exponential or algebraic, for localized perturbations with zero integral. This holds at every finite $`\lambda,\zeta`$. The parameters enter only through $`\nu`$, so the values at which height ripples are unstable are included.

**What is new and what is not.** The case $`\zeta=2\lambda`$ ($`\nu=0`$) was known, because the operator is then self-adjoint (arXiv 2103.15563, Appendix D, and the references there). For general $`\lambda,\zeta`$ that paper reports numerical spectra, and arXiv 2412.02854, Sec. II.4, calls an analytic proof an open problem. The finite-interval Lemma 5 is close to classical results. For real eigenvalues it is contained in the results recalled by Elias and Pinkus (2002, Section 1), who credit Krein, Karlin and Karon. That section describes real eigenvalues only. The exclusion of non-real eigenvalues belongs to the theory of oscillation kernels, whose original sources were not consulted. Lemma 5 is therefore proved here in full, and it is not claimed as new. Howard (Commun. Math. Phys. 269, 2007) treats fronts of $`u_t=(b(u)u_x)_x-(c(u)u_{xxx})_x`$. This class has no squared-gradient term in the chemical potential, so it does not contain AMB+ with $`\nu\ne0`$. Spectral stability is a hypothesis there (condition (D)), and it is verified in the explicit $`\tanh`$ case, where the integrated operator is self-adjoint. The factorization in Lemma 4 that makes Lemma 5 applicable to AMB+, the passage to the whole line and the analysis at $`\sigma=0`$ for $`\nu\ne0`$ are the new parts.

## 1. The profile (proof of Theorem 1)

Let $`\phi`$ be a stationary solution with limits $`\phi_\pm`$, $`\phi_-\ne\phi_+`$. Then $`f'(\phi)-K\phi''+\nu\phi'^2=\mu(x)`$, where $`\mu(x)`$ is affine because its second derivative is zero. Put $`q=\phi'e^{-\nu\phi/K}`$. Then

```math
q'=\frac1Ke^{-\nu\phi/K}\big(f'(\phi)-\mu(x)\big).
```

If $`\mu`$ had non-zero slope, $`|q'|`$ would tend to infinity as $`x\to\infty`$ with $`q'`$ of one sign. Then $`|\phi'|\to\infty`$ with one sign, and $`\phi`$ would be unbounded. So $`\mu`$ is constant. Now $`q'`$ has limits at $`\pm\infty`$. They are zero by the same argument, so $`f'(\phi_\pm)=\mu`$. As $`\phi`$ converges and $`q'\to0`$, also $`q\to0`$ and $`\phi'\to0`$ at $`\pm\infty`$.

**First integral.** Put $`W(\phi)=\int_{\phi_-}^{\phi}(f'(s)-\mu)e^{-2\nu s/K}ds`$ and $`H=\phi'^2e^{-2\nu\phi/K}-\frac2KW(\phi)`$. Then

```math
H'=\frac{2\phi'}{K}e^{-2\nu\phi/K}\big[K\phi''-\nu\phi'^2-(f'(\phi)-\mu)\big]=0.
```

Letting $`x\to-\infty`$ gives $`H=0`$. Letting $`x\to+\infty`$ gives $`W(\phi_+)=0`$. So $`\frac2KW(\phi)=\phi'^2e^{-2\nu\phi/K}\ge0`$ on the orbit.

**Which roots.** $`\phi_-`$ and $`\phi_+`$ are two different roots of the cubic $`f'-\mu`$ with $`W(\phi_-)=W(\phi_+)=0`$. If the cubic has at most two different real roots, it has one sign between them, $`W`$ is strictly monotone there, and $`W(\phi_+)=0`$ is impossible. So it has three simple roots $`r_1\lt r_2\lt r_3`$, with $`f'-\mu\gt 0`$ on $`(r_1,r_2)`$ and $`\lt 0`$ on $`(r_2,r_3)`$. For neighbouring roots $`W`$ is again strictly monotone between them. Hence $`\{\phi_-,\phi_+\}=\{r_1,r_3\}`$, and $`D_\pm=f''(\phi_\pm)\gt 0`$ because $`r_1,r_3`$ are simple outer roots of a cubic with positive leading coefficient.

**The value of $`\mu`$.** Three simple roots occur exactly for $`\mu`$ in an open interval $`(\mu_*,\mu^*)`$ between the two critical values of $`f'`$. Put $`G(\mu)=\int_{r_1(\mu)}^{r_3(\mu)}(f'(s)-\mu)e^{-2\nu s/K}ds`$. Then $`G'(\mu)=-\int_{r_1}^{r_3}e^{-2\nu s/K}ds\lt 0`$, because the end-point terms vanish. As $`\mu\downarrow\mu_*`$ the roots $`r_2,r_3`$ merge and $`G`$ tends to an integral of a positive function. As $`\mu\uparrow\mu^*`$ the roots $`r_1,r_2`$ merge and $`G`$ tends to an integral of a negative function. So $`G`$ has exactly one zero, and $`\mu`$ is unique.

**Existence and monotonicity.** For this $`\mu`$ (and $`\phi_-=r_1`$, say) $`W\gt 0`$ on $`(r_1,r_3)`$, since $`W`$ increases on $`(r_1,r_2)`$, decreases on $`(r_2,r_3)`$ and vanishes at both ends. The first-order equation

```math
\phi'=\sqrt{\tfrac2KW(\phi)}\,e^{\nu\phi/K}
```

started at $`r_2`$ has an increasing solution. Near $`r_3`$ one has $`\frac2KW(\phi)e^{2\nu\phi/K}=\frac{D_+}{K}(\phi-r_3)^2(1+O(\phi-r_3))`$, and similarly near $`r_1`$. So the right side vanishes linearly at $`r_1,r_3`$, the solution exists for all $`x`$ and converges exponentially with rates $`\sqrt{D_\pm/K}`$. Differentiating $`H=0`$ and dividing by $`\phi'\gt 0`$ gives the second-order equation. The derivatives decay exponentially, by the equation and its derivatives.

**Uniqueness.** Let $`\phi`$ be any profile. If $`\phi`$ takes the value $`r_1`$ or $`r_3`$ at a finite point, then $`H=0`$ gives $`\phi'=0`$ there, and $`\phi`$ is constant by uniqueness for the second-order equation, a contradiction. So $`\phi`$ never takes these values. As its limits are $`r_1`$ and $`r_3`$, its range is $`(r_1,r_3)`$. There $`W\gt 0`$, so $`\phi'\ne0`$ everywhere and $`\phi'`$ has a fixed sign. If the sign is positive, $`\phi`$ solves the first-order equation above and is a translate of the solution constructed. If it is negative, this holds for $`\phi(-x)`$. $`\square`$

## 2. Factorization

**Lemma 4.** $`Ag=0`$ and

```math
Au=-\frac{K}{wg}\Big(wg^2\Big(\frac ug\Big)'\Big)'.\tag{1}
```

If $`\sigma\ne0`$, $`m=Au`$ and $`m''=\sigma u`$ on an interval, then

```math
Pm:=a_1\big(a_2(a_3m'')'\big)'=-\sigma m,\qquad a_1=\frac K{wg},\quad a_2=wg^2,\quad a_3=\frac1g,\tag{2}
```

with $`a_1,a_2,a_3`$ smooth and positive.

*Proof.* Differentiating $`f'(\phi_0)-K\phi_0''+\nu\phi_0'^2=\mu`$ gives $`f''(\phi_0)g-Kg''+2\nu gg'=0`$, which is $`Ag=0`$. We have $`w'=-(2\nu g/K)w`$ and $`wg^2(u/g)'=w(gu'-g'u)`$. Hence

```math
-\frac K{wg}\big(w(gu'-g'u)\big)'=-\frac Kg(gu''-g''u)+2\nu(gu'-g'u)=-Ku''+2\nu gu'+\frac{Kg''-2\nu gg'}{g}u,
```

and the last coefficient is $`f''(\phi_0)`$. This is (1). Inserting $`u=m''/\sigma`$ in $`m=Au`$ gives (2). $`\square`$

## 3. The clamped problem on a finite interval

For a real continuous function $`y`$ on $`I=[-R,R]`$ let $`S(y)\in\{0,1,\dots,\infty\}`$ be the number of strong sign changes. This is the largest $`k`$ such that there are points $`x_0\lt \dots\lt x_k`$ in $`I`$ with $`y(x_i)y(x_{i+1})\lt 0`$ for all $`i\lt k`$ (and $`S(0)=0`$). If $`y_j\to y`$ uniformly and $`S(y)\lt \infty`$, then $`S(y_j)\ge S(y)`$ for large $`j`$. Multiplication by a positive function does not change $`S`$. Call $`m\in C^4(I)`$ clamped if $`m=m'=0`$ at $`\pm R`$.

**Lemma 5.** Let $`a_1,a_2,a_3`$ be smooth and positive on $`I`$ and $`Pm=a_1(a_2(a_3m'')')'`$. If $`m\not\equiv0`$ is clamped, possibly complex valued, and $`Pm=\rho m`$ with $`\rho\in\mathbb C`$, then $`\rho`$ is real and positive.

*Proof.* **(a)** *Let $`m\not\equiv0`$ be real and clamped with $`S(m)=S\lt \infty`$. Then there are $`S+1`$ points at which $`Pm`$ has alternating signs, and the first of these signs is the sign of $`m`$ at the first point of any alternating sequence of length $`S+1`$ for $`m`$. In particular $`Pm\not\equiv0`$ and $`S(Pm)\ge S(m)`$.*
Take $`x_0\lt \dots\lt x_S`$ with alternating signs of $`m`$, and let $`m(x_0)\gt 0`$ without loss of generality. All these points are inside $`I`$. We use the mean value theorem on consecutive points.
- $`m(-R)=0`$, $`m(x_0)\gt 0`$, and so on up to $`m(R)=0`$. So $`m'`$ takes the signs $`+,-,+,\dots`$ at $`S+2`$ increasing points.
- $`m'(\pm R)=0`$. In the same way $`m''`$, and therefore $`z=a_3m''`$, takes the signs $`+,-,+,\dots`$ at $`S+3`$ increasing points.
- Between consecutive points of these, $`z'`$ takes the signs $`-,+,-,\dots`$ at $`S+2`$ increasing points. The same holds for $`a_2z'`$.
- Between consecutive points of these, $`(a_2z')'`$ takes the signs $`+,-,+,\dots`$ at $`S+1`$ increasing points. The same holds for $`Pm`$.

**(b)** *If in addition $`m''(-R)=0`$, then $`S(Pm)\ge S(m)+1`$.* Now $`z(-R)=0`$ and $`z`$ is positive at the first of the $`S+3`$ points. This gives one more point, before the others, with $`z'\gt 0`$. So $`a_2z'`$ has $`S+3`$ alternating points and $`(a_2z')'`$ has $`S+2`$.

**(c)** *$`\rho`$ is not real and $`\le0`$.* Let $`\rho`$ be real. We may take $`m`$ real. It solves a linear fourth-order equation with smooth coefficients. If $`m`$ had infinitely many zeros they would accumulate, all derivatives of $`m`$ would vanish at the accumulation point by Rolle's theorem, and $`m\equiv0`$. So $`S(m)\lt \infty`$. By (a) $`Pm\not\equiv0`$, so $`\rho\ne0`$. If $`\rho\lt 0`$, then $`S(Pm)=S(m)=S`$. The alternating sequence of length $`S+1`$ for $`Pm`$ in (a) starts with the sign $`\epsilon`$ of $`m(x_0)`$. As $`Pm=\rho m`$, the same points form an alternating sequence of length $`S+1`$ for $`m`$ that starts with $`-\epsilon`$. Two alternating sequences of the maximal length $`S+1`$ of one function have the same first sign. (If the first signs differ, let $`x_0`$ and $`x_0'`$ be the first points. Placing the smaller of the two before the other sequence gives an alternating sequence of length $`S+2`$, a contradiction. The case $`x_0=x_0'`$ is excluded by the signs.) This contradiction shows $`\rho\gt 0`$.

**(d)** *$`\rho`$ is real.* Suppose $`\rho=re^{i\theta}`$ is not real. Then $`\mathrm{Re}\,m`$ and $`\mathrm{Im}\,m`$ are linearly independent over $`\mathbb R`$, since a dependence would give a real eigenfunction with a non-real eigenvalue of the real operator $`P`$. Let $`V`$ be their real span. The map $`\mathbb C\to V`$, $`\gamma\mapsto\mathrm{Re}(\gamma m)`$ is a real linear bijection, and $`P`$ acts as $`\gamma\mapsto\rho\gamma`$. So $`P`$ maps $`V`$ onto $`V`$, all elements of $`V`$ are clamped, and $`P^{-1}`$ on $`V`$ is $`\gamma\mapsto\rho^{-1}\gamma`$. Every $`y\in V`$ solves $`(P-\rho)(P-\bar\rho)y=0`$, a linear equation of order eight with smooth coefficients and leading coefficient without zeros. As in (c), $`S(y)\lt \infty`$ for $`y\in V\setminus\{0\}`$.
Since $`\dim V=2`$ there is $`y\in V`$, $`y\neq0`$, with $`y''(-R)=0`$. By (b), $`S(Py)\ge S(y)+1`$. By (a), applied to $`P^{-1}y,P^{-2}y,\dots`$, we get $`S(P^{-n}y)\le S(y)`$ for $`n\ge1`$. Let $`y\leftrightarrow\gamma`$. Then $`r^nP^{-n}y\leftrightarrow e^{-in\theta}\gamma`$ and $`r^{-1}Py\leftrightarrow e^{i\theta}\gamma`$. There are $`n_j\to\infty`$ with $`e^{i(n_j+1)\theta}\to1`$. So $`r^{n_j}P^{-n_j}y\to r^{-1}Py`$ uniformly on $`I`$. By lower semicontinuity $`S(Py)\le S(P^{-n_j}y)\le S(y)`$ for large $`j`$. This contradicts $`S(Py)\ge S(y)+1`$. $`\square`$

## 4. Decaying solutions and clamped solutions

Let $`\Omega=\mathbb C\setminus(-\infty,0]`$. For $`\sigma\in\Omega`$ the equations $`m=Au`$, $`m''=\sigma u`$ are the system

```math
Y'=M(x,\sigma)Y,\quad Y=(m,m',u,u')^T,\quad m''=\sigma u,\quad u''=\tfrac1K\big(f''(\phi_0)u+2\nu gu'-m\big).\tag{3}
```

$`M`$ is affine in $`\sigma`$, and $`|M(x,\sigma)-M_\pm(\sigma)|\le C_0e^{-\eta|x|}`$ for $`\pm x\ge0`$ with $`C_0,\eta\gt 0`$ independent of $`\sigma`$.

**Limit matrices.** An eigenvector of $`M_\pm`$ for the eigenvalue $`k`$ with $`u=1`$ has $`m=D_\pm-Kk^2`$ and $`k^2m=\sigma`$, so

```math
Kk^4-D_\pm k^2+\sigma=0,\qquad v_k\ \text{is a multiple of}\ (1,k,k^2/\sigma,k^3/\sigma)^T.
```

If $`k=iq`$ with $`q`$ real, then $`\sigma=-q^2(D_\pm+Kq^2)\in(-\infty,0]`$. So for $`\sigma\in\Omega`$ no eigenvalue is imaginary. The eigenvalues come in pairs $`\pm k`$. Hence two (with multiplicity) have positive and two negative real part. Let $`E^u_\pm(\sigma),E^s_\pm(\sigma)`$ be the corresponding two-dimensional spectral subspaces of $`M_\pm`$. The spectral projections are analytic in $`\sigma\in\Omega`$.

**Transversality.** Let $`\mathcal C=\{m=m'=0\}\subset\mathbb C^4`$. Then $`\mathcal C\cap E^u_\pm=\mathcal C\cap E^s_\pm=\{0\}`$. Let $`k_1,k_2`$ be the two eigenvalues in question. If $`k_1\ne k_2`$, the $`(m,m')`$ parts $`(1,k_1),(1,k_2)`$ of the basis are independent. If $`k_1=k_2=k`$, the subspace is spanned by $`v_k`$ and $`\partial_kv_k`$ taken from the curve $`k\mapsto(1,k,k^2/\sigma,k^3/\sigma)`$. This holds because the first two equations of $`M_\pm`$ and the relation $`u=m''/\sigma`$ show that $`M_\pm`$ is similar, by $`(m,m',u,u')\leftrightarrow(m,m',m'',m''')`$, to a companion matrix. The $`(m,m')`$ parts $`(1,k),(0,1)`$ are independent.

**Lemma 6.** Let $`\bar{\mathbb D}\subset\Omega`$ be a closed disk. For $`X`$ large there is, for each $`\sigma`$ in a neighbourhood of $`\bar{\mathbb D}`$, a two-dimensional space $`U^+(\sigma)`$ of solutions of (3) that are bounded on $`[X,\infty)`$. They decay exponentially, and $`U^+(\sigma)`$ has a basis $`Y_1,Y_2`$ analytic in $`\sigma`$. For $`R`$ large the two-dimensional space of solutions with $`Y(R)\in\mathcal C`$ has a basis $`Y_{1,R},Y_{2,R}`$ analytic in $`\sigma`$, and $`Y_{j,R}(0)\to Y_j(0)`$ uniformly on $`\bar{\mathbb D}`$ as $`R\to\infty`$. The mirror statement holds at $`-\infty`$.

*Proof.* Write $`M_+`$ for $`M_+(\sigma)`$, $`\Pi_s,\Pi_u`$ for its spectral projections and $`B=M-M_+`$. By compactness there are $`C,\delta\gt 0`$ with $`|e^{M_+x}\Pi_s|\le Ce^{-2\delta x}`$ and $`|e^{-M_+x}\Pi_u|\le Ce^{-2\delta x}`$ for $`x\ge0`$, uniformly in $`\sigma`$. Let $`Q`$ be the projection onto $`\mathcal C`$ along $`E^u_+`$. It is analytic and bounded on a neighbourhood of $`\bar{\mathbb D}`$ by transversality. For $`\xi\in E^s_+`$ consider on $`[X,R]`$

```math
Y(x)=e^{M_+(x-X)}\xi+\int_X^xe^{M_+(x-s)}\Pi_sBY\,ds-\int_x^Re^{M_+(x-s)}\Pi_uBY\,ds+e^{M_+(x-R)}(Q-1)\Big[e^{M_+(R-X)}\xi+\int_X^Re^{M_+(R-s)}\Pi_sBY\,ds\Big].\tag{4}
```

The range of $`Q-1`$ is in $`E^u_+`$. By variation of constants, (4) holds if and only if $`Y`$ solves (3), $`\Pi_sY(X)=\xi`$ and $`\Pi_uY(R)=(Q-1)\Pi_sY(R)`$. The last condition is equivalent to $`Y(R)=Q\Pi_sY(R)`$, and this is equivalent to $`Y(R)\in\mathcal C`$, because $`Q\Pi_u=0`$ and $`Q=1`$ on $`\mathcal C`$. The part of the right side of (4) that is linear in $`Y`$ has norm at most $`C'\int_X^\infty e^{-\eta s}ds`$ in $`C([X,R])`$, with $`C'`$ independent of $`R`$ and $`\sigma`$. Fix $`X`$ so that this is at most $`1/2`$. Then (4) has a unique solution $`Y_R(\cdot,\xi)`$, bounded by $`C|\xi|`$ and analytic in $`\sigma`$ if $`\xi`$ is (it is a uniform limit of analytic iterates). The map $`\xi\mapsto Y_R`$ is injective and onto the solutions with $`Y(R)\in\mathcal C`$.

For $`R=\infty`$ drop the last term. The same argument gives the bounded solutions $`Y_\infty(\cdot,\xi)`$. The contraction also works in the norm $`\sup_xe^{\delta(x-X)}|Y(x)|`$, after enlarging $`X`$, so $`|Y_\infty(x)|\le Ce^{-\delta(x-X)}|\xi|`$. On $`[X,R]`$ the function $`Y_\infty`$ satisfies (4) up to the error

```math
-\int_R^\infty e^{M_+(x-s)}\Pi_uBY_\infty\,ds-e^{M_+(x-R)}(Q-1)\Pi_sY_\infty(R),
```

which is at most $`Ce^{-\delta(R-X)}|\xi|`$. As the linear part has norm at most $`1/2`$, $`|Y_R-Y_\infty|\le2Ce^{-\delta(R-X)}|\xi|`$ on $`[X,R]`$. Take $`\xi_j(\sigma)=\Pi_s(\sigma)\xi_j^0`$ with $`\xi^0_1,\xi^0_2`$ a basis of $`E^s_+`$ at the centre of the disk. (Shrink the disk if needed, which is enough for the use below.) Finally transport from $`X`$ to $`0`$ by the flow of (3), which is analytic in $`\sigma`$ and independent of $`R`$. The mirror statement follows by $`x\to-x`$. $`\square`$

For $`\sigma`$ near a given point of $`\Omega`$ let $`Y_1^\pm,Y_2^\pm`$ be these bases at $`\pm\infty`$ and

```math
E(\sigma)=\det\big(Y_1^-,Y_2^-,Y_1^+,Y_2^+\big)(0),\qquad E_R(\sigma)=\det\big(Y_{1,R}^-,Y_{2,R}^-,Y_{1,R}^+,Y_{2,R}^+\big)(0).
```

A change of basis multiplies $`E`$ by an analytic function without zeros.

**Lemma 7.** Let $`\sigma\in\Omega`$. If $`E(\sigma)=0`$, then $`\sigma`$ is an eigenvalue of $`L`$. If $`E(\sigma)\neq0`$, then $`\sigma-L:H^4\to L^2`$ is bijective with bounded inverse.

*Proof.* If $`E(\sigma)=0`$, there is a solution $`Y\ne0`$ of (3) that decays exponentially at both ends. Then $`u\in H^4`$, $`u\not\equiv0`$ (otherwise $`m=Au=0`$) and $`Lu=\sigma u`$. Conversely, let $`Lu=\sigma u`$ with $`0\neq u\in H^4`$. Then $`m=Au\in H^2`$, $`Y=(m,m',u,u')`$ is a bounded non-zero solution, it lies in the span of $`Y^+_j`$ and in the span of $`Y^-_j`$, and $`E(\sigma)=0`$. So $`\sigma-L`$ is injective if $`E(\sigma)\ne0`$.
Let $`E(\sigma)\ne0`$ and $`h\in L^2`$. The equation $`\sigma u-Lu=h`$ is $`m=Au`$, $`m''=\sigma u-h`$, that is $`Y'=MY+F`$ with $`F=(0,-h,0,0)^T`$. On $`[X,\infty)`$ the equation $`Y=\int_X^xe^{M_+(x-s)}\Pi_s(BY+F)ds-\int_x^\infty e^{M_+(x-s)}\Pi_u(BY+F)ds`$ is solved in $`L^2\cap L^\infty`$ by contraction, as in Lemma 6 with $`X`$ enlarged. (Convolution with an exponentially decaying kernel maps $`L^2`$ to $`L^2\cap L^\infty`$.) Continuing the solution to $`[0,X]`$ gives a solution $`Y^+_p\in L^2(0,\infty)`$. In the same way one finds $`Y_p^-\in L^2(-\infty,0)`$. As $`E(\sigma)\ne0`$, $`Y_p^+(0)-Y_p^-(0)=d^--d^+`$ with $`d^\pm`$ in the span of $`Y^\pm_j(0)`$. Adding to $`Y_p^\pm`$ the homogeneous solutions with value $`d^\pm`$ at $`0`$ gives a continuous solution $`Y\in L^2(\mathbb R)`$. From (3) with $`h`$ we get $`u,u',u''\in L^2`$ and $`m,m',m''\in L^2`$, and $`Ku''=f''(\phi_0)u+2\nu gu'-m`$ gives $`u\in H^4`$. So $`\sigma-L`$ is onto. It is bounded from $`H^4`$ to $`L^2`$, so the inverse is bounded by the open mapping theorem. $`\square`$

**Lemma 8 (large $`\sigma`$).** There are $`r_1,C`$ such that every $`\sigma`$ with $`|\sigma|\ge r_1`$, $`|\arg\sigma|\le3\pi/4`$ is in the resolvent set of $`L`$, with $`\|(\sigma-L)^{-1}\|_{L^2\to L^2}\le C/|\sigma|`$ and $`\|(\sigma-L)^{-1}\|_{L^2\to H^4}\le C`$. In particular $`L`$ is closed and generates an analytic semigroup $`e^{tL}`$.

*Proof.* Let $`L_0=-K\partial_x^4`$. For these $`\sigma`$ and $`q\in\mathbb R`$, $`|\sigma+Kq^4|\ge\sin(\pi/4)\max(|\sigma|,Kq^4)`$. By Fourier transform $`\|\partial_x^j(\sigma-L_0)^{-1}\|\le C|\sigma|^{-1+j/4}`$ for $`0\le j\le4`$. The difference $`(L-L_0)u=\partial_x^2(f''(\phi_0)u+2\nu gu')`$ contains derivatives of order at most three with bounded coefficients. So $`\|(L-L_0)(\sigma-L_0)^{-1}\|\le C|\sigma|^{-1/4}\le1/2`$ for $`|\sigma|\ge r_1`$, and $`(\sigma-L)^{-1}=(\sigma-L_0)^{-1}\big(1-(L-L_0)(\sigma-L_0)^{-1}\big)^{-1}`$. The bounds follow. The last statement is the standard generation theorem for densely defined sectorial operators. $`\square`$

## 5. Proof of Theorem 2

**No eigenvalue in $`\Omega`$.** Suppose $`\sigma_0\in\Omega`$ is an eigenvalue. Then $`E(\sigma_0)=0`$. The function $`E`$ does not vanish identically near $`\sigma_0`$. Indeed the set of points of $`\Omega`$ near which $`E`$ vanishes identically is open and closed in the connected set $`\Omega`$, and by Lemmas 7 and 8 it does not contain large positive $`\sigma`$. So there is a closed disk $`\bar{\mathbb D}\subset\Omega`$ around $`\sigma_0`$, small enough for Lemma 6, with $`E\ne0`$ on its boundary. By Lemma 6 $`E_R\to E`$ uniformly on $`\bar{\mathbb D}`$. By Hurwitz's theorem $`E_R`$ has a zero $`\sigma_1\in\mathbb D`$ for some large $`R`$. Then (3) with $`\sigma=\sigma_1`$ has a solution $`Y\not\equiv0`$ on $`[-R,R]`$ with $`Y(\pm R)\in\mathcal C`$. Its component $`m`$ is smooth, $`m=m'=0`$ at $`\pm R`$, $`m''=\sigma_1u`$ and $`m=Au`$. If $`m\equiv0`$, then $`u=m''/\sigma_1\equiv0`$ and $`Y\equiv0`$, so $`m\not\equiv0`$. By Lemma 4 $`Pm=-\sigma_1m`$, with positive smooth coefficients on $`[-R,R]`$. By Lemma 5 $`-\sigma_1\gt 0`$. This contradicts $`\sigma_1\in\Omega`$.

So $`E\neq0`$ in $`\Omega`$, and by Lemma 7 $`\Omega`$ is in the resolvent set.

**$`(-\infty,0]`$ is in the spectrum.** Let $`q\in\mathbb R`$, $`\chi\in C_c^\infty(\mathbb R)`$, $`\chi\not\equiv0`$, and $`u_n(x)=n^{-1/2}\chi((x-n^2)/n)e^{iqx}`$. Then $`\|u_n\|_{L^2}=\|\chi\|_{L^2}`$. On the support of $`u_n`$ the coefficients of $`L`$ tend to their limits exponentially, and each derivative of $`\chi((x-n^2)/n)`$ gives a factor $`1/n`$. So $`\|(L+q^2(D_++Kq^2))u_n\|_{L^2}\to0`$, and $`-q^2(D_++Kq^2)`$ is in the spectrum. These values fill $`(-\infty,0]`$. $`\square`$

## 6. Two auxiliary facts for the edge $`\sigma=0`$

**The operator $`A`$.** $`w`$ is smooth, positive and bounded above and below. Since $`w'=-(2\nu g/K)w`$, $`Au=-\frac Kw(wu')'+f''(\phi_0)u`$. So $`A`$ with domain $`H^2`$ is self-adjoint in $`L^2(w\,dx)`$. By (1), $`\int wuAu\,dx=K\int wg^2|(u/g)'|^2dx\ge0`$ for real $`u\in C_c^\infty`$, hence $`A\ge0`$. The essential spectrum is $`[\min D_\pm,\infty)`$. The kernel is spanned by $`g`$, because $`w(ug'-u'g)`$ is constant for two solutions of $`Au=0`$ and zero for $`u\in H^2`$. So $`0`$ is a simple isolated eigenvalue. Let $`\Pi`$ be the projection onto $`g`$, orthogonal in $`L^2(w\,dx)`$, and let $`B`$ be the reduced inverse, $`AB=1-\Pi`$, $`Bg=0`$, $`BAv=v-\Pi v`$.

**Lemma 9.** $`B`$ has an integral kernel with $`|B(x,y)|\le Ce^{-\eta_1|x-y|}`$ for some $`\eta_1\gt 0`$. So $`B`$ is bounded from $`L^1`$ to $`L^p`$ for $`1\le p\le\infty`$ and from $`L^p`$ to $`L^p`$.

*Proof.* Choose $`\delta_0\lt \frac12\min D_\pm`$ so small that $`A`$ has no spectrum in $`0\lt |z|\le\delta_0`$. Then $`B=\frac1{2\pi i}\oint_{|z|=\delta_0}z^{-1}(A-z)^{-1}dz`$. For $`|z|=\delta_0`$ let $`\psi_\pm`$ be the solutions of $`A\psi=z\psi`$ with $`\psi_\pm\sim e^{\mp\gamma_\pm x}`$ at $`\pm\infty`$, $`\gamma_\pm=\sqrt{(D_\pm-z)/K}`$. They exist, since the coefficients converge exponentially, and depend continuously on $`z`$. Also $`|\psi_+(y)|\le Ce^{-\mathrm{Re}\gamma_+y}`$ for $`y\ge0`$ and $`|\psi_+(y)|\le Ce^{\mathrm{Re}\gamma_-|y|}`$ for $`y\le0`$, with the mirror bounds for $`\psi_-`$. The kernel of $`(A-z)^{-1}`$ is $`\psi_-(x)\psi_+(y)/(K\omega(y))`$ for $`x\lt y`$ and $`\psi_+(x)\psi_-(y)/(K\omega(y))`$ for $`x\gt y`$, where $`\omega=\psi_-'\psi_+-\psi_-\psi_+'`$ and $`w\omega`$ is a non-zero constant. For $`x\lt y`$ the three cases $`x\lt y\le0`$, $`x\le0\le y`$, $`0\le x\lt y`$ each give the bound $`Ce^{-\eta_1|x-y|}`$ with $`\eta_1=\min\mathrm{Re}\gamma_\pm\gt 0`$. The case $`x\gt y`$ is the same. All bounds are uniform on the compact circle. $`\square`$

**The slow Green function.** Let $`\beta_0(x)=1/D_-`$ for $`x\lt 0`$ and $`1/D_+`$ for $`x\gt 0`$, and $`\gamma_\pm=D_\pm^{-1/2}`$ from now on. For $`\kappa\ne0`$, $`|\arg\kappa|\le3\pi/8`$, let $`G_\kappa(x,y)`$ be the kernel of $`(\partial_x^2-\kappa^2\beta_0)^{-1}`$ on $`L^2`$. For $`y\gt 0`$

```math
G_\kappa=-\frac1{2\kappa\gamma_+}\Big(e^{-\kappa\gamma_+|x-y|}+\frac{\gamma_+-\gamma_-}{\gamma_++\gamma_-}e^{-\kappa\gamma_+(x+y)}\Big)\ (x\gt 0),\qquad G_\kappa=-\frac{e^{\kappa\gamma_-x-\kappa\gamma_+y}}{\kappa(\gamma_++\gamma_-)}\ (x\lt 0).
```

One checks directly that $`G_\kappa`$ and $`\partial_xG_\kappa`$ are continuous at $`x=0`$ and that the jump of $`\partial_xG_\kappa`$ at $`x=y`$ is $`1`$. For $`y\lt 0`$ exchange the roles of the two sides. $`G_\kappa`$ is continuous in $`y`$ at $`y=0`$. With $`s=|\kappa|`$ and $`\mathrm{Re}\,\kappa\ge c\,s`$,

```math
|G_\kappa(x,y)|\le Cs^{-1}e^{-cs|x-y|},\qquad|\partial_xG_\kappa|+|\partial_yG_\kappa|\le Ce^{-cs|x-y|}.\tag{5}
```

So, writing $`G_\kappa F=\int G_\kappa(\cdot,y)F(y)dy`$,

```math
\|G_\kappa F\|_\infty\le C\min(s^{-1}\|F\|_1,s^{-2}\|F\|_\infty),\quad\|\partial_xG_\kappa F\|_\infty\le C\min(\|F\|_1,s^{-1}\|F\|_\infty),\quad\|G_\kappa F\|_2\le C\min(s^{-3/2}\|F\|_1,s^{-2}\|F\|_2).\tag{6}
```

If $`\int F=0`$, then $`G_\kappa F(x)=\int(G_\kappa(x,y)-G_\kappa(x,0))F(y)dy`$ and (5) gives

```math
\|G_\kappa F\|_\infty\le C\||x|F\|_1,\qquad\|G_\kappa F\|_2\le Cs^{-1/2}\||x|F\|_1.\tag{7}
```

As $`\kappa\to0`$ in the sector, $`\kappa G_\kappa g(x)\to-(\phi_+-\phi_-)/(\gamma_++\gamma_-)`$ for each $`x`$, with a uniform bound. By dominated convergence

```math
\kappa\int wg\,G_\kappa g\,dx\to-c_1,\qquad c_1=\frac{\phi_+-\phi_-}{\gamma_++\gamma_-}\int wg\,dx\gt 0.\tag{8}
```

## 7. The resolvent near $`\sigma=0`$

**Proposition 10.** There are $`s_0\in(0,1]`$ and $`C`$ such that for $`\sigma=\kappa^2`$, $`0\lt |\kappa|\le s_0`$, $`|\arg\kappa|\le3\pi/8`$ and every $`h`$ with $`N(h)\lt \infty`$ and $`\int h=0`$, the function $`u=(\sigma-L)^{-1}h`$ satisfies $`\|u\|_{L^2}+\|u\|_{L^\infty}\le C|\kappa|^{-1}N(h)`$.

*Proof.* The resolvent exists by Theorem 2. Let $`m=Au\in H^2`$. Then $`m''=\kappa^2u-h`$. Put $`s=|\kappa|`$, $`\mathcal M=\|m\|_\infty+\|m'\|_\infty`$, and let $`C`$ denote constants independent of $`\kappa`$ and $`h`$.

*Splitting of $`u`$.* Let $`\beta`$ be smooth with $`\beta=\beta_0`$ for $`|x|\ge1`$. Then

```math
A(\beta m)=m+r_0m+r_1m'-K\beta m'',\quad r_0=f''(\phi_0)\beta-1-K\beta''+2\nu g\beta',\quad r_1=-2K\beta'+2\nu g\beta,
```

and $`r_0,r_1`$ decay exponentially. For $`v=u-\beta m`$ this gives $`Av=-r_0m-r_1m'+K\beta(\kappa^2u-h)`$. Write $`v=\alpha g+(1-\Pi)v`$ and apply $`B`$ to $`Av`$:

```math
u=\beta m+\alpha g+p_1+p_2,\qquad p_1=B(-r_0m-r_1m'-K\beta h),\qquad p_2=\kappa^2KB(\beta u).\tag{9}
```

By Lemma 9

```math
\|p_1\|_1+\|p_1\|_\infty\le C(\mathcal M+\|h\|_1),\qquad\|p_2\|_q\le Cs^2\|u\|_q\quad(q=2,\infty).\tag{10}
```

*All norms used below are finite.* We have $`u\in H^4`$ and $`m\in H^2`$. So $`\|u\|_2,\|u\|_\infty,\|m\|_2,\mathcal M`$ and $`|\alpha|`$ are finite for each fixed $`\kappa`$ and $`h`$. Terms such as $`Cs^2\|u\|_\infty`$, $`Cs\mathcal M`$, $`Cs^2|\alpha|`$ and $`Cs^2\|u\|_2`$ on the right side may therefore be absorbed into the left side once $`s_0`$ is so small that their coefficients are at most half of the coefficient of the same quantity on the left. The constants $`C`$ do not depend on $`\kappa`$ and $`h`$, so $`s_0`$ does not either. This is what "for $`s_0`$ small" means below.

For $`s_0`$ small, (9) and (10) with $`q=\infty`$ give

```math
\|u\|_\infty\le C(\mathcal M+|\alpha|+\|h\|_1),\qquad\|p_2\|_\infty\le Cs^2(\mathcal M+|\alpha|+\|h\|_1).\tag{11}
```

*Equation for $`m`$.* From $`m''=\kappa^2u-h`$ and (9),

```math
m=G_\kappa\big[\kappa^2(\alpha g+p_1+(\beta-\beta_0)m)\big]+G_\kappa[\kappa^2p_2]-G_\kappa h.\tag{12}
```

$`\beta-\beta_0`$ has compact support. Let $`H_0=\|G_\kappa h\|_\infty`$. By (6), (10), (11)

```math
\mathcal M\le Cs|\alpha|+Cs(\mathcal M+\|h\|_1)+Cs(\mathcal M+|\alpha|+\|h\|_1)+H_0+C\|h\|_1.
```

For $`s_0`$ small,

```math
\mathcal M\le C(s|\alpha|+\|h\|_1+H_0).\tag{13}
```

*Equation for $`\alpha`$.* Since $`A`$ is symmetric in $`L^2(w\,dx)`$ and $`Ag=0`$, $`\int wgm\,dx=\int wgAu\,dx=0`$. Insert (12). By (6), (10), (11), (13), and with the more precise bound $`\|G_\kappa\kappa^2p_2\|_\infty\le C\|p_2\|_\infty\le Cs^2(\mathcal M+|\alpha|+\|h\|_1)`$,

```math
\Big|\kappa^2\alpha\int wg\,G_\kappa g\,dx\Big|\le Cs(\mathcal M+\|h\|_1)+Cs^2|\alpha|+CH_0\le Cs^2|\alpha|+Cs\|h\|_1+CH_0.
```

By (8) the left side is at least $`\frac12c_1s|\alpha|`$ for $`s_0`$ small. For $`s_0`$ small again,

```math
|\alpha|\le C(s^{-1}H_0+\|h\|_1).\tag{14}
```

*Conclusion.* As $`\int h=0`$, (7) gives $`H_0\le CN(h)`$. So $`|\alpha|\le Cs^{-1}N(h)`$, $`\mathcal M\le CN(h)`$ and $`\|u\|_\infty\le Cs^{-1}N(h)`$ by (11). For the $`L^2`$ norm use (12), (6), (7) and (10) with $`q=2`$:

```math
\|m\|_2\le Cs^{1/2}(|\alpha|+\mathcal M+\|h\|_1)+Cs^2\|u\|_2+Cs^{-1/2}N(h)\le Cs^{-1/2}N(h)+Cs^2\|u\|_2.
```

With (9), $`\|u\|_2\le C(\|m\|_2+|\alpha|+\mathcal M+\|h\|_1)+Cs^2\|u\|_2`$, so $`\|u\|_2\le Cs^{-1}N(h)`$ for $`s_0`$ small. $`\square`$

## 8. Proof of Theorem 3

$`g\in H^4`$ and $`Lg=\partial_x^2Ag=0`$, so $`e^{tL}g=g`$. The function $`h=u_0-cg`$ has $`\int h=0`$ and $`N(h)\le CN(u_0)`$. So it is enough to show $`\|e^{tL}h\|_{L^p}\le Ct^{-1/2}N(h)`$ for $`t\ge1`$ and $`p=2,\infty`$. The case $`2\lt p\lt \infty`$ follows by interpolation.

Let $`\Gamma_t`$ consist of the arc $`|\sigma|=s_0^2/t`$, $`|\arg\sigma|\le3\pi/4`$ and the two rays $`\arg\sigma=\pm3\pi/4`$, $`|\sigma|\ge s_0^2/t`$. By Theorem 2 and Lemma 8, $`e^{tL}h=\frac1{2\pi i}\int_{\Gamma_t}e^{t\sigma}(\sigma-L)^{-1}h\,d\sigma`$. On $`\Gamma_t`$ with $`|\sigma|\le s_0^2`$ Proposition 10 gives $`\|(\sigma-L)^{-1}h\|_{L^2\cap L^\infty}\le C|\sigma|^{-1/2}N(h)`$. For $`|\sigma|\ge s_0^2`$ and $`|\arg\sigma|\le3\pi/4`$ the norm of $`(\sigma-L)^{-1}`$ from $`L^2`$ to $`H^1\subset L^2\cap L^\infty`$ is bounded, by Lemma 8 for $`|\sigma|\ge r_1`$ and by continuity on the compact rest. Therefore

```math
\|e^{tL}h\|_{L^2\cap L^\infty}\le CN(h)\Big[\frac1t\cdot t^{1/2}+\int_0^{s_0^2}e^{-tr/\sqrt2}r^{-1/2}dr+\int_{s_0^2}^\infty e^{-tr/\sqrt2}dr\Big]\le Ct^{-1/2}N(h).
```

For $`0\le t\le1`$ use that $`e^{tL}`$ is a strongly continuous semigroup on $`L^2`$. $`\square`$

## 9. Remarks

1. **Where $`f`$ and $`\nu`$ enter.** Sections 2 to 8 use only $`K\gt 0`$, a smooth $`f`$, and a strictly monotone profile with $`f''(\phi_\pm)\gt 0`$ that converges exponentially. So Theorems 2 and 3 hold for every smooth $`f`$ and every $`\nu`$ for which such a profile exists. The quartic form of $`f`$ is used only in Section 1.
2. **The edge.** $`\sigma=0`$ is in the spectrum. The bounded mode there is $`\phi_0'`$, the infinitesimal translation. Its integral $`\phi_+-\phi_-`$ is not zero, so it is not an admissible perturbation. Theorem 3 shows that data with integral $`M`$ relax to the profile shifted by $`-M/(\phi_+-\phi_-)`$, to linear order.
3. **Why an energy argument was not used.** For $`\nu\neq0`$ the symmetric part of $`A`$ in $`L^2(dx)`$ can have a negative eigenvalue (about $`-0.54`$ at $`K=-a=b=1`$, $`\nu=2`$, computed numerically), so the usual $`H^{-1}`$ estimate of Model B does not extend directly.
4. **Not covered.** Perturbations that depend on the coordinates along the interface, nonlinear stability, noise, and data that are not localized (Theorem 3 needs $`(1+|x|)u_0\in L^1`$).
