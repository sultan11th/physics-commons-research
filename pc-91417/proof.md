# The limit of C(r) = cosh(ar) M(r)

## 1. Statement

Put $`L=\pi/3`$, $`I=[L,2L]`$, $`a=\operatorname{arcosh}2=\log(2+\sqrt3)`$. For real $`r\gt 0`$ let

```math
M(r)=\min_\mu\max_{u\in I}\Big|\int_{-r}^{r}e^{iux}\,d\mu(x)\Big|,\qquad C(r)=\cosh(ar)M(r),
```

where $`\mu`$ runs over all probability measures on $`[-r,r]`$. The question is about $`C_n=C(n-1/2)`$.

For $`\eta\in\mathbb R`$ let $`K(\eta)=0`$ if $`\sqrt3\sinh|\eta|\le1`$, and otherwise

```math
K(\eta)=\operatorname{artanh}\Big(\tfrac{\sqrt3}{2}\tanh\sigma\Big),\qquad \cosh\sigma=\sqrt3\,\sinh|\eta|,\ \sigma\ge0 .
```

For $`0\lt \theta\lt \pi/2`$ let

```math
\varphi(\theta)=\frac1\pi\int_{\mathbb R}\frac{\sin2\theta}{\cosh2\eta+\cos2\theta}\,K(\eta)\,d\eta ,\qquad \varphi(0)=\varphi(\pi/2)=0,
```

and let $`\tilde\varphi(E)=\varphi(\pi\{E\}/2)`$ for real $`E`$, where $`\{E\}`$ is the fractional part. So $`\tilde\varphi`$ has period 1.

**Theorem.** $`C(r)-\exp\tilde\varphi(r)\to0`$ as $`r\to\infty`$ through the real numbers. In particular $`C_n`$ converges and

```math
\lim_{n\to\infty}C_n=e^{\varphi(\pi/4)}=\exp\Big(\frac2\pi\int_0^\infty\frac{K(\eta)}{\cosh2\eta}\,d\eta\Big)=1.19291078274722350512582\ldots
```

An equivalent form is $`\varphi(\pi/4)=h(\operatorname{arsinh}\sqrt{3/2})-\frac1\pi\int_{\mathbb R}\frac{h(\operatorname{arsinh}(\sqrt3\cosh\eta))}{\cosh2\eta}d\eta`$ with $`h(s)=2\operatorname{artanh}(\tanh(s/2)/\sqrt3)`$.

Sections 2 to 4 prove $`\liminf(C(r)-e^{\tilde\varphi(r)})\ge0`$. Sections 5 and 6 prove $`\limsup(C(r)-e^{\tilde\varphi(r)})\le0`$. Section 7 gives the numerical enclosure. Section 8 describes the finite certificates.

**Conventions.** Replacing $`\mu`$ by the average of $`\mu`$ and its reflection replaces the transform by its real part, so only symmetric $`\mu`$ are needed. Then $`F(u)=\int\cos(ux)d\mu(x)`$ is entire, even, real on $`\mathbb R`$, with $`F(0)=1`$ and

```math
|F(x+iv)|\le F(iv)\qquad(x,v\in\mathbb R),\tag{1.1}
```

because $`|e^{i(x+iv)y}|=e^{-vy}`$ and $`\mu\ge0`$. The minimum is attained by weak compactness. $`M(r)\gt 0`$, since $`F=0`$ on $`I`$ would give $`F\equiv0`$. $`M`$ is nonincreasing in $`r`$.

## 2. Geometry and the two test functions

**The cut strip.** Let $`S=\{0\lt \operatorname{Re}u\lt \pi\}\setminus I`$. The variable $`X`$ always means $`2\cos u`$. Put $`X=2\cos u`$, $`w=X+\sqrt{X^2-1}`$ with $`|w|\gt 1`$, and $`\chi=\log w`$. The map $`u\mapsto X`$ sends the open strip conformally to $`\mathbb C\setminus((-\infty,-2]\cup[2,\infty))`$, and $`I`$ to $`[-1,1]`$. So $`u\mapsto w`$ sends $`S`$ conformally onto $`\{|w|\gt 1\}`$ without the rays $`w\ge w_1`$ and $`w\le-w_1`$, where $`w_1=2+\sqrt3=e^a`$. The ray $`w\ge w_1`$ is the line $`\operatorname{Re}u=0`$, covered by $`iv`$ and by $`-iv`$. The ray $`w\le-w_1`$ is the line $`\operatorname{Re}u=\pi`$. The two lips of $`I`$ form the circle $`|w|=1`$. We have $`\operatorname{Re}\chi=\log|w|\gt 0`$ in $`S`$ and $`\operatorname{Re}\chi=0`$ on $`I`$. In the upper half plane

```math
w=e^{-iu}\Lambda(e^{2iu}),\qquad \Lambda(s)=1+s+\sqrt{1+s+s^2},\quad \Lambda(0)=2,\tag{2.1}
```

because $`X=e^{-iu}(1+e^{2iu})`$ and $`X^2-1=e^{-2iu}(1+e^{2iu}+e^{4iu})`$. Hence $`\operatorname{Re}\chi(x+iv)=|v|+\log2+O(e^{-2|v|})`$, $`\operatorname{Re}\chi(\pi+iv)=\operatorname{Re}\chi(iv)`$, and $`\partial_x\operatorname{Re}\chi=0`$ on both vertical sides, by the reflections $`u\mapsto-\bar u`$ and $`u\mapsto2\pi-\bar u`$.

**The coordinate $`\psi`$.** Let $`S_l=\{u\in S:\operatorname{Re}u\lt \pi/2\}`$ and $`\Sigma=\{0\lt \operatorname{Re}\psi\lt \pi/2\}`$. Define $`\psi(u)`$ on $`S_l`$ by $`3\cos^2\psi=4\cos^2u-1`$. Both $`\cos^2u`$ on $`S_l`$ and $`\cos^2\psi`$ on $`\Sigma`$ are conformal maps, the first onto $`\mathbb C\setminus((-\infty,\frac14]\cup[1,\infty))`$ and the second onto $`\mathbb C\setminus((-\infty,0]\cup[1,\infty))`$, and $`t\mapsto(4t-1)/3`$ maps the first domain onto the second. So $`\psi:S_l\to\Sigma`$ is conformal. We choose the branch with $`\operatorname{Im}\psi`$ and $`\operatorname{Im}u`$ of the same sign. The line $`\operatorname{Re}u=0`$ goes to $`\operatorname{Re}\psi=0`$, and the slit together with the line $`\operatorname{Re}u=\pi/2`$ goes to $`\operatorname{Re}\psi=\pi/2`$. On $`S_l`$ we have $`\operatorname{Re}w\gt 0`$, $`X=\sqrt{1+3\cos^2\psi}`$ and $`w=e^{\omega}`$ with $`\omega=\operatorname{arsinh}(\sqrt3\cos\psi)`$. As $`|\operatorname{Im}u|\to\infty`$, $`\psi-u`$ tends to a constant exponentially fast. For $`u\in S`$ with $`\operatorname{Re}u\gt \pi/2`$ let $`u^*=\pi-\bar u\in S_l`$. Then $`w(u)=-\overline{w(u^*)}`$.

**The functions on $`\Sigma`$.** Let $`h(s)=\log\frac{\cosh((a+s)/2)}{\cosh((a-s)/2)}`$. By the addition formula this is $`2\operatorname{artanh}(\tanh(a/2)\tanh(s/2))`$ and $`\tanh(a/2)=(w_1-1)/(w_1+1)=1/\sqrt3`$. Let $`H`$ be the bounded harmonic function on $`\Sigma`$ with boundary values $`h(\operatorname{arsinh}(\sqrt3\cosh\eta))`$ at $`i\eta`$ and $`0`$ at $`\pi/2+i\eta`$. Put

```math
A_r(\psi)=\log\Big|\frac{1+w_1w}{w_1+w}\Big|-H(\psi),\qquad A_l(\psi)=\log\Big|\frac{1-w_1w}{w-w_1}\Big|+H(\psi).
```

**Lemma 1.** For $`0\lt \theta\lt \pi/2`$ and $`\eta\in\mathbb R`$:
(a) $`A_r(\theta+i\eta)\ge A_r(\theta)=\varphi(\theta)`$, and $`\varphi`$ is concave on $`[0,\pi/2]`$ and continuous.
(b) $`A_l(\theta+i\eta)\ge\varphi(\pi/2-\theta)`$.
(c) $`\varphi'(0)`$ and $`\varphi'(\pi/2)`$ exist and are finite.

*Proof.* *Boundary values of $`A_r`$.* $`A_r`$ is bounded and harmonic on $`\Sigma`$, because $`|w+w_1|`$ is bounded below for $`\operatorname{Re}w\gt 0`$. We have $`\frac{1+w_1w}{w_1+w}=\frac{\cosh((a+\omega)/2)}{\cosh((a-\omega)/2)}`$. At $`\psi=i\eta`$, $`\omega`$ is real and the logarithm equals $`h(\omega)`$, so $`A_r=0`$. At $`\psi=\pi/2+i\eta`$ we have $`\sqrt3\cos\psi=-i\sqrt3\sinh\eta`$. If $`\sqrt3|\sinh\eta|\le1`$, then $`\omega`$ is imaginary, numerator and denominator have the same modulus, and $`A_r=0`$. Otherwise $`\omega=\sigma\mp i\pi/2`$ with $`\cosh\sigma=\sqrt3|\sinh\eta|`$, and $`|\cosh(\frac{a\pm\sigma}{2}\mp\frac{i\pi}4)|^2=\frac12\cosh(a\pm\sigma)`$, so that

```math
A_r=\tfrac12\log\frac{\cosh(a+\sigma)}{\cosh(a-\sigma)}=\tfrac12\log\frac{2\cosh\sigma+\sqrt3\sinh\sigma}{2\cosh\sigma-\sqrt3\sinh\sigma}=K(\eta).
```

So $`A_r`$ is the Poisson integral of $`K`$ over the side $`\operatorname{Re}\psi=\pi/2`$. The Poisson kernel of $`\Sigma`$ for that side is $`P_\theta(t)=\frac1\pi\frac{\sin2\theta}{\cosh2t+\cos2\theta}`$, with total mass $`2\theta/\pi`$. This gives $`A_r(\theta+i\eta)=\int K(t)P_\theta(t-\eta)dt`$ and $`A_r(\theta)=\varphi(\theta)`$.

*(a).* $`K`$ is even, and nondecreasing in $`|t|`$ because $`\sigma`$ is. $`P_\theta`$ is even and decreasing in $`|t|`$. Write $`K(t)=\int_0^\infty 1_{K(t)\gt \lambda}d\lambda`$. Each set $`\{K\gt \lambda\}`$ is empty or the complement of an interval $`[-b,b]`$, and $`\int_{-b}^{b}P_\theta(t-\eta)dt\le\int_{-b}^bP_\theta(t)dt`$. Since the total mass does not depend on $`\eta`$, the first inequality follows. So $`\eta\mapsto A_r(\theta+i\eta)`$ has a minimum at $`\eta=0`$, hence $`\varphi''(\theta)=\partial_\theta^2A_r(\theta)=-\partial_\eta^2A_r(\theta+i\eta)|_{\eta=0}\le0`$. Continuity at the ends holds because $`K`$ is continuous and $`K(0)=0`$.

*(b).* On $`\operatorname{Re}\psi=\pi/2`$ the same computation with $`\sinh`$ in place of $`\cosh`$ gives the same boundary value $`K(\eta)`$, since $`|\sinh(\frac{a\pm\sigma}2\mp\frac{i\pi}4)|^2=\frac12\cosh(a\pm\sigma)`$. At $`\psi=i\eta`$ put $`s=\operatorname{arsinh}(\sqrt3\cosh\eta)\ge\operatorname{arsinh}\sqrt3=a`$. The boundary value is

```math
J=\log\frac{\sinh((s+a)/2)}{\sinh((s-a)/2)}+\log\frac{\cosh((s+a)/2)}{\cosh((s-a)/2)}=\log\frac{\sinh(s+a)}{\sinh(s-a)}\ge2a,
```

because $`\sinh(s+a)-e^{2a}\sinh(s-a)=\frac12e^{-s}(e^{3a}-e^{-a})\gt 0`$. $`J`$ has only a logarithmic singularity at $`\eta=0`$. The difference of $`A_l`$ and the Poisson integral of its boundary values is harmonic, bounded away from $`0`$, $`O(\log1/|\psi|)`$ at $`0`$, and vanishes on the rest of the boundary, so it is zero. The kernel for the side $`\operatorname{Re}\psi=0`$ is $`P_{\pi/2-\theta}`$. Since $`J\ge2a`$ and $`0\le K\lt \operatorname{artanh}(\sqrt3/2)=a`$,

```math
A_l(\theta+i\eta)\ge2a\int P_{\pi/2-\theta}(t)dt\ge\int K(t)P_{\pi/2-\theta}(t)dt=\varphi(\pi/2-\theta).
```

*(c).* Differentiation under the integral gives $`\varphi'(0)=\frac2\pi\int\frac{K(t)}{\cosh2t+1}dt\lt \infty`$. Since $`K=0`$ near $`0`$, differentiation at $`\theta=\pi/2`$ gives $`\varphi'(\pi/2)=-\frac2\pi\int\frac{K(t)}{\cosh2t-1}dt`$, which is finite. $`\square`$

(Here $`\operatorname{artanh}(\sqrt3/2)=\frac12\log\frac{2+\sqrt3}{2-\sqrt3}=a`$.)

**Transfer to $`S`$.** Define on $`S`$

```math
A(u)=A_l(\psi(u)),\ e(u)=1-\tfrac2\pi\operatorname{Re}\psi(u)\quad(\operatorname{Re}u\lt \pi/2),\qquad A(u)=A_r(\psi(u^*)),\ e(u)=-e(u^*)\quad(\operatorname{Re}u\gt \pi/2).
```

Let $`g(w,z)=\log\left|\frac{1-\bar zw}{w-z}\right|`$ be the Green function of $`\{|w|\gt 1\}`$. Then $`A=g(w(u),w_1)+\hat H`$, where $`\hat H=H(\psi(u))`$ on the left and $`-H(\psi(u^*))`$ on the right. $`H`$ and $`1-\frac2\pi\operatorname{Re}\psi`$ vanish on $`\operatorname{Re}\psi=\pi/2`$, so by the reflection principle $`\hat H`$ and $`e`$ are harmonic across $`\operatorname{Re}u=\pi/2`$. Therefore, with continuous extension to $`\operatorname{Re}u=\pi/2`$:

- $`A`$ and $`e`$ are harmonic in $`S`$ and vanish on both lips of $`I`$. As functions of $`w`$ they extend real analytically across the whole circle $`|w|=1`$, including $`w=\pm i`$. Indeed the annulus $`1\lt |w|\lt e^a`$ does not meet the two rays, so it is the image of a part of $`S`$, and there $`A`$ and $`e`$ are harmonic functions of $`w`$. They tend to $`0`$ at every point of $`|w|=1`$. At $`w=\pm i`$ this holds because $`\psi`$ extends continuously to the closure of $`S_l`$ (as a map between closures in the plane, with the two lips of the slit counted separately), these points go to $`\pi/2\pm i\eta_0`$ with $`\sqrt3\sinh\eta_0=1`$, and $`\operatorname{Re}\psi-\frac\pi2`$, $`A_l`$ and $`A_r`$ are continuous there with value $`0`$, since $`K(\eta_0)=0`$. By the Schwarz reflection principle $`e(1/\bar w)=-e(w)`$ and $`A(1/\bar w)=-A(w)`$ define harmonic extensions to $`e^{-a}\lt |w|\lt e^a`$. The coordinate $`\psi`$ itself is not smooth at $`w=\pm i`$, but it is not used there.
- $`e=1`$ on $`\operatorname{Re}u=0`$, $`e=-1`$ on $`\operatorname{Re}u=\pi`$. $`A=0`$ on $`\operatorname{Re}u=\pi`$. $`A\ge0`$ in $`S`$ and $`A(u)=-2\log|u|+O(1)`$ at $`u=0`$.
- $`\hat H`$ and $`e`$ are odd under $`u\mapsto u^*`$, and $`\partial_xg(w(u),w_1)=0`$ on both vertical sides. With

```math
\kappa(v)=-\partial_xA(\pi+iv),\qquad\varepsilon(v)=-\partial_xe(\pi+iv)
```

we get $`\partial_xA(iv)=-\kappa(v)`$ for $`v\ne0`$, and $`\partial_xe(iv)=-\varepsilon(v)`$.
- $`A`$, $`e`$ and their gradients are bounded for $`|v|\ge1`$. Their $`v`$-derivatives tend to $`0`$ as $`|v|\to\infty`$, since all boundary data in $`\Sigma`$ converge exponentially with their derivatives.

**Lemma 2.** Put $`\lambda_+=\frac\pi2\varphi'(0)`$ and $`\lambda_-=-\frac\pi2\varphi'(\pi/2)`$.
(a) $`\tilde\varphi`$ is continuous, nonnegative and subadditive, also for countable absolutely convergent sums. For $`E\ge0`$, $`\tilde\varphi(E)\le\lambda_+E`$ and $`\tilde\varphi(-E)\le\lambda_-E`$.
(b) $`A(u)\ge\tilde\varphi(e(u))`$ for $`u\in S`$.
(c) $`\kappa\ge\lambda_+\varepsilon\gt 0`$.
(d) Let $`\partial_\nu`$ be the derivative in $`|w|`$ at $`|w|=1`$. Then $`\partial_\nu A\ge\lambda_+\partial_\nu e\ge0`$ where $`\operatorname{Re}w\gt 0`$ and $`\partial_\nu A\ge\lambda_-|\partial_\nu e|`$, $`\partial_\nu e\le0`$, where $`\operatorname{Re}w\lt 0`$. At $`w=\pm i`$, $`\partial_\nu e=0`$ and $`\partial_\nu A\ge0`$.

*Proof.* (a) $`\tilde\varphi`$ is concave on $`[0,1]`$ with value 0 at both ends. For $`x,y\in[0,1)`$ with $`x+y\le1`$, concavity and $`\tilde\varphi(0)=0`$ give $`\tilde\varphi(x)\ge\frac x{x+y}\tilde\varphi(x+y)`$ and the same for $`y`$, so the sum is at least $`\tilde\varphi(x+y)`$. If $`x+y\gt 1`$, apply this to $`E\mapsto\tilde\varphi(-E)`$ and $`1-x,1-y`$. Countable sums follow by continuity. For $`E\in[0,1]`$ the two linear bounds are the tangent inequalities of a concave function. For larger $`E`$ write $`E`$ as a sum of $`k`$ equal parts in $`[0,1]`$ and use subadditivity.
(b) On the right, $`e(u)=\frac2\pi\theta-1\equiv\frac2\pi\theta`$ with $`\theta=\operatorname{Re}\psi(u^*)`$, and Lemma 1(a) applies. On the left, $`e=1-\frac2\pi\theta`$, so $`\tilde\varphi(e)=\varphi(\pi/2-\theta)`$, and Lemma 1(b) applies. On $`\operatorname{Re}u=\pi/2`$, $`e=0`$.
(c) Near $`\operatorname{Re}\psi=0`$ we have $`A_r(\theta+i\eta)\ge\varphi(\theta)`$ with equality to $`0`$ at $`\theta=0`$. So $`\partial_\theta A_r(i\eta)\ge\varphi'(0)=\lambda_+\cdot\frac2\pi`$. Both sides are multiplied by the same conformal factor in the $`u`$ coordinate.
(d) At points of the slit on the right, $`A_r(\theta+i\eta)\ge\varphi(\theta)`$ and both sides vanish at $`\theta=\pi/2`$. So the inward derivative of $`A`$ is at least $`-\varphi'(\pi/2)`$ times the conformal factor, and that of $`|e|`$ is $`\frac2\pi`$ times the factor. On the left use $`A_l(\theta+i\eta)\ge\varphi(\pi/2-\theta)`$ in the same way. At $`w=\pm i`$, $`e`$ vanishes on the imaginary axis. $`\square`$

## 3. Two exact identities

Let $`r\gt 0`$ and let $`\mu`$ be a symmetric measure with finitely many atoms, positive weights and atoms at $`\pm r`$. Let $`M'\gt 0`$ be any constant with $`|F|\le M'`$ on $`I`$, and $`G=F/M'`$. Put

```math
f=r\operatorname{Re}\chi-\log|2G|\quad\text{on }S,\qquad D(v)=\log G(iv)-\log|G(\pi+iv)|=f(\pi+iv)-f(iv)\ge0,
```

where (1.1) is used. Fix $`\delta\in(0,a)`$, let $`S_\delta=\{u\in S:|w|\gt e^\delta\}`$ and assume that $`G`$ has no zero on $`|w|=e^\delta`$. For a function $`p`$ that is $`C^1`$ near this circle let

```math
T^A[p]=\frac1{2\pi}\oint_{|w|=e^\delta}(A\,\partial_np-p\,\partial_nA)\,|dw|,\qquad T^e[p]=\frac1{2\pi}\oint_{|w|=e^\delta}(e\,\partial_np-p\,\partial_ne)\,|dw|,
```

where $`\partial_n=-\partial_{|w|}`$ points towards the slit.

**Lemma 3.** Let $`z`$ run over the zeros of $`F`$ in $`S_\delta`$ with multiplicity. There are finitely many, and

```math
f(0)=\sum_zA(z)+\frac1{2\pi}\int_{\mathbb R}\kappa D\,dv+T^A[f],\tag{3.1}
```

```math
\sum_ze(z)+\frac1{2\pi}\int_{\mathbb R}\varepsilon D\,dv+T^e[f]\equiv r\pmod1.\tag{3.2}
```

*Proof.* Let $`c\gt 0`$ be the smallest gap between atoms and $`m`$ the weight at $`r`$. In the upper half plane $`F(u)=me^{-iru}(1+O(e^{-cv}))`$ uniformly in $`\operatorname{Re}u`$, with derivatives, and similarly in the lower one. So $`F`$ has finitely many zeros in the closed strip, $`f`$ tends to the constant $`r\log2-\log(2m/M')`$ exponentially fast as $`|v|\to\infty`$, its gradient tends to $`0`$, and $`D`$ decays exponentially. $`D`$ has at most logarithmic singularities, at zeros of $`F`$ on $`\operatorname{Re}u=\pi`$. There is no zero on $`\operatorname{Re}u=0`$ since $`F(iv)\gt 0`$.

Apply Green's formula to $`\int(A\Delta f-f\Delta A)`$ and $`\int(e\Delta f-f\Delta e)`$ on $`S_\delta\cap\{|v|\lt V\}`$. Remove small half discs around $`0`$ (for $`A`$) and around the zeros on $`\operatorname{Re}u=\pi`$. Then let the radii go to $`0`$ and $`V\to\infty`$. In $`S_\delta`$ we have $`\Delta f=-2\pi\sum_z\delta_z`$. The horizontal sides contribute $`o(1)`$.

For $`A`$: on $`\operatorname{Re}u=0`$, $`\partial_xf=0`$ because $`f(-\bar u)=f(u)`$, and the outward derivative of $`A`$ is $`\kappa`$. On $`\operatorname{Re}u=\pi`$, $`A=0`$ and the outward derivative is $`-\kappa`$. The two sides give $`\int\kappa(v)(f(\pi+iv)-f(iv))dv=\int\kappa D`$. The half circle of radius $`\varrho`$ at $`0`$ gives $`-f(0)\cdot\frac2\varrho\cdot\pi\varrho+o(1)=-2\pi f(0)+o(1)`$. The half circles at zeros on $`\operatorname{Re}u=\pi`$ give $`o(1)`$ since $`A=O(\varrho)`$ there. So $`-2\pi\sum A(z)=\int\kappa D+2\pi T^A[f]-2\pi f(0)`$, which is (3.1).

For $`e`$: on $`\operatorname{Re}u=0`$, $`e=1`$, $`\partial_xf=0`$, and the outward derivative of $`e`$ is $`\varepsilon`$. On $`\operatorname{Re}u=\pi`$, $`e=-1`$ and the outward derivative of $`e`$ is $`-\varepsilon`$. Let $`\Phi`$ be the limit of the outward flux $`\int\partial_nf`$ through the right side with its indentations. Then $`-2\pi\sum e(z)=-\Phi+\int\varepsilon D+2\pi T^e[f]`$. It remains to show $`\Phi\equiv2\pi r\pmod{2\pi}`$. Apply the argument principle to the entire function $`F`$ on the indented rectangle $`0\lt \operatorname{Re}u\lt \pi`$, $`|v|\lt V`$. The total outward flux of $`\nabla\log|F|`$ is $`2\pi Z`$ with an integer $`Z`$. The left side gives $`0`$, and the horizontal sides give $`\pi r+o(1)`$ each. So the right side gives $`2\pi Z-2\pi r+o(1)`$. The flux of $`\nabla\operatorname{Re}\chi`$ through the right side is $`0`$, and an indentation does not change it because $`\operatorname{Re}\chi`$ is harmonic there. Hence $`\Phi=2\pi r-2\pi Z`$. $`\square`$

## 4. The lower bound

**Proposition 4.** Let $`r_n\to\infty`$ and $`r_n\to\rho`$ modulo 1. If $`C(r_n)\to c\lt \infty`$, then $`\log c\ge\tilde\varphi(\rho)`$.

*Proof.* For every $`n`$ choose a symmetric $`\mu_n`$ with finitely many atoms, atoms at $`\pm r_n`$, and $`M_n'=\max_I|F_n|\le(1+\frac1n)M(r_n)`$. This is possible: approximate an optimal measure weakly by atomic ones, which gives uniform convergence of the transforms on $`I`$, and mix with a small mass at $`\pm r_n`$. Use the notation of section 3 with $`M'=M_n'`$. Then

```math
f_n(0)=\log\big(\tfrac12M_n'e^{ar_n}\big)\to\log c .\tag{4.1}
```

*Step 1, a rough bound.* Let $`U_n=\operatorname{arsinh}|G_n|`$. It is subharmonic, since $`\tau\mapsto\operatorname{arsinh}(e^\tau)`$ is convex and increasing. Also $`\log|2G_n|\le U_n`$. On $`I`$, $`U_n\le\beta:=\operatorname{arsinh}1`$. We claim $`U_n\le r_n\operatorname{Re}\chi+\beta`$ on $`\overline S`$. For $`\epsilon\gt 0`$ put $`V=U_n-(r_n+\epsilon)\operatorname{Re}\chi`$. It tends to $`-\infty`$ as $`|\operatorname{Im}u|\to\infty`$, because $`|G_n(u)|\le e^{r_n|v|}/M_n'`$. Extend $`V`$ evenly to $`|\operatorname{Re}u|\le\pi`$. If the maximum of $`V`$ exceeds $`\beta`$, it is attained off the slits. If it is attained at $`\pm\pi+iv`$, then also at $`iv`$, because $`\operatorname{Re}\chi`$ is the same at both points and $`U_n(\pi+iv)\le U_n(iv)`$ by (1.1). So it is attained at an interior point of the connected set $`\{|\operatorname{Re}u|\lt \pi\}\setminus(I\cup-I)`$, $`V`$ is constant there, and this contradicts the bound on $`I`$. Let $`\epsilon\to0`$.

*Step 2, a sharp bound.* Let $`\Gamma(z)=\log|z+\sqrt{z^2-1}|\ge0`$ be the Green function of $`\mathbb C\setminus[-1,1]`$. It is continuous and subharmonic in $`\mathbb C`$, zero on $`[-1,1]`$, and $`\Gamma(z)\le\operatorname{arsinh}|z|`$. Fix $`\delta_0\in(0,a)`$. The function $`\Gamma(G_n)-r_n\operatorname{Re}\chi`$ is subharmonic in the annulus $`1\lt |w|\lt e^{\delta_0}`$, at most $`\beta`$ by Step 1, and zero on $`|w|=1`$. So it is at most $`\beta\log|w|/\delta_0`$. Since $`|2z|\le e^{\Gamma(z)}+1`$, on $`|w|=e^\delta`$ with $`\delta\lt \delta_0`$ we get

```math
-f_n\le b_n(\delta):=\log\big(e^{\beta\delta/\delta_0}+e^{-r_n\delta}\big).
```

The maximum principle of Step 1, applied to $`-f_n=\log|2G_n|-r_n\operatorname{Re}\chi`$ on $`S_\delta`$, gives

```math
\sup_{S_\delta}(-f_n)\le\max_{|w|=e^\delta}(-f_n)\le b_n(\delta).\tag{4.2}
```

Here (1.1) is used again in the form $`|G_n(\pi+iv)|\le G_n(iv)`$.

*Step 3, a limit function.* Let $`N_0=\{1\lt |w|\lt e^{\delta_0}\}`$ and $`B_n=2G_ne^{-r_n\chi}`$ on the universal cover of $`N_0`$. One turn around the annulus multiplies $`B_n`$ by $`e^{\mp2\pi ir_n}`$. By (4.2) the $`B_n`$ are locally bounded. Pass to a subsequence with $`B_n\to B`$ locally uniformly. $`|B|`$ is single valued on $`N_0`$. By (4.2) with $`\delta\to0`$, $`|B|\le1`$. By (4.2) at the point $`u=0`$, $`\max_{|w|=e^\delta}|B_n|\ge e^{-f_n(0)}\to1/c\gt 0`$, so $`B\not\equiv0`$. Put $`f=-\log|B|\ge0`$, a superharmonic function on $`N_0`$.

*Step 4, passage to the limit.* Choose $`\delta\lt \delta'\lt \delta_0`$ such that $`B`$ has no zero on $`|w|=e^\delta`$ and on $`|w|=R:=e^{\delta'}`$. For large $`n`$, $`G_n`$ has no zero on $`|w|=e^\delta`$, and $`f_n\to f`$ in $`C^1`$ there. By Lemma 3, Lemma 2 and $`D_n\ge0`$,

```math
f_n(0)-T^A[f_n]\ \ge\ \sum_z\tilde\varphi(e(z))+\tilde\varphi\Big(\frac1{2\pi}\int\varepsilon D_n\Big)\ \ge\ \tilde\varphi\big(r_n-T^e[f_n]\big).
```

Let $`n\to\infty`$: $`\log c\ge\tilde\varphi(\rho-T^e[f])+T^A[f]`$. By subadditivity it is enough to show

```math
T^A[f]\ge\tilde\varphi(T^e[f]).\tag{4.3}
```

*Step 5, near the slit.* Work in $`N_R=\{1\lt |w|\lt R\}`$ with Green function $`g_R`$. By the Riesz decomposition $`f=\sum_zg_R(\cdot,z)+p`$, where $`z`$ runs over the zeros of $`B`$ in $`N_R`$ and $`p\ge0`$ is harmonic. The sum is finite at some point $`w_0`$, and $`g_R(w_0,z)\ge c(|z|-1)`$ with $`c\gt 0`$ for $`z`$ near $`|z|=1`$, because the normal derivative of $`g_R(w_0,\cdot)`$ on $`|z|=1`$ is positive (Hopf). So $`\sum_z(|z|-1)\lt \infty`$. Let $`p_2`$ be the harmonic function in $`N_R`$ with boundary values $`f`$ on $`|w|=R`$ and $`0`$ on $`|w|=1`$. Then $`p_1=p-p_2`$ is harmonic, zero on $`|w|=R`$, and nonnegative by the maximum principle, since $`p\geq 0`$ and $`p_2\to0`$ at $`|w|=1`$. So $`p_1=\int P_R(\cdot,\zeta)d\tau(\zeta)`$ with a finite measure $`\tau\ge0`$ on $`|\zeta|=1`$ and $`P_R(w,\zeta)=\frac1{2\pi}\partial_{\nu_\zeta}g_R(w,\zeta)`$.
Now apply Green's formula to $`A`$ and each piece in the annulus $`1\lt |w|\lt e^\delta`$. Both functions vanish on $`|w|=1`$, so $`T^A[p_2]=0`$, and $`T^A[g_R(\cdot,z)]`$ equals $`A(z)`$ if $`|z|\lt e^\delta`$ and $`0`$ if $`|z|\gt e^\delta`$. Let $`z\to\zeta`$ along the normal and divide by $`|z|-1`$: this gives $`T^A[P_R(\cdot,\zeta)]=\frac1{2\pi}\partial_\nu A(\zeta)`$. 
*Convergence.* Let $`\mathcal Q\subset N_R`$ be a compact annulus with $`\{|w|=e^\delta\}`$ in its interior $`\mathcal Q^\circ`$ and without zeros of $`B`$, and let $`1+2h\lt \min_{\mathcal Q}|w|`$. For $`w\in\mathcal Q`$ the function $`z\mapsto g_R(w,z)=g_R(z,w)`$ is harmonic in $`1\lt |z|\lt 1+2h`$ and zero on $`|z|=1`$. By reflection it extends harmonically to a neighbourhood of $`1\le|z|\le1+h`$, with bounds that are uniform in $`w\in\mathcal Q`$. So $`0\le g_R(w,z)\le c_{\mathcal Q}(|z|-1)`$ for $`w\in\mathcal Q`$, $`1\lt |z|\le1+h`$. Only finitely many zeros of $`B`$ have $`1+h\lt |z|\lt R`$, since $`B`$ has no zero on $`|w|=R`$. As $`\sum(|z|-1)\lt \infty`$, the sum $`\sum_zg_R(w,z)`$ converges uniformly on $`\mathcal Q`$. Its terms are harmonic in $`\mathcal Q^\circ`$, and for harmonic functions uniform convergence implies uniform convergence of the gradients on compact subsets. So $`T^A`$ and $`T^e`$ can be applied term by term. In the same way $`p_1`$ and its gradient are integrals over $`\tau`$ of $`P_R(\cdot,\zeta)`$ and its gradient, which are bounded for $`w`$ near the circle and $`|\zeta|=1`$, so Fubini's theorem applies. Therefore

```math
T^A[f]=\sum_{|z|\lt e^\delta}A(z)+\frac1{2\pi}\int\partial_\nu A\,d\tau,\qquad T^e[f]=\sum_{|z|\lt e^\delta}e(z)+\frac1{2\pi}\int\partial_\nu e\,d\tau .
```

Split the last integral into its parts over $`\operatorname{Re}\zeta\gt 0`$ and $`\operatorname{Re}\zeta\lt 0`$, say $`E'-E''`$ with $`E',E''\ge0`$. By Lemma 2(d) and (a), $`\frac1{2\pi}\int\partial_\nu A\,d\tau\ge\lambda_+E'+\lambda_-E''\ge\tilde\varphi(E')+\tilde\varphi(-E'')`$. With Lemma 2(b) and subadditivity this proves (4.3). $`\square`$

## 5. The extremal function and its approximation

In this section $`\rho\in(0,1)`$ is rational and $`d=2+\rho`$. Let $`\delta\gt 0`$ be small (this is not the radius parameter of sections 3 and 4) and put $`D_\delta(v)=\delta/\cosh v`$.

**Lemma 5.** For small $`\delta`$ there is a holomorphic multivalued function $`B`$ on $`S`$, continuous up to the boundary and both lips of $`I`$, such that $`R_0=Be^{d\chi}`$ is single valued and:
(a) $`|B|=1`$ on $`I`$. $`B\gt 0`$ on $`\operatorname{Re}u=0`$, and $`R_0(\bar u)=\overline{R_0(u)}`$.
(b) $`|B(\pi+iv)|=e^{-D_\delta(v)}B(iv)`$.
(c) In $`v\ge1`$, with a constant $`B_\infty\gt 0`$, uniformly in $`0\le\operatorname{Re}u\le\pi`$, $`B(u)=B_\infty(1+\delta e^{iu})+O((1+v)e^{-2v})`$.
(d) $`-\log B(0)\to\varphi(\pi\rho/2)`$ as $`\delta\to0`$.

*Proof.* Put $`E_D=\frac1{2\pi}\int\varepsilon D_\delta\,dv=O(\delta)`$ and $`\theta_\delta=\frac\pi2(\rho-E_D)\in(0,\pi/2)`$. Let $`z_\delta\in(2L,\pi)`$ be the point with $`\psi(z_\delta^*)=\theta_\delta`$. Let $`q`$ be the function on $`S_l`$ which in the coordinate $`\psi`$ is the sum of the Dirichlet Green function of $`\Sigma`$ with pole $`\theta_\delta`$ and the bounded harmonic function with boundary values $`D_\delta(v)`$ at $`u=iv`$ and $`0`$ on $`\operatorname{Re}\psi=\pi/2`$. Put $`b(v)=\partial_xq(iv)`$. It is smooth and even.

*Decay of $`b`$.* The boundary data of $`q`$ are smooth and the pole is an interior point, so $`q`$ is smooth up to $`\operatorname{Re}u=0`$, and $`b`$ is smooth. Let $`v\ge v_0`$ with $`v_0`$ fixed and so large that $`\{0\lt x\lt \pi/2\}`$ is the whole cross section of $`S_l`$ and the pole lies below. There $`q`$ is bounded and harmonic, $`q=D_\delta(v)`$ at $`x=0`$ and $`q=0`$ at $`x=\pi/2`$. We have $`D_\delta(v)=2\delta e^{-v}+\beta_1(v)`$, where $`\beta_1`$ and all its derivatives are $`O(e^{-3v})`$. The function $`2\delta e^{-v}\cos x`$ is harmonic with boundary values $`2\delta e^{-v}`$ and $`0`$. Put

```math
q=2\delta e^{-v}\cos x+\beta_1(v)\big(1-\tfrac{2x}\pi\big)+\mathsf Z,\qquad \Delta\mathsf Z=-\beta_1''(v)\big(1-\tfrac{2x}\pi\big),\qquad \mathsf Z=0\text{ at }x=0,\tfrac\pi2 .
```

Let $`c_k(v)=\frac4\pi\int_0^{\pi/2}\mathsf Z\sin(2kx)\,dx`$, $`k\ge1`$. Then $`c_k''-4k^2c_k=r_k`$ with $`|r_k|\le Ce^{-3v}/k`$, and the $`c_k`$ are bounded uniformly in $`k`$. The bounded solution is

```math
c_k(v)=\gamma_ke^{-2k(v-v_0)}-\frac1{4k}\int_{v_0}^\infty e^{-2k|v-v'|}r_k(v')\,dv',\qquad|\gamma_k|\le C .
```

For $`k\ge2`$ the integral term is $`O(e^{-3v}/k^3)`$, as $`2k\gt 3`$. For $`k=1`$ it is $`O(e^{-2v})`$. Hence $`\sum_kk|c_k(v)|=O(e^{-2v})`$ for $`v\ge v_0+1`$, the sine series of $`\mathsf Z`$ may be differentiated in $`x`$ term by term, and $`\partial_x\mathsf Z(iv)=\sum2kc_k(v)=O(e^{-2v})`$. The derivative $`c_k'`$ solves the same equation with $`r_k'`$, which has the same bound, and with initial values that grow at most linearly in $`k`$. This growth is absorbed by $`e^{-2k(v-v_0)}`$ for $`v\ge v_0+1`$. Repeating this, all $`v`$-derivatives of $`\partial_x\mathsf Z(iv)`$ are $`O(e^{-2v})`$. Since $`\partial_x(2\delta e^{-v}\cos x)=0`$ at $`x=0`$, we get $`b(v)=-\frac2\pi\beta_1(v)+\partial_x\mathsf Z(iv)=O(e^{-2v})`$ with all derivatives. By symmetry $`b(v)=O(e^{-2|v|})`$. The same computation gives $`q=2\delta e^{-v}\cos x+O(e^{-2v})`$ and the corresponding bound for $`\partial_vq`$, uniformly in $`x`$.

*Definition of $`f`$.* Put

```math
f(u)=g(w(u),w(z_\delta))-\frac1\pi\int_0^\infty b(v')\,g(w(u),w(\pi+iv'))\,dv' .
```

The integral converges and is bounded in $`u`$, since $`g(w,w')\le\log(4|w'|^2)+\log^+\frac1{|w-w'|}`$, $`\log|w(\pi+iv')|=O(1+v')`$, and the logarithmic singularity is integrable with bounded density on the ray. $`f`$ is harmonic in $`S`$ apart from the pole $`-\log|u-z_\delta|`$, zero on $`I`$, and symmetric under $`u\mapsto\bar u`$. It is smooth across the ray $`w\ge w_1`$, so $`\partial_xf(iv)=0`$. The ray $`w\le-w_1`$ carries the charge $`-b/\pi`$ per $`dv'`$. By symmetry half of the flux goes to each side, so $`\partial_xf(\pi+iv)=-b(v)`$.

*Proof of (b).* On $`S_l`$ let $`\varpi(u)=f(u^*)-f(u)-q(u)`$. The poles cancel, $`\varpi`$ is bounded and harmonic, $`\varpi=0`$ on the slit and on $`\operatorname{Re}u=\pi/2`$ (where $`u^*=u`$), and $`\partial_x\varpi(iv)=b(v)-0-b(v)=0`$. After even reflection in $`\operatorname{Re}\psi=0`$, $`\varpi`$ is a bounded harmonic function in the strip $`|\operatorname{Re}\psi|\lt \pi/2`$ with zero boundary values, so $`\varpi=0`$. Hence $`f(\pi+iv)-f(iv)=D_\delta(v)`$.

*Proof of (c) for $`|B|`$.* Let $`f^+(u)=f(u^*)+f(u)`$ on $`S_l`$. For large $`v`$ it is bounded and harmonic for $`0\lt x\lt \pi/2`$, with $`\partial_xf^+=b(v)`$ at $`x=0`$ and $`\partial_xf^+=0`$ at $`x=\pi/2`$. Put $`\varsigma(x)=x-x^2/\pi`$, so $`\varsigma'(0)=1`$, $`\varsigma'(\pi/2)=0`$, and $`\mathsf Z^+=f^+-b(v)\varsigma(x)`$. Then $`\mathsf Z^+`$ has zero normal derivative on both sides and $`\Delta \mathsf Z^+=-b''\varsigma+\frac2\pi b`$. Expand $`\mathsf Z^+`$ in $`\cos2kx`$, $`k\ge0`$, with coefficients $`a_k(v)`$. Then $`a_k''-4k^2a_k=r_k`$ with $`r_0=O(e^{-2v})`$ and $`r_k=O(e^{-2v}/k^2)`$ for $`k\ge1`$. $`a_0`$ is bounded, so it is a constant $`2f_\infty`$ plus $`O(e^{-2v})`$. The solution formula above gives $`a_1=O((1+v)e^{-2v})`$ and, for $`k\ge2`$ and $`v\ge v_0+1`$, $`a_k=O(e^{-2k(v-v_0)})+O(e^{-2v}/k^4)`$. So $`f^+=2f_\infty+O((1+v)e^{-2v})`$. The same argument with $`b'`$ in place of $`b`$ gives $`\partial_vf^+=O((1+v)e^{-2v})`$. With $`f=\frac12(f^+-q)`$ on the left and $`\frac12(f^++q)`$ at the mirror point, $`f(x+iv)=f_\infty-\delta e^{-v}\cos x+O((1+v)e^{-2v})`$ for $`0\le x\le\pi`$, and the same holds after $`\partial_v`$.

*Definition of $`B`$.* Let $`B=e^{-(f+i\tilde f)}`$, where $`\tilde f`$ is a harmonic conjugate with $`\tilde f=0`$ on $`\operatorname{Re}u=0`$, which is possible as $`\partial_xf(iv)=0`$. $`B`$ has a simple zero at $`z_\delta`$. Since $`\arg B(x+iv)=-\tilde f=\int_0^x\partial_vf\,dx'`$ and $`\operatorname{Re}\log B=-f`$, (c) follows with $`B_\infty=e^{-f_\infty}`$. (a) is clear except for the multiplier.

*Multiplier.* Let $`\Phi=-\int b`$ be the outward flux of $`\nabla f`$ through $`\operatorname{Re}u=\pi`$. Green's formula for $`e`$ and $`f`$ on $`S`$, as in Lemma 3 but with $`f=e=0`$ on the slit, gives $`-2\pi e(z_\delta)=-\Phi+\int\varepsilon D_\delta`$. Now $`e(z_\delta)=\frac2\pi\theta_\delta-1=\rho-E_D-1`$, so $`\Phi=2\pi(\rho-1)`$. The flux of $`\nabla f`$ out of a loop around $`I`$ that does not enclose $`z_\delta`$ equals $`\Phi+2\pi=2\pi\rho`$, as the pole contributes $`-2\pi`$ to the outer flux. So $`\arg B`$ changes by $`-2\pi\rho`$ along this loop in the positive direction, while $`\arg e^{d\chi}`$ changes by $`2\pi d=2\pi(2+\rho)`$. So $`Be^{d\chi}`$ is single valued.

*Proof of (d).* Green's formula for $`A`$ and $`f`$, as for (3.1), gives $`f(0)=A(z_\delta)+\frac1{2\pi}\int\kappa D_\delta\,dv=\varphi(\theta_\delta)+O(\delta)`$. $`\square`$

Extend $`R_0`$ to $`|\operatorname{Re}u|\le\pi`$ by $`R_0(-u)=R_0(u)`$. This is consistent and holomorphic across $`\operatorname{Re}u=0`$, because $`R_0`$ is real there and $`R_0(\bar u)=\overline{R_0(u)}`$.

**The algebraic curve.** Let $`m\ge4`$ be an even integer with $`\rho m/2\in\mathbb Z`$. Put $`\omega=e^{2\pi i/m}`$ and $`t=e^{2iu/m}`$. Then $`t^m=e^{2iu}=:s`$. A function of $`u`$ with frequencies in $`\frac2m\mathbb Z`$ is a Laurent polynomial in $`t\in\mathbb C^*`$, and $`u`$ is determined modulo $`m\pi`$. Let $`\mathcal M`$ be the compact Riemann surface of

```math
y^2=4\cos^2u-1=t^m+1+t^{-m}.
```

The right side has $`2m`$ simple zeros, at the points $`u=k\pi\pm L`$, and $`y\sim\pm t^{\mp m/2}`$ at $`t=0,\infty`$. So $`\mathcal M`$ has four points over $`\{0,\infty\}`$, called ends. The branch with $`\cosh\chi=2\cos u`$, $`\sinh\chi=y`$, $`\operatorname{Re}\chi\gt 0`$ is single valued off the bands $`k\pi+I`$, and defines sheet 1. Its two ends are $`\infty_\pm`$ ($`v\to\pm\infty`$). The other two ends are $`\mathsf E_\pm`$. A meromorphic function $`R`$ on $`\mathcal M`$ whose poles are ends has the form

```math
R=P+Qy,\qquad P,Q\in\mathbb C[t,t^{-1}].\tag{5.1}
```

Indeed let $`R^\star`$ be $`R`$ on the other sheet. $`P=(R+R^\star)/2`$ is holomorphic on $`\mathbb C^*`$ with poles at $`0,\infty`$ at most. $`(R-R^\star)/2`$ is odd under the sheet change, so it vanishes at the branch points, where $`y`$ is a local parameter. So $`Q=(R-R^\star)/(2y)`$ is also holomorphic on $`\mathbb C^*`$ with at most poles at $`0,\infty`$.

The symbol $`y`$ is used only for this function on $`\mathcal M`$ and, with an index, for the approximants $`y_\eta`$ below.

**The compact set.** Let $`\mathcal K\subset\mathcal M`$ be the closure of the set of points of sheet 1 with $`|\operatorname{Re}u|\le\pi`$ or $`\operatorname{Re}u\in\{2\pi,3\pi,\dots,(m-2)\pi\}`$. It contains both lips of $`\pm I`$ and the ends $`\infty_\pm`$. Its complement is connected: it consists of sheet 2 with the ends $`\mathsf E_\pm`$, and of the open strips $`k\pi\lt \operatorname{Re}u\lt (k+1)\pi`$, $`1\le k\le m-2`$, on sheet 1, each of which is joined to sheet 2 through its band.

**Lines.** On sheet 1 and for $`v\gt 0`$, by (2.1), $`\chi(k\pi+iv)=\chi(iv)-ik\pi`$. For a finite sum $`\sum_\xi c_\xi e^{-i\xi u}`$ with $`\xi\in\frac2m\mathbb Z`$ the values on the lines are $`\sum_\xi c_\xi e^{\xi v}e^{-i\pi\xi k}`$. So we split into classes $`\xi\in\frac2m\mathbb Z/2\mathbb Z`$, and we number them by $`\xi\equiv d-\frac{2j}m`$, $`j\in\mathbb Z/m`$. Then $`e^{-i\pi\xi}=e^{-i\pi d}\omega^j`$.

**Lemma 6.** For every small $`\delta`$ and all large $`m`$ (depending on $`\delta`$) there are continuous functions $`W_j\ge0`$, $`j\in\mathbb Z/m`$, on $`[0,\infty)`$ such that

```math
\sum_jW_j(v)=R_0(iv),\qquad\sum_jW_j(v)e^{-i\pi d}\omega^j=R_0(\pi+iv)\quad(v\ge0),\tag{5.2}
```

$`W_j(0)=W_{j'}(0)`$ when the classes of $`j`$ and $`j'`$ are negatives of each other, and as $`v\to\infty`$, with $`c_0=2^dB_\infty`$,

```math
W_0=c_0e^{dv}+O(E),\quad W_{m/2}=c_0\delta e^{(d-1)v}+O(E),\quad W_j=O(E)\ (j\ne0,m/2),\qquad E=(1+v)e^{(d-2)v}.\tag{5.3}
```

*Proof.* Put $`q(v)=e^{i\pi d}R_0(\pi+iv)/R_0(iv)=B(\pi+iv)/B(iv)=e^{-D_\delta(v)+i\alpha(v)}`$, with $`\alpha\to0`$ at infinity. By Lemma 5(c), $`|\alpha(v)|\le c_1(1+v)e^{-2v}`$ for $`v\ge1`$, where $`c_1`$ depends on $`\delta`$ only. We need weights $`p_j=W_j/R_0(iv)\ge0`$ with $`\sum p_j=1`$ and $`\sum p_j\omega^j=q`$. Let $`V=\log m`$.

*For $`0\le v\le V+1`$:* $`D_\delta(v)\ge\delta e^{-v}\ge\delta/(em)`$, and $`-\log\cos(\pi/m)\le\pi^2/m^2`$ for $`m\ge4`$. So $`|q|\lt \cos(\pi/m)`$ once $`m\gt e\pi^2/\delta`$, and $`q`$ lies in the open regular polygon with vertices $`\omega^j`$. Let $`p^{(1)}(v)`$ be the unique maximiser of the strictly concave function $`-\sum p_j\log p_j`$ under the constraints. It is continuous in $`v`$, because the compact convex constraint set varies continuously for $`q`$ in the open polygon.

*For $`v\ge V`$:* write $`q=x_1+ix_2`$ and $`\gamma=2\pi/m`$. Put $`p_{\pm1}=|x_2|/\sin\gamma`$ for the sign of $`x_2`$, $`0`$ for the other sign, and

```math
p_{m/2}=\tfrac12\big(1-x_1-|x_2|\tan\tfrac\pi m\big),\qquad p_0=\tfrac12\big(1+x_1-|x_2|\cot\tfrac\pi m\big).
```

All other $`p_j`$ are $`0`$. Then $`\sum p_j=1`$ and $`\sum p_j\omega^j=q`$, by $`\frac{1-\cos\gamma}{\sin\gamma}=\tan\frac\pi m`$ and $`\frac{1+\cos\gamma}{\sin\gamma}=\cot\frac\pi m`$. For large $`m`$ these are nonnegative: $`|x_2|\le|\alpha|`$ and $`m|\alpha|\le c_1m(1+\log m)m^{-2}\to0`$, so $`p_0\ge0`$. Also $`1-x_1\ge1-e^{-D_\delta}\ge D_\delta/2\ge\frac\delta2e^{-v}`$, and $`|x_2|\le c_1(1+v)e^{-v}e^{-v}\le\frac\delta2e^{-v}`$. Call this choice $`p^{(2)}`$.

On $`[V,V+1]`$ take a continuous convex combination that passes from $`p^{(1)}`$ to $`p^{(2)}`$. This keeps the constraints. At $`v=0`$, $`R_0(\pi)`$ is real, so the constraints (5.2) are invariant under $`\xi\mapsto-\xi`$ and by uniqueness so is $`p^{(1)}(0)`$. For (5.3), Lemma 5(c) gives $`x_1=1-2\delta e^{-v}+O((1+v)e^{-2v})`$, $`x_2=O((1+v)e^{-2v})`$, $`B(iv)=B_\infty(1+\delta e^{-v})+O((1+v)e^{-2v})`$, and $`e^{d\chi(iv)}=2^de^{dv}(1+O(e^{-2v}))`$. Inserting these gives (5.3) for fixed $`m`$. $`\square`$

Define $`R_0`$ on the lines of $`\mathcal K`$ by $`R_0(k\pi+iv)=\sum_jW_j(v)(e^{-i\pi d}\omega^j)^k`$ for $`v\ge0`$ and $`R_0(k\pi-iv)=R_0(-k\pi+iv)`$. The index $`k`$ is taken modulo $`m`$, which is consistent because $`dm/2`$ is an integer. By (5.2) this agrees with $`R_0`$ on the lines $`k=0,\pm1`$, and it is continuous at $`v=0`$ by the symmetry of $`W_j(0)`$. So $`R_0`$ is continuous on $`\mathcal K\setminus\{\infty_\pm\}`$ and holomorphic in its interior.

**Lemma 7.** Let $`\delta`$ and $`m`$ be as in Lemma 6, $`\epsilon\gt 0`$. There is $`R=P+Qy`$ as in (5.1), with real even $`P,Q`$, such that:
(a) at $`\infty_\pm`$, $`R`$ has poles of order at most $`dm/2`$, so all frequencies of $`R`$ on sheet 1 are at most $`d`$ in the upper half plane,
(b) $`\sup_I|R|\le1+\epsilon`$ on both lips, and $`R(0)\ge B(0)e^{ad}-\epsilon`$,
(c) on sheet 1 and in the upper half plane $`R(u)=\sum_{j=0}^{m-1}t^je^{-idu}g_j(s)`$, where $`g_j`$ is continuous on $`|s|\le1`$, holomorphic in $`|s|\lt 1`$, real on $`[0,1]`$, and $`g_j\gt 0`$ on $`[0,1]`$.

*Proof.* Put $`\tau=\rho+\frac2m`$ and take $`m`$ so large that $`\tau\lt 1`$. Let $`T(u)=\cos(\tau u)+\kappa_0`$ with $`0\lt \kappa_0\lt 1`$. Its zeros are real, namely $`\pm\arccos(-\kappa_0)/\tau+2\pi k/\tau`$. For $`\kappa_0`$ near $`1`$ the smallest modulus of a zero exceeds $`\pi`$, as $`\arccos(-\kappa_0)\to\pi`$. All but countably many $`\kappa_0`$ avoid zeros in $`\pi\mathbb Z`$. So $`T\ne0`$ on $`\mathcal K`$. At all ends $`T`$ has poles of exact order $`\tau m/2=\rho m/2+1`$. Let

```math
P_0(u)=2c_0\big(\cos(du)+\delta\cos((d-1)u)\big),\qquad h_0(u)=\sum_{\mu\in\frac2m\mathbb Z,\ |\mu|\le d}\cos(\mu u),\qquad Y=\frac{R_0-P_0}{T}\ \text{on }\mathcal K .
```

$`Y`$ is continuous on $`\mathcal K\setminus\{\infty_\pm\}`$ and holomorphic in the interior of $`\mathcal K`$. We show $`Y\to0`$ at $`\infty_\pm`$. By symmetry take $`v\to+\infty`$. In the strip, Lemma 5(c), its mirror image and (2.1) give $`R_0=c_0e^{-idu}(1+\delta e^{iu})+O((1+v)e^{(d-2)v})`$. On the lines (5.3) gives the same, as $`t^{m/2}=e^{iu}`$. Also $`P_0=c_0e^{-idu}(1+\delta e^{iu})+O(1)`$, and $`d-2=\rho\ge0`$. So $`R_0-P_0=O((1+v)e^{\rho v})`$, while $`|T|\ge\frac14e^{\tau v}`$ for large $`v`$ and $`\tau-\rho=2/m\gt 0`$. So $`Y=O((1+v)e^{-2v/m})\to0`$, and $`Y`$ is continuous on $`\mathcal K`$ with value $`0`$ at $`\infty_\pm`$.

*Approximation.* $`\mathcal M_+=\mathcal M\setminus\{\mathsf E_+\}`$ is an open Riemann surface, and $`\mathcal M_+\setminus\mathcal K`$ is connected and not relatively compact in $`\mathcal M_+`$. By the Bishop-Mergelyan theorem (Theorem 2.5 in [FFW]), $`Y`$ is a uniform limit on $`\mathcal K`$ of functions holomorphic on $`\mathcal M_+`$. By the Behnke-Stein-Royden form of Runge's theorem on the compact surface $`\mathcal M`$ (Theorem 2.4 in [FFW] and the remark after it), these are uniform limits on $`\mathcal K`$ of meromorphic functions on $`\mathcal M`$ with poles only at one prescribed point of the connected set $`\mathcal M\setminus\mathcal K`$. We prescribe $`\mathsf E_+`$. So for every $`\eta\gt 0`$ there is a meromorphic $`y_\eta`$ on $`\mathcal M`$ with poles at $`\mathsf E_+`$ only and $`|y_\eta-Y|\le\eta`$ on $`\mathcal K`$. The maps $`u\mapsto-u`$ and $`u\mapsto\bar u`$ lift to $`\mathcal M`$, preserve sheet 1 and $`\mathcal K`$, and permute $`\mathsf E_\pm`$. $`Y`$ satisfies $`Y(-u)=Y(u)`$ and $`Y(\bar u)=\overline{Y(u)}`$. So we may average $`y_\eta`$ over these symmetries. The poles are then in $`\{\mathsf E_+,\mathsf E_-\}`$. Put

```math
R=P_0+\epsilon_1h_0+T\,y_\eta .
```

(a) $`y_\eta`$ is holomorphic at $`\infty_\pm`$ and $`T`$ has order $`\rho m/2+1\le dm/2`$ there. The poles of $`R`$ are ends, so (5.1) holds, and $`P,Q`$ are real and even by the symmetries.
(b) On $`\mathcal K`$, $`R=R_0+\epsilon_1h_0+T(y_\eta-Y)`$. On the lips $`|R_0|=|B||e^{d\chi}|=1`$, $`|T|\le2`$, and $`h_0`$ is bounded. At $`0`$, $`R_0(0)=B(0)e^{ad}`$. So small $`\epsilon_1`$ and then small $`\eta`$ suffice.
(c) By (a), $`e^{idu}R`$ is on sheet 1 near $`\infty_+`$ a power series in $`t`$, and it is holomorphic in $`0\lt |t|\lt 1`$ because $`y`$ is holomorphic for $`v\gt 0`$. Sorting the powers of $`t`$ modulo $`m`$ gives $`g_j`$ with $`g_j`$ holomorphic in $`|s|\lt 1`$. Explicitly $`t^je^{-idu}g_j(s)=\frac1m\sum_{k=0}^{m-1}(e^{-i\pi d}\omega^j)^{-k}R(u+k\pi)=:R_j(u)`$. Since $`R`$ on sheet 1 is continuous on $`v\ge0`$, so is $`g_j`$ on $`|s|\le1`$. By the symmetries $`R(k\pi+iv)`$ and $`R(-k\pi+iv)`$ are conjugate, so $`R_j(iv)`$ is real.
Positivity: for $`v\ge0`$ apply the last formula at $`u=iv`$, where only points of $`\mathcal K`$ occur. The part from $`R_0`$ is $`W_j(v)\ge0`$. The part from $`T(y_\eta-Y)`$ is at most $`\eta\max_k|T(k\pi+iv)|\le2\eta e^{\tau v}`$. In the part from $`h_0`$ all terms are positive, and the frequency $`\mu=d-\frac{2j}m`$ belongs to class $`j`$ and satisfies $`\tau\le\mu\le d`$ for $`0\le j\le m-1`$. So this part is at least $`\frac{\epsilon_1}2e^{(d-2j/m)v}\ge\frac{\epsilon_1}2e^{\tau v}`$. With $`\eta\le\epsilon_1/8`$ we get $`R_j(iv)\ge\frac{\epsilon_1}4e^{(d-2j/m)v}`$, that is $`g_j(e^{-2v})\ge\epsilon_1/4`$ for all $`v\ge0`$. By continuity $`g_j(0)\ge\epsilon_1/4`$. $`\square`$

## 6. The upper bound

**Lemma 8.** For $`0\lt s_0\le1`$ and real $`\vartheta`$, $`|\Lambda(s_0e^{i\vartheta})|\le\Lambda(s_0)\exp\big(-\tfrac{s_0}8(1-\cos\vartheta)\big)`$.

*Proof.* Let $`u=x+iv`$ with $`s_0=e^{-2v}`$, $`\vartheta=2x`$. By (2.1), $`\log|\Lambda(s_0e^{i\vartheta})|=\operatorname{Re}\chi(u)-v`$. The point $`X=2\cos u`$ lies on the ellipse with foci $`\pm1`$ and sum of distances $`2\cosh\operatorname{Re}\chi`$. Hence $`\cosh^2\operatorname{Re}\chi=\frac14(|X-1|+|X+1|)^2=\frac12(|X|^2+1+|X^2-1|)`$. Put $`c=\cos2x`$ and $`C=\cosh2v\geq 1`$. Then $`|X|^2=2(C+c)`$ and $`|X^2-1|^2=|1+2\cos2u|^2=4c^2+4cC+4C^2-3`$. This is convex in $`c`$, with values $`(2C+1)^2`$ at $`c=1`$ and $`(2C-1)^2`$ at $`c=-1`$, so it is at most $`(2C+1)^2-4C(1-c)`$. As $`\sqrt{b^2-x}\le b-\frac x{2b}`$ for $`0\le x\le b^2`$,

```math
\cosh^2\operatorname{Re}\chi(u)\le\tfrac12\Big(2C+2c+1+2C+1-\frac{2C(1-c)}{2C+1}\Big)\le2C+2-(1-c)=4\cosh^2v-(1-c),
```

and $`4\cosh^2v=\cosh^2\operatorname{Re}\chi(iv)`$. The derivative of $`\cosh^2`$ is $`\sinh2(\cdot)`$, so by the mean value theorem $`\operatorname{Re}\chi(iv)-\operatorname{Re}\chi(u)\ge(1-c)/\sinh(2\operatorname{Re}\chi(iv))`$. Finally $`\sinh(2\operatorname{Re}\chi(iv))=2\cdot2\cosh v\sqrt{4\cosh^2v-1}\le8\cosh^2v\le8e^{2v}=8/s_0`$. $`\square`$

**Lemma 9.** (a) Let $`g`$ be continuous on $`|s|\le1`$, holomorphic in $`|s|\lt 1`$, with real Taylor coefficients, and positive on $`[0,1]`$. Then there is $`N_0`$ such that for $`N\ge N_0`$ and $`0\le n\le N/2`$ the coefficient of $`s^n`$ in $`g\Lambda^N`$ is positive.
(b) Let $`R=P+Qy`$ with real even $`P,Q`$ have property (c) of Lemma 7 with some $`d\gt 0`$ (with $`dm/2`$ an integer). For integers $`N`$ put

```math
F_N(u)=P(u)T_N(2\cos u)+Q(u)(4\cos^2u-1)U_{N-1}(2\cos u).
```

Then for all large $`N`$, $`F_N/F_N(0)`$ is the transform of a symmetric probability measure on $`[-(N+d),N+d]`$, and

```math
\limsup_{N\to\infty}C(N+d)\le\frac{e^{ad}\sup_I|R|}{R(0)} .
```

*Proof.* (a) *Fixed $`n`$.* The coefficient is $`\Lambda(0)^N`$ times a polynomial in $`N`$ of degree $`n`$ with leading coefficient $`g(0)(\Lambda'(0)/\Lambda(0))^n/n!=g(0)(3/4)^n/n!\gt 0`$. So for each $`n_0`$ all coefficients with $`n\lt n_0`$ are positive for $`N\ge N_1(n_0)`$.
*Large $`n`$.* By (2.1), $`|\Lambda(s)|=|w||s|^{1/2}`$ with $`|w|\ge1`$ for $`0\lt |s|\le1`$, and $`\Lambda(0)=2`$. So $`\Lambda\ne0`$ on the disc. The singularities of $`\Lambda`$ are $`e^{\pm2\pi i/3}`$. So $`\log\Lambda`$ is analytic near the compact set $`\{s_0e^{i\vartheta}:0\le s_0\le1,|\vartheta|\le1\}`$. Let $`\ell(s)=s\Lambda'(s)/\Lambda(s)`$. For $`s_0\in(0,1]`$ put $`\Psi(\vartheta)=\log\Lambda(s_0e^{i\vartheta})-\log\Lambda(s_0)-i\ell(s_0)\vartheta`$. Then $`\Psi(0)=\Psi'(0)=0`$, $`\Psi''(0)=-s_0\ell'(s_0)`$ and $`|\Psi'''|\le c_2s_0`$ for $`|\vartheta|\le1`$, since each derivative in $`\vartheta`$ is $`s`$ times a bounded function. By Lemma 8, $`s_0\ell'(s_0)\ge s_0/8`$. So $`\ell`$ increases strictly from $`\ell(0)=0`$ to $`\ell(1)=\frac{1+\sqrt3/2}{2+\sqrt3}=\frac12`$. For $`1\le n\le N/2`$ choose $`s_0\in(0,1]`$ with $`\ell(s_0)=n/N`$ and put $`\nu=Ns_0`$. As $`\ell(s)/s`$ is continuous and positive on $`[0,1]`$, $`\nu/n`$ lies between positive constants. By Cauchy's formula on $`|s|=s_0`$,

```math
\frac{s_0^n}{\Lambda(s_0)^N}[s^n]g\Lambda^N=\frac1{2\pi}\int_{-\pi}^{\pi}g(s_0e^{i\vartheta})e^{N\Psi(\vartheta)}d\vartheta,
```

where $`e^{N\Psi}`$ stands for $`(\Lambda(s_0e^{i\vartheta})/\Lambda(s_0))^Ne^{-in\vartheta}`$ when $`|\vartheta|\gt 1`$. By Lemma 8 the integrand is at most $`\sup|g|\,e^{-\nu(1-\cos\vartheta)/8}`$ in modulus. The part $`|\vartheta|\gt 1`$ is exponentially small in $`\nu`$. In the part $`|\vartheta|\le1`$ put $`\vartheta=\phi/\sqrt\nu`$. There $`N\Psi=-\frac12\ell'(s_0)\phi^2+O(|\phi|^3/\sqrt\nu)`$, and the integrand is dominated by a fixed Gaussian. By uniform continuity of $`g`$, $`\sqrt\nu`$ times the integral is $`g(s_0)(2\pi\ell'(s_0))^{-1/2}+o(1)`$ as $`\nu\to\infty`$, uniformly in $`s_0\in(0,1]`$. Here $`\ell'`$ is bounded and at least $`1/8`$, and $`g`$ is bounded below on $`[0,1]`$. So there is $`n_0`$ such that the coefficient is positive for $`n_0\le n\le N/2`$. Take $`N_0=N_1(n_0)`$.

(b) On sheet 1, $`T_N(2\cos u)=\cosh N\chi`$ and $`yU_{N-1}(2\cos u)=\sinh N\chi`$. With $`R^\star=P-Qy`$,

```math
F_N=\tfrac12Re^{N\chi}+\tfrac12R^\star e^{-N\chi}.\tag{6.1}
```

$`F_N`$ is a finite real even sum, $`F_N=\sum_{x\ge0}a_x\cos(xu)`$ with $`x\in\frac2m\mathbb Z`$. In the upper half plane expand (6.1) in powers $`e^{-ixu}`$ with decreasing $`x`$. If $`d'`$ is the largest frequency in $`P`$ and $`Qy`$, then the second term has only frequencies $`x\le d'-N\lt 0`$ once $`N\gt d'`$. So the frequencies $`x\ge0`$ come from $`\frac12Re^{N\chi}=\frac12\sum_jt^je^{-i(N+d)u}g_j(s)\Lambda(s)^N`$. For $`x=N+d-\frac{2j}m-2n\ge0`$ with $`0\le j\lt m`$, $`n\ge0`$, the coefficient of $`e^{-ixu}`$ is $`\frac12[s^n]g_j\Lambda^N`$. It equals $`a_x/2`$ for $`x\gt 0`$ and $`a_0`$ for $`x=0`$. No $`x\gt N+d`$ occurs. With $`k=\lceil d\rceil`$ we have $`n\le\frac{N+d}2\le\frac{N+k}2`$. Apply (a) to $`g_j\Lambda^{-k}`$ and $`N+k`$. So all $`a_x`$ are positive for large $`N`$. On $`I`$ the values of $`R,R^\star`$ and of $`e^{N\chi},e^{-N\chi}`$ are conjugate, so $`|F_N|=|\operatorname{Re}(Re^{N\chi})|\le|R|`$. Finally $`F_N(0)=\frac12R(0)e^{aN}+O(1)`$ with $`R(0)=\sum_jg_j(1)\gt 0`$. So $`C(N+d)\le\cosh(a(N+d))\sup_I|R|/F_N(0)`$, which gives the claim. $`\square`$

**Proposition 10.** $`\limsup(C(r)-e^{\tilde\varphi(r)})\le0`$ as $`r\to\infty`$.

*Proof.* For rational $`\rho\in(0,1)`$, Lemma 7 and Lemma 9(b) give $`\limsup_NC(N+\rho)\le e^{ad}(1+\epsilon)/(B(0)e^{ad}-\epsilon)`$. Let $`\epsilon\to0`$ and then $`\delta\to0`$. By Lemma 5(d), $`\limsup_NC(N+\rho)\le e^{\tilde\varphi(\rho)}`$. Now let $`r_n\to\infty`$ with $`r_n\to\rho`$ modulo 1, $`\rho\in(0,1]`$, where $`r_n=N_n+\rho_n`$, $`N_n\in\mathbb Z`$ and $`\rho_n\to\rho`$. For rational $`\rho'\in(0,\rho)`$ and large $`n`$, $`r_n\ge N_n+\rho'`$. As $`M`$ is nonincreasing, $`C(r_n)\le\frac{\cosh(ar_n)}{\cosh(a(N_n+\rho'))}C(N_n+\rho')`$. So $`\limsup C(r_n)\le e^{a(\rho-\rho')}e^{\tilde\varphi(\rho')}`$. Let $`\rho'\to\rho`$ and use the continuity of $`\tilde\varphi`$. Every sequence $`r_n\to\infty`$ has a subsequence of this form. $`\square`$

*Proof of the Theorem.* Suppose $`C(r_n)-e^{\tilde\varphi(r_n)}`$ does not tend to $`0`$ for some $`r_n\to\infty`$. Pass to a subsequence with $`r_n\to\rho`$ modulo 1 and $`C(r_n)\to c`$. By Proposition 10, $`c\le e^{\tilde\varphi(\rho)}\lt \infty`$. By Proposition 4, $`c\ge e^{\tilde\varphi(\rho)}`$. This is a contradiction. For $`r_n=n-\frac12`$ the limit is $`e^{\varphi(\pi/4)}`$, and $`P_{\pi/4}(t)=\frac1{\pi\cosh2t}`$. The second form of $`\varphi(\pi/4)`$ is $`A_r(\pi/4)`$ computed from its definition, where $`\log\frac{1+w_1w}{w_1+w}=h(\omega)`$ with $`\omega=\operatorname{arsinh}(\sqrt3\cos\frac\pi4)`$, and the kernel of the side $`\operatorname{Re}\psi=0`$ at $`\theta=\pi/4`$ is again $`\frac1{\pi\cosh2t}`$. $`\square`$

## 7. The enclosure of the constant

For $`\theta=k\pi/8`$, $`k=1,2,3`$, the program uses

```math
\varphi(\theta)=h(\operatorname{arsinh}(\sqrt3\cos\theta))-\int_{\mathbb R}\mathcal G(x)dx,\qquad\mathcal G(x)=\frac1\pi\frac{\sin2\theta}{\cosh2x-\cos2\theta}\,h(\operatorname{arsinh}(\sqrt3\cosh x)).
```

Let $`\Delta=\pi/16`$. For $`|\operatorname{Im}x|\le\Delta`$, $`\operatorname{Re}\cosh x\gt 0`$, so $`\omega=\operatorname{arsinh}(\sqrt3\cosh x)`$ has $`\operatorname{Re}\omega\gt 0`$ and $`|\operatorname{Im}\omega|\lt \pi/2`$. Hence $`|\tanh(\omega/2)|\lt 1`$ and $`|h(\omega)|\le2\operatorname{artanh}(1/\sqrt3)=a`$. Also $`\cosh2x-\cos2\theta=2\sinh(x+i\theta)\sinh(x-i\theta)`$, and with $`x=x'+iy'`$, $`|\sinh(x\pm i\theta)|^2=\sinh^2x'+\sin^2(y'\pm\theta)\ge x'^2+\sin^2\Delta`$, because $`\Delta\le|y'\pm\theta|\le\pi/2-\Delta`$. So $`\int|\mathcal G(x'+iy')|dx'\le\mathsf M:=\frac{a\sin2\theta}{2\sin\Delta}`$ for $`|y'|\le\Delta`$. The trapezoidal rule with step $`\mathsf h`$ has error at most $`2\mathsf M/(e^{2\pi\Delta/\mathsf h}-1)`$. This is the standard bound. It follows by shifting the contours in the Poisson summation formula, $`|\hat{\mathcal G}(2\pi k/\mathsf h)|\le\mathsf Me^{-2\pi|k|\Delta/\mathsf h}`$. The program takes $`\mathsf h=1/50`$ and the nodes $`|x|\le35`$. For $`x\ge35`$, $`\cosh2x-\cos2\theta\ge\frac14e^{2x}`$, so the omitted terms sum to at most $`2\int_{35}^\infty\frac{4a}\pi e^{-2x}dx=\frac{4a}\pi e^{-70}`$. All sums are done in interval arithmetic with 50 digits. The result is

```math
1.19291078274722350512582\lt e^{\varphi(\pi/4)}\lt 1.19291078274722350512583 ,
```

```math
1.11296712147655\lt e^{\varphi(\pi/8)}\lt 1.11296712147656,\qquad1.16705044949488\lt e^{\varphi(3\pi/8)}\lt 1.16705044949489 .
```

## 8. Certificates in the checker

**One explicit family.** `certificates.json` contains rational $`P,Q`$ with $`d=9/2`$, $`m=16`$. The program computes the polynomials $`\mathsf A_j,\mathsf B_j`$ in $`g_j(s)=\mathsf A_j(s)+\sqrt{1+s+s^2}\,\mathsf B_j(s)`$ exactly. The substitution $`s=\frac{2x-1}{1-x^2}`$ gives $`\sqrt{1+s+s^2}=\frac{1-x+x^2}{1-x^2}`$ and maps $`[\frac12,\sqrt3-1]`$ onto $`[0,1]`$. Positivity on $`[0,1]`$ becomes positivity of a rational polynomial on an interval, which is shown by exact Bernstein coefficients with bisection. On $`I`$, $`|R|^2=P^2-Q^2(1+2\cos2u)`$ is a cosine sum, bounded as described below. Lemma 9(b) then gives $`\limsup C_n\le1.21`$. This does not use Lemmas 5 to 7. The statement is asymptotic. The threshold $`N_0`$ of Lemma 9 is not explicit, and for this family it is larger than 3000. For moderate $`N`$ some coefficients of $`F_N`$ are negative, so $`F_N`$ is then not the transform of a measure and gives no bound on $`C(N+4.5)`$. In 60 and 120 digit arithmetic (`src/big_n.py`, output in `runs/big_n.txt`) there are 29, 52, 84, 120 and 131 negative coefficients at $`N=12,60,250,1000,3000`$, and none at $`N=10000,20000,30000`$. These counts are observations and are not used in the proof. For a second, smaller family ($`d=5/2`$, $`m=8`$) the program expands $`F_{60}`$ exactly. All 501 weights are positive, and this measure gives $`C(62.5)\le1.2456`$.

**Finite radii.** For ten radii the file has atoms $`x_i`$ with weights $`p_i\gt 0`$, and band points $`t_j`$ with signed weights $`y_j`$. For every admissible $`\mu`$, $`\sum_jy_jF_\mu(t_j)\ge\min_{0\le x\le r}\sum_jy_j\cos(t_jx)`$, so

```math
\frac{\min_{[0,r]}\sum y_j\cos(t_jx)}{\sum|y_j|}\le M(r)\le\frac{\max_I|\sum p_i\cos(x_iu)|}{\sum p_i}.
```

**Range bounds.** A cosine sum $`\sum c_i\cos(\xi_ix)`$ is bounded on a cell of half width $`\varrho`$ by its Taylor polynomial at the centre. The part of degree at most 2 is maximised exactly. The terms of degree 3 to 9 are bounded by absolute values, and the remainder by $`\sum|c_i|(\max|\xi_i|\varrho)^{10}/10!`$. Cells that are not decided are bisected. The arithmetic has 50 digits. A padding of $`10^{-38}`$ times $`10\,n_c(1+\sum|c_i|)(1+\max|\xi_i|)^{10}`$, with $`n_c`$ the number of terms, is added. It exceeds the accumulated rounding errors, which are below $`10^{-48}`$ times the same product.

## 9. What is used and what is new

Quoted theorems: the Bishop-Mergelyan theorem and the Behnke-Stein-Royden form of Runge's theorem on Riemann surfaces, both as stated in [FFW] = Fornæss, Forstnerič, Wold, arXiv:1802.03924, Theorems 2.4 and 2.5. Everything else is standard potential theory (Green's formula, Riesz decomposition, maximum principle). The scheme with a multivalued limit function follows the general idea of Szegő-Widom asymptotics (arXiv:2008.09669, arXiv:1607.07305, arXiv:2112.06450). Those results are about polynomials of integer degree without positivity. In our problem the positivity constraint enters through (1.1) on the lines $`\operatorname{Re}u=0`$ and $`\operatorname{Re}u=\pi`$, and it determines the constant.
