# The lifetime constant of the parabolic magnetic bottle: full proof

## 0. Statement

Notation of the problem: $`m\gt 1`$, $`q=\log m`$, $`h=q/(2\pi m)`$, $`b=h\sqrt{m-1}`$, $`B(x)=1+(x/h)^2`$. The process $`(x,\mu)`$ on $`|x|\lt b`$ solves

```math
dx=\mu\,dt,\qquad d\mu=\Big[-\mu-\frac{1-\mu^2}{2}\frac{B'(x)}{B(x)}\Big]dt+\sqrt{1-\mu^2}\,dW_t,
```

with the spherical diffusion at the poles, and $`T`$ is the first hit of $`|x|=b`$. The lifetime is $`\tau_m=1/\sup\{s\gt 0:\sup_{x,\mu}E_{x,\mu}e^{sT}\lt \infty\}`$. Put

```math
L=\log m=q,\quad \ell=\pi h=\frac{L}{2m},\quad r=\frac1{\sqrt m},\quad X=\frac xh,\quad y=\sqrt{\frac{1-\mu^2}{B}}\in[0,1],\quad H_m=2\log m-\log\log m+2\gamma,\quad \zeta_2=\frac{\pi^2}{6}.
```

**Theorem 1.** There are constants $`C,m_0`$ such that for all $`m\ge m_0`$

```math
\Big|\tau_m-\Big(H_m-2+\frac{2-\pi^2/6}{\log m}\Big)\Big|\le C\,\frac{\log\log m}{(\log m)^2}.
```

In particular $`\tau_m=2\log m-\log\log m+2\gamma-2+o(1)`$. The statement of the problem is true.

**Theorem 2.** Uniformly over all starting states with $`y\ge \sqrt{\ell}\,L^2`$,

```math
E_{x,\mu}T=H_m+2\log y-\frac{\pi^2}{6\log m}+O\big((\log m)^{-2}\big).
```

In particular the mean from $`x=\mu=0`$ (where $`y=1`$) is $`H_m+o(1)`$, larger than the lifetime by $`2+o(1)`$.

**Conventions.** $`C,c\gt 0`$ are absolute constants that may change from line to line. "For large $`m`$" means for all $`m\ge m_0`$ with an absolute $`m_0`$. The $`O(\cdot)`$ are uniform in everything not displayed. A quantity is *polynomially small* if it is $`O(m^{-c})`$ for some fixed $`c\gt 0`$. Powers of $`L`$ times a polynomially small quantity are polynomially small. $`E[Z\,1_A]`$ is the expectation of $`Z`$ on the event $`A`$. Two levels are used throughout:

```math
y_2=\sqrt\ell\,L^2,\qquad y_3=\sqrt\ell\,L^3,\qquad D=2\log(y_3/y_2)=2\log L .
```

Note $`y_3^2=L^7/(2m)`$, so $`r\ll y_2\lt y_3`$ and $`y_3`$ is polynomially small. Also $`2\log y_3=-L+7\log L-\log 2`$.

**Plan.** The process is cut at the hitting times of the levels $`y_2`$ and $`y_3`$. From $`y=y_3`$ to $`y=y_2`$ (outer leg) exponential moments are computed with explicit super- and subsolutions (Section 2). From $`y=y_2`$ to loss or $`y=y_3`$ (inner leg) the process is compared, on an event of overwhelming probability, with a planar Brownian motion that is tested once per clock time $`\ell`$ (Section 4). The planar problem is solved in Section 3. Section 5 puts the legs together.

## 1. Exact identities

**1.1 Ambient form.** Let $`e`$ be the unit vector along the field and $`v=(v_\perp,\mu)\in S^2`$ the direction, $`v_\perp\in\mathbb R^2`$. With a three-dimensional Brownian motion $`\beta=(\beta_\perp,\beta_3)`$ let

```math
dv=(I-vv^{T})\,d\beta-v\,dt-\frac{B'}{2B}(e-\mu v)\,dt,\qquad dx=\mu\,dt. \tag{1}
```

The first two terms are Stroock's Itô form of Brownian motion on $`S^2`$, whose generator is half the Laplacian of the sphere. Since $`\nabla_{S^2}\mu=e-\mu v`$, the last term is the drift of the problem. So (1) is the process of the problem. Its coefficients are smooth on $`|x|\le b`$, and $`|v|=1`$ is preserved. In particular $`d\mu=-\mu\,dt-\frac{B'}{2B}(1-\mu^2)dt+(e-\mu v)\cdot d\beta`$, and the last term has bracket $`(1-\mu^2)dt`$.

Let $`w_t=\int_0^t v\cdot d\beta`$. It is a one-dimensional Brownian motion, because $`|v|=1`$. Put $`u=v_\perp/\sqrt{B(x)}\in\mathbb R^2`$. Then $`|u|=y`$.

**Lemma 1.** $`du=B^{-1/2}\,d\beta_\perp-u\,(dw+dt)`$.

*Proof.* The perpendicular part of (1) is $`dv_\perp=d\beta_\perp-v_\perp dw-v_\perp dt+\frac{B'}{2B}\mu v_\perp dt`$. The factor $`B^{-1/2}`$ has finite variation and $`d(B^{-1/2})=-\frac12B^{-3/2}B'\mu\,dt`$. The product rule gives $`du=B^{-1/2}(d\beta_\perp-v_\perp dw-v_\perp dt)+\frac{B'}{2B}\mu u\,dt-\frac{B'}{2B}\mu u\,dt`$. $`\square`$

**1.2 Generator.** The generator is $`\mathcal L=\mathcal D+\mathcal S`$ with

```math
\mathcal D=\mu\partial_x-\frac{1-\mu^2}{2}\frac{B'}{B}\partial_\mu,\qquad \mathcal S=\frac{1-\mu^2}2\partial_\mu^2-\mu\partial_\mu .
```

We use $`1-\mu^2=By^2`$, $`X^2=B-1`$ and $`B'/(2B)=X/(hB)`$. Hence $`\mathcal DX=\mu/h`$, $`\mathcal D\mu=-y^2X/h`$, $`\mathcal DB=2X\mu/h`$, and

```math
\mathcal Dy=0,\qquad \partial_\mu y=-\frac{\mu}{By}.
```

For smooth $`g`$ on $`(0,1]`$ this gives

```math
\mathcal Lg(y)=\mathcal Sg(y)=\tfrac12\Big(\frac1B-y^2\Big)g''(y)+\Big(\frac1{2By}-y\Big)g'(y). \tag{2}
```

Indeed $`\frac{1-\mu^2}{2}(\partial_\mu y)^2=\frac{\mu^2}{2B}=\frac12(\frac1B-y^2)`$, and $`\partial_\mu^2y=-\frac1{By}-\frac{\mu^2}{B^2y^3}`$, so $`\frac{1-\mu^2}2\partial_\mu^2y-\mu\partial_\mu y=-\frac y2-\frac{\mu^2}{2By}+\frac{\mu^2}{By}=-\frac y2+\frac{1-By^2}{2By}=\frac1{2By}-y`$. Two special cases of (2):

```math
\mathcal L(2\log y)=-1,\qquad \mathcal L(1/y)=\frac1{2By^3}. \tag{3}
```

**1.3 The corrector.** For $`y\gt 0`$ define

```math
\Theta=-h\arctan\frac{X\mu}{1+yB}. \tag{4}
```

It is smooth in $`(x,v)`$ where $`y\gt 0`$, also at $`x=\mu=0`$, and $`|\Theta|\le \pi h/2`$.

**Lemma 2.** Where $`y\gt 0`$,

```math
\mathcal D\Theta=y-\frac1B,\qquad \partial_\mu\Theta=-\frac{hX}{yB(1+y)},\qquad \mathcal S\Theta=\frac{hX\mu}{2By(1+y)^2}, \tag{5}
```

and for smooth $`k`$ on $`(0,1]`$

```math
\mathcal L(\Theta k(y))=k(y)\Big(y-\frac1B\Big)+\Theta\,\mathcal Sk(y)+\frac{hX\mu}{B}\Big[\frac{k(y)}{2y(1+y)^2}+\frac{k'(y)}{1+y}\Big]. \tag{6}
```

*Proof.* Let $`Q=X\mu/(1+yB)`$. Since $`X^2\mu^2=(B-1)(1-By^2)=B-1-B^2y^2+By^2`$, we get $`(1+yB)^2+X^2\mu^2=B(1+y)^2`$, that is

```math
1+Q^2=\frac{B(1+y)^2}{(1+yB)^2}. \tag{7}
```

*Streaming part.* $`h\mathcal D(X\mu)=\mu^2-y^2X^2=1-2By^2+y^2`$ and $`h\mathcal D(yB)=2yX\mu`$. So

```math
h\,\mathcal D\arctan Q=\frac{(1+y^2-2By^2)(1+yB)-2y(B-1)(1-By^2)}{B(1+y)^2}.
```

The numerator expands to $`1+2y+y^2-yB-2By^2-By^3=(1+y)^2(1-yB)`$. So $`\mathcal D\Theta=-(1-yB)/B=y-1/B`$.

*Derivative in $`\mu`$.* $`\partial_\mu(yB)=-\mu/y`$, so $`\partial_\mu Q=X\,[1+yB+\mu^2/y]/(1+yB)^2`$. With (7) and $`\mu^2/y=1/y-By`$ this gives $`\partial_\mu\arctan Q=X(1+1/y)/(B(1+y)^2)=X/(yB(1+y))`$.

*Scattering part.* Differentiating once more, $`\partial_\mu^2\Theta=-\frac{hX}{B}\cdot\frac{-(1+2y)}{y^2(1+y)^2}\cdot\frac{-\mu}{By}=-\frac{hX\mu(1+2y)}{B^2y^3(1+y)^2}`$. Hence $`\mathcal S\Theta=-\frac{hX\mu(1+2y)}{2By(1+y)^2}+\frac{hX\mu}{yB(1+y)}=\frac{hX\mu}{2By(1+y)^2}`$.

*Product.* $`\mathcal D(\Theta k)=k\mathcal D\Theta`$ because $`\mathcal Dy=0`$. And $`\mathcal S(\Theta k)=\Theta\mathcal Sk+k\mathcal S\Theta+(1-\mu^2)\,\partial_\mu\Theta\ k'\,\partial_\mu y`$, where the last term equals $`By^2\cdot\frac{hX}{yB(1+y)}\cdot\frac{\mu}{By}k'=\frac{hX\mu}{B(1+y)}k'`$. $`\square`$

**1.4 The phase.** Where $`y\lt 1`$ we have $`\mu^2+X^2=B-By^2=B(1-y^2)\gt 0`$, and $`\psi`$ denotes a continuous version of $`\arg(\mu+iX)`$ along the path.

**Lemma 3.** Let $`ds=dt/B`$. While $`y\lt 1`$, $`d\psi=\frac1h\,ds+dN+\frac{X\mu}{(1-y^2)^2}\,ds`$, where $`N`$ is a continuous local martingale with $`d\langle N\rangle=\frac{y^2X^2}{(1-y^2)^2}\,ds`$. Moreover $`y^2X^2\le1`$.

*Proof.* $`\mathcal D\psi=\frac{\mu\,\mathcal DX-X\,\mathcal D\mu}{\mu^2+X^2}=\frac{\mu^2+y^2X^2}{hB(1-y^2)}=\frac1{hB}`$, since $`\mu^2+y^2X^2=1-By^2+By^2-y^2`$. Next $`\partial_\mu\psi=-\frac{X}{\mu^2+X^2}`$ and $`\partial^2_\mu\psi=\frac{2\mu X}{(\mu^2+X^2)^2}`$, so $`\mathcal S\psi=\frac{\mu X\,[(1-\mu^2)+\mu^2+X^2]}{(\mu^2+X^2)^2}=\frac{\mu XB}{B^2(1-y^2)^2}`$. The bracket rate per unit $`t`$ is $`(1-\mu^2)X^2/(\mu^2+X^2)^2=\frac{y^2X^2}{B(1-y^2)^2}`$. Finally $`y^2X^2\le y^2B=1-\mu^2\le1`$. $`\square`$

## 2. The outer leg

**2.1 The averaged eigenfunction.** For $`0\lt \lambda\le 1/5`$ let $`f=f_\lambda`$ be the solution, analytic near $`y=1`$, of

```math
\tfrac12\big(y(1-y)f'\big)'=-\lambda f,\qquad f(1)=1 . \tag{8}
```

It is the hypergeometric function $`{}_2F_1`$ with parameters $`-\nu,1+\nu`$ over $`1`$ and argument $`1-y`$, $`\nu(\nu+1)=2\lambda`$. It is analytic on $`0\lt y\lt 2`$. Integrating (8) from $`y`$ to $`1`$,

```math
f'(y)=\frac{2\lambda}{y}\bar f(y),\qquad \bar f(y)=\frac1{1-y}\int_y^1f=\int_0^1f(y+(1-y)a)\,da . \tag{9}
```

Here $`\bar f(1)=1`$. Put $`J=\bar f'`$. Differentiating under the integral, $`J(y)=\int_0^1(1-a)f'(y+(1-y)a)\,da`$.

**Lemma 4.** For $`0\lt \lambda\le1/5`$ and all $`y\in(0,1]`$:

(a) $`0\lt f'(y)\le2\lambda/y`$, $`1-2\lambda\log\frac1y\le f(y)\le1`$, $`1-2\lambda\le\bar f(y)\le1`$, $`0\le J(y)\le2\lambda(1+\log\frac1y)`$.

(b) Let $`k=\frac12(f''+f'/y)`$. Then $`k=\lambda J/y`$. If $`2\lambda\log(1/y)\le 3/5`$, then $`0\le k\le\lambda/y`$, $`|k'|\le2\lambda/y^2`$, $`|k''|\le5\lambda/y^3`$.

(c) With $`A=\lambda\int_0^1f`$,

```math
f(y)=A\Big(2\log y+M_\lambda+\epsilon_\lambda(y)\Big),\qquad M_\lambda=\frac1\lambda+2-4\lambda+O(\lambda^2),\qquad 0\le\epsilon_\lambda(y)\le C\lambda y\Big(1+\log\frac1y\Big).
```

*Proof.* (a) Let $`y_0`$ be the infimum of the $`t\in(0,1)`$ such that $`\bar f\gt 0`$ on $`[t,1]`$. On $`(y_0,1]`$ formula (9) gives $`f'\gt 0`$, so $`f\le1`$, $`\bar f\le1`$ and $`f'\le2\lambda/y`$. Integrating, $`f\ge1-2\lambda\log(1/y)`$. As $`\int_y^1\log(1/t)dt=1-y+y\log y\le1-y`$, this gives $`\bar f\ge1-2\lambda\ge3/5`$ on $`(y_0,1]`$. If $`y_0\gt 0`$, continuity would give $`\bar f(y_0)\ge3/5`$, a contradiction with the choice of $`y_0`$. So $`y_0=0`$. For $`J`$: $`0\le J\le2\lambda\int_0^1\frac{da}{y+(1-y)a}=2\lambda\frac{\log(1/y)}{1-y}\le2\lambda(1+\log\frac1y)`$. The last step is equivalent to $`y\log(1/y)\le1-y`$. At $`y=1`$ the bound is read as $`J(1)\le 2\lambda`$, by continuity.

(b) From (9), $`f''=2\lambda(J/y-\bar f/y^2)`$, and so $`f''+f'/y=2\lambda J/y`$. Let $`2\lambda\log(1/y)\le3/5`$. The same holds at every $`t\in[y,1]`$. By (a), $`0\le J(t)\le\frac25+\frac35=1`$. So $`k\le\lambda/y`$. Next $`|f''(t)|\le\frac{2\lambda}{t^2}\max(tJ,\bar f)\le2\lambda/t^2`$, being a difference of nonnegative numbers. Therefore

```math
|J'(y)|=\Big|\int_0^1(1-a)^2f''(y+(1-y)a)\,da\Big|\le2\lambda\int_0^1\frac{da}{(y+(1-y)a)^2}=\frac{2\lambda}{y}.
```

Differentiating $`f''`$, $`f'''=2\lambda(J'/t-2J/t^2+2\bar f/t^3)`$. Here $`|2\bar f/t^3-2J/t^2|\le2/t^3`$, so $`|f'''(t)|\le2\lambda(2\lambda+2)/t^3\le5\lambda/t^3`$. So $`|J''(y)|\le\int_0^1\frac{5\lambda\,da}{(y+(1-y)a)^3}=5\lambda\frac{1+y}{2y^2}\le\frac{5\lambda}{y^2}`$. Finally $`k'=\lambda(J'/y-J/y^2)`$ gives $`|k'|\le\lambda(2\lambda+1)/y^2\le2\lambda/y^2`$, and $`k''=\lambda(J''/y-2J'/y^2+2J/y^3)`$ gives $`|k''|\le\lambda(5\lambda+4\lambda+2)/y^3\le5\lambda/y^3`$.

(c) Let $`E(t)=f'(t)-2A/t=\frac{2\lambda}t(\bar f(t)-\bar f(0))`$, where $`\bar f(0)=\int_0^1f`$. By (a), $`0\le E(t)\le\frac{2\lambda}t\int_0^tJ\le4\lambda^2(2+\log\frac1t)`$. So $`E`$ is integrable and $`f(y)=1-\int_y^1f'=2A\log y+\big(1-\int_0^1E\big)+\int_0^yE`$. This is the claimed form with $`M_\lambda=(1-\int_0^1E)/A`$ and $`\epsilon_\lambda(y)=\frac1A\int_0^yE`$. Since $`A\ge\lambda(1-2\lambda)\ge\frac35\lambda`$, the bound on $`\epsilon_\lambda`$ follows. It remains to expand $`M_\lambda`$. By (9) and (a), $`|f'(t)-2\lambda/t|\le4\lambda^2/t`$, so $`f(t)=1+2\lambda\log t+O(\lambda^2\log\frac1t)`$, and averaging over $`[t,1]`$,

```math
\bar f(t)=1-2\lambda-2\lambda\frac{t\log t}{1-t}+O(\lambda^2).
```

With $`\int_0^1\frac{t\log t}{1-t}dt=-\sum_{n\ge2}n^{-2}=1-\zeta_2`$ we get $`\int_0^1\bar f=1-4\lambda+2\lambda\zeta_2+O(\lambda^2)`$. Integration by parts and (9) give $`\int_0^1f=1-\int_0^1tf'(t)dt=1-2\lambda\int_0^1\bar f=1-2\lambda+8\lambda^2-4\zeta_2\lambda^2+O(\lambda^3)`$.
For $`\int_0^1E`$ an error $`O(\lambda^3)`$ is needed. We have $`E(t)=\frac{2\lambda}{t}\int_0^tJ`$ and $`J(s)=\int_0^1(1-a)f'(s+(1-s)a)da=2\lambda j(s)+O(\lambda^2(1+\log\frac1s))`$, where $`j(s)=\int_0^1\frac{1-a}{s+(1-s)a}da`$ is the derivative of $`-\frac{s\log s}{1-s}`$. So $`E(t)=-4\lambda^2\frac{\log t}{1-t}+O(\lambda^3(1+\log\frac1t))`$ and $`\int_0^1E=4\zeta_2\lambda^2+O(\lambda^3)`$, because $`\int_0^1\frac{-\log t}{1-t}dt=\zeta_2`$. Therefore

```math
M_\lambda=\frac{1-4\zeta_2\lambda^2+O(\lambda^3)}{\lambda(1-2\lambda+8\lambda^2-4\zeta_2\lambda^2+O(\lambda^3))}=\frac1\lambda\big(1+2\lambda-4\lambda^2+O(\lambda^3)\big).\qquad\square
```

**2.2 Super- and subsolutions.** Let $`0\lt \lambda\le1/5`$ and $`2\lambda\log(1/y_2)\le3/5`$. Put

```math
F^{\mp}=f_\lambda(y)+\Theta\,k(y)\mp\frac{16h\lambda}{y}.
```

**Lemma 5.** On $`\{y\ge y_2\}`$ we have $`|F^\mp-f_\lambda|\le18h\lambda/y`$, and for large $`m`$, with $`\kappa=30h/y_2`$,

```math
\mathcal LF^-\le-(1-\kappa)\lambda F^-,\qquad \mathcal LF^+\ge-(1+\kappa)\lambda F^+ .
```

*Proof.* The first bound is $`\frac{\pi}{2}h\frac\lambda y+\frac{16h\lambda}y\le\frac{18h\lambda}{y}`$. By (2) and the definition of $`k`$, $`\mathcal Lf=\frac1Bk-\frac{y^2}2f''-yf'`$. So by (6)

```math
\mathcal L(f+\Theta k)=yk-\frac{y^2}2f''-yf'+R=\tfrac12\big(y(1-y)f'\big)'+R=-\lambda f+R,
```

where $`R`$ is the sum of the last two terms of (6). We bound $`R`$. Since $`1/B\ge y^2`$, Lemma 4(b) and (2) give

```math
|\mathcal Sk|\le\frac{5\lambda}{2By^3}+\frac{\lambda}{By^3}+\frac{2\lambda}{y}\le\frac{7\lambda}{2By^3}+\frac{2\lambda}y .
```

Since $`|X|\le\sqrt B\le1/y`$ and $`|\mu|\le1`$, the bracket term of (6) is at most $`\frac{h|X|}B\big(\frac\lambda{2y^2}+\frac{2\lambda}{y^2}\big)\le\frac{5h\lambda}{2By^3}`$. With $`|\Theta|\le\pi h/2`$,

```math
|R|\le h\lambda\Big[\frac{7\pi/4+5/2}{By^3}+\frac\pi y\Big]\le\frac{8h\lambda}{By^3}+\frac{8h\lambda}y .
```

By (3), $`\mathcal L(\mp16h\lambda/y)=\mp8h\lambda/(By^3)`$. Therefore $`\mathcal LF^-\le-\lambda f+8h\lambda/y`$ and $`\mathcal LF^+\ge-\lambda f-8h\lambda/y`$. By Lemma 4(a), $`f\ge2/5`$ on $`\{y\ge y_2\}`$, and $`\kappa`$ is polynomially small. For the first claim we need $`f-8h/y\ge(1-\kappa)F^-`$. As $`F^-\le f`$ because $`\frac\pi2\lt 16`$, it is enough that $`\kappa f\ge8h/y`$, which holds since $`\kappa f\ge12h/y_2`$. For the second we need $`f+8h/y\le(1+\kappa)F^+`$. As $`F^+\ge f`$, it is enough that $`\kappa f\ge8h/y`$. $`\square`$

**Lemma 6.** Let $`\sigma`$ be the first time with $`y=y_2`$, and let $`\frac1{4L}\le\lambda\le\frac{11}{20L}`$. For large $`m`$ the process started with $`y\ge y_2`$ does not leave the bottle before $`\sigma`$, $`E e^{\lambda\sigma}\le4`$ for every such start, and uniformly over the starts with $`y=y_3`$

```math
E e^{\lambda\sigma}=\Big[1-\frac{D}{\frac1\lambda+2-4\lambda+2\log y_3+O(L^{-2})}\Big]^{-1}.
```

*Proof.* Loss at $`|x|=b`$ needs $`y=\sqrt{(1-\mu^2)/m}\le r\lt y_2`$. For large $`m`$, $`\log(1/y_2)=\frac12(L-5\log L+\log2)\le\frac L2`$, so $`2\lambda'\log(1/y_2)\le\frac35`$ for all $`\lambda'\le\frac3{5L}`$. The functions $`F^\mp`$ are smooth in $`(x,v)`$ in a neighbourhood of $`\{y\ge y_2,|x|\le b\}`$.

*Upper bound.* Let $`\lambda'=\lambda/(1-\kappa)`$ and $`F^-`$ be built with $`\lambda'`$. By Lemma 5, $`e^{\lambda t}F^-`$ is a supermartingale up to $`\sigma`$, and it is positive. By Fatou $`E[e^{\lambda\sigma}1_{\sigma\lt \infty}]\min_{y=y_2}F^-\le F^-(\text{start})`$. With $`\frac25\le f\le1`$ this is at most $`4`$ (in fact at most $`1.01\cdot2.6`$). Also $`E e^{\lambda(\sigma\wedge t)}F^-\le F^-(\text{start})`$ shows $`P(\sigma\gt t)\to0`$. From $`y=y_3`$ we get $`E e^{\lambda\sigma}\le\frac{f_{\lambda'}(y_3)}{f_{\lambda'}(y_2)}(1+O(m^{-c}))`$.

*Lower bound.* Let $`\lambda''=\lambda/(1+\kappa)`$ and $`F^+`$ be built with $`\lambda''`$. It is bounded, and $`e^{\lambda t}F^+`$ is a submartingale on bounded time intervals up to $`\sigma`$. So $`F^+(\text{start})\le E[e^{\lambda\sigma}F^+(\sigma)1_{\sigma\le t}]+2e^{\lambda t}P(\sigma\gt t)`$. The upper bound argument applies to every exponent up to $`\lambda_1=\frac{23}{40L}`$, because $`\lambda_1/(1-\kappa)\le\frac3{5L}`$ for large $`m`$. So $`E e^{\lambda_1\sigma}\le4`$. As $`\lambda\le\frac{22}{40L}\lt \lambda_1`$, $`e^{\lambda t}P(\sigma\gt t)\le4e^{-(\lambda_1-\lambda)t}\to0`$. Hence $`E e^{\lambda\sigma}\ge\frac{f_{\lambda''}(y_3)}{f_{\lambda''}(y_2)}(1-O(m^{-c}))`$.

*Value.* By Lemma 4(c), for $`\lambda_*\in\{\lambda',\lambda''\}`$,

```math
\frac{f_{\lambda_*}(y_2)}{f_{\lambda_*}(y_3)}=1-\frac{D+\epsilon(y_3)-\epsilon(y_2)}{2\log y_3+M_{\lambda_*}+\epsilon(y_3)},
```

where the $`\epsilon`$ terms are polynomially small and $`M_{\lambda_*}=\frac1\lambda+2-4\lambda+O(L^{-2})`$, since $`|\frac1{\lambda_*}-\frac1\lambda|\le C\kappa L`$. The denominator equals $`f_{\lambda_*}(y_3)/A`$. Since $`\frac25\le f\le1`$ and $`\frac35\lambda_*\le A\le\lambda_*`$, it lies between $`\frac2{5\lambda_*}\ge cL`$ and $`\frac5{3\lambda_*}\le7L`$. A relative error $`O(m^{-c})`$ in the ratio, or in $`D\ge1`$, therefore changes the denominator by a polynomially small amount only. $`\square`$

## 3. The planar problem

Let $`U`$ be a planar Brownian motion, with variance $`t`$ per coordinate at clock $`t`$, started at $`u_0`$ with $`|u_0|=y_2`$. Let $`\theta\in(0,1]`$. *Checks* take place at the clock times $`s_k=(\theta+k-1)\ell`$, $`k\ge1`$. For $`\rho\gt 0`$ and $`R\gt y_2`$ let $`\hat p(\rho,R)=\hat p(\rho,R,u_0,\theta)`$ be the probability that some check with $`|U_{s_k}|\lt \rho`$ occurs before $`|U|`$ hits $`R`$.

**Lemma 7.** For $`z\gt 0`$, $`\theta\in(0,1]`$ let $`G_z(t)=e^{-z/t}/t`$ and $`g(z,\theta)=\sum_{n\ge0}\big[\frac1{n+1}-G_z(n+\theta)\big]`$. Then

```math
|g(z,\theta)-\log z-2\gamma|\le\frac4{ez},\qquad \zeta_2z-\tfrac12\zeta(3)z^2\le g(z,1)\le\zeta_2z .
```

*Proof.* $`G_z`$ increases on $`(0,z]`$ from $`0`$ to $`1/(ez)`$ and then decreases to $`0`$. Its total variation is $`V=2/(ez)`$. The intervals $`[n+\theta,n+1]`$ are disjoint, so $`|g(z,\theta)-g(z,1)|=|\sum_n(G_z(n+1)-G_z(n+\theta))|\le V`$. Next $`\big|\sum_{n=1}^NG_z(n)-\int_0^NG_z\big|\le V`$, and $`\int_0^NG_z=\int_{z/N}^\infty e^{-a}\frac{da}a=\log\frac Nz-\gamma+o(1)`$ as $`N\to\infty`$. With $`\sum_{n\le N}\frac1n=\log N+\gamma+o(1)`$ this gives $`|g(z,1)-\log z-2\gamma|\le V`$. For the second claim use $`a-\frac{a^2}2\le1-e^{-a}\le a`$ with $`a=z/n`$ in $`g(z,1)=\sum_{n\ge1}\frac{1-e^{-z/n}}n`$. $`\square`$

**Lemma 8.** Let $`\delta=m^{-1/5}`$. For $`\rho=r(1\pm\delta)`$ and $`R=y_3(1\pm\delta)`$, uniformly in $`u_0`$ and $`\theta`$,

```math
\hat p(\rho,R)=\frac{D+O(L^{-4})}{H_m+2\log y_3-\zeta_2/L+O(L^{-2})}.
```

*Proof.* Let $`\varepsilon=\rho^2/(2\ell)`$. As $`2\ell/r^2=2\ell m=L`$, $`\varepsilon=\frac1L(1\pm\delta)^2`$. On the disc $`\{|v|\lt \rho\}`$ put

```math
\varsigma(v)=1+\zeta_2\varepsilon^2\Big(\frac{|v|^2}{\rho^2}-\frac12\Big).
```

It is positive for large $`m`$ and its average over the disc is $`1`$. Write $`\langle\cdot\rangle_v`$ for the average over the disc. For $`s\in(0,\ell]`$ and $`n\ge0`$ let $`a_n(u,s)=\int_{|v|\lt \rho}\varsigma(v)\frac{e^{-|u-v|^2/(2(s+n\ell))}}{2\pi(s+n\ell)}dv`$, and

```math
W(u,s)=\sum_{n\ge0}\big[a_n(0,\ell)-a_n(u,s)\big].
```

For $`n\ge1`$ the terms are $`O_m(n^{-2})`$ uniformly on $`|u|\le R`$, and $`0\le a_0\le2`$. So $`W`$ is bounded there. With $`s=\theta'\ell`$ and $`\pi\rho^2/(2\pi\ell)=\varepsilon`$,

```math
W(u,s)=\varepsilon\Big\langle\varsigma(v)\Big[g\Big(\frac{|u-v|^2}{2\ell},\theta'\Big)-g\Big(\frac{|v|^2}{2\ell},1\Big)\Big]\Big\rangle_v . \tag{10}
```

*Martingale property.* Let $`s_t\in(0,\ell]`$ be the clock left until the next check. Between checks each $`a_n(U_t,s_t)`$ is a martingale. By the uniform convergence $`W(U_t,s_t)`$, stopped at $`|U|=R`$, is a martingale between checks. At a check with $`U=u`$, $`|u|\ne\rho`$, we have $`a_0(u,s)\to\varsigma(u)1_{|u|\lt \rho}`$ and $`a_n(u,s)\to a_{n-1}(u,\ell)`$ for $`n\ge1`$ as $`s\downarrow0`$. As $`a_N(0,\ell)\to0`$,

```math
W(u,0+)=W(u,\ell)-\varsigma(u)1_{|u|\lt \rho}. \tag{11}
```

So $`W`$ is continuous along the path through every check outside the disc. Let $`K`$ be the event that a check in the disc occurs before $`|U|`$ hits $`R`$, so $`P(K)=\hat p`$. Stop at that check or at the hit of $`R`$, whichever comes first. This time is almost surely finite and $`W`$ is bounded, so

```math
W(u_0,\theta\ell)=E[W(U,s)1_{K^c}]+E[(W(U,\ell)-\varsigma(U))1_K]. \tag{12}
```

*Far values.* Let $`|u|\in\{y_2,R\}`$. For $`|v|\lt \rho`$ we have $`|u-v|^2/(2\ell)\ge L^4/4`$, so by Lemma 7 $`g(\cdot,\theta')=\log\frac{|u-v|^2}{2\ell}+2\gamma+O(L^{-4})`$. As $`\varsigma`$ is radial with average $`1`$ and $`\log|u-\cdot|`$ is harmonic in the disc, $`\langle\varsigma(v)\log|u-v|^2\rangle_v=2\log|u|`$. So

```math
W(u,s)=\varepsilon\big(2\log|u|-\log2\ell+2\gamma-\kappa_0+O(L^{-4})\big),\qquad \kappa_0=\Big\langle\varsigma(v)g\Big(\frac{|v|^2}{2\ell},1\Big)\Big\rangle_v=\frac{\zeta_2\varepsilon}2+O(\varepsilon^2),
```

by Lemma 7 and $`\langle|v|^2\rangle_v/(2\ell)=\varepsilon/2`$.

*Value at a loss.* Let $`|u|\lt \rho`$. All arguments $`|u-v|^2/(2\ell)`$ are at most $`4\varepsilon`$. By (10), Lemma 7 and $`\langle\varsigma(v)v\rangle_v=0`$, $`W(u,\ell)=\varepsilon\zeta_2\frac{|u|^2}{2\ell}+O(\varepsilon^3)=\zeta_2\varepsilon^2\frac{|u|^2}{\rho^2}+O(\varepsilon^3)`$. So $`W(u,\ell)-\varsigma(u)=-1+\frac{\zeta_2\varepsilon^2}2+O(\varepsilon^3)`$. This does not depend on $`u`$ to the order shown.

*Conclusion.* Put $`c_*=-\log2\ell+2\gamma-\kappa_0`$. Dividing (12) by $`\varepsilon`$,

```math
2\log y_2+c_*+O(L^{-4})=(1-\hat p)\big(2\log R+c_*+O(L^{-4})\big)-\hat p\Big(\frac1\varepsilon-\frac{\zeta_2\varepsilon}2+O(\varepsilon^2)\Big),
```

```math
\hat p=\frac{2\log(R/y_2)+O(L^{-4})}{2\log R+c_*+\frac1\varepsilon-\frac{\zeta_2\varepsilon}2+O(L^{-2})} .
```

Here $`2\log R=2\log y_3+O(\delta)`$, $`\frac1\varepsilon=L+O(L\delta)`$, $`-\log2\ell=L-\log L`$, and $`\kappa_0+\frac{\zeta_2\varepsilon}{2}=\frac{\zeta_2}L+O(L^{-2})`$. The sum in the denominator is $`2\log y_3+2L-\log L+2\gamma-\zeta_2/L+O(L^{-2})`$. $`\square`$

The leading constant $`L-\log L+2\gamma`$ of this planar problem, and its correction $`-\pi^2/(6L)`$, are known (Qiu Rui 2026, the periodic problem (9a), the paragraph after it, and Appendix E.1, for the square-well mirror). The proof above is included because the form needed here, a hitting probability uniform in the phase $`\theta`$ with explicit errors, is not stated there.

## 4. The inner leg

Start at a state with $`y\le y_3`$. Let $`\zeta=\min(T,\inf\{t:y_t=y_3\})`$ be the end of the inner leg. Clock: $`s(t)=\int_0^tdt'/B`$. Since $`1\le B\le m`$, $`s(t)\ge t/m`$. Write $`s^*=s(\zeta)`$. Set

```math
S=\ell L^8,\quad \delta=m^{-1/5},\quad \eta=4L\sqrt S+2\sqrt m\,S,\quad t_*=m^{-1/2}L^{19}.
```

With $`S=L^9/(2m)`$ we have $`2\sqrt m\,S\le\eta\le2L^9m^{-1/2}`$ for large $`m`$.

**The planar motion.** By Lemma 1, $`u_t=U_{s(t)}+e_t`$ with $`U_{s(t)}=u_0+\int_0^tB^{-1/2}d\beta_\perp`$ and $`e_t=-\int_0^tu\,(dw+dt')`$. The components of the first integral have brackets $`\delta_{ij}s(t)`$. So $`U`$ is a planar Brownian motion in the clock $`s`$ up to $`s^*`$ (time change and Lévy's characterisation), and we extend it beyond $`s^*`$ by an independent one.

**The phase.** For large $`m`$, $`y\le y_3\lt 1/10`$ up to $`\zeta`$, so $`\psi`$ of Lemma 3 is defined. Let $`\psi_0`$ be its initial value and $`\chi(s)=\psi_0+s/h`$ the *predicted phase*. The predicted phase meets $`\frac\pi2+\pi\mathbb Z`$ at clock times $`s_k=(\theta+k-1)\ell`$, $`k\ge1`$, for some $`\theta\in(0,1]`$ determined by the starting state, since $`\pi h=\ell`$.

**Lemma 9 (good event).** For large $`m`$, for every start with $`y\le y_3`$, there is an event $`\mathcal G`$ with $`P(\mathcal G^c)\le m^{-10}`$ on which the following holds.

1. $`|\psi-\chi(s)|\le\eta`$ for all $`s\le S\wedge s^*`$.
2. The time $`t`$ at which the clock reaches $`S\wedge s^*`$ is at most $`t_*`$.
3. $`|u-U_s|\le r\delta/4`$ for all $`s\le S\wedge s^*`$.
4. $`|U_s-U_{s'}|\le r\delta/4`$ for all $`s,s'\in[0,2S]`$ with $`|s-s'|\le6h\eta`$.
5. $`|U|`$ reaches $`2y_3`$ before the clock time $`S/2`$.

Moreover on $`\mathcal G`$ we have $`s^*\le S/2`$ and $`\zeta\le t_*`$.

*Proof.* (1) By Lemma 3, $`\langle N\rangle\le2S`$ up to clock $`S\wedge s^*`$, because $`(1-y^2)^{-2}\le2`$. So $`P(\sup|N|\gt 4L\sqrt S)\le2e^{-16L^2S/(4S)}=2e^{-4L^2}`$. Inside the bottle $`|X|\lt \sqrt m`$, so the last drift term of Lemma 3 contributes at most $`2\sqrt m\,S`$. The sum is $`\eta`$.

(2) We show that (1) implies (2). We have $`t=\int B\,ds`$. Since $`X=\mu\tan\psi`$ (when $`\mu\neq0`$), $`|X|\le|\tan\psi|\le1/d`$, where $`d`$ is the distance of $`\psi`$ to $`\frac\pi2+\pi\mathbb Z`$. Let $`\hat d(s)`$ be the distance of $`\chi(s)`$ to the same set. Where $`\hat d\gt 2\eta`$ we have $`d\ge\hat d/2`$ and $`B\le1+4/\hat d^2`$. Where $`\hat d\le2\eta`$ we use $`B\le m`$. On $`[0,S]`$ the function $`\chi`$ is affine with slope $`1/h`$ and comes near at most $`L^8+2`$ points of the set. So

```math
t\le S+(L^8+2)\,2h\int_{2\eta}^\infty\frac{4\,da}{a^2}+(L^8+2)\,4h\eta\,m\le S+(L^8+2)\Big(\frac{4h}\eta+4mh\eta\Big).
```

Here $`h/\eta\le h/(2\sqrt mS)=1/(2\pi L^8\sqrt m)`$ and $`mh\eta\le\frac L{2\pi}2L^9m^{-1/2}`$. The right side is at most $`t_*`$ for large $`m`$.

(3) For $`t\le\zeta\wedge t_*`$ the drift part of $`e`$ is at most $`y_3t_*\le r\delta/8`$ for large $`m`$, since $`y_3t_*=O(m^{-1}L^{23})`$ and $`r\delta=m^{-7/10}`$. The martingale part has two components with brackets at most $`y_3^2t_*`$. The probability that its norm exceeds $`r\delta/8`$ is at most $`4\exp(-(r\delta/8)^2/(4y_3^2t_*))`$. The ratio $`r^2\delta^2/(y_3^2t_*)`$ is $`2m^{1/10}L^{-26}`$. By (2) the times $`t\le\zeta\wedge t_*`$ contain the clock range $`s\le S\wedge s^*`$ on the event of (1).

(4) Cover $`[0,2S]`$ by at most $`2S/(6h\eta)+1\le m`$ intervals of length $`6h\eta`$. If (4) fails, then on one of them $`U`$ moves by more than $`r\delta/12`$ from its left end point. This has probability at most $`4\exp(-(r\delta/12)^2/(4\cdot6h\eta))`$ for each interval, and $`r^2\delta^2/(h\eta)\ge cm^{1/10}L^{-10}`$.

(5) In every clock interval of length $`y_3^2`$ the increment of $`U`$ exceeds $`4y_3`$ in norm with a fixed probability $`c_0\gt 0`$, independently of the past. If $`|U|\lt 2y_3`$ on $`[0,S/2]`$ this never happens. The probability is at most $`(1-c_0)^{\lfloor S/(2y_3^2)\rfloor}\le e^{-cL^2}`$, as $`S/y_3^2=L^2`$.

All probabilities are $`o(m^{-10})`$. For the last claim, suppose $`s^*\gt S/2`$. By (5) there is $`s\le S/2`$ with $`|U_s|=2y_3`$, and by (3) $`|u|\ge2y_3-r\delta/4\gt y_3`$ at that clock, a contradiction. So $`s^*\le S/2`$, and (2) gives $`\zeta\le t_*`$. $`\square`$

**Lemma 10 (loss probability).** For large $`m`$ and every start with $`y=y_2`$, the probability $`p`$ that the inner leg ends with loss satisfies

```math
\hat p\big(r(1-\delta),y_3(1-\delta)\big)-m^{-10}\le p\le\hat p\big(r(1+\delta),y_3(1+\delta)\big)+m^{-10},
```

with the $`u_0`$ and $`\theta`$ of the start. Consequently $`p=\dfrac{D+O(L^{-4})}{H_m+2\log y_3-\zeta_2/L+O(L^{-2})}`$ uniformly in the start.

*Proof.* We work on $`\mathcal G`$. Two facts are used.

(A) *At a loss $`y\le r`$, and $`s`$ lies within $`3h\eta`$ of some $`s_k`$, $`k\ge0`$, where $`s_0=s_1-\ell`$.* At $`|x|=b`$ we have $`B=m`$, so $`y=\sqrt{(1-\mu^2)/m}\le r`$, and $`|X|=\sqrt{m-1}`$, so $`\psi`$ is within $`\arctan(1/\sqrt{m-1})\le\eta`$ of $`\frac\pi2+\pi\mathbb Z`$. By item 1 $`\chi(s)`$ is within $`2\eta`$ of this set.

(B) *If $`\mu=0`$ at a time before loss, then $`y=1/\sqrt B\gt r`$*, because $`B\lt m`$ inside the bottle.

*No loss at the beginning.* For $`s\le6h\eta`$ with $`s\le s^*`$, items 3 and 4 give $`|u|\ge y_2-r\delta/2\gt r`$. So a loss never occurs at such $`s`$. Similarly $`|U_{s_k}|\lt r`$ is impossible when $`s_k\le6h\eta`$. In particular the $`k`$ of (A) is at least $`1`$ (for $`k=0`$ the clock $`s`$ would be at most $`3h\eta`$).

*Upper bound.* Suppose the leg ends with loss, at clock $`s^*\le S/2`$, and let $`k\ge1`$ be as in (A). Then $`|U_{s_k}|\le|u|+r\delta/4+r\delta/4\le r+r\delta/2\lt r(1+\delta)`$. For $`s\le s^*`$, $`|U_s|\le y_3+r\delta/4\lt y_3(1+\delta)`$. For $`s`$ between $`s^*`$ and $`s_k`$, $`|U_s|\le r+r\delta/2`$. So $`|U|`$ has not hit $`y_3(1+\delta)`$ before the check $`s_k`$, and that check is in the disc of radius $`r(1+\delta)`$. So the event of $`\hat p(r(1+\delta),y_3(1+\delta))`$ occurs.

*Lower bound.* Suppose the event of $`\hat p(r(1-\delta),y_3(1-\delta))`$ occurs and let $`s_k`$ be the first check in the disc. By item 5, $`s_k\le S/2`$. By the remark above $`s_k\gt 6h\eta`$. Put $`I=[s_k-3h\eta,s_k+3h\eta]\subset(0,S]`$. For $`s\le s^*`$, $`s\le s_k`$, $`|u|\le y_3(1-\delta)+r\delta/4\lt y_3`$. For $`s\le s^*`$, $`s\in I`$, items 3 and 4 give $`|u|\le r(1-\delta)+r\delta/2\lt r`$. So $`y`$ does not hit $`y_3`$ up to clock $`s_k+3h\eta`$. If the leg does not end with loss, then $`s^*\gt s_k+3h\eta`$. By item 1, $`\psi\le\chi(s_k)-3\eta+\eta\lt \chi(s_k)`$ at the left end of $`I`$ and $`\psi\gt \chi(s_k)`$ at the right end. By continuity there is a clock time in $`I`$ with $`\psi=\chi(s_k)\in\frac\pi2+\pi\mathbb Z`$, that is $`\mu=0`$. By (B) $`|u|=y\gt r`$ there, a contradiction. So the leg ends with loss.

The last claim follows from Lemma 8, since $`m^{-10}`$ is absorbed. $`\square`$

**Lemma 11 (inner time).** For large $`m`$, every start with $`y\le y_3`$ and $`0\lt \lambda\le1`$: $`\zeta\lt \infty`$ almost surely, $`E e^{\lambda\zeta}\le1+4\lambda t_*`$ and $`E\zeta\le2t_*`$.

*Proof.* By Lemma 9 $`P(\zeta\gt t_*)\le\frac12`$ from every such state. By the Markov property $`P(\zeta\gt nt_*)\le2^{-n}`$. So $`E\zeta\le\sum_{n\ge0}t_*2^{-n}=2t_*`$, and $`E e^{\lambda\zeta}\le1+\sum_{n\ge0}2^{-n}\big(e^{\lambda(n+1)t_*}-e^{\lambda nt_*}\big)=1+\frac{e^{\lambda t_*}-1}{1-e^{\lambda t_*}/2}\le1+4\lambda t_*`$ for small $`\lambda t_*`$. $`\square`$

## 5. Proof of the theorems

Let $`N_0=H_m+2\log y_3-\zeta_2/L`$. Then $`N_0=L+6\log L+O(1)`$. Let $`p^-\le p^+`$ be the infimum and supremum of the loss probability $`p`$ of Lemma 10 over all starts with $`y=y_2`$. Since $`D\ge1`$ and $`N_0\sim L`$, a relative error $`O(L^{-4})`$ changes the denominator by $`O(L^{-3})`$, so Lemma 10 gives

```math
\frac D{N_0+C_1L^{-2}}\le p^-\le p^+\le\frac D{N_0-C_1L^{-2}} . \tag{13}
```

From a state with $`y=y_2`$ the path is a sequence of cycles. Each cycle is an inner leg, which ends with loss or at $`y=y_3`$, followed in the second case by an outer leg from $`y=y_3`$ to $`y=y_2`$. Let $`\sigma_n`$ be the end of the $`n`$-th cycle, when it exists.

Fix a constant $`C_2\gt 0`$, chosen below, and let

```math
\frac1{\lambda_\pm}=H_m-2+\frac{2-\zeta_2}L\pm C_2\frac{\log L}{L^2}.
```

Then $`\lambda_\pm L\to\frac12`$, so Lemma 6 applies for large $`m`$. Moreover $`\frac1{\lambda_\pm}=2L(1+O(\frac{\log L}L))`$, so $`4\lambda_\pm=\frac2L+O(\frac{\log L}{L^2})`$, where the constant in $`O`$ can be taken independent of $`C_2`$ once $`m`$ is large. Therefore

```math
\frac1{\lambda_\pm}+2-4\lambda_\pm+2\log y_3=N_0\pm C_2\frac{\log L}{L^2}+O\Big(\frac{\log L}{L^2}\Big). \tag{14}
```

**Upper bound $`\tau_m\le1/\lambda_+`$.** Take $`\lambda=\lambda_+`$. For a start with $`y=y_2`$, Lemmas 6 and 11 and the strong Markov property bound $`E[e^{\lambda\sigma_n}1_{\{n\text{ cycles completed}\}}]`$ by $`\rho^n`$ with

```math
\rho=\frac{1-p^-+4\lambda t_*}{1-D/(N_0+C_3\log L/L^2)},\qquad C_3=C_2-C .
```

Here we used $`E[e^{\lambda\zeta}1_{\text{no loss}}]\le1-p+E[e^{\lambda\zeta}-1]`$. Choose $`C_2`$ so large that $`C_3\ge1`$. By (13),

```math
p^--\frac D{N_0+C_3\log L/L^2}\ge D\,\frac{\log L/L^2-C_1/L^2}{(N_0+C_1L^{-2})(N_0+C_3\log L/L^2)}\ge\frac{c\log^2L}{L^4},
```

and $`4\lambda t_*`$ is polynomially small. So $`\rho\lt 1`$ for large $`m`$. Since $`p^-\gt 0`$, almost surely some inner leg ends with loss, so $`T\lt \infty`$, and

```math
E e^{\lambda T}\le\sum_{n\ge0}\rho^n(1+4\lambda t_*)\le\frac2{1-\rho}.
```

A start with $`y\gt y_2`$ first runs to $`y=y_2`$, at the cost of a factor at most $`4`$ (Lemma 6). A start with $`y\lt y_2`$ first runs an inner leg and possibly an outer leg, at the cost of a factor at most $`8`$. So $`\sup_{x,\mu}E e^{\lambda_+T}\lt \infty`$ and $`\tau_m\le1/\lambda_+`$.

**Lower bound $`\tau_m\ge1/\lambda_-`$.** Take $`\lambda=\lambda_-`$ and a start with $`y=y_2`$. Now $`E[e^{\lambda\zeta}1_{\text{no loss}}]\ge1-p^+`$, and by Lemma 6 and (14) every outer leg has $`E e^{\lambda\sigma}\ge[1-D/(N_0-C_3\log L/L^2)]^{-1}`$. So $`E[e^{\lambda\sigma_n}1_{\{n\text{ cycles completed}\}}]\ge\rho_-^n`$ with

```math
\rho_-=\frac{1-p^+}{1-D/(N_0-C_3\log L/L^2)}\gt 1
```

for large $`m`$, by (13) and the same computation. On the event that $`n`$ cycles are completed $`T\ge\sigma_n`$. So $`E e^{\lambda T}\ge\rho_-^n`$ for every $`n`$, that is $`E e^{\lambda_-T}=\infty`$. Since $`s\mapsto\sup E e^{sT}`$ is nondecreasing, $`\tau_m\ge1/\lambda_-`$.

This proves Theorem 1. For fixed $`\epsilon\gt 0`$ and large $`m`$, $`H_m-2-\epsilon\lt 1/\lambda_-`$ and $`1/\lambda_+\lt H_m-2+\epsilon`$. So the uniform exponential moment is finite at $`s=1/(H_m-2+\epsilon)`$ and infinite at $`s=1/(H_m-2-\epsilon)`$, which is the criterion of the problem. $`\square`$

**Proof of Theorem 2.** Let the start have $`y_0\ge y_2`$ and let $`\sigma`$ be the first time with $`y=y_2`$. By (3) $`2\log y_t+t`$ is a local martingale. On $`[0,\sigma]`$ $`\log y`$ is bounded, so $`E(\sigma\wedge t)=2\log y_0-E\,2\log y_{\sigma\wedge t}`$, and $`t\to\infty`$ gives $`E\sigma=2\log(y_0/y_2)`$ exactly. In particular every outer leg has mean exactly $`D`$.

Let $`\overline m`$ and $`\underline m`$ be the supremum and infimum of $`E\,T`$ over the starts with $`y=y_2`$. They are finite by Theorem 1. By Lemma 11 $`\overline m\le2t_*+(1-p^-)(D+\overline m)`$ and $`\underline m\ge(1-p^+)(D+\underline m)`$. So

```math
\frac D{p^+}-D\le\underline m\le\overline m\le\frac D{p^-}-D+\frac{2t_*}{p^-}.
```

By (13) both ends are $`N_0-D+O(L^{-2})=H_m+2\log y_2-\zeta_2/L+O(L^{-2})`$. Adding $`E\sigma=2\log(y_0/y_2)`$ gives the claim. $`\square`$

## 6. Remarks

1. *Why the answer agrees with a loss test once per half bounce.* Loss happens only near a predicted turning point, and a turning point inside the bottle forces $`y\gt r`$ (facts (A) and (B)). The scattering clock between two predicted turning points is exactly $`\ell=\pi h`$, whatever the orbit is (Lemma 3). So the continuous mirror force enters only through polynomially small errors.
2. *Where the $`-2`$ comes from.* The outer function is proportional to $`2\log y+\frac1\lambda+2-4\lambda`$. The mean from $`y=1`$ corresponds to $`H_m`$, and the balance $`\frac1\lambda+2=H_m`$ gives the lifetime.
3. *Size of $`m_0`$.* The constants $`C`$ and $`m_0`$ are not computed, and $`m_0`$ is astronomically large for the proof as written. Item 3 of Lemma 9 needs $`m^{1/10}`$ to exceed a multiple of $`L^{27}`$. With the exponents chosen here the bound $`m^{-10}/5`$ for that item holds only from about $`\log m=2142`$ on, that is $`m\approx10^{930}`$. The levels themselves need $`m\gt 1.1\cdot10^5`$ for $`y_2\lt 1`$ and $`m\gt 5.2\cdot10^{11}`$ for $`y_3\lt 1/10`$. The powers of $`L`$ were chosen for a short proof, not for a small $`m_0`$. All simulations in this folder ($`m\le10^8`$) are far below this range, so they illustrate the result and do not test the theorem in its range.
4. *What is not proved.* No statement is made for a given finite $`m`$, for other field profiles, or for other scalings of $`h`$.
