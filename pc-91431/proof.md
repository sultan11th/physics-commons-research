# The limiting prefactor of the minimum worst residual water hammer exists

## 0. Result

For $`D\gt 0`$ put $`\tau=\pi D/2`$ and $`C(D)=\cosh(\tau)R(D)`$, with $`R(D)`$ as in the question (Borel probabilities on $`[0,D]`$, all $`0\lt T\le1`$, essential supremum over the phase $`b`$).

**Theorem 1.** As $`D\to\infty`$ through the reals, $`C(D)`$ converges to a finite number $`L`$. It equals the minimum value $`V`$ of the limit problem of Section 2, and the minimum is attained. Moreover $`1\le L`$.

**Theorem 2.** $`L\lt 2.153`$.

**Theorem 3.** Among the uncorrelated profiles with nonincreasing amplitude (Section 7) the best value of the limit problem is

```math
\frac4\pi\exp\Big(-\sum_{n\ \mathrm{odd}}p_n\log(np_n)\Big)\in(2.37550,\,2.37551),\qquad p_n=\frac2\pi\Big(\arcsin\frac1n-\arcsin\frac1{n+2}\Big).
```

So the limit is strictly below the best value of that class.

Theorem 1 is proved in Sections 1 to 5. Theorem 2 depends on Theorem 1 (its upper half) and on an exact certificate for the limit problem (Section 6). The bound $`1\le L`$ is included because its proof is short. It is weaker than the lower bound $`1.03696`$ in the proposers' note and is not claimed as new. The proposers' note (https://github.com/DelicateNorman/water-hammer-ringing) already contains the Fourier form (1.1), the positive kernel (5.1), a weak-star limit of the fastest oscillation, a lemma that slower harmonics vanish weakly, and the equidistribution of finitely many phases. It proves $`1.03696\lt \liminf C\le\limsup C\lt 2.69366`$ and states convergence as open. New here are the limit problem with correlated phases as an exact description, the reduction of that problem to finitely many phases, the matching schedules for every large $`D`$, and Theorems 2 and 3.

Conventions. Sums over $`n`$ run over positive odd integers. $`\mathbb C_-`$ is the open lower half plane. $`H^\infty`$ is the space of bounded analytic functions on $`\mathbb C_-`$, identified with boundary values on $`\mathbb R`$. $`dP(z)=dz/(\pi(1+z^2))`$ is the Poisson measure of the point $`-i`$. An outer function with modulus $`e^u`$ is $`\exp(U)`$, where $`U`$ is analytic in $`\mathbb C_-`$ with real part the Poisson extension of $`u`$ and $`U(-i)`$ real. If $`u`$ is even, then $`\overline{U(-\bar z)}=U(z)`$, so the outer function is real and positive on the negative imaginary axis and its boundary argument is odd.

## 1. Set-up

$`Q_T(s)=\frac4\pi\sum_n\frac1n\sin(n\pi s/T)`$. The cost is convex in $`\mu`$ and invariant under $`u\mapsto D-u`$, because $`Q_T(-s)=-Q_T(s)`$ almost everywhere. So we may take $`\mu`$ symmetric about $`D/2`$. Let $`\nu`$ be the image of $`\mu`$ under $`u\mapsto w=\pi(u-D/2)\in[-\tau,\tau]`$ and $`F(x)=\int\cos(xw)\,d\nu(w)`$. With $`x=1/T\ge1`$ and $`\theta=\pi x(b-D/2)`$ the residual is

```math
P_x(\theta)=\frac4\pi\sum_n\frac{F(nx)}n\sin n\theta .\tag{1.1}
```

Hence $`C(D)=\cosh\tau\ \inf_\nu\sup_{x\ge1}\|P_x\|_\infty`$ over even probabilities $`\nu`$ on $`[-\tau,\tau]`$. Pairing (1.1) with $`\frac1\pi\sin\theta`$ gives $`\frac4\pi|F(x)|\le\frac4\pi\|P_x\|_\infty`$, so

```math
|F(x)|\le\|P_x\|_\infty .\tag{1.2}
```

Put $`H(z)=\cosh(\tau)F(\sqrt{1+z^2})`$. As $`F`$ is even and entire, $`H`$ is even, entire, and real on $`\mathbb R`$. Since $`|\cos(w\sqrt{1+z^2})|\le e^{\tau(1+|z|)}`$ for $`|w|\le\tau`$, $`H`$ has exponential type at most $`\tau`$. Also $`H(\pm i)=\cosh(\tau)F(0)=\cosh\tau`$. For $`y\ge1`$ we always write $`z=\sqrt{y^2-1}\ge0`$, so $`\cosh(\tau)F(y)=H(z)`$.

## 2. The limit problem

Let $`G`$ be the countable multiplicative group of positive rationals with odd numerator and denominator. Let $`\mathbb T^G`$ be the torus of all $`\psi=(\psi_r)_{r\in G}`$, with Haar probability $`m`$. For a finitely supported $`k\in\mathbb Z^{(G)}`$ let $`\chi_k(\psi)=\exp(i\sum_rk_r\psi_r)`$ and let $`e_r`$ be the unit vector at $`r`$. For odd $`n`$ let $`(\sigma_n\psi)_r=\psi_{nr}`$. This permutes coordinates, so it preserves $`m`$. Put

```math
s_r(y)=\sqrt{r^2y^2-1}\ \ (ry\ge1),\qquad S_k=\sum_rk_rs_r,\qquad S_k^\bullet(y)=\frac{dS_k}{dz}=\sum_rk_r\frac{r^2\sqrt{y^2-1}}{\sqrt{r^2y^2-1}} .
```

Label $`r`$ at the point $`y`$ stands for the phase $`\tau s_r(y)`$. Since $`s_r(nx)=s_{nr}(x)`$, label $`r`$ at $`nx`$ is label $`nr`$ at $`x`$. This is what $`\sigma_n`$ records.

An **admissible** function is a bounded measurable real $`\Phi(y,\psi)`$ on $`[1,\infty)\times\mathbb T^G`$ with coefficients $`c_k(y)=\int\Phi(y,\psi)\overline{\chi_k}\,dm`$ such that

- (A0) $`c_k(y)=0`$ for almost every $`y`$ with $`ry\lt 1`$ for some $`r\in\mathrm{supp}\,k`$,
- (A1) $`c_k(y)=0`$ for almost every $`y`$ with $`|S_k^\bullet(y)|\gt 1`$,
- (A2) $`c_{e_1}(y)=\frac12\varphi(\sqrt{y^2-1})`$ for almost every $`y`$, where $`\varphi\in H^\infty`$, $`\varphi(-z)=\overline{\varphi(z)}`$ on $`\mathbb R`$, and $`\varphi(-i)=1`$.

Its residual and cost are

```math
\Pi(x,\psi,\theta)=\frac4\pi\sum_n\frac1n\Phi(nx,\sigma_n\psi)\sin n\theta,\qquad \mathcal C(\Phi)=\operatorname{ess\,sup}_{x\ge1,\psi,\theta}|\Pi| ,
```

the series being convergent in $`L^2(d\theta)`$. Let $`V=\inf\mathcal C(\Phi)`$. As in (1.2), $`\|\Phi\|_\infty\le\mathcal C(\Phi)`$.

**$`V`$ is finite.** Take $`\Phi=\mathrm{Re}(\varphi_0(z)e^{i\psi_1})`$ with $`\varphi_0(z)=2/(1+iz)`$. Then $`|\varphi_0(\sqrt{n^2x^2-1})|=2/(nx)`$ and $`\mathcal C(\Phi)\le\frac4\pi\sum2/n^2=\pi`$. Condition (A1) holds since $`S^\bullet_{\pm e_1}=\pm1`$.

**Lemma 2.1.** (i) If $`k\ne0`$, then $`S_k`$ is not constant on any interval. (ii) If $`k\ne\pm e_1`$, then $`\{y:|S_k^\bullet(y)|=1\}`$ is a null set. (iii) If $`k\neq0`$, $`J`$ is an interval on which $`r y\gt 1`$ for all $`r\in\mathrm{supp}\,k`$, and $`a\in L^1(J)`$, then $`\int_Ja\,e^{i\tau S_k}dy\to0`$ as $`\tau\to\infty`$.

*Proof.* Suppose $`\sum_ra_rs_r=\text{const}`$ on an interval. By analyticity this extends to all large $`y`$. Expanding there, $`\sum_ra_r\sum_{j\ge0}\binom{1/2}j(-1)^j(ry)^{1-2j}=\text{const}`$. Only odd powers of $`y`$ occur and the binomial coefficients are nonzero, so $`\sum_ra_rr^{1-2j}=0`$ for all $`j\ge0`$. This is a Vandermonde system in the distinct numbers $`r^{-2}`$, so all $`a_r=0`$. This gives (i). If $`S_k^\bullet=\pm1`$ on a set of positive measure, then by analyticity it holds on an interval, so $`S_k\mp s_1`$ is constant there and $`k=\pm e_1`$. This gives (ii). For (iii), $`S_k`$ is real analytic on $`J`$ and not constant, so its critical points are discrete in $`J`$. Functions in $`C_c^\infty(J)`$ whose support avoids the critical points are dense in $`L^1(J)`$. For those one integration by parts gives $`O(1/\tau)`$. $`\square`$

**Lemma 2.2.** $`V\ge1`$.

*Proof.* Let $`\Phi`$ be admissible. By (A1), $`c_{le_1}=0`$ for $`|l|\ge2`$, because $`S^\bullet_{le_1}=l`$. Let $`K`$ be the Fejér kernel of order $`M`$ in one variable with mean one and $`W(t)=\frac12(K(t)-K(t-\pi))`$. $`W`$ has only odd frequencies, mean modulus at most one, and coefficient $`1-1/M`$ at $`\pm1`$. For almost every $`y`$ and every real $`\alpha`$, $`|\int\Phi(y,\psi)W(\psi_1+\alpha)dm|\le\|\Phi\|_\infty`$. The left side is $`(1-1/M)|\mathrm{Re}(\varphi(z)e^{-i\alpha})|`$. Choosing $`\alpha`$ from a countable dense set and letting $`M\to\infty`$ gives $`|\varphi|\le\|\Phi\|_\infty\le\mathcal C(\Phi)`$ almost everywhere on $`\mathbb R`$, so $`1=\varphi(-i)\le\mathcal C(\Phi)`$. $`\square`$

## 3. Lower bound: $`\liminf C(D)\ge V`$, and $`V`$ is attained if $`\limsup C(D)\le V`$

**Proposition 3.1.** Let $`\tau_j\to\infty`$ and let $`\nu_j`$ be even probabilities on $`[-\tau_j,\tau_j]`$ with $`\cosh(\tau_j)\sup_{x\ge1}\|P^{(j)}_x\|_\infty\to\ell\lt \infty`$. Then there is an admissible $`\Phi`$ with $`\mathcal C(\Phi)\le\ell`$.

*Proof.* Let $`H_j`$ belong to $`\nu_j`$ and let $`\ell_j=\cosh(\tau_j)\sup_x\|P_x^{(j)}\|_\infty`$. By (1.2), $`|H_j|\le\ell_j`$ on $`\mathbb R`$.

*Coefficients.* For each $`k`$ the functions $`H_j(\sqrt{y^2-1})e^{-i\tau_jS_k(y)}`$ on $`\{y\ge1: ry\ge1\ \forall r\in\mathrm{supp}\,k\}`$ are bounded. There are countably many $`k`$, so after passing to a subsequence all of them converge weak-star in $`L^\infty`$, to $`c_k(y)`$ say. Put $`c_k=0`$ elsewhere. Then $`c_{-k}=\overline{c_k}`$.

*The function $`\Phi`$.* Let $`K(\psi)\ge0`$ be a trigonometric polynomial in finitely many labels $`A`$. Let $`J\subset[1,\infty)`$ be an open interval without any point $`1/r`$, $`r\in A`$. If some $`r\in A`$ has $`ry\lt 1`$ on $`J`$, average $`K`$ over $`\psi_r`$. This keeps $`K\ge0`$, and it does not change the pairing with $`(c_k(y))`$ for $`y\in J`$. So suppose $`ry\gt 1`$ on $`J`$ for all $`r\in A`$. For $`0\le a\in L^1(J)`$,

```math
\Big|\int a(y)K((\tau_js_r(y))_r)H_j\,dy\Big|\le\ell_j\int a(y)K((\tau_js_r(y))_r)\,dy .
```

By Lemma 2.1(iii) the right side tends to $`\ell\int a\,dy\int K\,dm`$. For the left side write $`K=\sum_k\hat K(-k)\chi_{-k}`$ with $`\hat K(k)=\int K\overline{\chi_k}\,dm`$. The character $`\chi_{-k}`$ at the point $`(\tau_js_r(y))_r`$ is $`e^{-i\tau_jS_k(y)}`$, and $`H_je^{-i\tau_jS_k}\to c_k`$ weak-star. So the left side tends to $`|\int a\sum_k\hat K(-k)c_k\,dy|`$, a finite sum. (Once $`\Phi`$ is known to exist, $`\sum_k\hat K(-k)c_k(y)=\int K\,\Phi(y,\cdot)\,dm`$.) As $`a`$ is arbitrary, $`|\sum_k\hat K(-k)c_k(y)|\le\ell\int K\,dm`$ for almost every $`y`$. Apply this to $`K(\psi)=\prod_{r\in A}K_M(\psi^0_r-\psi_r)`$ with $`K_M`$ the Fejér kernel of order $`M`$ and mean one, $`A`$ finite, and $`\psi^0`$ with rational coordinates (in units of $`2\pi`$). Then $`\hat K(-k)=\chi_k(\psi^0)\prod_{r\in A}(1-|k_r|/M)_+`$ if $`\mathrm{supp}\,k\subset A`$ and $`\hat K(-k)=0`$ otherwise, so $`\sum_k\hat K(-k)c_k(y)`$ is the Fejér mean of $`\sum_kc_k(y)\chi_k`$ at $`\psi^0`$. This is a countable family, so for almost every $`y`$ all Fejér means of the formal series $`\sum c_k(y)\chi_k`$ are bounded by $`\ell`$, first at rational points and then everywhere by continuity. Hence for almost every $`y`$ the series is the Fourier series of a function $`\Phi(y,\cdot)`$ with $`|\Phi(y,\cdot)|\le\ell`$. By Parseval $`\sum_k|c_k(y)|^2\le\ell^2`$, so $`\sum c_k\chi_k`$ converges in $`L^2([1,X]\times\mathbb T^G)`$ for each $`X`$ and $`\Phi`$ is measurable. $`\Phi`$ is real. (A0) holds by definition.

*Cost.* Let $`K(\psi,\theta)\ge0`$ be a trigonometric polynomial. As before we may work on an interval $`J`$ of $`x`$ on which all its labels satisfy $`rx\gt 1`$. For $`0\le a\in L^1(J)`$,

```math
\Big|\int a(x)\int_0^{2\pi}K((\tau_js_r(x))_r,\theta)\cosh(\tau_j)P_x^{(j)}(\theta)\,d\theta dx\Big|\le\ell_j\int a\int_0^{2\pi}K((\tau_js_r(x))_r,\theta)\,d\theta dx .
```

Only finitely many $`n`$ enter on the left. The substitution $`y=nx`$ and $`s_r(nx)=s_{nr}(x)`$ show that $`H_j(\sqrt{n^2x^2-1})\exp(-i\tau_j\sum_rk_rs_{nr}(x))`$ converges weak-star to $`c_k(nx)`$, which is the coefficient of $`\Phi(nx,\sigma_n\psi)`$ at $`\chi_k\circ\sigma_n`$. Explicitly, let $`k'`$ be a frequency in the labels of $`K`$, all of which satisfy $`r'x\gt 1`$ on $`J`$. The term $`\chi_{-k'}`$ of $`K`$ meets the $`n`$th harmonic in $`H_j(\sqrt{n^2x^2-1})\exp(-i\tau_j\sum_{r'}k'_{r'}s_{r'}(x))`$. With $`k_r=k'_{nr}`$ the exponent is $`-i\tau_jS_k(nx)`$, and every $`r\in\mathrm{supp}\,k`$ has $`r\cdot nx=(nr)x\gt 1`$. So the weak-star limit is $`c_k(nx)`$, which is defined, and it is the coefficient of $`\Phi(nx,\sigma_n\psi)`$ at $`\chi_{k'}`$. Labels with $`r'x\lt 1`$ were removed by averaging. They do not occur in $`\Phi(nx,\sigma_n\psi)`$ either, because (A0) at the point $`nx`$ excludes labels $`r`$ with $`r\,nx\lt 1`$, that is $`r'=nr`$ with $`r'x\lt 1`$. So the limit of the left side is $`|\int a\iint K\,\Pi\,dm\,d\theta dx|`$ and the limit of the right side is $`\ell\int a\iint K`$. As above, all Fejér means of $`\Pi(x,\cdot,\cdot)`$ are bounded by $`\ell`$ for almost every $`x`$, so $`|\Pi|\le\ell`$ almost everywhere.

*(A1).* Let $`J`$ be an open interval on which $`S_k^\bullet\gt 1+2\delta`$ (the case $`S_k^\bullet\lt -1-2\delta`$ is the same) and $`a\in C_c^\infty`$, supported in the corresponding open set of $`z\gt 0`$. Let $`b(z)=a(z)e^{-i\tau_jS_k}`$ and $`\hat b(v)=\int b\,e^{-ivz}dz`$. For $`|v|\le(1+\delta)\tau_j`$ the phase $`-(\tau_jS_k+vz)`$ has derivative of modulus at least $`\delta\tau_j`$, and its higher derivatives are $`O(\tau_j)`$. Repeated integration by parts gives $`|\hat b|+|\hat b'|+|\hat b''|=O(\tau_j^{-m})`$ there for every $`m`$. Let $`\chi\in C_c^\infty(-1-\delta,1+\delta)`$ be one on $`|s|\le1+\delta/2`$, and split $`\hat b=\chi(v/\tau_j)\hat b+(1-\chi(v/\tau_j))\hat b=\hat b_1+\hat b_2`$. Then $`(1+z^2)|b_1(z)|=O(\tau_j^{1-m})`$, so $`\int H_jb_1\to0`$. The function $`H_j`$ is bounded on $`\mathbb R`$ and of exponential type at most $`\tau_j`$. By the Paley-Wiener-Schwartz theorem its Fourier transform is supported in $`[-\tau_j,\tau_j]`$, and $`\hat b_2`$ vanishes near this interval, so $`\int H_jb_2=0`$. Hence $`\int c_k\,a\,dz=0`$, and $`c_k=0`$ almost everywhere on $`J`$.

*(A2).* A function of exponential type at most $`\tau`$ bounded by $`\ell_j`$ on $`\mathbb R`$ satisfies $`|H_j(z)|\le\ell_je^{\tau_j|\mathrm{Im}z|}`$ (Phragmén-Lindelöf). So $`B_j(z)=2H_j(z)e^{-i\tau_jz}`$ is in $`H^\infty`$ with $`\|B_j\|\le2\ell_j`$. After a further subsequence $`B_j\to\varphi`$ weak-star on $`\mathbb R`$. $`H^\infty`$ is weak-star closed and values in $`\mathbb C_-`$ are Poisson integrals, so $`\varphi\in H^\infty`$ and $`\varphi(-i)=\lim2\cosh(\tau_j)e^{-\tau_j}=1`$. On $`z\gt 0`$ we have $`\varphi=2c_{e_1}`$. As $`H_j`$ is real and even, $`B_j(-z)=\overline{B_j(z)}`$ on $`\mathbb R`$, and this passes to $`\varphi`$. $`\square`$

Section 5 shows $`\limsup C(D)\le V\lt \infty`$. Choose $`D_j\to\infty`$ with $`C(D_j)\to\liminf C`$, and schedules within $`1/j`$ of the infimum. Proposition 3.1 gives $`\liminf C(D)\ge V`$, and the function $`\Phi`$ it produces has cost at most $`\liminf C\le V`$, so the minimum is attained.

## 4. Reduction to a smooth profile with finitely many phases

**Proposition 4.1.** Let $`\Phi`$ be admissible and $`0\lt \varepsilon\lt 1/10`$. There are $`\varphi_*\in H^\infty`$, a finite set $`\mathcal K`$ of $`k\ne\pm e_1`$ with $`\mathcal K=-\mathcal K`$, and functions $`c^*_k\in C_c^\infty(\Omega_k)`$, $`c^*_{-k}=\overline{c^*_k}`$, where

```math
\Omega_k=\{y\gt 1:\ ry\gt 1\ \forall r\in\mathrm{supp}\,k,\ |S_k^\bullet(y)|\lt 1\},
```

such that

- (B1) $`\varphi_*`$ is smooth on $`\mathbb R`$, $`\varphi_*(-z)=\overline{\varphi_*(z)}`$, and $`|\varphi_*^{(m)}(z)|\le C_m(1+|z|)^{-3}`$ for all $`m`$,
- (B2) $`\varphi_*(-i\lambda)\gt 0`$ for all $`\lambda\gt 0`$ and $`\varphi_*(-i)\ge1-5\varepsilon`$,
- (B3) $`\Phi_*(y,\psi)=\mathrm{Re}(\varphi_*(z)e^{i\psi_1})+\sum_{k\in\mathcal K}c_k^*(y)\chi_k(\psi)`$ has $`|\Pi_*(x,\psi,\theta)|\le\mathcal C(\Phi)+9\varepsilon`$ for **every** $`x\ge1`$, $`\psi`$ and $`\theta`$.

The proof has five steps. Write $`\mathcal C=\mathcal C(\Phi)`$ and $`M_0=\|\Phi\|_\infty\le\mathcal C`$.

**Label rotation.** Let $`\beta:[1,\infty)\to\mathbb R`$ be measurable, and let $`b(y)_r=\beta(ry)`$ if $`ry\ge1`$ and $`0`$ otherwise. Replace $`\Phi(y,\psi)`$ by $`\Phi(y,\psi+b(y))`$. As $`b(nx)_r=b(x)_{nr}`$, we have $`\sigma_n\psi+b(nx)=\sigma_n(\psi+b(x))`$. So $`\Pi(x,\psi,\theta)`$ becomes $`\Pi(x,\psi+b(x),\theta)`$ and the cost is unchanged. Each $`c_k(y)`$ is multiplied by the unimodular number $`\exp(i\sum_rk_r\beta(ry))`$ where it is nonzero, so (A0) and (A1) persist, and $`c_{e_1}`$ is multiplied by $`e^{i\beta(y)}`$.

**Step 1 (outer edge coefficient).** Write $`\varphi=\mathcal I\mathcal O`$ with $`\mathcal I`$ inner and $`\mathcal O`$ outer, $`\mathcal O(-i)\gt 0`$. $`|\varphi|`$ is even, so $`\mathcal O`$ has the symmetry in (A2) and is positive on the negative imaginary axis. As $`|\mathcal I(-i)|\le1`$, $`\mathcal O(-i)\ge1`$. A label rotation with $`e^{i\beta(y)}=\overline{\mathcal I(\sqrt{y^2-1})}`$ turns $`\varphi`$ into $`\mathcal O`$.

**Step 2 (decay).** For $`0\lt e\le1`$ let $`g(y)=(1+e\log(1+y))^{-2}`$, $`y\ge0`$. The function $`1+e\log(1+y)`$ is concave and increasing and $`t\mapsto t^{-2}`$ is convex and decreasing, so $`g`$ is convex and decreasing, with $`g(0)=1`$ and $`g(\infty)=0`$. By Pólya's criterion $`t\mapsto g(|t|)`$ is a positive definite continuous function on $`\mathbb R`$. Its restriction to $`x\mathbb Z`$ is positive definite, so by Herglotz' theorem $`g(|n|x)`$, $`n\in\mathbb Z`$, are the Fourier coefficients of a probability measure $`\kappa_x`$ on the circle. Replacing $`\Phi(y,\psi)`$ by $`g(y)\Phi(y,\psi)`$ replaces $`\Pi(x,\psi,\cdot)`$ by its convolution with $`\kappa_x`$, so the cost does not increase. Let $`\mathcal O_g`$ be the outer function with modulus $`g(\sqrt{1+z^2})`$. A label rotation by its argument turns the new edge coefficient $`g\mathcal O`$ into $`\mathcal O_g\mathcal O`$. By dominated convergence $`\log\mathcal O_g(-i)=\int\log g(\sqrt{1+z^2})\,dP\to0`$ as $`e\to0`$. Fix $`e`$ with $`\mathcal O_g(-i)\ge1-\varepsilon`$.

Two facts for later. First, $`\sum_n\frac1n\sup_{x\ge1}g(nx)=\sum_n g(n)/n\lt \infty`$ and $`\sum_ng(nx)/n\to0`$ as $`x\to\infty`$. Second, there is a constant $`C_0`$ with

```math
|\mathcal O_g(z-is)|\le C_0\,g(\sqrt{1+z^2}),\qquad z\in\mathbb R,\ 0\lt s\le1.\tag{4.1}
```

Indeed $`1+\sqrt{1+z^2}\le(1+\sqrt{1+(z-t)^2})(1+|t|)`$, hence $`1+e\log(1+\sqrt{1+z^2})\le(1+e\log(1+\sqrt{1+(z-t)^2}))(1+e\log(1+|t|))`$. So $`\log g`$ at $`z-t`$ exceeds $`\log g`$ at $`z`$ by at most $`2\log(1+\log(1+|t|))`$. The Poisson average of this over $`t`$ with the kernel $`s/(\pi(s^2+t^2))`$ is at most its value for $`s=1`$, since the function increases with $`|t|`$. That value is finite. Take $`C_0`$ to be its exponential.

**Step 3 (averaging over tiles, finitely many phases).** Now $`|\Phi(y,\cdot)|\le M_0g(y)`$. Choose $`N`$ with $`\frac4\pi M_0\sum_{n\gt N}g(n)/n\le\varepsilon`$. Let $`p_1,\dots,p_q`$ be the odd primes up to $`N`$ (if there are none, put $`B=\{1\}`$) and

```math
B=\{p_1^{a_1}\cdots p_q^{a_q}:0\le a_i\lt \Lambda\}\subset G .
```

For odd $`n=\prod p_i^{\alpha_i}\le N`$ the symmetric difference satisfies

```math
|n^{-1}B\,\triangle\,B|/|B|\le2\sum_i\alpha_i/\Lambda\le2\log_3(N)/\Lambda .\tag{4.2}
```

(For one coordinate the shift by $`\alpha_i`$ changes a fraction $`2\alpha_i/\Lambda`$ at most, and the shifts are done one after another.) Choose $`\Lambda`$ with $`\frac4\pi M_0\sum_{n\le N}\frac1n\cdot2\log_3(N)/\Lambda\le\varepsilon`$. For a finite set $`A\subset G`$ let $`K_A(\psi)=\prod_{r\in A}K(\psi_r)`$ with the Fejér kernel $`K`$ of order $`M\ge1/\varepsilon`$ and mean one. Convolution with $`K_A`$ on $`\mathbb T^G`$ multiplies the coefficient at $`\chi_k`$ by $`\prod_{r\in A}(1-|k_r|/M)_+`$ if $`\mathrm{supp}\,k\subset A`$, and by $`0`$ otherwise. It does not increase the sup norm. Define

```math
\Phi_1(y,\cdot)=\frac1{|B|}\sum_{h\in B}K_{h^{-1}B}*\Phi(y,\cdot).
```

The coefficient of $`\Phi_1`$ at $`k`$ is $`w_kc_k(y)`$ with a constant $`w_k\in[0,1]`$. Only finitely many $`w_k`$ are nonzero. So (A0) and (A1) persist. As $`1\in h^{-1}B`$ for every $`h\in B`$, $`w_{e_1}=1-1/M\ge1-\varepsilon`$.

*Cost.* The coefficient of $`\Phi(nx,\sigma_n\psi)`$ at a character lives on labels $`nr`$ when that of $`\Phi(nx,\cdot)`$ lives on labels $`r`$. Therefore $`(K_A*\Phi(nx,\cdot))\circ\sigma_n=K_{nA}*(\Phi(nx,\cdot)\circ\sigma_n)`$, and

```math
\Phi_1(nx,\sigma_n\psi)=\frac1{|B|}\sum_{h\in B}K_{nh^{-1}B}*(\Phi(nx,\cdot)\circ\sigma_n)=\frac1{|B|}\sum_{h'\in n^{-1}B}K_{h'^{-1}B}*(\Phi(nx,\cdot)\circ\sigma_n).\tag{4.3}
```

Replacing $`h'\in n^{-1}B`$ by $`h'\in B`$ changes this by at most $`M_0|n^{-1}B\triangle B|/|B|`$ in sup norm. After the replacement the averaging operator $`\mathcal A=\frac1{|B|}\sum_{h'\in B}K_{h'^{-1}B}*`$ is the same for all $`n`$. Let $`\Pi_{\le N}`$ be the part $`n\le N`$ of $`\Pi`$. By the choice of $`N`$, $`|\Pi_{\le N}|\le\mathcal C+\varepsilon`$, so $`|\mathcal A\Pi_{\le N}|\le\mathcal C+\varepsilon`$. With the choice of $`\Lambda`$ and the tail $`n\gt N`$ of $`\Phi_1`$ we get $`\mathcal C(\Phi_1)\le\mathcal C+3\varepsilon`$.

The new edge function is $`\varphi_1=(1-1/M)\mathcal O_g\mathcal O`$. It is outer and $`\varphi_1(-i)\ge(1-\varepsilon)^2`$. Let $`\mathcal K`$ be the set of $`k\ne\pm e_1`$ with $`w_k\ne0`$.

**Step 4 (smooth coefficients).** From now on $`\mathcal K`$ is fixed. Let $`C_1=2C_0(M_0+\|\mathcal O\|_\infty)`$ and $`C_2=C_1(|\mathcal K|+1)`$. Choose $`N'\ge3`$ with $`\frac4\pi C_2\sum_{n\gt N'}g(n)/n\le\varepsilon`$ and $`X_1`$ with $`\frac4\pi C_2\sum_ng(nx)/n\le\varepsilon`$ for $`x\ge X_1`$. Put $`X_2=N'X_1`$. For $`0\lt s,d\le1`$ let

```math
\varphi_2(z)=\varphi_1(z-is)(1+idz)^{-3}.
```

By (4.1), $`|\varphi_2(z)|\le C_1g(\sqrt{1+z^2})`$. As $`s,d\to0`$, $`\varphi_2\to\varphi_1`$ almost everywhere on $`\mathbb R`$ (Fatou), and $`\varphi_2(-i)\to\varphi_1(-i)`$. For $`k\in\mathcal K`$ the function $`w_kc_k/(M_0g)`$ is bounded by one and, by (A0), (A1) and Lemma 2.1(ii), vanishes almost everywhere outside $`\overline{\Omega_k}`$, in fact outside $`\Omega_k`$. (For $`k=0`$ we have $`\Omega_0=(1,\infty)`$.) So it is, on $`[1,X_2]`$, a limit in measure of functions in $`C_c^\infty(\Omega_k)`$ bounded by one: cut to a compact subset of $`\Omega_k`$ and mollify. Multiply by $`M_0g`$. We obtain $`c'_k\in C_c^\infty(\Omega_k)`$ with $`|c'_k|\le M_0g`$ and $`c'_{-k}=\overline{c'_k}`$.

Let $`\Phi_2=\mathrm{Re}(\varphi_2e^{i\psi_1})+\sum_{\mathcal K}c'_k\chi_k`$, with residual $`\Pi_2`$. We have $`|\Phi_2(y,\cdot)|\le C_2g(y)`$, so the series for $`\Pi_2`$ converges uniformly, $`\Pi_2`$ is continuous on $`[1,\infty)\times\mathbb T^G\times[0,2\pi]`$, and

```math
\rho(x)=\max_{\psi,\theta}|\Pi_2(x,\psi,\theta)|
```

is continuous. For $`x\ge X_1`$, $`\rho(x)\le\varepsilon`$. Let $`\varepsilon'`$ satisfy $`\frac4\pi(|\mathcal K|+1)\varepsilon'\sum_{n\le N'}\frac1n\le\varepsilon`$. For any $`\gamma\gt 0`$ we can choose $`s,d`$ and $`c'_k`$ so that $`|\varphi_2-\varphi_1|\le\varepsilon'`$ and $`|c'_k-w_kc_k|\le\varepsilon'`$ for all $`y\in[1,X_2]`$ outside a set $`E_0`$ with $`\int_{E_0}dy/y\le\gamma`$. If $`x\le X_1`$ and $`nx\notin E_0`$ for all odd $`n\le N'`$, then, for almost every such $`x`$, the parts $`n\le N'`$ of $`\Pi_1`$ and $`\Pi_2`$ differ by at most $`\varepsilon`$. The parts $`n\gt N'`$ of both are at most $`\varepsilon`$, since $`|\Phi_1(y,\cdot)|\le M_0g(y)\le C_2g(y)`$. So $`\rho(x)\le\mathcal C+6\varepsilon`$ for almost every such $`x`$. Consequently the compact set

```math
E=\{x\in[1,X_1]:\rho(x)\ge\mathcal C+7\varepsilon\}
```

is contained, up to a null set, in $`\bigcup_{n\le N'}n^{-1}E_0`$, and $`\int_Edx/x\le N'\gamma`$.

**Step 5 (repair on the bad set).** Order of choices: $`\eta\in(0,1)`$ with $`\eta\,\frac4\pi C_2\sum_ng(n)/n\le\varepsilon`$. Then $`J`$ with $`\frac4\pi C_2\sum_{n\le N'}\frac1n\cdot|\log\eta|/J\le\varepsilon`$. Then the finite set $`\mathcal W`$ of all products of at most $`J`$ factors $`n^{\pm1}`$, $`3\le n\le N'`$ odd. Then $`\gamma'`$ with $`|\log\eta|\frac2\pi\arccos(e^{-|\mathcal W|\gamma'})\le\varepsilon`$. Then $`\gamma`$ with $`N'\gamma\lt \gamma'`$, and finally $`s,d,c'_k`$ as in Step 4, with $`s,d`$ also so small that $`\varphi_2(-i)\ge\varphi_1(-i)-\varepsilon`$. None of $`C_2,N',X_1,\eta,J,\mathcal W,\gamma'`$ depends on $`s,d,c_k'`$.

Let $`E'\supset E`$ be a bounded open subset of $`(0,\infty)`$, bounded away from $`0`$, with $`\int_{E'}dy/y\le\gamma'`$. For $`y\in(0,\infty)`$ let $`\mathrm d(y)`$ be the least number of steps $`y\mapsto n^{\pm1}y`$, $`3\le n\le N'`$ odd, which lead from $`y`$ into $`E'`$ ($`\infty`$ if there is none). Let $`f=\min(1,\mathrm d/J)`$. Then $`f=0`$ on $`E'`$, $`|f(ny)-f(y)|\le1/J`$ for odd $`n\le N'`$, and $`\{f\lt 1\}\subset\bigcup_{r\in\mathcal W}rE'`$, so $`\int(1-f)dy/y\le|\mathcal W|\gamma'`$. Let $`\tilde f(y)=\int f(e^ty)\omega(t)dt`$ with a smooth probability density $`\omega`$ of small support. Then $`\tilde f`$ is smooth, the difference bound and the integral bound persist, $`1-\tilde f`$ has compact support in $`(0,\infty)`$, and $`\tilde f=0`$ on the compact set $`E`$ if the support of $`\omega`$ is small enough. Put $`g_1=\eta^{1-\tilde f}\in[\eta,1]`$. Then $`g_1=\eta`$ on $`E`$ and, since $`|e^a-e^b|\le|a-b|`$ for $`a,b\le0`$,

```math
|g_1(ny)-g_1(y)|\le|\log\eta|/J,\qquad n\le N'\text{ odd}.
```

The function $`u(z)=\log g_1(\sqrt{1+z^2})`$ is even and in $`C_c^\infty(\mathbb R)`$. Let $`\mathcal O_1`$ be the outer function of modulus $`e^u`$, with boundary argument $`\beta`$. $`\beta`$ is, up to sign, the Hilbert transform of $`u`$, so it is smooth and all its derivatives (and $`\beta`$) are bounded. With $`y=\sqrt{1+z^2}`$ we have $`dP=\frac2\pi\frac{1}{\sqrt{y^2-1}}\frac{dy}y`$ for both signs of $`z`$ together. The density decreases in $`y`$, so a function $`0\le q\le1`$ with $`\int_1^\infty q\,dy/y\le t`$ has $`\int q\,dP\le\frac2\pi\arccos(e^{-t})`$. Hence $`\log\mathcal O_1(-i)=-|\log\eta|\int(1-\tilde f)dP\ge-\varepsilon`$ and $`\mathcal O_1(-i)\ge1-\varepsilon`$.

Multiply $`\Phi_2(y,\cdot)`$ by $`g_1(y)`$ and apply the label rotation with $`\beta(\sqrt{y^2-1})`$. The result is $`\Phi_*`$ with $`\varphi_*=\mathcal O_1\varphi_2`$ and $`c_k^*(y)=g_1(y)\exp(i\sum_rk_r\beta(s_r(y)))c_k'(y)`$. On the support of $`c'_k`$ every $`ry`$, $`r\in\mathrm{supp}\,k`$, is larger than one, so $`c^*_k\in C_c^\infty(\Omega_k)`$. For every $`x\ge1`$, with $`\psi'=\psi+b(x)`$,

```math
\Pi_*(x,\psi,\theta)=\frac4\pi\sum_n\frac{g_1(nx)}n\Phi_2(nx,\sigma_n\psi')\sin n\theta=g_1(x)\Pi_2(x,\psi',\theta)+\text{error},
```

and the error is at most $`\varepsilon`$ from $`n\le N'`$ (choice of $`J`$) plus $`\varepsilon`$ from $`n\gt N'`$ (as $`|g_1(nx)-g_1(x)|\le1`$). If $`x\in E`$, then $`g_1(x)\rho(x)\le\eta\frac4\pi C_2\sum g(n)/n\le\varepsilon`$. If $`x\notin E`$, then $`\rho(x)\le\mathcal C+7\varepsilon`$. So $`|\Pi_*|\le\mathcal C+9\varepsilon`$, which is (B3).

(B2): $`\varphi_2(-i\lambda)=\varphi_1(-i(\lambda+s))(1+d\lambda)^{-3}\gt 0`$ and $`\mathcal O_1(-i\lambda)\gt 0`$. Also $`\varphi_*(-i)\ge(1-\varepsilon)((1-\varepsilon)^2-\varepsilon)\ge1-5\varepsilon`$. (B1): all derivatives of $`\varphi_1(\cdot-is)`$ are bounded by Cauchy's estimate, those of $`\mathcal O_1=e^{u+i\beta}`$ are bounded, and those of $`(1+idz)^{-3}`$ are $`O((1+|z|)^{-3})`$. The symmetry holds for each factor. $`\square`$

## 5. Upper bound: $`\limsup C(D)\le V`$

**The positive kernel.** For $`v\gt 0`$ let $`m_v=\frac12(\delta_v+\delta_{-v})+G_v(w)1_{|w|\lt v}dw`$ with $`G_v(w)=\frac v2\,g_0(\sqrt{v^2-w^2})`$, $`g_0(t)=I_1(t)/t`$. Then for all $`x`$

```math
\int\cos(xw)\,dm_v(w)=\cos(v\sqrt{x^2-1}),\qquad m_v(\mathbb R)=\cosh v .\tag{5.1}
```

*Proof.* Let $`x\gt 0`$ and expand $`q\mapsto\cos(v\sqrt{x^2-q})`$ at $`q=0`$. From $`\cos\sqrt t=\sqrt{\pi/2}\,t^{1/4}J_{-1/2}(\sqrt t)`$ and $`\frac d{dt}(t^{-\alpha/2}J_\alpha(\sqrt t))=-\frac12t^{-(\alpha+1)/2}J_{\alpha+1}(\sqrt t)`$ the coefficient of $`q^{j+1}`$ is

```math
\frac{v^{2j+2}}{2^{j+1}(j+1)!}\sqrt{\tfrac\pi2}\,(vx)^{-j-1/2}J_{j+1/2}(vx).
```

On the other side, with $`\frac v2\sum_jq^{j+1}(v^2-w^2)^j/(2^{2j+1}j!(j+1)!)`$ in place of $`G_v`$ (this is $`G_v`$ at $`q=1`$, and the point masses give the constant term $`\cos(vx)`$), Poisson's integral $`\int_{-v}^v\cos(xw)(v^2-w^2)^jdw=\sqrt\pi\,j!\,(2v/x)^{j+1/2}J_{j+1/2}(xv)`$ gives the same coefficient. Both are $`\sqrt\pi\,2^{-j-3/2}v^{j+3/2}x^{-j-1/2}J_{j+1/2}(vx)/(j+1)!`$. Both sides are entire in $`q`$, so they agree at $`q=1`$. Both are even and entire in $`x`$, so the identity holds for all $`x`$, and $`x=0`$ gives the mass. $`\square`$

We use these facts on $`g_0`$. It is positive and increasing on $`[0,\infty)`$ and $`g_0(t)\le\frac12e^t`$. $`g_0(t)\sim e^t/(\sqrt{2\pi}t^{3/2})`$, so $`g_0(t)\ge c_1e^tt^{-3/2}`$ for $`t\ge1`$ with some $`c_1\gt 0`$. $`(\log g_0)'=I_2/I_1`$ is continuous and positive on $`[1,\infty)`$ and tends to one, so it is at least some $`c_0\gt 0`$ there, and it is at most one.

**Proposition 5.1.** Let $`\varphi_*,\mathcal K,c_k^*`$ be as in Proposition 4.1, with $`|\Pi_*|\le\mathcal C_*`$ everywhere. Then $`\limsup_{D\to\infty}C(D)\le\mathcal C_*/\varphi_*(-i)`$.

*Proof.* Fix $`\rho\in(0,1)`$. All constants below may depend on $`\rho`$ and on the profile, not on $`\tau`$ or $`x`$.

*The function $`k`$.* Let $`k(v)=\frac1{2\pi}\int\varphi_*(z)e^{ivz}dz`$. By (B1) $`\varphi_*\in H^\infty\cap L^1(\mathbb R)`$, so it is in the Hardy space $`H^1`$ of $`\mathbb C_-`$ and $`k(v)=0`$ for $`v\lt 0`$. By the symmetry $`k`$ is real. As $`z\varphi_*\in L^1`$, $`k\in C^1(\mathbb R)`$ with $`|k'|\le K`$. So $`k(0)=0`$ and $`|k(v)|\le Kv`$ for $`v\ge0`$. As $`\varphi_*,\varphi_*',z\varphi_*,(z\varphi_*)'\in L^2`$, $`(1+v)k`$ and $`(1+v)k'`$ are in $`L^2`$, so $`k,k'\in L^1`$. Fourier inversion gives $`\varphi_*(z)=\int_0^\infty k(v)e^{-ivz}dv`$ for $`\mathrm{Im}z\le0`$. Put

```math
\kappa(v)=k(v)+\rho e^{-v},\qquad\varphi_\rho(z)=\int_0^\infty\kappa e^{-ivz}dv=\varphi_*(z)+\frac\rho{1+iz} .
```

Then $`\kappa`$ is bounded, $`\kappa,\kappa'\in L^1(0,\infty)`$, $`\kappa(v)\to0`$ as $`v\to\infty`$, $`\varphi_\rho(-i\lambda)\gt 0`$ for $`\lambda\gt 0`$, and there is $`v_0\in(0,1)`$ with $`\kappa\ge\rho/2`$ on $`[0,v_0]`$.

*The slower terms.* For $`z\gt 0`$, $`y=\sqrt{1+z^2}`$, let $`h(z)=\sum_{k\in\mathcal K}c_k^*(y)e^{i\tau S_k(y)}`$. Extend $`h`$ evenly. It is real, smooth, and supported in a fixed compact subset of $`\mathbb R\setminus\{0\}`$. By compactness there is $`\delta\in(0,1/8)`$ with $`|S_k^\bullet|\le1-4\delta`$ on the support of $`c_k^*`$ for all $`k\in\mathcal K`$. Let $`\hat h(v)=\int he^{-ivz}dz`$. For $`|v|\ge(1-2\delta)\tau`$ the phases $`\pm\tau S_k-vz`$ have derivative of modulus at least $`|v|-(1-4\delta)\tau\ge2\delta|v|\ge\delta(|v|+\tau/2)`$, and higher derivatives $`O(\tau)`$. Repeated integration by parts gives for every $`m`$

```math
|\hat h(v)|+|\hat h'(v)|+|\hat h''(v)|\le C_m(|v|+\tau)^{-m},\qquad|v|\ge(1-2\delta)\tau .
```

Let $`\chi\in C_c^\infty(-1+\delta,1-\delta)`$ be even with $`0\le\chi\le1`$ and $`\chi=1`$ on $`|s|\le1-2\delta`$. Put $`a(v)=\frac1\pi\chi(v/\tau)\hat h(v)`$ and $`h_\tau(z)=\int_0^{(1-\delta)\tau}a(v)\cos(vz)dv`$. $`a`$ is real, even and bounded uniformly in $`\tau`$. The transform of $`h-h_\tau`$ is $`(1-\chi(v/\tau))\hat h(v)`$, so

```math
|h(z)-h_\tau(z)|\le C\tau^{-1}(1+z^2)^{-1}.\tag{5.2}
```

*The measure.* Let

```math
\nu=\int_0^\tau\kappa(v)\,m_{\tau-v}\,dv+\int_0^{(1-\delta)\tau}a(v)\,m_v\,dv .
```

It is even, lives on $`[-\tau,\tau]`$, and by (5.1), for $`x\ge1`$ and $`z=\sqrt{x^2-1}`$,

```math
\int\cos(xw)d\nu=\int_0^\tau\kappa(v)\cos((\tau-v)z)dv+h_\tau(z).\tag{5.3}
```

Its total mass is, as $`|\int a(v)\cosh v\,dv|\le C\tau e^{(1-\delta)\tau}`$,

```math
\mathcal M=\int_0^\tau\kappa(v)\cosh(\tau-v)dv+\int a\cosh v\,dv=\tfrac12e^\tau(\varphi_\rho(-i)+o(1)).\tag{5.4}
```

*Positivity for all large $`\tau`$.* $`\nu`$ is absolutely continuous. For $`|w|\lt \tau`$ its density is

```math
\mathcal D(w)=\tfrac12\kappa(\tau-|w|)+\int_0^{\tau-|w|}\kappa(v)G_{\tau-v}(w)dv+A(w),
```

where $`A(w)=0`$ for $`|w|\ge(1-\delta)\tau`$ and $`A(w)=\frac12a(|w|)+\int_{|w|}^{(1-\delta)\tau}a(v)G_v(w)dv`$ otherwise. We may take $`v_0\lt \delta`$. Put $`\lambda=\tau/\sqrt{\tau^2-w^2}\ge1`$ and $`\ell(v)=\sqrt{(\tau-v)^2-w^2}`$ for $`0\le v\le\tau-|w|`$. Since $`t/\sqrt{t^2-w^2}`$ decreases in $`t`$, $`-\ell'(v)\ge\lambda`$.

*Region I, $`\tau-|w|\le v_0`$.* For $`\tau\ge1`$, $`A(w)=0`$, and $`\kappa\ge\rho/2`$ on the range of integration. So $`\mathcal D(w)\gt 0`$.

*Region II, $`\tau-|w|\gt v_0`$ and $`\lambda\ge\Lambda_0`$,* where $`\Lambda_0\ge(1-(1-\delta)^2)^{-1/2}`$ is fixed below. Then $`|w|\ge(1-\delta)\tau`$ and $`A(w)=0`$. Let $`X=\ell(v_0/2)`$ and $`G_*=G_{\tau-v_0/2}(w)`$. As $`|w|\lt \tau-v_0`$, $`X^2\ge(\tau-\frac{v_0}2)^2-(\tau-v_0)^2=\frac{v_0}2(2\tau-\frac{3v_0}2)\ge\frac{v_0\tau}2`$ for $`\tau\ge\frac32`$. So $`X\to\infty`$ and $`G_*\to\infty`$ uniformly in the region. In particular $`X\ge1`$ once $`\tau\ge2/v_0`$. This is needed below, where the lower bound $`c_0`$ for $`(\log g_0)'`$ is used on intervals contained in $`[1,X]`$. $`G_{\tau-v}(w)`$ decreases in $`v`$, so the part $`0\le v\le v_0/2`$ contributes at least $`\frac\rho2\frac{v_0}2G_*`$. The part $`v_0/2\le v\le v_0`$ is nonnegative. For $`v\ge v_0`$, if $`\ell(v)\ge1`$ then $`G_{\tau-v}(w)\le G_*e^{-c_0(X-\ell(v))}\le G_*e^{-c_0\lambda(v-v_0/2)}`$, and if $`\ell(v)\lt 1`$ then $`G_{\tau-v}(w)\le G_*g_0(1)/g_0(X)\le G_*e^{-c_0(X-1)}`$. Therefore

```math
\mathcal D(w)\ge G_*\Big[\frac{\rho v_0}4-\frac{\|\kappa\|_\infty e^{-c_0\lambda v_0/2}}{c_0\lambda}-\|\kappa\|_1e^{-c_0(X-1)}\Big]-\tfrac12\|\kappa\|_\infty .
```

Fix $`\Lambda_0`$ so that the second term is at most $`\rho v_0/16`$ for $`\lambda\ge\Lambda_0`$. For large $`\tau`$ the third term and $`\|\kappa\|_\infty/(2G_*)`$ are also at most $`\rho v_0/16`$ each. So $`\mathcal D(w)\gt 0`$.

*Region III, $`\tau-|w|\gt v_0`$ and $`1\le\lambda\le\Lambda_0`$.* Let $`\ell_0=\sqrt{\tau^2-w^2}=\tau/\lambda\ge\tau/\Lambda_0`$. We claim $`\mathcal D(w)/G_\tau(w)-\varphi_\rho(-i\lambda)\to0`$ uniformly in the region. As $`\varphi_\rho(-i\lambda)`$ has a positive minimum on $`[1,\Lambda_0]`$, this gives $`\mathcal D(w)\gt 0`$. Moreover $`\tau-|w|=\tau(1-\sqrt{1-\lambda^{-2}})\ge\tau/(2\lambda^2)\ge\tau/(2\Lambda_0^2)`$, so the range $`0\le v\le\tau-|w|`$ of the integral exhausts $`[0,\infty)`$ as $`\tau\to\infty`$, uniformly in the region. If the claim fails, there are $`\tau_j\to\infty`$ and $`w_j`$ with $`\lambda_j\to\lambda\in[1,\Lambda_0]`$ along which the difference stays away from zero. For fixed $`v`$, $`\ell(v)-\ell_0=(-2\tau_jv+v^2)/(\ell(v)+\ell_0)\to-\lambda v`$. By the asymptotics of $`g_0`$, $`G_{\tau_j-v}(w_j)/G_{\tau_j}(w_j)\to e^{-\lambda v}`$. The ratio is at most one and $`\kappa\in L^1`$, so by dominated convergence the integral over $`\kappa`$, divided by $`G_{\tau_j}(w_j)`$, tends to $`\int_0^\infty\kappa e^{-\lambda v}dv=\varphi_\rho(-i\lambda)`$. The boundary term is bounded and $`G_{\tau_j}(w_j)\ge\frac{\tau_j}2c_1e^{\ell_0}\ell_0^{-3/2}\to\infty`$. Finally $`|A(w)|\le C(1+\tau^2e^{\ell_1})`$ with $`\ell_1=\sqrt{(1-\delta)^2\tau^2-w^2}`$, and $`\ell_0-\ell_1=\frac{(1-(1-\delta)^2)\tau^2}{\ell_0+\ell_1}\ge\frac{\delta\tau}2`$, so $`A(w_j)/G_{\tau_j}(w_j)\to0`$. This is a contradiction.

So there is $`\tau_0`$ such that $`\nu\ge0`$ for every real $`\tau\ge\tau_0`$. By (5.4) $`\nu/\mathcal M`$ is then an even probability on $`[-\tau,\tau]`$, an admissible schedule for $`D=2\tau/\pi`$.

*Its cost.* For $`z\ge0`$,

```math
\int_0^\tau\kappa(v)\cos((\tau-v)z)dv=\mathrm{Re}(e^{i\tau z}\varphi_\rho(z))-\int_0^\infty\kappa(\tau+t)\cos(tz)dt .
```

The last integral is at most $`\int_\tau^\infty|\kappa|`$ and, after an integration by parts, at most $`z^{-1}\int_\tau^\infty|\kappa'|`$. Both integrals tend to zero. With (5.2) and (5.3),

```math
\mathcal M F(x)=\mathrm{Re}(e^{i\tau z}\varphi_*(z))+h(z)+\mathrm{Re}\frac{\rho e^{i\tau z}}{1+iz}+r_\tau(z),\qquad|r_\tau(z)|\le\frac{\epsilon_\tau}{1+z},\quad\epsilon_\tau\to0 .
```

Insert this in (1.1) with $`z_n=\sqrt{n^2x^2-1}`$. The first two terms are exactly $`\Phi_*(nx,\sigma_n\psi)`$ at $`\psi_r=\tau s_r(x)`$ (put $`\psi_r=0`$ if $`rx\lt 1`$, those labels do not occur), because $`s_r(nx)=s_{nr}(x)`$. So their sum over $`n`$ is $`\Pi_*(x,\psi,\theta)`$, bounded by $`\mathcal C_*`$. As $`|1+iz_n|=nx\ge n`$ and $`1+z_n\ge n`$, the other two contribute at most $`\frac4\pi(\rho+\epsilon_\tau)\sum_n n^{-2}=\frac\pi2(\rho+\epsilon_\tau)`$. Hence for every $`x\ge1`$

```math
\cosh(\tau)\|P_x\|_\infty\le\frac{\cosh\tau}{\mathcal M}\Big(\mathcal C_*+\frac\pi2(\rho+\epsilon_\tau)\Big),\qquad\frac{\cosh\tau}{\mathcal M}\to\frac1{\varphi_*(-i)+\rho/2}.
```

So $`\limsup C(D)\le(\mathcal C_*+\pi\rho/2)/\varphi_*(-i)`$. Let $`\rho\to0`$. $`\square`$

**End of the proof of Theorem 1.** Given $`\varepsilon`$, take $`\Phi`$ with $`\mathcal C(\Phi)\le V+\varepsilon`$ and apply Propositions 4.1 and 5.1. Then $`\limsup C(D)\le(V+10\varepsilon)/(1-5\varepsilon)`$, so $`\limsup C(D)\le V`$. Section 3 gives $`\liminf C(D)\ge V`$ and attainment. $`V`$ is finite, and $`V\ge1`$ by Lemma 2.2. The parameter $`D`$ ran through the reals in both parts. No independence of the phases and no property of special sequences of $`D`$ was used for the upper bound. $`\square`$

## 6. Proof of Theorem 2

By Theorem 1 every admissible function bounds $`L`$ from above. Only the half $`\limsup C(D)\le V`$ (Propositions 4.1 and 5.1) is used. The certificate by itself bounds the value $`V`$ of the limit problem. The step from $`V`$ to $`C(D)`$ is that written proof. Let $`A,B\ge0`$ be bounded measurable functions on $`[1,\infty)`$ with $`B(y)=0`$ for $`y^2\lt 10/9`$, let $`w=A+B\gt 0`$ with $`\log w\in L^1(dP)`$ as a function of $`z`$, and let

```math
\Phi_0(y,\psi)=w(y)\cos\psi_1+\tfrac12B(y/3)1_{y\ge3}\cos\psi_{1/3}.
```

(A0) is clear. For (A1) at $`k=\pm e_{1/3}`$ and $`y=3q`$, $`|S_k^\bullet(y)|=\frac{\sqrt{9q^2-1}}{9\sqrt{q^2-1}}\le1`$ exactly when $`q^2\ge10/9`$. Let $`\varphi`$ be the outer function with modulus $`w(\sqrt{1+z^2})`$, so $`\varphi(-i)=\exp\int\log w\,dP`$. A label rotation makes the edge coefficient $`\varphi/2`$ at no cost, and division by $`\varphi(-i)`$ makes the function admissible. So

```math
L\le\mathcal C(\Phi_0)\exp\Big(-\int\log w\,dP\Big).\tag{6.1}
```

In the residual at $`x`$, an odd integer label $`j`$ occurs for $`n=j`$ and for $`n=3j`$. Together these give $`\frac{\cos\psi_j}j[A(jx)\sin\alpha+B(jx)(\sin\alpha+\frac16\sin3\alpha)]`$ with $`\alpha=j\theta`$. With $`t=\sin\alpha`$, $`\sin\alpha+\frac16\sin3\alpha=\frac32t-\frac23t^3`$. On $`[-1,1]`$ its modulus is at most $`\frac{\sqrt3}2`$, attained at $`t=\pm\frac{\sqrt3}2`$. The other labels are $`n/3`$ with $`3\nmid n`$. Hence $`\mathcal C(\Phi_0)\le\frac4\pi\sup_{x\ge1}\Gamma(x)`$ with

```math
\Gamma(x)=\sum_{j\ \mathrm{odd}}\frac{A(jx)+\frac{\sqrt3}2B(jx)}j+\sum_{\substack{n\ \mathrm{odd},\ 3\nmid n\\nx\ge3}}\frac{B(nx/3)}{2n}.\tag{6.2}
```

The file `certificate.json` gives rational $`1=y_0\lt \dots\lt y_{87}=Y=15`$, rational constants $`A_i,B_i`$ on $`[y_i,y_{i+1})`$, and $`T`$, with $`A(y)=TY/y`$, $`B(y)=0`$ for $`y\ge Y`$. The checker verifies the following with exact rationals.

- $`B_i=0`$ unless $`y_i^2\ge10/9`$.
- $`\Gamma(x)\le1`$ for all $`x\ge1`$. Between consecutive points of the finite set $`\{y_i/n\}\cup\{3y_i/n\}`$ all terms with $`jx\lt Y`$ and $`nx/3\lt Y`$ are constant. The rest is $`\frac{TY}x\sum_{j\ge j_0}j^{-2}`$, where $`j_0`$ is the first odd $`j`$ with $`jx\ge Y`$ and is constant on the interval. It decreases in $`x`$, so the left end is the worst point. For $`j_0\ge3`$ the sum is at most $`\frac1{2(j_0-1)}`$, because $`j^{-2}\le\frac12\int_{j-1}^{j+1}t^{-2}dt`$ by convexity. For $`j_0=1`$ it is $`\pi^2/8\lt 1.2338`$. The largest point of the set is $`3Y`$, and beyond it only the decreasing rest remains.
- $`\frac{\sqrt3}2`$ is replaced by the larger number $`0.8660255`$, whose square exceeds $`3/4`$.

The logarithmic mean is bounded below with outward rounded fixed point numbers. With $`z=\cot t`$, $`y=1/\sin t`$, and $`\alpha_i=\arcsin(1/y_i)`$,

```math
\int\log w\,dP=\frac2\pi\sum_i(\alpha_i-\alpha_{i+1})\log(A_i+B_i)+\frac2\pi\int_0^{\alpha}\log(TY\sin t)\,dt,\qquad\alpha=\arcsin(1/Y).
```

As $`\sin t\ge t(1-t^2/6)`$ and $`\log(1-t^2/6)\ge-t^2/5`$ on $`[0,1]`$, the last integral is at least $`\alpha(\log(TY\alpha)-1)-\alpha^3/15`$. The result is $`\int\log w\,dP\ge-0.525277`$ and $`L\le2.152951\lt 2.153`$. $`\square`$

The profile was found by a convex optimisation (`src/design_cert.py`). Nothing is claimed about its optimality.

## 7. Proof of Theorem 3

An uncorrelated profile with nonincreasing amplitude is $`\Phi=\mathrm{Re}(\varphi(z)e^{i\psi_1})`$ with (A2) and $`|\varphi(z)|=w(\sqrt{1+z^2})`$, $`w`$ nonincreasing. The phases $`\psi_n`$ are independent coordinates, so with $`\theta=\pi/2`$ and $`x\downarrow1`$ the cost is exactly $`\frac4\pi\sum_nw_n/n`$, $`w_n=w(n+)`$. (It is at most this since $`|\sin|\le1`$ and $`w(nx)\le w_n`$ for $`x\gt 1`$. It is at least this because, for almost every $`x`$, each Fejér mean of $`\Pi(x,\cdot,\cdot)`$ in $`\theta`$ is a trigonometric polynomial bounded by the cost. At $`\theta=\pi/2`$ and suitable $`\psi`$ it equals $`\frac4\pi\sum_{n\le M}(1-\frac n{M+1})\frac{w(nx)}n`$. Let $`x\downarrow1`$ and then $`M\to\infty`$.) The $`P`$ measure of $`\{n\lt y\lt n+2\}`$ is $`p_n`$, and $`\sum p_n=1`$. As $`1=\varphi(-i)`$ and $`|\varphi(-i)|\le\exp\int\log w\,dP`$, monotonicity gives $`0\le\int\log w\,dP\le\sum p_n\log w_n`$. By Jensen's inequality

```math
\sum_n\frac{w_n}n=\sum_np_n\frac{w_n}{np_n}\ge\exp\Big(\sum_np_n\log w_n-\sum_np_n\log(np_n)\Big)\ge\exp\Big(-\sum_np_n\log(np_n)\Big).
```

Equality holds for $`w=\mathrm{const}\cdot np_n`$ on $`(n,n+2)`$ and $`\varphi`$ outer (after a label rotation if needed), provided $`np_n`$ is nonincreasing. From $`p_n=\frac2\pi\int_{1/(n+2)}^{1/n}(1-s^2)^{-1/2}ds`$,

```math
\frac4{\pi(n+2)}\le np_n\le\frac4{\pi(n+2)}(1-n^{-2})^{-1/2}\quad(n\ge3\text{ for the upper bound}).\tag{7.1}
```

So $`(n+2)p_{n+2}\lt np_n`$ follows from $`(n+4)^2(1-(n+2)^{-2})\gt (n+2)^2`$, that is $`4n+12\gt \big(\frac{n+4}{n+2}\big)^2`$. This holds for all $`n\ge1`$, since the right side is at most $`25/9`$.

*Numerical value.* The checker sums $`n\lt N=2001`$ with outward rounding. For the tail put $`\alpha=\arcsin(1/N)`$ and $`q=2\alpha/\pi=\sum_{n\ge N}p_n`$. By (7.1), $`-\log(np_n)`$ lies between $`\log\frac\pi4+\log(n+2)+\frac12\log(1-N^{-2})`$ and $`\log\frac\pi4+\log(n+2)`$. On $`n\lt y\lt n+2`$ we have $`\log y\le\log(n+2)\le\log y+\frac2N`$. Also $`\int_{y\gt N}\log y\,dP=\frac2\pi\int_0^\alpha(-\log\sin t)dt`$ lies between $`\frac2\pi\alpha(1-\log\alpha)`$ and $`\frac2\pi(\alpha(1-\log\alpha)+\frac{\alpha^3}{15})`$. Hence

```math
q\log\tfrac\pi4+\tfrac2\pi\alpha(1-\log\alpha)+\tfrac q2\log(1-N^{-2})\le-\sum_{n\ge N}p_n\log(np_n)\le q\log\tfrac\pi4+\tfrac2\pi\big(\alpha(1-\log\alpha)+\tfrac{\alpha^3}{15}\big)+\tfrac{2q}N .
```

This gives the enclosure in Theorem 3. $`\square`$

## 8. What stays open

The exact value of $`L`$ is not determined. The bounds are $`1\le L\lt 2.153`$ from this text, and the proposers' note states $`L\gt 1.03696`$. No rate of convergence is given, since Proposition 3.1 uses compactness. The model is the one of the question: lossless pipe, linear acoustics, monotone closure, all $`0\lt T\le1`$.
