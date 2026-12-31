# The regular Halbach coefficient is optimal unless sectors hide phase in thin pieces

## 0. Statement

**Setting.** The magnet has inner radius 1, outer radius 2 and unit relative permeability. It has $`n\ge3`$ sectors of positive widths and the remanence $`M(\theta)`$ is a constant of modulus one on each. $`F`$ is the bore field of the question and

```math
D=\max_{|z|\le e^{-1/n}}\frac{|F(z)-F(0)|}{|F(0)|}.
```

A design is admissible if $`|F(0)|\ge C_n/2`$ with $`C_n=(\log 2)\,n\sin(2\pi/n)/(2\pi)`$. Put

```math
L=-\log(1-e^{-1})=0.458675\ldots,\qquad \frac{2L}{\log 2}=1.32345\ldots
```

**Phase defect.** For $`X\gt 0`$ and an angle $`\theta`$ let

```math
\mathrm{Def}_X(\theta)=\min_{|u|=1}\ n^2\int_{|\tau|\le X/n}\bigl|M(\theta+\tau)e^{-2i(\theta+\tau)}-u\bigr|^2d\tau .
```

A sector of width $`w`$ whose phase differs by $`\varphi`$ from its neighbours adds about $`2n^2w(1-\cos\varphi)`$ to this number.

**Theorem 1.** Take admissible designs with $`n\to\infty`$ such that

* (P) for every $`X\gt 0`$ and $`\delta\gt 0`$ the measure of $`\{\theta:\mathrm{Def}_X(\theta)\gt \delta\}`$ tends to 0.

Then $`\liminf nD\ge 2L/\log2`$.

**Theorem 2.** Condition (P) holds for every sequence of admissible designs with $`nD`$ bounded and one of the following.

* (a) All but $`o(n)`$ of the sectors have width at least $`n^{-1-\varepsilon_n}`$, with some $`\varepsilon_n\to0`$.
* (b) All but $`o(n)`$ of the jumps satisfy $`|M_j-M_{j-1}|\le\phi_n`$, with some $`\phi_n=o(n^{-1/2})`$.
* (c) The total jump satisfies $`\sum_j|M_j-M_{j-1}|=o(n^{1/2})`$.

The regular design satisfies (a), (b) and (c) and has $`nD\to2L/\log2`$.

**Exact limits inside fixed classes.** The conditions above concern sequences. They become classes of designs for each $`n`$ once the rates are fixed. So fix sequences $`\varepsilon_n\ge0`$ with $`\varepsilon_n\to0`$, $`\phi_n\ge2\sin(2\pi/n)`$ with $`\phi_n=o(n^{-1/2})`$, $`s_n\ge2n\sin(2\pi/n)`$ with $`s_n=o(n^{1/2})`$ and $`E_n\ge0`$ with $`E_n=o(n)`$. Consider, for each $`n`$, the admissible designs with (a) at most $`E_n`$ sectors thinner than $`n^{-1-\varepsilon_n}`$, or (b) at most $`E_n`$ jumps larger than $`\phi_n`$, or (c) total jump at most $`s_n`$. Each of the three classes contains the regular design. Let $`D_n'`$ be the infimum of $`D`$ over one of them. Then $`nD_n'\to2L/\log2`$. The upper bound is the regular design. The lower bound follows from Theorems 1 and 2 for designs with $`D\le D_n'+n^{-2}`$. No upper bound on the density of cuts is assumed, jumps may cancel, and cuts may cluster.

**What stays open.** The question asks for all admissible designs. A sequence that beats the coefficient must violate (P). So on a fixed proportion of the windows of length $`X/n`$ it must carry a phase defect bounded below. Moreover there is a $`c\gt 0`$ such that, for infinitely many $`n`$, at least $`cn`$ sectors are thinner than $`n^{-1-c}`$ and at least $`cn`$ jumps are larger than $`c\,n^{-1/2}`$. To see this, pass to a subsequence along which $`nD`$ converges to a value below $`2L/\log2`$. If for every $`c\gt 0`$ only finitely many of its members had at least $`cn`$ sectors thinner than $`n^{-1-c}`$, then a diagonal choice of $`c=c_n\to0`$ would give (a) on it, against the theorems. So for some $`c_1\gt 0`$ there is a further subsequence on which all members have at least $`c_1n`$ sectors thinner than $`n^{-1-c_1}`$. The value of the limit is the same on it, so by the same argument with (b) there is $`c_2\gt 0`$ and a third subsequence, inside the second, on which all members have at least $`c_2n`$ jumps larger than $`c_2n^{-1/2}`$. Take $`c=\min(c_1,c_2)`$. In particular the total jump of these designs is at least $`c^2n^{1/2}`$, although $`|\sum_jw_j^{-2}(M_j-M_{j-1})|\le4\pi`$. We neither exclude nor construct such designs.

**Earlier results.** Zhang and Cui proved the upper bound, the lower bound $`2\operatorname{artanh}(e^{-1})/\log2=1.1136\ldots`$ for all designs, and the sharp constant when $`\sum_j|M_j-M_{j-1}|`$ is asymptotic to $`|\sum_je^{-2i\theta_j}(M_j-M_{j-1})|`$. That class is contained in (c), since the second sum is at most $`4\pi`$. Ma (issue 15496) proved that the bound for all designs is strict. Xie (issue 15300) proved the sharp constant when every width is at least $`6\pi/(5n)`$ and more generally when the least width $`h_n`$ has $`\liminf nh_n\gt \sqrt2`$ and either the density of cuts is at most $`5/3`$ in the limit or the centre field has asymptotically full strength. All these conditions imply (a). New here are (a), (b), (c) and (P) beyond these classes.

**Conventions.** $`dx=d\theta/2\pi`$. "Measure" of a set of angles is with respect to $`dx`$. $`K`$ and $`C`$ are constants that may change, with dependence shown when it matters. For a function $`f`$ of a complex variable, $`f^\sharp(\zeta)=\overline{f(\bar\zeta)}`$.

## 1. The field as a rational function

Let $`w_j=e^{i\theta_j}`$ be the cuts, $`M_j-M_{j-1}`$ the jumps in counterclockwise order, and

```math
C=\sum_jw_j^{-2}(M_j-M_{j-1}),\quad c_j=w_j^{-2}(M_j-M_{j-1})/C,\quad m_k=\sum_jc_j\bar w_j^k,\quad m_0=1 .
```

Expanding $`(z-w)^{-2}`$ and integrating over the radius gives (Zhang and Cui, equation (4) of their proof)

```math
F(0)=\frac{C\log2}{4\pi i},\qquad \frac{F(z)-F(0)}{F(0)}=\frac{2}{\log2}\sum_{k\ge1}\omega_km_kz^k,\qquad \omega_k=\frac{(k+1)(1-2^{-k})}{k(k+2)} .\tag{1.1}
```

Admissibility gives $`|C|=4\pi|F(0)|/\log2\ge n\sin(2\pi/n)\ge2`$. Put

```math
G_n(z)=n\sum_{k\ge1}\omega_km_kz^k,\qquad \Lambda_n=\max_{|z|\le e^{-1/n}}|G_n(z)| .
```

Then $`nD=2\Lambda_n/\log2`$, and Theorem 1 says $`\liminf\Lambda_n\ge L`$. Define

```math
R(z)=\sum_j\frac{c_j}{1-z\bar w_j}.
```

**Inside.** For $`|z|\lt 1`$, $`R(z)=1+\sum_{k\ge1}m_kz^k`$. Since $`k\omega_k\to1`$ we can write $`m_k=\frac1n(k+\delta_k)\widehat G_n(k)`$ with $`\delta_k=1/\omega_k-k`$. Here $`\delta_k=1+O(1/k)`$, because $`1/\omega_k=k(1+\frac1{k+1})(1-2^{-k})^{-1}`$. By Cauchy-Schwarz and Parseval on $`|z|=e^{-1/n}`$,

```math
R(z)=1+\tfrac1nzG_n'(z)+e_n(z),\qquad |e_n|\le K\Lambda_n/n\quad(|z|\le e^{-1/n}).\tag{1.2}
```

**Outside.** $`R(\infty)=0`$. So $`q_n(z)=\overline{1-R(1/\bar z)}`$ is analytic in $`|z|\lt 1`$ and

```math
q_n(0)=1.\tag{1.3}
```

**Outer bound.** Let $`a=6/5`$, $`\varrho_0=e^{-a/n}`$ and $`b_j(z)=\varrho_0(z-w_j)/(\varrho_0^2-\bar w_jz)`$. This function has modulus 1 on $`|z|=\varrho_0`$, is analytic in $`|z|\ge\varrho_0`$, vanishes at $`w_j`$ and has $`|b_j(\infty)|=\varrho_0`$. Assume $`\Lambda_n\le\Lambda`$. By (1.2) and Cauchy's estimate $`|R|\le C_1=C_1(\Lambda)`$ on $`|z|=\varrho_0`$. The function $`R\prod_jb_j`$ is analytic in $`|z|\ge\varrho_0`$ including infinity. By the maximum principle

```math
|R(z)|\le C_1\prod_j|b_j(z)|^{-1}\qquad(|z|\ge\varrho_0).\tag{1.4}
```

For $`s\gt 0`$ and $`|z|=e^{s/n}`$, write $`\varrho=e^{s/n}`$ and $`y=2\varrho\cos x`$ with $`x`$ the angle between $`z`$ and $`w_j`$. Then

```math
-\log|b_j|=\tfrac12\log\frac{A_1-y}{B_1-y},\quad A_1=\varrho_0^2+\varrho^2\varrho_0^{-2},\ B_1=\varrho^2+1,\ A_1-B_1=(1-\varrho_0^2)(\varrho^2\varrho_0^{-2}-1)\gt 0 .
```

This is even in $`x`$ and decreasing in $`|x|`$. It is harmonic in $`|z|\gt 1`$, so its mean over the circle is its value $`a/n`$ at infinity. Hence $`k_s(x)=\frac na(-\log|b_j|)`$ is a positive even kernel, decreasing in $`|x|`$, with $`\int k_sdx=1`$. With the counting probability $`\lambda_n=\frac1n\sum_j\delta_{\theta_j}`$ and $`\rho_s=k_s*\lambda_n`$,

```math
\log|R(e^{s/n}e^{i\theta})|\le\log C_1+a\,\rho_s(\theta).\tag{1.5}
```

From $`\log(1+t)\le t`$ and $`B_1-y=(\varrho-1)^2+2\varrho(1-\cos x)`$ we get, for $`s\ge a`$ and $`n`$ large, in the variable $`t=nx`$,

```math
k_s\,dx\le\frac{K s}{s^2+t^2}\,dt\qquad(|t|\le\pi n).\tag{1.6}
```

## 2. Three lemmas on potentials of the circle

In this section $`\kappa(\zeta)=-\log(1-e^{i\zeta})`$ for $`\operatorname{Im}\zeta\gt 0`$, $`N\ge1`$, $`r\in(0,1)`$, $`r=e^{-\sigma}`$, $`\rho=N\sigma`$, and for a probability measure $`m`$ on the circle

```math
\varphi_m(x)=\operatorname{Re}\,e^{i\alpha}\int\kappa(y-x+i\sigma)\,dm(y)=\operatorname{Re}\,e^{i\alpha}\sum_{k\ge1}\frac{r^k}k\widetilde m_ke^{-ikx},\quad \widetilde m_k=\int e^{iky}dm(y).
```

It has mean zero. Put

```math
h_\rho(\alpha)=\max_{|\omega|=1}\operatorname{Re}\bigl[-e^{i\alpha}\log(1-e^{-\rho}\omega)\bigr]\gt 0 .
```

**Lemma 2.1 (two-point bound).** Let $`|\alpha|\le\pi/2`$, let $`m`$ have at most $`N`$ atoms and no other part, and let $`\varphi_m\le V`$ everywhere. Then $`NV\ge h_\rho(\alpha)`$.

*Proof.* By conjugation we may take $`\alpha\ge0`$. Let $`\omega=e^{-i\vartheta}`$ attain the maximum and $`w_0=\rho+i\vartheta`$. The angular derivative vanishes there, so $`e^{i\alpha}/(e^{w_0}-1)`$ is real. It is the derivative of $`\operatorname{Re}[-e^{i\alpha}\log(1-e^{-\rho}\omega)]`$ in the direction of increasing modulus. This derivative is positive at a boundary maximum of a nonconstant harmonic function by the Hopf lemma. So $`e^{w_0}=1+e^{i\alpha}\tau_0`$ with $`\tau_0\gt 0`$. Consider the path

```math
w(\tau)=\log(1+e^{i\alpha}\tau),\quad 0\le\tau\lt \infty,\qquad w=X+iY,\ X\gt 0,\ 0\le Y\le\alpha\quad(\tau\gt 0).
```

Average $`\varphi_m\le V`$ over $`x=x_l+\vartheta/N`$ with the weights of the atoms $`x_l`$ of $`m`$. With $`a_k=|\widetilde m_k|^2`$ and $`\xi_k=k/N`$,

```math
V\ge\operatorname{Re}\,e^{i\alpha}\sum_{k\ge1}\frac{e^{-w_0\xi_k}}ka_k,\qquad\text{so}\qquad NV\ge\operatorname{Re}\sum_{k\ge1}a_k\int_{\tau_0}^\infty e^{i\alpha}e^{-w\xi_k}dw .\tag{2.1}
```

For $`\operatorname{Re}w\gt 0`$ let

```math
D_w(\xi)=\frac{\sinh(w(1-\xi))-w(1-\xi)}{\cosh w-1}\ (0\le\xi\lt 1),\qquad f_w(t)=\frac{2w^3(1-\cos t)}{(\cosh w-1)\,t^2(w^2+t^2)} ,
```

with $`f_w(0)=w/(\cosh w-1)`$. From $`\int_0^1\sinh(w(1-\xi))\cos\xi t\,d\xi=\frac{w(\cosh w-\cos t)}{w^2+t^2}`$ and $`\int_0^1(1-\xi)\cos\xi t\,d\xi=\frac{1-\cos t}{t^2}`$ one computes

```math
f_w(t)=\int_{\mathbb R}F_w(\xi)e^{i\xi t}d\xi,\qquad F_w(\xi)=e^{-w|\xi|}-1_{|\xi|\lt 1}D_w(|\xi|).
```

Sum $`f_w`$ over the points $`N(x_l-x_{l'})+2\pi N\mathbb Z`$ with weights $`m_lm_{l'}`$ and call the result $`S_w`$. Poisson summation gives $`NS_w=F_w(0)+2\sum_{k\ge1}F_w(\xi_k)a_k`$. Therefore

```math
\sum_{k\ge1}a_ke^{-w\xi_k}=\tfrac12\bigl(NS_w-F_w(0)\bigr)+\sum_{1\le k\lt N}D_w(\xi_k)a_k .\tag{2.2}
```

On the path, $`\cosh w-1=(e^w-1)^2/(2e^w)`$ and $`dw=e^{i\alpha}d\tau/e^w`$. Hence

```math
\frac{e^{i\alpha}dw}{\cosh w-1}=\frac{2\,d\tau}{\tau^2}.\tag{2.3}
```

*Claim I.* For $`0\lt \eta\lt 1`$, $`\int_{\tau_0}^\infty\operatorname{Re}[\sinh(\eta w)-\eta w]\frac{2d\tau}{\tau^2}\ge0`$.

*Claim II.* For every real $`t`$, $`\operatorname{Re}\int_{\tau_0}^\infty e^{i\alpha}f_w(t)\,dw\ge0`$.

Given the claims, multiply (2.2) by $`e^{i\alpha}dw`$, integrate and take real parts. The last sum contributes at least 0 by Claim I. In $`S_w`$ all points contribute at least 0 by Claim II. The points $`l=l'`$ with shift 0 have total weight $`\sum m_l^2\ge1/N`$. Hence

```math
NV\ge\tfrac12\operatorname{Re}\int e^{i\alpha}[f_w(0)-F_w(0)]dw=\tfrac12\operatorname{Re}\int e^{i\alpha}\Bigl[\frac{\sinh w}{\cosh w-1}-1\Bigr]dw=\operatorname{Re}\int_{w_0}^\infty\frac{e^{i\alpha}dw}{e^w-1},
```

because $`F_w(0)=1-\frac{\sinh w-w}{\cosh w-1}`$. The last integral is $`\operatorname{Re}[-e^{i\alpha}\log(1-e^{-w_0})]=h_\rho(\alpha)`$. All integrals converge at infinity since $`|e^{-w}|\sim1/\tau`$.

*Proof of the claims.* Each integrand, as a function of $`\tau`$, will be shown to be negative on an initial interval (possibly empty) and nonnegative after it. The integral over $`(0,\infty)`$ is nonnegative. Indeed the integrands $`D_w(1-\eta)`$ and $`f_w(t)`$ are analytic in the part of the right half plane with $`|\operatorname{Im}w|\le\pi/2`$, are bounded near $`w=0`$ and decay exponentially in $`\operatorname{Re}w`$. So the path can be rotated to the positive axis, where the integrands are positive. This gives $`\cos\alpha`$ times a positive number. (For $`\alpha=\pi/2`$ the path still has $`\operatorname{Re}w\gt 0`$ for $`\tau\gt 0`$, and the singularities $`w=\pm it`$ of $`f_w`$ stay outside. Near $`w=0`$ the function $`f_w(t)`$ is $`O(|w|)/|w^2+t^2|`$, which is bounded on the path near 0 for fixed $`t\neq0`$.) A function with this sign pattern and nonnegative full integral has a nonnegative integral over every $`(\tau_0,\infty)`$.

If $`\alpha=0`$ then $`w\gt 0`$ and both integrands are positive. Let $`\alpha\gt 0`$. From $`dw/d\tau=e^{i\alpha}e^{-w}`$ both $`X`$ and $`Y`$ increase and

```math
\frac{dY}{dX}=\tan(\alpha-Y)=\frac{\sin Y}{e^X-\cos Y},\tag{2.4}
```

where the second form follows from $`\tan\alpha=e^X\sin Y/(e^X\cos Y-1)`$. The slope decreases along the path, so the path is concave and $`Y/X`$ decreases.

*II.* For $`t=0`$, $`f_w(0)e^{i\alpha}dw=2w\,d\tau/\tau^2`$ has positive real part. Let $`t\ne0`$ and $`w=\varrho e^{i\beta}`$. By (2.3) the sign of the integrand is that of

```math
\operatorname{Re}\frac{w^3}{t^2+w^2}=\frac{\varrho^3\cos\beta}{|t^2+w^2|^2}\bigl[t^2(4\cos^2\beta-3)+\varrho^2\bigr].
```

Here $`\varrho`$ increases and $`\beta`$ decreases along the path, so the bracket increases.

*I.* Put $`\mathsf X=\eta X`$, $`\mathsf Y=\eta Y`$, $`\mathsf S=\sinh\mathsf X`$, $`\mathsf C=\cosh\mathsf X`$. The integrand has the sign of $`\cos\mathsf Y-\mathsf X/\mathsf S`$, that is of $`j(\mathsf X)-\mathsf Y`$ with $`j(\mathsf X)=\arccos(\mathsf X/\mathsf S)`$. It is enough that $`d\mathsf Y/d\mathsf X\lt j'(\mathsf X)`$ whenever $`\mathsf Y=j(\mathsf X)`$. Then $`j-\mathsf Y`$ can cross zero only upwards.

First, $`\sigma\mapsto\frac{\sin\sigma\mathsf Y}{e^{\sigma\mathsf X}-\cos\sigma\mathsf Y}`$ is nonincreasing while $`\sigma\mathsf Y\le\pi/2`$. With $`(X,Y)=\sigma(\mathsf X,\mathsf Y)`$ its logarithmic derivative times $`\sigma`$ is $`Y\cot Y-\frac{Xe^X+Y\sin Y}{e^X-\cos Y}`$. Here $`Y\cot Y\le1`$, $`Xe^X\ge e^X-1`$ and $`Y\sin Y+\cos Y\ge1`$ on $`[0,\pi/2]`$, so the difference is at most 0. Taking $`\sigma=1/\eta`$,

```math
\frac{d\mathsf Y}{d\mathsf X}=\frac{\sin Y}{e^X-\cos Y}\le\frac{\sin\mathsf Y}{e^{\mathsf X}-\cos\mathsf Y}.
```

At $`\cos\mathsf Y=\mathsf X/\mathsf S`$ we have $`j'=(\mathsf X\mathsf C-\mathsf S)/(\mathsf S^2\sin\mathsf Y)`$ and $`\sin^2\mathsf Y=(\mathsf S^2-\mathsf X^2)/\mathsf S^2`$. So we need

```math
(\mathsf S^2-\mathsf X^2)\,\mathsf S\lt (\mathsf X\mathsf C-\mathsf S)(\mathsf S e^{\mathsf X}-\mathsf X)=(\mathsf X\mathsf C-\mathsf S)(\mathsf S^2+\mathsf S\mathsf C-\mathsf X).
```

Now $`\mathsf S\mathsf C\gt \mathsf X`$. So it suffices that $`\mathsf S^2-\mathsf X^2\le\mathsf S(\mathsf X\mathsf C-\mathsf S)`$. With $`z=2\mathsf X`$ this is $`\cosh z-1-z^2/4\le\frac z4\sinh z`$. The coefficients of $`z^2`$ agree, and for $`k\ge2`$ the coefficient of $`z^{2k}`$ is $`\frac1{(2k)!}`$ on the left and $`\frac{2k}{4(2k)!}`$ on the right. $`\square`$

**Lemma 2.2 (measure with equal maxima at given points).** Let $`\alpha\in\mathbb R`$ and let $`x_1,\dots,x_p`$ be distinct points of the circle with multiplicities $`k_j\ge1`$, $`\sum k_j=N`$. There are a probability measure $`m`$ with at most $`N`$ atoms and a number $`V`$ such that $`\varphi_m\le V`$ on the circle and $`\varphi_m-V`$ vanishes at $`x_j`$ to order at least $`2k_j`$.

*Proof.* First let all $`k_j=1`$, so $`p=N`$.

*Zero count.* Let $`m`$ have $`N'`$ atoms. The derivative of each term $`\operatorname{Re}(-e^{i\alpha}\log(1-re^{i(y-x)}))`$ is a trigonometric polynomial of degree 1 divided by $`|1-re^{i(y-x)}|^2`$. So $`\varphi_m'`$ is a trigonometric polynomial of degree at most $`N'`$ divided by a positive function. It is not identically zero, since otherwise all $`\widetilde m_k`$, $`k\ge1`$, vanish, which is impossible for a finite sum of atoms. So $`\varphi_m'`$ has at most $`2N'`$ zeros with multiplicity.

Suppose $`\varphi_m(x_j)=V`$ and $`\varphi_m'(x_j)=0`$ for all $`j`$. By Rolle there is another zero of $`\varphi_m'`$ strictly between neighbours. For $`N=1`$ this holds on the whole circle minus the point, since $`\varphi_m`$ is not constant. So there are at least $`2N`$ zeros. A measure with at most $`N`$ atoms therefore has exactly $`N`$ atoms, all $`2N`$ zeros are simple, and maxima and minima alternate. So the $`x_j`$ are all strict local maxima, or all strict local minima, with $`\varphi_m''(x_j)\ne0`$. In the first case $`\varphi_m\le V`$ everywhere, as the $`x_j`$ are the only local maxima.

*The zero set along a homotopy.* Let $`\mathcal O`$ be the set of triples of a set of $`N`$ distinct unordered points, positive masses at them with sum 1, and $`V\in\mathbb R`$. It is a smooth manifold of dimension $`N+(N-1)+1=2N`$. Let $`X(s)=(x_j(s))`$, $`0\le s\le1`$, interpolate linearly between the ordered angles of the given points ($`s=0`$) and of $`N`$ equally spaced points ($`s=1`$). The gaps are interpolated linearly too, so the points stay distinct. Let $`\alpha(s)=(1-s)\alpha`$. Consider the smooth maps

```math
\Xi_s:\mathcal O\to\mathbb R^{2N},\qquad\Xi_s(m,V)=\bigl(\varphi_m(x_j(s))-V,\ \varphi_m'(x_j(s))\bigr)_{j\le N},
```

where $`\varphi_m`$ is formed with $`\alpha(s)`$. By the zero count, every zero of $`\Xi_s`$ is of maximum type (all $`\varphi_m''(x_j(s))\lt 0`$) or of minimum type (all $`\gt 0`$). Let $`Z_+`$ and $`Z_-`$ be the sets of $`(m,V,s)`$ with $`\Xi_s(m,V)=0`$ of the two types.

*Both sets are compact in $`\mathcal O\times[0,1]`$.* Take a sequence $`(m_i,V_i,s_i)`$ in $`Z_+`$. As $`|\varphi_m|\le-\log(1-r)`$ for all $`m`$, the $`V_i`$ are bounded. Pass to a subsequence with $`s_i\to s`$, $`V_i\to V`$ and $`m_i\to m`$ weakly. The kernel is smooth because $`\sigma\gt 0`$. So $`\varphi_{m_i}\to\varphi_m`$ uniformly with all derivatives, and $`\varphi_m-V`$ and $`\varphi_m'`$ vanish at the points $`x_j(s)`$. The limit $`m`$ has at most $`N`$ atoms. By the zero count it has exactly $`N`$. If two atoms had merged or one mass had tended to 0, there would be fewer. So $`(m,V,s)`$ lies in $`\mathcal O\times[0,1]`$ and the convergence holds in $`\mathcal O`$. In the limit $`\varphi_m''(x_j(s))\le0`$, and it is not 0, so the limit is in $`Z_+`$. The same argument applies to $`Z_-`$.

*Degree.* $`Z_+`$ and $`Z_-`$ are disjoint compact sets. Choose an open set $`U`$ in $`\mathcal O\times[0,1]`$ that contains $`Z_+`$ and has compact closure disjoint from $`Z_-`$. Then $`\Xi_s`$ has no zero on the boundary of $`U`$ for any $`s`$. So the degree modulo 2 of $`\Xi_s`$ at 0 on the slice $`U_s`$ does not depend on $`s`$. It is enough to show that it is 1 at $`s=1`$. Then $`\Xi_0`$ has a zero in $`U_0`$, which is of maximum type.

*The only zero at $`s=1`$.* Now $`\alpha=0`$ and $`x_j=2\pi j/N`$. Let $`\beta_0`$ be the uniform probability on the $`x_j`$. The potential $`\psi(y)=\int\operatorname{Re}\kappa(y-x+i\sigma)d\beta_0(x)=-\frac1N\log|1-r^Ne^{iNy}|`$ has maximum $`h_\rho(0)/N`$, attained exactly at the $`x_j`$. For a zero of maximum type, $`V=\int\varphi_md\beta_0=\int\psi\,dm\le h_\rho(0)/N`$, and $`V\ge h_\rho(0)/N`$ by Lemma 2.1. So $`m`$ lives on the $`x_j`$. Write

```math
\chi(t)=\operatorname{Re}\kappa(t+i\sigma)=\sum_{k\ne0}\gamma_ke^{ikt},\qquad\gamma_k=\frac{r^{|k|}}{2|k|}\gt 0,
```

and for a class $`p`$ modulo $`N`$

```math
a_p=N\sum_{k\equiv p}\gamma_k,\quad b_p=N\sum_{k\equiv p}k\gamma_k,\quad e_p=N\sum_{k\equiv p}k^2\gamma_k\qquad(k\ne0).
```

As $`\varphi_m(x_i)=\sum_lm_l\chi(x_l-x_i)`$, the equations $`\varphi_m(x_i)=V`$ say that $`a_p\widehat m_p=0`$ for $`p\not\equiv0`$, where $`m_l=\sum_p\widehat m_pe^{2\pi ipl/N}`$. As $`a_p\gt 0`$, $`m`$ is uniform. The uniform $`m`$ is a zero of maximum type, since then $`\varphi_m=\psi`$, because $`\chi`$ is even. So there is exactly one.

*It is nondegenerate.* Vary the masses by $`\mu_l`$ with $`\sum\mu_l=0`$, the positions by $`\eta_l`$ and $`V`$ by $`\dot V`$. Put $`v_l=\eta_l/N`$. Since $`\varphi_m(x)=\sum_lm_l\chi(y_l-x)`$, the variations of the two groups of equations are

```math
\sum_l\mu_l\chi(x_l-x_i)+\sum_lv_l\chi'(x_l-x_i)-\dot V,\qquad-\sum_l\mu_l\chi'(x_l-x_i)-\sum_lv_l\chi''(x_l-x_i).
```

Insert $`\mu_l=\sum_p\widehat\mu_pe^{2\pi ipl/N}`$ and the same for $`v`$. For a function $`\sum_kg_ke^{ikt}`$ one has $`\sum_le^{2\pi ipl/N}\sum_kg_ke^{ik(x_l-x_i)}=e^{ipx_i}N\sum_{k\equiv-p}g_k`$. For $`\chi,\chi',\chi''`$ the coefficients are $`\gamma_k`$, $`ik\gamma_k`$ and $`-k^2\gamma_k`$, and $`\gamma_{-k}=\gamma_k`$. So the kernel of the linearisation is given, for each class $`p`$, by

```math
a_p\widehat\mu_p-ib_p\widehat v_p=\dot V\,1_{p\equiv0},\qquad ib_p\widehat\mu_p+e_p\widehat v_p=0 .
```

For $`p\not\equiv0`$ the determinant is $`a_pe_p-(-ib_p)(ib_p)=a_pe_p-b_p^2`$. It is positive by the Cauchy-Schwarz inequality with the weights $`\gamma_k`$. The inequality is strict because $`k`$ takes more than one value in the class. So $`\widehat\mu_p=\widehat v_p=0`$. For $`p\equiv0`$ we have $`\widehat\mu_0=0`$ from $`\sum\mu_l=0`$ and $`b_0=0`$ by symmetry. As $`e_0\gt 0`$, $`\widehat v_0=0`$, and then $`\dot V=a_0\widehat\mu_0=0`$. So the linearisation, a linear map between spaces of dimension $`2N`$, is injective. The zero is nondegenerate and the degree modulo 2 is 1.

*Multiplicities.* Approximate the points with multiplicities by $`N`$ distinct points, $`k_j`$ of them close to $`x_j`$. Take the measures and numbers $`V`$ found above. The $`V`$ are bounded, so we can pass to a limit $`(m,V)`$ as before, where $`m`$ has at most $`N`$ atoms. Then $`\varphi_m\le V`$ and $`\varphi_m(x_j)=V`$. Near $`x_j`$ the approximating derivatives $`\varphi'`$ vanish at $`k_j`$ maxima and at a point between any two neighbouring ones. These are $`2k_j-1`$ zeros that tend to $`x_j`$. The functions $`\varphi'`$ are analytic near the real line and converge uniformly there to $`\varphi_m'`$, which is not identically zero. By Hurwitz's theorem $`\varphi_m'`$ vanishes at $`x_j`$ to order at least $`2k_j-1`$. $`\square`$

**Lemma 2.3 (direction $`\pi`$).** Let $`\alpha=\pi`$, let $`m`$ have at most $`N`$ atoms and $`\varphi_m\le V`$. Then $`NV\ge\frac{\pi}{2e}e^{-\rho}`$.

*Proof.* Let $`\ell(z)=N\int\log(1-ze^{iy})dm(y)`$ in $`|z|\lt 1`$. Up to $`x\mapsto-x`$, $`\varphi_m(x)=\frac1N\operatorname{Re}\ell(re^{ix})`$. So $`\operatorname{Re}\ell\le NV`$ for $`|z|\le r`$ and $`V\gt 0`$. Let $`c=NV`$. Every zero of $`\ell-c`$ in the disk has $`|z|\ge r`$, by the maximum principle.

On the unit circle between two neighbouring atoms, $`\operatorname{Im}\ell`$ increases with slope $`N/2`$ in the angle. At an atom of mass $`\mu`$ it jumps by $`-\pi N\mu`$ and $`\operatorname{Re}\ell\to-\infty`$. Fix small arcs around the atoms on which $`\operatorname{Re}\ell\lt 0`$ near the circle. Away from them $`\ell`$ extends analytically across the circle, and on $`|z|=\varrho`$ with $`\varrho\lt 1`$ close to 1 the function $`\operatorname{Im}\ell`$ still has slope at least $`N/4`$. So the curve $`\ell(\varrho e^{i\theta})`$ meets the ray $`(c,\infty)`$ at most once between two neighbouring atoms, crossing upwards. We may choose $`\varrho`$ so that the curve avoids $`c`$. Its winding number about $`c`$ is at most $`N`$. So $`\ell-c`$ has at most $`N`$ zeros in $`|z|\lt \varrho`$. Jensen's formula with $`\ell(0)=0`$ gives

```math
\log c\ \ge\ \int\log|\ell(\varrho e^{i\theta})-c|\,dx-N\log\frac1r .
```

Let $`\varrho\to1`$. Near the atoms $`|\ell-c|\ge c`$. Elsewhere the convergence is uniform and $`|\ell-c|\ge|\operatorname{Im}\ell|`$, whose zeros are crossed with slope at least $`N/4`$, so the logarithms are uniformly integrable. In the limit $`|\ell-c|\ge|\operatorname{Im}\ell|`$ almost everywhere. So $`\log c\ge\int\log|\operatorname{Im}\ell|dx-\rho`$.

Split the circle at the at most $`N`$ atoms and at the zeros of $`\operatorname{Im}\ell`$ between them. On each of the at most $`N`$ arcs $`\operatorname{Im}\ell`$ is linear with slope $`N/2`$. If it has a zero there, the arc contributes two pieces on which $`|\operatorname{Im}\ell|`$ runs from 0 to $`y_i`$. If not, $`|\operatorname{Im}\ell|`$ runs over an interval $`[y',y'']`$ with $`0\le y'\lt y''`$, and the integral of the logarithm is at least that over $`[0,y''-y']`$, one piece. The $`y_i`$ of all pieces sum to $`\pi N`$ and there are at most $`2N`$ pieces. With $`g(y)=\int_0^y\log t\,dt=y\log y-y`$, which is convex, and $`g(y)/y`$ increasing,

```math
\int\log|\operatorname{Im}\ell|dx\ \ge\ \frac1{\pi N}\sum_ig(y_i)\ \ge\ \log\frac\pi2-1 .
```

Hence $`c\ge\frac\pi{2e}e^{-\rho}`$. $`\square`$

## 3. Tame points and local limits

**Local coordinate.** Fix $`\theta_0`$ and write $`z=e^{i(\theta_0+\zeta/n)}`$. The inside of the circle is $`\operatorname{Im}\zeta\gt 0`$. The disk $`|z|\le e^{-1/n}`$ is $`\operatorname{Im}\zeta\ge1`$. The map $`z\mapsto1/\bar z`$ is $`\zeta\mapsto\bar\zeta`$. The cuts have coordinates $`t_j=n(\theta_j-\theta_0)\in(-\pi n,\pi n]`$. We use the same letters $`R,G_n`$ for the functions of $`\zeta`$. Since $`z\,\partial_z=-in\,\partial_\zeta`$, (1.2) reads $`R=1-iG_n'(\zeta)+O(\Lambda/n)`$ for $`\operatorname{Im}\zeta\ge1`$.

**Tame points.** Let $`T\ge1`$. Call $`\theta_0`$ *$`T`$-tame* if at most $`Tt`$ cuts satisfy $`|t_j|\le t`$, for every $`t\in[1,\pi n]`$. We use the following covering bound here and in Section 4.

*(V)* Let $`\nu`$ be a finite positive measure on a line or a circle and $`B\gt 0`$. The set of $`x`$ such that $`\nu([x-\ell,x+\ell])\gt B\ell`$ for some $`\ell\gt 0`$ (on a circle, for some $`\ell`$ up to half its length) has length at most $`6\nu(\text{total})/B`$.

*Proof of (V).* If $`x`$ is in the set then also $`\nu((x-\ell',x+\ell'))\gt B\ell'`$ for some $`\ell'`$ slightly larger than $`\ell`$. So a compact subset of the set is covered by finitely many open intervals $`J_i`$ of length $`2\ell_i`$ with $`\nu(J_i)\gt B\ell_i`$. Order them by length and select greedily disjoint ones, starting with the longest. The selected intervals, enlarged three times about their centres, cover the compact subset. Its length is at most $`\sum6\ell_i\lt \sum6\nu(J_i)/B\le6\nu(\text{total})/B`$. $`\square`$

Apply (V) to the counting measure of the $`n`$ cuts in the coordinate $`t`$ with $`B=T`$. The points that are not $`T`$-tame have length at most $`6n/T`$ in $`t`$, so their measure is at most $`\frac{6n}{2\pi nT}\le1/T`$.

At a $`T`$-tame point and for $`t\ge1`$, $`|x|\ge0`$, the interval $`[x-t,x+t]`$ has at most $`T(|x|+t)`$ cuts.

**Bounds from (1.4).** Let $`\zeta=x-is`$ with $`s\gt -a`$. From Section 1, for $`n`$ large and $`|s|\le n^{1/2}`$,

```math
-\log|b_j(\zeta)|\le\tfrac12\log\Bigl(1+\frac{K(s+a)}{s^2+(x-t_j)^2}\Bigr).\tag{3.1}
```

At a $`T`$-tame $`\theta_0`$ this gives the following, with $`K`$ depending on $`\Lambda`$ and $`T`$ only.

* (i) $`|R(\pm s-is)|\le K`$ and $`|R(-is)|\le K`$ for $`s\ge2`$. Indeed the sum of (3.1) is at most $`\sum_jKs/(s^2+(x-t_j)^2)`$ with $`|x|\le s`$, which is at most $`K\sum_js/(s^2+t_j^2)\le KT`$.
* (ii) The area mean of $`\log^+|R|`$ over a disk of radius 1 with centre $`\zeta`$, $`\operatorname{Im}\zeta\le1`$ and $`|\zeta|\le n^{1/2}/2`$, is at most $`K(1+|\zeta|)`$. Indeed the area mean of (3.1) over such a disk is at most $`K(1+|s|)/(1+s^2+(x-t_j)^2)`$, and the sum over $`j`$ is at most $`KT(1+|x|)`$. For $`\operatorname{Im}\zeta\ge a`$ we have $`|R|\le C_1`$.
* (iii) For each $`X`$ the function $`R(\zeta)\prod_{|t_j|\le2X}(\zeta-t_j)`$ is bounded by $`K(X)`$ for $`|\zeta|\le X`$. The product has at most $`2XT`$ factors for $`X\ge1`$. Choose $`X'\in[X,2X]`$ such that the circle $`|\zeta|=X'`$ has distance at least $`c(X)\gt 0`$ from all $`t_j`$. On this circle (3.1), or $`|R|\le C_1`$ for $`\operatorname{Im}\zeta\ge a`$, bounds $`R`$. The function is analytic in $`|\zeta|\le X'`$, and the maximum principle applies.

**Lemma 3.1 (local limit).** Consider designs with $`n\to\infty`$ and $`\Lambda_n\le\Lambda`$, and points $`\theta_n`$ that are $`T`$-tame, with $`\mathrm{Def}_X(\theta_n)\to0`$ for every $`X`$. After passing to a subsequence the following holds in the coordinate at $`\theta_n`$.

1. The cuts converge to a locally finite set of limit nodes with multiplicities. The number of limit nodes in $`(-t,t)`$, counted with multiplicity, is at most $`Tt`$ for $`t\gt 1`$.
2. $`R\to R_*`$ locally uniformly off the limit nodes. $`R_*`$ is meromorphic in the plane. Its poles are limit nodes, and the order of a pole is at most the multiplicity. The bounds (i) and (3.1) hold for $`R_*`$ in the limit.
3. $`R_*=1-iG'`$ in $`\operatorname{Im}\zeta\gt 0`$, where $`G`$ is analytic there and $`|G|\le\Lambda`$ for $`\operatorname{Im}\zeta\ge1`$.
4. There are $`u`$ with $`|u|=1`$ and $`A\ge0`$ such that $`1-R_*(-i\infty)=uA`$, in the sense that

```math
|R_*(x-is)-(1-uA)|\le\frac{\Lambda}{s-1}\quad(s\gt 1),
```

and

```math
\operatorname{Im}\bigl(\bar uG'(x)\bigr)=-\frac A2\quad\text{for real }x\text{ that are not limit nodes}.\tag{3.2}
```

*Proof.* Item 1 is a diagonal choice. Item 2 follows from (iii) and Montel's theorem. In item 3 the functions $`G_n`$ are bounded by $`\Lambda`$ in $`\operatorname{Im}\zeta\ge1`$ and converge there along a subsequence. The identity $`R_*=1-iG'`$ holds for $`\operatorname{Im}\zeta\gt 1`$. As $`R_*`$ is analytic in the upper half plane, $`G`$ continues to it as a primitive of $`i(R_*-1)`$.

*Reflection.* Put $`p=Me^{-2i\theta}`$. Since $`c_j`$ are the normalised jumps of $`M`$ times $`e^{-2i\theta}`$, integration by parts gives, with $`K_z(\theta)=1/(1-ze^{-i\theta})`$,

```math
R(z)=\frac1C\int e^{-2i\theta}K_z\,dM=-\frac1C\int p\,(-2iK_z+\partial_\theta K_z)\,d\theta .
```

For a function $`b`$ on an arc put $`P_b=-2i\int bK_zd\theta`$ and $`Q_b=\int b\,\partial_\theta K_zd\theta`$. From $`\overline{K_{1/\bar z}(\theta)}=1-K_z(\theta)`$ we get for real $`b`$

```math
P_b^\sharp=P_b+2i\int b,\qquad Q_b^\sharp=-Q_b .\tag{3.3}
```

Fix $`X\ge1`$. Let $`u'`$ be the minimiser in $`\mathrm{Def}_X(\theta_n)`$, and on $`|\theta-\theta_n|\le X/n`$ write $`p=u'(1+ig+h)`$ with $`g,h`$ real. As $`|p|=1`$, $`h=-\frac12|p-u'|^2`$. So

```math
\int g^2d\theta\le\frac{\mathrm{Def}_X}{n^2},\qquad\int|h|d\theta\le\frac{\mathrm{Def}_X}{2n^2} .
```

Define $`u`$ by $`iu=-u'|C|/C`$ and $`r=R/(iu)`$. Then

```math
r=\frac1{|C|}\bigl[P_1+Q_1+P_{ig}+Q_{ig}+P_h+Q_h\bigr]+(\text{the part of the integral over }|\theta-\theta_n|\gt X/n).
```

By (3.3) the terms $`P_1`$ and $`Q_{ig}`$ change under $`\sharp`$ only by constants of size $`O(X/n)`$. $`Q_1`$ is the difference of $`K_z`$ at the ends of the arc. It is analytic in $`|\zeta|\lt X`$, and so is the far part. For $`|\zeta|\lt X`$ we have $`|K_z|\le Kn/|\zeta-t|`$ and $`|\partial_\theta K_z|\le Kn^2/|\zeta-t|^2`$. Cauchy-Schwarz gives $`|P_{ig}|\le K\,(\mathrm{Def}_X/n)^{1/2}|\operatorname{Im}\zeta|^{-1/2}`$. Also $`|P_h|\le K\,\mathrm{Def}_X\,n^{-1}|\operatorname{Im}\zeta|^{-1}`$ and $`|Q_h|\le K\,\mathrm{Def}_X|\operatorname{Im}\zeta|^{-2}`$. Since $`|C|\ge2`$,

```math
r-r^\sharp=H_n+\epsilon_n,\qquad|\epsilon_n(\zeta)|\le K(X)\bigl(\mathrm{Def}_X^{1/2}+\mathrm{Def}_X+n^{-1}\bigr)\bigl(1+|\operatorname{Im}\zeta|^{-2}\bigr),
```

with $`H_n`$ analytic in $`|\zeta|\lt X`$. Now $`\log^+|H_n|\le\log^+|r|+\log^+|r^\sharp|+\log^+|\epsilon_n|+\log3`$. The function $`\log^+|H_n|`$ is subharmonic, and the area means of the right side over disks of radius 1 are bounded by (ii). (The function $`\log(1+|\operatorname{Im}\zeta|^{-2})`$ is locally integrable.) So the $`H_n`$ are bounded on $`|\zeta|\le X-2`$, with

```math
\log^+|H_n(\zeta)|\le K(1+|\zeta|),\qquad K\text{ independent of }X .
```

Pass to a further subsequence with $`H_n\to E`$ locally uniformly and $`u`$ convergent, and let $`X\to\infty`$ along a diagonal. We get an entire function $`E`$ with $`\log^+|E(\zeta)|\le K(1+|\zeta|)`$ and

```math
r_*-r_*^\sharp=E,\qquad r_*=R_*/(iu),
```

off the real line, hence everywhere off the nodes.

On the four rays $`\arg\zeta=\pm\pi/4,\pm3\pi/4`$ and for $`|\zeta|\ge4`$, $`r_*`$ is bounded by (i) below the axis and by $`1+\Lambda/(\operatorname{Im}\zeta-1)`$ above it. So $`E`$ is bounded on these rays. $`E`$ has at most order 1, and the sectors have opening $`\pi/2`$. By the Phragmén-Lindelöf theorem $`E`$ is bounded, so $`E`$ is a constant $`\kappa_0`$. From $`E^\sharp=-E`$ we get $`\overline{\kappa_0}=-\kappa_0`$. Write $`\kappa_0=2i\kappa_1`$ with $`\kappa_1`$ real. On the real line off the nodes $`2i\operatorname{Im}r_*=\kappa_0`$, so $`\operatorname{Im}r_*=\kappa_1`$.

*The constant $`A`$.* By Cauchy's estimate $`|R_*(x+is)-1|=|G'(x+is)|\le\Lambda/(s-1)`$ for $`s\gt 1`$. Since $`r_*(x-is)=\overline{r_*^\sharp(x+is)}=\overline{r_*(x+is)-\kappa_0}`$, the value $`r_*(x-is)`$ differs from $`\overline{1/(iu)}-\overline{\kappa_0}=iu+2i\kappa_1`$ by at most $`\Lambda/(s-1)`$. Multiply by $`iu`$. Then $`R_*(x-is)`$ differs by at most $`\Lambda/(s-1)`$ from $`-u^2-2\kappa_1u=1-u(\bar u+u+2\kappa_1)`$. So put $`A=2\operatorname{Re}u+2\kappa_1`$, which is real. On the real line $`1-iG'=iur_*`$, so $`\bar uG'=-i\bar u-r_*`$ and $`\operatorname{Im}(\bar uG')=-\operatorname{Re}u-\kappa_1=-A/2`$. If $`A\lt 0`$ replace $`(u,A)`$ by $`(-u,-A)`$. Both statements stay true. $`\square`$

## 4. The local inequality

**Proposition 4.1.** Let $`T,\Lambda`$ be given and $`\eta\gt 0`$. There are $`\varepsilon_0\in(0,\eta)`$ and $`W_0`$ such that the following holds for every limit object of Lemma 3.1 with these $`T,\Lambda`$ and every $`W\ge W_0`$. Let $`N`$ be the number of limit nodes in the open interval $`(-W/2,W/2)`$, and

```math
\Gamma=\frac1W\int_{-W/2}^{W/2}G(x+iW^{3/4})dx,\qquad e=\bar u\Gamma .
```

There is a number $`\rho\gt 0`$ with $`\rho\le\frac{2\pi N}W+\eta`$ and

```math
\operatorname{Re}(e^{i\alpha}e)+A\,\frac{h_\rho(\alpha)}\rho\le\Lambda+\eta\quad(|\alpha|\le\tfrac\pi2),\qquad-\operatorname{Re}e+A\,\frac{\pi e^{-\rho}}{2e_0\rho}\le\Lambda+\eta,\tag{4.1}
```

where $`e_0=2.718\ldots`$ is Euler's number in the last fraction.

*Proof.* By (i), $`A\le K`$. Fix parameters in the order $`\Delta`$ large, $`\delta`$ small, $`\varepsilon`$ small, $`W`$ large. $`K`$ depends on $`T`$ and $`\Lambda`$ only, and $`K_\varepsilon`$ may depend on $`\Delta,\delta,\varepsilon`$ too, but neither depends on $`W`$ or $`\alpha`$.

*Nodes and test function.* Let $`W'\in[(1-2\varepsilon)W,(1-\varepsilon)W]`$ be such that $`W'/\Delta`$ is an integer. Work with period $`W'`$ on $`\mathbb R/W'\mathbb Z`$, with $`P=W'/2\pi`$ and $`\kappa(\zeta)=-\log(1-e^{i\zeta/P})`$. The zones are $`[-W'/2,-W'/2+\varepsilon W']`$ and $`[W'/2-\varepsilon W',W'/2]`$. Let $`\mathcal X`$ consist of

* the limit nodes in $`[-W'/2,W'/2)`$ with their multiplicities, at most $`N`$ of them,
* a grid of spacing $`\Delta`$ on the whole period,
* points in the zones, including the ends of the zones, with neighbours at distance at most $`\delta`$ and at most $`2\varepsilon W'/\delta+4`$ in number.

Points that coincide add their multiplicities. Let $`N'`$ be the total number and $`\rho=N'/P`$. Then

```math
\rho\le\frac{2\pi N}{(1-2\varepsilon)W}+\frac{2\pi}\Delta+\frac{4\pi\varepsilon}\delta+\frac{8\pi}{W'}\le\frac{2\pi N}W+\eta
```

in the stated order of choice, because $`N\le KW`$ by tameness. Lemma 2.2 on the circle $`\mathbb R/W'\mathbb Z`$ with $`\sigma=1/P`$ gives a probability measure $`m=\sum m_k\delta_{y_k}`$ with at most $`N'`$ atoms and $`V`$ with

```math
\varphi(x)=\operatorname{Re}\Phi(x)\le V,\qquad\Phi(\zeta)=e^{i\alpha}\int\kappa(y-\zeta+i)dm(y),
```

such that $`\varphi-V`$ vanishes to order at least $`2k`$ at each point of $`\mathcal X`$ of multiplicity $`k`$. $`\Phi`$ is analytic in $`\operatorname{Im}\zeta\lt 1`$ and tends to 0 as $`\operatorname{Im}\zeta\to-\infty`$. By Lemmas 2.1 and 2.3, with $`N'=\rho P`$,

```math
VP\ge\frac{h_\rho(\alpha)}\rho\ (|\alpha|\le\tfrac\pi2),\qquad VP\ge\frac{\pi e^{-\rho}}{2e_0\rho}\ (\alpha=\pi).\tag{4.2}
```

*Upper bound for $`V`$.* Average $`\varphi=V`$ over the grid of spacing $`\Delta`$, which has $`N_0=W'/\Delta`$ points. The average of $`\kappa(y-x+i)`$ over $`x`$ in the grid is $`-\frac1{N_0}\log(1-e^{-N_0/P}\omega)`$ with $`|\omega|=1`$. So

```math
0\lt V\le\frac{\Delta}{W'}\bigl(-\log(1-e^{-2\pi/\Delta})\bigr)\le\frac{K_\varepsilon}W .\tag{4.3}
```

*Typical points.* We remove four exceptional sets from the period, each of length at most $`\varepsilon W'/10`$. The constants are written out, and only (V) of Section 3 is used.

(E1) *Size of $`\Phi`$ below the axis.* Let $`g=V-\Phi`$ in $`\operatorname{Im}\zeta\le0`$. It is analytic across the real line, has period $`W'`$ and tends to $`V`$ as $`\operatorname{Im}\zeta\to-\infty`$. On the real line $`\operatorname{Re}g=V-\varphi\ge0`$, so $`\operatorname{Re}g\gt 0`$ in $`\operatorname{Im}\zeta\lt 0`$ by the maximum principle. Let $`g^{1/2}`$ be the root with $`|\arg g^{1/2}|\le\pi/4`$, and $`G_1=\operatorname{Re}g^{1/2}\ge0`$. Then $`|g|^{1/2}\le\sqrt2\,G_1`$, and the mean of $`G_1`$ over the real period is its value $`V^{1/2}`$ at $`-i\infty`$. $`G_1(x-is)`$ is the periodic Poisson integral of $`G_1`$ on the real line. The Poisson kernel is even, decreasing in $`|x|`$ and of mass 1, so it is an average of normalised indicators of centred intervals. Hence if $`G_1(x-is)\gt \beta`$ for some $`s\ge0`$, then $`\int_{x-\ell}^{x+\ell}G_1\gt 2\beta\ell`$ for some $`\ell\in(0,W'/2]`$ (for $`s=0`$ by continuity). By (V) this happens on a set of length at most $`6W'V^{1/2}/(2\beta)`$. With $`\beta=30V^{1/2}/\varepsilon`$ this is $`\varepsilon W'/10`$. Outside this set $`|g(x-is)|\le2\beta^2=1800V/\varepsilon^2`$, so

```math
\sup_{s\ge0}|\Phi(x-is)|\le1801\,V/\varepsilon^2 .
```

(E2) *Mass of $`m`$ near $`x`$.* By (V) for $`m`$ on the period with $`B=60/(\varepsilon W')`$, outside a set of length at most $`\varepsilon W'/10`$ we have $`m([x-\ell,x+\ell])\le60\ell/(\varepsilon W')`$ for all $`0\lt \ell\le W'/2`$.

(E3) *Limit nodes near $`x`$.* By tameness there are at most $`2TW`$ limit nodes in $`[-2W,2W]`$. Take $`W'\ge W/2`$. By (V) for their counting measure with $`B=240T/\varepsilon`$, outside a set of length at most $`12TW\varepsilon/(240T)\le\varepsilon W'/10`$ there are at most $`240T\ell/\varepsilon`$ limit nodes in $`[x-\ell,x+\ell]`$ for all $`0\lt \ell\le W`$ and $`|x|\le W/2`$. For $`\ell\gt W`$ there are at most $`T(|x|+\ell)\le2T\ell`$, by tameness.

(E4) *Distances.* The limit nodes in $`[-2W,2W]`$ and the atoms $`y_k`$ modulo $`W'`$ are at most $`N_1=2TW+N'\le K_\varepsilon W`$ points. Put $`c_\varepsilon=\varepsilon W'/(20N_1)`$, which is bounded below independently of $`W`$. The points $`x`$ at distance less than $`c_\varepsilon`$ from one of them have length at most $`2c_\varepsilon N_1=\varepsilon W'/10`$.

Each zone has length $`\varepsilon W'`$, and the four sets have total length at most $`4\varepsilon W'/10`$. So there are $`x_-`$ in the left and $`x_+`$ in the right zone outside all of them. Let $`I=[x_-,x_+]`$. On the vertical half lines above $`x_\pm`$ we have:

* $`|R_*(x_\pm+is)|\le K_\varepsilon`$ for $`s\ge0`$. For $`s\ge a`$ this is $`|R_*|\le C_1`$. For $`0\le s\lt a`$ use (3.1) in the limit. By (E3) at most $`240T/\varepsilon`$ limit nodes are within distance 1, and by (E4) each contributes at most $`\frac12\log(1+K/c_\varepsilon^2)`$. The others contribute at most $`\sum K|x_\pm-t_j|^{-2}`$, which is at most $`KT/\varepsilon`$ by (E3) and summation over dyadic distances. Hence $`|G'|\le K_\varepsilon`$ for $`0\le s\le2`$, and $`|G|\le K_\varepsilon`$ for $`s\ge0`$. Also $`|G'|\le\Lambda/(s-1)`$ for $`s\ge2`$.
* $`|\Phi'(x_\pm+is)|\le K_\varepsilon\log W/W`$ for $`s\ge0`$, where $`\Phi'`$ is continued meromorphically. Indeed

```math
\Phi'(\zeta)=-\frac{ie^{i\alpha}}P\sum_km_k\frac{Y_k}{1-Y_k},\qquad Y_k=e^{i(y_k-\zeta+i)/P},\tag{4.4}
```

and $`|Y/(1-Y)|\le K+KP/\operatorname{dist}(\zeta,y_k+i+W'\mathbb Z)`$. The distance is at least $`|x_\pm-y_k|`$ modulo the period, which is at least $`c_\varepsilon`$ by (E4). By (E2) the atoms at distance between $`2^jc_\varepsilon`$ and $`2^{j+1}c_\varepsilon`$ contribute at most $`\frac{120}{\varepsilon W'}`$ to $`\sum m_k/|x_\pm-y_k|`$. There are at most $`K_\varepsilon\log W`$ such $`j`$.
* $`|\Phi^\sharp(x_\pm+is)|=|\Phi(x_\pm-is)|\le K_\varepsilon V`$ for $`s\ge0`$ by (E1), and so $`|\Phi(x_\pm+is)|\le K_\varepsilon\log W/W`$ for $`0\le s\le1`$.

*The identity.* The function $`f=\frac12(\Phi+\Phi^\sharp)-V`$ is analytic in $`|\operatorname{Im}\zeta|\lt 1`$ and equals $`\varphi-V`$ on the real line. At a limit node of multiplicity $`k`$ in $`I`$ it vanishes to order at least $`2k`$, and $`G'=i(R_*-1)`$ has there a pole of order at most $`k`$. So $`G'f`$ is analytic on $`I`$ and, by (3.2),

```math
\operatorname{Im}\Bigl(\bar u\int_IG'f\,dx\Bigr)=\frac A2\int_I(V-\varphi)dx .\tag{4.5}
```

*Lower bound of the right side.* Since $`\varphi`$ has mean zero over the period, $`\int_I(V-\varphi)=VW'-\int_{O}(V-\varphi)`$ with $`O`$ the complement of $`I`$ in the period, which lies in the zones. In a cell $`[b,b']`$ between neighbours of $`\mathcal X`$ in the zones, $`b'-b\le\delta`$, $`\varphi(b)=V`$ and $`\varphi'(b)=0`$. So $`V-\varphi\le\frac12\delta^2\max|\varphi''|`$ on the cell. As $`|\kappa''(t+i)|\le K/(1+t^2)`$ for $`|t|\le W'/2`$, and the maximum of $`1/(1+t^2)`$ over an interval of length at most 1 is at most 3 times its minimum, summing over the cells gives

```math
\int_O(V-\varphi)\le K\delta^2\int dm(y)\int\frac{dt}{1+t^2}\le K\delta^2 .
```

Hence the right side of (4.5) is at least $`\pi AVP-K\delta^2`$.

*Evaluation of the left side.* Move the path $`I`$ to the path that goes from $`x_-`$ up to $`x_-+\frac i2`$, then to $`x_++\frac i2`$ and down to $`x_+`$. On the vertical parts $`|G'f|\le K_\varepsilon\log W/W`$. On the horizontal part $`I+\frac i2`$ split $`f`$.

(1) *The part with $`\frac12\Phi^\sharp-V`$.* The constant gives $`-V[G]=O(K_\varepsilon V)`$. For $`\Phi^\sharp`$, which is analytic in $`\operatorname{Im}\zeta\gt -1`$, move the path up to height $`W'`$. The sides contribute at most $`K_\varepsilon V(K_\varepsilon+\int_2^{W'}\frac{\Lambda ds}{s-1})\le K_\varepsilon\log W/W`$. For the top, the Fourier coefficients of $`\Phi`$ are twice those of $`\varphi`$, and $`\frac1{W'}\int|\varphi|\le2V`$. So

```math
|\widehat\Phi_l|\le4V,\qquad\text{so}\qquad|\widetilde m_l|\le4V\,l\,e^{l/P}\quad(l\ge1),\tag{4.6}
```

where $`\Phi(\zeta)=e^{i\alpha}\sum_{l\ge1}\frac{e^{-l/P}}l\widetilde m_le^{-il\zeta/P}`$. Hence $`|\Phi^\sharp(x+iW')|\le4V\sum_{l\ge1}e^{-2\pi l}\le V`$, and the top contributes at most $`W'\cdot\frac{\Lambda}{W'-1}\cdot V`$.

(2) *The part with $`\frac12\Phi`$.* Integrate by parts. The boundary terms $`\frac12G\Phi`$ at $`x_\pm+\frac i2`$ are at most $`K_\varepsilon\log W/W`$. There remains $`-\frac12\int_{I+i/2}G\Phi'd\zeta`$. By (4.4) $`\Phi'`$ is meromorphic with simple poles at $`y_k+i`$ modulo the period and residues $`-e^{i\alpha}m_k`$. Move the path up to height $`H=W^{3/4}`$. The sides contribute at most $`HK_\varepsilon\log W/W`$. The residues give

```math
2\pi i\sum_{y_k\in I}\tfrac12e^{i\alpha}m_kG(y_k+i)=\pi ie^{i\alpha}S,\qquad|S|\le\Lambda .
```

At height $`H`$ we expand (4.4) in powers of $`1/Y_k`$. As $`\frac{Y}{1-Y}=-\sum_{l\ge0}Y^{-l}`$,

```math
\Phi'(\zeta)=\frac{ie^{i\alpha}}P\Bigl[1+\sum_{l\ge1}\overline{\widetilde m_l}\,e^{l/P}e^{il\zeta/P}\Bigr].
```

By (4.6) the sum is at most $`4V\sum_l l\,e^{(2-H)l/P}\le K_\varepsilon W^{-1}P^2/(H-2)^2\le K_\varepsilon W^{-1/2}`$. So

```math
-\tfrac12\int_{I+iH}G\Phi'd\zeta=-\pi ie^{i\alpha}\,\frac1{W'}\int_{I+iH}G\,d\zeta+O(K_\varepsilon W^{-1/2})=-\pi ie^{i\alpha}\Gamma+O(K\varepsilon+K_\varepsilon W^{-1/2}),
```

because $`|G|\le\Lambda`$ and $`I`$ and $`(-W/2,W/2)`$ differ by length at most $`K\varepsilon W`$.

*Conclusion.* Altogether $`\int_IG'f=\pi ie^{i\alpha}(S-\Gamma)+O(K\varepsilon+K_\varepsilon W^{-1/4}\log W)`$. Insert this into (4.5) and divide by $`\pi`$:

```math
\operatorname{Re}(e^{i\alpha}\bar u\Gamma)+AVP\le\Lambda+K\delta^2+K\varepsilon+K_\varepsilon W^{-1/4}\log W .
```

With (4.2) and the stated order of choice this is (4.1). The errors do not depend on $`\alpha`$ or on the limit object. $`\square`$

## 5. The certificate

Put $`c=L/(L+\frac1{e_0-1})=0.44075\ldots`$, and let $`\kappa_i,d_i`$ $`(1\le i\le13)`$ be

| $`i`$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $`\kappa_i`$ | .02 | .08 | .25 | .5 | .8 | 1.2 | 1.8 | 2.6 | 3.8 | 5.5 | 8 | 11 | 15 |
| $`d_i`$ | .0206 | .0617 | .0489 | .029 | .0264 | .0258 | .0292 | .0263 | .0204 | .0187 | .0172 | .0051 | $`d_{13}`$ |

with $`d_{13}=0.0254\ldots`$ defined by $`\sum\kappa_id_i=c/L`$. Then $`\mu=c+\sum d_i\lt 0.796`$. For complex $`\xi`$ and $`A\ge0`$ let

```math
\mathcal G(A,\xi)=1+c\log A+\sum_id_i\log|1+\kappa_i\xi| .
```

**Lemma 5.1.** Let $`A\ge0`$, $`\rho\gt 0`$ and $`|e|\le L`$ satisfy

```math
\operatorname{Re}(e^{i\alpha}e)+A\frac{h_\rho(\alpha)}\rho\le L\ (|\alpha|\le\tfrac\pi2),\qquad-\operatorname{Re}e+A\frac{\pi e^{-\rho}}{2e_0\rho}\le L .
```

Then $`\rho\ge\mathcal G(A,eA)`$.

*Proof.* If $`A=0`$ the right side is $`-\infty`$. Let $`A=e^s`$. Both left sides decrease strictly in $`\rho`$, since $`h_\rho(\alpha)`$ and $`e^{-\rho}`$ do. So it is enough to show that for $`\rho=\mathcal G(A,eA)\gt 0`$, or for some larger $`\rho`$, one of the left sides is at least $`L`$. The hypotheses are symmetric under $`e\mapsto\bar e`$, so let $`y=\operatorname{Im}e\ge0`$. We use three tests. For $`|\omega|=1`$ let $`z=e-\frac A\rho\log(1-e^{-\rho}\omega)`$.

* (T1) $`\operatorname{Re}z\ge0`$ and $`|z|\ge L`$. Take $`\alpha=-\arg z\in[-\pi/2,\pi/2]`$. The first left side is at least $`\operatorname{Re}(e^{i\alpha}z)=|z|`$.
* (T2) $`\operatorname{Im}z\ge L`$. Take $`\alpha=-\pi/2`$.
* (T3) $`-\operatorname{Re}e+A\pi e^{-\rho}/(2e_0\rho)\ge L`$.

*Small $`A`$.* For $`s\le-2.75`$, $`\mathcal G\le1+cs+\sum d_i\log(1+\kappa_iLe^s)\lt 0`$, as the program checks at $`s=-2.75`$. The bound increases in $`s`$.

*Large $`A`$.* Let $`s\ge10`$. Then $`\mathcal G\le g_1+\mu s`$ with $`g_1=1+\sum d_i\log(\kappa_iL+e^{-10})`$. Take (T2) at $`\rho=g_1+\mu s`$. As $`h_\rho(\pi/2)=\arcsin e^{-\rho}\ge e^{-\rho}`$ and $`y\ge0`$, the left side is at least $`\frac{e^{(1-\mu)s-g_1}}{g_1+\mu s}`$. This increases in $`s`$ for $`s\ge10`$, because $`(1-\mu)(g_1+10\mu)\gt \mu`$, and is larger than $`L`$ at $`s=10`$. The program checks both numbers.

*Middle range, near the contact point.* At $`s=0`$, $`e=0`$ we have $`\mathcal G=1`$ and $`z=L`$ for $`\omega=1`$. So equality holds there. Let $`|s|\le.002`$, $`|\operatorname{Re}e|\le.001`$, $`0\le y\le.001`$, and use (T1) with $`\rho=\mathcal G`$ and $`\omega=e^{i\psi}`$, $`\tan(\psi/2)=\frac72y`$. The function $`|z|^2-L^2`$ of $`(s,\operatorname{Re}e,y)`$ is smooth in the box. It vanishes at 0 together with its gradient. For the gradient: $`T(\rho)=-\log(1-e^{-\rho})/\rho`$ has $`T(1)=L`$ and $`T'(1)=-L-\frac1{e_0-1}=-L/c`$. In direction $`s`$ the derivative of $`\operatorname{Re}z`$ is $`L+T'(1)c=0`$. In direction $`\operatorname{Re}e`$ it is $`1+T'(1)\sum d_i\kappa_i=1-\frac Lc\cdot\frac cL=0`$. In direction $`y`$ it is 0 by symmetry. As $`\operatorname{Im}z=0`$ at 0, the gradient of $`|z|^2`$ is 0. The program encloses the Hessian over the whole box in interval arithmetic and finds its leading principal minors positive. So $`|z|\ge L`$ in the box.

*Middle range, the rest.* The program covers the remaining set of $`(s,e)`$, $`-2.75\le s\le10`$, $`|e|\le L`$, $`y\ge0`$, by boxes. In each box it proves in interval arithmetic that $`\mathcal G\le0`$, or that one of (T1), (T2), (T3) holds for all points of the box, with $`\rho`$ equal to $`\mathcal G`$ or to a positive upper bound of it. $`\square`$

## 6. Proof of Theorem 1

Suppose $`\liminf\Lambda_n\lt L`$. Pass to a subsequence with $`\Lambda_n\le\Lambda\lt L`$, $`\Lambda\gt L/2`$. Fix $`\Lambda_1\in(\Lambda,L)`$ and $`\tau=L/\Lambda_1\in(1,2)`$. Let $`\eta\in(0,\Lambda_1-\Lambda)`$ and $`T`$ be parameters. For $`s\ge4`$, $`W\gt 0`$ and $`|z|\le1`$ put

```math
q(z)=q_n(e^{-s/n}z),\qquad\gamma_W(z)=\frac1W\int_{-W/2}^{W/2}G_n\bigl(e^{(ix-H)/n}z\bigr)dx,\quad H=\max(1,W^{3/4}).
```

Both are analytic in a neighbourhood of the closed disk. By (1.3) $`q(0)=1`$. Also $`\gamma_W(0)=0`$ and $`|\gamma_W|\le\Lambda`$. On the circle let

```math
g_W=\mathcal G(\tau|q|,\tau^2\gamma_Wq)=1+c\log(\tau|q|)+\sum_id_i\log|1+\kappa_i\tau^2\gamma_Wq| .
```

Jensen's inequality for the analytic functions $`q`$ and $`1+\kappa_i\tau^2\gamma_Wq`$, which are 1 at 0, gives

```math
\int g_Wdx\ge1+c\log\tau .\tag{6.1}
```

Let $`\rho_W(\theta)=\lambda_n([\theta-\frac W{2n},\theta+\frac W{2n}])\cdot\frac{2\pi n}W`$ be the window density of the cuts. If the window has $`N`$ cuts then $`\rho_W=2\pi N/W`$.

**Lemma 6.1.** Let $`T`$, $`\eta`$ and $`\beta\in(0,1)`$ be given. For all large $`s`$ there are $`n_0`$, $`X`$ and $`\delta'\gt 0`$ such that $`g_W(\theta)\le\rho_W(\theta)+3\eta`$ for all $`n\ge n_0`$ in the subsequence, all $`W\in[\beta s,s/\beta]`$ and all $`T`$-tame $`\theta`$ with $`\mathrm{Def}_X(\theta)\le\delta'`$.

*Proof.* Let $`B=B(T)`$ bound $`|q|`$ at $`T`$-tame points, by (i) of Section 3. There is $`\nu=\nu(T,\eta)\gt 0`$ such that $`g_W\le0`$ if $`|q|\le\nu`$ or if $`|1+\kappa_i\tau^2\gamma_Wq|\le\nu`$ for some $`i`$. On the set where these numbers exceed $`\nu/2`$ and $`|q|\le B+1`$, the function $`\mathcal G(\tau|q|,\tau^2\gamma q)`$ is uniformly continuous in $`(q,\gamma)`$. So there is $`\eta'\in(0,\eta)`$ such that changes of $`q`$ and $`\gamma`$ by at most $`\eta'`$ change it by at most $`\eta`$ when it starts from a point with values above $`\nu`$.

Apply Proposition 4.1 with $`\eta'`$ in place of $`\eta`$. Let $`s`$ be so large that $`\beta s\ge W_0`$ and $`\Lambda/(s-1)\le\eta'`$. Suppose the claim fails for this $`s`$. Then there are $`n\to\infty`$, $`W_n\to W\in[\beta s,s/\beta]`$ and $`T`$-tame $`\theta_n`$ with $`\mathrm{Def}_X(\theta_n)\to0`$ for all $`X`$ and $`g_{W_n}(\theta_n)\gt \rho_{W_n}(\theta_n)+3\eta`$. In particular $`g_{W_n}\gt 0`$, so all the numbers above exceed $`\nu`$. Pass to a limit by Lemma 3.1. Then $`\gamma_{W_n}\to\Gamma`$ by the uniform convergence of $`G_n`$ on compact subsets of $`\operatorname{Im}\zeta\gt 1`$. Next $`q\to q_*=\overline{1-R_*(-is)}`$, and $`|q_*-\bar uA|\le\Lambda/(s-1)\le\eta'`$. The number $`N`$ of limit nodes in the open window is at most the number of cuts in the windows for large $`n`$, so $`2\pi N/W\le\liminf\rho_{W_n}(\theta_n)`$.

Take $`\rho`$ from Proposition 4.1 and multiply (4.1) by $`\tau`$. As $`\tau(\Lambda+\eta')\le L`$ and $`\tau|e|\le L`$, Lemma 5.1 applies to $`\tau e,\tau A,\rho`$. With $`e=\bar u\Gamma`$ it gives

```math
\rho\ge\mathcal G(\tau A,\tau^2eA)=\mathcal G(\tau|\bar uA|,\tau^2\Gamma\cdot\bar uA)\ge\mathcal G(\tau|q_*|,\tau^2\Gamma q_*)-\eta=\lim g_{W_n}(\theta_n)-\eta .
```

Since $`\rho\le\liminf\rho_{W_n}+\eta`$, this contradicts $`g_{W_n}\gt \rho_{W_n}+3\eta`$. $`\square`$

**The bad set.** Let $`E`$ be the set of $`\theta`$ that are not $`T`$-tame or have $`\mathrm{Def}_X(\theta)\gt \delta'`$. By condition (P), $`|E|\le K/T+o(1)`$. On all of the circle $`|q|\le1+|R|`$ at the point $`e^{s/n}e^{i\theta}`$. By (1.5), $`\log(1+|q|)\le K+a\rho_s`$. Here and below $`K`$ is absolute, as $`L/2\lt \Lambda\lt L`$ and $`\tau\lt 2`$. So

```math
g_W\le K+\mu\log(1+|q|)\le K+\mu a\rho_s\le K+\rho_s,\tag{6.2}
```

because $`\mu a\lt 0.796\cdot1.2\lt 1`$.

**Mixture of windows.** The kernel $`k_s`$ is even, decreasing in $`|x|`$ and has mass 1. So there is a probability measure $`\nu_s`$ on $`(0,2\pi n]`$ with

```math
k_s=\int\frac{2\pi n}W\,1_{|x|\le W/2n}\,\nu_s(dW),\qquad\rho_s=\int\rho_W\,\nu_s(dW).
```

By (1.6), $`\nu_s(W\lt \beta s)\le\frac{\beta s}{2\pi n}k_s(0)\le K\beta`$. A window with $`W\gt s/\beta`$ has half of its mass at $`|t|\ge W/4`$, so $`\nu_s(W\gt s/\beta)\le2\int_{|t|\ge s/4\beta}k_sdx\le K\beta`$. Let $`\mathcal W=[\beta s,s/\beta]`$, so $`\nu_s(\mathcal W)\ge1-K\beta`$.

**Conclusion.** Integrate (6.1) over $`\mathcal W`$. Use Lemma 6.1 off $`E`$ and (6.2) on $`E`$:

```math
(1-K\beta)(1+c\log\tau)\le\int_{\mathcal W}\nu_s(dW)\int g_Wdx\le\int_{E^c}\rho_sdx+3\eta+\int_E(K+\rho_s)dx\le1+3\eta+K|E| .
```

Here we used $`\rho_W\ge0`$ and $`\int\rho_sdx=1`$. Choose first $`\beta`$ and $`\eta`$ small and $`T`$ large, then $`s`$ large, then $`n`$ large. The number $`\tau\gt 1`$ is fixed, so this is a contradiction. $`\square`$

## 7. Proof of Theorem 2

Let $`nD`$ be bounded, so $`\Lambda_n\le\Lambda`$. Fix $`T`$ and $`X\ge1`$. We show $`\mathrm{Def}_X\to0`$ uniformly on the $`T`$-tame points that lie outside an exceptional set of measure $`o(1)`$. The points that are not $`T`$-tame have measure at most $`K/T`$ and $`T`$ is arbitrary, so (P) follows. In case (c) the exceptional jumps are those of (b), as shown below. The exceptional set consists of the points for which the window $`|t|\le2X`$ meets an end of one of the $`o(n)`$ exceptional sectors or an exceptional jump. Each cut excludes a set of measure at most $`KX/n`$, so the total is $`o(1)`$. From now on $`\theta_0`$ is not in this set. At a $`T`$-tame point there are at most $`k_0=2TX`$ cuts with $`|t_j|\le2X`$. If all jumps of $`M`$ at cuts with $`|t_j|\le X`$ are at most $`\phi`$, then $`p=Me^{-2i\theta}`$ differs from its value at the centre by at most $`k_0\phi+2X/n`$ on the window. Hence

```math
\mathrm{Def}_X\le n^2\cdot\frac{2X}n\,(k_0\phi+2X/n)^2 .\tag{7.1}
```

*(b)* Here $`\phi=\phi_n=o(n^{-1/2})`$ and (7.1) tends to 0.

*(c)* Let $`S_n`$ be the total jump, so $`S_n=o(n^{1/2})`$. Also $`S_n\ge|C|\ge2`$. Put $`\phi_n=(S_n/n)^{1/2}n^{-1/4}`$. Then $`\phi_nn^{1/2}=(S_nn^{-1/2})^{1/2}\to0`$, and at most $`S_n/\phi_n=n\,(S_nn^{-1/2})^{1/2}=o(n)`$ jumps are larger than $`\phi_n`$. So (b) holds.

*(a)* The residue of $`R`$ at $`\zeta=t_j`$ is $`inc_j`$. By (iii) of Section 3, for $`|t_j|\le X`$,

```math
n|c_j|\prod_{i\ne j,|t_i|\le2X}|t_i-t_j|\le K(X,T).
```

Distinct cuts in $`|t|\le2X`$ satisfy $`|t_i-t_j|\ge n\cdot n^{-1-\varepsilon_n}=n^{-\varepsilon_n}`$. So $`|M_j-M_{j-1}|=|C||c_j|\le4\pi K(X,T)\,n^{-1+k_0\varepsilon_n}`$, and (7.1) is at most $`K(X,T)\,n^{-1+2k_0\varepsilon_n}\to0`$. $`\square`$

To combine the theorems, take a sequence in class (a), (b) or (c) and a subsequence along which $`nD`$ tends to its lower limit. If the limit is finite, Theorem 2 gives (P) on the subsequence and Theorem 1 applies. The upper bound is the regular design, for which $`nD\to2L/\log2`$ (Zhang and Cui). Its widths are $`2\pi/n`$ and its jumps have modulus $`2\sin(2\pi/n)`$, so (a), (b) and (c) hold.
