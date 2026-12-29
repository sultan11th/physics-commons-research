# The two-cube gap test for four-dimensional SU(2) at weak coupling

## 0. Setting and results

SU(2) Wilson theory on periodic four-dimensional tori, weight $`\prod_p e^{b\,\mathrm{tr}U_p}`$, normalized Haar measure, so $`\beta_W=2b`$. The block (PC-141, YM-R11) fixes $`b=10`$.
$`Z(n_0,n_1,n_2,n_3)`$ is the partition function, $`Z_N=Z(N,N,N,N)`$, $`Q_N(b)=Z_{2N}(b)/Z_N(b)^{16}`$.
$`T`$ is the transfer matrix on gauge invariant functions of a spatial slice $`N^3`$. Its eigenvalues are $`\lambda_0\gt \lambda_1\ge\lambda_2\ge\dots\ge 0`$ with multiplicity.

For $`L\ge1`$ put $`M_L(b)=\frac18\left[(1+2/b)^L-1\right]`$.
For $`0\lt |k|\le\pi`$ and $`c=\cos(k/2)`$ put $`\kappa(k)=\frac{1}{4c(1-c)}`$ if $`c\ge\frac12`$ and $`\kappa(k)=1`$ if $`c\lt \frac12`$.
Since $`4c(1-c)`$ increases from 0 to 1 when $`c`$ falls from 1 to $`\frac12`$, $`\kappa`$ is continuous, nonincreasing in $`|k|`$ and at least 1.
Put $`f_2=1`$ and $`f_N=N/(N-1)`$ for $`N\ge3`$, and

```math
G_N=\frac1{N^2}\sum_{(k_2,k_3)\ne0}\frac1{2\pi}\int_{-\pi}^{\pi}\min\{\kappa(k_0),\,f_N\kappa(k_2),\,f_N\kappa(k_3)\}\,dk_0,\qquad k_2,k_3\in\tfrac{2\pi}N\mathbb Z\cap(-\pi,\pi],
```

where a term with $`k_j=0`$ is left out of the minimum.

**Theorem A.** Let $`N\ge2`$, $`b\gt 0`$ and $`m=\frac14-M_N(b)G_N\gt 0`$. Then $`T`$ on the $`N^3`$ torus has three orthonormal eigenvectors, orthogonal to the vacuum, one in the sector of centre charge $`e_i`$ for each direction $`i=1,2,3`$, with eigenvalue at least $`\left(1-\frac{M_N(b)}{N^2m}\right)\lambda_0`$.

**Theorem B.** For every $`N\ge2`$ and every $`b\ge2.5N`$ these eigenvalues are at least $`(1-3/N^2)\lambda_0`$, and $`Q_N(b)\le2\cdot10^{-4}`$.

**Theorem C.** $`Q_8(b)\le0.8948`$ for every $`b\ge10`$. Moreover $`Q_N(b)\lt 0.9696`$ for ($`N=8`$, $`b\ge9.6`$), ($`N=16`$, $`b\ge23`$) and ($`N=24`$, $`b\ge40`$).

**Corollary D.** (i) At $`b=10`$ and $`N=8`$ the hypotheses $`Q_8\ge0.97`$, $`0.96975`$, $`0.96965`$, $`0.96960`$ of the published tests are false. (ii) If one of these tests holds at coupling $`b`$ with base side $`N\ge2`$, then $`N\gt 0.4\,b`$. (iii) If $`\lambda_1\le(1-\varepsilon)\lambda_0`$ holds on all cubic tori, then $`\varepsilon\le3/\lfloor0.4b\rfloor^2`$ for $`b\ge5`$. At $`b=10`$, $`\varepsilon\le0.0679`$. If only sides $`N\ge4`$ are admitted, then $`\varepsilon\le0.0891`$ at $`b=10`$.

What is proved here in writing: all lemmas. What the program certifies: the numbers in sections 6 and 8 (interval arithmetic).

Credit. The method is not new. The new part is the set of explicit finite volume constants.

- Infrared bound. Lemma 2 and Lemma 3 are the infrared bound for Polyakov loops of C. Borgs and E. Seiler, Commun. Math. Phys. 91 (1983) 329, equation (III.59), worked out again in the diploma thesis of A. Knowles (2005), equations (3.237) to (3.243). Their weight is $`e^{J_E\mathrm{Re}\chi}`$, so $`J_E=b`$. For SU(2) they gain a factor two (text after (III.61) and (III.63)). In the normalization $`P=\frac12\mathrm{tr}`$ their constant is then $`\frac18[(1+4/b)^L-1]`$. Lemma 2 has $`\frac18[(1+2/b)^L-1]`$. The gain comes from treating SU(2) as the unit sphere of $`\mathbb R^4`$ and not as a subset of the complex $`2\times2`$ matrices, so that the noise in step 4 is half as large. For a single layer Borgs and Seiler make this remark themselves (after (III.15)), and for $`L=1`$ our constant agrees with their (III.17). For $`L\ge2`$ we found the better constant in no source that we could open. Of the paper of E. T. Tomboulis and L. G. Yaffe, Commun. Math. Phys. 100 (1985) 313, on the same theory we could read only the abstract. The gain is needed here. With $`1+4/b`$ the constant for $`L=8`$, $`b=10`$ is $`1.7197\ldots`$, larger than the value $`S=0.777\ldots`$ of section 8, and the bound on $`\rho`$ there is empty. The proof of Lemma 2 also avoids unbounded operators.
- Variational step. Theorem A applies the summed order operator $`\Phi=\sum_yP_y`$ to the vacuum and bounds the energy of the resulting state by a double commutator type quantity divided by the long-range order. This is the mechanism of P. Horsch and W. von der Linden and of T. Koma and H. Tasaki, J. Stat. Phys. 76 (1994) 745, Theorem 2.2 and section 2.3 (we read the first through the second). There the excitation energy is at most a constant divided by the number of sites. Here it is $`M_N/(N^2m)`$, with $`N^2`$ the number of columns.
- Flux. The electric flux sectors and the fact that a closed loop creates flux are in Borgs and Seiler, (II.32) to (II.35), after 't Hooft. The type of Lemma 6 is also known.
- New are the constant of Lemma 2 for $`L\ge2`$ and the finite volume consequences with explicit constants: Theorems A, B, C and Corollary D.

### Transfer matrix

Fix one direction as time, with period $`n`$. A slice configuration is $`V=(V_l)`$, $`l`$ over the links of the slice. Let
$`K(V,V')=\prod_l e^{b\,\mathrm{tr}V_lV_l'^\dagger}`$, let $`w(V)=\exp(b\sum\mathrm{tr}U_p)`$ over the plaquettes in the slice, and let $`\hat T=w^{1/2}Kw^{1/2}`$ on $`L^2`$ of the slice. Let $`\Pi`$ be the projection on gauge invariant functions.
Write $`V_l=v_0+i\,v\cdot\sigma`$ with a unit vector in $`\mathbb R^4`$. Then $`\mathrm{tr}V_lV_l'^\dagger=2\,v\cdot v'`$ and $`e^{2b\,v\cdot v'}=\sum_m(2b)^m(v\cdot v')^m/m!`$ is a positive definite kernel. So $`\hat T\ge0`$. It has a continuous strictly positive kernel on a compact space, so it is trace class. It commutes with $`\Pi`$, because $`K`$ and $`w`$ are invariant when both arguments are gauge transformed together.
Gauge the links in the time direction to 1 except between two chosen slices, where they form a gauge transformation $`g`$. The integral over $`g`$ gives $`\Pi`$. Hence $`Z=\mathrm{Tr}(\Pi\hat T^n)`$, and $`T=\Pi\hat T\Pi`$.
By the Perron-Frobenius (Jentzsch) theorem $`\lambda_0`$ is a simple eigenvalue of $`\hat T`$ with a positive eigenvector $`\Omega`$. By uniqueness $`\Omega`$ is invariant under every symmetry of $`\hat T`$ given by a measure preserving map of configurations, in particular under gauge transformations and under the centre maps: $`z_i`$ multiplies all links of direction $`i`$ that start at $`x_i=0`$ by $`-1`$. Every plaquette contains none or two of these links with the same $`x_i`$, so $`z_i`$ is a symmetry.
As $`n\to\infty`$ expectations of functions of finitely many slices converge to the vacuum expectation, since $`(\hat T/\lambda_0)^n\to|\Omega\rangle\langle\Omega|`$ in norm.

For functions $`F,F'`$ of two consecutive slices with $`\Pi`$ placed elsewhere,

```math
E[\overline{F(V)}F'(V')]=\frac{\iint D(V',V)\,\overline{F(V)}\,K(V,V')\,F'(V')}{\iint D(V',V)K(V,V')},\tag{0.1}
```

with $`D`$ the kernel of $`w^{1/2}\,\Pi\hat T^{n-1}w^{1/2}`$ (period $`n\ge2`$) or of $`w^{1/2}|\Omega\rangle\langle\Omega|w^{1/2}`$ (vacuum). In both cases $`D`$ is a positive operator, because $`\Pi`$ and $`\hat T`$ commute, and its continuous kernel is pointwise nonnegative. By Mercer's theorem $`D(V',V)=\sum_n\psi_n(V')\overline{\psi_n(V)}`$, uniformly convergent.

## 1. Purity

**Lemma 1.** Let $`r_i=\lambda_i/\lambda_0`$ on the slice $`N^3`$ and $`\epsilon=\sum_{i\ge1}r_i^N`$. Then $`Q_N\le P^8`$ with $`P=\frac{Z(2N,N,N,N)}{Z_N^2}\le\min\left\{\frac{1+\epsilon^2}{(1+\epsilon)^2},\frac1{1+\epsilon}\right\}`$. Moreover $`Q_N\le1`$.

*Proof.* Double the four directions one after the other. With $`P_j`$ the ratio of the partition function after and the square of the one before the $`j`$-th doubling, $`Q_N=P_4P_3^2P_2^4P_1^8`$ by the symmetry of $`Z`$ in its arguments. Each $`P_j=\mathrm{Tr}T_j^{2n}/(\mathrm{Tr}T_j^{n})^2\le1`$, since $`\sum\mu_i^2\le(\sum\mu_i)^2`$ for $`\mu_i\ge0`$. And $`P_1=P=(1+\sum_{i\ge1}r_i^{2N})/(1+\epsilon)^2`$, with $`\sum_{i\ge1}r_i^{2N}\le\epsilon^2`$ and $`\sum_{i\ge1}r_i^{2N}\le\epsilon`$. $`\square`$

The first bound decreases for $`\epsilon\in[0,1]`$. For $`\epsilon\gt 1`$ the second one is below $`\frac12`$. So

```math
\epsilon\ge e_0,\ 0\le e_0\le1\ \Rightarrow\ P\le\max\left\{\tfrac{1+e_0^2}{(1+e_0)^2},\tfrac12\right\}.\tag{1.1}
```

## 2. The sum rule

Let direction 1 have period $`L`$ and be different from the time direction. A column $`x`$ is the set of the $`L`$ links of direction 1 over a transverse point $`x`$ of the slice. $`P_x=\frac12\mathrm{tr}(V_{x,1}\cdots V_{x,L})`$ is the Polyakov loop. $`P_x`$ and $`P'_x`$ are its values at $`V`$ and $`V'`$.

**Lemma 2.** In every state (0.1) and for all complex $`h_x`$,

```math
\tfrac12E\Big|\sum_xh_x(P_x-P_x')\Big|^2\le M_L(b)\sum_x|h_x|^2 .
```

*Proof.* Step 1 (Gaussian form). Regard each link as a vector $`v\in S^3\subset\mathbb R^4`$. For $`w\in\mathbb R^4`$ let $`g(u)=e^{-2b|u|^2}`$. Since $`|v-w|^2+|v'-w|^2=2|w-\frac{v+v'}2|^2+\frac12|v-v'|^2`$ and $`2v\cdot v'=2-|v-v'|^2`$,

```math
e^{2b\,v\cdot v'}=C_b\int_{\mathbb R^4}g(v-w)g(v'-w)\,dw,\qquad C_b\gt 0 .
```

Under the normalized weight $`g(v-w)g(v'-w)`$ one has $`w=\frac{v+v'}2+\xi`$ with $`\xi`$ Gaussian, independent components of mean 0 and variance $`1/(8b)`$. Use this for every link of the slice. The variables $`\xi_l`$ of different links are independent. Write $`E_w`$ for this average at fixed $`V,V'`$. With $`\zeta=2\xi`$ (variance $`\sigma^2=1/(2b)`$ per component)

```math
2w-V=V'+\zeta,\qquad 2w-V'=V+\zeta .
```

$`P_x`$ extends to real multiples of quaternions as a real multilinear function of the $`L`$ links. So $`E_wP_x(2w-V)=P_x(V')`$ and $`E_wP_x(2w-V')=P_x(V)`$.

Step 2 (cross terms). Put $`\delta_x(w,V)=P_x(V)-P_x(2w-V)`$. For $`x\ne y`$ the columns are independent under $`E_w`$, so

```math
(P_x-P_x')(P_y-P_y')=E_w[\delta_x(w,V)]\,E_w[-\delta_y(w,V')]=-E_w[\delta_x(w,V)\delta_y(w,V')].
```

Take one term $`\psi=\psi_n`$ of $`D`$ and let $`A_x(w)=\int\prod_lg(V_l-w_l)\,\delta_x(w,V)\,\psi(V)\,dV`$. Then

```math
\sum_{x\ne y}\bar h_xh_y\iint\overline{\psi(V)}\psi(V')K\,(P_x-P'_x)(P_y-P'_y)=-C\int\Big|\sum_xh_xA_x(w)\Big|^2dw+C\sum_x|h_x|^2\int|A_x(w)|^2dw,
```

with $`C\gt 0`$. Drop the first term, which is not positive. The last term is $`\sum_x|h_x|^2\iint\bar\psi\psi'K\,E_w[\delta_x(w,V)\delta_x(w,V')]`$.

Step 3 (one column). By step 1,
$`E_w[\delta_x(w,V)\delta_x(w,V')]=E_\zeta[(P-P(V'+\zeta))(P'-P(V+\zeta))]=PP'-P^2-P'^2+E_\zeta[P(V+\zeta)P(V'+\zeta)]`$.
Adding the diagonal term $`(P-P')^2`$ gives $`E_\zeta[P(V+\zeta)P(V'+\zeta)]-PP'`$. Sum over $`n`$ and divide by the denominator of (0.1):

```math
\tfrac12E\Big|\sum_xh_x(P_x-P_x')\Big|^2\le\tfrac12\sum_x|h_x|^2\,E\big[E_\zeta[P_x(V+\zeta)P_x(V'+\zeta)]-P_xP'_x\big].\tag{2.1}
```

Step 4 (the noise). The matrices $`e_0=1,e_j=i\sigma_j`$ satisfy $`\sum_\mu(e_\mu)_{\alpha\alpha'}\overline{(e_\mu)_{\beta\beta'}}=2\delta_{\alpha\beta}\delta_{\alpha'\beta'}`$, because $`e_\mu/\sqrt2`$ is an orthonormal basis of the $`2\times2`$ matrices. So for one link

```math
E_\zeta[(v+\zeta)_{\alpha\alpha'}\overline{(v'+\zeta)_{\beta\beta'}}]=v_{\alpha\alpha'}\overline{v'_{\beta\beta'}}+\tfrac1b\,\delta_{\alpha\beta}\delta_{\alpha'\beta'} .
```

Insert this in $`P(V+\zeta)P(V'+\zeta)=\frac14\mathrm{tr}(\cdots)\overline{\mathrm{tr}(\cdots)}`$ and expand over the set $`S`$ of links where the second term is taken. $`S=\emptyset`$ gives $`PP'`$. If $`|S|=k\ge1`$, the ring is cut into $`k`$ segments. A segment with ordered products $`A`$ of $`V`$ and $`A'`$ of $`V'`$ contributes $`\sum_{\alpha\beta}A_{\alpha\beta}\overline{A'_{\alpha\beta}}=\mathrm{tr}AA'^\dagger`$, and an empty segment contributes $`\mathrm{tr}1=2`$. Each factor is at most 2. So the bracket in (2.1) is at most $`\frac14\sum_{k\ge1}\binom Lk(2/b)^k=2M_L(b)`$. The average $`E`$ keeps the inequality because $`D\ge0`$ and $`K\gt 0`$ pointwise. $`\square`$

## 3. The infrared bound

Let the torus have period $`N`$ in directions 1, 2, 3 and $`n_0`$ in direction 0. Let $`\Lambda`$ be the lattice of directions 0, 2, 3, $`C(x)=E[P_0P_x]`$ and $`\hat C(k)=\sum_{x\in\Lambda}e^{ik\cdot x}C(x)`$. Let $`n_j`$ be the period of direction $`j`$.

**Lemma 3.** If $`k_j\ne0`$, then $`0\le\hat C(k)\le M_N(b)\,\frac{n_j}{n_j-1}\kappa(k_j)`$. If $`n_j=2`$, the factor $`\frac{n_j}{n_j-1}`$ can be replaced by 1.

*Proof.* Take $`j`$ as time, $`n=n_j`$, let $`k'`$ be the other two momenta and $`\Phi=\sum_{x'}e^{ik'\cdot x'}P_{x'}`$ on a slice with $`|\Lambda'|`$ columns. Put $`a(t)=\sum_{x'}e^{ik'\cdot x'}C(t,x')=E[\overline{\Phi(0)}\Phi(t)]/|\Lambda'|`$. By translation and reflection invariance $`C(t,x')=C(t,-x')`$ and $`a`$ is real with $`a(t)=a(n-t)`$. So $`a(0)-a(1)=\frac1{2|\Lambda'|}E|\Phi(0)-\Phi(1)|^2\le M_N(b)`$ by Lemma 2.
In an eigenbasis of $`\Pi\hat T`$ on gauge invariant functions, $`a(t)=\sum_{p,q}c_{pq}\lambda_p^{n-t}\lambda_q^t`$ with $`c_{pq}\ge0`$. By $`a(t)=a(n-t)`$ this equals $`\frac12\sum c_{pq}(\lambda_p^{n-t}\lambda_q^t+\lambda_p^t\lambda_q^{n-t})`$. A pair with larger eigenvalue $`\lambda`$ and ratio $`\mu\in[0,1]`$ contributes $`\frac12c\lambda^n(\mu^t+\mu^{n-t})`$. For $`\mu\lt 1`$, summing geometric series,

```math
\sum_{t=0}^{n-1}e^{ikt}(\mu^t+\mu^{n-t})=\frac{(1-\mu^n)(1-\mu^2)}{|1-\mu e^{ik}|^2},\qquad(1+\mu^n)-(\mu+\mu^{n-1})=(1-\mu)(1-\mu^{n-1}).
```

For $`\mu=1`$ both are 0 when $`k\ne0`$. The ratio of the first to the second is $`\frac{1-\mu^n}{1-\mu^{n-1}}\cdot\frac{1+\mu}{|1-\mu e^{ik}|^2}`$. The first factor is at most $`\frac n{n-1}`$, because the mean of $`1,\mu,\dots,\mu^{n-1}`$ is at most the mean of its first $`n-1`$ terms. For the second factor use $`c=\cos(k/2)`$ and $`|1-\mu e^{ik}|^2=(1-\mu)^2+4\mu(1-c^2)`$. If $`c\ge\frac12`$,

```math
|1-\mu e^{ik}|^2-4c(1-c)(1+\mu)=(\mu+1-2c)^2\ge0 .
```

If $`0\le c\lt \frac12`$, $`|1-\mu e^{ik}|^2-(1+\mu)=\mu^2+\mu(1-4c^2)\ge0`$. So the second factor is at most $`\kappa(k)`$. If $`n=2`$, then $`k=\pi`$ and the full ratio is $`\frac{(1-\mu^2)(1+\mu)}{(1-\mu)(1+\mu)^2}=1=\kappa(\pi)`$. $`\square`$

**Lemma 4.** $`E[P_x^2]\ge\frac14`$ on every torus and in the vacuum.

*Proof.* Take direction 1 as time and gauge its links to 1 except the last ones, $`g_x`$. Then $`P_x=\frac12\mathrm{tr}g_x`$ and $`4P_x^2-1=\chi_1(g_x)`$, the adjoint character. So $`E[4P_x^2-1]=\mathrm{Tr}(\hat T^{n_1}\Pi_x)/Z`$ with $`\Pi_x=\int dg\,\chi_1(g_x)U(g)`$. This operator is $`\frac13`$ times the orthogonal projection on the functions that transform in the adjoint representation at $`x`$ and trivially elsewhere. It commutes with $`\hat T\ge0`$, so the trace is nonnegative. $`\square`$

## 4. Proof of Theorem A

Use the torus with $`n_1=n_2=n_3=N`$ and period $`n_0`$, and put $`S(k_\perp)=\sum_ye^{ik_\perp\cdot y}C(0,y)`$ with $`y`$ and $`k_\perp`$ in directions 2, 3. Then $`S(k_\perp)=\frac1{n_0}\sum_{k_0}\hat C(k_0,k_\perp)`$. For $`k_\perp\ne0`$ Lemma 3 with every direction $`j`$ that has $`k_j\ne0`$ bounds each term. The bound is a continuous function of $`k_0`$ (for $`k_0=0`$ only directions 2 and 3 are used, and $`\min\{\kappa(k_0),v\}\to v`$ as $`k_0\to0`$). As $`n_0\to\infty`$ the sum tends to the integral in the definition of $`G_N`$. In the vacuum state of the slice therefore $`\frac1{N^2}\sum_{k_\perp\ne0}S(k_\perp)\le M_N(b)G_N`$. Since $`\frac1{N^2}\sum_{k_\perp}S(k_\perp)=C(0)\ge\frac14`$ by Lemma 4,

```math
S(0)\ge N^2m .\tag{4.1}
```

Let $`\Phi=\sum_yP_y`$ in the slice $`N^3`$. $`\Phi\Omega`$ is gauge invariant. The map $`z_1`$ changes the sign of $`\Phi`$ and fixes $`\Omega`$, and $`z_2,z_3`$ fix both. So $`\Phi\Omega`$ lies in the sector of centre charge $`e_1`$. By the variational principle in this sector and Lemma 2 in the vacuum state (time direction 0, all $`h_y=1`$) there is an eigenvalue $`\lambda`$ with

```math
\frac\lambda{\lambda_0}\ge\frac{\langle\Phi\Omega,T\Phi\Omega\rangle}{\lambda_0\|\Phi\Omega\|^2}=1-\frac{\frac12E|\Phi(0)-\Phi(1)|^2}{E\,\Phi^2}\ge1-\frac{N^2M_N(b)}{N^2S(0)}=1-\frac{M_N(b)}{S(0)} .\tag{4.2}
```

Here $`E\Phi^2=N^2S(0)`$ by translation invariance. With (4.1) this is the claim for direction 1, and the other directions follow by symmetry. The three sectors are orthogonal to each other and to the sector of $`\Omega`$. $`\square`$

## 5. From eigenvalues to $`Q_N`$

If each of the three eigenvalues is at least $`\rho\lambda_0`$ with $`\rho\ge0`$, then $`\epsilon\ge3\rho^N`$, and Lemma 1 gives $`Q_N\le(1+3\rho^N)^{-8}`$.

## 6. Proof of Theorem B

$`M_N(b)`$ decreases in $`b`$, so it suffices to take $`b=2.5N`$. Put $`R_N=M_N/(\frac14-M_NG_N)`$.

*$`2\le N\le600`$.* In $`G_N`$ the minimum depends only on $`\max(|k_2|,|k_3|)=2\pi a/N`$, since $`\kappa`$ is nonincreasing. The number of pairs with this maximum is $`8a`$ for $`a\lt N/2`$ and $`2N-1`$ for $`a=N/2`$. For $`v\ge1`$ and any $`k_*\in(0,2\pi/3]`$,

```math
\frac1\pi\int_0^\pi\min\{v,\kappa\}\le\frac1\pi\Big(vk_*+\int_{k_*}^{2\pi/3}\kappa+\frac\pi3\Big),\qquad\int\frac{dk}{4c(1-c)}=\frac12\Big[\log\frac{1+\sin(k/2)}{\cos(k/2)}-\cot\frac k4\Big].
```

The program evaluates this in interval arithmetic. It finds $`G_N\le1.2324`$ and $`R_N\le2.4930`$ for all these $`N`$, and $`(1+3(1-R_N/N^2)^N)^{-8}\le1.76\cdot10^{-4}`$. The largest value is at $`N=3`$.

*$`N\gt 600`$.* First, $`M_N\le\frac18(e^{0.8}-1)`$, since $`(1+0.8/N)^N\le e^{0.8}`$. Second, let $`h(k_2,k_3)=\frac1\pi\int_0^\pi\min\{\kappa(k_0),\kappa(k_2),\kappa(k_3)\}dk_0`$, which is nonincreasing in $`|k_2|`$ and in $`|k_3|`$. Since $`\min\{\kappa(k_0),f_Nv\}\le f_N\min\{\kappa(k_0),v\}`$, $`G_N`$ is at most $`f_N`$ times the sum with $`f_N`$ replaced by 1. For points with $`k_2k_3\ne0`$ compare $`h`$ with its integral over the cell of side $`2\pi/N`$ next to the point on the side of the axes. These cells are disjoint and lie in $`[-\pi,\pi]^2`$. So these points give at most

```math
G_\infty=\frac1{(2\pi)^2}\int h=\frac3{\pi^3}\int_0^\pi\kappa(k)k^2dk ,
```

because $`\min`$ picks $`\kappa`$ at the largest of three independent uniform variables on $`[0,\pi]`$, whose density is $`3k^2/\pi^3`$. For points on the axes use $`k^2\kappa(k)\le\pi^2`$ on $`(0,\pi]`$. For $`k\gt 2\pi/3`$ this is $`k^2\le\pi^2`$. For $`k\le2\pi/3`$, $`k^2\kappa=2(x/\sin x)^2/\cos(k/2)`$ with $`x=k/4`$ increases, and its value at $`2\pi/3`$ is $`4\pi^2/9`$. So $`\frac1\pi\int_0^\pi\min\{\kappa(k_0),\kappa(k)\}dk_0\le\frac1\pi(k\kappa(k)+\int_k^\pi\kappa)\le\frac{2\pi}k`$, and the two axes give at most $`\frac2{N^2}\cdot2\sum_{1\le a\le N/2}\frac Na\le\frac4N(1+\log\frac N2)`$. In total

```math
G_N\le\frac N{N-1}\Big[G_\infty+\frac4N\Big(1+\log\frac N2\Big)\Big],
```

which decreases in $`N`$ for $`N\ge3`$. The program certifies $`G_\infty\le1.2330`$ (upper Riemann sums, using that $`\kappa`$ is nonincreasing, and near 0 the bound $`k^2\kappa\le2(x_1/\sin x_1)^2/\cos(k_1/2)`$ for $`k\le k_1`$, $`x_1=k_1/4`$). At $`N=601`$ this gives $`G_N\le1.2798`$ and $`R_N\le2.8394`$. So $`\rho\ge1-3/N^2`$, $`\rho^N\ge1-3/N`$ and $`Q_N\le(1+3(1-3/601))^{-8}\le1.58\cdot10^{-5}`$. $`\square`$

## 7. Lemmas for Theorem C

$`N`$ is even here. $`u_{\rm tor}(b)`$ is the mean of $`\frac12\mathrm{tr}U_p`$ on $`N^4`$, the same for all plaquettes by symmetry. $`u_{\rm vac}`$ is the mean for a spatial plaquette in the vacuum of the slice $`N^3`$.

**Lemma 5 (vacuum and torus).** $`u_{\rm vac}\ge u_{\rm tor}-\epsilon(1-u_{\rm tor})`$.

*Proof.* Let $`s`$ be multiplication by $`\frac12\mathrm{tr}U_p`$, $`|s|\le1`$, gauge invariant. Then $`(1+\epsilon)u_{\rm tor}=\sum_ir_i^N\langle s\rangle_i\le u_{\rm vac}+\epsilon`$, with $`\langle s\rangle_i`$ the mean in the $`i`$-th eigenvector. $`\square`$

**Lemma 6 (flux).** In the vacuum of $`N^3`$, for $`y`$ on the axis of direction 2 or 3 with $`0\le|y|\le N/2`$, $`E[P_0P_y]\ge\frac14u_{\rm vac}^{N|y|}`$, if $`u_{\rm vac}\gt 0`$.

*Proof.* Work on $`N^3\times n_0`$ and let $`n_0\to\infty`$ at the end. Let $`y`$ be along direction 2 and $`W(R,y)`$ the mean of $`\frac12\mathrm{tr}`$ of the $`R\times y`$ Wilson loop in the $`(1,2)`$ plane.
(a) Take direction 1 as time. Let $`\ell_{\alpha\beta}`$ be the matrix elements of the product of the $`y`$ links along direction 2 in a slice. For $`0\le R\le N-1`$, $`W(R,y)=\phi(R)=\frac12\sum_{\alpha\beta}\mathrm{Tr}(\Pi\hat T^{N-R}\bar\ell_{\alpha\beta}\hat T^R\ell_{\alpha\beta})/Z`$, with the gauge transformation placed outside the loop. In eigenbases $`\phi`$ is a sum of nonnegative terms $`\mu^{N-R}\nu^R`$, so $`\log\phi`$ is convex, and $`\phi(0)=\frac12\sum|\ell_{\alpha\beta}|^2=1`$. Hence $`W(R,y)\ge W(1,y)^R`$ for $`R\ge1`$. The same argument with direction 2 as time gives $`W(1,y)\ge W(1,1)^y`$. So $`W(R,y)\ge u^{Ry}`$, $`u=W(1,1)`$.
(b) Let $`R=N/2`$. Reflection $`\theta`$ in direction 1 fixes the site planes $`x_1=0`$ and $`x_1=N/2`$ and exchanges the two halves of the torus. The weight is $`e^{B}F\,\theta F`$ with $`B`$ a real function of the links in the two planes and $`F`$ a real function of the links in one closed half. So, conditionally on the planes, the two halves are independent and mirror images, and $`E[\bar f\,\theta f]\ge0`$ for $`f`$ a function of one half. The $`R\times y`$ loop consists of the half lines $`A`$ (at 0) and $`B`$ (at $`y`$) in direction 1 and of two lines in the planes. Hence $`W(R,y)=\frac12\sum_aE[f_ag_a]`$, $`a`$ running over 16 index values, $`f_a=A_{\alpha\beta}\overline{B_{\gamma\delta}}`$, and $`g_a`$ products of matrix elements of the two lines in the planes. Conditioning on the planes and using Cauchy-Schwarz,

```math
\Big|\sum_aE[f_ag_a]\Big|^2\le\sum_aE[f_a\overline{\theta f_a}]\cdot\sum_aE|g_a|^2 .
```

Here $`\sum_a|g_a|^2=2\cdot2`$. And $`\sum_{\alpha\beta}A_{\alpha\beta}\overline{(\theta A)_{\alpha\beta}}=\mathrm{tr}(A(\theta A)^\dagger)=2P_0`$, since $`\theta A`$ runs from $`0`$ to $`N/2`$ the other way round. In the same way $`B`$ gives $`2P_y`$, which is real. So $`4W^2\le4E[P_0P_y]\cdot4`$, that is $`E[P_0P_y]\ge\frac14W(N/2,y)^2\ge\frac14u^{Ny}`$.
Let $`n_0\to\infty`$. $`\square`$

**Lemma 7 (free energy).** Let $`F_N(b)=12b-N^{-4}\log Z_N(b)`$ and $`z(c)=\int e^{c\,\mathrm{tr}U}dU=I_1(2c)/c`$.
(a) $`u_{\rm tor}`$ is nondecreasing in $`b`$, and $`12(b-b_1)(1-u_{\rm tor}(b))\le F_N(b)-F_N(b_1)`$ for $`0\lt b_1\lt b`$.
(b) For every $`h\gt 0`$, with $`\bar m=I_2(2h)/I_1(2h)`$, $`F_N(b)\le F^{\rm up}(b,h)=6b(2-\bar m^2-\bar m^4)+3(2h\bar m-\log z(h))`$.
(c) $`F_N(b_1)\ge F^{\rm low}(b_1)=\frac s{N^4}(2c-\log z(c))`$ with $`s=3N^4-3`$ and $`c=6N^4b_1/s`$.

*Proof.* (a) $`\frac d{db}\log Z_N=\sum_pE\,\mathrm{tr}U_p=12N^4u_{\rm tor}`$ and $`\log Z_N`$ is convex. So $`\log Z_N(b)-\log Z_N(b_1)\le12N^4(b-b_1)u_{\rm tor}(b)`$, which is the claim.

(b) By Lemma 1, $`\log Z_{2N}\le16\log Z_N`$, so $`F_N\le F_{2N}\le F_{4N}\le\dots`$. On the torus of side $`N'=2^rN`$ gauge the links of direction 0 to 1, except those that start in the last layer. This leaves $`3N'^4`$ spatial links and $`N'^3`$ others. Let these be independent with density $`e^{h\,\mathrm{tr}U}/z(h)`$. By Jensen's inequality $`\log Z_{N'}\ge\sum_pb\,E\,\mathrm{tr}U_p-(3N'^4+N'^3)\,\mathcal K`$, with $`\mathcal K=2h\bar m-\log z(h)`$ the relative entropy of one link. The density is a class function, so $`E\,U=\bar m\cdot1`$ with $`\bar m=E\frac12\mathrm{tr}U=I_2(2h)/I_1(2h)`$. A plaquette with $`\nu`$ free links (all different) has $`E\frac12\mathrm{tr}U_p=\bar m^\nu`$. Spatial plaquettes have $`\nu=4`$, those in a time plane have $`\nu=2`$ outside the last layer, and $`\nu=4`$ in it. Divide by $`N'^4`$ and let $`r\to\infty`$. The layer terms vanish and $`F_N\le12b-6b\bar m^4-6b\bar m^2+3\mathcal K`$.

(c) Let $`S`$ be the following set of plaquettes, written by base point $`(x_0,x_1,x_2,x_3)`$ and plane.
1. Planes $`(0,j)`$, $`j=1,2,3`$, $`x_0\le N-2`$: $`3N^3(N-1)`$.
2. $`x_0=0`$, planes $`(1,j)`$, $`j=2,3`$, $`x_1\le N-2`$: $`2N^2(N-1)`$.
3. $`x_0=x_1=0`$, plane $`(2,3)`$, $`x_2\le N-2`$: $`N(N-1)`$.
4. $`x_0=N-1`$, planes $`(0,j)`$ over the edges of a spanning tree of the spatial torus: $`N^3-1`$.
5. $`x_0=0`$, $`x_1=N-1`$, planes $`(1,j)`$ over the edges of a spanning tree of the $`(2,3)`$ torus: $`N^2-1`$.
6. $`x_0=x_1=0`$, $`x_2=N-1`$, plane $`(2,3)`$, $`x_3\le N-2`$: $`N-1`$.
The total is $`3N^4-3`$. Integrate $`\prod_{p\in S}e^{c\,\mathrm{tr}U_p}`$ in the order 4, 1, 5, 2, 6, 3, one plaquette at a time, always over a link that occurs in no other remaining plaquette. By invariance of Haar measure each step gives $`z(c)`$.
Group 4: links of direction 0 with $`x_0=N-1`$ occur only in this group. Remove leaves of the tree one by one. Group 1: go from $`x_0=N-2`$ down to 0. The link of direction $`j`$ at $`x_0+1\ge1`$ occurs in group 4 (removed), in the plaquettes of group 1 at $`x_0+1`$ (removed) and at $`x_0`$. Now only $`x_0=0`$ is left. Group 5: links of direction 1 with $`x_1=N-1`$ occur only in this group. Remove leaves. Group 2: go from $`x_1=N-2`$ down. The link of direction $`j`$ at $`x_1+1\ge1`$ occurs in no other remaining plaquette. Now only $`x_1=0`$ is left. Group 6: links of direction 2 with $`x_2=N-1`$. Remove leaves of the path. Group 3: go from $`x_2=N-2`$ down with the link of direction 3 at $`x_2+1`$. So $`\int\prod_{p\in S}e^{c\,\mathrm{tr}U_p}=z(c)^s`$.
The symmetry group $`\Gamma`$ of the torus acts transitively on the $`6N^4`$ plaquettes. So each plaquette lies in exactly $`|\Gamma|s/(6N^4)`$ of the sets $`\gamma S`$, and $`\prod_pe^{b_1\mathrm{tr}U_p}=\prod_{\gamma}\big(\prod_{p\in\gamma S}e^{c\,\mathrm{tr}U_p}\big)^{1/|\Gamma|}`$ with $`c=6N^4b_1/s`$. Hölder's inequality gives $`Z_N(b_1)\le z(c)^s`$. Since $`12b_1=2cs/N^4`$, this is (c). $`\square`$

## 8. Proof of Theorem C

Fix $`N`$, a coupling $`b_*`$ and numbers $`b_1,h,e_0`$. Let $`\delta=\frac{F^{\rm up}(b_*,h)-F^{\rm low}(b_1)}{12(b_*-b_1)}`$. By Lemma 7, $`1-u_{\rm tor}(b)\le\delta`$ for every $`b\ge b_*`$. Suppose $`\epsilon\le e_0`$ at some $`b\ge b_*`$. Lemma 5 gives $`u_{\rm vac}\ge u:=1-\delta(1+e_0)`$. With $`q=u^N`$, Lemma 6 for $`y\ne0`$ and Lemma 4 for $`y=0`$, and $`E[P_0P_y]\ge0`$ for the points $`y`$ that are not used,

```math
S(0)=\sum_yE[P_0P_y]\ge S:=\frac14\Big(1+4\sum_{j=1}^{N/2-1}q^j+2q^{N/2}\Big).
```

(The nonnegativity at off-axis points follows as in Lemma 6(b): $`4E[P_0P_y]=\sum_aE[f_a\overline{\theta f_a}]\ge0`$ for all $`y`$.) By (4.2) and because $`M_N`$ decreases in $`b`$, $`\rho\ge1-M_N(b_*)/S`$. Hence $`\epsilon\ge3\rho^N`$. If the right side is larger than $`e_0`$, this is a contradiction. So $`\epsilon\gt e_0`$ for every $`b\ge b_*`$, and (1.1) with Lemma 1 bounds $`Q_N(b)`$.

The program carries this out in interval arithmetic.

| $`N`$ | $`b_*`$ | $`b_1`$ | $`h`$ | $`e_0`$ | $`1-u_{\rm tor}\le`$ | $`Q_N\le`$ |
|---|---|---|---|---|---|---|
| 8 | 10 | 3.02 | 58.2 | 0.007 | 0.1216 | 0.8948 |
| 8 | 9.6 | 2.89 | 55.8 | 0.0021 | 0.1266 | 0.9671 |
| 16 | 23 | 6.97 | 136.2 | 0.0021 | 0.0533 | 0.9671 |
| 24 | 40 | 12.14 | 238.2 | 0.0036 | 0.0308 | 0.9443 |

In the first row $`M_8(10)=0.41247\ldots`$, $`S\ge0.777`$ and $`\rho\ge0.469`$, so $`3\rho^8\ge0.0070`$ holds with the unrounded values. $`\square`$

The first row is tuned. There $`3\rho^8=0.00704\ldots`$ is above $`e_0=0.007`$ by about 0.6 percent. This margin is certified, but the bound $`Q_8\le0.8948`$ is far from sharp. It uses only $`\epsilon\gt 0.007`$. In the simulation of section 11, $`a(1)/a(0)=0.998`$, which suggests $`\epsilon`$ close to 3 or larger and $`Q_8(10)`$ below $`10^{-4}`$. This is evidence and not a proof.

## 9. Proof of Corollary D

(i) is Theorem C at $`b=10`$. (ii) If $`2\le N\le0.4b`$, then $`b\ge2.5N`$ and $`Q_N\le2\cdot10^{-4}`$. (iii) Use Theorem B with $`N=\lfloor0.4b\rfloor\ge2`$. For $`b=10`$ use Theorem A with $`N=3`$: $`M_3G_3`$ and the interval evaluation give $`1-\lambda/\lambda_0\le0.0679`$. For $`N=4`$ it gives $`0.0891`$, which is the bound when only sides of at least 4 are admitted. $`\square`$

## 10. Limits of the result

- All results are for cubic spatial tori. Theorem 7.59 of Bhattacharjee et al. (v5.0.0) has a much smaller range on cubes but also covers tori with an arbitrary third side, for sides at least 3 and $`(\ell_1\ell_2)^2\varepsilon(c)\lt 3`$, $`\varepsilon(c)=12(\log c+5.42)/c`$.
- Nothing here proves or disproves a gap uniform in the volume at fixed $`b`$. Corollary D(iii) only limits its size.
- At $`b=10`$ the base side $`N=16`$ and larger stay open. The constant $`M_{16}(10)=2.18\ldots`$ is too large for Theorem A, and the plaquette route starts at $`b=23`$. A simulation on $`16^4`$ (section 11) suggests that the test fails there too.
- The range $`N\le0.4b`$ is not claimed to be sharp. Asymptotic freedom suggests failure up to a side that grows exponentially in $`b`$.

## 11. Independent numerical checks (not part of the proof)

Own heat bath code (`src/mc_polyakov.cpp`), logs in `runs/`. In all runs the measured $`a(0)-a(1)`$ is below $`M_N(b)`$, $`E P^2\ge\frac14`$ and $`1-u`$ is below its bound. For $`N=8`$, $`b=10`$: $`1-u=0.0379`$ and $`a(1)/a(0)=0.998`$. For $`N=16`$, $`b=10`$: $`a(8)/a(0)=0.992`$ from one short run. Integration of the plaquette over the coupling (14 Gauss points) gives $`\log Q_2(5)=-111.5`$ with an estimated statistical error of 1.0, and Theorem B requires at most $`-8.5`$.
