# The localization length of the weakly disordered tube is beta N l with the Drude mean free path

## 0. Results

Notation is that of the question. $`\beta=1`$ means $`\gamma=0`$ and $`\beta=2`$ means $`\gamma=\pi/(2N)`$. Channels are $`n\in\mathbb Z_N`$, $`\theta_n=\gamma+2\pi n/N`$, $`v_n=v(\theta_n)`$, and

```math
x_n=\frac1{v_n},\quad \tau=\frac1N\sum_n x_n,\quad x_-=\min_n x_n,\quad x_+=\max_n x_n,\quad \Delta=x_+-x_-,\quad c=2\tau x_-,\quad \frac1{C_{D,N}}=\frac{\sum_n v_n^{-1}}{\sum_n v_n}.
```

Condition (ND) is read as in Lemma 7 of arXiv:1204.0823, that is, for the indices $`(n,\sigma)`$. We put $`\vartheta=2/\beta`$ and

```math
(a_M,a_p)=(6,10)\ \text{if}\ \beta=1,\qquad (a_M,a_p)=(0,4)\ \text{if}\ \beta=2,\qquad b_M=4\sqrt\vartheta,\qquad b_p=\sqrt{4+2\vartheta}.
```

**Theorem 1 (every width).** Let $`N\ge2`$, let $`\beta\in\{1,2\}`$, and let $`(E,h_1,h_2)`$ satisfy $`(\ast)`$ and (ND) for this $`N`$ and this flux. Then

```math
\tfrac12x_-^2\le c_-^{(\beta)}(N)\le c_+^{(\beta)}(N)\le \tfrac1\beta x_+^2,\qquad \Big|c_\pm^{(\beta)}(N)-\frac1{\beta C_{D,N}}\Big|\le\frac{K_\beta}{N},
```

where $`K_2=\frac12K`$, $`K_1=K+7x_+^3/\tau`$, and, with $`A=x_+\Delta\big(b_p+\frac{b_Mx_+\Delta}{4c}\big)`$,

```math
K=\frac{x_+^3\Delta}{c}\Big(a_p+\frac{a_Mx_+\Delta}{2c}\Big)+\frac{A^2}{2c}+\frac{A\,b_M\,x_+^2\Delta^2}{4c^2}+\frac{b_M^2x_+^4\Delta^4}{16c^3}.
```

**Theorem 2 (the question).** Let $`(E,h_1,h_2)`$ satisfy $`E\ne0`$, $`(\ast)`$ and (ND) for every $`N\ge2`$, with $`\gamma=0`$, respectively $`\gamma=\pi/(2N)`$. Then

```math
\lim_{N\to\infty}c_-^{(\beta)}(N)=\lim_{N\to\infty}c_+^{(\beta)}(N)=\frac1{\beta C_D(E,h_1,h_2)},
```

and the distance of $`c_\pm^{(\beta)}(N)`$ to the limit is $`O(1/N)`$, locally uniformly in the parameters.

**Theorem 3 (the parameter set).** Lebesgue almost every $`(E,h_1,h_2)`$ with $`h_1,h_2\gt 0`$ and $`(\ast)`$ satisfies (ND) for every $`N\ge2`$ and for both fluxes. So Theorem 2 holds for both classes at once on a set of full measure in the region $`(\ast)`$.

*Theorem 1 implies Theorem 2.* The function $`v`$ is smooth and bounded below by a positive constant. So $`x_\pm`$, $`\tau`$, $`c`$ stay in a compact subset of $`(0,\infty)`$ for all $`N`$, and $`K_\beta`$ is bounded in $`N`$. The sums $`\frac1N\sum v_n^{\pm1}`$ are Riemann sums of Lipschitz functions of $`\theta`$ with step $`2\pi/N`$, so $`1/C_{D,N}=1/C_D+O(1/N)`$. All constants are locally uniform. $`\square`$

*Consequences.* (a) $`\xi\asymp N/\lambda^2`$ with explicit constants for every $`N`$ (Thouless scaling). (b) $`c_\pm^{(1)}(N)/c_\pm^{(2)}(N)\to2`$ (doubling by a magnetic field). (c) The value $`\langle1/v\rangle^2/\beta`$, which an equidistant spectrum would give, is not the limit. Indeed $`v^2`$ is a quadratic polynomial in $`\cos\theta`$ with leading coefficient $`-4h_1^2\neq0`$, so $`v`$ is not constant, and $`\langle1/v\rangle/\langle v\rangle\lt \langle1/v\rangle^2`$ by the strict Cauchy-Schwarz inequality.

*Plan.* Section 1 writes the transfer matrix in the channel basis. Section 2 expresses $`\gamma_N`$ by a stationary measure on flags. Section 3 takes $`\lambda\to0`$ at fixed $`N`$. Section 4 computes the exponent on flags. Section 5 derives closed equations up to $`O(1/N)`$. Section 6 shows that the leading flow is a contraction and finds its fixed point. Section 7 combines these. Section 8 proves Theorem 3. Section 9 compares with earlier work.

## 1. The channel basis

Let $`\chi_n(z)=N^{-1/2}e^{2\pi inz/N}`$. Then $`A\chi_n=(1+h_2e^{-i\theta_n})\chi_n`$, $`A^*\chi_n=(1+h_2e^{i\theta_n})\chi_n`$ and $`H_\perp\chi_n=2h_1\cos\theta_n\,\chi_n`$. Write $`2+2h_2e^{i\theta_n}=\rho_ne^{i\delta_n}`$ and $`\kappa_n=\arccos\big((E-2h_1\cos\theta_n)/\rho_n\big)\in(0,\pi)`$. The wave numbers are $`k_n^\sigma=\delta_n+\sigma\kappa_n`$, $`\sigma=\pm1`$, and $`v_n=\rho_n\sin\kappa_n\gt 0`$. (Which root carries the label $`+`$ plays no role.)

Define coordinates $`a=(a_{n,\sigma})\in\mathbb C^{2N}`$ of a pair $`(\Psi_x,\Psi_{x-1})`$ by

```math
\Psi_x=\sum_{n,\sigma}a_{n,\sigma}v_n^{-1/2}\chi_n,\qquad \Psi_{x-1}=\sum_{n,\sigma}a_{n,\sigma}v_n^{-1/2}e^{-ik_n^\sigma}\chi_n .
```

This is a linear isomorphism $`\Phi`$, since $`e^{ik_n^+}\ne e^{ik_n^-}`$. Let $`U=\mathrm{diag}(e^{ik_n^\sigma})`$, $`S=\mathrm{diag}(\sigma)`$, and

```math
K_{(n,\sigma),(m,\sigma')}=\frac{\hat V_{nm}}{\sqrt{v_nv_m}},\qquad \hat V_{nm}=\langle\chi_n,V_x\chi_m\rangle=\frac1N\sum_zV(x,z)e^{2\pi i(m-n)z/N}.
```

**Lemma 1.** $`\Phi^{-1}T_x^\lambda\Phi=U(1+\lambda X)`$ with $`X=iSK`$. Moreover $`X^2=0`$, so $`1+\lambda X=e^{\lambda X}`$. The matrices $`U`$ and $`e^{\lambda X}`$ preserve the form $`\langle a,Sa\rangle`$.

*Proof.* For $`\lambda=0`$, $`T^0`$ maps the plane wave with coordinate $`a_{n,\sigma}`$ to itself times $`e^{ik_n^\sigma}`$. The potential adds $`-\lambda A^{-1}V_x\Psi_x`$ to $`\Psi_{x+1}`$ and nothing to $`\Psi_x`$. The added coordinates $`\epsilon_{n,\sigma}`$ of $`(\Psi_{x+1},\Psi_x)`$ therefore satisfy $`\sum_\sigma\epsilon_{n,\sigma}e^{-ik_n^\sigma}=0`$ and $`\sum_\sigma\epsilon_{n,\sigma}=-\lambda v_n^{1/2}(1+h_2e^{-i\theta_n})^{-1}\langle\chi_n,V_x\Psi_x\rangle`$. So $`\epsilon_{n,\sigma}=\sigma g_ne^{ik_n^\sigma}`$, and $`(e^{ik_n^+}-e^{ik_n^-})(1+h_2e^{-i\theta_n})=\frac{\rho_n}2(e^{i\kappa_n}-e^{-i\kappa_n})=iv_n`$ gives $`g_n=i\lambda v_n^{-1/2}\langle\chi_n,V_x\Psi_x\rangle`$. Since $`\langle\chi_n,V_x\Psi_x\rangle=\sum_{m,\sigma'}\hat V_{nm}v_m^{-1/2}a_{m,\sigma'}`$, this is $`\epsilon=\lambda U(iSK)a`$. The entries of $`K`$ do not depend on the signs, so $`KSK=0`$ and $`X^2=-SKSK=0`$. $`K`$ is Hermitian, hence $`X^*S+SX=-iK+iK=0`$, which gives the last statement. $`\square`$

*Order of the coordinates.* We write vectors of $`\mathbb C^{2N}`$ as $`(f,g)`$ with $`f`$ the $`+`$ block and $`g`$ the $`-`$ block. In the $`+`$ block the index $`n`$ stands for $`(n,+)`$. In the $`-`$ block it stands for $`(n,-)`$ if $`\beta=2`$ and for $`(-n,-)`$ if $`\beta=1`$. For $`\beta=1`$, $`v_{-n}=v_n`$. So in both classes index $`n`$ carries the weight $`x_n`$ in both blocks.

*Time reversal, $`\beta=1`$.* Then $`T_x^\lambda`$ is real. We have $`\bar\chi_n=\chi_{-n}`$ and $`k_{-n}^{-\sigma}=-k_n^\sigma`$, because $`\delta`$ is odd and $`\kappa`$ is even in $`\theta`$. So complex conjugation of $`\Psi`$ acts on coordinates as the antiunitary involution $`J(f,g)=(\bar g,\bar f)`$, and $`U`$ and $`e^{\lambda X}`$ commute with $`J`$.

Let $`G_\beta`$ be the group of matrices $`M`$ with $`M^*SM=S`$ and, if $`\beta=1`$, $`MJ=JM`$. Let $`\mathfrak g_\beta`$ be its Lie algebra. Then $`U,e^{\lambda X}\in G_\beta`$ and $`X\in\mathfrak g_\beta`$. Lyapunov exponents do not change under the fixed conjugation by $`\Phi`$. Write $`\mathbb T_x=Ue^{\lambda X_x}`$. We assume $`\mathbb EV=0`$, $`\mathbb EV^2=1`$ and compact support, as in the question.

## 2. Two exponents from one stationary measure

*Flags.* A subspace $`F`$ is isotropic if $`\langle a,Sb\rangle=0`$ on $`F`$. Let $`\mathbb F_\beta`$ be the set of pairs $`F_{N-1}\subset F_N`$ of isotropic subspaces of dimensions $`N-1`$ and $`N`$, with $`JF_N=F_N`$ and $`JF_{N-1}=F_{N-1}`$ if $`\beta=1`$. $`G_\beta`$ acts on $`\mathbb F_\beta`$.

An isotropic $`N`$-plane is $`F_N=\{(wg,g)\}`$ with a unitary $`w`$, since $`|f|=|g|`$ for $`(f,g)\in F_N`$. Take an orthonormal basis $`\psi_1,\dots,\psi_N`$ of $`F_N`$ whose first $`N-1`$ vectors span $`F_{N-1}`$. Isotropy and orthonormality give $`\psi_j=(g_1e_j,g_2e_j)/\sqrt2`$ with unitary $`g_1,g_2`$, and $`w=g_1g_2^*`$. If $`\beta=1`$, the inner product is real on vectors fixed by $`J`$, and $`J`$-invariant subspaces are spanned by fixed vectors. So the basis can be taken $`J`$-fixed, and $`g_2=\bar g_1`$. Hence $`\mathbb F_\beta`$ is one orbit of the compact group of matrices $`\mathrm{diag}(g_1,g_2)\in G_\beta`$, and it is a compact smooth manifold. We use

```math
u=g_1e_N,\quad u'=g_2e_N,\quad |u|=|u'|=1,\quad u=wu',\quad w=w^t\ \text{and}\ u'=\bar u\ \text{if}\ \beta=1 .\tag{2.1}
```

The vector $`\psi=(u,u')/\sqrt2`$ is orthogonal to $`F_{N-1}`$ in $`F_N`$ and is unique up to a phase.

*Growth.* For a $`k`$-plane $`F`$ and an invertible $`M`$ let $`\|\Lambda^kM|_F\|`$ be the factor by which $`M`$ changes $`k`$-dimensional volume on $`F`$. It is multiplicative along products and at most $`\|\Lambda^kM\|`$.

**Lemma 2.** Let $`F^0`$ have the invariant (Haar) law on $`\mathbb F_\beta`$. There is $`C_N\lt \infty`$ with $`\log\|\Lambda^kM\|-C_N\le\mathbb E\log\|\Lambda^kM|_{F^0_k}\|\le\log\|\Lambda^kM\|`$ for all $`M\in G_\beta`$ and $`k\in\{N-1,N\}`$.

*Proof.* Only the lower bound needs proof. Let $`P=M^*M`$. From $`M^*SM=S`$ we get $`MSM^*=S`$ and $`PSP=S`$. So $`S`$ maps the eigenspace of $`P`$ for $`\mu`$ onto the one for $`1/\mu`$. If $`Pq=\mu q`$ and $`Pq'=\mu'q'`$, then $`\langle q,Sq'\rangle=\langle Pq,SPq'\rangle=\mu\mu'\langle q,Sq'\rangle`$, which vanishes unless $`\mu\mu'=1`$. The sum of eigenspaces with $`\mu\gt 1`$ is isotropic. The spaces for $`\mu`$ and $`1/\mu`$ with $`\mu\gt 1`$ together have $`S`$-signature zero, and so has $`\mathbb C^{2N}`$. So the eigenspace of $`\mu=1`$ is $`S`$-invariant with signature zero, and it contains an isotropic subspace of half its dimension. Therefore there are orthonormal eigenvectors $`q_1,\dots,q_N`$ for the $`N`$ largest eigenvalues, in decreasing order, with isotropic span.

Write $`q_j=(\mathsf a e_j,\mathsf be_j)`$, $`j\le k`$, with $`N\times k`$ matrices $`\mathsf a,\mathsf b`$. Then $`\mathsf a^*\mathsf a=\mathsf b^*\mathsf b=\frac12`$. Since $`q_1\wedge\dots\wedge q_k`$ is an eigenvector of $`\Lambda^kP`$ for its top eigenvalue $`\|\Lambda^kM\|^2`$, we have $`\|\Lambda^kM|_{F_k}\|\ge\|\Lambda^kM\|\,|\det(\langle q_i,\psi_j\rangle)_{i,j\le k}|`$. With $`\iota=(g_1e_1,\dots,g_1e_k)`$ we have $`\psi_j=(\iota e_j,w^*\iota e_j)/\sqrt2`$, and the determinant is $`2^{-k/2}\mathsf p(1)`$ for the polynomial $`\mathsf p(z)=\det(\mathsf a^*\iota+z\,\mathsf b^*w^*\iota)`$. The law of $`F^0`$ is invariant under $`\mathrm{diag}(e^{i\phi/2},e^{-i\phi/2})\in G_\beta`$, which maps $`w^*`$ to $`e^{-i\phi}w^*`$ and changes $`\iota`$ only by a phase. By Jensen's formula, averaging over $`\phi`$ gives $`\mathbb E\log|\mathsf p(1)|\ge\mathbb E\log|\mathsf p(0)|`$. (If $`\mathsf p(0)=0`$ the inequality is trivial for that flag.) For $`k=N`$, $`|\mathsf p(0)|=|\det(\mathsf a^*g_1)|=2^{-N/2}`$. For $`k=N-1`$, $`\sqrt2\mathsf a`$ is an isometry. Let $`e`$ be a unit vector orthogonal to its range. Complementary minors of the unitary matrix $`(\sqrt2\mathsf a,e)^*(\iota,u)`$ have equal modulus, so $`|\mathsf p(0)|=2^{-(N-1)/2}|\langle e,u\rangle|`$. Here $`u`$ is uniform on the unit sphere of $`\mathbb C^N`$, and $`\mathbb E\log|\langle e,u\rangle|`$ is a finite constant that does not depend on $`e`$. $`\square`$

**Lemma 3.** For every $`\lambda\gt 0`$ there is a probability measure $`\mu_\lambda`$ on $`\mathbb F_\beta`$, stationary for the Markov chain $`F\mapsto\mathbb T_xF`$, with

```math
\gamma_1+\dots+\gamma_k=\int\mathbb E\log\|\Lambda^ke^{\lambda X}|_{F_k}\|\,d\mu_\lambda(F)\qquad\text{for both }k=N-1\text{ and }k=N.
```

*Proof.* Start the chain from $`F^0`$, independent of the matrices, and let $`\mu^{(L)}`$ be the average of the laws of $`F^0,\dots,F^{L-1}`$. By multiplicativity, $`\frac1L\mathbb E\log\|\Lambda^k(\mathbb T_L\cdots\mathbb T_1)|_{F_k^0}\|=\int\mathbb E\log\|\Lambda^k\mathbb T|_{F_k}\|d\mu^{(L)}`$. By Lemma 2, applied for fixed matrices and then averaged, the left side tends to $`\gamma_1+\dots+\gamma_k`$. The integrand is a continuous function on a compact space. A weak limit point $`\mu_\lambda`$ of $`\mu^{(L)}`$ is stationary and gives the formula for both $`k`$. The unitary $`U`$ does not change volumes. $`\square`$

## 3. The limit of weak disorder at fixed N

The entries of $`U^nXU^{-n}`$ are $`e^{in(k_a-k_b)}X_{ab}`$, $`a,b\in\mathbb Z_N\times\{\pm\}`$. By (ND) and Lemma 1 the limits

```math
\mathcal C_{ab,cd}=\lim_{n_0\to\infty}\frac1{n_0}\sum_{n=1}^{n_0}e^{in(k_a-k_b+k_c-k_d)}\,\mathbb E[X_{ab}X_{cd}]
```

keep exactly the terms with $`k_a-k_b+k_c-k_d\in2\pi\mathbb Z`$. An average of covariances on the real vector space $`\mathfrak g_\beta`$ is a covariance. (The bilinear moments determine the real covariance, because $`\overline{Y_{ab}}=-S_{aa}S_{bb}Y_{ba}`$ on $`\mathfrak g_\beta`$.) So there is a centred Gaussian $`Y\in\mathfrak g_\beta`$ with $`\mathbb E[Y_{ab}Y_{cd}]=\mathcal C_{ab,cd}`$. Since $`(U^nXU^{-n})^2=0`$,

```math
\mathbb E\,Y^2=0 .\tag{3.1}
```

**Lemma 4 (covariance).** Write 
```math
Y=\begin{pmatrix}a&b\\b^*&a'\end{pmatrix}
```
 in the block order of Section 1. Then $`a,a'`$ are anti-Hermitian, the pair $`(a,a')`$ is independent of $`b`$, and
1. $`a_{mm}=ix_mW/\sqrt N`$ and $`a'_{mm}=-ix_mW/\sqrt N`$ with one real standard Gaussian $`W`$, independent of all off-diagonal entries,
2. off-diagonal entries of $`a`$ and all entries of $`b`$ are circular complex Gaussian with $`\mathbb E|a_{mn}|^2=\mathbb E|b_{mn}|^2=x_mx_n/N`$, and $`a'`$ has the same variances,
3. for $`\beta=2`$ the entries of $`a`$ above the diagonal, those of $`a'`$, and all entries of $`b`$ are independent,
4. for $`\beta=1`$, $`a'=\bar a`$ and $`b=b^t`$, and there are no other correlations.

*Proof.* From $`\mathbb E[\hat V_{nm}\hat V_{n'm'}]=\frac1N\mathbf 1[n-m+n'-m'\equiv0]`$ we get, for $`a=(n_a,\sigma_a)`$ and so on,

```math
\mathbb E[X_{ab}X_{cd}]=-\sigma_a\sigma_c\frac{\sqrt{x_{n_a}x_{n_b}x_{n_c}x_{n_d}}}N\mathbf1[n_a-n_b+n_c-n_d\equiv0].
```

The relation $`k_a-k_b+k_c-k_d\in2\pi\mathbb Z`$ is of the form in (ND) with signs $`+,-,+,-`$. It holds only if (i) $`a=d`$, $`b=c`$, or (ii) $`a=b`$, $`c=d`$, or, for $`\beta=1`$, (iii) $`c=\bar a`$, $`d=\bar b`$, where $`\overline{(n,\sigma)}=(-n,-\sigma)`$. Conversely it does hold in these cases, and then also $`n_a-n_b+n_c-n_d\equiv0`$. So the surviving moments are $`\mathbb E[Y_{ab}Y_{ba}]=-\sigma_a\sigma_bx_{n_a}x_{n_b}/N`$, $`\mathbb E[Y_{aa}Y_{cc}]=-\sigma_a\sigma_cx_{n_a}x_{n_c}/N`$, and for $`\beta=1`$ also $`\mathbb E[Y_{ab}Y_{\bar a\bar b}]=x_{n_a}x_{n_b}/N`$. If a quadruple belongs to several cases, the values agree, and it is counted once. With $`\overline{Y_{ab}}=-\sigma_a\sigma_bY_{ba}`$ the first formula gives $`\mathbb E|Y_{ab}|^2=x_{n_a}x_{n_b}/N`$. The second gives item 1. All other second moments vanish, which gives circularity and independence. For $`\beta=1`$, $`Y`$ commutes with $`J`$ because $`Y\in\mathfrak g_1`$. This says $`a'=\bar a`$ and $`b^*=\bar b`$, that is, $`b=b^t`$. The third formula expresses the same fact, since $`\overline{(n,\sigma)}`$ has the same index as $`(n,\sigma)`$ in the block order. All moments not listed vanish, so there are no other correlations. $`\square`$

For a smooth function $`f`$ on $`\mathbb F_\beta`$ and for $`k\in\{N-1,N\}`$ put

```math
\mathcal Lf(F)=\tfrac12\,\mathbb E\,\frac{d^2}{dt^2}\Big|_{0}f(e^{tY}F),\qquad \ell_k(F)=\tfrac12\,\mathbb E\,\frac{d^2}{dt^2}\Big|_0\log\|\Lambda^ke^{tY}|_{F_k}\| .
```

**Lemma 5.** Let $`\lambda_j\to0^+`$ be such that $`N\gamma_N(\lambda_j)/\lambda_j^2\to\mathsf c`$ for some $`\mathsf c\in[-\infty,\infty]`$. Then there is a probability measure $`\mu`$ on $`\mathbb F_\beta`$ with $`\int\mathcal Lf\,d\mu=0`$ for every smooth $`f`$ with $`f(UF)=f(F)`$, and

```math
\mathsf c=N\int(\ell_N-\ell_{N-1})\,d\mu .
```

*Proof.* Pass to a subsequence with $`\mu_{\lambda_j}\to\mu`$ weakly. For continuous $`f`$, stationarity and $`\mathbb T\to U`$ uniformly give $`\int f(UF)d\mu=\int fd\mu`$, so $`\mu`$ is $`U`$-invariant. Let $`f`$ be smooth with $`f\circ U=f`$. For $`X\in\mathfrak g_\beta`$ let $`Q_F(X)=\frac{d^2}{dt^2}|_0f(e^{tX}F)`$. It is a quadratic form in $`X`$ with coefficients continuous in $`F`$. Since $`f(\mathbb TF)=f(e^{\lambda X}F)`$, $`X`$ is bounded and $`\mathbb EX=0`$, Taylor's formula gives $`\mathbb Ef(\mathbb TF)-f(F)=\frac{\lambda^2}2\mathbb EQ_F(X)+O(\lambda^3)`$ uniformly in $`F`$. Integrate over $`\mu_\lambda`$, divide by $`\lambda^2`$ and let $`\lambda=\lambda_j\to0`$. This gives $`\int\mathbb EQ_F(X)d\mu=0`$. Now $`f(e^{tX}U^{-n}F)=f(U^ne^{tX}U^{-n}F)`$, so $`Q_{U^{-n}F}(X)=Q_F(U^nXU^{-n})`$. By the invariance of $`\mu`$, $`\int\mathbb EQ_F(X)d\mu=\int\mathbb EQ_F(U^nXU^{-n})d\mu`$ for every $`n`$. Average over $`n\le n_0`$ and let $`n_0\to\infty`$. The result is $`\int\mathbb EQ_F(Y)d\mu=2\int\mathcal Lfd\mu`$.

The function $`F\mapsto\log\|\Lambda^ke^{tX}|_{F_k}\|`$ is smooth, vanishes at $`t=0`$, and is unchanged under $`(X,F)\mapsto(UXU^{-1},UF)`$, because $`U`$ is unitary. The same argument with Lemma 3 gives $`(\gamma_1+\dots+\gamma_k)/\lambda_j^2\to\int\ell_kd\mu`$. Subtract the formulas for $`k=N`$ and $`k=N-1`$. $`\square`$

In particular $`\mathsf c`$ is finite. $`c_-(N)`$ and $`c_+(N)`$ are limits along such sequences. From now on $`\mu`$ is a measure as in Lemma 5, and **no uniqueness of $`\mu`$ is used**.

*Method precedent.* This kind of argument is known in the perturbation theory of Lyapunov exponents. Sadel and Schulz-Baldes, arXiv:0802.2909, study random actions $`\mathcal R\exp(\lambda\mathcal P)`$ on compact homogeneous spaces. Their second order operator uses the law of $`\mathcal P`$ averaged over the closed group generated by $`\mathcal R`$. Their Theorem 2 and Corollary 1 give a unique smooth limit of the invariant measures under a transitivity condition and a Diophantine or low-frequency condition. We need less, namely only that every limit point is annihilated by the averaged operator, and we proved this directly without their hypotheses. In their wire model (Section 5) all channels are equal and the limit measure is the Haar measure.

## 4. The exponent on flags

Put $`p_m=|u_m|^2`$, $`p'_m=|u'_m|^2`$, $`q=\sum_mx_mp_m`$, $`q'=\sum_mx_mp'_m`$. These do not depend on the phase of $`\psi`$. For $`\beta=1`$, $`p=p'`$ and $`q=q'`$. All of $`q,q'`$ lie in $`[x_-,x_+]`$.

**Lemma 6.** $`N(\ell_N-\ell_{N-1})=\frac12qq'`$ if $`\beta=2`$, and $`=q^2-\frac12\sum_mx_m^2p_m^2`$ if $`\beta=1`$.

*Proof.* Let $`B`$ be a $`2N\times k`$ matrix whose columns are an orthonormal basis of $`F_k`$, and $`P=BB^*`$. Then $`\log\|\Lambda^ke^{tY}|_{F_k}\|=\frac12\log\det(B^*e^{tY^*}e^{tY}B)`$ and $`e^{tY^*}e^{tY}=1+t(Y+Y^*)+t^2(\frac12Y^2+\frac12Y^{*2}+Y^*Y)+O(t^3)`$. Write $`Y=\mathcal A+\mathcal B`$ with $`\mathcal A=\mathrm{diag}(a,a')`$ anti-Hermitian and $`\mathcal B`$ Hermitian. Then $`Y+Y^*=2\mathcal B`$. By (3.1) and the independence of $`\mathcal A`$ and $`\mathcal B`$, $`\mathbb E\mathcal A^2=-\mathbb E\mathcal B^2`$, so $`\mathbb EY^*Y=\mathbb E(\mathcal B^2-\mathcal A^2)=2\mathbb E\mathcal B^2`$. With $`\log\det(1+tG_1+t^2G_2)=t\,\mathrm{tr}\,G_1+t^2(\mathrm{tr}\,G_2-\frac12\mathrm{tr}\,G_1^2)+O(t^3)`$ we get

```math
\ell_k=\mathbb E\,\mathrm{tr}P\mathcal B^2-\mathbb E\,\mathrm{tr}P\mathcal BP\mathcal B .
```

Let $`P_N,P_{N-1}`$ be the two projections and $`\mathsf q=P_N-P_{N-1}`$ the projection on $`\psi`$. Then

```math
\ell_N-\ell_{N-1}=\mathbb E\,\mathrm{tr}\,\mathsf q\mathcal B(1-2P_N)\mathcal B+\mathbb E\,\mathrm{tr}\,\mathsf q\mathcal B\mathsf q\mathcal B .
```

Here 
```math
1-2P_N=-\begin{pmatrix}0&w\\w^*&0\end{pmatrix},
```
and $`\mathcal B(1-2P_N)\mathcal B`$ has the blocks $`-bw^*b`$ and $`-b^*wb^*`$ and zeros on the diagonal. Their expectations contain only $`\mathbb E[b_{ij}b_{kl}]=0`$. So the first term vanishes. The second is $`\mathbb E\langle\psi,\mathcal B\psi\rangle^2=\mathbb E(\mathrm{Re}\,u^*bu')^2=\frac12\mathbb E|u^*bu'|^2`$ by circularity. For $`\beta=2`$ this is $`\frac1{2N}\sum_{m,n}x_mx_np_mp'_n=\frac{qq'}{2N}`$. For $`\beta=1`$ the symmetric $`b`$ adds, for $`m\ne n`$, the pairing of $`b_{mn}`$ with $`\overline{b_{nm}}`$. Since $`u'=\bar u`$ we get

```math
\mathbb E|u^*bu'|^2=\frac1N\Big(q^2+\Big|\sum_mx_m\bar u_m\bar u'_m\Big|^2-\sum_mx_m^2p_m^2\Big),
```

and $`\bar u_m\bar u'_m=\bar u_mu_m=p_m`$, up to the common phase. So the middle term is $`q^2`$. $`\square`$

**Corollary 7.** The first chain of inequalities in Theorem 1 holds.

*Proof.* For $`\beta=2`$, $`\frac12x_-^2\le\frac12qq'\le\frac12x_+^2`$. For $`\beta=1`$, $`0\le\sum(x_mp_m)^2\le q^2`$, so the integrand is between $`\frac12q^2`$ and $`q^2`$. Use Lemma 5. $`\square`$

## 5. Closed equations with errors of order 1/N

Let $`R_{mn}=|w_{mn}|^2`$ and $`M_{mn}=R_{mn}/N`$. All row sums and column sums of $`R`$ are 1. Put

```math
X_m=\frac{x_m}N+\sum_nM_{mn}x_n,\qquad X'_n=\frac{x_n}N+\sum_mM_{mn}x_m,\qquad \sum_mX_m=\sum_nX'_n=2\tau .
```

(The $`X_m`$ are numbers and have nothing to do with the matrix $`X`$ of Section 1, which is not used any more.) The functions $`M_{mn},p_m,p'_m`$ are smooth on $`\mathbb F_\beta`$. They are $`U`$-invariant, since $`U`$ is diagonal and acts by $`w\mapsto U_+wU_-^*`$, $`u\mapsto U_+u`$, $`u'\mapsto U_-u'`$. Collect them as $`z=(M,p,p')`$. Let

```math
\mathcal A(M)_{mn}=-2\tau(x_m+x_n)M_{mn}+X_mX'_n,\quad \mathcal A(p)_m=-2\tau x_mp_m+qX_m,\quad \mathcal A(p')_n=-2\tau x_np'_n+q'X'_n .\tag{5.1}
```

For a function $`f(F)`$ write $`\partial f=\frac d{dt}|_0f(e^{tY}F)`$. This is a centred Gaussian, linear in $`Y`$. For a matrix $`T`$ let $`M(T)=\sum T_{mn}M_{mn}`$ and $`|T|_\infty=\max|T_{mn}|`$. For a vector $`f`$ let $`p(f)=\sum f_mp_m`$ and $`\mathrm{osc}f=\max f-\min f`$. $`\|\cdot\|_1`$ is the sum of moduli.

**Lemma 8.** $`\mathcal Lz=\mathcal A(z)+e`$ with $`e=(e^M,e^p,e^{p'})`$, and
1. $`\|e^M\|_1\le a_Mx_+^2/N`$, $`\|e^p\|_1\le a_px_+^2/N`$, $`\|e^{p'}\|_1\le a_px_+^2/N`$,
2. $`\mathbb E(\partial M(T))^2\le b_M^2x_+^2|T|_\infty^2/N^2`$ for every fixed real $`T`$,
3. $`\mathbb E(\partial p(f))^2\le b_p^2x_+^2(\mathrm{osc}f)^2/N`$ for every fixed real $`f`$, and the same for $`p'`$,
4. for $`\beta=1`$: $`\mathcal L\sum_mp_m^2\le-4\tau\sum_mx_mp_m^2+56x_+^2/N`$.

*Two bounds used below.* Let $`\mathsf J`$ be a fixed matrix with Hilbert-Schmidt norm $`\|\mathsf J\|`$, and let $`a^\circ`$ be the off-diagonal part of $`a`$. Then

```math
\mathbb E(\mathrm{Re}\,\mathrm{tr}\,\mathsf Jb)^2\le\frac{\vartheta x_+^2}{2N}\|\mathsf J\|^2,\qquad \mathbb E(\mathrm{Re}\,\mathrm{tr}\,\mathsf Ja^\circ)^2\le\frac{x_+^2}N\|\mathsf J\|^2 .\tag{5.2}
```

For the first, circularity gives $`\frac12\mathbb E|\mathrm{tr}\mathsf Jb|^2`$. For $`\beta=2`$ the entries are independent. For $`\beta=1`$ the coefficient of $`b_{mn}`$, $`m\lt n`$, is $`\mathsf J_{nm}+\mathsf J_{mn}`$, and $`|\mathsf J_{nm}+\mathsf J_{mn}|^2\le2|\mathsf J_{nm}|^2+2|\mathsf J_{mn}|^2`$. For the second, $`a_{nm}=-\bar a_{mn}`$, so $`\mathrm{Re}\,\mathrm{tr}\mathsf Ja^\circ=\sum_{m\lt n}\mathrm{Re}(\mathsf J_{nm}-\overline{\mathsf J_{mn}})a_{mn}`$, with variance at most $`\sum_{m\lt n}\frac{x_+^2}{2N}\,2(|\mathsf J_{nm}|^2+|\mathsf J_{mn}|^2)`$.

*Proof of Lemma 8, the matrix $`w`$.* Let $`w_t`$ belong to $`e^{tY}F_N`$. From $`e^{tY}\binom w1=\binom{w+t(aw+b)}{1+t(b^*w+a')}+\frac{t^2}2Y^2\binom w1+O(t^3)`$ we get $`w_t=w+t\omega+t^2\omega_2+O(t^3)`$ with

```math
\omega=b+aw-wa'-wb^*w,\qquad \mathbb E\omega_2=-\mathbb E[\omega(b^*w+a')] .
```

Terms from $`Y^2`$ enter $`\omega_2`$ linearly and have mean zero by (3.1). Now $`\mathbb Ebb^*=\tau x`$, with $`x`$ also denoting the diagonal matrix $`\mathrm{diag}(x_m)`$, and $`\mathbb Ea'a'=-\tau x`$ by the variances of Lemma 4. Products of $`b^*`$ with $`b^*`$ and of $`a,a'`$ with $`b`$ have mean zero. So

```math
\mathbb E\omega_2=-\tau(xw+wx)-\mathbb E[awa'] .\tag{5.3}
```

By Lemma 4, $`\mathbb E[awa']_{mn}=\frac{x_mx_n}Nw_{mn}`$ for $`\beta=2`$, where only the common $`W`$ contributes. For $`\beta=1`$ there is the additional pairing of $`a_{mn}`$ with $`a'_{mn}=\bar a_{mn}`$, $`m\neq n`$, and with $`w=w^t`$ we get $`\mathbb E[awa']_{mn}=\frac{x_mx_n}N(2-\delta_{mn})w_{mn}`$.

We have $`\mathcal LR_{mn}=\mathbb E|\omega_{mn}|^2+2\mathrm{Re}\,\bar w_{mn}\mathbb E(\omega_2)_{mn}`$. Let $`r_m=\sum_nR_{mn}x_n`$ and $`r'_n=\sum_mR_{mn}x_m`$. The parts $`b`$, $`aw-wa'`$ and $`wb^*w`$ of $`\omega`$ are uncorrelated in the sense that the mixed terms in $`\mathbb E|\omega_{mn}|^2`$ vanish, because $`\mathbb E[\bar b\,\bar b]=0`$. Their contributions are as follows.
- $`\mathbb E|b_{mn}|^2=x_mx_n/N`$.
- $`\mathbb E|(wb^*w)_{mn}|^2=\frac1Nr_mr'_n`$ for $`\beta=2`$. For $`\beta=1`$ the exchange pairing adds $`\frac1N\big(|(wxw^*)_{mn}|^2-\sum_kx_k^2R_{mk}R_{kn}\big)`$, where $`w=w^t`$ was used.
- $`\mathbb E|(aw)_{mn}|^2=x_mr'_n/N`$ and $`\mathbb E|(wa')_{mn}|^2=x_nr_m/N`$.
- $`-2\mathrm{Re}\,\mathbb E(aw)_{mn}\overline{(wa')_{mn}}`$ equals $`+\frac2Nx_mx_nR_{mn}`$ from the common $`W`$. For $`\beta=1`$ the off-diagonal entries add a term only for $`m=n`$, from $`\mathbb E[a_{mk}a_{km}]=-x_mx_k/N`$. It is $`\frac{2}{N}\delta_{mn}x_m(r_m-x_mR_{mm})`$.

The contribution of $`W`$ cancels against the term $`-\frac2Nx_mx_nR_{mn}`$ from (5.3). Altogether

```math
\mathcal LR_{mn}=-2\tau(x_m+x_n)R_{mn}+\frac1N(x_m+r_m)(x_n+r'_n)+\eta_\beta,
```

with $`\eta_2=0`$ and

```math
\eta_1=\frac1N\Big(|(wxw^*)_{mn}|^2-\sum_kx_k^2R_{mk}R_{kn}+2\delta_{mn}x_m(r_m-x_mR_{mm})-2(1-\delta_{mn})x_mx_nR_{mn}\Big).
```

Division by $`N`$ gives the first equation of (5.1), since $`(x_m+r_m)/N=X_m`$. Sum $`|\eta_1|/N`$ over $`m,n`$. We have $`\sum_{mn}|(wxw^*)_{mn}|^2=\sum x_k^2`$, $`\sum_{mn}\sum_kx_k^2R_{mk}R_{kn}=\sum x_k^2`$, and $`\sum_{m\neq n}x_mx_nR_{mn}\le\sum x_m^2`$. So $`\|e^M\|_1\le6x_+^2/N`$.

*Bound 2.* $`\partial M(T)=\frac2N\mathrm{Re}\,\mathrm{tr}(\mathsf Q\omega)`$ with $`\mathsf Q_{nm}=T_{mn}\bar w_{mn}`$, and $`\|\mathsf Q\|^2=\sum T_{mn}^2R_{mn}\le N|T|_\infty^2`$. Also $`\mathrm{tr}\mathsf Q\omega=\mathrm{tr}\mathsf Qb-\mathrm{tr}(w\mathsf Qw\,b^*)+\mathrm{tr}(w\mathsf Qa)-\mathrm{tr}(\mathsf Qwa')`$. The numbers $`(w\mathsf Q)_{mm}=\sum_nT_{mn}R_{mn}`$ and $`(\mathsf Qw)_{nn}=\sum_mT_{mn}R_{mn}`$ are real and the diagonals of $`a,a'`$ are imaginary, so the diagonals drop out of the real part. The $`b`$ part is $`\mathrm{Re}\,\mathrm{tr}(\mathsf Jb)`$ with $`\mathsf J=\mathsf Q-(w\mathsf Qw)^*`$ and $`\|\mathsf J\|^2\le4N|T|_\infty^2`$. By (5.2) its variance is at most $`2\vartheta x_+^2|T|_\infty^2`$. For $`\beta=2`$ the two compact parts are independent, with total variance at most $`2x_+^2|T|_\infty^2`$. For $`\beta=1`$, $`a'=\bar a`$, they combine to $`\mathrm{Re}\,\mathrm{tr}(\mathsf J'a^\circ)`$ with $`\mathsf J'=w\mathsf Q-\overline{\mathsf Qw}`$, with variance at most $`4x_+^2|T|_\infty^2`$. The sum is at most $`4\vartheta x_+^2|T|_\infty^2`$ in both classes. Multiply by $`4/N^2`$.

*The vector $`u`$.* The vector $`\phi(t)=e^{-tY^*}\psi`$ is orthogonal to $`e^{tY}F_{N-1}`$, since $`\langle e^{-tY^*}\psi,e^{tY}f\rangle=\langle\psi,f\rangle`$. So the new vector $`\psi_t`$ is the normalized projection of $`\phi(t)`$ on $`e^{tY}F_N`$. That projection is 
```math
\frac12\begin{pmatrix}1&w_t\\w_t^*&1\end{pmatrix},
```
so $`u_t`$ is proportional to $`\mathsf u(t)=\frac1{\sqrt2}(\phi_1+w_t\phi_2)`$. With $`-Y^*=\mathcal A-\mathcal B`$,

```math
\sqrt2\phi_1=u+t(au-bu')+\dots,\qquad \sqrt2\phi_2=u'+t(a'u'-b^*u)+\dots,
```

where the omitted terms of order $`t^2`$ have mean zero, because $`\mathbb E(\mathcal A-\mathcal B)^2=\mathbb E(\mathcal A^2+\mathcal B^2)=0`$. Use $`wu'=u`$ and $`\omega u'=bu'+au-wa'u'-wb^*u`$. The first order term of $`2\mathsf u`$ is $`2\eta`$ with

```math
\eta=au-wb^*u .
```

The mean of the second order term of $`2\mathsf u`$ is $`\mathbb E[\omega(a'u'-b^*u)]+\mathbb E\omega_2u'`$. The first part is $`-\tau xu+\mathbb E[awa']u'+\tau wxu'`$ and the second is $`-\tau xu-\tau wxu'-\mathbb E[awa']u'`$. The sum is $`-2\tau xu`$. Hence $`\mathsf u(t)=u+t\eta+t^2\eta_2+O(t^3)`$ with $`\mathbb E\eta_2=-\tau xu`$.

Let $`\zeta=\mathrm{Re}\,u^*bu'`$. Since $`u^*au`$ is imaginary and $`u^*wb^*u=u'^*b^*u`$, we have $`\mathrm{Re}\langle u,\eta\rangle=-\zeta`$. Expanding $`p_m(t)=|\mathsf u_m|^2/|\mathsf u|^2`$ to second order gives

```math
\partial p_m=2\mathrm{Re}(\bar u_m\eta_m)+2p_m\zeta,\tag{5.4}
```

```math
\mathcal Lp_m=\mathbb E|\eta_m|^2-2\tau x_mp_m-p_m\big(\mathbb E|\eta|^2-2\tau q\big)+4\mathbb E[\mathrm{Re}(\bar u_m\eta_m)\zeta]+4p_m\mathbb E\zeta^2 .
```

By Lemma 4, $`\mathbb E|\eta_m|^2=\frac qN(x_m+r_m)+\frac1N\varepsilon_m=qX_m+\frac1N\varepsilon_m`$, with $`\varepsilon=0`$ for $`\beta=2`$ and, from the exchange pairing for $`\beta=1`$, $`\varepsilon_m=\big|\sum_kx_kw_{mk}\bar u_k\big|^2-\sum_kx_k^2R_{mk}p_k`$. As $`w`$ is unitary and $`\sum_mR_{mk}=1`$, $`\sum_m\varepsilon_m=0`$. So $`\mathbb E|\eta|^2=2\tau q`$ and the bracket vanishes in both classes. This is (5.1) for $`p`$ with

```math
e^p_m=\tfrac1N\varepsilon_m+4\mathbb E[\mathrm{Re}(\bar u_m\eta_m)\zeta]+4p_m\mathbb E\zeta^2 .
```

*Bound 1 for $`p`$.* $`\sum_m|\varepsilon_m|\le2\sum_kx_k^2p_k\le2x_+^2`$ for $`\beta=1`$. By (5.2) with a matrix of rank one, $`\mathbb E\zeta^2\le\vartheta x_+^2/(2N)`$. For $`|f_m|\le1`$, $`\sum_mf_m\mathrm{Re}(\bar u_m\eta_m)=\mathrm{Re}(u^*fau)-\mathrm{Re}(u^*fwb^*u)`$. Only the second term is correlated with $`\zeta`$, and its variance is at most $`\vartheta x_+^2/(2N)`$ by (5.2). By Cauchy-Schwarz the last two terms of $`e^p`$ have $`\|\cdot\|_1`$-norm at most $`2\vartheta x_+^2/N`$ each. The total is at most $`(2+8)x_+^2/N`$ for $`\beta=1`$ and $`4x_+^2/N`$ for $`\beta=2`$.

*Bound 3.* By (5.4), $`\partial p(f)=2\mathrm{Re}\,u^*\tilde f\eta`$ with $`\tilde f=f-p(f)`$ and $`|\tilde f|_\infty\le\mathrm{osc}f`$. The diagonal of $`a`$ drops out, since $`u^*\tilde fa_{\rm diag}u`$ is imaginary. By (5.2) the variance is at most $`4(1+\frac\vartheta2)\frac{x_+^2}N(\mathrm{osc}f)^2`$.

*The vector $`u'`$.* The exchange $`(f,g)\mapsto(g,f)`$ of the two blocks maps $`Y`$ to a matrix with the same law ($`W`$ becomes $`-W`$) and $`(w,u,u')`$ to $`(w^*,u',u)`$. So all statements for $`p'`$ follow from those for $`p`$ with $`R`$ replaced by its transpose.

*Bound 4.* Let $`\beta=1`$. $`\mathcal L\sum p_m^2=\sum_m2p_m\mathcal Lp_m+\sum_m\mathbb E(\partial p_m)^2`$. The first sum is at most $`-4\tau\sum x_mp_m^2+2q\sum p_mX_m+2\|e^p\|_1`$. Here $`X_m\le2x_+/N`$, so these terms are at most $`-4\tau\sum x_mp_m^2+24x_+^2/N`$. By (5.4), $`\mathbb E(\partial p_m)^2\le8p_m\mathbb E|\eta_m|^2+8p_m^2\mathbb E\zeta^2`$. By Cauchy-Schwarz $`|\sum_kx_kw_{mk}\bar u_k|^2\le r_mq`$, so $`\mathbb E|\eta_m|^2\le3x_+^2/N`$. With $`\mathbb E\zeta^2\le x_+^2/N`$ the second sum is at most $`32x_+^2/N`$. $`\square`$

## 6. The leading flow contracts

Let $`\mathcal Z`$ be the set of $`z=(M,p,p')`$ with $`M`$ a nonnegative $`N\times N`$ matrix with all row and column sums $`1/N`$, and $`p,p'`$ probability vectors. It is compact and convex. Let $`\hat{\mathcal Z}`$ be its affine hull and $`\mathcal T`$ the space of $`(\delta M,\delta p,\delta p')`$ with zero row and column sums and zero sums. Consider $`\dot z=\mathcal A(z)`$ on $`\hat{\mathcal Z}`$.

**Lemma 9.** The flow $`\varphi_s`$ of $`\dot z=\mathcal A(z)`$ maps $`\mathcal Z`$ into $`\mathcal Z`$ and exists for all $`s\ge0`$ there. For each $`s`$ it is smooth on a neighbourhood of $`\mathcal Z`$ in $`\hat{\mathcal Z}`$.

*Proof.* On $`\hat{\mathcal Z}`$, $`\sum X_m=\sum X'_n=2\tau`$. So $`\sum_n\mathcal A(M)_{mn}=-2\tau\frac{x_m}N-2\tau\sum_nM_{mn}x_n+2\tau X_m=0`$, and the same for columns. Also $`\sum_m\mathcal A(p)_m=-2\tau q+2\tau q=0`$. So $`\mathcal A`$ is tangent to $`\hat{\mathcal Z}`$. The variation of constants formula writes $`M(s)`$ as $`e^{-2\tau(x_m+x_n)s}M_{mn}(0)`$ plus an integral of nonnegative factors times $`X_mX'_n`$, which is nonnegative when $`M`$ is. Picard iteration of this formula starting from a nonnegative function stays nonnegative and converges for short times to the solution. The same holds for $`p`$ and $`p'`$. So $`\mathcal Z`$ is invariant, and compactness gives global existence. Smoothness holds because $`\mathcal A`$ is polynomial. $`\square`$

*Reset generators.* For a vector $`\Xi\ge0`$ with $`\sum\Xi_m=2\tau`$ let $`(\mathcal G_\Xi\delta)_m=-2\tau x_m\delta_m+\big(\sum_nx_n\delta_n\big)\Xi_m`$ on $`\mathbb R^N`$. This is the forward generator of a jump process that leaves $`m`$ at rate $`2\tau x_m`$ and restarts from the law $`\Xi/2\tau`$, whatever $`m`$ was. With $`c=2\tau x_-`$,

```math
\mathcal G_\Xi\delta=-c\,\delta+x_-\Big(\sum_n\delta_n\Big)\Xi+\mathcal H_\Xi\delta,\qquad (\mathcal H_\Xi\delta)_m=-2\tau(x_m-x_-)\delta_m+\Big(\sum_n(x_n-x_-)\delta_n\Big)\Xi_m,\tag{6.1}
```

and $`\mathcal H_\Xi`$ is again a forward generator, so its propagators are nonnegative and preserve sums. They are contractions for $`\|\cdot\|_1`$.

**Lemma 10 (contraction).** Let $`\Xi(s),\Xi'(s)`$ be continuous with the above properties. (i) On vectors with sum zero the propagator $`P_{u,s}`$ of $`\mathcal G_{\Xi(s)}`$ from time $`u`$ to $`s`$ has $`\|\cdot\|_1`$-norm at most $`e^{-c(s-u)}`$. Its transpose satisfies $`\mathrm{osc}(P_{u,s}^tf)\le e^{-c(s-u)}\mathrm{osc}f`$. (ii) On matrices with zero row and column sums the propagator $`P_{u,s}\otimes P'_{u,s}`$ of $`\mathcal G_{\Xi(s)}\otimes1+1\otimes\mathcal G_{\Xi'(s)}`$ has $`\|\cdot\|_1`$-norm at most $`e^{-2c(s-u)}`$.

*Proof.* On vectors with sum zero the middle term of (6.1) vanishes and the sum stays zero. So $`P_{u,s}=e^{-c(s-u)}H_{u,s}`$ there, with $`H`$ the propagator of $`\mathcal H_\Xi`$. The statement for the transpose follows by testing with the difference of two unit vectors, $`(P^tf)_m-(P^tf)_n=e^{-c(s-u)}\big((H^tf)_m-(H^tf)_n\big)`$, and $`H^t`$ averages. On matrices with zero row and column sums the middle terms vanish for each factor, which gives $`e^{-2c(s-u)}H\otimes H'`$. $`\square`$

**Lemma 11 (fixed point).** There is a unique $`z^*\in\mathcal Z`$ with $`\mathcal A(z^*)=0`$, and $`\varphi_s(z)\to z^*`$ for every $`z\in\mathcal Z`$, uniformly. Moreover $`q^*q'^*=1/C_{D,N}`$.

*Proof.* Let $`z,\tilde z`$ be two solutions in $`\mathcal Z`$, and $`\delta M=M-\tilde M`$. From $`\alpha\alpha'-\tilde\alpha\tilde\alpha'=\frac12(\alpha-\tilde\alpha)(\alpha'+\tilde\alpha')+\frac12(\alpha+\tilde\alpha)(\alpha'-\tilde\alpha')`$ and $`X_m-\tilde X_m=\sum_n\delta M_{mn}x_n`$ we get

```math
\frac d{ds}\delta M=(\mathcal G_{\Xi}\otimes1+1\otimes\mathcal G_{\Xi'})\,\delta M,\qquad \Xi=\tfrac12(X+\tilde X),\quad \Xi'=\tfrac12(X'+\tilde X').
```

Indeed $`\sum_mx_m\delta M_{mn}=X'_n-\tilde X'_n`$ multiplies $`\Xi_m`$, and $`\sum_nx_n\delta M_{mn}=X_m-\tilde X_m`$ multiplies $`\Xi'_n`$. By Lemma 10, $`\|\delta M(s)\|_1\le e^{-2cs}\|\delta M(0)\|_1`$. Next, $`\frac d{ds}\delta p=\mathcal G_X\delta p+\tilde q(X-\tilde X)`$, and $`X-\tilde X`$ has sum zero and norm at most $`x_+\|\delta M\|_1`$. So $`\|\delta p(s)\|_1\le e^{-cs}\|\delta p(0)\|_1+x_+^2\int_0^se^{-c(s-u)}e^{-2cu}\|\delta M(0)\|_1du`$, which is at most a constant times $`e^{-cs}`$. The same holds for $`p'`$. So for large $`s`$ the maps $`\varphi_s`$ contract $`\mathcal Z`$ in a suitable norm (a large multiple of $`\|\delta M\|_1`$ plus $`\|\delta p\|_1+\|\delta p'\|_1`$). They commute, so they have one common fixed point $`z^*`$, and all solutions converge to it uniformly.

For the constant, let $`y=\sum_mv_mX_m`$ and $`y'=\sum_nv_nX'_n`$ at $`z^*`$. Since $`x_mv_m=1`$ and $`\sum p_m=1`$, $`\sum_mv_m\mathcal A(p)_m=-2\tau+qy=0`$, and likewise $`q'y'=2\tau`$. Since $`M`$ has marginals $`1/N`$,

```math
0=\sum_{m,n}v_mv_n\mathcal A(M)_{mn}=-2\tau\sum_{m,n}(v_n+v_m)M_{mn}+yy'=-\frac{4\tau}N\sum_nv_n+yy' .
```

So $`q^*q'^*=\dfrac{4\tau^2}{yy'}=\dfrac{\tau}{\frac1N\sum v_n}=\dfrac{\sum v_n^{-1}}{\sum v_n}=\dfrac1{C_{D,N}}`$. $`\square`$

*Variations of the flow.* Fix a starting point $`z\in\mathcal Z`$, with $`q_s=\sum x_mp_m(s)`$, $`X(s),X'(s)`$ along its trajectory. Let $`P_{u,s},P'_{u,s}`$ be the propagators of $`\mathcal G_{X(s)},\mathcal G_{X'(s)}`$ and put $`f_{u,s}=P_{u,s}^tx`$, $`f'_{u,s}=P'^t_{u,s}x`$. By Lemma 10 their oscillation is at most $`\Delta e^{-c(s-u)}`$, and $`P^t_{0,u}f_{u,s}=f_{0,s}`$. For $`\delta\in\mathcal T`$ let $`\delta q_s`$ and $`\delta^2q_s`$ be the first and second derivatives of $`q_s`$ in direction $`\delta`$. We write $`\delta M(f\otimes g)=\sum f_mg_n\delta M_{mn}`$.

**Lemma 12.** For $`\delta\in\mathcal T`$,

```math
\delta q_s=\delta p(f_{0,s})+\int_0^sq_u\,\delta M(f_{0,s}\otimes f'_{0,u})\,du,
```

```math
\delta^2q_s=\int_0^s2\,\delta q_u\,\delta M(f_{0,s}\otimes f'_{0,u})\,du+\int_0^sq_u\int_0^u2\,\delta M(f_{0,s}\otimes f'_{0,v})\,\delta M(f_{0,v}\otimes f'_{0,u})\,dv\,du .
```

The formulas for $`q'`$ follow by exchanging the two factors.

*Proof.* $`X`$ and $`X'`$ are affine in $`M`$. The first variation of $`M`$ solves the equation with generator $`\mathcal G_X\otimes1+1\otimes\mathcal G_{X'}`$, so $`\delta M_u=(P_{0,u}\otimes P'_{0,u})\delta M`$. The first variation of $`p`$ solves $`\frac d{ds}\delta p=\mathcal G_X\delta p+q\,\delta X`$ with $`\delta X_m=\sum_n\delta M_{mn}(u)x_n`$. Testing with $`x`$ at time $`s`$, and using $`\sum_mf_{u,s}(m)\delta X_m(u)=\delta M_u(f_{u,s}\otimes x)=\delta M(f_{0,s}\otimes f'_{0,u})`$, gives the first formula. The second variation of $`M`$ solves the same linear equation with source $`2\,\delta X\otimes\delta X'`$ and starts from zero. That of $`p`$ solves $`\frac d{ds}\delta^2p=\mathcal G_X\delta^2p+2\delta q\,\delta X+q\,\delta^2X`$ with $`\delta^2X_m=\sum_n(\delta^2M)_{mn}x_n`$. Therefore $`\delta^2M_u(f_{u,s}\otimes x)=\int_0^u2\,\big(\delta X(v)\cdot f_{v,s}\big)\big(\delta X'(v)\cdot f'_{v,u}\big)dv`$, with $`\delta X(v)\cdot f_{v,s}=\delta M(f_{0,s}\otimes f'_{0,v})`$ and $`\delta X'(v)\cdot f'_{v,u}=\delta M_v(x\otimes f'_{v,u})=\delta M(f_{0,v}\otimes f'_{0,u})`$. $`\square`$

## 7. Proof of Theorem 1

Let $`\mu`$ be a measure as in Lemma 5. Let $`\Phi(z)=qq'`$ and $`\Phi_s=\Phi\circ\varphi_s`$. The function $`F\mapsto\Phi_s(z(F))`$ is smooth and $`U`$-invariant. So $`\int\mathcal L(\Phi_s\circ z)d\mu=0`$. By the chain rule and Lemma 8,

```math
\mathcal L(\Phi_s\circ z)=D\Phi_s(z)[\mathcal A(z)]+D\Phi_s(z)[e]+\tfrac12\mathbb E\,D^2\Phi_s(z)[\partial z,\partial z] .
```

Here $`e`$ and $`\partial z`$ lie in $`\mathcal T`$, because $`z(F)\in\mathcal Z`$ for all $`F`$. Since $`\Phi_{s+h}=\Phi_s\circ\varphi_h`$, we have $`D\Phi_s(z)[\mathcal A(z)]=\frac d{ds}\Phi_s(z)`$. Hence $`g(s)=\int\Phi_s(z(F))d\mu`$ satisfies

```math
|g'(s)|\le\int\Big(|D\Phi_s[e]|+\tfrac12\big|\mathbb ED^2\Phi_s[\partial z,\partial z]\big|\Big)d\mu .\tag{7.1}
```

By Lemma 11, $`g(s)\to q^*q'^*=1/C_{D,N}`$. Also $`g(0)=\int qq'd\mu`$. We bound (7.1).

*Preparation.* If $`\delta M`$ has zero marginals, $`f`$ and $`g`$ in $`\delta M(f\otimes g)`$ can be shifted by constants. So we may replace $`f_{0,s}\otimes f'_{0,u}`$ by a product with sup norm at most $`\frac12\Delta e^{-cs}\cdot\frac12\Delta e^{-cu}`$. The test functions depend on $`F`$ but not on $`Y`$, so Lemma 8 applies to them for each $`F`$.

*First derivative.* A vector $`e^p`$ of sum zero satisfies $`|e^p(f)|\le\frac12\mathrm{osc}f\,\|e^p\|_1`$. By Lemma 12 and Lemma 8, with $`q\le x_+`$,

```math
|\delta q_s[e]|\le e^{-cs}\frac{x_+^2}N\Big(\frac\Delta2a_p+\frac{x_+\Delta^2}{4c}a_M\Big),
```

and the same for $`q'`$. As $`D\Phi_s[e]=q'_s\delta q_s[e]+q_s\delta q'_s[e]`$, $`\int_0^\infty|D\Phi_s[e]|ds\le\frac1N\frac{x_+^3\Delta}c\big(a_p+\frac{a_Mx_+\Delta}{2c}\big)`$.

*Second derivative.* $`D^2\Phi_s[\partial z,\partial z]=2\delta q_s\delta q'_s+q'_s\delta^2q_s+q_s\delta^2q'_s`$ at $`\delta=\partial z`$. By Minkowski's inequality and Lemma 8,

```math
(\mathbb E\,\delta q_s^2)^{1/2}\le e^{-cs}\Big(\frac{b_px_+\Delta}{\sqrt N}+\frac{x_+\Delta^2}{4c}\,\frac{b_Mx_+}N\Big)\le\frac{A\,e^{-cs}}{\sqrt N},
```

and the same for $`q'`$. So $`\int_0^\infty\mathbb E|\delta q_s\delta q_s'|ds\le\frac{A^2}{2cN}`$. By Lemma 12 and Cauchy-Schwarz,

```math
\mathbb E|\delta^2q_s|\le\int_0^s2\frac{Ae^{-cu}}{\sqrt N}\,\frac{b_Mx_+}N\,\frac{\Delta^2}4e^{-cs-cu}du+x_+\int_0^s\!\!\int_0^u2\,\frac{b_M^2x_+^2}{N^2}\,\frac{\Delta^4}{16}\,e^{-cs-2cv-cu}\,dv\,du
```

```math
\le e^{-cs}\Big(\frac{A\,b_Mx_+\Delta^2}{4c\,N^{3/2}}+\frac{b_M^2x_+^3\Delta^4}{16c^2N^2}\Big).
```

Multiply by $`\frac12\cdot2x_+`$ and integrate over $`s`$, which gives another $`1/c`$. With $`N\ge1`$ the sum of all parts is at most $`K/N`$. So

```math
\Big|\int qq'\,d\mu-\frac1{C_{D,N}}\Big|\le\frac KN .\tag{7.2}
```

*$`\beta=2`$.* By Lemmas 5 and 6 every limit point of $`N\gamma_N/\lambda^2`$ is $`\frac12\int qq'd\mu`$ for such a $`\mu`$. So $`|c_\pm^{(2)}-\frac1{2C_{D,N}}|\le\frac K{2N}`$.

*$`\beta=1`$.* Here $`qq'=q^2`$, and every limit point is $`\int q^2d\mu-\frac12\int\sum x_m^2p_m^2d\mu`$. The function $`\sum p_m^2`$ is smooth and $`U`$-invariant. By Lemma 8, item 4, $`4\tau\int\sum x_mp_m^2d\mu\le56x_+^2/N`$, so $`\frac12\int\sum x_m^2p_m^2d\mu\le\frac{x_+}2\cdot\frac{14x_+^2}{\tau N}=\frac{7x_+^3}{\tau N}`$. Hence $`|c_\pm^{(1)}-\frac1{C_{D,N}}|\le\frac1N\big(K+\frac{7x_+^3}\tau\big)`$. Together with Corollary 7 this proves Theorem 1. $`\square`$

**What the bound says at moderate $`N`$.** $`K_\beta`$ is not optimized. The bound $`K_\beta/N`$ is smaller than the limit $`1/(\beta C_D)`$ only when $`N`$ exceeds $`\beta C_DK_\beta`$, so it is informative only for $`N`$ of order $`K_\beta`$ or larger. In simulations the gap is far smaller than the bound. For example it is about $`0.057`$ at $`\beta=1`$, $`N=4`$ and $`(E,h_1,h_2)=(0.3137,0.4111,0.2345)`$, where $`K_1/N`$ is about $`9.1`$.

**A constant for all $`N`$ at once.** $`K`$ and $`7x_+^3/\tau`$ are nondecreasing in $`x_+`$, $`\Delta`$, $`1/c`$ and $`1/\tau`$, with $`c=2\tau x_-`$. The numbers $`x_-,x_+`$ are bounded by the minimum and maximum of $`1/v(\theta)`$ over all $`\theta`$. So only a lower bound of $`\tau=\tau_N`$ is needed. Let

```math
W(\varsigma)=4+4h_2^2-E^2+B\varsigma-4h_1^2\varsigma^2,\qquad B=8h_2+4Eh_1,\qquad v(\theta)^2=W(\cos\theta).
```

$`W`$ is concave, so its minimum on $`[-1,1]`$ is $`W_{\min}=\min(W(1),W(-1))\gt 0`$. Let $`\bar\tau=\frac1{2\pi}\int_0^{2\pi}v^{-1}d\theta`$.

**Lemma 13.** Let $`\epsilon\gt 0`$ satisfy $`|B|\epsilon+4h_1^2\epsilon(2+\epsilon)\le\frac12W_{\min}`$. Then for both fluxes and every $`N\ge1`$, $`|\tau_N-\bar\tau|\le\dfrac{2\sqrt{2/W_{\min}}}{(1+\epsilon)^N-1}`$.

*Proof.* Let $`a=\log(1+\epsilon)`$ and $`|s|\le a`$. Then $`|\cos(\theta+is)-\cos\theta|\le(\cosh s-1)+\sinh|s|\le e^{a}-1=\epsilon`$. So $`W(\cos(\theta+is))`$ differs from $`W(\cos\theta)\ge W_{\min}`$ by at most $`\frac12W_{\min}`$. On the strip $`|\mathrm{Im}\,\theta|\le a`$ its real part is therefore at least $`\frac12W_{\min}`$, and $`W(\cos\theta)^{-1/2}`$ is analytic, $`2\pi`$-periodic and bounded by $`\sqrt{2/W_{\min}}`$. Its Fourier coefficients satisfy $`|\hat x_l|\le\sqrt{2/W_{\min}}\,(1+\epsilon)^{-|l|}`$. Averaging over the points $`\gamma+2\pi n/N`$ gives $`\tau_N-\bar\tau=\sum_{j\ne0}\hat x_{jN}e^{ijN\gamma}`$. Sum the geometric series. $`\square`$

*Example.* At $`(0.3137,0.4111,0.2345)`$ take $`\epsilon=0.137`$. For $`N\le100`$ and both fluxes $`K_\beta`$ is evaluated directly from the channels in interval arithmetic. For $`N\gt 100`$ the extreme values of $`1/v`$ and the lower bound $`\tau_N\ge\tau_{400}-(\text{error of Lemma 13 at }400)-(\text{error at }101)`$ are used. The result, computed by `verify.py`, is $`K_1\lt 38.2`$ and $`K_2\lt 5.9`$ for every $`N\ge2`$. So the bound is below the limit value from $`N=126`$ on for $`\beta=1`$ and from $`N=39`$ on for $`\beta=2`$.

## 8. Proof of Theorem 3

Fix $`N\ge2`$ and one of the two fluxes. Let $`\Omega=\{(E,h_1,h_2)\in\mathbb R^3:|E|+2|h_1|+2|h_2|\lt 2\}`$. It is open and convex. On $`\Omega`$ we have $`\rho_n=|2+2h_2e^{i\theta_n}|\ge2-2|h_2|\gt |E|+2|h_1|`$, so $`\delta_n=\arg(1+h_2e^{i\theta_n})`$ and $`\kappa_n`$ are real analytic there.

A signed relation of four wave numbers gives integers $`c_{n,\sigma}`$, the sums of the signs with which $`k_n^\sigma`$ occurs. The relation reads $`\mathsf S:=\sum_n(s_n\delta_n+d_n\kappa_n)\in2\pi\mathbb Z`$ with $`s_n=c_{n+}+c_{n-}`$ and $`d_n=c_{n+}-c_{n-}`$. There are finitely many relations. If the relation holds on a subset of $`\Omega`$ of positive measure, then for some integer $`j`$ the analytic function $`\mathsf S-2\pi j`$ vanishes on a set of positive measure, so $`\mathsf S\equiv2\pi j`$ on $`\Omega`$. We show that the relation is then allowed in (ND).

*Step 1.* Put $`h_2=0`$. Then $`\delta_n=0`$ and $`\kappa_n=\arccos(\frac E2-h_1\cos\theta_n)`$. Let $`D_\varsigma=\sum_{n:\cos\theta_n=\varsigma}d_n`$ for each value $`\varsigma`$ of the cosine. Differentiate $`\sum_\varsigma D_\varsigma\arccos(\frac E2-h_1\varsigma)=2\pi j`$ once in $`E`$ and $`l`$ times in $`h_1`$ at $`h_1=0`$, $`E=2y`$ with $`0\lt y\lt 1`$. With $`G(y)=(1-y^2)^{-1/2}`$ this gives $`G^{(l)}(y)\sum_\varsigma D_\varsigma\varsigma^l=0`$ for all $`l\ge0`$. The Taylor coefficients of $`G`$ at 0 of even order are positive and the others are zero, so $`G^{(l)}(y)\gt 0`$ for $`y\in(0,1)`$. So $`\sum_\varsigma D_\varsigma\varsigma^l=0`$ for all $`l\ge0`$, and by the Vandermonde determinant all $`D_\varsigma=0`$.

*Step 2.* On all of $`\Omega`$, $`\kappa_n`$ depends on $`n`$ only through $`\cos\theta_n`$. By Step 1 the $`\kappa`$ terms cancel, and $`\sum_ns_n\delta_n\equiv2\pi j`$. At $`h_2=0`$ the left side is 0, so $`j=0`$. From $`\delta_n=\mathrm{Im}\log(1+h_2e^{i\theta_n})=\sum_{l\ge1}\frac{(-1)^{l+1}}lh_2^l\sin(l\theta_n)`$ we get $`\sum_ns_n(\mathsf z_n^l-\bar{\mathsf z}_n^l)=0`$ for all $`l\ge1`$, with $`\mathsf z_n=e^{i\theta_n}`$.

*Step 3, $`\gamma=\pi/(2N)`$.* Here $`\theta_n=\frac\pi{2N}(1+4n)`$. If $`\theta_n+\theta_m\in2\pi\mathbb Z`$, then $`2+4(n+m)`$ is a multiple of $`4N`$, which is impossible modulo 4. So the $`2N`$ numbers $`\mathsf z_n,\bar{\mathsf z}_n`$ are distinct and nonzero. By Vandermonde ($`l=1,\dots,2N`$) all $`s_n=0`$. The cosines are distinct, so $`d_n=D_{\cos\theta_n}=0`$. So all $`c_{n,\sigma}=0`$, and the four terms cancel in two pairs of the same index with opposite signs.

*Step 4, $`\gamma=0`$.* Here $`\bar{\mathsf z}_n=\mathsf z_{-n}`$, and $`\sum_n(s_n-s_{-n})\mathsf z_n^l=0`$ for $`l\ge1`$ gives $`s_n=s_{-n}`$. If $`n\ne-n`$ in $`\mathbb Z_N`$, Step 1 gives $`d_n+d_{-n}=0`$. If $`n=-n`$, it gives $`d_n=0`$. In all cases $`c_{n,\sigma}=c_{-n,-\sigma}`$. Remove from the relation all pairs of the same index with opposite signs. In what is left each index has only one sign, and $`(n,\sigma)`$ occurs as often as $`(-n,-\sigma)\ne(n,\sigma)`$, with the same sign. So the rest splits into pairs $`k_n^\sigma,k_{-n}^{-\sigma}`$ with equal signs. This is an allowed relation.

So for fixed $`N`$ and flux the parameters in $`\Omega`$ that violate (ND) form a finite union of null sets. The union over $`N\ge2`$ and the two fluxes is a null set. $`\square`$

(The plane $`E=0`$, which the question excludes, is itself a null set.)

## 9. Relation to earlier work, and what stays open

- Bachmann, Butz and De Roeck, arXiv:1204.0823, Proposition 9, prove convergence to the limiting diffusion at fixed $`N`$ on compact length intervals. The covariance in Lemma 4 is the covariance of that diffusion. Exponents need infinite length, which their result does not reach. We do not use their theorem.
- Schulz-Baldes, arXiv:math-ph/0405018, gives, for the strip without diagonal hopping, a lower bound of order $`\lambda^2/N`$ with an error that is not uniform in $`N`$. Roemer and Schulz-Baldes, arXiv:0910.5808, use isotropic frames and obtain an equidistant spectrum under the random phase property. The present constant is different from the value which that spectrum would give for unequal velocities.
- Public solution #5951 to the conductance problem PC-90680 is the closest earlier result. It has the leading reflection equation (the $`M`$ part of (5.1)), its long-length limit by monotonicity, the reset law, the moment identity that gives the Drude constant, and a proof of (ND) off a null set. It takes $`N\to\infty`$ first, at fixed length, and says that the Lyapunov exponents involve a different order of limits. Solution #6324 derives the same reflection equation. We claim none of these ingredients as new. The proofs above are self-contained. In detail, these parts coincide in content with public work: the leading $`M`$ equation in (5.1), the statement of Lemma 11 for the limit $`N\to\infty`$ (convergence, reset law, constant), and Theorem 3. They are proved again here, partly by other arguments.
- Sadel and Schulz-Baldes, arXiv:0802.2909, is the precedent for the method of Section 3, see the remark after Lemma 5. Their Proposition 8 gives an equidistant spectrum for a wire with identical channels.
- New here: the exponent formula of Lemma 6 for unequal channels, the passage $`\lambda\to0`$ for the exponent itself (Lemmas 2 to 5), the closed equation for the bottom vector (Lemma 8), the contraction on couplings as a method (Lemma 10), which gives control uniform in length, and Theorems 1 and 2.

*Open.* The existence of $`\lim_{\lambda\to0}N\gamma_{\min}/\lambda^2`$ at fixed $`N`$ is not claimed. The size of the $`1/N`$ correction, for instance the factor $`N/(N+1)`$ of the isotropic theory for $`\beta=1`$, is not determined. The fluctuations of $`\log s_N`$ and the class $`\beta=4`$ are not treated. For fixed $`\lambda`$ and $`N\to\infty`$ nothing is claimed.
