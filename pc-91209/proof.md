# Two Bell pairs attain the Bayesian Nagaoka-Hayashi bound for a depolarized rotation

## 1. Statement

**Setting.** $`\theta\in\mathbb R^3`$ is random with a rotation-invariant law $`\pi`$ supported in the ball $`D`$ of radius $`\varrho\lt \infty`$. $`\lambda\in[0,1]`$, $`U_\theta=\exp(-i\theta\cdot\sigma)`$, $`\Lambda_\theta(T)=(1-\lambda)U_\theta TU_\theta^\dagger+\lambda\,\mathrm{Tr}(T)I_2/2`$, and $`\rho_\theta=[(\mathrm{id}\otimes\Lambda_\theta)(|\Phi\rangle\langle\Phi|)]^{\otimes2}`$ on 16 dimensions. Put $`A=\mathbb E\rho_\theta`$ and $`B_i=\mathbb E(\theta_i\rho_\theta)`$. The physical risk is

```math
R_{\rm phys}=\inf_M\tfrac13\,\mathbb E\int_D|t-\theta|^2\,\mathrm{Tr}(\rho_\theta M(dt)),
```

and the Nagaoka-Hayashi (NH) relaxation is

```math
R_{\rm NH}=\tfrac13\mathbb E|\theta|^2+\inf_{X,L}\tfrac13\sum_i\mathrm{Tr}(AL_{ii}-2B_iX_i),\quad \begin{pmatrix}L&X\\X^\dagger&I\end{pmatrix}\succeq0,\ X_i=X_i^\dagger,\ L_{ij}=L_{ji}=L_{ij}^\dagger .
```

The question is the case $`\pi`$ = uniform by volume, $`\varrho=\pi/4`$, $`\lambda=1/2`$, where $`\frac13\mathbb E|\theta|^2=\varrho^2/5=\pi^2/80`$.

**Theorem 1.** For every such $`\pi`$ and every $`\lambda\in[0,1]`$, $`R_{\rm phys}=R_{\rm NH}`$. For $`0\lt \lambda\le1`$ the common value is $`\frac13\mathbb E|\theta|^2-\min_{0\le\mu\le3A_s}g(\mu)`$, with the explicit convex function $`g`$ of (5), and it is attained by an explicit measurement with at most 25 outcomes.

**Theorem 2 (the stated experiment).** $`R_{\rm phys}=R_{\rm NH}`$, and $`0.10476410769506\lt R_{\rm NH}\lt 0.10476410769507`$.

The inequality $`R_{\rm NH}\le R_{\rm phys}`$ is standard. The moments $`X_i=\int t_iM(dt)`$, $`L_{ij}=\int t_it_jM(dt)`$ of a measurement are feasible with the same cost. So it suffices to give a measurement and a dual point with equal costs.

## 2. Reduction to a real covariant form

**Lemma 1.** Let $`f_0=|\Phi\rangle`$ and $`f_j=-i(I\otimes\sigma_j)|\Phi\rangle`$, $`j=1,2,3`$. This is an orthonormal basis of $`\mathbb C^2\otimes\mathbb C^2`$. In it, with $`\theta=rn`$, $`|n|=1`$, the one-pair state is $`(1-\lambda)uu^T+\frac\lambda4I_4`$ with $`u=(\cos r,\ n\sin r)\in\mathbb R^4`$.

*Proof.* $`\langle\Phi|I\otimes T|\Phi\rangle=\frac12\mathrm{Tr}\,T`$, and the matrices $`I,\sigma_1,\sigma_2,\sigma_3`$ are orthogonal for the trace form. This gives orthonormality. Since $`U_\theta=\cos r\,I-i\sin r\,n\cdot\sigma`$, we get $`(I\otimes U_\theta)|\Phi\rangle=\cos r f_0+\sin r\sum_jn_jf_j`$. The depolarized part is $`\mathrm{Tr}_2|\Phi\rangle\langle\Phi|\otimes I/2=I/4`$. $`\square`$

A common unitary change of basis does not change $`R_{\rm phys}`$, $`R_{\rm NH}`$ or their constraints. So we work in $`\mathbb R^4\otimes\mathbb R^4`$ (complexified) with basis $`e_ie_j`$, $`0\le i,j\le3`$. There $`\rho_\theta`$, $`A`$, $`B_i`$ are real symmetric.

**Basis vectors.** Indices $`i,j,k`$ run over $`1,2,3`$ and $`(i,j,k)`$ below is cyclic.
- $`a=e_0e_0`$ and $`b=\frac1{\sqrt3}\sum_ie_ie_i`$ (spin 0).
- $`s_i=\frac1{\sqrt2}(e_0e_i+e_ie_0)`$ (spin 1). For $`m\in\mathbb R^3`$ write $`s(m)=\sum m_is_i`$.
- $`q(T)=\sum T_{ij}e_ie_j`$ for real symmetric traceless $`T`$ (spin 2).
- $`o_i=\frac1{\sqrt2}(e_0e_i-e_ie_0)`$ and $`v_i=\frac1{\sqrt2}(e_je_k-e_ke_j)`$ (spin 1 each), with $`o(m)`$, $`v(m)`$ as for $`s`$.

These spaces are orthogonal with total dimension $`2+3+5+3+3=16`$. Let $`P_0,P_s,P_q,P_o,P_v`$ be their projectors.

**Lemma 2.** There are real numbers $`A_{aa},A_{ab},A_{bb},A_s,A_2,A_o,A_e`$, a vector $`\beta=(\beta_a,\beta_b)`$ and numbers $`b_2,b_t`$ such that $`A`$ is the matrix 
```math
\mathsf A=\begin{pmatrix}A_{aa}&A_{ab}\\A_{ab}&A_{bb}\end{pmatrix}
```
 on $`(a,b)`$, and is $`A_s,A_2,A_o,A_e`$ times the identity on the $`s,q,o,v`$ spaces. The only nonzero couplings of $`B_i`$, up to transposition, are

```math
\langle a|B_i|s_j\rangle=\delta_{ij}\beta_a,\quad\langle b|B_i|s_j\rangle=\delta_{ij}\beta_b,\quad\langle q(T)|B_i|s_j\rangle=b_2T_{ij},\quad\langle o_j|B_i|v_k\rangle=\pm b_t\varepsilon_{ijk}
```

with one common sign. If $`\lambda\gt 0`$ then $`A\succ0`$.

*Proof.* For $`O\in O(3)`$ let $`W_O=(1\oplus O)\otimes(1\oplus O)`$. Then $`\rho_{O\theta}=W_O\rho_\theta W_O^T`$. The law $`\pi`$ is rotation invariant, hence also invariant under $`\theta\to-\theta`$, so it is $`O(3)`$ invariant. Therefore $`A`$ commutes with all $`W_O`$, and $`W_OB_iW_O^T=\sum_jO_{ji}B_j`$. Both also commute with the swap of the two pairs. The spaces $`a,b`$ have spin 0 and are even under $`O=-1`$. The space $`s`$ has spin 1 and is odd. The space $`q`$ has spin 2 and is even. These are swap-symmetric. The space $`o`$ has spin 1 and is odd, $`v`$ has spin 1 and is even, and both are swap-antisymmetric. So $`s,q,o,v`$ are irreducible and pairwise inequivalent under $`O(3)`$ together with the swap, and Schur's lemma gives the form of $`A`$ (all commutants here are real scalars). $`B_i`$ is odd under $`O=-1`$ and commutes with the swap. So it couples $`s`$ only to $`a,b,q`$, and $`o`$ only to $`v`$. Each of the products spin 1 with spin 0 to spin 1, spin 1 with spin 1 to spin 2, and spin 1 with spin 1 to spin 1 contains the target exactly once, which gives the stated tensors. Finally, $`\rho_\theta\succeq(\lambda/4)^2I`$. $`\square`$

**Closed forms.** Put $`C_2=\mathbb E\cos^2r`$, $`C_4=\mathbb E\cos^4r`$, $`T_1=\mathbb E\,r\sin r\cos r`$, $`T_3=\mathbb E\,r\sin r\cos^3r`$, $`S_2=1-C_2`$, $`S_4=1-2C_2+C_4`$, $`H=(1-\lambda)^2`$, $`k=\lambda(1-\lambda)/4`$, $`w_0=\lambda^2/16`$. The sphere means $`\mathbb E n_in_j=\delta_{ij}/3`$ and $`\mathbb E n_in_jn_kn_l=(\delta_{ij}\delta_{kl}+\delta_{ik}\delta_{jl}+\delta_{il}\delta_{jk})/15`$ give

- $`A_{aa}=HC_4+2kC_2+w_0`$, $`A_{bb}=\frac13HS_4+\frac23kS_2+w_0`$, $`A_{ab}=\frac1{\sqrt3}H(C_2-C_4)`$,
- $`A_s=\frac23H(C_2-C_4)+k(C_2+\frac13S_2)+w_0`$, $`A_2=\frac2{15}HS_4+\frac23kS_2+w_0`$,
- $`A_o=k(C_2+\frac13S_2)+w_0`$, $`A_e=\frac23kS_2+w_0`$,
- $`\beta=\frac{\sqrt2}3\big(HT_3+kT_1,\ \frac1{\sqrt3}(H(T_1-T_3)+kT_1)\big)`$, $`b_2=\frac{\sqrt2}3\big(\frac25H(T_1-T_3)+kT_1\big)`$, $`b_t=\frac13kT_1`$.

`verify.py` checks Lemma 2 and these forms as 1024 exact polynomial identities in $`(\cos r,\sin r,r,\lambda)`$. The proof of Theorem 1 uses only Lemma 2, not the closed forms. Theorem 2 uses them for the numbers.

**From here to Section 5 let $`0\lt \lambda\le1`$, so $`A\succ0`$.** Put, for $`0\le\mu\le3A_s`$,

```math
y=y(\mu)=(\mathsf A+\mu)^{-1}\beta,\qquad Q=Q(\mu)=5A_2+3A_s-\mu\ \ (\ge5A_2\gt 0).
```

```math
g(\mu)=4\Big[\beta^T(\mathsf A+\mu)^{-1}\beta+\frac{10}3\frac{b_2^2}{Q(\mu)}\Big]+\frac{4b_t^2}{A_o+A_e}.\tag{5}
```

## 3. Lower bound: a dual point for every $`\mu`$

**Lemma 3 (weak duality).** Let $`K_{ij}`$ be real antisymmetric $`16\times16`$ matrices with $`K_{ij}=-K_{ji}`$, let $`C_i`$ be real antisymmetric, $`M=(\frac13\delta_{ij}A+K_{ij})_{ij}`$, $`Z_i=\frac13(B_i+C_i)`$, $`Z`$ the block column of the $`Z_i`$, and let $`Y`$ be real symmetric with

```math
S=\begin{pmatrix}M&-Z\\-Z^T&-Y\end{pmatrix}\succeq0 .
```

Then $`R_{\rm NH}\ge\frac13\mathbb E|\theta|^2+\mathrm{Tr}\,Y`$.

*Proof.* Let $`(X,L)`$ be feasible and $`G`$ its positive semidefinite block matrix. Then

```math
0\le\mathrm{Tr}(SG)=\tfrac13\sum_i\mathrm{Tr}(AL_{ii})+\sum_{ij}\mathrm{Tr}(K_{ij}L_{ji})-\sum_i\mathrm{Tr}\big((Z_i+Z_i^T)X_i\big)-\mathrm{Tr}\,Y ,
```

where $`X_i=X_i^\dagger`$ was used. The second sum vanishes since $`L_{ji}`$ is symmetric and $`K_{ij}`$ antisymmetric in $`(i,j)`$. In the third sum $`Z_i+Z_i^T=\frac23B_i`$. $`\square`$

**The choice.** Fix $`\mu\in[0,3A_s]`$ and put $`\nu=\frac12(1-\mu/A_s)\in[-1,\frac12]`$. Let $`J^{(3)}_k`$ be the matrix of $`m\mapsto e_k\times m`$ on $`\mathbb R^3`$, and $`J_k`$ the generator of the same rotation on $`\mathbb R^4\otimes\mathbb R^4`$. Let $`\Omega=-\sum_kJ_k^{(3)}\otimes J_k`$ on $`\mathbb R^3\otimes\mathbb R^{16}`$. With $`L_k=iJ^{(3)}_k`$ and $`S_k=iJ_k`$ this is $`\Omega=\sum_kL_kS_k`$. On $`\mathbb R^3\otimes`$(spin $`l`$), at total spin $`j`$, it equals $`\frac12(j(j+1)-l(l+1)-2)`$. So its eigenvalues are
- $`l=0`$: $`0`$,
- $`l=1`$: $`1,-1,-2`$ for $`j=2,1,0`$,
- $`l=2`$: $`2,-1,-3`$ for $`j=3,2,1`$.

Let $`\kappa=\frac{A_s\nu}3P_s-\frac{A_2}6P_q-\frac{A_o}3P_o-\frac{A_e}3P_v`$ and $`K=\Omega(I_3\otimes\kappa)`$. Its blocks are $`K_{ij}=-\sum_k(J_k^{(3)})_{ij}J_k\kappa`$. $`J^{(3)}_k`$ is antisymmetric, so $`K_{ij}=-K_{ji}`$. $`J_k`$ is antisymmetric and commutes with $`\kappa`$, so $`K_{ij}^T=-K_{ij}`$.

With $`M=\frac13I_3\otimes A+K`$, the eigenvalues of $`M`$ are as follows.

| space | total spin and eigenvalue |
|---|---|
| $`\mathbb R^3\otimes(a,b)`$ | $`M=\frac13\mathsf A\succ0`$ |
| $`\mathbb R^3\otimes s`$ | $`j=2`$: $`\frac{A_s}3(1+\nu)`$, $`j=1`$: $`\frac{A_s}3(1-\nu)`$, $`j=0`$: $`\frac{A_s}3(1-2\nu)=\frac\mu3`$ |
| $`\mathbb R^3\otimes q`$ | $`j=3`$: $`0`$, $`j=2`$: $`\frac{A_2}2`$, $`j=1`$: $`\frac{5A_2}6`$ |
| $`\mathbb R^3\otimes o`$ | $`j=2`$: $`0`$, $`j=1`$: $`\frac{2A_o}3`$, $`j=0`$: $`A_o`$ |
| $`\mathbb R^3\otimes v`$ | $`j=2`$: $`0`$, $`j=1`$: $`\frac{2A_e}3`$, $`j=0`$: $`A_e`$ |

All are nonnegative because $`-1\le\nu\le\frac12`$. So $`M\succeq0`$.

Let $`p=\frac32A_2`$ and $`w=\frac35A_s(1+\nu)`$. Then $`p\gt 0`$, $`w\ge0`$ and

```math
p+w=\tfrac32A_2+\tfrac9{10}A_s-\tfrac3{10}\mu=\tfrac3{10}Q .
```

Let $`x=2\mathsf A\,y`$ and $`z=2\mu\,y`$, vectors in the span of $`(a,b)`$. Then $`x+z=2\beta`$. Define $`3Z_i`$ as the matrix obtained from $`B_i`$ by changing the blocks in this way.
- $`\langle\varphi|3Z_i|s_j\rangle=\delta_{ij}\langle\varphi|x\rangle`$ and $`\langle s_j|3Z_i|\varphi\rangle=\delta_{ij}\langle z|\varphi\rangle`$ for $`\varphi\in\mathrm{span}(a,b)`$.
- $`P_q(3Z_i)P_s=\frac{2p}{p+w}P_qB_iP_s`$ and $`P_s(3Z_i)P_q=\frac{2w}{p+w}P_sB_iP_q`$.
- $`P_v(3Z_i)P_o=\frac{2A_e}{A_o+A_e}P_vB_iP_o`$ and $`P_o(3Z_i)P_v=\frac{2A_o}{A_o+A_e}P_oB_iP_v`$.

In each pair the two weights add up to twice the block of $`B_i`$, so the symmetric part of $`3Z_i`$ is $`B_i`$, and $`C_i=3Z_i-B_i`$ is antisymmetric.

**Lemma 4.** The columns of $`Z`$ lie in the range of $`M`$. With $`Y=-Z^TM^+Z`$ ($`M^+`$ the pseudoinverse) one has $`S\succeq0`$ and $`\mathrm{Tr}\,Y=-g(\mu)`$.

*Proof.* If the range condition holds, $`S\succeq0`$ is the Schur complement criterion with $`-Y=Z^TM^+Z`$. We compute $`\mathrm{Tr}\,Z^TM^+Z=\frac19\sum_\varphi\langle3Z\varphi|M^+|3Z\varphi\rangle`$ over an orthonormal basis $`\varphi`$, where $`3Z\varphi=\sum_ie_i\otimes3Z_i\varphi`$. The map $`Z`$ is rotation equivariant, so it sends spin $`l`$ into total spin $`j=l`$.

1. *$`\varphi\in\mathrm{span}(a,b)`$.* $`3Z\varphi=\langle z|\varphi\rangle\sum_ie_i\otimes s_i`$, with squared norm $`3\langle z|\varphi\rangle^2`$. It has $`j=0`$ and eigenvalue $`\mu/3`$. If $`\mu\gt 0`$ the contribution is $`\frac19\cdot3|z|^2\cdot\frac3\mu=|z|^2/\mu=4\mu|y|^2`$. If $`\mu=0`$ then $`z=0`$, the vector is zero, and the contribution is $`0=4\mu|y|^2`$.
2. *$`\varphi=s_j`$, part in $`\mathbb R^3\otimes(a,b)`$.* The vector is $`e_j\otimes x`$. The contribution of the three $`j`$ is $`\frac19\cdot3\cdot3\,x^T\mathsf A^{-1}x=4y^T\mathsf Ay`$.
3. *$`\varphi=s_j`$, part in $`\mathbb R^3\otimes q`$.* It has $`j=1`$ and eigenvalue $`\frac56A_2=\frac59p`$. The sum $`\sum_{ij}|P_qB_is_j|^2`$ equals $`b_2^2\sum_T\sum_{ij}T_{ij}^2=5b_2^2`$, with $`T`$ over an orthonormal basis of the symmetric traceless matrices. The contribution is $`\frac19\cdot\frac{4p^2}{(p+w)^2}\cdot5b_2^2\cdot\frac9{5p}=\frac{4p\,b_2^2}{(p+w)^2}`$.
4. *$`\varphi\in q`$.* The image is in $`\mathbb R^3\otimes s`$ with $`j=2`$ and eigenvalue $`\frac{A_s}3(1+\nu)=\frac59w`$. If $`w\gt 0`$ the contribution is $`\frac{4w\,b_2^2}{(p+w)^2}`$, as in item 3. If $`w=0`$ the vector is zero and the same formula holds.
5. *$`\varphi=o_j`$ and $`\varphi=v_j`$.* $`\sum_{ij}|P_vB_io_j|^2=6b_t^2`$. The images have $`j=1`$ and eigenvalues $`\frac23A_e`$ and $`\frac23A_o`$. The contributions are $`\frac19\cdot\frac{4A_e^2}{(A_o+A_e)^2}\cdot6b_t^2\cdot\frac3{2A_e}=\frac{4A_eb_t^2}{(A_o+A_e)^2}`$ and the same with $`A_o`$. The sum is $`\frac{4b_t^2}{A_o+A_e}`$.

In items 2 and 3 the two parts lie in orthogonal $`M`$-invariant subspaces, so there is no cross term. No nonzero image meets a kernel of $`M`$: the kernels are $`j=3`$ in $`q`$, $`j=2`$ in $`o`$ and $`v`$, and, only when $`\mu=0`$ or $`w=0`$, the spaces treated in items 1 and 4. This is the range condition. Items 1 and 2 add to $`4y^T(\mathsf A+\mu)y=4\beta^Ty`$. Items 3 and 4 add to $`\frac{4b_2^2}{p+w}=\frac{40}3\frac{b_2^2}Q`$. The total is $`g(\mu)`$. $`\square`$

Lemmas 3 and 4 give, for every $`\mu\in[0,3A_s]`$,

```math
R_{\rm NH}\ \ge\ \tfrac13\mathbb E|\theta|^2-g(\mu).\tag{6}
```

## 4. Upper bound: the measurement

**Lemma 5.** Let $`n`$ run over the 12 unit vertices of a regular icosahedron. The averages over these vertices of $`n_i`$, $`n_in_j`$, $`n_in_jn_k`$, $`n_in_jn_kn_l`$ equal the averages over the sphere.

*Proof.* The odd ones vanish by $`n\to-n`$. The even ones are a finite computation with the vertices $`(0,\pm1,\pm\phi)`$ and cyclic permutations, divided by $`\sqrt{1+\phi^2}`$. `verify.py` does it exactly in $`\mathbb Q(\sqrt5)`$. $`\square`$

**The outcomes.** Let $`c\in\mathrm{span}(a,b)`$ be a unit vector, $`c^\perp`$ a unit vector orthogonal to it in that plane, $`0\le\alpha\le1`$, $`0\le\gamma\le5`$, and $`\epsilon,\epsilon'\in\{1,-1\}`$. Put $`T_n=\sqrt{3/2}\,(nn^T-\frac13I)`$, a unit symmetric traceless matrix.
- For each vertex $`n`$, the estimate $`r_sn`$ with element $`\frac1{12}\psi_n\psi_n^T`$, where $`\psi_n=\sqrt\alpha\,c+\sqrt3\,s(n)+\epsilon\sqrt\gamma\,q(T_n)`$.
- For each vertex $`n`$, the estimate $`r_an`$ with element $`\frac18\sum_{e}p_ep_e^T`$, where $`e`$ runs over an orthonormal basis of the plane $`n^\perp`$ and $`p_e=o(e)+\epsilon'v(n\times e)`$.
- The estimate $`0`$ with element $`c^\perp c^{\perp T}+(1-\alpha)cc^T+(1-\frac\gamma5)P_q`$.

**Lemma 6.** These elements are positive semidefinite and sum to the identity.

*Proof.* Positivity is clear. Sum the first family with Lemma 5. The $`c`$ block gives $`\alpha\,cc^T`$. The $`s`$ block gives $`3\cdot\frac13P_s=P_s`$. In the $`q`$ block, for a unit symmetric traceless $`T`$, $`\langle q(T)|q(T_n)\rangle^2=\frac32(n^TTn)^2`$ has mean $`\frac32\cdot\frac2{15}=\frac15`$, so the block is $`\frac\gamma5P_q`$. The $`c`$-$`q`$ block vanishes since $`T_n`$ has mean zero. The $`c`$-$`s`$ and $`s`$-$`q`$ blocks are odd in $`n`$ and vanish. In the second family $`\sum_eo(e)o(e)^T`$ is the projector on $`o(n^\perp)`$, with mean $`\frac23P_o`$, and $`\frac{12}8\cdot\frac23=1`$. The same holds for $`v`$. The cross term $`\sum_eo(e)v(n\times e)^T`$ is linear in $`n`$ and sums to zero. Adding the element at $`0`$ gives $`P_0+P_s+P_q+P_o+P_v=I`$. $`\square`$

**The cost.** An element $`E`$ with estimate $`rn`$ adds $`\frac13[r^2\mathrm{Tr}(EA)-2r\,\mathrm{Tr}(E\,n\cdot B)]`$ to $`\frac13\mathbb E|\theta|^2`$. The best $`r`$ is $`\mathrm{Tr}(E\,n\cdot B)/\mathrm{Tr}(EA)`$, and the gain is $`\frac13[\mathrm{Tr}(E\,n\cdot B)]^2/\mathrm{Tr}(EA)`$. With this choice

```math
r=\frac{\mathbb E[(n\cdot\theta)\,\mathrm{Tr}(E\rho_\theta)]}{\mathbb E[\mathrm{Tr}(E\rho_\theta)]},
```

an average of $`n\cdot\theta`$ with nonnegative weights. So $`|r|\le\varrho`$ and the estimate lies in $`D`$.

- *First family.* By Lemma 2 and $`n^TT_nn=\sqrt{2/3}`$, choosing $`\epsilon b_2=|b_2|`$,

```math
\langle\psi_n|n\cdot B|\psi_n\rangle=2N,\quad N=\sqrt{3\alpha}\,c\cdot\beta+\sqrt{2\gamma}\,|b_2|,\qquad\langle\psi_n|A|\psi_n\rangle=V:=\alpha\,c^T\mathsf Ac+3A_s+\gamma A_2 .
```

The total gain of the 12 outcomes is $`\frac43N^2/V`$.
- *Second family.* $`\langle o(e)|n\cdot B|v(n\times e)\rangle=\pm b_t`$ with the same sign for all unit $`e\perp n`$. Choose $`\epsilon'`$ so that $`\epsilon'`$ times it is $`|b_t|`$. Then $`\sum_e\langle p_e|n\cdot B|p_e\rangle=4|b_t|`$ and $`\sum_e\langle p_e|A|p_e\rangle=2(A_o+A_e)`$. The gain is $`\frac{12}8\cdot\frac13\cdot\frac{16b_t^2}{2(A_o+A_e)}=\frac{4b_t^2}{A_o+A_e}`$, which is the last term of $`g`$.
- The outcome $`0`$ has gain $`0`$.

So the risk of this measurement is

```math
\tfrac13\mathbb E|\theta|^2-\tfrac43\frac{N^2}V-\frac{4b_t^2}{A_o+A_e}.\tag{7}
```

## 5. Equality of the costs

Let $`F(\mu)=|y(\mu)|^2-\frac{10}3\frac{b_2^2}{Q(\mu)^2}`$. Then $`g'(\mu)=-4F(\mu)`$. $`|y(\mu)|^2`$ is nonincreasing and $`1/Q^2`$ increasing, so $`F`$ is nonincreasing and continuous on $`[0,3A_s]`$, and $`g`$ is convex. Exactly one of the following cases applies when they are read in order. In each of them we choose $`\mu,c,\alpha,\gamma`$ and show

```math
\tfrac43\frac{N^2}V=4\Big[\beta^Ty+\frac{10}3\frac{b_2^2}Q\Big].\tag{8}
```

By (6), (7) and $`R_{\rm NH}\le R_{\rm phys}`$ this gives $`R_{\rm phys}\le\frac13\mathbb E|\theta|^2-g(\mu)\le R_{\rm NH}\le R_{\rm phys}`$, so all are equal. By (6) for all $`\mu`$, this $`\mu`$ minimizes $`g`$.

If $`y\ne0`$ let $`c=y/|y|`$, otherwise let $`c`$ be any unit vector. Let $`P=c^T\mathsf Ac+\mu\gt 0`$. From $`\beta=(\mathsf A+\mu)y`$ we get

```math
c\cdot\beta=|y|P,\qquad|y|^2P=y^T(\mathsf A+\mu)y=\beta^Ty .\tag{9}
```

**Case 1: $`F(0)\le0`$. Take $`\mu=0`$, $`\gamma=5`$.** If $`b_2=0`$ then $`y=0`$, $`\beta=0`$, both sides of (8) are zero, and $`\alpha=1`$ works. Let $`b_2\ne0`$. Put $`\kappa=\sqrt{10}|b_2|/Q`$ and $`\sqrt\alpha=\sqrt3|y|/\kappa`$. $`F(0)\le0`$ says exactly $`\alpha\le1`$. Here $`Q=5A_2+3A_s`$, so $`V=\alpha P+Q`$. By (9), $`N=\sqrt{3\alpha}|y|P+\sqrt{10}|b_2|=\kappa\alpha P+\kappa Q=\kappa V`$. So $`\frac43N^2/V=\frac43\kappa^2V=\frac43(3|y|^2P+10b_2^2/Q)`$, which is (8).

**Case 2: $`F(0)\gt 0`$ and $`F(3A_s)\ge0`$. Take $`\mu=3A_s`$, $`\alpha=1`$.** Now $`\beta\ne0`$, so $`y\ne0`$, and $`Q=5A_2`$. Put $`\kappa=\sqrt3|y|`$ and $`\sqrt\gamma=\sqrt2|b_2|/(A_2\kappa)`$. $`F(3A_s)\ge0`$ reads $`|y|^2\ge\frac2{15}b_2^2/A_2^2`$, which says exactly $`\gamma\le5`$. Here $`V=P+\gamma A_2`$. By (9), $`N=\kappa P+\sqrt{2\gamma}|b_2|=\kappa P+\kappa\gamma A_2=\kappa V`$. So $`\frac43N^2/V=\frac43\kappa^2(P+\gamma A_2)=\frac43(3|y|^2P+2b_2^2/A_2)`$. Since $`\frac{10}3b_2^2/(5A_2)=\frac23b_2^2/A_2`$, this is (8).

**Case 3: $`F(0)\gt 0\gt F(3A_s)`$. Take $`\mu`$ with $`F(\mu)=0`$, $`\alpha=1`$, $`\gamma=5`$.** Such $`\mu\in(0,3A_s)`$ exists by continuity. Again $`y\ne0`$. Put $`\kappa=\sqrt3|y|`$. $`F(\mu)=0`$ says $`\kappa=\sqrt{10}|b_2|/Q`$. Here $`V=P+Q`$ because $`P+Q=c^T\mathsf Ac+5A_2+3A_s`$. So $`N=\kappa P+\kappa Q=\kappa V`$ and $`\frac43N^2/V=\frac43\kappa^2(P+Q)=\frac43(3|y|^2P+10b_2^2/Q)`$, which is (8). $`\square`$

**The case $`\lambda=0`$.** Mark the dependence on $`\lambda`$ by an argument. For a fixed feasible pair $`(X,L)`$ the NH objective is continuous in $`\lambda`$, and the feasible set does not depend on $`\lambda`$. So $`\limsup_{\lambda\to0}R_{\rm NH}(\lambda)\le R_{\rm NH}(0)`$. For any measurement with estimates in $`D`$ the risks at $`\lambda`$ and at $`0`$ differ by at most $`\frac43\varrho^2\cdot16\,\sup_\theta\|\rho_\theta(\lambda)-\rho_\theta(0)\|`$, which tends to $`0`$. So $`R_{\rm phys}(\lambda)\to R_{\rm phys}(0)`$. Hence $`R_{\rm phys}(0)=\lim R_{\rm phys}(\lambda)=\lim R_{\rm NH}(\lambda)\le R_{\rm NH}(0)\le R_{\rm phys}(0)`$. This completes the proof of Theorem 1. $`\square`$

## 6. The stated experiment

For $`R=\pi/4`$ and the uniform law, integration by parts gives, with $`k_0=3/R^3`$,

```math
C_2=\tfrac12+\tfrac{k_0}2\Big(\tfrac{R^2}2-\tfrac14\Big),\quad C_4=\tfrac38+k_0\Big(\tfrac{R^2}4-\tfrac18-\tfrac R{64}\Big),
```

```math
T_1=\tfrac{k_0}2\Big(\tfrac{3R^2}4-\tfrac38\Big),\quad T_3=k_0\Big[\tfrac14\Big(\tfrac{3R^2}4-\tfrac38\Big)+\tfrac18\Big(\tfrac{R^3}4-\tfrac{3R}{32}\Big)\Big].
```

Theorem 1 gives the equality. For the value, $`g(\mu)`$ at a rational $`\mu`$ is a rational function of $`\pi`$. `verify.py` evaluates in rational interval arithmetic the lower bound (6) at a rational $`\mu`$ near the root, and the upper bound (7) with $`\alpha=1`$, $`\gamma=5`$ and a rational unit vector $`c`$. Both are valid bounds for any such $`\mu`$ and $`c`$. The two agree to better than $`10^{-60}`$, and they give

```math
R_{\rm NH}=R_{\rm phys}=0.104764107695067939126725015935\ldots
```

Case 3 applies, with $`\mu\approx0.17477695`$ and $`3A_s\approx0.29498205`$. The 25 outcomes are 12 at radius $`r_s\approx0.28138`$, 12 at radius $`r_a\approx0.12060`$ and one at $`0`$. Here $`c\cdot\beta\ge0`$, and both radii are below $`\pi/4`$.

## 7. Remarks

1. Case 2 does occur, for example for a prior on the shell $`|\theta|=0.45\pi`$ at $`\lambda=0.5`$. In a numerical search over priors with at most three shells Case 1 never occurred. The smallest value of $`|y(0)|\,Q(0)\big/\big(\sqrt{10/3}\,|b_2|\big)`$ found was about $`1.5811`$, close to $`\sqrt{5/2}`$, and Case 1 needs a value of at most $`1`$. This is an observation, not a proof, and nothing above depends on it, because Section 5 proves (8) in Case 1 as well. The checker tests the algebra of Case 1 on artificial covariant data $`(A,B)`$.
2. The multipliers $`C_i`$ express that $`X_i`$ is Hermitian. Setting $`C_i=0`$ gives a weaker lower bound and a false gap.
3. The one-use case was known. The project PROMETHEUS phys-00014-p01 (https://github.com/ArtificialZeng/PROMETHEUS/tree/main/projects/phys-00014-p01) proves attainment for one Bell pair, the uniform prior on the ball of radius $`\pi/4`$ and all $`\lambda\in[0,1]`$, with value $`\frac{\pi^2}{80}-4(1-\lambda)^2\big(\frac3{2\pi}-\frac{12}{\pi^3}\big)^2`$. In the present notation this is $`\frac{\pi^2}{80}-4(1-\lambda)^2(T_1/3)^2`$. That project makes no claim for two or more uses. Nothing from it is used in the proof above.
4. $`S`$ is singular, so a numerical eigenvalue cannot certify $`S\succeq0`$. The checker verifies items 1 to 5 of Lemma 4 as exact identities free of the data, and certifies the signs of the eigenvalues of $`M`$ at the exact data of the stated experiment with intervals.
5. The theorem does not say that the relaxation is exact for all models. Counterexamples for other models are known (see `sources.md`). It also does not cover optimized probes, other numbers of uses, or priors that are not rotation invariant.
