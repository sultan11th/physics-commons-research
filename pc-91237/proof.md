# The number of wide unused annuli is bounded uniformly in the pupil size

## 0. Statement

Let $`D_L\subset\mathbb R^2`$ be the closed disk of radius $`L`$. Put $`\sigma(q)=q^{-11/3}\sin^2(q^2)`$ for $`q\gt 0`$. Let $`\mu_L`$ be the Borel probability on $`D_L`$ that minimizes $`\int_{\mathbb R^2}\sigma(|\xi|)|\widehat\mu(\xi)|^2d\xi`$. Let $`S_L\subset[0,L]`$ be the closed support of its radial law. Let $`N(L)`$ be the number of maximal open gaps $`(a,b)`$ with $`a,b\in S_L`$, $`(a,b)\cap S_L=\varnothing`$ and $`b-a\ge 1/2`$.

**Theorem A.** For every $`\omega\gt 0`$ there are finite $`R_0,D_0`$, depending only on $`\omega`$, such that for every $`L\gt 0`$ every open interval of length $`\omega`$ contained in $`[R_0,L-D_0]`$ meets $`S_L`$.

**Corollary (answer to the question).** $`\sup_{L\gt 0}N(L)\lt \infty`$. So the answer is no.

*Proof of the corollary.* Take $`\omega=1/2`$. If $`(a,b)`$ is a counted gap, then $`(a,a+1/2)`$ does not meet $`S_L`$. By Theorem A it is not contained in $`[R_0,L-D_0]`$. So $`a\lt R_0`$ or $`a\gt L-D_0-1/2`$. The left endpoints of two different gaps differ by at least $`1/2`$. So at most $`2R_0+1`$ gaps are of the first kind and at most $`2D_0+2`$ are of the second kind. Hence $`N(L)\le 2R_0+2D_0+3`$ for every $`L`$. $`\square`$

**Theorem B (local density).** Put $`w(r)=c_0L^{-1/6}(L^2-r^2)^{1/6}`$ with $`c_0=2^{-1/3}\Gamma(7/6)^{-2}`$, and $`\nu=\kappa_L\mu_L`$ with the normalization $`\kappa_L\gt 0`$ of Section 2. For every $`\omega\gt 0`$ and $`\varepsilon\gt 0`$ there are $`R_0,D_0`$ such that for all $`L`$ and all $`R`$ with $`R_0\le R\le L-D_0`$

```math
\Big|\frac{\nu(\{R-\omega/2\lt |x|\lt R+\omega/2\})}{2\pi R\,\omega\,w(R)}-1\Big|\le\varepsilon .
```

Theorem A follows from Theorem B with $`\varepsilon=1/2`$, since the mass in the annulus is then positive. The constants $`R_0,D_0`$ are not computed.

**Idea.** The multiplier $`\sigma`$ has double zeros at $`k_n=\sqrt{n\pi}`$. Radial waves with these wave numbers cost almost no energy, so energy alone does not exclude gaps. We test the optimality condition with the difference $`\nu-w`$ times a weight $`u^{9/10}`$, where $`u`$ is comparable to one plus the distance to the rim. The weight is concave on the disk. Concavity gives a double commutator the good sign. The result is a weighted energy bound. It forces the waves to be of size at most $`(1+d)^{1/20}`$ at distance $`d`$ from the rim, while the density $`w`$ grows like $`d^{1/6}`$. So waves cannot cancel the density in a gap, except near the rim and near the center.

## 1. Conventions

- $`C,c`$ are positive constants that do not depend on $`L`$ or on the positions, scales and indices in the estimate. They may change from line to line. $`C_N`$, $`C_Q`$ may depend on the index shown.
- For $`L\le L_*`$, with any fixed $`L_*`$, Theorems A and B are trivial, since for $`R_0+D_0\gt L_*`$ no interval is contained in $`[R_0,L-D_0]`$. So we assume $`L\ge L_*`$ with $`L_*`$ a large absolute constant.
- $`\widehat f(\xi)=\int e^{-i\xi\cdot x}f(x)dx`$. For a radial function $`m`$ let $`m(D)`$ be the operator with $`\widehat{m(D)f}=m\widehat f`$. All radial symbols used are real, so $`m(D)`$ is symmetric and maps real functions to real functions. $`\langle f,g\rangle=\int \bar f g`$, also when one factor is a measure.
- $`\rho=|x|`$, $`d(x)=L-|x|`$, $`D(x)=1+\max(d(x),0)`$. The function $`D(x)`$ is 1-Lipschitz.
- $`A_r=\{x\in D_L: ||x|-r|\le1\}`$ for $`r\in[0,L]`$. $`r_1=\max(r,1)`$.
- Dyadic cutoffs. Fix smooth radial $`\rho_k`$, $`k\in\mathbb Z`$, with $`\rho_k(\xi)=\rho_0(2^{-k}\xi)`$, support in $`2^{k-1}\le|\xi|\le2^{k+1}`$ and $`\sum_k\rho_k^2=1`$ for $`\xi\ne0`$. An *annular symbol at level $`k`$ of size $`A`$* is a smooth radial symbol $`m`$ supported in $`2^{k-3}\le|\xi|\le2^{k+3}`$ with $`|\partial^\alpha m|\le C_\alpha A2^{-k|\alpha|}`$. Its kernel is bounded by $`C_NA2^{2k}(1+2^k|x|)^{-N}`$ for all $`N`$ (integrate by parts), and all its moments vanish.
- $`\ell_k=2^{|k|}\ge1`$ and $`k_+=\max(k,0)`$.

**Lemma 1 (circle averages).** Let $`h\gt 0`$, $`N\gt 1`$ and $`G(x)=(1+|x|/h)^{-N}`$. For $`|x|=\rho`$ and $`y`$ uniformly distributed on the circle of radius $`r`$, the mean of $`G(x-y)`$ is at most $`C_N\frac{h}{h+\rho}(1+|\rho-r|/h)^{-N+1}`$ and at most $`C_N\frac{h}{h+r}(1+|\rho-r|/h)^{-N+1}`$.

*Proof.* We have $`|x-y|^2=(\rho-r)^2+4\rho r\sin^2(\vartheta/2)`$, so $`|x-y|\ge c(|\rho-r|+\sqrt{\rho r}\,|\vartheta|)`$ for $`|\vartheta|\le\pi`$. If $`\rho/4\le r\le4\rho`$, integrate $`(1+c|\rho-r|/h+c\sqrt{\rho r}|\vartheta|/h)^{-N}`$ in $`\vartheta`$. This gives $`C\min(1,h/\sqrt{\rho r})(1+|\rho-r|/h)^{-N+1}`$, which is of the claimed form. Otherwise $`|\rho-r|\ge\frac34\max(\rho,r)`$. Then use the trivial bound $`C(1+|\rho-r|/h)^{-N}`$ and split off one factor $`(1+|\rho-r|/h)^{-1}\le C\min(\frac h{h+\rho},\frac h{h+r})`$. $`\square`$

## 2. Optimality condition and normalization

Let $`K`$ be the function with $`\widehat K(\xi)=\sigma(|\xi|)`$. Since $`\int\sigma(|\xi|)d\xi\lt \infty`$, $`K`$ is bounded and continuous. For finite signed measures of compact support put $`\mathcal E(\zeta)=\langle\zeta,K*\zeta\rangle=(2\pi)^{-2}\int\sigma|\widehat\zeta|^2`$. This is finite. It is positive for $`\zeta\neq0`$, since $`\widehat\zeta`$ is real analytic and $`\sigma\gt 0`$ almost everywhere. So the minimizer exists (weak compactness, continuity of $`\mathcal E`$), is unique (strict convexity) and is rotation invariant. Let $`m=\mathcal E(\mu_L)\gt 0`$. For a probability $`\tau`$ on $`D_L`$ and $`t\in[0,1]`$ the inequality $`\mathcal E((1-t)\mu_L+t\tau)\ge m`$ gives $`\int K*\mu_L\,d\tau\ge m`$. So $`K*\mu_L\ge m`$ on $`D_L`$. Integration against $`\mu_L`$ gives equality $`\mu_L`$-almost everywhere, and by continuity on the support.

Put $`\lambda=L^{-1/6}`$, $`\kappa_L=\lambda/m`$, $`\nu=\kappa_L\mu_L`$ and

```math
p=K*\nu-\lambda\ \text{ on }\mathbb R^2 .
```

Then $`p\ge0`$ on $`D_L`$ and $`p=0`$ on $`\operatorname{supp}\nu`$.

Put $`w(x)=c_0L^{-1/6}(L^2-|x|^2)_+^{1/6}`$. By Getoor's formula (Dyda, arXiv 1103.3387, Theorem 1 with $`d=2`$, $`\alpha=1/3`$, $`p=\alpha/2`$, where the hypergeometric factor is one) $`|D|^{1/3}(1-|x|^2)_+^{1/6}=2^{1/3}\Gamma(7/6)^2`$ in the open unit disk. By scaling $`|D|^{1/3}w=L^{-1/6}=\lambda`$ in the open disk of radius $`L`$. Note that $`c_0d^{1/6}\le w\le 2^{1/6}c_0d^{1/6}`$ on $`D_L`$. In particular

```math
w(x-y)\le C(|d(x)|+|y|)^{1/6}\qquad(x,y\in\mathbb R^2).\tag{2.1}
```

Put

```math
\eta=\nu-w,\qquad e=K*w-\lambda\ \text{ on }\mathbb R^2,\qquad\text{so } K*\eta=p-e\ \text{ on }\mathbb R^2 .\tag{2.2}
```

## 3. The kernel and the profile error

**Lemma 2.** $`|K(x)|\le C(1+|x|)^{-7/3}`$.

*Proof.* Let $`K_k`$ be the kernel of $`\sigma\rho_k^2`$. For $`k\lt 0`$ the symbol $`\sigma\rho_k^2`$ is annular of size $`2^{k/3}`$, so $`|K_k|\le C_N2^{7k/3}(1+2^k|x|)^{-N}`$. The sum over $`k\lt 0`$ is at most $`C(1+|x|)^{-7/3}`$. For $`k\ge0`$ write $`\sigma=\frac12q^{-11/3}-\frac12q^{-11/3}\cos(2q^2)`$. The first part gives kernels bounded by $`C_N2^{-5k/3}(1+2^k|x|)^{-N}`$. Their sum is at most $`C_N(1+|x|)^{-N}`$. Let $`O_k`$ be the kernel of the second part. The kernel of $`q^{-11/3}\rho_k^2`$ has $`L^1`$ norm at most $`C2^{-11k/3}`$, and $`e^{\pm2i|D|^2}`$ has a kernel of modulus $`1/(8\pi)`$. So $`|O_k|\le C2^{-11k/3}`$. The derivatives of order $`\alpha`$ of the symbol are at most $`C2^{-11k/3}2^{k|\alpha|}`$ on a set of area $`C2^{2k}`$. So $`|O_k(x)|\le C_N2^{-5k/3}(|x|/2^k)^{-N}`$. Since $`\min(X,Y)\le X^{9/10}Y^{1/10}`$, the choice $`N=100`$ for $`|x|\ge2^k`$ and the first bound for $`|x|\le2^k`$ give

```math
|O_k(x)|\le C2^{-11k/3+k/5}(1+|x|/2^k)^{-10}.\tag{3.1}
```

The sum over $`k\ge0`$ is at most $`C(1+|x|)^{-10/3}`$. $`\square`$

**Lemma 3.** Let $`m`$ be an annular symbol at level $`k`$ of size one. If $`2^{-k}\le L`$, then $`|m(D)w(x)|\le C_N2^{-k/6}(1+2^k|d(x)|)^{-N}`$. If $`2^{-k}\gt L`$, then $`|m(D)w|\le C2^{2k}L^{13/6}`$.

*Proof.* Put $`h=2^{-k}`$. The second bound is the sup bound $`C2^{2k}`$ of the kernel times $`\int w\le CL^{13/6}`$. For the first let $`R`$ be the kernel. If $`|d(x)|\le h`$, use (2.1) and $`\int|R(y)|(h+|y|)^{1/6}dy\le Ch^{1/6}`$. If $`d(x)\lt -h`$, then $`w(x-y)\ne0`$ only for $`|y|\ge|d(x)|`$, and the rapid decay of $`R`$ gives the claim. If $`d=d(x)\gt h`$, subtract the Taylor polynomial of $`w`$ at $`x`$ of degree $`N-1`$. This changes nothing since the moments of $`R`$ vanish. On $`B(x,d/2)`$ we have $`|\partial^\alpha w|\le C_\alpha d^{1/6-|\alpha|}`$, because $`L^2-|x|^2`$ is comparable to $`Ld`$ there, its gradient is at most $`2L`$, its Hessian is bounded, and $`d\le L`$. So the part $`|y|\lt d/2`$ is at most $`C d^{1/6-N}\int|R||y|^N\le Cd^{1/6}(h/d)^N`$. Now let $`|y|\ge d/2`$. Here (2.1) gives $`w(x-y)\le C|y|^{1/6}`$, and $`|R(y)|\le C_{N'}h^{-2}(|y|/h)^{-N'}`$ with $`N'=N+4`$. So this part of $`\int R(y)w(x-y)dy`$ is at most $`Ch^{1/6}(h/d)^{N'-2-1/6}`$. The terms of degree $`j\le N-1`$ of the polynomial are at most $`Cd^{1/6-j}\int_{|y|\ge d/2}|R||y|^jdy\le Cd^{1/6-j}h^j(h/d)^{N'-2-j}=Cd^{1/6}(h/d)^{N'-2}`$. Finally $`d^{1/6}(h/d)^N=h^{1/6}(h/d)^{N-1/6}`$. As $`N`$ is arbitrary, all parts are of the claimed form. $`\square`$

**Lemma 4.** $`|e|\le C`$ on $`\mathbb R^2`$, and $`|e(x)|\le CD(x)^{-3}`$ on $`D_L`$.

*Proof.* For $`d(x)\le1`$ (including the exterior), (2.1) and Lemma 2 give $`|K*w(x)|\le C\int(1+|y|)^{-7/3+1/6}dy\lt \infty`$, since $`13/6\gt 2`$. Also $`\lambda\le1`$. Let now $`x\in D_L`$ and $`d=d(x)\ge1`$. In the open disk $`e=(\sigma(D)-|D|^{1/3})w=\sum_k m_k(D)w`$ with $`m_k=(\sigma-q^{1/3})\rho_k^2`$. The sum converges absolutely at $`x`$ by the bounds below, and it agrees with the distribution on the left, which is continuous near $`x`$.

For $`k\lt 0`$, $`\sigma-q^{1/3}=q^{1/3}(q^{-4}\sin^2(q^2)-1)`$ is $`q^{13/3}`$ times a smooth function of $`q^4`$. So $`m_k`$ is annular of size $`2^{13k/3}`$. By Lemma 3 the terms with $`2^{-k}\le L`$ sum to at most $`C\sum_{k\lt 0}2^{25k/6}(1+2^kd)^{-N}\le Cd^{-25/6}`$. The terms with $`2^{-k}\gt L`$ sum to at most $`CL^{13/6}\sum2^{19k/3}\le CL^{-25/6}\le Cd^{-25/6}`$.

For $`k\ge0`$, the parts $`-q^{1/3}\rho_k^2`$ and $`\frac12q^{-11/3}\rho_k^2`$ are annular of sizes $`2^{k/3}`$ and $`2^{-11k/3}`$. By Lemma 3 they contribute at most $`C_N\sum_{k\ge0}2^{k/6}(2^kd)^{-N}\le C_Nd^{-N}`$. The remaining part is $`O_k*(\tilde\rho_k(D)w)`$, where $`\tilde\rho_k`$ is an annular symbol that equals one on the support of $`\rho_k`$. By (3.1), Lemma 3 and Lemma 1 (second bound, times $`2\pi r`$, with $`h=2^k`$) it is at most

```math
C2^{-11k/3+k/5}2^{-k/6}\int_0^\infty 2^k(1+|\rho-r|/2^k)^{-9}(1+2^k|L-r|)^{-20}dr\le C2^{-k(11/3-1/5+1/6)}(1+d/2^k)^{-9}.
```

The exponent $`11/3-1/5+1/6=109/30`$ exceeds 3, so the sum over $`k\ge0`$ is at most $`Cd^{-3}`$. $`\square`$

## 4. A priori bounds

Fix a real radial $`a\in C_c^\infty(B(0,1/2))`$, $`a\neq0`$, and let $`\Phi`$ be the multiple of $`|\check a|^2`$ with integral one. Then $`\Phi\ge0`$ is a radial Schwartz function with $`\int\Phi=1`$, and $`\widehat\Phi`$ is supported in $`|\xi|\le1`$. Also

```math
1-\widehat\Phi(\xi)=\int\Phi(x)(1-\cos x\cdot\xi)dx\gt 0\ \ (\xi\ne0),\qquad 1-\widehat\Phi(\xi)=|\xi|^2b(|\xi|^2),\tag{4.1}
```

with $`b`$ smooth and positive on $`[0,\infty)`$. We can take $`a\ge0`$, so $`\Phi(0)\gt 0`$. A dilation of $`\Phi`$ gives a radial Schwartz function $`\varphi_1\ge0`$ with $`\varphi_1\ge c`$ on $`B(0,2)`$ and $`\widehat\varphi_1`$ supported in $`|\xi|\lt 1`$.

**Lemma 5.** $`\mathcal E(\eta)+\int wp\,dx\le CL`$, and for all $`r\in[0,L]`$

```math
|\eta|(A_r)\le C\big(\sqrt{r_1L}+r_1(1+L-r)^{1/6}\big)\le C\sqrt{r_1L}\,(1+L-r)^{1/6}.\tag{4.2}
```

*Proof.* Let $`E=\mathcal E(\eta)`$. For $`r\ge1`$ let $`\theta_r=\varphi_1*s_r`$ with $`s_r`$ arc length on the circle of radius $`r`$. For $`r\lt 1`$ let $`\theta_r=\varphi_1`$. If $`||x|-r|\le1`$ and $`r\ge1`$, an arc of length at least $`c`$ lies in $`B(x,2)`$. So $`\theta_r\ge c`$ on $`A_r`$ in both cases. For $`r\ge1`$, $`\widehat\theta_r=2\pi rJ_0(r|\xi|)\widehat\varphi_1`$ and $`|J_0(t)|\le C\min(1,t^{-1/2})`$. On $`0\lt q\lt 1`$ we have $`\sigma\ge cq^{1/3}`$. So

```math
\int|\widehat\theta_r|^2/\sigma\,d\xi\le Cr_1^2\int_0^1q^{-1/3}\min(1,(r_1q)^{-1})q\,dq\le Cr_1 .
```

By Cauchy–Schwarz $`|\int\theta_rd\eta|\le C\sqrt{r_1E}`$. By (2.1), $`\int\theta_rw\le Cr_1(1+L-r)^{1/6}`$. Therefore $`\nu(A_r)\le C\int\theta_rd\nu\le C(\sqrt{r_1E}+r_1(1+L-r)^{1/6})`$, and the same bound holds for $`|\eta|(A_r)\le\nu(A_r)+w(A_r)`$.

Since $`\int p\,d\nu=0`$, (2.2) gives $`E=\langle\eta,p\rangle-\langle\eta,e\rangle=-\int wp-\langle\eta,e\rangle`$. All integrals are over $`D_L`$. By Lemma 4 and the mass bound

```math
E+\int wp\le\int|e|d|\eta|\le C\sum_{0\le j\le L}(1+j)^{-3}|\eta|(A_{L-j})\le C\sqrt{LE}+CL .
```

So $`E\le CL`$, and then $`\int wp\le CL`$. Insert $`E\le CL`$ in the mass bound. The last form of (4.2) follows from $`r_1\le\sqrt{r_1L}`$. $`\square`$

**Lemma 6.** $`|p(x)|\le C`$ for all $`|x|\ge L-1`$.

*Proof.* The bound (4.2) holds for $`\nu\le|\eta|+w`$ too. By Lemma 2, Lemma 1 with $`h=1`$, $`N=7/3`$, and (4.2), $`|K*\nu(x)|\le CL^{-1}\sum_{0\le j\le L}(1+j)^{-4/3}\,L\,(1+j)^{1/6}\le C`$. Here $`j`$ stands for $`L-r`$, and $`|\rho-r|\ge j-1`$. $`\square`$

**Lemma 7 (smoothing of radial measures).** Let $`\zeta`$ be a radial signed measure on $`D_L`$ with $`|\zeta|\le|\eta|`$. Let $`k\in\mathbb Z`$, $`\ell=\ell_k`$, and let $`m`$ be an annular symbol at level $`k`$ of size one. Then for every $`\Lambda\ge\ell`$

```math
\int_{\mathbb R^2}\Big(1+\frac{D(x)}\Lambda\Big)^{-10}|m(D)\zeta|^2dx\le C2^{k_+}L\Lambda^{4/3}.\tag{4.3}
```

If moreover $`\zeta`$ is supported in $`\{d\le2\ell\}`$, then $`\int(1+D(x)/\ell)^{10}|m(D)\zeta|^2dx\le C2^{k_+}L\ell^{4/3}`$.

*Proof.* Let $`k\lt 0`$, so the kernel of $`m(D)`$ is at most $`C_N\ell^{-2}(1+|x|/\ell)^{-N}`$. By Lemma 1 and (4.2)

```math
|m(D)\zeta(x)|\le\frac{C_N}{\ell(\ell+\rho)}\sum_{0\le r\le L}\Big(1+\frac{|\rho-r|}\ell\Big)^{-N}\sqrt{r_1L}(1+L-r)^{1/6}\le C\sqrt{\frac L{\ell+\rho}}\,(\ell+D(x))^{1/6}\Big(1+\frac{(\rho-L)_+}\ell\Big)^{-20},
```

where the sum runs over $`r\in L-\mathbb Z`$. The square times $`\rho\,d\rho`$ is at most $`CL(\ell+D(x))^{1/3}(1+(\rho-L)_+/\ell)^{-40}d\rho`$. With the weight the integral is at most $`CL\Lambda\Lambda^{1/3}`$.

Let $`k\ge0`$. The kernel is at most $`C_N2^{2k}(1+2^k|x|)^{-N}`$. For $`\rho\ge1`$ Lemma 1 gives

```math
|m(D)\zeta(x)|\le C2^k\rho^{-1}\sum_r(1+|\rho-r|)^{-N}|\zeta|(A_r)\le C2^k\rho^{-1}\sqrt{\rho L}\,D(x)^{1/6}(1+(\rho-L)_+)^{-20}.
```

The integral of $`|m(D)\zeta|`$ over $`\{t\le|x|\le t+1\}`$, $`t\ge1`$, is at most $`C\sqrt{tL}\,D^{1/6}(1+(t-L)_+)^{-20}`$, with $`D`$ taken at $`|x|=t`$, since the kernel has bounded $`L^1`$ norm and rapid decay on the scale one. The product of the two bounds shows that the integral of $`|m(D)\zeta|^2`$ over this annulus is at most $`C2^kLD^{1/3}(1+(t-L)_+)^{-40}`$. The sum over $`t\ge1`$ with the weight is at most $`C2^kL\Lambda^{4/3}`$. For $`|x|\le1`$ the sup is at most $`C2^{2k}\sqrt L`$ and the integral at most $`C\sqrt L`$, both by the first form of (4.2), which gives $`|\eta|(A_r)\le C r_1\sqrt{L}`$. This contributes $`C2^{2k}L\le C2^kL\Lambda`$.

For the last statement let $`\zeta`$ be supported in $`\{d\le2\ell\}`$. The part $`D(x)\lt 8\ell`$, which contains the exterior, has bounded weight, so (4.3) with $`\Lambda=\ell`$ applies. Let $`D(x)\ge8\ell`$. For $`r\ge L-2\ell`$ we have $`r-\rho\ge D(x)-1-2\ell\ge D(x)/2`$. The kernel averages above contain the factor $`(1+|\rho-r|/h)^{-N}`$ with $`h=\min(1,2^{-k})`$ for $`k\ge0`$ and $`h=\ell`$ for $`k\lt 0`$, and $`h\le\ell`$. Split off $`(1+|\rho-r|/h)^{-20}\le C(D(x)/\ell)^{-20}`$. So the pointwise bounds, and for $`k\ge0`$ also the integral bounds over unit annuli and over $`\{|x|\le1\}`$, gain the factor $`(D(x)/\ell)^{-20}`$. The squares gain at least $`(D(x)/\ell)^{-40}`$, which leaves $`C(D(x)/\ell)^{-30}`$ after the weight. The sum over $`D(x)\sim2^i\ell`$, $`i\ge3`$, is at most $`C2^{k_+}L\ell^{4/3}\sum_i2^{i(4/3-30)}`$. The ball $`|x|\le1`$ adds, for $`k\ge0`$ and $`L+1\ge8\ell`$, at most $`C2^{2k}L\le C2^kL\ell`$. $`\square`$

## 5. Two facts on operators

Let $`k\in\mathbb Z`$ and $`\ell=\ell_k`$. A *$`k`$-symbol of size $`A`$* is a smooth function $`t`$ supported in $`2^{k-3}\le|\xi|\le2^{k+3}`$ with $`|\partial^\alpha t|\le C_\alpha A\ell^{|\alpha|}`$. For $`k\le0`$ these are the annular symbols. For $`k\gt 0`$ faster oscillation is allowed. Then $`\partial_it`$ is a $`k`$-symbol of size $`A\ell`$.

**Lemma 8.** Let $`t`$ be a $`k`$-symbol of size $`A`$ and let $`v`$ be a Schwartz function.

(a) If $`W\gt 0`$ satisfies $`W(x)\le C_1W(y)(1+|x-y|/\ell)^{n}`$ for all $`x,y`$, then $`\|Wt(D)v\|_{L^2}\le CA\|Wv\|_{L^2}`$, with $`C`$ depending on $`C_1,n`$ and the symbol constants.

(b) Let $`\Lambda\ge\ell`$, let $`B`$ be a ball of radius $`\Lambda`$ and center $`x_B`$, and let $`g`$ be a real smooth function supported in $`B`$ with $`|\partial^\alpha g|\le C_\alpha G\Lambda^{-|\alpha|}`$. Let $`T=t(D)`$ with $`t`$ real, $`T_i=(\partial_it)(D)`$, and $`[[g,T],T]=gT^2-2TgT+T^2g`$. Then for every $`n`$

```math
\Big|\langle v,[[g,T],T]v\rangle-\sum_{i,j}\langle T_iv,(-\partial_i\partial_jg)T_jv\rangle\Big|\le C_nGA^2(\ell/\Lambda)^3\int\Big(1+\frac{|x-x_B|}\Lambda\Big)^{-n}|v|^2dx .
```

*Proof.* (a) Let $`P(x)=(1+|x-x_0|^2/\ell^2)^{n'}`$. Then $`t(D)(Pf)=\sum_\alpha\frac1{\alpha!}(\partial^\alpha P)\,((-i\partial)^\alpha t)(D)f`$, a finite sum, since $`P`$ is a polynomial. Here $`|\partial^\alpha P|\le C\ell^{-|\alpha|}P`$ and $`|\partial^\alpha t|\le CA\ell^{|\alpha|}`$. So $`\|P^{-1}t(D)v\|\le CA\|P^{-1}v\|`$ (take $`f=P^{-1}v`$). Apply this with $`x_0`$ running over the lattice $`\ell\mathbb Z^2`$, bound $`\|1_{Q(x_0)}t(D)v\|\le C\|P^{-1}t(D)v\|`$ on the square $`Q(x_0)`$ of side $`\ell`$ about $`x_0`$, multiply the squares by $`W(x_0)^2`$ and sum. For $`n'`$ large $`\sum_{x_0}W(x_0)^2P(x)^{-2}\le CW(x)^2`$.

(b) Write $`g(x)=(2\pi)^{-2}\int\widehat g(\theta)e^{i\theta\cdot x}d\theta`$. The operator $`e^{i\theta\cdot x}a(D)`$ maps $`e^{i\xi\cdot x}`$ to $`a(\xi)e^{i(\xi+\theta)\cdot x}`$. So $`[[g,T],T]=(2\pi)^{-2}\int\widehat g(\theta)e^{i\theta\cdot x}(t(\xi+\theta)-t(\xi))^2|_{\xi=D}\,d\theta`$. The operator $`-\sum T_i(\partial_i\partial_jg)T_j`$ has the same form with $`\sum_{i,j}\theta_i\theta_j\partial_it(\xi+\theta)\partial_jt(\xi)`$. The difference has the symbol

```math
r_\theta(\xi)=(t(\xi+\theta)-t(\xi))^2-(\theta\cdot\nabla t(\xi+\theta))(\theta\cdot\nabla t(\xi)).
```

As a function of $`(\ell\theta,\ell\xi)`$ all its derivatives are at most $`CA^2(1+\ell|\theta|)^2`$. To see how it vanishes at $`\theta=0`$, put $`f(\tau)=t(\xi+\tau\theta)`$ and write $`f_j=f^{(j)}(0)`$. Then $`(f(\tau)-f_0)^2`$ and $`\tau^2f'(\tau)f'(0)`$ have the same terms $`f_1^2\tau^2+f_1f_2\tau^3`$, and their difference is $`(\frac14f_2^2-\frac16f_1f_3)\tau^4+O(\tau^5)`$. So $`r_\theta`$ vanishes to fourth order at $`\theta=0`$. We only use third order vanishing. Hence

```math
|\partial_\theta^\beta\partial_\xi^\alpha r_\theta(\xi)|\le CA^2\ell^{|\alpha|+|\beta|}(\ell|\theta|)^{(3-|\beta|)_+}(1+\ell|\theta|)^3.\tag{5.1}
```

Let $`x_B=0`$ after a translation, $`P(x)=(1+|x|^2/\Lambda^2)^{n}`$ and $`v=Pf`$. As in (a),

```math
P\,e^{i\theta\cdot x}r_\theta(D)(Pf)=\sum_\alpha\frac1{\alpha!}(P\,\partial^\alpha P)(x)e^{i\theta\cdot x}((-i\partial_\xi)^\alpha r_\theta)(D)f .
```

$`P\,\partial^\alpha P`$ is a combination of terms $`\Lambda^{-|\alpha|}(x/\Lambda)^\beta`$ with bounded coefficients. Replace $`x^\beta e^{i\theta\cdot x}`$ by $`(-i\partial_\theta)^\beta e^{i\theta\cdot x}`$ and integrate by parts in $`\theta`$. We have $`|\partial^{\beta'}\widehat g(\theta)|\le CG\Lambda^{2+|\beta'|}(1+\Lambda|\theta|)^{-N}`$. By (5.1) the operator norm of the resulting operator is at most a sum of terms

```math
CGA^2\Lambda^{-|\alpha|}\ell^{|\alpha|}\int\Lambda^{2}(1+\Lambda|\theta|)^{-N}(\ell/\Lambda)^{b}(\ell|\theta|)^{(3-b)_+}(1+\ell|\theta|)^3d\theta\le CGA^2(\ell/\Lambda)^{b+(3-b)_+}\le CGA^2(\ell/\Lambda)^3 ,
```

where $`b`$ is the number of $`\theta`$ derivatives that fall on $`r_\theta`$. We used $`\ell\le\Lambda`$. So the left side of (b) is at most $`CGA^2(\ell/\Lambda)^3\|f\|^2`$ with $`f=P^{-1}v`$. $`\square`$

## 6. The weighted energy bound

Put $`\gamma=9/10`$ and

```math
u(x)=1+\frac{L^2-|x|^2}L,\qquad\chi=u^\gamma\ \text{ on }D_L .
```

On $`D_L`$, $`1+d\le u\le1+2d`$. Moreover $`|\nabla u|\le2`$, $`\nabla^2u=-\frac2LI`$ and

```math
\nabla^2\chi=\gamma u^{\gamma-1}\nabla^2u+\gamma(\gamma-1)u^{\gamma-2}\nabla u\otimes\nabla u\le0\tag{6.1}
```

as a matrix. Since $`u\le2L`$, also $`|\partial^\alpha\chi|\le C_\alpha u^{\gamma-|\alpha|}`$.

Let $`s(q)=q^{-11/6}\sin(q^2)\sqrt{1-\widehat\Phi(q)}`$, so $`s^2=\sigma(1-\widehat\Phi)`$. Put $`t_k=s\rho_k`$, $`T_k=t_k(D)`$, $`S=s(D)`$. By (4.1), $`s`$ is $`q^{7/6}`$ times a smooth function of $`q^2`$ near $`q=0`$, and $`s=q^{-11/6}\sin(q^2)`$ for $`q\ge1`$. So $`t_k`$ is a real $`k`$-symbol of size

```math
a_k=2^{7k/6}\ (k\lt 0),\qquad a_k=2^{-11k/6}\ (k\ge0).\tag{6.2}
```

Fix a smooth decreasing $`\kappa`$ on $`\mathbb R`$ with $`\kappa=1`$ on $`(-\infty,1]`$ and $`\kappa=0`$ on $`[2,\infty)`$. Put $`\chi^k_{n}=\chi\,\kappa(u/\ell_k)`$ on $`D_L`$ and $`\chi_f^k=\chi(1-\kappa(u/\ell_k))`$ on $`D_L`$, extended by zero. Since $`\ell_k\ge1`$ and $`u\lt 1`$ outside $`D_L`$, $`\chi_f^k`$ is smooth on $`\mathbb R^2`$. It is supported in $`\{u\ge\ell_k\}`$ and satisfies $`|\partial^\alpha\chi_f^k|\le C_\alpha u^{\gamma-|\alpha|}`$.

**Proposition 9.** $`\sum_{k\in\mathbb Z}\int\chi_f^k|T_k\eta|^2dx\le CL`$.

*Proof.* **Step 1. $`\langle\chi\eta,S^2\eta\rangle\le CL`$.** Since $`\Phi`$ is even, (2.2) gives

```math
\langle\chi\eta,S^2\eta\rangle=\langle\chi\eta-\Phi*(\chi\eta),K*\eta\rangle=\langle\chi\eta-\Phi*(\chi\eta),p\rangle-\langle\chi\eta,e\rangle+\langle\chi\eta,\Phi*e\rangle .
```

Here $`\chi\eta`$ is a measure on $`D_L`$ and $`\chi w`$ is extended by zero.

*The terms with $`e`$.* By Lemma 4 and the decay of $`\Phi`$, $`|e|+|\Phi*e|\le CD(x)^{-3}`$ on $`D_L`$. With (4.2) both terms are at most $`C\sum_{j\ge0}(1+j)^{\gamma-3}L(1+j)^{1/6}\le CL`$.

*The term with $`p`$.* Since $`p=0`$ on the support of $`\nu`$, it equals

```math
-\int\chi wp-\int\Phi*(\chi\nu)\,p+\int\Phi*(\chi w)\,p .
```

Split the last two integrals into $`D_L`$ and the exterior. On $`D_L`$, $`\Phi*(\chi\nu)\,p\ge0`$, and this part is dropped. So the term is at most

```math
\int_{D_L}(\Phi*(\chi w)-\chi w)\,p\,dx+\int_{|x|\gt L}\big(\Phi*(\chi\nu)+\Phi*(\chi w)\big)|p|\,dx .
```

In the exterior $`|p|\le C`$ by Lemma 6. The integral of $`\Phi(x-y)`$ over $`|x|\gt L`$ is at most $`C_N(1+d(y))^{-N}`$. So by (4.2) the exterior part is at most $`C\sum_j(1+j)^{\gamma-N}L(1+j)^{1/6}\le CL`$. In $`D_L`$ with $`d(x)\ge1`$, a second order Taylor expansion of $`\chi w`$ on $`B(x,d/2)`$, the evenness of $`\Phi`$ and its rapid decay give $`|\Phi*(\chi w)-\chi w|\le Cd^{\gamma+1/6-2}\le Cw`$. So this part is at most $`C\int wp\le CL`$ by Lemma 5. In $`D_L`$ with $`d(x)\lt 1`$ both $`p`$ and $`\Phi*(\chi w)+\chi w`$ are bounded, and the area is at most $`CL`$.

**Step 2. Decomposition.** Both $`\eta`$ and $`\chi\eta`$ are finite signed measures of compact support, so they have finite energy. By Cauchy–Schwarz $`\int s^2|\widehat{\chi\eta}||\widehat\eta|\lt \infty`$. As $`s^2=\sum_kt_k^2`$,

```math
\langle\chi\eta,S^2\eta\rangle=\sum_k\big(\langle\chi_n^k\eta,T_k^2\eta\rangle+\langle\chi_f^k\eta,T_k^2\eta\rangle\big).
```

Fix annular symbols $`\tilde p_k`$ and $`\hat p_k`$ of size one at level $`k`$, with $`\hat p_k=1`$ on $`\operatorname{supp}\rho_k`$ and $`\tilde p_k=1`$ on $`\operatorname{supp}\hat p_k`$. Let $`\tilde P,\hat P`$ be the operators and $`v=\tilde P\eta`$, a Schwartz function. We drop the index $`k`$ and write $`T,a,\ell,\chi_n,\chi_f`$. Then $`T\eta=Tv`$ and $`T^2=\tilde PT^2`$. Put

```math
\epsilon_k=a_k^2\,\ell_k^{\gamma+4/3}\,2^{k_+}L .
```

We show

```math
\langle\chi_n\eta,T^2\eta\rangle\ge-C\epsilon_k,\qquad\langle\chi_f\eta,T^2\eta\rangle\ge\int\chi_f|T\eta|^2dx-C\epsilon_k .\tag{6.3}
```

This proves the proposition, because by (6.2)

```math
\epsilon_k/L=2^{k(\gamma-4/3)}\ (k\ge0),\qquad\epsilon_k/L=\ell_k^{\gamma-1}\ (k\lt 0),
```

and both exponents are negative, so $`\sum_k\epsilon_k\le CL`$.

**Step 3. The near part.** On the support of $`\chi_n`$ we have $`u\le2\ell`$, so $`\chi_n\le(2\ell)^\gamma`$ and $`d\le2\ell`$. Let $`W=(1+D(x)/\ell)^{-5}`$. We have $`\langle\chi_n\eta,T^2\eta\rangle=\langle\tilde P(\chi_n\eta),T^2v\rangle`$. By the last part of Lemma 7 for $`\zeta=(2\ell)^{-\gamma}\chi_n\eta`$, by Lemma 8(a) applied twice and by (4.3) with $`\Lambda=\ell`$, the modulus is at most

```math
\|W^{-1}\tilde P(\chi_n\eta)\|\,\|WT^2v\|\le C\ell^\gamma(2^{k_+}L\ell^{4/3})^{1/2}\,a^2(2^{k_+}L\ell^{4/3})^{1/2}=C\epsilon_k .
```

**Step 4. The far part, main term.** Assume $`\ell\le L+1`$, since otherwise $`\chi_f=0`$. Write

```math
\langle\chi_f\eta,T^2\eta\rangle=\langle\chi_fv,T^2v\rangle+\langle(1-\tilde P)\eta,\chi_fT^2v\rangle .
```

For the first term use the identity $`\frac12(gT^2+T^2g)=TgT+\frac12[[g,T],T]`$. The term is real, so it equals

```math
\int\chi_f|Tv|^2dx+\tfrac12\langle v,[[\chi_f,T],T]v\rangle .
```

Cover the support of $`\chi_f`$ by balls $`B`$ with centers $`x_B`$ in this support and radii $`\Lambda_B=u(x_B)/16`$. Since $`|\nabla u|\le2`$ on $`D_L`$, $`u`$ is comparable to $`\Lambda_B`$ on $`B\cap D_L`$. By the Vitali covering lemma we can take the cover with bounded overlap of the doubled balls and a smooth partition of unity $`\kappa_B`$ on the support of $`\chi_f`$ with $`|\partial^\alpha\kappa_B|\le C_\alpha\Lambda_B^{-|\alpha|}`$, $`\operatorname{supp}\kappa_B\subset2B`$. Then $`g_B=\chi_f\kappa_B`$ satisfies the hypothesis of Lemma 8(b) with $`G=C\Lambda_B^\gamma`$ on a ball of radius $`16\Lambda_B\ge\ell`$. Sum the lemma over $`B`$. The leading terms add up to those of $`\chi_f`$, so

```math
\langle v,[[\chi_f,T],T]v\rangle\ge\sum_{i,j}\langle T_iv,(-\partial_i\partial_j\chi_f)T_jv\rangle-C\sum_Ba^2\Lambda_B^{\gamma-3}\ell^3\int\Big(1+\frac{|x-x_B|}{\Lambda_B}\Big)^{-n}|v|^2dx .\tag{6.4}
```

*Leading term.* Where $`u\ge2\ell`$ we have $`\chi_f=\chi`$, and by (6.1) the integrand $`\sum\overline{T_iv}(-\partial_i\partial_j\chi)T_jv`$ is nonnegative. Where $`\ell\le u\le2\ell`$ it is at least $`-C\ell^{\gamma-2}\sum_i|T_iv|^2`$. The symbols of $`T_i`$ have size $`a\ell`$. By Lemma 8(a) with the weight $`W`$ of Step 3 and (4.3), this region contributes at least $`-C\ell^{\gamma-2}a^2\ell^2\,2^{k_+}L\ell^{4/3}=-C\epsilon_k`$.

*Remainder.* Group the balls with $`\Lambda\le16\Lambda_B\lt 2\Lambda`$, $`\Lambda=2^i\ell`$, $`i\ge0`$. On such a ball $`D(x)`$ is comparable to $`\Lambda`$. The centers in a group are such that balls of radius $`c\Lambda`$ about them have bounded overlap, and $`D`$ is 1-Lipschitz. So for $`n\ge13`$ the sum over the group of $`(1+|x-x_B|/\Lambda_B)^{-n}`$ is at most $`C(1+D(x)/\Lambda)^{-10}`$. By (4.3) the group contributes at most $`Ca^2\ell^3\Lambda^{\gamma-3}2^{k_+}L\Lambda^{4/3}`$. The exponent $`\gamma-3+4/3`$ of $`\Lambda`$ is negative, so the sum over $`\Lambda\ge\ell`$ is at most $`C\epsilon_k`$.

**Step 5. The far part, frequency tails.** It remains to bound $`\langle\eta,(1-\tilde P)\chi_f\hat P\,T^2\eta\rangle`$, where we used $`T^2v=\hat PT^2\eta`$. Let $`J=(1-\tilde P)\chi_f\hat P`$. As $`\tilde P\hat P=\hat P`$, its kernel is

```math
J(x,y)=\int\tilde P(x-z)\,(\chi_f(x)-\chi_f(z))\,\hat P(z-y)\,dz .
```

Put $`\tilde D(x)=\max(\ell,D(x))`$ and let $`M=20`$. Expand $`\chi_f(z)`$ in a Taylor polynomial at $`x`$ of degree $`M-1`$. The terms of degree $`|\alpha|\ge1`$ give the kernel of an operator with symbol proportional to $`\partial^\alpha\tilde p\cdot\hat p=0`$. We claim that the remainder is at most $`C\tilde D^{\gamma-M}|x-z|^M`$ with $`\tilde D=\tilde D(x)`$.

First let $`|x-z|\le\tilde D/8`$. The function $`\tilde D(\cdot)`$ is 1-Lipschitz, so on the segment from $`x`$ to $`z`$ it lies between $`\frac78\tilde D`$ and $`\frac98\tilde D`$. At a point of the segment where $`\chi_f\ne0`$ we have $`u\ge\ell`$ and $`D\le u\le2D`$, so $`u`$ is comparable to $`\tilde D`$ and $`|\partial^\alpha\chi_f|\le C\tilde D^{\gamma-M}`$ for $`|\alpha|=M`$. Taylor's formula gives the claim. Now let $`|x-z|\gt \tilde D/8`$. Then $`|\chi_f(z)|\le C(\tilde D+|x-z|)^\gamma\le C|x-z|^\gamma\le C\tilde D^{\gamma-M}|x-z|^M`$, because $`\gamma\lt M`$. The Taylor term of degree $`i\le M-1`$ is at most $`C\tilde D^{\gamma-i}|x-z|^i=C\tilde D^{\gamma-M}|x-z|^M(\tilde D/|x-z|)^{M-i}\le C\tilde D^{\gamma-M}|x-z|^M`$. This proves the claim. Since $`\int|\tilde P(x-z)||x-z|^M|\hat P(z-y)|dz\le C2^{-kM}2^{2k}(1+2^k|x-y|)^{-M}`$, we obtain

```math
|J(x,y)|\le C\tilde D(x)^\gamma(2^k\tilde D(x))^{-M}2^{2k}(1+2^k|x-y|)^{-M}.
```

The kernel of $`T^2`$ is at most $`C_Na^22^{2k}(1+|x|/\ell)^{-N}`$. Hence the kernel of $`JT^2`$ is at most $`Ca^2\tilde D(x)^\gamma(2^k\tilde D(x))^{-M}2^{2k}(1+|x-y|/\ell)^{-15}`$. By Lemma 1 and (4.2)

```math
\int2^{2k}\Big(1+\frac{|x-y|}\ell\Big)^{-15}d|\eta|(y)\le\frac{C2^{2k}\ell}{\ell+\rho}\,\ell\sqrt{(\ell+\rho)L}\,\tilde D(x)^{1/6}\le C2^{2k}\ell^2\sqrt{L/\rho_1}\,\tilde D(x)^{1/6},
```

with $`\rho_1=\max(\rho,1)`$. Integrate against $`|\eta|`$ with (4.2) over unit annuli. The tail term is at most

```math
Ca^22^{2k}\ell^2L\int_0^{L}\tilde D^{\gamma+1/3}(2^k\tilde D)^{-M}d\rho\le Ca^22^{2k}\ell^2L\,\ell^{\gamma+4/3}(2^k\ell)^{-M}.
```

For $`k\lt 0`$, $`2^k\ell=1`$ and this is $`C\epsilon_k`$. For $`k\ge0`$ it is $`Ca^2L\ell^{\gamma+4/3}2^{4k-2Mk}\le C\epsilon_k`$. This proves (6.3). $`\square`$

## 7. Low frequencies and the center

Fix a smooth radial $`\rho_{low}`$ with $`\rho_{low}=1`$ for $`|\xi|\le1/2`$ and support in $`|\xi|\lt 1`$.

**Lemma 10.** Let $`1\le R\le3L/4`$ and let $`\theta`$ be a radial function with $`|\theta(x)|\le B_N(1+||x|-R|)^{-N}`$ for all $`N`$. Then $`|\int\rho_{low}(D)\theta\,d\eta|\le CRL^{1/8}`$, with $`C`$ depending only on the $`B_N`$.

*Proof.* We have $`|\widehat\theta|\le\int|\theta|\le CR`$. Write $`\rho_{low}=\sum_{k\le0}\rho_{low}\rho_k^2`$ and $`\ell=2^{-k}`$. The norm of $`\rho_k(D)\theta`$ in $`L^2`$ is at most $`CR2^k=CR/\ell`$.

First bound. On $`\operatorname{supp}\rho_{low}\rho_k`$, $`\sigma\ge c\ell^{-1/3}`$. So $`\|\rho_{low}\rho_k(D)\eta\|\le C\ell^{1/6}\mathcal E(\eta)^{1/2}\le C\ell^{1/6}\sqrt L`$, and the $`k`$-th term is at most $`CR\sqrt L\,\ell^{-5/6}`$.

Second bound, for $`\ell\le L^{1/2}`$. The function $`s`$ has no zero in $`0\lt q\lt 1`$. The $`k`$-th term is $`\langle g,T_k\eta\rangle`$ with $`g=(\rho_{low}\rho_k/s)(D)\theta`$. The symbol $`\rho_{low}\rho_k/s`$ is annular of size $`\ell^{7/6}`$. So $`\|g\|\le C\ell^{7/6}R/\ell=CR\ell^{1/6}`$. Where $`D(x)\ge L/8`$ we have $`u\ge L/8\ge2\ell`$ for $`L\ge L_*`$, so $`\chi_f^k=\chi\ge cL^\gamma`$. By Proposition 9 this region contributes at most $`CR\ell^{1/6}L^{-\gamma/2}\sqrt L`$. Where $`D(x)\lt L/8`$, the distance to the circle $`|x|=R`$ is at least $`L/8-1`$. Since $`\ell\le L^{1/2}`$, $`g`$ is there at most $`C_NL^{-N}(1+|x|)^{-3}`$ for every $`N`$, while $`|T_k\eta|`$ is at most a fixed power of $`L`$. So this region contributes at most $`C`$.

With $`\beta=\gamma/2=9/20`$ the $`k`$-th term is at most $`CR\sqrt L\min(\ell^{-5/6},\ell^{1/6}L^{-\beta})+C`$ for $`\ell\le L^{1/2}`$ and at most $`CR\sqrt L\,\ell^{-5/6}`$ for all $`\ell`$. The two expressions agree at $`\ell=L^\beta\le L^{1/2}`$. The sum over dyadic $`\ell`$ is at most $`CR\,L^{1/2-5\beta/6}+C\log L`$, and $`1/2-5\beta/6=1/8`$. $`\square`$

**Lemma 11.** For all $`r\in[0,L]`$, $`|\eta|(A_r)\le Cr_1(1+L-r)^{1/6}`$.

*Proof.* For $`r\ge L/2`$ this is (4.2), as $`\sqrt{r_1L}\le Cr_1`$. For $`r\lt L/2`$ use $`\theta_r`$ from the proof of Lemma 5 with $`\widehat\theta_r`$ supported in $`|\xi|\lt 1`$. After a dilation of $`\varphi_1`$ we may assume the support is in $`|\xi|\le1/2`$, so $`\rho_{low}(D)\theta_r=\theta_r`$. By Lemma 10 with $`R=r_1`$, $`\nu(A_r)\le C\int\theta_rd\nu\le C\int\theta_rw+Cr_1L^{1/8}\le Cr_1L^{1/6}`$. $`\square`$

## 8. Amplitude of the waves

The positive zeros of $`s`$ are $`k_n=\sqrt{n\pi}`$, $`n\ge1`$, all simple, since $`\frac{d}{dq}\sin(q^2)=2k_n(-1)^n\neq0`$ at $`k_n`$. All $`k_n\gt 1`$.

**Lemma 12.** Let $`\varrho`$ be a smooth radial symbol supported in an annulus $`|q-k_n|\lt \epsilon`$ that contains no other zero of $`s`$ and lies in $`q\gt 1`$. Let $`z=\varrho(D)\eta`$. Then, with $`C`$ depending on $`\varrho`$ and $`n`$,

```math
|z(x)|\le C(1+d(x))^{1/20}\ \ (L/4\le|x|\le L),\qquad|z(x)|\le C(|x|^{-1/2}L^{1/6}+L^{1/20})\ \ (1\le|x|\le3L/4).
```

*Proof.* Let $`f=(\Delta+k_n^2)z`$. Its symbol is $`(k_n^2-q^2)\varrho=\sum_km_kt_k`$ with $`m_k=(k_n^2-q^2)\varrho\rho_k/s`$. This uses $`\sum\rho_k^2=1`$. The $`m_k`$ are smooth with compact support, because the zero of $`s`$ at $`k_n`$ is simple. Only finitely many are nonzero, all with $`k\ge0`$, since $`\varrho`$ is supported in $`q\gt 1`$ and $`\rho_k`$ in $`q\le2^{k+1}`$. So $`f=\sum_km_k(D)T_k\eta`$. The kernel of $`m_k(D)`$ is rapidly decreasing and $`D(x)\le D(y)+|x-y|`$. By Cauchy–Schwarz

```math
\int D^\gamma|f|^2dx\le C\sum_k\int D(y)^\gamma|T_k\eta(y)|^2dy .
```

Where $`D(y)\ge2\ell_k`$ we have $`u\ge2\ell_k`$, so $`\chi_f^k=\chi\ge D^\gamma`$. Proposition 9 bounds this part by $`CL`$. Where $`D(y)\le2\ell_k`$, Lemma 8(a) and (4.3) with $`\Lambda=\ell_k`$ bound it by $`CL`$. As $`u\le2D`$ on $`D_L`$, we get $`\int_{D_L}\chi|f|^2dx\le CL`$.

The function $`z`$ is radial and smooth. With $`r=|x|`$ and $`b=\sqrt r\,z`$ the equation $`z''+z'/r+k_n^2z=f`$ becomes

```math
b''+\Big(k_n^2+\frac1{4r^2}\Big)b=\sqrt r\,f .
```

Let $`H=(b'^2+k_n^2b^2)^{1/2}`$. Then $`|H'|\le\sqrt r|f|+\frac{|b|}{4r^2}\le\sqrt r|f|+\frac{H}{4k_nr^2}`$ wherever $`H\gt 0`$, and $`H`$ is Lipschitz with this bound almost everywhere. Since $`\int_1^\infty r^{-2}dr=1`$, Gronwall's inequality gives for all $`r,r'\in[1,L]`$

```math
H(r)\le C\Big(H(r')+\Big|\int_{r'}^r\sqrt\tau|f(\tau)|d\tau\Big|\Big),\qquad\Big|\int_{r'}^r\sqrt\tau|f|d\tau\Big|\le C\sqrt L\,\Big|\int_{r'}^ru^{-\gamma}d\tau\Big|^{1/2}.
```

The second bound is Cauchy–Schwarz with $`\int\chi|f|^2\tau\,d\tau\le CL`$.

*Outer range.* Take $`r'=L`$. By Lemma 1 and Lemma 11, $`|z|+|\nabla z|\le CL^{-1}\sum_j(1+j)^{-N}L(1+j)^{1/6}\le C`$ at $`|x|=L`$. So $`H(L)\le C\sqrt L`$. Since $`u\ge1+L-\tau`$, $`\int_r^Lu^{-\gamma}d\tau\le10(1+L-r)^{1/10}`$. Hence $`\sqrt r|z(r)|\le CH(r)\le C\sqrt L(1+L-r)^{1/20}`$. For $`r\ge L/4`$ this is the first claim.

*Inner range.* Take $`r'=1`$. By Lemma 11, $`|z|+|\nabla z|\le C\sum_{j\ge0}(1+j)^{-N}(1+j)L^{1/6}\le CL^{1/6}`$ at $`|x|=1`$. So $`H(1)\le CL^{1/6}`$. For $`\tau\le3L/4`$, $`u\ge L/4`$, so $`\int_1^ru^{-\gamma}d\tau\le CrL^{-\gamma}`$. Hence $`\sqrt r|z(r)|\le C(L^{1/6}+\sqrt{rL}\,L^{-9/20})`$, which is the second claim. $`\square`$

## 9. Proof of Theorem B

**Proposition 13.** Let $`\phi_0\in C_c^\infty(\mathbb R)`$. For every $`\varepsilon\gt 0`$ there are $`R_0,D_0`$ such that for $`R_0\le R\le L-D_0`$ the function $`\phi(x)=\phi_0(|x|-R)`$ satisfies $`|\int\phi\,d\eta|\le\varepsilon R(1+L-R)^{1/6}`$.

*Proof.* Let $`D=1+L-R`$. Take $`R_0`$ and $`D_0`$ larger than twice the size of the support of $`\phi_0`$ plus 2. Let $`Q\ge2`$, to be chosen. Let $`H_Q(q)=H_1(q/Q)`$ with $`H_1`$ smooth, $`H_1=1`$ on $`[0,1]`$, $`H_1=0`$ on $`[2,\infty)`$. Choose disjoint small annuli around the $`k_n\lt 2Q+1`$ as in Lemma 12 and smooth cutoffs $`\varrho_n`$ supported there with $`\varrho_n=1`$ near $`k_n`$. Then

```math
1=(1-H_Q)+\rho_{low}+\sum_nH_Q\varrho_n+\rho_{mid},\qquad\rho_{mid}=H_Q\Big(1-\rho_{low}-\sum_n\varrho_n\Big).
```

The symbol $`\rho_{mid}/s`$ is smooth with compact support in $`q\ge1/2`$.

*High part.* The kernel of $`H_Q(D)`$ is $`Q^2h(Qx)`$ with $`h`$ Schwartz and $`\int h=1`$. Since $`\phi`$ is Lipschitz with a constant independent of $`R`$ and is supported in an annulus of bounded width about $`|x|=R`$, $`|(1-H_Q)(D)\phi(x)|\le C_NQ^{-1}(1+||x|-R|)^{-N}`$. With Lemma 11 the pairing with $`\eta`$ is at most $`C_1Q^{-1}RD^{1/6}`$, where $`C_1`$ depends only on $`\phi_0`$. Choose $`Q`$ with $`C_1/Q\le\varepsilon/2`$. From now on constants may depend on $`Q`$ and $`\phi_0`$.

*Case $`R\ge L/2`$.* Low part. We have $`|\widehat\phi(q)|=|2\pi\int\phi_0(r-R)J_0(qr)r\,dr|\le CR\min(1,(qR)^{-1/2})`$. As in Lemma 5 the pairing is at most $`C\sqrt{\mathcal E(\eta)R}\le CR`$. Ring parts. By Lemma 12 for the symbols $`H_Q\varrho_n`$ each is at most $`CR\,D^{1/20}`$. Middle part. It is $`\sum_k\langle g_k,T_k\eta\rangle`$ with $`g_k=(\rho_{mid}\rho_k/s)(D)\phi`$, a finite sum over $`k\ge-1`$. We have $`|g_k(x)|\le C_N(1+||x|-R|)^{-N}`$, so $`\|g_k\|\le C\sqrt R`$. Where $`D(x)\ge D/2`$ and $`D\ge4\max\ell_k`$ we have $`\chi_f^k=\chi\ge cD^\gamma`$. By Proposition 9 this region contributes at most $`C\sqrt{RL}\,D^{-\gamma/2}`$. Where $`D(x)\lt D/2`$ we have $`|x|\ge R+D/2-1`$. There $`|T_k\eta(x)|\le C\sqrt L|x|^{-1/2}D(x)^{1/6}(1+(|x|-L)_+)^{-20}`$ by Lemma 1 and (4.2), so this region contributes at most $`C\sqrt{RL}\,D^{-1}`$. In total

```math
\Big|\int\phi\,d\eta\Big|\le\tfrac\varepsilon2RD^{1/6}+CR(1+D^{1/20}+D^{-9/20}).
```

For $`D\ge D_0`$ large the right side is at most $`\varepsilon RD^{1/6}`$.

*Case $`R\le L/2`$.* Then $`D\ge L/2`$. The low part is at most $`CRL^{1/8}`$ by Lemma 10. The ring parts are at most $`CR(R^{-1/2}L^{1/6}+L^{1/20})`$ by Lemma 12. The middle part is at most $`C\sqrt{RL}\,L^{-9/20}=CR^{1/2}L^{1/20}`$ by the same argument. In total

```math
\Big|\int\phi\,d\eta\Big|\le\tfrac\varepsilon2RD^{1/6}+CRL^{1/6}\big(L^{-1/24}+L^{-7/60}+R^{-1/2}\big).
```

Since $`L\ge2R\ge2R_0`$, the right side is at most $`\varepsilon RD^{1/6}`$ for $`R_0`$ large. $`\square`$

*Proof of Theorem B.* Let $`\delta\in(0,1/2)`$. Choose smooth $`\phi_0^\pm`$ with values in $`[0,1]`$, $`\phi_0^-\le1_{(-\omega/2,\omega/2)}\le\phi_0^+`$ and $`\int|\phi_0^\pm-1_{(-\omega/2,\omega/2)}|\le\delta\omega`$. With $`\phi^\pm(x)=\phi_0^\pm(|x|-R)`$ we have $`\int\phi^-d\nu\le\nu(\{||x|-R|\lt \omega/2\})\le\int\phi^+d\nu`$. On the support of $`\phi^\pm`$ the quantities $`w(x)`$ and $`|x|`$ differ from $`w(R)`$ and $`R`$ by factors that tend to one as $`R\to\infty`$ and $`L-R\to\infty`$, uniformly in $`L`$. So $`\int\phi^\pm w=2\pi R\,w(R)\int\phi_0^\pm\,(1+o(1))`$. By Proposition 13, $`\int\phi^\pm d\eta=o(1)\,R(1+L-R)^{1/6}=o(1)\,R\,w(R)`$. Divide by $`2\pi R\omega w(R)`$, take first $`R_0,D_0`$ large and then $`\delta`$ small. $`\square`$

Theorem A and the corollary follow as stated in Section 0. $`\square`$

## 10. Hypotheses, scope and what stays open

- The numerical tests in the checker do not confirm the theorem. The bound compares $`d^{1/20}`$ with $`d^{1/6}`$, and this gap opens far beyond the pupil sizes that can be computed.
- The proof is not effective in practice. It gives no numerical value for $`R_0`$, $`D_0`$ or $`\sup N(L)`$.
- The threshold $`1/2`$ plays no role. Any fixed $`\omega\gt 0`$ gives a finite supremum.
- The choice $`\gamma=9/10`$ is one of many. The proof uses $`\gamma\lt 1`$ (concavity, low frequencies), $`\gamma\gt 4/5`$ (Lemma 10: $`1/2-5\gamma/12\lt 1/6`$) and $`\gamma\gt 2/3`$ (Lemma 12: $`(1-\gamma)/2\lt 1/6`$).
- Theorem A does not exclude gaps near the center or near the rim. By the proposal's result there is always a gap just inside the rim.
- The exact value of $`\sup N(L)`$, a description of the gaps near the rim, and the question whether gaps of width smaller than any fixed $`\omega`$ exist in the bulk stay open.

## Sources used in the proof

B. Dyda, *Fractional calculus for power functions*, arXiv 1103.3387, Theorem 1 (the formula for $`p=\alpha/2`$ is attributed there to Getoor). The question, the optimality test and earlier versions of the bounds in Lemmas 2 and 5 are in the proposal analysis (issue 11024, its proof.md, https://github.com/DelicateNorman/scintillation-rim-weight/blob/95eba9db5784f36385bf676315dfac90bf6d1330/proof.md , Sections 3, 4, 17 and 18). They are proved again here in the form needed.
