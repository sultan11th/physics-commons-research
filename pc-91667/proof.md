# Infalling dust turns a Schwarzschild black hole into an exactly extremal Kerr black hole in finite time

## 0. Statement

Units are $`G=c=1`$, the signature is $`(-,+,+,+)`$, and there is no cosmological constant and no charge. The matter is dust, $`T=\rho\,u\otimes u`$ with $`\rho\ge 0`$ and $`g(u,u)=-1`$. Dust satisfies the weak, null, dominant and strong energy conditions. By scaling we take the final mass $`M_2=1`$, so the final rotation parameter is $`a=1`$.

**Conventions.** For a spacelike hypersurface with future unit normal $`T`$ the second fundamental form is $`k=\frac12 L_Tg`$. For a closed surface in it with outward unit normal $`\nu`$, $`H`$ is the mean curvature (positive for round spheres in flat space), $`L=T+\nu`$, and $`\theta_+=H+\mathrm{tr}_Sk`$, $`\theta_-=-H+\mathrm{tr}_Sk`$. A closed surface is trapped if both expansions are negative everywhere. $`J^-(\mathcal I^+)`$ is the set of points from which a future causal curve reaches arbitrarily large $`r`$ in the exactly Kerr asymptotic end.

**Theorem 1.** For every $`M_1\in(0,\frac15]`$ (that is $`0\lt M_1\le\frac15M_2`$) there are smooth, axisymmetric, asymptotically flat Einstein-dust data on $`Z_-\cong\mathbb R^3`$ with $`\rho\ge0`$ of compact support, equal to data of extremal Kerr with $`M=a=1`$ outside a compact set, whose maximal globally hyperbolic development $`\mathcal M`$ has these properties.

1. $`Z_-`$ contains no closed trapped surface.
2. To the future of $`Z_-`$ there is a spacelike Cauchy slice $`Z_*`$ and an open set meeting it that is isometric to a region of the Schwarzschild solution of mass $`M_1`$. This set contains a part of the future horizon $`R=2M_1`$ and trapped spheres $`R\lt 2M_1`$ just inside it. The sphere $`R=2M_1`$ in $`Z_*`$ is the outermost apparent horizon of $`Z_*`$.
3. Outside the first horizon the only matter is dust. The Komar angular momentum of the first horizon is $`0`$, that of the final horizon is $`1=M_2^2`$, and the difference is carried by the dust.
4. There is a sphere $`S`$, which lies to the future of a part of $`Z_*`$ and is disjoint from it, such that the event horizon from $`S`$ on is exactly the horizon $`\{r=1,\ v\ge0\}`$ of extremal Kerr, and the part of $`J^-(\mathcal I^+)`$ to the future of a Cauchy hypersurface $`\hat Z`$ through $`S`$ is exactly the exterior $`\{r\gt 1\}`$ of extremal Kerr to the future of $`\hat Z`$.
5. The region of item 2 lies inside the black hole, at a positive distance from $`J^-(\mathcal I^+)`$ within $`Z_*`$.

**Theorem 2.** The data can be chosen such that, in addition, all dust that carries angular momentum lies in $`J^-(\mathcal I^+)\cap Z_*`$, that is strictly outside the event horizon, when the first horizon is already present in $`Z_*`$. All of it has crossed the event horizon at $`S`$. So the whole angular momentum $`J=M_2^2`$ falls through the event horizon after the first black hole has formed. The energy of the dust that falls in with it, measured by the normal observers of the slice $`Z_0`$ of Section 5, is at least $`0.96\,M_2`$.

**Regularity.** The data on $`Z_-`$ are $`C^\infty`$. The maximal development is taken in the class of (D) with a Sobolev index $`s`$ that is fixed in advance and can be as large as wanted, so its metric is of class $`C^j`$ for any prescribed $`j`$. All pieces of it that are constructed below (the slab around $`Z_0`$, the first hole, the Kerr region) are $`C^\infty`$.

Theorem 1 uses short-time existence for one fixed smooth data set. Theorem 2 uses in addition that the existence time is uniform after rescaling (Section 9).

**Idea.** Take a slice of extremal Kerr that crosses the horizon at a sphere $`S`$. Keep the part outside $`S`$. Fill $`S`$ with a ball of dust at rest. The jump of the extrinsic data across $`S`$ is spread over a thin collar. It turns into dust that moves inward and carries all the angular momentum. The edge of the dust lies exactly on the horizon at this moment. Going back in time by a short time $`\tau`$, the edge is outside and there is no trapped surface. At the centre of this earlier slice, inside an exactly Schwarzschild annulus, a dust core just outside its Schwarzschild radius falls in, and a Schwarzschild hole forms before the edge reaches the horizon.

**Results used from the literature.**

- (D) Choquet-Bruhat and Friedrich, gr-qc/0605096, Theorem 2.1, Corollaries 2.2 and 2.5, Theorem 2.3: local existence, uniqueness, global hyperbolicity and a unique maximal development for Einstein-dust data $`(g,k,\rho,v)`$ with $`|v|\lt 1`$, $`\rho\ge0`$, where $`v`$ matters only on the support of $`\rho`$. The theorem is stated in Sobolev classes $`H_s`$. We fix $`s`$ as large as wanted, so the metric is of class $`C^{j}`$ with $`j`$ as large as wanted. In particular it is better than $`C^{1,1}`$. The existence of a unique maximal development for the physical fields ($`\rho`$ on spacetime and $`u`$ on the support of $`\rho`$) follows from the local geometric uniqueness in Corollary 2.5 in the same way as in vacuum. The theorem applies to the past as well, after $`(k,v)\to(-k,-v)`$.
- (V) Friedrich and Rendall, gr-qc/0002074, Section 3.1, for quasi-linear symmetric hyperbolic systems: uniqueness in lens-shaped regions, local existence, the energy estimates (they bound all $`H^m`$ norms as long as the $`C^1`$ norm is bounded, Remark 3 there), and $`C^\infty`$ solutions for $`C^\infty`$ data with an existence time that does not depend on the Sobolev index (Remark 4 there). Section 5.3: Cauchy stability for the harmonically reduced Einstein equations.
- (F) The reduction of the Einstein-dust equations to a symmetric hyperbolic system in coordinates and frames that move with the dust: the same paper, Section 4.2.3, system (4.48). Sections 5 and 9 use it.

As usual, a globally hyperbolic solution with data on an open subset of $`Z_-`$ (equal to the given ones) embeds isometrically in $`\mathcal M`$. This is the uniqueness part of (D), applied in domains of dependence.

## 1. Strict energy inequality gives dust

For $`(g,k)`$ put $`16\pi\mu=R-|k|^2+(\mathrm{tr}\,k)^2`$ and $`8\pi j_i=D_i\,\mathrm{tr}\,k-D^lk_{li}`$.

**Lemma 1.** If $`\mu\gt |j|`$ at a point, then $`v=j/\mu`$ and $`\rho=\mu(1-|v|^2)\gt 0`$ give $`T=\rho u\otimes u`$, $`u=(1-|v|^2)^{-1/2}(T+v)`$, and the constraint equations hold there. If $`\mu=0`$ and $`j=0`$, they hold with $`\rho=0`$.

*Proof.* The constraints are $`\mu=T(T,T)`$ and $`D^lk_{li}-D_i\mathrm{tr}\,k=8\pi T(T,e_i)`$. (The second follows from the Ricci identity $`\nabla_l\nabla_i T^l-\nabla_i\nabla_lT^l=\mathrm{Ric}(T,e_i)`$.) With $`W=(1-|v|^2)^{-1/2}`$ one has $`T(T,T)=\rho W^2=\mu`$ and $`T(T,e_i)=-\rho W^2v_i=-j_i`$. $`\square`$

## 2. The filling

Let $`(\varrho,z,\varphi)`$ be cylindrical coordinates in the unit ball, $`\mathsf r=\sqrt{\varrho^2+z^2}`$, and for functions $`\eta(\mathsf r)`$, $`\Phi(\mathsf r)\gt 0`$ put

```math
g=\Phi^4G,\qquad G=F(d\varrho^2+dz^2)+\frac{4\varrho^2}{F}d\varphi^2,\qquad F=2-\varrho^2\eta(\mathsf r).\tag{2.1}
```

**Lemma 2.** There are smooth functions $`\eta,\Phi`$ on $`(0,1]`$ (smooth also slightly beyond $`1`$) and numbers $`\mathsf a,\mathsf b\gt 0`$ with the following properties. (i) $`\eta=0`$ for $`\mathsf r\le\frac14`$, $`\Phi=\mathsf a+\mathsf b/\mathsf r`$ for $`\mathsf r\le\frac6{25}`$, $`\mathsf b/\mathsf a\lt \frac1{10}`$, and $`M_F:=2\sqrt2\,\mathsf a\mathsf b\in(\frac15,\frac{21}{100})`$. For $`\mathsf b/\mathsf a\lt \mathsf r\le\frac6{25}`$ the metric is the time-symmetric slice of the Schwarzschild solution of mass $`M_F`$, and its area radius $`x=\sqrt2\,\mathsf r\Phi^2`$ takes all values in $`(2M_F,x_1]`$ with $`x_1\gt \frac12`$. (ii) On the unit sphere, $`\varrho=\sin\theta`$, $`z=\cos\theta`$, $`g`$ induces $`\gamma_0=\Sigma d\theta^2+\frac{4\sin^2\theta}{\Sigma}d\varphi^2`$ with $`\Sigma=1+\cos^2\theta`$. (iii) $`R(g)\ge0`$ for $`\mathsf r\gt \mathsf b/\mathsf a`$, and $`R(g)\gt 0`$ for $`\frac14\le\mathsf r\le1`$. (iv) The spheres $`\mathsf r=`$ const with $`\mathsf b/\mathsf a\lt \mathsf r\le1`$ have $`H\gt 0`$, and on the unit sphere $`H=H_F:=\frac6{5\sqrt\Sigma}`$.

*Proof.* *Smoothness at the axis.* $`\frac4F-F=\varrho^2\eta\frac{4-\varrho^2\eta}{2-\varrho^2\eta}`$, so $`G=F\delta+\eta\frac{4-\varrho^2\eta}{2-\varrho^2\eta}(\varrho^2d\varphi)^2`$, and $`\varrho^2d\varphi`$ is a smooth form.

*Formulas.* The area density of the sphere $`\mathsf r=`$ const is $`2\Phi^4\mathsf r^2\sin\theta`$ for every $`F`$. Hence

```math
H=\Phi^{-2}F^{-1/2}\Big(\frac2{\mathsf r}+\frac{4\Phi'}{\Phi}\Big).\tag{2.2}
```

With $`S=-(\Phi''+2\Phi'/\mathsf r)`$ a direct computation (checked symbolically in `verify.py`) gives

```math
F\,\Phi^5R(g)=N:=8S+\frac{4F_{\mathsf r}\Phi'}{F}+2\Phi\Big(\frac{F_\varrho}{\varrho F}-\frac{|\nabla F|^2}{4F^2}\Big),\tag{2.3}
```

where $`\nabla`$ is the flat gradient. Only first derivatives of $`F`$ occur. With $`u=\sin^2\theta`$ one has $`F_{\mathsf r}=-(2\mathsf r\eta+\mathsf r^2\eta')u`$, $`F_\varrho/\varrho=-(2\eta+\mathsf r\eta'u)`$, $`|\nabla F|^2=F_{\mathsf r}^2+4\mathsf r^2\eta^2u(1-u)`$.

*Piecewise choice.* Let $`\eta_0=0`$ on $`(0,\frac14]`$, $`\eta_0=\frac{26}5(\mathsf r-\frac14)`$ on $`[\frac14,\frac12]`$, $`\eta_0=\frac85-\frac35\mathsf r`$ on $`[\frac12,1]`$. Let $`S_0=0`$ for $`\mathsf r\lt \frac14`$, $`S_0=\frac{61}{20}\mathsf r^2`$ on $`[\frac14,\frac12)`$, $`S_0=\frac{37}{100}`$ on $`[\frac12,1]`$. Let $`\Phi_0`$ be the solution of $`-(\mathsf r^2\Phi')'=\mathsf r^2S_0`$ with $`\Phi_0(1)=1`$, $`\Phi_0'(1)=-\frac15`$. It is an explicit function: a polynomial in $`\mathsf r`$ plus a multiple of $`1/\mathsf r`$ on each piece, and $`\Phi_0=\mathsf a_0+\mathsf b_0/\mathsf r`$ on $`(0,\frac14]`$ with

```math
\mathsf b_0=\tfrac15-\int_{1/4}^1\mathsf r^2S_0\,d\mathsf r=0.07361\ldots,\qquad \mathsf a_0=0.98342\ldots,\qquad 2\sqrt2\,\mathsf a_0\mathsf b_0=0.2047\ldots
```

Let $`N_0`$ be $`N`$ for $`\eta_0,\Phi_0,S_0`$ with one-sided derivatives. `verify.py` proves $`N_0\gt 0`$ on $`[\frac14,1]\times\{0\le u\le1\}`$ with interval arithmetic, on both closed pieces, with the left and the right values at $`\mathsf r=\frac12`$. So $`N_0\ge\nu_0`$ for some $`\nu_0\gt 0`$.

*Smoothing.* For fixed $`\mathsf r,u`$ and $`\eta,\Phi,\Phi',S`$, $`N`$ is a concave function of the number $`\eta'`$ (the only quadratic term is $`-\Phi\,\mathsf r^4u^2\eta'^2/(2F^2)`$), and it increases in $`S`$. Take smooth functions $`\eta_\delta\to\eta_0`$ uniformly, with $`\eta_\delta=0`$ for $`\mathsf r\le\frac14`$, $`\eta_\delta=\eta_0`$ near $`1`$, such that $`\eta_\delta'(\mathsf r)`$ lies up to an error $`o(1)`$ between the values of the one-sided derivatives of $`\eta_0`$ at points at distance $`o(1)`$ from $`\mathsf r`$. Take smooth $`S_\delta\ge0`$ with $`S_\delta=0`$ for $`\mathsf r\le\frac6{25}`$, $`S_\delta=S_0`$ near $`1`$, $`\int_0^1|S_\delta-S_0|\,d\mathsf r\to0`$ and $`S_\delta(\mathsf r)\ge\sup\{S_0(\mathsf r'):|\mathsf r'-\mathsf r|\le\epsilon_\delta,\ \mathsf r'\in[\frac14,1]\}-o(1)`$ for $`\mathsf r\ge\frac14`$, with $`\epsilon_\delta\to0`$ larger than the scale of smoothing of $`\eta_\delta`$. So $`S_\delta`$ rises from $`0`$ to about $`S_0(\frac14)`$ in a short interval just below $`\mathsf r=\frac14`$, and it falls from $`S_0(\frac12^-)`$ to $`\frac{37}{100}`$ just above $`\mathsf r=\frac12`$. Both intervals shrink to points as $`\delta\to0`$, so these changes do not contribute to the limit of the integral. Let $`\Phi_\delta`$ solve $`-(\mathsf r^2\Phi')'=\mathsf r^2S_\delta`$ with the same values at $`1`$. Then $`\Phi_\delta\to\Phi_0`$ in $`C^1([\frac1{10},1])`$. Near $`\mathsf r=\frac14`$ the value $`\eta'=0`$ also occurs with $`\eta=0`$, and there $`N=8S\gt 0`$. At all other points $`\eta'_\delta`$ lies between two values for which $`N\ge\nu_0-o(1)`$, with $`S`$ at least the value used for $`N_0`$. By concavity $`N\ge\nu_0/2`$ on $`[\frac14,1]`$ for small $`\delta`$. (Near $`\frac14`$ replace $`\nu_0`$ by the minimum of $`\nu_0`$ and $`8S_0(\frac14)`$.) For $`\mathsf r\le\frac14`$, $`F=2`$ and $`N=8S_\delta\ge0`$. This proves (iii). For $`\mathsf r\le\frac6{25}`$, $`\Phi_\delta=\mathsf a+\mathsf b/\mathsf r`$ with $`\mathsf a,\mathsf b`$ close to $`\mathsf a_0,\mathsf b_0`$. We fix a small $`\delta`$.

(i) $`2\Phi^4\delta`$ with $`\Phi=\mathsf a+\mathsf b/\mathsf r`$ is the Schwarzschild slice in isotropic coordinates $`\sqrt2\mathsf a^2\mathsf r`$, with mass $`2\sqrt2\mathsf a\mathsf b`$. It has its minimal sphere at $`\mathsf r=\mathsf b/\mathsf a`$. The bounds hold for $`\mathsf a_0,\mathsf b_0`$ with room to spare (`verify.py`), so also after smoothing.

(ii) $`\Phi(1)=1`$ and $`\eta(1)=1`$, so $`F=2-\sin^2\theta=\Sigma`$.

(iv) On the unit sphere (2.2) gives $`(2-\frac45)/\sqrt\Sigma`$. In general $`H\gt 0`$ iff $`-\mathsf r\Phi'\lt \frac12\Phi`$. For $`\mathsf b/\mathsf a\lt \mathsf r\le\frac6{25}`$ this is $`\mathsf b\lt \mathsf a\mathsf r`$. For $`\mathsf r\ge\frac6{25}`$ note $`\Phi\ge1`$, because $`\Phi'\lt 0`$, and $`-\mathsf r^2\Phi'`$ does not decrease. Up to errors $`o(1)`$ it is at most $`0.0921`$ for $`\mathsf r\le\frac12`$ and at most $`\frac15`$ for $`\mathsf r\le1`$. So $`-\mathsf r\Phi'\le0.0921\cdot\frac{25}6+o(1)\lt 0.39`$ for $`\mathsf r\le\frac12`$ and $`-\mathsf r\Phi'\le\frac25`$ for $`\mathsf r\ge\frac12`$. $`\square`$

**The ball.** In the annulus of Lemma 2 (i) use the area radius $`x`$. There $`g=\frac{dx^2}{1-2M_F/x}+x^2d\Omega^2`$. Fix $`x_c\in(2M_F,x_1)`$. Replace the metric for $`x\lt x_c`$ by

```math
\frac{dx^2}{1-2m(x)/x}+x^2d\Omega^2,\qquad m'\ge0,\quad m=M_F\text{ for }x\ge x_c,\quad m=\text{const}\cdot x^3\text{ for }x\le(1-\delta')x_c,
```

with $`m'=4\pi x^2\rho_0`$ and $`\rho_0`$ smooth and nonincreasing. For small $`\delta'`$, $`2m/x\le2M_F/((1-\delta')x_c)\lt 1`$. This metric has $`R=4m'/x^2\ge0`$, it is smooth at the centre, and the spheres $`x=`$ const have $`H=\frac2x\sqrt{1-2m/x}\gt 0`$. Call the resulting smooth axisymmetric metric on the closed unit ball $`g_F`$. So $`R(g_F)\ge0`$ everywhere, $`R(g_F)\gt 0`$ for $`\mathsf r\ge\frac14`$, and the ball is foliated by spheres with $`H\gt 0`$. The sphere with area radius $`x`$ is called $`\{x\}`$, for $`x\le x_1`$.

## 3. A slice of extremal Kerr through the horizon

Extremal Kerr in ingoing coordinates $`(v,r,\theta,\varphi)`$, with $`\Sigma=r^2+\cos^2\theta`$, $`\Delta=(r-1)^2`$, $`A=(r^2+1)^2-\Delta\sin^2\theta`$:

```math
g=-\Big(1-\frac{2r}\Sigma\Big)dv^2+2dv\,dr-\frac{4r\sin^2\theta}{\Sigma}dv\,d\varphi-2\sin^2\theta\,dr\,d\varphi+\Sigma d\theta^2+\frac{A\sin^2\theta}{\Sigma}d\varphi^2,
```

```math
\Sigma g^{vv}=\sin^2\theta,\quad \Sigma g^{vr}=r^2+1,\quad \Sigma g^{rr}=\Delta,\quad \Sigma g^{v\varphi}=\Sigma g^{r\varphi}=1,\quad \Sigma g^{\theta\theta}=1,\quad \Sigma g^{\varphi\varphi}=\sin^{-2}\theta .
```

The field $`-\partial_r`$ is null and future directed. Let $`c(r)\in[0,\frac1{50}]`$ be smooth and nonincreasing, $`c=\frac1{50}`$ for $`r\le2`$, $`c=0`$ for $`r\ge3`$. Put

```math
w=\frac{r^2+1}{\Delta+c},\qquad F_K(r)=\int_1^rw,\qquad Z_K=\{v=F_K(r),\ r\gt 1-c_0\},
```

with a small $`c_0\gt 0`$. So $`w(1)=100=:B`$.

**Lemma 3.** (i) $`Z_K`$ is spacelike, asymptotically flat for $`r\to\infty`$, and $`F_K`$ increases. (ii) The spheres $`r=`$ const in $`Z_K`$ have $`\theta_+\gt 0`$ for $`r\neq1`$ and $`\theta_+=0`$ for $`r=1`$ (for $`r\ge1-c_0`$, $`c_0`$ small). (iii) At $`S=\{r=1,v=0\}`$ the induced metric is $`\gamma_0`$, and

```math
H=h:=\frac{2}{\sqrt{\Sigma(4B-\sin^2\theta)}},\quad \mathrm{tr}_Sk=-h,\quad \zeta:=k(\nu,\cdot)|_{TS},\quad \zeta_\theta=-\frac{\sin\theta\cos\theta}{4B-\sin^2\theta},\quad |\zeta_\varphi|=\frac{2\sin^2\theta}{\Sigma^2}.
```

(iv) $`H_F\gt h`$, and $`|(h,\zeta)|:=\sqrt{h^2+|\zeta|^2}\le0.914\,(H_F-h)`$. Moreover $`h\le0.0912\,(H_F-h)`$.

*Proof.* (i) $`Z_K`$ is spacelike iff $`\sin^2\theta-2w(r^2+1)+w^2\Delta\lt 0`$. Here $`2w(r^2+1)-w^2\Delta=(r^2+1)^2\frac{\Delta+2c}{(\Delta+c)^2}`$. Since $`c\le\frac1{50}`$, $`r^2+1\ge\Delta+c`$ for $`r\ge1-c_0`$, and $`r^2+1\gt 1`$, so $`(r^2+1)^2(\Delta+2c)\gt (\Delta+c)(\Delta+c)`$. (For $`c=0`$ the quotient is $`(r^2+1)^2/\Delta\gt 1`$.) For $`r\ge3`$ the slice is a slice $`t=`$ const of Boyer-Lindquist coordinates, which is asymptotically flat with $`k=O(r^{-3})`$. $`w\gt 0`$.

(ii) Let $`X`$ be a vector field normal to the sphere $`(v,r)=`$ const. Its dual is a combination of $`dv`$ and $`dr`$. As $`g^{v\theta}=g^{r\theta}=0`$, it has no $`\theta`$-component, and by axial symmetry its $`\varphi`$-component has no divergence. The area density of the spheres is $`\sqrt A\sin\theta`$ and depends on $`r`$ only. So the expansion along $`X`$ is $`X^r\,\partial_r\ln\sqrt A`$, and $`\partial_rA=4r(r^2+1)-2(r-1)\sin^2\theta\gt 0`$. For the null normal $`L^\flat=\alpha dv+\beta dr`$ one has $`\alpha^2\sin^2\theta+2\alpha\beta(r^2+1)+\beta^2\Delta=0`$. The two roots are $`\alpha\sin^2\theta=\beta(-(r^2+1)\pm\sqrt A)`$. They are distinct because $`A\gt 0`$. Since $`-\partial_r`$ is future null and $`L`$ is not parallel to it, $`-\beta=g(L,-\partial_r)\lt 0`$. The upper sign gives

```math
\alpha=-\frac{\beta\Delta}{r^2+1+\sqrt A},\qquad L^r=\frac{\alpha(r^2+1)+\beta\Delta}{\Sigma}=\frac{\beta\Delta\sqrt A}{\Sigma(r^2+1+\sqrt A)}\ge0,
```

with equality only at $`r=1`$. The lower sign gives $`L^r=\alpha\sqrt A/\Sigma\lt 0`$. So the upper sign is the outward normal.

(iii) At $`r=1`$: $`A=4`$, $`\partial_r\ln\sqrt A=1`$. The normal is $`T^\flat=-N(dv-B\,dr)`$ with $`N^{-2}=(4B-\sin^2\theta)/\Sigma`$, so $`T^r=-2N/\Sigma`$. By (ii) $`L^r=0`$, hence $`\nu^r=2N/\Sigma`$ and $`H=\nu^r=h`$, $`\mathrm{tr}_Sk=-h`$. The torsion is a direct computation with $`L=N^{-1}(\partial_v+\frac12\partial_\varphi)`$ (checked symbolically in `verify.py`). With $`g_{\varphi\varphi}=4\sin^2\theta/\Sigma`$ the $`\varphi`$-part has square $`\sin^2\theta/\Sigma^3`$.

(iv) $`4B-\sin^2\theta\ge399`$ and $`\Sigma\ge1`$. So $`\sqrt\Sigma(H_F-h)\ge1.2-2/\sqrt{399}\gt 1.0998`$, $`\Sigma h^2\le\frac4{399}`$, $`\Sigma|\zeta|^2=\frac{\sin^2\theta}{\Sigma^2}+\zeta_\theta^2\le1+\frac1{4\cdot399^2}`$. The quotient is less than $`0.914`$, and $`\sqrt\Sigma h\le2/\sqrt{399}\lt 0.1002`$, while $`0.1002/1.0998\lt 0.0912`$. $`\square`$

## 4. The collar

Let $`\sigma=\frac1{20}`$, $`\chi_1'(X)=c_0'\exp(-\frac1X-\frac1{1-X})`$ on $`(0,1)`$ and $`0`$ elsewhere, normalised to $`\int\chi_1'=1`$, $`\chi_1(X)=\int_{-\infty}^X\chi_1'`$, and

```math
\chi(X)=(1-\sigma)\chi_1(X)+\sigma\chi_1(X-\tfrac12).
```

So $`\chi`$ goes from $`0`$ to $`1`$ on $`[0,\frac32]`$, $`\chi'\gt 0`$ on $`(0,\frac32)`$, and $`\chi'\ge(1-\sigma)\chi_1'`$.

**Lemma 4.** Let $`a(X,p)`$ be smooth on $`[0,\frac12]\times P`$. Then $`\int_0^Xe^{-1/x}a(x,p)dx=e^{-1/X}X^2\tilde a(X,p)`$ with $`\tilde a`$ smooth on $`[0,\frac12]\times P`$.

*Proof.* Substitute $`x=X/(1+Xy)`$, so that $`-\frac1x=-\frac1X-y`$ and $`dx=-X^2(1+Xy)^{-2}dy`$. Then $`\tilde a(X,p)=\int_0^\infty e^{-y}a(\frac X{1+Xy},p)(1+Xy)^{-2}dy`$. All derivatives in $`X\ge0`$ and $`p`$ are bounded by polynomials in $`y`$ times $`e^{-y}`$, so one may differentiate under the integral. $`\square`$

Identify $`S\subset Z_K`$ with the unit sphere $`\partial\bar{\mathbb B}`$ by $`(\theta,\varphi)`$. Both carry $`\gamma_0`$. Let $`s`$ be the distance from $`S`$, positive inwards. In Gaussian coordinates the Kerr data on $`Z_K`$ are $`ds^2+\gamma_K(s)`$, $`k_K`$ for $`|s|\lt \delta_0`$, and the filling is $`ds^2+\gamma_F(s)`$ for $`0\le s\lt \delta_0`$, with $`\gamma_K(0)=\gamma_F(0)=\gamma_0`$. Put $`Q=\partial_s\gamma_F-\partial_s\gamma_K`$, a smooth $`s`$-dependent tensor on the sphere. Since $`H=-\frac12\mathrm{tr}_\gamma\partial_s\gamma`$ (the outward normal is $`-\partial_s`$), $`-\frac12\mathrm{tr}_{\gamma_0}Q(0)=H_F-h`$.

**Construction.** Let $`0\lt 2\delta_1\lt \delta_0`$, with $`\{s\le2\delta_1\}\subset\{\mathsf r\ge\frac12\}`$ in the ball, and let $`\psi(s)`$ be a fixed cutoff, $`1`$ for $`s\le\delta_1`$ and $`0`$ for $`s\ge2\delta_1`$. For small $`\varepsilon`$ (with $`\frac32\varepsilon\lt \delta_1`$) define $`(g_\varepsilon,k_\varepsilon)`$ on $`Z_0\cong\mathbb R^3`$ as follows.

- Outside $`S`$ ($`s\le0`$, $`r\ge1`$): the Kerr data on $`Z_K`$.
- For $`0\le s\le\delta_1`$: $`g=ds^2+\gamma`$, $`\gamma=\gamma_K+q`$, $`q(s)=\int_0^s\chi(\sigma'/\varepsilon)Q(\sigma')d\sigma'`$, and $`k=(1-\chi_1(s/\varepsilon))k_K`$.
- For $`s\ge\frac32\varepsilon`$ the same $`\gamma`$ equals $`\gamma_F+D_\varepsilon`$ with the $`s`$-independent tensor $`D_\varepsilon=-\int_0^{3\varepsilon/2}(1-\chi(\sigma'/\varepsilon))Q\,d\sigma'=O(\varepsilon)`$ in every $`C^m`$. For $`s\ge\delta_1`$ put $`\gamma=\gamma_F+\psi(s)D_\varepsilon`$, $`k=0`$. Beyond $`s=2\delta_1`$ the metric is $`g_F`$.

**Lemma 5.** There is $`\varepsilon_0`$ such that for $`0\lt \varepsilon\lt \varepsilon_0`$ the pair $`(g_\varepsilon,k_\varepsilon)`$ is smooth and axisymmetric on $`Z_0`$, and on the open ball bounded by $`S`$ we have $`\mu\ge0`$, $`|j|\le0.97\mu`$, and $`\mu\gt 0`$ for $`\mathsf r\ge\frac14`$. The fields $`v=j/\mu`$ (and $`v=0`$ where $`k=0`$) and $`\rho=\mu(1-|v|^2)`$ on the open ball extend smoothly to $`S`$, $`\rho`$ vanishes to infinite order at $`S`$, $`\rho\ge0`$, and $`\rho\gt 0`$ for $`\frac14\le\mathsf r\lt 1`$. Together with $`\rho=0`$ outside $`S`$ and any smooth extension of $`v`$ with $`|v|\lt 1`$ they are smooth Einstein-dust data. With $`X=s/\varepsilon`$, the fields $`v`$ converge as $`\varepsilon\to0`$, in $`C^m`$ in the variables $`(X,\theta,\varphi)`$ on $`X\ge0`$ for every $`m`$, to

```math
v_\infty(X,\theta)=\frac{\chi_1'(X)}{\chi'(X)}\,\frac{h\,\partial_s-\zeta^\sharp}{H_F-h}\quad(0\le X\le1),\qquad v_\infty=0\quad(X\ge1).
```

*Proof.* *Smoothness.* $`\chi`$ and $`\chi_1`$ vanish to infinite order at $`X=0`$, so the definitions fit smoothly at $`s=0`$. At $`s=\delta_1`$ they fit because $`\gamma=\gamma_F+D_\varepsilon`$ on both sides and $`k=0`$ for $`s\ge\varepsilon`$.

*Constraint quantities.* For $`ds^2+\gamma(s)`$, with $`K_\gamma`$ the Gauss curvature and $`A=-\frac12\partial_s\gamma`$ the second fundamental form with respect to $`-\partial_s`$, the Gauss and Riccati equations give $`R=2K_\gamma-H^2-|A|^2+2\partial_sH`$. In $`2\partial_sH=-\mathrm{tr}_\gamma\partial_s^2\gamma+|\partial_s\gamma|^2_\gamma`$ the only term without a uniform bound comes from $`\partial_s^2\gamma=\partial_s^2\gamma_K+\chi\,\partial_sQ+\varepsilon^{-1}\chi'Q`$. In $`8\pi j=d\,\mathrm{tr}\,k-\mathrm{div}\,k`$ the only terms without a uniform bound come from $`\partial_sk`$. In the $`s`$-component the contributions of $`\partial_sk_{ss}`$ cancel. So

```math
16\pi\mu=\frac{\chi'}\varepsilon(-\mathrm{tr}_\gamma Q)+E,\qquad 8\pi j=\frac{\chi_1'}\varepsilon\big(-\mathrm{tr}_\gamma k_K\,\partial_s+k_K(\partial_s,\cdot)^\sharp\big)+E'.\tag{4.1}
```

Here $`E`$ and $`E'`$ are smooth functions of $`s,\theta`$, $`\chi`$, $`\chi_1`$, $`q`$ and the first two tangential derivatives of $`q`$. They vanish when $`\chi=\chi_1=0`$ and $`q=0`$, because the Kerr data solve the vacuum constraints. At $`s=0`$ one has $`-\mathrm{tr}_{\gamma}Q=2(H_F-h)`$, $`-\mathrm{tr}_\gamma k_K=h`$, and $`k_K(\partial_s,\cdot)=-\zeta`$ since $`\partial_s=-\nu`$. For $`\gamma`$ instead of $`\gamma_0`$ these change by $`O(s)`$.

*Region $`0\lt X\le\frac12`$.* Here $`\chi=(1-\sigma)\chi_1`$. By Lemma 4, $`\chi_1=\chi_1'X^2a_1(X)`$ and $`q=\varepsilon\chi_1'X^2a_2(X,\theta,\varepsilon)`$ with $`a_1,a_2`$ smooth up to $`X=0`$ and $`\varepsilon=0`$. By Hadamard's lemma $`E`$ and $`E'`$ are $`\chi_1'X^2`$ times smooth functions of $`(X,\theta,\varepsilon)`$. Dividing (4.1) by $`\chi_1'/\varepsilon`$, $`\mu`$ and $`j`$ are $`\chi_1'/\varepsilon`$ times smooth functions of $`(X,\theta,\varepsilon)`$ on $`[0,\frac12]\times S^2\times[0,\varepsilon_0]`$, with the values $`(1-\sigma)(H_F-h)/8\pi\gt 0`$ and $`(h\partial_s-\zeta^\sharp)/8\pi`$ at $`\varepsilon=0`$. So $`v`$ is smooth there, including $`X=0`$ and $`\varepsilon=0`$, with the stated limit, because $`\chi_1'/\chi'=1/(1-\sigma)`$ on this interval.

*Region $`\frac12\le X\le1`$.* Here $`\chi'`$ has a positive minimum, since $`\chi_1'(X)\gt 0`$ for $`X\lt 1`$ and $`\chi_1'(X-\frac12)\gt 0`$ for $`X\gt \frac12`$. So (4.1) gives $`\mu=\frac{\chi'}{8\pi\varepsilon}(H_F-h+O(\varepsilon))`$ with all derivatives, and $`v\to v_\infty`$.

*Region $`X\ge1`$.* Here $`k=0`$, so $`j=0`$ and $`v=0`$, and $`16\pi\mu=R`$. At $`X=1`$ the field $`v_\infty`$ is smooth since $`\chi_1'`$ is flat and $`\chi'(1)\gt 0`$. Beyond $`s=2\delta_1`$, $`R=R(g_F)`$. It remains to see $`R\gt 0`$ for $`s\le2\delta_1`$. Let $`R_0\gt 0`$ be the minimum of $`R(g_F)`$ on $`\{s\le2\delta_1\}`$. For $`1\le X\le\frac32`$, $`E`$ differs from $`R(ds^2+\gamma_F)`$ by at most $`C_1(1-\chi+\varepsilon)`$, because for $`\chi=\chi_1=1`$ and $`q=\gamma_F-\gamma_K`$ it is exactly this curvature, and $`|q-(\gamma_F-\gamma_K)|\le C\varepsilon`$ with tangential derivatives. Choose $`X_0\lt \frac32`$ with $`C_1(1-\chi(X_0))\lt R_0/4`$. For $`X\ge X_0`$ and small $`\varepsilon`$ we get $`R\ge\frac12R_0`$, since the first term in (4.1) is nonnegative. For $`1\le X\le X_0`$ the first term is at least a constant times $`1/\varepsilon`$. For $`\frac32\varepsilon\le s\le2\delta_1`$ the metric is $`g_F`$ plus $`O(\varepsilon)`$ in $`C^2`$, so $`R\gt 0`$.

*The bound.* By Lemma 3 (iv) and $`\chi'\ge(1-\sigma)\chi_1'`$, $`|v_\infty|\le0.914/0.95\lt 0.963`$. By uniform convergence $`|v|\le0.97`$ for small $`\varepsilon`$. On $`0\lt X\le\frac12`$ positivity of $`\mu`$ follows from the smooth representation. The density $`\rho`$ is $`\chi_1'`$ times a smooth function near $`S`$, so it is flat at $`S`$. Lemma 1 gives the constraints. $`\square`$

**Lemma 6 (leaves of $`Z_0`$).** If $`\delta_1`$ is small enough (independently of $`\varepsilon`$), there are $`c_1,c_3\gt 0`$, independent of $`\varepsilon`$, such that for small $`\varepsilon`$ the following holds. Let $`\hat r`$ be the function on $`\{s\lt \delta_1\}\cup\{r\ge1\}`$ that equals the Kerr coordinate $`r`$ of $`Z_K`$ (as a function of $`(s,\theta)`$ for $`s\ge0`$). The level sets of $`\hat r`$ with $`\hat r\gt 1-c_1`$ are spheres with $`\theta_+\gt 0`$ with respect to $`(g_\varepsilon,k_\varepsilon)`$, except $`S=\{\hat r=1\}`$, where $`\theta_+=0`$. The spheres that foliate the ball inside $`\mathsf r=1-c_3`$ have $`\theta_+=H\gt 0`$. The sets $`\{\hat r\gt 1-c_1\}`$ and $`\{\mathsf r\lt 1-c_3\}`$ cover $`Z_0`$ and overlap.

*Proof.* For $`r\gt 1`$ this is Lemma 3 (ii). On $`S`$ the data and their first derivatives are those of Kerr. Let $`0\lt s\le\delta_1`$. We have $`\hat r=1`$ on $`s=0`$ and $`\partial_s\hat r=-h\lt 0`$ there, so the level sets are graphs $`s=s(\theta)`$ whose unit normal is $`-\partial_s+O(s)`$. The number $`\theta_+`$ at a point is a smooth function of $`(g,\partial g,k)`$ there, for the fixed function $`\hat r`$, affine in $`(\partial g,k)`$. Compared with Kerr, $`g`$ and its tangential derivatives change by $`q,\partial q=O(s\chi)`$, $`\partial_sg`$ changes by $`\chi Q`$, and $`k`$ changes by $`-\chi_1k_K`$. With $`\theta_+=H+\mathrm{tr}_Sk`$ and $`\chi_1\le\chi/(1-\sigma)`$,

```math
\theta_+\ge\theta_+^{Kerr}+\chi(H_F-h)+\chi_1h-C_2s\chi\ge\chi(H_F-h-C_2s),
```

where $`C_2`$ does not depend on $`\varepsilon`$ or $`\delta_1`$. We used $`\theta_+^{Kerr}\ge0`$, which holds on both sides of $`r=1`$ by Lemma 3 (ii). This is positive if $`C_2\delta_1\lt \min(H_F-h)`$. We also take $`\delta_1`$ so small that $`\partial_s\hat r\lt 0`$ for $`0\le s\le\delta_1`$. Let $`1-c_1`$ be the maximum of $`\hat r`$ on $`\{s=\delta_1\}`$. Then the level sets with $`1-c_1\lt \hat r\le1`$ are graphs over the sphere in $`\{0\le s\lt \delta_1\}`$, and $`\{\hat r\gt 1-c_1\}`$ contains a set $`\{0\le s\lt \delta_2\}`$ with $`\delta_2\gt 0`$. Choose $`c_3`$ with $`\{\mathsf r\ge1-2c_3\}\subset\{s\lt \delta_2\}`$. The number $`s`$ has a positive lower bound on $`\{\mathsf r\le1-c_3\}`$. So for small $`\varepsilon`$ this ball lies in $`\{s\ge\frac32\varepsilon\}`$, where $`k=0`$ and the metric is $`O(\varepsilon)`$-close in $`C^1`$ to $`g_F`$ and equal to $`g_F`$ for $`s\ge2\delta_1`$. Section 2 gives $`H\gt 0`$. $`\square`$

Fix $`\delta_1`$. In Theorem 1 one value of $`\varepsilon`$ is fixed from now on.

## 5. The development of $`Z_0`$

**Comoving form.** Let $`(g,\rho,u)`$ solve the Einstein-dust equations near a spacelike slice, with $`\rho\ge0`$ and a unit timelike geodesic field $`u`$ that is the dust velocity where $`\rho\gt 0`$. Choose an orthonormal frame $`e_0=u,e_1,e_2,e_3`$ that is parallel along $`u`$, and coordinates $`(t',y)`$ with $`y`$ constant along $`u`$ and $`u=w(y)\,\partial_{t'}`$, where $`w\gt 0`$ is a given function and the slice is $`t'=0`$. Let

```math
U=(e^\mu{}_a,\ \Gamma_b{}^i{}_j,\ E_{ij},\ B_{ij},\ \rho)
```

be the frame coefficients, connection coefficients, electric and magnetic parts of the Weyl tensor and the density. By (F), $`U`$ satisfies the system (4.48) of Friedrich and Rendall (they take $`w=1`$, and a function $`w(y)`$ only changes coefficients). The equations are the torsion and curvature identities in the direction $`e_0`$, the Bianchi identities $`P_{ij}=Q_{ij}=0`$, and $`u(\rho)+\rho\,\mathrm{div}\,u=0`$. They hold also where $`\rho=0`$, since there is no division by $`\rho`$.

*The system is symmetric hyperbolic, and a hypersurface is spacelike for it if it is spacelike for $`g`$.* The equations for $`e,\Gamma,\rho`$ contain derivatives along $`e_0`$ only. The principal part for $`(E,B)`$ is $`(e_0E+\mathcal C(e)B,\ e_0B-\mathcal C(e)E)`$ with $`\mathcal C(\xi)B_{ij}=\xi_kB_{l(i}\epsilon_{j)}{}^{kl}`$. On symmetric matrices $`\langle E,\mathcal C(\xi)B\rangle=-\langle B,\mathcal C(\xi)E\rangle`$ and $`|\mathcal C(\xi)B|\le|\xi||B|`$ (`verify.py` checks both). So for a covector $`n`$ with $`n_0=n(e_0)`$ and $`\vec n=(n(e_a))`$ the quadratic form of the symbol is at least $`(n_0-|\vec n|)(|E|^2+|B|^2)`$ on the $`(E,B)`$ part and $`n_0|\cdot|^2`$ on the rest. It is positive if $`n_0\gt |\vec n|`$.

**Smoothness.** The initial values of $`U`$ are smooth functions of $`g,\partial g,\partial^2g,k,\partial k,\rho`$ and the velocity $`v`$ and its first derivatives on the slice (the derivative of $`u`$ along the normal $`T`$ follows from $`\nabla_uu=0`$, which gives $`\nabla_Tu=-\nabla_vu`$). If the data are $`C^\infty`$, then by (V) the system has a $`C^\infty`$ solution near each point of the slice, and by uniqueness it is the $`U`$ of the development (D). So the development of $`C^\infty`$ data is $`C^\infty`$ near the slice, in the coordinates $`(t',y)`$. We always extend $`v`$ smoothly with $`|v|\lt 1`$ outside the support of $`\rho`$.

By (D) in both time directions, the data of Lemma 5 have a development $`\mathcal S`$. Far out it is exact Kerr, so the existence time is uniform, and after shrinking it in time $`\mathcal S`$ is $`C^\infty`$. There is a time function $`t`$ on $`\mathcal S\cong(-t_0,t_0)\times\mathbb R^3`$ with $`Z_0=\{t=0\}`$, Cauchy level sets $`Z_t`$, and

- $`t=v-F_K(r)`$ for $`r\ge\frac32`$, where the metric is exactly Kerr for $`|t|\lt t_0`$,
- $`t`$ is the proper time from $`Z_0`$ along the normal geodesics for $`r\le\frac54`$ and in the ball.

To get $`t`$, let $`t_1=v-F_K(r)`$, let $`t_2`$ be this proper time, and put $`t=\phi t_1+(1-\phi)t_2`$ with a cutoff $`\phi`$ that is constant along the normal geodesics, $`0`$ for $`r\le\frac54`$ and $`1`$ for $`r\ge\frac32`$. On $`Z_0`$, $`t_1=t_2=0`$, so $`dt=\phi dt_1+(1-\phi)dt_2`$ is a negative multiple of $`T^\flat`$. Hence $`dt`$ is timelike for small $`|t|`$. Kerr is exact in the region used, for small $`|t|`$, by finite speed of propagation.

For $`x\lt x_1`$ the data are spherically symmetric with $`k=0`$, $`v=0`$. So by uniqueness $`\mathcal S`$ contains, for $`|t|\lt t_0`$ and after decreasing $`t_0`$, the tube

```math
-dt^2+\frac{(\partial_xR)^2}{1-2m/x}dx^2+R^2d\Omega^2,\quad x\lt x_2,\qquad \ddot R=-\frac m{R^2},\ R(0,x)=x,\ \dot R(0,x)=0,\tag{5.1}
```

with a fixed $`x_2\in(x_c,x_1)`$, $`\partial_xR\gt 0`$, $`u=\partial_t`$, $`\rho=m'/(4\pi R^2\partial_xR)`$. This is the Lemaitre-Tolman-Bondi form of spherical dust. For $`x_c\le x\lt x_2`$ it is vacuum, hence Schwarzschild of mass $`M_F`$. For $`t\lt 0`$ we have $`\dot R\gt 0`$ where $`m\gt 0`$. The tube has a positive distance from $`\{\mathsf r\ge\frac14\}`$.

**Dust edge.** Let $`\Omega`$ be the union of the dust world lines through the open ball bounded by $`S`$. Near the edge $`S`$ we have $`\rho\gt 0`$ in $`\Omega`$. Outside $`\bar\Omega`$ the spacetime is vacuum. By domain of dependence it is exactly Kerr where $`J^\pm`$ of the closed ball does not reach. It is not claimed that the vacuum between the Kerr horizon and the edge of the dust is Kerr.

**Lemma 7.** Let $`p\in S`$. The past null geodesic from $`p`$ with tangent $`-L=-(T+\nu)`$ enters $`\Omega`$ at once, at points with $`\rho\gt 0`$.

*Proof.* Extend $`v`$ smoothly with $`|v|\lt 1`$ and $`u`$ as a geodesic field. Let $`\varsigma`$ be the function that is constant along $`u`$ and equals $`s`$ on $`Z_0`$, so $`\Omega=\{\varsigma\gt 0\}`$ near $`p`$. At $`p`$, $`d\varsigma(u)=0`$ gives $`d\varsigma(T)=-d\varsigma(v)=-v^s`$, and $`d\varsigma(\nu)=-1`$. So $`d\varsigma(-L)=1+v^s\gt 0`$. $`\square`$

## 6. No trapped surfaces before time zero

**Lemma 8.** There is $`\tau_0\gt 0`$ such that for $`0\lt \tau\le\tau_0`$ the slice $`Z_{-\tau}`$ outside the sphere $`\{x_4\}`$ of the tube is covered by three open sets, each foliated by spheres with $`\theta_+\gt 0`$: the spheres $`r=`$ const for $`r\gt 2`$, the images under $`\Psi_\tau`$ of the level sets of $`\hat r`$ with $`1-c_1\lt \hat r\lt 3`$, and the images under $`\Psi_\tau`$ of the spheres that foliate the ball between $`\{x_3\}`$ and $`\mathsf r=1-c_3`$. Here $`x_c\lt x_3\lt x_4\lt x_2`$ are fixed. The map $`\Psi_\tau:Z_0\to Z_{-\tau}`$ sends $`p`$ to the point where the past null geodesic with tangent $`-L`$ meets $`Z_{-\tau}`$, and $`L=T+\nu`$ for the leaf through $`p`$.

*Proof.* For $`r\gt 2`$, $`Z_{-\tau}`$ is the translate $`v=F_K(r)-\tau`$ of $`Z_K`$, and Lemma 3 (ii) applies. On the compact part of $`Z_0`$ that is used, $`L`$ is a smooth field for each of the two foliations, and $`\Psi_\tau`$ tends to the identity in $`C^1`$ as $`\tau\to0`$. So for small $`\tau`$ the images are foliations by spheres, and they still cover.

Let $`C`$ be a leaf and $`\mathcal C`$ the null hypersurface generated by the null geodesics normal to $`C`$ with tangent $`L`$, $`\nabla_LL=0`$. The image $`\Psi_\tau(C)=\mathcal C\cap Z_{-\tau}`$ has $`L`$ as outward future null normal up to a positive factor. The sign of $`\theta_+`$ depends only on $`\mathcal C`$ and the point. Along $`L`$ the Raychaudhuri equation reads

```math
\frac{d\theta}{d\lambda}=-\tfrac12\theta^2-|\hat\sigma|^2-8\pi\rho\,g(u,L)^2\le0 .
```

So going to the past, $`\theta`$ does not decrease. Where $`\theta_+\gt 0`$ on $`C`$ it is positive on $`\Psi_\tau(C)`$. By Lemma 6 the only leaf with $`\theta_+=0`$ is $`S`$. By Lemma 7 the generators from $`S`$ run to the past through points with $`\rho\gt 0`$, where the right-hand side is negative because $`g(u,L)\neq0`$. So $`\theta_+\gt 0`$ on $`\Psi_\tau(S)`$. $`\square`$

**Comparison.** Let $`Z`$ be a slice with an open set foliated by spheres with $`\theta_+\gt 0`$, and let $`Y`$ be a closed immersed surface in $`Z`$ that does not meet the part outside this set. If $`Y`$ meets the set, let $`C`$ be the outermost leaf that it meets. At a common point $`Y`$ is tangent to $`C`$ and lies inside. With the outward normal $`\nu`$ of $`C`$, $`H_Y\ge H_C`$ and $`\mathrm{tr}_Yk=\mathrm{tr}_Ck`$. So the expansion of $`Y`$ along $`T+\nu`$ is at least $`\theta_+(C)\gt 0`$ at this point. Hence $`Y`$ is not trapped, and it is not a surface with $`\theta_+\le0`$ that encloses the inner region.

## 7. The first black hole

Let $`0\lt \tau\le\tau_0`$. On $`Z_{-\tau}`$ use the area radius $`y=R(-\tau,x)`$ in the tube. The data induced there by (5.1) have the form

```math
g=\frac{dy^2}{1+2E}+y^2d\Omega^2,\quad k=\frac{w'dy^2}{1+2E}+y\,w\,d\Omega^2,\quad 2E=w^2-\frac{2m}y,\quad \rho=\frac{m'}{4\pi y^2},\quad v=0,\tag{7.1}
```

with the mass $`m`$ as a function of $`y`$ and $`w=w_\tau:=\dot R(-\tau,\cdot)\ge0`$. As $`\tau\to0`$, $`y\to x`$ and $`w_\tau\to0`$ in $`C^1`$. Fix numbers $`x_c\lt y_0\lt y_1\lt x_3`$. For small $`\tau`$, $`m=M_F`$ for $`y\ge y_0`$ up to the edge of the tube, and $`2M_F\lt y_0`$.

For any smooth functions $`m\ge0`$, $`w`$ with $`1+2E\gt 0`$, (7.1) are the data at $`t=-\tau`$ of the solution

```math
-dt^2+\frac{(\partial_yR)^2}{1+2E}dy^2+R^2d\Omega^2,\quad \ddot R=-\frac m{R^2},\ R(-\tau,y)=y,\ \dot R(-\tau,y)=w,\quad \rho=\frac{m'}{4\pi R^2\partial_yR},\ u=\partial_t,\tag{7.2}
```

which solves the Einstein-dust equations wherever $`R\gt 0`$, $`\partial_yR\gt 0`$ (checked symbolically in `verify.py`), with $`\dot R^2=2E+2m/R`$. In particular (7.1) satisfies the constraints.

**New data.** Let $`M_1\in(0,M_F]`$. Let $`\delta\in(0,\frac14)`$ be small and $`y_b=2M_1(1+2\delta)\lt y_0`$. Replace $`m`$ and $`w`$ for $`y\lt y_1`$ as follows.

- $`m`$ is smooth and nondecreasing, $`m=M_1`$ on $`[y_b,y_0]`$, and $`m`$ increases from $`M_1`$ to $`M_F`$ on $`[y_0,y_1]`$ (it is constant there if $`M_1=M_F`$), by a fixed function independent of $`\delta`$. For $`y\le y_b`$, $`m'=4\pi y^2\rho_0`$ with $`\rho_0\ge0`$ smooth and nonincreasing, constant for $`y\le(1-\delta)y_b`$, and $`0`$ for $`y\ge y_b`$.
- $`w=-\frac y{4M_1}\beta_1(y)+w_\tau(y)\beta_2(y)`$ with fixed smooth cutoffs: $`\beta_1=1`$ for $`y\le y_*`$ and $`\beta_1=0`$ for $`y\ge y_0`$, where $`2M_1\lt y_*\lt y_0`$, and $`\beta_2=0`$ for $`y\le y_0`$, $`\beta_2=1`$ for $`y\ge y_1`$.

Near $`y=0`$, $`m`$ is a constant times $`y^3`$ and $`w`$ a constant times $`y`$, so the data are smooth at the centre (constant curvature and $`k`$ a multiple of $`g`$).

**Lemma 9.** Let $`T_1=16M_1\delta`$ and $`t_*=-\tau+T_1`$. For small $`\delta`$: (i) $`2m/y\lt 1`$ and $`1+2E\gt 0`$, and the spheres $`y=`$ const in $`Z_{-\tau}`$ have $`\theta_+\gt 0`$. (ii) (7.2) is regular for $`t`$ in a neighbourhood of $`[-\tau,t_*]`$, with $`R\gt 0`$, $`\partial_yR\gt 0`$, up to the edge of the tube, and equals (5.1) for $`y\ge y_1`$. (iii) For $`t`$ near $`t_*`$ the vacuum part $`y_b\lt y\lt y_0`$ is isometric to a region of the Schwarzschild solution of mass $`M_1`$. It contains a piece of the future horizon $`R=2M_1`$ and trapped spheres $`R\lt 2M_1`$. (iv) At $`t=t_*`$ every sphere $`y=`$ const in the tube outside $`R=2M_1`$ has $`\theta_+\gt 0`$.

*Proof.* (i) For $`y\le(1-\delta)y_b`$, $`m/y`$ is a constant times $`y^2`$, so it is at most its value at $`(1-\delta)y_b`$. Since $`m\le M_1`$ on $`[0,y_0]`$,

```math
\frac{2m}y\le\frac{2M_1}{(1-\delta)y_b}=\frac1{(1-\delta)(1+2\delta)}=\frac1{1+\delta-2\delta^2}\lt 1\qquad(y\le y_0).
```

For $`y\ge y_0`$, $`2m/y\le2M_F/y_0\lt 1`$. So $`1+2E=w^2+(1-2m/y)\gt w^2`$, and $`\theta_+=\frac2y(\sqrt{1+2E}+w)\gt 0`$.

(ii) Write $`t'=t+\tau\in[0,2T_1]`$, so $`t'=O(\delta)`$. Constants in $`O(\cdot)`$ do not depend on $`\delta`$. (Negative $`t'`$ close to $`0`$ are covered by smoothness.) For $`y\le(1-\delta)y_b`$ we have $`R=yY(t')`$ with $`\ddot Y=-c_\delta/Y^2`$, $`Y(0)=1`$, $`\dot Y(0)=-\frac1{4M_1}`$ and $`c_\delta=m/y^3\le M_1/((1-\delta)y_b)^3=O(1)`$. So $`Y=1+O(\delta)`$ and $`R\gt 0`$, $`\partial_yR=Y\gt 0`$. For $`y\ge(1-\delta)y_b`$, $`y\ge M_1`$, and $`m`$, $`w`$, $`w'`$ are $`O(1)`$. Also $`m'=O(1)`$, because $`\rho_0`$ is at most its central value, which is $`O(1)`$. So $`R=y+O(\delta)`$. The function $`D=\partial_yR`$ solves $`\ddot D=-m'/R^2+2mD/R^3`$, $`D(0)=1`$, $`\dot D(0)=w'`$, hence $`D=1+O(\delta)\gt 0`$. For $`y\ge y_1`$ the data agree with those of (5.1), and $`R(\cdot,y)`$ depends on the data at $`y`$ only.

(iii) Where $`m=M_1`$ is constant, (7.2) is vacuum and spherically symmetric with mass $`M_1`$, hence Schwarzschild. At $`y=y_b`$, $`\dot R(0)=-\frac{1+2\delta}2\le-\frac12`$ and $`\ddot R\lt 0`$. So at $`t'=T_1`$, $`R\le2M_1(1+2\delta)-8M_1\delta=2M_1(1-2\delta)`$. At $`y=y_0`$, $`R=y_0+O(\delta)\gt 2M_1`$. As $`\partial_yR\gt 0`$, there is exactly one $`y_h\in(y_b,y_0)`$ with $`R=2M_1`$ at $`t_*`$, and $`y_h=2M_1+O(\delta)\lt y_*`$. On $`(y_b,y_h]`$, $`\dot R\le w\lt 0`$. The expansions of the spheres are $`\theta_\pm=\frac2R(\dot R\pm\sqrt{1+2E})`$, and $`(1+2E)-\dot R^2=1-2M_1/R`$. So on $`R=2M_1`$, $`\theta_+=0`$ and $`\theta_-\lt 0`$, and for $`y_b\lt y\lt y_h`$ both expansions are negative. This persists for $`t`$ near $`t_*`$. The set $`R=2M_1`$ is a null hypersurface. It is the future horizon, since the spheres with smaller $`R`$ are trapped.

(iv) If $`R\gt 2m`$, then $`\sqrt{1+2E}\gt |\dot R|`$ and $`\theta_+\gt 0`$. For $`y_h\lt y\le y_0`$, $`R\gt 2M_1=2m`$. For $`y\ge y_0`$, $`R=y+O(\delta)`$ and $`2m/y\le2M_F/y_0\lt 1`$. $`\square`$

**The data of the theorem.** $`Z_-`$ is $`Z_{-\tau}`$ with the data induced from $`\mathcal S`$, changed for $`y\lt y_1`$ to the new data. We take $`M_1\in(0,\frac15]`$, which is allowed since $`M_F\gt \frac15`$, and $`\delta`$ so small that $`T_1\lt \tau`$, so $`t_*\lt 0`$. They are smooth Einstein-dust data, axisymmetric, with compactly supported $`\rho\ge0`$, and for $`r\ge\frac32`$ they are data of extremal Kerr. Let $`\mathcal M`$ be their maximal development.

## 8. Proof of Theorem 1

**Item 1.** $`Z_-`$ is covered by the three families of Lemma 8 and the spheres $`y=`$ const of the tube (Lemma 9 (i), and for $`y\ge y_1`$ the same formula with $`w=w_\tau\ge0`$), up to the centre. All have $`\theta_+\gt 0`$. Going from outside to inside, the comparison in Section 6 shows that no closed trapped surface exists.

**Item 2.** For $`t`$ in a neighbourhood $`I`$ of $`[-\tau,t_*]`$ let $`Z_t^{new}`$ be $`Z_t`$ with the part $`y\lt y_1`$ of the tube replaced by (7.2). The union of these slices is a solution on $`I\times\mathbb R^3`$ with smooth metric, a time function with lapse bounded above and below, and uniformly equivalent complete metrics on the slices. So it is globally hyperbolic with Cauchy surface $`Z_-`$, and it embeds in $`\mathcal M`$. Put $`Z_*=Z^{new}_{t_*}`$. Lemma 9 (iii) gives the Schwarzschild region. Lemma 8 (with $`-t_*\in(0,\tau_0]`$ instead of $`\tau`$) and Lemma 9 (iv) foliate the part of $`Z_*`$ outside $`R=2M_1`$ by overlapping families of spheres with $`\theta_+\gt 0`$. By the comparison no closed surface that meets this part is trapped or has $`\theta_+\le0`$ with respect to its outer side. So $`R=2M_1`$, where $`\theta_+=0`$, is the outermost apparent horizon of $`Z_*`$.

**Item 3.** The data are axisymmetric, so $`\mathcal M`$ is, with Killing field $`\partial_\varphi`$. The Komar integral $`J(C)=\frac1{16\pi}\oint_C*d\varphi^\flat`$ (with the sign that gives $`+1`$ for $`S`$) of two spheres differs by the flux $`\int T(\partial_\varphi,n)`$ of the dust between them. It is $`0`$ on round spheres in the region of Lemma 9, and it is $`1`$ on $`S`$, where the first derivatives of the metric are those of Kerr with $`J=aM=1`$. Outside the first horizon the matter is dust with $`\rho\ge0`$.

**The Kerr region in $`\mathcal M`$.** Let $`O=Z_0\cap\{r\gt 1\}`$ and $`\mathcal K=\{r\gt 1,\ v\ge F_K(r)\}`$ in Kerr. Let $`\mathcal S_{out}`$ be the set of points $`q\in\mathcal S`$ with $`t(q)\ge-\tau`$ for which $`J^-(q)\cap Z_{-\tau}`$ does not meet $`\{y\le y_1\}`$. It is a globally hyperbolic development of the data on $`Z_-\setminus\{y\le y_1\}`$, so it embeds in $`\mathcal M`$. Signals travel a distance of at most $`C\tau`$ up to time $`0`$ (and $`C(\tau+t_0')`$ up to a small positive time $`t_0'`$). So for small $`\tau`$ and $`t_0'`$, $`\mathcal S_{out}`$ contains all points with $`-\tau\le t\le t_0'`$ with $`\mathsf r\ge\frac14`$ or outside $`S`$. (Points of $`\mathcal S`$ are labelled by the normal geodesics from $`Z_0`$.) We decrease $`\tau_0`$ accordingly. In particular $`\mathcal M`$ contains $`Z_0\setminus\{\mathsf r\lt \frac14\}`$, hence $`O`$ and $`S`$, and then also $`\mathcal K`$, which is a globally hyperbolic vacuum development of $`O`$. We write $`\mathcal E\subset\mathcal M`$ for the image of $`\mathcal K`$.

Let $`f=-\tau\beta`$ with a smooth function $`\beta`$ on $`Z_0`$, $`1`$ for $`\mathsf r\le\frac14`$ and $`0`$ for $`\mathsf r\ge\frac12`$ and outside $`S`$, and $`\hat Z=\{t=f\}`$. For small $`\tau`$ we have $`|df|\lt \frac12`$, so $`\hat Z`$ is spacelike. It lies in the image of $`\mathcal S_{out}`$ together with $`Z_-`$. It contains $`O\cup S`$.

*$`\hat Z`$ is a Cauchy surface of $`\mathcal M`$.* An inextendible causal curve of $`\mathcal M`$ meets $`Z_-`$ exactly once, at $`p`$ say. If $`\mathsf r(p)\le\frac14`$, then $`p\in\hat Z`$. If not, the curve runs to the future of $`p`$ in $`\mathcal Z=\{-\tau\le t\le f\}\subset\mathcal S_{out}\cup Z_-`$. With bounded $`t`$ it stays in a compact part of $`\mathcal Z`$, so it must leave $`\mathcal Z`$, and it can do so only through $`\hat Z`$. It meets $`\hat Z`$ only once, because $`t-f`$ increases along future causal curves in $`\mathcal Z`$ and near $`\hat Z`$, and because the curve cannot come back to $`Z_-`$.

**The barrier $`r=1`$.** Let $`g`$ be a $`C^1`$ Lorentz metric near a compact part of $`\{r=1\}`$ in extended Kerr that equals the Kerr metric for $`r\ge1`$. Then there is $`C`$ with

```math
\frac{dr}{d\lambda}\le C\,|r-1|\tag{8.1}
```

along future causal curves of $`g`$ in this region, where $`\lambda`$ is the length in a fixed Riemannian metric. Indeed, at $`r=1`$ the vector $`\nabla r=(2\partial_v+\partial_\varphi)/\Sigma`$ is null and future directed, so $`X(r)=g(\nabla r,X)\le0`$ for every future causal $`X`$. The set of future causal vectors of unit Riemannian length is compact and depends on the point in a Lipschitz way. So such a vector at a point $`x`$ differs by at most $`C|r(x)-1|`$ from such a vector at the point with $`r=1`$ and the same $`v,\theta,\varphi`$. This gives (8.1). By Gronwall's inequality a future causal curve that starts at $`r\lt 1`$ stays in $`r\lt 1`$, and one that starts at $`r\le1`$ stays in $`r\le1`$. In other words, a past causal curve that starts at $`r\gt 1`$ stays in $`r\gt 1`$, and one that starts at $`r\ge1`$ stays in $`r\ge1`$.

**Lemma 10.** $`\mathcal M`$ contains the closure of $`\mathcal K`$ in extended Kerr: the isometry $`\mathcal K\to\mathcal E`$ extends to an isometry of an open neighbourhood of each point of $`\mathcal N=\{r=1,\ v\gt 0\}`$ on the side $`r\ge1`$, with the metric smooth across $`\mathcal N`$, and continuously to $`S`$.

*Proof.* *Step 1: small $`v`$.* For small $`v\gt 0`$ the statement holds in $`\mathcal S`$, since the metric is smooth there and equal to Kerr for $`r\gt 1`$. Near a point of $`\mathcal N`$ with small $`v`$ the spacetime is vacuum. To see this, let $`x\in\mathcal N`$ with small $`v`$. If $`y\in I^-(x)\cap Z_0`$, then $`I^+(y)`$ is a neighbourhood of $`x`$, so it contains points of $`\mathcal E`$. By (8.1) the past of a point of $`\mathcal E`$ meets $`Z_0`$ only in $`O`$. So $`I^-(x)\cap Z_0\subset O`$. If $`x`$ were in the closed set $`\bar\Omega`$, the line of $`u`$ through $`x`$ would meet $`Z_0`$ at a point $`y\in I^-(x)`$ with $`s(y)\ge0`$, which is not in $`O`$. So $`x\notin\bar\Omega`$.

*Step 2: cut-off data.* Write $`\mathsf t=v-F_K(r)`$ and $`\Sigma_{\mathsf t}`$ for its level sets in extended Kerr with $`r\gt 1-c_0`$. They are spacelike for small $`c_0`$ by Lemma 3 (i), and the coordinates $`(\mathsf t,r,\theta,\varphi)`$ make the Kerr metric independent of $`\mathsf t`$. Let $`t_1\gt 0`$ be small. The hypersurface $`\{\mathsf t=t_1,\ r\ge1\}`$ of $`\mathcal S`$ extends slightly across its boundary $`S_1\subset\mathcal N`$ as a smooth spacelike hypersurface $`Z_1`$ in the vacuum region. Extend the coordinates $`r,\theta,\varphi`$ smoothly to $`Z_1`$. Let $`d=(g_{Z_1}-g_{\Sigma_{t_1}},\ k_{Z_1}-k_{\Sigma_{t_1}})`$ for $`r\gt 1-c_0`$ (with a smaller $`c_0`$). It is smooth and vanishes for $`r\ge1`$, so every derivative of $`d`$ is $`O(|r-1|^N)`$ for every $`N`$. Let $`\phi_c(r)=\phi(\frac{1-r}c)`$ with a fixed cutoff $`\phi`$, $`1`$ on $`(-\infty,1]`$ and $`0`$ on $`[2,\infty)`$. Derivatives of $`\phi_c`$ of order $`i`$ are $`O(c^{-i})`$ and $`d=O(c^N)`$ with all derivatives on $`1-2c\le r\le1`$. So $`\phi_cd\to0`$ in $`C^m`$ for every $`m`$ as $`c\to0`$. The data $`D_c=(g_{\Sigma_{t_1}},k_{\Sigma_{t_1}})+\phi_cd`$ agree with those of $`Z_1`$ for $`r\gt 1-c`$. They solve the vacuum constraints there, but perhaps not elsewhere.

*Step 3: a closed background.* Let $`V\gt t_1`$ and let $`\mathcal Q`$ be the set of points $`x\in J^-(q)`$ with $`\mathsf t(x)\ge t_1`$, over all $`q\in\mathcal N`$ with $`t_1\le\mathsf t(q)`$ and $`v(q)\le V`$, in extended Kerr. By (8.1) $`\mathcal Q\subset\{r\ge1\}`$. The function $`\mathsf t`$ is a time function, so $`\mathsf t\le\bar t:=V-F_K(1)`$ on $`\mathcal Q`$. The Kerr metric in the coordinates $`(\mathsf t,r,\theta,\varphi)`$ does not depend on $`\mathsf t`$ and is asymptotically flat, so $`|dr/d\mathsf t|\le C`$ along causal curves in $`r\ge1`$. Hence $`r`$ is bounded on $`\mathcal Q`$. So $`\mathcal Q`$ is compact, contained in $`t_1\le\mathsf t\le\bar t`$, $`1\le r\le R_1`$. On $`\{1-c_0\lt r\lt 3R_1\}`$ write the Kerr metric with lapse, shift and spatial metric of the slices $`\Sigma_{\mathsf t}`$, all independent of $`\mathsf t`$. Interpolate these three fields, outside $`1-\frac{c_0}2\le r\le2R_1`$, to those of a fixed $`\mathsf t`$-independent product metric. Positivity of the lapse and of the spatial metric is kept under convex combinations. So there is a smooth metric $`\mathring g`$ on $`\mathbb R\times\hat\Sigma`$ with a closed manifold $`\hat\Sigma\cong S^1\times S^2`$, spacelike slices, and $`\mathring g=g_{Kerr}`$ for $`1-\frac{c_0}2\le r\le2R_1`$.

*Step 4: stability.* Let $`\mathrm{Ric}^{(H)}(g)`$ be the Ricci tensor of $`g`$ in the harmonic gauge relative to $`\mathring g`$, that is $`\mathrm{Ric}^{(H)}_{\alpha\beta}=\mathrm{Ric}_{\alpha\beta}-\nabla_{(\alpha}H_{\beta)}`$ with $`H^\gamma=g^{\alpha\beta}(\Gamma^\gamma_{\alpha\beta}-\mathring\Gamma^\gamma_{\alpha\beta})`$, so that it is $`-\frac12g^{\mu\nu}\mathring\nabla_\mu\mathring\nabla_\nu g_{\alpha\beta}`$ plus terms with at most first derivatives of $`g`$. Consider $`\mathrm{Ric}^{(H)}(\mathring g+h)=\mathrm{Ric}(\mathring g)`$ for $`h`$. This is a quasi-linear system of wave equations. Written for $`(h,\partial h)`$ it is symmetric hyperbolic, and $`h=0`$ is a solution. Take as initial values at $`\mathsf t=t_1`$: the tangential part of $`h`$ and of $`\partial_{\mathsf t}h`$ from $`\phi_cd`$, lapse and shift equal to those of $`\mathring g`$, and their $`\mathsf t`$-derivatives such that $`H=0`$. These values are smooth functions of $`\phi_cd`$ and its first derivatives, and they vanish where $`\phi_cd=0`$. So they tend to $`0`$ in every $`H^m(\hat\Sigma)`$ as $`c\to0`$. By (V) the solution $`h_c`$ exists on $`[t_1,\bar t+1]\times\hat\Sigma`$ for small $`c`$, and $`h_c\to0`$ in $`C^2`$. (As long as the $`C^1`$ norm of $`(h_c,\partial h_c)`$ is at most a fixed small number, the energy estimate for the difference to the solution $`0`$ bounds the $`H^m`$ norm by $`C`$ times its initial value. For small $`c`$ this improves the assumption, and the continuation criterion applies.) Put $`g_c=\mathring g+h_c`$.

*Step 5: conclusion.* Let $`q\in\mathcal N`$ with $`t_1\le\mathsf t(q)\lt \bar t`$ and $`v(q)\le V`$. By uniqueness in lens-shaped regions $`h_c=0`$ at points whose Kerr past down to $`\Sigma_{t_1}`$ lies in $`\{r\ge1\}`$, and $`h_c`$ is continuous. So $`g_c`$ is Kerr on $`\{r\ge1\}`$ near $`\mathcal Q`$, and by (8.1), applied to $`g_c`$, $`J^-_{g_c}(q)\cap\{\mathsf t\ge t_1\}`$ is the set computed in Kerr. It is compact and meets $`\Sigma_{t_1}`$ in a subset of $`\{r\ge1\}`$. The metric $`g_c`$ is globally hyperbolic on $`[t_1,\bar t+1]\times\hat\Sigma`$, so for all $`z`$ in a neighbourhood $`\mathcal U`$ of $`q`$ the set $`J^-_{g_c}(z)\cap\Sigma_{t_1}`$ lies in $`\{1-c\lt r\lt 2R_1\}`$ and $`J^-_{g_c}(z)\cap\{\mathsf t\ge t_1\}`$ lies in $`\{1-\frac{c_0}2\lt r\lt 2R_1\}`$. There $`\mathring g`$ is vacuum and the initial data satisfy the vacuum constraints. So $`\mathrm{Ric}_{\alpha\beta}=\nabla_{(\alpha}H_{\beta)}`$ there, and by the contracted Bianchi identity $`H`$ satisfies the linear homogeneous wave equation $`\nabla^\beta\nabla_\beta H_\alpha+\mathrm{Ric}_{\alpha\beta}H^\beta=0`$ with zero initial values (the constraints give $`\partial_{\mathsf t}H=0`$), hence $`H=0`$ on $`J^-_{g_c}(\mathcal U)\cap\{\mathsf t\ge t_1\}`$, and $`g_c`$ is a vacuum metric there. It is a globally hyperbolic development of a part of the data of $`Z_1`$. So it embeds in $`\mathcal M`$, and it agrees with $`\mathcal E`$ for $`r\gt 1`$. As $`V`$ is arbitrary, the lemma follows. $`\square`$

**Lemma 11.** (i) $`J^-(\mathcal I^+)\cap J^+(\hat Z)=\mathcal E`$. (ii) $`\partial J^-(\mathcal I^+)\cap I^+(\hat Z)=\mathcal N`$. (iii) $`J^-(\mathcal I^+)=\mathcal E\cup J^-(O)`$.

*Proof.* In $`\mathcal K`$ every point can be joined to arbitrarily large $`r`$ by a future causal curve, because the principal outgoing null curves satisfy $`dr/dv=\Delta/(2(r^2+1))\gt 0`$. All points of $`\mathcal M`$ with large $`r`$ to the future of $`\hat Z`$ lie in $`\mathcal E`$. So $`J^-(\mathcal I^+)=J^-(\mathcal E)`$.

Let $`p\in\mathcal E`$ and let $`q\le p`$ in $`\mathcal M`$. In Kerr, $`J^-(p)\cap\{v\ge F_K(r)\}`$ computed in $`\{r\ge1\}`$ is compact, because $`v-F_K(r)`$ is a time function and $`|dr/d(v-F_K)|`$ is bounded along causal curves, so that $`v-F_K`$ and $`r`$ are bounded on it. It does not meet $`\{r=1\}`$ by (8.1). So it is a compact subset of $`\mathcal K`$. Follow the causal curve from $`p`$ to $`q`$ to the past. As long as it stays in $`\mathcal E`$ it stays in this compact set. So it can leave $`\mathcal E`$ only through $`O`$. Hence $`q\in\mathcal E`$ or $`q\in J^-(O)`$. This is (iii). If $`q\in J^+(\hat Z)`$ and $`q\in J^-(O)`$, then $`q\in O`$, because $`\hat Z`$ is acausal. This is (i).

(ii) Each point of $`\mathcal N`$ is a limit of points of $`\mathcal E`$ and not in $`\mathcal E`$, so it is in the boundary by (i). Conversely let $`z\in\partial J^-(\mathcal I^+)\cap I^+(\hat Z)`$. By (i), $`z=\lim z_n`$ with $`z_n\in\mathcal E`$, and $`z\notin\mathcal E`$ because $`\mathcal E\cap I^+(\hat Z)`$ is open in $`\mathcal M`$ and contained in the open set $`J^-(\mathcal I^+)\cap I^+(\hat Z)`$. Take $`z'\in I^+(z)`$. Then $`z_n\in J^-(z')`$ for large $`n`$, and $`J^-(z')\cap\hat Z`$ is compact, so $`r\le R'`$ on $`J^-(z')\cap O`$. Let $`(v_n,r_n)`$ be the coordinates of $`z_n`$. The curve $`v=v_n`$ with increasing $`r`$ is null and past directed. It reaches $`Z_0`$ at the value $`r\ge r_n`$ with $`F_K(r)=v_n`$. So $`r_n\le R'`$ and $`0\le v_n\le F_K(R')`$. A subsequence converges in extended Kerr to a point with $`1\le r\le R'`$ and $`v\ge F_K(r)`$. By Lemma 10 its image in $`\mathcal M`$ is $`z`$. As $`z\notin\mathcal E`$, $`r=1`$, and $`z\in\mathcal N`$ because $`S\subset\hat Z`$. $`\square`$

**Item 4.** This is Lemma 11 (i) and (ii). The asymptotic end and $`\mathcal I^+`$ to the future of $`\hat Z`$ are those of Kerr, and $`Z_-`$ itself is a Kerr slice for $`r\ge\frac32`$. So $`\mathcal I^+`$ is complete in the same sense as for Kerr. $`S`$ lies in $`Z_0`$ and $`t_*\lt 0`$.

**Item 5.** Let $`q\in Z_*`$ be in the region $`y\le y_1`$. Suppose $`q\in J^-(\mathcal I^+)`$. As $`q\notin\mathcal E`$, $`q\in J^-(o)`$ for some $`o\in O`$ by Lemma 11 (iii). The line $`y=`$ const through $`q`$ goes back to a point of $`Z_-`$ with $`y\le y_1`$. So $`J^-(o)`$ meets $`\{y\le y_1\}\cap Z_-`$. But $`o\in\mathcal S_{out}`$, a contradiction. For small $`\tau`$ the past of $`O`$ does not meet the larger set $`\{\mathsf r\le\frac14\}`$ in $`Z_*`$ either, since $`O`$ has a positive distance from it in $`Z_0`$ and signals travel at most $`C\tau`$. So a neighbourhood of fixed size of the region of item 2 in $`Z_*`$ lies inside the black hole. $`\square`$

## 9. Proof of Theorem 2

We now let $`\varepsilon\to0`$ and show that the development of Lemma 5 exists for times in $`[-4\varepsilon,c_2\varepsilon]`$, with a fixed small $`c_2\gt 0`$. Then we repeat Sections 5 to 8 with $`\tau=3\varepsilon`$.

**Limit flow.** Write $`v_s=h/(H_F-h)\cdot\chi_1'/\chi'`$ for the inward component of $`v_\infty`$. By Lemma 3 (iv), $`0\le v_s\le0.0912/0.95\le0.096`$. We claim $`\partial_Xv_s\le0`$ for $`X\ge0`$. On $`[0,\frac12]`$ $`v_s`$ is constant. On $`[\frac12,1)`$, $`\chi'/\chi_1'=(1-\sigma)+\sigma\chi_1'(X-\frac12)/\chi_1'(X)`$. With $`\ell=\ln\chi_1'`$, $`\ell''=-\frac2{X^3}-\frac2{(1-X)^3}\lt 0`$. So $`\ell'(X-\frac12)\gt \ell'(X)`$ and the quotient increases. Extend $`v_\infty`$ to $`X\lt 0`$ as $`v_\infty(0)\beta_0(X)`$ with $`\beta_0=1`$ for $`X\ge-1`$, decreasing to $`0`$ with slope at most $`\frac1{30}`$.

Let $`u_\infty`$ be the field of straight unit timelike lines in Minkowski space through $`(0,X,Y')`$ with velocity $`v_\infty(X)`$, for frozen $`\theta`$. The map from the initial point to the point at time $`T`$ is $`(X,Y')\mapsto(X+Tv_s(X),Y'+Tv_\parallel(X))`$. Its Jacobian is $`1+T\partial_Xv_s`$. For $`T\in[-5,0]`$ this is at least $`1`$ for $`X\ge0`$ and at least $`1-5\cdot0.096/30\gt 0.98`$ for $`X\lt 0`$. For $`0\le T\le2c_2`$ it is at least $`\frac12`$ if $`c_2`$ is small. Since $`v_s`$ is bounded, for each such $`T`$ the map $`X\mapsto X+Tv_s(X)`$ is an increasing diffeomorphism of $`\mathbb R`$. So $`(T,X,Y')\mapsto(T,X+Tv_s,Y'+Tv_\parallel)`$ is a diffeomorphism of $`[-5,2c_2]\times\mathbb R^3`$, and $`u_\infty`$ is a smooth geodesic field without caustics for $`-5\le T\le2c_2`$.

**Charts.** Near $`S`$ use the Gaussian coordinates $`(s,\theta,\varphi)`$ of Section 4, elsewhere a fixed finite atlas of $`\{r\le3\}\subset Z_0`$. For $`p\in Z_0`$ with $`r(p)\le2`$ let $`Y`$ be the chart centred at $`p`$ that is obtained from these coordinates (near $`S`$: $`s`$ and normal coordinates of $`\gamma_0`$ on the sphere) by the translation $`p\mapsto0`$, division by $`\varepsilon`$, and a linear map that makes $`\varepsilon^{-2}g_\varepsilon`$ equal to $`\delta`$ at $`p`$. Near $`S`$ this linear map acts on the sphere directions only, so $`X=s/\varepsilon`$ is $`X(p)`$ plus the first coordinate.

**Lemma 12.** For small $`\varepsilon`$ the development of the data $`(g_\varepsilon,k_\varepsilon)`$ contains a $`C^\infty`$ solution on a slab around $`Z_0`$ that contains all points whose proper time $`t`$ from $`Z_0`$ along normals is in $`[-4\varepsilon,c_2\varepsilon]`$. Let $`T=t/\varepsilon`$. As $`\varepsilon\to0`$, in the coordinates $`(T,Y)`$ and uniformly in $`p`$, $`\varepsilon^{-2}g`$ tends to the Minkowski metric in $`C^2`$ for $`|Y|\le10`$, $`-4\le T\le c_2`$. At bounded distance from $`S`$ in the variable $`X`$, $`u`$ tends to $`u_\infty`$ in $`C^2`$, and where $`s/\varepsilon\to\infty`$, $`u`$ tends to $`\partial_T`$.

*Proof.* *Step 1: rescaled data.* Put $`\hat g=\varepsilon^{-2}g_\varepsilon`$, $`\hat k=\varepsilon^{-1}k_\varepsilon`$, $`\hat\rho=\varepsilon^2\rho`$. These are again Einstein-dust data with the same $`v`$. Fix a radius $`K`$ and an integer $`m`$. We claim that in the charts, on $`|Y|\le K`$ and uniformly in $`p`$,

```math
\hat g\to\delta,\qquad\hat k\to0,\qquad\hat\rho\to0\quad\text{in }C^m.\tag{9.1}
```

Away from $`\{0\le s\le\frac32\varepsilon\}`$ the data are fixed smooth fields up to terms $`O(\varepsilon)`$, and each $`Y`$-derivative gives a factor $`\varepsilon`$. Near $`S`$, $`\gamma(\varepsilon X)=\gamma_K(\varepsilon X)+\varepsilon\int_0^X\chi(X')Q(\varepsilon X')dX'`$ for $`X\ge0`$ and $`\gamma=\gamma_K`$ for $`X\le0`$. All derivatives of order at least one in $`(X,Y')`$ are $`O(\varepsilon)`$. Also $`\hat k=\varepsilon(1-\chi_1(X))k_K`$, and by (4.1) $`\varepsilon^2\mu`$ is $`\varepsilon`$ times a field that is bounded with all derivatives in $`(X,Y')`$. This gives (9.1).

*Extension of the velocity.* Let $`\mathsf E`$ be a linear extension operator from functions on $`X\ge0`$ to functions on $`X\in\mathbb R`$ that is bounded in every $`C^m`$ and local near $`X=0`$ (Seeley). For $`X\lt 0`$ set $`v_\varepsilon=v_\infty(0,\theta)\beta_0(X)+\beta_0(4X)\,\mathsf E(v_\varepsilon-v_\infty)`$, and $`v_\varepsilon=0`$ where $`\beta_0=0`$. This is smooth, because $`v_\infty`$ is constant in $`X`$ on $`[0,\frac12]`$ and $`\beta_0=1`$ near $`0`$. By Lemma 5, $`v_\varepsilon-v_\infty\to0`$ in $`C^m`$ on $`X\ge0`$, so the same holds on $`\mathbb R`$. Hence $`|v_\varepsilon|\le0.98`$ for small $`\varepsilon`$. In the chart at $`p`$, $`v_\varepsilon`$ tends in $`C^m`$ on $`|Y|\le K`$, uniformly in $`p`$, to the model $`V_p`$ that depends on $`X`$ only, $`V_p=v_\infty(X,\theta(p))`$ (extended as above), or to $`V_p=0`$ if $`|X(p)|`$ is larger than a constant depending on $`K`$. All derivatives of the models are bounded uniformly in $`p`$.

*Step 2: comoving unknowns.* Let $`w_\varepsilon=(1-|v_\varepsilon|^2)^{-1/2}`$ on $`Z_0`$, a function on $`Z_0`$ with $`1\le w_\varepsilon\le5.1`$. Use the comoving form of Section 5 for the rescaled metric with $`u=w_\varepsilon(Y)\partial_{t'}`$. So $`t'`$ is $`w_\varepsilon`$ times the proper time along $`u`$ from $`Z_0`$. In each chart start the frame with the Gram-Schmidt frame of $`\partial_Y`$, boosted to $`u`$. By (9.1) and Step 1 the initial values $`U_{\varepsilon,p}(0)`$ tend in $`C^m`$ on $`|Y|\le K`$, uniformly in $`p`$, to the initial values of the model

```math
U_p:\quad\text{Minkowski space},\quad u=u_\infty\text{ for the velocity }V_p,\quad E=B=0,\ \rho=0 .
```

In the model $`t'=T`$, because $`u=w(\partial_T+V_p)`$. By the computation before the lemma the model is smooth on $`-5\le t'\le2c_2`$, $`Y\in\mathbb R^3`$, and all its derivatives are bounded uniformly in $`p`$. In the model $`n=dt'`$ has $`n_0=w`$ and $`n_0^2-|\vec n|^2=1`$, so $`n_0-|\vec n|\ge\frac1{2w}\ge\frac1{11}`$. So the matrix $`A^0`$ of the system is at least $`\frac1{11}`$ there. Hence there are $`\eta_0\gt 0`$ and $`c_0`$, independent of $`\varepsilon`$ and $`p`$, such that for all $`U`$ with $`|U-U_p|\le\eta_0`$ we have $`A^0\ge\frac1{12}`$ and $`|\sum_iA^i\omega_i|\le c_0A^0`$ for unit vectors $`\omega`$. Then the boundaries of the cones

```math
\Gamma_K=\{|Y|+c_0|t'|\le K\}
```

are spacelike for the system. Fix $`K=20+5c_0`$.

*Step 3: a priori estimate.* Let $`m\ge4`$. Suppose a smooth solution of the Einstein-dust equations in comoving form exists on $`[-T_0,0]\times Z_0`$ with $`T_0\le5`$, and suppose

```math
|U_{\varepsilon,p}-U_p|_{C^1}\le\eta_0\quad\text{for }|Y|\le K,\ -T_0\le t'\le0,\text{ and all }p\text{ with }r(p)\le2.\tag{9.2}
```

Let $`\mathcal W=U_{\varepsilon,p}-U_p`$. The two systems have the same form. Their coefficients differ only through $`w_\varepsilon-w_p`$ and its derivatives, which are $`o(1)`$ in $`C^m`$. So as in the uniqueness proof in Section 3.1 of (V)

```math
A^\mu(w_\varepsilon,U_{\varepsilon,p})\,\partial_\mu\mathcal W=\mathcal B\,\mathcal W+f_\varepsilon,\qquad\|f_\varepsilon\|_{H^m}=o(1),
```

where $`\mathcal B`$ is a smooth function of $`w_\varepsilon,w_p,U_{\varepsilon,p},U_p,\partial U_p`$. Apply $`\partial_Y^\alpha`$, $`|\alpha|\le m`$, multiply by $`\partial_Y^\alpha\mathcal W`$ and integrate over $`\Gamma_K\cap\{t_2\le t'\le0\}`$. The lateral boundary terms have a good sign. By (9.2) the $`C^1`$ norms of $`A^\mu`$ and $`\mathcal B`$ are bounded. By the Moser estimates on balls with radii between $`K-5c_0`$ and $`K`$ the commutators are bounded in $`L^2`$ by $`C(\|\mathcal W\|_{H^m}+o(1))`$. Gronwall's inequality gives

```math
\sup_{-T_0\le t'\le0}\|\mathcal W(t')\|_{H^m(|Y|\le K-c_0|t'|)}\le C_m\big(\|\mathcal W(0)\|_{H^m(|Y|\le K)}+o(1)\big)=o(1),\tag{9.3}
```

with $`C_m`$ and $`o(1)`$ independent of $`p`$ and $`T_0`$. By Sobolev's inequality and the equation, $`|\mathcal W|_{C^1}=o(1)`$ for $`|Y|\le20`$, $`-T_0\le t'\le0`$, uniformly in $`p`$ with $`r(p)\le2`$.

The balls $`|Y|\le20`$ around the points $`p`$ with $`r(p)\le2`$ cover the balls $`|Y|\le K`$ around these points, except for a part with $`r\gt 2`$. Changing the centre of a chart changes the coordinates by a linear map that tends to a rotation and the frame by a constant rotation up to $`o(1)`$, and it maps the models into each other up to $`o(1)`$. For $`r\ge\frac32`$ and $`|t|\le t_K`$, with a fixed $`t_K\gt 0`$, the solution is exact Kerr and $`u`$ is the geodesic field normal to $`Z_K`$, by domain of dependence, because $`v_\varepsilon=0`$ there. So in this part $`\mathcal W=O(\varepsilon)`$ by direct rescaling. Hence (9.2) holds with $`\frac12\eta_0`$ in place of $`\eta_0`$ if $`\varepsilon`$ is small, independently of $`T_0`$.

*Step 4: continuation.* Let $`T_\varepsilon\in(0,5]`$ be the supremum of the $`T_0\le5`$ for which a smooth solution on $`[-T_0,0]\times Z_0`$ with (9.2) exists. By (D), Section 5 and Step 2 it is positive. Suppose $`T_\varepsilon\lt 5`$. By (9.3) for every $`m`$, $`U_{\varepsilon,p}`$ is bounded in every $`H^m`$ on $`(-T_\varepsilon,0]`$, so the solution extends smoothly to $`t'=-T_\varepsilon`$. The slice $`\{t'=-T_\varepsilon\}`$ is a complete copy of $`\mathbb R^3`$. It is spacelike, since $`n_0\gt |\vec n|`$ there. By continuity the induced data are smooth and satisfy the constraints, with $`|v|\lt 1`$ and $`\rho\ge0`$. They are exact Kerr data far out. So (D) and Section 5 continue the solution smoothly to $`[-T_\varepsilon-\varsigma,0]`$ for some $`\varsigma\gt 0`$. By Step 3, (9.2) holds at $`-T_\varepsilon`$ with $`\frac12\eta_0`$, so it holds with $`\eta_0`$ for small $`\varsigma`$. This contradicts the choice of $`T_\varepsilon`$. So $`T_\varepsilon=5`$. The constraints are only used on whole slices, so no cut-off of the data is needed. The same argument works for $`0\le t'\le2c_2`$.

The slab $`[-5,2c_2]\times Z_0`$ with this metric is globally hyperbolic with Cauchy surface $`Z_0`$, since its slices are complete with uniformly equivalent metrics and the lapse is bounded above and below. So it is part of the development.

*Step 5: normal coordinates.* By (9.3) the rescaled metric and $`u`$ tend in $`C^3`$ to the model in the coordinates $`(t',Y)`$, $`|Y|\le20`$. The geodesics normal to $`Z_0`$ tend in $`C^3`$ to the lines in direction $`\partial_T`$ of the model. In the model the passage from $`(t',Y)`$ to $`(T,Y)`$ is the diffeomorphism before the lemma, and points with $`|Y|\le10`$, $`-4\le T\le c_2`$ have comoving coordinates with $`|Y|\le15`$. So for small $`\varepsilon`$ the coordinates $`(T,Y)`$ of the lemma are defined there and the stated convergence holds. For $`r\ge2`$ the solution is exact Kerr. $`\square`$

**Sections 5 to 8 with $`\tau=3\varepsilon`$.** The constants $`x_2,x_3,x_4,y_0,y_1`$, $`\delta_1`$, $`c_1`$, $`c_3`$ do not depend on $`\varepsilon`$.

- Section 5. The function $`t`$ and the tube (5.1) are defined for $`|t|\le4\varepsilon`$ (to the past) and $`t\le c_2\varepsilon`$, for small $`\varepsilon`$, since the data for $`x\lt x_1`$ do not depend on $`\varepsilon`$.
- Section 5 also gives that $`\mathcal S`$ is $`C^\infty`$ on the whole slab.
- Lemma 8. In the coordinates of Lemma 12 the leaves of both foliations tend to parallel planes, because their curvatures and tilts are $`O(\varepsilon)`$ on this scale, and $`L`$ tends in $`C^1`$ to a constant null vector. So $`\Psi_\tau`$, $`0\lt \tau\le3\varepsilon`$, is $`C^1`$-close on this scale to a translation by at most $`3`$ units. It is a diffeomorphism onto its image and moves points by $`O(\varepsilon)`$. So the images are foliations and still cover. The sign of $`\theta_+`$ follows from the Raychaudhuri equation as before.
- Section 7 holds for each small $`\tau\gt 0`$ and each $`M_1\in(0,\frac15]`$, with $`\delta`$ small depending on $`\varepsilon`$.
- Section 8 needs that signals up to time $`c_2\varepsilon`$ travel much less than the fixed distances between the tube, $`\mathsf r=\frac14`$, $`\mathsf r=\frac12`$ and $`S`$, which holds for small $`\varepsilon`$.

So the conclusions of Theorem 1 hold with $`\tau=3\varepsilon`$ and $`Z_*=Z_{t_*}`$, $`t_*=-3\varepsilon+T_1`$. We take $`\delta`$ so small that $`T_1\le\varepsilon^2`$.

**Where the dust with angular momentum is.** Along each dust line $`g(u,\partial_\varphi)`$ is constant. For $`s\ge\varepsilon`$ on $`Z_0`$, $`v=0`$ and $`u`$ is normal to $`Z_0`$, so $`g(u,\partial_\varphi)=0`$. The dust that was changed in Section 7 has $`u`$ orthogonal to $`\partial_\varphi`$ as well. So all dust with angular momentum passes $`Z_0`$ at $`0\lt X\lt 1`$. By Lemma 12, at $`T=-3+o(1)`$ it is at positions $`X+v_s(X)T+o(1)`$ in Gaussian coordinates, and $`-0.29\le X+v_s(X)T\le1`$ up to $`o(1)`$. So it lies in $`\{X\lt \frac32\}`$. The dust with $`0\lt X\lt \frac32`$ on $`Z_0`$ lies in $`\{X\lt 2\}`$ at this time.

**These points are outside the event horizon.** Let $`p\in Z_*`$ with $`X(p)\le2`$ and $`r\le\frac32`$ (that is, $`p`$ in the collar region or outside it). In the coordinates of Lemma 12 consider the curve through $`p`$ with coordinate velocity $`-\frac9{10}`$ in the $`X`$-direction. In the limit metric it is timelike, so it is timelike for small $`\varepsilon`$. At time $`0`$ it is at $`X\le2-2.7+o(1)\lt 0`$, that is at a point of $`O`$. So $`p\in J^-(O)\subset J^-(\mathcal I^+)`$. The same curve shows that a neighbourhood of $`p`$ is in $`J^-(\mathcal I^+)`$, so $`p`$ is strictly outside the event horizon. Here we use that this region of $`\mathcal S`$ is part of $`\mathcal S_{out}\subset\mathcal M`$.

Hence all dust with angular momentum is outside the event horizon in $`Z_*`$, where the first horizon is already present (Lemma 9). The sphere $`\{X=2\}`$ in $`Z_*`$ lies in $`J^-(\mathcal I^+)`$ and encloses no angular momentum, so its Komar integral is $`0`$. At $`S`$ the integral is $`1`$, and all the dust is at $`s\ge0`$ on $`Z_0`$, that is on or inside the event horizon. So the whole angular momentum has crossed the event horizon between $`Z_*`$ and $`S`$.

**Energy.** By (4.1), $`\int_{0\lt X\lt 3/2}\mu\,dV\to\frac1{8\pi}\int_S(H_F-h)\,dA`$. Here $`dA=2\sin\theta\,d\theta\,d\varphi`$ and $`H_F-h\ge(\frac65-\frac2{\sqrt{399}})\Sigma^{-1/2}`$. With $`\int_{-1}^1\frac{dx}{\sqrt{1+x^2}}=2\ln(1+\sqrt2)`$ the limit is at least $`(\frac65-\frac2{\sqrt{399}})\ln(1+\sqrt2)\gt 0.969`$. So it is at least $`0.96`$ for small $`\varepsilon`$. $`\square`$

## 10. The question, condition by condition

The question (public issue #17722, wording after its edit of 2027-01-01 04:49 UTC) asks for a globally hyperbolic solution with dust, $`\rho\ge0`$, a metric of class $`C^{1,1}`$ or smoother, and four properties. Take $`\Sigma_0=Z_-`$ and $`\Sigma_1=Z_*`$ in the development $`\mathcal M`$ of Theorem 1, with $`M_2=1`$. The metric is $`C^j`$ with $`j`$ as large as wanted, $`\rho`$ and $`u`$ are at least $`C^1`$ on the support of $`\rho`$, and $`\nabla_a(\rho u^a)=0`$. Where $`\rho=0`$, any measurable unit future-directed $`u`$ can be taken, since it does not enter the equations.

**Property 1 (regular beginning).** $`Z_-\cong\mathbb R^3`$ is a complete asymptotically flat Cauchy surface of $`\mathcal M`$, and by item 1 it contains no closed trapped surface.

**Property 2 (first a subextremal black hole).** $`Z_*=Z^{new}_{t_*}`$ with $`t_*\gt -\tau`$ lies to the future of $`Z_-`$. It is complete and spacelike, and for $`r\ge\frac32`$ it is the slice $`v=F_K(r)+t_*`$ of extremal Kerr, so it is asymptotically flat. By item 2 and its proof the sphere $`S_1=\{R=2M_1\}`$ is the outermost surface with $`\theta_+=0`$ in $`Z_*`$. By Lemma 9 (iii) a neighbourhood of $`S_1`$ is vacuum and isometric to a region of the Schwarzschild solution of mass $`M_1`$ that contains a piece of the future horizon, and $`S_1`$ is a section of this horizon. So $`a=0`$ and $`0\lt M_1\le\frac15M_2`$.

**Property 3 (after a finite time an extremal one).** Take $`v_2=F_K(\frac32)`$, which is finite. Consider the set $`\mathcal R`$ of points of extended extremal Kerr with $`v\ge v_2`$, $`r\ge1`$ and $`v\ge F_K(r)-\tau`$, that is the part after $`Z_-`$. We show that it embeds in $`\mathcal M`$. If $`v\ge F_K(r)`$, the point lies in $`\mathcal K`$ or, for $`r=1`$, in $`\mathcal N`$, because $`v_2\gt 0`$. Both are in $`\mathcal M`$ by Lemma 10. If $`v\lt F_K(r)`$, then $`F_K(r)\gt v_2`$, hence $`r\gt \frac32`$, because $`F_K`$ increases. Put $`t=v-F_K(r)\in[-\tau,0)`$. By Section 5 the metric of $`\mathcal S`$ is exactly Kerr at $`r\ge\frac32`$, $`|t|\lt t_0`$, and this part lies in $`\mathcal S_{out}\subset\mathcal M`$ (Section 8). The two parts fit together along $`O`$. By Lemma 11 (ii) the event horizon to the future of $`\hat Z`$ is $`\mathcal N=\{r=1,v\gt 0\}`$, so $`r=1`$ is the event horizon for $`v\ge v_2`$. In fact it is so from $`S`$ on, that is for all $`v\gt 0`$.

**Property 4 (the matter brings the angular momentum).** $`J_1=0`$ and $`J_2=1`$. Let $`\psi=\partial_\varphi`$ be the axial Killing field of $`\mathcal M`$. The data on $`Z_-`$ are axisymmetric, and the time function that defines $`Z_*`$ is invariant, so $`\psi`$ is tangent to $`Z_*`$ and preserves $`h`$ and $`k`$. Near $`S_1`$ it generates a rotation of the Schwarzschild metric, and far outside it generates the rotations of Kerr. So $`\mathcal L_\psi h=0`$ on $`\Omega`$, and both inequalities of property 4 hold with $`0`$ on the left. By the momentum constraint $`J_2-J_1=1`$ is exactly the angular momentum of the dust in $`\Omega`$ (item 3). By Theorem 2 the data can be chosen such that all of this dust is still outside the event horizon on $`Z_*`$.

**Do the data determine the solution?** In the class of (D), yes. The data are $`C^\infty`$, the maximal development in this class is unique, and all properties hold in it. In the larger class of the question ($`C^{1,1}`$ metric, measurable density and velocity) data of dust need not determine the solution. The preprint *Bodies of dust that touch* by S. Drazsky, cited in the problem, gives examples in which several futures begin where two bodies of dust touch and the classical solution ends. We read its abstract and the first half of its section on several dusts and did not check its proof. We do not prove uniqueness in this larger class. But the four properties do not depend on what happens after the classical solution ends:

**Remark.** Let $`\mathcal M'\supset\mathcal M`$ be a globally hyperbolic solution with a $`C^{1,1}`$ metric that has $`Z_-`$ as a Cauchy surface. Then properties 1 to 4 hold in $`\mathcal M'`$ with the same $`\Sigma_0`$, $`\Sigma_1`$ and $`v_2`$. Properties 1, 2 and 4 concern $`Z_-`$ and $`Z_*`$ only, and $`\mathcal R\subset\mathcal M\subset\mathcal M'`$. It remains to see that the event horizon is the same. The set $`\hat Z`$ is a Cauchy surface of $`\mathcal M'`$ by the argument of Section 8, which uses only the region $`\mathcal Z`$ between $`Z_-`$ and $`\hat Z`$. The proof of Lemma 11 uses only that $`\hat Z`$ is a Cauchy surface, that $`\mathcal E\cup\mathcal N`$ is contained in the spacetime, and that a past causal curve from a point of $`\mathcal E`$ stays in a compact subset of $`\mathcal K`$ until it leaves through $`O`$. This last fact is a property of the Kerr metric. So Lemma 11 holds in $`\mathcal M'`$.

**Where the horizons lie.** The first horizon is a sphere $`R=2M_1`$ strictly inside the event horizon (item 5). On the slice $`Z_*`$ through it, it is the outermost apparent horizon. At the later time $`0`$ the sphere $`S`$, of area $`8\pi M_2^2`$, is a marginally outer trapped sphere of $`Z_0`$, and the outermost apparent horizon has jumped there. Its area $`A=8\pi`$ and angular momentum $`J=1`$ satisfy $`A=8\pi|J|`$ and $`M_2^2=\frac A{16\pi}+\frac{4\pi J^2}A=\frac12+\frac12`$, as they must for extremal Kerr. So $`S`$ is an equality case of the inequality $`A\ge8\pi|J|`$ (Dain and Reiris, arXiv 1102.5215, proved there for maximal axisymmetric data).

**Energy conditions.** This is not part of the question. Dust with $`\rho\ge0`$ satisfies the weak, null, dominant and strong energy conditions. So no pointwise condition on the energy tensor that holds for all tensors $`\rho u\otimes u`$ with $`\rho\ge0`$ forbids the process.

## 11. What is not claimed

- The theorems cover $`0\lt M_1\le\frac15M_2`$. The factor $`\frac15`$ is not optimal. Nothing is claimed for larger $`M_1`$ or for a first hole that rotates.
- $`Z_-`$ already meets the black hole region (the event horizon has started before $`Z_-`$). $`Z_-`$ contains no trapped surface, as the question asks, but it is not contained in $`J^-(\mathcal I^+)`$. In the papers of Kehle and Unger (arXiv 2211.15742) and of Czimek (arXiv 2610.35836) the initial surface is contained in $`J^-(\mathcal I^+)`$.
- When the first hole forms, the event horizon is already close to $`S`$. On $`Z_*`$ it lies at a distance of order $`\tau`$ from $`S`$ (item 5 and the finite speed of signals), and $`\tau`$ is small. The first hole, of mass at most $`\frac15M_2`$, lies deep inside it. So the event horizon is not shown to grow from a small one. What grows from the first hole to the final one is the outermost apparent horizon, by a jump.
- Uniqueness among all solutions with a $`C^{1,1}`$ metric and measurable density and velocity is not proved (Section 10).
- Collisionless matter with a smooth velocity distribution is not treated.
- Nothing is said about the interior at late times, for example about shell crossings of the dust inside the black hole.

## 12. Relation to earlier work

- The proposer of this problem (S. Drazsky, public issue #17722) announces there an own manuscript in preparation that addresses the same question with a computer-assisted proof. It was not public when this text was written, so it could not be compared. Nothing from it was available or used here.
- Kehle and Unger (arXiv 2211.15742) disproved the third law with a charged scalar field in spherical symmetry. In arXiv 2402.10190 (Remark 1.7) they note that an axisymmetric vacuum collapse cannot end in Kerr with nonzero angular momentum.
- Czimek (arXiv 2610.35836, Theorem B) announces first a Schwarzschild apparent horizon and later an exactly extremal Kerr event horizon in vacuum, without axial symmetry. This is the closest earlier result. The initial surface there lies in $`J^-(\mathcal I^+)`$, and ours does not. New here: matter carries the angular momentum, the data are axisymmetric and smooth, and the proof needs no large-data characteristic gluing. We did not check that proof and do not use it.
- Crump, Gadioux, Reall and Santos (arXiv 2601.20955) give numerical vacuum solutions in five dimensions in which a Schwarzschild hole becomes an extremal rotating hole in finite time. Ours are four-dimensional, with matter, and proved.
- Tapia del Moral (arXiv 2611.34542) has counterexamples without charge for $`\Lambda\gt 0`$, in spherical symmetry, with a scalar field and extremal Schwarzschild-de Sitter as final state. So ours is not the first counterexample without charge. Here $`\Lambda=0`$ and the final state is Kerr.
- The theorem with charged dust in arXiv 2612.47328 (Theorem 1.4) is spherical and ends in extremal Reissner-Nordström.
- East (arXiv 2511.20567, discussion) leaves counterexamples with rotating matter to future work. Turiaci and Wu (arXiv 2609.26875, Section 5) write that for Kerr "matching the solution to the asymptotically flat region remains to be done".
- The corner condition is known. In arXiv 2109.11070 (Theorem 1.1 and the formula for $`|\omega|^2`$ in its section on quasilocal mass) it reads $`H_--H_+\ge|\omega_--\omega_+|`$ with $`\omega=\pi(\cdot,\nu)`$, $`\pi=k-(\mathrm{tr}\,k)g`$, and $`|\omega|^2=|\mathrm{tr}_Sk|^2+|k(\cdot,\nu)^T|^2`$. So it includes a jump of $`\mathrm{tr}_Sk`$, and with $`k=0`$ inside it is the inequality $`H_F-h\ge\sqrt{h^2+|\zeta|^2}`$ of Lemma 3 (iv), which holds here strictly. There it is used for a positive mass theorem. A later form, arXiv 2607.19320, condition (7), assumes $`\mathrm{tr}_Sk`$ equal on both sides, so it does not cover our corner. New here is the smoothing in Lemma 5: it acts on one side only, keeps the Kerr side exact, and keeps $`|j|\lt \mu`$ up to the edge, where both vanish. Lemma 5 is proved in full and does not use these papers. The collar also handles the jump of $`\mathrm{tr}_Sk`$.
