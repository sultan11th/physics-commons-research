# No local H^2 theory for wall-touching gSQG patches when 1/6 < alpha <= 1/4

**Starting point.** Jeon and Zlatoš (arXiv:2509.01687, Section 1) state the answer without a theorem or a proof. They write:

> If we take $`\alpha\gt \frac{1}{6}`$ and $`\beta\in(\frac{3}{2},\frac{1}{1-2\alpha})`$ (so that the patch boundary can be $`H^{2}`$), the patch would have to experience instantaneous loss of $`H^{2}`$ regularity because $`{\beta(1-2\alpha)}\lt 1`$.

Their reason is the velocity profile $`C-cx_2^{1-2\alpha}`$ of the datum, that is, a statement at $`t=0`$. Such a profile of the tangential velocity is not by itself a proof, and nothing is said about solutions at positive times. This file proves that no solution with bounded $`H^2`$ norm exists on any time interval. Section 8 compares in detail.

## 0. Setting, notation, notion of solution

Points are $`x=(x_1,x_2)`$, $`z^\perp=(-z_2,z_1)`$, and $`\mathbb H=\{x_2\ge 0\}`$ is the closed half-plane. Throughout $`0\lt \alpha\lt 1/2`$ and

```math
s=1-2\alpha\in(0,1).
```

For $`\theta`$ on $`\mathbb H`$ let $`\tilde\theta`$ be its odd extension in $`x_2`$. The velocity is

```math
u(x,t)=c_*\int_{\mathbb R^2}\frac{(x-y)^\perp}{|x-y|^{2+2\alpha}}\,\tilde\theta(y,t)\,dy ,\qquad c_*\neq 0 .
```

**Data.** $`\theta_0=\sum_j\theta_j 1_{\Omega_j}`$ is a finite sum, $`\theta_j\ne0`$. Each $`\Omega_j`$ is the interior of a simple closed $`C^1`$ curve
$`\Gamma_j\subset\mathbb H`$, and the closed sets $`\overline{\Omega_j}`$ are pairwise disjoint.

**Norms.** For $`0\lt \gamma\le1`$ and a $`C^1`$ curve with unit tangent $`\mathbf T`$ as a function of arclength, $`[\Gamma]_\gamma`$ is the best constant
in $`|\mathbf T(\sigma)-\mathbf T(\sigma')|\le[\Gamma]_\gamma|\sigma-\sigma'|^\gamma`$. By Cauchy-Schwarz $`[\Gamma]_{1/2}\le\|\Gamma\|_{\dot H^2}`$,
the $`L^2`$ norm of the curvature.

**Solutions.** A $`C^{1,\gamma}`$ patch solution on $`[0,T]`$ with datum $`\theta_0`$ is $`\theta(t)=\sum_j\theta_j1_{\Omega_j(t)}`$, where
$`\Omega_j(t)`$ is the interior of a simple closed $`C^1`$ curve $`\Gamma_j(t)\subset\mathbb H`$, such that

- (S1) $`t\mapsto\Gamma_j(t)`$ is continuous for the Fréchet distance $`d_F`$ (uniform distance, minimised over parametrisations), $`\Gamma_j(0)=\Gamma_j`$,
- (S2) $`M:=\sup_{j,\,t\in[0,T]}[\Gamma_j(t)]_\gamma\lt \infty`$,
- (S3) $`\int_0^T\!\int_{\mathbb H}\theta\,(\varphi_t+u\cdot\nabla\varphi)\,dx\,dt+\int_{\mathbb H}\theta_0\,\varphi(\cdot,0)\,dx=0`$ for all
  $`\varphi\in C_c^\infty(\mathbb H\times[0,T))`$ (test functions need not vanish on the wall).

An $`H^2`$ patch solution is the same with $`\sup_{j,t}\|\Gamma_j(t)\|_{\dot H^2}\lt \infty`$ in (S2). It is a $`C^{1,1/2}`$ patch solution.
This is a weak notion, so nonexistence for it is a strong statement. Section 7 shows that the definitions in the literature are covered.

**Well-posedness.** Local well-posedness in $`H^2`$ contains at least this: for every datum with $`H^2`$ boundaries there are $`T\gt 0`$ and an $`H^2`$ patch
solution on $`[0,T]`$. We show that this existence part fails.

## 1. Results

**Theorem 1.** Let $`1/6\lt \alpha\le1/4`$. Then $`3/2\lt 1/s`$. Take any $`b`$ with $`3/2\lt b\lt 1/s`$, and one patch of any strength
$`\theta_1\ne0`$ whose boundary is a simple closed curve in $`\mathbb H`$ that equals $`x_2=|x_1|^b`$ near the origin, touches the wall only there, and is smooth
elsewhere. The boundary is in $`H^2`$, and for no $`T\gt 0`$ is there an $`H^2`$ patch solution on $`[0,T]`$ with this datum.
So the $`H^2`$ patch problem on the half-plane is locally well-posed for no $`\alpha\in(1/6,1/4]`$, and wall contact can destroy $`H^2`$ regularity at once.

**Theorem 2.** Let $`0\lt \alpha\lt 1/2`$ and $`2\alpha\le\gamma\le1`$. Consider a datum as in Section 0 with $`[\Gamma_j]_\gamma\lt \infty`$, where $`\Gamma_1`$ meets the wall at $`(x_0,0)`$. Near this
point $`\Gamma_1`$ is a graph $`x_2=h_0(x_1)\ge0`$. Put $`\epsilon=\operatorname{sign}(c_*\theta_1)`$. If

```math
\limsup_{r\to0+}\ r^{-1-1/s}\int_0^r h_0(x_0+\epsilon x)\,dx=\infty , \tag{1.1}
```

then for no $`T\gt 0`$ is there a $`C^{1,\gamma}`$ patch solution on $`[0,T]`$ with this datum.

Theorem 1 follows with $`\gamma=1/2`$. Indeed $`2\alpha\le 1/2`$ is $`\alpha\le1/4`$, and $`3/2\lt 1/s`$ is $`\alpha\gt 1/6`$. The function $`|x|^b`$ has second derivative
$`b(b-1)|x|^{b-2}\in L^2_{loc}`$ because $`b\gt 3/2`$. Finally $`\int_0^rx^b\,dx=r^{b+1}/(b+1)`$ and $`b\lt 1/s`$ give (1.1) for both signs.
For other $`\gamma`$ the same datum works with $`1+\gamma\lt b\lt 1/s`$. This range is nonempty when $`\gamma\lt 2\alpha/(1-2\alpha)`$.

**Corollary 3 (bad data are dense).** Let $`1/6\lt \alpha\le1/4`$. Take any datum with $`H^2`$ boundaries where at least one patch meets the wall. In every $`H^2`$ neighbourhood of it
there is a datum, with the same strengths, for which no $`H^2`$ patch solution exists on any $`[0,T]`$.

*Proof.* The contacting boundary is a graph $`h_0\ge0`$ near $`x_0`$. Replace $`h_0`$ by $`h_0+\varepsilon\chi(x-x_0)|x-x_0|^b`$ with $`3/2\lt b\lt 1/s`$ and a cut-off $`\chi`$ that is $`1`$ near $`0`$
and has small support. For small $`\varepsilon\gt 0`$ the curves stay simple, disjoint and in $`\mathbb H`$, and they converge in $`H^2`$ as $`\varepsilon\to0`$. The integral in
(1.1) is at least $`\varepsilon r^{b+1}/(b+1)`$ for small $`r`$. Theorem 2 applies. $`\square`$

**Reductions.** Suppose a solution exists. Its restriction to a shorter interval is a solution, so $`T`$ may be decreased. Translate so that $`x_0=0`$.
If $`c_*\theta_1\lt 0`$, replace $`\theta(x_1,x_2,t)`$ by $`-\theta(-x_1,x_2,t)`$. This is again a solution, because the reflection $`x_1\mapsto-x_1`$ maps $`z^\perp/|z|^{2+2\alpha}`$ to minus its
reflected field. It turns $`\epsilon=-1`$ into $`\epsilon=+1`$. Then rescale time by $`c_*\theta_1\gt 0`$ and divide $`\theta`$ by $`\theta_1`$. So we assume

```math
c_*=1,\quad\theta_1=1,\quad x_0=0,\quad\epsilon=1 .
```

**Idea.** Let $`h(x,t)`$ be the height of the boundary over the wall near the contact. Fluid on the interface lags behind the wall velocity at the contact point by
at least $`c\,h^s`$. In the frame of the contact point, fluid-free area therefore flows towards the contact from the right and cannot cross it. The area $`a(r,t)`$
between the contact and the distance $`r`$ satisfies $`a_t\ge c\,(a_r)^{1+s}-Lra_r`$, which forces $`a(0+,t)\gt 0`$ for $`t\gt 0`$ when $`h_0=|x|^b`$ with $`b\lt 1/s`$. But $`a(0,t)=0`$.

## 2. Local description of a solution

Let a $`C^{1,\gamma}`$ patch solution on $`[0,T]`$ be given, $`2\alpha\le\gamma\le1`$. Write $`k(z)=|z|^{-2\alpha}`$ and

```math
\psi(x,t)=-\frac1{2\alpha}\int_{\mathbb R^2}|x-y|^{-2\alpha}\tilde\theta(y,t)\,dy,\qquad u=(-\partial_2\psi,\partial_1\psi).
```

The gradient of the kernel is bounded by $`|z|^{-1-2\alpha}`$, which is locally integrable, so $`\psi(\cdot,t)\in C^1`$. By oddness $`\psi=0`$ and $`u_2=0`$ on the wall.

**Lemma 1.** After decreasing $`T`$ there are constants $`\rho,N,\Lambda,U`$ with $`N\ge1`$, $`9\rho\le1`$ and $`7N(6\rho)^\gamma\le1`$ such that the following holds for all $`t\in[0,T]`$.

- (a) In the box $`Q=[-4\rho,4\rho]\times[0,3\rho]`$ the curves $`\Gamma_j(t)`$ consist of one graph $`x_2=h(x_1,t)`$, $`|x_1|\le4\rho`$, with
  $`0\le h\le\rho`$, $`|h_x|\le1`$ and $`|h_x(x,t)-h_x(x',t)|\le N|x-x'|^\gamma`$. In $`Q`$ we have $`\theta=1`$ above the graph and $`\theta=0`$ below it.
- (b) $`t\mapsto h(\cdot,t)`$ is continuous into $`C^1([-4\rho,4\rho])`$.
- (c) $`u`$ is continuous on $`\mathbb H\times[0,T]`$ and $`|u|\le U`$.
- (d) For $`|x|\le2\rho`$ and $`0\le y\le\rho`$,

```math
u_1(x,y,t)=\frac1{2\alpha}\int_{-4\rho}^{4\rho}\big[((x'-x)^2+(y-h(x',t))^2)^{-\alpha}+((x'-x)^2+(y+h(x',t))^2)^{-\alpha}\big]dx'+u_1^{far},\tag{2.1}
```

```math
u_2(x,y,t)=\frac1{2\alpha}\int_{-4\rho}^{4\rho}h_x(x',t)\big[((x'-x)^2+(y-h(x',t))^2)^{-\alpha}-((x'-x)^2+(y+h(x',t))^2)^{-\alpha}\big]dx'+u_2^{far},\tag{2.2}
```

  where $`u^{far}(\cdot,t)`$ is Lipschitz with constant $`\Lambda`$ on $`[-2\rho,2\rho]\times[0,\rho]`$ and $`u_2^{far}(x,0,t)=0`$.

*Proof.* *Lengths.* There is $`\sigma_0=\sigma_0(M,\gamma)`$ such that an arc of $`\Gamma_j(t)`$ of length $`\sigma\le\sigma_0`$ has endpoints at distance at least $`\sigma/2`$ (take $`M\sigma_0^\gamma\le1/2`$).
Divide $`\Gamma_j(0)`$ into $`n`$ arcs of diameter at most $`\sigma_0/8`$. If $`d_F(\Gamma_j(t),\Gamma_j(0))\lt \sigma_0/16`$, then $`\Gamma_j(t)`$ is divided into $`n`$ arcs of diameter at most $`\sigma_0/4`$. None of them
can contain an arc of length $`\sigma_0`$, so $`\Gamma_j(t)`$ has length at most $`n\sigma_0`$. By (S1) this holds for all small $`t`$. We decrease $`T`$ accordingly.
Lengths $`\ell`$ are also bounded below. The integral of $`\mathbf T`$ over a closed curve is $`0`$, so for a given $`\mathbf T(0)`$ there is a point with $`\mathbf T\cdot\mathbf T(0)\le0`$, and then $`\sqrt2\le|\mathbf T-\mathbf T(0)|\le M\ell^\gamma`$.

*$`C^1`$ continuity.* Let $`t_n\to t`$. The constant speed parametrisations of $`\Gamma_j(t_n)`$ on $`\mathbb T=\mathbb R/\mathbb Z`$ are bounded in $`C^{1,\gamma}`$. By Arzelà-Ascoli every subsequence has a further
subsequence that converges in $`C^1(\mathbb T)`$ to a path with constant positive speed. By (S1) this path has Fréchet distance $`0`$ to $`\Gamma_j(t)`$, so it is a constant speed parametrisation of $`\Gamma_j(t)`$.
Hence, with suitable base points, the constant speed parametrisations of $`\Gamma_j(t_n)`$ converge in $`C^1(\mathbb T)`$ to one of $`\Gamma_j(t)`$.

*Graph.* Let $`N=\max(1,2^{1+\gamma/2}M)`$. Where a curve with $`[\Gamma]_\gamma\le M`$ is a graph with slope at most $`1`$, its slope $`h'=\mathbf T_2/\mathbf T_1`$ satisfies
$`|h'(x)-h'(x')|=|\mathbf T_2\mathbf T_1'-\mathbf T_2'\mathbf T_1|/(\mathbf T_1\mathbf T_1')\le2|\mathbf T-\mathbf T'|\le2M(\sqrt2|x-x'|)^\gamma\le N|x-x'|^\gamma`$.
The curve $`\Gamma_1`$ is $`C^1`$, lies in $`\mathbb H`$ and meets the wall at $`0`$, so its tangent there is horizontal. It is simple and the other curves have positive distance from $`0`$. So for small $`\rho`$ the curve
$`\Gamma_1`$ contains a graph $`h_0`$ over $`[-5\rho,5\rho]`$ with $`h_0(0)=h_0'(0)=0`$, and the rest of $`\Gamma_1`$ and the other curves do not meet $`Q`$. Choose $`\rho`$ also with $`9\rho\le1`$ and $`7N(6\rho)^\gamma\le1`$.
Then $`|h_0'|\le N(5\rho)^\gamma\le1/7`$ and $`h_0\le N(4\rho)^{1+\gamma}\le4\rho/7`$ on $`[-4\rho,4\rho]`$. By the $`C^1`$ continuity, for all small $`t`$ the corresponding arc of $`\Gamma_1(t)`$ is still a graph $`h(\cdot,t)`$ over an interval that contains
$`[-4\rho,4\rho]`$, with $`|h_x|\le1`$ and $`h\le\rho`$, and all other parts of the curves do not meet $`Q`$. Since the curves lie in $`\mathbb H`$, $`h\ge0`$. This gives the statements on $`h`$ in (a), and (b).

*Values of $`\theta`$.* The points just above and just below the graph lie on different sides of the Jordan curve $`\Gamma_1(t)`$. The open set $`\{(x_1,x_2): |x_1|\lt 4\rho,\ x_2\lt h(x_1,t)\}`$, where $`x_2\lt 0`$ is allowed, is connected, does not meet $`\Gamma_1(t)`$, and
contains points below the wall, which are outside. So $`\theta`$ has no contribution of $`\Omega_1(t)`$ below the graph, and the region above the graph in $`Q`$ is inside $`\Omega_1(t)`$. The box $`Q`$ does not meet $`\Gamma_j(t)`$ for $`j\ne1`$. At $`t=0`$ it meets the closure of $`\Omega_1`$, and it is connected,
so it is outside $`\Omega_j`$. The winding number of $`\Gamma_j(t)`$ around a fixed point of $`Q`$ does not change in $`t`$, so $`Q`$ stays outside $`\Omega_j(t)`$. This proves (a).

*Continuity of $`u`$.* If $`t_n\to t`$, the curves converge uniformly, so the symmetric difference of $`\Omega_j(t_n)`$ and $`\Omega_j(t)`$ lies in a shrinking neighbourhood of $`\Gamma_j(t)`$ (winding numbers agree outside), and $`\theta(t_n)\to\theta(t)`$ in $`L^1`$. For bounded $`f`$ and $`\varepsilon\in(0,1)`$,
$`\||z|^{-1-2\alpha}*f\|_\infty\le C\varepsilon^{1-2\alpha}\|f\|_\infty+\varepsilon^{-1-2\alpha}\|f\|_1`$. So $`u(\cdot,t_n)\to u(\cdot,t)`$ uniformly. For fixed $`t`$, $`u`$ is continuous in $`x`$ and bounded. This proves (c).

*Formulas.* The function $`\tilde\theta(\cdot,t)`$ has bounded variation, and as distributions $`u_1=\frac1{2\alpha}k*\partial_2\tilde\theta`$ and $`u_2=-\frac1{2\alpha}k*\partial_1\tilde\theta`$.
The derivatives of $`\tilde\theta`$ are measures on the curves and their reflections. In the open box and its reflection, $`\tilde\theta=1_{x_2\gt h}-1_{x_2\lt -h}`$, so
$`\partial_2\tilde\theta`$ is $`dx'`$ on the graph of $`h`$ plus $`dx'`$ on the graph of $`-h`$, and $`\partial_1\tilde\theta`$ is $`-h_x\,dx'`$ on the graph of $`h`$ plus $`h_x\,dx'`$ on the graph of $`-h`$.
This gives the integrals in (2.1) and (2.2). They are continuous in $`(x,y)`$ because $`((x'-x)^2+\cdot)^{-\alpha}\le|x'-x|^{-2\alpha}`$ is uniformly integrable. The remaining parts of the curves and of their reflections lie outside $`(-4\rho,4\rho)\times(-3\rho,3\rho)`$, so their distance from
$`[-2\rho,2\rho]\times[-\rho,\rho]`$ is at least $`2\rho`$. Their total length is bounded, so they give a field $`u^{far}`$ that is Lipschitz there with a constant $`\Lambda`$ independent of $`t`$.
The remaining pieces come in pairs of reflected pieces with opposite strengths, so $`u_2^{far}`$ is odd in $`y`$ and vanishes at $`y=0`$. Equality holds almost everywhere and both sides are continuous, so it holds everywhere. $`\square`$

**Lemma 2 (evolution of the height).** Let $`F(x,t)=\int_0^{h(x,t)}u_1(x,y,t)\,dy`$. On $`(-4\rho,4\rho)\times[0,T)`$ the function $`h`$ is $`C^1`$ and

```math
h_t=-\partial_xF=u_2(x,h,t)-u_1(x,h,t)\,h_x. \tag{2.3}
```

The function $`G(x,t)=\int_0^xh(x',t)\,dx'-\int_0^tF(0,\tau)\,d\tau`$ is $`C^1`$ with $`G_x=h`$ and $`G_t=-F`$.

*Proof.* Since $`u_1=-\partial_2\psi`$ and $`\psi(x,0,t)=0`$, we have $`F(x,t)=-\psi(x,h(x,t),t)`$. So $`F`$ is $`C^1`$ in $`x`$ with $`\partial_xF=-(\partial_1\psi+\partial_2\psi\,h_x)=-u_2+u_1h_x`$ at $`(x,h)`$.
By Lemma 1 both $`F`$ and $`\partial_xF`$ are continuous in $`(x,t)`$.
Let $`\phi\in C_c^\infty((-4\rho,4\rho)\times[0,T))`$ and let $`\chi(y)`$ be smooth, $`\chi=1`$ for $`y\le\frac32\rho`$ and $`\chi=0`$ for $`y\ge\frac52\rho`$. Use $`\varphi=\phi(x_1,t)\chi(x_2)`$ in (S3). On the support of $`\varphi`$, $`\theta=1-1_{x_2\lt h}`$.
The constant $`1`$ contributes nothing: $`\int_0^T\varphi_t\,dt=-\varphi(\cdot,0)`$, and $`\int_{\mathbb H}u\cdot\nabla\varphi\,dx=0`$ because $`u=\nabla^\perp\psi`$ is divergence free with $`u_2=0`$ on the wall. So (S3) gives

```math
\int_0^T\!\!\int_{x_2\lt h}(\varphi_t+u\cdot\nabla\varphi)\,dx\,dt+\int_{x_2\lt h_0}\varphi(x,0)\,dx=0 .
```

For $`x_2\lt h\le\rho`$ we have $`\chi=1`$ and $`\chi'=0`$. Hence $`\int_0^T\!\int(h\phi_t+F\phi_x)\,dx\,dt+\int h_0\phi(x,0)\,dx=0`$. This says $`h_t=-\partial_xF`$ as distributions, with initial value $`h_0`$.
The right side is continuous and $`h`$ is continuous, so $`h(x,t)=h_0(x)-\int_0^t\partial_xF(x,\tau)\,d\tau`$. Together with the continuity of $`h_x`$ this gives $`h\in C^1`$ and (2.3). Finally $`G_t=\int_0^xh_t\,dx'-F(0,t)=-F(x,t)`$. $`\square`$

## 3. Normal velocity on the interface

**Lemma 3.** There is $`C_1`$ such that for all $`|x|\le2\rho`$ and $`t\in[0,T)`$, with $`h=h(x,t)`$ and $`p=h_x(x,t)`$,

```math
|u_2(x,h,t)|\le C_1\big(|p|\,h^s+h\big).
```

*Proof.* If $`h=0`$ then $`x`$ is a minimum of $`h(\cdot,t)`$ and both sides are $`0`$. Let $`0\lt h\le\rho`$. Write $`x'=x+r`$, $`|r|\le6\rho\lt 1`$ and $`g=h(x+r,t)`$. Then
$`|h_x(x+r)|\le|p|+N|r|^\gamma`$ and $`0\le g\le h+|p||r|+N|r|^{1+\gamma}`$.
Put $`A=r^2+(h-g)^2`$ and $`B=r^2+(h+g)^2=A+4hg`$. The bracket in (2.2) is $`0\le A^{-\alpha}-B^{-\alpha}\le\min(|r|^{-2\alpha},\,4\alpha hg|r|^{-2-2\alpha})`$, by the mean value theorem and $`A\ge r^2`$.

*Part $`|r|\lt h`$.* It contributes at most $`\frac1\alpha\int_0^h(|p|+Nr^\gamma)r^{-2\alpha}dr=\frac1\alpha\big(\frac{|p|h^s}{s}+\frac{Nh^{\gamma+s}}{\gamma+s}\big)\le\frac{|p|h^s}{\alpha s}+\frac N\alpha h`$,
since $`\gamma+s\ge1`$ (this is $`\gamma\ge2\alpha`$) and $`h\le1`$.

*Part $`h\lt |r|\lt 6\rho`$.* It contributes at most $`4h\int_h^{1}(|p|+Nr^\gamma)(h+|p|r+Nr^{1+\gamma})r^{-2-2\alpha}dr`$. Expand the product.

- $`4h\cdot|p|h\int_h^\infty r^{-2-2\alpha}dr\le\frac4{1+2\alpha}|p|h^s`$.
- $`4h\,p^2\int_h^\infty r^{-1-2\alpha}dr=\frac{2}{\alpha}p^2h^s\le\frac2\alpha|p|h^s`$.
- $`4h\cdot2N|p|\int_h^1r^{\gamma-1-2\alpha}dr\le8N|p|h\log(1/h)\le\frac{8N}{2\alpha e}|p|h^s`$, because $`\gamma\ge2\alpha`$ and $`h^{1-s}\log(1/h)\le\frac1{e(1-s)}`$.
- $`4h\cdot Nh\int_h^1r^{\gamma-2-2\alpha}dr\le4Nh^2\int_h^\infty r^{-2}dr=4Nh`$.
- $`4h\,N^2\int_0^1r^{2\gamma-1-2\alpha}dr=\frac{4N^2}{2\gamma-2\alpha}h`$, because $`\gamma\ge2\alpha\gt \alpha`$.

*Far part.* $`|u_2^{far}(x,h)|\le\Lambda h`$. Add all terms. The constant is

```math
C_1=\max\Big\{\frac1{\alpha s}+\frac4{1+2\alpha}+\frac2\alpha+\frac{4N}{\alpha e},\ \frac N\alpha+4N+\frac{2N^2}{\gamma-\alpha}+\Lambda\Big\}.\qquad\square
```

## 4. The contact point can be followed exactly

Decrease $`T`$ once more so that $`T(U+1)\le\rho`$, and replace $`T`$ by a slightly smaller number so that (2.3) holds on the closed interval $`[0,T]`$.

**Lemma 4.** There is $`q\in C^1([0,T])`$ with $`q(0)=0`$, $`|q|\le\rho`$ and, for all $`t\in[0,T]`$,

```math
h(q(t),t)=0,\qquad q'(t)=u_1(q(t),0,t).
```

*Proof.* **Step 1.** *For every $`\eta\in(0,1]`$ there is $`\delta\gt 0`$ such that, whenever $`t_0\in[0,T)`$, $`|q_0|\le\rho`$ and $`h(q_0,t_0)=0`$, the function $`h(\cdot,t)`$ has for each $`t\in[t_0,t_0+\delta]\cap[0,T]`$ a zero in*

```math
I(t)=[\,q_0+(V-\eta)(t-t_0),\ q_0+(V+\eta)(t-t_0)\,],\qquad V=u_1(q_0,0,t_0).
```

By uniform continuity of $`u_1`$ and $`h`$ on compact sets we can choose $`\delta`$, depending only on $`\eta`$, with $`\delta(U+1)\le\rho`$ and, for all $`t\in[t_0,t_0+\delta]`$ and $`x\in I(t)`$,

```math
|u_1(x,h(x,t),t)-V|\le\eta/2,\qquad C_1h(x,t)^s\le\eta/2. \tag{4.1}
```

Note $`I(t)\subset[-2\rho,2\rho]`$. Let $`m(t)=\min_{I(t)}h(\cdot,t)`$. It is continuous and $`m(t_0)=h(q_0,t_0)=0`$. Fix $`t\gt t_0`$, let $`x_*=q_0+(V+\xi\eta)(t-t_0)`$ with $`|\xi|\le1`$ be a minimiser, and put $`p=h_x(x_*,t)`$.
The point $`x(\sigma)=q_0+(V+\xi\eta)(\sigma-t_0)`$ lies in $`I(\sigma)`$, so $`m(\sigma)\le h(x(\sigma),\sigma)`$ for $`\sigma\gt t`$, with equality at $`\sigma=t`$. By (2.3) the upper right Dini derivative satisfies

```math
D^+m(t)\le h_t+(V+\xi\eta)h_x=u_2+(V+\xi\eta-u_1)\,p\quad\text{at }(x_*,h(x_*,t)).
```

- If $`|\xi|\lt 1`$, then $`p=0`$.
- If $`\xi=1`$, the minimum is at the right endpoint, so $`p\le0`$. By (4.1) $`V+\eta-u_1\ge\eta/2`$. So the last term is at most $`-\frac\eta2|p|`$.
- If $`\xi=-1`$, then $`p\ge0`$ and $`V-\eta-u_1\le-\eta/2`$. So the last term is again at most $`-\frac\eta2|p|`$.

With Lemma 3 and (4.1), in all cases $`D^+m\le C_1m+(C_1m^s-\frac\eta2)|p|\le C_1m`$. So $`e^{-C_1t}m(t)`$ is nonincreasing for $`t\gt t_0`$. It is continuous, nonnegative and $`0`$ at $`t_0`$. Hence $`m=0`$.

**Step 2.** For $`n\ge1`$ take $`\eta=1/n`$, the $`\delta`$ of Step 1, and a partition $`0=t_0\lt t_1\lt \dots\lt t_J=T`$ with steps at most $`\min(\delta,1/n)`$. Start from $`q_0=0`$, where $`h(0,0)=0`$. Given a zero $`q_i`$ at time $`t_i`$, Step 1 gives a zero $`q_{i+1}`$ at time $`t_{i+1}`$ with
$`|q_{i+1}-q_i-u_1(q_i,0,t_i)(t_{i+1}-t_i)|\le\frac1n(t_{i+1}-t_i)`$. Then $`|q_{i+1}-q_i|\le(U+1)(t_{i+1}-t_i)`$, so $`|q_i|\le(U+1)T\le\rho`$ and the construction continues up to $`T`$.
Let $`q^{(n)}`$ be the piecewise linear interpolation. These functions are Lipschitz with constant $`U+1`$, so a subsequence converges uniformly to some $`q`$ with $`|q|\le\rho`$. Since $`h(q^{(n)}(t_i),t_i)=0`$ at all partition points, and the steps tend to $`0`$, continuity of $`h`$ gives $`h(q(t),t)=0`$.
The slope of $`q^{(n)}`$ on $`(t_i,t_{i+1})`$ differs from $`u_1(q_i,0,t_i)`$ by at most $`1/n`$, so uniform continuity of $`u_1`$ gives $`q(t)=\int_0^tu_1(q(\tau),0,\tau)\,d\tau`$. $`\square`$

*Remark.* Following one given wall trajectory would not work directly. The wall velocity need not be Lipschitz at a contact, so trajectories may not be unique. The proof selects a trajectory that stays in the contact set.

## 5. The interface lags behind the contact point

**Lemma 5.** Let $`c_0=2\int_0^1\big(r^{-2\alpha}-(r^2+\frac14)^{-\alpha}\big)dr\gt 0`$ and $`c=c_0/(2\alpha)`$. There is $`L`$ such that for all $`t\in[0,T]`$, every zero $`q`$ of $`h(\cdot,t)`$ with $`|q|\le\rho`$, every $`x=q+d`$ with $`0\lt |d|\le\rho`$, and every $`0\le y\le h:=h(x,t)`$ with $`h\gt 0`$,

```math
u_1(q,0,t)-u_1(x,y,t)\ge c\,h^s-L|d| .
```

*Proof.* We omit $`t`$ and take $`d\gt 0`$. The case $`d\lt 0`$ is the same after a reflection, because (2.1) is symmetric. Since $`q`$ is a minimum, $`h_x(q)=0`$, so for $`|x'|\le4\rho`$

```math
h(x')=\Big|\int_q^{x'}h_x\Big|\le\frac{N}{1+\gamma}|x'-q|^{1+\gamma}\le N|x'-q|^{1+\gamma}. \tag{5.1}
```

Only the last, weaker bound is used below. This costs nothing but the size of $`L`$.
In particular $`h\le Nd^{1+\gamma}\le d/7`$ and $`|h_x(x)|\le Nd^\gamma\le1/7`$. For $`x'\in[-4\rho,4\rho]`$ write $`r=x'-x`$, $`g=h(x')`$, and define

```math
p=2|r|^{-2\alpha}-(r^2+(y-g)^2)^{-\alpha}-(r^2+(y+g)^2)^{-\alpha}\ \ge0,\qquad f(a)=2a^{-2\alpha}-2(a^2+g^2)^{-\alpha}\ge0\ (a\gt 0).
```

Let $`W(x)=2\int_{-4\rho}^{4\rho}|x'-x|^{-2\alpha}dx'`$. By (2.1)

```math
2\alpha\big(u_1(q,0)-u_1(x,y)\big)=W(q)-W(x)+\int p\,dx'-\int f(|x'-q|)\,dx'+2\alpha\big(u_1^{far}(q,0)-u_1^{far}(x,y)\big). \tag{5.2}
```

*(i) The term $`W`$.* $`W'(x)=2(4\rho+x)^{-2\alpha}-2(4\rho-x)^{-2\alpha}`$, so $`|W'|\le2(2\rho)^{-2\alpha}=:L_1`$ for $`|x|\le2\rho`$, and $`|W(q)-W(x)|\le L_1d`$.

*(ii) $`f`$ near $`q`$.* By the mean value theorem $`f(a)\le2\alpha g^2a^{-2-2\alpha}`$. If $`|r|\lt 2d`$ then $`a=|x'-q|\lt 3d\le1`$, and (5.1) gives $`f(a)\le2\alpha N^2a^{2\gamma-2\alpha}`$. So
$`\int_{|r|\lt 2d}f(|x'-q|)dx'\le4\alpha N^2(3d)^{1+2\gamma-2\alpha}\le L_2d`$ with $`L_2=12\alpha N^2(9\rho)^{2\gamma-2\alpha}`$.

*(iii) $`f`$ away from $`q`$.* Let $`|r|\ge2d`$. Then $`|x'-q|`$ lies between $`|r|/2`$ and $`3|r|/2`$, and $`\big||x'-q|-|r|\big|\le d`$. For fixed $`g`$,
$`|f'(a)|=4\alpha a\,[a^{-2\alpha-2}-(a^2+g^2)^{-\alpha-1}]\le4\alpha(\alpha+1)g^2a^{-3-2\alpha}`$. With $`a\ge|r|/2`$ and $`g\le N(3|r|/2)^{1+\gamma}`$,

```math
|f(|x'-q|)-f(|r|)|\le4\alpha(\alpha+1)N^2(\tfrac32)^{2+2\gamma}2^{3+2\alpha}\,d\,|r|^{2\gamma-1-2\alpha}.
```

Since $`\gamma\gt \alpha`$ this is integrable on $`|r|\le6\rho`$, and the integral is at most $`L_3d`$ with
$`L_3=4\alpha(\alpha+1)N^2(\frac32)^{2+2\gamma}2^{3+2\alpha}\,\frac{2(6\rho)^{2\gamma-2\alpha}}{2\gamma-2\alpha}`$.

*(iv) $`p\ge f(|r|)`$ for $`|r|\ge2d`$.* Let $`\Phi(\xi)=(r^2+\xi^2)^{-\alpha}`$. Then $`p-f(|r|)=2\Phi(g)-\Phi(g-y)-\Phi(g+y)`$. We have $`\Phi''(\xi)=2\alpha(r^2+\xi^2)^{-\alpha-2}\big((1+2\alpha)\xi^2-r^2\big)`$, which is $`\le0`$ when $`2\xi^2\le r^2`$.
By (5.1), $`d\le|r|/2`$, $`0\le y\le h\le Nd^{1+\gamma}`$ and $`|r|\le6\rho`$,

```math
g+y\le N|r|^{1+\gamma}\big((\tfrac32)^{1+\gamma}+(\tfrac12)^{1+\gamma}\big)\le3N(6\rho)^\gamma|r|\le\tfrac37|r|,\qquad 2(\tfrac37)^2\lt 1.
```

So $`\Phi`$ is concave on $`[-(g+y),g+y]`$, which contains $`g`$, $`g-y`$ and $`g+y`$. Hence $`p-f(|r|)\ge0`$.

*(v) The main term.* Let $`|r|\lt h`$. This set lies in $`|r|\lt 2d`$ and in the window, because $`h\le d/7`$ and $`h\le\rho`$. There $`|g-h|\le|h_x(x)||r|+N|r|^{1+\gamma}\le h(Nd^\gamma+Nh^\gamma)\le\frac27h`$, so $`g\ge h/2`$. Drop the nonnegative difference $`|r|^{-2\alpha}-(r^2+(y-g)^2)^{-\alpha}`$:

```math
p\ge|r|^{-2\alpha}-(r^2+(y+g)^2)^{-\alpha}\ge|r|^{-2\alpha}-(r^2+h^2/4)^{-\alpha}.
```

The integral over $`|r|\lt h`$ is $`c_0h^{1-2\alpha}=c_0h^s`$.

*Sum.* Split $`\int p-\int f(|x'-q|)`$ at $`|r|=2d`$. Inside, use (v), $`p\ge0`$ and (ii). Outside, use (iv) and (iii). This gives $`\int p-\int f(|x'-q|)\ge c_0h^s-(L_2+L_3)d`$. The far term in (5.2) is at least $`-2\alpha\Lambda(d+y)\ge-4\alpha\Lambda d`$. So the claim holds with $`L=\frac{L_1+L_2+L_3}{2\alpha}+2\Lambda`$. $`\square`$

## 6. Comparison and contradiction

**Lemma 6.** Let $`q`$ be as in Lemma 4 and $`a(r,t)=\int_0^rh(q(t)+x,t)\,dx`$ for $`0\le r\le\rho`$, $`t\in[0,T]`$. Then $`a\in C^1`$, $`a(0,t)=0`$, $`a_r=h(q(t)+r,t)\ge0`$ and

```math
a_t\ge c\,(a_r)^{1+s}-L\,r\,a_r .
```

*Proof.* $`a(r,t)=G(q(t)+r,t)-G(q(t),t)`$ with $`G`$ of Lemma 2. Since $`h=0`$ and $`F=0`$ at $`(q(t),t)`$, the derivative of $`G(q(t),t)`$ is $`h\,q'-F=0`$. With $`q'=u_1(q,0,t)`$ and $`x=q(t)+r`$,

```math
a_t=q'\,h(x,t)-F(x,t)=\int_0^{h(x,t)}\big(u_1(q,0,t)-u_1(x,y,t)\big)dy .
```

If $`h(x,t)=0`$ this is $`0`$ and the claim holds. Otherwise insert Lemma 5. $`\square`$

**Conclusion (proof of Theorem 2).** Let $`K=\frac{s}{1+s}\big(c(1+s)\big)^{-1/s}`$. For $`B\ge0`$ elementary calculus gives

```math
\min_{v\ge0}\big(c\,v^{1+s}-Bv\big)=-K\,B^{1+1/s},\qquad\text{attained at }v=\Big(\frac{B}{c(1+s)}\Big)^{1/s}. \tag{6.1}
```

Fix $`t=T`$. Let $`0\lt r_0\le\rho`$ and $`r(\tau)=r_0(1-\tau/t)`$, $`\phi(\tau)=a(r(\tau),\tau)`$ for $`0\le\tau\le t`$. By Lemma 6 and (6.1)

```math
\phi'(\tau)=a_t-\frac{r_0}ta_r\ge c\,(a_r)^{1+s}-\Big(Lr_0+\frac{r_0}t\Big)a_r\ge-K\Big(L+\frac1t\Big)^{1+1/s}r_0^{1+1/s}.
```

Integrate over $`[0,t]`$ and use $`\phi(t)=a(0,t)=0`$ and $`\phi(0)=\int_0^{r_0}h_0(x)\,dx`$:

```math
\int_0^{r_0}h_0(x)\,dx\ \le\ t\,K\Big(L+\frac1t\Big)^{1+1/s}\,r_0^{1+1/s}\qquad\text{for all }0\lt r_0\le\rho. \tag{6.2}
```

The constants do not depend on $`r_0`$. This contradicts (1.1). $`\square`$

For $`h_0=|x|^b`$, (6.2) reads $`r_0^{b}\le C\,r_0^{1/s}`$ for all small $`r_0`$, which is false for $`b\lt 1/s`$. This proves Theorem 1.

**Where the hypotheses enter.** $`\alpha\gt 1/6`$ is used only to have room for $`3/2\lt b\lt 1/s`$. At $`\alpha=1/6`$ we have $`1/s=3/2`$, and the argument gives nothing. $`\alpha\le1/4`$ is used in Lemma 3 through $`\gamma=1/2\ge2\alpha`$. At $`\alpha=1/4`$ all steps hold,
the logarithm in Lemma 3 is absorbed by $`h^{1-s}`$. The bound in (S2) enters through $`N`$.

## 7. The definitions in the literature are covered

**Proposition 7.** Let curves satisfy (S1), (S2) and, for all $`j`$ and $`t`$ (one-sided at the ends),

```math
d_F\big(\Gamma_j(t+\delta),X^\delta_{u(t)}[\Gamma_j(t)]\big)=o(\delta)\quad(\delta\to0),\qquad X_v^\delta[\Gamma]=\{z+\delta v(z):z\in\Gamma\}. \tag{7.1}
```

Then (S3) holds. So $`H^2`$ patch solutions in the sense of Jeon and Zlatoš (arXiv:2509.01687, Definition 1.5), restricted to patches in the half-plane and their odd reflections, are $`H^2`$ patch solutions here.

*Proof.* It is enough to show, for $`f\in C_c^\infty(\mathbb R^2)`$, that $`J(t)=\int_{\Omega_j(t)}f\,dx`$ has derivative $`\int_{\Omega_j(t)}u\cdot\nabla f\,dx`$. This derivative is continuous in $`t`$, and then (S3) follows for time dependent test functions by the product rule and integration in $`t`$.
Fix $`t`$ and $`\varepsilon\gt 0`$. Choose $`w\in C_c^\infty(\mathbb R^2)^2`$ with $`|w-u(\cdot,t)|\le\varepsilon`$ on $`\Gamma=\Gamma_j(t)`$. For small $`|\delta|`$ the map $`Y=\mathrm{id}+\delta w`$ is a diffeomorphism of the plane, and $`\Gamma_j(t+\delta)`$ has Fréchet distance less than $`2\varepsilon|\delta|`$ from $`Y(\Gamma)`$.
A point at distance at least $`2\varepsilon|\delta|`$ from $`Y(\Gamma)`$ has the same winding number with respect to both curves, by the straight homotopy. So $`\Omega_j(t+\delta)`$ and $`Y(\Omega_j(t))`$ differ only in the $`2\varepsilon|\delta|`$-neighbourhood of $`Y(\Gamma)`$, whose area is at most $`C\varepsilon|\delta|`$ because $`\Gamma`$ has finite length.
By the change of variables $`\int_{Y(\Omega_j(t))}f=\int_{\Omega_j(t)}f+\delta\int_{\Omega_j(t)}\operatorname{div}(fw)+O(\delta^2)`$, and $`\int_{\Omega_j(t)}\operatorname{div}(fw)=\oint_\Gamma f\,w\cdot n`$ differs from $`\oint_\Gamma f\,u\cdot n=\int_{\Omega_j(t)}u\cdot\nabla f`$ by at most $`C\varepsilon`$ ($`u`$ is divergence free).
So the upper and lower derivatives of $`J`$ at $`t`$ are within $`C\varepsilon`$ of the claimed value, with $`C`$ independent of $`\varepsilon`$. Let $`\varepsilon\to0`$. $`\square`$

**Lemma 8 (Hausdorff continuity is enough).** Let $`\Gamma`$ and $`\Gamma_n`$ be simple closed $`C^1`$ curves with $`[\Gamma_n]_\gamma\le M`$ and $`\Gamma_n\to\Gamma`$ in the Hausdorff distance $`d_H`$. Then $`d_F(\Gamma_n,\Gamma)\to0`$ (up to orientation). So continuity in $`d_H`$ and (S2) imply (S1).

*Proof.* *Coordinates.* Let $`\Gamma`$ also denote a constant speed parametrisation on $`\mathbb T`$. Choose a smooth vector field $`\nu`$ that is so close to the unit normal on $`\Gamma`$ that it is transverse to $`\Gamma`$. By compactness and the inverse function theorem there is $`\kappa\gt 0`$ such that $`\Psi(\vartheta,\lambda)=\Gamma(\vartheta)+\lambda\,\nu(\Gamma(\vartheta))`$ is a $`C^1`$ diffeomorphism from a neighbourhood of $`\mathbb T\times[-\kappa,\kappa]`$ onto a neighbourhood of $`\Gamma`$.
For large $`n`$ the curve $`\Gamma_n`$ lies in $`\Psi(\{|\lambda|\le\varepsilon_n\})`$ with $`\varepsilon_n\to0`$. Write $`\Gamma_n`$ with arclength $`\sigma\in\mathbb R`$, extended periodically, as $`\Psi(\vartheta_n(\sigma),\lambda_n(\sigma))`$, where $`\vartheta_n`$ is lifted to $`\mathbb R`$.
The vector $`(\vartheta_n',\lambda_n')`$ is $`D\Psi^{-1}`$ applied to the unit tangent. So $`|(\vartheta_n',\lambda_n')|\ge m`$ for some $`m\gt 0`$, and these derivatives have a modulus of continuity $`\omega`$, with $`m`$ and $`\omega`$ independent of $`n`$.

*$`\lambda_n'\to0`$ uniformly.* Suppose $`|\lambda_n'(\sigma_1)|\ge\beta\gt 0`$. Choose $`\tau\gt 0`$ with $`\omega(\tau)\le\beta/2`$. Then $`\lambda_n'`$ keeps its sign and $`|\lambda_n'|\ge\beta/2`$ on $`[\sigma_1,\sigma_1+\tau]`$, so $`\beta\tau/2\le2\varepsilon_n`$. This fails for large $`n`$.

*One turn.* So $`|\vartheta_n'|\ge m/2`$ for large $`n`$, and $`\vartheta_n'`$ has a constant sign, say positive. Over one period of $`\Gamma_n`$ the lift $`\vartheta_n`$ grows by an integer $`k\ge1`$. Therefore $`\lambda_n=\ell_n(\vartheta_n)`$ with a continuous function $`\ell_n`$ on $`\mathbb R`$ of period $`k`$.
Suppose $`k\ge2`$. Since $`\Gamma_n`$ is simple, $`\ell_n(\vartheta+1)\ne\ell_n(\vartheta)`$ for all $`\vartheta`$. By continuity $`\ell_n(\vartheta+1)-\ell_n(\vartheta)`$ has a constant sign. But $`\sum_{i=0}^{k-1}\big(\ell_n(\vartheta+i+1)-\ell_n(\vartheta+i)\big)=\ell_n(\vartheta+k)-\ell_n(\vartheta)=0`$, a contradiction. So $`k=1`$.

*Conclusion.* $`\Gamma_n`$ is parametrised by $`\vartheta\in\mathbb T\mapsto\Psi(\vartheta,\ell_n(\vartheta))`$ with $`|\ell_n|\le\varepsilon_n`$, so $`d_F(\Gamma_n,\Gamma)\le\varepsilon_n\sup|\nu|\to0`$. For (S1) apply this to $`\Gamma_n=\Gamma_j(t_n)`$, $`\Gamma=\Gamma_j(t)`$, $`t_n\to t`$. $`\square`$

*Kiselev, Yao and Zlatoš* (arXiv:1508.07611, Definition 1.2) use the Hausdorff distance, both for the continuity in time and in the analogue of (7.1). Their Remark 3 after that definition states, with a proof at the end of their introduction, that $`C^1`$ patch solutions satisfy $`\frac{d}{dt}\int\theta f=\int\theta\,u\cdot\nabla f`$ for $`f\in C^1`$ of the closed half-plane. This gives (S3). Lemma 8 gives (S1). So their patch solutions with bounded $`H^2`$ norm are $`H^2`$ patch solutions here.

**Proposition 9 (contour equations).** Let $`z_j\in C([0,T],H^2(\mathbb T))`$ parametrise simple closed curves $`\Gamma_j(t)\subset\mathbb H`$ with $`|\partial_\xi z_j|\gt 0`$, and suppose that, with continuous real functions $`\mu_j`$ on $`\mathbb T\times[0,T]`$,

```math
\partial_tz_j(\xi,t)=u(z_j(\xi,t),t)+\mu_j(\xi,t)\,\partial_\xi z_j(\xi,t). \tag{7.2}
```

Then (S1), (S2) with $`\gamma=1/2`$, and (7.1) hold. By Proposition 7, (S3) holds and $`\theta`$ is an $`H^2`$ patch solution.

*Proof.* $`H^2(\mathbb T)\subset C^1(\mathbb T)`$ and $`|\partial_\xi z_j|`$ is bounded below on $`\mathbb T\times[0,T]`$ by compactness. This gives (S1) and a bound for the $`L^2`$ norm of the curvature, so (S2). The right side of (7.2) is continuous on $`\mathbb T\times[0,T]`$, by the proof of Lemma 1(c).
Fix $`j`$ and $`t`$ and drop them. Uniformly in $`\xi`$, $`z(\xi,t+\delta)=z(\xi)+\delta u(z(\xi))+\delta\mu(\xi)\partial_\xi z(\xi)+o(\delta)`$. Let $`\varepsilon\gt 0`$ and let $`\tilde\mu`$ be smooth with $`|\mu-\tilde\mu|\le\varepsilon`$. For small $`|\delta|`$ the map $`\zeta(\xi)=\xi+\delta\tilde\mu(\xi)`$ is an increasing homeomorphism of $`\mathbb T`$.
Since $`z\in C^1(\mathbb T)`$ and $`u\circ z`$ is uniformly continuous, $`z(\zeta(\xi))+\delta u(z(\zeta(\xi)))=z(\xi)+\delta\tilde\mu(\xi)\partial_\xi z(\xi)+\delta u(z(\xi))+o(\delta)`$ uniformly. The left side is a parametrisation of $`X^\delta_{u(t)}[\Gamma(t)]`$.
So $`d_F(\Gamma(t+\delta),X^\delta_{u(t)}[\Gamma(t)])\le\varepsilon|\delta|\sup|\partial_\xi z|+o(\delta)`$. Let first $`\delta\to0`$ and then $`\varepsilon\to0`$. $`\square`$

*Gancedo and Patel* (arXiv:1811.00530, Theorem 1) ask for patch solutions with $`\partial D_j\in C([0,T],H^2)`$. They understand a patch as a weak solution of the transport equation (their Section 1), which is (S3). If one prefers their contour equation (11), it is of the form (7.2) for short times. Its right side is the contour integral for $`u`$ plus $`\mu_k\,\partial_\xi z_k`$, where $`\mu_k`$ is a linear combination of the integrals
$`\int_{\mathbb T}|z_k(\xi)-z_j(\eta)|^{-2\alpha}d\eta`$ and $`\int_{\mathbb T}|z_k(\xi)-\bar z_j(\eta)|^{-2\alpha}d\eta`$, with $`\bar z`$ the reflection of $`z`$ in the wall.
For $`j=k`$ we have $`|z_k(\xi)-\bar z_k(\eta)|\ge|z_k(\xi)-z_k(\eta)|\ge\kappa'|\xi-\eta|`$ (distance in $`\mathbb T`$) with $`\kappa'\gt 0`$ uniform in $`t`$, since the curves are simple, $`|\partial_\xi z_k|\gt 0`$ and $`t\mapsto z_k`$ is continuous into $`C^1`$. For $`j\ne k`$ the curves have positive distance for short times, and so do $`z_k`$ and $`\bar z_j`$. Since $`2\alpha\lt 1`$, the integrands are uniformly integrable, so $`\mu_k`$ is continuous.
Another parametrisation of the same curves does not change $`\Gamma_j(t)`$, and a further tangential term with a continuous coefficient is also covered by (7.2).

## 8. What is known, what is new, what stays open

- Jeon and Zlatoš (arXiv:2509.01687, Section 1) already state the answer. They write that for $`\alpha\gt \frac16`$ and $`\beta\in(\frac32,\frac1{1-2\alpha})`$ "the patch would have to experience instantaneous loss of $`H^{2}`$ regularity because $`{\beta(1-2\alpha)}\lt 1`$". The datum and the velocity
  profile $`C-cx_2^{1-2\alpha}`$ are theirs. They give no theorem and no proof, and the profile is computed for the datum, so at $`t=0`$. New here is the proof that no solution exists: the contact persists and can be followed (Lemma 4), the lag holds uniformly for every admissible profile at positive times (Lemma 5), and this contradicts bounded $`H^2`$ norm on every interval (Section 6).
- For smooth, non-patch data, Jeong, Kim and Yao (arXiv:2305.04300, Theorem B) and Zlatoš (arXiv:2305.02427, Theorem 1.2) proved ill-posedness near the wall from the same shear. Patches with $`H^2`$ boundary are not covered there.
- Together with the well-posedness for $`\alpha\lt 1/6`$ (Gancedo and Patel) and $`\alpha\le1/6`$ (Jeon and Zlatoš), the threshold $`1/6`$ for $`H^2`$ patches is exact in the range $`0\lt \alpha\le1/4`$.
- Not excluded: an evolution whose $`H^2`$ norm is finite at every positive time but unbounded as $`t\to0`$. It is not an $`H^2`$ solution in any of the definitions above. In particular we give no lower bound for the growth of the curvature norm as $`t\to0`$ along such an evolution. We also do not describe the evolution after the loss of $`H^2`$ regularity.
