# The gap to the many-probe power limit decays exactly like $`n^{-4/3}`$

## 0. Result

Notation of the problem: $`w(E)=1/(4\cosh^2(E/2))`$, $`d\nu=w\,dE`$, $`r(E)=(1,E)^\top`$, $`f_H=E-V`$, $`f_C=0`$, $`T_{ij}=|S_{ij}|^2`$. The numbers $`P_n`$ and $`P_\infty`$ are as in the problem.

**Theorem 1.** There are constants $`0\lt c\le C\lt \infty`$ with

```math
c\,n^{-4/3}\le P_\infty-P_n\le C\,n^{-4/3}\qquad\text{for all } n\ge1 .
```

Hence the limit in the question exists and

```math
\lim_{n\to\infty}\frac{-\log(P_\infty-P_n)}{\log n}=\frac43 .
```

**Theorem 2.** (a) For every fixed load $`V\gt 0`$ let $`P_n(V)`$ be the supremum at that load and $`P_\infty(V)=\sup_nP_n(V)`$. Then $`c_V n^{-4/3}\le P_\infty(V)-P_n(V)\le C_V n^{-4/3}`$ for all $`n\ge1`$.
(b) Theorem 1 stays true, with the same $`P_\infty`$, if $`S(E)`$ is restricted to real symmetric permutation matrices. It also stays true if $`(T_{ij}(E))`$ is allowed to be any measurable symmetric nonnegative matrix with row sums at most 1.

The earlier bounds were $`cn^{-3/2}\le P_\infty-P_n\le Cn^{-1/2}`$ (Zhang and Cui, the note attached to the proposal). Sections 1 and 2 re-derive, in our own words and with proofs, the facts from that note that are needed. Sections 3 and 4 are new.

Throughout, $`C,c\gt 0`$ are constants that may change from line to line. They depend only on $`V`$ (uniformly on compact subsets of $`(0,\infty)`$) and on parameters named explicitly. An affine function $`\alpha+\beta E`$ is called a drive.

**Symbols.** Some letters occur in only one section.

| Symbol | Meaning |
|---|---|
| $`L,K,M`$ | effective matrices of 1.1 ($`K`$ of the residual problem, $`M=M_{1-d}`$) |
| $`B(V,s),B_*(V)`$ | the scalar bound of 1.2 and its minimum over $`s`$ |
| $`a,b,x,z`$ | $`a=x+s`$, $`b=x-s`$, $`x=E-V`$, $`z=V+s`$, with $`b`$ as energy coordinate |
| $`W_i=\gamma_i+\beta_ib`$ | probe drives in the experiment with hot drive $`b`$ (trial drives in Section 3, minimizers in Section 4) |
| $`\Phi_i`$ | minimizing probe drives with hot drive $`a`$ (Section 4) |
| $`\mathcal A_j,\mathcal B_k`$ | drives of the two families of anchor (hub) probes (Sections 2, 3) |
| $`\mathcal E_m^\pm`$, $`m_*`$, $`\lambda=2^m`$ | energy cells, their number on each side, their scale (Section 3) |
| $`\mathsf t_1^\pm,\dots,\mathsf t_4,\Gamma`$ | design constants (Section 3) |
| $`D_i,D_m`$ | signed and absolute distance of hot and cold tile (Section 3) |
| $`U,U',U''`$, $`\delta`$ | link windows and their maximal width (Section 3) |
| $`\phi`$ | contact flow density (Section 3) |
| $`\mathsf S,Q`$ | slope cutoff $`\mathsf S=Qn\sqrt\varepsilon`$ and its factor (Section 4) |
| $`\varrho,\eta`$ | small parameters of the test function and of the steep probes (Section 4) |
| $`\Upsilon`$ | $`\max(\lvert\beta\rvert,\lvert1-\beta\rvert)`$ (Section 4) |
| $`\xi,\vartheta,\chi`$ | the three switches in the test function (Section 4) |
| $`C,c`$ | constants that may change from line to line |

## 1. Preliminaries

### 1.1 Effective matrices
Fix a device. For hot drive $`f`$ and cold drive $`0`$ the probe balances are the normal equations of the least-squares problem of minimizing

```math
\sum_{\{i,j\}}\int T_{ij}(u_i-u_j)^2d\nu,\qquad u_H=f,\ u_C=0,
```

over the affine probe drives. The sum runs over unordered pairs of terminals. A minimizer exists (finite-dimensional least squares), and its weighted edge differences are unique. So the hot current is $`J_H=Lf`$ with a symmetric matrix $`L\succeq0`$, and the minimum equals $`f^\top Lf`$. Here affine functions are identified with coefficient vectors.

Put $`d=T_{HC}`$, $`M_g=\int g\,rr^\top d\nu`$, $`M=M_{1-d}`$ and $`L=M_d+K`$. The matrix $`K`$ belongs to the *residual problem*, in which the pair $`HC`$ is left out. All minimizations, energies and flows below refer to the residual problem. Clearly $`K\succeq0`$. With all probe drives equal to $`f/2`$ the residual energy is $`\frac14\int f^2\sum_i(T_{Hi}+T_{Ci})d\nu\le\frac12f^\top Mf`$, because the row sums of $`T`$ are at most 1. So $`0\preceq K\preceq M/2`$.

### 1.2 The exact loss formula
Let $`V\gt 0`$, $`s\gt 0`$, $`x=E-V`$, $`a=x+s`$, $`b=x-s`$. The function $`b`$ is used as the energy coordinate. With $`z=V+s`$ we have $`b=E-z`$ and $`a=b+2s`$. Since $`a-b=2s`$ and $`a+b=2x`$, we have $`1^\top Kx=(a^\top Ka-b^\top Kb)/(4s)`$. Define

```math
B(V,s)=V\int\max\{x,\ a^2/(8s)\}\,d\nu .
```

The power is $`P=V\,1^\top Lx`$. Therefore

```math
B(V,s)-P=V\int\Big[\max\{x,\tfrac{a^2}{8s}\}-d\,x-(1-d)\tfrac{a^2}{8s}\Big]d\nu+\frac{V}{4s}\big[\ell_a+\ell_b\big],\tag{1}
```

```math
\ell_a=a^\top(M/2-K)a\ge0,\qquad \ell_b=b^\top Kb\ge0 .
```

All terms are nonnegative, so $`P\le B(V,s)`$. If $`d`$ takes only the values 0 and 1, the first integral is the integral of $`|x-a^2/(8s)|`$ over the set where $`d`$ differs from $`\mathbf 1_{\{x\gt a^2/(8s)\}}`$.

We have $`a^2-8sx=(b-b_1)(b-b_2)`$ with $`b_1=(2-\sqrt8)s\lt 0\lt b_2=(2+\sqrt8)s`$. So $`x\gt a^2/(8s)`$ exactly on $`I=\{b_1\lt b\lt b_2\}`$. We write $`I^c`$ for the complement.

### 1.3 The optimal $`s`$
For fixed $`V\gt 0`$ the map $`s\mapsto B(V,s)`$ is convex, since $`(x+s)^2/(8s)=(s+2x+x^2/s)/8`$ is convex in $`s`$. It is strictly convex, because for $`x\lt 0`$ the maximum is always the quadratic term and that term is strictly convex in $`s`$. The part $`x\lt 0`$ also makes $`B(V,s)\to\infty`$ as $`s\to0`$ and as $`s\to\infty`$, uniformly for $`V`$ in compact subsets of $`(0,\infty)`$. So there is a unique minimizer $`s(V)`$. As $`B`$ is jointly continuous, $`s(V)`$ and $`B_*(V)=\min_sB(V,s)`$ are continuous on $`(0,\infty)`$. Differentiation under the integral is allowed (ties are a null set and difference quotients are dominated by $`C(1+x^2)`$). It gives $`\int_{I^c}(1-x^2/s^2)d\nu=0`$ at $`s=s(V)`$. Since $`ab=x^2-s^2`$,

```math
\int_{I^c}ab\,d\nu=0\qquad\text{and hence}\qquad\int_{I^c}a\,d\nu=\frac1{2s}\int_{I^c}a^2d\nu\gt 0\qquad(s=s(V)).\tag{2}
```

### 1.4 The optimal load
Every device at load $`V\gt 0`$ has $`P\le B_*(V)`$, and $`V=0`$ gives $`P=0`$. Section 3 constructs, for each $`V\gt 0`$, devices whose power tends to $`B_*(V)`$. So $`P_\infty(V)=B_*(V)`$ and $`P_\infty=\sup_{V\gt 0}B_*(V)`$.

**Lemma 1.** $`\sup_VB_*(V)\gt 0.45\gt \pi^2/24`$. The supremum is attained. If $`B_*(V_k)\to P_\infty`$, then the $`V_k`$ stay in a compact subset of $`(0,\infty)`$ for large $`k`$.

*Proof.* First, $`B_*(V)\le B(V,1)\le V\int(|x|+(x+1)^2/8)d\nu\to0`$ as $`V\to0`$. Second, take $`s=V`$. Then $`x+s=E`$ and $`\max\{x,E^2/(8V)\}\le E^2/(8V)+(E-V)_+`$. With $`\int E^2d\nu=\pi^2/3`$ and $`w\le e^{-E}`$ we get $`B_*(V)\le\pi^2/24+Ve^{-V}`$. So $`\limsup_{V\to\infty}B_*(V)\le\pi^2/24\lt 0.4113`$. Third, for every real $`u`$ and every $`s\gt 0`$ bound the maximum by $`x`$ for $`E\gt u`$ and by the quadratic term for $`E\lt u`$. With $`m_k=\int_{E\lt u}x^kd\nu`$ and $`sm_0+m_2/s\ge2\sqrt{m_0m_2}`$,

```math
B_*(V)\ge V\Big[\int_{E\gt u}x\,d\nu+\tfrac14m_1+\tfrac14\sqrt{m_0m_2}\Big].
```

Take $`V=15/8`$ and $`e^{-u}=1/10`$. The integrals are elementary: $`\int_{E\gt u}d\nu=1/11`$, $`\int_{E\gt u}E\,d\nu=u/11+\log(1.1)`$, $`\int_{E\gt u}E^2d\nu=u^2/11+2u\log(1.1)-2\,\mathrm{Li}_2(-1/10)`$. The right side is larger than $`0.45`$ (about $`0.4503`$). The program `verify.py` confirms this with rational interval arithmetic. The remaining statements follow from continuity. $`\square`$

### 1.5 Two dual bounds
*Trial drives.* For any affine probe drives $`W_i`$, with $`W_H=b`$ and $`W_C=0`$, we have $`\ell_b=b^\top Kb\le\sum_{\{i,j\}}\int T_{ij}(W_i-W_j)^2d\nu`$.

*Trial flows.* Let $`\varphi_{ij}=-\varphi_{ji}`$ be flow densities that vanish where $`T_{ij}=0`$, with no flow on $`HC`$, and with zero total moments at every probe, $`\sum_j\int\varphi_{ij}\,r\,d\nu=0`$. From $`T u^2\ge2\varphi u-\varphi^2/T`$ on each pair, and from the balances at the probes,

```math
a^\top Ka\ \ge\ 2\int a\sum_j\varphi_{Hj}\,d\nu-\sum_{\{i,j\}}\int\frac{\varphi_{ij}^2}{T_{ij}}d\nu .\tag{3}
```

## 2. Links and planar statics
This is the idea behind the construction. Two drives $`W=\gamma+\beta b`$ and $`W'=\gamma'+\beta'b`$ with $`\beta\ne\beta'`$ are equal at exactly one energy $`e`$. A flow between the two probes that is concentrated at $`e`$ carries the moments $`\varphi(1,e)`$, and it costs nothing in $`\ell_b`$. In the plane of the points $`(\beta,\gamma)`$ the vector $`(1,-e)`$ is parallel to the segment that joins the two points. So flows at crossing energies are central forces in a planar truss. The solvability conditions are zero total force and zero torque. If $`\rho_i=(\rho_i^0,\rho_i^1)`$ is the load at probe $`i`$ and $`\rho\cdot W:=\rho^0\gamma+\rho^1\beta`$, they read $`\sum_i\rho_i=0`$ and $`\sum_i\rho_i\cdot W_i=0`$. Two hubs $`j,k`$ resolve every balanced load system:

**Lemma 2 (two hubs).** Let $`W_i`$ $`(i=1,\dots,q)`$, $`\mathcal A`$ and $`\mathcal B`$ be affine functions of $`b`$. Let $`W_i(e_i)=\mathcal A(e_i)`$, $`W_i(e_i')=\mathcal B(e_i')`$ with $`e_i\ne e_i'`$, and let $`\mathcal A-\mathcal B=\Lambda_0(b-e_*)`$ with $`\Lambda_0\neq0`$. Let $`\rho_i\in\mathbb R^2`$ satisfy $`\sum_i\rho_i=0`$ and $`\sum_i\rho_i\cdot W_i=0`$. Put

```math
x_i=\frac{\rho_i^0e_i'-\rho_i^1}{e_i'-e_i},\qquad y_i=\frac{\rho_i^1-\rho_i^0e_i}{e_i'-e_i},\qquad \zeta=\sum_ix_i .
```

Then $`\rho_i=x_i(1,e_i)+y_i(1,e_i')`$ for each $`i`$, $`\sum_ix_i(1,e_i)=\zeta(1,e_*)`$ and $`\sum_iy_i(1,e_i')=-\zeta(1,e_*)`$.

*Proof.* The first identity is a direct check. Let $`R=\sum_ix_i(1,e_i)`$ and $`R'=\sum_iy_i(1,e_i')`$. Then $`R+R'=\sum\rho_i=0`$. Also $`R\cdot\mathcal A+R'\cdot\mathcal B=\sum_i[x_i\mathcal A(e_i)+y_i\mathcal B(e_i')]=\sum_i[x_iW_i(e_i)+y_iW_i(e_i')]=\sum_i\rho_i\cdot W_i=0`$. So $`R\cdot(\mathcal A-\mathcal B)=\Lambda_0(R^1-e_*R^0)=0`$, that is $`R=R^0(1,e_*)`$ with $`R^0=\zeta`$. $`\square`$

So the loads can be sent from each $`i`$ to the hubs ($`x_i`$ at energy $`e_i`$ to hub $`\mathcal A`$, $`y_i`$ at energy $`e_i'`$ to hub $`\mathcal B`$), and what arrives at $`\mathcal A`$ is passed to $`\mathcal B`$ at the single energy $`e_*`$.

## 3. Upper bound: a device with gap $`O(n^{-4/3})`$
Fix $`V\gt 0`$ and $`s=s(V)`$. All energies are written in the coordinate $`b`$, so $`r`$ is replaced by $`(1,b)^\top`$. This is an invertible linear change of the two balances. The weight is $`w=w(b+z)`$. Let $`N`$ be a large integer. Fixed positive design constants are $`\mathsf t_1^\pm,\mathsf t_2^\pm,\mathsf t_3,\mathsf t_4,\Gamma`$. Put $`\lambda=2^m`$ for $`m=0,1,2,\dots`$.

### 3.1 Cells, tiles and contact probes
Let $`m_*`$ be the least integer with $`X:=8(2^{m_*}-1)\ge2\log N`$. For $`0\le m\lt m_*`$ and each sign take the cells

```math
\mathcal E_m^+=\big(b_2+8(2^m-1),\,b_2+8(2^{m+1}-1)\big],\qquad \mathcal E_m^-=\big[b_1-8(2^{m+1}-1),\,b_1-8(2^m-1)\big).
```

They have length $`8\lambda`$ and fill $`X_0=[b_1-X,b_1)\cup(b_2,b_2+X]`$. The rest of $`I^c`$ is the *tail*. On a cell

```math
c\lambda\le|b|\le C\lambda,\qquad w\le Ce^{-8\lambda},\tag{4}
```

because $`w(E)\le e^{-|E|}`$. By minimality of $`m_*`$, $`\lambda\le2^{m_*-1}\le1+\frac14\log N`$.

Cut each cell into $`R_m=\lceil \mathsf t_1^\pm N^{1/3}/\lambda\rceil`$ equal blocks and each block into $`2q_m`$ equal tiles, $`q_m=\lceil \mathsf t_2^\pm N^{2/3}e^{-\lambda/4}\rceil`$. Let $`D_m=4\lambda/R_m`$ be half the block length and $`\tau_m=D_m/q_m`$ the tile width. Since $`\lambda\le1+\frac14\log N`$, both arguments of the ceilings are at least 1 for large $`N`$, and

```math
c\lambda^2N^{-1/3}\le D_m\le C\lambda^2N^{-1/3},\qquad c\lambda^2e^{\lambda/4}N^{-1}\le\tau_m\le C\lambda^2e^{\lambda/4}N^{-1}.\tag{5}
```

In particular $`\max_mD_m\to0`$.

In a block let $`u_1\lt \dots\lt u_{2q}`$ be the tile midpoints, so $`u_{l+q}=u_l+D_m`$. For each $`l\le q`$ use two *contact probes*:

* type $`+`$: hot tile $`l+q`$, cold tile $`l`$, $`h=u_{l+q}`$, $`k=u_l`$, $`D=h-k=D_m`$,
* type $`-`$: hot tile $`l`$, cold tile $`l+q`$, $`h=u_l`$, $`k=u_{l+q}`$, $`D=h-k=-D_m`$.

On its hot tile the probe is exchanged with $`H`$, on its cold tile with $`C`$. Every tile of $`X_0`$ is the hot tile of exactly one probe and the cold tile of exactly one other probe. The trial drive of the probe is

```math
W_i(b)=p_i(b-k_i),\qquad p_i=h_i/D_i,\qquad\text{so } W_i(h_i)=h_i,\ W_i(k_i)=0 .
```

By (4) and (5), $`|p_i|\le CN^{1/3}/\lambda`$. The number of contact probes in a cell is $`2q_mR_m\le CNe^{-\lambda/4}/\lambda`$, so the total is at most $`CN`$. The *class* of a contact probe is the triple (sign of the cell, $`m`$, type).

### 3.2 Anchor probes and crossings
Choose $`\alpha_A\lt \alpha_B`$ in $`I`$ and $`\varsigma\gt 0`$ with $`\alpha_B-\alpha_A\gt 4\varsigma`$ and $`[\alpha_A-\varsigma,\alpha_B+\varsigma]\subset I`$. Put $`\alpha_M=(\alpha_A+\alpha_B)/2`$. The three zones $`Z_A,Z_M,Z_B`$ are the closed intervals of half-width $`\varsigma`$ about $`\alpha_A,\alpha_M,\alpha_B`$. They are disjoint and lie in $`I`$. Let $`N'=\lceil \mathsf t_3N\rceil`$ and $`\Lambda=\Gamma N^{1/3}`$. Add $`2N'`$ *anchor probes*, which have no contact with $`H`$ or $`C`$. Their trial drives are, for $`j,k=1,\dots,N'`$,

```math
\mathcal A_j(b)=\Lambda(b-\kappa_j),\quad \kappa_j=\alpha_A+\varsigma\Big(\frac{j-1/2}{N'}-\frac12\Big),\qquad \mathcal B_k(b)=-\Lambda(b-\kappa_k'),\quad \kappa_k'=\alpha_B+\varsigma\Big(\frac{k-1/2}{N'}-\frac12\Big).
```

Let $`e_{ij}`$ be the crossing of $`W_i`$ with $`\mathcal A_j`$, $`e_{ik}'`$ the crossing of $`W_i`$ with $`\mathcal B_k`$, and $`e_{jk}''=(\kappa_j+\kappa_k')/2`$ the crossing of $`\mathcal A_j`$ with $`\mathcal B_k`$.

**Lemma 3.** If $`\Gamma`$ is large enough (depending on $`V`$ and the other design constants) and then $`N`$ is large enough, the following hold.
(i) $`|e_{ij}-\kappa_j|\le\varsigma/4`$ and $`|e'_{ik}-\kappa'_k|\le\varsigma/4`$.
(ii) For fixed $`i`$, the points $`e_{ij}`$ with different $`j`$ are at least $`c/N`$ apart. The same holds for $`e'_{ik}`$ with different $`k`$.
(iii) For fixed $`j`$, the points $`e_{ij}`$ with different $`i`$ of one class are at least $`c/(\Gamma N)`$ apart. The same holds for $`e'_{ik}`$ with $`k`$ fixed.

*Proof.* For $`\kappa\in I`$ we have $`|W_i(\kappa)|=|h_i||\kappa-k_i|/D_m\le C\lambda^2/(c\lambda^2N^{-1/3})`$. So there is $`Y`$ with $`|W_i(\kappa)|\le YN^{1/3}`$ and $`|p_i|\le YN^{1/3}`$ for all $`i`$ and all $`\kappa\in I`$. From $`\Lambda(e-\kappa)=W_i(\kappa)+p_i(e-\kappa)`$ we get

```math
e_{ij}-\kappa_j=\frac{W_i(\kappa_j)}{\Lambda-p_i},\qquad e_{ik}'-\kappa_k'=-\frac{W_i(\kappa_k')}{\Lambda+p_i}.\tag{6}
```

Both are at most $`Y/(\Gamma-Y)\le\varsigma/4`$ in absolute value for large $`\Gamma`$. This is (i).

(ii) $`e_{ij}=(\Lambda\kappa_j-p_ik_i)/(\Lambda-p_i)`$. So consecutive points differ by $`\frac{\varsigma}{N'}\frac{\Lambda}{\Lambda-p_i}\ge\frac{\varsigma}{2N'}`$ if $`\Gamma\ge Y`$. The other case is the same with $`\Lambda+p_i`$.

(iii) Insert $`k_i=h_i-D_i`$ into (6). With $`\sigma=1`$ for the anchors $`\mathcal A_j`$ and $`\sigma=-1`$ for the anchors $`\mathcal B_k`$, and with $`\kappa`$ the root of the anchor, the shift is $`F(h_i)`$ where

```math
F(h)=\frac{\sigma h(\kappa+D-h)}{\Lambda D-\sigma h},\qquad F'(h)=\sigma\,\frac{(\kappa+D-2h)(\Lambda D-\sigma h)+\sigma h(\kappa+D-h)}{(\Lambda D-\sigma h)^2}.
```

Within one class $`D=\pm D_m`$ is constant and $`h`$ varies in one cell. For large $`N`$ we claim $`|\kappa+D-2h|\ge|h|\ge c\lambda`$, with constant sign on the cell. In a $`+`$ cell $`h\gt b_2`$, and $`b_2-\kappa`$ is bounded below by a positive constant, so $`2h-\kappa-D\ge h+(b_2-\kappa)-D_m\ge h`$. In a $`-`$ cell $`h\lt b_1\lt 0`$ and $`\kappa-b_1`$ is bounded below by a positive constant, so $`\kappa+D-2h\ge|h|+(\kappa-b_1)-D_m\ge|h|`$. By (5), $`\Lambda D_m\ge c\Gamma\lambda^2`$. For large $`\Gamma`$ this gives $`|h|\le\Lambda D_m/2`$ and makes the second term of the numerator, which is at most $`C\lambda^2\le C'\Lambda D_m/\Gamma`$, at most half of the first, which is at least $`c\lambda\Lambda D_m/2`$. So $`F'`$ has constant sign on the cell and

```math
|F'|\ge\frac{c\lambda\,\Lambda D_m}{(2\Lambda D_m)^2}\ge\frac{c\lambda}{\Lambda D_m}\ge\frac{c}{\Gamma\lambda}.
```

The numbers $`h_i`$ in one class are distinct tile midpoints, so they are at least $`\tau_m\ge c\lambda^2/N`$ apart. So the crossings are at least $`c\lambda/(\Gamma N)`$ apart. $`\square`$

Only the conclusions (i) to (iii), the disjointness of the three crossing ranges and their inclusion in $`I`$ are used below. The two anchor families may have different zone widths. The program `verify.py` uses such a tuned choice and checks these conclusions directly at each size.

### 3.3 The windows and the scattering matrix
Let $`\delta=\mathsf t_4N^{-4/3}`$. Cut the line into half-open cells $`G`$ of length $`\delta`$. By Lemma 3, for large $`N`$:

* a contact probe $`i`$ has at most one $`e_{ij}`$ in a given $`G`$,
* for a given $`G`$ and $`j`$, the contact probes $`i`$ with $`e_{ij}\in G`$ belong to different classes.

For each pair $`(G,j)`$ divide $`G`$ into consecutive intervals $`U_{ij}`$, one for each $`i`$ with $`e_{ij}\in G`$, with lengths

```math
|U_{ij}|=\delta\,\frac{e^{-\lambda_i/4}}{\sum_{i':\,e_{i'j}\in G}e^{-\lambda_{i'}/4}},
```

where $`\lambda_i`$ is the $`\lambda`$ of the cell of $`i`$. These lengths add up to $`\delta`$. The probes $`i'`$ in the denominator belong to different classes, and there are four classes for each $`m`$. So the denominator is at most $`4\sum_{m\ge0}e^{-2^m/4}\lt 8`$. It is at least $`e^{-\lambda_i/4}`$, because $`i'=i`$ occurs. Hence

```math
U_{ij}\subset[e_{ij}-\delta,e_{ij}+\delta],\qquad \delta e^{-\lambda_i/4}/8\le|U_{ij}|\le\delta .\tag{7}
```

Define $`U'_{ik}`$ in the same way from $`e'_{ik}`$. Let $`U''_{jk}=[e''_{jk}-\delta/2,e''_{jk}+\delta/2]`$. By Lemma 3(i) and $`|\kappa_j-\alpha_A|\le\varsigma/2`$, the windows $`U,U'',U'`$ lie in $`Z_A,Z_M,Z_B`$ for large $`N`$.

The scattering matrix is a permutation matrix at each energy:

* on $`I`$ and on the tail, $`H`$ and $`C`$ are exchanged,
* on $`X_0`$, $`H`$ is exchanged with the probe whose hot tile contains $`b`$, and $`C`$ with the probe whose cold tile contains $`b`$,
* on $`U_{ij}`$ the probes $`i`$ and $`j`$ are exchanged, on $`U'_{ik}`$ the probes $`i`$ and $`k`$, on $`U''_{jk}`$ the anchors $`j`$ and $`k`$,
* every terminal not named at that energy is reflected.

*This is consistent.* On $`X_0`$ the two contact probes are different and there are no links. In $`Z_A`$, at a given energy in the cell $`G`$, probe $`i`$ takes part in at most one pair because only one $`j`$ has $`e_{ij}\in G`$. Anchor $`j`$ takes part in at most one pair because the $`U_{ij}`$ in $`G`$ are disjoint for fixed $`j`$. $`Z_B`$ is the same. In $`Z_M`$, for fixed $`j`$ the points $`e''_{jk}`$ with different $`k`$ are at least $`\varsigma/(2N')\gt \delta`$ apart, and the same holds for fixed $`k`$. So each anchor takes part in at most one pair there. So at each energy $`S`$ is the matrix of an involution. It is real, symmetric and orthogonal, and piecewise constant in $`E`$.

The number of probes is at most $`C_1N`$.

### 3.4 The loss $`\ell_b`$
Use the trial drives. *Contacts.* On the hot tile $`b-W_i=(1-p_i)(b-h_i)`$, on the cold tile $`W_i=p_i(b-k_i)`$. Both slopes are at most $`CN^{1/3}/\lambda`$ in absolute value. A tile costs at most $`C\lambda^{-2}N^{2/3}\tau_m^3e^{-8\lambda}`$. The tile widths in a cell add up to $`8\lambda`$. So by (5) the contacts cost at most

```math
C\sum_m\lambda^{-1}N^{2/3}\tau_m^2e^{-8\lambda}\le CN^{-4/3}\sum_m\lambda^3e^{\lambda/2-8\lambda}\le CN^{-4/3}.
```

*Links.* On each window the drive difference is at most $`(2\Lambda)\cdot\delta`$ in absolute value, up to a constant, and the window has length at most $`\delta`$. There are at most $`CN^2`$ windows. The cost is at most $`CN^2\Lambda^2\delta^3\le CN^{2+2/3-4}=CN^{-4/3}`$. So $`\ell_b\le CN^{-4/3}`$.

### 3.5 The loss $`\ell_a`$
We build a trial flow for (3). On $`X_0`$ let $`\phi=\frac a2+\theta b`$ with a number $`\theta`$ to be chosen. The flow from $`H`$ into the hot probe is $`\phi`$, and the flow from the cold probe into $`C`$ is $`\phi`$. The load of contact probe $`i`$ is

```math
\rho_i=\int_{\text{hot tile of }i}\phi\,(1,b)\,d\nu-\int_{\text{cold tile of }i}\phi\,(1,b)\,d\nu .
```

*Force.* $`\sum_i\rho_i=\int_{X_0}\phi(1,b)d\nu-\int_{X_0}\phi(1,b)d\nu=0`$.

*Torque.* $`\Theta:=\sum_i\rho_i\cdot W_i=\sum_i\big[\int_{\rm hot}\phi W_id\nu-\int_{\rm cold}\phi W_id\nu\big]=\int_{X_0}\phi b\,d\nu+\mathcal R`$, where

```math
\mathcal R=\sum_i\Big[\int_{\rm hot}\phi(W_i-b)d\nu-\int_{\rm cold}\phi W_id\nu\Big].
```

Here $`W_i-b`$ and $`W_i`$ are multiples, by at most $`CN^{1/3}/\lambda`$, of the distance to the tile midpoint. The derivative of $`\phi w`$ is at most $`C(1+|\theta|)\lambda e^{-8\lambda}`$ on the cell, because $`|w'|\le w`$. So each tile contributes at most $`C(1+|\theta|)N^{1/3}\tau_m^3e^{-8\lambda}`$, and $`|\mathcal R|\le C(1+|\theta|)N^{1/3}\sum_m\lambda\tau_m^2e^{-8\lambda}\le C(1+|\theta|)N^{-5/3}`$. By (2),

```math
\int_{X_0}ab\,d\nu=-\int_{\rm tail}ab\,d\nu=O(N^{-2}\log^2N),
```

since $`w\le Ce^{-|b|}`$ and $`|b|\ge2\log N`$ on the tail. The torque is affine in $`\theta`$, so

```math
\Theta=\Theta_0+\theta\Theta_1,\qquad \Theta_0=O(N^{-5/3}),\qquad \Theta_1=\int_{X_0}b^2d\nu+O(N^{-5/3})\ge c .
```

Choose $`\theta=-\Theta_0/\Theta_1=O(N^{-5/3})`$. Then $`\Theta=0`$ exactly.

*Size of the loads.* Hot and cold tile differ by a shift of $`D_m`$ inside one cell. So (4) gives

```math
|\rho_i|\le C\tau_mD_m\lambda^2e^{-8\lambda}.\tag{8}
```

*Link flows.* For each of the $`N'^2`$ hub pairs $`(j,k)`$ apply Lemma 2 with $`\mathcal A=\mathcal A_j`$, $`\mathcal B=\mathcal B_k`$. This is allowed, since $`\mathcal A_j-\mathcal B_k=2\Lambda(b-e''_{jk})`$ and $`e'_{ik}-e_{ij}\ge2\varsigma`$. It gives $`x_i^{jk},y_i^{jk},\zeta^{jk}`$ with $`|x_i^{jk}|+|y_i^{jk}|\le C|\rho_i|`$. Take the average over all hub pairs. The averaged flow sends

```math
\bar x_{ij}=N'^{-2}\sum_kx_i^{jk}\ \ (i\to j\text{ at }e_{ij}),\quad \bar y_{ik}=N'^{-2}\sum_jy_i^{jk}\ \ (i\to k\text{ at }e'_{ik}),\quad \bar\zeta_{jk}=N'^{-2}\zeta^{jk}\ \ (j\to k\text{ at }e''_{jk}).
```

It balances the loads at all contact probes and is balanced at all anchors, because this holds for every hub pair separately. Moreover

```math
|\bar x_{ij}|,|\bar y_{ik}|\le C|\rho_i|/N,\qquad |\bar\zeta_{jk}|\le CN^{-2}\sum_i|\rho_i| .\tag{9}
```

*Flows inside a window.* Let a window $`U`$ have centre $`c_U`$ and length $`|U|`$, and lie within $`\delta`$ of $`e`$. The density $`\frac1w\big(\frac{\varphi}{|U|}+\omega(b-c_U)\big)`$ with $`\omega=12\varphi(e-c_U)/|U|^3`$ has zeroth moment $`\varphi`$ and first moment $`\varphi e`$ with respect to $`d\nu`$. On the zones $`w`$ is bounded below. The cost $`\int\varphi_{ij}^2/T_{ij}\,d\nu`$ is at most

```math
C\frac{\varphi^2}{|U|}\Big(1+\frac{12(e-c_U)^2}{|U|^2}\Big)\le C\varphi^2\frac{\delta^2}{|U|^3}.
```

*Cost of the links.* For $`i`$ in the cell with parameter $`\lambda`$, (7) gives $`\delta^2/|U|^3\le C\delta^{-1}e^{3\lambda/4}`$. There are at most $`CNe^{-\lambda/4}/\lambda`$ such $`i`$ and $`N'\le CN`$ anchors of each kind. By (8), (9) and (5) the links between contact probes and anchors cost at most

```math
C\sum_m\frac{Ne^{-\lambda/4}}{\lambda}\cdot N\cdot\frac{(\tau_mD_m\lambda^2e^{-8\lambda})^2}{N^2}\cdot\frac{e^{3\lambda/4}}{\delta}\le CN^{4/3}\cdot N^{-2-2/3}\sum_m\lambda^{11}e^{\lambda-16\lambda}\le CN^{-4/3}.
```

Next, $`\sum_i|\rho_i|\le C\sum_m\lambda D_m\lambda^2e^{-8\lambda}\le CN^{-1/3}`$, because the tile widths in a cell add up to $`8\lambda`$. So $`|\bar\zeta_{jk}|\le CN^{-7/3}`$. The links between anchors cost at most $`CN^2\cdot N^{-14/3}/\delta\le CN^{-4/3}`$.

*Conclusion.* In (3) the terms with $`H`$ and $`C`$ give

```math
2\int_{X_0}a\phi\,d\nu-2\int_{X_0}\phi^2d\nu=\frac12\int_{X_0}a^2d\nu-2\theta^2\int_{X_0}b^2d\nu .
```

Here $`M=M_{\mathbf 1_{X_0}}`$, so $`\frac12\int_{X_0}a^2d\nu=\frac12a^\top Ma`$. Hence $`\ell_a\le2\theta^2\int b^2d\nu+CN^{-4/3}\le CN^{-4/3}`$.

### 3.6 The gap
In (1), $`d`$ differs from $`\mathbf 1_I`$ only on the tail. That term is at most $`C\int_{\rm tail}(1+b^2)d\nu=O(N^{-2}\log^2N)`$. Together, $`B_*(V)-P\le CN^{-4/3}`$ for a device with at most $`C_1N`$ probes. Unused probes can be left isolated, so $`P_n(V)`$ is nondecreasing in $`n`$. With $`N=\lfloor n/C_1\rfloor`$ we get $`B_*(V)-P_n(V)\le Cn^{-4/3}`$ for large $`n`$. This also proves $`P_\infty(V)=B_*(V)`$. With $`V`$ a maximizer of $`B_*`$ (Lemma 1), $`P_\infty-P_n\le P_\infty-P_n(V)\le Cn^{-4/3}`$. For the finitely many smaller $`n`$ enlarge $`C`$. All matrices used are symmetric permutation matrices. $`\square`$

## 4. Lower bound: no device has gap $`o(n^{-4/3})`$
Only $`T_{ij}=T_{ji}\ge0`$ and $`\sum_jT_{ij}\le1`$ are used.

### 4.1 Setup
Suppose $`\liminf_n n^{4/3}(P_\infty-P_n)=0`$. Then along a subsequence of $`n\to\infty`$ there are devices with at most $`n`$ probes and loads $`V\gt 0`$ with $`P_\infty-P=o(n^{-4/3})`$ (choose $`P\ge P_n-n^{-2}`$). Put

```math
\varepsilon=\max\{P_\infty-P,\ n^{-2}\}=o(n^{-4/3}).
```

Since $`P\le B_*(V)\le P_\infty`$, Lemma 1 lets us pass to a further subsequence with $`V\to V_0\in(0,\infty)`$. Take $`s=s(V)\to s_0=s(V_0)\gt 0`$. By (1),

```math
\ell_a+\ell_b\le C\varepsilon,\qquad\int|d-\mathbf 1_I|\,\frac{|(b-b_1)(b-b_2)|}{8s}\,d\nu\le C\varepsilon.\tag{10}
```

For the second bound note that the bracket in (1) equals $`|d-\mathbf 1_I|\,|x-a^2/(8s)|`$ for every $`d\in[0,1]`$. (For Theorem 2(a) fix $`V`$ and replace $`P_\infty,P_n`$ by $`B_*(V),P_n(V)`$. Nothing else changes.)

Let $`\Phi_i`$ and $`W_i`$ be minimizing drives of the residual problem with hot drives $`a`$ and $`b`$. Write $`W_i=\gamma_i+\beta_ib`$, $`W_H=b`$, $`W_C=0`$. Let $`\langle g,h\rangle_T=\sum\int T_{ij}(g_i-g_j)(h_i-h_j)d\nu`$ over all unordered pairs except $`HC`$, and $`\|g\|_T^2=\langle g,g\rangle_T`$. Then $`\|W\|_T^2=\ell_b\le C\varepsilon`$.

**The current $`J=1^\top Ka`$ has a positive limit.** By Cauchy–Schwarz for $`M/2-K\succeq0`$, $`|J-\frac12\int(1-d)a\,d\nu|\le C\sqrt{\ell_a}\to0`$. By (10), $`\int|d-\mathbf 1_I||a|d\nu\to0`$. To see this, split at $`|(b-b_1)(b-b_2)|\lt \eta'`$. That set has $`\int|a|d\nu\le C\sqrt{\eta'}`$, and on its complement $`|a|\le C_{\eta'}|(b-b_1)(b-b_2)|`$. So $`J\to\frac12\int_{I_0^c}a\,d\nu\gt 0`$ by (2), where $`I_0`$ and $`a`$ belong to $`V_0,s_0`$. We now show $`J\to0`$, a contradiction.

### 4.2 Testing the balances
Let $`g`$ assign to each probe an affine function $`g_i`$, and let $`g_H=1`$, $`g_C=0`$. The balances of $`\Phi`$ give $`J=\langle\Phi,g\rangle_T`$. Let $`\Phi^0`$ have probe drives $`a/2`$ and the terminal values of $`\Phi`$. Since $`\Phi`$ is a minimizer, $`\|\Phi-\Phi^0\|_T^2=\|\Phi^0\|_T^2-\|\Phi\|_T^2\le\frac12a^\top Ma-a^\top Ka=\ell_a`$. So

```math
|J|\le\frac12\sum_i\int|a|\big(T_{Hi}|1-g_i|+T_{Ci}|g_i|\big)d\nu+C\sqrt\varepsilon\,\|g\|_T .\tag{11}
```

### 4.3 The test function
Let $`Q\ge2`$, $`0\lt \varrho\le1/16`$ and $`0\lt \eta\lt 1`$ be fixed for the moment. Put

```math
\mathsf S=Qn\sqrt\varepsilon\ \ (\ge Q\ge2),\qquad \Delta=n^{-4/3}.
```

For $`(\beta,\gamma)\in\mathbb R^2`$ let $`\Upsilon=\max(|\beta|,|1-\beta|)\ge\frac12`$, $`\mu=|\gamma|/\Upsilon`$ and $`W=\gamma+\beta b`$. For $`\gamma\ne0`$ let

```math
h_1=\frac{(1-\beta)W}{\gamma}=(1-\beta)+\frac{\beta(1-\beta)}{\gamma}b,\qquad\text{so that}\qquad 1-h_1=-\frac{\beta(b-W)}{\gamma}.\tag{12}
```

Let $`\xi(\mu)`$ be 0 for $`\mu\le\varrho`$, 1 for $`\mu\ge2\varrho`$, linear between. Let $`\vartheta(\beta)`$ be 0 for $`\beta\le\frac14`$, 1 for $`\beta\ge\frac34`$, linear between. Let $`\chi(t)`$ be 1 for $`t\le1`$, 0 for $`t\ge2`$, linear between. Define

```math
g^0=\xi h_1+(1-\xi)\vartheta,\qquad g_{(\beta,\gamma)}=\chi(|\beta|/\mathsf S)\,g^0,\qquad g_i=g_{(\beta_i,\gamma_i)} .
```

For fixed $`(\beta,\gamma)`$ this is affine in $`b`$.

**Lemma 4.** With an absolute constant $`C`$, for all $`b`$ and all parameters $`(\beta,\gamma)`$, $`(\beta',\gamma')`$:
(i) $`|g_{(\beta,\gamma)}(b)|\le C\varrho^{-1}\mathsf S(1+|b|)`$.
(ii) $`|g_{(\beta,\gamma)}(b)-g_{(\beta',\gamma')}(b)|\le C\varrho^{-2}(1+|b|)^2\big(|\beta-\beta'|+|W(b)-W'(b)|\big)`$. The constant does not depend on $`\mathsf S`$.
(iii) $`|1-g^0(b)|\le\frac4{\varrho}|b-W(b)|+\mathbf 1_{|b|\lt 8\varrho}`$ and $`|g^0(b)|\le\frac4{\varrho}|W(b)|+\mathbf 1_{|b|\lt 8\varrho}`$.

*Proof.* (i) Where $`\xi\gt 0`$ we have $`|\gamma|\ge\varrho\Upsilon`$. Then $`|h_1|\le \Upsilon+\Upsilon^2|b|/(\varrho\Upsilon)\le\frac\Upsilon{\varrho}(1+|b|)`$. Where $`\chi\gt 0`$, $`\Upsilon\le2\mathsf S+1\le3\mathsf S`$. Finally $`0\le\vartheta\le1`$.

(ii) Fix $`b`$. We bound the gradient in $`(\beta,\gamma)`$. Where $`\xi\gt 0`$,

```math
|\partial_\gamma h_1|=\frac{|\beta(1-\beta)b|}{\gamma^2}\le\frac{|b|}{\varrho^2},\qquad|\partial_\beta h_1|=\Big|-1+\frac{(1-2\beta)b}{\gamma}\Big|\le1+\frac{2|b|}{\varrho},
```

because $`|1-2\beta|\le2\Upsilon`$. In the transition region $`\varrho\lt \mu\lt 2\varrho`$ we have $`|\partial_\gamma\mu|=1/\Upsilon`$ and $`|\partial_\beta\mu|\le\mu/\Upsilon\le1/\Upsilon`$, so $`|\nabla\xi|\le2/(\varrho\Upsilon)`$. Also $`|h_1-\vartheta|\le\frac\Upsilon{\varrho}(1+|b|)+1\le\frac{3\Upsilon}{\varrho}(1+|b|)`$. The factor $`\Upsilon`$ cancels in the product, and $`|\nabla\xi||h_1-\vartheta|\le6\varrho^{-2}(1+|b|)`$. As $`|\vartheta'|\le2`$, we get $`|\nabla g^0|\le C\varrho^{-2}(1+|b|)`$ almost everywhere. The factor $`\chi`$ adds at most $`\mathsf S^{-1}|g^0|\le C\varrho^{-1}(1+|b|)`$ on $`|\beta|\le2\mathsf S`$. The function is locally Lipschitz on the whole plane, because $`g^0=\vartheta`$ near the line $`\gamma=0`$. So it is Lipschitz on the plane with constant $`C\varrho^{-2}(1+|b|)`$. Finally $`\gamma-\gamma'=(W-W')(b)-b(\beta-\beta')`$.

(iii) If $`\xi\gt 0`$, then $`|\beta/\gamma|\le1/\varrho`$ and $`|(1-\beta)/\gamma|\le1/\varrho`$, and (12) bounds $`\xi|1-h_1|`$ and $`\xi|h_1|`$ by $`|b-W|/\varrho`$ and $`|W|/\varrho`$. It remains to bound $`(1-\xi)(1-\vartheta)`$ and $`(1-\xi)\vartheta`$, which are at most 1. This suffices for $`|b|\lt 8\varrho`$. Let $`|b|\ge8\varrho`$ and $`\xi\lt 1`$, so $`|\gamma|\le2\varrho\Upsilon`$. If $`1-\vartheta\ne0`$, then $`\beta\lt \frac34`$, hence $`|1-\beta|\gt \frac14`$ and $`\Upsilon\le3|1-\beta|`$. So $`|b-W|=|(1-\beta)b-\gamma|\ge|1-\beta|(|b|-6\varrho)\ge\varrho/2`$ and $`1\le2|b-W|/\varrho`$. If $`\vartheta\ne0`$, then $`\beta\gt \frac14`$ and $`\Upsilon\le3|\beta|`$, and in the same way $`|W|\ge|\beta|(|b|-6\varrho)\ge\varrho/2`$. $`\square`$

### 4.4 The contact terms
We have $`|g_i|\le|g_i^0|`$, and $`|1-g_i|\le|1-g_i^0|+\mathbf 1_{|\beta_i|\gt \mathsf S}`$ because $`1-\chi g^0=\chi(1-g^0)+(1-\chi)`$. By Cauchy–Schwarz and the row sums of $`H`$ and $`C`$,

```math
\sum_i\int|a|\big(T_{Hi}|b-W_i|+T_{Ci}|W_i|\big)d\nu\le C\|W\|_T\le C\sqrt\varepsilon .
```

The strip $`|b|\lt 8\varrho`$ contributes at most $`C\varrho`$, again by the row sums. The steep probes, $`|\beta_i|\gt \mathsf S`$, leave the extra term $`\sum_{|\beta_i|\gt \mathsf S}\int|a|T_{Hi}d\nu`$. Let $`r_0=\eta\mathsf S/n`$. The set $`|b-W_i|\le r_0`$ has length at most $`2r_0/|1-\beta_i|\le4r_0/\mathsf S`$, since $`|1-\beta_i|\ge\mathsf S-1\ge\mathsf S/2`$. As $`w|a|\le C`$ and $`T_{Hi}\le1`$, these sets contribute at most $`n\cdot4Cr_0/\mathsf S=4C\eta`$. Outside them $`1\le|b-W_i|/r_0`$, which contributes at most $`C\sqrt\varepsilon/r_0=C\sqrt\varepsilon\,n/(\eta\mathsf S)=C/(\eta Q)`$. So the first term of (11) is at most

```math
C\Big(\frac{\sqrt\varepsilon}{\varrho}+\varrho+\eta+\frac1{\eta Q}\Big).\tag{13}
```

### 4.5 The norm of $`g`$: two affine drives cross once
Below $`C_0`$ depends on $`\varrho`$ and on the bounds for $`V`$ and $`s`$, but not on $`n`$, $`Q`$ or $`\mathsf S`$. In the coordinate $`b=E-z`$ the weight satisfies $`w\le e^{-|b+z|}\le e^{z}e^{-|b|}`$. Here $`z=V+s(V)`$ stays in a compact set, because $`V`$ does and $`s(V)`$ is continuous. So the constants that come from integrals of $`w`$ times powers of $`1+|b|`$ are uniform along the sequence. We show

```math
\|g\|_T^2\le C_0\big(\mathsf S^2+n^2\mathsf S^2\Delta+\Delta^{-2}\varepsilon\big).\tag{14}
```

*Pairs with $`H`$ or $`C`$.* By Lemma 4(i) and the row sums of $`H`$ and $`C`$ they contribute at most $`C_0\mathsf S^2`$.

*Probe pairs, $`|b|\gt \Delta^{-1/2}`$.* Here $`\sum_{i\lt j}T_{ij}(g_i-g_j)^2\le2\sum_ig_i^2`$. The contribution is at most $`C_0n\mathsf S^2\int_{|b|\gt \Delta^{-1/2}}(1+|b|)^2\cdot(1+|b|)^2d\nu\cdot\Delta`$, since $`1\le\Delta(1+|b|)^2`$ there. By the bound on $`w`$ the integral is at most $`2e^z\int_0^\infty(1+t)^4e^{-t}dt`$. So the contribution is at most $`C_0n\mathsf S^2\Delta`$.

*Probe pairs, $`|b|\le\Delta^{-1/2}`$.* Then $`(1+|b|)^2\le4/\Delta`$. If $`\beta_i=\beta_j`$, Lemma 4(ii) gives $`|g_i-g_j|\le C_0\Delta^{-1}|W_i-W_j|`$. If $`\beta_i\ne\beta_j`$, there is one crossing energy $`e`$ and $`W_i-W_j=(\beta_i-\beta_j)(b-e)`$. Call $`b`$ *near* if $`|b-e|\lt \Delta(1+|b|)^2`$. If $`b`$ is not near, $`|\beta_i-\beta_j|\le|W_i-W_j|/(\Delta(1+|b|)^2)`$, and Lemma 4(ii) gives again

```math
|g_i-g_j|\le C_0\big((1+|b|)^2+\Delta^{-1}\big)|W_i-W_j|\le C_0\Delta^{-1}|W_i-W_j| .
```

All these contributions add up to at most $`C_0\Delta^{-2}\|W\|_T^2\le C_0\Delta^{-2}\varepsilon`$. For near $`b`$ use Lemma 4(i) and $`T_{ij}\le1`$. The near points with $`m\le|b|\lt m+1`$ have total length at most $`2\Delta(2+m)^2`$, and $`w\le Ce^{-m}`$ there. So one pair contributes at most

```math
C_0\mathsf S^2\sum_{m\ge0}(2+m)^2e^{-m}\cdot2\Delta(2+m)^2\le C_0\mathsf S^2\Delta .
```

There are fewer than $`n^2`$ pairs. This proves (14).

### 4.6 Conclusion
By (14) and $`\mathsf S^2=Q^2n^2\varepsilon`$, $`\Delta=n^{-4/3}`$,

```math
\varepsilon\|g\|_T^2\le C_0\big(Q^2n^2\varepsilon^2+Q^2n^{4-4/3}\varepsilon^2+n^{8/3}\varepsilon^2\big)\le C_0Q^2\big(n^{4/3}\varepsilon\big)^2\to0 .
```

So (11) and (13) give $`\limsup|J|\le C(\varrho+\eta+1/(\eta Q))`$, where $`C`$ does not depend on $`\varrho,\eta,Q`$. Let $`Q\to\infty`$, then $`\eta\to0`$ and $`\varrho\to0`$. Hence $`J\to0`$. This contradicts 4.1. So $`\liminf n^{4/3}(P_\infty-P_n)\gt 0`$.

For small $`n`$: $`P_n`$ is nondecreasing, so $`P_n=P_\infty`$ for one $`n`$ would give equality for all larger $`n`$, which was just excluded. So $`P_\infty-P_n\gt 0`$ for every $`n`$, and the constant $`c`$ can be decreased to cover finitely many $`n`$. With Section 3 this proves Theorem 1. The same argument at fixed $`V`$ proves Theorem 2(a). For Theorem 2(b), let $`P_n^{\rm perm}\le P_n\le P_n^{\rm sub}`$ be the suprema over the three classes. The device of Section 3 is of permutation type, so $`P_n^{\rm perm}\ge P_\infty-Cn^{-4/3}`$. Sections 1 and 4 use only symmetry, nonnegativity and row sums at most 1, so $`P_n^{\rm sub}\le P_\infty-cn^{-4/3}`$. $`\square`$

## 5. Why the exponent is 4/3
With $`n`$ probes a contact tile has width about $`1/n`$. A probe with hot and cold tile a distance $`D`$ apart has slope about $`1/D`$. The contacts then lose about $`(nD)^{-2}`$ in the test $`b`$, and each probe keeps an unbalanced load of about $`D/n`$. This load must leave through links. Two affine drives agree at one energy only, so a link of width $`\delta`$ can be used without much loss in the test $`b`$ only at one place for each pair. Then each probe has total link width at most $`n\delta`$. The links lose $`n^2\delta^3/D^2`$ in the test $`b`$ and $`n(D/n)^2/(n\delta)`$ in the test $`a`$. With $`D=n^{-1/3}`$ and $`\delta=n^{-4/3}`$ all losses are of order $`n^{-4/3}`$. The two-bank device uses one crossing energy for all pairs, which gives only $`n^{-1/2}`$. The earlier lower bound did not use that crossings are single, which gives only $`n^{-3/2}`$.

## 6. What is not determined
The constants $`c`$ and $`C`$ are not computed, and the existence of $`\lim n^{4/3}(P_\infty-P_n)`$ is not claimed. The question asks only for the exponent.
