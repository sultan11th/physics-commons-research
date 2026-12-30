# The sharp daily modulation factor persists in every joint limit

## 0. Statement

Fix $`0\lt s\le1`$ and put $`c=\sqrt{1-s^2}`$. The question is the case $`s=2/5`$, $`c=\sqrt{21}/5`$. Let

```math
P_\epsilon(a,b)=(\cos a,\sin a,0)+\epsilon(\cos b,c\sin b,s\sin b),
```

and call $`\{P_\epsilon(a,b)\}`$ the surface. Let $`S_m(\epsilon)`$ be the quantity of the problem, with $`n=2m-1`$. Write

```math
q_0=\frac{1+s}2,\qquad \ell=\log(1/\epsilon),\qquad \mathcal H(x)=-x\log x-(1-x)\log(1-x).
```

**Theorem 1 (upper bound, explicit).** For $`0\lt s\le1`$, $`m\ge4`$ and $`0\lt \epsilon\le e^{-24}`$,

```math
S_m(\epsilon)\le 840\sqrt m\,\epsilon^m\,(q_0+\epsilon^{1/4})^m\,e^{m\mathcal H(6/\ell)} .
```

**Theorem 2 (lower bound).** For fixed $`0\lt s\le1`$ and every sequence $`m\to\infty`$, $`\epsilon\to0`$, $`\liminf S_m(\epsilon)^{1/m}/\epsilon\ge q_0`$.

**Corollary.** Along every sequence $`m\to\infty`$, $`\epsilon\to0`$, with no relation between the rates, $`S_m(\epsilon)^{1/m}/\epsilon\to(1+s)/2`$. For $`s=2/5`$ the limit is $`7/10`$. The answer to the question is yes.

*Proof of the Corollary.* In Theorem 1 the $`m`$th root of $`840\sqrt m`$ tends to 1, $`\epsilon^{1/4}\to0`$ and $`\mathcal H(6/\ell)\to0`$. Together with Theorem 2 this is the claim. $`\square`$

Theorem 2 at $`s=2/5`$ is due to Zhang and Cui (their note, Section 9). A complete proof is given here in Section 5, so nothing below rests on that note. Theorem 1 is new. The proof uses an exact integral transform (Section 2).

Conventions. $`x=(x_1,x_2,x_3)=(\rho\cos\theta,\rho\sin\theta,z)`$, $`u=(\rho^2-1)/2`$, $`w=\rho-1+iz`$. The unit ball norm is $`\|\cdot\|`$. $`\mathbb E`$ is the mean over $`(\xi,\eta,\tau)`$ uniform on the unit sphere.

## 1. Reduction to harmonic polynomials

**Lemma 1.** $`S_m(\epsilon)`$ is the minimum of $`\max|H(P_\epsilon)|`$ over real harmonic polynomials $`H`$ of degree at most $`2m-1`$ with $`\|H\|=1`$.

*Proof.* Let $`Y=x_2-cx_3/s`$, $`Z=x_3/s`$, $`X=x_1`$. On the surface $`X=\cos a+\epsilon\cos b`$, $`Y=\sin a`$, $`Z=\epsilon\sin b`$. Put $`r=\sqrt{1-Y^2}`$ and

```math
\Omega=\{|Y|\lt 1,\ [(X-r)^2+Z^2-\epsilon^2]\,[(X+r)^2+Z^2-\epsilon^2]\lt 0\}. \tag{1.1}
```

$`\Omega`$ is open and bounded, and it is not empty (take $`Y=0`$, $`X=1`$, $`Z=0`$). Its boundary lies in the surface. At a boundary point with $`|Y|\lt 1`$ the product is zero, so $`(X\mp r,Z)=\epsilon(\cos b,\sin b)`$ for one sign, and $`\sin a=Y`$, $`\cos a=\pm r`$ gives a surface point. At a boundary point with $`|Y|=1`$ we have $`r=0`$ and $`(X^2+Z^2-\epsilon^2)^2\le0`$, which is again a surface point. So a harmonic polynomial that vanishes on the surface vanishes on $`\Omega`$, hence everywhere.

$`Q_0=\int f=0`$. For $`j\ge1`$, $`\Delta Q_j=2j(2j+1)Q_{j-1}`$. If $`Q_{j-1}\equiv0`$ and $`j\lt n`$, then $`Q_j`$ is harmonic and zero on the surface, so $`Q_j\equiv0`$. Hence $`Q_n`$ is harmonic. In $`|v-x|^{2n}=(|x|^2-2x\cdot v+|v|^2)^n`$ every term of degree above $`n`$ in $`x`$ contains the factor $`|x|^2`$. The homogeneous parts of $`Q_n`$ are harmonic. A harmonic homogeneous polynomial divisible by $`|x|^2`$ is zero, because in the inner product $`\langle A,B\rangle=A(\partial)B`$ multiplication by $`|x|^2`$ is adjoint to $`\Delta`$. So $`\deg Q_n\le n`$.

Conversely let $`H_l`$ be homogeneous harmonic of degree $`l\le n`$, and let $`\Lambda(p)=[H_l(\partial_v)\Delta_v^{n-l}p](0)`$. Since $`\Delta^{n-l}|v-x|^{2n}=\frac{(2n+1)!}{(2l+1)!}|v-x|^{2l}`$ and $`H_l(\partial)g(|v|^2)=2^lg^{(l)}(|v|^2)H_l(v)`$ for harmonic $`H_l`$, we get $`\Lambda(|v-x|^{2n})=\frac{(2n+1)!}{(2l+1)!}(-2)^l\,l!\,H_l(x)`$. For $`j\lt n`$ the same formula gives $`\Lambda(|v-x|^{2j})=0`$, because $`\Delta^{n-l}|v-x|^{2j}`$ is a multiple of $`|v-x|^{2(j-n+l)}`$ with $`j-n+l\lt l`$, or zero. Linear combinations of such $`\Lambda`$ realize any harmonic $`H`$ of degree at most $`n`$ as $`Q_n`$, with $`Q_j\equiv0`$ for $`j\lt n`$. Let $`\chi`$ be a smooth compactly supported probability density that is positive on a ball. The Gram matrix of $`\int pq\chi`$ on polynomials of degree at most $`2n`$ is positive definite, so $`\Lambda(p)=\int pq\chi`$ for a polynomial $`q`$. $`\Lambda(1)=0`$ because $`n\ge1`$. For small $`\delta\gt 0`$, $`\chi+\delta q\chi`$ and $`\chi`$ are two admissible densities with difference $`\delta q\chi`$. The ratio in $`S_m`$ does not change under scaling of $`f`$. The minimum is attained because the surface maximum is a norm on a finite-dimensional space. $`\square`$

### Cauchy data

For a polynomial $`f(x_1,x_2)`$ put $`\mathcal Of=z\,\mathbb E f(x_1+iz\xi,x_2+iz\eta)`$. As $`\mathbb E(\xi\alpha+\eta\beta)^{2j}=(\alpha^2+\beta^2)^j/(2j+1)`$ and odd powers have mean zero,

```math
\mathcal Of=\sum_j\frac{(-1)^jz^{2j+1}}{(2j+1)!}\Delta^jf .
```

So $`\mathcal Of`$ is harmonic, vanishes at $`z=0`$ and has $`z`$-derivative $`f`$ there. Put

```math
p_{kl}=e^{ik\theta}\rho^{|k|}u^l,\qquad E_{kl0}=\partial_z\mathcal Op_{kl},\qquad E_{kl1}=\mathcal Op_{kl}.
```

$`p_{kl}`$ is a polynomial of degree $`|k|+2l`$ and $`E_{klb}`$ is a harmonic polynomial of degree at most $`|k|+2l+b`$. $`E_{kl0}`$ has the data $`H=p_{kl}`$, $`\partial_zH=0`$ at $`z=0`$. $`E_{kl1}`$ has the data $`0`$, $`p_{kl}`$. A planar polynomial of degree at most $`N`$ is a combination of the $`p_{kl}`$ with $`|k|+2l\le N`$. A harmonic function near a piece of $`z=0`$ is determined by these two data. So every harmonic polynomial of degree at most $`2m-1`$ is

```math
H=\sum_{k,l,b}d_{klb}E_{klb},\qquad 2l+|k|+b\le2m-1. \tag{1.2}
```

## 2. An exact transform for one null cone

For $`|\psi|\le1`$ and $`(\rho,z)`$ in the complex polydisc $`\mathcal D=\{|\rho-1|\le\frac1{20},|z|\le\frac1{20}\}`$ put

```math
\zeta=\rho\cos\psi+iz,\qquad \mu=(\zeta^2-1)/2 .
```

**Lemma 2.** On $`|\psi|=1`$, $`1-\zeta^2=\sin^2\psi\,(1+E)`$ with $`|E|\le0.61`$. The function $`S=\sin\psi\sqrt{1+E}`$ (principal root) is analytic there, $`S^2=1-\zeta^2=-2\mu`$, $`|1/S|\le1.93`$ and $`|\mu|\le0.9`$. For $`\Phi(\mu,\varphi)`$ polynomial in $`\mu`$ and $`e^{\pm i\varphi}`$ the function

```math
T[\Phi](x)=\frac1{2\pi i}\oint_{|\psi|=1}\Phi(\mu,\theta+\psi)\,\frac{d\psi}S \tag{2.1}
```

is analytic for $`(\rho,z)\in\mathcal D`$ and harmonic in $`x`$.

*Proof.* On $`|\psi|=1`$, $`|\sin\psi|\ge2-\sinh1\ge0.8247`$, $`|\sin\psi|\le\sinh1`$, $`|\cos\psi|\le\cosh1`$. Also $`|\zeta-\cos\psi|\le(\cosh1+1)/20`$ and $`|\zeta+\cos\psi|\le2\cosh1+(\cosh1+1)/20`$. The product of the last two bounds is at most $`0.4087`$ and bounds $`|\zeta^2-\cos^2\psi|=|1-\zeta^2-\sin^2\psi|`$. With $`(2-\sinh1)^2\ge0.6802`$ this gives all the numbers. For harmonicity put $`\varphi=\theta+\psi`$. Then $`\zeta=x_1\cos\varphi+x_2\sin\varphi+ix_3`$. For fixed $`\varphi`$ an analytic function of $`\zeta`$ is harmonic in $`x`$ since $`\cos^2\varphi+\sin^2\varphi+i^2=0`$. By Cauchy's theorem the $`\varphi`$-contour can be kept fixed while $`\theta`$ varies a little. $`S`$ is a continuous root of $`1-\zeta^2`$, hence locally an analytic function of $`\zeta`$. So we may differentiate under the integral. $`\square`$

**Lemma 3 (segment formula).** Let $`(\rho,z)\in\mathcal D`$ with $`|w/(2\rho)|\lt 1/16`$. For $`\sigma\in[-1,1]`$ put $`t=1-\sigma^2`$ and $`\psi_\sigma=2\arcsin(\sigma\sqrt{w/(2\rho)})`$. Then

```math
T[\Phi]=\frac1\pi\int_{-1}^1\frac{\Phi\big(tw+\tfrac12t^2w^2,\ \theta+\psi_\sigma\big)}{\sqrt\rho\,\cos(\psi_\sigma/2)\sqrt{1+tw/2}}\ \frac{d\sigma}{\sqrt{1-\sigma^2}} . \tag{2.2}
```

*Proof.* By continuity let $`w\ne0`$ and put $`\kappa=\sqrt{w/(2\rho)}`$, so $`|\kappa|\lt 1/4`$. The map $`\psi\mapsto\sigma=\sin(\psi/2)/\kappa`$ is injective and analytic on $`|\psi|\le1`$. Its image contains $`[-1,1]`$, because $`|\psi_\sigma|=2|\arcsin(\sigma\kappa)|\le2\arcsin(1/4)\lt 1`$ (the Taylor coefficients of $`\arcsin`$ are nonnegative). We compute $`\zeta-1=w-\rho(1-\cos\psi)=w-2\rho\kappa^2\sigma^2=w(1-\sigma^2)=tw`$. Hence $`\mu=tw+t^2w^2/2`$ and

```math
1-\zeta^2=-tw(2+tw)=4\rho\kappa^2(\sigma^2-1)(1+tw/2).
```

In $`|\psi|\le1`$ we have $`|\cos\psi-1|\le\cosh1-1`$, so $`1+tw/2=(1+\zeta)/2`$ has positive real part. Therefore $`S=2\kappa\sqrt\rho\,(\sigma^2-1)^{1/2}\sqrt{1+tw/2}`$ with $`(\sigma^2-1)^{1/2}\sim\sigma`$ at infinity. The squares agree, and the sign is right as $`w\to0`$, $`\rho\to1`$, where both sides tend to $`2\sin(\psi/2)\cos(\psi/2)=\sin\psi`$ (there $`\kappa^2(\sigma^2-1)=\sin^2(\psi/2)-\kappa^2`$ and $`1+tw/2\to(1+\cos\psi)/2=\cos^2(\psi/2)`$). Finally $`d\psi=2\kappa\,d\sigma/\cos(\psi/2)`$. So the integrand of (2.1) becomes $`g(\sigma)(\sigma^2-1)^{-1/2}d\sigma`$ with $`g=\Phi/(\sqrt\rho\cos(\psi/2)\sqrt{1+tw/2})`$, which is analytic inside the contour. Collapsing the contour onto the cut $`[-1,1]`$ gives $`\frac1{2\pi i}\oint g(\sigma)(\sigma^2-1)^{-1/2}d\sigma=\frac1\pi\int_{-1}^1g(\sigma)(1-\sigma^2)^{-1/2}d\sigma`$. $`\square`$

The density $`\frac1\pi(1-\sigma^2)^{-1/2}`$ has integral 1. So (2.2) bounds $`T[\Phi]`$ by the supremum of $`\Phi`$ over the segment from $`0`$ to $`w`$ (slightly bent) and over angles within $`O(\sqrt{|w|})`$ of $`\theta`$, with no loss that depends on $`m`$. This is what makes the bound uniform.

**Lemma 4.** Let $`g_m=\frac{2m-1}2\binom{m-3/2}{m-1}`$. At real points $`\operatorname{Im}T[\mu^m]=g_m\,\mathcal O[u^{m-1}]`$. This is a harmonic polynomial of degree $`2m-1`$. Its value at the pole $`(0,0,1)`$ has modulus at least $`1/(4\sqrt m)`$.

*Proof.* $`T[\mu^m]`$ does not depend on $`\theta`$. Complex conjugation at real points sends $`T[\mu^m](\rho,z)`$ to $`T[\mu^m](\rho,-z)`$. So the imaginary part is $`J=(T[\mu^m](\rho,z)-T[\mu^m](\rho,-z))/(2i)`$. It vanishes at $`z=0`$, and $`\partial_zJ=-i\,\partial_zT[\mu^m]`$ there. Since $`\mu^m/S=(-\frac12)^mS^{2m-1}`$ and $`S\partial_zS=-i\zeta`$, at $`z=0`$ with $`y=\rho\sin\psi`$, $`dy=\rho\cos\psi\,d\psi`$, $`S^2=y^2-2u`$,

```math
\partial_zJ=-(2m-1)(-\tfrac12)^m\frac1{2\pi i}\oint(y^2-2u)^{m-3/2}dy=-(2m-1)(-\tfrac12)^m\binom{m-3/2}{m-1}(-2u)^{m-1}=g_mu^{m-1}.
```

The middle step takes the coefficient of $`y^{-1}`$ in the expansion at large $`y`$. This is allowed since $`(y^2-2u)^{m-3/2}\sim y^{2m-3}`$ is analytic outside a neighbourhood of the segment between the two branch points when $`u`$ is small, and both sides are analytic in $`u`$. Equal Cauchy data give the identity.

At the pole, $`\mathcal O[u^{m-1}]=(-\frac12)^{m-1}\int_0^1(2-\tau^2)^{m-1}d\tau`$. The integral is at least $`\int_0^{1/\sqrt m}\ge m^{-1/2}2^{m-1}(1-\frac1{2m})^{m-1}\ge2^{m-1}/(2\sqrt m)`$ by Bernoulli's inequality. Finally $`g_1=\frac12`$ and $`g_{m+1}/g_m=\frac{2m+1}{2m-1}\cdot\frac{m-1/2}m=\frac{2m+1}{2m}\gt 1`$, so $`g_m\ge\frac12`$. $`\square`$

## 3. The function that is kept and the function that is removed

Let $`L(\varphi)=\frac14(c+is\sin\varphi)^2`$. Let $`R_n(\omega,L)=\alpha^n+\beta^n`$, where $`\alpha+\beta=\omega`$, $`\alpha\beta=L`$. This is a polynomial, $`R_0=2`$, $`R_1=\omega`$, $`R_n=\omega R_{n-1}-LR_{n-2}`$. The binomial theorem gives

```math
\omega^m=\sum_{0\le r\le m/2}{}^{\!\!*}\binom mrL^rR_{m-2r}(\omega,L), \tag{3.1}
```

where the star means that the term $`r=m/2`$, if present, has weight $`\frac12`$. For an integer $`1\le r_0\le m/2`$ let $`q(\omega,\varphi)`$ be the part of (3.1) with $`r\ge r_0`$, and let $`\omega^m-q`$ be the part with $`r\lt r_0`$.

**Lemma 5.** $`q(\omega,\varphi)=\sum q_{jk}\,\omega^je^{ik\varphi}`$ with $`0\le j\le m-2r_0`$, $`|k|\le m-j`$ and $`\sum|q_{jk}|\le2\cdot2^m`$.

*Proof.* $`R_n`$ is a combination of $`\omega^{n-2p}L^p`$, $`0\le p\le n/2`$. So $`q`$ contains the products $`\omega^jL^{r+p}`$ with $`j=m-2r-2p\le m-2r_0`$. $`L`$ has frequencies at most 2, so $`|k|\le2(r+p)=m-j`$. The Fourier coefficients of $`c+is\sin\varphi`$ have absolute sum $`c+s\le\sqrt2`$, so those of $`L`$ have absolute sum at most $`\frac12`$. By the recurrence, the absolute coefficient sum of $`R_n`$ with $`L`$ replaced by this sum is at most $`X^n+X'^n\le2X^n`$, where $`X=(1+\sqrt3)/2`$ and $`X'=(1-\sqrt3)/2`$ are the roots of $`X^2=X+\frac12`$. So $`\sum|q_{jk}|\le2\sum_r\binom mr2^{-r}X^{m-2r}\le2(X+\frac1{2X})^m=2\cdot3^{m/2}\le2\cdot2^m`$. $`\square`$

**Lemma 6.** Let $`0\lt \epsilon\le e^{-24}`$, $`x=P_\epsilon(a,b)`$ and

```math
W=\cos a\cos b+(c\sin a+is)\sin b .
```

Then $`|T[(\omega^m-q)](x)|\le2.002\,(q_0+\epsilon^{1/4})^m\sum_{r\lt r_0}\binom mr`$, where $`\omega=\mu/\epsilon`$.

*Proof.* Let $`A=\frac12(\cos a+s-ic\sin a)`$ and $`B=\frac12(\cos a-s+ic\sin a)`$. Then $`W=Ae^{ib}+Be^{-ib}`$, and $`AB=\frac14(\cos^2a-(s-ic\sin a)^2)=\frac14(c+is\sin a)^2=L(a)`$. Also $`4|A|^2=(\cos a+s)^2+c^2\sin^2a=(1+s\cos a)^2`$, and in the same way $`2|B|=1-s\cos a`$. So $`\max(|A|,|B|)\le q_0`$ and $`|W|\le|A|+|B|=1`$.

(i) *Inside the ellipse.* For $`t\in[0,1]`$ let $`\alpha,\beta`$ have sum $`tW`$ and product $`L(a)`$. The curve $`b\mapsto W`$ is an ellipse centered at 0, possibly degenerate, and $`tW`$ lies in its convex hull. On the curve $`|R_n(W,L(a))|=|A^ne^{inb}+B^ne^{-inb}|\le2q_0^n`$. By the maximum principle (for a degenerate ellipse $`tW`$ is on the curve itself) $`|\alpha^n+\beta^n|\le2q_0^n`$ for all $`n`$. Since $`\limsup_n|\alpha^n+\beta^n|^{1/n}=\max(|\alpha|,|\beta|)`$, both roots have modulus at most $`q_0`$.

(ii) *Size of the shifts.* $`\rho-1\in[-\epsilon,\epsilon]`$, because the horizontal displacement has length at most $`\epsilon`$. Also $`\rho^2-1=2\epsilon\operatorname{Re}W+\epsilon^2(\cos^2b+c^2\sin^2b)`$. From $`\rho-1=\frac{\rho^2-1}2-\frac{(\rho-1)^2}2`$ we get $`|w-\epsilon W|\le\epsilon^2`$. So $`|w|\le\epsilon+\epsilon^2`$, and in (2.2) $`|\omega-tW|\le\epsilon+\frac{(1+\epsilon)^2}2\epsilon\le1.6\,\epsilon\le2\epsilon`$. Next $`|w/(2\rho)|\le0.51\epsilon`$, so $`|\psi_\sigma|\le2\cdot1.01\sqrt{0.51\epsilon}\le1.5\sqrt\epsilon`$. As $`|\theta-a|\le1.01\epsilon`$, the angle $`\varphi=\theta+\psi_\sigma`$ satisfies $`|\varphi-a|\le1.6\sqrt\epsilon`$. Then $`|\sin\varphi-\sin a|\le1.61\sqrt\epsilon`$ and

```math
|L(\varphi)-L(a)|=\tfrac s4|\sin\varphi-\sin a|\,|2c+is(\sin\varphi+\sin a)|\le\tfrac14\cdot1.61\cdot2.02\sqrt\epsilon\le0.83\sqrt\epsilon .
```

(iii) *Perturbed roots.* Let $`\alpha',\beta'`$ have sum $`\omega`$ and product $`L(\varphi)`$. Since $`|\omega|\le1.01`$ and $`|L(\varphi)|\le0.256`$, their moduli are at most $`1.25`$. With $`\alpha,\beta`$ from (i),

```math
(\alpha'-\alpha)(\alpha'-\beta)=\alpha'^2-tW\alpha'+L(a)=(\omega-tW)\alpha'+L(a)-L(\varphi).
```

The right side has modulus at most $`2.5\epsilon+0.83\sqrt\epsilon\le\sqrt\epsilon`$. So $`\alpha'`$ is within $`\epsilon^{1/4}`$ of $`\alpha`$ or $`\beta`$, and $`|\alpha'|\le q_0+\epsilon^{1/4}`$. The same holds for $`\beta'`$.

(iv) *Conclusion.* In (2.2) every value of $`\omega^m-q`$ is $`\sum_{r\lt r_0}\binom mr(\alpha'\beta')^r(\alpha'^{m-2r}+\beta'^{m-2r})`$, of modulus at most $`2(q_0+\epsilon^{1/4})^m\sum_{r\lt r_0}\binom mr`$. (If $`r_0\le m/2`$ the starred term is not in this sum.) The factor $`1/(\sqrt\rho\cos(\psi_\sigma/2)\sqrt{1+tw/2})`$ has modulus at most $`(1-\epsilon)^{-3/2}\le1.001`$. $`\square`$

## 4. Proof of Theorem 1

Let $`m\ge4`$, $`\epsilon\le e^{-24}`$ and $`r_0=\lceil6m/\ell\rceil`$. Then $`1\le r_0\le m/4+1\le m/2`$ and

```math
\epsilon^{r_0}\le e^{-6m}. \tag{4.1}
```

**Step 1. Cauchy data of the removed part.** Let $`I_{jk}=T[\mu^je^{ik\varphi}]=e^{ik\theta}I^{jk}(\rho,z)`$. By Lemma 2, $`|I^{jk}|\le1.93\,e^{|k|}\le2e^{|k|}`$ on $`\mathcal D`$. By Cauchy's estimate in $`z`$, $`|\partial_zI^{jk}(\rho,0)|\le40e^{|k|}`$ for $`|\rho-1|\le\frac1{20}`$. If $`|u|\le\frac1{25}`$, then $`\rho=\sqrt{1+2u}`$ satisfies $`|\rho-1|\le\frac{0.08}{1+\sqrt{0.92}}\lt \frac1{20}`$ and $`|\rho|^{-1}\le0.92^{-1/2}`$, and $`e\cdot0.92^{-1/2}\lt 3`$. So

```math
I^{jk}(\rho,0)=\rho^{|k|}\sum_l\phi_lu^l,\quad|\phi_l|\le2\cdot3^{|k|}25^l,\qquad \partial_zI^{jk}(\rho,0)=\rho^{|k|}\sum_l\gamma_lu^l,\quad|\gamma_l|\le40\cdot3^{|k|}25^l. \tag{4.2}
```

By (2.2), $`I^{jk}=O(|w|^j)`$ near $`(\rho,z)=(1,0)`$. $`I^{jk}`$ is analytic, so its Taylor coefficients of total order below $`j`$ vanish. Hence $`\phi_l=0`$ for $`l\lt j`$ and $`\gamma_l=0`$ for $`l\lt j-1`$.

**Step 2. Size of $`E_{klb}`$ near the surface.** At a surface point $`|u|\le\epsilon+\epsilon^2/2`$. For $`|z'|\le2\epsilon`$ (complex) the arguments of $`p_{kl}`$ in $`\mathcal Op_{kl}(x_1,x_2,z')`$ satisfy $`|\tilde x_1\pm i\tilde x_2|\le1+\epsilon+2\epsilon\le2`$ and

```math
\tilde u=u+iz'(x_1\xi+x_2\eta)-\tfrac12z'^2(\xi^2+\eta^2),\qquad|\tilde u|\le3\epsilon+O(\epsilon^2)\le4\epsilon,
```

where the omitted terms are at most $`4.5\epsilon^2`$. So $`|E_{kl1}|\le\epsilon2^{|k|}(4\epsilon)^l`$ on the surface, where $`|z|\le\epsilon`$. Cauchy's estimate on a circle of radius $`\epsilon`$ about $`z`$ gives $`|E_{kl0}|\le2\cdot2^{|k|}(4\epsilon)^l`$.

*The series represents $`I_{jk}`$.* Let $`G`$ be the set of real points with $`|u|\lt 2\epsilon`$ and $`|z|\lt 2\epsilon`$. It is open and connected (a product of two intervals and the circle of angles $`\theta`$). It contains the surface, because $`|u|\le\epsilon+\epsilon^2/2`$ and $`|z|\le\epsilon`$ there, and it contains the piece $`|u|\lt 2\epsilon`$ of the plane $`z=0`$. On $`G`$ and for complex $`|z'|\le3\epsilon`$ the same computation gives $`|\tilde x_1\pm i\tilde x_2|\le2`$ and $`|\tilde u|\le2\epsilon+3\epsilon(1+2\epsilon)+4.5\epsilon^2\le6\epsilon`$. So $`|E_{kl1}|\le2\epsilon2^{|k|}(6\epsilon)^l`$ and, by Cauchy's estimate with radius $`\epsilon`$, $`|E_{kl0}|\le3\cdot2^{|k|}(6\epsilon)^l`$ on $`G`$. By (4.2) the terms of $`\sum_l(\phi_lE_{kl0}+\gamma_lE_{kl1})`$ are bounded on $`G`$ by a constant (depending on $`k`$) times $`(150\epsilon)^l`$, and $`150\epsilon\lt 1`$. The series converges uniformly on $`G`$, so its sum is harmonic there and may be differentiated term by term. At $`z=0`$ it has the Cauchy data of $`I_{jk}`$, which is also harmonic on $`G`$. So the two functions agree near the piece of $`z=0`$, and by real analyticity on the connected set $`G`$, in particular on the surface.

**Step 3. The polynomial.** Define at real points

```math
p=\epsilon^{-m}\operatorname{Im}T[\mu^m]-\operatorname{Im}\sum_{j,k}q_{jk}\epsilon^{-j}\Big(\sum_{2l+|k|\le2m-1}\phi^{jk}_lE_{kl0}+\sum_{2l+|k|\le2m-2}\gamma^{jk}_lE_{kl1}\Big). \tag{4.3}
```

By Lemma 4 and Section 1, $`p`$ is a real harmonic polynomial of degree at most $`2m-1`$. By Step 2, on the surface

```math
p=\operatorname{Im}T[\omega^m-q]+\operatorname{Im}(\text{discarded terms}). \tag{4.4}
```

**Step 4. The discarded terms.** Fix $`j\le m-2r_0`$ and $`|k|\le m-j`$. In the first family the discarded $`l`$ satisfy $`l\ge l_1=\lceil m-|k|/2\rceil`$. So $`l-j\ge\frac{m-j}2\ge r_0`$. By (4.2) and Step 2 their sum is at most

```math
\epsilon^{-j}\,4\cdot6^{|k|}\sum_{l\ge l_1}(100\epsilon)^l\le4.04\cdot6^{|k|}100^{l_1}\epsilon^{l_1-j}\le40.4\cdot100^m\epsilon^{r_0},
```

since $`l_1\le m-\frac{|k|}2+\frac12`$ and $`6^{|k|}100^{-|k|/2}\le1`$. In the second family $`l\ge l_1'=\lceil m-\frac12-\frac{|k|}2\rceil`$, so $`l+1-j\ge\frac{m-j+1}2\ge r_0`$, and $`l_1'\le m-|k|/2`$. The sum is at most $`\epsilon^{1-j}\,40\cdot6^{|k|}\sum_{l\ge l_1'}(100\epsilon)^l\le40.4\cdot100^m\epsilon^{r_0}`$. With $`\sum|q_{jk}|\le2\cdot2^m`$ all discarded terms together are at most

```math
164\cdot200^m\,\epsilon^{r_0}. \tag{4.5}
```

**Step 5. The pole.** For $`k\ne0`$, $`E_{klb}`$ vanishes on the axis, since a rotation by $`\gamma`$ multiplies it by $`e^{ik\gamma}`$. At the pole and for $`k=0`$, $`\tilde u=-\frac12(1+\xi^2+\eta^2)`$ has modulus at most 1, so $`|E_{0l1}|\le1`$. Moreover $`E_{0l0}=\mathbb E\tilde u^l+z\,\mathbb E\,l\tilde u^{l-1}\partial_z\tilde u`$ with $`|\partial_z\tilde u|=\xi^2+\eta^2\le1`$, so $`|E_{0l0}|\le1+l`$. In (4.3) only $`l\le m-1`$ occurs for $`k=0`$. So the removed part at the pole is at most

```math
2\cdot2^m\epsilon^{-(m-2r_0)}\sum_{l\le m-1}(2l+42)25^l\le2\cdot2^m\epsilon^{-(m-2r_0)}\frac{(2m+40)25^m}{24}\le m\,50^m\epsilon^{2r_0}\epsilon^{-m}\le m(50e^{-12})^m\epsilon^{-m},
```

by $`2m+40\le12m`$ and (4.1). By Lemma 4 the first term of (4.3) has modulus at least $`\epsilon^{-m}/(4\sqrt m)`$ at the pole. The ratio $`4m^{3/2}(50e^{-12})^m`$ decreases for $`m\ge4`$ and is below $`0.01`$. So $`\|p\|\ge\epsilon^{-m}/(5\sqrt m)`$.

**Step 6. Conclusion.** By Lemma 1, (4.4), Lemma 6 and (4.5),

```math
S_m(\epsilon)\le5\sqrt m\,\epsilon^m\Big[2.002\,(q_0+\epsilon^{1/4})^m\sum_{r\lt r_0}\binom mr+164\cdot200^m\epsilon^{r_0}\Big]. \tag{4.6}
```

By (4.1), $`200^m\epsilon^{r_0}\le(200e^{-6})^m\le2^{-m}\le q_0^m`$. The integers $`r\lt r_0`$ satisfy $`r\le6m/\ell\le m/4`$, so $`1\le\sum_{r\lt r_0}\binom mr\le e^{m\mathcal H(6/\ell)}`$ by the standard entropy bound (for $`x\le\frac12`$, $`\sum_{r\le xm}\binom mr\le e^{m\mathcal H(x)}`$, from $`1\ge\sum_{r\le xm}\binom mrx^r(1-x)^{m-r}`$ and $`x^r(1-x)^{m-r}\ge e^{-m\mathcal H(x)}`$ for $`r\le xm`$). Since $`5(2.002+164)\le840`$, Theorem 1 follows. $`\square`$

*Remark.* The bound (4.6) holds for every integer $`1\le r_0\le m/2`$ with $`\epsilon^{r_0}\le e^{-6m}`$. When $`6m\le\ell`$ one can take $`r_0=1`$, and the binomial sum is 1.

*Why the uniformity needs this.* $`\omega^m`$ alone gives the pattern $`W^m`$ with $`\max|W|=1`$. Removing everything with $`r\ge1`$ gives the constant $`q_0`$, but its cut costs $`C^m\epsilon`$, which is too much if $`m\gg\ell`$. Removing only $`r\ge r_0`$ makes the cut cost $`C^m\epsilon^{r_0}`$ and the kept part grows only by $`e^{m\mathcal H(6/\ell)}`$.

## 5. Proof of Theorem 2

The structure follows Section 9 of the note of Zhang and Cui. We work with explicit index ranges instead of subsequences, and for all $`0\lt s\le1`$.

Fix $`s`$. Consider a sequence $`m\to\infty`$, $`\epsilon\to0`$. Put $`r_1=\lceil m/\sqrt\ell\,\rceil`$. Then $`r_1/m\to0`$ and $`C^m\epsilon^{r_1}\le(Ce^{-\sqrt\ell})^m`$ has $`m`$th root tending to zero for each constant $`C`$. We call such quantities negligible. $`e^{o(m)}`$ denotes factors whose $`m`$th root tends to 1, uniformly in all other variables. $`C`$ denotes constants that depend only on $`s`$ and on the parameters $`d,h,R`$ fixed below. They may change from line to line.

Let $`H`$ be a real harmonic polynomial of degree at most $`2m-1`$ with $`|H|\le1`$ on the surface. We show

```math
\limsup\,\big(\epsilon^m\|H\|\big)^{1/m}\le1/q_0 \tag{5.1}
```

for every choice of such $`H=H_{m,\epsilon}`$. By Lemma 1 this is Theorem 2.

### 5.1 A long tube

Let $`\mathcal E=\{X+iZ:X^2+Z^2/s^2\le1\}`$. For an angle $`a`$ let $`e_r,e_t,e_z`$ be the radial, tangential and vertical unit vectors at $`(\cos a,\sin a,0)`$, and

```math
U(X,Z,Y)=H\big(e_r+\epsilon(Xe_r+Ze_z+Ye_t)\big).
```

**Lemma 7.** For each $`d\in(0,\frac18)`$ there is $`h\in(0,\frac12)`$ such that for all small $`\epsilon`$ and $`|a|\le h`$: $`|U|\le1`$ if $`X+iZ\in(1-d)\mathcal E`$ and $`|Y|\le\mathcal L:=h/\sqrt\epsilon`$.

*Proof.* In the skew coordinates of Lemma 1 the point has first coordinate $`\cos a(1+\epsilon X)-\epsilon Y\sin a`$, second coordinate $`\sin a+\nu`$ with $`\nu=\epsilon(X\sin a+Y\cos a-cZ/s)`$, and third coordinate $`\epsilon Z/s`$. Here $`|\nu|\le C'(\epsilon+h\sqrt\epsilon)`$ with $`C'`$ depending on $`s`$ only. Taylor's formula gives $`\sqrt{1-(\sin a+\nu)^2}=\cos a-\nu\tan a+O(\nu^2)`$. So the first coordinate minus this root, divided by $`\epsilon`$, is

```math
\frac X{\cos a}-\frac csZ\tan a+O(\epsilon+h^2),
```

because $`X\cos a+X\sin a\tan a=X/\cos a`$ and the terms with $`Y`$ cancel. This differs from $`X`$ by at most $`C'(h+\epsilon)`$. For $`h`$ small, and then $`\epsilon`$ small, the sum of its square and $`(Z/s)^2`$ is below 1. The distance to the other circle center is above $`\epsilon`$. So the point lies in $`\Omega`$ of (1.1), and $`|H|\le1`$ on $`\Omega`$ by the maximum principle. $`\square`$

### 5.2 Rough bounds

For $`b\in\{0,1\}`$ let $`h_{ib}(a)`$ be the coefficient of $`\varrho^iz^b`$ in $`H((1+\varrho)\cos a,(1+\varrho)\sin a,z)`$.

**Lemma 8.** Let $`g(a)`$ be a trigonometric polynomial of degree at most $`N\ge1`$ with $`|g|\le1`$ on $`|a|\le h`$. Then $`|g|\le(\pi e/h)^{2N}`$ for all real $`a`$.

*Proof.* $`e^{iNa}g`$ is an ordinary polynomial of degree at most $`2N`$ in $`e^{ia}`$. Interpolate at the $`2N+1`$ angles $`a_j=-h+jh/N`$. The nodes satisfy $`|e^{ia_j}-e^{ia_l}|\ge\frac2\pi\frac hN|j-l|`$, and distances on the circle are at most 2. The sum of the moduli of the Lagrange polynomials is at most $`2^{2N}(\frac{\pi N}{2h})^{2N}\sum_j\frac1{j!(2N-j)!}=(\frac{2\pi N}h)^{2N}\frac1{(2N)!}\le(\frac{\pi e}h)^{2N}`$, by $`(2N)!\ge(2N/e)^{2N}`$. $`\square`$

**Lemma 9.** $`|h_{ib}(a)|\le C^m\epsilon^{-i-b}`$ for all real $`a`$ and $`i+b\le m`$. In (1.2), $`|d_{klb}|\le C^m\epsilon^{-l-b}`$. Moreover $`|H(x)|\le C^m\epsilon^{-m}`$ for complex $`x`$ with $`|x_1|,|x_2|,|x_3|\le2`$.

*Proof.* By Lemma 7 with a fixed $`d`$, for $`|a|\le h`$ the ball of radius $`s\epsilon/2`$ about $`e_r`$ lies in $`\Omega`$ for small $`\epsilon`$. We use the following bound. If $`f`$ is harmonic and $`|f|\le1`$ in an open ball of radius $`r`$, then $`|\partial_{v_1}\cdots\partial_{v_n}f|\le(3n/r)^n`$ at the center for all unit vectors $`v_1,\dots,v_n`$. For $`n=1`$, $`\partial_vf`$ is harmonic, so by the mean value property and the divergence theorem on a ball $`B`$ of radius $`r'\lt r`$ with outer normal $`\nu`$, $`|\partial_vf|=\frac3{4\pi r'^3}|\int_{\partial B}f\,v\cdot\nu\,dA|\le\frac3{r'}`$, and $`r'\to r`$. For general $`n`$ we show by induction on $`\kappa`$ that derivatives of order $`\kappa`$ are at most $`(3n/r)^\kappa`$ in the concentric open ball of radius $`r(1-\kappa/n)`$ (at the center for $`\kappa=n`$). Around each point of that set there is a ball of radius $`r/n`$ in which the derivatives of order $`\kappa-1`$ are bounded by $`(3n/r)^{\kappa-1}`$, and the case $`n=1`$, scaled, gives one more factor $`3n/r`$. Division by $`i!`$, with $`n=i+b`$ and $`b\le1`$, gives $`C^m\epsilon^{-i-b}`$ for $`|a|\le h`$. $`h_{ib}`$ is a trigonometric polynomial of degree at most $`2m-1`$. Lemma 8 gives the first claim.

In (1.2) we have $`l\le m-1`$, so $`l+b\le m`$. Let $`\hat h_{kib}`$ be the $`k`$th Fourier coefficient of $`h_{ib}`$. By the Cauchy data of the $`E_{klb}`$,

```math
\rho^{|k|}\sum_ld_{klb}u^l=\sum_i\hat h_{kib}\varrho^i,\qquad\varrho=\rho-1=\sqrt{1+2u}-1=\frac{2u}{1+\sqrt{1+2u}},
```

```math
d_{klb}=\sum_{i\le l}\hat h_{kib}\,c_{kil},\qquad c_{kil}=[u^l]\,\varrho^i(1+2u)^{-|k|/2}=[u^{l-i}]\Big(\frac2{1+\sqrt{1+2u}}\Big)^i(1+2u)^{-|k|/2}. \tag{5.2}
```

Cauchy's estimate on $`|u|=\frac14`$ gives $`|c_{kil}|\le C^m`$. This proves the second claim. For complex $`|x_j|\le3`$ the arguments in $`\mathcal O`$ are bounded, so $`|\mathcal Op_{kl}|\le C^m`$, and Cauchy's estimate in $`x_3`$ gives $`|E_{klb}|\le C^m`$ for $`|x_j|\le2`$. As $`\epsilon^{-l-b}\le\epsilon^{-m}`$ and there are at most $`Cm^2`$ terms, the third claim follows. $`\square`$

### 5.3 The planar harmonic part

Fix $`d`$, $`h`$ from Lemma 7, $`R\ge3`$ and $`|a|\le h`$. Put $`w=X+iZ`$, $`v=X-iZ`$ (new letters for this section) and treat $`w,v`$ as independent. Then $`4\partial_w\partial_vU=-\partial_Y^2U`$. Let

```math
V(w,v,Y)=U(w,0,Y)+U(0,v,Y)-U(0,0,Y).
```

**Lemma 10.** With finite sums,

```math
V=U+\sum_{j\ge1}\frac{(wv/4)^j}{j!(j-1)!}\int_0^1[t(1-t)]^{j-1}(\partial_Y^{2j}U)(tw,tv,Y)\,dt, \tag{5.3}
```

```math
U=V+\sum_{j\ge1}\frac{(-wv/4)^j}{j!(j-1)!}\int_0^1(1-t)^{j-1}(\partial_Y^{2j}V)(tw,tv,Y)\,dt. \tag{5.4}
```

*Proof.* In (5.3) replace $`\partial_Y^{2j}U`$ by $`(-4\partial_w\partial_v)^jU`$. On a monomial $`w^pv^{q}`$ the $`j`$th term acts as multiplication by

```math
\frac{(-1)^j}{j!(j-1)!}\frac{p!\,q!}{(p-j)!(q-j)!}\frac{(p+q-j-1)!(j-1)!}{(p+q-1)!}=(-1)^j\frac{\binom pj\binom qj}{\binom{p+q-1}j}.
```

For $`p,q\ge1`$ the sum over $`j\ge0`$ is zero. Indeed $`\binom pj/\binom{p+q-1}j`$ is the probability that a uniform $`p`$-subset of $`p+q-1`$ objects contains $`j`$ given objects. By inclusion and exclusion the sum is the probability that the subset misses $`q`$ given objects, and only $`p-1`$ objects remain. For $`p=0`$ or $`q=0`$ only $`j=0`$ contributes. This is (5.3).

For (5.4), $`V`$ contains only pure powers of $`w`$ or $`v`$. From $`w^pf(Y)`$ the $`j`$th term gives $`\frac{(-1)^jp!}{4^jj!(p+j)!}w^{p+j}v^jf^{(2j)}(Y)`$. Applying $`4\partial_w\partial_v`$ to the $`j`$th term gives minus the $`Y`$-derivative of second order of the term $`j-1`$. So the right side of (5.4) solves $`4\partial_w\partial_v(\cdot)=-\partial_Y^2(\cdot)`$ and agrees with $`U`$ on $`v=0`$ and on $`w=0`$. The difference $`D`$ of the two sides solves the same equation and vanishes for $`w=0`$ and for $`v=0`$. Suppose $`D\ne0`$, and let $`D_0`$ be the part of lowest total degree in $`(w,v)`$. It is a sum of terms $`w^pv^qf_{pq}(Y)`$ with $`p,q\ge1`$. All terms of $`\partial_Y^2D`$ have at least that degree in $`(w,v)`$, so $`\partial_w\partial_vD_0=0`$. But $`\partial_w\partial_v`$ sends these monomials to nonzero multiples of different monomials. So $`D_0=0`$, a contradiction. $`\square`$

**Lemma 11.** Let $`g(Y)`$ be a polynomial of degree at most $`2m`$ with $`|g|\le B`$ on $`[-\mathcal L',\mathcal L']`$, where $`\mathcal L'\in\{\mathcal L,\mathcal L/2\}`$. Then for real $`|Y|\le\mathcal L'/2`$ and all $`n`$, $`|g^{(n)}(Y)|\le n!\,\mathcal L'^{-n/2}\,B\,e^{o(m)}`$.

*Proof.* By the Bernstein-Walsh inequality $`|g(Y)|\le B\exp(2m|\operatorname{Im}\arccos(Y/\mathcal L')|)`$ for complex $`Y`$. Within distance $`\sqrt{\mathcal L'}`$ of $`[-\mathcal L'/2,\mathcal L'/2]`$ the imaginary part is at most $`C\mathcal L'^{-1/2}`$, because $`\arccos`$ is real on $`(-1,1)`$ and has bounded derivative near $`[-\frac12,\frac12]`$. As $`\mathcal L'\to\infty`$ this is $`Be^{o(m)}`$. Cauchy's estimate with radius $`\sqrt{\mathcal L'}`$ finishes the proof. $`\square`$

**Bound for $`V`$ on the ellipse.** Let $`w\in(1-d)\mathcal E`$, $`v=\bar w`$, $`|Y|\le\mathcal L/2`$. The points $`tw`$ stay in $`(1-d)\mathcal E`$. By Lemmas 7, 10 and 11 the $`j`$th term of (5.3) is at most

```math
\frac{|w|^{2j}}{4^jj!(j-1)!}\cdot\frac{(j-1)!^2}{(2j-1)!}\cdot(2j)!\,\mathcal L^{-j}e^{o(m)}=2\,(|w|^2/4)^j\mathcal L^{-j}e^{o(m)} .
```

So $`|V|\le e^{o(m)}`$.

**One holomorphic part.** For real $`Y`$, $`V=P(w)+\bar P(v)`$ with $`P(w)=U(w,0,Y)-\frac12U(0,0,Y)`$, where $`\bar P`$ has conjugate coefficients. This holds because $`V`$ is real for $`v=\bar w`$. The harmonic function $`V`$ is bounded by $`e^{o(m)}`$ on $`(1-d)\mathcal E`$. By the gradient estimate $`|P'|=|\partial_wV|\le Ce^{o(m)}`$ on $`(1-2d)\mathcal E`$. As $`P(0)=\frac12V(0)`$, integration from 0 gives $`|P|\le e^{o(m)}`$ on $`(1-2d)\mathcal E`$.

**Cutting the degree.** By Lemma 9 and Cauchy's estimate on $`|w|=1/(2\epsilon)`$, where $`X=w/2`$, $`Z=w/(2i)`$ and all coordinates of the point are at most 2 in modulus, $`|[w^p]P|\le C^m\epsilon^{p-m}`$ for $`|Y|\le\mathcal L/2`$. So the terms with $`p\gt m+r_1`$ have on $`|w|\le R`$ a sum of at most $`2mC^mR^{2m}\epsilon^{r_1}`$, which is negligible. Let $`P_1`$ be the rest, of degree at most $`m+r_1`$. Then $`|P_1|\le e^{o(m)}`$ on $`(1-2d)\mathcal E`$.

**Growth.** Let $`\mathcal A=(1-2d)\frac{1+s}2`$ and $`\mathcal B=(1-2d)\frac{1-s}2`$. The map $`\zeta\mapsto\mathcal A\zeta+\mathcal B/\zeta`$ sends $`|\zeta|=1`$ onto the boundary of $`(1-2d)\mathcal E`$ and $`|\zeta|\gt 1`$ onto its exterior. By the maximum principle for $`P_1(\mathcal A\zeta+\mathcal B/\zeta)\zeta^{-(m+r_1)}`$ on $`|\zeta|\ge1`$, $`|P_1(w)|\le e^{o(m)}|\zeta|^{m+r_1}`$. If $`|w|\le R`$ then $`|\zeta|\le(R+\mathcal B)/\mathcal A`$. So for $`|w|,|v|\le R`$ and real $`|Y|\le\mathcal L/2`$

```math
|V|\le K:=e^{o(m)}\Big(\frac{R+\mathcal B}{\mathcal A}\Big)^{m+r_1}.
```

**Back to $`U`$.** Use (5.4) at $`Y=0`$ and Lemma 11 with $`\mathcal L'=\mathcal L/2`$. As $`\int_0^1(1-t)^{j-1}dt=1/j`$ and $`(2j)!/(j!)^2\le4^j`$, the $`j`$th term is at most $`(R^2/4)^j4^j(2/\mathcal L)^jKe^{o(m)}=(2R^2/\mathcal L)^jKe^{o(m)}`$. The sum over $`j`$ is bounded for small $`\epsilon`$. So $`|U(w,v,0)|\le K`$ for $`|w|,|v|\le R`$, with a new $`e^{o(m)}`$ in $`K`$.

At $`Z=0`$, $`Y=0`$ we have $`U=\sum_i\epsilon^ih_{i0}(a)X^i`$ and $`\partial_ZU=\sum_i\epsilon^{i+1}h_{i1}(a)X^i`$. Cauchy's estimates on $`|X|\le R-1`$, $`|Z|\le1`$, where $`|X\pm iZ|\le R`$, give $`|\epsilon^{i+b}h_{ib}(a)|\le(R-1)^{-i}K`$. For $`m-3r_1\le i\le m`$ and $`R`$ fixed the factors with $`r_1`$ in the exponent are $`e^{o(m)}`$. So

```math
|\epsilon^{i+b}h_{ib}(a)|\le\Lambda^me^{o(m)}\quad(|a|\le h,\ m-3r_1\le i\le m-1),\qquad\Lambda=\frac{R+\mathcal B}{(R-1)\mathcal A}. \tag{5.5}
```

Here $`\Lambda\ge1`$, since $`\mathcal A\le1`$ and $`R+\mathcal B\ge R-1`$.

### 5.4 From the arc to the circle

Let $`m-3r_1\le i\le m-1`$. By (1.2), $`\epsilon^{i+b}h_{ib}(a)`$ is the sum over $`k`$ and $`l\le i`$ of $`e^{ika}\epsilon^{i+b}d_{klb}[\varrho^i](\rho^{|k|}u^l)`$, and these Taylor coefficients are at most $`C^m`$. By Lemma 9 the terms with $`l\le i-r_1`$ have sum at most $`C^m\epsilon^{r_1}`$, which is negligible. The other terms have $`l\gt m-4r_1`$, so $`|k|\le2m-1-2l\le8r_1`$. Their sum is a trigonometric polynomial of degree at most $`8r_1=o(m)`$. Lemma 8 extends (5.5) from $`|a|\le h`$ to all $`a`$ at the cost $`(\pi e/h)^{16r_1}=e^{o(m)}`$. Hence $`|\epsilon^{i+b}\hat h_{kib}|\le\Lambda^me^{o(m)}`$ for all $`k`$ and $`m-3r_1\le i\le m-1`$.

Now let $`l+b\gt m-r_1`$. Then $`|k|\le2m-1-b-2l\le2r_1`$. In (5.2) the terms with $`i\le l-r_1`$ contribute at most $`C^m\epsilon^{r_1}`$ to $`\epsilon^{l+b}d_{klb}`$, which is negligible. For $`i\gt l-r_1`$ we have $`i\ge m-3r_1`$ and $`l-i\lt r_1`$. Cauchy's estimate on $`|u|=r:=\sqrt{r_1/m}`$, which tends to zero, gives $`|c_{kil}|\le r^{-r_1}e^{Crm}`$. Its logarithm is at most $`\frac{r_1}2\log\frac m{r_1}+C\sqrt{r_1m}=o(m)`$. As $`\epsilon^{l-i}\le1`$,

```math
\epsilon^{l+b}|d_{klb}|\le\Lambda^me^{o(m)}\qquad(l+b\gt m-r_1). \tag{5.6}
```

### 5.5 The ball norm

For real $`|x|\le1`$ the arguments $`\tilde x_1=x_1+iz\xi`$, $`\tilde x_2=x_2+iz\eta`$ satisfy $`|\tilde x_1|^2+|\tilde x_2|^2=\rho^2+z^2(\xi^2+\eta^2)\le1`$. So $`|\tilde x_1\pm i\tilde x_2|\le\sqrt2`$ and $`|\tilde u|\le1`$. By direct differentiation $`|E_{klb}|\le Cm2^{|k|/2}`$ on the ball. In (1.2) the terms with $`l+b\le m-r_1`$ have, by Lemma 9, sum at most $`\epsilon^{-m}C^m\epsilon^{r_1}`$, that is $`\epsilon^{-m}`$ times a negligible quantity. The other terms have $`|k|\le2r_1`$. By (5.6) and $`\epsilon^{-l-b}\le\epsilon^{-m}`$ their sum is at most $`\epsilon^{-m}\Lambda^me^{o(m)}`$. So $`\limsup(\epsilon^m\|H\|)^{1/m}\le\Lambda`$.

This holds for every fixed $`d`$ and $`R`$. Let $`R\to\infty`$, then $`d\to0`$. $`\Lambda`$ tends to $`1/\mathcal A`$ and then to $`2/(1+s)=1/q_0`$. This proves (5.1) and Theorem 2. $`\square`$

## 6. What the program checks, and what it does not

`verify.py` tests the ingredients, not the limit. It checks the transform numerically to $`10^{-30}`$ in 60-digit arithmetic (Lemmas 2 to 4), identity (3.1) and Lemma 5 exactly for $`m\le40`$, the 13 main numerical constants of Sections 2 to 4 in outward-rounded interval arithmetic, the bound (4.6) on polynomials that it constructs, and the identities of Lemma 10 in exact arithmetic. The uniform statements for all $`m`$ and $`\epsilon`$ rest on the proofs above.

**Finite instances.** On the surface a polynomial of degree at most $`N=2m-1`$ is a trigonometric polynomial of degree at most $`N`$ in $`a`$ and in $`b`$. If $`g`$ is a real trigonometric polynomial of degree $`N`$ with maximum modulus $`M`$ attained at $`y_0`$, then $`|g(y)|\ge M\cos(N(y-y_0))`$ for $`|y-y_0|\le\pi/(2N)`$ (M. Riesz). So the maximum on a uniform grid of $`M_0\gt 2N`$ points is at least $`M\cos(\pi N/M_0)`$. Applied in both variables with $`M_0=8N`$, the true maximum is at most the grid maximum divided by $`\cos^2(\pi/8)`$. 

The program makes this step rigorous as follows. The coefficients of $`E_{klb}`$ in (4.3) are computed once with 60 digits. The stored binary numbers are then taken as exact rational numbers. This changes $`p`$ slightly, but the changed $`p`$ is still an exact harmonic polynomial of degree at most $`2m-1`$, and Lemma 1 applies to it. Its expansion in $`z/\epsilon`$ and $`u/\epsilon`$ and its pole value, a lower bound for the ball norm, are exact rational numbers. The grid values are computed in midpoint-radius arithmetic. Every double precision result carries a radius that contains the propagated radii and the rounding error of the operation, at most $`2^{-53}`$ times the modulus of a real result, $`4\cdot2^{-53}`$ times the product of the moduli for a complex product, and $`(n+4)2^{-53}\cdot1.01`$ times the product of the moduli for a sum of $`n`$ products including the rounding of the coefficients. The sines and cosines of the grid angles, $`c`$, $`s`$ and $`\epsilon`$ enter as intervals. The factor $`\cos^2(\pi/8)=(2+\sqrt2)/4`$ is replaced by the smaller number $`0.85355`$. The last comparison is between rational numbers. This relies on IEEE double precision arithmetic, on Python fractions and on the interval functions of mpmath. The enclosures are also compared with 160-digit values at 60 points.

## 7. What stays open

The question is settled. The rate of convergence is not. Theorem 1 gives $`S_m(\epsilon)^{1/m}/\epsilon\le q_0\big(1+O(\frac{\log m}m+\frac{\log\log(1/\epsilon)}{\log(1/\epsilon)})\big)`$. We do not know whether the second term is necessary when $`m\gg\log(1/\epsilon)`$. Section 5 gives no explicit rate for the lower bound. The statement is about the idealized two-frequency scan with complete coverage of phases and thresholds. It contains no noise model.
