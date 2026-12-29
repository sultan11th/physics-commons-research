# Covariance decay for layered SU(N) lattice Yang-Mills with interlayer coupling up to $`1/(400\sqrt N)`$

PC-141, block YM-B16.

## 0. Statements

**Model.** $`N\ge 2`$, $`G=SU(N)`$ with Haar probability measure. $`\Lambda\subset\mathbb Z^3`$ is a finite rectangular box with free boundary. The law of the link variables is

```math
d\mu_\Lambda=Z^{-1}\exp\Big(N\sum_{p\subset\Lambda}\beta_p\,\mathrm{Re\,Tr}\,U_p\Big)\prod dU_e .
```

Plaquettes parallel to the 12 plane are called horizontal. The 13 and 23 plaquettes are called vertical. Links in direction 3 are called vertical and all others horizontal. The couplings $`\beta_p`$ are real, of any sign, and may depend on the plaquette. $`W_p=\mathrm{Tr}\,U_p`$ and $`\mathrm{Cov}(F,G)=\mu(FG)-\mu(F)\mu(G)`$. $`d(p,q)`$ is the least $`\ell^1`$ distance between a vertex of $`p`$ and a vertex of $`q`$.

**Theorem 1.** Let $`|\beta_p|\le \dfrac{1}{400\sqrt N}`$ for all vertical $`p`$, and let the horizontal couplings be arbitrary finite real numbers. Then for all plaquettes $`p,q`$ of $`\Lambda`$

```math
|\mathrm{Cov}(W_p,W_q)|\le 4N^2\,2^{-d(p,q)/2}.
```

If exactly one of $`p,q`$ is vertical, $`4N^2`$ may be replaced by $`N^2`$. If both are vertical, it may be replaced by $`0.07N^2+4.2`$. The same bounds hold with one trace conjugated, and with both traces replaced by real parts. Nothing depends on the box or on the horizontal couplings.

Since $`N^{3/2}/400\ge 0.00707`$ for $`N\ge2`$, this contains the statement of the block with $`b_*=0.00707`$ and $`C=4`$.

**Theorem 2 (infinite volume, secondary, proved in outline).** Let the vertical couplings be as in Theorem 1 and let the horizontal couplings be bounded on $`\mathbb Z^3`$. Then the free-boundary measures $`\mu_\Lambda`$ converge weakly on local functions as $`\Lambda\uparrow\mathbb Z^3`$ along boxes. The limit does not depend on the sequence of boxes and satisfies the bounds of Theorem 1.

**Theorem 3 (every dimension, one strong plane, secondary, proved in outline, constants not explicit).** For every $`n\ge3`$ there are $`c_n\gt 0`$ and $`C_n\lt \infty`$ with the following property. Let $`\Lambda\subset\mathbb Z^n`$ be a free box, let the couplings of the plaquettes parallel to the 12 plane be arbitrary real numbers, and let $`|\beta_p|\le c_n/\sqrt N`$ for all other plaquettes. Then $`|\mathrm{Cov}(W_p,W_q)|\le C_nN^2\,2^{-d(p,q)/2}`$ for all $`N\ge2`$.

**Not claimed.** Uniqueness among all DLR measures in this window, several strong plane families, explicit constants for $`n\ge4`$, a window $`|\beta_p|\le c`$ independent of $`N`$, or optimality of the power $`N^{-1/2}`$.

**What is numerical.** Sections 1 to 6 reduce Theorem 1 to finitely many inequalities between explicit numbers. `verify.py` checks them with integers rounded in the safe direction (claims 1 and 2). Claims 3 and 4 test the algebra of Lemma 2 and the geometry of Lemmas 6 and 7 on examples. Claim 5 is a floating-point consistency check. Claims 3 and 4 are tests, and the general statements rest on the written proofs of the lemmas. Theorems 2 and 3 are secondary. They are proved in outline in Sections 7 and 8 and no claim of the checker covers them.

**Known ingredients.** The replica marks, the integration of layers along a dual tree and the exchange of replicas on a hull are due to Shen (arXiv:2611.39042). The version with hulls formed by links and the isoperimetric idea are in public issue #4786. They are proved again here because the marked objects are different. Lemma 1 is a covariance estimate of a known type (compare Menz, arXiv:1402.5160) and is proved here in full for this model. Averaging over the interlayer links first is also the starting point of Cohen's preprint on the Langevin dynamics for $`SU(2)`$ (Zenodo 25644014). So this is an independent proof of the statement of the block only in part, and it is not an audit of Shen's preprint. New are the conditional treatment of the vertical links for all $`N`$ with constants uniform in $`N`$ (Sections 1 to 3), the localisation of the potential, the marks on blocks represented by rings, and the count.

**Notation.** $`b=\max_{p\ \rm vertical}|\beta_p|`$, $`s=Nb`$, $`h=\tfrac12-4b`$, $`\rho=4b/h`$, $`c_N=N-1/N`$, $`b'=s/c_N=bN^2/(N^2-1)`$, $`\pi_N=2(1-1/N)`$. $`\|\cdot\|`$ is the operator norm, $`|M|=(\mathrm{Tr}\,M^*M)^{1/2}`$, $`\mathrm{tr}=N^{-1}\mathrm{Tr}`$. For a matrix $`M`$ let $`P(M)=\tfrac12(M-M^*)-\tfrac12\mathrm{tr}(M-M^*)`$ be the orthogonal projection onto $`su(N)`$, and $`M^0=M-\mathrm{tr}M`$. All quantities below increase with $`b`$, so we may take $`b=c/\sqrt N`$ with $`c=1/400`$.

**Enlarging the box.** Add plaquettes with coupling zero around $`\Lambda`$. The marginal law of the links of $`\Lambda`$ does not change. So $`\Lambda`$ is regarded as part of a much larger free box $`\Lambda'`$, and all blocks below lie inside $`\Lambda'`$. This removes every special case at the boundary.

## 1. The vertical links given the horizontal ones

Fix all horizontal links $`A`$. The slab between two neighbouring heights $`\tau`$ and $`\tau+1`$ has base graph a box in $`\mathbb Z^2`$. A base vertex $`x`$ carries the vertical link $`V_x`$. A base edge $`e=(x,y)`$ carries the vertical plaquette

```math
U_e=A_eV_yB_e^{-1}V_x^{-1},
```

with $`A_e,B_e`$ the horizontal links below and above $`e`$. Given $`A`$ the slabs are independent. For a finite set $`X`$ of base edges let $`E_X`$ be the expectation with density proportional to $`\exp\sum_{e\in X}s_eX_e`$, where $`X_e=\mathrm{Re\,Tr}\,U_e`$, $`s_e=N\beta_e`$ and $`|s_e|\le s`$. Let $`Z_X(A)`$ be the normalisation.

Use the metric $`\langle S,T\rangle=-\mathrm{Tr}(ST)`$ on $`su(N)`$, extended bi-invariantly. $`\nabla_x`$ and $`\Delta_x`$ act on $`V_x`$, with derivatives $`\partial_T:V\mapsto Ve^{tT}`$. For complex functions, $`|\nabla_xF|^2=\sum_a|\partial_{T_a}F|^2`$ over an orthonormal basis.

**Fact 1.** $`\sum_aT_aMT_a=-\mathrm{Tr}M+M/N`$, in particular $`\sum_aT_a^2=-c_N`$. *Proof.* $`su(N)`$ together with $`iI/\sqrt N`$ is an orthonormal basis of $`u(N)`$, and for $`u(N)`$ the sum is $`-\mathrm{Tr}M`$ (check it on matrix units). Subtracting the term of $`iI/\sqrt N`$ gives the claim. $`\square`$

**Fact 2.** The Ricci curvature is $`N/2`$. *Proof.* For a bi-invariant metric $`\mathrm{Ric}(S,S)=\frac14\sum_a|[S,T_a]|^2`$. By Fact 1, $`\sum_a|[S,T_a]|^2=-\sum_a\mathrm{Tr}([S,T_a]^2)=-2\sum_a\mathrm{Tr}(ST_aST_a)+2\sum_a\mathrm{Tr}(S^2T_a^2)=-\frac2N\mathrm{Tr}S^2-2(N-\frac1N)\mathrm{Tr}S^2=2N|S|^2`$. $`\square`$

**Lemma 1 (covariance).** Let $`\mathrm{Adj}`$ be the adjacency matrix of $`\mathbb Z^2`$ and $`M=N(h\,1-b\,\mathrm{Adj})`$. For smooth complex $`F,H`$ of the vertical links of a slab and every $`X`$,

```math
|\mathrm{Cov}_X(F,H)|\le\sum_{x,z}\sup|\nabla_xF|\,(M^{-1})_{xz}\,\sup|\nabla_zH|,\qquad (M^{-1})_{xz}=\frac1N\sum_{m\ge0}\frac{b^m(\mathrm{Adj}^m)_{xz}}{h^{m+1}} .
```

*Proof.* Let $`S=\sum_{e\in X}s_eX_e`$, $`L=\Delta+\nabla S\cdot\nabla`$ and $`F_t=e^{tL}F`$. The semigroup is reversible for $`E_X`$ and $`F_t\to E_XF`$, so $`\mathrm{Cov}_X(F,H)=\int_0^\infty E_X\sum_z\nabla_zF_t\cdot\nabla_zH\,dt`$. The Hessian of $`X_e`$ has blocks of norm at most one. In one variable the second derivative along $`Ve^{tT}`$ is $`\mathrm{Re\,Tr}(KVT^2)`$, bounded by $`|T|^2`$. In two variables the mixed derivative is of the form $`\mathrm{Re\,Tr}(K_1TK_2T')`$ with unitary $`K_i`$, bounded by $`|T||T'|`$. A base vertex has at most four edges. By the Bochner formula and Fact 2

```math
\tfrac12L|\nabla_xF_t|^2-\mathrm{Re}\langle\nabla_xF_t,\nabla_xLF_t\rangle\ge\big(\tfrac N2-4s\big)|\nabla_xF_t|^2-s\sum_{z\sim x}|\nabla_xF_t||\nabla_zF_t| .
```

Let $`m_x(t)=\sup|\nabla_xF_t|`$. At a maximum point of $`|\nabla_xF_t|^2`$ the first term is at most zero. Hence the upper Dini derivative of $`m_x`$ is at most $`-(Mm)_x`$ wherever $`m_x\gt 0`$. The off-diagonal entries of $`-M`$ are nonnegative, so comparison gives $`m(t)\le e^{-tM}m(0)`$ entrywise. Now integrate over $`t`$. The row sums of $`b\,\mathrm{Adj}/h`$ are $`\rho\lt 1`$, which gives the series. $`\square`$

The same proof with one free vertex $`y`$ and all others frozen gives the bound $`\sup|\nabla_yF|\sup|\nabla_yH|/(Nh)`$.

## 2. The mean of one vertical plaquette

For $`\ell=(x,y)\in X`$ put $`\mathcal U=V_yK`$ with $`K=B_\ell^{-1}V_x^{-1}A_\ell`$. It is conjugate to $`U_\ell`$.

**Lemma 2.** For every finite $`X\ni\ell`$ and all horizontal links, $`|E_X[\mathcal U]|\le4b'\sqrt N`$ and $`|E_X[\mathcal U]^0|\le\delta_3\sqrt N`$, with

```math
\delta_3=48\,\pi_N\,b'^3+b'\Big(12\,b\,b'h_1+\frac{4\,l_2\,b^2}{h}\Big).
```

Here $`h_1=1`$, $`l_2=3`$ for $`N=2`$. For $`N\ge3`$, with $`\xi=\frac{N^2}{2(N^2-4)}`$ and $`g=1+\pi_N`$,

```math
h_1=3\xi+\tfrac12,\qquad l_2=\tfrac12\big[\xi\,(2(g+\pi_N)+4(g+1))+(g+1)\big].
```

*Proof.*

**Integration by parts.** If $`e`$ contains $`y`$, write $`X_e=\mathrm{Re\,Tr}(K_eV_y)`$, which is possible in both orientations because $`\mathrm{Re\,Tr}\,U=\mathrm{Re\,Tr}\,U^*`$. Its gradient in $`V_y`$ is $`Z_e=-P(K_eV_y)`$, since $`\partial_TX_e=\mathrm{Tr}(P(K_eV_y)T)`$. For a smooth matrix function $`F`$,

```math
E_X[\Delta_yF]=-\sum_{e\ni y}s_eE_X[\partial_{Z_e}F],\tag{2.1}
```

where $`\partial_{Z_e}F`$ is the derivative of $`F`$ at $`V`$ in the direction $`Z_e(V)`$. If $`F`$ is real-linear in the entries of $`V_y`$ (that is, linear in $`V_y`$ and $`\overline{V_y}`$ jointly) then $`\Delta_yF=-c_NF`$ by Fact 1, so

```math
E_X[F]=\frac1{c_N}\sum_{e\ni y}s_eE_X[\partial_{Z_e}F].\tag{2.2}
```

Norms: $`|Z_e|\le|K_eV_y|=\sqrt N`$. The eigenvalues of $`P(\text{unitary})`$ are $`i(\sin\theta_k-\text{mean})`$, so $`\|Z_e\|\le\pi_N`$.

**First bound.** $`\mathcal U`$ is linear in $`V_y`$ and $`|\partial_{Z_e}\mathcal U|=|V_yZ_eK|\le\sqrt N`$. By (2.2) with at most four edges, $`|E_X\mathcal U|\le4b'\sqrt N`$.

**Edges $`e\ne\ell`$ (at most three).** Let $`e=(y,x')`$. The matrix $`F_e=V_yZ_eK`$ is real-linear in $`V_x`$, which occurs only in $`K`$. It is real-linear in $`V_{x'}`$, which occurs only in $`Z_e`$. Apply (2.2) at $`x`$. This gives terms $`V_yZ_e\,\partial_{Z'}K`$ with $`Z'`$ the gradient of $`X_{e'}`$ at $`x`$, for at most four edges $`e'\ni x`$. The vertices $`x`$ and $`x'`$ are both neighbours of $`y`$, so they are not adjacent and $`e'`$ does not contain $`x'`$. Hence each term is still real-linear in $`V_{x'}`$. Apply (2.2) at $`x'`$. The new terms contain $`\partial_{Z''}Z_e=-P(\partial_{Z''}(K_eV_y))`$, of norm $`|\cdot|`$ at most $`\sqrt N`$, and $`Z'`$, of operator norm at most $`\pi_N`$. All other factors are unitary. Collecting the three factors $`s/c_N=b'`$, these edges contribute at most $`b'^3\cdot3\cdot4\cdot4\cdot\pi_N\sqrt N`$.

**Edge $`e=\ell`$.** Its contribution to $`E_X\mathcal U`$ is $`(s_\ell/c_N)E_X[G]`$ with $`G=V_yZ_\ell K=-P(\mathcal U)\,\mathcal U=\frac12\big(1-\mathcal U^2+\mathcal U\,\mathrm{tr}\,\mathcal U-\mathcal U\,\overline{\mathrm{tr}\,\mathcal U}\big)`$. Put

```math
H=\tfrac12\Big[\tfrac{\xi}{N}\big(\mathcal U^2-2\,\mathcal U\,\mathrm{tr}\,\mathcal U\big)+\tfrac1{2N}\mathcal U\,\overline{\mathrm{tr}\,\mathcal U}\Big]\ (N\ge3),\qquad H=\tfrac14\,\mathcal U\,\mathrm{tr}\,\mathcal U\ (N=2).
```

Then $`\Delta_yH-G`$ is a multiple of the identity with a constant coefficient. Indeed Fact 1 gives, with $`\kappa=2N-4/N`$,

```math
\Delta\,\mathcal U^2=-\kappa\,\mathcal U^2-2N\,\mathcal U\,\mathrm{tr}\,\mathcal U,\quad \Delta(\mathcal U\,\mathrm{tr}\,\mathcal U)=-\kappa\,\mathcal U\,\mathrm{tr}\,\mathcal U-\tfrac2N\mathcal U^2,\quad \Delta(\mathcal U\,\overline{\mathrm{tr}\,\mathcal U})=-2N\,\mathcal U\,\overline{\mathrm{tr}\,\mathcal U}+\tfrac2N .
```

Hence $`\Delta(\mathcal U^2-2\,\mathcal U\,\mathrm{tr}\,\mathcal U)=\frac{2(N^2-4)}N(-\mathcal U^2+\mathcal U\,\mathrm{tr}\,\mathcal U)`$, and $`\xi/N`$ is the inverse of this factor. For $`N=2`$, $`\mathrm{tr}\,\mathcal U`$ is real and $`\mathcal U^2=2\,\mathcal U\,\mathrm{tr}\,\mathcal U-1`$, so $`G=1-\mathcal U\,\mathrm{tr}\,\mathcal U`$ and $`\Delta(\mathcal U\,\mathrm{tr}\,\mathcal U)=-4\,\mathcal U\,\mathrm{tr}\,\mathcal U+1`$. (Claim 3 of the checker confirms these identities on random examples in exact arithmetic for $`N=2,\dots,6`$.)

By (2.1), $`E_X[G]^0=-\sum_{e\ni y}s_eE_X[\partial_{Z_e}H]^0`$.

*Bound of $`\partial H`$.* Let $`D`$ be the derivative of $`\mathcal U`$ in a direction $`Z`$ with $`|Z|\le\sqrt N`$, so $`|D|\le\sqrt N`$ and $`|\mathrm{tr}D|\le1`$. Then $`|\partial\mathcal U^2|\le2\sqrt N`$ and $`|\partial(\mathcal U\,\mathrm{tr}\,\mathcal U)|\le2\sqrt N`$, also with the trace conjugated. So $`|\partial H|\le h_1\sqrt N/N`$ in all cases.

*Edges $`e\neq\ell`$ in this sum (at most three).* $`\partial_{Z_e}H`$ is real-linear in $`Z_e`$, hence in $`V_{x'}`$. By (2.2) at $`x'`$ its mean is bounded by $`4b'`$ times the bound of $`\partial H`$ in the direction $`\partial_{Z''}Z_e`$, which again has $`|\cdot|\le\sqrt N`$. Together: $`3\cdot s\cdot4b'\cdot h_1\sqrt N/N=12\,b\,b'h_1\sqrt N`$.

*Edge $`\ell`$ in this sum.* $`Q=\partial_{Z_\ell}H`$ is a function of $`\mathcal U`$ alone with $`Q(g\,\mathcal Ug^{-1})=gQ(\mathcal U)g^{-1}`$. Under Haar measure for $`V_y`$ the law of $`\mathcal U`$ is invariant under conjugation, so the Haar mean of $`Q`$ is a multiple of the identity that depends on $`N`$ only. Interpolate the conditional density of $`V_y`$, given all other vertical links, from $`1`$ to $`\exp(\sum_{e\ni y}s_eX_e)`$. The one-vertex form of Lemma 1, applied to $`\mathrm{Tr}(T^*Q)`$ with $`|T|\le1`$, shows that the mean of $`Q`$ differs from the Haar mean by at most $`\mathrm{Lip}(Q)\cdot4s\sqrt N/(Nh)`$ in $`|\cdot|`$. Here $`\mathrm{Lip}(Q)=\sup|\partial_\zeta Q|`$ over complex directions $`|\zeta|\le1`$.

*Bound of $`\mathrm{Lip}(Q)`$.* By definition

```math
Q=\tfrac12\Big[\tfrac\xi N\big(G\,\mathcal U+\mathcal UG-2G\,\mathrm{tr}\,\mathcal U-2\,\mathcal U\,\mathrm{tr}G\big)+\tfrac1{2N}\big(G\,\overline{\mathrm{tr}\,\mathcal U}+\mathcal U\,\overline{\mathrm{tr}G}\big)\Big].
```

We have $`\|G\|\le\pi_N`$, $`|G|\le\sqrt N`$ and $`|\mathrm{tr}G|\le1`$. For $`|\zeta|\le1`$, $`|\partial\mathcal U|\le1`$. Also $`|\partial P(\mathcal U)|\le1`$: for $`\zeta=\zeta_1+i\zeta_2`$ the derivative is $`P_1+iP_2`$ with $`P_1,P_2\in su(N)`$ and $`|P_i|\le|\zeta_i|`$, and $`|P_1+iP_2|^2=|P_1|^2+|P_2|^2`$ because $`\mathrm{Tr}(P_1^*P_2)`$ is real. So $`|\partial G|\le1+\pi_N=g`$. The terms are then bounded as follows. $`G\,\mathcal U`$ and $`\mathcal UG`$: $`g+\pi_N`$ each. $`G\,\mathrm{tr}\,\mathcal U`$: $`g+\sqrt N\cdot N^{-1/2}=g+1`$. $`\mathcal U\,\mathrm{tr}G`$: $`1+g`$. The conjugated terms are the same. This gives $`\mathrm{Lip}(Q)\le l_2/N`$. For $`N=2`$, $`Q=\frac14(G\,\mathrm{tr}\,\mathcal U+\mathcal U\,\mathrm{tr}G)`$, $`\pi_2=1`$, $`g=2`$ and $`\mathrm{Lip}(Q)\le\frac14\cdot6=3/N`$.

So edge $`\ell`$ contributes $`s\cdot\frac{l_2}N\cdot\frac{4s\sqrt N}{Nh}=\frac{4l_2b^2}h\sqrt N`$. Multiplying by $`|s_\ell|/c_N\le b'`$ and adding the first part proves the lemma. $`\square`$

## 3. Localised potentials

**Blocks.** For a base edge $`\ell=(x,y)`$ let $`B_j`$ be the set of base vertices at graph distance at most $`j`$ from $`\{x,y\}`$. For $`\ell=\{(0,0),(1,0)\}`$ the row at height $`i`$, $`|i|\le j`$, runs from $`-(j-|i|)`$ to $`1+j-|i|`$. Let $`\mathcal E(B_j)`$ be the edges inside $`B_j`$, and let $`X_j`$ be $`\mathcal E(B_j)`$ without the two edges at $`(-j,0)`$ and $`(j+1,0)`$. These two edges are pendant. For $`j\ge1`$ the following holds.

* $`X_j`$ is the set of all edges of the union $`R_j`$ of unit squares with rows of $`1,3,\dots,2j-1,2j-1,\dots,3,1`$ squares, all centred. Its boundary is a simple circuit with $`8j-2`$ edges. The widths of $`R_j`$ are $`2j-1`$ and $`2j`$.
* $`\mathcal E(B_{j-1})\subset X_j`$ for $`j\ge2`$.
* Removing a pendant edge $`e`$ multiplies $`Z_X`$ by a constant. Indeed the leaf variable occurs only in $`U_e`$, and its integral is $`\int e^{s_e\mathrm{Re\,Tr}V}dV`$ by invariance. In particular $`E_{X_j}\mathcal U=E_{\mathcal E(B_j)}\mathcal U`$.

**Lemma 3.** For $`j\ge2`$ let $`n_z`$ be the number of edges of $`X_j\setminus\mathcal E(B_{j-1})`$ at $`z`$, $`w_{j,m}=\sum_{u\in\{x,y\}}\sum_z(\mathrm{Adj}^m)_{uz}n_z`$ and $`\sigma_j=\sum_{m\ge j-1}w_{j,m}b^mh^{-m-1}`$. For every function $`F=\mathrm{Tr}(T^*\mathcal U)`$, $`|E_{X_j}F-E_{X_{j-1}}F|\le|T|\,b\sqrt N\,\sigma_j`$. Moreover $`w_{j,m}=0`$ for $`m\lt j-1`$ and $`w_{j,m}\le8\cdot4^m`$, so $`\sigma_j\le\frac{8\rho^{j-1}}{h(1-\rho)}`$.

*Proof.* Multiply the couplings of the edges in $`X_j\setminus\mathcal E(B_{j-1})`$ by $`t\in[0,1]`$. The derivative of the mean is the covariance of $`F`$ with $`\Sigma=\sum s_eX_e`$ over these edges. We have $`|\nabla_uF|\le|T|`$ for $`u\in\{x,y\}`$ and zero otherwise, and $`|\nabla_z\Sigma|\le s\sqrt N\,n_z`$. Lemma 1 gives the bound with $`s/N=b`$. Each such edge has both endpoints at distance at least $`j-1`$ from $`\{x,y\}`$, because an edge with an endpoint at distance at most $`j-2`$ lies in $`\mathcal E(B_{j-1})`$. $`\square`$

**Potential.** Write $`Z(A)`$ for the slab integral, so $`\log Z(A)`$ is a function of the bottom links $`A_e`$ and top links $`B_e`$. Enumerate all links $`a_1,\dots,a_m`$ of the two layers that belong to base edges with $`s_e\ne0`$. Let $`A^{(i)}`$ be the configuration with $`a_1,\dots,a_i`$ as in $`A`$ and all other links equal to $`1`$. If $`a_i`$ lies over the base edge $`\ell`$, put

```math
\psi_{i,j}(A)=\log Z_{X_j(\ell)}(A^{(i)})-\log Z_{X_j(\ell)}(A^{(i-1)}),\qquad\varphi_{i,3}=\psi_{i,3},\qquad\varphi_{i,j}=\psi_{i,j}-\psi_{i,j-1}\ (j\ge4).
```

For large $`j`$ the set $`X_j(\ell)`$ contains all edges with nonzero coupling, so

```math
\log Z(A)=\log Z(1)+\sum_i\sum_{j\ge3}\varphi_{i,j}(A),
```

and the sum is finite. $`\varphi_{i,j}`$ depends only on the links over $`X_j(\ell)`$ in the two layers.

**Lemma 4.** $`\sup|\varphi_{i,3}|\le\pi N^2b\,\delta_3`$ and $`\sup|\varphi_{i,j}|\le\pi N^2b^2\sigma_j`$ for $`j\ge4`$.

*Proof.* Join $`1`$ to $`a_i`$ by a shortest geodesic. Its length is at most $`\pi\sqrt N`$. To see this let $`\theta\in\mathbb R^N`$ have $`\sum\theta_k=0`$, let $`e^{i\theta_k}`$ be the eigenvalues of $`a_i`$, and take $`\theta`$ of least norm. If $`\theta_k-\theta_l\gt 2\pi`$, then replacing $`(\theta_k,\theta_l)`$ by $`(\theta_k-2\pi,\theta_l+2\pi)`$ lowers the norm. So all $`\theta_k`$ lie in an interval of length $`2\pi`$ and have mean zero, and Popoviciu's inequality gives $`\sum\theta_k^2\le N\pi^2`$. Let $`a_i`$ be a bottom link. Moving it as $`ae^{t\zeta}`$ with $`|\zeta|=1`$ changes $`\log Z_X`$ at rate $`s_\ell E_X\mathrm{Re\,Tr}(\zeta\,\mathcal U)`$, with $`\mathcal U=V_yB_\ell^{-1}V_x^{-1}a`$ as in Section 2. Since $`\mathrm{Tr}\zeta=0`$, only $`E_X[\mathcal U]^0`$ matters. Lemma 2 gives the first bound. Lemma 3 with $`T^*=\zeta`$ gives the second one. A top link is the same after the substitution $`V\to V^{-1}`$, which exchanges the two layers and preserves Haar measure. $`\square`$

After integrating the vertical links in all slabs, the horizontal links have density proportional to $`\prod_fe^{N\beta_fX_f}\prod_\alpha e^{\varphi_\alpha}`$, with $`f`$ over horizontal plaquettes and $`\alpha=(\text{slab},i,j)`$ over all blocks.

## 4. Marks, rings and exchange of replicas

**Rings.** The ring of $`\alpha=(\text{slab},i,j)`$ is the boundary circuit of $`R_j(\ell)`$ taken at both heights of the slab. Its vertex set $`S_\alpha`$ has $`16j-4`$ elements. Its $`\ell^1`$ diameter is at most $`D_\alpha=(2j-1)+2j+1=4j`$.

**Observables.** An observable $`F`$ is one of two kinds. Either $`F=W_p`$ with $`p`$ horizontal, and its support is the circuit $`p`$ with $`S_F`$ its four vertices. Or $`F`$ is a bounded function of the horizontal links over some $`X_j(\ell)`$, $`j\ge1`$, and its support is the ring of that block.

**Marks.** Take two independent copies $`A^1,A^2`$ of the horizontal links. For each block put $`1+H_\alpha=\exp(\varphi_\alpha(A^1)+\varphi_\alpha(A^2)-2\inf\varphi_\alpha)`$, so $`H_\alpha\ge0`$. Given $`(A^1,A^2)`$ mark each $`\alpha`$ independently with probability $`H_\alpha/(1+H_\alpha)=1-e^{-(\cdots)}\le q_\alpha:=4\sup|\varphi_\alpha|`$. For a finite set $`\mathcal S`$ of blocks

```math
P(\text{all of }\mathcal S\text{ are marked})\le\prod_{\alpha\in\mathcal S}q_\alpha.\tag{4.1}
```

Given that the set of marked blocks is $`\mathcal M`$, the pair $`(A^1,A^2)`$ has density proportional to $`\prod_{\alpha\in\mathcal M}H_\alpha\prod_fe^{N\beta_f(X_f^1+X_f^2)}`$, because the factors $`1+H_\alpha`$ cancel.

**Clusters.** Call two members of $`\mathcal M\cup\{F,G\}`$ adjacent if their vertex sets intersect. Let $`C`$ be a connected component. For a layer $`\mathcal P`$ (a horizontal plane) let $`\Gamma_{\mathcal P}(C)`$ be the set of links of $`\mathcal P`$ in the circuits of members of $`C`$. Let $`V(C)`$ be the union of the vertex sets. Let $`\mathrm{Int}(C)`$ be the set of vertices that lie strictly inside a circuit contained in some $`\Gamma_{\mathcal P}(C)`$, within $`\mathcal P`$. The hull of $`C`$ is the set of links that lie on or inside such circuits. Join two components if their hulls share a link. Write $`F\leftrightarrow G`$ if $`F`$ and $`G`$ are in components connected through such joins.

**Lemma 5.** $`|\mathrm{Cov}(F,G)|\le2\sup|F|\sup|G|\,P(F\leftrightarrow G)`$.

*Proof.* $`2\,\mathrm{Cov}(F,G)=E[Y]`$ with $`Y=(F^1-F^2)(G^1-G^2)`$ and $`|Y|\le4\sup|F|\sup|G|`$. It suffices to show $`E[Y|\mathcal M]=0`$ if $`F\not\leftrightarrow G`$.

*Integration.* In a layer $`\mathcal P`$ of the free box let $`\Gamma=\bigcup_C\Gamma_{\mathcal P}(C)`$. Let $`\mathcal D`$ be the set of faces that can be reached from the exterior of $`\mathcal P`$ by steps across links not in $`\Gamma`$. Choose a spanning tree of these steps rooted at the exterior. Treat the faces of $`\mathcal D`$ in the order of their distance from the root. For a face $`f`$ integrate both copies of the link $`e\notin\Gamma`$ that leads to its parent. The parent is the exterior or a face already treated, so $`e`$ occurs in no other remaining horizontal plaquette. It occurs in no $`H_\alpha`$ and in no observable either: those depend only on links on or inside circuits in $`\Gamma`$, and $`e`$ is not in $`\Gamma`$ and is not inside such a circuit, since it borders a face that is reachable without crossing $`\Gamma`$. By invariance the integral of $`e^{N\beta_fX_f}`$ over this link is a positive constant. So all factors of faces in $`\mathcal D`$ are replaced by constants.

*Enclosure.* Let $`f\notin\mathcal D`$ and let $`K`$ be the set of faces reachable from $`f`$ without crossing $`\Gamma`$. The links that border exactly one face of $`K`$ lie in $`\Gamma`$. They form a set with even degree at every vertex, hence an edge-disjoint union of simple circuits. A ray from the centre of $`f`$ that avoids vertices crosses this set an odd number of times, so it crosses one of the circuits an odd number of times, and $`f`$ is inside that circuit $`\gamma`$. Consecutive links of $`\gamma`$ share a vertex, so the members of $`\mathcal M\cup\{F,G\}`$ that supply them are adjacent or equal. Thus $`\gamma\subset\Gamma_{\mathcal P}(C)`$ for one component $`C`$, and the four links of $`f`$ are in the hull of $`C`$.

*Exchange.* Every remaining factor and each observable depends on links of the hull of one component. Let $`\mathcal L`$ be the union of the hulls of all components connected to that of $`F`$ by joins. Exchange $`A^1_e`$ and $`A^2_e`$ for all $`e\in\mathcal L`$. Hulls outside this class share no link with $`\mathcal L`$. So every $`H_\alpha`$ and every $`X_f^1+X_f^2`$ that remains is invariant, $`F^1-F^2`$ changes sign and $`G^1-G^2`$ does not change. Hence $`E[Y|\mathcal M]=0`$. $`\square`$

**Lemma 6 (joins).** If the hulls of two components $`C\ne C'`$ share a link, then $`\mathrm{Int}(C)\cap V(C')\ne\emptyset`$ or $`V(C)\cap\mathrm{Int}(C')\neq\emptyset`$.

*Proof.* $`V(C)\cap V(C')=\emptyset`$, so the common link $`e`$ is not in circuits of both. Suppose $`e`$ is in a circuit of $`C'`$ and lies on or inside a circuit $`\gamma\subset\Gamma_{\mathcal P}(C)`$. The endpoints of $`e`$ are in $`V(C')`$, hence not on $`\gamma`$, so they are strictly inside $`\gamma`$. The case with $`C`$ and $`C'`$ exchanged is the same. Finally let $`e`$ lie on or inside $`\gamma\subset\Gamma_{\mathcal P}(C)`$ and on or inside $`\gamma'\subset\Gamma_{\mathcal P}(C')`$. The two curves have no common vertex, so they are disjoint. Their closed interiors intersect, so by the Jordan curve theorem one of them is strictly inside the other. All its vertices are then strictly inside the other. $`\square`$

**Lemma 7 (size of the interior).** For a component $`C`$ without horizontal observable let $`L=\sum(2j_\alpha-\frac12)`$ over its members (an observable of the second kind counts with its own $`j`$). Then $`|\mathrm{Int}(C)|\le2(L-1)^2`$ and $`|V(C)|\le8L`$. If $`C`$ contains one horizontal observable and $`L`$ is the sum over the other members, then $`|\mathrm{Int}(C)|\le2L^2`$ and $`|V(C)|\le4+8L`$.

*Proof.* The statements on $`V(C)`$ follow from $`16j-4=8(2j-\frac12)`$. Fix a layer and a connected component $`\Gamma_i`$ of the graph $`\Gamma_{\mathcal P}(C)`$, with bounding box $`a\times a'`$. Every link of $`\Gamma_i`$ is on a circuit in $`\Gamma_i`$. A strip of width one between neighbouring lattice lines that meets the bounding box contains a link of $`\Gamma_i`$ crossing it, by connectedness, and the circuit through this link crosses the strip at least twice. So $`|\Gamma_i|\ge2(a+a')`$. Vertices strictly inside circuits of $`\Gamma_i`$ number at most $`(a-1)(a'-1)\le(\frac{a+a'}2-1)^2\le(\frac{|\Gamma_i|}4-1)^2`$. Every circuit in $`\Gamma_{\mathcal P}(C)`$ lies in one $`\Gamma_i`$, and $`\frac{|\Gamma_i|}4-1\ge0`$. Hence the interior in $`\mathcal P`$ has at most $`(\frac{|\Gamma_{\mathcal P}(C)|}4-1)_+^2`$ vertices. A member with parameter $`j`$ puts $`8j-2=4(2j-\frac12)`$ links into each of two layers. Let $`\ell_{\mathcal P}`$ be the sum of $`2j-\frac12`$ over members that touch $`\mathcal P`$, so $`\ell_{\mathcal P}\le L`$ and $`\sum_{\mathcal P}\ell_{\mathcal P}=2L`$. The function $`(t-1)_+^2`$ is convex and zero at $`0`$, so $`(\ell_{\mathcal P}-1)_+^2\le\frac{\ell_{\mathcal P}}L(L-1)_+^2`$, and the sum over layers is at most $`2(L-1)^2`$ (note $`L\ge\frac32`$). A horizontal observable adds one to $`|\Gamma_{\mathcal P}|/4`$ in one layer. There the bound becomes $`\ell_{\mathcal P}^2`$, and the total is at most $`\sum\ell_{\mathcal P}^2\le L\cdot2L`$. $`\square`$

## 5. The count

**Weights.** $`q_\alpha\le q_j`$ with $`q_3=4\pi N^2b\,\delta_3`$ and $`q_j=4\pi N^2b^2\sigma_j`$ for $`j\ge4`$. Put $`w_\alpha=q_j2^{D_\alpha/2}=q_j4^j`$. For a set $`C`$ of blocks $`w(C)=\prod w_\alpha`$ and $`n(C)=\sum(4j_\alpha-1)=2L`$. A vertex $`v`$ of $`\mathbb Z^3`$ lies in at most $`4(16j-4)`$ rings with parameter $`j`$: there are four types (two directions of $`\ell`$, bottom or top link) and $`16j-4`$ translates for each. Put $`\eta_j=4(16j-4)\,4^jq_j`$.

**Lemma 8.** Let $`f(z)=\sum_nf_nz^n`$ be the least nonnegative solution of

```math
f(z)=\sum_{j\ge3}\eta_jz^{4j-1}(1+f(z))^{16j-4}.
```

For every $`v`$ the sum of $`w(C)`$ over connected finite sets $`C`$ of blocks with $`v\in V(C)`$ and $`n(C)=n`$ is at most $`f_n`$. For a set $`S`$ of vertices, the sum of $`w(C)`$ over finite sets $`C`$ of blocks, possibly empty, such that every component of $`C`$ meets $`S`$, graded by $`n(C)`$, is bounded coefficientwise by $`(1+f(z))^{|S|}`$. If $`a_1\gt 0`$ and $`z_1\ge1`$ satisfy $`\sum_j\eta_jz_1^{4j-1}(1+a_1)^{16j-4}\le a_1`$, then $`f(z_1)\le a_1`$.

*Proof.* Let $`f^{(m)}`$ be the generating function restricted to $`|C|\le m`$, maximised over $`v`$ coefficientwise. Given $`C\ni\alpha`$ with $`v\in S_\alpha`$, remove $`\alpha`$. Each component of the rest meets $`S_\alpha`$. Attach it to the first vertex of $`S_\alpha`$ that it contains. Different components have disjoint vertex sets, so they get different vertices. This is an injective map into the choices of $`\alpha`$ and, for each $`u\in S_\alpha`$, either nothing or a connected set through $`u`$ with at most $`m-1`$ blocks. Hence $`f^{(m)}\le\sum_j\eta_jz^{4j-1}(1+f^{(m-1)})^{16j-4}`$ coefficientwise. Induction gives the first claim. The second claim is the same argument with $`S`$ in place of $`S_\alpha`$. The third follows by induction, since $`f^{(m-1)}(z_1)\le a_1`$ implies $`f^{(m)}(z_1)\le a_1`$. $`\square`$

Put $`a=f(1)`$, $`I_n=(n-2)^2/2`$ and

```math
M_{11}=M_{22}=\sum_nf_nI_n,\qquad M_{12}=\sum_n4nf_n,\qquad M_{21}=\frac1{44}\sum_nf_nI_n^2 .
```

**Lemma 9.** Let $`F,G`$ be observables. Let $`\Pi`$ be the sum over $`k\ge1`$ and over chains $`C_1\ni F,C_2,\dots,C_k\ni G`$ of distinct components, consecutive ones satisfying the conclusion of Lemma 6, of the product of all $`w_\alpha`$. If the matrix $`M=(M_{ik})`$ has spectral radius below one, then $`\Pi\le\Pi_1+u(1-M)^{-1}v`$, with $`\Pi_1=(1+a)^{|S_F|+|S_G|}`$,

```math
u=\Big(\sum\nolimits_{C_1}w|\mathrm{Int}(C_1)|,\ \sum\nolimits_{C_1}w|V(C_1)|\Big),\qquad v=\big((1+a)^{|S_G|},\ (1+a)^{|S_G|}\big)^T .
```

If $`G`$ is horizontal, the second entry of $`v`$ may be lowered by $`1`$. If both are horizontal and $`d(p,q)\ge1`$, $`\Pi_1`$ may be lowered by $`1`$.

*Proof.* For $`k=1`$ remove $`F`$ and $`G`$ from the component. Every remaining component of blocks meets $`S_F\cup S_G`$, and Lemma 8 applies. If both are horizontal and have no common vertex, at least one block is needed. For $`k\ge2`$ choose for each $`i\lt k`$ a vertex $`u_i`$ of type (i), $`u_i\in\mathrm{Int}(C_i)\cap V(C_{i+1})`$, or of type (ii), $`u_i\in V(C_i)\cap\mathrm{Int}(C_{i+1})`$. Sum from the right. Given $`u_{k-1}`$, the sum over $`C_k`$ is at most $`(1+a)^{|S_G|}`$ by Lemma 8. For type (ii) and $`G`$ horizontal, $`C_k`$ contains a block, because a unit square has no vertex strictly inside. For $`1\lt i\lt k`$ the component $`C_i`$ consists of blocks only. If $`u_{i-1}`$ is of type (i), $`C_i`$ contains it, and the number of choices of $`u_i`$ is at most $`|\mathrm{Int}(C_i)|\le I_n`$ or $`|V(C_i)|\le4n`$ with $`n=n(C_i)`$, by Lemma 7. This gives $`M_{11}`$ and $`M_{12}`$. If $`u_{i-1}`$ is of type (ii), then $`u_{i-1}\in\mathrm{Int}(C_i)`$. All our bounds are translation invariant, so the sum over $`C_i`$ of a translation-invariant quantity $`g`$ is at most the sum over translation classes of $`|\mathrm{Int}|\,g`$. The sum over $`C\ni0`$ of $`g'`$ equals the sum over classes of $`|V(C)|\,g'`$. So the sum is at most $`\sum_{C\ni0}w\,|\mathrm{Int}(C)|\,g(C)/|V(C)|`$. With $`g=|\mathrm{Int}|`$ and $`|V(C)|\ge16\cdot3-4=44`$ this is $`M_{21}`$, and with $`g=|V|`$ it is $`M_{22}=M_{11}`$. Here the sums run over blocks of the four types and all translates in $`\mathbb Z^3`$ with the weights $`q_j`$, which dominate the actual ones. Finally sum over $`k`$. $`\square`$

The entries of $`u`$ are computed from $`(1+f(z))^{|S_F|}`$. For $`F=W_p`$ horizontal use $`|\mathrm{Int}|\le n^2/2`$ and $`|V|\le4+4n`$. For $`F`$ of the second kind with parameter $`j`$ use $`t=n+4j-1`$, $`|\mathrm{Int}|\le(t-2)^2/2`$ and $`|V|\le4t`$. Both come from Lemma 7.

**Distance.** Let $`F\leftrightarrow G`$, and let $`\mathcal C`$ be the set of blocks in the components of a shortest chain. Let $`D_F=0`$ for horizontal $`F=W_p`$, and $`D_F=4j`$ if $`F`$ is supported on the ring of $`X_j(\ell)`$ with $`p`$ the vertical plaquette over $`\ell`$. Then

```math
d(p,q)\le D_F+D_G+\sum_{\alpha\in\mathcal C}D_\alpha.\tag{5.1}
```

*Proof.* If $`k=1`$, follow a path of adjacent members from $`F`$ to $`G`$ and add diameters. A vertical $`p`$ lies in the box spanned by its ring, which has $`\ell^1`$ diameter $`4j`$. Let $`k\ge2`$. The sum of the side lengths of the bounding box of a union of two intersecting sets is at most the sum of those of the two sets. So the bounding box $`\mathcal B(C)`$ of a component has side sum at most the sum over its members, where a horizontal observable counts $`2`$. $`\mathrm{Int}(C)`$ lies in $`\mathcal B(C)`$. Consecutive boxes therefore share the vertex $`u_i`$. For $`1\lt i\lt k`$ the distance from $`u_{i-1}`$ to $`u_i`$ is at most the side sum of $`\mathcal B(C_i)`$. The distance from $`u_1`$ to a horizontal $`p`$ is at most the side sum of $`\mathcal B(C_1)`$ minus $`2`$, coordinate by coordinate. For a vertical $`p`$ it is at most the full side sum. The same holds at the other end. $`\square`$

By (4.1), (5.1) and Lemma 9,

```math
P(F\leftrightarrow G)\,2^{d(p,q)/2}\le2^{(D_F+D_G)/2}\big(\Pi_1+u(1-M)^{-1}v\big).\tag{5.2}
```

## 6. Proof of Theorem 1

**Two horizontal plaquettes.** If $`d(p,q)=0`$, then $`|\mathrm{Cov}|\le N^2`$. If $`d(p,q)\ge1`$, Lemma 5 and (5.2) give the prefactor $`2N^2[(1+a)^8-1+u(1-M)^{-1}v]`$. `verify.py` shows that it is at most $`1.7823N^2`$ for $`N=2`$, $`3.2179N^2`$ for $`N=3`$ and $`3.2249N^2`$ for $`N\ge4`$.

**Vertical plaquettes.** Let $`p`$ lie over the base edge $`\ell`$. Given the horizontal links $`A`$, for large $`J`$

```math
E[W_p|A]=\sum_{j=1}^Jg_{p,j}(A),\qquad g_{p,1}=E_{X_1(\ell)}W_p,\qquad g_{p,j}=E_{X_j(\ell)}W_p-E_{X_{j-1}(\ell)}W_p .
```

(If the coupling of $`p`$ is zero nothing changes.) By Lemma 2, $`|g_{p,1}|\le\sqrt N\,|E\,\mathcal U|\le N\gamma_1`$ with $`\gamma_1=4b'`$. By Lemma 3 with $`T=1`$, $`|T|=\sqrt N`$, $`|g_{p,j}|\le N\gamma_j`$ with $`\gamma_j=b\,\sigma_j`$. Each $`g_{p,j}`$ is an observable of the second kind with parameter $`j`$. The law of total covariance gives

```math
\mathrm{Cov}(W_p,W_q)=E\,\mathrm{Cov}(W_p,W_q|A)+\mathrm{Cov}(E[W_p|A],E[W_q|A]).
```

If $`q`$ is horizontal the first term is zero. If $`q`$ is vertical in another slab it is also zero. If $`q`$ is vertical in the same slab, Lemma 1 with $`|\nabla W_p|\le\sqrt N`$ bounds it by $`\sum_{u\in\ell_p,z\in\ell_q}N(M^{-1})_{uz}\le\frac{2\rho^{d(p,q)}}{h(1-\rho)}`$. Here the distance of $`u`$ and $`z`$ in the base is at least $`d(p,q)`$, and $`\sum_z(\mathrm{Adj}^m)_{uz}\le4^m`$. Since $`\sqrt2\rho\le1`$ this is at most $`\frac2{h(1-\rho)}2^{-d(p,q)/2}`$. The second term is a sum over $`j`$ (and $`j'`$) of covariances of observables, and (5.2) applies with $`2^{D_F/2}=4^j`$. This gives the prefactors

```math
2N^2\sum_j\gamma_j4^j\,[\cdots],\qquad2N^2\sum_{j,j'}\gamma_j\gamma_{j'}4^{j+j'}[\cdots].
```

`verify.py` shows that the first is at most $`0.4577N^2`$ and the second at most $`0.0677N^2`$, and that $`\frac2{h(1-\rho)}\le4.1166`$. The claims in Theorem 1 follow. For $`N\ge2`$, $`0.07N^2+4.2\le4N^2`$.

**All $`N\ge4`$ at once.** With $`b=c/\sqrt N`$ every input of the count is nonincreasing in $`N\ge4`$, after $`\pi_N`$ is replaced by its upper bound $`2`$. Indeed $`N^2b\,\delta_3=c^4\,\delta_3/b^3`$, and $`\delta_3/b^3`$ contains only $`N^2/(N^2-1)`$, $`\xi`$, $`1/h`$ and $`\pi_N`$. For $`j\ge4`$ the terms of $`N^2b^2\sigma_j`$ are multiples of $`N^2b^{m+2}h^{-m-1}`$ with $`m\ge3`$, and $`N^2b^{m+2}=c^{m+2}N^{1-m/2}`$. The numbers $`\gamma_j`$ and $`\rho`$ decrease as well. So the values at $`N=4`$ with $`\pi_N`$ replaced by $`2`$ bound all $`N\ge4`$. The cases $`N=2`$ and $`N=3`$ are computed separately.

**The matrix in the checker.** The checker computes upper bounds of the entries of $`M`$ and uses the matrix $`M'`$ of these bounds. Since $`0\le M\le M'`$ entrywise and $`M'`$ has spectral radius below one, the Neumann series gives $`(1-M)^{-1}\le(1-M')^{-1}`$ entrywise. The determinant of $`1-M'`$ is rounded down and occurs only as a denominator.

**Tails in the checker.** With $`z_1=28/25`$ and $`a_1=7/1000`$ the inequality of Lemma 8 is checked, with the terms $`j\gt 12`$ bounded by a geometric series through $`\sigma_j\le8\rho^{j-1}/(h(1-\rho))`$. The coefficients $`f_n`$, $`n\le250`$, are computed from the recursion with upward rounding. For $`n\gt 250`$ a sum $`\sum f_n\,g(n)`$ with a polynomial $`g`$ is at most $`g(251)z_1^{-251}a_1`$, since $`g(n)z_1^{-n}`$ decreases there. The same is used for $`(1+f)^k`$ with $`(1+a_1)^k`$ in place of $`a_1`$. For observables with $`j\gt 12`$, $`\mathrm{Int}`$ and $`V`$ are bounded by $`\sup_t\max((t-2)^2/2,4t,1)z_1^{-t}`$ times $`z_1^{t}`$, and the sum over $`j`$ is geometric.

**Conjugates and real parts.** $`|\overline{W_q}|=|W_q|`$ and all steps apply to $`\overline{W_q}`$. $`\mathrm{Cov}(\mathrm{Re}W_p,\mathrm{Re}W_q)`$ is the mean of four such covariances. $`\square`$

## 7. Outline of the proof of Theorem 2

This section is less detailed than Sections 1 to 6. Constants $`K`$ are not computed, and steps that repeat an earlier proof are only indicated. No claim of the checker covers it.

**Lemma 10.** Under the hypotheses of Theorem 1 let $`F`$ be a smooth function of the links in a finite box $`B`$. There is $`K=K(F,B,N)`$, independent of $`\Lambda\supset B`$ and of all couplings in the window, with $`|\mathrm{Cov}(F,W_q)|\le K\,2^{-d(B,q)/2}`$ for every plaquette $`q`$, also with $`W_q`$ replaced by its real part.

*Proof.* By adding a layer we may assume that $`B`$ has positive height. Let $`B^{(j)}`$ be $`B`$ enlarged by $`j`$ in the directions 1 and 2. Let $`X_j`$ be the set of vertical plaquettes in the slabs that meet $`B`$ whose base edges lie in the base of $`B^{(j)}`$. Put $`g_1=E_{X_1}[F|A]`$ and $`g_j=E_{X_j}[F|A]-E_{X_{j-1}}[F|A]`$. The proof of Lemma 1 applies without change to the union of these slabs. As in Lemma 3 $`|g_j|\le K_1\rho^{j-1}`$ with $`K_1=K_1(F,B,N)`$. $`g_j`$ depends on the horizontal links of $`B^{(j)}`$ only. As in Section 6 the conditional covariance of $`F`$ and $`W_q`$ is at most $`K_1\rho^{d(B,q)}`$. It remains to bound $`\mathrm{Cov}(g_j,G)`$ for the observables $`G`$ of Section 6.

Let the support of $`g_j`$ consist of all horizontal links of $`B^{(j)}`$, with $`S_F`$ the set of vertices of $`B^{(j)}`$. Lemmas 5 and 6 hold with the same proofs. Only the sum over the first component $`C_1`$ changes. Remove $`F`$ from $`C_1`$. The rest splits into connected sets of blocks that meet $`S_F`$. In case $`k\ge2`$ and $`u_1\in V(C_1)`$, either $`u_1\in S_F`$ or $`u_1`$ is in one such set $`K_+`$. If $`u_1\in\mathrm{Int}(C_1)`$, move from $`u_1`$ along the line in direction 1 both ways inside the layer until the enclosing circuit is met. This gives vertices $`r^\pm\in V(C_1)`$ with $`u_1`$ between them. Each of $`r^\pm`$ is in $`S_F`$ or in one of at most two such sets $`K_\pm`$. If $`k=1`$, $`G`$ is attached to $`S_F`$ directly or through one such set, or through $`G`$ by a set that meets both. We keep only these at most two sets and use (4.1) for their blocks and for the blocks of $`C_2,\dots,C_k`$. Given $`K_\pm`$ the number of positions of $`u_1`$ is at most a polynomial in $`|S_F|`$, $`n(K_+)`$ and $`n(K_-)`$. The sum over sets that meet $`S_F`$ is at most $`|S_F|`$ times the sum over sets that contain a given vertex. Since $`f(z_1)\lt \infty`$ for some $`z_1\gt 1`$, all moments $`\sum_nn^rf_n`$ are finite. So the sum over $`C_1`$ is at most a polynomial $`\mathcal Q(j)`$ whose coefficients depend on $`B`$ only. For the distance, the box spanned by $`S_F\cup V(K_+)\cup V(K_-)`$ contains $`u_1`$ and its side sum is at most that of $`B^{(j)}`$ plus $`\sum D_\alpha`$ over $`K_\pm`$. So the distance from $`u_1`$ to $`B^{(j)}`$ is at most that sum, and the distance to $`B`$ is at most $`2j`$ more. The rest of the chain is estimated by $`M`$ and $`v`$ as before. We get

```math
|\mathrm{Cov}(g_j,G)|\,2^{d(B,q)/2}\le K_2\,\rho^{j-1}2^{j}\mathcal Q(j)\,\sup|G|\,2^{D_G/2}\big(1+(1-M)^{-1}\big)_\Sigma\,(1+a)^{|S_G|},
```

where $`(\cdot)_\Sigma`$ is the sum of the entries. For vertical $`q`$ sum over the parameter of $`G`$ as in Section 6. The sum over $`j`$ converges because $`2\rho\lt 1`$. $`\square`$

*Proof of Theorem 2.* Let $`\Lambda_0\subset\Lambda_1`$ be boxes that contain $`B`$. Let $`\mu_t`$ be the measure on $`\Lambda_1`$ in which the couplings of plaquettes not contained in $`\Lambda_0`$ are multiplied by $`t\in[0,1]`$. All $`\mu_t`$ satisfy the hypotheses. At $`t=0`$ the marginal on the links of $`\Lambda_0`$ is $`\mu_{\Lambda_0}`$. By Lemma 10

```math
|\mu_{\Lambda_1}(F)-\mu_{\Lambda_0}(F)|\le\sum_{q\not\subset\Lambda_0}N|\beta_q|\,K\,2^{-d(B,q)/2}.
```

The couplings are bounded, so the right side tends to zero as $`\Lambda_0\uparrow\mathbb Z^3`$, uniformly in $`\Lambda_1`$. So $`\mu_\Lambda(F)`$ converges, and two sequences of boxes have the same limit because any two boxes lie in a third one. Smooth functions are dense in the continuous functions of finitely many links, so this defines a probability measure on configurations. The bounds of Theorem 1 pass to the limit because $`W_p`$ and $`W_pW_q`$ are local. $`\square`$

## 8. Outline of the proof of Theorem 3

This section is also less detailed than Sections 1 to 6. The constants are not computed, and no claim of the checker covers it.

In this section $`K`$ denotes constants that depend on $`n`$ only and may change from line to line. Weak links are the links in directions $`3,\dots,n`$. Weak plaquettes are those not parallel to the 12 plane. A weak plaquette contains two or four weak links. A weak link lies in at most $`2(n-1)`$ plaquettes, all of them weak. Let $`b=c/\sqrt N`$ with $`c`$ small.

**Step 1 (weak links given the others).** Let $`\mathrm{Adj}_{uz}=1`$ if the weak links $`u\ne z`$ lie in a common plaquette. Its row sums are at most $`6(n-1)`$. The proof of Lemma 1 gives the covariance bound with $`M=N[(\frac12-2(n-1)b)1-b\,\mathrm{Adj}]`$. For small $`b`$, $`\sum_{z:\,\mathrm{dist}(u,z)\ge D}(M^{-1})_{uz}\le\frac KN(Kb)^D`$, where dist is the graph distance of $`\mathrm{Adj}`$. Two weak links in one plaquette have base points at $`\ell^\infty`$ distance at most one.

**Step 2 (mean of a plaquette).** Let $`p`$ be a weak plaquette that contains a link $`\ell`$ of the 12 layers, in direction $`i\in\{1,2\}`$, and let $`X\ni p`$ be any finite set of weak plaquettes. Then $`|E_X[\mathcal U_p]^0|\le Kb^3\sqrt N`$. The proof is that of Lemma 2. The weak links of $`p`$ are $`V_y`$ and $`V_x`$, parallel to each other in a direction $`j\ge3`$, with offset $`\pm e_i`$. Let $`e\ne p`$ contain $`V_y`$, and let $`V_{x'}`$ be the link of $`e`$ opposite to $`V_y`$, at offset $`\delta'`$ (a unit vector). $`V_x\notin e`$, since two different plaquettes share at most one link. A plaquette $`e'`$ that contains $`V_x`$ does not contain $`V_{x'}`$. Otherwise the two parallel links would be opposite in $`e'`$ and their offset $`\pm e_i+\delta'`$ would be a unit vector, or they would coincide and $`e=p`$. The first is impossible because $`\pm e_i+\delta'`$ has even coordinate sum. So the linearity in $`V_x`$ and then in $`V_{x'}`$, which is all that was used, holds. The edge $`e=p`$ is treated with the same function $`H`$. The number four of edges is replaced by $`2(n-1)`$. The constants are bounded uniformly in $`N\geq2`$.

**Step 3 (potential).** For a link $`\ell`$ of the 12 layers let $`Q_j(\ell)`$ be the set of vertices at $`\ell^\infty`$ distance at most $`j`$ from $`\ell`$, a box with sides $`2j`$ and $`2j+1`$. Let $`X_j(\ell)`$ be the set of weak plaquettes inside $`Q_j(\ell)`$. Define $`\varphi_{\ell,6}`$ and $`\varphi_{\ell,j}`$, $`j\ge7`$, by switching the links of the 12 layers from $`1`$ to their values one at a time, exactly as in Section 3 with first index $`6`$ in place of $`3`$. A link $`\ell`$ lies in at most $`2(n-2)`$ weak plaquettes, so the derivative along the geodesic has that many terms, each controlled by Step 2 or Step 1. The plaquettes of $`X_j\setminus X_{j-1}`$ have no vertex in $`Q_{j-2}(\ell)`$, so their weak links have distance at least $`j-2`$ from those of the plaquettes through $`\ell`$. Hence $`\sup|\varphi_{\ell,6}|\le KN^2b^4=Kc^4`$, and for $`j\ge7`$

```math
\sup|\varphi_{\ell,j}|\le KN^2b^2(Kb)^{j-2}\le(Kc)^jN^{2-j/2}\le(Kc)^j .
```

So $`q_j\le Kc^4(Kc)^{j-6}`$ for all $`j\ge6`$.

**Step 4 (exchange).** Use the box $`Q_j(\ell)`$ itself as support of the block $`\alpha=(\ell,j)`$, with vertex set $`S_\alpha=Q_j(\ell)`$ and all links of the 12 layers in it. The trace in a layer is a full rectangle or empty. Lemmas 5 and 6 hold with $`\Gamma_{\mathcal P}(C)`$ the set of all links of $`\mathcal P`$ in the supports of members of $`C`$. The proofs do not change. The 12 layers are now indexed by the other $`n-2`$ coordinates, and their link sets are disjoint. Observables are $`W_p`$ for $`p`$ parallel to the 12 plane, and for weak $`p`$ the functions $`g_{p,2}=E_{X_2(p)}[W_p|A]`$ and $`g_{p,j}=E_{X_j(p)}[W_p|A]-E_{X_{j-1}(p)}[W_p|A]`$, $`j\ge3`$, with support $`Q_j(p)`$. By Step 1 $`|g_{p,j}|\le N(Kc)^{j-2}`$. For two weak plaquettes the mean of the conditional covariance is at most $`K(Kb)^{(d(p,q)/n-2)_+}`$ by Step 1, because $`d`$ is an $`\ell^1`$ distance and one step changes the $`\ell^\infty`$ distance by at most one. For small $`c`$ this is at most $`K2^{-d(p,q)/2}`$.

**Step 5 (count).** The exponential of the number of vertices of $`Q_j`$ is not summable against $`(Kc)^j`$ in this geometry, so Lemma 8 is replaced by a count of trees with few leaves. Let $`s(\alpha)=2j+2`$, so $`|S_\alpha|\le s(\alpha)^n`$ and the $`\ell^1`$ diameter of $`S_\alpha`$ is at most $`n\,s(\alpha)`$. Define $`s`$ for observables in the same way. For a set $`T`$ of members let $`s(T)=\sum s(\alpha)`$. All $`s(\alpha)\ge2`$, so $`s(T)\le\prod_{\alpha\in T}s(\alpha)`$. Let $`F\leftrightarrow G`$ and let $`C_1\ni F,\dots,C_k\ni G`$ be a shortest chain, with vertices $`u_i`$ as in the proof of Lemma 9.

*Choice of trees.* In $`C_i`$ we single out terminals. $`F`$ is a terminal of $`C_1`$ and $`G`$ is one of $`C_k`$. For each of $`u_{i-1}`$ and $`u_i`$ that is defined there are two cases. If $`u\in V(C_i)`$, take a member that contains it. If $`u\in\mathrm{Int}(C_i)`$, move from $`u`$ along direction 1 both ways in the layer until the enclosing circuit is met. This gives $`r^\pm\in V(C_i)`$ with $`u`$ on the segment between them, and we take members that contain $`r^+`$ and $`r^-`$. There are at most four terminals. Take a spanning tree of the adjacency graph of $`C_i`$ and let $`\tau_i`$ be its smallest subtree that contains the terminals. All leaves of $`\tau_i`$ are terminals, so $`\tau_i`$ has at most four leaves and all degrees are at most four.

*Distance.* $`V(\tau_i)`$ has diameter at most $`n\,s(\tau_i)`$. So $`|u_{i-1}-u_i|_1\le3n\,s(\tau_i)`$, with the same bound at the ends of the chain, and $`d(p,q)\le3n\sum_is(\tau_i)`$.

*Sum.* Put $`w_\alpha=q_\alpha\,s(\alpha)^\kappa2^{\kappa s(\alpha)}`$ with $`\kappa=\kappa(n)`$ large and fixed. Let $`W`$ be the supremum over $`v`$ of $`\sum_{\alpha:v\in S_\alpha}w_\alpha`$. Then $`W\le\sum_{j\ge6}K(2j+2)^{n+\kappa}2^{\kappa(2j+2)}c^4(Kc)^{j-6}\le Kc^4`$ for small $`c`$. Consider trees $`\tau`$ of blocks with all degrees at most four and with a block that contains a given vertex $`v`$. Root $`\tau`$ at such a block, choose for every child a vertex that it shares with its parent, and order the children. There are at most $`4^m`$ plane trees with $`m`$ nodes, and the choice of shared vertices costs at most $`\prod|S_\alpha|^4`$. So for every fixed power $`r`$ and $`\kappa\geq\kappa(r,n)`$

```math
\sum_{\tau}\ \prod_{\alpha\in\tau}q_\alpha\ s(\tau)^r\,2^{3ns(\tau)/2}\le\sum_{m\ge1}(4W)^m\le8W\qquad(W\le\tfrac18).
```

Given $`\tau_i`$, the vertex $`u_i`$ is in $`V(\tau_i)`$ or on a segment in direction 1 between two vertices of $`V(\tau_i)`$, which allows at most $`Ks(\tau_i)^{K}`$ positions. Given $`u_{i-1}`$, either $`\tau_i`$ contains it, or $`\tau_i`$ contains $`u_{i-1}-te_1`$ for some $`0\le t\le n\,s(\tau_i)`$, which costs another factor $`n\,s(\tau_i)+1`$. So each component with $`1\lt i\lt k`$ contributes a factor at most $`KW`$. It contains only blocks, and $`\tau_i`$ is not empty. In $`C_1`$ root the tree at $`F`$, which has at most four children. The sum is at most $`Ks_F^K2^{Ks_F}`$, and the same holds for $`G`$ in $`C_k`$. If $`k=1`$ the bound is $`K(s_Fs_G)^K2^{K(s_F+s_G)}`$. Different components have different blocks and the trees use each block once, so (4.1) applies to the product. For small $`c`$ the sum over $`k`$ converges and

```math
P(F\leftrightarrow G)\,2^{d(p,q)/2}\le K(s_Fs_G)^K2^{K(s_F+s_G)} .
```

For 12-plaquettes $`s_F`$ is a constant. For weak plaquettes multiply by $`\sup|g_{p,j}|\le N(Kc)^{j-2}`$ and sum over $`j`$, which converges for small $`c`$. With Lemma 5 and the conditional covariance of Step 4 this proves Theorem 3. $`\square`$

## 9. Remarks

1. **Where $`N^{-1/2}`$ comes from.** The potential created by one unit square of a slab is of order $`N^2b^4`$ in the supremum norm. For $`N\ge3`$ its leading term is $`\frac{b^4}{8}\mathrm{Re}(\mathrm{Tr}P\,\overline{\mathrm{Tr}P'})`$, with $`P,P'`$ the holonomies of the two horizontal faces. This leading-order computation is not used in the proof. Marks are rare only if this is small. So this way of marking needs $`N^2b^4`$ small. Another method could do better. The window $`b\le c`$ with one arbitrary plane family is open.
2. **All couplings small.** If the 12 couplings are small too, Shen, Zhu and Zhu (arXiv:2204.12737) have the larger window $`|\beta|\lt 1/(16(d-1))`$, uniform in $`N`$. The point here is that the horizontal couplings are arbitrary.
3. **Large $`N`$ is not the only gain.** In the variable $`N^2|\beta|`$ the window is $`N^{3/2}/400`$. That is $`0.00707`$ at $`N=2`$ and $`0.01299`$ at $`N=3`$.
