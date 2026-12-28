# The teardrop-heart is a strong H^2 limit of local minimizers of type 4_1

## 0. Statement

Notation of the problem: $`B(\gamma)=\int_0^1|\gamma''|^2`$, $`\mathcal C_r(4_1)`$ is the set of unit-speed $`H^2`$ embeddings of $`\mathbb R/\mathbb Z`$ in $`\mathbb R^3`$ of type $`4_1`$ with thickness at least $`r`$, and $`\gamma^*`$ is the normalized teardrop-heart. A knot and its mirror image have the same type here, because $`4_1`$ is amphichiral.

**Theorem.** There are $`r_0\gt 0`$ and $`C\lt \infty`$ such that for every $`r\in(0,r_0)`$ there is $`\gamma_r\in\mathcal C_r(4_1)`$ with these properties.

1. $`\gamma_r`$ is a local minimizer of $`B`$ in $`\mathcal C_r(4_1)`$ in the relative strong $`H^2`$ topology. All nearby admissible curves in space are allowed. No symmetry and no contact is imposed.
2. After a rigid motion $`\|\gamma_r-\gamma^*\|_{H^2}\le C r^{1/2}`$.
3. $`B(\gamma_r)=B(\gamma^*)+L^2J^*r+o(r)`$, where $`L`$ is the length in the scale of the problem, $`J^*=2\sqrt{f^2+4kfA}`$, and $`f,k,A`$ are defined below. Numerically $`J^*\in[5.108,5.112]`$ and $`L^2J^*\in[1393,1395]`$.

In particular Conjecture 6.1 of Miura (arXiv 2610.32320) is true.

What rests on the computer: the enclosures of a few constants, two coercivity bounds for explicit one-dimensional quadratic forms (Propositions 7.1 and 7.2) and the bounds of $`A`$. They are proved by interval arithmetic in `verify.py` and the method is justified in Section 7. Everything else is proved here. From the literature we use only Miura's Proposition 3.2 (the three double points of the target) and the table of knots with at most four crossings.

**Scaling.** We work with curves of length $`L`$ on $`S=\mathbb R/L\mathbb Z`$, thickness at least $`\rho=Lr`$ and $`E(\gamma)=\int_S|\gamma''|^2ds`$. If $`\hat\gamma(x)=\gamma(Lx)/L`$ then $`B(\hat\gamma)=L\,E(\gamma)`$ and the thickness is divided by $`L`$. We write $`\epsilon=\rho^{1/2}`$. The letter $`C`$ is a constant that may change from line to line and depends only on the target curve, unless a dependence is stated.

## 1. The target curve

Let $`\Gamma:S\to\mathbb R^2\times\{0\}`$ be the arclength traversal, $`s\in[0,s_1]`$ on the teardrop $`T`$ and $`s\in[s_1,L]`$ on the heart $`H`$. Let $`t_0=\Gamma'=(t_{0x},t_{0y},0)`$, $`n_0=e_z\times t_0=(-t_{0y},t_{0x},0)`$, and let $`\kappa`$ be the signed curvature, $`t_0'=\kappa n_0`$. With $`C_H=\sqrt{(2-h)/(2m-1)}`$ the formulas of the problem give

- on $`T`$: $`ds=du/d_m`$, $`t_0=(1-2m\sin^2u,\ 2\sqrt m\sin u\,d_m)`$, $`\kappa=2\sqrt m\cos u`$,
- on $`H`$: $`ds=C_H\,dt/d_h`$, $`t_0=(\cos2t,-\sin2t)`$, $`\kappa=-2d_h/C_H`$.

Put $`\mu=2(2m-1)`$ and $`k=\sqrt\mu`$.

**(1.1)** At both joins $`\kappa=-k`$. On $`T`$, $`\cos b=-\sqrt{1-1/(2m)}`$, so $`2\sqrt m\cos b=-\sqrt{4m-2}=-k`$. On $`H`$, $`2\sqrt{1-h/2}/C_H=\sqrt{2(2-h)}\sqrt{2m-1}/\sqrt{2-h}=k`$. So $`\kappa`$ is continuous on $`S`$, it is Lipschitz, and $`t_0\in W^{2,\infty}(S)`$. The tangents at the joins are $`t_0(s_1)=e_y`$ and $`t_0(0)=-e_y`$, so $`n_0(s_1)=-e_x`$ and $`n_0(0)=e_x`$.

**(1.2)** On each arc $`F=2t_0''+(3\kappa^2-\mu)t_0=(\kappa^2-\mu)t_0+2\kappa'n_0`$ is constant, with $`F_T=(2,0,0)`$ and $`F_H=(2h/C_H^2,0,0)`$. Check on $`T`$: $`\kappa^2-\mu=4m\cos^2u-4m+2=2t_{0x}`$ and $`2\kappa'=-4\sqrt m\sin u\,d_m=-2t_{0y}`$, which are the components of $`(2,0)`$ along $`t_0`$ and $`n_0`$. Check on $`H`$: $`\kappa^2-\mu=(4-4h\sin^2t-4+2h)/C_H^2=(2h/C_H^2)\cos2t`$ and $`2\kappa'=-(4/C_H)\,(d_h)'`$ with $`(d_h)'=\frac{-h\sin2t}{2d_h}\cdot\frac{d_h}{C_H}`$, so $`2\kappa'=(2h/C_H^2)\sin2t=-(2h/C_H^2)t_{0y}`$. The existence of the constant force and these values are in Miura, Section 3, and in the analysis by Zhang and Cui that accompanies the problem.

**(1.3)** $`f:=2-2h/C_H^2=2-\frac{2h(2m-1)}{2-h}\gt 0`$, because $`0\lt h\lt 1`$ gives $`h/(2-h)\lt 1`$ and $`0\lt 2m-1\lt 1`$.

**(1.4)** Symmetry. The reflection $`x\mapsto-x`$ combined with reversal maps $`\Gamma`$ to itself. With the parameter measured from the midpoint of $`T`$ this is $`s\mapsto-s`$, and $`t_{0x},\kappa`$ are even while $`t_{0y}`$ is odd. The midpoint of $`H`$ is the other fixed point.

**(1.5)** Double points (Miura, Proposition 3.2). $`\Gamma`$ has exactly three double points. At $`P_0=0`$ the two strands pass the parameters $`s_1`$ (strand 1, upward) and $`0`$ (strand 2, downward). At $`P_R=(x_R,y_R)`$ with $`x_R\gt 0`$ the arcs $`T`$ and $`H`$ cross transversally, at parameters $`s_R\in T`$ and $`s_R'\in H`$. $`P_L`$ is the mirror image of $`P_R`$, with parameters $`s_L\in T`$ and $`s_L'\in H`$. Following $`S`$ from $`0`$ the order is $`0\lt s_L\lt s_R\lt s_1\lt s_R'\lt s_L'\lt L`$.

**(1.6)** By Taylor expansion with Lipschitz $`\kappa`$: $`t_0(s_1+\sigma)=(k\sigma+O(\sigma^2),1+O(\sigma^2))`$ and $`-t_0(-\sigma)=(-k\sigma+O(\sigma^2),1+O(\sigma^2))`$. So near $`P_0`$ strand 1 is $`x=+ky^2/2+O(|y|^3)`$ and strand 2 is $`x=-ky^2/2+O(|y|^3)`$.

**(1.7)** No nontrivial pair $`(R,a)\in SO(3)\times S`$ satisfies $`Rt_0(\cdot+a)=t_0`$. Such an $`R`$ preserves the plane, so $`Re_z=\pm e_z`$ and $`\kappa(s+a)=\pm\kappa(s)`$. The minus sign is impossible, since $`\max\kappa=2\sqrt m\gt 1.7`$ and $`\max(-\kappa)=\max(k,2/C_H)\lt 1.3`$. With the plus sign, the shift maps the set $`\{\kappa\gt 0\}`$, a single open arc in $`T`$, to itself, so $`a=0`$. Then $`R`$ fixes the vectors $`t_0(s)`$, which span the plane, and $`R=I`$.

## 2. Thickness

**Lemma 2.1.** Let $`\gamma`$ be a $`C^1`$ unit-speed embedding of $`S`$ with thickness at least $`\rho`$. If $`s\ne s'`$ and $`\gamma(s)-\gamma(s')`$ is orthogonal to $`\gamma'(s')`$, then $`|\gamma(s)-\gamma(s')|\ge2\rho`$.

*Proof.* Let $`p=\gamma(s)`$, $`q=\gamma(s')`$, $`q_n=\gamma(s'+h_n)`$ with $`h_n\to0`$. The circumradius of $`p,q,q_n`$ is $`|p-q_n|/(2\sin\alpha_n)`$, where $`\alpha_n`$ is the angle at $`q`$ between $`p-q`$ and $`q_n-q`$. The direction of $`q_n-q`$ tends to that of $`\pm\gamma'(s')`$, so $`\sin\alpha_n\to1`$ and the circumradius tends to $`|p-q|/2`$. Each circumradius is at least $`\rho`$. ∎

Consequence. If the minimum of $`|\gamma(s)-\gamma(s')|`$ over $`I\times J`$, with $`I,J`$ disjoint compact intervals, is attained at a point with $`s'`$ in the interior of $`J`$, then this minimum is at least $`2\rho`$.

**Lemma 2.2 (closedness).** Let $`\gamma_n`$ be unit-speed embeddings of $`S`$ with thickness at least $`\rho\gt 0`$ and $`\gamma_n\rightharpoonup\gamma`$ weakly in $`H^2`$. Then $`\gamma`$ is an embedding with thickness at least $`\rho`$.

*Proof.* $`\|\gamma_n''\|_{L^2}\le M`$, so $`|\gamma_n'(s)-\gamma_n'(s')|\le M|s-s'|^{1/2}`$, and $`\gamma_n\to\gamma`$ in $`C^1`$. Let $`\ell=\min(1/M^2,L/4)`$. If $`|s-s'|\le\ell`$ then $`\gamma_n'(\cdot)\cdot\gamma_n'(s)\ge1/2`$ between $`s`$ and $`s'`$, hence $`|\gamma_n(s)-\gamma_n(s')|\ge|s-s'|/2`$. On the compact set $`|s-s'|\ge\ell`$ the distance has a positive minimum. It is either attained with $`|s-s'|=\ell`$ and is at least $`\ell/2`$, or at a critical pair and is at least $`2\rho`$ by Lemma 2.1. So $`|\gamma_n(s)-\gamma_n(s')|\ge\min(|s-s'|/2,\ell/2,2\rho)`$, and the limit has the same bound. Hence $`\gamma`$ is injective. For three distinct image points of $`\gamma`$ the reciprocal circumradius (zero if collinear) is a continuous function of the points, so it is the limit of the values for $`\gamma_n`$ and is at most $`1/\rho`$. ∎

**Lemma 2.3 (sufficient condition).** Let $`\gamma:S\to\mathbb R^3`$ be closed, unit-speed, with $`|\gamma'(s)-\gamma'(s')|\le K|s-s'|`$. Let $`\ell=\min(1/(2K),L/4)`$ and $`\rho\le1/(3K)`$. If $`|\gamma(s)-\gamma(s')|\ge2\rho`$ whenever $`|s-s'|\ge\ell`$, then $`\gamma`$ is an embedding with thickness at least $`\rho`$.

*Proof.* If $`|s-s'|=\sigma\le\ell`$ then $`|\gamma(s)-\gamma(s')|\ge\sigma(1-K\sigma/2)\ge\frac34\sigma`$, so $`\gamma`$ is injective. Take three points with parameters $`a,b,c`$. If one pair has parameter distance at least $`\ell`$, then twice the circumradius is at least a side of length at least $`2\rho`$. Otherwise all pairs are closer than $`\ell\lt L/3`$. Of the three gaps between them on the circle the largest is at least $`L/3`$, so the other two have sum less than $`\ell`$, and we may assume $`a\lt b\lt c`$, $`\ell_1=b-a`$, $`\ell_2=c-b`$, $`\ell_1+\ell_2\lt \ell`$. Write $`\gamma(b)-\gamma(a)=\ell_1\gamma'(b)+e_1`$ and $`\gamma(c)-\gamma(b)=\ell_2\gamma'(b)+e_2`$ with $`|e_i|\le K\ell_i^2/2`$. The cross product $`X`$ of these two vectors satisfies

```math
|X|\le\tfrac K2\ell_1\ell_2(\ell_1+\ell_2)+\tfrac{K^2}4\ell_1^2\ell_2^2\le K\ell_1\ell_2(\ell_1+\ell_2)\big(\tfrac12+\tfrac1{32}\big),
```

because $`\ell_1\ell_2\le(\ell_1+\ell_2)^2/4`$ and $`K(\ell_1+\ell_2)\le1/2`$. The circumradius is the product of the sides divided by $`2|X|`$, so it is at least $`\frac{(3/4)^3}{2K\cdot17/32}=\frac{27}{68K}\gt \frac1{3K}\ge\rho`$. ∎

## 3. Normal position and the energy identity

The group $`G=SO(3)\times S`$ acts on $`L^2(S,\mathbb R^3)`$ by isometries $`g\cdot u=Ru(\cdot+a)`$. For a unit field $`t\in H^1`$ let $`\mathrm d(t)=\min_{g\in G}\|t-g\cdot t_0\|_{L^2}`$.

**Lemma 3.1.** There is $`\delta_1\gt 0`$ such that for $`\mathrm d(t)\le\delta_1`$ the minimizer $`g_t`$ is unique and depends continuously on $`t\in L^2`$.

*Proof.* The map $`g=(R,a)\mapsto g\cdot t_0=Rt_0(\cdot+a)`$ is $`C^2`$ into $`L^2`$. It is linear in the matrix $`R`$, and $`a\mapsto t_0(\cdot+a)`$ has the derivatives $`t_0'(\cdot+a)`$ and $`t_0''(\cdot+a)`$ in $`L^2`$, which are continuous in $`a`$ because $`t_0\in H^2`$ and translations are continuous in $`L^2`$. It is injective by (1.7). Its derivative at the identity is $`(w,\alpha)\mapsto w\times t_0+\alpha t_0'`$. If this vanishes, the in-plane part gives $`w_z+\alpha\kappa=0`$, so $`\alpha=w_z=0`$ because $`\kappa`$ is not constant. The vertical part gives $`w_xt_{0y}-w_yt_{0x}=0`$, so $`w_x=w_y=0`$. Hence the derivative is injective. Let $`\Phi_t(g)=\|t-g\cdot t_0\|^2`$. Suppose uniqueness fails for every $`\delta_1`$. Then there are $`t_n`$ with $`\mathrm d(t_n)\to0`$ and two minimizers, and after acting with $`G`$ one of them is the identity and the other is $`h_n\neq I`$. So $`t_n\to t_0`$ and $`h_n\cdot t_0\to t_0`$, and compactness with injectivity gives $`h_n\to I`$. Only $`t_0`$ is moved by $`g`$: $`\Phi_t(g)=\|t\|^2+\|t_0\|^2-2\langle t,g\cdot t_0\rangle`$, because $`G`$ acts by isometries. So no smoothness of $`t`$ is needed, and all derivatives of $`\Phi_{t_n}-\Phi_{t_0}+\|t_0\|^2-\|t_n\|^2=-2\langle t_n-t_0,g\cdot t_0\rangle`$ up to order two are at most $`C\|t_n-t_0\|_{L^2}`$. Hence in a chart at $`I`$ the functions $`\Phi_{t_n}`$ converge in $`C^2`$ to $`\Phi_{t_0}`$, whose Hessian at $`I`$ is twice the Gram form of the injective derivative, so it is positive definite. For large $`n`$, $`\Phi_{t_n}`$ is strictly convex on a fixed ball in the chart and cannot have two minimizers there. This is a contradiction. Continuity: if $`t_n\to t`$ in $`L^2`$ with $`\mathrm d(t_n),\mathrm d(t)\le\delta_1`$, every limit point of $`g_{t_n}`$ in the compact group $`G`$ minimizes $`\Phi_t`$, so it equals $`g_t`$. ∎

We say that $`\gamma`$ with tangent $`t`$ is in **normal position** if $`g_t=I`$ and $`\gamma(s_1)+\gamma(0)=0`$. Every closed curve with $`\mathrm d(\gamma')\le\delta_1`$ is brought to normal position by a unique rigid motion and a unique shift of the parameter. $`E`$, the thickness and the knot type do not change.

For $`\gamma`$ in normal position put $`\eta=t-t_0`$ and $`\theta=\|\eta\|_\infty`$, and decompose

```math
\eta=\varphi n_0+\omega e_z+\tau t_0,\qquad \tau=t_0\cdot\eta=-\tfrac12|\eta|^2 .
```

The last equality follows from $`|t|=|t_0|=1`$. Stationarity of $`\Phi_t`$ at $`I`$ in the directions $`e_z\times t_0=n_0`$, $`t_0'=\kappa n_0`$, $`e_x\times t_0=t_{0y}e_z`$, $`e_y\times t_0=-t_{0x}e_z`$ gives the four exact equations

```math
\int_S\varphi=0,\quad\int_S\kappa\varphi=0,\quad\int_S\omega t_{0y}=0,\quad\int_S\omega t_{0x}=0.\tag{3.1}
```

If $`E(\gamma)\le E(\Gamma)+1`$ then $`\|\eta'\|_{L^2}\le C`$, and the interpolation $`\|\eta\|_\infty^2\le C\|\eta\|_{L^2}(\|\eta\|_{L^2}+\|\eta'\|_{L^2})`$ gives

```math
\theta\le C\,\mathrm d(\gamma')^{1/2}.\tag{3.2}
```

Always $`\theta\le C\|\eta\|_{H^1}`$. For $`\theta\le1`$ the norms $`\|\eta\|^2_{H^1}`$ and $`\|\varphi\|^2_{H^1}+\|\omega\|^2_{H^1}`$ are comparable, since $`|\tau|\le\theta|\eta|/2`$ and $`|\tau'|=|\eta\cdot\eta'|\le\theta|\eta'|`$ (after taking $`\theta`$ small).

**Lemma 3.2 (energy identity).** Let $`p_1=\gamma(s_1)`$, $`p_2=\gamma(0)`$, $`E_0=E(\Gamma)`$. For every closed unit-speed $`\gamma\in H^2(S)`$

```math
E(\gamma)-E_0=\int_S|\eta'|^2-\tfrac12\int_S(3\kappa^2-\mu)|\eta|^2-f\,(p_1-p_2)_x .
```

*Proof.* $`|t'|^2-|t_0'|^2=|\eta'|^2+2t_0'\cdot\eta'`$. Since $`t_0'`$ is continuous on $`S`$ and piecewise smooth, $`2\int t_0'\cdot\eta'=-2\int t_0''\cdot\eta=-F_T\cdot\int_T\eta-F_H\cdot\int_H\eta+\int(3\kappa^2-\mu)t_0\cdot\eta`$ by (1.2), and $`t_0\cdot\eta=-|\eta|^2/2`$. Also $`\int_T\eta=\int_Tt-\int_Tt_0=p_1-p_2`$ and $`\int_H\eta=-(p_1-p_2)`$. The sum of the force terms is $`-(F_T-F_H)\cdot(p_1-p_2)`$. ∎

Inserting the decomposition, $`|\eta'|^2=(\varphi'+\kappa\tau)^2+(\tau'-\kappa\varphi)^2+\omega'^2`$. With

```math
Q_0(\varphi)=\int_S\varphi'^2-\tfrac12(\kappa^2-\mu)\varphi^2,\qquad Q_v(\omega)=\int_S\omega'^2-\tfrac12(3\kappa^2-\mu)\omega^2
```

we get

```math
E-E_0=Q_0(\varphi)+Q_v(\omega)-f(p_1-p_2)_x+\mathcal R,\qquad|\mathcal R|\le C\theta\|\eta\|_{H^1}^2 .\tag{3.3}
```

Indeed $`\mathcal R=\int2\kappa(\varphi'\tau-\varphi\tau')+\tau'^2+\kappa^2\tau^2-\frac12(3\kappa^2-\mu)\tau^2`$, and $`|\tau|\le\theta|\eta|/2`$, $`|\tau'|\le\theta|\eta'|`$, $`\theta\le 2`$.

## 4. The three contact regions and the class of curves

Let $`\gamma`$ be in normal position with $`\theta`$ small. Then $`|\gamma-\Gamma|\le C\theta`$ on $`S`$.

**Region $`P_0`$.** Fix a small $`y_0\gt 0`$. For $`\theta`$ small (depending on $`y_0`$) the two strands near $`s_1`$ and near $`0`$ are graphs over $`|y|\le y_0`$, $`(x_i(y),y,z_i(y))`$, $`i=1,2`$. Put

```math
D(y)=(x_1-x_2)(y)+i\,(z_1-z_2)(y).
```

**Lemma 4.1.** Let $`\Delta=(p_1-p_2)_y`$, $`a_1=\eta_x(s_1)=-\varphi(s_1)`$, $`a_2=-\eta_x(0)=-\varphi(0)`$, $`\mathrm d_T=\int_T\varphi t_{0x}`$ and

```math
X(\varphi)=\tfrac12(a_1+a_2)\mathrm d_T-\tfrac k4\mathrm d_T^2+\tfrac1{4k}(a_1-a_2)^2,\quad q=-(p_1-p_2)_x+X(\varphi),\quad Y_0=-\tfrac{a_1-a_2}{2k}.
```

Then for $`|y|\le y_0`$

```math
\mathrm{Re}\,D(y)=k(y-Y_0)^2-q+\mathrm{Err},\qquad \mathrm{Im}\,D(y)=c_\gamma y+e_\gamma+\mathrm{Err}',
```

with $`c_\gamma=\omega(s_1)+\omega(0)`$, $`e_\gamma=(p_1-p_2)_z+\frac\Delta2(\omega(0)-\omega(s_1))`$ and

```math
|\mathrm{Err}|+|\mathrm{Err}'|\le C\big[(|y|+\theta)^3+\|\eta'\|_{L^2}(|y|+\theta)^{3/2}\big].
```

*Proof.* In normal position $`p_{1y}=\Delta/2`$, $`p_{2y}=-\Delta/2`$, and $`|\Delta|\le C\theta`$. On strand 1 write $`\gamma(s_1+\sigma)`$. By (1.6), $`t_0=e_y+O(|\sigma|)`$, so $`\eta\cdot e_y=\eta\cdot t_0+O(|\sigma|\theta)=O(\theta^2+|\sigma|\theta)`$. Hence the height is $`y=\Delta/2+\sigma+O(|\sigma|^3+\theta^2|\sigma|+\theta\sigma^2)`$. Also $`|\eta(s_1+\sigma)-\eta(s_1)|\le\|\eta'\|_{L^2}|\sigma|^{1/2}`$, so

```math
x_1=p_{1x}+\tfrac k2\sigma^2+a_1\sigma+O(|\sigma|^3+\|\eta'\||\sigma|^{3/2}),\qquad z_1=p_{1z}+\omega(s_1)\sigma+O(\|\eta'\||\sigma|^{3/2}).
```

Replacing $`\sigma`$ by $`y-\Delta/2`$ changes $`x_1`$ and $`z_1`$ by at most $`C(|\sigma|+\theta)\cdot(|\sigma|^3+\theta^2|\sigma|+\theta\sigma^2)`$, which is below $`C(|y|+\theta)^3`$. On strand 2 write $`\gamma(-\sigma)`$, whose derivative in $`\sigma`$ is $`-t`$. In the same way $`y=-\Delta/2+\sigma+\dots`$, $`x_2=p_{2x}-\frac k2\sigma^2+a_2\sigma+\dots`$ and $`z_2=p_{2z}-\omega(0)\sigma+\dots`$. Subtracting,

```math
\mathrm{Re}D=(p_1-p_2)_x+\tfrac k2\big[(y-\tfrac\Delta2)^2+(y+\tfrac\Delta2)^2\big]+a_1(y-\tfrac\Delta2)-a_2(y+\tfrac\Delta2)+\dots
```

```math
=(p_1-p_2)_x+ky^2+\tfrac k4\Delta^2+(a_1-a_2)y-\tfrac12(a_1+a_2)\Delta+\dots .
```

Completing the square gives $`k(y-Y_0)^2-q`$ with $`\Delta`$ in place of $`\mathrm d_T`$ in $`X`$. Now $`\Delta=\int_T\eta_y=\int_T(\varphi t_{0x}+\tau t_{0y})`$, so $`|\Delta-\mathrm d_T|\le C\theta^2`$ and the replacement costs $`C\theta^3`$. The formula for $`\mathrm{Im}D`$ is the difference of $`z_1`$ and $`z_2`$. The values $`a_1=-\varphi(s_1)`$ and $`a_2=-\varphi(0)`$ follow from $`n_0(s_1)=-e_x`$, $`n_0(0)=e_x`$ and $`t_{0x}=0`$ at the joins. ∎

If $`\gamma`$ is thick (thickness at least $`\rho`$), $`\theta`$ is small and $`\rho`$ is small depending on $`y_0`$, then $`|D(y)|\ge2\rho`$ for $`|y|\le y_0`$. To see this take the slightly larger range $`|y|\le\frac54y_0`$ for both strands. A pair of points of the two strands of which one has $`|y|=\frac54y_0`$ and the other $`|y|\le\frac54y_0`$ has distance at least $`c(y_0)\gt 0`$ by $`C^0`$ closeness to $`\Gamma`$. The minimum over the larger range is positive because $`\gamma`$ is an embedding. If it were smaller than $`\min(2\rho,c(y_0))`$, it would be attained at an interior critical pair, and Lemma 2.1 excludes this. In particular $`D`$ has no zero. At the ends, (1.6) gives for $`\Gamma`$ the value $`ky_0^2+O(y_0^3)\ge\frac k2y_0^2`$ of $`x_1-x_2`$. By $`C^1`$ closeness $`\mathrm{Re}D(\pm y_0)\ge\frac k2y_0^2-C\theta\gt 0`$ for $`\theta`$ small depending on $`y_0`$. The **winding number**

```math
w=\frac1{2\pi}\big[\arg D(y_0)-\arg D(-y_0)\big]-\frac1{2\pi}\big[\mathrm{Arg}D(y_0)-\mathrm{Arg}D(-y_0)\big]\in\mathbb Z
```

(first bracket: continuous argument along the path, second: principal values) is well defined. It is an integer, because both brackets are changes of argument between the same two points of $`\mathbb C\setminus\{0\}`$. It is locally constant among thick curves: $`D`$ depends continuously on $`\gamma\in C^1`$ in the supremum norm on $`[-y_0,y_0]`$. If a second path $`\tilde D`$ of this kind has $`|\tilde D-D|\lt 2\rho\le|D|`$ everywhere, then the segment from $`D(y)`$ to $`\tilde D(y)`$ avoids $`0`$ for each $`y`$, and at $`\pm y_0`$ it stays in the right half plane, where $`\mathrm{Arg}`$ is continuous. So $`w`$ is continuous along the linear homotopy, and an integer that varies continuously is constant.

**Regions $`P_R`$ and $`P_L`$.** Choose small compact intervals $`V_T\ni s_R`$ and $`V_H\ni s_R'`$. The map $`(s,s')\mapsto\Gamma(s')-\Gamma(s)`$ on $`V_T\times V_H`$ has derivative with columns $`-t_0(s),t_0(s')`$, which is almost constant and invertible. For $`\theta`$ small the horizontal part of $`(s,s')\mapsto\gamma(s')-\gamma(s)`$ is $`C^1`$-close to it, so it has exactly one zero $`(\bar s,\bar s')`$, this zero depends continuously on $`\gamma\in C^1`$, and $`|\bar s-s_R|+|\bar s'-s_R'|\le C\theta`$. Put

```math
g_R=\gamma_z(\bar s')-\gamma_z(\bar s)=\int_{\bar s}^{\bar s'}\omega\,ds,
```

the height of the heart above the teardrop. In the same way $`g_L`$ is the height of the teardrop above the heart at $`P_L`$. With $`\ell_R(\omega)=\int_{s_R}^{s_R'}\omega`$ and $`\ell_L(\omega)=\int_{s_L'}^{L+s_L}\omega`$ (the path from the heart through the parameter $`L\equiv0`$ to the teardrop),

```math
|g_R-\ell_R(\omega)|+|g_L-\ell_L(\omega)|\le C\theta^2.\tag{4.1}
```

If $`\gamma`$ is thick and $`\rho`$ is small then $`|g_R|,|g_L|\ge2\rho`$. The distance of the two arcs over $`V_T\times V_H`$ is bounded below by a constant on the boundary of $`V_T\times V_H`$, so the argument with Lemma 2.1 applies again. If $`m_R`$ is the minimal distance of the two arcs over $`V_T\times V_H`$, then

```math
m_R\le|g_R|\le(1+C\theta)m_R .\tag{4.2}
```

For the second inequality, if $`m_R`$ is attained at $`(s,s')`$ then the horizontal distance there is at most $`m_R`$, so $`|s-\bar s|+|s'-\bar s'|\le Cm_R`$, and the height difference changes by at most $`C\theta m_R`$ between the two pairs.

**The class.** For $`\delta,\zeta\gt 0`$ let $`U_\rho=U_\rho(\delta,\zeta)`$ be the set of unit-speed $`\gamma\in H^2(S,\mathbb R^3)`$ with thickness at least $`\rho`$, $`E(\gamma)\le E_0+1`$, $`\mathrm d(\gamma')\le\delta`$, and in normal position

```math
w=1,\qquad0\lt g_R\le\zeta\rho^{1/2},\qquad0\lt g_L\le\zeta\rho^{1/2}.
```

We always take $`y_0`$ small first, then $`\delta`$ small depending on $`y_0`$, so that (3.2) makes $`\theta`$ as small as needed, then $`\zeta`$, then $`\rho`$.

**Lemma 4.2 (knot type).** Every $`\gamma\in U_\rho`$ is a figure-eight knot.

*Proof.* In the box $`|y|\le y_0`$ near $`P_0`$ the curve consists of two graphs over $`y`$, with difference $`D:[-y_0,y_0]\to\mathbb C\setminus\{0\}`$. Keep the midpoint path $`\frac12(\gamma_1+\gamma_2)(y)`$ and deform $`D`$ in $`\mathbb C\setminus\{0\}`$, fixed near the endpoints, to a path that crosses the imaginary axis exactly twice, transversally, first at a point of the positive half-axis and then at one of the negative half-axis, and that has negative real part in between. Explicitly, write $`D=e^{U}`$ with $`U\in C^1([-y_0,y_0],\mathbb C)`$. Near $`-y_0`$ the imaginary part of $`U`$ lies in $`(-\frac\pi2,\frac\pi2)`$ after adding a constant multiple of $`2\pi`$, and near $`y_0`$ it lies in $`(\frac{3\pi}2,\frac{5\pi}2)`$ because $`w=1`$. Choose $`U_1\in C^1`$ equal to $`U`$ near both ends, with $`\mathrm{Re}U_1\le\max\mathrm{Re}U`$ and with $`\mathrm{Im}U_1`$ passing each of the values $`\frac\pi2`$ and $`\frac{3\pi}2`$ exactly once and with positive derivative. Put $`U_\tau=(1-\tau)U+\tau U_1`$ and $`D_\tau=e^{U_\tau}`$ for $`\tau\in[0,1]`$. Then $`D_\tau\neq0`$ and $`|D_\tau|\le\max|D|`$. The curves $`\gamma_\tau`$ that have the strands $`\text{midpoint}\pm\frac12D_\tau`$ in the box and agree with $`\gamma`$ elsewhere form a continuous path in $`C^1`$. Each $`\gamma_\tau`$ is regular, because the strands are graphs over $`y`$. Each is embedded: points of the two strands at different heights are different, at equal height they differ by $`D_\tau\neq0`$, and since $`\max|D|\le2ky_0^2+C\theta`$ the strands stay in a thin neighborhood of $`P_0`$ that the rest of the curve does not meet for $`y_0`$ and $`\theta`$ small. By the isotopy extension theorem a continuous path of $`C^1`$ embeddings of a circle does not change the knot type.

Project to the plane $`z=0`$. By $`C^1`$ closeness and (1.5) the projection has one transverse crossing near $`P_R`$, one near $`P_L`$, and otherwise only crossings in the box, namely two: $`V`$ at the first crossing of the imaginary axis (lower $`y`$) and $`U`$ at the second (higher $`y`$). At $`V`$, $`z_1\gt z_2`$, so strand 1 is over. At $`U`$ strand 2 is over. At $`P_R`$ the heart is over since $`g_R\gt 0`$, at $`P_L`$ the teardrop is over since $`g_L\gt 0`$. Follow the curve from parameter $`0`$. Strand 2 goes down, so the sequence of passages is

```math
V\text{ under},\ P_L\text{ over},\ P_R\text{ under},\ V\text{ over},\ U\text{ under},\ P_R\text{ over},\ P_L\text{ under},\ U\text{ over}.
```

Let $`\alpha_1`$ be the arc from the underpass at $`V`$ to the one at $`P_R`$, $`\alpha_2`$ from there to $`U`$, $`\alpha_3`$ from there to $`P_L`$, $`\alpha_4`$ from there to $`V`$. The overpassing arcs at $`V,P_L,P_R,U`$ are $`\alpha_2,\alpha_1,\alpha_3,\alpha_4`$. The coloring equations (twice the over arc equals the sum of the two under arcs) are

```math
2\alpha_2=\alpha_4+\alpha_1,\quad2\alpha_1=\alpha_3+\alpha_4,\quad2\alpha_3=\alpha_1+\alpha_2,\quad2\alpha_4=\alpha_2+\alpha_3.
```

Deleting the last equation and $`\alpha_4`$ leaves the matrix with rows $`(-1,2,0),(2,0,-1),(-1,-1,2)`$. Its determinant is $`-1\cdot(0-1)-2\cdot(4-1)=-5`$. So the determinant of the knot is 5. A knot with a diagram of four crossings is the unknot, a trefoil or the figure-eight knot, with determinants 1, 3 and 5. ∎

This agrees with Miura, Proposition 3.3, which identifies nearby knots as twist knots.

**Lemma 4.3 (openness).** Let $`\gamma\in U_\rho`$ with $`E(\gamma)\lt E_0+1`$, $`\mathrm d(\gamma')\lt \delta`$, $`g_R,g_L\lt \zeta\rho^{1/2}`$. Then all curves of $`\mathcal C`$ (unit-speed, thickness at least $`\rho`$) that are close enough to $`\gamma`$ in $`H^2`$ belong to $`U_\rho`$.

*Proof.* $`E`$ and $`\mathrm d`$ are continuous. By Lemma 3.1 the normal position depends continuously on the curve in $`C^1`$, so $`D`$ and $`g_R,g_L`$ depend continuously on it. For thick curves $`|D|\ge2\rho`$ and $`|g_R|,|g_L|\ge2\rho`$, so $`w`$ and the signs do not change. ∎

**Lemma 4.4 (existence).** If $`U_\rho`$ is not empty then $`E`$ has a minimizer in $`U_\rho`$.

*Proof.* Take a minimizing sequence in normal position. It is bounded in $`H^2`$, and a subsequence converges weakly in $`H^2`$ and in $`C^1`$. The limit $`\gamma`$ is unit-speed, is thick by Lemma 2.2, and has $`E(\gamma)\le\liminf`$. $`\mathrm d`$, the normal position, $`D`$, $`g_R`$ and $`g_L`$ pass to the limit. The bounds $`|D|\ge2\rho`$ and $`g_R,g_L\ge2\rho`$ keep $`w=1`$ and the strict positivity. ∎

## 5. Coercivity

Let $`H^1=H^1(S)`$. Define

```math
Q_{in}(\varphi)=Q_0(\varphi)-fX(\varphi),
```

```math
\mathcal X_{in}=\Big\{\varphi\in H^1:\int_T\varphi t_{0y}=\int_H\varphi t_{0y}=\int_S\varphi t_{0x}=\int_S\varphi=\int_S\kappa\varphi=0\Big\},
```

```math
\mathcal X_v=\Big\{\omega\in H^1:\int_T\omega=\int_H\omega=\ell_R(\omega)=\ell_L(\omega)=\int_S\omega t_{0x}=\int_S\omega t_{0y}=0\Big\}.
```

**Propositions 7.1 and 7.2** (proved in Section 7 with interval arithmetic) say

```math
Q_v(\omega)\ge0.25\,\|\omega\|_{L^2}^2\ \ (\omega\in\mathcal X_v),\qquad Q_{in}(\varphi)\ge0.15\,\|\varphi\|_{L^2}^2\ \ (\varphi\in\mathcal X_{in}).
```

**Lemma 5.1.** Let $`Q(u)=\int_Su'^2+N(u)`$ on $`H^1`$, where $`N`$ is a quadratic form with $`|N(u,v)|\le C\|u\|_\infty\|v\|_\infty`$. Let $`\Lambda=(\Lambda_1,\dots,\Lambda_n)`$ be linear functionals with $`|\Lambda(u)|\le C\|u\|_\infty`$ that are linearly independent on $`C^\infty(S)`$. If $`Q\ge\lambda\|u\|^2_{L^2}`$ on $`\ker\Lambda`$ with $`\lambda\gt 0`$, then there are $`\lambda'\gt 0`$ and $`C`$ with

```math
Q(u)\ge\lambda'\|u\|_{H^1}^2-C|\Lambda(u)|\,\|u\|_\infty\qquad(u\in H^1).
```

*Proof.* For $`u_0\in\ker\Lambda`$ use $`\|u_0\|_\infty^2\le\varsigma\int u_0'^2+C_\varsigma\|u_0\|_{L^2}^2`$. With $`\varsigma`$ small, $`Q(u_0)\ge\frac12\int u_0'^2-C\|u_0\|^2_{L^2}`$. A convex combination with $`Q(u_0)\ge\lambda\|u_0\|^2`$ gives $`Q(u_0)\ge2\lambda'\|u_0\|^2_{H^1}`$. Choose $`\psi_i\in C^\infty(S)`$ with $`\Lambda_i(\psi_j)=\delta_{ij}`$ and write $`u=u_0+\psi`$, $`\psi=\sum\Lambda_i(u)\psi_i`$. The mixed term is $`2\int u_0'\psi'+2N(u_0,\psi)=-2\int u_0\psi''+2N(u_0,\psi)`$, which is at most $`C|\Lambda(u)|\|u_0\|_\infty`$. Since $`|\Lambda(u)|\le C\|u\|_\infty`$, we have $`\|u_0\|_\infty\le C\|u\|_\infty`$, $`|Q(\psi)|\le C|\Lambda(u)|^2\le C|\Lambda(u)|\|u\|_\infty`$ and $`\|u\|^2_{H^1}\le2\|u_0\|^2_{H^1}+C|\Lambda(u)|\|u\|_\infty`$. ∎

Lemma 5.1 applies to $`Q_{in}`$ with the five functionals of $`\mathcal X_{in}`$ and to $`Q_v`$ with the six of $`\mathcal X_v`$. The functionals are integrals against bounded functions, so independence on $`C^\infty`$ is linear independence of these functions.

- In-plane: suppose $`\alpha1_Tt_{0y}+\beta1_Ht_{0y}+\gamma't_{0x}+c_0+c_1\kappa=0`$. On $`T`$, $`t_{0y}`$ is odd and the rest is even, so $`\alpha=0`$. There $`t_{0x}=\kappa^2/2+1-2m`$, and $`\kappa`$ takes infinitely many values, so $`\gamma'=c_1=c_0=0`$. Then $`\beta=0`$.
- Vertical: suppose a combination of $`1_T,1_H,1_{[s_R,s_R']},1_{[s_L',L+s_L]},t_{0x},t_{0y}`$ vanishes. On an interval where the indicators are constant, $`c+\alpha t_{0x}+\beta t_{0y}=0`$ forces $`\alpha=\beta=0`$, because $`t_0`$ runs through an arc of the unit circle. On $`(s_L,s_R)`$ only $`1_T`$ is nonzero, on $`(s_R',s_L')`$ only $`1_H`$, so their coefficients vanish, and then the other two vanish.

**Proposition 5.2.** One can choose $`y_0`$ and $`\delta`$ such that there are $`\lambda_1\gt 0`$, $`C`$ with the following property for all small $`\rho`$. Let $`\gamma`$ be in normal position, thick, $`E\le E_0+1`$, $`\mathrm d(\gamma')\le\delta`$, $`w=1`$. Then there is $`y^*\in[-y_0,y_0]`$ with $`\mathrm{Im}D(y^*)=0`$ and $`o:=-\mathrm{Re}D(y^*)\ge2\rho`$, and with $`Z=y^*-Y_0`$

```math
E(\gamma)-E_0\ge\lambda_1\|\eta\|_{H^1}^2+\tfrac f2(o+kZ^2)-C(g_R^2+g_L^2).
```

*Proof.* Since $`w=1`$, the path $`D`$ meets the negative real axis, at some $`y^*`$, and $`|D|\ge2\rho`$ there. Lemma 4.1 gives $`q=o+kZ^2+\mathrm{Err}(y^*)`$. Here $`|Y_0|\le C\theta`$, so $`|y^*|\le|Z|+C\theta`$ and $`|Z|\le y_0+C\theta`$. We write $`\varsigma`$ for quantities that become arbitrarily small when $`y_0`$ and then $`\delta`$ are chosen small. The constants $`\lambda'`$ and $`C`$ of Lemma 5.1 and $`C`$ in Lemma 4.1 depend only on the target, not on $`y_0`$, $`\delta`$ or $`\rho`$, so $`\varsigma`$ can be chosen after them. By Young's inequality and $`\theta\le C\|\eta\|_{H^1}`$

```math
|\mathrm{Err}(y^*)|\le C(y_0+\theta)(Z^2+\theta^2)+C(y_0+\theta)^{1/2}\|\eta'\|(|Z|+\theta)\le\varsigma(Z^2+\|\eta\|^2_{H^1}).\tag{5.1}
```

From (3.3) and $`-(p_1-p_2)_x=q-X(\varphi)`$,

```math
E-E_0=Q_{in}(\varphi)+Q_v(\omega)+f(o+kZ^2)+f\,\mathrm{Err}(y^*)+\mathcal R.\tag{5.2}
```

*In-plane constraints.* The last two functionals vanish by (3.1). Since $`\eta_x=-\varphi t_{0y}+\tau t_{0x}`$ and $`\int_T\eta_x=(p_1-p_2)_x=-\int_H\eta_x`$, the first two are bounded by $`|(p_1-p_2)_x|+C\theta^2`$. From $`\int_S\eta_y=0`$ the third is at most $`C\theta^2`$. And $`|(p_1-p_2)_x|=|q-X(\varphi)|\le o+kZ^2+|\mathrm{Err}(y^*)|+C\theta^2`$. So $`|\Lambda_{in}(\varphi)|\|\varphi\|_\infty\le C\theta(o+Z^2+\|\eta\|^2_{H^1})\le\varsigma(o+Z^2+\|\eta\|_{H^1}^2)`$.
*Vertical constraints.* $`\int_T\omega=(p_1-p_2)_z=-\int_H\omega`$. Since $`z_1(y^*)=z_2(y^*)`$ and the vertical slopes are at most $`C\theta`$, $`|(p_1-p_2)_z|\le C\theta(|y^*|+|\Delta|)\le C\theta(|Z|+\theta)`$. By (4.1), $`|\ell_R(\omega)|\le|g_R|+C\theta^2`$, and the same for $`L`$. The gauge functionals vanish. So $`|\Lambda_v(\omega)|\|\omega\|_\infty\le\varsigma(Z^2+\|\eta\|_{H^1}^2)+C(|g_R|+|g_L|)\|\omega\|_\infty`$, and the last term is at most $`\frac{\lambda'}4\|\omega\|^2_{H^1}+C(g_R^2+g_L^2)`$.
Insert Lemma 5.1 for both forms in (5.2), use (5.1) and $`|\mathcal R|\le\varsigma\|\eta\|^2_{H^1}`$, and choose $`\varsigma`$ small. ∎

From now on $`y_0`$ and $`\delta`$ are fixed as in Proposition 5.2.

## 6. The order-$`\rho`$ problem and the proof of the Theorem

### 6.1 The vertical form with open crossings

For $`\omega\in H^1`$ with $`\int_T\omega=\int_H\omega=0`$ let $`c=\omega(s_1)+\omega(0)`$, $`g_R=\ell_R(\omega)`$, $`g_L=\ell_L(\omega)`$. Let $`\mathcal B`$ be the bilinear form of $`Q_v`$ and $`V=\{\omega\in H^1:\int_T\omega=\int_H\omega=0\}`$. Define

```math
A=\inf\{Q_v(\omega):\omega\in V,\ g_R=g_L=0,\ c=1\},\qquad\mathsf K=\frac k{2x_R}\gt 0 .
```

**(6.1)** For $`\xi\in V`$: $`\mathcal B(t_{0x},\xi)=0`$ and $`\mathcal B(t_{0y},\xi)=0`$. Indeed $`t_{0x},t_{0y}`$ are $`C^1`$ on $`S`$ and (1.2) gives $`t_0''+\frac12(3\kappa^2-\mu)t_0=F/2`$, so $`\mathcal B(t_{0x},\xi)=-\frac12\int F_x\xi=-\int_T\xi-\frac h{C_H^2}\int_H\xi=0`$ and $`\mathcal B(t_{0y},\xi)=-\frac12\int F_y\xi=0`$. Both functions lie in $`V`$, and they have $`c=0`$ and $`g_R=g_L=0`$, because their primitives are $`x`$ and $`y`$ along $`\Gamma`$, both $`P_R`$ parameters give the same point, and $`t_{0x}=0`$, $`t_{0y}(s_1)+t_{0y}(0)=0`$ at the joins.

**(6.2) Coupling.** Let $`\chi=t_{0x}`$ on $`T`$ and $`\chi=0`$ on $`H`$. Then $`\chi\in V`$ is Lipschitz, $`c(\chi)=0`$, $`g_R(\chi)=g_L(\chi)=-x_R`$, and

```math
\mathcal B(\omega,\chi)=k\,c(\omega)\quad\text{for every }\omega\in V .
```

*Proof.* $`\chi`$ is continuous since $`t_{0x}=0`$ at the joins. The primitive of $`\chi`$ that vanishes at $`P_0`$ is the height $`x`$ on $`T`$ and $`0`$ on $`H`$. So the heart minus the teardrop at $`P_R`$ is $`-x_R`$, and the teardrop minus the heart at $`P_L`$ is $`-x_R`$. Integrating by parts on $`T`$, $`\mathcal B(\omega,\chi)=[\omega\chi']_0^{s_1}-\int_T\omega\,(t_{0x}''+\frac12(3\kappa^2-\mu)t_{0x})=[\omega\chi']_0^{s_1}-\int_T\omega=[\omega\chi']_0^{s_1}`$. Now $`\chi'=\kappa n_{0x}`$ equals $`(-k)(-1)=k`$ at $`s_1`$ and $`(-k)(1)=-k`$ at $`0`$. So the boundary term is $`k\omega(s_1)+k\omega(0)`$. ∎
In particular $`Q_v(\chi)=k\,c(\chi)=0`$.

**Lemma 6.1.** $`0\lt A\lt \infty`$, and there is $`G\lt \infty`$ such that for all $`\omega\in V`$

```math
Q_v(\omega)\ge A c^2-2\mathsf K\,c\,(g_L+g_R)-G(g_L-g_R)^2 .
```

*Proof.* Split $`\omega=\omega_e+\omega_o`$ into even and odd parts for the symmetry (1.4). $`Q_v`$ splits, because $`\kappa^2`$ is even. The two arcs are preserved, so both parts lie in $`V`$. The path of $`\ell_R`$ is mapped to that of $`\ell_L`$, so $`\ell_L(\omega_e)=\ell_R(\omega_e)=\frac12(g_L+g_R)=:g`$ and $`\ell_R(\omega_o)=-\ell_L(\omega_o)=\frac12(g_R-g_L)=:d`$. Also $`c(\omega_o)=0`$ and $`c(\omega_e)=c`$.

Even part. $`\omega_1=\omega_e+(g/x_R)\chi`$ has gaps $`0`$ and the same $`c`$. By (6.2), $`Q_v(\omega_e)=Q_v(\omega_1)-2(g/x_R)kc`$, and $`Q_v(\omega_1)\ge Ac^2`$ by homogeneity if $`c\neq0`$, and for $`c=0`$ by $`Q_v\ge0`$ on fields in $`V`$ with zero gaps. The last fact follows from Proposition 7.1. By (6.1), adding a combination of $`t_{0x},t_{0y}`$ changes neither $`Q_v`$ nor the constraints, and it can be chosen to reach $`\mathcal X_v`$. Since $`2g=g_L+g_R`$, the cross term is $`-2(g/x_R)kc=-(k/x_R)\,c\,(g_L+g_R)=-2\mathsf K\,c\,(g_L+g_R)`$.

Odd part. Fix a smooth odd $`\chi_o\in V`$ with $`\ell_R(\chi_o)=1`$. It exists because the functionals are independent (Section 5) and one can take odd parts. Then $`\omega_o-d\chi_o`$ is in $`V`$ with zero gaps, so it equals $`\omega_2+\alpha t_{0y}`$ with $`\omega_2\in\mathcal X_v`$. By (6.1), $`Q_v(\omega_o)=Q_v(\omega_2)+2d\,\mathcal B(\omega_2,\chi_o)+d^2Q_v(\chi_o)`$. Since $`|\mathcal B(\omega_2,\chi_o)|\le C\|\omega_2\|_{L^2}`$ (integrate by parts, $`\chi_o`$ is smooth) and $`Q_v(\omega_2)\ge0.25\|\omega_2\|^2`$, this is at least $`-Cd^2`$.

$`A\lt \infty`$ since $`c`$ is independent of the other functionals (it is a sum of two point values and they are integrals against bounded functions). $`A\gt 0`$: otherwise there are $`\omega_n\in V`$ with zero gaps, $`c=1`$ and $`Q_v(\omega_n)\to0`$. After subtracting combinations of $`t_{0x},t_{0y}`$ we may assume $`\omega_n\in\mathcal X_v`$. Lemma 5.1 gives $`\omega_n\to0`$ in $`H^1`$, so $`c(\omega_n)\to0`$. This is a contradiction. ∎

Claim 4 bounds $`A`$ explicitly, $`0.935\le A\le0.9368`$.

### 6.2 The local problem at the tangency

**Lemma 6.2.** Let $`\hat D(Y)=k(Y-Y_0)^2-\beta+i(cY+e)`$ with real $`Y_0,\beta,c,e`$, $`|\hat D|\ge2`$ on $`\mathbb R`$, and total change of argument $`2\pi`$. Then $`c\lt 0`$ and $`\beta\ge\beta_{\min}(c)`$, where

```math
\beta_{\min}(c)=\frac{4k}{c^2}+\frac{c^2}{4k}\ \text{ if }c^2\le4k,\qquad\beta_{\min}(c)=2\ \text{ if }c^2\ge4k .
```

Conversely for $`c\lt 0`$ and $`\beta\gt \beta_{\min}(c)`$ the choice $`Y_0=e=0`$ gives $`\min|\hat D|\gt 2`$ and total change of argument $`2\pi`$.

*Proof.* The total change is the limit of the change over $`[-M,M]`$, where $`\arg\to0`$ modulo $`2\pi`$ at both ends because $`Y^2`$ dominates. A positive change $`2\pi`$ needs a crossing of the negative real axis from the upper to the lower half plane. The imaginary part is affine, so $`c\lt 0`$. Shifting $`Y`$ we may take $`Y_0=0`$ and replace $`e`$ by $`e'=e+cY_0`$. Let $`\mathcal K=\{(X,W):X\ge kW^2/c^2\}`$, a closed convex set with boundary $`\{(kY^2,cY)\}`$. The point $`\pi_0=(\beta,-e')`$ has distance $`|\hat D(Y)|`$ from the boundary point $`(kY^2,cY)`$. The nonzero winding means that $`\pi_0`$ lies inside $`\mathcal K`$: the path crosses the real axis once, at $`cY=-e'`$, with value $`ke'^2/c^2-\beta\lt 0`$. On the convex set $`\mathcal K`$ the distance to the boundary is a concave function. It is symmetric in $`W`$. So its value at $`(\beta,0)`$ is at least its value at $`(\beta,\pm e')`$, which is at least 2. Hence with $`v=Y^2`$

```math
(kv-\beta)^2+c^2v\ge4\quad\text{for all }v\ge0,\qquad\beta\gt 0 .
```

If $`c^2\ge2k\beta`$ the minimum is at $`v=0`$, and the condition is $`\beta\ge2`$. Then $`c^2\ge4k`$. If $`c^2\lt 2k\beta`$ the minimum is at $`v=(2k\beta-c^2)/(2k^2)`$ and equals $`\beta c^2/k-c^4/(4k^2)`$, so the condition is $`\beta\ge4k/c^2+c^2/(4k)`$, which is at least 2. For $`c^2\lt 4k`$ only the second case is possible and gives the first formula. For $`c^2\ge4k`$ both cases give $`\beta\ge2`$, and the two formulas agree at $`c^2=4k`$. The converse is the same computation with strict inequalities, and the path with $`Y_0=e=0`$, $`c\lt 0`$, $`\beta\gt 0`$ goes from the first quadrant over the negative real axis to the fourth quadrant. ∎

**Lemma 6.3.** $`\min_{c\lt 0}\big[f\beta_{\min}(c)+Ac^2\big]=J^*:=2\sqrt{f^2+4kfA}`$, attained at $`c_*^2=\sqrt{4kf/(\frac f{4k}+A)}\lt 4k`$.

*Proof.* With $`v=c^2\le4k`$ the function is $`4kf/v+(\frac f{4k}+A)v`$, which has its minimum $`2\sqrt{4kf(\frac f{4k}+A)}`$ at $`v=c_*^2`$. Since $`A\gt 0`$, $`c_*^2\lt \sqrt{4kf\cdot4k/f}=4k`$. For $`v\ge4k`$ the function is $`2f+Av`$, which is at least its value at $`4k`$. ∎

### 6.3 Upper bound

**Proposition 6.4.** For every $`\zeta\gt 0`$ and $`\varsigma\gt 0`$ there is $`\rho_0`$ such that for $`\rho\lt \rho_0`$ the class $`U_\rho(\delta,\zeta)`$ contains a curve with $`E\le E_0+(J^*+\varsigma)\rho`$.

*Proof.* *Choice of fields.* Lipschitz functions are dense in $`H^1`$, so they are dense in the affine subspace of $`H^1`$ given by finitely many continuous linear conditions. So there is a Lipschitz $`\omega_\circ\in V`$ with zero gaps, $`c(\omega_\circ)=c_*\lt 0`$ and $`Q_v(\omega_\circ)\le Ac_*^2+\varsigma/4`$. Let $`\beta'\gt \beta_{\min}(c_*)`$ with $`f\beta'\le f\beta_{\min}(c_*)+\varsigma/4`$. By Lemma 6.2 there is $`\nu\gt 0`$ with $`|\hat D|\ge2+2\nu`$ for $`\hat D=kY^2-\beta'+ic_*Y`$, with winding one. Let $`\omega_g=-\chi/x_R`$, so $`\omega_g\in V`$ is Lipschitz with $`c=0`$ and both gaps equal to 1. Put

```math
\omega=\epsilon\omega_\circ+3\epsilon^2\omega_g .
```

Choose Lipschitz $`\psi_1,\psi_2`$ supported in the interior of $`T`$ and $`\psi_3,\psi_4`$ in the interior of $`H`$, vanishing on the two strands over $`|y|\le y_0`$ near $`P_0`$, such that the vectors $`\int_T\psi_jn_0`$ ($`j=1,2`$) are independent and so are $`\int_H\psi_jn_0`$ ($`j=3,4`$). This is possible because $`n_0`$ is not contained in a line on any subinterval. Let $`\vartheta_0`$ be the angle of $`t_0`$, $`\psi=\sum b_j\psi_j`$, and

```math
t=\big(\sqrt{1-\omega^2}\,\cos(\vartheta_0+\rho\psi),\ \sqrt{1-\omega^2}\,\sin(\vartheta_0+\rho\psi),\ \omega\big).
```

*Closure.* We need $`\int_Tt=(-\beta'\rho,0,0)=-\int_Ht`$. The vertical components vanish as $`\omega\in V`$. Divide the horizontal equations by $`\rho`$. The result is a smooth system in $`(\epsilon,b)\in\mathbb R\times\mathbb R^4`$, which at $`\epsilon=0`$ reads $`-\frac12\int_T\omega_\circ^2t_0+\int_T\psi n_0=-\beta'e_x`$ and $`-\frac12\int_H\omega_\circ^2t_0+\int_H\psi n_0=\beta'e_x`$. This is linear and uniquely solvable in $`b`$. By the implicit function theorem there is a solution $`b(\epsilon)`$, bounded for small $`\epsilon`$. So $`\gamma=\int t`$ is closed, unit-speed, $`\gamma'`$ has a Lipschitz constant $`K`$ independent of $`\rho`$, and $`p_1-p_2=(-\beta'\rho,0,0)`$.

*Energy.* Here $`\varphi=\sqrt{1-\omega^2}\sin(\rho\psi)`$, so $`\|\varphi\|_{H^1}=O(\rho)`$ and $`\|\eta\|_{H^1}=O(\epsilon)`$. Lemma 3.2 and (3.3) hold for every closed curve, in normal position or not. So $`E-E_0=\rho Q_v(\omega_\circ)+f\beta'\rho+O(\rho^{3/2})\le(J^*+\frac\varsigma2)\rho+O(\rho^{3/2})`$.

*Thickness.* We verify Lemma 2.3 with $`\ell=\min(1/(2K),L/4)`$. Pairs of parameters with $`|s-s'|\ge\ell`$ outside the three contact regions have $`|\Gamma(s)-\Gamma(s')|\ge2c_1\gt 0`$ by compactness and (1.5), so distance at least $`c_1\ge2\rho`$.
Region $`P_0`$. The horizontal part of $`t`$ is $`(1+O(\rho))t_0`$ near the joins, so $`\mathrm{Re}D(y)=-\beta'\rho+ky^2+O(|y|^3+\rho y^2)`$. Since $`\omega_\circ,\omega_g`$ are Lipschitz, $`\mathrm{Im}D(y)=\epsilon c_*y+O(\epsilon y^2+\epsilon^2|y|)`$. For $`|y|\le M\epsilon`$ this gives $`D(\epsilon Y)/\rho=\hat D(Y)+O(\epsilon)`$ with a constant depending on $`M`$, so $`|D|\ge(2+\nu)\rho`$. For $`M\epsilon\le|y|\le y_0`$ we have $`\mathrm{Re}D\ge\frac k2y^2-\beta'\rho\ge10\rho`$, if $`y_0`$ is small and $`M`$ is large. Let $`v=|y-y'|`$ for a point of strand 1 at height $`y`$ and a point of strand 2 at height $`y'`$. If the slopes of strand 2 between $`y`$ and $`y'`$ are at most $`\varrho`$, the distance is at least $`\sqrt{v^2+(|D(y)|-\varrho v)_+^2}\ge|D(y)|/\sqrt{1+\varrho^2}`$. For $`|y|\le M\epsilon`$ and $`|y'|\le2M\epsilon`$ we have $`\varrho\le C\epsilon`$ and the distance is at least $`2\rho`$. For $`|y|\le M\epsilon\lt 2M\epsilon\le|y'|`$ it is at least $`v\ge M\epsilon\ge2\rho`$. For $`|y|\ge M\epsilon`$ we use $`\varrho\le1`$ and get at least $`10\rho/\sqrt2`$.
Region $`P_R`$. The horizontal part of $`\gamma`$ is $`\Gamma+O(\rho)`$ in $`C^1`$, so $`|\bar s-s_R|+|\bar s'-s_R'|=O(\rho)`$ and $`g_R=\epsilon\ell_R(\omega_\circ)+3\rho\,\ell_R(\omega_g)+O(\epsilon\rho)=3\rho+O(\rho^{3/2})`$. For a pair $`(s,s')`$ in the region let $`v=|s-\bar s|+|s'-\bar s'|`$. The horizontal distance is at least $`c_2v`$ and the vertical one at least $`g_R-C\epsilon v`$. If $`c_2v\ge2\rho`$ we are done. Otherwise the vertical distance is at least $`3\rho-O(\rho^{3/2})\ge2\rho`$. Region $`P_L`$ is the same.
So $`\gamma`$ has thickness at least $`\rho`$ for small $`\rho`$.

*Membership.* $`\mathrm d(\gamma')\le\|\eta\|_{L^2}=O(\epsilon)\le\delta`$ and $`E\le E_0+1`$. In the frame of the construction $`w=1`$ and $`g_R,g_L\gt 0`$. The normal position is reached by $`g_t`$, which tends to the identity as $`\rho\to0`$ by Lemma 3.1. Join it to the identity by a path $`g_\tau`$ in $`G`$ that stays near the identity. The tangent of the curve seen in the frame $`g_\tau`$ is $`g_\tau^{-1}\cdot t`$, and $`\|g_\tau^{-1}\cdot t-t_0\|_\infty=\|t-g_\tau\cdot t_0\|_\infty\le\|t-t_0\|_\infty+\|t_0-g_\tau\cdot t_0\|_\infty`$ is small. So the constructions of Section 4 apply in every frame $`g_\tau`$, and $`D,g_R,g_L`$ depend continuously on $`\tau`$. The curve is thick in every frame, so $`|D|\ge2\rho`$ and $`|g_R|,|g_L|\ge2\rho`$ along the path. Hence $`w`$ and the signs do not change. By (4.2), applied in both frames, the new gaps are at most $`2\cdot4\rho\le\zeta\rho^{1/2}`$. Here $`m_R`$ is the same number in both frames for small $`\rho`$. Distances do not depend on the frame. The shift $`a`$ of the parameter moves the windows $`V_T,V_H`$ by $`|a|`$, which tends to $`0`$. Outside the concentric windows of half the size the two arcs have a distance bounded below by a positive constant, while $`m_R\le g_R\le4\rho`$. So the minimum is attained in the half windows, which lie in both the original and the shifted windows. ∎

### 6.4 Lower bound and conclusion

Fix $`\zeta`$ with

```math
0\lt \zeta\le1,\qquad G\zeta^2\le1,\qquad G\zeta\le\mathsf Kc_m,\qquad c_m:=\Big(\frac{4kf}{J^*+1}\Big)^{1/2}.\tag{6.3}
```

**Proposition 6.5.** Let $`\rho_n\to0`$ and let $`\gamma_n`$ be a minimizer of $`E`$ in $`U_{\rho_n}(\delta,\zeta)`$, in normal position. Then $`\|\eta_n\|_{H^1}\le C\rho_n^{1/2}`$, $`(E(\gamma_n)-E_0)/\rho_n\to J^*`$, and $`g_R(\gamma_n)/\rho_n^{1/2}\to0`$, $`g_L(\gamma_n)/\rho_n^{1/2}\to0`$.

*Proof.* It is enough to prove this for a subsequence of any subsequence. By Proposition 6.4, $`\limsup(E(\gamma_n)-E_0)/\rho_n\le J^*`$. By Proposition 5.2 and $`g_R,g_L\le\zeta\rho_n^{1/2}`$,

```math
\|\eta_n\|_{H^1}^2+o_n+Z_n^2\le C\rho_n .\tag{6.4}
```

Put $`\epsilon_n=\rho_n^{1/2}`$. After passing to a subsequence $`\varphi_n/\epsilon_n\rightharpoonup\hat\varphi`$ and $`\omega_n/\epsilon_n\rightharpoonup\hat\omega`$ weakly in $`H^1`$ and uniformly, $`g_R/\epsilon_n\to\hat g_R`$, $`g_L/\epsilon_n\to\hat g_L`$ in $`[0,\zeta]`$. By (4.1), $`\ell_R(\hat\omega)=\hat g_R`$ and $`\ell_L(\hat\omega)=\hat g_L`$. As in the proof of Proposition 5.2, $`|(p_1-p_2)_z|\le C\theta_n(|Z_n|+\theta_n)=O(\rho_n)`$ and $`|(p_1-p_2)_x|=O(\rho_n)`$, so $`\hat\omega\in V`$, and with (3.1) $`\hat\varphi\in\mathcal X_{in}`$.

*Blow-up at $`P_0`$.* By (6.4), $`\theta_n=O(\epsilon_n)`$ and $`q_n=o_n+kZ_n^2+\mathrm{Err}=O(\rho_n)`$, because at $`|y^*|\le C\epsilon_n`$ Lemma 4.1 gives $`\mathrm{Err}=O(\epsilon_n^{5/2})`$. Pass to a subsequence with $`q_n/\rho_n\to\beta`$, $`Y_{0,n}/\epsilon_n\to\hat Y_0`$, $`c_{\gamma_n}/\epsilon_n\to\hat c=\hat\omega(s_1)+\hat\omega(0)`$. From $`\mathrm{Im}D_n(y^*)=0`$ we get $`e_{\gamma_n}=-c_{\gamma_n}y^*+O(\epsilon_n^{5/2})=O(\rho_n)`$, so $`e_{\gamma_n}/\rho_n\to\hat e`$ for a subsequence. Lemma 4.1 gives, uniformly for bounded $`Y`$,

```math
D_n(\epsilon_nY)/\rho_n\to\hat D(Y)=k(Y-\hat Y_0)^2-\beta+i(\hat cY+\hat e),
```

and $`|\hat D|\ge2`$. For $`M\epsilon_n\le|y|\le y_0`$ the error is estimated as follows. By (6.4) there is $`C_1`$ with $`\theta_n,\|\eta_n'\|_{L^2},|Y_{0,n}|\le C_1\epsilon_n\le(C_1/M)|y|`$. For $`M\ge C_1`$ Lemma 4.1 gives $`|\mathrm{Err}|\le C_0\big[8|y|^3+3(C_1/M)|y|^{5/2}\big]\le C_0(8y_0+3C_1/M)y^2`$, where $`C_0`$ is the constant of Lemma 4.1 and depends only on the target. We took $`y_0`$ small at the beginning, namely also $`8C_0y_0\le k/8`$. So for $`M`$ large $`\mathrm{Re}D_n(y)\ge\frac k4y^2-|q_n|\ge\big(\frac k4M^2-C\big)\rho_n\gt 0`$ there. So the parts of the path with $`|y|\ge M\epsilon_n`$ stay in the right half plane, and the whole winding happens for $`|Y|\le M`$. Hence $`\hat D`$ has total change of argument $`2\pi`$. By Lemma 6.2, $`\hat c\lt 0`$ and $`\beta\ge\beta_{\min}(\hat c)`$.

*Energy.* By (3.3) with $`-(p_1-p_2)_x=q-X(\varphi)`$, $`|\mathcal R|=O(\epsilon_n^3)`$ and weak lower semicontinuity of $`\int\varphi'^2`$ and $`\int\omega'^2`$ (all other terms are continuous under uniform convergence),

```math
J^*\ge\liminf\frac{E(\gamma_n)-E_0}{\rho_n}\ge Q_{in}(\hat\varphi)+Q_v(\hat\omega)+f\beta .
```

Proposition 7.2 gives $`Q_{in}(\hat\varphi)\ge0`$. With Lemma 6.1, Lemma 6.3 and $`\hat c\lt 0`$,

```math
J^*\ge f\beta_{\min}(\hat c)+A\hat c^2+2\mathsf K|\hat c|(\hat g_L+\hat g_R)-G(\hat g_L-\hat g_R)^2.\tag{6.5}
```

First, $`G(\hat g_L-\hat g_R)^2\le G\zeta^2\le1`$, so $`f\beta_{\min}(\hat c)\le J^*+1`$. If $`\hat c^2\le4k`$ then $`4kf/\hat c^2\le J^*+1`$ and $`|\hat c|\ge c_m`$. If $`\hat c^2\gt 4k`$ then $`|\hat c|\gt c_m`$ as well, because $`J^*+1\gt f`$. Second, $`(\hat g_L-\hat g_R)^2\le\zeta(\hat g_L+\hat g_R)`$. So by (6.5), Lemma 6.3 and (6.3)

```math
J^*\ge J^*+(\hat g_L+\hat g_R)(2\mathsf Kc_m-G\zeta)\ge J^*+\mathsf Kc_m(\hat g_L+\hat g_R).
```

Hence $`\hat g_L=\hat g_R=0`$, and all inequalities are equalities, so $`(E(\gamma_n)-E_0)/\rho_n\to J^*`$ along the subsequence. ∎

This is the point where the sign of the coupling decides. For the figure-eight side the tilt $`\hat c`$ is negative and bounded away from zero, because the strands must wind around each other at distance $`2\rho`$. Then opening a crossing costs energy at first order in the gap, and this beats the negative direction $`-G(g_L-g_R)^2`$ of the second variation.

**Proof of the Theorem.** By Proposition 6.4 and Lemma 4.4 there is a minimizer $`\gamma_\rho`$ of $`E`$ in $`U_\rho(\delta,\zeta)`$ for all small $`\rho`$. By Proposition 6.5 (applied to sequences, by contradiction) there is $`\rho_0`$ such that for $`\rho\lt \rho_0`$ every such minimizer has $`E\lt E_0+1`$, $`\mathrm d(\gamma_\rho')\lt \delta`$, $`g_R,g_L\lt \zeta\rho^{1/2}`$ and $`\|\eta\|_{H^1}\le C\rho^{1/2}`$. By Lemma 4.3 a full $`H^2`$ neighborhood of $`\gamma_\rho`$ among all unit-speed curves of thickness at least $`\rho`$ lies in $`U_\rho`$. So $`E(\gamma_\rho)\le E(\tilde\gamma)`$ for all $`\tilde\gamma`$ in this neighborhood. By Lemma 4.2 $`\gamma_\rho`$ has type $`4_1`$. Hence $`\gamma_\rho`$, scaled to length one, is a local minimizer in $`\mathcal C_r(4_1)`$, $`r=\rho/L`$. A shift of the parameter preserves this property, so $`\gamma_\rho`$ may be taken in normal position. Then $`\|\gamma_\rho-\Gamma\|_{H^2}\le C\|\eta\|_{H^1}+C|\gamma_\rho(0)|\le C\rho^{1/2}`$, because $`|p_1-p_2|\le C\theta`$ and $`p_1+p_2=0`$. The energy expansion is Proposition 6.5 after scaling: $`B=LE`$ and $`\rho=Lr`$. ∎

## 7. The two coercivity bounds and the bounds of A

**Reduction to half chains.** All forms and constraints are compatible with the symmetry (1.4). Let $`S^+`$ be the half of $`S`$ from the midpoint of $`T`$ to the midpoint of $`H`$ through $`s_1`$. In parameters it is $`u\in[0,b]`$ followed by $`t\in[-\pi/4,\pi/2]`$. An even function on $`S`$ is an arbitrary $`H^1`$ function on $`S^+`$. An odd one is an $`H^1`$ function on $`S^+`$ that vanishes at both ends. Norms and forms on $`S`$ are twice those on $`S^+`$. In the following $`\int`$ is over $`S^+`$, $`T^+,H^+`$ are its two parts, $`I_g=[s_R,s_R']\subset S^+`$, $`v_1`$ is the value at $`s_1`$, $`V_q=\frac12(3\kappa^2-\mu)=\mu+\frac32F_xt_{0x}`$ and $`V_p=\frac12(\kappa^2-\mu)=\frac12F_xt_{0x}`$. The two expressions use $`\kappa^2-\mu=F_xt_{0x}`$ from (1.2).

- (VE) even $`\omega`$: form $`\int\omega'^2-V_q\omega^2`$, constraints $`\int_{T^+}\omega=\int_{H^+}\omega=\int_{I_g}\omega=\int\omega t_{0x}=0`$.
- (VO) odd $`\omega`$: the same form, constraints $`\int_{I_g}\omega=\int\omega t_{0y}=0`$. The other constraints hold by oddness.
- (IE) even $`\varphi`$: here $`a_1=a_2=-v_1`$ and $`\mathrm d_T=2d`$ with $`d=\int_{T^+}\varphi t_{0x}`$. So $`X=-2v_1d-kd^2`$, and half of $`-fX`$ is $`fv_1d+\frac{fk}2d^2`$. The form is $`\int\varphi'^2-V_p\varphi^2+fv_1d+\frac{fk}2d^2`$, constraints $`\int\varphi t_{0x}=\int\varphi=\int\kappa\varphi=0`$.
- (IO) odd $`\varphi`$: here $`\mathrm d_T=0`$, $`a_1=-a_2`$, $`X=v_1^2/k`$. The form is $`\int\varphi'^2-V_p\varphi^2-\frac f{2k}v_1^2`$, constraints $`\int_{T^+}\varphi t_{0y}=\int_{H^+}\varphi t_{0y}=0`$.

For a mixed function the forms split, since $`X`$ has no product of an even and an odd part ($`a_1+a_2`$ and $`\mathrm d_T`$ see the even part and $`a_1-a_2`$ the odd part).

**Proposition 7.1.** (VE) is at least $`0.55\int\omega^2`$ and (VO) is at least $`0.25\int\omega^2`$ under their constraints.

**Proposition 7.2.** (IE) is at least $`0.65\int\varphi^2`$ and (IO) is at least $`0.15\int\varphi^2`$ under their constraints.

**Method.** Divide $`S^+`$ into elements of lengths $`h_e\le\mathsf h`$, with $`s_1`$ and the two parameters of $`P_R`$ among the nodes. Let $`u\in H^1(S^+)`$ satisfy the constraints $`\int g_iu=0`$, let $`v`$ be its piecewise linear interpolant and $`r=u-v`$. Then $`r`$ vanishes at all nodes, so

```math
\int u'^2=\int v'^2+\int r'^2,\qquad\int r^2\le\frac{\mathsf h^2}{\pi^2}\int r'^2 .\tag{7.1}
```

Let $`V_I`$ and $`g_{i,I}`$ be the piecewise linear interpolants of $`V`$ and $`g_i`$ (elementwise, so jumps at nodes are allowed). The interpolation error is at most $`\frac{\mathsf h^2}8\sup|\cdot''|`$. From (1.2), $`|t_{0x}''|,|t_{0y}''|\le\frac{F_x}2+\kappa^2\le D_2`$ and $`|\kappa''|=\frac{F_x}2|\kappa t_{0x}|\le\max|\kappa|`$, with $`D_2=\max(1+4m,\frac h{C_H^2}+\frac4{C_H^2})`$. So $`|V_q-V_{q,I}|\le\delta_V:=\frac{3D_2\mathsf h^2}8`$ and $`|V_p-V_{p,I}|\le\delta_V:=\frac{D_2\mathsf h^2}8`$. Let $`\bar V\ge\sup|V|+\lambda`$, namely $`\mu+3+\lambda`$ for $`V_q`$ and $`1+\lambda`$ for $`V_p`$, and let $`\tau\gt 0`$. Then

```math
\int(V+\lambda)u^2\le\int(V_I+\lambda)v^2+(\bar V\tau+2\delta_V)\int v^2+\Big(\frac{\bar V}\tau+\bar V+2\delta_V\Big)\int r^2 .
```

For the constraints, $`0=\int g_iu=\int g_{i,I}v+e_i`$ with $`|e_i|\le\|g_i-g_{i,I}\|_{L^2}\|v\|+\|g_i\|_{L^2}\|r\|`$, so $`e_i^2\le2\mathsf a_i\|v\|^2+2\mathsf b_i\|r\|^2`$, where $`\mathsf a_i,\mathsf b_i`$ are upper bounds of the squared norms (squared supremum times the length of $`S^+`$). Adding $`0=\mathsf M\sum_i[(\int g_{i,I}v)^2-e_i^2]`$ with a penalty $`\mathsf M\gt 0`$, we get for the form $`\mathcal Q`$ of (VE), (VO) or (IO)

```math
\mathcal Q(u)-\lambda\int u^2\ \ge\ \mathcal F(v)+\Big[1-\frac{\mathsf h^2}{\pi^2}\Big(\frac{\bar V}\tau+\bar V+2\delta_V+2\mathsf M\sum\mathsf b_i\Big)\Big]\int r'^2,
```

```math
\mathcal F(v)=\int v'^2-\int(V_I+\lambda+\bar V\tau+2\delta_V+2\mathsf M\sum\mathsf a_i)v^2+(\text{term in }v_1^2)+\mathsf M\sum_i\Big(\int g_{i,I}v\Big)^2 .
```

We take $`\tau=2\mathsf h^2\bar V/\pi^2`$. The program checks that the bracket is nonnegative. The value $`v_1`$ is exact because $`s_1`$ is a node.

In (IE) the number $`d`$ equals $`\tilde d+e`$ with $`\tilde d=\int_{T^+}(t_{0x})_Iv`$ and $`e^2\le2\mathsf a\|v\|^2+2\mathsf b\|r\|^2`$. For $`\sigma=10^{-3}`$

```math
fv_1d+\tfrac{fk}2d^2\ge fv_1\tilde d+\tfrac{fk}2\tilde d^2-\tfrac\sigma2(fv_1+fk\tilde d)^2-\tfrac{e^2}{2\sigma}.
```

This uses $`\frac{fk}2e^2\ge0`$ and $`|e\,(fv_1+fk\tilde d)|\le\frac\sigma2(\cdot)^2+\frac{e^2}{2\sigma}`$. The first three terms are a quadratic form $`\alpha v_1^2+2\beta_1v_1\tilde d+\gamma_1\tilde d^2`$ with $`\alpha=-\frac\sigma2f^2`$, $`\beta_1=\frac12(f-\sigma f^2k)`$, $`\gamma_1=\frac12(fk-\sigma f^2k^2)\gt 0`$, which equals $`\gamma_1(\tilde d+\frac{\beta_1}{\gamma_1}v_1)^2+(\alpha-\frac{\beta_1^2}{\gamma_1})v_1^2`$. The terms $`\mathsf a/\sigma`$ and $`\mathsf b/\sigma`$ are added to the coefficients of $`\int v^2`$ and $`\int r^2`$.

So it remains to show that $`\mathcal F`$ is positive definite in the nodal values. All integrals of products of piecewise linear functions are exact polynomials in nodal values: on an element of length $`h_e`$, $`\int V_Iv^2=\frac{h_e}{12}[v_0^2(3V_0+V_1)+2v_0v_1(V_0+V_1)+v_1^2(V_0+3V_1)]`$ and $`\int g_Iv=\frac{h_e}6[v_0(2g_0+g_1)+v_1(g_0+2g_1)]`$. The matrix of $`\mathcal F`$ is $`\mathsf T+\mathsf L\mathsf W\mathsf L^{\!\top}`$, where $`\mathsf T`$ is tridiagonal, $`\mathsf L`$ has $`p`$ columns and $`\mathsf W\gt 0`$ is diagonal. Consider the bordered matrix

```math
\mathsf N=\begin{pmatrix}\mathsf T&\mathsf L\\\mathsf L^{\!\top}&-\mathsf W^{-1}\end{pmatrix}.
```

Block elimination of the lower right block shows that the inertia of $`\mathsf N`$ is that of $`\mathsf T+\mathsf L\mathsf W\mathsf L^{\!\top}`$ plus $`p`$ negative signs. Elimination in the natural order shows that the number of negative eigenvalues of $`\mathsf N`$ is the number of negative pivots, if no pivot vanishes. So $`\mathcal F`$ is positive definite if and only if exactly $`p`$ pivots are negative. The program computes all pivots in interval arithmetic and accepts only if no pivot interval contains zero and exactly $`p`$ of them are negative. The intervals contain the exact entries, so the conclusion holds for the exact matrix.

**Data.** Nodal values of $`t_{0x},t_{0y},\kappa`$ are the closed formulas of Section 1. The interior nodes are floating point numbers in the parameters $`u`$ or $`t`$, taken as exact. The numbers $`m,h,b`$ and the parameters of $`P_R`$ are enclosed by a verified change of sign of the defining function, and existence and uniqueness of the zeros are given by the problem and by Miura's Proposition 3.2. The program proves existence in the printed intervals and does not prove uniqueness. For $`P_R`$ the function is $`x_T(u(t))-x_H(t)`$, where $`u(t)`$ is defined by equal heights, $`y_H(t)=\frac{2C_H}h(d_h(t)-\sqrt{1-h/2})`$ and $`y_T(u)=-2\sqrt m\cos u-k`$. Lengths and abscissas are integrals of $`1/d_a`$ and $`d_a`$, since $`1-2a\sin^2=2d_a^2-1`$ and $`\cos2t=\frac2hd_h^2-(\frac2h-1)`$.

*Verified quadrature.* Let $`y(x)=(1-a\sin^2(c_0+x))^{\mp1/2}`$. On the complex disk $`|x|\le\frac14`$, $`|\sin^2(c_0+x)|\le\frac12(1+|\cos2(c_0+x)|)\le\frac12(1+\cosh\frac12)`$, so $`|a\sin^2|\le a_m:=\frac a2(1+\cosh\frac12)\lt 1`$ (checked, it needs $`a\lt 0.94`$). So $`|y|`$ is at most $`(1-a_m)^{-1/2}`$ or $`(1+a_m)^{1/2}`$ there. By Cauchy's estimate the Taylor coefficients satisfy $`|y_j|\le\sup|y|\,4^j`$. The integral over $`|x|\le w_0`$ is $`2\sum_{j\text{ even}\lt J}y_jw_0^{j+1}/(j+1)`$ with error at most $`2w_0\sup|y|\,(4w_0)^J/(1-4w_0)`$. The coefficients $`y_j`$ for the exponent $`-\frac12`$ follow from the recurrence of $`\mathsf gy'=-\frac12\mathsf g'y`$ with $`\mathsf g=1-\frac a2+\frac a2\cos(2c_0+2x)`$, and those for the exponent $`\frac12`$ from $`\mathsf g\cdot\mathsf g^{-1/2}`$.

**Result.** With 827 elements, $`\mathsf h\le0.0101`$ and $`\mathsf M=100`$ the program certifies the four constants of Propositions 7.1 and 7.2 (Claims 2 and 3). On $`S`$ this gives $`0.25`$ and $`0.15`$, the smaller constants. The margins are modest. Floating point values of the four lowest eigenvalues are about $`0.611`$ (VE), $`0.273`$ (VO), $`0.679`$ (IE) and $`0.160`$ (IO). Only positivity is used in the proof.

**Bounds of $`A`$ (Claim 4).** By evenness (Lemma 6.1, the odd part only adds a nonnegative term) $`A`$ is the infimum over even fields. For even $`\omega`$, $`Q_v=2\int_{S^+}(\dots)`$ and $`c=2v_1`$. So $`Q_v\ge A_-c^2`$ is equivalent to $`\int_{S^+}(\omega'^2-V_q\omega^2)-2A_-v_1^2\ge0`$. By (6.1) one may add the constraint $`\int\omega t_{0x}=0`$. The method above with $`\lambda=0`$, the extra term $`-2A_-v_1^2`$, 4131 elements and $`\mathsf M=4000`$ certifies $`A_-=0.935`$. For the upper bound the program takes one piecewise linear field $`v`$ with $`v_1=\frac12`$, corrects its three constraint integrals to zero in interval arithmetic, and bounds $`2\int_{S^+}(v'^2-V_qv^2)`$ from above with $`V_q\ge V_{q,I}-\delta_V`$. The result is below $`0.9368`$. $`J^*`$ is increasing in $`A`$, so $`J^*\in[5.108,5.112]`$, and with $`L\in[16.51830,16.51831]`$, $`L^2J^*\in[1393,1395]`$.

## 8. Independent numerical tests (not part of the proof)

- `verify.py`, Claim 5. The energy identity of Lemma 3.2, the coupling identity (6.2) and the bound of Lemma 6.2 are tested on random data. The explicit curves of Proposition 6.4 (with an overlap enlarged by the factor $`1+2\rho^{1/2}`$) have determinant 5, strand distance at least $`2\rho`$, and energy excess $`5.85\rho`$, $`5.34\rho`$, $`5.18\rho`$ at $`\rho=10^{-3},10^{-4},10^{-5}`$. With the opposite tilt the determinant is 3.
- `src/rod.py` minimizes the bending energy of a full discrete rod in space under the contact conditions, from random starts, without symmetry. The results are in `runs/`. At $`\rho=4\cdot10^{-3},10^{-3},2.5\cdot10^{-4},10^{-4}`$ it converges to states with energy excess about $`5.92\rho`$, $`5.50\rho`$, $`5.31\rho`$ and $`5.22\rho`$ to $`5.25\rho`$ (five meshes of 474 to 810 cells at the smallest radius). All values lie above $`J^*`$, and the difference from $`J^*`$ is between $`10.8\rho^{1/2}`$ and $`13.5\rho^{1/2}`$ in all nine runs, as expected for a next term of order $`\rho^{1/2}`$. The excess is measured from the discrete planar critical point on the same mesh. This matters: the sampled target does not close exactly on a mesh, and the force times this closure defect, divided by $`\rho`$, is up to about $`0.4`$ at $`\rho=10^{-4}`$. Relative to the energy $`E_0`$ of the sampled target the same runs give values from $`4.84`$ to $`5.23`$, some of them below the certified lower bound $`5.108`$ of $`J^*`$. That is an error of the discrete reference energy and no contradiction to Claim 4. Both crossings close to contact in each run. The contact force at each crossing is about $`0.182,0.088,0.043,0.028`$. The expansion of Section 6 predicts $`2\mathsf K|c_*|\rho^{1/2}`$, that is $`0.175,0.087,0.044,0.028`$.

## 9. What is known and what is new

The conjecture is Miura's. The difference strand with a disk obstacle and a winding class at a tangential contact appears in Clauvelin, Audoly and Neukirch (arXiv 0812.2881, Section 7.7.1) for open knots, and for a retained tangency in Reiter and von der Mosel (arXiv 2610.26823, Section 13), who state that the matching to the outer knot is not established there. Zhang and Cui (analysis with the problem) computed the forces, proved that contact pairs near all three double points are necessary, and studied the vertical form with fixed slopes at $`P_0`$, where opening one crossing gives a negative direction. New here: the exact energy identity with the overlap correction $`X`$, the coupling identity (6.2) between the tilt at $`P_0`$ and the crossing gaps with its sign for $`4_1`$, the coercivity bounds with free slopes, the value of the order-$`r`$ coefficient, and the proof that true local minimizers exist for every small $`r`$.
