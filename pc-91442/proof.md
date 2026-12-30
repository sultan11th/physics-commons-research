# The largest hidden dimension is asymptotic to n²/2

## 0. Statement

```math
H=\begin{pmatrix}A&C\\C^T&B\end{pmatrix}
```
 is real symmetric positive definite of size $`2n`$ with distinct eigenvalues. $`A,B`$ are diagonal with strictly increasing entries.
$`D_H(x,y)=\det(\mathrm{diag}(xI_n,yI_n)-H)`$. $`d_n`$ is the largest real semialgebraic dimension of a set of admissible triples $`(A,B,C)`$ with the same data (initial frequencies and all $`p_{kl}`$).

**Theorem 1.** $`d_n\le n^2/2`$ for every $`n\ge1`$.

**Theorem 2.** $`d_n\ge \frac{n^2}{2}-\frac{2\sqrt2}{3}n^{3/2}-10n`$ for every $`n\ge1`$.

**Corollary.** $`\lim d_n/n^2=1/2`$. The statement in the problem is true.

**Reduction (from the problem statement and Section 3 of the proposers' note).** The data determine the polynomial $`D_H(-u,-v)\,u^nv^n\,D_H(-1/u,-2/v)`$ through Mehler summation. By unique factorization only finitely many monic $`D_H`$ are possible, and $`D_H`$ determines the data. A finite union has the dimension of its largest member. So $`d_n`$ is the largest dimension of a set $`\{(A,B,C)\}`$ with one fixed $`D_H`$. This is the form used below, and the problem states it as equivalent.

**Credit.** The problem, the reduction and a first proof of a lower bound $`n^2/2-O(n^{3/2})`$ by lattices at $`x=\pm i`$ are due to the proposers (X. Zhang and Z. Cui, note pinned in the proposal). Part II keeps their global construction, and replaces their local count by a shorter one with an explicit constant. The method of Part I (scaling to the nilpotent fibre, a filtration, a two-term deformation complex) is the standard one for global nilpotent cones. We follow the form in Su, Wang and Wen, arXiv 1906.04475, Section 6, which treats $`GL_r`$. For symmetric matrices the two terms of the complex are not dual to each other. The degree estimates of Section 5 replace that duality, and they are the new point.

**Notation.** $`u\cdot v=u^Tv`$ is the bilinear dot product, also over $`\mathbb C`$ and over function fields. $`\perp`$ refers to it. $`c\odot u=cu^T+uc^T`$. If $`c\ne0`$, then $`u\mapsto c\odot u`$ is injective: choose $`v`$ with $`c\cdot v=1`$. Then $`c\odot u=0`$ applied to $`v`$ gives $`u=-(u\cdot v)c`$, so $`-2(u\cdot v)cc^T=0`$, so $`u=0`$.

---

# Part I. Upper bound

## 1. Reduction to the nilpotent fibre

Fix $`D_H`$. The coefficient of $`y^n`$ in $`D_H`$ is $`\det(xI-A)`$, so $`A=\mathrm{diag}(a_1,\dots,a_n)`$ is fixed, with distinct $`a_j`$. Let $`c_a\in\mathbb C^n`$ be the row of $`C`$ belonging to the eigenvalue $`a`$, as a column vector. Put

```math
\phi(x)=B+C^T(xI-A)^{-1}C=B+\sum_a\frac{c_ac_a^T}{x-a},\qquad D_H(x,y)=\det(xI-A)\det(yI-\phi(x)). \tag{1}
```

Let $`\pi:\mathrm{Sym}_n(\mathbb C)\times \mathrm{Mat}_n(\mathbb C)\to\mathbb C^M`$ send $`(B,C)`$ to the coefficients of $`D_H`$. Let

```math
S=\{(B,C):\ \phi(x)\ \text{is nilpotent for all }x\}=\pi^{-1}(\pi(0,0)).
```

**Lemma 1.** $`d_n\le\dim_{\mathbb C}S-\frac{n(n-1)}2`$.

*Proof.* Let $`F`$ be the complex fibre of $`\pi`$ over the given $`D_H`$, and $`F_0`$ the set of $`(B,C)\in F`$ with $`B`$ diagonal with distinct entries. The real admissible set lies in the real points of $`F_0`$, so its real dimension is at most $`d:=\dim_{\mathbb C}F_0`$ (a real algebraic set has real dimension at most the complex dimension of its Zariski closure). We may assume $`F_0\neq\emptyset`$. The group $`O_n(\mathbb C)`$ acts by $`g(B,C)=(gBg^T,Cg^T)`$. This replaces $`\phi`$ by $`g\phi g^T`$ and preserves $`\pi`$. The map $`O_n(\mathbb C)\times F_0\to F`$ has finite fibres: if $`gBg^T=B'`$ with $`B,B'`$ diagonal with distinct entries, then $`g`$ is a signed permutation matrix. Hence $`F`$ has dimension at least $`d+\frac{n(n-1)}2`$ at some point $`p`$.

By Chevalley's theorem the function $`q\mapsto\dim_q\pi^{-1}(\pi(q))`$ is upper semicontinuous. The scaling $`(B,C)\mapsto(s^2B,sC)`$, $`s\neq0`$, replaces $`\phi`$ by $`s^2\phi`$, so it permutes the fibres of $`\pi`$. The closed set $`\{q:\dim_q\pi^{-1}(\pi(q))\ge d+\frac{n(n-1)}2\}`$ contains $`p`$ and is stable under scaling. So it contains the limit $`(0,0)`$ for $`s\to0`$. Therefore $`\dim S\ge d+\frac{n(n-1)}2`$. ∎

It remains to prove the following.

**Theorem 3.** Let $`a_1,\dots,a_n\in\mathbb C`$ be distinct. Every irreducible component $`Z`$ of $`S`$ satisfies $`\dim Z\le\frac{n(n-1)}2+\frac{n^2}2`$.

Fix $`Z`$. Let $`\mathcal D`$ be the set of $`a`$ for which $`c_a`$ is not identically zero on $`Z`$, and $`N=|\mathcal D|\le n`$.

## 2. The weight filtration

Let $`e`$ be a nilpotent endomorphism of a finite dimensional vector space $`V`$ over a field of characteristic 0. It has a unique decreasing filtration $`W_j`$ ($`j\in\mathbb Z`$, $`W_j=V`$ for $`j\ll0`$, $`W_j=0`$ for $`j\gg0`$) with $`eW_j\subset W_{j+2}`$ and $`e^j:\mathrm{gr}_{-j}\to\mathrm{gr}_j`$ bijective for $`j\ge0`$. (This is the usual monodromy filtration, with indices reversed.) In a Jordan basis, give the vectors of a block of size $`k`$ the weights $`-k+1,-k+3,\dots,k-1`$, increasing under $`e`$. Then $`W_j`$ is the span of the vectors of weight at least $`j`$. Let $`h`$ be the diagonal matrix of weights. It belongs to an $`\mathfrak{sl}_2`$-triple containing $`e`$. Put $`F^i=\{X\in\mathfrak{gl}(V):XW_j\subset W_{j+i}\ \forall j\}`$, which is the sum of the $`\mathrm{ad}\,h`$ eigenspaces $`\mathfrak g(i')`$ with $`i'\ge i`$. By $`\mathfrak{sl}_2`$ theory $`\mathrm{ad}\,e:\mathfrak g(i)\to\mathfrak g(i+2)`$ is onto for $`i\ge-1`$ and injective for $`i\le-1`$. So

```math
\mathrm{ad}\,e:F^0\to F^2\ \text{is onto},\qquad \mathrm{ad}(\mathrm{gr}\,e):\mathrm{gr}^{-1}\to\mathrm{gr}^{1}\ \text{is bijective}. \tag{2}
```

**Lemma 2.** Let $`V=K^n`$ with the dot product, and let $`e`$ be symmetric. (a) $`W_j^\perp=W_{1-j}`$. (b) $`F^i`$ is stable under transposition. With $`\mathfrak k`$ the skew and $`\mathfrak p`$ the symmetric matrices, $`\mathrm{ad}\,e:F^0\mathfrak k\to F^2\mathfrak p`$ is onto, where $`F^i\mathfrak k=F^i\cap\mathfrak k`$ and $`F^i\mathfrak p=F^i\cap\mathfrak p`$.

*Proof.* (a) Put $`U_j=W_{1-j}^\perp`$. If $`u\in U_j`$ and $`v\in W_{-1-j}`$, then $`eu\cdot v=u\cdot ev=0`$ because $`ev\in W_{1-j}`$. So $`eU_j\subset U_{j+2}`$. Also $`U_j/U_{j+1}=W_{1-j}^\perp/W_{-j}^\perp`$ is the dual of $`W_{-j}/W_{1-j}`$, and $`e^j`$ from $`U_{-j}/U_{-j+1}`$ to $`U_j/U_{j+1}`$ is the transpose of the bijection $`e^j:\mathrm{gr}_{-j}W\to\mathrm{gr}_jW`$. By uniqueness $`U=W`$.
(b) Let $`X\in F^i`$, $`u\in W_j=W_{1-j}^\perp`$, $`v\in W_{1-j-i}`$. Then $`X^Tu\cdot v=u\cdot Xv=0`$ since $`Xv\in W_{1-j}`$. So $`X^Tu\in W_{1-j-i}^\perp=W_{j+i}`$. Hence $`F^i=F^i\mathfrak k\oplus F^i\mathfrak p`$. Since $`e`$ is symmetric, $`\mathrm{ad}\,e`$ maps skew matrices to symmetric ones and symmetric ones to skew ones. So the surjection $`F^0\to F^2`$ splits into two surjections. ∎

**Spreading out.** Let $`K_Z`$ be the function field of $`Z\times\mathbb P^1`$. Over $`K_Z`$ the matrix $`\phi`$ is nilpotent and symmetric. Let $`W_j\subset K_Z^n`$ be its weight filtration. Let $`Z^\circ\subset Z`$ be a nonempty smooth open subset. Extend each $`W_j`$ to the saturated subsheaf $`\mathcal W_j\subset\mathcal O^n`$ on $`Z^\circ\times\mathbb P^1`$. The quotient $`\mathcal O^n/\mathcal W_j`$ is torsion free on a smooth variety, so it is locally free outside a closed subset of codimension at least 2. Such a subset has dimension less than $`\dim Z`$, so its image in $`Z^\circ`$ is not dense. After shrinking $`Z^\circ`$, every $`\mathcal W_j`$ is a subbundle of $`\mathcal O^n`$ on $`Z^\circ\times\mathbb P^1`$. The relations

```math
\phi\mathcal W_j\subset\mathcal W_{j+2}\ \text{(away from the poles)},\qquad \mathcal W_j^\perp=\mathcal W_{1-j} \tag{3}
```

hold generically, so they hold everywhere, because both sides of the second are subbundles.

A Jordan basis of $`\phi`$ over $`K_Z`$ is regular and invertible on a nonempty open subset $`\Omega\subset Z^\circ\times\mathbb P^1`$. After shrinking $`Z^\circ`$, $`\Omega`$ meets $`\{z\}\times\mathbb P^1`$ for every $`z\in Z^\circ`$. Then the restriction of $`\mathcal W_j`$ to $`\{z\}\times\mathbb P^1`$ is generically the weight filtration of $`\phi_z`$ over $`\mathbb C(x)`$. Finally shrink $`Z^\circ`$ so that $`c_a\ne0`$ on $`Z^\circ`$ for all $`a\in\mathcal D`$.

Fix $`z\in Z^\circ`$. From now on $`\phi=\phi_z`$, $`E=\mathcal O^n`$ on $`\mathbb P^1`$, $`W_j\subset E`$ is the restricted subbundle, $`E_w=W_w/W_{w+1}`$, $`r_w=\mathrm{rk}E_w`$. By (3), $`E_{-w}\cong E_w^\vee`$. Put $`r_+=\mathrm{rk}\,W_1=\sum_{w\gt 0}r_w`$. Then $`2r_++r_0=n`$. Also $`W_1\subset W_0=W_1^\perp`$, so $`W_1`$ is isotropic.

**Lemma 3.** $`c_a\in W_1(a)`$ for $`a\in\mathcal D`$, at every $`z\in Z^\circ`$.

*Proof.* $`(x-a)\phi`$ is regular at $`a`$ and maps $`W_j`$ to $`W_{j+2}`$. Its value at $`a`$ is $`v\mapsto(c_a\cdot v)c_a`$. Let $`w`$ be the largest index with $`c_a\in W_w(a)`$. Then $`c_a\notin W_{w+1}(a)=W_{-w}(a)^\perp`$. So some $`v\in W_{-w}(a)`$ has $`c_a\cdot v\neq0`$, and $`c_a\in W_{2-w}(a)`$. Thus $`2-w\le w`$, so $`w\ge1`$. ∎

## 3. The deformation complex

Let $`F^i\mathfrak k,F^i\mathfrak p`$ be the subbundles of skew and symmetric endomorphisms of $`E`$ that raise the filtration by $`i`$. (The filtration splits locally, so $`F^i\mathrm{End}E`$ is a subbundle. It is stable under transposition by the argument of Lemma 2(b), and $`F^i\mathfrak k,F^i\mathfrak p`$ are its two eigenbundles.)

For $`c,u\in W_1(a)`$ we have $`c\odot u\in F^2\mathfrak p(a)`$. Indeed it maps $`v`$ to $`(u\cdot v)c+(c\cdot v)u`$. This is $`0`$ for $`v\in W_0(a)=W_1(a)^\perp`$, and for $`v\in W_j(a)`$ with $`j\le-1`$ it lies in $`W_1(a)\subset W_{j+2}(a)`$.

Let $`Q`$ be the sheaf of sections of $`F^2\mathfrak p`$ with at most simple poles at the points $`a\in\mathcal D`$ and residue in $`c_a\odot W_1(a)`$. By injectivity of $`u\mapsto c_a\odot u`$,

```math
0\to F^2\mathfrak p\to Q\to\bigoplus_{a\in\mathcal D}\mathbb C^{r_+}\to0 \tag{4}
```

is exact. If $`X`$ is a local section of $`F^0\mathfrak k`$, then $`[X,\phi]`$ is a section of $`Q`$: it raises the filtration by 2, and its residue at $`a`$ is $`Xc_ac_a^T-c_ac_a^TX=(Xc_a)\odot c_a`$ with $`Xc_a\in W_1(a)`$. Let $`\mathcal K`$ be the complex $`F^0\mathfrak k\to Q`$, $`X\mapsto[X,\phi]`$, in degrees 0 and 1. Write $`h^i=\dim\mathbb H^i(\mathcal K)`$.

**Lemma 4.** $`h^2=0`$.

*Proof.* By Lemma 2(b) over $`\mathbb C(x)`$, the cokernel of $`F^0\mathfrak k\to Q`$ is torsion. Let $`I`$ be the image. $`H^1(F^0\mathfrak k)\to H^1(I)`$ is onto since $`H^2=0`$ on a curve. $`H^1(I)\to H^1(Q)`$ is onto since $`H^1(Q/I)=0`$. So $`H^1(F^0\mathfrak k)\to H^1(Q)`$ is onto, and its cokernel is $`\mathbb H^2(\mathcal K)`$. ∎

**Lemma 5.** $`\dim Z\le\frac{n(n-1)}2+h^1-h^0`$.

*Proof.* $`Z^\circ`$ is smooth, so $`\dim Z=\dim T`$ with $`T=T_zZ^\circ`$. A tangent vector is a map $`\mathrm{Spec}\,\mathbb C[\epsilon]\to Z^\circ`$, $`\epsilon^2=0`$. By pulling back it gives $`B+\epsilon B'`$, $`c_a+\epsilon c_a'`$, $`\phi+\epsilon\phi'`$ and subbundles $`W_{j,\epsilon}\subset E[\epsilon]`$ that reduce to $`W_j`$ and satisfy (3), with $`c_a+\epsilon c'_a\in W_{1,\epsilon}(a)`$ for $`a\in\mathcal D`$. The last point holds since $`c_a\in\mathcal W_1|_{Z^\circ\times a}`$ at every point of the reduced variety $`Z^\circ`$, by Lemma 3. For $`a\notin\mathcal D`$ we have $`c_a=c_a'=0`$.

*Local isometries.* Let $`U\subset\mathbb P^1`$ be affine open. We claim that there is a skew $`X_U\in\mathfrak k(U)`$ with $`(1+\epsilon X_U)W_j[\epsilon]=W_{j,\epsilon}`$ on $`U`$ for all $`j`$. Over $`U`$ choose a splitting $`E=\bigoplus_wE_w`$ with $`W_j=\bigoplus_{w\ge j}E_w`$. The map $`W_{w,\epsilon}\to W_w`$ is onto and $`E_w`$ is projective, so $`E_w\subset W_w`$ lifts to a map $`E_w\to W_{w,\epsilon}`$, $`v\mapsto v+\epsilon Yv`$. Together these define $`Y\in\mathrm{End}(E)(U)`$ with $`(1+\epsilon Y)W_j[\epsilon]\subset W_{j,\epsilon}`$. This is an isomorphism modulo $`\epsilon`$ between bundles of equal rank, so it is an equality. Take orthogonal complements. $`((1+\epsilon Y)W_j[\epsilon])^\perp=(1-\epsilon Y^T)W_j^\perp[\epsilon]`$. With (3) this reads $`W_{1-j,\epsilon}=(1-\epsilon Y^T)W_{1-j}[\epsilon]`$. So $`-Y^T`$ has the same property as $`Y`$. The matrices with this property form an affine space over $`F^0\mathrm{End}(E)(U)`$. So $`X_U=\frac12(Y-Y^T)`$ has it too, and it is skew.

*The class.* Put $`\psi_U=\phi'-[X_U,\phi]`$. Then $`(1+\epsilon X_U)^{-1}(\phi+\epsilon\phi')(1+\epsilon X_U)=\phi+\epsilon\psi_U`$ raises $`W_j[\epsilon]`$ to $`W_{j+2}[\epsilon]`$, so $`\psi_U`$ is a section of $`F^2\mathfrak p`$ away from the poles. Near $`a\in\mathcal D`$ the vector $`(1-\epsilon X_U)(c_a+\epsilon c_a')=c_a+\epsilon u`$ lies in $`W_1(a)[\epsilon]`$, so $`u\in W_1(a)`$, and the residue of $`\psi_U`$ is $`c_a\odot u`$. So $`\psi_U\in Q(U)`$. Take an affine cover $`U_0,U_1`$ of $`\mathbb P^1`$. Then $`X_{U_0}-X_{U_1}\in F^0\mathfrak k(U_0\cap U_1)`$ and $`\psi_{U_0}-\psi_{U_1}=-[X_{U_0}-X_{U_1},\phi]`$. So $`(X_{U_0}-X_{U_1},\psi_{U_0},\psi_{U_1})`$ is a Čech 1-cocycle of $`\mathcal K`$ (with the sign convention that $`(Y_0,Y_1)`$ has coboundary $`(Y_0-Y_1,-[Y_0,\phi],-[Y_1,\phi])`$). Another choice of $`X_{U_i}`$ changes it by a coboundary. This gives a linear map $`T\to\mathbb H^1(\mathcal K)`$.

*The kernel.* If the class is zero, there are $`Y_i\in F^0\mathfrak k(U_i)`$ such that $`X=X_{U_i}-Y_i`$ is independent of $`i`$ and $`\phi'=[X,\phi]`$. $`X`$ is a global section of the trivial bundle $`\mathfrak k(E)`$, so it is a constant skew matrix. The value at $`\infty`$ gives $`B'=[X,B]`$. The residues give $`c_a\odot c_a'=c_a\odot Xc_a`$, so $`c'_a=Xc_a`$. So the kernel lies in the image of $`\mathfrak{so}_n\to T_z(\mathrm{Sym}_n\times\mathrm{Mat}_n)`$, $`X\mapsto([X,B],(Xc_a)_a)`$. The kernel of this last map contains $`\mathbb H^0(\mathcal K)`$: an element $`X`$ of $`\mathbb H^0(\mathcal K)`$ is a constant skew matrix with $`[X,\phi]=0`$, so $`[X,B]=0`$ and $`c_a\odot Xc_a=0`$, so $`Xc_a=0`$. Hence the kernel of $`T\to\mathbb H^1(\mathcal K)`$ has dimension at most $`\frac{n(n-1)}2-h^0`$. ∎

By Lemmas 4 and 5, $`\dim Z-\frac{n(n-1)}2\le h^1-h^0-h^2=\chi(Q)-\chi(F^0\mathfrak k)`$. Riemann–Roch on $`\mathbb P^1`$ ($`\chi=\deg+\mathrm{rk}`$) and (4) give

```math
\dim Z-\tfrac{n(n-1)}2\le Nr_++\deg F^2\mathfrak p-\deg F^0\mathfrak k+\mathrm{rk}F^2\mathfrak p-\mathrm{rk}F^0\mathfrak k. \tag{5}
```

## 4. Ranks

By Lemma 2(b), $`\mathrm{rk}F^0\mathfrak k-\mathrm{rk}F^2\mathfrak p=\kappa`$, the dimension over $`\mathbb C(x)`$ of the kernel of $`\mathrm{ad}\,\phi`$ on $`F^0\mathfrak k`$. So $`\kappa\ge0`$. (The centralizer of $`\phi`$ lies in $`F^0`$, so $`\kappa`$ is the dimension of the skew centralizer of $`\phi`$.)

## 5. Degrees

Let $`\mathrm{gr}^i=F^i/F^{i+1}=\bigoplus_w\mathrm{Hom}(E_w,E_{w+i})`$, with skew and symmetric parts $`\mathfrak k_i,\mathfrak p_i`$. Transposition exchanges $`\mathrm{Hom}(E_w,E_{w+i})`$ and $`\mathrm{Hom}(E_{-w-i},E_{-w})`$. It preserves a summand only if $`i=-2w`$.

**(a) $`i=0`$.** The summands with $`w\ne0`$ are exchanged in pairs, so they contribute $`\mathrm{End}(E_w)`$, $`w\gt 0`$, to $`\mathfrak k_0`$, of degree 0. The summand $`w=0`$ contributes $`\Lambda^2E_0`$, of degree $`(r_0-1)\deg E_0=0`$, because $`E_0\cong E_0^\vee`$. So $`\deg\mathfrak k_0=0`$.

**(b) $`i\ge2`$.** Summands exchanged in pairs contribute equally to $`\mathfrak k_i`$ and $`\mathfrak p_i`$. A preserved summand occurs for $`i=2b`$, $`b\ge1`$. It is $`\mathrm{Hom}(E_{-b},E_b)\cong E_b\otimes E_b`$, with symmetric part $`\mathrm{Sym}^2E_b`$ and skew part $`\Lambda^2E_b`$. Their degrees are $`(r_b+1)\deg E_b`$ and $`(r_b-1)\deg E_b`$. So

```math
\sum_{i\ge2}(\deg\mathfrak p_i-\deg\mathfrak k_i)=2\sum_{b\ge1}\deg E_b=2\deg W_1\le0. \tag{6}
```

The inequality holds since $`W_1`$ is a subsheaf of a trivial bundle, and such a sheaf has degree at most 0 on $`\mathbb P^1`$ (each line bundle summand has a nonzero map to $`\mathcal O`$).

**(c) $`i=1`$.** No summand is preserved, so $`\mathfrak k_1\cong\mathfrak p_1`$ and $`\deg\mathrm{gr}^1=2\deg\mathfrak k_1`$. The trace pairing gives $`\mathrm{gr}^{-1}\cong(\mathrm{gr}^1)^\vee`$. Consider the meromorphic map

```math
\alpha=\mathrm{ad}(\mathrm{gr}\,\phi):\mathrm{gr}^{-1}\to\mathrm{gr}^1.
```

By (2) it is generically bijective. It has at most simple poles, at $`a\in\mathcal D`$. The residue $`R`$ of $`\mathrm{gr}\,\phi`$ at $`a`$ is induced by $`v\mapsto(c_a\cdot v)c_a`$ from $`E_w(a)`$ to $`E_{w+2}(a)`$. For $`w\ge0`$ it is zero since $`c_a\in W_1(a)=W_0(a)^\perp`$. For $`w\le-2`$ it is zero since $`c_a\in W_1(a)\subset W_{w+3}(a)`$. So only $`R:E_{-1}(a)\to E_1(a)`$ can be nonzero, and its rank is at most 1. The residue of $`\alpha`$ is $`X\mapsto RX-XR`$ on $`\bigoplus_w\mathrm{Hom}(E_w,E_{w-1})`$. The term $`RX`$ only involves the component $`X\in\mathrm{Hom}(E_0,E_{-1})`$, and $`X\mapsto RX`$ has rank at most $`r_0`$. The term $`XR`$ only involves $`X\in\mathrm{Hom}(E_1,E_0)`$, and has rank at most $`r_0`$. So the residue of $`\alpha`$ has rank at most $`2r_0`$.

If $`M(x)=M_{-1}/(x-a)+(\text{regular})`$ is a square matrix and $`\mathrm{rk}M_{-1}\le\rho`$, then $`\det M`$ has a pole of order at most $`\rho`$: after constant row operations only $`\rho`$ rows have a pole. So $`\det\alpha`$ is a nonzero map $`\det\mathrm{gr}^{-1}\to\det\mathrm{gr}^1\otimes\mathcal O(2r_0N)`$. Hence $`-\deg\mathrm{gr}^1\le\deg\mathrm{gr}^1+2r_0N`$, that is $`\deg\mathrm{gr}^1\ge-r_0N`$, and

```math
\deg\mathfrak k_1\ge-\tfrac12r_0N. \tag{7}
```

**Conclusion.** By (a) and (b), inequality (5) reads

```math
\dim Z-\tfrac{n(n-1)}2\le Nr_++2\deg W_1-\deg\mathfrak k_1-\kappa. \tag{8}
```

With (6), (7) and $`\kappa\ge0`$ the right side is at most $`N(r_++\frac{r_0}2)=\frac{Nn}2\le\frac{n^2}2`$. This proves Theorem 3, and with Lemma 1 it proves Theorem 1. ∎

**Edge cases.** For $`n=1`$ the bound says $`d_1\le1/2`$, so $`d_1=0`$. If $`\phi\equiv0`$ on $`Z`$, then $`W_0=E`$, $`W_1=0`$, $`N=0`$ and the bound holds. Positivity of $`H`$ and distinctness of its eigenvalues are not used. Distinctness of the $`a_j`$ and of the $`b_j`$ is used.

**Remark (the nilpotent fibre gives no better constant).** For even $`n`$, $`\dim S=\frac{n(n-1)}2+\frac{n^2}2`$ exactly. Take a constant symmetric regular nilpotent matrix, which exists because every complex matrix is similar to a symmetric one. Let $`W`$ be its weight filtration. Its nonzero graded pieces have rank 1, $`r_0=0`$ and $`r_+=n/2`$. Consider all $`\phi`$ with $`B\in F^2\mathfrak p`$ and $`c_a\in W_1`$, for all filtrations in the $`O_n`$-orbit of $`W`$. They lie in $`S`$. For generic $`B`$ the matrix $`\phi`$ is regular nilpotent, so it determines the filtration. The dimension of the family is $`(\frac{n(n-1)}2-\mathrm{rk}F^0\mathfrak k)+\mathrm{rk}F^2\mathfrak p+n\cdot\frac n2`$. The skew centralizer of a regular symmetric nilpotent $`e`$ is zero, since the centralizer is spanned by the symmetric matrices $`e^i`$. So the ranks are equal by Section 4, and the dimension is as stated. This does not show that $`d_n`$ reaches $`n^2/2`$.

---

# Part II. Lower bound

Fix distinct real $`a_1\lt \dots\lt a_n`$, $`\Delta=\mathrm{diag}(a_j)`$, and consider $`H=cI+H_0`$ with both diagonal blocks of $`H_0`$ equal to $`\Delta`$ and

```math
D_{H_0}(x,y)=\prod_j[xy-1-a_j(x+y)]. \tag{9}
```

On $`y=x`$ this is $`\prod_j(x^2-2a_jx-1)`$, with roots $`a_j\pm\sqrt{1+a_j^2}`$. Both functions are strictly increasing in $`a_j`$ and they have opposite signs, so all $`2n`$ eigenvalues are distinct. They are the same for all $`H_0`$ with (9). So one $`c`$ makes all these $`H`$ positive definite, and $`D_H`$ is then the same for all. Therefore $`d_n`$ is at least the dimension of the set $`\mathcal C`$ of real $`C`$ for which $`H_0`$ satisfies (9). By (1), $`C\in\mathcal C`$ if and only if $`\Delta+C^T(xI-\Delta)^{-1}C`$ has the eigenvalues

```math
\ell_j(x)=\frac{a_jx+1}{x-a_j}=a_j+\frac{1+a_j^2}{x-a_j}. \tag{10}
```

Put $`\Lambda(x)=\mathrm{diag}(\ell_j(x))`$. Note $`\ell_j(i)=-i`$ for all $`j`$.

A *lattice* in $`\mathbb C((t))^n`$ is a $`\mathbb C[[t]]`$-submodule spanned by a basis. The dual of $`\mathcal L`$ is $`\{f:f\cdot g\in\mathbb C[[t]]\ \forall g\in\mathcal L\}`$.

## 6. From lattices to real matrices (after Section 7 of the proposers' note)

**Lemma 6.** Let $`t=x-i`$. Let $`\mathcal L\subset\mathbb C((t))^n`$ be a self-dual lattice with $`\Lambda\mathcal L\subset\mathcal L`$. There is a unique real rational $`V(x)`$ with poles only at $`\pm i`$, $`V(\infty)=I`$, $`V^TV=I`$ and $`V\,\mathbb C[[t]]^n=\mathcal L`$. The matrix $`C`$ with rows $`\sqrt{1+a_j^2}\,(V(a_j)^Te_j)^T`$ belongs to $`\mathcal C`$. Different lattices give different $`C`$ up to the signs of the rows of $`C`$. On the lattices between $`t^h\mathbb C[[t]]^n`$ and $`t^{-h}\mathbb C[[t]]^n`$ the map $`\mathcal L\mapsto C`$ is semialgebraic.

*Proof.* Choose $`h`$ with $`t^h\mathbb C[[t]]^n\subset\mathcal L\subset t^{-h}\mathbb C[[t]]^n`$. The residue of $`f\cdot g`$ is a perfect pairing on $`t^{-h}\mathbb C[[t]]^n/t^h\mathbb C[[t]]^n`$, of dimension $`2nh`$, and $`\mathcal L`$ is its own annihilator. So $`\mathcal L`$ has codimension $`nh`$ in $`t^{-h}\mathbb C[[t]]^n`$. Let $`\Gamma`$ be the real vector space of real rational column vectors with poles only at $`\pm i`$, of order at most $`h`$, bounded at $`\infty`$, whose expansion at $`i`$ lies in $`\mathcal L`$. Without the last condition the dimension is $`n(2h+1)`$. The condition costs at most $`2nh`$ real equations. So $`\dim\Gamma\ge n`$. For $`f,g\in\Gamma`$ the function $`f\cdot g`$ has no pole at $`i`$ by self-duality, none at $`-i`$ by conjugation, and is bounded at $`\infty`$. So it is constant. If $`f(\infty)=0`$, then $`f\cdot f=0`$, and $`f(x)=0`$ for real $`x`$. So evaluation at $`\infty`$ is injective, hence an isomorphism $`\Gamma\to\mathbb R^n`$. Let the columns of $`V`$ be the elements of $`\Gamma`$ with values $`e_1,\dots,e_n`$ at $`\infty`$. Then $`V^TV`$ is constant, equal to $`I`$. The lattice $`V\mathbb C[[t]]^n`$ is self-dual and lies in $`\mathcal L`$. Taking duals gives the other inclusion. Uniqueness holds since the columns of any such $`V`$ lie in $`\Gamma`$ (for a suitable $`h`$).

$`L(x)=V^T\Lambda V=V^{-1}\Lambda V`$ is regular at $`i`$ since $`\Lambda\mathcal L\subset\mathcal L`$, and at $`-i`$ by conjugation. $`L(\infty)=\Delta`$. The other poles are simple, at the $`a_j`$, with residue $`(1+a_j^2)V(a_j)^Te_je_j^TV(a_j)=c_jc_j^T`$, $`c_j^T`$ the $`j`$th row of $`C`$. So $`L(x)=\Delta+C^T(xI-\Delta)^{-1}C`$. It has the eigenvalues (10), so $`C\in\mathcal C`$.

If two lattices give the same $`C`$ up to signs of rows, they give the same $`L`$. Then $`V'V^T`$ commutes with $`\Lambda`$, whose entries are distinct, so it is diagonal. It is orthogonal and rational, so its entries are constants $`\pm1`$. At $`\infty`$ it is $`I`$. So $`V=V'`$ and $`\mathcal L=\mathcal L'`$. It remains to show that $`\mathcal L\mapsto C`$ is semialgebraic for fixed $`h`$. Put $`\mathcal V=t^{-h}\mathbb C[[t]]^n/t^h\mathbb C[[t]]^n`$, a complex vector space of dimension $`2nh`$. The lattices in question correspond to subspaces $`\mathcal L/t^h\mathbb C[[t]]^n`$ of dimension $`nh`$, so they are points of the Grassmannian $`\mathrm{Gr}(nh,\mathcal V)`$. Being stable under $`t`$ and $`\Lambda`$ and self-dual are algebraic conditions. On a standard affine chart of the Grassmannian the subspace is the kernel of a linear map $`\lambda:\mathcal V\to\mathbb C^{nh}`$ whose matrix has entries polynomial (of degree at most 1) in the chart coordinates. Write $`f=f_\infty+\sum_{k=1}^h(u_kt^{-k}+\bar u_k(t+2i)^{-k})`$ with $`f_\infty\in\mathbb R^n`$ and $`u_k\in\mathbb C^n`$. Then $`f\in\Gamma`$ means $`\lambda(f)=0`$. For given $`f_\infty`$ these are $`2nh`$ real linear equations for the $`2nh`$ real unknowns $`\mathrm{Re}\,u_k,\mathrm{Im}\,u_k`$. The homogeneous system ($`f_\infty=0`$) has only the zero solution, as shown above. So the system is square and invertible. By Cramer's rule the $`u_k`$ are rational functions, without poles on the set of these lattices, of the real and imaginary parts of the chart coordinates. The entries of $`C`$ are real linear functions of the $`u_k`$ and $`f_\infty`$. So $`\mathcal L\mapsto C`$ is semialgebraic, and it is continuous. ∎

## 7. The local problem is homogeneous

Near $`(x,y)=(i,-i)`$ put $`p=x+y`$ and $`q=xy-1`$. Both vanish there. $`x`$ and $`y`$ are the roots of $`z^2-pz+q+1=0`$, with discriminant $`-4`$ at $`p=q=0`$. So $`x=\frac12(p+\sqrt{p^2-4q-4})`$ and $`y=\frac12(p-\sqrt{p^2-4q-4})`$ are convergent power series in $`p,q`$. By (9) the branch $`y=\ell_j(x)`$ is the line $`q=a_jp`$.

Let $`p_j(t)=x+\ell_j(x)`$ at $`x=i+t`$. From (10), $`p_j=\frac{x^2+1}{x-a_j}=\frac{t(t+2i)}{i-a_j+t}`$. So $`p_j(0)=0`$ and $`p_j'(0)\neq0`$. Choose $`w_j(t)\in\mathbb C[[t]]`$ with $`w_j^2=p_j'`$, a unit. Define

```math
\theta:\mathbb C((s))^n\to\mathbb C((t))^n,\qquad (f_j(s))_j\mapsto(w_j(t)f_j(p_j(t)))_j .
```

**Lemma 7.** $`\theta`$ maps the self-dual $`\mathbb C[[s]]`$-lattices stable under $`s\Delta`$ injectively to self-dual $`\mathbb C[[t]]`$-lattices stable under $`\Lambda`$. It induces linear isomorphisms $`s^{-h}\mathbb C[[s]]^n/s^h\mathbb C[[s]]^n\to t^{-h}\mathbb C[[t]]^n/t^h\mathbb C[[t]]^n`$.

*Proof.* The last statement is clear since $`p_j`$ is a uniformizer and $`w_j`$ a unit. Let $`\mathcal M`$ be a self-dual $`\mathbb C[[s]]`$-lattice stable under $`s\Delta`$ and $`\mathcal L=\theta(\mathcal M)`$. $`\mathcal L`$ is stable under $`p=\mathrm{diag}(p_j)`$ and $`q=\mathrm{diag}(a_jp_j)`$. It is also stable under every power series in $`p,q`$, because monomials of degree at least $`2h`$ map $`t^{-h}\mathbb C[[t]]^n`$ into $`t^h\mathbb C[[t]]^n\subset\mathcal L`$. So it is stable under $`x-i=t`$ and under $`y=\Lambda`$. So $`\mathcal L`$ is a $`\mathbb C[[t]]`$-module between $`t^{\pm h}\mathbb C[[t]]^n`$, hence a lattice. For a lattice over $`\mathbb C[[t]]`$ the dual equals the annihilator for the pairing $`\mathrm{Res}_t\,f\cdot g\,dt`$, because the lattice is stable under $`t`$. The same holds for $`s`$. By change of variables $`\mathrm{Res}_t\sum_jw_j^2f_j(p_j)g_j(p_j)dt=\mathrm{Res}_s\sum_jf_jg_jds`$. So $`\theta`$ respects annihilators and $`\mathcal L`$ is self-dual. ∎

So it is enough to find a large family of self-dual lattices $`\mathcal M\subset\mathbb C((s))^n`$ with $`s\Delta\mathcal M\subset\mathcal M`$.

## 8. The count

Let $`m_1\le\dots\le m_n`$ be integers with $`m_j=-m_{n+1-j}`$ and $`m_{j+1}-m_j\le1`$. Put $`U=\mathrm{diag}(s^{m_j})`$, $`h=\max m_j`$, and let $`J`$ be the reversal matrix, $`J^2=I`$. Then $`U^TJU=J`$. The entry $`(p,q)`$ of a matrix has *weight* $`m_p-m_q`$. For $`d\in\mathbb Z`$ put

```math
k_d=\#\{p\lt q:m_p+m_q=d\},\qquad h_d=\#\{p\le q:m_p+m_q=d\}.
```

If $`JX`$ is skew (symmetric), then $`XJ=J(JX)J`$ is skew (symmetric) too. The entry $`(p,q)`$ of $`X`$ is the entry $`(p,n+1-q)`$ of $`XJ`$, and its weight is $`m_p+m_{n+1-q}`$. So the matrices $`X`$ of pure weight $`d`$ with $`JX`$ skew form a space of dimension $`k_d`$, and those with $`JX`$ symmetric one of dimension $`h_d`$.

**Lemma 8.** The self-dual lattices stable under $`s\Delta`$ contain a constructible family of complex dimension at least

```math
N_1(m)=\sum_{d\gt 0}\big(d\,k_d-(d-1)h_d\big).
```

*Proof.* Consider $`\mathcal M=gU\mathbb C[[s]]^n`$ with $`g\in GL_n(\mathbb C[[s]])`$, $`g^Tg=J`$. Its dual is $`(gU)^{-T}\mathbb C[[s]]^n=gJU^{-1}\mathbb C[[s]]^n=gUJ\mathbb C[[s]]^n=\mathcal M`$. So it is self-dual. It contains $`s^h\mathbb C[[s]]^n`$ and depends only on $`g`$ modulo $`s^{2h}`$. Let $`M_0\geq2h`$, $`M_0\ge1`$, and $`\mathcal G=\{g\in\mathrm{Mat}_n(\mathbb C[s]/s^{M_0}):g^Tg=J\}`$. It is a torsor under $`O_n(\mathbb C[s]/s^{M_0})`$, so it is smooth of dimension $`M_0\frac{n(n-1)}2`$. Every element lifts: if $`g^Tg=J(1+s^{M_0}\eta)`$, then $`J(1+s^{M_0}\eta)`$ is symmetric, and $`g(1+s^{M_0}\eta)^{-1/2}`$ is a lift, by the binomial series.

*Equations.* Put $`Y=g^{-1}\Delta g=Jg^T\Delta g`$. Then $`JY`$ is symmetric. $`s\Delta\mathcal M\subset\mathcal M`$ means that $`sU^{-1}YU`$ is integral, that is, the part of $`Y`$ of weight $`d`$ vanishes at the orders $`0,\dots,d-2`$, for every $`d\ge2`$. These are $`\sum_{d\ge2}(d-1)h_d`$ equations on $`\mathcal G`$. Let $`\mathcal Y`$ be their zero set.

*A solution.* By Lemma 9 below there is a constant matrix $`Y_0`$ with $`JY_0`$ symmetric, with characteristic polynomial $`\prod(z-a_j)`$, and with $`(Y_0)_{pq}=0`$ for $`p\gt q+1`$. Let $`v_j`$ be an eigenvector for $`a_j`$. Then $`v_j^TJv_k=0`$ for $`j\ne k`$, since $`JY_0`$ is symmetric. So $`v_j^TJv_j\ne0`$, and we may scale to $`v_j^TJv_j=1`$. Let $`P`$ have the columns $`v_j`$. $`P^TJP=I`$ and $`Y_0P=P\Delta`$. Put $`g_0=P^{-1}=P^TJ`$. Then $`g_0^{-1}\Delta g_0=Y_0`$. From $`P^{-1}=P^TJ`$ we get $`PP^TJ=I`$, so $`PP^T=J`$, and $`g_0^Tg_0=JPP^TJ=J`$. The nonzero entries of $`Y_0`$ have $`p\le q+1`$ and weight $`m_p-m_q\le m_{q+1}-m_q\le1`$ (or at most 0 when $`q=n`$ or $`p\le q`$). So $`g_0\in\mathcal Y`$.

*Dimension.* By Krull's theorem every component of $`\mathcal Y`$ through $`g_0`$ has dimension at least $`M_0\frac{n(n-1)}2-\sum_{d\ge2}(d-1)h_d`$. Two elements $`g,g'`$ give the same lattice if and only if $`g'=gR`$ with $`R^TJR=J`$ and $`U^{-1}RU`$ integral, that is, the part of $`R`$ of weight $`d`$ is divisible by $`s^d`$ for all $`d\gt 0`$. (The determinant of $`R`$ is $`\pm1`$, so $`U^{-1}RU`$ is then invertible over $`\mathbb C[[s]]`$.) Such $`R`$ modulo $`s^{M_0}`$ form an algebraic group. Its dimension is at most that of its tangent space at 1, which consists of $`X`$ with $`JX`$ skew and the same divisibility. As $`d\le2h\le M_0`$, this has dimension $`M_0\frac{n(n-1)}2-\sum_{d\gt 0}dk_d`$.

*The family is constructible.* The subspace $`\mathcal M/s^h\mathbb C[[s]]^n`$ of $`s^{-h}\mathbb C[[s]]^n/s^h\mathbb C[[s]]^n`$ is the image of $`\mathbb C[[s]]^n/s^{2h}\mathbb C[[s]]^n`$ under $`f\mapsto gUf`$. This linear map has a matrix with entries linear in the coefficients of $`g`$, and it has the constant rank $`nh`$, because $`\mathcal M`$ is self-dual. So $`g\mapsto\mathcal M`$ is a morphism from $`\mathcal G`$ to the Grassmannian of subspaces of dimension $`nh`$. By Chevalley's theorem the image of the closed set $`\mathcal Y`$ is constructible. Its dimension is at least the dimension of $`\mathcal Y`$ at $`g_0`$ minus the largest dimension of a fibre. Each fibre lies in one coset of the group above. So the dimension of the family is at least the difference of the two numbers, which is $`N_1(m)`$. ∎

**Lemma 9.** For all complex $`a_1,\dots,a_n`$ there is exactly one Toeplitz matrix $`Y_0`$ with entries $`1`$ at $`p=q+1`$, $`0`$ for $`p\gt q+1`$ and $`c_{q-p}`$ for $`q\ge p`$, with characteristic polynomial $`\prod(z-a_j)`$. $`JY_0`$ is symmetric.

*Proof.* Write $`Y(c)`$ for the Toeplitz matrix with parameters $`c=(c_0,\dots,c_{n-1})`$. The matrix $`\lambda Y(c)`$ has entries $`\lambda`$ below the diagonal and $`\lambda c_k`$ at $`(p,p+k)`$. Conjugation by $`\mathrm{diag}(\lambda^{-p})`$ multiplies the entry $`(p,q)`$ by $`\lambda^{q-p}`$, and it turns $`\lambda Y(c)`$ into $`Y(c')`$ with $`c'_k=\lambda^{k+1}c_k`$. So the sum $`\sigma_{k+1}`$ of the principal minors of size $`k+1`$ is weighted homogeneous of degree $`k+1`$, where $`c_k`$ has degree $`k+1`$. So $`\sigma_{k+1}=\gamma_kc_k+(\text{polynomial in }c_0,\dots,c_{k-1})`$. To find $`\gamma_k`$, set the other $`c`$ to zero. A product in a principal minor of size $`k+1`$ that is linear in $`c_k`$ uses one entry $`(p,p+k)`$ and $`k`$ entries $`1`$ below the diagonal, so it is the cycle on $`p,\dots,p+k`$ (for $`k=0`$ the single diagonal entry). There are $`n-k`$ such $`p`$, all with sign $`(-1)^k`$. So $`\gamma_k=(-1)^k(n-k)\neq0`$, and $`c_0,c_1,\dots,c_{n-1}`$ are determined one after the other. $`(JY_0)_{pq}`$ is the entry $`(n+1-p,q)`$ of $`Y_0`$, which depends only on $`p+q`$. So $`JY_0`$ is symmetric. ∎

**Proposition.** $`d_n\ge2N_1(m)`$.

*Proof.* By Lemmas 7 and 8 the self-dual $`\Lambda`$-stable lattices contain a constructible family of complex dimension at least $`N_1(m)`$. (The isomorphism of Lemma 7 between the finite dimensional quotients carries one Grassmannian to the other.) As a semialgebraic set it has real dimension at least $`2N_1(m)`$. By Lemma 6 it maps to $`\mathcal C`$ by a semialgebraic map which is injective up to finitely many signs, so dimension is preserved. ∎

## 9. Choice of weights

Let $`s_j`$ be the number of weights equal to $`j\ge0`$. Then $`\sum_{d\gt 0}k_d=\frac12(\binom n2-k_0)`$ by the symmetry $`m\mapsto-m`$. Also $`k_0=\binom{s_0}2+\sum_{j\gt 0}s_j^2`$, and $`h_d-k_d=s_{d/2}`$ for even $`d\gt 0`$ and $`0`$ for odd $`d`$. From $`N_1=\sum_{d\gt 0}k_d-\sum_{d\gt 0}(d-1)(h_d-k_d)`$ we get the formula of the note,

```math
2N_1=\binom n2-\binom{s_0}2-\sum_{j\gt 0}s_j^2-2\sum_{j\gt 0}(2j-1)s_j. \tag{11}
```

Let $`k=\lfloor\sqrt{(n-1)/2}\rfloor`$, $`s_j=2k+1-2j`$ for $`1\le j\le k`$, and $`s_0=n-2k^2`$. Since $`\sum_{j=1}^ks_j=k^2`$, the total is $`n`$. From $`2k^2\le n-1`$ and $`n\le2(k+1)^2`$ we get $`1\le s_0\le4k+2`$. So all levels $`-k,\dots,k`$ occur, and the gap condition of Section 8 holds. With $`u=s_j`$, which runs over the odd numbers $`1,3,\dots,2k-1`$, and $`2(2j-1)=4k-2u`$,

```math
\sum_{j=1}^k\big(s_j^2+2(2j-1)s_j\big)=\sum_u(4ku-u^2)=4k^3-\frac{k(4k^2-1)}3=\frac{8k^3+k}3 .
```

Also $`\binom{s_0}2\le(2k+1)(4k+1)=8k^2+6k+1`$. Since $`k\lt \sqrt{n/2}`$, we have $`\frac{8k^3}3\le\frac{2\sqrt2}3n^{3/2}`$, $`8k^2\le4n`$ and $`6k+\frac k3\le\frac{19}{3\sqrt2}\sqrt n\lt 4.48\,n`$. So

```math
2N_1\ge\frac{n^2}2-\frac n2-\frac{2\sqrt2}3n^{3/2}-4n-4.48n-1\ge\frac{n^2}2-\frac{2\sqrt2}3n^{3/2}-10n .
```

This proves Theorem 2. For $`n=1,2`$ all weights are 0 and the bound is trivial. ∎

**Remark (Jacobians are not a test of the dimension).** Along these families the derivative of $`C\mapsto D_H`$ has a kernel that is larger than the dimension of the family. In floating point, at one model for each of $`n=4`$ (weights $`-1,0,0,1`$), $`n=5`$ ($`-1,0,0,0,1`$), $`n=6`$ ($`-1,-1,0,0,1,1`$) and $`n=6`$ ($`-2,-1,0,0,1,2`$), the kernel has dimension 4, 10, 14 and 6, while $`2N_1=2,4,6,4`$. The numbers $`2N_1`$ are lower bounds for the dimension of the fibre. We do not claim that they equal it.

---

# 10. The residue criterion used in the point counts

The proofs above do not use this section. It justifies the way `verify.py` and `src/count4.c` count $`S`$.

**Lemma 10.** Let $`k`$ be a field, $`a_1,\dots,a_n\in k`$ distinct, $`B`$ a symmetric $`n\times n`$ matrix and $`c_a\in k^n`$. Put $`\phi_a=B+\sum_{b\ne a}\frac{c_bc_b^T}{a-b}`$. Then $`\phi(x)=B+\sum_a\frac{c_ac_a^T}{x-a}`$ is nilpotent over $`k(x)`$ if and only if $`B`$ is nilpotent and $`c_a^T\phi_a^kc_a=0`$ for all $`a`$ and $`0\le k\le n-1`$.

*Proof.* Near $`x=a`$ write $`\phi=\phi_a(x)+\frac{c_ac_a^T}{x-a}`$ with $`\phi_a(x)`$ regular at $`a`$ and $`\phi_a(a)=\phi_a`$. The matrix determinant lemma gives

```math
\det(yI-\phi)=\det(yI-\phi_a(x))-\frac{c_a^T\mathrm{adj}(yI-\phi_a(x))c_a}{x-a}.
```

So $`\chi(x,y)=\det(yI-\phi(x))`$ has at most simple poles in $`x`$, at the points $`a`$, with residue $`-\rho_a(y)`$, $`\rho_a(y)=c_a^T\mathrm{adj}(yI-\phi_a)c_a`$. It equals $`\det(yI-B)`$ at $`x=\infty`$. Hence

```math
\chi(x,y)=\det(yI-B)-\sum_a\frac{\rho_a(y)}{x-a}.
```

$`\phi`$ is nilpotent if and only if $`\chi=y^n`$, that is, $`B`$ is nilpotent and all $`\rho_a=0`$. As a power series in $`1/y`$, $`\rho_a(y)=\det(yI-\phi_a)\sum_{k\ge0}y^{-k-1}c_a^T\phi_a^kc_a`$. So $`\rho_a=0`$ if and only if $`c_a^T\phi_a^kc_a=0`$ for all $`k\ge0`$. By Cayley–Hamilton it is enough to have this for $`k\le n-1`$. ∎

For $`k=0`$ this says $`c_a\cdot c_a=0`$. The programs run over isotropic $`c_a`$, one $`B`$ from each orbit of the group generated by reflections, and test $`1\le k\le n-1`$.

---

# 11. What is new, what stays open

Together with the earlier bound, $`d_n\le\min\{(n-1)^2,\lfloor n^2/2\rfloor\}`$. The new bound is the smaller one for $`n\ge4`$. The exact value of $`d_n`$ and the order of $`\frac{n^2}2-d_n`$ stay open. The question asked only for the limit.

The wording of Leykin and Plaumann, arXiv 1212.3506, Theorem 1.3, that a polynomial in their class has only finitely many complex representations, does not contradict Part II. Its printed proof treats smooth curves. The curves (9) are singular at $`(\pm i,\mp i)`$, where all $`n`$ branches meet.

**Related work on symmetric pairs.** Hameister's thesis (The Hitchin fibration for symmetric pairs, University of Chicago, 2024) and arXiv 2407.00961 study the Hitchin map for symmetric pairs. The thesis takes curves of genus at least 2 and restricts its results to the regular locus. A word search of its full text and a reading of its Sections 1.1 and 1.4 found no bound for the dimension of a nilpotent fibre.
