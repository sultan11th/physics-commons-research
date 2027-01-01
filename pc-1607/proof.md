# The orbit that carries the min-max level $`c_N`$ is irrationally elliptic

## 0. Setting and statement

Let $`n\ge 2`$. Let $`\Sigma=\partial K\subset\mathbb R^{2n}`$ be compact, of class $`C^2`$, with positive definite second fundamental form and $`0\in\operatorname{int}K`$. Assume that $`\Sigma`$ has finitely many prime closed characteristics $`y_1,\dots,y_Q`$. The matrix $`J`$ satisfies $`J^2=-1`$, and $`\dot x=JN(x)`$ on $`\Sigma`$. Fix $`1\lt \alpha\lt 2`$ and $`H_\alpha=j^\alpha`$, where $`j`$ is the gauge of $`K`$. Put $`\beta=\alpha/(\alpha-1)\gt 2`$.

**Indices.** $`i(x,m)`$ and $`\nu(x,m)`$ are the Maslov-type index and nullity of the $`m`$-th iterate $`x^m`$, and $`D_x`$ is the mean index of $`x`$. Write $`i^E(x^m)=i(x,m)-n`$.

**External inputs.** These are used as published.

- (E1) Long and Zhu [LZ], Lemma 1.1, Lemma 1.2, Corollary 1.2: $`i(x,m)-n`$ and $`\nu(x,m)`$ are the index and nullity of the second variation of the dual functional $`f(u)=\int_0^1\{\frac12(Ju,\Pi u)+H_\alpha^*(-Ju)\}dt`$ at the critical point given by $`x^m`$. In particular $`i(x,1)\ge n`$.
- (E2) [LZ], Lemma 1.3: the monodromy $`\gamma_x(\tau)`$ is symplectically conjugate to $`N_1(1,1)\diamond M'`$ with $`M'\in \mathrm{Sp}(2n-2)`$.
- (E3) Long's normal form and iteration formula, [LZ] Definition 6.2, Theorems 6.5 and 6.7. The form is reached by a path in $`\Omega^0(M)`$. This path keeps the spectrum on the unit circle $`\mathbb U`$ and keeps $`\dim_{\mathbb C}\ker(M-\lambda)`$ for every $`\lambda\in\mathbb U`$. It is not a conjugation in general. This matters in Step 4 of Section 6.
- (E4) The tuple $`(N,m_1,\dots,m_q)`$ of Liu and Ou [LO], Theorems 2.1, 2.2 and 2.4.
- (E5) Standard topology: the Smith inequality for $`\mathbb Z_2`$ acting on a compact finite-dimensional space, the Lefschetz fixed point theorem, the Fadell-Rabinowitz index, the Künneth formula, invariance of the local homology of an isolated critical point along a $`C^1`$ family in which it stays uniformly isolated, and Bohr's theorem that the return times of a linear flow on a torus to a neighbourhood of its starting point have bounded gaps.

**Coefficients.** $`H(\cdot)_{\mathbb F}`$ denotes homology or cohomology with coefficients in the field $`\mathbb F`$.

**Normal form notation.** The form has blocks $`N_1(1,1)^{p_-}`$, $`I_{2p_0}`$, $`N_1(1,-1)^{p_+}`$, $`N_1(-1,1)^{q_-}`$, $`-I_{2q_0}`$, $`N_1(-1,-1)^{q_+}`$, rotations $`R(\theta_1),\dots,R(\theta_r)`$, $`r_*`$ nontrivial blocks $`N_2`$ with angles $`\alpha_j`$, $`r_0`$ trivial blocks $`N_2`$ with angles $`\beta_j`$, and $`k`$ hyperbolic planes. By (E2) $`p_-\ge1`$. The size is

```math
n=p_-+p_0+p_++q_-+q_0+q_++r+2r_*+2r_0+k. \tag{0.1}
```

A tilde counts the blocks with angle in $`2\pi\mathbb Q`$. With $`E(a)=\min\{z\in\mathbb Z:z\ge a\}`$, and $`\varphi(a)=0`$ for $`a\in\mathbb Z`$, $`\varphi(a)=1`$ otherwise, and $`e(m)=1`$ for even $`m`$, $`0`$ for odd $`m`$:

```math
i(m)=m(i(1)+p_-+p_0-r)+2\sum_l E\big(\tfrac{m\theta_l}{2\pi}\big)-r-p_--p_0-e(m)(q_0+q_+)+2\sum_j\big(\varphi(\tfrac{m\alpha_j}{2\pi})-1\big), \tag{0.2}
```

```math
\nu(m)=p_-+2p_0+p_++e(m)(q_-+2q_0+q_+)+2\#\{\text{angles }\vartheta\in\{\theta_l,\alpha_j,\beta_j\}: m\vartheta\in2\pi\mathbb Z\}, \tag{0.3}
```

```math
D=i(1)+p_-+p_0-r+\sum_l\theta_l/\pi. \tag{0.4}
```

Write $`\mathrm{top}(m)=i(m)+\nu(m)-1`$. Let $`P_x`$ be the least common multiple of $`2`$ and the orders of all roots of unity among the eigenvalues of $`\gamma_x(\tau)`$.

**Min-max levels and the assignment.** Let $`c_k=\inf\{c\lt 0:\operatorname{ind}[f]_c\ge k\}`$, where $`\operatorname{ind}`$ is the rational Fadell-Rabinowitz index. For an iterate $`x^m`$ let $`CH_*(x^m)`$ be the $`S^1`$-equivariant critical module of its critical circle with rational coefficients (Section 3). Call $`x^m`$ *visible* if $`CH_*(x^m)\ne0`$. Theorem B below shows that for every $`k`$ exactly one visible iterate lies on the level $`c_k`$, that its module is $`\mathbb Q`$ in degree $`2k-2`$, and that $`i(x,m)\le 2k-2+n\le \mathrm{top}(m)`$. This iterate is called the *carrier* of $`c_k`$. It is the critical point at which the index of the sublevels jumps from $`k-1`$ to $`k`$. The variational assignment $`p(k)`$ of [LZ], Lemma 3.1, and [LO], Theorem 2.4, is understood in this sense. Remark 6.3 discusses the purely numerical reading.

**Theorem A.** Let $`a\in A(v)`$ and let $`(N,m_1,\dots,m_q)`$ be a tuple of [LO], Theorem 2.4, with $`\epsilon,\delta`$ small enough and $`N`$ large enough, as specified next. Then the carrier of $`c_N`$ is $`x^{2m}`$ with $`x=x_{j(1)}`$, $`m=m_{j(1)}`$, and $`x`$ is irrationally elliptic: $`\gamma_x(\tau)`$ is symplectically conjugate to $`N_1(1,1)\diamond R(\theta_1)\diamond\cdots\diamond R(\theta_{n-1})`$ with all $`\theta_l/2\pi`$ irrational.

**Thresholds.** Let $`x_1,\dots,x_q`$ be the infinitely variationally visible orbits and let $`M_0`$ be the fixed integer $`M`$ in $`m_j=([N/(M_0D_j)]+\chi_j)M_0`$ of [LO]. It is enough that

- (T1) $`2M_0D_j\epsilon+2n\delta\lt 2`$ for $`j=1,\dots,q`$,
- (T2) $`\delta\lt \frac12`$, and $`\delta`$ is smaller than the distance of $`\frac{\theta}{2\pi}`$ to $`\mathbb Z`$ for every rotation angle $`\theta`$ in the normal forms of $`x_1,\dots,x_q`$,
- (T3) $`N\gt K`$ and $`m_j\ge1`$ for all $`j`$, where $`K`$ is such that every level $`c_k`$ with $`k\gt K`$ is carried by an orbit that carries infinitely many levels. Such a $`K`$ exists because there are finitely many prime orbits.

These conditions depend only on $`\Sigma`$ and $`M_0`$. For every $`a\in A(v)`$ there are infinitely many tuples that satisfy them, by [LO], Theorems 2.1 and 2.2.

So Assumption A of [LO] holds for the orbit $`x_{j(1)}`$ that carries the min-max level $`c_N`$, for every $`n\ge3`$, for every direction $`a`$, for $`C^2`$ hypersurfaces, with no nondegeneracy assumption.

**Corollary.** Under the hypotheses above, $`\Sigma`$ has at least $`n`$ prime closed characteristics, and at least two of them are irrationally elliptic.

## 1. The functional and its finite-dimensional reduction

Let $`h`$ be the support function of $`K`$. Since $`\Sigma`$ is $`C^2`$ with positive curvature, the Gauss map is a $`C^1`$ diffeomorphism. So $`h\in C^2(\mathbb R^{2n}\setminus0)`$, $`h'(v)\in\Sigma`$ is the point with outer normal direction $`v`$, and the matrix $`S(v)=\nabla^2(h^2/2)(v)=hh''+h'\otimes h'`$ is positive definite. Indeed $`h''\ge0`$ has kernel $`\mathbb Rv`$, and $`h'(v)\cdot v=h(v)\gt 0`$. $`S`$ is homogeneous of degree $`0`$, so $`c_0\le S\le C_0`$ with constants $`c_0,C_0\gt 0`$.

Let $`X=\{u\in L^2(\mathbb R/\mathbb Z,\mathbb R^{2n}):\int u=0\}`$. Let $`\Pi u`$ be the primitive of $`u`$ with mean zero. Put

```math
G(u)=\tfrac14\int h(-Ju)^2,\qquad A(u)=\tfrac12\int(-Ju)\cdot\Pi u,\qquad F_t=G-tA,\qquad \psi=G/A\ \text{ on }\{A\gt 0\}.
```

$`G`$ is $`C^{1,1}`$ and uniformly convex. For $`t\gt 0`$ put $`L^t=\{u\in X:F_t(u)\lt 0\}`$. Since $`G\gt 0`$ off $`0`$, $`L^t=\{A\gt 0,\psi\lt t\}`$. The circle acts on $`X`$ by time shifts and everything is invariant.

**Critical points.** $`u\neq0`$ is critical for $`\psi`$ with $`\psi(u)=t`$ iff $`F_t'(u)=0`$, that is, with $`v=-Ju`$,

```math
z:=\tfrac12h(v)h'(v)=t\,\Pi u+\text{const}. \tag{1.1}
```

($`F_t'(u)=0`$ gives $`F_t(u)=0`$ by homogeneity.) Then $`z\in C^1`$ and $`\dot z=tJv`$. The gauge of $`z`$ is $`h(v)/2`$, and $`v`$ is normal to the level of $`j`$ at $`z`$, so $`j(z)`$ has derivative proportional to $`v\cdot Jv=0`$. So $`h(v)=l`$ is constant, $`l\gt 0`$, and $`2z/l`$ runs on $`\Sigma`$ along a closed characteristic $`y^m`$. Conversely each $`y^m`$ gives such a $`u`$, unique up to scaling and shift. The action of $`2z/l`$ is $`(4t^2/l^2)A(u)=(4t^2/l^2)(l^2/4t)=t`$. So the critical values of $`\psi`$ are the numbers $`ma_j`$, where $`a_j\gt 0`$ is the action of $`y_j`$. They form a discrete set. Call $`t`$ *regular* if it is not a critical value. Since $`v\mapsto\nabla(h^2/4)(v)=\frac12h(v)h'(v)`$ is a $`C^1`$ diffeomorphism of $`\mathbb R^{2n}\setminus0`$ (its derivative $`\frac12S`$ is positive definite), also $`v\in C^1`$.

**Reduction.** Fix $`T_0\gt 0`$. Let $`Y`$ be the space of loops in $`X`$ with Fourier modes $`|k|\gt \mathcal N`$ only, and $`X_{\mathcal N}`$ the space of loops in $`X`$ with modes $`1\le|k|\le\mathcal N`$. On $`Y`$ we have $`|A(y)|\le\|y\|^2/(4\pi\mathcal N)`$. So for $`\mathcal N`$ large all $`F_t`$ with $`t\le T_0`$ are uniformly convex in the direction $`Y`$. For $`x\in X_{\mathcal N}`$ let $`y_t(x)`$ be the unique minimiser of $`F_t(x+\cdot)`$ on $`Y`$, and $`g_t(x)=F_t(x+y_t(x))`$. Then:

1. $`y_t(x)`$ is locally Lipschitz in $`(t,x)`$, $`g_t`$ is $`C^{1}`$ with locally Lipschitz gradient, $`g_t'(x)=F_t'(x+y_t(x))|_{X_{\mathcal N}}`$, and $`\partial_tg_t(x)=-A(x+y_t(x))`$. Also $`g_t(\lambda x)=\lambda^2g_t(x)`$ for $`\lambda\gt 0`$, and $`g_t`$ is $`S^1`$-invariant.
2. Let $`\mathbb S`$ be the unit sphere of $`X_{\mathcal N}`$ and $`U_t=\{x\in\mathbb S:g_t(x)\lt 0\}`$. The homotopy $`(x,y)\mapsto(x,(1-s)y+sy_t(x))`$ decreases $`F_t`$ by convexity. Moreover $`F_t(0+y)\ge0`$, so $`x\ne0`$ on $`L^t`$. So $`x+y\mapsto x/|x|`$ is an $`S^1`$-homotopy equivalence $`L^t\to U_t`$, compatible with the inclusions for $`t\lt t'\le T_0`$.
3. Let $`M_t=\{x\in\mathbb S:g_t(x)\le0\}`$, a compact set. If $`g_t(x)=0`$ and the derivative of $`g_t|_{\mathbb S}`$ vanishes at $`x`$, then $`g_t'(x)=0`$ since the radial derivative is $`2g_t(x)=0`$. So $`F_t'(x+y_t(x))=0`$ and $`t`$ is a critical value. So for regular $`t`$, $`M_t`$ is a compact $`C^1`$ manifold with boundary and $`U_t\subset M_t`$ is an $`S^1`$-homotopy equivalence.
4. If $`g_t(x)\le0`$ and $`x\neq0`$ then $`A(x+y_t(x))\ge G(x+y_t(x))/t\gt 0`$, so $`g_t(x)`$ is strictly decreasing in $`t`$ there. For small $`t`$ it is positive. So for $`x\in U_{T_0}`$ there is a unique $`\Psi(x)=t`$ with $`g_t(x)=0`$, $`\Psi`$ is $`C^1`$ with locally Lipschitz gradient, and $`M_t=\{\Psi\le t\}`$ for $`t\lt T_0`$. The critical points of $`\Psi`$ are exactly the points $`x/|x|`$ with $`x+y`$ critical for $`\psi`$. Each iterate $`y_j^m`$ with $`ma_j\lt T_0`$ gives exactly one critical circle, with isotropy group $`\mathbb Z_m`$.
5. No point of $`\mathbb S`$ is fixed by all of $`S^1`$, since a constant loop of mean zero is $`0`$.

**$`\Psi`$ is $`C^2`$ near its critical circles.** Let $`u_0=x_0+y_{t_0}(x_0)`$ be critical. For $`(t,x)`$ near $`(t_0,x_0)`$ put $`u=x+y_t(x)`$, $`v=-Ju`$. Minimality on $`Y`$ says that $`\frac12(hh')(v)-t\Pi u`$ has only modes $`|k|\le\mathcal N`$. These finitely many coefficients depend continuously on $`(t,x)`$, and $`\Pi:L^2\to C^0`$ is continuous. So $`\frac12(hh')(v)`$ depends continuously on $`(t,x)`$ in $`C^0`$. The map $`v\mapsto\frac12(hh')(v)`$ is a homeomorphism with Lipschitz inverse, so $`v`$ depends continuously on $`(t,x)`$ in $`C^0`$. Since $`|v|`$ is bounded below at $`(t_0,x_0)`$, it is so nearby. For two such $`v,v'`$ we have $`\frac12(hh')(v')-\frac12(hh')(v)=B(v'-v)`$ with $`B=\frac12\int_0^1S(v+s(v'-v))ds`$, a continuous matrix function that converges in $`C^0`$ to $`\frac12S(v)`$ as $`v'\to v`$. Write $`\kappa=(t,x)`$, $`\kappa'=(t',x')`$, $`y=y_t(x)`$, $`y'=y_{t'}(x')`$, $`u'=x'+y'`$. Subtracting the two minimality conditions and testing with $`\zeta\in Y`$ gives

```math
Q^B(y'-y,\zeta)=-Q^B(x'-x,\zeta)+(t'-t)\int(-J\zeta)\cdot\Pi u',\qquad Q^B(\eta,\zeta):=\int(-J\zeta)\cdot B(-J\eta)-t\int(-J\zeta)\cdot\Pi\eta .
```

Since $`B\ge\frac{c_0}2`$, the form $`Q^B`$ is coercive on $`Y`$ with a constant independent of $`\kappa,\kappa'`$ (this is the choice of $`\mathcal N`$). As $`\kappa'\to\kappa`$, $`Q^B`$ converges in operator norm to the form $`Q_0`$ below and $`\Pi u'\to\Pi u`$. So $`y'-y=\Lambda_\kappa(\kappa'-\kappa)+o(|\kappa'-\kappa|)`$, where the linear map $`\Lambda_\kappa`$ is obtained by solving the limit equation on $`Y`$ (Lax-Milgram). $`\Lambda_\kappa`$ depends continuously on $`\kappa`$, because $`Q_0`$ does. So $`y_t(x)`$ is $`C^1`$ in $`(t,x)`$ with values in $`L^2`$. The quadratic form is

```math
Q_0(\eta,\zeta)=\tfrac12\int(-J\zeta)\cdot S(v)(-J\eta)-t\int(-J\zeta)\cdot\Pi\eta. \tag{1.2}
```

So $`g_t'(x)=F_t'(x+y_t(x))|_{X_{\mathcal N}}`$ is $`C^1`$ in $`(t,x)`$, and $`g`$ and $`\Psi`$ are $`C^2`$ there. At a critical point the Hessian of $`g_t`$ is the reduction (Schur complement) of $`Q_0`$ along $`Y`$, where $`Q_0`$ is positive definite. So it has the index and nullity of $`Q_0`$ on $`X`$. The Hessian of $`\Psi`$ on $`\mathbb S`$ is a positive multiple of the Hessian of $`g_t`$ restricted to $`T\mathbb S`$. The radial direction is in the kernel, because $`Q_0(u,\cdot)=F_t'(u)=0`$.

**Lemma 1 (index).** At the critical circle of $`x^m`$, the Hessian of $`\Psi`$ on $`\mathbb S`$ has index $`i^E(x^m)=i(x,m)-n`$ and nullity $`\nu(x,m)`$ (the orbit direction included).

*Proof.* By (E1) and the preceding paragraph it is enough to show that the second variation $`f''`$ has the index of $`Q_0`$ and the nullity of $`Q_0`$ minus one. We have $`H_\alpha^*=Ch^\beta`$ with $`C\gt 0`$, and $`f=-A+C\int h(-Ju)^\beta`$. At a critical point $`h(v)=l`$ is constant. The first-order conditions for $`f`$ and for $`F_t/t`$ have the same form, $`C\beta l^{\beta-1}h'(v)=\Pi u+`$const and $`\frac1{2t}l\,h'(v)=\Pi u+`$const. So after scaling $`u`$ we have the same $`u`$ and $`C\beta l^{\beta-2}=\frac1{2t}`$. Since $`\nabla^2h^\beta=\beta h^{\beta-2}(hh''+(\beta-1)h'\otimes h')`$,

```math
t f''(\eta,\eta)=Q_1(\eta,\eta):=Q_0(\eta,\eta)+\tfrac{\beta-2}2\int\ell(\eta)^2,\qquad \ell(\eta)(s)=h'(v(s))\cdot(-J\eta(s)).
```

For $`\rho\in W^{1,2}(\mathbb R/\mathbb Z)`$ put $`\eta_\rho=(\rho u)'\in X`$. Recall $`v\in C^1`$. Homogeneity gives $`S(v)v=l\,h'(v)=2z`$, and differentiating $`l\,h'(v)=2z`$ gives $`S(v)\dot v=2\dot z=2tu`$. So $`\frac12S(v)(\rho'v+\rho\dot v)=\rho'z+t\rho u`$, and $`\Pi\eta_\rho=\rho u-`$const. Inserting this in (1.2),

```math
Q_0(\eta_\rho,\zeta)=\int\rho'\,z\cdot(-J\zeta)=\tfrac l2\int\rho'\,\ell(\zeta)\quad(\zeta\in X).
```

Also $`\ell(\eta_\rho)=\rho'h(v)+\rho\,(h(v))'=l\rho'`$. So $`Q_0(\eta_\rho,\eta_\rho)=\frac{l^2}2\int\rho'^2`$.
Given $`\eta\in X`$, choose $`\rho`$ with $`l\rho'=\ell(\eta)-\int\ell(\eta)`$. Then $`\ell(\eta-\eta_\rho)`$ is constant. So $`X=R\oplus Z`$ with $`R=\{\eta_\rho:\int\rho=0\}`$ and $`Z=\{\eta:\ell(\eta)\text{ constant}\}`$. (The intersection is $`0`$, because $`l\rho'`$ constant forces $`\rho'=0`$.) $`R`$ and $`Z`$ are orthogonal for $`Q_0`$, and for $`\int\ell(\cdot)\ell(\cdot)`$, since $`\int\rho'=0`$. Both $`Q_0`$ and $`Q_1`$ are positive definite on $`R`$, with $`Q_0\geq c\,\|\rho'\|^2`$. On $`Z`$ we have $`Q_1=Q_0+\frac{\beta-2}2\ell(\cdot)^2`$. Now $`u\in Z`$, $`\ell(u)=h'(v)\cdot v=l\ne0`$ and $`Q_0(u,\cdot)=0`$. So $`Z=\mathbb Ru\oplus Z_0`$ with $`Z_0=\ker\ell`$, $`Q_0=0\oplus Q_0|_{Z_0}`$ and $`Q_1=\frac{\beta-2}2\ell^2\oplus Q_0|_{Z_0}`$. So both have index equal to the index of $`Q_0|_{Z_0}`$, and $`Q_0`$ has one more null direction. $`\square`$

**Levels of $`f`$ and of $`\psi`$.** For $`A(u)\gt 0`$, $`\min_{\lambda\gt 0}f(\lambda u)=-\kappa(A(u)^\beta/G_\beta(u)^2)^{1/(\beta-2)}`$ with $`G_\beta=\int h(-Ju)^\beta`$ and $`\kappa=\kappa(\alpha)\gt 0`$. So there is an increasing bijection $`c\mapsto t(c)`$ from $`(-\infty,0)`$ to $`(0,\infty)`$ such that $`f(u)\le c`$ implies $`\frac14G_\beta^{2/\beta}(u)\le t(c)A(u)`$, with the converse after an optimal scaling. By Jensen $`\frac14(\int h)^2\le G\le\frac14G_\beta^{2/\beta}`$. So $`[f]_c\subset\{A\gt 0,\psi\le t(c)\}`$.
Conversely, let $`u\in X`$, $`A(u)\gt 0`$, $`x=\Pi u`$, $`l=\int h(-Ju)\gt 0`$. Let $`\sigma(s)=s_0+\frac1l\int_0^sh(-Ju)`$, where $`s_0`$ is fixed by $`\int_0^1(\sigma(s)-s)ds=0`$. Where $`\sigma`$ is constant, $`x`$ is constant, so $`x=\tilde x\circ\sigma`$ defines a loop $`\tilde x`$. The $`h`$-length $`\int h(-Jx')`$ over an arc does not depend on the parametrisation, so the $`h`$-length of $`\tilde x`$ over an interval is $`l`$ times its length, and $`\tilde x`$ is Lipschitz. The chain rule $`x'(s)=\tilde x'(\sigma(s))\sigma'(s)`$ and $`h(-Jx'(s))=l\sigma'(s)`$ give $`h(-J\tilde x'(\sigma(s)))=l`$ for almost every $`s`$ with $`\sigma'(s)\gt 0`$. The map $`\sigma`$ sends the set $`\{\sigma'=0\}`$ to a null set, so $`h(-J\tilde x')=l`$ almost everywhere. Also $`A(\tilde x')=A(u)`$. The map $`u\mapsto\tilde x'`$ commutes with shifts: for $`x_\theta=x(\cdot+\theta)`$ the normalisation gives $`\sigma_\theta(s)=\sigma(s+\theta)-\theta`$, so $`\tilde x_\theta=\tilde x(\cdot+\theta)`$. It is continuous into $`L^\beta`$: let $`u_i\to u`$ in $`L^2`$. Then $`h(-Ju_i)\to h(-Ju)`$ in $`L^1`$, so $`l_i\to l\gt 0`$, $`\sigma_i\to\sigma`$ uniformly, and $`x_i\to x`$ uniformly. The $`\tilde x_i`$ have a common Lipschitz constant $`C`$. So $`|\tilde x_i(\sigma_i(s))-\tilde x(\sigma_i(s))|\le|x_i(s)-x(s)|+|\tilde x(\sigma(s))-\tilde x(\sigma_i(s))|\le\|x_i-x\|_\infty+C\|\sigma_i-\sigma\|_\infty`$, and $`\sigma_i`$ is onto modulo $`1`$, so $`\tilde x_i\to\tilde x`$ uniformly. So $`\tilde x_i'\rightharpoonup\tilde x'`$ weakly in $`L^2`$, and $`G(\tilde x_i')=l_i^2/4\to l^2/4=G(\tilde x')`$. Uniform convexity gives $`G(\tilde x_i')\ge G(\tilde x')+G'(\tilde x')(\tilde x_i'-\tilde x')+\frac{c_0}4\|\tilde x_i'-\tilde x'\|^2`$, and the linear term tends to $`0`$. So $`\tilde x_i'\to\tilde x'`$ strongly in $`L^2`$, and boundedness gives it in $`L^\beta`$. With the optimal scaling we get an equivariant map $`\{A\gt 0,\psi\le t(c)\}\to[f]_c`$. So both sets have the same index. The reduction of item 2 works in the same way for $`\{F_t\le0\}\setminus0=\{A\gt 0,\psi\le t\}`$ and $`M_t`$. So for regular $`t(c)`$

```math
\operatorname{ind}[f]_c=\operatorname{ind}M_{t(c)}. \tag{1.3}
```

At an iterate $`x^m`$, where $`h(v)`$ is constant, $`f=c`$ iff $`\psi=t(c)`$. So the levels $`c_k`$ of $`f`$ correspond to the levels $`\inf\{t:\operatorname{ind}M_t\ge k\}`$ of $`\psi`$. We denote these also by $`c_k`$.

**Lemma 2 (null-homotopy).** Let $`a_{\min}=\min\psi=\min_ja_j`$. If $`s\gt a_{\min}`$ and $`t\gt 0`$, the inclusion $`L^t\subset L^{t+s}`$ is homotopic to a constant.

*Proof.* Choose $`w`$ with $`F_s(w)\lt 0`$. For $`u\in X`$, $`0\lt \lambda\lt 1`$ and $`a,b\in\mathbb R`$, let $`C_\lambda(au,bw)`$ be $`\frac a\lambda u(\frac\cdot\lambda)`$ on $`[0,\lambda]`$ and $`\frac b{1-\lambda}w(\frac{\cdot-\lambda}{1-\lambda})`$ on $`[\lambda,1]`$. This is the velocity of the concatenation of the loops $`a\Pi u`$ and $`b\Pi w`$ at a common base point. Areas add and energies scale with the duration:

```math
A(C_\lambda)=a^2A(u)+b^2A(w),\qquad G(C_\lambda)=\tfrac{a^2}\lambda G(u)+\tfrac{b^2}{1-\lambda}G(w)\qquad(a,b\ge0).
```

First let $`\lambda`$ decrease from $`1`$ to $`\lambda_0=\frac t{t+s}`$ with $`a=1,b=0`$. For $`u\in L^t`$ we get $`F_{t+s}=\frac{1}\lambda G(u)-(t+s)A(u)\le\frac{t+s}t(G(u)-tA(u))\lt 0`$. Then with $`\lambda=\lambda_0`$ let $`(a,b)`$ go from $`(1,0)`$ to $`(0,1)`$ on the quarter circle. Here

```math
F_{t+s}(C_{\lambda_0})=a^2\tfrac{t+s}tF_t(u)+b^2\tfrac{t+s}sF_s(w)\lt 0.
```

The homotopy is continuous in $`L^2`$, stays in $`L^{t+s}`$, and ends at a loop that does not depend on $`u`$. $`\square`$

**Lemma 3 (doubling).** If $`t`$ and $`2t`$ are regular and $`M_t\ne\emptyset`$, then $`\dim H_*(M_t)_{\mathbb F_2}\le\dim H_*(M_{2t})_{\mathbb F_2}`$ (total dimensions).

*Proof.* For $`w\in X`$ let $`w^{(2)}(s)=w(2s)`$. Then $`G(w^{(2)})=G(w)`$ and $`A(w^{(2)})=\frac12A(w)`$, so $`F_{2t}(w^{(2)})=F_t(w)`$. The loops $`w^{(2)}`$ are the fixed points of the shift by $`\frac12`$, which generates $`\mathbb Z_2\subset S^1`$. Choose $`\mathcal N`$ even and large for the level $`2t`$. If $`x\in X_{\mathcal N}`$ is fixed by $`\mathbb Z_2`$, so is $`y_{2t}(x)`$ by uniqueness. So the fixed set of $`\mathbb Z_2`$ in $`M_{2t}`$ (built with $`\mathcal N`$) is $`M_t`$ (built with $`\mathcal N/2`$). Both are compact $`C^1`$ manifolds with boundary, so singular and Čech cohomology agree and the Smith inequality applies. $`\square`$

## 2. Index arithmetic

**Lemma 4.** $`i(m+1)\ge i(m)+\nu(m)+1`$ for every $`m\ge1`$. So $`D\ge2`$, and the intervals $`[i(m),\mathrm{top}(m)]`$ are disjoint and increasing in $`m`$.

*Proof.* By (0.2) and (0.3), $`i(m+1)-i(m)-\nu(m)`$ is $`i(1)`$ plus the following contributions. $`N_1(1,1)`$: $`1-1=0`$. $`I_2`$: $`1-2=-1`$. $`N_1(1,-1)`$: $`-1`$. $`N_1(-1,1)`$: $`0`$ or $`-1`$. $`-I_2`$: for even $`m`$, $`1-2=-1`$, for odd $`m`$, $`-1`$. $`N_1(-1,-1)`$: for even $`m`$, $`1-1=0`$, for odd $`m`$, $`-1`$. $`R(\theta)`$: $`-1+2[E(\frac{(m+1)\theta}{2\pi})-E(\frac{m\theta}{2\pi})]-2[m\theta\in2\pi\mathbb Z]\ge-1`$, because the difference of $`E`$ is nonnegative and is $`1`$ if $`m\theta\in2\pi\mathbb Z`$. Nontrivial $`N_2`$: if $`m\alpha\in2\pi\mathbb Z`$ then $`2(1-0)-2=0`$, otherwise $`\ge-2`$. Trivial $`N_2`$: $`0`$ or $`-2`$. Hyperbolic planes: $`0`$. Each contribution is at least minus the size of the block, and $`0`$ for $`N_1(1,1)`$. By (0.1) the sum is at least $`i(1)-(n-p_-)\ge i(1)-n+1\ge1`$. $`\square`$

**Recurrence data.** Let $`2M`$ be a positive even multiple of $`P_x`$ such that $`\frac{2M\theta_l}{2\pi}=I_l+\tau_l`$ with $`I_l\in\mathbb Z`$ and $`|\tau_l|`$ small. Then $`\tau_l=0`$ for rational $`\theta_l/2\pi`$, and $`\tau_l\ne0`$ for irrational ones. Put

```math
d=d(x^{2M})=2M(i(1)+p_-+p_0-r)+2\sum I_l .
```

This is an even integer, and by (0.4) $`d=2MD-2\sum\tau_l`$. Let $`\Delta=\#\{l:\tau_l\gt 0\}\le r-\tilde r`$.

**Lemma 5.** If all $`|\tau_l|`$ are smaller than the distance of every irrational $`\frac{\theta_l}{2\pi}`$ to $`\mathbb Z`$ and smaller than $`\frac12`$, and also smaller than the distance of every nonintegral rational $`\frac{\theta_l}{2\pi}`$ to $`\mathbb Z`$, then

(a) $`i(2M+1)=d+i(1)\ge d+n`$.

(b) $`\mathrm{top}(2M)=d+2\Delta-r+p_0+p_++q_-+q_0+2(\tilde r+\tilde r_0)-1\le d+n-2`$. Equality holds iff $`p_-=1`$, $`q_+=r_*=k=0`$, $`r_0=\tilde r_0`$ and $`\Delta=r-\tilde r`$.

(c) $`i(2M+1)-i(2M-1)=2(i(1)+p_-+p_0)`$ and $`\mathrm{top}(2M-1)\lt d+n-2`$.

(d) Suppose $`p_-=1`$, $`q_+=r_*=k=0`$, $`r_0=\tilde r_0`$. Let $`l`$ be a positive multiple of $`P_x`$ and let all $`|\tau|`$ be smaller than the distance of $`\frac{l\theta}{2\pi}`$ to $`\mathbb Z`$ for every irrational angle. Then

```math
\mathrm{top}(2M+l)-\mathrm{top}(2M-l)=2(\mathrm{top}(l)+1-\delta_x),\qquad \delta_x:=p_0+p_++q_-+q_0+\tilde r+2r_0 .
```

*Proof.* (a) $`E(\frac{(2M+1)\theta_l}{2\pi})=I_l+E(\frac{\theta_l}{2\pi}+\tau_l)=I_l+1`$, because $`0\lt \theta_l/2\pi\lt 1`$. All $`\varphi`$ terms are $`1`$: for irrational $`\alpha/2\pi`$ no multiple is an integer, and for rational ones $`(2M+1)\alpha\equiv\alpha`$. So $`i(2M+1)=d+i(1)+p_-+p_0-r+2r-r-p_--p_0=d+i(1)`$.
(b) $`E(\frac{2M\theta_l}{2\pi})=I_l+1`$ if $`\tau_l\gt 0`$ and $`I_l`$ otherwise. The sum $`2\sum(\varphi-1)`$ is $`-2\tilde r_*`$. So $`i(2M)=d+2\Delta-r-p_--p_0-q_0-q_+-2\tilde r_*`$. Adding $`\nu(2M)-1`$ gives the formula. By (0.1),

```math
d+n-2-\mathrm{top}(2M)=(p_--1)+q_++2r_*+2(r_0-\tilde r_0)+k+2(r-\tilde r-\Delta),
```

a sum of nonnegative terms.
(c) Similarly $`E(\frac{(2M-1)\theta_l}{2\pi})=I_l+E(-\frac{\theta_l}{2\pi}+\tau_l)=I_l`$, so $`i(2M-1)=d-i(1)-2p_--2p_0`$. Since $`\nu(2M-1)=\nu(1)=p_-+2p_0+p_+`$, $`\mathrm{top}(2M-1)=d-i(1)-p_-+p_+-1\le d-n-1+(n-1)-1=d-3\lt d+n-2`$.
(d) For irrational $`\theta`$, $`E(\frac{(2M\pm l)\theta}{2\pi})=I+E(\pm\frac{l\theta}{2\pi})`$ and $`E(-a)=1-E(a)`$ for $`a\notin\mathbb Z`$. For rational $`\theta`$, $`\frac{l\theta}{2\pi}\in\mathbb Z`$ and $`E(-a)=-a`$. So, with $`r_*=q_+=0`$,
$`i(2M+l)-i(2M-l)=2l(i(1)+1+p_0-r)+4\sum E(\frac{l\theta}{2\pi})-2(r-\tilde r)=2i(l)+2(r+1+p_0+q_0)-2(r-\tilde r)=2(i(l)+1+p_0+q_0+\tilde r)`$.
The nullities of $`2M+l`$, $`2M-l`$ and $`l`$ agree, and $`\nu(l)-1=2p_0+p_++q_-+2q_0+2\tilde r+2r_0`$. So the difference of the tops is $`2(\mathrm{top}(l)-\nu(l)+1+1+p_0+q_0+\tilde r)=2(\mathrm{top}(l)+1-\delta_x)`$. $`\square`$

**Lemma 6 (recurrence events).** Let $`P`$ be a common multiple of all $`P_{y_j}`$. For every $`\eta\gt 0`$ there is a number $`B_\eta`$ such that each interval of length $`B_\eta`$ in $`[B_\eta,\infty)`$ contains a $`T`$ with the following property. There are positive multiples $`2M_1,\dots,2M_Q`$ of $`P`$ with $`|2M_ja_j-T|\lt \eta`$ for all $`j`$, and for all rotation angles $`\theta`$ of $`y_j`$ the number $`\frac{2M_j\theta}{2\pi}`$ is within $`\eta`$ of $`\mathbb Z`$.

*Proof.* Apply Bohr's theorem to $`T\mapsto(T/(Pa_j),\,T\theta/(2\pi a_j))_{j,\theta}`$ modulo $`1`$. If $`T/(Pa_j)`$ is within $`\eta'`$ of an integer $`n_j`$, put $`2M_j=Pn_j`$. Then $`|2M_ja_j-T|\lt Pa_j\eta'`$, and $`\frac{2M_j\theta}{2\pi}`$ differs from $`\frac{T\theta}{2\pi a_j}`$ by less than $`P\eta'`$. Take $`\eta'`$ small. $`\square`$

Such a $`T`$ is called an $`\eta`$-event. We write $`d_j=d(y_j^{2M_j})`$. Then $`|d_j-2M_jD_j|\le2n\eta`$.

## 3. Local homology

Let $`O`$ be the critical circle of $`x^m`$ at level $`c=ma`$. Let $`\mathcal D`$ be an invariant slice at a point of $`O`$, a ball with a linear action of $`\mathbb Z_m`$. Let $`C_*=H_*(\{\Psi\le c\}\cap\mathcal D,\{\Psi\le c\}\cap\mathcal D\setminus O)`$. Then the local homology of $`O`$ is the homology of a bundle of pairs over a circle with fibre $`C_*`$, and for rational equivariant homology

```math
CH_*(x^m)=C_*(\mathbb Q)^{\mathbb Z_m}.
```

There are finitely many prime orbits, so all critical circles are isolated.

**Deformations.** $`\nabla\Psi`$ is locally Lipschitz, so $`-\nabla\Psi`$ has a unique local flow $`\phi_s`$. It is $`S^1`$-equivariant, and it is defined for all $`s\ge0`$ on the sets $`M_b`$, because these are compact and forward invariant. If $`[b,b']`$ has no critical value, $`|\nabla\Psi|`$ is bounded below on $`\Psi^{-1}[b,b']`$ and the flow deforms $`M_{b'}`$ into $`M_b`$. Now let $`c`$ be the only critical level in $`[b,b']`$.

(D1) *Covering.* Let $`V`$ be a union of disjoint open invariant tubes around the critical circles at level $`c`$, and $`V'\supset\overline V`$ a union of larger such tubes. The flow needs at least a fixed decrease $`\rho\gt 0`$ of $`\Psi`$ to pass from $`V`$ to the complement of $`V'`$. Take $`\varepsilon`$ with $`2\varepsilon\lt \rho`$ and $`b\lt c-\varepsilon\lt c+\varepsilon\lt b'`$. Outside $`V`$, $`|\nabla\Psi|\ge\mu\gt 0`$ on $`\Psi^{-1}[b,b']`$, because all critical points there lie in $`V`$. Put $`s_0=1+2\varepsilon/\mu^2`$. Let $`\mathcal A`$ be the set of points of $`M_{c+\varepsilon}`$ that reach $`\{\Psi\lt c-\varepsilon\}`$ and $`\mathcal B=\{p\in M_{c+\varepsilon}:\phi_{s_0}(p)\in V'\}`$. Both are relatively open and invariant. A point outside $`\mathcal A`$ stays in $`\Psi^{-1}[c-\varepsilon,c+\varepsilon]`$, so it enters $`V`$ before time $`s_0`$ and cannot leave $`V'`$ afterwards. So it is in $`\mathcal B`$, and $`M_{c+\varepsilon}=\mathcal A\cup\mathcal B`$. The flow deforms $`\mathcal A`$ into $`M_{c-\varepsilon}`$ (stop at the level $`c-\varepsilon`$, the hitting time is continuous since this level is regular), and $`\phi_s`$, $`0\le s\le s_0`$, deforms $`\mathcal B`$ into $`V'`$.

(D2) *Local homology.* By the second deformation theorem for an isolated critical level with isolated critical circles, $`\{\Psi\le c\}`$ is a deformation retract of $`M_{c+\varepsilon}`$ and $`M_{c-\varepsilon}`$ is a deformation retract of $`\{\Psi\le c\}`$ minus the critical circles, equivariantly. With excision this gives, for regular $`b\lt b'`$ with one critical level $`c`$ between them, $`H_*(M_{b'},M_b)=\bigoplus`$ of the local homologies at level $`c`$, in the ordinary and in the equivariant version.

**Independence of the cut-off.** The modules $`C_*`$, with the action of $`\mathbb Z_m`$, do not depend on $`\mathcal N`$. Let $`\mathcal N\lt \mathcal N'`$ be two admissible cut-offs, $`X_{\mathcal N'}=X_{\mathcal N}\oplus Y_1`$, and denote the functions by $`\Psi_{\mathcal N}`$ and $`\Psi_{\mathcal N'}`$, extended to cones by homogeneity of degree $`0`$. By definition $`g_t`$ for $`\mathcal N`$ is the minimum over $`y_1\in Y_1`$ of $`g_t(\cdot+y_1)`$ for $`\mathcal N'`$. At a critical circle the Hessian of the second function is positive definite along $`Y_1`$, as $`F_t`$ is uniformly convex along $`Y\supset Y_1`$. Take a slice $`\mathcal D`$ for $`\Psi_{\mathcal N}`$ and use the slice $`\{x+y_1:x\in\mathcal D,\ |y_1-y_1(x_0)|\text{ small}\}`$ for $`\Psi_{\mathcal N'}`$, where $`x_0`$ is the centre of $`\mathcal D`$ and $`y_1(x)`$ is the minimiser. (Radial projection to the unit sphere is an equivariant diffeomorphism onto a slice there, and $`\Psi_{\mathcal N'}`$ is invariant under it.) In the coordinates $`(x,b)`$ with $`b=y_1-y_1(x)`$ the function $`\Psi_{\mathcal N'}`$ equals $`\Psi_{\mathcal N}(x)`$ at $`b=0`$, and $`b=0`$ is critical in the direction $`b`$ with positive definite second derivative. The deformation in the proof of Lemma 7 below, with $`x`$ in the role of $`a`$, gives $`C_*(\mathcal N')=C_*(\mathcal N)\otimes H_*(\text{point})=C_*(\mathcal N)`$, equivariantly under $`\mathbb Z_m`$.

**Lemma 7 (range).** $`C_*`$ vanishes outside $`[i^E(x^m),i^E(x^m)+\nu(x,m)-1]`$, for every coefficient field. So $`CH_*(x^m)`$ lives in the same range, and the ordinary local homology of $`O`$ lives in $`[i^E(x^m),i^E(x^m)+\nu(x,m)]`$.

*Proof.* On $`\mathcal D`$, $`\Psi`$ is $`C^2`$, its Hessian at $`0`$ has index $`\lambda=i^E(x^m)`$ and nullity $`\nu(x,m)-1`$ by Lemma 1. Write points as $`(a,b)`$ with $`a`$ in the kernel and $`b`$ in the orthogonal complement. Solve $`\partial_b\Psi(a,b(a))=0`$ with $`b(a)\in C^1`$, $`b(0)=0`$, $`b'(0)=0`$, and put $`\tilde\Psi(a,b)=\Psi(a,b(a)+b)`$. This is $`C^1`$ and $`\partial_b\tilde\Psi(a,b)=W(a,b)b`$ with $`W`$ continuous and $`W(0,0)=q`$, the nondegenerate part of the Hessian. Consider $`\tilde\Psi_s=(1-s)\tilde\Psi+s(\tilde\Psi(a,0)+\frac12qb\cdot b)`$. Near $`0`$, $`\partial_b\tilde\Psi_s\cdot qb=((1-s)W+sq)b\cdot qb\gt 0`$ for $`b\ne0`$. So a critical point has $`b=0`$ and then $`a`$ is critical for $`\tilde\Psi(\cdot,0)`$, so $`a=0`$ because $`O`$ is isolated. So $`0`$ is uniformly isolated along the family and the local homology is constant. At $`s=1`$ the Künneth formula gives $`C_*=H_{*-\lambda}`$ of an isolated critical point in dimension $`\nu(x,m)-1`$. This is zero outside $`[0,\nu(x,m)-1]`$. The last statement follows from the exact sequence of a bundle over the circle. $`\square`$

**Lemma 8 (iteration).** Let $`k\ge1`$ and $`g=\gcd(k,P_x)`$. Then $`\nu(x,k)=\nu(x,g)`$ and $`CH_{*+i(x,k)}(x^k)\cong CH_{*+i(x,g)}(x^g)`$. So $`\gcd(k,P_x)=\gcd(k',P_x)`$ implies that $`x^k`$ and $`x^{k'}`$ have the same module up to the shift by $`i(x,k')-i(x,k)`$.

*Proof.* $`\nu(x,k)`$ depends only on which roots of unity $`\lambda`$ in the spectrum satisfy $`\lambda^k=1`$. The order of $`\lambda`$ divides $`P_x`$, so $`\lambda^k=1`$ iff $`\lambda^g=1`$. This gives the first claim. Let $`e=k/g`$. As in Lemma 3, $`F_{et}(w(e\,\cdot))=F_t(w)`$. So on the fixed set of $`\mathbb Z_e\subset S^1`$ the function $`\Psi`$ near $`x^k`$ is $`e`$ times the function $`\Psi`$ near $`x^g`$ (with cut-offs $`\mathcal N`$ and $`\mathcal N/e`$, where $`e`$ divides $`\mathcal N`$ and $`\mathcal N/e`$ is admissible for $`x^g`$). By the independence of the cut-off this is the module of $`x^g`$ for any admissible cut-off. Split the slice as $`\mathcal D=\mathcal D'\times\mathcal D''`$, with $`\mathcal D'`$ the fixed space of $`\mathbb Z_e`$ and $`\mathcal D''`$ its orthogonal complement. Both are $`\mathbb Z_k`$-invariant. The Hessian commutes with $`\mathbb Z_e`$, so it is block diagonal. On $`\mathcal D'`$ it has nullity $`\nu(x,g)-1`$, which is the full nullity. So it is a nondegenerate form $`q`$ on $`\mathcal D''`$, of index $`i(x,k)-i(x,g)`$ by Lemma 1. By symmetry $`\partial_{b}\Psi(a,0)=0`$ for $`a\in\mathcal D'`$, $`b\in\mathcal D''`$. The $`\mathbb Z_k`$-invariant deformation of Lemma 7, with $`a\in\mathcal D'`$ and $`b\in\mathcal D''`$, gives $`C_*(x^k)=C_{*}(x^g)\otimes H_*(E_-,E_-\setminus0)`$, where $`E_-\subset\mathcal D''`$ is the negative space of $`q`$. This is $`\mathbb Z_k`$-equivariant, and $`\mathbb Z_k`$ acts on $`C_*(x^g)`$ through its quotient $`\mathbb Z_g`$.

It remains to see that the generator $`\zeta`$ of $`\mathbb Z_k`$ (the shift by $`1/k`$) preserves the orientation of $`E_-`$. If $`k`$ is odd this is clear, since $`\zeta`$ has odd order. Let $`k`$ be even. Since $`P_x`$ is even, $`g`$ is even. If $`\zeta\xi=-\xi`$ then $`\zeta^2\xi=\xi`$. The group $`\mathbb Z_e`$ is generated by $`\zeta^g`$, a power of $`\zeta^2`$. So $`\xi`$ is fixed by $`\mathbb Z_e`$, that is $`\xi\in\mathcal D'`$. So $`\zeta`$ has no eigenvalue $`-1`$ on $`E_-\subset\mathcal D''`$, and its determinant there is positive. Taking invariants gives the claim. $`\square`$

## 4. The sublevels are homology spheres

**Proposition 9.** For every regular $`t\gt a_{\min}`$, $`H_*(M_t)_{\mathbb Q}`$ is the homology of an odd-dimensional sphere $`S^{2k-1}`$ with $`k=k_t\ge1`$.

*Proof.* *Euler characteristic.* By item 5 of Section 1 and finiteness of the isotropy groups of points, a suitable $`\zeta\in S^1`$ acts on $`M_t`$ without fixed points (only finitely many isotropy groups occur for a linear action). It is homotopic to the identity. So $`\chi(M_t)=0`$ by Lefschetz, over every field. Since $`M_t\ne\emptyset`$, the total dimension of $`H_*(M_t)_{\mathbb F}`$ is at least $`2`$.

*Step 1: just after an event the total dimension is $`2`$.* Let $`T`$ be an $`\eta`$-event, $`\eta`$ small, $`T`$ large, and $`T'=T+2\eta`$. For small $`\eta`$ the number $`T'`$ is regular, and the iterates with action below $`T'`$ are exactly the $`y_j^k`$ with $`k\le2M_j`$. We claim that the reduced homology $`\tilde H_q(M_{T'})_{\mathbb F_2}`$ is zero for even $`q`$. Suppose $`\tilde H_q(M_{T'})_{\mathbb F_2}\ne0`$. Fix $`B\gt a_{\min}`$ such that $`T'\pm B`$ are regular (change $`B`$ slightly if needed, within a fixed bounded interval). By Lemma 2 the maps $`\tilde H_q(M_{T'-B})\to\tilde H_q(M_{T'})\to\tilde H_q(M_{T'+B})`$ are zero. So $`H_q(M_{T'},M_{T'-B})\ne0`$ and $`H_{q+1}(M_{T'+B},M_{T'})\ne0`$. By Lemma 7 there are iterates $`y_i^k`$ with $`k\le2M_i`$ and $`y_j^{k'}`$ with $`k'\ge2M_j+1`$, with actions within $`B`$ of $`T'`$, such that

```math
i^E(y_i^k)\le q\le i^E(y_i^k)+\nu(y_i,k),\qquad i^E(y_j^{k'})\le q+1\le i^E(y_j^{k'})+\nu(y_j,k').
```

By Lemma 4 and Lemma 5(b), $`q\le\mathrm{top}(y_i,2M_i)+1-n\le d_i-1`$. By Lemma 4 and Lemma 5(a), $`q+1\ge i(y_j,2M_j+1)-n\ge d_j`$. So $`d_j\le q+1\le d_i`$. On the other hand $`|i(y,m)-mD_y|\le 2n`$ by (0.2) and (0.4), so $`q=kD_i+O(1)=TD_i/a_i+O(1)`$ and $`q+1=TD_j/a_j+O(1)`$, with constants that do not depend on $`T`$ or $`\eta\le1`$. So $`T|D_i/a_i-D_j/a_j|`$ is bounded. For $`T`$ large this forces $`D_i/a_i=D_j/a_j`$, because there are finitely many pairs. Then $`|2M_iD_i-2M_jD_j|\le2\eta D_i/a_i`$, and $`|d_i-d_j|\le4n\eta+2\eta D_i/a_i\lt 2`$ for small $`\eta`$. Both are even, so $`d_i=d_j=q+1`$, and $`q`$ is odd. So the claim holds. Since the reduced Euler characteristic is $`-1`$, the reduced homology has total dimension $`1`$, and $`\dim H_*(M_{T'})_{\mathbb F_2}=2`$.

*Step 2: all levels.* Let $`t_0\gt a_{\min}`$ be regular. Choose $`\epsilon\gt 0`$ such that $`[t_0,t_0+\epsilon]`$ has no critical value. For $`t`$ in this interval $`M_t\simeq M_{t_0}`$. Fix $`\eta`$ as in Step 1. The intervals $`[2^kt_0,2^k(t_0+\epsilon)]`$ have length tending to infinity, so by Lemma 6 one of them contains $`T'=T+2\eta`$ for an event $`T`$ as in Step 1. Put $`t=2^{-k}T'\in[t_0,t_0+\epsilon]`$. The numbers $`2^it`$, $`0\le i\le k`$, are regular, since critical values are stable under multiplication by positive integers and $`2^kt=T'`$ is regular. By Lemma 3, $`\dim H_*(M_{t_0})_{\mathbb F_2}=\dim H_*(M_t)_{\mathbb F_2}\le\dim H_*(M_{T'})_{\mathbb F_2}=2`$.

*Step 3.* By universal coefficients $`\dim H_*(M_{t_0})_{\mathbb Q}\le2`$. Since $`H_0\ne0`$ and $`\chi=0`$, the rational homology is $`\mathbb Q`$ in degree $`0`$ and $`\mathbb Q`$ in one odd degree. $`\square`$

**Theorem B.** (a) For regular $`t\gt a_{\min}`$, $`H^*_{S^1}(M_t)_{\mathbb Q}=\mathbb Q[\omega]/(\omega^{k_t})`$ with $`\deg\omega=2`$, and $`\operatorname{ind}M_t=k_t`$.
(b) $`c_1\lt c_2\lt \cdots`$, and $`c_k\to\infty`$ as levels of $`\psi`$. Every visible iterate lies on one of these levels. Each level $`c_k`$ carries exactly one visible iterate $`x^m`$, and $`CH_*(x^m)=\mathbb Q`$ in degree $`2k-2`$. In particular distinct visible iterates have distinct actions.
(c) If $`x^m`$ is the visible iterate at $`c_k`$, its *degree* $`\deg x^m:=2k-2+n`$ lies in $`[i(x,m),\mathrm{top}(x,m)]`$.

*Proof.* (a) All isotropy groups are finite, so $`H^*_{S^1}(M_t)_{\mathbb Q}=H^*(M_t/S^1)_{\mathbb Q}`$ vanishes in high degrees. By Proposition 9 the Gysin sequence shows that multiplication by $`\omega`$, $`H^{q-2}_{S^1}\to H^q_{S^1}`$, is an isomorphism except for $`q=0`$, where a new class $`1`$ appears, and near $`q=2k_t-1`$, $`2k_t`$. So $`H^q_{S^1}`$ is $`\mathbb Q\omega^{q/2}`$ for even $`q\le2k_t-2`$ and zero for odd $`q\lt 2k_t-1`$. In degree $`2k_t-1`$ there is the exact piece $`0\to H^{2k_t-1}_{S^1}\to H^{2k_t-1}(M_t)=\mathbb Q\to H^{2k_t-2}_{S^1}=\mathbb Q\to H_{S^1}^{2k_t}\to0`$. If the middle map were zero, $`\omega`$ would be injective in all even degrees $`\ge 2k_t-2`$, against the vanishing in high degrees. So it is an isomorphism, and everything above degree $`2k_t-2`$ vanishes.
(b) Let $`b\lt b'`$ be regular with exactly one critical level $`c`$ in between. For $`b\lt a_{\min}`$ put $`k_b=0`$ ($`M_b=\emptyset`$). The restriction $`H^*_{S^1}(M_{b'})\to H^*_{S^1}(M_b)`$ maps $`\omega`$ to $`\omega`$, so it is onto, and $`H^*_{S^1}(M_{b'},M_b)`$ is $`\mathbb Q`$ in the degrees $`2k_b,\dots,2k_{b'}-2`$. So $`\sum\dim CH_*`$ over the circles at level $`c`$ is $`k_{b'}-k_b`$. Moreover $`k_{b'}\le k_b+1`$: by (D1), $`M_{b'}`$ is, up to equivariant homotopy, the union of two open invariant sets $`\mathcal A`$ and $`\mathcal B`$. The first deforms into $`M_b`$, the second into tubes around the critical circles at level $`c`$. On the second $`\omega`$ restricts to $`0`$, because $`H^2(B\mathbb Z_m)_{\mathbb Q}=0`$. On the first $`\omega^{k_b}`$ restricts to $`0`$. So $`\omega^{k_b+1}=0`$ on $`M_{b'}`$. So a level carries either no visible iterate, or exactly one, with one-dimensional module in degree $`2k_b=2k_{b'}-2`$, and then $`k`$ jumps by one. Finally $`k_t\to\infty`$: the unit sphere of the span of the first $`L`$ positive eigenspaces of $`A`$ has dimension $`2nL-1`$, $`A`$ is bounded below by a positive constant on it, so it lies in $`L^t`$ for large $`t`$, and its index is $`nL`$.
(c) By Lemma 7, $`2k-2\in[i^E(x^m),i^E(x^m)+\nu(x,m)-1]`$. Add $`n`$. $`\square`$

So the visible iterates are ordered by action, and the $`k`$-th one has degree $`2k-2+n`$. Call $`k`$ its *rank*.

## 5. Two-sided count at a recurrence event

Fix a visible iterate $`w^l`$ of a prime orbit $`w`$. Let $`T`$ be an $`\eta`$-event with $`\eta`$ small depending on $`w^l`$ and with $`T`$ large, and write $`2M`$ for the multiple belonging to $`w`$. Let $`c`$ be the number of $`j\in\{1,\dots,Q\}`$ for which $`y_j^{2M_j}`$ is visible. Since $`\gcd(2M_j,P_{y_j})=P_{y_j}`$, Lemma 8 shows that $`c`$ does not depend on the event.

**Lemma 10.** $`w^{2M+l}`$ and $`w^{2M-l}`$ are visible, and

```math
\deg w^{2M+l}-\deg w^{2M-l}=2(\deg w^l+c+1-n). \tag{5.1}
```

*Proof.* Since $`P_{y_j}`$ divides $`2M_j`$, $`\gcd(2M_j\pm l',P_{y_j})=\gcd(l',P_{y_j})`$ for every $`l'\ge1`$. So by Lemma 8, $`y_j^{2M_j\pm l'}`$ is visible iff $`y_j^{l'}`$ is visible. The action of $`y_j^{2M_j\pm l'}`$ is $`T\pm l'a_j`$ up to $`\eta`$. Let $`S`$ be the finite set of visible iterates $`y_j^{l'}`$ with $`l'a_j\le la_w+1`$, where $`a_w`$ is the action of $`w`$. By Theorem B(b) the numbers $`l'a_j`$ for members of $`S`$ are pairwise distinct. So for small $`\eta`$ the visible iterates $`y_j^{2M_j+l'}`$ with action in $`(T+\eta,\,2Ma_w+la_w]`$ are exactly those with $`y_j^{l'}\in S`$ and $`l'a_j\le la_w`$. Their number is the rank $`\kappa`$ of $`w^l`$. In the same way the visible iterates with action in $`[2Ma_w-la_w,\,T-\eta)`$ are $`\kappa`$ in number. The visible iterates with action in $`[T-\eta,T+\eta]`$ are the $`c`$ visible $`y_j^{2M_j}`$. Let $`R`$ be the largest rank among them (or, if $`c=0`$, the number of visible iterates with action below $`T`$). Then $`\operatorname{rank}w^{2M+l}=R+\kappa`$ and $`\operatorname{rank}w^{2M-l}=R-c-\kappa+1`$. The difference of degrees is $`2(2\kappa+c-1)`$, and $`2\kappa=\deg w^l+2-n`$. $`\square`$

**Lemma 11.** $`c\ge n`$.

*Proof.* Let $`w^l`$ be the iterate of rank one. It is the absolute minimum of $`\psi`$, so $`l=1`$: otherwise $`w`$ itself would have smaller action $`a_w\lt la_w`$. Its degree is $`n`$, and $`n\leq i(w,1)\le\deg w=n`$, so $`\deg w=i(w,1)`$. By Lemma 8 with $`\gcd(2M\pm1,P_w)=1`$, $`\deg w^{2M\pm1}=i(w,2M\pm1)`$. By Lemma 5(c) the left side of (5.1) is $`2(n+p_-+p_0)`$, with $`p_-,p_0`$ those of $`w`$. So $`c=n-1+p_-+p_0\ge n`$. $`\square`$

## 6. Proof of Theorem A

*Step 1: the carrier of $`c_N`$ is one of the $`x_j^{2m_j}`$, and its normal form.* Let $`a\in A(v)`$ and let $`(N,m_1,\dots,m_q)`$ be a tuple as in (E4). So $`m_j\theta/\pi`$ is within $`\delta`$ of $`\mathbb Z`$ for all multipliers $`e^{i\theta}`$ on the unit circle and integral if $`\theta/\pi`$ is rational, and $`m_j=([N/(M_0D_j)]+\chi_j)M_0`$ with $`|\{N/(M_0D_j)\}-\chi_j|\lt \epsilon`$. Here $`M_0`$ is the fixed integer $`M`$ of [LO]. So $`|m_jD_j-N|\lt M_0D_j\epsilon`$, and $`2m_j`$ is a multiple of $`P_{x_j}`$. So $`2M=2m_j`$ is admissible in Lemma 5(a) to (c) by (T2), and $`|d(x_j^{2m_j})-2N|\le2M_0D_j\epsilon+2n\delta\lt 2`$ by (T1). Both are even, so $`d(x_j^{2m_j})=2N`$.

By (T3) the carrier of $`c_N`$ is an iterate $`x^s`$ of an orbit $`x=x_j`$ that carries infinitely many levels. So $`x`$ is among the infinitely variationally visible orbits. By Theorem B(c), $`i(x,s)\le2N-2+n\le\mathrm{top}(x,s)`$. By Lemma 5(a) and Lemma 4, $`i(x,s)\ge2N+n`$ for $`s\ge2m_j+1`$. By Lemma 5(c) and Lemma 4, $`\mathrm{top}(x,s)\lt 2N-2+n`$ for $`s\le2m_j-1`$. So $`s=2m_j=:2m`$. This is the iterate called $`x_{j(1)}^{2m_{j(1)}}`$. By Lemma 5(b) we have equality there:

```math
\deg x^{2m}=2N-2+n=\mathrm{top}(x,2m),\quad p_-=1,\ q_+=r_*=k=0,\ r_0=\tilde r_0,\ \Delta=r-\tilde r. \tag{6.1}
```

(This normal form is [LO], Theorem 3.6(1).)

*Step 2: persistence of the top degree.* Put $`l=2m`$, a multiple of $`P_x`$. Take an $`\eta`$-event $`T`$ as in Section 5 for $`w^l=x^{2m}`$, with the multiple $`2M`$ for $`x`$. All three numbers $`l`$, $`2M+l`$, $`2M-l`$ have greatest common divisor $`P_x`$ with $`P_x`$. By Lemma 8, $`\deg x^{2M\pm l}-i(x,2M\pm l)=\deg x^l-i(x,l)=\nu(x,l)-1`$, and $`\nu(x,2M\pm l)=\nu(x,l)`$. So $`\deg x^{2M\pm l}=\mathrm{top}(x,2M\pm l)`$.

*Step 3: the count.* By (5.1) and Lemma 5(d),

```math
2(\deg x^l+c+1-n)=2(\mathrm{top}(x,l)+1-\delta_x),\qquad\text{so}\qquad \delta_x=n-c .
```

By Lemma 11, $`\delta_x\le0`$. Since $`\delta_x=p_0+p_++q_-+q_0+\tilde r+2r_0`$ is a sum of nonnegative integers, all these numbers are $`0`$, and $`c=n`$. With (6.1) and (0.1), $`r=n-1`$ and all $`\theta_l/2\pi`$ are irrational. So the normal form of $`\gamma_x(\tau)`$ is $`N_1(1,1)\diamond R(\theta_1)\diamond\cdots\diamond R(\theta_{n-1})`$.

*Step 4: from the normal form to a conjugation.* By (E2), $`\gamma_x(\tau)`$ is conjugate to $`N_1(1,1)\diamond M'`$ with $`M'\in\mathrm{Sp}(2n-2)`$. By (E3) the numbers $`\dim_{\mathbb C}\ker(\gamma_x(\tau)-\lambda)`$, $`\lambda\in\mathbb U`$, are those of the normal form. At $`\lambda=1`$ this is $`1`$, so $`1\notin\sigma(M')`$. For $`\lambda\ne1`$ on $`\mathbb U`$ the kernels of $`M'-\lambda`$ have total dimension $`2(n-1)`$, since each $`R(\theta_l)`$ contributes one dimension at $`e^{i\theta_l}`$ and one at $`e^{-i\theta_l}`$. So $`M'`$ is diagonalisable over $`\mathbb C`$ with all eigenvalues on $`\mathbb U`$. Then the powers of $`M'`$ are bounded, the closure of the group they generate is a compact subgroup of $`\mathrm{Sp}(2n-2)`$, and it is conjugate into the maximal compact subgroup $`U(n-1)`$. A unitary matrix is diagonal in a unitary basis. So $`M'`$ is symplectically conjugate to $`R(\vartheta_1)\diamond\cdots\diamond R(\vartheta_{n-1})`$, with $`e^{i\vartheta_l}\in\sigma(M')`$. These eigenvalues are not roots of unity. So all $`\vartheta_l/2\pi`$ are irrational. This proves Theorem A. $`\square`$

**Proof of the Corollary.** $`c=n`$ orbits $`y_j`$ have a visible iterate $`y_j^{2M_j}`$, so $`Q\ge n`$. Next, by (6.1) and $`r=n-1\ge1`$, all $`\tau_l`$ of $`x^{2m}`$ are positive, so $`2mD_x=2N+2\sum\tau_l\gt 2N`$. If $`\chi_{j(1)}(a)=0`$ then $`m\le N/D_x`$, a contradiction. So $`\chi_{j(1)}(a)=1`$, that is, the coordinate of $`a`$ at $`1/D_{x_{j(1)}}`$ is negative. $`A(v)`$ is not empty, because it is $`V`$ minus finitely many proper subspaces. For $`-a\in A(v)`$ Theorem A gives an irrationally elliptic orbit $`x_{\tilde\jmath(1)}`$, and the coordinate of $`-a`$ at $`1/D_{x_{\tilde\jmath(1)}}`$ is negative. So $`\tilde\jmath(1)\ne j(1)`$. (The step from Assumption A to two orbits is [LO], Theorem 1.5.) $`\square`$

**Remark 6.1 (where finiteness is used).** Finiteness of the set of prime orbits is used for isolated critical circles, for the recurrence events and for the strict growth of $`c_k`$. It cannot be dropped from the picture: arXiv:2612.21436 constructs a $`C^2`$ hypersurface in $`\mathbb R^4`$ with positive definite second fundamental form on which every closed orbit is hyperbolic. By the results quoted there such a hypersurface has infinitely many closed orbits.

**Remark 6.2 (dimension).** The dimension enters only through (0.1) and the degree formula. The proof covers $`n=2`$ as well, where the result is known.

**Remark 6.3 (the numerical reading of the assignment).** Definition 0.4 of [LZ] calls $`x^m`$ visible at $`k`$ when $`f=c_k`$ and $`i\le2k-2+n\le\mathrm{top}`$. It does not mention critical modules. By Theorem B the carrier has these two properties, so it is a legitimate value of the map $`p`$. Suppose another iterate $`z^{2m'}`$ on the same level $`c_N`$ also has these two numerical properties, with $`z`$ in the list and $`m'`$ in the tuple. Then Lemma 5(b) gives (6.1) for $`z`$ too. If $`z^{2m'}`$ is nondegenerate, (6.1) and Step 4 give that $`z`$ is irrationally elliptic. So the conclusion of Theorem A holds for $`z`$ as well. If $`z^{2m'}`$ has a nonzero critical module, it is the carrier. What is left is a degenerate iterate with zero critical module whose action equals the action of the carrier exactly. Such an orbit contributes nothing to the change of the sublevels at $`c_N`$, so the min-max principle does not select it. This case is not covered by our proof. We do not prove that such an extra orbit cannot exist, and we see no contradiction from index arithmetic alone. Its existence would not affect Theorem A, which is about the orbit selected by the min-max level.

**Remark 6.4 (the smooth case).** For smooth $`\Sigma`$ parts of the argument are known. The statement that the filtered homology is one-dimensional at every level is Theorem C of arXiv:2410.13093, for symplectic homology of dynamically convex flows. For smooth nondegenerate strongly convex domains, arXiv:2410.13673, Theorem C.1, identifies the homology of the sublevels of Clarke's dual functional with filtered positive symplectic homology. So for such domains Proposition 9 corresponds to that Theorem C. The bound $`Q\ge n`$ in the Corollary is part (M1) of Theorem A of arXiv:2410.13093 for smooth dynamically convex hypersurfaces. The Corollary gives its $`C^2`$ version in the convex case. Two irrationally elliptic orbits are known for smooth dynamically convex flows by arXiv:2611.17542, Theorem D.

## References

- [LO] L. Liu, Y. Ou, arXiv:2603.12656.
- [LZ] Y. Long, C. Zhu, arXiv:math/0109116.
- E. Cineli, V. Ginzburg, B. Gurel, arXiv:2410.13093 and arXiv:2611.17542.
- arXiv:2410.13673, Positive ($`S^1`$-equivariant) symplectic homology of convex domains, higher capacities, and Clarke's duality.
- arXiv:2612.21436, A strictly convex $`C^2`$ energy hypersurface in $`\mathbb R^4`$ without elliptic Reeb orbits.
