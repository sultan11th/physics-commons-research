# The extrapolation length for quantum exit with rare position tracking

## 1. Statement

Sites $`0,\dots,N`$, path adjacency $`A`$, step $`U=e^{iA}`$. After each step the walker is projected onto site $`0`$, site $`N`$ or the complement. The first two outcomes stop the walk. On survival a full position measurement is made with probability $`p`$, independently. $`h_{N,p}(j)`$ is the probability of stopping at $`N`$ from $`|j\rangle`$. Put $`q=1-p`$ and

```math
F(j)=p\,(N h_{N,p}(j)-j),\qquad 0\lt j\lt N .
```

**Kinetic data.** For $`k\in(0,\pi)`$ let $`s=\sin k`$, $`c=\cos k`$, $`v=v(k)=2\sin k`$. The symbol $`\langle\cdot\rangle`$ is the average over $`k`$ uniform on $`(0,\pi)`$. Let

```math
m(\zeta)=\tfrac12\big(\zeta-\sqrt{\zeta^2-4}\big)\ (\zeta\ge2),\qquad \chi(E)=\sum_{n\ge1}\big[m(2\pi n-E)-m(2\pi n+E)\big],
```

```math
|g(k)|^2=(\tfrac12+\sin k)^2+(\chi(2\cos k)-\cos k)^2,\qquad A(k)=\frac{2\sin k}{|g(k)|^2},\qquad R(k)=1-A(k).
```

(The letter $`A`$ with an argument $`k`$ is the absorption law, without an argument it is the adjacency matrix.)

```math
H(k)=\sqrt{1+\sin k}\ \exp\Big(\frac1\pi\int_0^k\log\cot\frac t2\,dt\Big),\qquad \omega(k)=v(k)H(k)^2R(k).
```

All these functions are symmetric under $`k\to\pi-k`$, so they are functions of $`v\in(0,2]`$. We write $`H(v)`$, $`R(v)`$ as well.

**Theorem.** (a) There is one constant $`\ell\in(0,\infty)`$ such that for every $`0\lt \eta\lt 1/2`$

```math
\lim_{p\downarrow0,\ N\to\infty,\ Np\to\infty}\ \max_{\eta N\le j\le(1-\eta)N}\big|p(Nh_{N,p}(j)-j)-\ell(1-2j/N)\big|=0 .
```

(b) The constant is

```math
\ell=1+\frac2\pi+\frac12\langle\omega\varphi\rangle=1+\frac2\pi+\frac12\sum_{n\ge0}\langle\omega\,\mathcal T^n1\rangle,\qquad \varphi=1+\mathcal T\varphi,\quad (\mathcal Tf)(v)=\frac12\Big\langle\frac{\omega(k')f(k')}{v+v(k')}\Big\rangle_{k'} .
```

All terms are nonnegative. If the series for $`\ell`$ is cut after the term with index $`n`$, the error in $`\ell`$, which is $`\frac12\sum_{j\gt n}\langle\omega\,\mathcal T^j1\rangle`$, is at most $`18\,e^{2G/\pi}(8/9)^{n+1}`$, where $`G`$ is Catalan's constant.
(c) $`1+2/\pi`$ is the value of the same kinetic length for a perfectly absorbing wall ($`A(k)\equiv1`$). It is strictly smaller than $`\ell`$.
(d) $`2.32481022\lt \ell\lt 2.32481023`$.

The limit in (a) is a joint limit. It is taken along arbitrary sequences $`(p_i,N_i)`$ with $`p_i\to0`$ and $`N_ip_i\to\infty`$. No order of limits is assumed. Parts (a), (b), (c) are proved here in full. Part (d) is proved by the reduction in Section 9 and the interval computation in `verify.py`.

**Conventions.** $`C`$ and $`c_0`$ denote positive absolute constants that may change from line to line. A statement "as $`p\to0`$" means along an arbitrary sequence. Sections 2 to 6 assume $`p\le\frac12`$, which is no restriction for the limit.

## 2. One coherent interval, locality

For an interval $`J\subset\mathbb Z`$ of the form $`[0,N]`$, $`[0,\infty)`$ or $`\mathbb Z`$ let $`A_J`$ be its adjacency matrix (extended by zero to $`\ell^2(\mathbb Z)`$), $`U_J=e^{iA_J}`$, $`Q_J`$ the projection onto the interior sites (all sites except the finite endpoints) and $`S_J=Q_JU_JQ_J`$. For an interior site $`x`$ let $`\psi_n=S_J^ne_x`$ and

```math
P_J(x,y)=p\sum_{n\ge1}q^{n-1}|\langle y|S_J^n|x\rangle|^2,\qquad a_{J,e}(x)=\sum_{n\ge0}q^n|\langle e|U_J\psi_n\rangle|^2
```

for an endpoint $`e`$. These are the law of the position at the next full measurement and the probabilities of absorption at $`e`$ before it. We write $`P_N,a_L,a_R`$ for the chain, $`P_+,a_+`$ for the half line and $`P_{\mathbb Z}`$ for the line. Since $`\|\psi_n\|^2-\|\psi_{n+1}\|^2=\|(1-Q_J)U_J\psi_n\|^2`$, summation by parts gives

```math
\sum_yP_J(x,y)+\sum_ea_{J,e}(x)=1. \tag{2.1}
```

$`S_J`$ is a complex symmetric matrix, hence $`P_J(x,y)=P_J(y,x)`$. On the chain $`h=P_Nh+a_R`$. With the drift

```math
d_N(x)=\sum_y(y-x)P_N(x,y)+(N-x)a_R(x)-x\,a_L(x)
```

and (2.1) this is

```math
(1-P_N)F=p\,d_N. \tag{2.2}
```

Reflection $`x\to N-x`$ gives $`h(N-x)=1-h(x)`$ provided absorption is certain. It is certain on a finite chain because $`a_L(x)\gt 0`$ for all $`x`$ (Lemma 5.3 gives this for the half line, and the short argument for the chain is at the end of this section). So $`F`$ and $`d_N`$ are odd under this reflection. The spectral radius of the nonnegative symmetric matrix $`P_N`$ is below 1, since all row sums are below 1.

**Lemma 2.1 (light cone).** Let $`w:\mathbb Z\to\mathbb R`$ be bounded with $`|w(y)-w(y+1)|\le\tau`$. Then $`\|e^{w}S_J^n\phi\|\le e^{2n\sinh\tau}\|e^{w}\phi\|`$, and $`\|e^we^{i\sigma A_J}\phi\|\le e^{2\sigma\sinh\tau}\|e^w\phi\|`$ for $`\sigma\ge0`$.
*Proof.* $`B=e^wA_Je^{-w}`$ has entries $`e^{\pm\delta_y}`$ between $`y`$ and $`y+1`$ with $`|\delta_y|\le\tau`$. The Hermitian part $`(iB+(iB)^*)/2`$ has entries of modulus $`\sinh|\delta_y|\le\sinh\tau`$ on two diagonals, so its norm is at most $`2\sinh\tau`$. Hence $`\|e^{\sigma iB}\|\le e^{2\sigma\sinh\tau}`$. $`Q_J`$ commutes with $`e^w`$. $`\square`$

Unbounded weights such as $`e^{\tau(y-x)}`$ follow by truncating $`w`$ at level $`M`$ and letting $`M\to\infty`$ (monotone convergence), when the right side is finite.

**Lemma 2.2 (exponential moments).** For $`0\lt p\le1`$ and all $`J`$: $`\sum_ye^{p|y-x|/4}P_J(x,y)\le C`$.
*Proof.* Use Lemma 2.1 with $`w=\pm\tau(y-x)`$, $`\tau=p/8`$. Since $`\sinh(t)/t`$ increases, $`4\sinh(p/8)\le0.51p`$. The sum is at most $`2p\sum_{n\ge1}q^{n-1}e^{0.51pn}`$. With $`q\le e^{-p}`$ this is at most $`2pe^{0.51p}/(1-e^{-0.49p})\le C`$. $`\square`$

**Lemma 2.3 (comparison).** For $`x`$ interior to the chain

```math
\sum_y|P_N-P_+|(x,y)+|a_L-a_+|(x)+a_R(x)\le Ce^{-p(N-x)/5},
```

```math
\sum_y|P_+-P_{\mathbb Z}|(x,y)+a_+(x)\le Ce^{-px/5},
```

and $`\sum_y|P_N-P_{\mathbb Z}|(x,y)\le C(e^{-px/5}+e^{-p(N-x)/5})`$.
*Proof.* Let $`J=[0,N]`$, $`J'=[0,\infty)`$, $`\Pi`$ the projection on $`\{y\ge N\}`$, $`D=N-x`$. For $`\phi`$ supported on the interior of $`J'`$

```math
S_{J'}\phi-S_J\phi=(Q_{J'}-Q_J)U_{J'}\phi+Q_J(U_{J'}-U_J)\phi+Q_JU_J(1-Q_J)\phi .
```

Here $`Q_{J'}-Q_J=\Pi`$ and $`(1-Q_J)\phi=\Pi\phi`$. Also $`U_{J'}-U_J=i\int_0^1e^{i(1-\sigma)A_J}(A_{J'}-A_J)e^{i\sigma A_{J'}}d\sigma`$ and $`A_{J'}-A_J=\Pi(A_{J'}-A_J)\Pi`$ has norm at most 2. By Lemma 2.1 with the weight $`\tau(y-N)`$, $`\|\Pi e^{i\sigma A_{J'}}\phi\|\le e^{2\sinh\tau}\|e^{\tau(y-N)}\phi\|`$. So $`\|(S_{J'}-S_J)\phi\|\le4e^{2\sinh\tau}\|e^{\tau(y-N)}\phi\|`$. Take $`\phi=S_{J'}^ke_x`$ and use $`S_{J'}^n-S_J^n=\sum_{k\lt n}S_J^{n-1-k}(S_{J'}-S_J)S_{J'}^k`$. This gives $`\|(S_{J'}^n-S_J^n)e_x\|\le4n\,e^{-\tau D+2n\sinh\tau}`$. For $`\tau=1`$ and $`n\le D/5`$ the bound is at most $`De^{-D/2}\le Ce^{-D/4}`$, since $`2\sinh(1)/5\lt 0.471`$. For $`n\gt D/5`$ use the bound 2. Since $`\sum_y\big||a_y|^2-|b_y|^2\big|\le\|a-b\|(\|a\|+\|b\|)`$, the terms with $`n\le D/5`$ contribute at most $`Ce^{-D/4}`$ to the first sum. The terms with $`n\gt D/5`$ contribute at most $`2q^{\lfloor D/5\rfloor}\le2q^{-1}q^{D/5}\le4e^{-pD/5}`$. For $`a_R`$ the amplitude $`\langle N|U_J\psi_n\rangle`$ is at most $`e^{-D+2(n+1)\sinh1}`$ by Lemma 2.1. The terms with $`n+1\le D/5`$ contribute at most $`De^{-D}`$, since $`-2D+4\sinh(1)D/5\lt -D`$. The others have $`q^n\le q^{-1}q^{D/5}\le2e^{-pD/5}`$, and $`\sum_n\|(1-Q_J)U_J\psi_n\|^2\le1`$ by telescoping. The bound for $`a_L-a_+`$ follows from (2.1). The comparison of $`[0,\infty)`$ with $`\mathbb Z`$ is the same argument with $`\Pi`$ the projection on $`\{y\le0\}`$ and decreasing weights. The last bound is the sum of the two. $`\square`$

**Lemma 2.4 (drift).** $`|p\,d_N(x)|\le C(e^{-px/10}+e^{-p(N-x)/10})`$. With $`d_+(x)=\sum_y(y-x)P_+(x,y)-x\,a_+(x)`$ one has $`|p\,d_+(x)|\le Ce^{-px/10}`$, and $`\sup_{x\le N/2}|p\,d_N(x)-p\,d_+(x)|\to0`$ as $`Np\to\infty`$.
*Proof.* $`\sum_y(y-x)P_{\mathbb Z}(x,y)=0`$ by symmetry. By Cauchy–Schwarz and Lemma 2.2

```math
\sum_yp|y-x||P_N-P_{\mathbb Z}|\le\Big(\sum_y|P_N-P_{\mathbb Z}|\Big)^{1/2}\Big(\sum_yp^2(y-x)^2(P_N+P_{\mathbb Z})\Big)^{1/2},
```

and Lemma 2.3 bounds this by $`C(e^{-px/10}+e^{-p(N-x)/10})`$. By Lemma 2.3 $`a_R(x)\le Ce^{-p(N-x)/5}`$, and $`a_L(x)\le Ce^{-px/5}`$ by reflection. So $`p(N-x)a_R(x)\le Ce^{-p(N-x)/10}`$ and $`px\,a_L(x)\le Ce^{-px/10}`$. The half-line statement is the same. For the difference, the first sum of Lemma 2.3 gives $`C e^{-p(N-x)/10}+p(N-x)a_R(x)+px|a_L-a_+|(x)\le C(1+Np)e^{-Np/20}`$ for $`x\le N/2`$. $`\square`$

**Variance on the line.** For $`V=i[X,A_{\mathbb Z}]`$ one has $`[V,A_{\mathbb Z}]=0`$ and $`\langle x|V^2|x\rangle=2`$, $`\langle x|V|x\rangle=0`$. So $`e^{-inA_{\mathbb Z}}Xe^{inA_{\mathbb Z}}=X+nV`$, and from a site the variance after $`n`$ steps is $`2n^2`$. If $`Y`$ has the law $`P_{\mathbb Z}(0,\cdot)`$, then

```math
\mathbb EY^2=2p\sum_{n\ge1}n^2q^{n-1}=\frac{2(2-p)}{p^2}. \tag{2.3}
```

**Absorption is certain on the finite chain.** The amplitude $`\langle0|e^{iA}|x\rangle`$ on the chain is $`\sum_{n\ge x}i^nW_n/n!`$, where $`W_n`$ is the number of paths of length $`n`$ from $`x`$ to $`0`$. $`W_n=0`$ unless $`n=x+2k`$, $`W_x=1`$, and $`W_{x+2k}\le\binom{x+2k}{k}`$. So the sum of the later terms has modulus at most $`\frac1{x!}\sum_{k\ge1}\frac{x!}{k!(x+k)!}\le\frac{e^{1/(x+1)}-1}{x!}\lt \frac1{x!}`$, and the amplitude is not zero. (This argument is taken from the uniform-estimate note cited in the README.)

## 3. The resolvent on the half line

Let $`z=\sqrt q\,e^{i\theta}`$, $`\theta\in[-\pi,\pi)`$, and $`E=E_0-i\varepsilon`$ with $`E_0=-\theta`$, $`\varepsilon=\frac12\log(1/q)`$. Then $`ze^{iE}=1`$ and $`\varepsilon\ge p/2`$, $`\varepsilon=p/2+O(p^2)`$. Let $`w`$ be the root of $`w+1/w=E`$ with $`|w|\lt 1`$. Write $`A_+`$ for $`A_{[0,\infty)}`$ and $`M=(1-ze^{iA_+})^{-1}`$, $`g=\langle0|M|0\rangle`$. Let $`p\le1/2`$.

**Lemma 3.1.** For sites $`x,y\ge0`$

```math
M(y,x)=\frac{-i\,(w^{|x-y|}-w^{x+y+2})}{w^{-1}-w}+r(y,x),\qquad |r(y,x)|\le C(4/5)^{|x-y|},
```

uniformly in $`\theta`$ and $`p`$. On the line the same holds with the first term $`-iw^{|x-y|}/(w^{-1}-w)`$.
*Proof.* Let $`\rho(u)=(1-e^{iu})^{-1}-i/u=\frac12+\frac i2\big(\cot\frac u2-\frac2u\big)`$. It is analytic for $`|\mathrm{Re}\,u|\lt 2\pi`$ (removable at 0). For $`|a|\le5/2`$, $`|\mathrm{Re}(a-E)|\le5/2+\pi\lt 2\pi`$, so $`a\mapsto\rho(a-E)`$ is analytic and bounded by an absolute constant on this disc. Its Taylor coefficients are at most $`C(2/5)^n`$. Since $`1-ze^{ia}=1-e^{i(a-E)}`$,

```math
M=i(A_+-E)^{-1}+\rho(A_+-E).
```

$`\langle y|A_+^n|x\rangle`$ vanishes for $`n\lt |x-y|`$ and is at most $`2^n`$. This gives the bound on $`r(y,x)=\langle y|\rho(A_+-E)|x\rangle`$. The function $`u_y=(w^{|x-y|}-w^{x+y+2})/(w^{-1}-w)`$ is square summable, vanishes at $`y=-1`$ and satisfies $`Eu_y-u_{y-1}-u_{y+1}=\delta_{xy}`$. So it is $`(E-A_+)^{-1}(y,x)`$. $`\square`$

In particular $`M(0,x)=M(x,0)=-iw^{x+1}+r(0,x)`$ and $`g=-iw+r(0,0)`$.

**Lemma 3.2.** $`\frac12\le|g|\le C`$.
*Proof.* Let $`f=Me_0`$ and $`T=ze^{iA_+}`$, so $`f-Tf=e_0`$ and $`\|Tf\|\le\|f\|`$. Then $`2\mathrm{Re}\langle e_0,f\rangle=2\mathrm{Re}\langle f-Tf,f\rangle=\|f\|^2-\|Tf\|^2+\|f-Tf\|^2\ge\|e_0\|^2=1`$. So $`\mathrm{Re}\,g\ge\frac12`$. The upper bound is Lemma 3.1. $`\square`$

**Lemma 3.3 (Parseval formulas).** For interior $`x,y\ge1`$ of the half line let $`G=(1-zS_+)^{-1}`$ on $`\ell^2(\{1,2,\dots\})`$. Then

```math
G(y,x)=M(y,x)-\frac{M(y,0)M(0,x)}g,
```

```math
P_+(x,y)=\frac pq\Big[\frac1{2\pi}\int_{-\pi}^{\pi}|G(y,x)|^2d\theta-\delta_{xy}\Big],\qquad a_+(x)=\frac1q\,\frac1{2\pi}\int_{-\pi}^\pi\frac{|M(0,x)|^2}{|g|^2}d\theta .
```

*Proof.* Put $`f=\sum_{n\ge0}z^nS_+^ne_x`$ and $`\beta=\langle0|zU_+f\rangle`$. Then $`f=e_x+zQU_+f=e_x+zU_+f-\beta e_0`$, so $`f=M(e_x-\beta e_0)`$. The component of $`f`$ at site 0 vanishes, so $`\beta=M(0,x)/g`$. This gives the first formula. The coefficients of $`z^n`$ in $`G(y,x)`$ are $`\langle y|S_+^n|x\rangle`$ and those of $`z^{n+1}`$ in $`\beta`$ are $`\langle0|U_+S_+^n|x\rangle`$. Parseval on $`|z|^2=q`$ gives the other two. $`\square`$

**Lemma 3.4 (limits in $`w`$).** (i) If $`|E_0|\lt 2`$, write $`E_0=2\cos k`$ with $`k\in(0,\pi)`$. As $`p\to0`$, $`\log w=ik-\frac{\varepsilon}{2\sin k}+O_k(\varepsilon^2)`$. If $`|E_0|\gt 2`$ then $`\limsup|w|\lt 1`$.
(ii) For every $`\delta\gt 0`$ there is $`C(\delta)`$ with $`|w|^{D}/|w^{-1}-w|\le C(\delta)`$ for all $`\theta`$, all $`p\le1/2`$ and all $`D\ge\delta/p`$.
*Proof.* (i) At $`\varepsilon=0^+`$ the root is $`e^{ik}`$: with $`w=\rho e^{i\phi}`$, $`\mathrm{Im}(w+1/w)=(\rho-1/\rho)\sin\phi\lt 0`$ forces $`\sin\phi\gt 0`$. From $`dw/dE=w/(w-w^{-1})`$ we get $`d\log w/dE=1/(2i\sin k)`$ at $`w=e^{ik}`$, and $`-i\varepsilon/(2i\sin k)=-\varepsilon/(2\sin k)`$. The second order term is $`O_k(\varepsilon^2)`$ by analyticity. For $`|E_0|\gt 2`$ the limit root is real with modulus below 1.
(ii) Let $`w=\rho e^{i\phi}`$ and $`t=1/\rho-\rho\gt 0`$. Then $`\varepsilon=t\sin\phi`$ and $`|w^{-1}-w|^2=t^2\cos^2\phi+(1/\rho+\rho)^2\sin^2\phi=t^2+4\sin^2\phi`$. If $`t\gt 1`$ the quotient is below 1. If $`t\le1`$ then $`|w^{-1}-w|\ge2\varepsilon/t\ge p/t`$, and $`\log(1/\rho)=\mathrm{arsinh}(t/2)\ge0.48t`$. So the quotient is at most $`(t/p)e^{-0.48\,\delta t/p}\le C/\delta`$. $`\square`$

**Lemma 3.5 (the value of $`g`$).** For $`|E_0|\lt 2`$, $`E_0=2\cos k`$, $`g\to g(k)`$ with $`g(k)=\frac12+\sin k+i(\chi(2\cos k)-\cos k)`$ as $`p\to0`$.
*Proof.* $`-iw\to-ie^{ik}=\sin k-i\cos k`$. The spectral measure of $`A_+`$ at site 0 is the semicircle law $`\rho_{sc}(a)da`$ on $`[-2,2]`$, with $`\int\rho_{sc}(a)(\zeta-a)^{-1}da=m(\zeta)`$ for real $`\zeta\gt 2`$ and $`m`$ odd. So $`r(0,0)\to\int\rho_{sc}(a)\rho(a-E_0)da=\frac12+\frac i2\int\rho_{sc}(a)\big[\cot\frac u2-\frac2u\big]da`$ with $`u=a-E_0`$. The partial fraction expansion $`\cot\frac u2-\frac2u=\sum_{n\ge1}\big[\frac2{u-2\pi n}+\frac2{u+2\pi n}\big]`$ converges uniformly for $`|u|\le4`$ (the $`n`$th bracket is $`4u/(u^2-4\pi^2n^2)`$). Integration term by term gives $`\frac12\int\rho_{sc}[\dots]=\sum_n[m(2\pi n-E_0)-m(2\pi n+E_0)]=\chi(E_0)`$. $`\square`$

## 4. The reflection law

**Lemma 4.1.** $`\big|1-\frac{2\sin k}{g(k)}\big|^2=1-A(k)=R(k)`$, and $`0\le R\le1`$. Moreover $`|g(k)|^2\le\frac94`$, so $`A(k)\ge\frac49v(k)`$.
*Proof.* With $`\mathrm{Re}\,g=\frac12+s`$, $`|1-2s/g|^2=1-\frac{4s(\frac12+s)-4s^2}{|g|^2}=1-\frac{2s}{|g|^2}`$. This gives $`R\ge0`$, and $`A\ge0`$ is clear.

For the bound on $`|g|`$ let $`c=\cos k\ge0`$ (the other case is symmetric, as $`\chi`$ is odd). $`m`$ is decreasing on $`[2,\infty)`$, so $`\chi(2c)\ge0`$. From $`\zeta=m+1/m`$, $`-m'(\zeta)=\frac{m^2}{1-m^2}`$, and $`m\le2/\zeta`$ gives $`-m'(\zeta)\le\frac4{\zeta^2-4}`$. For $`\zeta\ge2\pi n-2`$ this is at most $`\frac1{\pi n(\pi n-2)}`$. For $`n=1`$ it is below $`0.279`$. For $`n\ge2`$, $`\pi n-2\ge(\pi-1)n`$, so the sum over $`n\ge2`$ is at most $`\frac{\pi^2/6-1}{\pi(\pi-1)}\lt 0.096`$. So $`\chi(2c)\le4c\cdot0.375=1.5c`$. Hence $`(\chi-c)^2\le c^2`$ and $`|g|^2\le\frac14+s+s^2+c^2=\frac54+s\le\frac94`$. $`\square`$

## 5. The kinetic limit of one interval

For $`\xi,\eta\gt 0`$ define

```math
K(\xi,\eta)=\frac12\Big\langle\frac1v\big(e^{-|\xi-\eta|/v}+R\,e^{-(\xi+\eta)/v}\big)\Big\rangle,\quad a(\xi)=\frac12\langle Ae^{-\xi/v}\rangle,\quad D(\xi)=\frac12\langle(2-A)v\,e^{-\xi/v}\rangle,
```

and $`\kappa(\xi)=\frac12\langle\frac1ve^{-|\xi|/v}\rangle`$ for $`\xi\in\mathbb R`$. $`K`$ is the one-flight law of a particle with speed $`v(k)`$, random direction and exponential flight time of mean 1, reflected at 0 with probability $`R(k)`$ and absorbed otherwise. Direct integration gives $`\int_0^\infty K(\xi,\eta)d\eta=1-a(\xi)`$ and $`\int\kappa=1`$, $`\int\eta^2\kappa(\eta)d\eta=2\langle v^2\rangle=4`$.

**Lemma 5.1.** Let $`p\to0`$ and let $`x`$ be integers with $`x\to\infty`$, $`px\to\xi\in[0,\infty)`$. Then $`a_+(x)\to a(\xi)`$ and

```math
\int_0^\infty\big|p^{-1}P_+(x,\lceil\eta/p\rceil)-K(\xi,\eta)\big|d\eta\to0 .
```

On the line, $`\int_{\mathbb R}|p^{-1}P_{\mathbb Z}(0,\lceil\eta/p\rceil)-\kappa(\eta)|d\eta\to0`$.
*Proof.* *Absorption.* By Lemmas 3.1 to 3.3 the integrand for $`a_+`$ is $`|-iw^{x+1}+r(0,x)|^2/|g|^2`$, bounded by an absolute constant, and $`r(0,x)\to0`$. For $`|E_0|\gt 2`$ it tends to 0. For $`|E_0|\lt 2`$, Lemma 3.4(i) gives $`|w|^{2x+2}\to e^{-\xi/(2\sin k)}=e^{-\xi/v}`$. With $`d\theta=2\sin k\,dk`$, dominated convergence gives $`a_+(x)\to\frac1{2\pi}\int_0^\pi\frac{2\sin k}{|g(k)|^2}e^{-\xi/v}dk=a(\xi)`$.

*Kernel, pointwise.* Fix $`\eta\gt 0`$, $`\eta\ne\xi`$, $`y=\lceil\eta/p\rceil`$. By Lemmas 3.1 and 3.3

```math
G(y,x)=\frac{-i}{w^{-1}-w}w^{|x-y|}+w^{x+y+2}\Big(\frac{i}{w^{-1}-w}+\frac1g\Big)+\mathrm{err},
```

because $`-M(y,0)M(0,x)/g=w^{x+y+2}/g+O((4/5)^x+(4/5)^y)`$. The error tends to 0 uniformly in $`\theta`$. With $`\delta=|\xi-\eta|/2`$ we have $`|x-y|\ge\delta/p`$ and $`x+y\ge\delta/p`$ for small $`p`$. By Lemma 3.4(ii) the two main terms, call them $`\alpha`$ and $`\beta`$, are bounded uniformly in $`\theta`$ and $`p`$. For $`|E_0|\gt 2`$ both tend to 0. For $`|E_0|\lt 2`$, $`w^{-1}-w\to-2i\sin k`$, and Lemma 3.4(i) gives

```math
|\alpha|^2\to\frac{e^{-|\xi-\eta|/v}}{4\sin^2k},\qquad|\beta|^2\to\frac{e^{-(\xi+\eta)/v}}{4\sin^2k}\Big|1-\frac{2\sin k}{g(k)}\Big|^2=\frac{R(k)e^{-(\xi+\eta)/v}}{4\sin^2k}.
```

For the cross term let $`\mu=\min(x,y)`$. The phase of $`w^{|x-y|}\overline{w^{x+y+2}}`$ is $`-(2\mu+2)\arg w`$, and $`\arg w=k+O_k(p^2)`$, so $`2\mu\arg w-2\mu k\to0`$ for fixed $`k`$, as $`\mu=O(1/p)`$. So $`\alpha\bar\beta e^{2i\mu k}`$ is bounded and converges pointwise to a bounded function $`\Phi(k)`$. Hence $`\int\alpha\bar\beta\,d\theta=\int_0^\pi\Phi(k)e^{-2i\mu k}2\sin k\,dk+o(1)`$. If $`\eta\gt 0`$ and $`x\to\infty`$ then $`\mu\to\infty`$, and the integral tends to 0 by the Riemann–Lebesgue lemma. Therefore

```math
p^{-1}P_+(x,y)\to\frac1{2\pi}\int_0^\pi\frac{2\sin k}{4\sin^2k}\big(e^{-|\xi-\eta|/v}+Re^{-(\xi+\eta)/v}\big)dk=K(\xi,\eta).
```

*Kernel, in $`L^1`$.* The functions $`\eta\mapsto p^{-1}P_+(x,\lceil\eta/p\rceil)`$ are nonnegative with integral $`1-a_+(x)\to1-a(\xi)=\int K(\xi,\cdot)`$. Pointwise convergence almost everywhere together with convergence of the integrals implies $`L^1`$ convergence (Scheffé). The statement on the line has the single term $`\alpha`$ and total mass 1. $`\square`$

**Lemma 5.2.** Under the hypotheses of Lemma 5.1, $`p\,d_+(x)\to D(\xi)`$.
*Proof.* $`p\,d_+(x)=\sum_yp(y-x)P_+(x,y)-px\,a_+(x)`$. By Lemma 2.2 the first moments are uniformly integrable, so the limit is $`\int(\eta-\xi)K(\xi,\eta)d\eta-\xi a(\xi)`$. For a given $`k`$ the outgoing flight has mean displacement $`v`$. The incoming one has mean displacement $`-v`$ if there is no wall, and the wall adds $`e^{-\xi/v}[(\xi+v)+R(v-\xi)-A\xi]=(2-A)v\,e^{-\xi/v}`$. Here $`\int_{\xi/v}^\infty vt\,e^{-t}dt=(\xi+v)e^{-\xi/v}`$ removes the free part beyond the wall, $`R\int_{\xi/v}^\infty(vt-2\xi)e^{-t}dt=R(v-\xi)e^{-\xi/v}`$ is the reflected part, and $`-A\xi e^{-\xi/v}`$ is absorption. Half the average over $`k`$ is $`D(\xi)`$. $`\square`$

**Lemma 5.3.** For every $`M`$, $`\liminf_{p\to0}\inf_{1\le x\le M/p}a_+(x)\gt 0`$.
*Proof.* If not, there are $`p\to0`$ and $`x`$ with $`px\le M`$ and $`a_+(x)\to0`$. Pass to a subsequence. If $`x\to\infty`$, Lemma 5.1 gives the limit $`a(\xi)\gt 0`$ with $`\xi\le M`$, a contradiction. Otherwise $`x`$ is constant along a subsequence, and $`a_+(x)\ge|\langle0|e^{iA_+}|x\rangle|^2`$. By the image method this amplitude is $`i^x(J_x(2)+J_{x+2}(2))`$, and $`J_m(2)\gt 0`$ for $`m\ge1`$ since the first positive zero of $`J_m`$ is larger than $`3.8`$. Contradiction. $`\square`$

## 6. Proof of part (a)

**Lemma 6.1 (uniform bound).** There are $`p_1\gt 0`$, $`\Gamma_1`$ and $`C`$ with $`|F|\le C`$ whenever $`p\le p_1`$ and $`Np\ge\Gamma_1`$.
*Proof.* Let $`b=1/20`$, $`E_1(x)=e^{-bpx}`$, $`E_2(x)=e^{-bp(N-x)}`$ and $`u=2\Lambda-E_1-E_2`$ with $`\Lambda\ge1`$ to be chosen, so $`0\le u\le2\Lambda`$. By (2.3) and symmetry of $`Y`$, $`\sum_{y\in\mathbb Z}P_{\mathbb Z}(x,y)e^{-bp(y-x)}=\mathbb E\cosh(bpY)\ge1+b^2(2-p)\ge1+b^2`$. The part of this sum with $`y\le0`$ is at most $`Ce^{bpx-px/4}`$ by Lemma 2.2. For $`1\le y`$ the weight $`e^{-bpy}`$ is at most 1, so Lemma 2.3 gives

```math
P_NE_1(x)-E_1(x)\ge b^2E_1(x)-C_1(e^{-px/5}+e^{-p(N-x)/5}),
```

and the reflected inequality for $`E_2`$. With $`1-P_N1=a_L+a_R`$,

```math
(1-P_N)u\ge2\Lambda(a_L+a_R)+b^2(E_1+E_2)-2C_1(e^{-px/5}+e^{-p(N-x)/5}).
```

Choose $`M`$ with $`2C_1e^{-3M/20}\le b^2/2`$. If $`px\ge M`$ and $`p(N-x)\ge M`$ then $`(1-P_N)u\ge\frac{b^2}2(E_1+E_2)`$. If $`px\lt M`$, then $`a_L(x)\ge a_+(x)-Ce^{-p(N-x)/5}\ge\alpha_0\gt 0`$ for $`p`$ small and $`Np`$ large, by Lemmas 5.3 and 2.3, and $`\Lambda=(2C_1+1)/\alpha_0`$ gives $`(1-P_N)u\ge2\ge E_1+E_2`$. The case $`p(N-x)\lt M`$ is the reflection. So $`(1-P_N)u\ge\frac{b^2}2(E_1+E_2)`$ everywhere. By Lemma 2.4, $`|p\,d_N|\le C(E_1+E_2)`$. Hence $`(1-P_N)(C'u\pm F)\ge0`$ for some constant $`C'`$, and $`(1-P_N)^{-1}=\sum P_N^n\ge0`$ gives $`|F|\le C'u\le2C'\Lambda`$. $`\square`$

(A bound of the same order for all $`N`$ and small $`p`$ is due to the proposers of the problem, by a different argument.)

**Lemma 6.2 (uniqueness).** If $`f`$ is bounded and measurable on $`(0,\infty)`$ and $`f=Kf`$ almost everywhere, then $`f=0`$ almost everywhere.
*Proof.* $`Kf`$ is continuous on $`[0,\infty)`$, since $`\xi\mapsto K(\xi,\cdot)`$ is continuous into $`L^1`$. So we may take $`f`$ continuous on $`[0,\infty)`$ with $`f=Kf`$. The computation in Lemma 5.2 says $`\int(\eta-\xi)K(\xi,\eta)d\eta=D+\xi a`$. With $`\int K(\xi,\cdot)=1-a`$ this is $`\int K(\xi,\eta)\eta\,d\eta=\xi(1-a)+D+\xi a=\xi+D`$. Let $`W=\xi+\frac92`$. Then $`(1-K)W=-D+\frac92a\ge0`$, because $`D\le\frac12\langle2ve^{-\xi/v}\rangle`$ and $`a\ge\frac49\cdot\frac12\langle ve^{-\xi/v}\rangle`$ by Lemma 4.1. For $`\epsilon\gt 0`$ the function $`f_\epsilon=\epsilon W-f`$ satisfies $`(1-K)f_\epsilon\ge0`$ and tends to $`\infty`$. If its minimum over $`[0,\infty)`$ is a negative number $`-\mu`$, attained at $`\xi_*`$, then $`-\mu=f_\epsilon(\xi_*)\ge Kf_\epsilon(\xi_*)\ge-\mu(1-a(\xi_*))\gt -\mu`$, a contradiction. So $`f\le\epsilon W`$ for all $`\epsilon`$, and $`f\le0`$. The same holds for $`-f`$. $`\square`$

**Lemma 6.3 (boundary layer).** There is a unique bounded continuous $`\mathcal C`$ on $`[0,\infty)`$ with $`\mathcal C=K\mathcal C+D`$, and it satisfies $`0\le\mathcal C\le\frac92`$. Along every sequence $`p\to0`$, $`Np\to\infty`$: if $`px\to\xi\in(0,\infty)`$ then $`F(x)\to\mathcal C(\xi)`$.
*Proof.* Uniqueness is Lemma 6.2. Let $`F_p(\eta)=F(\lceil\eta/p\rceil)`$ for $`\eta\lt Np/2`$ and 0 beyond. By Lemma 6.1 these are bounded, so every subsequence has a further subsequence with $`F_p\to\mathcal C`$ weak-* in $`L^\infty(0,\infty)`$. For $`px\to\xi\gt 0`$, (2.2), Lemmas 2.2, 2.3 and 2.4 give $`F(x)=\sum_{y\le N/2}P_+(x,y)F(y)+p\,d_+(x)+o(1)`$. By Lemmas 5.1 and 5.2 the right side tends to $`\int K(\xi,\eta)\mathcal C(\eta)d\eta+D(\xi)`$. So $`F_p`$ converges pointwise to this function, which therefore equals $`\mathcal C`$ almost everywhere. Its continuous version is a bounded solution. By uniqueness the limit does not depend on the subsequence. For the bounds, $`(1-K)\mathcal C=D\ge0`$ and $`(1-K)(\frac92-\mathcal C)=\frac92a-D\ge0`$. The argument of Lemma 6.2 applied to $`\epsilon W+\mathcal C`$ and $`\epsilon W+\frac92-\mathcal C`$ shows that both functions are nonnegative. $`\square`$

**Definition.** $`\displaystyle\ell=\frac12\int_0^\infty(\mathcal C(\xi)+\xi)D(\xi)\,d\xi`$. Since $`D\gt 0`$, $`\mathcal C\ge0`$, $`\mathcal C`$ is bounded and $`\int(1+\xi)D\lt \infty`$, we have $`0\lt \ell\lt \infty`$.

**Lemma 6.4 (flux constant).** Let $`B=\frac{p^2}{2-p}\sum_{1\le x\le N/2}(F(x)+px)\,d_N(x)`$. Then $`B\to\ell`$.
*Proof.* $`B=\frac1{2-p}\,p\sum_{x\le N/2}(F(x)+px)(p\,d_N(x))`$. By Lemmas 2.4 and 6.1 the summand is at most $`C(1+px)(e^{-px/10}+e^{-Np/20})`$. The second part sums to at most $`C(1+Np)^2e^{-Np/20}\to0`$. For $`px\to\xi\gt 0`$ the summand tends to $`(\mathcal C(\xi)+\xi)D(\xi)`$. Dominated convergence gives the limit $`\frac12\int(\mathcal C+\xi)D`$. $`\square`$

**Lemma 6.5 (kink identity).** Let $`\eta N\le m\le(1-\eta)N`$, and $`\psi(y)=y(1-m/N)`$ for $`y\le m`$, $`\psi(y)=m(1-y/N)`$ for $`y\ge m`$. Let $`k_m(x)=\mathbb E(Y-|x-m|)_+`$ with $`Y`$ as in (2.3). Then $`\sum_{x\in\mathbb Z}k_m(x)=\frac{2-p}{p^2}`$, and along every sequence $`p\to0`$, $`Np\to\infty`$, uniformly in $`m`$,

```math
\frac{p^2}{2-p}\sum_{0\lt x\lt N}k_m(x)F(x)=\Big(1-\frac{2m}N\Big)B+o(1).
```

*Proof.* *Mass.* $`\sum_{x\in\mathbb Z}(Y-|x-m|)_+=Y^2`$ for integers $`Y\ge0`$, and 0 for $`Y\lt 0`$. By symmetry the mean is $`\frac12\mathbb EY^2`$.

*Identity.* $`P_N`$ is symmetric, so $`\sum_x((1-P_N)\psi)F=\sum_x\psi(1-P_N)F=p\sum_x\psi d_N`$. Write $`\psi(y)=(1-\frac mN)y-(y-m)_+`$. By the definition of $`d_N`$ and (2.1), $`(1-P_N)y=Na_R-d_N`$. So

```math
(1-P_N)\psi(x)=(1-\tfrac mN)(Na_R(x)-d_N(x))+\big[P_N(\cdot-m)_+-(\cdot-m)_+\big](x).
```

Let $`\epsilon_N`$ denote any quantity bounded by $`C_\eta\,p^{-1}(1+Np)^2e^{-c_\eta Np}`$.
For $`x\le m/2`$ the bracket is $`\sum_{y\gt m}P_N(x,y)(y-m)\le\epsilon_N`$ by Lemma 2.2, and $`Na_R=\epsilon_N`$ by Lemma 2.3. So $`(1-P_N)\psi=-(1-\frac mN)d_N+\epsilon_N`$ there. For $`x\ge(m+N)/2`$ the same computation from the right end, with $`\psi(y)=\frac mN(N-y)-(m-y)_+`$ and $`(1-P_N)(N-y)=Na_L+d_N`$, gives $`(1-P_N)\psi=\frac mNd_N+\epsilon_N`$. For $`m/2\lt x\lt (m+N)/2`$, $`d_N`$ and $`Na_R`$ are $`\epsilon_N`$, and the bracket is $`\mathbb E(x+Y-m)_+-(x-m)_++\epsilon_N=k_m(x)+\epsilon_N`$ by Lemma 2.3 with Cauchy–Schwarz as in Lemma 2.4. For $`x\ge m`$ this uses $`\mathbb EY=0`$, so that $`\mathbb E(x-m+Y)_+-(x-m)=\mathbb E(Y-(x-m))_+`$ by symmetry. Also $`k_m(x)=\epsilon_N`$ outside this middle range. Finally $`d_N=\epsilon_N`$ on the part of the left half with $`x\gt m/2`$, and on the mirror part.

Multiply by $`p^2F`$ and sum over at most $`N`$ sites. The errors contribute at most $`CNp^2\epsilon_N\le C(1+Np)^3e^{-c_\eta Np}\to0`$. $`d_NF`$ is even under reflection. So the sum of $`d_NF`$ over each half is the same, and

```math
p^2\sum_xk_mF-p^2\Big(1-\frac{2m}N\Big)\sum_{x\le N/2}d_NF=p^3\sum_x\psi d_N+o(1).
```

($`d_N(N/2)=0`$ if $`N`$ is even.) On the right side, $`\psi=(1-\frac mN)x`$ for $`x\le m`$ and $`\psi=\frac mN(N-x)`$ for $`x\ge m`$, $`\psi\le N`$, and $`d_N`$ is odd. The sites with $`x`$ between $`m/2`$ and $`(m+N)/2`$ contribute $`p^3N\cdot N\epsilon_N\to0`$. So the right side is $`p^3(1-\frac mN-\frac mN)\sum_{x\le N/2}x\,d_N(x)+o(1)`$. Collecting terms and dividing by $`2-p`$ gives the claim. $`\square`$

**Lemma 6.6 (Liouville).** A bounded continuous $`\mathcal G`$ on $`\mathbb R`$ with $`\mathcal G=\kappa*\mathcal G`$ is constant.
*Proof.* $`\mathcal G`$ is uniformly continuous since $`\kappa\in L^1`$. Suppose $`\sigma=\sup_\xi(\mathcal G(\xi+t)-\mathcal G(\xi))\gt 0`$ for some $`t\in\mathbb R`$. Choose $`\xi_i`$ approaching the supremum. By Arzelà–Ascoli a subsequence of $`\mathcal G(\xi_i+\cdot)`$ converges locally uniformly to $`\mathcal G_*`$, again a bounded solution. $`\Delta=\mathcal G_*(\cdot+t)-\mathcal G_*`$ is at most $`\sigma`$, $`\Delta(0)=\sigma`$ and $`\Delta=\kappa*\Delta`$. Since $`\kappa\gt 0`$ everywhere, $`\Delta\equiv\sigma`$. Then $`\mathcal G_*(nt)=\mathcal G_*(0)+n\sigma`$ is unbounded, a contradiction. $`\square`$

**Proof of part (a).** Suppose the limit fails for some $`\eta`$. Then there are $`\epsilon\gt 0`$, a sequence $`p\to0`$, $`Np\to\infty`$, and $`m\in[\eta N,(1-\eta)N]`$ with $`|F(m)-\ell(1-2m/N)|\ge\epsilon`$. Pass to a subsequence with $`m/N\to\mu`$. Let $`G_p(\xi)=F(m+\lceil\xi/p\rceil)`$ where this site is interior, and 0 elsewhere. These are bounded by Lemma 6.1. Pass to a subsequence with $`G_p\to\mathcal G`$ weak-* in $`L^\infty(\mathbb R)`$. For $`x`$ with $`p(x-m)\to\xi`$, (2.2), Lemma 2.3 and Lemma 2.4 give $`F(x)=\sum_{0\lt y\lt N}P_{\mathbb Z}(x,y)F(y)+o(1)`$. By the last statement of Lemma 5.1 and the $`L^1`$ continuity of translations the right side tends to $`(\kappa*\mathcal G)(\xi)`$. So $`G_p\to\kappa*\mathcal G`$ pointwise, and $`\mathcal G=\kappa*\mathcal G`$ almost everywhere. The continuous version is constant by Lemma 6.6, say $`\mathcal G=\gamma`$. In particular $`F(m)\to\gamma`$ (take $`x=m`$).

In Lemma 6.5 the weights $`p\,k_m(m+\lceil\xi/p\rceil)`$ converge pointwise to $`\int_{|\xi|}^\infty(\eta-|\xi|)\kappa(\eta)d\eta`$, by Lemmas 5.1 and 2.2, and are bounded by $`Ce^{-|\xi|/8}`$. The limit has integral $`\frac12\int\eta^2\kappa=2`$. So the left side of the identity tends to $`\frac12\cdot2\gamma=\gamma`$. The right side tends to $`(1-2\mu)\ell`$ by Lemma 6.4. So $`F(m)\to(1-2\mu)\ell`$, which contradicts the choice of $`m`$. $`\square`$

## 7. The Wiener–Hopf factor

Let $`\lambda(s)=1-(1-4s^2)^{-1/2}`$ on $`\mathbb C\setminus\{s\in\mathbb R:|s|\ge\frac12\}`$, with the root equal to 1 at $`s=0`$. Since $`\langle(1-s^2v^2)^{-1}\rangle=(1-4s^2)^{-1/2}`$, $`\lambda(s)=1-\frac12\langle\frac1{1-sv}+\frac1{1+sv}\rangle`$. Its only zero is $`s=0`$. Put $`\Lambda(t)=\lambda(it)=1-(1+4t^2)^{-1/2}`$.

**Lemma 7.1.** There is an analytic function $`\mathcal H`$ on $`\mathbb C\setminus((-\infty,-\frac12]\cup\{0\})`$ without zeros such that
(i) $`\mathcal H(s)\mathcal H(-s)\lambda(s)=1`$ off the two cuts and 0,
(ii) $`\mathcal H(s)\to1`$ as $`|s|\to\infty`$ in $`\mathrm{Re}\,s\ge-\frac18`$, and $`s\mathcal H(s)`$ is bounded near 0,
(iii) $`\sqrt2\,s\mathcal H(s)=1+(1+\frac2\pi)s+O(s^2)`$ at $`s=0`$,
(iv) $`\mathcal H(1/v(k))=H(k)`$ for $`k\in(0,\pi)`$.
*Proof.* Let $`L_1(t)=\log\big[\Lambda(t)\frac{1+2t^2}{2t^2}\big]`$. It is even, real, smooth on $`\mathbb R`$ (at 0 because $`\Lambda(t)/(2t^2)`$ is an analytic positive function of $`t^2`$ with value 1), and $`L_1=O(1/|t|)`$, $`L_1'=O(1/t^2)`$ at infinity. So $`L_1`$ and $`L_1'`$ are in $`L^2`$ and $`L_1(t)=\int_{\mathbb R}l(x)e^{itx}dx`$ with $`l`$ even, real and in $`L^1`$. Define for $`\mathrm{Re}\,s\ge0`$, $`s\ne0`$

```math
\mathcal H(s)=\frac{1+\sqrt2s}{\sqrt2s}\exp\Big(-\int_0^\infty l(x)e^{-sx}dx\Big).
```

It is continuous there, analytic inside, and has no zeros. The integral tends to 0 as $`|s|\to\infty`$ in the closed half plane (approximate $`l`$ in $`L^1`$ by smooth functions with compact support in $`(0,\infty)`$ and integrate by parts). On $`s=it`$, $`t\ne0`$,

```math
\mathcal H(it)\mathcal H(-it)=\frac{1+2t^2}{2t^2}e^{-L_1(t)}=\frac1{\Lambda(t)} .
```

For $`\mathrm{Re}\,s\lt 0`$ off the cut define $`\mathcal H(s)=1/(\lambda(s)\mathcal H(-s))`$. It is analytic without zeros, and its boundary values on the imaginary axis agree with the first definition. By Morera's theorem $`\mathcal H`$ is analytic across the axis except at 0. This gives (i) and the second part of (ii). The first part of (ii) for $`-\frac18\le\mathrm{Re}\,s\lt 0`$ follows from $`\lambda(s)\to1`$ and $`\mathcal H(-s)\to1`$.

(iii) $`s\mathcal H(s)`$ is bounded near 0, so it extends analytically, with value $`\frac1{\sqrt2}\exp(-\frac12L_1(0))=\frac1{\sqrt2}`$ at 0. For real $`s\gt 0`$ Parseval gives $`\int_0^\infty l(x)e^{-sx}dx=\frac s\pi\int_0^\infty\frac{L_1(t)}{s^2+t^2}dt`$. With $`\frac s\pi\int_0^\infty\frac{\log(b^2t^2)}{s^2+t^2}dt=\log(bs)`$ and $`\frac s\pi\int_0^\infty\frac{\log(1+b^2t^2)}{s^2+t^2}dt=\log(1+bs)`$, $`b=\sqrt2`$, we get

```math
\log\mathcal H(s)=-\frac s\pi\int_0^\infty\frac{\log\Lambda(t)}{s^2+t^2}dt,\qquad\log(\sqrt2s\mathcal H(s))=-\frac s\pi\int_0^\infty\frac{\log(\Lambda(t)/2t^2)}{s^2+t^2}dt. \tag{7.1}
```

So the derivative of $`\log(\sqrt2s\mathcal H)`$ at 0 is $`\ell_0=-\frac1\pi\int_0^\infty\log\frac{\Lambda(t)}{2t^2}\frac{dt}{t^2}`$, by dominated convergence (the logarithm is $`O(t^2)`$ at 0 and $`O(\log t)`$ at infinity). Substitute $`2t=\tan\phi`$. Then $`\Lambda=1-\cos\phi`$, $`\frac{\Lambda}{2t^2}=\frac{2\cos^2\phi}{1+\cos\phi}`$, $`\frac{dt}{t^2}=\frac{2d\phi}{\sin^2\phi}`$, and integration by parts with $`-\cot\phi`$ (the boundary terms vanish) gives

```math
\ell_0=-\frac2\pi\int_0^{\pi/2}\cot\phi\Big(-2\tan\phi+\tan\frac\phi2\Big)d\phi=-\frac2\pi\Big(-\pi+\frac\pi2-1\Big)=1+\frac2\pi .
```

Here $`\cot\phi\tan\frac\phi2=\frac{\cos\phi}{1+\cos\phi}=1-\frac1{1+\cos\phi}`$ has integral $`\frac\pi2-1`$.

(iv) By symmetry let $`k\in(0,\frac\pi2]`$, $`s=1/v=1/(2\sin k)`$. With $`2t=\tan\phi`$ in (7.1),

```math
\log\mathcal H(1/v)=-\frac{\sin k}\pi\int_0^{\pi/2}\frac{\log(1-\cos\phi)}{1-\cos^2k\sin^2\phi}d\phi .
```

Substitute $`\tan\vartheta=\sin k\tan\phi`$. Then $`\frac{\sin k\,d\phi}{1-\cos^2k\sin^2\phi}=d\vartheta`$, and $`\log\mathcal H(1/v)=-\frac1\pi I(k)`$ with $`I(k)=\int_0^{\pi/2}\log(1-\cos\phi)d\vartheta`$, $`\cos\phi=\frac{\sin k\cos\vartheta}{\sqrt{\sin^2k\cos^2\vartheta+\sin^2\vartheta}}`$. At fixed $`\vartheta`$, $`\partial_k\phi=-\cos\phi\sin\phi\cot k`$. Hence

```math
I'(k)=-\cot k\int_0^{\pi/2}\cos\phi(1+\cos\phi)d\vartheta .
```

Now $`\int_0^{\pi/2}\cos\phi\,d\vartheta=\tan k\;\mathrm{arsinh}(\cot k)`$ and $`\int_0^{\pi/2}\cos^2\phi\,d\vartheta=\frac\pi2\frac{\sin k}{1+\sin k}`$. So

```math
\frac d{dk}\log\mathcal H(1/v)=\frac1\pi\mathrm{arsinh}(\cot k)+\frac{\cos k}{2(1+\sin k)} .
```

Since $`\mathrm{arsinh}(\cot k)=\log\frac{1+\cos k}{\sin k}=\log\cot\frac k2`$, this is $`\frac d{dk}\log H(k)`$. (Differentiation under the integral is allowed on compact subsets of $`(0,\frac\pi2]`$: $`|\partial_k\log(1-\cos\phi)|=\cos\phi(1+\cos\phi)\cot k`$ is bounded.) As $`k\to0`$, $`\cos\phi\to0`$ for each $`\vartheta\gt 0`$. Also $`1-\cos\phi\ge\frac12\sin^2\phi\ge\frac12\sin^2\vartheta`$, so $`|\log(1-\cos\phi)|\le|\log(\frac12\sin^2\vartheta)|`$, which is integrable. So $`I(0+)=0`$ and both sides are 1 at $`k=0`$. $`\square`$

**Known facts.** For $`A\equiv1`$ the kinetic problem is the Milne problem for isotropic scattering in a two-dimensional half space, with lengths scaled by 2. The closed form of $`H`$ (in terms of a dilogarithm-type function), the value $`\sqrt2e^{2G/\pi}`$ and the extrapolation distance $`0.8183098862=\frac12(1+\frac2\pi)`$ are in d'Eon and McCormick, arXiv:1905.07825 (Table 2, Eqs. (218), (222)). The proof above is included so that the text is self-contained.

$`H`$ is increasing on $`(0,\pi/2)`$, with $`1\le H\le H(\pi/2)=\sqrt2e^{2G/\pi}`$, since $`\int_0^{\pi/2}\log\cot\frac t2dt=2G`$.

## 8. Proof of parts (b) and (c)

**Lemma 8.1.** Let $`R:(0,\pi)\to[0,1]`$ be measurable and symmetric under $`k\to\pi-k`$, $`K_R`$ the kernel of Section 5 with this $`R`$, and let $`f\ge0`$ be measurable with $`f\le C(1+\xi)`$ and $`f=K_Rf`$. Suppose $`\kappa_0=\lim_{s\downarrow0}s\,\hat f(s)/\mathcal H(s)`$ exists, where $`\hat f(s)=\int_0^\infty e^{-s\xi}f(\xi)d\xi`$. Put $`u(v)=\hat f(1/v)/v=\int_0^\infty f(vt)e^{-t}dt`$. Then for $`\mathrm{Re}\,s\gt 0`$

```math
\hat f(s)=\mathcal H(s)\Big[\frac{\kappa_0}s+\frac12\Big\langle\frac{vRuH}{1+sv}\Big\rangle\Big]. \tag{8.1}
```

*Proof.* $`u`$ is bounded. For $`0\lt \mathrm{Re}\,s\lt \frac14`$ take the Laplace transform of $`f=K_Rf`$ with Fubini:

```math
\int_0^\infty e^{-s\xi}\int_\xi^\infty f(\eta)e^{-(\eta-\xi)/v}\frac{d\eta}vd\xi=\frac{\hat f(s)-vu}{1-sv},\quad\int_0^\infty e^{-s\xi}\int_0^\xi f(\eta)e^{-(\xi-\eta)/v}\frac{d\eta}vd\xi=\frac{\hat f(s)}{1+sv},
```

and the reflected part gives $`\frac{vRu}{1+sv}`$. So $`\lambda(s)\hat f(s)=\frac12\big\langle-\frac{vu}{1-sv}+\frac{vRu}{1+sv}\big\rangle`$. Multiply by $`\mathcal H(-s)`$ and use Lemma 7.1(i). With

```math
\mathcal E(s)=\frac{\hat f(s)}{\mathcal H(s)}-\frac12\Big\langle\frac{vRuH}{1+sv}\Big\rangle
```

we get on this strip

```math
\mathcal E(s)=\frac12\Big\langle vRu\,\frac{\mathcal H(-s)-\mathcal H(1/v)}{1+sv}\Big\rangle-\mathcal H(-s)\frac12\Big\langle\frac{vu}{1-sv}\Big\rangle. \tag{8.2}
```

The definition of $`\mathcal E`$ is analytic for $`\mathrm{Re}\,s\gt 0`$. The right side of (8.2) is analytic for $`\mathrm{Re}\,s\lt \frac14`$, $`s\ne0`$ (the point $`s=-1/v`$ is removable). So $`\mathcal E`$ extends to $`\mathbb C\setminus\{0\}`$.
For $`\mathrm{Re}\,s\ge\frac18`$, $`\mathcal E`$ is bounded: $`\hat f`$ is bounded there and $`1/\mathcal H`$ is bounded by Lemma 7.1.
For $`\mathrm{Re}\,s\le\frac18`$, $`|s|\ge\frac1{16}`$, the right side of (8.2) is bounded: $`\mathcal H(-s)`$ is bounded by Lemma 7.1(ii) and continuity, $`|1-sv|\ge\frac34`$, and for the quotient there are two cases. If $`|1+sv|\ge\frac12`$ it is clear. If $`|1+sv|\lt \frac12`$, then $`-s`$ lies in the disc with centre $`1/v`$ and radius $`1/(2v)`$, where $`\mathrm{Re}\ge\frac14`$, and $`v\big|\frac{\mathcal H(-s)-\mathcal H(1/v)}{1+sv}\big|=\big|\frac{\mathcal H(-s)-\mathcal H(1/v)}{-s-1/v}\big|\le\sup_{\mathrm{Re}\,\zeta\ge1/4}|\mathcal H'(\zeta)|`$, which is finite by Cauchy's estimate since $`\mathcal H`$ is bounded on $`\mathrm{Re}\,\zeta\ge\frac18`$.
Near 0, $`s\mathcal E(s)`$ is bounded by (8.2) and Lemma 7.1(ii). So $`\mathcal E(s)-\kappa_1/s`$ is entire and bounded for some $`\kappa_1`$, hence constant. Along $`s\to+\infty`$, $`\hat f(s)\to0`$, $`\mathcal H(s)\to1`$ and the average tends to 0. So the constant is 0. Letting $`s\downarrow0`$ in $`s\mathcal E(s)`$ gives $`\kappa_1=\kappa_0`$. $`\square`$

**Lemma 8.2.** $`\frac12\big\langle\frac{v'H(v')}{v+v'}\big\rangle_{k'}H(v)=1`$ for all $`v\in(0,2]`$, and $`\frac12\langle vH\rangle=\sqrt2`$.
*Proof.* Take $`R=1`$, $`f=1`$. Then $`f=K_1f`$, $`\hat f=1/s`$, $`u=1`$ and $`\kappa_0=\lim1/\mathcal H(s)=0`$. (8.1) reads $`\frac1s=\mathcal H(s)\frac12\langle\frac{vH}{1+sv}\rangle`$. Put $`s=1/v`$ for the first claim. Multiply by $`s`$ and let $`s\downarrow0`$, with $`s\mathcal H(s)\to1/\sqrt2`$, for the second. $`\square`$

Now let $`R=1-A`$ be the law of Section 1 and $`f=\xi+\mathcal C`$. By Lemma 6.3 and $`K\xi=\xi+D`$ (shown in Lemma 6.2), $`f=Kf`$ and $`0\le f\le\xi+\frac92`$. $`\hat f(s)=s^{-2}+\hat{\mathcal C}(s)`$ with $`|\hat{\mathcal C}(s)|\le\frac9{2s}`$, so $`\kappa_0=\lim s\cdot s^{-2}\cdot\sqrt2s=\sqrt2`$. At $`s=1/v`$, (8.1) becomes

```math
u(v)=\sqrt2H(v)+(Tu)(v),\qquad(Tu)(v)=\frac12H(v)\Big\langle\frac{v'H(v')R(v')u(v')}{v+v'}\Big\rangle_{k'}. \tag{8.3}
```

**Lemma 8.3.** $`\|T\|_{L^\infty\to L^\infty}\le\frac89`$.
*Proof.* $`T`$ is positive, and by Lemma 8.2, $`T1=1-\frac12H(v)\langle\frac{v'H'A'}{v+v'}\rangle`$. With $`H\ge1`$, $`A'\ge\frac49v'`$ and $`v+v'\le4`$ the subtracted term is at least $`\frac12\cdot\frac49\cdot\frac14\langle v'^2\rangle=\frac19`$, since $`\langle v'^2\rangle=2`$. $`\square`$

So (8.3) has a unique bounded solution, and $`u=\sqrt2H\varphi`$ with $`\varphi=1+\mathcal T\varphi=\sum_n\mathcal T^n1`$, because $`T(H\varphi)=H\,\mathcal T\varphi`$.

**Lemma 8.4.** $`1\le\varphi\le\frac{13}{2\sqrt2}`$ on $`(0,2]`$.
*Proof.* $`u(v)=\int_0^\infty f(vt)e^{-t}dt\le v+\frac92\le\frac{13}2`$ and $`H\ge1`$. $`\square`$

**The value of $`\ell`$.** *Step 1.* Expand (8.1) at $`s\downarrow0`$ with Lemma 7.1(iii): $`\hat f(s)=\frac1{\sqrt2s}(1+\ell_0s+O(s^2))\big(\frac{\sqrt2}s+\frac12\langle vRuH\rangle+o(1)\big)`$, $`\ell_0=1+\frac2\pi`$. Hence

```math
\lim_{s\downarrow0}s\,\hat{\mathcal C}(s)=\ell_0+\frac1{2\sqrt2}\langle vRHu\rangle=1+\frac2\pi+\frac12\langle\omega\varphi\rangle .
```

*Step 2.* The left side is $`\ell`$. Let $`g_s(\xi)=(1-e^{-s\xi})/s`$ for $`0\lt s\lt \frac14`$. Direct integration gives

```math
(1-K)e^{-s\xi}=\lambda(s)e^{-s\xi}+\frac12\Big\langle e^{-\xi/v}\Big(\frac1{1-sv}-\frac R{1+sv}\Big)\Big\rangle,
```

and $`(1-K)1=a=\frac12\langle(1-R)e^{-\xi/v}\rangle`$. So

```math
(1-K)g_s=-\frac{\lambda(s)}se^{-s\xi}-\frac12\Big\langle e^{-\xi/v}\Big(\frac v{1-sv}+\frac{Rv}{1+sv}\Big)\Big\rangle .
```

As $`s\downarrow0`$, $`-\lambda(s)/s=2s(1+O(s^2))`$, and the last term is bounded by $`C\langle ve^{-\xi/v}\rangle`$ and tends to $`-\frac12\langle(1+R)ve^{-\xi/v}\rangle=-D(\xi)`$. $`K`$ is symmetric, $`g_s`$ is bounded, and $`D`$ is integrable. To pair with $`\mathcal C`$ we use $`g_s`$ only through $`(1-K)g_s`$, so we first multiply by $`e^{-\tau\xi}`$: $`\langle D,g_se^{-\tau\xi}\rangle=\langle(1-K)\mathcal C,g_se^{-\tau\xi}\rangle=\langle\mathcal C,(1-K)(g_se^{-\tau\xi})\rangle`$ for $`0\lt \tau\lt \frac18`$, where all integrals converge absolutely. Since $`g_se^{-\tau\xi}=(e^{-\tau\xi}-e^{-(s+\tau)\xi})/s`$, the formula for $`(1-K)e^{-s\xi}`$ applies. As $`\tau\downarrow0`$, $`\lambda(\tau)\langle\mathcal C,e^{-\tau\xi}\rangle=O(\tau^2\cdot\tau^{-1})\to0`$, and the other terms converge by dominated convergence. So $`\langle D,g_s\rangle=\langle\mathcal C,(1-K)g_s\rangle`$. Let $`s\downarrow0`$: $`\int\xi D\,d\xi=2\lim_ss\hat{\mathcal C}(s)-\int\mathcal CD\,d\xi`$. This is $`\lim_ss\hat{\mathcal C}(s)=\frac12\int(\mathcal C+\xi)D=\ell`$. $`\square`$

**Error bound.** The error in $`\ell`$ after the term with index $`n`$ is $`\frac12\sum_{j\gt n}\langle\omega\,\mathcal T^j1\rangle=\frac1{2\sqrt2}\langle vRH\,\sum_{j\gt n}T^j(\sqrt2H)\rangle`$. By Lemma 8.3 the inner sum is at most $`\sqrt2H(\pi/2)\,(8/9)^{n+1}\cdot9=18e^{2G/\pi}(8/9)^{n+1}`$, and $`\frac1{2\sqrt2}\langle vRH\rangle\le\frac1{2\sqrt2}\cdot2\sqrt2=1`$ by Lemma 8.2. This proves (b).

**Part (c).** Let $`A\equiv1`$, $`R=0`$. The kinetic definitions are the same with this $`A`$. Existence of the bounded solution $`\mathcal C`$ does not need the quantum limit: since $`\frac92\ge K\frac92+D`$ (Lemma 6.2, which uses only $`A\ge\frac49v`$, and here $`1\ge\frac89`$), the partial sums of $`\sum_nK^nD`$ are at most $`\frac92`$ by induction, and the increasing limit solves $`\mathcal C=K\mathcal C+D`$. Uniqueness (Lemma 6.2) and all of Section 8 hold, because they use only $`0\le A\le1`$, the symmetry in $`k`$ and $`A\ge\frac49v`$. Now $`\omega=0`$, so the value is $`1+\frac2\pi`$. For the law of this problem $`\omega\gt 0`$ on a set of positive measure, since $`A(k)\to0`$ as $`k\to0`$, and $`\varphi\ge1`$. So $`\ell\gt 1+\frac2\pi`$. $`\square`$

**A test case.** If $`A=\frac{2v}{l+v}`$ for a constant $`l\ge2`$, then $`f=\xi+l`$ is exactly harmonic, because the value $`l+v`$ of an outgoing particle at the wall and the value $`l-v`$ of an incoming one satisfy $`l-v=R(l+v)`$. So $`\mathcal C=l`$ is the bounded solution. Here $`a\ge\frac1{l+2}\langle ve^{-\xi/v}\rangle\ge\frac1{l+2}D`$, and the arguments above hold with $`l+2`$ in place of $`\frac92`$. The length is $`l`$. The checker uses this family as an exact test of the formula in (b).

## 9. Reduction of part (d) to finite interval arithmetic

By symmetry $`\langle\omega f\rangle=\int f\,d\mu`$ with $`d\mu=\frac2\pi\omega(k)dk`$ on $`(0,\frac\pi2)`$, viewed as a measure in $`v=2\sin k\in(0,2]`$. For a measure $`\nu`$ on $`(0,2]`$ let

```math
\Phi(\nu)=\sum_{n\ge0}\int\cdots\int\prod_{i=1}^n\frac1{2(v_{i-1}+v_i)}\,d\nu(v_0)\cdots d\nu(v_n)\in[0,\infty].
```

Then $`\ell=1+\frac2\pi+\frac12\Phi(\mu)`$.

**Lemma 9.1.** (i) $`\Phi`$ is increasing in $`\nu`$. (ii) Moving a point mass to the left increases $`\Phi`$. (iii) Replacing the part of $`\nu`$ in an interval by its mass at the barycentre decreases $`\Phi`$. (iv) Replacing the part of $`\nu`$ in $`[\alpha,\beta]`$, with mass $`M_0`$ and first moment $`M_1`$, by masses $`\frac{\beta M_0-M_1}{\beta-\alpha}`$ at $`\alpha`$ and $`\frac{M_1-\alpha M_0}{\beta-\alpha}`$ at $`\beta`$ increases $`\Phi`$.
*Proof.* All terms are positive, which gives (i). In each variable separately, the others fixed, the integrand is a product of at most two functions $`\frac1{2(v+\cdot)}`$, which are positive, decreasing and convex. Such a product is positive, decreasing and convex. So (ii) holds, (iii) is Jensen's inequality and (iv) is the chord bound, applied to one variable after the other (Tonelli). $`\square`$

*Lower bound.* Nodes $`0=k_0\lt k_1\lt \dots\lt k_n=\frac\pi2`$ with $`k_i\approx\frac\pi2(i/n)^2`$. The cell $`(0,k_1)`$ is dropped. For the other cells the program encloses $`M_0`$ and $`M_1`$, uses the lower end of $`M_0`$ and an upper bound of $`M_1/M_0`$ as position. By (i), (ii), (iii) this gives a lower bound.

*Upper bound.* For cells $`i\ge1`$ let $`\bar M\ge M_0`$ and let $`l\ge\frac{\beta M_0-M_1}{\beta-\alpha}`$, $`l\le\bar M`$ (if the computed upper bound of the share exceeds $`\bar M`$, then $`l=\bar M`$, which is still at least the true share). Masses $`l`$ at $`\alpha`$ and $`\bar M-l`$ at $`\beta`$ dominate the chord masses, since for a positive decreasing $`f`$: $`lf(\alpha)+(\bar M-l)f(\beta)-[l_0f(\alpha)+(M_0-l_0)f(\beta)]=(l-l_0)(f(\alpha)-f(\beta))+(\bar M-M_0)f(\beta)\ge0`$. Positions are rounded down. This bounds $`\Phi(\mu_1)`$ from above, $`\mu_1=\mu|_{(k_1,\pi/2)}`$. For the first cell, with $`\mu_0=\mu-\mu_1`$ and $`\varphi_1`$ the solution for $`\mu_1`$, symmetry of the kernel gives

```math
\Phi(\mu)-\Phi(\mu_1)=\int\varphi\varphi_1d\mu_0\le\frac{(13/2)^2}2\,\mu((0,k_1)) .
```

Indeed $`\int\varphi_1\varphi\,d\mu_1=\Phi(\mu_1)+\int(\varphi_1-1)\varphi\,d\mu`$ by the equation for $`\varphi`$, symmetry and the equation for $`\varphi_1`$. The bound uses $`\varphi_1\le\varphi`$ and Lemma 8.4. Finally $`\omega\le2k(1+k)e^{(2/\pi)L(k_1)}`$ on the first cell with $`L(k)=\int_0^k\log\cot\frac t2dt`$, so $`\mu((0,k_1))\le\frac2\pi k_1^2(1+k_1)e^{(2/\pi)L(k_1)}`$.

*Cell integrals.* $`\int_{k_i}^{k_{i+1}}f=hf(\bar k)+\frac{h^3}{24}f''(\zeta)`$ for $`f=\omega`$ and $`f=\omega v`$, with the midpoint $`\bar k`$ and some $`\zeta`$ in the cell. $`f(\bar k)`$ and the range of $`f''`$ over the cell are enclosed by interval arithmetic (mpmath `iv`, 90 bits). The functions are evaluated from these expansions.
- With $`B_{2n}`$ the Bernoulli numbers, $`\zeta(2n)=\frac{|B_{2n}|(2\pi)^{2n}}{2(2n)!}`$. From $`\frac12(\cot\frac u2-\frac2u)=-2\sum_{j\ge1}\zeta(2j)\frac{u^{2j-1}}{(2\pi)^{2j}}`$, valid for $`|u|\lt 2\pi`$, and the moments $`\int a^{2i}\rho_{sc}=C_i`$ (Catalan numbers),

```math
\chi(E)=2\sum_{j\ge1}\frac{\zeta(2j)}{(2\pi)^{2j}}\sum_{i=0}^{j-1}\binom{2j-1}{2i}C_iE^{2j-1-2i}.
```

 The terms with $`j\gt J=40`$ are bounded with $`|u|\le4`$. For the value and the first two derivatives the $`j`$th term is at most $`2\zeta(2)(2\pi)^{-2j}(2j)^24^{2j-1}\le4j^2r^j`$, $`r=(4/2\pi)^2`$. Consecutive bounds have ratio at most $`(1+\frac1{41})^2r\lt \frac12`$, so the tail is at most $`8(J+1)^2r^{J+1}`$. The program uses twice this value.
- $`L(k)=k-k\log\frac k2-\sum_{n\ge1}\frac{b_n}{2n+1}k^{2n+1}`$ with $`b_n=\frac{\zeta(2n)(1-2\cdot4^{-n})}{n\pi^{2n}}`$. This is the integral of $`\log\cot\frac t2=\log\frac2t+\log(\frac t2\cot\frac t2)`$. The tail after $`n=40`$ is at most $`\sum_{n\gt 40}\frac{2k}{n}(k/\pi)^{2n}\le4k(k/\pi)^{82}`$, and all its terms have the same sign. For a whole cell the program uses $`L(\bar k)\pm\frac h2\log\cot\frac{k_i}2`$.

*Linear systems.* For a discrete measure with masses $`m_i`$ and positions $`v_i`$ the program computes an approximate solution $`\tilde\varphi\gt 0`$ of $`\varphi_i=1+\sum_j\frac{m_j\varphi_j}{2(v_i+v_j)}`$ in floating point, and a bound $`\epsilon\lt 1`$ for the residual including rounding. If $`|1+\mathcal T\tilde\varphi-\tilde\varphi|\le\epsilon`$, then $`\tilde\varphi-\mathcal T\tilde\varphi\ge1-\epsilon\gt 0`$, so the spectral radius of the nonnegative matrix is below 1. With $`\varphi=(1-\mathcal T)^{-1}1`$ this gives $`|\varphi-\tilde\varphi|\le\epsilon\varphi`$, and $`\Phi\in[\frac{\sum m_i\tilde\varphi_i}{1+\epsilon},\frac{\sum m_i\tilde\varphi_i}{1-\epsilon}]`$. The rounding allowance is as follows. With $`\mathrm u=2^{-53}`$ each matrix entry has relative error at most $`4\mathrm u`$ and a sum of $`n`$ positive products at most $`(n+1)\mathrm u`$ to first order. The sums are at most $`1+\max\tilde\varphi`$. So the error of the residual is below $`(n+10)\mathrm u(1+2\max\tilde\varphi)`$, and the program adds $`4(n+20)\cdot2.3\cdot10^{-16}(1+2\max\tilde\varphi)`$, which is more than eight times this.

With $`n=6000`$ cells the program obtains an enclosure inside $`(2.32481022,\,2.32481023)`$. This proves (d). $`\square`$
