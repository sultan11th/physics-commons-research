# A universal lower bound of order 1/ln k for hard partitions

## 0. Statement

Let $`G=(V,E,w)`$ be a finite connected graph with weights $`w_e\gt 0`$, $`|V|=n`$, Laplacian $`L`$ with eigenvalues $`0=\lambda_1\lt \lambda_2\le\dots\le\lambda_n`$, and $`M=L^+`$. For a partition $`\mathcal P`$ of $`V`$ into $`k`$ nonempty cells let $`P`$ be the matrix with rows $`b_C=|C|^{-1/2}1_C`$. Let

```math
\rho(G,k)=\max_{\mathcal P}\Bigl(\mathrm{pdet}(PMP^T)\prod_{j=2}^k\lambda_j\Bigr)^{1/(k-1)},\qquad R(k)=\inf_{n\ge 2k}\inf_G\rho(G,k).
```

**Theorem.** Put $`c=2^{-6000000}`$. For every $`k\ge2`$, every $`n\ge 2k`$ and every connected graph $`G`$ on $`n`$ vertices with positive weights, $`\rho(G,k)\ge c/\ln k`$.

So the answer to the question is Yes. No bound on degrees or on weight ratios is used. With the upper bound $`R(k)\lt 13/\ln k`$ of the problem statement (hypercube $`Q_{k-1}`$ and Bonami-Beckner), $`R(k)=\Theta(1/\ln k)`$. The constant is explicit and was not optimized.

**Plan.** Choose $`m=4096k`$ modes and $`\Lambda=\lambda_m`$. Section 2 finds $`k`$ disjoint sets that work at the single scale $`\Lambda`$ and lose a factor $`\ln k`$. Sections 3 and 4 find one partition into $`O(m)`$ cells that captures the modes far below $`\Lambda`$ at every dyadic scale with total error $`O(m)`$ and no loss in $`\ln k`$. Section 5 counts eigenvalues for the union of the two families. Section 1 contains the lemma that turns the two overlapping families into one honest partition at the cost of a factor 2 per mode.

**Notation.** $`u_1,\dots,u_n`$ are orthonormal eigenvectors, $`u_1=n^{-1/2}1`$. For $`f:V\to H`$ with values in a Euclidean space, $`\mathcal E(f)=\sum_{\{x,y\}\in E}w_{xy}|f(x)-f(y)|^2`$, which is $`\sum_i\langle f_i,Lf_i\rangle`$ over coordinates. $`\|f\|^2=\sum_x|f(x)|^2`$. For $`m\le n`$, $`\Pi=\sum_{j\le m}u_ju_j^T`$, $`F(x)=(u_1(x),\dots,u_m(x))`$ and $`a(x)=|F(x)|^2=\Pi(x,x)`$. Three facts are used all the time.

* (N1) $`\sum_xa(x)=m`$, $`\sum_y\Pi(x,y)^2=a(x)`$ and $`\sum_{x,y}\Pi(x,y)^2=m`$.
* (N2) Isotropy. If $`F'`$ consists of some of the coordinates of $`F`$, then $`\sum_x\langle F'(x),v\rangle^2=|v|^2`$ for each vector $`v`$.
* (N3) $`\Lambda(I-\Pi)\le L`$ with $`\Lambda=\lambda_m`$, because every mode $`j\gt m`$ has $`\lambda_j\ge\Lambda`$. So $`\mathrm{tr}\,K-\mathrm{tr}(K\Pi)\le\mathrm{tr}(KL)/\Lambda`$ for every positive semidefinite $`K`$.

The letter $`c`$ is the constant of the theorem, and $`c_s`$ in Section 4 is a separate width parameter. The eigenvectors are $`u_j`$. The functions of a star map in Sections 3 and 4 are $`\omega_i`$. The cosines in Section 2 are $`\xi`$.

The first coordinate of $`F`$ and of each $`F'`$ used below is $`u_1`$, so these vectors are never zero.

## 1. Three linear algebra lemmas

**Lemma 1 (principal minor).** For a partition into $`k`$ cells and any cell $`C`$, $`\mathrm{pdet}(PMP^T)=\det(W_C)\,n/|C|\ge\det(W_C)`$, where $`W_C`$ is $`PMP^T`$ without the row and column of $`C`$.

*Proof.* The kernel of $`PMP^T`$ is spanned by the unit vector $`v`$ with $`v_C=(|C|/n)^{1/2}`$, because $`P^Tv=n^{-1/2}1`$ spans $`\ker M`$. For a positive semidefinite matrix of corank 1 the adjugate is $`\mathrm{pdet}\cdot vv^T`$. The diagonal entry at $`C`$ gives $`\det W_C=\mathrm{pdet}\cdot|C|/n`$. ∎

**Lemma 2 (rounding of fractional partitions).** Let $`p_1,\dots,p_q:V\to[0,\infty)`$ with $`\sum_ip_i(x)\le1`$ for all $`x`$ and $`D:=\det(\langle p_i,Mp_j\rangle)_{i,j\le q}\gt 0`$. Then there are nonempty pairwise disjoint sets $`A_1,\dots,A_q`$ with

```math
\frac{\det(\langle1_{A_i},M1_{A_j}\rangle)}{\prod_i|A_i|}\ \ge\ \frac{D}{\prod_i\sum_xp_i(x)} .
```

*Proof.* Independently for each $`x`$ put $`x`$ into $`A_i`$ with probability $`p_i(x)`$ and into no set with the remaining probability. The sets are disjoint. Write $`M=\sum_l\nu_lw_lw_l^T`$ with $`\nu_l\ge0`$. By Cauchy-Binet

```math
X:=\det(\langle1_{A_i},M1_{A_j}\rangle)=\sum_{|\mathcal T|=q}\Bigl(\prod_{l\in\mathcal T}\nu_l\Bigr)\det(\langle1_{A_i},w_l\rangle)_{i\le q,l\in\mathcal T}^2 .
```

Here $`\det(\langle1_{A_i},w_l\rangle)=\sum_{x_1,\dots,x_q}\prod_i1[x_i\in A_i]\det(w_l(x_i))_{i,l}`$. Terms with two equal $`x_i`$ vanish, since two rows agree. For distinct $`x_i`$ the events are independent. So the expectation is $`\sum\prod_ip_i(x_i)\det(w_l(x_i))=\det(\langle p_i,w_l\rangle)`$. With $`\mathbb EY^2\ge(\mathbb EY)^2`$ for each $`\mathcal T`$ and Cauchy-Binet again, $`\mathbb EX\ge D`$. Next $`Y:=\prod_i|A_i|=\sum_{x_1,\dots,x_q}\prod_i1[x_i\in A_i]`$. Terms with $`x_i=x_j`$, $`i\ne j`$, are zero because the sets are disjoint. So $`\mathbb EY=\sum_{\text{distinct}}\prod_ip_i(x_i)\le\prod_i\sum_xp_i(x)=:Z`$. Hence $`\mathbb E[X-(D/Z)Y]\ge0`$. If some set is empty then $`X=Y=0`$. Since $`\mathbb EX\gt 0`$, some outcome with $`Y\gt 0`$ has $`X\ge(D/Z)Y`$. ∎

*Remark (origin of the technique).* Rounding a fractional solution at random and evaluating the expected determinant with Cauchy-Binet, where repeated picks vanish, is a standard tool in determinant maximization. See Nikolov (arXiv:1412.0036, Lemma 9) for independent sampling, and Madan, Nikolov, Singh and Tantipongpipat (arXiv:2004.07886) for matroid constraints and an account of earlier rounding algorithms. Lemma 2 adapts this tool to disjoint vertex sets, normalized by their sizes. I did not find it stated in this form.

**Lemma 3 (selection and merger).** Let $`\mathcal A`$ be a family of $`K`$ nonempty subsets of $`V`$ that is the union of two families of pairwise disjoint sets. Let $`S=\sum_{A\in\mathcal A}b_Ab_A^T`$ and let $`\mu_1\ge\mu_2\ge\dots`$ be the eigenvalues of $`M^{1/2}SM^{1/2}`$. If $`\mu_{k-1}\gt 0`$, there is a partition of $`V`$ into $`k`$ nonempty cells with

```math
\mathrm{pdet}(PMP^T)\ \ge\ 2^{-(k-1)}\binom K{k-1}^{-1}\prod_{i=1}^{k-1}\mu_i .
```

*Proof.* The nonzero $`\mu_i`$ are the nonzero eigenvalues of the Gram matrix $`\Gamma=(\langle b_A,Mb_{A'}\rangle)`$. The sum of the $`(k-1)`$-minors of $`\Gamma`$ is the elementary symmetric polynomial $`e_{k-1}(\mu)\ge\prod_{i\lt k}\mu_i`$. So there are $`E_1,\dots,E_{k-1}\in\mathcal A`$ with $`\det(\langle b_{E_i},Mb_{E_j}\rangle)\ge\binom K{k-1}^{-1}\prod_{i\lt k}\mu_i\gt 0`$. Each vertex lies in at most two of them. Apply Lemma 2 to $`p_i=\frac12 1_{E_i}`$. The right side there is $`2^{-(k-1)}\det(\langle b_{E_i},Mb_{E_j}\rangle)`$. We get disjoint sets $`A_1,\dots,A_{k-1}`$. Their union is not $`V`$, since otherwise $`\sum_i|A_i|^{1/2}b_{A_i}=1\in\ker M`$ and the determinant would vanish. Take the rest of $`V`$ as the last cell and use Lemma 1. ∎

## 2. One scale: k disjoint sets with loss ln k

**Proposition A.** Let $`k\ge2`$, $`m=4096k\le n`$, $`\Lambda=\lambda_m`$. There are disjoint nonempty sets $`A_1,\dots,A_k`$ such that the compression of $`M`$ to $`\mathrm{span}(1_{A_1},\dots,1_{A_k})`$ has at least $`k-1`$ eigenvalues $`\ge1/(62400\Lambda\ln k)`$.

*Step 1, tail moments.* Let $`g\sim N(0,1)`$ with density $`\varphi`$, let $`\tau`$ be defined by $`\mathbb P(g\gt \tau)=\kappa:=1/m`$. Since $`m\ge8192`$ and $`\mathbb P(g\gt 3.66)\gt 1/8192`$, we have $`\tau\gt 3.66`$. Since $`\mathbb P(g\gt \tau)\le e^{-\tau^2/2}`$, $`\tau^2\le2\ln m`$. We have $`\mathbb E(g-\tau)_+^q=\varphi(\tau)\int_0^\infty t^qe^{-\tau t-t^2/2}dt`$ and $`\varphi(\tau)\tau/(\tau^2+1)\le\kappa\le\varphi(\tau)/\tau`$. So for $`q\gt 0`$

```math
\mathbb E(g-\tau)_+^q\le(1+\tau^{-2})\Gamma(q+1)\,\kappa\,\tau^{-q},\qquad \mathbb E(g-\tau)_+^2\ge\varphi(\tau)\Bigl(\frac2{\tau^3}-\frac{12}{\tau^5}\Bigr)\ge\frac{\kappa}{\tau^2}\Bigl(2-\frac{12}{\tau^2}\Bigr).\tag{2.1}
```

The lower bound uses $`e^{-t^2/2}\ge1-t^2/2`$.

*Step 2, gap functions.* Let $`g_1,\dots,g_m`$ be independent standard Gaussian vectors in $`\mathbb R^m`$. For $`z\in\mathbb R^m`$ put

```math
f_i(z)=\bigl(\langle g_i,z\rangle-\max(\tau|z|,\max_{j\ne i}\langle g_j,z\rangle)\bigr)_+ .
```

For each $`z`$ at most one $`f_i(z)`$ is positive. Put $`\phi_i=f_i\circ F`$. The $`\phi_i`$ have disjoint supports.

*Energy.* We show $`\mathbb E\sum_i|f_i(F(x))-f_i(F(y))|^2\le2|F(x)-F(y)|^2`$. Let $`e=F(y)-F(x)`$ and $`z(t)=F(x)+te`$. The first coordinate of $`z(t)`$ is $`n^{-1/2}`$, so $`z(t)\ne0`$. The functions $`f_i(z(t))`$ are Lipschitz in $`t`$, so $`|f_i(F(y))-f_i(F(x))|^2\le\int_0^1|\frac d{dt}f_i(z(t))|^2dt`$. By Fubini it is enough to bound $`\mathbb E\sum_i|\frac d{dt}f_i(z(t))|^2`$ for fixed $`t`$, where the maximum is almost surely attained once. Write $`\hat z=z/|z|`$, $`e=\alpha\hat z+e^\perp`$, $`X_i=\langle g_i,\hat z\rangle`$ and $`G_i=\langle g_i,e^\perp\rangle`$. The $`X_i`$ are $`N(0,1)`$, the $`G_i`$ are $`N(0,|e^\perp|^2)`$, and all are independent. If $`f_i(z)\gt 0`$ then $`X_i\gt \tau`$ and the derivative is $`\alpha(X_i-\tau)+G_i`$, or it is $`\alpha(X_i-X_j)+G_i-G_j`$ for some $`j`$ with $`X_i\gt X_j\gt \tau`$. The first case contributes at most $`m[\alpha^2\mathbb E(g-\tau)_+^2+\kappa|e^\perp|^2]`$. The second contributes at most $`m^2\kappa\,\alpha^2\mathbb E(g-\tau)_+^2+m^2\frac{\kappa^2}2\,2|e^\perp|^2`$, where $`(X_i-X_j)^2\le(X_i-\tau)^2`$ and $`\sum_{i\ne j}\mathbb P(X_i\gt X_j\gt \tau)\le m^2\kappa^2/2`$ were used. By (2.1) and $`m\kappa=1`$ the sum is at most $`\alpha^2\cdot4(1+\tau^{-2})\tau^{-2}+2|e^\perp|^2\le2|e|^2`$. Summing over edges,

```math
\mathbb E\sum_i\mathcal E(\phi_i)\le2\mathcal E(F)=2\sum_{j\le m}\lambda_j\le2m\Lambda .\tag{2.2}
```

*Mass.* If $`X_i\gt \tau`$ and all other $`X_j\le\tau`$ then $`f_i(z)=|z|(X_i-\tau)`$. So $`\mathbb E\sum_if_i(z)^2\ge|z|^2m\,\mathbb E(g-\tau)_+^2(1-1/m)^{m-1}\ge0.40|z|^2/\tau^2`$, by (2.1), $`\tau\gt 3.66`$ and $`(1-1/m)^{m-1}\ge1/e`$. With (N1), $`\mathbb E\sum_i\|\phi_i\|^2\ge0.40\,m/\tau^2`$.

*Fourth moment.* Let $`\xi=\xi(x,y)`$ be the cosine of the angle between $`F(x)`$ and $`F(y)`$. Since $`f_i(z)\le|z|(X_i-\tau)_+`$,

```math
\mathbb E\sum_i\phi_i(x)^2\phi_i(y)^2\le a(x)a(y)J(\xi),\qquad J(\xi)=m\,\mathbb E(X-\tau)_+^2(Y-\tau)_+^2,
```

with standard Gaussians $`X,Y`$ of correlation $`\xi`$. We claim $`J(\xi)\le\tau^{-4}(308/m+167\xi^2)`$.
If $`|\xi|\gt 1/2`$, Cauchy-Schwarz and (2.1) give $`J\le m\mathbb E(g-\tau)_+^4\le24(1+\tau^{-2})\tau^{-4}\le167\xi^2\tau^{-4}`$.
If $`|\xi|\le1/2`$, Gaussian hypercontractivity (Nelson) in its two-function form gives $`\mathbb Ef(X)h(Y)\le\|f\|_p\|h\|_p`$ with $`p=1+|\xi|`$. For $`\xi=0`$ this is independence. For $`\xi\ne0`$ it follows from Hölder and $`\|P_tf\|_{p'}\le\|f\|_p`$ with $`e^{-t}=|\xi|`$, $`p'=p/(p-1)`$, because $`(p-1)/(p'-1)=\xi^2`$. A negative $`\xi`$ is reduced to a positive one by replacing $`h`$ with $`h(-\cdot)`$. Take $`f=h=(\cdot-\tau)_+^2`$. As $`2p\in[2,3]`$ and $`\Gamma(2p+1)\le6`$ on this range, $`\|f\|_p^2\le(6(1+\tau^{-2})\kappa)^{2/p}\tau^{-4}\le(6(1+\tau^{-2}))^2\kappa^{2/p}\tau^{-4}`$. Now $`m\kappa^{2/p}=m^{-(1-|\xi|)/(1+|\xi|)}\le m^{-1+2|\xi|}`$. Let $`\ell=\ln m`$. If $`|\xi|\le1/\ell`$ then $`m^{-1+2|\xi|}\le e^2/m`$. On $`[1/\ell,1/2]`$ the function $`e^{2|\xi|\ell-\ell}/\xi^2`$ is nondecreasing and equals 4 at $`1/2`$, so $`m^{-1+2|\xi|}\le4\xi^2`$. Since $`(6(1+\tau^{-2}))^2e^2\lt 308`$ and $`4(6(1+\tau^{-2}))^2\lt 167`$, the claim holds.
By (N1), with $`a(x)a(y)\xi^2=\Pi(x,y)^2`$, and $`\sum_{x,y}a(x)a(y)=m^2`$,

```math
\mathbb E\sum_i\|\phi_i\|^4=\mathbb E\sum_i\sum_{x,y}\phi_i(x)^2\phi_i(y)^2\le475\,m/\tau^4 .\tag{2.3}
```

*Step 3, many good functions.* Put $`n_i=\tau^2\|\phi_i\|^2`$ and $`B_i=n_i-\frac{n_i^2}{2500}-\frac{\mathcal E(\phi_i)}{100\Lambda}`$. Then $`\mathbb E\sum_iB_i\ge(0.40-0.19-0.02)m=0.19m`$. Fix an outcome with $`\sum_iB_i\ge0.19m`$. Always $`B_i\le625`$. So at least $`0.19\cdot4096k/625\gt k`$ indices have $`B_i\gt 0`$, and for these $`\mathcal E(\phi_i)\le R\|\phi_i\|^2`$ with $`R=100\tau^2\Lambda\le200\Lambda(\ln4096+\ln k)\le2600\Lambda\ln k`$, because $`\ln4096=12\ln2`$. Keep $`k`$ of them.

*Step 4, level sets (Maz'ya truncation).* Let $`f=\phi_i`$ be one of them. For $`l\in\mathbb Z`$ let $`f_l=\min((f-2^l)_+,2^l)`$ and $`A^l=\{f\ge2^{l+1}\}`$. For each edge $`\sum_l|\Delta f_l|^2\le(\sum_l|\Delta f_l|)^2=|\Delta f|^2`$, so $`\sum_l\mathcal E(f_l)\le\mathcal E(f)`$. If $`2^{l_0+1}\le f(x)\lt 2^{l_0+2}`$ then $`\sum_{l:\,x\in A^l}4^l=\frac43\cdot4^{l_0}\ge f(x)^2/12`$. So $`\sum_l\mathcal E(f_l)\le12R\sum_l4^l|A^l|`$. Hence some $`l`$ with $`A^l\ne\emptyset`$ has $`\mathcal E(f_l)\le12R4^l|A^l|`$. Put $`A_i=A^l`$ and $`h_i=2^{-l}f_l`$. Then $`h_i=1`$ on $`A_i`$, $`h_i`$ is supported in the support of $`\phi_i`$, and $`\mathcal E(h_i)\le12R|A_i|`$.

*Step 5, eigenvalues.* Let $`b=\sum_it_ib_{A_i}`$ with $`b\perp1`$. These $`b`$ form a space of dimension at least $`k-1`$. Put $`h=\sum_it_i|A_i|^{-1/2}h_i`$. The supports are disjoint, so $`\langle b,h\rangle=\sum_it_i^2=\|b\|^2`$. At each edge at most two of the $`h_i`$ are nonzero at an endpoint, so $`\mathcal E(h)\le2\sum_it_i^2\mathcal E(h_i)/|A_i|\le24R\|b\|^2`$. As $`b\perp1`$, Cauchy-Schwarz gives $`\langle b,h\rangle^2\le\langle b,Mb\rangle\mathcal E(h)`$. So $`\langle b,Mb\rangle\ge\|b\|^2/(24R)`$, and $`24\cdot2600=62400`$. The min-max principle finishes the proof. ∎

## 3. Star maps: every scale separately, without ln k

Fix $`m\le n`$, $`\Lambda=\lambda_m\gt 0`$. For $`s\ge1`$ let $`F_s(x)`$ consist of the coordinates $`u_j(x)`$ with $`j\le m`$, $`\lambda_j\le2^{-s}\Lambda`$. Let $`N_s`$ be their number and $`a_s=|F_s|^2\le a`$. Then $`\mathcal E(F_s)\le2^{-s}\Lambda N_s`$.

Put $`q=s+1`$, $`\theta=\frac1q`$, $`\gamma=\frac1{q^2}`$, $`\varepsilon=\frac1{2q^4}`$, $`T=\lceil\ln(4q^4)/\ln(1+q^{-2})\rceil`$, $`\varrho=\frac\theta2`$, $`\varrho'=\frac\theta{4T}`$, $`\sigma=\frac{\ln(1/\varepsilon)}{2\varrho^2}`$.

**Lemma 4 (star map).** Let $`s\ge1`$ with $`N_s\ge2`$. There are nonnegative functions $`\omega_1,\dots,\omega_r`$ on $`V`$ with pairwise disjoint supports and unit vectors $`e_1,\dots,e_r`$ such that
1. $`\sum_i\mathcal E(\omega_i)\le2(1+2/\varrho')^2\,2^{-s}\Lambda m`$,
2. $`\sum_x|F_s(x)-\sum_i\omega_i(x)e_i|^2\le\Bigl(\frac3{q^2}+(1+\frac1{\varrho'}+\sqrt{2\sigma})^22^{-s}\Bigr)m`$.

*Proof.* Write $`F,N,a_s`$ for $`F_s,N_s,|F_s|^2`$ and $`\hat F=F/|F|`$. Define the pseudometric (two vertices with the same $`F(x)`$ have distance 0, which is harmless below)

```math
\delta(x,y)=\bigl((\ln|F(x)|-\ln|F(y)|)^2+|\hat F(x)-\hat F(y)|^2\bigr)^{1/2}.
```

*(a) Comparison.* $`\min(|F(x)|,|F(y)|)\,\delta(x,y)\le|F(x)-F(y)|`$. Indeed $`|F(x)-F(y)|^2=(|F(x)|-|F(y)|)^2+|F(x)||F(y)||\hat F(x)-\hat F(y)|^2`$, and $`||F(x)|-|F(y)||\ge\min\cdot|\ln(|F(x)|/|F(y)|)|`$.

*(b) Small balls have small mass.* For $`U\subset V`$ let $`\nu(U)=\sum_{x\in U}a_s(x)`$. If $`\delta(x,y)\le\frac12`$ for all $`x\in U`$, then $`\langle\hat F(x),\hat F(y)\rangle\ge\frac78`$, and (N2) with $`v=\hat F(y)`$ gives $`\nu(U)\le\frac{64}{49}\lt 2`$. Also $`\nu(V)=N`$.

*(c) Carving.* $`B(y,r)`$ is the closed $`\delta`$-ball. Start with $`V_1=V`$, $`C_1=\emptyset`$. Given $`V_i=V\setminus C_i`$, stop if $`\nu(B(y,\varrho)\cap V_i)\lt \varepsilon`$ for all $`y\in V_i`$. Otherwise pick $`y_i\in V_i`$ that violates this. Let $`g(t)=\nu(B(y_i,\varrho+2t\varrho')\cap V_i)`$, $`0\le t\le T`$. All radii are at most $`\varrho+2T\varrho'=\theta\le\frac12`$. There is $`t\lt T`$ with $`g(t+1)\le(1+\gamma)g(t)`$, since otherwise $`g(T)\gt (1+\gamma)^T\varepsilon\ge2`$, against (b). With this $`t`$ put $`o_i=\varrho+(2t+1)\varrho'`$, $`C_{i+1}=C_i\cup B(y_i,o_i)`$. Call the points of $`V_i`$ with $`o_i-\varrho'\lt \delta(x,y_i)\le o_i+\varrho'`$ the *layer* of step $`i`$. Its mass is at most $`\gamma g(t)\le\gamma\,\nu(B(y_i,o_i)\cap V_i)`$. The sets $`B(y_i,o_i)\cap V_i`$ are disjoint, so all layers together have mass at most $`\gamma N`$. The process stops, because $`y_i`$ is removed in step $`i`$. Let $`C`$ be the final $`C_i`$ and $`Z=V\setminus C`$.

Define $`\omega_i=|F|\,\chi_i`$ with $`\chi_i(x)=\min\bigl(1,\frac{(o_i-\delta(x,y_i))_+}{\varrho'}\bigr)\min\bigl(1,\frac{\delta(x,C_i)}{\varrho'}\bigr)`$, where the second factor is 1 if $`C_i=\emptyset`$. The support of $`\omega_i`$ lies in $`B(y_i,o_i)\cap V_i`$. So the supports are disjoint. Put $`e_i=\hat F(y_i)`$.

*(d) Energy.* $`\chi_i`$ takes values in $`[0,1]`$ and is $`2/\varrho'`$-Lipschitz for $`\delta`$. For an edge with $`|F(y)|\le|F(x)|`$, (a) gives $`|\omega_i(x)-\omega_i(y)|\le\chi_i(x)\bigl||F(x)|-|F(y)|\bigr|+|F(y)||\chi_i(x)-\chi_i(y)|\le(1+2/\varrho')|F(x)-F(y)|`$. At most two $`\omega_i`$ are nonzero at an endpoint of the edge. Summing over edges and using $`\mathcal E(F)\le2^{-s}\Lambda N`$, $`N\le m`$, we get item 1.

*(e) Who is served.* Let $`x\in B(y_i,o_i)\cap V_i`$. If $`\chi_i(x)\lt 1`$, then $`x`$ is in the layer of step $`i`$, or $`\delta(x,C_i)\lt \varrho'`$. In the second case $`\delta(x,y_l)\lt o_l+\varrho'`$ for some $`l\lt i`$. As $`x\in V_i`$, we have $`x\in V_l`$ and $`\delta(x,y_l)\gt o_l`$, so $`x`$ is in the layer of step $`l`$. In the same way a point $`x\in Z`$ with $`\delta(x,C)\lt \varrho'`$ is in a layer. So each $`x`$ satisfies $`\chi_i(x)=1`$ for some $`i`$, or lies in a layer, or lies in $`Z'=\{x\in Z:\delta(x,C)\ge\varrho'\}`$ (with $`Z'=Z`$ if $`C=\emptyset`$).

*(f) The leftover $`Z'`$ is small.* Let $`\zeta(x)=\min(1,\delta(x,C)/\varrho')`$ ($`\zeta=1`$ if $`C=\emptyset`$). It vanishes on $`C`$. The kernel $`e^{-\sigma\delta(x,y)^2}`$ is a Gaussian kernel of points in a Euclidean space, so it is positive definite, and there are unit vectors $`\Psi(x)`$ with $`\langle\Psi(x),\Psi(y)\rangle=e^{-\sigma\delta(x,y)^2}`$. Then $`|\Psi(x)-\Psi(y)|^2\le2\sigma\delta(x,y)^2`$. Let $`H(x)=\zeta(x)F(x)\otimes\Psi(x)`$ and $`K(x,y)=\langle H(x),H(y)\rangle=\zeta(x)\zeta(y)\langle F(x),F(y)\rangle e^{-\sigma\delta(x,y)^2}`$. For an edge with $`|F(y)|\le|F(x)|`$,

```math
|H(x)-H(y)|\le|F(x)-F(y)|+|F(y)|\bigl(|\zeta(x)-\zeta(y)|+|\Psi(x)-\Psi(y)|\bigr)\le\Bigl(1+\frac1{\varrho'}+\sqrt{2\sigma}\Bigr)|F(x)-F(y)| .
```

So $`\mathrm{tr}(KL)=\mathcal E(H)\le(1+\frac1{\varrho'}+\sqrt{2\sigma})^22^{-s}\Lambda N`$. On the other hand, by Cauchy-Schwarz in $`x`$ and (N1),

```math
\mathrm{tr}(K\Pi)\le\sum_{y\in Z}|F(y)|\,a(y)^{1/2}\Bigl(\sum_{x\in Z}\langle F(x),\hat F(y)\rangle^2e^{-2\sigma\delta(x,y)^2}\Bigr)^{1/2}.
```

Split the inner sum at $`\delta(x,y)=\varrho`$. The near part is at most $`\nu(B(y,\varrho)\cap Z)\lt \varepsilon`$ by the stopping rule. The far part is at most $`e^{-2\sigma\varrho^2}=\varepsilon`$ by (N2). As $`|F(y)|\le a(y)^{1/2}`$, $`\mathrm{tr}(K\Pi)\le\sqrt{2\varepsilon}\,m=m/q^2`$. With (N3), $`\nu(Z')\le\mathrm{tr}K\le m/q^2+(1+\frac1{\varrho'}+\sqrt{2\sigma})^22^{-s}m`$.

*(g) Error.* Let $`x\in B(y_i,o_i)\cap V_i`$. Then $`|F(x)-\omega_i(x)e_i|^2=a_s(x)|\hat F(x)-\chi_i(x)e_i|^2`$, which is convex in $`\chi_i\in[0,1]`$, so it is at most $`a_s(x)`$. If $`\chi_i(x)=1`$ it is at most $`a_s(x)\delta(x,y_i)^2\le\theta^2a_s(x)`$. For $`x\in Z`$ the error is $`a_s(x)`$. By (e) the total error is at most $`\theta^2N+\gamma N+\nu(Z')`$. This gives item 2. ∎

## 4. One clustering for all scales

**Proposition B.** Let $`m\le n`$ and $`\Lambda=\lambda_m\gt 0`$. There is a partition $`\mathcal C`$ of $`V`$ into at most $`16.4m`$ cells such that, with $`\mathrm{cost}_s=\sum_{C\in\mathcal C}\sum_{x\in C}|F_s(x)-\overline{F_s}(C)|^2`$ and $`\overline{F_s}(C)`$ the mean over $`C`$,

```math
\sum_{s\ge1}\mathrm{cost}_s\le362\,m .
```

*Proof.* If $`N_s=1`$ then $`F_s=(u_1)`$ is constant and $`\mathrm{cost}_s=0`$. For $`s\le99`$ use $`\mathrm{cost}_s\le N_s\le m`$. Let $`\mathcal S`$ be the finite set of $`s\ge s_0:=100`$ with $`N_s\ge2`$. For $`s\in\mathcal S`$ take the functions $`\omega^s_i`$ and vectors $`e^s_i`$ of Lemma 4, put $`\Phi_s=(\omega^s_i)_i`$, a vector with at most one nonzero coordinate, and $`\Phi=(\Phi_s)_{s\in\mathcal S}`$. Let $`d(x,y)=|\Phi(x)-\Phi(y)|`$. If $`\mathcal S=\emptyset`$ then $`d=0`$.

*(a) Radii (after Mettu and Plaxton).* For $`x\in V`$ let $`r_x\gt 0`$ be the solution of $`\sum_y(r_x^2-d(x,y)^2)_+=1`$. The term $`y=x`$ gives $`r_x\le1`$. The function $`r`$ is 1-Lipschitz for $`d`$. Indeed let $`t=d(x,y)`$. If $`d(y,z)\le r_y`$ then $`(r_y+t)^2-d(x,z)^2\ge(r_y+t)^2-(t+d(y,z))^2\ge r_y^2-d(y,z)^2`$. So $`\sum_z((r_y+t)^2-d(x,z)^2)_+\ge1`$ and $`r_x\le r_y+t`$.

*(b) Claim.* With $`\beta_s=\frac{s_0-1}{4s^2}`$ and $`c_s^2=\frac{s_0-1}{128s^2}`$,

```math
\sum_yr_y^2\le2\Bigl(2m+\frac4\Lambda\sum_{s\in\mathcal S}\frac{\mathcal E(\Phi_s)}{\beta_s^2c_s^2}\Bigr).\tag{4.1}
```

*Random cells.* For $`j\ge0`$ let $`\mathsf R=2^{-j}`$ and $`Y_j=\{y:\mathsf R/2\lt r_y\le\mathsf R\}`$. Fix $`j`$ with $`Y_j\neq\emptyset`$. For $`s\in\mathcal S`$ let $`h_s=c_s\mathsf R`$ and choose $`\tau_s`$ uniformly in $`(0,h_s)`$. Let $`v_s(x)=|\Phi_s(x)|`$, the value of the only coordinate that can be nonzero. The *$`s`$-cells* are the centre $`\{v_s\lt \tau_s\}`$ and, for each $`i`$ and $`l\ge0`$, the set $`\{x:\omega^s_i(x)\in[\tau_s+lh_s,\tau_s+(l+1)h_s)\}`$. They partition $`V`$. The bump of the centre is $`\min(1,(\tau_s-v_s)_+/(\beta_sh_s))`$. The bump of the cell $`(i,l)`$ is $`\min(1,\mathrm{dist}(\omega^s_i(x),\mathbb R\setminus[\tau_s+lh_s,\tau_s+(l+1)h_s))/(\beta_sh_s))`$. Each bump is a function on $`V`$ that vanishes outside its cell, and it changes between $`x`$ and $`x'`$ by at most $`|\Phi_s(x)-\Phi_s(x')|/(\beta_sh_s)`$. A cell $`Q`$ of level $`j`$ is a nonempty intersection of one $`s`$-cell for each $`s`$, and $`\psi_Q`$ is the minimum of the corresponding bumps. So $`\psi_Q`$ vanishes outside $`Q`$, $`0\le\psi_Q\le1`$ and

```math
|\psi_Q(x)-\psi_Q(x')|^2\le\sum_s\frac{|\Phi_s(x)-\Phi_s(x')|^2}{\beta_s^2c_s^2\mathsf R^2}.\tag{4.2}
```

*Diameter.* Two points in one $`s`$-cell satisfy $`|\Phi_s(x)-\Phi_s(x')|^2\le2h_s^2`$. As $`\sum_{s\ge s_0}s^{-2}\le\frac1{s_0-1}`$, points $`x,x'\in Q`$ satisfy $`d(x,x')^2\le2\mathsf R^2\sum_sc_s^2\le\mathsf R^2/64`$, so $`d(x,x')\le\mathsf R/8`$.
*Padding.* Call $`y`$ padded if $`\psi_Q(y)=1`$ for its cell $`Q`$. If $`y`$ is not padded, then for some $`s`$ the number $`v_s(y)`$ is within $`\beta_sh_s`$ of a point $`\tau_s+lh_s`$. This has probability at most $`\sum_s2\beta_s\le\frac12`$. So we can fix the $`\tau_s`$ (for each $`j`$) such that the padded $`y\in Y_j`$ carry at least half of $`\sum_{y\in Y_j}r_y^2`$.

*The operator $`\mathsf G`$.* For a cell $`Q`$ of level $`j`$ let $`\eta_Q`$ be the sum of $`r_y^2`$ over the padded $`y\in Q\cap Y_j`$. Let $`\mathsf G=\sum\eta_Q\hat\psi_Q\hat\psi_Q^T`$ over all levels and all cells with $`\eta_Q\gt 0`$, with $`\hat\psi_Q=\psi_Q/\|\psi_Q\|`$. Then $`\mathrm{tr}\,\mathsf G\ge\frac12\sum_yr_y^2`$.

*$`\|\mathsf G\|\le2`$.* For $`f:V\to\mathbb R`$, $`\langle f,\mathsf Gf\rangle\le\sum_Q\eta_Q\sum_{x\in Q}f(x)^2=\sum_xf(x)^2\sum_{Q\ni x}\eta_Q`$. If $`x\in Q`$ and $`y\in Q\cap Y_j`$ then $`d(x,y)\le\mathsf R/8\lt r_y/4`$. By (a), $`r_y\le r_x+r_y/4`$, so $`r_y\le\frac43r_x`$ and $`d(x,y)\lt r_x/3`$. Each $`y`$ belongs to one level. So $`\sum_{Q\ni x}\eta_Q\le\frac{16}9r_x^2\,|\{y:d(x,y)\lt r_x/3\}|`$. By the definition of $`r_x`$ this number of points is at most $`\frac{9}{8r_x^2}`$. The product is 2.

*Trace.* So $`\mathrm{tr}(\mathsf G\Pi)\le2m`$. By (N3), $`\mathrm{tr}\,\mathsf G-\mathrm{tr}(\mathsf G\Pi)\le\frac1\Lambda\sum_Q\eta_Q\mathcal E(\psi_Q)/\|\psi_Q\|^2`$. The padded points of $`Q\cap Y_j`$ show $`\|\psi_Q\|^2\ge\eta_Q/\mathsf R^2`$. So $`\eta_Q\mathcal E(\psi_Q)/\|\psi_Q\|^2\le\mathsf R^2\mathcal E(\psi_Q)`$. An edge contributes to $`\mathcal E(\psi_Q)`$ only if an endpoint $`x`$ lies in $`Q`$. If $`\eta_Q\gt 0`$ and $`x\in Q`$, then $`r_x\in(\frac38\mathsf R,\frac98\mathsf R]`$ by (a), so $`\mathsf R\in[\frac89r_x,\frac83r_x)`$, and at most two powers of 2 lie there. For each level $`x`$ lies in one cell. So each edge contributes for at most 4 cells, and (4.2) gives $`\sum_Q\mathsf R^2\mathcal E(\psi_Q)\le4\sum_s\mathcal E(\Phi_s)/(\beta_s^2c_s^2)`$. Together this is (4.1).

*(c) Numbers.* By Lemma 4, $`\mathcal E(\Phi_s)\le2(1+2/\varrho'_s)^22^{-s}\Lambda m`$. So $`\sum_yr_y^2\le2m\bigl(2+\sum_{s\ge100}8(1+2/\varrho'_s)^22^{-s}\beta_s^{-2}c_s^{-2}\bigr)\lt 4.1m`$. The program sums the terms with $`s\le399`$ in interval arithmetic. For the tail let $`q=s+1\ge101`$. As $`\ln(1+x)\ge x/2`$ on $`[0,1]`$ and $`4\ln q+1.4\lt q/4`$, we have $`T\le2q^2\ln(4q^4)+1\le q^3`$ and $`1/\varrho'=4qT\le4q^4`$. So the term is at most $`8\cdot81q^8\cdot\frac{2048s^6}{99^3}2^{-s}\le1.4q^{14}2^{-s}`$, and the ratio of successive bounds is below $`0.6`$.

*(d) Centres.* Go through $`V`$ in order of increasing $`r`$ and make $`x`$ a centre if no earlier centre $`z`$ has $`d(x,z)\le4r_x`$. Assign each $`y`$ to a nearest centre. If $`y`$ is not a centre itself, there is a centre within $`4r_y`$. So the cost $`\sum_yd(y,z(y))^2\le16\sum_yr_y^2`$. For two centres $`x,x'`$ with $`x'`$ earlier, $`d(x,x')\gt 4r_x\ge r_x+r_{x'}`$, so the balls $`\{y:d(x,y)\le r_x\}`$ of the centres are disjoint. Let $`y`$ be in the ball of the centre $`x`$ and suppose $`r_y\lt r_x/2`$. Then $`y`$ came before $`x`$, and there is a centre $`z`$ not later than $`y`$ with $`d(y,z)\le4r_y\lt 2r_x`$. So $`d(x,z)\lt 3r_x`$ and $`x`$ is not a centre, a contradiction. So $`r_y\ge r_x/2`$ on this ball, and the sum of $`r_y^2`$ over the ball is at least $`\frac14r_x^2|\{y:d(x,y)\le r_x\}|\ge\frac14`$. So there are at most $`4\sum_yr_y^2\le16.4m`$ centres. The cells of $`\mathcal C`$ are the sets of points assigned to one centre.

*(e) All scales.* Let $`s\in\mathcal S`$ and let $`z=z(y)`$ be the centre of the cell of $`y`$. The mean minimizes the sum of squares, so

```math
\mathrm{cost}_s\le\sum_y\Bigl|F_s(y)-\sum_i\omega^s_i(z)e^s_i\Bigr|^2\le2\sum_y\Bigl|F_s(y)-\sum_i\omega^s_i(y)e^s_i\Bigr|^2+2\sum_y\Bigl|\sum_i(\omega^s_i(y)-\omega^s_i(z))e^s_i\Bigr|^2 .
```

In the last sum at most one $`i`$ is active at $`y`$ and one at $`z`$, so its terms are at most $`2|\Phi_s(y)-\Phi_s(z)|^2`$. By Lemma 4 and (d), $`\sum_{s\in\mathcal S}\mathrm{cost}_s\le2m\sum_{s\ge100}\bigl(\frac3{q^2}+(1+\frac1{\varrho'_s}+\sqrt{2\sigma_s})^22^{-s}\bigr)+4\cdot16\cdot4.1\,m`$. The program bounds the first part by interval arithmetic for $`s\le399`$, and for the tail by $`\sum_{q\ge401}3q^{-2}\le3/400`$ and by $`25q^82^{-s}`$, since $`\sqrt{2\sigma}=2q\sqrt{\ln(2q^4)}\le q^2`$. With the $`99m`$ for $`s\le99`$ the total is below $`362m`$. ∎

## 5. Proof of the theorem

**Case 1, $`n\lt 4096k`$.** Let $`\mathcal A`$ be the family of all singletons, so $`S=I`$ and $`\mu_i=1/\lambda_{i+1}`$ for $`i\lt k`$. This is one disjoint family. As in Lemma 3, but without the rounding, some $`k-1`$ singletons together with the rest of $`V`$ (nonempty, as $`n\ge2k`$) satisfy $`\mathrm{pdet}(PMP^T)\ge\binom n{k-1}^{-1}\prod_{j=2}^k\lambda_j^{-1}`$. So $`\rho\ge\frac{k-1}{en}\ge\frac1{8192e}\ge\frac c{\ln2}\ge\frac c{\ln k}`$.

**Case 2, $`n\ge m:=4096k`$.** Put $`\Lambda=\lambda_m`$. Let $`\mathcal A`$ be the union of the partition $`\mathcal C`$ of Proposition B and the sets $`A_1,\dots,A_k`$ of Proposition A. Then $`K=|\mathcal A|\le16.4\cdot4096k+k\le134400(k-1)`$. Let $`\mu_i`$ be the eigenvalues of $`M^{1/2}SM^{1/2}`$ as in Lemma 3. Since $`S\ge\sum_{C\in\mathcal C}b_Cb_C^T=:P_{\mathcal C}`$ and $`S\ge\sum_ib_{A_i}b_{A_i}^T`$, and both are orthogonal projections, $`\mu_i`$ is at least the $`i`$-th eigenvalue of the compression of $`M`$ to either span.

*(a) All scales.* Let $`\Pi_s`$ be the projection to the modes in $`F_s`$. Then $`\mathrm{cost}_s=N_s-\mathrm{tr}(P_{\mathcal C}\Pi_sP_{\mathcal C})`$. The matrix $`P_{\mathcal C}\Pi_sP_{\mathcal C}`$ has rank at most $`N_s`$ and eigenvalues in $`[0,1]`$. If $`r`$ of them are $`\ge\frac12`$ then $`N_s-\mathrm{cost}_s\le r+\frac12(N_s-r)`$, so $`r\ge N_s-2\,\mathrm{cost}_s`$. The constant vector is one of these eigenvectors. On the orthogonal complement of the constants $`M\ge\frac{2^s}\Lambda\Pi_s`$. So for each $`s\ge1`$

```math
\#\{i:\Lambda\mu_i\ge2^{s-1}\}\ge N_s-1-2\,\mathrm{cost}_s .\tag{5.1}
```

*(b) The finest scale.* By Proposition A, $`\Lambda\mu_i\ge1/(62400\ln k)`$ for $`i\le k-1`$.

*(c) Product.* Let $`\log^+=\max(0,\log_2)`$. By (b) and $`62400\ln k\ge1`$, $`\log_2(\Lambda\mu_i)\ge\log^+(\Lambda\mu_i)-\log_2(62400\ln k)`$ for $`i\le k-1`$. For $`t\gt 0`$, $`\#\{s\ge1:2^{s-1}\le t\}\le1+\log^+t`$. By (5.1)

```math
\sum_{i\lt k}\log^+(\Lambda\mu_i)\ge\sum_{s\ge1}\min(k-1,N_s-1-2\,\mathrm{cost}_s)-(k-1)\ge\sum_{s\ge1}\min(k-1,N_s-1)-2\sum_{s\ge1}\mathrm{cost}_s-(k-1).
```

(The first minimum may be replaced by 0 if it is negative, which only helps.) For $`2\le j\le k`$ we have $`\Lambda/\lambda_j\ge1`$ and $`\log_2(\Lambda/\lambda_j)\le1+\#\{s\ge1:\lambda_j\le2^{-s}\Lambda\}`$. As $`k\le m`$, $`\#\{2\le j\le k:\lambda_j\le2^{-s}\Lambda\}=\min(k-1,N_s-1)`$. So $`\sum_{j=2}^k\log_2(\Lambda/\lambda_j)\le(k-1)+\sum_{s\ge1}\min(k-1,N_s-1)`$. Subtracting, and using $`\sum_s\mathrm{cost}_s\le362\cdot4096k\le362\cdot8192(k-1)`$,

```math
\log_2\prod_{i=1}^{k-1}\mu_i\lambda_{i+1}\ \ge\ -(k-1)\bigl(\log_2(62400\ln k)+2+2\cdot8192\cdot362\bigr).
```

*(d) End.* By Lemma 3 and $`\binom K{k-1}\le(eK/(k-1))^{k-1}\le(134400e)^{k-1}`$ there is a partition into $`k`$ cells with

```math
\Bigl(\mathrm{pdet}(PMP^T)\prod_{j=2}^k\lambda_j\Bigr)^{1/(k-1)}\ge\frac{1}{2\cdot134400e\cdot4\cdot62400\cdot2^{5931008}\ln k}\ge\frac{2^{-6000000}}{\ln k}.\qquad∎
```

## 6. Consequences and scope

**Corollary.** $`2^{-6000000}/\ln k\le R(k)\lt 13/\ln k`$ for all $`k\ge2`$. The upper bound is item 2 of the known results in the problem statement. In terms of the entropy, the smallest excess mapping entropy per mode is at most $`\frac12\ln\ln k+C`$ for every graph, with $`C=3000000\ln2`$, and the hypercubes show that the term $`\frac12\ln\ln k`$ cannot be improved. In particular $`R(k)\gt 0`$ for each fixed $`k\ge3`$, uniformly in $`n`$.

**Where $`\ln k`$ enters.** Only in Proposition A, through $`\tau^2\le2\ln m`$. The clustering for all coarser scales loses a constant factor.

**What is used from the literature.** Gaussian hypercontractivity (Nelson, in the form (3.13) of arXiv:1306.2410), Cauchy-Binet, Hölder, the positive definiteness of the Gaussian kernel, and the determinant rounding technique credited after Lemma 2. The truncation in Step 4 of Section 2 is Maz'ya's. The Gaussian argmax partition is from Louis, Raghavendra, Tetali and Vempala (arXiv:1111.0965). Our gap functions subtract the runner-up and are continuous. The radii in Section 4 follow Mettu and Plaxton (as recorded in arXiv:2204.02095, Definition 2.1), here for squared distances. The other steps are proved here.

**Closest earlier results.** For $`k=2`$ the bound $`R(2)\ge1/8`$ is in the problem statement, from Theorem 6.5 of Miller, Walkington and Wang (arXiv:1812.02841). For many sets, Theorem 1.3 of Makarychev, Makarychev, Shan and Vijayaraghavan (arXiv:2308.10160) has a loss $`\ln k`$ against the single eigenvalue $`\lambda_{(1+\delta)k}`$, for buffered expansion. Such a bound compares every set with one eigenvalue near the top of the range. It can be far from $`\prod_{j\le k}\lambda_j^{-1}`$ when the spectrum spreads over many scales. New here are Lemma 4, Proposition B and the theorem. Lemma 2 adapts a known rounding technique, see the remark after it.

**How the proof was checked.** The result rests on Sections 3 to 5, which are long and new. The proof is not machine-checked in a proof assistant. The program checks its constants in interval arithmetic. It also tests the parameter-free inequalities of the constructions on graphs with at most 128 vertices and with smaller scale parameters ($`m\le64`$, first clustered scale $`s_0=2`$ or $`4`$). The values $`m=4096k`$ and $`s_0=100`$ of the proof are out of reach of such tests in double precision.

**What stays open.** The best constant. No attempt was made to find the limit points of $`R(k)\ln k`$ or the value of $`R(k)`$ for a fixed $`k`$.
