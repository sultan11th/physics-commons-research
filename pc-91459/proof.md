# The endpoint energy of a condensate interface at a hard wall: limit, universality and sign

## 0. Statement

Notation of the question. $`D=(0,L)\times(0,H)`$ with $`(\pi/L)^2+(\pi/H)^2\lt 1`$. $`S`$ is the positive solution of $`-\Delta S=S-S^3`$ with zero data. $`a(y)=S_x(0,y)`$. $`c_0=a'(0)`$, $`c_H=-a'(H)`$. $`(U,V)`$ is the layer pair, $`\ell=\lim(U(t)-t)`$. $`A=\frac{2\ell}{3}\int_0^Ha^{3/2}`$. $`B=\min_g Q(g)`$ with $`Q(g)=\frac12\int_D[|\nabla g|^2+(3S^2-1)g^2]`$ over $`g`$ with trace $`\ell\sqrt a`$ on $`x=0`$ and zero trace on the other sides. $`E(u,v)`$ is the energy of the question, $`E_K`$ its minimum, $`E_\infty=E(S,0)`$.

**Theorem.** There is one number $`\Xi`$ such that for every admissible rectangle

```math
\lim_{K\to\infty}\frac{E_K-E_\infty+K^{-1/4}A-K^{-1/2}B}{K^{-2/3}(c_0^{2/3}+c_H^{2/3})}=\Xi .
```

It is the infimum of the renormalised quarter-plane energy $`G`$ of section 4, which does not contain $`L`$, $`H`$ or $`K`$. Moreover $`\Xi\ge 0.0350\gt 0`$.

So the answer to the question is yes. Sections 1 to 8 prove existence and universality. Sections 9 to 11 prove the lower bound. The numbers in sections 10 and 11 are evaluated by `verify.py` in exact and interval arithmetic.

**Road map.** Each step uses only what is listed.

| Step | Statement | Uses |
|---|---|---|
| Lemmas 1, 2 | layer pair, minimality of $`J`$, slice Hardy constant $`\theta\lt 1`$ | (2.1) |
| Lemma 3 | $`S`$, $`a`$, $`Z`$ near the wall and the corners | equation of $`S`$ |
| Lemma 4 | the quarter-plane energy is well defined | Lemmas 1, 2 |
| Lemma 5 | $`E(\text{base})=E_\infty-\delta A+\delta^2B+\delta^{8/3}(c_0^{2/3}+c_H^{2/3})(G(T)+o(1))`$ | Lemmas 1, 3 |
| Lemma 6 | the residual is $`\alpha^2R_T`$ at each end, up to small errors | Lemmas 1, 3 |
| Lemma 7 | the remaining form is coercive uniformly in $`K`$ | (2.2), Lemmas 2, 3 |
| Lemma 8 | perturbations of bounded support suffice | Lemma 4 |
| Section 8 | upper bound by insertion, lower bound by blow-up | Lemmas 4 to 8 |
| Sections 9 to 11 | $`\Xi\ge\inf F_N-\tau_N\ge0.0350`$ | Lemma 1, (2.1), certificate |

**Conventions.** $`\delta=K^{-1/4}`$ and $`\rho=\delta^{1/2}`$. $`C,\kappa\gt 0`$ are constants that depend only on the rectangle and on fixed cutoffs, and may change from line to line. $`\varepsilon_\delta`$ is a quantity that tends to $`0`$ with $`\delta`$. $`d=\min(y,H-y)`$. A *Gaussian weight* is a function $`\Gamma(t)\le Ce^{-\kappa t^2}`$ on $`t\ge0`$. $`\chi:[0,\infty)\to[0,1]`$ is smooth and nondecreasing with $`\chi=0`$ on $`[0,1]`$ and $`\chi=1`$ on $`[2,\infty)`$. $`\eta(x)=1-\chi(x/\rho)`$, so $`\eta=1`$ for $`x\le\rho`$ and $`\eta=0`$ for $`x\ge2\rho`$.

An *admissible perturbation* on $`D`$ is a pair $`\xi=(\varphi,\psi)\in H^1(D)^2`$ with zero traces on $`x=L`$, $`y=0`$, $`y=H`$ and equal traces on $`x=0`$. We always write

```math
p=\tfrac12(\varphi+\psi),\qquad q=\tfrac12(\varphi-\psi),\qquad \varphi=p+q,\quad\psi=p-q .
```

So $`q=0`$ on $`x=0`$, and $`|\nabla\varphi|^2+|\nabla\psi|^2=2|\nabla p|^2+2|\nabla q|^2`$.

The solution $`S`$ is unique, so $`S(x,H-y)=S(x,y)`$ and $`c_0=c_H=:c`$. We work near the end $`y=0`$. The end $`y=H`$ is the same after $`y\mapsto H-y`$.

## 1. The layer

**Lemma 1.** (a) $`U,V\gt 0`$, $`U''\gt 0`$, $`V''\gt 0`$, $`U'\gt 0\gt V'`$, $`U'(0)+V'(0)=0`$. (b) $`g(t):=U(t)-t-\ell`$ is positive, decreasing and convex on $`[0,\infty)`$. (c) $`g,g',V,V'`$ are bounded by Gaussian weights. (d) For $`P,R\in H^1_{loc}[0,\infty)`$ with $`P(0)=R(0)`$ put

```math
J(P,R)=\tfrac12\int_0^\infty[(P'-1)^2+R'^2+P^2R^2]\,dt-P(0).
```

Then $`J(P,R)\ge J(U,V)=-\tfrac{2\ell}{3}`$, and $`\ell\gt 0`$.

*Proof.* (a) $`U,V`$ are positive, so $`U''=UV^2\gt 0`$ and $`V''=VU^2\gt 0`$. Since $`V(+\infty)=0`$ and $`V`$ is convex, $`V'\lt 0`$ and $`V'(+\infty)=0`$. Then $`U'(t)=-V'(-t)\gt 0`$, and $`t=0`$ gives the last relation. (b) $`g''=U''\gt 0`$ and $`g'=U'-1\to0`$, so $`g'\lt 0`$. Also $`g\to0`$, so $`g\gt 0`$. (c) First $`\ell`$ is finite by hypothesis. $`U`$ is bounded below by a linear function with slope one, so $`U\ge t/2`$ for $`t\ge t_0`$. For $`t\ge s\ge t_0`$ we have $`V''\ge(s^2/4)V`$ and $`V`$ is bounded and tends to $`0`$, so comparison gives $`V(t)\le V(s)e^{-s(t-s)/2}`$. Take $`s=t/2`$. This gives $`V(t)\le V(0)e^{-t^2/8}`$ for $`t\ge2t_0`$. As $`U\le t+U(0)`$ (because $`U'\lt 1`$), $`V'=-\int_t^\infty VU^2`$, $`g'=-\int_t^\infty UV^2`$ and $`g=-\int_t^\infty g'`$ are Gaussian too.

(d) We may assume $`J(P,R)\lt \infty`$. Put $`\varphi=P-U`$, $`\psi=R-V`$. Then $`\varphi',\psi'\in L^2`$, so $`|\varphi|+|\psi|\le C(1+\sqrt t)`$. The identity (2.1) below gives

```math
J(P,R)-J(U,V)=\mathcal L+\int_0^\infty[p'^2+q'^2+UV(p^2-q^2)+\tfrac12(V\varphi+U\psi+\varphi\psi)^2]\,dt ,
```

```math
\mathcal L=\int_0^\infty[(U'-1)\varphi'+V'\psi'+UV^2\varphi+U^2V\psi]\,dt-\varphi(0).
```

Integrating by parts, the terms at infinity vanish by (c), and $`\mathcal L=-(U'(0)-1)\varphi(0)-V'(0)\varphi(0)-\varphi(0)=0`$. Lemma 2 gives $`\int UVq^2\le\int q'^2`$. (Lemma 2 uses only (a) to (c).) Hence $`J(P,R)\ge J(U,V)`$.

The quantity $`U'^2+V'^2-U^2V^2`$ is constant, and equals $`1`$ by its limit at infinity. Put $`W=\frac12\int_0^\infty U^2V^2\gt 0`$. Then
$`J(U,V)=\int_0^\infty(1-U'+U^2V^2)dt-U(0)=(U(0)-\ell)+2W-U(0)=2W-\ell`$.
Replace $`(U,V)`$ by $`\lambda^{-1}(U,V)(\lambda t)`$, $`\lambda\gt 0`$. The value of $`J`$ is $`(J(U,V)-W)/\lambda+W/\lambda^5`$. It is minimal at $`\lambda=1`$, so $`J(U,V)=-4W`$. The two formulas give $`\ell=6W\gt 0`$ and $`J(U,V)=-2\ell/3`$. ∎

**Lemma 2.** There is $`\theta\lt 1`$ such that for every $`T\in(0,\infty]`$ and every $`q\in H^1_{loc}[0,T)`$ with $`q(0)=0`$,
$`\int_0^TUVq^2\,dt\le\theta\int_0^Tq'^2\,dt`$. If $`\Gamma`$ is a Gaussian weight, then $`\int_0^T\Gamma q^2\le C\int_0^Tq'^2`$.

*Proof.* From $`q(t)^2\le t\int_0^tq'^2`$ we get the second claim, and we get that $`\theta:=\sup\{\int_0^\infty UVq^2:q(0)=0,\int_0^\infty q'^2=1\}`$ is finite. The same bound and local compactness show that $`q\mapsto\int UVq^2`$ is weakly continuous on bounded sets of this space, so the supremum is attained, and we may take the maximiser $`q\ge0`$. It satisfies $`-\theta q''=UVq`$. Then $`q'\ge0`$: $`q`$ is concave and nonnegative on the half line. Also $`q\gt 0`$ for $`t\gt 0`$, and since $`q'\in L^2`$ is monotone, $`q'(\infty)=0`$. So $`q'(t)=\theta^{-1}\int_t^\infty UVq`$ is Gaussian and $`q(\infty)\in(0,\infty)`$. The function $`w=U-V`$ satisfies $`w(0)=0`$, $`w\gt 0`$ for $`t\gt 0`$, $`w''=UV^2-VU^2=-UVw`$ and $`w'(\infty)=1`$. Therefore

```math
(\theta^{-1}-1)\int_0^\infty UVqw=\int_0^\infty(qw''-q''w)=\lim_{T\to\infty}(qw'-q'w)(T)=q(\infty)\gt 0 .
```

Hence $`\theta\lt 1`$. For finite $`T`$ extend $`q`$ by the constant $`q(T)`$. ∎

## 2. Two exact identities

For real $`u,v,p,q`$, $`\varphi=p+q`$, $`\psi=p-q`$:

```math
\tfrac12(u+\varphi)^2(v+\psi)^2-\tfrac12u^2v^2-uv^2\varphi-u^2v\psi=uv(p^2-q^2)+\tfrac12(v\varphi+u\psi+\varphi\psi)^2 . \tag{2.1}
```

Let $`F(u,v)=-\frac12(u^2+v^2)+\frac14(u^4+v^4)+\frac K2u^2v^2`$, $`\varrho=u^2+v^2`$, $`\varrho'=(u+\varphi)^2+(v+\psi)^2`$. Then

```math
F(u+\varphi,v+\psi)-F(u,v)-F_u\varphi-F_v\psi=(\varrho-1)(p^2+q^2)+(K-1)uv(p^2-q^2)+\tfrac14(\varrho'-\varrho)^2+\tfrac{K-1}2(v\varphi+u\psi+\varphi\psi)^2 . \tag{2.2}
```

Both are polynomial identities. They follow by writing $`F=\frac14\varrho^2-\frac12\varrho+\frac{K-1}2u^2v^2`$ and expanding, and `verify.py` expands them symbolically. The idea of splitting the perturbation this way is not new. It is in the proof of Theorem 4 of arXiv 2110.00422 for the one-dimensional problem.

## 3. The outer fields

**Lemma 3.** (a) $`S`$ is smooth on $`\overline D`$, $`\kappa d\le a\le Cd`$, $`a`$ is smooth, and $`|S(x,y)-a(y)x|\le Cd\,x^3`$. Near $`y=0`$, $`a(y)=cy(1+O(y^2))`$, with $`a'(y)=c+O(y^2)`$.
(b) $`Q(\phi)\ge\kappa\|\phi\|_{H^1}^2`$ on $`H^1_0(D)`$, and $`\int_D[|\nabla\phi|^2+(S^2-1)\phi^2]\ge0`$ there. For $`\phi\in H_0^1(D)`$, $`E(\phi,0)\ge E_\infty+\frac14\int_D(\phi^2-S^2)^2`$. So a nonnegative $`\phi\in H^1_0(D)`$ with $`E(\phi,0)\le E_\infty`$ equals $`S`$, and $`S`$ is the only positive solution.
(c) $`B`$ has a unique minimiser $`Z\ge0`$. With $`R=|(x,y)|`$ and $`Z_0=\ell\sqrt c\,\sqrt{R-x}`$, near $`(0,0)`$ we have $`Z=Z_0+z`$, where $`z`$ is $`C^1`$ up to the boundary and vanishes on $`y=0`$. The same holds at $`(0,H)`$. Away from these two corners $`Z`$ is $`C^1`$ up to the boundary.
(d) $`|\nabla Z(x,y)|\le Cd^{-1/2}`$, $`|Z(x,y)-\ell\sqrt{a(y)}|\le Cx\,d^{-1/2}`$, and $`Z(x,y)\le\ell\sqrt{a(y)}+Cx`$.
(e) If $`\phi\in H^1(D)`$ has zero trace on $`x=L`$, $`y=0`$, $`y=H`$, then
$`\int_D[\nabla Z\cdot\nabla\phi+(3S^2-1)Z\phi]=-\int_0^HZ_x(0,y)\phi(0,y)\,dy`$.

*Proof.* (a) Odd reflection across the sides extends $`S`$ to a solution of the same equation near $`\overline D`$, because the nonlinearity is odd. So $`S`$ is smooth. It is odd in $`x`$ about $`x=0`$, and odd in $`y`$ about $`y=0`$ and $`y=H`$. So $`a`$ is odd about both ends. The Hopf lemma gives $`a\gt 0`$ on $`(0,H)`$. At the corner, the first nonzero homogeneous part of the Taylor series of $`S`$ is harmonic and odd in both variables. Since $`S\gt 0`$ in $`D`$, it must be positive in the open quadrant, so it is a positive multiple of $`xy`$. So $`c\gt 0`$, and $`a\ge\kappa d`$. By Taylor's formula $`S-ax=\frac{x^3}2\int_0^1(1-s)^2S_{xxx}(sx,y)ds`$, and $`S_{xxx}`$ vanishes at $`y=0,H`$, so it is $`O(d)`$.
(b) For $`\phi\in C_c^\infty(D)`$, $`\int[|\nabla\phi|^2+(S^2-1)\phi^2]=\int S^2|\nabla(\phi/S)|^2\ge0`$. By density this holds on $`H_0^1(D)`$. Completing the square,

```math
E(\phi,0)=\tfrac12\int_D[|\nabla\phi|^2+(S^2-1)\phi^2]+\tfrac14\int_D(\phi^2-S^2)^2-\tfrac14\int_DS^4\ge\tfrac14\int_D(\phi^2-S^2)^2-\tfrac14\int_DS^4 .
```

Testing the equation of $`S`$ with $`S`$ gives $`E_\infty=-\frac14\int_DS^4`$, and this proves the inequality. If $`\phi\ge0`$ and $`E(\phi,0)\le E_\infty`$, then $`\phi^2=S^2`$ and $`\phi=S`$. If $`\tilde S`$ is another positive solution, the inequality with $`\phi=\tilde S`$ and the one with the roles exchanged give $`\tilde S^2=S^2`$.
The form $`2Q`$ exceeds the first form by $`\int2S^2\phi^2`$. If $`2Q`$ were not coercive there would be $`\phi_n`$ with $`\|\phi_n\|_{H^1}=1`$ and $`Q(\phi_n)\to0`$. A weak limit $`\phi`$ satisfies $`\int S^2\phi^2=0`$, so $`\phi=0`$ and $`\phi_n\to0`$ in $`L^2`$. Then $`Q(\phi_n)\to0`$ gives $`\nabla\phi_n\to0`$, a contradiction.
(c) $`Z_0`$ is harmonic, vanishes on $`y=0`$, has trace $`\ell\sqrt{cy}`$ on $`x=0`$ and is in $`H^1`$ near the corner. Let $`\zeta_0,\zeta_H`$ be smooth cutoffs equal to one near the two corners, with small supports. The function $`b=\ell\sqrt a-\ell\sqrt{c}\,(\zeta_0(0,y)\sqrt y+\zeta_H(0,y)\sqrt{H-y})`$ is of the form $`d^{5/2}\cdot`$smooth near each end by (a), so $`b\in C^2[0,H]`$ with $`b(0)=b(H)=0`$. Let $`e(x)`$ be a cutoff that is one near $`0`$ and zero near $`L`$. The function $`\zeta_0Z_0+\zeta_HZ_{0,H}+b(y)e(x)`$ is an admissible competitor for $`B`$, and by (b) the minimiser $`Z`$ exists and is unique. The difference $`w`$ of $`Z`$ and this function lies in $`H_0^1(D)`$ and $`-\Delta w`$ lies in $`L^s(D)`$ for every finite $`s`$, since $`Z\in H^1\subset L^s`$ and the cutoff terms are bounded. Odd reflection across the sides and local regularity give $`w\in W^{2,s}`$, so $`w\in C^1(\overline D)`$. This proves the regularity. $`|Z|`$ is a competitor with the same value, so $`Z=|Z|\ge0`$.
(d) $`|\nabla Z_0|=\ell\sqrt c\,(2R)^{-1/2}`$ and $`R\ge d`$. This gives the first bound, and integration in $`x`$ the second. Further $`R-x\le y`$, so $`Z_0(x,y)\le Z_0(0,y)`$, and the $`C^1`$ part changes by at most $`Cx`$. Away from the corners the third bound is the $`C^1`$ bound.
(e) Near the corner use polar coordinates with $`\phi=0`$ on $`y=0`$. For almost every $`R`$, $`\phi(0,R)^2\le\frac\pi2\int_0^{\pi/2}\phi_\vartheta^2d\vartheta`$, so

```math
\int_0^{R_0}\frac{\phi(0,R)^2}{R}dR\le\frac\pi2\int_{\{R\lt R_0\}}|\nabla\phi|^2 . \tag{3.1}
```

Hence $`\int d^{-1/2}|\phi(0,y)|dy\le C\|\phi\|_{H^1}`$ and both sides of (e) are continuous in $`\phi\in H^1`$. Bounded functions that vanish near the two corners are dense in the class (truncate, then use logarithmic cutoffs, since points have zero capacity in the plane). For these (e) is Green's formula. ∎

## 4. The quarter-plane energy and the number $`\Xi`$

Let $`\Pi=\{X\gt 0,Y\gt 0\}`$, now $`R=|(X,Y)|`$, $`Z^*=\ell\sqrt{R-X}`$. $`Z^*`$ is harmonic, vanishes on $`Y=0`$, equals $`\ell\sqrt Y`$ on $`X=0`$, and

```math
Z^*_X=-\frac{\ell\sqrt{R-X}}{2R},\qquad Z^*_Y=\frac{\ell\sqrt{R+X}}{2R},\qquad Z^*_X(0,Y)=-\frac{\ell}{2\sqrt Y},\qquad |\nabla Z^*|^2=\frac{\ell^2}{2R}. \tag{4.1}
```

Base pair, with $`t=X\sqrt Y`$:

```math
k_T=(\chi(R)-1)Z^*+\chi(Y)\sqrt Y\,g(t),\quad h_T=Z^*+k_T,\quad u_T=XY+h_T,\quad v_T=\chi(Y)\sqrt Y\,V(t).
```

On $`X=0`$ both $`u_T`$ and $`v_T`$ equal $`\chi(Y)\sqrt Y\,U(0)`$. Both vanish on $`Y=0`$, and $`u_T,v_T\ge0`$. As $`\chi(R)Z^*\le\ell\sqrt Y`$ and $`g\geq 0`$, we have $`u_T\le\sqrt Y\,U(t)`$ and so

```math
0\le u_Tv_T\le Y\,(UV)(X\sqrt Y). \tag{4.2}
```

$`\mathcal A`$ is the set of $`\xi=(\varphi,\psi)\in H^1(\Pi)^2`$ with bounded support, equal traces on $`X=0`$ and zero traces on $`Y=0`$. $`\mathcal X`$ is the set of $`\xi\in H^1_{loc}(\overline\Pi)^2`$ with the same trace conditions and finite

```math
\|\xi\|_T^2=\int_\Pi[|\nabla\varphi|^2+|\nabla\psi|^2+u_Tv_Tp^2].
```

Since $`\varphi=\psi=0`$ on $`Y=0`$, Hardy's inequality gives $`\int_\Pi(\varphi^2+\psi^2)Y^{-2}\le4\|\xi\|_T^2`$. Define

```math
G(T)=\int_0^\infty n_T(Y)dY,\quad n_T=\tfrac{2\ell}3Y^{3/2}-Yh_T(0,Y)+\int_0^\infty[\nabla Z^*\cdot\nabla k_T+\tfrac12|\nabla k_T|^2+\tfrac12|\nabla v_T|^2+\tfrac12u_T^2v_T^2]dX ,
```

```math
R_T(\xi)=\int_0^\infty\Big\{-(Y+Z^*_X(0,Y))\varphi(0,Y)+\int_0^\infty[\nabla k_T\cdot\nabla\varphi+\nabla v_T\cdot\nabla\psi+u_Tv_T^2\varphi+u_T^2v_T\psi]dX\Big\}dY ,
```

```math
\mathcal B_T(\xi)=\int_\Pi[|\nabla p|^2+|\nabla q|^2+u_Tv_T(p^2-q^2)],\qquad \mathcal N_T(\xi)=\tfrac12\int_\Pi(v_T\varphi+u_T\psi+\varphi\psi)^2 ,
```

```math
\Phi=R_T+\mathcal B_T+\mathcal N_T,\qquad\boxed{\ \Xi=G(T)+\inf_{\mathcal A}\Phi\ }.
```

Write $`R_T^{\lt M}`$ for the part of $`R_T`$ with $`Y\lt M`$.

**Lemma 4.** $`|n_T(Y)|\le CY^{-3/2}`$ for $`Y\ge2`$, so $`G(T)`$ is finite. For $`\xi\in\mathcal X`$, $`|R_T(\xi)|\le C\|\xi\|_T`$ and $`|R_T(\xi)-R_T^{\lt M}(\xi)|\le CM^{-1/4}\|\xi\|_T`$ for $`M\ge2`$. $`\mathcal B_T`$ is a continuous quadratic form on $`\mathcal X`$ and $`\mathcal B_T\ge0`$.

*Proof.* The last claim follows from (4.2), Lemma 2 on each line $`Y=`$ const (put $`t=X\sqrt Y`$, which gives $`\int Y\,UV\,q^2dX\le\theta\int q_X^2dX`$). 

*Energy for $`Y\ge2`$.* Here $`\chi(R)=\chi(Y)=1`$, so $`k_T=\sqrt Y\,g(t)`$, $`v_T=\sqrt Y\,V(t)`$ and $`u_T=\sqrt Y\,U(t)+e`$ with $`e=Z^*-\ell\sqrt Y`$. By (4.1), $`|Z^*_X|\le\frac\ell{2\sqrt R}\le\frac\ell{2\sqrt Y}`$ and $`|Z^*_Y|\le\ell Y^{-1/2}`$. As $`X=tY^{-1/2}`$, $`|e|\le\frac{\ell t}{2Y}`$.
(i) $`\partial_Xk_T=Yg'(t)`$, $`\partial_Xv_T=YV'(t)`$ and $`dX=Y^{-1/2}dt`$. So
$`\frac{2\ell}3Y^{3/2}-Y\sqrt Y\,U(0)+\frac12\int_0^\infty[(\partial_Xk_T)^2+(\partial_Xv_T)^2+YU^2v_T^2]dX=Y^{3/2}(\frac{2\ell}3+J(U,V))=0`$.
(ii) $`\partial_X^2k_T=Y^{3/2}UV^2=\sqrt Y\,U\,v_T^2`$ and $`e=0`$ at $`X=0`$. So $`\int_0^\infty[Z^*_X\partial_Xk_T+\sqrt Y\,U\,v_T^2e]dX=\int_0^\infty\partial_X(e\,\partial_Xk_T)dX=0`$.
(iii) What is left of $`\frac12u_T^2v_T^2`$ is $`\frac12e^2v_T^2`$, and its integral is at most $`CY^{-2}\cdot Y\cdot Y^{-1/2}=CY^{-3/2}`$.
(iv) $`\partial_Yk_T=\frac{g+tg'}{2\sqrt Y}`$ and $`\partial_Yv_T=\frac{V+tV'}{2\sqrt Y}`$. So the terms $`Z^*_Y\partial_Yk_T`$, $`\frac12(\partial_Yk_T)^2`$, $`\frac12(\partial_Yv_T)^2`$ have integrals at most $`CY^{-1}\cdot Y^{-1/2}`$.
This proves $`|n_T(Y)|\le CY^{-3/2}`$.

*Residual for $`Y\ge2`$.* Let $`f(Y)=\int_0^\infty[\varphi_X^2+\psi_X^2+u_Tv_Tp^2]dX`$. For $`X\lt Y^{-1/2}`$ we have $`u_T\ge\sqrt Y\,g(t)\ge\kappa\sqrt Y`$ (since $`XY+Z^*\ge0`$) and $`v_T\ge\kappa\sqrt Y`$, so $`u_Tv_T\ge\kappa Y`$. Averaging $`p(0,Y)^2\le2p(X,Y)^2+2X\int_0^Xp_X^2`$ over $`0\lt X\lt Y^{-1/2}`$ gives $`p(0,Y)^2\le CY^{-1/2}f`$. Hence $`|\varphi|+|\psi|\le C(Y^{-1/4}+\sqrt X)f^{1/2}`$, and $`\int_0^\infty\Gamma(X\sqrt Y)(|\varphi|+|\psi|)dX\le CY^{-3/4}f^{1/2}`$ for a Gaussian weight $`\Gamma`$.
Integrate $`\partial_Xk_T\varphi_X+\partial_Xv_T\psi_X`$ by parts. The boundary term is $`-Y(U'(0)-1+V'(0))\varphi(0,Y)=Y\varphi(0,Y)`$ and it cancels $`-Y\varphi(0,Y)`$. With $`\partial_X^2k_T=\sqrt YUv_T^2`$ and $`\partial_X^2v_T=YU^2v_T`$ the rest of the slice, apart from derivatives in $`Y`$, is

```math
-Z^*_X(0,Y)\varphi(0,Y)+\int_0^\infty[e\,v_T^2\varphi+(2\sqrt Y\,U\,e+e^2)v_T\psi]dX .
```

The bound of $`e`$ shows that the two coefficients in the integral are at most a Gaussian weight in $`t`$. So the integral is at most $`CY^{-3/4}f^{1/2}`$. The first term is at most $`CY^{-1/2}Y^{-1/4}f^{1/2}`$. By (iv) the $`Y`$ derivatives contribute at most $`CY^{-3/4}(\|\varphi_Y\|_{L^2(dX)}+\|\psi_Y\|_{L^2(dX)})`$. The Cauchy-Schwarz inequality in $`Y`$ bounds the part of $`R_T`$ with $`Y\gt M`$ by $`C(\int_M^\infty Y^{-3/2}dY)^{1/2}\|\xi\|_T\le CM^{-1/4}\|\xi\|_T`$.

*The part $`Y\lt 2`$.* For $`Y\lt 2`$, $`n_T`$ is integrable, because $`k_T`$ and $`v_T`$ are the sum of a function supported in $`R\le2`$ with gradient $`O(R^{-1/2})`$ and of functions that are smooth and Gaussian in $`X`$ uniformly for $`1\le Y\le2`$. For the same reason the part of $`R_T`$ with $`Y\lt 2`$ is at most
$`C\|\nabla\xi\|_{L^2}+C\|\xi\|_{L^2(\{Y\lt 2\})}+C\int_0^2Y^{-1/2}|\varphi(0,Y)|dY`$, which is at most $`C\|\xi\|_T`$ by the Poincaré inequality in $`Y`$ and by (3.1). Together with the case $`M=2`$ above this gives $`|R_T(\xi)|\le C\|\xi\|_T`$. ∎

**Scaling.** Put

```math
r=\delta^{2/3}c^{-1/3},\qquad\alpha=\delta^{4/3}c^{1/3}. \tag{4.3}
```

Then $`cr^2=\alpha`$, $`\delta\sqrt{cr}=\alpha`$, $`K\alpha^2r^2=1`$ and $`\alpha^2=\delta^{8/3}c^{2/3}=K^{-2/3}c^{2/3}`$.

## 5. The base pair in the box

Let $`R_1,R_2`$ be the distances to $`(0,0)`$ and $`(0,H)`$, and $`\chi_R=\chi(R_1/r)\chi(R_2/r)`$, $`\chi_d=\chi(d/r)`$. With $`t=x\sqrt a/\delta`$ put

```math
P=\chi_d\,\delta\sqrt a\,\eta(x)g(t),\quad k_0=(\chi_R-1)\delta Z+P,\quad h_0=\delta Z+k_0,\quad u_0=S+h_0,\quad v_0=\chi_d\,\delta\sqrt a\,\eta(x)V(t).
```

On $`x=0`$ both $`u_0`$ and $`v_0`$ equal $`\chi_d\delta\sqrt aU(0)`$. On the other sides both vanish. So $`(u_0,v_0)`$ is admissible. Also $`u_0,v_0\ge0`$. Put

```math
\omega=(K-1)u_0v_0\ge0,\qquad\|\xi\|_K^2=\int_D[|\nabla\varphi|^2+|\nabla\psi|^2+\omega p^2].
```

Write $`w=w(y)=\delta/\sqrt a`$ for the layer width. For $`d\ge r`$ we have $`w\le C\delta d^{-1/2}\le C\delta^{2/3}`$. At $`x\ge\rho`$ then $`t\ge\kappa\delta^{-1/6}`$, so every Gaussian weight is at most $`Ce^{-\kappa\delta^{-1/3}}`$ there. We call a term *negligible* if it is at most $`C\delta^{10}`$ (for energies) or $`C\delta^{10}\|\xi\|_K`$ (for linear functionals) for this reason. All terms that contain $`1-\eta`$, $`\eta'`$ or $`\eta''`$ in what follows are negligible.

**The difference from the pure layer.** For $`d\ge2r`$ and $`x\le\rho`$ we have $`\chi_R=\chi_d=\eta=1`$. With $`\bar U=\delta\sqrt a\,U(t)`$ and $`\bar V=\delta\sqrt a\,V(t)`$ we get $`v_0=\bar V`$, and since $`\delta\sqrt a\,t=ax`$,

```math
u_0=\bar U+e,\qquad e=(S-ax)+\delta(Z-\ell\sqrt a).
```

By Lemma 3, $`|S-ax|\le Cd\,w^3t^3\le C\delta^3d^{-1/2}t^3`$ and $`\delta|Z-\ell\sqrt a|\le C\delta d^{-1/2}wt\le C\delta^2d^{-1}t`$. As $`\delta\le Cd^{3/2}`$ here,

```math
|e|\le C\delta^2d^{-1}(1+t^3),\qquad \delta^2d^{-1}\le C\delta\sqrt d . \tag{5.1}
```

**Lemma 5 (energy).** $`E(u_0,v_0)=E_\infty-\delta A+\delta^2B+\delta^{8/3}(c_0^{2/3}+c_H^{2/3})(G(T)+\varepsilon_\delta)`$.

*Proof.* Expanding about $`S`$ and using $`-\Delta S=S-S^3`$ with outward derivative $`-a`$ on $`x=0`$, for $`h=u-S`$,

```math
E(u,v)-E_\infty=-\int_0^Ha\,h(0,y)dy+Q(h)+\int_D(Sh^3+\tfrac14h^4)+\tfrac12\int_D[|\nabla v|^2-v^2+\tfrac12v^4+Ku^2v^2]. \tag{5.2}
```

Put $`h=h_0=\delta Z+k_0`$. Then $`Q(h_0)=\delta^2B+\delta\int[\nabla Z\cdot\nabla k_0+(3S^2-1)Zk_0]+Q(k_0)`$, so

```math
E(u_0,v_0)-E_\infty+\delta A-\delta^2B=\int_0^Hn_\delta(y)dy+\Lambda_0,
```

```math
n_\delta=\tfrac{2\ell}3\delta a^{3/2}-ah_0(0,y)+\int_0^L[\delta\nabla Z\cdot\nabla k_0+\tfrac12|\nabla k_0|^2+\tfrac12|\nabla v_0|^2+\tfrac K2u_0^2v_0^2]dx,
```

```math
\Lambda_0=\int_D[(3S^2-1)(\delta Zk_0+\tfrac12k_0^2)+Sh_0^3+\tfrac14h_0^4-\tfrac12v_0^2+\tfrac14v_0^4].
```

$`Z`$ is bounded and $`P,v_0\le C\delta\sqrt d\,\Gamma(t)`$ with slice integrals at most $`C\delta\sqrt d\,w\le C\delta^2`$. The function $`(\chi_R-1)\delta Z`$ is $`O(\delta\sqrt r)`$ on a set of area $`O(r^2)`$. So $`|\Lambda_0|\le C\delta^3`$.

*Slices with $`d\ge2r`$.* Here $`k_0=P`$. Up to negligible terms:
(i) By the scaling $`x=wt`$, the pure layer part is
$`\tfrac{2\ell}3\delta a^{3/2}-a\bar U(0)+\int[\tfrac12P_x^2+\tfrac12(v_0)_x^2+\tfrac K2\bar U^2\bar V^2]dx=\delta a^{3/2}(\tfrac{2\ell}3+J(U,V))=0`$.
(ii) $`P_{xx}=\delta\sqrt a\,(a/\delta^2)UV^2=K\bar U\bar V^2`$. So
$`\int[\delta Z_xP_x+K\bar U\bar V^2\,\delta(Z-\ell\sqrt a)]dx=\int[\delta(Z-\ell\sqrt a)P_x]_xdx=0`$, because $`Z=\ell\sqrt a`$ at $`x=0`$.
(iii) What is left of $`\frac K2u_0^2v_0^2`$ is $`K\bar U\bar V^2(S-ax)+\frac K2e^2\bar V^2`$. The first integral is at most
$`C\delta^{-4}(\delta\sqrt d)^3d\,w^4\le C\delta^3d^{1/2}`$. By (5.1) the second is at most $`C\delta^{-4}\,\delta^4d^{-2}\,\delta^2d\,w\le C\delta^3d^{-3/2}`$.
(iv) $`P_y=\delta\eta\,a'(2\sqrt a)^{-1}(g+tg')`$, so $`|P_y|\le C\delta d^{-1/2}\Gamma(t)`$. The same holds for $`(v_0)_y`$. With $`|Z_y|\le Cd^{-1/2}`$ the tangential terms are at most $`C\delta^2d^{-1}w\le C\delta^3d^{-3/2}`$.
Hence $`|n_\delta(y)|\le C\delta^3d^{-3/2}`$ for $`d\ge2r`$, and for $`M\ge2`$

```math
\int_{d\gt Mr}|n_\delta|\,dy\le C\delta^3(Mr)^{-1/2}\le CM^{-1/2}\delta^{8/3}. \tag{5.3}
```

*Slices with $`y\lt Mr`$.* Put $`x=rX`$, $`y=rY`$ and divide all amplitudes by $`\alpha`$. A tilde marks the scaled functions. By (4.3), $`\int_0^{Mr}n_\delta dy=\alpha^2\int_0^M\tilde n_\delta dY`$, where $`\tilde n_\delta`$ is built as $`n_T`$ from the scaled functions, with $`a(rY)/(cr)`$ in place of $`Y`$. We claim that on $`\Pi_M=\{0\lt Y\lt M\}`$

```math
\nabla\tilde k_0\to\nabla k_T,\quad\nabla\tilde v_0\to\nabla v_T,\quad\tilde u_0\tilde v_0\to u_Tv_T,\quad\tilde u_0\tilde v_0^2\to u_Tv_T^2,\quad\tilde u_0^2\tilde v_0\to u_T^2v_T\quad\text{in }L^2(\Pi_M), \tag{5.4}
```

where the scaled functions are extended by zero. Indeed $`a(rY)/(cr)=Y(1+O(r^2))`$ with derivative $`1+O(r^2)`$. The scaled $`Z`$ is $`\delta Z(rX,rY)/\alpha=Z^*+\delta z(rX,rY)/\alpha`$, and by Lemma 3(c) the last term is at most $`C\sqrt r\,R`$ with gradient at most $`C\sqrt r`$, on $`R\le\kappa/r`$. The scaled $`S`$ is $`XY+O(r^2YX+r^2YX^3)`$. The scaled $`P`$ and $`v_0`$ are supported in $`Y\ge1`$, and with their gradients they converge pointwise and are dominated by a fixed Gaussian in $`X`$. The factor $`\eta`$ has $`\rho/r\to\infty`$. Dominated convergence gives (5.4). Next, $`\nabla Z^*\cdot\nabla k_T`$: on the support of $`\chi(R)-1`$ both factors converge in $`L^2`$, and elsewhere $`\nabla\tilde Z`$ is bounded and $`\nabla\tilde P`$ converges in $`L^1`$ with a Gaussian majorant. The trace terms converge uniformly. So $`\int_0^M\tilde n_\delta dY\to\int_0^Mn_TdY`$.

Add the two ends, let $`\delta\to0`$ and then $`M\to\infty`$. With (5.3) and $`\Lambda_0=O(\delta^3)`$ this is the claim. ∎

**The residual.** For an admissible $`\xi`$ let $`R_0(\xi)`$ be the derivative of $`E`$ at $`(u_0,v_0)`$ in direction $`\xi`$. From the equation of $`S`$ and Lemma 3(e),

```math
R_0(\xi)=\int_0^H\Big\{-(a+\delta Z_x(0,y))\varphi(0,y)+\int_0^L[\nabla k_0\cdot\nabla\varphi+\nabla v_0\cdot\nabla\psi+Ku_0v_0^2\varphi+Ku_0^2v_0\psi]dx\Big\}dy+\Lambda_1(\xi),
```

```math
\Lambda_1(\xi)=\int_D[(3S^2-1)k_0\varphi+(3Sh_0^2+h_0^3)\varphi+(v_0^3-v_0)\psi].
```

For $`\xi`$ on $`D`$ let $`\tilde\xi_1(X,Y)=\xi(rX,rY)/\alpha`$ and let $`\tilde\xi_2`$ be the same at the other end.

**Lemma 6 (residual).** For $`M\ge2`$ and every admissible $`\xi`$,

```math
\Big|R_0(\xi)-\alpha^2\sum_{i=1,2}R_T^{\lt M}(\tilde\xi_i)\Big|\le(CM^{-1/4}+\varepsilon_\delta(M))\,\delta^{4/3}\|\xi\|_K,\qquad|R_0(\xi)|\le C\delta^{4/3}\|\xi\|_K ,
```

where $`\varepsilon_\delta(M)\to0`$ as $`\delta\to0`$ for fixed $`M`$.

*Proof.* *The term $`\Lambda_1`$.* $`\|P\|_{L^2}^2+\|v_0\|_{L^2}^2\le C\int\delta^2d\,w\,dy\le C\delta^3`$, $`\|(\chi_R-1)\delta Z\|_{L^2}\le C\delta r^{3/2}\le C\delta^2`$, and $`\|h_0^2\|_{L^2}\le C\delta^2`$. So $`|\Lambda_1(\xi)|\le C\delta^{3/2}\|\xi\|_{L^2}\le C\delta^{3/2}\|\xi\|_K`$, and $`\frac32\gt \frac43`$.

*Slices with $`d\ge2r`$.* Let $`f(y)=\int_0^L[\varphi_x^2+\psi_x^2+\omega p^2]dx`$. On $`0\lt x\lt w`$ we have $`u_0\ge\delta\sqrt a\,g(t)\ge\kappa\delta\sqrt a`$ (as $`S,Z\ge0`$), $`v_0\ge\kappa\delta\sqrt a`$, so $`\omega\ge\kappa w^{-2}`$. Averaging $`p(0,y)^2\le2p(x,y)^2+2x\int_0^xp_x^2`$ over $`0\lt x\lt w`$ gives $`p(0,y)^2\le Cwf(y)`$. As $`\varphi=\psi=p`$ at $`x=0`$,

```math
|\varphi(x,y)|+|\psi(x,y)|\le C(\sqrt w+\sqrt x)f(y)^{1/2},\qquad\int_0^L\Gamma(x/w)(|\varphi|+|\psi|)dx\le Cw^{3/2}f(y)^{1/2}. \tag{5.5}
```

Integrate $`P_x\varphi_x+(v_0)_x\psi_x`$ by parts in $`x`$. $`P_x(0)=a(U'(0)-1)`$ and $`(v_0)_x(0)=aV'(0)=-aU'(0)`$, so the boundary term is $`+a\varphi(0,y)`$ and it cancels $`-a\varphi(0,y)`$. Up to negligible terms $`P_{xx}=K\bar U\bar V^2`$ and $`(v_0)_{xx}=K\bar U^2\bar V`$. What remains in the slice, apart from tangential derivatives, is

```math
-\delta Z_x(0,y)\varphi(0,y)+K\int[e\bar V^2\varphi+(2\bar Ue+e^2)\bar V\psi]dx .
```

By (5.1), $`K(|e|\bar V^2+2\bar U|e|\bar V+e^2\bar V)\le C\delta^{-4}\,\delta^2d^{-1}\,\delta^2d\,\Gamma(t)=C\Gamma(t)`$. With (5.5) this integral is at most $`Cw^{3/2}f^{1/2}`$. The first term is at most $`C\delta d^{-1/2}\sqrt w f^{1/2}\le Cw^{3/2}f^{1/2}`$. The tangential part is at most $`\|P_y\|_{L^2(dx)}\|\varphi_y\|_{L^2(dx)}+\|(v_0)_y\|\|\psi_y\|\le C\delta d^{-1/2}\sqrt w(\|\varphi_y\|+\|\psi_y\|)\le Cw^{3/2}(\|\varphi_y\|+\|\psi_y\|)`$. Since $`w^3\le C\delta^3d^{-3/2}`$, the Cauchy-Schwarz inequality in $`y`$ bounds the sum of all slices with $`d\gt Mr`$ by
$`C(\delta^3(Mr)^{-1/2})^{1/2}\|\xi\|_K\le CM^{-1/4}\delta^{4/3}\|\xi\|_K`$.

*Slices with $`y\lt Mr`$.* After scaling, this part of $`R_0`$ is $`\alpha^2`$ times the functional $`R_T^{\lt M}`$ with the coefficients replaced by the scaled ones. The coefficients of $`\nabla\tilde\varphi,\nabla\tilde\psi,\tilde\varphi,\tilde\psi`$ converge in $`L^2(\Pi_M)`$ by (5.4). The coefficient of $`\tilde\varphi(0,Y)`$ converges to $`-(Y+Z^*_X(0,Y))`$ with an error at most $`\varepsilon_\delta`$ uniformly on $`(0,M)`$. Moreover $`\|\tilde\xi\|_{L^2(\Pi_M)}\le C_M\|\nabla\tilde\xi\|_{L^2(\Pi_M)}`$, and $`\int_0^M|\tilde\varphi(0,Y)|dY\le C_M\|\nabla\tilde\varphi\|_{L^2}`$ by (3.1) (used on $`R\lt \kappa/r`$). Finally $`\alpha\|\nabla\tilde\xi\|_{L^2}\le\|\xi\|_K`$. So the error is at most $`\varepsilon_\delta(M)\alpha\|\xi\|_K`$. The second claim follows with $`M=2`$ and the bound of the part $`Y\lt 2`$ in the proof of Lemma 4. ∎

## 6. Coercivity in the box

By (2.2), for every admissible $`\xi`$

```math
E(u_0+\varphi,v_0+\psi)=E(u_0,v_0)+R_0(\xi)+\mathcal B_K(\xi)+\mathcal N_K(\xi),
```

```math
\mathcal B_K(\xi)=\int_D[|\nabla p|^2+|\nabla q|^2+(\varrho_0-1)(p^2+q^2)+\omega(p^2-q^2)],\quad\varrho_0=u_0^2+v_0^2,
```

```math
\mathcal N_K(\xi)=\int_D[\tfrac14(\varrho'-\varrho_0)^2+\tfrac{K-1}2(v_0\varphi+u_0\psi+\varphi\psi)^2]\ge0 .
```

**Lemma 7.** (a) There is $`\varepsilon_\delta\to0`$ with $`\mathcal B_K(\xi)\ge-\varepsilon_\delta\|\xi\|_K^2`$ for all admissible $`\xi`$. (b) If $`\delta_n\to0`$ and $`\|\xi_n\|_{H^1}\to0`$, then $`\mathcal B_K(\xi_n)+\mathcal N_K(\xi_n)\ge\kappa\|\xi_n\|_K^2`$ for all large $`n`$, with some $`\kappa\gt 0`$ that may depend on the sequence.

*Proof.* *Step 1.* There is $`\varepsilon_\delta\to0`$ such that for almost every $`y`$

```math
\int_0^L\omega q^2dx\le(\theta+\varepsilon_\delta)\int_0^{2\rho}q_x^2dx . \tag{6.1}
```

The left side is zero unless $`d\ge r`$, and $`\omega=0`$ for $`x\ge2\rho`$. For $`d\ge r`$, $`g\ge0`$, $`Z\ge0`$ and Lemma 3 give
$`u_0\le S+\delta Z+\delta\sqrt a\,g\le\delta\sqrt a\,U(t)+Cdx^3+C\delta x`$, and $`v_0\le\delta\sqrt aV(t)`$. The main part $`K\delta^2a\,UV(t)=w^{-2}UV(x/w)`$ contributes at most $`\theta\int_0^{2\rho}q_x^2`$ by Lemma 2 with $`T=2\rho/w`$. For the rest use $`q^2\le x\int_0^xq_x^2`$. It contributes at most
$`C\delta^{-3}\sqrt a\,(dw^5+\delta w^3)\int_0^{2\rho}q_x^2\le C(\delta^2d^{-1}+\delta d^{-1})\int_0^{2\rho}q_x^2\le C\delta^{1/3}\int_0^{2\rho}q_x^2`$.

*Step 2.* Let $`\delta_n\to0`$ and $`\|\xi_n\|_K=1`$. This bounds $`\xi_n`$ in $`H^1`$ (Poincaré). Pass to a subsequence with $`\xi_n\rightharpoonup(\varphi_*,\psi_*)`$ weakly in $`H^1`$, strongly in $`L^2`$ and almost everywhere. On a compact part of $`0\lt y\lt H`$, $`\omega\ge\kappa\delta^{-2}`$ for $`x\lt \kappa\delta`$, and $`\int\omega p_n^2\le1`$. As in (5.5) this gives $`\int p_n(0,y)^2dy\le C\delta`$ on this part. So $`p_*`$ has zero trace on $`x=0`$, and so does $`q_*`$. Both are in $`H_0^1(D)`$. Since $`\varrho_0\to S^2`$ uniformly, (6.1) gives for each fixed $`\tau\gt 0`$

```math
\liminf\mathcal B_K(\xi_n)\ge\int_D|\nabla p_*|^2+\int_{\{x\gt \tau\}}|\nabla q_*|^2+\int_D(S^2-1)(p_*^2+q_*^2).
```

Let $`\tau\to0`$. By Lemma 3(b) the right side is nonnegative. This proves (a), by contradiction.

*Step 3.* Suppose (b) fails. After passing to a subsequence, $`\mathcal B_K(\xi_n)+\mathcal N_K(\xi_n)\le\frac1n\|\xi_n\|_K^2`$. If $`\|\xi_n\|_K=0`$ there is nothing to prove, so let $`\hat\xi_n=\xi_n/\|\xi_n\|_K`$ and extract limits as in Step 2. By (6.1), $`\mathcal B_K(\hat\xi_n)\ge-C`$. So $`(K-1)\int(v_0\hat\varphi_n+(u_0+\varphi_n)\hat\psi_n)^2\le C`$. As $`v_0\to0`$ uniformly, $`(u_0+\varphi_n)\hat\psi_n\to0`$ in $`L^2`$. For a subsequence $`u_0+\varphi_n\to S\gt 0`$ almost everywhere, so $`\psi_*=0`$. Hence $`p_*=q_*=\varphi_*/2`$. Next, $`(\varrho'-\varrho_0)/\|\xi_n\|_K=\hat\varphi_n(2u_0+\varphi_n)+\hat\psi_n(2v_0+\psi_n)\to2S\varphi_*`$ almost everywhere. By Fatou's lemma and Step 2,

```math
0\ge\int_D[|\nabla p_*|^2+|\nabla q_*|^2+(S^2-1)(p_*^2+q_*^2)+S^2\varphi_*^2]=\tfrac12\int_D[|\nabla\varphi_*|^2+(3S^2-1)\varphi_*^2]=Q(\varphi_*).
```

So $`\varphi_*=0`$ by Lemma 3(b), and $`\hat\xi_n\to0`$ in $`L^2`$. Then (6.1) gives

```math
0\ge\liminf\mathcal B_K(\hat\xi_n)\ge(1-\theta)\liminf\int_D[|\nabla\hat p_n|^2+|\nabla\hat q_n|^2+\omega\hat p_n^2]\ge\tfrac{1-\theta}2\gt 0,
```

because $`\|\hat\xi_n\|_K^2=\int[2|\nabla\hat p_n|^2+2|\nabla\hat q_n|^2+\omega\hat p_n^2]=1`$. This is a contradiction. ∎

## 7. Bounded supports suffice

**Lemma 8.** For every $`\xi\in\mathcal X`$ with $`\mathcal N_T(\xi)\lt \infty`$ there are $`\xi_j\in\mathcal A`$ with $`\Phi(\xi_j)\to\Phi(\xi)`$. So $`\Phi(\xi)\ge\Xi-G(T)`$.

*Proof.* *A cut at a good height.* Let
$`f(Y)=\int_0^\infty[|\nabla\varphi|^2+|\nabla\psi|^2+u_Tv_Tp^2+(\varphi^2+\psi^2)Y^{-2}+(v_T\varphi+u_T\psi+\varphi\psi)^2]dX`$. It is integrable on $`(0,\infty)`$. For $`M\ge4`$ let $`\epsilon_M=\int_M^{2M}f`$, so $`\epsilon_M\to0`$. Choose $`Y_*\in(M,2M)`$ with $`f(Y_*)\le\epsilon_M/M`$ such that the slice $`\xi(\cdot,Y_*)`$ is in $`H^1_{loc}`$ with equal values at $`X=0`$. This holds for almost every $`Y_*`$. Define

```math
\xi_M(X,Y)=\xi(X,Y)\ (Y\le Y_*),\qquad\xi_M(X,Y)=\big(1-\chi(1+\tfrac{Y-Y_*}M)\big)\,\xi(X,Y_*)\ (Y\gt Y_*).
```

It vanishes for $`Y\ge Y_*+M`$, so for $`Y\ge3M`$.
We show that the region $`Y\gt Y_*`$ contributes at most $`C\epsilon_M`$ to $`\|\xi_M\|_T^2`$ and to $`\mathcal N_T(\xi_M)`$. Let $`Y\in(Y_*,3M)`$, so $`Y_*\le Y\le3Y_*`$, and write $`f_*=f(Y_*)`$.
- $`\int(\varphi_X^2+\psi_X^2)dX\le f_*`$. For the $`Y`$ derivative, $`CM^{-2}\int(\varphi^2+\psi^2)(X,Y_*)dX\le CM^{-2}Y_*^2f_*\le Cf_*`$.
- On the slice $`Y_*`$, $`u_Tv_T\ge\kappa Y_*`$ for $`X\sqrt{Y_*}\le1`$. As in (5.5), $`|\varphi|+|\psi|\le C(Y_*^{-1/4}+\sqrt X)f_*^{1/2}`$ on this slice. So for a Gaussian weight $`\int Y\,\Gamma(X\sqrt Y)(\varphi^2+\psi^2)(X,Y_*)dX\le Cf_*`$. By (4.2) this bounds $`\int u_Tv_Tp^2`$, and since $`v_T^2\le YV^2`$, it bounds $`\int v_T(X,Y)^2\varphi(X,Y_*)^2dX`$.
- For $`Y\ge2`$ we have $`u_T=XY+Z^*+\sqrt Yg(t)\ge\kappa(\sqrt Y+XY)`$: use $`g(t)\ge g(1)`$ if $`t\le1`$ and $`XY\ge\sqrt Y`$ if $`t\ge1`$. Also $`u_T\le\sqrt YU(t)\le C(\sqrt Y+XY)`$. So $`u_T(X,Y)\le Cu_T(X,Y_*)`$. Since $`\sqrt X\le Y_*^{-1/2}(1+XY_*)`$ and $`f_*\le1`$ for large $`M`$, the bound above gives $`|\varphi(X,Y_*)|\le\frac12u_T(X,Y_*)`$ for large $`M`$. Then at height $`Y_*`$, $`|v_T\varphi+u_T\psi+\varphi\psi|\ge\frac12u_T|\psi|-v_T|\varphi|`$, so $`\int(u_T\psi)^2(X,Y_*)dX\le Cf_*`$. Consequently $`\int(u_T(X,Y)\psi(X,Y_*))^2dX\le Cf_*`$ and $`\int(\varphi\psi)^2(X,Y_*)dX\le Cf_*`$.

Together, each height $`Y`$ contributes at most $`Cf_*`$, and the heights form an interval of length $`M`$. The total is at most $`C\epsilon_M`$. The original $`\xi`$ also contributes a vanishing amount for $`Y\gt Y_*`$. So $`\|\xi_M-\xi\|_T\to0`$ and $`\mathcal N_T(\xi_M)\to\mathcal N_T(\xi)`$. With Lemma 4, $`\Phi(\xi_M)\to\Phi(\xi)`$.

*A cut in $`X`$.* Fix $`M`$. $`\xi_M`$ is supported in the strip $`Y\le3M`$ and vanishes on $`Y=0`$, so $`\xi_M\in H^1`$ of the strip and $`\xi_M\in L^4`$. Let $`\lambda_N(X)=1-\chi(X/N)`$. Then $`\lambda_N\xi_M\in\mathcal A`$ and $`\|\lambda_N\xi_M-\xi_M\|_T\to0`$ as $`N\to\infty`$. Further
$`v_T\lambda_N\varphi+u_T\lambda_N\psi+\lambda_N^2\varphi\psi=\lambda_N(v_T\varphi+u_T\psi+\varphi\psi)-\lambda_N(1-\lambda_N)\varphi\psi`$ converges in $`L^2`$. So $`\Phi(\lambda_N\xi_M)\to\Phi(\xi_M)`$. A diagonal choice proves the lemma. ∎

## 8. Proof of the limit

**Upper bound.** Let $`\bar\xi\in\mathcal A`$. For small $`\delta`$ put $`\alpha\bar\xi(\cdot/r)`$ at each of the two ends, in inward coordinates. The supports are disjoint and inside $`\overline D\setminus\{x=L\}`$, so this is an admissible $`\xi`$. Here $`\|\xi\|_K\le C\alpha`$, so Lemma 6 gives $`\alpha^{-2}R_0(\xi)\to2R_T(\bar\xi)`$ (let $`\delta\to0`$, then $`M\to\infty`$). The scaled coefficients $`\tilde u_0,\tilde v_0`$ converge uniformly on bounded sets, $`(K-1)\alpha^2r^2\to1`$, and $`H^1\subset L^4`$ on bounded sets. So the terms of $`\mathcal B_K`$ and $`\mathcal N_K`$ that contain $`K-1`$ and the gradients give, after division by $`\alpha^2`$, twice $`\mathcal B_T(\bar\xi)+\mathcal N_T(\bar\xi)`$ in the limit. The terms with $`\varrho_0-1`$ and $`(\varrho'-\varrho_0)^2`$ carry the extra factor $`r^2`$ and vanish. With Lemma 5, and $`\alpha^2=\delta^{8/3}c^{2/3}`$, the upper limit of the quotient in the theorem is at most $`G(T)+\Phi(\bar\xi)`$. Take the infimum over $`\mathcal A`$. The upper limit is at most $`\Xi`$.

**Lower bound.** Let $`(u_K,v_K)`$ be a minimiser with $`0\le v_K\le u_K\le1`$. (Absolute values, sorting and truncation at one do not raise the energy and keep the conditions.)

*Step 1: $`(u_K,v_K)\to(S,0)`$ in $`H^1`$.* From $`E_K\le E(S,0)=E_\infty`$ the pair is bounded in $`H^1`$ and $`K\int u_K^2v_K^2\le C`$. A weak limit $`(u_*,v_*)`$ satisfies $`u_*v_*=0`$ and $`0\le v_*\le u_*`$, so $`v_*=0`$, and $`u_*`$ has the trace of $`v_*`$ on $`x=0`$, so $`u_*\in H_0^1(D)`$. Then $`E_\infty\ge\liminf E_K\ge E(u_*,0)`$. Since $`u_*\ge0`$, Lemma 3(b) gives $`u_*=S`$. So $`E(u_*,0)=E_\infty`$ and the energies converge. The lower-order terms converge by compactness, so the gradients converge strongly. The limit is unique, so the whole family converges.

*Step 2: size of the difference.* Put $`\xi=(u_K-u_0,v_K-v_0)`$. The base pair also tends to $`(S,0)`$ in $`H^1`$: by the estimates of section 5, $`\int P_x^2\le C\int a^2w\,dy\le C\delta`$ and all other parts are smaller. So $`\|\xi\|_{H^1}\to0`$. Fix a sequence $`\delta_n\to0`$. By $`E_K\le E(u_0,v_0)`$, Lemma 6 and Lemma 7(b), for large $`n`$,
$`0\ge R_0(\xi)+\mathcal B_K(\xi)+\mathcal N_K(\xi)\ge-C\delta^{4/3}\|\xi\|_K+\kappa\|\xi\|_K^2`$. Hence $`\|\xi\|_K\le C\alpha`$.

*Step 3: blow-up.* The scaled functions $`\tilde\xi_i`$ ($`i=1,2`$) satisfy $`\int[|\nabla\tilde\varphi_i|^2+|\nabla\tilde\psi_i|^2+(1-K^{-1})\tilde u_0\tilde v_0\tilde p_i^2]\le C`$ on the scaled box. Pass to a subsequence with $`\tilde\xi_i\to\xi_i`$ weakly in $`H^1`$ and strongly in $`L^2`$ on bounded sets, and almost everywhere. By lower semicontinuity and Fatou's lemma $`\xi_i\in\mathcal X`$.

*The residual.* For fixed $`M`$, $`\nabla\tilde\xi_i`$ and $`\tilde\xi_i`$ converge weakly in $`L^2(\Pi_M)`$ (they are bounded there, by the Poincaré inequality in $`Y`$). The traces on $`X=0`$ converge strongly in $`L^2(0,M)`$, and by (3.1) the part of $`\int Y^{-1/2}|\tilde\varphi_i(0,Y)|dY`$ near $`Y=0`$ is uniformly small. So $`R_T^{\lt M}(\tilde\xi_i)\to R_T^{\lt M}(\xi_i)`$. By Lemmas 4 and 6, letting $`M\to\infty`$ after $`n\to\infty`$, $`\alpha^{-2}R_0(\xi)\to\sum_iR_T(\xi_i)`$.

*The quadratic form.* Let $`\xi_i^M=(1-\chi(R/M))\xi_i`$. By Hardy's inequality $`\int_{R\gt M}|\xi_i|^2R^{-2}\to0`$, so $`\xi_i^M\to\xi_i`$ in $`\|\cdot\|_T`$. Let $`\hat\xi`$ be the sum of the two functions $`\alpha\xi_i^M(\cdot/r)`$ placed at the two ends. By Lemma 7(a) for $`\xi-\hat\xi`$, with $`\mathcal B_K(\cdot,\cdot)`$ the symmetric bilinear form,

```math
\mathcal B_K(\xi)\ge2\mathcal B_K(\xi,\hat\xi)-\mathcal B_K(\hat\xi)-\varepsilon_\delta\|\xi-\hat\xi\|_K^2 .
```

$`\|\hat\xi\|_K\le C_M\alpha`$. The supports of $`\hat\xi`$ are bounded in scaled coordinates, the scaled coefficients converge uniformly there, and the terms with $`\varrho_0-1`$ carry a factor $`r^2`$. So $`\liminf\alpha^{-2}\mathcal B_K(\xi)\ge\sum_i[2\mathcal B_T(\xi_i,\xi_i^M)-\mathcal B_T(\xi_i^M)]`$. Let $`M\to\infty`$ and use the continuity of $`\mathcal B_T`$. The lower limit is at least $`\sum_i\mathcal B_T(\xi_i)`$.

*The nonnegative part.* On bounded sets the integrand of the last term of $`\mathcal N_K`$, scaled, converges almost everywhere. Fatou's lemma gives $`\liminf\alpha^{-2}\mathcal N_K(\xi)\ge\sum_i\mathcal N_T(\xi_i)`$. In particular $`\mathcal N_T(\xi_i)\lt \infty`$, since $`\alpha^{-2}\mathcal N_K(\xi)\leq \alpha^{-2}(|R_0(\xi)|+|\mathcal B_K(\xi)|)\leq C`$.

*Conclusion.* $`\liminf\alpha^{-2}(E_K-E(u_0,v_0))\ge\sum_i\Phi(\xi_i)\ge2(\Xi-G(T))`$ by Lemma 8. With Lemma 5 the lower limit of the quotient is at least $`\Xi`$ along a subsequence of any given sequence. So it holds for the full limit $`K\to\infty`$. ∎

The number $`\Xi`$ is finite: $`\Xi\le G(T)`$ by the choice $`\xi=0`$, and sections 9 to 11, which do not use section 8, give $`\Xi\ge0.0350`$. The definition of $`\Xi`$ contains only the layer pair and $`\ell`$. So $`\Xi`$ is the same for all admissible rectangles.

## 9. Reduction of the sign to one box and to one-dimensional slices

**Local form.** Let $`\xi\in\mathcal A`$, $`u=u_T+\varphi`$, $`v=v_T+\psi`$. As in Lemma 3(e), $`\int_\Pi\nabla(XY+Z^*)\cdot\nabla\varphi=-\int_0^\infty(Y+Z^*_X(0,Y))\varphi(0,Y)dY`$ for bounded supports. With (2.1),

```math
\Phi(\xi)=\tfrac12\int_\Pi\big[|\nabla u|^2-|\nabla u_T|^2+|\nabla v|^2-|\nabla v_T|^2+u^2v^2-u_T^2v_T^2\big].
```

Replacing $`(u,v)`$ by $`(|u|,|v|)`$ does not raise this, and the new perturbation is again in $`\mathcal A`$, since $`u_T,v_T\ge0`$. So we may assume $`u,v\ge0`$.

**Trace form.** Put $`k=u-XY-Z^*`$. For $`M`$ above the support of $`\xi`$, Green's formula on $`\{Y\lt M\}`$ gives
$`\int_{\{Y\lt M\}}\nabla Z^*\cdot\nabla k=-\int_0^MZ^*_X(0,Y)k(0,Y)dY+\int_0^\infty Z^*_Y(X,M)k_T(X,M)dX`$. The last integral is at most $`CM^{-1/2}\cdot\sqrt M\cdot M^{-1/2}\to0`$. Hence, with $`Z^*_X(0,Y)=-\ell/(2\sqrt Y)`$ and $`k(0,Y)=u(0,Y)-\ell\sqrt Y`$,

```math
G(T)+\Phi(\xi)=\lim_{M\to\infty}\int_0^M\hat n(Y)dY,
```

```math
\hat n(Y)=\tfrac{2\ell}3Y^{3/2}-Yu(0,Y)+\tfrac{\ell}{2\sqrt Y}(u(0,Y)-\ell\sqrt Y)+\tfrac12\int_0^\infty[|\nabla k|^2+|\nabla v|^2+u^2v^2]dX. \tag{9.1}
```

**Lemma 9 (slices).** Let $`Y\gt (\ell/2)^{2/3}`$ and $`\mathsf x=\frac\ell2Y^{-3/2}\in(0,1)`$. Then for almost every such $`Y`$

```math
\hat n(Y)\ge-\tfrac{2\ell}3Y^{3/2}\big[(1-\mathsf x)^{3/2}-1+\tfrac32\mathsf x\big].
```

*Proof.* Drop $`k_Y^2`$ and $`v_Y^2`$. Put $`\epsilon=Y^{-3/2}`$, $`t=X\sqrt Y`$, $`u=\sqrt Y\,\mathsf u(t)`$, $`v=\sqrt Y\,\mathsf v(t)`$, $`k=\sqrt Y\,\mathsf k(t)`$. As $`X/Y=\epsilon t`$, $`Z^*=\sqrt Y\,\zeta(t)`$ with $`\zeta(t)=\ell\,\mathsf z(\epsilon t)`$ and $`\mathsf z(s)=(\sqrt{1+s^2}-s)^{1/2}`$. So $`\mathsf u=t+\zeta+\mathsf k`$ and

```math
Y^{-3/2}\hat n\ge\tfrac{2\ell}3-\tfrac{\ell^2\epsilon}2-\beta\,\mathsf u(0)+\tfrac12\int_0^\infty[\mathsf k'^2+\mathsf v'^2+\mathsf u^2\mathsf v^2]dt,\qquad\beta=1-\tfrac{\ell\epsilon}2\gt 0 .
```

We have $`\mathsf z'=-\frac{\mathsf z}{2\sqrt{1+s^2}}`$ and $`\mathsf z''=\frac{\mathsf z}{4(1+s^2)}+\frac{s\,\mathsf z}{2(1+s^2)^{3/2}}\gt 0`$, $`\mathsf z'(0)=-\frac12`$. So
$`\mathsf w(t)=\zeta(t)-\zeta(0)-t\zeta'(0)`$ is convex with $`\mathsf w(0)=\mathsf w'(0)=0`$, and $`\mathsf w\ge0`$. Put $`P=\mathsf u-\mathsf w`$. Then $`P(0)=\mathsf u(0)\ge0`$ and $`P'=1+\zeta'(0)+\mathsf k'=\beta+\mathsf k'`$. Since $`\mathsf u=P+\mathsf w\ge0`$ and $`\mathsf w\ge0`$, we have $`\mathsf u\ge P^+`$. So

```math
Y^{-3/2}\hat n\ge\tfrac{2\ell}3-\tfrac{\ell^2\epsilon}2-\beta P(0)+\tfrac12\int_0^\infty[(P'-\beta)^2+\mathsf v'^2+(P^+)^2\mathsf v^2]dt .
```

$`P'-\beta\in L^2`$, so $`P(t)/t\to\beta\gt 0`$, and the open set $`\{P\lt 0\}`$ is a union of bounded intervals with $`P=0`$ at both ends (recall $`P(0)\ge0`$). On such an interval $`I`$, $`\int_I(P'-\beta)^2=\int_IP'^2+\beta^2|I|\ge\beta^2|I|`$, which is the value for $`P^+`$. So $`P`$ may be replaced by $`P^+`$. With $`P^+=\sqrt\beta\,\hat P(\sqrt\beta t)`$ and $`\mathsf v=\sqrt\beta\,\hat R(\sqrt\beta t)`$ we get $`\hat P(0)=\hat R(0)`$, and the last two terms together are $`\beta^{3/2}J(\hat P,\hat R)\ge-\frac{2\ell}3\beta^{3/2}`$ by Lemma 1(d). As $`\beta=1-\mathsf x`$ and $`\frac{\ell^2\epsilon}2=\frac{2\ell}3\cdot\frac32\mathsf x`$, this is the claim. ∎

By Taylor's formula $`(1-\mathsf x)^{3/2}-1+\frac32\mathsf x\le\frac38\mathsf x^2+\frac1{16}(1-\mathsf x)^{-3/2}\mathsf x^3`$ for $`0\lt \mathsf x\lt 1`$. With $`\mathsf x_N=\frac\ell2N^{-3/2}`$, integration over $`Y\gt N`$ gives

```math
\int_N^\infty\hat n\,dY\ge-\tau_N,\qquad\tau_N=\frac{\ell^3}{8\sqrt N}+\frac{\ell^4}{384\,N^2}(1-\mathsf x_N)^{-3/2}. \tag{9.2}
```

**The box.** Let $`\Omega=(0,N)^2`$. For $`Y\lt N`$ drop the nonnegative integrand over $`X\gt N`$ in (9.1). On $`\Omega`$ write $`k=u-XY-Z^*`$ and expand $`|\nabla k|^2`$. $`XY`$ and $`Z^*`$ are harmonic, so Green's formula gives

```math
-\int_\Omega\nabla u\cdot\nabla(XY+Z^*)=\int_0^N\Big(Y-\frac\ell{2\sqrt Y}\Big)u(0,Y)dY-\int_0^Nf_1(X)u(X,N)dX-\int_0^Nf_2(Y)u(N,Y)dY,
```

```math
f_1(X)=X+Z^*_Y(X,N),\qquad f_2(Y)=Y+Z^*_X(N,Y).
```

The integrals over $`X=0`$ cancel those in (9.1). Also $`\int_\Omega\nabla(XY)\cdot\nabla Z^*=\int_0^NXN\,Z^*_Y(X,N)dX+\int_0^NNY\,Z^*_X(N,Y)dY`$, because $`XY=0`$ on the axes. With (4.1) and $`\int_\Omega R^{-1}=2N\operatorname{arsinh}1`$ we obtain

```math
\int_0^N\hat n\,dY\ge F_N(u,v)=\tfrac12\int_\Omega[|\nabla u|^2+|\nabla v|^2+u^2v^2]-\int_0^Nf_1u(X,N)dX-\int_0^Nf_2u(N,Y)dY+C_N, \tag{9.3}
```

```math
C_N=\tfrac{4\ell}{15}N^{5/2}-\tfrac{\ell^2N}2+\tfrac{\ell^2N}2\operatorname{arsinh}1+\tfrac{N^4}3+N\int_0^NXZ^*_Y(X,N)dX+N\int_0^NYZ^*_X(N,Y)dY .
```

So for every $`N\gt (\ell/2)^{2/3}`$

```math
\Xi\ \ge\ \inf F_N-\tau_N, \tag{9.4}
```

where the infimum is over $`u,v\in H^1(\Omega)`$ with equal traces on $`X=0`$ and zero traces on $`Y=0`$, with no condition on the other two sides. The singularity of $`Z^*`$ at the corner has disappeared from $`F_N`$.

## 10. Enclosure of $`\ell`$

Let $`J_T(P,R)=\frac12\int_0^T[P'^2+R'^2+P^2R^2]dt+\frac T2-P(T)`$. This is the part of $`J`$ on $`[0,T]`$, because $`\frac12\int_0^T(P'-1)^2-P(0)=\frac12\int_0^TP'^2+\frac T2-P(T)`$. Let $`m=-2\ell/3`$.

*Upper bound for $`m`$.* If $`P(0)=R(0)`$ and $`R(T)=0`$, extend $`P`$ with slope one and $`R`$ by zero. By Lemma 1(d), $`m\le J_T(P,R)`$.

*Lower bound for $`m`$.* $`m=J(U,V)\ge J_T(U,V)`$. Let $`(P,R)`$ be any polynomial pair with $`P(0)=R(0)`$, $`z=P+R`$, $`y=P-R`$. By (2.1), for every pair $`(P+\varphi,R+\psi)`$ with $`\varphi(0)=\psi(0)`$, $`J_T(P+\varphi,R+\psi)\ge J_T(P,R)+\mathcal L_p+\mathcal L_q+\int_0^T[p'^2+PRp^2+q'^2-PRq^2]`$ with

```math
\mathcal L_p=\int_0^T(-z''+PRz)p+(z'(T)-1)p(T)-z'(0)p(0),\qquad\mathcal L_q=\int_0^T(-y''-PRy)q+(y'(T)-1)q(T).
```

Suppose $`T\ge1`$, $`PR\ge\mathsf c\gt 0`$ on $`[0,1]`$ and $`PR\ge-\nu`$ on $`[0,T]`$, $`\nu\ge0`$. Let $`\mathsf G^2=\mathsf c\int_0^1p^2+\int_0^Tp'^2`$ and $`\mathsf s=\mathsf c^{-1}+T`$. Averaging $`|p(t)|\le|p(\sigma)|+\sqrt T\|p'\|`$ over $`\sigma\in[0,1]`$ gives $`\sup|p|\le\sqrt{\mathsf s}\,\mathsf G`$. So the $`p`$ part of the form is at least $`(1-\nu T\mathsf s)\mathsf G^2`$. For $`q`$, $`q^2\le t\int q'^2`$, so $`\int PRq^2\le\theta_1\int q'^2`$ with $`\theta_1=\int_0^TtPR\,dt+\nu T^2/2\geq\int_0^T t(PR)^+dt`$. With

```math
B_p=\|{-z''+PRz}\|_{L^1}+|z'(T)-1|+|z'(0)|,\qquad B_q=\sqrt T(\|{-y''-PRy}\|_{L^1}+|y'(T)-1|)
```

and $`\min_g(-bg+\kappa g^2)=-b^2/(4\kappa)`$,

```math
m\ge J_T(P,R)-\frac{\mathsf s\,B_p^2}{4(1-\nu T\mathsf s)}-\frac{B_q^2}{4(1-\theta_1)} .
```

`verify.py` takes $`T=5`$ and a pair of polynomials of degree 25 and 26 with coefficients in $`2^{-44}\mathbb Z`$ (in shifted Legendre form) from `certificate.json`. It bounds $`\|\cdot\|_{L^1}\le\sqrt T\|\cdot\|_{L^2}`$, integrates exactly, and gets $`\mathsf c`$ and $`\nu`$ from exact Bernstein coefficients. The result is

```math
0.64844062769985\le\ell\le0.64844062770006 .
```

The proposer's note states the sharper bracket $`0.6484406277000335174130\lt \ell\lt 0.6484406277000335174134`$. It lies inside. We do not use it.

## 11. Lower bound for $`F_N`$

Let $`(u,v)`$ be a polynomial pair with $`u=v`$ on $`X=0`$ and $`u=v=0`$ on $`Y=0`$. Put $`z=u+v`$ and $`y=u-v`$. For every competitor $`(u+\varphi,v+\psi)`$, (2.1) and Green's formula give

```math
F_N(u+\varphi,v+\psi)\ge F_N(u,v)+\mathcal L_p+\mathcal L_q+\int_\Omega[|\nabla p|^2+uvp^2+|\nabla q|^2-uvq^2],
```

```math
\mathcal L_p=\int_\Omega r_pp+\int_{Y=N}(z_Y-f_1)p+\int_{X=N}(z_X-f_2)p-\int_{X=0}z_Xp,\qquad r_p=-\Delta z+uvz,
```

```math
\mathcal L_q=\int_\Omega r_qq+\int_{Y=N}(y_Y-f_1)q+\int_{X=N}(y_X-f_2)q,\qquad r_q=-\Delta y-uvy .
```

We used $`uv^2\varphi+u^2v\psi=uv(zp-yq)`$. Here $`p=q=0`$ on $`Y=0`$ and $`q=0`$ on $`X=0`$. Put $`c_P=2N/\pi`$. The following hold for such functions.
1. $`\int_\Omega p^2\le c_P^2\int_\Omega p_Y^2`$, and the same for $`q`$ (free at $`Y=N`$).
2. $`\int_{Y=N}p^2dX\le N\int_\Omega p_Y^2`$.
3. On $`X=0`$ and on $`X=N`$: $`\int p^2dY\le\frac1N\int_\Omega p^2+2\int_\Omega|pp_X|\le c_V^2\int_\Omega|\nabla p|^2`$ with $`c_V^2=c_P^2/N+c_P`$. The same holds for $`q`$ on $`X=N`$.
4. Let $`X_1\in(0,N)`$ and $`\mathsf m(X)=2X`$ for $`X\lt X_1`$, $`\mathsf m=c_P`$ for $`X\gt X_1`$. Then $`\int_\Omega q^2\mathsf m^{-2}\le\int_\Omega|\nabla q|^2`$. This is Hardy's inequality in $`X`$ on $`(0,X_1)`$, where $`q`$ is free at $`X_1`$, and 1 on the rest.
5. $`\int_{Y=N}q^2X^{-1}dX\le\frac\pi2\int_\Omega|\nabla q|^2`$. This is (3.1) in the quarter disc of radius $`N`$ around the corner $`(0,N)`$, where $`q`$ vanishes on the side $`X=0`$. The disc quarter lies in $`\Omega`$.

So $`|\mathcal L_p|\le B_p\|\nabla p\|`$ and $`|\mathcal L_q|\le B_q\|\nabla q\|`$ with

```math
B_p=c_P\|r_p\|+\sqrt N\|z_Y-f_1\|_{Y=N}+c_V(\|z_X-f_2\|_{X=N}+\|z_X\|_{X=0}),
```

```math
B_q=\|\mathsf mr_q\|+\big(\tfrac\pi2\int_0^NX(y_Y-f_1)^2dX\big)^{1/2}+c_V\|y_X-f_2\|_{X=N} .
```

All norms are $`L^2`$ norms. Let $`uv\ge-\nu`$ on $`\Omega`$ with $`\nu\geq0`$. By 1, $`\int uvp^2\ge-\nu c_P^2\|\nabla p\|^2`$. From $`q(X,Y)^2\le X\int_0^Nq_X^2dX`$,
$`\int_\Omega uvq^2\le\theta_N\int q_X^2`$ with $`\theta_N=\sup_Y\int_0^NX\,uv\,dX+\nu N^2/2`$. If $`\nu c_P^2\lt 1`$ and $`\theta_N\lt 1`$, then

```math
F_N(u,v)\ \ge\ \inf F_N\ \ge\ F_N(u,v)-\frac{B_p^2}{4(1-\nu c_P^2)}-\frac{B_q^2}{4(1-\theta_N)} . \tag{11.1}
```

The weights in 4 and 5 are needed because $`y`$ has a weak singularity at the corner $`(0,N)`$. There $`y=0`$ on one side and $`y_Y=f_1\ne0`$ on the other.

**Evaluation.** The pairs are $`z=Y\sum z_{ij}P_i(X)P_j(Y)`$ and $`y=XY\sum w_{ij}P_i(X)P_j(Y)`$, with shifted Legendre polynomials on $`(0,N)`$ and coefficients in $`2^{-44}\mathbb Z`$. For $`N=6`$ there are $`24\times20`$ terms in each sum, for $`N=4`$ there are $`16\times14`$. All integrals of polynomials are exact rational numbers. We take $`X_1=\frac5{16}N`$. The integrals with $`Z^*`$ have closed forms. On $`Y=N`$ put $`R-X=N\mu^2`$. Then $`X=\frac N2(\mu^{-2}-\mu^2)`$ and $`Z^*_YdX=-\ell\sqrt N\mu^{-2}d\mu`$, with $`\mu`$ from $`1`$ to $`(\sqrt2-1)^{1/2}`$. On $`X=N`$ put $`Y=\frac N2(\mathsf q^2-\mathsf q^{-2})`$. Then $`Z^*_XdY=-\ell\sqrt{N/2}\,(1-\mathsf q^{-2})d\mathsf q`$, with $`\mathsf q`$ from $`1`$ to $`(1+\sqrt2)^{1/2}`$. So all moments $`\int X^jZ^*_YdX`$ and $`\int Y^jZ^*_XdY`$ are integrals of Laurent polynomials without the power $`-1`$. Further, with $`\operatorname{arsinh}1=\ln(1+\sqrt2)`$, on these sides

```math
\int(Z^*_Y)^2dX=\tfrac{\ell^2}4(\operatorname{arsinh}1+\tfrac12\ln2),\quad\int X(Z^*_Y)^2dX=\tfrac{\ell^2N}4(\sqrt2-\tfrac\pi4),\quad\int(Z^*_X)^2dY=\tfrac{\ell^2}4(\operatorname{arsinh}1-\tfrac\pi4).
```

These are evaluated in interval arithmetic with 1400 bits. The bounds $`\nu`$ and $`\theta_N`$ come from exact Bernstein coefficients on a subdivision, which enclose a polynomial on each patch. For $`\nu`$ the program bounds $`u/Y`$ and $`v/Y`$ on each patch and multiplies the ranges. The results, rounded outward, are

| $`N`$ | $`F_N(u,v)`$ | $`B_p\le`$ | $`B_q\le`$ | $`\theta_N\le`$ | $`\nu\le`$ | loss $`\le`$ | $`\inf F_N\ge`$ | $`\tau_N\le`$ | $`\Xi\ge`$ |
|---|---|---|---|---|---|---|---|---|---|
| 4 | [0.048448305, 0.048448306] | 0.027782 | 0.031636 | 0.429224 | 0.000434 | 0.000632 | 0.0478 | 0.017072 | 0.0307 |
| 6 | [0.049429428, 0.049429429] | 0.028658 | 0.025815 | 0.426348 | 0.000439 | 0.000498 | 0.0489 | 0.013928 | 0.0350 |

With (9.4) this proves $`\Xi\ge0.0350\gt 0`$ and completes the proof of the theorem. (The last column uses the unrounded values of the program, which give $`0.030745`$ and $`0.035005`$.) ∎

## 12. Remarks

**Size of $`\Xi`$ (floating point, not proved).** Two computations that share no input except $`\ell`$ and the element routine agree.
- *The quarter plane alone.* Spectral element values of $`\inf F_N`$ for $`N=4,6,8,12,16,24`$ are $`0.048448`$, $`0.049429`$, $`0.049830`$, $`0.050196`$, $`0.050376`$, $`0.050565`$. A fit in $`1,N^{-1/2},N^{-2}`$ gives the limit $`0.0513`$.
- *Box energies.* The quotient of the theorem was computed in the boxes $`6\times6`$ and $`5\times9`$ for eleven values of $`K`$ from $`10^4`$ to $`10^{10}`$. A fit in $`1,\delta^{1/3},\delta,\delta^{4/3}`$ through the last seven values gives $`0.0513`$ and $`0.0514`$, with largest residual $`4\cdot10^{-7}`$. Through the last four to six values both boxes give $`0.0513`$.

The powers in the fits are heuristic. The approach is slow, because the first correction is of relative order $`\delta^{1/3}=K^{-1/12}`$. In the box $`5\times9`$ the quotient is still negative at $`K=10^{10}`$. This does not contradict the theorem. We prove no upper bound for $`\Xi`$ close to $`0.0513`$.

**Why a computed critical point is the right object.** The box runs solve the Euler-Lagrange equations on the upper half of the box, with a Neumann condition at $`y=H/2`$. *If an exact critical pair of $`E`$ in the class of the question satisfies $`u\gt v\gt 0`$ in $`D`$, it is a minimiser.* Indeed, with $`\varrho=u^2+v^2`$, the functions $`z=u+v\gt 0`$ and $`y=u-v\gt 0`$ solve

```math
-\Delta z+(\varrho-1+(K-1)uv)z=0,\qquad-\Delta y+(\varrho-1-(K-1)uv)y=0 ,
```

$`z_x=0`$ on $`x=0`$ (this is the natural condition for equal traces) and $`y=0`$ on $`x=0`$. For smooth $`p`$ that vanish near the three exterior sides and smooth $`q`$ of compact support in $`D`$, integration by parts gives
$`\int[|\nabla p|^2+(\varrho-1+(K-1)uv)p^2]=\int z^2|\nabla(p/z)|^2`$ and $`\int[|\nabla q|^2+(\varrho-1-(K-1)uv)q^2]=\int y^2|\nabla(q/y)|^2`$. By density both forms are nonnegative, and (2.2) gives $`E(u+\varphi,v+\psi)\ge E(u,v)`$. A critical pair on the half box reflects to one on $`D`$. So restricting to the half box loses nothing if the pair is ordered. The computed pairs satisfy $`u\ge v`$ at all nodes. This supports the computation. It is not a certificate for the discrete energies.

**What was used.** Existence of $`S`$ and of the layer pair, and uniqueness of the layer pair, are part of the question. Uniqueness of $`S`$ is proved in Lemma 3(b). The uniqueness of the layer pair is in arXiv 1204.1038.

**Closest earlier result.** The proposer's note gives the expansion with error $`o(K^{-1/2})`$ and an upper bound of order $`K^{-2/3}`$ for the numerator. The base pair here is close to its trial pair, and the exact expansion (5.2) is its equation (8). New are the lower bound at the scale $`K^{-2/3}`$, the limit, its variational formula, its independence of the box, and its sign. The minimality principle behind (2.1) is known from arXiv 2110.00422, Theorem 4.
