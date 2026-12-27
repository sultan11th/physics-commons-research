# The minimax rate for a completely monotone GLE kernel from unit-step samples is (log log N)^(-1/2)

## 0. Statement

Notation is that of the problem. $`\mathcal K`$ is the class of kernels $`K(t)=\int_{(0,\infty)}e^{-\lambda t}\mu(d\lambda)`$ with $`\mu\ge 0`$, $`\mu((0,\infty))\le 2`$, $`\Gamma(K)=\int\lambda^{-1}\mu(d\lambda)\in[1/2,2]`$ and $`K(t)\le 2(1+t)^{-2}`$ for $`t\ge0`$. $`C_K`$ is the solution of $`C'=-K*C`$, $`C(0)=1`$, with Laplace transform $`\hat C_K(z)=1/(z+\hat K(z))`$. The data are $`V(0),\dots,V(N-1)`$ with covariance $`C_K(|j-k|)`$. $`\mathcal R_N`$ is the minimax risk in the norm of $`L^2(0,\infty)`$. All logarithms are natural.

**Theorem.**

(a) For every integer $`N\ge 3`$, with $`M=\lceil(\log N)/8\rceil`$ and $`\Lambda=4+4\log M`$,

```math
\mathcal R_N\ \ge\ 0.0016\,\Lambda^{-1/2}.
```

For every $`N\ge16`$ this gives $`\mathcal R_N\ge\frac1{2000}(\log\log N)^{-1/2}`$.

(b) There is an absolute constant $`A`$ with $`\mathcal R_N\le A(\log\log N)^{-1/2}`$ for every $`N\ge16`$. The proof gives $`A=2.6\cdot10^9`$, with no attempt to make it small.

**Corollary (the question).** The answer is **No**. By (a) and $`\log\log N\le\log N`$ we get $`(\log N)\mathcal R_N\ge\frac1{2000}\sqrt{\log N}`$ for $`N\ge16`$. So for any $`C\gt 0`$ every $`N\ge16`$ with $`\log N\gt (2000C)^2`$ has $`\mathcal R_N\gt C(\log N)^{-1}`$. In the same way $`(\log N)^{\varepsilon}\mathcal R_N\to\infty`$ for every $`\varepsilon\gt 0`$. The exact order of $`\mathcal R_N`$ is $`(\log\log N)^{-1/2}`$.

Part (a) alone settles the question. Part (b) shows that (a) cannot be improved except for the constant.

**Idea.** Put $`u=e^{-\lambda}`$. A term $`e^{-\lambda t}`$ of an autocorrelation is $`u^n`$ at the integer $`n`$. Two autocorrelations that agree at lags $`1,\dots,m`$ differ by a signed measure in $`u`$ that kills $`u,\dots,u^m`$. Polynomials of degree $`m`$ do not resolve scales below $`u\approx m^{-2}`$, which is $`\lambda\approx2\log m`$. With $`m`$ of order $`\log N`$ the hidden relaxation rates are of order $`\log\log N`$ only. A kernel component with rate $`\Lambda`$ and weight of order one has $`L^2`$ norm of order $`\Lambda^{-1/2}`$.

---

# Part A. Lower bound

## 1. Interpolation weights

**Lemma 1.** Let $`M\ge1`$ and $`\sigma_j=\prod_{1\le i\le M,\,i\ne j}\frac{i^4}{i^4-j^4}`$ for $`1\le j\le M`$. Then

1. $`\sum_j\sigma_j=1`$ and $`\sum_j\sigma_j j^{4n}=0`$ for $`1\le n\le M-1`$,
2. $`1\le\sigma_1\le1.12`$ and $`|\sigma_j|\le\frac85 2^{-j}`$ for $`j\ge2`$, so $`\sum_j|\sigma_j|\le2`$.

*Proof.* (1) $`\sigma_j`$ is the value at $`u=0`$ of the Lagrange basis polynomial of the nodes $`j^4`$. Interpolation at $`M`$ nodes is exact for polynomials of degree at most $`M-1`$. Apply this to $`1`$ and to $`u^n`$, and evaluate at $`0`$.

(2) $`\sigma_1=\prod_{i=2}^M(1+\frac1{i^4-1})\ge1`$. Since $`\frac1{i^4-1}\le\frac{16}{15}i^{-4}`$ for $`i\ge2`$ and $`\sum_{i\ge2}i^{-4}\le\frac1{16}+\int_2^\infty x^{-4}dx=\frac5{48}`$, we get $`\sigma_1\le e^{1/9}\lt 1.12`$. For $`j\ge2`$ factor $`i^4-j^4=(i^2-j^2)(i^2+j^2)`$. From $`\prod_{i\ne j}|i-j|=(j-1)!(M-j)!`$ and $`\prod_{i\ne j}(i+j)=\frac{(M+j)!}{j!\,2j}`$,

```math
\prod_{i\ne j}\frac{i^2}{|i^2-j^2|}=\frac{2(M!)^2}{(M-j)!(M+j)!}\le2 .
```

The other product is $`\prod_{i\ne j}\frac{i^2}{i^2+j^2}\le\prod_{i\lt j}\frac{i^2}{i^2+j^2}\le\frac15\cdot2^{-(j-2)}`$, because the factor $`i=1`$ is $`\frac1{1+j^2}\le\frac15`$ and each factor with $`2\le i\lt j`$ is below $`\frac12`$. The product of the two bounds is $`\frac85 2^{-j}`$. The sum over $`j\ge2`$ is at most $`\frac45`$, and $`1.12+0.8\lt 2`$. $`\square`$

## 2. A family of autocorrelations whose kernels are exactly completely monotone

**Lemma 2.** Let $`\rho=\sum_{k=1}^{q}\rho_k\delta_{\ell_k}`$ with $`q\ge1`$, $`\rho_k\gt 0`$ and $`4\le\ell_1\lt \dots\lt \ell_q`$. Let $`r_p=\sum_k\rho_k\ell_k^p`$ and assume $`r_2\le\frac15`$. Put $`\alpha=1+r_0`$, $`\beta=\alpha-r_1`$ and

```math
\hat C(z)=\frac{\alpha z+\beta}{z^2+z+1}-\sum_{k=1}^q\frac{\rho_k}{z+\ell_k}.
```

Then $`\hat C=\hat C_K`$ for a kernel $`K\in\mathcal K`$ with $`q+1`$ exponentials. Moreover $`K(0)=1+r_0-r_1+r_2`$, $`\Gamma(K)=1/\hat C(0)`$, and $`2\operatorname{Re}\hat C(i\omega)\ge0.0152`$ for $`|\omega|\le\pi`$.

*Proof.* Since $`\ell_k\ge4`$ we have $`r_1\le\frac1{20}`$, $`r_0\le\frac1{80}`$ and $`r_{-1}\le\frac1{320}`$.

*Expansion at infinity.* $`\frac{\alpha z+\beta}{z^2+z+1}=\frac\alpha z+\frac{\beta-\alpha}{z^2}-\frac{\beta}{z^3}+O(z^{-4})`$ and $`\sum\frac{\rho_k}{z+\ell_k}=\frac{r_0}z-\frac{r_1}{z^2}+\frac{r_2}{z^3}+O(z^{-4})`$. With the chosen $`\alpha,\beta`$,

```math
\hat C(z)=\frac1z-\frac{\beta+r_2}{z^3}+O(z^{-4}).\tag{1}
```

*Zeros.* Write $`\hat C=Q/A`$ with $`A(z)=(z^2+z+1)\prod_k(z+\ell_k)`$ of degree $`q+2`$. By (1) $`Q`$ is monic of degree $`q+1`$. On the real line $`z^2+z+1\gt 0`$, so the real poles of $`\hat C`$ are exactly $`-\ell_k`$, with residue $`-\rho_k\lt 0`$. Hence $`\hat C\to-\infty`$ as $`z\downarrow-\ell_k`$ and $`\hat C\to+\infty`$ as $`z\uparrow-\ell_k`$. Also $`\hat C(z)\lt 0`$ for $`z`$ near $`-\infty`$ by (1), and

```math
\hat C(0)=1+r_0-r_1-r_{-1}\in[0.9468,\,1.0125].
```

So $`\hat C`$ changes sign from minus to plus in each of the $`q+1`$ disjoint intervals $`(-\infty,-\ell_q)`$, $`(-\ell_{k+1},-\ell_k)`$ for $`1\le k\lt q`$, and $`(-\ell_1,0)`$. This gives $`q+1`$ distinct real zeros of $`Q`$, which are all its zeros, and they are simple. Call them $`-\kappa_0\gt -\kappa_1\gt \dots\gt -\kappa_q`$, with $`0\lt \kappa_0\lt \ell_1\lt \kappa_1\lt \dots`$. At each of them the sign change is from minus to plus and the zero is simple, so $`\hat C'(-\kappa_k)\gt 0`$.

*Kernel.* By (1), $`1/\hat C(z)-z=\frac{\beta+r_2}{z}+O(z^{-2})`$. This is a rational function that vanishes at infinity and whose only poles are the simple poles $`-\kappa_k`$, with residues $`w_k=1/\hat C'(-\kappa_k)\gt 0`$. So $`1/\hat C(z)-z=\sum_k\frac{w_k}{z+\kappa_k}=\hat K(z)`$ with $`K(t)=\sum_kw_ke^{-\kappa_kt}`$, and $`\hat C=1/(z+\hat K)=\hat C_K`$. The measure of $`K`$ is positive. The coefficient of $`1/z`$ gives $`K(0)=\beta+r_2=1+r_0-r_1+r_2\le1.2125`$. Also $`\Gamma(K)=\hat K(0)=1/\hat C(0)\in[0.98,1.06]`$.

*Envelope.* For $`z\in[-0.94,0]`$ we have $`0\lt z^2+z+1\le1`$ and $`\alpha z+\beta=(1+r_0)(1+z)-r_1\ge0.06-0.05=0.01`$. Also $`\sum\frac{\rho_k}{z+\ell_k}\le\frac{r_0}{3.06}\lt 0.0041`$. So $`\hat C\gt 0`$ there and $`\kappa_0\gt 0.94`$. All rates are at least $`\kappa_0`$, hence $`K(t)\le K(0)e^{-0.94t}`$. The maximum of $`(1+t)^2e^{-\kappa t}`$ over $`t\ge0`$ for $`0\lt \kappa\lt 2`$ is $`4\kappa^{-2}e^{\kappa-2}`$, attained at $`t=2/\kappa-1`$. At $`\kappa=0.94`$ this is below $`1.569`$. So $`(1+t)^2K(t)\le1.2125\cdot1.569\lt 1.91\lt 2`$. Thus $`K\in\mathcal K`$.

*Spectrum.* $`\operatorname{Re}\frac{\alpha i\omega+\beta}{1-\omega^2+i\omega}=\frac{\beta+(\alpha-\beta)\omega^2}{1-\omega^2+\omega^4}\ge\frac{\beta}{1-\omega^2+\omega^4}`$. For $`|\omega|\le\pi`$ the denominator is at most $`1-\pi^2+\pi^4\lt 88.54`$ (it is convex in $`\omega^2`$ and its value at $`\omega=0`$ is $`1`$). With $`\beta\ge0.95`$ the quotient is at least $`0.010729`$. The subtracted part is $`\sum\frac{\rho_k\ell_k}{\ell_k^2+\omega^2}\le r_{-1}\le0.003125`$. The difference is at least $`0.010729-0.003125=0.007604\gt 0.0076`$. $`\square`$

## 3. The pair

Fix $`M\ge1`$. Let $`\lambda_j=4+4\log(M/j)`$ for $`1\le j\le M`$, $`\Lambda=\lambda_1=4+4\log M`$ and $`s=\frac1{95\Lambda^2}`$. Define the signed measure

```math
\omega=s\sum_{j=1}^M\sigma_j\left(\delta_{\lambda_j}-2\delta_{\lambda_j+\Lambda}+\delta_{\lambda_j+2\Lambda}\right).
```

Its atoms are distinct, because the three groups lie in $`[4,\Lambda]`$, $`[4+\Lambda,2\Lambda]`$ and $`[4+2\Lambda,3\Lambda]`$. Let $`\rho^{(1)}`$ and $`\rho^{(0)}`$ be its positive and negative parts, so $`\omega=\rho^{(1)}-\rho^{(0)}`$. Both are nonzero.

**Lemma 3.** $`\rho^{(0)},\rho^{(1)}`$ satisfy the hypotheses of Lemma 2. The two kernels $`K_0,K_1\in\mathcal K`$ obtained from them satisfy, with $`e=C_{K_1}-C_{K_0}`$,

```math
e(t)=-s\,G(t)\,(1-e^{-\Lambda t})^2,\qquad G(t)=\sum_j\sigma_je^{-\lambda_jt},\tag{2}
```

$`e(n)=0`$ for $`0\le n\le M-1`$, and $`|e(n)|\le2s\,e^{-4n}`$ for $`n\ge M`$.

*Proof.* By Lemma 1, $`\sum_{\text{atoms}}|\omega|\lambda^2\le s\cdot2\cdot(1+2\cdot4+9)\Lambda^2=36s\Lambda^2`$, and $`\sum\omega\lambda^2=s\sum_j\sigma_j\cdot2\Lambda^2=2s\Lambda^2`$. So each part has second moment at most $`\frac{36+2}2s\Lambda^2=19s\Lambda^2=\frac15`$. All atoms are at least $`4`$. The second difference in $`\omega`$ kills $`1`$ and $`\lambda`$, so $`\rho^{(0)}`$ and $`\rho^{(1)}`$ have the same $`r_0`$ and the same $`r_1`$. Hence the same $`\alpha,\beta`$ appear in Lemma 2 and $`\hat C_{K_1}-\hat C_{K_0}=-\int\frac{\omega(d\lambda)}{z+\lambda}`$. Inversion gives $`e(t)=-\int e^{-\lambda t}\omega(d\lambda)`$, which is (2). For integer $`n`$ we have $`e^{-\lambda_jn}=e^{-4n}M^{-4n}j^{4n}`$. By Lemma 1, $`G(n)=0`$ for $`1\le n\le M-1`$. At $`n=0`$ the factor $`(1-e^{-\Lambda t})^2`$ vanishes. For all $`n\ge1`$, $`|G(n)|\le2e^{-4n}`$. $`\square`$

**Lemma 4.** $`\|K_1-K_0\|_{L^2(0,\infty)}\ge0.00345\,\Lambda^{-1/2}`$.

*Proof.* Let $`h=K_1-K_0`$. For $`X\gt 0`$ Cauchy and Schwarz give $`|\hat h(X)|\le(2X)^{-1/2}\|h\|_2`$. Also

```math
\hat h=\frac1{\hat C_{K_1}}-\frac1{\hat C_{K_0}}=-\hat e\,(X+\hat K_0(X))(X+\hat K_1(X)),
```

so $`|\hat h(X)|\ge X^2|\hat e(X)|`$. By (2) $`\hat e(X)=-s\sum_j\sigma_j\varphi(\lambda_j)`$ with

```math
\varphi(\lambda)=\frac1{X+\lambda}-\frac2{X+\lambda+\Lambda}+\frac1{X+\lambda+2\Lambda}=\frac{2\Lambda^2}{(X+\lambda)(X+\lambda+\Lambda)(X+\lambda+2\Lambda)}.
```

Take $`X=10\Lambda`$. Then $`\varphi(\lambda_1)=\frac{2}{11\cdot12\cdot13\,\Lambda}=\frac1{858\Lambda}`$. For $`j\ge2`$ we have $`\lambda_1-\lambda_j=4\log j`$, and each of the three factors in the denominator changes by a factor at most $`1+\frac{4\log j}{10\Lambda}\le1+\frac{\log j}{10}\le j^{1/10}`$. So $`0\le\varphi(\lambda_j)-\varphi(\lambda_1)\le(j^{0.3}-1)\varphi(\lambda_1)`$. By Lemma 1,

```math
\sum_j\sigma_j\varphi(\lambda_j)=\varphi(\lambda_1)+\sum_{j\ge2}\sigma_j(\varphi(\lambda_j)-\varphi(\lambda_1))\ge\varphi(\lambda_1)\Bigl(1-\frac85\sum_{j\ge1}2^{-j}(j^{0.3}-1)\Bigr).
```

The numbers $`2^{-j}`$, $`j\ge1`$, are a probability distribution with mean $`\sum j2^{-j}=2`$. By concavity of $`x^{0.3}`$ the last sum is at most $`2^{0.3}-1\lt 0.2312`$. So the bracket is at least $`0.63`$. Therefore

```math
\|h\|_2\ge\sqrt{20\Lambda}\cdot100\Lambda^2\cdot\frac1{95\Lambda^2}\cdot\frac{0.63}{858\Lambda}\ge0.00345\,\Lambda^{-1/2}.\qquad\square
```

## 4. Divergence of the exact laws and the end of the proof of (a)

Let $`N\ge3`$ and $`M=\lceil(\log N)/8\rceil\ge1`$, so $`Ne^{-8M}\le1`$. Let $`\Sigma_i`$ be the covariance matrix of the $`N`$ samples under $`K_i`$, and $`P_i=\mathcal N(0,\Sigma_i)`$.

*Lower bound on $`\Sigma_0`$.* The spectral density $`f=\frac1\pi\operatorname{Re}\hat C_{K_0}(i\omega)`$ is nonnegative on $`\mathbb R`$, because $`K_0\in\mathcal K`$. The aliased density on $`[-\pi,\pi]`$ is a sum of nonnegative terms and is at least $`f`$. By Lemma 2, $`2\pi f\ge0.0152`$ on $`[-\pi,\pi]`$. So $`x^T\Sigma_0x=\int_{-\pi}^{\pi}|\sum x_je^{ij\omega}|^2f^{\rm alias}d\omega\ge0.0152|x|^2`$.

*Size of the difference.* $`\Lambda\ge4`$ gives $`s\le\frac1{1520}`$. By Lemma 3 the diagonal of $`\Sigma_1-\Sigma_0`$ is zero and

```math
\|\Sigma_1-\Sigma_0\|_F^2\le2N\sum_{n\ge M}4s^2e^{-8n}\le\frac{8s^2Ne^{-8M}}{1-e^{-8}}\le8.01\,s^2\le3.47\cdot10^{-6}.
```

Let $`B=\Sigma_0^{-1/2}\Sigma_1\Sigma_0^{-1/2}`$. Then $`\|B-I\|_{op}\le\|B-I\|_F\le\frac{\sqrt{3.47\cdot10^{-6}}}{0.0152}\lt 0.123\lt \frac12`$. For $`x\ge\frac12`$ we have $`x-1-\log x\le(x-1)^2`$. Applied to the eigenvalues of $`B`$,

```math
D(P_1\|P_0)\le\tfrac12\|B-I\|_F^2\le\tfrac12(0.0152)^{-2}\cdot3.47\cdot10^{-6}\lt 0.0076.
```

By Pinsker's inequality the total variation distance is at most $`\sqrt{0.0076/2}\lt 0.062`$.

*Two points.* For any estimator $`\hat K_N`$, with $`p_0,p_1`$ the two densities,

```math
\sup_{\mathcal K}\mathbb E\|\hat K_N-K\|\ge\tfrac12\sum_{i=0,1}\int\|\hat K_N-K_i\|p_i\ge\tfrac12\|K_1-K_0\|_2\int\min(p_0,p_1)\ge\tfrac12\cdot0.00345\,\Lambda^{-1/2}\cdot0.938\ge0.0016\,\Lambda^{-1/2}.
```

*Simplified form.* Let $`N\ge16`$. Then $`\log\log N\gt 1`$. For $`x\ge1`$, $`\lceil x/8\rceil\le x`$ (if $`x\le8`$ the left side is $`1`$, otherwise it is at most $`x/8+1\le x`$). So $`M\le\log N`$ and $`\Lambda\le4+4\log\log N\le8\log\log N`$. Since $`0.0016/\sqrt8\gt 1/2000`$, part (a) is proved. $`\square`$

---

# Part B. Upper bound

$`A_1,A_2,\dots`$ denote absolute constants. Admissible values are given where they appear. $`E(t)=e^{\operatorname{Re}t+\frac32|\operatorname{Im}t|}`$.

## 5. Autocorrelations in the complex half-plane

**Lemma 5.** Let $`K\in\mathcal K`$. Then $`C_K`$ extends to a holomorphic function on $`\operatorname{Re}t\gt 0`$ with $`|C_K|,|C_K'|,|C_K''|\le20E`$ there.

*Proof.* *Bounded support.* First let $`\mu`$ be any positive measure on $`(0,R]`$ with mass at most $`2`$ (no other class condition is used). $`D(z)=z+\hat K(z)`$ is analytic off $`[-R,0]`$. For $`\operatorname{Re}z\gt 0`$ we have $`\operatorname{Re}D\ge\operatorname{Re}z`$. For $`|\operatorname{Im}z|\ge\frac32`$ we have $`|\hat K(z)|\le2/|\operatorname{Im}z|\le\frac43`$ and, since $`|z||\operatorname{Im}z|\ge\frac94`$, $`|D(z)|\ge|z|-\frac2{|\operatorname{Im}z|}\ge\frac{|z|}9\ge\frac16`$. (This estimate is in the proposal, proof of Proposition 1.) In particular $`D`$ has no zero with $`\operatorname{Re}z\gt 0`$ or $`|\operatorname{Im}z|\ge\frac32`$.

$`C=C_K`$ and its derivatives grow at most exponentially. The transforms are $`\hat C-\frac1z=-\frac{\hat K}{zD}=:a_0`$, $`\widehat{C'}=-\frac{\hat K}D=:a_1`$, and $`\widehat{K*C'}=-\frac{\hat K^2}D=:a_2`$. Differentiating $`C'=-K*C`$ gives $`C''=-K-K*C'`$. For large $`|z|`$ all $`a_i`$ are $`O(|z|^{-2})`$. So for $`t\gt 0`$ the inversion integrals over a line $`\operatorname{Re}z=c`$ converge absolutely, and they can be moved to the contour $`\gamma`$ made of the segment $`\{1+iy:|y|\le\frac32\}`$ and the rays $`\{x\pm\frac32i:x\le1\}`$. No singularity is crossed, and the arcs at infinity vanish because $`|e^{zt}|`$ is bounded on them.

On the segment $`|\hat K|\le2`$, $`|D|\ge1`$, $`|z|\ge1`$, so $`|a_i|\le4`$ and the integral of $`|a_i|`$ is at most $`12`$. On a ray $`y=\pm\frac32`$, Minkowski's inequality gives $`\|\hat K(\cdot+iy)\|_{L^2(dx)}\le\int\mu(d\lambda)\|\frac1{\cdot+\lambda+iy}\|_{L^2}\le2\sqrt{2\pi/3}`$. Also $`\int\frac{dx}{|x+iy|^2}\le\frac{2\pi}3`$. So the integrals over one ray satisfy

```math
\int|a_0|\le9\cdot\tfrac43\cdot\tfrac{2\pi}3=8\pi,\qquad\int|a_1|\le9\int\frac{|\hat K|}{|z|}\le9\cdot2\cdot\tfrac{2\pi}3=12\pi,\qquad\int|a_2|\le6\cdot\tfrac{8\pi}3=16\pi .
```

On $`\gamma`$ we have $`\operatorname{Re}z\le1`$ and $`|\operatorname{Im}z|\le\frac32`$, so $`|e^{zt}|\le E(t)`$ for complex $`t`$ with $`\operatorname{Re}t\ge0`$. Each integral $`\frac1{2\pi i}\int_\gamma e^{zt}a_i(z)dz`$ is therefore holomorphic for $`\operatorname{Re}t\gt 0`$ and bounded by $`\frac{12+32\pi}{2\pi}E\le18E`$. With $`|K(t)|\le2`$ for $`\operatorname{Re}t\ge0`$ and $`1\le E`$ this gives $`|C|\le19E`$, $`|C'|\le18E`$ and $`|C''|\le20E`$.

*General case.* Let $`K_R`$ have measure $`\mu|_{(0,R]}`$. Then $`|K-K_R|\le\mu((R,\infty))\to0`$ uniformly on $`[0,\infty)`$. The difference $`d=C_{K_R}-C_K`$ satisfies $`d'=-K_R*d-(K_R-K)*C_K`$, $`d(0)=0`$. Gronwall's inequality gives $`d\to0`$ locally uniformly on $`[0,\infty)`$. The functions $`C_{K_R}`$ are holomorphic and locally bounded on $`\operatorname{Re}t\gt 0`$, uniformly in $`R`$, and they converge on $`(0,\infty)`$. By Vitali's theorem they converge locally uniformly with all derivatives. The limit extends $`C_K`$ and inherits the bounds. $`\square`$

Let $`K_0,K_1\in\mathcal K`$ from now on be arbitrary, $`e=C_{K_1}-C_{K_0}`$ and $`h=K_1-K_0`$. Then $`e(0)=e'(0)=0`$. By Lemma 5, $`|e|,|e'|,|e''|\le40E`$ on $`\operatorname{Re}t\gt 0`$. As $`e'`$ is bounded on bounded sets, $`e`$ extends continuously to $`\operatorname{Re}t\ge0`$. For real $`t\ge0`$, $`|e(t)|\le2`$, since $`C_K`$ is a positive definite function with value $`1`$ at $`0`$.

## 6. Small values at the integers force small values near zero

**Lemma 6.** Let $`\ell=\log L\ge24`$ and suppose $`|e(n)|\le e^{-L}`$ for all integers $`1\le n\le L/2`$. Then

```math
|e(\zeta)|\le A_1e^{-\ell\operatorname{Re}\zeta/8}\qquad\text{for }0\le\operatorname{Re}\zeta\le\ell,\ |\operatorname{Im}\zeta|\le2.
```

*Proof.* Let $`g(\zeta)=e^{-2\zeta}e(\zeta)`$ and $`c=\pi-\frac32`$. For integers $`1\le n\le L/2`$ we have $`|g(n)|\le e^{-2n}e^{-L}`$, and for $`n\gt L/2`$ we have $`|g(n)|\le2e^{-2n}\le2e^{-n}e^{-L/2}`$. So $`|g(n)|\le2e^{-n}e^{-L/2}`$ for all $`n\ge1`$. Let $`\operatorname{sinc}w=\frac{\sin\pi w}{\pi w}=\int_{-1/2}^{1/2}e^{2\pi iws}ds`$, so $`|\operatorname{sinc}w|\le e^{\pi|\operatorname{Im}w|}`$. The series $`P(\zeta)=\sum_{n\ge1}g(n)\operatorname{sinc}(\zeta-n)`$ is entire, $`P(n)=g(n)`$ for $`n\ge1`$, and

```math
|P(\zeta)|\le2e^{-L/2}e^{\pi|\operatorname{Im}\zeta|},
```

because $`\sum_{n\ge1}e^{-n}\lt 1`$. Let $`B(\zeta)=(1+\zeta)\operatorname{sinc}\zeta`$. In $`\operatorname{Re}\zeta\ge0`$ its zeros are the integers $`n\ge1`$, and they are simple. So $`H=(g-P)/B`$ is holomorphic on $`\operatorname{Re}\zeta\gt 0`$ and continuous on $`\operatorname{Re}\zeta\ge0`$.

*$`H`$ is bounded.* We have $`|g-P|\le42e^{\pi|\operatorname{Im}\zeta|}`$. Outside the discs of radius $`\frac14`$ around the integers, $`|\sin\pi\zeta|\ge c_1e^{\pi|\operatorname{Im}\zeta|}`$ with an absolute $`c_1\gt 0`$ (periodicity, compactness, and $`|\sin\pi\zeta|\ge\sinh\pi|\operatorname{Im}\zeta|`$). For $`\operatorname{Re}\zeta\ge0`$ we have $`|1+\zeta|\ge|\zeta|`$, so $`|B|\ge\frac{c_1}\pi e^{\pi|\operatorname{Im}\zeta|}`$ outside these discs. On the half disc $`|\zeta|\le\frac14`$, $`\operatorname{Re}\zeta\ge0`$, $`B`$ is continuous and has no zero. In the discs around $`n\ge1`$ use the maximum principle for $`H`$. So $`H`$ is bounded.

*$`H`$ on the imaginary axis.* Let $`v=\pi|y|`$. From $`1-e^{-w}\ge\frac w{1+w}`$ we get $`\frac{\sinh v}v=e^v\frac{1-e^{-2v}}{2v}\ge\frac{e^v}{1+2v}`$. Also $`\sqrt{1+y^2}\ge\frac{1+v/\pi}{\sqrt2}`$. The function $`\frac{1+v/\pi}{1+2v}`$ decreases to $`\frac1{2\pi}`$. So $`|B(iy)|\ge\frac{e^{\pi|y|}}{2\sqrt2\pi}\ge\frac19e^{\pi|y|}`$ and

```math
|H(iy)|\le9\left(40e^{-c|y|}+2e^{-L/2}\right)\le378\,e^{-\min(c|y|,L/2)}.
```

*Poisson integral.* For $`\zeta=x+i\eta`$ with $`x\gt 0`$ we have $`\log|H(\zeta)|\le\log378-v(\zeta)`$ with

```math
v(\zeta)=\frac1\pi\int_{\mathbb R}\frac{x}{x^2+(y-\eta)^2}\min(c|y|,L/2)\,dy.
```

This is the Phragmén-Lindelöf principle for the half-plane, applied to a bounded holomorphic function that is continuous up to the boundary. The short proof is as follows. The function $`v`$ is the Poisson integral of a bounded continuous function, so it is bounded and harmonic and has that function as boundary values. Hence $`u=\log|H|-\log378+v`$ is subharmonic and bounded above on $`\operatorname{Re}\zeta\gt 0`$, with $`\limsup u\le0`$ at every point of the imaginary axis. For $`\varepsilon\gt 0`$ the function $`u-\varepsilon\log|\zeta+2|`$ is subharmonic, has $`\limsup\le0`$ on the axis because $`|\zeta+2|\ge2`$ there, and tends to $`-\infty`$ at infinity. By the maximum principle it is at most $`0`$. Let $`\varepsilon\to0`$.

Let $`0\lt x\le\ell`$, $`|\eta|\le2`$ and $`Y=\frac L{2c}`$. For $`|y|\ge x+4`$ we have $`x^2+(y-\eta)^2\le y^2+(\frac32y)^2=\frac{13}4y^2`$. The part $`x+4\le|y|\le Y`$ of the integral gives

```math
v(\zeta)\ge\frac{8c}{13\pi}\,x\log\frac Y{x+4}\ge0.321\,x\left(\ell-\log(3.2832(\ell+4))\right)\ge\frac{x\ell}4 .
```

The last step needs $`(1-\frac{0.25}{0.321})\ell\ge\log(3.2832(\ell+4))`$. At $`\ell=24`$ the left side exceeds $`5.3`$ and the right side is below $`4.53`$, and the derivative of the left side is larger for $`\ell\ge24`$. (In particular $`Y\gt x+4`$.)

*Conclusion.* For $`|\eta|\le2`$ we have $`|B(\zeta)|\le(3+x)e^{2\pi}\le3e^xe^{2\pi}`$. Also $`e^{-L/2}\le e^{-\ell^2/4}\le e^{-x\ell/4}`$, because $`(\log L)^2\le2L`$. So

```math
|e(\zeta)|=|e^{2\zeta}||BH+P|\le e^{2x}e^{2\pi}\left(1134e^x+2\right)e^{-x\ell/4}\le A_1e^{3x-x\ell/4}\le A_1e^{-x\ell/8},
```

because $`\ell\ge24`$. Here $`A_1=1136e^{2\pi}\lt 6.1\cdot10^5`$. For $`x=0`$ use continuity. $`\square`$

**Lemma 7.** Under the hypotheses of Lemma 6, $`|e''(t)|\le32A_1e^{-\ell t/16}`$ for $`0\lt t\le1`$, and $`|e''(t)|\le8A_1e^{-\ell/16}`$, $`|e'(t)|\le2A_1e^{-\ell/16}`$ for $`1\le t\le\ell/2`$.

*Proof.* Note that $`A_1\ge500`$. The second statement is Cauchy's estimate on the disc of radius $`\frac12`$ around $`t`$, where $`\operatorname{Re}\zeta\ge t-\frac12\ge\frac12`$.

For the first, let $`\Omega=\{|\zeta|\lt 1,\operatorname{Re}\zeta\gt 0\}`$. Let $`|\zeta|\le1`$ and $`x=\operatorname{Re}\zeta\gt 0`$. Cauchy's estimate on the disc of radius $`x/2`$ around $`\zeta`$ gives

```math
|e''(\zeta)|\le2\left(\tfrac2x\right)^2A_1e^{-\ell x/16}=8A_1x^{-2}e^{-\ell x/16}.
```

By Lemma 5 also $`|e''|\le40e^{5/2}\lt 500\le A_1`$ on $`\Omega`$. Let

```math
W(\zeta)=-2\log\left|\frac{1+\zeta^2}2\right|,\qquad u(\zeta)=\log|e''(\zeta)|+\frac\ell{16}\operatorname{Re}\zeta-W(\zeta)-\log(8A_1).
```

$`W`$ is harmonic in $`\Omega`$, so $`u`$ is subharmonic. At a boundary point $`\zeta=e^{i\phi}`$, $`|\phi|\lt \frac\pi2`$, we have $`|1+\zeta^2|=2\cos\phi=2x`$, so $`W=2\log(1/x)`$ and $`u\le0`$. At $`\zeta=iy`$, $`|y|\lt 1`$, we have $`W=-2\log\frac{1-y^2}2\gt 0`$ and $`\limsup u\le\log A_1-\log(8A_1)\lt 0`$. At $`\pm i`$, $`W\to+\infty`$ and $`e''`$ is bounded, so $`u\to-\infty`$. By the maximum principle $`u\le0`$ in $`\Omega`$. For real $`t\in(0,1)`$, $`W(t)=2\log\frac2{1+t^2}\le2\log2`$. This gives the claim, and $`t=1`$ follows by continuity. $`\square`$

## 7. Stability of the kernel

**Proposition 8.** There is an absolute constant $`A_2`$ (one can take $`A_2=2.5\cdot10^9`$) such that for all $`L`$ with $`\log L\ge24`$ and all $`K_0,K_1\in\mathcal K`$ with $`|C_{K_1}(n)-C_{K_0}(n)|\le e^{-L}`$ for every integer $`1\le n\le L/2`$,

```math
\|K_1-K_0\|_{L^2(0,\infty)}\le A_2(\log L)^{-1/2}.
```

*Proof.* For large real $`z`$, $`\hat h=\frac1{\hat C_{K_1}}-\frac1{\hat C_{K_0}}=-\hat e(z+\hat K_0)(z+\hat K_1)`$. Since $`e(0)=e'(0)=0`$, uniqueness of Laplace transforms gives

```math
h=-\left(e''+(K_0+K_1)*e'+K_0*K_1*e\right).\tag{3}
```

By Lemma 7, $`\int_0^1|e''|^2\le(32A_1)^2\frac8\ell`$ and $`\int_0^1|e''|\le\frac{512A_1}\ell`$. So $`|e'|`$ and $`|e|`$ are at most $`\frac{512A_1}\ell`$ on $`[0,1]`$. On $`[1,\ell/2]`$ they are at most $`2A_1e^{-\ell/16}`$ by Lemmas 6 and 7. So $`|e|+|e'|\le A_3/\ell`$ on $`[0,\ell/2]`$ with $`A_3=1024A_1`$, because $`3A_1e^{-\ell/16}\le\frac{48A_1}{e\,\ell}`$. Since $`\|K_i\|_{L^1}=\Gamma(K_i)\le2`$, the two convolution terms in (3) are together at most $`8A_3/\ell`$ on $`[0,\ell/2]`$. Let $`T=\ell^{1/3}`$, which is at most $`\ell/2`$. Then

```math
\int_0^Th^2\le2\int_0^T|e''|^2+2T\frac{64A_3^2}{\ell^2}\le2(32A_1)^2\frac8\ell+2\ell(8A_1)^2e^{-\ell/8}+\frac{128A_3^2}{\ell^{5/3}}\le\frac{A_4}\ell .
```

For $`t\ge T`$ both kernels lie in $`[0,2(1+t)^{-2}]`$, so $`\int_T^\infty h^2\le\int_T^\infty4t^{-4}dt=\frac4{3T^3}=\frac4{3\ell}`$.

*Value of the constant.* For $`\ell\ge24`$ we have $`\ell^2e^{-\ell/8}\le576e^{-3}\lt 28.7`$, since this function decreases for $`\ell\ge16`$, and $`\ell^{-2/3}\le24^{-2/3}\lt 0.1202`$. So $`A_4=(16384+128\cdot28.7+128\cdot1024^2\cdot0.1202)A_1^2\lt 1.62\cdot10^7A_1^2`$ is admissible, and $`\sqrt{A_4+\frac43}\lt 2.5\cdot10^9`$. $`\square`$

## 8. Empirical covariances

**Lemma 9.** There is an absolute constant $`F`$ (one can take $`F=9862`$) with $`f_K\le F`$ on $`\mathbb R`$ and $`\sum_{k\in\mathbb Z}C_K(k)^2\le8\pi F`$ for all $`K\in\mathcal K`$.

*Proof.* Let $`\nu(d\lambda)=\lambda^{-1}\mu(d\lambda)`$, of mass at least $`\frac12`$. For $`s\gt 0`$, $`e^{-1}\mu((0,s])\le K(1/s)\le2s^2`$. By Tonelli's theorem $`\nu((0,\varepsilon])=\varepsilon^{-1}\mu((0,\varepsilon])+\int_0^\varepsilon s^{-2}\mu((0,s])ds\le4e\varepsilon`$ (this step is in the proposal). With $`\varepsilon=\frac1{44}`$, $`\nu((\varepsilon,\infty))\ge\frac14`$. For $`|\omega|\le2`$, $`\operatorname{Re}\hat K(i\omega)=\int\frac{\lambda^2}{\lambda^2+\omega^2}\nu(d\lambda)\ge\frac14\frac{\varepsilon^2}{\varepsilon^2+4}`$, and $`f_K\le\frac1{\pi\operatorname{Re}\hat K(i\omega)}`$ is bounded. For $`|\omega|\ge2`$, $`|i\omega+\hat K(i\omega)|\ge|\omega|-\frac2{|\omega|}\ge1`$ and $`f_K\le\frac1\pi`$.

For $`x\in[k,k+1]`$, $`C(k)^2\le C(x)^2+\int_k^{k+1}2|CC'|`$. Averaging over $`x`$ gives $`C(k)^2\le\int_k^{k+1}(2C^2+C'^2)`$. By Plancherel's identity, $`\int f_K=1`$ and $`\int\omega^2f_K=K(0)\le2`$,

```math
\sum_kC(k)^2\le2\pi\int(2+\omega^2)f_K^2\,d\omega\le2\pi F(2+2)=8\pi F.\qquad\square
```

*Proof of (b).* Let $`\log\log N\ge24+\log4`$, $`\delta=N^{-1/4}`$, $`L=\log(1/\delta)=\frac14\log N`$ and $`m=\lfloor L/2\rfloor`$. For $`1\le n\le m`$ let $`c_n=\frac1{N-n}\sum_{t=0}^{N-n-1}V(t)V(t+n)`$. This is unbiased for $`C_K(n)`$. By the Isserlis formula and the Cauchy and Schwarz inequality,

```math
\operatorname{Var}(c_n)\le\frac1{N-n}\sum_{k\in\mathbb Z}\left(C_K(k)^2+|C_K(k+n)C_K(k-n)|\right)\le\frac{16\pi F}{N-n}\le\frac{32\pi F}N .
```

By Chebyshev's inequality the event $`\mathcal G=\{\max_{1\le n\le m}|c_n-C_K(n)|\le\delta/4\}`$ has $`P(\mathcal G^c)\le m\cdot\frac{16}{\delta^2}\cdot\frac{32\pi F}N\le A_5(\log N)N^{-1/2}`$ with $`A_5=64\pi F`$, since $`m\le\frac18\log N`$.

*Estimator.* The set $`\{(C_K(1),\dots,C_K(m)):K\in\mathcal K\}\subset[-1,1]^m`$ is totally bounded. So there are finitely many $`G_1,\dots,G_J\in\mathcal K`$ such that every $`K\in\mathcal K`$ has some $`i`$ with $`\max_{n\le m}|C_K(n)-C_{G_i}(n)|\le\delta/4`$. Let $`\hat K_N`$ be the $`G_i`$ with the smallest value of $`\max_{n\le m}|c_n-C_{G_i}(n)|`$, and the smallest index in case of a tie. This map is Borel, with finitely many values. On $`\mathcal G`$ the smallest value is at most $`\delta/2`$, so $`|C_{\hat K_N}(n)-C_K(n)|\le\frac34\delta\lt e^{-L}`$ for $`1\le n\le L/2`$. Proposition 8 gives $`\|\hat K_N-K\|_2\le A_2(\log L)^{-1/2}`$ on $`\mathcal G`$. On $`\mathcal G^c`$ use $`\|\hat K_N-K\|_2\le4`$. Since $`\log L=\log\log N-\log4\ge24`$, this gives

```math
\mathcal R_N\le A_2\left(\log\log N-\log4\right)^{-1/2}+4A_5(\log N)N^{-1/2}\le A(\log\log N)^{-1/2}.
```

Here $`\log\log N-\log4\ge\frac{24}{24+\log4}\log\log N`$, so the first term is at most $`2.5\cdot10^9\cdot1.029\,(\log\log N)^{-1/2}`$. The second term is far below $`(\log\log N)^{-1/2}`$, because $`\log N\ge4e^{24}`$. So $`A=2.6\cdot10^9`$ is admissible. For $`16\le N`$ with $`\log\log N\lt 24+\log4`$ use $`\mathcal R_N\le2`$ (the zero estimator), which is at most $`11(\log\log N)^{-1/2}`$. $`\square`$

---

## 9. Remarks

1. *Where the earlier intuition fails.* One could hope that two autocorrelations that agree to precision $`N^{-1/4}`$ at the integers agree to precision $`N^{-ct}`$ at small $`t`$. The pair of Section 3 shows that this is false. There $`|e(t)|`$ at $`t`$ of order $`1/\Lambda`$ is of order $`s`$, although $`e(n)`$ vanishes for $`n\lt M`$ and is of order $`N^{-1/2}`$ or smaller for all other $`n\ge1`$. The true decay is $`(\log N)^{-ct}`$, as in Lemma 6.
2. *Hypotheses.* Part (a) uses kernels with finitely many exponentials, with $`K(0)\lt 1.22`$, friction within 6 percent of $`1`$, and exponential decay with rate above $`0.94`$. So the lower bound also holds in the subclass with these stronger properties. Independent observation noise can only increase the risk.
3. *Precise constants.* The constant in (a) is explicit and holds for every $`N\ge16`$. The constant $`A=2.6\cdot10^9`$ in (b) is explicit but very large. The bound in (b) is better than the trivial bound $`\mathcal R_N\le2`$ only for astronomically large $`N`$. Its meaning is the order of the rate, not a practical guarantee.
4. *Earlier results.* The proposal that poses the question proves $`\mathcal R_N\ge0.00568(\log N)^{-3/2}`$ for $`N\ge e^{43}`$ and $`\mathcal R_N\to0`$ without a rate. Its heuristic paragraph mentions $`(\log N)^{-1/2}`$ as one possible rate. The true rate is slower than every negative power of $`\log N`$.
5. *Related inverse problems.* Pham Ngoc (arXiv:0705.1235) proves the minimax rate $`[\log(1/\varepsilon)]^{-2r}`$ for the squared error of a density of Sobolev smoothness $`r`$ from its noisy moments. Gerth, Hofmann, Hofmann and Kindermann (arXiv:2104.06029) prove logarithmic stability for the Hausdorff moment problem and note its link with the Laplace transform at the integers. In those papers the unknown is measured in the variable $`u=e^{-\lambda}`$ and is a function with some smoothness. Here the unknown is the kernel of a Volterra equation, it is measured in time, and only positivity is assumed. The passage from $`u`$ to $`\lambda=\log(1/u)`$ explains heuristically why one more logarithm appears. The results of those papers are not used in the proof.
6. *Extrapolation of completely monotone functions.* Brown and Grabovsky (arXiv:2401.15178) show that two completely monotone functions that agree on an interval to a given relative precision can differ freely to the left of it. This is close in spirit to Part A, but there the data are values on an interval and there is no Volterra equation and no statistical model. Hovsepyan (arXiv:2106.01471) gives optimal bounds for analytic continuation from a finite set of points in a reproducing kernel Hilbert space, for a fixed data set and small data error. In Part B the number of points grows with the precision, and no Hilbert space norm is used. Neither result is used in the proof.
7. *A numerical cross-check.* A linear program for the linearised problem (`src/lp_modulus.py`, output in `runs/lp_modulus.log`) gives the largest kernel change that is invisible at lags $`1,\dots,m`$. The inverse square of its value grows by about 109, 139, 155, 161, 167 and 157 each time $`m`$ doubles from $`1`$ to $`64`$. This is linear growth in $`\log m`$, as the theorem predicts. It is not part of the proof.
