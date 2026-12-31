# The Robin eigenvalue ratio can increase on convex domains

## 0. Statement

For a bounded Lipschitz domain $`\Omega\subset\mathbb R^d`$ and $`\alpha\gt 0`$ let $`\lambda_k(\Omega,\alpha)`$ be the eigenvalues, in increasing order with multiplicity, of the form

```math
q_\alpha[u]=\int_\Omega|\nabla u|^2+\alpha\int_{\partial\Omega}u^2,\qquad u\in H^1(\Omega),
```

that is of $`-\Delta`$ with $`\partial_\nu u+\alpha u=0`$. Put $`R_\Omega(\alpha)=\lambda_2(\Omega,\alpha)/\lambda_1(\Omega,\alpha)`$.
The question (Dai and Sun, arXiv 2609.23544, Question 4.6, end of Section 4) is: "If $`\Omega\subset\mathbb R^n`$ is a bounded convex domain, is $`\alpha\mapsto\mathcal R_\Omega(\alpha)`$ strictly decreasing on $`(0,+\infty)`$?" The answer is no in every dimension $`n\ge2`$.

Notation. $`T=\{(p,q):p,q\gt 0,\ p+q\lt \pi\}`$. For $`0\lt e\lt \pi`$ let

```math
\Omega_e=\{(p,q):p,q\gt 0,\ e\lt p+q\lt \pi\}.
```

This is a convex trapezoid, a right isosceles triangle with a small corner cut off at the right angle. The side on $`p+q=e`$ is called the cut side $`\Gamma`$. The inradius of $`T`$ is $`r=\pi(1-1/\sqrt2)`$ and the incenter is $`(r,r)`$. For $`m\ge0`$ put $`\Omega_{e,m}=\Omega_e\times(0,2r)^m`$, a convex polytope in $`\mathbb R^{m+2}`$, with $`\Omega_{e,0}=\Omega_e`$.

**Theorem 1.** Let $`0\lt e\le 1/100`$ and $`m\ge0`$. There is $`\alpha_0\gt 0`$ such that $`R_{\Omega_{e,m}}`$ is strictly increasing on $`(\alpha_0,\infty)`$. Hence $`R(a)\lt R(b)`$ for all $`\alpha_0\lt a\lt b`$.

**Theorem 2.** In every dimension $`d\ge2`$ there are a bounded strictly convex domain with $`C^\infty`$ boundary and numbers $`0\lt a\lt b`$ with $`R(a)\lt R(b)`$.

**Theorem 3 (an explicit pair).** Let $`Q`$ be the open convex trapezoid with vertices $`(\pm25,0)`$ and $`(\pm10,36)`$. Then

```math
R_Q(1)\lt 2.4024\lt 2.4029\lt R_Q(b)\qquad\text{for every }b\ge1000 .
```

Theorems 1 and 2 are proved by hand, with a few constants evaluated by exact interval arithmetic. Theorem 3 is independent of them. Its proof is computer assisted (Section 8), and it answers the question without any limit $`\alpha\to\infty`$.

The plan for Theorem 1 is as follows. For large $`\alpha`$ one has $`\lambda_k(\alpha)=\lambda_k-D_k/\alpha+o(1/\alpha)`$, where $`\lambda_k`$ is the Dirichlet eigenvalue and $`D_k`$ the boundary integral of $`|\partial_\nu u_k|^2`$. So the sign of $`D_2/\lambda_2-D_1/\lambda_1`$ decides. On a polygon with an inscribed circle of radius $`r`$ this difference is exactly zero, because $`D_k=2\lambda_k/r`$ for every $`k`$ (Métras, arXiv 1705.06198, proof of Corollary 1). Cutting the corner breaks the tie, and it does so in favour of $`D_2/\lambda_2`$, because the first eigenfunction has much more flux on the short cut side than the second one.

Conventions. "Symmetric" and "antisymmetric" refer to the reflection $`(p,q)\mapsto(q,p)`$, which maps $`\Omega_e`$ to itself. $`\|\cdot\|`$ is the $`L^2`$ norm. Unless a parameter $`\alpha`$ is written, eigenvalues are Dirichlet eigenvalues. $`(\rho,\theta)`$ are polar coordinates at the origin, $`p=\rho\cos\theta`$, $`q=\rho\sin\theta`$.

## 1. The uncut triangle and the order of the eigenvalues

**Lemma 1.** The Dirichlet eigenvalues of $`T`$ are $`j^2+k^2`$ with integers $`j\gt k\ge1`$, with multiplicity. The eigenfunction of $`(j,k)`$ is symmetric if $`j-k`$ is odd and antisymmetric if $`j-k`$ is even. So the symmetric eigenvalues start with $`5,13`$ and the antisymmetric ones with $`10,20`$. Normalized eigenfunctions for $`5`$ and $`10`$ are

```math
\varphi_1=\tfrac2\pi(\sin p\sin2q+\sin2p\sin q)=\tfrac4\pi\sin p\sin q(\cos p+\cos q),\qquad \varphi_2=\tfrac2\pi(\sin p\sin3q-\sin3p\sin q).
```

*Proof.* Extend a Dirichlet eigenfunction $`u`$ of $`T`$ to the square $`(0,\pi)^2`$ by $`u(p,q)=-u(\pi-q,\pi-p)`$, the odd reflection across $`p+q=\pi`$. The extension is a Dirichlet eigenfunction of the square. Conversely, a Dirichlet eigenfunction of the square that is odd under this reflection vanishes on $`p+q=\pi`$ and restricts to a Dirichlet eigenfunction of $`T`$. The functions $`s_{jk}=\sin jp\sin kq`$ are a complete orthogonal system on the square, and the map $`f(p,q)\mapsto f(\pi-q,\pi-p)`$ sends $`s_{jk}`$ to $`(-1)^{j+k}s_{kj}`$. So the odd functions are spanned by $`s_{jk}-(-1)^{j+k}s_{kj}`$. This is $`s_{jk}+s_{kj}`$ if $`j+k`$ is odd, which is symmetric, and $`s_{jk}-s_{kj}`$ if $`j+k`$ is even, which is antisymmetric and zero for $`j=k`$. The numbers $`j^2+k^2`$ with $`j-k`$ odd are $`5,13,17,\dots`$ and those with $`j-k`$ even and positive are $`10,20,26,\dots`$. The norm on $`T`$ satisfies $`2\int_T(s_{jk}\pm s_{kj})^2=\int_{(0,\pi)^2}(s_{jk}\pm s_{kj})^2=2(\pi/2)^2`$, which gives the factor $`2/\pi`$. $`\square`$

**Lemma 2.** Let $`0\lt e\le1/100`$ and $`\sigma=1-e/\pi`$. Let $`\lambda_1^{+}\le\lambda_2^{+}\le\dots`$ and $`\lambda_1^-\le\lambda_2^-\le\dots`$ be the Dirichlet eigenvalues of $`\Omega_e`$ in the symmetric and in the antisymmetric class. Then

```math
5\lt \lambda_1^+\le5\sigma^{-2}\le5.04,\qquad 10\lt \lambda_1^-\le10\sigma^{-2}\le10.07,\qquad \lambda_2^+\ge13,\qquad\lambda_2^-\ge20.
```

So $`\lambda_1:=\lambda_1^+`$ and $`\lambda_2:=\lambda_1^-`$ are the first and the second Dirichlet eigenvalue of $`\Omega_e`$. Both are simple. Further, $`\lambda_2`$ is the lowest Dirichlet eigenvalue of $`D_e=\Omega_e\cap\{p\gt q\}`$. The antisymmetric eigenfunction $`u_2`$ can be chosen positive in $`D_e`$, and $`u_1`$ positive in $`\Omega_e`$.

*Proof.* Extension by zero embeds each symmetry class of $`H^1_0(\Omega_e)`$ in the same class of $`H_0^1(T)`$. By min-max and Lemma 1 this gives the lower bounds $`\lambda_1^+\ge5`$, $`\lambda_1^-\ge10`$, $`\lambda_2^+\ge13`$, $`\lambda_2^-\ge20`$. The first two are strict, since equality would give an eigenfunction of $`T`$ that vanishes on an open set. For the upper bounds let $`H`$ be the homothety with centre $`(\pi,0)`$ and ratio $`\sigma`$. The point $`(\pi,0)`$ is a vertex of $`T`$ and of $`D_0=T\cap\{p\gt q\}`$, and these sets are convex, so $`H`$ maps each of them into itself. For $`(p,q)\in T`$ the image has coordinate sum $`\pi-\sigma(\pi-p-q)\gt \pi-\sigma\pi=e`$. Hence $`H(T)\subset\Omega_e`$ and $`H(D_0)\subset D_e`$. An antisymmetric function in $`H_0^1(\Omega_e)`$ vanishes on $`p=q`$, so the antisymmetric class is $`H^1_0(D_e)`$ with odd reflection, and $`\lambda_1^-`$ is the lowest Dirichlet eigenvalue of $`D_e`$. In the same way $`10`$ is the lowest eigenvalue of $`D_0`$. Domain monotonicity and scaling give $`\lambda_1^+\le\lambda_1(H(T))`$ (the lowest eigenvalue of $`\Omega_e`$ is symmetric, because its positive eigenfunction is) $`=5\sigma^{-2}`$ and $`\lambda_1^-\le10\sigma^{-2}`$. The numbers $`5.04`$ and $`10.07`$ are checked in `verify.py`. The lowest Dirichlet eigenvalue of a connected open set is simple with a positive eigenfunction. This gives the rest. $`\square`$

From now on $`u_1,u_2`$ are these eigenfunctions with $`\|u_k\|=1`$ on $`\Omega_e`$.

## 2. Regularity, Green and Rellich identities

**Lemma 3.** Let $`u`$ be a Dirichlet eigenfunction of a convex polygon $`P`$ with eigenvalue $`\lambda`$. Then $`u`$ is smooth on $`\overline P`$ without the vertices, $`\nabla u`$ is bounded, and

(a) $`\int_P\nabla u\cdot\nabla v=\lambda\int_Puv+\int_{\partial P}(\partial_\nu u)v`$ for every $`v\in H^1(P)`$,

(b) $`\int_{\partial P}(x\cdot\nu)|\partial_\nu u|^2=2\lambda\int_Pu^2`$, for every choice of the origin.

*Proof.* Odd reflection across an open side extends $`u`$ to an eigenfunction in a neighbourhood of each point of that side, so $`u`$ is smooth up to the open sides. Let $`V`$ be a vertex with angle $`\omega\lt \pi`$, and let $`(s,\vartheta)`$ be polar coordinates at $`V`$ in the sector $`0\lt \vartheta\lt \omega`$, $`s\lt s_0`$, with $`s_0`$ so small that the sector lies in $`P`$ and $`\sqrt\lambda s_0\le1`$. Put $`\nu_n=n\pi/\omega`$ and $`a_n(s)=\frac2\omega\int_0^\omega u\sin(\nu_n\vartheta)d\vartheta`$. Then $`a_n`$ solves the Bessel equation $`a''+a'/s+(\lambda-\nu_n^2/s^2)a=0`$, and $`\int_0^{s_0}(a_n'^2+\nu_n^2a_n^2/s^2)s\,ds\lt \infty`$ because $`u\in H^1_0`$. The solutions that are singular at $`0`$ behave like $`s^{-\nu_n}`$ and violate this. So $`a_n(s)=c_nJ_{\nu_n}(\sqrt\lambda s)`$. For $`0\lt t\le1`$ and $`\nu\ge1`$ the power series gives $`\frac34\frac{(t/2)^\nu}{\Gamma(\nu+1)}\le J_\nu(t)\le\frac{(t/2)^\nu}{\Gamma(\nu+1)}`$ and $`|J_\nu'(t)|\le \frac{2\nu}{t}\frac{(t/2)^{\nu}}{\Gamma(\nu+1)}`$. Eigenfunctions are bounded, so $`|a_n(s_0)|\le2\sup|u|`$ for all $`n`$. Dividing the upper bound at $`s`$ by the lower bound at $`s_0`$ gives $`|a_n(s)|=|a_n(s_0)|\,|J_{\nu_n}(\sqrt\lambda s)/J_{\nu_n}(\sqrt\lambda s_0)|\le\frac83\sup|u|\,(s/s_0)^{\nu_n}`$. The factor $`\frac83`$ does not depend on $`n`$, because the numbers $`\Gamma(\nu_n+1)`$ and $`(\sqrt\lambda/2)^{\nu_n}`$ cancel. The derivative is treated in the same way with the bound for $`J_\nu'`$. It follows that $`|a_n(s)|+\frac{s}{\nu_n}|a_n'(s)|\le C(s/s_0)^{\nu_n}`$ with $`C`$ independent of $`n`$. For $`s\le s_0/2`$ the series for $`\nabla u`$ converges absolutely and $`|\nabla u|\le C'\sum_n\nu_n s^{-1}(s/s_0)^{\nu_n}\le C''s^{\pi/\omega-1}`$, where $`C''`$ is finite because $`\sum_n\nu_n2^{-(\nu_n-\nu_1)}\lt \infty`$. This is bounded because $`\pi/\omega\gt 1`$ at every vertex of a convex polygon.

(a) Take first $`v\in C^\infty(\overline P)`$. Remove from $`P`$ the discs of radius $`\epsilon`$ around the vertices and use the divergence theorem for $`v\nabla u`$. The arcs contribute $`O(\epsilon)`$, since $`\nabla u`$ is bounded. Let $`\epsilon\to0`$. Both sides are continuous in $`v`$ for the $`H^1`$ norm, because $`\partial_\nu u`$ is bounded and the trace map is continuous. Smooth functions are dense in $`H^1(P)`$, so (a) holds for all $`v\in H^1(P)`$.

(b) In dimension two one has

```math
\operatorname{div}\big((x\cdot\nabla u)\nabla u-\tfrac12|\nabla u|^2x\big)=(x\cdot\nabla u)\Delta u=-\lambda\,x\cdot\nabla(u^2/2)=-\lambda\operatorname{div}(xu^2/2)+\lambda u^2 .
```

Integrate over $`P`$ without the small discs and let $`\epsilon\to0`$. On the sides $`u=0`$ and $`\nabla u=(\partial_\nu u)\nu`$, so the boundary term is $`\frac12\int_{\partial P}(x\cdot\nu)|\partial_\nu u|^2`$. $`\square`$

**Lemma 4.** Put $`D_k=\int_{\partial\Omega_e}|\partial_\nu u_k|^2`$, $`S_k=\int_\Gamma|\partial_\nu u_k|^2`$, $`h=(2r-e)/\sqrt2`$ and $`\eta=(h-r)/r`$. Then $`\eta\gt 0`$ for $`e\lt \pi(3-2\sqrt2)=0.539\ldots`$, and

```math
D_k=\frac{2\lambda_k}r-\eta S_k,\qquad k=1,2.
```

*Proof.* Take the incenter $`(r,r)`$ as the origin in Lemma 3(b). On the three sides that belong to $`\partial T`$ one has $`x\cdot\nu=r`$. On $`\Gamma`$ the outward normal is $`-(1,1)/\sqrt2`$, so $`x\cdot\nu=(2r-(p+q))/\sqrt2=(2r-e)/\sqrt2=h`$. Hence $`r(D_k-S_k)+hS_k=2\lambda_k`$. Finally $`\sqrt2(h-r)=(2-\sqrt2)r-e=\pi(3-2\sqrt2)-e`$. $`\square`$

## 3. The first eigenfunction has a large flux on the cut side

**Lemma 5.** For $`0\lt e\le1/100`$ one has $`S_1\ge1.42\,e^3`$.

*Proof.* Let $`\delta=\lambda_1-5`$. By Lemma 2, $`0\lt \delta\le5\sigma^{-2}-5`$. Extend $`u_1`$ by zero to $`T`$ and write $`u_1=c\varphi_1+z`$ with $`z\perp\varphi_1`$ in $`L^2(T)`$. Here $`c\gt 0`$, since both functions are positive. $`z`$ is symmetric, belongs to $`H_0^1(T)`$ and is orthogonal to $`\varphi_1`$ also for the Dirichlet form. By Lemma 1, $`\|\nabla z\|^2\ge13\|z\|^2`$. Therefore

```math
\delta=\|\nabla u_1\|^2-5\|u_1\|^2=\|\nabla z\|^2-5\|z\|^2\ge\tfrac8{13}\|\nabla z\|^2\quad\text{and}\quad\delta\ge8\|z\|^2=8(1-c^2).
```

So $`c^2\ge1-\delta/8`$. On the corner triangle $`K=\{p,q\gt 0,p+q\lt e\}`$ one has $`u_1=0`$, so $`\nabla z=-c\nabla\varphi_1`$ there, and

```math
\delta\ge\tfrac8{13}c^2G,\qquad G=\int_K|\nabla\varphi_1|^2.
```

Lower bound for $`G`$. Let $`f=\frac\pi2\varphi_1=\sin p\sin2q+\sin2p\sin q`$ and $`0\lt p,q\lt e`$. With $`\sin x\ge x-x^3/6`$ and $`\cos x\ge1-x^2/2`$,

```math
\partial_pf=\cos p\sin2q+2\cos2p\sin q\ge2q\big(1-\tfrac{e^2}2-\tfrac{2e^2}3\big)+2q\big(1-2e^2-\tfrac{e^2}6\big)=4q\big(1-\tfrac53e^2\big).
```

The same holds for $`\partial_qf`$ with $`p`$ in place of $`q`$. So $`|\nabla f|^2\ge16(p^2+q^2)(1-\frac{10}3e^2)`$. Since $`\int_K(p^2+q^2)=e^4/6`$,

```math
G\ge\frac4{\pi^2}\cdot\frac{16}6e^4\Big(1-\frac{10}3e^2\Big)=\frac{32}{3\pi^2}e^4\Big(1-\frac{10}3e^2\Big).
```

Flux. Apply Lemma 3(a) to $`u_1`$ with $`v=\varphi_1`$. Since $`-\Delta\varphi_1=5\varphi_1`$, $`\varphi_1`$ is smooth and $`u_1=0`$ on $`\partial\Omega_e`$, also $`\int_{\Omega_e}\nabla\varphi_1\cdot\nabla u_1=5\int\varphi_1u_1=5c`$. Moreover $`\varphi_1=0`$ on $`\partial\Omega_e\setminus\Gamma`$. Hence $`\delta c=-\int_\Gamma\varphi_1\partial_\nu u_1`$, and by Cauchy and Schwarz

```math
S_1\ge\frac{\delta^2c^2}{B},\qquad B=\int_\Gamma\varphi_1^2.
```

From $`0\lt \varphi_1\le\frac8\pi pq`$ in $`K`$ and on $`\Gamma`$, and with the length element $`\sqrt2\,dp`$ on $`\Gamma`$,

```math
B\le\frac{64}{\pi^2}\sqrt2\int_0^ep^2(e-p)^2dp=\frac{64\sqrt2}{30\pi^2}e^5.
```

Together $`S_1\ge(\frac8{13})^2c^6G^2/B`$, and $`c^2\ge1-\delta/8\ge1-(5\sigma^{-2}-5)/8`$. This is $`e^3`$ times an explicit factor that decreases in $`e`$. At $`e=1/100`$ interval arithmetic gives a factor of at least $`1.42`$ (`verify.py`, claim 2). $`\square`$

## 4. The second eigenfunction has a small flux on the cut side

**Lemma 6.** Let $`0\lt e\le1/100`$. Then $`0\le u_2\le A\rho^3`$ in $`D_e\cap\{\rho\lt \rho_0\}`$, where

```math
\rho_0=\sqrt{\tfrac{9.6}{\lambda_2}},\qquad A=\frac52\,\sqrt{\frac{\mathrm e\lambda_2}{8\pi}}\Big(\frac{\lambda_2}{9.6}\Big)^{3/2}\frac1{\cos(3\pi/8)}\le7.32,
```

and $`\mathrm e`$ is the Euler number.

*Proof.* Sup bound. Let $`k_t(x,y)`$ be the Dirichlet heat kernel of $`D_e`$. It satisfies $`0\le k_t(x,y)\le1/(4\pi t)`$. For $`x\in D_e`$ and $`t\gt 0`$, since $`\int_{D_e}u_2^2=\frac12`$,

```math
u_2(x)=e^{\lambda_2t}\int_{D_e}k_t(x,y)u_2(y)dy\le e^{\lambda_2t}k_{2t}(x,x)^{1/2}\tfrac1{\sqrt2}\le e^{\lambda_2t}(8\pi t)^{-1/2}\tfrac1{\sqrt2}.
```

With $`t=1/(2\lambda_2)`$ this is $`u_2\le M:=\sqrt{\mathrm e\lambda_2/(8\pi)}`$.

Barrier. Put $`w=A\big(\rho^3-\frac{\lambda_2}{16}\rho^5\big)\cos\big(3(\theta-\frac\pi8)\big)`$. Because $`\Delta(\rho^n\cos3(\theta-\frac\pi8))=(n^2-9)\rho^{n-2}\cos3(\theta-\frac\pi8)`$, one has $`-\Delta w=\lambda_2A\rho^3\cos(3(\theta-\frac\pi8))`$. Let $`G=D_e\cap\{\rho\lt \rho_0\}`$. There $`0\lt \theta\lt \frac\pi4`$, so the cosine is at least $`\cos(3\pi/8)\gt 0`$, and $`1-\frac{\lambda_2}{16}\rho^2\ge1-\frac{9.6}{16}=\frac25`$. So $`w\ge0`$ and $`-\Delta w\ge\lambda_2w`$ in $`G`$. By Lemma 2, $`\rho_0^2\le0.96`$, so $`p+q\le\sqrt2\rho_0\lt \pi`$ in $`\overline G`$, and the side $`p+q=\pi`$ does not touch $`\overline G`$. On the flat parts of $`\partial G`$ one has $`u_2=0\le w`$. On the arc $`\rho=\rho_0`$ one has $`w\ge\frac25A\rho_0^3\cos(3\pi/8)=M\ge u_2`$.

Comparison. Let $`g=(u_2-w)_+`$. It belongs to $`H_0^1(G)`$, and $`-\Delta(u_2-w)\le\lambda_2(u_2-w)`$ in $`G`$. Testing with $`g`$ gives $`\int_G|\nabla g|^2\le\lambda_2\int_Gg^2`$. The lowest Dirichlet eigenvalue of $`G`$ is strictly larger than that of $`D_e`$, which is $`\lambda_2`$, because $`G\subset D_e`$ and $`D_e\setminus\overline G`$ has interior points. So $`g=0`$, and $`u_2\le w\le A\rho^3`$. The bound $`A\le7.32`$ follows from $`\lambda_2\le10\sigma^{-2}`$ since $`A`$ increases with $`\lambda_2`$ (`verify.py`). $`\square`$

**Lemma 7.** For $`0\lt e\le1/100`$ one has $`S_2\le6900\,e^5`$.

*Proof.* Let $`Z=D_e\cap\{p+q\lt \frac32e\}`$, $`t=(p+q-e)/\sqrt2`$ and $`\tau=e/(2\sqrt2)`$, so $`0\lt t\lt \tau`$ in $`Z`$. In $`Z`$ we have $`\rho\le p+q\lt \frac32e\lt \rho_0`$, so $`u_2\le N:=A(\frac32e)^3`$ by Lemma 6. Put $`W=N\sin(\sqrt{\lambda_2}t)/\sin(\sqrt{\lambda_2}\tau)`$. Since $`\sqrt{\lambda_2}\tau\lt \frac\pi2`$, $`W\ge0`$ in $`Z`$. Also $`-\Delta W=\lambda_2W`$. On $`t=\tau`$ we have $`W=N\ge u_2`$ and on the rest of $`\partial Z`$ we have $`u_2=0\le W`$. The comparison argument of Lemma 6, with $`Z`$ in place of $`G`$, gives $`0\le u_2\le W`$ in $`Z`$. Both functions vanish on $`\Gamma\cap\{p\gt q\}`$, so there

```math
|\partial_\nu u_2|\le\frac{N\sqrt{\lambda_2}}{\sin(\sqrt{\lambda_2}\tau)}\le\frac N\tau\Big(1-\frac{\lambda_2\tau^2}6\Big)^{-1}=\frac N\tau\Big(1-\frac{\lambda_2e^2}{48}\Big)^{-1}.
```

By antisymmetry the same bound holds on $`\Gamma\cap\{p\lt q\}`$. The length of $`\Gamma`$ is $`\sqrt2e`$. So

```math
S_2\le\sqrt2e\cdot A^2\Big(\frac{27}8\Big)^2e^6\cdot\frac8{e^2}\Big(1-\frac{\lambda_2e^2}{48}\Big)^{-2}=8\sqrt2\cdot\frac{729}{64}A^2\Big(1-\frac{\lambda_2e^2}{48}\Big)^{-2}e^5.
```

The factor of $`e^5`$ increases with $`e`$ and with $`\lambda_2`$. At $`e=1/100`$ and $`\lambda_2=10\sigma^{-2}`$ it is at most $`6900`$ (`verify.py`). $`\square`$

**Corollary 8.** For $`0\lt e\le1/100`$ one has $`0\lt S_2\le\frac12S_1`$.

*Proof.* $`S_2/S_1\le6900e^2/1.42\le0.69/1.42\lt \frac12`$. If $`S_2=0`$, then $`u_2`$ and $`\partial_\nu u_2`$ vanish on $`\Gamma`$, and extension by zero across $`\Gamma`$ gives an eigenfunction on a larger connected set that vanishes on an open set, which is impossible. $`\square`$

*Remark.* The margins in Lemma 7 and Corollary 8 are small ($`6897.46\ldots`$ against $`6900`$, and $`0.486`$ against $`0.5`$), but the arithmetic is exact, so nothing is lost by this. The true fluxes are far from the bounds. In floating point $`S_1`$ is about $`9e^3`$ and $`S_2`$ about $`46e^7`$ for small $`e`$.

## 5. Large Robin parameter

The expansion (1) below is known for bounded Lipschitz domains (Ognibene, arXiv 2407.19505, Theorem 1.1). A short proof is included, because the derivative (2) is needed as well.

Let $`X`$ be the symmetric or the antisymmetric subspace of $`H^1(\Omega_e)`$, and let $`\Lambda(\alpha)=\min\{q_\alpha[u]:u\in X,\|u\|=1\}`$. Let $`\lambda`$ be the lowest Dirichlet eigenvalue in the same class and $`u`$ its normalized eigenfunction. It is simple in its class by Lemma 2. Let $`D=\int_{\partial\Omega_e}|\partial_\nu u|^2`$.

**Lemma 9.** $`\Lambda`$ is concave, nondecreasing and locally Lipschitz on $`(0,\infty)`$, $`\Lambda(\alpha)\to\lambda`$, and as $`\alpha\to\infty`$

```math
\Lambda(\alpha)=\lambda-\frac D\alpha+o\Big(\frac1\alpha\Big),\tag1
```

```math
\alpha^2\Lambda'(\alpha)\to D\quad\text{along the points where }\Lambda\text{ is differentiable (almost every }\alpha).\tag2
```

Moreover $`\liminf_{\alpha\to\infty}\Lambda_2(\alpha)\ge\lambda^X_2`$, where $`\Lambda_2(\alpha)`$ and $`\lambda_2^X`$ are the second Robin and Dirichlet eigenvalue in the class $`X`$.

*Proof.* $`\Lambda`$ is an infimum of affine nondecreasing functions of $`\alpha`$, so it is concave and nondecreasing, hence locally Lipschitz. Dirichlet functions are admissible, so $`\Lambda(\alpha)\le\lambda`$. Let $`u_\alpha\in X`$ be a minimizer with $`\|u_\alpha\|=1`$ and $`(u,u_\alpha)\ge0`$. By symmetry of the form, $`u_\alpha`$ satisfies the weak equation $`\int\nabla u_\alpha\cdot\nabla v+\alpha\int_{\partial\Omega_e}u_\alpha v=\Lambda(\alpha)\int u_\alpha v`$ for all $`v\in H^1(\Omega_e)`$. Put $`g(\alpha)=\|u_\alpha\|_{L^2(\partial\Omega_e)}`$.

Step 1, convergence. $`\int|\nabla u_\alpha|^2\le\lambda`$ and $`g(\alpha)^2\le\lambda/\alpha`$. Each sequence $`\alpha\to\infty`$ has a subsequence along which $`u_\alpha`$ converges weakly in $`H^1`$ and strongly in $`L^2`$ to some $`u'\in X`$ with $`\|u'\|=1`$. Its trace is zero, so $`u'\in H_0^1`$ and $`\lambda\le\int|\nabla u'|^2\le\liminf\Lambda(\alpha)\le\lambda`$. So $`\Lambda(\alpha)\to\lambda`$ and $`u'=\pm u`$, and the sign is plus because $`(u,u')\ge0`$. Hence $`u_\alpha\to u`$ weakly in $`H^1`$ and strongly in $`L^2`$ for $`\alpha\to\infty`$. In particular $`(u,u_\alpha)\to1`$. The same argument for an orthonormal pair of eigenfunctions of $`\Lambda(\alpha)`$ and $`\Lambda_2(\alpha)`$ gives in the limit an orthonormal pair in $`H^1_0\cap X`$ on whose span the Dirichlet quotient is at most $`\liminf\Lambda_2(\alpha)`$. This is the last claim (if the liminf is infinite, nothing is to be shown).

Step 2, slopes. Using $`u_\alpha`$ as a trial function at $`\beta`$ gives $`\Lambda(\beta)\le\Lambda(\alpha)+(\beta-\alpha)g(\alpha)^2`$ for all $`\alpha,\beta\gt 0`$. So $`g(\alpha)^2`$ is a supergradient of the concave function $`\Lambda`$. Consequently $`g^2`$ is nonincreasing, $`\Lambda'=g^2`$ where $`\Lambda`$ is differentiable, and $`\lambda-\Lambda(\alpha)=\int_\alpha^\infty g(s)^2ds`$.

Step 3, an identity. Lemma 3(a) with $`v=u_\alpha`$ and the weak equation of $`u_\alpha`$ with $`v=u`$ (which has zero trace) give

```math
(\lambda-\Lambda(\alpha))(u,u_\alpha)=-\int_{\partial\Omega_e}(\partial_\nu u)u_\alpha.\tag3
```

So $`\lambda-\Lambda(\alpha)\le Cg(\alpha)`$ for $`\alpha\ge\alpha_1`$, with $`C=2\|\partial_\nu u\|_{L^2(\partial\Omega_e)}`$ and $`\alpha_1`$ such that $`(u,u_\alpha)\ge\frac12`$ for $`\alpha\ge\alpha_1`$.

Step 4, $`H(\alpha)=\alpha g(\alpha)`$ is bounded. By Step 2, for $`\alpha\ge2\alpha_1`$,

```math
\tfrac\alpha2g(\alpha)^2\le\int_{\alpha/2}^\alpha g^2\le\lambda-\Lambda(\alpha/2)\le Cg(\alpha/2),\quad\text{so}\quad H(\alpha)^2\le4C\,H(\alpha/2).
```

On $`[\alpha_1,2\alpha_1]`$ the function $`H`$ is bounded by $`H_0=2\alpha_1g(\alpha_1)`$. By induction over dyadic intervals $`H\le\max(H_0,4C)`$ on $`[\alpha_1,\infty)`$.

Step 5, the limit. For $`v\in H^1(\Omega_e)`$ the weak equation, Step 1 and Lemma 3(a) give

```math
\int_{\partial\Omega_e}\alpha u_\alpha v=\Lambda(\alpha)\int u_\alpha v-\int\nabla u_\alpha\cdot\nabla v\ \longrightarrow\ \lambda\int uv-\int\nabla u\cdot\nabla v=-\int_{\partial\Omega_e}(\partial_\nu u)v.
```

Traces of $`H^1`$ functions are dense in $`L^2(\partial\Omega_e)`$ and $`\alpha u_\alpha`$ is bounded there by Step 4. So $`\alpha u_\alpha\to-\partial_\nu u`$ weakly in $`L^2(\partial\Omega_e)`$. Multiply (3) by $`\alpha`$ and let $`\alpha\to\infty`$. This gives $`\alpha(\lambda-\Lambda(\alpha))\to D`$, which is (1).

Step 6, the derivative. Let $`s\gt 1`$. Since $`g^2`$ is nonincreasing,

```math
(s-1)\alpha\,g(s\alpha)^2\le\int_\alpha^{s\alpha}g^2=\Lambda(s\alpha)-\Lambda(\alpha)\le(s-1)\alpha\,g(\alpha)^2,
```

and by (1) $`\alpha(\Lambda(s\alpha)-\Lambda(\alpha))\to D(1-\frac1s)`$. So $`\limsup_{\beta\to\infty}\beta^2g(\beta)^2\le Ds`$ and $`\liminf_{\alpha\to\infty}\alpha^2g(\alpha)^2\ge D/s`$. Let $`s\to1`$. $`\square`$

**Lemma 10.** Let $`\kappa_1(\alpha)\lt \kappa_2(\alpha)`$ be the first two Robin eigenvalues of the interval $`(0,2r)`$ and $`\kappa=\pi^2/(4r^2)`$. As $`\alpha\to\infty`$, $`\kappa_1(\alpha)\to\kappa`$, $`\kappa_2(\alpha)\to4\kappa`$, and $`\alpha^2\kappa_1'(\alpha)\to2\kappa/r`$.

*Proof.* On $`(-r,r)`$ the first eigenfunction is $`\cos kx`$ with $`k\in(0,\frac\pi{2r})`$ and $`k\tan kr=\alpha`$, and the second is $`\sin kx`$ with $`k\in(\frac\pi{2r},\frac\pi r)`$ and $`k\cot kr=-\alpha`$. As $`\alpha\to\infty`$ this gives $`k\to\frac\pi{2r}`$ and $`k\to\frac\pi r`$. Differentiate $`\alpha=k\tan kr`$ for the first one. $`\frac{d\alpha}{dk}=\tan kr+kr(1+\tan^2kr)=\frac\alpha k+kr+\frac{r\alpha^2}k`$. So $`\alpha^2\kappa_1'=2k\alpha^2\big/\frac{d\alpha}{dk}\to2k^2/r`$ with $`k=\frac\pi{2r}`$. $`\square`$

## 6. Proof of Theorem 1

Let $`0\lt e\le1/100`$ and let $`\Lambda^+(\alpha)`$, $`\Lambda^-(\alpha)`$ be the function of Lemma 9 for the symmetric and the antisymmetric class.

*The first two eigenvalues.* The Robin spectrum of $`\Omega_e`$ is the union of the spectra in the two classes. By Lemma 9 and Lemma 2, for large $`\alpha`$ we have $`\Lambda^+(\alpha)\lt \Lambda^-(\alpha)\le\lambda_2\le10.07`$, while the second eigenvalues in the two classes are larger than $`12.9`$ and $`19.9`$. So for large $`\alpha`$ the first two eigenvalues of $`\Omega_e`$ are $`\Lambda^+(\alpha)`$ and $`\Lambda^-(\alpha)`$, both simple. For $`m\ge1`$ the Robin eigenvalues of $`\Omega_{e,m}`$ are the sums of one eigenvalue of $`\Omega_e`$ and $`m`$ eigenvalues of the interval $`(0,2r)`$, by separation of variables and completeness of products. The lowest is $`\Lambda^++m\kappa_1`$. The next one is $`\Lambda^-+m\kappa_1`$ provided $`\Lambda^--\Lambda^+\lt \kappa_2-\kappa_1`$. For $`\alpha\to\infty`$ the left side tends to $`\lambda_2-\lambda_1\lt 10.07-5=5.07`$ and the right side to $`3\kappa=\frac{3\pi^2}{4r^2}=\frac3{6-4\sqrt2}\gt 8.74`$. So this holds for large $`\alpha`$.

*The derivative.* Put $`\mu=m\kappa`$. For large $`\alpha`$

```math
R(\alpha)=\frac{\Lambda^-(\alpha)+m\kappa_1(\alpha)}{\Lambda^+(\alpha)+m\kappa_1(\alpha)} .
```

$`R`$ is locally Lipschitz. At almost every $`\alpha`$ all functions are differentiable, and by Lemmas 9, 10 and 4, along these $`\alpha`$,

```math
\alpha^2R'(\alpha)\to\frac{(D_2+\frac{2\mu}r)(\lambda_1+\mu)-(D_1+\frac{2\mu}r)(\lambda_2+\mu)}{(\lambda_1+\mu)^2}
=\frac{\eta\,\big[S_1(\lambda_2+\mu)-S_2(\lambda_1+\mu)\big]}{(\lambda_1+\mu)^2}.\tag4
```

The equality holds because $`D_k+\frac{2\mu}r=\frac2r(\lambda_k+\mu)-\eta S_k`$. By Lemma 4, $`\eta\gt 0`$. By Corollary 8, $`S_1\gt S_2`$, and $`\lambda_2\gt \lambda_1`$. So the limit is positive. Hence there is $`\alpha_0`$ with $`R'\gt 0`$ almost everywhere on $`(\alpha_0,\infty)`$. A locally Lipschitz function is the integral of its derivative, so $`R`$ is strictly increasing on $`(\alpha_0,\infty)`$. $`\square`$

*Remark.* The proof gives the existence of $`\alpha_0`$ for every explicit $`e\le1/100`$ but no numerical value of $`\alpha_0`$. It uses the cut depth only through $`\eta\gt 0`$ and $`S_2(\lambda_1+\mu)\lt S_1(\lambda_2+\mu)`$. In floating point computations this holds for much larger cuts, for example $`e=\pi/10`$, where the increase is visible from about $`\alpha=40`$ on.

## 7. Proof of Theorem 2

Let $`P=\Omega_{e,m}`$ with $`d=m+2`$ and $`e=1/100`$, and fix $`a\lt b`$ with $`R_P(a)\lt R_P(b)`$ from Theorem 1. Move an interior point of $`P`$ to the origin and write $`P=\{x:a_i\cdot x\lt 1,\ i=1,\dots,N\}`$. For $`n\in\mathbb N`$ put

```math
f_n(x)=\sum_{i=1}^Ne^{n(a_i\cdot x-1)}+\frac{|x|^2}{n^2},\qquad K_n=\{f_n\lt 1\}.
```

*The domains.* $`f_n`$ is smooth and strictly convex, so $`K_n`$ is strictly convex. If $`f_n(x)\lt 1`$, then every $`a_i\cdot x\lt 1`$, so $`K_n\subset P`$. If $`\epsilon\in(0,1)`$ and $`a_i\cdot x\le1-\epsilon`$ for all $`i`$, then $`f_n(x)\le Ne^{-n\epsilon}+\operatorname{diam}(P)^2/n^2\lt 1`$ for large $`n`$, so $`(1-\epsilon)P\subset K_n`$ for large $`n`$. Since $`f_n(0)=Ne^{-n}\lt 1`$ for large $`n`$ and $`f_n`$ is convex, $`\nabla f_n\ne0`$ on $`\{f_n=1\}`$. So $`\partial K_n`$ is $`C^\infty`$.

*The maps.* Let $`\gamma`$ and $`\gamma_n`$ be the gauge functions of $`P`$ and $`K_n`$. They are convex and positively homogeneous of degree one, $`\gamma\le\gamma_n\le(1-\epsilon)^{-1}\gamma`$ for large $`n`$, and so $`\gamma_n\to\gamma`$ locally uniformly. The gradients are uniformly bounded, and $`\nabla\gamma_n\to\nabla\gamma`$ at every point where $`\gamma`$ and all $`\gamma_n`$ are differentiable, that is almost everywhere, because each limit point of $`\nabla\gamma_n(x)`$ is a subgradient of $`\gamma`$ at $`x`$. Put $`\Phi_n(x)=\frac{\gamma(x)}{\gamma_n(x)}x`$. This is a bi-Lipschitz map of $`P`$ onto $`K_n`$, with constants independent of $`n`$. $`D\Phi_n`$ and its inverse are uniformly bounded and $`D\Phi_n\to I`$ almost everywhere. On the boundary, in terms of the direction $`\omega=x/|x|\in S^{d-1}`$, the surface measures of $`\partial P`$ and $`\partial K_n`$ are $`J\,d\omega`$ and $`J_n\,d\omega`$, where $`J_n=\rho_n^{d-1}\sqrt{1+|\nabla_\omega\rho_n|^2/\rho_n^2}`$ with $`\rho_n=1/\gamma_n(\omega)`$. Homogeneity and the above give $`J_n\to J`$ for almost every $`\omega`$, with uniform bounds.

*Convergence of eigenvalues.* Fix $`\alpha\in\{a,b\}`$. We show $`\lambda_k(K_n,\alpha)\to\lambda_k(P,\alpha)`$ for $`k=1,2`$.

Upper bound. Let $`w\in H^1(P)`$ and $`w_n=w\circ\Phi_n^{-1}`$. By change of variables

```math
\int_{K_n}|\nabla w_n|^2=\int_P|D\Phi_n^{-T}\nabla w|^2|\det D\Phi_n|,\quad\int_{K_n}w_n^2=\int_Pw^2|\det D\Phi_n|,\quad\int_{\partial K_n}w_n^2=\int_{S^{d-1}}w(\rho\omega)^2J_n\,d\omega,
```

where $`\rho=1/\gamma(\omega)`$. By dominated convergence they tend to $`\int_P|\nabla w|^2`$, $`\int_Pw^2`$ and $`\int_{\partial P}w^2`$. The same holds for the mixed terms of a fixed finite-dimensional space of functions $`w`$. Min-max with the span of the first $`k`$ eigenfunctions of $`P`$ gives $`\limsup\lambda_k(K_n,\alpha)\le\lambda_k(P,\alpha)`$.

Lower bound. Let $`v_n^1,v_n^2`$ be orthonormal eigenfunctions of the first two eigenvalues on $`K_n`$, and $`\tilde v_n^j=v_n^j\circ\Phi_n`$. By the upper bound they are bounded in $`H^1(P)`$. Along a subsequence $`\tilde v^j_n\to v^j`$ weakly in $`H^1(P)`$, strongly in $`L^2(P)`$ and with traces strongly in $`L^2(\partial P)`$. Since $`\det D\Phi_n`$ is bounded and tends to $`1`$ almost everywhere, $`v^1,v^2`$ are orthonormal. For $`v_n=c_1v^1_n+c_2v^2_n`$ with fixed $`c_1,c_2`$ and $`\tilde v_n=v_n\circ\Phi_n\to v`$ the boundary terms converge, $`\int_{\partial K_n}v_n^2=\int_{S^{d-1}}\tilde v_n(\rho\omega)^2J_nd\omega\to\int_{\partial P}v^2`$, because $`\tilde v_n(\rho\omega)^2`$ converges in $`L^1(S^{d-1})`$ and $`J_n`$ is bounded and converges almost everywhere. The fields $`|\det D\Phi_n|^{1/2}D\Phi_n^{-T}\nabla\tilde v_n`$ converge weakly in $`L^2`$ to $`\nabla v`$, since the matrix factor is bounded and converges to $`I`$ almost everywhere. So $`\int_P|\nabla v|^2\le\liminf\int_{K_n}|\nabla v_n|^2`$. Hence $`q_\alpha^P[v]\le\liminf q_\alpha^{K_n}[v_n]`$. With $`c=(1,0)`$ this gives $`\lambda_1(P,\alpha)\le\liminf\lambda_1(K_n,\alpha)`$. With arbitrary $`c`$, $`|c|=1`$, the right side is at most $`\liminf\lambda_2(K_n,\alpha)`$ along a subsequence that realizes this liminf, and min-max on the span of $`v^1,v^2`$ gives $`\lambda_2(P,\alpha)\le\liminf\lambda_2(K_n,\alpha)`$.

*Conclusion.* $`R_{K_n}(a)\to R_P(a)\lt R_P(b)\leftarrow R_{K_n}(b)`$. So $`R_{K_n}(a)\lt R_{K_n}(b)`$ for large $`n`$. $`\square`$

## 8. Proof of Theorem 3

$`Q`$ is symmetric under $`x\mapsto-x`$. Its half width at height $`y`$ is $`25-\frac5{12}y`$, and its legs have length $`\sqrt{15^2+36^2}=39`$. "Symmetric" and "antisymmetric" now refer to this reflection. Let $`\Lambda^\pm_k(\alpha)`$ be the Robin eigenvalues of $`Q`$ in the two classes. The first eigenfunction is positive, hence symmetric. So $`\lambda_1(\alpha)=\Lambda_1^+(\alpha)`$ and $`\lambda_2(\alpha)=\min(\Lambda_1^-(\alpha),\Lambda_2^+(\alpha))`$. All these eigenvalues are nondecreasing in $`\alpha`$, and $`\lambda_1(\alpha)`$ is at most the first Dirichlet eigenvalue $`\lambda_1`$.

**Lemma 11 (certified numbers).**
(i) $`\lambda_1\le0.016479`$. (ii) $`\lambda_2(1)\le0.035302`$. (iii) $`\lambda_1(1)\ge0.014695`$. (iv) $`\Lambda_1^-(1000)\ge0.039599`$ and $`\Lambda_2^+(1000)\ge0.039599`$.

*Proof of Theorem 3 from Lemma 11.* $`R_Q(1)\le0.035302/0.014695\lt 2.4024`$. For $`b\ge1000`$ monotonicity gives $`\lambda_2(b)\ge\lambda_2(1000)\ge0.039599`$ and $`\lambda_1(b)\le\lambda_1\le0.016479`$, so $`R_Q(b)\ge0.039599/0.016479\gt 2.4029`$. $`\square`$

*Proof of (i) and (ii).* Every nonzero function in the form domain gives an upper bound for the lowest eigenvalue by its Rayleigh quotient. For (i) the program uses a polynomial with rational coefficients that has the factor $`(1-Z^2)(W^2-X^2)`$, where $`X=x/25`$, $`Z=y/18-1`$ and $`W=(7-3Z)/10`$. It vanishes on $`\partial Q`$. For (ii) it uses a polynomial that is odd in $`x`$ with $`\alpha=1`$, which bounds $`\Lambda_1^-(1)\ge\lambda_2(1)`$. All integrals over $`Q`$ and over its sides are rational numbers, because the vertices and the side lengths are rational. They are computed exactly. The coefficients come from a floating point computation, which needs no trust. $`\square`$

**Lemma 12 (lower bounds for all Robin eigenvalues).** Let $`P`$ be a polygon with a conforming triangulation into right triangles, and let $`\beta\ge0`$ be constant on each side of $`P`$. Let $`C^2`$ be the largest value of

```math
\frac{\ell_1^2}{\pi^2}+\frac{2(\ell_1^2+\ell_2^2)}{144}
```

over the triangles, where $`\ell_1\ge\ell_2`$ are the legs. Let $`V_h`$ be the space of functions that are affine on each triangle and continuous at the midpoints of the inner edges, and for $`v\in V_h`$ let

```math
q_h[v]=\sum_K\int_K|\nabla v|^2+\sum_{E\subset\partial P}\beta|E|\,v(m_E)^2,
```

with $`m_E`$ the midpoint of $`E`$. Let $`\mu_k`$ be the eigenvalues of $`q_h`$ with respect to $`\int_Pv^2`$, and $`\lambda_k`$ those of $`q[u]=\int_P|\nabla u|^2+\int_{\partial P}\beta u^2`$ on $`H^1(P)`$. Then

```math
\lambda_k\ge\frac{\mu_k}{1+C^2\mu_k}.
```

The same holds if $`u=0`$ is imposed on some sides and $`v(m_E)=0`$ on the edges in these sides.

*Proof.* Let $`\Pi u\in V_h`$ have the value $`|E|^{-1}\int_Eu`$ at $`m_E`$ for each edge $`E`$. Put $`f=u-\Pi u`$ on a triangle $`K`$. Then $`\int_Ef=0`$ for the three edges of $`K`$, so $`\int_K\nabla f=0`$ by the divergence theorem, and therefore $`\int_K|\nabla u|^2=\int_K|\nabla\Pi u|^2+\int_K|\nabla f|^2`$.

Interpolation bound. Let $`\bar f`$ be the mean of $`f`$ on $`K`$. First, $`\|f-\bar f\|_K^2\le\frac{\ell_1^2}{\pi^2}\|\nabla f\|_K^2`$. For the right triangle with legs $`1`$ this follows by even reflection across the hypotenuse to the unit square, whose first positive Neumann eigenvalue is $`\pi^2`$. For legs $`\ell_1,\ell_2`$ scale the two coordinates, which changes each squared derivative by a factor of at most $`\ell_1^2`$. Second, let $`c`$ be the centroid of $`K`$. On each edge $`(x-c)\cdot\nu`$ is constant, so $`\int_{\partial K}f(x-c)\cdot\nu=0`$ and $`2\int_Kf=-\int_K(x-c)\cdot\nabla f`$. Since $`\int_K|x-c|^2=\frac{|K|}{36}(\text{sum of the squared edges})=\frac{|K|}{36}2(\ell_1^2+\ell_2^2)`$, this gives $`|K|\bar f^2\le\frac{2(\ell_1^2+\ell_2^2)}{144}\|\nabla f\|_K^2`$. Adding the two parts, $`\|f\|_K^2\le C^2\|\nabla f\|_K^2`$.

Eigenvalues. By Cauchy and Schwarz $`|E|(\Pi u)(m_E)^2\le\int_Eu^2`$. So with $`t^2=\sum_K\|\nabla f\|_K^2`$

```math
q_h[\Pi u]+t^2\le q[u],\qquad\|u-\Pi u\|\le Ct.
```

We may assume $`\mu_k\gt 0`$. Let $`U`$ be the span of the first $`k`$ eigenfunctions of $`q`$. If $`\Pi`$ is not injective on $`U`$, there is $`u\in U`$ with $`\|u\|=1`$ and $`\Pi u=0`$, so $`1\le C^2t^2\le C^2\lambda_k`$ and $`\lambda_k\ge1/C^2`$, which is more than claimed. Otherwise there is $`u\in U`$ with $`\|u\|=1`$ and $`q_h[\Pi u]\ge\mu_k\|\Pi u\|^2`$. Then

```math
1\le(\|\Pi u\|+Ct)^2\le(1+C^2\mu_k)\Big(\|\Pi u\|^2+\frac{t^2}{\mu_k}\Big)\le(1+C^2\mu_k)\frac{q[u]}{\mu_k}\le(1+C^2\mu_k)\frac{\lambda_k}{\mu_k}.\ \square
```

This kind of bound is known for Dirichlet and Steklov eigenvalues (see You, Xie and Liu, arXiv 1808.08148, for the Steklov problem). The proof is given because the Robin term and the explicit constant are needed.

*Proof of (iii) and (iv).* A symmetric eigenfunction of $`Q`$ restricts to the half trapezoid $`Q_+=Q\cap\{x\gt 0\}`$ with $`\beta=0`$ on the side $`x=0`$ and $`\beta=\alpha`$ on the other sides. An antisymmetric one vanishes on $`x=0`$. So Lemma 12 applies to $`Q_+`$ in each class. The mesh has $`n`$ rows. The rectangle $`0\lt x\lt 10`$ is divided into $`n_x\times n`$ rectangles, each cut into two right triangles, and the right triangle with vertices $`(10,0),(25,0),(10,36)`$ is divided into $`n^2`$ congruent ones. The legs are $`36/n`$ and $`10/n_x`$ or $`15/n`$.

Let $`L`$ be the claimed lower bound and $`\mu=L/(1-C^2L)`$, so that $`\mu/(1+C^2\mu)=L`$. Since $`\mu\mapsto\mu/(1+C^2\mu)`$ is increasing, it is enough to show $`\mu_k\gt \mu`$. With the edge midpoint values as coordinates, let $`A`$ be the matrix of $`q_h-\mu\int v^2`$. For $`k=1`$ it is enough that $`A`$ is positive definite. For $`k=2`$ it is enough that $`A+\frac12zz^T`$ is positive definite for one vector $`z`$, because then $`A`$ is positive definite on the hyperplane $`z^\perp`$ and has at most one eigenvalue that is not positive. $`A`$ is first scaled by a diagonal matrix to unit diagonal. This does not change the signs of its eigenvalues.

Positivity is certified by a floating point Cholesky factorization of $`A-sI`$ with $`s=10^{-9}`$. If it runs to the end with computed factor $`F`$, the standard backward error bound says that $`A-sI=FF^T+\Delta`$ with $`|\Delta|\le\gamma|F||F^T|`$ entry by entry, $`\gamma=\frac{(m+3)u}{1-(m+3)u}`$, $`u=2^{-53}`$ and $`m`$ the size of the matrix. This holds for any order of the sums. So the spectral norm of $`\Delta`$ is at most $`\gamma\|F\|_1\|F\|_\infty`$ (the largest column and row sums of $`|F|`$), and the program checks that this is less than $`s`$ with room for $`10^{-12}`$. The last number covers the formation of $`A`$. Each entry is obtained with fewer than twenty roundings of terms that are at most $`1.02`$ after scaling, and a row has at most five entries that are not zero, so the error in norm is below $`5\cdot20\cdot1.02\,u\lt 2\cdot10^{-14}`$. The rank one term has norm $`\frac12`$ and adds less than $`10^{-14}`$. The constant $`C^2`$ is rounded up in rational arithmetic and $`\mu`$ is rounded up.

The runs are $`n=144`$, $`n_x=40`$ for (iii) and for the antisymmetric class in (iv), and $`n=36`$, $`n_x=10`$ for the second symmetric eigenvalue in (iv). All succeed (`verify.py`, claim 6). $`\square`$

*Remark.* In floating point $`R_Q(1)\approx2.4016`$, $`R_Q(1000)\approx2.4043`$ and the Dirichlet limit is about $`2.4043`$. The second symmetric eigenvalue is only about $`1.5`$ percent above the first antisymmetric one, so it has to be excluded explicitly. That is done in (iv).

## 9. Relation to earlier results

- Laugesen (arXiv 1905.07658, Conjecture B) conjectured that the ratio decreases for every bounded Lipschitz domain. Dai and Sun (arXiv 2609.23544) disproved this with nonconvex domains (Theorem 1.1), proved strict decrease on boxes (Theorem 1.2) and left the convex case open (Question 4.6). Theorem 1 settles that question in the negative, and Theorem 3 does so again with explicit numbers.
- Known ingredients are the expansion (1) (Ognibene, arXiv 2407.19505, Theorem 1.1) and the identity $`D_k=2\lambda_k/r`$ on polytopes with an inscribed ball (Métras, arXiv 1705.06198, proof of Corollary 1).
- New are the observation that the first order term of the ratio cancels on such polygons, the flux comparison of Corollary 8 with explicit constants, the sign in (4), and Theorems 1, 2 and 3.
- The closest construction found is a public manuscript of Colbrook on a convex domain in $`\mathbb R^3`$ with a small Robin gap at $`\alpha=1`$. It makes no statement on the ratio as a function of $`\alpha`$, and it is not used here.
- What stays open: a value of $`\alpha_0`$ in Theorem 1, and a description of the convex domains on which the ratio does decrease.
