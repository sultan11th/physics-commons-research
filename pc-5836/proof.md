# A C^2 static degenerate horizon with positive cosmological constant is exact

## 0. Setting and results

$`M`$ is a Hausdorff manifold of dimension $`d\ge 4`$ with a $`C^3`$ atlas, $`g`$ is a Lorentzian metric of class $`C^2`$ (signature $`-+\dots+`$), $`\mathrm{Ric}(g)=\Lambda g`$ with $`\Lambda\gt 0`$, and $`K`$ is a Killing field with $`K^\flat\wedge dK^\flat=0`$. The equation is meant classically. Nothing more than $`C^2`$ is assumed anywhere, on the horizon or off it.  Since $`g`$ is $`C^2`$ and $`\nabla\nabla K=\mathrm{Riem}\cdot K`$, the field $`K`$ is $`C^2`$.

**Horizon.** A *degenerate horizon* $`H`$ is a connected embedded null hypersurface on which $`K`$ is tangent, null, without zeros, and $`\nabla_KK=0`$. It has a *compact section* $`S`$: the flow $`\phi`$ of $`K`$ is complete on $`H`$, $`S\subset H`$ is a compact submanifold, and the map $`\mathbb R\times S\to H`$, $`(v,y)\mapsto\phi_v(y)`$, is a diffeomorphism. In particular no orbit of $`K`$ in $`H`$ is closed (see "Why closed generators are excluded" below). For $`d=4`$ nothing else is assumed on $`S`$. For $`d\gt 4`$ the induced metric of $`S`$ has constant sectional curvature (it is "maximally symmetric"). This metric does not depend on the section, because $`K`$ is null and Killing.

**Scaling and notation.** Replace $`g`$ by $`\Lambda g`$. Then $`\Lambda=1`$. Put $`m=d-2\ge 2`$, $`a=1-1/m`$, $`r_0=\sqrt{m-1}`$, $`V^2=g(K,K)`$. $`\Omega`$ is the unit round metric on $`S^m`$ and $`\gamma_0=(m-1)\Omega`$, so $`\mathrm{Ric}(\gamma_0)=\gamma_0`$.

**Exact regions.** Let

```math
P(r)=\frac{2r_0^{m-1}}{(m+1)\,r^{m-1}}+\frac{r^2}{m+1}-1 .
```

Then $`P'(r)=\frac{2r}{m+1}\bigl(1-(r_0/r)^{m+1}\bigr)`$, $`P(r_0)=P'(r_0)=0`$, $`P''(r_0)=2`$. The extremal Schwarzschild-de Sitter metric is $`P\,dx^2-dr^2/P+r^2\Omega`$. Its *outer region* is $`r\gt r_0`$, its *inner region* is $`0\lt r\lt r_0`$, and $`P`$ maps each of them diffeomorphically onto $`(0,\infty)`$. The *half Nariai region* is $`V^2dx^2-dV^2/V^2+\gamma_0`$, $`V\gt 0`$. In all three $`x\in\mathbb R`$ and $`K`$ is a constant multiple of $`\partial_x`$. If $`\Gamma`$ is a finite group of isometries of $`S^m`$ that acts freely, the quotients by $`\Gamma`$ are called exact regions too.

**Theorem A (local).** Let $`H`$ be a degenerate horizon with compact section $`S`$. Then each side of $`H`$ near $`S`$ is isometric to a collar $`\{0\lt V\lt V_0\}`$ of an outer, an inner or a half Nariai region over $`S=S^m/\Gamma`$, and the isometry maps $`K`$ to $`\kappa^{-1}\partial_x`$, $`\kappa\gt 0`$ ($`\kappa=1`$ for Nariai). Either both sides are Nariai, or one side is outer and the other is inner with the same $`\kappa`$. The two isometries fit together to an isometry of a neighbourhood of $`S`$ in $`M`$ onto a neighbourhood of a horizon section in the extremal Schwarzschild-de Sitter or the Nariai solution (divided by $`\Gamma`$).

**Theorem B (global).** Assume in addition that $`K`$ is complete. Let $`D\subset M`$ be a connected open time-oriented $`K`$-invariant set that is globally hyperbolic and contains no point where $`K`$ is null or zero. Call a degenerate horizon $`H`$ with compact section an *end* of $`D`$ if one side of $`H`$ near $`S`$ lies in $`D`$. Let $`D`$ have an end $`H_1`$. Then the following holds.

1. $`D`$ is $`K`$-equivariantly isometric to an open subset of one exact region, and this subset contains a full collar $`\{0\lt V\lt V_0\}`$.
2. Every end of $`D`$ is one of the two opposite ends $`x\to+\infty`$, $`x\to-\infty`$ of this one collar, and each of the two carries at most one horizon.
3. If $`D`$ has two ends, $`K`$ is future directed on one of them and past directed on the other.

So no such region has three degenerate horizon components, none has two on which $`K`$ has the same time orientation, and a region with two is nothing but (an open part of) the exact extremal Schwarzschild-de Sitter or Nariai region seen from its two ends. In this sense extremal static multi-black holes with $`\Lambda\gt 0`$ do not exist at regularity $`C^2`$.

**How the two ends should be read.** The exact outer region itself has two horizon ends, $`x\to\pm\infty`$. This is a property of the known exact solution and not a new multi-black hole. Theorem B says that there is nothing else.

**Why global hyperbolicity is assumed.** Take two copies of the outer region, a closed ball $`B\subset S^m`$ and $`c\gt r_0`$. Cut both along $`\{r=c,\ y\in B\}`$, glue the lower side of each cut to the upper side of the other cut over the interior of $`B`$, and remove the edge $`\{r=c,\ y\in\partial B\}`$. The result is connected, smooth, vacuum and static with four degenerate horizon ends. It is singular at the removed edge and it is not globally hyperbolic. So connectedness alone is not enough, and "regular connected region" needs some further condition. We take global hyperbolicity, which is the usual one for a domain of outer communications. We do not claim that it is the weakest condition under which the theorem holds.

**Why closed generators are excluded.** If every orbit in $`H`$ meets $`S`$ transversally in exactly one point, the map $`\mathbb R\times S\to H`$ is a surjective local diffeomorphism, and it is injective if and only if no orbit is closed. A closed orbit would be a closed null curve, so the condition holds by itself if $`M`$ is causal near $`H`$, as is usual for a black-hole horizon. Without it Theorem B is false as stated. Take the Nariai metric $`2\,dv\,dr+r^2dv^2+\gamma_0`$ with $`v`$ periodic. Every orbit on $`\{r=0\}`$ meets $`\{v=0,\ r=0\}`$ in one point, and the region $`r\gt 0`$ is globally hyperbolic. But $`K=\partial_v`$ has closed orbits there, so this region has no $`K`$-equivariant embedding in an exact region with $`x\in\mathbb R`$. The generators of $`\{r=0\}`$ are closed null curves in this example.

**Conventions.** $`R(X,Y)Z=\nabla_X\nabla_YZ-\dots`$, $`\mathrm{Ric}(Y,Z)=\mathrm{tr}(X\mapsto R(X,Y)Z)`$. For a Killing field $`\nabla^2_{X,Y}K=-R(K,X)Y`$ and $`\Box K=-\mathrm{Ric}(K)=-K`$. $`C,c_0,c_1,\dots`$ are positive constants.

**Lemma 0 (regularity of isometries).** Let $`\Psi`$ be a $`C^1`$ local diffeomorphism with $`\Psi^*g'=g`$, where $`g`$ is a $`C^2`$ and $`g'`$ a smooth Lorentzian metric. Then $`\Psi`$ is $`C^3`$ and

```math
\partial_i\partial_j\Psi^a=\Gamma(g)^k_{ij}\partial_k\Psi^a-\Gamma(g')^a_{bc}(\Psi)\,\partial_i\Psi^b\partial_j\Psi^c. \tag{0.1}
```

If $`\Psi`$ is $`C^1`$ up to a boundary hypersurface up to which $`g`$ is $`C^2`$, and $`g'`$ is smooth near the image, then $`\Psi`$ is $`C^3`$ up to this boundary.

*Proof.* $`\Psi`$ and its local inverse preserve the lengths of $`C^1`$ timelike curves. In small convex normal neighbourhoods the timelike geodesics are the unique longest causal curves between their endpoints, for $`C^2`$ metrics too. So $`\Psi`$ maps short timelike geodesics to timelike geodesics, with the affine parameter kept. Let $`z`$ be a point, $`p`$ a point in its near chronological past, and $`X`$ the field of unit tangents to the geodesics from $`p`$. The geodesic flow of a $`C^2`$ metric is $`C^1`$, so $`X`$ is $`C^1`$ near $`z`$, and $`\nabla_XX=0`$. For $`u=\Psi^a`$ the geodesic equation of $`g'`$ says that $`Xu`$ is differentiable along $`X`$ with the continuous derivative $`X(Xu)=-\Gamma(g')^a_{bc}(\Psi)\,X\Psi^b\,X\Psi^c`$. In the sense of distributions $`X(Xu)=X^iX^j(\partial_i\partial_ju-\Gamma(g)^k_{ij}\partial_ku)`$, where products of $`C^1`$ functions with second derivatives of $`C^1`$ functions are well defined. So $`X^iX^jE_{ij}=0`$, where $`E_{ij}`$ is the difference of the two sides of (0.1). The timelike vectors at $`z`$ form an open cone, so there are $`d(d+1)/2`$ choices of $`p`$ for which the tensors $`X\otimes X`$ are a basis of the symmetric tensors at $`z`$, and then also near $`z`$. The inverse of this linear system has $`C^1`$ coefficients. So $`E_{ij}=0`$. The right side of (0.1) is continuous, so $`\Psi\in C^2`$. As $`\Gamma(g)\in C^1`$, the right side is then $`C^1`$ and $`\Psi\in C^3`$. Near a boundary (0.1) holds inside, and its right side is continuous up to the boundary, so the same two steps apply. $`\square`$

---

## 1. The horizon

**Lemma 1.** Near $`S`$ there is a $`K`$-invariant one-form $`\alpha`$ of class $`C^1`$ with $`dK^\flat=\alpha\wedge K^\flat`$. It satisfies $`\nabla_\mu K_\nu=\frac12(\alpha_\mu K_\nu-\alpha_\nu K_\mu)`$, $`dV^2=V^2\alpha-\alpha(K)K^\flat`$ and $`\mathrm{div}\,\alpha=-2`$.

*Proof.* $`H`$ is an integral manifold of the $`C^2`$ distribution $`\ker K^\flat`$, which is integrable where $`K\ne0`$. So $`H`$ is $`C^3`$. A $`C^1`$ section can be approximated in $`C^1`$ by a $`C^3`$ one, and it is again a section. So let $`S`$ be $`C^3`$ and let $`T\supset S`$ be a $`C^3`$ hypersurface transverse to $`K`$. Take a smooth vector field on $`T`$ with $`K^\flat(Y)\gt 0`$, normalise it to $`K^\flat(Y)=1`$, and extend it by the flow of $`K`$. The flow is $`C^2`$, so $`Y`$ is $`C^1`$ and $`K`$-invariant. Put $`\alpha=-i_YdK^\flat`$. From $`K^\flat\wedge dK^\flat=0`$ we get $`0=i_Y(K^\flat\wedge dK^\flat)=dK^\flat-K^\flat\wedge i_YdK^\flat`$, so $`dK^\flat=-K^\flat\wedge\alpha=\alpha\wedge K^\flat`$. Since $`dK^\flat`$ is $`C^1`$, $`\alpha`$ is $`C^1`$, and $`L_K\alpha=0`$, $`\alpha(Y)=0`$. The formula for $`\nabla K`$ is $`\nabla K^\flat=\frac12dK^\flat`$. From $`0=L_KK^\flat=dV^2+i_KdK^\flat`$ we get $`dV^2=V^2\alpha-\alpha(K)K^\flat`$.

Divergence: $`-K_\nu=\nabla^\mu\nabla_\mu K_\nu=\frac12\bigl(\mathrm{div}\alpha\,K_\nu+\alpha^\mu\nabla_\mu K_\nu-K^\mu\nabla_\mu\alpha_\nu\bigr)`$, as $`\mathrm{div}K=0`$. Here $`\alpha^\mu\nabla_\mu K_\nu=\frac12(|\alpha|^2K_\nu-\alpha(K)\alpha_\nu)`$, and $`L_K\alpha=0`$ gives $`K^\mu\nabla_\mu\alpha_\nu=-\alpha_\mu\nabla_\nu K^\mu=-\frac12(\alpha(K)\alpha_\nu-|\alpha|^2K_\nu)`$. The last two terms cancel and $`-K=\frac12\mathrm{div}\alpha\,K`$. $`\square`$

**Lemma 2.** $`\alpha=0`$ on $`H`$, and the metric $`\gamma_S`$ of $`S`$ has constant curvature with $`\mathrm{Ric}(\gamma_S)=\gamma_S`$. So $`S`$ is a quotient $`S^m/\Gamma`$ of $`(S^m,\gamma_0)`$.

*Proof.* On $`H`$, $`0=\nabla_KK=\frac12\alpha(K)K`$, so $`\alpha(K)=0`$. Put $`\omega=\frac12\alpha|_{TS}`$. For $`X`$ tangent to $`H`$, $`K^\flat(X)=0`$ and $`\nabla_XK=\omega(X)K`$ with $`\omega:=\frac12\alpha`$ on $`TH`$, so $`\omega(K)=0`$. From $`0=d(\alpha\wedge K^\flat)=d\alpha\wedge K^\flat-\alpha\wedge\alpha\wedge K^\flat=d\alpha\wedge K^\flat`$ and $`K^\flat|_{TH}=0`$, $`K^\flat\neq0`$, we get $`d\omega=0`$ on $`S`$.

Let $`L`$ be the null field along $`S`$ with $`L\perp TS`$, $`g(K,L)=1`$. For $`X,Y`$ tangent to $`S`$, $`g(\nabla_XY,K)=-g(Y,\nabla_XK)=0`$. So the second fundamental form of $`S`$ has values in $`\mathbb RK`$, it does not contribute to the Gauss equation, and $`\nabla^2_{X,Y}K=\bigl((\nabla^S_X\omega)(Y)+\omega(X)\omega(Y)\bigr)K`$. So $`g(R(K,X)Y,L)=-(\nabla^S\omega+\omega\otimes\omega)(X,Y)`$, which is symmetric, and by the pair symmetry $`g(R(L,X)Y,K)`$ has the same value. The trace for the Ricci tensor is $`\mathrm{Ric}(X,Y)=\mathrm{Ric}^S(X,Y)+g(R(K,X)Y,L)+g(R(L,X)Y,K)`$, so

```math
\mathrm{Ric}^S=\gamma_S+2(\nabla^S\omega+\omega\otimes\omega),\qquad d\omega=0. \tag{1.1}
```

Here $`\gamma_S\in C^2`$ and $`\omega\in C^1`$. The trace is $`R^S=m+2\,\mathrm{div}\,\omega+2|\omega|^2`$, so $`\int_SR^S\gt 0`$.

*Case $`m\gt 2`$.* $`\mathrm{Ric}^S=(m-1)c\gamma_S`$ with a constant $`c`$, and $`c\gt 0`$ by the integral. The universal cover of $`S`$ is a compact round sphere. There $`\omega=d\psi/\psi`$ with $`\psi\gt 0`$, $`\psi\in C^2`$, and (1.1) reads $`2\nabla^2\psi=((m-1)c-1)\psi\gamma_S`$. Integrating the trace gives $`((m-1)c-1)\int\psi=0`$. So $`(m-1)c=1`$, $`\psi`$ is harmonic, hence constant, and $`\omega=0`$.

*Case $`m=2`$.* By Gauss-Bonnet the universal (at most double) cover is $`S^2`$. There $`\omega=d\psi/\psi`$, $`\psi\gt 0`$, and $`\mathrm{Ric}^S=k_g\gamma_S`$ with continuous $`k_g`$. So $`\nabla^2\psi=\lambda\gamma_S`$, $`\lambda=\frac12(k_g-1)\psi`$. The Ricci identity (in the sense of distributions) gives $`d\lambda=-k_g\,d\psi=-(1+2\lambda/\psi)d\psi`$. So $`\lambda\in C^1`$ and $`d(\psi^2\lambda+\psi^3/3)=0`$. With a constant $`q`$,

```math
\lambda=q/\psi^2-\psi/3,\qquad |\nabla\psi|^2=f(\psi):=B-2q/\psi-\psi^2/3,
```

where the second formula follows from $`d|\nabla\psi|^2=2\lambda d\psi`$, and $`f'(\psi)=2\lambda`$. Suppose that $`\psi`$ is not constant, with minimum $`\psi_1`$ and maximum $`\psi_2`$. At a critical point $`z`$ of $`\psi`$ we have $`\lambda(z)\neq0`$. Otherwise along every unit speed geodesic from $`z`$ the function $`\psi`$ solves the ordinary differential equation $`\psi''=q/\psi^2-\psi/3`$ with $`\psi'(0)=0`$ and with right side $`0`$ at $`\psi(z)`$, so $`\psi`$ is constant on every geodesic from $`z`$, hence constant on $`S^2`$. So the Hessian $`\lambda\gamma_S`$ is definite at every critical point. All critical points are nondegenerate extrema, and on $`S^2`$ there are exactly two, one at $`\psi_1`$ and one at $`\psi_2`$. So $`f\gt 0`$ on $`(\psi_1,\psi_2)`$, $`f(\psi_1)=f(\psi_2)=0`$, and the levels in between are circles of length $`\ell`$. Along the unit gradient field, $`(\log\ell)'=\lambda/\sqrt f=(\log\sqrt f)'`$, so $`\ell/\sqrt f`$ is constant. Near the extremum at $`\psi_i`$ it tends to $`2\pi/|\lambda(\psi_i)|`$. So $`|\lambda(\psi_1)|=|\lambda(\psi_2)|`$, that is $`f'(\psi_1)=-f'(\psi_2)`$. But $`f'''=12q/\psi^4`$. If $`q\neq0`$, $`f'`$ is strictly convex or strictly concave, and $`0=\int_{\psi_1}^{\psi_2}f'`$ differs from $`\frac12(\psi_2-\psi_1)(f'(\psi_1)+f'(\psi_2))=0`$, a contradiction. If $`q=0`$, $`f=B-\psi^2/3`$ has only one positive zero, a contradiction. So $`\psi`$ is constant, $`\omega=0`$, $`k_g=1`$.

In both cases $`\alpha`$ vanishes on $`TH`$. So $`\alpha=fK^\flat`$ on $`H`$, and $`\alpha(Y)=0`$ gives $`f=0`$. A $`C^2`$ metric of constant curvature is locally isometric to the sphere by a $`C^3`$ map (the first spherical harmonics solve $`\nabla^2f=-\frac1{m-1}f\gamma_S`$, a linear total system with $`C^1`$ coefficients, integrable because of the curvature). $`\square`$

For $`d=4`$ the statement $`\omega=0`$ is the known classification of static near-horizon geometries used by Katona and Lucietti. The proof above is included because it needs only $`C^2`$.

From now on everything is lifted to the universal cover of $`S`$ (the lift of a neighbourhood $`\mathbb R\times T`$ of $`H`$). So $`S=S^m`$, $`\gamma_S=\gamma_0`$ in $`C^3`$ coordinates $`y`$, until Section 6.

**Lemma 3.** Let $`(\rho,y)`$ be $`C^3`$ coordinates on $`T`$ with $`S=\{\rho=0\}`$, $`b(y):=K^\flat(\partial_\rho)|_{\rho=0}\gt 0`$, and $`\beta=\alpha(K)`$. Uniformly in $`y`$, as $`\rho\to0`$:
$`\beta=-2b\rho+o(\rho)`$, $`V^2=b^2\rho^2+o(\rho^2)`$, $`\alpha=O(\rho)`$, $`\alpha/\rho\to b\,\xi`$ with a continuous one-form $`\xi`$ on $`S`$, $`\xi(K)=-2`$.

*Proof.* $`\alpha`$ is $`C^1`$ and vanishes on $`H`$, whose conormal is $`K^\flat`$. So $`\nabla\alpha=K^\flat\otimes\xi`$ on $`H`$, and $`-2=\mathrm{div}\alpha=\xi(K)`$. Along $`T`$, $`\alpha=\rho\,b\,\xi+o(\rho)`$. So $`\beta=-2b\rho+o(\rho)`$. Since $`\partial_\rho V^2=V^2\alpha_\rho-\beta K_\rho`$ and $`V^2=O(\rho^2)`$ ($`V^2`$ is $`C^2`$ with $`dV^2=0`$ on $`S`$), $`\partial_\rho V^2=2b^2\rho+o(\rho)`$. $`\square`$

So $`K`$ is spacelike on both sides of $`H`$. In particular $`K`$ is not timelike on a side of a degenerate horizon of the class considered here. For $`K`$ timelike off the horizon, the nonexistence of degenerate horizon components in static vacua with $`\Lambda\gt 0`$ is Theorem 1(i) of Khuri and Woolgar, arXiv:1710.09669. We work on $`T^+=\{\rho\gt 0\}`$. The side $`\rho\lt 0`$ is the same after $`\rho\to-\rho`$. Shrink $`T`$ when necessary. On $`T^+`$ the closed form $`\theta=K^\flat/V^2`$ (closed by Lemma 1) is locally $`dx`$, and

```math
g=V^2dx^2+q,\qquad q=g-K^\flat\otimes K^\flat/V^2, \tag{1.2}
```

where $`q`$ is a $`C^2`$ Lorentzian metric on $`T^+`$ (the orbit space). $`K`$-invariant objects orthogonal to $`K`$ are objects on $`(T^+,q)`$. Put

```math
t=\log V,\quad w=\sqrt{-|\nabla V|^2}/V,\quad n=-\nabla V/(wV),\quad S_t=\{V=e^t\}\subset T^+.
```

Lemma 4 shows that $`\nabla V`$ is timelike. Then $`n`$ is a unit timelike field, $`n(V)=wV\gt 0`$, $`n\in C^1`$, $`w\in C^1`$. Let $`\gamma=\gamma_t`$ be the metric of $`S_t`$, $`k(X,Y)=g(\nabla_Xn,Y)`$, $`H=\mathrm{tr}\,k`$ (the letter $`H`$ for the horizon is not used in Sections 2 to 5), $`\hat k=k-\frac Hm\gamma`$, $`D`$ the gradient on $`S_t`$, $`d\sigma`$ the measure, $`e_1=K/V`$.

**Lemma 4.** As $`t\to-\infty`$, uniformly on $`S_t`$:
(a) $`w\to1`$. (b) $`k\to0`$. (c) $`|Dw|\le CV=Ce^t`$. (d) In the coordinates $`y`$, $`\gamma_t\to\gamma_0`$ in $`C^1(S)`$, and $`S_t`$ is the graph of a $`C^2`$ function $`\rho=\rho_t(y)`$.

*Proof.* (a) $`|dV^2|^2=V^4|\alpha|^2-2V^2\beta^2+\beta^2V^2=V^4|\alpha|^2-V^2\beta^2`$, so $`w^2=\beta^2/(4V^2)-|\alpha|^2/4\to1`$ by Lemma 3.

Next we show that unit vectors $`Y`$ tangent to $`S_t`$ (so $`K^\flat(Y)=0`$, $`dV(Y)=0`$, hence $`\alpha(Y)=0`$) are bounded in a fixed Riemannian metric. If not, rescaled vectors $`\hat Y_j`$ converge to $`\hat Y\neq0`$ at a point of $`S`$ with $`K^\flat(\hat Y)=0`$ and $`g(\hat Y,\hat Y)=0`$. So $`\hat Y=cK`$, $`c\ne0`$. But $`\alpha(\hat Y_j)/\rho_j=0`$ gives $`\xi(cK)=0`$, against $`\xi(K)=-2`$. So they are bounded, and their limits lie in the plane field $`\Pi=\ker K^\flat\cap\ker\xi`$ over $`S`$.

(b) $`n^\flat=-dV^2/(2wV^2)=-\frac{\alpha}{2w}+\frac{\beta}{2wV^2}K^\flat`$. For $`X,Y`$ tangent to $`S_t`$ all terms with derivatives of the coefficients vanish, and $`(\nabla_XK^\flat)(Y)=0`$. So $`k(X,Y)=-\frac1{2w}(\nabla_X\alpha)(Y)`$. By continuity this tends to $`-\frac12K^\flat(X)\xi(Y)=0`$.

(c) Let $`s=\mathrm{sign}\,\beta`$. From (a), $`\beta/(2wV)=s\sqrt{1+|\alpha|^2/(4w^2)}=s(1+O(V^2))`$. As $`K=O(1)`$, $`e_1=O(1/V)`$ and $`n=-\alpha^\sharp/(2w)+\frac{\beta}{2wV}e_1`$, we get $`\ell:=n-se_1=O(V)`$ and $`\ell':=n+se_1=O(1/V)`$ in a fixed Riemannian metric. For $`A,B\perp K`$, (1.2) gives $`g(R(e_1,A)B,e_1)=-V^{-1}\nabla^2V(A,B)`$, and $`\nabla^2V(n,Y)=Y(nV)-(\nabla_Yn)V=V\,Y(w)`$ for $`Y`$ tangent to $`S_t`$, because $`\nabla_Yn`$ is tangent to $`S_t`$. So $`|Y(w)|=|\mathrm{Rm}(e_1,n,e_1,Y)|`$. The reflection $`x\to-x`$ is a local isometry, so $`\mathrm{Rm}(n,e_1,n,Y)=0`$. Hence $`\mathrm{Rm}(\ell,\ell',\ell,Y)=2s\,\mathrm{Rm}(n,e_1,n-se_1,Y)=-2\,\mathrm{Rm}(n,e_1,e_1,Y)`$, and its modulus is $`2|Y(w)|`$. The curvature is continuous, so it is bounded on a compact neighbourhood of $`S`$, and the left side is $`O(V\cdot V^{-1}\cdot V)=O(V)`$.

(d) $`K_a:=K^\flat(\partial_a)`$ on $`T`$ is $`C^2`$, vanishes at $`\rho=0`$, and $`dK^\flat=\alpha\wedge K^\flat=0`$ there, so $`K_a=O(\rho)`$ and $`\partial_cK_a=O(\rho)`$. $`V^2`$ is $`C^2`$ with $`\partial_\rho V^2\gt 0`$ for small $`\rho\gt 0`$, so $`S_t`$ is a $`C^2`$ graph $`\rho=\rho_t(y)`$ with $`\rho_t=O(e^t)`$. Let $`X_a=\partial_a+\rho_a\partial_\rho`$ be its tangent vectors, $`\rho_a=\partial_a\rho_t`$. From $`dV^2(X_a)=0`$,

```math
K^\flat(X_a)=K_a+\rho_aK_\rho=V^2\alpha(X_a)/\beta. \tag{1.3}
```

The right side is $`O(\rho^2)(1+|\rho_a|)`$. So $`\rho_a=O(\rho)`$ and $`K^\flat(X_a)=O(\rho^2)`$. Differentiate (1.3) along $`X_c`$, where $`V`$ is constant. The functions $`\alpha_a`$, $`\alpha_\rho`$, $`\beta`$ are $`C^1`$ and vanish on $`S`$, so $`X_c`$ of them is $`o(1)`$. The right side becomes $`O(\rho^2)\bigl(o(1)/\rho+|\rho_{ac}|\bigr)`$ and the left side is $`\rho_{ac}K_\rho+O(\rho)`$. So $`\rho_{ac}=O(\rho)`$ and $`X_c(K^\flat(X_a))=o(\rho)`$. Now $`\gamma_t(\partial_a,\partial_b)=g(X_a,X_b)-K^\flat(X_a)K^\flat(X_b)/V^2`$. The first term tends to $`g_{ab}(0,y)`$ in $`C^1`$ because $`\rho_t,\rho_a,\rho_{ac}\to0`$. The second is $`O(\rho^2)`$ with derivative $`o(\rho)`$. $`\square`$

---

## 2. Reduced equations

**Lemma 5.** On $`T^+`$, with $`\partial_t:=w^{-1}n`$ (so $`\partial_t t=1`$):

```math
\begin{aligned}
&\text{(i)}\ \ n(w)=1-w^2-Hw, \qquad \text{(ii)}\ \ R(\gamma)=m-2Hw-aH^2+|\hat k|^2,\\
&\text{(iii)}\ \ \mathrm{div}\,k=dH+dw,\qquad \text{(iv)}\ \ \Box_qw=w-w^3+w\,n(w)+|Dw|^2/w-w|k|^2,\\
&\text{(v)}\ \ \partial_tw=\tfrac1w-w-H,\quad \partial_tH=H-\tfrac{|k|^2}w+\Delta\tfrac1w,\quad \partial_td\sigma=\tfrac Hw\,d\sigma .
\end{aligned}
```

(i) and the first and third parts of (v) are classical. (ii), (iii), (iv) and the second part of (v) hold in the sense of distributions ((ii) and (iii) on each $`S_t`$).

*Proof.* $`\mathrm{Ric}(g)=g`$ and (1.2) give $`\mathrm{Ric}_q=V^{-1}\nabla^2V+q`$ and $`\Box_qV=-V`$. We have $`\nabla^2V(n,n)=n(nV)=V(n(w)+w^2)`$, as $`\nabla_nn\perp n`$ kills $`V`$. Also $`\nabla^2V(n,Y)=V\,Y(w)`$ and $`\nabla^2V(X,Y)=-(\nabla_XY)V=-wV\,k(X,Y)`$ for $`X,Y`$ tangent to $`S_t`$. The trace is (i). The Gauss equation for $`S_t\subset(T^+,q)`$ is $`R(\gamma)-|k|^2+H^2=\mathrm{Scal}_q+2\mathrm{Ric}_q(n,n)=m+2(n(w)+w^2-1)=m-2Hw`$, which is (ii). The Codazzi equation is $`\mathrm{div}\,k-dH=\mathrm{Ric}_q(n,\cdot)=dw`$. Since $`S_t`$ is a $`C^2`$ surface in a $`C^2`$ metric, the two equations are obtained for smooth surfaces $`S^\epsilon\to S_t`$ in $`C^2`$ and by passage to the limit, where induced metrics converge in $`C^1`$ and $`k`$, $`\mathrm{Ric}_q`$ converge uniformly.

(iv) Let $`f=|\nabla V|^2=-w^2V^2`$. Bochner's formula $`\frac12\Box f=|\nabla^2V|^2+\langle\nabla V,\nabla\Box V\rangle+\mathrm{Ric}_q(\nabla V,\nabla V)`$ holds in the sense of distributions. To see this, mollify $`q`$ and $`V`$. Then $`\nabla^2V`$, $`\mathrm{Ric}`$ and $`\Box V`$ converge locally uniformly, $`\nabla\Box V`$ converges as a distribution of order one, and $`\nabla V`$ converges in $`C^1`$. Inserting $`\Box V=-V`$ and $`\mathrm{Ric}_q`$ gives

```math
\Box f-V^{-1}\langle\nabla V,\nabla f\rangle=2|\nabla^2V|^2=2V^2\bigl[(n(w)+w^2)^2-2|Dw|^2+w^2|k|^2\bigr].
```

On the other side $`\Box(w^2V^2)=w^2\Box V^2+V^2\Box w^2+2\langle\nabla w^2,\nabla V^2\rangle`$ with $`\Box V^2=-2V^2-2w^2V^2`$, $`\Box w^2=2w\Box w-2n(w)^2+2|Dw|^2`$, $`\langle\nabla w^2,\nabla V^2\rangle=-4w^2V^2n(w)`$ and $`V^{-1}\langle\nabla V,\nabla f\rangle=V^2(2w^2n(w)+2w^4)`$. Solving for $`\Box w`$ gives (iv).

(v) The first formula is (i) and the third is the first variation of area. For the second, $`\Box u=-n(n(u))-Hn(u)+w\,\mathrm{div}(w^{-1}Du)`$ for every function $`u`$ ($`w^{-1}`$ is the lapse). Put $`u=w`$, insert (i) for $`n(w)`$ and compare with (iv). With $`w\Delta(1/w)=-\mathrm{div}(w^{-1}Dw)+|Dw|^2/w^2`$ this gives $`n(H)=Hw-|k|^2+w\Delta(1/w)`$. $`\square`$

**Lemma 6 (approximation).** On every compact interval $`[t_1,t_2]`$ there are $`u_\epsilon\in C^2`$, $`H_\epsilon\in C^1`$ with $`u_\epsilon\to w`$ in $`C^1`$, $`H_\epsilon\to H`$ uniformly, $`\partial_tu_\epsilon=\frac1w-w-H_\epsilon`$, and $`\partial_tH_\epsilon+\mathrm{div}(w^{-2}Du_\epsilon)\to H-|k|^2/w`$ uniformly.

*Proof.* Let $`u_\epsilon`$ be mollifications of $`w`$ in charts, glued by a partition of unity. In divergence form $`\Box_qw=F\in C^0`$ reads $`\partial_i(a^{ij}\partial_jw)=\sqrt{|q|}F`$ with $`a^{ij}\in C^1`$. For continuous functions $`v_j`$ consider $`\mathcal C_\epsilon(v)=\partial_i[\varrho_\epsilon*(a^{ij}v_j)-a^{ij}\,\varrho_\epsilon*v_j]`$. Explicitly

```math
\mathcal C_\epsilon(v)(y)=\int\partial_i\varrho_\epsilon(y-z)\,(a^{ij}(z)-a^{ij}(y))\,v_j(z)\,dz-\partial_ia^{ij}(y)\,(\varrho_\epsilon*v_j)(y).
```

On a compact set $`|a(z)-a(y)|\le C\epsilon`$ on the support and $`\int|\partial\varrho_\epsilon|\le C/\epsilon`$, so $`|\mathcal C_\epsilon(v)|\le C\|a\|_{C^1}\|v\|_{C^0}`$ with $`C`$ independent of $`\epsilon`$. If $`v`$ is $`C^1`$, then $`a^{ij}v_j`$ and $`v_j`$ are $`C^1`$ and $`\mathcal C_\epsilon(v)\to\partial_i(a^{ij}v_j)-\partial_i(a^{ij}v_j)=0`$ uniformly. Since $`C^1`$ is dense in $`C^0`$, $`\mathcal C_\epsilon(v)\to0`$ uniformly for every continuous $`v`$. Take $`v=\partial w`$. (This is Friedrichs' lemma in the uniform norm.) Cut-off terms contain only $`w`$ and $`\partial w`$. So $`\Box_qu_\epsilon\to\Box_qw`$ uniformly. Put $`H_\epsilon=(1-w^2-n(u_\epsilon))/w\in C^1`$. Then $`H_\epsilon\to H`$, and $`\partial_tu_\epsilon=w^{-1}n(u_\epsilon)=\frac1w-w-H_\epsilon`$. In $`\partial_tH_\epsilon`$ the only second derivatives of $`u_\epsilon`$ occur in $`-w^{-2}n(n(u_\epsilon))=w^{-2}\bigl[\Box u_\epsilon+Hn(u_\epsilon)-w\,\mathrm{div}(w^{-1}Du_\epsilon)\bigr]`$, and $`-w^{-1}\mathrm{div}(w^{-1}Du_\epsilon)=-\mathrm{div}(w^{-2}Du_\epsilon)-w^{-3}\langle Dw,Du_\epsilon\rangle`$. All other terms converge uniformly to their values at $`u=w`$. By (v) the limit of $`\partial_tH_\epsilon+\mathrm{div}(w^{-2}Du_\epsilon)`$ is $`H-|k|^2/w`$. $`\square`$

**Lemma 7.** Let $`\psi\in C^1(T^+)`$. The following functions of $`t`$ are $`C^1`$, and

```math
\frac d{dt}\int H\psi\,d\sigma=\int\Bigl[\bigl(H-\tfrac{|k|^2}w+\tfrac{H^2}w\bigr)\psi+H\partial_t\psi+w^{-2}\langle Dw,D\psi\rangle\Bigr]d\sigma,
```

```math
\frac d{dt}\int\Bigl(H^2+\tfrac{|Dw|^2}{w^2}\Bigr)d\sigma=\int\Bigl[2H^2-\tfrac{2H|k|^2}w+\tfrac{H^3}w-\tfrac{4|Dw|^2}{w^4}+\tfrac{3H|Dw|^2}{w^3}-\tfrac{2k(Dw,Dw)}{w^3}\Bigr]d\sigma.
```

*Proof.* The first follows from Lemma 6 after integration by parts on the closed $`S_t`$. For the second take $`H_\epsilon^2+w^{-2}|Du_\epsilon|^2`$. We have $`\partial_t|Du_\epsilon|^2=2\langle Du_\epsilon,D\partial_tu_\epsilon\rangle-\frac2wk(Du_\epsilon,Du_\epsilon)`$ and $`D\partial_tu_\epsilon=-(1+w^{-2})Dw-DH_\epsilon`$. The terms with $`DH_\epsilon`$ are $`2w^{-2}\langle DH_\epsilon,Du_\epsilon\rangle`$ from $`2H_\epsilon\partial_tH_\epsilon`$ (by parts) and $`-2w^{-2}\langle Du_\epsilon,DH_\epsilon\rangle`$. They cancel exactly. Nothing else contains an unbounded derivative, so the limit exists uniformly on compact intervals. The coefficient of $`|Dw|^2`$ is $`-2w^{-2}(1+w^{-2})-2w^{-3}(\frac1w-w-H)+w^{-3}H=-4w^{-4}+3w^{-3}H`$. $`\square`$

---

## 3. Two exact identities

Write $`A=\int d\sigma`$, $`\bar f=A^{-1}\int f\,d\sigma`$, $`\eta=H-\bar H`$, $`\varpi=w-\bar w`$, $`X=H/w`$, $`\Psi=aH^2+2Hw`$. Let $`Y_m=m\,\mathrm{vol}(\gamma_0)^{2/m}`$. Define

```math
\mathcal Y(\gamma)=Y_mA^{1-2/m}-\int R(\gamma)d\sigma,\quad J=\int|\hat k|^2d\sigma+\mathcal Y,\quad G=J+a\int\frac{|Dw|^2}{w^2}d\sigma,
```

```math
Q=\int\Bigl[\eta^2+4\eta\varpi+2\varpi^2+\frac{|Dw|^2}{w^2}\Bigr]d\sigma .
```

By Lemma 5(ii), $`J=\int(\Psi-m)d\sigma+Y_mA^{1-2/m}`$. So $`G`$ and $`Q`$ contain only $`w`$, $`Dw`$, $`H`$, $`A`$, and Lemma 7 applies. $`\mathcal Y`$ vanishes on round metrics of every radius.

**Lemma 8.** With $`c_m=1-2/m`$,

```math
G'=-2\int|\hat k|^2(1+aX)+c_m\bar XJ+c_m\int(X-\bar X)(\Psi-\bar\Psi)+\int\Bigl(\frac2{w^2}-\frac{4a}{w^4}+\frac{3aH}{w^3}\Bigr)|Dw|^2-2a\int\frac{k(Dw,Dw)}{w^3},
```

```math
\begin{aligned}Q'=&\int\Bigl[2\eta^2-\frac{2\eta|k|^2}w+X\eta^2-\frac{4|Dw|^2}{w^4}+\frac{3H|Dw|^2}{w^3}-\frac{2k(Dw,Dw)}{w^3}\Bigr]\\&+4\int\Bigl[\bigl(H-\frac{|k|^2}w\bigr)\varpi+\frac{|Dw|^2}{w^2}+(\eta+\varpi)\bigl(\frac1w-w-H\bigr)+X\eta\varpi+\frac12X\varpi^2\Bigr].\end{aligned}
```

*Proof.* By Lemma 7 with $`\psi=w`$, $`(\int Hw)'=\int[\frac Hw-|k|^2+\frac{|Dw|^2}{w^2}]`$, where $`H^2`$ and $`Hw`$ cancel. $`A'=\int X`$. So

```math
G'=a\int[\text{Lemma 7}]+2\int\Bigl[\frac Hw-|k|^2+\frac{|Dw|^2}{w^2}\Bigr]-m\int X+c_mY_mA^{-2/m}\int X .
```

Insert $`Y_mA^{-2/m}=m+J/A-\bar\Psi`$ and $`|k|^2=|\hat k|^2+H^2/m`$. The terms linear in $`X`$ have the coefficient $`2-m+c_mm=0`$. The terms with $`H`$ only are $`\int[(2a-\frac2m)H^2+a(1-\frac2m)\frac{H^3}w]-c_m\bar\Psi\int X=c_m\int X\Psi-c_m\bar\Psi\int X`$, because $`2a-2/m=2c_m`$ and $`X\Psi=2H^2+aH^3/w`$. This is the covariance term. The rest is as stated. For $`Q`$ use that for functions $`f_1,f_2`$ with $`\partial_tf_i=\dot f_i`$, $`\frac d{dt}\int(f_1-\bar f_1)(f_2-\bar f_2)=\int[\dot f_1(f_2-\bar f_2)+\dot f_2(f_1-\bar f_1)+X(f_1-\bar f_1)(f_2-\bar f_2)]`$, together with Lemma 7 for $`\int H^2+|Dw|^2/w^2`$ and for $`\psi=\varpi`$. $`\square`$

Every term in $`G'`$ and $`Q'`$ contains at least two factors that vanish on spherically symmetric solutions. This is why the mass of the exact solution, which is not small compared with the other quantities, causes no error.

---

## 4. Coercivity

Fix $`p\gt m`$, $`p\ge4`$. $`\Lambda_1`$ is the space of first spherical harmonics of $`\gamma_0`$. The eigenvalues of $`-\Delta_{\gamma_0}`$ are $`\mu_l=\frac{l(l+m-1)}{m-1}`$, so $`\mu_1=\frac m{m-1}`$, $`\mu_2=\frac{2(m+1)}{m-1}=2+\frac4{m-1}`$.

**Lemma 9 (gauge).** If $`\gamma`$ is a $`C^1`$ metric on $`S^m`$ close to $`\gamma_0`$ in $`W^{1,p}`$, there are a $`W^{2,p}`$ diffeomorphism $`\psi`$ and $`c\gt 0`$ with

```math
\psi_*\gamma=c(\gamma_0+h),\qquad h=h^T+u\gamma_0,\quad \mathrm{tr}_{\gamma_0}h^T=0,\ \mathrm{div}_{\gamma_0}h^T=0,\quad u\perp_{L^2(\gamma_0)}\mathbb R\oplus\Lambda_1,
```

and $`c\to1`$, $`\|h\|_{W^{1,p}}\to0`$ as $`\gamma\to\gamma_0`$.

*Proof.* For a small $`W^{2,p}`$ vector field $`X`$ let $`\psi_X(y)=\exp_yX(y)`$ and $`g_X=\psi_X^*\gamma_0`$. Since $`\gamma_0`$ is smooth and $`W^{2,p}\subset C^1`$, $`X\mapsto g_X\in W^{1,p}`$ is smooth. Pulling back by $`\psi_X`$, the conditions for $`\psi=\psi_X`$ are

```math
E_1:=\mathrm{div}_{g_X}\bigl(\gamma-\tfrac1m(\mathrm{tr}_{g_X}\gamma)g_X\bigr)=0,\quad E_2(f):=\int\mathrm{tr}_{g_X}\gamma\,(f\circ\psi_X)d\sigma_{g_X}=0\ (f\in\Lambda_1),
```

and $`c`$ is then fixed by the mean of the trace. $`(X,\gamma)\mapsto(E_1,E_2)\in L^p\times\Lambda_1^*`$ is smooth near $`(0,\gamma_0)`$ and vanishes there. Let $`\mathfrak c`$ be the space of conformal Killing fields of $`\gamma_0`$. It is the orthogonal sum of the Killing fields and $`\{\nabla f:f\in\Lambda_1\}`$. Take $`X=X'+\nabla f'`$, $`X'\in\mathfrak c^\perp`$, $`f'\in\Lambda_1`$. We compute the derivative with respect to $`X`$ at $`(0,\gamma_0)`$. To first order $`g_X=\gamma_0+L_X\gamma_0`$.

For $`E_1`$: the trace-free part of $`\gamma_0`$ with respect to $`g_X`$ is that of $`\gamma_0-g_X`$, so it is $`-(L_X\gamma_0)^\circ`$ to first order, and the derivative of $`E_1`$ is $`-\mathrm{div}(L_X\gamma_0)^\circ`$. This operator is $`\frac12\mathcal L^*\mathcal L`$, where $`\mathcal LX=(L_X\gamma_0)^\circ`$. The symbol $`\zeta\otimes X+X\otimes\zeta-\frac2m\langle\zeta,X\rangle\gamma_0`$ of $`\mathcal L`$ is injective for real $`\zeta\ne0`$ and $`m\ge2`$, because its contraction with $`\zeta\otimes X`$ is $`|\zeta|^2|X|^2+(1-\frac2m)\langle\zeta,X\rangle^2`$. So the operator is elliptic and self-adjoint with kernel $`\mathfrak c`$. It depends only on $`X'`$ and is an isomorphism $`\mathfrak c^\perp\cap W^{2,p}\to\mathfrak c^\perp\cap L^p`$.

For $`E_2`$: $`\mathrm{tr}_{g_X}\gamma_0=m-2\,\mathrm{div}X`$, $`f\circ\psi_X=f+X(f)`$, $`d\sigma_{g_X}=(1+\mathrm{div}X)d\sigma_0`$ to first order, and $`\int(X(f)+f\,\mathrm{div}X)d\sigma_0=0`$. So the derivative of $`E_2(f)`$ is $`-2\int f\,\mathrm{div}X=2\int\langle X,\nabla f\rangle=2\int\langle\nabla f',\nabla f\rangle=2\mu_1\int f'f`$, which is an isomorphism in $`f'`$. The full derivative is block diagonal and invertible. So the implicit function theorem solves $`\Pi_{\mathfrak c^\perp}E_1=0`$, $`E_2=0`$ with $`X\to0`$ as $`\gamma\to\gamma_0`$. For $`Z_0\in\mathfrak c`$ the field $`Z=\psi_X^*Z_0`$ is conformal Killing for $`g_X`$, so $`\int E_1(Z)d\sigma_{g_X}=-\frac12\int\langle\gamma^\circ,(L_Zg_X)^\circ\rangle=0`$. Now $`E_1\in\mathfrak c`$ is orthogonal, for the metric $`g_X`$, to $`\psi_X^*\mathfrak c`$, and for small $`X`$ this pairing is close to the inner product of $`\mathfrak c`$. So $`E_1=0`$. $`\square`$

By Lemma 4(d) this applies to $`\gamma_t`$ for $`t\le T_0`$. For each $`t`$ separately we transport $`k,H,w`$ with $`\psi`$, and do not use any regularity of $`\psi`$ in $`t`$. All norms below are $`L^2`$ or $`H^1`$ norms for $`\gamma_0`$ unless the measure is written. They are equivalent to those of $`\gamma_t`$, uniformly. Put

```math
N^2=\|\eta\|^2+\|\varpi\|^2+\|D\varpi\|^2+\|\hat k\|^2+\|h\|_{H^1}^2 .
```

$`\varepsilon`$ denotes functions of $`t`$ that tend to $`0`$ as $`t\to-\infty`$ and may change from line to line. By Lemma 4, $`H`$, $`w-1`$, $`k`$, $`Dw`$, $`c-1`$ and $`\|h\|_{W^{1,p}}`$ are $`\varepsilon`$.

**Lemma 10.** There are constants $`c_0,c_1,C_1,C_2\gt 0`$ depending only on $`m`$ such that for $`t\le T_0`$:
(a) $`|\int\eta f\,d\sigma_0|+|\int\varpi f\,d\sigma_0|\le\varepsilon N\|f\|`$ for $`f\in\Lambda_1`$.
(b) $`\|u\|_{H^1}\le C\|\eta\|+\varepsilon N`$.
(c) $`Q\ge c_0(\|\eta\|^2+\|\varpi\|^2+\|D\varpi\|^2)-\varepsilon N^2`$.
(d) $`c_1\|h\|_{H^1}^2-C_1\|\eta\|^2-\varepsilon N^2\le\mathcal Y\le CN^2`$.
(e) $`Q'\le\varepsilon N^2`$.
(f) $`G'\le C_2(\|\eta\|^2+\|D\varpi\|^2)+\varepsilon N^2`$.

*Proof.* *Expansion of the scalar curvature.* $`R(\gamma_0+h)=m+\mathrm{div\,div}\,h-\Delta\mathrm{tr}h-\langle\mathrm{Ric}_0,h\rangle+\mathcal Q`$, where $`\mathcal Q`$ is a sum of terms $`D(h*Dh)`$, $`Dh*Dh`$, $`h*h`$ with coefficients that are smooth functions of $`h`$. With $`h=h^T+u\gamma_0`$,

```math
R(\gamma_0+h)=m-(m-1)\Delta u-mu+\mathcal Q. \tag{4.1}
```

For $`v\in H^1`$, integration by parts, Hölder and the Sobolev embedding $`H^1\subset L^{q}`$, $`\frac1q=\frac12-\frac1p`$ (valid as $`p\gt m`$) give

```math
\Bigl|\int\mathcal Qv\,d\sigma_0\Bigr|\le C\|h\|_{W^{1,p}}\|h\|_{H^1}\|v\|_{H^1}=\varepsilon N\|v\|_{H^1}. \tag{4.2}
```

Since $`cR(\psi_*\gamma)=R(\gamma_0+h)`$, Lemma 5(ii) says

```math
c\,(m-2Hw-aH^2+|\hat k|^2)=R(\gamma_0+h). \tag{4.3}
```

(a) Multiply (4.3) by $`f\in\Lambda_1`$ and integrate with $`d\sigma_0`$. Constants drop out, and $`-(m-1)\Delta f-mf=0`$. So $`|\int(2Hw+aH^2-|\hat k|^2)f|\le\varepsilon N\|f\|`$. Here $`Hw=\bar H\bar w+\bar w\eta+\bar H\varpi+\eta\varpi`$, $`H^2=\bar H^2+2\bar H\eta+\eta^2`$ and $`|\hat k|^2\le\varepsilon|\hat k|`$. So $`2\bar w\int\eta f=\varepsilon N\|f\|`$, which is the claim for $`\eta`$. Next, $`X_f=\nabla_{\gamma_0}f`$ satisfies $`L_{X_f}\gamma_0=-\frac2{m-1}f\gamma_0`$. By Lemma 5(iii), with $`\gamma`$ for the transported metric, $`\int\langle\hat k,L_{X_f}\gamma\rangle d\sigma=-2\int X_f(H+w)d\sigma-\frac2m\int H\,\mathrm{div}_\gamma X_f\,d\sigma=2\int(a\eta+\varpi)\mathrm{div}_\gamma X_f\,d\sigma`$. As $`\hat k`$ is trace free for $`\gamma=c(\gamma_0+h)`$, the left side is $`c\int\langle\hat k,L_{X_f}h+\frac2{m-1}fh\rangle=O(\|\hat k\|\|h\|_{H^1}\|f\|)=\varepsilon N\|f\|`$. On the right, $`\mathrm{div}_\gamma X_f=-\mu_1f+O(|h|+|Dh|)\|f\|`$, and the error gives $`\varepsilon N\|f\|`$. So $`\int(a\eta+\varpi)f\,d\sigma_0=\varepsilon N\|f\|`$. (The fields $`k\in C^0`$, $`H,w`$ satisfy (iii) weakly against $`W^{1,p}`$ fields, which is all that is used after the change of coordinates $`\psi`$.)

(b) Test (4.3) and (4.1) with $`v=u`$, which is orthogonal to constants. The expansion in $`l\ge2`$ gives $`(m-1)\|Du\|^2-m\|u\|^2\ge c\|u\|_{H^1}^2`$, as $`(m-1)\mu_2-m=m+2\gt 0`$. The left side of (4.3) minus a constant has $`L^2`$ norm at most $`C\|\eta\|+\varepsilon N`$. With (4.2), $`c\|u\|^2_{H^1}\le(C\|\eta\|+\varepsilon N)\|u\|_{H^1}`$.

(c) $`Q=\int(\eta+2\varpi)^2-2\varpi^2+|D\varpi|^2/w^2`$. The mean of $`\varpi`$ for $`d\sigma_0`$ is $`\varepsilon\|\varpi\|`$ and its $`\Lambda_1`$ part is $`\varepsilon N`$ by (a). So $`2\|\varpi\|^2\le\frac2{\mu_2}\|D\varpi\|^2+\varepsilon N^2=\frac{m-1}{m+1}\|D\varpi\|^2+\varepsilon N^2`$, and $`Q\ge c\|\eta+2\varpi\|^2+\frac c{m+1}\|D\varpi\|^2-\varepsilon N^2`$, which controls all three norms.

(d) $`\mathcal Y(c\tilde\gamma)=c^{(m-2)/2}\mathcal Y(\tilde\gamma)`$. After integration by parts $`\int R(\gamma_0+h)d\sigma`$ is the integral of a function that is smooth in $`h`$ and quadratic in $`Dh`$. So the Taylor remainder of third order of $`\mathcal Y(\gamma_0+h)`$ is at most $`C\|h\|_{C^0}\|h\|_{H^1}^2=\varepsilon N^2`$. $`\mathcal Y(\gamma_0)=0`$. The first variation of $`\int R`$ is $`-\int\langle\mathrm{Ric}-\frac12R\gamma,h\rangle=\frac{m-2}2\int\mathrm{tr}h`$ at $`\gamma_0`$, and that of $`Y_mA^{1-2/m}`$ is $`\frac{m-2}mY_mA_0^{-2/m}\cdot\frac12\int\mathrm{tr}h`$ with $`Y_mA_0^{-2/m}=m`$. So the first variation of $`\mathcal Y`$ vanishes. Second variation on $`h^T`$: the linearised Ricci tensor is $`\frac12D^*Dh^T+h^T+\frac1{m-1}h^T`$ (the curvature operator of $`\gamma_0`$ acts on trace-free tensors as $`-\frac1{m-1}`$), $`\delta R=0`$, $`\delta d\sigma=0`$. So

```math
(\textstyle\int R)''=-\int\bigl[\tfrac12|Dh^T|^2+(\tfrac1{m-1}-1+\tfrac m2)|h^T|^2\bigr],\qquad A''=-\tfrac12\int|h^T|^2,
```

```math
\mathcal Y''(h^T,h^T)=\frac12\int\Bigl(|Dh^T|^2+\frac2{m-1}|h^T|^2\Bigr)d\sigma_0\ge 2c\|h^T\|^2_{H^1}. \tag{4.4}
```

The mixed and the $`u`$ terms are bounded by $`C\|h^T\|_{H^1}\|u\|_{H^1}+C\|u\|_{H^1}^2`$. With Young's inequality and (b) the lower bound follows. The upper bound is clear from the same expansion. For $`m=2`$ there is no $`h^T`$, $`\mathcal Y=0`$ by Gauss-Bonnet, and (d) is (b).

(e) $`\frac1w-w`$ differs from a function of $`t`$ by $`-2\varpi+\varepsilon|\varpi|`$ pointwise. $`\int\eta\cdot`$(function of $`t`$) and $`\int\varpi\cdot`$(function of $`t`$) vanish for $`d\sigma`$. $`\frac{H^2}w`$ differs from a function of $`t`$ by $`\varepsilon(|\eta|+|\varpi|)`$, and $`|\hat k|^2|\eta|+|\hat k|^2|\varpi|\le\varepsilon|\hat k|^2`$. Inserting this in Lemma 8,

```math
Q'=\int\bigl[2\eta^2-4|D\varpi|^2+4\eta\varpi+4|D\varpi|^2-4(\eta+\varpi)(2\varpi+\eta)\bigr]+O(\varepsilon N^2)=-2\int(\eta+2\varpi)^2+O(\varepsilon N^2).
```

(f) In Lemma 8 the first term is $`\le0`$ for $`|aX|\le1`$. $`|\bar XJ|\le\varepsilon N^2`$ by (d). $`|X-\bar X|+|\Psi-\bar\Psi|\le C|\eta|+\varepsilon|\varpi|`$ up to functions of $`t`$ that do not contribute, so the covariance is at most $`C\|\eta\|^2+\varepsilon N^2`$. The last two terms are at most $`C\|D\varpi\|^2`$. $`\square`$

---

## 5. Vanishing

**Lemma 11 (a priori decay).** There are $`C`$ and a sequence $`t_j\to-\infty`$ with $`G(t_j)+|Q(t_j)|\le Ce^{t_j}`$.

*Proof.* By Lemma 4(c) and the bounded diameter of $`S_t`$, $`|\varpi|+|Dw|\le Ce^t`$. The product rule in the proof of Lemma 8 with Lemma 7 gives

```math
\Bigl(\int\eta\varpi\Bigr)'=\int\Bigl[\bigl(H-\tfrac{|k|^2}w\bigr)\varpi+\tfrac{|Dw|^2}{w^2}+\eta\bigl(\tfrac1w-w-H\bigr)+X\eta\varpi\Bigr]d\sigma=-\int\eta^2d\sigma+O(e^t),
```

because all other terms contain a factor $`\varpi`$ or $`Dw`$ and the rest is bounded. Integrate over $`[s-1,s]`$. As $`|\int\eta\varpi|\le Ce^s`$ there, $`\int_{s-1}^s\int\eta^2d\sigma\,dt\le Ce^s`$, and by summation $`\int_{-\infty}^s\int\eta^2\,d\sigma\,dt\le Ce^s`$. By Lemma 8, $`J=G-a\int|Dw|^2/w^2`$ and $`A'=A\bar X`$,

```math
(A^{-c_m}G)'=A^{-c_m}(G'-c_m\bar XG)\le C\int\eta^2d\sigma+Ce^t .
```

As $`t\to-\infty`$, $`A\to\mathrm{vol}(\gamma_0)\gt 0`$, $`H\to0`$, $`Dw\to0`$, so $`G=\int(\Psi-m)+Y_mA^{1-2/m}+a\int|Dw|^2/w^2\to(-m+m)\mathrm{vol}(\gamma_0)=0`$. Integration from $`-\infty`$ gives $`G(t)\le Ce^t`$. Finally $`|Q|\le C\int\eta^2d\sigma+Ce^{2t}`$, and each interval $`[s-1,s]`$ contains a time at which $`\int\eta^2d\sigma\le Ce^s`$. $`\square`$

**Proposition 1.** There is $`T`$ with $`N(t)=0`$ for all $`t\le T`$.

*Proof.* Let $`\Phi=G+BQ`$ with $`B\ge1`$. Since $`G\ge\int|\hat k|^2d\sigma+\mathcal Y`$, Lemma 10 gives, with $`E_s=\|\eta\|^2+\|\varpi\|^2+\|D\varpi\|^2`$ and a smaller $`c_1\le1`$,

```math
\Phi\ge(Bc_0-C_1)E_s+c_1(\|\hat k\|^2+\|h\|^2_{H^1})-(1+B)\varepsilon N^2,\qquad \Phi'\le C_2E_s+(1+B)\varepsilon N^2 .
```

Choose $`B`$ with $`\frac12(Bc_0-C_1)\ge C_2+1`$, then $`T`$ so negative that the $`\varepsilon`$ terms are at most $`\frac14\min(1,c_1)N^2`$ each for $`t\le T`$. Then for $`t\le T`$

```math
\Phi'-\tfrac12\Phi\le -E_s-\tfrac{c_1}2(\|\hat k\|^2+\|h\|^2_{H^1})+\tfrac38\min(1,c_1)N^2\le0,\qquad \Phi\ge\tfrac{c_1}4N^2\ge0 .
```

So $`e^{-t/2}\Phi`$ does not increase with $`t`$. For $`t\le T`$ and $`t_j\lt t`$, Lemma 11 gives $`e^{-t/2}\Phi(t)\le e^{-t_j/2}\Phi(t_j)\le Ce^{t_j/2}\to0`$. So $`\Phi(t)\le0`$, hence $`N(t)=0`$. $`\square`$

The mechanism in words. Towards the horizon the quantity $`e^{-t/2}\Phi`$ does not decrease. Bounded curvature forces $`\Phi=O(e^{t})`$ along a sequence. Only $`\Phi=0`$ satisfies both.

**Lemma 12 (exact form).** On $`\{V\lt e^T\}\subset T^+`$ the metric is that of a collar in Theorem A.

*Proof.* $`N=0`$ means $`H=H(t)`$, $`w=w(t)`$, $`k=\frac Hm\gamma`$, and $`\gamma_t`$ is isometric to a multiple of $`\Omega`$. Along the flow of $`\partial_t`$, $`\partial_t\gamma=\frac2wk=\frac{2H}{mw}\gamma`$. So $`\gamma_t=r(t)^2\Omega`$ with a fixed unit round $`\Omega`$ in coordinates constant along the flow, $`n(r)=rH/m`$, and $`r\to r_0`$ by Lemma 4(d). By Lemma 5(v), $`\partial_t(Hr)=Hr-\frac{H^2r}{mw}+Hr\frac H{mw}=Hr`$. So $`n(r)=\kappa_1V`$ with a constant $`\kappa_1`$.

If $`\kappa_1\neq0`$, $`r`$ is a coordinate, the unit normal is $`n=\kappa_1V\partial_r`$, and with $`P:=\kappa_1^2V^2`$ the metric is $`g=\kappa_1^{-2}P\,dx^2-dr^2/P+r^2\Omega`$. Here $`w=n(V)/V=\kappa_1V_r`$ and $`H=m\kappa_1V/r`$, so $`Hw=mP'/(2r)`$, and Lemma 5(ii) with $`R=m(m-1)/r^2`$ becomes $`rP'+(m-1)(P+1)=r^2`$, that is $`(r^{m-1}(P+1))'=r^m`$. So $`P=\mathcal M r^{1-m}+\frac{r^2}{m+1}-1`$. As $`V\to0`$, $`r\to r_0`$, $`P\to0`$ and $`|P'|=2\sqrt P\,w\to0`$. So $`P(r_0)=P'(r_0)=0`$, which fixes $`\mathcal M=2r_0^{m-1}/(m+1)`$. The side is outer for $`\kappa_1\gt 0`$ and inner for $`\kappa_1\lt 0`$, $`\kappa=|\kappa_1|`$.

If $`\kappa_1=0`$, $`H=0`$, $`r=r_0`$, and $`\partial_tw=\frac1w-w`$ gives $`w^2=1+c\,e^{-2t}`$. As $`w\to1`$, $`c=0`$ and $`g=V^2dx^2-dV^2/V^2+\gamma_0`$. $`\square`$

*Proof of Theorem A.* On the universal cover the two sides are exact by Lemma 12. It remains to fit them together and to divide by $`\Gamma`$.

*One side up to the boundary.* Off $`S`$ let $`\Pi=\ker K^\flat\cap\ker\alpha`$, the tangent planes of the $`S_t`$. By Lemma 3, $`\Pi`$ extends continuously to $`S`$ by $`\ker K^\flat\cap\ker\xi`$. In the Lorentzian plane $`\Pi^\perp\ni K`$ there is exactly one null vector $`L`$ with $`g(K,L)=1`$ that stays bounded at $`S`$ (the other solution off $`S`$ is $`2K/V^2-L`$). $`L`$ is continuous up to $`S`$ and across $`S`$. For $`\kappa_1\ne0`$ put $`v=x+\epsilon\kappa\int dr/P`$, $`\epsilon=\pm1`$. The metric is $`\kappa^{-2}P\,dv^2-2\epsilon\kappa^{-1}dv\,dr+r^2\Omega`$. The two null vectors with $`g(K,\cdot)=1`$ orthogonal to the spheres are $`-\epsilon\kappa\partial_r`$ for the two signs, each in its own coordinates $`(v,r)`$, and their sum is $`2K/V^2`$. Exactly one is bounded as a field in $`M`$. Choose $`\epsilon`$ so that $`L=-\epsilon\kappa\partial_r`$. In the Nariai case put $`s=-\epsilon V`$, $`v=x-\epsilon/V`$, then $`g=s^2dv^2+2dv\,ds+\gamma_0`$ and $`L=\partial_s`$. Now $`dv(K)=1`$, $`dv(L)=0`$, $`dv(\Pi)=0`$, $`dr(K)=0`$, $`dr(\Pi)=0`$, $`dr(L)=-\epsilon\kappa`$, and $`dy(K)=dy(L)=0`$ while $`dy`$ on $`\Pi`$ is an isometry up to the factor $`r`$. Since $`K,L,\Pi`$ extend continuously to $`S`$, the functions $`v`$ and $`r`$ have differentials that are continuous up to $`H`$, and the same holds for $`y`$ once its restriction to the spheres is controlled.

For this let $`y'`$ be the coordinates of Lemma 4(d) and $`\varphi_t`$ the map $`y|_{S_t}`$, an isometry from $`\gamma_t`$ to $`r^2\Omega`$. Let $`f`$ be a first spherical harmonic of $`\Omega`$. Then $`F_t=f\circ\varphi_t`$ solves $`\Delta_{\gamma_t}F_t=-\frac m{r^2}F_t`$ weakly, and $`|F_t|\le|f|_\infty`$. In the coordinates $`y'`$ this is an elliptic equation in divergence form whose coefficients converge in $`C^1`$ as $`t\to-\infty`$. So $`F_t`$ is bounded in $`W^{2,p}`$ for every $`p\lt \infty`$ and precompact in $`C^1`$. The first spherical harmonics are the coordinates of $`S^m\subset\mathbb R^{m+1}`$, so $`\{\varphi_t\}`$ is precompact in $`C^1`$. The function $`y`$ is constant along $`\partial_t`$. Modulo $`K`$ we have $`\partial_t=w^{-1}n=w^{-1}(n-se_1)=-sw^{-1}VL`$, because $`-s(n-se_1)/V`$ is null, orthogonal to $`\Pi`$, bounded, and has product $`1`$ with $`K`$. So the $`y'`$ coordinates of the integral curves of $`\partial_t`$ move with speed $`O(e^t)`$, and the $`\varphi_t`$ converge uniformly as $`t\to-\infty`$. With the precompactness they converge in $`C^1`$.

So $`(v,r,y)`$ is a $`C^1`$ chart up to and including $`H`$ near $`S`$. It is an isometry onto its image in the model, and by Lemma 0 it is $`C^3`$ up to $`H`$.

*Across $`H`$.* Mark the two sides by $`\pm`$. On $`H`$, $`dv_\pm`$ are both given by $`K\mapsto1`$, $`L\mapsto0`$, $`\Pi\mapsto0`$. So $`v_+-v_-`$ is constant on $`H`$, and it can be made $`0`$ by a translation of $`x`$. The maps $`y_\pm`$ restricted to $`S`$ are isometries onto $`S^m`$ up to the factor $`r_0`$, so a rotation makes them equal. Let $`S'=\{v=0\}\cap H`$. It is a $`C^3`$ section with tangent planes $`\Pi`$. The form $`\chi(Z,Z')=g(\nabla_ZZ',L)`$ on $`S'`$ is computed from the first derivatives of the $`C^2`$ metric, so it is the same from both sides. In the model coordinates $`g(\nabla_ZZ',\partial_r)=-r_0\Omega(Z,Z')`$, so $`\chi=\epsilon\kappa r_0\Omega`$ for $`\kappa_1\ne0`$, and $`\chi=0`$ for Nariai. So both sides are Nariai, or $`\epsilon\kappa`$ agrees on the two sides. In the second case $`dr(L)=-\epsilon\kappa`$ is the same from both sides, $`r`$ is $`C^1`$ and strictly monotone across $`H`$, and one side is outer and the other inner. In both cases the differentials of the coordinates agree along $`H`$. The joint map is a $`C^1`$ isometry into the model, hence $`C^3`$ by Lemma 0.

*Division by $`\Gamma`$.* $`\Gamma`$ acts on the cover by isometries that preserve $`K`$, $`H`$ and $`V`$, and it maps the section $`S`$ (lifted) to itself. In the coordinates above such an isometry has the form $`(v,r,y)\mapsto(v+\tau,r,Oy)`$ with constants $`\tau`$, $`O\in O(m+1)`$, because it preserves $`K`$, $`L`$, $`\Pi`$, hence $`dv`$. $`\Gamma`$ is finite and $`\gamma\mapsto\tau`$ is a homomorphism to $`\mathbb R`$, so $`\tau=0`$. $`\square`$

---

## 6. The global theorem

Let $`D`$, $`H_1`$ be as in Theorem B. $`V^2`$ has no zero in the connected set $`D`$ and is positive near $`H_1`$, so $`V\gt 0`$ on $`D`$. Let $`I=(r_0,\infty)`$, $`(0,r_0)`$ or (Nariai, with $`V`$ in the place of $`r`$) $`(0,\infty)`$ be the range of $`r`$ in the region that Theorem A gives for the side of $`H_1`$ in $`D`$. On $`D`$ define the function $`r=(P|_I)^{-1}(\kappa^2V^2)`$. It is $`C^2`$, as $`P'\ne0`$ on $`I`$. Put $`\theta=K^\flat/V^2`$, a closed form on $`D`$.

**Step 1 (the collar is embedded).** The flow of $`K`$ is complete, and no orbit in $`H_1`$ is closed. So Theorem A gives a $`K`$-equivariant local isometry $`F:\mathbb R\times I_1\times S\to D`$, where $`I_1\subset I`$ is the part near $`r_0`$ (near $`0`$ for Nariai). *$`F`$ is injective.* Lift to $`\tilde F`$ on $`\mathbb R\times I_1\times S^m`$. For fixed $`r`$ the source $`\mathbb R\times S^m`$ is complete and simply connected, and $`\tilde F`$ is a local isometry onto an open part of a leaf of $`\{V=\mathrm{const}\}`$, so it is a universal covering of its image. If $`\tilde F(x,r,y)=\tilde F(x',r,y')`$, there is a deck transformation $`\delta`$ that maps one point to the other. It preserves $`K`$, so $`\delta(x,y)=(x+\tau,Oy)`$ with constant $`\tau`$, $`O`$. Following integral curves of $`\nabla V`$ we get $`\tilde F(x+\tau,r,Oy)=\tilde F(x,r,y)`$ for all $`r\in I_1`$. In the coordinate $`v`$ of Theorem A let $`r\to r_0`$ with $`v`$ fixed. The limits are points of $`H_1`$ and we get that $`(v+\tau,[Oy])`$ and $`(v,[y])`$ are the same point of $`H_1`$. Since $`\mathbb R\times S\to H_1`$ is injective by the definition of a section, $`\tau=0`$ and $`[Oy]=[y]`$. $`\square`$

Let $`U=F(\mathbb R\times I_c\times S)`$, where $`I_c`$ is the part of $`I`$ between $`r_0`$ and $`c`$ (Nariai: $`(0,c)`$), and $`\Sigma=F(\{r=c\})\cong\mathbb R\times S`$ with $`c`$ inside $`I_1`$.

**Step 2 ($`\Sigma`$ is closed in $`D`$, and $`\partial U=\Sigma`$ in $`D`$).** Let $`z\in D`$ be a limit of $`p_j=F(x_j,r_j,y_j)`$, $`r_j\in I_c\cup\{c\}`$, $`r_j\to r_*`$. If $`V(p_j)\to0`$, then $`V(z)=0`$, which is excluded. So $`r_*\in I_c\cup\{c\}`$. By continuity $`|\nabla V|^2(z)=-w_*^2V(z)^2\lt 0`$, where $`w_*`$ is the model value. So $`z`$ has a neighbourhood $`W\cong(-\delta,\delta)\times B`$ in which the levels of $`V`$ are the connected slices and the curves $`(-\delta,\delta)\times\{b\}`$ are integral curves of $`\nabla V`$. The level of $`V`$ through $`p_j`$ in $`F(\mathbb R\times\{r_j\}\times S)`$ is complete in its induced metric and open in the level set $`\{V=V(p_j)\}`$. So for large $`j`$ it contains the slice of $`W`$ through $`p_j`$ within a fixed small radius, in particular the point on the integral curve through $`z`$. Moving along this curve by the small amount $`V(z)-V(p_j)`$ stays in the image of $`F`$. So $`z\in U\cup\Sigma`$. $`\square`$

After a change of time orientation we may assume that $`V`$ increases to the future on $`U`$ (this is a choice of orientation only, and we call $`H_1`$ then of *past type*, as $`D`$ lies to the future of $`H_1`$). By Step 2, $`D=U\sqcup\Sigma\sqcup U'`$ with $`U'`$ open. A future directed causal curve that meets $`\Sigma`$ passes from $`U`$ to $`U'`$. So a past directed causal curve from a point of $`\Sigma`$ enters $`U`$ and stays there, and $`\Sigma`$ is acausal. It is a closed spacelike $`C^2`$ hypersurface.

**Step 3 (the metric is exact on the domain of dependence).** Let $`w_m(V)`$, $`\mathcal H(V,dV,K^\flat,g)`$ and $`\mathcal R(V,dV,K^\flat,g)`$ be the expressions in the model for $`w`$, for $`\nabla^2V`$ and for the curvature tensor. In the model the curvature is a combination of products of the projections to $`K`$, to $`\nabla V`$ and to the spheres, with coefficients that depend on $`r`$ only. So these expressions are smooth in $`V\gt 0`$ and polynomial in $`dV,K^\flat,g`$. On $`D`$ define

```math
a_1=|\nabla V|^2+V^2w_m(V)^2,\quad a_2=\nabla^2V-\mathcal H,\quad a_3=\mathrm{Riem}-\mathcal R .
```

They are continuous and vanish on $`U\cup\Sigma`$. On every compact subset of $`D`$:

(α) $`|a_2|\le C(|a_1|+|a_3|)`$. Indeed $`\nabla^2V(A,B)=-V\,g(R(e_1,A)B,e_1)`$ for $`A,B\perp K`$, $`\nabla^2V(K,A)=0`$ and $`\nabla^2V(K,K)=-(\nabla_KK)V=V|\nabla V|^2`$, and the same relations hold in the model.

(β) $`|\nabla a_1|\le C(|a_1|+|a_3|)`$. Indeed $`\nabla a_1=2\nabla^2V(\nabla V,\cdot)+(V^2w_m^2)'dV`$, and the same expression is $`0`$ in the model. An algebraic expression in $`V,dV,K^\flat,g`$ that vanishes for all data with $`g(K,K)=V^2`$, $`g(K,\nabla V)=0`$, $`|\nabla V|^2=-V^2w_m^2`$ is $`O(|a_1|)`$ for data with $`g(K,K)=V^2`$, $`g(K,\nabla V)=0`$. All data of the first kind at a point are linearly isometric to data of the model.

(γ) Work in $`C^3`$ coordinates, fix the indices $`c,d`$ and consider $`F_{ab}=(a_3)_{abcd}`$ as a two-form. Then $`|dF|+|\mathrm{div}F|\le C(|a_1|+|a_3|)`$ in the sense of distributions. Indeed the second Bianchi identity and $`\nabla^aR_{abcd}=\nabla_cR_{bd}-\nabla_dR_{bc}=0`$ hold in the sense of distributions for a $`C^2`$ Einstein metric. To see this, mollify $`g`$. For the smooth metrics $`g_\epsilon`$ both identities hold. $`\mathrm{Riem}(g_\epsilon)`$ and $`\mathrm{Ric}(g_\epsilon)`$ converge locally uniformly and the connections converge in $`C^0`$, so all terms converge as distributions, and $`\nabla\mathrm{Ric}(g_\epsilon)\to\nabla g=0`$. Passing from covariant derivatives of the four-tensor to $`dF`$ and $`\mathrm{div}F`$ for fixed $`c,d`$ adds terms $`\Gamma*a_3`$, which are $`O(|a_3|)`$. Furthermore $`\nabla K^\flat`$ is algebraic, $`\nabla_\mu K_\nu=V^{-1}(\partial_\mu V\,K_\nu-\partial_\nu V\,K_\mu)`$, and $`\nabla dV=\mathcal H+a_2`$. $`V`$ is $`C^2`$ and $`dV`$, $`K^\flat`$, $`g`$ are $`C^1`$, so $`\mathcal R`$ is $`C^1`$ and the chain rule applies. So $`\nabla\mathcal R`$ is an algebraic expression $`\mathcal T(V,dV,K^\flat,g)`$ plus $`O(|a_2|)`$. In the model $`a_2=0`$ and $`\mathcal T=\nabla\mathrm{Riem}`$, so the antisymmetrisation of $`\mathcal T`$ over the derivative and the first pair, and its contraction with the first index, vanish for all data of the model. By the principle in (β) both are $`O(|a_1|)`$ on $`D`$, and (α) bounds $`|a_2|`$.

*Energy.* Let $`\hat\delta`$ be an auxiliary $`C^1`$ Riemannian metric, used to sum over $`c,d`$, and $`T_{ab}=\sum\bigl(F_{ae}F_b{}^e-\frac14g_{ab}|F|^2\bigr)`$, the sum of Maxwell tensors. In every dimension $`T(Z,Z')\ge0`$ for future causal $`Z,Z'`$, and $`T(\hat n,\hat n)\ge c|a_3|^2`$ for a unit timelike field $`\hat n`$. By (γ) and mollification (the system $`dF`$, $`\mathrm{div}F`$ is of first order with $`C^1`$ coefficients, so by the commutator estimate in the proof of Lemma 6 the mollified $`F_\epsilon`$ satisfy the same bounds up to an error that tends to $`0`$ uniformly) the current $`j^a=-T^a{}_b\hat n^b+a_1^2\hat n^a`$ satisfies $`|\mathrm{div}\,j|\le C(|a_1|^2+|a_3|^2)`$ on compact sets. Let $`p`$ be an interior point of $`D^+(\Sigma)`$. Then $`\mathcal K=J^-(p)\cap J^+(\Sigma)`$ is compact. Let $`\tau`$ be a $`C^1`$ time function on $`D`$ with timelike gradient. Apply the divergence theorem on $`\mathcal K\cap\{\tau\le s\}`$. The flux through $`\Sigma`$ vanishes, and the flux through the achronal Lipschitz boundary of $`J^-(p)`$ has the good sign, because $`j`$ is future causal. So $`e(s)=\int_{\mathcal K\cap\{\tau=s\}}(|a_1|^2+|a_3|^2)`$ satisfies $`e(s)\le C\int_{-\infty}^se`$, and $`e=0`$ by Gronwall. So $`a_1=a_2=a_3=0`$ on the interior of $`D^+(\Sigma)`$. $`\square`$

**Step 4 ($`\Sigma`$ is a Cauchy surface of $`D`$).** We use the following facts for $`C^2`$ metrics from Chruściel, *Elements of causality theory*. (F1) [Prop. 2.9.7] If $`p\in D^+(\Sigma)`$ then $`I^-(p)\cap J^+(\Sigma)\subset D^+(\Sigma)`$. (F2) [Thm. 2.9.13] For $`\Sigma`$ acausal and spacelike, a point $`p`$ in the future of $`\Sigma`$ lies in the interior of $`D^+(\Sigma)`$ if and only if $`J^-(p)\cap\Sigma`$ is nonempty and compact. (F3) [Cor. 2.8.4] In a globally hyperbolic spacetime $`J^-(p)=\overline{I^-(p)}`$.

Let $`\mathring D^+`$ be the interior of $`D^+(\Sigma)`$ in $`I^+(\Sigma)`$. On it $`w=w_m(V)\gt 0`$ by Step 3, so $`\nabla V`$ is timelike and $`V`$ increases to the future. The integral curves of $`\nabla V`$ run back to $`\Sigma`$ and define a continuous projection $`\pi:\mathring D^+\to\Sigma`$. Let $`x`$ be the coordinate on $`\Sigma\cong\mathbb R\times S`$. As $`\theta(\nabla V)=0`$ and $`d\theta=0`$, $`\theta=d(x\circ\pi)`$. Write $`x`$ for $`x\circ\pi`$.

*Bounded displacement.* For a causal vector $`Z`$, (1.2) gives $`|\theta(Z)|\le|g(n,Z)|/V`$, and $`|dV(Z)|=wV|g(n,Z)|`$. If a causal curve runs from $`\Sigma`$ to a point of $`\mathring D^+`$, all its points after the first lie in $`\mathring D^+`$ by (F2). So along every such curve, and along every causal curve in $`\mathring D^+`$, the total variation of $`x`$ is at most

```math
X_0:=\int\frac{dV}{w_mV^2}=\kappa\int\frac{dr}{P(r)}\quad\text{over the part of } I \text{ beyond } c .
```

This is finite: $`P\sim r^2/(m+1)`$ as $`r\to\infty`$ and $`P\sim\mathcal Mr^{1-m}`$ as $`r\to0`$. For Nariai $`X_0=1/c`$.

*No boundary.* $`O=U\cup\Sigma\cup\mathring D^+`$ is open. To see this near $`z_0\in\Sigma`$, let $`p_i\to z_0`$, $`p_i\in U'`$. If $`J^-(p_i)\cap\Sigma`$ were not contained in a given small compact neighbourhood $`W`$ of $`z_0`$ for large $`i`$, causal curves from $`\Sigma\setminus W`$ to $`p_i`$ would enter $`W`$ at points $`e_i\in U'\cup\Sigma`$ with a limit $`e\in\partial W`$. The causal relation is closed in a globally hyperbolic spacetime, so $`e\in J^-(z_0)\setminus\{z_0\}\subset U`$. This is impossible, because $`U`$ is open and disjoint from $`U'\cup\Sigma`$. So $`J^-(p_i)\cap\Sigma`$ is compact. It is nonempty for $`p_i`$ near $`z_0`$. By (F2) $`p_i\in\mathring D^+`$. Suppose $`O\ne D`$. Then there is $`z\in D\cap\partial O`$. By Step 2, $`z\in U'`$ and $`z=\lim p_j`$ with $`p_j\in\mathring D^+`$. Let $`b\in I^-(z)\cap U'`$. For large $`j`$, $`p_j\in I^+(b)`$. A past inextendible timelike curve from $`p_j`$ through $`b`$ meets $`\Sigma`$. The intersection point lies to the past of $`b`$, because otherwise $`b\in U`$. So $`b\in I^+(\Sigma)`$, and $`b\in D^+(\Sigma)`$ by (F1). The set $`I^-(z)\cap U'`$ is open, so it lies in $`\mathring D^+`$. Choose $`b_i\in I^-(z)\cap U'`$ on a timelike curve that increases to $`z`$. Every $`a\in I^-(z)\cap\Sigma`$ satisfies $`a\ll b_i`$ for large $`i`$, so $`|x(a)-x(b_1)|\le|x(a)-x(b_i)|+|x(b_i)-x(b_1)|\le2X_0`$. So $`I^-(z)\cap\Sigma`$ is nonempty and contained in the compact set $`C=\{|x-x(b_1)|\le2X_0\}\subset\Sigma`$. If $`a\in J^-(z)\cap\Sigma`$ is not in $`I^-(z)`$, it is joined to $`z`$ by a null geodesic. This is not orthogonal to the spacelike $`\Sigma`$, so a variation with the first endpoint moving in $`\Sigma`$ makes it timelike, and $`a`$ is a limit of points of $`I^-(z)\cap\Sigma`$. So $`J^-(z)\cap\Sigma\subset C`$. By (F3) it is closed, so it is compact. By (F2), $`z\in\mathring D^+\subset O`$, a contradiction. So $`D=O`$. $`\square`$

**Step 5 (Part 1).** On $`D=U\cup\Sigma\cup\mathring D^+`$ the defects vanish. $`\pi`$ extends to $`D`$ (on $`U`$ follow $`\nabla V`$ to the future). Define $`\Upsilon:D\to\mathbb R\times I\times S`$, $`\Upsilon(p)=(x(\pi p),r(p),y(\pi p))`$. By $`a_1=0`$, $`g=V^2\theta^2-dV^2/(w_mV)^2+\hat g`$ with $`\hat g`$ the metric of the spheres, and $`a_2=0`$ determines $`L_{\nabla V}\hat g`$ as in the model. So $`\hat g=r^2\pi^*\Omega`$ and $`\Upsilon`$ is a local isometry into the exact region. It is injective, since $`V`$ is strictly monotone on the integral curves of $`\nabla V`$ and each curve meets $`\Sigma`$ once. It is $`K`$-equivariant, and $`\Upsilon(U)`$ is the full collar. This is Part 1.

**Step 6 (Parts 2 and 3).** Let $`H_2`$ be any end of $`D`$, with its collar $`U_2=F_2(\mathbb R\times I'\times S_2)`$ and slices $`\Sigma^2_v=\{V=v\}\cap U_2`$ for small $`v`$, by Theorem A and Step 1. $`V\to0`$ at $`H_2`$. In the exact region a level $`\{V=v\}`$ is one connected slice, and for $`v\lt V_0`$ this slice is $`\Sigma^1_v\subset U`$. So $`\Sigma^2_v\subset\Sigma^1_v`$. Both are connected manifolds of the same dimension, and $`\Sigma_v^2`$ is complete, so it is open and closed in $`\Sigma^1_v`$. Hence $`\Sigma^2_v=\Sigma^1_v`$ for small $`v`$, and the collars coincide.

In the collar let $`T_i`$ be a transversal through a section of $`H_i`$ with the coordinate $`\rho`$ of Lemma 3, so $`K^\flat(\partial_\rho)\to b\gt 0`$. Then $`\theta(\partial_\rho)=K^\flat(\partial_\rho)/V^2=\frac1{b\rho^2}(1+o(1))`$. So on $`T_i\cap D`$, $`x\to-\infty`$ if $`D`$ is on the side $`\rho\gt 0`$ and $`x\to+\infty`$ if it is on the side $`\rho\lt 0`$. Since $`V`$ increases to the future in the common collar, $`D`$ lies to the future of both horizons. The null vector $`L`$ of Lemma 2 points to the side $`\rho\gt 0`$, as $`K^\flat(L)=1`$. If $`K`$ is future directed on $`H_i`$, $`L`$ is past directed (two future null vectors have a nonpositive product), so $`D`$ is on the side $`\rho\lt 0`$ and $`x\to+\infty`$ at $`H_i`$. If $`K`$ is past directed on $`H_i`$, $`x\to-\infty`$ at $`H_i`$.

Suppose that $`H_1`$ and $`H_2`$ belong to the same end, say $`x\to+\infty`$. The coordinate $`v=x+\epsilon\kappa\int dr/P`$ that stays finite at the horizon has the same sign $`\epsilon`$ for both. By Theorem A the curve $`r\mapsto(v,r,y)`$, $`r\to r_0`$ with $`v,y`$ fixed, converges in $`M`$ to the point $`(v,y)`$ of $`H_1`$ and also to the point $`(v,y)`$ of $`H_2`$. $`M`$ is Hausdorff, so the two points agree for all $`(v,y)`$, and $`H_1=H_2`$. So each of the two ends carries at most one horizon, and if there are two, $`K`$ is future directed on the one at $`x\to+\infty`$ and past directed on the one at $`x\to-\infty`$. Reversing the time orientation exchanges the two words. $`\blacksquare`$

## 7. What is used and what is not claimed

- The proof uses $`C^2`$ twice in an essential way: bounded curvature gives $`|Dw|=O(V)`$, and $`\alpha\in C^1`$ gives $`w\to1`$, $`k\to0`$. We do not claim that $`C^2`$ is optimal.
- For $`d\gt 4`$ the assumption of constant curvature of $`S`$ is part of the question. Other Einstein sections are not treated.
- Theorem B assumes global hyperbolicity (the example in Section 0 shows that connectedness alone is not enough), completeness of $`K`$, and that $`D`$ does not cross a horizon of $`K`$. If a region crosses horizons, the theorem applies to those of its parts between horizons that are themselves globally hyperbolic. We do not claim that all parts are.
- Nothing is said about $`\Lambda\le0`$, about charged or rotating horizons, or about non-degenerate multi-black holes, which do exist for $`\Lambda\gt 0`$.
