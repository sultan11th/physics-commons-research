# The sharp two-channel constant for an equally spaced spectrum

Problem PC-91047 of Physics Commons (proposal issue 9131).

## 0. Statement

Let $`n\ge 3`$, $`e=(n-1)/2`$, $`D=\mathrm{diag}(-e,1-e,\dots,e)`$ and $`H=D-iVV^T`$ with $`V\in\mathbb R^{n\times 2}`$.
Let $`\alpha_{n,2}=\sup_V\min_{\lambda\in\sigma(H)}(-\mathrm{Im}\lambda)`$ and $`c_n=\pi/\alpha_{n,2}-\log n`$.

**Theorem.** The sequence $`c_n`$ converges, and its limit is the unique real root $`b_2`$ of

```math
\int_0^\infty e^{-bu}\,\frac{u-2}{\Gamma(u)}\,du=0,\qquad b_2=-0.05833281812070646\ldots
```

Consequences.

- The number $`b_*-\log 2=0.72635026\ldots`$ of the alternating split is not the limit, the lower limit or the upper limit.
  The true constant is smaller by $`0.78468308\ldots`$. Two channels beat the alternating split by
  $`\alpha_{n,2}-\alpha^{\rm alt}_n=(\pi\cdot 0.78468\ldots+o(1))/(\log n)^2`$.
- The limit is reached by two blocks that do not share any level. Coupling a level to both channels gives no gain in the constant.

Here $`b_*=1.41949744\ldots`$ is the root of $`\int_0^\infty e^{-bu}(u-1)/\Gamma(u)\,du=0`$. This is the equation of the problem,
because $`1/\Gamma(u-1)=(u-1)/\Gamma(u)`$.

**Uniqueness and signs.** For $`r=1,2`$ put $`I_r(b)=\int_0^\infty e^{-bu}(u-r)/\Gamma(u)\,du`$. The function
$`e^{rb}I_r(b)=\int_0^\infty e^{-b(u-r)}(u-r)/\Gamma(u)\,du`$ has derivative $`-\int_0^\infty (u-r)^2e^{-b(u-r)}/\Gamma(u)\,du\lt 0`$. So $`I_r`$ has at most one
root, is positive below it and negative above it. The program `verify.py` encloses the roots. It proves
$`I_2(b)\gt 0\gt I_2(b')`$ at the ends $`b\lt b'`$ of a short interval around $`b_2`$, and the same for $`I_1`$ and $`b_*`$. In particular $`b_2\lt 0\lt b_*\lt 2`$.

**Notation.** $`g(v)=1/\Gamma(v)`$, an entire function with simple zeros at $`0,-1,-2,\dots`$. It is positive on $`(0,\infty)`$, and on $`(-k-1,-k)`$ it has the sign
$`(-1)^{k+1}`$ for $`k=0,1,2,\dots`$. The *depth* of a real point $`z`$ is $`e-z`$, so the levels have depths $`0,1,\dots,n-1`$.
$`Q(z)=\prod_{k=0}^{n-1}(z-e+k)`$. $`C`$ denotes constants that may change from line to line. Their dependence is stated.

**Numerical facts used.** Each is an enclosure proved by `verify.py`.

- (N1) the enclosures of $`b_2`$ and $`b_*`$, with $`b_2\in(-0.06,-0.05)`$ and $`b_*\lt 2`$.
- (N2) $`\int_0^\infty \frac{u-1}{(u+1)\Gamma(u)}du\gt 0`$ (its value is $`0.6374\ldots`$).
- (N3) $`\int_0^\infty e^{-bu}\frac{(u-1)(u-3)}{\Gamma(u)}du\gt 0.0936`$ for all $`b_2\le b\le b_2+\frac18`$. (At $`b=b_2`$ the value is $`0.4725\ldots`$)
  The program encloses the integral and its first derivative at $`b_2+\frac1{32}`$ and $`b_2+\frac3{32}`$. The second derivative is at most
  $`\int_0^\infty u^2((u-2)^2+1)e^{-b_2u}/\Gamma(u)\,du`$ in absolute value, because $`|(u-1)(u-3)|\le(u-2)^2+1`$. Taylor's formula then covers the interval.

---

# Part A. Converse: $`\liminf c_n\ge b_2`$

## A1. Phase count

Let $`V`$ be given with minimal width $`a\gt 0`$. Write the eigenvalues as $`x_j-i\eta_j`$ with $`\eta_j\ge a`$, and $`\rho_j=e-x_j`$, ordered so that $`\rho_1\le\rho_2\le\dots\le\rho_n`$. Since $`x_j`$ is the
real part of a value of the quadratic form of $`H`$ at a unit vector, $`0\le\rho_j\le n-1`$. Let $`P(z)=\det(z-H)=\prod_j(z-x_j+i\eta_j)`$ and

```math
\Phi(v)=\sum_{j=1}^n\arg(v+\rho_j+i\eta_j),\qquad 0\lt \arg\lt \pi .
```

This is a continuous argument of $`P(e+v)`$. It decreases in $`v`$ and tends to $`0`$ as $`v\to\infty`$.

**Lemma 1** (known, Section 11 of the proposers' note). For every integer $`0\le m\lt n`$, $`m\pi\le\Phi(-m)\le(m+1)\pi`$.

*Proof.* No row $`v_k`$ of $`V`$ vanishes, because a zero row gives a real eigenvalue. For real $`x`$ that is not a level let $`K(x)=V^T(x-D)^{-1}V=\sum_k v_kv_k^T/(x-d_k)`$, a real symmetric $`2\times2`$ matrix
with eigenvalues $`\lambda_1,\lambda_2`$. The determinant identity gives $`P(x)=Q(x)\det(I+iK(x))=Q(x)(1+i\lambda_1)(1+i\lambda_2)`$. The sign of $`Q(x)`$ is $`(-1)^{N}`$, where $`N=N(x)`$ is the number of levels above $`x`$. So

```math
\Psi(x)=\pi N(x)+\arctan\lambda_1(x)+\arctan\lambda_2(x)
```

is an argument of $`P(x)`$, and $`\Phi-\Psi`$ (at the same point) is a multiple of $`2\pi`$. It is constant on each interval between levels. It is $`0`$ to the right of all levels because both terms tend to $`0`$ at $`+\infty`$.
Now let $`x`$ decrease through a level $`d_k`$. Near $`d_k`$ we have $`K(x)=v_kv_k^T/(x-d_k)+K_0(x)`$ with $`K_0`$ continuous. In an orthonormal basis $`v_k/|v_k|,w`$ the trace and the determinant show that one eigenvalue is $`|v_k|^2/(x-d_k)+O(1)`$ and
the other tends to $`\mu=w^TK_0(d_k)w`$. So the sum of the arctangents jumps from $`\pi/2+\arctan\mu`$ to $`-\pi/2+\arctan\mu`$, and $`\pi N`$ increases by $`\pi`$. Hence $`\Psi`$ has equal limits on both sides, and $`\Phi=\Psi`$ everywhere off the levels.
At the level of depth $`m`$ the limit from the right is $`\pi m+\pi/2+\arctan\mu`$, which lies in $`[m\pi,(m+1)\pi]`$. $`\square`$

Put $`\theta_j=\arg(\rho_j+i\eta_j)`$. Then $`\sum_j\theta_j=\Phi(0)\le\pi`$. We use two consequences of the concavity of $`\arctan`$ on $`[0,\infty)`$. If $`0\le s\lt \rho`$, then

```math
\arg(\rho-s+i\eta)\le\frac{\rho}{\rho-s}\arg(\rho+i\eta),\tag{A1}
```

because $`\arctan(\lambda y)\le\lambda\arctan y`$ for $`\lambda\ge1`$, $`y\geq 0`$.

**Lemma 2** (known, same section of the note). $`\rho_j\le j+4\sqrt j+5`$ for all $`j`$, and $`\rho_j\ge j/2-2`$ for all $`j`$.

*Proof.* Let $`m\lt n`$ be a nonnegative integer and $`R\gt 0`$. The $`j`$ with $`\rho_j\ge m+R`$ contribute to $`\Phi(-m)`$ at most $`(1+m/R)\sum\theta_j\le(1+m/R)\pi`$ by (A1). The others contribute less than $`\pi`$ each. By Lemma 1 at least $`m-1-m/R`$ of the $`\rho_j`$ are below $`m+R`$.
Take $`m=j+\lceil2\sqrt j\rceil+4`$ and $`R=2\sqrt j`$. Then

```math
m-1-m/R=m\Big(1-\frac1{2\sqrt j}\Big)-1\ \ge\ (j+2\sqrt j+4)\Big(1-\frac1{2\sqrt j}\Big)-1=j+\tfrac32\sqrt j+2-\tfrac{2}{\sqrt j}\ \ge\ j+1 .
```

So if $`m\lt n`$, then $`\rho_j\lt m+R\le j+4\sqrt j+5`$. If $`m\ge n`$, then $`\rho_j\le n-1\lt m`$, which is enough.
For the lower bound let $`x=\rho_j`$ and $`R=\lceil x\rceil\le n-1`$. At least $`j`$ of the distances are $`\le R`$. Each contributes at least $`\pi/2`$ to $`\Phi(-R)\le(R+1)\pi`$. So $`j\le2(R+1)\le2(x+2)`$. $`\square`$

## A2. Compactness along near-optimal designs

Suppose $`\liminf c_n\lt b_2`$. Choose for each $`n`$ in a suitable subsequence a matrix $`V_n`$ with minimal width $`a=a_n\gt 0`$ (positive widths exist, since one channel coupled to every level has no real eigenvalue) such that
$`\pi/a_n-\log n\to c\in[-\infty,b_2)`$. All limits below are along this subsequence, which is refined finitely or countably many times.

**(a) $`a\to0`$, $`c\gt -\infty`$ and $`a\log n\to\pi`$.** By Lemma 2, $`\pi\ge\sum_j\arctan(a/(j+4\sqrt j+5))`$. If $`a`$ stayed above a positive number along a subsequence, the right side would tend to infinity. So $`a\to0`$.
From $`\arctan x\ge x-x^3/3`$ and $`\sum_j(1/j-1/(j+4\sqrt j+5))\lt \infty`$ the right side is at least $`a(\log n-C)`$. So $`\pi/a\ge\log n-C`$, and $`c`$ is a real number.

**(b) $`\theta_j\le Ca`$ and more.** Put $`\phi_j=\arctan(a/(j+4\sqrt j+5))`$ and $`\varepsilon_j=\theta_j-\phi_j\ge0`$. Then $`\sum_j\varepsilon_j\le\pi-a(\log n-C)\le Ca`$, since $`\pi/a-\log n`$ is bounded. As $`\phi_j\le a/j`$, we get $`\theta_j\le Ca`$ for all $`j`$.

**(c) $`\rho_1`$ is bounded below.** From $`\arctan(a/\rho_1)\le\theta_1\le Ca`$ we get $`\rho_1\ge1/C`$ for large $`n`$. For each fixed $`j`$ the $`\rho_j`$ are bounded by Lemma 2. Refine so that $`\rho_j\to r_j`$ for every fixed $`j`$. Then
$`0\lt r_1\le r_2\le\dots`$ and $`j/2-2\le r_j\le j+4\sqrt j+5`$.

**(d) $`r_1\le2`$.** Suppose $`\rho_1\ge2+\epsilon`$ along a subsequence with $`\epsilon\gt 0`$. By Lemma 1, $`\Phi(-2)-\Phi(0)\ge\pi`$. Let $`R\gt 2`$ be an integer. The $`j`$ with $`\rho_j\le R`$ number at most $`2(R+1)`$, as in the proof of Lemma 2. Each increases its angle by at most
$`\frac{2+\epsilon}{\epsilon}\theta_j\le C_\epsilon a`$. The $`j`$ with $`\rho_j\gt R`$ increase their angles in total by at most $`\frac{2}{R-2}\sum\theta_j\le\frac{2\pi}{R-2}`$ by (A1). For $`R=6`$ and $`n`$ large the sum is below $`\pi`$, a contradiction.

**(e) The limit function.** From $`\theta_j\ge\arctan(a/\rho_j)\ge a/\rho_j-a^3/(3\rho_j^3)`$ and Lemma 2 with (c), $`\sum_j1/\rho_j\le\pi/a+Ca^2`$. From Lemma 2, $`\sum_j1/\rho_j\ge\log n-C`$. So $`\gamma_n:=\sum_j1/\rho_j-\log n`$ is bounded. Refine so that
$`\gamma_n\to\gamma_\infty`$. Put $`p_n(v)=\prod_j(v+\rho_j)`$ and

```math
F_n(v)=\frac{p_n(v)}{p_n(0)n^v}=e^{\gamma_nv}\prod_{j=1}^n\Big(1+\frac v{\rho_j}\Big)e^{-v/\rho_j}.
```

The lower bound $`\rho_j\ge\max(1/C,j/2-2)`$ makes $`\sum_{j\gt J}\rho_j^{-2}`$ small uniformly in $`n`$ for large $`J`$. So $`F_n\to F`$ locally uniformly on $`\mathbb C`$, where

```math
F(v)=e^{\gamma_\infty v}\prod_{j\ge1}\Big(1+\frac v{r_j}\Big)e^{-v/r_j}.
```

$`F`$ is entire, $`F\gt 0`$ on $`(-r_1,\infty)`$ and $`F(-r_1)=0`$. For $`v\gt -r_1`$, $`F'(v)/F(v)=\gamma_\infty+\sum_j\big(\frac1{v+r_j}-\frac1{r_j}\big)`$. As $`v\to\infty`$ this tends to $`-\infty`$, since $`\sum1/r_j=\infty`$. This divergence follows from the upper bound $`r_j\le j+4\sqrt j+5`$ in (c), which comes from Lemma 2. Hence for every real $`c`$

```math
e^{-cv}F(v)\to0\qquad(v\to\infty).\tag{A2}
```

## A3. The limit inequality

Let $`B=\mathrm{Im}P`$ on the real line and $`\hat B_n(v)=\dfrac{B(e+v)}{a\,p_n(0)\,n^v}`$.

**Lemma 3.** For every fixed $`v\gt -r_1`$, $`\limsup_n\hat B_n(v)\le cF(v)-F'(v)`$.

*Proof.* For large $`n`$ we have $`v+\rho_1\ge1/C`$. *Upper bound.* Since $`\eta_j\ge a`$,

```math
\frac{\pi-\Phi(v)}a\le\frac\pi a-\sum_j\frac1{v+\rho_j}+\frac{a^2}3\sum_j\frac1{(v+\rho_j)^3} .
```

The last term is $`O(a^2)`$. By (e), $`\sum_j\frac1{v+\rho_j}=\log n+\gamma_n+\sum_j\big(\frac1{v+\rho_j}-\frac1{\rho_j}\big)`$, and the last sum converges to the sum with $`r_j`$ by the uniform tail bound. So the right side tends to $`c-F'(v)/F(v)`$.
*Lower bound.* If $`v\ge0`$, then $`\Phi(v)\le\Phi(0)\le\pi`$. If $`-r_1\lt v\lt 0`$, then by (A1) and (b)

```math
\Phi(v)-\Phi(0)\le\sum_j\frac{|v|}{\rho_j-|v|}(\phi_j+\varepsilon_j)\le C\Big(a\sum_j\frac1{j(\rho_j-|v|)}+\sum_j\varepsilon_j\Big)\le Ca .
```

So $`\pi-\Phi(v)\ge-Ca`$ in both cases, and $`|\pi-\Phi(v)|\le Ca`$.
*Conclusion.* $`B(e+v)=|P(e+v)|\sin\Phi(v)=|P(e+v)|\sin(\pi-\Phi(v))\le|P(e+v)|\,(\pi-\Phi(v)+Ca^3)`$. Moreover $`|P(e+v)|=p_n(v)\prod_j(1+\eta_j^2/(v+\rho_j)^2)^{1/2}`$. The angles $`\arctan(\eta_j/(v+\rho_j))`$ are at most $`C\theta_j\le Ca`$ by (A1), so the logarithm of the last product is at most
$`C\sum_j\theta_j^2\le Ca\sum_j\theta_j\le Ca`$. Hence $`|P(e+v)|=p_n(v)(1+o(1))`$. Dividing by $`a\,p_n(0)n^v`$ gives $`\hat B_n(v)\le F_n(v)(1+o(1))\big(\frac{\pi-\Phi(v)}a+o(1)\big)`$, where $`(\pi-\Phi(v))/a`$ is bounded. Since $`F_n(v)\to F(v)\gt 0`$, the claim follows. $`\square`$

**Lemma 4.** After refinement there is a finite positive or zero measure $`\mu`$ on the compact space $`\{0,1,2,\dots\}\cup\{\infty\}`$ with

```math
\hat B_n(v)\to\hat B(v)=g(v)\int\frac{1+k}{v+k}\,d\mu(k)\qquad(v\in\mathbb R,\ v\ne0,-1,-2,\dots),
```

where $`(1+k)/(v+k)`$ means $`1`$ at $`k=\infty`$.

*Proof.* By $`P=Q\det(I+iK)`$, $`B=Q\,\mathrm{tr}K`$, so $`B(e+v)=Q(e+v)\sum_{k=0}^{n-1}w_k/(v+k)`$, where $`w_k\ge0`$ is the squared length of the row of the level of depth $`k`$. Put
$`R_n(v)=Q(e+v)/(\Gamma(n)n^v)=\Gamma(n+v)/(\Gamma(n)n^v\Gamma(v))`$ and $`\mu_n=\sum_k\frac{\Gamma(n)w_k}{a\,p_n(0)(1+k)}\delta_k`$. Then $`\hat B_n(v)=R_n(v)\int\frac{1+k}{v+k}d\mu_n`$. Here $`R_n(1)=1`$, so $`\mu_n`$ has total mass $`\hat B_n(1)`$, which is bounded by Lemma 3. Take a weak-* limit $`\mu`$. For fixed $`v\notin\{0,-1,\dots\}`$
the function $`k\mapsto(1+k)/(v+k)`$ is continuous on the compact space. Finally $`R_n(v)\to g(v)`$ by Stirling's formula. $`\square`$

## A4. The kernel lemma

For $`k\in\{0,1,2,\dots\}`$, $`c\in\mathbb R`$ and $`t\ge0`$ put

```math
\Phi_k(t)=\int_{-t}^\infty e^{-cv}\frac{g(v)}{v+k}\,dv,\qquad\Phi_\infty(t)=\int_{-t}^\infty e^{-cv}g(v)\,dv .
```

The integrands are entire because $`g(-k)=0`$.

**Lemma 5.** If $`c\lt b_2`$, then $`\Phi_k(t)\gt 0`$ for all $`0\le t\le2`$ and all $`k\in\{0,1,2,\dots,\infty\}`$.

*Proof.* $`\Phi_k'(t)=e^{ct}g(-t)/(k-t)`$ and $`\Phi_\infty'(t)=e^{ct}g(-t)`$. On $`(0,1)`$ we have $`g(-t)\lt 0`$, and on $`(1,2)`$ we have $`g(-t)\gt 0`$. We also use

```math
g(u-1)=\frac{u-1}{\Gamma(u)},\qquad g(u-2)=\frac{(u-1)(u-2)}{\Gamma(u)} .
```

*$`k=0`$.* $`\Phi_0'\gt 0`$ on $`(0,1)`$ and $`\Phi_0'\lt 0`$ on $`(1,2)`$. So the minimum over $`[0,2]`$ is at an endpoint. $`\Phi_0(0)\gt 0`$ since the integrand is positive. With $`v=u-2`$,
$`\Phi_0(2)=e^{2c}\int_0^\infty e^{-cu}(u-1)/\Gamma(u)\,du=e^{2c}I_1(c)\gt 0`$ because $`c\lt b_2\lt b_*`$.

*$`k=1`$.* $`\Phi_1'\lt 0`$ on $`(0,1)`$ and on $`(1,2)`$. So the minimum is at $`t=2`$, and $`\Phi_1(2)=e^{2c}\int_0^\infty e^{-cu}(u-2)/\Gamma(u)\,du=e^{2c}I_2(c)\gt 0`$ because $`c\lt b_2`$.

*$`k\ge2`$ and $`k=\infty`$.* $`\Phi_k'\lt 0`$ on $`(0,1)`$ and $`\Phi_k'\gt 0`$ on $`(1,2)`$. So the minimum is at $`t=1`$. With $`v=u-1`$, $`\Phi_\infty(1)=e^cI_1(c)\gt 0`$, and $`\Phi_k(1)=e^cJ_k(c)`$ with
$`J_k(c)=\int_0^\infty e^{-cu}\frac{u-1}{(u+k-1)\Gamma(u)}du`$. For $`k=2`$, $`e^cJ_2(c)=\int_0^\infty e^{-c(u-1)}\frac{u-1}{(u+1)\Gamma(u)}du`$ has a negative derivative in $`c`$. Since $`c\lt b_2\lt 0`$, it is larger than $`J_2(0)`$, which is positive by (N2).
If $`J_k(c)\gt 0`$, then $`J_{k+1}(c)\gt 0`$. Indeed the integrand of $`J_{k+1}`$ is that of $`J_k`$ times $`q(u)=(u+k-1)/(u+k)`$. The factor $`q`$ is positive and increasing, and the integrand of $`J_k`$ is negative on $`(0,1)`$ and positive on $`(1,\infty)`$. So $`J_{k+1}(c)\ge q(1)J_k(c)\gt 0`$. $`\square`$

## A5. End of the converse

Let $`E(v)=e^{-cv}F(v)`$. Then $`E(-r_1)=0`$, $`E\gt 0`$ on $`(-r_1,\infty)`$ and $`E(v)\to0`$ at $`+\infty`$ by (A2). By Lemmas 3 and 4,
$`-E'(v)=e^{-cv}(cF-F')(v)\ge e^{-cv}\hat B(v)`$ for $`v\gt -r_1`$ outside the integers.

If $`\mu=0`$, then $`E'\le0`$ on $`(-r_1,\infty)`$, so $`E\le E(-r_1)=0`$ there, a contradiction.

If $`\mu\ne0`$, integrate from $`-r_1`$ to $`T`$ and let $`T\to\infty`$:

```math
0=E(-r_1)-\lim_{T\to\infty} E(T)\ \ge\ \int_{-r_1}^\infty e^{-cv}\hat B(v)\,dv=\int(1+k)\Phi_k(r_1)\,d\mu(k),
```

where $`(1+k)\Phi_k`$ means $`\Phi_\infty`$ at $`k=\infty`$. Fubini's theorem applies, because $`|g(v)(1+k)/(v+k)|`$ is bounded for $`v\in[-2,1]`$ uniformly in $`k`$, and is at most $`g(v)`$ for $`v\ge1`$. By (c) and (d), $`0\lt r_1\le2`$. By Lemma 5 the integrand on the right is positive for every $`k`$, so the right side is positive. This is a contradiction.

Hence $`\liminf c_n\ge b_2`$ for arbitrary real couplings. $`\square`$

---

# Part B. Construction: $`\limsup c_n\le b_2`$

## B1. One block (known, Section 5 of the note)

Let $`S\subset\{0,\dots,n-1\}`$ be a nonempty set of depths with $`m`$ elements and $`Q_S(z)=\prod_{s\in S}(z-e+s)`$. For $`a\gt 0`$ let $`f=\sec(a\,d/dz)Q_S`$, where the power series is applied to the polynomial.

**Lemma 6.** If $`f`$ has $`m`$ real zeros, then there is a real vector $`w`$ with nonzero entries such that all eigenvalues of $`D_S-iww^T`$ have imaginary part $`-a`$. Here $`D_S`$ is the diagonal matrix with the levels of $`S`$.

*Proof.* $`P(z)=f(z+ia)`$ is monic of degree $`m`$, and its zeros lie on $`\mathrm{Im}z=-a`$. On the real line $`P=\cos(a\,d/dz)f+i\sin(a\,d/dz)f=Q_S+iB`$ with $`B`$ real of degree at most $`m-1`$. At a zero $`d`$ of $`Q_S`$, $`P(d)=iB(d)\ne0`$, and
$`\mathrm{Im}\frac{P'(d)}{P(d)}=-\frac{Q_S'(d)}{B(d)}`$. On the other hand $`P'/P(d)=\sum_j1/(d-x_j+ia)`$ has negative imaginary part. So $`B(d)/Q_S'(d)\gt 0`$. Let $`w_d`$ be its square root. Then $`B/Q_S=\sum_dw_d^2/(z-d)`$ and $`\det(z-D_S+iww^T)=Q_S(1+iB/Q_S)=P`$. $`\square`$

If the depths are divided into two sets $`S_1,S_2`$ and both satisfy the hypothesis with the same $`a`$, then the matrix $`V`$ whose first column carries $`w^{(1)}`$ on $`S_1`$ and whose second column carries $`w^{(2)}`$ on $`S_2`$ gives a block diagonal $`H`$. So $`\alpha_{n,2}\ge a`$.

With $`\kappa=\pi/(2a)`$ we have, for every polynomial,

```math
f(z)=\frac\kappa\pi\int_{\mathbb R}Q_S(z+u)\,\mathrm{sech}(\kappa u)\,du,\tag{B1}
```

since $`\frac\kappa\pi\int e^{tu}\mathrm{sech}(\kappa u)du=\sec(\pi t/(2\kappa))=\sec(at)`$ for $`|t|\lt \kappa`$.

## B2. Signs near the edge

For a set $`A`$ of nonnegative integers let $`W_A(v)=v^{\delta}\prod_{s\in A,s\gt 0}(1+v/s)e^{-v/s}`$, where $`\delta=1`$ if $`0\in A`$ and $`\delta=0`$ otherwise.

**Lemma 7.** Let $`A`$ be a set of nonnegative integers with $`\sum_{s\in A,s\gt 0}1/s=\infty`$. For $`j=1,2,\dots`$ let $`S^{(j)}`$ be finite sets of nonnegative integers and $`N_j\to\infty`$ with $`S^{(j)}\cap[0,N_j]=A\cap[0,N_j]`$.
Let $`\kappa_j\to\infty`$ and $`\tau_j:=\kappa_j-\sum_{s\in S^{(j)},s\gt 0}1/s\to\tau`$. Let $`f_j`$ be the function (B1) of $`S^{(j)}`$ with $`\kappa=\kappa_j`$. Then for each fixed $`t\ge0`$ there are positive numbers $`C_j(t)`$ with

```math
C_j(t)f_j(e-t)\to F(t):=\int_{-t}^\infty e^{-\tau v}W_A(v)\,dv .
```

*Proof.* Put $`u=v+t`$ in (B1). Up to a positive factor $`Q_S(e+v)`$ equals $`\tilde Q(v)=v^\delta\prod_{s\gt 0}(1+v/s)=e^{(\kappa_j-\tau_j)v}W_S(v)`$, and $`\mathrm{sech}(\kappa(v+t))=2e^{-\kappa t}e^{-\kappa v}/(1+e^{-2\kappa(v+t)})`$. So up to a positive factor $`f_j(e-t)`$ is

```math
\int_{\mathbb R}\frac{e^{-\tau_jv}W_S(v)}{1+e^{-2\kappa_j(v+t)}}\,dv,\qquad S=S^{(j)}.
```

*The part $`v\ge-t`$.* $`W_S\to W_A`$ locally uniformly, because the factors with $`s\gt N_j`$ contribute $`\exp(O(v^2/N_j))`$. The denominator is at least $`1`$ and tends to $`1`$ for $`v\gt -t`$. For $`v\ge0`$ each factor $`(1+v/s)e^{-v/s}`$ is at most $`1`$. So for any fixed $`N_0`$ and large $`j`$,

```math
0\le W_S(v)\le v^\delta\prod_{s\in A,0\lt s\le N_0}(1+v/s)\,\exp\Big(-v\sum_{s\in A,0\lt s\le N_0}1/s\Big).\tag{B2}
```

Since the harmonic sum of $`A`$ diverges, for every $`\Lambda`$ there is a bound $`W_S(v)\le C_\Lambda e^{-\Lambda v}`$ for all $`v\ge0`$ and large $`j`$. Dominated convergence gives the limit $`F(t)`$ for this part.

*The part $`v=-x`$ with $`x\gt t`$.* We show that it tends to $`0`$. The integrand is at most $`e^{\tau_jx}|W_S(-x)|e^{-2\kappa_j(x-t)}`$ in absolute value. From $`|1-x/s|\le\max(1,x/s)`$, from $`(1-y)e^y\le1`$ for $`0\le y\le1`$, from $`\sum_{1\le s\lt x}\log(x/s)\le x`$ and from $`\sum_{1\le s\lt x}x/s\le x(1+\log^+x)`$ we get
$`|W_S(-x)|\le(1+x)e^{2x+x\log^+x}`$. On $`t\le x\le t+1`$ the integrand is therefore at most $`C_te^{-2\kappa_j(x-t)}`$, and the integral is $`O(1/\kappa_j)`$. On $`t+1\le x\le\kappa_j^2`$ (for large $`j`$) we have $`x\le(t+1)(x-t)`$ and $`\log x\le2\log\kappa_j`$. So the exponent is at most
$`(x-t)\big[(t+1)(|\tau_j|+3+2\log\kappa_j)-2\kappa_j\big]\le-\kappa_j(x-t)`$ for large $`j`$, and the integral tends to $`0`$.
On $`x\ge\kappa_j^2`$ use $`|\tilde Q(-x)|\le\tilde Q(x)`$. The integrand is at most $`e^{\kappa_jx}\tilde Q(x)e^{-2\kappa_j(x-t)}=e^{2\kappa_jt-\tau_jx}W_S(x)\le C e^{2\kappa_jt-x}`$ by the bound after (B2) with $`\Lambda=|\tau|+2`$. Its integral over $`x\ge\kappa_j^2`$ tends to $`0`$. $`\square`$

## B3. Signs in the interior

Let $`S`$ be a finite set of nonnegative integers with $`m`$ elements, $`s\lt s'`$ two consecutive elements of $`S`$, $`y=(s+s')/2`$ and $`z=e-y`$. Let $`k`$ be the number of elements of $`S`$ below $`y`$ in depth (these are the levels above $`z`$), and assume $`k\le m/2`$.
Let $`p_1\lt \dots\lt p_k`$ be the distances from $`y`$ to the elements less than $`y`$, and $`q_1\lt \dots\lt q_{m-k}`$ the distances to the elements greater than $`y`$. Since the elements are integers and $`s'-s\ge1`$, $`p_j,q_j\ge j-\frac12`$. Put

```math
T=\sum_{j}\frac1{q_j}-\sum_j\frac1{p_j},\qquad T^*=\sum_{j\le k}\Big|\frac1{q_j}-\frac1{p_j}\Big|+\sum_{j\gt k}\frac1{q_j},\qquad G=\kappa-T,\quad G^*=\kappa-T^* .
```

Clearly $`T\le T^*`$ and $`G\ge G^*`$.

**Lemma 8.** If $`G^*\ge\pi+1`$ and $`16\,e^{\pi^2/16}\,G\,e^{-(G^*-\pi)/2}\lt 1`$, then $`f(z)`$ is nonzero and has the sign $`(-1)^k`$.

*Proof.* $`Q_S(z)`$ has the sign $`(-1)^k`$, and $`\dfrac{Q_S(z+u)}{Q_S(z)}=\prod_j\Big(1+\dfrac u{q_j}\Big)\prod_j\Big(1-\dfrac u{p_j}\Big)`$.

*Upper bound for all real $`u`$.* For $`j\le k`$, $`\big|(1+\frac u{q_j})(1-\frac u{p_j})\big|\le1+|u|\big|\frac1{q_j}-\frac1{p_j}\big|+\frac{u^2}{p_jq_j}\le e^{|u||1/q_j-1/p_j|}\Big(1+\frac{u^2}{(j-1/2)^2}\Big)`$. For $`j\gt k`$ the factor is at most $`e^{|u|/q_j}`$. By the product formula for $`\cosh`$,
$`|Q_S(z+u)/Q_S(z)|\le\cosh(\pi u)e^{T^*|u|}`$.

*Lower bound for $`0\le u\le1/4`$.* Each factor is $`1+x`$ with $`|x|\le1/2`$, and $`\log(1+x)\ge x-x^2`$ there. The sum of $`q_j^{-2}`$ and $`p_j^{-2}`$ is at most $`2\sum_j(j-1/2)^{-2}=\pi^2`$. So $`Q_S(z+u)/Q_S(z)\ge e^{uT-\pi^2/16}`$.

*Conclusion.* The quotient is positive for $`|u|\lt 1/2`$. With $`e^{-\kappa u}\le\mathrm{sech}(\kappa u)\le2e^{-\kappa u}`$ for $`u\ge0`$, (B1) gives

```math
\frac{\pi f(z)}{\kappa Q_S(z)}\ \ge\ e^{-\pi^2/16}\int_0^{1/4}e^{-Gu}du-4\int_{1/2}^\infty e^{-(G^*-\pi)u}du\ \ge\ \frac{e^{-\pi^2/16}}{2G}-\frac{4e^{-(G^*-\pi)/2}}{G^*-\pi}.
```

Here $`1-e^{-G/4}\ge1/2`$ because $`G\ge\pi+1\gt 4\log2`$. Since $`G^*-\pi\ge1`$, the hypothesis makes the right side positive. $`\square`$

**Lemma 9.** Let $`r\in(0,1]`$ and $`C_0\ge1`$. There is a constant $`C=C(r,C_0)`$ with the following property. Let $`S,y,k`$ be as above, and let $`r\le\rho_-\le\rho_+\le1`$ be numbers such that
for all $`0\lt x\le y/2`$ the number of elements of $`S`$ in each of the intervals $`(y-x,y)`$ and $`(y,y+x)`$ lies in $`[\rho_-x-C_0,\rho_+x+C_0]`$. Let also $`k\ge ry-C_0`$. Put $`\tau=\kappa-\sum_{s\in S,s\gt 0}1/s`$. Then

```math
G^*\ge\tau+\sum_{s\in S,\,0\lt s\lt y}\frac1s-(\rho_+-\rho_-)\log^+y-C,\qquad G\le\tau+2\log^+y+C .
```

*Proof.* Let $`J`$ be the largest integer $`\geq 0`$ with $`J\le\rho_-y/2-C_0`$ (and $`J=0`$ if there is none). For $`1\le j\le J`$ the windows of length $`y/2`$ contain at least $`j`$ elements, so $`p_j,q_j\le y/2`$. The interval of length $`p_j`$ next to $`y`$ (open) has $`j-1`$ elements, so $`p_j\le(j+C_0)/\rho_-`$, and slightly longer intervals have at least $`j`$ elements, so
$`p_j\ge(j-C_0)/\rho_+`$. The same holds for $`q_j`$. For $`2C_0\le j\le J`$,

```math
\Big|\frac1{q_j}-\frac1{p_j}\Big|\le\frac{\rho_+}{j-C_0}-\frac{\rho_-}{j+C_0}\le\frac{\rho_+-\rho_-}j+\frac{4C_0}{j^2}.
```

For $`j\lt 2C_0`$ the difference is at most $`2`$. As $`J\le y`$, the sum over $`j\le J`$ is at most $`(\rho_+-\rho_-)\log^+y+C`$.
For $`J\lt j\le k`$ we use $`p_j,q_j\ge j-\frac12`$. We have $`k\le y+1`$ and $`J+1\ge\max(1,ry/2-C_0)`$, so $`\sum_{J\lt j\le k}1/(j-\frac12)\le2+\log\frac{y+1}{J+1/2}\le C`$.
For $`j\gt k`$ with $`q_j\le y/2`$ there are at most $`y/2+1`$ indices, and $`q_j\ge k+\frac12\ge\max(\frac12,ry-C_0)`$. Their sum is at most $`C`$.
The elements with $`q_j\gt y/2`$ are the $`s\in S`$ with $`s\gt 3y/2`$, and

```math
\sum_{s\gt 3y/2}\frac1{s-y}=\sum_{s\gt 3y/2}\frac1s+\sum_{s\gt 3y/2}\frac y{s(s-y)}\le\sum_{s\in S,s\gt 3y/2}\frac1s+\sum_{s\gt 3y/2}\frac{3y}{s^2},
```

where the last sum is over integers and is at most a constant, since $`y\geq 1/2`$. Together $`T^*\le\sum_{s\in S,s\gt 3y/2}\frac1s+(\rho_+-\rho_-)\log^+y+C`$. Subtract this from $`\kappa=\tau+\sum_{s\in S,s\gt 0}1/s`$ to get the first claim.
For the second claim, $`1/(s-y)\ge1/s`$ for $`s\gt y`$, so $`G=\kappa-T\le\tau+\sum_{0\lt s\lt y}\frac1s+\sum_{s\lt y}\frac1{y-s}\le\tau+2\log^+y+C`$, since the numbers $`y-s`$ are at least $`\frac12,\frac32,\dots`$ $`\square`$

## B4. The two sets

Fix $`\epsilon\in(0,1/4)`$ and an integer $`M\ge4/\epsilon`$. Put

```math
b_1=b_2+\epsilon/2,\qquad b=b_1+2/M\le b_2+\epsilon .
```

**The set $`A_2`$.** Choose integers $`1=X_{M+1}\lt X_M\lt X_{M-1}\lt \dots\lt X_3\lt X_2\leq X_1`$. The set $`A_2`$ starts with $`1`$. Its consecutive differences are $`M`$ up to the element $`X_M`$, then $`M-1`$ up to the element $`X_{M-1}`$, and so on, with $`m`$ from $`X_{m+1}`$ to $`X_m`$ for $`m=M,M-1,\dots,3`$. Then they are $`2`$ from $`X_3`$ to $`X_2`$.
Then they are $`1,2,1,2,\dots`$ from $`X_2`$ to $`X_1`$ (whole periods). After $`X_1`$ they are always $`2`$. So $`A_2`$ has the density $`\rho=1/m`$ on $`(X_{m+1},X_m)`$ for $`3\le m\le M`$, $`1/2`$ on $`(X_3,X_2)`$, $`2/3`$ on $`(X_2,X_1)`$ and $`1/2`$ beyond $`X_1`$. Let $`A_1=\{0,1,2,\dots\}\setminus A_2`$, with density $`1-\rho`$.
Let $`\Lambda`$ be a large parameter. We choose $`X_M\ge\Lambda`$ and

```math
\log X_{m-1}\ge10\log X_m\quad(m=M,M-1,\dots,3).\tag{B3}
```

$`X_1`$ is chosen below. Every density stretch consists of whole periods. So for $`x\ge1`$ the number of elements of $`A_2`$ in $`[0,x]`$ differs from $`1+\int_1^x\rho`$ by at most $`1`$, and the numbers of elements of $`A_1`$ or $`A_2`$ in an interval differ from the integral of the density by at most $`3`$.

**The balance.** Let $`\beta_i=\lim_{N\to\infty}\big(\sum_{s\in A_i,0\lt s\le N}\frac1s-\frac12\log N\big)`$. The limits exist and $`\beta_1+\beta_2=\gamma`$. By partial summation and the counting bound,

```math
\beta_2=\int_1^{X_1}\Big(\rho-\frac12\Big)\frac{dx}x+O(1)=-\sum_{m=3}^M\Big(\frac12-\frac1m\Big)\log\frac{X_m}{X_{m+1}}+\frac16\log\frac{X_1}{X_2}+O(1),\tag{B4}
```

with an absolute $`O(1)`$. The sum is at least $`\frac16\log X_3`$. For $`X_1=X_2`$ this is at most $`-\frac16\log X_3+O(1)`$. If $`X_1`$ is increased by one period, from $`x`$ to $`x+3`$, then $`\beta_2`$ increases by $`\sum_{j\ge1}\big(\frac1{x+2j-1}-\frac1{x+2j}\big)\in(0,1/x)`$, and $`\beta_2\to\infty`$ as $`X_1\to\infty`$. So for every fixed real number $`\beta`$ and $`\Lambda`$ large there is a choice of $`X_1`$ with

```math
|\beta_2-\beta|\le1/X_2 .\tag{B5}
```

For this choice (B4) gives $`\log(X_1/X_2)\ge\log X_3-C_\beta`$. So $`X_1/X_2`$ is as large as we like when $`\Lambda`$ is large. We use (B5) with

```math
\beta=\frac b2-\tau_2,\qquad\tau_2:=\frac2M+\frac1M\psi\Big(\frac1M\Big),\qquad\tau_1:=b_1-\gamma-\frac1M\psi\Big(\frac1M\Big),\tag{B6}
```

where $`\psi=\Gamma'/\Gamma`$. Note that $`\tau_1+\tau_2=b-\gamma`$. Since $`\frac1M\psi(\frac1M)=-1+\frac1M\psi(1+\frac1M)`$, both $`|\tau_1|`$ and $`|\tau_2|`$ are at most $`3`$ for every $`M\geq 4`$.

**The finite sets.** For $`i=1,2`$ let $`U_i=\{s\in A_i:s\le(n-1)/2\}`$ and $`S_i=U_i\cup(n-1-U_i)`$. These sets are symmetric and divide $`\{0,\dots,n-1\}`$. Let $`\kappa=\frac12(\log n+b)`$, so that $`a=\pi/(2\kappa)=\pi/(\log n+b)`$. For fixed $`\Lambda`$ and $`X_1,\dots,X_M`$ we have, as $`n\to\infty`$,

```math
\sum_{s\in S_i,s\gt 0}\frac1s=\Big(\frac12\log\frac n2+\beta_i\Big)+\frac12\log2+o(1)=\frac12\log n+\beta_i+o(1).
```

The second part comes from the reflected elements, which have density $`\frac12`$ except for a bounded number of them, and $`\int_{1/2}^1\frac{dx}{2x}=\frac12\log2`$. Hence

```math
\kappa-\sum_{s\in S_2,s\gt 0}\frac1s\to\frac b2-\beta_2,\quad\kappa-\sum_{s\in S_1,s\gt 0}\frac1s\to\frac b2-\gamma+\beta_2,
```

and by (B5), (B6) these limits differ from $`\tau_2`$ and $`\tau_1`$ by at most $`1/X_2`$.

For each $`\Lambda`$ fix one choice of $`X_1,\dots,X_M`$ as above and a number $`n_0(\Lambda)`$ such that for $`n\ge n_0(\Lambda)`$ we have $`n\ge10X_1`$ and the two differences are within $`2/X_2`$ of $`\tau_2`$ and $`\tau_1`$. Let $`\Lambda=\Lambda(n)\to\infty`$ so slowly that $`n\ge n_0(\Lambda(n))`$.
From now on the sets $`S_1,S_2`$ belong to $`n`$ and $`\Lambda(n)`$. As $`n\to\infty`$, $`\kappa-\sum_{s\in S_i,s\gt 0}1/s\to\tau_i`$, and $`S_i`$ agrees on $`[0,\Lambda(n)]`$ with

```math
A_2^0=\{1+Mk:k\ge0\},\qquad A_1^0=\{0,1,2,\dots\}\setminus A_2^0 .
```

## B5. Interior signs for the two sets

**Lemma 10.** There is an absolute constant $`K_1`$, and for each $`M`$ there is a constant $`K_2(M)`$, such that for all sufficiently large $`n`$ (depending on $`\epsilon`$ and $`M`$) the following holds for $`i=1,2`$. Let $`m_i`$ be the number of elements of $`S_i`$. If $`K_i\lt k\le m_i/2`$ and $`z`$ is the midpoint between the $`k`$-th and the $`(k+1)`$-st level of $`S_i`$ from the top, then $`f_i(z)`$ has the sign $`(-1)^k`$.

*Proof.* Let $`y`$ be the depth of $`z`$. By symmetry $`y\le(n-1)/2`$. We check the hypotheses of Lemma 9. The interval $`(y/2,3y/2)`$ contains at most one of the points $`X_1,\dots,X_M`$, because consecutive ones have a ratio larger than $`3`$ for large $`\Lambda`$. If it contains one, then $`y\lt 2X_1`$, and since $`n\ge10X_1`$ the interval $`(y/2,3y/2)`$ lies in the upper half of the spectrum, where $`S_i=A_i`$.
Otherwise the density of $`A_i`$ is constant on the part of the interval in the upper half. If the interval reaches beyond the centre, then $`y\gt (n-1)/3\gt 2X_1`$ for large $`n`$ and the density is $`\frac12`$ on both sides of the centre, since $`n-1-3y/2\ge(n-1)/4\gt X_1`$. So the counting hypothesis holds with $`C_0=8`$ and with $`\rho_\pm`$ equal to the larger and smaller density of $`S_i`$ on $`(y/2,3y/2)`$.
The densities of $`A_2`$ are at least $`r=1/M`$ and those of $`A_1`$ are at least $`r=1/3`$, so $`k\ge ry-C_0`$. Put $`\Delta(y)=\rho_+-\rho_-`$. It is $`0`$ if no $`X_m`$ lies in $`(y/2,3y/2)`$. At $`X_m`$ with $`3\le m\le M`$ it is $`\frac1{m-1}-\frac1m=\frac1{m(m-1)}\le\frac16`$. At $`X_2`$ and $`X_1`$ it is $`\frac16`$.

By partial summation, $`\Sigma_i(y):=\sum_{s\in S_i,0\lt s\lt y}\frac1s\ge\int_1^y\rho^{(i)}(x)\frac{dx}x-C`$ with an absolute $`C`$, where $`\rho^{(2)}=\rho`$ and $`\rho^{(1)}=1-\rho`$.

*Block 1.* $`\rho^{(1)}\ge\frac13`$ and $`\Delta\le\frac16`$. So $`\Sigma_1(y)-\Delta(y)\log^+y\ge\frac16\log^+y-C`$ with an absolute $`C`$.

*Block 2.* We claim $`\Sigma_2(y)-\Delta(y)\log^+y\ge\frac{2}{5M}\log^+y-C`$ with an absolute $`C`$. If $`\Delta(y)=0`$, this follows from $`\rho\ge1/M`$. If $`X_m\in(y/2,3y/2)`$ with $`3\le m\le M`$, then the stretch before $`X_m`$ has density $`\frac1m`$ and, by (B3), $`\log X_{m+1}\le\frac1{10}\log X_m`$ (also for $`m=M`$, where $`X_{M+1}=1`$).
So $`\Sigma_2(y)\ge\frac{9}{10m}\log X_m-C\ge\frac9{10m}\log y-C`$, while $`\Delta(y)\le\frac1{2m}`$. The difference of the coefficients is at least $`\frac2{5m}`$. If $`X_2\in(y/2,3y/2)`$, then in the same way $`\Sigma_2(y)\ge\frac12\cdot\frac9{10}\log y-C`$, and $`\Delta=\frac16`$.
If $`X_1\in(y/2,3y/2)`$, the density is at least $`\frac12`$ on $`(X_3,X_1)`$ and $`\log X_3\le\frac1{10}\log X_1`$. So again $`\Sigma_2(y)\ge\frac9{20}\log y-C`$, and $`\Delta=\frac16`$. This proves the claim.

For large $`n`$ the numbers $`\tau`$ of Lemma 9 for $`S_1,S_2`$ have absolute value at most $`4`$. Lemma 9 gives $`G^*\ge c\log^+y-C`$ and $`G\le2\log^+y+C`$. For block 1, $`c=\frac16`$ and $`C`$ is absolute. For block 2, $`c`$ and $`C`$ depend only on $`M`$. So both hypotheses of Lemma 8 hold as soon as $`y`$ is larger than a constant that is absolute for block 1 and depends only on $`M`$ for block 2. Since $`y\ge k-1`$, this proves the lemma. $`\square`$

## B6. Edge signs for block 2

Let $`s_k=1+Mk`$ be the elements of $`A_2^0`$, $`k=0,1,\dots`$ By Lemma 7, up to positive factors $`f_2(e-s_k)`$ tends to $`F_2(s_k)`$, where $`F_2(t)=\int_{-t}^\infty e^{-\tau_2v}W_{A_2^0}(v)dv`$.
The functions $`W_{A_2^0}(v)`$ and $`1/\Gamma(\frac{v+1}M)`$ have the same simple zeros, and the second derivatives of their logarithms are both $`-\sum_k(v+1+Mk)^{-2}`$. So $`1/\Gamma(\frac{v+1}M)=C'e^{\lambda v}W_{A_2^0}(v)`$ with $`C'\gt 0`$. The logarithmic derivative at $`v=0`$ gives $`\lambda=-\frac1M\psi(\frac1M)`$. By (B6),

```math
e^{-\tau_2v}W_{A_2^0}(v)=\frac1{C'}e^{-2v/M}\frac1{\Gamma(\frac{v+1}M)} .
```

With $`x=(v+1)/M`$, $`F_2(s_k)`$ is a positive multiple of $`E_k=\int_{-k}^\infty e^{-2x}g(x)\,dx`$.

**Lemma 11.** $`(-1)^kE_k\gt 0`$ for all $`k\ge0`$.

*Proof.* $`E_0\gt 0`$. $`E_1=e^2\int_0^\infty e^{-2u}(u-1)/\Gamma(u)\,du=e^2I_1(2)\lt 0`$ because $`2\gt b_*`$. Let $`D_k=\int_{-k-1}^{-k}e^{-2x}|g(x)|dx`$. Then $`E_{k+1}=E_k-(-1)^kD_k`$. From $`|g(x-1)|=|x-1||g(x)|`$ we get $`D_{k+1}=e^2\int_{-k-1}^{-k}e^{-2x}|x-1||g(x)|dx\gt D_k`$.
So $`E_{k+2}-E_k=(-1)^k(D_{k+1}-D_k)`$ has the sign $`(-1)^k`$, and the claim follows by induction from $`E_0\gt 0`$ and $`E_1\lt 0`$. $`\square`$

## B7. Edge signs for block 1

By Lemma 7, up to positive factors $`f_1(e-t)`$ tends to $`F_1(t)=\int_{-t}^\infty e^{-\tau_1v}W_{A_1^0}(v)dv`$. From $`1/\Gamma(v)=ve^{\gamma v}\prod_{s\ge1}(1+v/s)e^{-v/s}=e^{\gamma v}W_{A_1^0}(v)W_{A_2^0}(v)`$, from B6 and from (B6) we get, with positive constants,

```math
e^{-\tau_1v}W_{A_1^0}(v)=C''e^{-b_1v}h_M(v),\qquad h_M(v)=\frac{\Gamma(\frac{v+1}M)}{M\,\Gamma(v)}=\frac{\Gamma(1+\frac{v+1}M)}{(v+1)\Gamma(v)} .
```

Indeed the exponent is $`-\tau_1-\gamma+\lambda=-b_1`$. As $`M\to\infty`$, $`h_M(v)\to h(v)=\frac1{(v+1)\Gamma(v)}`$ locally uniformly on $`\mathbb R`$. For $`v\ge0`$ and $`M\ge4`$, $`\Gamma(1+x)\le1`$ on $`[0,1]`$ and the monotonicity of $`\Gamma`$ on $`[2,\infty)`$ give $`0\le h_M(v)\le(1+\Gamma(1+\frac{v+1}4))\,g(v)`$. The right side times $`e^{-b_1v}`$ is integrable, since by Stirling's formula it decays faster than every exponential. So for each fixed $`t`$

```math
\int_{-t}^\infty e^{-b_1v}h_M(v)dv\to G(t):=\int_{-t}^\infty e^{-b_1v}h(v)\,dv\qquad(M\to\infty).\tag{B7}
```

The elements of $`A_1^0`$ that are at most $`M`$ are $`s_0=0`$ and $`s_k=k+1`$ for $`1\le k\le M-1`$.

**Lemma 12.** For every $`\epsilon\in(0,\frac14)`$, with $`b_1=b_2+\epsilon/2`$: $`G(0)\gt 0`$ and $`(-1)^kG(k+1)\gt 0`$ for all $`k\ge1`$.

*Proof.* $`G(0)\gt 0`$ because $`h\gt 0`$ on $`(0,\infty)`$. With $`v=u-2`$ and $`\frac{g(u-2)}{u-1}=\frac{u-2}{\Gamma(u)}`$, $`G(2)=e^{2b_1}I_2(b_1)\lt 0`$ because $`b_1\gt b_2`$. With $`v=u-3`$ and $`\frac{g(u-3)}{u-2}=\frac{(u-1)(u-3)}{\Gamma(u)}`$,
$`G(3)=e^{3b_1}\int_0^\infty e^{-b_1u}\frac{(u-1)(u-3)}{\Gamma(u)}du`$. By (N3) this is positive, since $`b_2\lt b_1\lt b_2+\frac18`$.
For $`k\ge2`$ the function $`h`$ has the sign $`(-1)^k`$ on $`(-k-1,-k)`$, since $`g`$ has the sign $`(-1)^{k+1}`$ and $`v+1\lt 0`$. Put $`D'_k=\int_{-k-1}^{-k}e^{-b_1v}|h(v)|dv`$. Then $`G(k+1)=G(k)+(-1)^kD'_k`$ for $`k\ge2`$. From $`h(v-1)=\frac{(v-1)(v+1)}v h(v)`$ and $`|v|\ge2`$ we get $`|h(v-1)|=(|v|-\frac1{|v|})|h(v)|\ge\frac32|h(v)|`$.
So $`D'_{k+1}\ge\frac32e^{b_1}D'_k\gt D'_k`$, because $`b_1\gt b_2\gt -0.06`$. Hence for $`k\ge1`$ the difference $`G(k+3)-G(k+1)=(-1)^{k+1}D'_{k+1}+(-1)^{k+2}D'_{k+2}`$ has the sign $`(-1)^k`$. The claim follows by induction from $`G(2)\lt 0`$ and $`G(3)\gt 0`$. $`\square`$

## B8. End of the construction

Let $`0\lt \epsilon\lt \frac14`$. Let $`K_1`$ be the absolute constant of Lemma 10. By (B7) and Lemma 12 we can fix $`M\ge4/\epsilon`$ with $`M\gt K_1+1`$ such that $`(-1)^kF_1(s_k)\gt 0`$ for the elements $`s_k`$ of $`A_1^0`$ with $`0\le k\le K_1`$. Let $`K_2=K_2(M)`$. By Lemma 11, $`(-1)^kF_2(s_k)\gt 0`$ for all elements of $`A_2^0`$ with $`k\le K_2`$.

Let $`n`$ be large. For $`i=1,2`$ let $`s_0\lt s_1\lt \dots\lt s_{m-1}`$ be the depths in $`S_i`$, $`m=m_i`$. For $`0\le k\le K_i`$ let $`y_k=s_k`$. For $`K_i\lt k\le m/2`$ let $`y_k=\frac12(s_{k-1}+s_k)`$. By Lemma 7 (applied to finitely many fixed depths) and Lemma 10, $`f_i(e-y_k)`$ has the sign $`(-1)^k`$ for $`0\le k\le m/2`$.
Since $`S_i`$ is symmetric, $`f_i(-z)=(-1)^mf_i(z)`$. For $`m/2\lt k\le m`$ put $`y_k=n-1-y_{m-k}`$. Then $`f_i(e-y_k)`$ has the sign $`(-1)^m(-1)^{m-k}=(-1)^k`$. For $`k\gt K_i`$ and $`k\lt m-K_i`$ the point $`y_k`$ is the midpoint of $`s_{k-1}`$ and $`s_k`$. For $`k\ge m-K_i`$ it is $`s_{k-1}`$. So $`y_0\lt y_1\lt \dots\lt y_m`$, and $`f_i`$ has alternating signs at these $`m+1`$ points. Being of degree $`m`$, it has $`m`$ real zeros.

By B1, $`\alpha_{n,2}\ge a=\pi/(\log n+b)`$ for all large $`n`$. So $`c_n\le b\le b_2+\epsilon`$ for all large $`n`$. As $`\epsilon`$ was arbitrary, $`\limsup c_n\le b_2`$. With Part A the theorem is proved. $`\square`$

---

## C. Remarks and scope

- **Alternating split.** Its constant is $`b_*-\log2`$ by the one-channel expansion of the proposers' note (Section 10). This is used only for the comparison in the consequences, not in the proof of the theorem.
- **No effective size.** The proof gives no explicit $`n`$ from which $`c_n\le b_2+\epsilon`$ holds. The constant $`K_1`$ of Lemma 10 is absolute but very large, and the breakpoints of B4 grow extremely fast. Finite examples are therefore far from the limit. The certified one has $`c_{2001}\le0.44757`$. It shows a gain at one finite size and says nothing about the limit by itself. The value $`b_2`$ rests on Parts A and B only.
- **What is not proved.** No rate of convergence $`c_n\to b_2`$ is claimed, and the exact optimum at finite $`n`$ stays open. The number of channels is two.
- **Closest earlier result.** The proposers' note, Section 13: $`\gamma-1\le\liminf c_n\le\limsup c_n\le b_*-\log2`$. Lemmas 1, 2 and 6, part (d) of A2 and formula (B1) are taken from that note with their proofs rewritten. New are the limit inequality (Lemma 3), the residue limit (Lemma 4), the kernel lemma (Lemma 5), the value $`b_2`$, the unequal split with slowly changing densities and its analysis (Lemmas 7 to 12).
