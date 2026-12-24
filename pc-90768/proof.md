# The bulk-edge Task, as formalised with a gap on $`L\times L`$ tori, is false: an explicit tuned model

## 0. Result

Notation is that of the problem statement: the cylinder $`\Lambda_L`$, the torus $`(\mathbb{Z}/L\mathbb{Z})^2`$, the Gibbs state at $`\mu=0`$, $`\sigma_{12}(L)`$, and $`G^a_{\beta,L}(\eta,p)`$ with the inner cutoff $`a_1`$. Units are $`\hbar=e=1`$.

**Theorem.** There is an explicit model in the stated class, with $`M=8`$ components, $`\mu=0`$, nearest-neighbour hopping, density-density interaction of range $`R=1`$ and no modification at the edges, with these properties.

- (a) For every $`L\ge 3`$ the torus Hamiltonian has a non-degenerate lowest eigenvalue, separated from the rest of the spectrum by at least $`\Delta_0=1`$.
- (b) $`\sigma_{12}^{\mathrm{bulk}}=\lim_L\sigma_{12}(L)`$ exists and equals $`+1/(2\pi)`$.
- (c) For all $`\beta\ge 5`$, $`L\ge 20\beta`$, $`\eta\gt 0`$, real $`p`$ and $`1\le a_1\lt a\lt L/2`$,

```math
|G^a_{\beta,L}(\eta,p)|\le \frac{10\,(a_1+1)}{\eta}\,e^{-\beta/5}.
```

**Corollary (the Task is false).** For every $`a_1`$, $`a`$, $`p`$, $`\eta\gt 0`$ and every $`\varepsilon\lt 1/(2\pi)`$ there is $`\beta_0`$ such that for all $`\beta\ge\beta_0`$

```math
\limsup_{L\to\infty,\ p_L\to p}|G^a_{\beta,L}(\eta,p_L)-\sigma^{\mathrm{bulk}}_{12}|\gt \varepsilon .
```

*Proof of the corollary.* By (b) and (c) the left side is at least $`\frac1{2\pi}-\frac{10(a_1+1)}{\eta}e^{-\beta/5}`$ for $`\beta\ge5`$. This tends to $`1/(2\pi)`$ as $`\beta\to\infty`$. The displayed statement of the Task asks for some $`a_1^*`$, then some $`a^*`$, $`p^*`$, $`\eta^*`$, $`\beta^*`$ such that the left side is at most $`\varepsilon`$ for all $`\beta\ge\beta^*`$. Whatever the choices of these thresholds are, admissible values $`a_1,a,p,\eta`$ exist, and for them the inequality is violated for all large $`\beta`$. $`\square`$

The statement refuted is the Task in its accepted wording of 24 December 2026. Its only bulk hypothesis is a uniform gap on $`L\times L`$ tori, and it takes $`L\to\infty`$ before $`\beta\to\infty`$. The model is tuned exactly to a point where two phases have equal energy per site. The theorem is not a statement about gapped Chern insulators in general.

In words: with the order of limits of Mastropietro and Porta ($`L\to\infty`$, then $`\beta\to\infty`$, then the rest) the edge conductance of this model is $`0`$, while its bulk Hall conductance is $`1/(2\pi)`$.

**Mechanism.** The model has two phases with the same energy per site. Phase A is a Chern insulator. Phase B is a stack of critical chains together with free modes. On an $`L\times L`$ torus phase B costs a finite-size (Casimir) energy which adds up to a constant above 1, so phase A is the unique gapped ground state for every $`L`$. In the thermal state with $`L\to\infty`$ first, phase B wins at every low temperature because of its entropy.

## 1. The model

The eight components at a site are $`\tau`$ (one label mode), $`c=(c_1,c_2)`$, $`d=(d_1,d_2)`$ and $`f=(f_1,f_2,f_3)`$. We write $`\tau_x`$ also for the occupation number of the label mode at $`x`$, and $`n^c_x,n^d_x,n^f_x`$ for the occupation numbers of the other groups. Sites with $`\tau_x=0`$ are called A, sites with $`\tau_x=1`$ are called B.

Let $`E(k)`$ be defined by $`E(k)^2=1+2(1-\cos k_1)(1-\cos k_2)`$, $`E\ge1`$, and

```math
e_A:=-\int_{[0,2\pi]^2}E(k)\frac{d^2k}{(2\pi)^2},\qquad t:=\frac{\pi|e_A|}{4},\qquad U:=4,\qquad V:=2t+1,\qquad J:=8 .
```

Numerically $`e_A=-1.624122965619\ldots`$ and $`t=1.275583194328\ldots`$ (interval enclosures in the checker). The Hamiltonian is

```math
\mathcal H=\mathcal H_c+\mathcal H_d+\sum_x\Big[U\,\tau_x n^c_x+V(1-\tau_x)(n^d_x+n^f_x)\Big]+J\sum_{\langle x,y\rangle}(\tau_x+\tau_y-2\tau_x\tau_y).
```

- $`\mathcal H_c`$ is the Qi-Wu-Zhang model at $`m=1`$: $`H(x;x)=\sigma_z`$, $`H(x;x+e_j)=T_j=-\frac12(\sigma_z+i\sigma_j)`$, $`H(x+e_j;x)=T_j^*`$.
- $`\mathcal H_d=\sum_x\big[-t\,(d^+_{1,x}d^-_{2,x}+h.c.)+t\,(d^+_{2,x}d^-_{1,x+e_2}+h.c.)\big]`$. These are chains along $`e_2`$.
- $`\langle x,y\rangle`$ runs over nearest-neighbour bonds, each counted once. The modes $`\tau`$ and $`f`$ do not hop.

On the cylinder all terms that leave $`\Lambda_L`$ are dropped. On the torus everything is periodic. We take $`L\ge3`$, so that all nearest-neighbour bonds are distinct.

**Lemma 1 (membership in the class).** Up to an additive constant, $`\mathcal H`$ has the form required in the problem, on the cylinder and on the torus, with the same $`\mathbb{Z}^2`$-invariant pair $`(H_b,w_b)`$ and $`R=1`$.

*Proof.* For occupation numbers one checks by expansion

```math
\tau n^c=\sum_{\rho\in c}(\tau-\tfrac12)(n_\rho-\tfrac12)+\tau+\tfrac12n^c-\tfrac12,
```

```math
(1-\tau)(n^d+n^f)=-\sum_{\rho\in d\cup f}(\tau-\tfrac12)(n_\rho-\tfrac12)+\tfrac12(n^d+n^f)-\tfrac52\tau+\tfrac54,
```

```math
\tau_x+\tau_y-2\tau_x\tau_y=\tfrac12-2(\tau_x-\tfrac12)(\tau_y-\tfrac12).
```

So $`w_{\tau\rho}(x,x)=w_{\rho\tau}(x,x)=U/2`$ for $`\rho\in c`$ and $`=-V/2`$ for $`\rho\in d\cup f`$, $`w_{\tau\tau}(x,y)=-J`$ for nearest neighbours, and $`w=0`$ otherwise. The double sum over $`x,y,\rho,\rho'`$ counts each pair twice, which gives the coefficients $`U`$, $`-V`$, $`-2J`$. The on-site matrix is $`H(x;x)=(U-\frac52V)\oplus(\sigma_z+\frac U2)\oplus(-t\sigma_x+\frac V2)\oplus\frac V2 1_3`$. The matrices $`H(x;x\pm e_j)`$ are those of $`\mathcal H_c`$ and $`\mathcal H_d`$. All are the same at every site, and $`w`$ is real and symmetric. The third identity has no one-site term, so no on-site term changes at the edges. $`\square`$

The constant shifts all eigenvalues equally and changes neither Gibbs states nor time evolutions, so we work with $`\mathcal H`$.

**Label sectors.** Every $`\tau_x`$ commutes with $`\mathcal H`$, with all densities and with all currents. For a label configuration $`s`$ let $`A(s)`$, $`B(s)`$ be the sets of A and B sites, and $`1_A,1_B`$ the projections in the one-particle spaces. In the sector $`s`$ the modes $`c,d,f`$ are independent free fermions with one-particle operators

```math
h_c+U1_B,\qquad h_d+V1_A,\qquad V1_A,
```

and there is the constant $`J\,W(s)`$, where $`W(s)`$ is the number of *walls*, that is of bonds with one A end and one B end. Hence $`\operatorname{Tr}e^{-\beta\mathcal H}=\sum_sZ(s)`$ with

```math
Z(s)=e^{-\beta JW(s)}Z_c(s)Z_d(s)Z_f(s),\quad \ln Z_c(s)=\operatorname{Tr}\varphi(h_c+U1_B),\quad \ln Z_d(s)=\operatorname{Tr}\varphi(h_d+V1_A),
```

$`\varphi(x):=\ln(1+e^{-\beta x})`$, and $`Z_f(s)=2^{3|B|}(1+e^{-\beta V})^{3|A|}`$.

## 2. One-particle facts

**Lemma 2.** (i) On $`\mathbb{Z}^2`$, on the torus and on the infinite cylinder $`\mathbb{Z}/L\mathbb{Z}\times\mathbb{Z}`$, the operator $`h_c`$ has the symbol $`\hat h(k)=\sin k_1\sigma_x+\sin k_2\sigma_y+(1-\cos k_1-\cos k_2)\sigma_z`$ with eigenvalues $`\pm E(k)`$, and $`1\le E\le3`$. On $`\Lambda_L`$, $`\|h_c\|\le3`$. (ii) $`\|h_d\|\le2t`$ on the torus and on $`\Lambda_L`$. (iii) The part of $`h_c`$ on one bond has eigenvalues $`1,-1,0,0`$. The part of $`h_d`$ on one bond along $`e_2`$ has nonzero eigenvalues $`\pm t`$.

*Proof.* On a plane wave $`e^{ik\cdot x}u`$ the operator acts as $`\sigma_z+\sum_j(T_je^{ik_j}+T_j^*e^{-ik_j})`$. Now $`T_je^{ik}+T_j^*e^{-ik}=-\cos k\,\sigma_z-\frac i2\sigma_j(e^{ik}-e^{-ik})=-\cos k\,\sigma_z+\sin k\,\sigma_j`$. With $`c_j=\cos k_j`$, the square of the eigenvalue is

```math
(1-c_1^2)+(1-c_2^2)+(1-c_1-c_2)^2=3+2c_1c_2-2c_1-2c_2=1+2(1-c_1)(1-c_2)\in[1,9].
```

On $`\Lambda_L`$ the operator $`h_c`$ is the compression of the one on the infinite cylinder, so its norm is at most 3. For $`h_d`$, the symbol has the off-diagonal entry $`-t+te^{-ik_2}`$ of modulus $`2t|\sin(k_2/2)|\le2t`$, and compression again does not increase the norm. For (iii): $`T_j^*T_j=\frac14(\sigma_z-i\sigma_j)(\sigma_z+i\sigma_j)=\frac14(2+i[\sigma_z,\sigma_j])`$. Its trace is 1, and $`\det T_j=0`$ because $`(\sigma_z+i\sigma_j)^2=0`$. So $`T_j`$ has singular values $`1,0`$, and the bond operator with off-diagonal block $`T_j`$ has eigenvalues $`\pm1,0,0`$. The $`h_d`$ bond couples two modes with amplitude $`t`$. $`\square`$

**Lemma 3 (grid averages).** Let $`c_n\gt 0`$ be defined by $`(1-z)^{1/2}=1-\sum_{n\ge1}c_nz^n`$, and $`\delta(L):=8c_L2^{-L}/(1-2^{-L})`$. Let $`e_A(L):=-L^{-2}\sum_{k\in(2\pi\mathbb{Z}_L/L)^2}E(k)`$. Then $`0\le e_A(L)-e_A\le\delta(L)`$. Also, for each fixed $`k_2`$, the average of $`E(k_1,k_2)`$ over the $`L`$ grid points $`k_1\in 2\pi\mathbb{Z}_L/L`$ is at most its average over $`k_1\in[0,2\pi]`$.

*Proof.* Fix $`k_2`$, let $`u=1-\cos k_2\in[0,2]`$ and $`w=\sqrt{1+4u}\in[1,3]`$, $`r=\frac{w-1}{w+1}\in[0,\frac12]`$. Then $`\frac{(w+1)^2}4(1+r^2)=\frac{w^2+1}2=1+2u`$ and $`\frac{(w+1)^2}4\,2r=\frac{w^2-1}2=2u`$. So

```math
E(k_1,k_2)=\sqrt{1+2u-2u\cos k_1}=\tfrac{w+1}2\,|1-re^{ik_1}|=\tfrac{w+1}2(1-re^{ik_1})^{1/2}(1-re^{-ik_1})^{1/2}.
```

For $`n\ge1`$ the $`n`$-th Fourier coefficient of $`|1-re^{ik}|`$ is $`-c_nr^n+\sum_{j\ge1}c_jc_{j+n}r^{n+2j}`$. Since $`c_{n+1}/c_n=\frac{2n-1}{2n+2}\lt 1`$ and $`\sum_jc_j=1`$ (let $`z\to1`$), the sum lies in $`[0,c_nr^n]`$. So the coefficient lies in $`[-c_nr^n,0]`$. Since $`\frac{w+1}2r=\frac{w-1}2\le1`$, the coefficients $`g_n`$ of $`E(\cdot,k_2)`$ satisfy $`-c_n2^{1-n}\le g_n\le0`$ for $`n\ge1`$, and $`g_{-n}=g_n`$. The grid average is $`g_0+2\sum_{m\ge1}g_{mL}`$. Hence it is at most $`g_0`$, and at least $`g_0-2\sum_{m\ge1}c_{mL}2^{1-mL}\ge g_0-4c_L2^{-L}/(1-2^{-L})=g_0-\frac12\delta(L)`$. This proves the last statement. For $`e_A(L)`$ replace first the $`k_1`$ sum by the integral for each grid value $`k_2`$, then the $`k_2`$ sum by the integral for each $`k_1`$ ($`E`$ is symmetric in $`k_1,k_2`$). Each step raises the average of $`E`$ by an amount in $`[0,\frac12\delta(L)]`$, and $`e_A(L)`$, $`e_A`$ are minus these averages. $`\square`$

**Lemma 4 (cutting).** Let $`h,h'`$ be self-adjoint on a finite-dimensional space, and $`h-h'=\sum_bw_b`$, where each $`w_b`$ has positive part and negative part of trace at most $`\kappa_b`$. Then $`|\ln\det(1+e^{-\beta h})-\ln\det(1+e^{-\beta h'})|\le\beta\sum_b\kappa_b`$ and $`|\operatorname{Tr}h_--\operatorname{Tr}h'_-|\le\sum_b\kappa_b`$, where $`h_-\ge0`$ is the negative part.

*Proof.* Along $`h_\lambda=h'+\lambda(h-h')`$ the derivative of $`\ln\det(1+e^{-\beta h_\lambda})`$ is $`-\beta\sum_b\operatorname{Tr}(\gamma_\lambda w_b)`$ with $`0\le\gamma_\lambda\le1`$, and $`-\kappa_b\le\operatorname{Tr}(\gamma w_b)\le\kappa_b`$ for such $`\gamma`$. For the second claim divide the first by $`\beta`$ and let $`\beta\to\infty`$. $`\square`$

By Lemma 2 (iii), cutting one $`c`$ bond has $`\kappa_b=1`$, and cutting one $`d`$ bond has $`\kappa_b=t`$.

**Lemma 5 (Berezin).** Let $`h`$ be bounded and self-adjoint, $`Q`$ a projection of finite rank, $`h_Q`$ the operator $`QhQ`$ on the range of $`Q`$, and $`\phi`$ convex and continuous on an interval containing the spectrum of $`h`$. Then $`\operatorname{Tr}\phi(h_Q)\le\operatorname{Tr}Q\phi(h)Q`$.

*Proof.* Let $`u_i`$ be an orthonormal eigenbasis of $`h_Q`$. Then $`\operatorname{Tr}\phi(h_Q)=\sum_i\phi(\langle u_i,hu_i\rangle)\le\sum_i\langle u_i,\phi(h)u_i\rangle`$ by Jensen's inequality for the spectral measure of $`h`$ in $`u_i`$. $`\square`$

## 3. The gap on the torus (part (a))

Let $`L\ge3`$. The lowest energy in the sector $`s`$ is $`\mathcal E(s)=JW(s)-\operatorname{Tr}(h_c+U1_B)_--\operatorname{Tr}(h_d+V1_A)_-`$, since $`V1_A\ge0`$.

**All A.** Here $`h_d+V\ge V-2t=1`$ and $`V\ge1`$, so the $`d`$ and $`f`$ modes are empty, with excitation cost at least 1. The spectrum of $`h_c`$ is $`\{\pm E(k)\}`$ with $`E\ge1`$. So the lowest eigenvalue in this sector is $`\mathcal E_A=L^2e_A(L)`$. It is simple, and every other eigenvalue of the sector is at least $`\mathcal E_A+1`$.

**All B.** Here $`h_c+U\ge1`$, so the $`c`$ modes are empty in the lowest state. The operator $`h_d`$ is a sum of $`L`$ rings with eigenvalues $`\pm2t|\sin(k/2)|`$, $`k\in2\pi\mathbb{Z}_L/L`$. Since $`\sum_{j=0}^{L-1}\sin(\pi j/L)=\cot(\pi/2L)`$ and $`\cot x\le\frac1x-\frac x3`$ on $`(0,\pi)`$,

```math
\mathcal E_B=-2tL\cot\frac\pi{2L}\ge-\frac{4t}\pi L^2+\frac{\pi t}3=L^2e_A+\frac{\pi t}3 .
```

This is the place where $`t=\pi|e_A|/4`$ is used. The degeneracy of this level plays no role. (The inequality for $`\cot`$ follows from $`\cot x=\frac1x-\sum_{n\ge1}\frac{2x}{n^2\pi^2-x^2}`$ and $`\sum_n n^{-2}=\pi^2/6`$.)

**Mixed.** Let $`A(s)`$ and $`B(s)`$ both be nonempty. Then $`W(s)\ge1`$. Cut all bonds of $`h_c`$ and $`h_d`$ that are walls. By Lemma 4 this changes the two traces by at most $`W(s)`$ and $`tW(s)`$. After the cut, $`1_B(h_c+U)1_B\ge1`$ and $`1_A(h_d+V)1_A\ge1`$ contribute nothing. By Lemma 5 with $`\phi(x)=\max(-x,0)`$ and translation invariance on the torus,

```math
\operatorname{Tr}(1_Ah_c1_A)_-\le|A|\,|e_A(L)|,\qquad \operatorname{Tr}(1_Bh_d1_B)_-\le|B|\,|e_B(L)|,\qquad e_B(L):=\mathcal E_B/L^2 .
```

By the previous step $`e_B(L)\ge e_A`$, and by Lemma 3 $`e_A(L)\ge e_A`$. So $`|A|e_A(L)+|B|e_B(L)\ge L^2e_A`$, and

```math
\mathcal E(s)\ge(J-1-t)W(s)+|A|e_A(L)+|B|e_B(L)\ge\mathcal E_A+(J-1-t)-L^2\,(e_A(L)-e_A).
```

**Conclusion.** Let $`D_L:=L^2(e_A(L)-e_A)`$. We claim $`D_L\lt \frac{\pi t}3-1`$ for all $`L\ge3`$. The right side is $`0.33578\ldots`$. For $`L=3`$, interval arithmetic gives $`D_3=0.23627\ldots`$. For $`L=4`$, $`D_4\le16\,\delta(4)=\frac13`$. For $`L\ge4`$,

```math
\frac{(L+1)^2\delta(L+1)}{L^2\delta(L)}\le\Big(\frac{L+1}L\Big)^2\cdot\frac{c_{L+1}}{c_L}\cdot\frac12\lt \frac{25}{32}\lt 1,
```

so $`L^2\delta(L)\le\frac13`$ for all $`L\ge4`$. This proves the claim. Therefore $`\mathcal E_B\ge\mathcal E_A+\frac{\pi t}3-D_L\gt \mathcal E_A+1`$, and for mixed sectors $`\mathcal E(s)\ge\mathcal E_A+(J-1-t)-D_L\gt \mathcal E_A+1`$, since $`J-1-t\gt 5.7`$. The lowest eigenvalue of the torus Hamiltonian is $`\mathcal E_A`$. It is simple and separated from the rest by at least 1. This is (a), with $`\Delta_0=1`$ and $`L_0=3`$. $`\square`$

## 4. The bulk Hall conductance (part (b))

The ground state $`\Omega_L`$ lies in the all-A sector. It is the state in which the $`c`$ modes fill the negative band and all $`d`$, $`f`$ modes are empty. The total currents are $`J_i=J_i^c+J_i^d`$. The $`d`$ part contains only terms $`d^+d^-`$, so it annihilates $`\Omega_L`$. The operator $`J_i^c`$ preserves the labels and creates single particle-hole pairs with energy $`2E(k)`$. It is the second quantization of the operator with symbol $`iT_ie^{ik_i}-iT_i^*e^{-ik_i}=\partial_i\hat h(k)`$. Let $`u,v`$ be unit eigenvectors of $`\hat h(k)`$ for $`-E`$ and $`E`$, and $`P=|u\rangle\langle u|`$. Then

```math
\sigma_{12}(L)=\frac i{L^2}\sum_k\frac{\langle u,\partial_2\hat h\,v\rangle\langle v,\partial_1\hat h\,u\rangle-\langle u,\partial_1\hat h\,v\rangle\langle v,\partial_2\hat h\,u\rangle}{4E^2}.
```

From $`\hat h=E(1-2P)`$ we get $`\langle u,\partial_i\hat hv\rangle=-2E\langle u,\partial_iPv\rangle`$, and $`\partial_iP`$ is off-diagonal. So $`\sigma_{12}(L)=-\frac i{L^2}\sum_k\operatorname{Tr}P[\partial_1P,\partial_2P]`$. Write $`\hat h=E\,\hat n\cdot\sigma`$, $`P=\frac12(1-\hat n\cdot\sigma)`$. Then $`[\partial_1P,\partial_2P]=\frac i2(\partial_1\hat n\times\partial_2\hat n)\cdot\sigma`$ and $`\operatorname{Tr}P[\partial_1P,\partial_2P]=-\frac i2\hat n\cdot(\partial_1\hat n\times\partial_2\hat n)`$. Hence

```math
\sigma_{12}(L)=-\frac1{2L^2}\sum_k\hat n\cdot(\partial_1\hat n\times\partial_2\hat n)\ \xrightarrow[L\to\infty]{}\ -\frac1{8\pi^2}\int\hat n\cdot(\partial_1\hat n\times\partial_2\hat n)\,d^2k=-\frac{\deg\hat n}{2\pi}.
```

The sum is a Riemann sum of a smooth periodic function, because $`E\ge1`$. The degree is computed at the value $`-\hat z`$. Its preimages have $`\sin k_1=\sin k_2=0`$ and $`1-\cos k_1-\cos k_2\lt 0`$, which leaves only $`k=(0,0)`$. There $`\hat n=(k_1,k_2,-1)`$ to first order, so $`\hat n\cdot(\partial_1\hat n\times\partial_2\hat n)=-1\ne0`$. The value is regular and $`\deg\hat n=-1`$. So $`\sigma^{\mathrm{bulk}}_{12}=+1/(2\pi)`$, in agreement with the value in the problem statement at $`m=1`$. $`\square`$

## 5. Phase B fills the cylinder at low temperature

From here on we are on the cylinder $`\Lambda_L`$ with open edges. Put

```math
C:=2+2t+t\Big(1-\frac2\pi\Big)=5.0146\ldots\lt J=8 .
```

For a connected component $`D`$ of $`A(s)`$ (nearest-neighbour connection in $`\Lambda_L`$) let $`W_D`$ be the number of bonds between $`D`$ and $`\Lambda_L\setminus D`$, and $`F_D`$ the number of columns $`\{x_1\}\times\{0,\dots,L-1\}`$ contained in $`D`$. Let $`s^D`$ be the configuration in which the labels in $`D`$ are changed to B.

**Lemma 6 (flip).** For all $`L\ge3`$, $`\beta\gt 0`$,

```math
\ln\frac{Z(s)}{Z(s^D)}\le-\beta(J-C)W_D+\beta t\Big(1-\frac2\pi\Big)F_D-|D|\big(3\ln2-7\ln(1+e^{-\beta})\big).
```

*Proof.* All neighbours of $`D`$ outside $`D`$ are B sites. So $`W(s)-W(s^D)=W_D`$. Let $`W'_D`$ be the number of bonds along $`e_2`$ among the $`W_D`$ bonds, and $`D^c=\Lambda_L\setminus D`$. The operators for $`s`$ and $`s^D`$ agree on $`D^c`$. Cutting the $`W_D`$ bonds and using Lemma 4 for $`s`$ and for $`s^D`$, the contributions of $`D^c`$ cancel.

*Modes c.* We get $`\ln Z_c(s)-\ln Z_c(s^D)\le2\beta W_D+\operatorname{Tr}\varphi(1_Dh_c1_D)-\operatorname{Tr}\varphi(1_D(h_c+U)1_D)`$. The last trace is nonnegative. The operator $`1_Dh_c1_D`$ is the compression to $`D`$ of the operator $`h_c`$ on the infinite cylinder $`\mathbb{Z}/L\mathbb{Z}\times\mathbb{Z}`$. The function $`\varphi`$ is convex, so by Lemma 5 and translation invariance

```math
\operatorname{Tr}\varphi(1_Dh_c1_D)\le|D|\,\frac1L\sum_{k_1}\int\frac{dk_2}{2\pi}\big[\varphi(E)+\varphi(-E)\big]\le|D|\big(\beta|e_A|+2\ln(1+e^{-\beta})\big).
```

Here we used $`\varphi(-E)=\beta E+\varphi(E)`$, $`E\ge1`$, and the last statement of Lemma 3.

*Modes d.* We get $`\ln Z_d(s)-\ln Z_d(s^D)\le2\beta tW'_D+\operatorname{Tr}\varphi(1_D(h_d+V)1_D)-\operatorname{Tr}\varphi(1_Dh_d1_D)`$. Since $`h_d+V\ge1`$, the first trace is at most $`2|D|\ln(1+e^{-\beta})`$. For the second, $`1_Dh_d1_D`$ is a direct sum over the maximal vertical segments of $`D`$. A segment of $`n`$ sites is an open path of $`2n`$ modes with hopping amplitudes $`\pm t`$. The signs can be gauged away, so its eigenvalues are $`2t\cos\frac{\pi j}{2n+1}`$, $`1\le j\le2n`$, symmetric about 0. With $`\theta=\frac\pi{2n+1}`$ and $`\varphi(x)\ge\max(-\beta x,0)`$, its trace is at least

```math
2\beta t\sum_{j=1}^n\cos j\theta=2\beta t\Big(\frac{\sin((n+\frac12)\theta)}{2\sin(\theta/2)}-\frac12\Big)=\beta t\Big(\frac1{\sin\frac{\pi}{2(2n+1)}}-1\Big)\ge\beta t\Big(\frac{4n}\pi+\frac2\pi-1\Big),
```

because $`(n+\frac12)\theta=\frac\pi2`$ and $`\sin y\le y`$. Sum over the segments, with $`\frac{4t}\pi=|e_A|`$. The number of segments is at most $`W'_D+F_D`$. Indeed a segment that is not a full column has at least one end at a bond counted in $`W'_D`$, and each such bond is the end of exactly one segment of $`D`$. So $`\operatorname{Tr}\varphi(1_Dh_d1_D)\ge\beta|e_A||D|-\beta t(1-\frac2\pi)(W'_D+F_D)`$.

*Modes f.* $`\ln Z_f(s)-\ln Z_f(s^D)=|D|(3\ln(1+e^{-\beta V})-3\ln2)\le|D|(3\ln(1+e^{-\beta})-3\ln2)`$.

Add the three bounds and $`-\beta JW_D`$, and use $`W'_D\le W_D`$. The terms $`\pm\beta|e_A||D|`$ cancel. $`\square`$

**Lemma 7 (counting).** The number of connected sets $`D\subset\Lambda_L`$ of size $`n`$ that contain a given site $`x`$ is at most $`\frac94(\frac{27}4)^n`$.

*Proof.* Declare each site open with probability $`q=\frac13`$, independently. The events "the open cluster of $`x`$ is $`D`$" are disjoint for different $`D`$. Such an event has probability $`q^n(1-q)^{b(D)}`$, where $`b(D)`$ is the number of sites outside $`D`$ adjacent to $`D`$. Every site has at most 4 neighbours, and $`D`$ contains at least $`n-1`$ internal bonds. So $`b(D)\le4n-2(n-1)=2n+2`$. Hence the number is at most $`q^{-n}(1-q)^{-2n-2}=\frac94(\frac{27}4)^n`$. $`\square`$

**Proposition 8.** For $`\beta\ge5`$, $`L\ge20\beta`$ and every $`x\in\Lambda_L`$,

```math
P(\tau_x=0)\le23\,e^{-2(J-C)\beta}+7^{-L^2},
```

where $`P`$ is the distribution of labels in the Gibbs state, $`P(s)=Z(s)/\sum_{s'}Z(s')`$.

*Proof.* If $`\tau_x=0`$ then $`x`$ lies in a unique component $`D`$ of $`A(s)`$. For fixed $`D`$ the map $`s\mapsto s^D`$ is injective on the configurations that have $`D`$ as a component. So $`P(D\text{ is a component of }A(s))\le\sup_sZ(s)/Z(s^D)`$. Since $`F_D\le|D|/L`$, Lemma 6 bounds this by $`e^{-\beta(J-C)W_D-\kappa'|D|}`$ with

```math
\kappa'=3\ln2-7\ln(1+e^{-\beta})-\frac{\beta t}L\Big(1-\frac2\pi\Big)\ge3\ln2-7e^{-5}-\frac{t}{20}\Big(1-\frac2\pi\Big).
```

Interval arithmetic gives $`\frac{27}4e^{-\kappa'}\lt 0.91`$ and $`e^{-\kappa'}\lt \frac17`$. If $`D=\Lambda_L`$ the bound is $`7^{-L^2}`$. If $`D\ne\Lambda_L`$ then $`W_D\ge2`$. To see this, suppose first that some row meets $`D`$ but is not contained in $`D`$. A row is a cycle, so at least 2 of its bonds leave $`D`$. Otherwise $`D`$ is a union of full rows but not of all rows, and at least $`L\ge3`$ vertical bonds leave $`D`$. By Lemma 7 the sum over $`D\ni x`$, $`D\neq\Lambda_L`$, is at most $`e^{-2(J-C)\beta}\,\frac94\sum_{n\ge1}(0.91)^n=22.75\,e^{-2(J-C)\beta}`$. $`\square`$

## 6. The edge response (part (c))

Let $`X=\{0,1\}\times\{0,\dots,a_1\}`$, so $`|X|=2(a_1+1)`$, and let $`N_c(X)=\sum_{x\in X}n^c_x`$.

**Lemma 9.** For all $`\beta`$, $`L\geq3`$, $`\eta\gt 0`$, $`p`$, $`a`$, $`\ |G^a_{\beta,L}(\eta,p)|\le\frac2\eta\big(4(a_1+1)\,\langle N_c(X)\rangle_{\beta,L}\big)^{1/2}`$.

*Proof.* The model has no diagonal hopping, and only the $`c`$ modes hop along $`e_1`$. So $`j^{\le a_1}_{1,0}=\sum_{x_2\le a_1}j_{(0,x_2),(1,x_2)}`$ is the second quantization of a one-particle operator $`\mathbf j=1_X\mathbf j1_X`$ on the $`c`$ modes. It is a direct sum over $`x_2`$ of blocks with off-diagonal part $`iT_1`$, so $`\|\mathbf j\|=1`$. Fix the labels $`s`$. In this sector the evolution factorizes over $`c`$, $`d`$, $`f`$. The time-evolved label, $`d`$ and $`f`$ densities are even operators in other modes, so they commute with the current. The $`c`$ part of $`\sum_{y_1}e^{-ipy_1}n^{\le a}_{y_1}(t)`$ is the second quantization of $`\mathbf N_t=e^{ih_st}\mathbf Ne^{-ih_st}`$, where $`h_s=h_c+U1_B`$ and $`\mathbf N`$ is a multiplication operator with $`\|\mathbf N\|\le1`$. The state in the sector is quasi-free with one-particle density matrix $`\gamma=(1+e^{\beta h_s})^{-1}`$, so

```math
\Big\langle\Big[\sum_{y_1}e^{-ipy_1}n^{\le a}_{y_1}(t),\,j^{\le a_1}_{1,0}\Big]\Big\rangle_s=\operatorname{Tr}(\gamma[\mathbf N_t,\mathbf j])=\operatorname{Tr}(1_X\gamma\mathbf N_t1_X\mathbf j)-\operatorname{Tr}(\mathbf N_t\gamma1_X\mathbf j1_X).
```

This uses the cyclicity of the trace and $`\mathbf j=1_X\mathbf j1_X`$. Each term is at most $`\|1_X\gamma\|_1\le\|1_X\|_2\|1_X\gamma\|_2\le(2|X|)^{1/2}(\operatorname{Tr}1_X\gamma^21_X)^{1/2}\le(2|X|\operatorname{Tr}1_X\gamma)^{1/2}`$, since $`\gamma^2\le\gamma`$. Here $`\operatorname{Tr}1_X\gamma=\langle N_c(X)\rangle_s`$ and $`2|X|=4(a_1+1)`$. Integrate against $`e^{\eta t}`$ over $`t\lt 0`$, which gives the factor $`1/\eta`$. Then average over $`s`$ with weights $`P(s)`$ and use the concavity of the square root. $`\square`$

**Lemma 10.** For $`\beta\ge5`$, $`L\ge20\beta`$ and every $`x`$, $`\ \langle n^c_x\rangle_{\beta,L}\le3e^{-2\beta/5}`$.

*Proof.* Let $`n=\lfloor3\beta/2\rfloor`$. In every sector the spectrum of $`h_s`$ lies in $`[-3,7]`$. We claim

```math
\frac1{1+e^{\beta y}}\le\Big(1-\frac y8\Big)^{2n}\qquad(-3\le y\le7).
```

For $`y\le0`$ the right side is at least 1. For $`0\le y\le7`$, the function $`\ln(1-\frac y8)`$ is concave, vanishes at 0 and equals $`-\ln8`$ at 7. So it is at least $`-\frac{\ln8}7y`$, and the right side is at least $`e^{-2n\frac{\ln8}7y}\ge e^{-3\beta\frac{\ln8}7y}\ge e^{-\beta y}`$, because $`8^3=512\lt e^7`$.

So $`\langle n_x^c\rangle_s=\operatorname{Tr}1_x\gamma\le\operatorname{Tr}1_x(1-h_s/8)^{2n}`$. The diagonal block at $`x`$ of the $`2n`$-th power is a sum over closed walks of $`2n`$ steps from $`x`$. They stay within graph distance $`n`$ of $`x`$, in a ball with at most $`2n^2+2n+1`$ sites. If all labels in this ball are B, the block equals that of $`(1-(h_c+4)/8)^{2n}`$. Since $`1\le h_c+4\le7`$, its trace is at most $`2(\frac78)^{2n}`$. In all other sectors we use $`\langle n^c_x\rangle_s\le2`$. With Proposition 8,

```math
\langle n^c_x\rangle\le2\Big(\frac78\Big)^{2n}+2(2n^2+2n+1)\big(23e^{-2(J-C)\beta}+7^{-L^2}\big).
```

Since $`2n\ge3\beta-2`$ and $`(\frac78)^3\lt e^{-2/5}`$ (exactly, $`0.66992\lt 0.67032`$), the first term is at most $`2(\frac87)^2e^{-2\beta/5}\lt 2.6123\,e^{-2\beta/5}`$. For the second term put $`q(\beta)=2(\frac92\beta^2+3\beta+1)\ge2(2n^2+2n+1)`$. Then $`q(\beta)e^{2\beta/5}(23e^{-2(J-C)\beta}+7^{-400\beta^2})`$ is decreasing for $`\beta\ge5`$, because $`q'/q\le2/\beta\le\frac25`$, $`2(J-C)\gt 5.9`$, and $`\frac{d}{d\beta}(400\beta^2\ln7)\gt 1`$. Its value at $`\beta=5`$ is below $`10^{-8}`$ (interval arithmetic). The sum of the constants is below 3. $`\square`$

**Proof of (c).** By Lemmas 9 and 10, $`\langle N_c(X)\rangle\le6(a_1+1)e^{-2\beta/5}`$ and

```math
|G^a_{\beta,L}(\eta,p)|\le\frac2\eta\big(24(a_1+1)^2e^{-2\beta/5}\big)^{1/2}=\frac{2\sqrt{24}\,(a_1+1)}\eta e^{-\beta/5}\le\frac{10(a_1+1)}\eta e^{-\beta/5}.\qquad\square
```

## 7. What this does and does not say

1. **The iterated limit.** For every $`\eta\gt 0`$, $`p`$, $`a_1\lt a`$ we have $`\lim_{\beta\to\infty}\limsup_{L\to\infty}|G^a_{\beta,L}(\eta,p_L)|=0`$. So the quantity $`G`$ defined by the iterated limits exists for this model and equals 0, with $`\limsup_L`$ in place of $`\lim_L`$.
2. **No contradiction with the weak-coupling theorems.** They need a small interaction. Here the interaction is strong and the model sits at a point where two phases have equal energy density.
3. **Which hypothesis fails to do its job.** The gap hypothesis looks only at $`L\times L`$ tori at zero temperature. There phase A wins by an energy of order 1. The entropy of phase B is of order $`L^2`$. So the torus ground state does not describe the cylinder bulk when $`L\to\infty`$ is taken before $`\beta\to\infty`$. A corrected conjecture could assume that the low-temperature Gibbs state of the cylinder converges in the bulk to the torus ground state. Another option is to assume that the gap is stable under small translation-invariant finite-range perturbations. The present model violates this second condition as well: if $`t`$ is replaced by $`t(1+\epsilon)`$ with $`\epsilon\gt 0`$, then $`\mathcal E_B-\mathcal E_A`$ changes by $`-2\epsilon tL\cot\frac{\pi}{2L}`$, which is of order $`-L^2`$. The all-B sector then lies below the all-A sector for large $`L`$. We do not prove either corrected statement.
4. **The model is tuned.** The value $`t=\pi|e_A|/4`$ is needed exactly. The Task asks about every model in the class, so one model decides it. The result says nothing about generic models. It shows that the hypothesis as formalised is too weak. It does not show that the correspondence fails for a Chern insulator away from such a coexistence point.
5. **The torus shape matters.** The hypothesis is stated for $`L\times L`$ tori, and (a) is proved for those. On $`L_1\times L_2`$ tori with $`L_2\gg L_1`$ the chains cost less energy, and the lower bound of 1 is not claimed.
6. **Not addressed.** Milestones 1 to 3 of the problem (the static derivative $`\partial_\mu\langle j\rangle`$, weak coupling without the non-resonance condition, and the interacting Qi-Wu-Zhang model) are not settled here.

7. **The order of limits matters.** The proof uses $`L\to\infty`$ before $`\beta\to\infty`$, which is the order in the problem. At fixed $`L`$ and zero temperature the comparison is different. A floating-point computation (`src/cylinder_ground_state.py`, not part of the proof) gives for the open cylinder a lowest all-B energy minus lowest all-A energy of $`-0.26`$, $`0.13`$, $`0.77`$, $`3.93`$, $`10.13`$ at $`L=3,5,10,40,100`$. So for these sizes from $`L=5`$ on, phase A lies below phase B, by about $`0.10\,L`$ for large $`L`$. Mixed sectors were not compared there. With $`\beta\to\infty`$ first the conclusion would likely be different. We claim nothing about that order.
8. **Milestone 1, a remark that is not proved.** In this model the edge current itself is exponentially small in $`\beta`$, by the trace-norm bound of Lemma 9 and by Lemma 10. This suggests that the static derivative $`\partial_\mu\langle j^{\le a_1}_{1,0}\rangle_{\beta,L}`$ also tends to 0, so that Milestone 1 as worded would fail for the same model. A proof would need a bound, uniform in $`L`$, on the sum over $`y`$ of the truncated correlations of $`n_y`$ with the current, including the correlations between labels. We do not have such a bound, and we do not claim this.
9. **If the hypothesis is changed.** The proof was written while the problem was a proposal. It was accepted on 24 December 2026 with the same wording. If a stable gap, or convergence of the cylinder bulk to the torus ground state, is added to the hypothesis, this result answers the accepted wording only.

## 8. Relation to earlier work

The closest earlier result is Bausch, Cubitt, Lucia, Perez-Garcia and Wolf, "Size-Driven Quantum Phase Transitions" (arXiv:1512.05687). They build translation-invariant spin models whose finite-size ground state differs from the thermodynamic limit taken before zero temperature. There the mismatch ends at a threshold size, the boundaries are open, the selection is by energy, and there are no fermions, no Hall conductance and no edge response. That a phase can cost a constant on every torus is also known, for aperiodic tile sets (Cubitt, Perez-Garcia and Wolf, arXiv:1502.04573, Section 6.3, Lemma 55). The general principle behind the mechanism is older. Aizenman and Lieb (J. Stat. Phys. 24, 279 (1981), doi:10.1007/BF01007649) show that whether the entropy per volume of a lattice model vanishes as the temperature goes to zero is decided by the ground-state degeneracies for all boundary conditions. So a unique ground state with periodic boundary conditions does not by itself fix the low-temperature state. We could read only a summary of the abstract of that paper, and no step of the proof uses it. That theorem gives neither a model with a uniform torus gap for every $`L`$ nor a statement on Hall or edge transport.

On the question itself the strongest positive results found are for weak interactions (arXiv:1708.08517 and arXiv:2108.13708). We found no source that states the exact question of the Task as open. The nearest is a remark in arXiv:2403.17566 on the zero-temperature limit of $`\partial_\mu m`$ at weak interaction, which is "not present in the literature". The formalisation is the proposer's.

New here are a mismatch for all $`L\ge3`$ under a uniform torus gap, inside the stated fermion class, the use of the Casimir energy of critical chains for this purpose, the quantitative bound (c), and the conclusion that a uniform torus gap alone does not imply the bulk-edge correspondence.
