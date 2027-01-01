# Smooth contact forms under (H2) without elliptic orbits in the fibre class

## 1. Statement

Conventions. $`(M^{2n+1},\xi)`$ is Boothby-Wang over the closed connected symplectic manifold $`(N^{2n},\omega)`$, with projection $`\pi`$. The form $`\beta`$ has Reeb flow $`R_\beta`$ generating the free circle action. We scale $`\beta`$ and $`\omega`$ so that simple orbits of $`R_\beta`$ have period 1. Then $`d\beta=\pi^*\omega`$ and $`[\omega]`$ is integral. The fibre class is $`a`$ and $`\varphi`$ is a fibre. "Elliptic" means that all multipliers of the linearized return map on $`\xi`$ lie on the unit circle. "Hyperbolic" means that none does. (H2) says: $`\omega`$ vanishes on $`\pi_2(N)`$ and $`\pi_1(N)`$ is torsion-free. The base satisfies $`c_1(TN)=\lambda\omega`$.

We say that $`\omega`$ has a *bounded primitive* if its lift to the universal cover of $`N`$ equals $`d\tilde\sigma`$ with $`\sup|\tilde\sigma|\lt \infty`$ for the lifted metric.

**Theorem 1.** Assume (H2), $`c_1(TN)=\lambda\omega`$, and that $`\omega`$ has a bounded primitive. Then $`\xi`$ is supported by a $`C^\infty`$ contact form $`\alpha`$ with these properties. It has finitely many closed orbits in class $`a`$. All of them are non-degenerate and hyperbolic. Each of them satisfies $`|\mu_{CZ}(\gamma)-\mu_{RS}(\varphi)|\le n`$.

**Theorem 2.** Let $`N=T^{2n}`$ with a symplectic form that is linear in suitable coordinates. Then $`\xi`$ is supported by a $`C^\infty`$ contact form $`\alpha`$ with these properties. It has finitely many closed orbits in class $`a`$. All of them are non-degenerate and none is elliptic. Each of them satisfies $`|\mu_{CZ}(\gamma)-\mu_{RS}(\varphi)|\le n`$. For $`n=1`$ all of them are hyperbolic.

**Corollary 3.** (a) For every $`n\ge1`$ there are Boothby-Wang manifolds of dimension $`2n+1`$ with (H2) to which Theorem 1 applies. (b) For $`n=1`$ every Boothby-Wang manifold with (H2) carries a smooth supporting form that satisfies the index hypothesis and whose closed orbits in class $`a`$ are all hyperbolic.

For a non-degenerate orbit $`\mu_{CZ}^+=\mu_{CZ}`$. So every form above satisfies the hypothesis $`\mu_{CZ}^+(\gamma)\le\mu_{RS}(\varphi)+n`$ of case (H2), and it has no elliptic closed orbit in class $`a`$. The question "must $`\alpha`$ have such an orbit" under "either (H1) or (H2)" therefore has the answer **No**. Nothing is claimed about case (H1).

*Proof of Corollary 3 from the theorems.* (a) Let $`\Sigma`$ be a closed surface of genus $`h\ge2`$, with an area form $`\omega_0`$ of total area $`2h-2`$, and $`N=\Sigma^n`$ with the sum $`\omega`$ of the pulled back forms. Then $`[\omega]`$ is integral, so a circle bundle with a connection form $`\beta`$, $`d\beta=\pi^*\omega`$, exists. We have $`c_1(TN)=-[\omega]`$, so $`\lambda=-1`$. The universal cover is contractible, so $`\pi_2(N)=0`$, and $`\pi_1(N)`$ is torsion-free. The form $`\omega_0`$ equals $`c\,\omega_{hyp}+d\sigma_0`$ with a constant $`c`$ and a 1-form $`\sigma_0`$ on $`\Sigma`$, because $`H^2(\Sigma;\mathbb R)`$ is one-dimensional. On the upper half plane $`\omega_{hyp}=dx\wedge dy/y^2=d(dx/y)`$ and $`|dx/y|=1`$. So $`c\,dx/y+\tilde\sigma_0`$ is a bounded primitive of $`\tilde\omega_0`$. Sums of such primitives are bounded on the product.
(b) For $`n=1`$ the base is a closed oriented surface. The sphere violates (H2), since $`\omega`$ is non-zero on $`\pi_2(S^2)`$. For genus at least 2 the argument in (a) gives a bounded primitive for every area form, and Theorem 1 applies. For genus 1, Moser's theorem gives coordinates in which the area form is linear, and Theorem 2 applies. $`\square`$

**What was known.** The local step of Section 3 for $`n=1`$ is not new. Colin, Ghiggini and Honda (arXiv:1208.1074, Lemma 2.5.4) raise the rotation at an elliptic orbit to a half turn and add a small quadratic saddle. The orbit becomes negative hyperbolic and no other orbit with intersection number 1 appears. Bao and Honda (arXiv:1412.0276, Theorem 2.0.2) state the resulting theorem: on a closed 3-manifold a $`C^1`$-small smooth change of a non-degenerate contact form makes all orbits of action less than a given $`L`$ hyperbolic. Shibata (arXiv:2612.21436, Lemma 4.1) and Wang (arXiv:2612.27827, Proposition 2.8) use smooth doublings with one fixed point in dimension 2 and in every even dimension, as the first step of $`C^2`$ constructions. Wang's Remark 1.1 announces, from a companion manuscript that we could not find, a $`C^2`$ form without any non-hyperbolic closed orbit on every prequantization bundle. None of these sources treats the class $`a`$ for $`C^\infty`$ forms, the index hypothesis, or the hypothesis (H2).

What is new here: the reduction that only orbits of winding number one matter and that they are short (Sections 4 and 5), which allows $`C^\infty`$, the tube lemma with explicit inequalities for small boundary rotation and with saddle planes in every dimension (Lemma 5), the index bound, and the resulting answer to the question.

## 2. Preliminaries

**Lemma 0 (the class $`a`$).** Under (H2) the class $`a`$ is central of infinite order in $`\pi_1(M)`$. A closed curve $`\gamma`$ freely homotopic to $`\varphi^k`$ is in class $`a`$ only if $`k=1`$. If $`\gamma`$ is in class $`a`$, then $`\bar\gamma=\pi\circ\gamma`$ is contractible, and for every disc $`D\to N`$ bounding $`\bar\gamma`$

```math
\int_\gamma\beta-\int_D\omega=1.\qquad(1)
```

*Proof.* In the homotopy sequence $`\pi_2(N)\to\pi_1(S^1)=\mathbb Z\to\pi_1(M)\to\pi_1(N)`$ the first map is, up to sign, the integral of $`\omega`$. It is zero, so $`a`$ has infinite order. The circle action makes $`a`$ commute with every loop, so $`a`$ is central and its conjugacy class is $`\{a\}`$. If $`a^k`$ is conjugate to $`a`$ then $`a^{k-1}=1`$ and $`k=1`$. The projection of $`\varphi`$ is a constant, so $`\bar\gamma`$ is contractible. Over $`D`$ the pulled back bundle is trivial, $`\beta=d\theta+\tau`$ with $`d\tau=\omega`$. So $`\int_\gamma\beta-\int_D\omega=\int_\gamma d\theta=k`$, where $`\gamma`$ is homotopic to $`\varphi^k`$. Hence $`k=1`$. $`\square`$

**The cut-off.** Let $`f(t)=e^{-1/t}`$ for $`t\gt 0`$ and $`f(t)=0`$ for $`t\le0`$. Put $`u=(s-\frac14)/\frac34`$ and $`b(s)=f(1-u)/(f(u)+f(1-u))`$. Then $`b`$ is smooth and non-increasing on $`[0,\infty)`$, $`b=1`$ on $`[0,\frac14]`$ and $`b=0`$ on $`[1,\infty)`$.

**Lemma 1.** $`|b'|\le B:=11`$.

*Proof.* For $`0\lt u\lt 1`$ we have $`b=1/(1+e^{h})`$ with $`h=\frac1{1-u}-\frac1u`$. So $`|db/du|=h'\,b(1-b)\le h'e^{-|h|}`$ with $`h'=\frac1{(1-u)^2}+\frac1{u^2}`$. By the symmetry $`u\mapsto1-u`$ let $`u\le\frac12`$ and $`v=1/u\ge2`$. Then $`|h|\ge v-2`$ and $`h'\le v^2+4`$. The function $`(v^2+4)e^{2-v}`$ has derivative $`(2v-v^2-4)e^{2-v}\lt 0`$, so it is at most its value 8 at $`v=2`$. Hence $`|b'|\le\frac43\cdot8\lt 11`$. $`\square`$

Put $`m=\int_0^\infty b\in[\frac14,1]`$ and $`G_\delta(I)=-\delta\int_{I/\delta}^\infty b(s)\,ds`$ for $`\delta\gt 0`$. Then $`G_\delta'=b(I/\delta)`$, $`-\delta\le-\delta m\le G_\delta\le0`$, $`G_\delta=0`$ for $`I\ge\delta`$, and $`G_\delta(I)=I-\delta m`$ for $`I\le\delta/4`$.

**Reeb fields.** For a smooth $`K\gt 0`$ on $`M`$ let $`\alpha=\beta/K`$. It supports $`\xi`$.

**Lemma 2.** (a) $`R_\alpha=K R_\beta+X`$, where $`X\in\xi`$ and $`i_Xd\beta=-dK`$ on $`\xi`$.
(b) Let $`\beta=d\theta+\frac12\sum_j(x_jdy_j-y_jdx_j)`$ on (ball)$`\times\mathbb R/\mathbb Z`$. Write $`z_j=(x_j,y_j)`$, $`I_j=|z_j|^2/2`$, and $`\nabla_j`$ for the gradient in $`z_j`$. Along the flow

```math
\dot\theta=K-\tfrac12\textstyle\sum_jz_j\cdot\nabla_jK,\qquad x_j\dot y_j-y_j\dot x_j=z_j\cdot\nabla_jK,\qquad \frac{d}{dt}(x_jy_j)=x_j\partial_{x_j}K-y_j\partial_{y_j}K+x_jy_j\,\partial_\theta K.
```

*Proof.* (a) Let $`R`$ be the right side. Then $`\alpha(R)=1`$. On all vectors $`i_Xd\beta=-dK+dK(R_\beta)\beta`$. From $`d\alpha=K^{-1}d\beta-K^{-2}dK\wedge\beta`$ we get $`i_Rd\alpha=K^{-1}(i_Xd\beta+dK)-K^{-2}dK(R)\beta=K^{-1}dK(R_\beta)\beta-K^{-2}dK(R)\beta`$. Also $`dK(R)=K\,dK(R_\beta)+dK(X)`$, and $`dK(X)=-d\beta(X,X)+dK(R_\beta)\beta(X)=0`$. So $`i_Rd\alpha=0`$.
(b) The fields $`e_{x_j}=\partial_{x_j}+\frac{y_j}2\partial_\theta`$ and $`e_{y_j}=\partial_{y_j}-\frac{x_j}2\partial_\theta`$ span $`\xi`$ and $`d\beta=\sum dx_j\wedge dy_j`$. So $`X=\sum(-e_{y_j}K)e_{x_j}+(e_{x_j}K)e_{y_j}`$. Hence $`\dot x_j=-\partial_{y_j}K+\frac{x_j}2\partial_\theta K`$ and $`\dot y_j=\partial_{x_j}K+\frac{y_j}2\partial_\theta K`$. Also $`\dot\theta=K+\sum\frac12(y_j\dot x_j-x_j\dot y_j)`$. Inserting gives the three formulas. $`\square`$

**Lemma 3 (short periods).** Let $`Y`$ be a smooth vector field on a closed manifold $`N`$. There is $`L\lt \infty`$ such that for every $`\varepsilon\gt 0`$ each non-constant periodic orbit of $`\varepsilon Y`$ has period at least $`2\pi/(\varepsilon L)`$.

*Proof.* Embed $`N`$ in some $`\mathbb R^m`$ and let $`L\gt 0`$ be an upper bound of the norm of the derivative of $`Y:N\to\mathbb R^m`$ on unit tangent vectors. Let $`u`$ be a non-constant orbit of $`\varepsilon Y`$ with period $`\tau`$, and $`v=\dot u`$. Then $`v`$ has mean zero and $`|\dot v|\le\varepsilon L|v|`$. Wirtinger's inequality gives $`\int_0^\tau|v|^2\le(\tau/2\pi)^2\int_0^\tau|\dot v|^2\le(\tau\varepsilon L/2\pi)^2\int_0^\tau|v|^2`$. Since $`v\ne0`$, $`\tau\ge2\pi/(\varepsilon L)`$. $`\square`$

**Lemma 4 (normal form).** Let $`H`$ be a Morse function on $`N`$ and $`p`$ a critical point of index $`k`$. Fix a Darboux chart centred at $`p`$, a quadratic form $`Q`$ of index $`k`$ that is non-degenerate, and a neighbourhood $`W`$ of $`p`$ that contains no other critical point of $`H`$. There is a Morse function that equals $`H`$ outside $`W`$, has the same critical points with the same values, and equals $`H(p)+Q`$ near $`p`$ in the chart.

*Proof.* By the Morse lemma and a linear change there is a chart $`\psi`$ at $`p`$ with $`H=H(p)+Q\circ\psi`$ near $`p`$. A reflection in $`O(Q)`$ has determinant $`-1`$, so we may take $`\psi`$ with the same orientation as the Darboux chart $`\phi`$. The germ $`\psi^{-1}\circ\phi`$ fixes $`p`$ and preserves the orientation. Such a germ is isotopic to the identity through germs that fix $`p`$: first scale it to its linear part, then use that $`GL^+(2n,\mathbb R)`$ is connected. By isotopy extension there is a diffeomorphism $`\Psi`$ of $`N`$, supported in $`W`$, with $`\Psi(p)=p`$ and $`\psi\circ\Psi=\phi`$ near $`p`$. Take $`H\circ\Psi`$. It equals $`H`$ outside $`W`$. Its critical points are the points $`\Psi^{-1}(x)`$ with $`x`$ critical for $`H`$. Since $`\Psi(p)=p`$ and $`\Psi`$ is the identity at all other critical points, the critical points and their values do not change. $`\square`$

## 3. The tube

Let $`E\sqcup S=\{1,\dots,n\}`$ be a partition, where $`E`$ or $`S`$ may be empty, and let $`s_j\in\{1,-1\}`$ for $`j\in E`$. Fix $`\rho\gt 0`$. Let $`V=\{\sum I_j\le4\rho\}`$ and $`U=\{\sum I_j\le2\rho\}`$ in $`\mathbb R^{2n}`$. On $`V\times\mathbb R/\mathbb Z`$ with the form $`\beta`$ of Lemma 2(b) let

```math
K_0=\kappa_0+\varepsilon\Big(\sum_{j\in E}s_jI_j+\sum_{j\in S}Q_j\Big),\qquad Q_j=\tfrac12(x_j^2-y_j^2),
```

where $`\kappa_0=1+\varepsilon c`$ and $`|c|\le h_0`$. Put $`\rho_j=\sum_{i\ne j}I_i`$, $`\sigma=\sum_{j\in E}s_j`$ and

```math
K=K_0+g\sum_{j\in E}s_jG_\delta(I_j)\,b(\rho_j/\rho)+\eta\,b\Big(\frac{\sum_iI_i}\rho\Big)\sum_{j\in E}\mathrm{Re}\big(e^{-2\pi is_j\theta}z_j^2\big),\qquad g=\frac{\pi\kappa_0-\varepsilon}{1+\pi\delta m\sigma}.
```

In the last sum $`z_j=x_j+iy_j`$. The function $`K`$ is smooth. For $`n=1`$ we have $`\rho_1=0`$ and $`b(\rho_1/\rho)=1`$. The parameters are restricted by

- (S1) $`\varepsilon(h_0+9\rho+1)\le\frac1{100}`$,
- (S2) $`\delta\le\min\{\rho/2,\ \frac1{800n},\ \frac{\varepsilon\rho}{8nB}\}`$,
- (S3) $`0\lt \eta(2+2B+2\pi\rho)\le\varepsilon/4`$.

The perturbation $`K-K_0`$ vanishes outside $`\{\sum I_j\le\rho+\delta\}\subset\{\sum I_j\le\frac32\rho\}`$. Indeed $`G_\delta(I_j)b(\rho_j/\rho)\neq0`$ forces $`I_j\lt \delta`$ and $`\rho_j\lt \rho`$.

**Lemma 5.** Under (S1) to (S3) the following holds on $`V\times\mathbb R/\mathbb Z`$.
(a) $`0\lt g\le4`$, $`|K-1|\le\frac1{50}`$ and $`|\dot\theta-1|\le\frac1{50}`$.
(b) For $`j\in E`$ and $`z_j\ne0`$ the angular speed $`\omega_j`$ of $`z_j`$ satisfies $`\frac\varepsilon4\le s_j\omega_j\le\frac72\varepsilon+g`$, and $`0\lt s_j\omega_j/\dot\theta\lt 2\pi`$.
(c) For $`j\in S`$ we have $`\frac d{dt}(x_jy_j)\ge\frac\varepsilon4|z_j|^2`$.
(d) The set $`\{z_j=0\}`$ is invariant for every $`j`$.
(e) The only closed orbit that stays in $`V\times\mathbb R/\mathbb Z`$ and winds once in the $`\theta`$-direction is the central fibre $`\{z=0\}`$.

*Proof.* First bound of $`g`$. By (S1), $`0.99\le\kappa_0\le1.01`$ and $`\varepsilon\le0.01`$. By (S2), $`\pi\delta m|\sigma|\le\pi/800\lt 0.01`$. So $`0\lt g\le1.01\pi/0.99\lt 4`$.

Derivatives in an elliptic plane. Let $`j\in E`$. Apart from the $`\eta`$-term, $`K`$ depends on $`z_j`$ only through $`I_j`$, and its derivative in $`I_j`$ is

```math
w_j=s_j\big(\varepsilon+g\,b(I_j/\delta)b(\rho_j/\rho)\big)+r_j,\qquad r_j=\frac g\rho\sum_{i\in E,i\ne j}s_iG_\delta(I_i)b'(\rho_i/\rho).
```

Here $`|r_j|\le4n\delta B/\rho\le\varepsilon/2`$ by (S2). For $`j\in S`$ the same terms give $`\nabla_jK=\varepsilon(x_j,-y_j)+r_jz_j`$ plus the $`\eta`$-term, with the same bound for $`r_j`$.

The $`\eta`$-term. Let $`q`$ denote it. On its support $`\sum I_i\le\rho`$, so $`|\sum_{E}\mathrm{Re}(\cdot)|\le\sum|z_i|^2\le2\rho`$ and $`|q|\le2\rho\eta`$. For $`j\in E`$,

```math
|z_j\cdot\nabla_jq|\le2\eta|z_j|^2+\eta\frac B\rho|z_j|^2\cdot2\rho=\eta(2+2B)|z_j|^2\le\tfrac\varepsilon4|z_j|^2 .
```

For $`j\in S`$ only the cut-off depends on $`z_j`$. So $`|x_j\partial_{x_j}q-y_j\partial_{y_j}q|`$ and $`|z_j\cdot\nabla_jq|`$ are at most $`2B\eta|z_j|^2`$. Finally $`|\partial_\theta K|=|\partial_\theta q|\le2\pi\eta\cdot2\rho`$.

(b), first part. By Lemma 2 the angular speed is $`\omega_j=z_j\cdot\nabla_jK/|z_j|^2=w_j+z_j\cdot\nabla_jq/|z_j|^2`$. So $`s_j\omega_j\ge\varepsilon-\frac\varepsilon2-\frac\varepsilon4`$ and $`s_j\omega_j\le\varepsilon+g+\frac\varepsilon2+\frac\varepsilon4`$.

(a) The function $`K_0-\kappa_0`$ is homogeneous of degree 2 in $`z`$, so $`K_0-\frac12\sum z_j\cdot\nabla_jK_0=\kappa_0`$. By Lemma 2, $`\dot\theta-\kappa_0`$ is therefore $`(K-K_0)-\frac12\sum z_j\cdot\nabla_j(K-K_0)`$. Here $`|K-K_0|\le gn\delta+2\rho\eta\le4n\delta+2\rho\eta`$. For $`j\in E`$ the bounds above give $`\frac12|z_j\cdot\nabla_j(K-K_0)|\le gI_jb(I_j/\delta)+\frac\varepsilon2I_j+\frac\varepsilon4I_j\le4\delta+\frac34\varepsilon I_j`$, since $`I_jb(I_j/\delta)\le\delta`$. For $`j\in S`$ they give at most $`\frac34\varepsilon I_j`$. With $`\sum I_j\le4\rho`$ we get

```math
|\dot\theta-1|\le\varepsilon h_0+4n\delta+2\rho\eta+4n\delta+3\rho\varepsilon\le\varepsilon(h_0+4\rho)+8n\delta\le\tfrac1{50}.
```

We used $`2\rho\eta\le\rho\varepsilon`$ from (S3), $`8n\delta\le\frac1{100}`$ from (S2), and (S1). Since $`|K_0-\kappa_0|\le\varepsilon\sum I_j\le4\rho\varepsilon`$, also $`|K-1|\le\varepsilon(h_0+5\rho)+4n\delta\le\frac1{50}`$.

(b), second part. $`s_j\omega_j/\dot\theta\le(\frac72\cdot0.01+1.01\pi/0.99)/0.98\lt 3.4\lt 2\pi`$, and it is positive.

(c) By Lemma 2, $`\frac d{dt}(x_jy_j)=\varepsilon(x_j^2+y_j^2)+r_j(x_j^2-y_j^2)+(x_j\partial_{x_j}q-y_j\partial_{y_j}q)+x_jy_j\partial_\theta q`$. With $`|x_jy_j|\le\frac12|z_j|^2`$ this is at least $`(\varepsilon-\frac\varepsilon2-2B\eta-2\pi\eta\rho)|z_j|^2\ge\frac\varepsilon4|z_j|^2`$.

(d) Where $`z_j=0`$ we have $`\nabla_jK=0`$, because $`K`$ is a smooth function of $`I_j`$, $`Q_j`$ and $`\mathrm{Re}(e^{-2\pi is_j\theta}z_j^2)`$ and of the other variables. So $`\dot z_j=0`$ there by the formulas in the proof of Lemma 2(b).

(e) The central fibre is an orbit by (d). Let $`\gamma`$ be a closed orbit as in (e) with $`z_j\not\equiv0`$ for some $`j`$. By (d) $`z_j`$ never vanishes. If $`j\in S`$, then $`x_jy_j`$ is periodic and strictly increasing by (c), a contradiction. If $`j\in E`$, then the total angle of $`z_j`$ along $`\gamma`$ is a multiple of $`2\pi`$. It equals $`\int_0^1(\omega_j/\dot\theta)\,d\theta`$, whose absolute value lies strictly between 0 and $`2\pi`$ by (b), a contradiction. $`\square`$

**Lemma 6 (the centre).** Let $`\kappa=K|_{z=0}`$. The linearized return map of the central fibre is a direct sum over the planes. In a plane $`j\in E`$ its eigenvalues are $`-e^{2\eta/\kappa}`$ and $`-e^{-2\eta/\kappa}`$. In a plane $`j\in S`$ they are $`e^{\varepsilon/\kappa}`$ and $`e^{-\varepsilon/\kappa}`$. So the central fibre is hyperbolic and non-degenerate. In the circle-invariant trivialization of $`\xi`$ its index is $`\mu_{CZ}=\sigma=\sum_{j\in E}s_j\in[-n,n]`$.

*Proof.* Near $`z=0`$ all cut-offs are 1 and $`G_\delta(I)=I-\delta m`$. So $`\kappa=\kappa_0-g\delta m\sigma`$, and by the choice of $`g`$

```math
\varepsilon+g=\pi\kappa .
```

Hence near 0 we have $`K=\kappa+\pi\kappa\sum_Es_jI_j+\varepsilon\sum_SQ_j+\eta\sum_E\mathrm{Re}(e^{-2\pi is_j\theta}z_j^2)`$. To first order in $`z`$ we have $`\dot\theta=\kappa`$ and $`\dot z_j=i\nabla_jK`$. With $`\theta\in[0,1]`$ as the time this reads

```math
\frac{dz_j}{d\theta}=i\pi s_jz_j+i\frac{2\eta}\kappa e^{2\pi is_j\theta}\bar z_j\quad(j\in E),\qquad \frac{dz_j}{d\theta}=\frac{i\varepsilon}\kappa\bar z_j\quad(j\in S).
```

For $`j\in E`$ put $`z_j=e^{i\pi s_j\theta}u`$. Then $`u'=ic\bar u`$ with $`c=2\eta/\kappa`$, that is, $`u_1'=cu_2`$ and $`u_2'=cu_1`$. So $`z_j(1)=-u(1)`$, and the return map is 
```math
-\begin{pmatrix}\cosh c&\sinh c\\ \sinh c&\cosh c\end{pmatrix},
```
with eigenvalues $`-e^{\pm c}`$. For $`j\in S`$ the same computation without rotation gives $`e^{\pm\varepsilon/\kappa}`$.

On the central fibre $`K=\kappa`$ is constant and $`dK=0`$. So $`d\alpha=d\beta/\kappa`$ on $`\xi`$ there, and the linear flow is a path $`\Gamma`$ of symplectic matrices for $`\sum dx_j\wedge dy_j`$. It is generated by $`J_0A(\theta)`$ with the symmetric matrix $`A`$ given by the quadratic part of $`K/\kappa`$. Replace $`c`$ by $`c'\in[0,c]`$ in all planes $`j\in E`$. The end points keep the eigenvalues $`-e^{\pm c'}\ne1`$, so the path stays non-degenerate and the index does not change. At $`c'=0`$ the matrix $`A`$ is constant, with eigenvalues $`\pi s_j`$ (twice) for $`j\in E`$ and $`\pm\varepsilon/\kappa`$ for $`j\in S`$. All of them are non-zero and smaller than $`2\pi`$ in absolute value. By the signature property $`\mu_{CZ}=\frac12\mathrm{Sign}(A)=\sum_Es_j`$. (With the opposite sign convention for $`J_0`$ the index changes sign. The bound $`|\mu_{CZ}|\le n`$ is the same.) $`\square`$

**Index of the fibre.** The index in arXiv:1411.2543 (Section 3, the text before formula (3.10)) is defined as follows. One fixes a closed curve $`\varphi`$ in class $`a`$ and a symplectic trivialization of $`\xi`$ over it, and transports the trivialization to the other closed orbits in class $`a`$ along homotopies. Since $`c_1(TN)=\lambda\omega`$, the class $`c_1(\xi)`$ vanishes on $`H_2(M;\mathbb Z)`$ (Remark 2.3 there), so the result does not depend on the homotopy. By formula (3.10) and Remark 2.4 there, another trivialization over $`\varphi`$ shifts all these indices by the same number, so the difference $`\mu_{CZ}^{\pm}(\gamma)-\mu_{RS}(\varphi)`$ does not depend on the choice. We take a fibre as $`\varphi`$, with the circle-invariant trivialization. In the circle-invariant trivialization of $`\xi`$ over a fibre the linearized flow of $`R_\beta`$ is the identity. So $`\mu_{RS}(\varphi)=0`$. Fibres over different points are homotopic through fibres, and the invariant trivializations correspond under this homotopy. So all indices of fibres over critical points may be computed in the invariant trivialization and compared with $`\mu_{RS}(\varphi)=0`$.

## 4. Proof of Theorem 1

*Choice of $`H`$.* Let $`H`$ be a Morse function on $`N`$. Let $`p`$ be a critical point of index $`k`$. Put $`|S_p|=\min(k,2n-k)`$. Let the other $`n-|S_p|`$ planes form $`E_p`$, with all $`s_j=1`$ if $`k\le n`$ and all $`s_j=-1`$ if $`k\gt n`$. The form $`\sum_{E_p}s_jI_j+\sum_{S_p}Q_j`$ has index $`k`$: for $`k\le n`$ there are $`k`$ saddle planes with one negative direction each, and for $`k\gt n`$ the index is $`(2n-k)+2(k-n)=k`$. By Lemma 4 we may assume that $`H`$ has this form, plus the constant $`H(p)`$, in a Darboux chart at each critical point $`p`$. Choose $`\rho\gt 0`$ so small that the sets $`V_p=\{\sum I_j\le4\rho\}`$ are disjoint and lie in these charts. Let $`U_p=\{\sum I_j\le2\rho\}`$. Let $`h_0=\max|H|`$. Over $`V_p`$ the bundle is trivial, and the fibre coordinate can be chosen with $`\beta=d\theta+\frac12\sum(x_jdy_j-y_jdx_j)`$, since both sides differ by a closed form on a ball.

*Definition of $`\alpha`$.* Let $`K=1+\varepsilon H`$ outside $`\bigcup\pi^{-1}(V_p)`$ and let $`K`$ be given by Section 3 in each $`\pi^{-1}(V_p)`$, with the same $`\varepsilon,\delta,\eta`$. The perturbations vanish near the boundary of $`\pi^{-1}(U_p)`$ and outside it, so $`K`$ is smooth. Let $`\alpha=\beta/K`$.

*Choice of parameters.* Fix a metric on $`N`$. Let $`\bar X`$ be the projection of $`X`$ to $`TN`$ and $`\mu=\sup|\bar X|`$. By Lemma 2(a), $`\mu\le C\sup|dK|_\xi|`$ with $`C=C(N,\omega)`$. In $`V_p`$, with Euclidean norms, $`K-1-\varepsilon H`$ has these horizontal derivatives. The $`g`$-terms contribute at most $`4n\big(\sqrt{2\delta}+\delta B\sqrt{2/\rho}\big)`$, since $`|\nabla I_j|=|z_j|\le\sqrt{2\delta}`$ where $`G_\delta'(I_j)\ne0`$, and $`|\nabla\rho_j|\le\sqrt{2\rho}`$ where $`b'(\rho_j/\rho)\neq0`$. The $`\eta`$-term contributes at most $`\eta\sqrt{2\rho}\,(2+2B+2\pi\rho)`$, where the last summand comes from $`\frac12|z|\,|\partial_\theta K|`$. So for fixed $`\rho`$ we have $`\mu\to0`$ as $`\varepsilon,\delta,\eta\to0`$. Let $`d_0\gt 0`$ be smaller than the distance from $`U_p`$ to the complement of $`V_p`$, for all $`p`$. Let $`L`$ be the constant of Lemma 3 for the Hamiltonian field $`Y`$ of $`H`$, and let $`C_\sigma=\sup|\tilde\sigma|`$. Choose first $`\varepsilon`$, then $`\delta`$, then $`\eta`$ so small that (S1) to (S3) hold and

```math
C_\sigma\mu\le\tfrac14,\qquad 2\mu\lt d_0,\qquad \varepsilon L\lt \pi .
```

*Orbits in class $`a`$ are short.* Let $`\gamma`$ be a closed orbit of $`\alpha`$ in class $`a`$ with period $`T`$. Here $`\int_\gamma\beta=\int_0^TK\,dt\ge\frac34T`$, by Lemma 5(a) in the tubes and by (S1) outside. By Lemma 0 $`\bar\gamma`$ bounds a disc $`D`$. It lifts to the universal cover, and $`|\int_D\omega|=|\int_{\tilde\gamma}\tilde\sigma|\le C_\sigma\mu T\le\frac14T`$. So (1) gives $`1\ge\frac12T`$, that is, $`T\le2`$. The length of $`\bar\gamma`$ is at most $`2\mu\lt d_0`$.

*Case 1: $`\bar\gamma`$ meets some $`U_p`$.* Then $`\bar\gamma\subset V_p`$. In $`\pi^{-1}(V_p)`$ the curve $`\gamma`$ is homotopic to $`\varphi^k`$, where $`k`$ is its winding number in $`\theta`$. By Lemma 0, $`k=1`$. By Lemma 5(e), $`\gamma`$ is the fibre over $`p`$.

*Case 2: $`\bar\gamma`$ meets no $`U_p`$.* Then $`K=1+\varepsilon H`$ along $`\gamma`$, and $`\bar\gamma`$ is an orbit of $`\varepsilon Y`$ of period $`T\le2\lt 2\pi/(\varepsilon L)`$. By Lemma 3 it is constant. So it is a critical point of $`H`$ and lies in some $`U_p`$, a contradiction.

So the closed orbits in class $`a`$ are exactly the fibres over the critical points of $`H`$. By Lemma 6 each is non-degenerate and hyperbolic, with $`|\mu_{CZ}-\mu_{RS}(\varphi)|\le n`$. $`\square`$

The index at $`p`$ is $`n-k`$, where $`k`$ is the Morse index of $`p`$: it is $`n-|S_p|=n-k`$ for $`k\le n`$ and $`-(n-(2n-k))=n-k`$ for $`k\gt n`$.

## 5. Proof of Theorem 2

*Choice of $`H`$.* The class of a linear form $`\omega`$ on $`T^{2n}`$ is integral. So there is an integral basis in which $`\omega=\sum_jd_j\,dx_j\wedge dy_j`$ with positive integers $`d_j`$. Thus $`T^{2n}`$ is the symplectic product of tori $`T^2_j`$ with area $`d_j`$. On $`T^2_j`$ take a Morse function $`h_j`$. By Lemma 4 we may assume that $`h_j=\mathrm{const}+I`$ near each minimum and $`h_j=\mathrm{const}-I`$ near each maximum, in a Darboux chart. The other critical points are saddles. Let $`H=\sum_jh_j`$. Its critical points are the points $`p=(p_1,\dots,p_n)`$ with $`p_j`$ critical for $`h_j`$. Let $`P_E`$ be the set of those $`p`$ for which every $`p_j`$ is an extremum. Near $`p\in P_E`$ we have $`H=H(p)+\sum_js_jI_j`$ with signs $`s_j`$. Choose $`\rho`$ such that the sets $`V_p`$, $`p\in P_E`$, are disjoint and lie in these product charts, and contain no other critical point. Let $`h_0=\max|H|`$.

*Definition of $`\alpha`$.* Let $`K`$ be given by Section 3 in $`\pi^{-1}(V_p)`$ for $`p\in P_E`$, with $`S=\emptyset`$, and let $`K=1+\varepsilon H`$ elsewhere. Let $`\alpha=\beta/K`$. Let $`L`$ be a constant that works in Lemma 3 for the Hamiltonian fields of all $`h_j`$. Let $`\varepsilon`$ satisfy (S1), $`\varepsilon L\lt \pi`$, $`\varepsilon L\sum_jd_j\le\frac\pi2`$, and $`\frac{\varepsilon}{0.99}\|D^2h_j(p_j)\|\lt 2\pi`$ for all critical points $`p_j`$ and all $`j`$ (Hessian in a symplectic basis). Then choose $`\delta`$ and $`\eta`$ with (S2) and (S3).

*The tubes are invariant.* Near the boundary $`\{\sum I_j=2\rho\}`$ of $`\pi^{-1}(U_p)`$ we have $`K=\kappa_0+\varepsilon\sum s_jI_j`$. By Lemma 2(b) each $`z_j`$ moves on a circle there, so $`\sum I_j`$ is conserved. So $`\pi^{-1}(U_p)`$ and its complement are invariant.

*Orbits in a tube.* Let $`\gamma`$ be a closed orbit in class $`a`$ in $`\pi^{-1}(U_p)`$. Its winding number in $`\theta`$ is 1 by Lemma 0. By Lemma 5(e) it is the fibre over $`p`$.

*Orbits outside the tubes.* Let $`\gamma`$ be a closed orbit in class $`a`$ with period $`T`$ outside all $`\pi^{-1}(U_p)`$. There $`K=1+\varepsilon H`$, and it is constant along $`\gamma`$ and at least $`\frac34`$. The projection $`\bar\gamma`$ is contractible. Its component $`\bar\gamma_j`$ in $`T^2_j`$ is a contractible closed orbit of $`\varepsilon Y_j`$ with period $`T`$, where $`Y_j`$ is the Hamiltonian field of $`h_j`$. If it is not constant, it runs $`m_j\ge1`$ times through an embedded circle $`C_j`$, with $`T=m_j\tau_j`$ and $`\tau_j\ge2\pi/(\varepsilon L)`$. The $`m_j`$-fold multiple of $`C_j`$ is contractible and $`\pi_1(T^2)`$ is torsion-free, so $`C_j`$ is contractible. An embedded contractible circle in $`T^2`$ bounds an embedded disc, whose area is at most $`d_j`$. So the area $`A_j`$ of a disc that bounds $`\bar\gamma_j`$ satisfies $`|A_j|\le m_jd_j\le d_jT\varepsilon L/(2\pi)`$. This also holds for constant components, where $`A_j=0`$. The value does not depend on the disc, since $`\pi_2=0`$. So (1) gives

```math
1=KT-\sum_jA_j\ge\tfrac34T-\frac{\varepsilon L\sum d_j}{2\pi}T\ge\tfrac12T .
```

Hence $`T\le2\lt 2\pi/(\varepsilon L)`$. By Lemma 3 every component is constant. So $`\gamma`$ is the fibre over a critical point $`p`$ of $`H`$, traversed once, and $`p\notin P_E`$.

*Multipliers and indices.* At $`p\in P_E`$ Lemma 6 applies. The fibre has the multipliers $`-e^{\pm2\eta/\kappa}`$ in every plane, so it is hyperbolic. At $`p\notin P_E`$ the linear flow over one turn is $`\exp(\frac\varepsilon\kappa J_0A\,\theta)`$, $`\theta\in[0,1]`$, with $`\kappa=1+\varepsilon H(p)`$ and $`A=\bigoplus_jD^2h_j(p_j)`$. All eigenvalues of $`\frac\varepsilon\kappa A`$ are non-zero and smaller than $`2\pi`$ in absolute value. So the index is $`\frac12\mathrm{Sign}(A)\in[-n,n]`$. An eigenvalue 1 of the return map would need an eigenvalue of $`\frac\varepsilon\kappa J_0A`$ in $`2\pi i\mathbb Z`$. Zero is excluded because $`A`$ is invertible, and the others are excluded by the norm. So the orbit is non-degenerate. Some $`p_j`$ is a saddle of $`h_j`$. In this plane $`\det D^2h_j(p_j)=-\nu^2\lt 0`$, so the eigenvalues of $`J_0D^2h_j(p_j)`$ are $`\pm\nu`$, and $`e^{\pm\varepsilon\nu/\kappa}`$ are multipliers off the unit circle. So the fibre is not elliptic. For $`n=1`$ these are all multipliers, and the fibre is hyperbolic. $`\square`$

## 6. Consistency with the theorems of Abreu and Macarini

*Theorem A* (arXiv:1411.2543, Section 2.2) gives an elliptic orbit in class $`a`$ if $`\alpha`$ is invariant under a non-trivial finite subgroup of the circle. The forms above are not invariant under any such subgroup. The factor $`e^{-2\pi is_j\theta}`$ changes under every shift $`\theta\mapsto\theta+t_0`$ with $`0\lt t_0\lt 1`$. This is necessary: under a symmetry of order $`m`$ the return map at the centre would be an $`m`$-th power of a symplectic map, and for $`m=2`$, $`n=1`$ a matrix with eigenvalues $`-e^{\pm c}`$, $`c\gt 0`$, has no real square root.

*Theorem B* (same section) has no symmetry hypothesis, but it assumes $`\mu_{CZ}^+(\gamma^k)\le k\mu_{RS}(\varphi)+n`$ for some $`k\gt 1`$ and all $`\gamma`$ in class $`a`$. The forms of Theorem 1 violate this for every $`k\gt 1`$. At a minimum of $`H`$ every plane has the index $`+1`$ with eigenvalues $`-e^{\pm c}`$. The $`k`$-th iterate of a negative hyperbolic plane with index 1 has index $`k`$. So $`\mu_{CZ}(\gamma^k)=kn\gt n`$.

## 7. What stays open

Case (H1) is not touched. In that case every closed orbit lies in class $`a=0`$, also every iterate. The perturbation in Section 3 can create elliptic orbits in class $`2a`$ (compare Remark 2.5.5 of arXiv:1208.1074). That is harmless here and not harmless there. So the question for convex or dynamically convex smooth hypersurfaces and for pinched Finsler spheres remains open. Under (H2) with $`n\ge2`$ the theorems cover bases with a bounded primitive and linear tori. For other bases we have no bound for the area of long contractible Hamiltonian orbits by a multiple of their period, and we claim nothing.

Remark on the hypotheses. The proof of Theorem 1 uses from (H2) only that $`\omega`$ vanishes on $`\pi_2(N)`$. That $`\pi_1(N)`$ is torsion-free is not used there. It is kept in the statement because (H2) is the hypothesis of the question.
