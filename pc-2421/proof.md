# Positive Liouville entropy near every integrable surface metric: proof

## 0. Statements, conventions, plan

$`M`$ is a closed connected surface, orientable or not. All metrics are $`C^\infty`$. For a metric $`g`$ put $`H_g(q,p)=\frac12 g_q^{-1}(p,p)`$ on $`T^*M`$ and $`S^*M=S^*_gM=\{H_g=\frac12\}`$. The geodesic flow $`\phi^t`$ on $`S^*M`$ is the Hamiltonian flow, and it is conjugate to the flow on the unit tangent bundle. It preserves $`\alpha\wedge d\alpha`$ with $`\alpha=p\,dq`$, which is the Liouville measure up to a constant. $`X`$ is the generator of $`\phi^t`$.

**Theorem 1.** Let $`g`$ be a smooth Riemannian metric on $`M`$ whose geodesic flow has a second smooth first integral that commutes with $`H_g`$ and is independent of it on an open dense subset of $`T^*M`$. Then every $`C^\infty`$ neighbourhood of $`g`$ contains a smooth Riemannian metric $`\tilde g`$ whose unit speed geodesic flow has positive Kolmogorov-Sinai entropy for normalized Liouville measure.

**Theorem 2.** The same conclusion (arbitrarily $`C^\infty`$-small perturbations with positive Liouville entropy) holds for every smooth Riemannian metric on $`M`$ that has a closed geodesic which is not hyperbolic, that is, whose linearized return map has trace in $`[-2,2]`$.

A $`C^\infty`$ neighbourhood of $`g`$ contains a ball $`\{|\tilde g-g|_{C^{r_0}(M)}\lt \epsilon_0\}`$ for some integer $`r_0\ge2`$ and some $`\epsilon_0\gt 0`$. We fix $`r_0`$ and $`\epsilon_0`$. The metric $`\tilde g`$ is reached in finitely many changes, and each change can be made as small as we like in $`C^{r_0}`$ after the earlier ones are fixed. So it is enough to show that each step is possible with an arbitrarily small $`C^{r_0}`$ change. All metrics stay $`C^\infty`$.

**Plan.**

- Section 1: tools. Return maps, kicks, and the exact correction lemma (Lemma 3), which is the main new device.
- Section 2: an integrable metric can be perturbed to have an elliptic closed geodesic. So Theorem 1 follows from Theorem 2.
- Section 3: near an elliptic closed geodesic we create a hyperbolic closed geodesic with a homoclinic band, that is, an arc contained in both invariant manifolds.
- Section 4: the long returns along the band, rescaled, converge to an explicit family of maps.
- Section 5: compositions of these maps contain the stochastic island of Berger and Turaev.
- Section 6: for the true metric the eight connections of the island are broken by a tiny amount. Lemma 3 restores them exactly.
- Section 7: entropy.

**Results quoted.** Besides textbook facts (Sard, Liouville-Arnold, Birkhoff normal form, smooth dependence of local invariant manifolds on parameters, Pesin's entropy formula, connectedness of the group of compactly supported area preserving diffeomorphisms of the plane) we use two results from P. Berger and D. Turaev, *On Herman's positive entropy conjecture*, arXiv 1704.02473 (cited as [BT]).

- **[BT, Prop. 2.1].** There is a compactly supported area preserving diffeomorphism $`\mathring F`$ of the plane (after scaling, supported in the unit disc $`\mathbb D`$) with an island bounded by four smooth circles $`\mathring L_i^a\cup\mathring L_i^b`$, $`0\le i\le3`$. Each circle consists of two saddle fixed points $`P_i,Q_i`$ and two heteroclinic links $`\mathring L_i^a,\mathring L_i^b`$ contained in $`W^u(P_i)\cap W^s(Q_i)`$. If $`F`$ is area preserving and $`C^2`$-close to $`\mathring F`$, and if the continuations $`W^u_{F}(P_i)`$ and $`W^s_{F}(Q_i)`$ again form four such circles, $`C^2`$-close to the original ones, then these circles bound a region of positive area on which the maximal Lyapunov exponent of $`F`$ is positive.
- **[BT, Prop. 2.2].** For every $`r`$ there is $`r'`$ such that for every area preserving $`F`$ that is $`C^{r'}`$-close to $`\mathring F`$ there is a $`C^r`$-small function $`\psi`$ of one variable such that $`S_\psi\circ F`$, $`S_\psi(x,y)=(x,y+\psi(x))`$, has four such circles, $`C^r`$-close to the original ones. (The value is $`r'=r+8`$ in the paper. The corrigendum in version 2 replaces a contraction argument by the Schauder principle and loses one more derivative. The value of $`r'`$ does not matter here.)

In [BT] Proposition 2.1 is stated for a map $`\check F`$, and $`\mathring F=\mathring\phi\circ\check F\circ\mathring\phi^{-1}`$ with a smooth area preserving diffeomorphism $`\mathring\phi`$ of the plane. The hypotheses and the conclusion do not change under this conjugation. The letters $`P_i,Q_i`$ are used as in Proposition 2.1 there, so that the links run from $`P_i`$ to $`Q_i`$. In the printed text of Proposition 2.2 the circles are written $`W^s(P_i)\cup W^u(Q_i)`$, with the two letters exchanged. This is only a matter of names. What we use is that each circle consists of two links that run from one of its saddles to the other.

The geometry of $`\mathring F`$ ([BT, Def. 4.4, Def. 4.6, Prop. 4.7]) is as follows. There are eight pairwise disjoint closed vertical strips $`V_i^a=I_i^a\times\mathbb R`$, $`V_i^b=I_i^b\times\mathbb R`$.

- (G1) $`V_i^a\cap\mathring L_i^a`$ is one horizontal segment $`D_i^a`$ over the whole interval $`I_i^a`$, which has length $`2\tau_i`$. Near it $`\mathring F(x,y)=(x-\tau_i,y)`$.
- (G2) $`V_i^b\cap\mathring L_i^b`$ is the union of two disjoint horizontal segments $`D_i^b`$, $`\hat D_i^b`$ over the whole interval $`I_i^b`$, of length $`2\tau_i`$. Near $`D_i^b`$ we have $`\mathring F(x,y)=(x+\tau_i,y)`$. The dynamics on the link passes $`D^b_i`$ first and $`\hat D^b_i`$ later.
- (G3) $`V_i^b\cap\mathring L_i^a=\varnothing`$. For $`j\ge1`$ and $`i\ne j`$ the strips $`V_i^a,V_i^b`$ do not meet the circle $`\mathring L_j^a\cup\mathring L_j^b`$.

The circle $`i=0`$ is the outer one.

We say that two functions or curves are close in $`C^k`$ when the difference is small in the $`C^k`$ norm on the compact set under discussion. $`C`$ denotes constants that may change from line to line.

## 1. Tools

### 1.1 Tubes and box maps

Let $`u`$ be a smooth function on an open set of $`M`$ with $`|du|_g=1`$. Its gradient lines are unit speed geodesics. If $`x`$ is a label of these lines, then in the coordinates $`(s,x)`$, $`s=u`$,

```math
g=ds^2+f(s,x)^2dx^2,\qquad f\gt 0. \tag{1}
```

A domain $`\{|s|\le s_1,\ x\in I\}`$ of such coordinates is called a *tube*. The lines $`x=`$ const are geodesics. With momenta $`(p_s,p)`$ dual to $`(s,x)`$ we have $`2H_g=p_s^2+p^2/f^2`$. On $`\{2H_g=1,p_s\gt 0\}`$ we use $`s`$ as time. The flow is then the Hamiltonian flow of

```math
K_0(s,x,p)=-\sqrt{1-p^2/f^2},\qquad x'=\partial_pK_0,\quad p'=-\partial_xK_0, \tag{2}
```

for the form $`dx\wedge dp`$, because $`\alpha=p_s\,ds+p\,dx=p\,dx-K_0\,ds`$. The line $`p=0`$ consists of fixed points. Write $`\varphi^{s',s}`$ for the flow of $`K_0`$ from time $`s'`$ to time $`s`$. Then

```math
\varphi^{0,s}(x,p)=(x+O(p),\,p+O(p^2)). \tag{3}
```

Let $`\hat g`$ be another metric that equals $`g`$ outside a compact subset of the interior of the tube. Its flow on $`\{2H_{\hat g}=1,p_s\gt 0\}`$ is the flow $`\hat\varphi`$ of $`\hat K=-p_s`$, where $`p_s`$ solves $`2H_{\hat g}(s,x,p_s,p)=1`$. We define the **box map**

```math
\mathcal K=\varphi^{s_1,0}\circ\hat\varphi^{-s_1,s_1}\circ\varphi^{0,-s_1}.
```

It describes the effect of the change of metric in the labels $`(x,p)`$ of the unperturbed rays at $`s=0`$. If the coordinates $`(x,p)`$ at $`s=0`$ are used for a section and a return map $`F`$ of $`g`$ from the section to itself passes the tube only at the end, then the return map of $`\hat g`$ is $`\mathcal K\circ F`$. Here and later a return map is read off just after the tube, in the labels at $`s=0`$. By the standard interaction picture, $`\mathcal K`$ is the time-$`2s_1`$ map of the time dependent Hamiltonian

```math
\delta K(s,\cdot)=(\hat K-K_0)(s,\cdot)\circ\varphi^{0,s}. \tag{4}
```

If changes are made in disjoint $`s`$-intervals, the box maps are composed in the order of $`s`$.

**Lemma 1 (kicks).** Let $`a(s,x)=\mu\,b(s)h(x)`$ with $`b\in C_c^\infty(-s_1,s_1)`$, $`\int b=1`$, and $`h`$ smooth with compact support in $`I`$. Let $`\hat g=e^{2a}g`$. Introduce $`p=\kappa Y`$. Let $`\mu=\kappa`$. For fixed $`h`$, $`b`$ and $`f`$, as $`\kappa\to0`$,

```math
\mathcal K(x,\kappa Y)=(x,\kappa(Y+h'(x)))+\text{error},
```

where the error in the coordinates $`(x,Y)`$ is $`O(\kappa)`$ in $`C^k`$ on compact sets, for every $`k`$. The error bound is uniform for $`h`$ in bounded sets of $`C^{k+3}`$.

*Proof.* Here $`\hat K=-\sqrt{e^{2a}-p^2/f^2}`$. So $`\hat K-K_0=-a+O(a^2+|a|p^2)=-\kappa b(s)h(x)+O(\kappa^2)`$ with derivatives in $`(x,Y)`$. By (3), $`\delta K=-\kappa b(s)h(x)+O(\kappa^2)`$ with derivatives in $`(x,Y)`$. In the coordinates $`(x,Y)`$ the form is $`\kappa\,dx\wedge dY`$, so the Hamiltonian is $`\delta K/\kappa=-b(s)h(x)+O(\kappa)`$. Its flow is $`Y'=b(s)h'(x)+O(\kappa)`$, $`x'=O(\kappa)`$. Integration gives the claim. $`\square`$

### 1.2 Linear and quartic kicks on a closed geodesic

Let $`c`$ be a prime closed geodesic. It does not run back along itself, so two different strands cross transversally and there are finitely many crossings. Fix a point of $`c`$ that is not a crossing, and a tube around it in coordinates (1) with $`c=\{x=0\}`$ and with the label $`x`$ equal to arclength on the curve $`s=0`$, which meets $`c`$ orthogonally. If the tube is small, all orbits close to $`c`$ cross it once per turn. Let $`P`$ be the return map of the section $`\{s=0\}`$ in the coordinates $`z=(x,p)`$. It fixes $`0`$ and preserves $`dx\wedge dp`$. Let $`\mathcal J`$ be the matrix with $`X_q=\mathcal J\nabla q`$ for the Hamiltonian field of a function $`q`$.

Take $`a=\varepsilon b(s)\chi(x)x^m`$, $`m\ge2`$, $`b\ge0`$ not identically zero, $`\chi`$ a cutoff equal to $`1`$ near $`0`$. Then $`a`$ and $`da`$ vanish on $`c`$, so $`c`$ stays a geodesic with the same parametrization. Write $`x\circ\varphi^{0,s}(z)=\ell_s(z)+O(|z|^2)`$ with the covector $`\ell_s`$. By (4),

```math
\mathcal K=\mathrm{id}-\varepsilon X_{q_m}+O(|z|^{m})+O(\varepsilon^2),\qquad q_m(z)=\int b(s)\,\ell_s(z)^m\,ds, \tag{5}
```

where the term $`O(|z|^m)`$ contains a factor $`\varepsilon`$ and the term $`O(\varepsilon^2)`$ is $`O(\varepsilon^2|z|^{m-1})`$. The components of $`\ell_s`$ in $`s`$ solve the Jacobi equation and are linearly independent. Hence $`\ell_s`$ and $`\ell_{s'}`$ are independent for $`s\neq s'`$ close to each other, and $`q_m`$ is positive definite for even $`m`$.

**Lemma 2.** Let $`c`$ be a prime closed geodesic of $`g`$ with $`|\operatorname{tr}DP(0)|\le2`$. There are arbitrarily small smooth perturbations of $`g`$ for which $`c`$ is still a closed geodesic, $`DP(0)`$ has eigenvalues $`e^{\pm2\pi i\nu_0}`$ with $`\nu_0`$ irrational, and the first Birkhoff coefficient $`\nu_1`$ of $`P`$ at $`0`$ is not zero.

*Proof.* Write $`DP(0)=\frac{\theta}{2}I+\mathcal JS`$ with $`\theta=\operatorname{tr}DP(0)`$ and $`S`$ symmetric. This is possible because $`\mathcal JS`$ runs over all trace free matrices. Since $`\mathcal J S`$ is trace free, $`1=\det DP(0)=\theta^2/4+\det S`$. So $`\det S=1-\theta^2/4\ge0`$ and $`S`$ is semidefinite. Use the kick with $`m=2`$ and let $`Q\gt 0`$ be the matrix with $`\nabla q_2(z)=Qz`$. The new derivative is $`(I-\varepsilon\mathcal JQ+O(\varepsilon^2))DP(0)`$. For symmetric $`2\times2`$ matrices $`\mathcal JQ\mathcal J=-\operatorname{adj}Q`$, so the trace has $`\varepsilon`$-derivative

```math
-\operatorname{tr}(\mathcal JQ\mathcal JS)=\operatorname{tr}(\operatorname{adj}(Q)S)\quad\text{at }\varepsilon=0 .
```

If $`S\ne0`$ this is not zero, because $`\operatorname{adj}Q\gt 0`$ and $`S`$ is semidefinite and not zero. So small $`\varepsilon`$ of a suitable sign gives every trace in a one sided neighbourhood of $`\theta`$ inside $`(-2,2)`$, and we can take $`\nu_0`$ irrational. If $`S=0`$, then $`DP(0)=\pm I`$, and the new derivative is $`\pm A_\varepsilon`$ with $`A_\varepsilon\in SL_2`$, $`A_\varepsilon=\exp(-\varepsilon\mathcal JQ+O(\varepsilon^2))`$. So its trace is $`\pm(2-\varepsilon^2\det Q+O(\varepsilon^3))`$, which is in $`(-2,2)`$ for small $`\varepsilon\ne0`$ and takes a continuum of values. Again we can take $`\nu_0`$ irrational.

Now let $`\nu_0`$ be irrational. If $`\nu_1=0`$ use the kick with $`m=4`$. It does not change the 2-jet of $`P`$ at $`0`$. Let $`\Psi`$ be a symplectic change of coordinates that brings $`P`$ to Birkhoff form up to terms of order $`4`$. In these coordinates $`\mathcal K=\mathrm{id}-\varepsilon X_{q_4\circ D\Psi(0)}+O(\varepsilon^2|z|^3)+O(\varepsilon|z|^4)`$. The new cubic terms are changed to first order by the field of $`q_4\circ D\Psi(0)`$, and the twist coefficient changes to first order by a nonzero multiple of the mean of this quartic form over the unit circle. The mean is positive. So $`\nu_1\ne0`$ for small $`\varepsilon\ne0`$. $`\square`$

### 1.3 The exact correction lemma

A smooth curve $`p=W'(x)`$ in the section $`\{s=0\}`$ of a tube is a Lagrangian graph. The function $`W`$ is its *potential*. Near $`s=0`$ there is a unique function $`u_W`$ with $`|du_W|_g=1`$, $`\partial_su_W\gt 0`$, $`u_W(0,x)=W(x)`$. Its differential consists of the orbits that start on the graph. For small $`W'`$ it exists on the whole tube (over a slightly smaller $`x`$-interval).

**Lemma 3 (exact correction).** Let $`A,W,W_2`$ be smooth functions on a neighbourhood of a compact interval $`I'\subset I`$, with small derivatives, such that $`A=W`$ near both ends of $`I'`$ and $`W'(x)\neq W_2'(x)`$ on $`I'`$. Suppose $`A`$ and $`W`$ are close enough to each other. Then there is a smooth metric $`\hat g`$ that equals $`g`$ outside the part of the tube over $`I'`$ (enlarged by an arbitrarily small amount) and whose box map $`\mathcal K`$ satisfies

- (i) $`\mathcal K`$ maps the graph of $`A'`$ over $`I'`$ onto the graph of $`W'`$ over $`I'`$,
- (ii) $`\mathcal K`$ maps the graph of $`W_2'`$ over $`I'`$ onto itself,
- (iii) $`\mathcal K=\mathrm{id}`$ near the ends of $`I'`$.

One can take

```math
\hat g^{-1}=g^{-1}+\eta E,\qquad \eta=1-|dw|_g^2,\quad w=u_A+\vartheta(s)(u_W-u_A),\quad E(p_s,p)=\frac{p_s\,(p-r_2p_s)}{w_s\,(w_x-r_2w_s)},\quad r_2=\frac{\partial_xu_{W_2}}{\partial_su_{W_2}}, \tag{6}
```

where $`\vartheta`$ is smooth, $`0`$ for $`s\le-s_2`$ and $`1`$ for $`s\ge s_2`$, $`0\lt s_2\lt s_1`$.
If (ii) is not needed, one can take the conformal metric $`\hat g=|dw|_g^2\,g`$.

*Proof.* Where $`A=W`$ the functions $`u_A,u_W`$ agree, by uniqueness. So $`w=u_A`$ there and $`\eta=0`$. For $`|s|\ge s_2`$ we have $`w=u_A`$ or $`w=u_W`$, so again $`\eta=0`$. Hence $`\hat g=g`$ off a compact subset of the interior of the tube. The form $`\eta E`$ is small when $`A`$ is close to $`W`$, so $`\hat g^{-1}`$ is positive definite. We have $`E(dw)=1`$, so $`\hat g^{-1}(dw,dw)=|dw|_g^2+\eta=1`$. Also $`E(du_{W_2})=0`$, so $`\hat g^{-1}(du_{W_2},du_{W_2})=1`$. Thus the graphs of $`dw`$ and $`du_{W_2}`$ are Lagrangian surfaces contained in $`\{2H_{\hat g}=1\}`$. The Hamiltonian field is tangent to a Lagrangian surface in its energy level, so both surfaces are invariant under the flow of $`\hat g`$ inside the tube. An orbit that enters on the graph of $`du_A`$ at $`s=-s_1`$ leaves on the graph of $`du_W`$ at $`s=s_1`$. In the labels at $`s=0`$ this is (i). In the same way the graph of $`du_{W_2}`$ gives (ii). Near the ends of $`I'`$ nothing was changed, which is (iii), and it shows that the maps in (i) and (ii) are onto. For the conformal choice $`\hat g^{-1}(dw,dw)=|dw|_g^{-2}|dw|_g^2=1`$, and the same argument gives (i) and (iii). $`\square`$

**Size of the correction.** Write $`W=\kappa\bar W`$, $`A=\kappa\bar A`$, $`W_2=\kappa\bar W_2`$ with a small $`\kappa\gt 0`$, where $`\bar W,\bar A,\bar W_2`$ are bounded in $`C^{k+2}`$ and $`|\bar W'-\bar W_2'|\ge d_0\gt 0`$. The equation $`|du|_g=1`$ for $`u=s+\kappa\bar u`$ reads

```math
\bar u_s=-\tfrac12\kappa\,(\bar u_s^2+\bar u_x^2/f^2). \tag{7}
```

So $`\bar u`$ is bounded in $`C^{k+1}`$, and $`|\bar u_W-\bar u_A|_{C^{k+1}}\le C|\bar W-\bar A|_{C^{k+2}}`$. Put $`\bar w=\bar u_A+\vartheta(\bar u_W-\bar u_A)`$. Then $`\eta=-2\kappa\bar w_s-\kappa^2(\bar w_s^2+\bar w_x^2/f^2)`$. By (7) this vanishes when $`\bar u_W=\bar u_A`$. So

```math
\eta=\kappa\bar\eta,\qquad |\bar\eta|_{C^k}\le C|\bar W-\bar A|_{C^{k+2}}. \tag{8}
```

The denominator in (6) is $`w_s(w_x-r_2w_s)=\kappa(\bar W'-\bar W_2'+O(\kappa)+O(|\bar W-\bar A|_{C^{2}}))`$. Hence

```math
|\hat g-g|_{C^k}\le C\,|\bar W-\bar A|_{C^{k+2}} \quad\text{in the coordinates }(s,x), \tag{9}
```

with $`C`$ independent of $`\kappa`$. In the coordinates $`(x,Y)`$, $`p=\kappa Y`$, solving $`2H_{\hat g}=1`$ for $`p_s`$ gives

```math
\frac{\delta K}{\kappa}=\frac{\bar\eta}{2}\cdot\frac{Y-\bar W_2'}{\bar W'-\bar W_2'}\,(1+o(1))+O(\kappa|\bar\eta|), \tag{10}
```

so $`\mathcal K`$ is $`O(|\bar W-\bar A|_{C^{k+3}})`$-close to the identity in $`C^{k-1}`$ in these coordinates.
For the conformal choice the bounds are better by a factor $`\kappa`$ in (9) and the same in (10).

### 1.4 How a connection is joined

Let $`F`$ be an area preserving map of a disc in the plane with coordinates $`(x,y)`$, $`F^*(y\,dx)-y\,dx=dS_F`$. Let $`P,Q`$ be saddle fixed points (possibly $`P=Q`$) with $`S_F(P)=S_F(Q)`$. Suppose that over an interval $`I`$ an arc of $`W^u(P)`$ and an arc of $`W^s(Q)`$ are graphs $`y=U'(x)`$ and $`y=V'(x)`$, where $`F`$ moves the points of both graphs to the right (or both to the left). On $`W^u(P)`$ let $`\beta`$ be the primitive of $`y\,dx`$ that vanishes at $`P`$, and on $`W^s(Q)`$ let $`\beta'`$ be the primitive that vanishes at $`Q`$. Then

```math
\beta(Fz)=\beta(z)+S_F(z)-S_F(P),\qquad \beta'(Fz)=\beta'(z)+S_F(z)-S_F(Q), \tag{11}
```

because both sides have the same differential and agree at the saddle. We take $`U=\beta`$ and $`V=\beta'+`$const as functions of $`x`$, with $`U(x_1)=V(x_1)`$ at one chosen $`x_1\in I`$.

Let $`\zeta`$ be a smooth function on $`I`$, $`0`$ to the left of $`[c_1,c_2]\subset I`$ and $`1`$ to the right of it. Put $`W=U+\zeta(V-U)`$ and let $`\mathcal L_I`$ be the graph of $`W'`$. Its image under $`F`$ is, where it is over $`I`$, the graph of $`A'`$ with

```math
A(\bar x)=W(x)+S_F(x,W'(x))-S_F(P),\qquad \bar x=F_1(x,W'(x)). \tag{12}
```

By (11) and $`S_F(P)=S_F(Q)`$ we have $`A=U`$ at points $`\bar x`$ whose preimage is to the left of $`c_1`$, and $`A=V`$ at points whose preimage is to the right of $`c_2`$. So $`A=W`$ outside $`[c_1,F_1(c_2,W'(c_2))]`$. This is the only place where the equality of actions is used.

Now assume that $`\mathcal K`$ is an area preserving map, equal to the identity outside the strip over the interior of $`I`$, that maps the graph of $`A'`$ onto the graph of $`W'`$, and that maps every other crossing of the strip by the arc of $`W^s(Q)`$ between $`I`$ and $`Q`$ (if there is one) onto itself. Let $`\mathcal L`$ be the union of the arc of $`W^u(P)`$ up to the strip, the graph $`\mathcal L_I`$, and the arc of $`W^s(Q)`$ from the strip to $`Q`$. Then

```math
\mathcal K F(\mathcal L)=\mathcal L . \tag{13}
```

Indeed $`F`$ maps the first arc into itself extended by the graph of $`U'=A'`$ on the left part, it maps $`\mathcal L_I`$ to the graph of $`A'`$ and its continuation, and it maps the last arc into itself. Then $`\mathcal K`$ repairs the graph of $`A'`$ and keeps the other crossings as sets. If $`\mathcal KF`$ has no fixed point on the open arc, then $`\mathcal L`$ is an arc of $`W^u_{\mathcal KF}(P)\cap W^s_{\mathcal KF}(Q)`$. This is the case when the displacement caused by $`\mathcal K`$ along the curve is smaller than the advance of $`F`$.

## 2. Integrable metrics: an elliptic closed geodesic after a small perturbation

**Proposition 4.** Let $`g`$ be as in Theorem 1. Then arbitrarily small smooth perturbations of $`g`$ (including no perturbation) have a closed geodesic that is not hyperbolic.

With Theorem 2 this gives Theorem 1.

### 2.1 Invariant tori

Let $`f`$ be the second integral. It is independent of $`H_g`$ at some point $`(q,p)`$ with $`p\neq0`$. The function $`f(q,\lambda p)`$ is again an integral for $`\lambda\gt 0`$, since dilation maps geodesics to geodesics. So we may assume that the point lies in $`S^*M`$. Then $`f|_{S^*M}`$ has nonzero differential on a nonempty open set $`O\subset S^*M`$, and $`f(O)`$ contains an interval. By Sard's theorem there is $`z\in O`$ for which $`v=f(z)`$ is a regular value of $`f|_{S^*M}`$. Let $`T`$ be the component of $`\{f=v\}\cap S^*M`$ through $`z`$. It is compact, $`dH`$ and $`df`$ are independent along it, and it is invariant under the two commuting Hamiltonian flows. By the Liouville-Arnold theorem $`T`$ is a Lagrangian torus with action-angle coordinates $`(\theta_1,\theta_2,I_1,I_2)`$, $`\theta_i\in\mathbb R/\mathbb Z`$, on a neighbourhood in $`T^*M`$, in which $`H=H(I_1,I_2)`$.

The frequency vector $`\omega=(\partial_{I_1}H,\partial_{I_2}H)`$ is not zero. After an integral change of basis $`\omega_1\ne0`$ near $`T`$. We solve $`H=\frac12`$ for $`I_1`$ and write $`I=I_2`$. This gives an open set $`\mathcal S\subset S^*M`$, diffeomorphic to $`\mathbb T^2\times J`$ with an open interval $`J`$, foliated by the invariant tori $`T_I`$, $`I\in J`$. On $`T_I`$ the flow is linear with velocity $`\omega(I)=\omega_1(I)(1,\varrho(I))`$, $`\varrho=\omega_2/\omega_1`$. The section $`\{\theta_1=0\}`$ is an annulus with coordinates $`(\theta,I)=(\theta_2,I_2)`$ and area form $`\pm d\theta\wedge dI`$. Its return map is

```math
R(\theta,I)=(\theta+\varrho(I),I). \tag{14}
```

There are three cases.

**Case (a): $`\varrho`$ is not constant on $`J`$.** Then $`\varrho`$ is continuous and not constant, so it takes a rational value $`p/q`$ (reduced) at some $`I_0\in J`$. The orbits on the torus $`T_{I_0}`$ are closed.

**Case (b): $`\varrho`$ is a rational constant.** All orbits in $`\mathcal S`$ are closed.

In both cases take one of these closed orbits. Its linearized return map is the restriction of $`DR^q`$ for the (prime) period $`q`$, which is 
```math
\begin{pmatrix}1&q\varrho'\\0&1\end{pmatrix}
```
 and has trace $`2`$, whatever the value of $`\varrho'`$ is. So Proposition 4 holds without perturbation.

**Case (c): $`\varrho`$ is an irrational constant.** This is the rest of the section. Write $`\varrho`$ for the constant too.

### 2.2 A function with non-affine torus means

For $`k\in C^\infty(M)`$ put $`m_k(I)=\int_{\mathbb T^2}\frac{k\circ\pi}{\omega_1(I)}\,d\theta_1d\theta_2`$ on $`T_I`$, where $`\pi:S^*M\to M`$.

**Lemma 5.** In case (c) there are $`k\in C^\infty(M)`$ and $`I_0\in J`$ with $`m_k'(I_0)\ne0`$ and $`m_k''(I_0)\neq0`$.

*Proof.* If $`m_k''\not\equiv0`$ for some $`k`$, then $`m_k''\ne0`$ on an open interval, and $`m_k'`$ is not zero at some point of it. So suppose that $`m_k`$ is affine on $`J`$ for every $`k`$. We derive a contradiction.

The Liouville measure on $`\mathcal S`$ is $`d\theta_1d\theta_2\,dI/|\omega_1(I)|`$ up to a constant factor. In the other description it is $`dA(x)\,d\vartheta`$, where $`dA`$ is the area of $`g`$ and $`\vartheta`$ is the angle on the circle $`S^*_xM`$. We may take $`\omega_1\gt 0`$. So for $`\phi\in C_c^\infty(J)`$ and $`k\in C^\infty(M)`$

```math
\int_J\phi(I)m_k(I)\,dI=\int_Mk(x)\int_{S^*_xM\cap\mathcal S}\phi(I(x,\vartheta))\,d\vartheta\,dA(x). \tag{15}
```

Since $`m_k`$ is affine, $`m_k(I)=n_0(k)+In_1(k)`$ with linear functionals $`n_0,n_1`$. The right side of (15) is bounded by $`C_\phi\|k\|_{L^1}`$. Choosing two functions $`\phi`$ for which the vectors $`(\int\phi,\int I\phi)`$ are independent, we see that $`n_0,n_1`$ are given by bounded functions $`n_0(x),n_1(x)`$. Hence for almost every $`x`$, and all $`\phi`$ from a countable dense set and then all $`\phi`$,

```math
\int_{S^*_xM\cap\mathcal S}\phi(I(x,\vartheta))\,d\vartheta=\int_J\phi(I)(n_0(x)+In_1(x))\,dI. \tag{16}
```

So for almost every $`x`$ the image of $`d\vartheta`$ under $`\vartheta\mapsto I(x,\vartheta)`$ has a bounded density.

Let $`V=\partial_\vartheta`$ be the vertical field and $`Z=\{z\in\mathcal S:\ VI(z)=0\}`$. If $`(x,\vartheta_0)\in Z`$, then $`|I(x,\vartheta)-I(x,\vartheta_0)|\le C|\vartheta-\vartheta_0|^2`$ near $`\vartheta_0`$. So intervals of length $`2Cr^2`$ around $`I(x,\vartheta_0)`$ have mass at least $`2r`$ for small $`r`$, and the density is not bounded. Therefore $`\pi(Z)`$ has measure zero in $`M`$.

*Claim 1: $`Z=\varnothing`$.* Let $`X_\perp=[V,X]`$. The fields $`X,X_\perp,V`$ form a frame of $`S^*M`$, and $`[X,V]=-X_\perp`$. Since $`XI=0`$ we have $`X(VI)=[X,V]I=-X_\perp I`$. At a point of $`Z`$ the derivatives $`XI`$ and $`VI`$ vanish and $`dI\ne0`$, so $`X_\perp I\neq0`$. Hence $`d(VI)(X)\ne0`$ on $`Z`$, and $`Z`$ is empty or a smooth surface, closed in $`\mathcal S`$ and transverse to $`X`$. Suppose $`Z\ne\varnothing`$. If $`\pi|_Z`$ had rank $`2`$ at a point, then $`\pi(Z)`$ would contain an open set, which is impossible. So the kernel of $`d\pi`$, spanned by $`V`$, is tangent to $`Z`$ at every point of $`Z`$. The integral curve of $`V`$ through a point of $`Z`$ then stays in $`Z`$ as long as it stays in $`\mathcal S`$. Along it $`VI=0`$, so $`I`$ is constant, and it stays in one compact torus $`T_I`$. So it never leaves $`\mathcal S`$. Hence $`Z`$ contains the whole fibre $`S^*_xM`$ of each $`x\in\pi(Z)`$, and $`I`$ is constant on this fibre. Write $`I(x)`$ for the value. Since $`Z`$ is a surface tangent to $`V`$ and a union of whole fibres, it contains $`\pi^{-1}(\kappa)`$ for a smooth embedded arc $`\kappa\subset M`$. Take $`x,x'\in\kappa`$ so close that a short geodesic joins them. Its unit covector at $`x`$ lies in $`S_x^*M\subset T_{I(x)}`$ and its unit covector at $`x'`$ lies in $`S^*_{x'}M\subset T_{I(x')}`$. Both are on one orbit, so $`I(x)=I(x')`$. Thus $`I`$ is constant on $`\pi^{-1}(\kappa)`$, and $`\pi^{-1}(\kappa)`$ is a two-dimensional subset of a single torus $`T_I`$, open in it. The field $`X`$ is tangent to $`T_I`$ and transverse to $`Z`$. This is a contradiction.

*Claim 2: $`Z=\varnothing`$ is also impossible.* Now $`VI\ne0`$ on $`\mathcal S`$. Each $`T_I`$ is transverse to the fibres, so $`\pi|_{T_I}`$ is an immersion of a compact surface in the connected surface $`M`$, hence a covering. Fix $`I_0\in J`$ and let $`\hat M`$ be the torus $`T_{I_0}`$ with the covering $`\pi_0=\pi|_{T_{I_0}}:\hat M\to M`$ and the metric $`\hat g=\pi_0^*g`$. For $`I`$ near $`I_0`$ and $`\hat x=(x,\vartheta_0)\in\hat M`$ there is a unique $`\vartheta`$ near $`\vartheta_0`$ with $`I(x,\vartheta)=I`$, since $`VI\neq0`$ and $`\hat M`$ is compact. It depends smoothly on $`(\hat x,I)`$. This lifts $`T_I`$ to the graph $`\hat T_I`$ of a one-form $`\eta_I`$ on $`\hat M`$ with $`|\eta_I|_{\hat g}=1`$. The map from $`\hat T_I`$ to $`T_I`$ is a local diffeomorphism close to the identity of $`T_{I_0}`$ in the coordinates $`(\theta,I)`$, so it is a diffeomorphism. The tori $`T_I`$ are Lagrangian, so $`\eta_I`$ is closed. For $`I\neq I'`$ the forms $`\eta_I`$ and $`\eta_{I'}`$ differ at every point.

Identify $`H_1(\hat M,\mathbb R)`$ with $`H_1(T_{I},\mathbb R)=\mathbb R^2`$ through these maps and the angle coordinates. For a geodesic $`x(t)`$ of $`\hat g`$ with covectors in $`\hat T_I`$, the flow on $`T_I`$ is linear with velocity $`\omega(I)`$. So for every closed one-form $`\eta`$ on $`\hat M`$

```math
\lim_{\tau\to\infty}\frac1\tau\int_0^\tau\eta(\dot x)\,dt=[\eta]\cdot\omega(I). \tag{17}
```

Let $`I\ne I'`$ be near $`I_0`$. On such a geodesic $`\eta_I(\dot x)=1`$, because $`\dot x`$ is the unit vector dual to $`\eta_I`$. Also $`\eta_{I'}(\dot x)\le1-\delta`$ for some $`\delta\gt 0`$, because $`\eta_{I'}`$ has norm one and differs from $`\eta_I`$ everywhere on the compact $`\hat M`$. By (17)

```math
[\eta_I]\cdot\omega(I)=1,\qquad[\eta_{I'}]\cdot\omega(I)\lt 1,\qquad[\eta_{I'}]\cdot\omega(I')=1,\qquad[\eta_I]\cdot\omega(I')\lt 1,
```

where the last two follow by exchanging $`I`$ and $`I'`$. In case (c) $`\omega(I')=\lambda\,\omega(I)`$ with $`\lambda=\omega_1(I')/\omega_1(I)\gt 0`$. So $`[\eta_{I'}]\cdot\omega(I)=1/\lambda\lt 1`$ and $`[\eta_I]\cdot\omega(I')=\lambda\lt 1`$. This is a contradiction. $`\square`$

*Remark.* Claim 2 uses only that the direction of $`\omega(I)`$ is constant.

### 2.3 The perturbation in case (c)

Take $`k`$ and $`I_0`$ from Lemma 5 and let $`g_\varepsilon=e^{2\varepsilon k}g`$. Then $`H_{g_\varepsilon}=e^{-2\varepsilon k}H_g`$, and $`\{H_{g_\varepsilon}=\frac12\}=\{H(I_1,I_2)=\frac12e^{2\varepsilon k}\}`$. Solving for $`I_1`$ we get $`I_1=-h_\varepsilon(\theta_1,\theta_2,I)`$ with

```math
h_\varepsilon=h_0(I)-\varepsilon\frac{k}{\omega_1}+O(\varepsilon^2),\qquad h_0'(I)=\varrho. \tag{18}
```

With $`\theta_1`$ as time, the flow of $`g_\varepsilon`$ on the energy level is the Hamiltonian flow of $`h_\varepsilon`$ in $`(\theta_2,I)`$. So the return map to $`\{\theta_1=0\}`$ is the time-one map $`P_\varepsilon`$ of $`h_\varepsilon`$. It is an exact area preserving map, defined on a slightly smaller annulus, and

```math
P_\varepsilon=R\circ(\mathrm{id}+\varepsilon X_{\hat k}+O(\varepsilon^2)),\qquad \hat k(\theta,I)=-\int_0^1\frac{k}{\omega_1}(t,\theta+t\varrho,I)\,dt,
```

with $`R(\theta,I)=(\theta+\varrho,I)`$. The mean of $`\hat k`$ over $`\theta`$ is $`-m_k(I)`$.

Let $`p/q`$ be reduced fractions tending to $`\varrho`$ with $`0\lt |q\varrho-p|\lt 1/q`$, and put $`\beta=q\varrho-p`$, $`\varepsilon=c\beta/q`$ with a constant $`c`$ chosen below. Let $`\tilde P_\varepsilon`$ be the lift of $`P_\varepsilon`$ to $`\theta\in\mathbb R`$ near the translation by $`\varrho`$, and $`F_q=\tilde P^q_\varepsilon-(p,0)`$. We have $`q|\varepsilon|=O(\beta)`$. Induction on $`j\le q`$ gives $`P^j_\varepsilon=R^j\circ(\mathrm{id}+\varepsilon\sum_{i\lt j}X_{\hat k\circ R^i}+O(\beta^2))`$ in every $`C^n`$, since the derivatives of $`R^i`$ are bounded. As $`\varrho`$ is irrational, $`\frac1q\sum_{i\lt q}\hat k\circ R^i\to-m_k`$ uniformly with all derivatives on compact sets of $`I`$. Hence

```math
F_q=\mathrm{id}+\beta\,(X_{K}+o(1)),\qquad K(I)=I-c\,m_k(I), \tag{19}
```

in every $`C^n`$ as $`q\to\infty`$ (with the sign convention in which $`X_I=\partial_\theta`$). Choose $`c=1/m_k'(I_0)`$. Then $`K'(I_0)=0`$ and $`K''(I_0)=-c\,m_k''(I_0)\neq0`$.

The map $`F_q`$ is exact and close to the identity. Write $`F_q(\theta,I)=(\bar\theta,\bar I)`$. There is a function $`\Phi_q(\theta,\bar I)`$, periodic in $`\theta`$, with

```math
\bar\theta-\theta=\beta\,\partial_{\bar I}\Phi_q,\qquad I-\bar I=\beta\,\partial_\theta\Phi_q,\qquad \Phi_q\to K\ \text{in every }C^n. \tag{20}
```

To see this let $`\bar Id\bar\theta-Id\theta=dS`$ with $`S`$ periodic, and $`u=\bar\theta-\theta`$, a periodic function. Then $`u\,d\bar I+(I-\bar I)d\theta=d(\bar Iu-S)`$, and $`\beta\Phi_q=\bar Iu-S`$. Fixed points of $`F_q`$ are the critical points of $`\Phi_q`$. At a fixed point let $`A=\beta\partial^2_\theta\Phi_q`$, $`B=\beta\partial_\theta\partial_{\bar I}\Phi_q`$, $`D=\beta\partial^2_{\bar I}\Phi_q`$. Differentiation of (20) gives $`d\bar I(1+B)=dI-A\,d\theta`$ and $`d\bar\theta=(1+B)d\theta+D\,d\bar I`$, so

```math
\operatorname{tr}DF_q=1+B+\frac{1-AD}{1+B}=2-\frac{AD-B^2}{1+B}. \tag{21}
```

Since $`K''(I_0)\ne0`$, for large $`q`$ and every $`\theta`$ there is a unique $`\iota(\theta)`$ near $`I_0`$ with $`\partial_{\bar I}\Phi_q(\theta,\iota(\theta))=0`$. The periodic function $`\theta\mapsto\Phi_q(\theta,\iota(\theta))`$ has a minimum and a maximum, and both give fixed points of $`F_q`$. Its second derivative at a critical point is $`(AD-B^2)/(\beta D)`$. At the minimum if $`K''(I_0)\gt 0`$, and at the maximum if $`K''(I_0)\lt 0`$, this quotient shows $`AD-B^2\ge0`$, since $`D/\beta`$ has the sign of $`K''(I_0)`$. There (21) gives $`\operatorname{tr}DF_q\le2`$, and the trace tends to $`2`$ as $`q\to\infty`$. So it is in $`[-2,2]`$.

This fixed point $`z`$ satisfies $`\tilde P_\varepsilon^qz=z+(p,0)`$. If $`\tilde P_\varepsilon^{q'}z=z+(p',0)`$ with $`0\lt q'\lt q`$, then $`p'/q'=p/q`$, which is impossible since $`p/q`$ is reduced. So $`q`$ is the prime period of $`z`$ under $`P_\varepsilon`$, and $`z`$ gives a prime closed geodesic of $`g_\varepsilon`$ that is not hyperbolic. As $`q\to\infty`$ we have $`\varepsilon\to0`$, so $`g_\varepsilon\to g`$ in $`C^\infty`$. This proves Proposition 4. $`\square`$

## 3. A homoclinic band near an elliptic closed geodesic

**Proposition 6.** Let $`g`$ have a closed geodesic that is not hyperbolic. Then arbitrarily $`C^{r_0}`$-small smooth perturbations of $`g`$ have a hyperbolic prime closed geodesic $`c_O`$ whose return map $`G`$ (on a small section, with fixed point $`O`$) has positive eigenvalues, and for which $`W^u(O)\cap W^s(O)`$ contains a smooth arc $`\mathcal L`$ that starts and ends at $`O`$ and is invariant under $`G`$, with no fixed point in its interior.

If a multiple of a prime closed geodesic is not hyperbolic, the prime one is not hyperbolic either. So by Lemma 2 we may assume that we have a prime closed geodesic $`c`$ with $`\nu_0`$ irrational and $`\nu_1\neq0`$.

### 3.1 A circle of almost periodic points

Use the section and the tube around a non-crossing point of $`c`$ from Section 1.2, with coordinates $`z=(x,p)`$. Let $`n`$ be a large integer, fixed later. There is a symplectic change of coordinates $`\Psi=\Psi_n`$, smooth near $`0`$, such that in the coordinates $`(\theta,I)`$ defined by $`\Psi^{-1}(z)=\sqrt{I/\pi}\,(\cos2\pi\theta,\sin2\pi\theta)`$, for which the area form is $`\pm d\theta\wedge dI`$,

```math
P(\theta,I)=(\theta+\nu(I),I)+\text{remainder},\qquad\nu(I)=\nu_0+\nu_1I+\dots\ \text{(a polynomial)}, \tag{22}
```

where the remainder is $`O(|z|^n)`$ in the coordinates $`\Psi^{-1}(z)`$, with derivatives of order $`j`$ of size $`O(|z|^{n-j})`$. We use it on the annulus $`\rho^2\le I\le2\rho^2`$.

*Convention.* From here to the end of Section 3, $`\rho\gt 0`$ is a small parameter. The letter $`C`$ and the symbol $`O`$ stand for constants that may depend on $`g`$, on $`r_0`$, on the number $`k`$ of derivatives considered, and on the integers $`n`$ and $`B`$ below. They never depend on $`\rho`$. All powers of $`\rho`$ are written out. They are collected in a table at the end of Section 3.4.

*The scale $`\rho`$.* Put $`\hat I=I/\rho^2`$. In the coordinates $`(\theta,\hat I)`$, $`1\le\hat I\le2`$, the remainder in (22) is $`O(\rho^{n-1})`$ in every $`C^k`$, and the twist map $`R_\nu(\theta,\hat I)=(\theta+\nu(\rho^2\hat I),\hat I)`$ has iterates $`R_\nu^j`$ that are bounded in every $`C^k`$ as long as $`j\rho^2\le C`$, because $`\partial_{\hat I}^i\nu(\rho^2\hat I)=O(\rho^{2i})`$.

The values of $`\nu`$ on $`I\in(1.2\rho^2,1.8\rho^2)`$ fill an interval of length at least $`c_0\rho^2`$. So there is a reduced fraction $`p/q`$ with $`q\le C\rho^{-2}`$ and $`I_*\in(1.2\rho^2,1.8\rho^2)`$ with $`\nu(I_*)=p/q`$. Since $`\nu_0`$ is irrational and $`p/q\to\nu_0`$, $`q\to\infty`$ as $`\rho\to0`$. Let $`\mathcal C`$ be the circle $`I=I_*`$ and write $`x(\theta)`$ for its $`x`$-coordinate. Then $`x(\theta)=\rho\,\xi(\theta)+O(\rho^2)`$ with derivatives, where $`\xi`$ is a nonzero trigonometric function of the form $`A_1\cos2\pi\theta+A_2\sin2\pi\theta`$ with $`A_1^2+A_2^2`$ bounded from below. So $`x(\theta)`$ has one maximum and one minimum and two monotone branches.

**Lemma 7.** There is $`c_1\gt 0`$ such that for small $`\rho`$ one can choose $`\theta_0`$ with $`|x'(\theta_0)|\ge c_1\rho`$ and $`|x(\theta_0)-x(\theta_0+j/q)|\ge c_1\rho/q`$ for $`1\le j\lt q`$.

*Proof.* Let $`\theta_0`$ vary in an interval $`\Theta`$ of length $`1/q`$ in the middle of one monotone branch, where $`|x'|\geq c\rho`$. If $`\theta_0+j/q`$ is on the same branch, monotonicity and the lower bound for $`|x'|`$ near $`\theta_0`$ give the estimate. For the other branch let $`\theta'(\theta_0)`$ be the point on it with $`x(\theta')=x(\theta_0)`$. As $`\theta_0`$ increases, $`\theta'`$ decreases. So the function $`\theta'(\theta_0)-\theta_0`$ is continuous and changes by at least $`1/q`$ when $`\theta_0`$ runs through $`\Theta`$. Hence there is $`\theta_0\in\Theta`$ where it equals $`1/(2q)`$ modulo $`1/q`$. Then all points $`\theta_0+j/q`$ have distance at least $`1/(2q)`$ from $`\theta'`$, and $`|x'|\ge c\rho`$ near $`\theta'`$ gives the estimate. $`\square`$

Rotate the angle so that $`\theta_0=0`$, and let $`z_j`$ be the point of $`\mathcal C`$ with $`\theta=jp/q`$.

### 3.2 Scaled coordinates

Near $`z_0`$ the circle $`\mathcal C`$ is a graph $`p=p_*(x)`$. Since $`x(\theta)=\rho(\xi(\theta)+O(\rho))`$ and $`|x'(\theta)|\ge c\rho`$ near $`\theta=0`$, the graph is bounded in every $`C^k`$ in the variables $`x/\rho`$, $`p/\rho`$. Let $`u`$ be the solution of $`|du|_g=1`$ with $`\partial_xu=p_*`$ on the curve $`s=0`$, and let $`\theta`$ be constant along its gradient lines and equal to the angle of the circle point from which the line starts.

Divide the old tube coordinates, centred at the base point of $`z_0`$, by $`\rho`$. In the divided coordinates the metric $`\rho^{-2}g`$ is bounded in every $`C^k`$, and $`u/\rho`$ solves the eikonal equation for it with initial slope $`p_*=O(\rho)`$ in every $`C^k`$. So on a disc of radius $`c`$ in the divided coordinates the functions $`(u-u(z_0))/\rho`$ and $`\theta`$ form a coordinate system that is bounded in every $`C^k`$ together with its inverse. We denote the new tube coordinates by $`(s,\theta)`$ with $`s=u-u(z_0)`$ and use them for $`|s|\le\rho^3`$. In (1) we have

```math
f(s,\theta)=\rho\,\hat f(s/\rho,\theta),\qquad \hat f,\ 1/\hat f\ \text{bounded in every }C^k. \tag{22a}
```

A derivative on $`M`$ costs a factor $`C\rho^{-1}`$ for a function of $`(s/\rho,\theta)`$.

Let $`y`$ be the momentum dual to $`\theta`$, and $`\hat y=y/\rho^2`$. On the section $`\{s=0\}`$ of the new tube we have coordinates $`(\theta,y)`$. The passage from the old section to the new one along orbits is symplectic and maps $`\mathcal C`$ to $`\{y=0\}`$ with the same $`\theta`$. In the coordinates $`(\theta,\hat I)`$ and $`(\theta,\hat y)`$ it is bounded in every $`C^k`$ together with its inverse. So

```math
I-I_*=\pm y\,(1+O(\rho^{-2}y)),\qquad \theta_{\rm old}=\theta_{\rm new}+O(\rho^{-2}y), \tag{22b}
```

where $`O(\rho^{-2}y)`$ stands for $`\hat y`$ times a function of $`(\theta,\hat y)`$ that is bounded in every $`C^k`$. We choose the orientation of $`\theta`$ so that the sign is $`+`$.

Fix a large number $`B`$ and put

```math
w=\rho^6,\qquad\sigma=\rho^B,\qquad\theta=w\mathsf x,\qquad y=\sigma\mathsf y,\qquad t=q|\nu'(I_*)|\,\sigma/w. \tag{23}
```

We take $`B\ge10`$ and work with $`|\mathsf x|,|\mathsf y|\le 10`$. Since $`1\le q\le C\rho^{-2}`$ and $`|\nu'(I_*)|`$ lies between two positive constants,

```math
c\,\rho^{B-6}\le t\le C\rho^{B-8}. \tag{23a}
```

*Separation.* By Lemma 7 the orbits of the points $`z_j`$, $`0\lt j\lt q`$, start at a distance at least $`c\rho/q\ge c\rho^3`$ in $`x`$ from $`z_0`$, and all slopes are $`O(\rho)`$. For $`|s|\le\rho^4`$ they move by $`O(\rho^5)`$ in $`x`$. So they stay at distance at least $`c\rho^3/2`$ from the geodesic of $`z_0`$. The box $`|\mathsf x|,|\mathsf y|\le10`$ has size $`O(\rho^6)+O(\rho^{B-2})=O(\rho^6)`$ in the coordinates $`(\theta,\hat y)`$. The iterates $`P^j`$, $`0\le j\le q`$, are bounded in $`C^1`$ in the coordinates $`(\theta,\hat I)`$, because $`q\rho^2\le C`$. So $`P^j`$ maps the box into an $`O(\rho^6)`$ neighbourhood of $`z_j`$ in $`(\theta,\hat I)`$, which is an $`O(\rho^7)`$ neighbourhood in $`(x,p)`$. So the tube

```math
\mathcal T=\{|s|\le\rho^4,\ |\mathsf x|\le 10\}
```

is crossed by these orbits only once in $`q`$ turns, near $`z_0`$. We change the metric only in $`\mathcal T`$.

*Derivatives in $`\mathcal T`$.* Let $`v`$ be a function of $`(s/\rho^4,\mathsf x)`$ with support in $`\mathcal T`$. Since $`\mathsf x=\theta\rho^{-6}`$, (22a) gives

```math
|v|_{C^j(M)}\le C\rho^{-7j}\,|v|_{C^j},\qquad\text{with the norm on the right taken in }(s/\rho^4,\mathsf x). \tag{23b}
```

*Drift in $`\mathcal T`$.* In the coordinates $`(\mathsf x,\mathsf y)`$ the symplectic form is $`w\sigma\,d\mathsf x\wedge d\mathsf y`$. So the flow (2) has the Hamiltonian $`K_0/(w\sigma)=\text{const}+\frac{\sigma}{2wf^2}\mathsf y^2(1+O(\sigma^2f^{-2}))`$. Its coefficient is $`O(\rho^{B-8})`$ by (22a), with all derivatives in $`(\mathsf x,\mathsf y)`$. Hence

```math
\varphi^{0,s}=\mathrm{id}+O(\rho^{B-4})\quad\text{in every }C^k\text{ in }(\mathsf x,\mathsf y),\qquad|s|\le\rho^4. \tag{23c}
```

Let $`G_0`$ be the map $`P^q`$ in the coordinates $`(\mathsf x,\mathsf y)`$ on the section of $`\mathcal T`$. Write $`P=R_\nu\circ(\mathrm{id}+\varrho_n)`$ with $`\varrho_n=O(\rho^{n-1})`$ in $`C^k`$ in $`(\theta,\hat I)`$. Then $`P^q=R_\nu^q\circ\prod_j R_\nu^{-j}(\mathrm{id}+\varrho_n)R_\nu^{j}`$, a product of $`q`$ factors $`\mathrm{id}+O(\rho^{n-1})`$. So $`P^q=R_\nu^q\circ(\mathrm{id}+O(\rho^{n-3}))`$. Up to the integer translation by $`p`$, $`R_\nu^q`$ is the time-one map of the Hamiltonian $`\int_{I_*}^I(q\nu-p)=\frac12q\nu'(I_*)(I-I_*)^2+O(q|I-I_*|^3)`$. Insert (22b) and $`y=\sigma\mathsf y`$, and divide by $`w\sigma`$. The quadratic term becomes $`\pm\frac12t\mathsf y^2(1+O(\rho^{-2}\sigma))`$ and the cubic one becomes $`O(t\sigma)`$. In the passage from $`(\theta,\hat y)`$ to $`(\mathsf x,\mathsf y)`$ the remainder $`O(\rho^{n-3})`$ is multiplied by $`\rho^{-6}`$ in the first component and by $`\rho^2/\sigma=\rho^{2-B}`$ in the second. So

```math
G_0=\text{time-one map of }\pm t\big(\tfrac12\mathsf y^2+O(\rho^{B-2})\big)\ +O(\rho^{n-B-9})\quad\text{in every }C^k, \tag{24}
```

where $`\pm`$ is the sign of $`\nu'(I_*)`$. Choose a smooth function $`\mathsf V`$ with support in $`(-3,3)`$ and $`|\mathsf V|\le1`$, with $`\mathsf V(\mathsf x)=-\mathsf x^2/2`$ near $`0`$, $`\mathsf V\lt 0`$ on $`(0,1)`$, $`\mathsf V(1)=0`$, $`\mathsf V'(1)\gt 0`$. Change the metric to $`e^{2a}g`$ with

```math
a=\mp\,q|\nu'(I_*)|\,\sigma^2\,b(s)\,\mathsf V(\theta/w),\qquad b\ge0,\ \operatorname{supp}b\subset(-\rho^4,-\rho^4/2),\ \textstyle\int b=1,\ |b^{(j)}|\le C\rho^{-4-4j}. \tag{25}
```

Here $`q|\nu'|\sigma^2=tw\sigma`$. As in the proof of Lemma 1, $`\hat K-K_0=-a(1+O(|a|+p_\theta^2f^{-2}))`$ with $`|a|\le C\rho^{2B-6}`$ and $`p_\theta^2f^{-2}=O(\rho^{2B-2})`$. With (23c) this gives the Hamiltonian $`\delta K/(w\sigma)=\pm t\,b(s)(\mathsf V(\mathsf x)+O(\rho^{B-4}))`$ for the box map $`\mathcal K_1`$ in the coordinates $`(\mathsf x,\mathsf y)`$. By (23a) we have $`\rho^{B-4}\le C\rho^2t`$ and $`\rho^{B-2}\le C\rho^4t`$. Take $`n=4B`$. Then $`\rho^{n-B-9}\le\rho^{2B-12}\le Ct^2`$. So the return map $`G_1=\mathcal K_1G_0`$ satisfies, in every $`C^k`$ on the box,

```math
G_1=\mathrm{id}\pm tX_h+O(t^2),\qquad h=\tfrac12\mathsf y^2+\mathsf V(\mathsf x). \tag{26}
```

By (25) and (23b) the size of the kick is

```math
|a|_{C^{j}(M)}\le C\,\rho^{-2}\rho^{2B}\rho^{-4}\rho^{-7j}=C\rho^{2B-6-7j}. \tag{26a}
```

### 3.3 The two branches are almost equal

Consider the sign $`+`$. The reflection $`\mathsf y\mapsto-\mathsf y`$ turns $`-X_h`$ into $`X_h`$, and Section 1.4 and Lemma 3 are symmetric under $`y\mapsto-y`$. So the other sign is treated in the same way. The field $`X_h`$ has a saddle at $`0`$ with eigenvalues $`\pm1`$ and a homoclinic loop $`\ell=\{h=0,\ 0\lt \mathsf x\le1\}`$, with an upper branch $`\mathsf y=\sqrt{-2\mathsf V}`$ on which $`\mathsf x`$ increases and a lower branch on which $`\mathsf x`$ decreases. By (26) and the implicit function theorem $`G_1`$ has a unique fixed point $`O`$ near $`0`$, at distance $`O(t)`$, with eigenvalues $`1\pm t+O(t^2)`$. They are positive and $`O`$ is hyperbolic.

Let $`m=\lfloor1/t\rfloor`$. By (26) and Gronwall's inequality for the map and its derivatives, $`G_1^m=\Phi^{mt}+O(t)`$ in $`C^k`$, where $`\Phi`$ is the flow of $`X_h`$ and $`mt\in[\frac12,1]`$. The maps $`\Phi^{\tau}`$, $`\tau\in[\frac12,1]`$, form a compact family of maps with a hyperbolic fixed point. Local invariant manifolds depend smoothly on parameters, with one derivative less. Applied to the families $`\Phi^{mt}+\lambda(G_1^m-\Phi^{mt})/|G^m_1-\Phi^{mt}|_{C^{k+1}}`$ with the parameter $`\lambda`$ near $`0`$, this shows that the local manifolds of $`G_1^m`$ at $`O`$ are $`O(t)`$-close in $`C^{k}`$ to those of $`\Phi^{mt}`$. They are also the local manifolds of $`G_1`$, since $`G_1`$ and $`G_1^m`$ commute and the local manifolds are unique. A bounded number of iterates of $`G_1^{\pm m}`$ extends them. So we get the following.

- Over $`\mathsf x\in[0.2,0.8]`$ there are an arc of $`W^u(O)`$ and an arc of $`W^s(O)`$ near the upper branch. They are graphs of $`U'`$ and $`V'`$ with $`|U-V|_{C^k}\le Ct`$ after the normalization $`U(\frac12)=V(\frac12)`$.
- The arc of $`W^s(O)`$ from there to $`O`$ follows the loop. It crosses the strip $`0.2\le\mathsf x\le0.8`$ once more, near the lower branch, as a graph of $`V_2'`$. The distance $`U'-V_2'`$ is bounded from below by a constant.
- The arc of $`W^u(O)`$ from $`O`$ to the upper crossing does not meet the strip $`0.2\le\mathsf x\le 0.8`$ before.

### 3.4 The exact join

We apply Section 1.4 with $`F=G_1`$, $`P=Q=O`$, $`I=[0.3,0.7]`$, $`[c_1,c_2]=[0.4,0.5]`$. The equality of actions is trivial since $`P=Q`$. We get $`W=U+\zeta(V-U)`$ and $`A`$ from (12), and $`A=W`$ outside $`[0.4,0.6]`$.

*Estimate of $`A-W`$.* For $`\tau\in[0,1]`$ let $`W_\tau=U+\tau D`$ with $`D=\zeta(V-U)`$, and let $`A_\tau`$ be given by (12) for $`W_\tau`$. Since $`A_\tau'`$ is the momentum of the image curve, the derivative of $`A_\tau(\bar x)`$ in $`\tau`$ at fixed $`\bar x`$ is $`D(x_\tau(\bar x))`$, where $`x_\tau(\bar x)`$ is the position of the preimage. In detail, $`dS_F=\bar y\,d\bar x-y\,dx`$ gives $`\partial_\tau(A_\tau(\bar x(x,\tau)))=D(x)+\bar y\,\partial_\tau\bar x`$, and the last term equals $`A_\tau'\partial_\tau\bar x`$. For $`\tau=0`$ we have $`A_0=U=W_0`$. So

```math
(A-W)(\bar x)=\int_0^1\big(D(x_\tau(\bar x))-D(\bar x)\big)d\tau,\qquad |A-W|_{C^k}\le Ct\,|D|_{C^{k+1}}\le Ct^2, \tag{27}
```

because $`x_\tau(\bar x)-\bar x=O(t)`$ with derivatives by (26).

Apply Lemma 3 in the part $`|s|\leq\rho^4/2`$ of the tube $`\mathcal T`$, where the metric is still $`g`$, with the functions $`A,W`$ and $`W_2=V_2`$. In the coordinates $`(\theta,y)`$ the potentials are $`w\sigma A(\theta/w)`$ and so on. We repeat the size estimate of Section 1.3 with the powers of $`\rho`$. Put $`\hat s=s/\rho^4`$ and $`u=s+w\sigma\bar u(\hat s,\mathsf x)`$. Then $`|du|_g=1`$ reads

```math
\bar u_{\hat s}=-\tfrac12\big(w\sigma\rho^{-4}\,\bar u_{\hat s}^2+\rho^4\tfrac{\sigma}{wf^2}\,\bar u_{\mathsf x}^2\big),
```

with coefficients $`O(\rho^{B+2})`$ and $`O(\rho^{B-4})`$. So $`\bar u_A,\bar u_W,\bar u_{V_2}`$ are bounded in every $`C^k`$ in $`(\hat s,\mathsf x)`$, and $`|\bar u_W-\bar u_A|_{C^k}\le C|W-A|_{C^{k+1}}\le Ct^2`$. With $`\bar w=\bar u_A+\vartheta(\bar u_W-\bar u_A)`$, $`\vartheta=\vartheta(\hat s)`$, we get

```math
\eta=-2w\sigma\rho^{-4}\,\bar w_{\hat s}-(w\sigma\rho^{-4})^2\bar w_{\hat s}^2-\sigma^2f^{-2}\bar w_{\mathsf x}^2 .
```

This vanishes when $`\bar u_W=\bar u_A`$, and the coefficients are $`O(\rho^{B+2})`$, $`O(\rho^{2B+4})`$, $`O(\rho^{2B-2})`$. So $`\eta=O(\rho^{B+2}t^2)`$ in every $`C^k`$ in $`(\hat s,\mathsf x)`$. In (6) we have $`r_2=O(\sigma)`$ and $`w_\theta-r_2w_s=\sigma(W'-V_2'+o(1))`$ (in (6) the letter $`w`$ is the function with $`|dw|_{\hat g}=1`$, not the length $`\rho^6`$). So the entries of $`E`$ are $`E^{s\theta}=O(\sigma^{-1})`$ and $`E^{ss}=O(1)`$. The field $`\partial_\theta`$ has length $`f=O(\rho)`$. So in the divided coordinates, in which lengths are compared with those of $`g`$, $`\eta E`$ has size $`O(\rho^{B+2}t^2(\rho\sigma^{-1}+1))=O(\rho^3t^2)`$. By (23b) and (23a)

```math
|\hat g-g|_{C^{j}(M)}\le C\rho^{3-7j}t^2\le C\rho^{2B-13-7j}. \tag{28}
```

On the energy level $`E(p_s,y)=O(1)`$ for $`y=\sigma\mathsf y`$, $`|\mathsf y|\le10`$. So the Hamiltonian of the box map $`\mathcal K_2`$ of this second change is $`\delta K/(w\sigma)=O(\eta/(w\sigma))=O(\rho^{-4}t^2)`$, and it acts for a time at most $`\rho^4`$. So $`\mathcal K_2=\mathrm{id}+O(t^2)`$ in every $`C^k`$ in the coordinates $`(\mathsf x,\mathsf y)`$. The advance of $`G_1`$ along the curve over the strip is at least $`ct`$. So for small $`\rho`$ the curve $`\mathcal L`$ of Section 1.4 contains no fixed points of $`G=\mathcal K_2G_1`$ other than $`O`$, and $`\mathcal L\subset W^u_G(O)\cap W^s_G(O)`$. Near $`O`$ nothing was changed.

*Order of choices.* First $`B=4r_0+10`$, then $`n=4B`$, then $`\rho\to0`$. By (26a) and (28) with $`j=r_0`$ the two changes of the metric are at most $`C\rho^{r_0+14}`$ and $`C\rho^{r_0+7}`$ in $`C^{r_0}(M)`$. So the total change tends to zero.

*Table of the powers used in this section.* All entries are upper bounds up to a constant that does not depend on $`\rho`$, except where "at least" is written.

| quantity | bound | reason |
|---|---|---|
| $`q`$ | $`\rho^{-2}`$ | $`\nu`$ covers an interval of length $`c_0\rho^2`$ |
| $`f`$, $`1/f`$ | $`\rho`$, $`\rho^{-1}`$ | (22a) |
| $`w`$, $`\sigma`$ | $`\rho^6`$, $`\rho^B`$ | (23) |
| $`t`$ | $`\rho^{B-8}`$, and at least $`c\rho^{B-6}`$ | (23a) |
| distance of the other $`q-1`$ passages from the tube axis | at least $`c\rho^3`$ | Lemma 7 |
| width of the tube $`\mathcal T`$, movement of the other passages in it | $`\rho^7`$, $`\rho^5`$ | Section 3.2 |
| one derivative on $`M`$ of a function of $`(s/\rho^4,\mathsf x)`$ | $`\rho^{-7}`$ | (23b) |
| drift $`\varphi^{0,s}-\mathrm{id}`$ | $`\rho^{B-4}\le C\rho^2t`$ | (23c) |
| error in the Hamiltonian of $`G_0`$, divided by $`t`$ | $`\rho^{B-2}\le C\rho^4t`$ | (24) |
| normal form remainder in $`G_0`$ | $`\rho^{n-B-9}\le Ct^2`$ for $`n=4B`$ | (24) |
| $`G_1-(\mathrm{id}\pm tX_h)`$ | $`t^2`$ | (26) |
| $`U-V`$, $`A-W`$, $`\mathcal K_2-\mathrm{id}`$ | $`t`$, $`t^2`$, $`t^2`$ | Sections 3.3, 3.4 |
| kick in $`C^{r_0}(M)`$ | $`\rho^{2B-6-7r_0}=\rho^{r_0+14}`$ | (26a) |
| exact join in $`C^{r_0}(M)`$ | $`\rho^{2B-13-7r_0}=\rho^{r_0+7}`$ | (28) |

The point $`O`$ has period exactly $`q`$ for the return map of the perturbed metric near $`c`$ because its iterates are close to the different points $`z_j`$. So it defines a prime closed geodesic $`c_O`$. This proves Proposition 6. $`\square`$

## 4. Long returns along the band

From now on $`g_1`$ is the metric given by Proposition 6, with $`c_O`$, $`O`$, $`G`$ and $`\mathcal L`$. It is fixed. Let $`\lambda\in(0,1)`$ be the contracting eigenvalue of $`G`$ at $`O`$.

### 4.1 An isolated tube on the band

Take a point $`z_*`$ in the interior of $`\mathcal L`$, let $`\gamma_*`$ be its geodesic, $`\gamma_*(s)`$, $`s\in\mathbb R`$, and let $`\Gamma\subset\mathcal L`$ be a short arc around $`z_*`$. The geodesics starting on $`\Gamma`$ converge to $`c_O`$ in both time directions, uniformly.

There is a time $`s_*`$ such that (1) $`\gamma_*(s_*)`$ is not on $`c_O`$ and $`\gamma_*(s_*)\ne\gamma_*(s)`$ for $`s\neq s_*`$, and (2) the variation of $`\gamma_*`$ through the geodesics of $`\Gamma`$ has nonzero normal component at $`s_*`$. In fact, each of these conditions fails only for countably many times. Two pieces of geodesic that meet at a point either cross transversally there or coincide as sets near it. If $`\gamma_*`$ and $`c_O`$ coincided on a piece, $`\gamma_*`$ would be periodic up to orientation, which is impossible since $`z_*`$ is not periodic (orientation reversal maps closed orbits to closed orbits). If $`\gamma_*(s)`$ and $`\gamma_*(s')`$, $`s\ne s'`$, lie on a common piece with the same direction, then $`\gamma_*`$ is periodic, which is impossible. If they have opposite directions, then $`\gamma_*(s+r)=\gamma_*(s'-r)`$ for all $`r`$, and $`r=(s'-s)/2`$ gives $`\dot\gamma_*=-\dot\gamma_*`$ at one point, which is impossible. So the pairs $`(s,s')`$ of crossing times are isolated in $`\{s\neq s'\}`$, hence countable. The same holds for crossings with $`c_O`$. The normal component of the variation is a nonzero Jacobi field, because $`\Gamma`$ is transverse to the flow, and its zeros are isolated.

Because of (2), near $`\gamma_*(s_*)`$ the orbits of $`\Gamma`$ form a Lagrangian graph $`du`$ with $`|du|_{g_1}=1`$. We take tube coordinates (1) for this $`u`$, with $`s=0`$ at $`\gamma_*(s_*)`$, $`|s|\le s_1`$, and a label $`x`$ in an open interval $`J`$. On the section $`\Sigma=\{s=0\}`$ with coordinates $`(x,y)`$, $`y`$ the momentum dual to $`x`$, the band is

```math
\{y=0\},\qquad x\in J .
```

By (1), by the uniform convergence to $`c_O`$ and by compactness, after shrinking $`\Gamma`$, $`J`$ and $`s_1`$ we have the following. The tube $`\mathcal T=\{|s|\le s_1,x\in J\}`$ and a neighbourhood $`\mathcal N`$ of it in $`M`$ are disjoint from $`c_O`$, and the orbit of each point $`(x,0)`$ meets $`\mathcal N`$ only in the one piece that passes $`(x,0)`$. All later changes of the metric are made in $`\mathcal T`$.

### 4.2 Coordinates at the saddle

**Lemma 8.** There are area preserving coordinates $`(\xi,\eta)`$ near $`O`$ in which

```math
G(\xi,\eta)=\big(\lambda\xi(1+\xi\eta f_1(\xi,\eta)),\ \lambda^{-1}\eta(1+\xi\eta f_2(\xi,\eta))\big) \tag{29}
```

with smooth $`f_1,f_2`$.

*Proof.* (This argument is also in arXiv 2612.45986, Section 4.) The local manifolds $`W^s(O)`$, $`W^u(O)`$ are smooth curves. The restriction of $`G`$ to $`W^s`$ is a smooth contraction of an interval with derivative $`\lambda`$ at the fixed point. By the one-dimensional linearization theorem of Sternberg it is $`\xi\mapsto\lambda\xi`$ in a smooth parameter $`\xi`$. In the same way $`G`$ is $`\eta\mapsto\lambda^{-1}\eta`$ on $`W^u`$ in a parameter $`\eta`$. Take a chart in which $`W^s`$ and $`W^u`$ are the axes with these parameters and the area density is $`d(\xi,\eta)`$ with $`d(0,0)=1`$ (scale $`\xi`$). Replace $`\xi`$ by $`\xi\,d(0,\eta)`$. This fixes both axes pointwise, since $`d(0,0)=1`$ and since on the $`\xi`$-axis the factor is $`1`$. The new density $`\tilde d`$ is $`1`$ on the $`\eta`$-axis. Replace then $`\eta`$ by $`\int_0^\eta\tilde d(\xi,r)dr`$. The density becomes $`1`$, and the axes are again fixed pointwise. So $`G`$ preserves $`d\xi\wedge d\eta`$, maps each axis to itself and is linear on each axis. On the $`\xi`$-axis $`DG`$ is triangular with first entry $`\lambda`$, and since its determinant is $`1`$, the second diagonal entry is $`\lambda^{-1}`$. So $`G_2-\lambda^{-1}\eta`$ vanishes together with its $`\eta`$-derivative on $`\{\eta=0\}`$, and it vanishes on $`\{\xi=0\}`$. Hence it is $`\xi\eta^2`$ times a smooth function. The first component is treated in the same way. $`\square`$

Following the orbits of $`\mathcal L`$ forward from $`\Sigma`$ for many turns we reach the chart near the $`\xi`$-axis. This gives a local area preserving map $`\mathcal E`$ from a neighbourhood of $`\{y=0\}\subset\Sigma`$ to the chart. Following them backward we get $`\mathcal B`$. Here orientations are chosen so that both preserve the orientation with respect to $`dx\wedge dy`$ and $`d\xi\wedge d\eta`$. Then

```math
\mathcal E(x,0)=(a(x),0),\qquad\mathcal B(x,0)=(0,b(x)), \tag{30}
```

with smooth $`a,b`$, $`a'b'\ne0`$, $`a,b\neq0`$. By taking more turns we can make $`|a|,|b|`$ as small as we like, after shrinking $`J`$ to a fixed compact subinterval. By area preservation

```math
D\mathcal E(x,0)=\begin{pmatrix}a'&*\\0&1/a'\end{pmatrix},\qquad D\mathcal B(x,0)=\begin{pmatrix}0&-1/b'\\b'&*\end{pmatrix}. \tag{31}
```

### 4.3 The limit of the return maps

For $`N\ge1`$ consider the orbits that start near $`(x,0)\in\Sigma`$, follow $`\mathcal L`$ into the chart by $`\mathcal E`$, make $`N`$ iterates of $`G`$ there, and come back to $`\Sigma`$ by $`\mathcal B^{-1}`$. This defines the partial return map $`T_N=\mathcal B^{-1}G^N\mathcal E`$. Let

```math
y=\lambda^NY .
```

**Lemma 9.** In the coordinates $`(x,Y)`$ the maps $`T_N`$ converge, in $`C^k`$ on compact subsets of the domain of the limit and for every $`k`$, with error $`O(N\lambda^N)`$, to the map $`T`$ defined by

```math
T(x,Y)=(\bar x,\bar Y):\qquad Y=a'(x)\,b(\bar x),\qquad \bar Y=-a(x)\,b'(\bar x), \tag{32}
```

with domain $`\{(x,Y):x\in J,\ Y/a'(x)\in b(J)\}`$. For large $`N`$ the orbits involved do not meet the tube $`\mathcal T`$ between the two passages at $`\Sigma`$.

*Proof.* Put $`\kappa=\lambda^N`$. By (30), (31)

```math
\mathcal E(x,\kappa Y)=\big(a(x)+O(\kappa),\ \kappa(Y/a'(x)+O(\kappa))\big),\qquad \mathcal B(\bar x,\kappa\bar Y)=\big(\kappa(-\bar Y/b'(\bar x)+O(\kappa)),\ b(\bar x)+O(\kappa)\big) \tag{33}
```

with all derivatives in $`(x,Y)`$ and $`(\bar x,\bar Y)`$. For an orbit $`(\xi_i,\eta_i)`$, $`0\le i\le N`$, of $`G`$ in the chart put $`\alpha_i=\lambda^{-i}\xi_i`$ and $`\beta_i=\lambda^{i-N}\eta_i`$. Then $`\xi_i\eta_i=\kappa\alpha_i\beta_i`$, and by (29)

```math
\alpha_{i+1}=\alpha_i(1+\kappa\alpha_i\beta_if_1),\qquad\beta_{i+1}=\beta_i(1+\kappa\alpha_i\beta_if_2),
```

where $`f_1,f_2`$ are evaluated at $`(\lambda^i\alpha_i,\lambda^{N-i}\beta_i)`$. So each step is $`\mathrm{id}+O(\kappa)`$ in every $`C^k`$ on a fixed box in the $`(\alpha,\beta)`$-plane. The composition of $`N`$ such steps is $`\mathrm{id}+O(N\kappa)`$ in $`C^k`$ on a smaller box. We choose the number of outer turns so that $`(a(x),b(\bar x))`$ is in the smaller box. The matching condition $`\mathcal B(\bar x,\kappa\bar Y)=G^N\mathcal E(x,\kappa Y)`$ becomes, after division of the first component by $`\kappa`$ and of the second component of $`\mathcal E`$ by $`\kappa`$,

```math
\big(-\bar Y/b'(\bar x),\,b(\bar x)\big)+O(\kappa)=(\mathrm{id}+O(N\kappa))\big(a(x)+O(\kappa),\,Y/a'(x)+O(\kappa)\big).
```

The map $`(\bar x,\bar Y)\mapsto(-\bar Y/b',b(\bar x))`$ is a diffeomorphism of $`J\times\mathbb R`$ onto its image. So the equation can be solved by the implicit function theorem, and the solution is $`T+O(N\kappa)`$. The intermediate pieces of the orbits are uniformly close to the orbits of the points of $`\mathcal L`$ over $`J`$ outside the passage at $`\Sigma`$, or to $`c_O`$. By Section 4.1 they avoid $`\mathcal N\supset\mathcal T`$ for large $`N`$. $`\square`$

In the coordinates $`(u,v)`$, $`u=a(x)`$, $`v=Y/a'(x)`$, with $`du\wedge dv=dx\wedge dY`$, and with the diffeomorphism $`\varsigma=a\circ b^{-1}:b(J)\to a(J)`$, (32) reads

```math
T(u,v)=\Big(\varsigma(v),\,-\frac{u}{\varsigma'(v)}\Big),\qquad u\in a(J),\ v\in b(J). \tag{34}
```

In fact $`\bar u=a(\bar x)=\varsigma(v)`$, and $`\bar v=\bar Y/a'(\bar x)=-u\,b'(\bar x)/a'(\bar x)=-u/\varsigma'(v)`$.

### 4.4 Adding kicks

Let $`h\in C_c^\infty(J)`$ and let $`g_{N,h}=e^{2a_N}g_1`$ with $`a_N=\lambda^Nb_0(s)h(x)`$, $`b_0\in C_c^\infty(-s_1,-s_1/2)`$, $`\int b_0=1`$. By Lemma 1 the box map in the coordinates $`(x,Y)`$ is $`S_{h'}+O(\lambda^N)`$ with $`S_{h'}(x,Y)=(x,Y+h'(x))`$. In the coordinates $`(u,v)`$ this is $`(u,v+\hat h'(u))`$ with $`\hat h(a(x))=h(x)`$. So $`\hat h`$ is an arbitrary function in $`C_c^\infty(a(J))`$. For fixed $`h`$ we have $`g_{N,h}\to g_1`$ in $`C^\infty(M)`$ as $`N\to\infty`$, and the partial return maps of $`g_{N,h}`$, read off just after the tube, converge to $`S_{\hat h'}\circ T`$ in every $`C^k`$ on compact subsets of the domain.

## 5. The island in the limit system

### 5.1 Windows

Fix $`u_*\in a(J)`$ and put $`v_*=\varsigma^{-1}(u_*)`$, $`r_*=\varsigma'(v_*)\ne0`$. For $`r\neq0`$ let

```math
D_r(X,Y)=(rY,-X/r).
```

Let $`m\ge1`$, let $`u_1,\dots,u_m`$ be distinct points of $`a(J)`$, $`u_{m+1}=u_1`$, $`u_0=u_m`$, and let $`v_i=\varsigma^{-1}(u_{i+1})`$, $`r_i=\varsigma'(v_i)`$. Let $`\psi_1,\dots,\psi_m`$ be smooth functions. For small $`\delta\gt 0`$ choose $`\hat h\in C_c^\infty(a(J))`$ such that near $`u_i`$

```math
\hat h'(u)=v_i+\frac{u_{i-1}}{\varsigma'(\varsigma^{-1}(u))}+\delta\,\psi_i\Big(\frac{u-u_i}\delta\Big)\qquad(1\le i\le m). \tag{35}
```

For any given radius the discs $`|u-u_i|\leq\delta\cdot`$radius are disjoint when $`\delta`$ is small, so this is possible. In the $`i`$-th window use the coordinates $`u=u_i+\delta X`$, $`v=v_i+\delta Y`$.

**Lemma 10.** In these coordinates $`S_{\hat h'}\circ T`$ maps the $`i`$-th window to the $`(i+1)`$-st window by

```math
(X,Y)\mapsto S_{\psi_{i+1}}\circ D_{r_i}(X,Y)+O(\delta)
```

in every $`C^k`$ on compact sets (with $`\psi_{m+1}=\psi_1`$).

*Proof.* By (34) $`\bar u=\varsigma(v_i+\delta Y)=u_{i+1}+\delta(r_iY+O(\delta))`$. This gives $`\bar X=r_iY+O(\delta)`$. Also $`T_2=-(u_i+\delta X)/\varsigma'(v)`$ with $`v=\varsigma^{-1}(\bar u)`$. The kick (35) at $`\bar u`$ adds $`v_{i+1}+u_i/\varsigma'(\varsigma^{-1}(\bar u))+\delta\psi_{i+1}(\bar X)`$. The terms with $`u_i`$ cancel exactly. So $`\bar v=v_{i+1}+\delta(-X/\varsigma'(v)+\psi_{i+1}(\bar X))`$, and $`\varsigma'(v)=r_i+O(\delta)`$. $`\square`$

After $`m`$ passages we are back in the first window. The composed map, in the coordinates of the first window, is

```math
S_{\psi_1}\circ F_\delta,\qquad F_\delta=D_{r_m}S_{\psi_m}D_{r_{m-1}}S_{\psi_{m-1}}\cdots S_{\psi_2}D_{r_1}+O(\delta), \tag{36}
```

with the exact identity that changing $`\psi_1`$ changes only the left factor $`S_{\psi_1}`$, because the window at $`u_1`$ is used only once in a cycle.

### 5.2 Density of the compositions

**Lemma 11.** Let $`r\ne0`$, $`k\ge1`$, $`\epsilon\gt 0`$, and let $`\Phi`$ be a compactly supported area preserving diffeomorphism of the plane and $`K`$ a disc. There are $`m`$ and smooth $`\psi_2,\dots,\psi_m`$ such that $`D_rS_{\psi_m}D_r\cdots S_{\psi_2}D_r`$ is $`\epsilon`$-close to $`\Phi`$ in $`C^k(K)`$.

*Proof.* (This is a form of a theorem of Turaev, quoted in [BT]. We include a proof.) The group of compactly supported area preserving diffeomorphisms of the plane is connected by smooth paths, so $`\Phi`$ is the time-one map of a smooth compactly supported time dependent Hamiltonian $`H_\tau`$. The products of the time-$`1/n`$ maps of the autonomous Hamiltonians $`H_{i/n}`$ converge to $`\Phi`$ in $`C^k`$ on compact sets. So it is enough to approximate products of flows of autonomous Hamiltonians on discs. Such a Hamiltonian is approximated in $`C^{k+2}`$ on a large disc by a polynomial. Flows starting in a smaller disc stay in the large disc for the relevant time, and they depend continuously on the Hamiltonian. The powers $`(\cos\varphi\,X+\sin\varphi\,Y)^d`$ for $`d+1`$ different directions $`\varphi\in[0,\pi)`$ span the homogeneous polynomials of degree $`d`$ (Vandermonde). So the polynomial is a finite sum $`\sum_jg_j(l_j)`$ with linear forms $`l_j`$. By the Trotter product formula, which holds in $`C^k`$ on compact sets for smooth fields, its flow is a limit of products of flows of the single terms $`g_j(l_j)`$. The flow of $`g(l)`$ is $`L^{-1}S_\psi L`$ with $`L\in SL_2(\mathbb R)`$, $`X\circ L=l`$ and $`\psi=\pm\tau g'`$.

Now $`D_r^2=-I`$ and $`D_r^4=I`$. The linear shears $`S_{cX}`$ and their conjugates $`D_r^{-1}S_{cX}D_r`$, which are the shears $`(X,Y)\mapsto(X+c'Y,Y)`$ with arbitrary $`c'`$, generate $`SL_2(\mathbb R)`$. Hence every product above is a word in $`D_r`$ and maps $`S_\psi`$ with smooth $`\psi`$ (also $`D_r^{-1}=D_r^3`$). Insert $`S_0=\mathrm{id}`$ between neighbouring factors $`D_r`$, merge neighbouring shears by $`S_\psi S_{\psi'}=S_{\psi+\psi'}`$, and insert $`D_r^4=I`$ at the two ends if the word begins or ends with a shear. The word then has the required form. $`\square`$

### 5.3 The choice of the limit map

Fix $`r=r_0+200`$ and let $`r'`$ be the number of [BT, Prop. 2.2] for this $`r`$. Let $`\mathbb D_R`$ be the disc of radius $`R`$. By Lemma 11 with $`r_*`$ in place of $`r`$ there are $`m`$ and $`\psi_2,\dots,\psi_m`$ for which the composition is as close to $`\mathring F`$ as we like in $`C^{r'+1}(\mathbb D_5)`$. The number $`m`$ is now fixed. Choose distinct $`u_1,\dots,u_m`$ close to $`u_*`$. Then all $`r_i`$ are close to $`r_*`$, and the composition in (36) is still close to $`\mathring F`$. Then choose $`\delta`$ small. So $`F_\delta`$ is as close to $`\mathring F`$ as we like in $`C^{r'+1}(\mathbb D_5)`$, and from now on $`\delta`$ is fixed.

The circles $`\mathring L_i^a\cup\mathring L_i^b`$ lie in the open unit disc. In fact $`\mathring F`$ is the identity outside $`\mathbb D=\mathbb D_1`$, hence its first derivative is the identity on $`\partial\mathbb D`$, so $`\partial\mathbb D`$ contains no hyperbolic fixed point, and the links contain no fixed point. Fix $`\epsilon_1\gt 0`$ so small that the four circles lie in $`\mathbb D_{1-3\epsilon_1}`$.

**Lemma 12.** Let $`F:\mathbb D_3\to\mathbb R^2`$ be an area preserving map that is sufficiently $`C^{k+1}`$-close to $`\mathring F`$. There is an area preserving diffeomorphism $`F^\circ`$ of $`\mathbb D`$ that is $`C^k`$-close to $`\mathring F`$, agrees with $`F`$ on $`\mathbb D_{1-2\epsilon_1}`$, and agrees with $`\mathring F`$ outside $`\mathbb D_{1-\epsilon_1}`$. In particular $`F^\circ`$ extends by the identity to the plane, and it is a map of the unit disc as required in [BT, Prop. 2.1 and 2.2]. No rescaling is needed.

*Proof.* The map $`\mathring F^{-1}F`$ is close to the identity on $`\mathbb D`$. It is given by a generating function, $`\bar X-X=\partial_{\bar Y}\phi`$, $`Y-\bar Y=\partial_X\phi`$, with $`\phi(X,\bar Y)`$ small in $`C^{k+1}`$ after a constant is subtracted. Multiply $`\phi`$ by a cutoff that is $`1`$ on a neighbourhood of $`\mathbb D_{1-2\epsilon_1}`$ and $`0`$ near and outside the circle of radius $`1-\epsilon_1`$. If $`\phi`$ is small, the new function generates an area preserving diffeomorphism $`\Xi`$ of $`\mathbb D`$ that is the identity outside $`\mathbb D_{1-\epsilon_1}`$ and agrees with $`\mathring F^{-1}F`$ on $`\mathbb D_{1-2\epsilon_1}`$. Put $`F^\circ=\mathring F\circ\Xi`$. $`\square`$

By Lemma 12 and [BT, Prop. 2.2] there is a small $`\psi\in C^r(\mathbb R)`$ such that $`\bar F=S_\psi\circ F_\delta`$ has four circles $`\bar L_i^a\cup\bar L_i^b`$ of heteroclinic links, $`C^r`$-close to $`\mathring L_i^a\cup\mathring L_i^b`$. (Proposition 2.2 is applied to the map $`F_\delta^\circ`$ of Lemma 12. The circles that it gives are close to those of $`\mathring F`$, so they lie in $`\mathbb D_{1-2\epsilon_1}`$, where $`F_\delta^\circ=F_\delta`$.) We may assume that $`\bar F`$ and its circles are so close to $`\mathring F`$ and its circles in $`C^2`$ that [BT, Prop. 2.1] applies to all maps in a $`C^2`$-neighbourhood of $`\bar F`$.

## 6. The true metrics: restoring the eight links

### 6.1 The approximating metrics

Let $`\psi'`$ be a smooth function that is $`C^r`$-close to $`\psi`$ on $`[-4,4]`$. The first window is the region $`|X|\lt 5`$. For small $`\delta`$ it lies over $`J`$ and is disjoint from the other windows, and (35) holds on it. For $`\psi_1=\psi'`$, (35) defines $`\hat h`$ and $`h`$, and we have the metrics $`g_{N,h}`$ of Section 4.4. The composition of $`m`$ partial returns, in the coordinates $`(X,Y)`$ of the first window and read off just after the tube, is a map $`F_{N}`$ that converges in every $`C^k(\mathbb D_3)`$ to $`S_{\psi'}\circ F_\delta`$ as $`N\to\infty`$. So for every $`e\gt 0`$ there are $`\psi'`$ and then arbitrarily large $`N`$ with

```math
\|F_N-\bar F\|_{C^r(\mathbb D_3)}\le e,\qquad |g_{N,h}-g_1|_{C^{r_0}}\le e. \tag{37}
```

The coordinates of the first window are related to those of the tube by $`a(x)=u_1+\delta X`$ and $`v=Y_{\rm tube}/a'(x)=v_1+\delta Y`$, where $`y=\lambda^NY_{\rm tube}`$. So vertical strips in $`(X,Y)`$ are strips $`x\in`$ interval in the tube. A graph $`Y=W'(X)`$ is a graph $`y=\lambda^N\bar W'(x)`$ with $`\bar W'(x)=a'(x)(v_1+\delta W'(X))`$. Two potentials in $`(X,Y)`$ with difference $`\Delta`$ correspond to potentials in $`(x,y)`$ with difference $`\lambda^N\delta^2\Delta`$. The numbers $`\delta`$, $`m`$, $`u_i`$ and the functions $`a,b`$ are fixed. So Lemma 3 with $`\kappa=\lambda^N`$ and the estimates (9), (10) give the following.

**(R)** *Suppose that in the strip over a compact interval $`I'\subset(-5,5)`$ in the first window there are smooth graphs $`A,W,W_2`$ as in Lemma 3 with $`|W'-W_2'|\ge d_0`$.*

- *If $`A,W,W_2`$ are bounded in $`C^{r_0+2}`$ and $`|W-A|_{C^{r_0+2}}\le e'`$, then the correction of Lemma 3 changes the metric by at most $`C_\delta e'`$ in $`C^{r_0}`$.*
- *If $`l\ge2`$, $`A,W,W_2`$ are bounded in $`C^{l+4}`$ and $`|W-A|_{C^{l+4}}\le e'`$, then it changes the return map in the coordinates $`(X,Y)`$ by at most $`C_\delta e'`$ in $`C^l`$.*

*The constant $`C_\delta`$ depends on $`\delta`$, $`d_0`$, $`l`$, the bounds and the fixed data, but not on $`e'`$ and $`N`$.* The first line is (9) with $`k=r_0`$, the second is (10) with $`k=l+1`$.

*Remark (why the exact island of the limit system is needed).* One may ask whether [BT, Prop. 2.2] can be avoided, by taking $`\psi_1=0`$ and restoring the links of $`\mathring F`$ directly with Lemma 3. Our estimates do not allow this. The window has width of order $`\delta`$ in $`x`$. Two potentials with difference $`\Delta(X)`$ differ by $`\lambda^N\delta^2\Delta`$ in the tube, and the denominator in (6) is of order $`\lambda^N\delta`$. Each $`x`$-derivative costs $`\delta^{-1}`$. So for the links $`L_i^b`$ the bound for the change of the metric in $`C^{r_0}`$ is of order $`\delta^{1-r_0}|\Delta|`$. By Lemma 10 we know only that $`F_\delta`$ is $`O(\delta)`$-close to the composition of the maps $`S_{\psi_i}`$ and $`D_{r_i}`$, so $`\Delta`$ may be of order $`\delta`$. The resulting bound $`\delta^{2-r_0}`$ does not tend to zero for $`r_0\ge2`$. With the exact island of $`\bar F`$ the number $`\delta`$ is fixed first, and $`e'`$ tends to zero afterwards.

The corrections below are made one after the other in disjoint $`s`$-intervals in $`(-s_1/2,s_1)`$. In this part of the tube $`g_{N,h}=g_1`$, which has the form (1). There are nine: one change that equalizes actions (Section 6.2) and eight joins. They are over the first window, so the other windows are not changed, and the corrections act after $`F_N`$. If the metric in the tube is changed over the strip of the first window, no orbit of the cycle is influenced at another time, by Lemma 9.

### 6.2 Equal actions

Let $`F`$ be a return map as above and $`S_F`$ a function with $`dS_F=F^*(Y\,dX)-Y\,dX`$. The saddles $`P_i,Q_i`$ of $`F`$ are the continuations of those of $`\bar F`$. Put $`\Delta_i(F)=S_F(P_i)-S_F(Q_i)`$. For $`\bar F`$ these numbers are zero, because $`S_{\bar F}(z)-S_{\bar F}(P_i)=\beta(\bar Fz)-\beta(z)`$ along the link, with a primitive $`\beta`$ of $`Y\,dX`$ on it, and this tends to $`0`$ as $`z\to Q_i`$. So $`\Delta_i(F_N)\to0`$ as $`e\to0`$.

For $`0\le j\le3`$ let $`\chi_j`$ be a smooth function of $`X`$ with compact support in $`(-5,5)`$ and with the following properties on $`[-3,3]`$. It is $`0`$ to the left of $`I_j^a`$, it is $`1`$ to the right of $`I_j^a`$, and it is constant near the ends of $`I_j^a`$. It returns to $`0`$ in $`3\lt X\lt 4`$. So the cutoff lies outside the strip $`|X|\le3`$ that contains $`\mathbb D_3`$, and inside the first window, which has radius $`5`$. For $`c=(c_0,\dots,c_3)`$ small, a conformal kick as in Section 4.4 with the function $`\sum c_j\chi_j`$ multiplies the return map from the left by a map that converges as $`N\to\infty`$, together with its derivatives in $`(X,Y,c)`$, to the shear $`(X,Y+\sum c_j\chi_j'(X))`$ on $`\mathbb D_3`$. The action of this shear is $`\sum c_j\chi_j`$ up to a constant. The saddle points of the circle $`i`$ lie on different sides of the strip $`V_i^a`$, since $`\mathring L_i^a`$ crosses it once and $`\mathring L_i^a\cap V_i^a`$ is a compact arc in the open link. If $`i\ge1`$ and $`j\neq i`$, they are on the same side of $`V_j^a`$ by (G3). So the new actions are

```math
\Delta_i(c)=\pm c_i+\vartheta_i(c)\quad(1\le i\le3),\qquad\Delta_0(c)=\pm c_0+\sum_{j\ge1}\epsilon_jc_j+\vartheta_0(c),\quad\epsilon_j\in\{0,\pm1\}, \tag{38}
```

where $`\vartheta_i\to0`$ in $`C^1`$ on a fixed neighbourhood of $`c=0`$ as $`e\to0`$, $`N\to\infty`$. (For $`i\geq1`$ the saddles $`P_i,Q_i`$ do not lie in any strip $`V_j^a`$, so they are fixed by the limit shears. The same holds for $`P_0,Q_0`$ and $`V_0^a`$. If $`P_0`$ or $`Q_0`$ lies in $`V_j^a`$ for some $`j\ge1`$, then the sum in the formula for $`\Delta_0(c)`$ is to be replaced by a smooth function of $`c`$ that vanishes for $`c_1=c_2=c_3=0`$. We use only this property.) Hence there are continuous functions $`c_i(c_0)`$, $`1\le i\le3`$, that solve $`\Delta_1=\Delta_2=\Delta_3=0`$ and tend to zero uniformly in $`c_0`$.

### 6.3 One link

Let $`F`$ be the current return map. It is smooth, $`\Delta_i(F)=0`$, and it is $`C^k`$-close to $`\bar F`$, where $`k\ge r_0+20`$ is the number of derivatives that is still available. At the beginning $`k=r`$.

*Saddles and strips.* The saddles $`\mathring P_i,\mathring Q_i`$ lie outside all of $`V_i^a`$ and $`V_i^b`$, not only away from the part of the strips near the links. They are the common end points of $`\mathring L_i^a`$ and $`\mathring L_i^b`$. By (G1) $`V_i^a\cap\mathring L_i^a`$ is a fundamental segment in the interior of the link, on which $`\mathring F`$ has no fixed point, so $`V_i^a`$ does not contain the end points. By (G3) $`V_i^b`$ does not meet the closed arc $`\mathring L_i^a`$, so it does not contain them either. The strips are closed, so the same holds for the saddles $`P_i,Q_i`$ of every $`F`$ close to $`\mathring F`$, with a positive distance to the strips.

*The link $`L_i^a`$.* By (G1) and the closeness of $`F`$ to $`\mathring F`$, over $`I_i^a`$ the curves $`W^u_{F}(P_i)`$ and $`W^s_{F}(Q_i)`$ have arcs close to $`D_i^a`$. They are graphs of $`U',V'`$ with $`|U-V|_{C^{k}}\to0`$ as $`e\to0`$ (the invariant curves are close in $`C^{k-1}`$, see Section 3.3), and $`F`$ is close to a translation by $`\tau_i`$, half the length of $`I_i^a`$, near them. The map moves to the left here, and we reflect $`X`$ to keep the notation of Section 1.4. Let $`I_i^a=[x_0-\tau,x_0+\tau]`$ in this notation. Use Section 1.4 with $`c_1=x_0-\frac23\tau`$, $`c_2=x_0-\frac13\tau`$. Then $`A=W`$ outside an interval close to $`[x_0-\frac23\tau,x_0+\frac23\tau]`$, and $`|A-W|_{C^{k-1}}\to0`$ as $`e\to0`$, since (12) is continuous in $`F,U,V`$ and gives $`A=W=U=V`$ in the limit. The conformal correction of Lemma 3 gives a map $`\mathcal K`$ with $`\mathcal K(\text{graph }A')=\text{graph }W'`$. The links of $`\bar F`$ cross $`V_i^a`$ by $`\bar L_i^a`$ only once. So Section 1.4 applies, and $`\mathcal KF`$ has a smooth link $`L_i^a`$ close to $`\bar L_i^a`$.

*The link $`L_i^b`$.* By (G2), over $`I_i^b`$ there are arcs of $`W^u_{F}(P_i)`$ and $`W^s_{F}(Q_i)`$ close to $`D_i^b`$, graphs of $`U'`$ and $`V'`$ as before. The arc of $`W^s_{F}(Q_i)`$ from there to $`Q_i`$ crosses the strip $`V_i^b`$ exactly once more, close to $`\hat D_i^b`$, as a graph of $`V_2'`$ over the whole interval $`I_i^b`$. The arc of $`W^u_{F}(P_i)`$ from $`P_i`$ to $`D_i^b`$ does not cross the strip before. The segments $`D_i^b`$ and $`\hat D_i^b`$ have different heights, so $`|W'-V_2'|\ge d_0\gt 0`$. Apply Lemma 3 with $`W_2=V_2`$. The box map $`\mathcal K`$ sends the graph of $`A'`$ to the graph of $`W'`$ and keeps the graph of $`V_2'`$. By Section 1.4 the map $`\mathcal KF`$ has a smooth link $`L_i^b`$ close to $`\bar L_i^b`$. Since $`V_i^b`$ does not meet $`\bar L_i^a`$, the link $`L_i^a`$ is not changed.

In both cases $`\mathcal K`$ is the identity outside the whole vertical strip. We have seen that $`P_i`$ and $`Q_i`$ lie outside the strips $`V_i^a`$ and $`V_i^b`$. So $`\mathcal K=\mathrm{id}`$ near $`P_i`$ and $`Q_i`$. The function $`S_{\mathcal K}`$ is constant on each side of the strip. Its value on the right minus its value on the left is the integral of $`\mathcal K^*(Y\,dX)-Y\,dX`$ along the graph of $`A'`$, which is the integral of $`Y\,dX`$ over the graph of $`W'`$ minus the integral over the graph of $`A'`$. This is the increment of $`W-A`$ over $`I'`$, which is zero because $`A=W`$ near both ends. So $`S_{\mathcal K}`$ has the same value near $`P_i`$ and $`Q_i`$. Since $`S_{\mathcal KF}=S_F+S_{\mathcal K}\circ F`$, the number $`\Delta_i`$ stays zero.

*Count of derivatives.* One correction loses five derivatives, as follows.

| object | closeness to the object of $`\bar F`$ |
|---|---|
| $`F`$ | $`C^k`$ |
| invariant curves $`U'`$, $`V'`$, $`V_2'`$ | $`C^{k-1}`$ |
| potentials $`U`$, $`V`$, $`V_2`$, $`W`$ and the action $`S_F`$ | $`C^k`$ |
| $`\bar x=F_1(x,W'(x))`$, its inverse, and $`A`$ from (12) | $`C^{k-1}`$ |
| $`\mathcal K`$ compared with the identity, by (R) with $`l+4=k-1`$ | $`C^{k-5}`$ |
| $`\mathcal KF`$ | $`C^{k-5}`$ |

The change of actions in Section 6.2 loses none, because it is a smooth kick with small coefficients. There are eight corrections. So we lose at most $`40`$ derivatives, and $`k\ge r-40=r_0+160`$ at every step. This is more than the $`r_0+2`$ derivatives of $`W-A`$ that (R) needs for the size of the metric change in $`C^{r_0}`$, and more than the closeness in $`C^2`$ that [BT, Prop. 2.1] needs. So both the change of the metric in $`C^{r_0}`$ and the change of the return map in $`C^{k-5}`$ tend to zero as $`e\to0`$, uniformly in $`N`$ and $`c_0`$.

### 6.4 All links

Choose $`c_0`$ in a small interval $`[-\bar c,\bar c]`$ and apply the kick with $`(c_0,c_1(c_0),c_2(c_0),c_3(c_0))`$. Then restore $`L_i^a`$ and then $`L_i^b`$ for $`i=1,2,3`$. By (G3) the strips of $`i`$ do not meet the circles $`j\ne i`$, $`j\geq1`$. So the circles $`1,2,3`$ are all present after these six steps. Every construction is explicit and depends continuously on $`c_0`$. Let $`\Delta_0^*(c_0)`$ be the value of $`\Delta_0`$ for the resulting map. As $`e\to0`$ and $`N\to\infty`$ we have $`\Delta_0^*(c_0)=\pm c_0+o(1)`$ uniformly, because all corrections and all $`c_i`$, $`i\ge1`$, tend to zero. So $`\Delta_0^*`$ changes sign on $`[-\bar c,\bar c]`$ for suitable $`\bar c=\bar c(e)\to0`$, and there is $`c_0`$ with $`\Delta_0^*(c_0)=0`$. Take this value. Now restore $`L_0^a`$ and $`L_0^b`$. By (G3) the strips $`V_0^a,V_0^b`$ do not meet the circles $`1,2,3`$, so these circles stay.

The result is a smooth metric $`\tilde g`$ with $`|\tilde g-g_1|_{C^{r_0}}`$ as small as we like. Its return map $`\tilde F`$, in the coordinates $`(X,Y)`$ on $`\mathbb D_3`$, is area preserving and $`C^2`$-close to $`\bar F`$, and it has four circles $`L_i^a\cup L_i^b`$ formed by $`W^u_{\tilde F}(P_i)`$ and $`W^s_{\tilde F}(Q_i)`$, $`C^2`$-close to those of $`\bar F`$.

## 7. Positive entropy

By Lemma 12 the map $`\tilde F`$ agrees on $`\mathbb D_{1-2\epsilon_1}`$ with an area preserving diffeomorphism $`\tilde F^\circ`$ of the unit disc that is $`C^2`$-close to $`\mathring F`$. The four circles and the region that they bound lie in $`\mathbb D_{1-2\epsilon_1}`$. So by [BT, Prop. 2.1] they bound an $`\tilde F`$-invariant open region $`\Omega`$ on which the maximal Lyapunov exponent of $`\tilde F`$ is positive. For $`z\in\Omega`$, regarded as a point of the section, $`\tilde F(z)=\phi^{\tau(z)}(z)`$, where $`\phi^t`$ is the geodesic flow of $`\tilde g`$ and $`\tau`$ is smooth with $`0\lt \tau_-\le\tau\le\tau_+`$. The set

```math
\mathcal M=\{\phi^t(z):z\in\Omega,\ 0\le t\le\tau(z)\}
```

is invariant under the flow. It has positive Liouville measure, because $`\Omega`$ is an open set in a section transverse to the flow.

Let $`z\in\Omega`$. Since $`\tilde F^n(z)=\phi^{\tau_n(z)}(z)`$ with $`n\tau_-\le\tau_n(z)\le n\tau_+`$, the derivative $`D\tilde F^n(z)`$ is the composition of $`D\phi^{\tau_n(z)}(z)`$ with the projection to the section along the flow direction, which is bounded on the compact closure of $`\Omega`$. So

```math
\limsup_{t\to\infty}\frac1t\log\|D\phi^t(z)\|\ \ge\ \frac1{\tau_+}\limsup_{n\to\infty}\frac1n\log\|D\tilde F^n(z)\|\gt 0 .
```

Hence the flow has a positive Lyapunov exponent at almost every point of $`\mathcal M`$. The normalized Liouville measure $`\mu`$ is a smooth invariant measure of the smooth flow on the compact manifold $`S^*_{\tilde g}M`$. By Pesin's formula

```math
h_\mu(\phi^1)=\int\sum\lambda_i^+\,d\mu\ \ge\int_{\mathcal M}\lambda_{\max}\,d\mu\gt 0 .
```

The metric $`\tilde g`$ is obtained from $`g`$ by finitely many changes, each arbitrarily small in $`C^{r_0}`$: Proposition 4 (only for Theorem 1), Lemma 2, Proposition 6, the kicks of Section 6.1 and the corrections of Section 6. This proves Theorem 2, and with Proposition 4 it proves Theorem 1. $`\blacksquare`$
