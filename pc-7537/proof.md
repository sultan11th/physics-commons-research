# Uniform boundedness of the coupled linear perturbations of the Durgut-Kunduri solitons

## 0. Setting and theorem

**Theory.** Five-dimensional gauged supergravity with $`N`$ Abelian vectors, in the conventions of arXiv:2111.06831, section 2.1. The constants $`C_{IJK}`$ satisfy the symmetric space condition, $`X_I=\frac16C_{IJK}X^JX^K`$, $`X_IX^I=1`$, $`Q_{IJ}=\frac92X_IX_J-\frac12C_{IJK}X^K`$, and the potential is $`\mathcal V=27C^{IJK}\bar X_I\bar X_JX_K`$. We set $`g=1`$. This is no restriction, because $`ds^2\to g^{-2}ds^2`$, $`A^I\to g^{-1}A^I`$ maps solutions with $`g=1`$ to solutions with coupling $`g`$.

**Background.** Let $`P(y)=y^3+\alpha_2y^2+\alpha_1y+\alpha_0`$ be the cubic of the solution with charges $`q_I`$ (written $`\mathfrak q_I`$ in the source), with $`\alpha_i\gt 0`$ and the smoothness condition $`\alpha_1=\alpha_0`$. We assume that the AdS$`_5`$ vacuum of the theory has no ghosts, that is, $`Q_{IJ}(\bar X)`$ is positive definite. By Lemma 0 this is the same as positivity of $`Q_{IJ}`$ along the whole background. For $`U(1)^3`$ it is automatic. The spacetime is $`\mathbb R_T\times\Sigma`$. The slice $`\Sigma`$ is $`\mathbb{CP}^2`$ minus a point, that is, a disc bundle over the bolt $`S^2`$ at $`y=0`$.

Let $`\sigma_1,\sigma_2,\sigma_3=d\psi+\cos\theta\,d\phi`$ be the left-invariant forms of $`S^3`$ with $`d\sigma_3=-\sigma_1\wedge\sigma_2`$ and cyclic, and $`X_1,X_2,X_3`$ the dual fields, $`[X_1,X_2]=X_3`$. Write $`U=P^{-1/3}`$, $`f_0=yU`$, $`W=\bar X_IX^I`$, $`B=y^2+\alpha_2y+\alpha_0`$. Then

- $`g=b^2(\sigma_1^2+\sigma_2^2)+a^2\sigma_3^2+d\rho^2`$ on $`\Sigma`$, $`4b^2=1/(\alpha_0U)`$, $`4a^2=4b^2-U^2`$, $`dy/d\rho=4\alpha_0\mathcal N a`$,
- lapse $`\mathcal N`$ with $`\mathcal N^2=P^{1/3}(y^2+(\alpha_2+\alpha_0)y+\alpha_0)/(\alpha_0B)`$, shift $`\beta=\omega X_3`$ with $`\omega=-2\alpha_0/B`$,
- $`A^I=UX^I(\frac12\sigma_3+y\,dT)`$ up to gauge, and $`X_I=U(\bar X_Iy+q_I)`$.

The isometry group of the slice data contains $`SU(2)_L`$ (generators $`L_i`$, commuting with all $`X_a`$) and $`U(1)_R`$ (generator $`X_3`$).

**Perturbations.** All perturbations of the metric, the gauge fields and the scalars are allowed. Boundary sources are fixed, and gauge parameters vanish at infinity. The data space $`\hat X`$, the energy norm, the gauge directions and the notion of solution are defined in section 2. The norm is an $`\mathcal N`$-weighted $`H^1\times L^2`$ norm of (metric, scalars, potentials) and their momenta on the slices $`T=`$ const. It is nondegenerate at every point of $`\Sigma`$, also on the evanescent ergosurface $`y=\cos\theta`$.

**Theorem.** For every soliton of the family there is a constant $`C`$, depending only on the background, such that every solution of the linearized constraint and evolution equations with data in $`\hat X`$ satisfies

```math
\|[u(T)]\|\le C\,\|[u(0)]\|\qquad\text{for all }T\in\mathbb R .
```

Here $`[u]`$ is the class of $`u`$ modulo pure gauge perturbations and $`\|\cdot\|`$ is the quotient of the energy norm. The same bound holds after the further quotient by the stationary variations of the solution parameters. So there is no amplification by arbitrarily large factors.

The idea is as follows. The field $`\partial_T`$ is timelike everywhere and is the average of two Killing fields $`V,V'`$ that are both squares of Killing spinors. Each of $`V,V'`$ becomes null somewhere. A second-order Witten-Nester identity shows that the conserved quadratic energies of $`V`$ and $`V'`$ are nonnegative. So the energy of $`\partial_T`$ is nonnegative. Since $`\partial_T`$ is timelike, this energy also controls the full norm up to a compact error. Its kernel is then finite-dimensional and can be computed. It is spanned by two rotations of the solution and is not degenerate for the symplectic form, which excludes linear growth.

**Lemma 0 (kinetic matrix).** $`Q_{IJ}`$ is positive definite at every point of the background, including the bolt, if and only if $`Q_{IJ}(\bar X)`$ is positive definite.

*Proof.* By the symmetric space condition $`Q_{IJ}`$ has the inverse $`2X^IX^J-6C^{IJK}X_K`$ wherever $`X_IX^I=1`$ ((6) of arXiv:2111.06831). So $`\det Q_{IJ}\neq0`$ along the background. The scalars $`X^I`$ are continuous functions of $`y\in[0,\infty]`$, because $`P\gt 0`$, and $`X^I\to\bar X^I`$ for $`y\to\infty`$. So the eigenvalues of $`Q_{IJ}`$ depend continuously on $`y`$ and never vanish, and the signature is the same for all $`y\in[0,\infty]`$. $`\square`$

The source assumes $`\mathfrak q_I\gt 0`$ and $`C_{IJK}\ge0`$. This alone does not imply the hypothesis. Take $`N=3`$ with $`C_{122}=C_{133}=1`$ and permutations, all other components zero. The symmetric space condition holds. With $`\bar X^I=1`$ and $`\mathfrak q_I=3\bar X_I=1`$ the cubic is $`(y+3)^3`$, so $`\alpha_0=\alpha_1=27`$ and the soliton is smooth. But $`Q_{IJ}(\bar X)w^Iw^J=-1`$ for $`w=(0,1,-1)`$, so this theory has a ghost already in its vacuum (exact check in part 3). Such theories are excluded. In them the kinetic energy of the perturbations of AdS$`_5`$ itself is not positive. So the hypothesis is a condition on the theory and not on the soliton.

## 1. Facts about the background

**Frames and spinors.** Use the frame $`e_1=X_1/b`$, $`e_2=X_2/b`$, $`e_3=X_3/a`$, $`e_4=\partial_\rho`$ and Hermitian $`\gamma^1,\dots,\gamma^4`$ with $`(\gamma^i)^2=1`$. Put $`\gamma^0=-i\gamma^1\gamma^2\gamma^3\gamma^4`$, so $`(\gamma^0)^2=-1`$. For data $`(g,K,A,E,X,\pi)`$ on a slice write $`n`$ for the unit normal, $`K=\frac12\mathcal L_ng`$, $`E^I_i=F^I(n,e_i)`$, $`\pi^I=-n(X^I)`$, $`\mathfrak F=X_IF^I`$, $`F^I_\perp=F^I-X^I\mathfrak F`$, $`\bar X^I_\perp=Q^{IJ}\bar X_J-\frac23X^IW`$. Define

```math
D_i=\nabla_i+\tfrac12K_{ik}\gamma^k\gamma^0-\tfrac{3i}2\bar X_IA^I_i+\tfrac12W\gamma_i+\tfrac i8\mathfrak F_{ab}(\gamma_i{}^{ab}-4\delta_i^a\gamma^b),
```

```math
\Lambda^I=\tfrac12\gamma^i\partial_iX^I-\tfrac12\pi^I\gamma^0-\tfrac i4F^I_{\perp ab}\gamma^{ab}-\tfrac32\bar X^I_\perp .
```

In sums over $`a,b`$ the index $`0`$ is included, with the sign convention fixed in `verify.py` (functions `FA`, `slash`). We write $`|\Lambda\epsilon|^2=Q_{IJ}(\Lambda^I\epsilon)^\dagger\Lambda^J\epsilon`$.

**Lemma 1.** (a) There are two smooth global spinors $`\epsilon_1,\epsilon_2`$, a doublet of $`SU(2)_L`$, with $`D_i\epsilon_a=0`$ and $`\Lambda^I\epsilon_a=0`$. They are sections of $`S^c`$, the spinor bundle of $`\Sigma`$ twisted by the line bundle on which $`\frac32\bar X_IA^I`$ is a connection.
(b) For $`c\in\mathbb C^2`$ with $`|c|=1`$ and $`\epsilon_c=c_a\epsilon_a`$ put $`N_c=\epsilon_c^\dagger\epsilon_c`$, $`\beta_c^i=\epsilon_c^\dagger\gamma^i\gamma^0\epsilon_c`$, $`f_c=\epsilon_c^\dagger i\gamma^0\epsilon_c`$. Then $`N_c=\mathcal N`$, and $`V_c=N_cn+\beta_c=\partial_T-2\,\hat n\cdot L`$, where $`\hat n\in S^2`$ is the direction of $`c`$. Moreover $`f_c=f_0+\hat n\cdot\vec f`$, where $`\vec f`$ has length $`U`$ and points along the radial direction of the $`S^2`$ of $`(\theta,\phi)`$.
(c) $`\mathcal N^2-|\beta|^2=f_0^2+4b^2\gt 0`$, and $`\sup_\Sigma|\beta|/\mathcal N\lt 1`$.

*Proof.* In the frame above write $`\epsilon_a=\sum_bD_{ab}(h)\eta_b(\rho)`$, where $`D`$ is the two-dimensional representation matrix of $`h\in SU(2)`$. The fields $`X_a`$ act on it by right multiplication with $`t_a=-\frac i2\tau_a`$. Take

```math
\eta_1=(p,-p,-is,-is),\qquad\eta_2=(-u,-u,iv,-iv),
```

$`4p^2=\mathcal N-f_0-U`$, $`4s^2=\mathcal N+f_0+U`$, $`4u^2=\mathcal N-f_0+U`$, $`4v^2=\mathcal N+f_0-U`$, with nonnegative roots for $`p,s,u,v`$. The equations $`D_i\epsilon_a=0`$, $`i=1,\dots,4`$, and $`\Lambda^I\epsilon_a=0`$ are then identities in $`y,\alpha_0,\alpha_2`$. They are verified exactly for every such cubic in `verify.py`, part 2. The gravitino equations contain the scalars only through $`X_IF^I=d(U(\frac12\sigma_3+y\,dT))`$ and $`W=\frac13P'P^{-2/3}`$, so they depend on $`P`$ only. In the gaugino equations every term is a multiple of $`\bar X_\perp^I`$, because $`dX^I/dy=-\frac32U\bar X^I_\perp`$. This last relation follows from $`dX_I/dy=U(\bar X_I-X_IW)=UQ_{IJ}\bar X^J_\perp`$ and $`dX_I=-\frac23Q_{IJ}dX^J`$.

Smoothness. On $`\Sigma`$ minus the bolt the $`\epsilon_a`$ are parallel for the connection $`D`$, which is smooth on $`S^c`$ over all of $`\Sigma`$. A parallel section on the complement of a surface extends smoothly if it is single-valued around small loops. At the bolt $`\frac32\bar X_IA^I=\frac14\sigma_3`$ for all charges, since $`W U=\alpha_0/(3\alpha_0)=\frac13`$ there. Around a small loop $`\psi\in[0,4\pi]`$ the gauge holonomy is therefore $`e^{i\pi}=-1`$. It cancels the sign of the spin lift of the rotating frame $`(e_3,e_4)`$. So $`S^c`$ is a spin$`^c`$ spinor bundle, it exists for all allowed real charges, and $`\epsilon_a`$ are smooth on it.

(b) With $`4ps=a(\omega+2)`$, $`4uv=a(2-\omega)`$, $`pv+su=b`$ and $`p^2+s^2=u^2+v^2=\mathcal N/2`$ one reads off all bilinears. The matrix $`N_{ab}`$ is $`\mathcal N\delta_{ab}`$, $`f_{ab}=\mathrm{diag}(f_0+U,f_0-U)`$ and $`\beta_{ab}`$ has $`3`$-components $`a(\omega\pm2)`$ and off-diagonal $`1,2`$-components of size $`2b`$ in the basis $`\eta_b`$. Conjugation with $`D(h)`$ turns this into the statement. (c) The first identity is exact (part 2). The supremum is below one because $`|\beta|/\mathcal N\lt 1`$ pointwise and $`|\beta|=O(\mathcal N^{-3})`$ at infinity. $`\square`$

**Asymptotics.** $`\mathcal N\to\infty`$ at infinity. In powers of $`x^2=1/y\sim\mathcal N^{-2}`$ the slice data have smooth expansions whose leading term is the static slice of AdS$`_5`$. In orthonormal frames, with the same rates for all covariant derivatives (rates of the components checked in part 3),

```math
|\beta|=O(\mathcal N^{-3}),\quad K=O(\mathcal N^{-4}),\quad B^I,E^I=O(\mathcal N^{-3}),\quad X^I-\bar X^I,\ dX^I=O(\mathcal N^{-2}),
```

```math
\mathrm{Ric}_g=-3g+O(\mathcal N^{-2}),\quad\nabla\nabla\mathcal N=\mathcal Ng+O(\mathcal N^{-1}),\quad|d\mathcal N|^2=\mathcal N^2+O(1).
```

The sectional curvatures of $`g`$ are $`-1+O(\mathcal N^{-2})`$. Near infinity we use the coordinate $`\log\mathcal N`$. The area of its level sets is $`J\sim\mathrm{const}\cdot\mathcal N^3`$.

Also $`\mathrm{tr}K=0`$, since $`K=-\mathcal L_\beta g/(2\mathcal N)`$ and $`\beta`$ is Killing for $`g`$ up to the factor $`\omega(\rho)`$ with $`\beta(\rho)=0`$. The only component of $`K`$ is $`K_{34}=-2\alpha_0a^2\,d\omega/dy`$.

**Lemma 2.** $`v_0:=|K|^2+\mathrm{Ric}_5(n,n)`$ is bounded below by a positive constant and tends to $`4`$.

*Proof.* The Einstein equation gives $`\mathrm{Ric}_5(n,n)=Q(\frac23|E|^2+\frac16B_{ij}B_{ij})+Q(\pi,\pi)+\frac23\mathcal V`$. From $`P=\frac92C^{IJK}z_Iz_Jz_K`$ with $`z_I=\bar X_Iy+q_I`$ we get $`P''=27C^{IJK}\bar X_I\bar X_Jz_K`$. Hence $`\mathcal V=P''P^{-1/3}=(6y+2\alpha_2)P^{-1/3}\gt 0`$, with limit $`6`$. $`\square`$

## 2. Hamiltonian form, spaces, solutions

**Data.** A perturbation of the slice data is $`u=(h,p,a,d,\varphi,\varpi)`$. Here $`h=\delta g`$, $`p=\delta P/\sqrt g`$ with $`P^{ij}=\sqrt g(K^{ij}-Kg^{ij})`$, $`a^I=\delta A^I`$, $`d_I=\delta\mathcal D_I/\sqrt g`$ with $`\mathcal D^i_I=2\sqrt gQ_{IJ}E^{Ji}`$, $`\varphi^I=\delta X^I`$ (tangent to the scalar manifold), and $`\varpi`$ is the perturbation of the scalar momentum divided by $`\sqrt g`$. We write $`b^I=da^I`$ for the perturbed field strength. There is no confusion with the metric function $`b`$, which only appears in sections 1 and 6.

**Constraint functional.** For $`\zeta=(f,\xi,\lambda^I)`$ (lapse, shift, electric potential) let

```math
\mathcal H_\zeta=\int_\Sigma\sqrt g\,\big[-f\,H-2\xi^iM_i-2\lambda^IG_I\big],
```

```math
H=R-|K|^2+(\mathrm{tr}K)^2-Q(E\cdot E+\tfrac12B_{ij}B_{ij})-Q(\pi\pi+\nabla X\cdot\nabla X)+2\mathcal V,
```

```math
M_i=\nabla^jK_{ij}-\nabla_i\mathrm{tr}K+Q(\pi,\nabla_iX)-Q(B_{ij},E_j),\qquad G_I=\nabla_i(Q_{IJ}E^{Ji})-\tfrac1{16}C_{IJK}\varepsilon^{ijkl}B^J_{ij}B^K_{kl}.
```

These are the Hamiltonian, momentum and Gauss constraints of the action (3) of arXiv:2111.06831, for the orientation that agrees with its Chern-Simons sign. In $`4+1`$ form that action reads

```math
S=\int dT\Big(\int_\Sigma P^{ij}\dot g_{ij}+\mathcal D_I\cdot\dot A^I+p_X\dot X+\vartheta_A(\dot A)-\mathcal H_\zeta\Big),
```

where $`\zeta`$ is the lapse, shift and potential $`A_T`$. The one-form $`\vartheta`$ comes from $`-\frac16C_{IJK}F^IF^JA^K=-\frac12C_{IJK}A_T^I\,dT\wedge\hat F^J\wedge\hat F^K+(\text{terms }C\,\hat A\wedge\hat F\wedge dT\wedge\dot{\hat A})`$ up to total derivatives. Explicitly $`\vartheta_A(\dot A)=\frac13C_{IJK}\int_\Sigma A^I\wedge F^J\wedge\dot A^K`$. Its exterior derivative is $`C_{IJK}\int_\Sigma F^I\wedge\delta_1A^J\wedge\delta_2A^K`$, after one integration by parts. So the field equations are Hamilton's equations for the symplectic form

```math
\Omega(u_1,u_2)=\int_\Sigma\big(p_1\cdot h_2-p_2\cdot h_1+d_1\cdot a_2-d_2\cdot a_1+\varpi_1\varphi_2-\varpi_2\varphi_1\big)\sqrt g+c_0\,C_{IJK}\int_\Sigma F^I\wedge a_1^J\wedge a_2^K,\qquad c_0=1 .
```

Here $`\Sigma`$ carries the orientation of $`\varepsilon^{ijkl}`$. The Gauss constraint gives the same value. For $`\zeta=(0,0,\lambda)`$ the Chern-Simons part of $`\mathcal H_\zeta`$ is $`\frac18C_{IJK}\int\lambda^I\varepsilon^{ijkl}B^J_{ij}B^K_{kl}\sqrt g=\frac12C_{IJK}\int\lambda^IF^J\wedge F^K`$. Its variation is $`C_{IJK}\int\lambda^IF^J\wedge da^K=C_{IJK}\int F^I\wedge a^J\wedge d\lambda^K`$, which is the last term of $`\Omega(u,\gamma(\zeta))`$ with $`c_0=1`$. The proof below uses only that $`c_0`$ is a constant and that $`F^I`$ is bounded.
Let $`\gamma(\zeta)`$ be the infinitesimal gauge transformation of the background data with parameter $`\zeta`$ (normal displacement $`f`$, diffeomorphism $`\xi`$, gauge function). Let $`\mathfrak c(u)`$ be the linearized constraints, $`\langle\mathfrak c(u),\zeta\rangle=D\mathcal H_\zeta(u)`$. Then for compactly supported smooth $`u`$ or $`\zeta`$

```math
\langle\mathfrak c(u),\zeta\rangle=\Omega(u,\gamma(\zeta)).\tag{2.1}
```

Let $`\zeta_T=(\mathcal N,\beta,f_0X^I)`$ be the background values. The linearized evolution is

```math
\dot u=\mathcal L_Tu+\gamma(\zeta),\qquad D^2\mathcal H_{\zeta_T}(u,v)=\Omega(u,\mathcal L_Tv),\tag{2.2}
```

with arbitrary perturbations $`\zeta`$ of lapse, shift and potential. Define the energy

```math
\mathcal E(u,v)=\tfrac12D^2\mathcal H_{\zeta_T}(u,v),\qquad\mathcal E(u)=\mathcal E(u,u).
```

**Norms.** For $`s\in\mathbb R`$ let $`L^2_s`$ have the norm $`\int\mathcal N^s|\cdot|^2\sqrt g`$, let $`H^k_s`$ be the corresponding Sobolev spaces with covariant derivatives, and let $`H^{-1}_{-s}`$ be the dual of $`H^1_s`$ under the $`L^2`$ pairing. $`C_c^\infty(\Sigma)`$ is dense in all of them. Put

```math
\|u\|^2=\|h\|^2_{H^1_1}+\|p\|^2_{L^2_1}+\|a\|^2_{L^2_1}+\|da\|^2_{L^2_1}+\|d\|^2_{L^2_1}+\|\varpi\|^2_{L^2_1}+\|\varphi\|_*^2,
```

```math
\|\varphi\|_*^2=\int\Big(\mathcal N\,|\nabla\varphi+2\varphi\,d\log\mathcal N|^2+\frac{\mathcal N}{1+(\log\mathcal N)^2}|\varphi|^2\Big)\sqrt g .
```

Let $`\mathbf X`$ be the completion of the smooth compactly supported $`u`$ in this norm. The twisted derivative is needed since the scalars have mass squared $`-4`$, so they fall off like $`\mathcal N^{-2}`$ (the source, with falloff $`\mathcal N^{-2}\log\mathcal N`$, has infinite norm). Modes with fixed sources have $`h=O(\mathcal N^{-4})`$, $`a=O(\mathcal N^{-3})`$, $`\varphi=O(\mathcal N^{-2})`$ in orthonormal frames and lie in $`\mathbf X`$. For $`\varphi=\mathcal N^{-2}\chi`$ with bounded $`\chi`$ and $`d\chi=O(\mathcal N^{-1})`$, the cutoffs $`\kappa(\log\mathcal N/R)`$ show this, since $`\int_R^{2R}R^{-2}d\log\mathcal N\to0`$.

The gauge parameters live in $`\mathbf Z=H^1_{-1}`$ (all three components). By (2.1) and the decay rates, $`|\Omega(u,\gamma(\zeta))|\le C\|u\|\|\zeta\|_{\mathbf Z}`$. So $`\mathfrak c:\mathbf X\to\mathbf Z^*`$ is bounded and (2.1) holds for all $`u\in\mathbf X`$, $`\zeta\in\mathbf Z`$. Also $`\Omega`$ is bounded on $`\mathbf X`$, because $`\mathcal N`$ is bounded below and $`|\int\varpi\varphi|\le\|\varpi\|_{L^2_1}\|\varphi\|_{L^2_{-1}}`$. Put

```math
\mathbf X_0=\{u\in\mathbf X:\mathfrak c(u)=0\},\quad\mathbf W=\{\zeta\in\mathbf Z:\gamma(\zeta)\in\mathbf X\},\quad\mathbf Q=\mathbf X_0/\gamma(\mathbf W).
```

**Fluxes.** In $`\mathbf X`$ the perturbation $`a^I`$ is a global one-form, so $`\int_{S^2}\delta F^I=0`$. General perturbations also change the $`N`$ fluxes through the bolt. Let $`\kappa(\rho)`$ be a cutoff, $`1`$ near the bolt and $`0`$ for large $`\rho`$. The closed two-form $`\varpi_0=d(\kappa\sigma_3)`$ is smooth on $`\Sigma`$, compactly supported, invariant under $`SU(2)_L\times U(1)_R`$, and has nonzero integral over the bolt. Let $`\hat{\mathbf X}=\mathbf X\oplus\mathrm{span}\{\omega_1,\dots,\omega_N\}`$, where $`\omega_I`$ has $`\delta F^I=\varpi_0`$ and no other component. This is the full space of finite-energy perturbations, since $`H^2(\Sigma)`$ is one-dimensional. Gauge-covariant expressions such as $`\mathfrak c`$ and $`\mathcal L_T`$ contain $`a`$ only through $`da`$ and so are defined on $`\hat{\mathbf X}`$.

**Solutions.** A solution is a curve $`u(T)\in\hat{\mathbf X}`$ with $`\mathfrak c(u)=0`$ that satisfies (2.2) with $`\zeta(T)\in\mathbf W`$, and is differentiable in $`T`$ with $`\dot u\in\mathbf X`$. 

*Fixed sources.* We use the following definition. A smooth solution has fixed sources if, up to a gauge transformation with parameters in $`\mathbf W`$, it is near infinity in radial (Fefferman-Graham) gauge $`h(\partial_\rho,\cdot)=0`$, $`a(\partial_\rho)=0`$ and there, in orthonormal frames and together with its first derivatives in space and its $`T`$-derivatives, $`h=O(\mathcal N^{-4})`$, $`a=O(\mathcal N^{-3})`$ and $`\varphi=O(\mathcal N^{-2})`$ without a term $`\mathcal N^{-2}\log\mathcal N`$. The gauge matters, since a general gauge transformation changes these rates. This is the usual Dirichlet (reflecting) condition. In the expansion of arXiv:hep-th/0002230, (1.1) and (1.2), the boundary metric $`g_{(0)}`$ fixes all coefficients below order $`r^4`$, and the logarithmic coefficient is local in the sources. So a perturbation with $`\delta g_{(0)}=0`$ starts at order $`r^4`$ relative to the background. A scalar of dimension two has the two falloffs $`r^2`$ and $`r^2\log r`$, and the second one is the source. For a gauge field with fixed boundary value the perturbation of the boundary components is $`O(r^2)`$, which is $`O(\mathcal N^{-3})`$ in an orthonormal frame.

Smooth solutions of the linearized equations with fixed sources are solutions in the above sense. In the radial gauge $`u`$ and $`\dot u`$ have the falloff just stated, $`\delta\mathcal N,\delta\beta`$ are $`O(\mathcal N^{-3})`$ and $`\delta A_T=O(\mathcal N^{-2})`$, so $`\zeta\in\mathbf Z`$, and $`\gamma(\zeta)=\dot u-\mathcal L_Tu\in\mathbf X`$. Section 8 shows that a solution exists for every datum in an energy space, in the weak form (2.3).

**Lemma 3.** Let $`v\in\mathbf X_0`$. (a) $`\mathcal E(v,\gamma(\zeta))=0`$ for $`\zeta\in\mathbf W`$. (b) Along a solution $`u(T)`$ with zero flux, $`\Omega(v,\dot u)=2\mathcal E(v,u)`$, which we call (2.3).

*Proof.* $`\mathcal E`$ is bounded on $`\mathbf X`$, see section 4. (a) Let $`\zeta\in C_c^\infty`$. Extend the normal displacement and the spatial part of $`\zeta`$ to a $`T`$-invariant vector field $`Z`$ and a $`T`$-invariant gauge function. The Lie derivative of the background along $`Z`$ is a $`T`$-invariant solution of the linearized equations with data $`\gamma(\zeta)`$ and with some compactly supported lapse, shift and potential perturbation $`\zeta'`$. By (2.2), $`0=\mathcal L_T\gamma(\zeta)+\gamma(\zeta')`$. So $`2\mathcal E(v,\gamma(\zeta))=-\Omega(v,\gamma(\zeta'))=-\langle\mathfrak c(v),\zeta'\rangle=0`$ (first for $`v_n\in C_c^\infty`$, $`v_n\to v`$, then in the limit). Lemma 6 shows that $`C_c^\infty`$ is dense in $`\mathbf W`$ for the norm $`\|\zeta\|_{\mathbf Z}+\|\gamma(\zeta)\|`$. This gives (a). (b) Take $`v_n\to v`$ in $`\mathbf X`$ with $`v_n\in C_c^\infty`$. Then $`\Omega(v_n,\dot u)=2\mathcal E(v_n,u)+\langle\mathfrak c(v_n),\zeta\rangle`$ and the last term tends to $`\langle\mathfrak c(v),\zeta\rangle=0`$. $`\square`$

## 3. Elliptic lemmas

We use the Hardy inequality $`\int_{R}^\infty e^{2kt}F^2dt\le k^{-2}\int_R^\infty e^{2kt}F'^2dt`$ for $`k\gt 0`$ and $`F\in C^1_c([R,\infty))`$. It follows from integrating $`(e^{2kt}F^2)'`$, whose boundary term at $`R`$ has the good sign.

**Lemma 4 (functions).** Let $`P_v=-\Delta+v`$ with $`v`$ smooth, $`v\ge c\gt 0`$ and $`v\to v_\infty\gt \frac14`$ at infinity. Then $`P_v:H^1_s\to H^{-1}_s`$ is an isomorphism for $`s\in\{-1,0,1\}`$, and $`P_v:H^2_1\to L^2_1`$ is an isomorphism.

*Proof.* $`s=0`$ is Lax-Milgram. For a positive weight $`w`$ and $`F\in C_c^\infty`$,

```math
\langle P_vF,w^2F\rangle=\int|d(wF)|^2+(v-|d\log w|^2)(wF)^2 .\tag{3.1}
```

Let $`s=1`$ and $`w_\varepsilon=\mathcal N^{1/2}(1+\varepsilon\mathcal N)^{-1/2}`$. This weight is bounded and $`|d\log w_\varepsilon|\le\frac12|d\log\mathcal N|\to\frac12`$ at infinity. Since $`v_\infty\gt \frac14`$, (3.1) gives $`\|w_\varepsilon F\|_{H^1}^2\le C\|w_\varepsilon P_vF\|^2_{H^{-1}}+C\|F\|^2_{L^2(K)}`$ with a compact set $`K`$ and $`C`$ independent of $`\varepsilon`$. For $`F`$ the solution in $`H^1`$ with right side in $`H^{-1}_1\subset H^{-1}`$, let $`\varepsilon\to0`$. So the solution lies in $`H^1_1`$ with a bound. This is the case $`s=1`$. The case $`s=-1`$ follows by duality, because $`P_v`$ is symmetric. Uniqueness in $`H^1_{-1}`$ is part of the dual statement. The $`H^2`$ statement follows from local elliptic estimates on unit balls, which are uniform because $`g`$ has bounded geometry and $`\mathcal N`$ has bounded logarithmic derivative. $`\square`$

**Lemma 5 (vector fields).** Let $`\mathcal K\xi=\mathcal L_\xi g`$ and $`P_1\xi=-\mathrm{div}\,\mathcal K\xi=\frac12\mathcal K^*\mathcal K\xi`$. Then $`P_1:H^1_s\to H^{-1}_s`$ is an isomorphism for $`s\in\{-1,0,1\}`$, and so is $`P_1:H^2_1\to L^2_1`$.

*Proof.* For $`\xi\in C_c^\infty`$, integration by parts gives $`\frac12\int|\mathcal K\xi|^2=\int|\nabla\xi|^2+(\mathrm{div}\xi)^2-\mathrm{Ric}(\xi,\xi)`$. Near infinity $`-\mathrm{Ric}\ge(3-o(1))g`$. So $`\frac12\|\mathcal K\xi\|^2\ge c\|\xi\|^2_{H^1}-C\|\xi\|^2_{L^2(K)}`$. Put $`\eta=w\xi`$, $`\theta=d\log w`$. Then $`\mathcal K\xi=w^{-1}(\mathcal K\eta-2\theta\odot\eta)`$ and $`\mathcal K(w^2\xi)=w(\mathcal K\eta+2\theta\odot\eta)`$, with $`\theta\odot\eta`$ the symmetrized product. Hence

```math
\langle P_1\xi,w^2\xi\rangle=\tfrac12\int|\mathcal K\eta|^2-4|\theta\odot\eta|^2\ \ge\int|\nabla\eta|^2-\mathrm{Ric}(\eta,\eta)-2|\theta|^2|\eta|^2 .
```

With $`|\theta|\le\frac12+o(1)`$ the zeroth-order coefficient at infinity is at least $`3-\frac12-o(1)\gt 0`$. So the argument of Lemma 4 applies once the kernel of $`P_1`$ in $`H^1`$ is zero. An element $`\xi`$ of the kernel is an $`L^2`$ Killing field of $`g`$. By uniform local elliptic estimates $`|\xi|\to0`$ at infinity. Let $`x`$ be a point far out. Since $`\nabla\nabla\mathcal N=\mathcal Ng+O(\mathcal N^{-1})\gt 0`$ there, $`\mathcal N`$ is convex along geodesics, and all geodesics from $`x`$ whose direction lies in an open cone around $`\nabla\mathcal N`$ run to infinity. The product $`\langle\xi,\dot c\rangle`$ is constant along a geodesic $`c`$, so it is zero on this open cone, and $`\xi(x)=0`$. So $`\xi`$ vanishes on an open set, and a Killing field that does so is zero. $`\square`$

**Lemma 6.** (a) (No decaying symmetries.) If $`\zeta\in\mathbf Z`$ and $`\gamma(\zeta)=0`$ then $`\zeta=0`$. (b) $`\|\zeta\|_{\mathbf Z}\le C\|\gamma(\zeta)\|_{\mathbf X^*}`$, where $`\gamma(\zeta)`$ acts on $`\mathbf X`$ by $`\Omega(\cdot,\gamma(\zeta))`$. (c) $`\mathfrak c:\mathbf X\to\mathbf Z^*`$ is onto. (d) If $`\zeta\in\mathbf W`$ then $`f,\xi\in H^2_1`$ and $`\lambda\in H^1_1`$, and $`C_c^\infty`$ is dense in $`\mathbf W`$ for the norm $`\|\zeta\|_{\mathbf Z}+\|\gamma(\zeta)\|`$.

*Proof.* The variation of $`\mathrm{tr}K`$ under $`\gamma(\zeta)`$ is $`\pm P_vf`$ with $`v=v_0`$ of Lemma 2, because $`\mathrm{tr}K=0`$ on the background and so $`\xi`$ does not contribute. The $`h`$ component is $`\mathcal K\xi+2fK`$. The $`a`$ component is $`d\lambda`$ plus terms $`i_\xi F`$ and $`fE`$.

(b) Testing with $`u`$ that have only a $`p`$, only an $`h`$, or only a $`d`$ component shows

```math
\|\delta h\|_{L^2_{-1}}+\|\delta p\|_{H^{-1}_{-1}}+\|\delta a\|_{L^2_{-1}}\le C\|\gamma(\zeta)\|_{\mathbf X^*}=:C\mu .
```

$`\delta\mathrm{tr}K`$ is a combination of $`\mathrm{tr}\,\delta p`$ and $`K*\delta h`$. So $`\|P_{v_0}f\|_{H^{-1}_{-1}}\le C\mu`$ and by Lemma 4 $`\|f\|_{H^1_{-1}}\le C\mu`$. Then $`\|\mathcal K\xi\|_{L^2_{-1}}\le C\mu`$, so $`\|P_1\xi\|_{H^{-1}_{-1}}\le C\mu`$ and by Lemma 5 $`\|\xi\|_{H^1_{-1}}\le C\mu`$. Finally $`\|d\lambda\|_{L^2_{-1}}\le C\mu`$. We need $`\|\lambda\|_{L^2_{-1}}\le C\|d\lambda\|_{L^2_{-1}}`$ on $`\mathbf Z`$. Near infinity this is the Hardy inequality with $`2k=3-1`$, up to an error in $`L^2(K)`$. If it failed there would be $`\lambda_n`$ with norm one and $`d\lambda_n\to0`$. By Rellich and the control at infinity, $`\lambda_n`$ converges strongly to a nonzero constant in $`L^2_{-1}`$. This is impossible since $`\int\mathcal N^{-1}\sqrt g=\infty`$. The same proof with $`2k=3+1`$ gives the inequality in $`L^2_1`$.

(a) follows from (b). (c) The adjoint of $`\mathfrak c`$ is $`\zeta\mapsto\Omega(\cdot,\gamma(\zeta))`$ by (2.1). It is bounded below by (b), so $`\mathfrak c`$ is onto by the closed range theorem. (d) If $`\gamma(\zeta)\in\mathbf X`$ then $`P_{v_0}f\in L^2_1`$ and $`P_1\xi=-\mathrm{div}(\delta h-2fK)\in L^2_1`$. By Lemmas 4 and 5, and uniqueness in $`H^1_{-1}`$, $`f,\xi\in H^2_1`$. Then $`d\lambda\in L^2_1`$, and $`\lambda\in L^2_1`$: outside a compact set the Hardy inequality in $`L^2_1`$ holds for $`\lambda`$ minus its limit, and the limit is zero because $`\lambda\in L^2_{-1}`$. $`C_c^\infty`$ is dense in $`H^2_1`$ and $`H^1_1`$, and $`\gamma`$ is bounded from $`H^2_1\times H^2_1\times H^1_1`$ to $`\mathbf X`$ (note $`d(d\lambda)=0`$). $`\square`$

**Lemma 7 (potentials).** Let $`a`$ be a one-form with $`a,da\in L^2_1`$. There is a unique representative $`a'=a-d\lambda`$, $`\lambda\in H^1_1`$, with $`\mathrm{div}(\mathcal Na')=0`$. It satisfies $`\|a'\|_{L^2_1}\le C\|da\|_{L^2_1}`$, and $`a'\in H^1_1`$ with $`\|a'\|_{H^1_1}\le C\|da\|_{L^2_1}`$. So the full covariant gradient of $`a'`$ is controlled, not only $`da'`$.

*Proof.* Let $`a'`$ be $`a`$ minus its orthogonal projection in $`L^2_1`$ to the space $`dH^1_1`$, which is closed by the inequality in the last proof. Then $`\|a'\|_{L^2_1}=\min_\lambda\|a-d\lambda\|_{L^2_1}`$. It is enough to find one $`\lambda`$ with the bound, for $`a\in C_c^\infty`$. In the end $`\{\log\mathcal N\gt R\}`$ let $`\lambda_2=-\int_{\log\mathcal N}^\infty a(\partial_t)dt`$. Then $`a-d\lambda_2`$ has only components $`F_i=(a-d\lambda_2)(X_i)`$ along the spheres, and $`|da|^2\ge c\,\mathcal N^{-2}\sum|\partial_tF_i|^2`$. The Hardy inequality with $`2k=1+3-2=2`$ gives $`\|a-d\lambda_2\|_{L^2_1}\le C\|da\|_{L^2_1}`$ in the end. On the compact part $`\Sigma_{2R}`$, which is simply connected with boundary $`S^3`$, Hodge theory gives $`\lambda_1`$ with $`\|a-d\lambda_1\|_{H^1}\le C\|da\|_{L^2(\Sigma_{2R})}`$. In the overlap $`d(\lambda_1-\lambda_2)`$ is bounded in $`L^2`$ by $`C\|da\|`$. After adding a constant to $`\lambda_1`$, so is $`\lambda_1-\lambda_2`$. Glue with a cutoff. It remains to bound the gradient. The gauge condition gives $`\mathrm{div}\,a'=-a'(\nabla\log\mathcal N)`$, so $`\mathrm{div}\,a'`$ and $`da'=da`$ are in $`L^2_1`$ with norm at most $`C\|da\|_{L^2_1}`$. The operator $`d+d^*`$ is elliptic, and $`g`$ has bounded geometry. So there is a constant $`C`$ with $`\|\nabla a'\|_{L^2(B_1)}\le C(\|da'\|+\|\mathrm{div}\,a'\|+\|a'\|)_{L^2(B_2)}`$ for all concentric balls $`B_1\subset B_2`$ of radius one and two. The function $`\mathcal N`$ varies on $`B_2`$ by a bounded factor. Multiply the square of this inequality by $`\mathcal N`$ at the centre and sum over a covering by balls $`B_1`$ for which the balls $`B_2`$ have bounded overlap. This gives $`\|\nabla a'\|_{L^2_1}\le C\|da\|_{L^2_1}`$. $`\square`$

**Proposition 8 (gauge fixing).** Let

```math
\mathbf H=\{u\in\mathbf X_0:\ \mathrm{div}\,h=0,\ \delta\mathrm{tr}K=0,\ \mathrm{div}(\mathcal Na^I)=0\}.
```

Every class in $`\mathbf Q`$ has exactly one representative in $`\mathbf H`$, and $`\mathbf H\to\mathbf Q`$ is an isomorphism of Banach spaces. The form $`\Omega`$ is well defined and nondegenerate on $`\mathbf Q`$: if $`u\in\mathbf X_0`$ and $`\Omega(u,v)=0`$ for all $`v\in\mathbf X_0`$, then $`u\in\gamma(\mathbf W)`$.

*Proof.* Given $`u`$, solve $`\pm P_{v_0}f=\delta\mathrm{tr}K(u)\in L^2_1`$, then $`P_1\xi=-\mathrm{div}(h-2fK)\in L^2_1`$, then apply Lemma 7. This gives $`\zeta\in\mathbf W`$ with $`u-\gamma(\zeta)\in\mathbf H`$ and a bounded map. If $`\gamma(\zeta)\in\mathbf H`$ then $`P_{v_0}f=0`$, so $`f=0`$, then $`P_1\xi=0`$, so $`\xi=0`$, and $`d\lambda`$ is orthogonal to $`dH^1_1`$, so $`\lambda=0`$. $`\Omega`$ vanishes on $`\mathbf X_0\times\gamma(\mathbf W)`$ by (2.1). If $`\Omega(v,u)=0`$ for all $`v\in\mathbf X_0=\ker\mathfrak c`$, then $`\Omega(\cdot,u)`$ is in the annihilator of $`\ker\mathfrak c`$. As $`\mathfrak c`$ has closed range, this annihilator is the range of the adjoint. So $`\Omega(v,u)=\Omega(v,\gamma(\zeta))`$ for all $`v\in\mathbf X`$ with some $`\zeta\in\mathbf Z`$. Testing with $`v`$ having one component, $`d`$ first, gives $`u=\gamma(\zeta)`$. $`\square`$

## 4. Coercivity of the energy

A bounded quadratic form on a Hilbert space is called compact if it is continuous for weak convergence.

**Proposition 9.** $`\mathcal E`$ is bounded on $`\mathbf X`$. On $`\mathbf H`$, $`\mathcal E=\mathcal A+\mathcal B`$ with $`\mathcal B`$ compact and $`\mathcal A(u)\ge c\|u\|^2`$.

*Proof.* We expand $`\frac12D^2\mathcal H_{\zeta_T}`$ for $`u\in C_c^\infty`$, and integrate by parts freely.

*Low terms.* Call $`p,\nabla h,d,da,\varpi,\nabla\varphi+2\varphi\,d\log\mathcal N`$ the top quantities (bounded in $`L^2_1`$) and $`h,\varphi,a`$ the low ones. A term $`\int T*q_1*q_2`$ with $`q_2`$ low, $`q_1`$ top or low, and $`|T|=o(\mathcal N)`$ is bounded and compact on $`\mathbf H`$ if neither factor is $`\varphi`$. Indeed the restriction of $`h`$ to a compact set $`K`$ is a compact map from $`\mathbf H`$ to $`L^2(K)`$ by Rellich, the same holds for $`a`$ by Lemma 7, and the part outside $`K`$ is small. If a factor is $`\varphi`$ the same holds for $`|T|=O(\mathcal N^{-1})`$, since the weight of $`\varphi`$ in $`\|\cdot\|_*`$ is $`\mathcal N/(1+\log^2\mathcal N)`$. 

*List of all terms.* The form $`D^2\mathcal H_{\zeta_T}`$ does not depend on the choice of coordinates on the space of data, because $`D\mathcal H_{\zeta_T}=0`$ on the background. So we expand each summand of $`\mathcal H_{\zeta_T}`$ in $`(g,P^{ij},A,\mathcal D_I,X,p_X)`$. On the background $`\pi=0`$. The symbol $`T`$ is the coefficient of the product of perturbations, in orthonormal frames. Factors from $`\sqrt g`$, $`g^{-1}`$ and $`Q_{IJ}(X)`$ are included in the rows with $`h`$ and $`\varphi`$.

| Summand | Principal products (treated below) | Other products | Size of $`T`$ | Reason |
|---|---|---|---|---|
| $`\mathcal N(P\cdot P-\frac13(\mathrm{tr}P)^2)/\sqrt g`$ | $`p\,p`$ | $`p\,h`$ | $`O(\mathcal N^{-3})`$ | $`\mathcal NK`$ |
| | | $`h\,h`$ | $`O(\mathcal N^{-7})`$ | $`\mathcal NK^2`$ |
| $`P^{ij}(\mathcal L_\beta g)_{ij}`$ | $`p\,\nabla_\beta h`$ | $`p\,h`$ | $`O(\mathcal N^{-3})`$ | $`\nabla\beta`$ |
| $`-\mathcal N\sqrt g(R+12)`$ | $`S(h)`$ | none | | all products $`h\,h`$, $`h\,\nabla h`$, $`\nabla h\,\nabla h`$ are in $`S(h)`$ |
| $`-2\mathcal N\sqrt g(\mathcal V-6)`$ | $`\varphi\,\varphi`$ with $`T=-4\mathcal NQ`$ | $`\varphi\,\varphi`$ | $`O(\mathcal N^{-1})`$ | $`\mathcal N(\partial^2\mathcal V-\partial^2\mathcal V(\bar X))`$ |
| | | $`h\,\varphi`$ | $`O(\mathcal N^{-1})`$ | $`\mathcal N\,\partial\mathcal V`$, and $`\partial\mathcal V=O(X-\bar X)`$ |
| | | $`h\,h`$ | $`O(\mathcal N^{-3})`$ | $`\mathcal N(\mathcal V-6)`$ |
| $`\frac14\mathcal NQ^{IJ}\mathcal D_I\cdot\mathcal D_J/\sqrt g`$ | $`d\,d`$ | $`d\,h`$, $`d\,\varphi`$ | $`O(\mathcal N^{-2})`$ | $`\mathcal NE`$ |
| | | $`h\,h`$, $`h\,\varphi`$, $`\varphi\,\varphi`$ | $`O(\mathcal N^{-5})`$ | $`\mathcal NE^2`$ |
| $`\frac12\mathcal N\sqrt gQ_{IJ}B^I_{ij}B^J_{ij}`$ | $`b\,b`$ | $`b\,h`$, $`b\,\varphi`$ | $`O(\mathcal N^{-2})`$ | $`\mathcal NB`$ |
| | | $`h\,h`$, $`h\,\varphi`$, $`\varphi\,\varphi`$ | $`O(\mathcal N^{-5})`$ | $`\mathcal NB^2`$ |
| $`\beta^i\mathcal D^j_IB^I_{ij}`$ | $`d\,b`$ | none | | bilinear in $`\mathcal D`$ and $`A`$, free of $`g`$ and $`X`$ |
| $`\frac14\mathcal NQ^{IJ}p_Xp_X/\sqrt g`$ | $`\varpi\,\varpi`$ | none | | $`\pi=0`$ on the background |
| $`\mathcal N\sqrt gQ(\nabla X,\nabla X)`$ | $`\nabla\varphi\,\nabla\varphi`$ | $`h\,\nabla\varphi`$, $`\varphi\,\nabla\varphi`$ | $`O(\mathcal N^{-1})`$ | $`\mathcal N\,dX`$ |
| | | $`h\,h`$, $`h\,\varphi`$, $`\varphi\,\varphi`$ | $`O(\mathcal N^{-3})`$ | $`\mathcal N\lvert dX\rvert^2`$ |
| $`p_X\beta(X)`$ | $`\varpi\,\beta(\varphi)`$ | none | | bilinear in $`p_X`$ and $`X`$ |
| $`-\lambda^I\nabla_i\mathcal D^i_I`$ | none | none | | linear in $`\mathcal D`$, free of $`g`$ |
| $`\frac18C_{IJK}\lambda^I\varepsilon BB`$ | $`b\wedge b`$ | none | | next paragraph |

Products of $`\mathrm{tr}\,p`$ are treated with the kinetic part, where $`\delta\mathrm{tr}K=0`$ turns them into $`K*h`$ products. In the rows with $`\nabla\varphi`$ write $`\nabla\varphi=(\nabla\varphi+2\varphi\,d\log\mathcal N)-2\varphi\,d\log\mathcal N`$, a top and a low quantity with bounded coefficients. Every entry in the column of other products contains at least one low factor. Without $`\varphi`$ its coefficient is $`O(\mathcal N^{-2})=o(\mathcal N)`$, and with $`\varphi`$ it is $`O(\mathcal N^{-1})`$. So all these terms are compact by the criterion above.

*Chern-Simons term.* The only quadratic term of $`\mathcal H_{\zeta_T}`$ without a metric-type principal part comes from $`G_I`$. It is a constant times $`C_{IJK}\int f_0X^I\,da^J\wedge da^K=-C_{IJK}\int d(f_0X^I)\wedge a^J\wedge da^K`$. Since $`d(f_0X^I)=O(\mathcal N^{-2})`$ it is compact. Here it matters that $`a`$ is a global one-form.

*Gauge fields.* The remaining part is $`\int\mathcal N(\frac14Q^{IJ}d_I\cdot d_J+\frac12Q_{IJ}b^I_{ij}b^J_{ij})+\beta^id_I^jb^I_{ij}`$, $`b^I=da^I`$. Since $`b`$ is antisymmetric, $`|b(\beta,d)|\le|\beta||d|(\frac12b_{ij}b_{ij})^{1/2}`$. After diagonalizing $`Q`$ the last term is at most $`|\beta|`$ times the bracket. So the sum is at least $`\int(\mathcal N-|\beta|)(\cdots)\ge c(\|d\|^2_{L^2_1}+\|da\|^2_{L^2_1})`$ by Lemma 1(c). By Lemma 7 this also controls $`\|a\|_{L^2_1}`$.

*Scalars.* The remaining part is $`\int\mathcal N(\frac14Q^{-1}\varpi^2+Q(\nabla\varphi,\nabla\varphi)-4Q(\varphi,\varphi))+\varpi\,\beta(\varphi)`$ plus compact terms. The coefficient $`-4`$ is the second variation of $`-2\mathcal V`$ at $`X=\bar X`$: with $`X_I\varphi^I=0`$ one finds $`W=1+\frac13Q(\varphi,\varphi)`$, $`\bar X_\perp=\frac23\varphi`$ to the needed order, and $`\mathcal V=6W^2-\frac92Q(\bar X_\perp,\bar X_\perp)=6+2Q(\varphi,\varphi)`$. The error is $`O(\mathcal N^{-1})|\varphi|^2`$. Integration by parts gives

```math
\int\mathcal N(|\nabla\varphi|^2-4|\varphi|^2)=\int\mathcal N|\nabla\varphi+2\varphi\,d\log\mathcal N|^2+\int\Big(2\Delta\mathcal N-\frac{4|d\mathcal N|^2}{\mathcal N}-4\mathcal N\Big)|\varphi|^2,
```

and the last bracket is $`O(\mathcal N^{-1})`$. The shift term is bounded by $`|\beta|(\frac14|\varpi|^2+|\nabla\varphi|^2)`$, and $`|\nabla\varphi|^2\le(1+\varepsilon)|\nabla\varphi+2\varphi\,d\log\mathcal N|^2+C_\varepsilon|\varphi|^2`$ with $`|\beta|C_\varepsilon=O(\mathcal N^{-3})`$. So the scalar part is at least $`c(\|\varpi\|^2_{L^2_1}+\|\nabla\varphi+2\varphi\,d\log\mathcal N\|^2_{L^2_1})`$ plus a compact form. With $`\varphi=\mathcal N^{-2}\chi`$ the one-dimensional Hardy inequality $`\int\chi'^2dt\ge\frac14\int\chi^2t^{-2}dt`$ shows that this controls $`\|\varphi\|_*`$ up to $`\|\varphi\|_{L^2(K)}`$.

*Metric, kinetic part.* This is $`\int\mathcal N(|p|^2-\frac13(\mathrm{tr}p)^2)+p^{ij}(\mathcal L_\beta h)_{ij}`$. Since $`\delta\mathrm{tr}K=0`$, $`\mathrm{tr}\,p`$ is $`K*h`$, which gives compact terms. Moreover $`|p\cdot\nabla_\beta h|\le|\beta|(|p|^2+\frac14|\nabla h|^2)`$.

*Metric, potential part.* All remaining terms with two factors $`h`$ and no small coefficient are in $`S(h)=\frac12D^2\big(\int\mathcal N\sqrt g(-R-12)\big)(h,h)`$. The first variation of this functional is $`\int\sqrt g\langle\mathcal T(g),h\rangle`$ with $`\mathcal T(g)=\mathcal N(\mathrm{Ric}-\frac12Rg-6g)-\nabla\nabla\mathcal N+\Delta\mathcal N\,g`$, and $`\mathcal T=O(\mathcal N^{-1})`$ on our background. So $`S(h)=\frac12\int\langle\mathcal T'(h),h\rangle`$ plus a compact term. Let $`\delta=\mathrm{div}\,h=0`$ and $`\tau=\mathrm{tr}\,h`$. We have

```math
\mathrm{Ric}'(h)=\tfrac12\big(-\Delta h-2\mathring Rh+\mathrm{Ric}\circ h+h\circ\mathrm{Ric}-\nabla\nabla\tau\big),\qquad(\nabla\nabla\mathcal N)'_{ij}=-\tfrac12(\nabla_ih_{jk}+\nabla_jh_{ik}-\nabla_kh_{ij})\nabla^k\mathcal N .
```

Replace curvature, $`\nabla\nabla\mathcal N`$ and $`\mathrm{Ric}`$ by their AdS values. The errors are $`o(\mathcal N)`$ times $`h*h`$, so compact. All terms with $`\tau`$ can be written, after integration by parts, as $`O(\mathcal N)`$ times $`\tau*h`$, $`\tau*\nabla h`$, $`d\tau*h`$, $`d\tau*\nabla h`$. The rest is

```math
\langle\mathcal T'(h),h\rangle=\tfrac12\mathcal N\langle-\Delta h,h\rangle+h^{ij}\nabla_ih_{jk}\nabla^k\mathcal N-\tfrac14\nabla^k\mathcal N\nabla_k|h|^2 ,
```

where the zeroth-order terms $`\frac12(-8)+6-6+4=0`$ cancel. Integrating, the first term gives $`\frac12\mathcal N|\nabla h|^2+\frac14\nabla\mathcal N\cdot\nabla|h|^2`$, which cancels the last one. The middle term gives $`-h^{ij}h_{jk}\nabla_i\nabla^k\mathcal N=-\mathcal N|h|^2`$. Hence

```math
S(h)=\int\mathcal N\big(\tfrac14|\nabla h|^2-\tfrac12|h|^2\big)+(\text{terms with }\tau)+\text{compact}.\tag{4.1}
```

(The pointwise formula is also checked on two test tensors in part 3.)

*The trace is compact.* The linearized Hamiltonian constraint with $`\mathrm{div}\,h=0`$ reads $`-\Delta\tau-\langle\mathrm{Ric},h\rangle=\mathcal G(u)`$, where $`\mathcal G`$ is linear in $`p,h,d,da,\varpi,\nabla\varphi,\varphi`$ with coefficients $`O(\mathcal N^{-2})`$. So $`(-\Delta+3)\tau=\mathcal G_1(u)`$ with $`\mathcal G_1`$ of the same form, and $`\mathcal G_1:\mathbf H\to L^2_1`$ is a norm limit of operators $`\chi_K\mathcal G_1`$ with compact $`K`$. The inclusion of $`L^2(K)`$ into $`H^{-1}_1`$ is compact. By Lemma 4 with $`v=3`$, the map $`u\mapsto\tau`$ is compact from $`\mathbf H`$ to $`H^1_1`$. So all terms with $`\tau`$ in (4.1) are compact forms.

*Hardy inequality.* For functions $`F`$ supported near infinity and $`w=\mathcal N^{-2}`$, $`\int\mathcal N|dF|^2\ge-\int\frac{\mathrm{div}(\mathcal N\nabla w)}wF^2`$, and $`-\mathrm{div}(\mathcal N\nabla w)/w=2\Delta\mathcal N-4|d\mathcal N|^2/\mathcal N=(4-o(1))\mathcal N`$. With $`F=|h|`$, $`|d|h||\le|\nabla h|`$ and a cutoff, and since $`|\beta|=O(\mathcal N^{-3})`$,

```math
\int(\mathcal N-|\beta|)|\nabla h|^2\ge(4-\varepsilon)\int\mathcal N|h|^2-C_\varepsilon\int_{K_\varepsilon}|h|^2 .
```

So the metric part of $`\mathcal E`$ is, up to compact forms, at least

```math
\int(\mathcal N-|\beta|)\big(|p|^2+\tfrac14|\nabla h|^2\big)-\tfrac12\int\mathcal N|h|^2\ \ge\ \int(\mathcal N-|\beta|)\big(|p|^2+(\tfrac14-\tfrac1{2(4-\varepsilon)})|\nabla h|^2\big)-C\int_K|h|^2 ,
```

and $`\frac14-\frac18\gt 0`$. By the Hardy inequality this controls $`\|p\|_{L^2_1}^2+\|h\|_{H^1_1}^2`$ up to $`\|h\|^2_{L^2(K)}`$. Collect the compact forms, and add a multiple of $`\int_K|h|^2+|\varphi|^2`$ to $`\mathcal A`$ and subtract it from $`\mathcal B`$. $`\square`$

## 5. Positivity

**Lemma 10 (off-shell identity).** For all data on $`\Sigma`$, not assumed to satisfy any constraint except $`dF^I=0`$, and every section $`\epsilon`$ of $`S^c`$,

```math
\mathrm{div}(\epsilon^\dagger\gamma^{ij}D_j\epsilon)=|\slashed D\epsilon|^2-|D\epsilon|^2-|\Lambda\epsilon|^2-\tfrac14\big[N_\epsilon H+2\beta_\epsilon^iM_i+2f_\epsilon X^IG_I\big],
```

with $`\slashed D=\gamma^iD_i`$, $`N_\epsilon=\epsilon^\dagger\epsilon`$, $`\beta_\epsilon^i=\epsilon^\dagger\gamma^i\gamma^0\epsilon`$, $`f_\epsilon=\epsilon^\dagger i\gamma^0\epsilon`$.

*Proof.* Write $`D_i=\nabla_i+\mathsf M_i`$. One checks $`\sum_i(\mathsf M_i^\dagger\gamma^{ij}+\gamma^{ij}\mathsf M_i)=0`$. So the left side is $`(D_i\epsilon)^\dagger\gamma^{ij}D_j\epsilon+\epsilon^\dagger\mathsf C\epsilon`$ with $`\mathsf C=\gamma^{ij}D_iD_j=-\frac14R+\gamma^{ij}(\mathsf M_i\mathsf M_j+\nabla_i\mathsf M_j)`$, where the gauge curvature $`-\frac{3i}2\bar X_IF^I`$ is part of $`\nabla_i\mathsf M_j`$ antisymmetrized. The first term is $`|\slashed D\epsilon|^2-|D\epsilon|^2`$, by $`\gamma^{ij}=\gamma^i\gamma^j-\delta^{ij}`$. It remains to show

```math
\mathsf C+Q_{IJ}\Lambda^{I\dagger}\Lambda^J=-\tfrac14H-\tfrac12M_i\gamma^i\gamma^0-\tfrac i2X^IG_I\gamma^0 .\tag{5.1}
```

We use $`F^I=X^I\mathfrak F+F^I_\perp`$, $`\bar X_IF^I=W\mathfrak F+Q(\bar X_\perp,F_\perp)`$, $`\nabla W=Q(\bar X_\perp,\nabla X)`$, $`d\mathfrak F=-\frac23Q_{IJ}dX^J\wedge F^I_\perp`$, $`Q(F,F)=\frac32\mathfrak F^2+Q(F_\perp,F_\perp)`$, $`C_{IJK}X^IF^JF^K=(9X_JX_K-2Q_{JK})F^JF^K`$, $`X^IG_I=\frac32\nabla_i\mathfrak E_i-Q(\nabla_iX,E_{\perp i})-\frac1{16}\varepsilon(6\mathfrak B\mathfrak B-2Q(B_\perp,B_\perp))`$ and $`\mathcal V=6W^2-\frac92Q(\bar X_\perp,\bar X_\perp)`$. They follow from the definitions and the symmetric space condition. After this, both sides of (5.1) depend on the vectors $`\nabla_iX,\pi,E_{\perp i},B_{\perp ij},\bar X_\perp`$ orthogonal to $`X_I`$ only through their $`Q`$-products. So (5.1) is a finite set of identities between coefficients, and it is enough to check it when the orthogonal space is one-dimensional. Then (5.1) is a polynomial identity of degree two in $`118`$ variables ($`K`$, $`\mathfrak E`$, $`\mathfrak B`$, the orthogonal fields, $`W`$, $`\bar X_\perp`$, all first derivatives, $`R`$). Derivatives enter linearly. It is verified in exact arithmetic by evaluating all coefficients (part 1). $`\square`$

**Lemma 11.** $`\slashed D:H^1(S^c)\to L^2(S^c)`$ for the background is an isomorphism.

*Proof.* Lemma 10 on the background, where all constraints hold, gives $`\|\slashed D\psi\|^2=\|D\psi\|^2+\|\Lambda\psi\|^2`$ for $`\psi\in C_c^\infty`$, and so for $`\psi\in H^1`$. Near infinity $`D_\nu\psi=\nabla_\nu\psi+\frac12\gamma_\nu\psi+O(\mathcal N^{-2})\psi`$ for the radial unit vector $`\nu`$. On the eigenspaces $`\gamma_\nu=\pm1`$ the Hardy inequality applies to $`e^{\pm t/2}\psi_\pm`$ with $`2k=3\mp1`$, so $`k\ge1`$. This gives $`\|D\psi\|^2\ge c\|\psi\|^2_{H^1}-C\|\psi\|^2_{L^2(K)}`$. If $`\psi\in H^1`$ and $`D\psi=0`$, then along outward rays $`|\psi|'\ge-(\frac12+C\mathcal N^{-2})|\psi|`$, so $`|\psi|\ge ce^{-t/2}`$ on each ray where $`\psi\ne0`$. Since the volume grows like $`e^{3t}`$, this is not in $`L^2`$. So $`\psi=0`$. By the usual compactness argument $`\|\slashed D\psi\|\ge c\|\psi\|_{H^1}`$. So $`\slashed D`$ is injective with closed range. Its formal adjoint is $`\gamma^0\slashed D(\gamma^0)^{-1}`$, because $`\mathrm{tr}K=0`$ (part 1). A $`\psi\in L^2`$ orthogonal to the range satisfies $`\slashed D^*\psi=0`$, is in $`H^1`$ by local elliptic estimates, and $`(\gamma^0)^{-1}\psi`$ is in the kernel of $`\slashed D`$, so $`\psi=0`$. $`\square`$

Let $`\zeta_c=(N_c,\beta_c,f_cX^I)`$ be the parameters of Lemma 1(b), and $`\mathcal E_c=\frac12D^2\mathcal H_{\zeta_c}`$.

**Proposition 12.** (a) For every $`u\in\mathbf X_0`$ and unit $`c`$ let $`\psi_c=\psi_c(u)\in H^1`$ solve $`\slashed D\psi_c=-\slashed D'(u)\epsilon_c`$. Then

```math
\mathcal E_c(u)=4\int\big|D'(u)\epsilon_c+D\psi_c\big|^2+4\int\big|\Lambda'(u)\epsilon_c+\Lambda\psi_c\big|^2\ \ge0 .
```

(b) $`\mathcal E(u)=\frac12(\mathcal E_c(u)+\mathcal E_{c^\perp}(u))\ge0`$ on $`\mathbf X_0`$, where $`c^\perp`$ is the unit vector orthogonal to $`c`$.
(c) If $`k\in\mathbf X_0`$ and $`\mathcal E(k)=0`$, then for all $`c`$: $`D'(k)\epsilon_c+D\psi_c=0`$, $`\Lambda'(k)\epsilon_c+\Lambda\psi_c=0`$, and $`\mathcal L_ck+\gamma(\delta\zeta_c)=0`$. Here $`\mathcal L_c`$ is the linearized evolution along $`V_c`$ and $`\delta\zeta_c\in\mathbf Z`$ is the first variation of $`(\epsilon^\dagger\epsilon,\epsilon^\dagger\gamma\gamma^0\epsilon,\epsilon^\dagger i\gamma^0\epsilon X^I)`$ under $`(k,\psi_c)`$.

*Proof.* Take $`u\in C_c^\infty`$ (no constraint assumed) and $`\psi\in C_c^\infty`$. Spinors are identified for different metrics by the symmetric frame change. Integrate Lemma 10 for the data with perturbation $`su`$ and the spinor $`\epsilon_c+s\psi`$. Outside a compact set nothing changes, and there both sides vanish identically. So there is no boundary term, and

```math
\int\sqrt g[-N_\epsilon H-2\beta_\epsilon^iM_i-2f_\epsilon X^IG_I]=4\int\sqrt g(|D\epsilon|^2+|\Lambda\epsilon|^2-|\slashed D\epsilon|^2)\tag{5.2}
```

along the family. Here the twisting bundle does not change, because $`a^I`$ is a global one-form. The first derivative at $`s=0`$ gives $`D\mathcal H_{\zeta_c}=0`$. Half of the second derivative gives

```math
\mathcal E_c(u)+\langle\mathfrak c(u),\delta\zeta_c(u,\psi)\rangle=4\|D'(u)\epsilon_c+D\psi\|^2+4\|\Lambda'(u)\epsilon_c+\Lambda\psi\|^2-4\|\slashed D'(u)\epsilon_c+\slashed D\psi\|^2 .\tag{5.3}
```

Both sides are continuous in $`(u,\psi)\in\mathbf X\times H^1`$. To see this recall $`|\epsilon_c|^2=\mathcal N`$. So $`D'(u)\epsilon_c`$ is bounded in $`L^2`$ by $`\|u\|`$, since it contains $`\nabla h,p,d,da,a`$ and low terms with bounded coefficients, while $`\varphi`$ enters with coefficient $`O(\mathcal N^{-2})`$. In $`\Lambda'(u)\epsilon_c`$ the only delicate term is $`\frac12(\gamma^i\partial_i\varphi-2\varphi)\epsilon_c=\frac12\gamma^i(\partial_i\varphi+2\varphi\,\partial_i\log\mathcal N)\epsilon_c-\varphi(1+\gamma(d\log\mathcal N))\epsilon_c`$. The equation $`D_i\epsilon_c=0`$ gives $`\partial_i\mathcal N=-\epsilon_c^\dagger\gamma_i\epsilon_c(1+O(\mathcal N^{-2}))+O(\mathcal N^{-2})`$, so $`|(1+\gamma(d\log\mathcal N))\epsilon_c|^2=O(\mathcal N^{-1})`$, and $`\int\mathcal N^{-1}|\varphi|^2\le C\|\varphi\|_*^2`$. Also $`\delta\zeta_c(u,\psi)`$ is bounded in $`\mathbf Z`$: terms $`\epsilon_c^\dagger\psi`$ are of size $`\mathcal N^{1/2}|\psi|`$, terms $`h*\beta_c`$ of size at most $`\mathcal N|h|`$, and terms $`f_c\varphi`$ of size $`C|\varphi|`$. So (5.3) holds on $`\mathbf X\times H^1`$. For $`u\in\mathbf X_0`$ and $`\psi=\psi_c(u)`$, which exists by Lemma 11, it is (a).

(b) By Lemma 1(b), $`\zeta_c+\zeta_{c^\perp}=2\zeta_T`$. (c) $`\mathcal E_c(k)=\mathcal E_{c^\perp}(k)=0`$, so the squares vanish, and $`\slashed D'(k)\epsilon_c+\slashed D\psi_c=0`$. Polarize (5.3) with $`(v,0)`$, $`v\in C_c^\infty`$, and $`(k,\psi_c)`$. The right side is zero and $`\mathfrak c(k)=0`$. So $`2\mathcal E_c(v,k)+\langle\mathfrak c(v),\delta\zeta_c\rangle=0`$, that is $`\Omega(v,\mathcal L_ck+\gamma(\delta\zeta_c))=0`$ for all $`v\in C_c^\infty`$. $`\square`$

*Remark on spin$`^c`$.* arXiv:2508.19108 (after Corollary 5.2.1) leaves open whether Witten's method can be adapted to spin$`^c`$ structures. For the second variation at fixed flux this is not an obstacle. The background spinors are global sections of $`S^c`$, the bundle does not change under the perturbation, and the perturbed Witten equation is solved on the same bundle with decaying $`\psi`$. Positivity is claimed only at fixed flux. This agrees with arXiv:0909.3289, where smooth solitons with other fluxes violate the usual BPS bound.

**Corollary 13.** $`\mathbf K=\{k\in\mathbf H:\mathcal E(k)=0\}`$ is finite-dimensional, equals the radical of $`\mathcal E`$ on $`\mathbf H`$, and for every closed complement $`\mathbf H_1`$ of $`\mathbf K`$ in $`\mathbf H`$ there is $`c\gt 0`$ with $`\mathcal E(u)\ge c\|u\|^2`$ on $`\mathbf H_1`$.

*Proof.* A nonnegative form has its zero set equal to its radical. If $`u_n\in\mathbf K`$ or $`u_n\in\mathbf H_1`$ with $`\|u_n\|=1`$ and $`\mathcal E(u_n)\to0`$, take a weak limit $`u`$. Then $`\mathcal A(u_n-u)=\mathcal E(u_n-u)-\mathcal B(u_n-u)`$, $`\mathcal B(u_n-u)\to0`$, and $`\mathcal E(u_n-u)=\mathcal E(u_n)-2\mathcal E(u_n,u)+\mathcal E(u)\to-\mathcal E(u)\le0`$. So $`u_n\to u`$ strongly and $`\mathcal E(u)=0`$. In $`\mathbf K`$ this shows that the unit ball is compact. In $`\mathbf H_1`$ it gives $`u\in\mathbf K\cap\mathbf H_1`$ with norm one, a contradiction. $`\square`$

## 6. The kernel

**Proposition 14.** $`\mathbf K`$ has real dimension two. It is spanned by the classes $`k_1,k_2`$ of $`\gamma(\kappa X_1),\gamma(\kappa X_2)`$, where $`\kappa(\rho)`$ is a cutoff that vanishes near the bolt and is $`1`$ near infinity. These are the two rotations of the solution by the broken part of $`SU(2)_R`$. Moreover $`\Omega(k_1,k_2)\neq0`$, and $`U(1)_R`$ acts on $`\mathbf K`$ without nonzero invariant vector.

*Step 1. Invariance.* $`SU(2)_L\times U(1)_R`$ acts on $`\mathbf H`$ by bounded operators, continuously, and preserves $`\mathcal E`$. So it acts smoothly on the finite-dimensional space $`\mathbf K`$. Let $`k\in\mathbf K`$. Subtract the last equations of Proposition 12(c) for $`c`$ and $`c^\perp`$. As $`V_c-V_{c^\perp}=-4\hat n\cdot L`$ we get $`\ell_{\hat n}k=\gamma(\zeta')`$, where $`\ell_{\hat n}`$ is the Lie derivative along $`\hat n\cdot L`$ and $`\zeta'`$ is $`\frac14(\delta\zeta_c-\delta\zeta_{c^\perp})`$ plus the gauge function $`a(\hat n\cdot L)`$. This function accounts for $`i_L da=\mathcal L_La-d(a(L))`$. It lies in $`\mathbf Z=H^1_{-1}`$. For $`\delta\zeta_c`$ this is Proposition 12(c). For $`a(\hat n\cdot L)`$ use $`|L|+|\nabla L|\le C\mathcal N`$, which gives $`|a(L)|+|\nabla(a(L))|\le C\mathcal N(|a|+|\nabla a|)`$ and so $`\|a(L)\|_{H^1_{-1}}\le C\|a\|_{H^1_1}`$. This is finite by Lemma 7, because $`k\in\mathbf H`$ satisfies $`\mathrm{div}(\mathcal Na)=0`$. Since $`\ell_{\hat n}k\in\mathbf K\subset\mathbf H`$, Proposition 8 gives $`\ell_{\hat n}k=0`$ and $`\zeta'=0`$. So $`k`$ is $`SU(2)_L`$-invariant, and the vector part of $`\delta\zeta_c`$ does not depend on $`c`$. In other words, for the perturbed data and spinors the bilinear vectors $`V_i=-2L_i`$ are unchanged to first order, and $`V_0=\partial_T`$ when $`\delta\zeta_{c}`$ is used as perturbation of lapse, shift and potential. The latter perturbation is $`SU(2)_L`$-invariant and we use it from now on. The perturbed spacetime fields are then $`T`$-independent and $`SU(2)_L`$-invariant. They depend on functions of $`\rho`$ only. The map $`u\mapsto\psi_c(u)`$ is equivariant, so the perturbed $`\epsilon_a`$ is again a doublet $`D_{ab}(h)(\eta_b+\delta\eta_b)(\rho)`$.

*Step 2. Algebraic relations.* For every spinor $`\epsilon`$ the Fierz identity $`N_\epsilon^2-|\beta_\epsilon|^2=f_\epsilon^2`$ holds (part 1). Apply it to $`\epsilon_c`$ for all $`c`$. With $`f_c=f_0+\hat n\cdot\vec f`$, $`V_c=V_0+\hat n\cdot\vec V`$ and $`|\hat n|=1`$ we get a function $`C_0`$ with

```math
g_5(V_0,V_0)=-f_0^2-C_0,\quad g_5(V_0,V_i)=-f_0f_i,\quad g_5(V_i,V_j)=-f_if_j+C_0\delta_{ij}.\tag{6.1}
```

Also $`D_i\epsilon=0`$ and $`\Lambda^I\epsilon=0`$ imply $`d(f_cX^I)=-F^I(V_c,\cdot)`$ on $`\Sigma`$ (part 1). Hence

```math
F^I(V_0,\cdot)=-d(f_0X^I),\qquad F^I(V_i,\cdot)=-d(f_iX^I).\tag{6.2}
```

These relations hold for the perturbed fields to first order. By $`SU(2)_L`$-invariance $`f_0`$ and $`C_0`$ are functions of $`\rho`$, and $`f_i=\mathsf R_{ia}(h)u_a(\rho)`$ with $`\mathsf R`$ the adjoint representation. On the background $`(u_a)=(0,0,\pm U)`$ and $`C_0=4b^2`$. In the frame $`X_a`$, (6.1) says $`4g(X_a,X_b)=C_0\delta_{ab}-u_au_b`$. Evaluated on $`L_i,L_j`$, (6.2) gives $`A^I(X_a)=\pm\frac12u_aX^I`$, with the sign for which the background is $`\frac12UX^I\sigma_3`$.

Decompose under $`U(1)_R`$. An invariant tensor field has weights $`0,\pm1,\pm2`$ and the components decouple.

*Step 3. Weight $`\pm2`$.* Only the components $`h(X_a,X_b)`$, $`a,b\in\{1,2\}`$, trace-free, have this weight, together with the same components of $`p`$. By (6.1) they are first variations of $`-\frac14u_au_b`$ with $`u_1=u_2=0`$ on the background, so they vanish. The same components of $`K`$ are determined by $`K=(\partial_T-\mathcal L_\beta)g/(2\mathcal N)`$ and vanish. So there is no kernel element of weight $`\pm2`$.

*Step 4. Weight $`\pm1`$.* Let $`\xi=\xi_1(\rho)X_1+\xi_2(\rho)X_2`$. Under $`\gamma(\xi)`$ the functions $`u_1,u_2`$ change by $`\pm U\xi_2,\mp U\xi_1`$. Since $`U\gt 0`$ there is a unique such $`\xi\in H^1_{loc}(0,\infty)`$ for which $`k'=k-\gamma(\xi)`$ has $`u_1=u_2=0`$. By (6.1) and (6.2), $`k'`$ then has no weight-one component in $`h(X_a,X_b)`$, in $`g_5(V_0,X_a)`$, in $`A(X_a)`$, and none in $`F(V_0,\cdot)`$ and $`F(X_a,\partial_\rho)`$. Scalars have weight zero. The only remaining component is $`h(\partial_\rho,X_a)=:S_a`$, $`a=1,2`$. It changes the frame ($`e_4=\partial_\rho-b^{-2}S_aX_a`$), and with it the connection, $`K_{14},K_{24}`$ and the components $`B_{14},B_{24}`$. The equations $`D_i'\epsilon+D_i\psi=0`$ along the sphere directions contain no derivative of $`S_a`$ or $`\psi`$. Split them by weight. Among them, for each of the two weights, is an equation that contains $`S`$ alone (part 4, printed there, and its complex conjugate): it reads

```math
\frac{s\,U}{4ab^2}\,S=0 .
```

The second derivation in part 4 allows every perturbation of the spinors (eight complex functions) together with $`S_1,S_2`$ and also gives $`S=0`$. The displayed form uses the identity $`2av+Uu=2sb`$, which follows from $`a=ps+uv`$, $`b=pv+su`$, $`U=s^2-p^2+u^2-v^2`$ and $`p^2+s^2=u^2+v^2`$. Since $`s,U\gt 0`$, $`S=0`$. So $`k=\gamma(\xi)`$ away from the bolt, $`h(\partial_\rho,X_a)=b^2\xi_a'`$ and, in frame components, $`h_{23},h_{13}=\pm\xi_aU^2/(4ab)`$.

We claim that $`\xi_\infty=\lim_{\rho\to\infty}\xi`$ exists and determines $`k`$. Near the bolt $`a\sim\rho/2`$ and $`J\sim\mathrm{const}\cdot\rho`$. From $`h\in L^2_1`$ we get $`\int(\xi'^2+\xi^2/\rho^2)\rho\,d\rho\lt \infty`$ there. At infinity $`\int\mathcal N^6|\xi'|^2dt\lt \infty`$ with $`t=\log\mathcal N`$, so $`\xi_\infty`$ exists and $`|\xi-\xi_\infty|\le C\mathcal N^{-3}`$. Suppose $`\xi_\infty=0`$. Since $`\mathrm{div}\,h=0`$ and $`h=\mathcal L_\xi g`$, $`\frac12\int|h|^2`$ over a shell equals the difference of the boundary terms $`Jb^2\,\xi\cdot\xi'`$. At the bolt $`|J\xi\xi'|\le C\rho^2(\xi'^2+\xi^2/\rho^2)`$, which tends to zero along a sequence. At infinity $`|Jb^2\xi\xi'|\le C\mathcal N^2|\xi'|`$, which tends to zero along a sequence. So $`h=0`$ and then $`\xi=0`$. Hence the weight $`\pm1`$ part of $`\mathbf K`$ has real dimension at most two.

Conversely, $`\gamma(\kappa X_a)`$, $`a=1,2`$, lies in $`\mathbf X_0`$. Near infinity $`|h|=U^2/(4ab)=O(\mathcal N^{-6})`$, $`|i_{X_a}F|=O(\mathcal N^{-3})`$, and the other components are not larger. As in Lemma 3(a), $`\mathcal L_T\gamma(\kappa X_a)=-\gamma(\zeta')`$, where $`\zeta'`$ is the Lie derivative of $`(\mathcal N,\beta,f_0X^I)`$ along $`\kappa X_a`$. Its only component is the shift $`[\kappa X_a,\omega X_3]=O(\mathcal N^{-3})`$, so $`\zeta'\in\mathbf Z`$. Therefore $`2\mathcal E(v,\gamma(\kappa X_a))=-\langle\mathfrak c(v),\zeta'\rangle=0`$ for all $`v\in\mathbf X_0`$. So its class $`k_a`$ is in $`\mathbf K`$.

*Step 5. Symplectic pairing.* $`\gamma(\kappa X_1)`$ satisfies the constraints, and $`\gamma(\kappa X_2)`$ is generated by $`\mathcal H_{\kappa X_2}`$. Integrate by parts over $`\{\rho\lt R\}`$. The constraint functional has shift $`\kappa X_2`$ and no lapse, so the boundary terms come from the momentum constraint and from the potential part $`i_{X_2}F`$ of the gauge-covariant transformation. The latter are products of $`E^I_4=O(\mathcal N^{-3})`$ or $`F^I`$ with $`F^I(X_1,X_2)=b^2B^I_{12}=O(\mathcal N^{-2})`$ on spheres of area $`O(\mathcal N^3)`$, and tend to zero. With the momentum as a density with mixed indices, $`P^i{}_j`$,

```math
\Omega(k_1,k_2)=\pm\lim_{R\to\infty}2\oint_{S_R}\delta P^{\nu}{}_j X_2^j,\qquad\delta P=\mathcal L_{X_1}P .
```

The field $`X_1`$ is tangent to $`S_R`$ and commutes with $`\partial_\rho`$. So the integral of the Lie derivative of the density $`P^\nu{}_jX_2^j`$ along $`X_1`$ over $`S_R`$ is zero, and the limit is that of $`\mp2\oint P^\nu{}_j[X_1,X_2]^j=\mp2\oint P^\nu{}_jX_3^j=\mp2\cdot16\pi^2\lim ab^2\cdot aK_{34}`$. By the exact limit $`a^3b^2\omega'/\mathcal N\to1/(4\alpha_0)`$ (part 4), and $`K_{34}=-a\omega'/(2\mathcal N)`$, we get $`|\Omega(k_1,k_2)|=4\pi^2/\alpha_0\ne0`$. This is the angular momentum of the soliton in units $`16\pi G=1`$, in agreement with $`J=\pi/(2\alpha_0g^3)`$ for $`2\partial_\psi`$ in (75) of arXiv:2111.06831. In particular $`k_1,k_2`$ are nonzero and independent.

*Step 6. Weight zero.* Let $`k\in\mathbf K`$ have weight zero. The functions $`f_0,C_0,X^I`$ and $`u_3=:\pm U`$ (perturbed) are scalars under the transformations $`\xi_3(\rho)X_3`$ and $`\tau(\rho)\partial_T`$. Using these, locally on $`(0,\infty)`$, we remove $`h(\partial_\rho,X_3)`$ and $`g_5(\partial_T,\partial_\rho)`$. This is possible since the Gram matrix of $`\partial_T,X_3`$ has determinant $`-\mathcal N^2a^2\ne0`$. Then by (6.1), (6.2) the fields have the form of the background with perturbed functions $`a,b,U,f_0,X^I,\mathcal N,\omega`$ and $`g_{\rho\rho}`$. The component $`A_\rho(\rho)`$ is pure gauge. The perturbed $`\eta_b`$ has weight zero, so it is of the form in Lemma 1 with perturbed complex $`p,s,u,v`$. The equations are linear in these with real coefficients, in the sense that each component equation is $`1`$ or $`i`$ times a real one. So the real parts also solve them, and we may take them real. By Step 1 the normalizations $`a=ps+uv`$, $`b=pv+su`$, $`p^2+s^2=u^2+v^2`$ persist, and $`U=s^2-p^2+u^2-v^2`$, $`f_0=s^2-p^2+v^2-u^2`$.

The eight sphere components of $`D_i\epsilon=0`$ are linear equations for the functions $`a',K_{34},\mathfrak E_4,\mathfrak B_{12},\mathfrak B_{43},W,\bar X\cdot A(e_3)`$ with $`b'`$ given. The determinants that occur are $`-8b^6a\mathcal N`$ and $`\mp8s(pu+sv)/a`$, which do not vanish. So these functions are determined by $`(p,s,u,v,b')`$. Together with $`D_4\epsilon=0`$ and $`\Lambda^I\epsilon=0`$ the solution satisfies (exact, part 4, where the system is derived twice: once in the slice form of $`D_i`$ with symbolic $`p,s,u,v`$, and once from the five-dimensional Killing spinor equation with $`p',s',u',v'`$ free, at random rational points)

```math
(b^2U)'=0,\qquad WU^2\,(f_0/U)'=-U',\qquad (X^I)'=-\tfrac32U\,(f_0/U)'\,\bar X^I_\perp .\tag{6.3}
```

The last two give $`(X_I/U)'=\bar X_I(f_0/U)'`$. Since (6.3) follows from equations that hold to first order with nonvanishing determinants, the perturbation satisfies the linearized (6.3). Hence the numbers

```math
\delta q_I=\delta\big(X_I/U-\bar X_If_0/U\big),\qquad\delta(b^2U)
```

do not depend on $`\rho`$. Evaluate them at the bolt.

- $`a\in L^2`$ and $`da\in L^2`$ near the bolt. With $`a=\alpha(\rho)\sigma_3+\dots`$ this gives $`\int(\alpha^2+\alpha'^2)\rho^{-1}d\rho\lt \infty`$, so $`\alpha\to0`$. So $`\delta(UX^I)\to0`$. Contract with $`X_I`$ to get $`\delta U\to0`$, and then $`\delta X^I\to0`$.
- $`h\in H^1`$ near the bolt. The function $`h(X_3,X_3)/a^2`$ is the component $`h_{33}`$ and $`h(X_3,X_3)\to0`$ along a sequence. By (6.1) $`\delta(4b^2-U^2)=4h(X_3,X_3)`$, so $`\delta(4b^2)\to0`$. Hence $`\delta(b^2U)=0`$.
- $`g_5(\partial_T,X_3)=g(\beta,X_3)`$ equals $`\pm\frac12f_0U`$ by (6.1). Its variation is $`\omega h(X_3,X_3)+g(\delta\beta,X_3)`$, and $`|g(\delta\beta,X_3)|\le a|\delta\beta|`$ with $`\delta\beta\in L^2`$ near the bolt, so it tends to zero along a sequence. Hence $`\delta f_0\to0`$, because $`f_0=0`$ and $`U\gt 0`$ at the bolt.

So all $`\delta q_I`$ and $`\delta(b^2U)`$ vanish. Then the perturbation of $`(U,f_0,X^I,b)`$ is the one given by a change of the coordinate, $`\chi(\rho)\partial_\rho`$. After removing it these functions are unperturbed, $`a`$, $`\mathcal N`$, $`\omega`$ are unperturbed by (6.1), $`g_{\rho\rho}`$ is unperturbed by the second equation of (6.3) (it fixes $`d\rho`$ in terms of $`b'`$ and the functions, through $`W=b'/(pu+sv)`$), and $`K,E,\pi`$ are unperturbed by stationarity and (6.2). We conclude that away from the bolt

```math
k=\gamma(\zeta),\qquad\zeta=\tau(\rho)\zeta_T+\xi_3(\rho)X_3+\chi(\rho)\partial_\rho+\lambda^I(\rho).
```

It remains to show $`k=0`$. We use $`k\in\mathbf H`$.

- $`\delta\mathrm{tr}K=0`$ gives $`P_{v_0}(\mathcal N\tau)=0`$. Since $`P_{v_0}\mathcal N=0`$ (the case $`\tau=1`$), $`(J\mathcal N^2\tau')'=0`$ and $`\tau'=c_1/(J\mathcal N^2)`$. Near the bolt this is of size $`c_1/\rho`$. The $`(4,4)`$ component of $`\delta K`$ contains $`(\mathcal N\tau)''\sim c_1/\rho^2`$. The other terms are $`\mathcal N\tau`$ times bounded functions, of size $`\log\rho`$, and $`2K_{34}a(\xi_3+\tau\omega)'`$. Now $`a(\xi_3+\tau\omega)'=h_{34}-2\mathcal N\tau K_{34}`$ and $`K_{34}=O(\rho^2)`$, so these are in $`L^2`$. As $`p\in L^2`$ and $`h\in L^2`$, $`c_1=0`$. So $`\tau`$ is constant, and we may take $`\tau=0`$ because $`\gamma(\zeta_T)=0`$.
- $`\mathrm{div}\,h=0`$ contracted with the Killing field $`X_3`$ gives $`(Ja^2\xi_3')'=0`$, so $`h_{34}=a\xi_3'=c_2/(Ja)\sim c_2/\rho^2`$, which is in $`L^2`$ only for $`c_2=0`$. So $`\xi_3`$ is constant and $`\gamma(\xi_3X_3)=0`$.
- Now $`h=\mathcal L_{\chi\partial_\rho}g`$ has frame components $`2\chi b'/b`$ (twice), $`2\chi a'/a`$, $`2\chi'`$. So $`\frac12\int J|h|^2`$ over a shell is the difference of $`J h_{44}\chi`$ at its ends. Near the bolt $`|\chi|\le C\rho|h|`$, so $`|Jh_{44}\chi|\le C\rho^2|h|^2`$, which tends to zero along a sequence since $`\int\rho|h|^2d\rho\lt \infty`$. At infinity $`b'/b\to1`$, so $`|Jh_{44}\chi|\le CJ|h|^2`$, which tends to zero along a sequence since $`\int\mathcal NJ|h|^2\lt \infty`$. So $`h=0`$ and $`\chi=0`$.
- $`\mathrm{div}(\mathcal Nd\lambda^I)=0`$ gives $`\lambda'=c_3/(J\mathcal N)\sim c_3/\rho`$. This is in $`L^2(\rho\,d\rho)`$ only for $`c_3=0`$.

So $`k=0`$. Steps 3 to 6 prove the proposition, with $`U(1)_R`$ acting on $`\mathrm{span}(k_1,k_2)`$ as rotation. $`\square`$

## 7. Flux directions

**Proposition 15.** There are $`N`$ stationary elements $`s_1,\dots,s_N\in\hat{\mathbf X}`$ with $`\mathfrak c(s_I)=0`$, such that $`s_I-\omega_I\in\mathbf X`$ and $`\mathcal E(s_I,v)=0`$ for all $`v\in\mathbf X_0`$. Every $`u\in\hat{\mathbf X}`$ with $`\mathfrak c(u)=0`$ is $`\sum_Ic^Is_I+v`$ with unique $`c\in\mathbb R^N`$ and $`v\in\mathbf X_0`$. The variations of the soliton parameters are, modulo gauge, combinations of the $`s_I`$ and elements of $`\mathbf K`$.

*Proof.* $`\mathfrak c(\omega_I)`$ is smooth with compact support. By Lemma 6(c) there is $`w_I\in\mathbf X`$ with $`\mathfrak c(\omega_I+w_I)=0`$. Averaging over the compact group $`SU(2)_L\times U(1)_R`$, we may take $`w_I`$ invariant. For $`v\in\mathbf X`$ define $`2\mathcal E(\omega_I+w_I,v)=\Omega(v,\mathcal L_T(\omega_I+w_I))`$. This contains $`v`$'s global potential $`a_v`$ and is bounded in $`v`$. The proof of Lemma 3(a) uses only local identities, a partition of unity for $`\zeta`$ and $`\mathfrak c=0`$, so $`\mathcal E(\omega_I+w_I,\gamma(\zeta))=0`$ for $`\zeta\in\mathbf W`$. So $`v\mapsto\mathcal E(\omega_I+w_I,v)`$ is a bounded functional on $`\mathbf Q\cong\mathbf H`$. It is invariant under $`U(1)_R`$ and so vanishes on $`\mathbf K`$ by Proposition 14. By Corollary 13 and the Riesz theorem there is $`v_I\in\mathbf H`$ with $`\mathcal E(v_I,v)=-\mathcal E(\omega_I+w_I,v)`$ for all $`v\in\mathbf H`$. Put $`s_I=\omega_I+w_I+v_I`$. The functional $`v\mapsto2\mathcal E(s_I,v)=\Omega(v,\mathcal L_Ts_I)`$ is bounded on $`\mathbf X`$ and vanishes on $`\mathbf X_0=\ker\mathfrak c`$. By the closed range theorem, as in Proposition 8, it is $`v\mapsto\Omega(v,\gamma(\zeta_I))`$ with some $`\zeta_I\in\mathbf Z`$. So $`\mathcal L_Ts_I=\gamma(\zeta_I)`$ in the sense of distributions, and $`s_I`$ is stationary modulo gauge. The decomposition is clear from the definition of $`\hat{\mathbf X}`$. A variation $`\dot s`$ of the parameters $`q_I`$ (tangent to $`\alpha_1=\alpha_0`$, in coordinates with fixed asymptotics) is in $`\hat{\mathbf X}`$. Indeed, along the family $`(db/d\rho)^2=b^2+\frac14+O(b^{-2})`$. So, with $`\rho`$ normalized at infinity, $`b`$ as a function of $`\rho`$ varies by a relative amount $`O(\mathcal N^{-4})`$, and so does $`a`$ because $`4a^2=4b^2-U^2`$. The variations of $`X^I`$ are $`O(\mathcal N^{-2})`$, those of the potential $`\frac12UX^I\sigma_3`$, of $`E^I`$ and of $`F^I`$ are $`O(\mathcal N^{-3})`$, and that of $`K`$ is $`O(\mathcal N^{-4})`$. The variation is stationary, so $`\mathcal E(\dot s,v)=\frac12\Omega(v,\mathcal L_T\dot s)=0`$. Subtracting $`\sum c^Is_I`$ leaves an element of the radical $`\mathbf K`$. $`\square`$

The fluxes of a parameter variation are $`2\pi`$ times the variation of $`UX^I`$ at the bolt, and $`X_I/U=q_I`$ there. So the $`N-1`$ parameter directions have independent fluxes. One more stationary direction remains. It is not a variation of the supersymmetric family. The theorem needs no quotient by it.

## 8. Proof of the theorem

Let $`\mathbf H_1=\{v\in\mathbf H:\Omega(v,k)=0\ \forall k\in\mathbf K\}`$. By Proposition 14, $`\Omega`$ is nondegenerate on $`\mathbf K`$, so $`\mathbf H=\mathbf K\oplus\mathbf H_1`$. By Corollary 13, $`\mathcal E\ge c\|\cdot\|^2`$ on $`\mathbf H_1`$.

Let $`u(T)`$ be a solution. The fluxes are conserved, so $`u(T)=\sum c^Is_I+v(T)`$ with constant $`c`$ and $`v(T)\in\mathbf X_0`$. The flux of $`\dot u\in\mathbf X`$ is zero, which is why $`c`$ is constant. The proof of Lemma 3(b) applies to $`u(T)`$ without change. With $`\mathcal E(s_I,\cdot)=0`$ on $`\mathbf X_0`$ it gives

```math
\Omega(v',\dot v)=2\mathcal E(v',v)\qquad\text{for all }v'\in\mathbf X_0 .\tag{8.1}
```

Write $`[v]=k(T)+v_1(T)`$ with $`k\in\mathbf K`$, $`v_1\in\mathbf H_1`$. For $`v'\in\mathbf K`$ the right side of (8.1) is zero. So $`\Omega(v',\dot k)=0`$ for all $`v'\in\mathbf K`$, and $`k`$ is constant. For $`v'=\dot v`$, $`0=\Omega(\dot v,\dot v)=2\mathcal E(\dot v,v)=\frac{d}{dT}\mathcal E(v)`$. Hence $`\mathcal E(v_1(T))=\mathcal E(v(T))`$ is constant and

```math
\|v_1(T)\|\le c^{-1/2}\mathcal E(v_1(0))^{1/2}\le C\|v_1(0)\| .
```

The norm of $`[u]`$ is equivalent to $`|c|+\|k\|+\|v_1\|`$, because these are components in a topological direct sum. So $`\|[u(T)]\|\le C\|[u(0)]\|`$ for all $`T`$, with $`C`$ depending only on the background. The span $`\mathbf S`$ of the parameter variations is finite-dimensional, so closed, and it consists of stationary classes. So the evolution acts on the quotient by $`\mathbf S`$ and the norm of the quotient map is not larger than $`C`$. $`\square`$

**Existence.** On the Hilbert space $`(\mathbf H_1,\mathcal E)`$ define the bounded operator $`\mathsf S`$ by $`\Omega(v',v)=2\mathcal E(v',\mathsf Sv)`$. It is skew-adjoint, and injective because $`\Omega`$ is nondegenerate on $`\mathbf H_1`$. So $`\mathsf S^{-1}`$ is a densely defined skew-adjoint operator, and by Stone's theorem it generates a one-parameter group of isometries of $`(\mathbf H_1,\mathcal E)`$. Equation (8.1) is $`\mathsf S\dot v_1=v_1`$. So every datum has a unique evolution, it is given by this group, and the theorem holds for it. Since the group commutes with its generator, the same bound holds for all $`T`$-derivatives of a solution.

## 9. Remarks

1. *Why trapping does not matter here.* The supersymmetric energy $`\mathcal E_c`$ is degenerate for waves concentrated where $`V_c`$ is null, which is the surface $`y=\cos\theta`$ for $`V=\partial_t`$. This is the reason for the expectation of instability in arXiv:2111.06831. In arXiv:1810.03026 amplification by arbitrary factors is proved for geometries with asymptotically flat or Kaluza-Klein ends. There the Killing field that is timelike near infinity is null on the ergosurface. With an AdS$`_5`$ end there are several Killing fields that are timelike near infinity, and one of them, $`\partial_T`$, is timelike everywhere. So that theorem does not apply. The average of $`\mathcal E_c`$ and $`\mathcal E_{c^\perp}`$ has no degeneration. Stable trapping is still present, and boundedness is compatible with very slow decay or no decay. By the existence statement the evolution on $`\mathbf H_1`$ is a group of isometries, so its energy does not decay at all.
2. *Where supersymmetry is used.* Timelikeness of $`\partial_T`$ gives Proposition 9, that is, finitely many possible growing modes. Supersymmetry excludes them (Proposition 12) and allows the exact computation of the kernel (Proposition 14).
3. *What is not claimed.* Nothing is said about the nonlinear evolution, about decay, or about the size of $`C`$.
4. *Charges.* The electric charges of a perturbation are fixed by the fluxes, because $`\Sigma`$ has no inner boundary and $`d(Q_{IJ}*F^J)`$ is quadratic in $`F`$. So no condition on charges is needed.
