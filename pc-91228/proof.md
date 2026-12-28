# The response matrix of Gaussian charge equilibration is bounded in the sup norm, uniformly in the system size

## 0. Statement

**Setting.** Let $`N\ge 2`$, $`r_i\in\mathbb R^3`$ with $`|r_i-r_j|\ge r_{\min}\gt 0`$ for $`i\ne j`$, $`\sigma_i\in[\sigma_{\min},\sigma_{\max}]`$ with $`0\lt \sigma_{\min}\le\sigma_{\max}\lt \infty`$, and $`\eta_i\ge\eta_{\min}\gt 0`$.
Put $`g_i(x)=(2\pi\sigma_i^2)^{-3/2}e^{-|x-r_i|^2/(2\sigma_i^2)}`$ and $`J_{ij}=\iint g_i(x)g_j(y)|x-y|^{-1}dxdy`$. These are the entries $`J_{ii}=1/(\sigma_i\sqrt\pi)`$ and $`J_{ij}=\mathrm{erf}(r_{ij}/(\sqrt2\gamma_{ij}))/r_{ij}`$ of the question.
Let $`A=\mathrm{diag}(\eta)+J`$, $`P=I-\frac1N\mathbf 1\mathbf 1^T`$ and

```math
G=(PAP)^+=A^{-1}-\frac{(A^{-1}\mathbf 1)(A^{-1}\mathbf 1)^T}{\mathbf 1^TA^{-1}\mathbf 1}.
```

**Theorem.** Let $`\rho=\min(r_{\min}/2,\sigma_{\min})`$ and

```math
\mathcal A=\max\Big(1,\ \frac{4.05\,\sigma_{\max}^5}{\eta_{\min}\,\sigma_{\min}^3\,\rho^3}\Big),\qquad
C(\theta)=\frac1{\eta_{\min}}+540\sqrt{\frac{\sigma_{\max}}{\eta_{\min}}}\ \mathcal A^{5/4}.
```

Then $`\|G\|_{\infty\to\infty}=\max_i\sum_j|G_{ij}|\le C(\theta)`$ for every $`N\ge2`$ and every configuration as above.

So the answer to the question is **Yes**, for every $`\theta`$. The constant does not use $`\eta_{\max}`$. It is not sharp.

**Corollary 1.** Under the same hypotheses (and also for $`N=1`$), $`\|A^{-1}\|_{\infty\to\infty}\le C(\theta)`$.

**Corollary 2.** For $`N=2`$ with equal $`\sigma`$ and $`\eta`$, $`\|G\|_{\infty\to\infty}=\big(\eta+\frac1{\sigma\sqrt\pi}-\frac{\mathrm{erf}(r/(2\sigma))}{r}\big)^{-1}`$. This tends to $`1/\eta`$ as $`r\to0`$. So no bound that is uniform in $`r_{\min}`$ can be below $`1/\eta_{\min}`$, and the dependence on $`\eta_{\min}`$ is real.

**Notation.** $`\bar u_i=\int g_iu`$. $`V_*=\mathcal A/\sigma_{\max}^2`$. $`c=3/10`$. The parameters of the proof are

```math
L=\frac{c}{\sigma_{\max}\sqrt{\mathcal A}},\qquad m=\frac{L}{9.7},\qquad \kappa=\frac{m^2}{V_*},\qquad \mu^2=\frac{2m^2}{3}.
```

Letters $`K,K',\dots`$ denote finite numbers that may depend on the configuration and on $`N`$. They are used only to show that integrals converge and boundary terms vanish. They never enter $`C(\theta)`$.

**Idea.** The potential solves a Schrödinger equation with a nonlocal positive potential, for which the maximum principle fails. We test this equation with $`\Gamma\psi`$, where $`\Gamma\gt 0`$ solves a *local* Schrödinger equation with a small coupling $`\kappa`$ and zero flux at infinity. The weight varies slowly, so all bad terms are small. Its flux balance gives $`4\pi\sum_i\bar\Gamma_i/\eta_i=\int s`$ for a fixed source $`s`$. This bounds the weighted source term independently of $`N`$, whatever the arrangement of atoms is.

## 1. Lemma 1 (density bound)

**Lemma 1.** $`V(x):=4\pi\sum_i g_i(x)/\eta_i`$ satisfies $`0\lt V(x)\le V_*`$ for all $`x\in\mathbb R^3`$.

*Proof.* Positivity is clear. Let $`B_i=B(r_i,\rho)`$. These balls are disjoint up to null sets, because $`\rho\le r_{\min}/2`$. The mean of $`|x-y|^2`$ over $`y\in B_i`$ is $`|x-r_i|^2+\frac35\rho^2`$. By Jensen's inequality for the exponential,

```math
\frac1{|B_i|}\int_{B_i}e^{-|x-y|^2/(2\sigma_i^2)}dy\ \ge\ e^{-|x-r_i|^2/(2\sigma_i^2)}\,e^{-3\rho^2/(10\sigma_i^2)} .
```

Since $`\rho\le\sigma_{\min}\le\sigma_i`$, the last factor is at least $`e^{-3/10}`$. Moreover $`(2\pi\sigma_i^2)^{-3/2}e^{-|z|^2/(2\sigma_i^2)}\le(\sigma_{\max}/\sigma_{\min})^3\gamma(z)`$, where $`\gamma`$ is the normalised Gaussian of width $`\sigma_{\max}`$. Hence

```math
\sum_ig_i(x)\le e^{3/10}\Big(\frac{\sigma_{\max}}{\sigma_{\min}}\Big)^3\frac{3}{4\pi\rho^3}\sum_i\int_{B_i}\gamma(x-y)dy\le e^{3/10}\Big(\frac{\sigma_{\max}}{\sigma_{\min}}\Big)^3\frac{3}{4\pi\rho^3}.
```

Multiply by $`4\pi/\eta_{\min}`$ and use $`3e^{3/10}\le4.05`$. The result is at most $`\mathcal A/\sigma_{\max}^2`$. $`\square`$

## 2. The function space

Let $`H=\{u\in H^1_{loc}(\mathbb R^3):\nabla u\in L^2\}`$ and $`\|u\|_*^2=\int|\nabla u|^2+\int_{B(0,1)}u^2`$. Constants belong to $`H`$.

**Lemma 2.** There is an absolute constant $`K_0`$ with $`\int_{B(x,R)}u^2\le K_0R^3\|u\|_*^2`$ for all $`u\in H`$, $`x\in\mathbb R^3`$, $`R\ge1`$.

*Proof.* The Poincaré inequality on a ball of radius $`R`$ is $`\int_B|u-u_B|^2\le c_PR^2\int_B|\nabla u|^2`$, where $`u_B`$ is the mean. If $`B\subset B'`$ are balls with radii $`r\le r'\le4r`$, then

```math
|u_B-u_{B'}|^2\le\frac1{|B|}\int_{B'}|u-u_{B'}|^2\le\frac{c_Pr'^2}{|B|}\|\nabla u\|^2\le\frac{12c_P}{\pi r}\|\nabla u\|^2 .\qquad(2.1)
```

Take $`B(x,R)\subset B(x,2R)\subset\dots\subset B(x,2^kR)`$ with the smallest $`k\ge0`$ such that $`2^kR\ge|x|+1`$. Take also $`B(0,1)\subset B(0,2)\subset\dots\subset B(0,2^j)`$ with the smallest $`j\ge0`$ such that $`2^j\ge|x|+2^kR`$. Then $`B(x,2^kR)\subset B(0,2^j)`$ and $`2^j\lt 2(|x|+2^kR)\le4\cdot2^kR`$ (note that $`j\ge1`$ or $`2^j=1\le 2^kR`$). So (2.1) applies to every consecutive pair and to the pair $`B(x,2^kR)\subset B(0,2^j)`$. All radii are at least 1, and in each chain they double. The sum of the differences is therefore at most a geometric series, and $`|u_{B(x,R)}|\le|u_{B(0,1)}|+K\|\nabla u\|\le K'\|u\|_*`$ with absolute $`K,K'`$. Finally $`\int_{B(x,R)}u^2\le2|B|u_B^2+2c_PR^2\|\nabla u\|^2\le K_0R^3\|u\|_*^2`$. $`\square`$

*Consequences.* Summing over the shells $`2^k\le|x|\lt 2^{k+1}`$ gives

```math
\int(1+|x|)^{-4}u^2\,dx\le K_1\|u\|_*^2\qquad(u\in H).\qquad(2.2)
```

$`(H,\|\cdot\|_*)`$ is complete. A Cauchy sequence converges in $`L^2(B(0,R))`$ for each $`R\geq 1`$ by Lemma 2, its gradients converge in $`L^2(\mathbb R^3)`$, and the limits fit together. Since $`N`$ is finite, $`V\le K(1+|x|)^{-4}`$, and $`V`$ has a positive lower bound on $`B(0,1)`$. So $`\int|\nabla u|^2+\kappa\int Vu^2`$ is the square of an equivalent Hilbert norm on $`H`$.

**Lemma 3 (cutoff).** Let $`w\in C^2(\mathbb R^3)`$ with $`\nabla w\in L^2`$, $`|\nabla w(x)|\le K|x|^{-3}`$ for $`|x|\ge1`$, and $`|\Delta w|\le K(1+|x|)^{-4}`$. Then $`\int\nabla w\cdot\nabla h=\int(-\Delta w)h`$ for all $`h\in H`$.

*Proof.* Let $`\chi_R`$ be a smooth cutoff, equal to 1 on $`B(0,R)`$ and 0 outside $`B(0,2R)`$, with $`|\nabla\chi_R|\le2/R`$. Then $`\int\chi_R\nabla w\cdot\nabla h+\int h\nabla w\cdot\nabla\chi_R=\int(-\Delta w)\chi_Rh`$. By Lemma 2 the second term is at most $`\frac2R\big(\int_{R\le|x|\le2R}|\nabla w|^2\big)^{1/2}\big(\int_{B(0,2R)}h^2\big)^{1/2}\le\frac KRR^{-3/2}R^{3/2}\to0`$. The other terms converge by dominated convergence, since $`\nabla w\cdot\nabla h\in L^1`$, and since $`(1+|x|)^{-4}|h|\in L^1`$ by (2.2) and Cauchy–Schwarz. $`\square`$

## 3. The weight

Fix the index $`i_0`$ of an atom and translate so that $`r_{i_0}=0`$. Let

```math
v(x)=(1+\mu^2|x|^2)^{-2},\qquad s:=V_*v-\kappa^{-1}\Delta v .
```

A direct computation gives $`-\Delta v=12\mu^2\,h(\mu^2|x|^2)\,v`$ with $`h(t)=\frac{1-t}{(1+t)^2}`$. With $`12\mu^2/\kappa=8m^2/\kappa=8V_*`$ this is $`s=V_*v\,(1+8h(\mu^2|x|^2))`$. For $`t\ge0`$ we have $`h(t)+\frac18=\frac{(t-3)^2}{8(1+t)^2}\ge0`$ and $`1-h(t)=\frac{t(t+3)}{(1+t)^2}\ge0`$. Hence

```math
0\le s\le9V_*v .\qquad(3.1)
```

Since $`\nabla v=O(|x|^{-5})`$, $`\int\Delta v=0`$, and

```math
W:=\int s=V_*\int v=V_*\,\pi^2\mu^{-3}.\qquad(3.2)
```

**Lemma 4.** There is $`\Gamma\in H\cap C^\infty`$ with

```math
\int\nabla\Gamma\cdot\nabla h+\kappa\int V\Gamma h=\kappa\int sh\qquad\text{for all }h\in H .\qquad(3.3)
```

It has these properties.
(a) $`\int V\Gamma=\int s`$, that is, $`4\pi\sum_i\bar\Gamma_i/\eta_i=W`$.
(b) $`\Gamma\ge v\gt 0`$.
(c) $`\Delta\Gamma=U\Gamma`$ with $`-9m^2\le U\le m^2`$.
(d) $`|\nabla\Gamma|\le L\Gamma`$, hence $`\Gamma(x)\le\Gamma(y)e^{L|x-y|}`$ for all $`x,y`$.
(e) $`\Gamma`$ is bounded.

*Proof.* The functional $`h\mapsto\kappa\int sh`$ is bounded on $`H`$ by (2.2), because $`0\le s\le K(1+|x|)^{-4}`$ and $`(\int s|h|)^2\le\int s\int sh^2`$. The Riesz theorem in the equivalent norm of Section 2 gives $`\Gamma`$. Since $`V`$ and $`s`$ are smooth, interior elliptic regularity gives $`\Gamma\in C^\infty`$ and $`-\Delta\Gamma+\kappa V\Gamma=\kappa s`$ pointwise.

(a) Take $`h=1\in H`$ in (3.3), and use the definition of $`V`$.

(b) By Lemma 3, $`\int\nabla v\cdot\nabla h=\int(\kappa s-\kappa V_*v)h`$ for $`h\in H`$. Subtract (3.3) and take $`h=w:=(v-\Gamma)_+`$, which is in $`H`$. This gives $`\int|\nabla w|^2+\kappa\int Vw^2=\kappa\int(V-V_*)vw\le0`$. As $`V\gt 0`$, $`w=0`$.

(c) $`U=\kappa V-\kappa s/\Gamma`$. By Lemma 1 and $`s\ge0`$, $`U\le\kappa V_*=m^2`$. By (3.1) and (b), $`\kappa s/\Gamma\le9\kappa V_*v/\Gamma\le9m^2`$, and $`V\gt 0`$.

(d) Fix $`x`$ and let $`M(r)`$ be the mean of $`\Gamma`$ over the sphere of radius $`r`$ about $`x`$. By Darboux's formula $`n(r)=rM(r)`$ satisfies $`n''(r)=r\,\langle\Delta\Gamma\rangle_r\le m^2n(r)`$, with $`n(0)=0`$ and $`n'(0)=\Gamma(x)`$. Put $`b(r)=m^2n-n''\ge0`$. Then $`n(r)=\Gamma(x)\frac{\sinh mr}m-\int_0^r\frac{\sinh m(r-t)}mb(t)dt`$, so

```math
M(r)\le\Gamma(x)\,S(mr),\qquad S(t)=\frac{\sinh t}t .\qquad(3.4)
```

Let $`e`$ be a unit vector and $`R\gt 0`$. Put $`k(z)=\frac{e\cdot z}{4\pi}(|z|^{-3}-R^{-3})`$. In the sense of distributions $`\Delta k=\partial_e\delta`$ in $`B(0,R)`$, since $`\frac{e\cdot z}{4\pi|z|^3}=-\partial_e\frac1{4\pi|z|}`$ and $`-\Delta\frac1{4\pi|z|}=\delta`$. Also $`k=0`$ on $`|z|=R`$, where the outward normal derivative of $`k`$ is $`-\frac{3}{4\pi R^3}\frac{e\cdot z}{R}`$. Green's formula for $`k`$ and $`\Gamma(x+\cdot)`$ on $`B(0,R)`$ (applied outside a small ball about 0, whose radius tends to 0) gives

```math
\partial_e\Gamma(x)=\frac{3}{4\pi R^3}\int_{|z|=R}\frac{e\cdot z}R\,\Gamma(x+z)\,dS-\int_{B(0,R)}k(z)\,\Delta\Gamma(x+z)\,dz .
```

Use $`|e\cdot z|\le|z|`$, $`|\Delta\Gamma|\le9m^2\Gamma`$, and (3.4) with $`S`$ increasing. The first term is at most $`\frac3RM(R)`$. The second is at most $`9m^2\int_0^Rr(r^{-3}-R^{-3})M(r)r^2dr\le9m^2S(mR)\Gamma(x)\cdot\frac34R`$. Hence

```math
|\nabla\Gamma(x)|\le S(mR)\Big(\frac3R+\frac{27}4m^2R\Big)\Gamma(x).
```

For $`R=\frac2{3m}`$ the right side is $`9m\,S(2/3)\,\Gamma(x)\le9.7\,m\,\Gamma(x)=L\Gamma(x)`$. Integrate $`|\nabla\log\Gamma|\le L`$ along segments.

(e) By (c), $`n''\ge-9m^2n`$. In the same way $`n(r)\ge\Gamma(x)\frac{\sin3mr}{3m}`$ for $`0\le r\le\frac\pi{3m}`$, so $`M(r)\ge\frac2\pi\Gamma(x)`$ for $`r\le R_1:=\frac\pi{6m}`$. Averaging over $`B(x,R_1)`$ gives $`\Gamma(x)\le\frac{\pi}{2|B(x,R_1)|}\int_{B(x,R_1)}\Gamma`$. By Lemma 2 (with radius $`\max(1,R_1)`$) and Cauchy–Schwarz this is bounded independently of $`x`$. $`\square`$

*Remark.* Property (a) is where neutrality enters. The test function 1 is allowed because $`H`$ contains the constants. The weight that decays at infinity only satisfies $`\int V\Gamma\le\int s`$, and it cannot be paired with a potential that tends to a nonzero constant.

## 4. A Poincaré inequality with the weight

For a standard normal vector $`n\in\mathbb R^3`$ and $`t\ge0`$ put

```math
e(t):=\mathbb E\cosh(\sqrt t\,|n|)=\sum_{k\ge0}\frac{t^k}{(2k)!}\,(2k+1)!!=\sum_{k\ge0}\frac{2k+1}{2^kk!}t^k=(1+t)e^{t/2}.
```

For $`y\geq 0`$ let

```math
\tau^2(y)=2e(y)-4e(y/4)+2,\qquad p(y)=\frac1{\sqrt{1-\tau^2(y)}-\sqrt y/2},\qquad \epsilon(y)=e^{\sqrt{3y}/2}\sqrt{2e(y)-2}\;p(y),
```

as long as $`\tau^2(y)\lt 1`$ and the denominator of $`p`$ is positive. The coefficients of $`t^k`$ in $`\tau^2`$ are $`\frac{2k+1}{2^kk!}(2-4^{1-k})\ge0`$ for $`k\ge1`$, and the constant terms cancel. So $`\tau^2`$ and $`p`$ are nondecreasing, and so is $`\sqrt{(2e(y)-2)/y}`$.

**Lemma 5.** Let $`\Gamma`$ be as in Lemma 4, let $`\psi\in C^1`$ be bounded with $`\nabla\psi\in L^2`$, let $`y_i=(L\sigma_i)^2`$ and $`\varphi=\psi-\bar\psi_i`$. With the parameters fixed in Section 0 we have $`y_i\le c^2/\mathcal A\le0.09`$. In this range $`\tau^2(y_i)\le0.1441\lt 1`$ and $`\sqrt{1-\tau^2(y_i)}-\sqrt{y_i}/2\ge0.77\gt 0`$ (Section 7), so $`p(y_i)`$ and $`\epsilon(y_i)`$ are defined. Then

```math
\int g_i\Gamma\varphi^2\le p(y_i)^2\sigma_i^2\int g_i\Gamma|\nabla\psi|^2,\qquad
\Big|\int g_i\Gamma\varphi\Big|\le\epsilon(y_i)\,\sigma_i\,\bar\Gamma_i^{1/2}\Big(\int g_i\Gamma|\nabla\psi|^2\Big)^{1/2}.
```

*Proof.* Let $`\|\cdot\|`$ be the norm of $`L^2(g_idx)`$, $`h=\sqrt\Gamma\,\varphi`$ and $`a=\Gamma(r_i)^{1/2}`$. Since $`\int g_i\varphi=0`$, we have $`\int g_ih\,\Gamma^{-1/2}=0`$.
The Gaussian Poincaré inequality is $`\|h\|^2-(\int g_ih)^2\le\sigma_i^2\|\nabla h\|^2`$. (In the Hermite basis the left side is $`\sum_{\alpha\ne0}c_\alpha^2`$ and the right side is $`\sum_\alpha|\alpha|c_\alpha^2`$.)
By Lemma 4(d), $`|\nabla h|\le\sqrt\Gamma|\nabla\psi|+\frac L2|h|`$, so $`\sigma_i\|\nabla h\|\le\sigma_i\|\sqrt\Gamma\nabla\psi\|+\frac{\sqrt{y_i}}2\|h\|`$.
Also $`\int g_ih=\int g_ih(1-a\Gamma^{-1/2})`$. With $`z=x-r_i`$ and $`u=L|z|/2`$, Lemma 4(d) gives $`e^{-u}\le a\Gamma(x)^{-1/2}\le e^u`$. Hence $`(1-a\Gamma^{-1/2})^2\le(e^u-1)^2\le(e^u-1)^2+(e^{-u}-1)^2=2\cosh2u-4\cosh u+2`$. The $`g_i`$-mean of the last expression is $`\tau^2(y_i)`$, because $`z=\sigma_in`$ in law. So $`|\int g_ih|\le\tau\|h\|`$. Together,

```math
\sqrt{1-\tau^2}\,\|h\|\le\sigma_i\|\sqrt\Gamma\nabla\psi\|+\tfrac{\sqrt{y_i}}2\|h\| ,
```

which is the first claim. (All norms are finite, since $`\Gamma`$ and $`\psi`$ are bounded, and if $`\|\sqrt\Gamma\nabla\psi\|=\infty`$ there is nothing to prove.)
For the second, $`\int g_i\Gamma\varphi=\int g_i(\sqrt\Gamma-a^2\Gamma^{-1/2})h`$. Here $`|\sqrt\Gamma-a^2\Gamma^{-1/2}|=2a\,|\sinh(\frac12\log(\Gamma/a^2))|\le2a\sinh(L|z|/2)`$, and the $`g_i`$-mean of $`4\sinh^2(L|z|/2)=2\cosh(L|z|)-2`$ is $`2e(y_i)-2`$. Finally Jensen's inequality gives $`\bar\Gamma_i\ge a^2\int g_ie^{-L|z|}\ge a^2e^{-L\int g_i|z|}\ge a^2e^{-\sqrt{3y_i}}`$, so $`a\le\bar\Gamma_i^{1/2}e^{\sqrt{3y_i}/2}`$. $`\square`$

## 5. The potential

Let $`f\in\mathbb R^N`$ with $`|f_i|\le F`$, and $`q=Gf`$. Then $`\sum q_i=0`$ and $`PAPq=Pf`$, so there is $`\lambda\in\mathbb R`$ with $`\eta_iq_i+(Jq)_i+\lambda=f_i`$ for all $`i`$. Define

```math
\psi(x)=\lambda+\sum_jq_j\int\frac{g_j(y)}{|x-y|}dy .
```

$`\psi`$ is smooth and bounded. By the definition of $`J`$, $`\bar\psi_i=\lambda+(Jq)_i=f_i-\eta_iq_i`$, so

```math
q_i=\frac{f_i-\bar\psi_i}{\eta_i},\qquad-\Delta\psi=4\pi\sum_jq_jg_j .\qquad(5.1)
```

Each function $`\int g_j(y)|x-y|^{-1}dy=\mathrm{erf}(|x-r_j|/(\sqrt2\sigma_j))/|x-r_j|`$ equals $`|x-r_j|^{-1}`$ up to a term with Gaussian decay, with all derivatives. As $`\sum q_j=0`$, $`\nabla\psi=O(|x|^{-3})`$, and so $`\nabla\psi\in L^2`$. By Lemma 3,

```math
\int\nabla\psi\cdot\nabla h=4\pi\sum_j\frac{f_j-\bar\psi_j}{\eta_j}\int g_jh\qquad\text{for all }h\in H .\qquad(5.2)
```

**Lemma 6 (weighted identity).** With $`\Gamma`$ from Lemma 4 and $`D:=\int\Gamma|\nabla\psi|^2\lt \infty`$,

```math
D+\frac\kappa2\int s\psi^2+4\pi\sum_i\frac{\bar\psi_i}{\eta_i}\int g_i\Gamma\psi=\frac\kappa2\int V\Gamma\psi^2+4\pi\sum_i\frac{f_i}{\eta_i}\int g_i\Gamma\psi .
```

*Proof.* $`\Gamma`$ and $`\psi`$ are bounded with gradients in $`L^2`$. So $`\Gamma\psi\in H`$ and $`\psi^2\in H`$. Take $`h=\Gamma\psi`$ in (5.2). The left side is $`D+\int\psi\nabla\psi\cdot\nabla\Gamma=D+\frac12\int\nabla\Gamma\cdot\nabla(\psi^2)`$. By (3.3) with $`h=\psi^2`$ the last term is $`\frac\kappa2\int s\psi^2-\frac\kappa2\int V\Gamma\psi^2`$. $`\square`$

## 6. The energy estimate

Put $`Q:=4\pi\sum_i\bar\Gamma_i\bar\psi_i^2/\eta_i`$, $`E:=D+Q`$ and $`\varphi_i=\psi-\bar\psi_i`$, $`R_i=\int g_i\Gamma\varphi_i`$. So $`\int g_i\Gamma\psi=\bar\Gamma_i\bar\psi_i+R_i`$. Let $`\epsilon_*=\max_i\epsilon(y_i)\sigma_i`$, $`p_*=\max_ip(y_i)`$ and $`\delta=\epsilon_*\sqrt{V_*}`$. By Lemma 1,

```math
4\pi\sum_i\frac1{\eta_i}\int g_i\Gamma|\nabla\psi|^2=\int V\Gamma|\nabla\psi|^2\le V_*D .\qquad(6.1)
```

Drop the term $`\frac\kappa2\int s\psi^2\ge0`$ in Lemma 6. This leaves

```math
E\le-4\pi\sum_i\frac{\bar\psi_iR_i}{\eta_i}+\frac\kappa2\int V\Gamma\psi^2+4\pi\sum_i\frac{f_i}{\eta_i}(\bar\Gamma_i\bar\psi_i+R_i).
```

By Lemma 5, Cauchy–Schwarz and (6.1), the first term is at most $`\epsilon_*Q^{1/2}(V_*D)^{1/2}=\delta\sqrt{QD}\le\frac\delta2E`$.
For the second, $`\psi^2\le2\bar\psi_i^2+2\varphi_i^2`$, so it is at most $`\kappa Q+\kappa p_*^2\sigma_{\max}^2V_*D=\kappa Q+p_*^2m^2\sigma_{\max}^2D`$.
For the third, Lemma 4(a), Lemma 5 and Cauchy–Schwarz give at most $`F\sqrt W\sqrt Q+F\sqrt W\,\delta\sqrt D\le F\sqrt W\sqrt{1+\delta^2}\sqrt E`$.
With $`\beta:=\max(\kappa,p_*^2m^2\sigma_{\max}^2)`$ we get

```math
\Big(1-\frac\delta2-\beta\Big)\sqrt E\le\sqrt{1+\delta^2}\,F\sqrt W .\qquad(6.2)
```

## 7. The numbers

Each inequality with a decimal in this section is checked in interval arithmetic by `verify.py`, CLAIM 2. The arguments that reduce everything to $`\mathcal A=1`$ and $`y=c^2`$ are these.

* $`\sigma_{\max}L=c/\sqrt{\mathcal A}`$, so $`y_i\le c^2/\mathcal A\le c^2=0.09`$. There $`\tau^2\le0.1441`$, the denominator of $`p`$ is at least $`0.77`$, and $`p_*\le p(0.09)\le1.2901`$. So Lemma 5 applies to every atom.
* $`\sqrt{(2e(y)-2)/y}`$ is nondecreasing, so $`\sqrt{2e(y_i)-2}\le\frac{\sqrt{y_i}}c\sqrt{2e(c^2)-2}\le\mathcal A^{-1/2}\sqrt{2e(c^2)-2}`$. As $`\sigma_i\sqrt{V_*}\le\sqrt{\mathcal A}`$, the powers of $`\mathcal A`$ cancel, and $`\delta\le e^{\sqrt3c/2}\sqrt{2e(c^2)-2}\;p(c^2)\le0.89`$.
* $`(m\sigma_{\max})^2=\frac{(c/9.7)^2}{\mathcal A}\le(c/9.7)^2`$ and $`\kappa=\frac{m^2\sigma_{\max}^2}{\mathcal A}\le(c/9.7)^2`$. As $`p_*\le p(c^2)`$ and $`p(c^2)\ge1`$, $`\beta\le(c/9.7)^2p(c^2)^2\le0.002`$.
* Hence $`\sqrt E\le\frac{\sqrt{1+0.89^2}}{1-0.445-0.002}F\sqrt W\le2.43\,F\sqrt W`$. (The left factor in (6.2) decreases in $`\delta`$ and $`\beta`$, and the right one increases in $`\delta`$, so upper bounds for $`\delta`$ and $`\beta`$ are what is needed.)

**Conclusion.** The atom $`i_0`$ sits at the origin. By Lemma 4(b) and Jensen's inequality for the convex function $`t\mapsto(1+t)^{-2}`$,

```math
\bar\Gamma_{i_0}\ge\int g_{i_0}v\ge(1+3\mu^2\sigma_{i_0}^2)^{-2}\ge(1+2m^2\sigma_{\max}^2)^{-2}\ge1.002^{-2}.
```

Since $`\frac{4\pi}{\eta_{i_0}}\bar\Gamma_{i_0}\bar\psi_{i_0}^2\le Q\le E`$ and $`W=V_*\pi^2\mu^{-3}`$,

```math
|\bar\psi_{i_0}|\le1.002\cdot2.43\,F\Big(\frac{\eta_{i_0}V_*\pi}{4\mu^3}\Big)^{1/2}.
```

Insert $`V_*=\mathcal A\sigma_{\max}^{-2}`$ and $`\mu=\sqrt{2/3}\,\frac c{9.7}\,\sigma_{\max}^{-1}\mathcal A^{-1/2}`$. The powers combine to $`\sqrt{\eta_{i_0}\sigma_{\max}}\,\mathcal A^{1/2+3/4}`$, and

```math
|\bar\psi_{i_0}|\le F\cdot1.002\cdot2.43\sqrt{\frac\pi4}\Big(\sqrt{\tfrac23}\tfrac c{9.7}\Big)^{-3/2}\sqrt{\eta_{i_0}\sigma_{\max}}\,\mathcal A^{5/4}\le540\,F\sqrt{\eta_{i_0}\sigma_{\max}}\,\mathcal A^{5/4}.
```

By (5.1), $`|q_{i_0}|\le\frac F{\eta_{i_0}}+540F\sqrt{\sigma_{\max}/\eta_{i_0}}\,\mathcal A^{5/4}\le C(\theta)F`$. The atom $`i_0`$ was arbitrary, and neither $`\mathcal A`$ nor the numbers depend on it. The maximum of $`|(Gf)_{i_0}|`$ over $`|f_j|\le1`$ is $`\sum_j|G_{i_0j}|`$. This proves the Theorem. $`\blacksquare`$

## 8. Proof of the corollaries

**Corollary 1.** Add $`M\geq 1`$ atoms with $`\sigma=\sigma_{\min}`$ and $`\eta=\eta_{\min}`$, with all distances among them and to the given atoms at least $`T\ge r_{\min}`$. The Theorem holds for the enlarged configuration with the same $`\theta`$. Extend $`f`$, $`|f_i|\le1`$, by zero. As $`T\to\infty`$ the enlarged matrix converges to the block matrix $`\mathrm{diag}(A,\omega I_M)`$ with $`\omega=\eta_{\min}+1/(\sigma_{\min}\sqrt\pi)`$, and $`G`$ depends continuously on a positive definite matrix. So the bound $`C(\theta)`$ holds for the limit charges $`(q,p)`$. They satisfy $`Aq+\lambda\mathbf 1=f`$, $`\omega p_k+\lambda=0`$ and $`\sum q_i+\sum p_k=0`$. Thus $`\lambda\,(\mathbf 1^TA^{-1}\mathbf 1+M/\omega)=\mathbf 1^TA^{-1}f`$, and $`\lambda\to0`$ as $`M\to\infty`$. Therefore $`|(A^{-1}f)_i|\le C(\theta)`$. $`\square`$

**Corollary 2.** For $`N=2`$ with equal parameters, $`PAP`$ acts on the span of $`(1,-1)`$ as multiplication by $`\nu=\eta+J_{11}-J_{12}`$. So 
```math
G=\frac1{2\nu}\begin{pmatrix}1&-1\\-1&1\end{pmatrix}
```
 and each row sum is $`1/\nu`$. As $`r\to0`$, $`J_{12}=\mathrm{erf}(r/(2\sigma))/r\to\frac1{\sigma\sqrt\pi}=J_{11}`$. $`\square`$

**Remark (a smaller constant for dilute systems).** The Theorem and its proof hold with $`\mathcal A`$ replaced by $`\mathcal A'=\max(1,\sigma_{\max}^2\sup_xV(x))`$ for the given configuration. Lemma 1 is the only place where the formula for $`\mathcal A`$ is used, and it serves only to give $`V\le V_*=\mathcal A/\sigma_{\max}^2`$. With $`\mathcal A'`$ this inequality holds by definition. All later steps use only $`V\le V_*`$ and $`\mathcal A\ge1`$. By Lemma 1, $`\mathcal A'\le\mathcal A`$. This constant depends on the configuration through $`\sup V`$, so the uniform statement is the Theorem.

## 9. Hypotheses and what is not claimed

* Used: dimension 3, the hard core, two-sided bounds on $`\sigma_i`$, the lower bound on $`\eta_i`$. Not used: $`\eta_{\max}`$, periodicity, any lower bound on the density, connectedness, equal parameters.
* The standard facts used without proof are the Riesz theorem, interior elliptic regularity for smooth coefficients, the Poincaré inequality on balls, Darboux's formula for spherical means and Green's formula.
* The constant is far from sharp. In the tests of `verify.py` the computed norm is at most $`0.0004\,C(\theta)`$ in the structured families and at most $`0.002\,C(\theta)`$ in the random instances. The true dependence on $`\eta_{\min}`$ and $`r_{\min}`$ is not determined here.
* The numerical tests stay far below $`C(\theta)`$, so they cannot probe how good the bound is. They are finite-size data and show nothing about the limit of large $`N`$. The Theorem rests only on the written argument.
* No decay rate of $`|G_{ij}|`$ in the distance is claimed.
