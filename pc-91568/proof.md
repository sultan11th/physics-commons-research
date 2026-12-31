# The n-centre Ricci-flat metrics are the flat-seed solitons with n-2 positive phantom solitons

The question is the case $`n=4`$. The proof is the same for all $`n\ge 2`$, so it is written for general $`n`$. It is algebraic. Nothing in it is numerical, and no uniqueness theorem or field equation is used.

References: [C26] = Y. Chen, arXiv:2608.14410. [C16] = Y. Chen, arXiv:1512.00032. [ADN] = Andersson, Dahl, Nilsson, arXiv:2610.41875. [LS] = Li, Sun, arXiv:2507.15284.

## 0. Notation and results

Always $`\rho\gt 0`$. All parameters are real.

**Centres.** $`z_1,\dots,z_n`$ are distinct, $`r_k=\sqrt{\rho^2+(z-z_k)^2}`$ and

```math
w=-\beta-\sum_k\alpha_kr_k,\quad B=2\beta z+\sum_k\alpha_k(z-z_k)r_k,\quad L=w_\rho^2+w_z^2,
```

```math
W=\frac{w}{k_1}\Bigl(1-\frac{ww_\rho}{\rho L}\Bigr),\quad a=\frac{B+w^2w_z/L}{k_1},\quad g=W^{-1}(d\tau+a\,d\phi)^2+W\rho^2d\phi^2+k_2^2WL(d\rho^2+dz^2).
```

We write $`g_{\rm c}(z_k,\alpha_k,\beta,k_1,k_2)`$ for this metric. We allow $`\alpha_k=0`$. Such a centre is absent from the metric.

**Solitons, even number.** $`p_1,\dots,p_N`$ are distinct, $`N`$ is even, $`\mu_i=\sqrt{\rho^2+(z-p_i)^2}-(z-p_i)`$, $`P=\prod\mu_i`$, $`R_{ij}=\rho^2+\mu_i\mu_j`$, and ([C16], section 3.1)

```math
\Gamma_{ij}=\frac{\rho^2+C_iC_j\mu_i\mu_j}{\mu_i\mu_jR_{ij}},\quad v_i=(C_i,\rho^2/\mu_i)^T,\quad G=(i\rho)^{-N}P\Bigl[\mathrm{diag}(1,\rho^2)-\sum_{i,j}\frac{(\Gamma^{-1})_{ij}}{\mu_i\mu_j}v_iv_j^T\Bigr],
```

```math
f=k_0\rho^{-N^2/2}P^{3-N}\det\Gamma\prod_{i\lt j}R_{ij}^2 .
```

For $`N=6`$ this is the formula of the question.

**Data of the map.** Let $`n\ge2`$, $`m=n-2`$, $`N=n+m=2n-2`$. The poles are $`p_k=z_k`$ for $`k\le n`$ and $`m`$ phantoms $`q_1,\dots,q_m`$ with $`C=+1`$. Put

```math
h_k=\prod_{j=1}^m(z_k-q_j),\quad D'_k=\prod_{l\ne k}(z_k-z_l),\quad \sigma_k=\frac{1+C_k}{1-C_k},\quad s_0=\sum_jq_j-\sum_kz_k,
```

```math
V_z=\prod_{k\lt l}(z_k-z_l),\quad V_q=\prod_{i\lt j}(q_i-q_j).
```

Here $`C_k\ne1`$ is real for $`k\le n`$. The map is

```math
\boxed{\ \alpha_k=-\beta\,\frac{h_k}{D'_k}\,\frac{1+C_k}{1-C_k}\quad(k=1,\dots,n)\ }\tag{1}
```

So $`\alpha_k=0`$ exactly when $`C_k=-1`$. For $`n=4`$ this reads $`\alpha_k=-\beta\dfrac{(z_k-p_5)(z_k-p_6)(1+C_k)}{(1-C_k)\prod_{l\ne k}(z_k-z_l)}`$.

**Theorem 1 (identity of the metrics).** Let $`n\ge2`$, let $`\beta/k_1=\kappa^2\gt 0`$ with $`\kappa\gt 0`$, and let $`\alpha_k`$ be given by (1). At a point with $`\rho\gt 0`$ the matrix $`\Gamma`$ is invertible if and only if $`L\ne0`$ and $`W\ne0`$. At every such point the soliton metric in $`(\tau,\phi,\rho,z)`$ equals $`g_{\rm c}`$ in $`(\tau_4,\phi_4,\rho,z)`$, where

```math
\tau_4=\kappa(\tau-s_0\phi),\quad \phi_4=-\phi/\kappa,\tag{2}
```

```math
k_2^2=k_0\,\frac{k_1}{\beta^3}\,2^{2(n^2-3n+1)}\prod_k(1-C_k)^2\,V_z^2V_q^2 .\tag{3}
```

The coordinates $`(\rho,z)`$ are the same on both sides, so the Jacobian on the base is 1. For $`n=4`$ the power of 2 is $`2^{10}`$. For $`k_1=\beta`$ we have $`\kappa=1`$. If $`k_0\lt 0`$, then (3) is read as the value of the symbol $`k_2^2`$ in $`f=k_2^2WL`$.

**Theorem 2 (domains and redundancy, $`n=4`$).** Let $`\mathcal F`$ be the set of four-centre data with $`\alpha_k\ne0`$, $`A=\sum\alpha_k\ne0`$, $`\beta/k_1\gt 0`$, $`k_2^2\gt 0`$. Let $`\mathcal S`$ be the set of six-soliton data with $`C_5=C_6=1`$, $`C_k\in\mathbb R\setminus\{1,-1\}`$ for $`k\le4`$, $`k_0\gt 0`$ and $`\sum_k\sigma_kh_k/D'_k\ne0`$.

1. For each $`\beta,k_1`$ with $`\beta/k_1\gt 0`$ the map (1), (3) sends $`\mathcal S`$ into $`\mathcal F`$. Each element of $`\mathcal F`$ is reached.
2. For given $`(z_k,\alpha_k,\beta)`$ the preimages are exactly the following. The phantom positions $`p_5\ne p_6`$ are any real numbers off the $`z_k`$ with $`\beta h_k\ne\alpha_kD'_k`$ for $`k=1,\dots,4`$, and

```math
C_k=\frac{\alpha_kD'_k+\beta h_k}{\alpha_kD'_k-\beta h_k}.\tag{4}
```

So $`p_5`$ and $`p_6`$ are two redundant parameters. Moving them changes the soliton metric only by the shear $`\tau\to\tau+c\,\phi`$ and by the value of $`k_0`$ in (3).
3. At a point where the metric is defined, $`G`$ is positive definite if and only if $`W\gt 0`$. Then $`f\gt 0`$ if and only if $`k_0\gt 0`$.
4. Put $`F_k=\beta+\sum_j\alpha_j|z_k-z_j|`$ and suppose $`F_k\ne0`$ for all $`k`$. Then $`G`$ is positive definite on the whole half-plane $`\rho\gt 0`$ if and only if $`\alpha_k/\beta\gt 0`$ for all $`k`$. In soliton parameters this is $`h_kD'_k(1+C_k)/(1-C_k)\lt 0`$ for all $`k`$. Equivalently $`|C_k|\lt 1`$ where $`h_kD'_k\lt 0`$ and $`|C_k|\gt 1`$ where $`h_kD'_k\gt 0`$.
5. For $`\beta/k_1\lt 0`$ the metric $`g_{\rm c}`$ is minus a soliton metric of the class. On its asymptotically locally flat end it is negative definite. It is not equivalent to any element of $`\mathcal S`$ on any open patch.

**On the branch of the question.** Every $`z_k`$ is a genuine turning point if and only if $`\alpha_kF_k\neq0`$ for all $`k`$. This is (3.139) of [C26], where the determinant of the two adjacent rod directions is $`2k_2^2\alpha_kF_k^2/k_1`$. The metrics on the two sides are equal, so this condition holds on one side if and only if it holds on the other. The end is asymptotically locally flat with a positive definite metric if and only if $`A\ne0`$ and $`\beta/k_1\gt 0`$ (Lemma 8). So $`\mathcal F`$ and $`\mathcal S`$, each with $`F_k\ne0`$, are the two families of the question on the branch with a positive definite end, and there the answer is yes. The formulas in the question also allow $`\beta/k_1\lt 0`$. For these data the answer is part 5: the metric is a soliton metric only up to an overall sign.

**Theorem 3 (the case $`\beta=0`$).** Let $`n\ge3`$, $`m=n-3`$, $`N=2n-3`$. Take the odd soliton metric of [C16], section 3.2,

```math
\Gamma_{ij}=\frac{1-C_iC_j}{R_{ij}},\quad v_i=(C_i,1)^T,\quad G=-(i\rho)^{1-N}P\Bigl[\mathrm{diag}(-1,1)-\sum_{i,j}\frac{(\Gamma^{-1})_{ij}}{\mu_i\mu_j}v_iv_j^T\Bigr],
```

```math
f=k_0\rho^{-(N-1)^2/2}P^{2-N}\det\Gamma\prod_{i\lt j}R_{ij}^2,
```

with poles $`z_1,\dots,z_n`$, $`C_k\neq1`$, and $`m`$ phantoms $`q_j`$ with $`C=+1`$. Put $`\alpha_k=\sigma_kh_k/D'_k`$, $`\beta=0`$, $`k_1=1`$. Then $`\Gamma`$ is invertible if and only if $`L\ne0`$ and $`W\ne0`$, and there the soliton metric equals $`g_{\rm c}`$ with

```math
\tau_4=\frac{\tau-\phi}{\sqrt2},\quad\phi_4=-\frac{\tau+\phi}{\sqrt2},\quad k_2^2=k_0\,2^{2(n-2)^2-3}\prod_k(1-C_k)^2\,V_z^2V_q^2 .\tag{5}
```

**Corollary 4 (the conjecture of [C26], section 5.2).** In [C26] the pair $`(s,s-s_z)`$ stands for $`s`$ free solitons, $`m_1`$ positive and $`m_2`$ negative phantoms, $`s_z=m_1-m_2`$. For every $`n\ge1`$ the $`n`$-centre metrics with $`\beta/k_1\gt 0`$ are the $`(n,2)`$ soliton metrics. For every $`n\ge2`$ the $`n`$-centre metrics with $`\beta=0`$ are the $`(n,3)`$ soliton metrics. All real nonzero $`\alpha_k`$ are allowed.

## 1. Two lemmas on interpolation

Put $`y_i=\mu_i/\rho\gt 0`$. From $`\mu_i^2+2(z-p_i)\mu_i-\rho^2=0`$ we get, with $`r_i=\sqrt{\rho^2+(z-p_i)^2}`$,

```math
z-p_i=\frac{\rho(1-y_i^2)}{2y_i},\quad r_i=\frac{\rho(1+y_i^2)}{2y_i},\quad p_i-p_j=\frac{\rho(y_i-y_j)(1+y_iy_j)}{2y_iy_j}.\tag{6}
```

So distinct $`p_i`$ give distinct $`y_i`$. For $`\lambda\ne0`$ let $`p(\lambda)=z+\frac\rho2(\lambda-\lambda^{-1})`$. By (6), $`p(y_i)=p(-1/y_i)=p_i`$, and

```math
(\lambda-y_i)(\lambda+1/y_i)=\frac{2\lambda}\rho\,(p(\lambda)-p_i).\tag{7}
```

The **nodes** of a pole $`p_k`$ are $`\nu=y_k`$ with sign $`\varepsilon=+1`$ and $`\nu=-1/y_k`$ with sign $`\varepsilon=-1`$. All nodes of all poles are distinct, since $`y_i\gt 0`$. Put

```math
\Delta(\lambda)=\prod_{k\le n}(\lambda-y_k)(\lambda+1/y_k),\quad H(\lambda)=\prod_{j\le m}(\lambda-y_{q_j})(\lambda+1/y_{q_j}).
```

Both are monic, of degree $`2n`$ and $`2m`$, with $`\Delta(0)=(-1)^n`$ and $`H(0)=(-1)^m`$. By (7), at a node $`\nu`$ of $`z_k`$,

```math
H(\nu)=\Bigl(\frac{2\nu}\rho\Bigr)^mh_k,\quad\Delta'(\nu)=\Bigl(\frac{2\nu}\rho\Bigr)^nD'_k\,\frac\rho2\Bigl(1+\frac1{\nu^2}\Bigr),\quad\frac{H(\nu)}{\Delta'(\nu)}=\frac{h_k}{D'_k}\Bigl(\frac\rho2\Bigr)^{n-m-1}\frac{\nu^{2-(n-m)}}{1+\nu^2}.\tag{8}
```

**Lemma 1 (sums over nodes).** For real $`\alpha_k`$ let $`S_j=\sum_k\alpha_k\sum_\varepsilon\varepsilon\,\nu^j/(1+\nu^2)`$, $`R=\sum\alpha_kr_k`$, $`T=\sum\alpha_k\rho/r_k`$, $`Z=\sum\alpha_k(z-z_k)/r_k`$, $`Q=\sum\alpha_k(z-z_k)r_k`$. Then

```math
S_0=Z,\ S_1=T,\ S_2=-Z,\ S_3=S_{-1}=\frac{2R}\rho-T,\ S_4=Z-\frac{4Q}{\rho^2},\ S_{-2}=\frac{4Q}{\rho^2}-Z.
```

Moreover $`w=-\beta-R`$, $`w_\rho=-T`$, $`w_z=-Z`$, $`L=T^2+Z^2`$, $`B=2\beta z+Q`$.

*Proof.* For one pole let $`e_j=\sum_\varepsilon\varepsilon\nu^j/(1+\nu^2)`$. Then $`e_0=\frac1{1+y^2}-\frac{y^2}{1+y^2}=\frac{z-z_k}{r_k}`$ and $`e_1=\frac{2y}{1+y^2}=\frac\rho{r_k}`$ by (6). Also $`e_{j+2}+e_j=\sum_\varepsilon\varepsilon\nu^j`$. The right side is $`0`$ for $`j=0`$, it is $`y+1/y=2r_k/\rho`$ for $`j=\pm1`$, it is $`y^2-y^{-2}=-4(z-z_k)r_k/\rho^2`$ for $`j=2`$ and the negative of this for $`j=-2`$. This gives $`e_2=-e_0`$, $`e_3=2r_k/\rho-e_1`$, $`e_4=-4(z-z_k)r_k/\rho^2+e_0`$, $`e_{-1}=2r_k/\rho-e_1`$, $`e_{-2}=4(z-z_k)r_k/\rho^2-e_0`$. Sum with weights $`\alpha_k`$. The other formulas are the definitions. $`\square`$

**Lemma 2 (partial fractions).** Let $`Y`$ be a polynomial of degree at most $`2n-1`$ and $`m_j=\sum_\nu\nu^jY(\nu)/\Delta'(\nu)`$, the sum over the $`2n`$ zeros of $`\Delta`$. Write $`\Delta=\lambda^{2n}+\delta\lambda^{2n-1}+\dots`$. Then the coefficients of $`\lambda^{2n-1},\lambda^{2n-2},\lambda^{2n-3}`$ in $`Y`$ are $`m_0`$, $`m_1+\delta m_0`$, and $`m_2+\delta m_1`$ if $`m_0=0`$. If $`m_0=m_1=0`$ then $`Y`$ has degree at most $`2n-3`$ with leading coefficient $`m_2`$. Also $`Y(0)=-\Delta(0)\sum_\nu Y(\nu)/(\nu\Delta'(\nu))`$. For arbitrary values $`Y(\nu)`$ there is exactly one such $`Y`$.

*Proof.* $`Y/\Delta=\sum_\nu\frac{Y(\nu)}{\Delta'(\nu)(\lambda-\nu)}=\sum_{j\ge0}m_j\lambda^{-j-1}`$ for large $`\lambda`$. Multiply by $`\Delta`$. In the third coefficient the further term with $`m_0`$ is absent when $`m_0=0`$. The formula for $`Y(0)`$ is the partial fraction sum at $`\lambda=0`$. The last sentence is Lagrange interpolation. $`\square`$

## 2. Even solitons as an interpolation problem

Let $`N`$ be even. Put $`K_{ij}=\rho^2y_iy_j\Gamma_{ij}=\dfrac{1+C_iC_jy_iy_j}{1+y_iy_j}`$ and $`u_i=1/y_i`$. Then $`(\Gamma^{-1})_{ij}/(\mu_i\mu_j)=(K^{-1})_{ij}`$ and $`v_i=(C_i,\rho u_i)^T`$. With $`\Pi_y=\prod_iy_i`$ the prefactor is $`(i\rho)^{-N}P=(-1)^{N/2}\Pi_y`$. So, if $`K`$ is invertible and $`x=K^{-1}C`$,

```math
G_{11}=(-1)^{N/2}\Pi_y\,(1-\textstyle\sum_lC_lx_l),\quad G_{12}=-(-1)^{N/2}\Pi_y\,\rho\textstyle\sum_lx_l/y_l.\tag{9}
```

**Determinant of $`G`$.** By the matrix determinant lemma, $`\det[\mathrm{diag}(1,\rho^2)-\sum K^{-1}_{ij}v_iv_j^T]=\rho^2\det(K-CC^T-uu^T)/\det K`$. The entries of $`K-CC^T-uu^T`$ are

```math
\frac{1+C_iC_jy_iy_j-(C_iC_j+\frac1{y_iy_j})(1+y_iy_j)}{1+y_iy_j}=-\frac{1+C_iC_jy_iy_j}{y_iy_j(1+y_iy_j)}=-\frac{K_{ij}}{y_iy_j}.
```

So the determinant is $`\rho^2\Pi_y^{-2}`$ ($`N`$ is even) and $`\det G=\rho^2`$.

**Lemma 3.** The formulas

```math
U=\Pi\varphi,\quad V=\Pi\,(v_0-\lambda\psi),\quad\Pi=\prod_l(1+\lambda y_l),\quad\varphi=\sum_l\frac{x_l}{1+\lambda y_l},\quad\psi=\sum_l\frac{C_ly_lx_l}{1+\lambda y_l}
```

define a linear bijection between the pairs $`(x,v_0)\in\mathbb R^N\times\mathbb R`$ with $`Kx=v_0C`$ and the pairs of polynomials with

```math
\deg U\le N-1,\ \deg V\le N,\ U(y_k)=C_kV(y_k),\ V(-1/y_k)=C_kU(-1/y_k)\quad(k=1,\dots,N).\tag{10}
```

Under it $`v_0=V(0)`$, $`V_N=\Pi_y(v_0-\sum C_lx_l)`$ and $`U_{N-1}=\Pi_y\sum x_l/y_l`$, where the index denotes a coefficient.

*Proof.* Since $`\frac{1+C_kC_ly_ky_l}{1+y_ky_l}`$ is the entry of $`K`$, $`(Kx)_k=\varphi(y_k)+C_ky_k\psi(y_k)`$. So $`Kx=v_0C`$ is $`\varphi(y_k)=C_k(v_0-y_k\psi(y_k))`$, which is the first condition in (10), as $`\Pi(y_k)\gt 0`$. The residue of $`\varphi`$ at $`-1/y_l`$ is $`x_l/y_l`$. The residue of $`v_0-\lambda\psi`$ there is $`C_lx_l/y_l`$. The values of $`U`$ and $`V`$ at $`-1/y_l`$ are these residues times the same nonzero number $`\Pi'(-1/y_l)`$, so the second condition holds. Conversely, given (10), define $`x_l`$ by the residue of $`U/\Pi`$. This function vanishes at infinity, so it equals $`\varphi`$. The function $`V/\Pi`$ has the residues $`C_lx_l/y_l`$, so $`V/\Pi=c+\sum_l\frac{C_lx_l}{1+\lambda y_l}`$ with a constant $`c`$. Since $`\lambda\psi=\sum_lC_lx_l-\sum_l\frac{C_lx_l}{1+\lambda y_l}`$, this is $`v_0-\lambda\psi`$ with $`v_0=c+\sum C_lx_l=V(0)`$. The two maps are inverse to each other. The coefficients follow from the limits $`\lambda\to\infty`$ of $`v_0-\lambda\psi`$ and $`\lambda\varphi`$, since $`\Pi`$ has leading coefficient $`\Pi_y`$. $`\square`$

Put $`X=V-U`$ and $`Y=V+U`$. Then (10) says: $`\deg X,\deg Y\le N`$, the coefficients $`X_N=Y_N`$ agree, and

```math
(1+C_k)X(\nu)=\varepsilon(1-C_k)Y(\nu)\quad\text{at both nodes of each pole}.\tag{11}
```

Indeed $`(1+C)(V-U)-(1-C)(V+U)=2(CV-U)`$ and $`(1+C)(V-U)+(1-C)(V+U)=2(V-CU)`$. At a phantom with $`C=1`$, (11) is $`X(\nu)=0`$. At a pole with $`C_k\ne1`$, (11) is $`Y(\nu)=\varepsilon\sigma_kX(\nu)`$.

## 3. Proof of Theorem 1, the matrix G

Let $`n\ge2`$, $`m=n-2`$, $`N=2n-2`$. The phantom conditions say that $`H`$ divides $`X`$. As $`\deg X\le N=2m+2`$, $`X=H\cdot(x_0+x_1\lambda+x_2\lambda^2)`$. By (8) with $`n-m=2`$ and by (1), at a node of $`z_k`$

```math
\frac{Y(\nu)}{\Delta'(\nu)}=\varepsilon\sigma_k\frac{h_k}{D'_k}\,\frac\rho2\,\frac{x_0+x_1\nu+x_2\nu^2}{1+\nu^2}=-\frac{\rho}{2\beta}\,\alpha_k\,\varepsilon\,\frac{x_0+x_1\nu+x_2\nu^2}{1+\nu^2}.
```

Hence $`m_j=-\frac\rho{2\beta}(x_0S_j+x_1S_{j+1}+x_2S_{j+2})`$ in Lemma 2. The values $`Y(\nu)`$ determine $`Y`$ with degree at most $`2n-1`$. The remaining conditions are $`\deg Y\le N=2n-2`$ and $`Y_N=X_N=x_2`$, that is $`m_0=0`$ and $`m_1=x_2`$. With Lemma 1 and $`d=x_0-x_2`$ they are

```math
dZ+x_1T=0,\qquad dT-x_1Z+\frac{2Rx_2}\rho=-\frac{2\beta x_2}\rho,\ \text{ that is }\ dT-x_1Z=\frac{2x_2w}\rho.\tag{12}
```

So the solutions of (10) correspond exactly to the solutions $`(x_0,x_1,x_2)`$ of (12).

*The value $`V(0)`$.* $`X(0)=(-1)^mx_0=(-1)^nx_0`$. By Lemma 2 and Lemma 1,

```math
Y(0)=(-1)^n\frac\rho{2\beta}(x_0S_{-1}+x_1S_0+x_2S_1)=(-1)^n\frac\rho{2\beta}\Bigl(\frac{2Rx_0}\rho-(dT-x_1Z)\Bigr)=(-1)^n\frac{Rx_0-x_2w}\beta.
```

Since $`\beta+R=-w`$,

```math
V(0)=\tfrac12(X(0)+Y(0))=(-1)^{n+1}\frac{w\,(x_0+x_2)}{2\beta}.\tag{13}
```

*When $`K`$ is invertible.* By Lemma 3, $`K`$ is invertible if and only if the only solution of (12) with $`V(0)=0`$ is zero.
Suppose $`L\ne0`$. Then (12) gives

```math
d=\frac{2x_2wT}{\rho L},\quad x_1=-\frac{2x_2wZ}{\rho L},\quad V(0)=(-1)^{n+1}x_2\,\frac w\beta\Bigl(1+\frac{wT}{\rho L}\Bigr)=(-1)^{n+1}x_2\,\frac{k_1W}\beta.\tag{14}
```

All solutions are multiples of one, with $`x_2`$ as the factor. So $`K`$ is invertible if and only if $`W\ne0`$.
Suppose $`L=0`$. Then $`T=Z=0`$ and (12) is $`x_2w=0`$. So $`(0,1,0)`$ is a nonzero solution with $`V(0)=0`$, and $`K`$ is not invertible. This proves the statement on $`\Gamma`$ in Theorem 1.

*The entry $`G_{11}`$.* Let $`K`$ be invertible and normalise $`V(0)=1`$. By (9) and Lemma 3, $`G_{11}=(-1)^{N/2}V_N=(-1)^{n-1}V_N`$, and $`V_N=\frac12(X_N+Y_N)=x_2`$. By (14)

```math
G_{11}=\frac\beta{k_1W}=\frac{\kappa^2}W.\tag{15}
```

*The entry $`G_{12}`$.* By (9) and Lemma 3, $`G_{12}/G_{11}=-\rho U_{N-1}/V_N`$ and $`U_{N-1}=\frac12(Y_{N-1}-X_{N-1})`$. By (6), $`H=\lambda^{2m}+\frac2\rho\sum_j(z-q_j)\lambda^{2m-1}+\dots`$ and $`\delta=\frac2\rho\sum_k(z-z_k)`$. So $`X_{N-1}=x_1+\frac{2x_2}\rho\sum_j(z-q_j)`$ and $`Y_{N-1}=m_2+\delta x_2`$ with

```math
m_2=-\frac\rho{2\beta}(x_0S_2+x_1S_3+x_2S_4)=-\frac\rho{2\beta}\Bigl(-(dZ+x_1T)+\frac{2Rx_1}\rho-\frac{4Qx_2}{\rho^2}\Bigr)=-\frac{Rx_1}\beta+\frac{2Qx_2}{\beta\rho}.
```

There are $`n`$ centres and $`n-2`$ phantoms, so $`\sum_k(z-z_k)-\sum_j(z-q_j)=2z+s_0`$. Hence

```math
U_{N-1}=\frac12\Bigl[\frac{wx_1}\beta+\frac{2Qx_2}{\beta\rho}+\frac{2x_2}\rho(2z+s_0)\Bigr]=\frac{x_2}{\beta\rho}\Bigl[\frac{w^2w_z}L+Q+2\beta z+\beta s_0\Bigr]=\frac{x_2}{\beta\rho}(k_1a+\beta s_0),
```

where (14) and $`Z=-w_z`$ were used. Therefore

```math
\frac{G_{12}}{G_{11}}=-\Bigl(\frac{a}{\kappa^2}+s_0\Bigr).\tag{16}
```

*Comparison.* Both matrices have determinant $`\rho^2`$, so $`G`$ is fixed by (15) and (16), and

```math
dy^TG\,dy=\frac{\kappa^2}W\Bigl(d\tau-\bigl(\tfrac a{\kappa^2}+s_0\bigr)d\phi\Bigr)^2+\frac{W}{\kappa^2}\rho^2d\phi^2 .
```

With (2), $`d\tau_4+a\,d\phi_4=\kappa\bigl(d\tau-s_0d\phi-\frac a{\kappa^2}d\phi\bigr)`$ and $`d\phi_4^2=d\phi^2/\kappa^2`$. So this is $`W^{-1}(d\tau_4+a\,d\phi_4)^2+W\rho^2d\phi_4^2`$. $`\square`$ (for $`G`$)

## 4. The determinant and the factor f

Let $`n\ge2`$, $`0\le m\le n`$, $`N=n+m`$, $`r=n-m\ge1`$, and let the last $`m`$ of the $`N`$ poles be phantoms with $`C=1`$. Put $`A_{ij}=\dfrac{1-C_iC_j}{1+y_iy_j}`$. Since $`1-C_kC_l=\frac12(1-C_k)(1-C_l)(\sigma_k+\sigma_l)`$ for centres $`k,l`$, we have $`\det A=\prod_{k\le n}(1-C_k)^2\det\hat A`$ with

```math
\hat A_{kl}=\frac{(\sigma_k+\sigma_l)/2}{1+y_ky_l},\quad\hat A_{kq}=\hat A_{qk}=\frac1{1+y_ky_q},\quad\hat A_{qq'}=0\tag{17}
```

for centres $`k,l`$ and phantoms $`q,q'`$.

**Lemma 4.** There is a number $`c`$ that does not depend on $`\sigma_1,\dots,\sigma_n`$ with

```math
\det\hat A=c\,\det\Bigl[\sum_k\sigma_k\sum_\varepsilon\varepsilon\frac{H(\nu)\nu^{i+j}}{\Delta'(\nu)}\Bigr]_{0\le i,j\le r-1}.
```

*Proof.* Let $`\mathcal M`$ be the $`2N\times2N`$ matrix of the linear map that sends a pair $`(X,Y)`$ of polynomials of degree at most $`N-1`$ to the $`2N`$ numbers

```math
-\sigma_kX(y_k)+Y(y_k),\quad\sigma_kX(-1/y_k)+Y(-1/y_k),\quad-X(y_q),\quad X(-1/y_q).
```

We compute $`\det\mathcal M`$ in two ways.

*First way.* Order the rows so that the nodes $`y_i`$ come first. Then 
```math
\mathcal M=\begin{pmatrix}D_1V_1&D_2V_1\\D_3V_2&D_4V_2\end{pmatrix},
```
with the Vandermonde matrices $`V_1`$ of the nodes $`y_i`$ and $`V_2`$ of the nodes $`-1/y_i`$, and diagonal matrices $`D_1,\dots,D_4`$ whose entries $`(d_1,d_2,d_3,d_4)`$ are $`(-\sigma_k,1,\sigma_k,1)`$ for a centre and $`(-1,0,1,0)`$ for a phantom. Let $`E=V_2V_1^{-1}`$. Then 
```math
\det\mathcal M=(\det V_1)^2\det\begin{pmatrix}D_1&D_2\\D_3E&D_4E\end{pmatrix}=(\det V_1)^2\det(D_4ED_1-D_3ED_2).
```
For invertible $`D_1`$ this is the Schur complement formula, because $`D_1`$ and $`D_2`$ commute. It holds in general because both sides are polynomials in the entries of $`D_1`$. With $`\omega(\lambda)=\prod_i(\lambda-y_i)`$ and Lagrange interpolation, $`E_{lk}=\dfrac{\omega(-1/y_l)}{(-1/y_l-y_k)\,\omega'(y_k)}=-\dfrac{y_l\,\omega(-1/y_l)}{\omega'(y_k)}\cdot\dfrac1{1+y_ky_l}`$. So the entry $`(l,k)`$ of $`D_4ED_1-D_3ED_2`$ is $`E_{lk}(d_{4,l}d_{1,k}-d_{3,l}d_{2,k})`$, and $`d_{4,l}d_{1,k}-d_{3,l}d_{2,k}`$ is $`-(\sigma_k+\sigma_l)`$ for two centres, $`-1`$ for a centre and a phantom, and $`0`$ for two phantoms. The factors $`y_l\,\omega(-1/y_l)`$ and $`1/\omega'(y_k)`$ are nonzero and do not depend on the $`\sigma_k`$. The matrix with entries $`\sigma_k+\sigma_l`$, $`1`$, $`1`$, $`0`$ over $`1+y_ky_l`$ arises from $`\hat A`$ when the rows of centres are multiplied by 2 and the columns of phantoms by $`\frac12`$. So $`\det\mathcal M=c_1\det\hat A`$ with $`c_1\ne0`$ independent of the $`\sigma_k`$.

*Second way.* Use the basis $`1,\dots,\lambda^{2m-1},H,\lambda H,\dots,\lambda^{r-1}H`$ for $`X`$. This is a basis of the polynomials of degree at most $`N-1=2m+r-1`$. The $`2m`$ phantom rows vanish on $`Y`$ and on the multiples of $`H`$. On $`1,\dots,\lambda^{2m-1}`$ they form an invertible matrix without $`\sigma_k`$. So $`\det\mathcal M=c_2\det\mathcal M'`$, where $`\mathcal M'`$ has the $`2n`$ rows of the nodes of centres, $`N`$ columns $`\nu^j`$ ($`0\le j\le N-1`$) and $`r`$ columns $`-\varepsilon\sigma_kH(\nu)\nu^j`$ ($`0\le j\le r-1`$). Multiply $`\mathcal M'`$ from the left by the invertible matrix with entries $`\nu^i/\Delta'(\nu)`$, $`0\le i\le2n-1`$. The columns $`\nu^j`$ become $`\sum_\nu\nu^{i+j}/\Delta'(\nu)`$, which is $`0`$ for $`i+j\le2n-2`$ and $`1`$ for $`i+j=2n-1`$. For $`i\le r-1`$ and $`j\le N-1`$ we have $`i+j\le2n-2`$, so the first $`r`$ rows vanish there. The rows $`i=r,\dots,2n-1`$ give an $`N\times N`$ matrix with zeros for $`i+j\lt 2n-1`$ and ones for $`i+j=2n-1`$, so it is invertible. Hence $`\det\mathcal M'=c_3\det[-\sum\varepsilon\sigma_kH(\nu)\nu^{i+j}/\Delta'(\nu)]_{0\le i,j\le r-1}`$. All $`c_i`$ are nonzero and do not depend on the $`\sigma_k`$. $`\square`$

**Lemma 5 (Cauchy).** For $`s\times s`$ matrices, $`\mathcal C(x|y)=\det\bigl[\tfrac1{1+x_iy_j}\bigr]=(-1)^{s(s-1)/2}\dfrac{\prod_{i\lt j}(x_i-x_j)(y_i-y_j)}{\prod_{i,j}(1+x_iy_j)}`$. If one row $`x`$ and one column $`y`$ are added at the end, the determinant is multiplied by $`(-1)^s\dfrac{\prod_i(x-x_i)\prod_j(y-y_j)}{(1+xy)\prod_i(1+x_iy)\prod_j(1+xy_j)}`$.

*Proof.* This is Cauchy's determinant $`\det[1/(x_i+t_j)]=\prod_{i\lt j}(x_i-x_j)(t_i-t_j)/\prod(x_i+t_j)`$ with $`t_j=1/y_j`$ and with $`1/y_j`$ taken out of column $`j`$. The second statement is the quotient of two cases of the first, since $`\prod_i(x_i-x)\prod_j(y_j-y)=\prod_i(x-x_i)\prod_j(y-y_j)`$ for $`s`$ factors each. $`\square`$

**The determinant for $`r=2`$.** By (8) and (1) the matrix in Lemma 4 is $`-\frac\rho{2\beta}[S_{i+j}]`$, and 
```math
\det\begin{pmatrix}Z&T\\T&-Z\end{pmatrix}=-L.
```
So $`\det\hat A=c'L`$ with $`c'`$ independent of the $`\sigma_k`$. To find $`c'`$ put $`\sigma_1=1`$ and $`\sigma_k=0`$ for $`k\ge2`$. Then $`L=\alpha_1^2=\beta^2h_1^2/D_1'^2`$. Let $`J=\{1\}\cup\{\text{phantoms}\}`$ and $`K_0=\{2,\dots,n\}`$. Both have $`n-1`$ elements. The block of $`\hat A`$ on $`K_0\times K_0`$ is zero. The block $`J\times K_0`$ has the row $`\frac12\cdot\frac1{1+y_1y_l}`$ and the rows $`\frac1{1+y_qy_l}`$. So $`\det\hat A=(-1)^{n-1}\frac14\mathcal C(y_J|y_{K_0})^2`$, and in general

```math
\det A=\prod_k(1-C_k)^2\,(-1)^{n-1}\,\frac{D_1'^2}{4\beta^2h_1^2}\,\mathcal C(y_J|y_{K_0})^2\,L.\tag{18}
```

**The factor $`f`$.** Let $`K`$ be invertible. As $`K-CC^T=A`$, (9) and the matrix determinant lemma give $`G_{11}=(-1)^{n-1}\Pi_y\det A/\det K`$. With (15), $`\det K=(-1)^{n-1}\Pi_y\,\frac{k_1W}\beta\det A`$. Further $`\det\Gamma=\rho^{-2N}\Pi_y^{-2}\det K`$, $`P=\rho^N\Pi_y`$ and $`R_{ij}=\rho^2(1+y_iy_j)`$. So

```math
f=k_0\,\rho^{-N^2/2-2N+N(3-N)+2N(N-1)}\,\Pi_y^{2-N}\,(-1)^{n-1}\frac{k_1W}\beta\,\det A\prod_{i\lt j}(1+y_iy_j)^2 .
```

By Lemma 5 and (6), with pairs inside $`J`$ and pairs inside $`K_0`$,

```math
\mathcal C(y_J|y_{K_0})^2\prod_{i\lt j}(1+y_iy_j)^2=\prod_{\text{pairs}}(y_i-y_j)^2(1+y_iy_j)^2=\prod_{\text{pairs}}\frac{4y_i^2y_j^2(p_i-p_j)^2}{\rho^2}=\Bigl(\frac2\rho\Bigr)^{2(n-1)(n-2)}\Pi_y^{2(n-2)}\,V_q^2h_1^2\prod_{2\le k\lt l}(z_k-z_l)^2 .
```

There are $`(n-1)(n-2)`$ pairs, and each index lies in $`n-2`$ of them. The product over $`J`$ is $`V_q^2h_1^2`$. Also $`D_1'^2\prod_{2\le k\lt l}(z_k-z_l)^2=V_z^2`$. Insert (18). The power of $`\Pi_y`$ is $`2-N+2(n-2)=0`$. The power of $`\rho`$ is $`\frac{N^2}2-N-2(n-1)(n-2)=\frac{N^2}2-N-N(n-2)=0`$, since $`N=2(n-1)`$. The power of 2 is $`2(n-1)(n-2)-2=2(n^2-3n+1)`$. So

```math
f=k_0\,\frac{k_1}{\beta^3}\,2^{2(n^2-3n+1)}\prod_k(1-C_k)^2V_z^2V_q^2\,WL=k_2^2WL .
```

This proves (3) and completes the proof of Theorem 1. $`\square`$

## 5. Proof of Theorem 2

**Lemma 6.** $`\displaystyle k_1WL=(\beta+R)\Bigl(\beta\sum_k\frac{\alpha_k}{r_k}+\sum_{i\lt j}\frac{\alpha_i\alpha_j(z_i-z_j)^2}{r_ir_j}\Bigr).`$

*Proof.* $`k_1WL=w(L-ww_\rho/\rho)=(\beta+R)\bigl((\beta+R)\sum\alpha_k/r_k-L\bigr)`$, since $`w_\rho/\rho=-\sum\alpha_k/r_k`$. The vectors $`n_k=(\rho,z-z_k)/r_k`$ are unit vectors and $`L=|\sum\alpha_kn_k|^2`$. So $`R\sum\alpha_k/r_k-L=\sum_{i\lt j}\alpha_i\alpha_j\bigl(\frac{r_i}{r_j}+\frac{r_j}{r_i}-2n_i\cdot n_j\bigr)`$, and $`r_i^2+r_j^2-2r_ir_jn_i\cdot n_j=(z_i-z_j)^2`$. $`\square`$

**Lemma 7.** At $`z=z_k`$, $`\rho\to0`$: $`\ \rho\,k_1WL\to\alpha_kF_k^2`$.

*Proof.* In Lemma 6 $`\beta+R\to F_k`$. In the second factor only terms with $`1/r_k=1/\rho`$ survive after multiplication by $`\rho`$. They give $`\alpha_k\bigl(\beta+\sum_{j\ne k}\alpha_j|z_k-z_j|\bigr)=\alpha_kF_k`$. $`\square`$

**Lemma 8.** Let $`A=\sum\alpha_k\ne0`$. For fixed $`z`$ and $`\rho\to\infty`$, $`W\to\beta/k_1`$. If $`\beta/k_1\lt 0`$, then $`G`$ is negative definite for large $`\rho`$. If $`\beta/k_1\gt 0`$, it is positive definite there.

*Proof.* We have $`r_k=\rho+O(1/\rho)`$, so $`R=A\rho+O(1/\rho)`$, $`\sum\alpha_k/r_k=A/\rho+O(\rho^{-3})`$, $`Z=O(1/\rho)`$ and $`L=A^2+O(\rho^{-2})`$. By Lemma 6 $`k_1WL=(A\rho+O(1))(\beta A/\rho+O(\rho^{-2}))\to\beta A^2`$. The matrix $`G`$ of $`g_{\rm c}`$ has $`\det G=\rho^2\gt 0`$ and $`G_{11}=1/W`$, so its sign is the sign of $`W`$. $`\square`$

The full expansion of the end in all directions, which shows that it is asymptotically locally flat, is in [C26], section 3.4.

**Part 1.** Let the data be in $`\mathcal S`$. As $`h_k\ne0`$, $`D'_k\ne0`$, $`\sigma_k\ne0`$, (1) gives finite $`\alpha_k\ne0`$, and $`A=-\beta\sum\sigma_kh_k/D'_k\ne0`$. By (3), $`k_2^2`$ has the sign of $`k_0k_1/\beta^3`$, so it is positive. For the converse let the data be in $`\mathcal F`$. Equation (1) is $`\sigma_k=-\alpha_kD'_k/(\beta h_k)`$. The relation $`\sigma=(1+C)/(1-C)`$ is a bijection from $`\mathbb R\setminus\{1\}`$ to $`\mathbb R\setminus\{-1\}`$ with inverse $`C=(\sigma-1)/(\sigma+1)`$. This gives (4) if $`\beta h_k\ne\alpha_kD'_k`$. For each $`k`$ the polynomial $`\beta(z_k-p_5)(z_k-p_6)-\alpha_kD'_k`$ in $`(p_5,p_6)`$ is not zero, since its coefficient of $`p_5p_6`$ is $`\beta\neq0`$. So the admissible pairs $`(p_5,p_6)`$ form a nonempty open dense set. From (4), $`C_k\ne\pm1`$, since $`\beta h_k\ne0`$ and $`\alpha_kD'_k\ne0`$. Equation (3) fixes $`k_0\gt 0`$. Theorem 1 applies.

**Part 2.** This is the same computation. The two soliton metrics for two choices of $`(p_5,p_6)`$ are equal to one metric $`g_{\rm c}`$, by (2) with two values of $`s_0`$.

**Part 3.** $`\det G=\rho^2\gt 0`$ and $`G_{11}=\kappa^2/W`$. By Theorem 1, $`f=k_2^2WL`$ with $`L\gt 0`$, and $`k_2^2`$ has the sign of $`k_0`$.

**Part 4.** If all $`\alpha_k/\beta\gt 0`$, then all terms in Lemma 6 have the sign that makes $`k_1WL/\beta\gt 0`$, because the first factor has the sign of $`\beta`$, and the second factor is positive. Moreover $`T\ne0`$, so $`L\gt 0`$. As $`\beta/k_1\gt 0`$, $`W\gt 0`$. Conversely, if $`\alpha_k/\beta\lt 0`$ for some $`k`$, then by Lemma 7 and $`F_k\ne0`$ the function $`W`$ is negative at points near $`z_k`$. The condition in terms of $`C_k`$ is (1), and $`(1+C)/(1-C)\gt 0`$ holds exactly for $`|C|\lt 1`$.

**Part 5.** Replacing $`k_1`$ by $`-k_1`$ changes $`(W,a)`$ to $`(-W,-a)`$. So $`g_{\rm c}`$ with $`-k_1`$ is minus the metric $`g_{\rm c}`$ with $`k_1`$, after $`\phi\to-\phi`$. By Theorem 1 the latter is a soliton metric. The statement on the end is Lemma 8. Positive definite patches ($`W\gt 0`$) exist for $`\beta/k_1\lt 0`$ as well. By Lemma 7 there is one near $`z_k`$ when $`\alpha_k/\beta\lt 0`$ and $`F_k\ne0`$. By part 4 there is none when all $`\alpha_k/\beta\gt 0`$. Such a patch does not extend to a positive definite end. For the last statement suppose that $`g_{\rm c}`$ with $`\beta/k_1\lt 0`$ and $`A\neq0`$ and an element of $`\mathcal S`$ are related on an open patch by $`y'=My`$ with constant real $`M`$, $`\det M\ne0`$, and the induced change of Weyl coordinates. From $`\det G=\rho^2`$ we get $`\rho'=|\det M|\rho`$. The function $`z`$ is the harmonic conjugate of $`\rho`$ for the conformal structure of the base, so $`z'=\pm|\det M|z+\text{const}`$. The entries of both matrices $`G`$ are quotients of real analytic functions on the connected half-plane $`\rho\gt 0`$, with denominators that are not identically zero. After multiplication by the denominators the relation $`G=M^TG'M`$ holds on the whole half-plane by analyticity. Let $`\rho\to\infty`$ at fixed $`z`$. By Lemma 8 and Theorem 1 one side is negative definite and the other is positive definite. This is a contradiction. $`\square`$

**Remark (excluded values).** $`C_k=1`$ is a further positive phantom and $`C_k=-1`$ is $`\alpha_k=0`$. In both cases $`z_k`$ is no turning point. The value $`C_k=\infty`$ corresponds to $`\beta h_k=\alpha_kD'_k`$. It is avoided by a small move of $`p_5`$ or $`p_6`$. If $`\sum_k\sigma_kh_k/D'_k=0`$, Theorem 1 still holds, but $`A=0`$ and the end is not the asymptotically locally flat one. The value $`\beta=0`$ does not occur in Theorem 1.

**Remark (orientation).** The matrix $`K`$ does not change under $`C\to-C`$, and $`v_i`$ changes to $`(-C_i,\rho^2/\mu_i)^T`$. So reversing all signs of $`C`$ is $`\phi\to-\phi`$. The representative with two negative phantoms is the same metric with the opposite orientation, as stated in [C26], section 5.1. The map (2) has determinant $`-1`$ on the Killing basis. Section 8 shows that this agrees with the orientations in Table 1 of [C26].

## 6. Proof of Theorem 3

Now $`m=n-3`$, $`N=2n-3`$ is odd, $`\beta=0`$, $`k_1=1`$, $`\alpha_k=\sigma_kh_k/D'_k`$. So $`w=-R`$, $`B=Q`$ and

```math
W=-R\Bigl(1-\frac{RT}{\rho L}\Bigr),\quad a=Q-\frac{R^2Z}L.\tag{19}
```

Here $`\Gamma=\rho^{-2}A`$ with $`A`$ from section 4, and $`(\Gamma^{-1})_{ij}/(\mu_i\mu_j)=(A^{-1})_{ij}/(y_iy_j)`$. The prefactor is $`-(i\rho)^{1-N}P=(-1)^{n+1}\rho\,\Pi_y`$, since $`i^{4-2n}=(-1)^n`$. With $`\hat u_i=C_i/y_i`$ and $`x=A^{-1}\hat u`$,

```math
G_{11}=(-1)^n\rho\,\Pi_y\Bigl(1+\sum_l\frac{C_lx_l}{y_l}\Bigr),\quad G_{12}=(-1)^n\rho\,\Pi_y\sum_l\frac{x_l}{y_l}.\tag{20}
```

**Determinant of $`G`$.** $`\det[\mathrm{diag}(-1,1)-\sum(A^{-1})_{ij}\frac{v_iv_j^T}{y_iy_j}]=-\det\bigl(A-\frac{1-C_iC_j}{y_iy_j}\bigr)/\det A`$, and $`\frac{1-C_iC_j}{1+y_iy_j}-\frac{1-C_iC_j}{y_iy_j}=-\frac{A_{ij}}{y_iy_j}`$. As $`N`$ is odd, the result is $`\Pi_y^{-2}`$ and $`\det G=\rho^2`$.

**Lemma 9.** The formulas $`U=\lambda\Pi\varphi`$, $`V=\Pi(\lambda\psi+v_0)`$ with $`\varphi=\sum\frac{x_l}{1+\lambda y_l}`$, $`\psi=\sum\frac{C_lx_l}{1+\lambda y_l}`$ define a linear bijection between the pairs $`(x,v_0)`$ with $`Ax=v_0\hat u`$ and the pairs of polynomials of degree at most $`N`$ with $`U(0)=0`$, $`U(y_k)=C_kV(y_k)`$ and $`V(-1/y_k)=C_kU(-1/y_k)`$. Under it $`v_0=V(0)`$, $`V_N=\Pi_y(v_0+\sum C_lx_l/y_l)`$, $`U_N=\Pi_y\sum x_l/y_l`$.

*Proof.* $`(Ax)_k=\varphi(y_k)-C_k\psi(y_k)`$. So $`Ax=v_0\hat u`$ is $`y_k\varphi(y_k)=C_k(y_k\psi(y_k)+v_0)`$, the condition at $`y_k`$. At $`-1/y_l`$ only the residues count. Those of $`\lambda\varphi`$ and $`\lambda\psi+v_0`$ have the ratio $`1:C_l`$. Conversely, define $`x_l`$ by the residues of $`U/(\lambda\Pi)`$. This function is regular at $`0`$ and vanishes at infinity, so it is $`\varphi`$. The function $`(V/\Pi-V(0))/\lambda`$ is regular at $`0`$, vanishes at infinity and has the residues $`C_l`$ times those of $`\varphi`$, so it is $`\psi`$. The coefficients follow from $`\lambda\to\infty`$. $`\square`$

With $`X=V-U`$, $`Y=V+U`$ the conditions are (11), $`\deg X,\deg Y\le N`$, and $`X(0)=Y(0)`$. Again $`H`$ divides $`X`$ and $`N-2m=3`$, so $`X=H\cdot(x_0+x_1\lambda+x_2\lambda^2+x_3\lambda^3)`$. By (8) with $`n-m=3`$,

```math
\frac{Y(\nu)}{\Delta'(\nu)}=\frac{\rho^2}4\,\alpha_k\,\varepsilon\,\frac{x_0\nu^{-1}+x_1+x_2\nu+x_3\nu^2}{1+\nu^2},\quad m_j=\frac{\rho^2}4\sum_{i=0}^3x_iS_{i+j-1}.
```

The conditions are $`m_0=0`$, $`m_1=0`$ (that is $`\deg Y\le2n-3`$) and $`X(0)=Y(0)`$. Put $`b=x_1-x_3`$, $`c=x_2-x_0`$ and $`R'=2R/\rho`$. By Lemma 1 the first two are

```math
bZ+cT=-R'x_0,\qquad bT-cZ=-R'x_3.\tag{21}
```

For the third, $`X(0)=(-1)^mx_0=(-1)^{n+1}x_0`$ and $`Y(0)=(-1)^{n+1}\frac{\rho^2}4\sum_ix_iS_{i-2}`$. With $`S_{-1}=R'-T`$ and (21),

```math
\frac{4x_0}{\rho^2}=x_0\frac{4Q}{\rho^2}-x_0Z+x_1(R'-T)+x_2Z+x_3T=x_0\frac{4Q}{\rho^2}+bR'-(bT-cZ)+x_3R'=x_0\frac{4Q}{\rho^2}+R'(b+2x_3).\tag{22}
```

*When $`A`$ is invertible.* If $`L\ne0`$, then (21) gives $`b=-R'(x_0Z+x_3T)/L`$ and $`c=-R'(x_0T-x_3Z)/L`$. Insert $`b`$ in (22) and multiply by $`\rho^2/4`$. With $`\frac{\rho^2}4R'=\frac{\rho R}2`$ this is

```math
x_0\Bigl(1-Q+\frac{R^2Z}L\Bigr)=x_3R\Bigl(\rho-\frac{RT}L\Bigr),\quad\text{that is}\quad x_0(1-a)=-x_3\,\rho W.\tag{23}
```

Here $`V(0)=X(0)=(-1)^{n+1}x_0`$. If $`W\ne0`$, then $`x_0=0`$ gives $`x_3=0`$ and $`b=c=0`$, so $`A`$ is invertible. If $`W=0`$, then $`x_0=0`$, $`x_3=1`$ gives a nonzero solution with $`V(0)=0`$, so $`A`$ is not invertible. If $`L=0`$, then $`T=Z=0`$, and $`x_0=x_1=x_3=0`$, $`x_2=1`$ solves (21) and (22) with $`V(0)=0`$, so $`A`$ is not invertible.

*The entries of $`G`$.* Let $`A`$ be invertible and normalise $`V(0)=1`$, so $`x_0=(-1)^{n+1}`$. Then (20) and Lemma 9 give $`G_{11}=(-1)^n\rho V_N=-\rho V_N/x_0`$ and $`G_{12}=-\rho U_N/x_0`$. We have $`X_N=x_3`$. By Lemma 2, with $`x_1=b+x_3`$ and $`x_2=c+x_0`$,

```math
Y_N=m_2=\frac{\rho^2}4\Bigl(x_0T-x_1Z+x_2(R'-T)+x_3\bigl(Z-\tfrac{4Q}{\rho^2}\bigr)\Bigr)=\frac{\rho^2}4\bigl(-(bZ+cT)+cR'+x_0R'\bigr)-x_3Q=\frac{\rho R}2(2x_0+c)-x_3Q.
```

Insert $`c`$ to get $`Y_N=x_0R\bigl(\rho-\frac{RT}L\bigr)+x_3\bigl(\frac{R^2Z}L-Q\bigr)=-x_0\rho W-x_3a`$. So

```math
V_N=\tfrac12\bigl(x_3(1-a)-x_0\rho W\bigr),\quad U_N=\tfrac12\bigl(-x_3(1+a)-x_0\rho W\bigr).
```

With $`x_3/x_0=-(1-a)/(\rho W)`$ from (23),

```math
G_{11}=\frac12\Bigl(\frac{(1-a)^2}W+\rho^2W\Bigr),\quad G_{12}=\frac12\Bigl(\rho^2W-\frac{(1-a)(1+a)}W\Bigr).
```

These are the entries of $`W^{-1}(d\tau_4+a\,d\phi_4)^2+W\rho^2d\phi_4^2`$ under (5). There $`\partial_\tau=(\partial_{\tau_4}-\partial_{\phi_4})/\sqrt2`$ and $`\partial_\phi=-(\partial_{\tau_4}+\partial_{\phi_4})/\sqrt2`$. The change of basis has determinant $`-1`$, so both sides have determinant $`\rho^2`$. Also $`G_{11}\ne0`$, since it is $`\frac1{2W}`$ times $`(1-a)^2+\rho^2W^2\gt 0`$. So the entries $`G_{22}`$ agree too.

*The factor $`f`$.* In Lemma 4 $`r=3`$. By (8) the matrix there is $`\frac{\rho^2}4[S_{i+j-1}]_{0\le i,j\le2}`$. With $`E=S_{-1}=S_3=R'-T`$,

```math
\det\begin{pmatrix}E&Z&T\\Z&T&-Z\\T&-Z&E\end{pmatrix}=(E+T)\bigl(T(E-T)-2Z^2\bigr)=\frac{2R}\rho\Bigl(\frac{2RT}\rho-2L\Bigr)=\frac4\rho\,\Omega,\quad\Omega=R\Bigl(\frac{RT}\rho-L\Bigr)=WL.
```

So $`\det\hat A=c''\Omega`$ with $`c''`$ independent of the $`\sigma_k`$. Both sides are polynomials in the $`\sigma_k`$. We compare the coefficients of $`\sigma_1^2\sigma_2`$ with $`\sigma_k=0`$ for $`k\ge3`$.

On the right, Lemma 6 with $`\beta=0`$ gives $`\Omega=(\alpha_1r_1+\alpha_2r_2)\,\alpha_1\alpha_2(z_1-z_2)^2/(r_1r_2)`$. The coefficient of $`\alpha_1^2\alpha_2`$ is $`(z_1-z_2)^2/r_2`$. So the coefficient of $`\sigma_1^2\sigma_2`$ is $`\dfrac{h_1^2h_2}{D_1'^2D_2'}\cdot\dfrac{(z_1-z_2)^2}{r_2}`$.

On the left, let $`J=\{1,2\}\cup\{\text{phantoms}\}`$ with $`n-1`$ elements and $`K_0=\{3,\dots,n\}`$ with $`n-2`$ elements. The block $`K_0\times K_0`$ of $`\hat A`$ is zero. Let $`\mathcal B`$ be the block $`J\times K_0`$ and $`\mathcal Q`$ the block $`J\times J`$. Every term of the determinant uses exactly one entry of $`\mathcal Q`$, so

```math
\det\hat A=(-1)^{n-2}\sum_{i,j\in J}\pi_i\mathcal Q_{ij}\pi_j,\quad\pi_j=\pm\det(\mathcal B\text{ without row }j),\tag{24}
```

where the sign is the cofactor sign for a column added at the end. The index $`2`$ is put last in $`J`$. Let $`c_j`$ be the same signed minors for the matrix $`[1/(1+y_jy_k)]_{J\times K_0}`$. The rows $`1`$ and $`2`$ of $`\mathcal B`$ carry the factors $`\sigma_1/2`$ and $`\sigma_2/2`$. So $`\pi_1=\frac{\sigma_2}2c_1`$, $`\pi_2=\frac{\sigma_1}2c_2`$ and $`\pi_q=\frac{\sigma_1\sigma_2}4c_q`$. In (24) the monomial $`\sigma_1^2\sigma_2`$ arises only from $`\pi_2^2\mathcal Q_{22}`$, $`2\pi_1\pi_2\mathcal Q_{12}`$ and $`2\pi_2\pi_q\mathcal Q_{2q}`$. With $`\mathcal Q_{22}=\frac{\sigma_2}{1+y_2^2}`$, $`\mathcal Q_{12}=\frac{(\sigma_1+\sigma_2)/2}{1+y_1y_2}`$, $`\mathcal Q_{2q}=\frac1{1+y_2y_q}`$ its coefficient in the sum is $`\frac{c_2}4\sum_{j\in J}\frac{c_j}{1+y_2y_j}`$. The last sum is the expansion of $`\mathcal C(y_J|y_{K_0},y_2)`$ along its last column, and $`c_2=\mathcal C(y_{J\setminus2}|y_{K_0})`$. By Lemma 5 with $`s=n-2`$ the two signs $`(-1)^{n-2}`$ cancel and the coefficient of $`\sigma_1^2\sigma_2`$ in $`\det\hat A`$ is

```math
\frac14\,\mathcal C(y_{J\setminus2}|y_{K_0})^2\,\frac1{1+y_2^2}\prod_{i\ne2}\frac{y_2-y_i}{1+y_2y_i}.
```

Now $`f=k_0\rho^{-(N-1)^2/2}P^{2-N}\rho^{-2N}\det A\,\prod_{i\lt j}R_{ij}^2`$. The pairs inside $`J\setminus2`$ and inside $`K_0`$, with $`n-2`$ elements each, are treated as in section 4. The pairs with the index $`2`$ give $`\prod_{i\ne2}(y_2-y_i)(1+y_2y_i)=\prod_{i\ne2}\frac{2y_2y_i(p_2-p_i)}\rho`$, and $`\frac{y_2}{1+y_2^2}=\frac\rho{2r_2}`$. So

```math
\mathcal C(y_{J\setminus2}|y_{K_0})^2\,\frac{\prod_{i\lt j}(1+y_iy_j)^2}{1+y_2^2}\prod_{i\ne2}\frac{y_2-y_i}{1+y_2y_i}=\Bigl(\frac2\rho\Bigr)^{2(n-2)^2-1}\frac{\Pi_y^{2n-5}}{r_2}\,V_q^2h_1^2\prod_{3\le k\lt l}(z_k-z_l)^2\,h_2D'_2 .
```

Here the number of factors $`2/\rho`$ is $`2(n-2)(n-3)+(N-1)-1=2(n-2)^2-1`$. The power of $`y_i`$, $`i\ne2`$, is $`2(n-3)+1`$, and that of $`y_2`$ is $`(N-1)-1`$, so both are $`2n-5`$. As $`P^{2-N}=\rho^{N(2-N)}\Pi_y^{5-2n}`$, $`\Pi_y`$ cancels. The power of $`\rho`$ is $`-\frac{(N-1)^2}2-2N+N(2-N)+2N(N-1)-2(n-2)^2+1=0`$, because $`N-1=2(n-2)`$. Divide by the coefficient on the right side. Then $`r_2`$, $`h_1`$, $`h_2`$ cancel, and

```math
D_1'^2D_2'^2\,\frac{\prod_{3\le k\lt l}(z_k-z_l)^2}{(z_1-z_2)^2}=V_z^2 .
```

This gives $`f=k_0\,\frac14\,2^{2(n-2)^2-1}\prod(1-C_k)^2V_z^2V_q^2\,\Omega`$ with $`\Omega=WL`$, which is (5). The formula holds for all $`\sigma_k`$, since $`c''`$ does not depend on them. $`\square`$

## 7. Proof of Corollary 4

*Solitons to centres.* Let a soliton metric have $`n`$ free solitons with $`C_k\neq\pm1`$, $`m_1`$ positive and $`m_2`$ negative phantoms. Count the negative phantoms as centres with $`C=-1`$. There are then $`n'=n+m_2`$ centres and $`m_1`$ positive phantoms. If $`m_1-m_2=n-2`$, then $`m_1=n'-2`$ and Theorem 1 applies with $`n'\geq2`$. If $`m_1-m_2=n-3`$, then $`m_1=n'-3`$ and Theorem 3 applies with $`n'\geq3`$. By (1) and by the formula in Theorem 3 the $`m_2`$ added centres have $`\alpha=0`$ and are absent. The other $`\alpha_k`$ are nonzero.

*Centres to solitons, $`\beta/k_1\gt 0`$.* Let $`n\ge3`$. Then there is at least one phantom, and generic phantom positions satisfy $`\beta h_k\neq\alpha_kD'_k`$ for all $`k`$, as in section 5. For $`n\le2`$ add centres of charge zero (negative phantoms) until $`n'=3`$, and then take one positive phantom $`q`$. For the centres with $`\alpha_k\ne0`$ the condition is $`\beta(z_k-q)\neq\alpha_kD'_k`$, which holds for all but finitely many $`q`$. For those with $`\alpha_k=0`$ it holds. This gives a representative with $`n`$ free solitons, $`m_2=3-n`$ and $`m_1=1`$, so $`s-s_z=n-1+3-n=2`$.

*Centres to solitons, $`\beta=0`$.* Let $`k_1\neq0`$ and $`\gamma\neq0`$ with $`\gamma k_1\gt 0`$. For $`n=2`$ add one centre of charge zero. Choose any phantom positions and put $`\sigma_k=\alpha_kD'_k/(\gamma h_k)`$. For all but finitely many $`\gamma`$ no $`\sigma_k`$ is $`-1`$, so $`C_k=(\sigma_k-1)/(\sigma_k+1)`$ is defined. Theorem 3 gives the metric with charges $`\alpha_k/\gamma`$ and $`k_1=1`$. Let $`W',a',L'`$ be its functions and $`t=k_1/\gamma\gt 0`$. For the charges $`\alpha_k`$ and the constant $`k_1`$ we have $`W=W'/t`$, $`a=a'/t`$, $`L=\gamma^2L'`$. So $`W^{-1}(d\tau+a\,d\phi)^2+W\rho^2d\phi^2`$ is the Killing part of the first metric in the coordinates $`\sqrt t\,\tau`$, $`\phi/\sqrt t`$, and $`k_2^2WL=(k_2^2\gamma^2/t)W'L'`$. $`\square`$

## 8. Orientation and Table 1 of [C26]

Table 1 of [C26] lists the classes $`(s,s-s_z)`$ with an orientation. Representatives with positive phantom number have type $`O^+`$ in columns 0 and 1. The conjecture puts type $`D^+`$ into columns 2 and 3. Reversing the sign of the phantoms reverses the orientation. The question is whether one orientation of the soliton coordinates serves all four columns.

**Proposition 10.** On patches where $`G`$ is positive definite and $`f\gt 0`$ let the soliton metrics with positive phantoms carry the orientation $`o=-d\tau\wedge d\phi\wedge d\rho\wedge dz`$. Then the self-dual Weyl tensor is of type D for the classes $`(n,2)`$ and $`(n,3)`$ and zero for the classes $`(n,0)`$ and $`(n,1)`$. So the maps (2) and (5) agree with the orientations of Table 1.

*Proof, columns 2 and 3.* In [C26] the self-dual Weyl tensor of $`g_{\rm c}`$ is of type D, with $`\Psi_2=k_1k_2^{-2}w^{-3}`$ by (2.76), in the orientation in which the two-form (2.75) is self-dual,

```math
\omega=k_2\bigl[(d\tau_4+a\,d\phi_4)\wedge dw+\rho W(-w_zd\rho+w_\rho dz)\wedge d\phi_4\bigr].
```

We compute $`\omega\wedge\omega=2k_2^2\rho W\,(d\tau_4+a\,d\phi_4)\wedge dw\wedge(-w_zd\rho+w_\rho dz)\wedge d\phi_4=2k_2^2\rho WL\,d\tau_4\wedge d\phi_4\wedge d\rho\wedge dz`$. As $`W\gt 0`$ and $`L\gt 0`$, the orientation is that of $`d\tau_4\wedge d\phi_4\wedge d\rho\wedge dz`$. The changes of basis (2) and (5) have determinant $`-1`$, so this is $`o`$. On a patch with $`W\lt 0`$ the same formula shows that minus the metric has the two sides exchanged.

*Columns 0 and 1, the metrics.* Let there be $`n`$ centres and $`m=n`$ or $`m=n-1`$ positive phantoms. Put $`c_k=\sigma_kh_k/D'_k`$, $`v=\sum c_k/r_k`$, $`\zeta=\sum c_k(z-z_k)/r_k`$.

Let $`m=n`$, $`N=2n`$. In section 2 we now have $`X=x_0H`$ and $`Y(\nu)=\varepsilon\sigma_kx_0H(\nu)`$, $`\deg Y\le2n`$, $`Y_N=x_0`$. So $`Y=x_0\Delta+Y'`$ with $`\deg Y'\le2n-1`$, and $`Y'(\nu)/\Delta'(\nu)=\frac{2x_0}\rho c_k\,\varepsilon\,\nu^2/(1+\nu^2)`$ by (8). With the numbers $`e_1`$ and $`e_2`$ from the proof of Lemma 1, Lemma 2 gives $`Y'(0)=-(-1)^n2x_0v`$ and the coefficient $`-\frac{2x_0}\rho\zeta`$ of $`\lambda^{2n-1}`$ in $`Y'`$. So $`V(0)=(-1)^nx_0(1-v)`$, $`V_N=x_0`$ and $`U_{N-1}=\frac{x_0}\rho(\sum_jq_j-\sum_kz_k-\zeta)`$. As in section 3,

```math
G_{11}=\frac1{1-v},\quad\frac{G_{12}}{G_{11}}=\zeta-\sum_jq_j+\sum_kz_k.
```

Let $`m=n-1`$, $`N=2n-1`$. In section 6 we now have $`X=H\cdot(x_0+x_1\lambda)`$ and $`Y(\nu)/\Delta'(\nu)=c_k\,\varepsilon\,(x_0\nu+x_1\nu^2)/(1+\nu^2)`$. The condition $`X(0)=Y(0)`$ reads $`x_0=x_0\zeta+x_1\rho v`$, and $`Y_N=x_0\rho v-x_1\zeta`$, $`X_N=x_1`$. The prefactor is $`(-1)^n\rho\,\Pi_y`$, so $`G_{11}=\rho V_N/x_0`$ and $`G_{12}=\rho U_N/x_0`$, and

```math
G_{11}=\frac12\Bigl(\frac{(1-\zeta)^2}v+\rho^2v\Bigr),\quad G_{12}=\frac12\Bigl(\rho^2v-\frac{(1-\zeta)(1+\zeta)}v\Bigr).
```

So the Killing part is $`v^{-1}(d\tau_4+\zeta\,d\phi_4)^2+v\rho^2d\phi_4^2`$ under the change of basis in (5).

*The factor $`f`$.* For $`m=n`$ the phantom block of $`\hat A`$ is an $`n\times n`$ zero block, so $`\det\hat A=(-1)^n\mathcal C(y_q|y_{\rm c})^2`$, where $`y_q`$ and $`y_{\rm c}`$ are the phantom and the centre values. The computation of section 4 with two sets of $`n`$ elements gives $`f=k_0\,2^{2n(n-1)}\prod(1-C_k)^2V_z^2V_q^2\,(1-v)`$. For $`m=n-1`$ Lemma 4 with $`r=1`$ gives $`\det\hat A=c\,\rho v`$. With $`\sigma_k=0`$ for $`k\ge2`$ the computation of section 6, with $`J=\{1\}\cup\{\text{phantoms}\}`$ and $`K_0=\{2,\dots,n\}`$, gives $`\det\hat A=\sigma_1\,\mathcal C(y_q|y_{K_0})^2\frac1{1+y_1^2}\prod_{i\ne1}\frac{y_1-y_i}{1+y_1y_i}`$ and then $`f=k_0\,2^{2(n-1)^2-1}\prod(1-C_k)^2V_z^2V_q^2\,v`$.

*Columns 0 and 1, the side.* Let $`\mathcal V`$ be $`1-v`$ in the first case and $`v`$ in the second, and $`\mathcal V\gt 0`$. After a constant scaling of $`(\tau,\phi)`$ and of the metric, both metrics have the form $`\mathcal V^{-1}(d\tau+\mathcal A\,d\phi)^2+\mathcal V(dx_1^2+dx_2^2+dx_3^2)`$ with the cylindrical coordinates $`(\rho,\phi,z)`$ of $`\mathbb R^3`$. From $`\partial_\rho(z/r)=-\rho z/r^3`$ and $`\partial_z(z/r)=\rho^2/r^3`$ we get $`\mathcal A_z=s\rho\mathcal V_\rho`$ and $`\mathcal A_\rho=-s\rho\mathcal V_z`$ with $`s=+1`$ in the first case and $`s=-1`$ in the second case (coordinates $`\tau_4,\phi_4`$). In terms of the Hodge star of $`\mathbb R^3`$ with volume form $`\rho\,d\rho\wedge d\phi\wedge dz`$ this is $`d(\mathcal A\,d\phi)=-s*d\mathcal V`$. So the three forms $`\omega_i=(d\tau+\mathcal A\,d\phi)\wedge dx_i+\frac s2\mathcal V\epsilon_{ijk}dx_j\wedge dx_k`$ are closed. They have constant length and are mutually orthogonal, so the metric is hyper-Kähler, and the half of the Weyl tensor on their side vanishes. This is the Gibbons-Hawking form. Their orientation is that of

```math
\omega_3\wedge\omega_3=2s\mathcal V\,d\tau\wedge dz\wedge dx_1\wedge dx_2=2s\mathcal V\rho\,d\tau\wedge d\rho\wedge d\phi\wedge dz=-2s\mathcal V\rho\,d\tau\wedge d\phi\wedge d\rho\wedge dz .
```

In the first case $`s=1`$ and this is $`o`$. In the second case it is $`+d\tau_4\wedge d\phi_4\wedge d\rho\wedge dz`$, which is $`o`$ because (5) has determinant $`-1`$. $`\square`$

That columns 0 and 1 are the multi-centre Taub-NUT and Gibbons-Hawking metrics is known. [C26] states it (checked there for $`s\le3`$), and [ADN], Proposition 11.3, has it for positive weights. We need it here only to fix the side.

## 9. What was known and what is new

- [C26], section 5.2, poses the statement as a conjecture (displays (5.224) and (5.225) in the version we read) and checks $`n\le3`$. For $`n=4`$ it says: "we fail to map the ranges of parameters and prove the full equivalence of corresponding metrics."
- [ADN], Theorem 7.3 and Theorem 8.5, is the closest earlier result. It gives a closed form of all soliton metrics with positive weights and the dictionary between weights and soliton parameters. With $`r=1`$, weights $`\omega_k=\alpha_k`$ and $`\gamma=\beta`$, its parameters satisfy $`b_k=1/C_k`$ with (1). Its Proposition 8.7 says that moving a phantom only changes the frame. So for $`\alpha_k\gt 0`$, $`\beta\gt 0`$ the map (1), the count of phantoms and their redundancy follow from [ADN], once its metric with $`r=1`$ is recognised as the $`n`$-centre metric. [ADN] does not mention [C26] or its conjecture. [LS], Theorems 7.4 and 7.9, with the classification of Biquard and Gauduchon, identifies the harmonic maps of degree one with the ones built from a positive convex piecewise affine function (its (7.16)), which are again positive weights. So the part of the conjecture with $`\alpha_k\gt 0`$, $`\beta\gt 0`$, $`k_1\gt 0`$ is close to a corollary of [ADN].
- New here: the theorem for the metrics of [C26] themselves, for all real signs of the $`\alpha_k`$, with the exact set of parameters on both sides, the case $`\beta/k_1\lt 0`$, the constants (3) and (5) and the coordinate changes (2) and (5), the check of the orientation (Proposition 10), and a short proof by interpolation that uses no field equation, no limit and no uniqueness theorem.
