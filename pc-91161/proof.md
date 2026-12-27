# Embedded cosmic string loops with arbitrarily small gravitational power

## 0. Statement

Notation. $`e(\theta)=(\cos\theta,\sin\theta)`$. $`\|x\|`$ is the distance from $`x`$ to the nearest integer. $`B_r`$ is a ball of radius $`r`$ about 0. $`C`$ and $`c\gt 0`$ are constants that do not depend on $`K,N,M`$ or on any point of a curve. They can change from line to line. All curves are $`C^\infty`$.

An *admissible loop* is a pair $`A,B:\mathbb R/\mathbb Z\to\mathbb R^3`$ as in the problem: closed, $`|A'|=|B'|=1`$, and $`X(t,\sigma)=\frac12(A(t+\sigma)+B(t-\sigma))`$ injective in $`\sigma`$ modulo one for every $`t`$. $`\Gamma`$ is the power of the problem.

**Theorem.** There are $`K_0`$ and $`C^\infty`$ admissible loops $`(A_K,B_K)`$, $`K\ge K_0`$, such that for every $`P\gt 0`$

```math
\Gamma(A_K,B_K)\le C_P\,K^{-P}.
```

The tangent images $`A_K'(\mathbb R)`$ and $`B_K'(\mathbb R)`$ keep a positive distance that does not depend on $`K`$, so the loops have no kinks and no cusps. The diameter of $`A_K`$ is at most $`C/K`$, and both diameters are at least $`cK^{-4}`$.

**Corollary.** There is no $`c\gt 0`$ with $`\Gamma\ge c`$ for every admissible loop. For every $`Q\gt 0`$ and $`c\gt 0`$ the bound $`\Gamma\ge c\,\min(\operatorname{diam}A,\operatorname{diam}B)^Q`$ also fails for some admissible loop.

*Proof of the corollary.* The first part is the theorem with $`P=1`$. For the second part take $`P=4Q+1`$. Then $`\Gamma\le C_PK^{-4Q-1}`$, while $`c\min(\operatorname{diam})^Q\ge c'K^{-4Q}`$. The first is smaller for large $`K`$. $`\square`$

**Chord criterion.** $`X(t,\cdot)`$ is injective modulo one for every $`t`$ if and only if

```math
A(u+h)-A(u)\ne B(v+h)-B(v)\qquad\text{for all }u,v\in\mathbb R,\ 0\lt h\lt 1. \tag{1}
```

*Proof.* Let $`\sigma_1-\sigma_2=h\in(0,1)`$ and put $`u=t+\sigma_2`$, $`v=t-\sigma_1`$. Then $`2X(t,\sigma_1)-2X(t,\sigma_2)=[A(u+h)-A(u)]-[B(v+h)-B(v)]`$. Every $`(u,v,h)`$ arises in this way, from $`t=(u+v+h)/2`$ and $`\sigma_2=u-t`$. $`\square`$

Replacing $`h`$ by $`1-h`$ changes the sign of both chords (with base points $`u+h`$ and $`v+h`$). So it is enough to prove (1) for $`0\lt h\le\frac12`$.

**Idea.** $`B`$ is a small closed curve repeated many times. $`A`$ is a small closed curve repeated slightly more often, plus a slow drift of size $`1/K`$. The frequency ratio is $`1-\frac1{2K}`$. The drift separates the strands that would otherwise meet. In light-cone coordinates along the drift, injectivity becomes a statement on planar curves, and it holds when the velocity of one curve runs around the convex hull of the velocities of the other. The two frequencies share no low harmonic, and the tangent images are disjoint, so the power is small.

## 1. The explicit curves $`\beta`$ and $`D`$

Let $`\beta`$ be the arclength parametrization, scaled to length one, of $`\theta\mapsto(-\cos\theta,0,\frac1{32}\sin2\theta)`$, $`\theta\in\mathbb R/2\pi`$. Let $`D`$ be the arclength parametrization, scaled to length one, of $`\theta\mapsto(\frac14\sin\theta,-\cos\theta,\frac14\sin2\theta)`$. Translate both to mean zero. The derivatives are $`(\sin\theta,0,\frac1{16}\cos2\theta)`$ and $`(\frac14\cos\theta,\sin\theta,\frac12\cos2\theta)`$. They never vanish, because $`\sin\theta=0`$ gives $`\cos2\theta=1`$. So $`\beta`$ and $`D`$ are smooth, closed, of period one and unit speed. Put $`d=D'`$, a smooth closed curve on $`S^2`$ with $`\int_0^1d=0`$.

(a) *Tangent image of $`\beta`$.* Let $`\Lambda=\{(\sin\chi,0,\cos\chi):|\chi|\le\chi_m\}`$ with $`\chi_m=\frac\pi2+\arctan\frac1{16}`$. Then $`\beta'\in\Lambda`$. Indeed if the third component is negative then $`\sin^2\theta\gt \frac12`$. With $`s=|\sin\theta|`$ the ratio $`|\cos2\theta|/(16s)=(2s-1/s)/16`$ increases in $`s`$, so it is at most $`\frac1{16}`$. The arc $`\Lambda`$ is part of the great circle $`\Sigma=\{y=0\}`$, it contains $`e_3`$, and it does not contain $`-e_3`$.

(b) *$`-d(u)\notin\Lambda`$ for every $`u`$.* A point of $`\Lambda`$ has $`y=0`$. If $`d_y=0`$ then $`\sin\theta=0`$ and $`d`$ is parallel to $`(\pm\frac14,0,\frac12)`$. So $`-d`$ makes the angle $`\pi-\arctan\frac12`$ with $`e_3`$. This is larger than $`\chi_m`$, because $`\arctan\frac12+\arctan\frac1{16}\lt \frac\pi2`$ (the product of the tangents is less than 1). In particular $`d\ne-e_3`$ for all $`u`$ (as $`e_3\in\Lambda`$), and $`d\neq e_3`$.

(c) *$`D`$ is embedded.* The first two coordinates of the curve determine $`\sin\theta`$ and $`\cos\theta`$. A $`C^1`$ embedded closed curve of unit speed satisfies, by compactness,

```math
|D(u+h)-D(u)|\ge c_D\min(h,1-h),\qquad 0\le h\le1,\quad c_D\gt 0. \tag{2}
```

(d) *Frames.* On $`S^2\setminus\{-e_3\}`$ the coordinate directions of the stereographic projection from $`-e_3`$ give a smooth orthonormal frame of the tangent planes. Composing with $`d`$ gives smooth, one-periodic $`f_1(u),f_2(u)`$ that form an orthonormal basis of $`d(u)^\perp`$. We use them to identify $`d(u)^\perp`$ with $`\mathbb R^2`$.

**Stereographic projection.** For $`v\in S^2`$, $`v\ne-d`$, let

```math
P_d(v)=\frac{v_\perp}{1+v\cdot d}\in d^\perp,\qquad P_d^{-1}(x)=\frac{2x+(1-|x|^2)d}{1+|x|^2},
```

where $`v_\perp=v-(v\cdot d)d`$. Then

```math
|P_d(v)|^2=\frac{1-v\cdot d}{1+v\cdot d}. \tag{3}
```

For each $`u`$ let $`R_u=\operatorname{conv}P_{d(u)}(\Lambda)\subset\mathbb R^2`$. By (b) this is a compact convex set that depends continuously on $`u`$.

## 2. The outer curve

**Lemma 1.** (i) $`0\in R_u`$. More precisely, with the probability measure $`d\nu=(1+\beta'(y)\cdot d)\,dy`$ on $`[0,1]`$ and $`x(y)=P_{d}(\beta'(y))`$, we have $`\int x\,d\nu=0`$ and $`\int|x|^2d\nu=1`$.
(ii) For a unit vector $`e`$ let $`\rho_R(e)=\max\{r\ge0:re\in R\}`$. For every $`u`$ there is $`e`$ with $`\rho_{R_u}(e)\,\rho_{R_u}(-e)\lt 1`$.

*Proof.* (i) $`\int\beta'=0`$ gives $`\int d\nu=1`$ and $`\int x\,d\nu=\int\beta'_\perp dy=0`$. By (3), $`\int|x|^2d\nu=\int(1-\beta'\cdot d)dy=1`$. The mean of points of $`R_u`$ lies in $`R_u`$.

(ii) *Case $`d_y(u)=0`$.* Then $`d\in\Sigma`$ and $`P_d(\Lambda)`$ lies on the line $`\Sigma`$-plane $`\cap\,d^\perp`$. So $`R_u`$ is contained in a line through 0. For $`e`$ orthogonal to this line both numbers are 0.

*Case $`d_y(u)\ne0`$.* Then $`\pm d\notin\Sigma`$ and $`P_d(\Sigma)`$ is a circle. Let $`\Delta`$ be its closed disc. Let $`w=e_3-(e_3\cdot d)d\neq0`$ and $`a=e_3\cdot d`$, so $`|w|^2=1-a^2`$. The circle contains $`p=P_d(e_3)=w/(1+a)`$ and $`p'=P_d(-e_3)=-w/(1-a)`$. These points are on opposite sides of 0, so 0 is in the interior of $`\Delta`$, and $`|p||p'|=1`$. Take $`e=p/|p|`$. Since $`R_u\subset\Delta`$ and the ray along $`e`$ leaves $`\Delta`$ at $`p`$, $`\rho_{R_u}(e)\le|p|`$. The opposite ray leaves $`\Delta`$ at $`p'`$. Now $`p'`$ is an extreme point of $`\Delta`$. If $`p'\in R_u=\operatorname{conv}P_d(\Lambda)`$ then $`p'\in P_d(\Lambda)`$, hence $`-e_3\in\Lambda`$, which is false. As $`R_u`$ is compact, $`\rho_{R_u}(-e)\lt |p'|`$. The product is less than 1. $`\square`$

**Smooth outer bodies.** Let $`h_u(\theta)=\max_{x\in R_u}x\cdot e(\theta)`$, the support function of $`R_u`$. It is continuous on $`(\mathbb R/\mathbb Z)\times(\mathbb R/2\pi)`$, and $`h_u\ge0`$ by Lemma 1(i). For $`\delta\gt 0`$ let $`H=2\delta+h*\varphi`$, where $`\varphi\ge0`$ is a smooth mollifier in $`(u,\theta)`$ of total mass one, with support so small that $`|h*\varphi-h|\le\delta`$. For fixed $`u`$ the function $`h*\varphi`$ is an average of support functions of rotated convex sets, so it is a support function. It is smooth in $`(u,\theta)`$. Hence $`H`$ is smooth, $`H+\partial_\theta^2H\ge2\delta`$, and $`H`$ is the support function of a convex body $`\tilde R_u`$ with

```math
R_u+B_\delta\subset\tilde R_u\subset R_u+B_{3\delta}. \tag{4}
```

Its boundary is the curve $`x_u(\theta)=He(\theta)+\partial_\theta H\,e'(\theta)`$, with $`\partial_\theta x_u=(H+\partial^2_\theta H)e'(\theta)`$. Since $`x_u\cdot e=H\geq\delta\gt 0`$ and $`x_u\times\partial_\theta x_u=H(H+\partial_\theta^2H)\gt 0`$, the argument of $`x_u(\theta)`$ is strictly increasing in $`\theta`$ and increases by exactly $`2\pi`$ in one turn.

**Lemma 2.** If $`\delta`$ is small enough then for every $`u`$ there is $`e`$ with $`\rho_{\tilde R_u}(e)\rho_{\tilde R_u}(-e)\lt 1`$. We fix such a $`\delta`$.

*Proof.* Otherwise there are $`\delta_j\to0`$ and $`u_j\to u`$ such that the product is at least 1 for every $`e`$. Take the $`e`$ of Lemma 1(ii) for $`u`$. By (4) and continuity of $`u\mapsto R_u`$, limit points of $`\rho_{\tilde R_{u_j}}(\pm e)(\pm e)`$ lie in $`R_u`$. So the limsup of the product is at most $`\rho_{R_u}(e)\rho_{R_u}(-e)\lt 1`$, a contradiction. $`\square`$

**Lemma 3.** Let $`c_u(\theta)=P_{d(u)}^{-1}(x_u(\theta))\in S^2`$. Then 0 is an interior point of $`\operatorname{conv}c_u(\mathbb R/2\pi)`$ for every $`u`$.

*Proof.* Otherwise there is a unit vector $`v=v_\perp+v_dd`$ with $`v\cdot c_u(\theta)\ge0`$ for all $`\theta`$. Multiply by $`1+|x|^2`$. The function

```math
q(x)=2v_\perp\cdot x+v_d(1-|x|^2)
```

is nonnegative on $`\partial\tilde R_u`$.

*Case $`v_d\gt 0`$.* $`q`$ is strictly concave, so $`q\gt 0`$ in the interior of $`\tilde R_u`$, which contains $`R_u`$ by (4). But Lemma 1(i) gives $`\int q(x(y))d\nu=v_d(1-1)=0`$ with $`x(y)\in R_u`$. Contradiction.

*Case $`v_d\lt 0`$.* Let $`e`$ be as in Lemma 2, $`r_\pm=\rho_{\tilde R_u}(\pm e)`$. Both are positive as 0 is interior. The points $`r_+e`$ and $`-r_-e`$ are on the boundary. With the weights $`r_-/(r_++r_-)`$ and $`r_+/(r_++r_-)`$ their mean is 0 and the mean of $`|x|^2`$ is $`r_+r_-\lt 1`$. So the weighted mean of $`q`$ is $`v_d(1-r_+r_-)\lt 0`$. Contradiction.

*Case $`v_d=0`$.* The linear function $`2v_\perp\cdot x`$ is nonnegative on $`\partial\tilde R_u`$, hence on $`\tilde R_u`$, which contains a ball about 0. So $`v_\perp=0`$. Contradiction. $`\square`$

**The family $`G`$.** By Lemma 3 and compactness there is $`m_0\gt 0`$ such that $`B_{2m_0}\subset\operatorname{conv}c_u`$ for all $`u`$. For $`|m|\lt m_0`$ consider the function $`\lambda\mapsto\log\int_0^{2\pi}e^{\lambda\cdot(c_u(\theta)-m)}d\theta`$ on $`\mathbb R^3`$. Its Hessian is the covariance matrix of $`c_u`$ under the density proportional to $`e^{\lambda\cdot c_u}`$. It is positive definite, because $`c_u`$ is not contained in a plane. The function tends to infinity as $`|\lambda|\to\infty`$. Indeed $`\max_\theta\lambda\cdot(c_u-m)\ge m_0|\lambda|`$, and by the Lipschitz bound on $`c_u`$ the exponent is at least $`\frac12m_0|\lambda|`$ on an interval of fixed length. So there is a unique minimum $`\lambda(u,m)`$. It is smooth in $`(u,m)`$ by the implicit function theorem. The density $`\rho_{u,m}\propto e^{\lambda(u,m)\cdot c_u}`$ is positive and smooth, has mass one and satisfies $`\int\rho_{u,m}c_u\,d\theta=m`$. Let $`p=\int_0^\theta\rho_{u,m}`$ and let $`G(u,m,p)=c_u(\theta)`$ at this value of $`p`$. Then $`G`$ is smooth on $`(\mathbb R/\mathbb Z)\times B_{m_0}\times(\mathbb R/\mathbb Z)`$ and

```math
|G|=1,\qquad\int_0^1G(u,m,p)\,dp=m,\qquad G(u,m,p)\in c_u(\mathbb R/2\pi). \tag{5}
```

Let $`\alpha_u`$ be the mean-zero primitive in $`p`$ of $`G(u,0,\cdot)`$. It is a smooth closed curve of period one and unit speed.

**Disjoint tangent images.** $`\mathcal C=\bigcup_uc_u(\mathbb R/2\pi)`$ is compact. It does not meet $`\Lambda`$, since $`x_u(\theta)\in\partial\tilde R_u`$ and $`P_{d(u)}(\Lambda)\subset R_u`$. Let $`2\varrho\gt 0`$ be the distance of $`\mathcal C`$ and $`\Lambda`$.

## 3. The limiting local problem

For an integer $`n\ge1`$ let $`\hat b(y)=\frac1n\beta(ny)`$. It has unit speed and period $`1/n`$. For $`\kappa\in[0,1]`$ put

```math
F_\kappa=\alpha_u(p+x)-\alpha_u(p)-\hat b(p'+x-\sigma)+\hat b(p')+\kappa\sigma d(u).
```

It has period one in $`x`$, in $`p`$ and in $`p'`$.

**Lemma 4.** There is $`n`$ such that for all $`u,p,p',x,\sigma\in\mathbb R`$: $`F_1=0`$ if and only if $`\sigma=0`$ and $`x\in\mathbb Z`$. We fix such an $`n`$.

*Proof.* The "if" part is clear. Fix $`u`$ and drop it.

*Light-cone coordinates.* Let $`z(p)=p+\alpha(p)\cdot d`$ and $`w(y)=y+\hat b(y)\cdot d`$. Then $`z'=1+\alpha'\cdot d\gt 0`$, as $`\alpha'\in P_d^{-1}(\mathbb R^2)`$, and $`w'=1+\hat b'\cdot d\gt 0`$ by 1(b). Also $`z(p+1)=z(p)+1`$ and $`w(y+\frac1n)=w(y)+\frac1n`$. Define planar curves by $`a(z(p))=\alpha_\perp(p)`$ and $`b(w(y))=\hat b_\perp(y)`$. Then $`a`$ has period 1, $`b`$ has period $`\frac1n`$, and

```math
a'(z)=\frac{\alpha'_\perp}{1+\alpha'\cdot d}=P_d(\alpha')\in\partial\tilde R_u,\qquad b'(w)=P_d(\hat b')\in R_u .
```

As $`p`$ runs once around, $`a'`$ runs once around $`\partial\tilde R_u`$ with strictly increasing argument.

*Reduction.* Let $`F_1=0`$. The component along $`d`$ says

```math
x+[\alpha(p+x)-\alpha(p)]\cdot d=(x-\sigma)+[\hat b(p'+x-\sigma)-\hat b(p')]\cdot d .
```

So $`t:=z(p+x)-z(p)=w(p'+x-\sigma)-w(p')`$. The component orthogonal to $`d`$ says $`a(z+t)-a(z)=b(w+t)-b(w)`$ with $`z=z(p)`$ and $`w=w(p')`$. We show below that this forces $`t\in\mathbb Z`$. Then $`z(p+x)=z(p)+t=z(p+t)`$ gives $`x=t`$, and in the same way $`x-\sigma=t`$. Hence $`x\in\mathbb Z`$ and $`\sigma=0`$.

*Planar statement.* For $`n`$ large, uniformly in $`u`$, $`a(z+t)-a(z)\ne b(w+t)-b(w)`$ for all $`z,w`$ and $`t\notin\mathbb Z`$. By periodicity let $`0\lt t\lt 1`$. Replacing $`t`$ by $`1-t`$ changes both signs, so let $`0\lt t\le\frac12`$.

First, $`a`$ is injective modulo one. Suppose $`a(z_1)=a(z_2)`$ with $`z_1\lt z_2\lt z_1+1`$. The integrals of $`a'`$ over $`[z_1,z_2]`$ and $`[z_2,z_1+1]`$ vanish. On one of the two intervals the argument of $`a'`$ increases by at most $`\pi`$. Let $`e`$ be the direction in the middle of this range of arguments. Then $`a'\cdot e\gt 0`$ in the interior of the interval, so the integral is not 0. Contradiction.

Let $`\ell`$ be a Lipschitz constant of $`a'`$, uniform in $`u`$, and $`\tau=\min(\frac12,\delta/(2\ell))`$.

*Case $`t\le\tau`$.* The vector $`[b(w+t)-b(w)]/t`$ is an average of values of $`b'`$, so it is in $`R_u`$. The vector $`[a(z+t)-a(z)]/t`$ is within $`\delta/2`$ of $`a'(z)\in\partial\tilde R_u`$. By (4), $`a'(z)`$ has distance at least $`\delta`$ from $`R_u`$. So the two vectors differ.

*Case $`\tau\le t\le\frac12`$.* By injectivity and compactness in $`(u,z,t)`$, $`|a(z+t)-a(z)|\ge c_a\gt 0`$. Since $`b`$ has period $`\frac1n`$, $`|b(w+t)-b(w)|\le\frac1n\sup|b'|`$, and $`\sup|b'|`$ is bounded uniformly in $`u`$ and $`n`$, as $`b'\in R_u`$. For $`n\gt \sup|b'|/c_a`$ the two chords differ. $`\square`$

**Lemma 5.** For every $`S\gt 0`$ there is $`c_1\in(0,1)`$ such that for all $`u,p,p'`$, all $`|x|\le\frac12`$, $`0\le\sigma\le S`$ and all $`\kappa\in[1-\frac{c_1}2,1]`$

```math
|F_\kappa|\ge\tfrac{c_1}2(|x|+\sigma).
```

*Proof.* First let $`\kappa=1`$. By Taylor expansion at $`(x,\sigma)=(0,0)`$,

```math
F_1=x\,(\alpha_u'(p)-\hat b'(p'))+\sigma\,(\hat b'(p')+d(u))+O((|x|+\sigma)^2),
```

uniformly. The unit vectors $`\alpha_u'(p)`$, $`\hat b'(p')`$ and $`-d(u)`$ are pairwise different (disjoint tangent images, $`\alpha'_u\in P_d^{-1}(\mathbb R^2)`$, and 1(b)). A line meets a sphere in at most two points, so these three points are not collinear. Hence the two coefficient vectors are linearly independent. By compactness $`|F_1|\ge c(|x|+\sigma)`$ for $`|x|+\sigma\le r_0`$, with $`c,r_0\gt 0`$. On the compact set $`|x|\le\frac12`$, $`0\le\sigma\le S`$, $`|x|+\sigma\ge r_0`$ the continuous function $`|F_1|`$ has no zero by Lemma 4. So $`|F_1|\ge c_1(|x|+\sigma)`$ on the whole range for some $`c_1\in(0,1)`$. Finally $`|F_\kappa-F_1|=(1-\kappa)\sigma\le\frac{c_1}2\sigma`$. $`\square`$

## 4. The loops

Let $`K\geq 2`$ and

```math
\varepsilon=\frac1{2K},\quad N=2K^4,\quad M=(1-\varepsilon)N=(2K-1)K^3,\quad B(s)=\frac1{nM}\beta(nMs)=\frac1M\hat b(Ms).
```

$`B`$ is closed, smooth, of unit speed. For $`\kappa\in[\frac12,1)`$ (fixed below) and a vector $`e`$ with $`|e|\le\varepsilon/2`$ let

```math
m(s)=\kappa\varepsilon d(s)+e,\qquad A'(s)=G(s,m(s),Ns).
```

For large $`K`$ we have $`|m|\le2\varepsilon\lt m_0`$. The function $`G(s,m(s),p)`$ is smooth on the torus of $`(s,p)`$. Its derivatives are bounded by constants that do not depend on $`K`$, $`e`$, $`\kappa`$.

**Two-scale expansion.** Let $`g_1(s,p)`$ be the mean-zero primitive in $`p`$ of $`G(s,m(s),p)-m(s)`$, and let $`g_{k+1}`$ be the mean-zero primitive in $`p`$ of $`-\partial_sg_k`$. All $`g_k`$ are smooth and periodic in both variables, with bounds as above. Since $`\frac d{ds}g_k(s,Ns)=(\partial_sg_k+N\partial_pg_k)(s,Ns)`$, a telescoping sum gives for every $`J\ge1`$

```math
A'(s)=m(s)+\frac d{ds}\sum_{k=1}^JN^{-k}g_k(s,Ns)-N^{-J}(\partial_sg_J)(s,Ns). \tag{6}
```

**Closure.** Let $`E(e)=\int_0^1A'(s)ds`$. As $`\int d=0`$, (6) gives $`|E(e)-e|\le C_JN^{-J}`$. The map $`e\mapsto e-E(e)`$ is continuous and maps the closed ball of radius $`C_JN^{-J}`$ into itself. By Brouwer's theorem it has a fixed point, so $`E(e)=0`$. We take such an $`e`$ for a fixed $`J\ge2`$ chosen in section 5. Then $`A`$ is a closed smooth curve of unit speed, and

```math
|e|\le C_JN^{-J}\le N^{-1}\quad(K\text{ large}).\tag{7}
```

Integrating (6) and choosing the additive constant of $`A`$ (a translation, which changes neither (1) nor $`\Gamma`$),

```math
A(s)=\kappa\varepsilon D(s)+\sum_{k=1}^JN^{-k}g_k(s,Ns)+r_J(s),\qquad|r_J(s)|\le C_JN^{-J}\quad(0\le s\le1). \tag{8}
```

**Choice of $`S`$ and $`\kappa`$.** From (6) with $`J=1`$ and (7),

```math
N[A(u+h)-A(u)]=N\kappa\varepsilon[D(u+h)-D(u)]+g_1(u+h,N(u+h))-g_1(u,Nu)+\eta,\quad|\eta|\le C_2h. \tag{9}
```

Let $`C_3=\sup|g_1|`$. The constants $`C_2,C_3`$ do not depend on $`\kappa`$ or $`n`$. Put $`S=1+4(2C_3+C_2+2)/c_D`$. Let $`c_1`$ be the constant of Lemma 5 for this $`S`$ and let $`\kappa=\max(\frac12,1-\frac{c_1}2)\lt 1`$.

**Theorem A.** For $`K`$ large the loop $`(A,B)`$ is admissible.

*Proof.* We prove (1) for $`0\lt h\le\frac12`$. Put $`H=Nh`$ and $`\sigma=\varepsilon H`$. Note $`Mh=H-\sigma`$.

*Case $`\sigma\gt S`$.* By (9) and (2), $`N|A(u+h)-A(u)|\ge\kappa c_D\varepsilon Nh-2C_3-C_2\ge\frac12c_DS-2C_3-C_2\gt 2`$. On the other side $`N|B(v+h)-B(v)|\le\frac NM\sup_{y,y'}|\hat b(y)-\hat b(y')|\le\frac NM\cdot\frac1{2n}\le1`$. The chords differ.

*Case $`0\lt \sigma\le S`$.* Let $`x\in[-\frac12,\frac12]`$ with $`H-x\in\mathbb Z`$, so $`|x|=\|H\|`$. Let $`p=Nu`$ and $`p'=Mv`$. We compare $`N`$ times the difference of the chords with $`F_\kappa(u,p,p',x,\sigma)`$. The error terms are the following.

1. $`N\kappa\varepsilon[D(u+h)-D(u)]=\kappa\sigma d(u)+O(\sigma h)`$, and $`\sigma h=\sigma^2/(\varepsilon N)\le S\sigma/(\varepsilon N)`$.
2. $`g_1(u+h,p+H)-g_1(u,p+H)=O(h)`$ and $`\eta=O(h)`$, with $`h=\sigma/(\varepsilon N)`$.
3. $`g_1(u,p+H)-g_1(u,p)=g_1(u,p+x)-g_1(u,p)`$ differs from $`\alpha_u(p+x)-\alpha_u(p)`$ by the integral of $`G(u,m(u),\cdot)-m(u)-G(u,0,\cdot)`$ over an interval of length $`|x|`$. This is $`O(|m(u)||x|)=O(\varepsilon|x|)`$.
4. $`N[B(v+h)-B(v)]=(1-\varepsilon)^{-1}[\hat b(p'+x-\sigma)-\hat b(p')]`$, by the period of $`\hat b`$. It differs from the bracket by at most $`2\varepsilon(|x|+\sigma)`$, since $`\hat b`$ has unit speed.

Together, with Lemma 5,

```math
N\big|[A(u+h)-A(u)]-[B(v+h)-B(v)]\big|\ge\Big(\frac{c_1}2-\frac C{\varepsilon N}-C\varepsilon\Big)(|x|+\sigma).
```

Here $`\varepsilon N=K^3`$. For $`K`$ large the bracket is positive, and $`\sigma\gt 0`$. So the chords differ. $`\square`$

**Diameters.** By (9), $`\operatorname{diam}A\le C\varepsilon+C/N\le C/K`$, with $`C`$ independent of $`J`$. By (9) with $`h=\frac12`$ and (2), $`\operatorname{diam}A\ge c/K`$ for large $`K`$. Also $`\operatorname{diam}B=\operatorname{diam}(\beta)/(nM)\ge cK^{-4}`$. The tangent images of $`A`$ and $`B`$ lie in $`\mathcal C`$ and $`\Lambda`$, at distance $`2\varrho`$.

## 5. The power

For vectors $`a,b\in\mathbb C^2`$ we have $`|a_1b_1-a_2b_2|^2+|a_1b_2+a_2b_1|^2\le2|a|^2|b|^2`$, by the triangle inequality and $`(|a_1||b_1|+|a_2||b_2|)^2\le|a|^2|b|^2`$, $`(|a_1||b_2|+|a_2||b_1|)^2\le|a|^2|b|^2`$. Projection to $`\omega^\perp`$ does not increase the norm. Hence

```math
\Gamma\le16\pi\sum_{j\ge1}j^2\int_{S^2}|I_A(j,\omega)|^2|I_B(j,\omega)|^2d\omega,\qquad|I_A|,|I_B|\le1. \tag{10}
```

**Harmonics of $`B`$.** $`B`$ has period $`\frac1{nM}`$. The substitution $`s\to s+\frac1{nM}`$ multiplies $`I_B(j,\omega)`$ by $`e^{2\pi ij/(nM)}`$. So $`I_B(j,\omega)=0`$ unless $`j=lnM`$ with an integer $`l\ge1`$.

**Lemma 6 (low harmonics).** For every $`P`$ one can choose $`J`$ in (7) such that for all large $`K`$, all $`l\ge1`$ with $`ln\le K`$ and all $`\omega`$: $`|I_A(lnM,\omega)|\le C_PK^{-P}`$.

*Proof.* Let $`j=lnM`$ and $`\lambda=j/N=ln(1-\varepsilon)\le K`$. Insert (8) in the exponent. Dropping $`r_J`$ changes $`I_A`$ by at most $`2\pi j|r_J|\le C_JKN^{1-J}`$. What remains is

```math
\int_0^1Q(s,Ns)e^{2\pi ij(s-\kappa\varepsilon\omega\cdot D(s))}ds,\quad Q(s,p)=G(s,m(s),p)\exp\Big(-2\pi i\lambda\,\omega\cdot\sum_{k=1}^JN^{1-k}g_k(s,p)\Big).
```

$`Q`$ is smooth and periodic in both variables, and its derivatives of total order $`a`$ are at most $`C_aK^a`$. Expand $`Q(s,p)=\sum_{k\in\mathbb Z}Q_k(s)e^{2\pi ikp}`$. Two integrations by parts in $`p`$ give $`|\partial_s^aQ_k|\le C_aK^{a+2}/(1+k^2)`$. The integral is $`\sum_k\int_0^1Q_ke^{2\pi iN\phi_k}ds`$ with

```math
\phi_k(s)=(k+\lambda)s-\lambda\kappa\varepsilon\,\omega\cdot D(s),\qquad\phi_k'=k+\lambda(1-\kappa\varepsilon\,\omega\cdot d).
```

The integrands have period one, because $`N(k+\lambda)=Nk+j`$ is an integer.

*No resonance.* Let $`\gamma=\omega\cdot d(s)\in[-1,1]`$ and $`\tau=ln\varepsilon`$, so $`n\varepsilon\le\tau\le\frac12`$. Then

```math
\lambda(1-\kappa\varepsilon\gamma)=ln(1-\varepsilon)(1-\kappa\varepsilon\gamma)=ln-\theta,\qquad\theta=\tau\big(1+\kappa\gamma(1-\varepsilon)\big).
```

Since $`|\gamma(1-\varepsilon)|\le1`$, we have $`\theta\ge\tau(1-\kappa)\ge n\varepsilon(1-\kappa)`$ and $`\theta\le\tau(1+\kappa)\le\frac{1+\kappa}2=1-\frac{1-\kappa}2`$. As $`ln`$ is an integer, $`|\phi_k'|\ge c/K`$ for all $`k`$ and $`s`$. Here $`\kappa\lt 1`$ is used.

*Integration by parts.* For $`i\ge2`$, $`|\phi_k^{(i)}|\le C_i\lambda\varepsilon\le C_i`$. Let $`TQ=(Q/\phi_k')'`$. Integrating by parts $`m`$ times without boundary terms gives $`\int Q_ke^{2\pi iN\phi_k}=(-2\pi iN)^{-m}\int(T^mQ_k)e^{2\pi iN\phi_k}`$. By induction $`T^mQ_k`$ is a finite sum of terms $`\mathrm{const}\cdot Q_k^{(a)}\prod_{i=1}^r\phi_k^{(b_i)}/(\phi_k')^{m+r}`$ with $`a\le m`$, $`r\le m`$ and $`b_i\ge2`$. So $`|T^mQ_k|\le C_mK^{m+2}K^{2m}/(1+k^2)`$. Summing over $`k`$,

```math
|I_A(j,\omega)|\le C_mK^{3m+2}N^{-m}+C_JKN^{1-J}\le C_mK^{2-m}+C_JK^{5-4J}.
```

Take $`m\ge P+2`$ and $`J`$ with $`4J\ge P+5`$. $`\square`$

**Lemma 7 (high harmonics).** For every $`m\ge1`$, every $`\omega`$ and every $`j\ge1`$: $`\min(|I_A(j,\omega)|,|I_B(j,\omega)|)\le C_m(N/j)^m`$.

*Proof.* The sets $`\mathcal C`$ and $`\Lambda`$ have distance $`2\varrho`$, so $`\omega`$ has distance at least $`\varrho`$ from one of them.

*Distance at least $`\varrho`$ from $`\mathcal C`$.* Let $`\psi(s)=s-\omega\cdot A(s)`$. As $`A'(s)\in\mathcal C`$, $`\psi'=1-\omega\cdot A'=\frac12|\omega-A'|^2\ge\frac12\varrho^2`$. From $`A'(s)=G(s,m(s),Ns)`$ we get $`|(A')^{(a)}|\le C_aN^a`$ and $`|\psi^{(b)}|\le C_bN^{b-1}`$ for $`b\ge2`$. With $`Tf=(f/\psi')'`$, $`T^mA'`$ is a finite sum of terms $`\mathrm{const}\cdot(A')^{(a)}\prod_i\psi^{(b_i)}/(\psi')^{m+r}`$ with $`a+\sum(b_i-1)=m`$. So $`|T^mA'|\le C_mN^m`$. As $`A`$ is periodic and $`j`$ is an integer, there are no boundary terms, and $`|I_A(j,\omega)|\le(2\pi j)^{-m}C_mN^m`$.

*Distance at least $`\varrho`$ from $`\Lambda`$.* The same argument for $`B`$, with $`|(B')^{(a)}|\le C_a(nM)^a\le C_a'N^a`$ ($`n`$ is fixed). $`\square`$

**Theorem B.** For every $`P\gt 0`$, $`\Gamma(A_K,B_K)\le C_PK^{-P}`$ for $`K`$ large.

The number $`J`$ in (7) must not depend on $`P`$ if one sequence is to serve all $`P`$. We first prove the bound for a given $`P`$, with $`J=J(P)`$.

*Harmonics $`ln\le K`$.* There are at most $`K`$ of them, and $`j\le KN=2K^5`$. By (10) and Lemma 6 with exponent $`P'`$, their contribution is at most $`16\pi\cdot4\pi\cdot K\cdot4K^{10}\cdot C K^{-2P'}`$. This is at most $`CK^{-P}`$ for $`2P'\ge P+11`$.

*Harmonics $`ln\gt K`$.* Here $`j\gt KM\ge\frac12KN`$. By (10) and Lemma 7 (one factor is at most 1), the contribution is at most

```math
C_m\sum_{j\ge KN/2}j^2\Big(\frac Nj\Big)^{2m}\le C_mN^{2m}(KN)^{3-2m}=C_mN^3K^{3-2m}=8C_mK^{15-2m}\qquad(m\ge2).
```

Take $`2m\ge P+15`$.

*One sequence for all $`P`$.* For $`i=1,2,\dots`$ use the construction with $`J=J(i)`$, which gives a loop for every $`K\ge K_i`$ with $`\Gamma\le C_iK^{-i}`$. We may take $`K_1\lt K_2\lt \dots`$ and $`K_i\ge C_i`$. The sequence starts at $`K_0:=K_1`$. For $`K_i\le K\lt K_{i+1}`$ let $`(A_K,B_K)`$ be the loop built with $`J(i)`$. Then $`\Gamma(A_K,B_K)\le C_iK^{-i}\le K^{1-i}`$. For given $`P`$ and all $`K\ge K_i`$ with $`i\ge P+1`$ this is at most $`K^{-P}`$. The finitely many smaller $`K`$ are absorbed in $`C_P`$ (each $`\Gamma`$ is finite). The parameters $`\delta,n,S,\kappa`$ and the bounds on the diameters do not depend on $`J`$, once $`K_i`$ is large enough. $`\square`$

This proves the theorem of section 0. The answer to the question is no.

## 6. What is and is not shown

- **This is an existence theorem for large $`K`$.** The constants $`K_0`$, $`n`$, $`\kappa`$, $`\delta`$, $`C_P`$ come from compactness and are not computed. No explicit loop with a computed or certified value of $`\Gamma`$ below 39 is given. A reader cannot confirm the theorem by running a program.
- The power is not small at moderate $`K`$. For the sample loops of the checker ($`K=12`$, $`n=3`$, $`\kappa=0.6`$) the harmonics with $`ln\le K`$ carry less and less power as $`N`$ grows, but the resonant harmonics just above them carry thousands (floating point values, see `runs/total_power.log`). Section 5 shows that these harmonics start at $`ln\gt K`$ and that Lemma 7 beats their number and size once $`K`$ is large enough. The tangent images of the sample are only about $`0.1`$ apart, so this decay starts late.
- The small power is an interference effect and not a small-source effect. For the $`L`$-fold wound loop $`A(Ls)/L`$, $`B(Ls)/L`$ only harmonics $`j=Lj'`$ occur, with $`I_A`$ and $`I_B`$ equal to those of $`(A,B)`$ at $`j'`$. So $`\Gamma`$ is multiplied by $`L^2`$. Fast repetition alone raises the power. Here it falls because the harmonics of $`B`$ are those where $`A`$ is negligible, or lie in the range where one of the two factors is small in every direction.
- The loops are smooth. Kinks are not used.
- The result does not contradict a floor that depends on a lower bound for both diameters. In our family both diameters tend to 0.
- The formula for $`\Gamma`$ is the one of the problem: prescribed periodic motion, leading order, no backreaction. Nothing is claimed on how such loops could form.
