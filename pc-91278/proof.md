# Exact return in every elliptic Bean film

## 0. Statement

Let $`a\gt 1`$ and $`\Omega=\{x^2/a^2+y^2\lt 1\}`$. Let $`V`$ be the space of $`H^{1/2}(\mathbb R^2)`$ functions that vanish almost everywhere off $`\Omega`$, with the inner product $`\langle u,v\rangle=\frac1{4\pi}\iint (u(X)-u(Y))(v(X)-v(Y))|X-Y|^{-3}dXdY`$. This is the energy of $`A=(-\Delta)^{1/2}`$. Write $`|v|^2=\langle v,v\rangle`$. By the fractional Poincaré inequality this is a Hilbert norm on $`V`$, and $`v\mapsto\int v`$ is bounded on $`V`$. Let $`K`$ be the set of globally 1-Lipschitz members of $`V`$ and $`d(X)=\mathrm{dist}(X,\mathbb R^2\setminus\Omega)`$. Every $`v\in K`$ has $`-d\le v\le d`$, and $`d\in K`$.

Let $`h_{\rm a}(t)`$ be the applied field (called $`h`$ in the question). The evolution is $`\langle\dot u,v-u\rangle\ge\dot h_{\rm a}\int(v-u)`$ for all $`v\in K`$ and almost every $`t`$, with $`u(0)=0`$, $`u(t)\in K`$ and $`u`$ absolutely continuous. Two solutions satisfy $`\frac{d}{dt}|u_1-u_2|^2\le0`$, so the solution is unique.

**Notation.** The letter $`h`$ alone is always the support function of the ellipse (Section 1). The applied field is $`h_{\rm a}`$. The letter $`d`$ is always the distance function. $`\eta`$ is always the rotation radius $`\sqrt{y^2+z^2}`$, and the scaled coordinate in Section 5 is $`\zeta`$. The two constants of the correction factor are $`\gamma=1/5`$ and $`\theta=3/10`$. Section 6 does not use the coordinates of Sections 1 to 5. There $`s`$, $`b`$, $`c`$ and $`\sigma`$ are loads, and $`q`$ is the size of the field reversal as in the question.

**Theorem 1.** For every $`a\gt 1`$ the function $`F=(-\Delta)^{1/2}d`$ on $`\Omega\setminus\{y=0\}`$ satisfies $`\partial_xF\le0`$ for $`x\gt 0`$ and $`\partial_yF\le0`$ for $`y\gt 0`$. So $`F`$ does not increase in $`|x|`$ or in $`|y|`$. (Only this non-strict form is claimed and used.)

**Theorem 2.** For every $`a\gt 1`$, $`H\gt 0`$ and $`0\lt q\le H`$, the evolution with field values $`0,H,H-q,H`$ at times $`0,1,2,3`$, linear in between, satisfies $`u(3)=u(1)`$. So the whole sheet current returns.

What is computed. Theorem 1 uses four finite computations: polynomial identities (Claims 1 and 2 of `verify.py`), the nonnegativity of explicit polynomials on a square (Claim 2), an interval arithmetic bound on a compact parameter set (Claim 3), and a few numbers (Claim 4). Everything else is proved below. Claims 5 and 6 are independent floating point tests and are not used in the proof.

What was known. The reduction of Theorem 2 to an order property of the gaps $`d-U_s`$, and of that property to Theorem 1, is in substance in the note of Zhang and Cui (see `sources.md`). They state that they have not established this order on ellipses. Section 6 gives a self-contained proof of the reduction in the form needed here. Theorem 1 is the new part.

## 1. Notation and coordinates

$`C=a^2-1`$, $`B=1/C`$. For an angle $`\psi`$ let $`n=(\cos\psi,\sin\psi)`$, $`\tau=(-\sin\psi,\cos\psi)`$, and let $`h(\psi)=\sqrt{a^2\cos^2\psi+\sin^2\psi}`$ be the support function. Then

```math
hh'=-C\sin\psi\cos\psi,\qquad h+h''=a^2/h^3=:\varrho.
```

$`\varrho`$ is the radius of curvature. The boundary point with outer normal $`n`$ is $`(a\cos t,\sin t)`$ with $`a\cos\psi`$, $`\sin\psi`$ related by $`\cos t=a\cos\psi/h`$ and $`\sin t=\sin\psi/h`$. Put

```math
k=a^2/h^2-1=C\sin^2t=C\sin^2\psi/h^2,\qquad \sigma=C\sin^2\psi/h^3=k/h .
```

Consider the half plane $`\{(x,\eta):\eta\gt 0\}`$ and the points at signed distance $`s`$ (positive inside) along the normal,

```math
x=(a^2/h-s)\cos\psi=:R\cos\psi,\qquad \eta=(1/h-s)\sin\psi=:r\sin\psi .\tag{1.1}
```

So $`r=1/h-s`$, $`R=r+C/h`$, and $`\varrho-s=r+\sigma=:1/\mu`$.

**Lemma 1.** The map $`(\psi,r)\mapsto(x,\eta)`$ is a smooth diffeomorphism from $`(0,\pi)\times(0,\infty)`$ onto $`\{\eta\gt 0\}`$. For $`|y|=\eta`$ and $`(x,y)\in\Omega`$ the value $`s`$ equals $`d(x,y)`$.

Proof. Put $`m=sh/a^2`$. By (1.1), $`x=a\cos t\,(1-m)`$ and $`\eta=\sin t\,(1-a^2m)`$. The condition $`r\gt 0`$ is $`m\lt 1/a^2`$. So $`m`$ is a root in $`(-\infty,1/a^2)`$ of

```math
\Big(\frac{x}{a(1-m)}\Big)^2+\Big(\frac{\eta}{1-a^2m}\Big)^2=1 .\tag{1.2}
```

For $`\eta\gt 0`$ the left side is continuous and strictly increasing on this interval. It tends to $`0`$ at $`-\infty`$ and to $`+\infty`$ at $`1/a^2`$. So there is exactly one root, and it determines $`t\in(0,\pi)`$ and $`r\gt 0`$. This gives bijectivity. The Jacobian determinant in $`(s,\psi)`$ has absolute value $`\varrho-s=r+\sigma\gt 0`$, since $`\partial_s(x,\eta)=-n`$ and $`\partial_\psi(x,\eta)=(\varrho-s)\tau`$. So the inverse is smooth.
For $`(x,y)\in\Omega`$ with $`\eta=|y|\gt 0`$ let $`f`$ be a nearest boundary point. By symmetry $`f`$ can be taken with coordinates of the same signs as $`x`$ and $`y`$ (reflecting a coordinate of $`f`$ to the sign of the point does not increase the distance). Then $`(x,|y|)`$ equals $`f-d\,n`$ at $`f=(a\cos t,\sin t)`$ with $`\sin t\ge0`$, and $`m=dh/a^2`$ satisfies $`|y|=\sin t(1-a^2m)`$. Since $`|y|\gt 0`$ this forces $`\sin t\gt 0`$ and $`m\lt 1/a^2`$. So $`m`$ is the root of (1.2) and $`d=s`$. ∎

Consequences. In $`\Omega\setminus\{y=0\}`$ the function $`d`$ is smooth, $`\nabla d=-n`$ (with the sign of $`y`$ in the second component), and

```math
p:=-\partial_xd=\cos\psi=x/R,\qquad \tilde p:=-\partial_yd=\mathrm{sgn}(y)\sin\psi .
```

$`p`$ is odd in $`x`$ and even in $`y`$. $`\tilde p`$ is even in $`x`$ and odd in $`y`$. Both are set to $`0`$ off $`\Omega`$. For $`x\gt 0`$ we have $`\psi\in(0,\pi/2)`$.

In the coordinates (1.1), $`\nabla s=-n`$ and $`\nabla\psi=\mu\tau`$, so

```math
\partial_x=-\cos\psi\,\partial_s-\sin\psi\,\mu\,\partial_\psi,\qquad \partial_\eta=-\sin\psi\,\partial_s+\cos\psi\,\mu\,\partial_\psi .
```

With $`(1/h)'=C\sin\psi\cos\psi/h^3`$ and $`\varrho'=3a^2C\sin\psi\cos\psi/h^5`$ this gives

```math
r_\eta=\sin\psi+\frac{C\sin\psi\cos^2\psi\,\mu}{h^3},\qquad (1/\mu)_\eta=\sin\psi+\frac{3a^2C\sin\psi\cos^2\psi\,\mu}{h^5},\tag{1.3}
```

```math
r_x=\cos\psi\,(1-\sigma\mu)=\cos\psi\,\mu r,\qquad (1/\mu)_x=\cos\psi\,(1-3(k+1)\sigma\mu).\tag{1.4}
```

**Three dimensions.** Points of $`\mathbb R^3`$ are $`(x,y,z)`$, and $`\eta=\sqrt{y^2+z^2}`$, $`y=\eta\cos\omega`$, $`z=\eta\sin\omega`$. Read $`s,\psi,r,\mu`$ as functions of $`(x,\eta)`$. The surfaces $`s=`$ const are surfaces of revolution with unit normal $`N=(\cos\psi,\sin\psi\cos\omega,\sin\psi\sin\omega)=-\nabla s`$ and principal curvatures $`\mu`$ and $`1/r`$. So $`\Delta s=-(\mu+1/r)`$ and, since $`\Delta`$ commutes with derivatives,

```math
\Delta N_i=\partial_i(\mu+1/r).\tag{1.5}
```

**Extensions.** For bounded $`g`$ with compact support in $`\mathbb R^2`$ let $`E[g](X,z)=\int\frac{z}{2\pi(|X-Y|^2+z^2)^{3/2}}g(Y)dY`$ be its harmonic extension to $`z\gt 0`$. Let $`P=E[p]`$, $`\tilde P=E[\tilde p]`$.

**Lemma 2.** On $`\Omega\setminus\{y=0\}`$ the function $`F=Ad`$ is smooth, $`\partial_xF(X)=-\lim_{z\to0}(p(X)-P(X,z))/z`$ and $`\partial_yF(X)=-\lim_{z\to0}(\tilde p(X)-\tilde P(X,z))/z`$. Also $`F\in L^2(\mathbb R^2)`$.

Proof. $`d`$ is Lipschitz with compact support, so $`d\in H^1`$ and $`Ad\in L^2`$. Let $`D=E[d]`$. Then $`Ad=-\partial_zD(\cdot,0)`$. Near a point $`X\in\Omega\setminus\{y=0\}`$ the boundary values $`d`$ are smooth, so $`D`$ is smooth up to $`z=0`$ there. The functions $`\partial_xD=E[\partial_xd]=-P`$ and $`\partial_yD=-\tilde P`$ are smooth up to the boundary there as well, and $`\partial_xF=-\partial_z\partial_xD=\partial_zP`$ at $`z=0`$. This is the claimed limit. The same holds for $`y`$. ∎

**Lemma 3 (comparison).** Let $`G\subset\{z\gt 0\}`$ be open, let $`\Gamma=\partial\Omega\cup([-a,a]\times\{0\})`$ in the plane $`z=0`$, and let $`v`$ be superharmonic and bounded below in $`G`$. Suppose $`\liminf v\ge0`$ at every boundary point of $`G`$ outside $`\Gamma`$, and at infinity if $`G`$ is unbounded. Then $`v\ge0`$ in $`G`$.

Proof. $`\Phi(X)=\int_\Gamma d\ell(Y)/|X-Y|`$ is positive and harmonic off $`\Gamma`$, and it tends to $`+\infty`$ at each point of $`\Gamma`$, because $`\Gamma`$ is a finite union of rectifiable arcs with the lower bound $`\ell(\Gamma\cap B_\varepsilon(Y))\ge\varepsilon`$ for small $`\varepsilon`$. For $`\epsilon\gt 0`$ the superharmonic function $`v+\epsilon\Phi`$ has $`\liminf\ge0`$ at every boundary point and at infinity. So it is $`\ge0`$. Let $`\epsilon\to0`$. ∎

## 2. The $`y`$ direction

Let $`S_y=\sin\psi\cos\omega=N_2`$ on $`G=\{y\gt 0,z\gt 0\}`$. By (1.5), $`\Delta S_y=\partial_y(\mu+1/r)`$. By (1.3) both $`r_\eta\gt 0`$ and $`(1/\mu)_\eta\gt 0`$. Since $`\partial_y\eta=\cos\omega\gt 0`$ on $`G`$, both $`1/r`$ and $`\mu`$ decrease in $`y`$, so $`\Delta S_y\lt 0`$. These identities are Claim 1.

Apply Lemma 3 to $`v=S_y-\tilde P`$, which is bounded. On $`z=0`$, $`y\gt 0`$, inside $`\Omega`$, both functions have the limit $`\tilde p`$. On $`z=0`$, $`y\gt 0`$, outside $`\overline\Omega`$, $`\tilde P\to0`$ and $`S_y\ge0`$. On $`y=0`$, $`z\gt 0`$ both vanish, because $`\tilde p`$ is odd in $`y`$. At infinity $`\tilde P\to0`$ and $`S_y\ge0`$. At points $`(x,0,0)`$ with $`|x|\gt a`$, $`\tilde P\to0`$ and $`S_y\ge0`$. So $`\tilde P\le S_y`$ on $`G`$.

Fix $`(x,y)\in\Omega`$ with $`y\gt 0`$. $`S_y`$ is smooth near $`(x,y,0)`$ and even in $`z`$, so $`S_y(x,y,z)=\tilde p+O(z^2)`$. Hence $`(\tilde p-\tilde P)/z\ge(\tilde p-S_y)/z\to0`$, and Lemma 2 gives $`\partial_yF\le0`$. This holds for every $`a\gt 1`$.

## 3. The $`x`$ direction for $`a^2\le1.94`$

Let $`S=\cos\psi=N_1`$ on $`\{x\gt 0,z\gt 0\}`$. By (1.5) and (1.4),

```math
-\Delta S=\frac{r_x}{r^2}+\mu^2(1/\mu)_x=\frac{\cos\psi\,\mu^3}{r}\big[(r+\sigma)^2+r(r+\sigma)-3(k+1)\sigma r\big]=\frac{\cos\psi\,\mu^3}{r}\big[2r^2-3k\sigma r+\sigma^2\big].
```

The bracket is nonnegative for all $`r`$ if $`9k^2\le8`$. Since $`k\le C\le0.94`$ and $`9\cdot0.94^2=7.9524\lt 8`$, $`S`$ is superharmonic (Claim 2 checks the identity and this inequality).

Lemma 3 applies to $`S-P`$ on $`\{x\gt 0,z\gt 0\}`$. On $`z=0`$ the limits are $`p`$ and $`p`$ inside $`\Omega`$, and $`S\ge0`$, $`P\to0`$ outside. On $`x=0`$ we have $`P=0`$ (odd) and $`S\ge0`$. At infinity $`P\to0`$. So $`P\le S`$, and as in Section 2, $`\partial_xF\le0`$ for $`x\gt 0`$, $`y\ne0`$.

## 4. The $`x`$ direction for $`a^2\ge1.94`$: comparison in the half spheroid

Let $`\rho=rh=1-sh`$ and $`w=\sin^2\omega`$, $`\gamma=1/5`$, $`\theta=3/10`$, and

```math
f=1-z^2h^2\Big[\gamma-\theta\,\frac{1-\rho}{1+k}\Big],\qquad G=\{x^2/a^2+y^2+z^2\lt 1,\ x\gt 0,\ z\gt 0\}.
```

In $`G`$ we have $`0\lt \rho\lt 1`$. As $`z^2h^2=\rho^2\sin^2\psi\sin^2\omega`$, $`0\lt 1-\gamma\le f\le1+\theta`$.

**Lemma 4.** $`Sf`$ is superharmonic in $`G`$, for every $`a\gt 1`$.

Proof. A direct computation in the orthogonal coordinates $`(s,\psi,\omega)`$ with scale factors $`1`$, $`\varrho-s`$, $`\eta`$ gives

```math
\frac{-\Delta(Sf)}{S\,h^2}=\frac{P_0+wP_1}{\rho(1+k)^2(k+\rho)^3}\tag{4.1}
```

with $`\gamma=1/5`$, $`\theta=3/10`$ and

P0 = (k+1)(2γk^4ρ + 6γk^3ρ^2 + 2γk^3ρ + 6γk^2ρ^3 + 6γk^2ρ^2 + 2γkρ^4 + 6γkρ^3 + 2γρ^4 + 2θk^3ρ^2 - 2θk^3ρ + 6θk^2ρ^3 - 6θk^2ρ^2 + 6θkρ^4 - 6θkρ^3 + 2θρ^5 - 2θρ^4 - 3k^3ρ + k^3 - 3k^2ρ + k^2 + 2kρ^2 + 2ρ^2)

P1 = -kρ^2 (B·[6γk^4ρ - 10γk^4 - 19γk^3ρ - 5γk^3 - 18γk^2ρ^2 - 17γk^2ρ + 5γk^2 - 12γkρ^2 + 8γkρ + 6γρ^2 + 30θk^3ρ^2 - 55θk^3ρ + 20θk^3 + 15θk^2ρ^3 - 73θk^2ρ^2 + 47θk^2ρ - 5θk^2 - 45θkρ^3 + 36θkρ^2 - 8θkρ - 6θρ^2] - 15γk^3ρ + 15γk^3 - 6γk^2ρ^2 + 9γk^2ρ + 15γk^2 + 12γkρ^2 + 24γkρ + 18γρ^2 - 5θk^3 - 48θk^2ρ^2 + 62θk^2ρ - 30θk^2 - 30θkρ^3 + 61θkρ^2 - 48θkρ + 30θρ^3 - 36θρ^2)

`verify.py` checks (4.1) as an identity on $`\sin^2\psi+\cos^2\psi=1`$, $`h^2=a^2\cos^2\psi+\sin^2\psi`$, for symbolic $`a,\gamma,\theta`$. The numerator is affine in $`w\in[0,1]`$, and $`P_1`$ is affine in $`B`$. Since $`k=C\sin^2t\le C=1/B`$, we have $`0\le B\le1/k`$. So it is enough that the numerator is nonnegative for $`w=0`$, for $`(w,B)=(1,0)`$ and for $`(w,B)=(1,1/k)`$, for all $`k\gt 0`$ and $`0\lt \rho\le1`$. The set of $`(k,\rho)`$ is covered by three charts over the unit square: $`(k,\rho)=(X,XY)`$, $`(k,\rho)=(XY,X)`$ and $`(k,\rho)=(1/X,Y)`$. In each chart the polynomial is divided by a positive power of $`X`$ (or multiplied by one). After at most one halving in each variable, all Bernstein coefficients on every box are nonnegative rational numbers. Bernstein coefficients bound a polynomial from below on the box, so the numerator is nonnegative. This is Claim 2, in exact rational arithmetic. ∎

**Proposition 5.** Let $`a^2\ge1.94`$. At every point $`(a\cos t,\sin t\cos\omega,\sin t\sin\omega)`$ with $`0\lt t\lt \pi/2`$ and $`0\lt \omega\lt \pi`$,

```math
P\le\cos\psi\,\big(1-\tfrac15\sin^2\psi\sin^2\omega\big).\tag{4.2}
```

The proof is Section 5. The right side is $`Sf`$ on the curved surface, because $`\rho=1`$ there.

Conclusion of the $`x`$ direction. Apply Lemma 3 to $`Sf-P`$ in $`G`$. On $`z=0`$ both functions have the limit $`p`$. On $`x=0`$ both vanish. On the curved surface use (4.2). The other boundary points lie in $`\Gamma`$. So $`P\le Sf`$ in $`G`$. Let $`(x,y)\in\Omega`$, $`x\gt 0`$, $`y\ne0`$. $`Sf`$ is smooth near $`(x,y,0)`$ and even in $`z`$, with value $`p`$ at $`z=0`$. So $`(p-P)/z\ge(p-Sf)/z\to0`$ and $`\partial_xF\le0`$. Together with Sections 2 and 3 this proves Theorem 1. ∎

## 5. Proof of Proposition 5

$`P`$ is even in $`y`$, so let $`0\lt \omega\le\pi/2`$. Let $`x_0=a\cos t`$, $`D=\sin t`$, $`\mathcal N=(x_0,D\cos\omega,D\sin\omega)`$, and let $`p_N=\cos\psi=x_0/R_N`$ with $`R_N=a^2/h`$. Then $`R_N^2=x_0^2+a^4D^2`$.

### 5.1 Two upper bounds for $`p`$

For $`(x,y)\in\Omega`$, $`x\gt 0`$, $`y\ne0`$, with foot parameter $`t'`$:

(i) $`R\sin\psi'=|y|+(C/h)\sin\psi'=|y|+C\sin t'`$, and $`\sin t'\ge|y|`$ by (1.2) with $`0\lt m\lt 1/a^2`$. So $`R^2=x^2+(|y|+C\sin t')^2\ge x^2+a^4y^2`$.

(ii) $`R=r+C/h`$ and $`r\ge r\sin\psi'=|y|`$. From $`x\ge(C/h)\cos\psi'=C\cos t'/a`$ we get $`\cos t'\le ax/C`$. As $`1/h^2=(\cos^2t'+a^2\sin^2t')/a^2=1-(C/a^2)\cos^2t'`$, $`(C/h)^2\ge C^2-Cx^2`$. So $`R\ge|y|+\sqrt{(C^2-Cx^2)_+}`$.

So $`p=x/R`$ is at most $`x`$ divided by the larger of the two lower bounds for $`R`$.

### 5.2 Scaling

Put $`\beta=1+B`$, $`\nu=Bx_0/D`$, $`x=x_0+D\xi`$, $`y=D\zeta`$. Since $`Ba^2=\beta`$, multiplication of lengths by $`B/D`$ gives

- $`R_N\to\hat R_N=\sqrt{\nu^2+\beta^2}`$, so $`\cot\psi=\nu/\beta`$,
- $`x\to u=\nu+B\xi`$,
- bound (i) $`\to\sqrt{u^2+\beta^2\zeta^2}`$,
- bound (ii) $`\to\sqrt{(1-\nu^2/\beta-2\nu\xi-B\xi^2)_+}+B|\zeta|`$, where $`1/D^2=1+\nu^2/(B\beta)`$ was used,
- $`\Omega\to\{\zeta^2\lt 1-(2\nu\xi+B\xi^2)/\beta\}`$.

So on $`\{x\gt 0\}\cap\Omega`$

```math
\frac p{p_N}\le\bar q:=\frac u\nu\cdot\frac{\hat R_N}{\max\{\sqrt{(1-\nu^2/\beta-2\nu\xi-B\xi^2)_+}+B|\zeta|,\ \sqrt{u^2+\beta^2\zeta^2}\}} .\tag{5.1}
```

The parameters are $`0\lt B\le1/0.94\lt 1.0639`$, $`0\lt \nu\lt \infty`$, $`0\lt \omega\le\pi/2`$. The point $`\mathcal N`$ becomes $`(0,\cos\omega,\sin\omega)`$.

### 5.3 Harmonic measure of the tangent half plane

The spheroid $`x^2/a^2+y^2+z^2\lt 1`$ lies on one side of its tangent plane at $`\mathcal N`$. This plane cuts $`z=0`$ in the line $`\cos\psi\,x+\sin\psi\cos\omega\,y=h`$, and $`\Omega`$ lies in the half plane below it. The projection of $`\mathcal N`$ is at distance $`\sin\psi\,D\sin^2\omega/\sqrt{1-\sin^2\psi\sin^2\omega}`$ inside this line, and $`\mathcal N`$ has height $`D\sin\omega`$. So the harmonic measure of the half plane is

```math
\tfrac12+\tfrac1\pi\arcsin(\sin\psi\sin\omega)\le\tfrac12+\omega/\pi .\tag{5.2}
```

**Five dimensional form.** If $`g(x,y)`$ is odd in $`x`$, then $`E[g]/x`$ as a function of $`(\mathbf X,y,z)\in\mathbb R^3\times\mathbb R\times(0,\infty)`$, $`x=|\mathbf X|`$, is harmonic, because $`\Delta_5(v/x)=(\Delta_3v)/x`$ for functions of $`(|\mathbf X|,y,z)`$. It is the Poisson extension of $`g/x`$, with kernel $`\frac{3}{4\pi^2}z\,(|\mathbf X-\mathbf X'|^2+(y-y')^2+z^2)^{-5/2}`$. The body $`|\mathbf X|^2/a^2+y^2+z^2\lt 1`$ is convex, and the harmonic measure of a half space depends only on the same angle. So (5.2) also bounds the five dimensional harmonic measure of $`\Omega_5=\{|\mathbf X|^2/a^2+y^2\lt 1\}`$ from $`\mathcal N`$.

### 5.4 The zone $`\cos\psi\ge0.79`$ (Claim 4)

As $`p\le1`$ and $`p\le0`$ for $`x\le0`$, (5.2) gives $`P(\mathcal N)\le\frac12+\frac1\pi\arcsin(\sin\psi\sin\omega)`$. The left side minus the right side of (4.2) is then largest at $`\omega=\pi/2`$, where the claim reads $`\frac12+\psi/\pi\le\cos\psi(1-\frac15\sin^2\psi)`$. The left side increases and the right side decreases in $`\psi`$. At $`\cos\psi=0.79`$ the left side is below $`0.7101`$ and the right side is above $`0.7306`$. So (4.2) holds for $`\cos\psi\ge0.79`$. The remaining zone $`\cot\psi\lt 0.79/\sqrt{1-0.79^2}\lt 1.2886`$ is $`\nu\lt 1.2886\,\beta`$.

In all other zones we prove the stronger bound $`P(\mathcal N)/p_N\le1-\frac15\sin^2\omega`$.

### 5.5 The corner $`B\le\varepsilon`$, $`\nu\le\varepsilon`$, $`\varepsilon=0.0051`$ (Claim 4)

Use the five dimensional form. With $`\mathbf X/D=(\nu/B)e_1+\xi`$, $`\xi\in\mathbb R^3`$, and $`\tau=2\nu\xi_1+B|\xi|^2`$ we have $`u^2=\nu^2+B\tau`$, and by (5.1)

```math
\frac{P(\mathcal N)}{p_N}\le\int_{\Omega_5}\kappa\,q_5,\qquad q_5=\frac{\hat R_N}{\max\{\sqrt{(1-\nu^2/\beta-\tau)_+}+B|\zeta|,\sqrt{u^2+\beta^2\zeta^2}\}},\quad \Omega_5:\ \zeta^2\lt 1-\tau/\beta,
```

where $`\kappa=\frac3{4\pi^2}z(|\xi|^2+(\zeta-\cos\omega)^2+z^2)^{-5/2}`$, $`z=\sin\omega`$. Also $`\hat R_N\le\sqrt{(1+\varepsilon)^2+\varepsilon^2}`$.

*Near part, $`|\xi|\le5`$.* $`\tau\le10\varepsilon+25\varepsilon`$, so $`q_5\le\hat R_N/\sqrt{1-35\varepsilon-\varepsilon^2}`$. In $`\Omega_5`$, $`\zeta^2\le1+10\nu\le m^2:=1+10\varepsilon`$. The harmonic measure of $`\{|\zeta|\le m\}`$ is $`\frac1\pi(\arctan\frac{m-\cos\omega}{z}+\arctan\frac{m+\cos\omega}{z})=1-\frac1\pi\arctan\frac{2m\sin\omega}{m^2-1}`$. For $`\omega\ge0.16`$ this is at most its value at $`\omega=0.16`$. For $`\omega\le0.16`$ use (5.2). The near part is at most $`0.6110`$.

*Far part A, $`|\xi|\gt 5`$, $`\tau\le\frac12`$.* Here $`q_5\le\hat R_N/\sqrt{1/2-\varepsilon^2}`$. As $`\tau\ge-2\nu|\xi|`$, $`|\zeta|\le\sqrt{1+2\nu|\xi|}\le1+\nu|\xi|`$. As $`\kappa\le\frac3{4\pi^2}|\xi|^{-5}`$, the mass is at most $`\int_5^\infty4\pi T^2\frac{3}{4\pi^2}T^{-5}\,2(1+\nu T)dT=\frac6\pi(\frac1{50}+\frac\nu5)`$. The product is at most $`0.0571`$.

*Far part B, $`\tau\gt \frac12`$.* Then $`|\zeta|\le1`$ and $`u^2\ge u_0^2:=\nu^2+B/2`$. Either $`2\nu|\xi|\gt \frac14`$ or $`B|\xi|^2\gt \frac14`$, so $`|\xi|^{-2}\lt M:=\max\{64\nu^2,4B\}`$. (This also gives $`|\xi|\gt 5`$.) Further $`q_5\le\hat R_N/\sqrt{u^2+\zeta^2}`$ and

```math
\int_{-1}^1\frac{d\zeta}{\sqrt{u^2+\zeta^2}}=2\,\mathrm{arsinh}(1/u)\le2\,\mathrm{arsinh}(1/u_0)\le2(1+\ln(1/u_0)).
```

The last step uses $`1+\sqrt{1+u_0^2}\le\mathrm e`$, true for $`u_0\le1`$. So this part is at most $`\hat R_N\int_{M^{-1/2}}^\infty4\pi T^2\frac3{4\pi^2}T^{-5}dT\cdot2(1+\ln\frac1{u_0})=\hat R_N\frac3\pi M(1+\frac12\ln\frac1{\nu^2+B/2})`$. If $`M=4B`$ this is at most $`\hat R_N\frac3\pi4B(1+\frac12\ln\frac2B)`$. If $`M=64\nu^2`$ it is at most $`\hat R_N\frac3\pi64\nu^2(1+\ln\frac1\nu)`$. Both increase in their variable on $`(0,\varepsilon]`$. The part is at most $`0.0781`$.

The sum is below $`0.747\lt 0.8\le1-\frac15\sin^2\omega`$. The numbers are evaluated in interval arithmetic.

### 5.6 The compact zone (Claim 3)

Let $`\varepsilon_0=0.005`$ (in the program the nearest double precision number, which is below $`\varepsilon=0.0051`$). What is left is covered by $`0\lt B\le1.0639`$, $`\nu\le1.2886\,\beta`$, $`\max(B,\nu)\ge\varepsilon_0`$. This set overlaps the corner zone of Section 5.5, so rounding of $`\varepsilon_0`$ leaves no gap. It is the union of region I: $`\nu\ge B`$, $`\nu\ge\varepsilon_0`$, and region II: $`\nu\le B`$, $`B\ge\varepsilon_0`$. The program covers both by boxes. On each box it bounds $`P(\mathcal N)/p_N`$ from above by a finite sum and compares it with $`1-\frac15\sin^2\omega`$. The grids for $`\xi,\zeta,\omega`$ are fixed. All operations are rounded outward.

**Harnack step.** Let $`v\gt 0`$ be harmonic in $`\{z\gt 0\}\subset\mathbb R^n`$. If $`|\mathcal N-\mathcal N'|\le\varrho_0z'`$, where $`z'`$ is the height of $`\mathcal N'`$ and $`\varrho_0\lt 1`$, then $`v(\mathcal N)\le\frac{1+\varrho_0}{(1-\varrho_0)^{n-1}}v(\mathcal N')`$. This is the ball Poisson kernel. It is used with $`\varrho_0=0.03`$ for masses of cells, which are positive harmonic functions of the pole.

**Region I.** $`p\le0`$ for $`x\le0`$, so only $`x\gt 0`$ counts, and $`P/p_N\le\int\kappa_3\bar q`$ with $`\kappa_3=\frac{z}{2\pi}(\xi^2+(\zeta-\cos\omega)^2+z^2)^{-3/2}`$. The mass of a rectangle is exact, through the antiderivative $`\frac1{2\pi}\arctan\frac{\xi e}{z\sqrt{\xi^2+e^2+z^2}}`$, $`e=\zeta-\cos\omega`$. The cells cover $`|\xi|\le X_M`$, $`|\zeta|\le Y_M`$, with $`X_M\gt 500`$ and $`Y_M^2\gt 1+2\cdot1.289\cdot500`$.
On each cell $`\bar q`$ is bounded by interval evaluation of (5.1), and by $`\hat R_N/\nu`$. For $`\xi\lt 0`$, $`u\ge0`$ one has $`2\nu\xi+B\xi^2=\xi(\nu+u)\le\nu\xi`$, which sharpens the evaluation, and $`B/\nu\le1`$. A cell gets $`0`$ if it lies outside $`\Omega`$ or in $`x\le0`$.
*Tail.* If $`\xi\gt 500`$, then $`\Omega`$ requires $`2\nu\xi\le\beta`$, which fails because $`2\nu\xi\gt 4.9\gt \beta`$. If $`\xi\lt -500`$ then $`u\le\nu`$ and $`1-\nu^2/\beta-2\nu\xi-B\xi^2\ge1-\nu^2/\beta-\nu\xi\ge1`$, because $`\nu/\beta\lt 1.289\lt 500`$. So $`\bar q\le\hat R_N`$. The mass of $`|\xi|\gt 500`$ is at most $`\frac2{500\pi}\lt \frac1{499}`$. If $`|\xi|\le500`$ then $`\zeta^2\le1+2\nu\cdot500/\beta\lt Y_M^2`$ in $`\Omega`$. So the tail is at most $`\hat R_N/499`$.
*Bounds for the sum.* For $`\omega\ge0.05`$ the masses are computed at grid angles $`\omega_g`$ whose cells satisfy $`|\omega-\omega_g|\le0.03\sin\omega_g`$, and multiplied by the Harnack factor ($`n=3`$). A second bound splits off the cells near $`(0,\pm1)`$. On them $`\bar q\le\max\bar q`$, and the mass of $`\Omega`$ is at most $`\frac12+\omega/\pi`$ by (5.2). The smaller bound is used. For $`0\lt \omega\le0.05`$ only the second form is used, and the mass of a far cell is at most $`\frac{\sin0.05}{2\pi}\cdot\mathrm{area}\cdot\mathrm{dist}^{-3}`$, with the distance measured to $`\{0\}\times[\cos0.05,1]`$ and to its mirror image.
Result: the bound is below $`1-\frac15\sin^2\omega`$ on all boxes.

**Region II.** Write $`\nu=c_0B`$, $`0\lt c_0\le1`$, and $`X=x/D=c_0+\xi\ge0`$. As $`p`$ is odd, $`P/p_N\le\int_{X\gt 0}K\,q_5`$, where

```math
K=\frac X{c_0}[w(X-c_0)-w(X+c_0)],\quad w(\xi)=\frac z{2\pi}(\xi^2+e^2+z^2)^{-3/2},
```

```math
q_5=\frac{\hat R_N}{\max\{\sqrt{(1+c_0^2B/\beta-BX^2)_+}+B|\zeta|,\ \sqrt{B^2X^2+\beta^2\zeta^2}\}},\qquad \Omega:\ \zeta^2\lt 1+(c_0^2-X^2)B/\beta .
```

This is (5.1) with $`u=BX`$. In $`\Omega`$ we have $`X^2\le1+1/B+c_0^2\le2+1/\varepsilon_0`$ and $`\zeta^2\le1+B/\beta`$, so the grid covers all of $`\Omega`$. The mass of a cell under $`K`$ is exact, from the antiderivative

```math
\frac1{2\pi}\Big[\arctan\frac{e\,m}{z\rho_m}+\arctan\frac{e\,l}{z\rho_l}-\frac z{c_0}\Big(\mathrm{arsinh}\frac e{\sqrt{m^2+z^2}}-\mathrm{arsinh}\frac e{\sqrt{l^2+z^2}}\Big)\Big],
```

where $`m=X-c_0`$, $`l=X+c_0`$, $`\rho_m=\sqrt{m^2+e^2+z^2}`$ and $`\rho_l=\sqrt{l^2+e^2+z^2}`$. By Section 5.3 the mass of a cell is a positive harmonic function of $`(\mathbf X_0,y,z)`$ with $`|\mathbf X_0|=c_0`$. So the Harnack step holds with $`n=5`$, jointly in $`(c_0,\omega)`$, on a grid with $`|c_0-c_g|`$ and $`|\omega-\omega_g|`$ each at most $`0.03\sin\omega_g/\sqrt2`$. The near part uses the five dimensional form of (5.2). For $`0\lt \omega\le0.04`$ the far kernel satisfies

```math
K\le\frac{z}{2\pi}\min\Big\{\frac{6X^2}{\delta^5},\frac X{c_0\delta^3}\Big\},\qquad\delta=\mathrm{dist}((X,\zeta),(c_0,\cos\omega)).
```

The second bound drops $`w(X+c_0)`$. For the first, $`w(X-c_0)-w(X+c_0)`$ is $`\frac z{2\pi}`$ times the integral of $`\frac32(T+e^2+z^2)^{-5/2}`$ over $`T\in[(X-c_0)^2,(X+c_0)^2]`$, an interval of length $`4Xc_0`$ on which the integrand is at most $`\frac32\delta^{-5}`$.
Result: the bound is below $`1-\frac15\sin^2\omega`$ on all boxes.

*Rounding.* Sums, products, quotients and roots are IEEE operations and are moved outward by one unit in the last place. $`\arctan`$, $`\mathrm{arsinh}`$, $`\sin`$, $`\cos`$ come from the numerical library. They are assumed to have a relative error below $`10^{-13}`$ (for $`\cos`$ an absolute error below $`10^{-13}`$), about 450 times the double precision unit $`2^{-52}`$. The program tests this against 50 digit arithmetic on random and extreme arguments. It also tests, without any tolerance, that the interval operations and the enclosures of the cell masses contain the 50 digit values of the same closed formulas. The formulas are compared with numerical quadrature separately. A sum of $`n`$ products gets the factor $`1+4(n+2)2^{-53}`$. The program splits boxes until the quotient of bound and target is below $`0.995`$. The claim needs only a quotient below $`1`$ and passes at $`0.999`$. So the margin is far larger than these allowances.

This completes Proposition 5. ∎

## 6. From Theorem 1 to return

A function on $`\Omega`$ is called **ordered** if it is even in $`x`$ and in $`y`$ and (after a change on a null set) nonincreasing in $`|x|`$ and in $`|y|`$. By Theorem 1, $`F=Ad`$ is ordered. So is $`d`$, which is concave and symmetric.

**Lemma 6.** Let $`g\in L^2(\Omega)`$ be ordered, and let $`\chi\ge0`$ be ordered on $`\Omega`$, or $`\chi=+\infty`$. The minimiser $`\varphi`$ of $`J(v)=\frac12|v|^2-\int gv`$ over $`\{v\in V:0\le v\le\chi\}`$ is ordered.

Proof. The minimiser is unique by strict convexity, hence even in $`x`$ and $`y`$. Fix $`\lambda\gt 0`$, let $`T(x,y)=(2\lambda-x,y)`$ and $`\mathcal H=\{x\lt \lambda\}`$. Let $`\varphi^*=\max(\varphi,\varphi\circ T)`$ on $`\mathcal H`$ and $`\min(\varphi,\varphi\circ T)`$ off $`\mathcal H`$. For $`X\in\mathcal H`$ we have $`|x|\le|2\lambda-x|`$. So $`X\notin\Omega`$ implies $`TX\notin\Omega`$, and $`\chi(TX)\le\chi(X)`$ with $`\chi=0`$ off $`\Omega`$. Hence $`\varphi^*`$ vanishes off $`\Omega`$ and $`0\le\varphi^*\le\chi`$.
Energy: for $`X,Y\in\mathcal H`$ the four pairs contribute $`k_1[(\alpha-\beta)^2+(\alpha'-\beta')^2]+k_2[(\alpha-\beta')^2+(\alpha'-\beta)^2]`$, where $`\alpha=\varphi(X)`$, $`\alpha'=\varphi(TX)`$, $`\beta=\varphi(Y)`$, $`\beta'=\varphi(TY)`$, $`k_1=|X-Y|^{-3}\ge k_2=|X-TY|^{-3}`$. The sum of the two brackets does not change under the rearrangement. The first bracket contains $`-2(\alpha\beta+\alpha'\beta')`$ and is smallest when both pairs are sorted in the same order. So $`|\varphi^*|\le|\varphi|`$.
Linear term: for $`X\in\mathcal H\cap\Omega`$ with $`TX\in\Omega`$, $`g(X)\ge g(TX)`$, so sorting does not decrease $`g(X)\varphi(X)+g(TX)\varphi(TX)`$. If $`TX\notin\Omega`$ nothing changes. So $`J(\varphi^*)\le J(\varphi)`$, and $`\varphi^*=\varphi`$ by uniqueness. Thus $`\varphi(x,y)\ge\varphi(2\lambda-x,y)`$ for almost every $`(x,y)`$ with $`x\lt \lambda`$, for each $`\lambda\gt 0`$. With evenness this is monotonicity in $`|x|`$. The argument in $`y`$ is the same. ∎

**The static states.** For $`s\ge0`$ let $`U_s`$ minimise $`\frac12|v|^2-s\int v`$ over $`\{v\in V:v\le d\}`$. Let $`n_s=s-AU_s\in V^*`$, that is $`\langle\!\langle n_s,v\rangle\!\rangle=s\int v-\langle U_s,v\rangle`$. The variational inequality is $`\langle\!\langle n_s,v-U_s\rangle\!\rangle\le0`$ for $`v\le d`$. Taking $`v=U_s-\phi`$ with $`\phi\ge0`$, and $`v=d`$, $`v=2U_s-d`$, gives

```math
n_s\ge0,\qquad\langle\!\langle n_s,d-U_s\rangle\!\rangle=0 .\tag{6.1}
```

$`U_0=0`$. The states increase with $`s`$: for $`s\lt s'`$ let $`\phi=(U_s-U_{s'})^+`$, and test $`U_s`$ with $`U_s-\phi`$ and $`U_{s'}`$ with $`U_{s'}+\phi\le d`$. Adding gives $`\langle U_{s'}-U_s,\phi\rangle\ge(s'-s)\int\phi\ge0`$. But $`\langle U_s-U_{s'},\phi\rangle\ge|\phi|^2`$. So $`\phi=0`$. Testing each with the other gives $`|U_s-U_{s'}|^2\le|s-s'|\int|U_s-U_{s'}|`$, so $`s\mapsto U_s`$ is Lipschitz into $`V`$, and it is differentiable for almost every $`s`$.

**Lemma 7.** Let $`0\le c\le b`$ and $`w=U_b-U_c`$.
(a) $`U_b`$, $`d-U_b`$ and $`w`$ are ordered.
(b) $`n_b-n_c\ge0`$ and $`\langle\!\langle n_b-n_c,d-U_b\rangle\!\rangle=0`$.
(c) For $`b\le H`$, $`U_H-2w\in K`$. In particular $`U_H\in K`$.

Proof. Put $`\varphi_c=d-U_c\ge0`$. Substituting $`v=d-\phi`$ shows that $`\varphi_c`$ minimises $`\frac12|\phi|^2-\int(F-c)\phi`$ over $`\phi\ge0`$. $`F-c`$ is in $`L^2(\Omega)`$ and ordered. By Lemma 6 $`\varphi_c`$ is ordered. $`U_b\ge0`$ minimises $`\frac12|v|^2-b\int v`$ over $`0\le v\le d`$, so it is ordered by Lemma 6 with $`\chi=d`$.
Substitute $`U_c+v`$ in the problem for $`U_b`$. $`w`$ minimises $`\frac12|v|^2-(b-c)\int v-\langle\!\langle n_c,v\rangle\!\rangle`$ over $`v\le\varphi_c`$, and $`0\le w\le\varphi_c`$. For $`0\le v\le\varphi_c`$ relation (6.1) gives $`0\le\langle\!\langle n_c,v\rangle\!\rangle\le\langle\!\langle n_c,\varphi_c\rangle\!\rangle=0`$. So $`w`$ minimises $`J_0(v)=\frac12|v|^2-(b-c)\int v`$ over $`0\le v\le\varphi_c`$. By Lemma 6 with $`\chi=\varphi_c`$, $`w`$ is ordered. The minimiser $`W`$ of $`J_0`$ over the larger set $`v\le\varphi_c`$ is nonnegative, because $`J_0(W^+)\le J_0(W)`$ and $`W^+\le\varphi_c`$. So $`W=w`$. The functional $`(b-c)-Aw`$ equals $`n_b-n_c`$, and the argument for (6.1) with $`\varphi_c`$ in place of $`d`$ gives $`n_b-n_c\ge0`$ and $`\langle\!\langle n_b-n_c,\varphi_c-w\rangle\!\rangle=0`$. Here $`\varphi_c-w=d-U_b`$. This proves (a) and (b).
(c) $`U_H-w=(U_H-U_b)+U_c`$ is ordered by (a), and so are $`w`$, $`U_H`$ and $`d-U_H`$. Extend all these functions by $`0`$. They are nonnegative, so the extensions are ordered on $`\mathbb R^2`$. Choose a null set $`\mathcal Z`$, symmetric under $`x\mapsto-x`$ and $`y\mapsto-y`$, such that off $`\mathcal Z`$ these finitely many functions are even and monotone in $`|x|`$ and $`|y|`$ at every pair of points on a common line parallel to an axis.
Fix $`\epsilon\gt 0`$ and write $`\delta g(X)=g(X)-g(X+\epsilon e_1)`$. For almost every $`X`$ neither $`X`$ nor $`X+\epsilon e_1`$ lies in $`\mathcal Z`$. For such $`X`$, by evenness, $`\delta g(X)`$ compares the values of $`g`$ at two points with first coordinates $`|x|`$ and $`|x+\epsilon|`$. So $`\delta g`$ has the same sign (or is $`0`$) for all ordered $`g`$ in the list. From $`d=U_H+(d-U_H)`$ we get $`|\delta U_H|\le|\delta d|`$. From $`U_H=(U_H-w)+w`$ we get

```math
|\delta(U_H-2w)|=|\delta(U_H-w)-\delta w|\le|\delta(U_H-w)|+|\delta w|=|\delta U_H|\le|\delta d|\le\epsilon .
```

Let $`g=U_H-2w`$. For every $`\epsilon\gt 0`$ the difference quotient of $`g`$ in the direction $`e_1`$ is bounded almost everywhere by the absolute value of that of $`d`$, hence by $`1`$. So the weak derivative $`\partial_xg`$ exists in $`L^\infty`$. As $`\epsilon\to0`$ the quotients of $`g`$ converge to $`\partial_xg`$ weakly-* in $`L^\infty`$, and the quotients of the Lipschitz function $`d`$ converge to $`\partial_xd`$ almost everywhere and boundedly. Testing with nonnegative functions gives $`|\partial_xg|\le|\partial_xd|`$ almost everywhere. The same argument gives $`|\partial_yg|\le|\partial_yd|`$. So $`g\in W^{1,\infty}(\mathbb R^2)`$ and $`|\nabla g|\le|\nabla d|\le1`$ almost everywhere. Hence $`g`$ has a 1-Lipschitz representative, and $`g\in K`$. For $`b=c`$ this is $`U_H\in K`$. ∎

**The rate.** At almost every $`\sigma`$ let $`n'_\sigma=1-AU'_\sigma`$, the derivative of $`n_\sigma`$. Divide (b) by $`b-c`$ and let $`c\uparrow b=\sigma`$. Then $`n'_\sigma\ge0`$ and $`\langle\!\langle n'_\sigma,d-U_\sigma\rangle\!\rangle=0`$. For $`U_\sigma\le v\le d`$ positivity gives

```math
\langle\!\langle n'_\sigma,v\rangle\!\rangle=\langle\!\langle n'_\sigma,d\rangle\!\rangle .\tag{6.2}
```

**Proof of Theorem 2.** Define $`u`$ as a function of the field on the three legs:

1. first ramp, field $`s\in[0,H]`$: $`u=U_s`$,
2. descent, field $`H-s`$, $`s\in[0,q]`$: $`u=U_H-2U_{s/2}`$,
3. reloading, field $`H-q+s`$, $`s\in[0,q]`$: $`u=U_H-2U_{q/2}+2U_{s/2}=U_H-2(U_{q/2}-U_{s/2})`$.

The legs fit together, and $`u`$ is Lipschitz in time with values in $`V`$. By Lemma 7(c), $`u\in K`$ on all legs (on leg 1 apply it with $`H`$ replaced by $`s`$). It remains to check the evolution inequality for $`v\in K`$. Recall $`-d\le v\le d`$.

Leg 1. The inequality is $`\langle\!\langle n'_s,v-U_s\rangle\!\rangle\le0`$. This follows from $`v\le d`$, $`n'_s\ge0`$ and $`\langle\!\langle n'_s,d-U_s\rangle\!\rangle=0`$.

Leg 2. Let $`\sigma=s/2\le H/2`$. The field rate is $`-1`$ and $`du/ds=-U'_\sigma`$. The inequality is $`\langle\!\langle n'_\sigma,v-u\rangle\!\rangle\ge0`$. As $`U_\sigma\le U_H\le d`$, (6.2) gives $`\langle\!\langle n'_\sigma,u\rangle\!\rangle=(1-2)\langle\!\langle n'_\sigma,d\rangle\!\rangle`$. As $`v\ge-d`$, $`\langle\!\langle n'_\sigma,v\rangle\!\rangle\ge-\langle\!\langle n'_\sigma,d\rangle\!\rangle`$.

Leg 3. The field rate is $`+1`$ and $`du/ds=U'_\sigma`$ with $`\sigma=s/2\le q/2`$. The inequality is $`\langle\!\langle n'_\sigma,v-u\rangle\!\rangle\le0`$. As $`U_\sigma\le U_{q/2}\le U_H\le d`$, (6.2) gives $`\langle\!\langle n'_\sigma,u\rangle\!\rangle=(1-2+2)\langle\!\langle n'_\sigma,d\rangle\!\rangle`$, and $`v\le d`$.

So $`u`$ is the solution. At the end of leg 3, $`s=q`$ and $`u(3)=U_H=u(1)`$. The gradient and the sheet current return as well. ∎

**Remark.** The same increments argument with $`d`$ in place of $`U_H`$ shows that $`d-2(U_b-U_c)\in K`$ for all $`0\le c\le b`$. This is the necessary and sufficient criterion of Zhang and Cui.

## 7. Scope

The theorem is for the model of the question: one ellipse, uniform field, constant critical sheet current, no creep. Theorem 1 uses the ellipse in every step. Zhang and Cui report smooth, doubly symmetric ovals of positive curvature on which return fails, so the result does not extend to all such domains.
