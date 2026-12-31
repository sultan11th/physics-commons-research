# The interface of the 3D Ising model stays within C log l of its boundary curve's height range and reaches height c log l, for every beta > beta_c

## 0. Setting and results

Ising model on $`\mathbb Z^3`$ with weight $`\exp(\beta\sum\sigma_u\sigma_v)`$ over nearest-neighbour bonds, $`\beta\gt \beta_c(3)`$, spontaneous magnetization $`m=m(\beta)\gt 0`$.
Sites are $`u=(x,z)`$, $`x\in\mathbb Z^2`$, $`z\in\mathbb Z`$. Put $`\tau_z=1`$ for $`z\ge 0`$ and $`\tau_z=-1`$ for $`z\lt 0`$. The box is $`D_l=[-l,l]^2\times[-l,l-1]`$. With all spins outside fixed to $`\tau_z`$ (flat Dobrushin condition) its expectation is $`\langle\cdot\rangle_l`$.

For an integer $`a\ge0`$ let $`\mathcal H_a`$ be the set of all boundary conditions $`\eta`$ on $`\mathbb Z^3\setminus D_l`$ with $`\eta=1`$ at all heights $`z\ge a`$ and $`\eta=-1`$ at all heights $`z\lt -a`$. Between these heights $`\eta`$ is arbitrary. Every boundary curve $`z=h(y)`$ with $`|h|\le a`$ (plus where $`z\ge h(y)`$, minus below) belongs to $`\mathcal H_a`$, and $`\mathcal H_0`$ is the flat condition. $`\langle\cdot\rangle^\eta_l`$ is the measure in $`D_l`$ with boundary condition $`\eta`$, and $`\langle\cdot\rangle^+_l`$, $`\langle\cdot\rangle^-_l`$ are those with plus and with minus boundary.

In the coupling of Edwards and Sokal (9.2) let $`C_+`$ and $`C_-`$ be the sets of sites of $`D_l`$ that are joined by open edges to a plus and to a minus boundary site. All spins are $`1`$ on $`C_+`$ and $`-1`$ on $`C_-`$. The two sets are the parts of the two phases that hang on the walls, and the interface runs between them.

**Theorem A (the whole interface, upper bound).** Let $`\beta\gt \beta_c(3)`$. There is $`C=C(\beta)`$ such that for all $`l\ge2`$, $`0\le a\le l`$ and $`\eta\in\mathcal H_a`$ the following holds.
(a) There are random configurations $`\sigma^\eta,\sigma^+,\sigma^-`$ on one probability space with the laws $`\langle\cdot\rangle^\eta_l,\langle\cdot\rangle^+_l,\langle\cdot\rangle^-_l`$, such that with probability at least $`1-1/l`$ both

```math
\sigma^\eta=\sigma^+\text{ at all sites of }D_l\text{ with }z\ge a+C\log l,\qquad\sigma^\eta=\sigma^-\text{ at all sites of }D_l\text{ with }z\le-1-a-C\log l.
```

(b) In the coupling (9.2), with probability at least $`1-1/l`$ no site at height $`z\ge a+C\log l`$ is in $`C_-`$ or belongs to an open cluster with spin $`-1`$ and diameter at least $`C\log l`$, and no site at height $`z\le-1-a-C\log l`$ is in $`C_+`$ or belongs to an open cluster with spin $`+1`$ of this diameter.
(c) The coupling in (a) can be extended by configurations $`\omega^+,\omega^-`$ with the infinite-volume laws $`\mu_+,\mu_-`$ such that, with probability at least $`1-2/l`$, (a) holds, $`\sigma^\eta=\omega^+`$ at all sites of $`D_l`$ with $`z\ge a+C\log l`$ and distance at least $`C\log l`$ from $`\mathbb Z^3\setminus D_l`$, and $`\sigma^\eta=\omega^-`$ at all sites with $`z\le-1-a-C\log l`$ and this distance.

So for a boundary curve $`h`$ with $`|h|\le a`$ everything that distinguishes the state from a pure phase, at all places of the box at once and up to its sides, happens at heights between $`-a-C\log l`$ and $`a+C\log l`$.

**Theorem B (Gaussian tail at one place).** Let $`\beta\gt \beta_c(3)`$. There are $`c,C\gt 0`$ depending on $`\beta`$ such that for all $`l\ge2`$, $`0\le a\le l`$, $`\eta\in\mathcal H_a`$, $`|x|_\infty\le l`$ and all $`u\ge0`$ for which $`z=a+u(\log l)^{1/2}`$ is an integer and at most $`l-1`$,

```math
0\le1-\frac{\langle\sigma_{(x,z)}\rangle^\eta_l}{\langle\sigma_{(x,z)}\rangle^+_l}\le C\big(e^{-cu^2}+l^{-10}\big).
```

The mirrored statement holds at height $`-1-a-u(\log l)^{1/2}`$, with $`\langle\cdot\rangle^-_l`$.

**Theorem C (lower bound).** Let $`\beta\gt \beta_c(3)`$. There are $`c,C\gt 0`$ depending on $`\beta`$ such that for all $`l\ge2`$, $`0\le a\le l/2`$ and $`\eta\in\mathcal H_a`$, with probability at least $`1-Cl^{-c}`$ the set $`C_-`$ contains a site at height at least $`-a+c\log l`$ and the set $`C_+`$ contains a site at height at most $`a-c\log l`$. If $`a\le c\log l`$, then, after decreasing $`c`$, with probability at least $`1-Cl^{-c}`$ the set $`C_-`$ contains a site at height at least $`a+c\log l`$ and $`C_+`$ one at height at most $`-a-c\log l`$.

**Corollary (order of the maximum).** For the flat condition ($`a=0`$) let $`H_l`$ be the largest height of a site of $`C_-`$, the part of the minus phase that is attached to the lower wall. For every $`\beta\gt \beta_c(3)`$ there are $`0\lt c\lt C`$ with $`P(c\log l\le H_l\le C\log l)\ge1-Cl^{-c}`$ for all $`l\ge2`$.

The Corollary is Theorem A (b) together with Theorem C. The logarithm in Theorem A can therefore not be replaced by a smaller function.

**Theorem D (local states).** Let $`\mu_+,\mu_-`$ be the infinite-volume plus and minus states. Let $`\beta\gt \beta_c(3)`$ and $`0\lt \varepsilon\lt 1`$.
(a) There is $`C=C(\beta,\varepsilon)`$ such that for all $`l\ge2`$, $`0\le a\le l`$, $`\eta\in\mathcal H_a`$ and $`|x|_\infty\le l`$: $`\langle\sigma_{(x,z)}\rangle^\eta_l\ge(1-\varepsilon)m`$ for $`a+C(\log l)^{1/2}\le z\le l-1`$, and $`\langle\sigma_{(x,z)}\rangle^\eta_l\le-(1-\varepsilon)m`$ for $`-l\le z\le-1-a-C(\log l)^{1/2}`$.
(b) For every finite $`B\subset\mathbb Z^3`$ there are $`C'`$ and $`r`$ depending on $`\beta,\varepsilon,B`$ such that for all $`l\ge2`$, $`0\le a\le l`$, $`\eta\in\mathcal H_a`$, $`|x|_\infty\le l-r`$ and $`a+C'(\log l)^{1/2}\le z\le l-r`$, the law of $`(\sigma_{(x,z)+b})_{b\in B}`$ under $`\langle\cdot\rangle^\eta_l`$ is within $`\varepsilon`$ of its law under $`\mu_+`$ in total variation distance. The mirrored statement holds below the middle plane with $`\mu_-`$.
(c) There are $`K,C'',r`$ depending on $`\beta,\varepsilon`$ such that for the same $`\eta`$, for $`|x|_\infty\le l-r`$ and every $`z`$ with $`a+C''(\log l)^{1/2}\le z\le l-r`$, with probability at least $`1-\varepsilon`$ the mean of $`\sigma`$ over the cube $`(x,z)+[0,K)^3`$ is in $`[m-\varepsilon,m+\varepsilon]`$ and the mean over the mirrored cube (reflection $`z\to-1-z`$) is in $`[-m-\varepsilon,-m+\varepsilon]`$.

For $`a`$ up to the order of the added terms these bounds do not depend on the shape of the boundary curve. For larger $`a`$ they are of order $`a`$ and say nothing about fluctuations around a bent shape.

**The auxiliary slab state.** For $`n\ge 2`$ let $`I_n=\{-n,\dots,n-1\}`$. A column is $`S_x=(\sigma_{(x,z)})_{z\in I_n}`$. For $`\eta\ge 0`$ and finite $`\Lambda\subset\mathbb Z^2`$ let $`\nu_\Lambda`$ be the law of $`(S_x)_{x\in\Lambda}`$ with weight

```math
\exp\Big[\beta\sum_{x\in\Lambda}\Big(\sum_{z=-n}^{n-2}\sigma_{x,z}\sigma_{x,z+1}-\sigma_{x,n-1}\sigma_{x,-n}\Big)+\beta\sum_{x\sim y}S_x\cdot S_y+\eta\sum_{x\in\Lambda}\tau\cdot S_x\Big],
```

where $`x\sim y`$ runs over bonds that meet $`\Lambda`$ and $`S_y=\tau`$ for $`y\notin\Lambda`$. The bond between levels $`n-1`$ and $`-n`$ has a minus sign (the antiperiodic seam). Here $`\eta`$ is a number. It is a boundary condition only when it stands in $`\mathcal H_a`$ or as an upper index.

**Theorem 5 (state and comparison).** As $`\Lambda\uparrow\mathbb Z^2`$, $`\nu_\Lambda`$ converges to a law $`\nu=\nu_{n,\eta}`$ which does not depend on the sequence, is a Gibbs state of the slab, and is invariant under all symmetries of $`\mathbb Z^2`$. It is reflection positive for the lines $`x_i=c`$ and $`x_i=c+1/2`$ ($`c\in\mathbb Z`$). If $`n=l+1`$, then $`\langle\sigma_{(x,z)}\rangle_l\ge E_\nu\sigma_{(0,z)}-\eta|D_l|`$ for $`0\le z\le l-1`$, $`|x|_\infty\le l`$. Moreover $`z\mapsto\langle\sigma_{(x,z)}\rangle_l`$ is nondecreasing on $`0\le z\le l-1`$.

**The noise.** Put

```math
V=2\coth(2\beta)+2,\qquad\gamma=(1+V)^{-1/2}.\qquad(0.1)
```

Let $`\xi=(\xi_z)_{z\in I_n}`$ be independent signs with mean $`\gamma`$, and for a function $`f`$ of one column let $`(\mathsf Tf)(S)=E_\xi f(S\xi)`$, where $`(S\xi)_z=S_z\xi_z`$. Let $`\xi'`$ be an independent copy of $`\xi`$. For functions $`f\ge0`$ of one column let $`\|f\|`$ be the chessboard norm defined in 2.1.

**Theorem 2 (exponential bound for any one-column observable).** Let $`\beta\gt 0`$, $`n\ge2`$, $`\eta\ge0`$ and let $`F`$ be a real function of one column. Let $`a_b`$ be real numbers, finitely many of them nonzero, on the bonds $`b=(x,x+e_i)`$ of $`\mathbb Z^2`$. Then

```math
E_{\nu}\exp\Big(\sum_{b=(x,y)}a_b\big(\mathsf TF(S_y)-\mathsf TF(S_x)\big)\Big)\le\prod_b\Big\|E_{\xi,\xi'}\cosh\big(8a_b(F(S\xi)-F(S\xi'))\big)\Big\|^{1/2}.
```

For $`F(S)=\sum_zf_z\sigma_z`$ this has the form of the known Gaussian domination bounds with a worse constant. The point is that $`F`$ need not be linear, and that the right side contains only the change of $`F`$ when the noise in one column is resampled.

**Theorem 3 (an observable with small increments).** Let $`\beta\gt \beta_c(3)`$. There are an even integer $`q`$, a constant $`C_*`$ and, for every finite interval $`W\subset\mathbb Z`$, a function $`F_W`$ of one column with $`|F_W|\le|W|`$ (defined in Section 5) such that $`\sum_{j\ge0}(j+1)^2\|P_{\xi,\xi'}(|F_W(S\xi)-F_W(S\xi')|\ge j)\|\le C_*`$ whenever $`\eta n\le1/8`$ and $`n`$ is large enough compared with $`q`$, $`\max W`$, $`-\min W`$ and $`|W|`$ (condition (5.1)). $`C_*`$ does not depend on $`W,n,\eta`$. Hence, if $`32|a_b||W|\le1`$ for all $`b`$,

```math
E_\nu\exp\Big(\sum_{b=(x,y)}a_b\big(\mathsf TF_W(S_y)-\mathsf TF_W(S_x)\big)\Big)\le\exp\Big(32\,C_*\sum_ba_b^2\Big).
```

$`F_W`$ measures how much of the window $`W`$ (in units of $`q`$ levels) lies in the plus phase minus the part in the minus phase. The bound has no factor $`|W|`$. This is what gives the first power of the logarithm in Theorem A.

**Theorem 4 (rare bad cells and typical cubes).** Stated in Sections 4 and 7.

**Theorem 1 (flat box).** Let $`\beta\gt \beta_c(3)`$. There are $`A_0,c,C,l_0`$ depending on $`\beta`$ such that for $`l\ge l_0`$, $`A_0(\log l)^{1/2}\le h\le(\log l)^2`$, $`h\le z\le l-1`$ and $`|x|_\infty\le l`$

```math
\langle\sigma_{(x,z)}\rangle_l=-\langle\sigma_{(x,-1-z)}\rangle_l\ge m-C\mathsf D(h),\qquad\mathsf D(h)=\exp\big(-c\min(h^2/\log l,h)\big)+l^{-12}.
```

Part I (Sections 1 to 8) proves Theorems 2 to 5 and an estimate for slab means. Part II (Sections 9 to 16) proves Theorems 1, A, B, C and D.

**Context.** Dobrushin (1972) proved that the interface is rigid at low temperature. It has been predicted since the 1970s, and is not proved, that for $`d=3`$ there is a roughening transition at some $`\beta_R\gt \beta_c`$, and that for $`\beta_c\lt \beta\lt \beta_R`$ the flat interface has logarithmic fluctuations. See arXiv:1206.4041 (Miracle-Solé), Section 4, and the introductions of arXiv:1901.04980 (Gheissari and Lubetzky) and arXiv:2611.16943. A variance of order $`\log l`$ corresponds to a height of order $`(\log l)^{1/2}`$ at one place with a Gaussian tail, and to a maximum of order $`\log l`$ over all places, as for a Gaussian free field. Theorems A to C give upper bounds of exactly this form and the order of the maximum at every $`\beta\gt \beta_c`$. They do not decide whether a rough phase exists. At low temperature the maximum is known much more precisely: it is of order $`\log l`$ with a law of large numbers by Gheissari and Lubetzky that is recalled in the abstract of arXiv:1907.07173, where its tightness is proved.
The unrefereed preprint Zenodo 25686904 has a height $`C\log l`$ for the mean spin at one place for all $`\beta\gt \beta_c`$ and asks in Section 7: "Can the logarithmic height in Theorem 1.1 be replaced by a constant times √logℓ throughout the ordered phase?" Theorem D (a) answers this.

**What is cited.** For all theorems: (R1) The coupling of Fortuin, Kasteleyn, Edwards and Sokal. The inequalities of Griffiths (GKS I and II), Fortuin, Kasteleyn and Ginibre (FKG), Strassen's theorem, and the inequality of Loomis and Whitney. (R2) Two properties of the random-cluster model with cluster weight 2 on $`\mathbb Z^3`$ for all $`p\gt p_c`$, called (mix) and (uni) below. Both are taken from Duminil-Copin, Goswami and Raoufi (2020, arXiv:1808.00439). (uni) is equation (3.1) there, stated for every boundary condition and attributed to Pisztora (1996) and Bodineau (2005) together. (mix) follows from Corollary 1.4 there (ratio weak mixing), as shown below. The paper of Pisztora was not opened. A stronger form of both properties is also stated in Definition 1.1 and Remark 1.3 of the preprint arXiv:2604.18558. We do not need it. Theorems 2 to 5 do not need (mix), see Remark 4.2.

With $`\Lambda_s(v)=v+[-s,s]^3`$ and $`\partial\Lambda_s(v)`$ the sites at sup-distance exactly $`s`$, (R2) says that for some $`c\gt 0`$ and all large $`s`$:

- (mix) the wired and the free measure on $`\Lambda_{2s}`$, restricted to the edges in $`\Lambda_s`$, differ by at most $`e^{-cs}`$ in total variation,
- (uni) under every boundary condition on $`\Lambda_{2s}`$, with probability at least $`1-e^{-cs}`$ the following event $`U_s`$ holds: $`\Lambda_s`$ contains a cluster $`\mathcal C_s`$ touching all six faces, and every open path of extent at least $`s`$ in $`\Lambda_s`$ belongs to this cluster. The *extent* of a path is the largest sup-distance between two of its sites.

The source says "any open path of length $`k`$" in a box of half side $`k`$. We use this only for paths that contain two sites at sup-distance at least $`k`$, that is of extent at least $`k`$, and such paths also have at least $`k`$ edges. So on $`U_s`$ every cluster of the edges in $`\Lambda_s`$ with diameter at least $`s`$ is $`\mathcal C_s`$, and $`\mathcal C_s`$ is unique.

*Proof of (mix).* Let $`\varphi`$ be the unique infinite-volume measure and let $`E_n`$ be the set of edges with both ends in $`\Lambda_n`$. Corollary 1.4 of arXiv:1808.00439 says that $`|\varphi(A\cap B)-\varphi(A)\varphi(B)|\le e^{-cn}\varphi(A)\varphi(B)`$ for all events $`A`$ that depend on $`E_n`$ and all $`B`$ that depend on the edges outside $`E_{2n}`$. Let $`B_1`$ be the event that all edges of $`E_{2n+1}\setminus E_{2n}`$ are open, and $`B_0`$ the event that they are all closed. Both have positive probability. The sites at sup-distance exactly $`2n+1`$ from 0 are connected by edges of $`E_{2n+1}\setminus E_{2n}`$, and every site of $`\partial\Lambda_{2n}`$ has a neighbour among them. So, given $`B_1`$, the law on $`E_{2n}`$ is the wired measure on $`\Lambda_{2n}`$, and given $`B_0`$ it is the free one. Dividing by $`\varphi(B_i)`$, both differ from $`\varphi`$ on $`E_n`$ by at most $`e^{-cn}`$ in total variation, so they differ from each other by at most $`2e^{-cn}`$. Decrease $`c`$. $`\square`$

Here $`p=1-e^{-2\beta}`$, and $`p\gt p_c`$ is the same as $`\beta\gt \beta_c`$.

---
# Part I. The slab state

## 1. Proof of Theorem 5

**1.1 Even and odd parts.** Let $`V_+=\Lambda\times\{0,\dots,n-1\}`$ and $`\bar u=(x,-1-z)`$ for $`u=(x,z)`$. Put $`s_u=(\sigma_u+\sigma_{\bar u})/2`$ and $`t_u=(\sigma_u-\sigma_{\bar u})/2`$. Exactly one of $`s_u,t_u`$ is nonzero, and it is $`\pm1`$. This change of variables is used by Jiang and Lang (arXiv:2611.27805, Section 3). The weight becomes

```math
\exp\Big[2\beta\sum_{u\sim v}(s_us_v+t_ut_v)+\beta\sum_{x}\big((s^2-t^2)_{(x,0)}-(s^2-t^2)_{(x,n-1)}\big)+\sum_{u\in V_+}K_ut_u\Big],
```

with $`K_u=2\eta+2\beta\,\#\{y\notin\Lambda: y\sim x\}\ge0`$, because a frozen column $`\tau`$ next to $`x`$ contributes $`\beta(\sigma_u-\sigma_{\bar u})`$. We allow general $`K_u\in[0,\infty]`$. No field acts on $`s`$. Let $`A=\{u\in V_+:t_u=0\}`$. Given $`A`$, $`s`$ is an Ising model on $`A`$ with coupling $`2\beta`$ and no field, $`t`$ is an Ising model on $`A^c`$ with coupling $`2\beta`$ and field $`K`$, and the two are independent. The law of $`A`$ is $`P_K(A)\propto\prod_uw_u(A)\,Z^0_A\,Z^K_{A^c}`$ with one-site factors $`w_u`$.

**1.2 Lattice condition.** $`B\mapsto\log Z^K_B`$ is supermodular. Indeed $`Z^K_{B\cup v}/Z^K_B=\langle2\cosh(K_v+2\beta\sum_{w\sim v,w\in B}t_w)\rangle_B`$. The hyperbolic cosine expands into products of the $`t_w`$ with nonnegative coefficients, so by GKS II its mean does not decrease when $`B`$ grows while the set of neighbours in the sum is kept. An additional neighbour $`w`$ replaces $`\langle\cosh X\rangle`$ by $`\langle\cosh X\rangle\cosh2\beta+\langle t_w\sinh X\rangle\sinh2\beta\ge\langle\cosh X\rangle`$, again by GKS. So the ratio is nondecreasing in $`B`$. Hence $`P_K(B\cup C)P_K(B\cap C)\ge P_K(B)P_K(C)`$, and $`P_K`$ satisfies FKG.

**1.3 Monotonicity in K.** $`\partial_{K_v}\log Z^K_{A^c}=1_{v\in A^c}\langle t_v\rangle_{A^c}`$ is nonincreasing in $`A`$ by GKS. So for $`K'\ge K`$ the law $`P_{K'}`$ is $`P_K`$ reweighted by a nonincreasing function, and by FKG it is stochastically smaller. For fixed $`A`$, $`\langle t_u\rangle_{A^c,K}`$ increases with $`K`$, and it decreases with $`A`$. Therefore $`E t_u`$ is nondecreasing in every $`K_v`$. These statements pass to limits $`K_v\to\infty`$, which force $`t_v=1`$, that is $`\sigma_v=1`$ and $`\sigma_{\bar v}=-1`$.

**1.4 The limit.** Let $`\Lambda\subset\Lambda'`$. Then $`\nu_\Lambda`$ is $`\nu_{\Lambda'}`$ with $`K=\infty`$ on the columns of $`\Lambda'\setminus\Lambda`$. By 1.3 the law of $`A_\Lambda`$ is stochastically increasing in $`\Lambda`$. Take $`\Lambda_1\subset\Lambda_2\subset\dots`$ exhausting $`\mathbb Z^2`$. By Strassen's theorem there is a coupling with $`A_1\subset A_2\subset\cdots`$. For finite sets $`B,C,D\subset\mathbb Z^2\times\{0,\dots,n-1\}`$ write $`s_B=\prod_{B}s_u`$ and $`t_C=\prod_Ct_u`$. Given $`A_j`$, the conditional mean of $`s_Bt_C1_{D\subset A}`$ is $`g_jh_j1_{D\subset A_j}`$. Here $`g_j=\langle s_B\rangle_{A_j}`$ (zero if $`B\not\subset A_j`$) is nondecreasing in $`j`$ by GKS. The factor $`h_j=\langle t_C\rangle_{A_j^c,K_j}`$ (zero if $`C\cap A_j\ne\emptyset`$, with $`K=\infty`$ outside $`\Lambda_j`$) is nonincreasing in $`j`$, because $`A_j^c`$ and $`K_j`$ decrease. The indicator is nondecreasing. All three are in $`[0,1]`$, so they converge along the coupling, and by bounded convergence the means converge. Every local function is a linear combination of such products, so $`\nu_{\Lambda_j}`$ converges locally. Two exhausting sequences can be interlaced after passing to subsequences, so the limit $`\nu`$ is unique. Applying a symmetry of $`\mathbb Z^2`$ to an exhausting sequence gives another one, so $`\nu`$ is invariant. Finite range of the interaction gives the Gibbs property.

**1.5 Reflection positivity.** Fix one of the lines and its reflection $`\theta`$. Choose the $`\Lambda_j`$ invariant under $`\theta`$. For a line $`x_i=c+1/2`$ the bonds crossing it join $`x`$ to $`\theta x`$, and $`\exp(\beta S\cdot S')=\sum_k\beta^k(S\cdot S')^k/k!`$ is a positive semidefinite kernel. All other factors split into a function of one side times its reflection. So $`E_{\nu_\Lambda}[\overline{\theta f}\,f]\ge0`$ for $`f`$ depending on one side. For a line $`x_i=c`$ no bond crosses the line. Given the columns on the line, the two sides are independent and have laws that are reflections of each other. So $`E[\overline{\theta f}f]\ge0`$ for $`f`$ depending on the closed side. The inequalities pass to $`\nu`$.

**1.6 Comparison.** Let $`n=l+1`$ and $`\Lambda\supset[-l,l]^2`$. Raise $`K_u`$ to infinity for all $`u\in V_+`$ outside $`D_l`$. These are the columns with $`|x|_\infty\gt l`$ and the level $`z=l`$, whose mirror is $`-l-1=-n`$. All spins outside $`D_l`$ are then $`\tau`$, and the seam is a bond between frozen spins. What is left is the Dobrushin box with the additional field $`\eta\tau`$. By 1.3 its mean of $`t_u`$ is at least $`E_{\nu_\Lambda}t_u\ge E_\nu t_u`$. The field is $`\eta\sum_{v}\tau_v\sigma_v=2\eta\sum_{v\in D_l\cap V_+}t_v`$, so the derivative of $`\langle t_u\rangle`$ in $`\eta`$ is $`2\sum_v\mathrm{Cov}(t_u,t_v)\le2|D_l\cap V_+|=|D_l|`$. Removing the field therefore costs at most $`\eta|D_l|`$. In the Dobrushin box the map $`\sigma_u\to-\sigma_{\bar u}`$ preserves the law, so $`\langle t_u\rangle_l=\langle\sigma_u\rangle_l=-\langle\sigma_{\bar u}\rangle_l`$. Under $`\nu`$ the mean of $`s_u`$ is zero, so $`E_\nu t_u=E_\nu\sigma_u`$. This proves the comparison.

**1.7 Monotone profile.** Let $`D'=D_l-e_3`$ with boundary values $`+1`$ for $`z\ge-1`$ and $`-1`$ for $`z\lt -1`$. The mean at height $`z`$ in $`D'`$ is $`g(z+1)`$, where $`g(z)=\langle\sigma_{(x,z)}\rangle_l`$. Compare the two laws on $`D''=D_l\cap D'`$, which has the heights $`-l,\dots,l-2`$. For $`D_l`$ the layer above $`D''`$ is random, the layer below is $`-1`$, and the sides are $`\tau`$. For $`D'`$ the layer above is $`+1`$, the layer below is random and the sides are at least $`\tau`$. By FKG the law of $`D'`$ on $`D''`$ dominates the law of $`D_l`$. So $`g(z+1)\ge g(z)`$ for $`0\le z\le l-2`$. $`\square`$

---

## 2. Proof of Theorem 2

**2.1 Tori and chessboard norms.** For $`N=2^k`$, $`k\ge2`$, let $`T_N`$ be the law of the columns $`(S_x)_{x\in(\mathbb Z/N)^2}`$ with the weight of Section 0 on the torus: the vertical terms, the seam and the field for every column, and $`\beta S_x\cdot S_y`$ for every bond of the torus. $`E_N`$ is its expectation. For a function $`f\ge0`$ of one column put

```math
\|f\|_N=\Big(E_N\prod_xf(S_x)\Big)^{1/N^2},\qquad\|f\|=\limsup_{k\to\infty}\|f\|_{2^k}.
```

For a function $`h\ge0`$ of two columns and $`i\in\{1,2\}`$ put $`\|h\|_{N,i}=(E_N\prod_yh^{(y)})^{1/N^2}`$, where $`h^{(y)}=h(S_y,S_{y+e_i})`$ if $`y_i`$ is even and $`h^{(y)}=h(S_{y+e_i},S_y)`$ if $`y_i`$ is odd.

**Lemma 2.1 (chessboard estimate).** (a) $`E_N\prod_xf_x(S_x)\le\prod_x\|f_x\|_N`$ for functions $`f_x\ge0`$ of one column. (b) $`E_N\prod_xh_x(S_x,S_{x+e_i})\le\prod_x\|h_x\|_{N,i}`$ for functions $`h_x\ge0`$ of two columns. (c) $`\|\cdot\|_N`$ is monotone and homogeneous, $`\|f+g\|_N\le\|f\|_N+\|g\|_N`$, $`\|1+f\|_N\le1+\|f\|_N`$ and $`\|fg\|_N\le\|f^2\|_N^{1/2}\|g^2\|_N^{1/2}`$.

This is the method of Fröhlich, Israel, Lieb and Simon. We include the proof.

*Proof.* The two lines $`x_i=c+1/2`$ and $`x_i=c+1/2+N/2`$ cut the torus into two halves that are exchanged by a reflection $`\theta`$. As in 1.5, $`E_N[\theta f\,f]\ge0`$ for $`f`$ depending on one half, because $`\exp(\beta S\cdot S')`$ is a positive semidefinite kernel. The two lines $`x_i=c`$ and $`x_i=c+N/2`$ cut it into two closed halves with the columns on the lines in common. Given these columns the halves are independent and reflections of each other, so again $`E_N[\theta f\,f]\ge0`$. By Cauchy and Schwarz $`E_N[f\,\theta g]\le E_N[f\theta f]^{1/2}E_N[g\theta g]^{1/2}`$ for $`f,g`$ depending on one (closed) half.
(a) By adding a small constant we may assume $`f_x\gt 0`$. Let $`H_c=\prod_{x_1=c}f_x(S_x)`$ be the function of strip $`c`$, and let $`H_c^{[c']}`$ be the same function of the columns of strip $`c'`$. Divide each $`H_c`$ by $`(E_N\prod_{c'}H_c^{[c']})^{1/N}`$. So we may assume that $`E_N\prod_{c'}H_c^{[c']}=1`$ for all $`c`$, and we have to show that $`\mathsf A\le1`$ for the maximum $`\mathsf A`$ of $`E_N\prod_{c'}H^{[c']}_{\iota(c')}`$ over all maps $`\iota`$ of $`\mathbb Z/N`$ to itself. Take a pair of bond lines orthogonal to $`e_1`$. The Schwarz inequality bounds the value of $`\iota`$ by the geometric mean of the values of the two maps that arise by reflecting one half onto the other. If $`\iota`$ is a maximizer, both values are at most $`\mathsf A`$ and their geometric mean is at least $`\mathsf A`$. So both are maximizers. Take a maximizer with the longest run of consecutive strips on which $`\iota`$ is constant, and let $`k'`$ be its length. If $`k'\lt N`$, use the pair of lines of which one is at the right end of the run, and reflect the half to the left of this line. If $`k'\le N/2`$ the new maximizer has a run of length $`2k'`$, and if $`k'\gt N/2`$ it is constant. Both contradict the choice. So $`k'=N`$ and $`\mathsf A=1`$. This shows $`E_N\prod_xf_x\le\prod_c(E_N\prod_{c'}H_c^{[c']})^{1/N}`$. In each factor on the right the same argument for the strips in the other direction gives (a).
(b) Let first $`i=1`$. Now the strips are the pairs of neighbouring lines $`x_1=c`$, $`x_1=c+1`$, and $`H_c=\prod_{x_1=c}h_x(S_x,S_{x+e_1})`$ is placed on strip $`c'`$ in its own orientation if $`c'-c`$ is even and in the mirrored one if $`c'-c`$ is odd. Use the reflections in the pairs of site lines $`x_1=c`$, $`x_1=c+N/2`$. They map placed functions to placed functions, since a reflection in a line $`x_1=c_0`$ maps strip $`c'`$ to strip $`2c_0-1-c'`$ and reverses its orientation. The run argument is the same. The strips in the other direction are treated with bond lines as in (a). These reflections do not change the orientation of the bonds. The result is the product of the values with $`h^{(y)}`$ as defined, or with even and odd exchanged. The two agree by translation invariance. The case $`i=2`$ is the same with the coordinates exchanged.
(c) Monotonicity and homogeneity are clear. Expanding, $`E_N\prod_x(f+g)(S_x)=\sum_AE_N\prod_{x\in A}f\prod_{x\notin A}g\le\sum_A\|f\|_N^{|A|}\|g\|_N^{N^2-|A|}=(\|f\|_N+\|g\|_N)^{N^2}`$ by (a). With $`g=1`$, $`\|1\|_N=1`$. The last claim is the inequality of Cauchy and Schwarz. $`\square`$

**Lemma 2.2 (from the slab state to tori).** Let $`\Lambda`$ be a square of side $`2^p`$ and $`G\ge0`$ a function of the columns in $`\Lambda`$. For $`r\ge0`$ and $`N=2^{p+r}`$ cut a square of side $`N`$ into $`4^r`$ squares of side $`2^p`$, and let $`G_j`$ be the copies of $`G`$ on them which arise by repeated reflection in the lines between them. Then $`E_\nu G\le\limsup_{r\to\infty}\big(E_N\prod_jG_j\big)^{4^{-r}}`$. In particular, for functions $`f_x\ge0`$ of one column and finite $`A\subset\mathbb Z^2`$, $`E_\nu\prod_{x\in A}f_x(S_x)\le\prod_{x\in A}\|f_x\|`$.

*Proof.* $`\nu`$ is reflection positive for the lines $`x_i=c+1/2`$, so $`E_\nu G\le E_\nu[G\,\theta G]^{1/2}`$ for the reflection $`\theta`$ in a side of $`\Lambda`$. The product $`G\,\theta G`$ depends on the doubled block. Repeat this $`r`$ times in each direction. This gives $`E_\nu G\le(E_\nu\prod_jG_j)^{4^{-r}}`$ with all copies in a block $`\Lambda'`$ of side $`N`$. Given the columns outside $`\Lambda'`$, the law of the columns in $`\Lambda'`$ under $`\nu`$ has the weight of $`T_N`$, except for the at most $`4N\cdot2n`$ bonds from $`\Lambda'`$ to its outside and the $`2N\cdot2n`$ bonds that close the torus. Each of them contributes at most $`\beta`$ to the modulus of the exponent. So the density with respect to $`T_N`$ is at most $`e^{2\beta\cdot12nN}`$, and $`E_\nu\prod_jG_j\le e^{24\beta nN}E_N\prod_jG_j`$. As $`N4^{-r}=2^{p-r}\to0`$, the first claim follows. For the second take $`\Lambda\supset A`$ and $`G=\prod_{x\in A}f_x(S_x)`$. By Lemma 2.1 (a) $`E_N\prod_jG_j\le\prod_{x\in A}\|f_x\|_N^{4^r}`$. $`\square`$

**2.2 The noise turns derivatives into a variance.** For a function $`f`$ of one column let $`\partial_zf(S)=\frac12(f(S^{z,+})-f(S^{z,-}))`$, where $`S^{z,\pm}`$ is $`S`$ with $`\sigma_z=\pm1`$. Let $`\partial_C=\prod_{z\in C}\partial_z`$ for $`C\subset I_n`$, with $`\partial_\emptyset f=f`$. Then for all columns $`R,S`$

```math
f(R)=\sum_{C\subset I_n}\partial_Cf(S)\prod_{z\in C}(R_z-S_z).\qquad(2.1)
```

For one level this says $`f(R)=f(S)+\partial_zf\cdot(R_z-S_z)`$, and the general case follows level by level.

**Lemma 2.3.** For every function $`f`$ of one column and every $`S`$, $`\ \sum_{C\ne\emptyset}V^{|C|}\,|\partial_C\mathsf Tf(S)|^2\le\mathrm{Var}_\xi f(S\xi)`$.

*Proof.* As a function of the sign $`\sigma_z`$ alone, $`f=A+B\sigma_z`$ with $`B=\partial_zf`$, and averaging over $`\xi_z`$ gives $`A+\gamma B\sigma_z`$. So $`\partial_C\mathsf Tf=\gamma^{|C|}\mathsf T\partial_Cf`$. Also $`A+B\sigma_z\xi_z=(A+\gamma B\sigma_z)+B\sigma_z(\xi_z-\gamma)`$. Doing this for all levels gives

```math
f(S\xi)=\sum_C\Big(\prod_{z\in C}\sigma_z\Big)(\mathsf T\partial_Cf)(S)\prod_{z\in C}(\xi_z-\gamma).
```

The products on the right are orthogonal in $`L^2(\xi)`$ with squared norms $`(1-\gamma^2)^{|C|}`$. So $`\mathrm{Var}_\xi f(S\xi)=\sum_{C\ne\emptyset}(1-\gamma^2)^{|C|}|\mathsf T\partial_Cf(S)|^2`$, while the left side of the claim is $`\sum_{C\neq\emptyset}(V\gamma^2)^{|C|}|\mathsf T\partial_Cf(S)|^2`$. By (0.1) $`V\gamma^2=V/(1+V)=1-\gamma^2`$. $`\square`$

**2.3 One bond.** Let $`k(S,S')=\exp(\beta S\cdot S')`$, a matrix indexed by columns. It is the tensor product over the $`2n`$ levels of the matrix with entries $`e^{\beta}`$ (equal signs) and $`e^{-\beta}`$ (different signs). The latter has the eigenvalues $`2\cosh\beta`$ and $`2\sinh\beta`$. So $`k`$ is symmetric and positive definite.

**Lemma 2.4.** Let $`g\gt 0`$ be a function of one column, also regarded as a diagonal matrix, and let $`b=g\,k\,g^{-1}`$. Put $`Q(S)=\sum_CV^{|C|}|\partial_Cg(S)|^2/g(S)^2`$, where $`C=\emptyset`$ contributes 1. Then

```math
|(b^{\mathsf t}k^{-1}b)(S,S')|\le k(S,S')\,Q(S)^{1/2}Q(S')^{1/2}\quad\text{for all }S,S'.
```

*Proof.* We have $`(b^{\mathsf t}k^{-1}b)(S,S')=g(S)^{-1}g(S')^{-1}\sum_{R,R'}k(S,R)g(R)k^{-1}(R,R')g(R')k(R',S')`$. Expand $`g(R)`$ around $`S'`$ and $`g(R')`$ around $`S`$ by (2.1). The double sum becomes

```math
\sum_{C,C'}\partial_Cg(S')\,\partial_{C'}g(S)\prod_zY_z,\qquad Y_z=\sum_{R_z,R'_z}k_1(S_z,R_z)(R_z-S'_z)^{1_{z\in C}}k_1^{-1}(R_z,R'_z)(R'_z-S_z)^{1_{z\in C'}}k_1(R'_z,S'_z),
```

where $`k_1`$ is the matrix of one level. If $`z\notin C\cup C'`$, $`Y_z=k_1(S_z,S'_z)`$. If $`z\in C\setminus C'`$, the sum over $`R'_z`$ gives $`1_{R_z=S'_z}`$, and the factor $`R_z-S'_z`$ makes $`Y_z=0`$. In the same way $`Y_z=0`$ for $`z\in C'\setminus C`$. If $`z\in C\cap C'`$, only $`R_z=-S'_z`$ and $`R'_z=-S_z`$ contribute. The inverse $`k_1^{-1}`$ has the entries $`e^\beta/(2\sinh2\beta)`$ (equal signs) and $`-e^{-\beta}/(2\sinh2\beta)`$ (different signs). For $`S_z=S'_z`$

```math
Y_z=e^{-\beta}(-2S_z)\frac{e^\beta}{2\sinh2\beta}(-2S_z)e^{-\beta}=\frac{2e^{-\beta}}{\sinh2\beta}=k_1(S_z,S'_z)\big(2\coth(2\beta)-2\big),
```

and for $`S_z=-S'_z`$

```math
Y_z=e^{\beta}(2S_z)\frac{-e^{-\beta}}{2\sinh2\beta}(-2S_z)e^{\beta}=\frac{2e^{\beta}}{\sinh2\beta}=k_1(S_z,S'_z)\big(2\coth(2\beta)+2\big).
```

So the double sum equals $`k(S,S')\sum_Cv_C\,\partial_Cg(S)\partial_Cg(S')`$ with $`0\le v_C\le V^{|C|}`$. The inequality of Cauchy and Schwarz for the sum over $`C`$ gives the claim. $`\square`$

**2.4 One alternating pattern.** Let $`s`$ be real and let $`g_s=\mathsf T(e^{-sF})`$, that is $`g_s(S)=E_\xi e^{-sF(S\xi)}\gt 0`$.

**Lemma 2.5.** For $`i\in\{1,2\}`$, $`\displaystyle E_N\prod_xg_s(S_x)^{2(-1)^{x_i}}\le\Big(E_N\prod_x\frac{E_\xi e^{-2sF(S_x\xi)}}{(E_\xi e^{-sF(S_x\xi)})^2}\Big)^{1/2}.`$

*Proof.* By symmetry let $`i=1`$. Let $`\mathbf S=(S^1,\dots,S^N)`$ be the configuration of one line $`x_1=c`$ of $`N`$ columns. The weight of $`T_N`$ is a product over $`c`$ of transfer matrices $`\mathcal T=\mathcal W\mathcal K\mathcal W`$. Here $`\mathcal K=k\otimes\cdots\otimes k`$ ($`N`$ factors) contains the bonds between two lines. $`\mathcal W`$ is a positive diagonal matrix, the square root of the weight of all terms inside one line. So $`\mathcal T`$ is symmetric and positive definite and $`E_N\prod_x\phi_{x_1}(S_x)=\mathrm{Tr}\prod_c(\Phi_c\mathcal T)/\mathrm{Tr}\,\mathcal T^N`$, where $`\Phi_c`$ is the multiplication by $`\prod_j\phi_c(S^j)`$. Let $`\mathcal G`$ be the multiplication by $`\prod_jg_s(S^j)`$ and $`\mathcal B=\mathcal G\mathcal T\mathcal G^{-1}`$, so $`\mathcal B^{\mathsf t}=\mathcal G^{-1}\mathcal T\mathcal G`$. Since the trace is cyclic,

```math
\mathrm{Tr}(\mathcal G^{2}\mathcal T\mathcal G^{-2}\mathcal T)^{N/2}=\mathrm{Tr}(\mathcal G\mathcal T\mathcal G^{-1}\cdot\mathcal G^{-1}\mathcal T\mathcal G)^{N/2}=\mathrm{Tr}(\mathcal B\mathcal B^{\mathsf t})^{N/2}=\|\mathcal B\|_{(N)}^N,
```

where $`\|\cdot\|_{(p)}`$ is the Schatten norm. As diagonal matrices commute, $`\mathcal B=\mathcal W\,b_N\,\mathcal W`$ with $`b_N=\mathcal G\mathcal K\mathcal G^{-1}=b\otimes\cdots\otimes b`$ and $`b=g_skg_s^{-1}`$. Hence $`\mathcal B=(\mathcal W\mathcal K^{1/2})(\mathcal K^{-1/2}b_N\mathcal W)`$. By Hölder's inequality for Schatten norms

```math
\|\mathcal B\|_{(N)}^N\le\|\mathcal W\mathcal K^{1/2}\|_{(2N)}^N\,\|\mathcal K^{-1/2}b_N\mathcal W\|_{(2N)}^N=\big(\mathrm{Tr}\,\mathcal T^N\big)^{1/2}\big(\mathrm{Tr}(\mathcal Wb_N^{\mathsf t}\mathcal K^{-1}b_N\mathcal W)^N\big)^{1/2}.
```

The matrix $`b_N^{\mathsf t}\mathcal K^{-1}b_N`$ is the tensor product of $`N`$ copies of $`b^{\mathsf t}k^{-1}b`$. By Lemma 2.4 its entries are in modulus at most those of $`\mathcal Q\mathcal K\mathcal Q`$, where $`\mathcal Q`$ is the multiplication by $`\prod_jQ(S^j)^{1/2}`$ and $`Q`$ belongs to $`g=g_s`$. All entries of $`\mathcal W`$, $`\mathcal K`$ and $`\mathcal Q`$ are nonnegative, so the last trace is at most $`\mathrm{Tr}(\mathcal W\mathcal Q\mathcal K\mathcal Q\mathcal W)^N=\mathrm{Tr}(\mathcal Q^2\mathcal T)^N=\mathrm{Tr}\,\mathcal T^N\cdot E_N\prod_xQ(S_x)`$. Divide by $`\mathrm{Tr}\,\mathcal T^N`$. By Lemma 2.3 with $`f=e^{-sF}`$,

```math
Q(S)\le1+\frac{\mathrm{Var}_\xi e^{-sF(S\xi)}}{(E_\xi e^{-sF(S\xi)})^2}=\frac{E_\xi e^{-2sF(S\xi)}}{(E_\xi e^{-sF(S\xi)})^2}.\ \square
```

There is no term that is linear in $`s`$ on the right, and the right side contains one column at a time. This is the reason why the logarithm of the exponential moment is quadratic in the coefficients $`a_b`$.

**2.5 End of the proof.** Let $`\tilde F=\mathsf TF`$ and $`R_s(S)=\log E_\xi\exp\big(-s(F(S\xi)-\tilde F(S))\big)`$. So $`g_s=e^{-s\tilde F+R_s}`$, and $`R_s\ge0`$ by Jensen's inequality. The ratio in Lemma 2.5 is $`e^{R_{2s}-2R_s}\le e^{R_{2s}}`$. Also by Jensen's inequality, now in $`\xi'`$, and since $`\xi,\xi'`$ can be exchanged,

```math
e^{R_s(S)}\le E_{\xi,\xi'}e^{-s(F(S\xi)-F(S\xi'))}=E_{\xi,\xi'}\cosh\big(s(F(S\xi)-F(S\xi'))\big)=:\Gamma_s(S).\qquad(2.2)
```

$`\Gamma_s`$ is even in $`s`$ and nondecreasing in $`|s|`$.
Consider first the torus $`T_N`$ and real numbers $`a_b`$ on its bonds. By the inequality of Cauchy and Schwarz the exponential of the sum over all bonds is bounded by the two directions $`i=1,2`$ separately with $`2a_b`$:

```math
E_N\exp\Big(\sum_ba_b(\tilde F(S_y)-\tilde F(S_x))\Big)\le\prod_{i=1,2}\Big(E_N\exp\Big(\sum_{b=(x,x+e_i)}2a_b(\tilde F(S_{x+e_i})-\tilde F(S_x))\Big)\Big)^{1/2}.
```

For a bond $`b=(x,y)`$ put $`s=4a_b`$. Then

```math
e^{2a_b(\tilde F(S_y)-\tilde F(S_x))}=\Big(\frac{g_s(S_x)}{g_s(S_y)}\Big)^{1/2}e^{(R_s(S_y)-R_s(S_x))/2}\le\Big(\frac{g_s(S_x)}{g_s(S_y)}\Big)^{1/2}\big(e^{R_s(S_y)}\big)^{1/2}.
```

Use Cauchy and Schwarz again, then Lemma 2.1 (b) for the first factor and Lemma 2.1 (a) for the second (each column occurs once as $`y`$). For $`h(S,S')=g_s(S)/g_s(S')`$ the product in the definition of $`\|h\|_{N,i}`$ contains $`g_s(S_y)`$ twice with exponent $`1`$ if $`y_i`$ is even and twice with exponent $`-1`$ if $`y_i`$ is odd. So by Lemma 2.5 $`\|h\|_{N,i}\le\|e^{R_{2s}}\|_N^{1/2}`$. Together

```math
E_N\exp\Big(\sum_{b=(x,x+e_i)}2a_b(\tilde F(S_{x+e_i})-\tilde F(S_x))\Big)\le\prod_b\|e^{R_{8a_b}}\|_N^{1/4}\,\|e^{R_{4a_b}}\|_N^{1/2}\le\prod_b\|\Gamma_{8a_b}\|_N^{3/4}.
```

Since $`\Gamma\ge1`$, the whole expectation is at most $`\prod_b\|\Gamma_{8a_b}\|_N^{3/8}\le\prod_b\|\Gamma_{8a_b}\|_N^{1/2}`$.
For the state $`\nu`$ take a square $`\Lambda`$ of side $`2^p`$ that contains all bonds with $`a_b\neq0`$ and apply Lemma 2.2 to $`G=\exp(\sum_ba_b(\tilde F(S_y)-\tilde F(S_x)))`$. The copies $`G_j`$ are of the same form, with coefficients $`\pm a_b`$ on the reflected bonds. So $`E_N\prod_jG_j\le\prod_b\|\Gamma_{8a_b}\|_N^{4^r/2}`$. Take the power $`4^{-r}`$ and let $`r\to\infty`$. $`\square`$

**Corollary 2.6.** Let $`\Delta=|F(S\xi)-F(S\xi')|`$ and $`\mathsf k_F=\sum_{j\ge0}(j+1)^2\|P_{\xi,\xi'}(\Delta\ge j)\|`$. If $`16|a_b|\max|F|\le1`$ for all $`b`$, then the left side in Theorem 2 is at most $`\exp(32\,\mathsf k_F\sum_ba_b^2)`$.

*Proof.* We have $`8|a_b|\Delta\le1`$ and $`\cosh y\le1+y^2`$ for $`|y|\le1`$. So $`\Gamma_{8a_b}\le1+64a_b^2E_{\xi,\xi'}\Delta^2`$, and $`\Delta^2\le\sum_{j\ge0}(j+1)^21\{\Delta\ge j\}`$, a finite sum. By Lemma 2.1 (c) $`\|\Gamma_{8a_b}\|\le1+64a_b^2\mathsf k_F\le e^{64a_b^2\mathsf k_F}`$. $`\square`$

**2.6 Coefficients.** For $`r\ge1`$ let $`\Lambda_r=[0,r)^2`$. For a function $`f`$ on $`\mathbb Z^2`$ write $`\langle f\rangle_A`$ for its mean over $`A`$.

**Lemma 2.7.** Let $`r\ge1`$, $`K\ge0`$ and $`L=2^Kr`$. (a) There are $`a_b`$ on the bonds inside $`\Lambda_L`$ with $`\sum_{b=(x,y)}a_b(f(y)-f(x))=\langle f\rangle_{\Lambda_L}-\langle f\rangle_{\Lambda_r}`$ for all $`f`$, $`|a_b|\le2/r`$ and $`\sum_ba_b^2\le40K`$. (b) If $`|x-y|_\infty\le L`$ and $`r=1`$ there are finitely many nonzero $`a_b`$ with $`\sum_ba_b(f(y')-f(x'))=f(y)-f(x)`$ for all $`f`$, where $`b=(x',y')`$, and $`\sum_ba_b^2\le300(K+1)`$.

*Proof.* (a) Let $`r_k=2^kr`$. $`\Lambda_{2r_k}`$ is the union of four translates $`\Lambda_{r_k}+r_ke`$, $`e\in\{0,1\}^2`$. For a square $`\Lambda`$ of side $`\rho`$,

```math
\langle f\rangle_{\Lambda+\rho e_i}-\langle f\rangle_\Lambda=\rho^{-2}\sum_{x\in\Lambda}\sum_{j=0}^{\rho-1}\big(f(x+(j+1)e_i)-f(x+je_i)\big).
```

A given bond occurs for at most $`\rho`$ pairs $`(x,j)`$, so its coefficient is at most $`1/\rho`$. Reach $`\Lambda_{r_k}+r_k(1,1)`$ by a step in direction 1 and one in direction 2. So $`\langle f\rangle_{\Lambda_{r_{k+1}}}-\langle f\rangle_{\Lambda_{r_k}}`$ is a sum with coefficients of modulus at most $`\frac14\cdot2/r_k\le1/r_k`$ on the bonds inside $`\Lambda_{r_{k+1}}`$. Add these for $`0\le k\lt K`$. A bond inside $`\Lambda_{r_{j+1}}`$ and not inside $`\Lambda_{r_j}`$ gets at most $`\sum_{k\ge j}1/r_k\le2/r_j`$, and there are at most $`2r_{j+1}^2=8r_j^2`$ such bonds. They contribute at most $`32`$ to $`\sum a_b^2`$. The bonds inside $`\Lambda_r`$ contribute at most $`2r^2\cdot4/r^2=8`$. The sum is at most $`32K+8\le40K`$ if $`K\ge1`$, and it is $`0`$ if $`K=0`$.
(b) Go from $`x`$ to the mean over $`x+\Lambda_L`$ and from $`y`$ to the mean over $`y+\Lambda_L`$ by (a), and compare the two means by a shift by $`y-x`$, one coordinate after the other. The shift by $`j_0e_i`$ with $`j_0\le L`$ gives coefficients of modulus at most $`j_0/L^2\le1/L`$ on at most $`2L^2`$ bonds, so each of the two shifts contributes at most $`2`$. On each bond $`(t_1+t_2+t_3+t_4)^2\le3(t_1^2+t_2^2+2t_3^2+2t_4^2)`$ for the four coefficients, so the total is at most $`3(40K+40K+4+4)\le300(K+1)`$. $`\square`$

**Corollary 2.8.** If $`\mathsf k_F\lt \infty`$, then $`E_\nu(\mathsf TF(S_x)-\mathsf TF(S_y))^2\le19200\,\mathsf k_F(K+1)`$ for $`|x-y|_\infty\le2^K`$.

*Proof.* Let $`X=\mathsf TF(S_y)-\mathsf TF(S_x)`$. For small $`\lambda\gt 0`$ Corollary 2.6 with the coefficients $`\lambda a_b`$ gives $`E_\nu e^{\lambda X}\le\exp(32\mathsf k_F\lambda^2\cdot300(K+1))`$. By translation invariance $`E_\nu X=0`$. So $`E_\nu X^2=\lim_{\lambda\to0}2\lambda^{-2}(E_\nu e^{\lambda X}-1)\le2\cdot9600\,\mathsf k_F(K+1)`$. $`\square`$

---

## 3. Two lemmas on sets of cells

Cells are points of $`\mathbb Z^3`$. "Adjacent" means nearest neighbours. "$`*`$-adjacent" means different and at sup-distance 1. A box is a product of three intervals of $`\mathbb Z`$, possibly infinite.

**Lemma 3.1.** Let $`G`$ be a box, $`\Gamma\subset G`$ a $`*`$-connected set and $`O`$ a connected component of $`G\setminus\Gamma`$. Then the set $`Y`$ of cells of $`O`$ that are $`*`$-adjacent to $`\Gamma`$ is connected.

This type of statement is due to Kesten and to Deuschel and Pisztora, and Timár (arXiv:0711.1713) gave graph-theoretic proofs. We include a proof.

*Proof.* Let $`H`$ be the graph on $`G`$ with all nearest-neighbour edges and all $`*`$-edges with at least one end in $`\Gamma`$. Every $`*`$-edge lies in a unit cube (a $`2\times2\times2`$ block, or the smaller block that a thin box allows). In that block its ends are joined by a nearest-neighbour path, which together with the edge forms a cycle of $`H`$ in the block. The nearest-neighbour cycles of a box are sums modulo 2 of unit squares. So every cycle of $`H`$ is a sum modulo 2 of cycles of $`H`$ that each lie in one block. Suppose $`Y=Y_1\cup Y_2`$ with both parts nonempty and no nearest-neighbour edge between them. Let $`\Pi_i`$ be the set of edges of $`H`$ between $`\Gamma`$ and $`Y_i`$. Take one edge from each of $`\Pi_1,\Pi_2`$ and join their ends by a path in $`O`$ and by a $`*`$-path in $`\Gamma`$. This cycle meets $`\Pi_1`$ exactly once. So some cycle $`\gamma`$ of $`H`$ inside one block $`K`$ meets $`\Pi_1`$ an odd number of times. Then $`K`$ meets $`\Gamma`$, so every cell of $`O\cap K`$ is in $`Y`$. The cycle $`\gamma`$ enters and leaves $`Y_1`$ an even number of times. An edge of $`H`$ from $`Y_1`$ to a cell outside $`Y_1\cup\Gamma`$ is a nearest-neighbour edge, so its other end is in $`O\cap K\subset Y`$, hence in $`Y_2`$, which is excluded. So all entries and exits use $`\Pi_1`$, and their number is even, a contradiction. $`\square`$

For a finite $`*`$-connected $`\Gamma\subset\mathbb Z^3`$ let $`O_\infty(\Gamma)`$ be the infinite component of the complement and $`\hat\Gamma=\mathbb Z^3\setminus O_\infty(\Gamma)`$ the *fill*. The extents of $`\hat\Gamma`$ in the coordinate directions are those of $`\Gamma`$, so a line parallel to an axis meets $`\hat\Gamma`$ in at most $`|\Gamma|`$ cells.

**Lemma 3.2.** Let $`\Gamma_1,\Gamma_2`$ be finite, $`*`$-connected, disjoint and not $`*`$-adjacent to each other. If $`a\in\hat\Gamma_1`$ and $`b\in\hat\Gamma_2`$ are equal or adjacent, then $`\hat\Gamma_1\subset\hat\Gamma_2`$ or $`\hat\Gamma_2\subset\hat\Gamma_1`$.

*Proof.* Two $`*`$-adjacent cells of $`\Gamma_1`$ lie in a block, which contains no cell of $`\Gamma_2`$. So they are joined by a nearest-neighbour path outside $`\Gamma_2`$, and $`\Gamma_1`$ lies in one component of $`\mathbb Z^3\setminus\Gamma_2`$. If this is a finite component, then $`\Gamma_1\subset\hat\Gamma_2`$, so $`O_\infty(\Gamma_2)`$ is infinite, connected and avoids $`\Gamma_1`$. Hence $`O_\infty(\Gamma_2)\subset O_\infty(\Gamma_1)`$ and $`\hat\Gamma_1\subset\hat\Gamma_2`$. The same holds with the roles exchanged. In the remaining case $`\Gamma_1\subset O_\infty(\Gamma_2)`$ and $`\Gamma_2\subset O_\infty(\Gamma_1)`$. A finite component $`h`$ of $`\mathbb Z^3\setminus\Gamma_2`$ contains no cell of $`\Gamma_1`$, is connected and is adjacent to $`\Gamma_2\subset O_\infty(\Gamma_1)`$, so $`h\subset O_\infty(\Gamma_1)`$. Hence $`\hat\Gamma_2\cap\hat\Gamma_1=\emptyset`$. If $`a\in\hat\Gamma_1`$ is adjacent to $`b\in O_\infty(\Gamma_1)`$, then $`a\in\Gamma_1`$. In the same way $`b\in\Gamma_2`$. This contradicts that they are not $`*`$-adjacent. $`\square`$

**Lemma 3.3.** The number of $`*`$-connected sets with $`n`$ cells that contain a given cell is at most $`b^n`$, $`b=676`$.

*Proof.* A spanning tree is covered by a walk with $`2(n-1)`$ steps from the given cell, with at most 26 choices per step. $`\square`$

**Lemma 3.4 (fills in a cube).** Let $`Q`$ be a cube of $`M^3`$ cells and $`\mathfrak B\subset Q`$. For each $`*`$-component $`\Gamma`$ of $`\mathfrak B`$ in $`Q`$ let $`\hat\Gamma_Q=Q\setminus O`$, where $`O`$ is a largest component of $`Q\setminus\Gamma`$ (chosen by a fixed rule, and empty if $`\Gamma=Q`$). Then $`|\hat\Gamma_Q|\le45|\Gamma|^{3/2}`$, and all cells of $`Q\setminus\bigcup_\Gamma\hat\Gamma_Q`$ lie in one connected component of $`Q\setminus\mathfrak B`$.

*Proof.* Let $`B\subset Q`$ with $`|B|=v\le M^3/2`$. By Loomis and Whitney some coordinate projection of $`B`$ has at least $`v^{2/3}`$ points, so at least $`v^{2/3}`$ parallel lines meet $`B`$. At most $`v/M\le2^{-1/3}v^{2/3}`$ of these are contained in $`B`$. The other lines, at least $`c_0v^{2/3}`$ with $`c_0=1-2^{-1/3}\gt 0.206`$, contain an adjacent pair with one cell in $`B`$ and one outside.
If $`|O|\ge M^3/2`$, take $`B=\hat\Gamma_Q`$. In each pair the cell outside $`B`$ is in $`O`$, so the cell in $`B`$ is in $`\Gamma`$. So $`|\Gamma|\ge c_0|\hat\Gamma_Q|^{2/3}`$ and $`|\hat\Gamma_Q|\le c_0^{-3/2}|\Gamma|^{3/2}\lt 10.8|\Gamma|^{3/2}`$.
If $`|O|\lt M^3/2`$ and $`|\Gamma|\ge M^3/4`$, then $`|\hat\Gamma_Q|\le M^3\le4|\Gamma|`$. If $`|O|\lt M^3/2`$ and $`|\Gamma|\lt M^3/4`$, the components of $`Q\setminus\Gamma`$ have total size above $`3M^3/4`$, and a union $`B`$ of some of them satisfies $`M^3/4\le|B|\le M^3/2`$ (take one of size at least $`M^3/4`$, or add smaller ones until this size is reached). In each pair the cell outside $`B`$ is in $`\Gamma`$. So $`|\Gamma|\ge c_04^{-2/3}M^2`$ and $`|\hat\Gamma_Q|\le M^3\le42.8|\Gamma|^{3/2}`$.
For the last claim let $`y,y'\in Q\setminus\bigcup\hat\Gamma_Q`$ and take a nearest-neighbour path in $`Q`$ from $`y`$ to $`y'`$. Treat the components $`\Gamma`$ one after another. If the path meets $`\Gamma`$, the cells before the first visit and after the last visit are in the component $`O`$ of $`\Gamma`$ and adjacent to $`\Gamma`$. By Lemma 3.1 they are joined inside the cells of $`O`$ that are $`*`$-adjacent to $`\Gamma`$. These cells are not in $`\mathfrak B`$. Replace the middle part by this path. The new path avoids $`\Gamma`$ and meets no component that was avoided before. At the end the path avoids $`\mathfrak B`$. $`\square`$

---

## 4. Good cells (Theorem 4, first part)

Fix $`0\lt \delta\le m/8`$. Let $`q`$ be a large even integer and $`s=\lfloor\sqrt q\rfloor`$. The cell with index $`c=(X,Z)\in\mathbb Z^2\times\mathbb Z`$ is the cube $`qc+[0,q)^3`$ of sites. Its *segments* are the $`q^2`$ sets $`\{x\}\times[qZ,qZ+q)`$. Let $`c^+`$ be the set of sites at sup-distance at most 1 from the cell.

Let $`\mathcal D`$ be a finite box of sites and $`P_{\mathcal D}`$ the Ising measure on $`\mathcal D`$ with free boundary condition and no field, coupled to the random-cluster measure with $`p=1-e^{-2\beta}`$. A cell is *interior* if $`\Lambda_{2s}(v)\subset\mathcal D`$ for all $`v\in c^+`$. Let $`D_v`$ be the event that $`v`$ is joined to $`\partial\Lambda_s(v)`$ by open edges in $`\Lambda_s(v)`$. An interior cell is *good* if

- (g1) $`U_s(v)`$ holds for every $`v\in c^+`$,
- (g2) in every segment the number of sites $`v`$ for which $`D_v`$ occurs is between $`(m-\delta)q`$ and $`(m+\delta)q`$,
- (g3) in every segment the sum of $`\sigma_v`$ over the sites for which $`D_v`$ does not occur is at most $`\delta q`$ in modulus.

**Lemma 4.1.** (a) To a good cell belongs a sign $`s_c`$ such that the mean of $`\sigma`$ over each segment differs from $`s_cm`$ by at most $`2\delta`$. (b) Adjacent good cells have the same sign.

*Proof.* Let $`v,v'\in c^+`$ be neighbours, $`v'=v+e_i`$. The crossing cluster $`\mathcal C_s(v)`$ contains a path between the two faces of $`\Lambda_s(v)`$ orthogonal to $`e_i`$. The part after its last visit to the first of these faces lies in $`\Lambda_s(v')`$ and has extent at least $`2s-1\ge s`$. By $`U_s(v')`$ it belongs to $`\mathcal C_s(v')`$. So all $`\mathcal C_s(v)`$, $`v\in c^+`$, belong to one open cluster $`\mathcal C`$ of the whole configuration. Let $`s_c`$ be its spin. If $`D_v`$ occurs, there is an open path of extent at least $`s`$ from $`v`$ in $`\Lambda_s(v)`$, so $`v\in\mathcal C_s(v)`$ and $`\sigma_v=s_c`$. With (g2) and (g3) this gives (a). If $`c,c'`$ are adjacent there are adjacent sites $`v\in c`$, $`v'\in c'`$, and $`v'\in c^+`$. So the same cluster serves both cells. $`\square`$

If $`D_v`$ does not occur, the open cluster of $`v`$ stays inside $`\Lambda_{s-1}(v)`$, so it has at most $`2s`$ sites on a segment.

**Theorem 4 (first part).** For every $`\delta`$ there is $`\rho(q)\to0`$ as $`q\to\infty`$ such that for every box $`\mathcal D`$ and every finite set $`\mathcal Q`$ of interior cells, $`P_{\mathcal D}(\text{all cells in }\mathcal Q\text{ are bad})\le\rho(q)^{|\mathcal Q|}`$.

*Proof.* *One cell, edges.* All conditions (g1) and (g2) concern edges at distance at most $`2s+1\lt q/2`$ from the cell. Condition on all edges outside this neighbourhood. By (uni) and the domain Markov property, (g1) fails with probability at most $`(q+2)^3e^{-cs}`$. For (g2) let $`v`$ be given and condition on all edges outside $`\Lambda_{2s}(v)`$. The event $`D_v`$ is increasing and depends on the edges in $`\Lambda_s(v)`$. By monotonicity in the boundary condition and (mix) its conditional probability is at least

```math
\varphi^0_{\Lambda_{2s}}(D_v)\ge\varphi^1_{\Lambda_{2s}}(D_v)-e^{-cs}\ge\varphi^1_{\Lambda_{2s}}(v\leftrightarrow\partial\Lambda_{2s})-e^{-cs}\ge m-e^{-cs},
```

because $`\varphi^1_\Lambda(v\leftrightarrow\partial\Lambda)`$ is the mean spin at $`v`$ with plus boundary condition, which is at least $`m`$. It is at most $`\varphi^1_{\Lambda_s}(v\leftrightarrow\partial\Lambda_s)`$, the mean spin at the centre of $`\Lambda_s`$ with plus boundary condition, which tends to $`m`$ as $`s\to\infty`$. So for large $`q`$ it is in $`[m-\delta/2,m+\delta/2]`$. Split a segment into $`5s`$ classes of sites with spacing $`5s`$. Within a class, expose the events one after another. Each earlier event is determined by edges outside the next $`\Lambda_{2s}(v)`$. So the number of occurrences in a class of size $`k`$ is stochastically between two binomial variables with parameters $`m-\delta/2`$ and $`m+\delta/2`$. By Hoeffding's inequality it leaves $`[(m-\delta)k,(m+\delta)k]`$ with probability at most $`2e^{-\delta^2k/2}`$, and $`k\ge\lfloor q/5s\rfloor\ge\lfloor\sqrt q/5\rfloor`$. Sum over the classes and the $`q^2`$ segments. So (g1) and (g2) fail with conditional probability at most $`\rho_1(q)\to0`$.

*One cell, spins.* Given all edges, the signs of different clusters are independent and fair. In (g3) each cluster contributes at most $`2s`$ sites to a segment, and the squares of these numbers add up to at most $`2sq`$. By Hoeffding's inequality (g3) fails for some segment with probability at most $`h(q)=2q^2e^{-\delta^2q/(4s)}\to0`$.

*Many cells.* Among the residue classes of the indices modulo 2 one contains at least $`|\mathcal Q|/8`$ cells of $`\mathcal Q`$. Different cells of a class have a gap of at least $`q`$ between them, so their neighbourhoods of width $`2s+1\lt q/2`$ are disjoint. The clusters that enter (g3) for different cells of the class are different. So, given all edges, the failures of (g3) in different cells are independent. Hence the probability that all cells of the class are bad is at most $`E\prod_c(1_{\text{(g1) or (g2) fails for }c}+h)`$. Condition on the edges outside the neighbourhood of one cell after another. This gives at most $`(\rho_1+h)^{|\mathcal Q|/8}`$. Put $`\rho(q)=(\rho_1(q)+h(q))^{1/8}`$. $`\square`$

**Remark 4.2 (mixing is not needed in Part I).** Theorem 4 and Lemma 4.1, and with them Part I, hold if (mix) is replaced by the following statement for cluster weight 2 on $`\mathbb Z^3`$ and $`p\gt p_c`$.

- (unique) The measures $`\varphi^\xi_\Lambda`$ converge to one measure $`\varphi`$ as $`\Lambda\uparrow\mathbb Z^3`$, for every choice of boundary conditions.

(unique) is quoted in Section 1.2 of arXiv:1808.00439 from Bodineau (2006) and Raoufi.

*Proof.* (mix) was used only for the lower bound of $`\varphi^0_{\Lambda_{2s}(v)}(D_v)`$. Here it is enough to show that this probability is at least $`m-\delta/2`$ for large $`s`$. Choose $`r`$ so large that (uni) holds for $`k\ge r`$ and $`e^{-cr}/(1-e^{-cr})\le\delta/4`$. For $`s\gt 2r`$ put $`k_0=s`$ and $`k_{i+1}=\lceil k_i/2\rceil`$, and stop at the first $`k_j\le2r`$. Then $`r\lt k_j\le2r`$. Suppose that $`U_{k_i}(v)`$ holds for $`0\le i\le j`$ and that $`v`$ is joined to $`\partial\Lambda_{k_j}(v)`$ inside $`\Lambda_{k_j}(v)`$. This path has extent at least $`k_j`$, so $`v`$ is in the crossing cluster of $`\Lambda_{k_j}(v)`$. If $`v`$ is in the crossing cluster of $`\Lambda_{k_i}(v)`$, this cluster contains a path of extent at least $`2k_i\ge k_{i-1}`$, so it is part of the crossing cluster of $`\Lambda_{k_{i-1}}(v)`$. After $`j`$ steps $`v`$ is in the crossing cluster of $`\Lambda_s(v)`$, and $`D_v`$ occurs. Since $`\Lambda_{2k_i}(v)\subset\Lambda_{2s}(v)`$, the domain Markov property and (uni) bound the probability that $`U_{k_i}(v)`$ fails by $`e^{-ck_i}`$. As $`k_{i-1}\ge2k_i-1\ge k_i+r`$, these bounds add up to at most $`\sum_{h\ge1}e^{-crh}\le\delta/4`$. So

```math
\varphi^0_{\Lambda_{2s}(v)}(D_v)\ge\varphi^0_{\Lambda_{2s}(v)}(v\leftrightarrow\partial\Lambda_{k_j}(v))-\delta/4.
```

For each of the finitely many values $`k_j\in(r,2r]`$ the probability on the right converges to $`\varphi(v\leftrightarrow\partial\Lambda_{k_j}(v))`$ as $`s\to\infty`$ by (unique). This limit is also the limit of $`\varphi^1_\Lambda(v\leftrightarrow\partial\Lambda_{k_j}(v))\ge\varphi^1_\Lambda(v\leftrightarrow\partial\Lambda)\ge m`$. So the left side is at least $`m-\delta/2`$ for large $`s`$. $`\square`$

---

## 5. The filtered observable

**Scales.** Put $`\kappa=2^{60}`$, $`k_0=1`$, $`k_1=\kappa`$. Given the length $`|W|`$, as long as $`k_i^{1/8}\lt \log|W|`$ let $`k_{i+1}=\min(\lfloor\exp(k_i^{1/8})\rfloor,\lceil(\log|W|)^{16}\rceil)`$. Let $`k_I`$ be the last one. Put

```math
a_i=2^{-i},\quad s_i=\lceil k_i^{1/4}\rceil,\quad r_i=\lceil a_ik_i/(12k_{i-1})\rceil,\quad m_i=r_1\cdots r_i,\quad k_{I+1}=\max(|W|,k_I).
```

The procedure stops, because $`k_{i+1}\ge k_i^2`$ (shown next) and the value $`\lceil(\log|W|)^{16}\rceil`$ satisfies the stopping rule. We use the following inequalities for $`1\le i\le I`$.

- (s1) $`k_i\ge k_{i-1}^2`$ for $`i\ge2`$, so $`k_i\ge\kappa^{2^{i-1}}`$, $`k_{i-1}\le k_i/2`$, and $`k_1+\dots+k_i\le2k_i`$.
- (s2) $`\log k_{i+1}\le k_i^{1/8}`$, also for $`i=I`$.
- (s3) $`m_i\ge k_i^{0.9}`$, and $`\sum_{l\le i}\log(12e\,k_{l-1}/a_l)/m_{l-1}\le5`$ with $`m_0=1`$.
- (s4) $`\log(70e)+(i+1)\log4+2\log s_i+2\log k_{i+1}\le m_i`$, and $`2^{-(i+1)}m_i/s_i^2\ge2k_i^{0.3}`$, and $`(i+1)\log2+\log k_{i+1}\le2k_i^{1/8}`$.
- (s5) $`18k_{i+1}e^{-2s_i}\le2^{-i}`$ for $`i\lt I`$, and $`84k_{I+1}e^{-2s_I}\le1`$.

*Proof.* (s1): $`u=x^{1/8}\ge2^{7.5}\gt 181`$ satisfies $`e^u\ge u^{16}+1`$, so $`\lfloor\exp(x^{1/8})\rfloor\ge x^2`$. The other term is at least $`k_i^2`$ because $`\log|W|\gt k_i^{1/8}`$. (s2) holds by construction, by the stopping rule, and by $`\log x\le x^{1/8}`$ for $`x\ge\kappa`$. (s3): $`m_i\ge k_i\prod_{l\le i}2^{-l}/12`$, and $`\sum_{l\le i}(l+\log_212)\le i(i+1)/2+3.59i\le0.1\cdot60\cdot2^{i-1}\le0.1\log_2k_i`$ (for $`i=1,2,3`$ the two sides are $`4.59\le6`$, $`10.18\le12`$, $`16.77\le24`$, and from then on the right side doubles while the left side grows by a factor below 2). The sum has first term $`\log(24e)\lt 4.18`$, and the others are at most $`\log(12e2^lk_{l-1})/k_{l-1}^{0.9}\lt 10^{-10}2^{-l}`$. 

For (s4) and (s5) put $`x=k_i^{1/8}`$. By (s1) $`x\ge2^{7.5\cdot2^{i-1}}\ge2^{7.5}\gt 181`$. Hence $`i+1\le2^i\le\frac{2}{7.5}\log_2x\le0.4\log x`$. Also $`x^2\le s_i\le2x^2`$, $`\log k_{i+1}\le x`$ by (s2), and $`m_i\ge x^{7.2}`$ by (s3). We use that $`x-5\log x`$ is increasing for $`x\ge5`$ and is above 154 at $`x=181`$.
(s4), first part: the left side is at most $`5.25+0.4\cdot1.39\log x+2\log2+4\log x+2x\le6.7+4.6\log x+2x\le3x\le x^{7.2}\le m_i`$.
(s4), second part: $`2^{-(i+1)}m_i/s_i^2\ge2^{-(i+1)}k_i^{0.9}/(4k_i^{1/2})=2^{-(i+3)}k_i^{0.4}`$. This is at least $`2k_i^{0.3}`$ because $`k_i^{0.1}\ge2^{6\cdot2^{i-1}}\ge2^{i+4}`$ (for $`i=1`$ the exponents are 6 and 5, and the left one doubles with each step).
(s4), third part: the left side is at most $`0.4\log2\log x+x\le2x`$.
(s5): $`\log18+\log k_{i+1}+i\log2-2s_i\le2.9+x+0.3\log x-2x^2\lt 0`$, and $`\log84+\log k_{I+1}-2s_I\le4.5+x-2x^2\lt 0`$, since (s2) holds also for $`i=I`$. $`\square`$

**Definition.** Let $`\mathrm{clip}(x)=\max(-1,\min(1,x))`$. For a column $`S`$ and $`Z\in\mathbb Z`$ let

```math
v^0_Z(S)=\mathrm{clip}\Big(\frac2{\gamma mq}\sum_{z=qZ}^{qZ+q-1}\sigma_z\Big),\quad v^i_Z(S)=\mathrm{clip}\Big(\frac{1+a_i}{k_i}\sum_{j=0}^{k_i-1}v^{i-1}_{Z+j}(S)\Big),\quad F_W(S)=\sum_{Z\in W}v^I_Z(S).
```

This function will be evaluated at $`S\xi`$, where $`\xi`$ is the noise of Section 0. The factor $`1/\gamma`$ in $`v^0`$ compensates the loss of magnetization that the noise causes. Let $`W^+`$ be the set of integers at distance at most $`10k_I`$ from $`W`$. The condition in Theorem 3 is

```math
q\,(\max_{Z\in W^+}|Z|+2k_I+10)\le n/2.\qquad(5.1)
```

**Fit cells.** Let $`\mathcal D`$ be a box of sites. Give each column $`x`$ two independent noises $`\xi_x,\xi'_x`$, independent of everything else. For a cell column $`X\in\mathbb Z^2`$ let $`x(X)=qX`$ be its first column, the *representative*. A good cell $`c=(X,Z)`$ is *noisy* if for $`\zeta=\xi_{x(X)}`$ or for $`\zeta=\xi'_{x(X)}`$ the sum $`\sum_{z=qZ}^{qZ+q-1}\sigma_{(x(X),z)}(\zeta_z-\gamma)`$ exceeds $`\gamma mq/4`$ in modulus. An interior cell is *fit* if it is good and not noisy.

If a cell is fit with sign $`s_c`$, then by Lemma 4.1 and $`2\delta\le m/4`$ the mean of $`\sigma`$ over its segment in the representative column times $`s_c`$ is at least $`\frac34m`$. So the mean of $`\sigma\xi`$ over this segment times $`s_c`$ is at least $`\frac34\gamma m-\frac14\gamma m`$, and the same holds for $`\xi'`$. Hence $`v^0_Z(S_{x(X)}\xi)=v^0_Z(S_{x(X)}\xi')=s_c`$.
Given $`\sigma`$ and the edges, the variables $`\sigma_z\zeta_z`$ in one segment are independent with values $`\pm1`$. By Hoeffding's inequality a good cell is noisy with conditional probability at most $`h'=4\exp(-\gamma^2m^2q/32)`$, independently for different cells. So with Theorem 4, for every finite set $`\mathcal Q`$ of interior cells,

```math
P_{\mathcal D}(\text{no cell of }\mathcal Q\text{ is fit})\le\sum_{\mathcal Q'\subset\mathcal Q}\rho^{|\mathcal Q'|}h'^{\,|\mathcal Q\setminus\mathcal Q'|}=\rho_*^{|\mathcal Q|},\qquad\rho_*=\rho_*(q)=\rho(q)+4e^{-\gamma^2m^2q/32}\to0\quad(q\to\infty).\qquad(5.2)
```

**Two copies of the noise.** Fix a cell column $`X`$, let $`S=S_{x(X)}`$ and write $`v^i=v^i(S\xi)`$, $`w^i=v^i(S\xi')`$ for the two noises of the representative column. Let $`U_i`$ be the set of $`Z`$ for which it is *not* true that $`v^i_Z=w^i_Z\in\{-1,1\}`$, and $`\Delta^i_Z=|v^i_Z-w^i_Z|`$. Then $`\Delta^i_Z\le1_{U_i}(Z)\frac{1+a_i}{k_i}\sum_{j\lt k_i}\Delta^{i-1}_{Z+j}`$, because clip is 1-Lipschitz. Iterate, and note that each $`Z_0`$ lies in $`[Z,Z+k_i)`$ for $`k_i`$ values of $`Z`$, that $`\Delta^0\le2`$ and that $`\prod(1+a_i)\le e`$. This gives

```math
|F_W(S\xi)-F_W(S\xi')|\le\sum_{Z\in W}\Delta^I_Z\le2e\,|R|,\qquad(5.3)
```

where $`R`$ is the set of $`Z_0`$ with $`\Delta^0_{Z_0}\ne0`$ for which there are $`Z_i\in U_i`$, $`1\le i\le I`$, with $`Z_I\in W`$ and $`0\le Z_0-Z_i\le k_1+\dots+k_i\le2k_i`$. For $`Z_0\in R`$ the cell $`(X,Z_0)`$ is not fit.

**Components.** Work in a box $`\mathcal D`$. Let $`\mathfrak B`$ be the set of interior cells that are not fit and consider its $`*`$-components. Let $`V_i`$ be the union of the components with at least $`s_i`$ cells. For a set $`V`$ of cells let $`V(X)=\{Z:(X,Z)\in V\}`$. Let $`E^{(i)}_0(X)`$ be the set of $`Z`$ such that $`(X,Z)\in\hat\Gamma`$ for some component $`\Gamma`$ with fewer than $`s_i`$ cells, and for $`1\le l\le i`$

```math
E^{(i)}_l(X)=\{Z:|E^{(i)}_{l-1}(X)\cap[Z,Z+k_l)|\ge a_lk_l/4\}.
```

Call the cell column $`X`$ *inner* if all cells $`(X',Z)`$ with $`|X'-X|_\infty\le s_I+2`$ and $`Z`$ at distance at most $`s_I+2`$ from $`W^+`$ are interior.

**Lemma 5.1.** Let $`X`$ be inner, $`[Z,Z+2k_i]\subset W^+`$ and $`Z\in U_i`$. Then $`V_i(X)\cap[Z,Z+2k_i]\ne\emptyset`$ or $`Z\in E^{(i)}_i(X)`$.

*Proof.* Suppose $`V_i(X)`$ does not meet $`J=[Z,Z+2k_i]`$. We show first that all $`Z'\in J\setminus E_0^{(i)}(X)`$ belong to fit cells with one common sign. Such a cell is not in $`V_i`$ and not in a smaller component, so it is fit. Two consecutive ones have the same sign by Lemma 4.1. Now let $`Z_1\lt Z_2`$ be in $`J\setminus E_0^{(i)}`$ with all heights between them in $`E_0^{(i)}`$ and at least one such height. By Lemma 3.2 the fills that cover this gap are contained in one fill $`\hat\Gamma`$, with $`|\Gamma|\lt s_i`$. The cells at $`Z_1`$ and $`Z_2`$ are outside $`\hat\Gamma`$ and adjacent to cells of $`\hat\Gamma`$, which are then in $`\Gamma`$. So both are in $`O_\infty(\Gamma)`$ and $`*`$-adjacent to $`\Gamma`$. By Lemma 3.1 they are joined by a nearest-neighbour path of cells of $`O_\infty(\Gamma)`$ that are $`*`$-adjacent to $`\Gamma`$. These cells are interior because $`X`$ is inner, and fit because $`\Gamma`$ is a whole $`*`$-component. So the signs agree. Call the common sign $`\varsigma`$ (if there is no such $`Z'`$ take $`\varsigma=1`$).
Hence $`v^0=w^0=\varsigma`$ on $`J\setminus E^{(i)}_0`$. By induction on $`l\le i`$, $`v^l_{Z'}=w^l_{Z'}=\varsigma`$ for all $`Z'\ge Z`$ with $`Z'\notin E^{(i)}_l`$ and $`Z'+k_1+\dots+k_l\le Z+2k_i`$: fewer than $`a_lk_l/4`$ of the values averaged differ from $`\varsigma`$, so $`\varsigma`$ times the average is at least $`1-a_l/2`$, and $`(1+a_l)(1-a_l/2)=1+a_l(1-a_l)/2\ge1`$. For $`l=i`$ and $`Z'=Z`$ this says that $`Z\notin E_i^{(i)}`$ implies $`Z\notin U_i`$. $`\square`$

**Selected components.** Let $`V'_I`$ be the union of the components with at least $`s_I`$ cells that contain a cell with height in $`W^+`$. For $`i=I-1,\dots,1`$ let $`V'_i`$ be the union of $`V'_{i+1}`$ and all components $`\Gamma`$ with $`s_i\le|\Gamma|\lt s_{i+1}`$ that contain a cell $`(X,Z)`$ such that $`V'_{i+1}(X)`$ has a point at distance at most $`4k_{i+1}`$ from $`Z`$. For $`2\le j\le I`$ let $`G_j(X)`$ be the event that there are $`v\in V'_j(X)`$ and $`u\in E^{(j-1)}_{j-1}(X)`$ with $`|u-v|\le3k_j`$. Let $`G_{I+1}(X)`$ be the event that $`E^{(I)}_I(X)`$ has a point at distance at most $`2k_I`$ from $`W`$.

**Lemma 5.2.** For every inner column $`X`$

```math
|R|\le(4k_1+2)|V'_1(X)|+\sum_{j=2}^{I}1_{G_j(X)}(4k_j+1)|V'_j(X)|+1_{G_{I+1}(X)}(|W|+2k_I).
```

*Proof.* Let $`Z_0\in R`$. All heights used below are within $`4k_I`$ of $`W`$. For $`1\le i\le I`$ let $`(\alpha_i)`$ be the statement that $`V_i(X)`$ has a point at distance at most $`2k_i`$ from $`Z_0`$. By Lemma 5.1, applied to $`Z_i\in[Z_0-2k_i,Z_0]`$, if $`(\alpha_i)`$ fails then $`(\beta_i)`$ holds: $`E_i^{(i)}(X)`$ has a point in $`[Z_0-2k_i,Z_0]`$.
*Claim.* If $`(\alpha_i)`$ holds for all $`i\ge j`$, then for all $`i\ge j`$ every point of $`V_i(X)`$ at distance at most $`2k_i`$ from $`Z_0`$ is in $`V'_i(X)`$. For $`i=I`$ this is the definition. Let $`i\lt I`$, and let $`v'`$ be such a point, in the component $`\Gamma`$. If $`|\Gamma|\ge s_I`$ then $`\Gamma\subset V'_I`$. Otherwise $`s_{i'}\le|\Gamma|\lt s_{i'+1}`$ with $`i\le i'\lt I`$. By $`(\alpha_{i'+1})`$ and the claim for $`i'+1`$ there is a point of $`V'_{i'+1}(X)`$ within $`2k_{i'+1}`$ of $`Z_0`$, so within $`4k_{i'+1}`$ of $`v'`$. Hence $`\Gamma\subset V'_{i'}\subset V'_i`$.
*Case 1:* $`(\alpha_i)`$ holds for all $`i`$. By the claim $`V'_1(X)`$ has a point within $`2k_1`$ of $`Z_0`$. There are at most $`(4k_1+1)|V_1'(X)|`$ such $`Z_0`$.
*Case 2:* let $`j-1`$ be the largest index for which $`(\alpha_{j-1})`$ fails, $`2\le j\le I+1`$. If $`j=I+1`$, then $`(\beta_I)`$ gives $`G_{I+1}(X)`$, since $`Z_I\in W`$ and $`Z_I\in E_I^{(I)}(X)`$, and $`Z_0`$ is in $`W`$ or at most $`2k_I`$ above it. If $`j\le I`$, the claim gives $`v\in V'_j(X)`$ with $`|v-Z_0|\le2k_j`$, and $`(\beta_{j-1})`$ gives $`u\in E_{j-1}^{(j-1)}(X)`$ with $`|u-Z_0|\le2k_{j-1}\le k_j`$. So $`G_j(X)`$ holds, and at most $`(4k_j+1)|V'_j(X)|`$ values $`Z_0`$ are of this type. $`\square`$

---

## 6. Proof of Theorem 3

**6.1 What has to be bounded.** Let $`\Delta(S)=|F_W(S\xi)-F_W(S\xi')|`$. By the definition of the chessboard norm and the independence of the noises in different columns,

```math
\|P_{\xi,\xi'}(\Delta\ge t)\|_N^{N^2}=P_N(\Delta(S_x)\ge t\text{ for all }x),
```

where $`P_N`$ is the law $`T_N`$ together with independent noises $`\xi_x,\xi'_x`$ in all columns.

**6.2 Cutting.** Let $`\mathcal D`$ be the box $`[0,N)^2\times I_n`$ of sites, with the noises. Pass from $`T_N`$ to the free measure on $`\mathcal D`$: delete the $`2N\cdot2n`$ bonds that close the torus, the $`N^2`$ seam bonds and the field (at most $`\eta\cdot2n\cdot N^2\le N^2/4`$ in total modulus). If the energy changes by at most $`a`$, probabilities change by a factor of at most $`e^{2a}`$. So for every event $`\mathcal E`$

```math
P_N(\mathcal E)\le\exp\big((2\beta+\tfrac12)N^2+8\beta nN\big)\,P_{\mathcal D}(\mathcal E).\qquad(6.1)
```

$`n`$ stays fixed and $`N\to\infty`$, so the second term disappears after taking the $`N^2`$-th root.

**6.3 Choice of q.** Let $`\delta\le m/8`$ be fixed (Section 7 uses the value $`\delta=\varepsilon m/20`$). By (5.2) we can choose $`q`$ so that $`\rho_*=\rho_*(q)`$ satisfies $`b\rho_* e^3\le e^{-2}`$, $`2\sqrt{\rho_*}\le e^{-7}`$ and $`b\sqrt{\rho_*}\le1/4`$ (and (6.4), (7.1), (7.2) below). The scales in Section 5 do not depend on $`q`$. Let $`N_c`$ be the number of inner cell columns of $`\mathcal D`$. The number of cell columns that contain interior cells is at most $`2N_c`$ for large $`N`$, and $`N_cq^2/N^2\to1`$ as $`N\to\infty`$. By (5.1) the vertical condition in the definition of inner columns holds.

**6.4 Total size of selected components.** For every $`j`$: $`\sum_{\mathcal V}\rho_*^{|\mathcal V|}\le e^{N_c}`$, where the sum is over the possible values $`\mathcal V`$ of $`V'_j`$, and

```math
P_{\mathcal D}(|V'_1|\ge yN_c)\le e^{-yN_c}\quad(y\ge1).\qquad(6.2)
```

*Proof.* By (5.2), $`P(V'_1=\mathcal V)\le P(\mathcal V\subset\mathfrak B)\le\rho_*^{|\mathcal V|}`$. So $`Ee^{2|V'_1|}\le\sum_{\mathcal V}(e^2\rho_*)^{|\mathcal V|}`$. Sum over the way in which $`\mathcal V`$ is built: first the components of size at least $`s_I`$, then those of size in $`[s_{I-1},s_I)`$, and so on. Consider the last step, given $`\mathcal V_2=V'_2`$. Each new component has a cell in one of at most $`9k_2|\mathcal V_2|`$ places. So the sum over the new components of $`\prod(e^2\rho_*)^{|\Gamma|}`$ is at most $`\exp(9k_2|\mathcal V_2|\sum_{n\ge s_1}(be^2\rho_*)^n)\le\exp(18k_2e^{-2s_1}|\mathcal V_2|)\le e^{|\mathcal V_2|/2}`$ by (s5). This changes the weight per cell of $`\mathcal V_2`$ from $`e^2\rho_*`$ to $`e^{2+1/2}\rho_*`$. In the next step the factor is $`e^{|\mathcal V_3|/4}`$, and so on. All weights stay below $`e^3\rho_*`$, and $`be^3\rho_*\le e^{-2}`$. The first set has cells in at most $`2N_c|W^+|`$ places, and $`|W^+|\le|W|+20k_I\le21k_{I+1}`$. It contributes at most $`\exp(2N_c\cdot21k_{I+1}\cdot2e^{-2s_I})\le e^{N_c}`$. So $`Ee^{2|V'_1|}\le e^{N_c}`$ and (6.2) follows from Markov's inequality, $`e^{N_c-2yN_c}\le e^{-yN_c}`$. The first claim is the same computation with smaller weights. $`\square`$

**6.5 Witnesses.** Let $`u\in E_i^{(i)}(X)`$. Then there is a set of $`m_i`$ points of $`E_0^{(i)}(X)`$ in $`[u,u+2k_i)`$, taken from a list of at most $`e^{5m_i}`$ sets that depends only on $`u`$.
*Proof.* By induction on $`l`$: for $`u\in E_l^{(i)}`$ there is such a set of $`m_l`$ points in $`[u,u+k_1+\dots+k_l)`$ from a list of $`L_l`$ sets. For $`l=0`$ take $`\{u\}`$, $`L_0=1`$. For $`l\ge1`$ the window $`[u,u+k_l)`$ contains at least $`a_lk_l/4`$ points of $`E_{l-1}^{(i)}`$. Choose $`r_l`$ of them with mutual distances at least $`2k_{l-1}+1`$ for $`l\ge2`$ (and at least 1 for $`l=1`$). This is possible because $`\lceil(a_lk_l/4)/(2k_{l-1}+1)\rceil\ge r_l`$. Their witness sets are disjoint since $`k_1+\dots+k_{l-1}\le2k_{l-1}`$. The number of choices is $`L_l\le\binom{k_l}{r_l}L_{l-1}^{r_l}\le(12e\,k_{l-1}/a_l)^{r_l}L_{l-1}^{r_l}`$. So $`\log L_l/m_l\le\log L_{l-1}/m_{l-1}+\log(12ek_{l-1}/a_l)/m_{l-1}`$, and (s3) gives the claim. $`\square`$

**6.6 Noise near selected components.** Let $`2\le j\le I+1`$, $`i=j-1`$, and $`1\le y\le10\cdot2^jk_j`$. Then

```math
P_{\mathcal D}\big(|V'_1|\le yN_c,\ G_j(X)\text{ for at least }2^{-j}N_c\text{ inner }X\big)\le\exp(-N_ck_i^{0.3}).\qquad(6.3)
```

*Proof.* Let first $`j\le I`$. Fix the value $`\mathcal V`$ of $`V'_j\subset V'_1`$. From the columns with $`G_j(X)`$ select $`\bar n=\lceil2^{-j}N_c/s_i^2\rceil`$ with mutual distances at least $`s_i`$ (take the largest residue class modulo $`s_i`$ in both coordinates). For each choose $`v\in\mathcal V(X)`$ and $`u`$ with $`|u-v|\le3k_j`$, and a witness set for $`u`$. The number of choices is at most $`\binom{|\mathcal V|}{\bar n}(7k_j)^{\bar n}e^{5m_i\bar n}\le(7ey2^js_i^2k_je^{5m_i})^{\bar n}`$. Fix a choice and let $`P_0`$ be the set of the $`m_i\bar n`$ witness cells. Each is in the fill of a component with fewer than $`s_i`$ cells. These components are disjoint from $`\mathcal V`$, whose components have at least $`s_j\ge s_i`$ cells. A fill of such a component has horizontal extent below $`s_i`$, so it meets only one of the selected columns, and it contains at most $`|\Gamma|`$ cells of $`P_0`$. Choose for each $`p\in P_0`$ one component $`\Gamma(p)`$ with $`p\in\hat\Gamma(p)`$. The different sets among them have total size at least $`|P_0|`$. So the probability of $`V'_j=\mathcal V`$ and $`P_0\subset\bigcup\hat\Gamma`$ is at most

```math
\rho_*^{|\mathcal V|}\sum\rho_*^{\sum|\Gamma|}\le\rho_*^{|\mathcal V|}\rho_*^{|P_0|/2}\prod_{p\in P_0}\Big(1+\sum_{\Gamma:p\in\hat\Gamma}\rho_*^{|\Gamma|/2}\Big)\le\rho_*^{|\mathcal V|}(2\sqrt{\rho_*})^{|P_0|}.
```

Here each set among the $`\Gamma(p)`$ is assigned to the first $`p`$ that uses it. The last step holds because going up from $`p`$ one meets $`\Gamma`$ after at most $`|\Gamma|-1`$ steps, so there are at most $`kb^k`$ sets of size $`k`$, and $`\sum_kk(b\sqrt{\rho_*})^k\le\frac{1/4}{(3/4)^2}\lt 1`$. Sum over $`\mathcal V`$ with 6.4. The probability is at most

```math
e^{N_c}\big[7e\,y2^js_i^2k_j\,e^{5m_i}e^{-7m_i}\big]^{\bar n}\le e^{N_c}\big[70e\,4^js_i^2k_j^2e^{-2m_i}\big]^{\bar n}\le e^{N_c-m_i\bar n}\le e^{N_c-2N_ck_i^{0.3}}
```

by (s4) with $`j=i+1`$. This is at most $`\exp(-N_ck_i^{0.3})`$. For $`j=I+1`$ there is no $`\mathcal V`$. Choose the $`\bar n`$ columns directly, in at most $`(e2^js_I^2)^{\bar n}`$ ways, and $`u`$ among at most $`|W|+4k_I+1\le6k_{I+1}`$ heights. The rest is the same. $`\square`$

**6.7 Conclusion.** Let all columns satisfy $`\Delta(S_x)\ge t`$, in particular the representatives of the inner cell columns, and put $`t'=t/(2e)`$, $`y=\sqrt{t'}`$. Assume $`y\ge16\kappa+8`$. By (5.3) every inner $`X`$ has $`|R|\ge t'`$. If $`|V'_1|\le yN_c`$, then at least $`N_c/2`$ inner columns have $`|V'_1(X)|\le2y`$. For these the first term in Lemma 5.2 is at most $`(4k_1+2)2y\le t'/2`$. So the other terms add up to at least $`t'/2`$, and since $`\sum_{j\ge2}2^{-j}\le1/2`$ there is a $`j`$ whose term is at least $`2^{-j}t'`$. For $`j\le I`$ this gives $`G_j(X)`$ and $`2^{-j}t'\le5k_j\cdot2y`$, that is $`2^jk_j\ge y/10`$. For $`j=I+1`$ it gives $`G_{I+1}(X)`$ and $`2^{-j}t'\le3k_{I+1}`$, so again $`2^jk_j\ge y/10`$. One value of $`j`$ occurs for at least $`2^{-j}N_c`$ columns, because otherwise there would be fewer than $`N_c/2`$ columns. By (6.2) and (6.3)

```math
P_{\mathcal D}(\Delta(S_x)\ge t\ \forall x)\le e^{-yN_c}+\sum_{j:\,2^jk_j\ge y/10}\exp(-N_ck_{j-1}^{0.3}).
```

By (s4), $`2^jk_j\ge y/10`$ implies $`2k_{j-1}^{1/8}\ge\log(y/10)`$, so $`k_{j-1}^{0.3}\ge(\frac12\log(y/10))^{2.4}`$. The number of terms is at most $`I+1`$ and does not depend on $`N`$. Take the $`N^2`$-th root, let $`N\to\infty`$ and use (6.1):

```math
\|P_{\xi,\xi'}(\Delta\ge t)\|\le e^{2\beta+1/2}\exp\Big(-\frac1{q^2}\min\Big\{y,\big(\tfrac12\log\tfrac y{10}\big)^{2.4}\Big\}\Big),\quad y=\sqrt{t/2e}\ge16\kappa+8.
```

The right side decays faster than every power of $`t`$ and depends only on $`\beta`$ and $`q`$. For smaller $`t`$ the norm is at most 1. So $`\sum_{j\ge0}(j+1)^2\|P_{\xi,\xi'}(\Delta\ge j)\|\le C_*(\beta,q)`$. The last statement of Theorem 3 is Corollary 2.6, since $`|F_W|\le|W|`$. $`\square`$

**6.8 The observable and the magnetization.** For a finite interval $`W`$, a column $`S`$ and the noise $`\xi`$ let $`\mathsf J_W(S,\xi)`$ be the number of $`Z\in W`$ for which the mean of $`\sigma`$ over the levels $`qZ\le z\lt qZ+q`$ differs from $`m\,v^I_Z(S\xi)`$ by more than $`2\delta`$. The means and $`m\,v^I_Z`$ are in $`[-1,1]`$, so

```math
\Big|\sum_{Z\in W}\sum_{z=qZ}^{qZ+q-1}\sigma_z-qm\,F_W(S\xi)\Big|\le2\delta q|W|+2q\,\mathsf J_W(S,\xi).\qquad(6.5)
```

**Lemma 6.1.** Let $`0\lt \varepsilon\lt 1`$ and let $`q`$ satisfy, in addition to 6.3,

```math
2\,(2\sqrt{\rho_*(q)})^{\varepsilon/2}\le\tfrac12.\qquad(6.4)
```

Then for every $`\theta\gt 0`$ there is $`w_0(\beta,q,\varepsilon,\theta)`$ such that $`\|P_\xi(\mathsf J_W\ge\varepsilon|W|)\|\le\theta`$ for all $`W`$ with $`|W|\ge w_0`$ and all $`n,\eta`$ with (5.1) and $`\eta n\le1/8`$. In particular, for all $`W`$ with $`|W|\ge w_1(\beta,q,\varepsilon)`$ and every square $`\Lambda`$ of side $`r`$,

```math
\nu\Big(r^{-2}\sum_{x\in\Lambda}E_\xi\mathsf J_W(S_x,\xi)\gt 3\varepsilon|W|\Big)\le\varepsilon^{-1}e^{-r^2}.\qquad(6.6)
```

*Proof.* As in 6.1 and 6.2 we bound $`P_{\mathcal D}(\mathsf J_W(S_x,\xi_x)\ge\varepsilon|W|\ \forall x)`$. Consider an inner $`X`$, its representative column, and $`Z\in W`$ which is counted in $`\mathsf J_W`$. If the cell $`(X,Z)`$ is fit, the mean of $`\sigma`$ over its segment is within $`2\delta`$ of $`s_cm`$, so $`v^I_Z(S\xi)\neq s_c`$. By the proof of Lemma 5.1 with $`i=I`$ one of the following holds: $`V_I(X)`$ meets $`[Z,Z+2k_I]`$, or $`Z\in E^{(I)}_0(X)`$, or $`Z\in E^{(I)}_I(X)`$. Indeed, if none holds, then $`Z`$ belongs to a fit cell whose sign is the common sign $`\varsigma`$ of that proof, and $`v^I_Z=\varsigma`$. If $`(X,Z)`$ is not fit, then $`Z\in V_I(X)\cup E_0^{(I)}(X)`$. All components that enter here have a cell with height in $`W^+`$. So

```math
\mathsf J_W\le(2k_I+1)|V'_I(X)|+|E_0^{(I)}(X)\cap W|+|W|\,1_{G_{I+1}(X)}.
```

Let $`y=\varepsilon|W|/(8(2k_I+1))`$. For large $`|W|`$ we have $`y\ge1`$, since $`k_I\le\max(\kappa,(\log|W|)^{16}+1)`$. By (6.2) $`|V'_I|\le|V'_1|\le yN_c`$ up to probability $`e^{-yN_c}`$. Then at least $`N_c/2`$ inner columns have $`(2k_I+1)|V'_I(X)|\le\varepsilon|W|/4`$. If $`\mathsf J_W\ge\varepsilon|W|`$ in all representative columns, each of these $`N_c/2`$ columns has $`G_{I+1}(X)`$ or $`|E_0^{(I)}(X)\cap W|\ge\varepsilon|W|/2`$. One of the two alternatives holds for at least $`N_c/4`$ columns.
For the first one use (6.3) with $`j=I+1`$ (then $`y`$ plays no role): as $`\frac14\ge2^{-(I+1)}`$, the probability is at most $`\exp(-N_ck_I^{0.3})`$.
For the second one choose $`\bar n=\lceil N_c/(4s_I^2)\rceil`$ of these columns at mutual distances at least $`s_I`$, in at most $`2^{N_c}`$ ways, and in each of them $`\lceil\varepsilon|W|/2\rceil`$ points of $`E_0^{(I)}(X)\cap W`$, in at most $`2^{|W|}`$ ways. As in 6.6 the probability that given points, $`|P_0|`$ in number, are all in fills of components with fewer than $`s_I`$ cells is at most $`(2\sqrt{\rho_*})^{|P_0|}`$. So this alternative has probability at most

```math
2^{N_c}\big[2^{|W|}(2\sqrt{\rho_*})^{\varepsilon|W|/2}\big]^{\bar n}\le2^{N_c}2^{-|W|N_c/(4s_I^2)}
```

by (6.4). Take the $`N^2`$-th root of the three bounds and let $`N\to\infty`$. With (6.1)

```math
\|P_\xi(\mathsf J_W\ge\varepsilon|W|)\|\le e^{2\beta+1/2}\max\Big\{e^{-y/q^2},\,e^{-k_I^{0.3}/q^2},\,2^{(1-|W|/(4s_I^2))/q^2}\Big\}.
```

As $`|W|\to\infty`$ we have $`k_I\ge(\log|W|)^8\to\infty`$ by the stopping rule, and $`|W|/s_I^2\to\infty`$. So the right side tends to 0.
For (6.6) let $`\theta=(2e)^{-1/\varepsilon}`$. By Lemma 2.2, applied to the functions $`P_\xi(\mathsf J_W\ge\varepsilon|W|)`$ of one column, the probability that $`\mathsf J_W(S_x,\xi_x)\ge\varepsilon|W|`$ for at least $`\varepsilon r^2`$ columns $`x\in\Lambda`$ is at most $`2^{r^2}\theta^{\varepsilon r^2}=e^{-r^2}`$, for $`\nu`$ with independent noises. If this event $`\mathcal E'`$ does not occur, the mean of $`\mathsf J_W(S_x,\xi_x)`$ over $`\Lambda`$ is at most $`2\varepsilon|W|`$. So the mean of $`E_\xi\mathsf J_W(S_x,\xi)`$ is at most $`2\varepsilon|W|+|W|P(\mathcal E'\mid S)`$. If it exceeds $`3\varepsilon|W|`$ then $`P(\mathcal E'\mid S)\gt \varepsilon`$, which has probability at most $`e^{-r^2}/\varepsilon`$ by Markov's inequality. $`\square`$

---

## 7. Typical cubes (Theorem 4, second part)

Let $`0\lt \varepsilon\le m/100`$ and $`\delta=\varepsilon_1=\varepsilon m/20`$. In addition to 6.3 let

```math
\rho(q)\le\frac{\varepsilon_1}{180\,e\,b},\qquad(7.1)
```

```math
8\exp(-\gamma^2m^2q/32)\le\varepsilon/40.\qquad(7.2)
```

Write $`\tilde F_W=\mathsf TF_W`$, that is $`\tilde F_W(S)=E_\xi F_W(S\xi)`$.
Let $`W`$ be an interval of $`M`$ integers and $`Q=\mathcal X\times W`$ a cube of $`M^3`$ interior cells. Call $`Q`$ *typical with sign* $`\varsigma`$ if the mean of $`\sigma`$ over its sites differs from $`\varsigma m`$ by at most $`\varepsilon m`$, and the mean of $`\tilde F_W(S_x)/M`$ over the columns $`x`$ of $`Q`$ differs from $`\varsigma`$ by at most $`\varepsilon`$.

**Theorem 4 (second part).** There is $`M_0(\beta,\varepsilon)`$ such that for $`M\ge M_0`$, every box $`\mathcal D`$ and all disjoint cubes $`Q_1,\dots,Q_g`$ of this type (each with its own $`W`$),

```math
P_{\mathcal D}(\text{none of }Q_1,\dots,Q_g\text{ is typical})\le\exp\Big(-\frac{\varepsilon_1}{90}M^2g\Big).
```

*Proof.* In this proof $`\mathfrak B`$ is the set of bad interior cells. The noise enters only through the average $`E_\xi`$ in $`\tilde F_W`$.
*Step 1.* Suppose that $`Q\setminus\mathfrak B`$ has a connected component with at least $`(1-\varepsilon_1)M^3`$ cells. Its cells have a common sign $`\varsigma`$ by Lemma 4.1. The mean of $`\sigma`$ over $`Q`$ differs from $`\varsigma m`$ by at most $`2\delta+2\varepsilon_1\le\varepsilon m`$. For a column $`x`$ let $`e(x)`$ be the number of $`Z\in W`$ whose cell is not in the component. For $`h\in[-1,1]`$ and $`a\ge0`$ we have $`1-\mathrm{clip}((1+a)h)\le(1+a)(1-h)`$. Hence $`\sum_{Z\in W}|v^i_Z-\varsigma|\le(1+a_i)\big(\sum_{Z\in W}|v_Z^{i-1}-\varsigma|+2k_i\big)`$. Iterating,

```math
\big|F_W(S_x\xi)-\varsigma M\big|\le e\Big(\sum_{Z\in W}|v^0_Z(S_x\xi)-\varsigma|+4k_I\Big).
```

If the cell of $`Z`$ is in the component, then as in Section 5 $`v^0_Z(S_x\xi)=\varsigma`$ up to probability $`2\exp(-\gamma^2m^2q/32)`$ of the noise. So by (7.2) $`E_\xi|v^0_Z(S_x\xi)-\varsigma|\le4\exp(-\gamma^2m^2q/32)\le\varepsilon/80`$. For the other $`Z\in W`$ use the bound 2. This gives $`|\tilde F_W(S_x)/M-\varsigma|\le e(2e(x)+4k_I)/M+e\varepsilon/80`$. The average over $`x`$ is at most $`2e\varepsilon_1+4ek_I/M+e\varepsilon/80\le\varepsilon`$ for large $`M`$, because $`k_I\le\max(\kappa,(\log M)^{16}+1)`$, $`2e\varepsilon_1\le0.28\varepsilon`$ and $`e/80\le0.04`$. So $`Q`$ is typical.

*Step 2.* If there is no such component, Lemma 3.4 gives $`\sum_\Gamma\min(45|\Gamma|^{3/2},M^3)\gt \varepsilon_1M^3`$ over the $`*`$-components $`\Gamma`$ of $`\mathfrak B\cap Q`$. Put $`f(\Gamma)=\min(|\Gamma|^{3/2},M^3)/M`$. Then $`\sum_\Gamma f(\Gamma)\gt \varepsilon_1M^2/45`$. Also $`f(\Gamma)\le|\Gamma|`$ (for $`|\Gamma|\le M^2`$ because $`|\Gamma|^{1/2}\le M`$, for $`|\Gamma|\gt M^2`$ because $`f=M^2`$).

*Step 3.* Write $`e^{\sum f(\Gamma)}=\prod(1+(e^{f(\Gamma)}-1))`$ over the components in all $`g`$ cubes and expand. By Theorem 4, first part, the probability that given disjoint sets are among these components is at most $`\rho`$ to their total size. So

```math
E\,e^{\sum f(\Gamma)}\le\exp\Big(\sum_{\Gamma}(e^{f(\Gamma)}-1)\rho^{|\Gamma|}\Big)\le\exp\Big(gM^3\sum_{k\ge1}\frac{k^{3/2}}M(eb\rho)^k\Big)\le\exp(2eb\rho\,gM^2)\le\exp\Big(\frac{\varepsilon_1}{90}gM^2\Big).
```

Here the sum in the first exponent is over all $`*`$-connected $`\Gamma`$ inside the cubes, $`e^f-1\le fe^f`$, and $`\sum k^{3/2}x^k\le\sum k^2x^k=x(1+x)/(1-x)^3\le2x`$ for $`0\le x\le1/10`$. If no cube is typical, $`\sum f\gt g\varepsilon_1M^2/45`$. Markov's inequality gives the claim. $`\square`$

---

## 8. Slab means of the magnetization

**8.1 Statement and choices.** Let $`0\lt \varepsilon\le m/100`$ and $`\delta=\varepsilon_1=\varepsilon m/20`$. $`q`$ is fixed as in 6.3, (6.4), (7.1) and (7.2). Let $`H=\lceil2/m\rceil`$, $`\mathsf R=1+\lceil3/m\rceil`$, $`K_0=\lceil180(2\beta+3)q^2/(\varepsilon\varepsilon_1)\rceil`$ and $`J=\lceil2K_0/\varepsilon\rceil`$. All depend on $`\beta,\varepsilon`$ only.

**Proposition 8.1.** There are $`A_0,c,C,l_0`$ depending on $`\beta,\varepsilon`$ such that for $`l\ge l_0`$ and every multiple $`M`$ of $`H`$ with $`A_0(\log l)^{1/2}\le M\le(\log l)^2`$ there is $`j\in\{1,\dots,J\}`$ with the following property. Let $`\mathsf I=[\mathsf R^{j-1}M,\mathsf R^jM)\cap\mathbb Z`$ and let $`q\mathsf I`$ be the set of heights $`q\mathsf R^{j-1}M\le z\lt q\mathsf R^jM`$. Under $`\nu=\nu_{n,\eta}`$ with $`n=l+1`$ and $`\eta=l^{-16}`$, for every square $`\Lambda\subset\mathbb Z^2`$ of side $`qM`$,

```math
\nu\Big(\text{the mean of }\sigma\text{ over }\Lambda\times q\mathsf I\text{ is less than }m-50\varepsilon\Big)\le C\exp\Big(-c\min\Big\{\frac{M^2}{\log l},M\Big\}\Big).
```

For the proof let $`L=2^{K}qM`$ with the smallest $`K`$ for which $`L\ge l^{19}`$. So $`L\le2l^{19}`$ for large $`l`$ and $`K\le40\log l`$. $`\Lambda_L=[0,L)^2`$. In 8.2 to 8.6 the state is $`\nu'=\nu_{n,\eta/2}`$, and in 8.7 and 8.8 it is $`\nu`$. Offsets are $`a\in\mathcal O=\{0,M/H,2M/H,\dots\}`$ with $`a+M\le\mathsf R^JM`$. Their number is at most $`H\mathsf R^J`$. Put $`W(a)=[a,a+M)`$. For large $`l`$, (5.1) holds for all these windows, for $`\mathsf I`$ and for $`\mathsf I'=\{-1-Z:Z\in\mathsf I\}`$, and $`\eta n\le1/8`$. In this section $`P_{\mathcal D}`$ refers to $`\mathcal D=\Lambda_L\times I_n`$.

**8.2 Prefix sums are not very negative.** For $`0\le j\le n`$ let $`\Sigma_j=L^{-2}\sum_{x\in\Lambda_L}\sum_{z=0}^{j-1}\sigma_{(x,z)}`$. Then

```math
\nu'(\Sigma_j\lt -1)\le\exp(-\eta L^2+16\beta nL).\qquad(8.1)
```

*Proof.* Extend a column by $`\tilde\sigma_{z+2n}=-\tilde\sigma_z`$. The map $`(US)_z=\tilde\sigma_{z+1}`$ on $`\{-1,1\}^{I_n}`$ is a bijection. It preserves the vertical energy with the antiperiodic seam and satisfies $`US\cdot US'=S\cdot S'`$. Since $`\tau\cdot S=\sum_{z=0}^{2n-1}\tilde\sigma_z`$, we get $`\tau\cdot U^jS=\tau\cdot S-2\sum_{z=0}^{j-1}\sigma_z`$. Apply $`U^j`$ to all columns in $`\Lambda_L`$ and leave the others fixed. If $`\Sigma_j\lt -1`$, the field term with coefficient $`\eta/2`$ grows by more than $`\eta L^2`$. The energy inside $`\Lambda_L`$ is unchanged. At most $`4L\cdot2n`$ bonds join $`\Lambda_L`$ to its outside, and each changes by at most $`2\beta`$. So the weight, given the outside, grows by a factor of at least $`\exp(\eta L^2-16\beta nL)`$. The map is injective, so the conditional probability of $`\Sigma_j\lt -1`$ is at most the inverse factor. $`\square`$

As $`\eta L\ge l^3`$ and $`n\le2l`$, the bound is at most $`e^{-L}`$ for large $`l`$. This is a local version of the shift argument in Section 2 of Zenodo 25686904, where it is done on a torus.

**8.3 Few atypical windows.** Tile $`\Lambda_L`$ by $`(L/qM)^2`$ squares of side $`qM`$. For an offset $`a`$ this gives cubes of cells over $`W(a)`$. All but a fraction $`O(M/L)`$ of them, those near the sides, consist of interior cells. Call $`a`$ *bad* if more than an $`\varepsilon`$-fraction of all cubes over $`W(a)`$ consist of interior cells and are not typical. Let $`\mathcal K`$ be the event that there are $`K_0`$ bad offsets with disjoint windows. Then $`\nu'(\mathcal K)\le e^{-L^2}`$ for large $`l`$.
*Proof.* Passing from $`\nu'`$ to $`P_{\mathcal D}`$, as in 6.2, deletes the seam, the field and the bonds from $`\Lambda_L`$ to its outside, and costs at most $`\exp(2\beta L^2+4\eta nL^2+16\beta nL)\le\exp((2\beta+1)L^2)`$. There are at most $`|\mathcal O|^{K_0}2^{K_0(L/qM)^2}=e^{o(L^2)}`$ choices of the offsets and of the atypical cubes. For each choice Theorem 4 gives at most

```math
\exp\Big(-\frac{\varepsilon_1}{90}M^2\cdot K_0\varepsilon\frac{L^2}{q^2M^2}\Big)\le\exp(-2(2\beta+3)L^2).\ \square
```

**8.4 Horizontal fluctuations.** For $`a\in\mathcal O`$ let $`\bar F_a=L^{-2}\sum_{x\in\Lambda_L}\tilde F_{W(a)}(S_x)`$ and let $`\mathcal F_a`$ be the event $`L^{-2}\sum_x(\tilde F_{W(a)}(S_x)-\bar F_a)^2\gt \varepsilon^3M^2`$. By Theorem 3 and Corollary 2.8, $`E(\tilde F_{W(a)}(S_x)-\tilde F_{W(a)}(S_y))^2\le C'\log l`$ for $`x,y\in\Lambda_L`$, with $`C'=C'(\beta,\varepsilon)`$, because $`\log L\le20\log l`$ for large $`l`$. By convexity the expected left side is at most $`C'\log l`$. So

```math
\nu'\Big(\bigcup_{a}\mathcal F_a\Big)\le H\mathsf R^J\frac{C'\log l}{\varepsilon^3M^2}\le\frac{H\mathsf R^JC'}{\varepsilon^3A_0^2}\le\varepsilon
```

if $`A_0`$ is large. $`A_0`$ depends on $`\beta,\varepsilon`$ only. With a bound of order $`M\log l`$ for the variance, which is what the linear infrared bound gives, one would need $`M`$ of order $`\log l`$.

**8.5 Signs of windows.** Assume that $`\mathcal F_a`$ does not occur and $`a`$ is not bad. By Jensen's inequality on each square, at most an $`\varepsilon`$-fraction of the squares has a mean of $`\tilde F_{W(a)}`$ which differs from $`\bar F_a`$ by more than $`\varepsilon M`$. For large $`l`$ at least a fraction $`1-2\varepsilon`$ of the cubes is typical. So for at least a fraction $`1-3\varepsilon`$ the cube is typical with a sign $`\varsigma`$ satisfying $`|\bar F_a/M-\varsigma|\le2\varepsilon\lt 1/2`$. This sign is the same for all of them. Call it $`\varsigma_a`$. Let $`Y_a`$ be the mean of $`\sigma`$ over $`\Lambda_L\times[qa,qa+qM)`$. Then $`|Y_a-\varsigma_am|\le\varepsilon m+2\cdot3\varepsilon\le7\varepsilon`$.
If $`a`$ and $`a'=a+M/H`$ both have these properties, then $`\varsigma_a=\varsigma_{a'}`$, because $`|Y_a-Y_{a'}|\le2/H\le m`$, while different signs would give $`|Y_a-Y_{a'}|\ge2m-14\varepsilon\ge1.86m`$.

**8.6 Selection of an interval.** This follows Section 6 of Zenodo 25686904. Let $`\mathcal G`$ be the event that $`\mathcal K`$ and all $`\mathcal F_a`$ fail and $`\Sigma_{q\mathsf R^jM}\ge-1`$ for $`1\le j\le J`$. By 8.2 to 8.4 $`\nu'(\mathcal G)\ge1-2\varepsilon`$ for large $`l`$. Let $`I_j=[\mathsf R^{j-1}M,\mathsf R^jM)`$, $`1\le j\le J`$. Call $`I_j`$ spoiled if it contains $`W(a)`$ for a bad $`a`$. On $`\mathcal G`$ a maximal family of bad offsets with disjoint windows has fewer than $`K_0`$ members, and every bad offset is at distance less than $`M`$ from one of them. The offsets at distance less than $`M`$ from a given one lie in an interval of length below $`2M\le|I_j|`$, which meets at most two of the $`I_j`$. So fewer than $`2K_0`$ intervals are spoiled. Averaging over $`j`$, there is a deterministic $`j`$ such that with probability at least $`1-2\varepsilon-2K_0/J\ge1-3\varepsilon`$ the event $`\mathcal G`$ holds and $`I_j`$ is not spoiled. This is the $`j`$ of the proposition.
On this event all windows $`W(a)\subset I_j`$ have the same sign $`\varsigma`$ by 8.5. $`I_j`$ is a disjoint union of $`(\mathsf R-1)\mathsf R^{j-1}`$ such windows. If $`\varsigma=-1`$, then

```math
\Sigma_{q\mathsf R^jM}\le q\mathsf R^{j-1}M-(\mathsf R-1)\mathsf R^{j-1}qM(m-7\varepsilon)\le-q\mathsf R^{j-1}M\lt -1,
```

since $`(\mathsf R-1)(m-7\varepsilon)\ge\frac3m\cdot0.93m\gt 2`$. This contradicts $`\mathcal G`$. So $`\varsigma=1`$, and the mean of $`\sigma`$ over $`\Lambda_L\times q\mathsf I`$ is at least $`m-7\varepsilon`$. On the complement it is at least $`-1`$. By translation invariance of $`\nu'`$

```math
\frac1{q|\mathsf I|}\sum_{z\in q\mathsf I}E_{\nu'}\sigma_{(0,z)}\ge(m-7\varepsilon)(1-3\varepsilon)-3\varepsilon\ge m-13\varepsilon.\qquad(8.2)
```

**8.7 Large deviations on the scale L.** This step turns the bound (8.2) for a mean into a bound with very high probability. Let $`\mathsf a_z=1`$ for $`z\in q\mathsf I`$, $`\mathsf a_z=-1`$ for $`z\in q\mathsf I'`$ and $`\mathsf a_z=0`$ otherwise. Here $`q\mathsf I'=\{-1-z:z\in q\mathsf I\}`$, which is the union of the levels of the cells in $`\mathsf I'`$. Then

```math
\nu\Big(L^{-2}\sum_{x\in\Lambda_L}\mathsf a\cdot S_x\lt 2q|\mathsf I|(m-14\varepsilon)\Big)\le e^{-L}\qquad(8.3)
```

for large $`l`$.
*Proof.* Let $`\kappa_0=\eta/2`$ and $`v=2q|\mathsf I|(m-14\varepsilon)`$. By Markov's inequality and Lemma 2.2 the left side is at most

```math
E_\nu\prod_{x\in\Lambda_L}e^{\kappa_0(v-\mathsf a\cdot S_x)}\le\Big(e^{\kappa_0v}\,\|e^{-\kappa_0\mathsf a\cdot S}\|\Big)^{L^2}.
```

For $`0\le\kappa'\le\kappa_0`$ let $`Z_N(\kappa')`$ be the partition function of $`[0,N)^2`$ with frozen columns $`\tau`$ outside, as in the definition of $`\nu_\Lambda`$, but with the field $`\eta\tau-\kappa'\mathsf a`$ in place of $`\eta\tau`$. The partition functions of $`T_N`$ with these fields differ from $`Z_N(\kappa')`$ by factors between $`e^{\pm12\beta nN}`$. So

```math
\log\|e^{-\kappa_0\mathsf a\cdot S}\|=\limsup_NN^{-2}\log\frac{Z_N(\kappa_0)}{Z_N(0)}=-\liminf_NN^{-2}\int_0^{\kappa_0}\sum_{x\in[0,N)^2}E^{(\kappa')}_N\mathsf a\cdot S_x\,d\kappa',
```

where $`E^{(\kappa')}_N`$ is the expectation for $`Z_N(\kappa')`$. The field $`\eta\tau-\kappa'\mathsf a`$ is antisymmetric under $`z\to-1-z`$. So this measure is one of those in 1.1, with $`K_u`$ smaller by $`2\kappa'`$ at the heights in $`q\mathsf I`$, and $`K_u`$ is at least the value for the field $`\frac\eta2\tau`$. By 1.3 and 1.4 $`E_N^{(\kappa')}t_u\ge E_{\nu_{[0,N)^2,\eta/2}}t_u\ge E_{\nu'}t_u=E_{\nu'}\sigma_u`$. Since $`\mathsf a\cdot S_x=2\sum_{z\in q\mathsf I}t_{(x,z)}`$, (8.2) gives $`E^{(\kappa')}_N\mathsf a\cdot S_x\ge2q|\mathsf I|(m-13\varepsilon)`$. Hence the bracket above is at most $`\exp(-\kappa_0\cdot2q|\mathsf I|\varepsilon)`$, and the left side of (8.3) is at most $`\exp(-\eta q|\mathsf I|\varepsilon L^2)\le e^{-L}`$, since $`\eta L\ge l^3`$. $`\square`$

**8.8 From the scale L to the scale M.** Let $`r_0=qM`$ and first $`\Lambda=\Lambda_{r_0}=[0,r_0)^2`$. For a square $`\Lambda'`$ write $`\langle\cdot\rangle_{\Lambda'}`$ for the mean over $`x\in\Lambda'`$. By (6.5), averaged over the noise, and by (6.6) for $`W=\mathsf I`$ and $`W=\mathsf I'`$, for $`\Lambda'=\Lambda_L`$ and $`\Lambda'=\Lambda_{r_0}`$, the inequalities

```math
\Big|\Big\langle\sum_{z\in q\mathsf I}\sigma_{(x,z)}\Big\rangle_{\Lambda'}-qm\langle\tilde F_{\mathsf I}(S_x)\rangle_{\Lambda'}\Big|\le2\delta q|\mathsf I|+6\varepsilon q|\mathsf I|\le7\varepsilon q|\mathsf I|\qquad(8.4)
```

hold up to probability $`\varepsilon^{-1}e^{-r_0^2}`$ each, and the same for $`\mathsf I'`$. On the complement of the event in (8.3), and if (8.4) holds for $`\Lambda_L`$,

```math
qm\langle\tilde F_{\mathsf I}\rangle_{\Lambda_L}\ge2q|\mathsf I|(m-14\varepsilon)+\Big\langle\sum_{z\in q\mathsf I'}\sigma_{(x,z)}\Big\rangle_{\Lambda_L}-7\varepsilon q|\mathsf I|\ge2q|\mathsf I|(m-14\varepsilon)-q|\mathsf I|(m+14\varepsilon),
```

because $`\tilde F_{\mathsf I'}\ge-|\mathsf I|`$. So $`\langle\tilde F_{\mathsf I}\rangle_{\Lambda_L}\ge|\mathsf I|(1-42\varepsilon/m)`$.
Now use Theorem 3 with the coefficients $`\lambda a_b`$, where $`a_b`$ is from Lemma 2.7 (a) with $`r=r_0`$. Then $`|\lambda a_b|\le2\lambda/(qM)`$ and $`|\mathsf I|\le\mathsf R^JM`$, so the condition of Theorem 3 holds if $`\lambda\le q/(64\mathsf R^J)`$. With $`K\le40\log l`$ and $`C_2=32\cdot40\cdot40\,C_*`$ Markov's inequality gives

```math
\nu\Big(\langle\tilde F_{\mathsf I}\rangle_{\Lambda_L}-\langle\tilde F_{\mathsf I}\rangle_{\Lambda_{r_0}}\ge\frac\varepsilon m|\mathsf I|\Big)\le\exp\Big(-\lambda\frac\varepsilon m|\mathsf I|+C_2\lambda^2\log l\Big).\qquad(8.5)
```

Take $`\lambda=c_2\min\{M/\log l,1\}`$ with $`c_2=\min\{\varepsilon/(2mC_2),q/(64\mathsf R^J)\}`$. As $`|\mathsf I|\ge M`$ and $`C_2\lambda\log l\le C_2c_2M\le\frac\varepsilon{2m}M`$, the right side of (8.5) is at most $`\exp(-\frac\varepsilon{2m}\lambda M)=\exp(-c\min\{M^2/\log l,M\})`$ with $`c=\varepsilon c_2/(2m)`$.
If none of the exceptional events occurs, then $`\langle\tilde F_{\mathsf I}\rangle_{\Lambda_{r_0}}\ge|\mathsf I|(1-43\varepsilon/m)`$, and by (8.4) for $`\Lambda_{r_0}`$ the mean of $`\sigma`$ over $`\Lambda_{r_0}\times q\mathsf I`$ is at least $`m-43\varepsilon-7\varepsilon=m-50\varepsilon`$. The probabilities of the exceptional events add up to at most $`e^{-L}+4\varepsilon^{-1}e^{-(qM)^2}+\exp(-c\min\{M^2/\log l,M\})`$, which is of the form in the proposition. By translation invariance the result holds for every square of side $`qM`$. $`\square`$

*This is the step where the first power of the logarithm is decided.* The gain is $`\lambda|\mathsf I|`$ and the cost is $`\lambda^2\log l`$, both without further factors of $`|\mathsf I|`$.

---

# Part II. All places at once

## 9. Conventions and three inequalities

**9.1 Setting.** $`l`$ is large, $`D=D_l`$, $`0\le a\le l`$ and $`\eta\in\mathcal H_a`$. $`P^\eta`$ is the Ising measure in $`D`$ with boundary spins $`\eta`$, and $`P^+`$ is the one with plus boundary. $`E^\eta`$ and $`E^+`$ are the expectations. $`P_b`$ is the flat Dobrushin measure of the box $`D+be_3`$, with boundary spins $`+1`$ at heights $`\ge b`$ and $`-1`$ at heights $`\lt b`$ ($`0\le b\le l`$). So $`P_0=\langle\cdot\rangle_l`$, and

```math
E_b\sigma_{(x,b+z)}=-E_b\sigma_{(x,b-1-z)}=\langle\sigma_{(x,z)}\rangle_l\qquad(0\le z\le l-1).\qquad(9.1)
```

$`\mathsf W`$ is the set of sites outside $`D`$ at heights $`\ge a`$. It carries plus spins. For a finite set $`T`$ of sites, "$`T`$ is minus" means that $`\sigma=-1`$ on $`T`$. Distances are sup-distances and $`\mathrm{dist}(u)`$ is the distance from $`u\in D`$ to $`\mathbb Z^3\setminus D`$. The letters $`c,C`$ denote positive constants that depend on $`\beta`$ only and may change from line to line. Put $`\rho_+=(1-m)/2`$, the density of minus spins in $`\mu_+`$. It is positive, since $`m\lt 1`$. "Increasing" and "decreasing" refer to the spins or to the open edges.

**9.2 The joint measure of spins and edges.** Let $`p=1-e^{-2\beta}`$. On pairs $`(\sigma,\xi)`$ of a spin configuration in $`D`$ and a configuration $`\xi`$ of open and closed edges (all nearest-neighbour edges that meet $`D`$) let

```math
\mathbf P^\eta(\sigma,\xi)\propto\prod_ep^{\xi_e}(1-p)^{1-\xi_e}\ \mathbf 1\{\text{every open edge joins equal spins}\},\qquad(9.2)
```

with $`\sigma=\eta`$ outside $`D`$. The spin marginal is $`P^\eta`$. Let $`C_+`$ and $`C_-`$ be the sets of sites of $`D`$ that are joined by open edges to a plus boundary site and to a minus boundary site. Given $`\xi`$, the spins are $`1`$ on $`C_+`$, $`-1`$ on $`C_-`$, constant on the other clusters, and there independent and fair. The edge marginal is the random-cluster measure $`\varphi^1_D`$ with fully wired boundary, conditioned on the event that no open path joins a plus boundary site to a minus boundary site. This event is decreasing, so by FKG

- (E1) the edge marginal of $`\mathbf P^\eta`$ is stochastically smaller than $`\varphi^1_D`$.

By summing over the edges inside $`C_-`$ and those that leave it one gets

- (E2) given $`C_-=\mathcal C`$, the edges with both ends in $`(D\setminus\mathcal C)\cup\{\text{plus boundary sites}\}`$ have the law of the random-cluster measure on this graph with all plus boundary sites wired together and no other condition. All other edges from $`\mathcal C`$ to its complement are closed.

In (E2) the constraint has disappeared. So the uniform estimates (mix) and (uni), and all others that hold for every boundary condition, can be used away from $`\mathcal C`$.

**9.3 Lemma (order).** Let $`0\le a\le b\le l`$, $`\eta\in\mathcal H_a`$, let $`D''=D\cap(D+be_3)`$ and let $`Y\subset D''`$. On $`D''`$ the law $`P^\eta(\cdot\mid Y\text{ is minus})`$ dominates $`P_b(\cdot\mid Y\text{ is minus})`$ stochastically.

*Proof.* $`D''`$ has the heights $`b-l,\dots,l-1`$. Fix the spins outside $`D''`$ for both laws. For $`P^\eta`$ they are $`1`$ at height $`l`$, they are $`\eta`$ on the sides, and at height $`b-l-1`$ they are at least $`-1`$. For $`P_b`$ they are at most 1 at height $`l`$, they are $`1`$ at heights $`\ge b`$ and $`-1`$ below $`b`$ on the sides, and $`-1`$ at height $`b-l-1`$. Since $`\eta=1`$ at heights $`\ge b\ge a`$, every value of the first family is at least the value of the second. Both conditional laws on $`D''\setminus Y`$ are Ising measures with the same couplings and the same spins $`-1`$ on $`Y`$. By FKG the first dominates the second, for all choices of the random outside spins. Average over these. $`\square`$

**9.4 Lemma (pairs).** Let $`V`$ be a finite graph with couplings $`\beta\ge0`$ on its edges, and let $`h^1,h^2`$ be fields on $`V`$ with $`h^1_u\ge|h^2_u|`$. Let $`\sigma^1,\sigma^2`$ be independent Ising configurations with these fields. Put $`p_u=(\sigma^1_u+\sigma^2_u)/2`$, $`q_u=(\sigma^1_u-\sigma^2_u)/2`$, $`K^p_u=h^1_u+h^2_u\ge0`$ and $`K^q_u=h^1_u-h^2_u\ge0`$. Then $`Eq_u=\frac12(E\sigma^1_u-E\sigma^2_u)`$ is nondecreasing in every $`K^q_v`$ and nonincreasing in every $`K^p_v`$. This also holds for values in $`[0,\infty]`$.

*Proof.* This type of inequality is due to Lebowitz. The proof is that of 1.1 to 1.3. Exactly one of $`p_u,q_u`$ is nonzero, and it is $`\pm1`$. The weight is

```math
\exp\Big[2\beta\sum_{u\sim v}(p_up_v+q_uq_v)+\sum_uK^p_up_u+\sum_uK^q_uq_u\Big].
```

Let $`A=\{u:q_u=0\}`$. Given $`A`$, $`p`$ is an Ising model on $`A`$ with field $`K^p`$, $`q`$ is one on $`A^c`$ with field $`K^q`$, and they are independent. The law of $`A`$ is proportional to $`Z^{K^p}_AZ^{K^q}_{A^c}`$. By 1.2 both logarithms are supermodular in $`A`$, so the law of $`A`$ satisfies FKG. The derivative of $`\log Z^{K^q}_{A^c}`$ in $`K^q_v`$ is $`1_{v\notin A}\langle q_v\rangle_{A^c}`$, nonincreasing in $`A`$ by GKS. The derivative of $`\log Z^{K^p}_A`$ in $`K^p_v`$ is $`1_{v\in A}\langle p_v\rangle_A`$, nondecreasing in $`A`$. So $`A`$ decreases stochastically when $`K^q`$ grows and increases when $`K^p`$ grows. For fixed $`A`$ the mean $`\langle q_u\rangle_{A^c}`$ is nonincreasing in $`A`$, nondecreasing in $`K^q`$ and free of $`K^p`$. This proves both statements for finite fields, and limits give infinite ones. $`\square`$

A site with $`\sigma^1=\sigma^2=1`$ frozen has $`K^p=\infty`$, $`K^q=0`$. A site with $`\sigma^1=1`$ frozen and $`\sigma^2`$ without field has $`h^1=\infty`$, $`h^2=0`$, so $`K^p=K^q=\infty`$.

**9.5 Lemma (relaxation).** There are $`c,C`$ with $`m\le\varphi^1_{\Lambda_r}(0\leftrightarrow\partial\Lambda_r)\le m+Ce^{-cr}`$ for $`r\ge1`$, and $`\varphi^\xi_{\Lambda_{2r}}(0\leftrightarrow\partial\Lambda_r)\ge m-Ce^{-cr}`$ for every boundary condition $`\xi`$.

*Proof.* Let $`\varphi`$ be the infinite-volume limit of the wired measures, so $`\varphi(0\leftrightarrow\infty)=m`$. The lower bounds: $`\varphi^1_{\Lambda_r}(0\leftrightarrow\partial\Lambda_r)\ge m`$ is monotonicity in the volume, and by (mix) $`\varphi^\xi_{\Lambda_{2r}}(0\leftrightarrow\partial\Lambda_r)\ge\varphi^1_{\Lambda_{2r}}(0\leftrightarrow\partial\Lambda_r)-e^{-cr}\ge m-e^{-cr}`$. For the upper bound let $`j=\lfloor r/2\rfloor`$. By monotonicity and (mix)

```math
\varphi^1_{\Lambda_r}(0\leftrightarrow\partial\Lambda_r)\le\varphi^1_{\Lambda_{2j}}(0\leftrightarrow\partial\Lambda_j)\le\varphi^0_{\Lambda_{2j}}(0\leftrightarrow\partial\Lambda_j)+e^{-cj}\le\varphi(0\leftrightarrow\partial\Lambda_j)+e^{-cj}.
```

If $`U_i(0)`$ occurs for all $`i\ge j`$, then the crossing cluster of $`\Lambda_i`$ has diameter $`2i`$ and lies in $`\Lambda_{i+1}`$, so it is part of the crossing cluster of $`\Lambda_{i+1}`$. Then all these clusters belong to one infinite cluster. If moreover $`0\leftrightarrow\partial\Lambda_j`$, then $`0`$ is in the crossing cluster of $`\Lambda_j`$ and $`0\leftrightarrow\infty`$. So $`\varphi(0\leftrightarrow\partial\Lambda_j)\le m+\sum_{i\ge j}e^{-ci}`$. $`\square`$

In spins: with plus boundary at distance $`r`$ in all directions, the mean spin is in $`[m,m+Ce^{-cr}]`$.

---

## 10. Next to a plus wall

The properties (mix) and (uni) are available only for boxes that lie in $`D`$. Near the sides and the top of $`D`$ the following lemma replaces them.

**Lemma 10.1 (attachment).** Let $`L`$ be large and let $`Q'=\{y:1\le y_3\le L,\ |y_1|,|y_2|\le L/2\}`$. Let the sites with $`y_3=0`$, $`|y_1|,|y_2|\le L/2`$ be wired. Let $`y_0=(0,0,\lfloor L/2\rfloor)`$ and $`r_1=\lfloor L/8\rfloor`$. For the random-cluster measure on $`Q'`$ and the edges to the wired sites, with any boundary condition on the rest of the boundary, with probability at least $`1-Ce^{-cL}`$ the event $`U_{r_1}(y_0)`$ holds and the crossing cluster $`\mathcal C_{r_1}(y_0)`$ is joined to the wired sites. The same is true for the images of this picture under the symmetries of $`\mathbb Z^3`$.

*Proof.* $`U_{r_1}(y_0)`$ fails with probability at most $`e^{-cr_1}`$ by (uni). We use small cells whose side $`k`$ is a constant. Let $`s=\lfloor\sqrt k\rfloor`$. Let $`\mathcal Q`$ be a cube of $`n^3`$ cells of side $`k`$, $`n=\lfloor L/k\rfloor-2`$, with layers $`jk+1\le y_3\le(j+1)k`$, $`1\le j\le n`$, and at horizontal distance at least $`k`$ from the four sides of $`Q'`$. Call a cell $`c`$ good here if $`U_s(u)`$ holds for all $`u`$ at distance at most 1 from $`c`$. The proof of Lemma 4.1 shows that for adjacent good cells all these crossing clusters belong to one open cluster. The proof of Theorem 4 (condition (g1) only) shows that any given set of $`N`$ cells of $`\mathcal Q`$ is entirely bad with probability at most $`\rho_0^N`$, where $`\rho_0=\rho_0(k)\to0`$ as $`k\to\infty`$.
*Step 1.* Let $`\Pi`$ be a set of at least $`n^2/300`$ and at most $`n^2`$ cells of $`\mathcal Q`$. We claim that with probability at least $`1-e^{-cn}`$ at most half of $`\Pi`$ is covered by the fills $`\hat\Gamma_{\mathcal Q}`$ of Lemma 3.4 ($`\Gamma`$ runs over the $`*`$-components of the set of bad cells). Otherwise $`\sum\min(45|\Gamma|^{3/2},n^2)\ge n^2/600`$, where the sum is over the $`\Gamma`$ whose fill meets $`\Pi`$. Put $`f(\Gamma)=\min(|\Gamma|^{3/2},n^2)/n`$. Then $`\sum f\ge n/27000`$, and $`f(\Gamma)\le|\Gamma|`$: if $`|\Gamma|^{3/2}\le n^2`$ then $`|\Gamma|^{1/2}\le n^{2/3}\le n`$, and otherwise $`f=n\le n^{4/3}\le|\Gamma|`$. A cell $`\pi\in\Pi\cap\hat\Gamma_{\mathcal Q}`$ is joined to $`\Gamma`$ by a path in $`\hat\Gamma_{\mathcal Q}`$, so it is at distance at most $`45g^{3/2}`$ from $`\Gamma`$, $`g=|\Gamma|`$. So for given $`\pi`$ there are at most $`(91g^{3/2})^3b^g`$ such sets. As in Step 3 of Section 7,

```math
E\,e^{\sum f(\Gamma)}\le\exp\Big(\sum_\Gamma(e^{f(\Gamma)}-1)\rho_0^{|\Gamma|}\Big)\le\exp\Big(n^2\cdot\frac1n\sum_{g\ge1}91^3g^{6}(eb\rho_0)^g\Big)\le e^{n/54000}
```

if $`k`$ is large enough. We used $`e^f-1\le fe^f\le\frac{g^{3/2}}ne^g`$. Markov's inequality gives the claim with $`c=1/54000`$.
*Step 2.* Let $`r_2=\lceil r_1/2\rceil`$ and $`r_3=\lfloor r_1/4\rfloor`$. Apply Step 1 to the bottom layer of $`\mathcal Q`$ and to one layer of the cells contained in $`\Lambda_{r_3}(y_0)`$. The latter has about $`(r_1/2k)^2\approx n^2/256`$ cells, more than $`n^2/300`$ for large $`L`$. By Lemma 3.4 the cells outside all fills lie in one connected set $`\mathcal O`$ of good cells. So with probability at least $`1-2e^{-cn}`$, $`\mathcal O`$ contains at least $`n^2/2`$ cells of the bottom layer and a cell $`c_1\subset\Lambda_{r_3}(y_0)`$. All crossing clusters of the cells of $`\mathcal O`$ are in one open cluster $`\mathfrak M`$.
Suppose also that $`U_{r_1}(y_0)`$ and all $`U_{r_2}(y)`$, $`y\in\Lambda_{r_3}(y_0)`$, hold. The boxes $`\Lambda_{2r_2}(y)`$ are in $`Q'`$, so by (uni) this fails with probability at most $`Cr_1^3e^{-cr_1}`$. Let $`y_1\in c_1`$ be a site of $`\mathfrak M`$. It exists, because $`\Lambda_s(u)\subset c_1`$ for the site $`u`$ in the middle of $`c_1`$. $`\mathfrak M`$ also has sites next to the bottom layer, at distance more than $`r_2`$ from $`y_1`$. So it contains an open path from $`y_1`$ to $`\partial\Lambda_{r_2}(y_1)`$ inside $`\Lambda_{r_2}(y_1)`$, of extent at least $`r_2`$, and by $`U_{r_2}(y_1)`$ it contains $`\mathcal C_{r_2}(y_1)`$. This cluster contains a path between two opposite faces of $`\Lambda_{r_2}(y_1)`$, of extent at least $`2r_2\ge r_1`$. As $`r_3+r_2\le r_1`$, the path is in $`\Lambda_{r_1}(y_0)`$, and by $`U_{r_1}(y_0)`$ it belongs to $`\mathcal C_{r_1}(y_0)`$. So $`\mathfrak M`$ contains $`\mathcal C_{r_1}(y_0)`$.
*Step 3.* The goodness of the cells of $`\mathcal Q`$, and with it $`\mathcal O`$, depends on the edges with both ends at heights $`y_3\ge k-s`$, because $`u_3\ge k`$ for all $`u`$ at distance at most 1 from a cell of $`\mathcal Q`$. Fix these edges. For a cell $`c\in\mathcal O`$ of the bottom layer take $`u`$ with $`u_3=k`$ at distance at most 1 from $`c`$. $`\mathcal C_s(u)`$ touches the lower face of $`\Lambda_s(u)`$, so $`\mathfrak M`$ has a site $`w_c`$ with $`y_3=k-s`$ at horizontal distance at most $`s+1`$ from $`c`$. Among the cells take at least $`n^2/8`$, no two of which are adjacent or $`*`$-adjacent. The vertical segments from $`w_c`$ down to $`y_3=0`$ are disjoint for these cells, and none of their edges has been fixed. Given all other edges, an edge is open with probability at least $`p/(2-p)\ge p/2`$. So the probability that no segment is entirely open is at most $`(1-(p/2)^k)^{n^2/8}`$. $`\square`$

**Lemma 10.2 (wall).** There are $`c,C,r_0`$ such that for $`r\ge r_0`$, $`l\ge20r`$, $`u=(x,z)\in D`$ with $`z\ge a+9r`$ and every boundary condition $`\xi`$ on the graph $`\Lambda_{8r}(u)\cap D`$ in which the sites of $`\mathsf W`$ are wired together, the following holds. Connections are inside $`\Lambda_{8r}(u)\cap D`$.
(a) If $`\mathrm{dist}(u)\le r/4`$, then $`\varphi^\xi(u\leftrightarrow\mathsf W)\ge E^+\sigma_u-Ce^{-cr}`$, and

```math
\varphi^\xi\big(u\leftrightarrow\partial\Lambda_r(u)\text{ and }u\not\leftrightarrow\mathsf W\big)\le Ce^{-cr}.
```

(b) If $`\mathrm{dist}(u)\gt r/4`$, then $`\varphi^\xi(u\leftrightarrow\partial\Lambda_{\lfloor r/8\rfloor}(u))\ge E^+\sigma_u-Ce^{-cr}`$.

*Proof.* (b) Let $`r_2=\lfloor r/8\rfloor`$. Then $`\Lambda_{2r_2}(u)\subset D`$. By (mix), and since plus spins on a closer boundary raise the mean, $`\varphi^\xi(u\leftrightarrow\partial\Lambda_{r_2}(u))\ge\varphi^1_{\Lambda_{2r_2}(u)}(u\leftrightarrow\partial\Lambda_{2r_2}(u))-e^{-cr_2}\ge E^+\sigma_u-e^{-cr_2}`$.
(a) Let $`E^{(1)}`$ be the mean of $`\sigma_u`$ in $`\Lambda_{r-1}(u)\cap D`$ with plus spins everywhere outside. Let $`E^{(2)}`$ be the mean of $`\sigma_u`$ in $`\Lambda_{8r}(u)\cap D`$ with plus spins on $`\mathsf W`$ and free boundary on the rest. The event that $`u`$ is joined to $`\mathsf W`$ or to $`\partial\Lambda_r(u)`$ is the event that it is joined to one of them inside $`\Lambda_r(u)`$, because a path that leaves $`\Lambda_{r-1}(u)`$ meets $`\partial\Lambda_r(u)`$. By monotonicity in the boundary condition its probability under $`\varphi^\xi`$ is at most $`E^{(1)}`$. Also $`\varphi^\xi(u\leftrightarrow\mathsf W)\ge E^{(2)}`$ and $`E^{(1)}\ge E^+\sigma_u`$. So both claims follow from

```math
E^{(1)}-E^{(2)}\le Ce^{-cr}.\qquad(10.1)
```

*Removing the wall near $`u`$.* Take the graph $`V=\Lambda_{8r}(u)`$ with free boundary and the pair of Lemma 9.4 with the following fields. On $`\mathsf W\cap V`$ both spins are frozen to 1 ($`K^p=\infty`$, $`K^q=0`$). On $`(D\cap V)\setminus\Lambda_{r-1}(u)`$ the first spin is frozen to 1 and the second has no field ($`K^p=K^q=\infty`$). On $`D\cap\Lambda_{r-1}(u)`$ there are no fields. Then $`2Eq_u=E^{(1)}-E^{(2)}`$. Now lower $`K^p`$ from $`\infty`$ to 0 on $`\mathsf W\cap\Lambda_{r-1}(u)`$ and change nothing else. By Lemma 9.4 $`Eq_u`$ does not decrease. In the new pair the first spin has the law of the Ising model in $`\Lambda_{r-1}(u)`$ with plus boundary. The second is the model on $`V`$ with plus spins on $`\mathsf W'=(\mathsf W\cap V)\setminus\Lambda_{r-1}(u)`$ and free boundary on the rest. Let $`E^{(2')}`$ be its mean at $`u`$. By Lemma 9.5 $`E^{(1)}-E^{(2)}\le m+Ce^{-cr}-E^{(2')}`$. It remains to show

```math
E^{(2')}=\varphi^{(2')}(u\leftrightarrow\mathsf W')\ge m-Ce^{-cr}.\qquad(10.2)
```

*The way to the far wall.* Let $`r_1=\lfloor r/5\rfloor`$. Move from $`u`$ by unit steps away from those walls of $`D`$ that are at distance at most $`r/2`$ from $`u`$ in their coordinate, one coordinate after the other, by $`\lceil r/2\rceil`$ steps in each such coordinate. All boxes $`\Lambda_{2r_1}`$ around the sites visited are in $`\Lambda_{r-1}(u)`$. The last site $`u'`$ has distance more than $`r/2\ge2r_1`$ from all walls. The box $`\{y\in D:\mathrm{dist}(y)\gt 2r_1\}`$ is connected. So we can continue from $`u'`$ with boxes $`\Lambda_{2r_1}\subset D`$ to a site $`y_0`$ as follows. Let $`\mathcal F`$ be a face of $`D`$ at distance at most $`r/4`$ from $`u`$. The site $`y_0`$ is the centre (in the sense of Lemma 10.1) of a cube $`Q'`$ of side $`L=8r_1\le1.6r`$ that touches $`\mathcal F`$, lies in $`D\cap\Lambda_{6r}(u)`$ and does not meet $`\Lambda_r(u)`$. Such a cube exists: shift by $`4r`$ along $`\mathcal F`$ in a horizontal direction parallel to $`\mathcal F`$, away from the nearer wall in that direction, and if needed by at most $`r`$ away from the remaining nearby walls. This is possible as $`l\ge20r`$. All sites used have height at least $`a`$ because $`z\ge a+9r`$. The number of steps is at most $`Cr`$. The wired side of $`Q'`$ is in $`\mathsf W'`$.
By Lemma 9.5 $`u\leftrightarrow\partial\Lambda_{r_1}(u)`$ has probability at least $`m-Ce^{-cr}`$ under $`\varphi^{(2')}`$. By (uni) all events $`U_{r_1}(u_i)`$ along the way hold with probability at least $`1-Cre^{-cr}`$. On these events $`u\in\mathcal C_{r_1}(u)`$, and as in Lemma 4.1 the clusters $`\mathcal C_{r_1}(u_i)`$ of consecutive sites are in one open cluster. By Lemma 10.1 $`\mathcal C_{r_1}(y_0)`$ is joined to $`\mathsf W'`$ with probability at least $`1-Ce^{-cr}`$. This proves (10.2). $`\square`$

By (a), a large cluster next to a plus wall is attached to the wall, with a probability that is uniform in everything outside. This is what makes the sides of the box harmless.

---

## 11. Good cells, and the clusters that carry minus spins

**11.0 Two situations.** This section and the next one are used in two situations.
(S1) $`D=D_l`$ and $`\eta\in\mathcal H_a`$, as in 9.1. Only cells at heights at least $`a+2q`$ are used.
(S2) $`D`$ is a finite box of sites, $`\eta`$ is any configuration of signs outside $`D`$, and only cells at distance at least $`4q`$ from $`\mathbb Z^3\setminus D`$ are used. The measures $`P^\eta`$, $`\mathbf P^\eta`$, the sets $`C_+`$, $`C_-`$ and the properties (E1), (E2) are as in 9.2, with the same proofs, which do not use the shape of $`\eta`$. Put $`\mathsf W=\emptyset`$ in (G2). No cell that is used comes near a wall, so (G2) is void for it.

**11.1 Cells.** In the rest of the paper $`q`$ is a new parameter, not the one of Part I, which is written $`q_1`$ from now on. Let $`q`$ be large and $`s=\lfloor\sqrt q\rfloor`$. Cut each of the three coordinate intervals of $`D`$ into intervals of lengths between $`q`$ and $`2q-1`$. The products are the *cells* of $`D`$. They are indexed by a box in $`\mathbb Z^3`$, and the notions "adjacent", "$`*`$-adjacent", "box", "cube" refer to the indices. A cell $`c`$ is *good* if for all $`u\in D`$

- (G1) $`U_s(u)`$ holds if $`u`$ is at distance at most $`2s`$ from $`c`$ and $`\mathrm{dist}(u)\gt 2s`$,
- (G2) if $`u`$ is at distance at most $`3s`$ from $`c`$ and $`\mathrm{dist}(u)\le2s`$, then it is not true that $`u\leftrightarrow\partial\Lambda_{8s}(u)`$ in $`D`$ and $`u\not\leftrightarrow\mathsf W`$ in $`D\cap\Lambda_{64s}(u)`$.

This depends only on edges in the *neighbourhood* of $`c`$, the set of sites at distance at most $`68s\lt q/2`$ from $`c`$, including the edges to $`\mathsf W`$.

**Lemma 11.2.** Let $`\mathcal C\subset D`$ be a possible value of $`C_-`$, and let $`\mathcal S`$ be a finite set of cells whose neighbourhoods do not meet $`\mathcal C`$. Then $`\mathbf P^\eta(\text{all cells of }\mathcal S\text{ are bad}\mid C_-=\mathcal C)\le\rho^{|\mathcal S|}`$, where $`\rho=\rho(q)\to0`$ as $`q\to\infty`$.

*Proof.* Use (E2). Given the edges outside the neighbourhood of a cell, the edges inside have the law of a random-cluster measure with some boundary condition in which $`\mathsf W`$ is wired. By (uni), and by Lemma 10.2 (a) with $`r=8s`$, the cell is bad with probability at most $`\rho_1=(8q)^3(e^{-cs}+Ce^{-8cs})`$, whatever the outside is. One of the eight residue classes of the indices modulo 2 contains at least $`|\mathcal S|/8`$ cells of $`\mathcal S`$. Their neighbourhoods are disjoint. Condition on one after another. This gives $`\rho_1^{|\mathcal S|/8}`$. Put $`\rho=\rho_1^{1/8}`$. $`\square`$

**11.3 Visited cells.** Let $`N\ge1000s`$ and let $`\mathcal K`$ be the union of $`C_-`$ and of all other open clusters with spin $`-1`$ and diameter at least $`N`$. A cell is *visited* if it contains a site of $`\mathcal K`$. The set of visited cells is $`\mathfrak V`$.

**Lemma 11.4.** Let $`c`$ be a visited cell that may be used by 11.0. If $`c`$ is good, then all cells that are $`*`$-adjacent to $`c`$ are visited. So a visited cell with an unvisited $`*`$-neighbour is bad.

*Proof.* Let $`K`$ be the part of $`\mathcal K`$ which is one open cluster, or one cluster of $`C_-`$, and contains $`u\in c`$. It has spin $`-1`$, so it is not joined to $`\mathsf W`$. From every site $`w\in K`$ there is an open path in $`K`$ to distance $`8s`$ from $`w`$, because the diameter is at least $`1000s`$ or $`K`$ reaches a minus boundary site, and these are far from $`w`$ (at heights below $`a`$ in (S1), at distance at least $`3q`$ in (S2), while $`q\gt 200s`$). By (G2) $`K`$ has no site $`w`$ at distance at most $`3s`$ from $`c`$ with $`\mathrm{dist}(w)\le2s`$. So $`\mathrm{dist}(u)\gt 2s`$, and by (G1) $`u\in\mathcal C_s(u)\subset K`$.
Let $`B`$ be the box of all $`u'\in D`$ at distance at most $`2s`$ from $`c`$. If $`u',u''\in B`$ are neighbours and both have $`\mathrm{dist}\gt 2s`$, then $`\mathcal C_s(u')`$ and $`\mathcal C_s(u'')`$ are in one open cluster (proof of Lemma 4.1). Suppose $`B`$ contains a site with $`\mathrm{dist}\le2s`$. The sites of $`B`$ with $`\mathrm{dist}\gt 2s`$ form a box that contains $`u`$, so there is such a site $`u'`$ with $`\mathrm{dist}(u')=2s+1`$. Then $`\mathcal C_s(u')\subset K`$, and it has a site $`w`$ on the face of $`\Lambda_s(u')`$ towards the wall, with $`\mathrm{dist}(w)=s+1`$ and at distance at most $`3s`$ from $`c`$. This is excluded. So all of $`B`$ has $`\mathrm{dist}\gt 2s`$ and $`\mathcal C_s(u')\subset K`$ for all $`u'\in B`$. Let $`c'`$ be $`*`$-adjacent to $`c`$. As the sides of $`c'`$ are at least $`q\ge4s+4`$, there is $`u'\in c'`$ at distance at most $`s+1\le2s`$ from $`c`$ with $`\Lambda_s(u')\subset c'`$. Hence $`K`$ meets $`c'`$. $`\square`$

(If the difference of the indices of $`c`$ and $`c'`$ vanishes in some coordinate, take $`u'`$ in the middle of the common interval in this coordinate.)

---

## 12. Few visited cells in a cube

**12.1 Cubes.** Let $`v\in D`$ and let $`c_v`$ be its cell. For $`t\ge1`$ let $`Q_t`$ be the following cube of $`M_t^3`$ cells, $`M_t=2t+1`$. In each coordinate take the $`M_t`$ indices at distance at most $`t`$ from the index of $`c_v`$, and if this interval sticks out of the range of the indices of $`D`$, shift it back until it fits. For the $`t`$ that we use, in (S1) the cubes stay at heights at least $`a+2q`$ and at most one wall is reached in each coordinate, and in (S2) they stay at distance at least $`4q`$ from $`\mathbb Z^3\setminus D`$, so no wall is reached. So $`Q_t`$ increases with $`t`$, and it contains all cells at index distance at most $`t`$ from $`c_v`$. Let $`\partial Q_t`$ be the set of cells of $`Q_t`$ that are $`*`$-adjacent to a cell of $`D`$ outside $`Q_t`$. It is the union of the outer layers of those faces of $`Q_t`$ that are not at a wall. In each coordinate at least one of the two faces is of this kind. Layers of faces in different coordinates meet, and layers of opposite faces both meet a layer in another coordinate, so $`\partial Q_t`$ is connected. We have $`\partial Q_t\cap Q_{t-1}=\emptyset`$.

**12.2 Components.** Let $`\mathcal W`$ be a $`*`$-connected component of $`\mathfrak V\cap Q_t`$. Let $`O_1,O_2,\dots`$ be the connected components (nearest neighbours) of $`Q_t\setminus\mathcal W`$, and let $`Y_i`$ be the set of cells of $`\mathcal W`$ that are $`*`$-adjacent to $`O_i`$. A cell of $`Q_t\setminus\mathcal W`$ which is $`*`$-adjacent to $`\mathcal W`$ is not visited, as $`\mathcal W`$ is a component. So all cells of all $`Y_i`$ are bad by Lemma 11.4. We call a set of cells *3-connected* if it is connected when cells at distance at most 3 are joined. The number of 3-connected sets with $`n`$ cells that contain a given cell is at most $`b_3^n`$, $`b_3=342^2`$, as in Lemma 3.3. Write $`M=M_t`$.

**Lemma 12.3.** (a) $`Y_i`$ is 3-connected. (b) $`|Y_i|\ge\frac15\min(|O_i|,M^3-|O_i|)^{2/3}`$. (c) If $`|O_i|\le M^3/2`$, then $`|O_i\cap\partial Q_t|\le36|Y_i|`$. (d) A given cell belongs to at most 27 of the sets $`Y_i`$, and a given set occurs as $`Y_i`$ for at most 27 indices $`i`$. (e) If $`\mathcal W\cap\partial Q_t\ne\emptyset`$ and $`O_i\cap\partial Q_t\ne\emptyset`$, then $`Y_i\cap\mathcal W\cap\partial Q_t\neq\emptyset`$.

*Proof.* (a) Let $`Z_i`$ be the set of cells of $`O_i`$ that are $`*`$-adjacent to $`\mathcal W`$. By Lemma 3.1 with $`\Gamma=\mathcal W`$, $`Z_i`$ is connected. Every cell of $`Z_i`$ is at distance 1 from a cell of $`Y_i`$ and vice versa. Going along a path in $`Z_i`$ and taking for each cell a neighbour in $`Y_i`$, the distance between consecutive ones is at most 3.
(b) Let $`B`$ be the smaller one of $`O_i`$ and $`Q_t\setminus O_i`$. As in the proof of Lemma 3.4 at least $`0.206|B|^{2/3}`$ parallel lines contain an adjacent pair with one cell in $`O_i`$ and one in $`Q_t\setminus O_i`$. The second cell is adjacent to the component $`O_i`$ and not in it, so it is in $`\mathcal W`$ and hence in $`Y_i`$.
(c) Consider one face and the lines orthogonal to it. If a line starts in a cell of $`O_i`$ on this face, then either it is contained in $`O_i`$ or it contains a cell of $`Y_i`$. So the face has at most $`|Y_i|+|O_i|/M`$ cells of $`O_i`$. By (b) and $`|O_i|^{1/3}\le M`$ we have $`|O_i|/M\le|O_i|^{2/3}\le5|Y_i|`$. There are at most six faces.
(d) A cell has 26 $`*`$-neighbours, each in at most one $`O_i`$. The second claim follows from the first.
(e) $`\partial Q_t`$ is connected and contains cells of $`O_i`$ and of $`\mathcal W`$. On a path in $`\partial Q_t`$ from the first to the second kind the first cell outside $`O_i`$ is adjacent to $`O_i`$, so it is in $`\mathcal W`$ and in $`Y_i`$. $`\square`$

**12.4 Cutting.** Let $`\mathcal L=\mathcal W\cap\partial Q_t`$ and $`\ell=|\mathcal L|`$. Define $`\xi'`$ by closing in $`\xi`$ all edges that have an endpoint in a cell of $`\mathcal L`$. These are at most $`48q^3\ell`$ edges. The pair $`(\sigma,\xi')`$ is again allowed in (9.2), and its weight is at least $`\min(1,(1-p)/p)^{48q^3\ell}`$ times the old one. For a fixed set $`\mathcal L`$ at most $`2^{48q^3\ell}`$ configurations have the same image. So with $`C_q=48q^3\log(2\max(1,p/(1-p)))`$, for every event $`\mathcal E`$ on which $`\mathcal W\cap\partial Q_t`$ is the fixed set $`\mathcal L`$,

```math
\mathbf P^\eta(\mathcal E)\le e^{C_q\ell}\,\mathbf P^\eta(\{(\sigma,\xi'):(\sigma,\xi)\in\mathcal E\}).\qquad(12.1)
```

Let $`C'_-`$ be the set $`C_-`$ of the configuration $`\xi'`$.

(i) *$`C'_-`$ does not meet the cells of $`\mathcal W`$.* Suppose $`u\in C'_-`$ is in a cell of $`\mathcal W`$. An open path of $`\xi'`$ leads from $`u`$ to a minus boundary site, which is not adjacent to $`Q_t`$ by 11.0. All its sites in $`D`$ are in $`C_-`$, so all its cells are visited. As long as it stays in $`Q_t`$ consecutive cells are equal or adjacent, so they are in $`\mathcal W`$. The last cell before it leaves $`Q_t`$ for the first time is adjacent to a cell of $`D`$ outside $`Q_t`$, hence in $`\mathcal L`$. But the edge used there is closed in $`\xi'`$.

(ii) *Cells away from $`\mathcal L`$.* Let $`c`$ be a cell of some $`Y_i`$ which is not in $`\mathcal L`$ and not $`*`$-adjacent to $`\mathcal L`$. Then $`c\notin\partial Q_t`$, so all cells of $`D`$ that are $`*`$-adjacent to $`c`$ are in $`Q_t`$. Those in $`\mathcal W`$ contain no site of $`C'_-`$ by (i). Those outside $`\mathcal W`$ are not visited, so they contain no site of $`C_-\supset C'_-`$. So the neighbourhood of $`c`$ does not meet $`C'_-`$. No edge in this neighbourhood was changed, so $`c`$ is bad also for $`\xi'`$.

By (ii), (12.1) and Lemma 11.2 (applied to $`\xi'`$, conditionally on $`C'_-`$), if $`\mathcal L`$ is fixed and $`\mathcal S`$ is a fixed set of cells, then

```math
\mathbf P^\eta\big(\mathcal W\cap\partial Q_t=\mathcal L,\ \mathcal S\subset\textstyle\bigcup_iY_i\text{ for some component }\mathcal W\big)\le e^{C_q\ell}\rho^{|\mathcal S|-27\ell}.\qquad(12.2)
```

(For $`\ell=0`$ no edge is closed, and the statement holds with the factor 1.)

**Lemma 12.5 (one large complement).** There are $`q`$ (large) and $`\delta_1\gt 0`$ depending on $`\beta`$ such that for every $`t`$ and $`g_0\ge1`$ the probability that $`\mathfrak V\cap Q_t`$ has a $`*`$-component $`\mathcal W`$ with a complement component $`|O_*|\gt M^3/2`$ whose $`Y_*`$ satisfies $`|Y_*|\ge g_0`$ and $`\ell\le\delta_1|Y_*|`$ is at most $`4M^3e^{-g_0}`$.

*Proof.* Let $`g=|Y_*|`$. The set $`O_*`$ is a component of $`Q_t\setminus Y_*`$, because it is connected, does not meet $`Y_*`$, and all cells adjacent to it are in $`Y_*`$. It is the only one with more than half of the cells. So $`Y_*`$ determines $`O_*`$ and the set $`T=\partial Q_t\setminus O_*`$.
If $`\ell=0`$, (12.2) and the count of 3-connected sets give at most $`\sum_{g\ge g_0}M^3(b_3\rho)^g`$.
Let $`\ell\ge1`$. Let $`\mathcal F`$ be the family of the different sets among the $`Y_i`$ with $`O_i\ne O_*`$ and $`O_i\cap\partial Q_t\ne\emptyset`$, and let $`h=\sum_{Y\in\mathcal F}|Y|`$. By Lemma 12.3 (c) and (d)

```math
|T|\le\ell+36\cdot27h=\ell+972h,
```

since $`T`$ consists of $`\mathcal L`$ and of the sets $`O_i\cap\partial Q_t`$, $`O_i\neq O_*`$. By (e) every $`Y\in\mathcal F`$ meets $`T`$. The union of $`Y_*`$ and of the sets in $`\mathcal F`$ has at least $`(g+h)/28`$ cells by (d). For given $`Y_*`$ and $`\mathcal L\subset T`$ sum (12.2) over $`\mathcal F`$. With $`1\le4^{\ell+972h-|T|}`$ the sum is at most

```math
e^{C_q\ell}\rho^{g/28-27\ell}\,4^{\ell-|T|}\sum_{\mathcal F}\prod_{Y\in\mathcal F}\big(4^{972}\rho^{1/28}\big)^{|Y|}\le e^{C_q\ell}\rho^{g/28-27\ell}4^{\ell-|T|}\exp\Big(|T|\sum_{n\ge1}\big(b_34^{972}\rho^{1/28}\big)^n\Big).
```

Take $`q`$ so large that the last sum is at most $`\log2`$ and that $`b_3\rho^{1/56}\le e^{-1}/2`$. Then this is at most $`e^{C'_q\ell}\rho^{g/28}2^{-|T|}`$ with $`C'_q=C_q+\log4+27\log(1/\rho)`$. There are at most $`2^{|T|}`$ sets $`\mathcal L\subset T`$. Put $`\delta_1=\log(1/\rho)/(56C'_q)`$. For $`\ell\le\delta_1g`$ we have $`e^{C'_q\ell}\le\rho^{-g/56}`$. So the sum over $`\mathcal L`$ is at most $`\rho^{g/56}`$, and the sum over $`Y_*`$ is at most $`\sum_{g\ge g_0}M^3(b_3\rho^{1/56})^g\le M^3e^{-g_0}`$. $`\square`$

**Lemma 12.6 (no large complement).** After enlarging $`q`$ there is $`\varepsilon_5\gt 0`$, depending on $`\beta`$ and $`q`$, such that for all large $`t`$ the probability that $`\mathfrak V\cap Q_t`$ has a $`*`$-component $`\mathcal W`$ with $`|\mathcal W|\le M^3/8`$, $`\ell\le\varepsilon_5M^2`$ and all $`|O_i|\le M^3/2`$ is at most $`e^{-M^2/4000}`$.

*Proof.* There are at most $`\exp(6M^2\mathsf h(\varepsilon_5))`$ sets $`\mathcal L\subset\partial Q_t`$ with at most $`\varepsilon_5M^2`$ cells, where $`\mathsf h(\varepsilon)=-\varepsilon\log\varepsilon-(1-\varepsilon)\log(1-\varepsilon)`$ is the entropy function. Fix $`\mathcal L`$. Let $`F`$ be the set of the cells in or $`*`$-adjacent to $`\mathcal L`$, $`|F|\le27\varepsilon_5M^2`$. For the configuration $`\xi'`$ let $`\mathcal R`$ be the set of the cells of $`Q_t`$ that are bad and whose neighbourhood does not meet $`C'_-`$. By (ii) all $`Y_i`$ are contained in $`\mathcal R\cup F`$. Let $`\mathfrak c`$ run over the 3-connected components of $`\mathcal R\cup F`$ in $`Q_t`$. Each $`Y_i`$ is in one of them. By Lemma 12.3 (b) and (d)

```math
\sum_{i:Y_i\subset\mathfrak c}|O_i|\le5^{3/2}\Big(\sum_{i:Y_i\subset\mathfrak c}|Y_i|\Big)^{3/2}\le(135|\mathfrak c|)^{3/2}\le1569|\mathfrak c|^{3/2},
```

and the left side is at most $`M^3`$. The sets $`O_i`$ have together at least $`\frac78M^3`$ cells. With $`f(\mathfrak c)=\min(|\mathfrak c|^{3/2},M^3)/M`$ this gives $`\sum_{\mathfrak c}f(\mathfrak c)\ge M^2/1794`$. As in Section 7, $`f(\mathfrak c)\le|\mathfrak c|`$. By Lemma 11.2 a fixed set of cells is contained in $`\mathcal R`$ with probability at most $`\rho`$ to its cardinality, given $`C'_-`$. For disjoint sets $`\Gamma_1,\Gamma_2,\dots`$ the probability that all are components of $`\mathcal R\cup F`$ is at most $`\rho^{\sum|\Gamma_j|-|F|}`$. Expanding $`\prod(1+(e^{f(\mathfrak c)}-1))`$,

```math
E\,e^{\sum f(\mathfrak c)}\le\rho^{-|F|}\exp\Big(\sum_\Gamma(e^{f(\Gamma)}-1)\rho^{|\Gamma|}\Big)\le\rho^{-|F|}\exp\Big(M^3\sum_{n\ge1}\frac{n^{3/2}}M(eb_3\rho)^n\Big)\le\rho^{-|F|}e^{2eb_3\rho M^2}.
```

By (12.1) and Markov's inequality the probability in the lemma is at most

```math
\exp\Big(M^2\Big[6\mathsf h(\varepsilon_5)+C_q\varepsilon_5+27\varepsilon_5\log\tfrac1\rho+2eb_3\rho-\tfrac1{1794}\Big]\Big).
```

Take $`q`$ with $`2eb_3\rho\le10^{-4}`$, then $`\varepsilon_5`$ so small that the first three terms add up to at most $`10^{-4}`$. $`\square`$

**Lemma 12.7 (a long visit is rare).** With $`q,\delta_1,\varepsilon_5`$ as above let $`\varepsilon_6=\min\{\frac1{64},\frac{\varepsilon_5}{63},\frac{(0.03\,\delta_1)^3}{125}\}`$. For large $`t_0`$ and $`1\le n_0\le t_0`$ let $`\mathcal V`$ be the event that $`|\mathfrak V\cap Q_{2t_0}|\le\varepsilon_6(4t_0+1)^3`$ and that some site $`u_0`$ of $`\mathcal K`$ whose cell is in $`Q_{t_0}`$ lies on an open path of $`\mathcal K`$ that stays in the cells of $`Q_{t_0}`$ and visits cells with at least $`n_0`$ different values of one of the three indices. Then

```math
\mathbf P^\eta(\mathcal V)\le t_0\big(4(4t_0+1)^3e^{-n_0/9}+e^{-t_0^2/1000}\big).
```

*Proof.* For $`t_0\lt t\le2t_0`$ let $`\mathcal W_t`$ be the $`*`$-component of $`\mathfrak V\cap Q_t`$ that contains the cell of $`u_0`$. Let $`n(t)=|\mathcal W_t|`$ and $`\ell(t)=|\mathcal W_t\cap\partial Q_t|`$. $`\mathcal W_{t-1}\subset\mathcal W_t`$ and $`\partial Q_t\cap Q_{t-1}=\emptyset`$, so $`n(t)\ge n(t-1)+\ell(t)`$. On $`\mathcal V`$ $`n(t)\le\varepsilon_6(4t_0+1)^3\le M_t^3/8`$, since $`(4t_0+1)/(2t_0+1)\lt 2`$. All cells of the path are in $`\mathcal W_t`$, so $`\mathcal W_t`$ meets at least $`n_0`$ of the $`M_t`$ slices of $`Q_t`$ orthogonal to one axis. A slice consists of the $`M_t^2`$ cells with a given value of the index.
*Claim.* If $`Q_t\setminus\mathcal W_t`$ has a component $`O_*`$ with more than $`M_t^3/2`$ cells, then $`|Y_*|\ge n_0/9`$. Let $`j'`$ be the number of those of the $`n_0`$ slices that contain no cell of $`O_*`$. Each of the other $`n_0-j'`$ slices contains a cell of $`O_*`$ and a cell of $`\mathcal W_t`$, and it is connected. On a path in the slice from the first to the second, the first cell outside $`O_*`$ is adjacent to $`O_*`$. So it is in $`\mathcal W_t`$, and hence in $`Y_*`$. Different slices give different cells, so $`|Y_*|\ge n_0-j'`$. Also $`M_t^3-|O_*|\ge j'M_t^2`$ and $`|O_*|\gt M_t^3/2\ge\frac12j'M_t^2`$. By Lemma 12.3 (b) $`|Y_*|\ge\frac15(\frac12j'M_t^2)^{2/3}\ge\frac18j'^{\,2/3}M_t^{4/3}\ge j'/8`$. The larger of $`n_0-j'`$ and $`j'/8`$ is at least $`n_0/9`$.
Suppose that for no $`t`$ in this range the event of Lemma 12.5 with $`g_0=n_0/9`$ or that of Lemma 12.6 occurs. (If $`n_0\lt 9`$ use $`g_0=1`$ and note that the claimed bound exceeds 1, so nothing has to be shown.) Then for each $`t`$ either $`\ell(t)\gt \varepsilon_5M_t^2`$ or there is a large $`O_*`$ with $`\ell(t)\gt \delta_1|Y_*|`$. In the second case also $`|Y_*|\ge\frac15|Q_t\setminus O_*|^{2/3}\ge\frac15n(t)^{2/3}`$. Since $`\sum\ell(t)\le n(2t_0)\le125\varepsilon_6t_0^3`$ and $`M_t^2\ge4t_0^2`$, the first case occurs for at most $`125\varepsilon_6t_0/(4\varepsilon_5)\le t_0/2`$ values of $`t`$. For the other values, at least $`t_0/2`$ of them, $`n(t)-n(t-1)\ge\frac{\delta_1}5n(t)^{2/3}`$, so $`n(t)^{1/3}-n(t-1)^{1/3}\ge\frac{n(t)-n(t-1)}{3n(t)^{2/3}}\ge\frac{\delta_1}{15}`$. Hence $`n(2t_0)\ge(\delta_1t_0/30)^3\gt 125\varepsilon_6t_0^3`$, because $`1/30\gt 0.03`$. This contradicts the bound on $`n(2t_0)`$. So one of the events occurs for some $`t`$, and Lemmas 12.5 and 12.6 give the claim, as $`M_t^2/4000\ge t_0^2/1000`$. $`\square`$

The exponent is linear in the extent $`n_0`$ of the visit. This is needed for heights of order $`\log l`$.

---

## 13. Proof of Theorem 1

**13.1 Choices.** Let $`q`$, $`\rho`$, $`\delta_1`$, $`\varepsilon_5`$, $`\varepsilon_6`$ be as in Section 12, and put $`\varepsilon_4=\varepsilon_6/(32q^3)`$ and $`\varepsilon=\frac1{100}\min\{\varepsilon_4,m\}`$. Let $`q_1`$, $`H`$, $`\mathsf R`$, $`J`$ be the constants of Section 8 for this $`\varepsilon`$ ($`q_1`$ is called $`q`$ there). All of these depend on $`\beta`$ only. Let $`M`$ be a multiple of $`H`$ with $`A_0(\log l)^{1/2}\le M\le(\log l)^2`$, and let $`j`$, $`\mathsf I`$ and $`\nu`$ be as in Proposition 8.1. Write $`\ell=q_1|\mathsf I|`$. Then $`q_1M\le\ell\le q_1\mathsf R^JM`$, and $`|\mathsf I|/M=(\mathsf R-1)\mathsf R^{j-1}`$ is an integer. Let $`z_c`$ be the middle height of $`q_1\mathsf I`$ and $`v=(0,z_c)`$. We show that

```math
E_\nu\sigma_v\ge m-C\Big(\exp\big(-c\min\{M^2/\log l,M\}\big)+l^{-12}\Big).\qquad(13.1)
```

**13.2 A box with frozen outside.** Let $`\mathcal Q=\big([-\lfloor\ell/2\rfloor,-\lfloor\ell/2\rfloor+\ell)^2\big)\times q_1\mathsf I`$, a cube of $`\ell^3`$ sites. It is the union of $`(|\mathsf I|/M)^2`$ sets $`\Lambda\times q_1\mathsf I`$ as in Proposition 8.1. So with the notation $`\mathsf p=\exp(-c\min\{M^2/\log l,M\})`$

```math
\nu\Big(\sum_{u\in\mathcal Q}\sigma_u\lt (m-50\varepsilon)|\mathcal Q|\Big)\le C\mathsf p.\qquad(13.2)
```

Let $`t_0`$ be the largest integer with $`(4t_0+1)q\le\ell-2`$. Choose a constant $`s''`$ with $`\varphi^1_{\Lambda_{s''-1}}(0\leftrightarrow\partial\Lambda_{s''-1})\le m+\varepsilon_4/2`$ (Lemma 9.5) and an integer $`k_2\ge8`$ with $`k_2q\ge2s''`$. Let $`\Omega`$ be a cube of $`(4t_0+1+2k_2)^3`$ cells of side $`q`$ whose central cell contains $`v`$ in its middle (at distance at most 1). The cubes $`Q_t`$ of 12.1 around $`v`$, $`t\le2t_0`$, stay at distance at least $`k_2q`$ from $`\mathbb Z^3\setminus\Omega`$, and $`Q_{2t_0}\subset\mathcal Q`$ with $`|\mathcal Q\setminus Q_{2t_0}|\le\varepsilon|Q_{2t_0}|`$ for large $`l`$ (as sets of sites). For large $`l`$, $`\Omega`$ lies at heights in $`[1,n-2]`$, because the lowest height of $`\mathcal Q`$ is at least $`q_1M`$. So $`\Omega`$ does not meet the seam.
Given the spins outside $`\Omega`$, the law of the spins in $`\Omega`$ under $`\nu`$ is an Ising measure with boundary condition $`\omega`$ (the spins next to $`\Omega`$) and the field $`\eta`$. Removing the field changes the density by a factor between $`e^{-2\eta|\Omega|}`$ and $`e^{2\eta|\Omega|}`$. As $`\eta=l^{-16}`$ and $`|\Omega|\le C(\log l)^{6}`$, the total variation distance is at most $`l^{-13}`$. Let $`\hat\nu`$ be the law with the outside of $`\Omega`$ from $`\nu`$ and the field-free Ising measure $`P^\omega_\Omega`$ inside. We work with $`\hat\nu`$ and, given $`\omega`$, with the joint measure $`\mathbf P^\omega`$ of (9.2) for $`D=\Omega`$. This is situation (S2) of 11.0, with a random boundary condition. All estimates of Sections 11 and 12 are uniform in $`\omega`$. Let $`N=\lfloor t_0q/65\rfloor`$ in 11.3. All constants $`c,C`$ depend on $`\beta`$ only.

**13.3 Few visited cells.** Up to $`\hat\nu`$-probability $`C\mathsf p+l^{-13}+Ce^{-cM}`$ we have $`|\mathfrak V\cap Q_{2t_0}|\le\varepsilon_6(4t_0+1)^3`$.
*Proof.* Write $`Q`$ for the set of sites of $`Q_{2t_0}`$, $`|Q|=q^3(4t_0+1)^3`$. Let $`\mathrm{Big}`$ be the set of $`u\in Q`$ with $`u\leftrightarrow\partial\Lambda_{s''}(u)`$.
$`|\mathrm{Big}|\le(m+\varepsilon_4)|Q|`$ up to probability $`Ce^{-cM}`$: by (E1) it suffices to prove this under $`\varphi^1_\Omega`$. Split $`Q`$ into $`(3s'')^3`$ classes with spacing $`3s''`$. Given the edges outside $`\Lambda_{s''}(u)`$, $`u`$ is in $`\mathrm{Big}`$ with probability at most $`m+\varepsilon_4/2`$. So in each class the number of sites in $`\mathrm{Big}`$ is stochastically at most binomial, and Hoeffding's inequality applies.
$`|\sum_{u\in Q\setminus\mathrm{Big}}\sigma_u|\le\varepsilon_4|Q|`$ up to probability $`Ce^{-cM}`$: the cluster of such a $`u`$ stays inside $`\Lambda_{s''}(u)`$, so it touches no boundary site and has at most $`(2s''+1)^3`$ sites. Given the edges the signs of these clusters are independent and fair, and Hoeffding's inequality applies.
By (13.2) and 13.2, $`\sum_Q\sigma\ge(m-50\varepsilon)|\mathcal Q|-|\mathcal Q\setminus Q|\ge(m-52\varepsilon)|Q|\ge(m-\varepsilon_4)|Q|`$ up to probability $`C\mathsf p+l^{-13}`$. On all these events let $`\mathrm{Big}^-`$ be the part of $`\mathrm{Big}`$ with minus spin. Then

```math
(m-\varepsilon_4)|Q|\le|\mathrm{Big}|-2|\mathrm{Big}^-|+\varepsilon_4|Q|\le(m+2\varepsilon_4)|Q|-2|\mathrm{Big}^-|,
```

so $`|\mathrm{Big}^-|\le2\varepsilon_4|Q|`$. A visited cell of $`Q_{2t_0}`$ contains a site $`u`$ of $`\mathcal K`$, and $`u\in\mathrm{Big}^-`$, since the cluster of $`u`$ has diameter at least $`N\gt 2s''`$ or reaches the outside of $`\Omega`$. So the number of visited cells is at most $`2\varepsilon_4q^3(4t_0+1)^3\le\varepsilon_6(4t_0+1)^3`$. $`\square`$

**13.4 No visit near v.** Suppose $`\mathcal K`$ has a site $`u_0\in\Lambda_{64N}(v)`$. Its open cluster has diameter at least $`N`$ or reaches the outside of $`\Omega`$. So there is an open path in $`\mathcal K`$ from $`u_0`$ to a site at distance at least $`N/2`$ from $`u_0`$, inside $`\Lambda_{65N}(v)`$. It stays in the cells of $`Q_{t_0}`$, because $`65N\le t_0q`$. One of its coordinates changes by at least $`N/2`$, so it visits cells with at least $`n_0=\lceil N/(4q)\rceil`$ values of one index. By 13.3 and Lemma 12.7

```math
\mathbf P\big(\mathcal K\cap\Lambda_{64N}(v)\neq\emptyset\big)\le C\mathsf p+l^{-13}+Ce^{-cM}+t_0\big(4(4t_0+1)^3e^{-n_0/9}+e^{-t_0^2/1000}\big)\le C(\mathsf p+e^{-cM}+l^{-13}),\qquad(13.3)
```

where $`\mathbf P`$ is $`\mathbf P^\omega`$ averaged over $`\omega`$. We used that $`t_0`$, $`N`$ and $`n_0`$ are at least $`cM`$, and that $`t_0^4e^{-cM}\le Ce^{-cM/2}`$ (as $`t_0\le CM`$).

**13.5 The mean spin.** Let $`\mathcal B`$ be the event that $`v\in C_+\cup C_-`$ or $`v\leftrightarrow\partial\Lambda_N(v)`$. Outside $`\mathcal B`$ the sign of $`v`$ is fair given the edges. On $`\mathcal B`$ we have $`\sigma_v=1`$ unless $`v\in\mathcal K`$. (A cluster that contains $`v`$ and a site of $`\partial\Lambda_N(v)`$ has diameter at least $`N`$.) So $`E\sigma_v\ge\mathbf P(\mathcal B)-2\mathbf P(v\in\mathcal K)`$. If $`C_-`$ does not meet $`\Lambda_{2N}(v)`$, condition on $`C_-`$ and use (E2) and Lemma 9.5: the conditional probability of $`v\leftrightarrow\partial\Lambda_N(v)`$ is at least $`m-Ce^{-cN}`$. So the mean of $`\sigma_v`$ under $`\hat\nu`$ is at least $`m-Ce^{-cN}-3\,\mathbf P(\mathcal K\cap\Lambda_{64N}(v)\neq\emptyset)`$. With (13.3), and since $`\nu`$ and $`\hat\nu`$ differ by at most $`l^{-13}`$ on $`\Omega`$, (13.1) follows. ($`e^{-cM}`$ is at most $`\mathsf p`$ after decreasing the constant in $`\mathsf p`$.)

**13.6 Back to the box.** By Theorem 5, for $`|x|_\infty\le l`$ and $`z_c\le z\le l-1`$

```math
\langle\sigma_{(x,z)}\rangle_l\ge\langle\sigma_{(x,z_c)}\rangle_l\ge E_\nu\sigma_v-l^{-16}(2l+1)^2\,2l\ge m-C\big(\mathsf p+l^{-12}\big).
```

Here $`z_c\le q_1\mathsf R^JM`$. Let $`h`$ be given with $`A_0'(\log l)^{1/2}\le h\le(\log l)^2`$, where $`A_0'=2q_1\mathsf R^J(A_0+H)`$. Take for $`M`$ the largest multiple of $`H`$ with $`q_1\mathsf R^JM\le h`$. Then $`M\ge h/(2q_1\mathsf R^J)`$ and $`M\ge A_0(\log l)^{1/2}`$, and the bound holds for all $`z\ge h`$ with $`\mathsf p\le\exp(-c'\min\{h^2/\log l,h\})`$. This is Theorem 1, with $`A_0'`$ in the place of $`A_0`$. The equality $`\langle\sigma_{(x,z)}\rangle_l=-\langle\sigma_{(x,-1-z)}\rangle_l`$ is in 1.6. $`\square`$

---

## 14. All boundary conditions, up to the walls

From here on $`D=D_l`$, $`\eta\in\mathcal H_a`$, $`0\le a\le l`$, situation (S1), and $`\mathsf D(h)`$ is as in Theorem 1. The constant $`c`$ in $`\mathsf D`$ may decrease from line to line. $`\mathcal K=\mathcal K_N`$ is the set of 11.3. We always assume $`A_0(\log l)^{1/2}\le h\le(\log l)^2`$ and that $`l`$ is large.

**Lemma 14.1 (away from the walls).** Let $`u=(x,z)\in D`$ with $`z\ge a+h`$ and $`\mathrm{dist}(u)\ge N'\ge1`$. Then

```math
2\,\mathbf P^\eta\big(\sigma_u=-1\text{ and }(u\in C_-\text{ or }u\leftrightarrow\partial\Lambda_{N'}(u))\big)\le Ce^{-cN'}+C\,\mathsf D(h).
```

*Proof.* Let $`\mathcal B`$ be the event that $`u\in C_+\cup C_-`$ or $`u\leftrightarrow\partial\Lambda_{N'}(u)`$. As $`\mathrm{dist}(u)\ge N'`$, this is the event $`u\leftrightarrow\partial\Lambda_{N'}(u)`$ if boundary sites are counted as part of the paths. By (E1), monotonicity and Lemma 9.5, $`\mathbf P^\eta(\mathcal B)\le\varphi^1_{\Lambda_{N'}(u)}(u\leftrightarrow\partial\Lambda_{N'}(u))\le m+Ce^{-cN'}`$. Outside $`\mathcal B`$ the sign of $`u`$ is fair given the edges. So $`E^\eta\sigma_u=\mathbf P^\eta(\mathcal B)-2\mathbf P^\eta(\mathcal B,\sigma_u=-1)`$. By Lemma 9.3 with $`b=a`$ and $`Y=\emptyset`$, by (9.1) and Theorem 1, $`E^\eta\sigma_u\ge E_a\sigma_u=\langle\sigma_{(x,z-a)}\rangle_l\ge m-C\mathsf D(h)`$. Subtract. On $`C_+`$ the spin is 1, so the event in the lemma is $`\mathcal B\cap\{\sigma_u=-1\}`$. $`\square`$

**Proposition 14.2.** There are $`\vartheta\in(0,1)`$ and $`C`$ depending on $`\beta`$ such that for every $`v=(x,z)\in D`$ with $`z\ge a+3h`$ ($`h`$ is a real number, only the integers $`t_0`$ and $`N`$ enter the proof) and with $`N=\lfloor t_0q/65\rfloor`$, $`t_0=\lfloor h/(8q)\rfloor`$ (so $`\vartheta h\le N\le h`$),

```math
\mathbf P^\eta\big(\mathcal K_N\cap\Lambda_{64N}(v)\neq\emptyset\big)\le C\,\mathsf D(h)\qquad\text{and}\qquad0\le E^+\sigma_v-E^\eta\sigma_v\le C\,\mathsf D(h).
```

*Proof.* *Geometry.* The cube $`Q_{2t_0}`$ of 12.1 around $`v`$ has $`4t_0+1`$ cells in each direction. As a set of sites, $`\mathcal Q`$, its side lengths are between $`(4t_0+1)q\ge h/3`$ and $`(4t_0+1)(2q-1)\le2h-1`$ for large $`l`$. It contains $`v`$, so its heights are at least $`a+h\ge a+2q`$, and it does not reach the bottom of $`D`$. It touches at most one wall in each coordinate, since $`h`$ is small compared with $`l`$. The cube $`Q_{t_0}`$ contains all sites of $`D`$ at distance at most $`t_0q`$ from $`v`$, and $`65N\le t_0q`$. We have $`|\mathcal Q|\le8q^3(4t_0+1)^3`$.
*Step 1. Few visited cells.* Let $`N'=\lfloor\vartheta_1h\rfloor`$ with a constant $`\vartheta_1`$. The cells of $`Q_{2t_0}`$ that contain a site $`u`$ with $`\mathrm{dist}(u)\lt N'`$ lie in at most three families of parallel layers with at most $`N'/q+1`$ layers each. So they are at most $`3(N'/q+1)(4t_0+1)^2`$ in number. Choose $`\vartheta_1`$ so small, depending on $`q`$ and $`\varepsilon_6`$, that this is at most $`\frac12\varepsilon_6(4t_0+1)^3`$ for large $`l`$, and that $`N'\le N/2`$. Let $`\mathcal X`$ be the number of $`u\in\mathcal Q\cap\mathcal K_N`$ with $`\mathrm{dist}(u)\ge N'`$. Such a $`u`$ has spin $`-1`$ and is in $`C_-`$ or in a cluster of diameter at least $`N\ge2N'`$, which then contains a site at distance at least $`N'`$ from $`u`$. By Lemma 14.1 $`E\mathcal X\le|\mathcal Q|(Ce^{-cN'}+C\mathsf D(h))`$. If $`\mathfrak V\cap Q_{2t_0}`$ has more than $`\varepsilon_6(4t_0+1)^3`$ cells, then $`\mathcal X\ge\frac12\varepsilon_6(4t_0+1)^3\ge\frac{\varepsilon_6}{16q^3}|\mathcal Q|`$. By Markov's inequality this has probability at most $`C(e^{-cN'}+\mathsf D(h))\le C\mathsf D(h)`$, because $`N'\ge ch`$.
*Step 2. No visit near $`v`$.* As in 13.4, a site of $`\mathcal K_N`$ in $`\Lambda_{64N}(v)`$ gives an open path in $`\mathcal K_N`$ inside $`\Lambda_{65N}(v)`$ whose cells have at least $`\lceil N/(4q)\rceil-1\ge ch`$ values of one index (the cells now have sides between $`q`$ and $`2q-1`$ and minus boundary sites are at heights below $`a`$). By Step 1 and Lemma 12.7 with this $`n_0`$ its probability is at most $`C\mathsf D(h)+t_0\big(4(4t_0+1)^3e^{-ch}+e^{-t_0^2/1000}\big)\le C\mathsf D(h)`$. This is the first claim.
*Step 3. The mean spin.* The lower bound $`0`$ is FKG. Let $`\mathcal B`$ be the event that $`v\in C_+\cup C_-`$ or $`v\leftrightarrow\partial\Lambda_N(v)`$. As in 13.5 $`E^\eta\sigma_v\ge\mathbf P^\eta(\mathcal B)-2\mathbf P^\eta(v\in\mathcal K_N)`$. If $`C_-`$ does not meet $`\Lambda_{64N}(v)`$, condition on $`C_-`$ and use (E2) and Lemma 10.2 with $`r=8N`$: the conditional probability of $`v\leftrightarrow\mathsf W`$ or $`v\leftrightarrow\partial\Lambda_N(v)`$ is at least $`E^+\sigma_v-Ce^{-cN}`$. The condition $`z\ge a+9r=a+72N`$ holds, as $`72N\le2t_0q\le h`$. So

```math
E^\eta\sigma_v\ge E^+\sigma_v-Ce^{-cN}-3\,\mathbf P^\eta(\mathcal K_N\cap\Lambda_{64N}(v)\neq\emptyset)\ge E^+\sigma_v-C\mathsf D(h).\ \square
```

---

## 15. Proof of Theorems B, A and D

The map $`\sigma_{(x,z)}\to-\sigma_{(x,-1-z)}`$ sends the box $`D_l`$ to itself and $`\mathcal H_a`$ to itself: for $`z\ge a`$ we have $`-1-z\lt -a`$, and for $`z\lt -a`$ we have $`-1-z\ge a`$. So every statement about heights above $`a`$ has a mirrored one about heights below $`-a`$, and we prove only the first.

**Theorem B.** Let $`l\ge l_0`$, $`u\ge0`$ and $`v=(x,z)\in D`$ with $`z=a+u(\log l)^{1/2}`$. Let $`c`$ be the constant in $`\mathsf D`$ and let $`K_1\ge\max(1,12/c)`$ be an integer.
If $`3A_0\le u\le3K_1(\log l)^{1/2}`$, take $`h=u(\log l)^{1/2}/3\le K_1\log l`$. Then $`\min\{h^2/\log l,h\}\ge\frac{h^2}{K_1\log l}=\frac{u^2}{9K_1}`$, and Proposition 14.2 gives $`E^+\sigma_v-E^\eta\sigma_v\le C(e^{-cu^2/(9K_1)}+l^{-12})`$.
If $`u\gt 3K_1(\log l)^{1/2}`$, take $`h=K_1\log l`$. Then $`z\ge a+3h`$ and $`\mathsf D(h)\le e^{-cK_1\log l}+l^{-12}\le2l^{-12}`$.
If $`u\lt 3A_0`$ the bound holds with a large $`C`$. For $`2\le l\lt l_0`$ enlarge $`C`$, as $`u\le l_0/(\log2)^{1/2}`$ is bounded. Dividing by $`E^+\sigma_v\ge m`$ gives the form stated in Section 0. $`\square`$

**Theorem A.** Let $`l\ge l_0`$, $`h=\lceil K_1\log l\rceil`$ and $`h_*=a+3h\le a+C\log l`$. By FKG $`P^+`$ dominates $`P^\eta`$. By Strassen's theorem there is a coupling with $`\sigma^\eta\le\sigma^+`$ on $`D`$. The probability that they differ somewhere at heights $`\ge h_*`$ is at most

```math
\sum_{v:\,z\ge h_*}\tfrac12(E^+\sigma_v-E^\eta\sigma_v)\le\tfrac12(2l+1)^2l\cdot Cl^{-12}\le\frac1{2l}
```

for large $`l`$. In the same way there is a coupling of $`\sigma^\eta`$ with the configuration $`\sigma^-`$ of the minus box such that they agree at all heights $`\le-1-h_*`$ with probability at least $`1-\frac1{2l}`$. Given $`\sigma^\eta`$, choose $`\sigma^+`$ and $`\sigma^-`$ independently from their conditional laws. This couples all three, and both agreements hold with probability at least $`1-1/l`$. For $`2\le l\lt l_0`$ take $`C\log2\ge l_0`$. Then there is no site of $`D`$ at the heights in question.
For (b), Proposition 14.2 bounds the probability that $`\mathcal K_N`$, which contains $`C_-`$, has a site near a given $`v`$ by $`Cl^{-12}`$ for $`z\ge h_*`$. Sum over $`v`$. Here $`N\le h\le C\log l`$, so clusters of the diameter in (b) are part of $`\mathcal K_N`$. The statement for plus clusters is the mirror image.
For (c) let $`r=\lceil C_{11}\log l\rceil`$. For $`v\in D`$ with $`\mathrm{dist}(v)\gt r`$ Lemma 9.5 gives $`m\le E^+\sigma_v\le m+Ce^{-cr}\le m+l^{-12}`$ if $`C_{11}`$ is large. On $`D`$ the law $`P^+`$ dominates $`\mu_+`$. By Strassen's theorem there is a coupling of $`\sigma^+`$ with $`\omega^+`$ in which they differ at one of these sites with probability at most $`\frac12(2l+1)^2\,2l\,l^{-12}\le\frac1{2l}`$. The same holds for $`\sigma^-`$ and $`\omega^-`$. Choose $`\omega^+`$ given $`\sigma^+`$ and $`\omega^-`$ given $`\sigma^-`$ from the conditional laws, independently of everything else. The errors add up to at most $`2/l`$. For $`l\lt l_0`$ enlarge $`C`$ until no site is concerned. $`\square`$

**Theorem D.** (a) By Theorem B $`\langle\sigma_{(x,z)}\rangle^\eta_l\ge\langle\sigma_{(x,z)}\rangle^+_l(1-C(e^{-cu^2}+l^{-10}))`$ and $`\langle\sigma_{(x,z)}\rangle^+_l\ge m`$. The bracket is at least $`1-\varepsilon`$ if $`u`$ and $`l`$ are larger than constants that depend on $`\beta,\varepsilon`$. For the remaining finitely many $`l`$ enlarge $`C(\beta,\varepsilon)`$ until no height is concerned.
(b) If two laws on $`\{-1,1\}^V`$ satisfy $`P\preceq P'`$, then by Strassen's theorem there is a coupling with $`\sigma\le\sigma'`$, and for $`A\subset V`$

```math
\|P|_A-P'|_A\|\le\sum_{v\in A}P(\sigma_v\ne\sigma'_v)=\tfrac12\sum_{v\in A}(E'\sigma'_v-E\sigma_v).\qquad(15.1)
```

The law $`\langle\cdot\rangle^+_l`$ dominates $`\langle\cdot\rangle^\eta_l`$ and also $`\mu_+`$ on $`D_l`$. Let $`R=\max_{b\in B}|b|_\infty`$, $`\delta=\varepsilon/(2|B|)`$ and $`\varepsilon'=\min(\frac12,\varepsilon/|B|)`$. The mean spin at the centre of $`\Lambda_{r_0}`$ with plus boundary decreases to $`m`$ as $`r_0\to\infty`$. Choose $`r_0`$ so that it is at most $`m+\delta`$, and put $`r=R+r_0+1`$ and $`C'=C(\beta,\varepsilon')+2R`$.
Let $`v=(x,z)+b`$ with $`x,z,b`$ as in the statement. Then $`\Lambda_{r_0}(v)\subset D_l`$, so $`m\le\langle\sigma_v\rangle^+_l\le m+\delta`$. The height of $`v`$ is at most $`l-1`$, and it is at least $`z-R\ge a+C(\beta,\varepsilon')(\log l)^{1/2}`$ because $`2(\log 2)^{1/2}\gt 1`$. By (a) $`\langle\sigma_v\rangle^\eta_l\ge(1-\varepsilon')m`$. Apply (15.1) twice. The distance between the laws of $`(\sigma_v)`$ under $`\langle\cdot\rangle_l^\eta`$ and under $`\mu_+`$ is at most

```math
\tfrac12|B|(\delta+\varepsilon'm)+\tfrac12|B|\delta\le|B|\delta+\tfrac12|B|\varepsilon'\le\varepsilon.
```

(c) The state $`\mu_+`$ is extremal, hence ergodic under translations. So there is $`K`$ such that the mean of $`\sigma`$ over $`[0,K)^3`$ is in $`[m-\varepsilon,m+\varepsilon]`$ with $`\mu_+`$-probability at least $`1-\varepsilon/4`$. Apply (b) with $`B=[0,K)^3`$ and $`\varepsilon/4`$ in place of $`\varepsilon`$. The event for the cube fails with probability at most $`\varepsilon/2`$. For the mirrored cube use the map above. $`\square`$

---

## 16. Proof of Theorem C

By the mirror map of Section 15 it is enough to consider $`C_+`$ and to show that it reaches down to the stated heights. Let $`\mathbf P=\mathbf P^\eta`$, $`\eta\in\mathcal H_a`$, $`0\le a\le l/2`$. All constants depend on $`\beta`$ only, and $`l`$ is large. (For small $`l`$ enlarge $`C`$.)

**16.1 Heights and scales.** Let $`c_2\in(0,1)`$ be a small constant that is chosen in 16.5. Let $`h=c_2\log l`$ and let $`N`$ be the number of Proposition 14.2 for this $`h`$, so $`\vartheta c_2\log l\le N\le h`$. Let $`K_2`$ be a large constant, $`h_1=K_2\log l`$, and let $`N_1`$ be the number of Proposition 14.2 for $`h_1`$. Since $`72N_1\le h_1`$ and $`N_1\geq\vartheta h_1`$ we can choose $`K_2`$ so large that

```math
C\mathsf D(h_1)\le l^{-10},\qquad Ce^{-cN_1}\le l^{-10},\qquad h_1\ge10h+10,\qquad N_1\ge4N,
```

where $`C,c`$ are the constants in Proposition 14.2, (uni) and Lemma 10.1. Put $`z_0=\lceil a+3h\rceil`$ and $`z_1=\lceil a+3h_1\rceil`$. Then $`z_1-4N_1-2\gt z_0+2N`$.
Let $`\mathsf X=\{x\in(\lceil\log l\rceil^2\,\mathbb Z)^2:|x|_\infty\le l/2\}`$. It has $`n_1\ge cl^2/(\log l)^4`$ points. For $`x\in\mathsf X`$ and $`z_0\le z\le z_1+N_1`$ put $`w_{x,z}=(x,z)`$, and let $`\mathsf B_x`$ be the box of all sites at horizontal distance at most $`2N`$ from $`x`$ and heights between $`z_0-2N`$ and $`z_1+N_1+2N`$. These boxes are in $`D`$ and pairwise disjoint, with no edge between two of them. Let $`\mathsf S_x=\{x\}\times[z_-,z_0]`$, where $`z_-=\lfloor a-c_4\log l\rfloor`$ and $`c_4\gt 0`$ is a small constant chosen in 16.5. For $`l`$ large $`z_-\ge-l`$.

**16.2 The minus clusters stay away.** Call $`x\in\mathsf X`$ *free* if $`C_-`$ does not meet $`\mathsf B_x`$. Every site of $`\mathsf B_x`$ is at distance at most $`2N`$ from some $`w_{x,z}`$, and $`z\ge a+3h`$. By Proposition 14.2 (applied with $`h`$ to each of the at most $`C\log l`$ sites $`w_{x,z}`$)

```math
\mathbf P(x\text{ is not free})\le C\log l\,\mathsf D(h)\le C\log l\,(l^{-cc_2^2}+l^{-12})\le Cl^{-c_3},\qquad c_3=cc_2^2/2,
```

since $`\min\{h^2/\log l,h\}=c_2^2\log l`$. By Markov's inequality more than half of the points of $`\mathsf X`$ are free up to probability $`2Cl^{-c_3}`$.

**16.3 Many columns with a good start.** For $`x\in\mathsf X`$ let $`\mathcal A_x`$ be the event that $`w_{x,z_0}\leftrightarrow\partial\Lambda_N(w_{x,z_0})`$ and that $`U_N(w_{x,z})`$ occurs for all $`z_0\le z\le z_1+N_1`$. It depends only on the edges in $`\mathsf B_x`$. Condition on $`C_-=\mathcal C`$. By (E2), (uni) and Lemma 9.5, for each free $`x`$ and given all edges outside $`\mathsf B_x`$, the conditional probability of $`\mathcal A_x`$ is at least $`m-Ce^{-cN}-(z_1+N_1-z_0+1)e^{-cN}\ge m/2`$ for large $`l`$. So, given $`\mathcal C`$, the number of free $`x`$ for which $`\mathcal A_x`$ occurs is stochastically at least binomial with parameters $`|\{\text{free }x\}|`$ and $`m/2`$. Hence up to probability $`2Cl^{-c_3}+e^{-cn_1}`$ there are at least $`mn_1/8`$ free points $`x`$ with $`\mathcal A_x`$.
On $`\mathcal A_x`$ the site $`w_{x,z_0}`$ belongs to $`\mathcal C_N(w_{x,z_0})`$, and as in the proof of Lemma 4.1 the crossing clusters $`\mathcal C_N(w_{x,z})`$ of consecutive heights are parts of one open cluster. So there is an open path $`\pi_x`$ inside $`\mathsf B_x`$ which starts at $`w_{x,z_0}`$ and ends at a site of height at least $`z_1+N_1`$. (A crossing cluster of $`\Lambda_N(w)`$ has a site above $`w`$.)

**16.4 The upper region is attached to the plus wall.** Let $`\mathcal A^*`$ be the event that (i) $`U_{N_1}(w)`$ occurs for all $`w=(y,z_1)`$ with $`|y|_\infty\le l-2N_1`$, and (ii) with $`y_0=(l+1-4N_1,0,z_1)`$ the crossing cluster $`\mathcal C_{N_1}(y_0)`$ is joined to a site of $`\mathsf W`$ by an open path inside the box $`\Lambda_{4N_1}(y_0)\cap D`$ (the last edge leads to $`\mathsf W`$). Then $`\mathbf P(\mathcal A^*)\ge1-Cl^{-7}`$.
*Proof.* By Proposition 14.2 with $`h_1`$, up to probability $`Cl^2\cdot l^{-10}`$ the set $`C_-`$ does not meet any $`\Lambda_{64N_1}((y,z_1))`$, $`|y|_\infty\le l`$. Given such a $`C_-`$, use (E2). By (uni) each event in (i) fails with probability at most $`e^{-cN_1}\le l^{-10}`$. For (ii) use Lemma 10.1, rotated, with $`L=8N_1`$: the cube $`Q'`$ lies in $`D\cap\Lambda_{4N_1}(y_0)`$ and touches the side $`x_1=l+1`$ of the box, whose sites at these heights are in $`\mathsf W`$, as $`z_1-4N_1\ge a`$. $`\square`$
Suppose that $`\mathcal A^*`$ and $`\mathcal A_x`$ occur. Let $`w=(x,z_1)`$. The path $`\pi_x`$ goes from height $`z_0\lt z_1`$ to height $`z_1+N_1`$. The part of it between its last visit to height $`z_1`$ before it first reaches height $`z_1+N_1`$ and this first arrival has heights in $`[z_1,z_1+N_1]`$ and stays at horizontal distance at most $`2N\le N_1`$ from $`x`$. So it lies in $`\Lambda_{N_1}(w)`$, and its length is at least $`N_1`$. By $`U_{N_1}(w)`$ it belongs to $`\mathcal C_{N_1}(w)`$. By (i), as in Lemma 4.1, all $`\mathcal C_{N_1}((y,z_1))`$ with $`|y|_\infty\le l-2N_1`$ are parts of one open cluster, and they are connected to each other inside $`\bigcup_y\Lambda_{N_1}((y,z_1))`$. One of them is $`\mathcal C_{N_1}(y_0)`$. So $`w_{x,z_0}`$ is joined to $`\mathsf W`$ by an open path which first stays in $`\mathsf B_x`$ and then in the region of heights at least $`z_1-4N_1\gt z_0`$.

**16.5 Finite energy.** Let $`\mathsf S=\bigcup_{x\in\mathsf X}\mathsf S_x`$ and let $`\mathcal G`$ be the $`\sigma`$-algebra generated by the spins outside $`\mathsf S`$ and by the edges that have no endpoint in $`\mathsf S`$. Let $`\mathcal E_x`$ be the event that there is a site $`y\notin\mathsf S`$ adjacent to $`\mathsf S_x`$ which is joined to $`\mathsf W`$ by an open path none of whose sites is in $`\mathsf S`$. (If $`y\in\mathsf W`$ no path is needed.) Then $`\mathcal E_x\in\mathcal G`$. If $`\mathcal A^*`$ and $`\mathcal A_x`$ occur, then $`\mathcal E_x`$ occurs: take the open path from $`w_{x,z_0}\in\mathsf S_x`$ to $`\mathsf W`$ of 16.4 and let $`y`$ be the first site after its last visit to $`\mathsf S_x`$. The path does not meet $`\mathsf S_{x'}`$ for $`x'\ne x`$, because $`\mathsf B_x\cap\mathsf S_{x'}=\emptyset`$ and the rest of the path is at heights above $`z_0`$.
On $`\mathcal E_x`$ fix such a $`y`$ by a rule that depends on $`\mathcal G`$ only. Its spin is $`1`$. Let $`\mathcal O_x`$ be the event that all spins on $`\mathsf S_x`$ are $`1`$, all vertical edges between sites of $`\mathsf S_x`$ are open, one edge from $`\mathsf S_x`$ to $`y`$ (fixed by a rule) is open, and all other edges with an endpoint in $`\mathsf S_x`$ are closed. Given $`\mathcal G`$, the law (9.2) of the spins on $`\mathsf S`$ and of the edges that touch $`\mathsf S`$ is a product over $`x\in\mathsf X`$, because no edge joins two different $`\mathsf S_x`$. The configuration in $`\mathcal O_x`$ is allowed. Its weight is at least $`\min(p,1-p)^{6|\mathsf S_x|}`$, and there are at most $`2^{7|\mathsf S_x|}`$ configurations, each of weight at most 1. So on $`\mathcal E_x`$

```math
\mathbf P(\mathcal O_x\mid\mathcal G)\ge\mathrm e^{-C_5|\mathsf S_x|},\qquad C_5=7\log2+6\log\frac1{\min(p,1-p)}.
```

We have $`|\mathsf S_x|\le(c_4+3c_2)\log l+3`$. Choose $`c_2=c_4`$ with $`4C_5c_2\le1`$. Then the conditional probability is at least $`c\,l^{-1}`$. If $`\mathcal O_x`$ occurs, $`\mathsf S_x\subset C_+`$, and $`C_+`$ contains the site $`(x,z_-)`$, whose height is at most $`a-c_4\log l`$. Given $`\mathcal G`$ the events $`\mathcal O_x`$ with $`\mathcal E_x\in\mathcal G`$ are independent. So the probability that $`C_+`$ has no site at height at most $`a-c_4\log l`$ is at most

```math
\mathbf P\big(\mathcal E_x\text{ occurs for fewer than }mn_1/8\text{ points }x\big)+\big(1-c\,l^{-1}\big)^{mn_1/8}\le2Cl^{-c_3}+e^{-cn_1}+Cl^{-7}+e^{-cl/(\log l)^4}\le C'l^{-c}.
```

This proves the first claim for $`C_+`$.

**16.6 Small a.** Let $`a\le c_4\log l`$ and replace $`z_-`$ by $`\lfloor-a-c_4\log l\rfloor`$. Then $`|\mathsf S_x|\le(3c_4+3c_2)\log l+3`$, and with $`c_2=c_4`$, $`6C_5c_2\le1`$, the same proof applies. $`\square`$

*Remarks.* (1) $`C_+`$ and $`C_-`$ are open clusters of the coupling (9.2). The sets of sites that are joined to the walls by paths of plus spins, or of minus spins, contain them, so the lower bounds of Theorem C hold also for these sets. The upper bound of Theorem A (b) is about open clusters. For spin paths such a bound cannot be expected at all $`\beta\gt \beta_c`$ without further assumptions, since minus spins might percolate inside the plus phase. (2) The path from the wall to the start of the segment is long, but it costs nothing, because it runs in the region that Theorem A assigns to the plus phase. Only the last piece of length $`C c_2\log l`$ is forced.

---

## 17. What is used from where, and what stays open

- From arXiv:2611.27805 (Jiang and Lang): the antiperiodic slab, the even and odd variables, the folding comparison. New here: the state with frozen outside columns, its uniqueness and symmetries.
- From Zenodo 25686904 (Shmalo): the overall scheme of 8.2 to 8.6 (weak field, prefix sums, cubes, selection of an interval) with height $`C\log l`$ for the mean spin at one place. New here: the exponential bound of Theorem 2 for nonlinear observables, the observable of Section 5 and Theorem 3, the local shift (8.1), the steps 8.7 and 8.8, and with them the Gaussian tail on the scale $`(\log l)^{1/2}`$. No statement of that preprint is used as an input.
- Reflection positivity, the chessboard estimate and Gaussian domination are due to Fröhlich, Simon and Spencer and to Fröhlich, Israel, Lieb and Simon. Those bounds are for observables that are linear in the spins. We know no earlier source for Theorem 2, where the observable is an arbitrary function of a column and the noise operator $`\mathsf T`$ takes the place of linearity.
- Part II uses standard tools: the random-cluster coupling, stochastic comparison, the duplicate variables of Lebowitz (Lemma 9.4), a Peierls argument with coarse cells, and finite energy. We know no earlier source for the wall estimate (Lemma 10.2), the cube argument of Section 12 in this form, or Theorems A, B and C.
- At low temperature much more is known about the maximum: for large $`\beta`$ the maximal height divided by $`\log l`$ converges to a constant, and the centred maximum is tight (Gheissari and Lubetzky, arXiv:1901.04980 and arXiv:1907.07173). Our statements hold for all $`\beta\gt \beta_c`$ and for all boundary conditions in $`\mathcal H_a`$, without a limit constant.
- The public issues #4726 (low temperature) and #8671 (all $`\beta\gt \beta_c`$, under a hypothesis on the macroscopic shape) on this problem claim lower bounds of order $`\log L`$ for the largest displacement over a patch of a curved interface. The method of Theorem C, finite energy for a segment of length $`c\log l`$ at many places, is the same in spirit. New in Theorem C is that the height is measured from the plane of the boundary curve itself, that nothing is assumed, and that it matches the upper bound of Theorem A. Neither issue has an upper bound of order $`\log L`$.
- The constants are far from optimal, and $`l_0`$ is astronomically large because of $`\kappa=2^{60}`$, of the cell sides needed in Sections 8 and 12 and of the unknown rates in (R2).

*Open.* (1) The fluctuation scale around the shape of an interface that is tilted or curved on a macroscopic scale. This is the main question behind the problem. For $`a`$ much larger than $`\log l`$ the theorems only say that the interface does not leave the range of heights of its boundary curve by more than $`C\log l`$. (2) A lower bound of order $`(\log l)^{1/2}`$ at one place for some $`\beta\gt \beta_c`$, that is the existence of a rough phase and of a roughening transition. (3) A limit of $`H_l/\log l`$ for $`\beta`$ near $`\beta_c`$.
