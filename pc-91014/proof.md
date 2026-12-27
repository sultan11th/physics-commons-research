# No uniform H^2 stability on the plane: full proof

## 0. Statement

Conventions. $`\|\cdot\|`$ is the norm of $`L^2`$ in all space variables. $`\|f\|_{H^2}:=\|(1-\Delta)f\|`$. Integrals without limits run over the whole
space. $`C`$ is a constant that may change from line to line. Its dependence is stated where it matters. For the fields $`(u,\theta)`$ we write
$`E(t)=\|(1-\Delta)(u,\theta)(t)\|`$. The system is

(1) $`u_t+u\cdot\nabla u+\nabla p=\nu\partial_x^2u+\theta e_2`$, $`\quad\theta_t+u\cdot\nabla\theta+u_2=\kappa\partial_y^2\theta`$, $`\quad\nabla\cdot u=0`$ on $`\mathbb R^2`$.

**Theorem 1.** Let $`\nu,\kappa\gt 0`$ and $`K\ge1`$. There are $`C_K,\delta_K\gt 0`$, depending only on $`\nu,\kappa,K`$, with the following property. For every
$`\delta\in(0,\delta_K]`$ there is a real stream function $`\psi_0\in C_c^\infty(\mathbb R^2)`$ such that the data $`u_0=(\partial_y\psi_0,-\partial_x\psi_0)`$,
$`\theta_0=0`$ have $`E(0)=\delta`$, and the unique maximal smooth solution of (1), defined on $`[0,T^*)`$, satisfies $`E(t)\ge K\delta`$ for some
$`t\lt T^*`$ with $`t\le C_K\delta^{-4}`$.

**Corollary (answer to the question).** For every pair $`\nu,\kappa\gt 0`$ the answer is no. Constants $`C,\delta_0`$ as asked do not exist.

*Proof of the corollary.* Suppose $`C,\delta_0`$ exist. Take $`K=C+1`$, $`\delta=\min(\delta_0,\delta_K)`$ and the data of Theorem 1. The assumed global strong
solution coincides on $`[0,T^*)`$ with the maximal smooth solution (Lemma 1(iv)). So $`\sup_tE(t)\ge(C+1)\delta\gt C\delta`$, a contradiction. $`\square`$

**Theorem 2 (no temperature).** Theorem 1 holds, with the same proof, for $`u_t+u\cdot\nabla u+\nabla p=\nu\partial_x^2u`$, $`\nabla\cdot u=0`$ on
$`\mathbb R^2`$, with $`E(t)=\|(1-\Delta)u(t)\|`$.

Idea. Long horizontal waves of small amplitude obey, after scaling, a limit equation without pressure. On the axis $`y=0`$ it reduces to Burgers' equation, and a jump
in the data opens into a fan. Two functions of the limit flow are transported and diffused by the same operator, and this gives a convexity inequality. It
says that only very little fluid can be near the fan speed. An $`H^2`$ bound in $`y`$ forces much more fluid to be near the fan speed. The two are incompatible
when the scaled viscosity is small.

## 1. Smooth solutions

**Lemma 1.** Let $`u_0=\nabla^\perp\psi_0`$ with $`\psi_0\in C_c^\infty`$, $`\theta_0=0`$.
(i) There is a unique maximal solution on $`[0,T^*)`$ with $`(u,\theta)\in C([0,T],H^m)`$ for all $`m`$ and all $`T\lt T^*`$.
(ii) If $`T^*\lt \infty`$ then $`E`$ is unbounded on $`[0,T^*)`$.
(iii) $`\|(u,\theta)(t)\|^2+2\int_0^t(\nu\|\partial_xu\|^2+\kappa\|\partial_y\theta\|^2)=\|u_0\|^2`$.
(iv) A strong solution in the class of the question with the same data coincides with it on $`[0,T^*)`$.
(v) If $`\psi_0`$ is odd in $`y`$, then $`u_1`$ is even and $`u_2,\theta`$ are odd in $`y`$ for all $`t\lt T^*`$.

*Proof.* Write $`w=(u,\theta)`$ and let $`\mathbb P`$ be the Leray projection.
(i) Local existence in $`H^m`$, $`m\ge3`$, is standard for equations of this type (for the inviscid system see the references in Section 1.1 of arXiv 2306.08286). We give the
argument, since the continuation criterion is used below.

*Approximation.* Let $`S_n`$ be the Fourier cutoff to $`|\xi|\le n`$. Write (1) as $`w_t=\mathcal N(w)+\mathcal Lw`$, where $`\mathcal N(w)=-(\mathbb P(u\cdot\nabla u),u\cdot\nabla\theta)`$ and
$`\mathcal Lw=(\nu\partial_x^2u+\mathbb P(\theta e_2),\kappa\partial_y^2\theta-u_2)`$. On the space of $`w\in L^2`$ with $`\nabla\cdot u=0`$ and frequencies in $`|\xi|\le n`$, the equation
$`\partial_tw_n=S_n\mathcal N(w_n)+\mathcal Lw_n`$, $`w_n(0)=S_nw(0)`$, is an ordinary differential equation with a locally Lipschitz right side.

*Uniform bounds.* $`\mathcal L`$ commutes with derivatives, and $`\langle\mathcal Lf,f\rangle=-\nu\|\partial_xf_u\|^2-\kappa\|\partial_yf_\theta\|^2\le0`$ for $`f=(f_u,f_\theta)`$ with $`\nabla\cdot f_u=0`$, because the coupling terms cancel. For $`|\alpha|\le m`$ the
Moser commutator estimate is $`\|\partial^\alpha(u\cdot\nabla w)-u\cdot\nabla\partial^\alpha w\|\le C_m\|\nabla w\|_{L^\infty}\|w\|_{H^m}`$, and $`\langle u\cdot\nabla\partial^\alpha w,\partial^\alpha w\rangle=0`$. As $`S_nw_n=w_n`$ and $`\mathbb Pu_n=u_n`$,

(2) $`\frac{d}{dt}\|w_n\|_{H^m}^2\le C_m\|\nabla w_n\|_{L^\infty}\|w_n\|^2_{H^m}`$ for $`m\ge3`$.

Since $`\|\nabla w_n\|_{L^\infty}\le C\|w_n\|_{H^3}`$, (2) with $`m=3`$ gives a time $`T_3\gt 0`$, depending only on $`\|w(0)\|_{H^3}`$, and a bound of $`\|w_n\|_{H^3}`$ on $`[0,T_3]`$ that does not depend on $`n`$. Then (2) bounds
$`\|w_n\|_{H^m}`$ on the same interval $`[0,T_3]`$, uniformly in $`n`$, for every $`m`$.

*Convergence.* Let $`n\gt l`$ and $`z=w_n-w_l`$ with velocity part $`v`$. Then $`S_nz=z`$, so
$`\frac12\frac{d}{dt}\|z\|^2\le\langle\mathcal N(w_n)-\mathcal N(w_l),z\rangle+\langle(S_n-S_l)\mathcal N(w_l),z\rangle`$. The first term equals $`-\langle v\cdot\nabla w_l,z\rangle\le C\|z\|^2`$. The second is at most
$`l^{-2}\|\mathcal N(w_l)\|_{H^2}\|z\|\le Cl^{-2}\|z\|`$. Also $`\|z(0)\|\le Cl^{-2}`$. By Gronwall $`\sup_{[0,T_3]}\|z\|\le Cl^{-2}`$. So $`w_n`$ converges in $`C([0,T_3],L^2)`$, and by interpolation with the uniform bounds in $`C([0,T_3],H^m)`$ for
every $`m`$. The limit $`w`$ solves (1). By the equation it is $`C^1`$ in time with values in every $`H^m`$, and it satisfies (2).

*Uniqueness and continuation.* Uniqueness is a special case of the computation in (iv). Let $`T^*`$ be the supremum of the times up to which such a solution exists. Suppose $`T^*\lt \infty`$ and
$`\int_0^{T^*}\|\nabla w\|_{L^\infty}dt\lt \infty`$. By (2) with $`m=3`$, $`\|w\|_{H^3}`$ is bounded on $`[0,T^*)`$. The construction can be started at a time $`t_0`$ close to $`T^*`$, and its time step depends only on this bound. It
extends the solution beyond $`T^*`$, a contradiction. So $`T^*\lt \infty`$ implies $`\int_0^{T^*}\|\nabla w\|_{L^\infty}dt=\infty`$.

(ii) First, for $`f\in H^2(\mathbb R^2)`$,

(3) $`\|f\|_{L^\infty}\le C(\|f\|\,\|\partial_xf\|\,\|\partial_yf\|\,\|\partial_{xy}f\|)^{1/4}`$.

Indeed $`\sup_x|f(x,y)|^2\le\|f(\cdot,y)\|_{L^2_x}\|\partial_xf(\cdot,y)\|_{L^2_x}`$, and
$`\sup_y\|h(\cdot,y)\|^2_{L^2_x}\le\|h\|\,\|\partial_yh\|`$ for $`h=f`$ and $`h=\partial_xf`$. Next, $`[1-\Delta,u\cdot\nabla]w=-\Delta u\cdot\nabla w-2\sum_k\partial_ku\cdot\nabla\partial_kw`$
has $`L^2`$ norm at most $`C\|\nabla w\|_{L^\infty}E`$. Put $`D^2=\nu\|\partial_xu\|_{H^2}^2+\kappa\|\partial_y\theta\|_{H^2}^2`$. The $`H^2`$ energy identity gives
$`\frac{d}{dt}E^2+2D^2\le C\|\nabla w\|_{L^\infty}E^2`$. Apply (3) to $`f=\partial_iu_j`$ and $`f=\partial_i\theta`$. The first three norms are at most $`E`$. The last is
$`\|\partial_i\partial_y(\partial_xu_j)\|\le CD`$ or $`\|\partial_i\partial_x(\partial_y\theta)\|\le CD`$, with $`C`$ depending on $`\nu,\kappa`$. So
$`\|\nabla w\|_{L^\infty}\le CE^{3/4}D^{1/4}`$ and $`\frac{d}{dt}E^2+2D^2\le CE^{11/4}D^{1/4}\le D^2+CE^{22/7}`$. If $`T^*\lt \infty`$ and $`E`$ is bounded on $`[0,T^*)`$, then
$`D\in L^2(0,T^*)`$, so $`\nabla w\in L^1((0,T^*),L^\infty)`$, which contradicts the end of (i).

(iii) Multiply (1) by $`(u,\theta)`$ and integrate. The transport and pressure terms vanish because $`\nabla\cdot u=0`$. The coupling terms cancel.

(iv) Let $`\tilde w=(\tilde u,\tilde\theta)`$ be the strong solution and $`z=(v,\vartheta)=\tilde w-w`$. Then
$`z_t+\tilde u\cdot\nabla z+v\cdot\nabla w+(\nabla q,0)=(\nu\partial_x^2v+\vartheta e_2,\ \kappa\partial_y^2\vartheta-v_2)`$. All terms lie in $`L^2_{loc}([0,T^*),L^2)`$, so
$`\frac12\frac{d}{dt}\|z\|^2\le-\langle v\cdot\nabla w,z\rangle\le\|\nabla w\|_{L^\infty}\|z\|^2`$. On $`[0,T]`$ with $`T\lt T^*`$ the factor $`\|\nabla w\|_{L^\infty}`$ is bounded, and $`z(0)=0`$. So $`z=0`$.

(v) The map $`(u_1,u_2,\theta,p)(x,y)\mapsto(u_1,-u_2,-\theta,p)(x,-y)`$ sends solutions to solutions and fixes the data. Use uniqueness. $`\square`$

## 2. Scaling and data

Let $`M,h,L\gt 0`$. Put $`x=LX`$, $`y=hY`$, $`t=L^2s/M`$, $`u_1=\frac MLU`$, $`u_2=\frac{Mh}{L^2}V`$, $`\theta=\frac{M^2}{L^2h}\Theta`$, $`p=\frac{M^2}{L^2}P`$ and

$`\varepsilon=\nu/M`$, $`\quad\gamma=(h/L)^2`$, $`\quad\tau=h^4/(\kappa M)`$, $`\quad\Sigma=Mh^2/(\kappa L^2)`$.

Direct substitution in (1) gives

(4) $`U_s+UU_X+VU_Y+P_X=\varepsilon U_{XX}`$, $`\quad\gamma(V_s+UV_X+VV_Y-\varepsilon V_{XX})+P_Y=\Theta`$,
$`\quad\Sigma(\Theta_s+U\Theta_X+V\Theta_Y)+\tau V=\Theta_{YY}`$, $`\quad U_X+V_Y=0`$.

The energy law (iii), divided by $`(M/L)^2`$ and by the common volume factor, becomes

(5) $`\|U\|^2+\gamma\|V\|^2+\frac{M^2}{L^2h^2}\|\Theta\|^2+2\int_0^s(\varepsilon\|U_X\|^2+\varepsilon\gamma\|V_X\|^2+\tau^{-1}\|\Theta_Y\|^2)=\|U(0)\|^2+\gamma\|V(0)\|^2`$.

**Data.** Let $`g(Y)=e^{-Y^2}`$ and $`G(Y)=\int_0^Yg`$. For $`\varepsilon\in(0,1)`$ let $`a\in C_c^\infty(\mathbb R)`$ with $`0\le a\le1`$, $`a=1`$ on $`[0,1]`$ and $`a=0`$ outside
$`[-\varepsilon,1+\varepsilon]`$. Let $`\chi\in C_c^\infty(\mathbb R)`$ be even and nonincreasing on $`[0,\infty)`$, $`0\le\chi\le1`$, $`\chi=1`$ on $`[-1,1]`$, $`\chi=0`$ outside $`[-2,2]`$. For $`R\ge1`$ the scaled stream
function is $`\Psi=a(X)G(Y)\chi(Y/R)`$. It is in $`C_c^\infty`$ and odd in $`Y`$. So $`U(0)=\Psi_Y`$, $`V(0)=-\Psi_X`$ and $`\Theta(0)=0`$. We have

$`U(0)-ag=a\,[g(\chi(Y/R)-1)+R^{-1}\chi'(Y/R)G]`$.

This and its second $`Y`$ derivative tend to $`0`$ in $`L^2`$ as $`R\to\infty`$. The first is $`O(R^{-1/2})`$, since $`|G|\le1`$ and the last term lives on $`R\le|Y|\le2R`$.

**Lemma 2.** With these data $`\delta=E(0)=ML^{-1/2}h^{-3/2}N`$, where
$`N^2=\|(h^2-\gamma\partial_X^2-\partial_Y^2)U(0)\|^2+\gamma\|(h^2-\gamma\partial_X^2-\partial_Y^2)V(0)\|^2`$. If $`E(t)\le K\delta`$ then $`\|U_{YY}(s)\|\le KN`$ at the corresponding
time. For fixed $`M,h,R,a`$, the number $`\delta`$ is a continuous function of $`L`$ that tends to $`0`$ as $`L\to\infty`$, and $`N\to N_\infty=\|(h^2-\partial_Y^2)U(0)\|\gt 0`$.

*Proof.* $`1-\Delta=h^{-2}(h^2-\gamma\partial_X^2-\partial_Y^2)`$ in the new variables, $`dx\,dy=Lh\,dX\,dY`$, and $`\frac ML(Lh)^{1/2}h^{-2}=ML^{-1/2}h^{-3/2}`$. The factor of $`u_2`$
is $`\gamma^{1/2}`$ times that of $`u_1`$. This is the formula for $`\delta`$. By the Fourier transform $`\|\partial_y^2u_1\|\le\|(1-\Delta)u_1\|\le E`$, which is the second statement.
$`N`$ is a polynomial expression in $`\gamma`$ under a square root. $`N_\infty\gt 0`$ because $`h^2-\partial_Y^2`$ is injective on $`L^2`$. $`\square`$

## 3. The limit equation

From here on $`\varepsilon\in(0,1)`$ is fixed, $`M=\nu/\varepsilon`$, and all times are $`0\le s\le1`$.

**Definition.** Let $`K_1\lt \infty`$. We say $`U\in\mathcal A_\varepsilon(K_1)`$ if $`U(s)\in L^2(\mathbb R^2)`$ is defined for every $`s\in[0,1]`$, is bounded and weakly continuous in $`s`$, is even in $`Y`$,
$`U_X\in L^2((0,1)\times\mathbb R^2)`$, $`\|U_{YY}(s)\|\le K_1`$ for every $`s`$, $`U(0)=ag`$, and with $`V=-\int_0^YU_X\,dY'`$

(6) $`\langle U(s),\varphi\rangle-\langle ag,\varphi\rangle=\int_0^s\iint[U^2\varphi_X+UV\varphi_Y+\varepsilon U\varphi_{XX}]`$ for all $`\varphi\in C_c^\infty(\mathbb R^2)`$, $`s\in[0,1]`$.

For such $`U`$ we have $`\|U_Y\|^2\le\|U\|\,\|U_{YY}\|`$, so $`U_Y`$ is bounded in $`L^2`$. By Cauchy-Schwarz

(7) $`|V(X,Y)|\le|Y|^{1/2}\|U_X(X,\cdot)\|_{L^2_Y}`$ and $`\|V\|_{L^2(|Y|\lt R)}\le R\|U_X\|`$.

**Lemma 3.** Suppose there are $`h_n\to0`$, $`R_n\to\infty`$, $`L_n`$ with $`h_n/L_n\to0`$ fast enough (made precise below) such that the solutions with $`M=\nu/\varepsilon`$, $`h_n,R_n,L_n`$ exist on
$`0\le s\le1`$ and satisfy $`E\le K\delta`$ there. Then $`\mathcal A_\varepsilon(K_1)`$ is not empty, with $`K_1=K\|a\|\,\|g''\|`$.

*Proof.* Choose $`L_n`$ so large that $`\gamma_n\to0`$ and $`\gamma_n(\|V_n(0)\|^2+\|(1-\partial_X^2-\partial_Y^2)V_n(0)\|^2+\|\partial_X^2U_n(0)\|^2)\to0`$. This is possible because the initial fields
do not depend on $`L`$. By Lemma 2 and Section 2, $`N_n\to\|ag''\|=\|a\|\|g''\|`$ and $`U_n(0)\to ag`$ in $`L^2`$.

*Bounds.* By (5), $`U_n`$ and $`\gamma_n^{1/2}V_n`$ are bounded in $`L^\infty_sL^2`$, $`\partial_XU_n`$ is bounded in $`L^2_sL^2`$ (recall that $`\varepsilon`$ is fixed), and
$`\int_0^1\|\partial_Y\Theta_n\|^2\le C\tau_n\to0`$. By Lemma 2, $`\|\partial_Y^2U_n(s)\|\le KN_n`$. So $`\partial_YU_n`$ is bounded in $`L^\infty_sL^2`$. By Lemma 1(v), $`V_n`$ and $`\Theta_n`$ are odd in $`Y`$, so they
vanish at $`Y=0`$. Hence $`V_n=-\int_0^Y\partial_XU_n`$ obeys (7), and $`\|\Theta_n\|_{L^2((0,1)\times\{|Y|\lt R\})}\le R\|\partial_Y\Theta_n\|_{L^2_sL^2}\to0`$ for each $`R`$.

*Weak convergence for every $`s`$.* Let $`\Phi\in C_c^\infty(\mathbb R^2)`$. Multiply the first equation of (4) by $`\Phi_Y`$, the second by $`-\Phi_X`$, and add. The pressure drops out. We get

(8) $`\frac{d}{ds}\iint(U\Phi_Y-\gamma V\Phi_X)=\iint[U^2\Phi_{XY}+UV\Phi_{YY}+\varepsilon U\Phi_{XXY}]-\gamma\iint[UV\Phi_{XX}+V^2\Phi_{XY}+\varepsilon V\Phi_{XXX}]-\iint\Theta\Phi_X`$

for $`(U_n,V_n,\Theta_n,\gamma_n)`$. By the bounds, the right side is bounded in $`L^2(0,1)`$ for fixed $`\Phi`$. So the functions $`s\mapsto\iint(U_n\Phi_Y-\gamma_nV_n\Phi_X)`$ are bounded and
equicontinuous on $`[0,1]`$. Also $`|\gamma_n\iint V_n\Phi_X|\le C\gamma_n^{1/2}\to0`$ uniformly in $`s`$. The set $`\{\Phi_Y\}`$ is dense in $`L^2(\mathbb R^2)`$, because $`f\in L^2`$ with $`f_Y=0`$ is zero. It
has a countable dense subset. By Arzela-Ascoli and a diagonal sequence, and by the uniform $`L^2`$ bound, a subsequence satisfies $`U_n(s)\rightharpoonup U(s)`$ weakly in $`L^2`$ for every $`s\in[0,1]`$, and
$`U`$ is weakly continuous. Lower semicontinuity gives the bounds of the definition, with $`\|U_{YY}(s)\|\le\lim KN_n=K_1`$. Evenness and $`U(0)=ag`$ pass to the limit.

*Strong convergence.* Let $`B`$ be a ball and $`\mu\gt 0`$. Since $`H^1(\mathbb R^2)\to L^2(B)`$ is compact, there are finitely many $`\varphi_j\in L^2`$ and a constant $`C_\mu`$ with
$`\|f\|^2_{L^2(B)}\le\mu\|f\|_{H^1}^2+C_\mu\sum_j\langle f,\varphi_j\rangle^2`$. Apply this to $`U_n(s)-U(s)`$ and integrate in $`s`$. The $`H^1`$ norms are bounded in $`L^2(0,1)`$ and the sum tends to $`0`$ by dominated
convergence. So $`U_n\to U`$ in $`L^2((0,1)\times B)`$.

*Limit of (8).* $`\partial_XU_n\rightharpoonup U_X`$ weakly in $`L^2_sL^2`$, so $`V_n\rightharpoonup V`$ weakly in $`L^2((0,1)\times B)`$. Therefore $`U_n^2\to U^2`$ in $`L^1`$ and $`U_nV_n\rightharpoonup UV`$ weakly in $`L^1`$ on bounded sets.
The terms with $`\gamma_n`$ vanish, since $`\gamma_n\int_0^1\|V_n\|^2_{L^2(B)}\le C\gamma_n`$. The term with $`\Theta_n`$ vanishes. We get (6) for $`\varphi=\Phi_Y`$.

*Removing the derivative (no pressure survives).* Let $`\varphi\in C_c^\infty(\mathbb R^2)`$ and $`\bar\varphi(X)=\int\varphi\,dY`$. Let $`\rho\in C_c^\infty(-1,1)`$ with $`\int\rho=1`$ and $`\rho_R(Y)=R^{-1}\rho(Y/R)`$. Then
$`\varphi-\bar\varphi\rho_R=\Phi_Y`$ with $`\Phi\in C_c^\infty`$. So (6) holds for $`\varphi-\bar\varphi\rho_R`$. The terms with $`\bar\varphi\rho_R`$ tend to $`0`$ as $`R\to\infty`$. Those linear in $`U`$ are at most
$`C\|U\|R^{-1/2}`$. The one with $`U^2`$ is at most $`C\|U\|^2/R`$. The one with $`UV`$ is at most $`CR^{-2}\|U\|\,R\|U_X\|`$ by (7). So (6) holds for $`\varphi`$. $`\square`$

## 4. Chain rule, sign and mass

Let $`U\in\mathcal A_\varepsilon(K_1)`$. Put $`m=\iint ag\,dX\,dY\le(1+2\varepsilon)\sqrt\pi`$.

**Lemma 4.** (i) Let $`\beta(s,X,z)`$ be $`C^1`$ on $`[0,1]\times\mathbb R^2`$ with continuous $`\beta_{zz},\beta_{zX}`$. For $`X`$ in bounded sets let $`\beta_z,\beta_{zz},\beta_{zX}`$ be bounded and
$`|\beta_s|+|\beta_X|\le C(1+|z|)`$. Then for $`\phi\in C_c^\infty(\mathbb R^2)`$ and every $`T\in[0,1]`$

(9) $`\iint\beta(T,X,U(T))\phi-\iint\beta(0,X,U(0))\phi=\int_0^T\iint\{(\beta_s+U\beta_X)\phi+\beta(U\phi_X+V\phi_Y)-\varepsilon\beta_zU_X\phi_X-\varepsilon(\beta_{zz}U_X^2+\beta_{zX}U_X)\phi\}`$,

where $`\beta`$ and its derivatives are taken at $`(s,X,U)`$.
(ii) $`U\ge0`$, and $`\iint U(s)\le m`$ for every $`s\in[0,1]`$.
(iii) Let $`0\lt \eta\le1`$. Then $`\iint_{X\lt 0}U(s)\le(\varepsilon+\eta)\sqrt\pi+6\varepsilon\eta^{-2}sm`$.

*Proof.* (i) Put $`Q=UU_X+VU_Y`$. By (7) and the bounds on $`U,U_X,U_Y`$, $`Q\in L^1((0,1)\times B)`$ for every ball $`B`$. As $`U_X+V_Y=0`$ and $`U,V,U_X,U_Y,V_Y`$ are in $`L^2_{loc}`$, the product rule gives
$`(U^2)_X+(UV)_Y=Q`$. So (6) says $`U_s=\varepsilon U_{XX}-Q`$. Mollify in $`X`$ only, $`U^r=U*_X\omega_r`$. Then $`\partial_sU^r=\varepsilon U^r_{XX}-Q^r`$, where $`U^r_{XX}\in L^\infty_sL^2`$ and $`Q^r\in L^1_{loc}`$. So
$`U^r`$ is absolutely continuous in $`s`$ with values in $`L^1_{loc}`$, its value at each $`s`$ is $`U(s)*_X\omega_r`$, and the classical chain rule gives

$`\iint\beta(T,X,U^r)\phi-\iint\beta(0,X,U^r)\phi=\int_0^T\iint\{\beta_s\phi-\beta_zQ^r\phi-\varepsilon U^r_X[(\beta_{zz}U^r_X+\beta_{zX})\phi+\beta_z\phi_X]\}`$.

Let $`r\to0`$. For every $`s`$, $`U^r(s)\to U(s)`$ in $`L^2`$. Also $`U^r_X\to U_X`$ in $`L^2`$ and $`Q^r\to Q`$ in $`L^1_{loc}`$. The factors $`\beta_z,\beta_{zz},\beta_{zX}`$ are bounded on the support of $`\phi`$ and converge almost
everywhere along a subsequence. So the same identity holds without $`r`$. For almost every $`s`$, with $`H=\beta(s,X,U)`$, we have $`\beta_zU_X=H_X-\beta_X`$ and $`\beta_zU_Y=H_Y`$, with $`H,H_Y\in L^2_{loc}`$ and
$`H_X\in L^2_{loc}`$. So
$`-\iint\beta_zQ\phi=\iint U\beta_X\phi-\iint(UH_X+VH_Y)\phi=\iint U\beta_X\phi+\iint H(U\phi_X+V\phi_Y)`$,
where $`U_X+V_Y=0`$ was used. This is (9).

(ii) Let $`\beta(z)`$ be $`C^2`$, convex, with $`\beta(0)=\beta'(0)=0`$ and $`\beta',\beta''`$ bounded. Then $`0\le\beta(z)\le C\min(|z|,z^2)`$. Take $`\phi_R=\chi(X/R)\chi(Y/R)`$ in (9) and drop the term $`-\varepsilon\beta''U_X^2\phi_R\le0`$. The
term $`-\varepsilon\beta'U_X\partial_X\phi_R`$ integrates to $`\varepsilon\iint\beta\,\partial_X^2\phi_R\le C\varepsilon R^{-2}\|U\|^2`$. The term $`\beta U\partial_X\phi_R`$ is at most $`CR^{-1}\|U\|^2`$. By (7) the term with $`V`$ is at most
$`CR^{-1}\cdot2R\|U_X(s)\|\cdot\|U(s)\|_{L^2(|Y|\gt R)}`$. Its time integral tends to $`0`$ by dominated convergence. So $`\iint\beta(U(T))\le\iint\beta(ag)`$ by monotone convergence.
First take $`\beta`$ with $`\beta''(z)=z_-/(1+z_-)^3`$, $`z_-=\max(-z,0)`$. It vanishes for $`z\ge0`$ and is positive for $`z\lt 0`$. As $`ag\ge0`$ we get $`U\ge0`$. Then take $`\beta(z)=(r^2+z^2)^{1/2}-r\le|z|`$ and let $`r\to0`$. This gives
$`\iint U(T)\le\iint ag=m`$.

(iii) Let $`S(t)=3t^2-2t^3`$ on $`[0,1]`$, $`S=0`$ for $`t\lt 0`$, $`S=1`$ for $`t\gt 1`$. Then $`S\in C^1`$, $`S`$ is nondecreasing, and $`S'`$ has Lipschitz constant $`6`$. Put $`\varrho(X)=1-S(X/\eta)`$ and $`\beta=\varrho(X)z`$ in (9), with
$`\phi=\phi_R`$. Here $`U\beta_X=\varrho'U^2\le0`$. The viscous terms are $`-\varepsilon\varrho U_X\partial_X\phi_R-\varepsilon\varrho'U_X\phi_R`$. They integrate to
$`\varepsilon\iint U(\varrho''\phi_R+2\varrho'\partial_X\phi_R+\varrho\partial_X^2\phi_R)`$. The first part is at most $`6\varepsilon\eta^{-2}m`$. The others are $`O(R^{-1})`$ because $`\iint U\le m`$. The terms with $`\varrho U\cdot U\partial_X\phi_R`$ and
$`\varrho UV\partial_Y\phi_R`$ vanish in the limit as in (ii). So $`\iint\varrho U(s)\le\iint\varrho\,ag+6\varepsilon\eta^{-2}sm`$. Finally $`\varrho=1`$ for $`X\le0`$, and $`\varrho a`$ is at most $`1`$ and vanishes outside $`[-\varepsilon,\eta]`$. $`\square`$

## 5. The convexity inequality

Let $`0\lt \sigma\le1`$, $`0\lt \eta\le1`$, $`c=c(s)=\sigma+s`$, and $`F(z)=\int_{-\infty}^zS(z'/\eta)dz'`$ with $`S`$ from Lemma 4(iii). Then $`F\in C^2`$ is convex, $`0\le F'\le1`$, $`F=0`$ for $`z\le0`$, $`F(z)\ge z-\eta/2`$ for all $`z`$, $`F(z)\le z_+`$,
$`F''\le\frac3{2\eta}`$, and $`F''`$ has Lipschitz constant $`6\eta^{-2}`$. Define

$`J=F(cU-X)-F(-X)`$, $`\qquad I(s)=\iint J\,dX\,dY`$.

As $`U\ge0`$ and $`0\le F'\le1`$, we have $`0\le J\le cU`$. So $`I(s)`$ is finite.

The reason for this choice is that $`U`$ and $`X-sU`$ solve the same equation $`f_s+Uf_X+Vf_Y=\varepsilon f_{XX}`$. So does $`cU-X=\sigma U-(X-sU)`$, and $`F`$ is convex. The subtraction of $`F(-X)`$ makes $`J`$ integrable.

**Lemma 5.** $`I(1)\le I(0)+\int_0^1\iint_{X\lt 0}U\,dX\,dY\,ds+6\varepsilon\eta^{-2}m(\sigma+\frac12)`$.

*Proof.* Use (9) with $`\beta=F((\sigma+s)z-X)-F(-X)`$ and $`\phi=\phi_R`$. We have $`\beta_s=zF'(cz-X)`$ and $`\beta_X=-F'(cz-X)+F'(-X)`$. So $`\beta_s+U\beta_X=UF'(-X)\le U1_{X\lt 0}`$. Further $`\beta_z=cF'`$, $`\beta_{zz}=c^2F''`$,
$`\beta_{zX}=-cF''`$, all at $`cU-X`$. The viscous terms are

$`-\varepsilon cF'(cU-X)U_X\partial_X\phi_R-\varepsilon c^2F''(cU-X)U_X^2\phi_R+\varepsilon cF''(cU-X)U_X\phi_R`$.

The middle one is $`\le0`$ and is dropped. Put $`D=F'(cU-X)-F'(-X)`$. Then $`0\le D\le\frac3{2\eta}cU`$. Direct differentiation gives

(10) $`cF'(cU-X)U_X=\partial_XJ+D`$, $`\qquad cF''(cU-X)U_X=\partial_XD+F''(cU-X)-F''(-X)`$.

So the first and third terms integrate to at most
$`\varepsilon\iint J\,\partial_X^2\phi_R-2\varepsilon\iint D\,\partial_X\phi_R+6\varepsilon\eta^{-2}c\iint U\phi_R`$. The first two parts are $`O(R^{-1})`$, since $`J`$ and $`D`$ are bounded by a multiple of $`U`$ and $`\iint U\le m`$. The last is at most
$`6\varepsilon\eta^{-2}cm`$. The terms $`JU\partial_X\phi_R`$ and $`JV\partial_Y\phi_R`$ vanish in the limit $`R\to\infty`$ as in Lemma 4(ii), because $`0\le J\le2U`$. Integrate over $`s\in[0,1]`$ with $`\int_0^1c\,ds=\sigma+\frac12`$, let $`R\to\infty`$, and use
monotone convergence on the left. $`\square`$

**Consequence.** Take $`\varepsilon=\eta^3`$ with $`\eta\le1/1600`$. Then

(11) $`I(1)\le0.63\,\sigma^2+27\,\eta`$.

*Proof.* At $`s=0`$, $`J\le F(\sigma ag-X)\le(\sigma g-X)_+`$ for $`X\gt 0`$, and $`J\le\sigma ag`$ for $`-\varepsilon\le X\le0`$. For $`X\lt -\varepsilon`$, $`J=0`$. So
$`I(0)\le\frac{\sigma^2}2\int g^2+\sigma\varepsilon\int g=\frac{\sqrt{2\pi}}4\sigma^2+\sigma\varepsilon\sqrt\pi`$. By Lemma 4(iii) the second term of Lemma 5 is at most $`(\varepsilon+\eta)\sqrt\pi+3\eta m`$. The third is at most $`9\eta m`$. Since
$`m\le(1+2\varepsilon)\sqrt\pi`$, the sum of all terms except the first is at most $`\sqrt\pi\,[2\varepsilon+\eta+12\eta(1+2\varepsilon)]\le15\sqrt\pi\,\eta\lt 27\eta`$. Also $`\sqrt{2\pi}/4\lt 0.63`$. $`\square`$

## 6. The axis

Let $`b(X,s)=U(X,0,s)`$. It is defined for every $`s`$, since $`U(s),U_Y(s)\in L^2`$, and $`\|b(s)\|^2_{L^2_X}\le\|U(s)\|\,\|U_Y(s)\|\le C`$.

**Lemma 6.** Let $`\varepsilon=\eta^3`$, $`\eta\le1/1600`$. Then $`|b(X,1)-X|\le2\eta`$ for $`X\in[\frac14,\frac34]`$.

*Proof.* *Equation for $`b`$.* Let $`\varphi\in C_c^\infty(\mathbb R)`$, let $`\rho\ge0`$ be even in $`C_c^\infty(-1,1)`$ with $`\int\rho=1`$, and $`\rho_r(Y)=r^{-1}\rho(Y/r)`$. Use (6) in the form $`U_s=\varepsilon U_{XX}-UU_X-VU_Y`$ with the test
function $`\varphi(X)\rho_r(Y)`$. By (7) and Cauchy-Schwarz

$`\iint|VU_Y\varphi|\rho_r\le Cr^{-1}\int r^{1/2}\|U_X(X,\cdot)\|_{L^2_Y}\,r^{1/2}\|U_Y(X,\cdot)\|_{L^2(|Y|\lt r)}dX\le C\|U_X\|\,\|U_Y\|_{L^2(|Y|\lt r)}`$.

The time integral of this tends to $`0`$ as $`r\to0`$. Since $`|U(X,Y)-b(X)|\le|Y|^{1/2}\|U_Y(X,\cdot)\|_{L^2_Y}`$, the other terms converge. We get for every $`s\in[0,1]`$

$`\int b(s)\varphi-\int a\varphi=\int_0^s\int[\frac12b^2\varphi_X+\varepsilon b\varphi_{XX}]`$.

*Duhamel formula.* So $`b\in L^\infty_sL^2_X`$ is a weak solution of Burgers' equation, and $`b^2\in L^\infty_sL^1_X`$. The identity extends from $`C_c^\infty(\mathbb R)`$ to Schwartz functions $`\varphi`$. To see this, use $`\varphi(X)\chi(X/R)`$ and let
$`R\to\infty`$. For fixed Schwartz $`\varphi`$ it also shows that $`s\mapsto\int b(s)\varphi`$ is Lipschitz. Hence, by the product rule in $`s`$, for every $`\zeta\in C^1([0,s],\mathcal S(\mathbb R))`$

$`\int b(s)\zeta(s)-\int a\,\zeta(0)=\int_0^s\int[b\,\zeta_r+\frac12b^2\zeta_X+\varepsilon b\,\zeta_{XX}]\,dX\,dr`$.

Fix $`s`$ and $`\varphi\in C_c^\infty(\mathbb R)`$ and take the solution of the backward heat equation $`\zeta(r)=e^{\varepsilon(s-r)\partial_X^2}\varphi`$. Then $`\zeta_r=-\varepsilon\zeta_{XX}`$, and the linear terms cancel. The heat semigroup is symmetric and $`\partial_X`$ is antisymmetric. So

$`\int b(s)\varphi=\int\varphi\,e^{\varepsilon s\partial_X^2}a-\frac12\int_0^s\int\varphi\,\partial_Xe^{\varepsilon(s-r)\partial_X^2}b^2(r)\,dX\,dr`$.

As $`\varphi`$ is arbitrary, $`b(s)=e^{\varepsilon s\partial_X^2}a-\frac12\int_0^s\partial_Xe^{\varepsilon(s-r)\partial_X^2}b^2(r)dr`$. The integral converges in $`L^2_X`$ by the kernel bound below.

*Uniqueness.* Let $`B`$ be the classical bounded solution with
the same data. It is in $`L^\infty_sL^2_X`$ and satisfies the same formula. The kernel of $`\partial_Xe^{\varepsilon t\partial_X^2}`$ has $`L^2`$ norm $`C_\varepsilon t^{-3/4}`$. So $`d=b-B`$ satisfies
$`\|d(s)\|\le C_\varepsilon\int_0^s(s-r)^{-3/4}\|b+B\|\,\|d(r)\|dr\le C'_\varepsilon\int_0^s(s-r)^{-3/4}\|d(r)\|dr`$. Iterating this inequality for the bounded function $`\|d\|`$ gives $`d=0`$.

*Hopf-Cole formula.* With $`A(y)=\int_{-\infty}^ya`$ and $`\mathcal S(y)=\frac12(X-y)^2+A(y)`$,
$`b(X,1)=\int(X-y)e^{-\mathcal S(y)/2\varepsilon}dy\,/\int e^{-\mathcal S(y)/2\varepsilon}dy`$. Hence $`|b(X,1)-X|`$ is at most the mean of $`|y|`$ for the weight $`e^{-(\mathcal S(y)-\mathcal S(0))/2\varepsilon}`$.

*Lower bound of the phase.* Let $`A_0(y)=\min(\max(y,0),1)`$. Since $`a\ge1_{[0,1]}`$ and $`a=0`$ for $`X\lt -\varepsilon`$, we have $`A\ge A_0`$ and $`A(0)\le\varepsilon`$. So $`\mathcal S(y)-\mathcal S(0)\ge\frac12y^2-Xy+A_0(y)-\varepsilon`$. For $`X\in[\frac14,\frac34]`$
this is at least $`\frac14y^2-\varepsilon`$. For $`y\le0`$ this is clear since $`-Xy\ge0`$. For $`0\le y\le1`$ use $`y-Xy\ge0`$. For $`y\ge1`$ use $`\frac14y^2-Xy+1\ge0`$, which holds because the discriminant $`X^2-1`$ is negative.

*Upper bound of the phase.* For $`|y|\le\varepsilon`$, $`\mathcal S(y)-\mathcal S(0)\le\frac12\varepsilon^2+\frac34\varepsilon+\varepsilon\le\frac94\varepsilon`$. So the denominator is at least $`2\varepsilon e^{-9/8}`$.

*Conclusion.* The part $`|y|\le\eta`$ contributes at most $`\eta`$ to the mean. The part $`|y|\gt \eta`$ contributes at most
$`\frac{e^{9/8}}{2\varepsilon}e^{1/2}\int_{|y|\gt \eta}|y|e^{-y^2/8\varepsilon}dy=4e^{13/8}e^{-\eta^2/8\varepsilon}\le21e^{-1/(8\eta)}`$. The function $`\eta^{-1}e^{-1/(8\eta)}`$ is increasing for $`\eta\lt \frac18`$, and at $`\eta=1/1600`$ we have $`21e^{-200}\lt \eta`$. So
the second part is at most $`\eta`$. $`\square`$

## 7. The curvature bound

**Lemma 7.** Let $`\varepsilon=\eta^3`$ with $`\eta\le1/1600`$. If $`\mathcal A_\varepsilon(K_1)`$ is not empty, then $`K_1\ge3.4\cdot10^{-6}\,\varepsilon^{-1/12}`$.

*Proof.* Let $`U\in\mathcal A_\varepsilon(K_1)`$ and $`k(X)=\|U_{YY}(X,\cdot,1)\|_{L^2_Y}`$, so $`\int k^2dX\le K_1^2`$. For almost every $`X`$ the function $`U(X,\cdot,1)`$ is in $`H^2(\mathbb R)`$ and even. So $`U_Y(X,0,1)=0`$,
$`|U_Y(X,Y,1)|\le|Y|^{1/2}k(X)`$ and

(12) $`U(X,Y,1)\ge b(X,1)-\frac23k(X)|Y|^{3/2}`$.

Let $`\sigma=\eta^{1/2}\le\frac1{40}`$. Let $`X\in[\frac14,\frac34]`$. Then $`F(-X)=0`$. At $`s=1`$ we have $`c=1+\sigma\le2`$, so by Lemma 6 and $`F(z)\ge z-\eta/2`$

$`J\ge(1+\sigma)U-X-\frac\eta2\ge(1+\sigma)(X-2\eta)-X-\frac\eta2-\frac43k|Y|^{3/2}\ge\frac\sigma4-\frac92\eta-\frac43k|Y|^{3/2}\ge\frac\sigma8-\frac43k|Y|^{3/2}`$.

The last step uses $`\frac92\eta\le\frac18\eta^{1/2}`$, which holds for $`\eta\le1/1296`$. The number $`k(X)`$ is positive, because $`b(X,1)\gt 0`$ and $`U(X,\cdot,1)\in L^2`$. For $`|Y|\le Y_*(X)=(3\sigma/(64k(X)))^{2/3}`$ we get $`J\ge\sigma/16`$. As $`J\ge0`$ everywhere,

$`I(1)\ge\int_{1/4}^{3/4}2Y_*\frac\sigma{16}dX=\frac{\sigma^{5/3}}8\Big(\frac3{64}\Big)^{2/3}\int_{1/4}^{3/4}k^{-2/3}dX`$.

By Jensen's inequality for the convex function $`q\mapsto q^{-1/3}`$ and $`q=k^2`$ on an interval of length $`\frac12`$, the last integral is at least $`\frac12(2K_1^2)^{-1/3}`$. So

(13) $`I(1)\ge c_1\sigma^{5/3}K_1^{-2/3}`$ with $`c_1=\frac1{16}2^{-1/3}(3/64)^{2/3}\gt 0.0064`$.

With (11) and $`\sigma^2=\eta`$ this gives $`0.0064\,\eta^{5/6}K_1^{-2/3}\le28\,\eta`$. Hence $`K_1\ge(0.0064/28)^{3/2}\eta^{-1/4}\ge3.4\cdot10^{-6}\varepsilon^{-1/12}`$. $`\square`$

## 8. Proof of the theorems

*Proof of Theorem 1.* Fix $`\nu,\kappa,K`$. Let $`\varepsilon=(1.6\cdot10^{-6}/K)^{12}`$ and $`M=\nu/\varepsilon`$. Then $`\eta=\varepsilon^{1/3}\le1/1600`$. For $`n\ge1`$ take $`h=1/n`$ and $`R=n`$.

Claim. There are $`n`$ and $`L_0`$ such that for every $`L\ge L_0`$ the solution with parameters $`(M,1/n,L)`$, $`R=n`$ and the profile $`a`$ of Section 2 has $`E(t)\ge K\delta`$ for some $`t\lt T^*`$ with $`t\le L^2/M`$.

Suppose the claim fails. Then for every $`n`$ there are arbitrarily large $`L`$ such that $`E\lt K\delta`$ at all times $`t\lt T^*`$ with $`t\le L^2/M`$. For each $`n`$ choose such an $`L_n`$ as large as required in the proof of Lemma 3. If $`T^*\le L_n^2/M`$, then $`E`$ is
bounded on $`[0,T^*)`$, against Lemma 1(ii). So $`T^*\gt L_n^2/M`$, and $`E\le K\delta`$ on $`0\le s\le1`$. Lemma 3 shows that $`\mathcal A_\varepsilon(K_1)`$ is not empty with
$`K_1=K\|a\|\,\|g''\|\le K(1+2\varepsilon)^{1/2}(3\sqrt{\pi/2})^{1/2}\le2K`$. Lemma 7 gives $`2K\ge3.4\cdot10^{-6}\varepsilon^{-1/12}=\frac{3.4}{1.6}K`$, which is false. This proves the claim.

Fix $`n`$ and $`L_0`$ from the claim. By Lemma 2, $`L\mapsto\delta(L)`$ is continuous on $`[L_0,\infty)`$ and tends to $`0`$. So it takes every value in $`(0,\delta_K]`$ with $`\delta_K=\delta(L_0)`$. The time satisfies
$`t\le L^2/M=M^3N^4h^{-6}\delta^{-4}`$, by $`L=M^2N^2h^{-3}\delta^{-2}`$. Here $`N`$ is bounded for $`L\ge L_0`$, and $`M,h`$ depend only on $`\nu,\kappa,K`$ once $`a,\chi`$ are fixed for each $`\varepsilon`$. This is $`t\le C_K\delta^{-4}`$. $`\square`$

*Proof of Theorem 2.* Put $`\theta=0`$ and omit the temperature equation. In Lemma 1 the terms with $`\theta`$ disappear, and (ii) uses only $`\nu\|\partial_xu\|^2_{H^2}`$. In (4), (5) and (8) the terms with $`\Theta`$ disappear. Lemma 3 gives the same class
$`\mathcal A_\varepsilon(K_1)`$. Sections 4 to 7 concern this class only. Section 8 is unchanged. $`\square`$

## 9. Remarks

1. *What is proved and what is not.* The amplification factor is unbounded over arbitrarily small data for each fixed pair. The proof is by contradiction at the step $`L\to\infty`$, so $`\delta_K`$ is not explicit. The bound of Lemma 7 has a very small constant. We
do not claim that the exponent $`1/12`$ is sharp. No simulation can confirm or refute that bound, because it is far below $`1`$ for every $`\varepsilon`$ that a computer can reach. We
do not claim blow-up, or that $`E`$ is unbounded for one fixed datum. We do not decide whether all small $`H^2`$ data have a global strong solution. The question does not need this. If the solution is not global, the answer is no for that reason, and if it is global,
Theorem 1 gives the amplification.
2. *Consistency with the periodic results.* On $`\mathbb T\times\mathbb R`$ and $`\mathbb T^2`$ stability holds. The horizontal length $`L`$ cannot be sent to infinity there. Theorem 1 needs $`L\sim\delta^{-2}`$.
3. *Time scale.* The partial result in the problem entry states a lower bound of order $`\beta\delta^{-4}`$ for the time needed to gain a small factor $`1+\beta`$. We do not use or reprove it. Together with it, Theorem 1 says that the time to gain any fixed factor
$`K\gt 1`$ is of order $`\delta^{-4}`$.
4. *Consistency with weighted results for the system without temperature.* The stability theorem of arXiv 2611.23937 (viscosity in one direction, plane) assumes a reflection symmetry and a small polynomially weighted norm of the vorticity. Theorem 2 shows that uniform
stability fails in $`H^2`$ without such extra assumptions. Our data are nonnegative on the axis, so they do not have that symmetry.
