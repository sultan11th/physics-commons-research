# A positively curved tank with a silent boundary source

## 0. Statement

Notation of the problem: $`0\lt \lambda\lt 1`$, $`X=x_1/\lambda+x_2/\sqrt{1-\lambda^2}`$, $`Y=-x_1/\lambda+x_2/\sqrt{1-\lambda^2}`$, $`L(w)=\log|w|+i\pi 1_{w\lt 0}`$ and $`Sv(x)=\int_{\partial\Omega}L((X(x)-X(y))(Y(x)-Y(y)))\,v(y)`$ for $`x\in\Omega`$.

**Theorem.** Let $`0\lt \lambda\lt 1`$. There is a bounded convex domain $`\Omega\subset\mathbb R^2`$ with real analytic boundary of strictly positive curvature, and a smooth complex one-form $`v`$ on $`\partial\Omega`$ with $`\int v=1`$, such that $`Sv=0`$ throughout $`\Omega`$. Hence the statement in the problem is false, for every frequency. The tank can be chosen such that, in addition, its chess billiard map $`b`$ satisfies the Morse-Smale conditions (Definition 2 of Dyatlov, Wang and Zworski, arXiv 2112.10191), with periodic points of minimal period 3.

The tank is a member of an explicit one-parameter family. Its parameter $`\alpha_*`$ lies strictly between $`3.65\cdot10^{-13}`$ and $`3.75\cdot10^{-13}`$.

**Corollary.** For this tank the operators $`S_{\lambda\pm i0}`$ of arXiv 2112.10191, (4.31) to (4.33), have a nonzero smooth element in their kernel. So injectivity fails under the hypotheses of the remark at the end of Section 7.3 there, even for a strictly convex domain of positive curvature.

What rests on a computation: the two signs in Proposition 9 and the dynamical statement in Proposition 10. Both are proved by outward rounded interval arithmetic in `verify.py`. Everything else is proved here.

The reduction to the sign of $`\operatorname{Re}K`$ (Sections 2 to 4) is due to the proposers of the problem (note by X. Zhang and Z. Cui, linked in proposal #14158). We give our own proofs, because the result depends on them. New here: the family, the sharper error bound of Lemma 7, the certificate, the resulting convex example and its Morse-Smale property.

Conventions. Averages $`\langle f\rangle_s=\frac1{2\pi}\int_0^{2\pi}f\,ds`$, Fourier coefficients $`f_n=\langle fe^{-ins}\rangle_s`$, $`|f|_2^2=\langle|f|^2\rangle`$, and $`E(f)=\sum_n|n||f_n|^2`$.

## 1. The family of tanks

For a point $`\zeta`$ of the open unit disc let $`P_\zeta(\varphi)=(1-|\zeta|^2)/|e^{i\varphi}-\zeta|^2`$ be its Poisson kernel. It is positive, has mean 1, and $`\langle P_\zeta e^{i\varphi}\rangle=\zeta`$.

For $`\alpha\ge0`$, $`0\lt \beta\le1`$, $`0\lt \gamma\lt 1`$ with $`\alpha^2+\beta^2\le1`$ put

```math
\tau=-\alpha+i\beta,\quad \zeta_1=\frac{1+i\tau}{1-i\tau},\quad \zeta_2=-i\overline{\zeta_1},\quad \zeta_3=\frac{1-\gamma}{1+\gamma}e^{3\pi i/4},\quad w_3=\frac{1+\gamma}{1-\gamma}\sqrt2\,(\operatorname{Re}\zeta_1-\operatorname{Im}\zeta_1),
```

```math
r(\varphi)=P_{\zeta_1}(\varphi)+P_{\zeta_2}(\varphi)+w_3P_{\zeta_3}(\varphi).
```

**Lemma 1.** The curve $`\Gamma`$ with $`d(X,Y)/d\varphi=r(\varphi)(-\sin\varphi,\cos\varphi)`$ is a closed real analytic convex curve with outward normal angle $`\varphi`$ and radius of curvature $`r\gt 0`$. So its curvature is strictly positive. It is symmetric under $`(X,Y)\mapsto(-Y,-X)`$ up to translation, which acts as $`\varphi\mapsto-\pi/2-\varphi`$. For $`\alpha=0,\beta=1`$ it is a circle.

*Proof.* $`|\zeta_1|\lt 1`$ because $`\operatorname{Im}\tau\gt 0`$. A direct computation gives $`\zeta_1=(1-\alpha^2-\beta^2-2i\alpha)/((1+\beta)^2+\alpha^2)`$. So $`\operatorname{Re}\zeta_1-\operatorname{Im}\zeta_1\ge0`$ and $`w_3\ge0`$, and $`r\gt 0`$. With $`\zeta_1=x+iy`$ we have $`\zeta_1+\zeta_2=(x-y)(1-i)=\sqrt2(x-y)e^{-i\pi/4}`$, and $`w_3\zeta_3=\sqrt2(x-y)e^{3\pi i/4}`$ is its negative. So $`\int_0^{2\pi} re^{i\varphi}d\varphi=0`$ and the curve closes. A closed curve whose tangent angle $`\varphi+\pi/2`$ increases with positive speed $`1/r`$ in arc length and turns once is convex and simple. The reflection $`\varphi\mapsto-\pi/2-\varphi`$ maps $`P_\zeta`$ to $`P_{-i\bar\zeta}`$. It exchanges the first two kernels and fixes the third one, since $`-i\overline{e^{3\pi i/4}}=e^{3\pi i/4}`$. For $`\alpha=0,\beta=1`$ we get $`\zeta_1=\zeta_2=0`$, $`w_3=0`$, $`r=2`$. $`\square`$

We always use $`\gamma=10^{-10}`$. In the main family $`\beta=\alpha/10`$. The shape is close to a right isosceles triangle. Its legs are tilted by the tiny angle $`2\arctan\alpha`$ against the two characteristic directions, and its hypotenuse is close to the line $`Y=X`$ through the centre. The example is extreme: at $`\alpha=3.697\cdot10^{-13}`$ the half-spans are $`A=B\approx3.14`$, while the radius of curvature runs from about $`1.4\cdot10^{-10}`$ to about $`2.7\cdot10^{13}`$.

**Physical plane.** The map $`x\mapsto(X,Y)`$ is linear with determinant $`2/(\lambda\sqrt{1-\lambda^2})\gt 0`$. Its inverse maps $`\Gamma`$ to a convex real analytic curve of strictly positive curvature, with the same orientation. So for any prescribed $`\lambda`$ it is enough to work in the $`(X,Y)`$ plane.

## 2. Angular coordinates and the field

Let $`\Omega`$ be bounded and convex with smooth boundary of positive curvature. Translate so that $`X`$ and $`Y`$ range over $`[-A,A]`$ and $`[-B,B]`$. Positive curvature makes the four extrema nondegenerate, and there are no other critical points of $`X`$ or $`Y`$ on $`\partial\Omega`$. So there are positively oriented smooth angular coordinates $`s`$ and $`t`$ on $`\partial\Omega`$ with $`X=A\cos s`$, $`Y=B\cos t`$. (Near an extremum $`\varphi_0`$ of $`X`$ one has $`1\mp\cos s=(\varphi-\varphi_0)^2G`$ with $`G\gt 0`$ smooth, so $`s`$ is smooth with nonzero derivative.) Write $`t=h(s)`$ with an increasing lift $`h`$, $`h(s+2\pi)=h(s)+2\pi`$.

At $`s=0`$ the point moves up, so $`Y`$ increases and $`t\in(-\pi,0)`$ mod $`2\pi`$. We fix the lift by $`h(0)\in(-\pi,0)`$. At $`s=\pi`$ the point moves down, so $`h(\pi)\in(0,\pi)`$. Put $`D(s)=s-h(s)`$, a smooth real $`2\pi`$-periodic function.

**Lemma 2 (field formula).** Let $`v=p(s)ds/2\pi=q(t)dt/2\pi`$ be smooth, and let $`x\in\Omega`$ have $`X=A\cos a`$, $`Y=B\cos c`$, with $`a,c\in(0,\pi)`$. Then

```math
Sv(x)=p_0\log\frac{AB}4+i\langle Dp\rangle_s-2\sum_{n\ge1}\frac{p_n\cos na+q_{-n}\cos nc}{n}.
```

*Proof.* In $`L^2(ds)`$, $`\log|\cos a-\cos s|=-\log2-2\sum_{n\ge1}\cos(na)\cos(ns)/n`$. Let $`f_a`$ be the $`2\pi`$-periodic function with $`f_a(s)=-s+\pi\operatorname{sgn}(s)1_{|s|\gt a}`$ for $`-\pi\lt s\lt \pi`$. The series $`\sum_{n\ge1}\sin(nu)/n=(\pi-u)/2`$ on $`(0,2\pi)`$, used at $`u=s+a`$ and $`u=s-a`$, gives $`2\sum_{n\ge1}\cos(na)\sin(ns)/n=f_a(s)`$. Hence

```math
-2\sum_{n\ge1}\frac{\cos(na)e^{-ins}}n=-2\sum_{n\ge1}\frac{\cos(na)\cos(ns)}n+if_a(s),
```

and the same with $`e^{+int}`$ gives $`-if_c(t)`$. It remains to prove

```math
\pi1_{w\lt 0}=D+f_a(s)-f_c(t),\qquad w=(X(x)-X(y))(Y(x)-Y(y)),\tag{2.1}
```

for almost all boundary points $`y`$. Take representatives $`s,t\in(-\pi,\pi)`$ and put $`a'=1_{|s|\gt a}`$ (that is $`X(y)\lt X(x)`$) and $`b'=1_{|t|\gt c}`$ (that is $`Y(y)\lt Y(x)`$). Then $`1_{w\lt 0}=|a'-b'|`$. If $`s\gt 0`$ then $`h(s)\gt -\pi`$ and $`t=h(s)`$. If $`s\lt 0`$ then $`h(s)\lt 0`$, and either $`t=h(s)\lt 0`$, or $`h(s)\lt -\pi`$ and $`t=h(s)+2\pi\gt 0`$. So the right side of (2.1) divided by $`\pi`$ is $`\operatorname{sgn}(s)a'-\operatorname{sgn}(t)b'+2\cdot1_{s\lt 0\lt t}`$. The outward normal at $`y`$ has the sign vector $`(\operatorname{sgn}Y',-\operatorname{sgn}X')`$, with $`X'\lt 0`$ iff $`s\gt 0`$ and $`Y'\lt 0`$ iff $`t\gt 0`$. By convexity $`x-y`$ never has both components in the direction of the outward normal. Four cases:

- $`s\gt 0,t\gt 0`$: normal signs $`(-,+)`$. Excluded: $`X(x)\lt X(y)`$ and $`Y(x)\gt Y(y)`$, that is $`a'=0,b'=1`$. The value $`a'-b'`$ equals $`|a'-b'|`$.
- $`s\gt 0,t\lt 0`$: normal signs $`(+,+)`$. Excluded: $`a'=b'=1`$. The value $`a'+b'`$ equals $`|a'-b'|`$.
- $`s\lt 0,t\lt 0`$: normal signs $`(+,-)`$. Excluded: $`a'=1,b'=0`$. The value $`b'-a'`$ equals $`|a'-b'|`$.
- $`s\lt 0,t\gt 0`$: normal signs $`(-,-)`$. Excluded: $`a'=b'=0`$. The value $`2-a'-b'`$ equals $`|a'-b'|`$.

This proves (2.1). Add $`\log(AB)`$ and the two real parts, multiply by $`v`$ and integrate. All series converge in $`L^2`$ and $`v`$ is smooth. $`\square`$

So if $`p_n=0`$ and $`q_{-n}=0`$ for all $`n\ge1`$, then $`Sv`$ is the constant $`p_0\log(AB/4)+i\langle Dp\rangle_s`$.

## 3. The splitting

**Lemma 3.** Let $`h`$ be a smooth increasing lift of a circle diffeomorphism. There are smooth $`V=\sum_{n\lt 0}V_ne^{ins}`$, $`U=\sum_{n\gt 0}U_ne^{int}`$ and a constant $`K\in\mathbb C`$ with

```math
s+V(s)=h(s)+U(h(s))+K .\tag{3.1}
```

*Proof.* Let $`\mathcal E`$ be the Hilbert space of functions modulo constants with norm $`E(f)^{1/2}`$, and $`P_\pm`$ the projections to positive and negative modes, with ranges $`\mathcal E_\pm`$. By Fourier series $`E(f)=\iint|f(s)-f(s')|^2/|e^{is}-e^{is'}|^2`$ with normalized measures. A smooth diffeomorphism changes distances and measures by bounded factors, so $`C_hf=f\circ h`$ is bounded on $`\mathcal E`$ with bounded inverse $`C_{h^{-1}}`$. The form $`B(f,g)=\sum_nnf_n\overline{g_n}=\frac1i\langle f'\bar g\rangle`$ satisfies $`B(C_hf,C_hg)=B(f,g)`$, by change of variables for smooth functions and then by density. Let $`H=P_+C_h|_{\mathcal E_+}`$. For $`f\in\mathcal E_+`$, $`E(f)=B(f,f)=B(C_hf,C_hf)=E(P_+C_hf)-E(P_-C_hf)`$, so $`E(Hf)\ge E(f)`$. For $`f,g\in\mathcal E_+`$, $`(Hf,g)_{\mathcal E}=B(C_hf,g)=B(f,C_{h^{-1}}g)=(f,P_+C_{h^{-1}}g)_{\mathcal E}`$. So $`H^*`$ is the same operator for $`h^{-1}`$, and it is also bounded below. Hence $`H`$ is bijective.

Let $`U\in\mathcal E_+`$ solve $`HU=P_+D`$ and put $`V=P_-(U\circ h-D)`$. Then $`D+V-U\circ h`$ has no nonzero modes. It is a constant $`K`$, which is (3.1).

Smoothness: for $`n,m\gt 0`$ the coefficient $`\langle e^{inh(s)}e^{ims}\rangle_s`$ has the phase $`nh+ms`$ with derivative at least $`c(n+m)`$, $`c\gt 0`$. Repeated integration by parts gives $`O_j((n+m)^{-j})`$ for all $`j`$. Since $`|U_n|\le n^{-1/2}E(U)^{1/2}`$, the negative modes of $`U\circ h`$ decay faster than any power. So $`V`$ is smooth. Then $`U\circ h=D+V-K`$ is smooth, and so is $`U`$. $`\square`$

**Lemma 4.** For any splitting (3.1) put $`p=1+V'`$, $`q=1+U'`$ and $`v=p\,ds/2\pi`$. Then

1. $`v=q\,dt/2\pi`$, $`\int v=1`$, and $`\langle Dp\rangle_s=K`$. For a tank as in Section 2, $`Sv=\log(AB/4)+iK`$ throughout $`\Omega`$.
2. $`\operatorname{Im}K=\frac12(E(U)+E(V))`$.
3. $`K`$ is determined by $`h`$.

*Proof.* 1. Differentiate (3.1). This gives $`p\,ds=q\,dt`$. The function $`V`$ has only negative modes and $`p`$ only modes $`\le0`$, so $`\langle Vp\rangle_s=0`$. In the same way $`\langle(U\circ h)p\rangle_s=\langle Uq\rangle_t=0`$. Now $`D=K+U\circ h-V`$ and $`\langle p\rangle=1`$ give $`\langle Dp\rangle_s=K`$. By construction $`p_n=0`$ and $`q_{-n}=0`$ for $`n\ge1`$, so Lemma 2 applies.

2. $`D`$ is real, so $`\bar K=\langle D\bar p\rangle_s=K+\langle U\overline{U'}\rangle_t-\langle V\overline{V'}\rangle_s`$. Here $`\langle f\overline{f'}\rangle=-i\sum_nn|f_n|^2`$. This is $`-iE(U)`$ for $`U`$ and $`+iE(V)`$ for $`V`$. So $`\bar K=K-i(E(U)+E(V))`$.

3. The difference of two splittings gives $`\delta V=\delta U\circ h+\delta K`$. So $`-E(\delta V)=B(\delta V,\delta V)=B(\delta U,\delta U)=E(\delta U)`$, both vanish, and $`\delta K=0`$. $`\square`$

**Lemma 5 (silence).** If $`\operatorname{Re}K=0`$ for a tank, then a dilate of it has a silent source of total mass one.

*Proof.* A dilation by $`\kappa\gt 0`$ changes neither $`s,t,h`$ nor $`K,V`$. It replaces $`AB`$ by $`\kappa^2AB`$. Choose $`\kappa`$ with $`\kappa^2AB=4e^{\operatorname{Im}K}`$. Then $`Sv=\log(\kappa^2AB/4)+iK=\operatorname{Im}K+i(i\operatorname{Im}K)=0`$ in the whole tank, and $`\int v=1`$. $`\square`$

## 4. The error bound and continuity

**Lemma 6.** $`|\langle fV'\rangle_s|\le\sqrt{E(f)E(V)}`$ and $`E(f)\le|f-c|_2|f'|_2`$ for every constant $`c`$ and smooth $`f`$.

*Proof.* $`\langle fV'\rangle=\sum_{n\lt 0}f_{-n}\,inV_n`$, then Cauchy-Schwarz. For the second bound, $`\sum|n||f_n|^2\le(\sum_{n\ne0}|f_n|^2)^{1/2}(\sum n^2|f_n|^2)^{1/2}`$. $`\square`$

**Lemma 7 (certificate).** Let $`V_*`$ be smooth with only negative modes, $`U_*`$ smooth with only positive modes, and $`R=D+V_*-U_*\circ h`$. Let $`c\in\mathbb C`$, $`e_0\ge|R-c|_2`$, $`e_1\ge|R'|_2`$, $`e=e_0e_1`$, with norms and derivative in $`s`$. Assume $`c_i+e_0\ge0`$, where $`c_i=\operatorname{Im}c`$. Then

```math
|K-c|\le e_0+\sqrt{2ye},\qquad y=\operatorname{Im}K,\qquad \sqrt y\le\tfrac12\Big(\sqrt{2e}+\sqrt{2e+4(c_i+e_0)}\Big).
```

*Proof.* As in Lemma 4, $`\langle V_*p\rangle_s=0`$ and $`\langle(U_*\circ h)p\rangle_s=\langle U_*q\rangle_t=0`$. So $`\langle Rp\rangle_s=\langle Dp\rangle_s=K`$ and $`K-c=\langle R-c\rangle_s+\langle(R-c)V'\rangle_s`$. The first term is at most $`e_0`$. By Lemma 6 the second one is at most $`\sqrt{eE(V)}`$, and $`E(V)\le2y`$ by Lemma 4. This is the first bound. Its imaginary part gives $`y\le c_i+e_0+\sqrt{2e}\sqrt y`$, a quadratic inequality for $`\sqrt y`$. $`\square`$

No estimate of $`E(D)`$ is needed. This is the difference to the bound in the note of the proposers.

**Lemma 8 (continuity).** Let $`\Gamma_\mu`$, $`\mu`$ in an interval, be curves with positive radius of curvature $`r_\mu(\varphi)`$ depending smoothly on $`(\varphi,\mu)`$. Then $`\mu\mapsto K_\mu`$ is continuous.

*Proof.* The angles $`s_\mu(\varphi)`$ and $`t_\mu(\varphi)`$ are smooth in $`(\varphi,\mu)`$ by the formula with $`G`$ in Section 2, and $`\partial_\varphi s_\mu\gt 0`$. So $`h_\mu`$ is smooth in $`(s,\mu)`$. Fix $`\mu_0`$ with exact splitting $`V,U,K_{\mu_0}`$ and use $`V_*=V`$, $`U_*=U`$, $`c=K_{\mu_0}`$ in Lemma 7 for $`h_\mu`$. Then $`R-c=(h_{\mu_0}-h_\mu)+U\circ h_{\mu_0}-U\circ h_\mu`$ tends to 0 in $`C^1`$ as $`\mu\to\mu_0`$. So $`e_0,e_1\to0`$, the bound for $`y`$ stays bounded, and $`K_\mu\to K_{\mu_0}`$. $`\square`$

## 5. The computed statements

**Proposition 9.** Let $`\gamma=10^{-10}`$ and $`\beta=\alpha/10`$. For $`\alpha=3.65\cdot10^{-13}`$, $`\operatorname{Re}K\in[-0.00015,-0.00009]`$. For $`\alpha=3.75\cdot10^{-13}`$, $`\operatorname{Re}K\in[0.0001,0.00016]`$. For $`\alpha=10^{-14}`$, $`\operatorname{Re}K\in[-0.0146,-0.01448]`$.

**Proposition 10.** Let $`\gamma=10^{-10}`$, $`\beta=\alpha/10`$. For every $`\alpha\in[3.65\cdot10^{-13},3.75\cdot10^{-13}]`$ the map $`b^3`$ has fixed points, and at each of them the derivative of $`b^3`$ or of $`b^{-3}`$ is less than $`0.001`$.

The proofs are in Sections 6 and 7.

**Proof of the Theorem.** By Lemma 8 and Proposition 9, $`\operatorname{Re}K`$ is continuous in $`\alpha`$ and changes sign, so it vanishes at some $`\alpha_*`$ strictly between the two values. Lemma 5 gives a dilate with a silent source of mass one. It has real analytic boundary and positive curvature by Lemma 1, and so has its image in the physical plane. The one-form $`v`$ is smooth and $`\int v=1`$, so $`v\ne0`$.

Chess billiard: the involutions $`\gamma^+,\gamma^-`$ exchange the two boundary points with equal $`X`$, respectively equal $`Y`$. In our coordinates they are $`s\mapsto-s`$ and $`t\mapsto-t`$. $`b`$ is their composition. The other order gives $`b^{-1}`$, and hyperbolicity is the same for both. $`b`$ has no fixed point. Indeed $`\gamma^+(z)=\gamma^-(z)=z'`$ means that $`z,z'`$ have equal $`X`$ and equal $`Y`$, so $`z=z'`$, and $`z`$ is critical for both $`X`$ and $`Y`$, which is impossible on an immersed curve. All periodic points of an orientation preserving circle homeomorphism have the same minimal period. By Proposition 10 it divides 3 and it is not 1. So it is 3, every periodic point is a fixed point of $`b^3`$, and its multiplier is not 1. The tank is $`\lambda`$-simple because the four extrema are nondegenerate and there are no others. These are the three conditions of Definition 2 in arXiv 2112.10191. $`\square`$

**Proof of the Corollary.** In arXiv 2112.10191, $`\ell^\pm=\pm x_1/\lambda+x_2/\sqrt{1-\lambda^2}`$, so $`X=\ell^+`$, $`Y=\ell^-`$, and by (4.11) and (4.33) there $`S_{\lambda+i0}=c_\lambda S`$ with $`c_\lambda=i/(4\pi\lambda\sqrt{1-\lambda^2})\ne0`$. So $`S_{\lambda+i0}v=0`$. The kernel function of $`S_{\lambda-i0}`$ is a nonzero multiple of the complex conjugate one, so $`S_{\lambda-i0}\bar v=0`$. Smooth forms lie in the conormal spaces of the remark. $`\square`$

**Remark (the size of the set).** By Lemma 8 the condition $`\operatorname{Re}K\lt 0`$ is stable under small smooth changes of $`r`$. For every smooth path of positively curved tanks from the tank with $`\alpha=10^{-14}`$ to a circle, $`\operatorname{Re}K`$ goes from a negative value to $`\pi/2`$ (for a circle $`h(s)=s-\pi/2`$, so $`V=U=0`$ and $`K=\pi/2`$). So each such path contains a shape that is silent at one scale. For instance the straight path $`(\alpha,\beta)=(10^{-14}(1-\theta),10^{-15}(1-\theta)+\theta)`$, $`0\le\theta\le1`$, stays in the family of Lemma 1.

## 6. Proof of Proposition 9

### 6.1 Charts and symmetry

Use three charts $`\varphi=\theta+2\arctan x`$ with $`\theta=0,\pi/2,3\pi/4`$. In a chart the kernel of $`\zeta`$ is

```math
P_\zeta\,d\varphi=\frac{2b\,dx}{(x-p)^2+b^2},\qquad p+ib=\frac{\tau_\zeta-T}{1+T\tau_\zeta},\quad T=\tan(\theta/2),\quad \zeta=\frac{1+i\tau_\zeta}{1-i\tau_\zeta}.
```

Here $`\tau_{\zeta_1}=-\alpha+i\beta`$, $`\tau_{\zeta_2}=-(1+\overline{\tau_{\zeta_1}})/(1-\overline{\tau_{\zeta_1}})`$, and $`\zeta_3`$ has $`p=0`$, $`b=\gamma`$ in the chart $`3\pi/4`$. The numbers $`p,b,w`$ are enclosed with exact fractions and an 80 digit enclosure of $`\sqrt2`$. Offsets as small as $`\beta`$ appear only as differences inside one chart. So nothing cancels.

Let $`\varphi'=-\pi/2-\varphi`$ be the mirror point. By the symmetry $`A=B`$ and $`\cos t(\varphi)=-\cos s(\varphi')`$. We use $`\tilde s(\varphi)=s(\varphi')=-t(\varphi)-\pi`$ mod $`2\pi`$. The trial function is a finite sum

```math
V_*=\sum_jb_jc_j\Big[\frac1{u-p_j}-\frac1{-i-p_j}\Big],\qquad u=\tan(s/2),\quad \operatorname{Im}p_j\gt 0,
```

or the same expression in $`u=\tan((s-\pi)/2)`$. With $`z=e^{is}=(1+iu)/(1-iu)`$ the disc $`|z|\lt 1`$ is the half-plane $`\operatorname{Im}u\gt 0`$, and $`z=\infty`$ is $`u=-i`$ in both charts. So $`V_*`$ is analytic in $`|z|\ge1`$ and vanishes at $`z=\infty`$. It has only negative modes. The two charts are related by $`u\mapsto-1/u`$. A pole $`p`$ with residue $`\rho`$ becomes $`-1/p`$ with residue $`\rho/p^2`$, up to a constant that the condition at $`-i`$ fixes. Put $`U_*(t)=-V_*(-t-\pi)`$, which has only positive modes. Then

```math
R=D+V_*(s)+V_*(\tilde s),\qquad D=s-t,\tag{6.1}
```

and $`R(\varphi')=R(\varphi)`$, because $`s(\varphi')-t(\varphi')=-t(\varphi)-\pi+s(\varphi)+\pi`$. So the half range $`-\pi/4\le\varphi\le3\pi/4`$ is enough, with the measure $`ds+|d\tilde s|`$:

```math
|R-c|_2^2=\frac1{2\pi}\int|R-c|^2\Big(\Big|\frac{ds}{dx}\Big|+\Big|\frac{d\tilde s}{dx}\Big|\Big)dx,\quad|R'|_2^2=\frac1{2\pi}\int\Big|\frac{dR}{dx}\Big|^2\Big(\Big|\frac{ds}{dx}\Big|^{-1}+\Big|\frac{d\tilde s}{dx}\Big|^{-1}\Big)dx.\tag{6.2}
```

### 6.2 The angles

Define the positive quantities

```math
I=\Big|\int_0^\varphi r\sin\Big|,\quad J=\int_\varphi^\pi r\sin,\quad M=\Big|\int_\varphi^{\pi/2}r\cos\Big|,\quad N=\int_{-\pi/2}^\varphi r\cos .
```

Then $`I=A(1-\cos s)`$, $`J=A(1+\cos s)`$, $`M=B(1-\cos t)`$, $`N=B(1+\cos t)`$. So $`\tan(s/2)=\pm\sqrt{I/J}`$, with the sign of $`\varphi`$, and $`\tan(t/2)=\pm\sqrt{M/N}`$, with the sign of $`\varphi-\pi/2`$. For $`\tilde s=-t-\pi`$ the half-angle tangent is $`\cot(t/2)`$ in the chart at 0 and $`-\tan(t/2)`$ in the chart at $`\pi`$. In each cell the chart is chosen in which it is at most about 1. Since $`A\sin s\,s_x=I_x`$ and $`IJ=A^2\sin^2s`$,

```math
\Big|\frac{ds}{dx}\Big|=\frac{|I_x|}{\sqrt{IJ}},\qquad\Big|\frac{d\tilde s}{dx}\Big|=\frac{|M_x|}{\sqrt{MN}}.\tag{6.3}
```

The four quantities are sums of integrals over cells. On the half range the integrands $`r|\sin\varphi|`$ and $`r|\cos\varphi|`$ have fixed sign away from the two zeros $`\varphi=0,\pi/2`$. By the mirror symmetry the parts outside the half range are $`\int_{3\pi/4}^{\pi}r\sin=\int_{\pi/2}^{3\pi/4}r|\cos|`$ and $`\int_{-\pi/2}^{-\pi/4}r\cos=\int_{-\pi/4}^0r|\sin|`$. $`I`$ is summed from $`\varphi=0`$ and $`M`$ from $`\varphi=\pi/2`$, so both keep relative accuracy near their zeros.

### 6.3 Taylor models

The half range is covered by consecutive cells. The chart boundaries match exactly: $`x=1-\sqrt2`$ in chart 0 is $`\varphi=-\pi/4`$, $`x=2/5`$ in chart 0 is $`x=-3/7`$ in chart $`\pi/2`$, and $`x=1/5`$ in chart $`\pi/2`$ is $`x=(1/5-T)/(1+T/5)`$, $`T=\sqrt2-1`$, in chart $`3\pi/4`$, which ends at $`x=0`$. Two special cells are centred exactly at $`\varphi=0`$ and $`\varphi=\pi/2`$. In a cell write $`x=x_c+Sy`$ with $`S`$ a power of two and $`|y|\le\eta\le1`$. For a smooth $`f`$ let $`f_k`$ be its $`k`$-th Taylor coefficient in $`y`$. Then $`|f(y)-\sum_{k\lt m}f_k(0)y^k|\le\eta^m\sup|f_m|`$, where the supremum is over the cell. The same holds for complex $`f`$, by the integral form of the remainder. We need intervals for $`f_k(0)`$ and an upper bound, called majorant, for $`\sup|f_k|`$.

*Kernels.* With $`q(x)=(x-p)^2+b^2`$ the coefficients $`Q_k`$ of $`1/q`$ follow from $`q\cdot(1/q)=1`$. For the majorant put $`z=1/(x-p-ib)`$. Then $`1/q=\operatorname{Im}(z)/b`$ and the $`k`$-th coefficient in $`x`$ is $`\pm\operatorname{Im}(z^{k+1})/b`$. As $`\operatorname{Im}z=b|z|^2`$ and $`|\operatorname{Im}z^{k+1}|\le(k+1)|\operatorname{Im}z||z|^k`$, it is at most $`\min((k+1)/d^{k+2},1/(bd^{k+1}))`$, with $`d`$ the distance of $`p+ib`$ to the cell.

*Trigonometric factors.* $`e^{i(\varphi-\theta)}=(1+ix)/(1-ix)=-1+2/(1-ix)`$. So for $`k\ge1`$ every $`k`$-th coefficient in $`x`$ of $`\sin\varphi`$ and $`\cos\varphi`$ is at most 2. For $`k=0`$ the range on the cell is used.

*Integrals.* On each half cell $`\int f=\sum_{k\le m}f_k(0)\eta^{k+1}(\pm1)^k/(k+1)`$ up to $`\eta^{m+2}\sup|f_{m+1}|/(m+2)`$.

*Square roots and quotients.* The coefficients of $`\sqrt f`$ and $`f/g`$ follow from the usual recursions $`2\sqrt{f_0}\,\sigma_k=f_k-\sum_{0\lt i\lt k}\sigma_i\sigma_{k-i}`$ and $`g_0\rho_k=f_k-\sum_{i\ge1}g_i\rho_{k-i}`$. Replacing all signs by $`+`$, all terms by majorants and the divisors by lower bounds gives majorants.

*Special cells.* Near $`\varphi=0`$, $`I=y^2G`$. From $`G(y)=\int_0^1(1-\sigma)I''(\sigma y)d\sigma`$ we get

```math
G_k(y)=\int_0^1(1-\sigma)\sigma^k(k+1)(k+2)I_{k+2}(\sigma y)\,d\sigma,\qquad\int_0^1(1-\sigma)\sigma^kd\sigma=\frac1{(k+1)(k+2)} .
```

So $`G_k(0)=I_{k+2}(0)`$ and $`\sup|G_k|\le\sup|I_{k+2}|`$. If $`\underline\ell\le I_y/y\le\overline\ell`$ on the cell, then $`\underline\ell/2\le G\le\overline\ell/2`$. The signed root is $`y\sqrt G`$, a smooth function, and (6.3) becomes $`(I_y/y)/\sqrt{GJ}`$. The same holds for $`M`$ near $`\pi/2`$.

*Composition.* As a function of $`u`$, the $`k`$-th coefficient of $`1/(u-p)`$ is $`(-1)^k(u-p)^{-k-1}`$. For $`k\ge1`$ the $`k`$-th coefficient of $`2\arctan u`$ is $`\frac{2(-1)^{k-1}}k\operatorname{Im}(u-i)^{-k}`$, since its derivative is $`2\operatorname{Im}(u-i)^{-1}`$. It is bounded by $`\frac2k(1+u^2)^{-k/2}`$. By (6.1), $`R`$ is the sum of these functions at $`u(s)`$ and $`u(\tilde s)`$, plus a piecewise constant. (In both charts $`s`$ and $`\tilde s`$ are $`2\arctan u`$ plus a constant, and $`D=s+\tilde s`$ mod $`2\pi`$ plus a constant.) The coefficients in $`y`$ follow by a Horner scheme with $`u-u(0)=\sum_{k\ge1}u_ky^k`$. For the majorant of order $`m`$ the distances of the poles to the range of $`u`$ on the cell are used.

*Sup bounds.* With $`a_0=|R_0(0)-c|`$, $`a_k=|R_k(0)|`$ for $`0\lt k\lt m`$, and $`a_m=\sup|R_m|`$, on the cell

```math
|R-c|\le\sum_{k\le m}a_k\eta^k,\qquad|dR/dy|\le\sum_{1\le k\le m}ka_k\eta^{k-1}.
```

The last term of the second sum is right because the coefficient of order $`m-1`$ of $`dR/dy`$ is $`mR_m`$. These bounds and the ranges of (6.3) are put into (6.2). A cell has length at most $`2\eta`$ in $`y`$. The value $`D(0)`$ comes from an enclosure of $`\arctan`$. This gives $`e_0,e_1`$, and Lemma 7 gives the enclosure of $`K`$.

### 6.4 Rounding

- Intervals: after each floating point operation both ends move outward by one unit in the last place. IEEE addition, multiplication, division and square root are correctly rounded, so this is rigorous.
- Constants: $`p,b,w`$, the chart boundaries and $`\pi`$ are intervals with rational endpoints, converted outward. $`\pi`$ comes from Machin's formula in 300 bit integers with an allowance of $`2^{20}`$ units. It has less than 300 terms, each with an error below 2 units, and factors of at most 16. So the total error is below $`10^4`$ units.
- $`\arctan`$: 120 bit integers, three argument halvings, then the alternating series at an argument below $`0.099`$. The input and each halving lose at most 3 units. The series has fewer than 25 terms, with an error below 2 units each. The factor 8 brings the total below 1000 units. The allowance is $`2^{14}=16384`$ units.
- Majorants: these are expressions in nonnegative numbers with only sums, products, quotients by lower bounds and square roots. No cancellation occurs. A chain of $`n`$ operations has relative error at most about $`n\cdot1.2\cdot10^{-16}`$. The chains have fewer than $`10^5`$ steps, so the error is below $`2\cdot10^{-11}`$. Each stage is multiplied by $`1+10^{-9}`$. This argument needs that no intermediate value underflows, because a subnormal result has no small relative error. The program runs these parts with the IEEE underflow exception trapped. An inexact subnormal result would stop it, and none occurs. (The powers of $`S`$ are exact powers of two far above the subnormal range. For a kernel of weight zero, which occurs only in the circle control, the upper bound $`10^{-60}`$ replaces the weight factor.) In the interval operations underflow is harmless, because the outward step of one unit also covers the rounding of subnormal numbers.
- The trial coefficients are the binary numbers in `certificate.json`. The proof needs only $`\operatorname{Im}p_j\gt 0`$, which is checked.

### 6.5 Result

The data are in `certificate.json`. The program finds, with outward rounding of the printed digits:

| $`\alpha`$ | cells | $`e_0\le`$ | $`e_1\le`$ | $`\operatorname{Re}K`$ |
|---|---|---|---|---|
| $`3.65\cdot10^{-13}`$ | 1213 | $`1.02\cdot10^{-7}`$ | $`3.83\cdot10^{-3}`$ | $`[-0.000143,-0.000093]`$ |
| $`3.75\cdot10^{-13}`$ | 1212 | $`1.02\cdot10^{-7}`$ | $`3.59\cdot10^{-3}`$ | $`[0.000107,0.000156]`$ |
| $`10^{-14}`$ | 1307 | $`1.05\cdot10^{-7}`$ | $`1.41\cdot10^{-2}`$ | $`[-0.014584,-0.014486]`$ |

This proves Proposition 9. $`\square`$

## 7. Proof of Proposition 10

The computation of Section 6.2 is repeated with $`\alpha`$ replaced by the interval $`[3.65,3.75]\cdot10^{-13}`$ and $`\beta=\alpha/10`$ by its interval. The cell edges are fixed numbers. So all enclosures hold for every $`\alpha`$ in the interval. With the mirrored cells we get $`n=1938`$ closed cells that cover the circle.

*Keys.* Write an angle as $`c\pi+2\arctan v`$ with $`c\in\{0,1\}`$ and $`|v|\le1`$. Its key $`2c+v`$ is an increasing function of the angle, with period 4. The angle $`-s`$ has the key $`-\mathrm{key}(s)`$ mod 4. At each edge the keys of $`s`$ and $`t`$ are enclosed. Near $`|v|=1`$ an enclosure may use the wrong one of the two representations. If $`v\gt 1`$ is used, the true key is $`2-1/v`$, and $`1\le2-1/v\le v`$. The enclosure stays valid, because its lower end is at most 1 in that case. (The choice is made by midpoints, so the interval contains values at most 1.) The case $`v\lt -1`$ is symmetric. Keys of $`s`$ and of $`t`$ increase along the boundary, so running maxima of the lower ends and running minima of the upper ends are still valid.

*Images.* For an arc that is a union of cells, the enclosures at its two end edges give an arc, again a union of cells, that contains its image under $`s\mapsto-s`$. The same is done for $`t\mapsto-t`$. Six such steps give an arc that contains the image of a cell under $`b^3`$, or under $`b^{-3}`$.

*Derivatives.* In the coordinate $`s`$, with $`z'`$ the image of $`z`$ under $`s\mapsto-s`$ and $`z''`$ the image of $`z'`$ under $`t\mapsto-t`$, $`db/ds=\frac{dt}{ds}(z')/\frac{dt}{ds}(z'')`$. For $`b^{-1}`$ the coordinate $`t`$ is used, with the inverse quotients. $`dt/ds`$ is enclosed on each cell by (6.3). The product of three such factors bounds the derivative of $`b^{\pm3}`$ on the cell. At a fixed point the derivative does not depend on the coordinate.

*Result.* For 1912 cells the image arc under $`b^3`$ or under $`b^{-3}`$ is disjoint from the cell, so the cell contains no fixed point of $`b^3`$. On 13 cells the derivative of $`b^3`$ is at most $`2.1\cdot10^{-5}`$. On the other 13 cells the derivative of $`b^{-3}`$ is at most $`2.1\cdot10^{-5}`$. No cell is left. There is an arc of cells, 17 cells long, whose image arc under $`b^3`$ lies in its interior. So $`b^3`$ has a fixed point in it. $`\square`$

The existence of the silent tank does not use Proposition 10. Only the Morse-Smale statement and the Corollary's reference to the Morse-Smale hypotheses use it.

## 8. Checks that are not part of the proof

- `src/test_enclosures.py` compares every enclosure function with 50 digit arithmetic: 107390 interval operations and 3008 arctangents with extreme arguments, and 1562 values per tank of the geometry, the half-angle models, the derivative bounds and the residual, computed from the closed form of the curve. No violation. The part `billiard` tests the code of Section 7 in the same way. For six values of $`\alpha`$ in the bracket, both ends included, it takes 40 cells each and compares the keys at the edges, the image arcs and the derivative bounds of $`b^3`$ and $`b^{-3}`$ with 40 digit values from the closed form of the curve. These are 1440 comparisons without a violation. An earlier version of the checker had an error that this test found (see `log.md`).
- Claim 6 of `verify.py` takes the explicit trial density $`(1+V_*')ds/2\pi`$ at $`\alpha=3.6970650525\cdot10^{-13}`$, $`\lambda=3/5`$, scaled with $`AB=4e^{\operatorname{Im}K}`$. It integrates the original kernel $`L`$ over the boundary for five interior points. The curve comes from the closed form

```math
X+iY=\sum_jw_j\Big[-\frac{\log(1-\bar\zeta_jz)}{\bar\zeta_j}+\zeta_j\log(1-\zeta_j/z)\Big]+\text{const},\quad z=e^{i\varphi}.
```

The largest absolute value is below $`10^{-7}`$, for a source of mass one. If the tank is enlarged by the factor 1.1, the field is $`2\log1.1=0.1906`$, as it should be.
- `src/welding_solver.py` solves for $`K`$ with an integral equation. It agrees with the centres of the three certificates within $`2\cdot10^{-9}`$.
- `src/billiard_orbits.py` finds six fixed points of $`b^3`$ at $`\alpha=3.6970650525\cdot10^{-13}`$, that is one attracting and one repelling orbit of period 3, and the multiplier $`1.97\cdot10^{-6}`$.
