# The logarithm is necessary: $`D_N\ge c\sqrt{\log N/N}`$ for all point-mass lenses (PC-91420)

## 0. Statement and conventions

Let $`a_1,\dots,a_N\in\mathbb C`$ be distinct, $`m_j\gt 0`$, $`\sum m_j=1`$, $`\nu=\sum_j m_j\delta_{a_j}`$, and

```math
G(w)=\sum_j\frac{m_j}{w-a_j},\quad g=-G',\quad F(w)=w-\overline{G(w)},\quad J=1-|g|^2,\quad \mu(y)=\sum_{F(w)=y}\frac1{|J(w)|}.
```

Put $`E=\{\mu\ge2\}`$, $`A_N=\sup|E|`$ over all such configurations, and $`D_N=2\pi-A_N`$.

**Theorem.** There are absolute constants $`c\gt 0`$ and $`N_0`$ with $`D_N\ge c\sqrt{\log N/N}`$ for all $`N\ge N_0`$. Hence $`\liminf_{N\to\infty}\sqrt{N/\log N}\,D_N\gt 0`$.

With the known upper bound $`D_N\le C\sqrt{\log N/N}`$ of Zhang and Cui (regular polygon) this gives $`D_N\asymp\sqrt{\log N/N}`$. The constant $`c`$ is not computed, because Lemmas 5 and 6 use compactness.

**Conventions.** $`C,c\gt 0`$ are absolute constants that may change from line to line. $`D(w,r)`$ is an open disk in the lens plane and $`B(y,r)`$ an open disk in the source plane. $`|A|`$ is area and $`dA`$ the area element. We write $`u\cdot v=\operatorname{Re}(\bar uv)`$. The gradient of a real function is written as a complex number, so $`\nabla f=2\bar\partial f`$. $`\operatorname{avg}_Q f`$ is the mean over $`Q`$. Critical values of $`F`$ and their preimages have area zero, and "a.e. $`y`$" always avoids them. For a disk $`Q`$ put $`\mathcal C\sigma(w)=\int\frac{d\sigma(a)}{w-a}`$ for a finite measure $`\sigma`$ on $`Q`$, so $`\bar\partial\,\mathcal C\sigma=\pi\sigma`$.

$`P=\{|g|\lt 1\}`$, $`V=\{|g|\gt 1\}`$. For a regular $`y`$ let $`n_+(y)`$ be the number of images in $`P`$. For $`y\in\mathbb C`$ let

```math
\tau_y(w)=\tfrac12|w|^2-\sum_jm_j\log|w-a_j|-y\cdot w .
```

It is continuous with values in $`(-\infty,\infty]`$, equals $`+\infty`$ exactly at the stars, tends to $`+\infty`$ at infinity, and

```math
\nabla\tau_y=F-y,\qquad \Delta\tau_y=2-2\pi\nu .\tag{0.1}
```

The Hessian determinant of $`\tau_y`$ is $`J`$ and its trace is $`2`$ off the stars. So a local minimum of $`\tau_y`$ is an image of $`y`$ with $`J\ge0`$, and for regular $`y`$ it lies in $`P`$. In particular $`n_+\ge1`$. Let $`S=\{y: n_+(y)\ge2\}`$. "$`B\subset S`$" means up to a null set.

## 1. Budget

This section is known (Zhang and Cui, and issue #14713). Since $`|F^{-1}(B)|=\int_B\mu`$ and $`|F^{-1}(B(0,R))|=\pi R^2+2\pi+o(1)`$, we have $`\int(\mu-1)=2\pi`$. Put

```math
\Delta=2\pi-|E|=\int\ell,\qquad \ell=\mu-1-\mathbf 1_E\ge0 .
```

For regular $`y`$ let $`a(y)=\sum_{P}(1/J-1)=\sum_P|g|^2/J`$ and $`b(y)=\sum_V1/|J|`$ be sums over the images of $`y`$. Then $`\mu=n_++a+b`$. On $`S`$ we have $`\mu\ge2`$ and $`\ell=\mu-2\ge a+b`$. On $`E^c`$, $`n_+=1`$ and $`\ell=a+b`$. On $`W=E\setminus S`$, $`\ell=a+b-1`$. By the area formula

```math
|V\cap F^{-1}(S)|+\int_{P\cap F^{-1}(S)}|g|^2dA=\int_S(a+b)\le\Delta,\qquad \int(\mu-2)_+\le\Delta .\tag{1.1}
```

**Local loss.** For a Borel set $`Q`$ in the lens plane let $`\mu_Q(y)=\sum_{w\in Q,F(w)=y}1/|J(w)|`$ and

```math
\Lambda(Q)=|V\cap Q\cap F^{-1}(S)|+\int_{P\cap Q\cap F^{-1}(S)}|g|^2dA+\int(\mu_Q-2)_+dy .
```

For disjoint $`Q_i`$ we have $`\sum_i(\mu_{Q_i}-2)_+\le(\sum_i\mu_{Q_i}-2)_+`$, because $`\sum(x_i-2)_+\le(\sum x_i-2)_+`$ for $`x_i\ge0`$. Hence

```math
\sum_i\Lambda(Q_i)\le2\Delta\quad\text{for disjoint }Q_i .\tag{1.2}
```

**First moment of $`|g|`$.** For measurable $`U\subset P`$ of finite area

```math
\int_U|g|\,dA\le\sqrt{|U|\Delta}+3\pi .\tag{1.3}
```

Over $`W^c`$ use Cauchy–Schwarz and $`\int_{W^c}a\le\Delta`$. Over $`W`$ there is one image in $`P`$, and it contributes $`|g|/J=\sqrt{a(1+a)}\le a+\frac12`$. Moreover $`\int_Wa\le\int_W(\ell+1)\le\Delta+|W|\le2\pi`$ and $`|W|\le2\pi`$. (This is the case $`t=1`$ of (8) in the proof of issue #14713.)

## 2. Contact points

Call $`k`$ a *contact point* for $`y`$ if $`\tau_y(k)=\min\tau_y`$. Then $`F(k)=y`$ and $`k`$ is not a star.

**Lemma 1.** Let $`\tau=\tau_y-\min\tau_y`$, $`\beta\ge0`$, $`\tau(q_0)\le\beta`$ and $`\rho\ge\sqrt\beta`$, $`\rho\gt 0`$. Then $`\nu(D(q_0,2\rho))\le C\rho^2`$ and $`\int_{D(q_0,\rho)}|F-y|\,dA\le C\rho^3`$. In particular, for a contact point $`k`$ of $`y`$ and all $`\rho\gt 0`$, $`\nu(D(k,\rho))\le C\rho^2`$ and $`\int_{D(k,\rho)}|F-y|\,dA\le C\rho^3`$.

*Proof.* The mean of $`\log|w-a|`$ over $`|w-q_0|=R`$ is $`\max(\log R,\log|q_0-a|)`$. So the mean of $`\tau`$ over that circle is

```math
\tau(q_0)+\tfrac12R^2-\int\log^+\frac R{|a-q_0|}\,d\nu(a)\ge0 .
```

With $`R=4\rho`$ we get $`\nu(D(q_0,2\rho))\log2\le\beta+8\rho^2\le9\rho^2`$. The same formula shows that the mean of $`\tau\ge0`$ over $`D(q_0,2\rho)`$ is at most $`\beta+2\rho^2\le3\rho^2`$. The interior estimate (A.1) of the appendix, scaled to radius $`\rho`$, gives $`\int_{D(q_0,\rho)}|\nabla\tau|\le C\rho^{-1}\cdot\rho^4+C\rho\cdot\rho^2`$. $`\square`$

A *triple* is $`T=(y,k_1,k_2)`$ with two different contact points $`k_1,k_2`$ for the same $`y`$. Its size is $`e=|k_1-k_2|`$.

**Lemma 2.** There are absolute $`c_1,c_2\in(0,1)`$ such that for every triple either $`B(y,c_1e)\subset S`$ or $`\Lambda(D(k_1,2e))\ge c_2e^2`$.

*Proof.* Let $`\tau=\tau_y-\min\tau_y`$, $`\beta=\delta e^2`$ with a small absolute $`\delta`$, and let $`Q`$ be the component of the open set $`\{\tau\lt \beta\}`$ containing $`k_1`$.

*Case 1: $`Q\subset D(k_1,e/2)`$.* Let $`|v|\lt \delta e/2`$ and $`f(w)=\tau(w)-v\cdot(w-k_1)`$, which is $`\tau_{y+v}`$ plus a constant. On $`\partial Q`$ we have $`\tau=\beta`$ and $`f\ge\beta-|v|e/2\gt 0=f(k_1)`$. So $`f`$ has a local minimum in $`Q`$. Next, $`k_2\notin Q`$ and $`f(k_2)\le|v|e\lt \beta-|v|e/2`$, since $`\frac32|v|e\lt \frac34\delta e^2`$. So the minimum of $`f`$ over the closed set $`\mathbb C\setminus Q`$ is not attained on $`\partial Q`$, and it is a second local minimum. For regular $`y+v`$ both are images in $`P`$. So $`B(y,\delta e/2)\subset S`$.

*Case 2: $`Q\not\subset D(k_1,e/2)`$.* Put $`\rho=\sqrt\beta=\sqrt\delta\,e`$. As $`Q`$ is connected it contains points $`q_j`$ with $`|q_j-k_1|=2j\rho`$ for all integers $`1\le j\le1/(4\sqrt\delta)`$, at least $`1/(5\sqrt\delta)`$ of them for small $`\delta`$. The disks $`D(q_j,\rho)`$ are disjoint and lie in $`D(k_1,2e)`$. By Lemma 1 $`\int_{D(q_j,\rho)}|F-y|\le C\rho^3`$, so $`|F-y|\le C'\rho`$ on a subset of $`D(q_j,\rho)`$ of area at least $`\rho^2`$. Hence with $`Q'=D(k_1,2e)`$

```math
\int(\mu_{Q'}-2)_+\ge\int_{B(y,C'\rho)}\mu_{Q'}\,dy-2\pi C'^2\rho^2\ge\frac{\rho^2}{5\sqrt\delta}-2\pi C'^2\rho^2=e^2\sqrt\delta\,\bigl(\tfrac15-2\pi C'^2\sqrt\delta\bigr).
```

This is at least $`c_2e^2`$ if $`\delta`$ is a small absolute constant. Take $`c_1=\delta/2`$. $`\square`$

**Lemma 3.** Let $`\psi=\tau_0`$, $`\psi_c`$ its convex envelope, and $`O=\{\psi\gt \psi_c\}`$. All stars lie in $`O`$, $`O`$ is bounded, $`O^c\subset\{|g|\le1\}`$, and every $`z\in O`$ has a triple $`(y,k_1,k_2)`$ with $`|z-k_1|\le e`$. The sizes of all triples are bounded by an absolute constant.

*Proof.* $`\psi`$ is lower semicontinuous and superlinear, so $`\psi_c`$ is finite and convex. At $`z`$ take a supporting affine function $`y\cdot w+\gamma`$ of $`\psi_c`$. By Carathéodory and compactness $`\psi_c(z)=\sum\lambda_i\psi(w_i)`$ with at most three $`w_i`$, $`\lambda_i\gt 0`$, $`\sum\lambda_i=1`$, $`\sum\lambda_iw_i=z`$. Since $`\psi\ge y\cdot w+\gamma`$ with equality of the averages, $`\psi(w_i)=y\cdot w_i+\gamma`$, so all $`w_i`$ are contact points for $`y`$. If $`z\in O`$, then $`z`$ is not a contact point but is in the convex hull of the compact set $`K_y`$ of contact points for $`y`$. Let $`k_1`$ be a point of $`K_y`$ nearest to $`z`$. There is $`k_2\in K_y`$ with $`(k_2-z)\cdot(k_1-z)\le0`$, so $`|k_2-k_1|\ge|z-k_1|\gt 0`$. If $`z\notin O`$, then $`z`$ is a contact point and $`J(z)\ge0`$. $`O`$ is bounded for the following reason. Let $`\lambda=\sum m_j\log|\cdot-a_j|`$ and $`A=\max|a_j|`$. For $`|z|\gt A`$

```math
\psi(w)-\psi(z)-\nabla\psi(z)\cdot(w-z)=\tfrac12|w-z|^2-\bigl[\lambda(w)-\lambda(z)-\nabla\lambda(z)\cdot(w-z)\bigr],
```

and the bracket is at most $`(2|w-z|+2A)/(|z|-A)`$, since $`\lambda(w)\le\log(|z|+|w-z|+A)`$, $`\lambda(z)\ge\log(|z|-A)`$ and $`|\nabla\lambda(z)|\le1/(|z|-A)`$. For $`|z|`$ large the right side is therefore nonnegative if $`|w-z|\ge1`$. If $`|w-z|\lt 1`$ it is nonnegative because $`\psi`$ is convex on $`D(z,1)`$. So $`\psi`$ has a supporting plane at $`z`$ and $`z\notin O`$. Finally Lemma 2 gives $`\pi c_1^2e^2\le|S|\le|E|\le2\pi`$ or $`c_2e^2\le2\Delta\le4\pi`$. $`\square`$

## 3. Good disks

Fix a triple with $`B(y,c_1e)\subset S`$. Put $`\tau=\tau_y-\min\tau_y`$, $`q_1=y-k_1`$, and

```math
\kappa(w)=\tau(w)-\tfrac12|w-k_1|^2,\qquad \nabla\kappa=F-w-q_1,\qquad \Delta\kappa=-2\pi\nu .
```

So $`\kappa`$ is superharmonic and $`\kappa(w)\ge-\frac12|w-k_1|^2`$.

Fix $`\theta=c_1/8`$, $`\eta=\theta/100`$, $`\eta_1=\eta/100`$. Call $`z`$ *allowed* if $`|z-k_1|\le\theta e/2`$ or $`|z-k_2|\le(1-\theta/3)e`$. All radii in this section satisfy $`r\le\eta_1e`$. For $`\varepsilon\gt 0`$ call $`(z,r)`$ *$`\varepsilon`$-good with shift $`q`$* if $`z`$ is allowed and

```math
\int_{D(z,r)}|F-w-q|\,dA\le\varepsilon r^3,\qquad|q-q_1|\le\eta_1e,\qquad\operatorname{avg}_{D(z,r)}\kappa\ge-\eta e^2 .
```

**Lemma 4 (barrier).** There is an absolute $`\varepsilon_1\gt 0`$ such that if $`(z,r)`$ is $`\varepsilon_1`$-good with shift $`q`$, then $`B(z+q,r/8)\subset S`$.

*Proof.* If $`|z-k_1|\le\theta e/2`$, then for $`|v|\lt r/8`$ we have $`|z+q+v-y|=|z-k_1+q-q_1+v|\lt c_1e`$, and the claim holds by the choice of the triple.

Let $`|z-k_2|\le(1-\theta/3)e`$. Let $`m=\operatorname{avg}_{D(z,r)}\kappa`$ and $`\hat\kappa(w)=\kappa(w)-m-(q-q_1)\cdot(w-z)`$. Then $`\hat\kappa`$ is superharmonic with mean $`0`$ on $`D(z,r)`$ and $`\nabla\hat\kappa=F-w-q`$. By Poincaré $`\int_{D(z,r)}|\hat\kappa|\le C\varepsilon r^4`$. For $`|w-z|\le\frac34r`$ superharmonicity gives $`\hat\kappa(w)\ge\operatorname{avg}_{D(w,r/4)}\hat\kappa\ge-C\varepsilon r^2`$, and there is $`z_*\in D(z,r/100)`$ with $`\hat\kappa(z_*)\le C\varepsilon r^2`$. Let $`y'=z+q+v`$ with $`|v|\lt r/8`$. Up to a constant $`\tau_{y'}(w)=\frac12|w-z-v|^2+\hat\kappa(w)`$, since both sides have gradient $`F-y'`$. At $`z_*`$ the right side is at most $`\frac12(0.135)^2r^2+C\varepsilon r^2\lt 0.01r^2+C\varepsilon r^2`$. On $`|w-z|=\frac34r`$ it is at least $`\frac12(\frac58)^2r^2-C\varepsilon r^2\gt 0.19r^2-C\varepsilon r^2`$. For small $`\varepsilon`$ the minimum of $`\tau_{y'}`$ over the closed disk of radius $`\frac34r`$ is attained at an interior point $`w'`$, a local minimum.

We show that $`w'`$ is not a global minimum. Put $`\delta=v+q-q_1`$. Then $`y'-y=(z-k_1)+\delta`$ and

```math
\begin{aligned}\tau_{y'}(w')-\tau_{y'}(k_2)&=\tau(w')-(y'-y)\cdot(w'-k_2)\\&=\kappa(w')+\tfrac12|w'-k_1|^2-(w'-k_1)\cdot(w'-k_2)+(w'-z-\delta)\cdot(w'-k_2)\\&=\kappa(w')+\tfrac12\bigl(e^2-|w'-k_2|^2\bigr)+(w'-z-\delta)\cdot(w'-k_2).\end{aligned}\tag{3.1}
```

Here $`|w'-k_2|\le(1-\theta/4)e`$, so the second term is at least $`\theta e^2/5`$. The third is at least $`-(r+\eta_1e)e`$. Also $`\kappa(w')=\hat\kappa(w')+m+(q-q_1)\cdot(w'-z)\ge-C\varepsilon r^2-\eta e^2-\eta_1er`$. The sum is positive. So a global minimum of $`\tau_{y'}`$ is a point different from $`w'`$, and $`\tau_{y'}`$ has two local minima. $`\square`$

**Gain.** Let $`c_0\gt 0`$. We say that $`(z,r)`$ *with shift $`q`$ has gain* if

```math
\int_{V\cap D(z,5r)\cap F^{-1}(B(z+q,r/8))}|g|\,dA\ge c_0r^2 .
```

**An auxiliary function.** For $`B=B(c,s)`$ let $`U_B(\zeta)=\zeta-c`$ for $`|\zeta-c|\lt s`$, $`U_B(\zeta)=s^2/\overline{(\zeta-c)}`$ otherwise, $`U_B(\infty)=0`$. It is continuous on the sphere $`\widehat{\mathbb C}`$, $`|U_B|\le s`$, and

```math
\partial_\zeta U_B=\mathbf 1_B,\qquad \partial_{\bar\zeta}U_B=:U_B^\sharp=-\mathbf 1_{|\zeta-c|\gt s}\,s^2\,\overline{(\zeta-c)}^{\,-2},\qquad|U_B^\sharp|\le1 .
```

Since $`\bar\partial F=\bar g`$ and $`\bar\partial\bar F=1`$ off the stars,

```math
\bar\partial\,[U_B(F)]=\mathbf 1_B(F)\,\bar g+U_B^\sharp(F)\tag{3.2}
```

as distributions. At a star $`U_B(F)=s^2/(\bar F-\bar c)`$ is smooth, so no mass appears there.

**Lemma 5 (no gain means that the good disk propagates).** For every $`\omega\gt 0`$ there is $`c_0=c_0(\omega)\gt 0`$ such that the following holds. Let $`(z,r)`$ be $`\varepsilon_0`$-good with shift $`q`$, where $`\varepsilon_0\le\varepsilon_1`$ is a small absolute constant. Suppose $`\Lambda(D(z,5r))\le c_0r^2`$ and $`(z,r)`$ with shift $`q`$ has no gain. Then there is $`q'`$ with

```math
\int_{D(z,2r)}|F-w-q'|\,dA\le\omega r^3 .
```

*Proof.* Suppose not. Then for some $`\omega`$ there are configurations (with any $`N`$) and disks for which the hypotheses hold with $`c_0=1/n`$ and the conclusion fails. Translate and scale so that $`z=0`$, $`q=0`$, $`r=1`$. In these coordinates there are maps $`F_n(w)=w-\overline{H_n(w)}`$ on $`D(0,5)`$, with $`H_n`$ meromorphic, $`\bar\partial H_n=\pi\nu_n`$, $`\nu_n\ge0`$ a finite sum of point masses, $`g_n=-H_n'`$, and sets $`S_n`$ with $`B:=B(0,s)\subset S_n`$, $`s=\frac18`$ (Lemma 4). The scaling is $`F\mapsto F/r`$, $`\nu\mapsto\nu/r^2`$. We know

```math
\int_{D(0,1)}|H_n|\le\varepsilon_0,\quad |V_n\cap F_n^{-1}(S_n)|\to0,\quad\int_{P_n\cap F_n^{-1}(S_n)}|g_n|^2\to0,\quad\int_{V_n\cap F_n^{-1}(B)}|g_n|\to0,\tag{3.3}
```

all sets being taken in $`D(0,5)`$.

*Step 1. $`F_n`$ converges a.e.* Let $`B_1=B`$, $`B_2=B(0,\frac s2)`$, $`B_3=B(\frac s2,\frac s4)`$, $`B_4=B(-\frac s2,\frac s4)`$, all contained in $`B`$, and $`U_i=U_{B_i}`$. By (3.2), (3.3) and Cauchy–Schwarz on $`P_n`$, $`u_{n,i}=U_i(F_n)`$ satisfies $`\bar\partial u_{n,i}=e_{n,i}+f_{n,i}`$ in $`D(0,5)`$ with

```math
\|e_{n,i}\|_{L^1}\le\int_{V_n\cap F_n^{-1}(B)}|g_n|+C\Bigl(\int_{P_n\cap F_n^{-1}(B)}|g_n|^2\Bigr)^{1/2}\to0,\qquad f_{n,i}=U_i^\sharp(F_n),\ |f_{n,i}|\le1 .\tag{3.4}
```

Then $`u_{n,i}=\frac1\pi\mathcal C(e_{n,i}dA)+\frac1\pi\mathcal C(f_{n,i}dA)+h_{n,i}`$ with $`h_{n,i}`$ holomorphic. The first term tends to $`0`$ in $`L^1`$. The second is precompact in $`C(\overline{D(0,5)})`$. The third is bounded in $`L^1`$, hence precompact locally uniformly. So for a subsequence $`u_{n,i}\to u_i`$ a.e. and $`f_{n,i}\rightharpoonup f_i`$ weakly* in $`L^\infty`$, with $`\bar\partial u_i=f_i`$. In particular $`u_i\in W^{1,p}_{loc}`$ for all $`p\lt \infty`$, and $`u_i`$ is continuous.

The map $`\mathbf U=(U_1,\dots,U_4):\widehat{\mathbb C}\to\mathbb C^4`$ is continuous and injective. Indeed $`U_1(\zeta)=U_1(\zeta')`$ with $`\zeta\ne\zeta'`$ forces $`\zeta'=s^2/\bar\zeta`$, and the same for $`U_2`$ forces $`\zeta'=s^2/(4\bar\zeta)`$. Both hold only for $`\{\zeta,\zeta'\}=\{0,\infty\}`$, and $`U_3(0)\ne0=U_3(\infty)`$. So $`\mathbf U`$ is a homeomorphism onto a compact set. Hence $`F_n\to\tilde F`$ a.e. with $`\tilde F=\mathbf U^{-1}(u_1,\dots,u_4)`$ continuous from $`D(0,5)`$ to $`\widehat{\mathbb C}`$.

*Step 2. $`\tilde F=w-\overline{\tilde H}`$ with $`\tilde H`$ meromorphic.* Let $`\tilde F(w_0)`$ be finite. As $`\overline{B_3}\cap\overline{B_4}=\emptyset`$, there is $`i`$ with $`\tilde F(w_0)\notin\overline{B_i}`$. Let $`c_i,s_i`$ be the center and radius. Near $`w_0`$, $`f_{n,i}\to U_i^\sharp(\tilde F)`$ a.e. and boundedly. So $`u_i=s_i^2/\overline{(\tilde F-c_i)}\ne0`$ satisfies $`\bar\partial u_i=-u_i^2/s_i^2`$, and $`\overline{\tilde F}=\bar c_i+s_i^2/u_i`$ satisfies $`\bar\partial\overline{\tilde F}=1`$. By Weyl's lemma $`\tilde H:=\bar w-\overline{\tilde F}`$ is holomorphic near $`w_0`$. Let $`\tilde F(w_0)=\infty`$. Near $`w_0`$ again $`\bar\partial u_3=-u_3^2/s_3^2`$ a.e. (at points with $`\tilde F=\infty`$ both sides vanish, since $`U_3^\sharp(\infty)=0`$). Let $`A`$ be continuous with $`\bar\partial A=-u_3/s_3^2`$ near $`w_0`$ (the Cauchy transform of a bounded function with compact support). Then $`\bar\partial(u_3e^{-A})=e^{-A}(\bar\partial u_3-u_3\bar\partial A)=0`$, so $`u_3e^{-A}`$ is holomorphic near $`w_0`$ (this is the similarity principle in its simplest case), so $`w_0`$ is an isolated zero of $`u_3`$ or $`u_3`$ vanishes near $`w_0`$. The set of points near which $`\tilde F\equiv\infty`$ is therefore open and closed in $`D(0,5)`$. It is not the whole disk, since $`\int_{D(0,1)}|\tilde H|\le\varepsilon_0`$ by Fatou. So it is empty, and $`\{\tilde F=\infty\}`$ is discrete. At its points $`|\tilde H|\to\infty`$, so they are poles of $`\tilde H`$.

*Step 3. $`\tilde H`$ is constant.* By (3.3) and a cutoff function, $`\nu_n(D(0,\frac34))\le C\varepsilon_0`$. So on $`D(0,\frac34)`$ we can write $`H_n=\mathcal A_n+\mathcal C(\nu_n|_{D(0,3/4)})`$ with $`\mathcal A_n`$ holomorphic and bounded in $`L^1`$. For a subsequence $`\nu_n|_{D(0,3/4)}\rightharpoonup\tilde\nu`$, and $`H_n\to\tilde H`$ in $`L^1(D(0,\frac12))`$, because $`\mathcal C`$ is compact from measures to $`L^1`$. So in $`D(0,\frac12)`$ the measure $`\tilde\nu=\frac1\pi\bar\partial\tilde H`$ consists of finitely many atoms. For small $`\varepsilon_0`$ there is a point $`w_1\in D(0,\frac1{20})`$, not an atom, with $`|\tilde H(w_1)|\le\frac1{40}`$. So $`\tilde F(w_1)\in B`$. Take a disk $`D'`$ around $`w_1`$ with $`\overline{D'}\subset D(0,\frac12)`$, $`\tilde F(\overline{D'})\subset B`$ and no atom in $`\overline{D'}`$. Then $`\nu_n(D')\to0`$. On $`D'`$ write $`H_n`$ as $`\mathcal C(\nu_n|_{D'})`$ plus a holomorphic function. The latter converges in $`L^1`$ to $`\tilde H`$, so its derivative converges locally uniformly. The derivative of $`\mathcal C(\nu_n|_{D'})`$ tends to $`0`$ in measure by the weak type bound (A.3) of the appendix. Hence $`g_n\to-\tilde H'`$ in measure on compact subsets of $`D'`$. On $`D'`$ we have $`F_n\in B\subset S_n`$ outside a set whose area tends to $`0`$. By (3.3) the area of $`V_n\cap D'`$ tends to $`0`$ and $`g_n\to0`$ in measure on $`D'`$. So $`\tilde H'=0`$ on $`D'`$. A meromorphic function on the connected set $`D(0,5)`$ which is constant on $`D'`$ is constant. Write $`\tilde F(w)=w-p_0`$. Then $`|p_0|\le\varepsilon_0/\pi\lt \frac1{10}`$, and

```math
h_n:=F_n-w+p_0\to0\ \text{ a.e. in }D(0,5),\qquad h_n\to0\ \text{ in }L^1(D(0,\tfrac12)).\tag{3.5}
```

*Step 4. The potential.* Let $`\hat\kappa_n`$ be the function on $`D(0,5)`$ with $`\nabla\hat\kappa_n=h_n`$ and mean zero on $`D(0,\frac12)`$. It is the scaled $`\kappa`$ minus an affine function, so it is superharmonic with $`\Delta\hat\kappa_n=-2\pi\nu_n`$, and it is continuous with value $`+\infty`$ exactly at the stars. By (3.5) and Poincaré $`\hat\kappa_n\to0`$ in $`L^1(D(0,\frac12))`$. Fix $`\omega_1\in(0,1)`$ and a smooth nondecreasing $`\chi:\mathbb R\cup\{\infty\}\to[0,1]`$ with $`\chi=0`$ on $`(-\infty,-\omega_1]`$ and $`\chi=1`$ on $`[-\omega_1/2,\infty]`$. Put $`U=U_B`$ and $`X_n=\chi(\hat\kappa_n)U(F_n)`$. As $`\bar\partial\hat\kappa_n=\frac12h_n`$,

```math
\bar\partial X_n=\chi(\hat\kappa_n)\mathbf 1_B(F_n)\bar g_n+\chi(\hat\kappa_n)U^\sharp(F_n)+\tfrac12\chi'(\hat\kappa_n)\,h_nU(F_n).\tag{3.6}
```

The first term tends to $`0`$ in $`L^1`$ by (3.4). The second is bounded by $`1`$. The third is bounded by a constant $`C(\omega_1)`$, since $`|h_n|\le|F_n|+6`$ and $`|\zeta U(\zeta)|\le s^2`$, $`|U|\le s`$. This boundedness is the point of the construction. As in Step 1, for a subsequence $`X_n\to X`$ a.e. Since $`U(F_n)\to U(w-p_0)\ne0`$ for a.e. $`w`$, $`\chi(\hat\kappa_n)`$ converges a.e. to $`\tilde\chi=X/U(w-p_0)`$. In (3.6) the third term tends to $`0`$ a.e. because $`h_n\to0`$ a.e. and $`\frac12\chi'U`$ is bounded. The second tends a.e. to $`\tilde\chi U^\sharp(w-p_0)`$. So $`\bar\partial X=\tilde\chi\,U^\sharp(w-p_0)`$, while $`\bar\partial[U(w-p_0)]=U^\sharp(w-p_0)`$. Away from $`w=p_0`$ we may divide, and $`\bar\partial\tilde\chi=0`$. A real function with $`\bar\partial\tilde\chi=0`$ is constant on the connected set $`D(0,5)\setminus\{p_0\}`$. On $`D(0,\frac12)`$ it equals $`\chi(0)=1`$. So $`\tilde\chi=1`$ and

```math
X_n\to U(w-p_0)\quad\text{a.e. in }D(0,5)\text{, boundedly.}\tag{3.7}
```

*Step 5. $`\hat\kappa_n\ge-\omega_1`$ on $`D(0,3)`$ for large $`n`$.* Suppose this fails for infinitely many $`n`$. Let $`Q_n`$ be a component of the open set $`\{w\in D(0,5):\hat\kappa_n(w)\lt -\omega_1\}`$ that meets $`D(0,3)`$. If $`\overline{Q_n}\subset D(0,5)`$, then $`\hat\kappa_n=-\omega_1`$ on $`\partial Q_n`$ and the minimum principle gives $`\hat\kappa_n\ge-\omega_1`$ in $`Q_n`$, a contradiction. So $`\overline{Q_n}`$ meets $`|w|=5`$, and by connectedness there is $`w_n\in Q_n`$ with $`|w_n|=3`$. Pass to a subsequence with $`w_n\to w_\infty`$. Let $`\rho\in(0,\frac12)`$. The open connected set $`Q_n`$ contains a simple polygonal arc $`\Gamma_n`$ from $`w_n`$ to a point of $`\partial D(w_n,\rho/2)`$, inside $`\overline{D(w_n,\rho/2)}`$. Let $`\varphi_n`$ map $`\widehat{\mathbb C}\setminus\Gamma_n`$ conformally onto $`\{|\zeta|\gt 1\}\cup\{\infty\}`$ with $`\varphi_n(w)=w/\gamma_n+O(1)`$ at infinity, $`\gamma_n\gt 0`$. By (A.4) of the appendix, a form of the Koebe one-quarter theorem, $`\gamma_n\ge\frac14\operatorname{diam}\Gamma_n\ge\rho/8`$. Put $`\xi_n=1/\varphi_n`$. Then $`|\xi_n|\le1`$, $`\xi_n`$ is holomorphic off $`\Gamma_n`$, and $`\xi_n(w)=\gamma_n/w+O(|w|^{-2})`$. Let $`\zeta_n`$ be a cutoff function, $`\zeta_n=1`$ on $`D(w_n,\frac34\rho)`$, supported in $`D(w_n,\rho)`$, $`|\nabla\zeta_n|\le C/\rho`$. As $`X_n=0`$ on the open set $`Q_n\supset\Gamma_n`$, the product $`\zeta_nX_n\xi_n`$, defined as $`0`$ on $`Q_n`$, is Lipschitz with compact support in $`D(0,5)`$. So $`\int\bar\partial(\zeta_nX_n\xi_n)\,dA=0`$, that is

```math
-\int(\bar\partial\zeta_n)X_n\xi_n\,dA=\int\zeta_n\xi_n\,\bar\partial X_n\,dA .
```

By (3.6) the right side is at most $`o(1)+C(\omega_1)\rho^2`$ in modulus. On the left replace $`X_n`$ by $`U(w-p_0)`$ with error $`o(1)`$ for fixed $`\rho`$ by (3.7) and dominated convergence, and then by the constant $`U(w_\infty-p_0)`$ with error at most $`o(1)+C\rho^2`$, as $`U`$ is Lipschitz. By Stokes $`-\int(\bar\partial\zeta_n)\xi_n\,dA=\pi\gamma_n`$. Hence

```math
|U(w_\infty-p_0)|\,\pi\rho/8\le C(\omega_1)\rho^2+o(1)\qquad(n\to\infty).
```

As $`|w_\infty-p_0|\in[2,4]`$ we have $`|U(w_\infty-p_0)|\ge s^2/4`$. For $`\rho`$ small depending on $`\omega_1`$ this is false for large $`n`$.

*Step 6. Conclusion.* For large $`n`$ there is $`z_*\in D(0,\frac1{10})`$ with $`\hat\kappa_n(z_*)\le\omega_1`$, by the $`L^1`$ convergence. On $`D(z_*,2.8)\subset D(0,3)`$ the superharmonic function $`\hat\kappa_n+\omega_1`$ is nonnegative, and its circle means satisfy

```math
0\le\hat\kappa_n(z_*)+\omega_1-\int\log^+\frac{R}{|a-z_*|}d\nu_n(a),\qquad R\lt 2.8 .
```

So $`\nu_n(D(z_*,2.6))\le C\omega_1`$ and $`\int_{D(z_*,2.6)}(\hat\kappa_n+\omega_1)\le C\omega_1`$. The interior estimate (A.1) gives $`\int_{D(0,2)}|h_n|\le C\omega_1`$. With $`C\omega_1\lt \omega`$ the conclusion of the lemma holds for large $`n`$ with $`q'=-p_0`$, a contradiction. $`\square`$

**Remark.** No bound on the mass in $`D(z,5r)`$ is assumed. This is what makes the argument work next to very heavy walls of stars, and it is why sources in $`W`$ never have to be controlled.

**Lemma 6 (start).** Let $`C_4\ge1`$ and $`\omega\gt 0`$. There are $`c_5\gt 0`$, depending only on $`C_4`$, and $`c_0\gt 0`$, depending only on $`\omega`$ and $`C_4`$, such that the following holds for $`r\le c_5e`$. Let $`|z-k_1|\le c_5e`$ and $`q`$ be such that $`|q-q_1|\le c_1e/8`$,

```math
\nu(D(z,10r))\le C_4r^2,\qquad\int_{D(z,10r)}|F-w-q|\,dA\le C_4r^3 .
```

If $`\Lambda(D(z,5r))\le c_0r^2`$ and $`(z,r)`$ with shift $`q`$ has no gain, then there is $`q'`$ with $`|q'-q|\le C_4r`$ and $`\int_{D(z,r)}|F-w-q'|\,dA\le\omega r^3`$.

*Proof.* Choose $`c_5`$ so small that all points $`z+q+\zeta`$ with $`|\zeta|\le(6+C_4)r`$ lie in $`B(y,c_1e)\subset S`$. This is possible since $`|z+q-y|\le|z-k_1|+|q-q_1|`$. Argue by contradiction and scale as before with $`z=q=0`$, $`r=1`$. Now $`\nu_n(D(0,10))\le C_4`$ and $`\int_{D(0,10)}|H_n|\le C_4`$, so $`H_n\to\tilde H`$ in $`L^1(D(0,9))`$ for a subsequence. Steps 1 and 2 of Lemma 5 apply on $`D(0,5)`$, since they use only $`B(0,\frac18)\subset S_n`$, (3.4) and finiteness of $`\tilde F`$ on a set of positive measure. So $`\tilde H`$ is meromorphic on $`D(0,5)`$. There is a point in $`D(0,5)`$, not an atom of $`\frac1\pi\bar\partial\tilde H`$, with $`|\tilde H|\le C_4/(25\pi)`$. There $`|\tilde F|\lt 6+C_4`$. Near it $`F_n\in S_n`$ outside sets of area tending to $`0`$, and Step 3 of Lemma 5 shows that $`\tilde H`$ is constant near that point, hence on $`D(0,5)`$. The constant is at most $`C_4/(25\pi)`$ in modulus. So $`\int_{D(0,1)}|F_n-w-q'|\to0`$ for a constant $`q'`$, a contradiction. $`\square`$

## 4. Gain at every scale

Put $`\alpha=\frac1{16}`$ and $`L_N=\lfloor\alpha\log_4N\rfloor`$. A triple is *$`N`$-good* if $`\Lambda(D(k_1,3e))\le N^{-4\alpha}e^2`$. For large $`N`$ an $`N`$-good triple has $`B(y,c_1e)\subset S`$ by Lemma 2.

**Proposition 7.** There are absolute $`c_0,c_3,c_4\gt 0`$ and $`N_1`$ such that for $`N\ge N_1`$, every $`N`$-good triple and every $`0\le j\le L_N`$, with $`r=r_j=c_44^{-j}e`$, there are $`\lceil c_3e/r\rceil`$ points $`p`$ with shifts $`q`$ such that $`(p,r)`$ with shift $`q`$ has gain, $`B(p+q,r/8)\subset S`$, $`|p+q-y|\le4e`$, and the disks $`D(p,10r)`$ are disjoint and contained in $`D(k_1,3e)`$.

*Proof.* Note $`\Lambda(D(k_1,3e))/r^2\le N^{-4\alpha}c_4^{-2}4^{2L_N}\le c_4^{-2}N^{-2\alpha}\to0`$. So the hypotheses on $`\Lambda`$ in Lemmas 5 and 6 hold for large $`N`$.

*Constants.* $`\varepsilon_0,\theta,\eta,\eta_1`$ are as in Section 3. Let $`\omega=\min(\varepsilon_0,\eta_1/100)`$. The constants are chosen in this order. First $`C_4`$ in (4.1), then $`c_5=c_5(C_4)`$ from Lemma 6, then $`c_6`$ small depending on $`C_4`$, $`c_5`$ and the constants of Section 3 (the conditions are stated after (4.1) and at the end of the proof), and $`\rho=c_6e`$. Then $`c_4=\min(c_6/200,\eta_1)`$ and $`c_3=c_6/200`$. So every $`r=r_j`$ satisfies $`r\le\eta_1e`$, as required in Section 3, and $`r\le\rho/200`$ and $`r\le c_5e`$. Last, $`c_0`$ is the smaller of the constants of Lemma 5 for $`\omega`$ and of Lemma 6 for $`\omega`$ and $`C_4`$. All of them are absolute. Fix $`j`$ and $`r=r_j`$.

*Starting points.* By Lemma 1, $`\nu(D(k_1,8\rho))\le C\rho^2`$ and $`\int_{D(k_1,8\rho)}|F-y|\le C\rho^3`$. As $`F-w-q_1=(F-y)-(w-k_1)`$, also $`\int_{D(k_1,8\rho)}|F-w-q_1|\le C\rho^3`$. Write $`\nu'=\nu|_{D(k_1,8\rho)}`$ and $`G=\mathcal A+\mathcal C\nu'`$ in $`D(k_1,8\rho)`$. Then $`\mathcal A`$ is holomorphic there. As $`|F-w-q_1|=|G+\bar q_1|`$ and $`\int_{D(k_1,8\rho)}|\mathcal C\nu'|\le C\rho\,\nu'(\mathbb C)\le C\rho^3`$, we get $`\int_{D(k_1,8\rho)}|\mathcal A+\bar q_1|\le C\rho^3`$ and so $`|\mathcal A'|\le C`$ on $`D(k_1,4\rho)`$. For $`z\in D(k_1,\rho)`$ and $`10r\lt \rho`$ split $`\nu'`$ into its part in $`D(z,20r)`$ and the rest. With $`M\nu'(z)=\sup_s\nu'(D(z,s))/s^2`$ and $`T_{20r}\nu'(z)=\int_{|a-z|\gt 20r}(z-a)^{-2}d\nu'(a)`$ the oscillation of $`G`$ on $`D(z,10r)`$ in the mean is at most

```math
Cr\bigl(M\nu'(z)+|T_{20r}\nu'(z)|+1\bigr).
```

Indeed the near part has $`L^1`$ norm at most $`Cr\,\nu'(D(z,20r))\le Cr^3M\nu'(z)`$. The far part has derivative of modulus at most $`|T_{20r}\nu'(z)|`$ at $`z`$, and second derivative at most $`2\int_{|a-z|\gt 20r}(\frac12|a-z|)^{-3}d\nu'\le Cr^{-1}M\nu'(z)`$ on $`D(z,10r)`$. By the weak type bounds (A.2) for $`M`$ and (A.3) for $`T_{20r}`$, and by (A.2) for the maximal function of $`|F-w-q_1|\mathbf 1_{D(k_1,8\rho)}`$, there is an absolute $`C_4\ge1`$, the same for all $`r\le\rho/200`$, such that for all $`z\in D(k_1,\rho)`$ outside a set of area at most $`\rho^2/50`$ (which may depend on $`r`$), with $`q(z)=\operatorname{avg}_{D(z,10r)}(F-w)`$,

```math
\nu(D(z,10r))\le C_4r^2,\qquad\int_{D(z,10r)}|F-w-q(z)|\le C_4r^3,\qquad|q(z)-q_1|\le C_4\rho .\tag{4.1}
```

Let $`c_6`$ be so small that $`C_4\rho\le\min(\eta_1/8,c_1/8,c_5)e`$, $`\rho\le\min(\theta/12,c_5)e`$ and $`2\rho^2\le\eta e^2/4`$. Let $`\mathcal Z`$ be the set of $`z\in D(k_1,\rho)`$ with (4.1). Then $`B(z+q(z),r/8)\subset B(y,c_1e)\subset S`$ for $`z\in\mathcal Z`$.

*Measurability.* The set of $`z\in\mathcal Z`$ with gain is a Borel set, so its area is well defined. Indeed $`q(z)`$ is continuous, and the integral in the definition of gain has the integrand $`\mathbf 1_V(w)|g(w)|\mathbf 1_{D(z,5r)}(w)\mathbf 1_{B(z+q(z),r/8)}(F(w))`$, which is lower semicontinuous in $`z`$ because the disks are open. By Fatou's lemma the integral is lower semicontinuous in $`z`$. The functions in (4.1) are Borel functions of $`z`$ as well.

*Case A.* The set of $`z\in\mathcal Z`$ such that $`(z,r)`$ with shift $`q(z)`$ has gain has area at least $`\rho^2`$. A maximal subset with mutual distances at least $`20r`$ has at least $`\rho^2/(400\pi r^2)`$ points, which is at least $`c_3e/r+1`$. Indeed $`r\le c_6e/200`$ gives $`\rho^2/(800\pi r^2)\ge\frac{200}{800\pi}\cdot\frac{c_6e}r\ge c_3e/r`$ and $`\rho^2/(800\pi r^2)\ge1`$. We are done.

*Case B.* Otherwise the set $`\mathcal Z_0`$ of $`z\in\mathcal Z`$ without gain has area at least $`(\pi-1-\frac1{50})\rho^2\ge2\rho^2`$. By Lemma 6, for $`z\in\mathcal Z_0`$ there is $`q`$ with $`|q-q_1|\le C_4\rho+C_4r\le\eta_1e/4`$ and $`\int_{D(z,r)}|F-w-q|\le\omega r^3`$. Also $`\operatorname{avg}_{D(z,r)}\kappa\ge-\frac12(\rho+r)^2\ge-\eta e^2/4`$. So $`(z,r)`$ is $`\omega`$-good with shift $`q`$. From here on the shift at $`z`$ is this $`q`$ and not $`q(z)`$. The pair $`(z,r)`$ has no gain with shift $`q(z)`$, but it may have gain with shift $`q`$. Then $`z`$ itself is a point with gain, and the track below ends at once at $`m=0`$.

*Tracks.* Use coordinates $`w=k_1+(\sigma+ix)\,d`$ with $`d=(k_2-k_1)/e`$. The set of $`x\in(-\rho,\rho)`$ such that some $`z\in\mathcal Z_0`$ has second coordinate $`x`$ has outer measure at least $`\rho`$, by Fubini, since the slices of $`D(k_1,\rho)`$ have length at most $`2\rho`$ (outer measure is enough for the choice that follows). So we can choose at least $`\rho/(40r)`$ such $`x`$ with mutual distances at least $`20r`$. For each fix a start $`z_0\in\mathcal Z_0`$, with first coordinate in $`(-\rho,\rho)`$, and put $`z_m=z_0+\frac12mr\,d`$ as long as the first coordinate is at most $`e`$. All $`z_m`$ are allowed. Indeed if $`|z_m-k_1|\gt \theta e/2`$ then $`\sigma\ge\theta e/2-\rho`$ and $`|z_m-k_2|\le e-\sigma+\rho\le(1-\theta/3)e`$. There are at most $`3e/r`$ steps.

Suppose that $`(z_l,r)`$ is $`\omega`$-good with shift $`q^{(l)}`$ and has no gain for $`l\lt m`$. By Lemma 5 there is $`q^{(m)}`$ with $`\int_{D(z_{m-1},2r)}|F-w-q^{(m)}|\le\omega r^3`$. Since $`D(z_m,r)\subset D(z_{m-1},2r)`$, the first condition of goodness holds at $`z_m`$. Comparing on $`D(z_{m-1},r)`$, $`|q^{(m)}-q^{(m-1)}|\le\omega r`$. So $`|q^{(m)}-q_1|\le\eta_1e/4+3\omega e\le\eta_1e/2`$. Moving the disk along the segment from $`z_{m-1}`$ to $`z_m`$ inside $`D(z_{m-1},2r)`$,

```math
\bigl|\operatorname{avg}_{D(z_m,r)}\kappa-\operatorname{avg}_{D(z_{m-1},r)}\kappa\bigr|\le\frac r2\cdot\frac1{\pi r^2}\int_{D(z_{m-1},2r)}|F-w-q_1|\le\frac r2(4\eta_1e+\omega r).
```

Over all steps this adds up to at most $`6\eta_1e^2+2\omega er\le\eta e^2/2`$. So $`(z_m,r)`$ is $`\omega`$-good. By induction the track continues with $`\omega`$-good disks until the first $`m\ge0`$ at which $`(z_m,r)`$ with its shift has gain, or to the end.

*Most tracks have a gain.* Suppose that at least half of the chosen tracks, so at least $`\rho/(80r)`$ of them, reach the end without gain. On such a track choose points $`z_m`$ with first coordinate in $`[e-\rho,e]`$ and mutual distances at least $`2r`$, at least $`\rho/(4r)`$ of them. For these $`(z_m,r)`$ is $`\omega`$-good, and since $`F-y=(w-k_1)+(F-w-q_1)`$,

```math
\int_{D(z_m,r)}|F-y|\ge\pi r^2(e-3\rho)-\omega r^3-\pi r^2\eta_1e\ge\tfrac12\pi r^2e .
```

All these disks are disjoint and lie in $`D(k_2,3\rho)`$. Summing, $`\int_{D(k_2,3\rho)}|F-y|\ge ce\rho^2`$. By Lemma 1 at the contact point $`k_2`$ the integral is at most $`C\rho^3`$. This is a contradiction if $`c_6`$ is small. So at least $`\rho/(80r)`$ tracks contain a point $`p=z_m`$ with gain ($`m=0`$ is allowed), and we take one per track. This number is at least $`c_3e/r+1`$, since $`\rho/(80r)-c_3e/r=\frac3{400}c_6e/r\ge\frac32`$. By Lemma 4 $`B(p+q,r/8)\subset S`$. The disks $`D(p,10r)`$ are disjoint since the tracks have distance at least $`20r`$. In both cases $`|p-k_1|\le e+3\rho`$, so $`D(p,10r)\subset D(k_1,3e)`$ and $`|p+q-y|\le|p-k_1|+|q-q_1|\le4e`$. Finally discard surplus points. $`\square`$

## 5. Counting images

**Lemma 8.** Let $`(p,r)`$ with shift $`q`$ be one of the pairs of Proposition 7 at scale $`j`$, $`B''=B(p+q,r/8)`$, and $`k(p)`$ the number of stars in $`D(p,10r)`$. Then

```math
\int_{D(p,5r)\cap F^{-1}(B'')}|g|^2\,dA\le Cr^2\bigl(k(p)+1+j\bigr).
```

*Proof.* Let $`s=r/8`$, $`y''=p+q`$, and $`\Upsilon(\zeta)=|\zeta|^2`$ for $`|\zeta|\lt s`$, $`\Upsilon(\zeta)=s^2(1+\log(|\zeta|^2/s^2))`$ otherwise. Then $`\Upsilon\in C^{1,1}`$, $`\Upsilon_{\zeta\bar\zeta}=\mathbf 1_{|\zeta|\lt s}`$, $`|\Upsilon_\zeta|\le s`$, $`|\Upsilon_{\zeta\zeta}|\le1`$. Put $`\Phi=F-y''`$. As $`\partial F=1`$, $`\bar\partial F=\bar g`$, $`\partial\bar F=g`$, $`\bar\partial\bar F=1`$ and $`\partial\bar g=0`$ off the stars,

```math
\partial\bar\partial[\Upsilon(\Phi)]=\mathbf 1_{B''}(F)(1+|g|^2)+2\operatorname{Re}\bigl(\Upsilon_{\zeta\zeta}(\Phi)\bar g\bigr)-\pi s^2\sum_j\delta_{a_j}.
```

The point masses come from $`\Upsilon(\Phi)=-s^2\log|w-a_j|^2+O(1)`$ near $`a_j`$. Also $`\Upsilon_{\zeta\zeta}(\Phi)\bar g=\bar\partial[\Upsilon_\zeta(\Phi)]-\mathbf 1_{B''}(F)`$, without point masses since $`\Upsilon_\zeta(\infty)=0`$. Let $`\zeta_0`$ be a cutoff function, $`1`$ on $`D(p,5r)`$, supported in $`D(p,10r)`$, with $`|\nabla\zeta_0|\le C/r`$, $`|\nabla^2\zeta_0|\le C/r^2`$. Testing with $`\zeta_0`$,

```math
\int\zeta_0\mathbf 1_{B''}(F)(1+|g|^2)=\int\Upsilon(\Phi)\,\partial\bar\partial\zeta_0+\pi s^2\sum_j\zeta_0(a_j)+2\operatorname{Re}\int\Upsilon_\zeta(\Phi)\bar\partial\zeta_0+2\int\zeta_0\mathbf 1_{B''}(F).
```

The last three terms are at most $`Cr^2(k(p)+1)`$. By Jensen's inequality the first is at most

```math
C\int_{D(p,10r)}\Bigl(1+2\log^+\frac{|F-y''|}s\Bigr)\frac{s^2}{r^2}\,dA\le Cr^2\Bigl(1+\log\bigl(1+\tfrac1s\operatorname{avg}_{D(p,10r)}|F-y''|\bigr)\Bigr).
```

By Lemma 1 $`\int_{D(p,10r)}|F-y|\le\int_{D(k_1,3e)}|F-y|\le Ce^3`$, and $`|y-y''|\le4e`$. So the mean is at most $`C e(e/r)^2`$ and the logarithm is at most $`C(1+\log(e/r))\le C(1+j)`$. $`\square`$

**Lemma 9.** Let $`\mathcal T`$ be a finite set of $`N`$-good triples with sizes $`e_i`$ and disjoint disks $`Q_i=D(k_1^{(i)},3e_i)`$, $`N\ge N_2`$. Let $`k_i`$ be the number of stars in $`Q_i`$. Then $`k_i\ge N^{3\alpha}`$ for every $`i`$, and

```math
\log N\Bigl(\sum_ie_i\Bigr)^2\le C\,N\Delta .\tag{5.1}
```

*Proof.* Let $`\mathcal G`$ be the family of all pairs of Proposition 7 for all $`0\le j\le L_N`$ and all triples in a subset $`\mathcal T'\subset\mathcal T`$. For $`\gamma=(p,r)\in\mathcal G`$ let $`V_\gamma=V\cap D(p,5r)\cap F^{-1}(B(p+q,r/8))`$ and $`r_\gamma=r`$. The sets $`V_\gamma`$ lie in $`V\cap F^{-1}(S)`$ up to null sets. By the gain property

```math
c_0\sum_\gamma r_\gamma\le\sum_\gamma r_\gamma^{-1}\int_{V_\gamma}|g|=\int_{\bigcup V_\gamma}\Omega\,|g|\,dA,\qquad\Omega=\sum_\gamma r_\gamma^{-1}\mathbf 1_{V_\gamma}.
```

A point $`w`$ lies in $`V_\gamma`$ for at most one triple, and for each $`j`$ in at most one $`V_\gamma`$ of scale $`j`$. The $`r_j^{-1}`$ grow geometrically with ratio $`4`$. So $`\Omega(w)\le\frac43\max\{r_\gamma^{-1}:w\in V_\gamma\}`$ and $`\Omega^2\le2\sum_\gamma r_\gamma^{-2}\mathbf 1_{V_\gamma}`$. By Cauchy–Schwarz and Lemma 8

```math
c_0^2\Bigl(\sum_\gamma r_\gamma\Bigr)^2\le\Bigl|\bigcup_\gamma V_\gamma\Bigr|\cdot2\sum_\gamma r_\gamma^{-2}\int_{V_\gamma}|g|^2\le C\sum_{i\in\mathcal T'}\Lambda(Q_i)\cdot\sum_\gamma(k(p_\gamma)+1+L_N).
```

The left side is at least $`c(L_N+1)^2(\sum_{i\in\mathcal T'}e_i)^2`$. For fixed $`i,j`$ the disks $`D(p,10r)`$ are disjoint in $`Q_i`$ and there are at most $`Ce_i/r_j=C4^j`$ of them. So the last sum is at most $`\sum_i\bigl((L_N+1)k_i+C(L_N+1)4^{L_N}\bigr)\le C(L_N+1)\sum_i(k_i+N^\alpha)`$. Hence

```math
(L_N+1)\Bigl(\sum_{i\in\mathcal T'}e_i\Bigr)^2\le C\sum_{i\in\mathcal T'}\Lambda(Q_i)\cdot\sum_{i\in\mathcal T'}(k_i+N^\alpha).\tag{5.2}
```

With $`\mathcal T'=\{i\}`$ and $`\Lambda(Q_i)\le N^{-4\alpha}e_i^2`$ we get $`k_i+N^\alpha\ge c(L_N+1)N^{4\alpha}`$, so $`k_i\ge N^{3\alpha}`$ for large $`N`$. With $`\mathcal T'=\mathcal T`$, (1.2), $`\sum_i(k_i+N^\alpha)\le2\sum_ik_i\le2N`$ and $`L_N+1\ge\alpha\log_4N`$ we get (5.1). $`\square`$

The weights $`r_\gamma^{-1}`$ in this Cauchy–Schwarz step produce the logarithm. The sets $`V_\gamma`$ of different scales may overlap.

## 6. The good triples have large total size

**Proposition 10.** There is $`N_3`$ such that if $`N\ge N_3`$ and $`\Delta\le\sqrt{\log N/N}`$, there is a finite family of $`N`$-good triples with disjoint disks $`D(k_1^{(i)},3e_i)`$ and $`\sum_ie_i\ge c\,\Delta^{-1/2}`$.

*Proof.* For $`z\in O`$ let $`e_z\gt 0`$ be the largest size of a triple with $`|z-k_1|\le e`$. It is attained. Indeed the contact points of such triples stay in a bounded set. Their sources $`y`$ do too, since for $`|y|`$ large the inequality $`\tau_y(k_1)\le\tau_y(k_1+u)`$ with a vector $`u`$, $`\frac12\le|u|\le1`$, at an angle at most $`\pi/4`$ to $`y`$ and such that $`k_1+u`$ keeps a fixed distance from the stars, gives $`\frac{\sqrt2}4|y|\le y\cdot u\le\psi(k_1+u)-\psi(k_1)\le C(a,m)`$. As $`\psi`$ is continuous with values in $`(-\infty,\infty]`$, limits of such triples with sizes bounded below are again such triples. So the largest size is attained, and for the same reason $`\{z\in O:e_z\ge\varsigma\}`$ is relatively closed in $`O`$ for each $`\varsigma\gt 0`$. Fix a triple of size $`e_z`$ for each $`z`$, with first contact point $`k_z`$. Let $`\varsigma\gt 0`$ be a small parameter that may depend on the configuration, smaller than $`e_a`$ for every star $`a`$. From the triples for $`z\in O`$ with $`e_z\ge\varsigma`$ choose successively triples with $`e_i`$ at least half of the supremum of the sizes still available, such that the disks $`D(k_i,3e_i)`$ are disjoint ($`k_i=k_1^{(i)}`$). Sizes are bounded, $`O`$ is bounded and $`e_i\ge\varsigma/2`$, so the family is finite. If $`z\in O`$ and $`e_z\ge\varsigma`$, then $`D(k_z,3e_z)`$ meets some $`D(k_i,3e_i)`$ with $`e_z\le2e_i`$, so $`|z-k_i|\le4e_z+3e_i\le11e_i`$. In particular each star $`a`$ satisfies $`|a-k_i|\le11e_i`$ for some $`i`$ with $`e_i\ge e_a/2`$, so $`D(a,e_a/2)\subset D(k_i,12e_i)`$. The set $`O'`$ of points of $`O`$ outside all $`D(k_i,12e_i)`$ is contained in $`\{z\in O:e_z\lt \varsigma\}`$, whose area tends to $`0`$ as $`\varsigma\to0`$, and in the complement of the fixed disks $`D(a,e_a/2)`$, where $`|g|`$ is bounded. So for $`\varsigma`$ small

```math
\int_{O'}|g|\,dA\le\tfrac1{100}.\tag{6.1}
```

*Good and bad.* Let $`\mathcal B`$ be the set of indices whose triple is not $`N`$-good. By (1.2)

```math
\sum_{i\in\mathcal B}e_i^2\le N^{4\alpha}\cdot2\Delta\le2N^{1/4}\sqrt{\log N/N}=:\epsilon_N\to0 .\tag{6.2}
```

The bad disks may have a large sum of radii. We remove them from the field.

*Modified field.* Order $`\mathcal B`$ by decreasing $`e_i`$. Let $`\chi_i`$ be a cutoff function, $`1`$ on $`D(k_i,12e_i)`$, supported in $`D(k_i,24e_i)`$, $`0\le\chi_i\le1`$, $`|\nabla\chi_i|\le C/e_i`$. Put $`\hat\chi_i=\chi_i\prod_{j\lt i}(1-\chi_j)`$ and $`\chi_{\mathcal B}=\sum_i\hat\chi_i=1-\prod_i(1-\chi_i)`$. For a point $`w`$ and an integer $`l\ge0`$ the number of $`j\lt i`$, $`j\in\mathcal B`$, with $`2^le_i\le e_j\lt 2^{l+1}e_i`$ and $`w\in D(k_j,24e_j)`$ is bounded by an absolute constant, because the disks $`D(k_j,3e_j)`$ are disjoint. So

```math
|\nabla\hat\chi_i|\le\mathbf 1_{D(k_i,24e_i)}\Bigl(\frac C{e_i}+\sum_{l\ge0}\frac C{2^le_i}\Bigr)\le\frac C{e_i}\mathbf 1_{D(k_i,24e_i)}.
```

Let $`y_i`$ be the source of the triple and $`\gamma_i=\overline{k_i-y_i}`$. Then $`|G-\gamma_i|\le|F-y_i|+|w-k_i|`$, and Lemma 1 gives $`\int_{D(k_i,24e_i)}|G-\gamma_i|\le Ce_i^3`$. Define

```math
\tilde G=(1-\chi_{\mathcal B})G+\sum_{i\in\mathcal B}\hat\chi_i\gamma_i .
```

Then $`\nabla\tilde G=(1-\chi_{\mathcal B})\nabla G-\sum_i(G-\gamma_i)\nabla\hat\chi_i`$ in the sense of distributions, so

```math
\bar\partial\tilde G=\pi(1-\chi_{\mathcal B})\nu+\lambda,\qquad\partial\tilde G=-(1-\chi_{\mathcal B})g+\lambda',\qquad\int(|\lambda|+|\lambda'|)\,dA\le C\sum_{\mathcal B}e_i^2\le C\epsilon_N ,\tag{6.3}
```

the second formula off the stars. By Lemma 1 $`\int\chi_{\mathcal B}d\nu\le\sum_{\mathcal B}\nu(D(k_i,24e_i))\le C\epsilon_N`$. So

```math
\int(1-\chi_{\mathcal B})\,d\nu\ge1-C\epsilon_N .\tag{6.4}
```

*Growing disks.* A star outside all good disks $`D(k_i,12e_i)`$, $`i\notin\mathcal B`$, has a neighborhood where $`\chi_{\mathcal B}=1`$. So $`(1-\chi_{\mathcal B})\nu`$ is supported in the good disks, and by (6.4) there is a good disk. Start from the closed good disks $`\overline{D(k_i,12e_i)}`$. Merge intersecting disks into disks whose radius is the sum of the radii, and then increase all radii by a common factor $`\exp(t)`$, $`0\le t\le2`$, merging again at contacts. This is the usual ball construction (Serfaty, arXiv:1403.6860). At time $`t`$ we have finitely many disjoint disks with sum of radii $`R_0\exp(t)`$, $`R_0=12\sum_{i\notin\mathcal B}e_i`$, which contain all the good disks. The swept annuli are disjoint and their union $`U`$ is disjoint from the good disks and has $`|U|\le\pi\exp(4)R_0^2`$.

In $`U`$ the function $`\tilde G`$ is locally Lipschitz. Let $`D(d,\varrho)`$ be one of the disks at time $`t`$. For all but finitely many $`t`$, Stokes' theorem and integration by parts give

```math
2\pi\Bigl[\int_{D(d,\varrho)}(1-\chi_{\mathcal B})d\nu-\frac1\pi\int_{D(d,\varrho)}|\lambda|\Bigr]\le\Bigl|\oint_{|w-d|=\varrho}\tilde G\,dw\Bigr|=\Bigl|\oint(w-d)\,d\tilde G\Bigr|\le\varrho\oint(|\partial\tilde G|+|\bar\partial\tilde G|)\,|dw| .
```

Sum over the disks at time $`t`$, use (6.4), and integrate over $`t\in[0,2]`$. The radius grows by $`d\varrho=\varrho\,dt`$, so

```math
4\pi(1-C\epsilon_N)\le\int_U(|\partial\tilde G|+|\bar\partial\tilde G|)\,dA\le\int_{U}(1-\chi_{\mathcal B})|g|\,dA+C\epsilon_N .
```

Points of $`U`$ with $`\chi_{\mathcal B}\lt 1`$ are outside all disks $`D(k_i,12e_i)`$, good or bad. So they are in $`O'`$ or in $`O^c\subset\{|g|\le1\}`$. By (6.1) and (1.3), the critical set having area zero,

```math
4\pi(1-C\epsilon_N)\le\sqrt{\pi\exp(4)R_0^2\Delta}+3\pi+\tfrac1{100}+C\epsilon_N .
```

For large $`N`$ this gives $`R_0^2\Delta\ge c`$. $`\square`$

## 7. End of the proof

Let $`N`$ be large and take any configuration. If $`\Delta\gt \sqrt{\log N/N}`$ there is nothing to prove. Otherwise Proposition 10 gives $`N`$-good triples with disjoint disks and $`\sum e_i\ge c\Delta^{-1/2}`$ (so also $`\Delta\gt 0`$, since the sum is finite). By (5.1)

```math
c\,\frac{\log N}{\Delta}\le\log N\Bigl(\sum_ie_i\Bigr)^2\le CN\Delta ,
```

that is $`\Delta^2\ge c\log N/N`$. Taking the infimum over all configurations with $`N`$ masses gives $`D_N\ge c\sqrt{\log N/N}`$. $`\blacksquare`$

## 8. What is known, what is new, what stays open

Known before: the budget of Section 1, the bound $`D_N\ge c/\sqrt N`$ and the upper bound from the polygon (Zhang and Cui), the first moment bound (1.3) and growing disks applied to the level sets of $`|g|`$ (issue #14713), and the logarithm for poles on graphs with controlled Lipschitz constant, which includes all collinear lenses (issue #15393). In both issues the step from the shear budget to the deficit for general planar positions was open because of the sources in $`W`$.

New here: the triples and the dichotomy of Lemma 2, the comparison (3.1) that puts all sources near a good disk into $`S`$, the propagation Lemma 5 without a mass bound, the gain at every scale (Proposition 7), the weighted Cauchy–Schwarz step (Lemma 9), the removal of bad disks (Proposition 10), and hence the theorem for all positions and masses.

Open: the value of $`\liminf\sqrt{N/\log N}\,D_N`$, any explicit constant $`c`$ in the theorem, and whether polygons are asymptotically optimal.

## Appendix. Standard facts used above

**(A.1) Interior estimate.** If $`u\in L^1(D_2)`$ and $`\Delta u`$ is a finite measure on $`D_2`$, where $`D_s=D(0,s)`$, then $`\|\nabla u\|_{L^1(D_1)}\le C(\|u\|_{L^1(D_2)}+|\Delta u|(D_2))`$. The same holds for two fixed concentric disks of other radii.

*Proof.* Let $`\zeta`$ be a smooth cutoff function, $`1`$ on $`D_{3/2}`$, with compact support in $`D_2`$, and $`\mathcal E=\frac1{2\pi}\log|w|`$. Then $`\Delta(\zeta u)=\zeta\Delta u-u\Delta\zeta+2\operatorname{div}(u\nabla\zeta)`$ and $`\nabla(\zeta u)=\nabla\mathcal E*\Delta(\zeta u)`$. The kernel $`\nabla\mathcal E`$ is integrable on bounded sets, which bounds the first two terms in $`L^1(D_1)`$. In the third term we move the divergence to the kernel. The function $`\nabla\zeta`$ vanishes on $`D_{3/2}`$, so for $`w\in D_1`$ only values of $`\nabla^2\mathcal E`$ at distance at least $`\frac12`$ from its pole occur, and they are bounded. $`\square`$

**(A.2) Maximal function.** For a finite positive measure $`\sigma`$ on $`\mathbb C`$ let $`M\sigma(z)=\sup_{s\gt 0}\sigma(D(z,s))/s^2`$. Then $`|\{M\sigma\gt \lambda\}|\le C\sigma(\mathbb C)/\lambda`$.

*Proof.* Each $`z`$ in the set has a disk $`D(z,s)`$ with $`\sigma(D(z,s))\gt \lambda s^2`$, and these $`s`$ are bounded. By the Vitali covering lemma there are disjoint disks $`D(z_i,s_i)`$ of this kind such that the disks $`D(z_i,5s_i)`$ cover the set. So its area is at most $`25\pi\sum s_i^2\le25\pi\sigma(\mathbb C)/\lambda`$. $`\square`$

**(A.3) Truncated singular integrals.** For a finite measure $`\sigma`$ and $`\varepsilon\gt 0`$ let $`T_\varepsilon\sigma(z)=\int_{|a-z|\gt \varepsilon}(z-a)^{-2}d\sigma(a)`$. Then $`|\{|T_\varepsilon\sigma|\gt \lambda\}|\le C|\sigma|(\mathbb C)/\lambda`$ with $`C`$ independent of $`\varepsilon`$. If $`\sigma`$ is a finite sum of point masses, the same holds for the full sum $`\int(z-a)^{-2}d\sigma(a)`$.

*Proof.* This is Theorem 1.1 of Tolsa (arXiv:math/0002221) for Lebesgue measure on the plane: an operator with a Calderón–Zygmund kernel whose truncations are bounded in $`L^2`$ uniformly in $`\varepsilon`$ maps finite measures to weak $`L^1`$, uniformly in $`\varepsilon`$. The kernel $`(z-a)^{-2}`$ satisfies the size and smoothness conditions there. The truncations are uniformly bounded in $`L^2`$. Indeed the Fourier transform of $`z^{-2}\mathbf 1_{|z|\gt \varepsilon}`$ at a frequency of modulus $`p`$ has modulus $`2\pi\bigl|\int_{\varepsilon p}^\infty J_2(t)\,\frac{dt}t\bigr|`$ (with $`J_2`$ the Bessel function), and this is bounded because $`|J_2(t)|\le C\min(t^2,t^{-1/2})`$. For a finite sum of point masses and $`z`$ not one of the points, $`T_\varepsilon\sigma(z)`$ equals the full sum for all small $`\varepsilon`$, and Fatou's lemma for the indicator functions of $`\{|T_\varepsilon\sigma|\gt \lambda\}`$ gives the last statement. $`\square`$

**(A.4) Capacity of an arc.** Let $`\Gamma`$ be a compact connected set with more than one point and connected complement, and let $`\varphi`$ map $`\widehat{\mathbb C}\setminus\Gamma`$ conformally onto $`\{|\zeta|\gt 1\}\cup\{\infty\}`$ with $`\varphi(w)=w/\gamma+O(1)`$ at infinity, $`\gamma\gt 0`$. Then $`\operatorname{diam}\Gamma\le4\gamma`$.

*Proof.* Let $`\Psi=\varphi^{-1}`$, so $`\Psi(\zeta)=\gamma\zeta+O(1)`$ at infinity. Let $`a,b\in\Gamma`$ be different. The function $`h(\zeta)=\gamma/(\Psi(1/\zeta)-a)`$ is holomorphic and injective in the unit disk, with $`h(0)=0`$ and $`h'(0)=1`$. It omits the value $`\gamma/(b-a)`$, since $`\Psi`$ omits $`b`$. By the Koebe one-quarter theorem $`\gamma/|b-a|\ge\frac14`$. $`\square`$
