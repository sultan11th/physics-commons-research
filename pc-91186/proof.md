# Bounded detunings reach the ideal subradiant exponent

## 0. Results

Notation. $`a=\pi/2`$, $`L=\log(1+\sqrt2)`$, $`\kappa_0=2/\pi^3`$, all logarithms natural. $`H`$, $`\gamma_N(B)`$ and $`E(B)`$ are as in the question. The width of an eigenvalue $`\lambda`$ is $`-2\,\mathrm{Im}\,\lambda`$.

**Theorem 1 (design).** Let $`r\ge10`$, $`n=4r`$, let $`K`$ be odd with $`1\le K\le n/20`$, and let $`t\in\{0,1,2,3\}`$. Put $`N=n+2K-1+t`$ and $`\beta=K/n`$. There are real detunings $`d_0,\dots,d_{N-1}`$ for which $`H`$ has an eigenvalue of width $`w`$ with

```math
0\lt w\le 518400\,N^5e^{-2Ln},\qquad \max d-\min d\le \mathcal B(T),\quad T=\log(12.2/\beta),
```

```math
\mathcal B(T)=\tfrac{2}{\pi^3}T^3+2.13\,T^2+0.87\,T+9.7 .
```

**Theorem 2 (answer).** For $`0\lt b\le1/24`$ put $`B(b)=\mathcal B(\log(12.2/b))`$. For every $`N\ge600`$ there are detunings of spread at most $`B(b)`$ with an eigenvalue of width at most $`518400N^5e^{12L}e^{-2L(1-2b)N}`$. Hence $`E(B(b))\ge2L(1-2b)`$. Together with $`E(B)\le2L`$ this gives

```math
\lim_{B\to\infty}E(B)=2\log(1+\sqrt2).
```

**Theorem 3 (rate).** Put $`\tau=(\pi^3B/2)^{1/3}`$. There is an absolute constant $`c\gt 0`$ such that for every $`B\ge0`$

```math
\frac{c\,e^{-\tau}}{1+\tau}\le 2L-\limsup_{N\to\infty}\frac{-\log\gamma_N(B)}{N}\le 2L-E(B)\le 48.8\,L\,e^{12}e^{-\tau}.
```

So $`\log\frac1{2L-E(B)}=(\pi^3B/2)^{1/3}+O(\log(2+B))`$.

The left inequality of Theorem 3 was first given in the note attached to the question (Section 11 there). Section 6 gives a proof of our own that avoids the slit used there. The certificate of Lemma 2 and the bound $`E(B)\le2L`$ are also in that note. The rest is new.

## 1. Setting

**Alternating basis.** Conjugation by $`\mathrm{diag}((-1)^j)`$ multiplies $`H_{jk}`$ by $`(-1)^{j-k}`$ and changes no eigenvalue. After it the entry at distance $`q\ge1`$ is

```math
h_q=-\frac{12}{\pi^3}\,\frac{(-i)^q(1-iaq)}{q^3},
```

because $`x=aq`$, $`e^{ix}=i^q`$ and $`3/(2a^3)=12/\pi^3`$. Write $`J_q=\mathrm{Re}\,h_q`$, $`J_0=0`$, $`\Gamma_q=-2\,\mathrm{Im}\,h_q`$, $`\Gamma_0=1`$. With the Toeplitz matrices $`J=(J_{|j-k|})`$ and $`\Gamma=(\Gamma_{|j-k|})`$ the matrix is $`D+J-\frac i2\Gamma`$, where $`D=\mathrm{diag}(d_j)`$. Explicitly $`J_q=-\frac{12}{\pi^3}(-1)^{q/2}q^{-3}`$ for even $`q`$ and $`J_q=\frac{6}{\pi^2}(-1)^{(q-1)/2}q^{-2}`$ for odd $`q`$. Therefore

```math
\sigma:=\sum_{q\ge1}|J_q|=\frac{6}{\pi^2}\cdot\frac{\pi^2}{8}+\frac{12}{\pi^3}\cdot\frac{\zeta(3)}{8}\le0.8082. \tag{1.1}
```

**Radiation.** For a vector $`u`$ put $`P(z)=\sum_{j=0}^{N-1}u_jz^j`$ and let $`A=\{|z|=1,\ \mathrm{Re}\,z\le0\}`$. Since $`\frac34\int_{-1}^1(1-s^2)e^{ixs}ds=3(\sin x-x\cos x)/x^3`$, which is $`-2\,\mathrm{Im}\,H_{jk}`$ at $`x=a|j-k|`$ (and $`1`$ at $`x=0`$),

```math
g(u):=u^*\Gamma u=\frac34\int_{-1}^1(1-s^2)\,|P(-e^{ias})|^2ds\le\max_A|P|^2. \tag{1.2}
```

The points $`-e^{ias}`$ run through $`A`$. A nonzero polynomial has finitely many zeros, so $`\Gamma`$ is positive definite.

**Lemma 1 (the map $`F`$).** Let $`F(z)=(1+z+\sqrt{1+z^2})/\sqrt2`$ on $`\mathbb C\setminus A`$, with the root equal to $`1`$ at $`z=0`$. Then:
(a) $`F`$ is a conformal bijection of $`\hat{\mathbb C}\setminus A`$ onto $`\{|F|\gt 1\}\cup\{\infty\}`$, and both boundary values of $`F`$ on $`A`$ have modulus 1.
(b) $`F+z/F=\sqrt2(1+z)`$.
(c) $`|F|\le\sqrt2`$ on $`\{|z|\le1,\mathrm{Re}\,z\le0\}`$ and $`|F|\le1+\sqrt2=F(1)`$ on $`|z|=1`$.
(d) For $`0\le s\le1`$ the function $`F(-s)`$ decreases from $`\sqrt2`$ to $`1`$ and $`F(-s)\ge\sqrt2e^{-s}`$. For $`0\lt s\le1`$ we have $`\sqrt2\le F(s)\le\sqrt2e^{s}`$.

*Proof.* (b) $`F`$ is a root of $`X^2-\sqrt2(1+z)X+z=0`$, whose discriminant is $`2(1+z)^2-4z=2(1+z^2)`$. The other root is $`z/F`$.
(a) The equation can be solved for $`z`$: $`z=X(X-\sqrt2)/(\sqrt2X-1)`$, so $`z/X=(X-\sqrt2)/(\sqrt2X-1)`$. Now $`|X-\sqrt2|^2-|\sqrt2X-1|^2=1-|X|^2`$. So $`|X|\gt 1`$ implies $`|z/X|\lt 1`$, and $`|X|=1`$ implies $`|z/X|=1`$. If both roots have modulus 1, then $`|z|=1`$ and $`\sqrt2|1+z|\le2`$, so $`z\in A`$. If $`z\in A`$, $`z=e^{i\theta}`$ with $`\cos\theta\le0`$, then $`1+z=2\cos(\theta/2)e^{i\theta/2}`$ and $`1+z^2=2\cos\theta\,e^{i\theta}`$, so the roots are $`e^{i\theta/2}(\sqrt2\cos(\theta/2)\pm i\sqrt{-\cos\theta})`$, of squared modulus $`2\cos^2(\theta/2)-\cos\theta=1`$. Hence for $`z\notin A`$ exactly one root has modulus above 1. The function $`F`$ is continuous on the connected set $`\mathbb C\setminus A`$, $`|F|\ne1`$ there, and $`F(0)=\sqrt2`$. So $`F`$ is always that root. The value $`X`$ determines $`z`$, so $`F`$ is injective, and every $`|X|\gt 1`$ gives a $`z`$ outside $`A`$. At infinity $`F(z)\sim\sqrt2z`$ (follow the positive axis), so infinity corresponds to infinity.
(c) On $`|z|=1`$, $`|F|\le(2+\sqrt2)/\sqrt2`$. In the half disk $`F`$ is analytic. On its boundary part $`A`$ the modulus is 1. On the part $`z=iy`$, $`|y|\le1`$, with $`p=\sqrt{1-y^2}`$, $`|F|^2=((1+p)^2+y^2)/2=1+p\le2`$. The maximum principle gives the claim.
(d) $`F(-s)/\sqrt2=(1-s+\sqrt{1+s^2})/2`$ has derivative $`(-1+s/\sqrt{1+s^2})/2\lt 0`$, is at least $`1-s/2`$, and $`1-s/2-e^{-s}`$ is concave, zero at 0 and positive at 1, hence nonnegative on $`[0,1]`$. Also $`1\le F(s)/\sqrt2\le1+s/2+s^2/4\le1+s\le e^s`$ for $`0\lt s\le1`$. $`\square`$

**Lemma 2 (certificate).** Let $`u\ne0`$ be real with $`(D+J)u=0`$, $`D`$ real diagonal. Then $`H`$ has an eigenvalue of width $`w`$ with $`0\lt w\le N\,g(u)/|u|^2`$.

*Proof.* Let $`M=D+J-\frac i2\Gamma`$. For an eigenvector $`v`$ of $`M`$ with eigenvalue $`\lambda`$ the width is $`v^*\Gamma v/|v|^2\gt 0`$. So $`M`$ is invertible. Let $`w`$ be the least width and $`R=M^{-1}`$. From $`R-R^*=R(M^*-M)R^*=iR\Gamma R^*`$ we get $`\mathrm{Im}R:=(R-R^*)/(2i)=\frac12R\Gamma R^*\ge0`$. Its trace is $`\sum_i\mathrm{Im}(1/\lambda_i)=\sum_i\frac{w_i/2}{|\lambda_i|^2}\le\sum_i\frac2{w_i}\le\frac{2N}w`$, since $`|\lambda_i|\ge w_i/2`$. Now $`Mu=-\frac i2\Gamma u`$, so $`|u|^2=u^*RMu=-\frac i2u^*R\Gamma u`$. Cauchy–Schwarz gives $`|u|^4\le\frac14\,(u^*\Gamma u)(u^*R\Gamma R^*u)=\frac12g(u)\,u^*(\mathrm{Im}R)u\le g(u)|u|^2N/w`$. $`\square`$

If all $`u_j\ne0`$, then $`D`$ with $`d_j=-(Ju)_j/u_j`$ satisfies the hypothesis. So we need a polynomial that is tiny on $`A`$ and for which $`(Ju)_j/u_j`$ stays bounded.

## 2. Log-concave amplitudes have bounded detunings

A finite sequence $`c_0,\dots,c_m`$ of positive numbers is log-concave if $`c_j^2\ge c_{j-1}c_{j+1}`$ for $`0\lt j\lt m`$. It is palindromic if $`c_j=c_{m-j}`$.

**Proposition 3.** Let $`c_0,\dots,c_m`$, $`m\ge1`$, be positive, palindromic and log-concave, $`P(z)=\sum c_jz^j`$, $`R_1=c_1/c_0\ge2`$, $`T=\log R_1`$. Suppose $`\max_A|P|\le c_0`$ and

```math
0\le P(-s)\le\frac{5c_0}{1+sR_1}\qquad(0\le s\le1). \tag{2.1}
```

Then the numbers $`d_j=-(Jc)_j/c_j`$ satisfy

```math
\max d-\min d\le\frac{12}{\pi^3}\Big[\frac{T^3}6+5.5T^2+\Big(1+\frac{a^2}2\Big)T+1+5.5a^2\Big]+1+\sqrt2+2\sigma\le\mathcal B(T).
```

*Proof.* $`J`$ is a symmetric Toeplitz matrix and $`c`$ is palindromic, so $`d_j=d_{m-j}`$ and we may take $`j\le m/2`$. A positive palindromic log-concave sequence is nondecreasing up to the middle. Split $`(Jc)_j=\sum_{q=1}^jJ_qc_{j-q}+\sum_{q=1}^{m-j}J_qc_{j+q}`$. The first sum is at most $`\sigma c_j`$ in absolute value.

*Contour.* Put $`U(\zeta)=\sum_{q=1}^{m-j}c_{j+q}\zeta^q`$. From $`q^{-2}=\int_0^1y^{q-1}\log\frac1y\,dy`$ and $`q^{-3}=\frac12\int_0^1y^{q-1}\log^2\frac1y\,dy`$,

```math
\sum_qh_qc_{j+q}=-\frac{12}{\pi^3}\int_0^1\Big(\frac12\log^2\frac1y-ia\log\frac1y\Big)U(-iy)\frac{dy}y .
```

In the closed third quadrant write $`\zeta=se^{i\theta}`$, $`-\pi\le\theta\le-\pi/2`$, and $`\ell(\zeta)=\log\frac1s-i(\theta+a)`$. This function is analytic inside and equals $`\log\frac1y`$ at $`\zeta=-iy`$. The integrand is $`p(\zeta)U(\zeta)d\zeta/\zeta`$ with $`p=\frac12\ell^2-ia\ell`$, and $`U(\zeta)/\zeta`$ is a polynomial. The logarithmic singularity at 0 is integrable, so Cauchy's theorem moves the path to the segment from $`0`$ to $`-1`$ followed by the arc from $`-1`$ to $`-i`$. On the segment $`\ell=\Lambda+ia`$ with $`\Lambda=\log\frac1s`$, and $`p=\frac12(\Lambda^2+a^2)`$ is real. On the arc $`\theta=-(a+\varphi)`$, $`0\le\varphi\le a`$, we have $`\ell=i\varphi`$, $`p=a\varphi-\frac12\varphi^2\ge0`$, and $`d\zeta/\zeta=i\,d\theta`$. Taking real parts,

```math
\sum_qJ_qc_{j+q}=-\frac{12}{\pi^3}\Big[\int_0^1\frac{\Lambda^2+a^2}2U(-s)\frac{ds}s-\int_0^a\Big(a\varphi-\frac{\varphi^2}2\Big)\mathrm{Im}\,U(e^{-i(a+\varphi)})d\varphi\Big]. \tag{2.2}
```

*Arc.* For $`\zeta\in A`$, $`\zeta^jU(\zeta)=P(\zeta)-\sum_{i\le j}c_i\zeta^i`$. Since $`c_0\le\dots\le c_j`$, multiplication by $`1-\zeta`$ and the triangle inequality give $`|1-\zeta||\sum_{i\le j}c_i\zeta^i|\le c_0+\sum_{i=1}^j(c_i-c_{i-1})+c_j=2c_j`$, and $`|1-\zeta|\ge\sqrt2`$. So $`|U|\le(\sqrt2+1)c_j`$ on $`A`$. As $`\int_0^a(a\varphi-\varphi^2/2)d\varphi=a^3/3`$ and $`\frac{12}{\pi^3}\cdot\frac{a^3}3=\frac12`$, the arc contributes at most $`\frac12(1+\sqrt2)c_j`$ in absolute value.

*Segment.* Let $`0\lt s\le1`$ and $`R=c_{j+1}/c_j\le R_1`$.
Case 1, $`sR\le1`$. By log-concavity $`c_{j+q}s^q`$ is nonincreasing in $`q\ge0`$. The alternating sum $`U(-s)`$ lies in $`[-c_{j+1}s,0]`$, hence in $`[-c_j\min(1,sR_1),0]`$.
Case 2, $`sR\gt 1`$. Then $`sR_1\gt 1`$. For $`1\le i\le j`$, $`c_i/c_{i-1}\ge R`$, so $`c_is^i`$ is nondecreasing for $`0\le i\le j`$. The alternating sum $`V=\sum_{i\le j}c_i(-s)^{i-j}`$ has its largest term at $`i=j`$, so $`0\le V\le c_j`$. Moreover $`U(-s)=(-1)^js^{-j}P(-s)-V`$. If $`j\ge1`$, then $`c_js^j\ge c_1s=c_0sR_1`$, so by (2.1) $`s^{-j}P(-s)\le5c_0s^{-j}\le5c_j/(sR_1)`$. If $`j=0`$, (2.1) gives the same bound directly.
In both cases, with $`x=sR_1`$,

```math
-\min(1,x)-\frac5x\mathbf 1_{x\gt 1}\le\frac{U(-s)}{c_j}\le\frac5x\mathbf 1_{x\gt 1}. \tag{2.3}
```

*Integrals.* Splitting at $`s=1/R_1`$ and substituting $`\Lambda=T+v`$ in the inner part,

```math
I_1=\int_0^1\frac{\Lambda^2+a^2}2\min(1,sR_1)\frac{ds}s=\frac{T^3}6+\frac{a^2T}2+\frac12(T^2+2T+2+a^2),
```

```math
I_2=\int_{1/R_1}^1\frac{\Lambda^2+a^2}2\cdot\frac5{sR_1}\frac{ds}s\le\frac52(T^2+a^2)\int_0^Te^{\Lambda-T}d\Lambda\le\frac52(T^2+a^2).
```

So the segment part of $`\sum_qJ_qc_{j+q}/c_j`$ lies in $`[-\frac{12}{\pi^3}I_2,\frac{12}{\pi^3}(I_1+I_2)]`$, an interval of length $`\frac{12}{\pi^3}(I_1+2I_2)`$. The other parts lie in an interval of length $`2\sigma+1+\sqrt2`$, the same for all $`j`$. Adding gives the first bound. The numbers $`\frac{12}{\pi^3}\cdot5.5\le2.13`$, $`\frac{12}{\pi^3}(1+\frac{a^2}2)\le0.87`$ and $`\frac{12}{\pi^3}(1+5.5a^2)+1+\sqrt2+2\sigma\le9.7`$ give the second. $`\square`$

## 3. The polynomial

Let $`r\ge10`$, $`n=4r`$, $`K`$ odd, $`1\le K\le n/20`$, $`D=n+2K`$, $`\nu=K(1-K/D)`$. As $`D\ge2K`$, $`K/2\le\nu\le K`$.

**Step 1, the base.** $`S(z)=F(z)^n+(z/F(z))^n`$. By Lemma 1(b), $`F^2+(z/F)^2=2(1+z)^2-2z=2z\omega`$ with $`\omega=1+z+1/z`$, and the product of the two squares is $`z^2`$. Hence $`S=2z^{2r}T_{2r}(\omega)`$ with the Chebyshev polynomial $`T_{2r}`$. Its zeros are $`\pm\cos\theta_i`$, $`\theta_i=(2i-1)\pi/(4r)`$, $`1\le i\le r`$, so

```math
S(z)=4^r\prod_{i=1}^r\big[(1+z+z^2)^2-\cos^2\theta_i\,z^2\big]=4^r\prod_{i=1}^r\big[1+2z+(2+\sin^2\theta_i)z^2+2z^3+z^4\big].
```

Each factor is positive, palindromic and log-concave, because $`4\ge2+\sin^2\theta_i`$ and $`(2+\sin^2\theta_i)^2\ge4`$. Products of polynomials with positive log-concave coefficients again have such coefficients. This is the classical closure of the class PF$`_2`$ (Pólya frequency sequences of order 2) under convolution. For completeness: extend a sequence by zeros and let $`\mathbf T_c=(c_{j-k})_{j,k\in\mathbb Z}`$. If $`c`$ is positive on an interval of indices and log-concave there, the ratio $`c_{i}/c_{i-1}`$ is nonincreasing on the support, so $`c_pc_q\ge c_{p+h}c_{q-h}`$ whenever $`q-h\le p,q\le p+h`$, $`h\ge0`$. This says that every $`2\times2`$ minor of $`\mathbf T_c`$ is nonnegative. The product of two polynomials has the matrix $`\mathbf T_c\mathbf T_{c'}`$, and by the Cauchy–Binet formula its $`2\times2`$ minors are sums of products of such minors (finite sums, because the supports are finite). So they are nonnegative, and the minor with entries $`C_j,C_{j-1},C_{j+1},C_j`$ is $`C_j^2-C_{j-1}C_{j+1}\ge0`$. The coefficients of the product are positive because those of the factors are. So $`S=\sum_{l=0}^na_lz^l`$ with $`a_l\gt 0`$ log-concave and $`a_l=a_{n-l}`$. Further facts:
- $`|S|\le2`$ on $`A`$, by Lemma 1(a).
- For $`0\le s\le1`$: $`F(-s)^n\le S(-s)\le2F(-s)^n`$, since $`n`$ is even and $`0\le s/F(-s)\le1\le F(-s)`$.
- For $`0\lt s\le1`$: $`S(s)\le2F(s)^n`$, since $`s/F(s)\le1\le F(s)`$.
- $`a_{n/2}\ge S(1)/(n+1)\ge e^{Ln}/(n+1)`$, since the middle coefficient is the largest.

**Step 2, opening a gap at both ends.** Put for $`K\le p\le n+K`$

```math
e_p=a_{p-K}\Big(1-\frac Kp\Big)\Big(1-\frac K{D-p}\Big)
```

and $`e_p=0`$ for other $`p`$. Then $`e_p=e_{D-p}\le a_{p-K}`$, and $`e_p\gt 0`$ exactly for $`K\lt p\lt n+K`$. The function $`\log(1-K/p)=\log(p-K)-\log p`$ is concave for $`p\gt K`$, so $`e_p`$ is log-concave on its support. Since $`\frac1{p(D-p)}=\frac1D(\frac1p+\frac1{D-p})`$, the weight equals $`1-\nu(\frac1p+\frac1{D-p})`$. With $`I(z)=\int_0^z\zeta^{K-1}S(\zeta)d\zeta=\sum_la_lz^{l+K}/(l+K)`$ this says

```math
e(z):=\sum_pe_pz^p=z^KS(z)-\nu\big[I(z)+z^DI(1/z)\big].
```

Let $`\kappa=-\nu I(-1)=\nu\int_0^1s^{K-1}S(-s)ds\gt 0`$ ($`K-1`$ is even) and

```math
\hat E(z)=\kappa(1+z^D)-e(z)=-z^KS(z)+\nu\big[(I(z)-I(-1))+z^D(I(1/z)-I(-1))\big]. \tag{3.1}
```

*On $`A`$.* Any $`z\in A`$ and $`1/z\in A`$ are joined to $`-1`$ inside $`A`$ by an arc of length at most $`\pi/2`$, where $`|\zeta^{K-1}S|\le2`$. So $`|\hat E|\le2+2\pi\nu\le2+2\pi K`$ on $`A`$.
*On $`[-1,0]`$.* Let $`0\lt s\le1`$. $`K`$ is odd and $`D,n`$ are even, so $`-(-s)^KS(-s)=s^KS(-s)`$ and $`I(-s)-I(-1)=\int_s^1x^{K-1}S(-x)dx`$. Also $`I(-1/s)-I(-1)=-\int_1^{1/s}y^{K-1}S(-y)dy`$, and with $`y=1/x`$ and $`S(-1/x)=x^{-n}S(-x)`$ this is $`-\int_s^1x^{-D}x^{K-1}S(-x)dx`$. Hence

```math
\hat E(-s)=s^KS(-s)+\nu\int_s^1x^{K-1}S(-x)\Big(1-\Big(\frac sx\Big)^D\Big)dx\ \in\ [0,\ s^KS(-s)+\kappa].
```

Because $`F(-x)`$ decreases, $`s^KS(-s)\le2s^KF(-s)^n\le2K\int_0^sx^{K-1}F(-x)^ndx\le2K\kappa/\nu\le4\kappa`$. So

```math
0\le\hat E(-s)\le5\kappa\qquad(0\le s\le1), \tag{3.2}
```

where $`s=0`$ is clear from $`\hat E(0)=\kappa`$.

**Step 3, the pole.** We claim that $`\hat E`$ has a zero $`\rho\in(0,1)`$. We have $`\hat E(0)=\kappa\gt 0`$. Next, $`\kappa\le\max_{[0,1]}S(-s)\cdot\nu/K\le2\cdot2^{n/2}`$, and $`e(1)\ge e_{D/2}=a_{n/2}\big(\frac{n}{n+2K}\big)^2\ge\frac{e^{Ln}}{1.21(n+1)}`$. For $`n\ge40`$, $`\frac{2.4^n}{1.21(n+1)}\gt 4\cdot2^{n/2}`$ (true at $`n=40`$, and the quotient of the two sides increases with $`n`$), and $`e^L\gt 2.4`$. So $`\hat E(1)=2\kappa-e(1)\lt 0`$. Fix a zero $`\rho`$. As $`z^D\hat E(1/z)=\hat E(z)`$, $`1/\rho`$ is a zero too. Therefore

```math
P_0(z)=\frac{\hat E(z)}{(1-z/\rho)(1-\rho z)}=\sum_{j=0}^{D-2}c_jz^j
```

is a palindromic polynomial of degree $`D-2`$ with $`c_0=\kappa`$.

**Lemma 4.** $`c_j\gt 0`$ for $`0\le j\le D-2`$, and $`c`$ is log-concave.

*Proof.* Put $`\eta=\rho+1/\rho\gt 2`$ and $`c_{-1}=c_{D-1}=0`$. Comparing coefficients of $`z^{j+1}`$ in $`(1-\eta z+z^2)P_0=\hat E`$,

```math
\eta c_j-c_{j-1}-c_{j+1}=e_{j+1}\ge0\qquad(0\le j\le D-2). \tag{3.3}
```

Positivity. Suppose the minimum of $`c`$ over $`0..D-2`$ is $`c_i\le0`$. The neighbours are at least $`c_i`$ (this includes the zero boundary values), so $`0\le e_{i+1}\le(\eta-2)c_i\le0`$. Hence $`c_i=0`$ and both neighbours are $`0`$. Repeating this, $`c\equiv0`$, which contradicts $`c_0=\kappa\gt 0`$.
Log-concavity. Let $`\lambda,\mu\gt 0`$ and $`y_j=c_j-\mu\lambda^j`$ for $`-1\le j\le D-1`$. Then $`y_{-1}\lt 0`$, $`y_{D-1}\lt 0`$, and

```math
\eta y_j-y_{j-1}-y_{j+1}=x_j:=e_{j+1}-\mu\phi\lambda^j,\qquad\phi=\eta-\lambda-\lambda^{-1}\qquad(0\le j\le D-2).
```

Suppose there are $`i_1\lt i_2\lt i_3`$ with $`y_{i_1}\gt 0\gt y_{i_2}`$ and $`y_{i_3}\gt 0`$. Let $`i_1'`$ be a maximum point of $`y`$ on $`[-1,i_2]`$. It satisfies $`y\gt 0`$, so $`-1\lt i_1'\lt i_2`$, both neighbours lie in $`[-1,i_2]`$, and $`x_{i_1'}\ge(\eta-2)y_{i_1'}\gt 0`$. In the same way there is $`i_3'\gt i_2`$ with $`x_{i_3'}\gt 0`$. Let $`i_2'`$ be a minimum point of $`y`$ on $`[i_1',i_3']`$. It satisfies $`y\lt 0`$, lies strictly inside, and $`x_{i_2'}\le(\eta-2)y_{i_2'}\lt 0`$. If $`\phi\le0`$, then $`x\ge0`$ everywhere, a contradiction. If $`\phi\gt 0`$, then $`\{j:e_{j+1}\gt \mu\phi\lambda^j\}`$ is a set of consecutive integers, because $`e`$ is log-concave with an interval as support. It contains $`i_1'`$ and $`i_3'`$, hence $`i_2'`$, a contradiction. So $`y`$ never has the sign pattern $`+,-,+`$.
If $`c_j^2\lt c_{j-1}c_{j+1}`$ for some $`1\le j\le D-3`$, take $`\lambda=(c_{j+1}/c_{j-1})^{1/2}`$ and $`\mu`$ with $`c_j\lt \mu\lambda^j\lt (c_{j-1}c_{j+1})^{1/2}`$. Then $`\mu\lambda^{j\pm1}\lt c_{j\pm1}`$, and $`y`$ has the pattern $`+,-,+`$ at $`j-1,j,j+1`$. This is excluded. $`\square`$

**Lemma 5.** $`\rho\gt \beta/12`$ with $`\beta=K/n`$, and $`\kappa\ge\frac12\beta^K2^{n/2}e^{-K}`$.

*Proof.* By Lemma 1(d), $`\kappa\ge\nu\int_0^\beta x^{K-1}F(-x)^ndx\ge\frac\nu K\beta^KF(-\beta)^n\ge\frac12\beta^K2^{n/2}e^{-n\beta}`$, and $`n\beta=K`$. On the other hand $`\kappa\le\kappa(1+\rho^D)=e(\rho)\le\rho^KS(\rho)\le2\rho^K2^{n/2}e^{n\rho}`$. With $`x=\rho/\beta`$, $`n\rho=Kx`$, so $`(xe^x)^K\ge\frac14e^{-K}`$ and $`xe^x\ge4^{-1/K}e^{-1}\ge\frac1{4e}`$. But $`\frac1{12}e^{1/12}\lt \frac1{4e}`$ and $`xe^x`$ increases. So $`x\gt \frac1{12}`$. $`\square`$

## 4. Proof of Theorem 1

Let $`P(z)=(1+z)^tP_0(z)`$, of degree $`D-2+t=N-1`$, with coefficients again called $`c_j`$. They are positive, palindromic and log-concave (product rule of Step 1). Also $`c_0=\kappa`$, and since $`e_1=0`$, (3.3) at $`j=0`$ gives $`R_1=c_1/c_0=\rho+1/\rho+t\ge2`$.

*Hypothesis (2.1).* For $`0\le s\le1`$, $`(1-s)^t(1+ts)\le(1-s)^t(1+s)^t\le1`$. So by (3.2)

```math
0\le P(-s)=\frac{(1-s)^t\hat E(-s)}{(1+s/\rho)(1+\rho s)}\le\frac{5\kappa}{(1+ts)(1+s/\rho)(1+\rho s)}\le\frac{5\kappa}{1+sR_1}.
```

*Arc.* For $`\mathrm{Re}\,z\le0`$ and $`q\gt 0`$, $`|1-qz|\ge1`$. On $`A`$, $`|1+z|\le\sqrt2`$. So

```math
\max_A|P|\le2^{3/2}(2+2\pi K)\le24K. \tag{4.1}
```

This is at most $`c_0=\kappa`$. Indeed $`x(1+\log\frac1x)`$ increases on $`(0,1)`$, so Lemma 5 and $`\beta\le\frac1{20}`$ give $`\kappa\ge\frac12\exp\big(n[\frac12\log2-\beta(1+\log\frac1\beta)]\big)\ge\frac12e^{0.1467n}`$, while $`2^{3/2}(2+2\pi K)\le2^{3/2}(2+\frac{\pi n}{10})`$. The first exceeds the second at $`n=40`$, and also its derivative in $`n`$ is larger there and increasing.

*Spread.* Proposition 3 applies. With $`d_j=-(Jc)_j/c_j`$ the spread is at most $`\mathcal B(\log R_1)`$. By Lemma 5, $`R_1\le\frac1\rho+4\le\frac{12}\beta+4\le\frac{12.2}\beta`$, because $`\beta\le\frac1{20}`$. $`\mathcal B`$ increases.

*Width.* By (3.3) at $`j=\frac D2-1`$ for $`P_0`$, $`\eta c_j\ge e_{D/2}`$, so the largest coefficient of $`P_0`$ is at least $`\frac\rho{1+\rho^2}e_{D/2}\ge\frac\rho2\cdot\frac{e^{Ln}}{1.21(n+1)}\ge\frac{0.4\rho e^{Ln}}{n+1}`$. Multiplication by $`(1+z)^t`$ does not lower the largest coefficient. So $`|c|\ge0.4\rho e^{Ln}/(n+1)`$. Lemma 2, (1.2), (4.1), $`\rho\ge K/(12n)`$ and $`n+1\le N`$ give

```math
0\lt w\le N\,\frac{(24K)^2(n+1)^2(12n)^2}{0.16\,K^2}\,e^{-2Ln}\le518400\,N^5e^{-2Ln}.\qquad\square
```

## 5. Proof of Theorem 2

Let $`N\ge600`$ and $`0\lt b\le1/24`$. Let $`K`$ be the least odd integer with $`K\ge bN`$, so $`K\lt bN+2`$. Choose $`t\in\{0,1,2,3\}`$ with $`n:=N+1-2K-t`$ divisible by 4. Then $`n\le N`$ and $`\beta=K/n\ge b`$. Further $`n\ge N+1-2(bN+2)-3=(1-2b)N-6\ge\frac{11}{12}N-6`$. So $`n\ge40`$, and $`\frac n{20}\ge\frac{11N}{240}-0.3\ge\frac N{24}+2\ge K`$ because $`N\ge552`$. Theorem 1 applies and gives the stated spread and width. Taking $`-\frac1N\log`$ and the lower limit over **all** $`N`$, $`E(B(b))\ge2L(1-2b)`$. $`E`$ is nondecreasing in $`B`$ and $`E(B)\le2L`$ (Theorem 3, or directly Lemma 6 below). As $`b\to0`$ the limit follows. For a loss $`\varepsilon`$ in the exponent take $`b\lt \varepsilon/(4L)`$. The factor $`518400N^5e^{12L}`$ is then absorbed for all large $`N`$, and one finite spread serves all of them. $`\square`$

*Right inequality of Theorem 3.* For $`T\ge0`$,
$`\kappa_0(T+12)^3=\kappa_0T^3+36\kappa_0T^2+432\kappa_0T+1728\kappa_0\ge\mathcal B(T)`$, since $`36\kappa_0\ge2.13`$, $`432\kappa_0\ge0.87`$, $`1728\kappa_0\ge9.7`$. If $`B=\mathcal B(T)`$ with $`T=\log(12.2/b)`$, $`b\le\frac1{24}`$, then $`T\ge\tau-12`$ and $`2L-E(B)\le4Lb=48.8Le^{-T}\le48.8Le^{12}e^{-\tau}`$. It remains to treat $`0\le B\lt \mathcal B(\log292.8)`$. Here $`\mathcal B(\log292.8)\le95.17`$, so $`\tau\le(95.17\,\pi^3/2)^{1/3}\le11.39`$ and the right side is at least $`48.8Le^{0.61}\ge79`$, while $`2L\le1.77`$. (The right side exceeds $`2L`$ as long as $`\tau\lt 12+\log24.4`$, which holds for $`B\lt 225`$.) Since the widths have mean $`1`$, $`\gamma_N(B)\le1`$ and $`E(B)\ge0`$, so $`2L-E(B)\le2L`$ and the inequality holds. $`\square`$

## 6. The lower bound for the deficit

In this section $`C,C_1,\dots`$ and $`c,c_1,\dots`$ are positive absolute constants, $`C`$ and $`c`$ may change from line to line. Fix $`N\ge2`$, $`m=N-1`$, a chain with spread at most $`B`$, an eigenvalue $`\lambda`$ of width $`w`$, and a unit eigenvector $`u`$ in the alternating basis. Let $`P(z)=\sum u_jz^j`$ and $`M=\max_A|P|`$. Then $`w=g(u)`$.

**Lemma 6.** $`w\ge c_1N^{-4}M^2`$ and $`M\ge e^{-Lm}`$. Hence $`\limsup-\frac1N\log\gamma_N(B)\le2L`$.

*Proof.* $`P/F^m`$ is analytic on $`\hat{\mathbb C}\setminus A`$, including infinity, so the maximum principle gives $`|P|\le M|F|^m`$. On $`|z|=1`$ this is at most $`Me^{Lm}`$, and the mean of $`|P|^2`$ there is 1. So $`M\ge e^{-Lm}`$. Let $`|P(z_0)|=M`$, $`z_0\in A`$. If $`|z-z_0|=\delta\le2/N^2`$, a suitable sign of $`\sqrt{1+z_0^2}`$ satisfies $`|\sqrt{1+z^2}-\sqrt{1+z_0^2}|\le|z^2-z_0^2|^{1/2}\le\sqrt{3\delta}`$ (for $`p,q\in\mathbb C`$, $`\min(|p-q|,|p+q|)^2\le|p^2-q^2|`$). For either sign $`(1+z_0\pm\sqrt{1+z_0^2})/\sqrt2`$ has modulus 1. So $`|F(z)|\le1+(\delta+\sqrt{3\delta})/\sqrt2\le1+3.2/N`$, and $`|P(z)|\le e^{3.2}M`$. Cauchy's estimate gives $`|P'|\le e^{3.2}MN^2`$ within distance $`N^{-2}`$ of $`z_0`$. Hence $`|P|\ge M/2`$ on a subarc of $`A`$ of length $`\frac12e^{-3.2}N^{-2}`$ ending at $`z_0`$. In the variable $`s`$ of (1.2) this is an interval of length $`\eta=\frac12e^{-3.2}N^{-2}/a`$ in $`[-1,1]`$, on which $`\int(1-s^2)ds\ge\int(1-|s|)ds\ge\eta^2/2`$. So $`w\ge\frac34\cdot\frac{M^2}4\cdot\frac{\eta^2}2`$. $`\square`$

**Lemma 7.** There are $`C_1`$ and $`C`$ such that for $`r=e^{-t}\le\frac14`$ with $`B\le\kappa_0t^3-C_1(1+t^2)`$

```math
|P(z)|\le C(1+t^3)M2^{m/2}\qquad(|z|\le r/2).
```

*Proof.* Write $`\|f\|_r`$ for the $`L^2`$ mean on $`|z|=r`$. For $`f=\sum f_jz^j`$, $`\|f\|_r^2=\sum|f_j|^2r^{2j}`$. A common shift of $`D`$ moves only $`\mathrm{Re}\lambda`$, so let $`d_j\in[0,B]`$. As $`\lambda`$ is the expectation of the matrix in $`u`$, $`|\lambda-d_j|\le B+C`$, where $`\sum|h_q|\lt \infty`$ is used. Let $`Y_j=\sum_{q=1}^jh_qu_{j-q}`$, $`Z_j=\sum_{q=1}^{m-j}h_qu_{j+q}`$. The eigenvalue equation is $`Z_j+Y_j=(\lambda-d_j+\frac i2)u_j`$. The sequence $`Y_jr^j`$ is a truncated convolution of $`h_qr^q`$ and $`u_jr^j`$, so $`\|Y\|_r\le\sum|h_q|\,\|P\|_r`$. Therefore $`\|Z\|_r\le(B+C)\|P\|_r`$.

Now $`\sum_{j}z^j\sum_{q\ge1}u_{j+q}\omega^q=\sum_ku_k\sum_{j\lt k}z^j\omega^{k-j}=\omega\frac{P(\omega)-P(z)}{\omega-z}`$, which is a polynomial in $`\omega`$ that vanishes at $`\omega=0`$. As in Section 2, with $`p=\frac12\ell^2-ia\ell`$,

```math
Z(z)=-\frac{12}{\pi^3}\int_{\mathcal C}p(\omega)\frac{P(\omega)-P(z)}{\omega-z}d\omega=\mathcal A(z)P(z)-\mathcal E(z),
```

```math
\mathcal A=\frac{12}{\pi^3}\int_{\mathcal C}\frac{p(\omega)d\omega}{\omega-z},\qquad\mathcal E=\frac{12}{\pi^3}\int_{\mathcal C}\frac{p(\omega)P(\omega)d\omega}{\omega-z}.
```

Here $`\mathcal C`$ is either the segment from $`0`$ to $`-i`$, or the segment from $`0`$ to $`-1`$ followed by the arc of $`A`$ from $`-1`$ to $`-i`$. Both give the same $`Z(z)`$ by Cauchy's theorem. For each $`z`$ with $`|z|=r`$ choose the first path if the angle between $`z`$ and $`-i`$ is at least $`\pi/4`$, and the second one otherwise. In the second case the angle between $`z`$ and $`-1`$ is at least $`\pi/4`$. So on the segment, $`|\omega-z|\ge\frac1{\sqrt2}\max(|\omega|,r)`$, and on the arc $`|\omega-z|\ge\frac34`$.

*Size of $`\mathcal A`$.* Parametrize the segment by $`y=|\omega|`$ and write $`\Lambda=\log\frac1y`$, so $`p=\frac12\Lambda^2+O(1+\Lambda)`$. The part $`y\lt r`$ contributes at most $`\frac Cr\int_0^r(1+\Lambda^2)dy\le C(1+t^2)`$. For $`y\gt r`$ write $`\frac{d\omega}{\omega-z}=\frac{dy}y+O\big(\frac r{y^2}\big)dy`$. The error contributes at most $`C(1+t^2)\int_r^1\frac r{y^2}dy\le C(1+t^2)`$. The main part is $`\int_r^1(\frac12\Lambda^2+O(1+\Lambda))\frac{dy}y=\frac{t^3}6+O(1+t^2)`$. The arc contributes $`O(1)`$. Since $`\frac{12}{\pi^3}\cdot\frac16=\kappa_0`$, $`|\mathcal A(z)|\ge\kappa_0t^3-C_2(1+t^2)`$ on the whole circle.
*Size of $`\mathcal E`$.* By Lemma 1(c), $`|P|\le M2^{m/2}`$ on both paths. So $`|\mathcal E|\le CM2^{m/2}\big(1+\int_0^1\frac{1+\Lambda^2}{\max(y,r)}dy\big)\le C(1+t^3)M2^{m/2}`$.
Together $`(\kappa_0t^3-C_2(1+t^2)-B-C)\|P\|_r\le C(1+t^3)M2^{m/2}`$. Choose $`C_1`$ so large that the bracket is at least 1. Finally $`|P(z)|\le\sum|u_j|r^j2^{-j}\le2\|P\|_r`$ for $`|z|\le r/2`$. $`\square`$

*Left inequality of Theorem 3.* Let $`G=\log|F|`$ and $`\mathcal U=\log M+mG-\log|P|`$. By the proof of Lemma 6, $`\mathcal U\ge0`$ on $`\hat{\mathbb C}\setminus A`$, and it is superharmonic there. Near 0, $`F(z)=\sqrt2(1+\frac z2+O(z^2))`$, so on the disk $`\Delta=\{|z-\frac r4|\le\frac r8\}`$ we have $`G\ge\frac12\log2+\frac r{16}-Cr^2\ge\frac12\log2+c_2r`$ if $`r\le r_0`$. Let $`r\le r_0\le\frac14`$ satisfy the hypothesis of Lemma 7. As $`\Delta\subset\{|z|\le\frac r2\}`$, on $`\Delta`$

```math
\mathcal U\ge Q:=c_2mr-C\log(2+t).
```

For fixed $`t`$ and large $`m`$, $`Q\ge\frac12c_2mr\gt 0`$. Put $`\xi=1/F`$, a conformal map of $`\hat{\mathbb C}\setminus A`$ onto the unit disk, $`\xi_0=\xi(r/4)`$, and

```math
V(z)=\log\left|\frac{1-\bar\xi_0\xi(z)}{\xi(z)-\xi_0}\right|.
```

$`V`$ is positive, harmonic outside $`\Delta`$ and $`A`$, and tends to 0 at $`A`$. The derivative of $`\xi`$ at 0 is not zero, so (for smaller $`r_0`$ if needed) $`|\xi-\xi_0|\ge cr`$ on $`\partial\Delta`$, and $`V\le C_3(1+t)`$ there. By the minimum principle $`\mathcal U\ge\frac{Q}{C_3(1+t)}V`$ outside $`\Delta`$. Choose $`z_1`$ with $`|z_1|=1`$ and $`|P(z_1)|\ge1`$. Then $`\mathcal U(z_1)\le\log M+mG(z_1)\le\log M+mL`$. If $`G(z_1)\le L/2`$, then $`\mathcal U(z_1)\ge0`$ gives $`\log M+mL\ge mL/2`$. If $`G(z_1)\gt L/2`$, then $`|\xi(z_1)|\le e^{-L/2}`$ and $`|\xi_0|\le2^{-1/2}`$, so the pseudohyperbolic distance of $`\xi(z_1)`$ and $`\xi_0`$ is at most a constant below 1, and $`V(z_1)\ge c_3`$. In all cases

```math
\log M+mL\ge\min\Big\{\frac{mL}2,\ \frac{c\,mr}{1+t}\Big\}.
```

With $`w\ge c_1N^{-4}M^2`$ we get, for $`N\to\infty`$ at fixed $`B`$ and $`t`$, $`\limsup-\frac1N\log\gamma_N(B)\le2L-\min\{L,\frac{2c\,e^{-t}}{1+t}\}`$.
Take $`t=\tau+C_4`$ with $`\tau=(B/\kappa_0)^{1/3}`$. Then $`\kappa_0t^3-B=\kappa_0(t^3-(t-C_4)^3)\ge\kappa_0C_4t^2`$. For $`C_4`$ large enough this is at least $`C_1(1+t^2)`$, and $`e^{-t}\le r_0`$, for every $`B\ge0`$. So the deficit is at least $`c\,e^{-\tau}/(1+\tau)`$. $`\square`$

## 7. What the program checks and what it does not

`verify.py` checks the numerical constants above with intervals. For ten chains it confirms with exact integers that the rounded amplitude vector is log-concave, it encloses its spread and width bound by intervals, and it compares them with interval values of the bounds in Theorem 1. It tests (2.1), (2.3), (4.1), Lemma 5, formula (2.2), Lemma 6 and the identity of Lemma 7 at sample points. The statements for all $`N`$ rest on the proofs above.

## 8. What stays open

The factor $`1+\tau`$ between the two sides of Theorem 3 is not decided. The constants are not optimized. The spreads seen in the computations are much smaller than $`\mathcal B(T)`$.
