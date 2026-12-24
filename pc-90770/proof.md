# The Friedel sum rule for the flat-band single-impurity Anderson model

## 0. Statement, conventions, plan

Fix $`U\ge0`$, $`\varepsilon\in\mathbb R`$ (the level $`\varepsilon_d`$), $`\Delta\gt 0`$. For $`D\gt 0`$, $`L\ge1`$ let $`\varepsilon_k=-D+(2D/L)(k-1/2)`$ and

```math
H=\varepsilon(n_\uparrow+n_\downarrow)+Un_\uparrow n_\downarrow+\sum_{k\sigma}\varepsilon_kc^*_{k\sigma}c_{k\sigma}+\sqrt{2D\Delta/(\pi L)}\sum_{k\sigma}(c^*_{k\sigma}d_\sigma+d^*_\sigma c_{k\sigma}).
```

$`G_{L,D,\beta}(i\omega_n)=-\int_0^\beta d\tau\,e^{i\omega_n\tau}\langle d_\sigma(\tau)d_\sigma^*\rangle`$ and $`n_{L,D,\beta}=\langle d^*_\sigma d_\sigma\rangle`$. The limits are taken in the order $`L\to\infty`$, then $`\beta\to\infty`$, then $`D\to\infty`$. Put $`N(e)=\frac12-\frac1\pi\arctan(e/\Delta)`$.

**Theorem.** (a) For every $`D\gt 0`$ the limits $`G_D(i\omega)`$ and $`n_D`$ exist, along every $`\beta_j\to\infty`$ and all Matsubara frequencies $`\omega_{(j)}\to\omega\gt 0`$, and do not depend on the sequence. The limits $`G(i\omega)=\lim_DG_D(i\omega)`$ and $`n=\lim_Dn_D`$ exist, and $`G(i\omega)\neq0`$. (b) $`\Sigma(i\omega)=i\omega-\varepsilon+i\Delta-1/G(i\omega)`$ has a limit $`\Sigma(i0^+)\in\mathbb C`$ as $`\omega\downarrow0`$. (c) $`\mathrm{Im}\,\Sigma(i0^+)=0`$. (d) $`n=\frac12-\frac1\pi\arctan\frac{\varepsilon+\mathrm{Re}\,\Sigma(i0^+)}{\Delta}`$. Also $`0\lt N(\varepsilon+U)\le n\le N(\varepsilon)\lt 1`$.

No expansion in $`U`$, no Luttinger-Ward functional, no Luttinger integral and no regularity of $`\Sigma`$ at low frequency is used.

**Plan.** The occupation paths $`n_\uparrow(\tau),n_\downarrow(\tau)`$ carry a positive measure with an order (Section 2). A Goldstone argument shows that ground states carry no local moment, uniformly in $`D`$ (Sections 4 and 5). Order plus no moment gives uniqueness of the path law and a law of large numbers for $`\int n_\uparrow`$ (Sections 6 and 7). An exact phase identity then turns the law of large numbers into $`1-2i\Delta G(i0^+)=e^{2\pi in}`$ (Section 8), which is the theorem (Section 9).

**Notation.** $`g=\sqrt{\Delta/\pi}`$. $`D_0\gt 0`$ is fixed and $`D\ge D_0`$. $`C,c\gt 0`$ are constants that depend only on $`\varepsilon,U,\Delta,D_0`$ and change from line to line. Inner products are linear on the right. $`c(f)=\int\bar f(k)c(k)dk`$ for $`f\in L^2`$. $`s=n_\uparrow-n_\downarrow`$, $`S^-=d_\downarrow^*d_\uparrow`$, $`S^+=d^*_\uparrow d_\downarrow`$. $`H(b)=H-bs`$ for a field $`b\in\mathbb R`$ on the impurity. $`\mathrm{ad}_H(A)=[H,A]`$.

## 1. The states

**1.1 Algebra.** Let $`\mathfrak h_D=\mathbb C\oplus L^2(-D,D)`$ and let $`\mathcal A_D`$ be the CAR algebra over $`\mathfrak h_D\otimes\mathbb C^2`$. The infinite system has the one-particle operator $`h_D(a,\psi)=(\varepsilon a+g\int\psi,\ k\psi+ga1)`$, which is bounded, and the bounded interaction $`Un_\uparrow n_\downarrow-bs`$. The finite system embeds exactly: put $`c_{k}=c(\sqrt{L/2D}\,1_{I_k})`$ with $`I_k`$ the interval of length $`2D/L`$ around $`\varepsilon_k`$. Then $`\sqrt{2D\Delta/(\pi L)}\sum_kc_k=g\,c(1)`$, and the bath energy becomes multiplication by the step function $`\varepsilon_L(k)`$ with $`|\varepsilon_L(k)-k|\le D/L`$. Bath modes orthogonal to the $`1_{I_k}`$ are decoupled and do not change expectations of the original operators.

**Lemma 1.** For fixed $`\beta,D,b`$ the thermal states converge as $`L\to\infty`$ in norm on $`\mathcal A_D`$, and so do $`G_{L,D,\beta}`$ and $`n_{L,D,\beta}`$.

*Proof.* Let $`\omega^0`$ be the quasi-free thermal state with symbol $`(1+e^{\beta h})^{-1}`$ and $`\alpha^0`$ its dynamics. The thermal state is $`\omega^0(\Gamma A)/\omega^0(\Gamma)`$ with $`\Gamma=T\exp(-\int_0^\beta\alpha^0_{i\tau}(Un_\uparrow n_\downarrow-bs)d\tau)`$, a series that converges in norm because $`h`$ is bounded. Symbol and series are norm continuous in $`h`$, and $`\|h_{D,L}-h_D\|\le D/L`$. In finite volume $`\omega^0(\Gamma)\ge e^{-\beta(U+|b|)}`$, so the denominator stays away from 0. The correlation $`\langle d(\tau)d^*\rangle`$ converges uniformly in $`\tau\in[0,\beta]`$ for the same reason. ∎

The dynamics $`\alpha_z(A)=e^{izH}Ae^{-izH}`$ is norm analytic for all $`z\in\mathbb C`$ on polynomials in $`c(f),d`$ (Dyson series of a bounded perturbation around a bounded one-particle generator). We write $`A(\tau)=e^{\tau H}Ae^{-\tau H}`$.

**1.2 Ground states.** Let $`\mathcal G(D,b)`$ be the set of weak* limits of the thermal states at $`(D,b)`$ along sequences $`\beta_j\to\infty`$. It is not empty by compactness. Each $`\omega\in\mathcal G(D,b)`$ is a ground state: in its GNS representation with vector $`\Omega`$ there is a self-adjoint $`K\ge0`$ with $`K\Omega=0`$ and $`\alpha_t(A)\Omega=e^{itK}A\Omega`$. Indeed $`\omega`$ is invariant, and for the thermal state $`\omega_\beta(A^*\alpha_t(A))=\int e^{itE}d\nu_\beta(E)`$, $`\omega_\beta(\alpha_t(A)A^*)=\int e^{itE}d\nu'_\beta(E)`$ with $`d\nu_\beta=e^{\beta E}d\nu_\beta'`$ (the KMS condition, first in finite volume). So $`\nu_\beta((-\infty,-\delta])\le e^{-\beta\delta}\|A\|^2`$, and in the limit $`\beta\to\infty`$ the measure lives on $`[0,\infty)`$. Imaginary time correlations converge as well, since $`\alpha_{i\tau}`$ maps polynomials into $`\mathcal A_D`$ by norm convergent series. For $`\tau_i\ge0`$ the thermal correlation of $`A_0,\dots,A_m`$ at imaginary time distances $`\tau_1,\dots,\tau_m`$ tends to $`\langle A_0^*\Omega,e^{-\tau_1K}A_1e^{-\tau_2K}\cdots e^{-\tau_mK}A_m\Omega\rangle`$.

**1.3 The chain.** Orthonormalize $`1,k,k^2,\dots`$ in $`L^2(-D,D)`$: $`p_j(k)=\sqrt{(2j+1)/(2D)}\,P_j(k/D)`$ with Legendre polynomials $`P_j`$. Site 0 is $`d`$ and site $`j+1`$ is $`c(p_j)`$. In this basis $`h_D`$ is tridiagonal with diagonal $`(\varepsilon,0,0,\dots)`$ and off-diagonal $`t_0=v:=\sqrt{2D\Delta/\pi}`$, $`t_j=Dj/\sqrt{4j^2-1}\le D`$ for $`j\ge1`$. For finite $`L`$ the same construction with the discrete measure gives a chain with $`L+1`$ sites and positive hoppings that converge to $`t_j`$. The gauge change $`c_j\to(-1)^jc_j`$ makes all hopping matrix elements of $`-H`$ nonnegative. We write $`n_{j\sigma}`$ for the occupation of site $`j`$, so $`n_{0\sigma}=n_\sigma`$. As $`L\to\infty`$ the orthonormal polynomials of the discrete measure converge to the $`p_j`$ for each $`j`$, so the site operators converge in norm, and by Lemma 1 the expectations of products of finitely many of them converge. For summable weights $`\kappa_j`$ the same holds for $`\sum_j\kappa_jn_{j\sigma}`$ and its powers, because the tails of the sum are small in norm, uniformly in $`L`$.

## 2. Order

Let $`h_{j\sigma}=\sum_{i\lt j}n_{i\sigma}`$ for $`j\ge1`$ (heights). For finite $`L`$ order the sites as up-chain, then down-chain. In the occupation basis $`\langle\eta'|e^{-\beta H}|\eta\rangle`$ is a sum over paths of the heights. A hop between sites $`j-1`$ and $`j`$ changes only $`h_{j\sigma}`$, by $`\pm1`$. An open chain never permutes particles, so traces have no signs. (This form of the model and the absence of signs are known, see Yoo and others in Section 10.)

An **insertion** is one of the following. For two species, $`S^-`$ at some times and $`S^+`$ at others, alternating around the circle. For one species, $`d`$ and $`d^*`$, alternating. In the Jordan-Wigner representation $`d_\uparrow`$ has no string, and $`S^-=\Theta B`$, $`S^+=B^{T}\Theta`$, where $`\Theta=(-1)^{N_\uparrow}`$ commutes with $`H`$ and $`B`$ has entries in $`\{0,1\}`$. Hence $`S^+e^{-TH}S^-=B^Te^{-TH}B`$, and the path weights with insertions are nonnegative. An insertion of $`d`$ lowers all heights $`h_j`$, $`j\ge1`$, by one at its time. $`d^*`$ raises them. $`S^-`$ lowers all $`h_{j\uparrow}`$ and raises all $`h_{j\downarrow}`$.

Order configurations by the coordinates $`(h_{j\uparrow}(\tau),-h_{j\downarrow}(\tau))`$. A function is increasing if it is increasing in each of these.

**Proposition 2.** With or without insertions the path measure is associated: $`E[FG]\ge E[F]E[G]`$ for bounded increasing $`F,G`$ that depend on finitely many times. The same holds for one species with a time-dependent real level $`\varphi(\tau)`$. Consequently
(i) a tilt by $`e^F`$ with $`F`$ increasing raises the law in the stochastic order, in particular the law is increasing in $`b`$,
(ii) for one species the law of the heights is decreasing in $`\varphi`$,
(iii) given the down path, the up heights have the one-species law with $`\varphi=\varepsilon-b+Un_\downarrow(\tau)`$ and the same insertion. So this law lies between the ones with constant levels $`\varepsilon-b+U`$ (lower) and $`\varepsilon-b`$ (upper). Given the up path, the down heights lie between the laws with levels $`\varepsilon+b+U`$ and $`\varepsilon+b`$.

*Proof.* *Discretization.* Take $`L`$ finite and number the bonds of both chains $`1,\dots,m`$. Bond $`i`$ joins the sites $`j-1`$ and $`j`$ of one spin, and its hop $`\mathsf h_i`$ has matrix elements in $`\{0,1\}`$. Replace $`e^{-\delta H}`$ by the ordered product $`(1+\delta t_{(1)}\mathsf h_1)(1+\delta t_{(2)}\mathsf h_2)\cdots(1+\delta t_{(m)}\mathsf h_m)\,e^{-\delta\mathsf V}`$, where $`t_{(i)}`$ is the hopping of bond $`i`$ and $`\mathsf V`$ is the diagonal part of $`H`$. It equals $`e^{-\delta H}+O(\delta^2)`$, so its powers converge to $`e^{-\beta H}`$ as $`\delta\to0`$. Insert a full set of occupation states between any two neighbouring factors. This gives $`m+1`$ intermediate time slices per step $`\delta`$, and in the transition between two neighbouring slices exactly one factor acts: one bond, or the diagonal factor, or an insertion. A configuration assigns to each slice $`a`$ the integers $`h_{j\sigma}(a)`$, $`j\ge1`$, with $`h_{0\sigma}=0`$.

*Weight.* The weight of a configuration is the product of the following factors. (1) For each slice and each $`j`$ the indicator $`1[0\le h_{j+1,\sigma}(a)-h_{j\sigma}(a)\le1]`$, which says that the configuration is an occupation state. (2) For the transition $`a\to a'`$ at which the bond between $`j-1`$ and $`j`$ of spin $`\sigma`$ acts, the factor $`u(h_{j\sigma}(a')-h_{j\sigma}(a))`$ with $`u(0)=1`$, $`u(\pm1)=\delta t_{(i)}\le1`$ and $`u=0`$ otherwise. A matrix element of $`1+\delta t_{(i)}\mathsf h_i`$ is 1 if nothing moves and $`\delta t_{(i)}`$ if one particle crosses the bond, which changes only this height, by $`\pm1`$. If the move is not possible, one of the indicators (1) vanishes. (3) For every height that does not move in a transition, the factor $`1_{\{0\}}(h_{j\sigma}(a')-h_{j\sigma}(a))`$. (4) For a transition with an insertion, the factors $`1_{\{0\}}(h_{j\sigma}(a')-h_{j\sigma}(a)\pm1)`$ for all $`j\ge1`$, with the sign given above. (5) For a transition with the diagonal factor, one-body factors that depend on a single occupation, and $`e^{-\delta Un_\uparrow n_\downarrow}`$. The one-body factors of site 0 depend on $`h_{1\sigma}(a)`$ alone. The bath sites have diagonal energy 0. (If they have energies $`x_j`$, as in Lemma 12, the factor is $`e^{-\delta x_j(h_{j+1}(a)-h_j(a))}`$, a product of functions of single heights.) So each of (1) to (4) is a function of the difference of two integer coordinates.

*Lattice condition.* All functions $`u`$, $`1_{\{0\}}(\cdot\pm1)`$ and $`1_{[0,1]}`$ are log-concave on $`\mathbb Z`$ without internal zeros. For log-concave $`u`$ and integers $`x_a,x_b,y_a,y_b`$ one has $`u(x_a\vee y_a-x_b\vee y_b)\,u(x_a\wedge y_a-x_b\wedge y_b)\ge u(x_a-x_b)u(y_a-y_b)`$, because the two arguments on the left lie between the two on the right and have the same sum. The coordinates $`-h_{j\downarrow}`$ have factors of the same type. With $`x=h_{1\uparrow}=n_\uparrow`$ and $`y=-h_{1\downarrow}=-n_\downarrow`$ the interaction factor is $`e^{\delta Uxy}`$, which is log-supermodular for $`U\ge0`$. So the weight $`w`$ satisfies $`w(x\vee y)w(x\wedge y)\ge w(x)w(y)`$ and the FKG theorem gives association. It survives the limits $`\delta\to0`$, $`L\to\infty`$, $`\beta\to\infty`$. (i) is association with $`G=e^F`$. The field enters as $`b\int s`$, which is increasing. (ii) Going from $`\varphi`$ to $`\varphi'\ge\varphi`$ multiplies the weight by $`e^{-\int(\varphi'-\varphi)n}`$, a decreasing function. (iii) The up weight given the down path contains it only through $`e^{-U\int n_\uparrow n_\downarrow}`$. Now use (ii) and $`0\le Un_\downarrow\le U`$. ∎

By spin symmetry $`E_{b=0}[s]=0`$, and by (i) $`E_b[s]\ge0`$ for $`b\ge0`$.

## 3. One free species

Let $`h_e`$ be $`h_D`$ with level $`e`$ in a compact interval $`I`$ that contains a neighbourhood of $`[\varepsilon,\varepsilon+U]`$, $`P_e=1_{(-\infty,0)}(h_e)`$, $`G_e(z)=(z-e-\Lambda_D(z))^{-1}`$ with $`\Lambda_D(z)=\frac\Delta\pi\int_{-D}^D\frac{dk}{z-k}`$. For $`\omega\gt 0`$, $`\Lambda_D(i\omega)=-i\frac{2\Delta}\pi\arctan\frac D\omega`$, hence

```math
|G_e(i\omega)|\le\big(\omega+\tfrac{2\Delta}\pi\arctan\tfrac D\omega\big)^{-1}\le\frac{C}{1+\omega}.\tag{3.1}
```

Let $`\kappa_j=r^j`$, $`0\lt r\lt 1`$, $`N_\kappa=\sum_{j\ge0}\kappa_jn_j`$. Since $`N_\kappa=\sum_{j\ge0}(\kappa_j-\kappa_{j+1})h_{j+1}`$, it is increasing.

**Lemma 3 (displaced charge).** $`\sum_j\kappa_j(P_e-P_{e'})_{jj}\to N(e)-N(e')`$ as $`r\to1`$, uniformly in $`D\ge D_0`$ and $`e,e'\in I`$.

*Proof.* Zero is not an eigenvalue of $`h_e`$ (Lemma 4), so $`P_e=\frac12+\frac1{2\pi}\mathrm{PV}\int(i\omega-h_e)^{-1}d\omega`$. With $`u_j(z)=\langle p_0,(z-k)^{-1}p_j\rangle=\frac{\sqrt{2j+1}}DQ_j(z/D)`$, where $`Q_j(\zeta)=\frac12\int_{-1}^1\frac{P_j(t)}{\zeta-t}dt`$, the resolvent formula gives $`[(z-h_e)^{-1}-(z-h_{e'})^{-1}]_{j+1,j+1}=v^2u_j(z)^2[G_e-G_{e'}](z)`$. So

```math
\sum_j\kappa_j(P_e-P_{e'})_{jj}=\frac1{2\pi}\int[G_e-G_{e'}](i\omega)S_r(i\omega)d\omega,\qquad S_r=1+\frac{2\Delta}{\pi D}\sum_{j\ge0}r^{j+1}(2j+1)Q_j(i\omega/D)^2.
```

For $`y=\omega/D\gt 0`$ the Laplace integral $`Q_j(\zeta)=\int_0^\infty(\zeta+\sqrt{\zeta^2-1}\cosh\theta)^{-j-1}d\theta`$ gives $`Q_j(iy)=(-i)^{j+1}\int_0^\infty x(\theta)^{-j-1}d\theta`$ with $`x(\theta)=y+\sqrt{1+y^2}\cosh\theta\ge\cosh\theta`$. With $`X=x(\theta)x(\theta')`$ and $`\sum_j(2j+1)a^j=(1+a)/(1-a)^2`$ at $`a=-r/X`$,

```math
S_r(i\omega)=1-\frac{2\Delta}{\pi D}\int_0^\infty\!\!\int_0^\infty\frac{r(X-r)}{(X+r)^2}\,d\theta d\theta'.
```

The integrand is between 0 and $`1/X\le1/(\cosh\theta\cosh\theta')`$, and its $`r`$-derivative is at most $`C/X`$ in absolute value. As $`\int_0^\infty d\theta/\cosh\theta=\pi/2`$, we get $`|S_r|\le C`$ and $`|S_r-S_1|\le C(1-r)`$. For $`\omega\gt 0`$ the sum converges at $`r=1`$, so $`S_1=1+v^2\langle p_0,(i\omega-k)^{-2}p_0\rangle=1-\Lambda_D'(i\omega)=\partial_zG_e^{-1}(i\omega)`$. By (3.1) $`|G_e-G_{e'}|=|e-e'||G_eG_{e'}|\le C(1+\omega)^{-2}`$, so the left side converges uniformly to $`\frac1\pi\mathrm{Re}\int_0^\infty(G_e\partial_zG_e^{-1}-G_{e'}\partial_zG_{e'}^{-1})(i\omega)d\omega`$. The integrand is $`\frac1i\frac d{d\omega}\log(G_e^{-1}/G_{e'}^{-1})`$, the ratio tends to 1 as $`\omega\to\infty`$ and to $`(i\Delta-e)/(i\Delta-e')`$ as $`\omega\to0`$. So the value is $`-\frac1\pi[\arg(-e+i\Delta)-\arg(-e'+i\Delta)]=N(e)-N(e')`$. ∎

**Lemma 4 (local density).** Let $`\mu_{ij}`$ be the spectral measures of $`h_e`$. On $`|E|\le D/2`$: $`d\mu_{jj}/dE\le C/D`$ for $`j\ge1`$ and $`d\mu_{00}/dE\le1/(\pi\Delta)`$. On $`|E|\le\min(D_0/2,1)`$: $`d\mu_{00}/dE\ge c`$.

*Proof.* For $`|E|\lt D`$, $`\mathrm{Im}\,\Lambda_D(E+i0)=-\Delta`$ and $`\mathrm{Re}\,\Lambda_D(E)=\frac\Delta\pi\log\frac{D+E}{D-E}`$. So $`|G_e(E+i0)|\le1/\Delta`$ and $`d\mu_{00}/dE=\frac\Delta\pi[(E-e-\mathrm{Re}\Lambda_D)^2+\Delta^2]^{-1}`$, which gives the claims for $`\mu_{00}`$. With $`x=E/D`$, $`|x|\le\frac12`$, the density of $`\mu_{j+1,j+1}`$ is at most $`p_j(E)^2+\frac1\pi v^2|u_j(E+i0)|^2|G_e|`$. Bernstein's inequality $`P_j(x)^2\le\frac2{\pi(j+1/2)}(1-x^2)^{-1/2}`$ gives $`p_j(E)^2\le C/D`$. For the second term use the Laplace integral at $`x+i0`$: $`|x+i\sqrt{1-x^2}\cosh\theta|^2=x^2+(1-x^2)\cosh^2\theta\ge\frac14+\frac34\cosh^2\theta\ge\cosh^{3/2}\theta`$, so $`|Q_j(x+i0)|\le\int_0^\infty(1+\theta^2/2)^{-3(j+1)/4}d\theta\le C/\sqrt{j+1}`$. Hence $`v^2|u_j|^2=\frac{2\Delta}{\pi D}(2j+1)|Q_j|^2\le C/D`$. ∎

**Lemma 5 (moments).** Let $`c_\kappa`$ be the mean of $`\sum_{j\ge1}\kappa_jn_j`$ in the ground state of the bath alone. In the free ground state with level $`e\in I`$, $`E|N_\kappa-c_\kappa|^4\le C`$ uniformly in $`r,D`$. The same bound holds for the law $`\langle\psi,\cdot\,\psi\rangle/\|\psi\|^2`$ at the time in the middle between an insertion $`d`$ and an insertion $`d^*`$ at time distance $`2T`$, that is $`\psi=e^{-TK}d\Omega`$, and for $`\psi=e^{-TK}d^*\Omega`$.

*Proof.* The steps are used in the order (a) to (e).

(a) *Quasi-particle estimate.* Consider a quasi-free state given by a projection $`P`$ with $`V:=\mathrm{Var}(N_\kappa)=\|(1-P)\kappa P\|_2^2\lt \infty`$ (Hilbert-Schmidt norm). On its Fock space of quasi-particles (particles in the range of $`1-P`$, holes in the range of $`P`$) write $`N_\kappa-E[N_\kappa]=A^*+A+B`$. Here $`A^*=\sum_is_ia_i^*b_i^*`$ creates pairs, with $`s_i`$ the singular values of $`(1-P)\kappa P`$ and $`\sum_is_i^2=V`$, and $`B`$ is the difference of the second quantizations of $`(1-P)\kappa(1-P)`$ on particles and of $`P\kappa P`$ on holes. Let $`\psi`$ have at most $`m`$ quasi-particles. By Cauchy-Schwarz $`\|A\psi\|\le\sum_is_i\|b_ia_i\psi\|\le\sqrt V(\sum_i\langle\psi,a_i^*a_ib_i^*b_i\psi\rangle)^{1/2}\le\sqrt{Vm/2}\,\|\psi\|`$, because $`\sum_ia_i^*a_ib_i^*b_i`$ is at most the number of particles and at most the number of holes. $`A^*`$ is the adjoint of $`A`$ restricted to at most $`m+2`$ quasi-particles, so $`\|A^*\psi\|\le\sqrt{V(m+2)/2}\,\|\psi\|`$. Since $`0\le\kappa\le1`$, $`\|B\psi\|\le m\|\psi\|`$. Applying this twice, with $`m\le1`$ and then $`m\le3`$,

```math
\|(N_\kappa-E[N_\kappa])^2\psi\|\le C(1+V)\|\psi\|\quad\text{if }\psi\text{ has at most one quasi-particle.}\tag{3.2}
```

(b) *Variance of the bath alone.* With $`P=1_{k\lt 0}`$ in the basis $`p_j`$, $`V=\frac12\sum_{ij}(\kappa_i-\kappa_j)^2|P_{ij}|^2`$. The Legendre equation gives $`\int_{-1}^0P_iP_j=[P_i(0)P_j'(0)-P_j(0)P_i'(0)]/((i-j)(i+j+1))`$ for $`i\ne j`$. This is 0 for equal parity. For $`i`$ even and $`j`$ odd use $`P_i'(0)=0`$, $`P_j(0)=0`$, $`|P_i(0)|\le(i+1)^{-1/2}`$ and $`|P_j'(0)|=j|P_{j-1}(0)|\le j^{1/2}`$. So $`|P_{ij}|\le\frac12\sqrt{(2i+1)(2j+1)}\sqrt{j/(i+1)}\,/(|i-j|(i+j+1))\le1/|i-j|`$. As $`|\kappa_i-\kappa_{i+m}|\le r^i\min(1,(1-r)m)`$, $`V\le\sum_ir^{2i}\sum_{m\ge1}\min(m^{-2},(1-r)^2)\le C`$.

(c) *Fourth moment of the bath alone.* Let $`X=\sum_{j\ge1}\kappa_jn_j`$ in the ground state of the bath, so $`c_\kappa=E[X]`$. By (b) and (3.2) with $`\psi`$ the vacuum, $`E|X-c_\kappa|^4\le C`$.

(d) *Sandwich, the free state with level $`e`$.* Let the level tend to $`+\infty`$ and to $`-\infty`$ in Proposition 2(ii), at fixed $`\beta,L`$, and then $`L,\beta\to\infty`$. The heights $`h_j`$, $`j\ge1`$, of the free state with level $`e`$ lie stochastically between those of the bath alone (site 0 empty) and one plus those (site 0 occupied). So $`N_\kappa`$ lies stochastically between $`X`$ and $`1+X`$. By monotone couplings $`E|N_\kappa-c_\kappa|^4\le E|X-c_\kappa|^4+E|1+X-c_\kappa|^4\le C`$, which is the first claim. It also gives $`|E[N_\kappa]-c_\kappa|\le1`$ and the bound needed next: the variance $`V_e`$ of $`N_\kappa`$ in the state with projection $`P_e`$ is at most $`E|N_\kappa-c_\kappa|^2\le C`$.

(e) *One insertion.* In the state with projection $`P_e`$ the vectors $`\psi=e^{-TK}d\Omega`$ and $`\psi=e^{-TK}d^*\Omega`$ have exactly one quasi-particle. By (d) $`V_e\le C`$, so (3.2) with $`P=P_e`$ gives $`\|(N_\kappa-E[N_\kappa])^2\psi\|^2\le C\|\psi\|^2`$, and $`|E[N_\kappa]-c_\kappa|\le1`$ gives the claim. ∎

**Lemma 6 (insertions far away).** Let $`\rho\ge2/D_0`$ and $`r=1-1/(\rho D)`$. In the free state with level $`e\in I`$ consider insertions $`d`$ at time 0 and $`d^*`$ at time $`\tau`$. (i) If $`\tau=2T`$, the mean of $`N_\kappa`$ at time $`T`$ differs from $`E[N_\kappa]`$ by at most $`C(1+\rho)/T`$ for $`T\ge1`$. (ii) The mean of $`N_\kappa`$ at time $`-T'`$ differs from $`E[N_\kappa]`$ by at most $`C(1+\rho)/T'`$ for $`\tau,T'\ge1`$. The same holds with $`d,d^*`$ exchanged.

*Proof.* Let $`A(T)=\int_{E\lt 0}e^{-T|E|}d\mu_{00}`$ and $`a_j^\pm(T)=\int_{\pm E\gt 0}e^{-T|E|}d\mu_{0j}`$. By Lemma 4 $`c/T\le A(T)\le C/T`$ for $`T\ge1`$. By Cauchy-Schwarz for the spectral measures, Lemma 4, $`\sum_j\kappa_j=\rho D`$ and $`\mu_{jj}(\mathbb R)=1`$,

```math
\sum_j\kappa_j|a_j^\pm(T)|^2\le\frac CT\Big[\frac CT+\rho D\Big(\frac C{DT}+e^{-TD/2}\Big)\Big]\le\frac{C(1+\rho)}{T^2}.
```

Wick's theorem gives in (i) the difference $`-\sum_j\kappa_j|a^-_j(T)|^2/A(2T)`$ and in (ii) a difference of absolute value at most $`\sum_j\kappa_j|a_j^-(\tau+T')||a_j^+(T')|/A(\tau)\le C(1+\rho)\tau/((\tau+T')T')`$. The exchanged case has $`E\gt 0`$ and $`E\lt 0`$ exchanged. ∎

## 4. No spin flip at zero energy

**Theorem 7 (no moment).** $`\hat m(b):=\sup_{D\ge D_0}\sup_{\omega\in\mathcal G(D,b)}\omega(s)\to0`$ as $`b\downarrow0`$.

If this fails there are $`M\gt 0`$, $`b_n\downarrow0`$, $`D_n\ge D_0`$ and $`\omega_n\in\mathcal G(D_n,b_n)`$ with $`\omega_n(s)\ge2M`$. We fix these, write $`\Omega_n,K_n`$ for the GNS objects, and pass to subsequences freely. Sections 4 and 5 derive a contradiction.

**Proposition 8.** $`\lim_{T\to\infty}\limsup_n\langle S^\mp\Omega_n,e^{-TK_n}S^\mp\Omega_n\rangle=0`$.

*Proof.* Take $`S^-`$ and let $`z_n=S^-\Omega_n`$, $`F_n(T)=\langle z_n,e^{-TK_n}z_n\rangle\le1`$. $`F_n`$ is nonincreasing in $`T`$. Suppose the claim is false. Then there are $`c_0\gt 0`$ and a subsequence $`n_k`$ with $`F_{n_k}(k)\ge c_0`$, hence $`F_{n_k}(T)\ge c_0`$ for all $`T\le k`$. We pass to this subsequence. By Helly's theorem we may assume $`F_n(T)\to F(T)`$ for all $`T\gt 0`$ with $`F(T)\downarrow F\gt 0`$ as $`T\to\infty`$. Since the convergence holds at each fixed $`T`$, there are $`T_n\to\infty`$, growing slowly enough, with $`F_n(T_n)\to F`$ and $`F_n(2T_n)\to F`$. Put $`x_n=e^{-T_nK_n}z_n`$, so $`\|x_n\|^2=F_n(2T_n)\to F`$. In the same way $`W_n(T)=\langle S^+x_n,e^{-TK_n}S^+x_n\rangle\to W(T)\downarrow W`$ and there are $`\tilde T_n\to\infty`$ with $`W_n(\tilde T_n),W_n(2\tilde T_n)\to W`$.

Fix $`\rho\ge2/D_0`$, $`r_n=1-1/(\rho D_n)`$, $`\kappa_j=r_n^j`$ and

```math
Q=Q_{n,\rho}=\tfrac12\sum_{j\ge0}\kappa_j(n_{j\uparrow}-n_{j\downarrow})\in\mathcal A_{D_n},
```

a norm convergent sum. As $`\kappa_0=1`$, $`[Q,S^-]=-S^-`$. Hence

```math
\langle x_n,QS^-\Omega_n\rangle-\langle x_n,S^-Q\Omega_n\rangle=-\langle x_n,z_n\rangle=-F_n(T_n).\tag{4.1}
```

*Bounds on $`Q`$.* $`\|Q\Omega_n\|`$, $`\|Qx_n\|`$ and $`\|Q^2x_n\|`$ are bounded by $`C`$. Indeed $`Q=\frac12(N_{\kappa\uparrow}-c_\kappa)-\frac12(N_{\kappa\downarrow}-c_\kappa)`$. The number $`\langle x_n,Q^4x_n\rangle/\|x_n\|^2`$ is the mean of $`Q^4`$ in the path law with insertions $`S^-`$ and $`S^+`$ at time distance $`2T_n`$, at the middle time. By Proposition 2(iii), given the path of one spin, $`N_\kappa`$ of the other spin lies stochastically between two free variables with the corresponding insertions and levels in $`I`$. By Lemma 5 their centred fourth moments are at most $`C`$. The case of $`\Omega_n`$ is the same without insertions.

*Energy of $`Q`$.* $`Q`$ commutes with $`Un_\uparrow n_\downarrow`$ and $`s`$. The double commutator $`[Q,[H,Q]]`$ is $`\frac14`$ of the second quantization of the matrix with entries $`-(\kappa_i-\kappa_j)^2(h_{D_n})_{ij}`$ for both spins. With $`t_j\le CD_n`$ its norm is at most $`CD_n\sum_j(\kappa_j-\kappa_{j+1})^2\le CD_n(1-r_n)=C/\rho`$. For $`x`$ in the domain of $`K`$, $`\langle Qx,KQx\rangle=\frac12\langle x,[Q,[H,Q]]x\rangle+\mathrm{Re}\langle Q^2x,Kx\rangle`$. With $`K_n\Omega_n=0`$ and $`\|K_nx_n\|\le1/(eT_n)`$ we get

```math
\|K_n^{1/2}Q\Omega_n\|^2\le C/\rho,\qquad\limsup_n\|K_n^{1/2}Qx_n\|^2\le C/\rho.\tag{4.2}
```

*Insertion of $`e^{-TK}`$.* For $`s_0\gt 0`$ and $`T_n\ge s_0`$ write $`1-e^{-T_nK_n}=(1-e^{-s_0K_n})+(e^{-s_0K_n}-e^{-T_nK_n})`$. Since $`(1-e^{-u})^2\le u`$ for $`u\ge0`$, $`|\langle y,(1-e^{-s_0K})w\rangle|\le\sqrt{s_0}\|K^{1/2}y\|\|w\|`$. Also $`\|(e^{-s_0K_n}-e^{-T_nK_n})z_n\|^2=F_n(2s_0)-2F_n(s_0+T_n)+F_n(2T_n)`$, and its limsup is at most $`F(2s_0)-F`$ because $`F_n(2T_n)\le F_n(s_0+T_n)`$. So

```math
\langle x_n,Qz_n\rangle=\langle Qx_n,z_n\rangle=a_n+\epsilon_n,\quad a_n=\langle x_n,Qx_n\rangle,\quad\limsup_n|\epsilon_n|\le C\big[\sqrt{s_0/\rho}+(F(2s_0)-F)^{1/2}\big].
```

In the same way, applied to the vectors $`Q\Omega_n`$ and $`S^+x_n`$,

```math
\langle x_n,S^-Q\Omega_n\rangle=\langle S^+x_n,Q\Omega_n\rangle=b_n'+\epsilon_n',\quad b_n'=\langle z_n,e^{-T_nK_n}S^-e^{-\tilde T_nK_n}Q\Omega_n\rangle,
```

with $`\limsup_n|\epsilon'_n|\le C[\sqrt{s_0/\rho}+(W(2s_0)-W)^{1/2}]`$.

*Order.* $`a_n/F_n(2T_n)`$ is the mean of $`Q`$ at the middle time between the insertions. $`b'_n/F_n(T_n)`$ is the mean of $`Q`$ at the time $`\tilde T_n`$ before an interval of length $`T_n`$ between the insertions. By Proposition 2(iii) and Lemma 6 both are, up to $`C(1+\rho)(T_n^{-1}+\tilde T_n^{-1})`$, between $`\mp\frac12\sum_j\kappa_j(P_{\varepsilon-|b_n|}-P_{\varepsilon+U+|b_n|})_{jj}`$. By Lemma 3 this is $`\mp(\theta+o(1))`$ as $`n\to\infty`$ and then $`\rho\to\infty`$ (note $`1-r_n\le1/(\rho D_0)`$), where

```math
2\theta=N(\varepsilon)-N(\varepsilon+U)\lt 1.
```

*Conclusion.* (4.1) gives $`F=\lim F_n(T_n)=\lim(-a_n+b_n'-\epsilon_n+\epsilon_n')\le2\theta F+o_\rho(1)+C[2\sqrt{s_0/\rho}+(F(2s_0)-F)^{1/2}+(W(2s_0)-W)^{1/2}]`$. The functions $`F,W`$ do not depend on $`\rho`$. With $`s_0=\sqrt\rho\to\infty`$ we get $`F\le2\theta F`$, so $`F=0`$, a contradiction. For $`S^+`$ use $`[Q,S^+]=S^+`$. The same bounds give $`F=\lim(a_n-b_n')\le2\theta F`$. ∎

*Remark.* This is the place where $`2\theta\lt 1`$ is used. It needs $`\Delta\gt 0`$, as do Lemmas 4 and 6. For a free spin ($`\Delta=0`$, $`\varepsilon\lt 0\lt \varepsilon+U`$) one has $`2\theta=1`$, and there the moment does not vanish.

## 5. The transverse charge

**5.1 Limit state.** By compactness $`D_n\to D\in[D_0,\infty]`$. Let $`\mathcal A`$ be the CAR algebra over $`(\mathbb C\oplus L^2(\mathbb R))\otimes\mathbb C^2`$. Extend $`h_{D_n}`$ to $`\mathbb C\oplus L^2(\mathbb R)`$ by multiplication by $`k`$ on $`|k|\ge D_n`$, and $`\omega_n`$ by the product with the ground state of these decoupled modes, the filled Fermi sea: modes with $`k\le-D_n`$ are occupied and modes with $`k\ge D_n`$ are empty, for both spins. In this product state every excitation of the added modes has energy $`|k|\ge0`$, so the extended $`\omega_n`$ is again a ground state. The operators used at finite $`n`$ in 5.2 to 5.4 involve only modes with $`|k|\lt D_n`$. We may assume $`\omega_n\to\omega`$ weak* on $`\mathcal A`$.

*The dynamics converges.* The resolvent of $`h_{D_n}`$ maps $`(a,\psi)`$ to $`(a',\frac{\psi+ga'1_n}{z-k})`$ with $`a'=G_n(z)(a+g\int\frac{1_n\psi}{z-k}dk)`$, $`1_n=1_{(-D_n,D_n)}`$, $`G_n(z)=(z-\varepsilon-\Lambda_{D_n}(z))^{-1}`$. It converges strongly to the operator $`R(z)`$ of the same form with $`D`$ in place of $`D_n`$, where $`\Lambda_\infty(z)=\mp i\Delta`$ for $`\pm\mathrm{Im}z\gt 0`$. $`R`$ satisfies the resolvent equation and $`R(z)^*=R(\bar z)`$. If $`R(z)(a,\psi)=0`$ then $`a'=0`$, so $`\psi=0`$, so $`a=0`$. Hence $`R`$ is the resolvent of a self-adjoint operator $`h_D`$, and $`e^{ith_{D_n}}\to e^{ith_D}`$ strongly, locally uniformly in $`t`$. With the Dyson series in the bounded terms $`Un_\uparrow n_\downarrow-b_ns`$ the automorphisms $`\alpha^{(n)}_t`$ of $`\mathcal A`$ converge strongly, locally uniformly in $`t`$, to a strongly continuous group $`\alpha_t`$ (with $`b=0`$).

*The limit is a ground state.* $`\omega`$ is $`\alpha`$-invariant, and $`\omega(A^*\alpha_t(A))=\lim\omega_n(A^*\alpha_t^{(n)}(A))`$ is the Fourier transform of a measure on $`[0,\infty)`$. So its GNS representation has $`K\ge0`$, $`K\Omega=0`$, $`e^{itK}A\Omega=\alpha_t(A)\Omega`$. The spectral measures of $`K_n`$ at $`S^\mp\Omega_n`$ converge weakly to the ones of $`K`$ at $`S^\mp\Omega`$. So $`\langle S^\mp\Omega,e^{-TK}S^\mp\Omega\rangle=\lim_n\langle S^\mp\Omega_n,e^{-TK_n}S^\mp\Omega_n\rangle`$, and Proposition 8 yields

```math
1_{\{0\}}(K)S^-\Omega=1_{\{0\}}(K)S^+\Omega=0.\tag{5.1}
```

Since $`S^+S^--S^-S^+=s`$, it remains to show $`\omega(s)=0`$, because $`\omega(s)=\lim\omega_n(s)\ge2M`$.

**5.2 Outgoing and incoming fields.** Let $`f\in C_c^\infty(-D,D)`$. From $`[H,c_\sigma(k)]=-kc_\sigma(k)-gd_\sigma`$ one gets, for each $`D_n`$ and then in the limit,

```math
\alpha_t(c_\sigma(e^{-ikt}f))=c_\sigma(f)-ig\int_0^t\Big(\int\bar f(k)e^{iks'}dk\Big)\alpha_{s'}(d_\sigma)ds'.\tag{5.2}
```

The inner integral decays faster than any power of $`s'`$. So $`c_{out}(f)=\lim_{t\to+\infty}`$ and $`c_{in}(f)=\lim_{t\to-\infty}`$ of (5.2) exist in norm. They satisfy the CAR, extend to $`f\in L^2(-D,D)`$, and $`\alpha_t(c_{out}(f))=c_{out}(e^{ikt}f)`$, same for $`in`$. If $`f`$ is supported in $`k\gt 0`$ then $`c_{out}(f)\Omega=0`$. Indeed for a test function $`\phi`$ with $`\int\bar\phi(t)e^{ikt}dt=1`$ on the support of $`f`$ and $`\hat\phi(E)=\int\phi(t)e^{itE}dt=0`$ for $`E\ge0`$, $`c_{out}(f)\Omega=\int\phi(t)e^{itK}c_{out}(f)\Omega dt=\hat\phi(K)c_{out}(f)\Omega=0`$. Similarly $`c^*_{out}(f)\Omega=0`$ for $`f`$ supported in $`k\lt 0`$. So $`\Omega`$ is the Fock vacuum (filled negative momenta) of the outgoing fields, and of the incoming fields. By continuity in $`f`$ these two statements hold for all $`f\in L^2(-D,D)`$ supported in $`k\ge0`$, respectively $`k\le0`$. All this also holds for $`\omega_n`$ with $`\alpha^{(n)}`$ and $`D_n`$.

Let $`\chi\in C_c^\infty(\mathbb R)`$ be even, $`0\le\chi\le1`$, $`\chi=1`$ on $`|k|\le\nu:=D_0/4`$, $`\chi=0`$ on $`|k|\ge D_0/2`$, with $`\tilde\chi=\sqrt{1-\chi^2}`$ smooth. Let $`f_x(k)=\chi(k)e^{-ikx}`$. By (5.2), for every $`m`$ and $`x\ge1`$,

```math
\|c_{out}(f_x)-c(f_x)\|+\|c_{in}(f_{-x})-c(f_{-x})\|\le2g\int_0^\infty\Big|\int\chi(k)e^{ik(s'+x)}dk\Big|ds'\le C_mx^{-m}.\tag{5.3}
```

For a bounded $`w`$ with compact support put $`B(w)=\frac1{2\pi}\int w(x)c^*_\downarrow(f_x)c_\uparrow(f_x)dx=c_\downarrow^*(\chi w\chi)c_\uparrow`$, where $`w`$ in the last expression acts by multiplication in the position $`x`$ conjugate to $`k`$ (kernel $`\frac1{2\pi}\int w(x)e^{-i(k-k')x}dx`$). $`B_{out}(w)`$ and $`B_{in}(w)`$ are the same with $`c_{out},c_{in}`$. As $`e^{ikt}f_x=f_{x-t}`$, $`\alpha_t(B_{out}(w))=B_{out}(w(\cdot+t))`$, so for smooth $`w`$

```math
KB_{out}(w)\Omega=-iB_{out}(w')\Omega,\qquad KB_{in}(w)\Omega=-iB_{in}(w')\Omega.\tag{5.4}
```

**5.3 The high momenta.** **Lemma 9.** In the state $`\omega_n`$ let $`\mathcal E`$ be a trace class operator on $`L^2(-D_n,D_n)`$ with kernel supported in $`|k|,|k'|\ge\nu`$, with blocks $`\mathcal E^{\pm\pm}`$ according to the signs of $`k,k'`$. Then $`\|c^*_\downarrow\mathcal Ec_\uparrow\Omega_n\|\le C(\|\mathcal E^{++}\|+\|\mathcal E^{--}\|+\|\mathcal E^{+-}\|_1+\|\mathcal E^{-+}\|_1)`$, with $`C`$ independent of $`n`$.

*Proof.* The off-diagonal blocks are clear since $`\|c^*_\downarrow\mathcal Ec_\uparrow\|\le\|\mathcal E\|_1`$. First let $`f\in C_c^\infty(\nu,D_n)`$. Then $`c_{out}(f)\Omega_n=0`$ and (5.2) give $`c_\uparrow(f)\Omega_n=\int\bar f(k)\Phi(k)dk`$ with $`\Phi(k)=-g(K_n+k)^{-1}d_\uparrow\Omega_n`$, so $`\|\Phi(k)\|\le g/k`$. This formula extends to all $`f\in L^2(\nu,D_n)`$, up to the band edge: $`C_c^\infty(\nu,D_n)`$ is dense, the left side is bounded by $`\|f\|`$, and the right side by $`\|f\|(\int_\nu^\infty g^2k^{-2}dk)^{1/2}`$. The same argument for the product, first for $`f,f'\in C_c^\infty(\nu,D_n)`$: $`\frac d{ds'}\alpha_{s'}(c_\downarrow(e^{-iks'}f')c_\uparrow(e^{-iks'}f))`$ contains one factor $`d`$ and one factor $`c`$, and the limit at $`s'=\infty`$ kills $`\Omega_n`$. This gives $`c_\downarrow(f')c_\uparrow(f)\Omega_n=\iint\bar f'(k')\bar f(k)\Phi_2(k',k)`$ with

```math
\Phi_2(k',k)=g^2(K_n+k+k')^{-1}\big[d_\downarrow(K_n+k)^{-1}d_\uparrow-d_\uparrow(K_n+k')^{-1}d_\downarrow\big]\Omega_n
```

up to a global sign, hence $`\|\Phi_2(k',k)\|\le\frac{g^2}{k+k'}\big(\frac1k+\frac1{k'}\big)=\frac{g^2}{kk'}`$. Both sides are bounded by $`C\|f\|\|f'\|`$, since $`\iint_{k,k'\ge\nu}(kk')^{-2}=\nu^{-2}`$, so this formula too extends to all $`f,f'\in L^2(\nu,D_n)`$. Let $`\{e_i\}`$ be an orthonormal basis of $`L^2(\nu,D_n)`$ and $`\Psi_i=c_\uparrow(\mathcal E^{++*}e_i)\Omega_n`$. Then $`Y=c^*_\downarrow\mathcal E^{++}c_\uparrow\Omega_n=\sum_ic_\downarrow^*(e_i)\Psi_i`$ and by the CAR

```math
\|Y\|^2=\sum_i\|\Psi_i\|^2-\sum_{ij}\langle c_\downarrow(e_j)\Psi_i,c_\downarrow(e_i)\Psi_j\rangle\le\sum_i\|\Psi_i\|^2+\sum_{ij}\|c_\downarrow(e_j)\Psi_i\|^2.
```

The first sum is the squared norm of $`(\mathcal E^{++}\otimes1)\Phi`$ in $`L^2(\nu,D_n)\otimes\mathcal H`$, at most $`\|\mathcal E^{++}\|^2g^2/\nu`$. The second is at most $`\|\mathcal E^{++}\|^2\iint\|\Phi_2\|^2\le\|\mathcal E^{++}\|^2g^4/\nu^2`$. For $`\mathcal E^{--}`$ write $`c_\downarrow^*(k)c_\uparrow(k')=-c_\uparrow(k')c^*_\downarrow(k)`$ and repeat the argument with holes. ∎

**5.4 The approximate charge.** Let $`h\in C_c^\infty(\mathbb R)`$ be even, $`0\le h\le1`$, $`h=1`$ on $`[-1,1]`$, $`h=0`$ off $`[-2,2]`$, $`h_R(x)=h(x/R)`$. Let $`\tilde\chi_n=\tilde\chi1_n`$ and for $`\rho\ge1`$

```math
T_{n,\rho}=S^-+B(h_\rho)+c^*_\downarrow\tilde\chi_nh_\rho\tilde\chi_nc_\uparrow\in\mathcal A,\qquad\eta_{n,\rho}=c^*_\downarrow\tilde\chi_nh_\rho\tilde\chi_nc_\uparrow\Omega_n.
```

The operators $`\chi h_\rho\chi`$, $`\tilde\chi_nh_\rho\tilde\chi_n`$ are products of two Hilbert-Schmidt operators, so trace class. The blocks of $`\tilde\chi_nh_\rho\tilde\chi_n`$ with $`k,k'`$ of opposite sign have the kernel $`\frac{1}{2\pi}\hat h_\rho(k-k')`$ times factors at most 1, with $`|k-k'|=|k|+|k'|\ge2\nu`$ and $`\hat h_\rho(q)=\rho\hat h(\rho q)`$. For a smooth kernel that decays with its derivatives, $`\mathcal M(k,-k')=\int_k^\infty\int_{k'}^\infty\partial_p\partial_q\mathcal M(p,-q)\,dq\,dp`$ for $`k,k'\gt \nu`$. This is a superposition of the rank one kernels $`1_{(\nu,p)}(k)1_{(\nu,q)}(k')`$, of trace norm at most $`\sqrt{pq}`$, so $`\|\mathcal M\|_1\le\iint_{p,q\gt \nu}|\partial_p\partial_q\mathcal M(p,-q)|\sqrt{pq}\,dpdq`$. Here $`\mathcal M(p,-q)=\frac\rho{2\pi}\hat h(\rho(p+q))`$, the mixed derivative is $`\frac{\rho^3}{2\pi}\hat h''(\rho(p+q))`$ with $`p+q\ge2\nu`$, and $`\hat h''`$ decays faster than any power. So the bound is $`\le C_m\rho^{-m}`$ for every $`m`$. Lemma 9 gives $`\|\eta_{n,\rho}\|\le C`$, uniformly in $`n`$ and $`\rho`$. The same holds with $`h_\rho'`$ in place of $`h_\rho`$, with the bound $`C/\rho`$.

*Commutator.* $`[k,h_\rho]=-ih'_\rho`$. $`S^-`$ and the bath bilinears commute with $`Un_\uparrow n_\downarrow`$, and $`-b_n[s,S^-]=2b_nS^-`$. For the hybridization, $`[V,T_{n,\rho}]=g\,(c_\downarrow^*(\mathsf r)d_\uparrow-d_\downarrow^*c_\uparrow(\mathsf r))`$ with $`\mathsf r=1_n-(\chi h_\rho\chi+\tilde\chi_nh_\rho\tilde\chi_n)1_n=\chi(1-h_\rho)\chi+\tilde\chi_n(1-h_\rho)\tilde\chi_n1_n`$ (as functions of $`k`$, using $`\chi^2+\tilde\chi^2=1`$). The Fourier transform of $`\chi`$ decays fast, and the one of $`\tilde\chi_n1_n`$ is bounded by $`C/|x|`$ for $`|x|\ge1`$, uniformly in $`n`$. So $`\|\mathsf r\|\le C\rho^{-1/2}`$, and altogether

```math
K_nT_{n,\rho}\Omega_n=-iB(h'_\rho)\Omega_n+e_{n,\rho},\qquad\|e_{n,\rho}\|\le C(\rho^{-1/2}+b_n).\tag{5.5}
```

*Limit $`n\to\infty`$.* For $`A\in\mathcal A`$, $`|\langle A\Omega_n,\eta_{n,\rho}\rangle|\le C\omega_n(A^*A)^{1/2}`$. Along a subsequence, common to all $`\rho\in\mathbb N`$ and a countable dense set of $`A`$, the left side converges. By Riesz there is $`\eta_\rho\in\mathcal H_\omega`$ with $`\langle A\Omega,\eta_\rho\rangle=\lim_n\langle A\Omega_n,\eta_{n,\rho}\rangle`$ and $`\|\eta_\rho\|\le C`$. Put $`v_\rho=S^-\Omega+B(h_\rho)\Omega+\eta_\rho`$. For $`\phi\in C_c^\infty(\mathbb R)`$ let $`A_\phi^{(n)}=\int\phi(t)\alpha_t^{(n)}(A)dt`$ and $`A_\phi=\int\phi(t)\alpha_t(A)dt`$. Then $`K_nA^{(n)}_\phi\Omega_n=i\int\phi'(t)\alpha^{(n)}_t(A)dt\,\Omega_n`$, and $`A^{(n)}_\phi\to A_\phi`$, $`A^{(n)}_{\phi'}\to A_{\phi'}`$ in norm. Passing to the limit in $`\langle K_nA_\phi^{(n)}\Omega_n,T_{n,\rho}\Omega_n\rangle=\langle A^{(n)}_\phi\Omega_n,K_nT_{n,\rho}\Omega_n\rangle`$ with (5.5) gives $`\langle KA_\phi\Omega,v_\rho\rangle=\langle A_\phi\Omega,-iB(h_\rho')\Omega+e_\rho\rangle`$ with $`\|e_\rho\|\le C\rho^{-1/2}`$. The vectors $`A_\phi\Omega`$ span a core of $`K`$ (dense and invariant under $`e^{itK}`$). So $`v_\rho`$ is in the domain of $`K`$ and

```math
Kv_\rho=-iB(h_\rho')\Omega+e_\rho,\qquad\|e_\rho\|\le C\rho^{-1/2}.\tag{5.6}
```

*Removal of $`\rho`$.* Fix $`R\ge1`$, $`\rho\gt 2R`$, and $`u=h_\rho-h_R`$, supported in $`R\le|x|\le2\rho`$, $`u=u^++u^-`$ according to the sign of $`x`$. By (5.3)

```math
\|B(u)-B_{out}(u^+)-B_{in}(u^-)\|\le C_mR^{-m}\quad\text{for all }\rho.\tag{5.7}
```

Put $`y_{R,\rho}=v_\rho-B_{out}(u^+)\Omega-B_{in}(u^-)\Omega`$. It equals $`S^-\Omega+B(h_R)\Omega+\eta_\rho`$ up to an error bounded by (5.7), so its norm is bounded uniformly in $`\rho`$. By (5.4), (5.6) and (5.3) applied to $`h'_\rho`$, $`Ky_{R,\rho}=J_R+o(1)`$ in norm as $`\rho\to\infty`$, with

```math
J_R=-i\big[B_{out}(h_R'1_{x\gt 0})+B_{in}(h'_R1_{x\lt 0})\big]\Omega.
```

A weak limit point $`y_R=y_R^-`$ of $`y_{R,\rho}`$ then satisfies exactly, because the graph of $`K`$ is weakly closed,

```math
Ky_R=J_R.\tag{5.8}
```

*The moment.* Let $`y_R^+`$ be built in the same way from $`T_{n,\rho}^*`$ (up and down exchanged). The bath bilinears commute with $`S^\pm`$, so $`\langle T_{n,\rho}\Omega_n,S^-\Omega_n\rangle-\langle S^+\Omega_n,T_{n,\rho}^*\Omega_n\rangle=\omega_n([T_{n,\rho}^*,S^-])=\omega_n([S^+,S^-])=\omega_n(s)`$. In the limit $`\omega(s)=\langle v^-_\rho,S^-\Omega\rangle-\langle S^+\Omega,v^+_\rho\rangle`$. The subtracted terms contribute $`\omega([B_{out}(u^+)^*+B_{in}(u^-)^*,S^-])`$, which is $`O(R^{-m})`$ by (5.7) because $`B(u)^*`$ commutes with $`S^-`$. So

```math
\omega(s)=\langle y_R^-,S^-\Omega\rangle-\langle S^+\Omega,y_R^+\rangle+O(R^{-m}).\tag{5.9}
```

**5.5 End of the proof of Theorem 7.** We show $`\langle y_R,z\rangle\to0`$ as $`R\to\infty`$ for $`z=S^-\Omega`$. The other term is the same with the spins exchanged. Let $`E(\cdot)`$ be the spectral measure of $`K`$ and $`\mu(A)=\langle z,E(A)z\rangle`$. By (5.1) $`\mu(\{0\})=0`$.

By 5.2, $`\Psi\mapsto\iint_{k\gt 0,k'\lt 0}\Psi(k,k')c^*_{out,\downarrow}(k)c_{out,\uparrow}(k')\Omega`$ is an isometry from $`L^2`$ that carries multiplication by $`k-k'=k+|k'|`$ to $`K`$. Let $`\mathsf G_{out}`$ be the image of $`\frac1{2\pi}\chi(k)\chi(k')`$ and define $`\mathsf G_{in}`$ likewise. Since $`c^*_\downarrow c_\uparrow`$ has no vacuum part, $`B_{out}(w)\Omega=\hat w(K)\mathsf G_{out}`$ with $`\hat w(E)=\int w(x)e^{-iEx}dx`$. With $`\gamma(q)=-\int_0^\infty h'(y)e^{-iqy}dy`$ and $`h'`$ odd,

```math
J_R=i\big[\gamma(RK)\mathsf G_{out}-\overline{\gamma}(RK)\mathsf G_{in}\big].
```

Here $`\gamma=\gamma_1-i\gamma_2`$ with real $`\gamma_1,\gamma_2`$, $`\gamma_1(0)=1`$, $`|\gamma_1|\le C`$, $`\gamma_1(q)\to0`$ as $`q\to\infty`$, and $`|\gamma_2(q)|\le C\min(q,1/q)`$. Let $`\alpha(A)=\langle\mathsf G_{out},E(A)z\rangle`$, $`\beta(A)=\langle\mathsf G_{in},E(A)z\rangle`$, complex measures of finite total variation on $`[0,D_0]`$. The measure of pairs with $`k+|k'|\in dE`$ is $`E\,dE`$, so $`\|E(A)\mathsf G_{out}\|^2\le\int_AEdE`$ and, by Cauchy-Schwarz over partitions,

```math
|\alpha|(A)+|\beta|(A)\le C\Big(\int_AEdE\Big)^{1/2}\mu(A)^{1/2}.\tag{5.10}
```

By (5.8), for Borel sets $`A\subset(0,\infty)`$ away from 0,

```math
\langle y_R,E(A)z\rangle=-i\int_AE^{-1}\big[\gamma_1(RE)\,d(\alpha-\beta)+i\gamma_2(RE)\,d(\alpha+\beta)\big].\tag{5.11}
```

*The $`\gamma_2`$ part.* For $`\delta\gt 0`$ and $`A_i=(2^{-i-1}\delta,2^{-i}\delta]`$, (5.10) gives $`\int_{A_i}E^{-1}|\gamma_2(RE)|d(|\alpha|+|\beta|)\le C\min(q_i,1/q_i)\mu(A_i)^{1/2}`$ with $`q_i=2^{-i}\delta R`$. As $`\sum_i\min(q_i,1/q_i)^2\le C`$, the integral over $`(0,\delta]`$ is at most $`C\mu((0,\delta])^{1/2}`$, uniformly in $`R`$. Over $`(\delta,\infty)`$ it is at most $`\frac C{\delta^2R}`$.
*The $`\gamma_1`$ part.* The left side of (5.11) is a measure of total variation at most $`\|y_R\|\|z\|\lt \infty`$. Take $`R=1`$. With the bound on the $`\gamma_2`$ part, $`E^{-1}\gamma_1(E)(\alpha-\beta)`$ has finite total variation near 0. As $`\gamma_1\ge\frac12`$ near 0, $`E^{-1}|\alpha-\beta|`$ is a finite measure on $`(0,\infty)`$. This measure does not depend on $`R`$, so $`\int E^{-1}\gamma_1(RE)d(\alpha-\beta)\to0`$ as $`R\to\infty`$ by dominated convergence.

Since $`E(\{0\})z=0`$, $`\limsup_R|\langle y_R,z\rangle|\le C\mu((0,\delta])^{1/2}`$ for every $`\delta\gt 0`$, so the limit is 0. By (5.9) $`\omega(s)=0`$. This contradicts $`\omega(s)\ge2M`$ and proves Theorem 7. ∎

## 6. Uniqueness at finite $`D`$

In this section $`\beta=N\ell`$ with $`N`$ even. Let $`F`$ be a bounded increasing function of $`(n_\uparrow,n_\downarrow)`$ at times $`t_1\lt \dots\lt t_m`$ in $`[\ell/4,\ell/2]`$. Let $`\theta_uF`$ be $`F`$ with all times shifted by $`u`$ and $`\mathcal RF`$ be $`F`$ with the times reflected, $`t\to\ell-t`$. Put

```math
f=\frac2\ell\int_0^{\ell/4}(\theta_uF+\mathcal R\theta_uF)\,du.
```

This function of the path on the block $`[0,\ell]`$ is increasing and reflection symmetric. Let $`f_i`$ be its copy in block $`i`$ and

```math
p_\beta(\delta,b)=\frac1\beta\log\frac{Z_\beta(\delta,b)}{Z_{bath}},\qquad Z_\beta(\delta,b)=Z_\beta\,E_\beta\Big[e^{\delta\sum_if_i+b\int_0^\beta s}\Big],
```

where $`E_\beta`$ is the law with $`b=0`$. $`p_\beta`$ is convex. $`E_\beta^{\delta,b}`$ denotes the tilted law. All these objects are limits $`L\to\infty`$ of the finite ones, and all bounds below are uniform in $`L`$.

**Lemma 10.** For $`0\lt \delta,b\le1`$ and with $`C_F`$ depending on $`m,\ell,\|F\|`$ only,

```math
E_\beta[F]\le\frac{\ell}{\delta}[p_\beta(\delta,0)-p_\beta(0,0)]\le E_\beta[F]+C_F\big(E^{0,b}_\beta[s]+\delta/b\big).
```

*Proof.* The law $`E_\beta`$ is invariant under translations and reflections ($`H`$ has real matrix elements), so $`E_\beta[f]=E_\beta[F]`$. By convexity the middle term lies between $`E_\beta[f]`$ and $`E_\beta^{\delta,0}[f]`$. By Proposition 2(i) the tilted law dominates $`E_\beta`$. Take a monotone coupling $`x\ge y`$ of the values at the times $`t_i+u`$. Then $`|E^{\delta,0}_\beta[\theta_uF]-E_\beta[\theta_uF]|\le2\|F\|\,\mathrm{Prob}(x\ne y)\le2\|F\|\sum_iE^{\delta,0}_\beta[s(t_i+u)]`$, because $`s`$ is the sum of the two coordinates $`n_\uparrow,-n_\downarrow`$, a difference in a coordinate is at least 1, and $`E_\beta[s]=0`$. The average over $`u`$, and the reflected term treated in the same way, give at most $`C_F\,\ell^{-1}\int_0^\ell E_\beta^{\delta,0}[s(t)]dt=C_F\partial_bp_\beta(\delta,0)`$. By convexity in $`b`$ and $`|\partial_\delta p_\beta|\le2\|F\|/\ell`$, $`\partial_bp_\beta(\delta,0)\le b^{-1}[p_\beta(\delta,b)-p_\beta(\delta,0)]\le b^{-1}[p_\beta(0,b)-p_\beta(0,0)]+4\delta\|F\|/(\ell b)\le E_\beta^{0,b}[s]+4\delta\|F\|/(\ell b)`$. ∎

**Lemma 11 (tilted traces).** Let $`\langle X_1(\tau_1)X_2(\tau_2)\rangle_\delta`$ be the correlation of two bounded operators in the trace that defines $`Z_\beta(\delta,0)`$, $`0\le\delta\le1`$, $`N\ge4`$. It is at most $`C_F\|X_1\|\|X_2\|`$, with $`C_F`$ independent of $`\beta,L,D`$ and of all parameters of $`H`$.

*Proof.* Take $`L`$ finite. $`Z_\beta(\delta,0)=\mathrm{Tr}\,\mathcal T^N`$ with the block operator $`\mathcal T=\sum_k\frac{\delta^k}{k!}\,[f^k]`$, where $`[f^k]`$ is an average, over shifts, of products of factors $`e^{-\tau_iH}`$ with $`\sum\tau_i=\ell`$ and of occupation projections. For fixed shifts the number of terms is at most $`(2\cdot4^m)^k`$, with coefficients at most $`\|F\|^k`$ in absolute value. $`\mathcal T`$ is real symmetric because $`f`$ is reflection symmetric. In the occupation basis $`\mathcal T\ge e^{-\delta\|F\|}e^{-\ell H}\ge0`$ entrywise, so $`\mathrm{Tr}\,\mathcal T^N\ge e^{-N\delta\|F\|}\mathrm{Tr}\,e^{-\beta H}\ge e^{-N\|F\|}\mathrm{Tr}\,e^{-\beta H}`$. Let $`\|X\|_N=(\mathrm{Tr}|X|^N)^{1/N}`$. As $`N`$ is even, $`\|\mathcal T\|_N^N=\mathrm{Tr}\,\mathcal T^N`$. If operators $`X`$ are inserted in a block, Hölder's inequality with exponents $`\ell N/\tau_i`$ for the factors $`e^{-\tau_iH}`$ bounds the $`\|\cdot\|_N`$ norm of the block by $`e^{2\cdot4^m\|F\|}\prod\|X\|\,(\mathrm{Tr}\,e^{-\beta H})^{1/N}\le C_F\prod\|X\|\,\|\mathcal T\|_N`$. Hölder's inequality for the product of $`N`$ blocks, at most two of them modified, gives the claim. ∎

**Lemma 12.** Fix $`D`$. Let $`N\to\infty`$ through even numbers, $`\ell_N\to\ell\gt 0`$, $`\beta=N\ell_N`$, and let $`F`$ be rescaled, with times $`t_i\ell_N/\ell`$. Then $`p_\beta(\delta,0)`$ converges for every $`0\le\delta\le1`$, to a limit that does not depend on the sequence.

*Proof.* Integrating out the bath, $`Z_\beta(\delta,0)/Z_{bath}`$ depends on the bath only through the kernel $`K(\tau)=\int\nu(dk)\frac{e^{-k\tau}}{1+e^{-\beta k}}`$, $`0\lt \tau\lt \beta`$, extended antiperiodically, where $`\nu=g^21_{(-D,D)}dk`$: the bath contributes the factor $`T\exp\sum_\sigma\iint d_\sigma^*(t)K(t-t')d_\sigma(t')dtdt'`$. (i) Let $`V_\lambda`$ be the part of the hybridization with $`|k|\lt \lambda`$. $`\|V_\lambda\|\le C\sqrt\lambda`$. Multiply it by $`\vartheta\in[0,1]`$. The chain construction works for each $`\vartheta`$ (with real diagonal terms), so Lemma 11 gives $`|\partial_\vartheta\log Z|\le\beta C_F\|V_\lambda\|`$. Removing the modes $`|k|\lt \lambda`$ from the hybridization changes $`p_\beta`$ by at most $`C_F\sqrt\lambda`$. (ii) Replace the measure $`g^2dk`$ on $`\lambda\lt |k|\lt D`$ by finitely many point masses with mesh $`\eta`$. For $`k\ge\lambda`$, $`|\partial_k\frac{e^{-k\tau}}{1+e^{-\beta k}}|\le\tau e^{-k\tau}+\beta e^{-\beta k}\le C_\lambda(e^{-\lambda\tau/2}+e^{-\lambda\beta/2})\le2C_\lambda e^{-\lambda\tau/2}`$, and $`k\le-\lambda`$ is the same with $`\tau`$ and $`\beta-\tau`$ exchanged. So the derivative is at most $`2C_\lambda(e^{-\lambda\tau/2}+e^{-\lambda(\beta-\tau)/2})`$ for $`|k|\ge\lambda`$, so the kernel changes by $`\delta K`$ with $`\int_0^\beta|\delta K|\le C_{\lambda,D}\eta`$. The kernels $`K+\vartheta\delta K`$, $`0\le\vartheta\le1`$, belong to baths with a positive measure $`\nu`$, so Lemma 11 applies and $`|\partial_\vartheta\log Z|\le2\beta C_F\int_0^\beta|\delta K|`$. (iii) For a bath with finitely many coupled levels $`Z=\mathrm{Tr}\,\mathcal T^N`$ in finite dimension, up to decoupled modes that cancel, with $`\mathcal T=\mathcal T_{\ell_N}`$ self-adjoint and norm continuous in $`\ell_N`$, and $`N`$ even. So $`\frac1N\log\mathrm{Tr}\,\mathcal T^N\to\log\|\mathcal T_\ell\|`$. The logarithm of $`Z_{bath}`$ divided by $`N`$ converges too. Hence the upper and lower limits of $`p_\beta(\delta,0)`$ over all such sequences differ by at most $`C_F\sqrt\lambda+C_F C_{\lambda,D}\eta`$. Let $`\eta\to0`$, then $`\lambda\to0`$. ∎

**Proposition 13.** For every $`D\gt 0`$: for each finite set of times the joint law of $`(n_\uparrow,n_\downarrow)`$ under $`E_\beta`$ converges as $`\beta\to\infty`$, along every sequence, to the same limit $`E_D`$. $`\mathcal G(D,0)`$ states coincide on operators invariant under the two particle number symmetries. $`n_D`$ and $`G_D(z)=\lim_\beta G_\beta(z)`$ exist, locally uniformly in $`\mathrm{Im}\,z\gt 0`$.

*Proof.* Apply Section 4 and 5 with $`D_0=D`$. The functions $`\prod_{i\in A}n_\uparrow(t_i)\prod_{i\in B}(1-n_\downarrow(t_i))`$ are increasing and span all functions of finitely many occupations. By translation invariance and for $`\ell`$ large their times lie in $`[\ell/4,\ell/2]`$. Given $`\beta_j\to\infty`$ choose even $`N_j`$ with $`\ell_j=\beta_j/N_j\to\ell`$. Under $`E_\beta`$, $`\mathrm{Prob}(n_\sigma(t)\ne n_\sigma(t'))\le2|t-t'|\|[H,n_\sigma]\|\le C_D|t-t'|`$, so the rescaling of times does not matter in the limit. By compactness $`\limsup_\beta E_\beta^{0,b}[s]\le\hat m(b)`$. Lemma 10 with $`\delta=b^2`$ and Lemma 12 show that the limit points of $`E_\beta[F]`$, over all sequences, differ by at most $`C_F(\hat m(b)+b)`$. Now $`b\to0`$ and Theorem 7 give the first claim.

By 1.2 the limit law determines $`\omega(n_{\sigma_0}\alpha_{i\tau_1}(n_{\sigma_1})\alpha_{i(\tau_1+\tau_2)}(n_{\sigma_2})\cdots)`$ for $`\tau_i\ge0`$ and $`\omega\in\mathcal G(D,0)`$. These are entire functions of the $`\tau_i`$ (Section 1.1), so $`\omega`$ is determined on the norm closed algebra $`\mathcal B`$ generated by all $`\alpha_t(n_\sigma)`$, $`t\in\mathbb R`$. $`\mathcal B`$ is closed under $`\mathrm{ad}_H`$ on polynomials. $`[H,n_{0\sigma}]`$ is a multiple of $`c_1^*c_0-c_0^*c_1`$ (spin $`\sigma`$ omitted), and its commutator with $`n_0`$ is a multiple of $`c_1^*c_0+c_0^*c_1`$. So $`c_0^*c_1,c_1^*c_0\in\mathcal B`$, then $`c_1^*c_0c_0^*c_1=n_1(1-n_0)`$ and $`c_0^*c_1c_1^*c_0=n_0(1-n_1)`$ are in $`\mathcal B`$, and $`n_1=n_1(1-n_0)+n_0-n_0(1-n_1)\in\mathcal B`$. $`[H,n_1]`$ now gives $`c_1^*c_2-c_2^*c_1`$, and by induction all $`c_{i\sigma}^*c_{j\sigma}\in\mathcal B`$. They generate all operators invariant under both number symmetries. In particular $`\{d_\sigma,\alpha_t(d_\sigma^*)\}\in\mathcal B`$, and $`\omega_\beta(\{d_\sigma,\alpha_t(d_\sigma^*)\})=\int e^{itE}\varrho_\beta(dE)`$ converges for every $`t`$ to a continuous function. So the probability measures $`\varrho_\beta`$ converge weakly to some $`\varrho_D`$, and $`G_\beta(z)=\int\frac{\varrho_\beta(dE)}{z-E}\to\int\frac{\varrho_D(dE)}{z-E}`$ locally uniformly in $`\mathrm{Im}z\gt 0`$. This covers all Matsubara sequences with $`\omega_{(j)}\to\omega\gt 0`$. ∎

**Lemma 14 (self-energy bounds).** For $`0\lt \beta\le\infty`$ and $`\mathrm{Im}z\gt 0`$, $`G_\beta(z)^{-1}=z-\varepsilon-\Lambda_D(z)-\Sigma_\beta(z)`$ with $`\Sigma_\beta(z)=U\langle n\rangle+\sigma_\beta(z)`$, $`\mathrm{Im}\,\sigma_\beta\le0`$, $`|\sigma_\beta(z)|\le U^2/(4\mathrm{Im}z)`$. In particular $`|G_\beta(i\omega)|\le(\omega+\frac{2\Delta}\pi\arctan\frac D\omega)^{-1}`$.

*Proof.* On $`\mathcal A_D`$ use the inner product $`\langle A|B\rangle=\omega_\beta(A^*B+BA^*)`$. By stationarity $`\mathcal L=\mathrm{ad}_H`$ is symmetric and generates the unitary group $`\alpha_t`$ on the completion. $`G_\beta(z)=\langle d^*|(z-\mathcal L)^{-1}d^*\rangle`$. The vectors $`d_\sigma^*`$ and $`c_\sigma^*(f)`$ satisfy $`\langle d^*|d^*\rangle=1`$, $`\langle c^*(f)|c^*(f')\rangle=\langle f,f'\rangle`$, $`\langle d^*|c^*(f)\rangle=0`$. Moreover $`\mathcal Lc^*_\sigma(f)=c_\sigma^*(kf)+g(\int f)d_\sigma^*`$ and $`\mathcal Ld_\sigma^*=\varepsilon d_\sigma^*+Un_{-\sigma}d_\sigma^*+gc_\sigma^*(1)`$. The vector $`w=U(n_{-\sigma}-\langle n\rangle)d_\sigma^*`$ is orthogonal to $`d_\sigma^*`$ and to all $`c^*_\sigma(f)`$, and $`\|w\|^2=U^2(\langle n\rangle-\langle n\rangle^2)\le U^2/4`$. Let $`\mathcal Q`$ be the projection orthogonal to $`d^*_\sigma`$. $`\mathcal{QLQ}`$ is self-adjoint and leaves the space of the $`c_\sigma^*(f)`$ and its orthogonal complement in the range of $`\mathcal Q`$ invariant. The Schur complement formula gives the claim with $`\sigma_\beta(z)=\langle w|(z-\mathcal{QLQ})^{-1}w\rangle`$. The last bound follows from $`\mathrm{Im}\,G_\beta(i\omega)^{-1}\ge\omega+\frac{2\Delta}\pi\arctan\frac D\omega`$. ∎

## 7. Removal of the band cutoff and the law of large numbers

**Lemma 15.** Let $`D'\gt D\ge D_0`$, $`\beta=N\ell`$, and $`q_{\beta,D}(\delta)=p_{\beta,D}(\delta,0)-p_{\beta,D}(0,0)`$. Then $`|q_{\beta,D'}(\delta)-q_{\beta,D}(\delta)|\le C_FD^{-1/2}`$, uniformly in $`\beta\ge4\ell`$, $`0\le\delta\le1`$, $`D'`$.

*Proof.* $`\partial_DK(\tau)=\frac{g^2}{1+e^{-\beta D}}(e^{-D\tau}+e^{-D(\beta-\tau)})`$ for $`0\lt \tau\lt \beta`$. Hence

```math
\partial_D\log\frac{Z_\beta(\delta,0)}{Z_{bath}}=\pm\frac{g^2}{1+e^{-\beta D}}\sum_\sigma\int_0^\beta d\tau_0\int_0^\beta d\tau\,e^{-D\tau}W_\delta(\tau_0,\tau),
```

$`W_\delta(\tau_0,\tau)=\langle d_\sigma(\tau_0+\tau)d_\sigma^*(\tau_0)+d_\sigma^*(\tau_0+\tau)d_\sigma(\tau_0)\rangle_\delta`$, with one overall sign. The interchange is justified by the norm convergent expansion in $`K`$. $`W_\delta(\tau_0,0)=1`$ and $`|W_\delta|\le C_F`$ by Lemma 11. If no projection in the expansion of the tilt has its time in $`(\tau_0,\tau_0+\tau)`$, the $`\tau`$-derivative of the integrand is the insertion of $`[H,d]`$ or $`[H,d^*]`$, of norm at most $`C(1+g\sqrt{2D})`$. In the term of order $`k`$ of the tilt expansion of a block there are at most $`km`$ projection times, so the measure of the $`\tau_0`$ in a block for which one of them lies in $`(\tau_0,\tau_0+\tau)`$ is at most $`2km\tau`$. Summing over $`k`$ as in Lemma 11, $`\frac1\beta\int_0^\beta|W_\delta(\tau_0,\tau)-1|d\tau_0\le C_F\tau(1+\sqrt D)`$. The same holds for $`\delta=0`$. So $`|\partial_Dq_{\beta,D}(\delta)|\le C_F\int_0^\infty e^{-D\tau}\tau(1+\sqrt D)d\tau\le C_FD^{-3/2}`$. Integrate over $`D`$. ∎

**Proposition 16.** For every function $`F`$ of finitely many occupations, $`\lim_{D\to\infty}E_D[F]`$ exists. In particular $`n=\lim_Dn_D`$ exists. Moreover, uniformly in $`D\ge D_0`$,

```math
\zeta(T):=\sup_{D\ge D_0}E_D\Big|\frac1T\int_0^Tn_\uparrow(t)dt-n_D\Big|\to0\quad(T\to\infty).
```

*Proof.* For the first claim take $`F`$ increasing. Let $`\beta\to\infty`$ in Lemma 10 with $`\delta=b^2`$: $`|E_D[F]-\ell b^{-2}q_D(b^2)|\le C_F(\hat m(b)+b)`$ with $`q_D=\lim_\beta q_{\beta,D}`$ (Lemma 12). By Lemma 15 $`q_D(b^2)`$ converges as $`D\to\infty`$. So the oscillation of $`E_D[F]`$ as $`D\to\infty`$ is at most $`C_F(\hat m(b)+b)`$ for each $`b`$, hence 0 by Theorem 7.

For the second claim use the tilt $`e^{\delta\int_0^\beta n_\uparrow}`$ with $`0\lt |\delta|\le1`$ and $`\pi_\beta(\delta)=\frac1\beta\log E_\beta[e^{\delta\int_0^\beta n_\uparrow}]`$. As in Lemma 10, for $`\delta\gt 0`$ the tilted law dominates $`E_\beta`$, and in a monotone coupling the increase of $`n_\uparrow`$ is at most the increase of $`s`$. So $`n_\beta\le\pi_\beta(\delta)/\delta\le n_\beta+E_\beta^{0,b}[s]+\delta/b`$ for $`0\lt b\le1`$. For $`\delta\lt 0`$ the tilted law is dominated by $`E_\beta`$, and the field $`-b`$ gives $`n_\beta\ge\pi_\beta(\delta)/\delta\ge n_\beta-E_\beta^{0,b}[s]-|\delta|/b`$. For $`\beta=qT`$ with integer $`q`$, association and translation invariance give $`E_\beta[e^{\delta\int_0^Tn_\uparrow}]^q\le E_\beta[e^{\delta\int_0^\beta n_\uparrow}]`$, so $`E_\beta[e^{\delta\int_0^Tn_\uparrow}]\le e^{T\pi_\beta(\delta)}`$. Let $`q\to\infty`$. (The left side is a convergent series of integrals of finite time correlations, so it converges to $`E_D`$.) With $`b=|\delta|^{1/2}`$ and $`\lambda(\delta)=\hat m(|\delta|^{1/2})+|\delta|^{1/2}`$ we get $`E_D[e^{\delta\int_0^T(n_\uparrow-n_D)}]\le e^{T|\delta|\lambda(\delta)}`$ for both signs. By Markov's inequality $`\mathrm{Prob}_D(|\frac1T\int_0^Tn_\uparrow-n_D|\ge a)\le2e^{-T|\delta|(a-\lambda(\delta))}`$. Given $`a\gt 0`$ choose $`\delta`$ with $`\lambda(\delta)\lt a/2`$. ∎

## 8. The phase identity

For $`R\gt 0`$ let $`W_R(t)=\frac{2R}{t^2+R^2}`$, with $`\int W_R=2\pi`$, and $`S_D(\omega)=1-2i\Delta G_D(i\omega)`$.

**Proposition 17.** For every $`D\gt 0`$, $`R\gt 0`$

```math
\Big|E_D\big[e^{i\int n_\uparrow(t)W_R(t)dt}\big]-2R\int_0^\infty e^{-2R\omega}S_D(\omega)d\omega\Big|\le e^{4\Delta/D}-1.
```

*Proof.* Work first at finite $`\beta`$ with $`W(t)=\sum_{j\in\mathbb Z}W_R(t+j\beta)`$, $`\int_0^\beta W=2\pi`$, $`\alpha'=W`$. Set $`c=\pi R/\beta`$. Then $`e^{i\alpha(t)}=-\sin(\frac{\pi t}\beta-ic)/\sin(\frac{\pi t}\beta+ic)`$.

*Step 1.* In the expansion in $`K`$ the path $`n_\uparrow`$ is 1 from each $`d_\uparrow^*(t)`$ to the next $`d_\uparrow(t')`$. So $`e^{i\int n_\uparrow W}=\prod e^{i\alpha(t')-i\alpha(t)}`$ over the vertices (if there is no vertex, the factor is $`1`$ since $`\int W=2\pi`$). Hence $`E_\beta[e^{i\int n_\uparrow W}]=Z[K^\alpha]/Z[K]`$, where the kernel of the up spin is $`K^\alpha(t,t')=K(t-t')e^{i\alpha(t')-i\alpha(t)}`$ and the one of the down spin is unchanged.

*Step 2.* (This is the imaginary time form of a fact of Keeling, Klich and Levitov, see Section 10.) For $`D=\infty`$ the kernel would be $`K_\infty(\tau)=\frac{\Delta}{\beta\sin(\pi\tau/\beta)}`$. With $`a=\pi t/\beta`$, $`a'=\pi t'/\beta`$ the identity $`\sin(a'-ic)\sin(a+ic)-\sin(a'+ic)\sin(a-ic)=-i\sinh(2c)\sin(a-a')`$ gives

```math
K_\infty(t-t')(e^{i\alpha(t')-i\alpha(t)}-1)=\varrho_1(t,t'):=-\frac{i\Delta\sinh2c}{\beta}\,\frac1{\sin(a-ic)}\,\frac1{\sin(a'+ic)},
```

a kernel of rank one. So $`K^\alpha=K+\varrho_1+\varsigma`$ with $`\varsigma=(K-K_\infty)(e^{i\alpha(t')-i\alpha(t)}-1)`$.

*Step 3.* $`Z[K+\varrho_1]/Z[K]=\sum_m\frac1{m!}\int\prod_{i\le m}\varrho_1(t_i,t_i')\langle T\prod_id_\uparrow^*(t_i)d_\uparrow(t'_i)\rangle`$. For $`m\ge2`$ the terms vanish, because $`\prod\varrho_1`$ is symmetric and the correlation is antisymmetric in the $`t_i`$. For $`m=1`$ use $`G_\beta(\tau)=-\langle Td(\tau)d^*(0)\rangle=\frac1\beta\sum_ne^{-i\omega_n\tau}G_\beta(i\omega_n)`$, so $`\langle Td^*(t)d(t')\rangle=-\langle Td(t')d^*(t)\rangle=G_\beta(t'-t)`$. Use also $`\frac1{\sin(a-ic)}=2i\sum_{n\ge0}e^{-i\omega_nt-\omega_nR}`$ and its complex conjugate $`\frac1{\sin(a'+ic)}=-2i\sum_{n\ge0}e^{i\omega_nt'-\omega_nR}`$ (at $`t'`$ in place of $`t`$). The integrals over $`t`$ and $`t'`$ keep only equal frequencies and give $`\iint\varrho_1(t,t')G_\beta(t'-t)\,dtdt'=-4i\Delta\sinh(2c)\sum_{n\ge0}e^{-2\omega_nR}G_\beta(i\omega_n)`$. Finally use $`\sum_{n\ge0}e^{-2\omega_nR}=1/(2\sinh2c)`$. The result is

```math
\frac{Z[K+\varrho_1]}{Z[K]}=1-4i\Delta\sinh(2c)\sum_{n\ge0}e^{-2\omega_nR}G_\beta(i\omega_n)=2\sinh(2c)\sum_{n\ge0}e^{-2\omega_nR}[1-2i\Delta G_\beta(i\omega_n)].
```

*Step 4.* $`Z[K+\varrho_1]=Z[K^\alpha-\varsigma]`$. Expand in $`-\varsigma`$ around $`K^\alpha`$. The correlations with kernel $`K^\alpha`$, divided by $`Z[K]`$, are thermal traces with kernel $`K`$ and the insertion of $`T\exp(i\int Wn_\uparrow)`$ and of operators $`d,d^*`$. The insertions have norm at most 1, so by Hölder's inequality these correlations are at most 1. Hence $`|Z[K^\alpha-\varsigma]-Z[K^\alpha]|/Z[K]\le e^{\|\varsigma\|_1}-1`$ with $`\|\varsigma\|_1=\iint|\varsigma|`$. For $`0\lt \tau\lt \beta`$, $`0\le K_\infty(\tau)-K(\tau)=g^2\int_{|k|\gt D}\frac{e^{-k\tau}}{1+e^{-\beta k}}dk\le g^2\big[\frac{e^{-D\tau}}\tau+\frac{e^{-D(\beta-\tau)}}{\beta-\tau}\big]`$. The phase factor minus 1 is at most the integral of $`W`$ over the arc from $`t'`$ to $`t`$ and also at most the integral over the complementary arc, since $`\int W=2\pi`$. The integral over $`t'`$ of the integral of $`W`$ over an arc of length $`\tau`$ is $`2\pi\tau`$. So $`\|\varsigma\|_1\le g^2\cdot2\cdot2\pi\int_0^\infty e^{-D\tau}d\tau=4\Delta/D`$.

*Step 5.* Let $`\beta\to\infty`$. Expanding the exponential, $`E_\beta[e^{i\int n_\uparrow W}]`$ is an absolutely convergent series of integrals of $`E_\beta[\prod n_\uparrow(t_i)]`$ against $`\prod W(t_i)`$, and $`W\to W_R`$ in $`L^1`$ (on $`[-\beta/2,\beta/2]`$). So it converges to $`E_D[e^{i\int n_\uparrow W_R}]`$ by Proposition 13. The sum in Step 3 is a Riemann sum with uniformly bounded terms (Lemma 14) and converges to $`2R\int_0^\infty e^{-2R\omega}S_D(\omega)d\omega`$. ∎

## 9. Proof of the Theorem

**(a)** The statements at finite $`D`$ are Lemma 1 and Proposition 13. By Proposition 16 and the expansion of the exponential, $`E_D[e^{i\int n_\uparrow W_R}]`$ converges as $`D\to\infty`$ for every $`R\gt 0`$, and so does $`\int_0^\infty e^{-2R\omega}S_D(\omega)d\omega`$ by Proposition 17. By Lemma 14 the functions $`z\mapsto G_D(z)`$ are bounded by $`1/\mathrm{Im}z`$ on the upper half plane, and on $`z=i\omega`$ they are bounded by a constant uniformly in $`D\ge D_0`$, $`\omega\gt 0`$. By Montel's theorem every sequence $`D_j\to\infty`$ has a subsequence along which $`G_{D_j}(z)`$ converges locally uniformly. The Laplace transforms of two such limits on the imaginary axis agree for all $`R\gt 0`$, so the limits agree. Hence $`G(z)=\lim_DG_D(z)`$ exists for $`\mathrm{Im}z\gt 0`$. By Lemma 14 and $`\Lambda_D(z)\to-i\Delta`$,

```math
G(z)^{-1}=z-\varepsilon+i\Delta-\Sigma(z),\qquad\mathrm{Im}\,\Sigma(z)\le0,\qquad|\Sigma(z)|\le U+\frac{U^2}{4\mathrm{Im}z}.\tag{9.1}
```

(The $`\Sigma_D(z)`$ are locally bounded, so $`G_D^{-1}`$ is locally bounded and $`G\ne0`$.) At $`z=i\omega`$ this $`\Sigma`$ is the one of the Theorem.

**(b), (c), (d)** Let $`\mathcal S(z)=1-2i\Delta G(z)`$. With $`G^{-1}=X+iY`$, $`Y\ge\Delta`$ by (9.1), and $`|\mathcal S|=\frac{|X+i(Y-2\Delta)|}{|X+iY|}\le1`$. Let $`D\to\infty`$ in Proposition 17:

```math
2R\int_0^\infty e^{-2R\omega}\mathcal S(i\omega)d\omega=\lim_{D\to\infty}E_D[e^{i\int n_\uparrow W_R}].\tag{9.2}
```

As $`W_R`$ is even and decreasing in $`|t|`$, $`\int n_\uparrow W_R=\int_0^\infty(-W_R'(T))\int_{-T}^Tn_\uparrow(t)dt\,dT`$, so by Proposition 16

```math
E_D\Big|\int n_\uparrow W_R-2\pi n_D\Big|\le\int_0^\infty(-W'_R(T))\,2T\zeta(2T)\,dT=\int_0^\infty(-W_1'(q))\,2q\,\zeta(2qR)\,dq,
```

which tends to 0 as $`R\to\infty`$, uniformly in $`D\ge D_0`$ ($`\zeta\le1`$ and $`\int_0^\infty(-W_1'(q))2q\,dq=2\pi`$). So the right side of (9.2) tends to $`e^{2\pi in}`$ as $`R\to\infty`$.

Consider $`\mathcal S_\lambda(z)=\mathcal S(\lambda z)`$ for $`\lambda\downarrow0`$. These functions are analytic and bounded by 1 in $`\mathrm{Im}z\gt 0`$. Let $`\mathcal S_0`$ be a locally uniform limit along a sequence $`\lambda_j\to0`$. By (9.2) with $`R/\lambda_j`$ in place of $`R`$, $`2R\int_0^\infty e^{-2R\omega}\mathcal S_0(i\omega)d\omega=e^{2\pi in}`$ for every $`R\gt 0`$. So $`\mathcal S_0\equiv e^{2\pi in}`$. All limit points agree, and therefore

```math
1-2i\Delta G(i\omega)\to e^{2\pi in}\qquad(\omega\downarrow0).\tag{9.3}
```

By Proposition 2(iii) $`n_D`$ lies between the free occupations with levels $`\varepsilon+U`$ and $`\varepsilon`$. For a free level $`e`$ the occupation is $`\frac12+\frac1\pi\mathrm{Re}\int_0^\infty G_e(i\omega)d\omega\to N(e)`$ as $`D\to\infty`$, by (3.1) and dominated convergence ($`|\mathrm{Re}\,G_e|\le|e||G_e|^2`$). So $`0\lt N(\varepsilon+U)\le n\le N(\varepsilon)\lt 1`$ and $`e^{2\pi in}\ne1`$. By (9.3) $`G(i0^+)=\frac{1-e^{2\pi in}}{2i\Delta}\ne0`$. As $`\frac1{1-e^{i\vartheta}}=\frac12+\frac i2\cot\frac\vartheta2`$,

```math
\frac1{G(i0^+)}=i\Delta-\Delta\cot(\pi n),\qquad\Sigma(i0^+)=-\varepsilon+i\Delta-\frac1{G(i0^+)}=-\varepsilon+\Delta\cot(\pi n)\in\mathbb R.
```

So the limit exists and $`\mathrm{Im}\,\Sigma(i0^+)=0`$. Finally $`\cot(\pi n)=(\varepsilon+\mathrm{Re}\,\Sigma(i0^+))/\Delta`$ and $`0\lt n\lt 1`$ give $`\pi n=\frac\pi2-\arctan\frac{\varepsilon+\mathrm{Re}\,\Sigma(i0^+)}\Delta`$. ∎

*Check of the orientation.* For $`U=0`$, $`1-2i\Delta G(i0^+)=(\varepsilon+i\Delta)/(\varepsilon-i\Delta)=e^{2i\arg(\varepsilon+i\Delta)}`$ and $`\arg(\varepsilon+i\Delta)=\pi N(\varepsilon)`$, in agreement with (9.3).

## 10. Relation to earlier results, and scope

*Langreth 1966 and earlier.* J. S. Langer and V. Ambegaokar (Phys. Rev. 121, 1090 (1961)) derived a Friedel rule for interacting electrons in a periodic potential. The rule for the Anderson model goes back to D. C. Langreth, Phys. Rev. 150, 516 (1966), whose abstract says that it holds when all many-body correlations are taken into account. Both papers were read only in the abstract. We use the presentation of A. Georges (C. R. Physique 17, 430 (2016), Appendix B). It starts from the frequency derivative of $`\log G`$ on the real axis. In our own rewriting, the density is $`\frac1{2\pi}\int d\omega\,G(1-\partial\Sigma)`$ plus $`\frac1{2\pi}\int d\omega\,G\,\partial\Sigma`$, and the argument needs that the second integral vanishes and that $`\mathrm{Im}\,\Sigma(i0^+)=0`$. The second integral vanishes if a Luttinger-Ward functional $`\Phi`$ with $`\Sigma=\delta\Phi/\delta G`$ exists and is regular. Georges sets the possibility of an anomaly aside. His text does not treat the existence of the limits. The proof above does not use a functional. It replaces the functional by an exact identity between $`G`$ and the full counting statistics of the occupation path (Proposition 17), and it derives $`\mathrm{Im}\,\Sigma(i0^+)=0`$ from the law of large numbers. With the Theorem at hand, the vanishing of the Luttinger integral in this model is a consequence.

*The sign-free chain (Sections 1.3 and 2).* The open chain with positive hoppings, the gauge step and the absence of signs in the occupation basis are known for this model from J. Yoo, S. Chandrasekharan, R. K. Kaul, D. Ullmo and H. U. Baranger (J. Phys. A 38, 10307 (2005), arXiv:cond-mat/0412771). New here are the order in the heights, the association with and without insertions, and the comparison with free laws.

*Lorentzian phases (Proposition 17, Step 2).* J. Keeling, I. Klich and L. S. Levitov (Phys. Rev. Lett. 97, 116403 (2006), arXiv:cond-mat/0604017) showed that a Lorentzian pulse with phase increase $`2\pi`$ acts between empty and filled states as a rank one matrix. Step 2 is the imaginary time form of this fact. New here are the relation to $`1-2i\Delta G`$ of the interacting impurity and the error bound at finite $`D`$.

*Order and uniqueness (Lemma 10).* That association together with a continuous magnetization gives a unique state is the method of J. L. Lebowitz and A. Martin-Löf for Ising systems (Commun. Math. Phys. 25, 276 (1972)), which we cite from its abstract. Here it is carried out with tilted pressures.

*Related rigorous results on moments.* For the spin-boson model H. Spohn (Commun. Math. Phys. 123, 277 (1989), cited after V. Betz, B. Hinrichs, M. Kraft and S. Polzer, arXiv:2501.19362) studied the limit $`\beta\to\infty`$ in a field that is then removed, and found a transition in the coupling. M. Aizenman, J. T. Chayes, L. Chayes and C. M. Newman (1988) treat the jump of the magnetization in $`1/r^2`$ Ising chains. G. Benfatto, G. Gallavotti and I. Jauslin (arXiv:1506.04381) prove a Kondo effect in a hierarchical model. These results are about other models and do not contain Theorem 7. In the Anderson model with $`U\gt 0`$ and finite $`D`$ the weight of the paths is a determinant and not a pair interaction, so they do not apply directly.

*Systems without interaction.* For the scattering of one electron by a potential the sum rule is a theorem (math-ph/0508030, arXiv:1111.5939). These results concern systems without interaction.

*Finite systems.* Positivity arguments for the ground state spin of an impurity coupled to a finite reservoir are known (cond-mat/0601274 for the Kondo model). They do not control the infinite bath, where a moment could reappear. Theorem 7 excludes this. For $`\Delta=0`$ and $`-U\lt \varepsilon\lt 0`$ it is false.

*Hypotheses.* The proof uses $`U\ge0`$ (order), $`\Delta\gt 0`$ (Lemma 3, $`2\theta\lt 1`$), spin symmetry at zero field, and the flat symmetric band with chemical potential 0. Nothing is claimed for $`U\lt 0`$, a magnetic field, other band shapes, more orbitals, or about rates: the proof gives no rate for $`\omega\to0`$ and no Fermi liquid expansion of $`\Sigma`$.

*Standard facts used without proof:* the FKG theorem on finite distributive lattices, the existence of monotone couplings (Strassen), Hölder's inequality for traces, Wick's theorem, the convergence theorem for resolvents and unitary groups (Trotter and Kato), the theorems of Helly, Montel, Riesz and Lévy, Laplace's integrals for $`P_j,Q_j`$ and Bernstein's inequality for $`P_j`$.
