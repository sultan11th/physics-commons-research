# Breaking axial symmetry gives strictly more static Casimir-Polder repulsion at arbitrarily large contrasts

## 0. Statement

Notation of the question. The probe sits at $`e_3=(0,0,1)`$. A design is a bounded measurable set $`A\subset\{x_3\le0\}`$ with relative permittivity $`1+\chi`$. $`F_\chi(A)`$ is the normalized upward force, $`R(\chi)`$ is its supremum over all designs, $`R_{ax}(\chi)`$ is its supremum over axially symmetric designs.

**Theorem.** (a) $`R`$ is nondecreasing, bounded, and $`R(\chi)\ge R(1)\gt 0`$ for $`\chi\ge1`$.
(b) There are constants $`c\gt 0`$ and $`\chi_*\ge2`$ such that for every real $`\chi\ge\chi_*`$

```math
R(\chi+1)-R_{ax}(\chi)\ \ge\ \frac{c}{\chi\log\chi}.
```

(c) Consequently $`\sum_{n\ge1}\,[R(n)-R_{ax}(n)]=\infty`$. So $`R_{ax}(n)\lt R(n)`$ for infinitely many integers $`n`$. The set of real $`\chi`$ with $`R_{ax}(\chi)\lt R(\chi)`$ has infinite Lebesgue measure.

**The answer to the question is therefore No.** The constants $`c,\chi_*`$ come from a compactness argument and are not explicit. So the proof shows that contrasts with a strict gap exist, infinitely many of them, but it names none.

**Proof of (c) from (a) and (b).** For integers $`n_0\ge\chi_*`$ and $`N\gt n_0`$,

```math
\sum_{n=n_0}^{N}[R(n)-R_{ax}(n)]=\sum_{n=n_0}^{N}[R(n+1)-R_{ax}(n)]-[R(N+1)-R(n_0)]\ \ge\ \sum_{n=n_0}^{N}\frac{c}{n\log n}-\sup R .
```

The right side tends to infinity because $`\sum 1/(n\log n)`$ diverges and $`\sup R\lt \infty`$. All terms are nonnegative, so infinitely many are positive. For the second statement integrate over $`\chi`$ instead of summing: $`\int_{n_0}^N[R(\chi)-R_{ax}(\chi)]d\chi\ge\int_{n_0}^N\frac{c\,d\chi}{\chi\log\chi}-\sup R`$, because $`\int_{n_0}^N[R(\chi+1)-R(\chi)]d\chi\le\int_N^{N+1}R\le\sup R`$. The integrand is bounded, so it is positive on a set of infinite measure. (For fixed $`A`$ the function $`\chi\mapsto F_\chi(A)`$ is continuous, so $`R`$ and $`R_{ax}`$ are lower semicontinuous and hence measurable. The empty design gives $`R_{ax}\ge0`$.) $`\square`$

**Idea of (b).** Suppose a nearly optimal axial design has nearly no room for improvement. Cutting it by thin meridional slits lowers its azimuthal conduction, and this is worth contrast $`+1`$ only. The resulting gain has an exact formula. If the gain is $`o(1/(\chi\log\chi))`$, then the induced charge of the height derivative of the horizontal dipole field can neither be neutralized inside the design nor escape through conductors to the axis or to infinity. Then this charge vanishes, the design becomes invisible for both dipole orientations, and its force tends to zero. This contradicts (a).

## 1. Tensor designs

Throughout, $`e_1,e_2,e_3`$ is the Cartesian basis, $`a`$ is the height of the probe and $`P`$ is the projection of the question. Let $`r=|x-ae_3|`$ and $`u_i^a(x)=(x-ae_3)_i/r^3=-\partial_i r^{-1}`$, $`i=1,2,3`$. The columns of $`G`$ and $`D`$ are $`-\nabla u_i`$ and $`-\nabla u_i'`$ on $`\{x_3\le0\}`$, where $`u_i=u_i^1`$ and the prime is $`\partial_a`$ at $`a=1`$. The sign cancels in every pairing below. Multiply $`u_i`$ by a smooth cutoff that is 1 near $`\{x_3\le0\}`$ and 0 near the probe. This changes nothing on the design, so we may treat $`\nabla u_i,\nabla u_i'`$ as gradients in $`L^2(\mathbb R^3)`$ whenever they are multiplied by a field supported in the lower half-space.

A *tensor design* is a bounded measurable field $`B\ge0`$ of symmetric matrices with bounded support in $`\{x_3\le0\}`$. For $`u`$ with $`\nabla u\in L^2`$ let $`w\in\dot H^1`$ be the solution of

```math
\int\nabla w\cdot\nabla X+\int B(\nabla u+\nabla w)\cdot\nabla X=0\quad\text{for all }X\in\dot H^1, \tag{1.1}
```

which exists and is unique by Lax-Milgram, and set $`q=\nabla u+\nabla w`$, $`T_B\nabla u=Bq`$. For $`B=\chi1_AI`$, (1.1) says $`\nabla w=-P(\chi1_Aq)`$, so $`1_Aq=1_A\nabla u-\chi MPM q`$ and $`1_Aq=(I+\chi MPM)^{-1}M\nabla u`$. Hence with

```math
F(B)=2\sum_{i=1}^3\int\nabla u_i'\cdot T_B\nabla u_i\,dx \tag{1.2}
```

we have $`F(\chi1_AI)=F_\chi(A)`$.

**Lemma 1 (basic facts).** (i) $`T_B`$ is symmetric and nonnegative, and $`\int\nabla u\cdot T_B\nabla u=\min_{y\in\dot H^1}\{\int B|\nabla u+\nabla y|^2+\int|\nabla y|^2\}`$, where $`B|\xi|^2`$ stands for $`B\xi\cdot\xi`$.
(ii) If $`u`$ is one of $`u_i,u_i'`$, then $`\int\nabla u\cdot T_B\nabla u\le\int|\nabla\bar u|^2\lt \infty`$ with $`\bar u(x)=u(x_1,x_2,-|x_3|)`$. So $`|F(B)|`$ is bounded by a constant independent of $`B`$.
(iii) For two tensor designs, $`F(B')-F(B)=2\sum_i\int(B'-B)\hat q_i\cdot p_i`$, where $`\hat q_i`$ is the field $`q`$ for $`u_i`$ and $`B'`$, and $`p_i`$ is the field $`q`$ for $`u_i'`$ and $`B`$.

*Proof.* (i) Let $`q,\tilde q`$ belong to $`u,\tilde u`$ with correctors $`w,\tilde w`$. By (1.1), $`\int\nabla\tilde u\cdot Bq=\int\tilde q\cdot Bq-\int\nabla\tilde w\cdot Bq=\int\tilde q\cdot Bq+\int\nabla\tilde w\cdot\nabla w`$, which is symmetric, and nonnegative for $`\tilde u=u`$. For $`\tilde u=u`$ it is the value of the functional at $`w`$. The functional is convex with Euler equation (1.1), so this value is the minimum. (ii) Use the trial function $`y=-\bar u`$, for which $`\nabla u+\nabla y=0`$ on $`\{x_3\lt 0\}`$. The function $`\bar u`$ only uses values of $`u`$ in the lower half-space, where $`u_i`$ and $`u_i'`$ are smooth with square integrable gradient. The bound for $`F`$ follows from the Cauchy-Schwarz inequality for the form $`T_B`$. (iii) Drop the index. Let $`q=\nabla u+\nabla w`$ and $`p=\nabla u'+\nabla w'`$ be the fields for $`B`$, and $`\hat q=\nabla u+\nabla\hat w`$ the field for $`B'`$. By (1.1) for $`\hat w`$ with $`X=w'`$, $`\int B'\hat q\cdot\nabla u'=\int B'\hat q\cdot p-\int B'\hat q\cdot\nabla w'=\int B'\hat q\cdot p+\int\nabla\hat w\cdot\nabla w'`$. By (1.1) for $`w'`$ with $`X=\hat w`$, $`\int B\hat q\cdot p=\int Bp\cdot\nabla u+\int Bp\cdot\nabla\hat w=\int Bp\cdot\nabla u-\int\nabla w'\cdot\nabla\hat w`$. By symmetry $`\int Bp\cdot\nabla u=\int Bq\cdot\nabla u'`$. Adding, $`\int B'\hat q\cdot\nabla u'-\int Bq\cdot\nabla u'=\int(B'-B)\hat q\cdot p`$. $`\square`$

## 2. Fine layers

Let $`\psi`$ be either a linear function $`x\cdot e`$ with $`|e|=1`$, or $`\psi=\varphi/2\pi`$, where $`\varphi\in(0,2\pi)`$ is the azimuthal angle. In both cases $`\psi`$ is smooth with $`\nabla\psi\ne0`$ on an open set $`O`$ with complement of measure zero. Put $`e=\nabla\psi/|\nabla\psi|`$. For $`0\lt p\lt 1`$ and integers $`N\ge1`$ let $`p_N(x)=1`$ if the fractional part of $`N\psi(x)`$ is less than $`p`$, and $`p_N(x)=0`$ otherwise.

**Lemma 2 (layers).** Let $`B`$ be a tensor design and $`S`$ a bounded measurable set such that on $`S`$ the vector $`e`$ is an eigenvector of $`B`$, $`Be=be`$. Let $`B_N=B`$ off $`S`$ and $`B_N=p_NB`$ on $`S`$. Let $`B_*=B`$ off $`S`$, and on $`S`$ let $`B_*=pB`$ on $`e^\perp`$ and $`B_*e=b_*e`$ with

```math
\frac1{1+b_*}=\frac p{1+b}+1-p. \tag{2.1}
```

Then $`F(B_N)\to F(B_*)`$.

*Proof.* Fix $`u`$ among the $`u_i`$. Let $`w_N,q_N`$ belong to $`B_N`$ and put $`\sigma_N=\nabla w_N+B_Nq_N`$. By (1.1) $`\operatorname{div}\sigma_N=0`$, and testing with $`w_N`$ bounds $`\nabla w_N`$ and $`q_N,\sigma_N`$ in $`L^2`$. Pass to a subsequence with $`w_N\rightharpoonup w`$ in $`\dot H^1`$, $`w_N\to w`$ in $`L^2_{loc}`$, $`\sigma_N\rightharpoonup\sigma`$. Let $`q=\nabla u+\nabla w`$. Note $`p_N\rightharpoonup p`$ weakly-* in $`L^\infty`$.

*Tangential components.* Let $`t`$ be a smooth vector field with compact support in $`O`$ and $`t\cdot\nabla\psi=0`$. As $`p_N-p`$ is a function of $`\psi`$, $`\operatorname{div}((p_N-p)t)=(p_N-p)\operatorname{div}t`$ in the sense of distributions. So $`\int(p_N-p)t\cdot\nabla w_N=-\int w_N(p_N-p)\operatorname{div}t\to0`$, because $`w_N`$ converges strongly on the support of $`t`$. Such $`t`$ are dense in the $`L^2`$ fields orthogonal to $`e`$, and $`(p_N-p)\nabla w_N`$ is bounded in $`L^2`$. Hence $`\int p_Nt\cdot q_N\to p\int t\cdot q`$ for every $`t\in L^2`$ with $`t\perp e`$ and compact support.

*Normal component.* Let $`J`$ be the 1-periodic Lipschitz function with $`J'=1_{[0,p)}-p`$ on $`(0,1)`$ and $`J(0)=0`$. Then $`\nabla[J(N\psi)]=N(p_N-p)\nabla\psi`$ on $`O`$. For $`\zeta\in C_c^\infty(O)`$, since $`\operatorname{div}\sigma_N=0`$,
$`\int\zeta(p_N-p)\nabla\psi\cdot\sigma_N=\frac1N\int\zeta\nabla[J(N\psi)]\cdot\sigma_N=-\frac1N\int J(N\psi)\nabla\zeta\cdot\sigma_N\to0`$. By density, $`\int p_N\eta\,e\cdot\sigma_N\to p\int\eta\,e\cdot\sigma`$ for all $`\eta\in L^2`$ with compact support.

*Conclusion.* On $`S`$ let $`t\perp e`$. Then $`t\cdot B_Nq_N=p_N(Bt)\cdot q_N`$ with $`Bt\perp e`$, so its weak limit is $`p(Bt)\cdot q=t\cdot B_*q`$. For the normal part let $`j_N=e\cdot(\sigma_N+\nabla u)=(1+p_Nb)\,e\cdot q_N`$, with weak limit $`j=e\cdot(\sigma+\nabla u)`$. Then $`e\cdot q_N=(1-p_N\frac b{1+b})j_N`$, and the normal component step (together with $`p_N\rightharpoonup p`$ for the fixed function $`e\cdot\nabla u`$) gives $`e\cdot q=(1-\frac{pb}{1+b})j=j/(1+b_*)`$. So $`e\cdot B_Nq_N=j_N-e\cdot q_N\rightharpoonup j-e\cdot q=b_*\,e\cdot q`$. Off $`S`$ the coefficient is fixed. Therefore $`B_Nq_N\rightharpoonup B_*q`$ weakly in $`L^2`$ and $`\sigma=\nabla w+B_*q`$. This field is divergence free, so $`w`$ solves (1.1) for $`B_*`$. The solution is unique, so the whole sequence converges, and (1.2) converges. $`\square`$

**Lemma 3 (realization).** Let $`0\lt \chi\lt \chi'`$.
(i) $`R(\chi)\le R(\chi')`$.
(ii) Let $`A`$ be a bounded measurable subset of $`\{x_3\le0\}`$ and $`A_1\subset A`$ measurable. Let $`B'`$ be the tensor design which is $`\chi I`$ on $`A\setminus A_1`$, and on $`A_1`$ has eigenvalue $`\chi`$ on the plane spanned by $`e_\rho,e_3`$ and $`\chi/2`$ in the azimuthal direction $`e_\varphi`$. Then $`F(B')\le R(\chi+1)`$.
(iii) If $`B`$ equals on a bounded measurable set $`S\subset\{x_3\le0\}`$ the matrix $`p\chi(I-e\otimes e)+\frac{p\chi}{1+(1-p)\chi}e\otimes e`$ with a constant unit vector $`e`$ and $`0\lt p\lt 1`$, and $`B=0`$ off $`S`$, then $`F(B)\le R(\chi)`$.

*Proof.* Solving (2.1) gives $`b_*=pb/(1+(1-p)b)`$. So one layering step turns a positive matrix $`B`$ with eigenvector $`e`$ into $`B_*`$ with

```math
pB_*^{-1}=B^{-1}+(1-p)\,e\otimes e. \tag{2.2}
```

(iii) is Lemma 2 for $`B=\chi1_SI`$, because every $`B_N`$ is a design with contrast $`\chi`$.
For (i) and (ii) let $`\mu=\frac{\chi'-\chi}{\chi'(\chi+3)}`$. Then $`0\lt 3\mu\lt 1`$, since $`3(\chi'-\chi)\lt \chi'(\chi+3)`$. Define $`p_1=1-\mu`$, $`p_1p_2=1-2\mu`$, $`p_1p_2p_3=1-3\mu`$, so $`p_j\in(0,1)`$. Start from $`\chi'I`$ and apply (2.2) with $`(p_1,e_1),(p_2,e_2),(p_3,e_3)`$ in the Cartesian directions. This gives matrices $`\chi'I=B^{(0)},B^{(1)},B^{(2)},B^{(3)}`$, all diagonal, and
$`(1-3\mu)(B^{(3)})^{-1}=\frac1{\chi'}I+(1-p_1)e_1\otimes e_1+p_1(1-p_2)e_2\otimes e_2+p_1p_2(1-p_3)e_3\otimes e_3=(\frac1{\chi'}+\mu)I`$. The definition of $`\mu`$ gives $`\frac{1-3\mu}\chi=\frac1{\chi'}+\mu`$, so $`B^{(3)}=\chi I`$.
*Claim.* For $`j=0,1,2,3`$ and all disjoint bounded measurable $`S,S'\subset\{x_3\le0\}`$, the tensor design $`B^{(j)}1_S+\chi'I1_{S'}`$ has $`F\le R(\chi')`$. For $`j=0`$ it is a design with contrast $`\chi'`$. If the claim holds for $`j`$, apply Lemma 2 with the set $`S`$ to $`B^{(j)}1_S+\chi'I1_{S'}`$ with direction $`e_{j+1}`$. Each $`B_N`$ has the form of the claim for $`j`$ with $`S`$ replaced by $`S\cap\{p_N=1\}`$. So the limit satisfies $`F\le R(\chi')`$, which is the claim for $`j+1`$.
With $`j=3`$, $`S'=\emptyset`$ we get (i). For (ii) let $`\chi'=\chi+1`$, $`S=A\setminus A_1`$ and take $`\chi I1_S+\chi'I1_{A_1\cap\{p_N=1\}}`$ with $`\psi=\varphi/2\pi`$ and $`p=\chi/(\chi+1)`$. The claim with $`j=3`$ and $`S'=A_1\cap\{p_N=1\}`$ bounds $`F`$ by $`R(\chi+1)`$. By Lemma 2 the limit $`N\to\infty`$ has on $`A_1`$ the eigenvalue $`p\chi'=\chi`$ on $`e_\varphi^\perp`$, and by (2.2) $`\frac1{b_*}=\frac1p(\frac1{\chi+1}+1-p)=\frac{\chi+1}\chi\cdot\frac2{\chi+1}=\frac2\chi`$ in the direction $`e_\varphi`$. $`\square`$

**Lemma 4 (positivity).** $`R(1)\gt 0`$.

*Proof.* Use Lemma 3 (iii) with $`\chi=1`$, a small ball $`S`$, and $`p\to0`$. On $`S`$, $`B=p\,(I-e\otimes e)+\frac p{2-p}e\otimes e=p(I-\frac12e\otimes e)+O(p^2)`$. The solution of (1.1) has $`\|\nabla w\|\le\|B\nabla u\|=O(p)`$, so $`T_B\nabla u=B\nabla u+O(p^2)`$ and

```math
F(B)=p\int_S\partial_a\Big|_{a=1}\sum_i\big(|\nabla u_i^a|^2-\tfrac12(e\cdot\nabla u_i^a)^2\big)dx+O(p^2).
```

The matrix with columns $`\nabla u_i^a`$ is $`r^{-3}(I-3\hat \xi\hat \xi^T)`$ with $`\xi=x-ae_3`$, $`\hat \xi=\xi/r`$. So $`\sum_i|\nabla u_i^a|^2=6r^{-6}`$ and $`\sum_i(e\cdot\nabla u_i^a)^2=(1+3(e\cdot\hat \xi)^2)r^{-6}`$, and the integrand is the derivative of $`Q(a)=\frac{11}2r^{-6}-\frac32(e\cdot \xi)^2r^{-8}`$. Take $`e=(1,0,1)/\sqrt2`$ and the point $`x_0=(40,0,0)`$. There $`\xi=(40,0,-a)`$, $`r^2=1600+a^2`$, $`(e\cdot \xi)^2=(40-a)^2/2`$, and

```math
Q'(1)=r^{-8}\Big[-33+\tfrac32\cdot39+\frac{6\cdot39^2}{1601}\Big]\gt 31\,r^{-8}\gt 0 .
```

By continuity the derivative is positive on a small ball $`S\subset\{x_3\lt 0\}`$ near $`x_0`$. So $`F(B)\gt 0`$ for small $`p`$, and $`R(1)\ge F(B)\gt 0`$. $`\square`$

Part (a) of the Theorem is Lemma 3 (i), Lemma 1 (ii) and Lemma 4.

## 3. Axial designs in the half-plane

Let $`A`$ be an axial design, $`\chi\gt 0`$. Use cylindrical coordinates $`(\rho,\varphi,z)`$ and the half-plane $`\Pi=\{\rho\gt 0\}`$. We write $`A`$ also for its section in $`\Pi`$, and $`\int`$ for $`\int d\rho\,dz`$. Let $`r^2=\rho^2+(z-1)^2`$ and

```math
f_0=\rho r^{-3},\quad f_0'=3\rho(z-1)r^{-5},\quad g_0=(z-1)r^{-3},\quad g_0'=\partial_ag_0^a|_{a=1}.
```

So $`u_1=f_0\cos\varphi`$, $`u_2=f_0\sin\varphi`$, $`u_3=g_0`$, and $`f_0'\lt 0`$ for $`z\lt 1`$.

Let $`\mathcal H`$ be the Hilbert space of functions $`X`$ on $`\Pi`$ with $`\|X\|^2=\langle X,X\rangle\lt \infty`$, where

```math
\langle X,Y\rangle=\int\rho\nabla X\cdot\nabla Y+\frac{XY}\rho,\qquad \langle X,Y\rangle_A=\chi\int_A\rho\nabla X\cdot\nabla Y+\frac{XY}\rho .
```

Then $`\int_{\mathbb R^3}|\nabla(X\cos\varphi)|^2=\pi\|X\|^2`$. Truncations of elements of $`\mathcal H`$ stay in $`\mathcal H`$. The fields for $`u_1,u_1'`$ are the gradients of $`f\cos\varphi`$ and $`\phi\cos\varphi`$ with

```math
f=f_0+h,\quad \phi=f_0'+v,\quad h,v\in\mathcal H,\qquad \langle h,X\rangle+\langle f,X\rangle_A=0,\quad \langle v,X\rangle+\langle\phi,X\rangle_A=0\quad(X\in\mathcal H). \tag{3.1}
```

Indeed (3.1) has unique solutions $`h,v\in\mathcal H`$ by Lax-Milgram. The coefficient $`\chi1_A`$ does not depend on $`\varphi`$. So $`h\cos\varphi`$ and $`v\cos\varphi`$ satisfy (1.1) for every $`X\in\dot H^1`$, because only the $`\cos\varphi`$ Fourier component of $`X`$ contributes to either side. By uniqueness in (1.1) they are the correctors of $`u_1`$ and $`u_1'`$. The dipole along $`e_2`$ gives the same with $`\sin\varphi`$. Let $`\alpha=1+\chi1_A`$ and $`\langle X,Y\rangle_\alpha=\langle X,Y\rangle+\langle X,Y\rangle_A`$.

**The layer potential.** Let $`\zeta(\rho,z)=f_0'(\rho,-|z|)`$ and $`\Phi=\zeta+v\in\mathcal H`$. Then $`\Phi=\phi`$ for $`z\le0`$. As $`f_0'`$ solves $`-\operatorname{div}(\rho\nabla f_0')+f_0'/\rho=0`$ for $`z\lt 0`$, integration by parts on both sides of $`z=0`$ gives $`\langle\zeta,X\rangle=\int_0^\infty s(\rho)X(\rho,0)d\rho`$ with

```math
s(\rho)=2\rho\,\partial_zf_0'(\rho,0)=\frac{6\rho^2(\rho^2-4)}{(1+\rho^2)^{7/2}} .
```

Together with (3.1), and since $`\zeta=f_0'`$ on $`A`$,

```math
\langle\Phi,X\rangle_\alpha=\int_0^\infty s(\rho)X(\rho,0)\,d\rho\qquad(X\in\mathcal H). \tag{3.2}
```

An antiderivative of $`s`$ is $`-2\rho^3(4+\rho^2)(1+\rho^2)^{-5/2}`$. So $`S_0:=\int_0^\infty|s|d\rho=\frac{256}{5^{5/2}}-2\lt 2.6`$. Also

```math
\|\zeta\|^2=\int_0^\infty s\,\zeta(\rho,0)d\rho=18\int_0^\infty\frac{\rho^3(4-\rho^2)}{(1+\rho^2)^6}d\rho=9\int_0^\infty\frac{t(4-t)}{(1+t)^6}dt=\frac32 .
```

**Lemma 5 (energy).** Let $`H=\|v\|^2+\langle\phi,\phi\rangle_A`$. Then $`H\le\frac32`$ and $`H=-\langle v,\zeta\rangle`$.

*Proof.* By Lemma 1 (i) the minimum over all of $`\dot H^1`$ for $`u=u_1'`$ is attained at the corrector, which is $`v\cos\varphi`$ as shown after (3.1). So the minimum does not change when only the functions $`y\cos\varphi`$ with $`y\in\mathcal H`$ are admitted. Dividing by $`\pi`$, $`H=\min_{y\in\mathcal H}\{\|y\|^2+\langle f_0'+y,f_0'+y\rangle_A\}`$, and $`y=-\zeta`$ gives $`H\le\|\zeta\|^2`$. By (3.1) with $`X=v`$, $`H=\langle\phi,\phi-v\rangle_A=\langle\phi,f_0'\rangle_A=\langle\phi,\zeta\rangle_A=-\langle v,\zeta\rangle`$. $`\square`$

**Lemma 6 (comparison).** We have $`f\ge0`$, $`|\phi|\le7f`$ on $`\{z\le0\}`$, and $`|\phi|\le26`$ on $`\{z\le0\}`$. These bounds hold for all $`\chi`$ and all axial $`A`$.

*Proof.* Let $`K`$ be the half disc $`\{r\lt \frac12\}`$ in $`\Pi`$. It lies in $`z\gt \frac12`$. The function $`V=v\cos\varphi`$ is harmonic in $`x_3\gt 0`$ and $`\int|\nabla V|^2=\pi\|v\|^2\le\frac32\pi`$. For $`|x-e_3|\le\frac12`$ the ball of radius $`\frac12`$ about $`x`$ lies in $`\{x_3\gt 0\}`$, so the mean value property gives $`|\nabla V(x)|\le(\pi/6)^{-1/2}(\frac32\pi)^{1/2}=3`$. As $`V=0`$ on the axis, $`|v|\le3\rho`$ on $`\bar K`$. In the same way $`|h|\le C_A\rho`$ on $`\bar K`$ with some constant depending on $`A`$.

*Sign of $`f`$.* Near the source $`f\ge\rho(r^{-3}-C_A)\gt 0`$. So $`f^-=\max(-f,0)`$ vanishes near the source, and $`f^-\le|h|`$ since $`f_0\ge0`$. Hence $`f^-\in\mathcal H`$ (away from the source $`f_0`$ has finite energy). As $`f_0`$ solves the homogeneous equation away from the source, $`\langle f_0,f^-\rangle=0`$, and (3.1) gives $`\langle f,f^-\rangle_\alpha=0`$. This equals $`-\langle f^-,f^-\rangle_\alpha`$, so $`f^-=0`$.

*Lower bound on $`\partial K`$.* Let $`r_+^2=\rho^2+(z+1)^2`$ and $`f_D=\rho(r^{-3}-r_+^{-3})`$, the potential above a grounded plane. In $`z\gt 0`$ the difference $`f-f_D=h+\rho r_+^{-3}`$ has finite energy, solves the homogeneous equation with coefficient 1, and equals $`f\ge0`$ on $`z=0`$. Testing with its negative part shows $`f\ge f_D`$ in $`z\gt 0`$. On $`\partial K`$, $`r=\frac12`$ and $`r_+\ge\frac32`$, so $`f\ge(8-\frac8{27})\rho=\frac{208}{27}\rho`$.

*Comparison outside $`K`$.* On $`\partial K`$, $`|f_0'|\le3\rho r^{-4}=48\rho`$, so $`|\phi|\le51\rho\le7\cdot\frac{208}{27}\rho\le7f`$. Let $`\iota=\pm1`$, $`Z=7f+\iota\phi`$ on $`\Pi\setminus K`$. Then $`Z\ge0`$ on $`\partial K`$. The function $`Z^-`$, extended by zero to $`K`$, lies in $`\mathcal H`$ because all four functions $`f_0,f_0',h,v`$ have finite energy off $`K`$. As before $`\langle Z,Z^-\rangle_\alpha=0`$, so $`Z^-=0`$. Next, $`|\phi|\le51\rho\le25.5`$ on $`\partial K`$. Let $`Y=(\iota\phi-26)^+`$ on $`\Pi\setminus K`$ and $`Y=0`$ on $`K`$. Then $`Y\in\mathcal H`$ and $`0=\langle\iota\phi,Y\rangle_\alpha=\int \alpha\rho|\nabla Y|^2+\alpha\iota\phi Y/\rho`$, where both terms are nonnegative. So $`Y=0`$. $`\square`$

**Lemma 7 (exact gain).** Let $`\phi^-=\max(-\phi,0)`$, $`\Gamma=\chi\int_A\frac{(\phi^-)^2}\rho`$. Then $`R(\chi+1)-F_\chi(A)\ \ge\ \frac{2\pi}7\,\Gamma`$.

*Proof.* Let $`A_1=A\cap\{\phi\lt 0\}`$ and let $`B'`$ be the tensor design of Lemma 3 (ii). It is axial with the same coefficients in the meridional directions. The field of $`u_3`$ has no azimuthal component, so it does not contribute to Lemma 1 (iii). For $`u_1`$ let $`\tilde f\cos\varphi`$ be the potential of $`B'`$ (with $`\tilde f-f_0\in\mathcal H`$). The azimuthal components of the two fields are $`-\tilde f\sin\varphi/\rho`$ and $`-\phi\sin\varphi/\rho`$. So by Lemma 1 (iii), with two horizontal orientations,

```math
F(B')-F_\chi(A)=2\cdot2\cdot\pi\int_{A_1}\Big(-\frac\chi2\Big)\frac{\tilde f\phi}{\rho^2}\rho\,d\rho dz=2\pi\chi\int_A\frac{\tilde f\phi^-}\rho .
```

We show $`\tilde f\ge f`$. Let $`\langle\cdot,\cdot\rangle_{\alpha'}`$ be the form of $`B'`$. For $`X\in\mathcal H`$, (3.1) for $`\tilde f`$ and for $`f`$ gives $`\langle \tilde f-f,X\rangle_{\alpha'}=\langle f,X\rangle_A-\langle f,X\rangle_{B'}=\frac\chi2\int_{A_1}fX/\rho`$, where $`\langle\cdot,\cdot\rangle_{B'}`$ is the part of the form that carries $`B'`$. With $`X=(\tilde f-f)^-`$ the left side is $`-\langle X,X\rangle_{\alpha'}\le0`$ and the right side is $`\ge0`$. So $`X=0`$. By Lemma 6, $`\tilde f\ge f\ge\phi^-/7`$ on $`A`$. With $`F(B')\le R(\chi+1)`$ the claim follows. $`\square`$

## 4. Uniform estimates

Write $`\Phi^\pm=\max(\pm\Phi,0)`$, so $`\Phi=\Phi^+-\Phi^-`$.

**Lemma 8 (truncation and logarithm).** For $`0\lt \tau\lt 26`$,

```math
\int_{\{\Phi^-\lt \tau\}}\alpha\rho|\nabla\Phi^-|^2\le\tau S_0,\qquad \int_{\{\tau\lt \Phi^-\lt 26\}}\alpha\rho\frac{|\nabla\Phi^-|^2}{\Phi^-}\le S_0\log\frac{26}\tau .
```

Consequently

```math
\chi\int_{A\cap\{\phi^-\gt \tau\}}|\nabla\phi^-|\,\le\Big(S_0\log\frac{26}\tau\cdot\frac\Gamma\tau\Big)^{1/2}. \tag{4.1}
```

*Proof.* Put $`X=\min(\Phi^-,\tau)`$ in (3.2): $`\int \alpha\rho\nabla\Phi^-\cdot\nabla X+\alpha\Phi^-X/\rho=-\int sX\le\tau S_0`$. Then put $`X=\log^+(\min(\Phi^-,26)/\tau)`$, which lies in $`\mathcal H`$ because $`\log^+t\le t`$ and $`X`$ is a Lipschitz function of $`\Phi^-`$ that vanishes at 0. This gives $`\int_{\{\tau\lt \Phi^-\lt 26\}}\alpha\rho|\nabla\Phi^-|^2/\Phi^-+\int \alpha\Phi^-X/\rho\le S_0\log(26/\tau)`$. All terms on the left are nonnegative. On $`A`$ we have $`\Phi=\phi`$ and $`\phi^-\le26`$, and the gradient vanishes a.e. on $`\{\phi^-=26\}`$. By Cauchy-Schwarz the left side of (4.1) is at most $`(\chi\int_{A\cap\{\tau\lt \phi^-\lt 26\}}\rho|\nabla\phi^-|^2/\phi^-)^{1/2}(\chi\int_{A\cap\{\phi^-\gt \tau\}}\phi^-/\rho)^{1/2}`$, and the last integral is at most $`\Gamma/\tau`$. $`\square`$

**Hyperbolic distance.** Let $`\ell(\rho,z)`$ be the distance from $`(1,0)`$ in the metric $`|dx|/\rho`$ on $`\Pi`$. Then $`|\nabla\ell|=1/\rho`$ a.e. and $`\ell(\rho,0)=|\log\rho|`$. The circle $`\{\ell=t\}`$ is a Euclidean circle of radius $`\sinh t`$, and with $`d\rho dz=\rho^2dA_{hyp}`$ we get for nonnegative functions $`q`$ of $`\ell`$

```math
\int_\Pi\frac{q(\ell)}\rho\,d\rho dz=\int_0^\infty q(t)\,2\pi\sinh t\,dt, \tag{4.2}
```

because $`\int_{\ell=t}\rho\,ds_{hyp}`$ is the Euclidean length $`2\pi\sinh t`$.

**Lemma 9 (decay).** There is a number $`C_1`$, independent of $`A`$ and $`\chi`$, with

```math
\int \alpha\,e^{\frac32\ell}\Big(\rho|\nabla\Phi|^2+\frac{\Phi^2}\rho\Big)\le C_1 .
```

*Proof.* Let $`\kappa=\frac34`$, $`\omega=\min(\ell,k)`$ with an integer $`k\ge1`$, $`Y=e^{\kappa\omega}\Phi`$. The function $`X=e^{2\kappa\omega}\Phi`$ lies in $`\mathcal H`$ because $`\omega`$ is bounded and $`|\nabla\omega|\le1/\rho`$. The identity $`\nabla\Phi\cdot\nabla(e^{2\kappa\omega}\Phi)=|\nabla Y|^2-\kappa^2|\nabla\omega|^2Y^2`$ and (3.2) give

```math
\int \alpha\Big(\rho|\nabla Y|^2+(1-\kappa^2)\frac{Y^2}\rho\Big)\le\int_0^\infty|s|e^{\kappa\omega}|Y(\rho,0)|d\rho\le\Big(\int_0^\infty s^2e^{2\kappa|\log\rho|}d\rho\Big)^{1/2}\Big(\int_0^\infty Y(\rho,0)^2d\rho\Big)^{1/2}.
```

The first factor is finite, as $`s=O(\rho^2)`$ at 0 and $`s=O(\rho^{-3})`$ at infinity. For the second, $`\int Y(\rho,0)^2d\rho\le\int_{z\lt 0}2|YY_z|\le\|Y\|^2`$. So $`\|Y\|_\alpha\le C`$ with $`C`$ independent of $`k,A,\chi`$. Finally $`e^{\kappa\omega}\nabla\Phi=\nabla Y-\kappa Y\nabla\omega`$. Let $`k\to\infty`$. $`\square`$

For $`A=\emptyset`$ we have $`\Phi=\zeta`$. So the same bound holds for $`\zeta`$, and for $`v=\Phi-\zeta`$ with $`\alpha`$ replaced by 1 and a larger constant.

**Cutoffs.** For $`L\ge1`$ let $`U_L=1`$ for $`\ell\le L`$, $`U_L=L+1-\ell`$ for $`L\le\ell\le L+1`$, $`U_L=0`$ for $`\ell\ge L+1`$. It has compact support in $`\Pi`$ and $`\rho|\nabla U_L|\le1`$. By (4.2)

```math
\int\rho|\nabla U_L|^2+\frac{U_L^2}\rho\le c_L:=4\pi\cosh(L+1),\qquad \int_{\{\ell\gt L\}}\frac{e^{-\frac32\ell}}\rho\le2\pi e^{-L/2}. \tag{4.3}
```

By $`o_L`$ we denote numbers, possibly different at each place, that depend only on $`L`$ and tend to 0 as $`L\to\infty`$. By Lemma 9, (4.3) and Cauchy-Schwarz

```math
\int\rho|\nabla\Phi^\pm||\nabla U_L|\le o_L,\qquad\int\rho|\nabla v||\nabla U_L|\le o_L. \tag{4.4}
```

**Lemma 10 (positive part).** $`-\langle\phi^+,U_L\rangle_A\le o_L`$.

*Proof.* Let $`\theta=\min(\Phi^+/\tau,1)`$ with $`\tau\gt 0`$, and $`X=(1-U_L)\theta`$. Then $`X\in\mathcal H`$, since $`\theta\le\Phi^+/\tau`$ and $`|\nabla X|\le|\nabla\theta|+\theta/\rho`$. In (3.2)

```math
\int \alpha\rho\,\theta\,\nabla\Phi^+\cdot\nabla(1-U_L)+\int \alpha\rho(1-U_L)\nabla\Phi^+\cdot\nabla\theta+\int\frac{\alpha\Phi^+X}\rho=\int sX(\rho,0)d\rho\le\int_{|\log\rho|\gt L}|s|d\rho=o_L .
```

The second and third terms are nonnegative. Let $`\tau\to0`$. Then $`\theta\to1`$ on $`\{\Phi^+\gt 0\}`$, and by dominated convergence $`-\int \alpha\rho\nabla\Phi^+\cdot\nabla U_L\le o_L`$. Subtract the part with coefficient 1 using (4.4). This gives $`-\chi\int_A\rho\nabla\phi^+\cdot\nabla U_L\le o_L`$. The remaining part $`-\chi\int_A\phi^+U_L/\rho`$ of $`-\langle\phi^+,U_L\rangle_A`$ is $`\le0`$. $`\square`$

## 5. Proof of part (b)

Assume (b) is false. Then there are $`\chi_n\to\infty`$ with $`\chi_n\log\chi_n\,[R(\chi_n+1)-R_{ax}(\chi_n)]\to0`$. Choose axial designs $`A_n`$ with $`F_{\chi_n}(A_n)\ge R_{ax}(\chi_n)-\chi_n^{-2}`$. All objects of Sections 3 and 4 now carry the index $`n`$, which we often omit. By Lemma 7

```math
\Gamma_n\le\frac{\varepsilon_n}{\chi_n\log\chi_n},\qquad\varepsilon_n\to0, \tag{5.1}
```

and by enlarging $`\varepsilon_n`$ we may assume $`\varepsilon_n\ge1/\log\chi_n`$. In the following $`o(1)`$ is meant for $`n\to\infty`$ with $`L`$ (and $`L'`$) fixed.

**Step 1.** *For every fixed $`L`$: $`\int v_nU_L/\rho\le o_L+o(1)`$.*
By (3.1) with $`X=U_L`$ and (4.4),

```math
\int\frac{vU_L}\rho\le\langle v,U_L\rangle+o_L=-\langle\phi,U_L\rangle_A+o_L=\langle\phi^-,U_L\rangle_A-\langle\phi^+,U_L\rangle_A+o_L .
```

The $`\phi^+`$ term is $`\le o_L`$ by Lemma 10. It remains to show $`\langle\phi^-,U_L\rangle_A\le o(1)`$. First,
$`\chi\int_A\phi^-U_L/\rho\le\Gamma^{1/2}(\chi c_L)^{1/2}\le(c_L\varepsilon_n/\log\chi_n)^{1/2}\to0`$.
Second, let $`\tau_n=\sqrt{\varepsilon_n}/\chi_n`$. Since $`\rho|\nabla U_L|\le1`$, (4.1) and (5.1) give

```math
\chi\int_{A\cap\{\phi^-\gt \tau_n\}}\rho|\nabla\phi^-||\nabla U_L|\le\Big(S_0\log\frac{26\chi_n}{\sqrt{\varepsilon_n}}\cdot\frac{\varepsilon_n}{\chi_n\log\chi_n}\cdot\frac{\chi_n}{\sqrt{\varepsilon_n}}\Big)^{1/2}=\Big(S_0\sqrt{\varepsilon_n}\,\frac{\log(26\chi_n/\sqrt{\varepsilon_n})}{\log\chi_n}\Big)^{1/2}\to0,
```

because $`\varepsilon_n^{-1/2}\le(\log\chi_n)^{1/2}`$ makes the last quotient bounded. Third, by Lemma 8 and Cauchy-Schwarz

```math
\chi\int_{A\cap\{\phi^-\lt \tau_n\}}\rho|\nabla\phi^-||\nabla U_L|\le(\tau_nS_0)^{1/2}(\chi_nc_L)^{1/2}=(S_0\,c_L)^{1/2}\varepsilon_n^{1/4}\to0 .
```

On $`\{\phi^-=\tau_n\}`$ the gradient vanishes a.e. This proves Step 1.

**Step 2.** *The negative part $`v_n^-=\max(-v_n,0)`$ tends to 0 in $`L^2_{loc}(\Pi)`$.*
Fix $`L'`$ and let $`\eta=U_{L'}`$. Test (3.1) with $`X=\eta^2v^-`$. Since $`\nabla v^-\cdot\nabla(\eta^2v^-)=|\nabla(\eta v^-)|^2-(v^-)^2|\nabla\eta|^2`$,

```math
\|\eta v^-\|^2=\int\rho(v^-)^2|\nabla\eta|^2+\chi\int_A\Big(\rho\nabla\phi\cdot\nabla(\eta^2v^-)+\frac{\phi\,\eta^2v^-}\rho\Big).
```

The first term is $`\le\int_{\ell\gt L'}v^2/\rho\le o_{L'}`$ by Lemma 9. The integrand over $`A`$ vanishes unless $`v\lt 0`$. There $`\phi=f_0'+v\lt f_0'\lt 0`$, so $`\phi^-\ge|f_0'|`$, $`v^-\le\phi^-`$ and $`\nabla v^-=\nabla f_0'-\nabla\phi`$. The term with $`\phi\eta^2v^-`$ is $`\le0`$, and

```math
\rho\nabla\phi\cdot\nabla(\eta^2v^-)\le\rho\eta^2|\nabla\phi||\nabla f_0'|+2\rho\eta|\nabla\eta|\,\phi^-|\nabla\phi| .
```

The second term integrates over $`\chi\int_A`$ to at most $`\chi\int_{A\cap\{\ell\gt L'\}}(\rho|\nabla\phi|^2+\phi^2/\rho)\le o_{L'}`$ by Lemma 9. On the compact set $`\operatorname{supp}\eta\cap\{z\le0\}`$ we have $`\rho^2|\nabla f_0'|^2\le C_{L'}(f_0')^2\le C_{L'}(\phi^-)^2`$ where $`v\lt 0`$. So the first term contributes at most $`(\chi\int_A\rho|\nabla\phi|^2)^{1/2}(C_{L'}\Gamma)^{1/2}\le(\frac32C_{L'}\Gamma_n)^{1/2}\to0`$. Hence $`\limsup_n\|U_{L'}v_n^-\|^2\le o_{L'}`$. For a compact set $`E\subset\Pi`$ and all large $`L'`$, $`\int_E(v_n^-)^2\le C_E\|U_{L'}v_n^-\|^2`$. Let $`n\to\infty`$ and then $`L'\to\infty`$.

**Step 3.** *$`v_n\rightharpoonup0`$ in $`\mathcal H`$, and $`H_n\to0`$.*
By Lemma 5, $`\|v_n\|^2\le\frac32`$. Let $`v_\infty`$ be a weak limit of a subsequence. The convergence is strong in $`L^2_{loc}(\Pi)`$, so $`v_\infty\ge0`$ by Step 2. By Step 1, $`\int_{\ell\lt L}v_\infty/\rho\le\int v_\infty U_L/\rho=\lim\int v_nU_L/\rho\le o_L`$. Let $`L\to\infty`$: $`\int_\Pi v_\infty/\rho=0`$, so $`v_\infty=0`$. Every subsequence has such a further subsequence, so $`v_n\rightharpoonup0`$. By Lemma 5, $`H_n=-\langle v_n,\zeta\rangle\to0`$, because $`\zeta`$ is a fixed element of $`\mathcal H`$.

**Step 4 (horizontal dipoles).** The contribution of $`u_1`$ to $`F`$ is $`2\int\nabla u_1'\cdot T\nabla u_1\le2(\int\nabla u_1'\cdot T\nabla u_1')^{1/2}(\int\nabla u_1\cdot T\nabla u_1)^{1/2}=2(\pi H_n)^{1/2}(\int\nabla u_1\cdot T\nabla u_1)^{1/2}`$ by Lemma 1 (i). The last factor is bounded by Lemma 1 (ii). So this contribution tends to 0, and so does that of $`u_2`$.

**Step 5 (vertical dipole).** We show $`W_n:=\int\nabla u_3\cdot T\nabla u_3\to0`$. By Lemma 1 (i) and rotation symmetry

```math
W_n\le2\pi\Big\{\chi_n\int_{A_n}\rho|\nabla y|^2+\int\rho|\nabla(y-g_0)|^2\Big\}
```

for every $`y`$ with $`y-g_0`$ of finite energy. Fix $`0\lt \delta\lt \frac12`$. Let $`\lambda=\lambda_1(\rho)\lambda_2`$, where $`\lambda_1=0`$ for $`\rho\le\delta^2`$, $`\lambda_1=1`$ for $`\rho\ge\delta`$, $`\lambda_1=\log(\rho/\delta^2)/\log(1/\delta)`$ in between, and $`\lambda_2=\min(1,\max(0,2-\delta\sqrt{\rho^2+z^2}))`$. Let $`\beta(z)`$ be smooth, $`\beta=1`$ for $`z\le\frac14`$, $`\beta=0`$ for $`z\ge\frac12`$, $`0\le\beta\le1`$. For $`z\lt \frac12`$ let $`\eta_n=\min(1,\max(0,\phi_n/f_0'))`$, so $`1-\eta_n=\min(1,\max(0,v_n/|f_0'|))`$. Take

```math
y=g_0\,(1-\beta(1-\lambda\eta_n)).
```

*Vacuum term.* $`y-g_0=-g_0\beta(1-\lambda)-g_0\beta\lambda(1-\eta_n)`$. The first function does not depend on $`n`$. On the support of $`\beta`$, $`|g_0|\le Cr^{-2}`$, $`|\nabla g_0|\le Cr^{-3}`$, and $`r\ge\frac12`$. Its energy is at most

```math
C\int_{\{\rho\lt \delta\}\cup\{\sqrt{\rho^2+z^2}\gt 1/\delta\},\,z\lt 1/2}\rho\,(r^{-6}+r^{-4}1_{1/4\lt z\lt 1/2})+C\int\rho\,r^{-4}(|\nabla\lambda_1|^2+|\nabla\lambda_2|^2)\ \le\ \frac C{\log(1/\delta)}+C\delta ,
```

where $`\int\rho|\lambda_1'|^2d\rho=1/\log(1/\delta)`$ and $`|\nabla\lambda_2|\le\delta`$ on a set where $`\sqrt{\rho^2+z^2}\in[1/\delta,2/\delta]`$. The second function lives on the compact set $`\rho\ge\delta^2`$, $`\sqrt{\rho^2+z^2}\le2/\delta`$, $`z\le\frac12`$, where $`|f_0'|`$ is bounded below by a positive constant. So its energy is at most $`C_\delta\|v_n\|^2\le C_\delta H_n\to0`$.
*Term on $`A_n`$.* There $`\beta=1`$, $`y=g_0\lambda\eta_n`$. On the same compact set $`\eta_n^2\le\phi_n^2/(f_0')^2\le C_\delta\phi_n^2`$, and $`|\nabla\eta_n|\le C_\delta(|\nabla\phi_n|+|\phi_n|)`$ a.e. So $`\chi_n\int_{A_n}\rho|\nabla y|^2\le C_\delta\langle\phi_n,\phi_n\rangle_{A_n}\le C_\delta H_n\to0`$.
So $`\limsup W_n\le C/\log(1/\delta)+C\delta`$ for every small $`\delta`$, that is $`W_n\to0`$. As in Step 4 the contribution of $`u_3`$ to $`F`$ is at most $`2W_n^{1/2}(\int\nabla u_3'\cdot T\nabla u_3')^{1/2}\le CW_n^{1/2}\to0`$.

**Conclusion.** $`\limsup F_{\chi_n}(A_n)\le0`$, so $`\limsup R_{ax}(\chi_n)\le0`$. By part (a), $`R(\chi_n+1)-R_{ax}(\chi_n)\ge R(1)-o(1)`$ is bounded below by a positive number. This contradicts the choice of $`\chi_n`$. $`\square`$

## 6. Remarks

1. No container, volume, connectedness or feature size enters. The designs $`A_n`$ may be unbounded in the limit and may touch the axis and the plane $`z=0`$. The estimates of Section 4 are uniform for this reason.
2. The proof gives no explicit contrast at which the gap is strict, and no lower bound for the first such contrast.
3. It is not proved that the gap is strict for every large $`\chi`$, nor what happens at moderate contrast. For small $`\chi`$ public issue #12539 of the Physics Commons shows $`0\le R-R_{ax}=O(\chi^8)`$ with both suprema equal to $`\pi\chi^7/69672960+O(\chi^8)`$. This is compatible with the Theorem.
4. Since $`\sum1/(n\log^2n)`$ converges, (c) also gives $`R(n)-R_{ax}(n)\gt 1/(n\log^2n)`$ for infinitely many integers $`n`$.
