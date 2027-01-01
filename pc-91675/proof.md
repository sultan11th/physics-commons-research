# Smooth exactly omnigenous equilibria with a magnetic axis and nested flux surfaces are axisymmetric, given arXiv:2612.38852, Theorem 1

## 1. Setting and results

Smooth means $`C^\infty`$. Analytic means real-analytic. $`U\subset\mathbb R^3`$ is an open solid torus, $`B\in C^\infty(U,\mathbb R^3)`$ has no zeros, $`p\in C^\infty(U)`$, and

```math
(\nabla\times B)\times B=\nabla p,\qquad \nabla\cdot B=0. \tag{1.1}
```

**Nested surfaces.** There are a closed field line $`\Gamma\subset U`$ (the axis) and a bounded smooth function $`s:U\setminus\Gamma\to(0,\infty)`$ with $`B\cdot\nabla s=0`$ and $`\nabla s\ne0`$. Its level sets $`S_s`$ are embedded tori around $`\Gamma`$ that shrink to $`\Gamma`$ as $`s\to0`$. This is the definition of [R], Section 2. A label that is not bounded can be replaced by $`s/(1+s)`$. This changes neither the surfaces nor the conditions below. The constant $`\mu_0`$ in $`(\nabla\times B)\times B=\mu_0\nabla p`$ is absorbed in $`p`$.

**Irrational surface.** A surface $`S_s`$ is called irrational if some field line in it is dense in it.

**Trapped orbits and mean drift.** A particle of mass $`m`$, charge $`q`$, energy per mass $`E`$ and magnetic moment per mass $`\mu\gt 0`$ has $`v_\parallel^2=2(E-\mu|B|)`$ and $`v_\perp^2=2\mu|B|`$ to lowest order. Put $`h=E/\mu`$. A trapped orbit on $`S_s`$ is given by a number $`h`$ and a bounded component $`c`$ of $`\{|B|\lt h\}`$ on a field line in $`S_s`$, with $`B\cdot\nabla|B|\ne0`$ at both ends of $`c`$. The particle bounces between the two ends in finite time. Its mean radial drift is the time average of $`v_d\cdot\nabla s`$ over one bounce, where

```math
v_d=\frac{m}{q|B|}\,b\times\bigl(v_\parallel^2\,\kappa+\mu\nabla|B|\bigr),\qquad b=B/|B|,\quad \kappa=(b\cdot\nabla)b .
```

An electrostatic potential that is constant on the surfaces changes nothing below. $`B`$ is **omnigenous on** $`S_s`$ if the mean radial drift is zero for every trapped orbit on $`S_s`$. The question uses the first-order velocity of [BMN], equation (9), $`v_\parallel b+\frac{mv_\parallel}{q|B|}(\nabla\times(v_\parallel b))_\perp`$ at fixed energy. Since $`(\nabla\times b)_\perp=b\times\kappa`$ and $`v_\parallel\nabla v_\parallel=-\mu\nabla|B|`$, its part orthogonal to $`b`$ is $`v_d`$. So the radial drift is the same, and the long-time average over a periodic bounce is the average over one bounce. Exact omnigenity in the question is the condition for every regular surface and every trapped orbit. It implies that $`B`$ is omnigenous on $`S_s`$ for every $`s`$. Only a dense set of irrational surfaces is used below.

**Quasisymmetry on a surface.** In Boozer angles $`(\vartheta,\varphi)`$ of $`S_s`$ (Lemma 3.1) one has $`|B|=\mathsf b(M\vartheta-N\varphi)`$ with coprime integers $`M,N`$ and a smooth $`2\pi`$-periodic $`\mathsf b`$. This is [R], Definition 2. The integers may depend on the surface, and constant $`|B|`$ on a surface is allowed.

**Theorem 1 (field lines are analytic in time).** Let $`u`$ be smooth on an open set $`O\subset\mathbb R^3`$ with $`\nabla\cdot u=0`$ and $`(\nabla\times u)\times u=\nabla q`$ for a smooth function $`q`$ on $`O`$. Then every solution of $`\dot x=u(x)`$ in $`O`$ is an analytic function of $`t`$.

**Theorem 2 (one surface).** Let $`(B,p)`$ satisfy (1.1) near an embedded torus $`S=S_s`$ that is a level set of a smooth $`s`$ with $`\nabla s\neq0`$ and $`B\cdot\nabla s=0`$, let $`B`$ have no zeros, and let $`S`$ be irrational. Then $`B`$ is omnigenous on $`S`$ if and only if $`B`$ is quasisymmetric on $`S`$.

**Theorem 3 (all surfaces).** Let $`(B,p)`$ be a smooth solution of (1.1) on $`U`$ without zeros and with nested surfaces. Let the set of labels $`s`$ for which $`S_s`$ is irrational and $`B`$ is omnigenous on $`S_s`$ be dense in the set of all labels. Then $`B`$ is quasisymmetric on every surface $`S_s`$.

**Theorem 4 (answer to the question, given [R], Theorem 1).** Let $`U`$ be a solid torus with magnetic axis $`\Gamma`$ as above. Under the hypotheses of Theorem 3, and given [R], Theorem 1, $`\Gamma`$ is a circle, and all rotations about its axis of rotation preserve $`U`$, $`B`$ and every flux surface. So every exactly omnigenous equilibrium of the class in the question is axisymmetric, and there is no non-axisymmetric example. Conversely, an axisymmetric equilibrium with nested surfaces, whose rotations preserve every surface, is omnigenous on every irrational surface.

**Theorem 5 (force balance is needed).** For every irrational $`\iota`$ there is a smooth positive function $`f`$ on the torus of angles $`(\vartheta,\varphi)`$ that satisfies the omnigenity condition (3.5) below along all lines $`\vartheta-\iota\varphi=`$ const and is not of the form $`\mathsf b(M\vartheta-N\varphi)`$.

Theorems 1, 2, 3 and 5 are proved here completely, up to textbook facts that are named where they are used. The first statement of Theorem 4 combines Theorem 3 with [R], Theorem 1. That theorem is a preprint of December 2026. Its author gives an overview of the proof and a Lean formalization, and writes that the complete proof was not personally checked by the author. We did not check it either. If it failed, Theorems 1, 2, 3 and 5 would still stand.

**Earlier results.** Cary and Shasharina [CS] state in their abstract of 1997 that exactly omnigenous magnetic strengths can be very far from quasihelical, but that all such magnetic strengths are nonanalytic. The reports in [BMN] and [LC] give this as: an analytic exactly omnigenous field strength is quasisymmetric. We could read only the abstract of [CS]. So we cannot say how close their argument is to Step 5 below, and we claim no priority for the idea of comparing the two sides of a maximum by an expansion. Chiba [C1, Theorem C.1 and Corollary 2.6] and [C2, Theorem 12.1(b)] proved for real-analytic equilibria that omnigenity on an irrational surface gives quasisymmetry, and that omnigenity on enough irrational surfaces gives axisymmetry. Steps 1, 3, 4 and 6 of Section 4 follow the same general line as that proof. What is new here is the smooth class. In a smooth equilibrium $`|B|`$ is analytic along the field lines only, and it is merely smooth across them. So analytic families of critical points, the preparation theorem and analytic continuation across field lines are not available. They are replaced by Sard's theorem (Step 2), a semicontinuity argument for maxima of varying order (Step 5), and continuation along single field lines (Step 7). The analyticity along field lines is stated in [R, Lemma 1] as a local version of a known fact on the Euler equations, see [CVW] and [GST]. We give a complete local proof.

## 2. Proof of Theorem 1

Fix $`x_0\in O`$. It is enough to show that $`t\mapsto\Phi_t(x_0)`$ is analytic near $`t=0`$, where $`\Phi_t`$ is the flow of $`u`$, because the same statement can be applied at every point of a trajectory.

**Notation.** Let $`\omega=\nabla\times u`$. For a matrix $`X`$ let $`\operatorname{ax}(X)=(X_{32}-X_{23},X_{13}-X_{31},X_{21}-X_{12})`$, so that $`\operatorname{ax}(Dv)=\nabla\times v`$ for $`(Dv)_{ij}=\partial_jv_i`$. Choose a ball $`\mathsf B`$ with centre $`x_0`$ and closure in $`O`$, and $`\zeta\in C_c^\infty(\mathsf B)`$ with $`\zeta=1`$ near $`x_0`$. Fix $`\gamma\in(0,1)`$.

**The localized flow.** For small $`|\tau|`$ define $`\eta_\tau(x)=\Phi_{\tau\zeta(x)}(x)`$ on $`\overline{\mathsf B}`$. This map is smooth in $`(\tau,x)`$, $`\eta_0=\mathrm{id}`$, and

```math
\partial_\tau\eta_\tau=\zeta\,v_\tau,\qquad v_\tau:=u\circ\eta_\tau. \tag{2.1}
```

Put $`A=D\eta_\tau`$. It is invertible for small $`|\tau|`$. The chain rule gives $`A(x)=D\Phi_\sigma(x)|_{\sigma=\tau\zeta(x)}+\tau v_\tau(x)\otimes\nabla\zeta(x)`$, and $`Dv_\tau=(Du\circ\eta_\tau)A`$.

**Transport of the curl.** From $`\nabla\times(\omega\times u)=0`$ and $`\nabla\cdot u=\nabla\cdot\omega=0`$ we get $`(u\cdot\nabla)\omega=(\omega\cdot\nabla)u`$. So $`\sigma\mapsto\omega(\Phi_\sigma(x))`$ and $`\sigma\mapsto D\Phi_\sigma(x)\omega(x)`$ solve the same linear equation $`\dot y=Du(\Phi_\sigma(x))y`$ with the same initial value. Hence they are equal. With the formula for $`A`$ this gives $`\omega\circ\eta_\tau=(A-\tau v_\tau\otimes\nabla\zeta)\,\omega`$.

**A div-curl system.** Since $`\nabla\cdot u=0`$ and $`\operatorname{ax}(Du)=\omega`$ at the points $`\eta_\tau(x)`$,

```math
\operatorname{tr}(Dv_\tau A^{-1})=0,\qquad \operatorname{ax}(Dv_\tau A^{-1})=(A-\tau v_\tau\otimes\nabla\zeta)\,\omega. \tag{2.2}
```

Write $`v_\tau=u+w`$. The function $`w`$ is smooth and vanishes outside $`K:=\operatorname{supp}\zeta`$, because $`\eta_\tau(x)=x`$ there. As $`\operatorname{tr}`$ and $`\operatorname{ax}`$ are linear, (2.2) is equivalent to

```math
\nabla\cdot w=\operatorname{tr}\bigl(D(u+w)(I-A^{-1})\bigr),\qquad \nabla\times w=\operatorname{ax}\bigl(D(u+w)(I-A^{-1})\bigr)+\bigl(A-I-\tau(u+w)\otimes\nabla\zeta\bigr)\omega . \tag{2.3}
```

**A left inverse.** Let $`\mathcal N g(x)=-\frac1{4\pi}\int g(y)|x-y|^{-1}dy`$, so $`\Delta\mathcal Ng=g`$ for $`g\in C_c^\gamma(\mathbb R^3)`$. Take $`\chi\in C_c^\infty(\mathsf B)`$ with $`\chi=1`$ on $`K`$, and put

```math
R(d,c)=\bigl(\nabla\mathcal N(\chi d)-\nabla\times\mathcal N(\chi c)\bigr)\big|_{\overline{\mathsf B}} .
```

By the classical Hölder estimates for the Newtonian potential, $`R`$ is a bounded operator from $`C^\gamma(\overline{\mathsf B})^{1+3}`$ to $`C^{1,\gamma}(\overline{\mathsf B})^3`$. If $`w\in C_c^\infty(\mathsf B)^3`$ vanishes outside $`K`$, then $`\nabla\cdot w`$ and $`\nabla\times w`$ vanish outside $`K`$, and
$`R(\nabla\cdot w,\nabla\times w)=\mathcal N(\nabla\nabla\cdot w-\nabla\times\nabla\times w)=\mathcal N\Delta w=w`$. So the function $`w`$ in (2.3) satisfies

```math
w=R\bigl(\text{right-hand sides of (2.3)}\bigr). \tag{2.4}
```

**Solving (2.4).** Let $`X=C^{1,\gamma}(\overline{\mathsf B})^3`$. For $`(\tau,\eta)\in\mathbb R\times X`$ near $`(0,\mathrm{id})`$ put $`A=D\eta`$. The map $`\eta\mapsto A^{-1}`$ is analytic near $`\mathrm{id}`$ with values in $`C^\gamma`$, by the Neumann series in the Banach algebra $`C^\gamma(\overline{\mathsf B})^{3\times3}`$. Equation (2.4) has the form $`w=\mathcal L_{\tau,\eta}w+g_{\tau,\eta}`$, with

```math
\mathcal L_{\tau,\eta}w=R\bigl(\operatorname{tr}(Dw(I-A^{-1})),\ \operatorname{ax}(Dw(I-A^{-1}))-\tau\,w\,(\nabla\zeta\cdot\omega)\bigr).
```

Both $`\mathcal L_{\tau,\eta}\in L(X)`$ and $`g_{\tau,\eta}\in X`$ depend analytically on $`(\tau,\eta)`$, and $`\|\mathcal L_{\tau,\eta}\|\le C(\|A-I\|_{C^\gamma}+\|I-A^{-1}\|_{C^\gamma}+|\tau|)\le\frac12`$ near $`(0,\mathrm{id})`$. So (2.4) has exactly one solution $`w=W(\tau,\eta)=(1-\mathcal L_{\tau,\eta})^{-1}g_{\tau,\eta}\in X`$, and $`W`$ is analytic near $`(0,\mathrm{id})`$.

**Conclusion.** By (2.1) and uniqueness in (2.4), $`\eta_\tau`$ solves the ordinary differential equation

```math
\frac{d\eta}{d\tau}=\zeta\,\bigl(u+W(\tau,\eta)\bigr)=:F(\tau,\eta),\qquad \eta_0=\mathrm{id}, \tag{2.5}
```

in the Banach space $`X`$. Here $`\tau\mapsto\eta_\tau\in X`$ is $`C^1`$, because $`\eta`$ is smooth in $`(\tau,x)`$ on a compact set. The right-hand side is analytic near $`(0,\mathrm{id})`$, so it extends to a bounded holomorphic map on a neighbourhood of $`(0,\mathrm{id})`$ in the complexification. The Picard iterates of the extended equation are holomorphic in $`\tau`$ on a small complex disc and converge uniformly there. Their limit is holomorphic in $`\tau`$, and for real $`\tau`$ it equals $`\eta_\tau`$ by uniqueness. Evaluation at $`x_0`$ is a bounded linear map on $`X`$, and $`\zeta(x_0)=1`$. So $`\tau\mapsto\eta_\tau(x_0)=\Phi_\tau(x_0)`$ is analytic near $`0`$. $`\square`$

Equation (1.1) has the form required in Theorem 1, with $`u=B`$ and $`q=p`$.

## 3. Preparations on one surface

**Lemma 3.1 (Boozer angles).** Let $`S`$ be as in Theorem 2, or let $`S=S_{s}`$ in Theorem 3. Then $`p`$ is constant on $`S`$, and $`S`$ has smooth angles $`(\vartheta,\varphi):S\to\mathbb T^2=(\mathbb R/2\pi\mathbb Z)^2`$ in which the forms

```math
\beta=B\cdot dx|_S,\qquad \gamma=\frac{\nabla s\times B}{|\nabla s|^2}\cdot dx\Big|_S
```

have constant coefficients. In the setting of Theorem 3, near each label $`s_0`$ there is a smooth family of parametrizations $`\epsilon_s:\mathbb T^2\to S_s`$ such that these angles, read in $`\mathbb T^2`$ through $`\epsilon_s`$, are diffeomorphisms of $`\mathbb T^2`$ that depend smoothly on $`s`$.

*Proof.* On an irrational surface $`p`$ is constant, because $`B\cdot\nabla p=0`$ and a field line is dense. In Theorem 3 irrational surfaces are dense, so $`p`$ is constant on every surface by continuity.

Let $`J=\nabla\times B`$. At points of $`S`$ with $`\nabla p\ne0`$, $`\nabla p`$ is parallel to $`\nabla s`$, and $`J\cdot\nabla p=0`$ gives $`J\cdot\nabla s=0`$. At points with $`\nabla p=0`$, $`J`$ is parallel to $`B`$ and again $`J\cdot\nabla s=0`$. So $`d\beta=0`$ on $`S`$. Let $`\bar\gamma=|\nabla s|^{-2}(\nabla s\times B)\cdot dx`$ near $`S`$. The two-form $`\iota_B\mathrm{vol}`$ is $`-ds\wedge\bar\gamma`$. To see this, note that both forms vanish on pairs of vectors tangent to the surfaces, since $`B`$ is tangent to them, and on $`(\nabla s/|\nabla s|^2,w)`$ with $`w`$ tangent both give $`-|\nabla s|^{-2}(\nabla s\times B)\cdot w`$. As $`d(\iota_B\mathrm{vol})=(\nabla\cdot B)\mathrm{vol}=0`$, we get $`ds\wedge d\bar\gamma=0`$, so $`d\gamma=0`$ on $`S`$. Further

```math
\beta(B)=|B|^2,\quad\beta(\nabla s\times B)=0,\quad\gamma(B)=0,\quad\gamma(\nabla s\times B)=|B|^2, \tag{3.1}
```

so $`\beta`$ and $`\gamma`$ are linearly independent at every point.

Let $`\epsilon:\mathbb T^2\to S`$ be a parametrization, and let $`F:\mathbb R^2\to\mathbb R^2`$ be a primitive of the pullback of $`(\beta,\gamma)`$ with $`F(0)=0`$. $`DF`$ is periodic and invertible, so $`|DF^{-1}|`$ is bounded, and $`F`$ is a diffeomorphism of $`\mathbb R^2`$ by Hadamard's theorem. Since $`DF`$ is periodic, $`F(y)=Ly+(\text{periodic})`$ with a matrix $`L`$. If $`L`$ were singular, the image of $`F`$ would lie in a strip, which is impossible. So $`L^{-1}F(y)=y+(\text{periodic})`$ induces a diffeomorphism of $`\mathbb T^2`$, and in these angles $`\beta`$ and $`\gamma`$ have constant coefficients.

In Theorem 3 the flow of $`\nabla s/|\nabla s|^2`$ carries $`S_{s_0}`$ to the nearby surfaces. The image of $`S_{s_0}`$ is open and closed in the connected surface $`S_s`$, so it is $`S_s`$. This gives $`\epsilon_s`$, smooth in $`s`$. Then $`F`$, $`L`$ and the angles are smooth in $`s`$. $`\square`$

One can choose $`\epsilon`$ such that the first angle runs along meridians and the second along longitudes as in [R]. A linear change of angles with matrix in $`GL_2(\mathbb Z)`$ does not affect quasisymmetry.

**Coordinates along the field lines.** Let $`S`$ be irrational. By (3.1) there are constant vector fields $`Y,X`$ in the angles, dual to $`(\beta,\gamma)`$, with

```math
B=|B|^2\,Y,\qquad \nabla s\times B=|B|^2X\qquad\text{on }S. \tag{3.2}
```

As a line of $`Y`$ is dense, $`Y=(Y_\vartheta,Y_\varphi)`$ has irrational slope. So $`Y_\varphi\neq0`$ and $`\iota:=Y_\vartheta/Y_\varphi`$ is irrational. On $`\mathbb R^2`$ use the coordinates $`a=\vartheta-\iota\varphi`$, $`x=\varphi`$, and let $`f(a,x)=|B|`$. The field lines are the lines $`a=`$ const. The function $`f`$ is smooth, positive, and invariant under the deck maps

```math
T_{m,n}(a,x)=\bigl(a+2\pi(m-\iota n),\,x+2\pi n\bigr),\qquad (m,n)\in\mathbb Z^2. \tag{3.3}
```

Write $`f_a=f(a,\cdot)`$, $`P=\partial_af`$, $`Q=\partial_xf`$, $`B_*=\max f`$. Every line $`a=`$ const is dense in $`S`$.

**Lemma 3.2.** For every $`a`$ the function $`f_a`$ is analytic on $`\mathbb R`$. If $`|B|`$ is not constant on $`S`$, no $`f_a`$ is constant.

*Proof.* Let $`x(t)`$ be the angle $`\varphi`$ along a field line $`\Phi_t`$. Then $`\dot x=Y_\varphi|B(\Phi_t)|^2`$ and $`|B(\Phi_t)|=|\partial_t\Phi_t|`$. By Theorem 1 this is analytic in $`t`$, as $`\partial_t\Phi_t\ne0`$. So $`x(t)`$ is analytic with derivative of one sign bounded away from $`0`$. Its inverse is analytic on $`\mathbb R`$, and so is $`f_a`$. If $`f_a`$ is constant for one $`a`$, then $`f`$ is constant by density. $`\square`$

**Lemma 3.3 (the condition in coordinates).** Put

```math
w_h(b)=\frac{2h-b}{b^2\sqrt{h-b}}=\frac{d}{db}\Bigl(-\frac{2\sqrt{h-b}}{b}\Bigr)\qquad(0\lt b\lt h). \tag{3.4}
```

$`B`$ is omnigenous on $`S`$ if and only if for all $`a`$ and $`h`$ and every bounded component $`c`$ of $`\{f_a\lt h\}`$ with $`Q\ne0`$ at both ends

```math
\int_c w_h(f_a)\,P(a,x)\,dx=0. \tag{3.5}
```

*Proof.* From (1.1), $`(B\cdot\nabla)B=\nabla(p+|B|^2/2)`$. The component orthogonal to $`B`$ gives $`|B|^2\kappa=\nabla_\perp(p+|B|^2/2)`$. On $`S`$ the vector $`\nabla p`$ is parallel to $`\nabla s`$, so $`(b\times\nabla p)\cdot\nabla s=0`$, and $`(b\times\kappa)\cdot\nabla s=|B|^{-1}(b\times\nabla|B|)\cdot\nabla s`$. With $`v_\parallel^2=2\mu(h-|B|)`$ this gives

```math
v_d\cdot\nabla s=\frac{m\mu}{q}\,\frac{2h-|B|}{|B|^3}\,(B\times\nabla|B|)\cdot\nabla s,\qquad (B\times\nabla|B|)\cdot\nabla s=\nabla|B|\cdot(\nabla s\times B)=|B|^2\,X|B|. \tag{3.6}
```

Here $`X=p_0\partial_a+q_0\partial_x`$ with constants $`p_0,q_0`$, and $`p_0\neq0`$ because $`X`$ and $`Y=Y_\varphi\partial_x`$ are independent. The arc length is $`d\ell=dx/(|Y_\varphi|f)`$ and the time is $`d\ell/|v_\parallel|`$ with $`|v_\parallel|=\sqrt{2\mu(h-f)}`$. So the drift collected over $`c`$ is a nonzero constant times

```math
\int_c w_h(f_a)\,(p_0P+q_0Q)\,dx .
```

Both passages over $`c`$ contribute the same amount. The bounce time is finite because $`Q\ne0`$ at the ends. The integral of $`w_h(f_a)Q`$ is the increment of $`-2\sqrt{h-f_a}/f_a`$ over $`c`$, which is $`0`$ because $`f_a=h`$ at both ends. This proves the lemma. $`\square`$

If $`f`$ is constant, Theorem 2 is trivial: there are no trapped orbits, and $`B`$ is quasisymmetric on $`S`$. **From here to the end of Section 4, $`f`$ is not constant and (3.5) holds**, except in Step 8.

## 4. Proof of Theorem 2

For $`h\lt B_*`$ and every $`a`$ all components of $`\{f_a\lt h\}`$ are bounded, because both halves of the dense line enter the open set $`\{f\gt h\}`$ again and again. By Lemma 3.2 the zeros of $`Q(a,\cdot)`$ and of $`f_a-h`$ are isolated for every $`a`$ and $`h`$.

### Step 1. Exact inversion

**Lemma 4.1.** Let $`h_0\lt B_*`$, and let $`c_0`$ be a component of $`\{f_a\lt h_0\}`$. Then $`\int_{c_0}g(f_a)\,P\,dx=0`$ for every bounded Borel function $`g`$.

*Proof.* Let $`\nu`$ be the finite signed measure on $`(0,h_0)`$ with $`\nu(E)=\int_{c_0\cap\{f_a\in E\}}f_a^{-2}P\,dx`$. The closure of $`c_0`$ contains finitely many critical points of $`f_a`$. For all other values $`h\lt h_0`$ the set $`c_0\cap\{f_a\lt h\}`$ is a finite union of components of $`\{f_a\lt h\}`$ with $`Q\neq0`$ at the ends. So (3.5) gives

```math
\int_{(0,h)}\frac{2h-b}{\sqrt{h-b}}\,d\nu(b)=0\qquad\text{for all but finitely many }h\lt h_0.
```

For $`b\lt c`$ the substitution $`h=b+(c-b)\sin^2t`$ gives

```math
\int_b^c\frac{2h-b}{\sqrt{(h-b)(c-h)}}\,dh=\int_0^{\pi/2}2\bigl(b+2(c-b)\sin^2t\bigr)dt=\pi c. \tag{4.1}
```

Multiply by $`(c-h)^{-1/2}`$, integrate over $`h\in(0,c)`$ with $`c\le h_0`$, and exchange the integrals. This is allowed since the integrand is positive for each $`b`$ and $`|\nu|`$ is finite. The result is $`\pi c\,\nu((0,c))=0`$ for all $`c\le h_0`$. So $`\nu=0`$, which is the claim. $`\square`$

**Corollary 4.2.** If $`b\lt h_0`$ is not a critical value of $`f_a`$ on $`c_0`$, then $`\sum P/|Q|=0`$, where the sum is over the points of $`c_0`$ with $`f_a=b`$.

*Proof.* Near $`b`$ the image of the measure $`P\,dx`$ under $`f_a`$ has the continuous density $`\sum P/|Q|`$. By Lemma 4.1 it is zero. $`\square`$

### Step 2. Extrema along the lines

**Lemma 4.3.** If $`e`$ is a local extremum of $`f_a`$, then $`P(a,e)=0`$.

*Proof.* If $`f_a(e)=B_*`$, then $`(a,e)`$ is a maximum of $`f`$ and $`P=0`$. Let $`f_a(e)=H\lt B_*`$ and suppose $`P(a,e)\ne0`$. We treat a local maximum and $`P(a,e)\gt 0`$. The other cases are the same up to signs, with levels tending to $`H`$ from above in the case of a minimum. Let $`\delta=P(a,e)/2`$.

*(i) A partner.* Let $`a'`$ be any number and $`e'`$ a local maximum of $`f_{a'}`$ with $`P(a',e')\gt \delta`$ and $`H'=f_{a'}(e')\lt B_*`$. Take $`h_0\in(H',B_*)`$ and the component $`c_0\ni e'`$ of $`\{f_{a'}\lt h_0\}`$. The extremum $`e'`$ is strict, since $`f_{a'}`$ is analytic and not constant. For $`b\lt H'`$ close to $`H'`$ there are two points near $`e'`$ with $`f_{a'}=b`$, and there $`P/|Q|\to+\infty`$ as $`b\to H'`$. By Corollary 4.2 there are other points $`y_b\in c_0`$ with $`f_{a'}(y_b)=b`$ and $`P/|Q|\to-\infty`$, since the number of points of $`c_0`$ on a level is bounded near $`H'`$. (The function $`f_{a'}`$ is analytic and not constant on the compact closure of $`c_0`$, so it has finitely many critical points there. Between two neighbouring ones it is strictly monotone and takes each value at most once.) Let $`y`$ be a limit point of $`y_b`$. Then $`f_{a'}(y)=H'`$, $`Q(a',y)=0`$ and $`P(a',y)\le0`$. In particular $`y\ne e'`$.

*(ii) An interval of lines.* Choose $`x_-\lt e\lt x_+`$ close to $`e`$ with $`f_a(x_\pm)\lt H`$ and $`P\gt \delta`$ on $`\{a\}\times[x_-,x_+]`$. For all $`a'`$ in an open interval $`I\ni a`$, $`f_{a'}`$ takes its maximum over $`[x_-,x_+]`$ at an interior point $`e(a')`$, $`P(a',e(a'))\gt \delta`$, and $`f_{a'}(e(a'))\lt B_*`$. By (i), for every $`a'\in I`$ the set

```math
N=\{(a',x,y):\ Q(a',x)=Q(a',y)=0,\ f(a',x)=f(a',y),\ P(a',x)\gt \delta,\ P(a',y)\le0\}
```

contains a point over $`a'`$.

*(iii) Sard.* Let $`W(a',x,y)=f(a',x)-f(a',y)`$. At points of $`N`$, $`\partial_{a'}W=P(a',x)-P(a',y)\gt 0`$. So near each point of $`N`$ the set $`\{W=0\}`$ is the graph $`a'=\mathcal A(x,y)`$ of a smooth function, and $`\nabla\mathcal A=(-Q(a',x),\,Q(a',y))/\partial_{a'}W=0`$ at the points of $`N`$. So the values $`a'`$ on this part of $`N`$ are critical values of $`\mathcal A`$. By Sard's theorem they form a null set. Countably many such neighbourhoods cover $`N`$. So the projection of $`N`$ to the $`a'`$-axis is a null set, which contradicts (ii). $`\square`$

### Step 3. Level sets are graphs, and wells have constant width

Let $`h\lt B_*`$ be a regular value of $`f:S\to\mathbb R`$ with $`h\gt \min f`$. We call such $`h`$ *good*. By Sard's theorem almost every $`h\in(\min f,B_*)`$ is good. Let $`L_h=\{f=h\}\subset\mathbb R^2`$.

**Lemma 4.4.** $`L_h`$ is the union of graphs $`x=r_i(a)`$, $`i\in\mathbb Z`$, of continuous functions $`r_i:\mathbb R\to\mathbb R`$ with $`r_i\lt r_{i+1}`$. For every $`a`$ the zeros of $`f_a-h`$ are exactly the numbers $`r_i(a)`$, and $`f_a-h`$ changes its sign at each of them.

*Proof.* Let $`(a_0,x_0)\in L_h`$. If $`Q\ne0`$ there, $`f_{a_0}-h`$ changes its sign at $`x_0`$. If $`Q=0`$, then $`P\ne0`$ because $`h`$ is regular. By Lemma 4.3 $`x_0`$ is not a local extremum of $`f_{a_0}`$, and since the zeros are isolated $`f_{a_0}-h`$ changes its sign at $`x_0`$. So the sign changes at every point of $`L_h`$.

Near a point with $`Q\neq0`$, $`L_h`$ is a graph over $`a`$ by the implicit function theorem. Near a point with $`Q=0`$, $`P\neq0`$ it is a graph $`a=\mathcal A(x)`$ with $`\mathcal A`$ smooth on an open interval, and $`f(a,x)-h`$ has the sign of $`P\cdot(a-\mathcal A(x))`$. As the sign of $`f(\mathcal A(x_1),x)-h`$ changes at $`x=x_1`$ for every $`x_1`$ in the interval, $`\mathcal A(x)-\mathcal A(x_1)`$ changes its sign at $`x_1`$. So the continuous function $`\mathcal A`$ has no local extremum in the interval, and it is strictly monotone. So near every point, $`L_h`$ is the graph of a continuous function of $`a`$ defined on an open interval around $`a_0`$. By compactness of $`L_h`$ modulo the maps (3.3), which act on $`a`$ by translations, there is one $`\delta\gt 0`$ such that through every point of $`L_h`$ there is a continuous graph in $`L_h`$ over $`(a_0-\delta,a_0+\delta)`$.

Two continuous graphs in $`L_h`$ over a common interval that meet in a point coincide, because the set where they agree is closed, and it is open by the local description. So a graph can be extended by steps of length $`\delta/2`$ to all of $`\mathbb R`$, and $`L_h`$ is a disjoint union of graphs over $`\mathbb R`$. For fixed $`a`$ they meet the line in the zeros of $`f_a-h`$. These are isolated, and by density of the line they are unbounded in both directions. So the graphs can be numbered by $`\mathbb Z`$ in increasing order. $`\square`$

If $`f\lt h`$ between $`r_i`$ and $`r_{i+1}`$ (for one $`a`$, and then for all $`a`$), we call the region between them a well of level $`h`$.

**Lemma 4.5.** The width $`r_{i+1}(a)-r_i(a)`$ of a well of good level $`h`$ does not depend on $`a`$.

*Proof.* Let $`G`$ be smooth with $`G(b)=0`$ for $`b\ge h'`$, where $`h'\lt h`$, and let $`\Psi(a)=\int_{r_i(a)}^{r_{i+1}(a)}G(f)\,dx`$. Near a given $`a_0`$ the integrand vanishes near both ends of the interval, so $`\Psi`$ is differentiable and $`\Psi'(a)=\int_{r_i(a)}^{r_{i+1}(a)}G'(f)P\,dx=0`$ by Lemma 4.1 with $`h_0=h`$. So $`\Psi`$ is constant. Let $`G`$ increase to the indicator function of $`(-\infty,h)`$. By monotone convergence the width is constant. $`\square`$

### Step 4. The maxima

Let $`Z=\{f=B_*\}\subset\mathbb R^2`$.

**Lemma 4.6.** $`Z`$ is the union of graphs $`x=g_j(a)`$, $`j\in\mathbb Z`$, of continuous functions on $`\mathbb R`$ with $`g_j\lt g_{j+1}`$, and for every $`a`$ the zeros of $`f_a-B_*`$ are exactly the numbers $`g_j(a)`$.

*Proof.* Let $`z=(a_0,x_0)\in Z`$. For a good $`h`$ let $`V^h(z)`$ be the connected component of $`\{f\gt h\}`$ that contains $`z`$. By Lemma 4.4 it is the region $`l^h(a)\lt x\lt r^h(a)`$ between two consecutive graphs. For good $`h\lt h'`$ we have $`V^{h'}(z)\subset V^h(z)`$. So as $`h`$ increases to $`B_*`$, $`l^h`$ increases to a lower semicontinuous function $`l`$, and $`r^h`$ decreases to an upper semicontinuous function $`r`$, with $`l\le r`$. On $`l(a)\le x\le r(a)`$ we have $`f\ge h`$ for all good $`h`$, so $`f=B_*`$. As $`f_a`$ is analytic and not constant, $`l(a)=r(a)=:g(a)`$. So $`g`$ is continuous, its graph lies in $`Z`$, and $`g(a_0)=x_0`$. If the graphs obtained from $`z`$ and $`z'`$ have a common point, then $`V^h(z)=V^h(z')`$ for all good $`h`$, and the graphs coincide. So $`Z`$ is a disjoint union of such graphs.

For fixed $`a`$ the zeros of $`f_a-B_*`$ are isolated. They are unbounded in both directions. To see this, take one graph $`g`$ and pairs $`(m,n)`$ with $`|m-\iota n|\le1`$ and $`n\to\pm\infty`$. The map $`T_{m,n}`$ carries the graph of $`g`$ to a graph in $`Z`$ whose value at $`a`$ is $`g(a-2\pi(m-\iota n))+2\pi n`$. This tends to $`\pm\infty`$. $`\square`$

The maps $`T_{m,n}`$ permute the graphs $`g_j`$ and preserve their order. So $`T_{m,n}`$ carries the graph of $`g_j`$ to the graph of $`g_{j+\nu(m,n)}`$ with a homomorphism $`\nu:\mathbb Z^2\to\mathbb Z`$:

```math
g_{j+\nu(m,n)}\bigl(a+2\pi(m-\iota n)\bigr)=g_j(a)+2\pi n. \tag{4.2}
```

By the last part of the proof, $`\nu\neq0`$. Let $`\nu(\mathbb Z^2)=N_0\mathbb Z`$ with $`N_0\ge1`$. The kernel of $`\nu`$ is generated by a primitive pair $`(m_0,n_0)`$. Fix $`(m_1,n_1)`$ with $`\nu(m_1,n_1)=N_0`$, and put

```math
t_0=2\pi(m_0-\iota n_0)\neq0,\qquad t_1=2\pi(m_1-\iota n_1).
```

The quotient $`t_1/t_0`$ is irrational. Indeed, $`t_1=rt_0`$ with $`r\in\mathbb Q`$ gives $`m_1-rm_0=\iota(n_1-rn_0)`$, so both sides vanish, and $`(m_1,n_1)=r(m_0,n_0)`$ contradicts $`\nu(m_1,n_1)\neq0`$. We use the following fact twice.

> (F) Let $`c:\mathbb R\to\mathbb R`$ be continuous with period $`t_0`$, and let $`c(a+t)=c(a)+C`$ for all $`a`$ with a constant $`C`$, where $`t/t_0`$ is irrational. Then $`c`$ is constant.

Indeed $`c`$ is bounded, so $`C=0`$. Then the set of periods of $`c`$ is dense in $`\mathbb R`$.

**Lemma 4.7.** For every $`j`$ there is a number $`D_j`$ with $`g_{j+1}-g_j=D_j`$. There is $`h_j\lt B_*`$ such that for good $`h\in(h_j,B_*)`$ the graphs $`r_j^h`$ (right boundary of $`V^h`$ at $`g_j`$) and $`l_{j+1}^h`$ (left boundary of $`V^h`$ at $`g_{j+1}`$) bound a well, and $`W_j(h):=l_{j+1}^h(a)-r_j^h(a)`$ does not depend on $`a`$.

*Proof.* Fix one number $`a_0`$. On $`(g_j(a_0),g_{j+1}(a_0))`$ we have $`f_{a_0}\lt B_*`$, and $`f_{a_0}`$ has finitely many local maxima there. Let $`h_j\lt B_*`$ be larger than all these maximal values and larger than $`\min f`$ on this interval. For good $`h\in(h_j,B_*)`$ the set $`\{f_{a_0}\lt h\}`$ is an interval inside $`(g_j(a_0),g_{j+1}(a_0))`$, since between two components there would be a local maximum with value at least $`h`$. Its ends are $`r_j^h(a_0)`$ and $`l_{j+1}^h(a_0)`$. So these two graphs are consecutive in the numbering of Lemma 4.4, for all $`a`$. By Lemma 4.5 the width is constant. As $`h\to B_*`$ along good values, $`r_j^h\to g_j`$ and $`l_{j+1}^h\to g_{j+1}`$ pointwise, so $`g_{j+1}-g_j`$ is constant. $`\square`$

**Lemma 4.8.** $`g_j(a)=\lambda a+\text{const}_j`$ with $`\lambda=n_0/(m_0-\iota n_0)`$ for all $`j`$.

*Proof.* By Lemma 4.7, $`g_{j-N_0}-g_j`$ is constant. So (4.2) for $`(m_1,n_1)`$ gives $`g_j(a+t_1)=g_{j-N_0}(a)+2\pi n_1=g_j(a)+\text{const}`$. For $`(m_0,n_0)`$ it gives $`g_j(a+t_0)=g_j(a)+2\pi n_0=g_j(a)+\lambda t_0`$. So $`c(a)=g_j(a)-\lambda a`$ satisfies the hypotheses of (F). $`\square`$

### Step 5. Series at the maxima

Fix $`j`$ and $`a`$. The function $`f_a`$ is analytic with a strict local maximum $`B_*`$ at $`g_j(a)`$. So

```math
f_a(g_j(a)+y)=B_*-A_j(a)\,y^{2k_j(a)}(1+O(y)),\qquad A_j(a)\gt 0,\quad k_j(a)\in\{1,2,\dots\}.
```

There is an analytic function $`\xi(y)=A_j^{1/2k_j}y(1+O(y))`$ with $`B_*-f_a(g_j(a)+y)=\xi(y)^{2k_j}`$. Let

```math
X_j(a,\sigma)=\sum_{m\ge1}c_{j,m}(a)\,\sigma^m,\qquad c_{j,1}(a)=A_j(a)^{-1/2k_j(a)}\gt 0,
```

be the inverse function of $`\xi`$, a convergent power series. For good $`h\lt B_*`$ close enough to $`B_*`$ (depending on $`a`$) the points $`r_j^h(a)`$ and $`l_j^h(a)`$ lie in the domain where $`\xi`$ is monotone, so with $`\varepsilon=B_*-h`$

```math
r_j^h(a)-g_j(a)=X_j\bigl(a,\varepsilon^{1/2k_j(a)}\bigr),\qquad l_j^h(a)-g_j(a)=X_j\bigl(a,-\varepsilon^{1/2k_j(a)}\bigr). \tag{4.3}
```

This is the place where analyticity at the maximum is used. The two sides of a maximum are given by one series. With Lemma 4.7 we get, for good $`h`$ close to $`B_*`$ (depending on $`a`$),

```math
X_j\bigl(a,\varepsilon^{1/2k_j(a)}\bigr)-X_{j+1}\bigl(a,-\varepsilon^{1/2k_{j+1}(a)}\bigr)=E_j(h):=D_j-W_j(h). \tag{4.4}
```

The right-hand side does not depend on $`a`$. For $`q\in\mathbb Q`$, $`q\gt 0`$, let $`C_j(a,q)=c_{j,m}(a)`$ if $`m=2k_j(a)q`$ is an integer, and $`C_j(a,q)=0`$ otherwise. Let $`\varsigma_j(a,q)=(-1)^{m+1}`$ in the first case and $`1`$ in the second. For fixed $`a`$ the left side of (4.4) is a convergent power series in a root of $`\varepsilon`$, and the coefficient of $`\varepsilon^q`$ is $`C_j(a,q)+\varsigma_{j+1}(a,q)C_{j+1}(a,q)`$. The left sides for two values of $`a`$ agree for a sequence $`\varepsilon\to0`$, so all their coefficients agree:

```math
C_j(a,q)+\varsigma_{j+1}(a,q)\,C_{j+1}(a,q)=E_j(q)\quad\text{does not depend on }a. \tag{4.5}
```

**Lemma 4.9.** $`k_j(a)`$ does not depend on $`a`$.

*Proof.* If the derivative $`\partial_x^{2k}f`$ is nonzero at $`(a_0,g_j(a_0))`$, it is nonzero at $`(a,g_j(a))`$ for $`a`$ near $`a_0`$. So $`k_j`$ is upper semicontinuous. $`Z`$ is compact modulo the maps (3.3), so $`k_j`$ is bounded. Let $`K_j=\max_ak_j(a)`$. The set $`\mathcal C_j=\{a:k_j(a)=K_j\}`$ is closed and not empty. Put

```math
y_j(a)=C_j\bigl(a,1/2K_j\bigr)=\begin{cases}A_j(a)^{-1/2K_j}\gt 0,&a\in\mathcal C_j,\\0,&a\notin\mathcal C_j.\end{cases}
```

The second line holds because for $`k_j(a)\lt K_j`$ all exponents $`m/2k_j(a)`$ exceed $`1/2K_j`$. On $`\mathcal C_j`$ the number $`-A_j(a)`$ is the Taylor coefficient of $`f_a`$ of order $`2K_j`$ at $`g_j(a)`$, so $`A_j`$ is continuous on $`\mathcal C_j`$. So $`y_j`$ is upper semicontinuous on $`\mathbb R`$. It is continuous along $`\mathcal C_j`$, positive there, and zero on the open complement.

*Observation.* If $`y_j`$ is continuous on $`\mathbb R`$, then $`\mathcal C_j=\{y_j\gt 0\}`$ is open. It is also closed and not empty, so $`\mathcal C_j=\mathbb R`$.

Now compare $`j`$ and $`j+1`$, and use (4.5) with $`q=1/2\max(K_j,K_{j+1})`$. Then $`C_j`$ and $`C_{j+1}`$ are both nonnegative, since only the first coefficients $`m=1`$ can occur, and $`\varsigma_{j+1}=1`$ whenever $`C_{j+1}\ne0`$.

*Case $`K_j=K_{j+1}`$.* Then $`y_j+y_{j+1}`$ is constant. So $`y_j`$ is a constant minus an upper semicontinuous function, hence lower semicontinuous, hence continuous. By the observation $`k_j=K_j`$ everywhere.

*Case $`K_j\gt K_{j+1}`$.* Here $`C_{j+1}(a,1/2K_j)=0`$ for all $`a`$. So $`y_j`$ is constant, and $`k_j=K_j`$ everywhere.

*Case $`K_j\lt K_{j+1}`$.* As in the second case, now for $`j+1`$, we get $`k_{j+1}=K_{j+1}`$ everywhere. By Lemma 4.10 below, whose proof uses only that the order is constant on the curve in question, all $`c_{j+1,m}`$ are continuous. Now use (4.5) with $`q=1/2K_j`$. The number $`\varsigma_{j+1}(a,q)`$ does not depend on $`a`$, and $`C_{j+1}(\cdot,q)`$ is continuous. So $`y_j=C_j(\cdot,1/2K_j)`$ is continuous, and $`k_j=K_j`$ everywhere. $`\square`$

**Lemma 4.10.** If $`k_j(a)=k`$ for all $`a`$, then every $`c_{j,m}`$ is a continuous function of $`a`$.

*Proof.* The Taylor coefficients of $`f_a`$ at $`g_j(a)`$ are continuous in $`a`$, since $`f`$ is smooth and $`g_j`$ is continuous. Those of order $`1,\dots,2k-1`$ vanish, and the one of order $`2k`$ is $`-A_j(a)\lt 0`$. So the coefficients of $`\xi`$ are polynomials in $`A_j^{\pm1/2k}`$ and the higher Taylor coefficients, and by inversion of series the same holds for $`c_{j,m}`$. $`\square`$

### Step 6. The series do not depend on the line

**Lemma 4.11.** Every $`c_{j,m}`$ is constant.

*Proof.* Fix $`j`$ and $`m`$, and let $`q=m/2k_j`$. By Lemma 4.9 the signs $`\varsigma_i(q)`$ do not depend on $`a`$. By Lemma 4.10 the functions $`C_i(\cdot,q)`$ are continuous. Since $`f\circ T_{m',n'}=f`$, (4.2) gives

```math
k_{i+\nu(m',n')}=k_i,\qquad C_{i+\nu(m',n')}\bigl(a+2\pi(m'-\iota n'),q\bigr)=C_i(a,q). \tag{4.6}
```

With $`(m_0,n_0)`$ this says that $`C_j(\cdot,q)`$ has period $`t_0`$. By (4.5), $`C_{i+1}=\varsigma_{i+1}(E_i-C_i)`$. Apply this $`2N_0`$ times. The result is $`C_{j+2N_0}(a,q)=\theta\,C_j(a,q)+\text{const}`$ with $`\theta=\prod_{i=1}^{2N_0}(-\varsigma_{j+i})`$. As $`\varsigma_{i+N_0}=\varsigma_i`$, the product is a square, so $`\theta=1`$. With (4.6) for $`2(m_1,n_1)`$ we get $`C_j(a,q)=C_{j+2N_0}(a+2t_1,q)=C_j(a+2t_1,q)+\text{const}`$. As $`2t_1/t_0`$ is irrational, (F) shows that $`C_j(\cdot,q)=c_{j,m}`$ is constant. $`\square`$

### Step 7. Continuation along the field lines

Fix one $`j`$. By Lemmas 4.9 and 4.11 the order $`k_j`$ and the series $`X_j(a,\cdot)`$ do not depend on $`a`$. So its inverse $`\xi`$, and with it the Taylor series of $`y\mapsto f_a(g_j(a)+y)`$ at $`y=0`$, do not depend on $`a`$. This function is analytic on all of $`\mathbb R`$ by Lemma 3.2. So there is one function $`F:\mathbb R\to\mathbb R`$ with

```math
f(a,g_j(a)+y)=F(y)\qquad\text{for all }a,y\in\mathbb R.
```

By Lemma 4.8, $`f(a,x)=F(x-\lambda a-\text{const})`$. Moreover

```math
x-\lambda a=\varphi-\frac{n_0(\vartheta-\iota\varphi)}{m_0-\iota n_0}=\frac{m_0\varphi-n_0\vartheta}{m_0-\iota n_0}.
```

So $`|B|=\mathsf b(n_0\vartheta-m_0\varphi)`$ with a smooth function $`\mathsf b`$. The integers $`n_0,m_0`$ are coprime. Take integers $`k,l`$ with $`n_0k-m_0l=1`$. Since $`|B|`$ does not change under $`(\vartheta,\varphi)\mapsto(\vartheta+2\pi k,\varphi+2\pi l)`$, $`\mathsf b`$ is $`2\pi`$-periodic. So $`B`$ is quasisymmetric on $`S`$.

### Step 8. The converse

Let $`S`$ be irrational and $`|B|=\mathsf b(M\vartheta-N\varphi)`$ on $`S`$. Then $`f(a,x)=\mathsf b(Ma+(M\iota-N)x)`$ and $`M\iota-N\neq0`$. So $`P=\frac{M}{M\iota-N}Q`$, and (3.5) holds because $`\int_cw_h(f_a)Q\,dx=0`$, as in the proof of Lemma 3.3. This completes the proof of Theorem 2. $`\square`$

## 5. Proof of Theorems 3 and 4

**Theorem 3.** By Theorem 2, $`B`$ is quasisymmetric on $`S_s`$ for a dense set of labels $`s`$. Let $`s_0`$ be any label, and let $`s_i\to s_0`$ be labels from this set. By Lemma 3.1 the functions $`f_i=|B|`$ on $`S_{s_i}`$, written in the angles, converge uniformly on $`\mathbb T^2`$ to $`f_\infty=|B|`$ on $`S_{s_0}`$, written in Boozer angles of $`S_{s_0}`$. We have $`f_i=\mathsf b_i(M_i\vartheta-N_i\varphi)`$ with coprime $`(M_i,N_i)`$. So the Fourier coefficient $`\hat f_i(k)`$, $`k\in\mathbb Z^2`$, vanishes unless $`k\in\mathbb Z(M_i,-N_i)`$.

*Case 1: $`|(M_i,N_i)|`$ is unbounded.* Pass to a subsequence on which it tends to infinity. For each fixed $`k\neq0`$ we have $`\hat f_i(k)=0`$ for large $`i`$, so $`\hat f_\infty(k)=0`$. So $`f_\infty`$ is constant, and $`B`$ is quasisymmetric on $`S_{s_0}`$.

*Case 2: it is bounded.* Pass to a subsequence on which $`(M_i,N_i)=(M,N)`$ is constant. Then $`\hat f_\infty`$ vanishes outside $`\mathbb Z(M,-N)`$. So $`f_\infty=\mathsf b_\infty(M\vartheta-N\varphi)`$ with $`\mathsf b_\infty(v)=\sum_l\hat f_\infty(lM,-lN)e^{ilv}`$. This is smooth, because the Fourier coefficients of a smooth function decay faster than any power. $`\square`$

**Theorem 4, first part.** By Theorem 3, $`B`$ is quasisymmetric on every flux surface in the sense of [R], Definition 2. The hypotheses of [R], Theorem 1 are (1.1), nested flux surfaces, a field without zeros, and this property. It gives that $`\Gamma`$ is a circle and that the rotation around its centre preserves $`B`$ and every flux surface.

**Theorem 4, converse.** Let the rotations $`R_v`$ preserve $`B`$ and every surface. On an irrational surface $`S`$ each $`R_v`$ preserves $`B`$ and $`\nabla s`$, so it preserves $`\beta`$ and $`\gamma`$. (Here $`s\circ R_v=s`$, and $`R_v`$ is a proper isometry, so it is compatible with the cross product.) So the generator $`k`$ of the rotations satisfies $`\mathcal L_k\beta=\mathcal L_k\gamma=0`$. As $`\beta`$ and $`\gamma`$ are closed, $`\beta(k)`$ and $`\gamma(k)`$ are constant on $`S`$. So $`k`$ is a constant vector field in the angles, and $`k|B|=0`$. If $`k`$ is parallel to $`B`$, then $`|B|`$ is constant along the field lines and there are no trapped orbits. Otherwise $`k=k_1\partial_a+k_2\partial_x`$ with $`k_1\neq0`$, so $`P=-(k_2/k_1)Q`$, and (3.5) holds as in Step 8. $`\square`$

**Remarks on the hypotheses.**

1. The question assumes that the irrational surfaces are dense among all surfaces and that the drift condition holds on every surface. Theorem 4 needs the drift condition only on a dense set of irrational surfaces.
2. An interval of surfaces on which the transform is one constant rational number is not covered. On a single surface with closed field lines the profile of $`|B|`$ can be shifted from line to line without violating (3.5) (this was noted in [C1], Appendix C).
3. Theorem 2 needs no axis. The proof of Theorem 3 needs no axis either. On a toroidal shell with a smooth equilibrium it still gives quasisymmetry on every surface. Whether this implies axisymmetry on a shell is known for real-analytic fields under conditions on the transform [C2]. For smooth fields on shells it is open as far as we know.
4. Pressure may be constant on some or on all surfaces. Vacuum and force-free fields are included.

## 6. Proof of Theorem 5

Let $`f_0(X)=1+\frac15\cos X`$ on $`[0,2\pi]`$, and let

```math
w(b)=\tfrac45\exp\Bigl(-\frac{1}{5(6/5-b)}\Bigr)\ (b\lt 6/5),\qquad w(6/5)=0 .
```

The function $`w\circ f_0`$ is smooth on $`[0,2\pi]`$ and vanishes to infinite order at both ends. Its derivative is smaller than $`1`$ in absolute value. To see this, put $`d=6/5-f_0(X)=\frac15(1-\cos X)\in[0,\frac25]`$. Then $`\sin^2X=5d(2-5d)\le10d`$, and

```math
\Bigl|\frac{d}{dX}w(f_0(X))\Bigr|=\frac45e^{-1/5d}\,\frac1{5d^2}\,\frac{|\sin X|}5\le\frac{4\sqrt{10}}{125}\,d^{-3/2}e^{-1/5d}\le\frac{4\sqrt{10}}{125}\Bigl(\frac{15}{2e}\Bigr)^{3/2}\lt \frac12 .
```

(The function $`z^{3/2}e^{-z/5}`$ of $`z=1/d`$ has its maximum at $`z=15/2`$.) So for every $`\theta_0`$ the map $`X\mapsto X+w(f_0(X))\sin\theta_0`$ is an increasing diffeomorphism of $`[0,2\pi]`$. Let $`\mathcal X(\theta_0,\cdot)`$ be its inverse. Define

```math
f(\vartheta,\varphi)=f_0\bigl(\mathcal X(\vartheta-\iota\varphi,\varphi)\bigr),\qquad 0\le\varphi\le2\pi,
```

and extend it with period $`2\pi`$ in $`\varphi`$. It is $`2\pi`$-periodic in $`\vartheta`$. Near $`\varphi=0`$ and $`\varphi=2\pi`$ the function $`f-f_0(\varphi)`$ is smooth and vanishes to infinite order at $`\varphi=0`$ and $`\varphi=2\pi`$. So $`f`$ is a smooth function on the torus.

*The drift condition.* The maximum $`6/5`$ of $`f`$ is attained exactly on $`\varphi\in2\pi\mathbb Z`$. So for $`h\le6/5`$ every component $`c`$ of $`\{f\lt h\}`$ on a line $`\vartheta-\iota\varphi=a`$ lies in one interval $`(2\pi j,2\pi(j+1))`$. Put $`\theta_0=a+2\pi j\iota`$ and $`\varphi=2\pi j+X+w(f_0(X))\sin\theta_0`$. On the line, $`f=f_0(X)`$ and $`c=\{f_0(X)\lt h\}`$. Differentiation of the last formula with respect to $`a`$ at fixed $`\varphi`$ gives

```math
0=\frac{\partial X}{\partial a}\,\frac{\partial\varphi}{\partial X}+w(f_0(X))\cos\theta_0,\qquad\text{so}\quad P\,d\varphi=f_0'(X)\frac{\partial X}{\partial a}\frac{\partial\varphi}{\partial X}dX=-\cos\theta_0\,w(f_0(X))f_0'(X)\,dX .
```

So the integral in (3.5) is $`-\cos\theta_0\int w_h(f_0)w(f_0)f_0'\,dX`$ over an interval at whose ends $`f_0`$ has the same value $`h`$. The integrand is the derivative of a function of $`f_0`$ that is continuous up to $`h`$. So the integral is $`0`$. For $`h\gt 6/5`$ there are no bounded components.

*Not quasisymmetric.* Suppose $`f=\mathsf b(M\vartheta-N\varphi)`$ with coprime $`M,N`$. The set where $`f=6/5`$ is $`\{\varphi=0\}`$ on the torus, so $`\mathsf b(M\vartheta)=6/5`$ for all $`\vartheta`$. As $`f`$ is not constant, $`M=0`$, and $`f`$ depends on $`\varphi`$ only. But $`P=-f_0'\,w(f_0)\cos\theta_0/(\partial\varphi/\partial X)`$ is not zero if $`X\in(0,\pi)`$ and $`\cos\theta_0\neq0`$. This is a contradiction. $`\square`$

The proof of Theorem 2 uses force balance only through Theorem 1 and the Boozer angles. So $`f`$ is not analytic along all lines, and by Theorem 2 it is not the field strength of a smooth equilibrium on an irrational surface in Boozer angles. That smooth non-analytic omnigenous field strengths exist without force balance is known from [CS]. The example is included to show which step fails: equation (4.3).

## 7. What the program checks

`verify.py` does not prove the theorems. It tests the identities (2.2) on an explicit three-dimensional equilibrium, checks (3.4) and (4.1) symbolically, tests (4.3) for maxima of orders 2, 4 and 6, tests a linearised form of Theorem 2, tests (3.6) and the mean drift on explicit equilibria from [L], and tests the example of Theorem 5.

## References

- [R] F. Rudolph, Quasisymmetric MHD equilibria with nested flux surfaces are axisymmetric, arXiv:2612.38852.
- [C1] F. Chiba, doi:10.5281/zenodo.25574479 (publication date 24 December 2026, uploaded 23 December 2026).
- [C2] F. Chiba, doi:10.5281/zenodo.25586361 (publication date 24 December 2026).
- [CS] J. R. Cary, S. G. Shasharina, Omnigenity and quasihelicity in helical plasma confinement systems, Phys. Plasmas 4, 3323-3333 (1997), doi:10.1063/1.872473. Only the abstract was read.
- [BMN] J. W. Burby, R. S. MacKay, S. Naik, arXiv:2211.13367.
- [LC] M. Landreman, P. J. Catto, arXiv:1112.5725.
- [L] M. Landreman, arXiv:2609.26742.
- [CVW] P. Constantin, V. Vicol, J. Wu, arXiv:1403.5749.
- [GST] O. Glass, F. Sueur, T. Takahashi, arXiv:1003.4172.
