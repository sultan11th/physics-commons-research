# Weak coupling uniformly in the rank for the 4D U(N) Wilson model: proof

Partial result on PC-141, block YM-C10. The constants are not explicit and nothing is claimed at beta = 10.

## 0. Setting and statement

**Model.** $`\Lambda=(\mathbb Z/L)^4`$ with $`L\ge5`$ of either parity, $`N\ge1`$, $`\beta\ge1`$. The law of the links has density proportional to $`\exp(bS)`$ with respect to product Haar measure on $`U(N)`$, where $`b=N\beta`$ and $`S=\sum_p\mathrm{Re\,Tr}\,U_p`$. Matrix products are in path order. $`U_{ij}(x)`$ is the loop based at $`x`$ that goes in direction $`i`$, then $`j`$, then back along $`i`$, then back along $`j`$. The standard orientation of a face is $`i\lt j`$, and $`U_{ji}(x)=U_{ij}(x)^*`$.

**Notation.** $`\mathrm{tr}=\mathrm{Tr}/N`$, $`u_{N,L}(\beta)=\mathbb E\,\mathrm{Re\,tr}\,U_p`$, $`\varepsilon=\beta^{-1/2}\le1`$, $`J(M)=(M-M^*)/(2i)`$, $`H(M)=(M+M^*)/2`$.

**Transported field.** Fix a box of $`\mathbb Z^4`$ around $`0`$ that embeds in $`\Lambda`$. For $`x`$ in it let $`g_x`$ be the product of the links along the coordinate path from $`0`$ to $`x`$ in the axis order 1, 2, 3, 4. For a face $`p`$ based at $`x`$ put

```math
\Phi_p=\varepsilon^{-1}g_xJ(U_p)g_x^*.
```

**Gaussian field.** On forms on $`\mathbb Z^4`$ let $`d=\sum_je_j\wedge\partial_j`$ with forward differences, $`d^*`$ its adjoint for counting measure and $`\Delta=dd^*+d^*d=\sum_j\partial_j^*\partial_j`$. Let $`K=d\Delta^{-1}d^*`$ on 2-forms. It is an orthogonal projection in $`\ell^2`$, so $`|K(p,q)|\le1`$. The diagonal symbol in the plane $`(i,j)`$ is $`(\lambda_i+\lambda_j)/\lambda`$ with $`\lambda_j=4\sin^2(k_j/2)`$ and $`\lambda=\sum\lambda_j`$. The six planes add up to 3, hence $`K(p,p)=1/2`$ by symmetry. Put

```math
\Phi^G_p=N^{-1/2}\sum_BB\,\varphi^B_p,
```

where $`B`$ runs over an orthonormal basis of the Hermitian $`N\times N`$ matrices ($`\mathrm{Tr}\,BB'=\delta_{BB'}`$) and the $`\varphi^B`$ are independent centred Gaussian fields with covariance $`K`$.

**Words.** A *word monomial* of degree $`k`$ in $`X_1,\dots,X_k`$ is a product of traces $`\prod_a\mathrm{tr}(X_{j_{a,1}}X_{j_{a,2}}\cdots)`$ in which every index $`1,\dots,k`$ occurs once.

**Theorem 1.** There are constants $`C`$, $`C_q`$ (absolute), $`C_{k,k_0}`$ and $`C_\gamma`$, none depending on $`N`$, $`\beta`$ or $`L`$, such that the following holds for all $`N\ge1`$, $`\beta\ge1`$, $`L\ge5`$.

1. **Tail.** $`P(\|1-U_p\|_{op}\ge s\varepsilon)\le\exp(N(4\log9-s^2/8))`$ for all $`s\gt 0`$. Hence $`\mathbb E\|1-U_p\|_{op}^q\le C_q\beta^{-q/2}`$.
2. **Plaquette and fixed loops.** $`|\beta(1-u_{N,L}(\beta))-\tfrac14|\le C(L^{-4}+\beta^{-3/5})`$. So every periodic accumulation value $`z`$ of $`\mathbb E\,\mathrm{tr}\,U_p`$, at every $`N`$, satisfies $`|z-(1-\tfrac1{4\beta})|\le C\beta^{-8/5}`$. For a fixed closed lattice path $`\gamma`$ with holonomy $`W_\gamma`$, $`|\beta(1-\mathbb E\,\mathrm{Re\,tr}\,W_\gamma)-\tfrac12\langle\gamma,\Delta^{-1}\gamma\rangle|\le C_\gamma(L^{-4}+\beta^{-3/5})`$.
3. **All joint moments.** Let $`w`$ be a word monomial of degree $`k`$ and let the faces $`p_1,\dots,p_k`$ have base points in $`|x|_\infty\le k_0`$ (any planes, repetitions allowed). If the box $`|x|_\infty\le k_0+2`$ embeds in $`\Lambda`$, then

```math
|\mathbb E\,w(\Phi_{p_1},\dots,\Phi_{p_k})-\mathbb E\,w(\Phi^G_{p_1},\dots,\Phi^G_{p_k})|\le C_{k,k_0}(L^{-39/10}+\beta^{-\sigma}),
```

with $`\sigma=1/2`$ for odd $`k`$ (then the Gaussian value is 0) and $`\sigma=3/5`$ for even $`k`$.
4. **The rate 1/2 is attained.** Let $`c`$ be the cube at $`0`$ in directions 1, 2, 3. There is an explicit combination $`Q'_c`$ of commutators of its six face fields (Section 10) with

```math
|\beta^{1/2}\,\mathbb E\,\mathrm{tr}(-(d\Phi)_cQ'_c)-(1-N^{-2})c_0|\le C(L^{-39/10}+\beta^{-1/2}),\qquad c_0=60t^2-6t+\tfrac34\ge\tfrac35.
```

Here $`t=\int(1-\cos k_1\cos k_2)\lambda^{-1}dk/(2\pi)^4`$. So there are absolute $`\beta_0`$, $`L_0`$ such that for all $`N\ge2`$, $`\beta\ge\beta_0`$, $`L\ge L_0`$ some three-letter word in these six fields has $`|\mathbb E\,\mathrm{tr}(\Phi_a\Phi_b\Phi_c)|\ge\beta^{-1/2}/200`$.
5. **Free energy.** $`F_N(\beta)=\lim_LN^{-2}L^{-4}\log\int\exp(-N\beta\sum_p\mathrm{Re\,Tr}(1-U_p))`$ exists and $`|F_N(\beta)+\tfrac32\log\beta-\kappa_N|\le C\beta^{-3/5}`$, where

```math
\kappa_N=3N^{-2}\log\Big(\prod_{j=1}^{N-1}j!\,(2\pi)^{-N/2}\Big)-\tfrac32\log N-\int\log\lambda,\qquad|\kappa_N+\tfrac94+\int\log\lambda|\le C\,\frac{\log(2N)}{N^2}.
```

6. **SU(N).** For $`N\ge2`$ and the group $`SU(N)`$ with the same exponent, items 1, 3 and 4 hold for the traceless fields, with $`B`$ restricted to traceless matrices, and $`|\beta(1-u)-\tfrac14(1-N^{-2})|\le C(L^{-4}+\beta^{-3/5})`$.

**Consequences of item 3.** (a) *Factorization.* For fixed words $`w_1,w_2`$ of traces, $`|\mathbb E w_1w_2-\mathbb Ew_1\mathbb Ew_2|\le C(N^{-2}+L^{-39/10}+\beta^{-1/2})`$. For the Gaussian field this holds with error $`CN^{-2}`$ by the recursion (7.2), since every term that links two traces carries $`N^{-2}`$. (b) *Semicircular limit.* Let $`N,\beta,L\to\infty`$ along any sequence (or take limit points in one parameter at a time, in any order, as long as all three go to infinity). The moments converge to those of a semicircular family with covariance $`K`$, because at $`N=\infty`$ the recursion (7.2) is the one that defines this family. These errors do not vanish as $`N\to\infty`$ at fixed $`\beta`$. So factorization at fixed coupling is not proved. (c) *Plaquette fluctuations.* $`|\beta^2\mathrm{Var}(\mathrm{Re\,tr}\,U_p)-\tfrac1{8N^2}|\le C(L^{-39/10}+\beta^{-3/5})`$ (Section 9).

**What is taken from earlier work.** The transfer cut, the bound for signed averages, the local equations, the filters and the telescoping of a product of two smoothed fields come from public issue #7938 (He), which treats $`SU(3)`$, and it builds on #6570 (Titov) and #7196 (Sun). All of this is proved again below with $`N`$ kept. For each fixed $`N`$, the leading term of the plaquette without a rate already follows from Chatterjee's free energy theorem and convexity (remark in Section 11). New here: every constant is free of $`N`$, all factors of a word are smoothed together (which gives all moments, not only two-point functions), the parity argument that improves $`\beta^{-1/2}`$ to $`\beta^{-3/5}`$, the matching lower bound for odd words, and the free energy with a rate uniform in $`N`$.

## 1. Norms

For a random matrix $`M`$ put $`\|M\|_{(q)}=(\mathbb E\,\mathrm{tr}|M|^q)^{1/q}`$, $`q\ge1`$.

**(1.1)** $`\|\cdot\|_{(q)}`$ is a norm, increases with $`q`$, is invariant under multiplication by random unitary matrices and under $`M\mapsto M^*`$, and $`\|M\|_{(q)}\le(\mathbb E\|M\|_{op}^q)^{1/q}`$. So $`\|J(M)\|_{(q)},\|H(M)\|_{(q)}\le\|M\|_{(q)}`$. These are the standard facts for the finite trace $`\mathbb E\,\mathrm{tr}`$.

**(1.2) Hoelder.** If $`1/r=1/p+1/q`$ then $`\|XY\|_{(r)}\le\|X\|_{(p)}\|Y\|_{(q)}`$. If $`w`$ is a word monomial and $`\sum_j1/q_j\le1`$ then $`|\mathbb E\,w(X_1,\dots,X_k)|\le\prod_j\|X_j\|_{(q_j)}`$. For the second bound apply the matrix Hoelder inequality for the normalized trace in each trace, then the scalar Hoelder inequality for $`\mathbb E`$.

**(1.3) Interpolation.** If $`1/q=\vartheta/2+(1-\vartheta)/4`$ with $`0\le\vartheta\le1`$ then $`\|M\|_{(q)}\le\|M\|_{(2)}^\vartheta\|M\|_{(4)}^{1-\vartheta}`$. This is the scalar Lyapunov inequality for the measure $`A\mapsto\mathbb E\,\mathrm{tr}\,1_A(|M|)`$.

**(1.4) Colour sums.** For $`N\times N`$ matrices, $`\sum_BBMB=\mathrm{Tr}(M)1`$ and $`\sum_B\mathrm{Tr}(BM)\mathrm{Tr}(BM')=\mathrm{Tr}(MM')`$. For Hermitian $`M`$, $`N^{-2}\sum_B\mathbb E|\sqrt N\,\mathrm{Tr}(BM)|^2=\|M\|_{(2)}^2`$.

**Fixed exponents.**

```math
\theta=\tfrac{99}{100},\quad\rho=1-\tfrac\theta2=\tfrac{101}{200},\quad\tfrac1{q_*}=\tfrac\theta2+\tfrac{1-\theta}4=\tfrac{199}{400},\quad p_\circ=\tfrac{1001}{1000}.
```

So $`2/q_*=199/200\lt 1/p_\circ=1000/1001\lt 1`$.

$`C`$ denotes constants that may depend on $`k`$, $`k_0`$ and on norm exponents, never on $`N,\beta,L`$ or on a length scale.

## 2. Transfer operator, tail, rectangles

**Transfer operator.** Choose one axis as time. In an open interval of at most $`L-1`$ time steps change variables so that the temporal links are 1. Given the temporal links this is a gauge change of the spatial links and preserves product Haar measure. One slice can be taken as the slice where the change is the identity. The unused seam carries free Haar variables at the spatial sites, which give the projection $`\Pi`$ onto spatial gauge invariants. For spatial configurations $`X,Y`$ let

```math
T(X,Y)=\sqrt{V(X)V(Y)}\prod_ek(X_e,Y_e),\qquad k(X,Y)=e^{b\,\mathrm{Re\,Tr}XY^*}=e^{bN}e^{-b|X-Y|^2/2},
```

where $`V\gt 0`$ is the weight of the spatial faces of a slice and $`|\cdot|`$ the Hilbert-Schmidt norm. With $`\phi_X(z)=(2b/\pi)^{N^2/2}e^{-b|z-X|^2}`$ on the real space $`\mathbb C^{N\times N}`$ of dimension $`2N^2`$ one has $`\|\phi_X\|=1`$ and $`e^{-b|X-Y|^2/2}=\langle\phi_X,\phi_Y\rangle`$. So $`T`$ is a real, symmetric, positive semidefinite, continuous kernel on a compact space, hence a positive trace class operator. It commutes with $`\Pi`$. The partition function is $`Z=\mathrm{Tr}(\Pi T^L)`$. The slices $`X_0,\dots,X_h`$ of an open block, $`h\le L-1`$, have density

```math
Z^{-1}\prod_{t\lt h}T(X_t,X_{t+1})\,(T^{L-h}\Pi)(X_h,X_0),
```

and $`T^m\Pi`$ is a real positive semidefinite kernel for $`m\ge1`$. By commutation the law of a block does not depend on its position in the interval.

**Lemma 1 (tail).** Item 1 of Theorem 1 holds.

*Proof.* Let time be axis $`i`$ and let $`e`$ be a spatial link in direction $`j`$. In the gauge above, $`U_{ij}=YX^*`$ with $`X=X_{0,e}`$, $`Y=X_{1,e}`$, so $`\|1-U_{ij}\|_{op}=\|X-Y\|_{op}`$. The joint density of slices 0 and 1 is $`k(X_e,Y_e)D(X,Y)`$, where $`D`$ is the product of $`Z^{-1}\sqrt{V(X)V(Y)}`$, the other link factors and $`(T^{L-1}\Pi)(Y,X)`$. By the Schur product theorem $`D`$ is positive semidefinite. For a real vector $`v`$ in $`\mathbb C^{N\times N}`$,

```math
k(X,Y)e^{v\cdot(X-Y)}=e^{bN+|v|^2/(2b)}\langle\phi_X,\phi_{Y+v/b}\rangle.
```

The form $`(F,G)\mapsto\iint\langle F(X),G(Y)\rangle D`$ on Hilbert space valued functions is positive semidefinite. Cauchy-Schwarz bounds the mean of $`e^{v\cdot(X-Y)}`$ by $`e^{|v|^2/(2b)}`$ times the geometric mean of the forms of $`X\mapsto\phi_X`$ and $`Y\mapsto\phi_{Y+v/b}`$, each multiplied by $`e^{bN}`$. Both equal the total mass 1, since a common shift preserves inner products. So $`\mathbb Ee^{v\cdot(X-Y)}\le e^{|v|^2/(2N\beta)}`$.

Let $`\mathcal N`$ be a $`1/4`$-net of the unit sphere of $`\mathbb C^N`$ with at most $`9^{2N}`$ points (volume bound in real dimension $`2N`$). If $`\|M\|_{op}=\mathrm{Re}\,a_0^*Mb_0`$ and $`a,b\in\mathcal N`$ are within $`1/4`$ of $`a_0,b_0`$ then $`\mathrm{Re}\,a^*Mb\ge\|M\|_{op}/2`$. The map $`M\mapsto\mathrm{Re}\,a^*Mb`$ is $`v\cdot M`$ with $`|v|=1`$. The Chernoff bound gives $`P(\mathrm{Re}\,a^*(X-Y)b\ge s\varepsilon/2)\le e^{-N\beta(s\varepsilon)^2/8}=e^{-Ns^2/8}`$. The union over $`9^{4N}`$ pairs gives the tail. For $`s^2\ge64\log9`$ the exponent is at most $`-Ns^2/16\le-s^2/16`$, so all moments of $`\varepsilon^{-1}\|1-U_p\|_{op}`$ are bounded by constants $`C_q`$ free of $`N`$ and $`L`$. Every face has the same law by symmetry. ∎

Since $`|J(U)|\le|1-U|`$ as operators for unitary $`U`$,

```math
\|1-U_p\|_{(q)}\le C_q\varepsilon,\qquad\|\Phi_p\|_{(q)}\le C_q.\tag{2.1}
```

**Lemma 2 (rectangles).** Let $`W`$ be the holonomy of an $`a\times b`$ coordinate rectangle, $`1\le a,b\le L-1`$. Then $`\|1-W\|_{(2)}\le C(ab)^{1/2}\varepsilon`$, $`\|1-W\|_{(q)}\le C_qab\,\varepsilon`$ for every $`q`$, and $`\|1-W\|_{(q_*)}\le C(ab)^\rho\varepsilon`$.

*Proof.* $`W`$ is a product of $`ab`$ conjugated faces or their inverses. Telescoping and (2.1) give the second bound. For the first let the side of length $`a`$ be time. In the time gauge $`W`$ is, up to conjugation and inversion, $`G(X_0)G(X_a)^*`$, where $`G`$ is the product along a straight spatial path of $`b`$ links. For a real coordinate $`f`$ of the matrix $`G`$ let $`M_f`$ be the multiplication operator. Then for $`0\le s\le L-1`$

```math
q_s=\mathbb Ef(X_0)f(X_s)=Z^{-1}\mathrm{Tr}(\Pi T^{L-s}M_fT^sM_f)=Z^{-1}\sum_{i\ \mathrm{inv},\,j}t_i^{L-s}t_j^s|(M_f)_{ij}|^2
```

in a common real eigenbasis of $`T`$ and $`\Pi`$ with eigenvalues $`t_i\ge0`$ of $`T`$, where $`i`$ runs over the range of $`\Pi`$ and $`0^0=1`$. Each summand is convex in the integer $`s\in[0,L-1]`$. This includes $`t_j=0`$, where the summand drops to 0 after $`s=0`$. So $`q_0-q_a\le a(q_0-q_1)`$. As $`\mathbb E|f(X_0)-f(X_s)|^2=2(q_0-q_s)`$, the sum over the $`2N^2`$ real coordinates, divided by $`N`$, gives $`\|1-W_{a\times b}\|_{(2)}^2\le a\|1-W_{1\times b}\|_{(2)}^2`$. Apply this once more with the side $`b`$ as time, and use (2.1). The last bound is (1.3) with $`\vartheta=\theta`$, as $`\theta/2+(1-\theta)=\rho`$. ∎

## 3. Signed averages

**Lemma 3.** Let $`(i,j)`$ be a plane, $`1\le l\le L/8`$, $`L\ge16`$, and let $`c_x`$ be real weights supported on $`|x|_\infty\le l`$. Then

```math
\Big\|\sum_xc_x\Phi_{ij}(x)\Big\|_{(2)}\le C\big(|c|_2+l^{2\rho}\varepsilon|c|_1\big).\tag{3.1}
```

*Proof.* **Step 0, change of tree.** Let $`g'_x`$ be the product along the coordinate path that runs axis $`i`$ first and then the other axes in increasing order, and $`h_x=g'_xg_x^*`$. The path of $`g'`$ arises from that of $`g`$ by moving the segment along axis $`i`$ in front of at most three other segments. Each exchange of two neighbouring segments multiplies by a conjugated rectangle with sides at most $`l`$. So $`\|1-h_x\|_{(q_*)}\le Cl^{2\rho}\varepsilon`$ by Lemma 2. With $`\Phi'_{ij}(x)=h_x\Phi_{ij}(x)h_x^*`$ and (1.2), $`\|\Phi'_{ij}(x)-\Phi_{ij}(x)\|_{(2)}\le Cl^{2\rho}\varepsilon`$. So it is enough to prove for $`\Phi'`$ the bound $`C(|c|_2+l\varepsilon|c|_1)`$.

Let axis $`i`$ be time and write $`x=(t,z)`$. In the time gauge with slice 0 fixed, let $`X_t`$ be the spatial links of slice $`t`$ and $`G_z(X)`$ the product along the spatial coordinate path from 0 to $`z`$, at most $`3l`$ links. Then $`\Phi'_{ij}(t,z)=\varepsilon^{-1}G_z(X_t)J(X_{t+1,e_z}X_{t,e_z}^*)G_z(X_t)^*`$ with $`e_z`$ the link at $`z`$ in direction $`j`$. Indeed the gauge change $`\tau_{(t,z)}`$ satisfies $`g'_{(t,z)}=G_z(X_t)\tau_{(t,z)}`$.

**Step 1, one time step and one fixed $`B`$.** For a row $`a=(a_z)`$ put $`B_z(X)=G_z(X)^*BG_z(X)`$,

```math
A_a(X,Y)=\sqrt N\varepsilon^{-1}\sum_za_z\mathrm{Tr}[B_z(X)J(Y_{e_z}X_{e_z}^*)],\quad A_a^{rev}(X,Y)=A_a(Y,X),\quad O_a=\tfrac12(A_a-A_a^{rev}),\ E_a=\tfrac12(A_a+A_a^{rev}).
```

In the two-slice density replace, only inside the factors $`k`$,

```math
X_{e_z}\to e^{iu\varepsilon N^{-1/2}a_zB_z(X)}X_{e_z},\qquad Y_{e_z}\to e^{iv\varepsilon N^{-1/2}a_zB_z(Y)}Y_{e_z}.
```

The features $`\phi`$ of the changed arguments depend on $`(X,u)`$ alone and on $`(Y,v)`$ alone, by the same map. The other factors form a positive semidefinite kernel. So the integral is a positive semidefinite kernel in $`(u,v)`$ and its mixed derivative at 0 is nonnegative. With $`M=X_{e_z}Y_{e_z}^*`$ the exponent is $`b\sum_z\mathrm{Re\,Tr}(e^{iuc_zB_z(X)}Me^{-ivc_zB_z(Y)})`$, $`c_z=\varepsilon N^{-1/2}a_z`$. As $`\mathrm{Re\,Tr}(iBM)=-\mathrm{Tr}(BJ(M))`$, $`J(M^*)=-J(M)`$ and $`bc_z=\sqrt N\varepsilon^{-1}a_z`$, the first derivatives are $`A_a`$ and $`A_a^{rev}`$. The mixed derivative of the exponent is

```math
b\sum_zc_z^2\mathrm{Re\,Tr}[B_z(X)MB_z(Y)]\le b\sum_zc_z^2=\sum_za_z^2.
```

Hence $`-\mathbb EA_aA_a^{rev}\le|a|_2^2`$. Since $`A_aA_a^{rev}=E_a^2-O_a^2`$,

```math
\mathbb EO_a^2\le|a|_2^2+\mathbb EE_a^2.\tag{3.2}
```

**Step 2, even part, averaged over $`B`$.** With $`J=J(Y_{e_z}X_{e_z}^*)`$, which is odd under the exchange, $`E_a=\sqrt N\,\mathrm{Tr}(BM_a)`$ with the Hermitian matrix $`M_a=(2\varepsilon)^{-1}\sum_za_z(G_z(X)JG_z(X)^*-G_z(Y)JG_z(Y)^*)`$. Telescoping along the path, $`\|G_z(X)-G_z(Y)\|_{(4)}\le3lC\varepsilon`$. By (1.4), (1.2) and (2.1),

```math
N^{-2}\sum_B\mathbb EE_a^2=\|M_a\|_{(2)}^2\le(Cl\varepsilon|a|_1)^2.\tag{3.3}
```

**Step 3, several steps, fixed $`B`$.** $`S_a=TO_a`$ (product of kernels) is real and skew. For steps at distance $`h\ge1`$ in an open block,

```math
K_h(a,a')=\mathbb E[O_a(X_0,X_1)O_{a'}(X_h,X_{h+1})]=-Z^{-1}\sum_{i\ \mathrm{inv},\,j}t_i^{L-h-1}t_j^{h-1}(S_a)_{ij}(S_{a'})_{ij}.
```

So $`-K_h`$ is a symmetric positive semidefinite form in the rows. Let $`n`$ be the number of time steps in the support, $`n\le2l+1`$, so $`2n\le L-1`$. For a block of $`2n`$ steps with the same row $`a`$, positivity of the square gives $`0\le2nK_0(a,a)+2\sum_{h=1}^{2n-1}(2n-h)K_h(a,a)`$ with $`K_0(a,a)=\mathbb EO_a^2`$, hence $`\sum_{h=1}^{n-1}(-K_h)(a,a)\le K_0(a,a)`$. For rows $`a_t`$ that depend on $`t`$ use $`2|K_h(a,a')|\le-K_h(a,a)-K_h(a',a')`$. Each row occurs at most twice for each $`h`$, so

```math
\mathbb E\Big(\sum_tO_{a_t}(X_t,X_{t+1})\Big)^2\le3\sum_tK_0(a_t,a_t).
```

**Step 4.** Take $`a_t=(c_{t,z})_z`$, average the last bound over $`B`$ with weight $`N^{-2}`$, insert (3.2) and (3.3), and add the even parts by the triangle inequality in the norm $`(N^{-2}\sum_B\mathbb E|\cdot|^2)^{1/2}`$. The left side is $`\|\sum c_x\Phi'_{ij}(x)\|_{(2)}`$ by (1.4). ∎

The average over $`B`$ comes before any long path is estimated. This is why no operator norm of a long path and no power of $`N`$ appears.

## 4. Strips, cells and edges

All sites below lie in $`|x|_\infty\le l`$ with $`1\le l\le L/8-3`$. For a positive edge $`e=(x,i)`$ put $`W_e=g_xU_i(x)g_{x+e_i}^*`$. For a face $`s`$ based at $`y`$ put $`V_s=g_yU_sg_y^*`$ in standard orientation, so $`J(V_s)=\varepsilon\Phi_s`$ exactly. For unitary $`V`$,

```math
V-1=iJ(V)-\tfrac12|1-V|^2.\tag{4.1}
```

**Lemma 4 (strips).** $`W_e=V_{s_1}^{\pm1}\cdots V_{s_m}^{\pm1}`$ exactly, with $`m\le3l`$ faces in $`|x|_\infty\le l+1`$. Moreover

```math
\|1-W_e\|_{(q_*)}\le Cl^\rho\varepsilon,\qquad W_e-1=i\varepsilon\sum_{r=1}^m\pm\Phi_{s_r}+\mathcal R,\quad\|\mathcal R\|_{(q_*/2)}\le Cl^{1+\rho}\varepsilon^2.\tag{4.2}
```

The same holds for products of at most four matrices $`W_e^{\pm1}`$ (with $`12l`$ faces).

*Proof.* The path $`g_xU_i(x)`$ is the coordinate path to $`x`$ followed by a step $`i`$. Move this step in front of the segments along axes $`4,3,\dots`$ down to $`i+1`$, one segment at a time. It then joins or cancels in the segment along $`i`$, which gives the path of $`g_{x+e_i}`$. One exchange with a segment of $`n`$ links along axis $`k`$ multiplies by $`\Gamma_n`$, the conjugate of an $`n\times1`$ rectangle by the coordinate path to the start of the segment. Splitting off the last square, $`\Gamma_n=V'_n\Gamma_{n-1}`$, where $`V'_n`$ is a face loop carried to the root along the coordinate path to one of its corners at the end of the segment. That corner differs from the base point of the face by a link of the segment, or not at all, and this link is used by the coordinate path. So $`V'_n=V_s^{\pm1}`$ exactly. There are at most three such exchanges, and every segment has at most $`l`$ links. This proves the product formula. The first bound in (4.2) follows from Lemma 2 for at most three rectangles. For one rectangle

```math
\Gamma_n-1-\sum_{r\le n}(V'_r-1)=\sum_{r\le n}(V'_r-1)(\Gamma_{r-1}-1),
```

and each term has $`\|\cdot\|_{(q_*/2)}\le C\varepsilon\cdot r^\rho\varepsilon`$. For a product of boundedly many unitaries $`W,W'`$ use $`WW'-1-(W-1)-(W'-1)=(W-1)(W'-1)`$, of norm at most $`Cl^{2\rho}\varepsilon^2`$ in $`\|\cdot\|_{(q_*/2)}`$. Finally $`V_s^{\pm1}-1=\pm i\varepsilon\Phi_s-\frac12|1-V_s|^2`$ by (4.1), and the squares add up to at most $`Cl\varepsilon^2`$. As $`2\rho\le1+\rho`$ the claim follows. ∎

**Consequence.** If $`T`$ is a product of at most four $`W_e^{\pm1}`$ and $`q`$ a face, then $`\|T\Phi_qT^*-\Phi_q\|_{(q_1)}\le Cl^\rho\varepsilon`$ with $`1/q_1=1/q_*+1/1000`$, and

```math
T\Phi_qT^*-\Phi_q=i\varepsilon\sum_r\pm[\Phi_{s_r},\Phi_q]+\mathcal R',\qquad\|\mathcal R'\|_{(p_\circ)}\le Cl^{1+\rho}\varepsilon^2.\tag{4.3}
```

This follows from $`T\Phi T^*-\Phi=(T-1)\Phi+\Phi(T-1)^*+(T-1)\Phi(T-1)^*`$, (4.2) and (1.2), as $`199/200+4/1000=999/1000\le1/p_\circ`$ up to monotonicity of the norms, and all norms of $`\Phi_q`$ are bounded.

**Lemma 5 (cells).** For a cell $`c`$ at $`x`$ in directions $`i\lt j\lt k`$, $`\|(d\Phi)_c\|_{(q_1)}\le Cl^\rho\varepsilon`$ and

```math
(d\Phi)_c=i\varepsilon\sum_a\zeta_a[\Phi_{s_a},\Phi_{t_a}]+\mathcal R_c,\qquad\|\mathcal R_c\|_{(p_\circ)}\le Cl^{1+\rho}\varepsilon^2,\tag{4.4}
```

with at most $`Cl`$ terms, $`|\zeta_a|\le1`$, and faces in $`|x|_\infty\le l+2`$.

*Proof.* Compare the paths $`ijk`$ and $`kji`$ from $`x`$ along the chains $`ijk\to jik\to jki\to kji`$ and $`ijk\to ikj\to kij\to kji`$. The quotient of the first and last path is a product of three face loops in two ways. After conjugation by $`g_x`$ this reads $`\hat V_1\hat V_2\hat V_3=\hat V_4\hat V_5\hat V_6`$ with

```math
\hat V_1=V_{ij}(x),\ \hat V_2=W_{(x,j)}V_{ik}(x+e_j)W_{(x,j)}^*,\ \hat V_3=V_{jk}(x),\ \hat V_4=W_{(x,i)}V_{jk}(x+e_i)W_{(x,i)}^*,\ \hat V_5=V_{ik}(x),\ \hat V_6=W_{(x,k)}V_{ij}(x+e_k)W_{(x,k)}^*.
```

Now $`\hat V_1\hat V_2\hat V_3-1=\sum_{m\le3}(\hat V_m-1)+\sum_{m\lt m'\le3}(\hat V_m-1)(\hat V_{m'}-1)+(\hat V_1-1)(\hat V_2-1)(\hat V_3-1)`$. By (4.1) and (2.1), $`(\hat V_m-1)(\hat V_{m'}-1)=-J(\hat V_m)J(\hat V_{m'})+O(\varepsilon^3)`$ in every norm, the triple product is $`O(\varepsilon^3)`$, and $`J(-J_1J_2)=\frac i2[J_1,J_2]`$ for Hermitian $`J_1,J_2`$. Apply $`J`$ to both sides, subtract and divide by $`\varepsilon`$. With $`\hat\Phi_m=\varepsilon^{-1}J(\hat V_m)`$,

```math
\hat\Phi_1+\hat\Phi_2+\hat\Phi_3-\hat\Phi_4-\hat\Phi_5-\hat\Phi_6=-\tfrac{i\varepsilon}2\Big(\sum_{m\lt m'\le3}[\hat\Phi_m,\hat\Phi_{m'}]-\sum_{4\le m\lt m'}[\hat\Phi_m,\hat\Phi_{m'}]\Big)+O(\varepsilon^2).\tag{4.5}
```

Here $`\hat\Phi_m`$ is $`\Phi`$ of the face, conjugated by one $`W_e`$ for $`m=2,4,6`$. Replacing $`\hat\Phi_m`$ by $`\Phi`$ on the right costs $`O(l^\rho\varepsilon^2)`$, on the left use (4.3). The left side with $`\Phi`$ is $`-(d\Phi)_c`$, because $`(d\Phi)_{ijk}=\partial_i\Phi_{jk}-\partial_j\Phi_{ik}+\partial_k\Phi_{ij}`$. ∎

**Edges.** Orient every edge used by the coordinate paths away from 0 and every other edge positively. Let $`L_e`$ be the resulting link matrix, $`a`$ its tail and $`\sigma_e=\pm1`$ its sign relative to the positive direction. The coordinate path to $`a`$ does not use $`e`$. Let $`d_{pe}`$ be the signed incidence. Put

```math
D_e=\varepsilon^{-1}\sum_{p\ni e}d_{pe}\,g_aJ(U_p^{(a)})g_a^*,\tag{4.6}
```

where $`U_p^{(a)}`$ is the loop of $`p`$ in standard orientation based at the corner $`a`$. The matrix that carries the base point of $`p`$ to $`a`$ along the shorter part of $`\partial p`$ turns $`g_aJ(U^{(a)}_p)g_a^*`$ into $`\varepsilon T\Phi_pT^*`$ with $`T`$ a product of at most two $`W^{\pm1}`$. So (4.3) gives, as in (4.4), at most $`Cl`$ terms with

```math
(d^*\Phi)_e-D_e=i\varepsilon\sum_a\zeta_a[\Phi_{s_a},\Phi_{t_a}]+\mathcal R_e,\quad\|\mathcal R_e\|_{(p_\circ)}\le Cl^{1+\rho}\varepsilon^2,\qquad\|(d^*\Phi)_e-D_e\|_{(q_1)}\le Cl^\rho\varepsilon.\tag{4.7}
```

**Integration by parts.** For Hermitian $`B`$ let $`V_{e,B}`$ be the derivation that acts only on the link $`e`$ by $`V_{e,B}L_e=i\sigma_eg_a^*Bg_aL_e`$. Its coefficient does not depend on the link $`e`$, and Haar measure is invariant, so $`\mathbb E[V_{e,B}Y]=-b\,\mathbb E[Y\,V_{e,B}S]`$ for smooth $`Y`$. If $`d_{pe}=\sigma_e`$ then $`L_e`$ occurs in $`U_p`$, and $`B`$ is inserted at the corner $`a`$ with factor $`i\sigma_e=id_{pe}`$. If $`d_{pe}=-\sigma_e`$ then $`L_e^*`$ occurs, $`V_{e,B}L_e^*=-i\sigma_eL_e^*g_a^*Bg_a`$, and the factor is again $`id_{pe}`$. So $`V_{e,B}\mathrm{Re\,Tr}\,U_p=d_{pe}\mathrm{Re\,Tr}(iBg_aU_p^{(a)}g_a^*)=-d_{pe}\mathrm{Tr}(Bg_aJ(U_p^{(a)})g_a^*)`$ and $`V_{e,B}S=-\varepsilon\,\mathrm{Tr}(BD_e)`$. With $`b\varepsilon=N/\varepsilon`$ this gives $`\mathbb E[\mathrm{Tr}(BD_e)Y]=(\varepsilon/N)\mathbb E[V_{e,B}Y]`$. As $`D_e=\sum_BB\,\mathrm{Tr}(BD_e)`$,

```math
\mathbb E[\mathrm{tr}(D_eM)Y']=\frac\varepsilon N\sum_B\mathbb E\,V_{e,B}[\mathrm{tr}(BM)Y'].\tag{4.8}
```

**Derivative of the field.** If the coordinate path to $`y`$ uses $`e`$ then it runs from $`a`$ along $`L_e`$, so $`V_{e,B}g_y=i\sigma_eBg_y`$. Otherwise $`V_{e,B}g_y=0`$. For a face $`q`$ based at $`y`$ with $`e\subset\partial q`$, inserting $`B`$ at the corner $`a`$ gives $`g_y(V_{e,B}U_q)g_y^*=id_{qe}P_{qe}BQ_{qe}`$, where $`P_{qe}=g_y\tau g_a^*`$, $`Q_{qe}=g_a\tau'g_y^*`$ and $`U_q=\tau\tau'`$ is the splitting of the loop at the place of the insertion: just before $`L_e`$ if $`L_e`$ occurs in $`U_q`$, just after $`L_e^*`$ if $`L_e^*`$ occurs. This matters if $`a=y`$ and $`e`$ is the last link of the loop. Then $`\tau=U_q`$ and $`\tau'=1`$. In all cases both matrices are products of at most four $`W^{\pm1}`$. As $`J(iX)=H(X)`$,

```math
V_{e,B}\Phi_q=i\sigma_e1_{\{e\in\mathrm{path}(y)\}}[B,\Phi_q]+\varepsilon^{-1}d_{qe}H(P_{qe}BQ_{qe}).\tag{4.9}
```

## 5. Filters

On $`\mathbb Z^4`$ write $`\cos\vartheta=1-\lambda/8`$, $`\vartheta\in[0,\pi]`$, so $`\sin(\vartheta/2)=\sqrt\lambda/4`$. For integers $`r\ge1`$ let

```math
P_r=\Big(\frac{\sin(r\vartheta/2)}{r\sin(\vartheta/2)}\Big)^8,\qquad G_r=\frac{P_r-P_{2r}}\lambda,
```

and use the same letters for the operators with these symbols (acting on each component of a form) and $`p_r=P_r\delta_0`$.

**Lemma 6.** $`P_1=1`$, $`P_r(0)=1`$. $`P_r`$ and $`G_r`$ are polynomials in $`\lambda`$ of degree at most $`4r-4`$ and $`8r-5`$. With $`\nabla`$ any first difference,

```math
|p_r|_\infty\le Cr^{-4},\quad|p_r|_2\le Cr^{-2},\quad|p_r|_1\le C,\quad|\nabla p_r|_2\le Cr^{-3},\quad|\nabla G_r\delta_0|_2\le Cr^{-1},\quad|\nabla G_r\delta_0|_1\le Cr.
```

*Proof.* $`\sin^2(r\vartheta/2)/\sin^2(\vartheta/2)=(1-\cos r\vartheta)/(1-\cos\vartheta)`$ is a polynomial of degree $`r-1`$ in $`\cos\vartheta`$, with value $`r^2`$ at $`\vartheta=0`$. This gives the degrees, and $`P_r-P_{2r}`$ is divisible by $`\lambda`$. So all kernels vanish at $`\ell^1`$ distance more than $`8r`$. On $`[-\pi,\pi]^4`$ one has $`\frac4{\pi^2}|k|^2\le\lambda\le|k|^2`$, and $`|P_r|\le\min(1,(4/(r\sqrt\lambda))^8)\le C(1+r|k|)^{-8}`$. Integrating $`|P_r|`$, $`|P_r|^2`$, $`\lambda|P_r|^2`$ and $`|P_r-P_{2r}|^2/\lambda`$ in dimension four gives the bounds on $`|p_r|_\infty`$, $`|p_r|_2`$, $`|\nabla p_r|_2`$ and $`|\nabla G_r\delta_0|_2`$. The $`\ell^1`$ bounds follow from Cauchy-Schwarz on a support of at most $`Cr^4`$ sites. ∎

For a unit face vector $`u`$ at a face $`p`$ put $`A_r=\langle P_ru,\Phi\rangle=(P_r\Phi)_p`$, so $`A_1=\Phi_p`$. Since $`P_r-P_{2r}=\Delta G_r=(dd^*+d^*d)G_r`$,

```math
A_r-A_{2r}=\langle d^*G_ru,d^*\Phi\rangle+\langle dG_ru,d\Phi\rangle.\tag{5.1}
```

**Largest scale.** Given $`k_0\ge1`$ let $`R`$ be the largest power of 2 with

```math
R\le\min\Big(\frac L{256k_0},\ \varepsilon^{-61/200}\Big).\tag{5.2}
```

If $`L\lt 256k_0`$ the claims of Theorem 1 follow from (2.1) by enlarging constants, so assume $`R\ge1`$. Then

```math
R^{3+1/100}\varepsilon\le\varepsilon^{1-0.91805}\le1,\qquad R^{-4\theta}\le C(L^{-39/10}+\varepsilon^{6/5}),\qquad R^{-4}\le C(L^{-4}+\varepsilon^{6/5}),\tag{5.3}
```

because $`R\ge\frac12\min(\cdot)`$, $`4\theta=3.96`$ and $`3.96\cdot0.305=1.2078`$. From now on every face centre has $`|x|_\infty\le l_0:=k_0+8R+4`$ and every scale is at most $`R`$, so every site used has $`|x|_\infty\le l_0+8R+4\le25k_0R\le L/8-3`$. (For the last step, $`25k_0R\le25L/256`$ and $`L\ge256`$.)

**Lemma 7.** Let $`s\le R`$ be a power of 2, $`|x|_\infty\le l_0`$, and let $`y`$ be real weights on the faces of one plane with $`|y_{x'}|\le|p_s(x'-x)|`$. Then $`\|\sum_qy_q\Phi_q\|_{(2)}\le Cs^{-2}`$, $`\|\sum_qy_q\Phi_q\|_{(q_*)}\le Cs^{-2\theta}`$, and $`\|\sum_qy_q\Phi_q\|_{(q)}\le C_q`$ for every $`q`$.

*Proof.* The last bound is $`|p_s|_1\le C`$ with (2.1). The first is Lemma 3 with $`l=25k_0R`$. The error is $`C(k_0R)^{2\rho}\varepsilon\le CR^{1.01}\varepsilon\le CR^{-2}\le Cs^{-2}`$ by (5.3). The second is (1.3). ∎

This covers the filtered field $`A_s`$ and also its restriction to any subset of faces, which is needed for the commutators in (4.9).

## 6. One scale

Let $`k\ge2`$, let $`u_1,\dots,u_k`$ be faces with base points in $`|x|_\infty\le l`$, $`1\le l\le l_0`$, let $`r\le R/2`$ be a power of 2, $`s_i\in\{r,2r\}`$ and $`X_i=\langle P_{s_i}u_i,\Phi\rangle`$. Fix $`j`$ and a word monomial $`w`$. By cyclicity

```math
I=\mathbb E\,w(X_1,\dots,X_{j-1},\ \langle(P_r-P_{2r})u_j,\Phi\rangle,\ X_{j+1},\dots,X_k)=\mathbb E\,\mathrm{tr}(\langle(P_r-P_{2r})u_j,\Phi\rangle M)Y',
```

where $`M`$ is the product of the other factors in the trace of $`j`$ and $`Y'`$ the product of the other traces. Put

```math
\kappa_{ji}=\langle d^*G_ru_j,d^*P_{s_i}u_i\rangle.
```

By Lemma 6, $`|\kappa_{ji}|\le C r^{-1}r^{-3}=Cr^{-4}`$. Let

```math
\mathcal M=\sum_{i:\,M=M_1X_iM_2}\kappa_{ji}\,\mathbb E\,\mathrm{tr}(M_1)\mathrm{tr}(M_2)Y'+N^{-2}\sum_{i:\,\mathrm{tr}(M_1X_iM_2)\in Y'}\kappa_{ji}\,\mathbb E\,\mathrm{tr}(MM_2M_1)Y''_i,\tag{6.1}
```

where $`Y''_i`$ is $`Y'`$ without the trace of $`i`$. All moments in $`\mathcal M`$ are word monomials of degree $`k-2`$ in the remaining $`X`$'s.

**Lemma 8.** (i) $`|I-\mathcal M|\le C\varepsilon\,r^{1-2\theta}(l+r)^\rho`$.

(ii) Let $`\mu`$ be the largest $`|\mathbb E\,w'(\Phi_{q_1},\dots,\Phi_{q_{k'}})|`$ over word monomials of degree $`k'\in\{k-1,k+1\}`$ and faces with base points in $`|x|_\infty\le l+16r+3`$. Then $`|I-\mathcal M|\le C\varepsilon^2r(l+r)^{1+\rho}+C\varepsilon r(l+r)\mu`$.

*Proof.* Put $`\alpha=d^*G_ru_j`$ and $`\gamma=dG_ru_j`$. By Lemma 6, $`|\alpha|_1+|\gamma|_1\le Cr`$ and $`|\alpha|_2\le C/r`$. By (5.1),

```math
I=\underbrace{\sum_c\gamma_c\mathbb E\,\mathrm{tr}((d\Phi)_cM)Y'+\sum_e\alpha_e\mathbb E\,\mathrm{tr}(((d^*\Phi)_e-D_e)M)Y'}_{I_1}+\underbrace{\sum_e\alpha_e\mathbb E\,\mathrm{tr}(D_eM)Y'}_{I_2}.
```

All sites are within $`C(l+r)`$ of 0.

*The term $`I_1`$.* For (i) use (1.2). The first factor has $`\|\cdot\|_{(q_1)}\le C(l+r)^\rho\varepsilon`$ by Lemma 5 and (4.7). As $`k\ge2`$ there is another factor $`X_i`$, with $`\|X_i\|_{(q_*)}\le Cr^{-2\theta}`$ by Lemma 7. The remaining factors are bounded in every norm, and $`1/q_1+1/q_*=996/1000\lt 1`$. So $`|I_1|\le Cr(l+r)^\rho\varepsilon r^{-2\theta}`$. For (ii) insert (4.4) and (4.7). The remainders contribute at most $`Cr(l+r)^{1+\rho}\varepsilon^2`$, by (1.2) with the exponent $`p_\circ`$. The explicit part is $`\varepsilon`$ times a combination of moments $`\mathbb E\,\mathrm{tr}([\Phi_s,\Phi_{s'}]M)Y'`$ with total weight at most $`Cr(l+r)`$. Each $`X_i`$ is a combination of $`\Phi_q`$'s with total weight at most $`C`$. So this part is at most $`C\varepsilon r(l+r)\mu`$, with degree $`k+1`$.

*The term $`I_2`$.* By (4.8) and the product rule, $`V_{e,B}`$ acts on each $`X_i=\sum_qy_q\Phi_q`$, $`y=P_{s_i}u_i`$, and by (4.9)

```math
V_{e,B}X_i=i\sigma_e[B,X_i^e]+\varepsilon^{-1}\sum_qy_qd_{qe}H(P_{qe}BQ_{qe}),\qquad X_i^e=\sum_{q:\,e\in\mathrm{path}(q)}y_q\Phi_q.
```

*Commutators.* If $`M=M_1X_iM_2`$ then by (1.4)

```math
\frac\varepsilon N\sum_B\mathrm{tr}(BM_1i\sigma_e[B,X_i^e]M_2)=i\sigma_e\varepsilon\big(\mathrm{tr}(M_1)\mathrm{tr}(X_i^eM_2)-\mathrm{tr}(M_1X_i^e)\mathrm{tr}(M_2)\big).
```

If $`i`$ is in another trace $`\mathrm{tr}(M_1X_iM_2)`$ the result is $`i\sigma_e\varepsilon N^{-2}(\mathrm{tr}(MX_i^eM_2M_1)-\mathrm{tr}(MM_2M_1X_i^e))`$. These are word monomials of degree $`k-1`$ that contain $`X_i^e`$, and $`\|X_i^e\|_{(2)}\le Cr^{-2}`$ by Lemma 7. The sum over $`e`$ costs $`|\alpha|_1\le Cr`$. So they contribute at most $`C\varepsilon r^{-1}`$, which is below the bound in (i), and at most $`C\varepsilon r\mu`$ for (ii).

*Direct terms.* For $`M=M_1X_iM_2`$, (1.4) gives for each $`q`$

```math
\frac1N\sum_B\mathrm{tr}(BM_1H(P_{qe}BQ_{qe})M_2)=\tfrac12\big(\mathrm{tr}(M_1P_{qe})\mathrm{tr}(Q_{qe}M_2)+\mathrm{tr}(M_1Q_{qe}^*)\mathrm{tr}(P_{qe}^*M_2)\big).\tag{6.2}
```

For another trace,

```math
\frac1N\sum_B\mathrm{tr}(BM)\mathrm{tr}(M_1H(P_{qe}BQ_{qe})M_2)=\tfrac1{2N^2}\big(\mathrm{tr}(MQ_{qe}M_2M_1P_{qe})+\mathrm{tr}(MP_{qe}^*M_2M_1Q_{qe}^*)\big).\tag{6.3}
```

With $`P_{qe}=Q_{qe}=1`$ these are $`\mathrm{tr}(M_1)\mathrm{tr}(M_2)`$ and $`N^{-2}\mathrm{tr}(MM_2M_1)`$, and $`\sum_e\alpha_e\sum_qy_qd_{qe}=\langle\alpha,d^*y\rangle=\kappa_{ji}`$. The sum of these main parts is $`\mathcal M`$. The total weight of the difference is at most $`|\alpha|_1\cdot6\cdot|p_{s_i}|_\infty\le Cr^{-3}`$. For (i), $`\|P_{qe}-1\|_{(q_*)}`$ and $`\|Q_{qe}-1\|_{(q_*)}`$ are at most $`C(l+r)^\rho\varepsilon`$ by Lemma 4, so the difference is at most $`Cr^{-3}(l+r)^\rho\varepsilon`$. For (ii) insert (4.2) for $`P_{qe}`$, $`Q_{qe}`$ and their adjoints. The terms of first order are $`\varepsilon`$ times moments of degree $`k-1`$ with total weight at most $`Cr^{-3}(l+r)`$. The remainders and the products of two differences are at most $`Cr^{-3}(l+r)^{1+\rho}\varepsilon^2`$ by (1.2), as $`2/q_*\lt 1`$. ∎

## 7. The Gaussian side

The Gaussian integration by parts formula, applied to $`\Phi^G=N^{-1/2}\sum_BB\varphi^B`$ with (1.4), gives for faces or linear combinations $`\ell_1,\dots,\ell_k`$ of faces and $`X^G_i=\langle\ell_i,\Phi^G\rangle`$

```math
\mathbb E\,\mathrm{tr}(X^G_jM)Y'=\sum_{i:\,M=M_1X_iM_2}\langle\ell_j,K\ell_i\rangle\mathbb E\,\mathrm{tr}(M_1)\mathrm{tr}(M_2)Y'+N^{-2}\sum_{i:\,\mathrm{tr}(M_1X_iM_2)\in Y'}\langle\ell_j,K\ell_i\rangle\mathbb E\,\mathrm{tr}(MM_2M_1)Y''_i.\tag{7.2}
```

Since $`K\Delta=dd^*`$ on 2-forms,

```math
\langle(P_r-P_{2r})u_j,KP_{s_i}u_i\rangle=\langle G_ru_j,dd^*P_{s_i}u_i\rangle=\kappa_{ji}.
```

So for the Gaussian field the identity $`I=\mathcal M`$ of Section 6 holds with error 0. Iterating (7.2), a moment of degree $`k`$ is a sum of at most $`(k-1)!!`$ products of $`k/2`$ covariances with weights in $`[0,1]`$. Odd moments vanish. With all scales equal to $`R`$ the covariances are at most $`|P_Ru|_2|P_Ru'|_2\le CR^{-4}`$, so such moments of even degree $`k\ge2`$ are at most $`CR^{-2k}\le CR^{-4}`$.

## 8. All moments

For $`k\ge0`$, $`1\le l\le l_0`$ and a power $`r\le R/2`$ of 2 let $`\delta_k(l,r)`$ be the largest value of

```math
|\mathbb E\,w(X_1,\dots,X_k)-\mathbb E\,w(X^G_1,\dots,X^G_k)|
```

over word monomials $`w`$ of degree $`k`$, faces $`u_i`$ with base points in $`|x|_\infty\le l`$, and scales $`s_i\in\{r,2r\}`$, where $`X_i=\langle P_{s_i}u_i,\Phi\rangle`$. Let $`\delta_k(l,R)`$ be the same with all scales equal to $`R`$.

**Degrees 0 and 1.** $`\delta_0=0`$. Also $`\delta_1=0`$, because $`\mathbb E\,\mathrm{tr}\,\Phi_p=\varepsilon^{-1}\mathbb E\,\mathrm{Im\,tr}\,U_p=0`$ by the symmetry $`U\mapsto\bar U`$.

**Recursion.** Let $`k\ge2`$ and $`r\le R/2`$. Replace the factors of scale $`r`$ by scale $`2r`$ one after the other. Each replacement is an $`I`$ of Section 6. After the last one all scales are $`2r`$. Lemma 8, the same identity for the Gaussian field, and $`|\kappa_{ji}|\le Cr^{-4}`$ give

```math
\delta_k(l,r)\le\delta_k(l,2r)+Cr^{-4}\delta_{k-2}(l,r)+C\,\mathrm{Er}_k(l,r),\tag{8.1}
```

where $`\mathrm{Er}_k`$ is the bound in (i) or in (ii) of Lemma 8.

**Terminal value.** For $`k\ge2`$ use (1.2) with two factors in $`\|\cdot\|_{(q_*)}`$ and the others in large norms. By Lemma 7 and Section 7, $`\delta_k(l,R)\le CR^{-4\theta}`$. For $`k=2`$ use two factors in $`\|\cdot\|_{(2)}`$, which gives $`\delta_2(l,R)\le CR^{-4}`$.

**Proposition 9.** For every $`k`$ there is $`C`$ with $`\delta_k(l,r)\le C(l^\rho\varepsilon+R^{-4\theta})`$ for all $`1\le l\le l_0`$ and all $`r\le R`$.

*Proof.* Induction on $`k`$ in steps of 2 from $`\delta_0=\delta_1=0`$. By Lemma 8 (i),

```math
\sum_r\mathrm{Er}_k(l,r)\le C\varepsilon\sum_{r=2^m}r^{-49/50}(l^\rho+r^\rho)\le Cl^\rho\varepsilon,
```

since $`-49/50+101/200\lt 0`$. Sum (8.1) over the dyadic scales from $`r`$ to $`R/2`$ and use $`\sum r^{-4}\le C`$. ∎

At $`r=1`$ the choice of all scales equal to 1 is the field $`\Phi`$ itself. For odd $`k`$ the Gaussian moments vanish. So, for odd $`k`$ and faces with base points in $`|x|_\infty\le l\le l_0`$,

```math
|\mathbb E\,w(\Phi_{q_1},\dots,\Phi_{q_k})|\le C(l^\rho\varepsilon+R^{-4\theta}).\tag{8.2}
```

With $`l=k_0`$ and (5.3) this proves item 3 of Theorem 1 for odd $`k`$.

**Even degree.** Let $`k`$ be even and $`l=k_0`$. In Lemma 8 (ii) the degrees $`k\pm1`$ are odd, and the faces have base points in $`|x|_\infty\le k_0+16r+3\le l_0`$ as $`r\le R/2`$. So $`\mu\le C(r^\rho\varepsilon+R^{-4\theta})`$ by (8.2), and

```math
\mathrm{Er}_k(k_0,r)\le C\big(\varepsilon^2r^{2+\rho}+\varepsilon r^2R^{-4\theta}\big),\qquad\sum_{r\le R/2}\mathrm{Er}_k(k_0,r)\le C\big(\varepsilon^2R^{2+\rho}+\varepsilon R^{2-4\theta}\big).
```

By (5.2), $`\varepsilon^2R^{2.505}\le\varepsilon^{2-0.764025}\le\varepsilon^{6/5}`$. Also $`\varepsilon\le R^{-200/61}\le R^{-3.27}`$, so $`\varepsilon R^{-1.96}\le R^{-5}\le R^{-4}`$. Induction in (8.1) over even $`k`$ gives

```math
\delta_k(k_0,1)\le C(\varepsilon^{6/5}+R^{-4\theta}),\qquad\delta_2(k_0,1)\le C(\varepsilon^{6/5}+R^{-4}).\tag{8.3}
```

For $`k=2`$ the lower degree is 0 and contributes nothing. With (5.3) this proves item 3 for even $`k`$. ∎

## 9. Plaquette, loops, fluctuations

For unitary $`U`$ with eigenvalues $`e^{i\vartheta}`$ and $`s=|1-e^{i\vartheta}|^2`$ one has $`\sin^2\vartheta=s-s^2/4`$ and $`1-\cos\vartheta=s/2`$. So

```math
\beta(1-\mathrm{Re\,tr}\,U_p)=\tfrac12\mathrm{tr}\,\Phi_p^2+\tfrac\beta8\mathrm{tr}|1-U_p|^4,\tag{9.1}
```

and the last term is $`O(\varepsilon^2)`$ in every $`L^q`$. By (8.3) with $`k=2`$, $`k_0=1`$ and $`\mathbb E\,\mathrm{tr}(\Phi^G_p)^2=K(p,p)=\frac12`$, $`|\beta(1-u_{N,L})-\frac14|\le C(L^{-4}+\beta^{-3/5})`$. For $`5\le L\lt 256`$ this is trivial with a larger $`C`$, so the rate $`L^{-4}`$ has content only for large $`L`$. Let $`L\to\infty`$ along a subsequence to get the statement on accumulation values. The mean of $`\mathrm{Im\,tr}\,U_p`$ is 0, so the accumulation values are real.

*Loops.* Let $`\gamma`$ start at $`x`$ and stay in $`|x|_\infty\le k_0`$. Then $`g_xW_\gamma g_x^*`$ is the product of the $`W_e^{\pm1}`$ along $`\gamma`$, so it is a product of a number of $`V_s^{\pm1}`$ that depends on $`\gamma`$ only. As in the proof of Lemma 5, $`\varepsilon^{-1}J(g_xW_\gamma g_x^*)=\Psi+\varepsilon\mathcal Q+O(\varepsilon^2)`$ in every norm, with $`\Psi=\sum_{s}\Sigma_s\Phi_s`$, $`\Sigma`$ a 2-chain with $`d^*\Sigma=\gamma`$ as a 1-chain, and $`\mathcal Q`$ a fixed combination of commutators of two fields. So (9.1) for $`W_\gamma`$ gives $`\beta(1-\mathbb E\,\mathrm{Re\,tr}\,W_\gamma)=\frac12\mathbb E\,\mathrm{tr}\Psi^2+\varepsilon\mathbb E\,\mathrm{tr}(\Psi\mathcal Q)+O(\varepsilon^2)`$. The middle term has degree 3 and is at most $`C\varepsilon(\varepsilon+R^{-4\theta})\le C(\varepsilon^2+R^{-4})`$ by (8.2). The first is $`\frac12\langle\Sigma,K\Sigma\rangle=\frac12\langle\gamma,\Delta^{-1}\gamma\rangle`$ up to (8.3). This proves item 2.

*Fluctuations.* By (9.1), $`\beta^2\mathrm{Var}(\mathrm{Re\,tr}\,U_p)=\frac14\mathrm{Var}(\mathrm{tr}\,\Phi_p^2)+O(\varepsilon^2)`$. The two moments in the variance have even degree 4 and 2. For the Gaussian field $`\mathrm{tr}(\Phi^G_p)^2=N^{-2}\sum_B(\varphi^B_p)^2`$ has variance $`N^{-4}\cdot N^2\cdot2K(p,p)^2=1/(2N^2)`$. This gives $`1/(8N^2)`$.

## 10. The rate for odd words is attained

Let $`c`$ be the cube at $`x=0`$ with $`(i,j,k)=(1,2,3)`$. The coordinate paths to $`e_1,e_2,e_3`$ are single links, so $`W_{(0,1)}=W_{(0,2)}=W_{(0,3)}=1`$. In (4.5) $`\hat\Phi_m=\Phi_m`$ with

```math
\Phi_1=\Phi_{12}(0),\ \Phi_2=\Phi_{13}(e_2),\ \Phi_3=\Phi_{23}(0),\ \Phi_4=\Phi_{23}(e_1),\ \Phi_5=\Phi_{13}(0),\ \Phi_6=\Phi_{12}(e_3).
```

Put $`Q'_c=-i(\sum_{m\lt m'\le3}[\Phi_m,\Phi_{m'}]-\sum_{4\le m\lt m'}[\Phi_m,\Phi_{m'}])`$, which is Hermitian. Then (4.5) reads $`-(d\Phi)_c=\frac\varepsilon2Q'_c+O(\varepsilon^2)`$ in every norm. Therefore

```math
\varepsilon^{-1}\mathbb E\,\mathrm{tr}(-(d\Phi)_cQ'_c)=\tfrac12\mathbb E\,\mathrm{tr}(Q'_c)^2+O(\varepsilon).
```

The right side has degree 4. By item 3 it equals its Gaussian value up to $`C(L^{-39/10}+\beta^{-1/2})`$. For Gaussian fields $`a,b,a',b'`$ with covariances $`\langle\cdot,\cdot\rangle`$, (7.2) gives

```math
\mathbb E\,\mathrm{tr}([a,b][a',b'])=2(1-N^{-2})\big(\langle b,a'\rangle\langle a,b'\rangle-\langle a,a'\rangle\langle b,b'\rangle\big).
```

Let $`\epsilon_{mm'}=1`$ for $`m\lt m'\le3`$ and $`-1`$ for $`4\le m\lt m'`$. Then $`\frac12\mathbb E\,\mathrm{tr}(Q'^G_c)^2=(1-N^{-2})c_0`$ with

```math
c_0=\sum\epsilon_{mm'}\epsilon_{nn'}\big(K_{mn}K_{m'n'}-K_{m'n}K_{mn'}\big),\qquad K_{mn}=K(p_m,p_n).
```

**Value of $`c_0`$.** $`K(p,q)=\langle d^*p,\Delta^{-1}d^*q\rangle`$ is a signed sum of $`G(0)`$, $`G(e_1)`$, $`G(e_1+e_2)`$ with $`G=\Delta^{-1}\delta_0`$, because parallel edges of one cube differ by 0, one or two unit steps. As $`\Delta G=\delta_0`$, $`G(0)-G(e_1)=1/8`$. Put $`t=G(0)-G(e_1+e_2)`$. The signs in each $`K(p,q)`$ add up to 0 for each direction. Counting edges gives, for two faces of the cube, $`K=\frac12`$ if they are equal, $`4t-\frac12`$ if they are opposite, and $`\pm(\frac14-t)`$ if they share an edge. With the signs of the six faces listed above (the matrix is printed by `verify.py` and the expansion is done there in exact arithmetic),

```math
c_0=60t^2-6t+\tfrac34=60\big(t-\tfrac1{20}\big)^2+\tfrac35\ge\tfrac35.
```

Numerically $`t\in[0.14221,0.14222]`$ and $`c_0\in[1.1102,1.1103]`$, but only $`c_0\ge3/5`$ is used. The numerical value comes from the heat kernel formula $`t=\int_0^\infty e^{-8s}I_0(2s)^2(I_0(2s)^2-I_1(2s)^2)\,ds`$ with a nonnegative integrand. Put $`x=2s`$. From $`1-\cos a\ge2a^2/\pi^2`$ and $`1-\cos a\le a^2/2`$ on $`[0,\pi]`$ one gets $`e^{-x}I_0(x)\le\frac12\sqrt{\pi/(2x)}`$ and $`e^{-x}(I_0(x)-I_1(x))\le\frac{\pi^{5/2}}8(2x)^{-3/2}`$. With $`I_0+I_1\le2I_0`$ the integrand is at most $`Ax^{-3}`$, where $`A=2(\pi/8)^{3/2}\frac{\pi^{5/2}}8\,2^{-3/2}`$. So the part $`s\gt S`$ is at most $`A/(16S^2)`$, which is below $`6\cdot10^{-9}`$ for $`S=2000`$. The integral up to $`S`$ is computed in floating point.

**Conclusion.** $`-(d\Phi)_c`$ is a signed sum of 6 fields and $`Q'_c`$ a signed sum of 12 products of two fields. So $`\mathbb E\,\mathrm{tr}(-(d\Phi)_cQ'_c)`$ is a sum of 72 moments of three-letter words with coefficients of modulus 1. For $`N\ge2`$ it is at least $`\varepsilon(\frac34\cdot\frac35-C(L^{-39/10}+\varepsilon))`$. As $`\frac9{20\cdot72}=\frac1{160}\gt \frac1{200}`$, for $`\beta\ge\beta_0`$ and $`L\ge L_0`$ at least one of the 72 moments has modulus at least $`\varepsilon/200`$. The Gaussian values are 0. This proves item 4. For $`N=1`$ all odd moments vanish by $`U\mapsto\bar U`$. ∎

## 11. Free energy

**The limit exists.** For fixed $`N,\beta`$ let $`Z^{free}_n`$ be the integral for the box $`\{0,\dots,n-1\}^4`$ with free boundary and exponent $`-N\beta\sum\mathrm{Re\,Tr}(1-U_p)`$. Every summand satisfies $`0\le\mathrm{Re\,Tr}(1-U_p)\le2N`$. Dropping the faces that meet two blocks of a partition increases the integral. So $`\log Z^{free}`$ is subadditive over partitions into boxes, and it is at least $`-CN^2\beta n^4`$. Hence $`n^{-4}\log Z_n^{free}`$ converges. The torus has at most $`CL^3`$ more faces than the free box. So $`0\le\log Z^{free}_L-\log Z^{per}_L\le CN^2\beta L^3`$, and both have the same limit $`N^2F_N(\beta)`$.

**Rate.** Let $`F_{N,L}=N^{-2}L^{-4}\log Z^{per}_L`$. There are $`6L^4`$ faces, so $`dF_{N,L}/d\beta=-6(1-u_{N,L}(\beta))`$. By item 2, for $`1\le\beta\le\beta_1`$,

```math
\Big|\big[F_{N,L}(s)+\tfrac32\log s\big]_{s=\beta}^{\beta_1}\Big|=\Big|\int_\beta^{\beta_1}\frac6s\big(s(1-u_{N,L}(s))-\tfrac14\big)ds\Big|\le6C\int_\beta^{\beta_1}\big(L^{-4}s^{-1}+s^{-8/5}\big)ds.
```

Let $`L\to\infty`$ with $`\beta_1`$ fixed. The first term vanishes and the rest is at most $`10C\beta^{-3/5}`$. Let $`\beta_1\to\infty`$. Chatterjee, arXiv:1602.01222, Theorem 2.1, for $`d=4`$ with $`g_0^2=1/(N\beta_1)`$, first $`n\to\infty`$ and then $`g_0\to0`$, gives

```math
F_N(\beta_1)+\tfrac32\log\beta_1\to-\tfrac32\log N+3N^{-2}\log\Big(\prod_{j=1}^{N-1}j!\,(2\pi)^{-N/2}\Big)+K_4.
```

His theorem is a joint limit in $`n`$ and $`g_0`$, so it contains this iterated one. The terms $`-d/n`$ and $`n^{-d}`$ there vanish as $`n\to\infty`$. By Brennecke, arXiv:2511.07297, Theorem 2, $`K_4=-\int\log\lambda`$. So the limit is $`\kappa_N`$ and the first claim of item 5 is proved with a constant free of $`N`$.

**Remark (what was known at fixed $`N`$).** For each fixed $`N`$ the leading term of item 2, for all accumulation values and without a rate, already follows from Chatterjee's theorem and convexity. $`F_{N,L}`$ is convex in $`\beta`$, since its second derivative is a variance. Let $`u_{N,L_j}(\beta)\to z`$ and $`0\lt h\lt 1`$. Convexity gives $`F_{N,L}(\beta(1\pm h))-F_{N,L}(\beta)\ge\mp6\beta h(1-u_{N,L}(\beta))`$. Let $`L_j\to\infty`$. Then

```math
\frac{F_N(\beta)-F_N(\beta(1+h))}{6h}\le\beta(1-z)\le\frac{F_N(\beta(1-h))-F_N(\beta)}{6h}.
```

As $`\beta\to\infty`$ at fixed $`N`$ the two sides tend to $`\frac{\log(1+h)}{4h}`$ and $`-\frac{\log(1-h)}{4h}`$, because $`F_N(\beta)+\frac32\log\beta`$ converges. Then $`h\to0`$ gives $`\beta(1-z)\to\frac14`$, uniformly over the accumulation values $`z`$ at $`\beta`$. New in item 2 are the rate and the uniformity in $`N`$ and $`L`$.

**Large $`N`$.** By Stirling, $`\log j!=(j+\frac12)\log j-j+\frac12\log2\pi+O(1/j)`$ for $`j\ge1`$. By the Euler-Maclaurin formula $`\sum_{j\lt N}j\log j=\frac{N^2}2\log N-\frac{N^2}4-\frac N2\log N+O(\log2N)`$ and $`\sum_{j\lt N}\log j=N\log N-N+O(\log2N)`$. Hence

```math
\sum_{j\lt N}\log j!=\tfrac{N^2}2\log N-\tfrac34N^2+\tfrac N2\log2\pi+O(\log2N),
```

and $`\kappa_N=-\frac94-\int\log\lambda+O(N^{-2}\log2N)`$. So every limit point of $`F_N(\beta)`$ as $`N\to\infty`$ is within $`C\beta^{-3/5}`$ of $`-\frac32\log\beta-\frac94-\int\log\lambda`$, and the limits $`N\to\infty`$ and $`\beta\to\infty`$ of $`F_N(\beta)+\frac32\log\beta`$ can be taken in either order. ∎

## 12. SU(N)

Let $`N\ge2`$, let the links be in $`SU(N)`$ and keep the exponent $`N\beta S`$. Let $`\pi(M)=M-\mathrm{tr}(M)1`$ and $`\Phi_p=\varepsilon^{-1}g_x\pi(J(U_p))g_x^*`$. The basis $`B`$ now runs over an orthonormal basis of the traceless Hermitian matrices, also in $`\Phi^G`$. Sections 2 to 8 need these changes only.

* *Section 2.* The kernel $`k`$ is the restriction of the same Gaussian kernel to $`SU(N)`$. Nothing changes. $`\|\pi(M)\|_{(q)}\le2\|M\|_{(q)}`$.
* *Section 3.* The changed arguments of $`\phi`$ need not lie in the group, only in $`\mathbb C^{N\times N}`$. So (3.2) holds for every Hermitian $`B`$. Averaging over traceless $`B`$ gives $`\|\pi(M)\|_{(2)}^2`$ in (1.4), and Lemma 3 holds.
* *Trace part.* Let $`\tau_p=\mathrm{Im\,tr}\,U_p`$, so $`J(V_s)=\varepsilon\Phi_s+\tau_s`$. **Claim:** $`\mathbb E\tau_p^2\le C\varepsilon^{2+6/5}`$. *Proof.* Take $`B=N^{-1/2}1`$ and one face in (3.2). Then $`A_a=\varepsilon^{-1}N\tau_p`$ and $`E_a=0`$, since $`B`$ is central. So $`\mathbb E\tau_p^2\le\varepsilon^2N^{-2}`$, which proves the claim if $`N\ge\beta^{3/10}`$. Let $`N\lt \beta^{3/10}`$ and let $`e^{i\vartheta_j}`$, $`|\vartheta_j|\le\pi`$, be the eigenvalues of $`U_p`$. As $`\det U_p=1`$, $`\sum\vartheta_j\in2\pi\mathbb Z`$. If the sum is 0 then $`|\tau_p|=|N^{-1}\sum(\sin\vartheta_j-\vartheta_j)|\le\mathrm{tr}|\vartheta|^3/6\le C\,\mathrm{tr}|1-U_p|^3`$, and $`\mathbb E\tau_p^2\le C\varepsilon^6`$ on this event. Otherwise some $`|\vartheta_j|\ge2\pi/N`$, so $`\|1-U_p\|_{op}\ge\frac2\pi\cdot\frac{2\pi}N=\frac4N`$. By Lemma 1 with $`s\varepsilon=4/N`$ this has probability at most $`\exp(4N\log9-2\beta/N)\le\exp(4\log9\,\beta^{3/10}-2\beta^{7/10})\le C\varepsilon^{16/5}`$, and $`|\tau_p|\le1`$. ∎
* *Section 4.* In (4.2) add $`\sum_r\pm i\tau_{s_r}`$ to the first-order part. It is a multiple of 1, so it drops out of all commutators. (4.3), (4.4), (4.5), (4.7) hold for the traceless fields after applying $`\pi`$, which does not change commutators. (4.6) has $`\pi(J)`$, and (4.8) holds with traceless $`B`$. In (4.9) $`H`$ becomes $`\pi\circ H`$.
* *Section 6.* For traceless $`B`$, $`\frac1N\sum_BBMB=\mathrm{tr}(M)1-N^{-2}M`$. In the commutator terms the added element $`B\propto1`$ gives 0, so they are the same as before. The right side of (6.2) becomes the old one minus $`\frac1{2N^2}(\mathrm{tr}(M_1P_{qe}Q_{qe}M_2)+\mathrm{tr}(M_1Q_{qe}^*P_{qe}^*M_2))`$ and minus $`\frac1{2N^2}(\mathrm{tr}(M_1M_2Q_{qe}P_{qe})-\mathrm{tr}(M_1M_2)\mathrm{tr}(Q_{qe}P_{qe})+\mathrm{tr}(M_1M_2P_{qe}^*Q_{qe}^*)-\mathrm{tr}(M_1M_2)\mathrm{tr}(P_{qe}^*Q_{qe}^*))`$. The right side of (6.3) becomes the old one minus $`\frac1{2N^2}\mathrm{tr}(M)(\mathrm{tr}(Q_{qe}M_2M_1P_{qe})+\mathrm{tr}(P_{qe}^*M_2M_1Q_{qe}^*))`$ and minus $`\frac1{2N^2}\mathrm{tr}(M_1M_2)(\mathrm{tr}(MQ_{qe}P_{qe})-\mathrm{tr}(M)\mathrm{tr}(Q_{qe}P_{qe})+\mathrm{tr}(MP_{qe}^*Q_{qe}^*)-\mathrm{tr}(M)\mathrm{tr}(P_{qe}^*Q_{qe}^*))`$. With $`P_{qe}=Q_{qe}=1`$ the last group is 0 in both cases and the main part is $`\mathrm{tr}(M_1)\mathrm{tr}(M_2)-N^{-2}\mathrm{tr}(M_1M_2)`$, respectively $`N^{-2}(\mathrm{tr}(MM_2M_1)-\mathrm{tr}(M)\mathrm{tr}(M_2M_1))`$. This is also what the Gaussian field with traceless $`B`$ gives in (7.2). All expressions are multilinear in $`P,Q`$ or their adjoints, so the estimates of Lemma 8 stay the same, except for the terms with $`\tau`$ in (ii). These have weight at most $`Cr^{-3}(l+r)`$ and size at most $`C\|\tau\|_{L^2}\le C\varepsilon^{8/5}`$. For $`l=k_0`$ their sum over $`r`$ is at most $`C\varepsilon^{8/5}\le C\varepsilon^{6/5}`$.
* *Section 8.* $`\delta_1=0`$ since $`\mathrm{tr}\,\Phi_p=0`$. The rest is unchanged. This gives items 1 and 3.
* *Section 9.* Now $`\beta(1-\mathrm{Re\,tr}\,U_p)=\frac12\mathrm{tr}\,\Phi_p^2+\frac\beta2\tau_p^2+\frac\beta8\mathrm{tr}|1-U_p|^4`$, where $`\beta\mathbb E\tau_p^2\le C\varepsilon^{6/5}`$, and $`\mathbb E\,\mathrm{tr}(\Phi_p^G)^2=\frac12(1-N^{-2})`$. This proves the formula in item 6.
* *Section 10.* Commutators do not see the trace part, so the computation and $`c_0`$ are the same.

At $`N=3`$ and $`b=3\beta`$ the leading value is $`b(1-u)\to2/3`$, the value in #7938, with the error $`b^{-1/2}`$ there replaced by $`b^{-3/5}`$. ∎

## 13. What stays open

The block asks for one planar limit at $`\beta=10`$. Theorem 1 confines the accumulation values to an interval of length $`2C\beta^{-8/5}`$ that does not shrink as $`N\to\infty`$ at fixed $`\beta`$. The constant is not explicit. Already item 1 is empty for $`\beta\lt 32\log9/4=17.57\ldots`$, because $`\|1-U_p\|_{op}\le2`$. So uniqueness of the planar limit at $`\beta=10`$, or at any fixed coupling, is not proved here.
