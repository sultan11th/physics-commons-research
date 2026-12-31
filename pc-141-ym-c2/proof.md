# Plain Wilson loops of charges with equal centre class have the same string tension at every coupling: the proof

## 1. Setting and statements

**What is not proved.** Nothing here shows that a string tension is positive. The area law for the defining representation of $`SU(2)`$ in three dimensions at weak coupling stays open. The results say that the tension, zero or not, is the same number for all charges of one centre class, for plain rectangular Wilson loops, for static energies and (in the forms of Theorem 4) for the electric flux on a torus.

**Group.** $`G`$ is a compact connected Lie group, $`G\ne1`$, with maximal torus $`T_G`$, character lattice $`X`$, root lattice $`Q\subset X`$ and root system $`\Phi`$. It may have $`U(1)`$ factors. Irreps are labelled by the dominant weights $`\lambda\in X`$, $`d_\lambda=\dim V_\lambda`$. The class $`[\lambda]\in X/Q`$ is the same information as the restriction of $`V_\lambda`$ to the centre of $`G`$. For $`SU(N)`$ it is the N-ality. If $`G`$ is semisimple there are finitely many classes. We fix a Weyl invariant inner product on $`X\otimes\mathbb R`$.

**Slices.** The space-time dimension is $`d\ge3`$ and $`D=d-1\ge2`$. A slice is a product of $`D`$ graphs, each a path with at least 2 sites or a cycle with at least 3 sites. $`E`$ is the set of links. Two different plaquettes share at most one link, and the four sites of a plaquette are distinct.

**Transfer matrix.** The spatial plaquettes have the weight $`e^{\varphi(U_p)}`$, the temporal ones the weight $`f(U_p)`$. Both $`\varphi`$ and $`f\gt 0`$ are real $`C^1`$ class functions on $`G`$ that are invariant under $`g\to g^{-1}`$. On $`L^2(G^E)`$ let $`\mathcal V=-\sum_p\varphi(U_p)`$, let $`K`$ be the product over the links of the convolutions with $`f`$, and

```math
T=e^{-\mathcal V/2}Ke^{-\mathcal V/2}.
```

On matrix coefficients of $`V_\lambda`$ the convolution is the number $`k(\lambda)=c_\lambda/d_\lambda`$ with $`c_\lambda=\int_Gf\,\overline{\chi_\lambda}`$. We assume $`k(\lambda)\gt 0`$ for all $`\lambda`$ and put $`u(\lambda)=\log(k(0)/k(\lambda))\ge0`$. We use these conditions.

- (F) If $`\varphi(wc)=\varphi(w)`$ for all $`w\in G`$, then $`c=1`$.
- (P) The character coefficients of $`e^\varphi`$ are not negative.
- (W) is a growth condition on $`u`$, stated below.

**The level.** For $`\lambda\in X`$ let $`\ell(\lambda)=\max_{\alpha\in\Phi}\langle\lambda,\alpha^\vee\rangle`$ (and 0 if $`\Phi=\emptyset`$). It is a nonnegative integer, invariant under the Weyl group and subadditive, and $`\ell(t\lambda)=t\,\ell(\lambda)`$ for integers $`t\ge0`$. The weights of $`V_\lambda`$ lie in the convex hull of the Weyl orbit of $`\lambda`$, so their level is at most $`\ell(\lambda)`$. The highest weight of a component of $`V_\lambda\otimes V_\mu`$ is a sum of two such weights, so its level is at most $`\ell(\lambda)+\ell(\mu)`$. For $`SU(N)`$ and dominant $`\lambda`$ it is the sum of the Dynkin labels. A dominant weight is called *small* if its level is at most 1. By Lemma 2 each class $`c`$ contains exactly one small weight $`m_c`$.

**Condition (W).** There are constants $`a,a',A\gt 0`$, a nondecreasing function $`w:\mathbb Z_{\ge0}\to[0,\infty)`$ with $`w(0)=0`$ and a function $`z\ge0`$ on $`X/Q`$ such that $`\hat u(\lambda)=u(\lambda)-z([\lambda])`$ satisfies

1. $`\hat u(\lambda)\ge a\,w(\ell(\lambda))-a'`$ for all $`\lambda`$, and $`\hat u(\lambda)\le A\,(w(\ell(\lambda))+1)`$ for all $`\lambda=m_c+2t\rho_0`$ with integers $`t\ge0`$ ($`\rho_0`$ is half the sum of the positive roots),
2. for each integer $`j\ge1`$ there is $`\beta_j`$ with $`w(jt)\le\beta_jw(t)`$ for all $`t`$,
3. $`w(t)/\log t\to\infty`$.

If $`G`$ is semisimple we require in addition $`z=0`$. Lemma 3 shows (W) in these cases.

- *Wilson action, $`G`$ semisimple.* $`f=e^{b\,\mathrm{Re\,Tr}_V}`$ with a faithful unitary representation $`V`$ and any $`b\gt 0`$.
- *Heat kernel, every $`G`$.* $`f`$ is the heat kernel at any time $`\tau\gt 0`$.

For $`\varphi=b'\,\mathrm{Re\,Tr}_V`$ with $`V`$ faithful, $`b'\gt 0`$, and for $`\varphi=\log(\text{heat kernel})`$ the conditions (F) and (P) hold (Lemma 3). So all theorems below apply to the isotropic Wilson action of $`SU(N)`$ and to the heat kernel action of $`U(N)`$, at every coupling. For the Wilson action of groups with a $`U(1)`$ factor only Theorem 2 is proved.

**Sectors and static energies.** A charge assignment $`q`$ gives a finite-dimensional irrep $`q_x`$ to each site $`x`$. The sector $`S(q)`$ is the space of $`\Psi\in L^2(G^E)\otimes\bigotimes_xV_{q_x}`$ with $`\Psi(U^g)=\bigotimes_xq_x(g_x)\Psi(U)`$ for all gauge transformations $`g`$, where $`(U^g)_e=g_xU_eg_y^{-1}`$ for a link $`e`$ from $`x`$ to $`y`$. $`T`$ acts on it as a positive operator of trace class. For $`M\in[1,\infty]`$ let $`\|T\|_{q,M}`$ be the Schatten norm of $`T`$ on $`S(q)`$. $`\Lambda(q)=\|T\|_{q,\infty}`$ is the largest eigenvalue. The *static energy* is $`E(q)=\log(\Lambda(0)/\Lambda(q))`$, and at time extent $`M`$ the static free energy is $`F_M(q)=\log(\|T\|_{0,M}/\|T\|_{q,M})`$, $`F_\infty=E`$.

**Class flows.** A class flow $`\kappa`$ gives a class $`\kappa(e)\in X/Q`$ to each link. Let $`\mathrm{div}\,\kappa(x)`$ be the sum of $`\kappa(e)`$ over the links that start at $`x`$ minus the sum over the links that end at $`x`$, and $`|\kappa|`$ the number of links with $`\kappa(e)\ne0`$.

**Theorem 1 (comparison of static energies).** Let (W) hold and let $`\mathcal R`$ be a finite set of irreps. There is $`C\lt \infty`$, which depends on $`G,d,\varphi,f,\mathcal R`$ only, such that the following holds for all slices.

(a) Let $`q`$ have values in $`\mathcal R`$ and let $`q'`$ be any charge assignment with $`[q_x]=[q'_x]`$ at all sites. Then $`\Lambda(q')\le e^{C\#\{x:q_x\ne q'_x\}}\Lambda(q)`$.

(b) Let $`G`$ be semisimple, let $`q,q'`$ have values in $`\mathcal R`$, and let $`\kappa`$ be a class flow with $`[q_x]-[q'_x]=\mathrm{div}\,\kappa(x)`$ for all $`x`$. Then $`S(q)\ne0`$ exactly when $`S(q')\ne0`$, and in this case for all $`M\in[1,\infty]`$

```math
|F_M(q)-F_M(q')|\le C\big(\#\{x:q_x\ne q'_x\}+|\kappa|\big).
```

**Plain loops.** One direction of the slice is called the $`z`$ direction. For an integer $`R\ge0`$ and a time $`t\ge0`$ let $`W_\rho(R,t)`$ be $`d_\rho^{-1}\chi_\rho`$ of the holonomy around the rectangle with a straight side of $`R`$ links in the $`z`$ direction and $`t`$ time steps, without any decoration. $`\langle\cdot\rangle`$ is the expectation at infinite time extent.

**Thermodynamic limits.** Let $`X_n=\prod_i\mathbb Z/N_{n,i}`$ be tori with even sides that all tend to infinity. A *limit state* is a limit of the expectations $`\langle\cdot\rangle_{X_n}`$ of all gauge invariant local functions along a subsequence. The time extent goes to infinity first, on each slice. Every sequence of tori has such a subsequence.

**Theorem 2 (plain loops see the static energy up to a factor two in the distance).** Let $`G`$ be any compact connected Lie group, $`k\gt 0`$, and let (F) hold. (W) is not needed.

(a) *Finite slices.* Let the slice be $`\{-n,\dots,n\}\times Y`$ where $`Y`$ is a product of $`D-1`$ cycles with at least 3 sites. Let $`1\le a\le n`$ and let $`x_0=(-a,y_0)`$. Then $`V_\rho(2a)=-\lim_t\frac1t\log\langle W_\rho(2a,t)\rangle`$, for the loop with the static sides at $`(\pm a,y_0)`$, satisfies

```math
V_\rho(2a)\le2E(q)
```

for every charge assignment $`q`$ with $`q_{x_0}=\rho`$ and $`q_x=0`$ at all other sites with $`z\lt 0`$. The charges at $`z\ge0`$ are arbitrary.

(b) *Limit states.* The same holds for every limit state, with the static energy $`E^\infty(q)`$ of Section 7 (the lowest energy of local excitations with the charges $`q`$).

In particular the charge $`\rho^*`$ may sit at distance $`a`$ from $`x_0`$. So the plain loop of width $`2a`$ costs at most twice the optimal energy at distance $`a`$, whatever the overlap of the straight string with the optimal state is.

**Theorem 3 (one string tension for each class).** Let (W), (F) and (P) hold, and let $`\langle\cdot\rangle`$ be a limit state. For each class $`c\in X/Q`$ there is a number $`\sigma(c)\in[0,\infty)`$ such that for every irrep $`\rho`$ of class $`c`$

(a) $`0\le\langle W_\rho(R,T)\rangle\le e^{-\sigma(c)RT}`$ for all integers $`R,T\ge1`$, with no perimeter term and no other constant,

(b) $`-\frac1{RT}\log\langle W_\rho(R,T)\rangle\to\sigma(c)`$ when $`R,T\to\infty`$ in any way,

(c) $`\sigma(c)=\lim_RV_\rho(R)/R=\lim_RE^\infty(\rho,R)/R`$, where $`V_\rho(R)=-\lim_T\frac1T\log\langle W_\rho(R,T)\rangle`$ and $`E^\infty(\rho,R)`$ is the static energy of $`\rho,\rho^*`$ at distance $`R`$ in the $`z`$ direction,

(d) if $`[\rho]=[\rho']`$ then $`V_{\rho'}(2a)\le2V_\rho(a)+4C`$ for all $`a\ge1`$, with the constant $`C`$ of Theorem 1 for $`\mathcal R=\{\rho',\rho'^*\}`$. If $`\rho'`$ has class zero, then $`V_{\rho'}\le4C`$ at all distances, so $`\sigma(0)=0`$.

*Consequence.* An area law $`\langle W_\rho(R,T)\rangle\le C_0e^{c_0(R+T)-c_1RT}`$ with $`c_1\gt 0`$ for one irrep $`\rho`$ implies $`\langle W_{\rho'}(R,T)\rangle\le e^{-c_1RT}`$ for all irreps $`\rho'`$ of the same class and all $`R,T`$. For $`SU(2)`$ the area laws of all half-integer spins are equivalent, with the same tension.

**Flux energies.** On a slice with a cycle of $`N`$ sites in the $`z`$ direction the class of the flux through a section $`z\to z+1`$ is conserved by $`T`$. Let $`\Lambda(0,c)`$ be the largest eigenvalue on the vectors of $`S(0)`$ with the flux class $`c`$ through each section, and $`e(c)=\log(\Lambda(0)/\Lambda(0,c))`$. This is the energy of 't Hooft's electric flux.

**Theorem 4 (static tension and flux tension).** Part (a) is a transfer matrix form of a known inequality (see Section 11). Part (b) is the new part.

(a) Let (W) and (P) hold. There is $`C\lt \infty`$, which depends on $`G,d,\varphi,f`$ only, such that on every slice with a cycle of even length $`N\ge4`$ in the $`z`$ direction

```math
\langle W_\rho(R,T)\rangle\le\exp\Big(-\frac{RT}N\,\big(e([\rho])-C\big)\Big)\qquad(1\le R\le N,\ T\ge1).
```

Hence $`\sigma(c)\ge\limsup_ne_n(c)/N_n`$ in each limit state of tori with sides $`N_n`$ in the $`z`$ direction, if (F) holds too.

(b) Let $`G`$ be semisimple, let (W) and (F) hold, and fix a product $`Y`$ of $`D-1`$ cycles with at least 3 sites. For each class $`c`$ the limit $`\sigma_Y(c)=\lim_{N\to\infty}e_{N,Y}(c)/N`$ over the tori $`\mathbb Z/N\times Y`$ exists. On the slices $`\{-n,\dots,n\}\times Y`$ the static energies $`E_n`$ and the rates $`V_{n}`$ of the plain loops of every $`\rho`$ of class $`c`$ satisfy, uniformly in $`n\ge a`$,

```math
\lim_{a\to\infty}\frac{E_n(\rho\text{ at }-a,\ \rho^*\text{ at }a)}{2a}=\lim_{a\to\infty}\frac{V_n(\rho,2a)}{2a}=\sigma_Y(c).
```

**Theorem 5 (an explicit constant for SU(2)).** Let $`G=SU(2)`$ with the Wilson action $`\varphi=b\,\mathrm{Tr}`$, $`f=e^\varphi`$ of the defining representation, let the slice be a torus, and write irreps as $`n=2J`$. Put

```math
\Gamma=2(2D)^2e^{8bD(D-1)},\qquad C_2=\log\big[2^9(2D)^{16}(1+(K+3)/b)^8\big]+56\,b\,D(D-1),
```

where $`K\ge\max(2,b\sqrt\Gamma)`$ is an integer that is at least every label of $`q,q'`$. If $`q`$ and $`q'`$ differ at one site only, by $`n\to n\pm2`$, then $`|E(q)-E(q')|\le C_2`$. For $`d=3`$, $`b=1`$ and charges of spin at most $`3/2`$ this gives 218.3.

**Proposition 1 ($`d\ge3`$ is needed).** Let $`d=2`$, let $`G`$ be semisimple and let (W) hold. For every irrep $`\rho\ne0`$ of class zero the static energy of $`\rho,\rho^*`$ at distance $`R`$ on a sufficiently long ring is $`R\,u(\rho)`$ with $`u(\rho)\gt 0`$. For $`SU(2)`$ with the Wilson action the energies of spin $`3/2`$ and spin $`1/2`$ differ by an amount that grows linearly in $`R`$.

**Proposition 2 (plaquettes that join the two sides of a site are needed).** Let the slice be replaced by the chain with the sites $`0,\dots,L`$ in which neighbours $`i,i+1`$ are joined by two links with one plaquette term $`\varphi(U_{e_i}U_{e'_i}^{-1})`$. Then Theorem 1 holds with the constant for $`D=2`$, but the rate of the plain line of $`\rho`$ is exactly $`R\,e_\rho`$ with a number $`e_\rho`$. If $`G`$ is not a torus, $`e_\rho`$ is not a function of the class of $`\rho`$ alone.

`verify.py` finds $`e_{3/2}=3.3243`$ and a static growth of $`0.8712`$ per step for $`SU(2)`$ at $`b=0.7`$ (rounded floating point values). So the gap between plain loops and static energies is a real phenomenon, and Theorem 2 needs the plaquettes of a true slice.

## 2. The comparison lemma

**Peter-Weyl form.** For each link $`L^2(G)=\bigoplus_\lambda V_\lambda\otimes V_\lambda^*`$, where one factor belongs to the start of the link and the other one to its end. So $`S(q)`$ is the orthogonal sum over the labellings $`r:E\to\{\text{irreps}\}`$ of the spaces $`\bigotimes_xI_x(r,q)`$. Here $`I_x(r,q)`$ is the space of invariants in the product of $`V_{r_e}`$ for the links that start at $`x`$, of $`V_{r_e}^*`$ for the links that end at $`x`$, and of $`V_{q_x}^*`$ (orientations are named so that this holds). $`K`$ is the number $`\prod_ek(r_e)`$ on the summand $`r`$. We call $`(r,q)`$ *allowed at $`x`$* when $`I_x(r,q)\ne0`$. The centre acts trivially on an invariant vector, so then

```math
\mathrm{div}[r](x)=[q_x].\tag{1}
```

**Operators.** Let $`W`$ be a set of sites, $`B`$ the set of all links that touch $`W`$, and let $`q=q'`$ off $`W`$. Let $`r`$ and $`r'`$ be labellings of $`B`$ that differ only on links with both ends in $`W`$, such that $`(r,q')`$ and $`(r',q)`$ are allowed at all $`x\in W`$. Choose a unit vector $`m'\in\bigotimes_{x\in W}I_x(r',q)`$ and an orthonormal basis $`m_j`$ of $`\bigotimes_{x\in W}I_x(r,q')`$. In the block $`r`$ the space $`L^2(G^B)\otimes\bigotimes_{x\in W}V_{q'_x}`$ (or its dual) is the tensor product over $`x\in W`$ of the product $`M_x(r)`$ of all factors that belong to $`x`$, times the factors of the links of $`B`$ at sites off $`W`$. All links at $`x\in W`$ are in $`B`$, so $`I_x(r,q')\subset M_x(r)`$. The links whose labels change have both ends in $`W`$, so the factors off $`W`$ are the same spaces for $`r`$ and $`r'`$. Let $`D_{r,j}`$ be $`|m'\rangle\langle m_j|`$ on the factors at $`W`$, the identity on the factors off $`W`$, and zero on the other blocks. This operator acts on the links of $`B`$ and on the charge spaces at $`W`$ only. So it commutes with every function of the links off $`B`$ and with the convolutions on these links. It maps invariants to invariants at the sites of $`W`$ and commutes with the gauge group elsewhere. So it maps $`S(q')`$ to $`S(q)`$. $`D_{r,j}^*D_{r,j}`$ is the projection onto $`m_j`$ inside the block $`r`$, it commutes with $`K`$, and

```math
D_{r,j}^*KD_{r,j}=\frac{k(r')}{k(r)}\,K\,D_{r,j}^*D_{r,j},\qquad k(r)=\prod_{e\in B}k(r_e).
```

**Lemma 1.** Let a countable family of such operators $`D_i:S(q')\to S(q)`$ be given, $`i=(W_i,r,r',j)`$, with $`\sum_iD_i^*D_i=1`$ on $`S(q')`$. Let $`w_i=k(r)/k(r')`$, let $`B_i`$ be the set of links that touch $`W_i`$, and let $`\mathcal V_i`$ be the part of $`\mathcal V`$ from the plaquettes with a link in $`B_i`$.

(a) If $`\Sigma=\sum_iw_ie^{\mathrm{osc}\mathcal V_i}\lt \infty`$, then $`\|T\|_{q',M}\le\Sigma\,\|T\|_{q,M}`$ for all $`M\in[1,\infty]`$.

(b) Suppose that the indices are divided into classes $`\gamma`$, that $`W_i=W_\gamma`$ for $`i\in\gamma`$, and that $`w_i\le w_\gamma`$ for $`i\in\gamma`$. Then $`\Lambda(q')\le\Lambda(q)\sum_\gamma w_\gamma e^{\mathrm{osc}\mathcal V_\gamma}`$.

*Proof.* Put $`O_i=e^{\mathcal V_i/2}D_ie^{-\mathcal V_i/2}`$. $`\mathcal V_i`$ is gauge invariant, so $`O_i`$ maps $`S(q')`$ to $`S(q)`$. $`D_i`$ commutes with $`\mathcal V-\mathcal V_i`$. Hence $`e^{-\mathcal V/2}O_i=D_ie^{-\mathcal V/2}`$ and

```math
w_iO_i^*TO_i=e^{-\mathcal V/2}w_iD_i^*KD_ie^{-\mathcal V/2}=e^{-\mathcal V/2}KD_i^*D_ie^{-\mathcal V/2},\qquad\sum_iw_iO_i^*TO_i=T\ \text{ on }S(q').\tag{2}
```

The terms are positive, so the sum converges strongly.

(a) $`\|O_i\|^2\le e^{\mathrm{osc}\mathcal V_i}`$, since $`\|D_i\|\le1`$. The Schatten norms satisfy the triangle inequality and $`\|ABC\|_M\le\|A\|\|B\|_M\|C\|`$. So the series in (2) converges absolutely in the Schatten norm, its sum is $`T`$, and $`\|T\|_{q',M}\le\sum_iw_i\|O_i\|^2\|T\|_{q,M}\le\Sigma\|T\|_{q,M}`$.

(b) For $`\Psi\in S(q')`$, $`\langle\Psi,T\Psi\rangle=\sum_iw_i\langle O_i\Psi,TO_i\Psi\rangle\le\Lambda(q)\sum_\gamma w_\gamma\sum_{i\in\gamma}|O_i\Psi|^2`$. For $`i\in\gamma`$ we have $`D_i^*e^{\mathcal V_\gamma}D_i\le e^{\sup\mathcal V_\gamma}D_i^*D_i`$, and $`\sum_{i\in\gamma}D_i^*D_i\le1`$. So $`\sum_{i\in\gamma}|O_i\Psi|^2\le e^{\sup\mathcal V_\gamma}|e^{-\mathcal V_\gamma/2}\Psi|^2\le e^{\mathrm{osc}\mathcal V_\gamma}|\Psi|^2`$. $`T\ge0`$, so its norm is the supremum of the quadratic form. $`\square`$

Only the existence of an allowed $`r'`$ and the ratio $`k(r)/k(r')`$ enter. Matrix elements of the plaquette terms never do. (a) needs a sum over all labels and basis vectors, and it controls all traces. (b) avoids this sum, and we use it for all statements about largest eigenvalues.

## 3. Irreps

**Lemma 2 (small irreps).** A dominant $`m\in X`$ is small if $`\ell(m)\le1`$.
(a) Each class in $`X/Q`$ contains exactly one small weight. We write $`m_c`$ for the one in the class $`c`$. Then $`m_0=0`$ and $`(m_c)^*=m_{-c}`$.
(b) If $`\delta\in X`$ has $`|\langle\delta,\alpha^\vee\rangle|\le1`$ for all roots $`\alpha`$, then $`\delta`$ is a weight of $`V_\lambda`$ for every irrep $`\lambda`$ with $`[\lambda]=[\delta]`$. This applies to $`\delta=m_c-m_{c'}`$ for all $`c,c'`$.

*Proof.* *Existence.* Let $`\lambda`$ be dominant in the given class and let $`\mu`$ be a weight of $`V_\lambda`$ of the smallest length. By Weyl invariance we may take $`\mu`$ dominant. If $`n=\langle\mu,\alpha^\vee\rangle\ge2`$ for a root $`\alpha`$, then $`\mu-\alpha`$ lies on the root string between $`\mu`$ and $`\mu-n\alpha`$. So it is a weight of $`V_\lambda`$, and $`|\mu-\alpha|^2=|\mu|^2-(n-1)|\alpha|^2\lt |\mu|^2`$, a contradiction. So $`\mu`$ is small. This shows that every $`V_\lambda`$ has a small dominant weight, and it has the class of $`\lambda`$.

*A weight $`\nu\in Q`$ with $`\langle\nu,\alpha^\vee\rangle\le1`$ for all roots is 0.* Suppose $`\nu\ne0`$. Write $`\nu=\beta_1+\dots+\beta_s`$ with roots $`\beta_i`$ and $`s\ge1`$ as small as possible. Then $`(\beta_i,\beta_j)\ge0`$ for $`i\ne j`$, because for a negative product $`\beta_i+\beta_j`$ is a root or 0 and $`s`$ could be lowered. So $`\langle\nu,\beta_1^\vee\rangle\ge2`$, a contradiction.

*Uniqueness.* If $`m,m'`$ are small in the same class, then for each positive root $`\langle m,\alpha^\vee\rangle`$ and $`\langle m',\alpha^\vee\rangle`$ are 0 or 1. So $`\nu=m-m'\in Q`$ satisfies the condition just treated, and $`\nu=0`$. The weight 0 is small. The dual of a small irrep is small. This proves (a).

(b) The dominant conjugate $`\delta^+`$ of $`\delta`$ is small and has the class of $`\delta`$. By the existence proof $`V_\lambda`$ has a small dominant weight in the class of $`\lambda`$, and by uniqueness this is $`\delta^+`$. Weights of $`V_\lambda`$ are Weyl invariant. For $`\delta=m_c-m_{c'}`$ the pairings with positive coroots are differences of two numbers in $`\{0,1\}`$. $`\square`$

Let $`\rho_0`$ be half the sum of the positive roots. $`2\rho_0\in Q`$, $`\langle\rho_0,\alpha_i^\vee\rangle=1`$ for the simple roots, and $`\rho_0^*=\rho_0`$. Put $`H=\ell(\rho_0)`$. For $`SU(N)`$, $`H=N-1`$.

**Lemma 3 (the conditions).** (a) Let $`G`$ be semisimple and $`f=e^{b\mathrm{Re\,Tr}_V}`$ with $`V`$ faithful, $`v=\dim V`$, $`b\gt 0`$. For $`\lambda\ne0`$ let $`s(\lambda)`$ be the least $`n`$ such that $`V_\lambda`$ occurs in $`(V\oplus V^*)^{\otimes n}`$, and $`s(0)=0`$. Let $`\ell_V`$ be the largest level of a component of $`V`$, and let $`\kappa_0\ge1`$ be an integer with $`s(\lambda)\le\kappa_0\ell(\lambda)`$ for all $`\lambda`$. Such a number exists. Then $`a\,w(\ell(\lambda))-a'\le u(\lambda)\le A(w(\ell(\lambda))+1)`$ for all $`\lambda`$, so (W) holds with $`z=0`$, $`w(t)=t\log(1+t)`$, $`\beta_j=j(1+\log_2j)`$,

```math
a=\frac1{4\ell_V},\quad a'=\frac1{2\ell_V}+\frac{\ell_V}{4e}+\frac{e(bv)^2}2+bv,\quad A=\max\Big\{bv,\ \kappa_0\Big(1+\frac{\log\kappa_0+\log^+(4v/b)}{\log2}\Big)\Big\}.
```

(b) If $`f`$ is the heat kernel of $`G`$ at time $`\tau\gt 0`$ for a bi-invariant metric, then (W) holds with $`w(t)=t^2`$, with $`z=0`$ if $`G`$ is semisimple and with $`z(c)=u(m_c)`$ in general.

(c) (F) and (P) hold for $`\varphi=b'\,\mathrm{Re\,Tr}_V`$, $`V`$ faithful, $`b'\gt 0`$, and for $`\varphi=\log h`$ with a heat kernel $`h`$.

*Proof.* (a) *Existence of $`\kappa_0`$.* As $`V`$ is faithful, every irrep occurs in some $`(V\oplus V^*)^{\otimes n}`$. The monoid of dominant weights in $`X`$ is finitely generated (Gordan). Let $`g_1,\dots,g_k`$ be generators and $`\lambda=\sum a_ig_i`$. Then $`V_\lambda\subset\bigotimes V_{g_i}^{\otimes a_i}`$, so $`s(\lambda)\le\max_is(g_i)\cdot\sum a_i`$. Every Dynkin label is at most $`\ell(\lambda)`$, and each generator has a positive Dynkin label. So $`\sum a_i`$ is at most the sum of the labels of $`\lambda`$, which is at most $`\mathrm{rank}(G)\,\ell(\lambda)`$.

*Two bounds for $`k`$.* Every weight of $`(V\oplus V^*)^{\otimes n}`$ has level at most $`n\ell_V`$, so $`s\ge\ell/\ell_V`$. Expand

```math
c_\lambda=\sum_{n\ge s}\frac{(b/2)^n}{n!}\big[(V\oplus V^*)^{\otimes n}:\lambda\big].
```

All terms are nonnegative and the term $`n=s`$ is positive. The multiplicity is at most $`(2v)^n/d_\lambda`$, and $`(s+j)!\ge s!j!`$. So $`k(\lambda)\le(bv)^se^{bv}/s!`$. The term $`n=s`$ and $`d_\lambda\le(2v)^s`$ give $`k(\lambda)\ge(b/4v)^s/s!`$. Also $`1\le k(0)\le e^{bv}`$.

*Lower bound for $`u`$.* $`s!\ge(s/e)^s`$ gives $`u\ge s\log s-\gamma s-bv`$ with $`\gamma=1+\log(bv)`$ and $`0\log0=0`$. The minimum of $`\frac12s\log s-\gamma s`$ over $`s\gt 0`$ is $`-\frac12e^{2\gamma-1}=-\frac e2(bv)^2`$. So $`u\ge\frac12s\log s-\frac e2(bv)^2-bv`$. With $`x=\ell/\ell_V\le s`$ we have $`s\log s\ge x\log x`$ (for $`x\lt 1`$ the right side is at most 0, for $`x\ge1`$ the function increases). Next $`\ell\log\ell\ge\ell\log(1+\ell)-1`$ and $`\frac12\ell\log(1+\ell)-\ell\log\ell_V\ge-\ell_V^2/(2e)`$ by the same minimum. So $`x\log x\ge\frac1{\ell_V}\big(\frac12w(\ell)-1-\frac{\ell_V^2}{2e}\big)`$. This gives $`a`$ and $`a'`$.

*Upper bound.* $`u\le bv+s\log^+(4v/b)+s\log s`$. Insert $`s\le\kappa_0\ell`$, $`\log(\kappa_0\ell)\le\log\kappa_0+\log(1+\ell)`$ and $`\ell\le w(\ell)/\log2`$ for $`\ell\ge1`$.

*Doubling.* For $`t\ge1`$, $`w(jt)\le jt(\log j+\log(1+t))\le j(1+\log j/\log2)w(t)`$. Condition 3 is clear.

(b) The metric gives a Weyl invariant inner product on $`X\otimes\mathbb R`$, and $`k(\lambda)=e^{-\tau C(\lambda)}`$ with $`C(\lambda)=(\lambda,\lambda+2\rho_0)`$. Split $`\lambda=\lambda_z+\lambda_s`$ into the part orthogonal to all roots and the part in the span of the roots. Then $`C(\lambda)=|\lambda_z|^2+C(\lambda_s)`$, and $`\lambda_z`$ depends only on the class, because roots have no such part. So $`u(\lambda)-u(m_{[\lambda]})=\tau\big(C(\lambda_s)-C((m_{[\lambda]})_s)\big)`$. The vector $`(m_c)_s`$ is fixed by its pairings with the simple coroots, which are 0 or 1. So $`C((m_c)_s)`$ takes finitely many values. On dominant $`\lambda_s`$ the level is comparable with the length, so $`C(\lambda_s)`$ lies between two positive multiples of $`\ell^2`$ (use $`\ell\le\ell^2`$ for the linear term). This gives condition 1 with $`z(c)=u(m_c)`$. If $`G`$ is semisimple, then $`\lambda=\lambda_s`$ and the same bounds hold with $`z=0`$. Conditions 2 and 3 are clear for $`w(t)=t^2`$. The heat kernel is positive and smooth.

(c) *Traces.* Let $`\mathrm{Re\,Tr}_V(wc)=\mathrm{Re\,Tr}_V(w)`$ for all $`w`$. With $`w=1`$ this gives $`\mathrm{Re\,Tr}_V(c)=\dim V`$. The eigenvalues of $`V(c)`$ have modulus 1, so $`V(c)=1`$ and $`c=1`$. The expansion of $`e^{b'\mathrm{Re\,Tr}_V}`$ in tensor powers of $`V\oplus V^*`$ has nonnegative coefficients. *Heat kernels.* $`h=\sum_\lambda d_\lambda e^{-\tau C(\lambda)}\chi_\lambda`$ has positive coefficients. $`h(c)=h(1)`$ forces $`\chi_\lambda(c)=d_\lambda`$ for all $`\lambda`$, so $`c`$ acts trivially in all irreps and $`c=1`$. $`\square`$

**Lemma 4 (site lemma).** Let $`c,c'`$ be classes and $`\lambda_1,\dots,\lambda_k`$ irreps with $`c+c'+\sum[\lambda_i]=0`$, and let $`t\ge\frac12\sum\ell(\lambda_i)`$ be an integer. Then $`V_{m_c+2t\rho_0}\otimes V_{m_{c'}+2t\rho_0}\otimes V_{\lambda_1}\otimes\dots\otimes V_{\lambda_k}`$ has a nonzero invariant vector.

*Proof.* Let $`V_\eta`$ be a component of $`\bigotimes V_{\lambda_i}`$ (the trivial irrep if $`k=0`$). Then $`\ell(\eta)\le\sum\ell(\lambda_i)\le2t`$ and $`[\eta]=-c-c'`$. Let $`\mu=m_c+2t\rho_0`$. For each weight $`\kappa`$ of $`V_\eta`$ and each simple root, $`\langle\mu+\kappa,\alpha_i^\vee\rangle\ge2t-\ell(\eta)\ge0`$. So all $`\mu+\kappa`$ are dominant. By the Weyl character formula and the invariance of the weights of $`V_\eta`$,

```math
\chi_\mu\chi_\eta=\sum_\kappa\mathrm{mult}_\eta(\kappa)\,\chi_{\mu+\kappa}.
```

So $`V_{\mu+\kappa}\subset V_\mu\otimes V_\eta`$ for each weight $`\kappa`$ of $`V_\eta`$. The dual of $`m_{c'}+2t\rho_0`$ is $`m_{-c'}+2t\rho_0=\mu+\delta`$ with $`\delta=m_{-c'}-m_c`$. The class of $`\delta`$ is $`-c'-c=[\eta]`$. By Lemma 2(b) $`\delta`$ is a weight of $`V_\eta`$. So $`(V_{m_{c'}+2t\rho_0})^*\subset V_\mu\otimes V_\eta`$. $`\square`$

**Lemma 5 (sum rule).** If $`\bigotimes_{i=1}^nV_{\lambda_i}`$ and $`\bigotimes_{i=1}^nV_{\lambda'_i}`$ have nonzero invariant vectors, so has $`\bigotimes_{i=1}^nV_{\lambda_i+\lambda'_i}`$.

*Proof.* Let $`z,z'`$ be invariant vectors and let $`h_\lambda\in V_\lambda`$ be a highest weight vector. The function $`\phi(g_1,\dots,g_n)=\langle z,\bigotimes g_ih_{\lambda_i}\rangle`$ on $`G^n`$ is real analytic. It is not zero, because the vectors $`gh_\lambda`$ span $`V_\lambda`$. The same holds for $`\phi'`$. $`G^n`$ is connected, so $`\phi\phi'\ne0`$. Now $`\phi\phi'=\langle z\otimes z',\bigotimes g_i(h_{\lambda_i}\otimes h_{\lambda'_i})\rangle`$, and $`h_{\lambda_i}\otimes h_{\lambda'_i}`$ is a highest weight vector of a copy of $`V_{\lambda_i+\lambda'_i}`$ in $`V_{\lambda_i}\otimes V_{\lambda'_i}`$. So the projection of $`z\otimes z'`$ to the product of these copies is not zero, and it is invariant. $`\square`$

## 4. Filling a cube

For a site $`o`$ and $`n\ge1`$ let $`W_n`$ be the set of sites whose distance to $`o`$ is at most $`n`$ in each of the $`D`$ factors of the slice. In each factor this is a path with at least 2 sites or the whole cycle. So

- (G1) $`|W_n|\le(2n+1)^D`$, and $`W_n`$ is the whole slice for large $`n`$,
- (G2) every $`x\in W_n`$ lies on a plaquette $`p_x`$ whose four sites are in $`W_n`$. (Take two of the $`D\ge2`$ factors and a neighbour of $`x`$ inside $`W_n`$ in each of them.)
- (G3) $`W_n`$ contains all neighbours of $`o`$, and a neighbour of $`W_n`$ is in $`W_{n+1}`$.

For a set $`W`$ of sites let $`E(W)`$ be the set of links with both ends in $`W`$ and $`\partial W`$ the set of links with exactly one end in $`W`$.

**Lemma 6 (filling).** Let $`W=W_n`$, let $`r`$ be a labelling and let $`q`$ be an assignment with values in $`\mathcal R`$ and $`q'`$ any assignment. Let $`\kappa`$ be a class flow that vanishes off $`E(W)`$. Suppose that (1) holds for $`(r,q')`$ at all $`x\in W`$ and that $`[q_x]-[q'_x]=\mathrm{div}\,\kappa(x)`$. Let $`\ell_{\mathcal R}`$ be the largest level in $`\mathcal R`$. For $`x\in W`$ put

```math
t_x=\Big\lceil\tfrac12\Big(\sum_{e\in\partial W,\,e\ni x}\ell(r_e)+\ell_{\mathcal R}+2D\Big)\Big\rceil,\qquad N_e=\sum_{x\in W:\ e\in p_x}t_x.
```

Then the labelling $`r'`$ with $`r'_e=m_{[r_e]+\kappa(e)}+2N_e\rho_0`$ for $`e\in E(W)`$ and $`r'_e=r_e`$ for all other links is allowed with $`q`$ at every $`x\in W`$.

*Proof.* Fix $`x\in W`$, and let $`\epsilon,\epsilon'`$ be the two links of $`p_x`$ at $`x`$. Small irreps, $`\rho_0`$ and the site lemma are compatible with duals, so the orientation of a link only replaces a class by its negative. Consider the labels at $`x`$ (one for each link at $`x`$ and the charge)

- (i) $`m_{[r_e]+\kappa(e)}+2t_x\rho_0`$ on $`\epsilon,\epsilon'`$, $`m_{[r_e]+\kappa(e)}`$ on the other links of $`E(W)`$ at $`x`$, $`r_e`$ on the links of $`\partial W`$ at $`x`$, and $`q_x`$ for the charge,
- (ii) for each $`y\in W`$, $`y\ne x`$, with $`x\in p_y`$: $`2t_y\rho_0`$ on the two links of $`p_y`$ at $`x`$, and 0 on all other links and for the charge.

In (i) the sum of the classes is $`\mathrm{div}([r]+\kappa)(x)-[q_x]=[q'_x]+\mathrm{div}\,\kappa(x)-[q_x]=0`$. The irreps other than the two on $`\epsilon,\epsilon'`$ have levels with sum at most $`2D+\sum_{\partial W}\ell(r_e)+\ell_{\mathcal R}\le2t_x`$. So Lemma 4 applies. In (ii) there is an invariant, since $`2t_y\rho_0`$ is self-dual. By Lemma 5 the sum of all these labels has an invariant. The sum is $`r'`$ at $`x`$ with the charge $`q_x`$. $`\square`$

**Cost.** Let $`U(F)=\sum_{e\in F}w(\ell(r_e))`$ for a set $`F`$ of links.

**Lemma 7.** In the situation of Lemma 6 let $`\kappa=0`$ or let $`G`$ be semisimple. Then

```math
\sum_{e\in E(W)}\big(u(r'_e)-u(r_e)\big)\le-a\,U(E(W))+C_1\,U(\partial W)+C_2'|W|,
```

with $`P=4D-2`$, $`J=2DP`$, $`c_1=1+2HP(\ell_{\mathcal R}+2D)`$ and

```math
C_1=4A\,\beta_{2H(J+1)},\qquad C_2'=D\big(A(1+w((J+1)c_1))+a'\big).
```

*Proof.* A plaquette that contains the link $`e`$ has the two ends of $`e`$ and two more sites, and there are at most $`2(D-1)`$ such plaquettes. So at most $`2+4(D-1)=P`$ sites $`x`$ have $`e\in p_x`$. Since $`\lceil s/2\rceil\le s`$ for integers $`s\geq0`$, $`t_x\le\sum_{\partial W\ni e'\ni x}\ell(r_{e'})+\ell_{\mathcal R}+2D`$. So

```math
\ell(r'_e)\le1+2HN_e\le c_1+2H\sum_{x:e\in p_x}\ \sum_{e'\in\partial W,e'\ni x}\ell(r_{e'}).
```

The double sum has at most $`J`$ terms. A sum of $`J+1`$ terms is at most $`J+1`$ times the largest one, and $`w`$ is nondecreasing and nonnegative. So

```math
w(\ell(r'_e))\le w((J+1)c_1)+\beta_{2H(J+1)}\sum_{x:e\in p_x}\ \sum_{e'\in\partial W,e'\ni x}w(\ell(r_{e'})).
```

Sum over $`e\in E(W)`$. Each $`e'\in\partial W`$ has one end $`x`$ in $`W`$, and $`p_x`$ has four links. So $`U(\partial W)`$ appears at most four times. Moreover $`|E(W)|\le D|W|`$. By (W), $`\hat u(r'_e)\le A(w(\ell(r'_e))+1)`$ and $`\hat u(r_e)\ge aw(\ell(r_e))-a'`$. If $`\kappa=0`$, then $`r'_e`$ and $`r_e`$ have the same class, and if $`G`$ is semisimple, then $`z=0`$. So $`u(r'_e)-u(r_e)=\hat u(r'_e)-\hat u(r_e)`$ in both cases. $`\square`$

## 5. The stopping radius and the proof of Theorem 1

**One step.** Let $`q`$ have values in $`\mathcal R`$. Suppose that either

- (A) $`\kappa=0`$, $`[q_x]=[q'_x]`$ for all $`x`$, and $`P=\{x:q_x\ne q'_x\}`$ has $`s\ge1`$ elements, or
- (B) $`G`$ is semisimple, $`q'`$ and $`q`$ differ at most at the two ends $`o,y`$ of a link $`e_0`$, and $`[q]-[q']=\mathrm{div}\,\kappa`$ with $`\kappa`$ zero off $`e_0`$. In this case put $`P=\{o\}`$ and $`s=1`$.

For $`n\ge1`$ let $`W_n=\bigcup_{o\in P}W_n(o)`$ be the union of the cubes of Section 4. The properties (G2) and (G3) hold for this union (with "all neighbours of $`P`$" in (G3)), (G1) becomes $`|W_n|\le s(2n+1)^D`$, and Lemmas 6 and 7 use (G2) and local counts only. So they hold for $`W_n`$. In case (B) the link $`e_0`$ is in $`E(W_n)`$ for all $`n\ge1`$. The irreps $`q'_x`$, $`x\in P`$, are arbitrary in (A).

*The radius.* We may lower $`a`$, so let $`a\le2`$. Put $`\varepsilon=\frac a{4(C_1+1)}`$ and $`Z_n(r)=U(E(W_n))+|W_n|`$. For a labelling $`r`$ let $`n(r)`$ be the smallest $`n\ge1`$ with $`U(\partial W_n)\le\varepsilon Z_n(r)`$. It exists, because $`\partial W_n=\emptyset`$ when $`W_n`$ is the whole slice. If $`n\lt n(r)`$, then by (G3) $`E(W_n)\cup\partial W_n\subset E(W_{n+1})`$ and $`Z_{n+1}\ge Z_n+U(\partial W_n)\gt (1+\varepsilon)Z_n`$. Since $`Z_1\ge|W_1|\ge s`$,

```math
Z_{n(r)}(r)\ge s(1+\varepsilon)^{n(r)-1}.\tag{3}
```

*The operators.* Let $`B_n=E(W_n)\cup\partial W_n`$ be the set of links that touch $`W_n`$. The event $`n(r)=n`$ depends only on $`r|_{B_n}`$. For $`n\ge1`$ take all labellings $`r_B`$ of $`B_n`$ with $`n(r_B)=n`$ such that $`(r_B,q')`$ is allowed at all sites of $`W_n`$. For each of them take $`r'`$ from Lemma 6 (condition (1) holds at the sites of $`W_n`$) and the operators $`D_{r_B,j}`$ of Section 2 with $`W=W_n`$. A block $`r`$ of $`S(q')`$ is hit by $`n=n(r)`$ and $`r_B=r|_{B_n}`$ and by no other pair. For this pair $`\sum_jD_{r_B,j}^*D_{r_B,j}`$ is the identity on the block. So $`\sum_iD_i^*D_i=1`$ on $`S(q')`$.

*The weights.* For an index of radius $`n`$, Lemma 7 and $`C_1U(\partial W_n)=(C_1+1)U(\partial W_n)-U(\partial W_n)\le\frac a4Z_n-U(\partial W_n)`$ give

```math
\log w_i=\sum_{e\in E(W_n)}(u(r'_e)-u(r_e))\le-\frac a4Z_n-\frac a2\sum_{e\in B_n}w(\ell(r_e))+\Big(C_2'+\frac a2\Big)|W_n| .\tag{4}
```

Every plaquette with a link in $`B_n`$ contains a site of $`W_n`$, and a site lies on at most $`2D(D-1)`$ plaquettes. So $`\mathrm{osc}\mathcal V_i\le4D(D-1)\|\varphi\|_\infty|W_n|`$.

*Proof of (a).* Use step (A) and Lemma 1(b) with the classes $`\gamma=n`$. By (3), (4) and (G1),

```math
\frac{\Lambda(q')}{\Lambda(q)}\le\sum_{n\ge1}e^{s g_n},\qquad g_n=-\frac a4(1+\varepsilon)^{n-1}+C_3'(2n+1)^D,\qquad C_3'=C_2'+\frac a2+4D(D-1)\|\varphi\|_\infty .\tag{5}
```

The series converges, since $`(1+\varepsilon)^n`$ grows faster than every power of $`n`$. No sum over labels or basis vectors is needed here. The numbers $`C_1,C_2'`$ of Lemma 7 depend on $`\mathcal R`$ through the levels of $`q`$ only, so the bound is uniform in $`q'`$. As $`s\ge1`$ is an integer, $`\sum_ne^{sg_n}\le\big(\sum_ne^{g_n}\big)^s`$. So (a) holds with $`C=\max(0,\log\sum_ne^{g_n})`$. If $`S(q')=0`$ there is nothing to prove, and if $`S(q')\ne0`$ then Lemma 6 shows $`S(q)\ne0`$. $`\square`$

*Schatten norms, $`G`$ semisimple.* Let $`q,q'`$ both have values in $`\mathcal R`$ and consider one step (B), or one step (A) with $`s=1`$. Use Lemma 1(a). For given $`r_B`$ the number of $`j`$ is at most the dimension of the product of all spaces at $`W_n`$, so at most $`d_{\mathcal R}^{|W_n|}\prod_{e\in B_n}d_{r_e}^2`$, where $`d_{\mathcal R}`$ is the largest dimension in $`\mathcal R`$. Put $`\Theta_0=\sum_\lambda d_\lambda^2\,e^{-\frac a2w(\ell(\lambda))}`$. This is finite, because the number of dominant $`\lambda`$ of level $`t`$ and their dimensions are bounded by powers of $`1+t`$ (here $`G`$ is semisimple) and $`w(t)/\log t\to\infty`$. Also $`\Theta_0\ge1`$ and $`|B_n|\le2D|W_n|`$. With (3), (4) and (G1),

```math
\sum_iw_ie^{\mathrm{osc}\mathcal V_i}\le\sum_{n\ge1}\exp\Big(-\frac a4(1+\varepsilon)^{n-1}+C_3(2n+1)^D\Big)=:e^{C_4},\qquad C_3=C_3'+\log d_{\mathcal R}+2D\log\Theta_0 .
```

Lemma 1(a) gives $`\|T\|_{q',M}\le e^{C_4}\|T\|_{q,M}`$ for all $`M\in[1,\infty]`$. If $`S(q')\ne0`$, a block $`r`$ of it exists, and Lemma 6 with $`W`$ the whole slice shows $`S(q)\ne0`$. The hypotheses are symmetric in $`q,q'`$ (replace $`\kappa`$ by $`-\kappa`$). So

```math
|F_M(q)-F_M(q')|\le C_4\qquad(1\le M\le\infty).\tag{6}
```

*Proof of (b).* Let $`\mathcal R^+`$ be $`\mathcal R`$ together with the small irreps, and let $`C_4`$ belong to $`\mathcal R^+`$. Let $`e_1,\dots,e_s`$, $`s=|\kappa|`$, be the links with $`\kappa\ne0`$. Start with $`q'`$. In step $`j`$ change the charges at the two ends of $`e_j`$ to the small irreps of the classes that they get when $`\mathrm{div}(\kappa|_{e_j})`$ is added. This is a step (B). After $`s`$ steps the class at every site is $`[q_x]`$. The charge differs from $`q_x`$ at most at the at most $`2s`$ ends of the $`e_j`$ and at the sites with $`q_x\ne q'_x`$. Correct these sites one after the other by steps (A). There are at most $`3s+\#\{x:q_x\ne q'_x\}`$ steps, and each one costs at most $`C_4`$. So (b) holds with $`C=3C_4`$. $`\square`$

In the maps of this section the class of every link is unchanged when $`\kappa=0`$. So all bounds with $`\kappa=0`$ hold separately on the subspaces with a given flux class through a section of the slice.

## 6. Loops as matrix elements in a finite slice

**Ground state.** The kernel of $`T`$ is continuous and strictly positive on the compact space $`G^E`$. So the largest eigenvalue $`\Lambda(0)`$ of $`T`$ on $`L^2(G^E)`$ is simple, with a continuous eigenfunction $`\Omega\gt 0`$, $`\|\Omega\|=1`$. It is gauge invariant, because $`T`$ commutes with gauge transformations and preserves positive functions. We write $`\hat T=T/\Lambda(0)`$, so $`0\le\hat T\le1`$ and $`\hat T\Omega=\Omega`$.

**Temporal gauge.** At infinite time extent the temporal links can be transformed to 1. The spatial links then form a stationary process $`(U^{(s)})_{s\in\mathbb Z}`$ with

```math
\mathbb E\big[F_0(U^{(0)})F_1(U^{(1)})\cdots F_m(U^{(m)})\big]=\langle\Omega,F_0\hat TF_1\hat T\cdots F_m\Omega\rangle .\tag{7}
```

It is the limit $`M\to\infty`$ of the probability measures on $`(U^{(s)})_{|s|\le M}`$ with density proportional to $`\prod_se^{-\mathcal V(U^{(s)})}\prod_{s,e}f(U^{(s)}_e(U^{(s+1)}_e)^{-1})`$, up to the factors at the two time ends, because $`\hat T^M1\to\langle\Omega,1\rangle\Omega`$. The same process results from periodic time of extent $`M\to\infty`$, for gauge invariant functions.

**Plain loops.** Let $`\gamma`$ be the straight path of $`R`$ links from $`x`$ to $`y`$ in the $`z`$ direction and $`A\Psi=d_\rho^{-1/2}\rho(U_\gamma)\Psi`$. The matrix $`\rho(U_\gamma)`$ has the norm $`d_\rho^{1/2}`$ in $`V_\rho\otimes V_\rho^*`$. So $`A`$ is an isometry from $`S(0)`$ to $`S(q)`$, where $`q`$ has the charges $`\rho`$ at $`x`$ and $`\rho^*`$ at $`y`$. By (7)

```math
\langle W_\rho(R,t)\rangle=\langle A\Omega,\hat T^tA\Omega\rangle=\int_{[0,1]}\lambda^t\,d\mu(\lambda)\tag{8}
```

with a probability measure $`\mu`$ on $`[0,e^{-E(q)}]`$. So $`\langle W_\rho(R,t)\rangle\ge0`$, it does not increase in $`t`$, $`\langle W_\rho(R,t)\rangle^{1/t}`$ does not decrease in $`t`$ (Hölder), the limit $`V_\rho`$ exists, and

```math
V_\rho\ge E(q),\qquad\langle W_\rho(R,t)\rangle\le e^{-tE(q)}.\tag{9}
```

**Positive energies.** $`|\langle\Psi,T\Psi\rangle|\le\langle|\Psi|,T|\Psi|\rangle\le\Lambda(0)|\Psi|^2`$ for $`\Psi\in S(q)`$ with the pointwise norm $`|\Psi|`$. So $`E(q)\ge0`$ for all $`q`$.

**Polyakov loops.** Let $`G`$ be semisimple. At periodic time of extent $`M\ge2`$ one has $`\langle\prod_x\chi_{q_x}(P_x)\rangle=\mathrm{Tr}_{S(q)}T^M/\mathrm{Tr}_{S(0)}T^M=e^{-MF_M(q)}`$, because the integral over the temporal links gives $`\mathrm{Tr}\,T^MR(g)`$ with the gauge transformation $`R(g)`$, $`g_x=P_x`$, and the integral against $`\chi_q(g)`$ projects to the isotypic subspace of type $`q`$ or $`q^*`$, on which $`T`$ has the same spectrum by complex conjugation. So Theorem 1(b) says that $`\langle\chi_\rho(P_x)\overline{\chi_\rho(P_y)}\rangle`$ for two irreps of the same class differ at most by factors $`e^{\pm2CM}`$, in every volume and at every distance.

## 7. The limit space

In this section $`X_n`$ is a sequence of tori that defines a limit state, $`T_n`$ is the transfer matrix of $`X_n`$ divided by its largest eigenvalue, and $`\Omega_n\gt 0`$ is the normalized ground state. So $`0\le T_n\le1`$ and $`T_n\Omega_n=\Omega_n`$. For a finite set $`F`$ of links of $`\mathbb Z^D`$ let $`\mathcal A_F=B(L^2(G^F))`$. It acts on $`L^2(G^{E(X_n)})`$ for all large $`n`$. An operator in some $`\mathcal A_F`$ is called *local*.

**The space.** Fix an ultrafilter on the index set that contains the tails of the sequence, and write $`\lim`$ for the limit along it. In the ultraproduct of the Hilbert spaces $`L^2(G^{E(X_n)})`$ let $`\Omega`$ be the class of $`(\Omega_n)`$. Local operators act on it, and $`(T_n)`$ defines an operator $`T`$ with $`0\le T\le1`$ and $`T\Omega=\Omega`$. Let $`\mathcal H`$ be the closure of $`\{X\Omega:X\text{ local}\}`$. For a finite slice we put $`\mathcal H=L^2(G^E)`$, with $`T`$ divided by $`\Lambda(0)`$. All operators on $`L^2(G^E)`$ are local in this case, and the statements of this section are immediate or have the same proof.

**Lemma 11 (local normality).** The representation of each $`\mathcal A_F`$ on $`\mathcal H`$ is normal. So $`\mathcal H\cong L^2(G^F)\otimes\mathcal H_F`$, where $`\mathcal A_F`$ acts on the first factor. $`\mathcal H`$ is separable.

*Proof.* Write a point of $`G^{E(X_n)}`$ as $`(u,\zeta)`$ with $`u\in G^F`$. In $`\Omega_n(u,\zeta)=\int T_n((u,\zeta),U')\Omega_n(U')dU'`$ the kernel depends on $`u`$ only through $`f`$ at the links of $`F`$ and through the plaquettes that touch $`F`$. As $`\varphi`$ and $`\log f`$ are uniformly continuous, $`\Omega_n(\bar u,\zeta)\le e^{\delta(u,\bar u)}\Omega_n(u,\zeta)`$ with a function $`\delta`$ that does not depend on $`n`$ and tends to 0 uniformly when $`\bar u\to u`$. It is also bounded by a constant $`\delta_F`$. The reduced density kernels $`\varrho_n(u,\bar u)=\int\Omega_n(u,\zeta)\Omega_n(\bar u,\zeta)d\zeta`$ satisfy $`\int\varrho_n(u,u)du=1`$. So they are bounded by $`e^{2\delta_F}`$, and they are equicontinuous. By the theorem of Arzelà and Ascoli they converge uniformly along the ultrafilter to a continuous kernel $`\varrho`$ of a positive operator with trace $`\int\varrho(u,u)du=1`$. So $`\langle\Omega,X\Omega\rangle=\mathrm{Tr}(\varrho X)`$ for $`X\in\mathcal A_F`$ is a normal state. For $`Y\in\mathcal A_{F'}`$ with $`F'\supset F`$, $`\langle Y\Omega,XY\Omega\rangle=\mathrm{Tr}(\varrho_{F'}Y^*XY)`$ is normal in $`X\in\mathcal A_F`$. The vectors $`Y\Omega`$ are dense, and norm limits of normal functionals are normal. So the representation is normal, and normal representations of $`B(L^2(G^F))`$ have the stated form. The unit ball of $`\mathcal A_F`$ has a countable strongly dense set, and there are countably many $`F`$. So $`\mathcal H`$ is separable. $`\square`$

For a finite set $`F`$ let $`K_F`$ be the product of the convolutions with $`f`$ on the links of $`F`$. An operator $`X_0\in\mathcal A_F`$ is called *finite* if $`X_0=pX_0p`$ for the projection $`p`$ onto finitely many labels on $`F`$. Then $`K_F^{\pm1}X_0K_F^{\mp1}`$ are bounded, because $`k\gt 0`$.

**Lemma 12.** $`T\mathcal H\subset\mathcal H`$, and $`T`$ is injective on $`\mathcal H`$.

*Proof.* Let $`V_F`$ be the sum of the terms of $`\mathcal V`$ from the plaquettes that touch $`F`$. $`\mathcal V-V_F`$ commutes with $`\mathcal A_F`$. Let $`X_0\in\mathcal A_F`$ be finite. A direct computation with $`T=\Lambda^{-1}e^{-\mathcal V/2}Ke^{-\mathcal V/2}`$ gives

```math
T\,e^{V_F/2}X_0e^{-V_F/2}=e^{-V_F/2}K_FX_0K_F^{-1}e^{V_F/2}\,T,\qquad e^{-V_F/2}X_0e^{V_F/2}\,T=T\,e^{V_F/2}K_F^{-1}X_0K_Fe^{-V_F/2}.\tag{10}
```

*Density.* Let $`Y\in\mathcal A_{F_0}`$, and let $`F`$ contain all links of the plaquettes that touch $`F_0`$. Write $`V_F=V_{in}+V_{bd}`$, where $`V_{in}`$ has the plaquettes with all links in $`F`$. The plaquettes of $`V_{bd}`$ do not touch $`F_0`$. So $`Y`$ commutes with $`V_{bd}`$. The operator $`e^{-V_{in}/2}Ye^{V_{in}/2}\in\mathcal A_F`$ is the strong limit of a bounded sequence of finite operators $`X_0`$. By Lemma 11 $`e^{V_F/2}X_0e^{-V_F/2}\to e^{V_{bd}/2}Ye^{-V_{bd}/2}=Y`$ strongly on $`\mathcal H`$. The same holds with $`V`$ replaced by $`-V`$. So both families $`e^{\pm V_F/2}X_0e^{\mp V_F/2}\Omega`$ are dense in $`\mathcal H`$.

By the first identity in (10) $`T`$ maps a dense set to $`\mathcal H`$. By the second one, applied to $`\Omega=T\Omega`$, $`T\mathcal H`$ contains a dense set. $`T`$ is self-adjoint, so its kernel on $`\mathcal H`$ is 0. $`\square`$

**Lemma 13 (removing links).** Let $`F`$ be a finite set of links and $`\Pi`$ a finite set of plaquettes that contains all plaquettes that touch $`F`$. Let $`V_\Pi`$ be the part of $`\mathcal V`$ from $`\Pi`$. There is a bounded, positive and injective operator $`T_{F,\Pi}`$ on $`\mathcal H`$ that commutes with $`\mathcal A_F`$ and satisfies

```math
e^{V_\Pi/2}Te^{V_\Pi/2}=K_FT_{F,\Pi}.
```

If $`\Pi'\supset\Pi`$, then $`T_{F,\Pi'}=e^{V_{\Pi'\setminus\Pi}/2}T_{F,\Pi}e^{V_{\Pi'\setminus\Pi}/2}`$. If $`F'\supset F`$ and $`\Pi`$ contains all plaquettes that touch $`F'`$, then $`T_{F,\Pi}=K_{F'\setminus F}T_{F',\Pi}`$.

*Proof.* On a finite slice $`\mathcal V-V_\Pi`$ does not depend on the links of $`F`$. So $`e^{V_\Pi/2}Te^{V_\Pi/2}=K_F\otimes S`$ with $`S\ge0`$ on the space of the other links, and $`\|K_F\|\|S\|\le e^{\sup V_\Pi}`$. So the operators $`1\otimes S`$ are bounded uniformly in $`n`$ and define $`T_{F,\Pi}`$ on the ultraproduct. It commutes with $`\mathcal A_F`$ and satisfies the identity. For the projection $`p_r\in\mathcal A_F`$ onto the label $`r`$ on $`F`$ one has $`T_{F,\Pi}p_r=k(r)^{-1}p_re^{V_\Pi/2}Te^{V_\Pi/2}p_r`$. This preserves $`\mathcal H`$ by Lemma 12, and $`\sum_rp_r=1`$ strongly on $`\mathcal H`$ by Lemma 11. So $`T_{F,\Pi}\mathcal H\subset\mathcal H`$. It is injective, because $`e^{V_\Pi/2}Te^{V_\Pi/2}`$ is injective. The other two identities hold on each finite slice. $`\square`$

**Sectors and energies.** The gauge transformation $`g`$ at the site $`x`$ acts on $`\mathcal H`$ by a local unitary operator, $`(R_x(g)\Psi)(U)=\Psi(U^g)`$. It is strongly continuous in $`g`$ by Lemma 11, commutes with $`T`$ and fixes $`\Omega`$. Let $`q`$ be a charge assignment that is trivial off a finite set. $`\mathcal H_q`$ is the space of all $`\Psi\in\mathcal H\otimes\bigotimes_xV_{q_x}`$ with $`R_x(g)\Psi=q_x(g)\Psi`$ for all $`x,g`$, where $`q_x(g)`$ acts on the factor $`V_{q_x}`$. Put $`E^\infty(q)=-\log\|T|_{\mathcal H_q}\|`$ (and $`\infty`$ if $`\mathcal H_q=0`$). For a finite slice this is $`E(q)`$.

*Dependence on the ultrafilter.* For a limit state $`\mathcal H`$ and $`E^\infty(q)`$ are defined with the chosen ultrafilter, and we do not claim that $`E^\infty(q)`$ is the same for all choices. The expectations of loops, and so $`V_\rho`$ and $`\sigma(c)`$, depend on the limit state only. All statements that contain $`E^\infty`$ (Theorem 2(b), Theorem 3(c), Lemma 14) hold for every choice of the ultrafilter.

**Lemma 14 (comparison in the limit).** Let (W) hold, and let $`q,q'`$ be as in Theorem 1(a), both trivial off a finite set. With the same constant $`C`$, $`E^\infty(q)\le E^\infty(q')+C\,\#\{x:q_x\ne q'_x\}`$.

*Proof.* Use the operators of Section 5, step (A). For the classes $`n\le m`$ they lie in $`\mathcal A_F`$ with a finite set $`F`$ that depends on $`m`$ only, when the torus is large. Let $`p_n=\sum_{i\in n}D_i^*D_i`$. It is the projection onto the labellings with $`n(r)=n`$, and $`p_{\gt m}=1-\sum_{n\le m}p_n`$ is local as well. By (2), for a set $`F_m`$ that contains the links of all $`B_n`$, $`n\le m`$,

```math
\sum_{i\in n}w_iO_i^*TO_i=T\,e^{V_{F_m}/2}p_ne^{-V_{F_m}/2}\quad(n\le m),\qquad T-\sum_{n\le m}\sum_{i\in n}w_iO_i^*TO_i=T\,e^{V_{F_m}/2}p_{\gt m}e^{-V_{F_m}/2}.
```

The first identity holds for each $`i`$ separately, with $`D_i^*D_i`$ in place of $`p_n`$. So it holds on $`\mathcal H`$ for each $`i`$, and by Lemma 11 also for the sum. In every torus the last operator is the sum of the terms with $`n\gt m`$ in (2). By the proof of Lemma 1(b) and $`T\le1`$ its quadratic form on $`S(q')`$ is at most $`\delta_m=\sum_{n\gt m}e^{sg_n}`$. This passes to the limit. Hence for $`\Psi\in\mathcal H_{q'}`$ the proof of Lemma 1(b) gives $`\langle\Psi,T\Psi\rangle\le(\delta_m+e^{-E^\infty(q)}\sum_{n\le m}e^{sg_n})|\Psi|^2`$, because $`O_i\Psi\in\mathcal H_q`$. Let $`m\to\infty`$. $`\square`$

**Loops.** By (7) and (8) the expectations of a limit state are $`\langle W_\rho(R,t)\rangle=\langle A\Omega,T^tA\Omega\rangle`$ with $`A\Omega\in\mathcal H_q`$, where $`q`$ has $`\rho,\rho^*`$ at distance $`R`$. So (8) and (9) hold in $`\mathcal H`$ with $`E^\infty`$. As $`T`$ is injective, $`\langle W_\rho(R,t)\rangle\gt 0`$.

## 8. Words and reflection

From here to the end of Section 9 $`\mathcal H`$ is the space of a limit state, or of the slice $`\{-n,\dots,n\}\times Y`$ of Theorem 2(a). A link is a *right link* if both ends have $`z\ge0`$, and a *left link* otherwise. A site with $`z\lt 0`$ is a *left site*. For a site $`x`$ with $`z(x)\le0`$ let $`\tau_x`$ be the holonomy along the straight path in the $`z`$ direction from $`x`$ to the plane $`z=0`$. Let $`x_0=(-a,y_0)`$, $`a\ge1`$, and $`A_j=\rho(\tau_{x_0})e_j`$ for an orthonormal basis $`e_j`$ of $`V_\rho`$. $`A_j`$ maps $`\mathcal H`$ to $`\mathcal H\otimes V_\rho`$. Let

```math
\mathcal K=\{\Psi\in\mathcal H\otimes V_\rho:\ R_x(g)\Psi=\rho(g)^{\delta_{x,x_0}}\Psi\ \text{for all left sites }x\}.
```

Then $`A_j\Omega\in\mathcal K`$. A *word* is a vector

```math
F_0TF_1T\cdots TF_mA_j\Omega,\qquad m\ge0,
```

where the $`F_i`$ are continuous functions of finitely many right links. Words lie in $`\mathcal K`$. Let $`\mathcal N`$ be the closed span of all words.

**Proposition 3 (reflection bound).** $`\|T|_{\mathcal N}\|\le e^{-V_\rho(2a)/2}`$.

*Proof.* Let $`\Psi=F_0T\cdots F_mA_j\Omega`$ and $`\Psi'=F'_0T\cdots F'_{m'}A_{j'}\Omega`$ be words. On a finite slice (7) gives, with $`t'=m+t+m'`$,

```math
\langle\Psi,T^t\Psi'\rangle=\mathbb E\big[h_{jj'}\Phi\big],\qquad h_{jj'}=\big(\rho(\tau^{(0)}_{x_0})^*\rho(\tau^{(t')}_{x_0})\big)_{jj'},
```

where $`\Phi`$ is a function of the right links and $`|\Phi|\le\prod\|F_i\|_\infty\prod\|F'_i\|_\infty=:c`$. On a torus with $`N`$ sites in the $`z`$ direction let $`n`$ be so large that all right links in question have $`0\le z\le N/2`$. Let $`\mathcal P`$ be the family of all links in the plane $`z=0`$ (and in the plane $`z=N/2`$ for a torus) at all times. In the process of Section 6 with finite time extent the density is a product of factors for the plaquettes, and each plaquette lies in one of the two closed halves. So the two halves are conditionally independent given $`\mathcal P`$, and the reflection $`\theta:z\to-z`$ maps one conditional law to the other. This remains true in the limit of infinite time extent for the expectations that we need. So

```math
|\mathbb E[h_{jj'}\Phi]|=|\mathbb E[\mathbb E(h_{jj'}|\mathcal P)\mathbb E(\Phi|\mathcal P)]|\le c\,\big(\mathbb E|\mathbb E(h_{jj'}|\mathcal P)|^2\big)^{1/2}=c\,\big(\mathbb E[h_{jj'}\overline{\theta h_{jj'}}]\big)^{1/2}.
```

All terms $`\mathbb E[h_{jj'}\overline{\theta h_{jj'}}]`$ are nonnegative, and their sum over $`j,j'`$ is the expectation of the character $`\chi_\rho`$ of the closed path that consists of the path in $`h`$ and its mirror image. This is the rectangle with the static sides at $`z=\pm a`$ and $`t'`$ time steps. So $`|\langle\Psi,T^t\Psi'\rangle|\le c\,(d_\rho\langle W_\rho(2a,t')\rangle)^{1/2}\le c\,(d_\rho\langle W_\rho(2a,t)\rangle)^{1/2}`$, because the loop does not increase in time. The constants do not depend on the slice. So the bound holds for limit states too. By linearity $`\langle\Psi,T^t\Psi\rangle\le C_\Psi\langle W_\rho(2a,t)\rangle^{1/2}`$ for all finite linear combinations $`\Psi`$ of words. The largest point of the spectral measure of $`\Psi`$ is $`\lim_t\langle\Psi,T^t\Psi\rangle^{1/t}\le e^{-V_\rho(2a)/2}`$. These $`\Psi`$ are dense in $`\mathcal N`$, and $`T\mathcal N\subset\mathcal N`$. So the spectrum of $`T`$ on $`\mathcal N`$ ends there. $`\square`$

**Proposition 4 (words are dense).** If $`k\gt 0`$ and (F) holds, then $`\mathcal N=\mathcal K`$.

The proof is in Section 9.

**Proof of Theorem 2.** Let $`q_{x_0}=\rho`$ and let $`q_x`$ be trivial at all other left sites. $`\mathcal H_q`$ is a subspace of $`\mathcal K\otimes\bigotimes_{z(x)\ge0}V_{q_x}`$, and $`T`$ acts as $`T\otimes1`$. So $`e^{-E^\infty(q)}=\|T|_{\mathcal H_q}\|\le\|T|_{\mathcal K}\|=\|T|_{\mathcal N}\|\le e^{-V_\rho(2a)/2}`$. This is (a) for the finite slice and (b) for limit states. $`\square`$

On a finite torus Proposition 4 can fail. The flux that winds around the torus in the $`z`$ direction is a conserved quantity which right functions and $`T`$ do not change. This is why (a) is stated for slices that are free in the $`z`$ direction and (b) for infinite tori.

## 9. Words are dense: proof of Proposition 4

Let $`\mathfrak C`$ be the orthogonal projection of $`\mathcal K`$ onto $`\mathcal N`$, and let $`\mathfrak B`$ be the set of all bounded operators on $`\mathcal K`$ that commute with $`\mathfrak C`$. $`\mathfrak B`$ is a von Neumann algebra.

**Known elements.** $`\mathfrak B`$ contains $`T`$, all continuous functions of finitely many right links, and $`R_x(g)`$ for $`z(x)\ge0`$. Indeed these operators and their adjoints map $`\mathcal K`$ to $`\mathcal K`$ and words to combinations of words. For $`R_x(g)`$ this holds since $`R_x(g)`$ commutes with $`T`$, fixes $`\Omega`$, satisfies $`R_x(g)F=F^gR_x(g)`$ with $`F^g(U)=F(U^g)`$, and maps $`A_j`$ to a linear combination of the $`A_i`$ (if $`x`$ is the end of the path of $`\tau_{x_0}`$) or to $`A_j`$.

**Notation on the left side.** $`\hat e`$ is the unit step in the $`z`$ direction. The *depth* of a site is $`-z`$. For a left site $`x`$ let $`h_x`$ be the link from $`x`$ to $`x+\hat e`$, so $`\tau_x=h_x\tau_{x+\hat e}`$, and let $`x^-=x-\hat e`$. A link in a plane $`z=`$ const is called *vertical*. For a vertical link $`e`$ from $`x`$ to $`x'`$ at depth $`k\ge0`$ put $`w_e=\tau_x^{-1}U_e\tau_{x'}`$ (so $`w_e=U_e`$ at depth 0), and let $`e^-`$ be its translate at depth $`k+1`$. We use these local unitary operators, which preserve $`\mathcal K`$.

- $`\hat W_e(g)`$ is the substitution $`U_e\to\tau_xg^{-1}\tau_x^{-1}U_e`$, that is $`w_e\to g^{-1}w_e`$. For a link that ends at $`x`$ we reverse its orientation first. The operators $`\hat W_e(g)`$ and the continuous functions of $`w_e`$ generate a von Neumann algebra $`\mathcal B_e\cong B(L^2(G))`$. For different links these algebras commute.
- $`\hat E_x(g)`$ is the substitution $`h_x\to h_x\tau_{x+\hat e}\,g\,\tau_{x+\hat e}^{-1}`$, that is $`\tau_x\to\tau_xg`$. We have $`\hat E_x(g)\hat E_x(g')=\hat E_x(gg')`$. As $`f`$ is a class function, the convolution with $`f`$ on $`h_x`$ is

```math
K_{h_x}=\int_Gf(g)\hat E_x(g)\,dg.\tag{11}
```

- $`Z(g)=\rho(\tau_{x_0}g\tau_{x_0}^{-1})`$ acts on the factor $`V_\rho`$.

The convolution $`K_e`$ on a vertical link is the convolution with $`f`$ in the variable $`w_e`$.

*Plaquettes.* A plaquette that contains $`h_x`$ and $`h_{x'}`$ has the vertical links $`e^-`$ (from $`x`$ to $`x'`$) and $`e`$. Its holonomy is conjugate to $`w_{e^-}w_e^{-1}`$, so its weight is $`\varphi(w_ew_{e^-}^{-1})`$. We call it the *lower* plaquette of $`e`$ and the *upper* plaquette of $`e^-`$. The other plaquettes at $`e`$ are *in-layer* plaquettes (in the plane of $`e`$), and their holonomies are conjugate to products of the $`w`$ of their links. For $`z(e)=0`$ there is also the plaquette on the right side of $`e`$.

*Gauss law.* Let $`x`$ be a left site and $`\hat W_x(g)=\prod_{e\ni x}\hat W_e(g)`$ over the vertical links at $`x`$, all oriented away from $`x`$. On $`\mathcal K`$

```math
\hat E_x(g)=\hat E_{x^-}(g)\,\hat W_x(g)\,Z(g)^{\delta_{x,x_0}} .\tag{12}
```

Here $`\hat E_{x^-}(g)=1`$ if $`x^-`$ is not in the slice. To see this apply to $`\Psi\in\mathcal K`$ the gauge transformation at $`x`$ with $`\gamma=\tau_xg\tau_x^{-1}`$, where the parameter may depend on $`U`$ because the covariance of $`\Psi`$ holds pointwise. It replaces $`h_x`$ by $`\gamma h_x=h_x\tau_{x+\hat e}g\tau_{x+\hat e}^{-1}`$, the link $`h_{x^-}`$ by $`h_{x^-}\tau_xg^{-1}\tau_x^{-1}`$ and $`U_e`$ by $`\tau_xg\tau_x^{-1}U_e`$, and it multiplies $`\Psi`$ by $`\rho(\gamma)^{\delta_{x,x_0}}`$. The substitutions for the same $`g`$ commute. So $`\hat E_x(g)\hat E_{x^-}(g)^{-1}\hat W_x(g)^{-1}=Z(g)^{\delta_{x,x_0}}`$ on $`\mathcal K`$. For a site $`x`$ with $`z(x)=0`$ the same computation with $`\tau_x=1`$ shows that $`\hat E_{x^-}(g^{-1})`$ is $`R_x(g)`$ times left translations of the right links at $`x`$.

### Three elimination steps

The operators $`T_{F,\Pi}`$ of Lemma 13 preserve $`\mathcal K`$, because $`T`$, $`V_\Pi`$ and $`K_F`$ commute with gauge transformations. We use Lemma 13 without mention. (S0) If $`T_{F,\Pi}\in\mathfrak B`$ and $`\varphi(U_p)\in\mathfrak B`$, then $`T_{F,\Pi\cup p}\in\mathfrak B`$.

**(S1)** *Let $`T_{F,\Pi}\in\mathfrak B`$, let $`h_x\notin F`$, let $`\Pi`$ contain all plaquettes at $`h_x`$, and let $`\hat E_x(g)\in\mathfrak B`$ for all $`g`$. Then $`T_{F\cup h_x,\Pi}\in\mathfrak B`$.*

*Proof.* $`T_{F,\Pi}=K_{h_x}T'`$ with $`T'=T_{F\cup h_x,\Pi}`$, and $`K_{h_x}\in\mathfrak B`$ by (11). So $`K_{h_x}(\mathfrak CT'-T'\mathfrak C)=0`$, where we used that $`T'`$ commutes with $`K_{h_x}`$. $`K_{h_x}`$ is injective. $`\square`$

**(S2)** *Let $`e`$ be a vertical link at depth $`k\ge0`$, or any right link (then put $`w_e=U_e`$). Let $`e\notin F`$, let $`T_{F,\Pi}\in\mathfrak B`$, let all continuous functions of $`w_e`$ be in $`\mathfrak B`$, and let $`\Pi`$ contain all plaquettes at $`e`$ except possibly the lower plaquette $`p`$ of a vertical link $`e`$. Then $`\mathcal B_e\subset\mathfrak B`$ and $`T_{F\cup e,\Pi\cup p}\in\mathfrak B`$, and if $`p`$ is present and not in $`\Pi`$, then all continuous functions of $`w_{e^-}`$ are in $`\mathfrak B`$.*

*Proof.* By Lemma 11 $`\mathcal K=L^2(G)\otimes\mathcal G`$ such that $`\mathcal B_e`$ acts on the first factor, whose variable is $`w=w_e`$. The operator $`S=T_{F\cup e,\Pi\cup p}`$ commutes with $`\mathcal B_e`$, so it acts on $`\mathcal G`$. It is injective there. Put $`m_w=e^{\varphi(ww_{e^-}^{-1})/2}`$ (and $`m_w=1`$ if there is no such $`p`$). This is a positive invertible operator on $`\mathcal G`$, and $`T_{F,\Pi}`$ has the kernel $`f(ww'^{-1})\,m_wSm_{w'}`$. $`\mathfrak C`$ commutes with functions of $`w`$, so $`\mathfrak C=\int^\oplus\mathfrak C_w\,dw`$ with projections $`\mathfrak C_w`$ on $`\mathcal G`$. It commutes with $`T_{F,\Pi}`$ and $`f\gt 0`$. So for almost all $`(w,w')`$

```math
\mathfrak C_wm_wSm_{w'}=m_wSm_{w'}\mathfrak C_{w'},\qquad\text{that is}\qquad(m_w^{-1}\mathfrak C_wm_w)\,S=S\,(m_{w'}\mathfrak C_{w'}m_{w'}^{-1}).
```

The left side depends on $`w`$ only and the right side on $`w'`$ only. So both are constant almost everywhere. The range of $`S`$ is dense, so $`D=m_w^{-1}\mathfrak C_wm_w`$ is constant. From $`\mathfrak C_w=\mathfrak C_w^*`$ we get $`m_w^2D=D^*m_w^2`$ for almost all $`w`$, and by continuity for all $`w`$. Hence $`D`$ commutes with $`m_{w_2}^{-2}m_{w_1}^2=\exp[\varphi(w_1v^{-1})-\varphi(w_2v^{-1})]`$, $`v=w_{e^-}`$, for all $`w_1,w_2\in G`$. These functions of $`v`$ separate the points of $`G`$. Indeed, if they agree at $`v`$ and $`v'`$ for all $`w_1,w_2`$, then $`\varphi(wv^{-1})-\varphi(wv'^{-1})`$ does not depend on $`w`$. Its integral over $`w`$ is 0, so it vanishes, and $`\varphi(wv'v^{-1})=\varphi(w)`$ for all $`w`$. By (F) $`v=v'`$. By the theorem of Stone and Weierstrass $`D`$ commutes with all continuous functions of $`v`$, in particular with $`m_w`$. So $`\mathfrak C_w=D`$ for almost all $`w`$. Therefore $`\mathfrak C=1\otimes D`$ commutes with $`\mathcal B_e`$ and with functions of $`v`$, and the relation above becomes $`DS=SD`$. $`\square`$

**Lemma 15 (derivative identity).** Let $`r`$ be a strongly continuous unitary representation of $`G`$, $`q\ge1`$ an integer, $`X\in\mathfrak g`$ and $`dr(X)`$ the generator of $`r(e^{sX})`$. Put $`\Theta=\int f(t)^{q+1}r(t)\,dt`$. Then $`\Theta`$ is positive and injective and commutes with all $`r(g)`$, it maps into the domain of $`dr(X)`$, and

```math
\frac d{ds}\Big|_{s=0}\int f(t)^q\,f(e^{-sX}t)\,r(t)\,dt=\frac1{q+1}\,dr(X)\,\Theta
```

in norm. (With $`e^{sX}`$ in place of $`e^{-sX}`$ the sign changes.)

*Proof.* $`f^{q+1}`$ is a $`C^1`$ class function. On vectors of type $`\lambda`$ the operator $`\Theta`$ is the number $`\frac1{d_\lambda}\int f^{q+1}\chi_\lambda`$. The product of characters has nonnegative coefficients. $`f`$ has positive coefficients at all irreps, and $`f^q`$ has a positive coefficient at the trivial irrep. So all coefficients of $`f^{q+1}`$ are positive. This gives the first statements. Next $`f(t)^q\frac d{ds}f(e^{-sX}t)|_0=\frac1{q+1}\frac d{ds}f(e^{-sX}t)^{q+1}|_0`$, uniformly in $`t`$, and $`\int f(e^{-sX}t)^{q+1}r(t)dt=r(e^{sX})\Theta`$. $`\square`$

**(S3)** *Let $`x_1=x_0^-`$ be a site of the slice, and let $`e_1,\dots,e_q`$ be the vertical links at $`x_1`$, oriented away from $`x_1`$. Here $`q=2(D-1)\ge2`$. Let $`T_{F,\Pi}\in\mathfrak B`$ where $`F`$ contains all $`h_x`$ of the column of $`x_0`$ up to the depth of $`x_0`$, but not $`h_{x_1}`$, no $`e_i`$ and no deeper link. Let $`\Pi`$ contain all plaquettes at $`h_{x_1}`$ and all plaquettes at the $`e_i`$ except their lower plaquettes $`p_i`$. Let all continuous functions of the $`w_{e_i}`$ and the operators $`Q(g)=\hat E_{x_1}(g)Z(g)`$ be in $`\mathfrak B`$. Then $`\mathcal B_{e_i}`$, $`\hat E_{x_1}(g)`$, $`Z(g)`$, all continuous functions of $`w_{e_i^-}`$, and $`T_{F'',\Pi''}`$ with $`F''=F\cup\{h_{x_1},e_1,\dots,e_q\}`$, $`\Pi''=\Pi\cup\{p_1,\dots,p_q\}`$ are in $`\mathfrak B`$.*

*Proof.* The other ends of the $`e_i`$ are distinct, because the factors of $`Y`$ are cycles with at least 3 sites (or lines $`\mathbb Z`$). By Lemma 11 $`\mathcal K=L^2(G^q)\otimes\mathcal G`$, where the $`\mathcal B_{e_i}`$ act on the first factor with the variables $`w=(w_1,\dots,w_q)`$, $`w_i=w_{e_i}`$. The following operators commute with all $`\mathcal B_{e_i}`$, so they act on $`\mathcal G`$.

- $`S=T_{F'',\Pi''}`$, positive and injective,
- $`v_i=w_{e_i^-}`$ (as multiplication operators) and $`m_w=\prod_im_{i}`$, $`m_i=e^{\varphi(w_iv_i^{-1})/2}`$,
- $`r(g)=\hat E_{x_1^-}(g)`$. It maps $`v_i`$ to $`g^{-1}v_i`$, so $`r(g)m_wr(g)^{-1}=m_{gw}`$ with $`gw=(gw_1,\dots,gw_q)`$.

$`S`$ commutes with $`r(g)`$. Indeed the plaquettes at $`h_{x_1^-}`$ are exactly the $`p_i`$, and they are in $`\Pi''`$. So $`S=K_{h_{x_1^-}}S''`$, where $`S''`$ commutes with all operators on the links of $`F''\cup h_{x_1^-}`$. $`r(g)`$ acts on these links only, and it commutes with the convolution on $`h_{x_1^-}`$, since it is a right translation by an element that depends on the other links.

By (11), (12) at $`x_1`$ (where $`Z`$ is absent) and $`\hat W_{x_1}(t):w\to t^{-1}w`$, the operator $`T_{F,\Pi}=m\,K_{h_{x_1}}\prod_iK_{e_i}\,S\,m`$ has the kernel

```math
m_w\,\Phi(ww'^{-1})\,S\,m_{w'},\qquad\Phi(g_1,\dots,g_q)=\int f(t)\prod_{i=1}^qf(t^{-1}g_i)\,r(t)\,dt .
```

$`\Phi`$ is $`C^1`$ in the operator norm, commutes with $`S`$, and $`\Phi(1)=\Theta`$ is the operator of Lemma 15, since $`f(t^{-1})=f(t)`$.

*Continuity.* As in (S2) $`\mathfrak C=\int^\oplus\mathfrak C_wdw`$. Put $`D_w=m_w^{-1}\mathfrak C_wm_w`$. The operators $`D_w`$ are uniformly bounded, $`D_w^*=m_w\mathfrak C_wm_w^{-1}`$, and for almost all $`(w,w')`$

```math
D_w\,\Phi(ww'^{-1})\,S=\Phi(ww'^{-1})\,S\,D_{w'}^*.\tag{13}
```

So $`\|D_w\Theta S-\Theta SD_{w'}^*\|\le c\,\|\Phi(ww'^{-1})-\Theta\|`$, and by comparing $`w_1,w_2`$ with a common $`w'`$ we see that $`D_w\Theta S`$ agrees almost everywhere with a norm continuous function. $`\Theta S`$ is self-adjoint and injective, so its range is dense. So $`D_w`$ has a strongly continuous version, which we use from now on. Then $`\mathfrak C_w=m_wD_wm_w^{-1}`$ is strongly continuous, self-adjoint for all $`w`$, and (13) holds for all $`w,w'`$. For $`w=w'`$ it says $`D_w\Theta S=\Theta SD_w^*`$.

*Dependence on $`w_i`$.* Let $`c=\frac1{q+1}`$, let $`X\in\mathfrak g`$, and let $`w(s)`$ be $`w`$ with $`w_i`$ replaced by $`e^{sX}w_i`$. By Lemma 15 $`\Phi`$ at $`g_i=e^{sX}`$ and $`g_j=1`$ $`(j\ne i)`$ is $`\Theta+s\,c\,dr(X)\Theta+o(s)`$ in norm, because $`f(t^{-1}e^{sX})=f(e^{-sX}t)`$. Insert this in (13) with $`w(s)`$ and $`w`$. We get

```math
\frac{D_{w(s)}-D_w}s\,\Theta S=c\,dr(X)\Theta S D_w^*-D_{w(s)}\,c\,dr(X)\Theta S+o(1)\ \longrightarrow\ c\,\big[dr(X)D_w-D_wdr(X)\big]\Theta S
```

strongly for $`s\to0`$. In the first term we used $`\Theta SD_w^*=D_w\Theta S`$, whose range is therefore in the domain of $`dr(X)`$. The same holds at each $`w(s)`$. Let $`\eta`$ be in the domain of $`dr(X)`$ and $`\eta_s=r(e^{csX})\eta`$. $`\Theta S`$ commutes with $`r`$. So

```math
\frac d{ds}D_{w(s)}\Theta S\eta_s=c[dr(X)D_{w(s)}-D_{w(s)}dr(X)]\Theta S\eta_s+D_{w(s)}\Theta S\,c\,dr(X)\eta_s=c\,dr(X)\,D_{w(s)}\Theta S\eta_s .
```

The solution of this equation is $`D_{w(s)}\Theta S\eta_s=r(e^{csX})D_w\Theta S\eta`$ (pair with vectors in the domain of $`dr(X)`$ to see that $`r(e^{-csX})D_{w(s)}\Theta S\eta_s`$ is constant). The vectors $`\Theta S\eta`$ are dense. So

```math
D_{w(s)}=r(e^{csX})\,D_w\,r(e^{csX})^{-1}\qquad\text{for each }i,\ X\in\mathfrak g,\ s\in\mathbb R.\tag{14}
```

*$`D_w`$ commutes with $`r`$.* Use (14) for two different indices $`i\ne j`$ with $`X`$ and $`X'`$. The changes of $`w_i`$ and of $`w_j`$ can be made in both orders. So $`D_w`$ commutes with $`r(g^{-1}g'^{-1}gg')`$ for $`g=e^{cX}`$, $`g'=e^{cX'}`$. The exponential map of $`G`$ is surjective, so $`g,g'`$ are arbitrary, and $`D_w`$ commutes with $`r([G,G])`$. Next let $`g=e^X`$ with $`X`$ in the centre of $`\mathfrak g`$. Then $`Z(g)`$ is a scalar, so $`\hat E_{x_1}(g)\in\mathfrak B`$. By (12) $`\hat E_{x_1}(g)=r(g)\hat W_{x_1}(g)`$. That it commutes with $`\mathfrak C`$ means $`\mathfrak C_{gw}=r(g)\mathfrak C_wr(g)^{-1}`$, and the same holds for $`D_w`$, because $`m_{gw}=r(g)m_wr(g)^{-1}`$. But (14), applied to all $`q`$ indices, gives $`D_{gw}=r(e^{qcX})D_wr(e^{qcX})^{-1}`$. So $`D_w`$ commutes with $`r(e^{(1-qc)X})=r(e^{X/(q+1)})`$. Hence it commutes with $`r`$ on the identity component of the centre. $`G`$ is the product of this component and $`[G,G]`$. So $`D_w`$ commutes with all $`r(g)`$.

*End.* By (14) $`D_w=D`$ does not depend on $`w`$. As in (S2) $`D`$ commutes with $`m_{w}^{-2}m_{w'}^2`$ for all $`w,w'`$. Vary one $`w_i`$ at a time. Then $`D`$ commutes with all continuous functions of each $`v_i`$, hence with $`m_w`$, and $`\mathfrak C_w=D`$. So $`\mathfrak C=1\otimes D`$ commutes with all $`\mathcal B_{e_i}`$, with functions of $`v_i`$, with $`r(g)`$, with $`\hat E_{x_1}(g)=r(g)\hat W_{x_1}(g)`$, and so with $`Z(g)=\hat E_{x_1}(g)^{-1}Q(g)`$. Finally $`D\Theta S=\Theta SD`$, and $`D`$ commutes with $`\Theta`$. So $`\Theta(DS-SD)=0`$ and $`DS=SD`$. $`\square`$

If $`x_1`$ lies in the deepest layer of a finite slice, then there are no $`p_i`$ and no $`h_{x_1^-}`$. The proof holds with $`m=1`$ and $`r=1`$, and (14) says directly that $`D_w`$ is constant.

### The induction

We go down layer by layer. For a finite slice let $`B_m=Y`$ for all $`m`$. For a limit state let $`B_m\subset\mathbb Z^{D-1}`$ be the cube of radius $`m`$ around $`y_0`$. Fix a large integer $`M`$ and a finite set $`F_R`$ of right links that contains all right links at the sites $`(0,y)`$, $`y\in B_M`$.

*Stage 0.* Start with $`T=T_{\emptyset,\emptyset}\in\mathfrak B`$. All plaquettes made of right links have weights in $`\mathfrak B`$, so we may add them to $`\Pi`$ by (S0). A right link in no plane $`z=0`$ lies on such plaquettes only. A vertical link at $`z=0`$ lies on such plaquettes and on its lower plaquette. So (S2) applies to the links of $`F_R`$ one after the other. The result is $`T_{F_R,\Pi}\in\mathfrak B`$, $`\mathcal B_e\subset\mathfrak B`$ for $`e\in F_R`$, and all continuous functions of $`w_e`$ for the vertical $`e`$ at depth 1 with both ends over $`B_M`$. By the last statement on the Gauss law, $`\hat E_x(g)\in\mathfrak B`$ for $`x=(-1,y)`$, $`y\in B_M`$, or $`Q(g)\in\mathfrak B`$ if $`x_0^-`$ were at depth 1, which does not occur since $`a\ge1`$.

*Hypothesis $`H(k,m)`$ for the depth $`k\ge1`$.* $`\mathfrak B`$ contains

1. all continuous functions of $`w_e`$ for the vertical links $`e`$ at depth $`k`$ with both ends over $`B_m`$,
2. $`\hat E_x(g)`$ for $`x=(-k,y)`$, $`y\in B_m`$, except that for $`x=x_0^-`$ it contains $`Q(g)=\hat E_x(g)Z(g)`$ instead,
3. an operator $`T_{F,\Pi}`$, where $`F`$ consists of right links and of left links of depth less than $`k`$, contains all $`h_x`$ of depth less than $`k`$ over $`B_{m}`$, and $`\Pi`$ contains the lower plaquettes of all vertical links at depth $`k-1`$ with both ends over $`B_m`$.

Stage 0 gives $`H(1,M)`$. Suppose $`H(k,m)`$ with $`m\ge2`$.

- *Step 1.* For $`x=(-k,y)`$ with $`y\in B_{m-1}`$, $`x\ne x_0^-`$, all plaquettes at $`h_x`$ are in $`\Pi`$ by 3. Remove $`h_x`$ by (S1).
- *Step 2.* Add to $`\Pi`$ all in-layer plaquettes at depth $`k`$ that touch a vertical link with both ends over $`B_{m-1}`$. Their sites are over $`B_m`$, so by 1 their weights are in $`\mathfrak B`$, and (S0) applies.
- *Step 3.* Let $`e`$ be a vertical link at depth $`k`$ with both ends over $`B_{m-1}`$. All its plaquettes except the lower one are in $`\Pi`$. If $`e`$ does not touch $`x_0^-`$, apply (S2). If $`k=a+1`$, treat the links at $`x_0^-`$ at the end by (S3). All its hypotheses hold, in particular $`h_x`$ for the $`x`$ in the column of $`x_0`$ up to depth $`a`$ are in $`F`$. So $`\mathcal B_e\subset\mathfrak B`$ for all these $`e`$, $`\mathfrak B`$ contains the functions of $`w_{e^-}`$, and a new operator $`T_{F,\Pi}`$ is in $`\mathfrak B`$ with all these $`e`$ and all $`h_x`$ of step 1 (and $`h_{x_0^-}`$) in $`F`$ and all lower plaquettes in $`\Pi`$.
- *Step 4.* Let $`x=(-k,y)`$ with $`y\in B_{m-2}`$. Then $`\hat E_x(g)\in\mathfrak B`$ and $`\hat W_x(g)\in\mathfrak B`$. By (12) $`\hat E_{x^-}(g)\in\mathfrak B`$ if $`x\ne x_0`$. For $`x=x_0`$ (12) gives $`\hat E_{x^-}(g)Z(g)\in\mathfrak B`$, because $`\hat E_{x^-}(g)`$ and $`\hat W_x(g)`$ commute.

This is $`H(k+1,m-2)`$. In a finite slice the induction ends at the deepest layer, where there are no lower plaquettes and no $`x^-`$. If $`x_0`$ itself is in the deepest layer, then (12) gives $`Z(g)\in\mathfrak B`$ there. Since $`M`$ is arbitrary, we have proved:

*(15) $`\mathcal B_e\subset\mathfrak B`$ for all right links and all vertical left links $`e`$, and $`\hat E_x(g),Z(g)\in\mathfrak B`$ for all left sites $`x`$ and all $`g\in G`$.*

### End of the proof

Let $`\Psi\in\mathcal K`$. We show $`\Psi\in\mathcal N`$. The vectors $`X\Omega\otimes v`$ with $`X`$ local and $`v\in V_\rho`$ span a dense set in $`\mathcal H\otimes V_\rho`$. The projection onto $`\mathcal K`$ is the average over the gauge transformations at the left sites (with $`\rho^{-1}`$ at $`x_0`$). $`\Omega`$ is gauge invariant, and $`X`$ commutes with $`R_x(g)`$ for all $`x`$ off a finite set. So the projection of $`X\Omega\otimes v`$ is $`\hat X\Omega`$ with a local operator $`\hat X:\mathcal H\to\mathcal H\otimes V_\rho`$ that satisfies $`R_x(g)\hat XR_x(g)^{-1}=\rho(g)^{\delta_{x,x_0}}\hat X`$ for the left sites. The vectors $`\hat X\Omega`$ are dense in $`\mathcal K`$. We enlarge the finite set $`F`$ of the links of $`\hat X`$ such that it consists of all $`h_x`$ with $`x`$ in a set $`S_F`$ of left sites, of the vertical links with both ends in $`S_F`$, and of right links, where $`x_0\in S_F`$, and $`x\in S_F`$ and $`z(x)\lt -1`$ imply $`x+\hat e\in S_F`$.

The variables $`(\tau_x)_{x\in S_F}`$, $`(w_e)`$ and the right links $`u`$ are coordinates on $`G^F`$ that preserve the Haar measure. The part $`R_x^F(g)`$ of $`R_x(g)`$ that acts on the links of $`F`$ is the left translation $`\tau_x\to g\tau_x`$, for $`x\in S_F`$. Put $`X_j=A_j^*\hat X\in\mathcal A_F`$, so $`\hat X=\sum_jA_jX_j`$. $`X_j`$ commutes with $`R_x(g)`$ for $`x\in S_F`$, hence with $`R^F_x(g)`$. The commutant of all left translations of the $`\tau_x`$ on $`L^2(G^F)`$ is generated by the right translations $`\tau_x\to\tau_xg`$ (at fixed $`w,u`$ and fixed other $`\tau`$), written $`\hat T_x(g)`$, and by $`B(L^2(w,u))`$, that is by the $`\mathcal B_e`$, $`e\in F`$. $`\hat T_x(g)`$ is the product of the commuting operators $`\hat E_x(g)`$, $`\hat E_{x^-}(g)^{-1}`$ if $`x^-\in S_F`$, and $`\hat W_e(g)^{-1}`$ for the vertical links $`e\in F`$ at $`x`$. By (15) all these operators, restricted to $`\mathcal K`$, are in $`\mathfrak B`$.

Let $`\mathfrak A_0`$ be the $`*`$-algebra generated by the $`\hat T_x(g)`$ and the $`\mathcal B_e`$, $`e\in F`$. For a generator $`Y`$ the operator $`YA_i`$ is a linear combination of the $`A_jY`$, because $`\hat T_{x_0}(g)`$ maps $`\rho(\tau_{x_0})e_i`$ to $`\rho(\tau_{x_0})\rho(g)e_i`$ and all other generators commute with $`A_i`$. So the span of the $`A_jY\Omega`$, $`Y\in\mathfrak A_0`$, equals the span of the $`YA_j\Omega`$. The latter vectors lie in $`\mathcal N`$, since $`A_j\Omega\in\mathcal N`$ and $`Y`$ commutes with $`\mathfrak C`$. By Kaplansky's density theorem $`X_j`$ is the strong limit of a bounded sequence in $`\mathfrak A_0`$, on $`L^2(G^F)`$ and by Lemma 11 on $`\mathcal H`$. So $`A_jX_j\Omega\in\mathcal N`$ and $`\hat X\Omega\in\mathcal N`$. $`\square`$

*Where the hypotheses enter.* $`k\gt 0`$ makes $`T`$, $`K_e`$ and $`\Theta`$ injective. (F) lets a lower plaquette transmit the full information on $`w_{e^-}`$. $`D\ge2`$ gives the plaquettes that join neighbouring layers and the $`q\ge2`$ vertical links at $`x_0^-`$. In the chain of Proposition 2 there is no such plaquette, and the words are not dense.

## 10. One tension for each class: proof of Theorem 3

Let $`f(R,T)=-\log\langle W_\rho(R,T)\rangle`$.

**Time direction.** By (8) $`\langle W_\rho(R,T)\rangle=\int\lambda^Td\mu_R(\lambda)`$ with a probability measure on $`[0,1]`$. In a limit state it is positive (Section 7), and on a finite slice too, because $`T`$ is injective. So $`f`$ is finite, $`f(R,0)=0`$, $`f\ge0`$, and by the inequality of Cauchy and Schwarz $`f`$ is concave in $`T`$. So $`f(R,T)/T`$ does not increase in $`T\ge1`$.

**Space direction.** *On a slice with a cycle of even length $`N\ge4`$ in the $`z`$ direction, for $`1\le R\le N-1`$,*

```math
f(R,T)\ge\tfrac12\big(f(R-1,T)+f(R+1,T)\big),\qquad f(0,T)=0.\tag{16}
```

*$`R`$ odd.* Let $`R_1=\frac{R-1}2`$ and $`R_2=\frac{R+1}2\le\frac N2`$. Place the loop such that its static sides are at $`z=-R_1`$ and $`z=R_2`$. For $`i=1,2`$ let $`h^{(i)}`$ be the matrix of the half loop on the left side with the static side at $`z=-R_i`$, as in Section 8. Then $`\langle W_\rho(R,T)\rangle=d_\rho^{-1}\sum_{j,j'}\mathbb E[h^{(1)}_{jj'}\overline{\theta h^{(2)}_{jj'}}]`$. Conditioning on the planes $`z=0`$ and $`z=N/2`$ as in Section 8 and the inequality of Cauchy and Schwarz give $`\langle W_\rho(R,T)\rangle^2\le\langle W_\rho(2R_1,T)\rangle\langle W_\rho(2R_2,T)\rangle`$. This is (16).

*$`R`$ even.* Then $`2\le R\le N-2`$. Use the reflection $`\theta:z\to-1-z`$. It maps the half $`\{-N/2,\dots,-1\}`$ to the half $`\{0,\dots,N/2-1\}`$. The links that join the halves are the links $`h`$ from $`z=-1`$ to $`z=0`$ and from $`z=N/2-1`$ to $`z=N/2\equiv-N/2`$, at all times. No two of them share a site, so a gauge transformation makes all of them trivial. The loop is gauge invariant. A plaquette that contains such links contains two of them, a link $`l`$ in one half and the link $`\theta l`$. Its weight becomes $`g(U_lU_{\theta l}^{-1})`$ with $`g=f`$ for temporal and $`g=e^\varphi`$ for spatial plaquettes. By $`k\gt 0`$ and (P) $`g=\sum_\lambda g_\lambda\chi_\lambda`$ with $`g_\lambda\ge0`$. As $`g`$ is continuous, $`\sum_\lambda g_\lambda d_\lambda=g(1)\lt \infty`$. Now $`\chi_\lambda(UU'^{-1})=\sum_{a,b}\lambda_{ab}(U)\overline{\lambda_{ab}(U')}`$. So the product of these weights is an absolutely convergent sum $`\sum_\nu B_\nu\overline{\theta B_\nu}`$ with functions $`B_\nu`$ of the left half. The rest of the density is $`H\,\theta H`$ with $`H\gt 0`$. So $`(B,B')\mapsto\mathbb E[B\,\overline{\theta B'}]`$ is a positive semidefinite form on the functions of the left half, at each finite time extent (with the boundary functions 1) and in the limit. Let $`R_1=\frac R2-1`$, $`R_2=\frac R2`$. Place the static sides at $`z=-1-R_1`$ and $`z=R_2`$. With the half loops $`h^{(i)}`$ that start and end at $`z=-1`$ and have the static side at $`z=-1-R_i`$, $`\langle W_\rho(R,T)\rangle=d_\rho^{-1}\sum_{j,j'}\mathbb E[h^{(1)}_{jj'}\overline{\theta h^{(2)}_{jj'}}]`$. By the inequality of Cauchy and Schwarz for this form $`\langle W_\rho(R,T)\rangle^2\le\langle W_\rho(2R_1+1,T)\rangle\langle W_\rho(2R_2+1,T)\rangle`$. This is (16), because $`2R_1+1=R-1`$ and $`2R_2+1=R+1\le N-1`$. $`\square`$

So in a limit state $`f(\cdot,T)`$ is concave on $`\mathbb Z_{\ge0}`$ with $`f(0,T)=0`$, and $`f\ge0`$. Hence $`f(R,T)/R`$ does not increase in $`R\ge1`$, and $`f(R,T)`$ does not decrease in $`R`$.

**Existence and bounds.** Let $`\sigma(\rho)=\inf_{R,T\ge1}\frac{f(R,T)}{RT}\in[0,\infty)`$. The quotient does not increase in $`R`$ and in $`T`$. So it converges to its infimum when $`R,T\to\infty`$ in any way. This gives (a) and (b) with $`\sigma(\rho)`$ in place of $`\sigma(c)`$. Next $`V_\rho(R)/R=\inf_Tf(R,T)/(RT)`$, which decreases to $`\sigma(\rho)`$ when $`R\to\infty`$. By (9) $`E^\infty(\rho,R)\le V_\rho(R)`$, and by Theorem 2(b) with $`\rho`$ at $`(-R,y_0)`$ and $`\rho^*`$ at $`(0,y_0)`$, $`E^\infty(\rho,R)\ge\frac12V_\rho(2R)`$. Both bounds divided by $`R`$ tend to $`\sigma(\rho)`$. This is (c) for $`\sigma(\rho)`$. (Limits of tori are translation invariant, and a translation maps the space $`\mathcal H`$ to itself. So $`E^\infty(\rho,R)`$ does not depend on the position.)

**Comparison.** Let $`[\rho]=[\rho']`$, and let $`C`$ be the constant of Theorem 1(a) for $`\mathcal R=\{\rho',\rho'^*\}`$. Lemma 14 with $`q=(\rho',\rho'^*)`$ and $`q'=(\rho,\rho^*)`$ gives $`E^\infty(\rho',a)\le E^\infty(\rho,a)+2C`$. So

```math
V_{\rho'}(2a)\le2E^\infty(\rho',a)\le2E^\infty(\rho,a)+4C\le2V_\rho(a)+4C.
```

Divide by $`2a`$ and let $`a\to\infty`$. This gives $`\sigma(\rho')\le\sigma(\rho)`$, and by symmetry equality. If $`[\rho']=0`$, use the trivial assignment for $`q'`$. Then $`E^\infty(\rho',a)\le2C`$ and $`V_{\rho'}(2a)\le4C`$. $`V_{\rho'}(R)`$ does not decrease in $`R`$. So $`V_{\rho'}(R)\le4C`$ for all $`R`$ and $`\sigma(0)=0`$. $`\square`$

**The consequence.** If $`\langle W_\rho(R,T)\rangle\le C_0e^{c_0(R+T)-c_1RT}`$, then $`\sigma([\rho])\ge c_1`$ by (b), and (a) for $`\rho'`$ gives $`\langle W_{\rho'}(R,T)\rangle\le e^{-c_1RT}`$.

## 11. Static tension and flux: proof of Theorem 4

**What is known.** Part (a) is known in substance. T. Kanazawa (arXiv:0808.3442, Theorem 2, after Tomboulis and Yaffe) bounds the Wilson loop of every irrep of $`SU(N)`$ by flux quantities of a periodic box that depend on the N-ality only, with the exponent area of the loop over area of the section. His closing note says that C. Borgs and E. Seiler (Commun. Math. Phys. 91 (1983) 329, Lemma II.8) had a very similar result for the Polyakov loop correlator, and that it already implies that 't Hooft's string tension is at most Wilson's. So the inequality $`\sigma(c)\ge\limsup_ne_n(c)/N_n`$ is not new in substance. Part (a) is a transfer matrix form of it. It differs in the group (every compact connected $`G`$ with (W) and (P)), in the infinite time extent and in the additive constant $`C`$. Part (b), the equality of the flux, static and plain loop tensions at a fixed cross section and at every coupling, was not found in the literature. The same paper of Kanazawa reports that at strong coupling Münster obtained the equality of the vortex tension and Wilson's tension to all orders of the expansion. The full text of Borgs and Seiler was not available to us, only its abstract, which announces inequalities between the string tensions of Wilson, Polyakov and 't Hooft.

**(a)** By (16) $`f(\cdot,T)`$ is concave on $`\{0,\dots,N\}`$ with $`f(0,T)=0`$. So $`f(R,T)\ge\frac RNf(N,T)`$ for $`0\le R\le N`$. For $`R=N`$ the path $`\gamma`$ winds around the cycle and starts and ends at the same site $`x`$. The vector $`A\Omega=d_\rho^{-1/2}\rho(U_\gamma)\Omega`$ has the charge $`V_\rho\otimes V_\rho^*`$ at $`x`$, which is a sum of irreps $`\eta`$ of class zero, and no other charge. The vector $`\Omega`$ has flux class 0 through every section, because it is positive and not orthogonal to the constant 1. Multiplication by $`\rho(U_\gamma)`$ adds $`[\rho]`$ (with the orientation of $`\gamma`$) to the flux class through every section. The maps of Section 5 with $`\kappa=0`$ do not change the flux class. So Theorem 1(a) with $`\mathcal R=\{0\}`$, $`q=0`$ and $`q'=\eta`$ at $`x`$, restricted to the flux class $`c=[\rho]`$, bounds $`T`$ on the space of $`A\Omega`$ by $`e^C\Lambda(0,c)`$. So $`\langle W_\rho(N,T)\rangle\le e^{-T(e(c)-C)}`$ and $`f(N,T)\ge T(e(c)-C)`$. This proves the bound. $`C`$ depends on $`G,d,\varphi,f`$ only.

In a limit state keep $`R,T`$ fixed and let $`n\to\infty`$. Then $`f(R,T)\ge RT\limsup_n\frac{e_n(c)-C}{N_n}=RT\limsup_n\frac{e_n(c)}{N_n}`$. So $`\sigma(c)\ge\limsup_ne_n(c)/N_n`$. $`\square`$

**(b)** $`Y`$ is fixed. $`c_Y`$ denotes constants that depend on $`G,d,\varphi,f,\rho,Y`$ only and may change from line to line. We write $`x\approx y`$ if $`|x-y|\le c_Y`$. The *segment* $`S_m`$ is the slice $`\{1,\dots,m\}\times Y`$ with $`m\ge2`$.

*Cutting.* Let $`X`$ be a slice, and let $`H`$ be the set of the $`|Y|`$ links between two neighbouring layers $`z,z+1`$. Remove $`H`$ and all plaquettes that touch $`H`$. Let the rest $`X'`$ consist of slices, that is, of segments with at least 2 layers. Let $`V_H`$ be the sum of the removed terms. Then $`T_X=e^{-V_H/2}(K_H\otimes T_{X'})e^{-V_H/2}`$ and $`|V_H|\le c_Y`$. So for each sector $`\log\|T_X\|\approx\log\|K_H\otimes T_{X'}\|`$. Decompose $`L^2(G^H)`$ by the labels $`J=(J_h)_{h\in H}`$. A label $`J_h`$ gives an additional charge $`J_h`$ or $`J_h^*`$ to each of the two ends of $`h`$. So

```math
\|K_H\otimes T_{X'}\|_{q}=\sup_J\ \prod_{h\in H}k(J_h)\ \|T_{X'}\|_{q+J},
```

where $`q+J`$ means the sum over all assignments of irreps that occur in the tensor products of the charges of $`q`$ and $`J`$ at the sites. We have $`0\lt k(J_h)\le k(0)`$.

*Upper bounds.* Let $`q'`$ occur in $`q+J`$, where $`q`$ has values in $`\{0,\rho,\rho^*\}`$ and the small irreps and at most 2 charges. By Theorem 1(a) for the set $`\mathcal R`$ of small irreps, applied to each component of $`X'`$, $`\log\|T_{X'}\|_{q'}\le\log\|T_{X'}\|_{\bar q}+c_Y`$, where $`\bar q_x`$ is the small irrep of the class of $`q'_x`$. This is uniform in $`J`$. Theorem 1(b) with class flows inside one layer, which is connected, moves the charges of each layer to the site $`y_0`$ of the layer, at the cost $`c_Y`$. So only the total class in each layer matters.

*Segments.* For a class $`c`$ let $`\varepsilon_m(c)=E(q)`$ on $`S_m`$ for the charge $`m_c`$ at $`(1,y_0)`$ and $`m_{-c}`$ at $`(m,y_0)`$. By Section 6 $`\varepsilon_m(c)\ge0`$. Complex conjugation commutes with $`T`$ and replaces all charges by their duals, so $`\varepsilon_m(-c)=\varepsilon_m(c)`$. Write $`a_m=\log\Lambda(0)`$ on $`S_m`$.

*Joining two segments.* Cut $`S_{m+m'}`$, $`m,m'\ge2`$, between the layers $`m`$ and $`m+1`$. For the charge 0 the total class of $`J`$ is zero by the Gauss law, so $`a_{m+m'}\approx a_m+a_{m'}`$ (for the lower bound take $`J=0`$). For the charges of $`\varepsilon_{m+m'}(c)`$ take for the lower bound $`J`$ small of class $`c`$ on the link at $`y_0`$ and 0 elsewhere. This gives $`\log\Lambda\ge a_m-\varepsilon_m(c)+a_{m'}-\varepsilon_{m'}(c)-c_Y`$. So

```math
\varepsilon_{m+m'}(c)\le\varepsilon_m(c)+\varepsilon_{m'}(c)+c_Y .
```

The numbers $`\varepsilon_m(c)+c_Y`$ are subadditive and bounded below. By Fekete's lemma $`\sigma_Y(c)=\lim_m\varepsilon_m(c)/m`$ exists and lies in $`[0,\infty)`$.

*Tori.* Cut $`\mathbb Z/N\times Y`$ at one section. The rest is $`S_N`$. In the flux class $`c`$ the total class of $`J`$ is $`\pm c`$, so the charges on $`S_N`$ have total class $`c`$ in one end layer and $`-c`$ in the other one. Both bounds give $`\log\Lambda(0,c)\approx a_N-\varepsilon_N(c)`$ up to a constant that is the same for all $`c`$. For $`c=0`$ this is $`\log\Lambda(0)`$, because $`\Omega`$ has flux class 0. So $`e_{N,Y}(c)\approx\varepsilon_N(c)`$, and $`\lim_Ne_{N,Y}(c)/N=\sigma_Y(c)`$.

*Static charges.* On $`\{-n,\dots,n\}\times Y`$ let the charges $`\rho`$ and $`\rho^*`$ be at $`(z_1,y_0)`$ and $`(z_2,y_0)`$ with $`z_1\lt z_2`$. Replace them by the small irreps of their classes, at the cost $`c_Y`$ (Theorem 1). If there is exactly one layer to the left of $`z_1`$, move the charge to it with a class flow on one link, and do the same on the right side. The new positions satisfy $`z_1'\le z_1\lt z_2\le z_2'`$, and outside of them there are no layers or at least two layers on each side. Cut on the outside of $`z_1'`$ and of $`z_2'`$ where there are layers. By the Gauss law on the outer segments, which have no charges of $`q`$, the total classes of $`J`$ are zero. So the outer segments give the same factors with and without the charges, up to $`c_Y`$, and

```math
E\approx\varepsilon_{m}(c),\qquad m=z_2'-z_1'+1\in\{z_2-z_1+1,\dots,z_2-z_1+3\}.
```

So $`E/(z_2-z_1)\to\sigma_Y(c)`$ when $`z_2-z_1\to\infty`$, uniformly in $`n`$ and in the positions. With $`z_{1,2}=\mp a`$ this is the first equality.

*Plain loops.* Let $`E'_n`$ be the static energy for $`\rho`$ at $`(-a,y_0)`$ and $`\rho^*`$ at $`(0,y_0)`$. By (9) and Theorem 2(a)

```math
\frac{E_n(\rho\text{ at }-a,\rho^*\text{ at }a)}{2a}\le\frac{V_n(\rho,2a)}{2a}\le\frac{2E'_n}{2a}=\frac{E'_n}{a}.
```

Both ends tend to $`\sigma_Y(c)`$ uniformly in $`n\ge a`$. $`\square`$

## 12. Two dimensions and the chain

### Two space-time dimensions

*Proof of Proposition 1.* For $`d=2`$ the slice is a ring of $`L`$ links without plaquettes, and $`T=K`$. With charges $`\rho`$, $`\rho^*`$ at distance $`R`$ the label is constant on each of the two arcs, $`r`$ on the arc of length $`R`$ and $`s`$ on the other one, and $`E(q)=\min[R\,u(r)+(L-R)u(s)]`$ over the pairs for which $`V_\rho`$ occurs in $`V_r\otimes V_s`$ or in $`V_r\otimes V_s^*`$ (depending on the orientation). For $`\lambda\ne0`$ the function $`|\chi_\lambda|/d_\lambda`$ is less than 1 on an open set and $`f\gt 0`$, so $`u(\lambda)\gt 0`$. By (W) $`u(\lambda)\to\infty`$, so $`u_1=\min_{\lambda\ne0}u(\lambda)\gt 0`$. If $`s=0`$ then $`r`$ is $`\rho`$ or $`\rho^*`$ and the value is $`R\,u(\rho)`$. If $`s\ne0`$ the value is at least $`(L-R)u_1`$. So $`E(q)=R\,u(\rho)`$ as soon as $`(L-R)u_1\gt R\,u(\rho)`$. For the trivial charge the energy is 0. For $`SU(2)`$ with the Wilson action $`u(n)=\log(I_1(2b)/I_{n+1}(2b))`$ is strictly increasing in $`n`$, so $`E_{3/2}-E_{1/2}=R(u(3)-u(1))`$ grows linearly on long rings. $`\square`$

The proof of Theorem 1 breaks at (G2): a site of a ring lies on no short closed path.

### The chain

*Proof of Proposition 2.* *The static part.* The graph is not a slice in the sense of Section 1, because its plaquettes have two sites and two links. Section 2 uses only that the slice is a finite graph with plaquette terms that are gauge invariant functions of the links. Section 3 does not refer to the lattice. In Sections 4 and 5 let $`W_n(o)`$ be the set of sites at distance at most $`n\ge1`$ from $`o`$, and for $`x\in W_n`$ let $`p_x`$ be the pair of links that joins $`x`$ to a neighbour in $`W_n`$. We go through the places where the lattice enters, with $`D=2`$ in all constants.

- (G1) $`|W_n(o)|\le2n+1\le(2n+1)^2`$, and $`W_n(o)`$ is the whole chain for large $`n`$. (G3) holds. In place of (G2), $`p_x`$ is a closed path of two links with both sites in $`W_n`$. The site $`x`$ lies on exactly two links of $`p_x`$, and they are distinct. This is all that the proof of Lemma 6 uses of $`p_x`$, for the site $`x`$ itself in (i) and for the sites $`y`$ with $`x\in p_y`$ in (ii).
- Lemma 6: at most $`4=2D`$ links meet at a site. So the levels of the small irreps at $`x`$ add up to at most $`2D`$.
- Lemma 7: a link lies in $`p_x`$ for at most 2 sites $`x`$, and $`2\le P=6`$. At most $`2D=4`$ links of $`\partial W`$ meet at a site. The path $`p_x`$ has $`2\le4`$ links, so $`U(\partial W)`$ appears at most twice. Since $`w\ge0`$ and all constants are nonnegative, the bounds of Lemma 7 stay true. A chain has at most $`2|W|`$ links with both ends in $`W`$, so $`|E(W)|\le D|W|`$.
- Section 5: $`|B_n|\le4|W_n|=2D|W_n|`$. A site lies on at most $`2\le2D(D-1)=4`$ plaquettes, and a plaquette with a link in $`B_n`$ contains a site of $`W_n`$. In a step (B) the link $`e_0`$ is in $`E(W_n)`$ for all $`n\ge1`$.

All other steps are unchanged, so (5) and (6) hold with the constants for $`D=2`$.

*The plain line.* $`T`$ is the tensor product over the $`L`$ pairs of links of one operator $`T_1`$ on $`L^2(G^2)`$. So the process of Section 6 consists of $`L`$ independent copies of one process $`(U^{(s)},U'^{(s)})`$. The static sides are trivial in the temporal gauge. For the line along the links $`e_i`$ of $`R`$ consecutive pairs

```math
\langle W_\rho(R,t)\rangle=\frac1{d_\rho}\mathbb E\,\mathrm{Tr}\big[\rho(U^{(0)}_1)\cdots\rho(U^{(0)}_R)\rho(U^{(t)}_R)^{-1}\cdots\rho(U^{(t)}_1)^{-1}\big].
```

The law of one pair is invariant under $`U^{(s)}\to gU^{(s)}`$, $`U'^{(s)}\to gU'^{(s)}`$ for all $`s`$. So $`\mathbb E[\rho(U_R^{(0)})\rho(U_R^{(t)})^{-1}]`$ commutes with $`\rho(g)`$ and is the number $`\langle W_\rho(1,t)\rangle`$. By induction $`\langle W_\rho(R,t)\rangle=\langle W_\rho(1,t)\rangle^R`$. So the rate is $`R\,e_\rho`$ with $`e_\rho=V_\rho(1)`$.

*$`e_\rho`$ is not a function of the class.* Let $`G`$ be no torus. Then there are nontrivial irreps of class zero, for example the highest root. For $`\rho=0`$, $`e_0=0`$. Let $`\rho\ne0`$ have class zero. By (9) $`e_\rho\ge E(q)`$ with $`\rho,\rho^*`$ at the two sites of the chain with $`L=1`$. The sector $`S(q)`$ has a maximal eigenvector $`\Psi`$, since $`T_1`$ is compact. If $`E(q)=0`$, then $`\Lambda(0)|\Psi|^2=\langle\Psi,T_1\Psi\rangle\le\langle|\Psi|,T_1|\Psi|\rangle\le\Lambda(0)|\Psi|^2`$ with the pointwise norm. The kernel is positive, so equality forces $`\Psi(U)=|\Psi|(U)\,v`$ with a fixed vector $`v`$ and $`|\Psi|=\mathrm{const}\cdot\Omega`$. Then the covariance of $`\Psi`$ and the invariance of $`\Omega`$ show that $`v\ne0`$ is invariant, which contradicts $`\rho\ne0`$. So $`e_\rho\gt 0`$. $`\square`$

## 13. Proof of Theorem 5

Here $`G=SU(2)`$, $`k(n)=I_{n+1}(2b)/b`$, and the slice is a torus. Irreps $`n_1,\dots,n_s`$ have an invariant exactly when the sum is even and each label is at most the sum of the others.

**Lemma 8 (lowering).** For an integer $`K\ge1`$ let $`\phi_K(n)=n`$ for $`n\le K`$, and otherwise let $`\phi_K(n)`$ be the number in $`\{K-1,K\}`$ with the parity of $`n`$. If $`n_1,\dots,n_s`$ have an invariant, so have $`\phi_K(n_1),\dots,\phi_K(n_s)`$.

*Proof.* For $`s\ge4`$ an invariant exists exactly when there are intermediate labels such that a chain of triples has invariants. So it is enough to treat $`s\le3`$ (apply the case $`s=3`$ to each triple). The parity of the sum is kept. Since $`\phi_K=\phi_K\circ\phi_{K+1}`$, we may start from the largest label that occurs and lower the cap by one at a time. So we may assume that all labels are at most $`K+1`$. Then $`\phi_K`$ replaces $`K+1`$ by $`K-1`$ and fixes the rest. For $`s=1`$ the label is 0 and for $`s=2`$ the two labels are equal. Let $`s=3`$ and $`n_1\le n_2+n_3`$. If $`n_1`$ is changed, its image is $`K-1`$. If neither $`n_2`$ nor $`n_3`$ is changed the inequality stays true, and if one of them is changed its image is $`K-1`$ and the inequality is true. If $`n_1`$ is not changed, then $`n_1\le K`$. If both others are changed the right side is $`2K-2\ge n_1`$ for $`K\ge2`$, and for $`K=1`$ the labels are $`n_2=n_3=2`$, so $`n_1`$ is even and at most 1, that is $`n_1=0`$. If only $`n_2`$ is changed the right side is $`K-1+n_3`$. This is at least $`n_1`$ unless $`n_3=0`$ and $`n_1=K`$, and that is excluded by parity, since $`n_2=K+1`$. $`\square`$

**Lemma 9 (gain and cost).** If $`n\ge K+1`$ and $`n\geq2`$ then $`k(n-2)/k(n)\ge1+(K+1)(K+2)/b^2`$. So $`k(\phi_K(n))/k(n)`$ has the same lower bound when $`\phi_K(n)\ne n`$. Moreover $`k(n)/k(n+2)\le(1+(n+3)/b)^2`$.

*Proof.* The recurrence $`I_{\nu-1}(x)-I_{\nu+1}(x)=\frac{2\nu}xI_\nu(x)`$ with $`x=2b`$ gives $`I_{n-1}/I_{n+1}=1+\frac nb\,I_n/I_{n+1}`$ and $`I_n/I_{n+1}\ge(n+1)/b`$. So the ratio is at least $`1+n(n+1)/b^2`$. Since $`I_{\nu+2}\le I_{\nu+1}`$, it also gives $`I_\nu/I_{\nu+1}\le1+(\nu+1)/b`$. Use this for $`\nu=n+1,n+2`$. $`\square`$

**Lemma 10 (the move at the charge).** Let the site 0 have the links $`\pm x,\pm y`$ in one lattice plane, and let $`p_1,p_2`$ be the plaquettes at 0 on $`+x,+y`$ and on $`-x,-y`$. They share only the site 0. Let the charge at 0 change from $`n'`$ to $`n=n'\pm2\ge0`$. Then adding 2 to the four labels of $`p_1`$, or to the four labels of $`p_2`$, gives an allowed labelling for the new charge. If the labels on $`p_1,p_2`$ are at most $`K`$, this costs at most the factor $`(1+(K+3)/b)^8`$.

*Proof.* Parity is kept. At a corner of the chosen plaquette other than 0 two labels grow by 2, and each inequality stays true. At 0 with $`n=n'+2`$ three labels grow by 2, and each inequality stays true. At 0 with $`n=n'-2`$ let $`e_*`$ be a link at 0 with the largest label $`n_*`$. Choose the plaquette that does not contain $`e_*`$ and let $`g,h`$ be its links at 0. Check each label against the sum of the others.
- The charge $`n'-2`$: its value drops and the sum of the others grows.
- $`n_*`$: the others change by $`+2+2-2\gt 0`$.
- $`n_g+2`$: the others contain $`n_*\ge n_g`$, $`n_h+2\ge2`$ and $`n'-2\ge0`$. The same holds for $`h`$.
- Any other link has a label at most $`n_*`$, and $`n_*`$ is among the others.

Each of the four links costs at most $`(1+(K+3)/b)^2`$ by Lemma 9. $`\square`$

**Proof of Theorem 5.** Let $`q'`$ have the charge $`n'`$ and $`q`$ the charge $`n'\pm2`$ at the site 0. Let $`F_0`$ be the set of the 8 links of $`p_1,p_2`$ and $`W_0`$ the set of their 7 sites. Since $`K\ge b\sqrt\Gamma`$, Lemma 9 gives $`k(\phi_K(n))\ge\Gamma k(n)`$ whenever $`\phi_K(n)\ne n`$.

*Clusters.* Call a link large if its label exceeds $`K`$. Two links are connected if they share a site. Let $`\gamma(r)`$ be the union of the connected components of the set of large links that touch $`W_0`$. Let $`W_\gamma=W_0\cup(\text{sites of }\gamma)`$ and let $`B_\gamma`$ be the set of links that touch $`W_\gamma`$. Let $`\gamma`$ be a finite link set each of whose components touches $`W_0`$. Then $`\gamma(r)=\gamma`$ holds exactly when all links of $`\gamma`$ are large and no other link of $`B_\gamma`$ is large. Indeed, if $`\gamma(r)=\gamma`$, a large link in $`B_\gamma`$ touches $`W_0`$ or a site of $`\gamma`$, so it lies in $`\gamma(r)`$. Conversely, under the stated condition a large link that touches $`W_0`$ or a link of $`\gamma`$ lies in $`B_\gamma`$, so in $`\gamma`$. So $`\gamma`$ is a union of components of the set of large links and contains every component that touches $`W_0`$, and each of its components touches $`W_0`$. So the event depends only on $`r|_{B_\gamma}`$, and the operators of Section 2 with $`W=W_\gamma`$, taken over all $`\gamma`$ and all labellings of $`B_\gamma`$ with this property, satisfy $`\sum_iD_i^*D_i=1`$ on $`S(q')`$.

*The new labels.* Replace $`r_e`$ by $`\phi_K(r_e)`$ for $`e\in\gamma`$. At a site $`x\in W_\gamma`$ every large link belongs to $`\gamma`$. So all labels at $`x`$ are replaced by their images under $`\phi_K`$, the charge is its own image (its label is at most $`K`$), and Lemma 8 gives an invariant at $`x`$. Now all labels on $`F_0`$ are at most $`K`$, and Lemma 10 gives $`r'`$ with the new charge. The changed links have both ends in $`W_\gamma`$, and $`w_i\le w_\gamma:=(1+(K+3)/b)^8\,\Gamma^{-|\gamma|}`$.

*Oscillation.* Adding the links of $`\gamma`$ one at a time, each connected to $`W_0`$ or to earlier ones, adds at most one site each time. So $`|W_\gamma|\le7+|\gamma|`$. A site lies on at most $`2D(D-1)`$ plaquettes, and one plaquette contributes at most $`4b`$. So $`\mathrm{osc}\mathcal V_\gamma\le8bD(D-1)(|\gamma|+7)`$.

*Counting.* $`F_0\cup\gamma`$ is connected and contains 0. A connected graph with $`j`$ edges has a closed walk from 0 that uses each edge twice. $`|F_0\cup\gamma|\le|\gamma|+8`$, so $`F_0\cup\gamma`$ is the set of edges of a walk of length $`2|\gamma|+16`$ (repeat a step back and forth if there are fewer edges). There are at most $`(2D)^{2|\gamma|+16}`$ such walks, and given $`F_0\cup\gamma`$ there are at most $`2^8`$ choices of $`\gamma\cap F_0`$.

*Sum.* Lemma 1(b) gives

```math
\frac{\Lambda(q')}{\Lambda(q)}\le2^8(2D)^{16}(1+(K+3)/b)^8e^{56bD(D-1)}\sum_{m\ge0}\Big(\frac{(2D)^2e^{8bD(D-1)}}\Gamma\Big)^m=e^{C_2},
```

because the ratio in the sum is $`\frac12`$. The same holds with $`q,q'`$ exchanged. `verify.py` evaluates $`C_2`$ in interval arithmetic with the smallest admissible $`K`$. $`\square`$

## 14. What stays open

- *The area law.* No lower bound for any tension is proved. The question of block YM-C2, an area law for $`SU(2)`$ in three dimensions at every coupling, stays open. Theorem 3 shows that it is one question for all half-integer spins, and that a bound with any perimeter term improves by itself to $`e^{-\sigma RT}`$. Theorem 4(a) shows that a linear lower bound for the electric flux energy on tori would be sufficient.
- *The converse of Theorem 4(a) in the full limit.* Equality of $`\sigma(c)`$ with the flux tension is proved when the cross section $`Y`$ is fixed. When all sides tend to infinity only $`\sigma(c)\ge\limsup e_n(c)/N_n`$ is proved.
- *Other limits.* Theorem 3 is for limits of even tori in which the time extent goes to infinity first. Free boxes and other orders of the limits are not treated. Uniqueness of the limit state is not claimed, and $`\sigma(c)`$ may depend on the limit state.
- *Loops.* The loops are rectangles in a plane that contains the time axis. For the isotropic action on isotropic limits this is no restriction. For $`\varphi\ne\log f`$ spatial loops are not treated.
- *Groups.* The Wilson action of groups with $`U(1)`$ factors satisfies the hypotheses of Theorem 2 but not (W), because the gain of the filling is only of order $`\ell^2/n`$ at a large abelian charge $`n`$. Disconnected groups are not treated.
- *Constants.* The constant $`C`$ of Theorem 1 is explicit in principle, and it is astronomically large. All statements are at fixed lattice spacing. Theorem 5 has a much smaller constant, for $`SU(2)`$ and for one-site changes.
