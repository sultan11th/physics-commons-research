# The correlation length exponent is at least 3/(d+2) for the Ising model and for lattice phi^4 at every coupling

The engine is the cubic inequality of Yunkang Wang (hexagon 2612.07776, Section 9, Theorem 9.1, 25 December 2026). The deletion lemma, the remainders and the choice of the function $`H`$ in Section 1 are his. The local form with weights is (D2) of #10056 (file thermal.md). The plane-sum bound of Theorem 3 is due to Shuyang Xu for $`n=m`$ (Zenodo 25594436) and is (W1) in #10056. All this is proved again here, so that the text can be checked alone. For Ising, Theorem 5 is Wang's (9.6). New are the phi^4 inequality with its tree-level constant (Theorem 2), the main theorem below the critical point without any critical input (Theorem 4), its uniformity in the lattice spacing (Corollary 5.5), and the phi^4 case of Theorem 5.

## 0. Models, notation, results

**Models.** All graphs are finite until Section 4. Couplings are $`J_{xy}=J_{yx}\ge0`$, zero on the diagonal, and each edge is counted once.

- *Ising*: $`s_x=\pm1`$ with weight $`\exp(\sum_{\{x,y\}}K_{xy}s_xs_y+\sum_x a_xs_x)`$.
- *phi^4*: $`\varphi_x\in\mathbb R`$ with weight $`\exp(-\sum_x(\lambda\varphi_x^4/24+r\varphi_x^2/2)+\sum_{\{x,y\}}J_{xy}\varphi_x\varphi_y+h\sum_x\varphi_x)`$, where $`\lambda\gt 0`$ and $`r\in\mathbb R`$.

On $`\mathbb Z^d`$ only nearest neighbours interact, with $`J=\beta`$ for Ising and $`J=1`$ for phi^4. With the kinetic term $`\frac12(\varphi_x-\varphi_y)^2`$ the mass term is $`r-2d`$. The letter $`\varphi`$ also denotes the Ising spin when both models are treated together. $`U_3,U_4`$ are joint cumulants. At zero field $`U_4(Y,Y,Y,Y)=\langle Y^4\rangle-3\langle Y^2\rangle^2`$.

**One parameter.** Put $`u=\log\beta`$, $`\kappa=\frac12`$ for Ising, and $`u=-r`$, $`\kappa=1/\lambda`$ for phi^4. Both models become more ordered as $`u`$ grows. On $`\mathbb Z^d`$, at zero field, with free boundary conditions:

- $`G(x)=\langle\varphi_0\varphi_x\rangle`$ is the limit over boxes, $`\chi=\sum_xG(x)`$, and $`u_c=\sup\{u:\chi(u)\lt \infty\}`$. So $`u_c=\log\beta_c`$, or $`u_c=-r_c(\lambda)`$.
- $`H(n)=\sum_{y\in\mathbb Z^{d-1}}G((n,y))`$, $`q(n)=H(n)/H(0)`$, and $`\xi=-1/\log a`$ with $`a=\lim_n H(n)^{1/n}`$. Section 4 shows that the limit exists, that $`0\lt a\lt 1`$ for $`u\lt u_c`$, and that $`\xi`$ is the usual correlation length $`-\lim n/\log G(ne_1)`$.

**Theorem 1 (cubic inequality, Ising).** Finite graph, zero field, $`f\ge0`$, $`Y=\sum f_js_j`$, $`h_j=\langle s_jY\rangle`$ and

```math
s'_j=f_jh_j+\tfrac12\sum_iK_{ij}\,\mathrm{Cov}(s_is_j,Y^2)\ge0 .
```

Then $`\sum_{j:h_j\gt 0}(s'_j)^3/h_j^2\le-\frac12U_4(Y,Y,Y,Y)`$, and $`s'_j=0`$ if $`h_j=0`$.

**Theorem 2 (cubic inequality, phi^4).** Finite graph, zero field, any $`J_{xy}\ge0`$, any $`\lambda_x\gt 0`$ and $`r_x\in\mathbb R`$ that may depend on the site, $`f\ge0`$, $`Y=\sum f_x\varphi_x`$. With $`D_x=\frac12\mathrm{Cov}(\varphi_x^2,Y^2)=-\partial\langle Y^2\rangle/\partial r_x\ge0`$,

```math
-U_4(Y,Y,Y,Y)\ \ge\ \sum_{x:\langle\varphi_xY\rangle\gt 0}\lambda_x\,\frac{D_x^3}{\langle\varphi_xY\rangle^2}.
```

The constant 1 in front of $`\lambda_x`$ is optimal. Consequently $`-u_4\ge\lambda(-\partial_r\chi)^3/\chi^2`$ on a finite transitive graph.

**Theorem 3 (plane sums).** For $`u\lt u_c`$ and $`n,m\ge1`$: $`q(n+m)\le2q(n)q(m)`$.

**Theorem 4 (main theorem).** Let $`d\ge2`$, $`A'_d=3(4d\,d!\,20^d+1)`$ and $`c_d=1/(16A'_d)`$. For every $`u\lt u_c`$, for Ising and for phi^4 with every $`\lambda\gt 0`$,

```math
\kappa\,(u_c-u)^3\,\chi(u)\,(1+\xi(u))^d\ \ge\ c_d ,\qquad \chi(u)\le\frac{(1+\xi(u))^2}{J}. \tag{0.1}
```

Hence, for all $`0\lt \beta\lt \beta_c`$ and for all $`\lambda\gt 0`$, $`r\gt r_c(\lambda)`$ respectively,

```math
1+\xi\ \ge\ (2c_d\,\beta)^{\frac1{d+2}}\Big(\log\frac{\beta_c}{\beta}\Big)^{-\frac3{d+2}},\qquad 1+\xi\ \ge\ (c_d\,\lambda)^{\frac1{d+2}}\,(r-r_c)^{-\frac3{d+2}}. \tag{0.2}
```

So $`\liminf\,\log\xi/\log(1/|u_c-u|)\ge3/(d+2)`$ at the critical point. This is $`3/5`$ in $`d=3`$ and $`3/4`$ in $`d=2`$. Here $`c_3\ge3.6\cdot10^{-8}`$ and $`c_2\ge3.2\cdot10^{-6}`$.

**Theorem 5 (magnetization).** Let $`d\ge1`$ and let $`m(u,h)`$ be the magnetization per site in the field $`h\gt 0`$, $`m_+(u)=\lim_{h\downarrow0}m(u,h)`$. For every $`u`$, $`t\gt 0`$ and $`h\gt 0`$,

```math
m(u+t,h)\le\exp\big((9\kappa/8)^{1/3}h^{-2/3}t\big)\,m(u,h),\qquad m_+(u+t)\ \le\ e\,m\big(u,\,(9\kappa/8)^{1/2}\,t^{3/2}\big).
```

For Ising, $`t=\log(\beta'/\beta)`$ and the field is $`\frac34t^{3/2}`$. This case is due to Wang ((9.1) and (9.6), stated there with the constant 1 in place of $`(9/16)^{1/3}`$, which his proof gives). For phi^4 it reads $`m_+(r-t)\le e\,m(r,\frac3{2\sqrt2}\,t^{3/2}/\sqrt\lambda)`$, and this case is new.

For $`d\ge2`$ the critical point $`u_c`$ is finite, for Ising by the Peierls argument and for phi^4 at every $`\lambda\gt 0`$ by Lemma 4.0. So Theorem 4 is never empty. No scaling limit, no existence of an exponent and no numerical input is used.

**Inputs quoted.** (G) Griffiths' inequalities (2208.00864, (4.1)). They give monotonicity of all $`\langle\prod\varphi\rangle`$ in the couplings, in $`u`$ and in the domain. (LY) The Lee-Yang theorem: for Ising with $`K_{ij}\ge0`$ and complex fields $`a_x`$, $`Z\ne0`$ if $`\mathrm{Re}\,a_x\gt 0`$ for all $`x`$ (2208.00864, Section 4.1.2). It is used only in Theorem 5. (L) $`U_4(x,y,z,t)\le0`$ at zero field, which is read off from the random current formula (3.11) of 1912.07973. (DSS) $`\mathrm{Cov}_g(s_x,s_y)\le\langle s_xs_y\rangle_0`$ for every real field $`g`$ (Ding, Song and Sun, 2107.09243, Corollary 1.3). They are stated for Ising. (G), (L) and (DSS) pass to phi^4 by Lemma 2.1 below.

## 1. Theorem 1

This section follows Wang, Sections 9.1 and 9.2. The weights $`f`$ and the site-dependent numbers $`v_z`$ are those of #10056.

### 1.1 Deleting a site

Let $`F`$ be a finite set, $`a\in\mathbb R^F`$ and $`Z_F(a)=\sum_{s}\exp(\frac12\sum K_{ij}s_is_j+\sum a_is_i)`$, a plain sum over $`\{\pm1\}^F`$. For $`j\in F`$ write $`D=F\setminus j`$, $`t=a_j`$, $`b=a|_D`$, $`k=(K_{ij})_{i\in D}\ge0`$. Then $`Z_F=w_++w_-`$ with $`w_\pm=e^{\pm t}Z_D(b\pm k)`$. Put $`p=w_+/Z_F`$. The product $`w_+w_-`$ does not depend on $`t`$, and $`\partial_tp=2p(1-p)`$.

For a family of functions $`H_F(a)`$, one for each induced subgraph, put

```math
\mathcal D_jH=\partial_{a_j}H_F(a)-2e^{2t}H_D(b+k)+2e^{-2t}H_D(b-k).
```

**Lemma 1.1.** Suppose $`H_\varnothing=0`$, each $`H_F`$ is smooth and odd in $`a`$, and $`\mathcal D_jH\ge0`$ for all $`F`$, all $`j\in F`$ and all real $`a`$. Then $`H_F(X)\ge0`$ for all $`X\in[0,\infty)^F`$.

*Proof.* We prove by induction on $`|F|`$ the statement P(F): for $`X,P_1,\dots,P_m\in[0,\infty)^F`$ and independent signs $`\varepsilon_l`$ with $`E\varepsilon_l\ge0`$, $`E\,H_F(X+\sum\varepsilon_lP_l)\ge0`$. P($`\varnothing`$) is trivial.

*Step 1, statement Q(F): for fair independent signs and every $`j`$, $`E\,\partial_jH_F(X+\sum\varepsilon_lP_l)\ge0`$.* By hypothesis and oddness of $`H_D`$, with a fair sign $`\delta`$,

```math
\partial_jH_F(a)\ge2e^{2t}H_D(k+b)+2e^{-2t}H_D(k-b)=4E_\delta\big[e^{2\delta t}H_D(k+\delta b)\big].
```

Insert $`a=X+\sum\varepsilon_lP_l`$ and put $`\varepsilon'_l=\delta\varepsilon_l`$. The signs $`\delta,\varepsilon'_1,\dots,\varepsilon'_m`$ are independent and fair. Also $`\delta a=\delta X+\sum\varepsilon'_lP_l`$. The factor $`e^{2\delta t}=e^{2\delta X_j}\prod_le^{2\varepsilon'_lP_{l,j}}`$ is a product, so after normalization it changes the law of the signs into independent signs with means $`\tanh(2X_j)\ge0`$ and $`\tanh(2P_{l,j})\ge0`$. P(D) with deterministic part $`k`$ and vectors $`X|_D,P_l|_D`$ gives Q(F).

*Step 2, P(F).* A sign with mean $`\theta\ge0`$ is $`+1`$ with probability $`\theta`$ and fair with probability $`1-\theta`$. When it is $`+1`$ we add $`P_l`$ to $`X`$. So it suffices to take fair signs. Then $`\phi(\tau)=E\,H_F(\tau X+\sum\varepsilon_lP_l)`$ satisfies $`\phi(0)=0`$ by oddness and symmetry, and $`\phi'(\tau)=\sum_jX_jE\,\partial_jH_F\ge0`$ by Q(F). So $`\phi(1)\ge0`$. $`\square`$

### 1.2 The function H

Fix $`f\ge0`$ and numbers $`v_z\ge0`$, restricted to the sites that are present. All means are taken in the field $`a`$. Put $`Y=\sum f_is_i`$, $`m_i=\langle s_i\rangle`$, $`C_z=Z^2\mathrm{Cov}(s_z,Y)`$,

```math
B_z=a_zC_z+\tfrac12\sum_wK_{zw}\,\partial_{a_w}C_z,\qquad H=-\tfrac12Z^2U_3(Y,Y,Y)-3\sum_zv_z^2B_z+2Z^2\Big\langle\sum_zv_z^3s_z\Big\rangle .
```

$`C_z`$ is even in $`a`$ and the other pieces are odd. So $`H`$ is odd, and $`H_\varnothing=0`$.

**Lemma 1.2.** With $`q=\mathrm{Cov}(s_j,Y)`$: (i) $`q\ge0`$ for every real $`a`$. (ii) $`Z^{-2}\mathcal D_j(-\frac12Z^2U_3)=q^3/(1-m_j^2)`$. (iii) $`\mathcal D_jB_z=C_j`$ if $`z=j`$ and $`0`$ otherwise. (iv) $`Z^{-2}\mathcal D_j(Z^2\langle\sum v_z^3s_z\rangle)=v_j^3(1+m_j^2)`$.

*Proof.* Let $`E_\pm`$ be the measure on $`D`$ with field $`b\pm k`$. Under $`s_j=\pm1`$ the variable $`Y`$ has mean $`y_\pm=E_\pm Y_D\pm f_j`$, variance $`V_\pm`$ and third cumulant $`\kappa_\pm`$, all independent of $`t`$. Let $`d_1=y_+-y_-`$ and $`d_2=V_+-V_-`$. We use $`Z^2p=w_+^2+w_+w_-`$, $`Z^2(1-p)=w_-^2+w_+w_-`$, $`Z^2p(1-p)=w_+w_-`$.

(i) $`q=2p(1-p)d_1`$. By induction on the size of the graph, covariances $`\mathrm{Cov}(s_i,Y_D)`$ are nonnegative at all real fields, so $`E_{b'}Y_D`$ is nondecreasing in each $`b'_i`$, and $`d_1\ge2f_j\ge0`$. For one site $`q=f_j(1-m_j^2)\ge0`$.

(ii) The law of total cumulance gives $`U_3(Y,Y,Y)=p\kappa_++(1-p)\kappa_-+3p(1-p)d_1d_2+p(1-p)(1-2p)d_1^3`$. So $`Z^2U_3=w_+^2\kappa_++w_-^2\kappa_-+w_+w_-[\kappa_++\kappa_-+3d_1d_2+(1-2p)d_1^3]`$. The first two terms have derivatives $`\pm2w_\pm^2\kappa_\pm`$, and these are exactly the terms subtracted in $`\mathcal D_j`$. In the bracket only $`1-2p`$ depends on $`t`$. Hence $`\mathcal D_j(Z^2U_3)=-4w_+w_-p(1-p)d_1^3=-4Z^2p^2(1-p)^2d_1^3=-Z^2q^3/(2p(1-p))`$. Since $`1-m_j^2=4p(1-p)`$, (ii) follows.

(iii) Let $`z\ne j`$. With $`c_\pm`$ the covariance of $`s_z`$ and $`Y_D`$ under $`E_\pm`$ and $`e`$ the difference of the two conditional means of $`s_z`$, $`C_z=w_+^2c_++w_-^2c_-+w_+w_-(c_++c_-+e\,d_1)`$. The last term is constant in $`t`$. With $`C_z^D`$ the same quantity on $`D`$,

```math
\partial_tC_z=2e^{2t}C^D_z(b+k)-2e^{-2t}C^D_z(b-k),\qquad\partial_t^2C_z=4e^{2t}C^D_z(b+k)+4e^{-2t}C^D_z(b-k). \tag{1.1}
```

Now $`\partial_tB_z=a_z\partial_tC_z+\frac12\sum_{w\in D}K_{zw}\partial_w\partial_tC_z+\frac12K_{zj}\partial_t^2C_z`$. On $`D`$ the field at $`z`$ is $`a_z\pm K_{zj}`$, so $`B^D_z(b\pm k)=(a_z\pm K_{zj})C^D_z(b\pm k)+\frac12\sum_{w\in D}K_{zw}(\partial_wC^D_z)(b\pm k)`$. By (1.1) all terms cancel in $`\mathcal D_jB_z`$. For $`z=j`$, $`C_j=Z^2\cdot2p(1-p)d_1=2w_+w_-d_1`$ does not depend on $`t`$. So $`\partial_tB_j=C_j`$, and there is no term on $`D`$.

(iv) For $`z\ne j`$, $`Z^2m_z=w_+^2e_++w_-^2e_-+w_+w_-(e_++e_-)`$ with the conditional means $`e_\pm`$, and $`\mathcal D_j`$ gives $`0`$ as before. For $`z=j`$, $`Z^2m_j=w_+^2-w_-^2`$ has derivative $`2w_+^2+2w_-^2=2Z^2(p^2+(1-p)^2)=Z^2(1+m_j^2)`$. $`\square`$

So, with $`v=v_j`$, $`Z^{-2}\mathcal D_jH=\dfrac{q^3}{1-m_j^2}-3v^2q+2v^3(1+m_j^2)\ge q^3-3v^2q+2v^3=(q-v)^2(q+2v)\ge0`$. Lemma 1.1 applies:

**Proposition 1.3.** $`H_F(a)\ge0`$ for every $`a\in[0,\infty)^F`$ and all $`f,v\ge0`$. $`\square`$

With $`v=0`$ this contains $`U_3(Y,Y,Y)\le0`$ for $`a\ge0`$, which is the GHS inequality along $`f`$.

### 1.3 End of the proof of Theorem 1

$`s'_j\ge0`$ by (G). Since $`H_F\ge0`$ on $`[0,\infty)^F`$ and $`H_F(0)=0`$, the derivative of $`H_F`$ at $`0`$ in the direction $`f`$ is nonnegative. At $`a=0`$, $`\partial_fU_3(Y,Y,Y)=U_4(Y,Y,Y,Y)`$, $`\partial_f\langle s_z\rangle=h_z`$, and $`U_3`$, $`\langle s_z\rangle`$ and $`\partial_wC_z`$ vanish. Moreover

```math
Z^{-2}\partial_f\partial_{a_w}C_z=2h_wh_z+U_4(s_z,s_w,Y,Y)=\mathrm{Cov}(s_zs_w,Y^2),
```

because $`Z^{-2}\partial_f\partial_wZ^2=2h_w`$ at $`a=0`$ and $`U_4(s_z,s_w,Y,Y)=\langle s_zs_wY^2\rangle-\langle s_zs_w\rangle\langle Y^2\rangle-2h_zh_w`$. So $`Z^{-2}\partial_fB_z=s'_z`$, and

```math
-\tfrac12U_4(Y,Y,Y,Y)\ \ge\ \sum_z\big(3v_z^2s'_z-2v_z^3h_z\big)\qquad\text{for all }v_z\ge0. \tag{1.2}
```

If $`h_z=0`$ then $`s'_z=0`$, otherwise $`v_z\to\infty`$ contradicts (1.2). Take $`v_z=s'_z/h_z`$ when $`h_z\gt 0`$ and $`0`$ otherwise. $`\square`$

## 2. Theorem 2

**Lemma 2.1 (block spins, after Griffiths and Simon).** Let $`s\gt 0`$, $`b\in\mathbb R`$, $`N\ge b^2`$, $`K=(1-bN^{-1/2})/N\ge0`$, $`c=sN^{-3/4}`$. Let $`S`$ be the sum of $`N`$ Ising spins that interact pairwise with coupling $`K`$. Put $`\lambda=2/s^4`$ and $`r=b/s^2`$. For finitely many such blocks (with their own $`s_x,b_x`$), coupled by $`c_xc_yJ_{xy}`$ between every spin of block $`x`$ and every spin of block $`y`$, and with field $`c_xh_x`$ on the spins of block $`x`$, all joint moments of $`\varphi_x=c_xS_x`$ converge as $`N\to\infty`$ to those of phi^4 with parameters $`\lambda_x,r_x,J,h`$.

*Proof.* The interaction between blocks is $`\sum J_{xy}\varphi_x\varphi_y`$ and the field term is $`\sum h_x\varphi_x`$. The energy inside a block is $`\frac12K(S^2-N)`$. So the block weight at $`S\in\{-N,-N+2,\dots,N\}`$ is, up to a constant, $`W=2^{-N}\binom N{(N+S)/2}e^{KS^2/2}`$. Let $`I(\theta)=\frac12[(1+\theta)\log(1+\theta)+(1-\theta)\log(1-\theta)]=\sum_{k\ge1}\theta^{2k}/(2k(2k-1))`$. So $`I(\theta)\ge\theta^2/2+\theta^4/12`$. Since $`KS^2/2=S^2/(2N)-bS^2/(2N^{3/2})`$ and $`S=\varphi N^{3/4}/s`$,

```math
e^{KS^2/2-NI(S/N)}\le\exp\Big(-\frac{bS^2}{2N^{3/2}}-\frac{S^4}{12N^3}\Big)=\exp\Big(-\frac{r\varphi^2}2-\frac{\lambda\varphi^4}{24}\Big)=:g(\varphi).
```

*Domination.* Stirling's formula gives $`2^{-N}\binom Nl\le(N/(2\pi l(N-l)))^{1/2}e^{-NI}`$ for $`1\le l\le N-1`$, and $`2^{-N}\binom Nl\le e^{-NI}`$ always. If $`|S|\le N/2`$, the first bound gives $`\sqrt N\,W\le g(\varphi)`$, because $`l(N-l)\ge3N^2/16`$ and $`16/(6\pi)\lt 1`$. If $`|S|\gt N/2`$, then $`\sqrt N\le4\varphi^2/s^2`$, and the second bound gives $`\sqrt NW\le4s^{-2}\varphi^2g(\varphi)`$. So $`\sqrt NW\le(1+4\varphi^2/s^2)g(\varphi)`$ for all $`S`$ and $`N`$. *Limit.* For $`|\varphi|\le R`$ we have $`S=O(N^{3/4})`$, the remaining terms of $`NI`$ are $`O(S^6/N^5)=O(N^{-1/2})`$, and Stirling's formula gives $`\sqrt{\pi N/2}\,W\to g(\varphi)`$ uniformly. The points $`\varphi`$ form a lattice of spacing $`2c`$. So sums over the blocks, multiplied by $`\prod_x2c_x\sqrt{\pi N/2}`$, are Riemann sums of $`\prod_xg_x(\varphi_x)`$ times a polynomial and $`\exp(\sum J\varphi\varphi+\sum h\varphi)`$. The quartic decay dominates the exponential of a quadratic form. Dominated convergence gives the claim for numerators and for the partition function. $`\square`$

(G), (L) and (DSS) are linear in each spin with nonnegative coefficients, so they pass to block sums and then to phi^4.

*Proof of Theorem 2.* Choose $`s_x,b_x`$ with $`\lambda_x=2/s_x^4`$, $`r_x=b_x/s_x^2`$, and apply Theorem 1 to the block system with $`Y=\sum f_x\varphi_x`$. The spins of a block play the same role, so $`s'_j`$ and $`h_j`$ are constant on it. Hence

```math
\sum_{j\in x}\frac{(s'_j)^3}{h_j^2}=\frac{(\sum_{j\in x}s'_j)^3}{(\sum_{j\in x}h_j)^2}=\frac{c_x^2A_x^3}{\langle\varphi_xY\rangle^2},\qquad A_x:=\sum_{j\in x}s'_j=f_x\langle\varphi_xY\rangle+\frac{K_x}{2c_x^2}\mathrm{Cov}(\varphi_x^2,Y^2)+\frac12\sum_yJ_{xy}\mathrm{Cov}(\varphi_x\varphi_y,Y^2),
```

because $`\sum_{j\in x}h_j=\langle\varphi_xY\rangle/c_x`$ and $`\sum_{i\ne j\in x}s_is_j=\varphi_x^2/c_x^2-N`$. By Lemma 2.1 all moments here converge. Since $`K_x/c_x^2=s_x^{-2}N^{1/2}(1+o(1))`$, $`A_x=s_x^{-2}N^{1/2}(D_x+o(1))`$ and $`c_x^2A_x^3\to s_x^{-4}D_x^3=\frac12\lambda_xD_x^3`$. Theorem 1 becomes the claim after multiplication by 2. If $`\langle\varphi_xY\rangle=0`$ in the limit, then $`f`$ vanishes on the component of $`x`$ and the term is absent.

*The constant.* One site, $`f=1`$, $`r=1`$, $`\lambda\to0`$: $`\langle\varphi^2\rangle=1+O(\lambda)`$, $`D=\frac12(\langle\varphi^4\rangle-\langle\varphi^2\rangle^2)=1+O(\lambda)`$ and $`-U_4=\lambda+O(\lambda^2)`$. The ratio of the two sides tends to 1. *Transitive graph.* With $`f=1`$, $`D_x`$ and $`\langle\varphi_xY\rangle=\chi`$ do not depend on $`x`$, and $`D_x=-\partial_r\chi`$. $`\square`$

**Corollary 2.2 (growth).** In both models, on a finite graph $`\Lambda`$ with $`f\ge0`$, $`\ \dfrac{d}{du}\langle Y^2\rangle\le\big(-\kappa U_4(Y,Y,Y,Y)\big)^{1/3}\Big(\sum_{x\in\Lambda}\langle\varphi_xY\rangle\Big)^{2/3}`$.

*Proof.* For Ising the left side is $`\sum_eK_e\mathrm{Cov}(s_e,Y^2)=\sum_j(s'_j-f_jh_j)\le\sum_js'_j`$. For phi^4 it is $`\sum_xD_x`$. Apply Hölder's inequality in the form $`\sum_js'_j=\sum_j(s'_jh_j^{-2/3})h_j^{2/3}\le(\sum_j(s'_j)^3/h_j^2)^{1/3}(\sum_jh_j)^{2/3}`$ and Theorem 1 or 2. $`\square`$

## 3. Theorem 3, first part: deleting a set

**Lemma 3.1.** Zero field, finite graph $`\Lambda`$, $`S\subset\Lambda`$, $`f\ge0`$ with $`f=0`$ on $`S`$, $`Y=\sum f_x\varphi_x`$. Let $`\langle\cdot\rangle_{-S}`$ be the state without the edges that touch $`S`$. Then

```math
\langle Y^2\rangle-\langle Y^2\rangle_{-S}\ \le\ \sup_{\ell}\ \frac{\langle Y\,\ell(\varphi)\rangle^2}{\langle\ell(\varphi)^2\rangle},\qquad\ell(\varphi)=\sum_{x\in S}\ell_x\varphi_x,\ \ \ell\in[0,\infty)^S\setminus0 .
```

*Proof.* *Ising.* Let $`E'`$ be the set of edges that touch $`S`$, with full strengths $`\bar K_e`$. For $`K\in\prod_{e\in E'}[0,\bar K_e]`$ put $`V(K)=\min_{\ell\ge0}\langle(Y-\ell(s))^2\rangle_K`$. At full strength $`V=\langle Y^2\rangle-\sup(\cdots)`$, since $`\langle Y\ell\rangle\ge0`$. At $`K=0`$ the spins of $`S`$ are independent of $`Y`$ and $`V(0)=\langle Y^2\rangle_{-S}`$. So we need $`V(\bar K)\le V(0)`$. The matrix $`(\langle s_xs_y\rangle)_{x,y\in S}`$ is positive definite, because every configuration has positive weight and a nonzero linear form is not zero on all of them. So the minimizer $`\ell(K)`$ is unique and continuous, and $`V`$ is $`C^1`$ with $`\partial V/\partial K_e=\partial_{K_e}\langle W^2\rangle`$ at fixed $`W=Y-\ell(K)(s)`$. For $`e=\{x,y\}`$ and $`g_x=\langle Ws_x\rangle`$,

```math
\partial_{K_e}\langle W^2\rangle=\mathrm{Cov}(W^2,s_xs_y)=2g_xg_y+U_4(W,W,s_x,s_y)\le2g_xg_y .
```

Indeed $`\tau\mapsto\mathrm{Cov}_{\tau W}(s_x,s_y)`$ is even and is largest at $`\tau=0`$ by (DSS), so its second derivative $`U_4(W,W,s_x,s_y)`$ at $`0`$ is at most $`0`$. Here $`W`$ may have coefficients of both signs.

Let $`\epsilon\gt 0`$ and let $`K`$ maximize $`V(K)-\epsilon\sum_eK_e`$. If $`K_e\gt 0`$ for $`e=\{x,y\}`$, then $`2g_xg_y\ge\epsilon\gt 0`$. Minimality of $`\ell`$ gives, for $`x\in S`$, $`g_x\le0`$, and $`g_x=0`$ if $`\ell_x\gt 0`$. So a site $`x`$ with $`\ell_x\gt 0`$ has only edges of strength $`0`$. Then $`s_x`$ is independent of the other spins and $`g_x=-\ell_x\lt 0`$, a contradiction. Hence $`\ell=0`$, $`W=Y`$, and $`g_x\ge0`$ everywhere by (G). With $`g_x\le0`$ on $`S`$ we get $`g_x=0`$ on $`S`$, so no edge of $`E'`$ has positive strength and $`K=0`$. Therefore $`V(\bar K)\le V(0)+\epsilon\sum\bar K_e`$. Let $`\epsilon\to0`$.

*phi^4.* Use Lemma 2.1 with $`S`$ replaced by all spins in its blocks, including the edges inside these blocks. By averaging over permutations inside each block, which leaves $`\langle Y\ell\rangle`$ unchanged and does not increase the convex function $`\langle\ell^2\rangle`$, the supremum is attained at $`\ell`$ constant on blocks. So it is a supremum over $`\ell(\varphi)=\sum_{x\in S}\ell_x\varphi_x`$. On the compact set $`\sum\ell_x=1`$ the covariances converge uniformly, and $`\langle\ell(\varphi)^2\rangle\ge\sum\ell_x^2\langle\varphi_x^2\rangle`$ stays away from $`0`$. $`\square`$

## 4. Infinite volume below the critical point

Let $`u\lt u_c`$. By (G), $`\langle\varphi_x\varphi_y\rangle_\Lambda\uparrow G(x-y)`$ as $`\Lambda\uparrow\mathbb Z^d`$.

**Lemma 4.0 (the critical point of phi^4 is finite).** For $`d\ge2`$ and every $`\lambda\gt 0`$, $`-\infty\lt r_c(\lambda)\le2d`$.

*Proof.* *Upper bound.* Let $`r\gt 2d`$ and switch on $`J`$ from $`0`$ to $`1`$ in a finite $`\Lambda`$. With $`\chi_\Lambda=\max_x\sum_yG_\Lambda(x,y)`$, (L) gives $`\partial_J\sum_yG_\Lambda(x,y)\le2d\chi_\Lambda^2`$, as in the proof of Lemma 4.1. At $`J=0`$, $`\chi_\Lambda=\langle\varphi^2\rangle_0\le1/r`$ by integration by parts ($`1=\langle r\varphi^2+\lambda\varphi^4/6\rangle_0`$). So $`1/\chi_\Lambda\ge r-2d\gt 0`$ at $`J=1`$, uniformly in $`\Lambda`$, and $`\chi\lt \infty`$.

*Lower bound.* Write $`\varphi_x=\rho_xs_x`$ with $`\rho_x=|\varphi_x|`$. Given $`\rho`$, the signs form an Ising model with couplings $`\rho_x\rho_y`$. The law of $`\rho`$ in $`\Lambda`$ has the density $`Z(\rho)/E_0Z`$ with respect to the product law $`P_0`$ of independent $`|\varphi_x|`$ at $`J=0`$, where $`Z(\rho)`$ is the partition function of the signs. $`Z`$ is nondecreasing in each $`\rho_x`$ by (G). So is $`g(\rho)=\rho_0\rho_x\langle s_0s_x\rangle_\rho`$. Harris' inequality for the product law gives $`\langle\varphi_0\varphi_x\rangle_\Lambda=E_0[gZ]/E_0Z\ge E_0g`$. Fix $`\tau\ge1`$ and call a site open if $`\rho_x\ge\tau`$. By (G), $`g\ge\tau^2\langle s_0s_x\rangle'`$, where $`\langle\cdot\rangle'`$ has coupling $`\tau^2`$ between open neighbours and $`0`$ otherwise, if $`0`$ and $`x`$ are open. By the Fortuin-Kasteleyn representation $`\langle s_0s_x\rangle'`$ is the probability that $`0`$ and $`x`$ are connected in the random cluster measure with $`q=2`$ and $`p=1-e^{-2\tau^2}`$ on the open sites. This measure dominates independent bonds of density $`p/(p+2(1-p))=\tanh(\tau^2)`$. So $`G(x)\ge\tau^2P(0\leftrightarrow x)`$ for independent percolation on $`\mathbb Z^d`$ with site density $`p_1=P_0(\rho\ge\tau)`$ and bond density $`\tanh(\tau^2)`$. The density $`p_1`$ tends to $`1`$ as $`r\to-\infty`$ with $`\lambda`$ and $`\tau`$ fixed: with $`w^2=6|r|/\lambda`$ the law of $`\varphi`$ at $`J=0`$ has density proportional to $`\exp(-\frac\lambda{24}(\varphi^2-w^2)^2)`$. For $`w\ge\max(1,\tau)`$ its integral over $`|\varphi|\lt \tau`$ is at most $`2\tau\exp(-\frac\lambda{24}(w^2-\tau^2)^2)`$, and its total integral is at least that over $`|\varphi-w|\le1/w`$, which is at least $`\frac2w\exp(-\frac{9\lambda}{24})`$ because there $`|\varphi^2-w^2|\le3`$. The ratio tends to $`0`$ as $`w\to\infty`$. So we first take $`\tau`$ large and then $`-r`$ large, and $`\epsilon:=1-p_1^2\tanh(\tau^2)`$ is as small as we like.

*Percolation.* Work in one coordinate plane. Call an edge good if its bond and both its end sites are open. It is bad with probability $`\epsilon`$. If the cluster of $`0`$ in the plane is finite, or if $`0`$ is closed, a circuit of the dual lattice around $`0`$ crosses only bad edges. There are at most $`n3^n`$ circuits of length $`n`$ around $`0`$. An edge of the plane shares an end with 6 other edges, so among the $`n`$ crossed edges there are at least $`n/7`$ with no common ends, and these are bad independently. So the probability is at most $`\sum_{n\ge4}n3^n\epsilon^{n/7}`$, which is less than $`1`$ for small $`\epsilon`$. The cluster $`C(0)`$ is then infinite with positive probability. Hence $`\chi\ge\tau^2E|C(0)|=\infty`$, and $`r_c\ge r\gt -\infty`$. $`\square`$

**Lemma 4.1 (continuity and divergence).** (a) On compact subsets of $`(-\infty,u_c)`$, $`\chi`$ and every $`H(n)`$ are Lipschitz and nondecreasing in $`u`$. (b) If $`u_c\lt \infty`$, then $`\chi(u)\to\infty`$ as $`u\uparrow u_c`$.

*Proof.* By (L), $`\mathrm{Cov}(\varphi_x\varphi_y,\varphi_v\varphi_w)\le G_\Lambda(x,v)G_\Lambda(y,w)+G_\Lambda(x,w)G_\Lambda(y,v)`$, where $`G_\Lambda`$ is the two-point function in $`\Lambda`$. Put $`\chi_\Lambda=\max_x\sum_yG_\Lambda(x,y)`$. Then $`\partial_u\sum_yG_\Lambda(x,y)\le C\chi_\Lambda^2`$, with $`C=2d\beta`$ for Ising (sum over nearest-neighbour pairs $`v,w`$) and $`C=1`$ for phi^4 (from $`\frac12\sum_v\mathrm{Cov}(\varphi_v^2,\cdot)`$ with $`v=w`$). The same bound holds for sums over a subset of $`y`$. Since $`\chi_\Lambda\le\chi`$, this gives (a) in the limit. (b) If $`\chi(u)\le M`$ for all $`u\lt u_c`$ (it is monotone), then $`\chi_\Lambda(u_c)\le M`$ by continuity in finite volume. The differential inequality, with $`C`$ bounded near $`u_c`$, gives $`\chi_\Lambda\le2M`$ on an interval $`[u_c,u_c+\delta]`$ with $`\delta\gt 0`$ independent of $`\Lambda`$. So $`\chi(u_c+\delta)\le2M`$, against the definition of $`u_c`$. $`\square`$

**Lemma 4.2 (spectral representation).** There is a positive measure $`\mu`$ on $`[0,a]`$, $`0\lt a\lt 1`$, with $`H(n)=\int q^n\,d\mu(q)`$ for $`n\ge0`$. More generally $`\hat G_n(k)=\sum_yG((n,y))e^{ik\cdot y}`$ satisfies $`0\le\hat G_n(k)\le\hat G_0(k)`$. Also

```math
H(0)-H(1)\le\frac1{2J}. \tag{4.1}
```

Except for $`a\lt 1`$, which is shown after Lemma 4.3, all this is proved now.

*Proof.* Let $`T\subset\mathbb Z^{d-1}`$ be a finite box and take the cylinder $`\mathbb Z\times T`$ as the limit of $`[-M,M]\times T`$. Let $`\nu`$ be the (finite) measure of one slice, with its single-site weights and its interactions. The operator $`(\mathsf Sg)(\varphi)=\int e^{J\varphi\cdot\varphi'}g(\varphi')d\nu(\varphi')`$ on $`L^2(\nu)`$ is Hilbert-Schmidt because of the quartic decay (Ising: finite). It is symmetric. It is positive, because $`e^{J\varphi\cdot\varphi'}=\sum_k(J\varphi\cdot\varphi')^k/k!`$ is a positive definite kernel. The kernel is strictly positive, so the largest eigenvalue $`\Lambda_0`$ is simple with an eigenfunction $`\psi\gt 0`$, $`\|\psi\|=1`$. The multiplication by $`\Phi_g=\sum_{y\in T}g_y\varphi_y`$ composed with $`\mathsf S`$ is also Hilbert-Schmidt. So the limit $`M\to\infty`$ gives $`\langle\bar\Phi_g(0)\Phi_g(n)\rangle=(\Phi_g\psi,(\mathsf S/\Lambda_0)^n\Phi_g\psi)=\int_{[0,1]}q^nd\mu_{T,g}(q)`$ with a positive measure of mass at most $`\sum|g_yg_z|G((0,y-z))`$.

Let $`T\uparrow\mathbb Z^{d-1}`$ for fixed finitely supported $`g`$. By compactness $`\sum\bar g_yg_zG((n,z-y))=\int q^nd\mu_g`$. Take $`g=|B|^{-1/2}1_Be^{ik\cdot y}`$ for boxes $`B\uparrow\mathbb Z^{d-1}`$. The left side tends to $`\hat G_n(k)`$ because $`\sum_yG((n,y))\le\chi\lt \infty`$. A limit of moment sequences on $`[0,1]`$ is a moment sequence on $`[0,1]`$. So $`\hat G_n(k)=\int q^nd\mu_k`$, which gives $`0\le\hat G_n\le\hat G_0`$, and $`k=0`$ gives $`H(n)=\int q^nd\mu`$. Let $`a`$ be the maximum of the support of $`\mu`$. Then $`a=\lim H(n)^{1/n}`$, and $`a\gt 0`$ since $`H(1)\gt 0`$.

*Proof of (4.1).* Fix $`T`$ and let $`\Phi_0,\Phi_1`$ be the sums of $`\varphi`$ over two neighbouring slices, $`\mathbf 1=(1,\dots,1)\in\mathbb R^T`$. The joint law of the two slices is $`\Lambda_0^{-1}\psi(\varphi)\psi(\varphi')e^{J\varphi\cdot\varphi'}d\nu(\varphi)d\nu(\varphi')=e^{-J|\varphi-\varphi'|^2/2}dF(\varphi)dF(\varphi')`$ with the positive measure $`dF=\Lambda_0^{-1/2}\psi e^{J|\varphi|^2/2}d\nu`$, which is finite with all moments. The Gaussian $`e^{-J|x|^2/2}`$ is the Fourier transform of a positive measure $`\gamma`$, so for $`\tau\in\mathbb R`$

```math
\iint e^{-J|\varphi-\varphi'+\tau\mathbf 1|^2/2}dF\,dF'=\int|\hat F(k)|^2e^{i\tau k\cdot\mathbf 1}d\gamma(k)\ \le\ \int|\hat F(k)|^2d\gamma(k)=1 .
```

The left side is $`e^{-J\tau^2|T|/2}\langle e^{-J\tau(\Phi_0-\Phi_1)}\rangle`$. The first moment vanishes by symmetry. Expanding to second order in $`\tau`$ gives $`J^2\langle(\Phi_0-\Phi_1)^2\rangle\le J|T|`$. Since $`\langle(\Phi_0-\Phi_1)^2\rangle=2\langle\Phi_0^2\rangle-2\langle\Phi_0\Phi_1\rangle`$, dividing by $`2J^2|T|`$ gives $`|T|^{-1}(\langle\Phi_0^2\rangle-\langle\Phi_0\Phi_1\rangle)\le1/(2J)`$. As $`T\uparrow\mathbb Z^{d-1}`$, $`|T|^{-1}\langle\Phi_0\Phi_n\rangle\to H(n)`$. The upper bound is (G), and the lower bound follows by keeping only $`y\in T`$ at distance at least $`R`$ from the complement and $`|z-y|\le R`$, and then $`T\uparrow\mathbb Z^{d-1}`$, $`R\to\infty`$. $`\square`$

**Lemma 4.3 (Theorem 3).** $`H(0)H(n+m)\le2H(n)H(m)`$ for $`n,m\ge1`$.

*Proof.* Let $`B\subset\mathbb Z^{d-1}`$ be a finite box, $`\alpha,\gamma\gt 0`$, $`f=\alpha1_{\{-n\}\times B}+\gamma1_{\{m\}\times B}`$, $`S=\{0\}\times\mathbb Z^{d-1}`$ and $`S'\subset S`$ finite. Apply Lemma 3.1 with $`S'`$ in a finite $`\Lambda`$ and let $`\Lambda\uparrow\mathbb Z^d`$. The set $`\{\ell\ge0,\sum\ell_x=1\}`$ on $`S'`$ is compact and $`\langle\ell(\varphi)^2\rangle\ge\sum\ell_x^2G_\Lambda(x,x)`$, so the supremum converges. All differences $`G-G_{-S'}`$ are nonnegative, so on the left we keep only the cross terms:

```math
2\alpha\gamma\sum_{y,z\in B}\big[G-G_{-S'}\big]\big((-n,y),(m,z)\big)\ \le\ \sup_{\ell\ge0}\frac{(w,\ell)^2}{(\ell,G_0\ell)},\qquad w=\alpha G_n1_B+\gamma G_m1_B .
```

$`G_n`$ is convolution with $`G((n,\cdot))`$ on $`\ell^2(\mathbb Z^{d-1})`$, with symbol $`\hat G_n(k)`$. By Lemma 4.2, $`|\hat w|^2/\hat G_0\le(\alpha+\gamma)^2\hat G_0|\hat1_B|^2`$, and $`\hat w=0`$ where $`\hat G_0=0`$. The Cauchy-Schwarz inequality in Fourier space bounds the supremum, for every $`S'`$, by

```math
\int\frac{(\alpha\hat G_n(k)+\gamma\hat G_m(k))^2}{\hat G_0(k)}\,|\hat1_B(k)|^2\frac{dk}{(2\pi)^{d-1}} .\tag{4.2}
```

*Limit $`S'\uparrow S`$ with $`B`$ fixed.* Without all edges that touch $`S`$, the two planes are in different components, and $`G_{-S}((-n,y),(m,z))=0`$. The edges that touch $`S`$ but not $`S'`$ have an end $`v\in S\setminus S'`$. Switching them on one parameter at a time, (L) and monotonicity give $`G_{-S'}(x,x')\le J\sum_{v\in S\setminus S'}\sum_{w\sim v}[G(x-v)G(x'-w)+G(x-w)G(x'-v)]`$. This tends to $`0`$ as $`S'\uparrow S`$, since $`\chi\lt \infty`$. (In phi^4 and Ising the derivative with respect to $`J_{vw}`$ is $`\mathrm{Cov}(\varphi_x\varphi_{x'},\varphi_v\varphi_w)`$.) So $`2\alpha\gamma\sum_{y,z\in B}G((n+m,z-y))`$ is at most (4.2).

*Limit $`B\uparrow\mathbb Z^{d-1}`$.* Divide by $`|B|`$. The left side tends to $`2\alpha\gamma H(n+m)`$. On the right $`|\hat1_B|^2/|B|`$ is the Fejér kernel, and the other factor is bounded and is continuous at $`k=0`$, because the symbols are continuous and $`\hat G_0(0)=H(0)\gt 0`$. So the right side tends to $`(\alpha H(n)+\gamma H(m))^2/H(0)`$. Take $`\alpha=1/H(n)`$ and $`\gamma=1/H(m)`$. $`\square`$

**Consequences.** (a) $`q(2^kn)\le\frac12(2q(n))^{2^k}`$, so $`a\le(2q(n))^{1/n}`$. Since $`H(n)\to0`$, some $`n`$ has $`2q(n)\lt 1`$, so $`a\lt 1`$ and $`0\lt \xi\lt \infty`$. Moreover $`q(n)\ge\frac12a^n`$ for $`n\ge1`$, and $`q(0)=1`$. With $`\frac{1+q}{1-q}=\frac2{1-q}-1`$ under the integral of Lemma 4.2, this gives

```math
\frac1{1-a}=\frac12+\frac12\sum_{n\in\mathbb Z}a^{|n|}\ \le\ \frac{\chi}{H(0)}=\frac1{H(0)}\int\frac{1+q}{1-q}\,d\mu(q)\ \le\ \frac2{1-a}-1 . \tag{4.3}
```

So $`\chi/H(0)`$ determines $`1/(1-a)`$ up to a factor 2.

(b) By $`1-e^{-x}\ge x/(1+x)`$, $`1/(1-a)\le1+\xi`$. Hence

```math
\chi=\int\frac{1+q}{1-q}d\mu\le2\int\frac{1-q}{(1-q)^2}d\mu\le2(1+\xi)^2(H(0)-H(1))\le\frac{(1+\xi)^2}J. \tag{4.4}
```

This is the second part of (0.1).

(c) For $`q\lt 1`$, $`\sum_{n\in\mathbb Z}q^{|n|}=(1+q)/(1-q)\ge1/(1-q)`$ and $`\sum_{n\ge0}n^dq^n\le d!\sum_{n\ge0}\binom{n+d}dq^n=d!(1-q)^{-d-1}`$. So $`\sum_{n\in\mathbb Z}|n|^dH(n)\le2d!(1-a)^{-d}\chi`$, and with $`|x|=\max_i|x_i|`$ and the symmetry of the axes

```math
\sum_x|x|^dG(x)\le2d\,d!\,(1-a)^{-d}\chi. \tag{4.5}
```

(d) *The length $`\xi`$ is the usual one, for both models.* $`G(ne_1)\le H(n)`$ gives $`b:=\limsup G(ne_1)^{1/n}\le a\lt 1`$. The Messager and Miracle-Solé inequality $`G(x)\le G(|x|e_1)`$ (quoted in 2404.05700, Section 1, for Ising and phi^4) gives $`H(n)\le\sum_{y}G(\max(n,|y|)e_1)`$, and the number of $`y`$ with $`|y|\le k`$ is $`(2k+1)^{d-1}`$. Let $`b\lt b'\lt 1`$. For large $`n`$, $`G(ke_1)\le b'^k`$ for all $`k\ge n`$, so $`H(n)\le(2n+1)^{d-1}b'^n+\sum_{k\gt n}(2k+1)^{d-1}b'^k\le C(b')(2n+1)^{d-1}b'^n`$. So $`\lim H(n)^{1/n}\le b'`$ for every such $`b'`$, and $`a=b`$. The limit exists because $`G(ne_1)`$ is itself a moment sequence by the proof of Lemma 4.2. This remark is used only to identify $`\xi`$.

## 5. Theorem 4

**Lemma 5.1 (fourth cumulant).** Let $`u\lt u_c`$, $`R\ge1`$, $`1/(1-a)\le R`$, $`F\subset\Lambda`$ finite, $`Y=\sum_{x\in F}\varphi_x`$. Then in every finite $`\Lambda`$, $`-U_4^\Lambda(Y,Y,Y,Y)\le3(1+4d\,d!\,(5R)^d)\,|F|\,\chi^2`$.

*Proof.* By (G), $`\langle\varphi_1\varphi_2\varphi_3\varphi_4\rangle`$ is at least each of the three pairing products. So $`-U_4(x_1,\dots,x_4)`$ is at most the sum of any two of them. Let $`D`$ be the largest distance among the four points, in the norm $`|\cdot|`$, attained by the pair $`x,x'`$, and let $`y,y'`$ be the other two. The pairing $`\{xx',yy'\}`$ contains a pair at distance $`D`$. Since $`D\le|x-y|+|y-x'|`$, one of $`|x-y|,|x'-y|`$ is at least $`D/2`$. So one of the pairings $`\{xy,x'y'\}`$, $`\{x'y,xy'\}`$ contains a pair at distance at least $`D/2`$. We use $`\{xx',yy'\}`$ and this second pairing.

Hence $`-U_4^\Lambda(Y,Y,Y,Y)`$ is at most the sum over the three pairings and over all $`x_1,\dots,x_4\in F`$ of the product of the two factors $`G`$ (infinite volume, by (G)), restricted to quadruples for which that pairing contains a pair at distance at least $`D/2`$. For the pairing $`\{12,34\}`$ put $`z=x_2-x_1`$, $`z'=x_4-x_3`$, $`M=\max(|z|,|z'|)\ge D/2`$. Then $`|x_3-x_1|\le2M`$, which leaves at most $`(4M+1)^d\le1+5^dM^d`$ choices for $`x_3`$. So the sum is at most $`|F|\sum_{z,z'}G(z)G(z')(1+5^d|z|^d+5^d|z'|^d)=|F|(\chi^2+2\cdot5^d\chi\sum_z|z|^dG(z))`$. Use (4.5). The other pairings are the same after relabelling. $`\square`$

**Lemma 5.2 (growth in infinite volume).** Let $`u_0\lt u_1\lt u_c`$. Suppose that $`1/(1-a(u))\le R`$ and $`\chi(u)\le X`$ on $`[u_0,u_1]`$. Let $`F`$ be finite and $`\gamma=(3\kappa(1+4d\,d!(5R)^d))^{1/3}X^{4/3}(u_1-u_0)`$. Then $`\langle Y^2\rangle_{u_1}-\langle Y^2\rangle_{u_0}\le\gamma|F|`$ for $`Y=\sum_F\varphi_x`$ in infinite volume.

*Proof.* In a finite $`\Lambda\supset F`$, $`\sum_{x\in\Lambda}\langle\varphi_xY\rangle_\Lambda\le|F|\chi`$. Corollary 2.2 and Lemma 5.1 give $`\frac d{du}\langle Y^2\rangle_\Lambda\le(3\kappa(1+4d\,d!(5R)^d)|F|\chi^2)^{1/3}(|F|\chi)^{2/3}`$, which is at most $`\gamma|F|/(u_1-u_0)`$. Integrate over $`u`$ and let $`\Lambda\uparrow\mathbb Z^d`$. $`\square`$

*Proof of Theorem 4.* Fix $`u_0\lt u_c\lt \infty`$ and write $`\xi_0,\chi_0,H_0(0),a_0`$ for the values at $`u_0`$. Put

```math
\delta=\big(16\,\kappa\,A'_d\,(1+\xi_0)^d\chi_0\big)^{-1/3}.
```

**Claim:** $`u_c-u_0\ge\delta`$. This gives $`\kappa(u_c-u_0)^3\chi_0(1+\xi_0)^d\ge1/(16A'_d)=c_d`$, which is the first part of (0.1).

Suppose $`u_c\lt u_0+\delta`$. Let $`I`$ be the set of $`u_1\in[u_0,u_c)`$ with $`\chi(u_1)\le2\chi_0`$. Since $`\chi`$ is nondecreasing and continuous (Lemma 4.1), $`I`$ is an interval that contains $`u_0`$ and is closed in $`[u_0,u_c)`$. Let $`u_1\in I`$ and $`u\in[u_0,u_1]`$. Since $`H_u(0)\ge H_0(0)`$ by (G), (4.3) at $`u`$ and at $`u_0`$ gives

```math
\frac1{1-a(u)}\le\frac{\chi(u)}{H_u(0)}\le\frac{2\chi_0}{H_0(0)}\le\frac4{1-a_0}\le4(1+\xi_0)=:R. \tag{5.1}
```

So the correlation length cannot grow by more than a constant factor as long as $`\chi`$ does not double. Now $`3(1+4d\,d!(5R)^d)=3(1+4d\,d!\,20^d(1+\xi_0)^d)\le A'_d(1+\xi_0)^d`$. Lemma 5.2 with $`X=2\chi_0`$ holds with

```math
\gamma\le(\kappa A'_d(1+\xi_0)^d)^{1/3}(2\chi_0)^{4/3}(u_1-u_0)=(16\,\kappa A'_d(1+\xi_0)^d\chi_0)^{1/3}\chi_0(u_1-u_0)=\frac{u_1-u_0}\delta\,\chi_0\lt \chi_0 .
```

Take $`F`$ a box, divide by $`|F|`$ and let $`F\uparrow\mathbb Z^d`$. Then $`\langle Y^2\rangle/|F|\to\chi`$ and $`\chi(u_1)-\chi_0\le\gamma\lt \chi_0`$. So $`\chi(u_1)\lt 2\chi_0`$, and by continuity $`I`$ is also open in $`[u_0,u_c)`$. Hence $`I=[u_0,u_c)`$, and $`\chi\le2\chi_0`$ up to $`u_c`$ contradicts Lemma 4.1(b). This proves the claim. The second part of (0.1) is (4.4). (0.2) follows from the two parts, with $`J=\beta`$ and $`J=1`$. The statement on the liminf follows from (0.2), since $`\log(\beta_c/\beta)\sim(\beta_c-\beta)/\beta_c`$. $`\square`$

**Corollary 5.3 (d=3).** $`\liminf_{\beta\uparrow\beta_c}\log\xi/\log(1/(\beta_c-\beta))\ge3/5`$, and for every $`\lambda\gt 0`$, $`\liminf_{r\downarrow r_c(\lambda)}\log\xi/\log(1/(r-r_c))\ge3/5`$.

**Corollary 5.4 (d=3, Ising, with an accepted unrefereed input).** #8921, Theorem 2(a) and Corollary 1.1, states $`\chi\le32\max(1,\xi_2)^{2-\eta_0}`$ with the second-moment length $`\xi_2`$ and $`\eta_0=10^{-11}`$, and also $`\xi_2\le\xi`$ for the exponential length $`\xi`$ used here. So $`\chi\le32\max(1,\xi)^{2-\eta_0}`$. In (0.1) this gives $`\liminf\nu\ge3/(5-\eta_0)\gt 3/5`$.

**Corollary 5.5 (uniformity in the lattice spacing).** On $`\varepsilon\mathbb Z^d`$, $`d\ge2`$, let $`\phi`$ have the action

```math
\varepsilon^d\sum_x\Big[\tfrac12\sum_{i=1}^d\Big(\frac{\phi_{x+\varepsilon e_i}-\phi_x}\varepsilon\Big)^2+\tfrac12m^2\phi_x^2+\tfrac\lambda{24}\phi_x^4\Big],
```

with $`m^2\in\mathbb R`$ (it includes all counterterms). Let $`m_c^2(\varepsilon)`$ be its critical value, $`\chi_\varepsilon=\varepsilon^d\sum_x\langle\phi_0\phi_x\rangle`$, and $`\xi_\varepsilon`$ the correlation length in physical units. Then for every $`\varepsilon\gt 0`$, $`\lambda\gt 0`$ and $`m^2\gt m_c^2(\varepsilon)`$

```math
(m^2-m_c^2(\varepsilon))^3\,\chi_\varepsilon\,(\varepsilon+\xi_\varepsilon)^d\ge c_d\lambda,\quad\chi_\varepsilon\le(\varepsilon+\xi_\varepsilon)^2,\quad\varepsilon+\xi_\varepsilon\ge(c_d\lambda)^{\frac1{d+2}}(m^2-m_c^2(\varepsilon))^{-\frac3{d+2}} .
```

*Proof.* Put $`\varphi=\varepsilon^{(d-2)/2}\phi`$. The action becomes that of Section 0 with $`J=1`$, $`\lambda'=\lambda\varepsilon^{4-d}`$ and $`r=2d+\varepsilon^2m^2`$. So $`r-r_c=\varepsilon^2(m^2-m_c^2)`$, $`\chi=\varepsilon^{-2}\chi_\varepsilon`$ and $`\xi=\xi_\varepsilon/\varepsilon`$. Insert this in (0.1) and (0.2). The powers of $`\varepsilon`$ are $`6-2-d=4-d`$ on the left and $`4-d`$ on the right, and they cancel. $`\square`$

So the constants do not deteriorate as $`\varepsilon\to0`$. If along a sequence $`\varepsilon\to0`$ the quantities $`m^2-m_c^2(\varepsilon)`$, $`\chi_\varepsilon`$ and $`\xi_\varepsilon`$ converge, the limits satisfy the same inequalities with $`\varepsilon=0`$. We do not prove that they converge.

**Remark 5.6 (the weaker limsup form).** The bound $`\limsup\log\xi/\log(1/(u_c-u))\ge3/(d+2)`$ follows in a few lines from known facts. By the cubic inequality for $`\chi`$ (for Ising, Wang's (10.2)) and the classical bounds $`-u_4\le C\xi^d\chi^2`$ and $`\chi\le C\xi^2`$, $`\partial_u\chi\le C\xi^{d/3}\chi^{4/3}`$. Suppose $`\xi\le C(u_c-u)^{-s}`$ near $`u_c`$ with $`s\lt 3/d`$. Integrate $`\partial_u\chi^{-1/3}\ge-C(u_c-u)^{-sd/3}`$ up to $`u_c`$, where $`\chi^{-1/3}\to0`$. This gives $`\chi\ge c(u_c-u)^{sd-3}`$, and $`\chi\le C\xi^2`$ gives $`2s\ge3-sd`$. The new content of Theorem 4 is the pointwise form, which gives the liminf. It needs the values of $`\xi`$ and $`\chi`$ at one and the same $`u`$, and so a control of the growth of $`\xi`$. That control is (5.1), and it comes from the plane-sum bound of Theorem 3.

## 6. Theorem 5

For Ising, Lemma 6.1 is the first part of (9.1) in Wang's Theorem 9.1, and the proof of Theorem 5 is his Section 9.3. We give both, since the phi^4 case follows the same lines.

**Lemma 6.1.** On a finite graph $`\Lambda`$ with field $`h\gt 0`$ at every site let $`M=|\Lambda|^{-1}\sum_x\langle\varphi_x\rangle`$. Then $`(\partial_uM)^3\le-\kappa M^2\partial_h^2M`$.

*Proof.* *Ising.* Use Proposition 1.3 at $`a=h\mathbf 1`$ with $`f=1`$ and $`v_z=v`$. Since $`Z^{-2}\partial_{a_w}C_z=2m_w\mathrm{Cov}(s_z,Y)+U_3(s_z,s_w,Y)`$ and $`K`$ is symmetric,

```math
Z^{-2}\sum_zB_z=h\,\mathrm{Var}(Y)+\tfrac12\sum_{z,w}K_{zw}\mathrm{Cov}(s_zs_w,Y)=|\Lambda|(h\,\partial_hM+\partial_uM).
```

Here $`\mathrm{Cov}(s_zs_w,Y)=U_3(s_z,s_w,Y)+m_z\mathrm{Cov}(s_w,Y)+m_w\mathrm{Cov}(s_z,Y)`$. So $`-\frac12\partial_h^2M-3v^2\Theta+2v^3M\ge0`$ with $`\Theta=h\partial_hM+\partial_uM`$. Both terms of $`\Theta`$ are nonnegative by (G), and $`M\gt 0`$. With $`v=\Theta/M`$ we get $`\Theta^3\le-\frac12M^2\partial_h^2M`$, and $`\partial_uM\le\Theta`$.

*phi^4.* Apply Proposition 1.3 to the blocks of Lemma 2.1 with $`Y=\sum_x\varphi_x`$, so $`f=c`$, field $`hc`$ on each spin, and $`v`$ constant. As before, $`Z^{-2}\sum_jB_j=h\mathrm{Var}(Y)+\sum_{\{x,y\}}J_{xy}\mathrm{Cov}(\varphi_x\varphi_y,Y)+\frac K{2c^2}\sum_x\mathrm{Cov}(\varphi_x^2,Y)=s^{-2}N^{1/2}(E+o(1))`$ with $`E=\frac12\sum_x\mathrm{Cov}(\varphi_x^2,Y)=\partial_u\langle Y\rangle`$, and $`\sum_j\langle s_j\rangle=\langle Y\rangle/c`$. The best $`v`$ gives $`-\frac12U_3(Y,Y,Y)\ge(Z^{-2}\sum B_j)^3c^2/\langle Y\rangle^2\to s^{-4}E^3/\langle Y\rangle^2=\frac\lambda2E^3/\langle Y\rangle^2`$. Divide by $`|\Lambda|`$. $`\square`$

**Lemma 6.2.** In the setting of Lemma 6.1, $`-\partial_h^2M\le\frac98\,M/h^2`$.

*Proof.* *Ising, with field $`hc`$ at every site, $`c\gt 0`$.* $`Z(h)`$ is a finite sum of exponentials in $`h`$, so it is entire of order 1. It is even, $`Z(0)\gt 0`$, and by (LY) and evenness all its zeros are $`\pm i\theta_k`$ with $`\theta_k\gt 0`$. Hadamard's theorem gives $`Z(h)=Z(0)\prod_k(1+h^2/\theta_k^2)`$ with $`\sum\theta_k^{-2}\lt \infty`$. The linear exponential factor is absent by evenness. So $`\partial_h\log Z=\sum_k2h/(h^2+\theta_k^2)`$. For $`g=h/(h^2+\theta^2)`$ and $`\omega=h^2/(h^2+\theta^2)\in(0,1)`$, $`-h^2g''/g=6\omega-8\omega^2=\frac98-8(\omega-\frac38)^2\le\frac98`$. Sum over $`k`$. *phi^4.* $`M`$ and $`\partial_h^2M`$ are combinations of moments of $`\varphi`$. Apply the Ising case to the blocks of Lemma 2.1, where $`\partial_h\log Z=\langle\sum\varphi_x\rangle`$, and let $`N\to\infty`$. $`\square`$

*Proof of Theorem 5.* On a finite box, Lemmas 6.1 and 6.2 give $`(\partial_uM)^3\le\frac98\kappa M^3/h^2`$, so $`\partial_u\log M\le(9\kappa/8)^{1/3}h^{-2/3}`$. Integrate from $`u`$ to $`u+t`$. As $`\Lambda\uparrow\mathbb Z^d`$ the pressure converges to a convex function $`p(u,h)`$, and $`M=\partial_hp_\Lambda`$ is concave in $`h\gt 0`$ (Proposition 1.3 with $`v=0`$ and Lemma 2.1). So $`M\to\partial_hp=m(u,h)`$ for each $`h\gt 0`$. This gives the first inequality. In the second take $`h=(9\kappa/8)^{1/2}t^{3/2}`$, for which the exponent is 1, and use $`m_+(u+t)\le m(u+t,h)`$. $`\square`$

**Remark 6.3 (without the Lee-Yang theorem).** A weaker constant follows from concavity alone. Let $`\bar M(u)=h_0^{-1}\int_{h_0}^{2h_0}M(u,h)dh`$. $`M`$ is nonnegative, nondecreasing and concave in $`h\ge0`$ with $`M(u,0)=0`$, so $`M(2h_0)\le2M(h_0)`$ and $`\partial_hM(h_0)\le M(h_0)/h_0`$. By Jensen's inequality and Lemma 6.1

```math
(\partial_u\bar M)^3\le\frac1{h_0}\int_{h_0}^{2h_0}\kappa M^2(-\partial_h^2M)dh\le\frac{\kappa}{h_0}M(2h_0)^2\,\partial_hM(h_0)\le\frac{4\kappa M(h_0)^3}{h_0^2}\le\frac{4\kappa\bar M^3}{h_0^2}.
```

Integration with $`h_0=2\sqrt\kappa\,t^{3/2}`$ gives $`M(u+t,h_0)\le\bar M(u+t)\le e\bar M(u)\le e\,M(u,2h_0)`$, and so $`m_+(u+t)\le e\,m(u,4\sqrt\kappa\,t^{3/2})`$.

**Corollary 6.4 (d=3, Ising, with an accepted unrefereed input).** #8921, Theorem 2(b) and Corollary 1.1, states $`m(\beta_c,h)\le10^6h^{(1+\eta_0)/(5-\eta_0)}`$ for $`0\lt h\le1`$, with $`\eta_0=10^{-11}`$. Theorem 5 gives $`m_+(\beta)\le C(\beta-\beta_c)^{3(1+\eta_0)/(2(5-\eta_0))}`$ for $`\beta\gt \beta_c`$ close to $`\beta_c`$. The exponent is larger than $`3/10`$. For Ising, Theorem 5 is Wang's (9.6), so this corollary combines two known results. Without #8921, and with an unrefereed proof, Demin (Zenodo 25154316) has $`m_+(\beta_c+t)\le C_\gamma t^\gamma`$ for every $`\gamma\lt 1/176257`$ in $`d=3`$. That exponent is much smaller, and it does not need the isotherm of #8921.

## 7. What is new, and what stays open

**Known before.** Theorem 1 is the local form (D2) in #10056 of Wang's Theorem 9.1. The deletion lemma, the remainder $`(q-v)^2(q+2v)`$ and the zero-field form of the inequality for $`\chi`$ on the lattice are in Wang's paper (Sections 9.1 and 9.2, and (10.2)). Lemma 6.1 for Ising is the first part of his (9.1). Theorem 5 for Ising is his (9.6), and Corollary 6.4 is (9.6) together with the critical isotherm of #8921. His paper has no bound on the correlation length. Theorem 3 for Ising is Xu's for $`n=m`$ (Zenodo 25594436) and (W1) of #10056 for all $`n,m`$, and Lemma 3.1 for Ising is (F4) there, credited to Huang. For the exponents, if they exist, $`\gamma+d\nu\ge3`$ follows in two lines from the cubic inequality, which gives $`\Delta_4\ge3/2`$, and from the relation $`2\Delta_4\le d\nu+\gamma`$ of Schrader (Phys. Rev. B 14, 172, 1976). #10056 (thermal.md, (D1)) states $`\nu\ge3/(6-p)\gt 3/5`$ and a magnetization exponent above $`3/10`$ for $`d=3`$ Ising. With its $`p\gt 1.029`$ the number is about $`0.6035`$, which is larger than $`3/5`$. That derivation works at criticality and uses the existence of the exponents, which rests there on a large unrefereed archive. Pointwise near-critical bounds of a different kind are in Yates (Zenodo 25517958). Classical is $`\nu\ge\frac12`$, from $`\gamma\ge1`$ and $`\gamma\le2\nu`$. #8921 (accepted, unrefereed) has $`\nu\ge1/(2-10^{-11})`$ without assuming that $`\nu`$ exists. In $`d\ge4`$ the value $`\nu=1/2`$ is known for both models (2404.05700), so Theorem 4 gives nothing new for the exponent there. In $`d=2`$ Ising has $`\nu=1`$.

**New.** Theorem 2 with the optimal constant. Theorem 4 for every temperature below criticality, for all $`d\ge2`$, with explicit constants and without critical input, and for phi^4 at every coupling. The unconditional limsup form is a short consequence of known facts (Remark 5.6), and the liminf form is not. The use of (4.3) in (5.1) replaces a longer argument in an earlier version and was suggested by an independent review. The proof of $`\chi\le(1+\xi)^2/J`$ from one shift of the transfer matrix. Theorem 3 and Lemma 3.1 for phi^4, and an infinite-volume proof of Theorem 3 without tori. Corollary 5.5. Lemma 4.0 is included for completeness, without a claim of novelty. Theorem 5 for phi^4, and the proof in Remark 6.3 that does not use the Lee-Yang theorem.

**Open.** Only the Ising statements concern the model of block B1. Lattice phi^4 is a different model. For phi^4 the approach to criticality is in the mass parameter $`r`$ at fixed $`\lambda`$. Other paths to the critical line are not treated. Block B1 of PC-10886 asks for the existence of $`\eta`$, $`\nu`$ and the magnetization exponent as limits. That is not proved here. The value $`3/5`$ is below the expected $`0.630`$. In the exponent inequality $`d\nu+\gamma\ge3`$ behind (0.1) and in $`\gamma\le2\nu`$ nothing is lost in $`d=4`$ up to logarithms. In $`d=3`$ the first has a gap of about $`0.13`$ if the accepted numerical values are used.
