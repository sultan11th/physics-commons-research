# The continuum limit of the 2D O(3) lattice model does not depend on the boundary, with explicit lengths

Contents: 0 Results. 1 Notation and input. 2 Correlation inequalities. 3 Stochastic orders. 4 Gaps. 5 Decay for aligned boundaries.
6 Two transfer lemmas. 7 The two-scale proposition. 8 Influence through a ring. 9 Mixing when signs are summed, regions of any shape. 10 Boxes with arbitrary boundary spins.
11 Regions of any shape (Theorem A). 12 Strong mixing in rectangles. 13 Block dynamics (Theorems B and C). 14 Zero-free regions (Theorem D). 15 Infinite volume (Theorem E).
16 The periodic state (Theorem 4). 17 Ferromagnetic outsides (Theorem 3). 18 Loss of the tilt with an explicit length. 19 Regions of any shape with an explicit length (Theorem 1). 20 The continuum limit (Theorem 2). 21 Obstacles to a shorter length. 22 Remarks, scope, and what stays open.

## 0. Results

Spins $`s_x\in S^{N-1}`$ sit on $`\mathbb Z^2`$. Each edge $`e=xy`$ has a strength $`J_e\in[0,\beta]`$, and the weight is $`\exp(\sum_eJ_e\,s_x\cdot s_y)`$ with respect to the product of uniform measures. $`|x|`$ is the sup norm.
For finite $`U\subset\mathbb Z^2`$ and $`\zeta\in(S^{N-1})^{U^c}`$ let $`P^\zeta_U`$ be the Gibbs measure in $`U`$ with outside spins $`\zeta`$, and $`P_U`$ the one with free boundary. $`\|\mu-\mu'\|=\sup_F|\mu(F)-\mu'(F)|`$, the supremum over measurable $`0\le F\le1`$, is the total variation distance, and $`\mu|_A`$ is the law of the spins in $`A`$.

### 0.1 Constants that do not depend on the temperature ($`N=3`$, all $`J_e=\beta\ge1`$)

Let $`\mu_\beta`$ be a limit of the periodic states on $`(\mathbb Z/2M\mathbb Z)^2`$ and $`m(\beta)\ge0`$ the decay rate of $`\mu_\beta(s_0\cdot s_x)`$ along an axis (Lemma 17). The only hypothesis is

```math
\textbf{(M)}\qquad m(\beta)\gt 0 .
```

Put $`\xi=1/m(\beta)`$, $`\hat\xi=2+\xi`$. The constants $`C,c,\kappa\gt 0`$ in Theorems 1 to 3 are absolute. They depend on nothing, also not on $`\beta`$. Their values are not computed. They are very large: the constant $`C`$ in $`\ell(\beta)`$ comes with a factor of order $`10^{21}`$ or larger (Section 22, item 5).

**Theorem 1 (every boundary is forgotten, with an explicit length).** There is a length $`\ell(\beta)\le C\hat\xi^2(\log\hat\xi)^4`$ such that under (M), for all finite $`U`$, all $`A\subset U`$ and all $`\zeta,\zeta'`$,

```math
\|P^\zeta_U|_A-P^{\zeta'}_U|_A\|\le C\,\ell(\beta)^\kappa\sum_{a\in A}e^{-c\,\mathrm{dist}(a,U^c)/\ell(\beta)} ,
```

and the same with $`P_U`$ in place of $`P_U^{\zeta'}`$. So $`\mu_\beta`$ is the only Gibbs measure.

**Theorem 2 (one continuum limit).** Let $`\beta_k\to\infty`$ with (M), and let $`\Psi_\beta`$ be the spin field in the canonical normalisation (rescaled by the second-moment correlation length $`\xi_\beta`$, amplitude $`1/(\xi_\beta\sqrt{\chi_\beta})`$, Section 20). Let $`U_k\supset B_{L_k}`$ be finite, $`L_k/(\ell(\beta_k)\log\hat\xi_k)\to\infty`$, with arbitrary outside spins. Then all $`n`$-point functions of the fields in $`U_k`$ and in $`\mu_{\beta_k}`$, as distributions on $`(\mathbb R^2)^n`$, differ by less than any power of $`1/\hat\xi_k`$, and so do the joint laws for compactly supported test functions in total variation. So if the continuum limit exists for one choice of regions and boundary spins, it exists for all, and it is the same.

**Theorem 3 (the correlation length suffices for many boundaries).** Under (M), if all $`\zeta_y`$ lie in one octant (for instance in one spherical cap of angular radius 35 degrees), or for the free or a periodic boundary, Theorem 1 holds with $`\xi`$ in place of $`\ell(\beta)`$ in the exponent: the distance to $`\mu_\beta`$ on $`A`$ is at most $`C\hat\xi^\kappa\sum_{a\in A}e^{-c\,\mathrm{dist}(a,U^c)/\xi}`$.

**Theorem 4 (three independent inputs).** (M) follows from any one of: the free-decay theorem of OpenAI (called (D) in Section 1), formula (1.3) of Ding, Huang and Yang (arXiv:2611.04908), and, for large $`\beta`$, Proposition 2.1 of the O(3) manuscript of OpenAI (4 October 2026). In the other direction, (M) gives $`0\le\langle s_0\cdot e\rangle^e_{B_n}\le\frac{4\beta}3(2n+1)e^{-mn}`$ for the constant boundary $`e`$, and the rate $`m`$ is exact. Also $`\beta\le C\log\hat\xi`$.

*Lengths in $`\beta`$.* Zhang (Zenodo 25665905) states that $`m(\beta)`$ is asymptotic to a constant times $`\beta e^{-2\pi\beta}`$. Given this, $`\ell(\beta)\le C\beta^2e^{4\pi\beta}`$ and $`\xi\le C\beta^{-1}e^{2\pi\beta}`$ for large $`\beta`$ (Corollary 2 in Section 20).

*With the O(3) manuscript.* It states the existence and the properties of the canonical limit of the periodic states as $`\beta\to\infty`$. If this is correct, then the limit for every boundary condition in Theorem 2 exists, and it is that field, with its mass gap and its nonzero connected four-point function. We did not check that manuscript, and this text is no verification of it.

### 0.2 Fixed temperature ($`N=3`$ and $`N=4`$)

Theorems A to F below depend on (D), which is not refereed as far as we know. Its finite-volume form has a public Lean proof, which we did not run. Everything else is proved here or is standard.
In Theorems A to D, $`N\in\{3,4\}`$ and $`\beta\lt \infty`$ are fixed, the strengths $`J_e\in[0,\beta]`$ are arbitrary, and the constants $`C,c,r\gt 0`$ depend on $`N`$ and $`\beta`$ only (on $`R`$ too in Theorem D).

**Theorem A (every boundary condition is forgotten, in regions of any shape).** For all finite $`U`$, all $`A\subset U`$ and all $`\zeta,\zeta'`$,

```math
\|P^\zeta_U|_A-P^{\zeta'}_U|_A\|\le C\sum_{x\in A}e^{-c\,\mathrm{dist}(x,U^c)}.
```

The same holds with $`P_U`$ in place of $`P_U^{\zeta'}`$.

**Theorem B (strong mixing).** Let $`V`$ be a rectangle with any side lengths, and let $`\zeta,\zeta'`$ differ only on a set $`Y\subset V^c`$ of neighbours of $`V`$. There is a coupling $`(s,s')`$ of $`P^\zeta_V`$ and $`P^{\zeta'}_V`$ with

```math
P(s_x\ne s'_x)\le C\sum_{y\in Y}e^{-c|x-y|}\quad\text{for all }x\in V.
```

So a change of the boundary at $`y`$ is felt only near $`y`$, also along the boundary itself.

**Theorem C (fast relaxation).** For every rectangle $`V`$, every $`\zeta`$ and every $`f\in L^2(P^\zeta_V)`$, $`\mathrm{Var}(f)\le C\sum_{x\in V}E[\mathrm{Var}_x(f)]`$, where $`\mathrm{Var}_x`$ is the variance in $`s_x`$ given all other spins. For smooth $`f`$ also $`\mathrm{Var}(f)\le C\sum_{x\in V}E|\nabla_{s_x}f|^2`$. So the single-spin heat bath dynamics and the Langevin dynamics of the spins relax at a rate bounded below uniformly in the size of $`V`$ and in $`\zeta`$.

**Perturbations.** Let $`R\ge1`$. A *perturbation of range $`R`$* is a family $`\Phi=(\Phi_X)`$ of bounded measurable complex functions $`\Phi_X`$ of $`s_X`$, for finite $`X\subset\mathbb Z^2`$ of diameter at most $`R`$. Put $`\|\Phi\|=\sup_x\sum_{X\ni x}\|\Phi_X\|_\infty`$ and

```math
Z^\zeta_V(\Phi)=\int\exp\Big(\sum_eJ_e\,s_x\cdot s_y+\sum_{X\cap V\ne\emptyset}\Phi_X\Big)\prod_{x\in V}ds_x ,\qquad \omega^\zeta_{V,\Phi}(f)=\frac1{Z^\zeta_V(\Phi)}\int f\,e^{(\dots)}\prod ds_x .
```

Here $`e`$ runs over the edges with an end in $`V`$, and spins outside $`V`$ are those of $`\zeta`$. Free boundary is the case of strength zero on the edges that leave $`V`$.

**Theorem D (no zeros near the real model).** For every $`R`$ there is $`r\gt 0`$ such that for all rectangles $`V`$, all $`\zeta`$ and all complex $`\Phi`$ of range $`R`$ with $`\|\Phi\|\lt r`$: $`Z^\zeta_V(\Phi)\ne0`$, $`|\log Z^\zeta_V(\Phi)-\log Z^\zeta_V(0)|\le C|V|\|\Phi\|`$, and $`|\omega^\zeta_{V,\Phi}(f)|\le C^{1+|A|}\|f\|_\infty`$ for $`f`$ depending on $`s_A`$. If $`\zeta,\zeta'`$ differ only at distance at least $`d`$ from $`A`$, then $`|\omega^\zeta_{V,\Phi}(f)-\omega^{\zeta'}_{V,\Phi}(f)|\le C^{1+|A|}\|f\|_\infty e^{-cd}`$. The first three statements hold also on tori with sides at least some $`L_0(N,\beta,R)`$. There $`\Phi`$ is a family of functions on the torus, with the same norm and range.

**Theorem E (no phase transition of any order).** Let $`N\in\{3,4\}`$ and $`J_e=\beta`$ for all edges.
1. The pressure $`p(\beta)`$ is real analytic on $`[0,\infty)`$, and it extends to a real analytic function on $`\mathbb R`$. For every bounded local observable $`f`$ the mean $`\langle f\rangle_\beta`$ in the infinite-volume Gibbs measure is real analytic in $`\beta\in[0,\infty)`$.
2. The same holds jointly in $`\beta`$ and in the parameters of any finite number of translation-invariant perturbations of finite range, in a neighbourhood of zero whose size depends on $`\beta`$ and the range. Examples are a magnetic field, an anisotropy, a next-nearest-neighbour coupling, or a four-spin term. For such small real perturbations the infinite-volume Gibbs measure is unique, and covariances of local observables decay exponentially.
3. For every $`\beta_1\lt \infty`$ there is $`C`$ with $`|p^{(n)}(\beta)|\le C^nn!`$ for all $`n\ge1`$ and $`\beta\in[0,\beta_1]`$. So energy, specific heat, susceptibility (at zero field) and all higher derivatives are finite and smooth in the temperature.

**Theorem F (constant boundary from free decay).** Let $`A,m`$ be the constants in (D). If all outside spins of $`B_L=\{|x|\le L\}`$ equal $`e`$, then $`0\le\langle s_0\cdot e\rangle^{e}_{B_L}\le\frac{4\beta A}N(2L+1)e^{-mL}`$ for $`N\in\{3,4\}`$ and all strengths in $`[0,\beta]`$.

The constants in Theorems A to E are not computed. In these theorems the rates are positive for each $`\beta`$. Their behaviour as $`\beta\to\infty`$ is the subject of Theorems 1 to 3, for $`N=3`$ and equal strengths.

## 1. Notation and input

**Input (D).** (OpenAI, *Exponential decay in two-dimensional classical O(n) models*, 23 September 2026, Theorem 1.1. The Lean scope file `lean/docs/215.md` describes the same finite-volume statement.) For $`n\ge3`$ and $`\beta\lt \infty`$ there are $`A,m\gt 0`$ with $`0\le\langle s_x\cdot s_y\rangle\le Ae^{-m|x-y|}`$ for every finite subgraph of $`\mathbb Z^2`$ with free boundary and all strengths in $`[0,\beta]`$. We use it for $`n=3`$ and $`n=4`$. (The source uses the Euclidean norm, which is at least the sup norm.)

**Conventions.** $`C,c\gt 0`$ depend on $`N`$ and $`\beta`$ only and may change from line to line. $`B_n(z)=\{|x-z|\le n\}`$ for real $`n\ge0`$. $`y\sim x`$ means neighbours. $`D^+`$ is $`D`$ together with its neighbours. $`e_1,\dots,e_N`$ is the standard basis, and $`P^e_D`$ is the measure on finite $`D`$ with all outside neighbours equal to $`e\in S^{N-1}`$. An edge "of $`D`$" has at least one end in $`D`$ when a boundary is present, and both ends in $`D`$ when it is free. "Law $`\nu`$ is below $`\nu'`$" means $`\nu(\varphi)\le\nu'(\varphi)`$ for all bounded increasing $`\varphi`$. Conditional laws are regular conditional laws, and statements about them are meant for almost every condition.

**Moduli.** $`M_x=(|s^1_x|,\dots,|s^N_x|)`$. Given $`M`$, the signs $`\sigma^i_x`$ of $`s^i_x`$ form $`N`$ independent Ising models, where copy $`i`$ has couplings $`J_{xy}|s^i_x||s^i_y|`$.
For an environment $`\alpha\in[0,1]^D`$ we write $`\langle\cdot\rangle^{+}_{D,\alpha}`$ for the Ising model on $`D`$ with couplings $`J_{xy}\alpha_x\alpha_y`$, boundary signs $`+`$ and boundary modulus $`1`$, and $`\langle\cdot\rangle^f_{D,\alpha}`$ for the free one.

**First layer.** For $`N=3`$ put $`X_x=|s^3_x|`$ and $`s_x=(r_x\cos\theta_x,r_x\sin\theta_x,\pm X_x)`$ with $`r=\sqrt{1-X^2}`$. Under the uniform measure $`X`$, the sign and $`\theta`$ are independent, and $`X`$ and $`\theta`$ are uniform.
For $`N=4`$ put $`X_x=|(s^1_x,s^2_x)|`$ and $`s_x=(X_x\cos\theta_x,X_x\sin\theta_x,X'_x\cos\theta'_x,X'_x\sin\theta'_x)`$ with $`X'=\sqrt{1-X^2}`$. Then $`X^2`$, $`\theta,\theta'`$ are independent and uniform.
Given $`X`$, the model is a product of an XY model in environment $`r`$ and an Ising model in environment $`X`$ ($`N=3`$), or of two XY models in environments $`X`$ and $`X'`$ ($`N=4`$). "XY model in environment $`\rho\in[0,1]^D`$" means angles with weight $`\exp\sum J_{xy}\rho_x\rho_y\cos(\theta_x-\theta_y)`$. We write $`\rho^{(p)}(X)`$ for the XY environments: $`\rho^{(1)}=\sqrt{1-X^2}`$ for $`N=3`$, and $`\rho^{(1)}=X`$, $`\rho^{(2)}=\sqrt{1-X^2}`$ for $`N=4`$.
We write $`\langle\cdot\rangle^{al}_{D,\rho}`$ for the XY model on $`D`$ with *aligned* boundary, that is $`\theta=0`$ and $`\rho=1`$ on the outside neighbours, and $`\langle\cdot\rangle^{f}_{D,\rho}`$ for the free one. Put

```math
t_x^{D}(\rho)=\langle\cos\theta_x\rangle^{al}_{D,\rho}.
```

**Even outside.** Let $`D`$ be finite. An *even outside* for $`D`$ consists of numbers $`m^i_y\in[0,1]`$ for the outside neighbours $`y`$ and $`i\le N`$ with $`\sum_i(m^i_y)^2\le1`$ for each $`y`$, and for each $`i`$ of a law $`\pi_i`$ of signs $`(\sigma^i_y)_y`$ that is a marginal of some Ising model on a finite graph with couplings $`\ge0`$ and no field. $`\mathcal U(D)`$ is the set of laws of spins on $`D`$ with density proportional to

```math
\sum_{\sigma}\prod_i\pi_i(\sigma^i)\exp\Big(\sum_{xy,\ x,y\in D}J_{xy}s_x\cdot s_y+\sum_{xy,\ x\in D,y\notin D}J_{xy}\sum_is^i_xm^i_y\sigma^i_y\Big).
```

The same words are used for one XY model in an environment $`\rho`$, with $`s^1=\rho\cos\theta`$, $`s^2=\rho\sin\theta`$. Three facts follow from the definition. (E1) $`P_D\in\mathcal U(D)`$ (take $`m=0`$), and $`P_\Lambda`$ given $`M_{\Lambda\setminus D}`$, restricted to $`D`$, is in $`\mathcal U(D)`$. (E2) If $`\mu\in\mathcal U(D)`$ and $`D'\subset D`$, then $`\mu`$ given $`M_{D\setminus D'}`$, restricted to $`D'`$, is in $`\mathcal U(D')`$, because after the edges inside $`D'`$ are removed the signs of copy $`i`$ outside $`D'`$ form an Ising model with couplings $`\ge0`$. (E3) For $`\mu\in\mathcal U(D)`$, given $`X_D`$, the layers are independent XY models (and for $`N=3`$ one Ising model) with even outside. Bounds below that hold for every even outside hold also for mixtures over even outsides.

**FK bonds.** For an Ising model with couplings $`K_{xy}\ge0`$ and signs $`\sigma`$, open each edge with $`\sigma_x=\sigma_y`$ independently with probability $`p_{xy}=1-e^{-2K_{xy}}\le2K_{xy}`$. All boundary sites with sign $`+`$ and modulus 1 are identified to one vertex $`g`$. Then $`\langle\sigma_x\rangle^+=P(x\leftrightarrow g)`$, $`\langle\sigma_x\sigma_y\rangle=P(x\leftrightarrow y)`$, and the bond configuration $`\omega`$ has weight $`\prod_{open}(e^{K}-e^{-K})\prod_{closed}e^{-K}\,2^{k(\omega)}`$, where $`k`$ counts clusters without $`g`$. We use the standard facts for this random-cluster measure with $`q=2`$: positive association, monotonicity in $`p`$, and that given the other edges an edge is open with probability at most $`p`$ (Duminil-Copin, arXiv:1707.00520, Section 1.3). *Copy $`i`$ bonds* are the bonds for $`\sigma^i`$ given $`M`$.

**FKG.** A positive density $`h`$ on a product of intervals with $`h(u\vee v)h(u\wedge v)\ge h(u)h(v)`$ is called FKG. Its law is positively associated. If $`h`$ is FKG and $`h_1/h`$ is increasing, then the law of $`h`$ is below that of $`h_1`$, because $`\int\varphi h_1/\int h_1=E_h[\varphi\,h_1/h]/E_h[h_1/h]\ge E_h[\varphi]`$. If $`h_1/h`$ is decreasing, the law of $`h_1`$ is below that of $`h`$ in the same way.

## 2. Correlation inequalities

*Credits.* The results of this section are known. Lemma 1(b) is due to Ginibre (Commun. Math. Phys. 16, 1970) and Lemma 1(a), in a slightly different form, to Messager, Miracle-Sole and Pfister (Commun. Math. Phys. 58, 1978). We could not open these two papers. We read the statement and proof of the second result in the appendix of arXiv:2109.01617 (Theorem 7.1 there), and the first in arXiv:2611.01532 (Lemma 2.5 there). Lemma 1(c) is Griffiths' inequality in a standard form. For $`N=3`$, Lemma 2(b) is Lemma 2 of Campbell and Chayes (J. Phys. A 31, 1998, L255). For the XY model, FKG properties of the moduli are in Chayes (Commun. Math. Phys. 197, 1998, Proposition A.1) and in arXiv:2611.04908 (Theorem 2.14). We include short proofs so that the exact form used here can be checked.

**Lemma 1.** (a) *XY.* Let $`H(\theta)=\sum_kJ_k\cos(m_k\cdot\theta-\varphi_k)`$ with $`J_k\ge0`$, $`m_k\in\mathbb Z^D`$ and real phases. For every $`m\in\mathbb Z^D`$ and every real $`\varphi_0`$, $`\langle\cos(m\cdot\theta-\varphi_0)\rangle_{\varphi}\le\langle\cos(m\cdot\theta)\rangle_{\varphi=0}`$.
(b) *XY.* For $`\varphi=0`$, $`\langle\cos(m\cdot\theta)\rangle\ge0`$ and it is increasing in each $`J_k`$.
(c) *Ising.* With couplings $`K\ge0`$ and fields $`h`$ of any sign, $`|\langle\sigma_A\rangle_h|\le\langle\sigma_A\rangle_{|h|}`$, and $`\langle\sigma_A\rangle_{|h|}`$ is nonnegative and increasing in $`K`$ and $`|h|`$.

*Proof.* (a) Take independent copies, $`\theta`$ with all phases zero and $`\theta'`$ with phases $`\varphi`$. Up to the positive factor $`1/(ZZ')`$ the difference of the two sides is $`\int\!\!\int(\cos(m\cdot\theta)-\cos(m\cdot\theta'-\varphi_0))\,e^{\sum J_k[\cos(m_k\cdot\theta)+\cos(m_k\cdot\theta'-\varphi_k)]}`$.
Substitute $`\theta=u+v`$, $`\theta'=u-v`$. The map $`(u,v)\mapsto(u+v,u-v)`$ is a surjective homomorphism of the torus, so it preserves Haar measure. Then
$`\cos(m_k\cdot\theta)+\cos(m_k\cdot\theta'-\varphi_k)=2\cos(m_k\cdot u-\varphi_k/2)\cos(m_k\cdot v+\varphi_k/2)`$ and $`\cos(m\cdot\theta)-\cos(m\cdot\theta'-\varphi_0)=-2\sin(m\cdot u-\varphi_0/2)\sin(m\cdot v+\varphi_0/2)`$.
Expand the exponential. Each term is a nonnegative constant times $`-2\,S\,S'`$ with $`S=\int\prod_j\cos(m_{k_j}\cdot u-\varphi_{k_j}/2)\sin(m\cdot u-\varphi_0/2)du`$ and $`S'=\int\prod_j\cos(m_{k_j}\cdot v+\varphi_{k_j}/2)\sin(m\cdot v+\varphi_0/2)dv`$. The change $`v\to-v`$ turns each cosine into $`\cos(m_{k_j}\cdot v-\varphi_{k_j}/2)`$ and the sine into $`-\sin(m\cdot v-\varphi_0/2)`$, so $`S'=-S`$. So each term is $`2S^2\ge0`$.
(b) This is Ginibre's inequality. Nonnegativity follows by expanding the exponential into products of cosines, whose integrals are nonnegative. The derivative in $`J_k`$ is the covariance of two cosines, equal to $`\frac12\langle(\cos m\cdot\theta-\cos m\cdot\theta')(\cos m_k\cdot\theta-\cos m_k\cdot\theta')\rangle`$ for two copies with zero phases. The same substitution turns each term of the expansion into $`\frac12\cdot4\,(\int\prod\cos(m_{k_j}\cdot u)\sin(m\cdot u)\sin(m_k\cdot u)du)^2\ge0`$.
(c) Let $`\sigma`$ have fields $`|h|`$ and $`\sigma'`$ have fields $`h`$, independent, and write $`\sigma'=\sigma\tau`$. Then $`\sigma_A\mp\sigma'_A=\sigma_A(1\mp\tau_A)`$ and the exponent is $`\sum K_{xy}\sigma_x\sigma_y(1+\tau_x\tau_y)+\sum\sigma_x(|h_x|+h_x\tau_x)`$. For fixed $`\tau`$ all coefficients are nonnegative, so the sum over $`\sigma`$ of $`\sigma_A`$ times the exponential is nonnegative. The rest is the first and second Griffiths inequality. $`\square`$

*Remark 1.* Frozen spins are covered. A frozen outside neighbour with angle $`\psi`$ and modulus $`\rho_y`$ gives the term $`J\rho_x\rho_y\cos(\theta_x-\psi)`$. By (a) and (b), for every law of outside angles and every outside modulus in $`[0,1]`$,

```math
\langle\cos(\theta_x-\theta_y)\rangle_{D,\rho}\le\langle\cos(\theta_x-\theta_y)\rangle^{al}_{D,\rho},\qquad \langle\cos\theta_x\rangle_{D,\rho}\le\langle\cos\theta_x\rangle^{al}_{D,\rho}.\tag{2.1}
```

We also need the observable of an edge that leaves $`D`$. Let $`x\in D`$ and $`y\notin D`$, and let the outside angles $`\psi`$ and moduli in $`[0,1]`$ be frozen or have any joint law with the angles in $`D`$ such that, given the outside, the angles in $`D`$ follow the XY model with this outside. Then

```math
\langle\cos(\theta_x-\psi_y)\rangle_{D,\rho}\le\langle\cos\theta_x\rangle^{al}_{D,\rho}.\tag{2.2}
```

Given the outside this is (a) with $`m\cdot\theta=\theta_x`$ and $`\varphi_0=\psi_y`$, followed by (b) to raise the outside moduli to 1. Then average over the outside.
Also $`t^D_x(\rho)`$ is increasing in $`\rho`$ and decreasing in $`D`$ (condition on the angles outside the smaller set and use (2.1)), and it can only decrease when some couplings are lowered.

**Lemma 2 (FKG of the layers).** (a) For free or aligned XY models, $`\partial_{\rho_x}\partial_{\rho_y}\log Z(\rho)\ge0`$ for $`x\ne y`$. For the Ising model with free or $`+`$ boundary, $`\partial_{\alpha_x}\partial_{\alpha_y}\log Z(\alpha)\ge0`$.
(b) The law of $`X_D`$ under $`P_D`$ and under $`P_D^{e}`$ for every coordinate vector $`e`$ is FKG.
(c) In a fixed environment $`\rho`$, the law of $`b=(|\cos\theta_x|)_{x\in D}`$ under $`\langle\cdot\rangle^f_{D,\rho}`$, $`\langle\cdot\rangle^{al}_{D,\rho}`$ and the measure with boundary angle $`\pi/2`$ is FKG.

*Proof.* (a) The derivative is $`J_{xy}\langle\cos(\theta_x-\theta_y)\rangle`$ plus covariances of cosines with nonnegative weights. Both are nonnegative by Lemma 1. The Ising case is the same.
(b) The density is a product of two partition functions, one in an environment that is increasing in each $`X_x`$ and one in an environment that is decreasing in each $`X_x`$. A function with the lattice property keeps it when all variables are replaced by increasing functions of single variables, or all by decreasing ones. For a coordinate boundary $`e`$, one of the two factors has an aligned (or, by a rotation, equivalent) boundary and the other one is free, since the boundary has modulus 1 in one layer and 0 in the other. (c) Given $`b`$, the signs of $`\cos\theta`$ and $`\sin\theta`$ are independent Ising models in the environments $`\rho b`$ and $`\rho\sqrt{1-b^2}`$. So the density is $`Z_1(\rho b)Z_2(\rho\sqrt{1-b^2})`$ with respect to a product measure, and the argument of (b) applies. $`\square`$

## 3. Stochastic orders

*Credits.* For $`N=3`$ the comparison of a wired boundary with the free or a larger system, which is the upper half of (a), is in Campbell and Chayes (1998, Corollaries 2 and 3). See also the pinning comparison in OpenAI (23 September 2026, Proposition 4.5). We do not know an earlier source for (b).

Put $`hi=e_3`$, $`lo=e_1`$ for $`N=3`$, and $`hi=e_1`$, $`lo=e_3`$ for $`N=4`$. So $`X=1`$ on a $`hi`$ boundary and $`X=0`$ on a $`lo`$ boundary.

**Lemma 3.** Let $`D\subset\Lambda`$ be finite.
(a) Under each of $`P_\Lambda`$, $`P^{hi}_\Lambda`$ and $`P^{lo}_\Lambda`$, the law of $`X_D`$ given $`X_{\Lambda\setminus D}`$ is below the law of $`X_D`$ under $`P_D^{hi}`$ and above the law of $`X_D`$ under $`P_D^{lo}`$.
(b) Let $`N=3`$ and $`i\in\{1,2,3\}`$. For every $`\mu\in\mathcal U(D)`$ the law of $`(|s^i_x|)_{x\in D}`$ is above its law under $`P^{e}_D`$, for each coordinate vector $`e\perp e_i`$.
(c) For an XY model on $`D`$ in environment $`\rho`$ with even outside, the law of $`b_D=(|\cos\theta_x|)_{x \in D}`$ is below its law under $`\langle\cdot\rangle^{al}_{D,\rho}`$ and above its law under the measure with boundary angle $`\pi/2`$ and boundary modulus 1.

*Proof.* In each case we compute the ratio of densities and use Lemma 2 for the comparison law.
(a) Write $`Z_\uparrow`$ for the layer whose environment is $`X`$ (Ising for $`N=3`$, XY for $`N=4`$) and $`Z_\downarrow`$ for the layer with environment $`\sqrt{1-X^2}`$ (XY). The density under $`P_D^{hi}`$ over the conditional density is proportional to
$`[Z_\uparrow^{al,D}/Z_\uparrow^{\Lambda}]\cdot[Z_\downarrow^{f,D}/Z_\downarrow^{\Lambda}]`$. The logarithmic derivative of the first factor in the environment at $`x`$ is a sum over neighbours $`y`$ of $`J_{xy}`$ times (environment at $`y`$, or 1) times correlations, aligned on $`D`$ minus those of $`\Lambda`$. For XY and $`y\in D`$ it is nonnegative by (2.1). For $`y\notin D`$ the aligned correlation is $`\langle\cos\theta_x\rangle^{al}_{D}`$ with weight 1, the one of $`\Lambda`$ is $`\langle\cos(\theta_x-\theta_y)\rangle^\Lambda`$ with weight at most 1, and (2.2) applies, because given the angles outside $`D`$ the model on $`\Lambda`$ is an XY model on $`D`$ with frozen outside. For Ising the same follows from Lemma 1(c), with $`\langle\sigma_x\sigma_y\rangle^\Lambda\le\langle\sigma_x\rangle^+_D`$ for $`y\notin D`$. The logarithmic derivative of the second factor in the environment $`\sqrt{1-X_x^2}`$ is nonpositive, because the free model on $`D`$ has fewer couplings than the model on $`\Lambda`$ (Lemma 1(b)). For $`P^{hi}_\Lambda`$ the layer $`\uparrow`$ on $`\Lambda`$ has an aligned boundary and the layer $`\downarrow`$ a boundary of modulus 0, so it is still free. For $`P^{lo}_\Lambda`$ it is the other way round. An aligned boundary adds terms $`J\rho_x\cos\theta_x`$ or $`JX_x\sigma_x`$ with nonnegative coefficients, so both arguments remain valid. So the ratio increases in $`X`$. For $`lo`$ the roles of the layers are exchanged.
(b) By symmetry take $`i=3`$ and $`e=e_1`$. The conditional density of $`X_D=|s^3|_D`$ is proportional to $`Z_3^{out}(X)\,Z_{XY}^{out}(r)`$, where in both factors the outside moduli are fixed and the outside signs are summed with their laws $`\pi_i`$. In $`Z_{XY}^{out}`$ the outside spin at $`y`$ is $`(m^1_y\sigma^1_y,m^2_y\sigma^2_y)`$, a frozen spin with modulus at most 1. The density under $`P^{e_1}_D`$ is $`Z_3^{f}(X)Z^{al}_{XY}(r)`$. The ratio $`Z_3^{out}/Z_3^f`$ increases in $`X`$ by Lemma 1(c). The measure behind $`Z^{out}_{XY}`$ is a mixture over outside signs of measures with fixed outside angles. In $`\partial_{r_x}\log Z^{out}_{XY}=\sum_yJ_{xy}r_y\langle\cos(\theta_x-\theta_y)\rangle^{out}`$ the terms with $`y\in D`$ are at most the aligned ones by (2.1), and the terms with $`y\notin D`$ are at most $`J_{xy}\langle\cos\theta_x\rangle^{al}`$ by (2.2). So $`\partial_{r_x}\log Z^{out}_{XY}\le\partial_{r_x}\log Z^{al}_{XY}`$. So $`Z^{out}_{XY}/Z^{al}_{XY}`$ decreases in $`r`$ and increases in $`X`$.
(c) The conditional density of $`b_D`$ is $`Z_1^{out}(\rho b)Z_2^{out}(\rho\sqrt{1-b^2})`$, a product of Ising partition functions with outside signs summed. The aligned one is $`Z_1^{+}(\rho b)Z_2^{f}(\rho\sqrt{1-b^2})`$. By Lemma 1(c) the ratio aligned over conditional increases in $`b`$. The lower bound is the same with the two copies exchanged. Random outside moduli give mixtures, and the bounds do not depend on them. $`\square`$

*Remark 2 (why (b) is one-sided).* The upper bound that corresponds to (b) cannot be proved in this way. Take $`D`$ the box of 9 sites with centre $`x`$, corners with $`X=1`$, edge midpoints with $`X=0`$, and outside spins next to the midpoints with $`M=(1,0,0)`$ on two opposite sides and $`M=(0,1,0)`$ on the other two. Then $`\log(Z^{f}_{XY}/Z^{out}_{XY})`$ increases in $`r_x`$ (by about 0.0335 at $`\beta=2`$, $`r_x=1`$, see `verify.py`), while the argument would need a decrease. Section 9 avoids this upper bound. For $`N=3`$ it uses (b) for the three components together. For $`N=4`$ even the lower bound with all outside moduli fixed does not follow, and Section 9 uses the two-scale proposition and a tilt instead.

## 4. Gaps

For a boundary $`e_1`$ let $`C`$ be the set of sites of $`D`$ connected to $`g`$ by copy 1 bonds, and $`p_x^D=P_D^{e_1}(x\in C)`$. By symmetry $`p^D_x`$ is also the connection probability of copy $`i`$ under $`P^{e_i}_D`$. For the aligned XY model let $`C`$ be the same for the signs of $`\cos\theta`$ in the environment $`\rho|\cos\theta|`$, and $`\pi_x^D(\rho)=\langle1\{x\in C\}\rangle^{al}_{D,\rho}`$.

**Lemma 4.** (a) For $`N\ge2`$, $`E^{e_1}_D[(s^1_x)^2]\le\frac1N+(1-\frac1N)p_x^D`$. Hence for $`N=3,4`$

```math
0\le E_D^{hi}[X_x^2]-E_D^{lo}[X_x^2]\le p^D_x,\tag{4.1}
```

and for $`N=3`$, with $`e\perp e_i`$, $`E^e_D[(s^i_x)^2]\ge\frac13-\frac13p^D_x`$.
(b) $`\langle\cos(\theta_x+\theta_y)\rangle^{al}_{D,\rho}\le\pi_x^D(\rho)+\pi_y^D(\rho)`$ and $`0\le\langle\cos2\theta_x\rangle^{al}_{D,\rho}\le\pi_x^D(\rho)`$.
(c) For an XY model on $`D`$ with even outside, $`|\langle\cos(\theta_x-\theta_y)\rangle-\langle\cos(\theta_x-\theta_y)\rangle^f_{D,\rho}|\le\langle\cos(\theta_x+\theta_y)\rangle^{al}_{D,\rho}`$.

*Proof.* (a) Fix $`j\ne1`$ and put $`\tau=\sqrt{(s^1)^2+(s^j)^2}`$. Condition on $`C`$, on $`\tau`$, on all components other than $`1,j`$, and on $`|s^1|`$ on $`C`$. Put $`U=D\setminus C`$. From the weight of $`\omega`$, summed over all bond configurations with this $`C`$, the density of $`b=|s^1|/\tau`$ on $`U`$ is proportional to

```math
Z_1^{f,U}(\tau b)\,\exp\Big(-\sum_{x\in U,y\in C}J_{xy}\tau_xb_x|s^1_y|\Big)\,Z_j^{D}(\tau\sqrt{1-b^2}),
```

because all edges between $`U`$ and $`C\cup\{g\}`$ are closed. The edges from $`U`$ to $`g`$ give one more factor of the same exponential form. In $`Z_j^D`$ the moduli $`|s^j|`$ on $`C`$ are fixed and the boundary has $`s^j=0`$. Compare with the density $`Z_1^{f,U}(\tau b)Z_j^{f,U}(\tau\sqrt{1-b^2})`$ of the free XY model on $`U`$ in environment $`\tau`$, which is FKG and in which $`E[b_x^2]=\frac12`$ by symmetry. The ratio is the exponential times $`Z^D_j/Z^{f,U}_j`$, which decreases in $`b`$. So $`E[b_x^2\mid\cdot]\le\frac12`$ for $`x\in U`$, that is $`E[(s^1_x)^2\mid\cdot]\le E[(s^j_x)^2\mid\cdot]`$.
Multiply by $`1\{x\notin C\}`$, average, and sum over $`j`$: $`N\,E[(s_x^1)^21\{x\notin C\}]\le P(x\notin C)`$. With $`(s^1_x)^2\le1`$ on $`\{x\in C\}`$ this gives the first claim.
For $`N=3`$: $`E^{hi}X_x^2\le\frac13+\frac23p_x`$. By symmetry, for $`e\perp e_i`$, $`E^e(s^i_x)^2=\frac12(1-E^{e_1}(s^1_x)^2)\ge\frac13-\frac13p_x`$. The difference is at most $`p_x`$. For $`N=4`$: $`E^{hi}X_x^2=E(s^1_x)^2+\frac13(1-E(s_x^1)^2)\le\frac12+\frac12p_x`$, and by exchanging the pairs $`E^{lo}X_x^2=1-E^{hi}X_x^2\ge\frac12-\frac12p_x`$. The lower bound in (4.1) is Lemma 3(a) with $`\Lambda=D`$.
(b) Condition on $`C`$ and on $`b`$ on $`C`$. As in (a) with $`\tau=\rho`$, the law of $`b`$ on $`U`$ is below the free XY law on $`U`$. For $`x,y\in U`$, $`\cos\theta_x\cos\theta_y`$ has conditional mean $`E[b_xb_y\langle\sigma_x\sigma_y\rangle^{f,U}_{\rho b}]`$, the mean of an increasing function of $`b`$, so it is at most its free value on $`U`$. And $`\sin\theta_x\sin\theta_y`$ has conditional mean at least its free value on $`U`$, because its Ising correlation is increasing in $`\sqrt{1-b^2}`$ and only grows with the additional couplings to $`C`$. The two free values agree by symmetry. So $`\cos(\theta_x+\theta_y)=\cos\theta_x\cos\theta_y-\sin\theta_x\sin\theta_y`$ has mean at most 0 on $`\{x,y\notin C\}`$, and it is at most 1 elsewhere. For $`x=y`$ the exceptional event is $`\{x\in C\}`$. Nonnegativity is Lemma 1(b).
(c) Upper bounds: by (2.1) both means on the left are at most $`\langle\cos(\theta_x-\theta_y)\rangle^{al}`$. Lower bounds: by Lemma 3(c) the law of $`b_D`$ is above the one with boundary angle $`\pi/2`$. $`\cos\theta_x\cos\theta_y`$ has mean $`E[b_xb_y\langle\sigma_x\sigma_y\rangle^{out}_{\rho b}]\ge E[b_xb_y\langle\sigma_x\sigma_y\rangle^{f,D}_{\rho b}]`$, increasing in $`b`$. So it is at least its mean for boundary angle $`\pi/2`$, where the signs of $`\cos\theta`$ have free boundary. That mean equals $`\langle\sin\theta_x\sin\theta_y\rangle^{al}`$ by the reflection $`\theta\to\pi/2-\theta`$. The same holds for $`\sin\theta_x\sin\theta_y`$. So both means on the left are at least $`2\langle\sin\theta_x\sin\theta_y\rangle^{al}`$. They lie in an interval of length $`\langle\cos(\theta_x-\theta_y)\rangle^{al}-2\langle\sin\theta_x\sin\theta_y\rangle^{al}=\langle\cos(\theta_x+\theta_y)\rangle^{al}`$. $`\square`$

**Lemma 5 (connection against one-point function).** (For $`N=3`$ a bound of this kind is Theorem 1 of Campbell and Chayes, 1998.) Let all neighbours of $`x`$ lie in $`D`$. For an Ising model in environment $`\alpha`$, $`\langle\sigma_x\rangle^+_{D,\alpha}\le2\sum_{y\sim x}J_{xy}\alpha_x\alpha_y\langle\sigma_y\rangle^+_{D,\alpha}`$. Hence

```math
\pi_x^D(\rho)\le2\beta\sum_{y\sim x}t^D_y(\rho),\qquad p_x^D\le2\beta\sum_{y\sim x}E_D^{e_1}[s_y^1].
```

Also $`t^D_x(\rho)\le\pi_x^D(\rho)`$.

*Proof.* If $`x\leftrightarrow g`$, take a self-avoiding open path and let $`xy`$ be its first edge. Then $`xy`$ is open and $`y\leftrightarrow g`$ without the edge $`xy`$. Given all other edges, $`xy`$ is open with probability at most $`p_{xy}\le2J_{xy}\alpha_x\alpha_y`$. Sum over $`y`$. For the next two claims put $`\alpha=\rho|\cos\theta|`$, or $`\alpha=|s^1|`$, drop the factor $`\alpha_x\le1`$ (and $`\rho_y\le1`$), and average over the moduli. The last claim is $`\cos\theta_x=b_x\sigma_x`$ and $`b_x\le1`$. $`\square`$

## 5. Decay for aligned boundaries

**Proposition 6.** Let $`N\in\{3,4\}`$ and let all strengths lie in $`[0,\beta]`$.
(a) For finite $`D`$ and $`x\in D`$,

```math
0\le E^{e_1}_D[s^1_x]\le\frac1N\sum_{(b,b')}J_{bb'}\langle s_x\cdot s_b\rangle_D,
```

where the sum is over edges with $`b\in D`$, $`b'\notin D`$ and $`\langle\cdot\rangle_D`$ is the free measure.
(b) $`E^{e_1}_{B_n(x)}[s_x^1]\le\frac{4\beta A}N(2n+1)e^{-mn}`$ for integers $`n\ge0`$.
(c) There are $`C_1\ge1`$, $`c_1\in(0,1]`$ with $`p^D_x\le C_1e^{-c_1d}`$ for all finite $`D`$ and all $`x`$, $`d\ge0`$ with $`B_d(x)\subset D`$.

*Proof.* (a) *Ward identity.* Rotate all spins in $`D`$ by the angle $`\varphi`$ in the plane of $`e_1`$ and $`e_3`$: $`s^3\to s^3\cos\varphi+s^1\sin\varphi`$, $`s^1\to s^1\cos\varphi-s^3\sin\varphi`$. The uniform measure and the terms inside $`D`$ do not change. The boundary term $`\sum J_{bb'}s_b^1`$ has derivative $`-\sum J_{bb'}s^3_b`$ at $`\varphi=0`$. The integral of $`s^3_xe^{H}`$ does not depend on $`\varphi`$ after the substitution, so its derivative at $`\varphi=0`$ is zero:

```math
E^{e_1}_D[s^1_x]=\sum_{(b,b')}J_{bb'}E^{e_1}_D[s^3_xs^3_b].\tag{5.1}
```

*Comparison.* Let $`N=3`$. The boundary spin $`e_1`$ has $`s^3=0`$. So given $`X=|s^3|`$, the signs of $`s^3`$ form a free Ising model, and $`E_D^{e_1}[s^3_xs^3_b]=E_D^{e_1}[X_xX_b\langle\sigma_x\sigma_b\rangle^f_{D,X}]`$. The function in the bracket is nonnegative and increasing in $`X`$ by Lemma 1(c). For $`N=3`$ we have $`lo=e_1`$, and by Lemma 3(a) with $`\Lambda=D`$ the law of $`X`$ under $`P_D^{e_1}`$ is below its law under $`P_D`$. So the mean is at most $`E_D[s_x^3s_b^3]=\frac13\langle s_x\cdot s_b\rangle_D`$.
Let $`N=4`$. The boundary spin $`e_1`$ has $`X'=0`$. So given $`X`$, the angles $`\theta'`$ form a free XY model in environment $`X'`$, and by its rotation symmetry $`E_D^{e_1}[s_x^3s_b^3]=\frac12E_D^{e_1}[X'_xX'_b\langle\cos(\theta'_x-\theta'_b)\rangle^f_{D,X'}]`$. The function in the bracket is nonnegative and increasing in $`X'`$ by Lemma 1(b), so it is decreasing in $`X`$. For $`N=4`$ we have $`hi=e_1`$, and by Lemma 3(a) the law of $`X`$ under $`P_D^{e_1}`$ is above its law under $`P_D`$. So the mean is at most the free one, which is $`\frac14\langle s_x\cdot s_b\rangle_D`$. In both cases insert this in (5.1).
(b) For $`D=B_n(x)`$ there are $`4(2n+1)`$ edges $`(b,b')`$, and all have $`|x-b|=n`$. Use (D).
(c) *Monotonicity.* If $`y\in B\subset D`$, then $`E_D^{e_1}[s^1_y]\le E_B^{e_1}[s^1_y]`$. Indeed, let $`\rho=\rho^{(1)}(X)`$, which is $`\sqrt{1-X^2}`$ for $`N=3`$ and $`X`$ for $`N=4`$. Given $`X`$ and all spins outside $`B`$, the mean of $`s^1_y`$ is at most $`\rho_yt_y^B(\rho)`$ by (2.1), which is increasing in $`\rho`$. For $`N=4`$ this is increasing in $`X_B`$, and the law of $`X_B`$ given $`X`$ outside $`B`$ is below that of $`P_B^{hi}`$. For $`N=3`$ it is decreasing in $`X_B`$, and the law of $`X_B`$ given $`X`$ outside $`B`$ is above that of $`P_B^{lo}`$ (Lemma 3(a) for $`P_D^{e_1}`$). In both cases the mean is at most $`E^{e_1}_B[\rho_yt^B_y(\rho)]=E^{e_1}_B[s^1_y]`$.
For $`d\ge1`$ all neighbours $`y`$ of $`x`$ are in $`D`$ and $`B_{d-1}(y)\subset D`$. Lemma 5, monotonicity and (b) give $`p_x^D\le2\beta\cdot4\cdot\frac{4\beta A}N(2d-1)e^{-m(d-1)}`$. For $`d\lt 1`$ use $`p\le1`$. $`\square`$

Theorem F is part (b) for $`n=L`$, with $`e_1`$ rotated to $`e`$.

*Credits.* Identities of the type (5.1) are standard, see Aizenman and Simon, *Local Ward identities and the decay of correlations in ferromagnets* (Commun. Math. Phys. 77, 1980), which we did not open. The comparison of the transverse correlation with the free one is the point that makes (D) sufficient. For homogeneous strengths and all $`N\ge3`$, exponential decay of the spin for a constant boundary is formula (1.3) of Theorem 1.1 of Ding, Huang and Yang (arXiv:2611.04908), with another proof. Their Remark 1.2 extends it to strengths proportional to $`\sqrt{J_uJ_v}`$ with site weights $`J_u\in[0,1]`$. New here is that the strengths on the edges are arbitrary in $`[0,\beta]`$.

## 6. Two transfer lemmas

Three facts are used. (F1) If two probability densities are $`e^{H}/Z`$ and $`e^{H'}/Z'`$ with $`|H-H'|\le\Delta`$, their distance is at most $`\min(1,4\Delta)`$, since the ratio of densities is at most $`e^{2\Delta}`$ and $`e^{2\Delta}-1\le4\Delta`$ for $`\Delta\le\frac14`$. (F2) For $`u,v\in[0,1]`$, $`|u-v|\le|u^2-v^2|^{1/2}`$ and $`|\sqrt{1-u^2}-\sqrt{1-v^2}|\le|u^2-v^2|^{1/2}`$. (F3) Let $`S`$ be a Borel space of parameters, $`Y`$ a compact metric space, $`h_0:S\to T`$ a Borel map into a metric space, and $`\mathcal C\subset T\times Y`$ a closed set whose sections $`\mathcal C_\tau`$, $`\tau\in h_0(S)`$, are not empty. Then there is a Borel map $`h:S\to Y`$ with $`h(s)\in\mathcal C_{h_0(s)}`$. Indeed, for closed $`A\subset Y`$ the set $`\{\tau:\mathcal C_\tau\cap A\ne\emptyset\}`$ is the projection of a closed set along a compact space, so it is closed. An open subset of $`Y`$ is a countable union of closed sets, so for open $`A`$ the set is Borel. This is the hypothesis of the selection theorem of Kuratowski and Ryll-Nardzewski, which gives $`h`$. We use (F3) with $`Y`$ a space of probability measures on a compact space with the weak topology.

**Lemma 7 (from moduli to spins).** Let $`D_0\supset D_1\supset D_2`$ be finite with $`D_1^+\subset D_0`$ and $`D_2^+\subset D_1`$. Let $`\mu,\mu'`$ be laws of spins on finite sets that contain $`D_0`$, such that given $`X_{D_0}`$ the layers on $`D_0`$ are independent XY models (and for $`N=3`$ one Ising model) in the environments given by $`X_{D_0}`$ with random even outside. Let $`\varepsilon\in(0,1]`$ and assume:
(i) there is a coupling of $`X_{D_0}`$ under $`\mu`$ and $`X'_{D_0}`$ under $`\mu'`$ with $`E\sum_{x\in D_0}|X_x^2-X_x'^2|^{1/2}\le\varepsilon`$,
(ii) under $`\mu`$ and under $`\mu'`$, for all $`p`$, $`\sum_{x\in D_1^+}E[t_x^{D_0}(\rho^{(p)}(X))]^{1/2}\le\varepsilon`$ and $`\sum_{x\in D_2^+}E[t_x^{D_1}(\rho^{(p)}(X))]^{1/2}\le\varepsilon`$,
(iii) for $`N=3`$, under $`\mu`$ and $`\mu'`$, $`\sum_{x\in D_2}E\langle\sigma_x\rangle^+_{D_1,X}\le\varepsilon`$.
Then there are a coupling $`(s,s')`$ of $`\mu`$ and $`\mu'`$ on $`D_0`$ and an event $`\mathcal F`$ with $`P(\mathcal F)+E\big[1_{\mathcal F^c}\sum_{x\in D_2}|s_x-s'_x|_1\big]\le C\varepsilon`$, with $`C`$ depending on $`\beta`$ only.

*Proof.* *Step 1, the second layer on $`D_1`$.* Consider an XY pair with environments $`\rho=\rho^{(p)}(X)`$, $`\rho'=\rho^{(p)}(X')`$, and $`b=|\cos\theta|`$. Let $`\kappa_\rho`$ and $`\kappa^\rho`$ be the laws of $`b_{D_0}`$ for boundary angle $`\pi/2`$ and $`0`$. By Lemma 3(c) the law of $`b_{D_0}`$ given $`X_{D_0}`$ lies between them. By Lemma 4(b) and Lemma 5, for $`x\in D_1`$,

```math
\kappa^\rho(b_x^2)-\kappa_\rho(b_x^2)=\langle\cos2\theta_x\rangle^{al}_{D_0,\rho}\le\pi^{D_0}_x(\rho)\le2\beta\sum_{y\sim x}t_y^{D_0}(\rho).
```

So $`b_{D_0}`$ can be coupled with $`\underline b\sim\kappa_\rho`$, $`\underline b\le b`$, and by (ii) and concavity of the square root $`E\sum_{D_1}|b_x^2-\underline b_x^2|^{1/2}\le\sum_{x\in D_1}\sum_{y\sim x}(2\beta E[t^{D_0}_y(\rho)])^{1/2}\le C\varepsilon`$. The same holds for $`b'`$ and $`\underline b'\sim\kappa_{\rho'}`$. By (F1) and (F2) the distance of $`\kappa_\rho`$ and $`\kappa_{\rho'}`$ is at most $`16\beta\sum_{D_0}|\rho_x-\rho'_x|\le16\beta\sum_{D_0}|X_x^2-X_x'^2|^{1/2}`$, whose mean is at most $`16\beta\varepsilon`$ by (i). Choose $`\underline b=\underline b'`$ with the largest possible probability and glue. In detail, let $`\lambda,\lambda'`$ be the laws of $`b_{D_0},b'_{D_0}`$ given $`X_{D_0}`$ and the outside, and $`X'_{D_0}`$ and its outside, and let $`q`$ be the coupling of $`\kappa_\rho`$ and $`\kappa_{\rho'}`$ that puts the minimum of the two densities on the diagonal and is a product on the rest. It is given by a formula, so it is measurable in the conditioning variables. Let $`\mathcal C`$ be the set of $`(\lambda,q,\lambda',\pi)`$ for which $`\pi`$ is a law of $`(b,\underline b,\underline b',b')`$ with $`b\sim\lambda`$, $`b'\sim\lambda'`$, $`(\underline b,\underline b')\sim q`$, $`\underline b\le b`$ and $`\underline b'\le b'`$. It is closed, since marginals are continuous and the order is a closed relation. The sections that we need are not empty, by Strassen's theorem for the two monotone couplings and by gluing them along $`q`$. In (F3) the space $`T`$ is the set of triples $`(\lambda,q,\lambda')`$ of probability measures with the weak topology, $`h_0`$ is the map from the conditioning variables to such a triple, and it is Borel because regular conditional laws and the formula for $`q`$ are Borel. The conditional laws are ordered as needed outside a null set of the conditioning variables. On this null set, which is contained in a Borel null set, we replace the triple by a fixed one with a nonempty section. This changes no law. So (F3) gives $`\pi`$ as a measurable function of the conditioning variables. For $`N=4`$ do this for both pairs, which are independent given $`X`$.
Let $`\mathcal F_1`$ be the event $`\underline b\ne\underline b'`$ for some pair. Then $`P(\mathcal F_1)\le C\varepsilon`$, and off $`\mathcal F_1`$ we have $`|b_x^2-b_x'^2|^{1/2}\le|b_x^2-\underline b_x^2|^{1/2}+|b_x'^2-\underline b_x'^2|^{1/2}`$. Each modulus is $`X`$, $`\rho b`$ or $`\rho\sqrt{1-b^2}`$, so by (F2) $`|M_x-M'_x|_1\le C(|X_x^2-X_x'^2|^{1/2}+\sum_p|b_x^2-b_x'^2|^{1/2})`$, and $`E[1_{\mathcal F_1^c}\sum_{D_1}|M_x-M'_x|_1]\le C\varepsilon`$.
*Step 2, signs on $`D_2`$.* Given all moduli on $`D_0`$ and the outside, the signs of copy $`i`$ on $`D_1`$ under $`\mu`$ form an Ising model whose boundary spins are a mixture of values in $`[-1,1]`$. Its law lies between those with $`-`$ and with $`+`$ boundary of modulus 1. The free Ising model on $`D_1`$ in the same environment also lies between them. By monotone coupling the two laws differ on $`D_2`$ by at most $`\sum_{x\in D_2}\langle\sigma_x\rangle^+_{D_1,|s^i|}`$. For a copy in an XY pair, given $`X`$, this magnetisation is increasing in the modulus. By Lemma 3(c) on $`D_1`$ and Lemma 5 its mean given $`X`$ is at most $`\pi_x^{D_1}(\rho)\le2\beta\sum_{y\sim x}t^{D_1}_y(\rho)`$, and (ii) applies, since $`E[t]\le E[t]^{1/2}`$. (For the sine copy use $`\theta\to\pi/2-\theta`$.) For copy 3 with $`N=3`$ use (iii). The same holds for $`\mu'`$. The free Ising models on $`D_1`$ in the environments $`M`$ and $`M'`$ differ by at most $`C\sum_{D_1}|M_x-M'_x|_1`$ by (F1). The signs on $`D_2`$ take finitely many values, so the coupling that puts the minimum of the two weights on the diagonal is explicit and measurable. So the coupling extends to the signs, and there is an event $`\mathcal F\supset\mathcal F_1`$ with $`P(\mathcal F)\le C\varepsilon`$ off which all signs on $`D_2`$ agree. Off $`\mathcal F`$, $`|s_x-s'_x|_1=|M_x-M'_x|_1`$ on $`D_2`$. $`\square`$

The point of the event $`\mathcal F`$ is that no factor $`|D_1|`$ appears. All bounds are sums over sites.

**Lemma 8 (tilting).** Let $`\tilde w`$ be a probability measure, $`|\psi|\le\Psi`$ measurable functions, $`\psi`$ bounded, and $`w=e^\psi\tilde w/\tilde w(e^\psi)`$. Then $`\|w-\tilde w\|\le9\,(w(\Psi)+\tilde w(\Psi))`$.

*Proof.* Let $`\delta=w(\Psi)+\tilde w(\Psi)`$. If $`\delta\gt \frac19`$ the bound is trivial, so let $`\delta\le\frac19`$. Let $`E=\{\Psi\le1\}`$. Then $`w(E^c)+\tilde w(E^c)\le\delta`$. On $`E`$, $`|e^\psi-1|\le2\Psi`$. So $`\tilde w(e^\psi1_E)`$ lies in $`[1-3\delta,1+2\delta]`$. With $`k=1/\tilde w(e^\psi)`$ we have $`w(E)=k\,\tilde w(e^\psi1_E)\in[1-\delta,1]`$, so $`1-3\delta\le\frac{1-\delta}{1+2\delta}\le k\le\frac1{1-3\delta}\le\frac32`$ and $`|k-1|\le\frac{3\delta}{1-3\delta}\le\frac92\delta`$. Hence $`\tilde w(|ke^\psi-1|1_E)\le k\cdot2\delta+|k-1|\le3\delta+\frac92\delta`$. Altogether $`\|w-\tilde w\|\le w(E^c)+\tilde w(E^c)+\frac{15}2\delta\le9\delta`$. $`\square`$

## 7. The two-scale proposition

For $`r\gt l\ge1`$ order the $`8r`$ sites of the sphere $`\Gamma_r=\{|x|=r\}`$ cyclically and let $`Z_l(r)`$ consist of every $`l`$-th one. Then $`|Z_l(r)|\le8r/l+1`$ and the boxes $`B_l(z)`$, $`z\in Z_l(r)`$, cover $`\Gamma_r`$. A box of half side $`16l`$ meets each of the four sides of $`\Gamma_r`$ in at most $`32l+1`$ consecutive sites, hence at most $`4\cdot35\le200`$ points $`z'\in Z_l(r)`$ satisfy $`|z-z'|\le16l`$.

**Proposition 9.** Let $`K\ge1`$, $`c_0\in(0,1]`$, $`l_0\ge1`$. There are $`n_0`$ and $`c_2\gt 0`$ depending only on $`(K,c_0,l_0)`$ with the following property. Let $`n\ge n_0`$, let $`R`$ be the law of a random field $`\xi=(\xi_x)_{x\in B_n}`$, and $`w=G\,R/R(G)`$ with $`G\gt 0`$. For each $`l\ge l_0`$ and $`z`$ with $`B_{8l}(z)\subset B_n`$ let $`\mathrm{Bad}_l(z)`$ be an event that depends on $`\xi`$ on $`B_{2l}(z)`$ only. For $`l\ge l_0`$ and $`r`$ with $`8l\le r\le n-8l`$ let $`N_{l,r}`$ be the number of $`z\in Z_l(r)`$ for which $`\mathrm{Bad}_l(z)`$ occurs. Assume
(H1) $`|\log G|\le Kn`$,
(H2) $`R(\mathrm{Bad}_l(z)\mid\xi\text{ outside }B_{8l}(z))\le e^{-c_0l}`$ almost surely,
(H3) if $`\xi,\xi'`$ agree outside $`B_{r-3l}`$, then $`|\log G(\xi)-\log G(\xi')|\le K(l\,N_{l,r}+n^3e^{-c_0l})`$.
Put $`l_2=\lfloor n/1000\rfloor`$, $`r^*=\lfloor3n/4\rfloor`$, $`n^*=r^*-3l_2`$ and $`F=\{N_{l_2,r^*}\ge1\}`$. Then $`w(F)+R(F)\le e^{-c_2n}`$, and off $`F`$ the laws of $`\xi_{B_{n^*}}`$ given $`\xi_{B_n\setminus B_{n^*}}`$ under $`w`$ and under $`R`$ differ in total variation by at most $`e^{-c_2n}`$. Moreover $`n^*\ge0.74n`$.

*Proof.* Put $`C'=400(2K+2)/c_0`$, $`H=101C'`$ and $`\kappa=\min(10^{-5},C'/100,c_0/(4000KH))`$. Then $`H`$ does not depend on $`\kappa`$. Let $`l=\lfloor\kappa n\rfloor`$, and take $`n`$ so large that $`l\ge\max(l_0,\kappa n/2)`$ and $`l_2 \ge l_0`$. Let $`r_j=\lceil0.8n\rceil+8l+(16l+1)(j-1)`$ for $`j=1,\dots,J`$, as long as $`r_j+8l\le n`$. Then $`J\ge1/(100\kappa)`$ for large $`n`$. The annuli $`A_j=\{r_j-8l\le|x|\le r_j+8l\}`$ are disjoint and contain $`B_{8l}(z)`$ for $`z\in Z_l(r_j)`$. Write $`N_j=N_{l,r_j}`$.
*Few bad blocks.* Let $`k=\lceil C'/\kappa\rceil`$. If $`\sum_jN_j\ge k`$, there is a set $`S`$ of $`k`$ bad centres. Each box $`B_{8l}(z)`$ meets at most 200 of the boxes in $`S`$ (boxes in different annuli are disjoint), so a greedy choice gives $`S'\subset S`$ with at least $`k/200`$ centres and disjoint boxes $`B_{8l}(z)`$. By (H2), applied one box after the other, $`R(\text{all of }S'\text{ bad})\le e^{-c_0lk/200}`$. There are at most $`J(8n/l+1)\le C(\kappa)`$ centres. By (H1), $`w\le e^{2Kn}R`$. So

```math
w\Big(\sum_jN_j\ge k\Big)\le C(\kappa)^k\exp(2Kn-c_0lk/200)\le C(\kappa)^k\exp(2Kn-(2K+2)n)\le e^{-n}
```

for large $`n`$, because $`lk\ge\frac{\kappa n}2\cdot\frac{C'}\kappa`$ and $`c_0C'/400=2K+2`$.
*Pigeonhole.* If $`\sum N_j\lt k`$, some $`j`$ has $`N_j\le k/J\le100\kappa(C'/\kappa+1)\le101C'=H`$, using $`100 \kappa\le C'`$.
*The larger scale.* Let $`I_j=B_{r_j-8l-1}`$. The number $`N_j`$ depends on $`\xi`$ outside $`I_j`$ only. On $`\{N_j\le H\}`$, (H3) gives for every event $`F'`$ that depends on $`\xi`$ on $`I_j`$: $`w(F'\mid\xi\text{ outside }I_j)\le\exp(KlH+Kn^3e^{-c_0l})R(F'\mid\xi\text{ outside }I_j)`$. For $`z\in Z_{l_2}(r^*)`$, $`B_{8l_2}(z)\subset B_{0.758n}\subset I_j`$. So by (H2) $`R(F\mid\xi\text{ outside }I_j)\le(8n/l_2+1)e^{-c_0l_2}`$, and the same for $`R(F)`$. Hence

```math
w(F)\le e^{-n}+J(8n/l_2+1)\exp(KH\kappa n+Kn^3e^{-c_0l}-c_0l_2).
```

$`KH\kappa n\le c_0n/4000\le c_0l_2/3`$ for large $`n`$, so the right side is exponentially small in $`n`$.
*End.* Off $`F`$, (H3) with $`l_2,r^*`$ bounds the oscillation of $`\log G`$ in $`\xi_{B_{n^*}}`$ by $`u=Kn^3e^{-c_0l_2}`$. So the ratio of the two conditional laws is between $`e^{-u}`$ and $`e^u`$, and their distance is at most $`e^u-1`$. Finally $`n^*\ge0.75n-1-0.003n\ge0.74n`$ for large $`n`$. $`\square`$

The point of the proof is the order of the constants. At scale $`\kappa n`$ the bad blocks cannot be excluded, but some annulus has at most $`H`$ of them, and its influence $`KH\kappa n`$ is beaten by the exponent $`c_0n/1000`$ of a single bad block at the larger scale.

## 8. Influence through a ring

We verify (H1) and (H3) in two situations. In both, $`B_n`$ is centred at a point $`o`$ that we take as the origin.

**Lemma 10 (Ising).** Let $`\xi=M`$ be a field of moduli in $`[0,1]^N`$ on $`B_n`$, and $`G=\prod_{i\le N}Z_i^{\zeta}(M)/Z_i^{f}(M)`$, where $`Z_i^\zeta`$ is the Ising partition function of copy $`i`$ on $`B_n`$ with boundary spins $`\zeta^i\in[-1,1]`$ and $`Z_i^f`$ is the free one. Let $`\mathrm{Bad}_l(z)`$ be the event that $`\langle\sigma_y\rangle^+_{B_{2l}(z),|s^i|}\gt e^{-c_0l}`$ for some $`i`$ and some $`y\in B_l(z)`$. Then (H1) and (H3) hold with $`K`$ depending on $`\beta`$ only.

*Proof.* There are $`4(2n+1)`$ boundary edges and each changes $`\log Z_i`$ by at most $`\beta`$, which is (H1). For (H3) let $`V=B_{r+2l}\subset B_n`$. Assign to each $`y\in\Gamma_r`$ a centre $`z(y)\in Z_l(r)`$ with $`y\in B_l(z(y))`$, and call $`y`$ cut if $`\mathrm{Bad}_l(z(y))`$ occurs. At most $`4(2l+1)N_{l,r}`$ sites are cut, since a box of half side $`l`$ meets each side of $`\Gamma_r`$ in at most $`2l+1`$ sites. Set the couplings of all edges at cut sites to 0 in $`Z_i^\zeta`$ and $`Z_i^f`$. This changes the logarithm of their ratio by at most $`2\beta\cdot4\cdot4(2l+1)N_{l,r}\le96\beta lN_{l,r}`$. Which sites are cut depends on $`M`$ on $`\{r-2l\le|x|\le r+2l\}`$ only, so $`\xi`$ and $`\xi'`$ have the same cut sites. Let $`\hat G`$ be the ratio after cutting.
Move $`M`$ to $`M'`$ linearly in time $`u\in[0,1]`$. Then $`\frac d{du}\log\hat G_i=\sum_{xy}J_{xy}\frac{d(M^i_xM^i_y)}{du}(\langle\sigma_x\sigma_y\rangle^\zeta-\langle\sigma_x\sigma_y\rangle^f)`$, over the at most $`4(2n+1)^2`$ edges with an end in $`B_{r-3l}`$, and the derivative of the product is at most 2 in modulus. Given the signs outside $`V`$, each of the two measures is an Ising model on $`V`$ with boundary between $`-`$ and $`+`$. By monotone coupling the difference of the two correlations is at most $`2(\langle\sigma_x\rangle^++\langle\sigma_y\rangle^+)`$, where $`\langle\cdot\rangle^+`$ is the cut model on $`V`$ with $`+`$ boundary of modulus 1. A path from $`x`$ or $`y`$ to the boundary of $`V`$ passes a site $`v\in\Gamma_r`$, and $`v`$ is not cut. So

```math
\langle\sigma_x\rangle^+\le\sum_{v\in\Gamma_r\ \text{not cut}}\langle\sigma_v\rangle^+\le8n\max_{v}\langle\sigma_v\rangle^+_{B_{2l}(z(v)),|s^i|}\le8n\,e^{-c_0l}.
```

The second inequality is Lemma 1(c): $`B_{2l}(z(v))\subset V`$, and restoring couplings and raising the spins outside this box to $`+1`$ increases the magnetisation. The environment on $`B_{2l}(z(v))`$ does not move. So the total change of $`\log\hat G`$ is at most $`C\beta n^3e^{-c_0l}`$. $`\square`$

**Lemma 11 (XY, N = 4).** Let $`D\supset B_n`$ be finite with an even outside $`m`$, let the environments on $`D\setminus B_n`$ be fixed, and let $`\chi`$ be the indicator function of a subset of $`D`$. Let $`\xi=X`$ on $`B_n`$ and, for $`p=1,2`$, let $`Z_p^m(\rho)`$ and $`Z_p^f(\rho)`$ be the XY partition functions of pair $`p`$ on $`D`$ in environment $`\rho`$ with outside $`m`$ and with free boundary. Let

```math
G=\text{const}\cdot\prod_{p=1,2}Z_p^{m}(\rho^{(p)}\chi)/Z_p^f(\rho^{(p)}\chi).
```

Let $`\mathrm{Bad}_l(z)`$ be the event that $`t_y^{B_{2l}(z)}(\rho^{(p)}(X))\gt e^{-c_0l}`$ for some $`p`$ and some $`y\in B_{l+1}(z)`$. Then, for a suitable constant, (H1) and (H3) hold for $`l\ge2`$ with $`K`$ depending on $`\beta`$ only.

*Proof.* (H1) Remove the $`4(2n+1)`$ edges between $`B_n`$ and its complement from the four partition functions. This changes each logarithm by at most $`4(2n+1)\beta`$. After the removal each partition function is a product of a part for $`B_n`$ and a part that does not depend on $`\xi`$, and the parts for $`B_n`$ cancel in $`G`$. So $`\log G`$ varies by at most $`32(2n+1)\beta`$ in total, and we choose the constant accordingly.
(H3) Use $`V=B_{r+2l}`$, and the rule for cut sites and the cost of cutting from Lemma 10 (each edge weight is between $`e^{-\beta}`$ and $`e^\beta`$). For each pair $`p`$ move $`\rho^{(p)}`$ linearly. The derivative of $`\log\hat G_p`$ is a sum over the same edges of $`J_{xy}\frac{d(\rho_x\rho_y)}{du}\chi_x\chi_y(\langle\cos(\theta_x-\theta_y)\rangle^m-\langle\cos(\theta_x-\theta_y)\rangle^f)`$. Seen from $`V`$, both measures are mixtures of XY models on $`V`$ with even outside, in the cut system, by (E2). By Lemma 4(c) and (b) the difference is at most $`2\langle\cos(\theta_x+\theta_y)\rangle^{al}_{V}\le2(\pi_x+\pi_y)`$ with $`\pi`$ for the cut aligned model on $`V`$ in environment $`\rho^{(p)}\chi`$. As in Lemma 10, $`\pi_x\le\sum_v\pi_v`$ over sites $`v\in\Gamma_r`$ that are not cut. By Lemma 5, $`\pi_v\le2\beta\sum_{v'\sim v}\langle\cos\theta_{v'}\rangle^{al,cut}_V`$. By Remark 1 each term is at most $`t_{v'}^{B_{2l}(z(v))}(\rho^{(p)})\le e^{-c_0l}`$, since $`v'\in B_{l+1}(z(v))`$ and $`\chi\le1`$. So $`\pi_x\le64\beta ne^{-c_0l}`$ and the total change of $`\log\hat G`$ is at most $`C n^3e^{-c_0l}`$. $`\square`$

Note that in Lemma 11 we used the one-point function $`t`$ and not $`\pi`$ to define bad blocks, because $`t`$ is monotone in the environment, in the couplings and in the domain. We do not know this for $`\pi`$.

## 9. Mixing when signs are summed, regions of any shape

**Proposition 12.** There are $`C,c\gt 0`$ such that for all finite $`D`$, all $`\mu\in\mathcal U(D)`$ and all $`A\subset D`$,

```math
\|\mu|_A-P_D|_A\|\le C\sum_{a\in A}e^{-c\,d(a)},\qquad d(a)=\mathrm{dist}(a,D^c).
```

**Nested regions.** For $`0\lt t\lt 1`$ let $`A_t=\bigcup_{a\in A}B_{td(a)}(a)\subset D`$. Fix a large number $`d^*`$ that depends on $`N,\beta`$ only. If $`d(a)\le d^*`$ for some $`a\in A`$, the claim is trivial for $`C\ge e^{cd^*}`$. So let $`d(a)\gt d^*`$ for all $`a\in A`$. For each $`x`$ within distance 2 of $`A_t`$ choose $`a=a(x)\in A`$ with $`|x-a|\le td(a)+2`$. Two facts are used many times. (G1) If $`t\lt t'\le1`$ and $`t'-t\ge\frac1{10}`$, then $`\mathrm{dist}(x,A_{t'}^c)\ge(t'-t)d(a)-2\ge\frac1{20}d(a)`$ for $`x`$ within distance 2 of $`A_t`$, where $`A_1:=D`$. (G2) For each $`c'\gt 0`$, $`\sum_xe^{-c'd(a(x))}\le\sum_{a\in A}(2d(a)+7)^2e^{-c'd(a)}\le C\sum_{a\in A}e^{-c'd(a)/2}`$, the first sum over all $`x`$ within distance 2 of $`A_t`$. So a sum over such $`x`$ of terms at most $`Ce^{-c\,\mathrm{dist}(x,A^c_{t'})}`$, or of fixed powers of such terms, is at most $`S:=C\sum_{a\in A}e^{-cd(a)}`$ with new constants. We may take $`S\le1`$, and $`S`$ may change from line to line.

*Proof for N = 3.* Let $`D_0=A_{0.6}`$, $`D_1=A_{0.4}`$, $`D_2=A_{0.2}`$ and $`\mu'=P_D`$. By (E3) both laws have the form required in Lemma 7.
*(i).* Let $`\nu`$ be the law of $`X=|s^3|`$ on $`D`$ under $`P_D^{e_1}`$. By Lemma 3(b), under $`\mu`$ the law of each $`|s^i|`$ on $`D`$ is above its law for a boundary $`e\perp e_i`$. So by Lemma 4(a) $`E_\mu(s^i_x)^2\ge\frac13-\frac13p_x^D`$ for $`i=1,2,3`$. The three squares add up to 1. Hence $`E_\mu[X_x^2]\le1-2(\frac13-\frac13p_x^D)=\frac13+\frac23p_x^D`$, while $`E_\nu[X_x^2]\ge\frac13-\frac13p_x^D`$. The law of $`X`$ under $`\mu`$ is above $`\nu`$, so there is a coupling with $`\underline X\le X`$, $`\underline X\sim\nu`$ and $`E(X_x^2-\underline X_x^2)\le p_x^D`$. The same holds for $`\mu'`$. Glue the two couplings along $`\underline X`$. Then $`E\sum_{D_0}|X_x^2-X_x'^2|^{1/2}\le2\sum_{D_0}(p_x^D)^{1/2}\le S`$ by Proposition 6.
*(ii).* Let $`D_j`$ be $`D_0`$ or $`D_1`$. $`t_x^{D_j}(\sqrt{1-X^2})`$ decreases in $`X`$. By (E2) and Lemma 3(b) the law of $`X_{D_j}`$ under $`\mu`$ is above its law under $`P_{D_j}^{e_1}`$. So $`E_\mu t^{D_j}_x\le E_{D_j}^{e_1}[t_x^{D_j}(r)]\le E_{D_j}^{e_1}[\pi_x^{D_j}(r)]=p_x^{D_j}`$ by Lemma 5. The last equality holds because under $`P_{D_j}^{e_1}`$, given $`X`$, the angles follow the aligned XY model. Proposition 6, (G1) and (G2) give (ii). The same holds for $`\mu'`$.
*(iii).* For $`x\in D_2`$ let $`B=B_{d(a(x))/20}(x)\subset D_1`$. By Lemma 1(c) $`\langle\sigma_x\rangle^+_{D_1,X}\le\langle\sigma_x\rangle^+_{B,X}`$, which is increasing in $`X`$. Under $`\mu'=P_D`$ the law of $`X_B`$ is below its law under $`P_B^{e_3}`$ by Lemma 3(a), so the mean is at most $`p_x^B\le Ce^{-cd(a(x))}`$. Under $`\mu`$ use the coupling of (i). By (F1) and (F2) $`|\langle\sigma_x\rangle^+_{B,X}-\langle\sigma_x\rangle^+_{B,X'}|\le C\sum_{y\in B}|X_y^2-X_y'^2|^{1/2}`$, with mean at most $`\sum_{y\in B}C(p_y^D)^{1/2}\le Ce^{-cd(a(x))}`$. Now sum over $`x`$.
*End.* Lemma 7 gives a coupling with error $`S`$ on $`D_2`$. We have $`A^+\subset D_2`$. Given all spins outside $`A`$, the spins in $`A`$ follow the Gibbs measure with these boundary spins, under $`\mu`$ and under $`\mu'`$. By (F1) the two laws differ by at most $`16\beta\sum|s_y-s_y'|_1`$, the sum over the neighbours $`y\in D_2\setminus A`$ of $`A`$. So $`\|\mu|_A-\mu'|_A\|\le P(\mathcal F)+16\beta E[1_{\mathcal F^c}\sum_{D_2}|s_y-s'_y|_1]\le S`$. $`\square`$

*Proof for N = 4.* Let $`m`$ be the even outside of $`\mu`$, and $`R`$ the law of $`X`$ on $`D`$ under $`P_D`$. The law of $`X`$ under $`\mu`$ is $`w=GR/R(G)`$ with $`G=\prod_{p=1,2}Z^m_p(\rho^{(p)}(X))/Z^f_p(\rho^{(p)}(X))`$, where $`Z^m_p`$ and $`Z_p^f`$ are the XY partition functions of pair $`p`$ on $`D`$ with this even outside and with free boundary. Let $`D'=A_{0.8}`$ and

```math
G_{out}(X)=\prod_pZ_p^m(\rho^{(p)}(X)1_{D\setminus D'})/Z_p^f(\rho^{(p)}(X)1_{D\setminus D'}),\qquad\tilde w=G_{out}R/R(G_{out}).
```

$`G_{out}`$ depends on $`X`$ outside $`D'`$ only. For $`z`$ within distance 2 of $`D'`$ let $`l(z)=\lfloor\frac12(\mathrm{dist}(z,D^c)-1)\rfloor`$.
*Step 1, $`|\log G-\log G_{out}|\le\Psi`$ with $`\Psi(X)=C\sum_p\sum_zt_z^{B_{l(z)}(z)}(\rho^{(p)}(X))`$, the sum over $`z`$ within distance 2 of $`D'`$.* Put $`\rho_u=\rho^{(p)}(1_{D\setminus D'}+u1_{D'})`$ for $`u\in[0,1]`$. The derivative of $`\log(Z_p^m/Z_p^f)(\rho_u)`$ in $`u`$ is the sum over edges $`xy`$ with an end in $`D'`$ of $`J_{xy}\frac{d(\rho_{u,x}\rho_{u,y})}{du}(\langle\cos(\theta_x-\theta_y)\rangle^m_{\rho_u}-\langle\cos(\theta_x-\theta_y)\rangle^f_{\rho_u})`$. All these edges lie inside $`D`$. By Lemma 4(c), 4(b) and Lemma 5 the last difference is at most $`\pi_x^D(\rho_u)+\pi_y^D(\rho_u)\le2\beta(\sum_{z\sim x}+\sum_{z\sim y})t_z^D(\rho_u)`$ in modulus. By Remark 1 and $`\rho_u\le\rho^{(p)}`$ we have $`t_z^D(\rho_u)\le t_z^{B_{l(z)}(z)}(\rho^{(p)})`$. Integrate over $`u`$ and sum over $`p`$.
*Step 2, $`E_v[t_z^{B_{l(z)}(z)}(\rho^{(p)}(X))]\le Ce^{-cd(a(z))}`$ for $`v=w`$ and for $`v=\tilde w`$.* Let $`n=\mathrm{dist}(z,D^c)-1`$, so that $`B_n(z)\subset D`$, and $`n\ge\frac1{20}d(a(z))-1`$. Fix the value $`\eta`$ of $`X`$ on $`D\setminus B_n(z)`$. We apply Proposition 9 in $`B_n(z)`$ to the field $`\xi=X_{B_n(z)}`$, with the conditional law $`R^\eta`$ of $`R`$ in place of $`R`$ and with $`G(\eta,\cdot)`$ or $`G_{out}(\eta,\cdot)`$, times a constant, in place of $`G`$. The bad events are those of Lemma 11. (H1) and (H3) are Lemma 11. *(H2):* let $`c_0=c_1/4`$. Given $`X`$ outside $`B_{8l}(z')`$, the law of $`X`$ on $`B=B_{2l}(z')`$ under $`R^\eta`$ is below its law under $`P_B^{hi}`$ and above its law under $`P_B^{lo}`$ by Lemma 3(a). $`t^B_y(X)`$ increases in $`X`$ and $`t^B_y(\sqrt{1-X^2})`$ decreases. Under $`P_B^{hi}=P_B^{e_1}`$ the mean of $`t_y^B(X)`$ is at most that of $`\pi_y^B(X)`$, which is $`p^B_y`$, and the other case is the same with the pairs exchanged. So both have mean at most $`p_y^B\le C_1e^{-c_1(l-1)}`$ for $`y\in B_{l+1}(z')`$. By Markov's inequality the conditional probability of $`\mathrm{Bad}_l(z')`$ is at most $`2(2l+3)^2C_1e^{c_1}e^{-c_1l+c_0l}\le e^{-c_0l}`$ for $`l\ge l_0`$. So Proposition 9 applies when $`n\ge n_0`$. Off an event of $`v`$-probability at most $`e^{-c_2n}`$, the law of $`X_{B_{n^*}(z)}`$ under $`v`$ given $`X`$ outside is within $`e^{-c_2n}`$ of its law under $`R`$. With $`l=l(z)=\lfloor n/2\rfloor\le n^*`$, the mean of $`t_z^{B_l(z)}(\rho^{(p)})`$ under $`R`$ given $`X`$ outside $`B_l(z)`$ is at most $`p_z^{B_l(z)}\le Ce^{-cn}`$, as in the proof of (H2). Since $`0\le t\le1`$, the claim follows, with a larger $`C`$ to cover $`n\lt n_0`$.
*Step 3.* By Steps 1 and 2, (G1) and (G2), $`w(\Psi)+\tilde w(\Psi)\le S`$. We have $`w=e^\psi\tilde w/\tilde w(e^\psi)`$ with $`\psi=\log G-\log G_{out}`$, which is bounded. So Lemma 8 gives $`\|w-\tilde w\|\le S`$. Let $`\tilde\mu`$ have the law $`\tilde w`$ of $`X`$ and the same conditional law of the spins given $`X`$ as $`\mu`$. Then $`\|\mu-\tilde\mu\|\le S`$.
*Step 4, Lemma 7 for $`\tilde\mu`$ and $`\mu'=P_D`$, with $`D_0=A_{0.6}`$, $`D_1=A_{0.4}`$, $`D_2=A_{0.2}`$.* Since $`G_{out}`$ does not depend on $`X_{D'}`$, for every $`\bar D\subset D'`$ the law of $`X_{\bar D}`$ given $`X_{D\setminus\bar D}`$ under $`\tilde w`$ is the one under $`R`$. By Lemma 3(a) it lies between the laws under $`P_{\bar D}^{lo}`$ and $`P_{\bar D}^{hi}`$. *(i):* take $`\bar D=D'`$. Both $`\tilde w`$ and $`R`$, restricted to $`D'`$, are above $`\nu`$, the law of $`X`$ under $`P^{lo}_{D'}`$, and below the law for $`hi`$. By (4.1) they can be coupled with $`\underline X\sim\nu`$, $`\underline X\le X`$, and $`E(X_x^2-\underline X_x^2)\le p_x^{D'}`$. Glue along $`\underline X`$ as for $`N=3`$. The sum over $`D_0`$ of $`2(p_x^{D'})^{1/2}`$ is at most $`S`$. *(ii):* take $`\bar D=D_0`$ and $`\bar D=D_1`$. As in (H2) the means of $`t_x^{\bar D}(\rho^{(p)})`$ are at most $`p_x^{\bar D}`$, under $`\tilde w`$ and under $`R`$. Now (G1) and (G2) apply.
*End.* Lemma 7 gives a coupling of $`\tilde\mu`$ and $`P_D`$ with error $`S`$ on $`D_2`$. Combine it with a coupling of $`\mu`$ and $`\tilde\mu`$ that agrees with probability at least $`1-S`$, and add the event of disagreement to $`\mathcal F`$. This is a coupling of $`\mu`$ and $`P_D`$ with error $`S`$ on $`D_2`$. Given the spins outside $`A`$, both $`\mu`$ and $`P_D`$ are Gibbs in $`A`$, and the proof ends as for $`N=3`$. $`\square`$

*Remark 3.* For $`N=4`$ the reference tilt $`\tilde w`$ is needed for the following reason. Comparing $`w`$ and $`R`$ directly on $`D'`$ for a fixed outside value $`\eta`$ requires control of $`R`$ near the boundary of $`D'`$ for a value $`\eta`$ that is typical for $`w`$ and not for $`R`$. The measure $`\tilde w`$ has typical $`\eta`$ and the conditional law of $`R`$ inside.

## 10. Boxes with arbitrary boundary spins

**Proposition 13.** There are $`C,c\gt 0`$ with $`\|P^\zeta_{B_L}|_{B_{L/4}}-P_{B_L}|_{B_{L/4}}\|\le Ce^{-cL}`$ for all $`L\ge1`$ and all $`\zeta`$.

*Proof.* It is enough to treat large $`L`$. First a bound that is also used later. *For all finite $`B\subset\Lambda`$, all $`i`$ and all $`y`$ with $`B_d(y)\subset B`$,*

```math
E_{P_\Lambda}\langle\sigma_y\rangle^+_{B,|s^i|}\le Ce^{-c_1d}.\tag{10.1}
```

By symmetry of the free measure we may take $`i=3`$ for $`N=3`$ and $`i=1`$ for $`N=4`$. For $`N=3`$ the magnetisation increases in $`X_B`$, whose law is below that of $`P_B^{hi}`$ by Lemma 3(a), so the mean is at most $`p_y^B`$. For $`N=4`$, given $`X`$, the law of $`|\cos\theta|`$ on $`B`$ is below the aligned one by Lemma 3(c), so the conditional mean is at most $`\pi_y^B(X)\le2\beta\sum_{y'\sim y}t^B_{y'}(X)`$ when $`d\ge1`$. This increases in $`X`$, so by Lemma 3(a) and Lemma 5 the mean is at most $`2\beta\sum_{y'\sim y}p^B_{y'}`$. Proposition 6 gives (10.1).
Let $`R`$ be the law of $`M`$ on $`B_L`$ under $`P_{B_L}`$, and $`w`$ its law under $`P^\zeta_{B_L}`$. Given $`M`$ the signs are independent Ising models, so $`w=GR/R(G)`$ with $`G`$ as in Lemma 10. Lemma 10 gives (H1) and (H3) for the bad events defined there. *(H2):* let $`B=B_{2l}(z)`$. Given $`M`$ outside $`B_{8l}(z)`$, the law under $`P_{B_L}`$ in $`B_{8l}(z)`$ is in $`\mathcal U(B_{8l}(z))`$ by (E1). By (10.1) and Markov's inequality $`P_{B_{8l}(z)}(\mathrm{Bad}_l(z))\le Cl^2e^{-(c_1-c_0)l}`$. Proposition 12 with $`D=B_{8l}(z)`$ and $`A=B`$ gives

```math
R(\mathrm{Bad}_l(z)\mid M\text{ outside }B_{8l}(z))\le Cl^2e^{-(c_1-c_0)l}+C(4l+1)^2e^{-6cl}\le e^{-c_0l}
```

for $`l\ge l_0`$, when $`c_0`$ is chosen small enough. This is (H2).

*Conclusion.* Apply Proposition 9 with $`n=L`$ and let $`F,n^*,l_2,r^*`$ be as there. Compare $`P^\zeta_{B_L}`$ with $`P_{B_L}`$ on $`B_{n^*/2}`$ in three steps.
1. Off $`F`$ no site of $`\Gamma_{r^*}`$ is cut. By the argument in the proof of Lemma 10, given $`M\notin F`$, the signs on $`B_{n^*}`$ under $`P^\zeta_{B_L}`$ and under $`P_{B_L}`$ differ in law by at most $`\sum_i\sum_{x\in B_{n^*}}\langle\sigma_x\rangle^+_V\le CL^3e^{-c_0l_2}`$. So up to $`w(F)+CL^3e^{-c_0l_2}`$ we may replace the signs under $`P_{B_L}^\zeta`$ by signs drawn from the free Ising models given $`M`$. Call the result $`\tilde P`$. Under $`\tilde P`$ the moduli have law $`w`$ and the law of the signs given the moduli is that of $`P_{B_L}`$.
2. Off $`F`$, given $`M`$ on $`B_L\setminus B_{n^*}`$, the law of $`M`$ on $`B_{n^*}`$ under $`w`$ and under $`R`$ differ by at most $`e^{-c_2L}`$. So given $`M_{B_L\setminus B_{n^*}}=\eta\notin F`$, the spins on $`B_{n^*}`$ under $`\tilde P`$ have the law $`P_{B_L}(\cdot\mid M_{B_L\setminus B_{n^*}}=\eta)`$ up to $`e^{-c_2L}`$.
3. This law, restricted to $`B_{n^*}`$, is in $`\mathcal U(B_{n^*})`$. By Proposition 12 its restriction to $`B_{n^*/2}`$ is within $`Ce^{-cL}`$ of $`P_{B_{n^*}}`$, for almost every $`\eta`$.
So $`\|P^\zeta_{B_L}|_{B_{n^*/2}}-P_{B_{n^*}}|_{B_{n^*/2}}\|\le Ce^{-cL}`$. Averaging step 3 over the law of $`\eta`$ under $`P_{B_L}`$ gives the same bound for $`P_{B_L}`$. Since $`n^*/2\ge0.37L\ge L/4`$, the claim follows. $`\square`$

## 11. Regions of any shape

*Proof of Theorem A.* Let $`U`$ be finite, $`A\subset U`$, $`d(a)=\mathrm{dist}(a,U^c)`$ and $`D=A_{1/2}=\bigcup_{a\in A}B_{d(a)/2}(a)`$. As in Section 9 we may take $`d(a)\gt d^*`$ for all $`a\in A`$, and $`S`$ denotes a sum $`C\sum_{a\in A}e^{-cd(a)}`$. We show $`\|P^\zeta_U|_A-P_D|_A\|\le S`$ for every $`\zeta`$, and the same for $`P_U`$. Since $`P_D`$ does not depend on $`\zeta`$, the theorem follows.
*Exploration.* Given the spins, open the edge $`xy`$ with $`x,y\in U`$ for copy $`i`$ with probability $`1-e^{-2J_{xy}|s^i_xs^i_y|}`$ if the signs $`\sigma^i_x,\sigma^i_y`$ agree, and the edge $`xy`$ with $`y\notin U`$ in the same way with $`s_y=\zeta_y`$. All choices are independent. Let $`C_i\subset U`$ be the set of sites that are connected to $`U^c`$ by open edges of copy $`i`$. Since $`e^{K\sigma\sigma'}=e^{-K}+(e^K-e^{-K})1\{\sigma=\sigma'\}`$, the joint weight of signs and bonds given $`M`$ is a product over $`i`$ and over edges, with factor $`(e^{K}-e^{-K})1\{\sigma=\sigma'\}`$ for open and $`e^{-K}`$ for closed edges, $`K=J_{xy}|s^i_xs^i_y|`$.
*Given the clusters.* Let $`\mathcal G`$ be the event that $`C_i\cap D^+=\emptyset`$ for all $`i`$. The sets $`C_i`$ take finitely many values. Fix values $`c_1,\dots,c_N\subset U`$ with $`c_i\cap D^+=\emptyset`$ and put $`W_i=U\setminus c_i`$, so that $`D^+\subset W_i`$. On $`\{C_i=c_i\}`$ all edges of copy $`i`$ between $`c_i`$ and $`W_i`$ are closed, and so are the edges from $`W_i`$ to $`U^c`$. The event $`\{C_i=c_i\}`$ says exactly this, and that the open edges with an end in $`c_i`$ connect every site of $`c_i`$ to $`U^c`$. It puts no condition on the bonds inside $`W_i`$. Sum the joint weight over all bonds with $`C_i=c_i`$. The bonds inside $`W_i`$ sum to $`e^{K\sigma\sigma'}`$ for each edge. So the density of the spins on $`U`$ together with the event $`\{C_i=c_i\ \forall i\}`$ is, up to a constant,

```math
\prod_{i\le N}a_i\big((s^i_x)_{x\in c_i}\big)\prod_{x\in c_i,\,y\in W_i}e^{-J_{xy}|s^i_xs^i_y|}\prod_{x\in W_i,\,y\notin U}e^{-J_{xy}|s^i_x\zeta^i_y|}\exp\Big(\sum_{xy,\ x,y\in W_i}J_{xy}s^i_xs^i_y\Big),\tag{11.1}
```

where the products and the sum are over edges, and $`a_i`$ is the sum over the bonds with an end in $`c_i`$ and no end in $`W_i`$. In the first product no $`x`$ is in $`D`$. In the second product no $`y`$ is in $`D`$, since $`x\in c_i`$ is not in $`D^+`$. In the third product no $`x`$ is in $`D`$, since $`D^+\subset U`$. So only the last factor depends on the spins in $`D`$.
Now condition also on the signs of copy $`i`$ on $`c_i`$ and on $`M`$ on $`U\setminus D`$. By (11.1) the conditional density of the spins in $`D`$ is proportional to the sum over the signs of copy $`i`$ on $`W_i\setminus D`$, for all $`i`$, of $`\prod_i\exp(\sum_{x,y\in W_i}J_{xy}s^i_xs^i_y)`$. The edges with both ends in $`W_i\setminus D`$ give, after normalisation, the free Ising model of copy $`i`$ on $`W_i\setminus D`$ with couplings $`J_{xy}|s^i_xs^i_y|\ge0`$. Its marginal on the outside neighbours of $`D`$ is $`\pi_i`$. The other edges are those of the definition of $`\mathcal U(D)`$, with the given moduli as $`m^i_y`$, and $`\sum_i(m_y^i)^2=1`$. So the conditional law of the spins in $`D`$ is in $`\mathcal U(D)`$. By Proposition 12 this conditional law restricted to $`A`$ is within $`S`$ of $`P_D`$, because $`\mathrm{dist}(a,D^c)\ge d(a)/2`$. For $`P_U`$ no exploration is needed, since $`P_U`$ given $`M`$ outside $`D`$ is in $`\mathcal U(D)`$.
*The clusters stay near the boundary.* It remains to show $`P(\mathcal G^c)\le S`$. Let $`v\in D^+`$, let $`a\in A`$ with $`|v-a|\le d(a)/2+1`$, and put $`L=\mathrm{dist}(v,U^c)-1\ge d(a)/2-2`$, $`B=B_{\lfloor L/4\rfloor}(v)`$. Given $`M`$, the bonds of copy $`i`$ have the weight of the random-cluster model in which $`U^c`$ is one vertex $`g`$, restricted to the event that no cluster contains boundary spins of both signs. (A cluster that touches the boundary has its sign forced in both cases, so the factors 2 for free clusters agree.) That event is decreasing. By positive association, and by monotonicity when the boundary moduli are raised to 1, $`P(v\in C_i\mid M)\le\langle\sigma_v\rangle^+_{U,|s^i|}\le\langle\sigma_v\rangle^+_{B,|s^i|}`$. The last quantity is a function of the spins in $`B`$ with values in $`[0,1]`$. Given the spins outside $`B_L(v)\subset U`$, the law in $`B_L(v)`$ is some $`P^{\zeta'}_{B_L(v)}`$. By Proposition 13 and (10.1), $`E_{P^\zeta_U}\langle\sigma_v\rangle^+_{B,|s^i|}\le Ce^{-cL}`$. Sum over $`i`$ and over $`v\in D^+`$ as in (G2). $`\square`$

## 12. Strong mixing in rectangles

A *rectangle* is $`V=\{a_1,\dots,b_1\}\times\{a_2,\dots,b_2\}`$ with $`a_i\le b_i`$. For $`y\notin V`$ adjacent to $`V`$ and $`\ell\ge0`$ let $`u_{V,y}(\ell)`$ be the supremum of $`\|P^\zeta_V|_{\{|x-y|\gt \ell\}}-P^{\zeta'}_V|_{\{|x-y|\gt \ell\}}\|`$ over all $`\zeta,\zeta'`$ that differ only at $`y`$, and let $`u(\ell)`$ be the supremum of $`u_{V,y}(\ell')`$ over all $`V,y`$ and all $`\ell'\ge\ell`$.

**Lemma 14.** There are $`c_3\gt 0`$ and $`\ell_0`$ depending on $`N,\beta`$ only with $`u(\ell)\le\exp(-c_3\ell/\log\ell)`$ for $`\ell\ge\ell_0`$.

The idea is as follows. A cut of $`V`$ by a sphere around $`y`$ touches the boundary of $`V`$ in a few places only. Away from these places Theorem A makes the two systems agree, and in these places finitely many spins agree by chance with a fixed positive probability.

*Proof.* Let $`C,c`$ be the constants of Theorem A, with $`C\ge1`$. For $`x\in V`$ let $`h(x)=\mathrm{dist}(x,V^c)`$. Put $`S_r=\{x\in V:|x-y|=r\}`$ and $`V_r=\{x\in V:|x-y|\le r\}`$.
*Admissible radii.* Let $`m\ge1`$ be an integer. Call $`r\ge1`$ admissible if for $`i=1,2`$ and for both signs the number $`q=y_i\pm r`$ is either outside $`[a_i,b_i]`$ or satisfies $`\min(q-a_i+1,b_i+1-q)\gt m`$. At most $`8m`$ radii are not admissible. Let $`r`$ be admissible. A site $`x\in S_r`$ has $`x_i=y_i\pm r`$ for some $`i`$ and some sign, and then the distance of $`x`$ to $`V^c`$ in direction $`i`$ is larger than $`m`$. So if $`h(x)=h\le m`$, then $`h`$ is the distance in the other direction, which leaves at most 2 sites for each of the four choices of $`i`$ and the sign. Hence $`S_r`$ has at most 8 sites with $`h(x)=h`$ for each $`h\le m`$, and at most $`8r`$ sites in total.
*One step.* Let $`h_0`$ be an integer with $`8C\sum_{h\gt h_0}e^{-ch}\le\frac14`$. Let $`\ell`$ be large and $`m=\lceil K\log\ell\rceil\ge h_0`$, with $`K`$ so large that $`16C\ell e^{-cm}\le\frac14`$ for all $`\ell\ge\ell_0`$. Let $`0\le r\lt r'\le\ell`$ with $`r'-r\ge m`$ and $`r'`$ admissible. Let $`s,s'`$ be two configurations on $`V_r`$. They are arbitrary and may differ at every site of $`V_r`$. Take each of them together with outside spins of $`V`$, where the two choices of outside spins agree except possibly at $`y`$. Theorem A is uniform in the boundary spins, so it covers such pairs. Let $`\nu,\nu'`$ be the laws of the spins on $`S_{r'}`$ in the Gibbs measures on $`V\setminus V_r`$ with these boundary spins. Divide $`S_{r'}`$ into the high part $`\{h(x)\gt h_0\}`$ and the low part, which has at most $`8h_0`$ sites. A site $`x`$ of $`S_{r'}`$ has distance at least $`\min(h(x),m)`$ from the complement of $`V\setminus V_r`$. So by Theorem A for the region $`V\setminus V_r`$ the laws of the high parts differ by at most

```math
C\sum_{x\in S_{r'},h(x)\gt h_0}\big(e^{-ch(x)}+e^{-cm}\big)\le 8C\sum_{h_0\lt h\le m}e^{-ch}+2C\cdot8\ell e^{-cm}\le\frac12 .
```

So the minimum of the two laws of the high part has mass at least $`\frac12`$. Given the high part and everything else, the density of the low spins with respect to the uniform measure is at least $`\theta:=e^{-8\beta\cdot8h_0}`$, since at most $`4\cdot8h_0`$ edges touch the low part and each contributes a factor between $`e^{-\beta}`$ and $`e^\beta`$, in the numerator and in the normalisation. This holds for $`\nu`$ and for $`\nu'`$. So the minimum $`\nu\wedge\nu'`$ has mass at least $`\theta/2`$.
*Iteration.* Fix $`\ell`$. For $`r\le\ell`$ let $`\Delta(r)`$ be the supremum of the distance of the laws on $`\{x\in V:|x-y|\gt \ell\}`$ for two boundary conditions of $`V\setminus V_r`$ as above. By the Markov property the law on $`\{|x-y|\gt \ell\}`$ is $`\int\nu(d\eta)\kappa(\eta)`$, where $`\kappa(\eta)`$ is this law given the spins $`\eta`$ on $`S_{r'}`$ and the outside spins, which agree there because $`r'\ge1`$. The two laws $`\kappa(\eta),\kappa(\eta')`$ differ by at most $`\Delta(r')`$. Remove the common part $`\nu\wedge\nu'`$. This gives $`\Delta(r)\le(1-\frac\theta2)\Delta(r')`$. (If $`S_{r'}`$ is empty, then $`V\setminus V_{r'}`$ is empty and $`\Delta(r)=0`$, since the distance to $`y`$ changes by at most 1 along lattice paths in $`V`$.)
There are at least $`\ell-8m`$ admissible radii in $`[1,\ell]`$. Start with $`r_0=0`$ and let $`r_{j+1}`$ be the first admissible radius that is at least $`r_j+m`$. Each interval $`[r_j,r_j+m)`$ contains at most $`m`$ admissible radii, so at least $`\frac{\ell-8m}m-1\ge\frac{\ell}{2m}`$ steps are possible for large $`\ell`$. Hence $`u_{V,y}(\ell)\le\Delta(0)\le(1-\frac\theta2)^{\ell/(2m)}`$, uniformly in $`V`$ and $`y`$. As $`m\le2K\log\ell`$ and $`\ell/\log\ell`$ increases for $`\ell\ge3`$, the lemma follows. $`\square`$

If $`\zeta`$ and $`\zeta'`$ differ on a set $`Y`$ of neighbours of $`V`$, change one spin after the other. The laws on $`\{x:\mathrm{dist}(x,Y)\gt \ell\}`$ then differ by at most $`|Y|u(\ell)`$.

## 13. Block dynamics: proof of Theorems B and C

*Credits.* For compact spins it is known that strong mixing, a uniform spectral gap and a uniform logarithmic Sobolev inequality are equivalent, when each of them is asked in all finite subsets of $`\mathbb Z^d`$ (Stroock and Zegarlinski 1992, stated as Theorem 8.8 in the lectures of Guionnet and Zegarlinski). Theorem B is proved for rectangles only, so this theorem cannot be applied as it is stated. We give a direct proof for all rectangles, thin ones included. See Section 22, item 8.

**Choice of l.** For an integer $`l`$ let $`q=\lceil l^{2/5}\rceil`$ and $`\lambda=1+\eta`$ with $`\eta=l^{-4/5}`$. By Lemma 14 we can fix $`l`$, depending on $`N,\beta`$ only, with

```math
8l\big((2q+1)^2+l^2u(q)\big)\le\tfrac12l^2,\qquad 8l\,u(q)\lambda^{4l}\le\tfrac\eta{16}.\tag{13.1}
```

Indeed $`l\cdot q^2`$ is of order $`l^{9/5}`$, and $`\lambda^{4l}\le e^{4l^{1/5}}`$ while $`u(q)\le\exp(-c\,l^{2/5}/\log l)`$.
For a rectangle $`V`$ and $`z\in\mathbb Z^2`$ let $`Q_z=(z+\{1,\dots,l\}^2)\cap V`$. Let $`\mathcal Z`$ be the set of $`z`$ with $`Q_z\ne\emptyset`$ and $`M_V=|\mathcal Z|`$. Every $`Q_z`$ is a rectangle. Every $`v\in V`$ lies in exactly $`l^2`$ of the $`Q_z`$, and every site $`v`$ outside $`Q_z`$ that is adjacent to $`Q_z`$ has exactly one neighbour in it. For given $`v\in V`$ there are at most $`4l`$ such $`z`$, because $`v`$ is then next to the full square $`z+\{1,\dots,l\}^2`$ and outside it. For a site $`y\notin V`$ this count is different. If $`y`$ is adjacent to $`V`$, it has exactly one neighbour $`x_0`$ in $`V`$, and $`Q_z`$ is adjacent to $`y`$ if and only if $`x_0\in Q_z`$, which holds for exactly $`l^2`$ values of $`z`$. Let $`\partial Q_z`$ be the set of the sites in $`V\setminus Q_z`$ that are adjacent to $`Q_z`$.
Let $`E_z`$ be the conditional expectation under $`P^\zeta_V`$ given all spins outside $`Q_z`$, and $`T=T^\zeta=M_V^{-1}\sum_{z\in\mathcal Z}E_z`$. This is the transition operator of a Markov chain that picks $`z`$ uniformly and draws the spins in $`Q_z`$ again.

**Contraction.** Let $`y\in\mathbb Z^2`$ and $`\varphi(x)=1`$ for all $`x`$, or $`\varphi(x)=e^{|x-y|/(2l)}`$ for all $`x`$. Let $`W`$ be the transport distance on laws on $`V`$ for the cost $`\sum_x\varphi(x)1\{s_x\ne s'_x\}`$. *For all laws $`\mu,\mu'`$ on $`V`$, $`W(\mu T,\mu'T)\le(1-\frac{l^2}{2M_V})W(\mu,\mu')`$.*
*Proof.* Let first $`\mu,\mu'`$ be point masses at $`s,s'`$ that differ only at $`v\in V`$. Use the same $`z`$ for both. If $`v\in Q_z`$, which holds for $`l^2`$ values of $`z`$, the results can be taken equal. If $`v\notin Q_z\cup\partial Q_z`$, the same new spins can be used, and the cost stays $`\varphi(v)`$. If $`v\in\partial Q_z`$, the laws in $`Q_z`$ for the two boundary conditions differ by at most $`u(q)`$ on $`\{|x-v|\gt q\}`$. Take a coupling that agrees there with probability at least $`1-u(q)`$. Since $`\varphi(x)\le2\varphi(v)`$ for $`|x-v|\le l`$, the mean new cost is at most $`\varphi(v)[1+2((2q+1)^2+l^2u(q))]`$. The mean over $`z`$ is at most $`\varphi(v)[1-\frac{l^2}{M_V}+\frac{4l}{M_V}2((2q+1)^2+l^2u(q))]\le\varphi(v)(1-\frac{l^2}{2M_V})`$ by (13.1). Two arbitrary configurations are joined by a path of changes at the single sites where they differ. Glue the couplings along the path. All couplings are given by formulas (the minimum of two densities on the diagonal, products on the rest), so they are measurable. Average over an optimal coupling of $`\mu,\mu'`$. $`\square`$

*Proof of Theorem B.* Let first $`Y=\{y\}`$, $`\mu=P^\zeta_V`$, $`\mu'=P^{\zeta'}_V`$, and $`\varphi(x)=e^{|x-y|/(2l)}`$. For the same start $`s`$, one step with $`T^\zeta`$ and one with $`T^{\zeta'}`$ differ only when $`Q_z`$ is adjacent to $`y`$, which holds for exactly $`l^2`$ values of $`z`$. For such $`z`$ take a coupling in $`Q_z`$ that agrees on $`\{|x-y|\gt q\}`$ with probability at least $`1-u(q)`$. The results agree outside $`Q_z`$, and $`\varphi(x)\le2\varphi(y)=2`$ in $`Q_z`$, so the mean cost is at most $`2((2q+1)^2+l^2u(q))`$. This is at most $`\frac l8`$ by the first condition in (13.1). So the transport distance of the results is at most $`\frac{l^2}{M_V}\cdot\frac l8`$, also after averaging over the start $`s`$. Since $`\mu T^\zeta=\mu`$ and $`\mu'T^{\zeta'}=\mu'`$,

```math
W(\mu,\mu')\le W(\mu T^\zeta,\mu'T^\zeta)+W(\mu'T^\zeta,\mu'T^{\zeta'})\le\Big(1-\frac{l^2}{2M_V}\Big)W(\mu,\mu')+\frac{l^2}{M_V}\cdot\frac l8.
```

$`W(\mu,\mu')`$ is finite, so $`W(\mu,\mu')\le\frac l4`$. An optimal coupling exists by compactness, since the cost is lower semicontinuous. It satisfies $`E\sum_xe^{|x-y|/(2l)}1\{s_x\ne s_x'\}\le\frac l4`$. So $`P(s_x\ne s'_x)\le Ce^{-c|x-y|}`$ with $`C=\frac l4`$ and $`c=\frac1{2l}`$, and $`l`$ depends on $`N,\beta`$ only. For general $`Y`$ change one outside spin after the other, glue the couplings, and use the union bound. $`\square`$

*Proof of Theorem C.* Let $`\mu=P_V^\zeta`$. Each $`E_z`$ is an orthogonal projection in $`L^2(\mu)`$, so $`T`$ is self-adjoint with $`0\le T\le1`$. For bounded $`f`$ and $`\varphi=1`$ the contraction gives $`\|T^nf-\mu(f)\|_\infty\le2\|f\|_\infty|V|\varrho^n`$ with $`\varrho=1-\frac{l^2}{2M_V}`$. So the spectral measure of $`f-\mu(f)`$ for $`T`$ gives no mass to $`(\varrho,1]`$. Bounded functions are dense in $`L^2(\mu)`$, so

```math
\mathrm{Var}(f)\le\frac{2M_V}{l^2}\langle f,(1-T)f\rangle=\frac2{l^2}\sum_{z\in\mathcal Z}E[\mathrm{Var}_{Q_z}(f)],
```

where $`\mathrm{Var}_{Q_z}`$ is the variance in the spins of $`Q_z`$ given the others. Given the outside, the density $`g`$ of the spins in $`Q_z`$ with respect to the uniform product measure $`\mathbf u`$ satisfies $`\sup g/\inf g\le e^{a}`$ with $`a=2\beta\cdot4l^2`$, since at most $`4l^2`$ edges touch $`Q_z`$. So, with the variance as an infimum over constants and with the Efron-Stein inequality for $`\mathbf u`$,

```math
\mathrm{Var}_{Q_z}(f)\le\sup g\,\mathrm{Var}_{\mathbf u}(f)\le\sup g\sum_{x\in Q_z}E_{\mathbf u}[\mathrm{Var}_{\mathbf u,x}(f)]\le e^{a}\sum_{x\in Q_z}E_{Q_z}[\mathrm{Var}_{\mathbf u,x}(f)]\le e^{a+8\beta}\sum_{x\in Q_z}E_{Q_z}[\mathrm{Var}_x(f)].
```

The last step uses that the conditional density of $`s_x`$ has a ratio of supremum and infimum of at most $`e^{8\beta}`$. Every $`x`$ lies in $`l^2`$ of the $`Q_z`$, so $`\mathrm{Var}(f)\le2e^{a+8\beta}\sum_xE[\mathrm{Var}_x(f)]`$. For smooth $`f`$, the Poincare inequality on $`S^{N-1}`$, $`\mathrm{Var}_{\mathbf u,x}(f)\le\frac1{N-1}E_{\mathbf u,x}|\nabla_{s_x}f|^2`$, and the same comparison of densities give $`\mathrm{Var}_x(f)\le\frac{e^{8\beta}}{N-1}E_x|\nabla_{s_x}f|^2`$. These are the two Dirichlet forms of the heat bath and of the Langevin dynamics. $`\square`$

## 14. Zero-free regions: proof of Theorem D

*Credits.* The implication from strong mixing to analyticity, uniform in the volume, is part of the theory of complete analyticity of Dobrushin and Shlosman. The same Theorem 8.8 contains it, again for all finite subsets. A second known route goes from weak mixing to analyticity in the bulk, through a Glauber dynamics that couples from the past (Ott, arXiv:1905.12928 and arXiv:2003.05879, and D'Alimonte and Lammers, arXiv:2603.28734, for the XY model). We do not use it. See Section 22, item 8. The proof below is for rectangles and tori.

Let $`l,q,\eta,\lambda`$ be as in Section 13, and $`\gamma=1-\frac\eta8`$. Let $`V`$ be a rectangle with outside spins $`\zeta`$, or a torus with sides at least $`4(l+R)`$. On a torus $`Q_z`$ is a square of side $`l`$, and given the spins outside, its law is that of a square in $`\mathbb Z^2`$ with outside spins. So Lemma 14 applies to it.
Let $`P_{z}^\tau`$ be the law of the spins in $`Q_z`$ given the spins $`\tau`$ outside, for $`\Phi=0`$. For small $`\|\Phi\|`$ let $`K_zf(\tau)=K_z^\Phi f(\tau)`$ be the mean of $`f`$ under the complex measure

```math
\frac{e^{H_z}P_z^\tau(ds)}{\int e^{H_z}dP_z^\tau},\qquad H_z=\sum_{X\cap Q_z\ne\emptyset}\Phi_X .
```

Here $`f`$ is a function of the spins in $`V`$, and the spins outside $`Q_z`$ are $`\tau`$. We have $`|H_z|\le l^2\|\Phi\|=:e`$. For $`e\le\frac14`$, $`|e^{H_z}-1|\le2e`$, the denominator differs from 1 by at most $`2e\le\frac12`$, and so $`K_z^\Phi`$ is well defined and $`|K_z^\Phi f-K_z^0f|\le8e\|f\|_\infty`$.

**Lemma 15 (a good square).** Let $`A\subset V`$ be finite and not empty. For $`z\in\mathbb Z^2`$ let $`N_z(A)`$ be the set of $`v\in\partial Q_z`$ with $`\mathrm{dist}(v,A\cap Q_z)\le q`$. There is $`z`$ with $`A\cap Q_z\ne\emptyset`$ and $`|N_z(A)|\le\frac12|A\cap Q_z|`$.

*Proof.* $`\sum_z|A\cap Q_z|=l^2|A|`$. If $`v\in N_z(A)`$, there is $`a\in A`$ with $`|v-a|\le q`$ and $`v\in\partial Q_z`$. For given $`a`$ there are at most $`(2q+1)^2`$ such $`v`$, and for given $`v`$ at most $`4l`$ such $`z`$. So $`\sum_z|N_z(A)|\le4l(2q+1)^2|A|\le\frac14l^2|A|`$ by (13.1). If the claim were false, then $`|N_z(A)|\gt \frac12|A\cap Q_z|`$ for all $`z`$ with $`A\cap Q_z\ne\emptyset`$, and the sum would exceed $`\frac12l^2|A|`$. $`\square`$

Choose such a $`z=z(A)`$ for every $`A`$, by a fixed rule that depends only on $`A`$ and on the part of $`V`$ within distance $`2l`$ of $`A`$, and that commutes with translations.

**Lemma 16 (contraction in complex norm).** There is $`r_0\gt 0`$ depending on $`N,\beta,R`$ such that for $`\|\Phi\|\lt r_0`$ and every bounded function $`g`$ of $`s_A`$, $`A\ne\emptyset`$, the function $`K_{z(A)}g`$ is a sum of at most three functions $`g_j`$ of $`s_{A_j}`$ with

```math
\sum_j\lambda^{|A_j|}\|g_j\|_\infty\le\gamma\,\lambda^{|A|}\|g\|_\infty .
```

All $`A_j`$ lie within distance $`l+R`$ of $`A`$, and the $`g_j`$ depend on the outside spins $`\zeta`$ only within distance $`l+R`$ of $`A`$.

*Proof.* Let $`Q=Q_{z(A)}`$ and $`N=N_{z(A)}(A)`$. For $`\tau`$ let $`\bar\tau`$ be equal to $`\tau`$ on $`N`$ and outside $`V`$, and equal to $`e_1`$ on $`\partial Q\setminus N`$. Put
$`g_1(\tau)=\int g(s_{A\cap Q},\tau_{A\setminus Q})P_{z}^{\bar\tau}(ds)`$, $`g_2=K_z^0g-g_1`$ and $`g_3=K_z^\Phi g-K_z^0g`$.
The function $`g_1`$ depends on $`\tau`$ on $`A_1=(A\setminus Q)\cup N`$, with $`|A_1|\le|A|-|A\cap Q|+|N|\le|A|-\frac12`$, and $`\|g_1\|\le\|g\|`$.
The sites of $`\partial Q\setminus N`$ have distance larger than $`q`$ from $`A\cap Q`$. Changing these at most $`4l`$ spins one after the other changes the law on $`A\cap Q`$ by at most $`4l\,u(q)`$. So $`\|g_2\|\le8l\,u(q)\|g\|`$, and $`A_2=(A\setminus Q)\cup\partial Q`$ has at most $`|A|+4l`$ sites.
$`g_3`$ depends on the spins of $`A\setminus Q`$ and on spins at distance at most $`R`$ from $`Q`$, so $`|A_3|\le|A|+(l+2R)^2`$, and $`\|g_3\|\le8l^2\|\Phi\|\|g\|`$.
Since $`\lambda^{-1/2}=(1+\eta)^{-1/2}\le1-\frac\eta2+\frac{3\eta^2}8\le1-\frac\eta4`$ for $`\eta\le\frac23`$, the sum is at most $`\lambda^{|A|}\|g\|`$ times

```math
1-\frac\eta4+8l\,u(q)\lambda^{4l}+8l^2\|\Phi\|\lambda^{(l+2R)^2}\le1-\frac\eta4+\frac\eta{16}+\frac\eta{16}=\gamma,
```

by (13.1) and for $`\|\Phi\|\lt r_0`$ with $`r_0`$ small enough. $`\square`$

*Proof of Theorem D.* Let $`\|\Phi\|\lt r_0`$ and suppose $`Z_V(\Phi)\ne0`$. Then $`\omega=\omega_{V,\Phi}`$ is a linear functional with $`\omega(1)=1`$. By Fubini's theorem $`\omega(K_zf)=\omega(f)`$ for all $`z`$ and all bounded $`f`$, since $`K_z`$ is the conditional mean of the complex weight and its normalisation is not zero.
*A uniform bound.* Let $`f`$ be a function of $`s_A`$, $`A\neq\emptyset`$, and $`n_0(f)=\lambda^{|A|}\|f\|_\infty`$. Apply Lemma 16 to $`f`$, then to each of the resulting functions with a nonempty set, and so on. After $`n`$ rounds

```math
\omega(f)=\kappa_n+\sum_j\omega(f_{n,j}),\qquad\sum_j\lambda^{|A_{n,j}|}\|f_{n,j}\|\le\gamma^nn_0(f),
```

where the constant $`\kappa_n`$ collects the functions with empty set. The constants created in round $`k`$ have sum at most $`\gamma^kn_0(f)`$. So $`|\kappa_n|\le n_0(f)/(1-\gamma)`$. For fixed finite $`V`$ and $`\Phi`$ the functional $`\omega`$ is bounded in the sup norm, so the last sum tends to 0. Hence

```math
|\omega_{V,\Phi}(f)|\le\tfrac8\eta\lambda^{|A|}\|f\|_\infty,\tag{14.1}
```

with constants that do not depend on $`V`$, on $`\zeta`$, or on $`\Phi`$ with $`\|\Phi\|\lt r_0`$.
*No zeros.* Let $`\|\Phi\|\lt r_0`$ and $`z(u)=Z_V(u\Phi)`$, $`u\in[0,1]`$. This is continuous and $`z(0)\gt 0`$. Let $`u^*`$ be the supremum of those $`u\le1`$ with $`z\ne0`$ on $`[0,u]`$. For $`u\lt u^*`$,

```math
\Big|\frac d{du}\log z(u)\Big|=\Big|\sum_{X\cap V\ne\emptyset}\omega_{V,u\Phi}(\Phi_X)\Big|\le\tfrac8\eta\lambda^{(R+1)^2}\sum_{X\cap V\ne\emptyset}\|\Phi_X\|\le C|V|\|\Phi\|.
```

So $`|z(u)|\ge z(0)e^{-C|V|\|\Phi\|}`$ on $`[0,u^*)`$. By continuity $`z(u^*)\ne0`$, and $`u^*=1`$. This gives $`Z_V(\Phi)\ne0`$ and the bound on $`\log Z_V(\Phi)`$, where the logarithm is the continuous branch along $`u\Phi`$. With (14.1) the first three statements are proved, with $`r=r_0`$.
*Dependence on the outside.* Let $`\zeta,\zeta'`$ agree within distance $`d`$ of $`A`$. By Lemma 16 the sets $`A_{n,j}`$ lie within distance $`n(l+R)`$ of $`A`$, and the functions $`f_{n,j}`$ and the constants $`\kappa_n`$ are the same for $`\zeta`$ and $`\zeta'`$ as long as $`n(l+R)\lt d`$. For the largest such $`n`$, by (14.1) applied to each $`f_{n,j}`$,

```math
|\omega^\zeta_{V,\Phi}(f)-\omega^{\zeta'}_{V,\Phi}(f)|\le2\cdot\tfrac8\eta\gamma^n\lambda^{|A|}\|f\|_\infty.\tag{14.2}
```

Since $`n\ge d/(l+R)-1`$, this is the last claim. (For functions $`f_{n,j}`$ with empty set nothing is to be shown.) $`\square`$

*Remark 4.* The same argument compares two different volumes. If $`A\subset V\cap V'`$ and the sites within distance $`d`$ of $`A`$ lie in both, then (14.2) holds for $`\omega_{V,\Phi}`$ and $`\omega_{V',\Phi}`$ with $`n`$ the largest integer with $`(n+1)\cdot2(l+R)\lt d`$, because then the squares chosen and the kernels are the same in both. One of the volumes, or both, may be tori.

*Remark 5 (where the dimension enters).* The proof of Lemma 14 uses that a sphere meets the boundary of a rectangle in a bounded number of places. Lemma 15 and (13.1) need $`q^2\ll l`$ and $`\eta l\ll q`$ up to logarithms, which is possible with $`q=l^{2/5}`$, $`\eta=l^{-4/5}`$.

## 15. Infinite volume: proof of Theorem E

Let $`J_e=\beta_0`$ for all edges, $`\beta_0\in[0,\beta]`$. All constants below depend on $`\beta`$ and $`R`$, not on $`\beta_0`$. Let $`\Phi`$ be translation invariant of range $`R`$ with $`\|\Phi\|\lt r`$, possibly complex.
*Limit of the means.* Let $`V_k`$ be rectangles or tori that contain boxes $`B_{L_k}`$ with $`L_k\to\infty`$. By Remark 4, $`\omega_{V_k,\Phi}(f)`$ is a Cauchy sequence for each bounded local $`f`$, uniformly in $`\Phi`$ with $`\|\Phi\|\lt r`$ and in the outside spins. Call the limit $`\omega_\Phi(f)`$. It does not depend on the sequence, and it is translation invariant.
*Analyticity of the means.* Let $`\Phi_w=\sum_{j\le k}w_j\Phi^{(j)}`$ with $`w\in\mathbb C^k`$ and translation-invariant $`\Phi^{(j)}`$ of range $`R`$. For fixed $`V`$, $`Z_V(\Phi_w)`$ and the numerator of $`\omega_{V,\Phi_w}(f)`$ are entire functions of $`w`$, and $`Z_V(\Phi_w)\ne0`$ on the open set $`\mathcal W=\{w:\|\Phi_w\|\lt r\}`$. So $`\omega_{V,\Phi_w}(f)`$ is analytic on $`\mathcal W`$, and so is its uniform limit $`\omega_{\Phi_w}(f)`$.
*Pressure.* Let $`p(\beta_0)=\lim|V|^{-1}\log Z_V(0)`$ for squares $`V`$ whose sides tend to infinity, which exists by a standard argument of subadditivity and does not depend on the boundary. Let $`\mathbf e_\Phi=\sum_{X\ni0}\Phi_X/|X|`$. By Section 14

```math
\frac1{|V|}\log Z_V(\Phi)=\frac1{|V|}\log Z_V(0)+\int_0^1\frac1{|V|}\sum_{X\cap V\ne\emptyset}\omega_{V,u\Phi}(\Phi_X)du .
```

The terms with $`X`$ at distance at least $`d`$ from $`V^c`$ converge to $`\omega_{u\Phi}(\Phi_X)`$ uniformly as $`d\to\infty`$. The other terms are bounded by (14.1), and their number is of the order $`d`$ times the length of the boundary. So the pressure

```math
p(\beta_0,\Phi):=\lim|V|^{-1}\log Z_V(\Phi)=p(\beta_0)+\int_0^1\omega_{u\Phi}(\mathbf e_\Phi)du\tag{15.1}
```

exists, and $`w\mapsto p(\beta_0,\Phi_w)`$ is analytic on $`\mathcal W`$.
*Part 1.* Take the perturbation $`\Phi_{\{x,y\}}=w\,s_x\cdot s_y`$ on the edges, so that $`\|\Phi\|=4|w|`$. For real $`w`$ with $`\beta_0+w\ge0`$ the perturbed model is the model at $`\beta_0+w`$. So $`p`$ and $`\langle f\rangle`$ are, near every $`\beta_0\ge0`$, restrictions of analytic functions on the disc of radius $`r/4`$ around $`\beta_0`$. For $`\beta_0\lt 0`$ define $`p`$ by the same limit. The map $`s_x\to-s_x`$ on one sublattice changes $`\beta_0`$ into $`-\beta_0`$ and keeps the uniform measure, so $`p(-\beta_0)=p(\beta_0)`$, and $`p`$ is real analytic on $`\mathbb R`$.
*Part 2.* The analyticity has been shown. Combine the perturbation of Part 1 with others to get joint analyticity in $`\beta`$. Examples: $`\Phi_{\{x\}}=h\cdot s_x`$ (magnetic field), $`\Phi_{\{x\}}=\epsilon(s_x\cdot e_1)^2`$ (anisotropy), $`\Phi_{\{x,y\}}=\epsilon s_x\cdot s_y`$ for $`y-x=\pm(1,\pm1)`$ (next-nearest neighbours), $`\Phi_{\{x,y\}}=\epsilon(s_x\cdot s_y)^2`$ on edges.
*Uniqueness.* Let $`\Phi`$ be real with $`\|\Phi\|\lt r`$. A Gibbs measure $`\mu`$ for the perturbed interaction, restricted to $`B_L`$, is a mixture of the measures $`\omega^\zeta_{B_L,\Phi}`$. By (14.2), $`\mu(f)=\omega_\Phi(f)`$ for all bounded local $`f`$. A Gibbs measure exists because $`\omega_\Phi`$ is one. (The means $`\omega_\Phi(f)`$ define a probability measure as limits of probability measures with convergence for all bounded local functions, and the DLR equations pass to the limit because the conditional means of bounded local functions given the spins outside a finite set are bounded local functions.)
*Covariances.* Let $`f`$ depend on $`s_A`$ with $`A\subset B_\varrho(z)`$, and let $`g`$ depend on spins outside $`B_{\varrho+d}(z)`$, both bounded. Condition on the spins outside $`V=B_{\varrho+d}(z)`$. The conditional mean of $`f`$ is $`\omega^\zeta_{V,\Phi}(f)`$, which varies with $`\zeta`$ by at most $`C^{1+|A|}\|f\|_\infty e^{-cd}`$. So $`|\mathrm{Cov}(f,g)|\le C^{1+|A|}\|f\|_\infty\|g\|_\infty e^{-cd}`$.
*Part 3.* By (15.1) and (14.1), $`|p(\beta_0,\Phi)|\le|p(\beta_0)|+C`$ on the complex disc of radius $`r/8`$ around each $`\beta_0\in[0,\beta_1]`$, with the same $`r`$ for all these $`\beta_0`$, and $`|p(\beta_0)|\le2\beta_1`$. Cauchy's estimate gives $`|p^{(n)}(\beta_0)|\le C(8/r)^nn!`$. The same estimate for the joint pressure in $`(\beta,h)`$ near $`h=0`$ gives the statement on the susceptibility. $`\square`$

## 16. The periodic state: the mass, and aligned boundaries with an explicit prefactor

In Sections 16 to 21, $`N=3`$, all strengths are equal to $`\beta\ge1`$, and $`C,c,\kappa\gt 0`$ are **absolute constants**. They do not depend on $`\beta`$, on the mass or on the volume, and they may change from line to line. All powers of $`\beta`$ are written out.

**The mass.** Let $`\Lambda_M=(\mathbb Z/2M\mathbb Z)^2`$ be the torus with the nearest-neighbour model at $`\beta`$. Let $`\mu=\mu_\beta`$ be a weak limit of these measures along some sequence $`M_j\to\infty`$. (Theorem 1 shows afterwards that $`\mu`$ does not depend on the sequence.) Put $`G(x)=\mu(s_0\cdot s_x)`$.

**Lemma 17.** There is $`m=m(\beta)\in[0,\infty)`$ with $`G(x)\le e^{-m|x|}`$ for all $`x`$ and $`m=\lim_{n\to\infty}-\frac1n\log G((n,0))`$. Moreover $`e^m\le12.5`$ for $`\beta\ge1`$.

*Proof.* The torus measure is reflection positive in lines through sites and in lines through midpoints of edges (standard, see Biskup, arXiv:math-ph/0610025, Section 5), and this passes to $`\mu`$. Let $`\theta`$ be the reflection $`x_1\to-x_1`$ and $`\tau`$ the shift by one step in direction 1. On bounded local functions of the spins with $`x_1\ge0`$ the form $`(F,H)=\mu(\overline{\theta F}H)`$ is positive semidefinite. The shift defines a contraction $`T`$ in the resulting Hilbert space, by the usual iteration of the Cauchy-Schwarz inequality. $`T`$ is self-adjoint by translation invariance, and $`(F,TF)\ge0`$ by reflection in the line $`x_1=\frac12`$. So the spectrum of $`T`$ is in $`[0,1]`$. Let $`v^i_y`$ be the vector of the function $`s^i_{(0,y)}`$. For $`n\ge0`$, by the Cauchy-Schwarz inequality for the positive operator $`T^n`$ and translation invariance in direction 2,

```math
G((n,y))=\sum_i(v^i_0,T^nv^i_y)\le\sum_i(v^i_0,T^nv^i_0)^{1/2}(v^i_y,T^nv^i_y)^{1/2}=G((n,0))=:g(n).
```

By the lattice symmetries $`G(x)\le g(|x|)`$. By the spectral theorem $`g(n)=\int\lambda^n\varrho(d\lambda)`$ with a measure $`\varrho`$ on $`[0,1]`$ of mass $`g(0)=1`$. Let $`e^{-m}`$ be the largest point of its support. Then $`g(n)\le e^{-mn}`$ and $`g(n)^{1/n}\to e^{-m}`$. The case $`e^{-m}=0`$ is excluded by the next bound.
Since $`g(1)\le e^{-m}`$, it is enough to bound $`g(1)`$ from below. Let $`f_M(\beta)=|\Lambda_M|^{-1}\log Z_{\Lambda_M}(\beta)`$. It is convex with $`f_M(0)=0`$, and $`f_M'(\beta)`$ is twice the mean of $`s_0\cdot s_{(1,0)}`$ on $`\Lambda_M`$. So this mean is at least $`f_M(\beta)/(2\beta)`$. Remove the vertical edges. In the remaining model the rows are independent and each is rotation invariant, so the mean of the removed exponent is zero, and by Jensen's inequality $`Z_{\Lambda_M}`$ is at least the product of the partition functions of the $`2M`$ horizontal rings. The transfer operator of a ring has only positive eigenvalues, the largest being $`\sinh\beta/\beta`$. So $`f_M(\beta)\ge\log(\sinh\beta/\beta)`$ and $`g(1)\ge\log(\sinh\beta/\beta)/(2\beta)`$. The function $`\log(\sinh\beta/\beta)`$ is convex and vanishes at 0, so this bound increases in $`\beta`$. At $`\beta=1`$ it is at least $`0.0807`$. Hence $`e^m\le1/0.0807\le12.5`$. $`\square`$

**Hypothesis (M).** $`m(\beta)\gt 0`$. In this case we write $`\xi=1/m`$ for the exponential correlation length and $`\hat\xi=2+\xi`$. Then $`\xi\ge0.39`$ and $`m\hat\xi\ge1`$.

**Proposition 18.** Let $`\beta\ge1`$. The connection probability $`p^D_x`$ is the one of Section 4.
(a) For finite $`D`$ and $`x\in D`$, $`0\le E_D^{e_1}[s^1_x]\le\frac\beta3\sum_{(b,b')}G(x-b)`$, the sum over edges with $`b\in D`$, $`b'\notin D`$.
(b) $`E^{e_1}_{B_n(x)}[s^1_x]\le\frac{4\beta}3(2n+1)e^{-mn}`$ for integers $`n\ge0`$.
(c) $`p^D_x\le C\beta^2(1+d)e^{-md}`$ if $`B_d(x)\subset D`$, $`d\ge0`$.
(d) $`G(x)\le3E^{e_1}_{B_{n-1}}[s^1_0]`$ for $`|x|=n\ge1`$.
(e) If (M) holds, then $`\beta\le C\log(2+\xi)`$.
(f) If (M) holds, then $`-\frac1n\log E^{e_1}_{B_n}[s_0^1]\to m`$. So the decay rate for a constant boundary is exactly the mass of the periodic state.

*Proof.* (a) Lemma 3(a) was stated for $`D\subset\Lambda\subset\mathbb Z^2`$, but its proof uses only that $`\Lambda`$ is a finite graph with ferromagnetic edges and that $`D`$ has the same edges to its neighbours in $`\Lambda`$ as in $`\mathbb Z^2`$. So it holds for $`\Lambda=\Lambda_M`$ when $`M`$ is large. Start from the Ward identity (5.1) and write, as in Proposition 6, $`E_D^{e_1}[s^3_xs^3_b]=E_D^{e_1}[X_xX_b\langle\sigma_x\sigma_b\rangle^f_{D,X}]`$ with $`X=|s^3|`$. The function in the bracket is nonnegative and increasing in $`X`$. For $`N=3`$ the boundary $`e_1`$ is the boundary $`lo`$, so by Lemma 3(a) with $`\Lambda=\Lambda_M`$ the law of $`X_D`$ under $`P_D^{e_1}`$ is below its law on the torus. On the torus the signs of $`s^3`$ given $`X`$ have more couplings, so by Lemma 1(c) the mean is at most the mean of $`s_x^3s_b^3`$ on the torus, which is one third of the mean of $`s_x\cdot s_b`$. Let $`M=M_j\to\infty`$.
(b) For $`D=B_n(x)`$ there are $`4(2n+1)`$ edges, all with $`|x-b|=n`$. Use Lemma 17.
(c) For $`d\ge1`$ let $`n=\lfloor d\rfloor`$. As in the proof of Proposition 6(c), Lemma 5 and the monotonicity in the domain give $`p_x^D\le2\beta\cdot4\cdot\frac{4\beta}3(2n-1)e^{-m(n-1)}`$, and $`e^{-m(n-1)}\le e^{2m}e^{-md}\le12.5^2e^{-md}`$. For $`d\lt 1`$ use $`p\le1`$ and $`e^{md}\le12.5`$.
(d) Let $`B=B_{n-1}`$, so $`x\notin B`$. On the torus with $`M\gt n`$, given $`X=|s^3|`$, Lemma 1(c) gives $`\langle\sigma_0\sigma_x\rangle_X\le\langle\sigma_0\rangle^+_{B,X}`$, which is increasing in $`X_B`$. By Lemma 3(a) the law of $`X_B`$ is below its law under $`P_B^{e_3}`$. So the mean of $`s_0\cdot s_x`$ on the torus is $`3E[X_0X_x\langle\sigma_0\sigma_x\rangle_X]\le3E_B^{e_3}[X_0\langle\sigma_0\rangle^+_{B,X}]=3E^{e_3}_B[s_0^3]`$.
(e) Let $`\hat G(k)=\sum_xG_M(x)e^{ik\cdot x}`$ on $`\Lambda_M`$, where $`G_M(x)`$ is the mean of $`s_0\cdot s_x`$. The infrared bound of Fröhlich, Simon and Spencer is

```math
\hat G(k)\le\frac3{2\beta E(k)}\quad(k\ne0),\qquad E(k)=\sum_{j=1,2}(1-\cos k_j).\tag{16.1}
```

We derive it to fix the constant. Let $`Z(h)`$ be the integral of $`\exp(-\frac\beta2\sum_{xy}|s_x-s_y+h_x-h_y|^2)`$ over the spins on $`\Lambda_M`$, the sum over edges, for $`h_x\in\mathbb R^3`$. For $`h=0`$ this is the model, up to a constant factor. Gaussian domination says $`Z(h)\le Z(0)`$ (Biskup, arXiv:math-ph/0610025, Theorem 5.1). Take $`h_x=\epsilon g_xe_1`$ with real $`g`$, and let $`(-\Delta g)_x=\sum_{y\sim x}(g_x-g_y)`$. Then the mean of $`\exp(-\beta\epsilon\sum_xs_x^1(-\Delta g)_x)`$ is at most $`\exp(\frac{\beta\epsilon^2}2\sum_xg_x(-\Delta g)_x)`$. The terms of second order in $`\epsilon`$ give $`E[(\sum_xs^1_x(-\Delta g)_x)^2]\le\frac1\beta\sum_xg_x(-\Delta g)_x`$. For $`g_x=\cos(k\cdot x)`$ and $`g_x=\sin(k\cdot x)`$ we have $`-\Delta g=2E(k)g`$. Add the two cases. This gives $`4E(k)^2\,|\Lambda_M|\,\frac13\hat G(k)\le\frac1\beta2E(k)|\Lambda_M|`$, which is (16.1). (Theorem 3.2 in the same source, read with its formulas (3.1) and (3.2), has half of this constant. The exact solution of a long chain excludes the smaller constant, see `verify.py`, so we use (16.1).)
Write $`k=\pi q/M`$ with $`q\in(-M,M]^2`$. From $`1-\cos t\ge2t^2/\pi^2`$ for $`|t|\le\pi`$ we get $`E(k)\ge2|q|^2/M^2`$, and there are $`8r`$ points with $`|q|=r`$ (at most, near $`r=M`$). So $`|\Lambda_M|^{-1}\sum_{k\ne0}E(k)^{-1}\le\frac1{4M^2}\sum_{r=1}^M8r\frac{M^2}{2r^2}\le1+\log M`$. Since $`G_M(0)=1`$,

```math
\frac1{|\Lambda_M|}\sum_xG_M(x)\ge1-\frac3{2\beta}(1+\log M)\ge\frac34\qquad\text{for }M=\lfloor e^{\beta/6-1}\rfloor .
```

Let $`\beta`$ be so large that $`M\ge8`$. There are at most $`(M/2+1)^2\le\frac14|\Lambda_M|`$ sites with $`|x|\lt M/4`$. So some $`x`$ with $`n:=|x|\ge M/4`$ has $`G_M(x)\ge\frac12`$. The proof of (d) holds on this torus with $`B_{n-2}`$ in place of $`B_{n-1}`$ (this box and its neighbours are embedded in the torus, since $`n\le M`$). With (b), $`\frac12\le3\cdot\frac{4\beta}3(2n+1)e^{-m(n-2)}`$ for this $`n`$. So $`m\le\frac{\log(8\beta(2n+1))}{n-2}\le e^{-c\beta}`$ for large $`\beta`$, that is $`\beta\le C\log\xi`$. For bounded $`\beta`$ the claim holds since $`\log(2+\xi)\ge\log2`$.
(f) By (b) the liminf is at least $`m`$. By (d) the limsup is at most $`\lim-\frac1n\log G((n+1,0))=m`$. $`\square`$

**Theorem 4 (any one of three inputs is enough).** Each of the following implies (M) at $`\beta\ge1`$, for every periodic limit $`\mu`$.
(i) The free-decay theorem (D) for $`n=3`$, for equal strengths $`\beta`$ and boxes.
(ii) Formula (1.3) of Theorem 1.1 of Ding, Huang and Yang (arXiv:2611.04908), the exponential decay of $`\langle s_0\rangle`$ in a box with a constant boundary.
(iii) For $`\beta\ge b_0`$: Proposition 2.1 of the O(3) manuscript of OpenAI (4 October 2026), the decay of covariances on large tori.
Conversely (M) gives (ii) for $`N=3`$ with the explicit bound of Proposition 18(b) and the exact rate $`m`$.

*Proof.* (ii) By Proposition 18(d), $`G(x)\le3Ce^{-c(|x|-1)}`$. (The side length in the source is about $`2n`$ for our $`B_n`$, which changes the constant only.) (i) By Proposition 6(b) with $`N=3`$, (D) gives (ii). In the proof of Proposition 6(a) and (b) the free measure is used only in the box $`B_n(x)`$. (iii) The functions $`s_0^i`$ and $`s_x^i`$ have mean zero on every torus, so (2.2) in the source bounds $`G_M(x)`$ by $`C(3+\beta+|x|)^pe^{-c|x|/X(\beta)}`$ for large $`M`$, and this passes to $`G`$. The converse is Proposition 18(b) and (f). $`\square`$

The three sources are unrefereed as far as we know. The proofs in (i) and (ii) are independent of each other. We did not check them.

## 17. Ferromagnetic outsides: the length is the correlation length

**Ferromagnetic outside.** We extend the even outsides of Section 1. A *ferromagnetic outside* for $`D`$ is defined in the same way, but $`\pi_i`$ may be the marginal of an Ising model on a finite graph with couplings $`\ge0`$ **and fields $`\ge0`$**. Let $`\mathcal U^+(D)\supset\mathcal U(D)`$ be the set of the resulting laws of spins on $`D`$.

An *octant* is a set $`\{s\in S^2:s\cdot f_i\ge0,\ i=1,2,3\}`$ for some orthonormal basis $`f_1,f_2,f_3`$. For example every spherical cap of angular radius at most $`\arcsin(1/\sqrt3)`$ (about 35 degrees) is contained in an octant.
(E1') If all $`\zeta_y`$ lie in one octant, then after a rotation $`\zeta^i_y\ge0`$ for all $`i`$, and $`P^\zeta_U\in\mathcal U^+(U)`$. Here $`m^i_y=\zeta^i_y`$ and the signs are frozen at $`+`$, a limit of large fields. (Frozen signs are included in the definition as such limits.) (E2') If $`\mu\in\mathcal U^+(D)`$ and $`D'\subset D`$, then $`\mu`$ given $`M_{D\setminus D'}`$, restricted to $`D'`$, is in $`\mathcal U^+(D')`$. The reason is the one of (E2).

**Lemma 19.** Lemma 3(b), Lemma 3(c) and Lemma 7 for $`N=3`$ remain true with ferromagnetic outsides in place of even ones.

*Proof.* *Lemma 3(b).* The ratio of the density of $`X=|s^i|_D`$ to its density under $`P_D^e`$ is $`[Z_3^{out}(X)/Z_3^f(X)]\cdot[Z_{XY}^{out}(r)/Z_{XY}^{al}(r)]`$. The logarithmic derivative of the first factor in $`X_x`$ is a sum of $`J_{xy}`$ times nonnegative numbers times $`\langle\sigma_x\sigma_y\rangle^{out}-\langle\sigma_x\sigma_y\rangle^f_D`$ for $`y\in D`$, and of $`\langle\sigma_x\sigma_y\rangle^{out}\ge0`$ for $`y\notin D`$. Here $`\langle\cdot\rangle^{out}`$ is an Ising model with couplings and fields $`\ge0`$, which contains the couplings of the free model on $`D`$. By Lemma 1(c) both are nonnegative. The second factor was treated in Lemma 3(b) for outside angles with any law, which is all that is needed. *Lemma 3(c).* In the ratio aligned over conditional, $`Z_1^+(\rho b)/Z_1^{out}(\rho b)`$ increases in $`b`$ by Lemma 1(c), and $`Z_2^f/Z_2^{out}`$ decreases in $`\rho\sqrt{1-b^2}`$ by the same comparison as above, so it increases in $`b`$. The lower bound is the same with the copies exchanged. *Lemma 7.* Its proof uses the outside in two places only: Lemma 3(c) on $`D_0`$ and on $`D_1`$, and the fact that the signs on $`D_1`$ have a boundary between $`-`$ and $`+`$. Both hold for ferromagnetic outsides, by (E2'). $`\square`$

**Proposition 20.** Let (M) hold. For all finite $`D`$, all $`\mu\in\mathcal U^+(D)`$ and all $`A\subset D`$,

```math
\|\mu|_A-P_D|_A\|\le C\beta^\kappa\sum_{a\in A}(1+d(a))^\kappa e^{-md(a)/40},\qquad d(a)=\mathrm{dist}(a,D^c).
```

*Proof.* We repeat the proof of Proposition 12 for $`N=3`$ and keep track of the constants. If $`d(a)\le d^*`$ for some $`a`$, where $`d^*`$ is an absolute constant, the right side is at least $`C12.5^{-d^*}`$, which is at least 1 for a suitable $`C`$. So let $`d(a)\gt d^*`$ for all $`a\in A`$, and take $`D_0=A_{0.6}`$, $`D_1=A_{0.4}`$, $`D_2=A_{0.2}`$. By (G1) all distances that occur are at least $`d(a)/20`$.
*The constant of Lemma 7.* For $`\beta\ge1`$ it is at most $`C\beta^2`$. In Step 1 the sums over neighbours cost $`4(2\beta)^{1/2}\varepsilon`$, and the distance of the two laws of $`\underline b`$ costs $`16\beta\varepsilon`$. So $`P(\mathcal F_1)\le C\beta\varepsilon`$ and $`E[1_{\mathcal F_1^c}\sum_{D_1}|M_x-M_x'|_1]\le C\beta^{1/2}\varepsilon`$. In Step 2 the comparison with free signs costs $`C\beta\varepsilon`$, and the comparison of the two free Ising models costs at most $`C\beta\cdot\beta^{1/2}\varepsilon`$ by (F1).
*Its hypotheses.* (i) By Lemma 19 the law of each $`|s^i|`$ under $`\mu`$ is above its law for a boundary $`e\perp e_i`$. So the coupling of Section 9 exists and $`E\sum_{D_0}|X_x^2-X_x'^2|^{1/2}\le2\sum_{x\in D_0}(p_x^D)^{1/2}`$. (ii) $`\sum E[t]^{1/2}\le\sum(p_x^{D_j})^{1/2}`$ as in Section 9, with Lemma 19 and (E2'). (iii) $`\sum_{x\in D_2}(p_x^B+C\beta\sum_{y\in B}(p_y^D)^{1/2})`$ with $`B=B_{d(a(x))/20}(x)`$. By Proposition 18(c) and (G1), $`(p)^{1/2}\le C\beta(1+d(a))^{1/2}e^{-md(a)/40}`$ for each term, and for each $`a`$ there are at most $`C(1+d(a))^4`$ terms. So the hypotheses hold with $`\varepsilon=C\beta^2\sum_a(1+d(a))^5e^{-md(a)/40}`$, if this is at most 1, and otherwise the claim is trivial.
*End.* As in Section 9 the distance on $`A`$ is at most $`C\beta`$ times the error of Lemma 7. $`\square`$

**Theorem 3 (free, periodic, constant and octant boundaries).** Let (M) hold at $`\beta\ge1`$. Let $`U`$ be finite, $`A\subset U`$, and let all $`\zeta_y`$ lie in one octant. Then

```math
\|P_U^\zeta|_A-\mu|_A\|\le C\hat\xi^{\,\kappa}\sum_{a\in A}e^{-c\,\mathrm{dist}(a,U^c)/\xi} .
```

The same holds for $`P_U`$, and for the torus $`\Lambda_M`$ with $`U`$ a box of side less than $`2M`$ in it. In particular $`\|P^\zeta_{B_L}|_{B_{L/2}}-\mu|_{B_{L/2}}\|\le C\exp(-cL/(\hat\xi\log\hat\xi))`$ for all $`L\ge1`$.

*Proof.* By (E1') and Proposition 20, $`P^\zeta_U`$ and $`P_U`$ differ on $`A`$ by at most the bound given there. The torus measure given the moduli outside $`U`$ is in $`\mathcal U(U)`$, so the same bound holds for the torus measure and, in the limit, for $`\mu`$ and $`P_U`$. By Proposition 18(e) $`\beta^\kappa\le C(\log\hat\xi)^\kappa`$, and $`(1+d)^\kappa e^{-md/40}\le C\hat\xi^\kappa e^{-md/80}`$. For the last claim, $`|B_{L/2}|\le CL^2`$ and the distances are at least $`L/2`$. The bound $`\min(1,CL^2\hat\xi^\kappa e^{-cL/\xi})`$ is at most $`Ce^{-c'L/(\hat\xi\log\hat\xi)}`$: for $`L\le K\hat\xi\log\hat\xi`$ the right side is at least $`Ce^{-c'K}`$, and for larger $`L`$ with $`K`$ large the factor $`L^2\hat\xi^\kappa`$ is absorbed by half of the exponent. $`\square`$

So for these boundaries a box that is larger than the correlation length by a large multiple of its logarithm already shows the infinite-volume state, with constants that do not depend on $`\beta`$.

## 18. Arbitrary boundary spins: loss of the tilt with an explicit length

In Sections 18 and 19, (M) holds, $`Q=\beta\hat\xi\ge2.39`$, and $`K_1\ge1`$ is a large absolute constant, to be fixed in the proof. Put

```math
l=\lceil K_1\hat\xi\log Q\rceil,\qquad \varepsilon=e^{-ml/2},\qquad \ell=\lceil K_1^3\beta\,\hat\xi^2(\log Q)^3\rceil .
```

"For large $`K_1`$" means for all $`K_1`$ above an absolute constant. Since $`m\hat\xi\ge1`$ we have $`ml\ge K_1\log Q`$. Every fixed power of $`\beta,\hat\xi,l,\ell`$ is at most $`K_1^\kappa Q^\kappa`$, and $`\log Q\ge0.87`$. So for each fixed $`c`$ and $`\kappa`$ we have $`CK_1^\kappa Q^\kappa Q^{-cK_1}\le Q^{-cK_1/2}`$ for large $`K_1`$. This is used many times.

**Proposition 21.** For every $`K\ge1`$ one can fix $`K_1`$, depending on $`K`$ only, such that the following holds for all $`\beta\ge1`$ with (M). There is an integer $`\rho\in[\frac34\ell,\ell]`$ with

```math
\|P^\zeta_{B_\ell}|_{B_{\ell/2}}-P_{B_\rho}|_{B_{\ell/2}}\|\le Q^{-K}\quad\text{for all }\zeta .
```

*Proof.* Let $`R`$ and $`w=GR/R(G)`$ be the laws of $`M`$ on $`B_\ell`$ under $`P_{B_\ell}`$ and under $`P_{B_\ell}^\zeta`$, with $`G`$ as in Lemma 10. Let $`\mathrm{Bad}(z)`$ be the event that $`\langle\sigma_y\rangle^+_{B_{2l}(z),|s^i|}\gt \varepsilon`$ for some $`i`$ and some $`y\in B_l(z)`$. It depends on $`M`$ in $`B_{2l}(z)`$. Use $`\Gamma_r`$, $`Z_l(r)`$ of Section 7 and let $`N_r`$ be the number of bad $`z\in Z_l(r)`$.

*(1) Bad blocks are rare under $`R`$.* If $`B_{8l}(z)\subset B_\ell`$, then $`R(\mathrm{Bad}(z)\mid M\text{ outside }B_{8l}(z))\le q:=Q^{-K_1/16}`$. The conditional law of the spins in $`B_{8l}(z)`$ is in $`\mathcal U(B_{8l}(z))`$ by (E1). By Proposition 20 its restriction to $`B_{2l}(z)`$ is within $`C(\beta l)^\kappa e^{-6ml/40}`$ of $`P_{B_{8l}(z)}`$. Under $`P_{B_{8l}(z)}`$ the mean of $`\langle\sigma_y\rangle^+_{B_{2l}(z),|s^i|}`$ is at most $`p_y^{B_{2l}(z)}`$ (the case $`N=3`$ of (10.1)), so at most $`C\beta^2(1+l)e^{-ml}`$ by Proposition 18(c). By Markov's inequality the event has probability at most $`C\beta^2l^3e^{-ml/2}`$. The sum of the two bounds is at most $`CK_1^\kappa Q^\kappa Q^{-0.15K_1}\le Q^{-K_1/16}`$ for large $`K_1`$.

*(2) The tilt at the start.* There are $`4(2\ell+1)\le12\ell`$ boundary edges. Each changes the logarithm of each of the three factors of $`G`$ by at most $`\beta`$. So $`\log G`$ has oscillation at most $`T_0=72\beta\ell`$.

*(3) Influence through a ring.* Let $`5l\le r\le\ell-2l`$, and let $`M,M'`$ agree outside $`B_{r-3l}`$. Then

```math
|\log G(M)-\log G(M')|\le576\,\beta l N_r+\delta,\qquad\delta=C\beta\ell^3\varepsilon\le Q^{-K_1/4}.
```

This is the proof of Lemma 10 with constants. Cutting costs at most $`2\beta\cdot4\cdot4(2l+1)N_r\le96\beta lN_r`$ for each of the three copies and for each of $`M,M'`$. The factor is $`6\cdot96=576`$. After cutting, each derivative term is at most $`\beta\cdot2\cdot2(\langle\sigma_x\rangle^++\langle\sigma_y\rangle^+)\le64\beta\ell\varepsilon`$, and there are at most $`36\ell^2`$ edges and three copies.

*(4) One pass.* Let $`J=\lceil9216\beta l\rceil`$. Suppose that $`\rho_0\le\ell`$ is an integer with $`\rho_0\ge\ell/2`$, and that a value of $`M`$ on $`B_\ell\setminus B_{\rho_0}`$ is given for which $`\log G`$, as a function of $`M`$ on $`B_{\rho_0}`$, has oscillation at most $`T\le T_0`$. Put $`r_j=\rho_0-8l-(16l+1)(j-1)`$ for $`j=1,\dots,J`$, and $`\rho_1=r_J-8l-1`$. The width of the pass is $`\rho_0-\rho_1\le18lJ`$. The annuli $`\{|\,|x|-r_j|\le8l\}`$ are disjoint and lie in $`B_{\rho_0}\setminus B_{\rho_1}`$. Let $`N_j=N_{r_j}`$ and $`k=\lceil T+J/4\rceil`$.
Let $`R'`$ and $`w'`$ be the conditional laws of $`M`$ on $`B_{\rho_0}`$ under $`R`$ and $`w`$ given the value outside. Then $`w'\le e^TR'`$. If $`\sum_jN_j\ge k`$, there are $`k`$ bad centres. Among them at least $`k/200`$ have disjoint boxes $`B_{8l}(z)`$, as in the proof of Proposition 9. By (1), applied to one box after the other, a given set of this kind is bad with $`R'`$-probability at most $`q^{k/200}`$. There are at most $`J(8\ell/l+1)\le9\ell^2`$ centres. So

```math
w'\Big(\sum_jN_j\ge k\Big)\le e^T(9\ell^2)^kq^{k/200}\le e^{T-2k}\le e^{-J/2},\tag{18.1}
```

because $`9\ell^2q^{1/200}\le e^{-2}`$ for large $`K_1`$.
If $`\sum_jN_j\lt k`$, then some $`j`$ has $`N_j\le T/J+\frac14`$. The value of $`M`$ on $`B_\ell\setminus B_{\rho_1}`$ determines all $`N_j`$. By (3) with $`r=r_j`$, given this value, the oscillation of $`\log G`$ as a function of $`M`$ on $`B_{\rho_1}\subset B_{r_j-3l}`$ is at most $`T_1`$, where:
- if $`T\gt J/2`$, then $`T/J+\frac14\le\frac{3T}{2J}`$ and $`T_1=\frac{864\beta l}JT+\delta\le\frac T8+\delta\le\frac T4`$,
- if $`T\le J/2`$, then $`T/J+\frac14\lt 1`$, so $`N_j=0`$ and $`T_1=\delta`$.

*(5) All passes.* Start with $`\rho_0=\ell`$, $`T=T_0`$ and repeat with $`(\rho_1,T_1)`$, until a pass with $`T\le J/2`$ has been made. This takes at most $`2+\log_4T_0\le C(\log K_1+\log Q)`$ passes, since $`J/2\ge1`$. All radii are deterministic. The total width is at most $`18lJ\cdot C(\log K_1+\log Q)\le CK_1^2(1+\log K_1)\beta\hat\xi^2(\log Q)^3\le\ell/4`$ for large $`K_1`$. Let $`\rho`$ be the last radius. By (18.1) the $`w`$-probability that some pass fails is at most $`C(\log K_1+\log Q)e^{-J/2}\le Q^{-2K}`$ for large $`K_1`$, since $`J\ge9216K_1\log Q`$. Let $`\mathcal G`$ be the event that no pass fails. It is determined by $`M`$ on $`B_\ell\setminus B_\rho`$. On $`\mathcal G`$ the oscillation of $`\log G`$ in $`M_{B_\rho}`$ is at most $`\delta`$, and there is a ring $`\Gamma_r`$ with $`N_r=0`$ and $`B_\rho\subset B_{r-3l}`$.

*(6) End.* We follow the three steps of Proposition 13. First, on $`\mathcal G`$ no site of $`\Gamma_r`$ is cut. So given $`M`$ the signs on $`B_\rho`$ under $`P^\zeta_{B_\ell}`$ and under $`P_{B_\ell}`$ differ in law by at most $`\sum_i\sum_{x\in B_\rho}\langle\sigma_x\rangle^+_{B_{r+2l},|s^i|}\le C\ell^3\varepsilon\le\delta`$. Second, given $`M`$ outside $`B_\rho`$ and $`\mathcal G`$, the laws of $`M`$ on $`B_\rho`$ under $`w`$ and $`R`$ differ by at most $`e^\delta-1\le2\delta`$. Third, the law $`P_{B_\ell}(\cdot\mid M\text{ outside }B_\rho)`$ on $`B_\rho`$ is in $`\mathcal U(B_\rho)`$. By Proposition 20 its restriction to $`B_{\ell/2}`$ is within $`C(\beta\ell)^\kappa e^{-m\ell/160}`$ of $`P_{B_\rho}`$, and $`m\ell\ge K_1^3\log Q\cdot(\log Q)^2\ge\frac12K_1^3\log Q`$. The sum of all errors is at most $`Q^{-2K}+3Q^{-K_1/4}+Q^{-K_1}\le Q^{-K}`$ for large $`K_1`$. $`\square`$

*Why the length is $`\hat\xi^2`$ here.* The boundary can tilt the law of the moduli by a factor $`e^{C\beta\ell}`$. One bad block of side $`l\approx\hat\xi\log Q`$ costs a small power of $`1/Q`$ and transmits an influence of up to $`C\beta l`$. So a pass needs about $`\beta l`$ rings of width $`l`$.

## 19. Regions of any shape with an explicit length: proof of Theorem 1

Fix $`K`$ (an absolute constant, chosen below) and then $`K_1`$ by Proposition 21. From now on $`\ell=\ell(\beta)`$ is the length of Section 18. By Proposition 18(e), $`\beta\le C\log\hat\xi`$, so

```math
\ell(\beta)\le C\,\hat\xi^2(\log\hat\xi)^4 .\tag{19.1}
```

**Theorem 1 (every boundary condition is forgotten, with an explicit length).** Let (M) hold at $`\beta\ge1`$. For all finite $`U`$, all $`A\subset U`$ and all $`\zeta,\zeta'`$,

```math
\|P^\zeta_U|_A-P^{\zeta'}_U|_A\|\le C\,\ell(\beta)^\kappa\sum_{a\in A}e^{-c\,\mathrm{dist}(a,U^c)/\ell(\beta)},
```

with absolute constants $`C,c,\kappa\gt 0`$. The same holds with $`P_U`$ in place of $`P^{\zeta'}_U`$. In particular $`\|P^\zeta_{B_L}|_{B_{L/2}}-P^{\zeta'}_{B_L}|_{B_{L/2}}\|\le C\exp(-cL/(\ell(\beta)\log\ell(\beta)))`$ for all $`L\ge1`$. There is exactly one Gibbs measure on $`\mathbb Z^2`$. It is $`\mu_\beta`$, so $`m(\beta)`$ does not depend on the sequence of tori.

*Proof.* *A bad centre.* For all $`\zeta`$ and $`i`$, $`E_{P^\zeta_{B_\ell}}\langle\sigma_0\rangle^+_{B_{\lfloor\ell/2\rfloor},|s^i|}\le\eta:=2Q^{-K}`$. By Proposition 21 the left side is at most $`Q^{-K}`$ plus the mean under $`P_{B_\rho}`$, which is at most $`p_0^{B_{\lfloor\ell/2\rfloor}}\le C\beta^2\ell e^{-m(\ell/2-1)}\le Q^{-K}`$ by (10.1) for $`N=3`$ and Proposition 18(c).

*Long clusters.* Let $`C_i`$ be the clusters of the exploration in Section 11. *For all $`v\in U`$ with $`d=\mathrm{dist}(v,U^c)`$, $`P^\zeta_U(v\in C_i)\le Ce^{-d/\ell}`$.* We may take $`d\ge4\ell`$. Divide $`\mathbb Z^2`$ into square cells of side $`\ell`$. If $`v\in C_i`$, there is an open path of copy $`i`$ from $`v`$ to $`U^c`$. Follow it up to the last site before it comes to distance less than $`2\ell`$ from $`U^c`$ for the first time. All sites up to there are in $`C_i`$ and have distance at least $`2\ell`$ from $`U^c`$, and the last one has distance at most $`2\ell`$ from $`U^c`$. The cells that are visited form a walk with steps between cells that share a side. Its loop erasure is a self-avoiding chain of cells that begins with the cell of $`v`$, and each of its cells contains a site as described. The chain has at least $`d/\ell-3`$ cells, because its two end cells contain sites at distance at least $`d-2\ell`$. Keep the first $`n_0=\lceil d/\ell-3\rceil\ge1`$ cells. There are at most $`4^{n_0}`$ such chains. In each chain choose greedily cells that are pairwise at distance at least 3 in the lattice of cells. A chosen cell excludes at most 25 cells, itself included, so at least $`n_0/25`$ cells are chosen. Let $`y_1,\dots,y_h`$ be sites of $`C_i`$ in the chosen cells, all at distance at least $`2\ell`$ from $`U^c`$. Their mutual distances are more than $`2\ell`$, so the boxes $`B_\ell(y_a)\subset U`$ are disjoint.
Given $`M`$, the bonds of copy $`i`$ follow the random-cluster law with all outside spins in one vertex $`g`$, conditioned on a decreasing event (Section 11). So the probability that all $`y_a`$ are connected to $`g`$ is at most the one without the conditioning. It increases when all edges with an end outside $`\bigcup_aB_{\lfloor\ell/2\rfloor}(y_a)`$ are opened and when the moduli next to these boxes are raised to 1. After this the bonds in different boxes are independent. So

```math
P(y_1,\dots,y_h\in C_i\mid M)\le\prod_{a=1}^h\langle\sigma_{y_a}\rangle^+_{B_{\lfloor\ell/2\rfloor}(y_a),|s^i|}.
```

The $`a`$-th factor depends on the spins in $`B_\ell(y_a)`$ only. Given the spins outside $`B_\ell(y_a)`$, the law there is $`P^{\zeta'}_{B_\ell(y_a)}`$ for some $`\zeta'`$, and the mean of the factor is at most $`\eta`$. Integrate over one box after the other. The product has mean at most $`\eta^h`$. There are at most $`\ell^2`$ choices for each $`y_a`$. If $`8^{25}\ell^2\eta\le e^{-25}`$, then

```math
P^\zeta_U(v\in C_i)\le4^{n_0}(\ell^2\eta)^{n_0/25}\le e^{-n_0}\le e^3e^{-d/\ell}.
```

The condition is $`2\cdot8^{25}e^{25}\ell^2\le Q^K`$. Here $`\ell`$ depends on $`K_1`$, which depends on $`K`$. So we argue as follows. The proof of Proposition 21 shows that its error is at most $`Q^{-2K}+3Q^{-K_1/4}+Q^{-K_1}`$ for all large $`K_1`$, where the first term is a bound for $`C(\log K_1+\log Q)e^{-4608K_1\log Q}`$, which is at most $`Q^{-K_1}`$. So we may take $`K=K_1/8`$ for all large $`K_1`$. Since $`\ell^2\le CK_1^6Q^{10}`$, the condition holds for large $`K_1`$. We fix $`K_1`$ in this way once and for all.

*Conclusion.* Follow the proof of Theorem A in Section 11 with $`D=A_{1/2}`$. If $`d(a)\le d^*`$ for some $`a`$ the claim is trivial. The event $`\mathcal G^c`$ has probability at most $`\sum_i\sum_{v\in D^+}P(v\in C_i)`$. A site $`v\in D^+`$ has distance at least $`d(a)/2-2`$ from $`U^c`$ for some $`a\in A`$ with $`|v-a|\le d(a)/2+1`$. So $`P(\mathcal G^c)\le C\sum_a(1+d(a))^2e^{-d(a)/(2\ell)}\le C\ell^2\sum_ae^{-d(a)/(4\ell)}`$. On $`\mathcal G`$ the conditional law in $`D`$ is in $`\mathcal U(D)`$. By Proposition 20 it is on $`A`$ within $`C\beta^\kappa\sum_a(1+d(a))^\kappa e^{-md(a)/80}`$ of $`P_D`$. Since $`\ell\ge\hat\xi\ge1/m`$ and $`\ell\ge\beta`$, this is at most $`C\ell^\kappa\sum_ae^{-cd(a)/\ell}`$. For $`P_U`$ no exploration is needed.
The claim for boxes follows as in Theorem 3. For uniqueness let $`\nu`$ be a Gibbs measure and $`A`$ finite. Then $`\nu|_A`$ is an average of the laws $`P_{B_L}^\zeta|_A`$, which have a common limit as $`L\to\infty`$. The measure $`\mu_\beta`$ is a Gibbs measure. $`\square`$

## 20. The continuum limit does not depend on the boundary: proof of Theorem 2

**The canonical fields.** Let $`C_\beta(x)=\mu_\beta(s^1_0s^1_x)=\frac13G(x)`$, $`\chi_\beta=\sum_xC_\beta(x)`$ and $`\xi_\beta^2=\frac1{4\chi_\beta}\sum_x|x|_2^2C_\beta(x)`$, with the Euclidean norm $`|x|_2`$. These are the normalisations of the O(3) manuscript of OpenAI (4 October 2026, Theorem 1.1). For a Schwartz function $`f:\mathbb R^2\to\mathbb R^3`$ put

```math
\Psi_\beta(f)=\frac1{\xi_\beta\sqrt{\chi_\beta}}\sum_{x\in\mathbb Z^2}f(x/\xi_\beta)\cdot s_x .
```

For a measure $`P_U^\zeta`$ the spins outside $`U`$ are those of $`\zeta`$, and for the free boundary they are set to 0. The normalisation is always the one of $`\mu_\beta`$.

**Lemma 22.** Let (M) hold at $`\beta\ge1`$. Then $`C_\beta\ge0`$, $`\chi_\beta\ge\frac13`$, $`\xi_\beta\sqrt{\chi_\beta}\ge0.16`$ and $`\xi_\beta\le C\hat\xi\log\hat\xi`$.

*Proof.* Given the moduli, the signs of $`s^1`$ are a ferromagnetic Ising model on each torus, so $`C_\beta\ge0`$. $`\chi_\beta\ge C_\beta(0)=\frac13`$. By Lemma 17, $`\xi_\beta^2\chi_\beta=\frac14\sum|x|_2^2C_\beta(x)\ge\frac14\cdot4\cdot\frac{0.0807}3=0.0269`$, and $`0.164^2\lt 0.0269`$. For the last bound let $`r=\kappa\hat\xi\log\hat\xi`$. The sites with $`|x|\le r`$ contribute at most $`2r^2\chi_\beta`$ to $`\sum|x|_2^2C_\beta(x)`$. The others contribute at most $`\sum_{|x|\gt r}2|x|^2e^{-m|x|}\le C\hat\xi^\kappa e^{-mr/2}`$ with $`mr\ge\kappa\log\hat\xi`$, which is at most $`C\le3C\chi_\beta`$ for a suitable $`\kappa`$. $`\square`$

**Theorem 2 (one continuum limit for all boundaries).** Let $`\beta_k\to\infty`$ with (M) at each $`\beta_k`$. Write $`\hat\xi_k,\ell_k,\mu_k,\Psi_k`$ for the objects at $`\beta_k`$. Let $`U_k\supset B_{L_k}`$ be finite with

```math
\frac{L_k}{\ell_k\log\hat\xi_k}\to\infty .\tag{20.1}
```

Then, uniformly in all outside spins $`\zeta_k`$ (which may also be random), and also for the free boundary:
(a) For all $`n\ge1`$, all Schwartz $`f_1,\dots,f_n`$ and all $`p\gt 0`$,

```math
\hat\xi_k^{\,p}\Big|E_{P^{\zeta_k}_{U_k}}\prod_{j\le n}\Psi_k(f_j)-E_{\mu_k}\prod_{j\le n}\Psi_k(f_j)\Big|\to0,
```

uniformly for $`f_j`$ in a bounded set of the Schwartz space. More generally, let $`f`$ be a Schwartz function on $`(\mathbb R^2)^n`$ with values in $`(\mathbb R^3)^{\otimes n}`$, and

```math
S_k^{(n)}(f)=\frac1{(\xi_{\beta_k}\sqrt{\chi_{\beta_k}})^n}\sum_{x_1,\dots,x_n}f\Big(\frac{x_1}{\xi_{\beta_k}},\dots,\frac{x_n}{\xi_{\beta_k}}\Big)\cdot E[s_{x_1}\otimes\cdots\otimes s_{x_n}].
```

Then the values of $`S_k^{(n)}(f)`$ for $`P^{\zeta_k}_{U_k}`$ and for $`\mu_k`$ differ by $`o(\hat\xi_k^{-p})`$ for every $`p`$, uniformly for $`f`$ in a bounded set of the Schwartz space. So the difference of the $`n`$-point distributions tends to zero in the strong topology of $`\mathcal S'((\mathbb R^2)^n)`$.
(b) If the $`f_j`$ have compact support, the laws of $`(\Psi_k(f_1),\dots,\Psi_k(f_n))`$ under $`P^{\zeta_k}_{U_k}`$ and under $`\mu_k`$ have total variation distance at most $`\hat\xi_k^{-p}`$ for every $`p`$ and all large $`k`$.
(c) So if the fields converge for one choice of $`(U_k,\zeta_k)`$ with (20.1), or for the periodic states $`\mu_k`$, in the sense of all $`n`$-point functions, in the strong topology of $`\mathcal S'((\mathbb R^2)^n)`$ for all $`n`$, or in the sense of finite-dimensional laws, then they converge for all choices, to the same limit.
(d) If all $`\zeta_k`$ take values in an octant (which may depend on $`k`$), or for free or periodic boundaries, then (b) holds under the weaker condition $`L_k/(\hat\xi_k\log\hat\xi_k)\to\infty`$.

*Proof.* By Proposition 18(e), $`\hat\xi_k\to\infty`$. By (19.1) and $`\ell\ge\hat\xi`$ the numbers $`\log\ell_k`$ and $`\log\hat\xi_k`$ are comparable. By Theorem 1 the laws on $`B_{L_k/2}`$ under $`P^{\zeta_k}_{U_k}`$ and $`\mu_k`$ differ by at most

```math
\tau_k=CL_k^2\ell_k^\kappa e^{-cL_k/(2\ell_k)} .
```

By (20.1), $`\tau_k\hat\xi_k^p\to0`$ for every $`p`$.
(b) By Lemma 22 and (20.1), $`\xi_{\beta_k}/L_k\to0`$. So for compact supports the fields depend on the spins in $`B_{L_k/2}`$ only.
(a) Split $`\Psi_k(f_j)=\Psi_k^{in}(f_j)+\Psi_k^{out}(f_j)`$ into the sums over $`|x|\le L_k/2`$ and the rest. Since $`|s_x|\le1`$ and $`\xi_\beta\sqrt{\chi_\beta}\ge0.16`$, $`|\Psi_k(f)|\le7\sum_x|f(x/\xi_{\beta_k})|\le C(1+\xi_{\beta_k})^2\|f\|`$ with a Schwartz norm $`\|f\|`$, and the same for the two parts. By Lemma 22 this is at most $`C\hat\xi_k^4\|f\|`$. Also $`|\Psi^{out}_k(f)|\le C_p\hat\xi_k^4(\xi_{\beta_k}/L_k)^p\|f\|_{(p)}`$ for every $`p`$, with a Schwartz norm that depends on $`p`$. Since $`L_k\ge\ell_k\ge\hat\xi_k^2`$ for large $`k`$ and $`\xi_{\beta_k}\le C\hat\xi_k\log\hat\xi_k`$, this is smaller than every power of $`1/\hat\xi_k`$. Expand the products. Every term with an outer part tends to zero faster than any power, under both measures. The term with inner parts only differs by at most $`2(C\hat\xi_k^4)^n\prod\|f_j\|\,\tau_k`$.
For general $`f`$ on $`(\mathbb R^2)^n`$ split the sum in the same way. *Inner part:* the terms with $`|x_j|\le L_k/2`$ for all $`j`$. The two values differ by at most $`C_n\,7^n\sum_{x_1,\dots,x_n}|f(x_1/\xi_{\beta_k},\dots)|\,\tau_k\le C_n\hat\xi_k^{4n}\|f\|\,\tau_k`$, because each component of $`s_{x_1}\otimes\cdots\otimes s_{x_n}`$ is a function of the spins in $`B_{L_k/2}`$ with values in $`[-1,1]`$. *Outer part:* some $`|x_j|\gt L_k/2`$. Then the argument of $`f`$ has norm at least $`L_k/(2\xi_{\beta_k})`$, and the sum is at most $`C_{n,p}\hat\xi_k^{4n}(\xi_{\beta_k}/L_k)^p\|f\|_{(p)}`$ for every $`p`$, under both measures. Both bounds are smaller than every power of $`1/\hat\xi_k`$, uniformly on bounded sets.
(c) For $`n`$-point functions and for the convergence in $`\mathcal S'((\mathbb R^2)^n)`$ this is (a). The latter is the sense of convergence in Theorem 1.1(ii) of the O(3) manuscript. For laws it is (b) for compact supports, and for Schwartz functions the outer parts tend to zero uniformly.
(d) Use Theorem 3 in place of Theorem 1. By Lemma 22 the support condition of (b) still holds. $`\square`$

**Corollary (with the O(3) manuscript).** The O(3) manuscript of OpenAI (Theorems 1.1 and 1.2, Corollary 1.3) states that the fields $`\Psi_\beta`$ of the periodic state converge as $`\beta\to\infty`$ through all real values, with all moments, to one field that satisfies the Osterwalder-Schrader axioms, has a unique vacuum, a mass gap and a nonzero connected four-point function at separated points. Assume these statements. Then for every choice of finite $`U_k\supset B_{L_k}`$ and of outside spins with (20.1) the fields converge to this same field. In this sense the massive continuum limit is a property of the lattice action alone. Assume also Propositions 13.5 and 14.6 and Section 15.3 there. Then $`1/m(\beta)\le C\xi_\beta`$ for large $`\beta`$, and (20.1) follows from

```math
L_k/\big(\xi_{\beta_k}^2(\log\xi_{\beta_k})^5\big)\to\infty,
```

and the condition in (d) from $`L_k/(\xi_{\beta_k}\log\xi_{\beta_k})\to\infty`$. So in units of the correlation length the box in (d) may grow as slowly as any multiple of $`\log\xi_{\beta_k}`$ that tends to infinity.

*Proof.* The first part is Theorem 2(c). For the second write $`\beta=\theta_N+s`$ as in the source, with $`s`$ in a fixed compact interval. Inequality (13.9) there bounds covariances in the periodic state at distance $`d`$ by $`C\exp(-(\log2)d/(M_0L^N))`$ for local functions, so $`1/m(\beta)\le M_0L^N/\log2`$. By Proposition 14.6 and Section 15.3 there, $`L^{-N}\xi_\beta`$ is bounded below by a positive constant for large $`\beta`$. So $`\hat\xi\le C\xi_\beta`$. Insert this in (19.1). $`\square`$

This corollary is conditional on an unrefereed manuscript that we did not check. Theorem 2 itself is not. It needs (M) only, which follows from each of the three inputs of Theorem 4.

**Corollary 2 (lengths in terms of $`\beta`$).** (a) Given Proposition 2.1 of the O(3) manuscript, there are $`C`$ and $`\eta\gt 0`$ with $`\xi\le Ce^{(4\pi-\eta)\beta}`$ and $`\ell(\beta)\le C\beta^4e^{(8\pi-2\eta)\beta}`$ for large $`\beta`$. (b) Zhang (Zenodo 25665905, 27 December 2026, Theorem 1) states that $`m(\beta)/(2\pi\beta e^{-2\pi\beta})`$ tends to a positive constant for the periodic state. Given this theorem, for large $`\beta`$

```math
\ell(\beta)\le C\beta^2e^{4\pi\beta},\qquad\xi(\beta)\le C\beta^{-1}e^{2\pi\beta}.
```

So Theorem 1 holds with the first length for all boundary spins, and Theorem 3 with the second one for octant, free and periodic boundaries.

*Proof.* (a) As in Theorem 4(iii), (2.2) there gives $`m\ge c/X(\beta)`$ with $`X(\beta)=C\exp((4\pi-\eta)\beta)`$. (b) $`\hat\xi\le C\beta^{-1}e^{2\pi\beta}`$ and $`\log\hat\xi\le C\beta`$ for large $`\beta`$. In both cases insert this in (19.1). $`\square`$

Zhang's theorem uses several unrefereed manuscripts, and we did not check it. That text says "We make no assertion of uniqueness among all DLR states." Theorem 1 gives this uniqueness. For comparison, Liu's length for observables with mean zero under rotations is $`\exp(4\pi\beta+C\sqrt{(1+\beta)\log(2+\beta)})`$ for $`N=3`$, for all boundary conditions (Zenodo 23849842, Theorem 2.1, and the introduction there for the rate $`4\pi`$ of O(3)).

## 21. Obstacles to a shorter length

Theorem 3 has the length $`\xi`$ up to a logarithm. Theorem 1 has $`\hat\xi^2(\log\hat\xi)^4`$. We expect the length $`\xi`$, up to logarithms, for all boundary spins. We could not prove it, for these reasons.

- *The tilt.* In Section 18 the boundary changes the law of the moduli by a factor up to $`e^{C\beta n}`$ in a box of half side $`n`$, and one bad block of side $`l`$ can transmit an influence of order $`\beta l`$. This gives $`\beta l`$ rings of width $`l`$. A bound that shows that the tilt is of order $`n/a`$, up to logarithms, at distance $`a`$ from the boundary would remove the square. We have no such bound.
- *No rotation of a replica.* For a boundary with spins in one octant all signs are ferromagnetic and no tilt appears. A boundary with spins in one half sphere still frustrates the remaining two components.
- *Separation of clusters.* A mixed sign pattern on a box of side $`l`$ can cost a factor $`e^{-c\beta l}`$ given bad moduli. A bound for the number of separate crossing clusters would help. We do not know one for random moduli.

- *Slow rotations.* The law for $`\zeta`$ is the law for the boundary with components $`|\zeta^i_y|`$, conditioned on the event that no open path of copy $`i`$ joins boundary sites with different signs of $`\zeta^i`$. To bound the probability of this event from below one can turn the spins near one cluster by the angles $`\pi`$ and $`-\pi`$ through a wide annulus. The terms of first order cancel in the average of the two, and the cost is of order $`\beta`$ and not $`\beta l`$. But a rotation changes the signs of two components together. A single flipped component is a reflection, and we found no cheap deformation for it.

- *Decay of rotating observables.* Observables with mean zero under rotations are known to decay for every boundary condition (Liu, Zenodo 23849842). Together with Lemma 3(b) this controls the moduli when two components of all outside spins are nonnegative. It gives no shorter length than Theorem 1. For general outside spins one would need a correlation inequality for O(3), for instance that a constant boundary $`e`$ maximises the mean of $`s_0\cdot e`$. We do not know a proof of it.

*Numerical remark.* A Monte Carlo run (heat bath with over-relaxation, `src/influence_mc.cpp`, results in `runs/influence.txt`) measured the energy at the centre of boxes for free, constant, half-and-half, once-turning and random boundary spins. The differences shrink with the box size. The run is not a test of the exponent 2, and no claim rests on it.

## 22. Remarks, scope, and what stays open

1. **Hypotheses.** Theorems 1 to 3 rest on (M) and on standard facts (random-cluster measures with $`q=2`$, FKG, Griffiths, Ginibre, Strassen, reflection positivity, the infrared bound). By Theorem 4 there are three sources for (M), all unrefereed as far as we know. If two of them were withdrawn, the theorems would still follow from the third (for large $`\beta`$ in the case of the O(3) manuscript). Theorems A to F rest on (D) for $`n=3`$ (for $`N=3`$) and $`n=4`$ (for $`N=4`$) and on standard facts (also Efron-Stein and the measurable selection theorem). (D) is used there in one place only, Proposition 6(b). For $`N=3`$ and $`J_e=\beta`$, Theorem 1 gives the statement of Theorem A at this $`\beta`$ from (M) alone. We expect that Theorems B to E for $`J_e=\beta`$ also follow from (M), since Sections 12 to 15 use the decay only through Theorem A. We did not work this out, and no claim rests on it. Theorem F with its explicit bound, the case of varying strengths, and $`N=4`$ use (D).
2. **Where N = 2 fails.** For the XY model at low temperature the pressure is not expected to be analytic through the transition point, and correlations decay like a power. The proof does not contradict this: (D) is false there, so Proposition 6(b) fails, and nothing after it applies.
3. **N ≥ 5 is open here.** The proof needs a first layer whose law is FKG and whose conditional laws are ordered (Lemmas 2 and 3). For $`N\le4`$ each layer is an Ising or an XY model, and Lemma 1 gives this. For $`N\ge5`$ a layer with at least three components appears, and the correlation inequality needed for it is not known to us. Symmetry and compactness alone cannot be enough: van Enter and Shlosman (arXiv:cond-mat/0205455, Theorem 1) prove that on $`\mathbb Z^2`$ certain $`SO(n)`$-invariant nearest-neighbour models, with $`((1+\cos)/2)^p`$ and large $`p`$ in place of the cosine, have two different Gibbs states at some temperature. So a proof for $`N\ge5`$ must use the linear form of the coupling $`s_x\cdot s_y`$, as the inequalities of Section 2 do. Sections 12 to 15 do not use the value of $`N`$. Their proofs use only the bound of Theorem A in all finite regions, the bound $`\beta`$ on each edge term, and (for the Langevin part of Theorem C) the Poincare inequality on the sphere. So a proof of Theorem A for some $`N\ge5`$ would give Theorems B to E for this $`N`$.
4. **Shapes.** Theorem A holds in all finite regions. Theorems B to D are proved for rectangles, and D also for tori. For arbitrary regions strong mixing can fail in models that satisfy a bound like the one of Theorem A, because a region can have a boundary that fills a positive fraction of the plane. We do not decide this for the present model. This is why the known equivalence theorems for all finite subsets (item 8) are not applied here.
5. **Constants.** The rate in Theorem F is the one of (D), and Proposition 18 has the exact rate. The constants in Theorems 1 to 3 are absolute, but their values are not computed. They are very large. With the constants as written in Section 18, the passes need $`K_1`$ of order $`10^7`$ to fit into the box for all $`\beta\ge1`$ and $`\hat\xi\ge2.39`$ (on the grid in `verify.py` they fit for $`K_1=10^7`$ and not for $`K_1=3\cdot10^6`$). Other constants in the proof are not computed and may ask for more. So the factor $`K_1^3`$ in $`\ell(\beta)`$ is of order $`10^{21}`$ or larger. The theorems are statements about the growth in $`\beta`$ and give no practical box size. The rates in Theorems A to E and the radius $`r`$ are not computed. They come from Proposition 9 (a factor of at most $`10^{-3}`$), from the merging probability $`\theta=e^{-64\beta h_0}`$ in Lemma 14, and from the side $`l`$ of the blocks in (13.1), which is very large. For $`N=4`$, for strong mixing up to the boundary, for the relaxation times and for the zero-free regions nothing is claimed on the behaviour as $`\beta\to\infty`$.
6. **The radius r cannot be of order $`\beta`$ for N = 3.** Garban and de Montgolfier (arXiv:2610.16824, Theorem 1.2) prove that for each $`\lambda\in(-1,1)`$ there is $`\bar\beta(\lambda)`$ such that for $`\beta\ge\bar\beta(\lambda)`$ the model with $`s^1s^1+s^2s^2+\lambda s^3s^3`$ in place of $`s\cdot s`$ has $`\langle s^1_as^1_b+s^2_as^2_b\rangle\ge c|a-b|^{-\alpha}`$ in every limit with free boundary. This model is the perturbation of range 1 with $`\|\Phi\|=4\beta(1-\lambda)`$. If this norm were below the radius $`r(\beta)`$ of Theorem E, the correlation would decay exponentially (the means of $`s^1`$ and $`s^2`$ are zero by symmetry and uniqueness). So $`r(\beta)\le4\beta(1-\lambda)`$ for $`\beta\ge\bar\beta(\lambda)`$, and therefore $`r(\beta)/\beta\to0`$ as $`\beta\to\infty`$. The two results do not contradict each other, and Theorem E at fixed $`\beta`$ cannot be made uniform in $`\beta`$ in this sense. This remark uses their theorem, which we did not check.
7. **Relation to the block, and what stays open.** The block YM-R16 of PC-141 asks for the massive continuum limit of the O(3) model and for a verification of its proof. This text settles none of the parts that the block lists. It answers a question next to the block: the limit, if it exists, does not depend on the boundary spins, on the shape of the regions or on the choice of an infinite-volume state, and explicit lengths are enough. It also gives the lattice input for this from three independent sources. It does not prove that the limit exists. It does not verify the O(3) manuscript. Open are also: the length $`\xi`$ up to logarithms for all boundary spins (Section 21), the same statements with explicit lengths for $`N=4`$, and all parts of the block itself.
8. **Known results of the same kind.** All 2026 texts below are unrefereed as far as we know. We read their statements and did not check their proofs.
   - *Dependence on the boundary near the continuum limit.* The closest earlier results are these two. The O(3) manuscript of OpenAI (4 October 2026) has the canonical limit for the periodic state. Its Proposition 2.1 gives mixing for free and periodic boundaries with the length $`C\exp((4\pi-\eta)\beta)`$, and its Section 2.4 has pinned estimates that are uniform in the pins for one-site functions with mean zero. It makes no statement on the continuum limit for other boundary conditions. Liu (Zenodo 23849842) bounds observables with mean zero under rotations for every boundary condition, with a length that is an explicit exponential in $`\beta`$, and Remark 8.3 there says that its Theorem 2.1 "says nothing about correlations of K-invariant observables". New here are the laws of all spins, hence all observables, for every boundary condition, a length that is a power of the true correlation length with absolute constants, the length $`\xi`$ itself for octant boundaries, and the consequence for the continuum limit.
   - *The mass of the periodic state.* Zhang (Zenodo 25665905, 27 December 2026, Theorem 1) has the exact asymptotics of $`m(\beta)`$, for the periodic state and boxes with free boundary. Other boundary conditions are not treated there.
   - *Analytic free energy in a whole disordered regime.* D'Alimonte and Lammers (arXiv:2603.28734, March 2026, Theorem 2.2) prove that the free energy of the XY model ($`N=2`$) is analytic on $`[0,\beta_c(d))`$ in every dimension $`d`$, where $`\beta_c(d)`$ is the largest value below which the one-point function with constant boundary decays exponentially. This is the closest earlier result on analyticity for continuous spins, and the statement is of the same kind as Theorem E. They show that the Gibbs measure is an exponential factor of i.i.d. variables (Theorem 2.13), and then use a general theorem (Theorem 3.1, with a proof sketch, credited to Ott) by which such a measure has an analytic free energy under small multiples of a bounded local observable. Ott's papers prove that for the ferromagnetic Ising model exponential weak mixing implies an analytic pressure and analytic local correlations (arXiv:1905.12928, Theorems 1.3 and 1.5), and extend this to random-cluster models (arXiv:2003.05879, Theorem 2.1). Ott also writes, after Theorem 3.1 of arXiv:1905.12928, that "the whole construction thus would go through for the Potts model or for spin $`O(N)`$ models if Theorem 3.1 was proved to hold in those cases", and in Remark 3 there that this Theorem 3.1 "should hold for most lattice spin models with the weak mixing property". So once Theorem A is known, analyticity in the bulk is what these papers lead one to expect. What they do not contain is weak mixing for $`N\ge3`$, or the space-time mixing of the dynamics (Ott's Theorem 3.1) for these models. For Ising it is proved with the lattice FKG property. For XY the proof uses a representation that is monotone between a minimal boundary $`+1`$ and a maximal boundary $`+i`$ (Sections 9 to 13 there). For $`N=3`$ we have no such representation with a smallest and a largest boundary among all boundaries. The comparison from above with all outside moduli fixed cannot be proved by the density ratio (Remark 2). We do not know whether their method can be adapted. The proof in Sections 12 to 15 uses no monotone dynamics. It also gives more than analyticity in the bulk: zero-free regions in finite rectangles, uniform in the boundary spins. We do not prove, and do not claim, that the Gibbs measures here are exponential factors of i.i.d. variables.
   - *Pressure and translation-invariant states.* Barez (Hexagon 2612.07648v1, 25 December 2026, Theorems 1 and 2) proves for every $`N\ge2`$ and $`d\le2`$ that there is exactly one translation-invariant Gibbs state, and that the pressure is continuously differentiable in $`\beta`$. In higher dimensions there is one such state exactly when the spontaneous magnetization is zero, and for $`d\le2`$ it is always zero. This is the closest earlier result on the pressure for $`N\ge3`$. It gives one derivative. It uses no decay theorem and holds for more $`N`$. It says that its Theorem 1 "leaves open the possibility of nonperiodic Gibbs states".
   - *Charged observables.* Liu (Zenodo 23849842, 1 October 2026, Theorem 2.1 and Example 2.8) proves for all $`N\ge3`$ and couplings of both signs that observables with mean zero under rotations decay exponentially, uniformly in the boundary condition. Rotation-invariant observables such as the bond energy, and the law of the spins, are not covered there.
   - *Periodic state.* OpenAI's paper on the O(4) model (23 September 2026, Corollary 1.2) has all observables for the periodic state and says that "no assertion about every nonperiodic Gibbs state is included". Goel (Zenodo 25684615, 27 December 2026) proves for all $`N\ge3`$ that the full transfer gap of the periodic state equals the spin mass, and says "We make no uniqueness assertion for arbitrary boundary conditions".
   - *Free and constant boundaries.* Ding, Huang and Yang (arXiv:2611.04908, Theorem 1.1) treat the spin for free and for constant boundaries. Their Remark 1.3 says that it is natural to expect (1.3) for all boundary conditions, "but it does not seem to be that immediate". It adds the feeling that the free-boundary theorem of OpenAI "may not yield (1.3) with all boundary conditions in a straightforward way either". Theorem F gives the constant case from the free one in one step for $`N=3,4`$, and Theorem A gives all boundary conditions.
   - *Further texts.* Zenodo 24101645 has the decay of the one-point function for all pinned boundaries when $`n\ge4`$, conditional on one estimate, and says that it does not assert uniqueness. arXiv:2610.16833 names uniqueness as open. Garban and de Montgolfier (arXiv:2610.16824, Section 1.1) write about the classical Heisenberg model: "It is not known whether a unique limit exists as $`\Lambda\nearrow\mathbb{Z}^{2}`$". Theorem A answers this for $`N=3`$, given (D).
   - *Stability.* The paper arXiv:2611.01532 (Theorem 1.1 and the statements after it) proves for all $`n\ge3`$ that the spin two-point function still decays exponentially, uniformly in finite subgraphs with free boundary, under small anisotropy of the couplings and under a small aligned single-ion term. So for these perturbations the decay of the spin is not new here. New in Theorem E are the perturbations of any form and finite range, all local observables, uniqueness, and analyticity. That paper says that uniqueness is not covered.
   - *From weak to strong mixing.* For finite spin spaces, Martinelli, Olivieri and Schonmann (1994) proved that in two dimensions weak mixing implies strong mixing for large squares. We read the statement and a new proof in Ott (arXiv:2502.04117, Theorem 3.1). We did not find a version of this step for continuous spins. The idea behind Section 12 is the known one: the boundary of a square is one-dimensional. The proof here is short, because Theorem A already holds in regions of any shape.
   - *From strong mixing to a spectral gap and to analyticity.* This step is known for compact continuous spins. Stroock and Zegarlinski (*The logarithmic Sobolev inequality for continuous spin systems on a lattice*, J. Funct. Anal. 104, 1992, and *The equivalence of the logarithmic Sobolev inequality and the Dobrushin-Shlosman mixing condition*, Commun. Math. Phys. 144, 1992) proved that the mixing condition is equivalent to a uniform logarithmic Sobolev inequality, which is stronger than a spectral gap. We could not open these two papers. We read the statement in the lectures of Guionnet and Zegarlinski (Seminaire de Probabilites 36, 2002, Theorem 8.8). There strong mixing, complete analyticity, a uniform spectral gap and a uniform logarithmic Sobolev inequality are equivalent, and each condition is asked for any finite subset of $`\mathbb Z^d`$ and any boundary condition. The equivalence of the first two is credited to Dobrushin and Shlosman. Yoshida (Ann. Inst. H. Poincare 37, 2001, Theorem 2.1) also states his version, for unbounded spins, for all finite subsets. We have strong mixing for rectangles and not for all finite subsets (item 4), so the theorem does not apply as stated. Remark 2 after Theorem 8.8 says, without proof, that similar assumptions remain equivalent along a van Hove sequence of volumes, with credit to Olivieri and Picco, to Lu and Yau, and to Martinelli and Olivieri. So Theorems C and D are what the known theory leads one to expect once Theorem B is known, and a logarithmic Sobolev inequality is to be expected too. We do not claim it. New in Theorems C and D is the input, strong mixing for this model at every temperature. The proofs in Sections 13 and 14 are direct and short, they hold for all rectangles, thin ones included, and they need no theorem on other classes of volumes.
   - *New here,* given (D): analyticity of the pressure and of all local means at every temperature, zero-free regions uniform in the volume and the boundary spins, stability of all this under small perturbations of finite range (Theorems D and E), strong mixing up to the boundary at every temperature (Theorem B) and with it fast relaxation (Theorem C), total variation bounds in regions of any shape for every boundary condition, hence uniqueness among all Gibbs measures (Theorem A), and the derivation of the constant-boundary decay from the free-boundary theorem for $`N=3,4`$, with arbitrary edge strengths in $`[0,\beta]`$ and an explicit prefactor (Theorem F). For equal strengths the decay in Theorem F itself is known, by (1.3) of arXiv:2611.04908, and by Remark 1.2 there also for strengths proportional to $`\sqrt{J_uJ_v}`$. Tools that are new as far as we know: the comparison step in Proposition 6(a), the lower comparison with all outside moduli fixed (Lemma 3(b)), the gap bounds of Lemma 4, the two-scale argument (Proposition 9 with Lemmas 10 and 11), and the volume-free tilt of Section 9.
