# Constant-parameter regularized Inverse Monte Carlo converges in the gas phase

## 0. Setting and results

Notation of the problem: $`d=3`$, $`\alpha\gt 3`$, $`w(x)=(1+|x|^2)^{\alpha/2}\ge 1`$, $`\|v\|_V=\sup|wv|`$, and $`\eta(x)=1/w(x)`$. The reference potential is $`u^\dagger`$, the density is $`\rho_0`$, and $`U_\varepsilon`$ is the open radial $`V`$-ball of radius $`\varepsilon`$ around $`u^\dagger`$. All $`u`$ in the closed ball satisfy, with $`c_1=c_0/2`$ and $`C_1=C_0+\varepsilon`$,

(0.1) $`u(x)\ge c_1|x|^{-\alpha}`$ for $`0\lt |x|\le r_0`$, $`|u(x)|\le C_1|x|^{-\alpha}`$ for $`|x|\ge r_0`$, $`\sum_{i\lt j\le n}u(x_i-x_j)\ge -Bn`$, hence $`u\ge-2B`$.

We fix representatives that satisfy such bounds everywhere off the origin. The map $`F(u)=\rho_u^{(2)}`$ is taken at fixed density $`\rho_0`$, and $`z(u)`$ is the activity. We write

- $`z^\dagger=z(u^\dagger)`$, $`A_u=-F'(u)`$, $`E(x)=e^{-\beta u^\dagger(x)}`$, $`|f|_E^2=\int E f^2`$, $`\|\cdot\|_p`$ for the norm of $`L^p(\mathbb R^3)`$, and $`\langle\cdot,\cdot\rangle`$ for the $`L^2`$ product.

Only this consequence of the hypotheses is used:

(0.2) $`z^\dagger\,c_\beta(u^\dagger)\,e^{2\beta B+1}\lt 1`$.

**Theorem 1 (answer: Yes).** Let the hypotheses of the problem hold. For every $`\lambda\gt 0`$ there are $`\delta\in(0,\varepsilon]`$ and $`C\lt \infty`$ such that for every $`u_0`$ with $`\|u_0-u^\dagger\|_V\lt \delta`$ (radial) the iteration $`u_{k+1}=u_k+(\lambda-F'(u_k))^{-1}(F(u_k)-F(u^\dagger))`$ is well defined, $`\sup_k\|u_k-u^\dagger\|_V\le C\|u_0-u^\dagger\|_V\lt \varepsilon`$, $`\|u_k-u^\dagger\|_{2}\to0`$, $`\|F(u_k)-F(u^\dagger)\|_V\to0`$, and $`\sup_{\{E\ge\nu\}}w|u_k-u^\dagger|\to0`$ for every $`\nu\gt 0`$, where $`E=e^{-\beta u^\dagger}`$. The set $`\{E\ge\nu\}`$ contains $`\{|x|\ge r_0\}`$ for small $`\nu`$.

**Theorem 2 (rate).** Let $`\lambda`$ and $`\delta`$ be as in Theorem 1. (a) There is $`u_0`$ in the $`\delta`$-ball and $`c\gt 0`$ with $`\|u_k-u^\dagger\|_{2}\ge c(\log(k+2))^{-3/(2\alpha)}`$ for all $`k`$. If $`e_0=u_0-u^\dagger`$ satisfies $`|e_0|\ge s\gt 0`$ near the origin, then $`\|u_k-u^\dagger\|_V\ge s`$ for all $`k`$. (b) If in addition $`u^\dagger(x)\le C_2|x|^{-\alpha_1}`$ for $`0\lt |x|\le r_0`$, then $`\|u_k-u^\dagger\|_{2}\le C\delta(\log(k+2))^{-3/(2\alpha_1)}`$ for every $`u_0`$ in the $`\delta`$-ball. For $`\alpha_1=\alpha`$ the exponent $`3/(2\alpha)`$ is sharp.

**Conventions.** $`C,c\gt 0`$ are constants that depend on the tuple (and on $`\lambda`$ where said), and may change from line to line. Standard facts used without proof: in the window (0.2) the correlation functions of the unique Gibbs process are the thermodynamic limits of the free-boundary finite-volume ones and are given by the convergent activity series (Ruelle), and Gelfand theory of the algebra $`L^1(\mathbb R^3)`$. All functions $`v`$ on which operators act are radial. On even functions, kernels may be symmetrized in $`x'\to-x'`$.

Two elementary facts about $`\eta`$:

(0.3) $`\eta(x)\eta(y)\le C\,\eta(x+y)\,(\eta(x)+\eta(y))`$, because one of $`|x|,|y|`$ is at least $`|x+y|/2`$. Hence $`\eta*\eta\le C\eta`$, and $`\|g*h\|_V\le C_*\|g\|_V\|h\|_V`$.

(0.4) If $`0\le f\le C_f\eta`$ and $`\bar c=\int f`$, then the $`j`$-fold convolution satisfies $`f^{*j}\le C_f\,j^{1+\alpha}\,\bar c^{\,j-1}\,\eta`$. Proof: in $`x=x_1+\dots+x_j`$ some $`|x_i|\ge|x|/j`$, and there $`f(x_i)\le C_f\eta(x/j)\le C_fj^\alpha\eta(x)`$. Sum over $`i`$ and integrate the other factors.

## 1. Forest bound for complex potentials

Let $`u`$ be an even complex function, finite off the origin, whose real part satisfies the stability bound with constant $`B`$. Put $`f=e^{-\beta u}-1`$ and $`\psi(X)=\prod_{\{i,j\}\subset X}e^{-\beta u(x_i-x_j)}`$ for finite sets $`X`$ of distinct points. For disjoint $`X,Y`$ let

```math
\varphi(X|Y)=\sum_{Z\subset Y}\psi(X\cup Z)\,\psi^{-1}(Y\setminus Z),
```

where $`\psi^{-1}`$ is the inverse for the product $`(\phi\cdot\chi)(Y)=\sum_{Z\subset Y}\phi(Z)\chi(Y\setminus Z)`$. A rooted forest on $`X\cup Y`$ with roots $`X`$ is a forest in which every component contains exactly one point of $`X`$. Let $`\mathcal F(X|Y)`$ be the set of these forests.

**Lemma 1.** (i) For $`x_1\in X`$, $`X'=X\setminus\{x_1\}`$, $`W_1=\sum_{x\in X'}u(x_1-x)`$,

```math
\varphi(X|Y)=e^{-\beta W_1}\sum_{S\subset Y}\Big(\prod_{s\in S}f(x_1-s)\Big)\varphi(X'\cup S\,|\,Y\setminus S).
```

(ii) $`|\varphi(X|Y)|\le e^{2\beta B(|X|+|Y|)}\sum_{\mathcal F(X|Y)}\prod_{\text{edges}}|f|`$.
(iii) $`\varphi(\{x_1,x_2\}|Y)=e^{-\beta u(x_1-x_2)}\hat\varphi`$ with $`|\hat\varphi|\le e^{2\beta B(1+|Y|)}\sum_{\mathcal F(\{x_1,x_2\}|Y)}\prod|f|`$.

*Proof.* (i) $`\psi(X\cup Z)=e^{-\beta W_1}\prod_{y\in Z}(1+f(x_1-y))\,\psi(X'\cup Z)`$. Expand the product over $`S\subset Z`$, insert it, and sum over $`Z\setminus S\subset Y\setminus S`$. (ii) Induction on $`|X|+|Y|`$. For $`X=\emptyset`$, $`\varphi(\emptyset|Y)=1`$ if $`Y=\emptyset`$ and $`0`$ otherwise. For $`X\ne\emptyset`$, $`\sum_i\mathrm{Re}\,W_i=2\sum_{i\lt j}\mathrm{Re}\,u(x_i-x_j)\ge-2B|X|`$, so some point, called $`x_1`$, has $`\mathrm{Re}\,W_1\ge-2B`$. The function $`\varphi(X|Y)`$ does not depend on the order in $`X`$, so (i) may be used with this point. A forest in $`\mathcal F(X|Y)`$ is the same as the set $`S\subset Y`$ of neighbours of $`x_1`$ and a forest in $`\mathcal F(X'\cup S|Y\setminus S)`$. The induction hypothesis, which has one factor $`e^{2\beta B}`$ less, gives the claim. (iii) For $`X=\{x_1,x_2\}`$ we have $`W_1=u(x_1-x_2)`$. Use (i) and then (ii) for the remaining functions, which have $`1+|Y|`$ points. $`\square`$

For $`a\gt 0`$, $`\bar f\ge0`$ even with $`\bar f\le C_f\eta`$, and a finite set $`P`$ of marked points let

```math
S(X|P)=\sum_{n\ge0}\frac{a^n}{n!}\int dY_n\sum_{\mathcal F(X|P\cup Y_n)}\ \prod_{\text{edges}}\bar f .
```

**Lemma 2.** Let $`a\bar c\,e\lt 1`$ with $`\bar c=\int\bar f`$. Then $`t:=S(\{x\}|\emptyset)=\sum_n(n+1)^{n-1}(a\bar c)^n/n!\lt \infty`$, and for $`|X|\le2`$, $`|P|\le3`$

```math
S(X|P)\le C\sum_{\mathcal F(X|P)}\prod_{\text{edges}}\eta .
```

*Proof.* **Step 0, the number $`t`$.** The number of trees on $`n+1`$ labelled points is $`(n+1)^{n-1}`$, and each integrates to $`\bar c^{\,n}`$. The series converges for $`a\bar ce\lt 1`$. Splitting at the root gives $`t=e^{a\bar ct}`$, and $`y=a\bar ct`$ is the smaller solution of $`ye^{-y}=a\bar c\lt 1/e`$, so $`a\bar ct\lt 1`$.

**Step 1, skeleton and branches.** If $`P=\emptyset`$ then $`S(X|\emptyset)=t^{|X|}`$, and the sum on the right is 1. Let $`P\ne\emptyset`$ and $`\sigma\in\mathcal F(X|P\cup Y)`$. Orient every edge towards the root of its component. This gives every point outside $`X`$ a parent, and we speak of children and descendants. Let $`Y'\subset Y`$ be the set of points of $`Y`$ that have a descendant in $`P`$. The skeleton is $`\sigma'`$, the restriction of $`\sigma`$ to $`X\cup P\cup Y'`$. If a point has a descendant in $`P`$, so has its parent. So the skeleton contains the parents of all its points, and $`\sigma'\in\mathcal F(X|P\cup Y')`$. In $`\sigma'`$ every point of $`Y'`$ has at least one child. Each $`y\in Y\setminus Y'`$ has a first ancestor $`s`$ in the skeleton. So $`\sigma`$ is the same as $`\sigma'`$ together with, for each skeleton point $`s`$, a tree with root $`s`$ on $`\{s\}\cup Y_s`$, where the sets $`Y_s`$ form a partition of $`Y\setminus Y'`$ (empty sets are allowed). Here $`s`$ runs through all points of $`X`$, all points of $`P`$ and all points of $`Y'`$. In particular a marked point gets its own branch factor, also if it is an inner point of the skeleton. The weights $`a^n/n!`$ are exponential generating weights, so the sum over the partitions factorizes. By translation invariance the integral over the branches at $`s`$ gives $`t`$, wherever $`s`$ is. Hence, with $`k=|Y'|`$,

```math
S(X|P)=t^{|X|+|P|}\sum_{k\ge0}\frac{(at)^k}{k!}\int dY'_k\sum_{\sigma'}\ \prod_{\text{edges}}\bar f ,
```

where $`\sigma'`$ runs through the forests in $`\mathcal F(X|P\cup Y'_k)`$ in which every point of $`Y'_k`$ has a child.

**Step 2, chains.** Let $`Q\subset Y'`$ be the set of points with at least two children. The other points of $`Y'`$ have exactly one child and form chains between points of $`X\cup P\cup Q`$. Remove each such point and join its child to its parent. The result is a reduced forest $`\bar\sigma\in\mathcal F(X|P\cup Q)`$ in which every point of $`Q`$ has at least two children, and each edge of $`\bar\sigma`$ carries an ordered chain of $`j\ge0`$ removed points. For given $`\bar\sigma`$ and given chain lengths, with $`q=|Q|`$, the labels of the $`k`$ points can be distributed in $`k!/q!`$ ways if $`Q`$ is regarded as labelled by $`1,\dots,q`$ and $`\bar\sigma`$ runs through labelled forests. The integral over a chain of $`j`$ points between $`p`$ and $`p'`$, with its factor $`(at)^j`$, is $`(at)^j\bar f^{*(j+1)}(p-p')`$. Therefore

```math
S(X|P)=t^{|X|+|P|}\sum_{q\ge0}\frac{(at)^q}{q!}\sum_{\bar\sigma}\int dQ\prod_{\text{edges of }\bar\sigma}H,\qquad H=\sum_{j\ge0}(at)^j\bar f^{*(j+1)}\le C\eta .\tag{1.1}
```

The bound of $`H`$ is (0.4) with $`a\bar ct\lt 1`$.

**Step 3, list of the shapes.** The number of children in $`\bar\sigma`$ is the number of edges, $`|P|+q`$. Let $`n_0`$ be the number of children of points in $`X\cup P`$. It is at least 1, because $`P\neq\emptyset`$ and so some root has a child. Since each point of $`Q`$ has at least two children, $`2q\le|P|+q-n_0`$, so $`q\le|P|-1\le2`$, and the sum over $`q`$ is finite. The shapes are the following.

- $`q=0`$: $`\bar\sigma\in\mathcal F(X|P)`$. A marked point may be an inner point here.
- $`q=1`$, $`|P|=2`$: the point of $`Q`$ has both marked points as children, and its parent is a root.
- $`q=1`$, $`|P|=3`$: the point of $`Q`$ has three marked children and its parent is a root, or it has two marked children, its parent is a root or the third marked point, and in the first case the third marked point is a child of any root or of one of the other two marked points.
- $`q=2`$, $`|P|=3`$: here $`n_0=1`$ and both points $`q_1,q_2`$ of $`Q`$ have exactly two children. So $`q_1`$ is a child of a root and has the children $`q_2`$ and one marked point, and $`q_2`$ has the other two marked points as children (or with $`q_1,q_2`$ exchanged).

For $`|X|=1`$, $`|P|=3`$ these are 16, 13 and 6 labelled forests for $`q=0,1,2`$.

**Step 4, integration over $`Q`$.** We claim, for $`m\in\{2,3,4\}`$ and points $`a_1,\dots,a_m`$,

```math
\int\prod_{i=1}^m\eta(q-a_i)\,dq\le C\sum_{\text{trees on }a_1,\dots,a_m}\ \prod_{\text{edges}}\eta .\tag{1.2}
```

For $`m=2`$ this is $`\eta*\eta\le C\eta`$. For $`m\ge3`$, (0.3) gives $`\eta(q-a_1)\eta(q-a_2)\le C\eta(a_1-a_2)\big(\eta(q-a_1)+\eta(q-a_2)\big)`$. The two resulting integrals have $`m-1`$ points, $`\{a_i\}_{i\ne2}`$ and $`\{a_i\}_{i\neq1}`$. By induction they are bounded by trees on these points, and the edge $`a_1a_2`$ completes each of them to a tree on all $`m`$ points. This proves (1.2).

By Step 3 each point of $`Q`$ has between 3 and 4 neighbours in $`\bar\sigma`$ (its parent and its children). Apply (1.2) to one point of $`Q`$, for $`q=2`$ to $`q_2`$ first. The star at this point is replaced by trees on its neighbours. So the component keeps all its other points, stays a tree, and contains the same root. For $`q=2`$ the point $`q_1`$ is a neighbour of $`q_2`$. It keeps its parent and its marked child, and it is joined to one or two of the children of $`q_2`$. So it has 3 or 4 neighbours afterwards, and (1.2) applies again. The result is a finite sum of products of $`\eta`$ over the edges of forests in $`\mathcal F(X|P)`$. $`\square`$

## 2. The complex neighbourhood and the correlation functions

For $`\tau\gt 0`$ let $`D_\tau`$ be the set of $`(z,u)`$, $`u=u^\dagger+v`$, with complex $`z`$, complex radial $`v`$, $`\|v\|_V\lt \tau`$, $`|z-z^\dagger|\lt \tau`$. Take $`\tau\le\min(\varepsilon,z^\dagger)`$. Then $`\mathrm{Re}\,u`$ lies in the ball $`U_\varepsilon`$, so its stability constant is $`B`$. Put

```math
\bar f=|e^{-\beta u^\dagger}-1|+e^{2\beta B}\beta\tau e^{\beta\tau}\eta .
```

Since $`|e^{-\beta(u^\dagger+v)}-1|\le|e^{-\beta u^\dagger}-1|+e^{-\beta u^\dagger}|e^{-\beta v}-1|`$, we have $`|e^{-\beta u}-1|\le\bar f\le C\eta`$ on $`D_\tau`$. With $`a=(z^\dagger+\tau)e^{2\beta B}`$, condition (0.2) gives $`a\,e\int\bar f\lt 1`$ for $`\tau`$ small. Fix such $`\tau`$. Lemma 2 applies with constants uniform on $`D_\tau`$.

For $`|X|\ge1`$ and a marked set $`P`$ define

```math
C(X|P)=\sum_{n\ge0}\frac{z^{|X|+|P|+n}}{n!}\int\varphi(X|P\cup Y_n)\,dY_n .
```

By Lemmas 1 and 2 the series converges absolutely and $`|C(X|P)|\le C\,S(X|P)`$. The same bounds hold for the finite-volume functions (integrals over $`\Lambda`$) and for position-dependent activities $`0\le z(x)\le z^\dagger+\tau`$ (for one-point functions divided by $`z(x)`$ as well). The meaning of these functions is as follows. $`\rho_m(X)=C(X|\emptyset)`$ is the correlation function. $`\omega_m(x_1,\dots,x_m)=C(\{x_1\}|x_2,\dots,x_m)`$ is the Ursell function, because $`\psi=\exp\varphi^T`$ for the above product and $`\varphi(\{x\}|Y)=\varphi^T(\{x\}\cup Y)`$. The function $`C(X|P)`$ is the cumulant in which $`X`$ is one block. In particular, with indices for points and $`\rho=\rho_1`$,

(2.1) $`\rho_3(123)=C(12|3)+\rho\,\rho_2(12)`$, $`\rho_4(1234)-\rho_2(12)\rho_2(34)=C(12|34)+\rho C(12|3)+\rho C(12|4)`$,

(2.2) $`C(12|3)=\omega_3(123)+\rho\omega_2(13)+\rho\omega_2(23)`$,

(2.3) $`C(12|34)=\omega_4(1234)+\rho\omega_3(134)+\rho\omega_3(234)+\omega_2(13)\omega_2(24)+\omega_2(14)\omega_2(23)`$.

We write $`\rho_2(x),\omega(x)`$ for $`\rho_2,\omega_2`$ as functions of $`x=x_1-x_2`$. The bounds are

(2.4) $`|\omega(x)|\le C\eta(x)`$, and $`|\omega_m|\le C\sum_{\text{trees on }1..m}\prod\eta`$ for $`m\le4`$,

(2.5) $`\rho_2=e^{-\beta u}y_u`$ with $`|y_u|\le C`$, and $`C(12|P)=e^{-\beta u(12)}\hat C(12|P)`$ with $`|\hat C(12|P)|\le C\sum_{\mathcal F(\{1,2\}|P)}\prod\eta`$ for $`|P|\le2`$ (Lemma 1(iii)).

All these functions are, at fixed points, holomorphic along complex lines in $`D_\tau`$, because each term is, and the series are dominated uniformly.

**Lemma 3 (lower bounds).** Let $`u`$ be real, $`(z,u)\in D_\tau`$, $`z\gt 0`$. (i) For a measurable $`h:\Lambda\to[0,1]`$ the finite-volume Gibbs law satisfies $`\mathbb E\prod_{\xi}(1-h(\xi))\ge e^{-C\int h}`$. In particular $`\mathbb P(\text{no point in }N)\ge e^{-C|N|}`$. (ii) $`y_u\ge c\gt 0`$.

*Proof.* (i) The expectation is $`\Xi(z(1-h))/\Xi(z)`$. With $`z_s=z(1-sh)`$, $`\frac{d}{ds}\log\Xi(z_s)=-\int zh\,\rho^{(s)}/z_s`$, where $`\rho^{(s)}`$ is the one-point function for $`z_s`$, and $`\rho^{(s)}/z_s\le C`$ by Section 2. (ii) $`\rho_2(x_1,x_2)=z^2e^{-\beta u(x_1-x_2)}\mathbb E\,e^{-\beta\sum_\xi(u(x_1-\xi)+u(x_2-\xi))}`$. Bound $`u\le u^+`$ and use (i) with $`h=1-e^{-\beta u^+(x_1-\cdot)-\beta u^+(x_2-\cdot)}`$, $`\int h\le2\int(1-e^{-\beta u^+})\le2c_\beta(u)\le C`$. Let $`\Lambda\to\mathbb R^3`$. $`\square`$

## 3. Coercivity with the weight $`e^{-\beta u}`$

**Lemma 4.** Let $`u`$ be real, $`(z,u)\in D_\tau`$, $`z\gt 0`$. There is $`c\gt 0`$ such that for boxes $`\Lambda`$, for all bounded even $`v`$ with compact support, all bounded $`h`$ with compact support in the interior of $`\Lambda`$ and all real $`b`$, with $`H_v=\sum_{i\lt j}v(x_i-x_j)`$ and $`N`$ the number of points,

(3.1) $`\liminf_{\Lambda\to\mathbb R^3}|\Lambda|^{-1}\mathrm{Var}_\Lambda(H_v-bN)\ge c\int v^2e^{-\beta u}dx`$,

(3.2) $`\mathrm{Var}_\Lambda(\sum_ih(x_i))\ge c\int h^2dx`$, for $`\Lambda`$ large, and $`|\Lambda|^{-1}\mathrm{Var}_\Lambda(N)\ge c`$.

The constant $`c`$ depends only on $`\beta,B,C_1,\alpha,r_0,\tau`$, on a positive lower bound for $`z`$, and on the majorants of Section 2. In particular one $`c`$ serves for all real $`(z,u)\in D_\tau`$ with $`z\ge z^\dagger/2`$, and so for all such $`u`$ at once.

*Proof.* **Cells.** Let $`g=r_0`$, side $`s=3r_0`$, period $`L=s+g=4r_0`$. The cells $`B_i`$ are the cubes $`[0,s]^3+Li`$, $`i\in\mathbb Z^3`$, that lie in $`\Lambda`$. Different cells have distance at least $`r_0`$. For a configuration let $`s_i`$ be its part in $`B_i`$. The cell is good if $`|s_i|\le2`$. Let $`\zeta`$ be the configuration outside all cells together with the full configuration in all cells that are not good, and the list of good cells. For good cells $`i\neq j`$ let $`U_{ij}(s_i,s_j)`$ be the interaction. By (0.1), $`|U_{ij}|\le\kappa_{ij}/\beta`$ with $`\kappa_{ij}=4\beta C_1\mathrm{dist}(B_i,B_j)^{-\alpha}`$, and $`\sum_j\kappa_{ij}\le C`$ since $`\alpha\gt 3`$. Write

```math
e^{-\beta U_{ij}}=e^{-\kappa_{ij}}(1+q_{ij}),\qquad 0\le q_{ij}\le\bar q_{ij}:=e^{2\kappa_{ij}}-1,\qquad \sum_j\bar q_{ij}\le Q\lt \infty .
```

**Latent graph.** Given the configuration, draw independent edges $`\gamma_{ij}\in\{0,1\}`$ between good cells with $`\mathbb P(\gamma_{ij}=1)=q_{ij}/(1+q_{ij})`$. The joint density of the configuration and $`\gamma`$ is, up to normalization and factors that depend on $`\zeta`$ only,

```math
\prod_{i\text{ good}}w_i(s_i)\prod_{i\lt j}e^{-\kappa_{ij}}\prod_{\gamma_{ij}=1}q_{ij}(s_i,s_j),\qquad w_i(\emptyset)=1,\ w_i(x)=p_i(x),\ w_i(x,y)=p_i(x)p_i(y)e^{-\beta u(x-y)},
```

with $`p_i(x)=z\exp(-\beta\sum_{\xi\in\zeta}u(x-\xi))`$, and with the measure $`\frac1{n!}dx_1\cdots dx_n`$, $`n\le2`$, on states. A good cell without edges is called isolated. Let $`J`$ be the set of isolated cells and $`\mathcal G`$ the information $`(\zeta,\gamma,(s_i)_{i\notin J})`$. Given $`\mathcal G`$, the $`s_i`$, $`i\in J`$, are independent with laws $`\pi_i=w_i/Z_i`$.

**Conditional variance.** Given $`\mathcal G`$, $`X=H_v-bN`$ has the form $`\text{const}+\sum_{i\in J}X_i(s_i)+\sum_{i\lt j\in J}V_{ij}(s_i,s_j)`$ with $`V_{ij}=\sum_{x\in s_i,y\in s_j}v(x-y)`$ and $`X_i(s)=\sum_{\{x,y\}\subset s}v(x-y)+\sum_{x\in s}g_i(x)`$ for some function $`g_i`$ that depends on $`\mathcal G`$. By the orthogonal (Hoeffding) decomposition for independent variables,

```math
\mathrm{Var}(X|\mathcal G)=\sum_{i\in J}\mathrm{Var}(T_i)+\sum_{i\lt j\in J}\mathbb E|V^{(2)}_{ij}|^2,\quad T_i(s_i)=\mathbb E[X|\mathcal G,s_i],\quad V^{(2)}_{ij}=V_{ij}-\mathbb E[V_{ij}|s_i]-\mathbb E[V_{ij}|s_j]+\mathbb E V_{ij}.
```

Averaging $`V_{ij}`$ over $`s_j`$ gives a sum over $`x\in s_i`$ of a function of $`x`$. So $`T_i`$ is again of the form $`\text{const}+\sum_{\{x,y\}\subset s}v(x-y)+\sum_{x\in s}\tilde g_i(x)`$. With $`\theta=T_i-\mathbb ET_i`$ we get, for $`x,y\in B_i`$,

```math
v(x-y)=\theta(x,y)-\theta(x)-\theta(y)+\theta(\emptyset),\qquad v(x-y)^2\le4\big(\theta(x,y)^2+\theta(x)^2+\theta(y)^2+\theta(\emptyset)^2\big).
```

Let $`P_i=\int_{B_i}p_i`$. Multiply by $`\frac12p_i(x)p_i(y)e^{-\beta u(x-y)}/Z_i`$, integrate, and use $`e^{-\beta u}\le e^{2\beta B}`$ in the last three terms. The result is at most $`4e^{2\beta B}(1+P_i)^2\mathrm{Var}(T_i)`$. Since $`Z_i\le e^{2\beta B}(1+P_i)^2`$,

(3.3) $`\mathrm{Var}(T_i)\ge\dfrac{1}{8e^{4\beta B}(1+P_i)^4}\displaystyle\int_{B_i}\int_{B_i}p_i(x)p_i(y)e^{-\beta u(x-y)}v(x-y)^2dxdy.`$

For $`i\ne j`$ the function $`V_{ij}^{(2)}`$ differs from $`V_{ij}`$ by functions of one variable, and $`V_{ij}`$ vanishes if a state is empty. So $`v(x-y)`$ is the mixed difference of $`V^{(2)}_{ij}`$ over $`s_i\in\{x,\emptyset\}`$, $`s_j\in\{y,\emptyset\}`$, and in the same way

(3.4) $`\mathbb E|V_{ij}^{(2)}|^2\ge\dfrac{1}{4e^{4\beta B}(1+P_i)^3(1+P_j)^3}\displaystyle\int_{B_i}\int_{B_j}p_i(x)p_j(y)v(x-y)^2dxdy.`$

(The mean of $`v(x-y)^2`$ with weight $`p_i(x)p_j(y)/(Z_iZ_j)`$ is at most $`4(1+P_i)(1+P_j)\mathbb E|V^{(2)}_{ij}|^2`$, and $`Z_i\le e^{2\beta B}(1+P_i)^2`$.)

**A good event.** Let $`N_i`$ be the set of points at distance less than $`r_0`$ from $`B_i`$. Let $`G_i`$ be the event that there is no point in $`N_i\supset B_i`$ and $`\sum_\xi\mathrm{dist}(\xi,B_i)^{-\alpha}\le m`$. On $`G_i`$ the cell $`i`$ is good and, by (0.1), $`ze^{-\beta C_1m}\le p_i\le ze^{\beta C_1m}`$ on $`B_i`$. By Lemma 3, $`\mathbb P(\text{no point in }N_i\cup N_j)\ge c`$. Given this, the law is the Gibbs law in $`\Lambda\setminus(N_i\cup N_j)`$. Its density is bounded by $`C`$, so the mean of $`\sum_\xi\mathrm{dist}(\xi,B_i)^{-\alpha}`$ is at most $`C'=C\int_{\mathrm{dist}(\xi,B_i)\ge r_0}\mathrm{dist}(\xi,B_i)^{-\alpha}d\xi\lt \infty`$. With $`m=4C'`$ the Markov inequality gives $`\mathbb P(G_i\cap G_j)\ge c/2`$. Given the configuration on $`G_i\cap G_j`$, both cells are isolated with probability at least $`\prod_k(1+\bar q_{ik})^{-1}(1+\bar q_{jk})^{-1}\ge e^{-2Q}`$. So the event $`\{i,j\in J\}`$ together with the bounds on $`p_i,p_j`$ has probability at least $`c''\gt 0`$, uniformly in $`i,j,\Lambda`$ (also for $`i=j`$). The right sides of (3.3), (3.4) are nonnegative. Taking expectations,

```math
\mathrm{Var}_\Lambda(X)\ge\mathbb E\,\mathrm{Var}(X|\mathcal G)\ge c\sum_{i,j}\int_{B_i}\int_{B_j}v(x-y)^2e^{-\beta u(x-y)}dxdy .
```

**Covering.** For $`t\in\mathbb R`$ the set of $`x\in[0,s]`$ with $`x+t\in[0,s]+L\mathbb Z`$ has length at least $`s-L/2=r_0`$. In fact, for $`t\in[0,L]`$ it contains intervals of length $`(s-t)^+`$ and $`(s-L+t)^+`$. Taking the product over the coordinates, for each $`t\in\mathbb R^3`$ the set of $`x\in B_i`$ with $`x+t`$ in some cell has volume at least $`r_0^3`$. So for $`v`$ with compact support the double sum is at least $`r_0^3\int v^2e^{-\beta u}`$ times the number of cells far from the boundary, which is $`(1+o(1))|\Lambda|/L^3`$. This is (3.1).

For (3.2) use $`X=\sum h(x_i)`$. Then $`T_i(\emptyset)`$ and $`T_i(x)=T_i(\emptyset)+h(x)`$ give $`h(x)^2\le2(\theta(x)^2+\theta(\emptyset)^2)`$ and $`\mathrm{Var}(T_i)\ge\int_{B_i}p_ih^2/(2(1+P_i)Z_i)`$. As before $`\mathrm{Var}_\Lambda(X)\ge c\sum_i\int_{B_i}h^2`$. Average over translations of the grid. The case $`h=1`$ gives the bound for $`N`$.

**Uniformity.** The numbers $`\kappa_{ij},\bar q_{ij},Q`$ depend on $`\beta,C_1,r_0,\alpha`$ only. The constants of Lemma 3 and the bound of the density depend on $`z^\dagger+\tau`$, $`B`$, $`\beta`$ and the majorant $`\bar f`$ only, which is the same for all of $`D_\tau`$. So $`C'`$, $`m`$, $`c''`$ and the bounds of $`p_i`$ and $`P_i`$ on the good event are uniform for $`z^\dagger/2\le z\le z^\dagger+\tau`$. $`\square`$

**Thermodynamic limits and boundary terms.** The following is used for (3.5) and Lemma 5. Let $`\Lambda`$ be a cube and let $`v`$ be bounded with compact support. Each of $`\mathrm{Var}_\Lambda(H_v)`$, $`\mathrm{Cov}_\Lambda(H_v,N)`$, $`\mathrm{Var}_\Lambda(N)`$ is of the form $`\int_\Lambda I_\Lambda(x_1)dx_1`$, where $`I_\Lambda(x_1)`$ is a series of integrals over the other points in $`\Lambda`$ of a fixed translation invariant function $`J`$. (Insert the series of Section 2 into the formulas with $`\rho_2`$, $`\rho_3-\rho_2\rho_1`$ and $`\rho_4-\rho_2\rho_2`$, using (2.1).) In each term all points are connected to $`x_1`$ by edges of forests or by the factors $`v`$, so by Lemmas 1 and 2 the series of the integrals of $`|J|`$ over all of space is at most $`C`$, uniformly in $`\Lambda`$ and $`x_1`$. Let $`I`$ be the value for $`\Lambda=\mathbb R^3`$. If $`x_1`$ has distance at least $`R`$ from $`\partial\Lambda`$, then $`I_\Lambda(x_1)`$ and $`I`$ differ only by configurations in which some point has distance at least $`R`$ from $`x_1`$. So $`|I_\Lambda(x_1)-I|\le\epsilon(R)`$ with $`\epsilon(R)\to0`$ by dominated convergence, and $`\epsilon`$ does not depend on $`\Lambda`$. The points $`x_1`$ at distance less than $`R`$ from $`\partial\Lambda`$ have volume at most $`CR|\Lambda|^{2/3}`$ for $`R\le|\Lambda|^{1/3}`$, and there $`|I_\Lambda-I|\le 2C`$. Hence

```math
\Big||\Lambda|^{-1}\int_\Lambda I_\Lambda(x_1)dx_1-I\Big|\le\epsilon(R)+CR|\Lambda|^{-1/3},
```

and $`\Lambda\to\mathbb R^3`$, then $`R\to\infty`$, gives the limit $`I`$. For $`\mathrm{Var}_\Lambda(\sum h(x_i))=\int\rho_\Lambda h^2+\iint\omega_\Lambda(x,y)h(x)h(y)dxdy`$ with a fixed $`h`$ of compact support there is no boundary term, and dominated convergence is enough.

**Consequences.** With $`\chi=\rho+\int\omega`$ and $`\hat\omega`$ the Fourier transform, the limit of (3.2) is $`\int(\rho+\hat\omega(\xi))|\hat h|^2\ge c\int|\hat h|^2`$, so

(3.5) $`\rho+\hat\omega(\xi)\ge c\gt 0`$ for all $`\xi`$, and $`\chi\ge c`$, with one $`c`$ for all real $`(z,u)\in D_\tau`$ with $`z\ge z^\dagger/2`$.

The proof of (3.2) works for every real $`u`$ in the closed ball and every $`z\gt 0`$ with $`zc_\beta(u)e^{2\beta B+1}\lt 1`$, with a constant that depends on $`z`$ and $`u`$. Since $`z\partial_z\rho=\chi\gt 0`$, the density is strictly increasing in $`z`$ on this window. So $`z(u)`$ is the unique solution of $`\rho(z,u)=\rho_0`$ there. The function $`\rho(z,u)`$ is bounded and holomorphic along complex lines in $`D_\tau`$, hence holomorphic. By (3.5) at $`(z^\dagger,u^\dagger)`$ and the holomorphic implicit function theorem, after decreasing $`\tau`$, there is a holomorphic $`u\mapsto z(u)`$ on the complex $`V`$-ball $`\|u-u^\dagger\|_V\lt \tau`$ with $`\rho(z(u),u)=\rho_0`$, values within $`\tau/2`$ of $`z^\dagger`$, $`|\chi|\ge c`$, and it agrees with the activity of the problem for real $`u`$. From now on all functions are taken at $`z=z(u)`$. They are bounded by the same majorants and holomorphic along complex lines.

## 4. The Jacobian

**Lemma 5.** Let $`a(x)=\omega(x)+\frac12\int\omega_3(0,x,p)dp`$ and $`D=z\partial_z\rho_2=2\rho_2+\int C(12|3)dx_3`$ (at fixed $`u`$). Then $`D=2a+2\rho_0\chi`$. For real $`u`$ with $`\|u-u^\dagger\|_V\lt \tau/3`$ the map $`F`$ is Fréchet differentiable at $`u`$ in $`V`$ and $`A_u=-F'(u)=\beta(\rho_2+R^0_u)`$, where $`R_u^0`$ has the two representations, for radial $`v`$,

(4.1) $`R^0_uv(x)=\int[v(13)+v(23)]C(12|3)dx_3+\frac12\iint v(34)C(12|34)dx_3dx_4-\chi^{-1}D(x)\int av`$, $`x=x_1-x_2`$,

(4.2) $`R_u^0v=\tau_u*v+K_uv`$, $`\tau_u=2\rho_0\omega+\omega*\omega`$, with kernel $`k(x,x')=2\omega_3(0,x,x')+\frac12\int\omega_4(0,x,p,p+x')dp-\frac2\chi a(x)a(x')`$ of $`K_u`$.

Moreover $`A_u`$ is bounded and symmetric on $`L^2_{rad}`$, bounded on $`V_{rad}`$, with norms bounded uniformly in $`u`$, and there is one constant $`c\gt 0`$, the same for all real $`u`$ with $`\|u-u^\dagger\|_V\lt \tau/3`$, with

(4.3) $`\langle v,A_uv\rangle\ge c\,|v|_E^2`$ for $`v\in L^2_{rad}`$.

*Proof.* In a finite volume and at fixed $`z`$, differentiation of the Gibbs weights along $`u+sv`$, $`v\in V`$, gives

```math
-\tfrac1\beta\partial_v\rho_2(12)=v(12)\rho_2(12)+\int[v(13)+v(23)]\rho_3(123)dx_3+\tfrac12\iint v(34)[\rho_4(1234)-\rho_2(12)\rho_2(34)]dx_3dx_4 .
```

By (2.1) and (2.5) all integrals are dominated uniformly in $`\Lambda`$ and in small $`s`$, so the formula holds in the limit (at fixed $`x_1,x_2`$ the finite and the infinite expressions differ only by configurations with a point outside $`\Lambda`$, which tends to 0 by dominated convergence). Let $`\bar v=\int v`$. In the same way, $`-\frac1\beta\partial_v\rho=\int v(13)\rho_2(13)dx_3+\frac12\iint v(34)[\rho_3(134)-\rho\rho_2(34)]dx_3dx_4`$, and $`\rho_3(134)-\rho\rho_2(34)=C(34|1)`$ by (2.1). By translation invariance the last term is $`\frac12\int v(x)\int C(34|1)dx_1`$ at $`x=x_3-x_4`$. So the sum is exactly $`\frac12\int vD`$.

By (2.2), $`D=2\rho_2+\int\omega_3+2\rho\int\omega=2a+2\rho^2+2\rho\int\omega=2a+2\rho\chi`$. At fixed density, $`z`$ moves with $`\dot z/z=\beta\chi^{-1}\cdot\frac12\int vD=\beta(\chi^{-1}\int av+\rho\bar v)`$, because $`z\partial_z\rho=\chi`$. The derivative of $`\rho_2`$ gains $`D\dot z/z`$. In $`-\frac1\beta\partial_v\rho_2`$ the relations (2.1) produce the terms $`2\rho\bar v\rho_2+\rho\bar v\int C(12|3)dx_3=\rho\bar vD`$, which cancel $`-\rho\bar vD`$. This is (4.1).

Insert (2.2), (2.3) into (4.1). The terms without $`\omega_3(123)`$, $`\omega_4`$ are, for even $`v`$: from the first integral $`2\rho\,\omega*v+2\rho\int v\omega`$, from the second $`\omega*\omega*v+\rho\int v(x')\int\omega_3(0,p,p+x')dp\,dx'=\omega*\omega*v+2\rho\int v(a-\omega)`$, and from the third $`-\frac2\chi a\int av-2\rho\int av`$. The multiples of $`\int v\omega`$ and $`\int va`$ without a factor depending on $`x`$ cancel. This is (4.2).

*Kernel bounds.* By (2.4), (0.3), and $`\eta*\eta\le C\eta`$,

(4.4) $`|k(x,x')|\le C\eta(x)\,\ell(x,x')`$, $`\ell(x,x')=\eta(x')+\eta(x-x')+\eta(x+x')`$.

For $`a\otimes a`$ and for the trees on $`\{0,x,x'\}`$ that contain the edge $`0x`$ this is clear, and $`\eta(x')\eta(x-x')\le C\eta(x)(\eta(x')+\eta(x-x'))`$. For $`\omega_4(0,x,p,p+x')`$ consider the trees on the points $`1=0`$, $`2=x`$, $`3=p`$, $`4=p+x'`$. If the edge 12 is present and 34 is present, the third edge integrates over $`p`$ to a constant, giving $`C\eta(x)\eta(x')`$. If 12 is present and 34 is not, each of 3, 4 is joined to 1 or 2, and the integral over $`p`$ gives $`C\eta(x)\eta(x'+\sigma x)`$, $`\sigma\in\{0,\pm1\}`$. If 34 is present and 12 is not, the other two edges join 1 and 2 to $`\{3,4\}`$, the integral gives $`C\eta(x')\eta(x+\sigma x')`$, and (0.3) gives (4.4). If neither is present, the tree is a path with three edges in the cycle 1-3-2-4. Two consecutive edges join 1 and 2 through 3 or through 4, and (0.3) gives $`C\eta(x)`$ times a sum of $`\eta(p-\cdot)`$ at that point. The integral with the third edge gives $`C\eta(x)\ell(x,x')`$.

From (4.1) and (2.5), $`R^0_u`$ also has the kernel $`r_u(x,x')=e^{-\beta u(x)}\hat r_u(x,x')`$ with

(4.5) $`|\hat r_u(x,x')|\le C\ell(x,x')`$.

In fact, $`\hat C(12|3)`$ is bounded by $`\eta(13)+\eta(23)`$, which is $`\eta(x')+\eta(x\pm x')`$ if $`x'`$ is $`\pm(x_1-x_3)`$ or $`\pm(x_2-x_3)`$. For $`\hat C(12|34)`$ with $`x_4=x_3+x'`$, a forest with the edge 34 gives $`C\eta(x')`$, and a forest without it joins 3 and 4 to $`\{1,2\}`$ and gives $`C\eta(x'+\sigma x)`$. Finally $`D=e^{-\beta u}\cdot O(1)`$ and $`|a|\le C\eta`$.

Both bounds hold for complex $`u`$ in the $`\tau`$-ball, and $`\sup_x\|\ell(x,\cdot)\|_{1}+\sup_x\|\ell(x,\cdot)\|_{2}\lt \infty`$. So $`K_u`$ maps $`L^2`$ into $`V`$, $`R_u^0`$ maps $`L^2`$ into $`L^\infty`$ with $`|R_u^0v|\le CE\|v\|_2`$, the convolution is bounded on $`L^2`$ and $`V`$, and $`\rho_2`$ is bounded.

*Fréchet derivative.* Along $`u+sv`$, $`F(u+v)-F(u)=\int_0^1F'(u+sv)v\,ds`$ pointwise, with $`-F'`$ given by the formula above. By Lemma 6(iii) below, which uses only the formula and the bounds, $`\|F(u+v)-F(u)-F'(u)v\|_V\le C\|v\|_V^2`$.

*Symmetry and (4.3).* For bounded $`v`$ with compact support the finite-volume formula gives

```math
\mathrm{Var}_\Lambda(H_v)=\tfrac12\iint v(12)\big(-\tfrac1\beta\partial_v\rho_2\big)(12)dx_1dx_2,\qquad \mathrm{Cov}_\Lambda(H_v,N)=\tfrac12\iint v(12)\Big[2\rho_2(12)+\int(\rho_3-\rho_2\rho_1)dx_3\Big]dx_1dx_2 .
```

By the paragraph on thermodynamic limits in Section 3, after division by $`|\Lambda|`$ the limits are $`\frac12\langle v,G_zv\rangle`$, $`\frac12\int vD`$, and $`\chi`$ for $`\mathrm{Var}(N)`$, where $`G_z`$ is the operator at fixed $`z`$. The minimum over $`b`$ of the limit of $`|\Lambda|^{-1}\mathrm{Var}_\Lambda(H_v-bN)`$ is $`\frac12\langle v,G_zv\rangle-\chi^{-1}(\frac12\int vD)^2=\frac1{2\beta}\langle v,A_uv\rangle`$. The polarized form is symmetric. With (3.1) this gives $`\langle v,A_uv\rangle\ge2\beta c\int v^2e^{-\beta u}`$, and $`e^{-\beta u}\ge e^{-\beta\tau}E`$. The constant is uniform in $`u`$, because the one in (3.1) is, and $`z(u)\ge z^\dagger/2`$. Both sides are continuous on $`L^2`$, and such $`v`$ are dense. $`\square`$

**Remark (the rank one term in the literature).** Since $`z\partial_z\omega=D-2\rho\chi=2a`$ and $`z\partial_z\rho=\chi`$, the last term of $`k`$ is

```math
-\frac2\chi a(x)a(x')=-\frac{z}{2\,\partial_z\rho}\,\partial_z\omega(x)\,\partial_z\omega(x').
```

The displayed formula (10) of arXiv:2612.28304 (HTML version) has $`\beta`$ in place of $`z`$ in this prefactor. The derivation in the same paper, in the proof of its Theorem 5.9, has the prefactor $`z/(2\partial_z\rho)`$. So does the formula of arXiv:2204.09293 with derivatives in $`\mu`$, $`F'(u)`$ containing $`\frac{1}{2\partial_\mu\rho}\partial_\mu\omega\otimes\partial_\mu\omega`$, after $`\partial_\mu=\beta z\partial_z`$ and division by $`-\beta`$. We therefore read the $`\beta`$ in (10) as a misprint. The proof here does not depend on this, because $`k`$ is derived above. The checker compares the coefficient with exact derivatives.

**Lemma 6 (relative Lipschitz bounds).** Let $`u,u'`$ be real, in the $`V`$-ball of radius $`\tau/3`$ around $`u^\dagger`$, $`d=\|u-u'\|_V`$. Write $`A_u=M_u+R_u`$ with $`M_u=\beta\rho_{2,u}`$, $`R_u=\beta R^0_u`$. Then

- (i) $`cE\le M_u\le CE`$, $`|M_u-M_{u'}|\le CdE`$, $`\|\omega_u-\omega_{u'}\|_V\le Cd`$, $`\|\tau_u-\tau_{u'}\|_V\le Cd`$.
- (ii) $`|R_uv|\le CE\|v\|_2`$, $`|(R_u-R_{u'})v|\le CdE\|v\|_2`$ pointwise, $`\|K_uv\|_V\le C\|v\|_2`$, $`\|(K_u-K_{u'})v\|_V\le Cd\|v\|_2`$.
- (iii) $`\|A_u-A_{u'}\|\le Cd`$ in $`L(V)`$ and in $`L(L^2)`$.
- (iv) $`|\langle f,(A_u-A_{u'})g\rangle|\le Cd\,|f|_E|g|_E`$ for $`f,g\in L^2_{rad}`$.

*Proof.* Let $`Q_u`$ be one of $`y_u`$, $`\omega_u(x)`$, $`k_u(x,x')`$, $`\hat r_u(x,x')`$ at fixed arguments, and let $`q`$ be its majorant ($`C`$, $`C\eta`$, $`C\eta\ell`$, $`C\ell`$). For $`d\le\tau/6`$ the function $`s\mapsto Q_{u+s(u'-u)/d}`$ is holomorphic and bounded by $`q`$ for $`|s|\lt \tau/3`$. The Cauchy estimate gives $`|Q_u-Q_{u'}|\le Cdq`$. For $`d\gt \tau/6`$ this is trivial. Also $`|e^{-\beta u}-e^{-\beta u'}|\le CdE`$, and $`ce^{-\beta u}\le E\le Ce^{-\beta u}`$. With Lemma 3(ii), (4.4), (4.5) and (0.3) this gives (i), (ii), (iii). For $`L(L^2)`$ use Young for the convolution and the Hilbert-Schmidt norm for $`K`$.

(iv) The multiplication part follows from (i). Let $`\Delta=R_u-R_{u'}`$ with kernel averaged over rotations in both arguments, so that it is symmetric, because the operator is symmetric on radial functions. Let $`B_0=\{|x|\lt r_0\}`$. By (0.1), $`E\ge e^{-\beta C_1r_0^{-\alpha}}`$ outside $`B_0`$. Inside $`B_0`$ the function $`E`$ is positive but may be arbitrarily small, near the origin and possibly elsewhere, since the class gives no upper bound for $`u^\dagger`$ there. On $`B_0\times\mathbb R^3`$ the kernel is at most $`CdE(x)\bar\ell(x,x')`$, where $`\bar\ell`$ is the average of $`\ell`$, with $`\sup_x\|\bar\ell(x,\cdot)\|_2\le C`$ and $`\bar\ell\le C`$. On $`B_0\times B_0`$ symmetry gives the bound $`Cd\min(E(x),E(x'))\le CdE(x)^{1/2}E(x')^{1/2}`$. Split $`f=f_0+f_1`$, $`g=g_0+g_1`$ into the parts in $`B_0`$ and outside. Then
$`|\langle f_0,\Delta g_0\rangle|\le Cd\int_{B_0}E^{1/2}|f|\int_{B_0}E^{1/2}|g|\le Cd|f|_E|g|_E`$. Next, $`|\langle f_0,\Delta g_1\rangle|\le Cd\int_{B_0}E|f|\,\|g_1\|_2\le Cd|f|_E|g|_E`$, because $`E\le C`$ and $`E\ge c`$ outside $`B_0`$. The term $`\langle f_1,\Delta g_0\rangle`$ is the same by symmetry. For $`\langle f_1,\Delta g_1\rangle`$ use boundedness of $`\Delta`$ on $`L^2`$ with norm $`Cd`$ (by (iii) and (i)) and $`E\ge c`$ outside $`B_0`$. $`\square`$

## 5. Uniform bounds for the iteration

**Lemma 7 (convolution part).** Let $`\tau^\dagger=\tau_{u^\dagger}`$, $`A_\infty v=\beta(\rho_0^2v+\tau^\dagger*v)`$, $`\lambda\gt 0`$, $`P=\lambda(\lambda+A_\infty)^{-1}`$. Then $`P`$ is of the form $`Pv=p_0v+p*v`$ with $`p\in V`$, and in the algebra $`\mathcal A=\mathbb C I\oplus V`$ ($`I`$ is the unit, the product is convolution) with norm $`|p_0|+C_*'\|p\|_V`$, which bounds the operator norm on $`V`$, $`\sum_{j\ge0}\|P^j\|_{\mathcal A}\lt \infty`$. The same construction applies to $`\tau_u`$ for real $`u`$ in the $`\tau/3`$-ball.

*Proof.* By (0.3) $`\mathcal A`$ is a Banach algebra if $`C_*'`$ is large. *Spectral radius.* Let $`q=q_0I+g`$, $`g\in V`$. From (0.4) with $`|g|\le\|g\|_V\eta`$, the $`V`$-part of $`q^{*m}`$ has norm at most $`\sum_{i\ge1}\binom mi|q_0|^{m-i}i^{1+\alpha}\|g\|_V\|g\|_1^{i-1}\le m^{2+\alpha}\|g\|_V(|q_0|+\|g\|_1)^{m-1}`$. Apply this to $`q^{*n}`$ in place of $`q`$, and let first $`m\to\infty`$ and then $`n\to\infty`$. So the spectral radius of $`q`$ in $`\mathcal A`$ is at most the one in $`\mathbb C I\oplus L^1`$, which is $`\sup_\xi|q_0+\hat g(\xi)|`$ by Gelfand theory. *Inverse.* The symbol of $`\lambda+A_\infty`$ is $`b(\xi)=\lambda+\beta(\rho_0+\hat\omega(\xi))^2`$, since $`\rho_0^2+2\rho_0\hat\omega+\hat\omega^2=(\rho_0+\hat\omega)^2`$. By (3.5), $`\lambda+\beta c^2\le b\le b_1`$. The element $`1-b/b_1`$ of $`\mathcal A`$ has symbol in $`[0,1-(\lambda+\beta c^2)/b_1]`$, so its spectral radius is less than 1, the Neumann series converges in $`\mathcal A`$, and $`(\lambda+A_\infty)^{-1}\in\mathcal A`$. *Powers.* The symbol $`\lambda/b`$ of $`P`$ lies in $`(0,\lambda/(\lambda+\beta c^2)]`$, so the spectral radius of $`P`$ is less than 1. $`\square`$

**Lemma 8.** For real $`u`$ in the $`\tau/3`$-ball and $`\lambda\gt 0`$, $`\lambda+A_u`$ is invertible on $`V_{rad}`$.

*Proof.* It is injective on $`L^2_{rad}\supset V_{rad}`$ and invertible there, because $`A_u\ge0`$ is bounded. For $`h\in V`$ let $`e\in L^2`$ solve $`(\lambda+A_u)e=h`$. From $`(\lambda+M_u)e=h-R_ue`$ and Lemma 6(ii), $`e\in L^\infty`$. With $`A_{\infty,u}=\beta(\rho_0^2+\tau_u*)`$ we have $`(\lambda+A_{\infty,u})e=h-\beta\omega_ue-\beta K_ue\in V`$. By Lemma 7, $`e\in V`$. The inverse is bounded by the open mapping theorem. $`\square`$

**Error recursion.** Let $`e_k=u_k-u^\dagger`$, $`A_k=A_{u_k}`$, $`\bar A_k=\int_0^1A_{u^\dagger+se_k}ds`$, and $`M_k,R_k,\bar M_k,\bar R_k`$ in the same way. Then $`F(u_k)-F(u^\dagger)=-\bar A_ke_k`$, and

(5.1) $`(\lambda+A_k)(e_{k+1}-e_k)=-\bar A_ke_k`$, equivalently $`(\lambda+A_k)e_{k+1}=\lambda e_k+(A_k-\bar A_k)e_k`$.

Fix $`\lambda\gt 0`$. Let $`\eta_0\in(0,\min(\varepsilon,\tau/3))`$ be small, to be fixed below depending on $`\lambda`$ and the tuple only.

**Proposition 9.** If $`\eta_0`$ is small enough there is $`C_3`$ such that $`\|e_0\|_V\lt \delta`$ with $`C_3\delta\lt \eta_0`$ implies, for all $`k`$: $`\|e_k\|_V\le C_3\|e_0\|_V`$, $`\|e_k\|_2+\|e_k\|_\infty\le C_3\|e_0\|_V`$, and $`\sum_k|e_k|_E^2\lt \infty`$. More precisely, with $`\Phi_k=\|e_k\|_2^2+m_0|e_k|_E^2`$ for some $`m_0\in[0,1]`$ and some $`c_4\gt 0`$,

(5.2) $`\Phi_{k+1}+c_4|e_{k+1}|_E^2\le\Phi_k`$.

*Proof.* Put $`\delta_0=\|e_0\|_V`$. Assume $`\|e_j\|_V\le\eta_0`$ for $`j\le k`$. We prove the bounds for $`j\le k+1`$ with constants that do not depend on $`k`$. Then $`\|e_{k+1}\|_V\le C_3\delta_0\lt \eta_0`$ and the induction goes on.

*Energy.* Take the product of (5.1) with $`e_{k+1}`$, in the form $`\lambda(e_{k+1}-e_k)+A_ke_{k+1}=(A_k-\bar A_k)e_k`$. By (4.3) for $`u=u_k`$, whose constant does not depend on $`k`$, Lemma 6(iv), and $`\langle a-b,a\rangle\ge\frac12(\|a\|^2-\|b\|^2)`$,

```math
\tfrac\lambda2(\|e_{k+1}\|_2^2-\|e_k\|_2^2)+c|e_{k+1}|_E^2\le C\eta_0|e_k|_E|e_{k+1}|_E\le\tfrac{C\eta_0}2(|e_k|_E^2+|e_{k+1}|_E^2).
```

With $`m_0=C\eta_0/\lambda`$ this is $`\Phi_{k+1}+\frac2\lambda(c-C\eta_0)|e_{k+1}|_E^2\le\Phi_k`$. For $`\eta_0`$ small, $`m_0\le1`$ and (5.2) holds with $`c_4=c/\lambda`$. So $`\|e_{k+1}\|_2^2\le\Phi_0\le C\delta_0^2`$.

*Pointwise.* From (5.1), $`(\lambda+M_k)e_{k+1}=\lambda e_k+(M_k-\bar M_k)e_k+(R_k-\bar R_k)e_k-R_ke_{k+1}`$. Let $`S_k=\|e_k\|_2+\|e_{k+1}\|_2`$. By Lemma 6, with $`M_k\ge c_5E`$ and $`C\eta_0\le c_5/2`$,

(5.3) $`|e_{k+1}|\le\dfrac{\lambda+\frac12c_5E}{\lambda+c_5E}|e_k|+\dfrac{CE}{\lambda+c_5E}S_k=(1-\theta)|e_k|+C\theta S_k`$, $`\theta(x)=\dfrac{\frac12c_5E(x)}{\lambda+c_5E(x)}\in(0,\frac12)`$.

This is a convex combination, so $`\|e_{k+1}\|_\infty\le\max(\|e_0\|_\infty,C\max_{j\le k}S_j)\le C\delta_0`$.

*Weighted norm.* Write (5.1) as $`(\lambda+A_\infty)e_{k+1}=\lambda e_k+h_k`$ with

(5.4) $`h_k=(A_\infty-A_k)e_{k+1}+(A_k-\bar A_k)e_k`$, $`(A_\infty-A_k)e=-\beta\omega_{u_k}e+\beta(\tau^\dagger-\tau_{u_k})*e-\beta K_{u_k}e`$.

By Lemma 6 and (0.3), $`\|h_k\|_V\le C(\|e_{k+1}\|_\infty+\|e_{k+1}\|_2)+C\eta_0(\|e_{k+1}\|_V+\|e_k\|_V)`$. Iterating $`e_{k+1}=Pe_k+\lambda^{-1}Ph_k`$ from $`0`$, with $`N=\max_{j\le k+1}\|e_j\|_V`$, finite by Lemma 8,

```math
\|e_n\|_V\le\|P^n\|\delta_0+\lambda^{-1}\sum_{j\ge1}\|P^j\|\max_{i\lt n}\|h_i\|_V\le C\delta_0+C\eta_0N,\qquad n\le k+1 .
```

Hence $`N\le C\delta_0+C\eta_0N`$, and for $`C\eta_0\le\frac12`$ we get $`N\le2C\delta_0`$. $`\square`$

This proves the invariance of the ball and that the iteration is well defined for ever.

## 6. Convergence

*Condition (1).* By (5.2), $`|e_k|_E\to0`$. For $`\nu\gt 0`$ let $`Z_\nu=\{E\lt \nu\}`$. For $`\nu\lt e^{-\beta C_0r_0^{-\alpha}}`$ this set lies in $`\{|x|\le r_0\}`$. Since $`E\gt 0`$ off the origin, $`|Z_\nu|\to0`$ as $`\nu\to0`$. Then $`\|e_k\|_2^2\le\nu^{-1}|e_k|_E^2+\|e_k\|_\infty^2|Z_\nu|`$, so $`\limsup_k\|e_k\|_2^2\le C\delta^2|Z_\nu|`$ for every small $`\nu`$. Hence $`\|e_k\|_2\to0`$, and $`S_k\to0`$.

*Uniform convergence where $`E\ge\nu`$.* There $`\theta\ge\theta_\nu\gt 0`$, and (5.3) gives $`\sup_{\{E\ge\nu\}}|e_{k+1}|\le(1-\theta_\nu)\sup_{\{E\ge\nu\}}|e_k|+CS_k`$. So

(6.1) $`\sup_{\{E\ge\nu\}}|e_k|\to0`$ for every $`\nu\gt 0`$.

*Weighted convergence at infinity.* For a sequence $`(f_k)`$ bounded in $`V`$ with $`\|f_k\|_2\to0`$ let $`p(f)=\limsup_k\sup_{|x|\ge r_0}w|f_k|`$. If $`q=q_0I+g\in\mathcal A`$, then

(6.2) $`p(q*f)\le\|q\|_{\mathcal A}\,p(f)`$, and $`p(g_k*f_k)\le C_*\limsup_k\|g_k\|_V\,p(f)`$ for bounded sequences $`g_k\in V`$.

In fact, split $`f_k`$ into its parts in and outside $`\{|x|\lt r_0\}`$. The first part tends to 0 in $`L^1`$, and $`\|g*f\|_V\le C\|g\|_V\|f\|_1`$ for $`f`$ supported in this ball, because $`w(x)\le Cw(x-y)`$ for $`|y|\le r_0`$. For the second part use (0.3). Moreover $`\|q*f_k\|_2\to0`$, so (6.2) can be iterated. The sequence $`e_k`$ is admissible, and so is $`h_k`$, since $`\|h_k\|_2\le C S_k\to0`$ and $`h_k`$ is bounded in $`V`$. We estimate $`p(h)`$ from (5.4). The term $`\omega_{u_k}e_{k+1}`$ has $`p=0`$, because $`w|\omega_{u_k}|\le C`$ and $`\sup_{|x|\ge r_0}|e_{k+1}|\to0`$ by (6.1). The terms with $`K`$ have $`p=0`$ by Lemma 6(ii). The convolution differences, and the multiplication part of $`A_k-\bar A_k`$, contribute at most $`C\eta_0p(e)`$ by Lemma 6(i) and (6.2). So $`p(h)\le C\eta_0p(e)`$. From $`e_{k+n}=P^ne_k+\lambda^{-1}\sum_{j=1}^{n}P^{j}h_{k+n-j}`$ and (6.2),

```math
p(e)\le\|P^n\|_{\mathcal A}\,p(e)+\lambda^{-1}\sum_{j\ge1}\|P^j\|_{\mathcal A}\,C\eta_0\,p(e).
```

Choose $`n`$ with $`\|P^n\|_{\mathcal A}\le\frac14`$, and let $`\eta_0`$ be so small that the second factor is at most $`\frac14`$. This is one more condition on $`\eta_0`$ that depends on $`\lambda`$ and the tuple only. Since $`p(e)\lt \infty`$, $`p(e)=0`$. Together with (6.1),

(6.3) $`\sup_{\{E\ge\nu\}}w|e_k|\to0`$ for every $`\nu\gt 0`$.

*Condition (2).* $`F(u_k)-F(u^\dagger)=-\bar A_ke_k=-\bar M_ke_k-\beta\bar\tau_k*e_k-\beta\bar K_ke_k`$ with averaged coefficients. By Lemma 6(ii), $`\|\bar K_ke_k\|_V\le C\|e_k\|_2\to0`$. The bound behind (6.2) gives $`\|\bar\tau_k*e_k\|_V\le C\int_{|x|\lt r_0}|e_k|+C\sup_{|x|\ge r_0}w|e_k|\to0`$. Finally $`w|\bar M_ke_k|\le CwE|e_k|`$ is at most $`C\nu\delta`$ on $`Z_\nu`$, and tends to 0 uniformly on $`\{E\ge\nu\}`$ by (6.3). So $`\limsup_k\|\bar M_ke_k\|_V\le C\nu\delta`$ for every small $`\nu`$, and the limit is 0.

The last statement of Theorem 1 is (6.3). $`\square`$

## 7. Rate

*Proof of Theorem 2.* (a) From (5.1), $`\lambda(e_{k+1}-e_k)=-A_k(e_{k+1}-e_k)-\bar A_ke_k`$. By Lemma 6(i), (ii) and Proposition 9 the right side is at most $`CE(x)\delta`$ pointwise. So

(7.1) $`|e_k(x)-e_0(x)|\le C_6\,k\,\delta\,E(x)`$, with $`E(x)\le e^{-\beta c_0|x|^{-\alpha}}`$ for $`|x|\le r_0`$.

Let $`e_0=\gamma\delta1_{\{|x|\lt 1\}}`$ with $`\gamma=2^{-1-\alpha/2}`$, so $`\|e_0\|_V\lt \delta`$. For $`|x|\le r_k:=\min(1,r_0,(\beta c_0/\log(2C_6(k+2)/\gamma))^{1/\alpha})`$ (with $`C_6`$ large enough that the logarithm is positive) we get $`C_6kE(x)\le\gamma/2`$ and $`|e_k(x)|\ge\gamma\delta/2`$. So $`\|e_k\|_2\ge\frac{\gamma\delta}2|B_{r_k}|^{1/2}\ge c(\log(k+2))^{-3/(2\alpha)}`$. If $`|e_0|\ge s`$ near the origin, (7.1) with $`k`$ fixed and $`x\to0`$ gives $`\|e_k\|_V\ge s`$.

(b) On $`\{r\le|x|\}`$ we have $`E\ge E_r:=c\,e^{-\beta C_2r^{-\alpha_1}}`$ for $`r\le r_0`$. So $`\Phi_{k+1}\le C\delta^2r^3+CE_r^{-1}|e_{k+1}|_E^2`$. With $`b=C\delta^2r^3`$, (5.2) gives $`(1+c'E_r)(\Phi_{k+1}-b)\le\Phi_k-b`$. Fix $`n`$ large and choose $`r`$ by $`\beta C_2r^{-\alpha_1}=\frac12\log n`$. Then $`E_r=cn^{-1/2}`$, and after $`n`$ steps $`\Phi_n\le b+(1+c''n^{-1/2})^{-n}\Phi_0\le C\delta^2\big((\log n)^{-3/\alpha_1}+e^{-c'''\sqrt n}\big)`$. This is (b), after enlarging $`C`$ for small $`n`$. By the lower bound on $`u^\dagger`$, $`\alpha_1\ge\alpha`$. $`\square`$

## 8. Which hypotheses are used, and what stays open

- The proof uses (0.1) and (0.2) only. The factor $`1/(1+e)`$ in the hypothesis of the problem is not needed. Radial symmetry is used only through evenness and rotation averages.
- The class gives no upper bound for $`u^\dagger`$ on $`0\lt |x|\le r_0`$. This is why the limits are taken on the sets $`\{E\ge\nu\}`$.
- $`\lambda\gt 0`$ is arbitrary. The radius $`\delta`$ depends on $`\lambda`$ and on the tuple, and no explicit value is given.
- Convergence of $`u_k`$ in the $`V`$-norm is false in general, by Theorem 2(a). The problem does not ask for it.
- The program verify.py tests finite analogues only. This text is the proof.
- Open: explicit $`\delta`$, global convergence from arbitrary $`u_0`$ in the class, noisy data, and densities outside the Ruelle window.
