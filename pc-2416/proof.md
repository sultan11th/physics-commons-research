# Every family in an open set has infinitely many sinks on a parameter set of codimension below 1/2

## 0. Statement

For a smooth family $`f=(f_\pi)_{\pi\in P}`$ of self-maps of $`M`$ let $`Q(f)`$ be the set of parameters at which $`f_\pi`$ has infinitely many distinct attractors, each with a basin of positive volume.

**Theorem.** Let $`M`$ be a compact smooth surface, let $`P`$ be a compact smooth manifold of dimension $`d\ge 2`$, and let $`s\lt 2/3`$. There is a nonempty set $`U`$ of smooth families $`P\times M\to M`$, open in the $`C^2`$ topology (hence in the $`C^\infty`$ topology), such that **every** $`f\in U`$ satisfies

```math
\dim_H Q(f)\ \ge\ d-1+s .
```

The attractors are attracting periodic orbits.

With $`1/2\lt s\lt 2/3`$ this gives $`\dim_H Q(f)\gt d-1/2`$ for every $`f\in U`$, which is the property asked for. The codimension is at most $`1-s`$, which can be taken as close to $`1/3`$ as wished.

**Why $`d-\frac12`$ is the bar.** Berger and De Simoi (arXiv 1404.2308, Main Theorem) prove dimension at least $`\frac12`$ for generic one-parameter families of surface diffeomorphisms that unfold a dissipative homoclinic tangency. If a $`d`$-parameter family has such one-parameter slices for a set of positive measure of the other $`d-1`$ parameters, then slicing (as in Lemma 11, with every exponent below $`\frac12`$) gives $`d-\frac12`$. This comparison is not used in the proof.

**Idea.** A period-$`n`$ sink occupies a parameter window of length about $`D^{-2n}`$ divided by the speed at which the fold value moves with the parameter. An orbit that is first contracted to a point depending on the parameter and then expanded in a second direction has an exponentially large speed. For a fixed parameter the density of sinks does not change, but the windows are much shorter and much more numerous, which raises the dimension. The difficulty is that windows of different itineraries could coincide for a badly chosen perturbation. A second parameter $`q`$ makes the window curves of different itineraries cross transversally, for every perturbation. This is why $`d\ge2`$ is used.

**Conventions.** $`N\ge 5`$ is an integer, $`\lambda=4N`$, $`D=8N`$. So $`\lambda\ge20`$ and $`D=2\lambda`$. $`r\in(0,1)`$ and $`\varepsilon\in(0,1/1000]`$ are fixed later in the order $`N`$, $`r`$, $`\varepsilon`$. Put $`\lambda_\pm=\lambda\pm2\varepsilon`$ and $`D_\pm=D\pm2\varepsilon`$. $`C`$ is a constant that depends only on $`N`$, and $`C_a`$ is an absolute constant. Both may change from line to line. They never depend on $`\varepsilon`$, on the length of the orbit, on the itinerary, on the parameters, or on the family. $`O(x)`$ means a quantity of absolute value at most $`C_a x`$. $`\mathbb T=\mathbb R/\mathbb Z`$.

## 1. The model and the open set

Coordinates are $`(x,y)\in(-2,3)\times\mathbb T`$ for phase space and $`(p,q,\hat q)\in\mathbb T\times[0,1]\times[0,1]^{d-2}`$ for parameters. Let $`\xi_i=0.6+0.3\,i/N`$ and $`I_i=[\xi_i,\xi_i+0.2/N]`$ for $`i=0,\dots,N-1`$. The model maps are

* $`A(x,y)=(2x,\ p)`$ on $`K_A=[-\frac12,\frac12]\times\mathbb T`$,
* $`B_i(x,y)=(\frac12+D(x-\xi_i),\ \lambda y+i\,q)`$ on $`K_i=I_i\times\mathbb T`$,
* $`C(x,y)=(y-\frac12+(x-\frac32)^2,\ p)`$ on $`K_C=[\frac32-\frac1{20},\frac32+\frac1{20}]\times[\frac14,\frac34]`$.

The sets $`K_A,K_0,\dots,K_{N-1},K_C`$ are compact and pairwise disjoint, since $`I_i\subset[0.6,0.9]`$ and the gaps between the $`I_i`$ have length $`0.1/N`$. Let $`K`$ be their union. $`B_i`$ maps $`I_i`$ onto $`[0.5,2.1]`$ in the $`x`$ coordinate. All images lie in $`[-1,2.1]\times\mathbb T`$.

*Transfer to $`M`$ and $`P`$.* Let $`\iota(x,y)=\frac{x+3}{6}(\cos2\pi y,\sin2\pi y)`$. It embeds $`(-2,3)\times\mathbb T`$ into the open unit disc $`\mathbb B\subset\mathbb R^2`$. Identify $`\mathbb B`$ with a disc in a chart of $`M`$. Since $`d\ge2`$, the manifold $`\mathbb T\times[0,1]^{d-1}`$ embeds into a ball of $`\mathbb R^d`$, so we may identify it with a compact subset $`V`$ of a chart of $`P`$. The model is given by smooth formulas on a neighbourhood of $`K\times V`$, with values in $`\mathbb B`$. Multiply it, as an $`\mathbb R^2`$-valued map, by a smooth cutoff function with values in $`[0,1]`$ that equals 1 near $`K\times V`$. The product has values in $`\mathbb B`$ because $`\mathbb B`$ is star-shaped about 0. Extended by 0 it is a smooth family $`f^\circ:P\times M\to M`$ that coincides with the model near $`K\times V`$.

*The open set.* $`U=U_\varepsilon`$ is the set of smooth families $`f`$ such that for parameters in $`V`$ the set $`K`$ is mapped into the annulus $`(-2,3)\times\mathbb T`$, and there $`f=f^\circ+\varphi`$ in the coordinates above, where

```math
|\varphi|\lt \varepsilon,\quad \|D\varphi\|\lt \varepsilon,\quad\|D^2\varphi\|\lt \varepsilon\quad\text{on }K\times V .
```

Derivatives are taken in all variables $`(x,y,p,q,\hat q)`$, and $`\varphi`$ is $`\mathbb R^2`$-valued. $`U`$ contains $`f^\circ`$ and is open in the $`C^2`$ topology, because $`K\times V`$ is compact. Write $`\varphi=(\varphi^x,\varphi^y)`$. We fix $`f\in U`$ and also fix $`\hat q`$, and do not write $`\hat q`$ any more. All estimates are uniform in $`\hat q`$.

We use lifts $`y\in\mathbb R`$, $`p\in\mathbb R`$. Then $`\varphi`$ is 1-periodic in $`p`$, and 1-periodic in $`y`$ on $`K_A`$ and $`K_i`$. On $`K_C`$ we take $`y\in[\frac14,\frac34]`$.

## 2. Closed orbits with a given itinerary

For $`m'\ge1`$ let $`m=\lceil r m'\rceil+2`$ and $`n=1+m+m'`$. A word is $`w=(i_1,\dots,i_{m'})\in\{0,\dots,N-1\}^{m'}`$. Let $`F_0=C+\varphi`$, $`F_j=A+\varphi`$ for $`1\le j\le m`$, and $`F_{m+l}=B_{i_l}+\varphi`$ for $`1\le l\le m'`$. Write $`X_j=(x_j,y_j)`$.

**Lemma 1.** For every $`w`$, $`k\in\mathbb R`$, $`q\in[0,1]`$ and $`t\in[-\frac1{20},\frac1{20}]`$ there is exactly one solution $`(X_0,\dots,X_{n-1},p)`$, $`p\in\mathbb R`$, of

```math
X_{j+1}=F_j(X_j)\ (0\le j\le n-1),\qquad X_n:=X_0+(0,k),\qquad x_0=\tfrac32+t,
```

with $`|x_j|\le0.24`$ for $`1\le j\lt m`$, $`0.25\le x_m\le0.46`$, $`x_{m+l}\in I_{i_l}`$ for $`1\le l\le m'`$, and $`y_0\in[\frac14,\frac34]`$. It depends smoothly on $`(t,k,q,\hat q)`$. Its derivatives satisfy

| direction | $`\lvert\dot x_j\rvert`$, $`1\le j\lt n`$ | $`\lvert\dot y_j\rvert`$ | $`\lvert\dot p\rvert`$ |
|---|---|---|---|
| $`\partial_t`$ | $`\le\frac12`$ | $`\le1`$ | $`\le\frac23`$ |
| $`\partial_k`$ | $`\le\frac14`$ | $`\le\frac12`$, and $`\lvert\dot y_0\rvert\le\frac13`$ | $`\le\frac13`$ |
| $`\partial_q`$ | $`\le1.3`$ | $`\le2.6`$ | $`\le1.8`$ |

*Proof.* Write the system as a fixed point equation $`u=\Phi(u)`$ for $`u=(x_1,\dots,x_{n-1},y_0,\dots,y_{n-1},p)`$, where $`\varphi`$ is always evaluated at the point that is mapped:

1. $`y_0=\frac12+x_1-t^2-\varphi^x(X_0)`$,
2. $`y_1=p+\varphi^y(X_0)`$ and $`y_{j+1}=p+\varphi^y(X_j)`$ for $`1\le j\lt m`$,
3. $`p=y_{m+1}-\varphi^y(X_m)`$,
4. $`x_j=\frac12(x_{j+1}-\varphi^x(X_j))`$ for $`1\le j\le m`$,
5. $`x_{m+l}=\xi_{i_l}+\frac1D(x_{m+l+1}-\varphi^x(X_{m+l})-\frac12)`$ for $`1\le l\le m'`$, with $`x_n=\frac32+t`$,
6. $`y_{m+l}=\frac1\lambda(y_{m+l+1}-i_lq-\varphi^y(X_{m+l}))`$ for $`1\le l\le m'`$, with $`y_n=y_0+k`$.

*The box is mapped strictly into itself.* In (5) the value $`x_{m+l+1}`$ lies in $`[0.6,0.9]\cup[1.45,1.55]`$, so $`x_{m+l+1}-\varphi^x\in(0.5,2.1)`$ and $`x_{m+l}`$ is in the interior of $`I_{i_l}`$. In (4) $`x_{m+1}\in[0.6,0.9]`$ gives $`x_m\in(0.25,0.46)`$, then $`|x_{m-1}|\le\frac12(0.46+\varepsilon)\lt 0.24`$, and $`|x_j|\le\frac12(0.24+\varepsilon)\lt 0.24`$ for smaller $`j`$. In (1) $`|y_0-\frac12|\le0.24+\frac1{400}+\varepsilon\lt \frac14`$. The variables $`y_1,\dots,y_{n-1},p`$ range over $`\mathbb R`$.

*Contraction.* Use the norm

```math
\|u\|=\max\{|x_j|,\ \tfrac34|y_0|,\ \tfrac12|y_j|\,(1\le j\le m),\ |y_j|\,(m\lt j\lt n),\ \tfrac34|p|\}.
```

If $`\|\dot u\|\le1`$, then $`|(\dot x_j,\dot y_j,\dot p)|\le(1+4+\frac{16}9)^{1/2}\le3`$, so each $`\varphi`$ term changes by at most $`3\varepsilon`$. The six groups of equations give, in the weighted norm, at most

```math
\tfrac34(1+3\varepsilon),\quad\tfrac12(\tfrac43+3\varepsilon),\quad\tfrac34(1+3\varepsilon),\quad\tfrac12(1+3\varepsilon),\quad\tfrac1D(1+3\varepsilon),\quad\tfrac1\lambda(\tfrac43+3\varepsilon).
```

All are at most $`\frac45`$. The box is convex, so $`\Phi`$ is a contraction with constant $`\frac45`$. This gives existence and uniqueness. The fixed point is interior and $`I-D\Phi`$ is invertible, so the implicit function theorem gives smoothness.

*Derivatives.* $`\|\dot u\|\le5\|\dot\Phi\|`$, where $`\dot\Phi`$ is the explicit derivative in the chosen direction. For $`\partial_t`$ it is at most $`\max\{\frac34(\frac1{10}+\varepsilon),\frac12\varepsilon,\frac1D\}\le\frac1{10}`$. For $`\partial_k`$ it is at most $`\frac1\lambda\le\frac1{20}`$. For $`\partial_q`$ it is at most $`\max\{\frac1\lambda(N-1+\varepsilon),\varepsilon\}\le0.26`$. The table follows from the weights. $`\square`$

For integer $`k`$ the solution is a periodic orbit of $`f_{p,q}`$ on $`(-2,3)\times\mathbb T`$. Its minimal period is $`n`$, because $`X_0`$ is the only one of $`X_0,\dots,X_{n-1}`$ in $`K_C`$. Denote the last component by $`p_w(t,k,q)`$. Real values of $`k`$ are only used as a tool. By periodicity of $`\varphi`$ in $`p`$ and uniqueness,

```math
p_w(t,k+\lambda^{m'},q)=p_w(t,k,q)+1 . \tag{2.1}
```

Indeed, adding 1 to $`p`$ and to $`y_1,\dots,y_{m+1}`$, and $`\lambda^{l-1}`$ to $`y_{m+l}`$, gives the solution for $`k+\lambda^{m'}`$.

## 3. Cocycles along an orbit

Fix a solution from Lemma 1. $`DF_j`$ means the derivative in $`(x,y)`$ at $`X_j`$. Each entry of $`DF_j`$ differs from the entry of the model by at most $`\varepsilon`$, and so does each row and column in norm. Let $`e_x,e_y`$ be the unit vectors.

**Lemma 2.** Put $`\sigma_1=0`$ and let $`\sigma_{j+1}`$ be the slope of $`DF_j(1,\sigma_j)^T`$ for $`1\le j\lt n`$. Put $`\tau_n=0`$ and let $`(1,\tau_{j+1})DF_j`$ be proportional to $`(1,\tau_j)`$ for $`1\le j\lt n`$. Then $`|\sigma_j|\le\varepsilon`$ and $`|\tau_j|\le\varepsilon`$. With $`\eta_j=(-\sigma_j,1)`$ we have

```math
\eta_{j+1}DF_j=\theta_j\eta_j,\qquad(1,\tau_{j+1})DF_j=\alpha_j(1,\tau_j),
```

where $`|\theta_j|\le2\varepsilon`$, $`|\alpha_j-2|\le2\varepsilon`$ for $`j\le m`$, and $`|\theta_j-\lambda|\le2\varepsilon`$, $`|\alpha_j-D|\le2\varepsilon`$ for $`j\gt m`$.

*Proof.* Let $`|\sigma|\le\varepsilon`$. Then $`|(1,\sigma)|\le1.01`$. For $`j\le m`$ the new slope is at most $`1.01\varepsilon/(2-1.01\varepsilon)\le\varepsilon`$. For $`j\gt m`$ it is at most $`(\lambda\varepsilon+1.01\varepsilon)/(D-1.01\varepsilon)\le\varepsilon`$ because $`D=2\lambda\ge40`$. The same estimates hold for rows, so they bound $`\tau_j`$. The row $`\eta_{j+1}DF_j`$ annihilates $`(1,\sigma_j)^T`$, so it is a multiple of $`\eta_j`$, and the factor is $`\theta_j=\eta_{j+1}DF_je_y`$. The factor $`\alpha_j`$ is $`(1,\tau_{j+1})DF_je_x`$. The bounds follow from $`|\sigma_{j+1}|,|\tau_{j+1}|\le\varepsilon`$. $`\square`$

Let $`G=DF_{n-1}\cdots DF_1`$, $`a=\prod_{j=1}^{n-1}\alpha_j`$, $`\Theta=\prod_{j=1}^{n-1}\theta_j`$ and $`\mathcal M=Df^n(X_0)=G\,DF_0`$. Then

```math
a\ge D_-^{m'},\qquad a\le3^mD_+^{m'},\qquad|\Theta|\le(2\varepsilon)^m\lambda_+^{m'} .\tag{3.1}
```

**Lemma 3.** $`T:=\operatorname{Tr}\mathcal M=a\,h+R`$ with $`h=(1,\tau_1)DF_0(1,\sigma_n)^T`$ and $`R=\Theta\,e_y^TDF_0e_y`$. Also $`\det G=a\Theta`$. As functions of $`t`$,

```math
|h-2t|\le3\varepsilon,\quad|h'-2|\le\tfrac1{10},\quad|a'/a|\le2\varepsilon n,\quad|R|\le\varepsilon|\Theta|,\quad|R'|\le C_a\,n\,(2\varepsilon)^m\lambda_+^{m'} .
```

*Proof.* Every vector $`v`$ equals $`(1,\sigma_n)^T(e_x^Tv)+e_y(\eta_nv)`$. Apply this to the columns of $`G`$ and use $`e_x^TG=(1,\tau_n)G=a(1,\tau_1)`$ and $`\eta_nG=\Theta\eta_1=\Theta e_y^T`$. This gives $`G=(1,\sigma_n)^Ta(1,\tau_1)+e_y\Theta e_y^T`$, hence the formulas for $`\operatorname{Tr}(DF_0G)=T`$ and $`\det G`$. For the model $`DF_0`$ has rows $`(2t,1)`$ and $`(0,0)`$, so $`h=2t+\sigma_n+(1,\tau_1)D\varphi(1,\sigma_n)^T`$ and $`|h-2t|\le\varepsilon+1.01^2\varepsilon\le3\varepsilon`$.

Derivatives in $`t`$. By Lemma 1 $`|(\dot X_j,\dot p)|\le2`$, so for $`j\ge1`$ the entries of $`DF_j`$ have derivatives at most $`2\varepsilon`$, since the model parts are constant. The slope map $`\gamma(\sigma)=(\mu_3+\mu_4\sigma)/(\mu_1+\mu_2\sigma)`$ of a matrix with rows $`(\mu_1,\mu_2)`$ and $`(\mu_3,\mu_4)`$ has $`|\partial_\sigma\gamma|=|\det|/(\mu_1+\mu_2\sigma)^2`$. This is at most $`3\varepsilon/(2-1.01\varepsilon)^2`$ for $`j\le m`$ and at most $`((D+\varepsilon)(\lambda+\varepsilon)+\varepsilon^2)/D_-^2\le0.53`$ for $`j\gt m`$. The explicit dependence on the matrix contributes at most $`2\varepsilon`$. So $`|\sigma_{j+1}'|\le0.53|\sigma_j'|+2\varepsilon`$ and $`|\sigma_j'|\le5\varepsilon`$. In the same way $`|\tau_j'|\le5\varepsilon`$. Then $`|\alpha_j'|\le3\varepsilon`$ and $`\alpha_j\ge1.99`$, which gives $`|a'/a|\le2\varepsilon n`$. Also $`|\theta_j'|\le3\varepsilon`$. So $`|\Theta'|\le n\cdot3\varepsilon\cdot(2\varepsilon)^{m-1}\lambda_+^{m'}`$, where we used that removing one factor $`\theta_j`$ leaves at least $`m-1`$ factors of size at most $`2\varepsilon`$. Finally $`h'=2+\sigma_n'+\frac d{dt}[(1,\tau_1)D\varphi(1,\sigma_n)^T]`$ differs from 2 by at most $`5\varepsilon+2.1\varepsilon+\varepsilon\le\frac1{10}`$, and $`|R'|\le\varepsilon|\Theta'|+2\varepsilon|\Theta|`$. $`\square`$

**First conditions on $`\varepsilon`$.** We require

```math
(5\varepsilon)^r\le(4D)^{-4}. \tag{3.2}
```

Put $`\nu=(5\varepsilon)^{m-1}`$. Since $`m-1\ge rm'`$, (3.2) gives $`\nu\le(4D)^{-4m'}`$. As $`\lambda_+,D_+\le 4D/3`$ and $`3^m\le27\cdot3^{m'}`$, all of the quantities $`a|\Theta|`$, $`|R|`$, $`|R'|`$, $`n\lambda_+^{m'}\nu`$ and $`3^mD_+^{2m'}\nu`$ tend to 0 as $`m'\to\infty`$, uniformly in everything else. "For large $`m'`$" below means for $`m'\ge m'_0`$ with $`m_0'`$ depending only on $`N,r,\varepsilon`$, unless another dependence is stated.

**Lemma 4 (dependence of $`p`$ on $`k`$ and $`t`$).** Let $`\Pi=\prod_{j=m+1}^{n-1}\theta_j\in[\lambda_-^{m'},\lambda_+^{m'}]`$. For large $`m'`$:

```math
\tfrac12\Pi^{-1}\le\partial_kp_w\le\tfrac32\Pi^{-1},\qquad|\partial_tp_w|\le\Pi^{-1},\qquad\partial_tp_w\gt 0\text{ at }t=-\tfrac1{20},\quad\partial_tp_w\lt 0\text{ at }t=\tfrac1{20}.
```

*Proof.* Let a dot be the derivative in a direction with $`\dot q=0`$. Then $`\dot X_{j+1}=DF_j\dot X_j+\partial_pF_j\,\dot p`$. Put $`d_j=\eta_j\dot X_j`$. By Lemma 2, $`d_{j+1}=\theta_jd_j+\eta_{j+1}\partial_pF_j\,\dot p`$. For $`1\le j\le m`$ the vector $`\partial_pF_j`$ differs from $`e_y`$ by at most $`\varepsilon`$, so $`d_{j+1}=\theta_jd_j+(1+O(\varepsilon))\dot p`$. Also $`d_1=\dot y_1`$ and $`|\dot y_1|\le1`$. Hence $`d_{m+1}=(1+O(\varepsilon))\dot p+O((2\varepsilon)^m)`$. For $`j\gt m`$ the model does not depend on $`p`$, so $`d_{j+1}=\theta_jd_j+O(\varepsilon)\dot p`$. Dividing by the products of the $`\theta_j\ge\lambda_-`$ and summing a geometric series gives

```math
d_n=\Pi\,[(1+\kappa)\dot p+\kappa'],\qquad|\kappa|\le7\varepsilon,\quad|\kappa'|\le(2\varepsilon)^m .
```

For $`\kappa`$ one counts $`6\varepsilon`$ from the first part and $`2\varepsilon/(\lambda_--1)`$ from the second. Since $`d_n=\dot y_0+\dot k-\sigma_n\dot t`$,

```math
(1+\kappa)\dot p=\Pi^{-1}(\dot y_0+\dot k-\sigma_n\dot t)-\kappa' . \tag{3.3}
```

By (3.2) $`|\kappa'|\,\Pi\to0`$. For $`\dot k=1`$, $`\dot t=0`$ we have $`|\dot y_0|\le\frac13`$, and $`\frac23/(1+7\varepsilon)\gt \frac12`$, $`\frac43/(1-7\varepsilon)\lt \frac32`$. For $`\dot t=1`$, $`\dot k=0`$, equation (1) of Lemma 1 gives $`\dot y_0=\dot x_1-2t+O(\varepsilon)`$ with error at most $`2\varepsilon`$, and equation (4) gives $`|\dot x_j|\le\frac12(|\dot x_{j+1}|+2\varepsilon)`$, so $`|\dot x_1|\le2^{-m}+2\varepsilon`$. Hence $`|\dot y_0-\sigma_n+2t|\le2^{-m}+5\varepsilon\le0.02`$ for large $`m'`$. This gives the sign at $`t=\pm\frac1{20}`$ and the bound $`|\partial_tp_w|\le\Pi^{-1}`$. $`\square`$

## 4. Windows of sinks

Define

```math
P_w(k,q)=\max_{|t|\le1/20}p_w(t,k,q),\qquad\rho=\rho_{m'}=(N\lambda_-)^{-m'},\qquad\ell=\ell_{m'}=\frac{1}{48\cdot9^{m}\,D_+^{2m'}\lambda_+^{m'}} .
```

**Lemma 5 (window lemma).** For large $`m'`$, for all $`w`$, $`k\in\mathbb Z`$, $`q\in[0,1]`$, the interval $`[P_w(k,q)-\rho,P_w(k,q)]`$ contains a closed interval $`W_{w,k}(q)`$ of length at least $`\ell`$ such that for every $`p\in W_{w,k}(q)`$ the map $`f_{p,q}`$ has an attracting periodic orbit of minimal period $`n=1+m+m'`$.

*Proof.* *Step 1, $`T`$ is monotone where it is small.* If $`|T|\le2`$ then $`|ah|\le2+|R|`$, and by Lemma 3

```math
T'=ah'+\frac{a'}a\,ah+R'\in[1.9a-3\cdot2\varepsilon n-|R'|,\ 2.1a+3\cdot2\varepsilon n+|R'|]\subset[a,3a]
```

for large $`m'`$, since $`a\ge D_-^{m'}`$. At $`t=\pm\frac1{20}`$ we have $`\pm h\ge\frac1{10}-3\varepsilon\ge0.09`$, so $`T(-\frac1{20})\lt -2`$ and $`T(\frac1{20})\gt 2`$. Hence $`T`$ takes each value $`c\in[-2,2]`$ exactly once, and $`\{|T|\le2\}`$ is an interval on which $`T'\ge a`$.

*Step 2, the maximum.* By Lemma 4 the maximum of $`p=p_w(\cdot,k,q)`$ is attained at an interior point $`t_*`$ with $`p'(t_*)=0`$. Differentiating $`f^n_{p(t)}(X_0(t))=X_0(t)+(0,k)`$ gives

```math
(I-\mathcal M)\dot X_0=H\,\dot p,\qquad H=\partial_p(f_p^n)(X_0),\quad\dot X_0=(1,\dot y_0)^T .
```

Take the determinant of the matrix with this vector as first column and $`(I-\mathcal M)e_y`$ as second column. Since $`\det[\dot X_0,e_y]=1`$,

```math
\det(I-\mathcal M)=\dot p\,E,\qquad E=\det[H,\ e_y-\mathcal Me_y] . \tag{4.1}
```

So $`\det(I-\mathcal M)=0`$ at $`t_*`$, that is $`T(t_*)=1+\det\mathcal M`$. Here $`|\det\mathcal M|=|a\Theta\det DF_0|\le a|\Theta|\to0`$.

*Step 3, the window.* Let $`[t_-,t_+]=\{-\frac12\le T\le\frac12\}`$. By Step 1 $`t_+\lt t_*`$. On $`[t_-,t_*]`$ we have $`|T|\le2`$, so $`T'\ge a\ge D_-^{m'}`$ by Step 1 and (3.1), where $`a`$ and $`\Pi`$ depend on $`t`$ and the lower bound does not. Since $`T(t_*)-T(t_-)\le2`$ for large $`m'`$, this gives $`t_*-t_-\le2D_-^{-m'}`$. By Lemma 4 $`|\partial_tp_w|\le\Pi^{-1}\le\lambda_-^{-m'}`$ for every $`t`$. So for $`t\in[t_-,t_*]`$,

```math
0\le P_w(k,q)-p(t)\le2D_-^{-m'}\lambda_-^{-m'}\le\rho
```

for large $`m'`$, because $`D_-\gt N`$. On $`[t_-,t_+]`$ we have $`\det(I-\mathcal M)=1-T+\det\mathcal M\ge\frac14`$. By (4.1) $`\dot p`$ has no zero there, $`p`$ is strictly monotone, and $`W_{w,k}(q):=p([t_-,t_+])`$ is a closed interval. Its length is at least $`(t_+-t_-)\cdot\frac1{4\max|E|}\ge\frac1{3\max a}\cdot\frac1{4\max|E|}`$.

*Step 4, bound for $`E`$.* Let $`\hat F_j(X,p)=(F_j(X,p),p)`$ and $`\hat{\mathcal M}=D(\hat F_{n-1}\circ\cdots\circ\hat F_0)`$, a product of $`3\times3`$ matrices. Then $`\hat{\mathcal M}e_p=(H,1)`$ and $`\hat{\mathcal M}e_y=(\mathcal Me_y,0)`$. So $`|H|\le\|\hat{\mathcal M}\|`$, and $`|\det[H,\mathcal Me_y]|\le\|\Lambda^2\hat{\mathcal M}\|`$, because $`\det[H,\mathcal Me_y]`$ is a coordinate of $`\Lambda^2\hat{\mathcal M}(e_p\wedge e_y)`$. The norm of $`\Lambda^2`$ of a matrix is the product of its two largest singular values. A perturbation of norm at most $`\varepsilon`$ moves singular values by at most $`\varepsilon`$. The model matrices have singular values $`D,\lambda,1`$ for $`B_i`$, and $`2,\sqrt2,0`$ for $`A`$. For $`C`$ the matrix has rows $`(2t,1,0)`$, $`(0,0,1)`$, $`(0,0,1)`$ and singular values $`\sqrt2,\sqrt{1+4t^2}\le1.01`$ and 0. So both $`\|D\hat F_j\|`$ and $`\|\Lambda^2D\hat F_j\|`$ are at most $`(D+\varepsilon)(\lambda+\varepsilon)`$ for $`B`$, at most $`(2+\varepsilon)(\sqrt2+\varepsilon)\le3`$ for $`A`$, and at most $`2`$ for $`C`$. Hence $`|E|\le4\cdot3^m(D_+\lambda_+)^{m'}`$. With $`a\le3^mD_+^{m'}`$ the length of $`W_{w,k}(q)`$ is at least $`\ell`$.

*Step 5, sinks.* For $`p\in W_{w,k}(q)`$ the periodic point $`X_0`$ has $`|T|\le\frac12`$ and $`|\det\mathcal M|\le\frac14`$ for large $`m'`$. If an eigenvalue had modulus at least 1, the other one would have modulus at most $`\frac14`$ and $`|T|\ge\frac34`$, a contradiction. So the orbit is attracting. Its minimal period is $`n`$ by the remark after Lemma 1. $`\square`$

An attracting periodic orbit has an open basin. Since $`n`$ is strictly increasing in $`m'`$, orbits found for different $`m'`$ are different attractors. Therefore:

> (4.2) If for given $`q`$ the number $`p`$ lies in $`\bigcup_{w,k}W_{w,k}(q)`$ for infinitely many $`m'`$, then $`(p\bmod1,q)\in Q(f)`$.

## 5. Two orbits

Let $`S`$ and $`S'`$ be two solutions from Lemma 1 with the same $`m'`$, with data $`(w,t,k,q)`$ and $`(w',t',k',q')`$, such that $`w`$ and $`w'`$ have the same first $`i-1`$ digits, $`1\le i\le m'+1`$. For $`i=m'+1`$ this means $`w=w'`$. Let $`\delta`$ denote differences, $`\delta X_j=X_j-X_j'`$ and so on, and put $`\vartheta=|\delta p|+|\delta q|`$.

**Lemma 6.** For $`1\le l\le i`$: $`|\delta X_{m+l}|\le2D_-^{-(i-l)}+C\lambda_+^{l-1}(\vartheta+\nu)`$. Moreover $`\sum_{j=1}^m(2\varepsilon)^{m-j}|\delta X_j|\le C(D_-^{-(i-1)}+\vartheta+m\nu)`$.

*Proof.* For $`1\le j\lt m+i`$ both orbits use the same map $`F_j`$. By the mean value theorem on the convex domain of the lift, $`\delta X_{j+1}=\bar M_j\delta X_j+v_j\delta p+v_j'\delta q`$, where $`\bar M_j`$ is an average of matrices $`DF_j`$. So $`\bar M_j`$ satisfies the same entry bounds, and Lemma 2 applies to the sequence $`\bar M_j`$ with $`\bar\sigma_j,\bar\eta_j,\bar\theta_j`$. Put $`e_j=\bar\eta_j\delta X_j`$. Then $`e_1=\delta y_1`$, and $`|\delta y_1|\le\vartheta(1+\varepsilon)+\varepsilon`$ since $`|\delta X_0|\le1`$. For $`j\le m`$, $`|e_{j+1}|\le2\varepsilon|e_j|+(1+2\varepsilon)\vartheta`$, hence $`|e_j|\le2\vartheta+(2\varepsilon)^{j-1}`$ for $`j\le m+1`$. For $`j=m+l`$, $`l\lt i`$, we have $`|e_{j+1}|\le\lambda_+|e_j|+N\vartheta`$, hence

```math
|e_{m+l}|\le\lambda_+^{l-1}\Big(2\vartheta+(2\varepsilon)^m+\frac{N\vartheta}{\lambda_+-1}\Big)\le\lambda_+^{l-1}(3\vartheta+\nu).
```

Since $`\delta y_j=\bar\sigma_j\delta x_j+e_j`$, the first row gives for $`j=m+l`$, $`l\lt i`$, that $`|\delta x_j|\le D_-^{-1}(|\delta x_{j+1}|+\varepsilon|e_j|+(N\varepsilon+\varepsilon)\vartheta)`$. At $`l=i`$ we have $`|\delta x_{m+i}|\le1`$, both for $`i\le m'`$ and for $`i=m'+1`$. Iterating backward and using $`\lambda_+/D_-\le0.51`$,

```math
|\delta x_{m+l}|\le D_-^{-(i-l)}+C\varepsilon\,\lambda_+^{l-1}(\vartheta+\nu) .
```

Together with $`|\delta X_j|\le(1+\varepsilon)|\delta x_j|+|e_j|`$ this is the first claim. For $`j\le m`$ the first row has expansion at least $`2-2\varepsilon`$, so $`|\delta x_j|\le1.9^{-(m+1-j)}|\delta x_{m+1}|+4\vartheta+2\varepsilon(2\varepsilon)^{j-1}`$. With the bound for $`e_j`$ we get $`|\delta X_j|\le2|\delta x_{m+1}|+7\vartheta+2(2\varepsilon)^{j-1}`$. Multiply by $`(2\varepsilon)^{m-j}`$ and sum. The last term gives $`2m(2\varepsilon)^{m-1}\le2m\nu`$. $`\square`$

Now let a dot be $`\partial_q`$ at fixed $`(t,k)`$, for each of the two solutions. Let $`\Pi_i=\prod_{l=1}^{i-1}\theta_{m+l}`$, computed along $`S`$. So $`\Pi_1=1`$, $`\Pi_{m'+1}=\Pi`$ and $`\lambda_-^{i-1}\le\Pi_i\le\lambda_+^{i-1}`$.

**Lemma 7 (transversality).** There is $`\varepsilon_0(N)\gt 0`$ such that for $`\varepsilon\le\varepsilon_0(N)`$ and large $`m'`$ the following holds.

(a) For $`1\le i\le m'+1`$: $`\ \lambda\Pi_i|\delta\dot p|\le2N+C\,n\lambda_+^i(\vartheta+\nu)`$.

(b) Suppose $`i\le m'`$ and the $`i`$-th digits differ. Let $`g=\pm1`$ be the sign of $`i_i-i_i'`$, the difference of the $`i`$-th digits of $`w`$ and $`w'`$. If $`C\,n\lambda_+^i(\vartheta+\nu)\le\frac18`$, then $`\frac12\le-g\,\lambda\Pi_i\,\delta\dot p\le2N+1`$.

(c) If $`n\lambda_+^i(\vartheta+\nu)\le1`$, then $`\Pi_i(S)/\Pi_i(S')\in[e^{-1},e]`$.

*Proof.* *The linear recursion.* For $`1\le j\lt m+i`$, $`\dot X_{j+1}=DF_j\dot X_j+\partial_pF_j\dot p+\partial_qF_j`$ on both orbits. Subtract:

```math
\delta\dot X_{j+1}=DF_j(S)\,\delta\dot X_j+\partial_pF_j(S)\,\delta\dot p+s_j .
```

Here $`s_j`$ collects the differences of $`DF_j`$, $`\partial_pF_j`$ and $`\partial_qF_j`$ between $`S`$ and $`S'`$, applied to $`(\dot X_j',\dot p',1)`$. For the model maps these derivatives do not depend on the point, and the digit is the same on both orbits. So only $`\varphi`$ contributes, and $`|s_j|\le C_a\varepsilon(|\delta X_j|+\vartheta)`$ by the table in Lemma 1. Let $`d_j=\eta_j\delta\dot X_j`$ with $`\eta_j`$ from $`S`$. Then $`d_{j+1}=\theta_jd_j+\eta_{j+1}(\partial_pF_j\delta\dot p+s_j)`$ and $`|d_1|=|\delta\dot y_1|\le6`$. As in Lemma 4, and with Lemma 6,

```math
d_{m+1}=(1+O(\varepsilon))\delta\dot p+O\big(C\varepsilon\,(D_-^{-(i-1)}+\vartheta)\big)+O(C\,m\,\nu) .
```

For the steps $`j=m+l`$, $`1\le l\lt i`$, divide by $`\Pi_{l+1}`$ and sum:

```math
d_{m+i}=\Pi_id_{m+1}+\sum_{l=1}^{i-1}\frac{\Pi_i}{\Pi_{l+1}}\Big[O(\varepsilon)\delta\dot p+O(\varepsilon)(|\delta X_{m+l}|+\vartheta)\Big].
```

The $`\delta\dot p`$ terms add up to $`O(\varepsilon)\Pi_i\delta\dot p`$, because $`\Pi_{l+1}\ge\lambda_-^l`$. For the others use $`\Pi_i/\Pi_{l+1}\le\lambda_+^{i-1-l}`$ and Lemma 6. First $`\sum_l\lambda_+^{i-1-l}D_-^{-(i-l)}\le\sum_l(\lambda_+/D_-)^{i-l}\le2`$. This is the place where $`\lambda\lt D`$ is used. Second $`\sum_l\lambda_+^{i-1-l}\lambda_+^{l-1}(\vartheta+\nu)\le n\lambda_+^{i-1}(\vartheta+\nu)`$. The first term $`\Pi_id_{m+1}`$ contains $`\Pi_iD_-^{-(i-1)}\le1`$. Altogether

```math
|\Pi_i\delta\dot p-d_{m+i}|\le C\varepsilon(1+\Pi_i|\delta\dot p|)+C\,n\lambda_+^{i-1}(\vartheta+\nu) . \tag{5.1}
```

*The size of $`d_{m+i}`$.* We have $`d_{m+i}=\delta\dot y_{m+i}-\sigma_{m+i}\delta\dot x_{m+i}=\delta\dot y_{m+i}+O(\varepsilon)`$. Differentiating equation (6) of Lemma 1, $`\dot y_{m+l}=\lambda^{-1}(\dot y_{m+l+1}-i_l+O(\varepsilon))`$ with $`\dot y_n=\dot y_0`$. From equations (1) and (4), $`|\dot y_0|\le|\dot x_1|+O(\varepsilon)\le2^{1-m}+O(\varepsilon)`$. Hence for $`i\le m'`$

```math
-\lambda\,\delta\dot y_{m+i}=(i_i-i_i')+\sum_{h=i+1}^{m'}\lambda^{-(h-i)}(i_h-i_h')+O(\varepsilon)+O(2^{-m}) .
```

The sum has absolute value at most $`(N-1)/(\lambda-1)=(N-1)/(4N-1)\lt \frac14`$, and $`1\le|i_i-i_i'|\le N-1`$ when these digits differ. So $`-g\lambda d_{m+i}`$ lies in $`[\frac34-C\varepsilon-C_a2^{-m},\ N+C\varepsilon+C_a2^{-m}]`$. For $`i=m'+1`$ we have $`d_n=\delta\dot y_0`$ and $`\lambda|d_n|\le C(\varepsilon+2^{-m})`$.

*Conclusion.* Multiply (5.1) by $`\lambda`$. If $`\varepsilon\le\varepsilon_0(N)`$ and $`m'`$ is large, all terms with $`\varepsilon`$ and $`2^{-m}`$ together change the bounds by at most $`\frac1{16}`$ plus a relative error of at most $`\frac1{100}`$. The lower bound in (b) is then at least $`(\frac34-\frac1{16}-\frac18)/1.01\gt \frac12`$. This gives (a) and (b). In (a) the case of equal $`i`$-th digits is included, since then $`\lambda|\delta\dot y_{m+i}|\le\frac14+C\varepsilon+C_a2^{-m}`$.

*Part (c).* $`\theta_j`$ is a smooth function of the entries of $`DF_j`$ and of $`\sigma_{j+1}`$, so $`|\delta\theta_j|\le C_a\varepsilon(|\delta X_j|+\vartheta+|\delta\sigma_{j+1}|)`$ for $`j\gt m`$. As in Lemma 3, $`|\delta\sigma_{j+1}|\le0.53|\delta\sigma_j|+C_a\varepsilon(|\delta X_j|+\vartheta)`$, and $`|\delta\sigma_{m+1}|\le2\varepsilon`$. Summing over $`j=m+l`$, $`l\lt i`$, and using Lemma 6, $`|\log\Pi_i(S)-\log\Pi_i(S')|\le C\varepsilon(1+n\lambda_+^{i}(\vartheta+\nu))\le1`$ for $`\varepsilon\le\varepsilon_0(N)`$. $`\square`$

**Derivatives of $`P_w`$.** For fixed $`k`$ the function $`q\mapsto P_w(k,q)`$ is a maximum of smooth functions with derivatives at most 2 in absolute value. So it is Lipschitz with constant 2. Where it is differentiable, its derivative equals $`\partial_qp_w(t_*,k,q)`$ for each maximizer $`t_*`$, because $`P_w(k,\cdot)-p_w(t_*,k,\cdot)\ge0`$ vanishes at the given $`q`$. We always use the solution $`S_{w,k}(q)`$ with data $`(w,t_*,k,q)`$. Its parameter is $`p=P_w(k,q)`$. So Lemma 7 gives bounds for the derivatives of differences $`P_w(k,q)-P_{w'}(k',q)`$ at almost every $`q`$, with $`\vartheta=|P_w(k,q)-P_{w'}(k',q)|`$.

## 6. The enlarged windows fill a fixed share of every square

Put $`\omega=\log(\lambda_+/\lambda_-)`$. The last conditions on $`\varepsilon`$ are $`\varepsilon\le\varepsilon_0(N)`$ and $`\omega\le\frac1{100}\log N`$. Let $`E_{m'}\subset\mathbb R\times[0,1]`$ be the set of $`(p,q)`$ with $`|p-P_w(k,q)|\le\rho_{m'}`$ for some word $`w`$ of length $`m'`$ and some $`k\in\mathbb Z`$. It is closed, and by (2.1) it is 1-periodic in $`p`$.

**Proposition 8.** There is $`c=c(N)\gt 0`$ such that for every square $`B=I\times I'\subset\mathbb R\times[0,1]`$ with side at most 1 there is $`m_0'(B)`$ with $`|E_{m'}\cap B|\ge c|B|`$ for all $`m'\ge m'_0(B)`$.

*Proof.* Let $`g_{w,k}(q)=P_w(k+1,q)-P_w(k,q)`$. By Lemma 4

```math
g_-\le g_{w,k}(q)\le g_+,\qquad g_-=\tfrac12\lambda_+^{-m'},\quad g_+=\tfrac32\lambda_-^{-m'},\qquad g_+/g_-=3e^{\omega m'} .
```

Note $`\rho/g_-\to0`$ exponentially, because $`\omega\lt \log N`$. In particular $`2\rho\lt g_-/8`$ for large $`m'`$. Also $`n\lambda_+^{m'}(\rho+\nu)\to0`$. In this proof "large $`m'`$" may depend on $`B`$. The constant $`C`$ does not. Define

```math
\Psi(p,q)=\sum_w\sum_{k\in\mathbb Z}g_{w,k}(q)\,\mathbf 1\{|p-P_w(k,q)|\le\rho\}.
```

$`\Psi`$ vanishes outside $`E_{m'}`$, so the Cauchy-Schwarz inequality gives $`|E_{m'}\cap B|\ge(\int_B\Psi)^2/\int_B\Psi^2`$.

*First moment.* For fixed $`q`$ and $`w`$ the spacings $`g_{w,k}(q)`$ with $`[P_w(k,q)-\rho,P_w(k,q)+\rho]\subset I`$ add up to at least $`|I|-2\rho-2g_+\ge\frac12|I|`$. So $`\int_B\Psi\ge N^{m'}\cdot2\rho\cdot\frac12|B|=\rho N^{m'}|B|`$.

*Second moment, diagonal part $`w=w'`$.* Terms with $`k\ne k'`$ vanish because $`2\rho\lt g_-`$. The terms $`k=k'`$ give at most $`\sum_w2\rho\,g_+\int_{I'}\sum_kg_{w,k}\,dq\le2\rho N^{m'}g_+\cdot2|B|`$, where the sum is over $`k`$ with $`P_w(k,q)`$ within $`\rho`$ of $`I`$. Since $`\lambda_-^{-m'}=\rho N^{m'}`$, this is at most $`6\rho^2N^{2m'}|B|`$.

*Second moment, $`w\ne w'`$.* Let $`i\le m'`$ be the first digit at which they differ. There are at most $`N^{2m'-i+1}`$ ordered pairs with a given $`i`$. Fix such a pair, and $`k,k'\in\mathbb Z`$. Put $`\Delta(q)=P_w(k,q)-P_{w'}(k',q)`$ and $`J=J_{k,k'}=\{q\in I':|\Delta(q)|\le2\rho,\ \operatorname{dist}(P_w(k,q),I)\le\rho\}`$. The contribution of $`(k,k')`$ to $`\int_B\Psi^2`$ is at most $`2\rho\int_Jg_{w,k}g_{w',k'}dq`$. We bound

```math
\Sigma_{w,w'}=\sum_{k,k'}\int_{J_{k,k'}}g_{w,k}(q)\,g_{w',k'}(q)\,dq .
```

Lemma 7(b) says that $`\Delta'`$ has the constant sign $`-g`$ where $`|\Delta|`$ is small. If this sign is negative, reverse the orientation of the $`q`$-axis. So we may assume that $`\Delta'\gt 0`$ there, with the two-sided bounds of Lemma 7(b). By Lemma 7(b) with $`\vartheta=|\Delta|\lt 3\rho`$, $`\Delta'\ge1/(2\lambda\Pi_i)\gt 0`$ almost everywhere on the open set $`\{|\Delta|\lt 3\rho\}`$. A component of this set is therefore crossed from $`-3\rho`$ to $`3\rho`$, and after leaving it at the right end $`\Delta`$ cannot return to values below $`3\rho`$, because a return would enter a component at its left end with the value $`3\rho`$, whereas $`\Delta`$ increases on the component and stays below $`3\rho`$. So $`\{q\in I':|\Delta|\le2\rho\}`$ is an interval. We call this fact (i). For a given $`w`$ at most $`C/g_-`$ values of $`k`$ have a curve $`P_w(k,\cdot)`$ that comes within $`1`$ of $`I`$ over $`I'`$, since these curves vary by at most 2. We call this fact (ii).

*Case 1, $`i\le m'/4`$.* Let $`q_0\in J`$, let $`\Lambda=\Pi_i(S_{w,k}(q_0))\le\lambda_+^{m'/4}`$, $`g_0=g_{w,k}(q_0)`$, $`g_0'=g_{w',k'}(q_0)`$ and $`L=\lambda\Lambda g_0'/(8e(2N+1))`$. For $`|q-q_0|\le L`$ the solutions $`S_{w,k}(q)`$ and $`S_{w,k}(q_0)`$ have $`\vartheta\le3L`$, and $`n\lambda_+^{i}L\le C n\lambda_+^{m'/2}g_+\to0`$. So Lemma 7(c) gives $`\Pi_i(S_{w,k}(q))\in[e^{-1}\Lambda,e\Lambda]`$. As long as $`|\Delta|\le g_+`$, Lemma 7(b) applies, since $`n\lambda_+^{m'/4}(g_++\nu)\to0`$, and gives

```math
\frac1{2e\lambda\Lambda}\le\Delta'(q)\le\frac{e(2N+1)}{\lambda\Lambda} . \tag{6.1}
```

On $`[q_0,q_0+L]`$ this implies $`-2\rho+\frac{q-q_0}{2e\lambda\Lambda}\le\Delta(q)\le2\rho+\frac18g_0'\lt \frac12g_0'`$, and in particular the assumption $`|\Delta|\le g_+`$ persists. The spacings are almost constant on this scale: by Lemma 7(a) with $`w=w'`$, $`i=m'+1`$ and $`\vartheta\le g_+`$, for almost every $`q`$

```math
|g_{w,k}'(q)|\le C\,\frac{1+n\lambda_+^{m'+1}(g_++\nu)}{\lambda_-^{m'}}\le C\,n\,e^{2\omega m'}g_-,
```

and the same for $`w'`$. Since $`L\le C\lambda_+^{m'/4}g_+`$, both spacings change by a factor in $`[\frac12,2]`$ at most when $`|q-q_0|\le L`$. Also $`|J|\le4\rho\cdot2e\lambda\Lambda\le L`$ for large $`m'`$, by fact (i) and (6.1). So

```math
\int_Jg_{w,k}g_{w',k'}dq\le|J|\,2g_0\,2g_0'\le32e\,\lambda\Lambda\rho\,g_0g_0'\le C\rho\,L\,g_0 . \tag{6.2}
```

*Regular $`k'`$.* Suppose $`[q_0,q_0+L]\subset I'`$ for some $`q_0\in J`$. Let

```math
Z_{k'}=\{q\in I':P_{w'}(k',q)\le P_w(k,q)\lt P_{w'}(k'+1,q)\}.
```

For fixed $`k`$ these sets are disjoint for different $`k'`$. By the two-sided bound for $`\Delta`$ and $`g_{w',k'}(q)\ge\frac12g_0'`$, the set $`Z_{k'}`$ contains $`[q_0+4e\lambda\Lambda\rho,q_0+L]`$, which has length at least $`L/2`$. So the right side of (6.2) is at most $`C\rho\int_{Z_{k'}\cap[q_0,q_0+L]}g_{w,k}(q)dq`$. On this set $`P_w(k,q)`$ stays within $`\rho+2L`$ of $`I`$. Sum over $`k'`$ and then over $`k`$:

```math
\sum_{\text{regular}}\int_J\cdots\le C\rho\int_{I'}\sum_{k:\,\operatorname{dist}(P_w(k,q),I)\le\rho+2L_{\max}}g_{w,k}(q)\,dq\le C\rho\cdot2|I||I'| ,
```

since $`L_{\max}=C\lambda_+^{m'/4}g_+\to0`$.

*Exceptional $`k'`$.* Otherwise the right end point $`q_e`$ of $`I'`$ lies in $`[q_0,q_0+L]`$, so $`\Delta(q_e)\in[-2\rho,\frac12g_+]`$. For given $`k`$ this holds for at most $`g_+/g_-+2\le Ce^{\omega m'}`$ values of $`k'`$. Each contributes at most $`|J|g_+^2\le C\lambda_+^{m'/4}\rho g_+^2`$. By fact (ii) the total is at most $`C e^{\omega m'}\lambda_+^{m'/4}\rho\,g_+^2/g_-\le C\rho\,e^{3\omega m'}\lambda_+^{m'/4}\lambda_-^{-m'}`$, which is at most $`\rho|B|`$ for large $`m'`$. So $`\Sigma_{w,w'}\le C\rho|B|`$ in Case 1.

*Case 2, $`m'/4\lt i\le m'`$.* By fact (i) and Lemma 7(b), $`|J|\le4\rho\cdot2\lambda\lambda_+^{i-1}`$. Let $`u=\frac12g_-`$. Fix $`k`$ and let $`J_{k,k'}\neq\emptyset`$, $`q_0\in J_{k,k'}`$. Move to the right from $`q_0`$. $`\Delta`$ cannot fall below $`-2\rho`$, because $`\Delta'\gt 0`$ when $`|\Delta|\lt 3\rho`$. Either $`\Delta`$ reaches $`u`$ inside $`I'`$, or $`\Delta(q_e)\in[-2\rho,u)`$ at the right end point. The second alternative holds for at most 2 values of $`k'`$. In the first alternative the set $`\{q\in I':0\le\Delta(q)\lt u\}`$ has measure at least $`(u-2\rho)/\max|\Delta'|`$, where by Lemma 7(a) with $`\vartheta\le u`$

```math
|\Delta'|\le\frac{2N+Cn\lambda_+^i(u+\nu)}{\lambda\lambda_-^{i-1}}\le C\,n\,\lambda_-^{-(i-1)} .
```

These sets are disjoint for different $`k'`$, because $`u\lt g_-`$. So the number of $`k'`$ with $`J_{k,k'}\ne\emptyset`$ is at most $`C\,n\,\lambda_-^{-(i-1)}/g_-+2`$. With fact (ii),

```math
\Sigma_{w,w'}\le\frac C{g_-}\cdot\Big(\frac{C\,n}{\lambda_-^{i-1}g_-}+2\Big)\cdot C\rho\lambda_+^{i-1}g_+^2\le C\,n\,\rho\,e^{4\omega m'} .
```

Here we used $`g_+^2/g_-^2=9e^{2\omega m'}`$ (and $`n\ge1`$), $`\lambda_+^{i-1}/\lambda_-^{i-1}\le e^{\omega m'}`$ and $`\lambda_+^{i-1}g_+^2/g_-\le Ce^{2\omega m'}`$.

*Summation.* Case 1 pairs contribute at most $`N^{2m'}\cdot2\rho\cdot C\rho|B|`$. Case 2 pairs contribute at most

```math
\sum_{i\gt m'/4}N^{2m'-i+1}\cdot2\rho\cdot Cn\rho e^{4\omega m'}\le C\rho^2N^{2m'}\,n\,e^{4\omega m'}N^{-m'/4}\le\rho^2N^{2m'}|B|
```

for large $`m'`$, since $`4\omega\lt \frac14\log N`$. With the diagonal part, $`\int_B\Psi^2\le C\rho^2N^{2m'}|B|`$. So $`|E_{m'}\cap B|\ge(\rho N^{m'}|B|)^2/(C\rho^2N^{2m'}|B|)=|B|/C`$. $`\square`$

**Corollary 9.** For almost every $`q\in[0,1]`$, almost every $`p\in\mathbb R`$ satisfies $`(p,q)\in E_{m'}`$ for infinitely many $`m'`$.

*Proof.* Let $`A_j`$ be the complement of $`\bigcup_{m'\ge j}E_{m'}`$ in $`\mathbb R\times[0,1]`$. By Proposition 8 $`|A_j\cap B|\le(1-c)|B|`$ for every small square $`B`$. By the Lebesgue density theorem $`|A_j|=0`$. So $`\limsup E_{m'}`$ has full measure, and Fubini's theorem gives the claim. $`\square`$

## 7. Hausdorff dimension

Let

```math
s_*=s_*(N,r,\varepsilon)=\frac{\log N+\log\lambda_-}{2\log D_++\log\lambda_++r\log9} .
```

For $`\varepsilon\to0`$ and $`r\to0`$ it tends to $`\frac{\log N+\log4N}{2\log8N+\log4N}`$, and this tends to $`\frac23`$ as $`N\to\infty`$. For $`N=2^j`$ the value is $`\frac{2j+2}{3j+8}`$. Given $`s\lt \frac23`$ with $`s\gt 0`$ choose $`N`$, then $`r`$, then $`\varepsilon`$ (subject to the conditions above) such that $`s_*\gt s`$.

**Mass transference principle** (Beresnevich and Velani, arXiv math/0412141, Theorem 2, for dimension one and the function $`x^s`$). *Let $`B_i=B(c_i,r_i)`$ be balls in $`\mathbb R`$ with $`r_i\to0`$, $`0\lt s\lt 1`$. If $`\limsup B(c_i,r_i^s)`$ has full Lebesgue measure in every ball, then $`\mathcal H^s(B\cap\limsup B_i)=\mathcal H^s(B)=\infty`$ for every ball $`B`$.*

**Proposition 10.** For almost every $`q\in[0,1]`$, the set $`Q_q=\{p\in\mathbb T:(p,q)\in Q(f)\}`$ satisfies $`\mathcal H^s(Q_q)=\infty`$.

*Proof.* Take $`q`$ as in Corollary 9. For each large $`m'`$, each $`w`$, and each $`k\in\mathbb Z`$ with $`|P_w(k,q)|\le m'`$ let $`B_{w,k}\subset W_{w,k}(q)`$ be a closed interval of length exactly $`\ell_{m'}`$, and let $`c_{w,k}`$ be its centre. There are finitely many of them for each $`m'`$, so they form a sequence with radii tending to 0. Since $`m\le rm'+3`$ and $`s\lt s_*`$,

```math
\frac{(\ell_{m'}/2)^s}{\rho_{m'}}\ \ge\ c\,\Big(\frac{N\lambda_-}{(9^rD_+^2\lambda_+)^{s}}\Big)^{m'}\to\infty,\qquad c=(96\cdot9^3)^{-s} .
```

So for large $`m'`$ the ball $`B(c_{w,k},(\ell_{m'}/2)^s)`$ contains $`[P_w(k,q)-\rho,P_w(k,q)+\rho]`$, because $`c_{w,k}`$ is within $`\rho`$ of $`P_w(k,q)`$ by Lemma 5. By the choice of $`q`$ the limsup of the enlarged balls has full measure in $`\mathbb R`$. The mass transference principle gives $`\mathcal H^s([0,1]\cap\limsup B_{w,k})=\infty`$. By (4.2) every point of this limsup set projects into $`Q_q`$, and the projection $`[0,1)\to\mathbb T`$ is a local isometry. $`\square`$

**Lemma 11 (slices).** Let $`F\subset\mathbb T\times[0,1]^{d-1}`$ and suppose $`\mathcal H^s(F_v)\gt 0`$ for all $`v`$ in a set of positive measure in $`[0,1]^{d-1}`$, where $`F_v=\{p:(p,v)\in F\}`$. Then $`\dim_HF\ge d-1+s`$.

*Proof.* Suppose $`\mathcal H^{d-1+s}(F)=0`$. Given $`\delta,\kappa\gt 0`$ cover $`F`$ by closed sets $`U_i`$ of diameter $`r_i\le\delta`$ with $`\sum r_i^{d-1+s}\lt \kappa`$. For each $`v`$, $`\mathcal H^s_\delta(F_v)\le\sum_ir_i^s\mathbf 1\{v\in\operatorname{pr}U_i\}`$, and $`\operatorname{pr}U_i`$ has measure at most $`c_dr_i^{d-1}`$. So the upper integral of $`\mathcal H^s_\delta(F_v)`$ over $`v`$ is at most $`c_d\kappa`$. As $`\kappa`$ is arbitrary, $`\mathcal H^s_\delta(F_v)=0`$ for almost every $`v`$. Take $`\delta=1/j`$, $`j\to\infty`$. Then $`\mathcal H^s(F_v)=0`$ for almost every $`v`$, a contradiction. So $`\mathcal H^{d-1+s}(F)\gt 0`$. $`\square`$

**End of the proof of the Theorem.** Let $`f\in U`$. The estimates hold for every fixed $`\hat q\in[0,1]^{d-2}`$ with the same constants. So for every $`\hat q`$ and almost every $`q`$ we have $`\mathcal H^s(Q_{(q,\hat q)})=\infty`$. The functions $`P_w`$ are continuous in $`(k,q,\hat q)`$, so the limsup of the sets $`E_{m'}`$ in $`\mathbb R\times[0,1]^{d-1}`$ is a Borel set. The set of $`(q,\hat q)`$ whose slice of it has full measure is measurable, and by Fubini's theorem it has full measure in $`[0,1]^{d-1}`$. Lemma 11 gives $`\dim_H(Q(f)\cap V)\ge d-1+s`$, since the identification of $`\mathbb T\times[0,1]^{d-1}`$ with $`V`$ is bi-Lipschitz. $`\blacksquare`$

## 8. Remarks on scope

1. *What is used.* Only the $`C^2`$ size of $`\varphi`$ on $`K\times V`$ enters. No genericity, no density and no numerical step is used. The smallness of $`\varepsilon`$ depends on $`N`$ and $`r`$ through (3.2), $`\varepsilon_0(N)`$, and the condition on $`\omega`$.
2. *Numerical tests.* The program `verify.py` tests Lemmas 5 and 7 and Proposition 8 with $`N=5`$ or $`N=8`$, $`\varepsilon=10^{-3}`$ or $`\varepsilon=0`$, and hand-picked $`(m',m)`$. For $`\varepsilon=10^{-3}`$ condition (3.2) fails for every $`r\in(0,1)`$. So these tests lie outside the range of the proof. They are evidence for the mechanism and are not used in the proof.
3. *Role of the second parameter.* Without the term $`iq`$ the curves of two different words can stay together for special perturbations. Then the count of distinct windows is not controlled by this method. The case $`d=1`$ is not treated here. The question asks for the existence of some $`M`$ and $`P`$, so it is answered by any $`d\ge2`$.
4. *The maps are not invertible.* The question is about self-maps, so this is allowed. Diffeomorphisms are not treated.
5. *Limit of the method.* The bound proved for the codimension is $`1-s\gt 1/3`$. No upper bound for $`\dim_HQ(f)`$ is claimed.
