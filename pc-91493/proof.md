# Convex four-body central configurations for power laws: uniqueness up to a = 18.7679, failure from a = 18.768 on

## 0. Results

Four masses $`m_1,\dots,m_4\gt 0`$ move in the plane. The pair energy is $`-m_im_j/r^a`$. A *solution* is a strictly convex quadrilateral with vertices $`q_1,q_2,q_3,q_4`$ in counterclockwise order, with $`\sum m_iq_i=0`$ and $`\sum m_i|q_i|^2=1`$, that satisfies for some $`\omega\gt 0`$

```math
a\sum_{j\ne i}m_j\frac{q_j-q_i}{|q_j-q_i|^{a+2}}=-\omega^2q_i,\qquad i=1,\dots,4. \tag{0}
```

**Theorem A.** Let $`0\lt a\le 18.7679`$. For all positive masses there is exactly one solution up to a common rotation. It is a nondegenerate minimum (section 2 says of what), and up to rotation it depends real-analytically on the masses and on $`a`$.

The range $`0\lt a\le2`$ of the question is contained in Theorem A. So **the answer to the question is yes.**

**Theorem A0 (vortices).** The same holds for $`a=0`$, where (0) is replaced by $`\sum_{j\ne i}m_j(q_j-q_i)/|q_j-q_i|^2=-\omega^2q_i`$. These are the convex relative equilibria of four point vortices with positive circulations $`m_i`$.

**Theorem B.** For the masses $`(7922,7922,1,1)`$ and every real $`a\ge18.768`$ there are at least three solutions that differ by more than a rotation.

So the largest $`a_*`$ such that uniqueness holds for all masses and all $`0\lt a\lt a_*`$ satisfies $`18.7679\le a_*\le 18.768`$.

**What rests on what.** Sections 1 to 4 and 7 to 9 are written proofs. They use one computer-assisted statement each: Proposition 4 (Theorems A and A0) and Lemma 11 (Theorem B). Both are proved by outward rounded interval arithmetic in `verify.py`. Sections 5 and 6 prove that the program does what is claimed. One published theorem is used, for four equal masses (section 7, Step 5). So the step from Proposition 4 to "exactly one solution" is a written proof and not a computation. It is given in full in sections 1 to 3 and 7. The program supports it in two ways. It proves the polynomial identities behind (3) to (8) and those of section 9 symbolically, by expansion over the integers. And it counts solutions in random examples, which is only a test. In the same way it compares the formula of Lemma 8 with second differences of $`V`$ in 60 digits, which is also only a test.

The Hessian identity, the matrix $`G`$ and the covering argument are due to Tomar (arXiv:2609.35632) for $`a=1`$. That paper says in section 7.3(3) that they carry over to other exponents, that the missing part is an analogue of the bound $`\lambda_{\max}(G)\lt 1`$, and "We have not attempted this." We give complete proofs here for all exponents. New are the bound for all $`0\le a\le18.7679`$ (Proposition 4), its method, and Theorem B.

## 1. Scaling

Put $`s=a+2\ge2`$, $`r_{ij}=|q_i-q_j|`$, $`M=\sum m_i`$. Consider

```math
\sum_{j\ne i}m_j(r_{ij}^{-s}-1)(q_j-q_i)=0,\qquad i=1,\dots,4. \tag{1}
```

**Lemma 1.** Solutions of (0) up to rotation correspond one to one to strictly convex counterclockwise solutions of (1) up to orientation preserving isometries.

*Proof.* Let $`q`$ solve (0). As $`\sum_jm_jq_j=0`$, we have $`\sum_jm_j(q_j-q_i)=-Mq_i`$. So (0) says $`\sum_jm_j(r_{ij}^{-s}-\lambda)(q_j-q_i)=0`$ with $`\lambda=\omega^2/(aM)\gt 0`$ (and $`\lambda=\omega^2/M`$ in the case $`a=0`$). Then $`p=\lambda^{1/s}q`$ solves (1), because $`r_{ij}(q)^{-s}=\lambda\, r_{ij}(p)^{-s}`$. Conversely let $`p`$ solve (1). There is exactly one $`c\gt 0`$ such that $`q=c(p-\bar p)`$, with $`\bar p`$ the centre of mass, has $`\sum m_i|q_i|^2=1`$. The computation backwards gives (0) with $`\lambda=c^{-s}`$, so $`\omega^2=aM\lambda\gt 0`$ (or $`M\lambda`$). If two solutions $`q,q'`$ of (0) lead to the same $`p`$ up to an isometry, then $`q'`$ is a rotation of $`c\,q`$ for some $`c\gt 0`$, and the normalisation gives $`c=1`$. Convexity and orientation do not change. $`\square`$

Equation (1) says that $`q`$ is a critical point of

```math
V(q)=\sum_{i\lt j}m_im_j\varphi(r_{ij}),\qquad \varphi'(r)=r-r^{1-s},
```

because $`\partial V/\partial q_i=\sum_jm_im_j(1-r_{ij}^{-s})(q_i-q_j)`$. $`V`$ is invariant under isometries. Let $`\mathcal T\subset(\mathbb R^2)^4`$ be the 3-dimensional space of infinitesimal translations and rotations at $`q`$. It lies in the kernel of the Hessian $`Q=D^2V(q)`$ at a critical point. "Nondegenerate minimum" in Theorem A means $`Q(v)\gt 0`$ for all $`v\notin\mathcal T`$.

We use throughout $`w_{ij}=r_{ij}^{-s}-1`$. For every $`r\gt 0`$

```math
(1-r)(r^{-s}-1)\ge0,\ \text{ with equality only for } r=1. \tag{2}
```

## 2. Dziobek's relations and the Hessian

Let $`[ijk]`$ be the signed area of the triangle $`q_iq_jq_k`$ and

```math
A_1=[234],\quad A_2=-[134],\quad A_3=[124],\quad A_4=-[123].
```

Then $`\sum A_l=0`$ and $`\sum A_lq_l=0`$. (These are the expansions of $`4\times4`$ determinants with rows $`(1)`$, $`(x)`$, $`(y)`$ and one of these rows repeated.) A configuration is strictly convex and counterclockwise if and only if $`A_1,A_3\gt 0\gt A_2,A_4`$. (All four triangles of consecutive vertices are positively oriented. Conversely, with these signs $`2`$ and $`4`$ lie on different sides of the line $`13`$, and $`1,3`$ on different sides of the line $`24`$. So the segments $`13`$ and $`24`$ cross in inner points and are the diagonals of a strictly convex quadrilateral.)

**Lemma 2.** Let $`q`$ be a strictly convex counterclockwise solution of (1). Then there is $`\sigma\lt 0`$ with

```math
m_im_jw_{ij}=\sigma A_iA_j\quad(i\lt j). \tag{3}
```

Consequently sides have $`r\lt 1`$, diagonals have $`r\gt 1`$, and

```math
w_{12}w_{34}=w_{13}w_{24}=w_{14}w_{23}. \tag{4}
```

Moreover, with $`L(v)=\sum_lA_lv_l\in\mathbb R^2`$ and $`K(v)=\sum_{i\lt j}s\,m_im_jr_{ij}^{-s}\,(dr_{ij}(v))^2`$, where $`dr_{ij}(v)=\langle q_i-q_j,v_i-v_j\rangle/r_{ij}`$,

```math
Q(v)=K(v)-|\sigma|\,|L(v)|^2. \tag{5}
```

*Proof.* Let $`\Omega`$ be the symmetric $`4\times4`$ matrix with off-diagonal entries $`m_im_jw_{ij}`$ and zero row sums. By (1), $`\Omega`$ annihilates $`(1,1,1,1)`$ and the two coordinate vectors of $`q`$. These three vectors are independent, because $`q`$ is not collinear. So the image of $`\Omega`$, which is orthogonal to its kernel, lies in the line spanned by $`A=(A_1,\dots,A_4)`$. Hence $`\Omega=\sigma AA^{\mathsf T}`$, which is (3).

If $`\sigma=0`$, all six distances are 1, which is impossible in the plane. If $`\sigma\gt 0`$, then $`w\gt 0`$ on the diagonals and $`w\lt 0`$ on the sides, so diagonals are shorter than 1 and sides are longer. But the diagonals cross in a point $`p`$, and $`r_{13}+r_{24}=|q_1-p|+|p-q_3|+|q_2-p|+|p-q_4|\geq r_{12}+r_{34}`$, a contradiction. So $`\sigma\lt 0`$ and the signs follow. Multiplying (3) for the two edges of a complementary pair gives $`m_1m_2m_3m_4\,w_{ij}w_{kl}=\sigma^2A_1A_2A_3A_4`$ for all three pairs, which is (4).

For $`x\in\mathbb R^2`$, $`r=|x|`$, the Hessian of $`\varphi(|x|)`$ is $`(\varphi''-\varphi'/r)\hat x\hat x^{\mathsf T}+(\varphi'/r)\,\mathrm{Id}`$ with $`\varphi'/r=1-r^{-s}`$ and $`\varphi''-\varphi'/r=s\,r^{-s}`$. Summing over the pairs gives $`Q(v)=K(v)-\sum_{i\lt j}m_im_jw_{ij}|v_i-v_j|^2`$. As $`\Omega`$ has zero row sums, $`\sum_{i\lt j}\Omega_{ij}|v_i-v_j|^2=-\sum_{i,j}\Omega_{ij}\langle v_i,v_j\rangle=-\sigma|L(v)|^2`$. This is (5). $`\square`$

**Lemma 3 (criterion).** Let $`q`$ be as in Lemma 2. Put

```math
M_2=\sum_lA_lq_lq_l^{\mathsf T},\quad n_{ij}=q_i+q_j,\quad d_{ij}=\tfrac1s|A_iA_j|\,r_{ij}^2\,|1-r_{ij}^s|,\quad C_z=\sum_{i\lt j}d_{ij}(n_{ij}-z)(n_{ij}-z)^{\mathsf T}.
```

If $`M_2^2-C_z`$ is positive definite for some $`z\in\mathbb R^2`$, then $`Q(v)\gt 0`$ for all $`v\notin\mathcal T`$.

*Proof.* Put $`\tau_{ij}=A_iA_jr_{ij}`$. We claim, for all $`v`$,

```math
\sum_{i\lt j}\tau_{ij}\,dr_{ij}(v)=0,\qquad \sum_{i\lt j}\tau_{ij}\,dr_{ij}(v)\,n_{ij}=-M_2L(v). \tag{6}
```

Indeed $`\tau_{ij}dr_{ij}=A_iA_j(\langle q_i,v_i\rangle+\langle q_j,v_j\rangle-\langle q_i,v_j\rangle-\langle q_j,v_i\rangle)`$. By symmetry the first sum is $`\sum_{i,j}A_iA_j(\langle q_i,v_i\rangle-\langle q_i,v_j\rangle)`$ over all ordered pairs, and it vanishes by $`\sum A_j=0`$ and $`\sum A_iq_i=0`$. (The terms with $`i=j`$ are zero.) The second sum is $`\sum_{i,j}A_iA_j(\langle q_i,v_i\rangle-\langle q_i,v_j\rangle)(q_i+q_j)`$. The part with $`\langle q_i,v_i\rangle`$ vanishes because $`\sum_jA_j=0`$ and $`\sum_jA_jq_j=0`$. The part $`-\sum A_iA_j\langle q_i,v_j\rangle q_j`$ vanishes because $`\sum_iA_iq_i=0`$. The rest is $`-\sum_jA_j\sum_iA_iq_i\langle q_i,v_j\rangle=-M_2\sum_jA_jv_j`$.

By (3), $`m_im_j=\sigma A_iA_j/w_{ij}`$, and $`|w_{ij}|r_{ij}^s=|1-r_{ij}^s|`$. So with $`\kappa_{ij}=s\,m_im_jr_{ij}^{-s}`$ we get $`\tau_{ij}^2/\kappa_{ij}=d_{ij}/|\sigma|`$. For $`u\in\mathbb R^2`$, (6) and the Cauchy-Schwarz inequality give

```math
\langle u,M_2L(v)\rangle^2=\Big(\sum\tau_{ij}dr_{ij}(v)\langle u,n_{ij}-z\rangle\Big)^2\le\sum\frac{\tau_{ij}^2}{\kappa_{ij}}\langle u,n_{ij}-z\rangle^2\cdot K(v)=\frac1{|\sigma|}\,u^{\mathsf T}C_zuK(v).
```

As $`C_z\succeq0`$ and $`M_2^2-C_z\succ0`$, $`M_2`$ is invertible. Take $`u=M_2^{-1}L`$ with $`L=L(v)`$. Then $`|\sigma||L|^4\le L^{\mathsf T}M_2^{-1}C_zM_2^{-1}L\cdot K(v)`$. If $`L\ne0`$, then $`L^{\mathsf T}M_2^{-1}C_zM_2^{-1}L\lt |L|^2`$. So $`K(v)\gt 0`$ and $`|\sigma||L|^2\lt K(v)`$, that is $`Q(v)\gt 0`$. If $`L=0`$, then $`Q(v)=K(v)\ge0`$, and $`K(v)=0`$ only if all $`dr_{ij}(v)=0`$. In that case subtract an element of $`\mathcal T`$ so that $`v_1=0`$ and $`v_2=0`$ (first a translation, then a rotation about $`q_1`$, because $`v_2\perp q_2-q_1`$). Each of $`v_3,v_4`$ is then orthogonal to two independent vectors, so $`v\in\mathcal T`$. $`\square`$

*Remark.* The masses do not occur in $`M_2`$ and $`C_z`$. With $`z=\bar n`$, the $`d`$-weighted mean of the $`n_{ij}`$, $`C_z`$ is smallest, and $`G=M_2^{-1}C_{\bar n}M_2^{-1}`$ is the matrix of arXiv:2609.35632 (Proposition 3.10 there, for $`a=1`$). The criterion holds for some $`z`$ if and only if $`\lambda_{\max}(G)\lt 1`$, because $`C_z=C_{\bar n}+(\sum d)(z-\bar n)(z-\bar n)^{\mathsf T}`$.

## 3. A sufficient condition on the trace

By congruence, $`M_2^2-C_z\succ0`$ follows from $`\operatorname{tr}(M_2^{-1}C_zM_2^{-1})\lt 1`$. Put $`x_{e}=M_2^{-1}n_{e}`$ and $`W=\sum d_e`$. For $`z=\bar n`$ the trace is $`\sum_ed_e|x_e-\bar x|^2=\frac1W\sum_{e\lt f}d_ed_f|x_e-x_f|^2`$. So a sufficient condition is

```math
\sum_{e\lt f}d_ed_f|x_e-x_f|^2\lt W. \tag{7}
```

**Lemma 4a.** If $`\{i,j,k,l\}=\{1,2,3,4\}`$, then $`P_{ij}:=|M_2^{-1}(q_i-q_j)|^2=r_{kl}^2/(4A_i^2A_j^2)`$, and $`M_2`$ is invertible.

*Proof.* Let $`J`$ be the rotation by 90 degrees and $`u=J(q_k-q_l)`$, so $`\langle x,u\rangle=\det(q_k-q_l,x)`$. Then $`M_2u=\sum_pA_p\langle q_p-q_l,u\rangle q_p=\sum_pA_px_pq_p`$ with $`x_p=\det(q_k-q_l,q_p-q_l)`$, where we used $`\sum A_pq_p=0`$. Here $`x_k=x_l=0`$, and $`\sum_pA_px_p=0`$. So $`M_2u=A_ix_i(q_i-q_j)`$. And $`|x_i|`$ is twice the area of the triangle $`q_kq_lq_i`$, which is $`2|A_j|\neq0`$. So the image of $`M_2`$ contains $`q_1-q_2`$ and $`q_1-q_3`$, and $`M_2`$ is invertible. Taking norms gives the formula. $`\square`$

Two edges with a common vertex, $`e=ik`$ and $`f=jk`$, have $`n_e-n_f=q_i-q_j`$, so $`|x_e-x_f|^2=P_{ij}`$. For the opposite edges $`e=ij`$, $`f=kl`$, the identity $`|\sum c_px_p|^2=-\sum_{p\lt q}c_pc_q|x_p-x_q|^2`$ for $`\sum c_p=0`$ gives $`|x_e-x_f|^2=P_{ik}+P_{il}+P_{jk}+P_{jl}-P_{ij}-P_{kl}`$. After cancelling, the pair $`ik,jk`$ contributes to (7), with $`g_e=|1-r_e^s|/s`$,

```math
\frac{A_k^2}{4|A_iA_j|}\,g_{ik}g_{jk}\,r_{ik}^2r_{jk}^2r_{kl}^2. \tag{8}
```

## 4. The computer-assisted statement

A *Dziobek shape* for $`s`$ is a strictly convex counterclockwise configuration with sides shorter than 1, diagonals longer than 1, and (4). By Lemma 2 every solution of (1) is one.

**Proposition 4.** For every $`s\in[2,20.7679]`$ and every Dziobek shape for $`s`$ there is $`z`$ with $`M_2^2-C_z\succ0`$.

*Proof.* Interval branch and bound in `verify.py`, claim 1 for $`s\in[2,4]`$ and claim 3 for $`s\in[4,20.7679]`$. Sections 5 and 6 describe it and prove its correctness. $`\square`$

The statement is close to optimal. In floating point the supremum of $`\lambda_{\max}(G)`$ is about $`0.34`$ for $`0\le a\le2`$, and it passes 1 near $`a=18.76796`$, at isosceles trapezoids.

## 5. The branch and bound

### 5.1 Parameters

Cyclic shifts of the labels and the reflection of the plane together with $`1\leftrightarrow2`$, $`3\leftrightarrow4`$ map Dziobek shapes to Dziobek shapes. They change $`M_2`$, up to sign, and $`C_z`$ only by an orthogonal conjugation (and $`z`$ accordingly). So we may assume that side 12 is a shortest side and $`r_{14}\le r_{23}`$. Write

```math
\varepsilon=r_{12},\quad r_{13}=1+\varepsilon x,\quad r_{24}=1+\varepsilon y,\quad r_{14}=1-\varepsilon z,\quad r_{23}=1-\varepsilon t .
```

**Lemma 5.** $`0\lt \varepsilon\lt 1`$, $`x,y,z,t\in(0,1)`$, $`t\le z`$, $`r_{14}\ge\varepsilon`$, $`r_{23}\ge\varepsilon`$, $`r_{34}\ge\varepsilon`$, $`x+t\lt 1`$, $`y+z\lt 1`$. Moreover $`r_{14},r_{23}\ge\max(\varepsilon,1-\varepsilon)\ge\frac12`$. With $`w_{ij}`$ as in section 1,

```math
|w_{23}|=\frac{|w_{13}||w_{24}|}{w_{14}},\qquad w_{34}=\frac{|w_{13}||w_{24}|}{w_{12}}. \tag{9}
```

*Proof.* Signs follow from sides $`\lt 1\lt `$ diagonals. By the triangle inequality $`r_{13}\lt \varepsilon+r_{23}`$ and $`r_{24}\lt \varepsilon+r_{14}`$. The first gives $`\varepsilon x+\varepsilon t\lt \varepsilon`$, the second $`\varepsilon y+\varepsilon z\lt \varepsilon`$. All four numbers are positive, so they are below 1. Hence $`r_{14}=1-\varepsilon z\gt 1-\varepsilon`$, and the same for $`r_{23}`$. The rest is the choice of labels and (4). $`\square`$

So $`(\varepsilon,x,y,z,s)`$ determines all six distances. The search space is $`[0,1]^4\times[s_0,s_1]`$, which contains all shapes for $`s\in[s_0,s_1]`$. The ends $`\varepsilon=0`$ and $`z=0`$ are included, and all formulas below are extended there by continuity.

Put $`q_1=0`$, $`q_3=(r_{13},0)`$, $`q_4=r_{14}(\cos\phi,\sin\phi)`$, $`q_2=\varepsilon(\cos\theta,-\sin\theta)`$ with $`\theta=\angle213`$, $`\phi=\angle314`$. Then $`\psi=\angle214=\theta+\phi\lt \pi`$. The cosine law gives

```math
\cos\theta=\frac{(x+t)+\frac\varepsilon2(1+x^2-t^2)}{1+\varepsilon x},\quad \cos\psi=\frac{-(y+z)+\frac\varepsilon2(1+z^2-y^2)}{1-\varepsilon z},\quad \cos\phi=\frac{r_{13}^2+r_{14}^2-r_{34}^2}{2r_{13}r_{14}}. \tag{10}
```

Planarity is the equation

```math
F:=\cos\psi-\cos(\theta+\phi)=0. \tag{11}
```

### 5.2 Monotone quantities

The program encloses each of the following functions by its values at two corners of a box. Lower bounds of $`r_{13}`$ and $`r_{24}`$ are never taken below 1, and upper bounds of $`r_{34}`$ and $`r_{23}`$ never above 1. The list gives the direction in each variable.

1. $`((1+\varepsilon u)^s-1)/(\varepsilon s)=\int_0^u(1+\varepsilon h)^{s-1}dh`$ increases in $`\varepsilon,u,s`$. $`(1-(1-\varepsilon u)^s)/(\varepsilon s)=\int_0^u(1-\varepsilon h)^{s-1}dh`$ increases in $`u`$ and decreases in $`\varepsilon,s`$. These give $`g_{13}/\varepsilon,g_{24}/\varepsilon,g_{14}/\varepsilon,g_{23}/\varepsilon`$. If $`\varepsilon u\ge1`$ at a corner, the base is replaced by 0, and the monotonicity stays true.
2. $`(1-r^s)/s=\int_r^1h^{s-1}dh`$ decreases in $`r`$ and $`s`$. This gives $`g_{12}`$ and $`g_{34}`$.
3. $`|w_{13}|/\varepsilon=(1-(1+\varepsilon x)^{-s})/\varepsilon=\int_0^xs(1+\varepsilon h)^{-s-1}dh`$ increases in $`x`$, decreases in $`\varepsilon`$, and increases in $`s`$ (first form). Multiplied by $`\varepsilon`$ it increases in $`\varepsilon`$. The same holds for $`w_{24}`$ with $`y`$. $`w_{14}/\varepsilon=((1-\varepsilon z)^{-s}-1)/\varepsilon`$ increases in all variables.
4. $`h=w_{23}/\varepsilon`$ is enclosed by (9) and by $`h\le w_{14}/\varepsilon`$ (because $`r_{14}\le r_{23}`$). Then $`t=(1-(1+\varepsilon h)^{-1/s})/\varepsilon=\int_0^h\frac1s(1+\varepsilon k)^{-1/s-1}dk`$ increases in $`h`$ and decreases in $`\varepsilon`$. It decreases in $`s`$ (first form). By (9), $`t`$ increases in $`y`$.
5. $`1/w_{12}=\varepsilon^s/(1-\varepsilon^s)`$ increases in $`\varepsilon`$ and decreases in $`s`$. $`r_{34}=(1+w_{34})^{-1/s}`$ decreases in $`w_{34}`$ and increases in $`s`$. By (9), $`r_{34}`$ decreases in $`y`$.
6. $`\cos\theta`$ increases in $`\varepsilon`$, $`x`$, $`t`$. Indeed $`\partial_t\cos\theta=r_{23}/r_{13}\geq0`$, $`\partial\cos\theta/\partial r_{13}=(r_{13}^2+r_{23}^2-\varepsilon^2)/(2\varepsilon r_{13}^2)\gt 0`$, and $`\partial_\varepsilon\cos\theta`$ has the sign of $`1-(x+t)^2`$. For the upper bound we first move $`\varepsilon`$ up from the true point, where $`x+t\lt 1`$, then $`t`$, then $`x`$. For the lower bound we first move $`t`$ and $`x`$ down, then $`\varepsilon`$. So the sign condition holds on the whole path. (During the moves $`\varepsilon,t\le1`$, so $`r_{23}\ge0`$.)
7. $`\cos\psi`$ increases in $`\varepsilon`$ and decreases in $`y`$, $`z`$. Indeed $`\partial_y\cos\psi=-r_{24}/r_{14}\lt 0`$, $`\partial\cos\psi/\partial r_{14}=(r_{14}^2+r_{24}^2-\varepsilon^2)/(2\varepsilon r_{14}^2)\gt 0`$, and $`\partial_\varepsilon\cos\psi`$ has the sign of $`1-(y+z)^2`$. For the upper bound we first move $`y,z`$ down, then $`\varepsilon`$ up. This needs $`1-\varepsilon z\gt 0`$ at the corner. The program returns the bound 1 if that is not certain. For the lower bound we first move $`\varepsilon`$ down, then $`y`$ and $`z`$ up. The program does not use this bound if $`1-\varepsilon z\gt 10^{-6}`$ is not certain at the corner of largest $`\varepsilon`$ and $`z`$.
8. $`\cos\phi`$ increases in $`r_{13}`$ (the derivative has the sign of $`r_{13}^2-r_{14}^2+r_{34}^2\gt 0`$) and decreases in $`r_{34}`$. In $`r_{14}`$ it is $`\frac{1}{2r_{13}}(\frac B{r_{14}}+r_{14})`$ with $`B=r_{13}^2-r_{34}^2\ge0`$, a convex function with minimum $`\sqrt B/r_{13}`$ at $`r_{14}=\sqrt B`$.
9. The angle at vertex 3 in the triangle 234 has the cosine $`(r_{23}^2+r_{34}^2-r_{24}^2)/(2r_{23}r_{34})`$. It increases in $`r_{23}`$ and $`r_{34}`$, because $`r_{34}\le r_{24}`$ and $`r_{23}\le r_{24}`$, and it decreases in $`r_{24}`$.

### 5.3 Contraction of y

Fix a box and a number $`Y`$. Let a shape in the box have $`y\ge Y`$. By items 4 to 8, its $`\theta`$ and $`\phi`$ are at most the values $`\theta^+,\phi^+`$ computed from the lower corner values of the cosines at $`y=Y`$, and $`\cos\psi\le c^+`$ with the upper corner value at $`y=Y`$. If $`\theta^++\phi^+\le\pi`$, then $`\cos\psi=\cos(\theta+\phi)\ge\cos(\theta^++\phi^+)`$. So if $`c^+\lt \cos(\theta^++\phi^+)`$, no shape in the box has $`y\ge Y`$. If $`\theta^++\phi^+\le\pi`$ is not certain, the right side is replaced by $`-1`$. In the same way, if the lower corner value of $`\cos\psi`$ at $`y=Y`$ is larger than the upper bound of $`\cos(\theta^-+\phi^-)`$, no shape in the box has $`y\le Y`$. Here no sign test is needed: if $`\theta^-+\phi^-\gt \pi`$, then $`\theta+\phi\gt \pi`$ for such shapes, so there are none.

The program applies both tests at the ends of the $`y`$-interval and then in six bisection steps on each side. It drops the box if nothing is left, or if the enclosures contradict $`t\le z`$, $`r_{34}\ge\varepsilon`$, $`r_{14}\ge\varepsilon`$ or (11).

### 5.4 Stage 1

The areas are $`|A_4|=\frac\varepsilon2r_{13}\sin\theta`$, $`A_3=\frac\varepsilon2r_{14}\sin\psi`$, $`|A_2|=\frac12r_{13}r_{14}\sin\phi`$, and $`A_1=|A_2|+|A_4|-A_3`$ because $`\sum A_l=0`$. A second enclosure of $`A_1`$ comes from item 9. All terms of (7) are written with $`A_3/\varepsilon`$, $`|A_4|/\varepsilon`$, $`g_{13}/\varepsilon`$, $`g_{24}/\varepsilon`$, $`g_{14}/\varepsilon`$, $`g_{23}/\varepsilon`$. Then both sides of (7) have the common factor $`\varepsilon^2`$. It is cancelled, and everything is finite at $`\varepsilon=0`$. Explicitly, with $`a_3=A_3/\varepsilon`$, $`a_4=|A_4|/\varepsilon`$, $`R=r^2`$, and $`\hat g`$ for $`g/\varepsilon`$ on the edges 13, 24, 14, 23,

```math
W/\varepsilon^2=A_1|A_2|g_{12}+a_3a_4R_{34}g_{34}+A_1a_3R_{13}\hat g_{13}+|A_2|a_4R_{24}\hat g_{24}+A_1a_4R_{14}\hat g_{14}+|A_2|a_3R_{23}\hat g_{23}.
```

A pair (8) with $`k=1`$ is, for example, $`\frac{A_1^2}{4|A_2|a_3}g_{12}\hat g_{13}R_{13}R_{14}`$, where the factor $`r_{12}^2=\varepsilon^2`$ has been cancelled. The pairs $`13,23`$ and $`14,24`$ keep a factor $`\varepsilon^2`$. The box is *proved* if the upper bound of the left side of (7) is smaller than the lower bound of the right side. If a lower bound of $`A_1,|A_2|,a_3,a_4`$ is below $`10^{-3}`$, the box is not decided at this stage.

### 5.5 Stage 2

It is used for boxes with $`\varepsilon\gt 0.02`$ and lower end of $`z`$ positive. The five variables $`(\varepsilon,x,y,z,s)`$ are taken as independent. The quantities $`r_{ij}`$, $`\cos\theta,\cos\phi,\cos\psi`$, $`F`$, the areas (with $`A_1:=|A_2|+|A_4|-A_3`$), $`M_2`$, $`d_{ij}`$, $`n_{ij}`$ are smooth functions of them on the box, given by (9) to (11). Here $`\sin=(1-\cos^2)^{1/2}`$ and $`\cos(\theta+\phi)=\cos\theta\cos\phi-\sin\theta\sin\phi`$. At true shapes they have their geometric values. The program checks that all arguments of logarithms, roots and quotients are positive on the box. It computes enclosures of the values and of all partial derivatives (forward differentiation). Let $`z_0`$ be a fixed vector (any choice is allowed, the program takes the approximate weighted mean at the centre), and

```math
D=\det(M_2^2-C_{z_0}),\qquad T=\operatorname{tr}(M_2^2-C_{z_0}).
```

*Contraction.* Let $`c`$ be the centre of the box, and let $`p`$ be a true shape in it. Then $`0=F(p)=F(c)+\sum_i\partial_iF(\xi)(p_i-c_i)`$ for a point $`\xi`$ of the box. If $`\partial_yF\lt 0`$ on the box, this encloses $`p_y-c_y=(F(c)+\sum_{i\ne y}\partial_iF(\xi)(p_i-c_i))/|\partial_yF(\xi)|`$. The $`y`$-interval is intersected with the result.

*Centred form.* For any constant $`\mu`$ and $`\Phi\in\{D,T\}`$ a true shape satisfies

```math
\Phi(p)=(\Phi+\mu F)(p)\ge(\Phi+\mu F)(c)-\sum_i\sup|\partial_i(\Phi+\mu F)||p_i-c_i| .
```

The program takes $`\mu`$ so that $`\partial_y(\Phi+\mu F)`$ is about 0 at the centre. If the bound is positive for $`D`$ and for $`T`$, then $`M_2^2-C_{z_0}`$ has positive determinant and trace at every true shape of the box, so it is positive definite, and the box is *proved*.

### 5.6 Exhaustion

A box that is neither excluded nor proved is halved in one variable among $`\varepsilon,x,z,s`$. The two halves share the midpoint, so together they cover the box, and all true shapes of the box stay covered with the contracted $`y`$-interval. The program returns "certified" only when no box is left. So then each true shape with $`s\in[s_0,s_1]`$ lies in a proved box. The slabs used are $`[2,4]`$, $`[4,8]`$, $`[8,14]`$, $`[14,18]`$, $`[18,20]`$, $`[20,20.7]`$, $`[20.7,20.767]`$, $`[20.767,20.76790001]`$, with identical end points of neighbours. In total 5182872 boxes are processed.

## 6. Rounding

All numbers are IEEE double precision numbers, rounded to nearest, with unit roundoff $`u=2^{-53}`$.

*Single operations.* Let $`c`$ be the computed result of one operation $`+,-,\times,/,\sqrt{\ }`$. If $`|c|\ge10^{-280}`$, the exact result differs from $`c`$ by at most half a unit in the last place (ulp) of $`c`$. The functions `dn` and `up` compute $`c\mp(2u|c|+10^{-290})`$. As $`2u|c|`$ is at least one ulp of $`c`$, and rounding is monotone, the results are at most the double below $`c`$ and at least the double above $`c`$. So they enclose the exact result. If $`|c|\lt 10^{-280}`$, the error of the operation is at most $`\max(u|c|,2^{-1074})\lt 10^{-291}`$ and the term $`10^{-290}`$ covers it. Multiplication and division by 2 or 4 are exact. An operation that produces NaN makes every later comparison false. In the program a false comparison never excludes and never proves a box.

*Sums, products and quotients of nonnegative numbers.* In the last part of stage 1 all operands are nonnegative. The functions `mulu`, `addu`, `divu` round every single operation up, and `muld`, `addd`, `divd` round every single operation down and replace a negative result by 0. A denominator is rounded in the opposite direction of its quotient. The three differences take the positive part rounded up and the negative part rounded down. The five products in the sums of section 5.5 are rounded up one by one in the same way. No global allowance is used.

*Exponential.* For $`|x|\le690`$ the program takes $`k`$ as the integer nearest to $`x/\log2`$, $`r=(x-kh)-k\ell`$ with $`h+\ell\approx\log 2`$, where $`h`$ has at most 33 significant bits. So $`kh`$ is exact for $`|k|\le1000`$, and the first difference is exact by Sterbenz' lemma. The error of $`r`$ is below $`6\cdot10^{-17}`$ and $`|r|\lt 0.35`$. Then it evaluates the Taylor polynomial of degree 14 by Horner's rule. The relative errors are as follows. The remainder is below $`10^{-18}`$. The rounding in Horner's rule is at most $`28u(1+10^{-14})e^{0.7}\lt 6.4\cdot10^{-15}`$. The rounding of the coefficients is at most $`14u(1+10^{-14})e^{0.7}\lt 3.2\cdot10^{-15}`$. The error of $`r`$ contributes at most $`7\cdot10^{-17}`$. The sum is below $`1.1\cdot10^{-14}`$. The program multiplies by $`1\mp2\cdot10^{-14}`$, which also covers the two roundings of this step. For $`x\lt -690`$ the lower bound is 0 and the upper bound is that of $`-690`$. For $`x\gt 690`$ the lower bound is that of 690 and the upper bound is $`\infty`$.

*Logarithm.* The value $`y`$ of the library function is not trusted. The program computes $`\eta=|x\,\mathrm{fexp}(-y)-1|`$. If $`\eta\lt 0.1`$, then $`xe^{-y}=1+\zeta`$ with $`|\zeta|\le\eta+1.3\cdot10^{-14}`$. So $`|\log x-y|=|\log(1+\zeta)|\le2|\zeta|\lt 2\eta+6\cdot10^{-14}`$. Otherwise the error bound is $`\infty`$.

*Small $`\varepsilon`$.* For $`\varepsilon\lt 2^{-10}`$ the quotients in items 1, 3 and 4 of section 5.2 lose digits. There the program uses the following bounds, valid for $`0\le\varepsilon u\lt 1`$ and $`s\ge2`$. They come from the integral forms in section 5.2 and from Bernoulli's inequality.

```math
su\le\tfrac{(1+\varepsilon u)^s-1}{\varepsilon}\le su\,e^{(s-1)\varepsilon u},\qquad su(1-(s+1)\varepsilon u)\le\tfrac{1-(1+\varepsilon u)^{-s}}{\varepsilon}\le su,
```

```math
su(1-(s-1)\varepsilon u)\le\tfrac{1-(1-\varepsilon u)^{s}}{\varepsilon}\le su,\qquad su\le\tfrac{(1-\varepsilon u)^{-s}-1}{\varepsilon}\le su\,e^{(s+1)\varepsilon u/(1-\varepsilon u)},
```

```math
\tfrac hs\big(1-(1+\tfrac1s)\varepsilon h\big)\le\tfrac{1-(1+\varepsilon h)^{-1/s}}{\varepsilon}\le\tfrac hs .
```

At $`\varepsilon=0`$ they are equalities.

*Gradients.* The class `J` in the program holds an interval for a value and intervals for five partial derivatives. Sums, products, squares, reciprocals, roots, exponentials and logarithms use the usual rules with the enclosures above. For $`1/x`$, $`\sqrt x`$ and $`\log x`$ the lower end of the argument is tested to be positive.

`verify.py` also compares 111587 bounds from these routines with values computed by mpmath with 50 digits. The arguments include random points, the ends of all ranges and the seam $`\varepsilon=2^{-10}`$. This is a test and not a part of the proof. The same holds for the tests on sampled true shapes in `src/`. The proof of Proposition 4 is the argument of sections 5 and 6 together with the complete run of the program.

## 7. Proof of Theorems A and A0

Put $`s_1=20.7679`$ and $`B=(0,\infty)^4\times[2,s_1]`$. Let $`X`$ be the set of all $`(q,m,s)`$ with $`(m,s)\in B`$ and $`q`$ a strictly convex counterclockwise solution of (1) with $`q_1=0`$, $`q_2=(\xi,0)`$, $`\xi\gt 0`$. Each solution of (1) has exactly one such representative under orientation preserving isometries. Let $`\pi:X\to B`$ be the projection. We show that each fibre has exactly one point. By Lemma 1 this proves the uniqueness statements.

**Step 1. $`\pi`$ is a local homeomorphism.** Let $`(q,m,s)\in X`$. By Lemma 2, $`q`$ is a Dziobek shape. By Proposition 4 and Lemma 3, $`Q(v)\gt 0`$ for $`v\notin\mathcal T`$. The space $`S=\{v:v_1=0,\ v_2\in\mathbb R\times0\}`$ has dimension 5 and meets $`\mathcal T`$ only in 0, so $`(\mathbb R^2)^4=S\oplus\mathcal T`$. Since $`V`$ is invariant, $`q'\in S`$ near $`q`$ is a critical point of $`V`$ if and only if it is a critical point of $`V|_S`$. The Hessian of $`V|_S`$ at $`q`$ is positive definite. By the implicit function theorem the solutions near $`(q,m,s)`$ are the graph of a real-analytic function of $`(m,s)`$, defined in an open neighbourhood in $`\mathbb R^5`$. Strict convexity and $`\xi\gt 0`$ are open conditions. So $`\pi`$ is a local homeomorphism.

**Step 2. $`\pi`$ is proper.** Let $`(q^n,m^n,s^n)\in X`$ with $`(m^n,s^n)\to(m,s)\in B`$. We must find a subsequence with a limit in $`X`$. All sides are shorter than 1 by Lemma 2. So $`q^n`$ is bounded, and we may assume $`q^n\to q`$.

*No collision.* Suppose that some points of $`q`$ coincide. Let $`\Gamma`$ be a set of at least two indices with the same limit point $`c`$, and with $`q_j\ne c`$ for $`j\notin\Gamma`$. Take the inner product of equation (1) for $`i\in\Gamma`$ with $`m_i(q_i-c)`$, and sum over $`i\in\Gamma`$. (We drop the index $`n`$.) The pairs inside $`\Gamma`$ give $`-\sum_{i\lt j\in\Gamma}m_im_j(r_{ij}^{-s}-1)r_{ij}^2`$. The other terms tend to 0, because $`r_{ij}`$ is bounded below for $`i\in\Gamma`$, $`j\notin\Gamma`$, and $`q_i\to c`$. So

```math
\sum_{i\lt j\in\Gamma}m_im_jr_{ij}^{2-s}=\sum_{i\lt j\in\Gamma}m_im_jr_{ij}^2+o(1)\to0 .
```

But $`r_{ij}\to0`$ and $`s\ge2`$, so $`r_{ij}^{2-s}\ge1`$ for large $`n`$, and the left side is bounded below by a positive constant. This is a contradiction. So $`q`$ has no collision, and it solves (1) with $`(m,s)`$.

*Not collinear.* The Hessian depends continuously on the data away from collisions. It is nonnegative along the sequence, so $`Q\ge0`$ at $`q`$. Suppose $`q`$ is collinear. Let $`q_k`$ be an end point, and let $`v`$ move only body $`k`$, by a unit vector perpendicular to the line. Then all $`dr_{ij}(v)=0`$, and the formula in the proof of Lemma 2 gives

```math
Q(v)=-m_k\sum_{j\ne k}m_j(r_{kj}^{-s}-1).
```

All $`q_j-q_k`$ point in the same direction. So (1) gives $`\sum_jm_j(r_{kj}^{-s}-1)r_{kj}=0`$, and by (2)

```math
\sum_{j\ne k}m_j(r_{kj}^{-s}-1)=\sum_{j\ne k}m_j(r_{kj}^{-s}-1)(1-r_{kj})\gt 0 .
```

The inequality is strict because the three distances $`r_{kj}`$ are different, so they are not all 1. Hence $`Q(v)\lt 0`$, a contradiction.

*Strictly convex.* All areas $`A_1,-A_2,A_3,-A_4`$ are $`\ge0`$ at $`q`$. Suppose one of them is 0, for example $`A_4=0`$. The others are similar. As $`q`$ is not collinear, the argument for (3) applies and gives $`m_4m_jw_{4j}=\sigma A_4A_j=0`$ for $`j=1,2,3`$. So $`q_1,q_2,q_3`$ lie on the unit circle around $`q_4`$. But $`A_4=0`$ says that these three different points lie on a line, and a line meets a circle in at most two points. This is a contradiction. So $`q`$ is strictly convex and counterclockwise. Finally $`\xi=|q_1-q_2|\gt 0`$, and $`(q,m,s)\in X`$.

**Step 3.** A proper local homeomorphism from a Hausdorff space to a connected locally compact Hausdorff space has finite fibres with a constant number of points. (The fibre is compact and discrete, so it is finite. The number of points is locally constant: near a fibre $`\{p_1,\dots,p_k\}`$ the disjoint neighbourhoods give at least $`k`$ points. If there were more for a sequence of base points, properness would give a limit in the fibre outside these neighbourhoods.) $`B`$ is connected. So all fibres have the same number of points.

**Step 4. The square.** For equal masses and any $`s\ge2`$ the square with side $`r`$ satisfies (1) if and only if $`r^{-s}+(\sqrt2r)^{-s}=2`$. This has exactly one root $`r\gt 0`$. So the fibres over equal masses are not empty.

**Step 5. Equal masses.** Let $`q`$ be a solution of (1) with $`m_1=\dots=m_4`$. Theorem 1 of Albouy, Fu and Sun (arXiv:0706.1194) says that a convex central configuration is symmetric with respect to one diagonal if and only if the two masses on the other diagonal are equal. They state that their results are true for every negative exponent $`a`$ of their force factor, which is $`r_{ij}^{2a}`$. In our notation this is every $`s\gt 0`$, including the vortex case $`s=2`$. So $`q`$ is symmetric with respect to both diagonals. It is a rhombus. Then all $`|A_i|`$ are equal, and (3) gives $`w_{13}=w_{24}`$. So the diagonals are equal, and $`q`$ is the square of Step 4. The fibre has exactly one point.

By Step 3 every fibre has exactly one point. Then $`\pi`$ is a homeomorphism, and by Step 1 its inverse is real-analytic. This proves Theorem A ($`s\gt 2`$) and Theorem A0 ($`s=2`$). $`\square`$

## 8. Proof of Theorem B

### 8.1 A minimum exists for every exponent

Let $`a\gt 0`$, so $`s\gt 2`$, and $`c(r)=1-r^{-s}`$. Then $`dV=\frac12\sum_{i\lt j}m_im_jc(r_{ij})\,d(r_{ij}^2)`$. Let $`\mathcal C`$ be the open set of strictly convex counterclockwise configurations and $`\mathcal K`$ its closure. All four areas $`[123],[234],[341],[412]`$ are $`\ge0`$ on $`\mathcal K`$.

**Lemma 6.** $`V`$ has a minimum on $`\mathcal K`$. Every minimum point lies in $`\mathcal C`$ and solves (1).

*Proof.* We have $`V=\sum m_im_j\big(\frac{r_{ij}^2}2+\frac{r_{ij}^{2-s}}{s-2}\big)`$, which tends to $`\infty`$ if some $`r_{ij}\to0`$ or some $`r_{ij}\to\infty`$. So $`V`$ has a minimum on $`\mathcal K`$ (modulo translations), at a point $`q`$ without collision. We show $`q\in\mathcal C`$. Then $`q`$ is a critical point, that is a solution of (1).

*(i) $`q`$ is not collinear, but one area vanishes.* After a cyclic relabelling $`[123]=0`$. The total area $`\mathcal A=[123]+[134]=[234]+[124]`$ is positive, otherwise $`q`$ is collinear. So $`[134]=\mathcal A\gt 0`$. Write $`q_2=(1-\theta)q_1+\theta q_3`$. Then $`[124]=\theta\mathcal A\ge0`$ and $`[234]=(1-\theta)\mathcal A\ge0`$. As there is no collision, $`0\lt \theta\lt 1`$. A small motion of $`q_4`$ alone keeps $`[123]=0`$ and the other areas positive. The result is in $`\mathcal K`$, because a small push of $`q_2`$ away from $`q_4`$ puts it into $`\mathcal C`$. So $`\sum_{j\le3}m_jc_{4j}(q_j-q_4)=0`$. The vectors $`q_1-q_4`$ and $`q_3-q_4`$ are independent and $`q_2-q_4=(1-\theta)(q_1-q_4)+\theta(q_3-q_4)`$. So $`m_1c_{14}=-(1-\theta)m_2c_{24}`$ and $`m_3c_{34}=-\theta m_2c_{24}`$. If $`c_{24}\ge0`$, then $`r_{14},r_{34}\le1`$ and $`r_{24}\ge1`$. But $`q_2`$ is an inner point of the segment $`q_1q_3`$, so $`r_{24}\lt \max(r_{14},r_{34})\le1`$, a contradiction. So $`c_{24}\lt 0`$. Now move $`q_2`$ with unit speed perpendicular to the line 13, away from $`q_4`$. This leads into $`\mathcal C`$. The derivatives of $`r_{12}^2`$ and $`r_{23}^2`$ are 0 at the start, and that of $`r_{24}^2`$ is positive. So $`V`$ decreases, a contradiction.

*(ii) $`q`$ is collinear.* Name the bodies $`w_1,\dots,w_4`$ in their order on the line, with positions $`w_1\lt w_2\lt w_3\lt w_4`$. A linear function on the vertices of a strictly convex polygon with different values has only one local maximum in the cyclic order. This passes to limits with different values. So $`w_4`$ is the only local maximum in the cyclic order of the labels, and up to reversal this order is $`(w_1,w_2,w_3,w_4)`$ or $`(w_1,w_2,w_4,w_3)`$. (The third possibility $`(w_1,w_3,w_2,w_4)`$ has the two local maxima $`w_3`$ and $`w_4`$.) In both cases every collinear configuration with the same order on the line is in $`\mathcal K`$. We get it as a limit of points on a flat convex arc, or on two flat arcs with the common ends $`w_1,w_4`$. So motions along the line are allowed, and $`\sum_jm_jc_{ij}(w_j-w_i)=0`$ for each $`i`$ (indices and masses now refer to $`w_i`$). If only $`w_i`$ moves, by $`h`$ perpendicular to the line, all $`r_{ij}^2`$ grow by $`h^2`$, and $`V`$ changes by $`\frac12m_iS_ih^2+O(h^4)`$ with $`S_i=\sum_{j\ne i}m_jc_{ij}`$. By (2), $`(r-1)c(r)\ge0`$, with equality only for $`r=1`$.

Order $`(w_1,w_2,w_3,w_4)`$. Move $`w_4`$. The opposite body $`w_2`$ lies between $`w_1`$ and $`w_3`$. So the new configuration has one straight angle, at $`w_2`$, and lies in $`\mathcal K`$ if we move to the correct side. The equation for $`w_4`$ is $`\sum_{j\le3}m_jc_{4j}r_{4j}=0`$. So $`S_4=-\sum_{j\le3}m_jc_{4j}(r_{4j}-1)\lt 0`$, strictly because the three distances are different. So $`V`$ decreases, a contradiction.

Order $`(w_1,w_2,w_4,w_3)`$. The equation for $`w_1`$ is $`m_2c_{12}r_{12}+m_3c_{13}r_{13}+m_4c_{14}r_{14}=0`$ with $`c_{12}\lt c_{13}\lt c_{14}`$. So $`c_{12}\lt 0`$. The equation for $`w_2`$ is $`m_3c_{23}r_{23}+m_4c_{24}r_{24}=m_1c_{12}r_{12}\lt 0`$. So $`m_3c_{23}+m_4c_{24}\le m_3c_{23}r_{23}+m_4c_{24}r_{24}\lt 0`$ and $`S_2\lt 0`$. Move $`w_2`$. The opposite body $`w_3`$ lies between $`w_1`$ and $`w_4`$. So the new configuration has one straight angle, at $`w_3`$, and lies in $`\mathcal K`$ if we move to the correct side. Again $`V`$ decreases, a contradiction. $`\square`$

### 8.2 Trapezoids for masses (M,M,1,1)

Let $`m_1=m_2=M\gt 1`$ and $`m_3=m_4=1`$. Let $`\mu`$ be the map that reflects the plane and exchanges the labels $`1\leftrightarrow2`$, $`3\leftrightarrow4`$. It preserves $`V`$ and $`\mathcal C`$. It exchanges $`r_{13}`$ with $`r_{24}`$ and $`r_{14}`$ with $`r_{23}`$. Call $`q\in\mathcal C`$ *symmetric* if $`r_{13}=r_{24}`$ and $`r_{14}=r_{23}`$. Then the triangles 123 and 214 are congruent with the common side 12, and 3 and 4 lie on the same side of the line 12. So up to an isometry

```math
q_1=(-\tfrac x2,0),\quad q_2=(\tfrac x2,0),\quad q_3=(\tfrac y2,h),\quad q_4=(-\tfrac y2,h),\qquad x,y,h\gt 0 .
```

With $`\ell=r_{14}=r_{23}`$ and $`d=r_{13}=r_{24}`$ we have $`\ell^2=h^2+(x-y)^2/4`$ and $`d^2=\ell^2+xy`$. The coordinates $`(x,y,\ell)`$ with $`2\ell\gt |x-y|`$ describe all symmetric configurations.

**Lemma 7.** Put $`\delta=1-d^{-s}`$ and $`T=Mx/y`$. A symmetric configuration solves (1) if and only if

```math
x^{-s}=1+\frac\delta T,\qquad y^{-s}=1+\delta T,\qquad \ell^{-s}=1+\delta. \tag{12}
```

A solution of this kind exists. For each one $`0\lt \delta\lt 1`$, $`x\gt y`$, and with $`t=\log(x/y)`$, $`L=\log M`$

```math
\frac1s\log\frac{1+\delta M}{1+\delta/M}\le t\le\frac L{s-1}. \tag{13}
```

*Proof.* The gradient of the $`\mu`$-invariant function $`V`$ at a symmetric configuration is symmetric. So the configuration is critical if and only if the derivatives in $`x,y,\ell`$ vanish. By $`d^2=\ell^2+xy`$ these conditions are $`M^2c(x)x+M\delta y=0`$, $`c(y)y+M\delta x=0`$ and $`c(\ell)+\delta=0`$. This is (12).

*Sign of $`\delta`$.* If $`\delta\le0`$, then $`d\le1`$ and, by the third equation, $`\ell\ge1`$. This contradicts $`d\gt \ell`$. Clearly $`\delta\lt 1`$.

*The ratio.* The first two equations give $`(x/y)^s=\frac{1+\delta T}{1+\delta/T}=\frac{T(1+\delta T)}{T+\delta}`$. Suppose $`x\le y`$, that is $`T\le M`$. Then $`M(1+\delta T)-(T+\delta)=(1-\delta)(M-T)+\delta(M-1)(T+1)\gt 0`$, so $`(x/y)^s\gt T/M=x/y`$. This is impossible for $`x/y\le1`$ and $`s\gt 1`$. So $`x\gt y`$ and $`T\gt M\gt 1`$. As $`1+\delta T\le T+\delta`$, we get $`(x/y)^s\le T=Mx/y`$, the upper bound in (13). The function $`T\mapsto(1+\delta T)/(1+\delta/T)`$ increases and $`T\gt M`$. This is the lower bound.

*Existence.* Fix $`\delta\in[0,1]`$ and consider $`s\log(T/M)=\log(1+\delta T)-\log(1+\delta/T)`$. As a function of $`\log T`$ the right side has the slope $`\frac{\delta T}{1+\delta T}+\frac\delta{T+\delta}`$, which lies in $`[0,1]`$, since $`\frac\delta{T+\delta}\le\frac1{1+\delta T}`$ is equivalent to $`\delta^2T\le T`$. The left side has the slope $`s\gt 2`$. So there is exactly one root $`T(\delta)`$, continuous in $`\delta`$. Define $`x,y,\ell`$ by (12). Then $`(x/y)^s=(T/M)^s`$, so $`T=Mx/y`$. The function $`g(\delta)=\ell^2+xy-(1-\delta)^{-2/s}`$ is continuous on $`[0,1)`$ with $`g(0)=1`$ and $`g\to-\infty`$ for $`\delta\to1`$. So $`g(\delta)=0`$ for some $`\delta\in(0,1)`$, and then $`d^{-s}=1-\delta`$. Finally $`0\lt x,y\lt 1`$ and $`\ell\geq2^{-1/s}\gt 1/2`$. So $`2\ell\gt 1\gt |x-y|`$ and the trapezoid exists. $`\square`$

### 8.3 A deformation that lowers V

**Lemma 8.** Let a symmetric solution of (1) with $`x\gt y`$ be given. Put $`\kappa^2=\frac{4\ell^2}{(x-y)^2}-1`$ and $`\rho=\frac{x+y}{x-y}`$. If

```math
d^{-s}+\frac s2\cdot\frac{xy\,\kappa^2}{d^{s+2}+\rho^2\ell^{s+2}}\lt 1, \tag{14}
```

then it is not a local minimum of $`V`$. The same holds if the term with $`\rho^2`$ is left out.

*Proof.* Fix a real $`\tau`$. For small $`\varphi`$ we build a quadrilateral from side vectors with sum 0. Let $`J`$ be the rotation by $`+90`$ degrees and

```math
e_{12}=(x,0),\quad e_{34}=-y(\cos\varphi,\sin\varphi),\quad w=e_{12}+e_{34},\quad e_{23}=\alpha w+\beta Jw,\quad e_{41}=-w-e_{23}.
```

Here $`|w|^2=x^2+y^2-2xy\cos\varphi\gt 0`$, $`\alpha=-\frac12-\frac{\tau\varphi}{|w|^2}`$ and $`\beta=(\ell^2+\tau\varphi-\alpha^2|w|^2)^{1/2}/|w|`$. At $`\varphi=0`$ the root is $`h\gt 0`$, and we get the given trapezoid. So this is a smooth curve through it.

- $`r_{23}^2=\ell^2+\tau\varphi`$ and $`r_{14}^2=|w|^2(1+2\alpha)+|e_{23}|^2=\ell^2-\tau\varphi`$. The sides 12 and 34 keep their lengths.
- For every quadrilateral $`r_{13}^2+r_{24}^2=r_{12}^2+r_{23}^2+r_{34}^2+r_{14}^2-|e_{12}+e_{34}|^2`$. So $`r_{13}^2+r_{24}^2=2\ell^2+2xy\cos\varphi=2d^2-xy\varphi^2+O(\varphi^4)`$.
- $`r_{13}^2-r_{24}^2=|e_{12}+e_{23}|^2-|e_{23}+e_{34}|^2=x^2-y^2+2\langle e_{23},b\rangle`$ with $`b=e_{12}-e_{34}`$. Here $`\langle w,b\rangle=x^2-y^2`$ and $`\langle Jw,b\rangle=\det(w,b)=-2\det(e_{12},e_{34})=2xy\sin\varphi`$. So the difference is $`-\frac{2\tau\varphi(x^2-y^2)}{|w|^2}+4\beta xy\sin\varphi`$. At $`\varphi=0`$, $`\beta=h/(x-y)=\kappa/2`$ with $`\kappa\gt 0`$. So the difference is $`2\varphi(xy\kappa-\rho\tau)+O(\varphi^2)`$.

The pair function is $`\Psi(Z)=\varphi_s(\sqrt Z)`$ with $`Z=r^2`$, where $`\varphi_s`$ is the function called $`\varphi`$ in section 1. It has $`\Psi'(Z)=\frac12(1-Z^{-s/2})`$ and $`\Psi''(Z)=\frac s4Z^{-(s+2)/2}`$. If $`Z_1+Z_2=2Z_0`$ and $`Z_1-Z_2=2E`$, then $`\Psi(Z_1)+\Psi(Z_2)=2\Psi(Z_0)+\Psi''(Z_0)E^2+O(E^4)`$. We apply this to the diagonals and to the legs. All four have the mass product $`M`$. So

```math
\Delta V=\frac{M\varphi^2}2\Big[-(1-d^{-s})xy+\frac s2\Big(d^{-s-2}(xy\kappa-\rho\tau)^2+\ell^{-s-2}\tau^2\Big)\Big]+O(\varphi^3).
```

For $`P,R\gt 0`$ the minimum of $`P(k-\rho\tau)^2+R\tau^2`$ over $`\tau`$ is $`k^2/(P^{-1}+\rho^2R^{-1})`$. With $`P=d^{-s-2}`$, $`R=\ell^{-s-2}`$ and $`k=xy\kappa`$ the bracket is $`xy`$ times (left side of (14) minus 1). So $`\Delta V\lt 0`$ for small $`\varphi\ne0`$. The choice $`\tau=0`$ gives the version without the term $`\rho^2`$. $`\square`$

**Lemma 9.** Let $`M\gt 1`$ and $`a\gt 0`$. If every symmetric solution satisfies (14), with or without the term $`\rho^2`$, then for the masses $`(M,M,1,1)`$ there are at least three solutions that differ by more than a rotation.

*Proof.* Let $`g`$ be a minimum point of $`V`$ on $`\mathcal K`$ (Lemma 6). It is a solution in $`\mathcal C`$ and a local minimum. By Lemma 8 it is not symmetric. Then $`\mu(g)`$ is also a solution in $`\mathcal C`$, and its distances $`r_{13},r_{24},r_{14},r_{23}`$ differ from those of $`g`$ as labelled quantities. The symmetric solution of Lemma 7 differs from both. By Lemma 1 these are three different solutions of the question. $`\square`$

### 8.4 All large exponents

**Lemma 10.** Let $`M\gt 1`$, $`L=\log M`$, $`s=a+2`$. If

```math
s\ge4L+1\quad\text{and}\quad L^2\big(e^{0.2879\,s}-2\big)\gt 9s^3, \tag{E}
```

then every symmetric solution satisfies (14) without the term $`\rho^2`$. If (E) holds for some $`s`$, it holds for all larger $`s`$.

*Proof.* Take a symmetric solution. By (13), $`x/y\le M^{1/(s-1)}\le e^{1/4}`$. So $`T\le M^{s/(s-1)}`$ and $`T^{-1/s}\ge e^{-1/4}`$. As $`T\gt 1`$ and $`\delta\lt 1`$,

```math
xy=\big[(1+\delta/T)(1+\delta T)\big]^{-1/s}\ge(4T)^{-1/s}\ge4^{-1/s}e^{-1/4},\qquad\ell^2=(1+\delta)^{-2/s}\ge4^{-1/s}.
```

So $`d^2\ge4^{-1/s}(1+e^{-1/4})`$ and $`d^s\ge\frac12(1+e^{-1/4})^{s/2}\ge\frac12e^{0.2879s}`$, because $`\frac12\log(1+e^{-1/4})=0.28796\ldots`$

From (E) and $`L\le(s-1)/4\lt s/4`$ we get $`e^{0.2879s}\gt 2+9s^3\cdot16/s^2=2+144s`$. So $`d^s\gt 1+72s\gt 2`$ and $`\delta\gt \frac12`$.

*Lower bound for $`t`$.* Put $`\Phi(L)=\log(1+\delta e^L)-\log(1+\delta e^{-L})`$. Then $`\Phi(0)=0`$ and with $`\eta=e^L`$

```math
\Phi'(L)=\frac{\delta\eta}{1+\delta\eta}+\frac\delta{\eta+\delta}=\frac{\delta(\eta^2+2\delta\eta+1)}{\delta\eta^2+(1+\delta^2)\eta+\delta}\ge\frac{2\delta}{1+\delta},
```

because $`(1+\delta)(\eta^2+2\delta\eta+1)-2(\delta\eta^2+(1+\delta^2)\eta+\delta)=(1-\delta)(\eta-1)^2\ge0`$. So $`\Phi(L)\ge\frac23L`$, and (13) gives $`t\ge\frac{2L}{3s}`$.

*The inequality.* After multiplication by $`d^s`$ we must show $`d^s\gt 1+\frac s2\cdot\frac{xy\kappa^2}{d^2}`$. Here $`\kappa^2\le\frac{4\ell^2}{(x-y)^2}`$, $`\ell^2\lt d^2`$ and $`\frac{xy}{(x-y)^2}=\frac1{4\sinh^2(t/2)}\le\frac1{t^2}`$. So the right side is at most $`1+\frac{2s}{t^2}\le1+\frac{9s^3}{2L^2}`$. By (E) this is smaller than $`\frac12e^{0.2879s}\le d^s`$.

*Larger $`s`$.* (E) implies $`e^{0.2879s}\gt 2+144s\ge146`$, so $`0.2879s\gt 3`$. With $`b=0.2879`$ the derivative of $`(e^{bs}-2)/s^3`$ has the sign of $`bs\,e^{bs}-3(e^{bs}-2)`$, which is positive for $`bs\ge3`$. So (E) stays true. $`\square`$

### 8.5 The masses (7922,7922,1,1)

**Lemma 11 (computer-assisted).** For $`M=7922`$ and all $`18.768\le a\le36`$ every symmetric solution satisfies (14).

*Proof.* Interval branch and bound over $`(s,\delta)\in[20.768,38]\times[0,1]`$, claim 4 of `verify.py`, with the enclosures of section 6. By (13), $`t\in[0,L/(s-1)]`$. With $`T=Me^t`$, (12) gives

```math
t=\tfrac1s\log\tfrac{1+\delta T}{1+\delta/T},\quad xy=\big[(1+\delta T)(1+\delta/T)\big]^{-1/s},\quad\ell^2=(1+\delta)^{-2/s},\quad d^2=\ell^2+xy,\quad\delta=1-d^{-s}.
```

The program intersects the intervals of $`t`$ and $`\delta`$ with these right sides, several times. A box with an empty intersection contains no solution. Put $`\gamma=(x-y)^2/(xy)=(e^{t/2}-e^{-t/2})^2`$. Then (14) is

```math
d^{-s}+\frac s2\cdot\frac{4\ell^2-\gamma\,xy}{\gamma\,d^{s+2}+(\gamma+4)\,\ell^{s+2}}\lt 1,
```

where the denominator is positive. A box is finished if the upper bound of the left side is below 1. Otherwise it is halved. The program finishes all boxes (39 boxes). Few boxes are enough because the contraction leaves only a short interval for $`\delta`$. $`\square`$

*Proof of Theorem B.* For $`18.768\le a\le36`$ use Lemmas 11 and 9. For $`M=7922`$ and $`s=38`$ condition (E) holds. (The program checks it with intervals. Roughly, $`4L+1\lt 36.92`$, and $`L^2(e^{0.2879\cdot38}-2)\gt 4\cdot10^6`$ while $`9\cdot38^3\lt 5\cdot10^5`$.) By Lemma 10 it holds for all $`a\ge36`$, and Lemma 9 applies. $`\square`$

## 9. Three explicit solutions

**Proposition 12.** Let $`a=30`$ and $`m=(10,10,1,1)`$. There are three strictly convex counterclockwise solutions of (1) with $`(r_{13},r_{24})`$ equal to $`(1.494638,1.235938)`$, $`(1.235938,1.494638)`$ and $`(1.371453,1.371453)`$. Each number has an error below $`10^{-6}`$.

*Proof.* Put $`q_1=0`$, $`q_2=(u_0,0)`$, $`q_3=(u_1,u_2)`$, $`q_4=(u_3,u_4)`$. Let $`f_i`$ be the left side of (1). We solve the five equations $`f_{2,1}=0`$, $`f_3=0`$, $`f_4=0`$. They are enough. Indeed $`\sum m_if_i=0`$ and $`\sum m_i\det(q_i,f_i)=0`$ hold for all $`q`$, because the terms of each pair cancel. So $`m_2u_0f_{2,2}=0`$, hence $`f_2=0`$ since $`u_0\gt 0`$, and then $`f_1=0`$. Let $`Y`$ be an approximate inverse of the derivative $`H'`$ at an approximate zero $`\bar u`$, and let $`U`$ be the cube of radius $`10^{-25}`$ around $`\bar u`$. The program shows with 40-digit intervals that the Krawczyk set $`\bar u-YH(\bar u)+(\mathrm{Id}-YH'(U))(U-\bar u)`$ lies in the interior of $`U`$. So $`U`$ contains exactly one zero of $`H`$ (Krawczyk's theorem). The enclosures of the four areas are positive, and the enclosures of the distances give the printed numbers. $`\square`$

This example needs none of the lemmas in section 8.

## 10. Relation to earlier results

1. *T. S. Tomar, arXiv:2609.35632, Theorem A.* This is the closest earlier result. It proves uniqueness for $`a=1`$ and all masses. Section 7.3(3) there explains which parts carry over to other exponents, and says about an analogue of Theorem A: "We have not attempted this." Theorem A above settles it for $`0\lt a\le18.7679`$. Theorem B shows that it is false for $`a\ge18.768`$. The proof of the bound $`\lambda_{\max}(G)\lt 1`$ there is a chain of plane geometry estimates for $`a=1`$. Ours is a covering of a four-parameter domain by boxes and is different. To be plain about the shares: the Hessian identity, the matrix $`G`$, the criterion and the covering argument are Tomar's. New are the bound for every exponent in $`[0,18.7679]`$, the vortex case for all positive circulations, and Theorem B, which shows that the range cannot be extended to $`18.768`$.
2. *Albouy, Fu, Sun, arXiv:0706.1194.* They prove the symmetry statement used in Step 5 for all exponents, for all $`s\gt 0`$ in our notation. They do not prove uniqueness for general masses.
3. *Fernandes, Mello, Vidal, Nonlinearity 33 (2020), 388 to 407, doi 10.1088/1361-6544/ab4d5f.* The abstract on the publisher's page treats two pairs of equal masses at adjacent vertices of a convex quadrilateral and the interaction $`r^{-a}`$, "the Newtonian case corresponding to $`a=3`$ and the vortex problem corresponding to $`a=2`$". It says "we prove that the isosceles trapezoid is the unique central configuration for every" $`a\ge4/3`$. Their exponent is our $`s=a+2`$. As worded, this contradicts Theorem B and Proposition 12. There the exponents are at least 20.768 and equal to 32, and for the masses $`(10,10,1,1)`$ two solutions that are not trapezoids are certified. The full paper is not openly available and we could not read it, so we do not know whether its theorem has a further hypothesis or where the difference comes from. For exponents $`2\le s\le20.7679`$ our Theorems A and A0 agree with the abstract.
4. *Public review comment on the proposal of this question* (Physics Commons issue 13443, 2026-12-29). It reports two different strictly convex solutions for the masses $`(1,1,3,3)`$ and $`a=40`$, one the mirror image of the other. So the failure for large $`a`$ was noted there first, for one example and without a proof. Theorem B and Proposition 12 are proofs, and Theorem B covers every $`a\ge18.768`$.
5. *Special cases.* For $`a=0`$ and two pairs of equal positive vortices, Hampton, Roberts and Santoprete (arXiv:1208.4204) classify the solutions. The convex ones are rhombi and isosceles trapezoids, in agreement with Theorem A0. For $`a=1`$ and masses in a closed domain, uniqueness has an earlier computer-assisted proof in arXiv:2303.00201.

## 11. What stays open

- The window $`18.7679\lt a\lt 18.768`$. In floating point the first degenerate trapezoid appears at $`a=18.76796\ldots`$ for a mass ratio near $`7922.3`$. We expect that this is the exact threshold, but we do not prove it.
- A proof of Proposition 4 without a computer, and the sharp constant $`c(a)`$ in $`Q\ge c(a)K`$.
- $`-2\lt a\lt 0`$ is not treated.
