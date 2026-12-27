# The uniform second-order edge law

## 0. Statement

Let $`N=2n\ge2`$ be even, $`0\lt \delta\le1/2`$, $`p=N\delta`$, $`t_j=j+1/2`$, $`x_j=t_j/N`$ for $`0\le j\lt N`$. Let $`\rho`$ solve the stated system, and let $`S_N(\delta)`$, $`C(\delta)`$, $`A(\delta)`$ be as in the problem. Let $`\gamma_E`$ be Euler's constant and $`\psi`$ the digamma function. Put

```math
\Lambda=\log(8\pi)+\gamma_E-1+\sum_{k\ge1}\frac{\log(1+1/k)}{2k+1}=3.2792008\ldots,
```

```math
B(\delta)=A(\delta)\,(\Lambda-\log\delta)-\frac{2}{\pi^3}\sqrt{1-\delta}\,\log\frac{1-\delta}{\delta}\quad(0\lt \delta\le1/2),\qquad B(0)=\frac{2\Lambda}{\pi^3},
```

```math
\mathrm{tri}(p)=-\tfrac12(-1)^{\lfloor p\rfloor}\,\mathrm{dist}(p,\mathbb Z).
```

The function tri has period 2, vanishes at the integers, equals $`-1/4`$ at $`p=1/2`$ and $`+1/4`$ at $`p=3/2`$.

**Theorem.** There is an absolute constant $`C_0`$ such that for all even $`N`$ and all $`\delta\in(0,1/2]`$ with $`p=N\delta\ge1`$

```math
\Big|\,p[S_N(\delta)-C(\delta)]-A(\delta)\log p-B(\delta)-\frac{\mathrm{tri}(p)}{\sqrt p}\Big|
\le C_0\Big(\frac{\log^2(2p)}{p}+\frac{\sqrt p\,\log^3(eN)}{N}\Big).
```

**Corollary 1 (answer to the question).** The answer is yes. $`B`$ is continuous on $`[0,1/2]`$, and $`p[S_N-C]-A\log p=B(\delta)+O(\log^3(2p)/\sqrt p)`$ uniformly over all even $`N`$ and all $`\delta\in(0,1/2]`$, integral $`p`$ or not. $`B`$ is the only continuous function with this property.

*Proof.* The function $`N^{-1}\log^3(eN)`$ decreases for $`N\ge e^2`$, and $`N\ge2p`$. So the right side of the Theorem is $`O(\log^3(2ep)/\sqrt p)`$, and $`|\mathrm{tri}|\le1/4`$. Continuity on $`(0,1/2]`$ is clear. As $`\delta\to0`$ we have $`A(\delta)=2/\pi^3+O(\delta)`$ and $`\sqrt{1-\delta}\log((1-\delta)/\delta)=-\log\delta+O(\delta\log(1/\delta))`$, so the logarithms cancel and $`B(\delta)\to2\Lambda/\pi^3`$. For uniqueness fix $`\delta\gt 0`$ and let $`N\to\infty`$. The limit fixes $`B(\delta)`$, and continuity fixes $`B(0)`$. $`\square`$

**Corollary 2 (the rate $`p^{-1/2}`$ is sharp).** Along any sequence with $`p\to\infty`$ and $`p\log^3(eN)/N\to0`$,

```math
\sqrt p\,\big(p[S_N-C]-A\log p-B\big)-\mathrm{tri}(p)\to0 .
```

In particular the scaled remainder tends to $`-1/4`$ along $`p=2k+1/2`$ and to $`+1/4`$ along $`p=2k+3/2`$. The half-cell oscillation is real, and it dies like $`1/(4\sqrt p)`$.

Conventions. $`C`$ is an absolute constant that may change from line to line, and $`O(\cdot)`$ has absolute constants. $`L=\log(eN)\ge1`$. For finitely many $`N`$ the Theorem is trivial, because $`1\le p\le N/2`$ is then a compact range on which the left side is bounded and the right side is bounded below. So we assume $`N\ge16`$. Logarithms and powers are principal unless stated otherwise. $`H`$ is the $`N\times N`$ matrix with $`H_{jk}=1/(j-k)`$ for $`j\ne k`$ and zero diagonal.

## 1. One response vector

This section is known (Zhang and Cui, section 5 of their note). We include it for completeness.

Let $`D_0=\mathrm{diag}(0,\dots,N-1)`$. Then $`D_0H-HD_0=\mathbf 1\mathbf 1^T-I`$. If $`Hv=0`$ then also $`v^TH=0`$, so $`0=v^T(D_0H-HD_0)v=(\mathbf 1^Tv)^2-\|v\|^2`$. Hence a kernel vector with zero sum is zero, and the kernel has dimension at most one. A real skew matrix has even rank and $`N`$ is even, so the kernel is trivial and $`H`$ is invertible.

Let $`Hu=\mathbf 1`$. Reversal of the order maps $`H`$ to $`-H`$, so $`u_{N-1-j}=-u_j`$. We call such vectors odd. With $`f`$ the right side of the system, $`\mathbf 1^T\rho=(Hu)^T\rho=-u^TH\rho=-u^Tf`$. The vector $`f`$ is odd, and for $`j\lt n`$ it equals $`-(\delta-x_j)_+/\delta^2`$ since $`x_j\lt 1/2\le1-\delta`$. Therefore

```math
pS_N(\delta)=\mathcal L_p(u),\qquad \mathcal L_p(v):=\frac{2}{\sqrt{Np}}\sum_{j\lt n}(p-t_j)_+\,v_j. \tag{1.1}
```

## 2. Stability of the mass functional

**Proposition 2.1.** For every odd $`v\in\mathbb R^N`$ and $`1\le p\le n`$,

```math
|\mathcal L_p(v)|\le C\sqrt{\frac{p\log(2p)}{N}}\ \sqrt L\ \sum_{j\lt n}|(Hv)_j| .
```

*Proof.* Put $`y=\cos\phi`$, $`U_k(\cos\phi)=\sin((k+1)\phi)/\sin\phi`$, $`T_k(\cos\phi)=\cos k\phi`$, and

```math
E(y)=4y\sum_{l=0}^{n-1}v_{n-1-l}U_{2l}(y),\qquad w(y)=\frac{2\arcsin y}{\pi y}.
```

$`E`$ is an odd polynomial of degree at most $`N-1`$, and $`2/\pi\le w\le1`$ on $`[0,1]`$. Write $`\|E\|^2=\int_0^1E^2dy`$. The polynomial representation and the bound of step (c) come from sections 6, 9 and 10 of the note of Zhang and Cui. We prove all we use.

(a) *Moment identity.* For $`0\le r\lt n`$, $`\int_0^1wE\,T_{2r+1}\,dy=(Hv)_{n+r}`$. Indeed $`\arcsin y=\pi/2-\phi`$, so

```math
\int_0^1 4wy\,U_{2l}T_{2r+1}dy=\frac4\pi\int_0^{\pi/2}\Big(\frac\pi2-\phi\Big)\big[\sin(2(l+r+1)\phi)+\sin(2(l-r)\phi)\big]d\phi .
```

For an integer $`m\ne0`$, integration by parts gives $`\int_0^{\pi/2}(\pi/2-\phi)\sin(2m\phi)d\phi=\pi/(4m)`$. So the integral is $`\frac1{l+r+1}+\frac1{l-r}`$, where the second fraction is omitted for $`l=r`$. This is the coefficient of $`v_{n-1-l}`$ in $`(Hv)_{n+r}=\sum_kv_k/(n+r-k)`$, because $`k=n-1-l`$ gives $`1/(r+l+1)`$ and $`k=n+l`$ gives $`-1/(r-l)`$.

(b) *Energy bound.* Write $`E=\sum_{r\lt n}g_rT_{2r+1}`$. Then $`\frac2\pi\|E\|^2\le\int_0^1wE^2=\sum_rg_r(Hv)_{n+r}`$. Next, $`g_r=\frac4\pi\int_0^{\pi/2}E(\cos\phi)\cos((2r+1)\phi)d\phi`$. On $`[1/N,\pi/2]`$ the Cauchy-Schwarz inequality gives $`\int|E|d\phi\le(\int E^2\sin\phi\,d\phi)^{1/2}(\int_{1/N}^{\pi/2}d\phi/\sin\phi)^{1/2}\le C\sqrt L\,\|E\|`$. On $`[0,1/N]`$ we use $`\max_{[-1,1]}|E|^2\le\int_{-1}^1E^2\cdot\sum_{k\lt N}(k+\frac12)=N^2\|E\|^2`$, which follows from the expansion in normalised Legendre polynomials and $`|P_k|\le1`$. So $`|g_r|\le C\sqrt L\|E\|`$. Since $`Hv`$ is symmetric under reversal, we get

```math
\|E\|\le C\sqrt L\sum_{j\lt n}|(Hv)_j| .\tag{2.1}
```

(c) *The ramp as a test function.* Let $`h_j=(p-t_j)_+`$ and $`d_j=h_j-h_{j+1}+h_{j+2}-\cdots`$, so $`d_j+d_{j+1}=h_j`$. Let $`T(\phi)=\sum_{0\le j\lt p}d_j\sin((N-2j)\phi)`$. Note that $`d_j=0`$ for $`j\ge p`$. Put $`\sigma(\phi)=\sum_{l\lt n}v_{n-1-l}\sin((2l+1)\phi)=\sum_{j\lt n}v_j\sin((N-1-2j)\phi)`$, so $`E\sin\phi=4\cos\phi\,\sigma`$. The functions $`\sin((2m+1)\phi)`$ are orthogonal on $`(0,\pi/2)`$ with square norm $`\pi/4`$, and $`2\cos\phi\sin((N-2j)\phi)=\sin((N-1-2j)\phi)+\sin((N+1-2j)\phi)`$. Hence, with $`v_{-1}:=0`$,

```math
\frac2\pi\int_0^{\pi/2}E\,T\sin\phi\,d\phi=\frac4\pi\int_0^{\pi/2}\sigma\,2\cos\phi\,T\,d\phi=\sum_jd_j(v_j+v_{j-1})=\sum_{j\lt n}(d_j+d_{j+1})v_j=\sum_{j\lt n}h_jv_j .
```

(d) *Size of $`T`$.* Let $`\varepsilon_j=d_j-(p-j)_+/2`$. Then $`\varepsilon_j+\varepsilon_{j+1}=h_j-\frac12(p-j)_+-\frac12(p-j-1)_+`$. This is $`0`$ if $`j+1\le p`$. For $`f=p-j\in[0,1)`$ we have $`\varepsilon_{j+1}=0`$ and $`\varepsilon_j=(f-\frac12)_+-f/2\in[-\frac14,0]`$. So $`|\varepsilon_j|\le1/4`$ for all $`j\ge0`$. This gives $`|T|\le\sum_{j\lt p}|d_j|\le Cp^2`$. The coefficients $`(p-j)_+/2`$ decrease to zero and the partial sums of $`e^{-2ij\phi}`$ are at most $`1/\sin\phi`$ in modulus, so summation by parts gives $`|T|\le p/(2\sin\phi)+(p+1)/4\le Cp/\sin\phi`$ on $`(0,\pi/2]`$. Splitting at $`\phi=1/p`$,

```math
\int_0^{\pi/2}T^2\sin\phi\,d\phi\le Cp^4\int_0^{1/p}\phi\,d\phi+Cp^2\int_{1/p}^{\pi/2}\frac{d\phi}{\sin\phi}\le Cp^2\log(2p).
```

By (c) and the Cauchy-Schwarz inequality $`|\mathcal L_p(v)|\le\frac{C}{\sqrt{Np}}\|E\|\,p\sqrt{\log(2p)}`$. Insert (2.1). $`\square`$

## 3. The half-line problem

### 3.1 The function D

For $`x\ge1`$ let $`a(x)=\arctan(\log x/\pi)`$. Then $`0\le a(x)\le\min(\pi/2,(x-1)/\pi)`$. For $`z\in\Omega:=\mathbb C\setminus[1,\infty)`$ put

```math
D(z)=\frac1\pi\int_1^\infty a(x)\Big[\frac1{x-z}-\frac1{x-1}\Big]dx=-\frac{1-z}{\pi}\int_1^\infty\frac{a(x)}{(x-1)(x-z)}dx .
```

The last integral converges absolutely and $`D`$ is analytic in $`\Omega`$. For $`|z|\lt 1`$, expansion in powers of $`z`$ gives

```math
D(z)=\sum_{m\ge1}d_m(z^m-1),\qquad d_m=\frac1\pi\int_1^\infty a(x)x^{-m-1}dx=\frac1m\int_0^\infty\frac{e^{-m\ell}}{\pi^2+\ell^2}d\ell\in\Big(0,\frac1{\pi^2m^2}\Big], \tag{3.1}
```

where we integrated by parts and put $`x=e^\ell`$. So $`D`$ is bounded and continuous on the closed unit disc.

**Circle means.** Let $`c`$ be real, $`\varrho\gt 0`$, $`x`$ real and $`X=|x-c|`$. The mean of $`1/|x-z|`$ over the circle $`|z-c|=\varrho`$ satisfies

```math
\frac1{2\pi}\int_0^{2\pi}\frac{d\theta}{|x-c-\varrho e^{i\theta}|}\le C\,\frac{1+\log^+\frac{\varrho}{|X-\varrho|}}{\max(X,\varrho)} . \tag{3.0}
```

Indeed, if $`X\ge2\varrho`$ or $`X\le\varrho/2`$, then $`|x-z|\ge|X-\varrho|\ge\frac12\max(X,\varrho)`$. Otherwise let $`\theta\in[-\pi,\pi]`$ be the angle between $`z-c`$ and $`x-c`$. Then $`|x-z|^2=(X-\varrho)^2+4X\varrho\sin^2(\theta/2)`$, so $`|x-z|\ge|X-\varrho|`$ and $`|x-z|\ge\sqrt2\,\varrho|\theta|/\pi`$. Put $`\theta_0=|X-\varrho|/\varrho\le1`$. The part $`|\theta|\le\theta_0`$ contributes at most $`C/\varrho`$, and the part $`|\theta|\ge\theta_0`$ at most $`\frac C\varrho\int_{\theta_0}^\pi\frac{d\theta}\theta\le\frac C\varrho(1+\log\frac1{\theta_0}+\log\pi)`$.

We also use $`\frac{a(x)}{x-1}\le\min\big(\frac1\pi,\frac\pi{2(x-1)}\big)\le\frac Cx`$ for $`x\ge1`$.

**Lemma 3.1.** For $`z\in\mathbb C\setminus[0,\infty)`$ let $`\mathsf L=\log(-z)`$, $`|\mathrm{Im}\,\mathsf L|\lt \pi`$. Then

```math
e^{D(z)+D(1/z)}=\frac2\pi\cdot\frac{\mathsf L/2}{\sinh(\mathsf L/2)} . \tag{3.2}
```

In particular $`e^{-D(-1)}=\sqrt{\pi/2}`$.

*Proof.* The function $`q(\zeta)=\zeta/\sinh\zeta`$ is analytic and has no zero or pole in $`|\mathrm{Im}\,\zeta|\lt \pi`$ (the zeros of $`\sinh`$ are $`i\pi k`$, and $`\zeta=0`$ is removable). So $`e(z)=\log q(\mathsf L/2)`$ is defined and analytic on $`\mathbb C\setminus[0,\infty)`$ by $`e(-1)=0`$. Since $`q`$ is even and $`\log(-1/z)=-\mathsf L`$, we have $`e(1/z)=e(z)`$. On $`z=e^{i\theta}`$, $`0\lt \theta\lt 2\pi`$, $`\mathsf L=i(\theta-\pi)`$ and $`e`$ is real, with limit $`\log(\pi/2)`$ as $`z\to1`$.

For $`x=e^\ell\gt 1`$ the boundary values from above and below have $`\mathsf L=\ell\mp i\pi`$ and $`\sinh(\mathsf L/2)=\mp i\cosh(\ell/2)`$, so $`q=(\pi\pm i\ell)/(2\cosh(\ell/2))`$. By continuity from $`z\to1`$ the imaginary part of $`e(x\pm i0)`$ is $`\pm\arctan(\ell/\pi)=\pm a(x)`$. Since $`a`$ is real analytic on $`(1,\infty)`$, $`D`$ also has continuous boundary values there, and the Plemelj formula gives $`D(x+i0)-D(x-i0)=2ia(x)`$.

Let $`G(z)=D(z)+D(1/z)-e(z)`$. $`D(1/z)`$ is analytic across $`(1,\infty)`$, so the jump of $`G`$ across $`(1,\infty)`$ is zero. By $`G(1/z)=G(z)`$ the jump across $`(0,1)`$ is zero too. So $`G`$ is analytic in $`\mathbb C\setminus\{0,1\}`$.

*The point 1.* $`e`$ is bounded near $`1`$. Let $`|z-1|=\varrho\le1/2`$. Then $`|D(z)|\le\frac{\varrho}{\pi}\int_1^\infty\frac{a(x)}{x-1}\frac{dx}{|x-z|}`$. Take means over the circle and use (3.0) with $`c=1`$, $`X=x-1=v`$. The mean of $`|D|`$ is at most

```math
C\varrho\int_0^{2\varrho}\frac{1+\log^+\frac\varrho{|v-\varrho|}}{\varrho}dv+C\varrho\int_{2\varrho}^\infty\min\Big(1,\frac1v\Big)\frac{dv}v\le C\varrho+C\varrho\Big(1+\log\frac1\varrho\Big)\le C .
```

For $`D(1/z)`$ put $`w=1/z`$. It runs over the circle with centre $`c'=\frac1{1-\varrho^2}`$ and radius $`\varrho'=\frac\varrho{1-\varrho^2}`$. On it $`|w-1|\le2\varrho`$, and $`|dw|=|dz|/|z|^2`$ is comparable to $`|dz|`$. Here $`0\lt c'-1=\varrho\varrho'\le\varrho'/2`$. Use (3.0) with $`X=|x-c'|`$. On $`x-1\le4\varrho'`$ the integral of $`(1+\log^+\frac{\varrho'}{|X-\varrho'|})/\varrho'`$ is at most $`C`$. On $`x-1\ge4\varrho'`$ we have $`X\ge\frac12(x-1)\ge2\varrho'`$, the logarithm vanishes, and the bound is as before. So the mean of $`|D(1/z)|`$ is bounded too. Hence the Laurent coefficient of $`(z-1)^{-m}`$, $`m\ge1`$, is $`O(\varrho^m)`$ and vanishes. The singularity is removable. Letting $`z\to1`$ along the unit circle, where $`D(z)`$ and $`D(1/z)`$ tend to $`0`$ by (3.1), we get $`G(1)=-\log(\pi/2)`$.

*Infinity and 0.* Let $`|z|=R\ge2`$. With $`\zeta=\mathsf L/2`$, $`\mathrm{Re}\,\zeta=\frac12\log R\gt 0`$ and $`|\mathrm{Im}\,\zeta|\lt \pi/2`$. Then $`\mathrm{Re}\,\zeta\gt 0`$ and $`\mathrm{Re}\sinh\zeta\gt 0`$, so $`|\mathrm{Im}\,e|\le C`$, and $`|\mathrm{Re}\,e|=|\log|\zeta|-\log|\sinh\zeta||\le C\log(2R)`$ since $`|\sinh\zeta|\ge\sinh(\frac12\log R)`$. $`D(1/z)`$ is bounded. Since $`|z-1|\le2R`$, (3.0) with $`c=0`$ bounds the mean over $`|z|=R`$ of $`|D(z)|`$ by

```math
CR\int_1^\infty\frac1x\,\frac{1+\log^+\frac R{|x-R|}}{\max(x,R)}dx\le C\int_1^{R/2}\frac{dx}x+\frac CR\int_{R/2}^{2R}\Big(1+\log^+\frac R{|x-R|}\Big)dx+CR\int_{2R}^\infty\frac{dx}{x^2}\le C\log(2R).
```

 So the Laurent coefficient of $`z^m`$, $`m\ge1`$, of $`G`$ in $`\mathbb C\setminus\{0\}`$ is $`O(R^{-m}\log R)`$ and vanishes. By $`G(1/z)=G(z)`$ those with $`m\le-1`$ vanish too. So $`G`$ is the constant $`-\log(\pi/2)`$. At $`z=-1`$ this reads $`2D(-1)=-\log(\pi/2)`$. $`\square`$

**Lemma 3.2.** Put $`s=1-z`$. For $`|s|\le1/2`$, $`|\arg s|\le3\pi/4`$,

```math
D(z)=\frac1{\pi^2}s\log s-\lambda s+O\big(|s|^2(1+\log(1/|s|))\big),\qquad
\pi^2\Big(\frac14+\lambda\Big)=1+\log\pi+2\sum_{k\ge1}\frac{\log(2k)}{4k^2-1}.
```

*Proof.* Let $`b(v)=a(1+v)`$, so $`D=-\frac s\pi\int_0^\infty\frac{b(v)}{v(v+s)}dv`$ and $`|b(v)-v/\pi|\le Cv^2`$ on $`[0,1]`$. In the sector $`|v+s|\ge c(v+|s|)`$. We have $`\frac1\pi\int_0^1\frac{dv}{v+s}=\frac1\pi(\log(1+s)-\log s)=-\frac1\pi\log s+O(|s|)`$. Also

```math
\int_0^1\frac{b(v)-v/\pi}{v(v+s)}dv=\int_0^1\frac{b(v)-v/\pi}{v^2}dv-s\int_0^1\frac{b(v)-v/\pi}{v^2(v+s)}dv,
```

where the last term is $`O(|s|(1+\log(1/|s|)))`$, and $`\int_1^\infty\frac{b}{v(v+s)}dv=\int_1^\infty\frac{b}{v^2}dv+O(|s|)`$. This proves the expansion with $`\lambda=I/\pi`$ and

```math
I=\int_0^1\frac{b(v)-v/\pi}{v^2}dv+\int_1^\infty\frac{b(v)}{v^2}dv=\lim_{\varepsilon\to0}\Big[\int_\varepsilon^\infty\frac{b(v)}{v^2}dv+\frac{\log\varepsilon}\pi\Big].
```

Integrate by parts and put $`v=e^\ell-1`$, $`\eta=\log(1+\varepsilon)`$:

```math
\int_\varepsilon^\infty\frac{b}{v^2}dv=\frac{b(\varepsilon)}\varepsilon+\pi\int_\eta^\infty\frac{d\ell}{(\pi^2+\ell^2)(e^\ell-1)},\qquad
\frac1{e^\ell-1}=\frac1\ell-\frac12+\sum_{k\ge1}\frac{2\ell}{\ell^2+4\pi^2k^2}.
```

Here $`b(\varepsilon)/\varepsilon\to1/\pi`$. The three parts give $`\int_\eta^\infty\frac{d\ell}{\ell(\pi^2+\ell^2)}=\frac1{2\pi^2}\log(1+\pi^2/\eta^2)=\frac{\log\pi-\log\eta}{\pi^2}+o(1)`$, $`\frac12\int_0^\infty\frac{d\ell}{\pi^2+\ell^2}=\frac14`$, and $`\int_0^\infty\frac{2\ell\,d\ell}{(\ell^2+\pi^2)(\ell^2+4\pi^2k^2)}=\frac{2\log(2k)}{\pi^2(4k^2-1)}`$. The terms of the series are positive, so the interchange is justified. Since $`\log\eta-\log\varepsilon\to0`$, $`I=\frac1\pi+\frac{\log\pi}\pi-\frac\pi4+\frac2\pi\sum_k\frac{\log(2k)}{4k^2-1}`$. Multiply by $`\pi`$. $`\square`$

**The constant.** $`\psi(3/2)=\psi(-1/2)=2-\gamma_E-2\log2`$, and $`\sum_{k\ge1}\frac2{4k^2-1}=1`$. Also $`\frac{2}{4k^2-1}=\frac1{2k-1}-\frac1{2k+1}`$, and summation by parts gives $`\sum_{k\ge1}\frac{2\log k}{4k^2-1}=\sum_{k\ge1}\frac{\log(1+1/k)}{2k+1}`$. Hence

```math
\pi^2\Big(\frac14+\lambda\Big)-\psi(\tfrac32)=\Lambda . \tag{3.3}
```

### 3.2 The half-line solution

Let

```math
W(z)=\pi^{-1/2}(1-z)^{-1/2}(1+z)^{-1}e^{-D(z)}=\sum_{j\ge0}W_jz^j .
```

$`W`$ is analytic in $`\Omega\setminus\{-1\}`$. Near $`-1`$ it is $`R/(1+z)`$ plus an analytic function, with $`R=\pi^{-1/2}2^{-1/2}\sqrt{\pi/2}=\frac12`$ by Lemma 3.1. Define

```math
S(t)=\frac1{2\pi}\Big[t^{-1/2}-\frac{t^{-3/2}}{2\pi^2}(\Lambda+\log t)\Big],\qquad
P(t)=\frac1{2\pi}\Big[\frac43t^{3/2}+\frac{2}{\pi^2}t^{1/2}(\Lambda+\log t)\Big].
```

Differentiation shows $`P''=S`$. Put $`W^s_j=W_j-\frac12(-1)^j`$.

**Lemma 3.3 (coefficient bound).** Let $`K\gt 0`$ and let $`F`$ be analytic in $`\{|z|\lt 2\}\setminus[1,2)`$ with $`|F(z)|\le K|1-z|^{-\alpha}(1+|\log|1-z||)^k`$ on $`\{|z|\le3/2,\ |\arg(1-z)|\le3\pi/4\}`$, $`\alpha`$ real, $`k\ge0`$. Then $`|[z^M]F|\le C_{\alpha,k}K(M+1)^{\alpha-1}\log^k(M+2)`$ for $`M\ge0`$.

*Proof.* Use the Cauchy integral over the contour made of the arc $`|z-1|=\frac1{2(M+1)}`$, the two segments $`z=1+\varrho e^{\pm i\pi/4}`$ up to $`|z|=3/2`$, and the arc of $`|z|=3/2`$ that joins their ends through $`-3/2`$. On the small arc $`|z|^{-M-1}\le(1-\frac1{2(M+1)})^{-M-1}\le2`$, which gives the bound. On the segments $`|z|\ge1+\varrho/\sqrt2`$, so they contribute at most $`CK\int_{1/(2(M+1))}^{\infty}\varrho^{-\alpha}(1+|\log\varrho|)^k(1+\varrho/\sqrt2)^{-M-1}\mathbf 1_{\varrho\le1}d\varrho`$, which has the stated size. The outer arc gives $`O(K(3/2)^{-M})`$. $`\square`$

We also use, for $`M\ge1`$ and fixed $`\nu\ne0,-1,\dots`$,

```math
[z^M](1-z)^{-\nu}=\frac{\Gamma(M+\nu)}{\Gamma(\nu)\Gamma(M+1)},\qquad [z^M](1-z)^{-\nu}\log(1-z)=-\frac{\Gamma(M+\nu)}{\Gamma(\nu)\Gamma(M+1)}\big(\psi(M+\nu)-\psi(\nu)\big), \tag{3.4}
```

with $`\frac{\Gamma(M+\nu)}{\Gamma(M+1)}=M^{\nu-1}\big(1+\frac{\nu(\nu-1)}{2M}+O(M^{-2})\big)`$ and $`\psi(M+\nu)=\log M+O(1/M)`$. The second formula is the $`\nu`$-derivative of the first.

**Lemma 3.4.** For $`j\ge0`$ and $`M\ge1`$:

1. $`W^s_j=S(t_j)+O\big(t_j^{-5/2}\log^2(2+t_j)\big)`$.
2. $`Q_M:=\sum_{j\lt M}(M-t_j)W_j=P(M)+O\big(M^{-1/2}\log^2(2M)\big)`$.
3. $`Y_M:=\sum_{j\lt M}W_j=P'(M)-\frac14(-1)^M+O\big(M^{-1/2}\log(2M)\big)`$.

*Proof.* By Lemma 3.2, $`e^{-D}=1-\frac1{\pi^2}s\log s+\lambda s+O(|s|^2(1+|\log|s||)^2)`$ in the sector near $`z=1`$. Away from $`1`$, the function $`e^{-D}`$ is bounded on the region of Lemma 3.3.

(1) $`W-\frac12(1+z)^{-1}`$ is analytic in $`\{|z|\lt 2\}\setminus[1,2)`$. Since $`(1+z)^{-1}=\frac12(1+\frac s2+O(s^2))`$, near $`z=1`$ it equals

```math
\frac1{2\sqrt\pi}\Big[s^{-1/2}+\Big(\frac12+\lambda\Big)s^{1/2}-\frac1{\pi^2}s^{1/2}\log s\Big]+(\text{polynomial of degree 1 in }s)+O(|s|^{3/2}(1+|\log|s||)^2).
```

The polynomial has no coefficients of index $`j\ge2`$. By (3.4), with $`t=j+\frac12`$ and $`j^{-1/2}(1-\frac1{8j})=t^{-1/2}(1+\frac1{8t}+O(t^{-2}))`$, the coefficients of $`s^{-1/2}`$, $`s^{1/2}`$ and $`s^{1/2}\log s`$ are

```math
\frac1{\sqrt\pi}\Big(t^{-1/2}+\frac18t^{-3/2}\Big),\qquad -\frac1{2\sqrt\pi}t^{-3/2},\qquad \frac1{2\sqrt\pi}t^{-3/2}\big(\log t-\psi(-\tfrac12)\big),
```

up to $`O(t^{-5/2}\log(2+t))`$. The sum is $`\frac1{2\pi}\big[t^{-1/2}-\frac12t^{-3/2}(\frac14+\lambda)-\frac1{2\pi^2}t^{-3/2}(\log t-\psi(\frac32))\big]=S(t)`$ by (3.3). Lemma 3.3 with $`\alpha=-3/2`$ bounds the rest. The cases $`j=0,1`$ are absorbed in the constant.

(2) $`\sum_{m\ge1}(m-\frac12)z^m=\frac{z(1+z)}{2(1-z)^2}`$, so $`Q_M=[z^M]F`$ with $`F=\frac{z}{2\sqrt\pi}s^{-5/2}e^{-D}`$. The pole at $`-1`$ has cancelled. With $`z=1-s`$,

```math
F=\frac1{2\sqrt\pi}\Big[s^{-5/2}+(\lambda-1)s^{-3/2}-\frac1{\pi^2}s^{-3/2}\log s\Big]+O(|s|^{-1/2}(1+|\log|s||)^2).
```

By (3.4) the coefficients are $`\frac4{3\sqrt\pi}(M^{3/2}+\frac{15}8M^{1/2})`$, $`\frac2{\sqrt\pi}M^{1/2}`$ and $`-\frac2{\sqrt\pi}M^{1/2}(\log M-\psi(\frac32))`$, up to $`O(M^{-1/2}\log(2M))`$. The sum is

```math
\frac1{2\pi}\Big[\frac43M^{3/2}+M^{1/2}\Big(\frac52+2\lambda-2\Big)+\frac2{\pi^2}M^{1/2}(\log M-\psi(\tfrac32))\Big]=P(M).
```

(3) $`Y_M=[z^M]\frac{z}{1-z}W(z)`$. Near $`-1`$ this function is $`-\frac14(1+z)^{-1}`$ plus an analytic function, which gives $`-\frac14(-1)^M`$. Near $`1`$ it is $`\frac1{2\sqrt\pi}s^{-3/2}+O(|s|^{-1/2}(1+|\log|s||))`$, which gives $`\frac1\pi M^{1/2}+O(M^{-1/2}\log(2M))`$, and $`P'(M)=\frac1\pi M^{1/2}+O(M^{-1/2}\log(2M))`$. $`\square`$

**Lemma 3.5 (half-line equation).** For every $`j\ge0`$ the series $`\sum_{k\ge0,k\ne j}\frac{W_k}{j-k}`$ converges and equals $`0`$.

*Proof.* It converges by Lemma 3.4(1), since $`\sum(-1)^k/k`$ converges and $`k^{-1/2}/k`$ is summable. By Abel's theorem its value is $`\lim_{r\uparrow1}\sum_{k\ne j}\frac{r^kW_k}{j-k}`$. For $`z=e^{i\theta}`$, $`0\lt \theta\lt 2\pi`$, let $`\sigma(z)=\sum_{m\ne0}z^m/m=i(\pi-\theta)=-\mathsf L`$. For $`r\lt 1`$ the sum is the Fourier coefficient of index $`j`$ of $`\sigma(z)W(rz)`$. We let $`r\to1`$ under the integral. This is allowed. Near $`z=-1`$, $`|\sigma(z)|\le C|1+z|\le2C|1+rz|`$. Near $`z=1`$, $`|W(rz)|\le C|1-rz|^{-1/2}\le C'|1-z|^{-1/2}`$. Elsewhere all is bounded, because $`D`$ is bounded on the closed disc. So the value is the Fourier coefficient of index $`j`$ of $`\sigma W`$ on the circle.

By (3.2), $`-\mathsf L=-\pi\sinh(\mathsf L/2)e^{D(z)+D(1/z)}`$. With $`(-z)^{1/2}=e^{\mathsf L/2}`$ we have $`-2\sinh(\mathsf L/2)=(-z)^{-1/2}(1+z)`$. Hence

```math
\sigma(z)W(z)=\frac{\sqrt\pi}2(-z)^{-1/2}(1-z)^{-1/2}e^{D(1/z)}=-\frac{\sqrt\pi}2\,z^{-1}(1-1/z)^{-1/2}e^{D(1/z)} .
```

For the last step note $`1-1/z=(1-z)(-1/z)`$ with arguments $`\frac{\theta-\pi}2+(\pi-\theta)=\frac{\pi-\theta}2`$, so all roots are principal. The function $`\zeta(1-\zeta)^{-1/2}e^{D(\zeta)}`$ of $`\zeta=1/z`$ is analytic in $`|\zeta|\lt 1`$, vanishes at $`\zeta=0`$, and is $`O(|1-\zeta|^{-1/2})`$. So $`\sigma W`$ has Fourier coefficients only at strictly negative indices. $`\square`$

## 4. The trial vector

On $`0\lt x\lt 1`$ put $`r=\sqrt{x(1-x)}`$, $`c=-\frac{\Lambda+\log N}{2\pi^2}`$, and

```math
u_0(x)=-\frac{x-1/2}{\pi r},\qquad u_1(x)=\frac1{r^3}\Big[\frac1{4\pi^3}\log\frac{1-x}x-\frac c\pi\Big(x-\frac12\Big)\Big],\qquad U(t)=u_0(t/N)+\frac1Nu_1(t/N).
```

The trial vector is, for $`0\le j\lt N`$,

```math
\tilde u_j=\sqrt N\big(W^s_j-W^s_{N-1-j}\big)+\frac{\sqrt N}2(-1)^j+g(t_j),\qquad g(t)=U(t)-\sqrt N\big[S(t)-S(N-t)\big]. \tag{4.1}
```

It is odd, because $`U(N-t)=-U(t)`$ and $`(-1)^{N-1-j}=-(-1)^j`$. Define $`\hat G`$ on $`\mathbb R\setminus\{0,N\}`$ by

```math
\hat G(t)=\mathbf 1_{(0,N)}(t)\,U(t)-\sqrt N\,S(t)\mathbf 1_{t\gt 0}+\sqrt N\,S(N-t)\mathbf 1_{t\lt N}. \tag{4.2}
```

So $`\hat G=g`$ on $`(0,N)`$, and $`\hat G(N-t)=-\hat G(t)`$.

**Lemma 4.1.** For $`0\le j\lt n`$, $`\displaystyle (H\tilde u)_j=\sum_{k\in\mathbb Z,k\ne j}\frac{\hat G(t_k)}{j-k}+O(N^{-2}L^3).`$

*Proof.* Lemma 3.5 gives $`\sum_{0\le k\lt N,k\ne j}\frac{W^s_k}{j-k}=-\sum_{k\ge N}\frac{W^s_k}{j-k}-\frac12\sum_{k\ge0,k\ne j}\frac{(-1)^k}{j-k}`$. Apply this with $`N-1-j`$ in place of $`j`$ and substitute $`k\to N-1-k`$. This gives

```math
-\sum_{0\le k\lt N,k\ne j}\frac{W^s_{N-1-k}}{j-k}=\sum_{k\lt 0}\frac{W^s_{N-1-k}}{j-k}-\frac12\sum_{k\le N-1,k\ne j}\frac{(-1)^k}{j-k}.
```

Add the two lines and $`\frac12\sum_{0\le k\lt N,k\ne j}\frac{(-1)^k}{j-k}`$. The alternating sums combine to $`-\frac12\sum_{k\in\mathbb Z,k\ne j}\frac{(-1)^k}{j-k}=0`$, since the terms $`k=j\pm m`$ cancel. So

```math
(H\tilde u)_j=-\sqrt N\sum_{k\ge N}\frac{W^s_k}{j-k}+\sqrt N\sum_{k\lt 0}\frac{W^s_{N-1-k}}{j-k}+\sum_{0\le k\lt N,k\ne j}\frac{g(t_k)}{j-k}.
```

Replace $`W^s_k`$ by $`S(t_k)`$ for $`k\ge N`$, and $`W^s_{N-1-k}`$ by $`S(N-t_k)`$ for $`k\lt 0`$. For $`j\lt n`$ we have $`k-j\ge k/2`$ in the first sum and $`j-k\ge|k|`$ in the second. By Lemma 3.4(1) the errors are at most $`C\sqrt N\sum_{k\ge N}k^{-7/2}\log^2(2+k)`$ and $`C\sqrt N\sum_{m\ge1}(N+m)^{-5/2}\log^2(2+N+m)\,m^{-1}`$, which are $`O(N^{-2}L^3)`$. $`\square`$

**Lemma 4.2 (exact continuous equation).** Write $`S=S_0+S_1`$ with $`S_0(t)=\frac{t^{-1/2}}{2\pi}`$. For $`0\lt t\lt N`$

```math
\mathrm{PV}\!\int_{\mathbb R}\frac{\hat G(\tau)}{t-\tau}d\tau+\hat G'(t)=1+\frac{d}{dt}\Big[\frac1Nu_1(t/N)-\sqrt N\,S_1(t)\Big]-\sqrt N\,S_1'(N-t).
```

*Proof.* We give an analytic function $`F`$ in the upper half plane with $`\mathrm{Im}\,F=\hat G`$ on $`\mathbb R`$. For $`\zeta`$ in the upper half plane let $`\zeta^{1/2}`$, $`(\zeta-1)^{1/2}`$ have arguments in $`(0,\pi/2)`$ and put $`\varpi(\zeta)=\zeta^{1/2}(\zeta-1)^{1/2}`$. Then $`\varpi(\zeta)\sim\zeta`$ at infinity, $`\varpi=ir`$ on $`(0,1)`$, and $`\varpi`$ is real on the rest of $`\mathbb R`$. Let

```math
F_0(\zeta)=\frac{\zeta-1/2}{\pi\varpi(\zeta)},\quad F_1(\zeta)=\frac1{\varpi(\zeta)^3}\Big[\frac1{4\pi^3}\log\frac{\zeta-1}\zeta-\frac c\pi\Big(\zeta-\frac12\Big)\Big],\quad
\Phi(z)=\frac i{2\pi}z^{-1/2}-\frac{i}{4\pi^3}z^{-3/2}\big(\Lambda+\log(-z)\big).
```

Here $`\log(-z)=\log z-i\pi`$. Let $`\Phi^*(z)=-\overline{\Phi(N-\bar z)}`$ and

```math
F(z)=F_0(z/N)-\frac1\pi+\frac1NF_1(z/N)-\sqrt N\,\Phi(z)+\sqrt N\,\Phi^*(z).
```

*Boundary values.* On $`(0,1)`$: $`F_0=-i\frac{x-1/2}{\pi r}`$, so $`\mathrm{Im}F_0=u_0`$ and $`\mathrm{Re}F_0=0`$. Also $`\varpi^{-3}=i/r^3`$ and $`\log\frac{x-1}x=\log\frac{1-x}x+i\pi`$, so $`\mathrm{Im}F_1=u_1`$ and $`\mathrm{Re}F_1=-\frac1{4\pi^2r^3}`$. Outside $`[0,1]`$ both are real. For $`t\gt 0`$: $`\mathrm{Im}\Phi=S(t)`$ and $`\mathrm{Re}\Phi=-\frac{t^{-3/2}}{4\pi^2}`$. For $`t\lt 0`$: $`z^{-1/2}=-i|t|^{-1/2}`$, $`z^{-3/2}=i|t|^{-3/2}`$ and $`\log(-z)=\log|t|`$, so $`\Phi`$ is real. By reflection $`\mathrm{Im}\Phi^*(t)=S(N-t)\mathbf 1_{t\lt N}`$, and $`\mathrm{Re}\Phi^*(t)=\frac{(N-t)^{-3/2}}{4\pi^2}`$ for $`t\lt N`$. So $`\mathrm{Im}F=\hat G`$.

*Growth.* $`F_0(\zeta)-\frac1\pi=O(|\zeta|^{-2})`$ and $`F_1(\zeta)=O(|\zeta|^{-2})`$ at infinity for fixed $`N`$, so $`F=O(|z|^{-1/2})`$. Near $`z=0`$ use $`\varpi(\zeta)=i\zeta^{1/2}(1-\zeta)^{1/2}`$ and $`\log\frac{\zeta-1}\zeta=\log(1-\zeta)-\log(-\zeta)`$. The $`\zeta^{-3/2}`$ part of $`\frac1NF_1(z/N)`$ is

```math
\frac{i}{N}\Big(\frac zN\Big)^{-3/2}\Big[-\frac{\log(-z)-\log N}{4\pi^3}+\frac c{2\pi}\Big]=-\frac{i\sqrt N}{4\pi^3}z^{-3/2}\big(\log(-z)+\Lambda\big),
```

which is cancelled by the same part of $`\sqrt N\Phi`$. So $`F=O(|z|^{-1/2}(1+|\log|z||))`$ near $`0`$. The same bound holds near $`N`$, because $`F(z)=\overline{F(N-\bar z)}`$. To see this symmetry, put $`\zeta'=1-\bar\zeta`$. Then $`\varpi(\zeta')=-\overline{\varpi(\zeta)}`$, since both sides have the same square and the same behaviour at infinity. Also $`\zeta'-\frac12=-\overline{(\zeta-\frac12)}`$ and $`\log\frac{\zeta'-1}{\zeta'}=-\overline{\log\frac{\zeta-1}\zeta}`$. So $`F_i(\zeta')=\overline{F_i(\zeta)}`$ for $`i=0,1`$, and the last two terms of $`F`$ are exchanged by the definition of $`\Phi^*`$.

*Hilbert transform.* The Cauchy formula in the upper half plane, and Cauchy's theorem for $`\overline F`$, give $`F(z)=\frac1\pi\int_{\mathbb R}\frac{\mathrm{Im}F(\tau)}{\tau-z}d\tau`$ for $`\mathrm{Im}\,z\gt 0`$. The large semicircles contribute nothing since $`F\to0`$, and the singularities on the line are integrable. At a point $`t\ne0,N`$, where $`\hat G`$ is smooth, the Plemelj formula gives $`\mathrm{PV}\int\frac{\hat G(\tau)}{t-\tau}d\tau=-\pi\,\mathrm{Re}F(t)`$. For $`0\lt t\lt N`$, $`x=t/N`$, this is

```math
1+\frac1{4\pi Nr^3}-\frac{\sqrt N}{4\pi}t^{-3/2}-\frac{\sqrt N}{4\pi}(N-t)^{-3/2}.
```

On the other hand $`\hat G'(t)=\frac1Nu_0'(x)+\frac{d}{dt}\frac{u_1(t/N)}N-\sqrt N S'(t)-\sqrt NS'(N-t)`$. Here $`u_0'=-\frac1{4\pi r^3}`$, because $`\big(\frac{x-1/2}r\big)'=\frac{r^2+(x-1/2)^2}{r^3}=\frac1{4r^3}`$, and $`S_0'(t)=-\frac{t^{-3/2}}{4\pi}`$. These terms cancel the three terms above. What remains is the claim. $`\square`$

## 5. The residual

For $`0\lt t\le3N/4`$ let $`\gamma(t)=U(t)-\sqrt N\,S(t)`$. For $`t\lt N`$ let $`J(t)=\sqrt N\,S(N-t)`$. So $`\hat G=\gamma\mathbf 1_{t\gt 0}+J`$ on $`(-\infty,3N/4]`$.

**Lemma 5.1.** For $`0\le i\le3`$:

```math
|\gamma^{(i)}(t)|\le CLN^{-1/2}t^{1/2-i}\ \ (\tfrac14\le t\le\tfrac{3N}4),\qquad |\gamma(t)|\le CN^{-1/2}(L+|\log t|)t^{-1/2}\ \ (0\lt t\le1),
```

and $`|J^{(i)}(t)|\le C\sqrt N(N-t)^{-1/2-i}`$ for $`t\le3N/4`$. In addition $`\big|\frac d{dt}[\frac1Nu_1(t/N)-\sqrt NS_1(t)]\big|\le CLN^{-1/2}t^{-3/2}`$ for $`\frac12\le t\le\frac N2`$.

*Proof.* With $`x=t/N`$, $`\sqrt NS_0(t)=\frac{x^{-1/2}}{2\pi}`$ and

```math
\sqrt NS_1(t)=-\frac{1}{4\pi^3N}x^{-3/2}(\Lambda+\log N+\log x)=\frac1Nx^{-3/2}\Big(\frac c{2\pi}-\frac{\log x}{4\pi^3}\Big).
```

These are the leading terms of $`u_0`$ and $`\frac1Nu_1`$ at $`x=0`$. The factors $`(1-x)^{-1/2}`$, $`(1-x)^{-3/2}`$ and $`\log(1-x)`$ are analytic in $`|x|\lt 1`$. So on $`(0,3/4]`$

```math
u_0-\frac{x^{-1/2}}{2\pi}=x^{1/2}\alpha_0(x),\qquad u_1-x^{-3/2}\Big(\frac c{2\pi}-\frac{\log x}{4\pi^3}\Big)=x^{-1/2}\big[\alpha_1(x)\log x+\alpha_2(x)+c\,\alpha_3(x)\big]
```

with fixed functions $`\alpha_i`$ analytic in $`|x|\lt 1`$. Since $`|c|\le CL`$, and $`N^{-i}x^{1/2-i}=N^{-1/2}t^{1/2-i}`$, and $`N^{-1-i}x^{-1/2-i}=N^{-1/2}t^{-1/2-i}`$, all bounds for $`\gamma`$ and the last claim follow. For $`t\ge1/4`$ we used $`|\log x|\le CL`$ and $`t^{-1/2}\le4t^{1/2}`$. The bound for $`J`$ follows from $`|S^{(i)}(\tau)|\le C\tau^{-1/2-i}`$ for $`\tau\ge N/4\ge4`$. $`\square`$

**Proposition 5.2.** $`\displaystyle\sum_{j\lt n}|(H\tilde u)_j-1|\le CN^{-1/2}L^2.`$

*Proof.* Fix $`0\le j\lt n`$ and write $`t=t_j\in[\frac12,\frac N2)`$. Let $`I_k=[k,k+1]`$ and

```math
h(\tau)=\frac{\hat G(\tau)-\hat G(t)}{t-\tau},\qquad h(t)=-\hat G'(t),\qquad \varepsilon_k=h(t_k)-\int_{I_k}h .
```

For every $`K`$, $`\sum_{0\lt |k-j|\le K}\frac1{j-k}=0`$, and the principal value of $`\int\frac{d\tau}{t-\tau}`$ over the union of the cells with $`|k-j|\le K`$ is zero. Since $`\hat G=O(|\tau|^{-1/2})`$ at infinity we may let $`K\to\infty`$, and

```math
\sum_{k\ne j}\frac{\hat G(t_k)}{j-k}-\hat G'(t)-\mathrm{PV}\!\int\frac{\hat G(\tau)}{t-\tau}d\tau=\sum_{k\in\mathbb Z}\varepsilon_k . \tag{5.1}
```

For a $`C^2`$ function the midpoint error on a unit cell is at most $`\frac1{24}\sup|h''|`$. We show

```math
\sum_k|\varepsilon_k|\le CLN^{-1/2}t^{-1}+CLN^{-3/2}. \tag{5.2}
```

*Cells inside $`[-n,3N/4]`$.* Here $`h=h_J+h_\gamma`$ with $`h_J(\tau)=\frac{J(\tau)-J(t)}{t-\tau}=-\int_0^1J'(t+v(\tau-t))dv`$ and $`h_\gamma(\tau)=\frac{\gamma(\tau)\mathbf 1_{\tau\gt 0}-\gamma(t)}{t-\tau}`$. By Lemma 5.1, $`|h_J''|\le\sup|J'''|\le CN^{-3}`$, and at most $`2N`$ cells give $`CN^{-2}`$. For $`h_\gamma`$ recall $`|\gamma(t)|\le CLN^{-1/2}t^{1/2}`$.

- $`k\lt 0`$. $`h_\gamma=-\gamma(t)/(t-\tau)`$, and the sum is at most $`C|\gamma(t)|\sum_{m\ge0}(t+m)^{-3}\le C|\gamma(t)|t^{-2}\le CLN^{-1/2}t^{-3/2}`$.
- $`k=0`$, $`j\ge1`$. Then $`t-\tau\ge t/3`$ on the cell. The part $`-\gamma(t)/(t-\tau)`$ gives at most $`C|\gamma(t)|t^{-3}`$. The part $`\gamma(\tau)/(t-\tau)`$ gives at most $`\frac3t(|\gamma(\frac12)|+\int_0^1|\gamma|)\le CLN^{-1/2}t^{-1}`$.
- $`k=0`$, $`j=0`$. Then $`t=\frac12`$ and $`|h_\gamma(\frac12)|=|\gamma'(\frac12)|\le CLN^{-1/2}`$. For $`\tau\in[\frac14,1]`$, $`|h_\gamma|\le\sup_{[1/4,1]}|\gamma'|\le CLN^{-1/2}`$. For $`\tau\lt \frac14`$, $`|h_\gamma|\le4(|\gamma(\tau)|+|\gamma(\frac12)|)`$, whose integral is at most $`CLN^{-1/2}`$.
- $`k\ge1`$, $`k+1\le t/2`$. Then $`t-\tau\ge t/2`$ and

```math
\Big|\Big(\frac{\gamma(\tau)}{t-\tau}\Big)''\Big|\le CLN^{-1/2}\Big(\frac{\tau^{-3/2}}t+\frac{\tau^{-1/2}}{t^2}+\frac{\tau^{1/2}}{t^3}\Big),
```

which sums to at most $`CLN^{-1/2}(t^{-1}+t^{-3/2})`$. The part with $`\gamma(t)`$ gives at most $`C|\gamma(t)|t^{-2}`$.
- $`k\ge1`$ and $`I_k`$ meets $`(t/2,3t/2)`$. There are at most $`t+3\le7t`$ such cells. On them $`\tau\ge\max(1,\frac t2-1)\ge\frac t4`$. The segment from $`\tau`$ to $`t`$ lies in $`[\max(\frac12,\frac t4),\frac{3N}4]`$, so $`|h_\gamma''|\le\sup|\gamma'''|\le CLN^{-1/2}t^{-5/2}`$. The sum is at most $`CLN^{-1/2}t^{-3/2}`$.
- $`k\ge1`$, $`k\ge3t/2`$. Then $`\tau-t\ge\tau/3`$. The part $`\gamma(\tau)/(t-\tau)`$ has second derivative at most $`CLN^{-1/2}\tau^{-5/2}`$ and sums to at most $`CLN^{-1/2}t^{-3/2}`$. The part with $`\gamma(t)`$ gives at most $`C|\gamma(t)|t^{-2}`$.

*Other cells.* They have distance at least $`N/8`$ from $`t`$, because $`N\ge16`$, and they lie in $`\{\tau\gt 5N/8\}`$ or $`\{\tau\le-n\}`$.

- The part $`-\hat G(t)/(t-\tau)`$. We have $`|\hat G(t)|\le CL`$, so the sum is at most $`CL\sum_{m\ge N/8}m^{-3}\le CLN^{-2}`$.
- $`\tau\le-n`$. $`\hat G(\tau)=\sqrt NS(N-\tau)`$ and $`\big|\big(\frac{\hat G(\tau)}{t-\tau}\big)''\big|\le C\sqrt N|\tau|^{-7/2}`$. The sum is at most $`CN^{-2}`$.
- $`\tau\gt 5N/8`$. By oddness $`\hat G(\tau)=-\sqrt NS(\tau)-\gamma(N-\tau)\mathbf 1_{\tau\lt N}`$. The first part gives at most $`C\sqrt N\sum_{k\ge5N/8}k^{-7/2}\le CN^{-2}`$. For the second put $`\tau'=N-\tau\in(0,3N/8)`$. The cell $`0\lt \tau'\lt 1`$ gives at most $`CN^{-1}\cdot LN^{-1/2}`$. The others have second derivative at most $`CLN^{-1/2}(\tau'^{-3/2}N^{-1}+\tau'^{-1/2}N^{-2}+\tau'^{1/2}N^{-3})`$ and sum to at most $`CLN^{-3/2}`$.

This proves (5.2). Now combine Lemma 4.1, (5.1), (5.2) and Lemma 4.2. With the last claim of Lemma 5.1 and $`\sqrt N|S_1'(N-t)|\le CLN^{-2}`$ for $`t\le N/2`$,

```math
|(H\tilde u)_j-1|\le CLN^{-1/2}t_j^{-1}+CLN^{-3/2}+CL^3N^{-2}.
```

Sum over $`j\lt n`$. The first term gives $`CL^2N^{-1/2}`$, the second $`CLN^{-1/2}`$, the third $`CL^3N^{-1}\le CL^2N^{-1/2}`$. $`\square`$

**Corollary 5.3.** For $`1\le p\le n`$, $`|\mathcal L_p(u)-\mathcal L_p(\tilde u)|\le C\sqrt p\,L^3/N`$.

*Proof.* $`u-\tilde u`$ is odd and $`H(u-\tilde u)=\mathbf 1-H\tilde u`$. Propositions 2.1 and 5.2 give the bound $`C\sqrt{p\log(2p)/N}\,\sqrt L\,L^2N^{-1/2}`$, and $`\log(2p)\le L`$. $`\square`$

## 6. The ramp sum of the trial vector

**Finite parts.** Let $`\varphi`$ be continuous on $`(0,a]`$, and suppose it has an antiderivative $`\Psi`$ of the form (finite combination of $`x^{m+1/2}\log^ix`$ with integers $`m`$ and $`i\ge0`$) $`+\,o(1)`$ as $`x\to0`$. The half-integer powers leave no room for a constant term, so $`\Psi`$ is unique. Put $`\mathrm{fp}\int_0^a\varphi=\Psi(a)`$. This is linear, equals the ordinary integral when $`\varphi`$ is integrable, and obeys $`\mathrm{fp}\int_0^{Na}\varphi(\tau/N)d\tau=N\,\mathrm{fp}\int_0^a\varphi`$, because rescaling creates no constant term. If $`fg`$ has such an expansion, then $`\mathrm{fp}\int_0^af'g=f(a)g(a)-\mathrm{fp}\int_0^afg'`$.

**Lemma 6.1.** For $`1\le p\le n`$, with $`\delta=p/N`$,

```math
\mathcal L_p(\tilde u)=\frac{2}{\sqrt{Np}}\,\mathrm{fp}\!\int_0^p(p-\tau)U(\tau)d\tau+\frac{\mathrm{tri}(p)}{\sqrt p}+O\Big(\frac{\log^2(2p)}p+\frac{\sqrt p\,L^2}N\Big).
```

*Proof.* For $`j\lt n`$, (4.1) reads $`\tilde u_j=\sqrt NW_j+\gamma(t_j)+\sqrt N\big[S(t_{N-1-j})-W^s_{N-1-j}\big]`$.

(a) By Lemma 3.4(1) the last bracket is $`O(N^{-5/2}L^2)`$. Since $`\sum_j(p-t_j)_+\le p^2`$, it contributes $`O(p^{3/2}N^{-5/2}L^2)`$, which is $`O(\sqrt pL^2/N)`$.

(b) The term $`\gamma`$. Let $`h(\tau)=(p-\tau)_+\gamma(\tau)`$. On the cell $`[0,1]`$ the midpoint value and the integral are $`O(pLN^{-1/2})`$. On cells $`[k,k+1]`$ with $`k\ge1`$, $`k+1\le p`$ we have $`|h''|\le CLN^{-1/2}(p\tau^{-3/2}+\tau^{-1/2})`$, with sum $`O(pLN^{-1/2})`$. On a cell $`[k,k+1]`$ with $`k\ge1`$ that contains $`p`$ in its interior, value and integral are $`O(LN^{-1/2}p^{1/2})`$. So $`\sum_j(p-t_j)_+\gamma(t_j)=\int_0^p(p-\tau)\gamma(\tau)d\tau+O(pLN^{-1/2})`$. After the factor $`2/\sqrt{Np}`$ the error is $`O(\sqrt pL/N)`$.

(c) The term $`\sqrt NW_j`$ contributes $`\frac2{\sqrt p}Q(p)`$ with $`Q(p)=\sum_{j\ge0}(p-t_j)_+W_j`$. Write $`p=M+f`$, $`M=\lfloor p\rfloor\ge1`$. If $`f\le\frac12`$ then $`Q(p)=Q_M+fY_M`$. If $`f\gt \frac12`$ then $`Q(p)=Q_{M+1}-(1-f)Y_{M+1}`$. Since $`P''=S=O(M^{-1/2})`$ on $`[M,M+1]`$, Lemma 3.4 gives $`Q(p)=P(p)+q+O(M^{-1/2}\log^2(2M))`$ with $`q=-\frac f4(-1)^M`$ in the first case and $`q=\frac{1-f}4(-1)^{M+1}`$ in the second. In both cases $`q=\frac12\mathrm{tri}(p)`$. So the contribution is $`\frac2{\sqrt p}P(p)+\frac{\mathrm{tri}(p)}{\sqrt p}+O(\log^2(2p)/p)`$.

(d) $`\frac d{d\tau}[(p-\tau)P'(\tau)+P(\tau)]=(p-\tau)S(\tau)`$, and the bracket has no constant term at $`0`$. So $`P(p)=\mathrm{fp}\int_0^p(p-\tau)S(\tau)d\tau`$. With $`\gamma+\sqrt NS=U`$ the sum of (b) and (c) is the claim. $`\square`$

**Lemma 6.2.** $`\displaystyle\frac2{\sqrt{Np}}\,\mathrm{fp}\!\int_0^p(p-\tau)U(\tau)d\tau=p\,C(\delta)+A(\delta)\log p+B(\delta).`$

*Proof.* Substituting $`\tau=Nx`$, the left side is $`\frac{2N}{\sqrt\delta}\int_0^\delta(\delta-x)u_0dx+\frac2{\sqrt\delta}\mathrm{fp}\int_0^\delta(\delta-x)u_1dx`$. We use $`r'=\frac{1/2-x}r`$, $`\big(\frac1r\big)'=\frac{x-1/2}{r^3}`$, $`\big(\frac{x-1/2}r\big)'=\frac1{4r^3}`$ and $`\int_0^\delta\frac{dx}r=2\arcsin\sqrt\delta`$. All boundary terms at $`0`$ below have half-integer expansions, so they contribute nothing.

*Leading term.* $`u_0=r'/\pi`$, so the first term is $`\frac{2N}{\pi\sqrt\delta}\int_0^\delta r\,dx`$. Substituting $`x=\delta t`$ in $`C(\delta)`$ gives $`C(\delta)=\frac2\pi\delta^{-3/2}\int_0^\delta r\,dx`$, so the first term is $`pC(\delta)`$.

*The term with $`c`$.* $`-\frac c\pi\mathrm{fp}\int_0^\delta(\delta-x)\big(\frac1r\big)'dx=-\frac c\pi\int_0^\delta\frac{dx}r=-\frac{2c}\pi\arcsin\sqrt\delta`$. Times $`\frac2{\sqrt\delta}`$ this is $`\frac{2(\Lambda+\log N)}{\pi^3\sqrt\delta}\arcsin\sqrt\delta=A(\delta)(\Lambda+\log N)`$.

*The logarithmic term.* Let $`\ell(x)=\log\frac{1-x}x`$, so $`\ell'=-1/r^2`$. Then

```math
\mathrm{fp}\!\int_0^\delta\frac{(\delta-x)\ell}{4r^3}dx=\mathrm{fp}\!\int_0^\delta(\delta-x)\ell\Big(\frac{x-1/2}r\Big)'dx=\int_0^\delta\frac{x-1/2}r\ell\,dx+\mathrm{fp}\!\int_0^\delta(\delta-x)\frac{x-1/2}{r^3}dx .
```

The last term is $`\int_0^\delta\frac{dx}r=2\arcsin\sqrt\delta`$. The first is $`-\int_0^\delta r'\ell\,dx=-r(\delta)\ell(\delta)-\int_0^\delta\frac{dx}r`$. The sum is $`-\sqrt{\delta(1-\delta)}\,\log\frac{1-\delta}\delta`$. The factor is $`\frac1{\pi^3}\cdot\frac2{\sqrt\delta}`$, which gives $`-\frac2{\pi^3}\sqrt{1-\delta}\log\frac{1-\delta}\delta`$.

Finally $`\log N=\log p-\log\delta`$. $`\square`$

## 7. Proof of the Theorem

By (1.1), $`pS_N(\delta)=\mathcal L_p(u)`$. Corollary 5.3 replaces $`u`$ by $`\tilde u`$ at the cost $`C\sqrt pL^3/N`$. Lemmas 6.1 and 6.2 evaluate $`\mathcal L_p(\tilde u)`$. $`\square`$

*Proof of Corollary 2.* Multiply the Theorem by $`\sqrt p`$. The right side becomes $`C_0(\log^2(2p)/\sqrt p+pL^3/N)`$, which tends to zero. $`\square`$

## 8. Remarks

1. *Edge displacement.* Moving both ends of the continuum interval outward by $`\epsilon/N`$ and continuing the ramps linearly changes $`pC(\delta)`$ by $`\pi^2A(\delta)\epsilon`$ to first order. For thin layers ($`\delta\to0`$) the theorem says $`\epsilon=(\log p+\Lambda)/\pi^2`$. So the discrete ring acts as if each edge were longer by about $`0.101\log p+0.332`$ cells. For $`\delta`$ not small the last term of $`B`$ shows that no single displacement of the form $`(\log p+\mathrm{const})/\pi^2`$ works for all $`\delta`$.
2. *What stays open.* For fixed $`\delta`$ the second error term of the Theorem is $`O(p^{-1/2}\log^3p)`$, so the oscillation term $`\mathrm{tri}(p)/\sqrt p`$ is only proved to be the leading remainder when $`p\log^3N/N\to0`$. The numerics suggest a remainder $`\mathrm{tri}(p)/\sqrt p+O(\log^2(2p)/p)`$ for all $`\delta\le1/2`$. This is not proved here and is not part of the question. The constant $`C_0`$ is not computed.
3. *What is new.* The reduction of section 1, the polynomial representation, the bound for $`T`$, the law $`|S_N-C|\le C\sqrt{\log(2p)/p}`$ and the relation $`p(S_N-C)=A(1/2)\log p+O(1)`$ at $`\delta=1/2`$ are due to Zhang and Cui. New here are the stability bound in the $`\ell^1`$ norm of the residual, the explicit half-line solution with its constant, the trial vector, the uniform limit with $`A(\delta)`$ for every $`\delta`$, the function $`B`$, and the oscillation term.
