# No: the product formula for quantum Steenrod powers fails outside the monotone case

## 0. Result

Let $`p`$ be a prime. Write $`P=\mathbb{CP}^p`$ with hyperplane class $`h`$ and $`P'=\mathbb{CP}^p`$ with hyperplane class $`g`$. Put $`r=p+3`$ and

- $`X_1=\mathbb P_P(\mathcal O\oplus\mathcal O(-1)^{\oplus r})`$, the bundle of lines in $`\mathcal O\oplus\mathcal O(-1)^{\oplus r}`$, of complex dimension $`2p+3`$, with bundle projection $`\pi:X_1\to P`$,
- $`X_2=P'`$, and $`X=X_1\times X_2`$, of complex dimension $`3p+3`$.

The zero section $`Z\cong P`$ of $`X_1`$ is the set of lines $`\mathcal O\oplus 0`$. Its normal bundle is $`\mathrm{Hom}(\mathcal O,\mathcal O(-1)^{r})=\mathcal O(-1)^{\oplus r}`$. Let $`B`$ be the class of a line in $`Z`$, let $`f`$ be the class of a line in a fibre of $`\pi`$, and let $`L`$ be the class of a line in $`P'`$. So $`\pi_2(X)=\mathbb Z B\oplus\mathbb Z f\oplus\mathbb Z L`$. Take toric Kähler forms with $`\omega(B),\omega(f),\omega(L)`$ linearly independent over $`\mathbb Q`$. They exist, since the Kähler cone of $`X_1`$ is open and $`\omega_2`$ can be scaled. Give $`X`$ the product form and the product complex structure $`J`$.

**Theorem 1.** Let $`QSt_p`$ be the operation of Bai and Xu (arXiv:2606.15847, Theorem H). Put $`a_1=h`$, $`a_2=g`$ and $`A=2B+L`$.

1. The coefficient of $`q^{A}`$ in $`\kappa(QSt_p^{X_1}(h)\otimes QSt_p^{X_2}(g))`$ is zero, in all orders of $`t`$ and $`\theta`$.
2. The coefficient of $`q^{A}t^0\theta^0`$ in $`QSt_p^{X}(h\times g)`$ is a class $`c\in H^{2p+6}(X,\mathbb F_p)`$ with $`\int_X c\cup(h^p\times g^p)=-1\in\mathbb F_p`$.

So the identity

```math
\kappa(QSt_p^{X_1}(a_1)\otimes QSt_p^{X_2}(a_2))=(-1)^{|a_1||a_2|p(p-1)/2}\,QSt_p^{X_1\times X_2}(\kappa(a_1\otimes a_2))
```

is false for this pair, for every prime $`p`$.

The failure is already present at $`t=\theta=0`$, in the non-equivariant count of spheres with $`p`$ inputs at fixed positions. The rational count in the same class is $`0`$ and obeys the product formula. The value $`-1`$ comes from curves with $`\mathbb Z/2`$ symmetry, which the integer count treats in a different way.

**Conventions.** Dimensions of complex objects are complex dimensions unless "real" is said. Orbifold integrals $`\int`$ are rational and give a point with isotropy group $`\Gamma`$ the weight $`1/|\Gamma|`$. For a representation $`V`$ of a group $`\{1,\gamma\}`$ of order two, $`V_+`$ and $`V_-`$ are the even part ($`\gamma=1`$) and the odd part ($`\gamma=-1`$). NC means normally complex.

**What is used from Bai and Xu.** Section 4 lists it. The argument uses the definition of FOP transverse sections (arXiv:2201.02688, Definitions 4.1, 4.7 and 4.11) and the construction of the operation (arXiv:2606.15847, Sections 15 to 17, 23.1 and 24). The second paper is a preprint of 2026. We take its definitions and its statements on independence of choices as given. The question is posed for this operation, so this cannot be avoided.

## 1. The product side

**Lemma 1.** Statement 1 of Theorem 1 holds.

*Proof.* We have $`\pi_2(X)=\pi_2(X_1)\oplus\pi_2(X_2)`$ and $`\omega`$ is injective on $`\pi_2(X)`$. So $`q^{2B+L}`$ in the product can only come from $`q^{2B}`$ in the first factor and $`q^{L}`$ in the second. The operation multiplies the degree by $`p`$, and $`q^{L}`$ has degree $`2c_1(L)=2(p+1)`$. So the coefficient of $`q^L`$ in $`QSt_p^{X_2}(g)`$ has total degree $`2p-2(p+1)=-2`$ in $`H^*(P',\mathbb F_p)[[t]]\langle\theta\rangle`$, where $`t`$ and $`\theta`$ have positive degree. This group is zero in negative degrees. $`\square`$

## 2. A count formula when all isotropy has order at most two

Let $`(U,E,S_0)`$ be a compact derived orbifold. So $`U`$ is a smooth effective orbifold without boundary, $`E\to U`$ is a vector bundle, and $`S_0`$ is a continuous section with compact zero set. Assume that $`TU-E`$ is oriented and that $`U`$ and $`E`$ are normally complex. Assume that all isotropy groups have order at most two. Let $`F\subset U`$ be the locus with isotropy $`\mathbb Z/2`$. It is a closed suborbifold. Its underlying space $`|F|`$ is a manifold. Along $`F`$ split $`TU|_F=TF\oplus N_-`$ and $`E|_F=E_+\oplus E_-`$. The bundles $`N_-`$ and $`E_-`$ are complex, by the NC structure, and $`\mathbb Z/2`$ acts on them by $`-1`$. On a component of $`F`$ put $`\rho=\mathrm{rk}_{\mathbb C}E_--\mathrm{rk}_{\mathbb C}N_-`$. Since $`S_0`$ is invariant, $`S_{0}|_F`$ is a section $`S_{0+}`$ of $`E_+`$.

Let $`V`$ be a closed oriented manifold of even dimension and $`ev:U\to V`$ a smooth submersion. Let the real virtual dimension $`\dim U-\mathrm{rk}E`$ be $`2v`$. An *admissible constraint* is an oriented submanifold $`W\subset V`$ of real codimension $`2v`$ with $`\overline W\setminus W`$ contained in a finite union of submanifolds $`W'`$ of $`V`$ of codimension at least $`2v+2`$. Closed submanifolds of codimension $`2v`$ are admissible. Chern classes of bundles on the orbifold $`F`$ are taken in $`H^*(|F|,\mathbb Q)`$, and $`\tau_E`$ is the Thom class of $`E`$. The section $`S_0`$ pulls $`\tau_E`$ back to a rational class with compact support.

**Lemma 2.** Assume $`\rho\ge 0`$ on each component of $`F`$. Let $`\mathcal W`$ be a finite set of admissible constraints. There is a smooth section $`S`$, as $`C^0`$-close to $`S_0`$ near $`S_0^{-1}(0)`$ as we like and nonzero outside a compact neighbourhood of $`S_0^{-1}(0)`$, with these properties. Put $`Z^\circ=S^{-1}(0)\setminus F`$.

1. $`Z^\circ`$ is a smooth oriented manifold of real dimension $`2v`$ and $`ev|_{Z^\circ}`$ is a pseudocycle in $`V`$.
2. For each $`W\in\mathcal W`$ the restriction of $`S`$ to the suborbifold $`U_W=ev^{-1}(W)`$ is FOP transverse, and its isotropy-free zeros form the finite set $`Z^\circ\cap ev^{-1}(W)`$, which is cut out transversally. There are no isotropy-free zeros over $`\overline W\setminus W`$, and there $`S`$ restricted to each $`ev^{-1}(W')`$ is FOP transverse as well.
3. If $`C\in\mathcal W`$ is a closed submanifold with Poincaré dual $`\gamma_C`$, then the signed number of isotropy-free zeros on $`U_C`$ is

```math
\#(Z^\circ\cap ev^{-1}(C))=\int_U S_0^*\tau_E\cup ev^*\gamma_C-\int_F S_{0+}^*\tau_{E_+}\cup c_\rho(E_--N_-)\cup ev^*\gamma_C .
```

Here $`\int_F=\tfrac12\int_{|F|}`$, and $`c_\rho(E_--N_-)`$ is the degree $`\rho`$ part of $`c(E_-)c(N_-)^{-1}`$.

*Proof.* Replace $`U`$ by a relatively compact neighbourhood of $`S_0^{-1}(0)`$. We choose all perturbations small enough to keep the zeros inside.

*A tubular neighbourhood.* Since $`ev`$ is invariant, $`d\,ev`$ vanishes on $`N_-`$. So $`ev|_F`$ is a submersion too. Hence there is a tubular neighbourhood $`N_-^{\epsilon}\to F`$ such that $`ev`$ is constant on its fibres (take exponential maps inside the fibres of $`ev`$). On it we identify $`E`$ with the pullback of $`E|_F`$. Choose a Hermitian metric and a unitary connection on $`N_-`$ and on $`E_-`$, and a metric on $`F`$. The bundle metric on $`N_-^\epsilon`$ and the pulled back data form a straightening near $`F`$ in the sense of arXiv:2201.02688, Definitions 2.26 to 2.35. It extends to $`U`$ by Corollary 2.37 there. Away from $`F`$ there is no isotropy, and a straightening puts no condition on sections there.

*The section near $`F`$.* Let $`S_+`$ be a smooth section of $`E_+`$ over $`F`$, close to $`S_{0+}`$ and transverse to zero. Let $`Y=S_+^{-1}(0)`$. Then $`\dim_{\mathbb R}Y=2v+2\rho`$ on a component with number $`\rho`$, because $`2v=\dim F+2\,\mathrm{rk}N_--\mathrm{rk}_{\mathbb R}E_+-2\,\mathrm{rk}E_-`$. Let $`A`$ be a small section of $`\mathrm{Hom}_{\mathbb C}(N_-,E_-)`$ over $`F`$. Elements of this bundle are even, so it is an ordinary bundle on $`|F|`$. Near $`F`$ set

```math
S(y,w)=S_+(y)\oplus A_y w .
```

In $`\mathrm{Hom}(\mathbb C^n,\mathbb C^{n+\rho})`$ the maps with kernel of dimension $`j`$ form a submanifold of complex codimension $`j(j+\rho)`$. For generic $`A`$ the sets $`\Sigma_j=\{y\in Y:\dim\ker A_y=j\}`$ are therefore submanifolds with

```math
\dim_{\mathbb R}\Sigma_j=2v+2\rho-2j(j+\rho)\le 2v-2\qquad(j\ge1).
```

For generic $`S_+`$ and $`A`$ the following also holds, by parametric transversality. The maps $`ev|_Y`$ and $`ev|_{\Sigma_j}`$ are transverse to all $`W`$ and $`W'`$, and $`S`$ is transverse to zero at points with $`w\ne0`$, also after restriction to $`U_W`$ and $`ev^{-1}(W')`$. The last point uses that $`(A,S_+)\mapsto S_+(y)\oplus A_yw`$ is onto $`E_+\oplus E_-`$ for fixed $`y`$ and $`w\neq0`$. Since $`\dim_{\mathbb R}\Sigma_j\le 2v-2`$ and the codimensions of $`W`$ and $`W'`$ are at least $`2v`$, we get

```math
\Sigma_j\cap ev^{-1}(\overline W)=\varnothing\quad(j\ge 1).\tag{2.1}
```

*The section on $`U`$.* On the small tube $`S_0`$ is $`C^0`$-close to the pullback of $`S_{0}|_F`$, by continuity and compactness, so $`S`$ is close to $`S_0`$ there. With a cutoff function we join $`S`$ to a smooth approximation of $`S_0`$ away from $`F`$. On the manifold $`U\setminus F`$ we then perturb it, away from a smaller tube, so that it is transverse to zero and $`ev|_{Z^\circ}`$ is transverse to all $`W`$ and $`W'`$. This is ordinary relative transversality.

*Property 1.* $`Z^\circ`$ is a manifold of real dimension $`2v`$, oriented by $`TU-E`$. Let a sequence in $`Z^\circ`$ have no limit in $`Z^\circ`$. After passing to a subsequence it has the form $`(y_n,w_n)`$ with $`y_n\to y\in Y`$, $`w_n\to0`$, $`w_n\ne0`$ and $`A_{y_n}w_n=0`$. A limit of $`w_n/|w_n|`$ is a unit vector in $`\ker A_y`$. So $`y\in\bigcup_{j\ge1}\Sigma_j`$. This set has real dimension at most $`2v-2`$, so $`ev|_{Z^\circ}`$ is a pseudocycle.

*Property 2.* Let $`x\in F\cap U_W`$. If $`S(x)\neq0`$ there is nothing to check at $`x`$. Otherwise $`x\in Y\cap ev^{-1}(W)`$, and $`A_x`$ is injective by (2.1). Since $`ev`$ is constant on the fibres of the tube, a neighbourhood of $`F\cap U_W`$ in $`U_W`$ is the restriction of $`N_-^\epsilon`$ to $`F\cap ev^{-1}(W)`$, with the same $`N_-`$ and $`E_-`$. The map $`\mathfrak p(y,w)=(A_y,S_+(y))`$ is a lift of $`S`$ to polynomial maps, of degree one in $`w`$. We have to compare its graph with the variety $`\{(w,Q,e):Q(w)=0,\ e=0\}`$, where $`Q`$ runs over odd polynomial maps $`N_{-,x}\to E_{-,x}`$ of degree at most $`d`$ and $`e\in E_{+,x}`$. Near $`(0,A_x,0)`$ we have $`|Q(w)|\ge c|w|-C|w|^2`$ with constants $`c,C\gt 0`$. So this variety is there equal to $`\{w=0,e=0\}`$. (In arXiv:2201.02688, Section 2.5, the component in $`E_+`$ of the polynomial lift is a constant $`e`$. An equivariant polynomial map $`N_{-,x}\to E_{+,x}`$ can also have even terms $`R(w)`$ of degree at least two. If these are added as free parameters, the variety is $`\{Q(w)=0,\ e+R(w)=0\}`$. Near $`(0,A_x,0)`$ the first equation still gives $`w=0`$, and then $`R(0)=0`$ gives $`e=0`$. So the variety is again $`\{w=0,e=0\}`$ there, and the argument below is unchanged.) It is smooth and all its points are fixed by $`\mathbb Z/2`$. By minimality the canonical Whitney stratification (arXiv:2201.02688, Section 3.2) has only one stratum there. The graph of $`\mathfrak p`$ is transverse to $`\{w=0,e=0\}`$, because $`w`$ is a coordinate and $`S_+|_{F\cap ev^{-1}(W)}`$ is transverse to zero. So $`S|_{U_W}`$ is FOP transverse at $`x`$, and near $`x`$ its only zeros lie in $`F`$. Off $`F`$ FOP transversality is ordinary transversality. The same argument applies to $`W'`$. The set $`Z^\circ\cap ev^{-1}(W')`$ is empty, since $`ev|_{Z^\circ}`$ is transverse to $`W'`$ and $`2v-(2v+2)\lt 0`$. Suppose infinitely many points of $`Z^\circ\cap ev^{-1}(W)`$ existed. They would accumulate at a point of $`Z^\circ\cap ev^{-1}(\overline W\setminus W)`$, or at a point of $`\Sigma_j\cap ev^{-1}(\overline W)`$ with $`j\geq 1`$, or at a point of $`Z^\circ\cap ev^{-1}(W)`$. The first two sets are empty and the third is discrete by transversality. So the set is finite.

*Property 3.* $`U_C`$ is a closed suborbifold of $`U`$, and its class is dual to $`ev^*\gamma_C`$. The sections $`S`$ and $`S_0`$ are homotopic through sections without zeros outside a compact set. So the first integral equals $`\int_{U_C}S^*\tau_E`$. This is a sum of contributions of the closed and open pieces of $`S^{-1}(0)\cap U_C`$. By the proof of property 2 these are the finitely many isotropy-free zeros and the closed manifolds $`Y_C=Y\cap ev^{-1}(C)`$, of real dimension $`2\rho`$. A transverse isotropy-free zero contributes its sign. Near $`Y_C`$ the map $`A`$ is injective. Write $`E=(E_+\oplus\mathrm{im}A)\oplus K`$ with $`K\cong E_-/A N_-`$ of rank $`\rho`$. The section $`S`$ has zero component in $`K`$, and its component in $`E_+\oplus\mathrm{im}A`$ vanishes transversally along $`Y_C`$. So $`S^*\tau_E=S^*\tau_{E_+\oplus\mathrm{im}A}\cup c_\rho(K)`$, and the contribution is $`\int_{Y_C}c_\rho(K)`$ as an orbifold integral, which is $`\tfrac12\int_{|Y_C|}c_\rho(E_--N_-)`$. The orientations agree, because $`A`$ is complex linear and $`N_-`$, $`E_-`$ carry their complex orientations. Finally $`[Y_C]`$ is dual in $`|F|`$ to $`S_+^*\tau_{E_+}\cup ev^*\gamma_C`$, and $`S_+`$ is homotopic to $`S_{0+}`$ with zeros in a compact set. $`\square`$

**Remark.** The formula relates the rational and the integer count when isotropy has order at most two. The relation in general is left open in arXiv:2201.02688, Remark 1.6.

## 3. The curves

Let $`z_1,\dots,z_p`$ be the $`p`$-th roots of unity and $`z_\infty=\infty`$. Let $`\sigma\in M_{0,p+1}`$ be the class of $`(\mathbb{CP}^1,z_1,\dots,z_p,z_\infty)`$. For a closed complex manifold $`Q`$ let $`M_\sigma(Q,\beta)`$ be the space of stable genus zero maps with $`p+1`$ marks in class $`\beta`$ whose stabilised domain is $`\sigma`$. The domain of such a map has one *main component* $`C_0`$. On it the $`p+1`$ points $`z_i`$ are marks or nodes, and if $`z_i`$ is a node, the tree attached there carries the mark $`i`$. A tree attached at another point of $`C_0`$ carries no mark. Let $`M=M_\sigma(X,2B+L)`$.

**Lemma 3.**

1. Every stable map in $`M`$ has image in $`Z\times P'\cong P\times P'`$. So $`M=M_\sigma(P\times P',(2,1))`$.
2. $`M`$ is a compact complex orbifold of dimension $`5p+3`$.
3. For $`f\in M`$, the group $`H^0(C,f^*TX)`$ equals $`H^0(C,f^*T(P\times P'))`$, and $`H^1(C,f^*TX)=\mathcal L_f^{\oplus r}`$ with $`\mathcal L_f=H^1(C,f_1^*\mathcal O(-1))`$ of dimension one. Here $`f=(f_1,f_2)`$.

*Proof.* (1) Let $`\mathcal S\subset\pi^*(\mathcal O\oplus\mathcal O(-1)^{r})`$ be the tautological line bundle on $`X_1`$. Its dual is a quotient of $`\pi^*(\mathcal O\oplus\mathcal O(1)^r)`$, so it is globally generated. On $`Z`$ we have $`\mathcal S=\mathcal O`$, hence $`c_1(\mathcal S^*)\cdot B=0`$. Let $`f_1:C\to X_1`$ have class $`2B`$. On each component $`C'`$ the degree of $`\mathcal S^*`$ is nonnegative, and the sum is zero. So $`f_1^*\mathcal S`$ is trivial on $`C'`$. Let $`d=h\cdot f_{1*}[C']\ge0`$. If $`d\gt 0`$, the map $`\mathcal O\cong f_1^*\mathcal S\to\mathcal O(-d)^{r}`$ vanishes and $`f_1(C')\subset Z`$. If $`d=0`$, then $`f_1`$ is constant on $`C'`$. The total degree is $`2\gt 0`$, so some component maps to $`Z`$ nonconstantly, and by connectedness all of $`C`$ maps to $`Z`$.

(2) $`P\times P'`$ is homogeneous, so $`H^1(C,u^*T(P\times P'))=0`$ for every genus zero map $`u`$. By Fulton and Pandharipande (arXiv:alg-geom/9608011, Theorem 2 and Section 5) the space $`\overline M_{0,p+1}(P\times P',(2,1))`$ is a compact complex orbifold, and deformations of a map over any deformation of its domain are unobstructed. So it is smooth over the stack of prestable marked curves. The map from that stack to $`\overline M_{0,p+1}`$ is a submersion at curves over $`\sigma`$, since the $`p+1`$ special points on $`C_0`$ can be moved independently. So the fibre $`M`$ is smooth. Its dimension is $`2p+c_1(2,1)=2p+2(p+1)+(p+1)=5p+3`$.

(3) $`TX_1|_Z=TP\oplus\mathcal O(-1)^{r}`$, where $`\pi`$ gives the splitting. The line bundle $`f_1^*\mathcal O(-1)`$ has degree at most zero on every component and total degree $`-2`$. A section is constant on components of degree zero and vanishes on the others, so it vanishes by connectedness. By Riemann-Roch $`h^1=-(-2+1)=1`$. $`\square`$

By Lemma 3 the spaces $`H^1(C,f^*TX)`$ form a complex orbifold bundle $`Ob=\mathcal L^{\oplus r}`$ over $`M`$. The virtual dimension is $`5p+3-(p+3)=4p`$. This agrees with $`\dim X+c_1(2B+L)=3p+3+2\cdot(-2)+(p+1)`$, where $`c_1(B)=(p+1)-r=-2`$.

**Lemma 4.** Each $`f\in M`$ has automorphism group of order at most two. If $`f`$ has an automorphism $`\gamma\ne1`$, then $`C=A\cup\hat R\cup C_1`$ as follows.

- $`\hat R`$ is connected of genus zero and $`f_2`$ is constant on it. Either $`\hat R\cong\mathbb{CP}^1`$ and $`f_1|_{\hat R}`$ is a double cover of a line, or $`\hat R`$ is a contracted component with two further components, each of which $`f_1`$ maps isomorphically to the same line. The involution $`\gamma`$ acts on $`\hat R`$ as the covering involution, or it rotates the contracted component and exchanges the two others. It has two fixed points $`0`$ and $`\infty`$ on $`\hat R`$ that are not nodes of $`\hat R`$.
- $`A`$ contains $`C_0`$ and is attached to $`\hat R`$ at $`0`$.
- At $`\infty`$ there is nothing, or a mark, or a connected curve $`C_1`$ on which $`f_2`$ has degree one.
- $`f_1`$ is constant on $`A`$ and on $`C_1`$, and $`\gamma`$ is the identity on both.
- At most one mark is at $`\infty`$ or on $`C_1`$.

*Proof.* Let $`\gamma\neq1`$ be an automorphism. It fixes all marks, so it preserves $`C_0`$ and fixes the $`p+1\ge3`$ points $`z_i`$ on it. So it is the identity on $`C_0`$. Among the components on which $`\gamma`$ is not the identity take one, $`R`$, that is closest to $`C_0`$. Its neighbour towards $`C_0`$ is fixed pointwise. So $`\gamma`$ fixes the node $`0`$ between them and preserves $`R`$. It acts on $`R`$ as a rotation of some order $`n\ge2`$ with a second fixed point $`\infty`$. The degree of $`f_2`$ on $`R`$ is a multiple of $`n`$ and at most one, so it is zero. The degree of $`f_1`$ on $`R`$ is a multiple of $`n`$ and at most two. Branches of $`C`$ attached to $`R`$ outside $`\{0,\infty\}`$ come in free orbits of length $`n`$. They carry no mark. The component on which $`f_2`$ has degree one is unique, hence preserved, so they do not contain it. By stability $`f_1`$ has positive degree on each such branch.

If $`f_1`$ is not constant on $`R`$, then its degree is $`2`$ and $`n=2`$. All other components have $`f_1`$-degree zero, so there are no such branches, and $`\hat R=R`$. If $`f_1`$ is constant on $`R`$, then $`R`$ is contracted. By stability it has a special point outside $`\{0,\infty\}`$, hence an orbit of branches. The $`f_1`$-degree $`2`$ then forces $`n=2`$ and one orbit of two branches with $`f_1`$-degree one each. A branch has no marks and no $`f_2`$-degree. So by stability it is a single component, mapped isomorphically to a line. The two lines agree because $`f\gamma=f`$. Let $`\hat R`$ be the union of these components.

All of the $`f_1`$-degree is on $`\hat R`$. Suppose $`\gamma`$ were not the identity on a component outside $`\hat R`$. The first such component seen from $`C_0`$ would be a component $`R`$ as above, so it would carry $`f_1`$-degree $`2`$ with its branches, a contradiction. So $`\gamma`$ is the identity outside $`\hat R`$. On $`\hat R`$ it is the unique nontrivial automorphism over the line that fixes $`0`$. Hence the group has order two. Let $`C_1`$ be the part attached at $`\infty`$. By the description of the domains, the part of $`C`$ beyond $`\hat R`$ seen from $`C_0`$ carries at most one mark. If $`f_2`$ is constant on $`C_1`$, then $`f`$ is constant on $`C_1`$, and stability with at most one mark and one node is impossible. So in that case there is only a mark or nothing at $`\infty`$. $`\square`$

**Lemma 5.** $`\int_M e(Ob)\cup\prod_{i=1}^p ev_i^*(h\times g)\cup ev_\infty^*(h^p\times g^p)=0`$.

*Proof.* Let $`c:M\to M_1=M_\sigma(P,2)`$ be the map that forgets $`f_2`$ and stabilises. Since $`p+1\geq3`$, it is defined. The stabilisation contracts only trees on which $`f_1`$ is constant, so $`H^1(C,f_1^*\mathcal O(-1))`$ does not change and $`\mathcal L=c^*\mathcal L_1`$. Therefore $`e(Ob)\cup\prod_i ev_i^*h\cup ev_\infty^*h^p`$ is the pullback of a class of complex degree $`(p+3)+p+p=3p+3`$ on $`M_1`$. By the same argument as in Lemma 3, $`M_1`$ is a compact orbifold of dimension $`p+2(p+1)=3p+2`$. So the class is zero in rational cohomology. $`\square`$

## 4. What the chart of Bai and Xu gives

We recall the chart for $`M`$ from arXiv:2606.15847, Section 24.3. The choices are free, by Theorem 24.2(2) and Proposition 24.4 there. We take the integrable $`J`$, which is compatible with $`\omega`$, and an integral Kähler form $`\Omega`$ on $`X`$ with a holomorphic line bundle $`\Lambda`$ of curvature $`\Omega`$. Let $`d=\Omega(2B+L)`$, $`\mathcal G=PGL(d+1)`$ and $`G=PU(d+1)`$.

- $`B_d`$ is the space of nondegenerate stable maps $`\phi`$ of degree $`d`$ to $`\mathbb{CP}^d`$ with $`p+1`$ marks and stabilised domain $`\sigma`$. It is a complex manifold with an action of $`\mathcal G`$.
- $`V`$ is the space of $`(\phi,u,e)`$ with $`\phi\in B_d`$, a smooth map $`u:C_\phi\to X`$ in class $`2B+L`$, $`\phi=\phi_F`$ for a frame $`F`$ of $`H^0(C_\phi,u^*\Lambda)`$, and $`e\in W`$ with $`\bar\partial u+\nu(e)=0`$. Here $`W`$ is a complex unitary representation of $`G`$ and $`\nu`$ is linear. The frame is determined by $`(\phi,u)`$ (Lemma 15.17 there). The thickening datum is transverse: $`\nu`$ and the linearisation $`D_u`$ at fixed domain are together surjective onto the $`(0,1)`$-forms (Definition 15.18, Proposition 15.19).
- $`V\to B_d`$ is relatively smooth. In local product charts of $`V`$ over $`B_d`$ the fibres are smooth, and all fibre derivatives are continuous.
- The obstruction bundle is $`W\oplus Q`$ with $`Q=\mathfrak g_{\mathbb C}/\mathfrak g`$. The section is $`(e,\lambda)`$, where $`\lambda`$ is induced by a $`\mathcal G`$-equivariant map $`\Lambda_{\mathcal G}`$ to $`\mathcal G/G`$.
- After stabilisation by a complex representation $`V`$ gets a smooth structure with $`TV\cong TB_d\oplus T^{vt}V`$ up to that representation (Section 17). After a further stabilisation by $`\mathfrak g`$ the obstruction bundle becomes $`W\oplus\mathfrak g_{\mathbb C}`$, and the tangent bundle of the quotient is identified with $`TV`$ (Section 17.4, proof of the theorem on NC lifts). The section $`S_0`$ is only continuous in this smooth structure.
- The NC structure comes from the complex structure of $`B_d`$ and from a path of operators from $`D_u`$ to the complex linear operator $`D_u^{\mathbb C}=(\nabla\,\cdot)^{0,1}`$, where $`\nabla`$ is a $`J`$-linear connection on $`TX`$ (Section 16.2). The ends terms in that section do not occur here, since there are no Hamiltonian orbits. We take for $`\nabla`$ the Levi-Civita connection of the Kähler metric. It is $`J`$-linear.

Let $`(U,E,S_0)`$ be the derived orbifold obtained by dividing by $`G`$. Its zero set is $`M`$, with isotropy groups $`\mathrm{Aut}(f)`$. By Lemma 4 we may shrink $`U`$ so that all isotropy groups have order at most two. We also shrink $`U`$ so that every component of the locus with isotropy $`\mathbb Z/2`$ meets $`M`$. The orbifold $`U`$ is effective, since by Lemmas 6(3) and 9 below that locus has positive codimension. Evaluation at the marks is a smooth submersion $`ev:U\to X^{p+1}`$. Let $`F\subset U`$ be the locus with isotropy $`\mathbb Z/2`$ and $`F_M=F\cap M`$. Then $`F_M`$ is the fixed locus of Lemma 4. It is a closed suborbifold of $`M`$. Along it split $`TM|_{F_M}=TF_M\oplus N_-^M`$, where $`N^M_-`$ is the odd part, and $`Ob=Ob_+\oplus Ob_-`$.

**Lemma 6.** Suppose $`Ob_+=0`$ along $`F_M`$. Then the following holds.

1. $`\int_U S_0^*\tau_E\cup ev^*\gamma=\int_M e(Ob)\cup ev^*\gamma`$ for $`\gamma\in H^{8p}(X^{p+1},\mathbb Q)`$.
2. $`\int_F S_{0+}^*\tau_{E_+}\cup\beta=\int_{F_M}\beta|_{F_M}`$ for rational classes $`\beta`$ on $`F`$.
3. $`[E_-]-[N_-]=[Ob_-]-[N_-^M]`$ in the K-theory of complex orbifold bundles on $`F_M`$.

*Proof.* *The space $`\mathcal P`$.* Let $`\mathcal P=\{e=0\}\subset V`$. Its points are the pairs $`(\phi,u)`$ with $`u`$ holomorphic and $`\phi=\phi_F`$. By Lemma 3, $`u`$ takes values in $`P\times P'`$ and $`H^1(C_\phi,u^*T(P\times P'))=0`$. So holomorphic maps extend over all small deformations of the domain, and $`\mathcal P`$ is a complex manifold with a holomorphic submersion $`\mathcal P\to B_d`$. (The condition $`u^*\Lambda\cong\phi^*\mathcal O(1)`$ is a condition on degrees of components, since the genus is zero. It persists under small deformations.) The vertical tangent space is $`H^0(u^*T(P\times P'))=H^0(u^*TX)`$. The group $`\mathcal G`$ acts on $`\mathcal P`$ properly with finite stabilisers $`\mathrm{Aut}(u)`$, and $`\mathcal P/\mathcal G=M`$.

*The vertical derivative.* Let $`x=(\phi,u,0)\in\mathcal P`$. Since $`J`$ is integrable and the metric is Kähler, $`D_u`$ is the operator $`\bar\partial`$ of the holomorphic bundle $`u^*TX`$, and $`D^{\mathbb C}_u=D_u`$. So the path of operators is constant at $`x`$. By transversality

```math
T^{vt}_xV=\{(\xi,\dot e):\bar\partial\xi+\nu(\dot e)=0\},\qquad d^{vt}e(\xi,\dot e)=\dot e .
```

The kernel of $`d^{vt}e`$ is $`H^0(u^*TX)=T^{vt}_x\mathcal P`$. The image is $`\{\dot e:\nu(\dot e)\in\mathrm{im}\,\bar\partial\}`$. So the cokernel is $`W/\nu^{-1}(\mathrm{im}\,\bar\partial)`$, and $`\nu`$ maps it isomorphically to $`H^1(u^*TX)`$, again by transversality. All maps are complex linear and equivariant under stabilisers. By Lemma 3 the ranks are constant. So over $`\mathcal P`$ there is an exact sequence of $`G`$-equivariant complex bundles

```math
0\to T^{vt}\mathcal P\to T^{vt}V\to W\to Ob\to0. \tag{4.1}
```

*Local structure.* Let $`K\subset W`$ be the image bundle over $`\mathcal P`$. Its fibrewise orthogonal projector is a $`G`$-equivariant function on $`\mathcal P`$ with values in $`\mathrm{End}_{\mathbb C}(W)`$. Extend it to an equivariant function on a neighbourhood in $`V`$ that is smooth in the fibres of $`V\to B_d`$ with continuous derivatives (locally by the charts below, then with an invariant partition of unity), and make it a projector again by spectral calculus. This gives a splitting $`W=K\oplus K^\perp`$ near $`\mathcal P`$, with $`K^\perp\cong Ob`$ on $`\mathcal P`$. Write $`e=(e',e'')`$. Since $`e=0`$ on $`\mathcal P`$, the vertical derivative of $`e'`$ there is the projection of $`d^{vt}e`$ to $`K`$. So it is onto $`K`$ with kernel $`T^{vt}\mathcal P`$.

Let $`x\in\mathcal P_0:=\mathcal P\cap\lambda^{-1}(0)`$, let $`\pi:V\to B_d`$ be the projection, and let $`\Gamma\subset G`$ be the finite stabiliser of $`x`$. We construct a $`\Gamma`$-equivariant product chart at $`x`$. In a local product chart of $`V`$ over $`B_d`$ choose a function $`q_0`$ from a $`\Gamma`$-invariant neighbourhood of $`x`$ to $`T^{vt}_x\mathcal P`$ that is smooth in the fibres with continuous derivatives, with $`q_0(x)=0`$, and whose vertical derivative at $`x`$ is the identity on $`T^{vt}_x\mathcal P`$ (a linear projection of the fibre coordinate). Put

```math
q(v)=\frac1{|\Gamma|}\sum_{\gamma\in\Gamma}\gamma\,q_0(\gamma^{-1}v).
```

The group acts by maps that are smooth in the fibres, so $`q`$ has the same regularity. It is $`\Gamma`$-equivariant, and its vertical derivative at $`x`$ is still the identity on $`T^{vt}_x\mathcal P`$. Let $`e'_x(v)\in K_x`$ be the orthogonal projection of $`e'(v)`$ to $`K_x`$. For $`v`$ near $`x`$ the projection $`K_v\to K_x`$ is a $`\Gamma`$-equivariant isomorphism, so $`e'_x`$ and $`e'`$ have the same zeros. Consider

```math
\Psi=(\pi,q,e'_x):\ V\supset N\longrightarrow B_d\times T^{vt}_x\mathcal P\times K_x .
```

Its vertical derivative at $`x`$ is an isomorphism, because $`d^{vt}e'`$ is onto $`K_x`$ with kernel $`T_x^{vt}\mathcal P`$. By the inverse function theorem in the fibres, with continuous dependence on $`B_d`$, the map $`\Psi`$ is a homeomorphism from a $`\Gamma`$-invariant neighbourhood $`N`$ of $`x`$ onto an open set. We may take the open set to be $`D\times K_0`$ with $`D`$ a $`\Gamma`$-invariant neighbourhood of $`(\pi(x),0)`$ in $`B_d\times T_x^{vt}\mathcal P`$ and $`K_0`$ a ball in $`K_x`$.

The set $`\{e'=0\}\cap N`$ is $`\Psi^{-1}(D\times0)`$. It contains $`\mathcal P\cap N`$. The inclusion $`\mathcal P\to V`$ is smooth in the fibres over $`B_d`$, and $`\mathcal P\to B_d`$ is a submersion. So the inverse function theorem in the fibres also applies to $`(\pi,q)|_{\mathcal P}`$, whose vertical derivative at $`x`$ is the identity. Hence $`(\pi,q)`$ maps a neighbourhood of $`x`$ in $`\mathcal P`$ onto a neighbourhood of $`(\pi(x),0)`$ in $`B_d\times T^{vt}_x\mathcal P`$. After shrinking $`D`$, every point of $`D\times0`$ is therefore the image of a point of $`\mathcal P\cap N`$. Since $`\Psi`$ is injective, $`\{e'=0\}\cap N=\mathcal P\cap N`$. We write $`O=\mathcal P\cap N\cong D`$. So $`N\cong O\times K_0`$ as spaces with $`\Gamma`$-action, $`e'_x`$ is the projection to $`K_0`$, and $`O=O\times0`$.

Next consider $`\lambda`$. The map $`\Lambda_{\mathcal G}`$ is $`\mathcal G`$-equivariant on $`\mathcal P`$, and $`\mathfrak g_{\mathbb C}/\mathfrak g=Q\to\mathcal G/G`$, $`\xi\mapsto\exp(\xi)G`$, is a $`G`$-equivariant diffeomorphism (with $`Q`$ identified with $`i\mathfrak g`$). So $`\mathcal P=\mathcal G\times_G\mathcal P_0`$, and $`(y,\xi)\mapsto\exp(\xi)y`$ is a $`G`$-equivariant homeomorphism $`\mathcal P_0\times Q\to\mathcal P`$, under which $`\lambda|_{\mathcal P}`$ becomes the projection to $`Q`$ (up to the chosen equivariant identification of $`\mathcal G/G`$ with $`Q`$). Hence $`x`$ has arbitrarily small $`\Gamma`$-invariant neighbourhoods $`O_0\times Q_0\times K_0`$ with $`O_0\subset\mathcal P_0`$. On them $`e'_x`$ is the projection to $`K_0`$, and $`\lambda`$ is the projection to $`Q_0`$ at the points with $`e'=0`$. On such a neighbourhood let $`\mathrm{pr}`$ be the projection to $`O_0\times Q_0`$. The sections $`(e',(1-s)\lambda+s\,\lambda\circ\mathrm{pr})`$, $`0\le s\le1`$, all have the zero set $`O_0`$, because $`\lambda=\lambda\circ\mathrm{pr}`$ where $`e'=0`$. At $`s=1`$ the section is the projection to $`K_0\times Q_0`$. In this sense $`(e',\lambda)`$ is a topologically transverse section of $`K\oplus Q`$, equivariantly for $`\Gamma`$. Its zero set is $`\mathcal P_0`$, and $`\mathcal P_0/G=M`$.

*(1)* The sections $`(e',se'',\lambda)`$, $`0\le s\le1`$, all have zero set $`\mathcal P_0`$ near $`\mathcal P_0`$, because $`e'=0`$ and $`\lambda=0`$ force $`e''=0`$. So $`S_0^*\tau_E=(e',\lambda)^*\tau_{K\oplus Q}\cup e(Ob)`$ with compact support near $`M`$. By the local product structure and the homotopy above, $`(e',\lambda)^*\tau_{K\oplus Q}`$ restricts to the local generators along $`M`$. So it is the Poincaré dual of $`M`$ in $`U`$. The stabilisations add the same bundle to both sides, with the tautological section, and change nothing. The orientation of $`TU-E`$ is the complex one of $`[TB_d]+[\ker]-[\mathrm{coker}]-[\mathfrak g_{\mathbb C}]`$, which by (4.1) and (4.2) below is that of $`TM-Ob`$.

*(2)* Let $`\gamma_0`$ be the nontrivial stabiliser element at a point over $`F_M`$. It lies in $`\Gamma`$. The product chart $`O_0\times Q_0\times K_0`$ and the homotopy above are $`\Gamma`$-equivariant. So the fixed set of $`\gamma_0`$ in the chart is $`O_0^{\gamma_0}\times Q_0^{\gamma_0}\times K_0^{\gamma_0}`$, and the homotopy restricts to it. Since $`Ob_+=0`$, we have $`E_+=K_+\oplus Q_+`$ there (up to stabilisation), and the even part of the section is the even part of $`(e',\lambda)`$. After the homotopy it is the projection to $`K_0^{\gamma_0}\times Q_0^{\gamma_0}`$. So it is topologically transverse with zero set $`O_0^{\gamma_0}`$, the fixed set in $`\mathcal P_0`$. So $`S_{0+}^*\tau_{E_+}`$ is the Poincaré dual of $`F_M`$ in $`F`$.

*(3)* The NC structure on $`T^{vt}V`$ is defined in arXiv:2606.15847 by Proposition 16.6 and the lines after it. The kernels of $`\nu\oplus D`$ along the path of operators form a vector bundle over $`V\times[-\infty,\infty]`$. Its restrictions to the two ends identify $`T^{vt}V`$ stably with the bundle $`I^{\mathbb C}`$ of kernels of $`\nu\oplus D_u^{\mathbb C}`$ on $`W\oplus\Omega^0(u^*TX)`$, which is a complex bundle. Here the summands for the ends are absent. The isomorphism displayed there also carries an auxiliary complex representation. We read it with that summand on both sides, which is the only reading with equal ranks, since $`\ker(\nu\oplus D_u)`$ and $`\ker(\nu\oplus D^{\mathbb C}_u)`$ both have the rank $`\mathrm{ind}D_u+\mathrm{rk}W`$. At the points of $`\mathcal P`$ the path is constant. So there the complex structure is the one of $`T^{vt}_xV=\ker(\nu\oplus\bar\partial)`$ used in (4.1). Hence, as complex bundles on $`F_M`$ and up to equal summands from stabilisation,

```math
[N_-]=[TB_d]_-+[T^{vt}V]_-,\qquad [E_-]=[W]_-+[\mathfrak g_{\mathbb C}]_- .
```

By (4.1), $`[T^{vt}V]-[W]=[T^{vt}\mathcal P]-[Ob]`$. The holomorphic submersion $`\mathcal P\to B_d`$ gives $`[T\mathcal P]=[TB_d]+[T^{vt}\mathcal P]`$. The action of $`\mathcal G`$ with quotient $`M`$ gives

```math
[T\mathcal P]=[\mathfrak g_{\mathbb C}]+[TM].\tag{4.2}
```

Together $`[N_-]-[E_-]=[TM]_--[Ob]_-`$. $`\square`$

If another $`J`$-linear connection is used in the definition of the NC structure, the operators at $`x`$ are joined by a path of complex linear Fredholm operators with the same symbol. The complex index class, and so statement 3, does not change.

**Lemma 7.** Suppose $`Ob_+=0`$ along $`F_M`$ and $`\mathrm{rk}Ob_-\ge\mathrm{rk}N_-^M`$ on each component. Let

```math
\mathcal N=\int_M e(Ob)\cup\alpha-\int_{F_M}c_\rho(Ob_--N_-^M)\cup\alpha,\qquad \alpha=\prod_{i=1}^p ev_i^*(h\times g)\cup ev_\infty^*(h^p\times g^p).
```

Then $`\mathcal N`$ is an integer, and the coefficient $`c`$ of $`q^At^0\theta^0`$ in $`QSt^X_p(h\times g)`$ satisfies $`\int_Xc\cup(h^p\times g^p)=\mathcal N \bmod p`$.

*Proof.* *The coefficient as a count.* Choose a Morse function $`f_0`$ on $`X`$ with only even indices, for example a generic component of the moment map, and a metric such that $`(f_0,g_0)`$ is Morse-Smale. The operation does not depend on the pair (Lemma 24.5 of arXiv:2606.15847). All Morse differentials vanish. So the quasi-Frobenius map is $`x\mapsto x^{\otimes p}`$ (equation (23.3) there). In the Morse model of $`S^\infty`$ the element $`x\otimes1`$ is $`\sum_l\tau^lx\otimes w_0^l`$, where $`w_0^1,\dots,w_0^p`$ are the critical points of index zero. The part of the output at $`t^0\theta^0`$ is the part at the same critical points $`w_0^l`$, and the only trajectory from $`w_0^l`$ to $`w_0^l`$ is constant. So the coefficient at $`q^At^0\theta^0`$ is given by the numbers $`m(x_1,\dots,x_p,x')`$ of isotropy-free zeros of an FOP transverse perturbation on the compactification of $`ev^{-1}(W)`$, for

```math
W=W^{us}_{x_1}\times\dots\times W^{us}_{x_p}\times W^{st}_{x'}
```

of real codimension $`8p`$ in $`X^{p+1}`$. They are extended linearly in the $`x_i`$. The group $`\mathbb Z/p`$ permutes the points $`w_0^l`$ freely. So we may choose the perturbation for one $`l`$ without symmetry and transport it to the others.

*The choice of perturbation does not matter.* The compactification of $`ev^{-1}(W)`$ adds strata $`ev^{-1}(W')\times(\text{Morse trajectories})`$, where $`W'`$ is a product of the same kind with some critical points replaced. Since all indices are even, the codimension of $`W'`$ is at least $`8p+2`$. So the virtual dimension of $`ev^{-1}(W')`$ is at most $`-2`$. Two systems of perturbations are joined by a one-parameter family (Theorem N there, homotopy case). Its isotropy-free zeros form a one-dimensional pseudomanifold. It has no boundary points over the added strata, where the virtual dimension is at most $`-1`$ in the family. So $`m(x_1,\dots,x_p,x')`$ is well defined. All these $`W`$ are admissible constraints in the sense of Section 2.

*Use of Lemma 2.* By Lemma 6(3) the number $`\rho=\mathrm{rk}E_--\mathrm{rk}N_-`$ equals $`\mathrm{rk}Ob_--\mathrm{rk}N_-^M\ge0`$. So the hypothesis $`\rho\ge0`$ of Lemma 2 holds on every component of $`F`$. (In our case the values are $`2`$, $`1`$ and $`0`$, by Lemma 9.) Apply Lemma 2 to $`(U,E,S_0)`$, $`V=X^{p+1}`$, $`2v=8p`$, all products $`W`$ as above, and the closed submanifold

```math
C=\big(\pi^{-1}(H)\times H'\big)^{p}\times\big(\pi^{-1}(pt)\times pt\big)\subset X^{p+1},
```

with hyperplanes $`H\subset P`$ and $`H'\subset P'`$. Pull the section $`S`$ back to the compactifications along the evaluation map, and extend it constantly over collars. By part 2 of Lemma 2 this is an FOP transverse perturbation on all strata, compatible with the product structure at the boundary.

*Extension to a full equivariant system.* These perturbations are part of a system as in Theorem N of arXiv:2606.15847. Fix one index $`l_0`$. Call a moduli space of the multimodule *special* if its class is $`A`$ and its component in $`S^\infty`$ is the constant trajectory at $`w_0^{l_0}`$ or at a Novikov shift of it. The boundary strata of a special space are products of special spaces with spaces of Morse trajectories in $`X`$. Sphere bubbles give no strata (proof of Proposition 24.1 there), and a constant trajectory in $`S^\infty`$ does not break. The spaces of Morse trajectories are manifolds with zero obstruction bundle and need no perturbation. So the special spaces with the pullbacks of $`S`$ form a compatible system that is closed under passing to strata. It is invariant under the Novikov shifts, because the chart depends only on $`A`$ and the constraint $`W`$ only on the underlying critical points. The group of the multimodule is generated by the Novikov shifts and $`\mathbb Z/p`$. It acts freely on the tuples of objects, since the shifts change the capping or the integer label, and $`\mathbb Z/p`$ permutes $`w_0^1,\dots,w_0^p`$ freely. A nontrivial element of $`\mathbb Z/p`$ moves special spaces to spaces at another $`w_0^l`$, so translating $`S`$ by the group meets no condition. Now run the induction in the proof of Theorem N. At a translate of a special space take the translate of $`S`$. At every other space the perturbation is already given on the boundary strata, and it extends to the whole space by the extension property of FOP transverse sections (Lemma 8.4 there). One does this for one tuple in each orbit and translates. The result is a full equivariant system which restricts to $`S`$ on the special spaces. So $`m(x_1,\dots,x_p,x')`$ is the intersection number of the pseudocycle $`ev|_{Z^\circ}`$ with $`W`$. The closures of the $`W^{us}_x`$ and of the $`W^{st}_{x'}`$ are pseudocycles and represent dual bases of $`H_*(X,\mathbb Z)`$. The cochain $`x`$ corresponds to the class Poincaré dual to $`W^{us}_x`$. This is the usual identification of Morse and singular cohomology, and it is forced by the degree formula $`|x'|=p|x|-2c_1(A)`$. Intersection numbers of pseudocycles of complementary dimension depend only on homology classes (the identification of pseudocycles with integral homology is in Zinger, arXiv:math/0605535, Theorem 1.1). The homology of $`X`$ is free. The submanifold $`\pi^{-1}(H)\times H'`$ is dual to $`h\times g`$, and $`\pi^{-1}(pt)\times pt`$ is dual to $`h^p\times g^p`$. So

```math
\int_Xc\cup(h^p\times g^p)=\#\big(Z^\circ\cap ev^{-1}(C)\big)\bmod p .
```

By Lemma 2(3) and Lemma 6 the right side is $`\mathcal N`$. $`\square`$

## 5. The fixed locus

A component type of $`F_M`$ is given by the set $`I`$ of marks at $`\infty`$ or on $`C_1`$, with $`|I|\le1`$, and the degree $`\delta\in\{0,1\}`$ of $`f_2`$ on $`C_1`$. Here $`\delta=0`$ means that $`C_1`$ is absent.

Let $`D=\overline M_{0,2}(P,1)`$, with marks $`b_0,b_1`$. It is the blow-up of $`P\times P`$ along the diagonal, of dimension $`2p`$. Let $`x_0,x_1`$ be the two evaluation maps $`D\to P`$. A point of $`F_M`$ gives a point of $`D`$: the quotient $`R'=\hat R/\gamma`$ with the images $`b_0,b_1`$ of $`0,\infty`$ and the induced map $`g_0:R'\to P`$ of degree one. This works for both forms of $`\hat R`$ in Lemma 4, and in the second form $`R'`$ has a contracted component that carries $`b_0,b_1`$. Conversely $`\hat R`$ with its map is determined by the point of $`D`$. So $`F_M`$ of type $`(I,\delta)`$ maps bijectively to the product of $`D`$ with a moduli space for $`f_2`$. We need this only for $`I=\{\infty\}`$.

**Lemma 8.** Let $`I=\{\infty\}`$.

- For $`\delta=1`$, $`|F_M|\cong D\times\overline M_{0,2}(P',L)`$. The inputs are at $`(x_0,y_0)`$ and the output is at $`(x_1,y_1)`$, where $`y_0,y_1`$ are the evaluation maps of the second factor.
- For $`\delta=0`$, $`|F_M|\cong D\times M_\sigma(P',L)`$. The input $`i`$ is at $`(x_0,ev_i)`$ and the output is at $`(x_1,ev_\infty)`$.

*Proof.* For $`\delta=1`$ the part $`A`$ carries no degree. So it is the main component with marks $`1,\dots,p`$ and with $`0\in\hat R`$ attached at $`z_\infty`$. The map $`f_2`$ is constant on $`A\cup\hat R`$, and $`C_1`$ with its node and the output mark is a point of $`\overline M_{0,2}(P',L)`$. For $`\delta=0`$ the curve $`A`$ with the node $`n`$ to $`\hat R`$ in the role of the output mark is a point of $`M_\sigma(P',L)`$, and $`f_2|_{\hat R}`$ is constant with value $`ev_\infty`$. In both cases the map is holomorphic and bijective. The right sides are complex manifolds, since a stable map of degree one to a projective space with the given marks has no automorphisms. $`|F_M|`$ is a complex manifold, as the fixed locus in an orbifold with isotropy of order at most two. A holomorphic bijection between complex manifolds of the same dimension is biholomorphic. $`\square`$

**Lemma 9.**

1. $`Ob_+=0`$ and $`Ob_-=\mathcal L^{\oplus r}`$ along $`F_M`$. The class $`c_1(\mathcal L)`$ is pulled back from $`D`$.
2. $`\mathrm{rk}N_-^M=p+1`$ for $`(\varnothing,0)`$, $`p+2`$ for $`|I|=1,\delta=0`$, and $`p+3`$ for $`\delta=1`$. So $`\rho=2,1,0`$ in these cases.
3. For $`I=\{\infty\}`$ and $`\delta=0`$, $`c_1(Ob_--N_-^M)=\psi_n+(\text{a class pulled back from }D)`$. Here $`\psi_n=c_1(T_n^*A)`$ on $`M_\sigma(P',L)`$.

*Proof.* (1) $`f_1`$ is constant on $`A`$ and $`C_1`$, which are attached at one point each. So $`H^1(C,f_1^*\mathcal O(-1))=H^1(\hat R,f_1^*\mathcal O(-1))`$. Let $`q:\hat R\to R'`$ be the quotient. It is a double cover branched at $`b_0,b_1`$ and étale over the node, if there is one. So $`q_*\mathcal O=\mathcal O\oplus\mathcal B^{-1}`$, where $`\mathcal B`$ has degree one on the component with $`b_0,b_1`$ and degree zero on the other one, and $`\gamma`$ acts by $`-1`$ on $`\mathcal B^{-1}`$. The even part of $`H^1`$ is $`H^1(R',g_0^*\mathcal O(-1))=0`$. By Lemma 3 the odd part has dimension one. The data $`(\hat R,f_1|_{\hat R},0,\infty)`$ form a stable map in $`\overline M_{0,2}(P,2)`$ with an involution. The moduli space $`\tilde D`$ of these pairs is a compact orbifold whose underlying space maps bijectively to $`D`$, and $`\mathcal L`$ is pulled back from $`\tilde D`$. Since $`H^*(\tilde D,\mathbb Q)=H^*(D,\mathbb Q)`$, the claim follows.

(2), (3) By deformation theory of maps, as in the proof of Lemma 3,

```math
[TM]=[H^0(C,f^*T(P\times P'))]+[\mathrm{Ext}^1(\Omega_C(\text{marks}),\mathcal O_C)]-[\mathrm{Ext}^0(\Omega_C(\text{marks}),\mathcal O_C)]-[T_\sigma M_{0,p+1}] .
```

We take odd parts.

*Sections.* An odd section vanishes on $`A`$ and $`C_1`$, where $`\gamma`$ is the identity. On $`\hat R`$ the bundle $`f_2^*TP'`$ is trivial, so its global sections are constant and even, and there is no odd one. The component in $`TP`$ gives $`G=H^0(R',g_0^*TP\otimes\mathcal B^{-1})`$. Such sections vanish at $`0`$ and $`\infty`$, so they extend by zero to $`C`$. Since $`H^1(C,f^*T(P\times P'))=0`$, also $`H^1(R',g_0^*TP\otimes\mathcal B^{-1})=0`$. So $`\mathrm{rk}G=\deg(g_0^*TP)-p+p=p+1`$.

*Domains.* The nodes between $`A`$, $`\hat R`$ and $`C_1`$ persist along $`F_M`$. So the Ext terms split into the terms of $`A`$, $`\hat R`$, $`C_1`$ with their nodes added to the marks, and one line $`T'\otimes T''`$ for each of these nodes. The terms of $`A`$, $`C_1`$ and $`\sigma`$ are even. The node at $`0`$ gives $`L_0=T_nA\otimes T_0\hat R`$, and for $`\delta=1`$ the node at $`\infty`$ gives $`L_1=T_\infty\hat R\otimes TC_1`$. Both are odd, since $`\gamma`$ acts by $`-1`$ on $`T_0\hat R`$ and $`T_\infty\hat R`$. For $`\hat R`$ with $`0`$ and $`\infty`$ both special we have $`\Omega_{\hat R}(0+\infty)=q^*\Omega_{R'}(b_0+b_1)`$. So the odd part is $`[\mathrm{Ext}^1]-[\mathrm{Ext}^0]`$ of $`(\Omega_{R'}(b_0+b_1),\mathcal B^{-1})`$. It has constant rank. For $`R'=\mathbb{CP}^1`$ it is computed by the cohomology of $`\mathcal O(2-2-1)=\mathcal O(-1)`$, so the rank is zero. If $`\infty`$ is not special, the line $`T_\infty\hat R`$ has to be subtracted, because vector fields on $`\hat R`$ may then move $`\infty`$. Altogether

```math
[N^M_-]=[G]+[L_0]+\delta[L_1]+[\text{rank }0\text{ class of }\hat R]-[T_\infty\hat R]\ (\text{last term only for }(\varnothing,0)).
```

This gives the ranks. Since $`\mathrm{rk}Ob_-=p+3`$, it gives $`\rho`$.

For $`I=\{\infty\}`$, $`\delta=0`$ we have $`\rho=1`$. The bundles $`Ob_-`$, $`G`$, $`T_0\hat R`$ and the rank zero class are pulled back from $`\tilde D`$. So modulo classes from $`D`$ we get $`c_1(Ob_--N_-^M)=-c_1(L_0)=-c_1(T_nA)=\psi_n`$. $`\square`$

**Lemma 10.** $`\int_{M_\sigma(P',L)}\psi_\infty\cup\prod_{i=1}^pev_i^*g\cup ev_\infty^*g^p=1`$.

*Proof.* The dimension of $`M_\sigma(P',L)`$ is $`p+(p+1)=2p+1`$, which is the degree of the integrand. Contraction of all trees is a map $`\mathrm{ct}:A\to C_0=\mathbb{CP}^1`$ with $`\mathrm{ct}(n)=z_\infty`$, where $`n`$ is the output mark. Its derivative at $`n`$ is a section of $`T_n^*A\otimes T_{z_\infty}\mathbb{CP}^1`$, and the second factor is a trivial line. It vanishes exactly when $`n`$ is not on $`C_0`$. Then $`n`$ lies on a tree attached at $`z_\infty`$. This tree carries all of the degree, since the total degree is one and a tree without degree with one mark and one node is unstable. So it is a single component of degree one, and $`f_2`$ is constant on $`C_0`$. This locus is $`\mathcal D\cong\overline M_{0,2}(P',L)`$, of dimension $`2p`$. In local coordinates a neighbourhood of $`\mathcal D`$ is given by the smoothing $`xy=s`$ of the node, where $`s`$ is a transverse coordinate, $`x`$ is a coordinate on $`C_0`$ and $`y`$ on the tree. Near $`n`$ we have $`x=s/y`$, so the derivative of $`\mathrm{ct}`$ is a unit times $`s`$. So the section vanishes to first order, and $`\psi_\infty`$ is dual to $`\mathcal D`$. On $`\mathcal D`$ the inputs are at $`y_0`$ and the output is at $`y_1`$. The integral is $`\int_{\overline M_{0,2}(P',L)}y_0^*g^p\cup y_1^*g^p=1`$, the number of lines through two general points, which is counted transversally. $`\square`$

**Lemma 11.** $`\int_{F_M}c_\rho(Ob_--N^M_-)\cup\alpha=\tfrac12+\tfrac12=1`$.

*Proof.* On $`F_M`$ all marks outside $`I`$ have $`P`$-coordinate $`x_0`$, and a mark in $`I`$ has $`P`$-coordinate $`x_1`$. In $`\alpha`$ the inputs carry $`h`$ and the output carries $`h^p`$.

*$`I=\varnothing`$.* The integrand contains $`x_0^*h^{2p}`$. This is zero, since $`h^{p+1}=0`$ on $`P`$.

*$`I=\{i\}`$ an input.* The integrand contains $`x_0^*h^{2p-1}`$. This is zero, since $`2p-1\ge p+1`$ for $`p\ge2`$.

*$`I=\{\infty\}`$.* The integrand contains $`x_0^*h^p\cup x_1^*h^p`$, of degree $`2p=\dim D`$, with integral $`1`$ over $`D`$. So every class of positive degree from $`D`$ contributes zero. For $`\delta=1`$ we have $`\rho=0`$, and by Lemma 8 the contribution is

```math
\tfrac12\int_Dx_0^*h^p\cup x_1^*h^p\cdot\int_{\overline M_{0,2}(P',L)}y_0^*g^p\cup y_1^*g^p=\tfrac12 .
```

For $`\delta=0`$ we have $`\rho=1`$, and by Lemmas 8, 9 and 10 the contribution is

```math
\tfrac12\int_Dx_0^*h^p\cup x_1^*h^p\cdot\int_{M_\sigma(P',L)}\psi_\infty\cup\prod_iev_i^*g\cup ev_\infty^*g^p=\tfrac12 .\qquad\square
```

## 6. End of the proof

By Lemma 9 the hypotheses of Lemma 7 hold: $`Ob_+=0`$ and $`\rho\ge0`$. By Lemmas 5, 7 and 11

```math
\int_Xc\cup(h^p\times g^p)=\mathcal N=0-1=-1 .
```

This is statement 2. With Lemma 1 it proves Theorem 1. The sign in the identity is $`(-1)^{2\cdot2\cdot p(p-1)/2}=1`$, and a sign would not matter, since $`-1`$ and $`1`$ are both nonzero mod $`p`$. $`\square`$

Only Lemma 1 and the last sentence of Lemma 7 use that the operation is taken mod $`p`$. The integer $`\mathcal N=-1`$ is the same for every integer $`p\ge2`$ in the place of the prime.

## 7. Comments

**Scope.** $`X_1`$ is not semipositive, since $`c_1(B)=-2`$ and $`3-\dim X_1=-2p\leq-2`$. So there is no conflict with the definition of Seidel and Wilkins or with the monotone theorem (arXiv:2607.25960, Theorem 1.11). Whether the identity holds when both factors and the product are semipositive but not monotone is not decided here.

**Why the identity fails.** The map $`M_\sigma(X_1\times X_2,(2B,L))\to M_\sigma(X_1,2B)\times M_\sigma(X_2,L)`$ is birational but not an isomorphism. It is not injective where both factors have bubbles at the same point of the main component. Rational counts do not see this, and they satisfy a product formula on all closed symplectic manifolds (arXiv:2212.11797, Theorem 1.3). The integer count drops the part of the rational count that is carried by curves with symmetry. That part changes under such a map.

**Known failures.** Bai and Xu point out that integer counts of this kind may violate the $`S_n`$, forgetful and splitting axioms (arXiv:2201.02688, Remark 1.9). The product property is not mentioned there.

**Checks.** The program `verify.py` tests the formula of Lemma 2 on an explicit orbifold by exact solution counts. It recomputes the terms of Lemma 11 by torus localization for $`p=2,3,5`$ and the number of Lemma 5 for $`p=2`$. It also checks that the right side in Lemma 7 is an integer for many bundles $`\mathcal O\oplus\mathcal O(-1)^r`$. These are tests. The proof above does not depend on them.
