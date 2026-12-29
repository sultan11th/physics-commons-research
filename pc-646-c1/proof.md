# Step free energy and the (001) facet of the 3D Ising model below the 2D critical inverse temperature

## 1. Model, definitions, results

**Model.** Spins $`\sigma_i=\pm1`$ on $`\mathbb Z^3`$, weight $`\exp(\beta\sum\sigma_i\sigma_j)`$, each nearest-neighbour bond counted once, no field. All surface tensions below are reduced, that is, they contain the factor $`\beta`$. $`\beta_c(2)=\frac12\log(1+\sqrt2)`$. "Ring" means the set of sites outside a finite set $`B\subset\mathbb Z^2`$ that have a neighbour in $`B`$. $`E_B`$ is the set of nearest-neighbour bonds of $`\mathbb Z^2`$ with at least one end in $`B`$.

**Boxes.** $`\Lambda_N(B)=B\times\{-N,\dots,N-1\}`$. For a height function $`h`$ on $`\mathbb Z^2`$, $`Z_h`$ is the partition function in $`\Lambda_N(B)`$ with boundary spin $`+`$ at $`(x,z)`$ if $`z\ge h(x)`$ and $`-`$ otherwise. $`Z_0`$ is the case $`h\equiv0`$ and $`Z_+`$ is the case of an all-plus boundary. We always take $`N\gt 1+\max|h|`$, the maximum being over the ring.

**Surface tension.** For a unit vector $`n=(n',n_3)`$ with $`n_3\gt 0`$ put $`u=n'/n_3`$ and $`h_n(x)=\lceil -u\cdot x\rceil`$. Then $`(x,z)\cdot n\ge0`$ if and only if $`z\ge h_n(x)`$. The surface tension is (Miracle-Sole 1994, eq. (16), times $`\beta`$)

```math
\tau(n)=\lim_{L_1,L_2\to\infty}\lim_{N\to\infty}-\frac{n_3}{L_1L_2}\log\frac{Z_{h_n}}{Z_+},\qquad B \text{ an } L_1\times L_2 \text{ rectangle}.
```

It exists and extends to a convex function on $`\mathbb R^3`$ that is positively homogeneous of degree one (Miracle-Sole 1994, Theorem 2, which cites Messager, Miracle-Sole and Ruiz). It is even, $`\tau(-n)=\tau(n)`$, by spin flip and reflection.

**Step free energy.** For a unit vector $`m\in\mathbb R^2`$ let $`Z^{step}`$ have the boundary condition of $`Z_0`$ except that the ring sites $`(x,0)`$ with $`m\cdot x\lt 0`$ carry $`-`$. This is $`Z_h`$ with $`h=1_{\{m\cdot x\lt 0\}}`$. The step crosses $`B`$ along $`\{m\cdot x=0\}`$, and $`\tau^{step}(m)`$ is the $`\liminf`$ of $`-\frac1{\text{length of the crossing}}\log(Z^{step}/Z_0)`$, with $`B=\{1,\dots,L_1\}\times\{-L_2,\dots,L_2\}`$ for $`m_2\ne0`$ and with $`N\to\infty`$ first, then $`L_2\to\infty`$, then $`L_1\to\infty`$. For $`m_2=0`$ the axes are exchanged.

*The normalization differs from the printed one.* The boundary condition and the order of the limits are those of Miracle-Sole 1994, eqs. (17) and (18). For $`m=(\cos\phi,\sin\phi)`$ the printed formula (18), and also (23) of his survey arXiv:1206.4230, has the factor $`\cos\phi/L_1`$, that is $`m_1/L_1`$. We use $`|m_2|/L_1`$, because $`L_1/|m_2|`$ is the length of the crossing of $`\{m\cdot x=0\}`$ with $`B`$. For the axis step $`m=e_2`$ the printed factor is zero although the step has length $`L_1`$. (The factor $`1/\beta`$ in (18) is absent here because our tensions are reduced.) What we prove does not depend on this choice: for $`m_2\ne0`$ the $`\liminf`$ of $`-\frac1{L_1}\log(Z^{step}/Z_0)`$ is at least $`\tau_K(e_2)\gt 0`$ (Section 7). With the printed factor the bound is $`|m_1|\,\tau_K(e_2)`$ in absolute value, which is positive whenever $`m_1\ne0`$.

**The dual norm.** Let $`K=(K_e)`$ be positive nearest-neighbour couplings on $`\mathbb Z^2`$, periodic under a full-rank lattice $`\mathcal L`$. The dual couplings live on the bonds $`e^*`$ of $`\mathbb Z^{2*}`$ and are $`K^*_e=-\frac12\log\tanh K_e`$. Write $`\langle\cdot\rangle^*`$ for the infinite-volume limit of the free-boundary states of the dual model. Assume

(EXP) there are $`C,c\gt 0`$ with $`\langle s_xs_y\rangle^*\le Ce^{-c|x-y|}`$ for all $`x,y\in\mathbb Z^{2*}`$.

For $`v\in\mathcal L`$ set $`m_K(v)=\lim_n-\frac1n\log\langle s_xs_{x+nv}\rangle^*`$. By the second Griffiths inequality (GKS) $`\langle s_xs_{x+(j+k)v}\rangle^*\ge\langle s_xs_{x+jv}\rangle^*\langle s_{x}s_{x+kv}\rangle^*`$, so the limit exists, is an infimum, and does not depend on $`x`$ (compare two base points at bounded distance with GKS). GKS also gives $`m_K(v+w)\le m_K(v)+m_K(w)`$. So $`m_K`$ extends to a norm on $`\mathbb R^2`$ with $`m_K(v)\ge c|v|`$. For arbitrary $`x,y`$ choose $`\lambda\in\mathcal L`$ at bounded distance from $`y-x`$. Then $`\langle s_xs_y\rangle^*\langle s_ys_{x+\lambda}\rangle^*\le\langle s_xs_{x+\lambda}\rangle^*\le e^{-m_K(\lambda)}`$, and the second factor is bounded below. Hence

```math
\langle s_xs_y\rangle^*\le C_0\,e^{-m_K(y-x)}\quad\text{for all }x,y\in\mathbb Z^{2*}.\tag{1.1}
```

For $`w\in\mathbb R^2`$ let $`w^\perp`$ be $`w`$ turned by 90 degrees and put $`\tau_K(w)=m_K(w^\perp)`$. For a homogeneous coupling $`K\gt \beta_c(2)`$, $`\tau_K`$ is the reduced surface tension of the square-lattice Ising model, and on the axis $`\tau_K(e_1)=2K+\log\tanh K`$ (Onsager). Its value on the axis is used only for printed numbers.

**The patch constant.** Let $`P`$ be the $`4\times4`$ square. For $`s\in\{\pm1\}^{P}`$ let $`Z_P(s)`$ be the partition function of spins $`v\in\{\pm1\}^P`$ with coupling $`\beta`$, plus boundary spins on the ring of $`P`$, and field $`\beta(1+s_x)`$ at $`x`$. Put $`M_P(s)=\log Z_P(s)+\log Z_P(-s)`$. The *central bonds* of $`P`$ are the four bonds of its central $`2\times2`$ square. For a central bond $`\{x,y\}`$ write $`D_{xy}f=f(++)+f(--)-f(+-)-f(-+)`$ (other spins fixed) and

```math
\varepsilon(\beta)=\tfrac14\min_s D_{xy}M_P(s),\qquad K(\beta)=\beta+\varepsilon(\beta).
```

The minimum is over the $`2^{14}`$ patterns of the other spins. By the square symmetry the value is the same for all four central bonds. $`\varepsilon(\beta)\ge0`$ by FKG.

**Theorem A.** *(1) (Finite volume.) For all $`\beta\gt 0`$, all finite $`B`$, all $`N`$ and all $`h`$ with $`N\gt 1+\max|h|`$,*

```math
\frac{Z_h}{Z_0}\le\prod_{k\ge1}r_B(\{h\ge k\})\prod_{k\le0}r_B(\{h\le k-1\}),
```

*where $`r_B(A)`$ is the ratio of the partition functions of the 2D Ising model in $`B`$ with ring spins $`-`$ on $`A`$ and $`+`$ elsewhere, over ring spins all $`+`$. The coupling is $`K(\beta)`$ on every bond that is a central bond of a $`4\times4`$ square contained in $`B`$, and $`\beta`$ on the other bonds of $`E_B`$.*

*(2) (Cusp.) If $`K(\beta)\gt \beta_c(2)`$, then for every unit vector $`n=(n',n_3)`$,*

```math
\tau(n)\ge|n_3|\,\tau(e_3)+\tau_{K(\beta)}(n').
```

*In particular the one-sided derivative of $`\theta\mapsto\tau(\sin\theta\,m,\cos\theta)`$ at $`\theta=0^+`$ is at least $`\tau_{K(\beta)}(m)\gt 0`$ for every unit vector $`m\in\mathbb R^2`$.*

*(3) (Step.) If $`K(\beta)\gt \beta_c(2)`$, then $`\tau^{step}(e_1)\ge2K(\beta)+\log\tanh K(\beta)\gt 0`$, and $`\tau^{step}(m)\gt 0`$ for all $`m`$.*

*(4) (Facet.) If $`K(\beta)\gt \beta_c(2)`$, the Wulff shape $`\mathcal W=\{x:x\cdot n\le\tau(n)\ \forall n\}`$ has a two-dimensional facet with normal $`e_3`$, and this facet contains $`\{(w,\tau(e_3)):w\in\mathcal W_{K(\beta)}\}`$, where $`\mathcal W_K=\{w\in\mathbb R^2:w\cdot p\le\tau_K(p)\ \forall p\}`$ is the Wulff shape of the square-lattice Ising model at coupling $`K`$.*

*(5) $`K(\beta)\gt \beta_c(2)`$ for all $`\beta\ge0.4384`$.*

**Theorem B.** *For every $`\beta\ge0.4366`$ there is a positive periodic coupling $`K`$ on $`\mathbb Z^2`$ that satisfies (EXP), such that (2), (3) and (4) hold with $`\tau_K`$ in place of $`\tau_{K(\beta)}`$. In (3) the axis bound is $`\tau^{step}(e_1)\ge\tau_K(e_1)\gt 0`$. In particular the step free energy is positive and the $`(001)`$ facet is present for all $`\beta\ge0.4366`$.*

The proofs of (2) to (4) and of Theorem B need no constant from near the boundary of $`B`$. That is the content of the strip lemma in Section 5.

## 2. Tools

**GKS.** For an Ising model with Hamiltonian $`\sum_Sa_S\sigma_S`$, all $`a_S\ge0`$, one has $`\langle\sigma_S\rangle\ge0`$ and $`\langle\sigma_S\sigma_T\rangle\ge\langle\sigma_S\rangle\langle\sigma_T\rangle`$ (Griffiths, Kelly and Sherman). So $`\langle\sigma_S\rangle`$ is nondecreasing in every $`a_T`$. If the signs of some couplings are changed, $`|\langle\sigma_S\rangle|`$ does not exceed the value with all signs positive.

**FKG and Holley.** A positive weight $`w`$ on $`\{\pm1\}^V`$ with $`\log w`$ supermodular is positively associated, and marginals of $`w`$ have supermodular logarithm (four functions theorem of Ahlswede and Daykin). Supermodular means $`D_{xy}\log w\ge0`$ for all pairs. *Even* means invariant under the global flip. Under an even weight odd functions have mean zero.

**GHS.** In a pair ferromagnet with nonnegative fields the truncated correlation $`\langle\sigma_x\sigma_y\rangle-\langle\sigma_x\rangle\langle\sigma_y\rangle`$ is nonincreasing in every field (Griffiths, Hurst and Sherman).

**Simon-Lieb.** Let $`G`$ be a finite pair ferromagnet, $`S`$ a set of vertices with $`x\in S`$, $`y\notin S`$, and $`\partial S`$ the vertices of $`S`$ with a neighbour outside $`S`$. Then

```math
\langle s_xs_y\rangle_G\le\sum_{z\in\partial S}\langle s_xs_z\rangle_S\langle s_zs_y\rangle_G,\tag{2.1}
```

where $`\langle\cdot\rangle_S`$ is the free state on $`S`$ (Simon 1980, Lieb 1980). *Proof with random currents.* By the switching lemma (Aizenman 1982) for the subgraph $`S`$ of $`G`$, $`\langle s_xs_z\rangle_S\langle s_zs_y\rangle_G`$ equals $`(Z_SZ_G)^{-1}`$ times the sum of the weights of current pairs $`(n_1\text{ on }S,\ n_2\text{ on }G)`$ with $`\partial n_1=\emptyset`$, $`\partial n_2=\{x,y\}`$ and with $`x`$ joined to $`z`$ inside $`S`$ by $`n_1+n_2`$. Since $`\partial n_2=\{x,y\}`$, $`n_2`$ contains a path from $`x`$ to $`y`$, and its part up to the first exit from $`S`$ joins $`x`$ to some $`z\in\partial S`$ inside $`S`$. So for each pair the number of admissible $`z`$ is at least one, and the sum over $`z`$ is at least $`\langle s_xs_y\rangle_G`$. $`\square`$ A plus boundary is included by adding one ghost vertex $`y=g`$ joined to the boundary vertices.

**Random-cluster measure.** For a finite pair ferromagnet with couplings $`J_e`$, let $`\phi`$ be the random-cluster measure with $`q=2`$ and $`p_e=1-e^{-2J_e}`$. Then $`\langle s_xs_y\rangle=\phi(x\leftrightarrow y)`$, and for a set $`F`$ of vertices $`\langle\prod_Fs\rangle=\phi(\text{every cluster contains an even number of points of }F)`$. $`\phi`$ is positively associated, it is increasing in the $`J_e`$, in the graph (free boundary), and in the boundary condition, and it has the domain Markov property (Grimmett, *The Random-Cluster Model*). An edge is closed with conditional probability at least $`1-p_e`$ given all other edges.

**Lemma 2.1 (comparison of ratios).** *Let $`V`$ be finite and let $`g_1,g_2`$ be two extra vertices. Let $`F=\sum_Qc_Q\phi_Q`$ with $`c_Q\ge0`$, $`Q\subset V\cup\{g_1,g_2\}`$, where $`\phi_Q=1`$ if $`\sigma`$ is constant on $`Q`$ and $`0`$ otherwise. Let $`M`$ be an even supermodular function on $`\{\pm1\}^V`$. For a potential $`U`$ let $`Z^{ab}(U)=\sum_{\sigma\in\{\pm1\}^V}e^{U}`$ with $`\sigma_{g_1}=a`$, $`\sigma_{g_2}=b`$, and $`R(U)=Z^{-+}(U)/Z^{++}(U)`$. Then $`R(F+M)\le R(F)`$. Moreover $`\langle\sigma_x\rangle^{++}_{F+M}\ge\langle\sigma_x\rangle^{++}_F`$ for $`x\in V`$.*

*Proof.* Write $`e^{c_Q\phi_Q}=1+w_Q\phi_Q`$ with $`w_Q=e^{c_Q}-1\ge0`$. Expanding the product over $`Q`$ gives $`Z^{ab}(F+M)=\sum_\eta w(\eta)N_\eta(a,b)`$ with $`\eta\in\{0,1\}^{\mathcal Q}`$, $`w(\eta)=\prod w_Q^{\eta_Q}`$, where $`N_\eta(a,b)`$ is the sum of $`e^M`$ over the $`\sigma`$ that are constant on the clusters of $`\eta`$ and equal $`a,b`$ at $`g_1,g_2`$. As a function of the cluster spins, $`M`$ is again even and supermodular.
If $`\eta`$ joins $`g_1`$ to $`g_2`$ then $`N_\eta(-,+)=0`$. Otherwise let $`S(a,b)`$ be the marginal weight of the spins of the two clusters of $`g_1`$ and $`g_2`$. It has supermodular logarithm and is even, so $`S(-,+)^2=S(-,+)S(+,-)\le S(+,+)S(-,-)=S(+,+)^2`$. Hence $`N_\eta(-,+)\le N_\eta(+,+)`$, with equality if $`M=0`$.
Let $`\mathbb P_M`$ be the probability on $`\eta`$ proportional to $`w(\eta)N_\eta(+,+)`$. We have shown $`R(F+M)\le\mathbb P_M(g_1\not\leftrightarrow g_2)`$ and $`R(F)=\mathbb P_0(g_1\not\leftrightarrow g_2)`$.
Now merge $`g_1`$ and $`g_2`$ into one vertex $`g`$. By evenness $`N_\eta(+,+)`$ is half the sum of $`e^M`$ over all cluster spins of the merged graph. So for $`\eta`$ with $`\eta_Q=0`$ the ratio $`\mathbb P_M(\eta^{Q,1})/\mathbb P_M(\eta^{Q,0})`$ is $`w_Q\,\nu_\eta(\text{all }k\text{ clusters that meet }Q\text{ have equal spins})`$, where $`\nu_\eta\propto e^M`$ is even with supermodular logarithm. By evenness and FKG this probability is $`2\nu_\eta(\text{all }k\text{ spins are }+)\ge2\cdot2^{-k}`$, with equality if $`M=0`$. For $`M=0`$ the ratio $`w_Q2^{1-k}`$ is nondecreasing in $`\eta`$, because $`k`$ does not increase when $`\eta`$ increases. By Holley's criterion $`\mathbb P_M`$ dominates $`\mathbb P_0`$ stochastically. The event $`\{g_1\not\leftrightarrow g_2\}`$ (joined through $`V`$, before the merging) is decreasing. So $`R(F+M)\le\mathbb P_0(g_1\not\leftrightarrow g_2)=R(F)`$.
For the last statement, given $`\eta`$ the mean of $`\sigma_x\sigma_g`$ is one if $`x\leftrightarrow g`$ and is nonnegative otherwise by FKG and evenness, and it is zero in the second case if $`M=0`$. So $`\langle\sigma_x\rangle^{++}_{F+M}\ge\mathbb P_M(x\leftrightarrow g)\ge\mathbb P_0(x\leftrightarrow g)=\langle\sigma_x\rangle^{++}_F`$. $`\square`$

A pair term $`J\sigma_x\sigma_y`$ is $`2J\phi_{\{x,y\}}-J`$, so pair ferromagnets are covered.

**Lemma 2.2 (monotonicity).** *If $`U=\sum_Sa_S\sigma_S`$ with $`a_S\ge0`$ and $`|S|`$ even, $`S\subset V\cup\{g_1,g_2\}`$, then $`R(U)`$ is nonincreasing and $`\langle\sigma_x\rangle^{++}_U`$ is nondecreasing in every $`a_S`$.*

*Proof.* Let $`g_1,g_2`$ be free spins as well. $`U`$ is even, so $`R(U)=\frac{1-\langle g_1g_2\rangle}{1+\langle g_1g_2\rangle}`$, and $`\langle g_1g_2\rangle`$ is nondecreasing by GKS. The second statement is GKS with $`g_1`$ and $`g_2`$ identified. $`\square`$

## 3. From the box to a slab with one free layer on each side

**Lemma 3.1 (splitting).** $`\displaystyle\frac{Z_h}{Z_0}\le\prod_{k\ge1}\frac{Z_{h_k}}{Z_{k-1}}\prod_{k\le0}\frac{Z_{h^-_k}}{Z_{k}}`$ *with $`h_k=k-1+1_{\{h\ge k\}}`$ and $`h_k^-=k-1_{\{h\le k-1\}}`$. (An integer index means the constant height function.)*

*Proof.* The partition function as a function of the boundary spins has supermodular logarithm, since it is a marginal of a weight with this property. The boundary conditions of $`h`$ and $`g`$ have join and meet given by $`\min(h,g)`$ and $`\max(h,g)`$. So $`Z_hZ_g\le Z_{\max(h,g)}Z_{\min(h,g)}`$. With $`g=0`$ this gives $`Z_h/Z_0\le(Z_{\max(h,0)}/Z_0)(Z_{\min(h,0)}/Z_0)`$. Let $`h\ge0`$ and $`h^{(k)}=\min(h,k)`$. With $`g=k-1`$ we get $`Z_{h^{(k)}}Z_{k-1}\le Z_{h_k}Z_{h^{(k-1)}}`$, because $`\max(\min(h,k),k-1)=h_k`$ and $`\min(\min(h,k),k-1)=h^{(k-1)}`$. Multiply over $`k\ge1`$. The case $`h\le0`$ is the image of this one under $`z\mapsto-1-z`$ and spin flip, which maps $`h`$ to $`-h`$ and $`k`$ to $`1-k`$. $`\square`$

Consider one factor $`Z_{h_k}/Z_{k-1}`$ with $`k\ge1`$. The two boundary conditions differ only in the plane $`z=k-1`$, which we call the midplane. There the ring carries $`-`$ on $`A=\{h\ge k\}`$ and $`+`$ elsewhere in the numerator, and $`+`$ everywhere in the denominator. The boundary is $`+`$ above and $`-`$ below. There are $`N+k-1`$ layers below the midplane and $`N-k\ge1`$ above, so the lower side is at least as deep. The case $`k\le0`$ is the mirror image.

Define for $`s\in\{\pm1\}^B`$

```math
Z_B(s)=\sum_{v\in\{\pm1\}^B}\exp\Big(\beta\!\!\sum_{\{x,y\}\subset B}\!v_xv_y+\beta\sum_xd_xv_x+\beta\sum_x(1+s_x)v_x\Big),\qquad M_B(s)=\log Z_B(s)+\log Z_B(-s),
```

where the first sum is over nearest-neighbour bonds and $`d_x`$ is the number of ring neighbours of $`x`$. Let $`R^{slab}_B(A)`$ be the ratio $`R`$ of Lemma 2.1 for the potential $`\beta\sum_{E_B}ss+M_B(s)`$, where the ring sites in $`A`$ are identified with $`g_1`$ and the other ring sites with $`g_2`$.

**Lemma 3.2 (freezing).** *$`Z_{h_k}/Z_{k-1}\le R^{slab}_B(\{h\ge k\})`$ for $`k\ge1`$, and $`Z_{h_k^-}/Z_k\le R_B^{slab}(\{h\le k-1\})`$ for $`k\le0`$.*

*Proof.* Let $`k\ge1`$. *Step 1.* Put an extra field $`-t`$ on a site below the midplane. The derivative of $`\log(Z_{h_k}/Z_{k-1})`$ in $`t`$ is $`-\langle\sigma\rangle_{h_k}+\langle\sigma\rangle_{k-1}\ge0`$ by FKG. With $`t\to\infty`$ on all sites of the excess layers the lower side gets the same depth as the upper side, and the ratio does not decrease.

*Step 2.* Now both sides have depth $`p\ge1`$. Let $`W=B\times\{1,\dots,p\}`$ be the half box above the midplane, $`s`$ the midplane spins, $`u`$ the upper spins, and $`l`$ the lower spins reflected to $`W`$ and flipped. Then $`u`$ and $`l`$ have the same couplings $`\beta`$ and the same boundary fields $`b_x\ge0`$ (from plus boundary spins), and $`s_x`$ interacts through $`\beta s_x(u_{(x,1)}-l_{(x,1)})`$. Let $`a\subset W`$ be the set where $`u=l`$ and $`a^c`$ the set where $`u=-l=:q`$. On $`a`$ write $`u=l=:\alpha`$. The terms between $`a`$ and $`a^c`$ cancel, and so do the fields on $`a^c`$ and the coupling of $`s`$ to $`a`$. So for the ring condition $`e`$ in the midplane

```math
Z_e=\sum_{a\subset W}\zeta(a)\,Y_e(a^c),
```

where $`\zeta(a)`$ is the partition function of $`\alpha`$ on $`a`$ with couplings $`2\beta`$ and fields $`2b_x`$, and $`Y_e(a^c)`$ is the partition function of $`(s,q)`$ with coupling $`\beta`$ in the midplane and to its ring, $`2\beta`$ between $`q`$'s and $`2\beta`$ between $`s_x`$ and $`q_{(x,1)}`$.

(i) $`\varrho(a)=Y_e(a^c)/Y_+(a^c)`$ is nondecreasing in $`a`$. Multiply all couplings of one spin $`q_y`$ by $`t\in[0,1]`$. The derivative of $`\log(Y_e/Y_+)`$ in $`t`$ is a positive combination of terms $`\langle\sigma_S\rangle_e-\langle\sigma_S\rangle_+\le0`$ (GKS). At $`t=0`$ the spin has been removed, up to a factor 2 in both.

(ii) $`\zeta`$ and $`a\mapsto Y_+(a^c)`$ have supermodular logarithm on the subsets of $`W`$. For $`\zeta`$ take $`x,y\notin a`$ and multiply all couplings and the field of $`y`$ by $`t`$. At $`t=0`$ the expression $`\log\zeta(a\cup\{x,y\})-\log\zeta(a\cup x)-\log\zeta(a\cup y)+\log\zeta(a)`$ is zero. Its derivative in $`t`$ is a sum of terms $`J(\langle\alpha_y\alpha_z\rangle_{a\cup\{x,y\}}-\langle\alpha_y\alpha_z\rangle_{a\cup y})\ge0`$, of a similar field term, and of $`J_{xy}\langle\alpha_x\alpha_y\rangle\ge0`$. The proof for $`Y_+`$ is the same, and complements preserve supermodularity.

(iii) Add a field $`t\ge0`$ to both $`u_v`$ and $`l_v`$ for a site $`v\in W`$ in a layer $`z\ge2`$. This only adds $`2t`$ to the field of $`\alpha_v`$ in $`\zeta`$. With $`w(a)=\zeta(a)Y_+(a^c)`$ and $`g(a)=1_{\{v\in a\}}\langle\alpha_v\rangle_a`$, the derivative of $`\log(Z_e/Z_+)`$ in $`t`$ is $`2\,\mathrm{Cov}_w(\varrho,g)/\mathbb E_w\varrho`$. By (i), by GKS for $`g`$, and by FKG for $`w`$, it is nonnegative.

With $`t\to\infty`$ on all layers $`z\ge2`$, the ratio does not decrease and becomes the ratio for the slab with free layers $`z=-1,0,1`$ and frozen spins $`+`$ at $`z=2`$ and $`-`$ at $`z=-2`$. Summing over $`u`$ gives $`Z_B(s)`$. Summing over $`l`$ gives $`Z_B(-s)`$. So the ratio is $`R^{slab}_B(A)`$. The case $`k\le0`$ follows by the mirror image. $`\square`$

**Lemma 3.3 (magnetization).** *In the box with $`h\equiv0`$ and any $`N\ge2`$, the mean of $`\sigma_{(x,0)}`$ is at least $`\langle s_x\rangle^{++}`$ for the potential $`\beta\sum_{E_B}ss+M_B`$.*

*Proof.* There are $`N`$ layers below and $`N-1`$ above the plane $`z=0`$. A field $`-t`$ on the excess layer lowers $`\langle\sigma_{(x,0)}\rangle`$ by FKG. In Step 2 with $`e=+`$, $`\langle s_x\rangle=\mathbb E_w[\langle s_x\rangle_{Y_+(a^c)}]`$, and the inner mean is nonincreasing in $`a`$ by GKS. The derivative in $`t`$ of (iii) is $`2\,\mathrm{Cov}_w(\langle s_x\rangle_{Y_+(a^c)},g)\le0`$. $`\square`$

*Remark.* Lemma 3.3 and the statements on means in Propositions 4.2 to 4.4 are not used for Theorems A and B. They are the ratio-free part of the argument, which leads to the magnetization result of issue 8404. We claim nothing new for the magnetization.

## 4. Planar comparison

**Lemma 4.1 (localization).** *$`M_B`$ is even and supermodular. If $`x,y\in P\subset B`$, then $`D_{xy}M_B(s)\ge D_{xy}M_P(s|_P)`$, where $`M_P`$ is defined with plus spins on the ring of $`P`$. More generally the right side may be replaced by the value with the field $`\beta(1\pm s_z)`$ raised to $`2\beta`$ at any set of sites $`z\in P\setminus\{x,y\}`$.*

*Proof.* Evenness is clear. $`\log Z_B`$ is a function of the fields $`f_z=\beta(1+s_z)\in[0,2\beta]`$, and

```math
D_{xy}\log Z_B(s)=\int_0^{2\beta}\!\!\int_0^{2\beta}\big(\langle v_xv_y\rangle-\langle v_x\rangle\langle v_y\rangle\big)\,df_x\,df_y\ge0
```

by FKG. By GHS the integrand does not increase when fields are raised. Raise the fields to $`+\infty`$ on $`B\setminus P`$, and to $`2\beta`$ at the chosen sites. The same holds for $`s\mapsto\log Z_B(-s)`$. $`\square`$

**Proposition 4.2 (comparison, homogeneous case).** *For all finite $`B`$ and all sets $`A`$ of ring sites, $`R^{slab}_B(A)\le r_B(A)`$, with $`r_B`$ as in Theorem A(1). Also $`\langle s_x\rangle^{++}`$ for the slab potential is at least the plus-boundary mean in the planar model of Theorem A(1).*

*Proof.* Let $`E'`$ be the set of bonds that are a central bond of a $`4\times4`$ square in $`B`$. Then $`M'=M_B-\varepsilon(\beta)\sum_{E'}s_xs_y`$ is even. For $`\{x,y\}\in E'`$ we have $`D_{xy}M'\ge4\varepsilon-4\varepsilon=0`$ by Lemma 4.1 and $`D_{xy}(s_xs_y)=4`$. For other pairs $`D_{xy}M'=D_{xy}M_B\ge0`$. So Lemma 2.1 applies with $`F`$ the pair ferromagnet with coupling $`\beta+\varepsilon`$ on $`E'`$ and $`\beta`$ on the rest of $`E_B`$. $`\square`$

**Proof of Theorem A(1).** Combine Lemmas 3.1 and 3.2 and Proposition 4.2. $`\square`$

### 4.1 Comparison with a periodic coupling

This follows the reduction of issue 8404 (hyperedges, pruning to diamonds, decimation), which was made there for the magnetization. We need it for ratios and give the full argument.

*Diamonds.* $`\mathcal L=\mathbb Z(3,3)+\mathbb Z(3,-3)`$ and $`\mathcal C=(3,0)+\mathcal L`$. For $`c\in\mathcal C`$ let $`D_c=\{w:\|w-c\|_1\le3\}`$, let $`H_c`$ be its interior $`\{\|w-c\|_1\le2\}`$ and $`\partial D_c`$ its 12 boundary sites. In the coordinates $`a=x+y`$, $`b=x-y`$ the $`D_c`$ are the closed squares of the grid of side 6. So $`\mathbb Z^2=\bigcup_cD_c`$, the interiors are disjoint, every nearest-neighbour bond lies in exactly one $`D_c`$ (36 bonds in each, none joining two boundary sites), and two diamonds share a corner site, a side of 4 sites, or nothing. Each of the four sides $`\Sigma_1,\dots,\Sigma_4`$ of $`D_c`$ belongs to exactly two diamonds.

*Hyperedges.* Let $`\mathcal Q`$ be a set of finite subsets $`Q\subset\mathbb Z^2`$, each contained in some translate of a $`4\times4`$ square, with weights $`c_Q\gt 0`$, invariant under translations and under the eight symmetries of the square. For $`k=|Q|`$, $`\phi_Q=2^{1-k}\sum_{S\subset Q,|S|\,even}\sigma_S`$. For a diamond $`D`$ put

```math
h_{Q,D}=1_{\{|Q\cap D|\ge2\}}2^{-(k-|Q\cap D|)}\phi_{Q\cap D}-\tfrac12\sum_{j=1}^41_{\{|Q\cap\Sigma_j|\ge2\}}2^{-(k-|Q\cap\Sigma_j|)}\phi_{Q\cap\Sigma_j}.
```

*Decimated weights.* For $`\beta_a\gt 0`$ and $`K`$ a coupling on the 36 bonds of $`D`$ that is invariant under the eight symmetries of $`D`$, let, for $`s\in\{\pm1\}^{\partial D}`$,

```math
W_G(s)=\sum_{\sigma\text{ on }H}\exp\Big(\beta_a\sum_{\text{bonds of }D}\sigma\sigma+\sum_Qc_Qh_{Q,D}\Big),\qquad W_K(s)=\sum_{\sigma\text{ on }H}\exp\Big(\sum_{\text{bonds of }D}K_e\sigma\sigma\Big).
```

**Proposition 4.3.** *Let $`\beta\ge\beta_a`$ and suppose*

*(H1) for each pair $`x,y`$ contained in some $`Q\in\mathcal Q`$ there is a finite box $`P\ni x,y`$, all of whose points are within distance 6 (in each coordinate) of the rectangle spanned by $`x,y`$, such that $`D_{xy}M_P(s)\ge\sum_Qc_QD_{xy}\phi_Q(s)`$ for all $`s`$, at the inverse temperature $`\beta`$,*

*(H2) $`D_{pq}(\log W_G-\log W_K)(s)\ge0`$ for all pairs $`p,q\in\partial D`$ and all $`s`$.*

*Extend $`K`$ to $`\mathbb Z^2`$ by $`\mathcal L`$-periodicity. Let $`B`$ be finite. Then for all sets $`A`$ of ring sites, $`R^{slab}_B(A)\le R_J(A)`$, where $`R_J`$ is the planar ratio with couplings $`J_e=K_e`$ on all bonds at distance at least 20 from $`B^c`$, and each other $`J_e`$ equal to $`\beta`$ or to $`K_e`$. The mean $`\langle s_x\rangle^{++}`$ for the slab is at least the one of the planar model $`J`$.*

*Proof.* Let $`\mathcal C_B`$ be the set of $`c\in\mathcal C`$ with $`D_c`$ at distance at least 13 from $`B^c`$ and $`\Omega=\bigcup_{\mathcal C_B}D_c`$. A diamond has diameter 6, so all bonds at distance at least 20 from $`B^c`$ lie in $`\Omega`$. Let $`\mathcal Q_B`$ be the set of $`Q\in\mathcal Q`$ with $`|Q\cap\Omega|\ge2`$ and $`G=\sum_{\mathcal Q_B}c_Q\phi_Q`$.

(a) $`M_B-G`$ is even and supermodular. For a pair in no $`Q\in\mathcal Q_B`$ this is $`D_{xy}M_B\ge0`$. For a pair $`x,y\in Q\in\mathcal Q_B`$, the points $`x,y`$ are within distance 3 of $`\Omega`$ in each coordinate, so the box $`P`$ of (H1) lies in $`B`$. By Lemma 4.1 and $`D_{xy}\phi_{Q'}\ge0`$ we get $`D_{xy}M_B\ge D_{xy}M_P\ge\sum_{Q\in\mathcal Q}c_QD_{xy}\phi_Q\ge D_{xy}G`$. Lemma 2.1 with $`F=\beta\sum_{E_B}ss+G`$ gives $`R^{slab}_B\le R(F)`$.

(b) *Pruning.* For even $`S\subset Q`$ with $`|S|\ge2`$ the coefficient of $`\sigma_S`$ in $`\sum_{c\in\mathcal C_B}h_{Q,D_c}`$ is $`2^{1-k}\lambda`$ with $`\lambda=\sum_{c\in\mathcal C_B}(1_{\{S\subset D_c\}}-\frac12\sum_j1_{\{S\subset\Sigma_j(D_c)\}})`$. If $`S`$ lies in a side, that side is unique, it belongs to two diamonds, and no other diamond contains $`S`$. Then $`\lambda`$ is half the number of these two diamonds in $`\mathcal C_B`$, so $`\lambda\in\{0,\frac12,1\}`$. If $`S`$ lies in no side it is contained in at most one diamond and $`\lambda\in\{0,1\}`$. So $`0\le\lambda\le1`$ and all coefficients of $`\sum_c h_{Q,D_c}`$ are between 0 and those of $`\phi_Q`$. By Lemma 2.2 $`R(F)\le R(F_1)`$, $`F_1=\beta_a\sum_{\text{bonds in }\Omega}ss+\beta\sum_{\text{other bonds}}ss+\sum_{c\in\mathcal C_B}\sum_Qc_Qh_{Q,D_c}`$.

(c) *Decimation.* In $`F_1`$ the spins in $`H_c`$, $`c\in\mathcal C_B`$, interact only inside $`D_c`$. Summing over them gives $`\prod_cW_G(s|_{\partial D_c})=\prod_cW_K(s|_{\partial D_c})\exp(\sum_c\rho(s|_{\partial D_c}))`$ with $`\rho=\log W_G-\log W_K`$. So $`Z^{ab}(F_1)=Z^{ab}(F_2+M_2)`$ with $`F_2`$ the pair ferromagnet with coupling $`K`$ in $`\Omega`$ and $`\beta`$ elsewhere, and $`M_2=\sum_c\rho(s|_{\partial D_c})`$. $`M_2`$ is even, and supermodular by (H2). Lemma 2.1 gives $`R(F_1)\le R(F_2)`$. The three steps for the means are the same, with the second parts of Lemmas 2.1 and 2.2. $`\square`$

**Proposition 4.4 (supercriticality).** *Let $`K`$ be the periodic coupling above. Consider the Ising model with couplings $`K`$ on the torus $`\mathbb Z^2/\mathcal L`$ (18 sites, 36 bonds), and let $`Z^{(z,w)}`$, $`z,w\in\{0,1\}`$, be its partition function when the sign of the coupling is changed on the bonds that cross a cycle in the first direction (if $`z=1`$) and in the second direction (if $`w=1`$). If*

```math
Z^{(0,0)}\gt Z^{(0,1)}+Z^{(1,0)}+Z^{(1,1)},\tag{H3}
```

*then $`K`$ satisfies (EXP), and the plus state of the planar model with couplings $`K`$ has $`\langle s_x\rangle^+\gt 0`$ for all $`x`$.*

*Proof.* Expand in even subgraphs $`\gamma`$ of the torus graph. $`Z^{(z,w)}=C\sum_\gamma(-1)^{zh_1(\gamma)+wh_2(\gamma)}x(\gamma)`$ with $`x_e=\tanh K_e`$ and $`(h_1,h_2)`$ the class of $`\gamma`$ in $`H_1(\mathbb T^2,\mathbb Z_2)`$. So $`Z^{(0,0)}-Z^{(0,1)}-Z^{(1,0)}-Z^{(1,1)}=2C\big(\sum_{[\gamma]\ne0}x(\gamma)-\sum_{[\gamma]=0}x(\gamma)\big)`$, and (H3) says that this bracket is positive. For the couplings $`tK`$, $`t\gt 0`$, the bracket is negative for small $`t`$, because the empty graph has class $`0`$. By Theorem 1.1 of Cimasoni and Duminil-Copin the critical value $`t_c`$ of this family is the only positive zero of the bracket. The bracket is continuous and positive at $`t=1`$, so $`t_c\lt 1`$. Take $`t'`$ with $`t_c\lt t'\lt 1`$. The plus state with couplings $`t'K`$ has positive magnetization (at one site by the definition of $`t_c`$, and then at every site by GKS, since the coupling graph is connected). Theorem 4.4(ii) of the same paper requires positive magnetization for all weights $`y`$ in a neighbourhood of $`x=(\tanh K_e)_e`$. The weights $`y`$ with $`y_e\gt \tanh(t'K_e)`$ for all $`e`$ form such a neighbourhood, because $`\tanh K_e\gt \tanh(t'K_e)`$ and there are finitely many classes of bonds. By GKS the magnetization at such $`y`$ is at least the one at $`t'K`$, so it is positive. So Theorem 4.4(ii) applies and gives (EXP). With $`y=x`$ we also get $`\langle s_x\rangle^+\gt 0`$ for the couplings $`K`$. $`\square`$

For a homogeneous $`K\gt \beta_c(2)`$ (EXP) is the same statement for the square lattice.

## 5. The strip lemma

Fix an $`\mathcal L`$-periodic $`K`$ with (EXP) and constants $`w_0\ge1`$, $`0\lt J_{min}\le J_{max}`$. In this section $`C,c`$ are positive constants that depend on $`K,w_0,J_{min},J_{max}`$ and on the directions $`u,v`$ below, but not on $`a`$, on the level $`q`$ and on the set $`B`$.

Let $`u\in\mathbb R^2\setminus\{0\}`$, $`t=u^\perp/|u|`$, and let $`\ell`$ be a linear functional with $`\ell\le m_K`$ on $`\mathbb R^2`$ and $`\ell(t)\gt 0`$. Let $`v`$ be the unit vector in $`\ker\ell`$ with $`u\cdot v\gt 0`$. It exists, because $`t\notin\ker\ell`$ and the vectors orthogonal to $`u`$ are the multiples of $`t`$. Every point is $`\alpha t+\gamma v`$ with unique coordinates $`(\alpha,\gamma)`$. Put $`A_q=\{x:u\cdot x\lt q\}`$. Since $`u\cdot t=0`$, the line $`u\cdot x=q`$ is $`\gamma=\gamma_q:=q/(u\cdot v)`$.

*The base.* Let $`\mathcal K\subset\mathbb R^2`$ be a bounded open convex set and $`B=\mathcal K\cap\mathbb Z^2`$. We say that $`B`$ is *an $`a`$-strip at level* $`q`$ if

```math
\mathcal K\cap\{|\gamma-\gamma_q|\lt 2a^3\}=\{0\lt \alpha\lt a,\ |\gamma-\gamma_q|\lt 2a^3\}.
```

So near the line $`\gamma=\gamma_q`$ the set $`\mathcal K`$ is a strip with sides parallel to $`v`$, and the line crosses it along a segment of length $`a`$. The first example is the parallelogram $`B(a,b)=\{x\in\mathbb Z^2:0\lt \alpha(x)\lt a,\ |\gamma(x)|\lt b\}`$, which is an $`a`$-strip at level $`q`$ if $`|\gamma_q|\le b-2a^3`$. The second example, a rectangle crossed by a tilted line, is used for the step.

**Lemma 5.1.** *Let $`B`$ be finite and let $`J`$ be couplings on $`E_B`$ with values in $`[J_{min},J_{max}]`$ and with $`J_e=K_e`$ on all bonds at distance at least $`w_0`$ from $`B^c`$. Let $`R_J(A_q)`$ be the planar ratio with ring spins $`-`$ on $`A_q`$. For every $`\delta\gt 0`$ there is $`a_0`$ such that for all $`a\ge a_0`$, all $`q`$ and all $`B`$ that are $`a`$-strips at level $`q`$,*

```math
R_J(A_q)\le e^{-(1-\delta)\,a\,\ell(t)}.
```

*Proof.* **S1, duality.** Let $`\eta=-1`$ on $`\{u\cdot x\lt q\}`$ and $`\eta=+1`$ on the other sites of $`\mathbb Z^2`$. The numerator of $`R_J`$ is a sum over configurations $`s`$ on $`\mathbb Z^2`$ with $`s=\eta`$ off $`B`$. The dual bonds that separate unequal spins of any configuration on $`\mathbb Z^2`$ have even degree at every dual vertex, and since $`\mathbb Z^2`$ is simply connected every such even set of dual bonds comes from a configuration that is unique up to a global flip. Let $`\Gamma`$ be this set for $`\eta`$ and let $`E_B^*`$ be the dual bonds of $`E_B`$. The complement of $`B`$ in $`\mathbb Z^2`$ is connected by nearest-neighbour steps, because $`B`$ is the intersection of $`\mathbb Z^2`$ with a convex set: from a point outside one can walk to infinity inside a half plane that misses the convex set. So the configurations $`s`$ correspond one to one to the sets $`\gamma\subset E^*_B`$ for which $`\gamma\cup(\Gamma\setminus E_B^*)`$ is even, that is, for which the set of vertices of odd degree of $`\gamma`$ is

```math
F=\{f:\Gamma\cap E_B^*\text{ has odd degree at }f\}.
```

The weight of $`s`$ is a constant times $`\prod_{e^*\in\gamma}e^{-2J_e}`$, and $`e^{-2J_e}=\tanh J_e^*`$. For ring spins all $`+`$ the same holds with $`F=\emptyset`$. The high-temperature expansion of the Ising model with couplings $`J^*`$ on the graph $`\mathcal G`$ with edge set $`E_B^*`$ gives

```math
R_J(A_q)=\Big\langle\prod_{f\in F}s_f\Big\rangle_{\mathcal G}.
```

The dual couplings lie in a compact subset of $`(0,\infty)`$. They equal $`K_e^*`$ except on dual bonds within distance $`C`$ of the boundary of $`\mathcal K`$.

**S2, the set $`F`$.** A dual vertex in $`F`$ is an end of a bond of $`\Gamma\cap E_B^*`$ and of a bond of $`\Gamma\setminus E_B^*`$. So it lies within distance $`C`$ of the boundary of $`\mathcal K`$ and within distance 2 of the line $`\gamma=\gamma_q`$. For large $`a`$ this means that $`F=F_L\cup F_R`$ with $`F_L`$ within distance $`C`$ of the point $`(\alpha,\gamma)=(0,\gamma_q)`$ and $`F_R`$ within distance $`C`$ of $`(a,\gamma_q)`$. So $`|F|\le C`$. Moreover $`|F_L|`$ is odd: the sum over the dual vertices with $`\alpha\lt a/2`$ of the degrees in $`\Gamma\cap E_B^*`$ has the parity of the number of bonds of $`\Gamma\cap E_B^*`$ that cross the line $`\alpha=a/2`$ (shift this line slightly so that it meets no dual vertex). Near $`\gamma=\gamma_q`$ all dual bonds that cross this line belong to $`E_B^*`$. Follow this line in the direction $`v`$. It runs through the unit cells of successive sites, and each crossing with a bond of $`\Gamma`$ is a change of $`\eta`$. It starts at $`\eta=-1`$ and ends at $`\eta=+1`$, so the number of crossings is odd.

By the random-cluster representation and because $`|F_L|`$ is odd, $`R_J(A_q)`$ is at most the probability that some cluster contains points of both $`F_L`$ and $`F_R`$. So

```math
R_J(A_q)\le\sum_{x\in F_L,\,y\in F_R}\langle s_xs_y\rangle_{\mathcal G}.\tag{5.1}
```

**S3, decay from a plus boundary.** There are $`C,c`$ such that for every dual vertex $`f`$ and every $`\rho\ge1`$, in the ball $`\{g:|g-f|\lt \rho\}`$ of the infinite dual lattice with couplings $`K^*`$ and plus boundary, $`\langle s_f\rangle^+\le Ce^{-c\rho}`$. By (EXP) there is $`n_0`$ with $`\sum_{z\in\partial S}\langle s_fs_z\rangle_S\le\frac12`$ for the ball $`S`$ of radius $`n_0`$ about any $`f`$. For $`\rho\gt n_0+1`$, (2.1) with $`y`$ the ghost vertex gives $`\langle s_f\rangle^+\le\frac12\max_z\langle s_z\rangle^+`$ over $`z`$ in this ball. Iterate $`\lfloor\rho/(n_0+1)\rfloor`$ times, using that a smaller domain with plus boundary has larger means.

**S4, detours are expensive.** Let $`d=a^3`$ and let $`\mathcal F`$ be the set of vertices of $`\mathcal G`$ with $`|\gamma-\gamma_q|\ge d`$. *Claim:* $`\phi_{\mathcal G}(x\leftrightarrow\mathcal F)\le2e^{-ca^2}`$ for $`x\in F_L`$.
For $`1\le j\le\lfloor d/a\rfloor-1`$ let $`\mathcal B_j`$ be the set of vertices of $`\mathcal G`$ with $`\gamma-\gamma_q\in(ja,(j+1)a)`$. Let $`\lambda_j`$ be the line $`\gamma=\gamma_q+(j+\frac12)a`$, shifted by less than $`\frac1{10}`$ so that it meets no dual vertex. The blocks lie in $`|\gamma-\gamma_q|\le a^3`$, where $`\mathcal K`$ is the strip, and they are at distance at least $`ca^3`$ from the part of the boundary of $`\mathcal K`$ that is not on the lines $`\alpha=0`$ and $`\alpha=a`$. A path of open edges from $`x`$ to $`\mathcal F`$ on the side $`\gamma\gt \gamma_q`$ crosses each $`\lambda_j`$ through some open edge $`e_j`$. Since the path starts outside $`\mathcal B_j`$, one end of $`e_j`$ is joined to $`\partial\mathcal B_j`$ (the vertices of $`\mathcal B_j`$ with a neighbour in $`\mathcal G`$ outside $`\mathcal B_j`$) by open edges inside $`\mathcal B_j`$. Call this event $`X_j`$. It depends only on the edges inside $`\mathcal B_j`$, and given all edges outside, the measure inside is dominated by the measure $`\phi_j^1`$ on $`\mathcal B_j`$ in which $`\partial\mathcal B_j`$ is wired. So $`\phi_{\mathcal G}(\bigcap_jX_j)\le\prod_j\phi_j^1(X_j)`$. It remains to show $`\phi_j^1(X_j^c)\ge c_0\gt 0`$ with $`c_0`$ independent of $`a,j,q,B`$.
Fix $`r\ge1`$. Let $`N_1`$ be the event that all edges of $`\mathcal B_j`$ that cross $`\lambda_j`$ within distance $`r`$ of the lines $`\alpha=0`$ or $`\alpha=a`$ are closed. Let $`N_2`$ be the event that no end $`f`$ of any other edge that crosses $`\lambda_j`$ is joined inside $`\mathcal B_j`$ to $`\partial\mathcal B_j`$ or to an end of an edge whose coupling is not $`K_e^*`$. If $`N_1\cap N_2`$ occurs then $`X_j`$ does not. Both events are decreasing. $`N_1`$ concerns at most $`Cr`$ edges, so $`\phi_j^1(N_1)\ge e^{-Cr}`$. For an end $`f`$ of an edge of the second kind let $`\rho\gt r`$ be its distance to the two lines $`\alpha=0`$, $`\alpha=a`$. If $`r`$ is large, the ball of radius $`c\rho`$ about $`f`$ lies in $`\mathcal B_j`$, contains no point of $`\partial\mathcal B_j`$ and only edges with coupling $`K_e^*`$. By S3 the probability that $`f`$ is joined to the boundary of this ball is at most $`Ce^{-c\rho}`$. The number of such $`f`$ with $`\rho\in[i,i+1)`$ is at most $`C`$. So $`\phi_j^1(N_2)\ge1-C\sum_{i\ge r}e^{-ci}\ge\frac12`$ for a suitable fixed $`r`$. By positive association $`\phi_j^1(X_j^c)\ge\frac12e^{-Cr}=:c_0`$. Hence the probability is at most $`(1-c_0)^{\lfloor d/a\rfloor-1}`$, and the same holds on the side $`\gamma\lt \gamma_q`$. This proves the claim.

**S5, cutting off the collars.** Let $`\mathcal G_{mid}`$ be the subgraph of $`\mathcal G`$ induced by the vertices with $`|\gamma-\gamma_q|\lt d`$. Explore the clusters of $`\mathcal F`$. If $`x\not\leftrightarrow\mathcal F`$, the edges not explored form a graph contained in $`\mathcal G_{mid}`$ that contains $`x`$ and has free boundary condition. So

```math
\langle s_xs_y\rangle_{\mathcal G}=\phi_{\mathcal G}(x\leftrightarrow y)\le\phi_{\mathcal G}(x\leftrightarrow\mathcal F)+\langle s_xs_y\rangle_{\mathcal G_{mid}}.
```

Choose $`w_1`$ so large that in $`\mathcal G_{mid}`$ all edges with a coupling different from $`K_e^*`$ and all points of $`F_L,F_R`$ are within distance $`w_1`$ of the lines $`\alpha=0`$ and $`\alpha=a`$. This is possible, because $`\mathcal K`$ is the strip for $`|\gamma-\gamma_q|\lt 2a^3`$. Let $`L`$ and $`R`$ be the sets of vertices of $`\mathcal G_{mid}`$ within distance $`w_1`$ of $`\alpha=0`$ and of $`\alpha=a`$. For large $`a`$ they are disjoint. Apply (2.1) with starting point $`y`$, $`S=\mathcal G_{mid}\setminus L`$, and bound the factor $`\langle s_zs_x\rangle\le1`$. Then apply (2.1) to $`\langle s_zs_y\rangle_S`$ with starting point $`z`$ and the set $`S'=S\setminus R`$, and bound the last factor by one. (If $`z\in R`$, it is adjacent to $`L`$, which is impossible for large $`a`$.) This gives

```math
\langle s_xs_y\rangle_{\mathcal G_{mid}}\le\sum_{z,z'}\langle s_zs_{z'}\rangle_{S'},
```

with $`z\in S'`$ adjacent to $`L`$ and $`z'\in S'`$ adjacent to $`R`$. All couplings in $`S'`$ are $`K_e^*`$. By GKS and (1.1) each term is at most $`C_0e^{-m_K(z'-z)}\le C_0e^{-\ell(z'-z)}`$. Since $`\ell(v)=0`$, $`\ell(z'-z)=(\alpha(z')-\alpha(z))\ell(t)\ge(a-C)\ell(t)`$. There are at most $`Cd^2`$ pairs. With (5.1),

```math
R_J(A_q)\le C\big(e^{-ca^2}+a^6e^{-(a-C)\ell(t)}\big),
```

which is at most $`e^{-(1-\delta)a\ell(t)}`$ for all large $`a`$. $`\square`$

*Remark.* The collar near the boundary of $`B`$ may have any positive couplings, also couplings below $`\beta_c(2)`$. Its width enters only the constants. In the finite-volume statement of Theorem A(1) the weaker bonds near the ring are kept, because there the patch bound with $`K(\beta)`$ fails: a pinned ring in the layers next to the midplane lowers the second difference.

## 6. Independence of the shape

For a finite $`B`$ let $`F_N(B,h)=-\log(Z_h/Z_+)`$ in $`\Lambda_N(B)`$. $`C_u`$ denotes constants that depend only on $`u,\beta`$.

**Lemma 6.1.** *(a) $`F_N(B,h)\ge0`$ is nonincreasing in $`N`$ for $`N\gt 1+\max|h|`$. Let $`F(B,h)`$ be its limit. (b) Let $`B_1,\dots,B_M\subset B`$ be disjoint with no bond of $`\mathbb Z^2`$ between different $`B_i`$, and $`P=B\setminus\bigcup B_i`$. Then $`F(B,h_n)\le\sum_iF(B_i,h_n)+C_u|P|`$. (c) For $`y\in\mathbb Z^2`$, $`|F(B+y,h_n)-F(B,h_n)|\le C_u|\text{ring of }B|`$.*

*Proof.* Let $`\Lambda`$ be a box and $`Q\subset\Lambda`$. For a boundary condition $`\eta`$ and an extension of $`\eta`$ to $`Q`$, add the field $`t\eta_i`$ at $`i\in Q`$ in $`Z_\eta`$ and $`t`$ in $`Z_+`$. The derivative of $`\log(Z_\eta/Z_+)`$ in $`t`$ is $`\sum_Q(\eta_i\langle\sigma_i\rangle_\eta-\langle\sigma_i\rangle_+)\le0`$ by GKS. So the ratio decreases to the ratio with $`Q`$ pinned to $`\eta`$ and to $`+`$.
(a) Pin the layers $`z=N`$ and $`z=-N-1`$ of $`\Lambda_{N+1}`$ to $`\eta`$, where $`\eta=+`$ in the top layer and $`\eta=-`$ in the bottom layer for the numerator. All sites outside $`\Lambda_N`$ with $`z\ge N`$ are then $`+`$ and all those with $`z\le-N-1`$ are $`-`$, because $`N\gt \max|h|`$. So every bond between two pinned or boundary spins joins equal spins, in the numerator and in the denominator, and these bonds give the same factor in both. What remains is $`Z_h/Z_+`$ for $`\Lambda_N`$. Hence $`Z_h/Z_+`$ in $`\Lambda_{N+1}`$ is at least its value in $`\Lambda_N`$, and $`F_{N+1}\le F_N`$. $`F_N\ge0`$ by GKS. The same argument works for boxes $`B\times\{-N_1,\dots,N_2-1\}`$ and for $`N_1`$ and $`N_2`$ separately.
(b) Pin $`P\times\{-N,\dots,N-1\}`$ to the sign of $`z-h_n(x)`$ (with $`+`$ at $`z\ge h_n(x)`$). The box splits into the boxes over the $`B_i`$, each with the boundary condition of $`h_n`$. In the numerator the bonds between pinned or boundary spins that are frustrated cost $`2\beta`$ each. For each $`x\in P`$ there is one such vertical bond, and for each horizontal bond with an end in $`P`$ there are $`|h_n(x)-h_n(y)|\le|u|+1`$. So $`F_N(B,h_n)\le\sum F_N(B_i,h_n)+C_u|P|`$.
(c) $`h_n(x+y)=h_n(x)-j+\theta`$ with an integer $`j`$ and $`\theta\in\{0,1\}`$. The shift by $`j`$ changes only the position of the box in the vertical direction, which has no influence on the limit $`N\to\infty`$ by the monotonicity in (a) (boxes with $`N_1\ne N_2`$ lie between two symmetric ones). The change by $`\theta`$ flips one boundary spin above each ring site at most. A boundary spin has at most four neighbours in the box, so each flip changes $`\log Z_h`$ by at most $`8\beta`$. $`\square`$

**Lemma 6.2.** *Let $`B_a`$ be the parallelograms $`B(a,a^4)`$ of Section 5, for fixed $`u`$ and $`v`$, or the squares of side $`a`$. For every $`n`$ with $`n_3\gt 0`$, $`F(B_a,h_n)/|B_a|\to\tau(n)/n_3`$ as $`a\to\infty`$.*

*Proof.* For squares (and for rectangles) this is the definition of $`\tau`$. Let $`Q_\ell`$ be the square of side $`\ell`$. Tile $`B_a`$ by translates of $`Q_\ell`$ separated by lines of width one, as far as they fit in $`B_a`$. By Lemma 6.1(b),(c), $`F(B_a,h_n)\le(|B_a|/\ell^2)(F(Q_\ell,h_n)+C_u\ell)+C_u\ell\cdot(\text{perimeter of }B_a)`$. Divide by $`|B_a|`$, let $`a\to\infty`$ and then $`\ell\to\infty`$. This gives $`\limsup F(B_a,h_n)/|B_a|\le\tau(n)/n_3`$.
For the other direction enlarge the real parallelogram of $`B_a`$ by $`3`$ on each side. Translates of the larger one tile the plane by real vectors $`y_i`$. Choose $`x_i\in\mathbb Z^2`$ with $`|x_i-y_i|\le1`$. The sets $`B_a+x_i`$ lie in the tiles, are not joined by bonds, and leave uncovered at most $`C`$ times the perimeter in each tile. Apply Lemma 6.1 to a large square $`Q`$ with the tiles that lie in $`Q`$ and let the side of $`Q`$ go to infinity with $`a`$ fixed. This gives $`\tau(n)/n_3\le(F(B_a,h_n)+C_u\cdot\text{perimeter})/|B_a|`$. The perimeter divided by $`|B_a|`$ tends to zero. $`\square`$

## 7. Proof of the theorems

Let $`\beta`$ be such that one of the following holds.

(A) $`K(\beta)\gt \beta_c(2)`$. Then $`K`$ is the homogeneous coupling $`K(\beta)`$. By Proposition 4.2 the slab ratio is at most $`R_J`$ with $`J_e=K(\beta)`$ on all bonds at distance at least 4 from $`B^c`$ and $`J_e\in\{\beta,K(\beta)\}`$ otherwise.

(B) The hypotheses of Propositions 4.3 and 4.4 hold for some $`\beta_a\le\beta`$. Then $`K`$ is the periodic coupling.

Case (A) covers all $`\beta\ge0.4384`$, and case (B) covers $`0.4366\le\beta\le0.4408`$. In both cases (EXP) holds and Lemma 5.1 applies to $`R^{slab}_B(A)\le R_J(A)`$.

**Cusp.** Let $`n_3\gt 0`$ and $`n'\ne0`$, $`u=n'/n_3`$, $`t=u^\perp/|u|`$. By convexity of $`m_K`$ there is a linear $`\ell\le m_K`$ with $`\ell(t)=m_K(t)`$. Let $`B=B(a,a^4)`$ be the parallelogram of Section 5. For $`k\ge1`$, $`\{h_n\ge k\}=\{-u\cdot x\gt k-1\}=\{u\cdot x\lt -(k-1)\}`$, which is $`A_q`$ with $`q=-(k-1)`$. For $`k\le0`$, $`\{h_n\le k-1\}=\{u\cdot x\ge-(k-1)\}`$ is the complement of $`A_q`$ with the same formula for $`q`$. A global spin flip gives $`R_J(A)=R_J(A^c)`$. So Lemma 5.1 applies in both cases, whenever $`|\gamma_q|\le a^4-2a^3`$. The number of integers $`k`$ with $`|k-1|\le(u\cdot v)(a^4-2a^3)`$ is at least $`2(u\cdot v)(a^4-2a^3)-1`$. The other factors are at most one, by GKS. So by Lemmas 3.1, 3.2 and 5.1

```math
-\log\frac{Z_{h_n}}{Z_0}\ge(1-\delta)\,a\,m_K(t)\,\big(2(u\cdot v)(a^4-2a^3)-1\big)
```

for $`a\ge a_0(\delta)`$ and all $`N`$. The parallelogram has area $`2a\cdot a^4|t\times v|=2a^5(u\cdot v)/|u|`$, and $`|B|`$ is this number up to $`C a^4`$. Divide by $`|B|`$ and use Lemma 6.2 for $`n`$ and for $`e_3`$ (where $`h\equiv0`$). Then

```math
\frac{\tau(n)}{n_3}-\tau(e_3)=\lim_{a}\frac1{|B|}\lim_N\Big(-\log\frac{Z_{h_n}}{Z_0}\Big)\ge|u|\,m_K(t)=m_K(u^\perp)=\frac{\tau_K(n')}{n_3}.
```

This is (2) for $`n_3\gt 0`$, $`n'\neq0`$. With $`n=(\sin\theta\,m,\cos\theta)`$ it reads $`\tau(n)-\tau(e_3)\ge\sin\theta\,\tau_K(m)-(1-\cos\theta)\tau(e_3)`$. Dividing by $`\theta`$ gives the statement on the derivative, which exists by convexity. The case $`n'=0`$ is trivial, $`n_3\lt 0`$ follows from $`\tau(-n)=\tau(n)`$ and $`\tau_K(-p)=\tau_K(p)`$, and $`n_3=0`$ from the continuity of $`\tau`$ and $`\tau_K`$.

**Step.** Take $`B=\{1,\dots,L_1\}\times\{-L_2,\dots,L_2\}`$ (or its image under a permutation of the axes), and $`m=(m_1,m_2)`$ with $`m_2\ne0`$. The step crosses $`B`$ along a segment of length $`L_1/|m_2|`$ up to a constant. The reference $`Z_0`$ and $`Z^{step}`$ differ in the plane $`z=0`$ only, so $`Z^{step}/Z_0\le R^{slab}_B(A)`$ by Lemma 3.2 with $`k=1`$. $`K`$ is invariant under reflections in the axes through a diamond centre, so $`m_K(x_1,x_2)=m_K(x_1,-x_2)`$, and by convexity $`m_K(x)\ge|x_1|m_K(e_1)`$. So the functional $`\ell(x)=\pm x_1m_K(e_1)`$ satisfies $`\ell\le m_K`$ and has the kernel $`\mathbb Re_2`$. Take $`u=m`$ and $`t=m^\perp`$ in Section 5, with the sign in $`\ell`$ such that $`\ell(t)\gt 0`$. Then $`v=\pm e_2`$. Let $`\mathcal K=(0,L_1+1)\times(-L_2-\frac12,L_2+\frac12)`$ and $`a=(L_1+1)/|m_2|`$. The strip $`\{0\lt \alpha\lt a\}`$ is $`\{0\lt x_1\lt L_1+1\}`$ after a shift of the origin of $`\alpha`$. So $`B`$ is an $`a`$-strip at level $`0`$ if $`L_2\ge C_mL_1^3`$, with $`C_m`$ depending on $`m`$. Here $`a\,\ell(t)=(L_1+1)m_K(e_1)`$. So $`-\log(Z^{step}/Z_0)\ge(1-\delta)L_1m_K(e_1)`$ for all large $`L_1`$, all $`L_2\ge C_mL_1^3`$ and all $`N\ge3`$, and

```math
\tau^{step}(m)\ge|m_2|\,m_K(e_1)=|m_2|\,\tau_K(e_2)\gt 0.
```

For $`m=e_2`$, and by symmetry for $`m=e_1`$, this is $`\tau^{step}\ge\tau_K(e_1)`$. For $`m_2=0`$ exchange the axes. In case (A) $`\tau_K(e_1)=2K+\log\tanh K`$, which is increasing in $`K`$ and zero at $`\beta_c(2)`$.

**Facet.** Let $`w\in\mathcal W_K`$ and $`x=(w,\tau(e_3))`$. For every unit vector $`n`$, $`x\cdot n=w\cdot n'+\tau(e_3)n_3\le\tau_K(n')+|n_3|\tau(e_3)\le\tau(n)`$ by (2). So $`x\in\mathcal W`$, and $`x`$ lies on the supporting plane $`x_3=\tau(e_3)`$. Since $`m_K(v)\ge c|v|`$, $`\mathcal W_K`$ contains a disc of radius $`c`$. So the facet is two-dimensional. In case (A) the point $`w=(\tau_K(e_1),0)`$ belongs to $`\mathcal W_K`$, because $`\tau_K(p)\ge|p_1|\tau_K(e_1)`$. So the half-width of the facet along the axes is at least $`2K+\log\tanh K`$. This length, and every number for it, is in the units of $`\mathcal W=\{x:x\cdot n\le\tau(n)\ \forall n\}`$ with the reduced tension $`\tau`$ (which contains $`\beta`$). In these units the facet lies in the plane $`x_3=\tau(e_3)`$. For the tension without the factor $`\beta`$ all lengths are divided by $`\beta`$.

This proves Theorem A(2), (3), (4), given (5), and Theorem B, given the certificates of Section 8.

## 8. Certified numbers

All finite inequalities are checked by `verify.py`.

### 8.1 Second differences of $`M_P`$

Let $`P`$ be a $`W\times L`$ box with plus ring, $`x,y\in P`$, and let the fields at the other sites be $`0`$ or $`2\beta`$. By the formula in Lemma 4.1, $`D_{xy}\log Z_P=C_1-C_2`$ with $`C_1=\log Z(2\beta,2\beta)+\log Z(0,0)`$ and $`C_2=\log Z(2\beta,0)+\log Z(0,2\beta)`$, where the arguments are the fields at $`x`$ and $`y`$. In each of the four partition functions the exponent is $`\beta`$ times an integer. So $`C_1`$ and $`C_2`$ are convex functions of $`\beta`$. The program divides each weight by its value for all spins plus. This changes $`C_1`$ and $`C_2`$ by the same linear function of $`\beta`$, so convexity and the difference are not affected. All weights are then powers $`q^k`$, $`k\ge0`$, of $`q=e^{-2\beta}`$.

*A whole interval of $`\beta`$.* Let $`\beta\in[\beta_a,\beta_b]`$ and $`e\gt 0`$. By convexity $`C_1(\beta)\ge C_1(\beta_a)+(\beta-\beta_a)\frac{C_1(\beta_a)-C_1(\beta_a-e)}e`$ and $`C_1(\beta)\ge C_1(\beta_b)-(\beta_b-\beta)\frac{C_1(\beta_b+e)-C_1(\beta_b)}e`$, and $`C_2(\beta)`$ is at most the chord between $`\beta_a`$ and $`\beta_b`$. Use the first line on the left half of the interval and the second on the right half. The differences are linear in $`\beta`$ on each half, so their minimum is attained at one of the points $`\beta_a`$, the midpoint (two values) and $`\beta_b`$. With $`r=(\beta_b-\beta_a)/(2e)`$ this gives the four numbers in the function `dlow`.

*Rounding.* Let $`u=2^{-53}`$. The transfer method uses only additions and multiplications of positive numbers. A single configuration meets at most 4 operations per site (one addition, one factor for the vertical bond, one for the field, one for the horizontal bond), at most 72 sites, and at most 260 operations in the final scalar product. That is less than 560 factors $`1+\delta`$, $`|\delta|\le u`$. The number $`q`$ is the double nearest to $`e^{-2\beta}`$, so it has relative error at most $`u`$. A configuration contains $`q`$ at most $`305`$ times (at most 127 inner bonds, 34 bonds to the ring, and the field exponent 2 at 72 sites), and the table of powers adds at most $`178`$ multiplications. So the relative error of each partition function is below $`(1+u)^{1100}-1\lt 1.3\cdot10^{-13}`$. The program uses $`E_Z=4\cdot10^{-13}`$. The logarithm is computed by the program itself from $`x=2^em`$, $`m\in[1/\sqrt2,\sqrt2]`$, and $`\log m=2\operatorname{artanh}\frac{m-1}{m+1}`$ with 13 terms. The truncation error is below $`10^{-21}`$, and for $`|e|\le200`$ (the program checks this) the rounding error is below $`5\cdot10^{-14}`$. The program uses $`E_L=10^{-13}`$. Each $`C_i`$ has error at most $`2E_Z+E_L+u`$, plus the rounding of the final formula, and it enters `dlow` with total weight at most $`2+2r`$. The program subtracts $`(4+4r)(2E_Z+E_L+10^{-13})`$, which covers all of this.

### 8.2 The patch constant (Theorem A(5))

For $`P`$ the $`4\times4`$ square and all $`2^{14}`$ patterns the program bounds $`\varepsilon(\beta)`$ from below on $`[\beta_a,\beta_b]`$ by 8.1 and checks $`\beta_a+\varepsilon\gt \beta_c(2)`$. 9 intervals cover $`[0.4384,\beta_c(2)]`$. For $`\beta\gt \beta_c(2)`$ we have $`K(\beta)\ge\beta\gt \beta_c(2)`$. $`\square`$ The certified values are

```math
K(0.4384)\ge0.4407428,\quad2K+\log\tanh K\ge0.000224\text{ there},\qquad K(\beta_c(2))\ge0.4429715,\quad2K+\log\tanh K\ge0.00912\text{ there}.
```

### 8.3 Hypothesis (H1)

The file `certificate.json` gives 7 intervals $`[\beta_a,\beta_b]`$ that cover $`[0.4366,0.4408]`$. The families, the weights and the couplings are those of issue 8404. The checks below are new and do not use the search trees published there. For each interval the file gives a family $`\mathcal Q`$ (one representative for each class under the eight symmetries and translations) with weights $`c_Q\in2^{-32}\mathbb N`$, and six numbers $`K\in10^{-8}\mathbb N`$, one for each class of bonds of a diamond. For $`Q=\{x,y\}\cup T`$ with $`T\ne\emptyset`$ one has $`D_{xy}\phi_Q=1_{\{s=+\text{ on }T\}}+1_{\{s=-\text{ on }T\}}`$, and $`D_{xy}\phi_{\{x,y\}}=2`$. The displacements $`y-x`$ are, up to symmetry, among the nine vectors $`(i,j)`$ with $`0\le i\le j\le3`$. For each displacement that occurs, a box $`P`$ is given that extends at most $`4`$ beyond the rectangle of $`x,y`$.

*Branch and bound.* A node is a pair $`(S_+,S_-)`$ of disjoint sets of sites that carry $`+`$ and $`-`$. The other sites are free. By Lemma 4.1, $`D_{xy}M_P\ge D(S_-)+D(S_+)`$ for every pattern of the node, where $`D(S)`$ is the second difference of $`\log Z_P`$ with field $`0`$ on $`S`$ and $`2\beta`$ on the other sites. For the hyperedge side the program bounds the maximum over the patterns of the node. A term $`T`$ that meets both $`S_+`$ and $`S_-`$ contributes $`0`$. A term contained in $`S_+`$ or in $`S_-`$, or that meets neither, contributes at most $`c_Q`$. A term that meets only $`S_+`$ and has a free site contributes only if this site is $`+`$. The program assigns each such term to one of its free sites $`z`$, and the same for $`S_-`$. The sum over the terms assigned to $`z`$ is at most the larger of the two sums for $`z=+`$ and $`z=-`$. A node is closed if the lower bound exceeds the upper bound by $`10^{-9}`$, or if the upper bound is zero (then $`D_{xy}M_P\ge0`$ is enough). Otherwise a free site is set to $`+`$ and to $`-`$. By the global flip one site is $`+`$ at the root. The hyperedge side is a sum of multiples of $`2^{-32}`$ below $`2^{10}`$, which is exact in double precision. All nodes are closed. The result holds for all $`\beta\in[\beta_a,\beta_b]`$.

### 8.4 Hypotheses (H2) and (H3)

$`\log W_G`$ and $`\log W_K`$ are computed for the $`298`$ classes of boundary patterns of the diamond under its symmetries and the global flip, and all $`66\cdot2^{10}=67584`$ second differences of $`\log W_G-\log W_K`$ are formed. The weights of $`\phi_S`$ in the exponent of $`W_G`$ are sums of integers times $`2^{-49}`$ and are summed exactly. If $`n`$ is the number of terms and $`\Sigma`$ the sum of the absolute values of the weights, the error of an exponent is at most $`4(n+40)u\Sigma`$. The exponential is computed by reduction modulo $`\log2`$ and 16 Taylor terms, with relative error below $`10^{-14}`$. The sum has $`2^{13}`$ positive terms. The program adds these errors and subtracts four times the sum for $`W_G`$ and $`W_K`$ from each second difference. For the last interval $`\mathcal Q`$ consists of the nearest-neighbour pairs with weight $`c`$. There no decimation is needed: $`c\,\phi_{\{x,y\}}=\frac c2(\sigma_x\sigma_y+1)`$, and $`K\le\beta_a+\frac c2`$ is checked with integers. So $`\log W_G-\log W_K`$ is a sum of terms $`(\beta_a+\frac c2-K)\sigma_x\sigma_y`$ before the summation, and (b) and Lemma 2.2 give the conclusion of Proposition 4.3 directly.

(H3) is a sum over $`2^{18}`$ configurations for each of the four sign choices. The relative error of each is below $`10^{-11}+10^{-14}+2^{18}u\lt 10^{-10}`$.

For $`\beta\ge0.4384`$, in particular for $`\beta\ge0.4408`$, Theorem B also follows from Theorem A with the homogeneous coupling $`K(\beta)`$. So the intervals above $`0.4384`$ are not needed. They are kept as a second proof.

### 8.5 Results of the checks

| Claim | Result of `verify.py` |
|---|---|
| Theorem A(5) | 9 intervals cover $`[0.4384,\beta_c(2)]`$ |
| (H1) | all nodes closed on $`[0.4366,0.4408]`$, 7 intervals, 1460509 nodes, slack above $`10^{-9}`$ after subtraction of the rounding allowance |
| (H2) | every second difference is at least $`4.86\cdot10^{-7}`$ on the first six intervals, and the last interval is checked directly |
| (H3) | $`(Z^{(0,0)}-Z^{(0,1)}-Z^{(1,0)}-Z^{(1,1)})/Z^{(0,0)}\ge1.69\cdot10^{-4}`$ on every interval |
| Theorem A(1), test only | 36 small boxes, largest ratio of the two sides below $`0.9982`$ |

Three wrong inputs are rejected: all weights $`c_Q`$ times $`1.05`$, the couplings $`K`$ times $`1.01`$ in (H2), and the couplings times $`0.99`$ in (H3). The patch bound also fails to cover an interval that starts at $`0.4383`$.

## 9. What stays open

- PC-646 lists a Lean statement as its check. The Lean package was not accessed, and no Lean verdict is claimed. The proof is a written one, with the finite checks of Section 8.
- Existence of a rough phase. Nothing here shows that the interface is rough at some $`\beta\gt \beta_c(3)`$, and nothing shows that a sharp $`\beta_R`$ exists. Block C1 of PC-646 asks for this, and it stays open.
- The thresholds $`0.4384`$ and $`0.4366`$ are limits of the certificates. Monte Carlo work places the roughening point near $`0.4075`$ (hep-lat/9601011, abstract), far below them.
- For $`\beta\lt 0.4384`$ the lower bound $`\tau_K`$ is positive but no number is given for it.
- We do not prove that a positive step free energy implies rigidity, or the converse.
- For a tilted step in an axis-parallel rectangle the bound is $`|m_2|\,\tau_K(e_2)`$ (or its mirror image), not $`\tau_K(m)`$. The full $`\tau_K(m)`$ is proved for the one-sided derivative of $`\tau`$ at $`e_3`$, which determines the facet.

## References

Opened for this work:

1. S. Miracle-Sole, *Surface tension, step free energy and facets in the equilibrium crystal*, mp_arc 94-326 (1994). Equations (16) to (18), Theorems 2, 3 and 4, and the consequence $`\tau^{step}\gt 0`$ for $`\beta\gt \beta_c(2)`$.
2. S. Miracle-Sole, *Statistical mechanics of interfaces*, arXiv:1206.4230. Question 1, the definition (22), (23) of the step free energy, the criterion for a facet, and the statement $`\beta_R\le\beta_c(2)`$.
3. D. Cimasoni and H. Duminil-Copin, *The critical temperature for the Ising model on planar doubly periodic graphs*, arXiv:1209.0951. Theorems 1.1 and 4.4.
4. Public issue 8404 of the Physics Commons (PC-646, block C1) with its certificate file. The hyperedge reduction, the diamond decimation, and the weights of the intervals from $`0.4366`$ on.
5. Public issues 4695 and 9108 (PC-646, block C1). Earlier thresholds for the magnetization.
6. B. A. Berg, U. Hansmann and T. Neuhaus, *Recent results of multimagnetical simulations of the Ising model*, arXiv:hep-lat/9207007. It states Onsager's formula for the axis tension, used for printed numbers only.
7. M. Hasenbusch, S. Meyer and M. Puetz, *The roughening transition of the 3D Ising interface: a Monte Carlo study*, arXiv:hep-lat/9601011 (abstract). The numerical roughening point.

Not opened, known through items 1 and 2: J. Bricmont, A. El Mellouki and J. Froehlich, J. Stat. Phys. 42, 743 (1986), for the step and the facet when $`\beta\gt \beta_c(2)`$, and H. van Beijeren, Commun. Math. Phys. 40, 1 (1975), for the magnetization.

Classical facts used under their usual names, with the originals not opened: the inequalities of Griffiths, Kelly and Sherman, of Fortuin, Kasteleyn and Ginibre, of Ahlswede and Daykin, of Griffiths, Hurst and Sherman, of Holley, and of Simon and Lieb (a proof of the last one is given in Section 2 from the switching lemma of Griffiths, Hurst, Sherman and Aizenman), basic properties of the random-cluster measure, and Kramers-Wannier duality.
