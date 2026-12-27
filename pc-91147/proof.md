# The coherent spherical dark-trap bound is reached to relative order $`R^{-2/3}`$, and this order is exact

## 1. Statement

Lengths are in inverse wavenumbers, $`d\sigma=d\Omega/(4\pi)`$, and all norms $`\|\cdot\|_p`$ on $`S^2`$ use $`d\sigma`$. A spectrum $`a\in L^2(S^2,\mathbb C^3)`$ is admissible when $`s\cdot a=0`$ almost everywhere, $`\int a\,d\sigma=0`$ and $`\int|a|^2d\sigma=1`$. Put $`E_a(x)=\int a(s)e^{is\cdot x}d\sigma(s)`$ and

```math
B(R)=\sup_a\min_{\omega\in S^2}|E_a(R\omega)|^2,\qquad U(R)=\max_{\ell\ge0}j_\ell(R)^2 .
```

Let $`a_1'=-1.0187929716\ldots`$ be the largest zero of $`\mathrm{Ai}'`$, and let $`\kappa=2^{2/3}|a_1'|=1.6172\ldots`$

**Theorem 1 (the question, answer yes).** There are finite $`C,R_0`$ with $`1-B(R)/U(R)\le CR^{-2/3}`$ for every real $`R\ge R_0`$.

**Theorem 2 (explicit constant).** $`\displaystyle\limsup_{R\to\infty}R^{2/3}\bigl(1-B(R)/U(R)\bigr)\le\tfrac{35}{24}\kappa\lt 2.3585`$. So every $`C\ge2.3585`$ is allowed in Theorem 1, with $`R_0`$ depending on $`C`$.

**Theorem 3 (the order is exact).** There are $`c\gt 0`$ and $`R_1`$ such that for every real $`R\ge R_1`$ and every $`a`$ with $`s\cdot a=0`$ and $`\|a\|_2=1`$,

```math
\min_\omega|E_a(R\omega)|^2\le(1-cR^{-2/3})\,U(R).
```

Hence $`cR^{-2/3}\le1-B(R)/U(R)\le CR^{-2/3}`$ for all large $`R`$.

Theorem 3 needs no darkness and no restriction on angular orders. Its constant $`c`$ comes from a compactness argument and is not explicit. $`R_0`$ and $`R_1`$ are not computed either.

Notation: $`h=R^{-2/3}`$. $`C`$ is a constant that may change from line to line and never depends on $`R`$. $`\mu_\ell=\ell+\frac12`$, so $`j_\ell(R)=\sqrt{\pi/(2R)}\,J_{\mu_\ell}(R)`$. $`\Delta`$ is the Laplacian of $`S^2`$, $`\nabla`$ its gradient, $`u_\ell`$ the degree-$`\ell`$ part of $`u`$, and $`L=-i\,\omega\times\nabla`$. The unit vectors $`\hat\theta,\hat\varphi`$ belong to the polar axis $`z`$, with $`\hat\theta\times\hat\varphi=\omega`$. Points of $`S^2`$ are $`\omega=(x,y,z)`$.

## 2. Bessel functions near the transition

**Lemma 1.** For every $`c_0`$ and all integers $`j,k\ge0`$ there is $`C`$ such that for $`R\ge1`$ and real $`|\mu-R|\le c_0R^{1/3}`$, $`\mu\geq 0`$,

```math
|\partial_\mu^k\partial_R^jJ_\mu(R)|\le CR^{-(1+j+k)/3},\qquad |\partial_\mu^k(\partial_R+\partial_\mu)J_\mu(R)|\le CR^{-(4+k)/3}.
```

Moreover $`R^{(1+k)/3}\partial_\mu^kJ_\mu(R)\big|_{\mu=R+\zeta R^{1/3}}\to2^{(1+k)/3}\mathrm{Ai}^{(k)}(2^{1/3}\zeta)`$, uniformly for $`|\zeta|\le c_0`$.

*Proof.* Schläfli's integral (DLMF 10.9.17) is $`J_\mu(R)=\frac1{2\pi i}\int_{\infty-i\pi}^{\infty+i\pi}e^{R\sinh t-\mu t}dt`$. By Cauchy's theorem take the path made of the rays $`t=ue^{\pm i\pi/3}`$, $`0\le u\le u_0=2\pi/\sqrt3`$, continued by the half-lines $`t=v\pm i\pi`$, $`v\ge v_0=\pi/\sqrt3`$.

On the upper ray put $`f(u)=\mathrm{Re}(\sinh t-t)=\sum_{n\ge1}\frac{u^{2n+1}\cos((2n+1)\pi/3)}{(2n+1)!}`$. The cosines are $`-1,\frac12,\frac12`$, repeated. For $`u\le u_0`$ we have $`u^2\le4\pi^2/3\lt 13.16`$. The terms of order $`9,11,13`$ add up to $`-\frac{u^9}{9!}\bigl(1-\frac{u^2}{220}-\frac{u^4}{34320}\bigr)\le0`$, and the later groups of three are negative for the same reason, with smaller corrections. Therefore

```math
\frac{f(u)}{u^3}\le-\frac16+\frac{u^2}{240}+\frac{u^4}{10080}\le-0.094\lt -\frac1{12}.\tag{2.1}
```

The integrand on the ray has modulus at most $`\exp(-Ru^3/12+|\mu-R|u/2)`$. On the half-lines $`\mathrm{Re}(R\sinh t-\mu t)=-R\sinh v-\mu v\le-R\sinh v`$. Derivatives insert factors $`(-t)^k\sinh^jt`$, or $`(-t)^k(\sinh t-t)`$ for $`\partial_R+\partial_\mu`$. On the ray $`|\sinh t|\le Cu`$ and $`|\sinh t-t|\le Cu^3`$. Since $`\int_0^\infty u^p\exp(-Ru^3/12+c_0R^{1/3}u/2)du\le C R^{-(p+1)/3}`$ and the half-lines contribute $`O(e^{-R})`$, both bounds follow.

For the limit substitute $`t=R^{-1/3}\tau`$ on the rays. The integrand of $`R^{(1+k)/3}\partial^k_\mu J_\mu`$ tends to $`(-\tau)^ke^{\tau^3/6-\zeta\tau}`$ and is dominated by $`|\tau|^k\exp(-|\tau|^3/12+c_0|\tau|/2)`$. So the limit is $`\frac1{2\pi i}\int(-\tau)^ke^{\tau^3/6-\zeta\tau}d\tau`$ over $`\infty e^{-i\pi/3}\to\infty e^{i\pi/3}`$. With $`\tau=2^{1/3}w`$ and DLMF 9.5.4 this equals $`2^{(1+k)/3}\mathrm{Ai}^{(k)}(2^{1/3}\zeta)`$. Convergence is uniform because the limit functions and the prelimit functions are equicontinuous in $`\zeta`$ by the same domination. $`\square`$

**Lemma 2 (global maximum).** For large $`R`$ the function $`\mu\mapsto|J_\mu(R)|`$ on $`[\frac12,\infty)`$ has a maximizer $`\nu=\nu(R)`$, and every maximizer satisfies $`\nu=R-(\frac\kappa2+o(1))R^{1/3}`$. In particular $`\partial_\mu J_\mu(R)|_{\mu=\nu}=0`$ and $`|J_\nu(R)|\ge c_1R^{-1/3}`$ with $`c_1\gt 0`$. Also

```math
U(R)\le\frac{\pi}{2R}J_\nu(R)^2.\tag{2.2}
```

For every $`\delta\gt 0`$ there is $`q\lt 1`$ such that for large $`R`$, $`J_\mu(R)^2\le qJ_\nu(R)^2`$ when $`\mu\ge\frac12`$ and $`|\mu-\nu|\ge\delta R^{1/3}`$. There are $`\delta_0,c_2\gt 0`$ such that for large $`R`$ the function $`f(\mu)=J_\mu(R)^2`$ satisfies $`f''\le-c_2R^{-4/3}`$ on $`|\mu-\nu|\le\delta_0R^{1/3}`$.

*Proof.* (i) *Airy function.* On $`x\lt 0`$, $`H=\mathrm{Ai}^2+\mathrm{Ai}'^2/|x|`$ has derivative $`\mathrm{Ai}'^2/x^2\ge0`$ by $`\mathrm{Ai}''=x\mathrm{Ai}`$, and $`H`$ is not constant on any interval. So for $`x\lt a_1'`$, $`\mathrm{Ai}(x)^2\le H(x)\lt H(a_1')=\mathrm{Ai}(a_1')^2`$. On $`(a_1',\infty)`$ $`\mathrm{Ai}`$ is positive and strictly decreasing. Hence $`\mathrm{Ai}^2`$ has its unique global maximum at $`a_1'`$, and there $`(\mathrm{Ai}^2)''=2a_1'\mathrm{Ai}(a_1')^2\lt 0`$.

(ii) *Orders above the window.* Let $`\mu\ge R+c_0R^{1/3}`$. On the rays of Lemma 1 the integrand is at most $`\exp(-(\mu-R)u/2)`$. So $`|J_\mu(R)|\le\frac1\pi\frac{2}{\mu-R}+Ce^{-R}\le\frac{1}{c_0}R^{-1/3}`$ for large $`R`$.

(iii) *Orders below the window.* Let $`\frac12\le\mu\le R-c_0R^{1/3}`$ and $`\mu=R\cos\beta`$, $`0\lt \beta\lt \frac\pi2`$. By DLMF 10.9.6, $`|J_\mu(R)|\le\frac1\pi\bigl|\int_0^\pi\cos\phi\,d\tau\bigr|+\frac1{\pi R}`$ with $`\phi=\mu\tau-R\sin\tau`$. We use two standard facts. If $`\phi'`$ is monotone and $`|\phi'|\ge\lambda`$ on an interval, then $`|\int\cos\phi|\le3/\lambda`$, by writing $`\cos\phi=(\sin\phi)'/\phi'`$ and integrating by parts. If $`\phi''\ge\lambda`$, then $`|\int\cos\phi|\le7\lambda^{-1/2}`$, by removing the interval where $`|\phi'|\lt \sqrt{3\lambda}`$, whose length is at most $`2\sqrt{3/\lambda}`$, and using the first fact on the rest.

On $`[\beta/2,\pi-\beta/2]`$, $`\phi''=R\sin\tau\ge R\sin(\beta/2)\ge\frac12R\sin\beta`$. On $`[0,\beta/2]`$, $`\phi'=R(\cos\beta-\cos\tau)`$ is monotone and $`|\phi'|\ge R(\cos\frac\beta2-\cos\beta)=2R\sin\frac{3\beta}4\sin\frac\beta4\ge0.15\,R\sin^2\beta`$. On $`[\pi-\beta/2,\pi]`$, $`\phi'`$ is monotone and $`\phi'\ge R\cos(\beta/2)\ge R/\sqrt2`$. Now $`R\sin\beta=\sqrt{R^2-\mu^2}\ge c_0^{1/2}R^{2/3}`$ and $`R\sin^2\beta=(R^2-\mu^2)/R\ge c_0R^{1/3}`$. So $`|J_\mu(R)|\le C(c_0^{-1/4}+c_0^{-1})R^{-1/3}+C/R`$ with $`C`$ independent of $`c_0`$.

(iv) *Conclusion.* By Lemma 1, $`R^{1/3}|J_\mu(R)|`$ at $`\mu=R+2^{-1/3}a_1'R^{1/3}`$ tends to $`2^{1/3}\mathrm{Ai}(a_1')\gt 0`$. Fix $`c_0`$ so large that the bounds in (ii) and (iii) are below half of this for large $`R`$. Then the supremum is attained and lies in the window $`|\mu-R|\lt c_0R^{1/3}`$. There $`R^{2/3}f(R+\zeta R^{1/3})\to2^{2/3}\mathrm{Ai}(2^{1/3}\zeta)^2`$ together with two $`\zeta`$-derivatives, uniformly. By (i) every maximizer has $`\zeta\to2^{-1/3}a_1'=-\kappa/2`$, and the last two statements follow. Since $`\mu_\ell\ge\frac12`$ for all $`\ell\ge0`$, (2.2) holds. $`\square`$

No integrality of $`\nu`$ is used, so changes of the maximizing degree play no role. From now on $`\nu=\nu(R)`$ is one such maximizer and $`R`$ is large.

## 3. Exact output formula

Let $`K,G`$ be finite sums of scalar harmonics of degrees $`\ell\ge2`$. Put $`k_\ell=(-i)^\ell K_\ell`$, $`g_\ell=(-i)^\ell G_\ell`$ and

```math
a=\sum_\ell\bigl(Lg_\ell+i\nabla k_\ell\bigr).\tag{3.1}
```

**Lemma 3.** The field $`a`$ is tangential, $`\int a\,d\sigma=0`$, $`\|a\|_2^2=\sum_\ell\ell(\ell+1)(\|K_\ell\|_2^2+\|G_\ell\|_2^2)=\|\nabla K\|_2^2+\|\nabla G\|_2^2`$, and

```math
E_a(R\omega)=\sum_\ell j_\ell(R)LG_\ell+\sum_\ell\Bigl[\frac{\ell(\ell+1)}Rj_\ell(R)K_\ell\,\omega+\Bigl(j_\ell'(R)+\frac{j_\ell(R)}R\Bigr)\nabla K_\ell\Bigr].\tag{3.2}
```

*Proof.* Tangentiality is clear. The Cartesian components of $`Lg_\ell`$ have degree $`\ell`$, and those of $`\nabla k_\ell`$ have degrees $`\ell\pm1`$. Since $`\ell\ge2`$, no component of degree $`0`$ occurs. The fields $`Lg`$ and $`\nabla k`$ are orthogonal in $`L^2`$ because $`\int(\omega\times\nabla g)\cdot\nabla\bar k\,d\sigma=0`$ (integrate by parts and use $`\mathrm{div}(\omega\times\nabla g)=0`$). Together with $`\int|\nabla u|^2=-\int\bar u\Delta u`$ this gives the norm.

For a harmonic $`Y`$ of degree $`\ell`$, $`\int Y(s)e^{is\cdot x}d\sigma(s)=i^\ell j_\ell(r)Y(\hat x)`$, which follows from DLMF 10.60.7 and the addition theorem. As $`s\times\nabla_se^{is\cdot x}=-x\times\nabla_xe^{is\cdot x}`$, integration by parts gives $`\int(Lg_\ell)(s)e^{is\cdot x}d\sigma=L_x(i^\ell j_\ell g_\ell)=j_\ell LG_\ell`$. Next, $`s\times Lk=-is\times(s\times\nabla k)=i\nabla k`$, so $`\int i\nabla k_\ell e^{is\cdot x}d\sigma=-i\,\mathrm{curl}_x(L\psi)`$ with $`\psi=j_\ell(r)K_\ell(\hat x)`$. The identity $`\mathrm{curl}(x\times\nabla\psi)=x\Delta\psi-\nabla\partial_r(r\psi)`$ and $`\Delta\psi=-\psi`$ give $`-i\,\mathrm{curl}(L\psi)=x\psi+\nabla\partial_r(r\psi)`$. The radial part is $`r\psi+\partial_r^2(r\psi)=\ell(\ell+1)\psi/r`$, and the tangential part is $`r^{-1}(rj_\ell)'\nabla K_\ell`$. Only the statement $`\int a\,d\sigma=0`$ used $`\ell\ge2`$. The other statements hold for $`\ell\ge1`$, and by continuity in $`L^2`$ also for infinite sums. $`\square`$

## 4. Two waves with phases that are distances

Let $`S_2=\theta`$, the distance to $`+z`$, smooth on $`\Omega_2=S^2\setminus\{\pm z\}`$. Let $`S_1=\arccos x`$, the distance to $`+x`$, smooth on $`\Omega_1=S^2\setminus\{\pm x\}`$. Note that $`\pm x`$ lies on the equator of the axis $`z`$. Both satisfy $`|\nabla S_i|=1`$. Put

```math
D_i=\nabla S_i\cdot\nabla+\tfrac12\Delta S_i,\qquad \Delta S_1=\cot S_1=x/\rho,\quad\rho=\sin S_1=\sqrt{1-x^2}=\sqrt{y^2+z^2},\qquad\Delta S_2=\cot\theta .
```

$`D_i`$ is skew: $`\int(D_if)g\,d\sigma=-\int fD_ig\,d\sigma`$ for smooth $`f,g`$ if one of them has compact support in $`\Omega_i`$.

An *amplitude family* for $`S_i`$ is a family $`b=b_R`$ of smooth functions with supports in one fixed compact subset of $`\Omega_i`$ and with every $`C^m`$ norm bounded in $`R`$.

**Lemma 4.** Let $`N=\frac1{2\nu}(-\Delta+\frac14-\nu^2)`$. On degree $`\ell`$ it is multiplication by $`n_\ell=\frac{\mu_\ell^2-\nu^2}{2\nu}`$. For an amplitude family $`b`$, $`N^p(e^{i\nu S_i}b)=e^{i\nu S_i}T_i^pb`$ with $`T_i=-iD_i+\frac1{2\nu}(-\Delta+\frac14)`$, and $`T_i^pb`$ is again an amplitude family.

*Proof.* $`\Delta(e^{i\nu S}b)=e^{i\nu S}(-\nu^2|\nabla S|^2b+2i\nu\nabla S\cdot\nabla b+i\nu b\Delta S+\Delta b)`$ and $`|\nabla S|=1`$. The coefficients of $`T_i`$ are smooth on $`\Omega_i`$ and bounded in $`\nu\geq 1`$. $`\square`$

Let $`W=\{\ell:|\mu_\ell-\nu|\le R^{1/3}\}`$. For large $`R`$ all $`\ell\in W`$ are at least $`2`$.

**Proposition 5.** Let $`m`$ be a smooth function on $`|\mu-\nu|\le R^{1/3}`$ with $`|m^{(k)}|\le C R^{-k/3}`$ for $`0\le k\le4`$, and let $`M(n)=m(\sqrt{\nu^2+2\nu n})`$. Let $`b`$ be an amplitude family for $`S=S_i`$ and $`u=\nu^{-1}e^{i\nu S}b`$. Then, uniformly on $`S^2`$,

```math
\sum_{\ell\in W}m(\mu_\ell)\nabla u_\ell=\sum_{p=0}^3\frac{M^{(p)}(0)}{p!}\nabla(N^pu)+O(R^{-5/6}),\qquad
\nu\sum_{\ell\in W}m(\mu_\ell)u_\ell=\nu\sum_{p=0}^3\frac{M^{(p)}(0)}{p!}N^pu+O(R^{-5/6}).
```

The same holds with $`\nabla`$ replaced by $`L`$. Moreover $`\nabla N^pu=ie^{i\nu S}(T^pb)\nabla S+O(1/\nu)`$ and $`LN^pu=e^{i\nu S}(T^pb)\,\omega\times\nabla S+O(1/\nu)`$.

*Proof.* The last sentence follows from Lemma 4. With $`\mu(n)=\sqrt{\nu^2+2\nu n}`$ we have $`|\mu^{(k)}(n)|\le CR^{1-k}`$ for $`k\ge1`$ and $`\mu(n)`$ in the window, so the chain rule gives $`|M^{(k)}|\le CR^{-k/3}`$ there. Taylor's formula gives $`M(n)=\sum_{p\le3}M^{(p)}(0)n^p/p!+\varrho(n)`$ with $`|\varrho(n)|\le C(|n|R^{-1/3})^4`$.

*Sup norm of one degree.* $`\sum_m|Y_{\ell m}|^2=2\ell+1`$ for an orthonormal basis of degree $`\ell`$. Applying $`\Delta`$ gives $`\sum_m|\nabla Y_{\ell m}|^2=\ell(\ell+1)(2\ell+1)`$. By Cauchy-Schwarz

```math
\|u_\ell\|_\infty\le\sqrt{2\ell+1}\,\|u_\ell\|_2,\qquad\|\nabla u_\ell\|_\infty\le\sqrt{\ell(\ell+1)(2\ell+1)}\,\|u_\ell\|_2\le C\mu_\ell^{3/2}\|u_\ell\|_2.\tag{4.1}
```

*Moments.* By Lemma 4, $`\bigl(\sum_\ell n_\ell^{2p}\|u_\ell\|_2^2\bigr)^{1/2}=\|N^pu\|_2\le C_p/\nu`$ for each $`p`$. Since $`|n_\ell|=|\mu_\ell-\nu|\frac{\mu_\ell+\nu}{2\nu}\ge\frac12|\mu_\ell-\nu|`$, we have $`\sum_\ell(1+n_\ell^2)^{-1}\le C`$. By Cauchy-Schwarz

```math
\sum_\ell(1+|n_\ell|)^p\|u_\ell\|_2\le C_p/\nu\qquad\text{for every }p.\tag{4.2}
```

*Remainder in the window.* There $`\mu_\ell\le C\nu`$, so the contribution of $`\varrho`$ to the first sum is at most $`CR^{-4/3}\nu^{3/2}\sum|n_\ell|^4\|u_\ell\|_2\le CR^{-4/3+3/2-1}=CR^{-5/6}`$.

*Outside the window.* We must bound $`\sum_{\ell\notin W}\sum_{p\le3}R^{-p/3}|n_\ell|^p\|\nabla u_\ell\|_\infty`$. Here $`|n_\ell|\ge\frac12R^{1/3}`$, so $`(|n_\ell|R^{-1/3})^p\le16(|n_\ell|R^{-1/3})^4`$. Also $`\mu_\ell^2=\nu^2+2\nu n_\ell`$ gives $`\mu_\ell^{3/2}\le C\nu^{3/2}(1+|n_\ell|)`$. By (4.2) the sum is at most $`CR^{-4/3}\nu^{3/2}\nu^{-1}=O(R^{-5/6})`$. The series in question converge uniformly by the same bounds, so that $`\sum_\ell n_\ell^p\nabla u_\ell=\nabla N^pu`$. The statement for $`\nu u_\ell`$ is the same with $`\nu\sqrt{2\ell+1}`$ in place of $`C\mu_\ell^{3/2}`$, and $`|Lu_\ell|=|\nabla u_\ell|`$. $`\square`$

**The three multipliers.** After division by $`\sqrt{\pi/(2R)}\,J_\nu(R)`$, formula (3.2) contains

```math
m_1(\mu)=\frac{J_\mu(R)}{J_\nu(R)},\qquad m_2(\mu)=\frac{\mu^2-\frac14}{\nu R}m_1(\mu),\qquad m_3(\mu)=\frac{\partial_RJ_\mu(R)+J_\mu(R)/(2R)}{J_\nu(R)},
```

where $`m_1`$ acts on $`LG_\ell`$, $`m_2`$ on $`\nu K_\ell\,\omega`$, and $`m_3`$ on $`\nabla K_\ell`$. Lemmas 1 and 2 give $`m_1^{(k)},m_2^{(k)}=O(R^{-k/3})`$ and $`m_3^{(k)}=O(R^{-(1+k)/3})`$ on the window. At $`n=0`$ we have $`\mu'(0)=1`$ and $`\mu''(0)=-1/\nu`$. Since $`\partial_\mu J_\mu=0`$ at $`\nu`$,

```math
\begin{aligned}
&M_1(0)=1,\quad M_1'(0)=0,\quad M_1''(0)=-\kappa h+o(h),\quad M_1'''(0)=O(R^{-1}),\\
&M_2(0)=1-\tfrac\kappa2h+o(h),\quad M_2'(0)=O(R^{-1}),\quad M_2''(0)=-\kappa h+o(h),\quad M_2'''(0)=O(R^{-1}),\\
&M_3(0)=O(R^{-1}),\quad M_3'(0)=\kappa h+o(h),\quad M_3''(0)=O(R^{-1}),\quad M_3'''(0)=O(R^{-4/3}).
\end{aligned}\tag{4.3}
```

Indeed $`\partial_\mu^2J_\mu/J_\nu`$ at $`\nu`$ equals $`h\,2^{2/3}\mathrm{Ai}''(a_1')/\mathrm{Ai}(a_1')+o(h)=2^{2/3}a_1'h+o(h)=-\kappa h+o(h)`$ by Lemma 1. The value $`M_2(0)=\frac\nu R-\frac1{4\nu R}`$ comes from Lemma 2. For $`M_3`$ use $`\partial_RJ=-\partial_\mu J+(\partial_R+\partial_\mu)J`$ and the second bound of Lemma 1, which give $`\partial_RJ_\nu(R)=O(R^{-4/3})`$ and $`\partial_\mu\partial_RJ_\mu=-\partial_\mu^2J_\mu+O(R^{-5/3})`$ at $`\nu`$.

**Corollary 6.** Let $`b_1`$ be an amplitude family for $`S_1`$ and let $`G`$ be a finite sum of terms $`\nu^{-1}e^{i\nu S_i}\beta`$ with amplitude families $`\beta`$. Let $`K=\nu^{-1}e^{i\nu S_1}b_1`$. Truncate both to degrees in $`W`$ and let $`a`$ be given by (3.1). Then uniformly in $`\omega`$

```math
\frac{E_a(R\omega)}{\sqrt{\pi/(2R)}J_\nu(R)}=e^{i\nu S_1}\Bigl[b_1-\tfrac\kappa2hb_1+\tfrac\kappa2hD_1^2b_1\Bigr]\omega+\kappa h\,e^{i\nu S_1}(D_1b_1)\nabla S_1+\sum e^{i\nu S_i}\Bigl[\beta+\tfrac\kappa2hD_i^2\beta\Bigr]\omega\times\nabla S_i+o(h),
```

and $`\|a\|_2^2\le\|\nabla K\|_2^2+\|\nabla G\|_2^2`$ with the untruncated $`K,G`$ on the right.

*Proof.* Insert (4.3) into Proposition 5, and use $`T_i=-iD_i+O(1/\nu)`$, so $`T_i^2b=-D_i^2b+O(1/\nu)`$ and $`i\nabla S_1\,T_1b_1=(D_1b_1)\nabla S_1+O(1/\nu)`$. The errors $`O(R^{-5/6})`$ and $`O(R^{-1})`$ are $`o(h)`$. $`\square`$

## 5. The smooth two-patch partition

Fix $`\Theta\in C^\infty([0,\infty))`$ with $`0\le\Theta\le1`$, $`\Theta=0`$ on $`[0,1]`$, $`\Theta=1`$ on $`[2,\infty)`$. Let $`0\lt \varepsilon\lt \frac18`$ and $`s=\sin\theta=\sqrt{x^2+y^2}`$, and recall $`\rho=\sin S_1=\sqrt{y^2+z^2}`$ from Section 4. Define $`\chi_1=\chi_1^\varepsilon`$ and $`\chi_2=\chi_2^\varepsilon`$ by

* near $`\pm x`$ (where $`\rho\le\frac12`$): $`\chi_1=z\,\Theta(\rho/\varepsilon)`$ and $`\chi_2=\sqrt{1-\chi_1^2}`$,
* near $`\pm z`$ (where $`s\le\frac12`$): $`\chi_2=s\,\Theta(s/\varepsilon)`$ and $`\chi_1=\mathrm{sgn}(z)\sqrt{1-\chi_2^2}`$,
* elsewhere: $`\chi_1=z=\cos\theta`$ and $`\chi_2=s=\sin\theta`$.

The two exceptional regions are disjoint, since $`\rho\le\frac12`$ means $`|x|\ge\frac{\sqrt3}2`$ and $`s\le\frac12`$ implies $`|x|\le\frac12`$. The definitions agree where $`2\varepsilon\le\rho\le\frac12`$ and $`2\varepsilon\le s\le\frac12`$. In the first region $`|\chi_1|\le\frac12`$ and in the second $`\chi_2\le\frac12`$, so the square roots are smooth. So $`\chi_1,\chi_2`$ are real and smooth on $`S^2`$, $`\chi_1^2+\chi_2^2=1`$, and $`\mathrm{supp}\,\chi_i`$ is a compact subset of $`\Omega_i`$. The partition is smooth across the equator because $`\cos\theta`$ is allowed to change sign.

### Proof of Theorem 1

Take $`\varepsilon=\frac1{16}`$, $`K=\nu^{-1}\chi_1e^{i\nu S_1}`$, $`G=\nu^{-1}\chi_2e^{i\nu\theta}`$, truncated to $`W`$, and $`a`$ from (3.1). By Lemma 3 $`a`$ is tangential and has mean zero. Because $`\chi_i`$ is real, $`|\nabla K|^2=\chi_1^2+\nu^{-2}|\nabla\chi_1|^2`$, and similarly for $`G`$, so $`\|a\|_2^2\le1+C\nu^{-2}`$. As $`\omega\times\hat\theta=\hat\varphi`$, Corollary 6 gives

```math
E_a(R\omega)=\sqrt{\tfrac\pi{2R}}\,J_\nu(R)\Bigl(\chi_1e^{i\nu S_1}\omega+\chi_2e^{i\nu\theta}\hat\varphi+O(h)\Bigr).
```

The main vector has length exactly $`1`$, because $`\omega\perp\hat\varphi`$ and $`\chi_1^2+\chi_2^2=1`$. So $`|E_a(R\omega)|^2\ge\frac{\pi}{2R}J_\nu(R)^2(1-CR^{-2/3})`$ for all $`\omega`$. Divide by $`\|a\|_2^2`$, which is positive because $`E_a\neq0`$, and use (2.2):

```math
B(R)\ge\frac{\pi}{2R}J_\nu(R)^2\,(1-CR^{-2/3})\ge(1-CR^{-2/3})\,U(R)
```

for every real $`R\ge R_0`$. $`\square`$

*On the size of $`R_0`$.* We do not compute $`R_0`$, and it may be very large. The proof uses (4.2) with $`p\le5`$, hence the norms $`\|N^pu\|_2`$ with $`p\le6`$. These involve up to twelve derivatives of cutoffs whose transition layer has width $`\frac1{16}`$. Nothing is claimed for a given finite $`R`$. The theorem is about these smoothed fields. For amplitudes $`\cos\theta,\sin\theta`$ without smoothing, which are singular at the four focal points, no uniform bound is claimed.

*Why the logarithm disappears.* The electric wave focuses only at $`\pm x`$, where $`\chi_1`$ vanishes. The magnetic wave focuses only at $`\pm z`$, where $`\chi_2`$ vanishes. No amplitude passes a focus, so all moments (4.2) are bounded. The two waves overlap without leading interference because one is radial and the other tangential.

## 6. The explicit constant

### Proof of Theorem 2

Let $`\chi_i=\chi_i^\varepsilon`$ and let

```math
F=\kappa\bigl(\chi_1^2-\chi_1D_1^2\chi_1-\chi_2D_2^2\chi_2\bigr),\qquad c_\varepsilon=-\kappa\,D_1\chi_1\,\frac{\nabla S_1\cdot\hat\varphi}{\nabla S_1\cdot\hat\theta}.
```

**$`c_\varepsilon`$ extends to an amplitude family for $`S_1`$.** We have $`\nabla S_1=-\nabla x/\rho`$, so $`\nabla S_1\cdot\hat\theta=-\frac{xz}{s\rho}`$ and $`\nabla S_1\cdot\hat\varphi=\frac{y}{s\rho}`$, hence $`c_\varepsilon=\kappa\frac{y}{xz}D_1\chi_1`$. We also have $`\nabla S_1\cdot\nabla z=xz/\rho`$ and $`|\nabla x|^2=\rho^2`$.
Outside the exceptional regions $`D_1z=\frac{3xz}{2\rho}`$, so $`c_\varepsilon=\frac{3\kappa y}{2\rho}`$.
Near $`\pm x`$, $`\chi_1=z\,m(x)`$ with $`m(x)=\Theta(\sqrt{1-x^2}/\varepsilon)`$, and $`D_1\chi_1=z\bigl(\frac{3x}{2\rho}m-\rho m'(x)\bigr)`$. The factor $`z`$ cancels, $`x\ne0`$, and the result vanishes for $`\rho\le\varepsilon`$.
Near $`\pm z`$, $`\chi_1=f(z)`$ and $`D_1\chi_1=\frac x\rho\bigl(zf'(z)+\frac12f(z)\bigr)`$. The factor $`x`$ cancels, $`z\neq0`$ and $`\rho\ne0`$.
So $`c_\varepsilon`$ is smooth, with support away from $`\pm x`$.

**The field.** Take

```math
K=\nu^{-1}\chi_1(1+\tfrac h2F)e^{i\nu S_1},\qquad G=\nu^{-1}\bigl[\chi_2(1+\tfrac h2F)e^{i\nu\theta}+h\,c_\varepsilon e^{i\nu S_1}\bigr],
```

truncated to $`W`$. Let $`\Phi=S_1-\theta`$. Corollary 6 gives $`E_a/(\sqrt{\pi/(2R)}J_\nu)=e^{i\nu S_1}A_r\,\omega+\mathcal T+o(h)`$ with

```math
A_r=\chi_1+\tfrac h2\bigl(F\chi_1-\kappa\chi_1+\kappa D_1^2\chi_1\bigr),\quad
\mathcal T=e^{i\nu\theta}\bigl[\chi_2+\tfrac h2(F\chi_2+\kappa D_2^2\chi_2)\bigr]\hat\varphi+he^{i\nu S_1}\bigl[\kappa D_1\chi_1\nabla S_1+c_\varepsilon\,\omega\times\nabla S_1\bigr].
```

All amplitudes are real and $`(\omega\times\nabla S_1)\cdot\hat\varphi=\nabla S_1\cdot(\hat\varphi\times\omega)=\nabla S_1\cdot\hat\theta`$. Therefore

```math
\frac{|E_a|^2}{\frac\pi{2R}J_\nu^2}=1+h\Bigl[F-\kappa\chi_1^2+\kappa\chi_1D_1^2\chi_1+\kappa\chi_2D_2^2\chi_2\Bigr]+2h\chi_2\cos(\nu\Phi)\Bigl[\kappa D_1\chi_1\nabla S_1\cdot\hat\varphi+c_\varepsilon\nabla S_1\cdot\hat\theta\Bigr]+o(h)=1+o(h),
```

uniformly in $`\omega`$. Both brackets vanish by the choice of $`F`$ and $`c_\varepsilon`$.

**The input norm.** By Corollary 6 and direct differentiation

```math
\|a\|_2^2\le\int\Bigl[(\chi_1^2+\chi_2^2)(1+hF)+2h\,c_\varepsilon\chi_2\,\nabla S_1\cdot\nabla\theta\,\cos(\nu\Phi)\Bigr]d\sigma+O(h^2+\nu^{-1}).
```

The function $`\Phi`$ is real analytic and not constant on the connected set $`S^2\setminus\{\pm x,\pm z\}`$, so $`\nabla\Phi\neq0`$ almost everywhere. Hence $`\int\psi\cos(\nu\Phi)d\sigma\to0`$ for bounded continuous $`\psi`$ (remove a small neighbourhood of the critical set and of the four points, and integrate by parts on the rest after smoothing $`\psi`$). So $`\|a\|_2^2\le1+hM_\varepsilon+o(h)`$ with, by skewness of $`D_i`$,

```math
M_\varepsilon=\int F\,d\sigma=\kappa\int\bigl[\chi_1^2+(D_1\chi_1)^2+(D_2\chi_2)^2\bigr]d\sigma .
```

With (2.2) this gives $`\limsup R^{2/3}(1-B/U)\le M_\varepsilon`$ for each $`\varepsilon`$.

**The limit $`\varepsilon\to0`$.** The functions $`\chi_i^\varepsilon`$ differ from $`\cos\theta,\sin\theta`$ only where $`\rho\lt 2\varepsilon`$ or $`s\lt 2\varepsilon`$, a set of measure $`O(\varepsilon^2)`$. On it $`\chi_1^2+(D_1\chi_1)^2+(D_2\chi_2)^2`$ is bounded uniformly in $`\varepsilon`$. Near $`\pm x`$ we have $`|z|\le\rho\le2\varepsilon`$ and $`\rho|m'(x)|=|x\Theta'(\rho/\varepsilon)|/\varepsilon\le C/\varepsilon`$, so $`|D_1\chi_1|\le C`$. The gradient of $`\chi_1`$ is bounded there, hence so are $`\nabla\chi_2`$ and $`D_2\chi_2`$. Near $`\pm z`$, $`|\nabla\chi_2|\le C`$ and $`|\cot\theta\,\chi_2|\le1`$, so $`D_2\chi_2`$ is bounded, and $`D_1\chi_1`$ is bounded because $`\nabla\chi_1`$ is. So

```math
\lim_{\varepsilon\to0}M_\varepsilon=\kappa\int\Bigl[z^2+\frac94\frac{x^2z^2}{\rho^2}+\frac94z^2\Bigr]d\sigma=\kappa\Bigl[\frac13+\frac38+\frac34\Bigr]=\frac{35}{24}\kappa .
```

Here $`D_2\sin\theta=\frac32\cos\theta`$. The middle term uses that the mean of $`z^2/\rho^2`$ over rotations about the axis $`x`$ is $`\frac12`$, so it equals $`\frac98\int x^2d\sigma=\frac38`$. Finally $`\frac{35}{24}2^{2/3}\cdot1.0187929717\lt 2.3585`$. $`\square`$

We do not claim that $`\frac{35}{24}\kappa`$ is the best constant.

## 7. The lower bound for every field

Suppose Theorem 3 is false. Then there are $`R_j\to\infty`$, $`\varepsilon_j\to0`$ and tangential $`a_j`$ with $`\|a_j\|_2=1`$ and

```math
|E_{a_j}(R_j\omega)|^2\ge(1-\varepsilon_jR_j^{-2/3})\,U(R_j)\qquad\text{for all }\omega.\tag{7.1}
```

We derive a contradiction. The index $`j`$ is mostly omitted, and "$`o(1)`$" refers to $`j\to\infty`$.

### Step 1. Almost all power sits in two magnetic degrees

Expand $`a=\sum_{\ell\ge1}(Lg_\ell+i\nabla k_\ell)`$, which is the general form of a tangential $`L^2`$ field. Let $`p_\ell^M=\ell(\ell+1)\|g_\ell\|_2^2`$ and $`p_\ell^E=\ell(\ell+1)\|k_\ell\|_2^2`$, so $`\sum(p^M_\ell+p^E_\ell)=1`$. By (3.2), orthogonality, and $`j_{\ell-1}=j_\ell'+\frac{\ell+1}Rj_\ell`$, $`j_{\ell+1}=\frac\ell Rj_\ell-j_\ell'`$,

```math
\int|E_a(R\omega)|^2d\sigma=\sum_\ell p^M_\ell j_\ell^2+\sum_\ell p^E_\ell\,\frac{(\ell+1)j_{\ell-1}^2+\ell j_{\ell+1}^2}{2\ell+1}\le U(R).\tag{7.2}
```

Let $`\ell_0`$ be the integer with $`\mu_{\ell_0}\le\nu\lt \mu_{\ell_0}+1`$. *Claim: there is $`c_3\gt 0`$ with $`j_\ell(R)^2\le(1-c_3R^{-2/3})U(R)`$ for all $`\ell\notin\{\ell_0,\ell_0+1\}`$ and large $`R`$.* Let $`f(\mu)=J_\mu(R)^2`$. For $`|\mu_\ell-\nu|\ge\frac{\delta_0}2R^{1/3}`$ Lemma 2 gives $`f(\mu_\ell)\le qf(\nu)`$ with $`q\lt 1`$, while $`U\ge\frac\pi{2R}f(\mu_{\ell_0})\ge\frac\pi{2R}f(\nu)(1-CR^{-2/3})`$. For the other $`\ell\lt \ell_0`$, concavity gives

```math
f(\mu_{\ell_0})-f(\mu_\ell)\ge\int_{\mu_{\ell_0}-1}^{\mu_{\ell_0}}f'(t)dt\ge c_2R^{-4/3}\int_{\mu_{\ell_0}-1}^{\mu_{\ell_0}}(\nu-t)dt\ge\tfrac{c_2}2R^{-4/3},
```

and $`f\le CR^{-2/3}`$. The case $`\ell\gt \ell_0+1`$ is the same with $`\mu_{\ell_0}+1`$ in place of $`\mu_{\ell_0}`$. This proves the claim.

Both weights in the electric term of (7.2) are at least $`\frac13`$, and $`\ell-1,\ell+1`$ are not both in $`\{\ell_0,\ell_0+1\}`$. So each electric gain is at most $`(1-\frac{c_3}3R^{-2/3})U`$. By (7.1) the mean is at least $`(1-\varepsilon R^{-2/3})U`$. Hence the total power outside the magnetic degrees $`\ell_0,\ell_0+1`$ is at most $`3\varepsilon/c_3=o(1)`$.

Let $`V`$ be the part of $`E_a(R\,\cdot)/\sqrt{U}`$ from these two magnetic multipoles. The factors $`i^\ell j_\ell(R)/\sqrt U`$, of modulus at most $`1`$, are absorbed into $`G_1,G_2`$ below. The rest has $`L^2`$ norm $`o(1)`$. By (7.1) and (7.2), $`|E_a|^2/U`$ is at least $`1-o(1)`$ everywhere and has mean at most $`1`$, so it differs from $`1`$ by $`o(1)`$ in $`L^1`$. If $`E'=E_a(R\,\cdot)/\sqrt U`$, then $`\||V|^2-|E'|^2\|_1\le\|V-E'\|_2(\|V\|_2+\|E'\|_2)=o(1)`$. Hence

```math
V=L(G_1+G_2),\quad G_1\text{ of degree }\ell_0,\ G_2\text{ of degree }\ell_0+1,\qquad\||V|^2-1\|_1=o(1),\quad\|V\|_2\le1.\tag{7.3}
```

Put $`V'=L(G_1-G_2)`$. By parity $`V'(\omega)=\pm V(-\omega)`$, so $`\||V'|^2-1\|_1=o(1)`$ too. We write $`\nu_0=\ell_0+\frac12`$, $`\lambda_1=\ell_0(\ell_0+1)`$, $`\lambda_2=(\ell_0+1)(\ell_0+2)`$, $`\widetilde G_i=\sqrt{\lambda_i}\,G_i`$. Then $`\|\widetilde G_i\|_2\le1`$.

### Step 2. The spin ladder

Lift $`f`$ on $`S^2`$ to $`F(g)=f(ge_3)`$ on $`SO(3)`$ with Haar probability measure. Let $`\mathsf D_1,\mathsf D_2`$ be the left-invariant vector fields that act on the columns of $`g`$ by

```math
\mathsf D_1(ge_3)=ge_1,\ \mathsf D_1(ge_1)=-ge_3,\ \mathsf D_1(ge_2)=0,\qquad\mathsf D_2(ge_3)=ge_2,\ \mathsf D_2(ge_2)=-ge_3,\ \mathsf D_2(ge_1)=0,
```

and let $`X_3`$ generate $`g\mapsto g\,\mathrm{rot}_3(\psi)`$. Then $`\mathsf D_iF=\nabla f\cdot ge_i`$ and $`[\mathsf D_1,\mathsf D_2]=X_3`$. A function has spin $`s`$ when $`F(g\,\mathrm{rot}_3(\psi))=e^{-is\psi}F(g)`$. Its modulus is a function on $`S^2`$. Let $`\eth=\mathsf D_1+i\mathsf D_2`$ and $`\bar\eth=\mathsf D_1-i\mathsf D_2`$. They change the spin by $`+1`$ and $`-1`$, $`\overline{\eth F}=\bar\eth\bar F`$, and both obey the product rule. The operator $`\Lambda=-(\mathsf D_1^2+\mathsf D_2^2+X_3^2)`$ commutes with them. By Peter-Weyl its eigenvalues on spin $`s`$ are $`\mathfrak l(\mathfrak l+1)`$ with $`\mathfrak l\ge|s|`$. On spin $`0`$ it is $`-\Delta`$. From $`X_3=-is`$ on spin $`s`$,

```math
\bar\eth\eth=-(\Lambda-s(s+1)),\qquad\eth\bar\eth=-(\Lambda-s(s-1))\qquad\text{on spin }s.\tag{7.4}
```

Let $`Y`$ be a harmonic of degree $`\ell`$ and $`c_a=\sqrt{\ell(\ell+1)-a(a+1)}`$. Note $`c_{-a-1}=c_a`$. For $`|a|\le\ell`$ define $`Y_0=Y`$, $`Y_{a+1}=\eth Y_a/c_a`$ for $`a\ge0`$, $`Y_{a-1}=-\bar\eth Y_a/c_{a-1}`$ for $`a\le0`$. By (7.4), for all these $`a`$,

```math
\eth Y_a=c_aY_{a+1},\qquad\bar\eth Y_a=-c_{a-1}Y_{a-1},\qquad\|Y_a\|_2=\|Y\|_2,\qquad\|Y_a\|_\infty\le\sqrt{2\ell+1}\,\|Y\|_2.\tag{7.5}
```

The norm identity holds because $`\eth^*=-\bar\eth`$. For the sup bound, $`\sum_m|(Y_{\ell m})_a|^2`$ over an orthonormal basis is invariant under left translations, hence constant, and its integral is $`2\ell+1`$.

For $`k\in\{0,2,4\}`$ define the spin-$`2k`$ functions

```math
w_{2k}[Y]=\tfrac12\bigl(Y_{1+k}\overline{Y_{1-k}}+Y_{k-1}\overline{Y_{-k-1}}\bigr),\qquad w_{2k}^{\rm s}=w_{2k}[\widetilde G_1]+w_{2k}[\widetilde G_2].
```

For $`H=\widetilde G_1\pm\widetilde G_2`$ let $`H_a=(\widetilde G_1)_a\pm(\widetilde G_2)_a`$ and use the same formula for $`w_{2k}[H]`$. The parallelogram identity gives

```math
w^{\rm s}_{2k}=\tfrac12\bigl(w_{2k}[\widetilde G_1+\widetilde G_2]+w_{2k}[\widetilde G_1-\widetilde G_2]\bigr).\tag{7.6}
```

For $`k=0`$: $`(\widetilde G_1\pm\widetilde G_2)_1=\eth(G_1\pm G_2)`$ and $`(\cdot)_{-1}=-\bar\eth(G_1\pm G_2)`$, and $`\frac12(|\eth u|^2+|\bar\eth u|^2)=|\nabla u|^2`$ for spin $`0`$. So $`w_0^{\rm s}=\frac12(|V|^2+|V'|^2)`$, and

```math
w_0^{\rm s}=1+e,\qquad\|e\|_1=o(1).\tag{7.7}
```

### Step 3. $`w_4^{\rm s}`$ and $`w_8^{\rm s}`$ tend to zero in measure

**The chain.** For one harmonic $`Y`$ of degree $`\ell`$ let $`P(a,b)=Y_a\overline{Y_b}`$, of spin $`a-b`$. By (7.5) and the product rule

```math
\eth P(a,b)=c_aP(a+1,b)-c_{b-1}P(a,b-1),\qquad\bar\eth P(a+1,b-1)=-c_aP(a,b-1)+c_{b-1}P(a+1,b),
```

so

```math
\bar\eth P(a+1,b-1)=\eth P(a,b)+(c_{b-1}-c_a)\bigl(P(a+1,b)+P(a,b-1)\bigr).\tag{7.8}
```

For $`|a|,|b|\le6`$ we have $`|c_{b-1}^2-c_a^2|\le C`$, so $`|c_{b-1}-c_a|\le C/\ell`$. Start with $`P(1,1)`$ and with $`P(-1,-1)`$, take half the sum, and add over $`\widetilde G_1,\widetilde G_2`$. After $`i`$ steps this produces functions $`u_i`$ of spin $`2i`$ with $`u_0=w_0^{\rm s}`$, $`u_2=w_4^{\rm s}`$, $`u_4=w_8^{\rm s}`$ and

```math
\bar\eth u_{i+1}=\eth u_i+r_i,\qquad\|r_i\|_2\le C\ell_0^{-1}\ell_0^{1/2}=C\ell_0^{-1/2},\tag{7.9}
```

where the last bound uses $`\|P(a,b)\|_2\le\|Y_a\|_\infty\|Y_b\|_2`$ and (7.5).

**Inverting $`\bar\eth`$.** On spin $`s+2`$ with $`s\ge0`$, (7.4) shows that $`-\eth\bar\eth`$ has eigenvalues $`\mathfrak l(\mathfrak l+1)-(s+2)(s+1)\ge2s+4`$, because $`\mathfrak l\ge s+2`$. So $`\bar\eth`$ is injective there with closed range, and $`\bar\eth^{-1}`$, defined as zero on the orthogonal complement of the range, has $`L^2`$ norm at most $`\frac12`$. Let $`\mathcal S_k=(\bar\eth^{-1}\eth)^k`$ from spin $`0`$ to spin $`2k`$. On the eigenspace $`\mathfrak l\ge s+2`$ of spin $`s`$, $`\bar\eth^{-1}\eth`$ has norm $`\bigl(\frac{\mathfrak l(\mathfrak l+1)-s(s+1)}{\mathfrak l(\mathfrak l+1)-(s+1)(s+2)}\bigr)^{1/2}\lt \sqrt2`$, and for $`\mathfrak l\le s+1`$ it is zero, because spin $`s+2`$ contains no such $`\mathfrak l`$. So $`\|\mathcal S_k\|_{2\to2}\le2^{k/2}`$ and $`\mathcal S_k1=0`$. The operator $`\bar\eth^{-1}\bar\eth`$ is the identity on spin $`s+2`$, so (7.9) implies $`u_{i+1}=\bar\eth^{-1}(\eth u_i+r_i)`$ exactly, whatever the part of $`r_i`$ outside the range of $`\bar\eth`$ is. Iterating this gives

```math
u_k=\mathcal S_ku_0+O_{L^2}(\ell_0^{-1/2})=\mathcal S_ke+O_{L^2}(\ell_0^{-1/2}).\tag{7.10}
```

**Lemma 7 (kernel).** Let $`k\in\{2,4\}`$. If $`f\in L^2(S^2)`$ vanishes near $`ge_3`$, then $`(\mathcal S_kf)(g)=\int\mathcal K_k(g,\omega')f(\omega')d\sigma(\omega')`$ with

```math
\mathcal K_k(g,\omega')=\frac{\eta^{2k}q_k(\xi_3)}{(1-\xi_3)^{k+1}},\qquad\xi=g^{-1}\omega',\quad\eta=\xi_1+i\xi_2,
```

```math
q_2(x)=\tfrac12(3x^2-9x+8),\qquad q_4(x)=\tfrac1{16}(35x^4-175x^3+345x^2-325x+128).
```

Consequently $`|\mathcal K_k|\le C|ge_3-\omega'|^{-2}`$ and $`|\nabla_{\omega'}\mathcal K_k|\le C|ge_3-\omega'|^{-3}`$.

*Proof.* On the eigenspace $`\mathfrak l`$ of spin $`s`$, $`\mathfrak l\ge s+2`$, (7.4) on spin $`s+1`$ gives $`\bar\eth\eth(\eth F)=-(\mathfrak l(\mathfrak l+1)-(s+1)(s+2))\eth F`$. So $`\bar\eth^{-1}\eth F=-\eth^2F/(\mathfrak l(\mathfrak l+1)-(s+1)(s+2))`$. Hence for $`\mathfrak l\ge2k`$

```math
\mathcal S_kF=(-1)^k\,\eth^{2k}F\Big/\prod_{u}\bigl(\mathfrak l(\mathfrak l+1)-u(u+1)\bigr),\qquad u\in\{1,3,\ldots,2k-1\},
```

and $`\mathcal S_kF=0`$ for $`\mathfrak l\lt 2k`$. So $`\mathcal S_kf=(-1)^k\eth^{2k}g_f`$ with $`g_f(\omega)=\int\Gamma(\omega\cdot\omega')f(\omega')d\sigma(\omega')`$ and $`\Gamma(x)=\sum_{\mathfrak l\ge2k}\frac{(2\mathfrak l+1)P_{\mathfrak l}(x)}{\prod_u(\mathfrak l(\mathfrak l+1)-u(u+1))}`$. The series converges absolutely and uniformly as $`k\ge2`$.

*Closed form.* For an integer $`u\ge0`$ let $`\gamma_u(x)=-P_u(x)\ln(1-x)`$. A direct computation gives $`((1-x^2)\gamma_u')'+u(u+1)\gamma_u=2(1+x)P_u'+P_u`$, a polynomial of degree $`u`$. Multiply by $`P_{\mathfrak l}`$, $`\mathfrak l\gt u`$, and integrate over $`[-1,1]`$ by parts. The only boundary term comes from $`(1-x^2)\gamma_u'\to2`$ at $`x=1`$. The result is $`\int_{-1}^1\gamma_uP_{\mathfrak l}\,dx=\frac{2}{\mathfrak l(\mathfrak l+1)-u(u+1)}`$. So $`\gamma_u`$ equals $`\sum_{\mathfrak l\gt u}\frac{(2\mathfrak l+1)P_{\mathfrak l}}{\mathfrak l(\mathfrak l+1)-u(u+1)}`$ plus a polynomial of degree at most $`u`$. By partial fractions, with $`A_u=\prod_{v\ne u}(u(u+1)-v(v+1))^{-1}`$, $`\Gamma=\sum_uA_u\gamma_u`$ plus a polynomial of degree at most $`2k-1`$. Differentiating $`2k`$ times removes this polynomial and all logarithms, and gives $`\Gamma^{(2k)}(x)=q_k(x)/(1-x)^{k+1}`$ with the stated $`q_k`$. This last step is a finite computation with rational functions. It is done exactly in `verify.py`.

*Derivatives.* As functions of $`g`$ with $`\omega'`$ fixed, $`\mathsf D_i\xi_3=\xi_i`$, $`\mathsf D_1\xi_1=-\xi_3`$, $`\mathsf D_2\xi_2=-\xi_3`$, $`\mathsf D_1\xi_2=\mathsf D_2\xi_1=0`$. So $`\eth\xi_3=\eta`$ and $`\eth\eta=-\xi_3+\xi_3=0`$. Hence $`\eth^{2k}\Gamma(\xi_3)=\eta^{2k}\Gamma^{(2k)}(\xi_3)`$ off the diagonal. When $`f`$ vanishes near $`ge_3`$ we may differentiate under the integral. As $`k`$ is even, the sign is $`+1`$. Finally $`1-\xi_3=\frac12|ge_3-\omega'|^2`$ and $`|\eta|\le|ge_3-\omega'|`$, and $`\eta,\xi_3`$ are linear in $`\omega'`$. This gives the two bounds. $`\square`$

**Lemma 8 (weak type).** For $`k\in\{2,4\}`$, $`f\in L^2(S^2)`$ and $`\alpha\gt 0`$, $`\sigma\{|\mathcal S_kf|\gt \alpha\}\le C\|f\|_1/\alpha`$.

*Proof.* This is the Calderón-Zygmund argument. If $`\alpha\le\|f\|_1`$ the bound is trivial. Let $`\alpha\gt \|f\|_1`$. Project the six faces of the cube $`[-1,1]^3`$ radially to $`S^2`$ and use the images of the dyadic squares of the faces as dyadic cells. A cell $`Q`$ of generation $`n`$ has measure between $`c4^{-n}`$ and $`C4^{-n}`$ and diameter at most $`C2^{-n}`$. The mean of $`|f|`$ over a face is below $`6\alpha`$. Let $`\{Q\}`$ be the maximal cells where the mean of $`|f|`$ exceeds $`6\alpha`$. They are disjoint, the mean over each is at most $`C\alpha`$, $`\sum\sigma(Q)\le\|f\|_1/(6\alpha)`$, and $`|f|\le6\alpha`$ almost everywhere outside. Let $`b_Q=(f-\mathrm{mean}_Qf)1_Q`$ and $`f_0=f-\sum b_Q`$. Then $`\|f_0\|_2^2\le C\alpha\|f\|_1`$, so $`\sigma\{|\mathcal S_kf_0|\gt \alpha/2\}\le C\|f\|_1/\alpha`$ by the $`L^2`$ bound. Fix $`y_Q\in Q`$ and let $`Q^*`$ be the ball about $`y_Q`$ of radius $`2\,\mathrm{diam}\,Q`$. Then $`\sum\sigma(Q^*)\le C\|f\|_1/\alpha`$. For $`ge_3\notin Q^*`$ Lemma 7 and $`\int b_Q=0`$ give $`|\mathcal S_kb_Q(g)|\le\int|\mathcal K_k(g,\omega')-\mathcal K_k(g,y_Q)||b_Q|d\sigma\le C\,\mathrm{diam}(Q)|ge_3-y_Q|^{-3}\|b_Q\|_1`$. Integrating over the complement of $`Q^*`$ gives at most $`C\|b_Q\|_1`$. The sum over $`Q`$ converges in $`L^2`$, so the integral of $`|\mathcal S_k\sum b_Q|`$ outside $`\bigcup Q^*`$ is at most $`C\sum\|b_Q\|_1\le C\|f\|_1`$. Chebyshev's inequality finishes the proof. $`\square`$

The function $`e`$ is smooth for each $`j`$, so Lemma 8 applies to it. Its $`L^2`$ norm need not be bounded in $`j`$. Only $`\|e\|_1\to0`$ is used, because the constant in Lemma 8 does not depend on $`f`$. By (7.7), (7.10), Lemma 8 for $`\mathcal S_ke`$ and Chebyshev's inequality for the $`L^2`$ error, $`w_4^{\rm s}\to0`$ and $`w_8^{\rm s}\to0`$ in measure.

### Step 4. Limits at the scale of one wavelength

Let $`\tau_j=\||V|^2-1\|_1+\||V'|^2-1\|_1\to0`$ and $`\varrho_j=\min(\tau_j^{-1/4},\nu_0^{1/2})\to\infty`$. (If $`\tau_j=0`$ take $`\varrho_j=\nu_0^{1/2}`$.) The function

```math
\omega\mapsto\nu_0^2\int_{B(\omega,\varrho_j/\nu_0)}\bigl(||V|^2-1|+||V'|^2-1|\bigr)d\sigma
```

has integral at most $`C\varrho_j^2\tau_j\le C\tau_j^{1/2}\to0`$. So there are numbers $`\delta_j\to0`$ such that each of the three functions, this one, $`|w_4^{\rm s}|`$ and $`|w_8^{\rm s}|`$, exceeds $`\delta_j`$ only on a set of measure at most $`\delta_j`$. When $`3\delta_j\lt 1`$ there is a point $`\omega_j`$ where all three are at most $`\delta_j`$. The discs $`B(\omega_j,\varrho_j/\nu_0)`$ shrink to points, and have radius $`\varrho_j\to\infty`$ in the unit $`1/\nu_0`$.

Choose $`g_j`$ with $`g_je_3=\omega_j`$. For $`v\in\mathbb R^2`$ let $`\phi_j(v)=\exp_{\omega_j}\bigl((v_1g_je_1+v_2g_je_2)/\nu_0\bigr)`$ and $`H_i=\widetilde G_i\circ\phi_j`$. The metrics $`\nu_0^2\phi_j^*(\text{round})`$ converge to the flat metric with all derivatives, uniformly on compact sets. In them $`-\Delta H_i=(\lambda_i/\nu_0^2)H_i`$ and $`\lambda_i/\nu_0^2\to1`$. Since $`L\widetilde G_i/\sqrt{\lambda_i}=\frac12(V\pm V')`$, the gradients $`\nabla H_i`$ are bounded in $`L^2`$ on every fixed disc. Then $`H_i=-(\nu_0^2/\lambda_i)\,\mathrm{div}\,\nabla H_i`$ is bounded in $`H^{-1}`$ there, and interior elliptic regularity bounds $`H_i`$ in $`C^m`$ on every smaller disc for each $`m`$. Pass to a subsequence with $`H_i\to \Psi_i`$ in $`C^\infty_{\rm loc}(\mathbb R^2)`$. Let $`\Psi=\Psi_1+\Psi_2`$ and $`\Psi'=\Psi_1-\Psi_2`$. Then

```math
\Delta \Psi=-\Psi,\quad\Delta \Psi'=-\Psi',\qquad|\nabla \Psi|\equiv1,\quad|\nabla \Psi'|\equiv1\quad\text{on }\mathbb R^2,\tag{7.11}
```

since $`|V|^2\circ\phi_j\to|\nabla \Psi|^2`$ and $`|V'|^2\circ\phi_j\to|\nabla \Psi'|^2`$ locally uniformly, while both tend to $`1`$ in $`L^1`$ on every disc.

The fields $`\mathsf D_i`$ move the frame $`(ge_1,ge_2)`$ by parallel transport, so $`\eth^aF(g)=(\nabla^af)(e_+,\ldots,e_+)`$ with $`e_+=ge_1+ige_2`$, for spin $`0`$ functions, and similarly for $`\bar\eth^a`$ with $`e_-=ge_1-ige_2`$. Since $`c_a/\nu_0\to1`$, $`(\widetilde G_i)_a(g_j)\to(\Psi_i)_a(0)`$ where for $`u`$ on $`\mathbb R^2`$ we put $`u_a=(\partial_1+i\partial_2)^au`$ and $`u_{-a}=(-1)^a(\partial_1-i\partial_2)^au`$ for $`a\ge0`$. By (7.6) and the choice of $`\omega_j`$

```math
w_{2k}[\Psi](0)+w_{2k}[\Psi'](0)=0\qquad\text{for }k=2\text{ and }k=4,\tag{7.12}
```

with $`w_{2k}[u]=\frac12(u_{1+k}\overline{u_{1-k}}+u_{k-1}\overline{u_{-k-1}})`$.

### Step 5. Flat solutions with constant gradient norm

**Lemma 9.** Let $`\Psi:\mathbb R^2\to\mathbb C`$ be smooth with $`\Delta \Psi=-\Psi`$ and $`|\nabla \Psi|\equiv1`$. Then $`\Psi=\alpha e^{ip\cdot v}+\beta e^{iq\cdot v}`$ with unit vectors $`p\perp q`$ and $`|\alpha|^2+|\beta|^2=1`$ ($`\alpha`$ or $`\beta`$ may vanish).

*Proof.* Regard $`\mathcal V=\nabla \Psi`$ as a map to $`\mathbb C^2=\mathbb R^4`$ with the real inner product. Subscripts $`1,2`$ denote partial derivatives. We have $`|\mathcal V|^2=1`$ and $`\Delta\mathcal V=-\mathcal V`$, so $`0=\frac12\Delta|\mathcal V|^2=|\mathcal V_1|^2+|\mathcal V_2|^2-1`$. Let $`\mathsf E=|\mathcal V_1|^2`$, $`\mathsf F=\mathcal V_1\cdot\mathcal V_2`$, $`\mathsf G=|\mathcal V_2|^2=1-\mathsf E`$. The function $`Q=\mathsf E-\mathsf G-2i\mathsf F`$ is the complex bilinear square of $`\mathcal V_1-i\mathcal V_2`$. It satisfies $`(\partial_1+i\partial_2)Q=2\Delta\mathcal V\cdot(\mathcal V_1-i\mathcal V_2)=-2\mathcal V\cdot(\mathcal V_1-i\mathcal V_2)=0`$, because $`\mathcal V\cdot\mathcal V_i=0`$. So $`Q`$ is entire and bounded, hence constant by Liouville's theorem. Thus $`\mathsf E,\mathsf F,\mathsf G`$ are constants.

*Case A: $`\mathsf{EG}=\mathsf F^2`$.* Then a fixed unit vector $`e`$ satisfies $`\partial_e\mathcal V=0`$. So $`\mathcal V`$ depends on one linear variable and solves $`\mathcal V''=-\mathcal V`$. Then $`\Psi=-\mathrm{div}\,\mathcal V`$ is a sum of two exponentials $`e^{\pm ip\cdot v}`$.

*Case B: $`\mathsf{EG}\gt \mathsf F^2`$.* Then $`\mathcal V,\mathcal V_1,\mathcal V_2`$ are independent, $`\mathcal V\perp\mathcal V_i`$, and there is a smooth unit normal $`\mathbf n`$ to all three. Differentiating the constant inner products gives $`\mathcal V_{ab}\cdot\mathcal V_c=0`$ for all $`a,b,c`$, and $`\mathcal V_{ab}\cdot\mathcal V=-\mathcal V_a\cdot\mathcal V_b`$. So

```math
\mathcal V_{11}=-\mathsf E\mathcal V+\varsigma\mathbf n,\quad\mathcal V_{12}=-\mathsf F\mathcal V+\varpi\mathbf n,\quad\mathcal V_{22}=-\mathsf G\mathcal V-\varsigma\mathbf n,
```

where the last coefficient follows from $`\Delta\mathcal V=-\mathcal V`$. Also $`\mathbf n_1\cdot\mathcal V_1=-\varsigma`$, $`\mathbf n_1\cdot\mathcal V_2=\mathbf n_2\cdot\mathcal V_1=-\varpi`$, $`\mathbf n_2\cdot\mathcal V_2=\varsigma`$, and $`\mathbf n_a\perp\mathcal V,\mathbf n`$. Compare $`\partial_2\mathcal V_{11}=\partial_1\mathcal V_{12}`$ and $`\partial_2\mathcal V_{12}=\partial_1\mathcal V_{22}`$. The $`\mathbf n`$ components give $`\varsigma_2=\varpi_1`$ and $`\varpi_2=-\varsigma_1`$, so $`\varpi+i\varsigma`$ is holomorphic. The product of the first equation with $`\mathcal V_2`$ gives $`-\mathsf{EG}+\varsigma^2=-\mathsf F^2-\varpi^2`$, so $`\varsigma^2+\varpi^2=\mathsf{EG}-\mathsf F^2`$ is constant. A holomorphic function of constant modulus is constant, so $`\varsigma,\varpi`$ are constant. Then $`\mathbf n_1,\mathbf n_2`$ are combinations of $`\mathcal V_1,\mathcal V_2`$ with constant coefficients. The complex span of the components of $`\mathcal V,\mathcal V_1,\mathcal V_2,\mathbf n`$ is a finite-dimensional space of bounded functions, invariant under $`\partial_1,\partial_2`$.

*Conclusion.* In both cases $`\Psi=-\mathrm{div}\,\mathcal V`$ lies in a finite-dimensional space of bounded functions invariant under the commuting operators $`\partial_1,\partial_2`$. Generalized joint eigenfunctions are polynomials times exponentials, and boundedness leaves only $`e^{ip\cdot v}`$ with real $`p`$. From $`\Delta \Psi=-\Psi`$ we get $`\Psi=\sum_{p\in\Sigma}\alpha_pe^{ip\cdot v}`$, a finite sum over unit vectors with $`\alpha_p\neq0`$. Then

```math
1=|\nabla \Psi|^2=\sum_{p,q\in\Sigma}(p\cdot q)\,\alpha_p\overline{\alpha_q}\,e^{i(p-q)\cdot v}.
```

For $`d\ne0`$ the only pairs of unit vectors with difference $`d`$ are some $`(p,q)`$ and $`(-q,-p)`$, which coincide when $`q=-p`$. The coefficient for $`q=-p`$ gives $`\alpha_p\overline{\alpha_{-p}}=0`$, so $`\Sigma`$ contains no opposite pair. For distinct $`p,q\in\Sigma`$ the pair $`(-q,-p)`$ is then absent, so $`(p\cdot q)\alpha_p\overline{\alpha_q}=0`$ and $`p\perp q`$. Hence $`|\Sigma|\le2`$, and the constant term gives $`\sum|\alpha_p|^2=1`$. $`\square`$

**Lemma 10.** For $`\Psi`$ as in Lemma 9 with $`p=(\cos t,\sin t)`$, $`w_{2k}[\Psi]\equiv e^{2ikt}`$ for $`k=2`$ and $`k=4`$. (If only one wave is present, take $`p`$ to be its direction.)

*Proof.* Let $`q=(\cos t',\sin t')`$, $`t'=t\pm\frac\pi2`$. For every integer $`a`$, $`\Psi_a=i^a(e^{iat}\alpha e_p+e^{iat'}\beta e_q)`$ with $`e_p=e^{ip\cdot v}`$, $`e_q=e^{iq\cdot v}`$. For $`a-b=2k`$ the factor $`i^a\overline{i^b}=i^{2k}`$ is $`1`$ since $`k`$ is even. The diagonal terms of $`\Psi_a\overline{\Psi_b}`$ are $`|\alpha|^2e^{2ikt}+|\beta|^2e^{2ikt'}=e^{2ikt}`$, because $`e^{\pm ik\pi}=1`$. The coefficient of $`\alpha\bar\beta e_p\overline{e_q}`$ is $`e^{i(at-bt')}=e^{2ikt}e^{\mp ib\pi/2}`$. For the two products in $`w_{2k}`$ we have $`b=1-k`$ and $`b=-k-1`$, and $`e^{\mp i(1-k)\pi/2}+e^{\pm i(k+1)\pi/2}=0`$, as the exponents differ by $`\pm i\pi`$. The coefficient of $`\bar\alpha\beta`$ is $`e^{i(at'-bt)}=e^{2ikt}e^{\pm ia\pi/2}`$ with $`a=1+k`$ and $`a=k-1`$, and the two terms cancel again. $`\square`$

### Step 6. Contradiction

Apply Lemmas 9 and 10 to $`\Psi`$ and $`\Psi'`$, with directions $`t`$ and $`t'`$. Let $`X=e^{4it}`$ and $`X'=e^{4it'}`$. Then $`w_4[\Psi]=X`$, $`w_8[\Psi]=X^2`$, and likewise for $`\Psi'`$. Equation (7.12) says $`X+X'=0`$ and $`X^2+X'^2=0`$. The first gives $`X'^2=X^2`$, so $`2X^2=0`$, while $`|X|=1`$. This contradiction proves Theorem 3. $`\square`$

## 8. Scope and comparison

* The closest earlier result is the partial result of the proposers, Zhang and Cui (repository dark-sphere-bound, version d3c7a46, `proof.md`, Section 3). They prove $`0\lt 1-B/U\le C'R^{-2/3}\log R`$, and a lower bound $`cR^{-2/3}\log(1/r)`$ for fields with at most a fraction $`r`$ of power in orders $`|m|\gt rR`$ about some axis. They write that the general answer is unknown to them. Theorem 1 removes the logarithm. Theorem 3 gives a lower bound of order $`R^{-2/3}`$ without any restriction on the orders.
* There is no conflict with their restricted lower bound. The electric wave here has angular orders comparable to $`R`$ about $`z`$, and the magnetic wave has such orders about $`x`$.
* Numerical evidence, not part of the proofs. The program evaluates smoothed waves at large $`R`$ and finds that the deviation from Corollary 6 decreases with $`R`$. The scaled deficit of such waves tends to a large value (about 30 to 45 for the widths tested), and the asymptotic regime starts late. At moderate $`R`$ other fields are better. For example, the certificate $`B/U\ge0.9045`$ at $`R=192`$ of Zhang and Cui is better than the fields evaluated here near that radius.
* The tools (WKB waves on the sphere, the transition region of Bessel functions, spin-weighted harmonics, Calderón-Zygmund theory, surface equations in $`S^3`$) are standard. New are the answer, the two-focus field, the constant in Theorem 2, and the unrestricted lower bound.
* Open: the sharp constant (the behaviour of $`R^{2/3}(1-B/U)`$ as $`R\to\infty`$, including its dependence on the position of $`\nu`$ relative to half-integers), and explicit values of $`R_0`$, $`R_1`$ and $`c`$.
