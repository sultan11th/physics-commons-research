# Trapping a distant impulse with at most K lighter masses: the rate law for budget θ/L, and a finite support criterion at a fixed budget

## 0. Setting, results, and what stays open

The question fixes the total deficit at $`1/L`$. We study the same chain with total deficit at most $`\theta/L`$, where $`\theta\gt 0`$ is fixed and $`L\to\infty`$. The question is the case $`\theta=1`$. Rescaling lengths shows that this is the same as keeping the budget $`1/L`$ and putting the source at distance about $`\theta L`$.

Write $`B_L(\theta)`$ and $`B_{L,K}(\theta)`$ for the suprema with this budget. Put $`m=4\theta`$.

**Continuum problem.** For a nonnegative Borel measure $`a`$ on $`[0,\infty)`$ of finite mass $`|a|`$ let $`H_a=-d^2/dx^2-a`$ on $`L^2(\mathbb R)`$, defined by the form $`\int|u'|^2-\int|u|^2da`$ on $`H^1(\mathbb R)`$. Let $`-k_n^2`$ with $`k_n\gt 0`$ be its negative eigenvalues and $`\psi_n`$ real orthonormal eigenfunctions. Define

```math
J(a)=\sum_n\psi_n(-1)^2,\qquad C(m)=\max_{|a|\le m}J(a),\qquad C_K(m)=\max_{|a|\le m,\ |\mathrm{supp}\,a|\le K}J(a).
```

**Lemma 0 (reduction).** For every $`\theta\gt 0`$ and $`K\ge1`$ we have $`L\,B_L(\theta)\to C(4\theta)`$ and $`L\,B_{L,K}(\theta)\to C_K(4\theta)`$. Both maxima exist, $`J`$ is continuous for vague convergence on $`\{|a|\le m\}`$, and $`C_K(m)\uparrow C(m)`$ as $`K\to\infty`$.

For $`\theta=1`$ this is formula (1) of the proposers' note (Zhang and Cui). Section 1 gives the full argument for general $`\theta`$.

**Theorem A (rate law).** Put $`\gamma_K=1-3^{1-K}`$. For all real $`m\ge1`$ and all integers $`K\ge1`$

```math
\frac{1}{289}\,m^{-\gamma_K}\ \le\ 1-e\,C_K(m)\ \le\ 160\,m^{-\gamma_K},\qquad \frac{1}{214\,m}\ \le\ 1-e\,C(m)\ \le\ \frac{160}{m}.
```

So the deficit from the ideal value $`1/e`$ has order $`1,\ m^{-2/3},\ m^{-8/9},\ m^{-26/27},\dots`$ for $`K=1,2,3,4,\dots`$ and order $`m^{-1}`$ without a limit on $`K`$.

**Corollary A.** Let $`\theta\gt 1/4`$. If $`\lim_L B_{L,K}(\theta)/B_L(\theta)=1`$, then $`3^{K-1}\ge\ln(4\theta)/10.75`$. In particular no fixed $`K`$ works for all budgets $`\theta/L`$. Conversely $`K\ge 2+\log_3\ln(4\theta)`$ with $`4\theta\ge160`$ masses reach the optimal order, that is $`1-eC_K(4\theta)\le160/(4\theta)`$.

In numbers, Corollary A excludes $`K=1`$ for $`\theta\ge11{,}658`$, $`K=2`$ for $`\theta\ge2.6\cdot10^{13}`$ and $`K=3`$ for $`\theta\ge2.7\cdot10^{41}`$. These budgets are very far from $`\theta=1`$. The constants are not sharp. At $`\theta=1`$ the proposers' note already excludes $`K=1`$, and Corollary A adds nothing there.

The corollary says that the limit is strictly below 1. For fixed $`K\ge2`$ this limit still tends to 1 as $`\theta\to\infty`$, because $`C_K`$ and $`C`$ both tend to $`1/e`$. What fails is equality at each large $`\theta`$.

**Known results from public issue #15916 (Soga).** For a maximizer $`a`$ of $`J`$ on $`\{|a|\le m\}`$ put $`S(a)=\sum_n(1-2k_n)\psi_n(-1)^2`$. That submission proves the following. We cite it and claim none of it.

1. If $`S(a)\gt 0`$, then $`a`$ has finite support.
2. $`C`$ is locally Lipschitz, and at every $`m`$ where $`C'(m)\gt 0`$ exists every maximizer has finite support.
3. If $`S(a)=0`$ for a maximizer at $`m=4`$, then $`C(4D)\ge De^{1-D}C(4)`$ for all $`D\gt 0`$.

**Corollary B (Theorem A together with item 2).** Let $`K_{\min}(\theta)\in\{1,2,\dots,\infty\}`$ be the least $`K`$ with $`\lim_LB_{L,K}(\theta)/B_L(\theta)=1`$. Then $`K_{\min}(\theta)\ge1+\log_3(\ln(4\theta)/10.75)`$ for $`\theta\gt 1/4`$, so $`K_{\min}(\theta)\to\infty`$ as $`\theta\to\infty`$. For every $`\theta_0\gt 0`$ the set of $`\theta\gt \theta_0`$ with $`K_{\min}(\theta)\lt \infty`$ has positive Lebesgue measure.

**Theorem C (finite support at a fixed budget).** Let $`m\gt 0`$ and let $`a`$ be a maximizer of $`J`$ on $`\{|a|\le m\}`$. If $`H_a`$ has at most two negative eigenvalues, then $`a`$ has finite support.

Always $`S(a)\ge0`$ at a maximizer. Indeed for $`s\lt 1`$ the image of $`sa`$ under $`x\mapsto x/s`$ is admissible and has the value $`\sum_ns\,\psi_n(0)^2e^{-2k_ns}`$, whose derivative at $`s=1`$ is $`S(a)`$. So there are two cases. For $`S(a)\gt 0`$ the conclusion is known from item 1. New here is the case $`S(a)=0`$, which item 1 leaves out. Section 6 proves both cases, so Theorem C does not depend on #15916.

**Corollary C.** Fix $`\theta\gt 0`$, for example $`\theta=1`$, and put $`m=4\theta`$.

(i) If some maximizer at $`m`$ has at most two negative eigenvalues, then a fixed $`K`$ gives $`\lim_LB_{L,K}(\theta)/B_L(\theta)=1`$. This part uses only Lemma 0 and Theorem C.

(ii) Given item 1 of #15916 in full, which also covers infinitely many negative eigenvalues: if no fixed $`K`$ works, then every maximizer $`a`$ has $`S(a)=0`$ and at least three (possibly infinitely many) negative eigenvalues.

We do not know the number of negative eigenvalues of a maximizer at $`\theta=1`$. So Corollary C does not answer the question.

**What stays open.** The question itself, which is the case $`\theta=1`$. Our own results leave the scenario in which every maximizer has at least three bound states. Given #15916, every maximizer must in addition have $`S=0`$. Theorem A does not decide any single budget with $`\theta`$ of order one. By items 1 and 3 a positive answer would follow from one inequality at a smaller budget, for example $`C(3)\le0.2425`$ (section 7). That inequality is open.

## 1. Proof of Lemma 0

The proof follows section 2 of the proposers' note. We write it out for general $`\theta`$, because this lemma is the only link between the continuum results and the chain. Put $`h=1/L`$ and let $`h\theta\le1/2`$, so every $`d_j\le1/2`$. After multiplication by $`(-1)^j`$ the modes above the band are the negative spectrum of $`A_h=h^{-2}M^{-1}(D-4\,\mathrm{diag}(d_j))`$ in the inner product weighted by $`M=\mathrm{diag}(1-d_j)`$. Here $`D`$ is the matrix with 2 on the diagonal and $`-1`$ next to it. The trapped fraction $`F_L(d)`$ is the sum of $`u_n(-L)^2`$ over these modes, normalized in this inner product. Put $`\mu_h=\sum_j(4d_j/h)\delta_{hj}`$. This is a measure on $`[0,\infty)`$ with $`|\mu_h|\le4\theta=m`$. Put $`s_0=7\theta+1`$.

*(a) Lower bound of the spectrum.* On the lattice $`\|u\|_\infty^2\le\|u\|_2\|\nabla u\|_2`$. So $`\|\nabla u\|^2-4\sum d_j|u_j|^2\ge\|\nabla u\|^2-4\theta h\|u\|\|\nabla u\|\ge-4\theta^2h^2\|u\|^2`$. Since $`M\ge1/2`$, we get $`A_h\ge-8\theta^2`$. In the same way $`H_a\ge-m^2/4=-4\theta^2`$ for $`|a|\le m`$. Both bounds are above $`-s_0^2`$.

*(b) The resolvent at the source as a series.* Let $`s\ge s_0`$ and $`R_h(s)=h^{-1}\langle e_{-L},(A_h+s^2)^{-1}e_{-L}\rangle_M`$. We have

```math
A_h+s^2=M^{-1}\bigl(h^{-2}D+s^2-(4+h^2s^2)h^{-2}\mathrm{diag}(d_j)\bigr),
```

and $`M=1`$ at the site $`-L`$. So $`R_h(s)`$ is $`h^{-1}`$ times the diagonal entry at $`-L`$ of the inverse of the bracket. The free inverse $`(h^{-2}D+s^2)^{-1}`$ has the entries $`h\,g_{h,s}(h(i-j))`$. Indeed the decaying solutions are $`e^{-\kappa|i|}`$ with $`2\sinh(\kappa/2)=hs`$, and $`\sinh\kappa=hs\sqrt{1+h^2s^2/4}`$. This gives

```math
g_{h,s}(x)=\frac{\exp(-2\,\mathrm{arsinh}(hs/2)|x|/h)}{2s\sqrt{1+h^2s^2/4}}\le\frac1{2s}.
```

Let $`v_i`$ be $`h^{-1}`$ times the entry $`(i,-L)`$ of the inverse of the bracket. Then $`v`$ is bounded and

```math
v_i=g_{h,s}(hi+1)+(1+h^2s^2/4)\int g_{h,s}(hi-y)\,v(y)\,d\mu_h(y).
```

The integral operator has norm at most $`q_h=(1+h^2s^2/4)\,2\theta/s`$ on bounded functions. Since $`s\gt 7\theta`$, $`q_h\lt 1/2`$ for small $`h`$. So $`v`$ is the only bounded solution, and iteration gives $`R_h(s)=\sum_{n\ge0}T_{h,n}`$ with $`|T_{h,n}|\le q_h^n/(2s)`$ and

```math
T_{h,n}=(1+h^2s^2/4)^n\int g_{h,s}(-1-x_1)g_{h,s}(x_1-x_2)\cdots g_{h,s}(x_n+1)\,d\mu_h(x_1)\cdots d\mu_h(x_n).
```

For $`H_a`$ the same argument gives $`R_a(s)=(H_a+s^2)^{-1}(-1,-1)=\sum_nT_n`$ with $`g_s(x)=e^{-s|x|}/(2s)`$, the measure $`a`$ and no factor in front.

*(c) Convergence of the resolvents.* Let $`h\to0`$ and $`\mu_h\to a`$ vaguely. Then $`R_h(s)\to R_a(s)`$ for every $`s\ge s_0`$. By the geometric bound it suffices that $`T_{h,n}\to T_n`$ for each $`n`$. The functions $`g_{h,s}`$ converge to $`g_s`$ uniformly on $`\mathbb R`$. So we may replace $`g_{h,s}`$ by $`g_s`$ with an error that tends to 0, because the masses are bounded. The integrand is now one fixed continuous function. The path $`-1,x_1,\dots,x_n,-1`$ has length at least $`2x_i`$ for each $`i`$. So the integrand is at most $`(2s)^{-n-1}e^{-2s\max x_i}`$, and it vanishes at infinity on $`[0,\infty)^n`$. The product measures $`\mu_h^{\otimes n}`$ are bounded and converge vaguely to $`a^{\otimes n}`$. So the integrals converge.

*(d) From resolvents to the projection.* Let $`\nu_h`$ be the spectral measure of $`A_h`$ for $`h^{-1/2}e_{-L}`$ and put $`d\rho_h=(\lambda+s_0^2)^{-1}d\nu_h`$. Its total mass is $`R_h(s_0)`$, which is bounded. Let $`\rho`$ be the corresponding measure for $`H_a`$ and $`\delta_{-1}\in H^{-1}`$. All these measures live on $`X=[-8\theta^2,\infty]`$, a compact interval with the point $`\infty`$ added, and give no mass to $`\infty`$. By (c)

```math
\int\frac{\lambda+s_0^2}{\lambda+s^2}\,d\rho_h\to\int\frac{\lambda+s_0^2}{\lambda+s^2}\,d\rho\qquad(s\ge s_0).
```

The function under the integral equals $`1-(s^2-s_0^2)/(\lambda+s^2)`$. By partial fractions the product of two such functions with different $`s`$ is a linear combination of such functions and constants, and constants are the case $`s=s_0`$. These functions are continuous on $`X`$ and separate its points. By the Stone–Weierstrass theorem their span is dense in $`C(X)`$, so $`\rho_h\to\rho`$ weakly on $`X`$. Now

```math
L\,F_L(d)=\int\phi\,d\rho_h,\qquad J(a)=\int\phi\,d\rho,\qquad\phi(\lambda)=(\lambda+s_0^2)\mathbf 1_{\lambda\lt 0}.
```

The function $`\phi`$ is bounded on $`X`$ and continuous except at $`\lambda=0`$. The point $`0`$ is not an eigenvalue of $`H_a`$. Indeed a square integrable solution of $`u''=0`$ on $`x\lt 0`$ vanishes there, so $`u(0)=u'(0-)=0`$, and the integral equation $`u(x)=-\int_{[0,x)}(x-y)u(y)da(y)`$ forces $`u=0`$ by Gronwall's lemma. So $`\rho(\{0\})=0`$, and weak convergence gives $`L\,F_L(d)\to J(a)`$ whenever $`\mu_h\to a`$ vaguely. Steps (c) and (d) with measures $`a_i\to a`$ in place of $`\mu_h`$ show that $`J`$ is vaguely continuous on $`\{|a|\le m\}`$.

*(e) Maxima.* The set $`\{|a|\le m\}`$ is vaguely compact, and the subset with at most $`K`$ support points is closed. So the maxima $`C(m)`$ and $`C_K(m)`$ exist.

*(f) Upper bounds.* Choose designs $`d^{(L)}`$ with $`L\,F_L(d^{(L)})\ge L\,B_{L,K}(\theta)-1/L`$. Every sequence $`L\to\infty`$ has a subsequence along which $`\mu_h`$ converges vaguely to some $`a`$ with $`|a|\le m`$ and at most $`K`$ support points. By (d) the limit of $`L\,F_L`$ is $`J(a)\le C_K(m)`$. So $`\limsup L\,B_{L,K}(\theta)\le C_K(m)`$. The same argument without $`K`$ gives $`\limsup L\,B_L(\theta)\le C(m)`$.

*(g) Lower bounds.* Let $`a=\sum_{i\le n}a_i\delta_{t_i}`$ with $`|a|\le m`$. Put the deficit $`a_ih/4`$ at the site $`\lfloor t_i/h\rfloor`$ and add deficits that fall on the same site. The total is at most $`\theta/L`$, at most $`n`$ sites are used, and $`\mu_h\to a`$. By (d) $`\liminf L\,B_{L,n}(\theta)\ge J(a)`$. A maximizer for $`C_K(m)`$ has this form with $`n\le K`$, so $`L\,B_{L,K}(\theta)\to C_K(m)`$. Finite atomic measures are vaguely dense in $`\{|a|\le m\}`$ and $`J`$ is continuous, so $`\sup_KC_K(m)=C(m)`$ and $`\liminf L\,B_L(\theta)\ge C(m)`$. This proves Lemma 0. $`\square`$

## 2. An identity for the deficit

Let $`b(x)=e^{x/2}`$ for $`x\lt 0`$ and $`b(x)=0`$ for $`x\gt 0`$. Then $`\|b\|=1`$. Let $`P`$ be the projection on the negative subspace of $`H_a`$. For $`x\lt 0`$ we have $`\psi_n(x)=\psi_n(0)e^{k_nx}`$. Put $`A_n=\psi_n(0)^2`$. Then

```math
\langle b,\psi_n\rangle=\frac{\psi_n(0)}{k_n+1/2},\quad p_n:=\langle b,\psi_n\rangle^2=\frac{A_n}{(k_n+1/2)^2},\quad \sum_np_n=\|Pb\|^2\le1.
```

Put $`g(k)=1-(k+\tfrac12)^2e^{1-2k}`$. Then $`e\,\psi_n(-1)^2=eA_ne^{-2k_n}=p_n(1-g(k_n))`$. So $`\varepsilon:=1-eJ(a)`$ satisfies

```math
\varepsilon=\|b-Pb\|^2+\sum_np_n\,g(k_n).\tag{2.1}
```

**Lemma 1.** (i) $`g\ge0`$. (ii) $`g(k)\ge1/6`$ for $`k\ge1`$. (iii) $`(k^2-\frac14)^2\le6\,g(k)`$ for $`0\lt k\le1`$.

*Proof.* Put $`s=k-1/2`$. Then $`g=1-e^{2(\ln(1+s)-s)}`$, and $`\ln(1+s)\le s`$ gives (i). The function $`\ln(1+s)-s`$ decreases for $`s\gt 0`$, so $`g(k)\ge g(1)=1-\frac94e^{-1}\gt 0.172\gt 1/6`$ for $`k\ge1`$. For (iii) note $`(k^2-\frac14)^2=s^2(1+s)^2`$. If $`-1/2\lt s\le0`$, then $`\ln(1+s)-s\le-s^2/2`$. So $`g\ge1-e^{-s^2}\ge s^2(1-s^2/2)\ge\frac78s^2`$, while the left side is at most $`s^2\le6\cdot\frac78s^2`$. If $`0\le s\le1/2`$, then $`\ln(1+s)-s\le-s^2/2+s^3/3\le-s^2/3`$. So $`g\ge1-e^{-2s^2/3}\ge\frac23s^2(1-\frac{s^2}3)\ge\frac{11}{18}s^2`$. The left side is at most $`\frac94s^2\le6\cdot\frac{11}{18}s^2`$. $`\square`$

## 3. Lower bound for the deficit

Let $`|a|\le m`$ with $`m\ge1`$. Let $`\varepsilon=1-eJ(a)`$ and

```math
\eta=\sqrt{6\varepsilon},\qquad u=\sum_{k_n\le1}\langle b,\psi_n\rangle\psi_n,\qquad w=-H_au=\sum_{k_n\le1}k_n^2\langle b,\psi_n\rangle\psi_n,\qquad z=w-u/4 .
```

By (2.1) and Lemma 1,

```math
\|b-u\|^2=\|b-Pb\|^2+\sum_{k_n\gt 1}p_n\le6\varepsilon=\eta^2,\qquad \|z\|^2=\sum_{k_n\le1}p_n(k_n^2-\tfrac14)^2\le6\varepsilon=\eta^2.
```

The function $`u\in H^1(\mathbb R)`$ is continuous and solves, in the sense of distributions,

```math
u''=-a\,u+\tfrac14u+z.\tag{3.1}
```

On $`x\gt 0`$ we have $`b=0`$, so $`\int_0^\infty u^2\le\eta^2`$.

**Lemma 2 (values at 0).** $`|u(0)-1|\le1.8\,\eta`$ and $`|u'(0-)-\frac12|\le2.01\,\eta`$.

*Proof.* On $`x\lt 0`$ the function $`y=u-b`$ satisfies $`y''=y/4+z`$. So $`\|y\|\le\eta`$ and $`\|y''\|\le\frac54\eta`$ in $`L^2(-\infty,0)`$. For $`f\in H^2(0,\infty)`$ expansion of $`\int_0^\infty(f+f'+f'')^2\ge0`$ gives $`\|f'\|^2\le\|f\|^2+\|f''\|^2`$. By reflection $`\|y'\|^2\le(1+\frac{25}{16})\eta^2`$, so $`\|y'\|\le1.601\,\eta`$. Then $`y(0)^2\le2\|y\|\|y'\|\le3.202\,\eta^2`$ and $`y'(0-)^2\le2\|y'\|\|y''\|\le4.0025\,\eta^2`$. $`\square`$

**Lemma 3 (slopes).** Let $`x\ge0`$ and let $`M\ge0`$ be such that $`|u|\le M`$ holds $`a`$-almost everywhere on $`(x,x+1]`$. Then $`|u'(x+)|\le mM+4.72\,\eta`$.

*Proof.* Let $`\varphi(s)=6s(1-s)`$ on $`[0,1]`$. Then $`\int\varphi=1`$ and $`\int\varphi'^2=12`$. For $`y\in(x,x+1)`$ formula (3.1) gives $`u'(x+)=u'(y+)+\int_{(x,y]}u\,da-\int_x^y(\frac u4+z)`$. The last integral is at most $`\frac54\eta`$ in absolute value by Cauchy–Schwarz. The middle one is at most $`mM`$. Multiply by $`\varphi(y-x)`$ and integrate over $`y`$. Since $`\varphi`$ vanishes at both ends, $`|\int\varphi(y-x)u'(y)dy|=|\int\varphi'(y-x)u(y)dy|\le\sqrt{12}\,\eta\le3.465\,\eta`$. The sum is at most $`mM+4.715\,\eta`$. $`\square`$

**Lemma 4 (gap lemma).** Let $`0\le\alpha\lt \beta\le\infty`$ with $`a((\alpha,\beta))=0`$. Let $`M=\sup_{y\ge\beta}|u(y)|`$, with $`M=0`$ if $`\beta=\infty`$. Then

```math
|u(\alpha)|^3\le M^3+3mM\eta^2+14.2\,\eta^3.
```

*Proof.* Let $`h=|u(\alpha)|`$ and suppose $`h\gt M`$. Put $`\Lambda=mM+4.72\eta`$. For $`x\in[\alpha,\beta)`$ all mass in $`(x,x+1]`$ lies in $`[\beta,\infty)`$, so $`|u'(x+)|\le\Lambda`$ by Lemma 3. If $`\Lambda=0`$, then $`u`$ is constant on $`(\alpha,\beta)`$ and equals $`h`$. This contradicts $`|u(\beta)|\le M`$, or $`u\in L^2`$ if $`\beta=\infty`$. Let $`\Lambda\gt 0`$. Then $`|u(x)|\ge h-\Lambda(x-\alpha)`$ on $`[\alpha,\beta)`$. If $`\beta-\alpha\lt (h-M)/\Lambda`$, then $`|u(\beta)|\gt M`$, which is impossible. So the interval has length at least $`(h-M)/\Lambda`$ and

```math
\eta^2\ge\int_0^{(h-M)/\Lambda}(h-\Lambda s)^2ds=\frac{h^3-M^3}{3\Lambda}.
```

Finally $`3\Lambda\eta^2=3mM\eta^2+14.16\,\eta^3`$. $`\square`$

**Lemma 5 (global cap).** $`N:=\sup_{x\ge0}|u(x)|\le(\sqrt{3m}+2.43)\,\eta\le4.17\sqrt m\,\eta`$.

*Proof.* $`N`$ is attained at some $`x_0`$, because $`u\to0`$ at infinity. By Lemma 3 with $`M=N`$ all slopes on $`x\ge x_0`$ are at most $`\Lambda=mN+4.72\eta`$. So $`|u|\ge N-\Lambda(x-x_0)`$ on a length $`N/\Lambda`$, and $`N^3\le3\Lambda\eta^2\le3mN\eta^2+14.2\eta^3`$. If $`\eta=0`$ then $`N=0`$. Otherwise put $`N=n\eta`$, $`p=\sqrt{3m}`$, $`q=2.43`$. Then $`n^3\le3mn+14.2`$. For $`n\geq p+q`$ the function $`n^3-3mn`$ is increasing and at $`n=p+q`$ it equals $`2p^2q+3pq^2+q^3\gt q^3\gt 14.2`$. So $`n\lt p+q`$. Since $`m\ge1`$, $`p+q\le(\sqrt3+2.43)\sqrt m\le4.17\sqrt m`$. $`\square`$

**Lower bound without a limit on K.** By Lemmas 2 and 5, $`1-1.8\eta\le|u(0)|\le N\le4.17\sqrt m\,\eta`$. So $`1\le5.97\sqrt m\,\eta`$ and $`\varepsilon=\eta^2/6\ge1/(6\cdot5.97^2m)\ge1/(214\,m)`$.

**Lower bound for K support points.** Let $`a`$ have support points $`t_1\lt \dots\lt t_{K'}`$ with $`1\le K'\le K`$. (If $`a=0`$ then $`\varepsilon=1`$ and the claim holds.) Adding points of zero mass to the right of $`t_{K'}`$ we may take $`K'=K`$. The argument below uses only that $`a`$ has no mass in the open gaps. Suppose first $`\eta\lt 0.15`$. Put $`G_i=\sup_{y\ge t_i}|u(y)|`$ and $`e_j=(1-3^{-j})/2`$. So $`e_0=0`$ and $`e_{j+1}=(1+e_j)/3`$.

*Step 1. $`G_1\ge1-1.8\eta`$.* If $`t_1=0`$ this is Lemma 2. Let $`t_1\gt 0`$. On $`(0,t_1)`$ there is no mass, so for $`0\lt x\le\min(1,t_1)`$ Lemma 2 and Cauchy–Schwarz give $`u'(x)\ge\frac12-2.01\eta-\frac54\eta\gt 0`$. So $`u`$ increases there from $`u(0)\ge1-1.8\eta`$. If $`t_1\le1`$, then $`G_1\ge u(t_1)\ge1-1.8\eta`$. If $`t_1\gt 1`$, then $`\int_0^1u^2\ge(1-0.27)^2\gt 0.15^2\gt \eta^2`$, which is impossible.

*Step 2. Recursion.* Put $`x_j=G_{K-j}/\eta`$ for $`0\le j\le K-1`$. ($`\eta=0`$ is impossible, since then $`u=0`$ on $`x\gt 0`$ and $`u(0)=1`$.) Apply Lemma 4 to each $`\alpha\in[t_i,t_{i+1})`$ with $`\beta=t_{i+1}`$, where $`t_{K+1}=\infty`$. This gives

```math
x_0^3\le14.2,\qquad x_{j+1}^3\le x_j^3+3m\,x_j+14.2 .
```

Let $`Y_j=\max(x_j,2.43)`$. Then $`Y_0=2.43`$ because $`2.43^3\gt 14.2`$. By Lemma 5, $`Y_j\le4.17\sqrt m`$. So $`x_j^3\le17.4\,m\,Y_j`$. Also $`14.2\le5.85\,Y_j\le5.85\,mY_j`$. Hence $`x_{j+1}^3\le26.3\,m\,Y_j`$. The number $`(26.3\,mY_j)^{1/3}\ge(26.3\cdot2.43)^{1/3}\gt 2.43`$, so $`Y_{j+1}\le(26.3\,m\,Y_j)^{1/3}`$. By induction

```math
Y_j\le(26.3\,m)^{e_j}\,2.43^{3^{-j}}\le5.13\,m^{e_j},
```

since $`26.3^{(1-t)/2}2.43^t\le\max(\sqrt{26.3},2.43)\le5.13`$ for $`t=3^{-j}\in(0,1]`$.

*Step 3.* With $`j=K-1`$ we get $`1-1.8\eta\le5.13\,m^{e_{K-1}}\eta`$. So $`\eta\ge1/(6.93\,m^{e_{K-1}})`$. If $`\eta\ge0.15`$ this holds too, because $`1/6.93\lt 0.145`$. Since $`2e_{K-1}=\gamma_K`$,

```math
\varepsilon=\eta^2/6\ge\frac{m^{-\gamma_K}}{6\cdot6.93^2}\ge\frac{m^{-\gamma_K}}{289}.
```

This proves the lower bounds in Theorem A. $`\square`$

## 4. Upper bound for the deficit: explicit designs

**Lemma 6.** Let $`1=h_1\ge h_2\ge\dots\ge h_K\gt 0`$ and $`\ell_1,\dots,\ell_{K-1}\in(0,1]`$. There is a design with $`K`$ atoms, the first one at $`0`$, with

```math
|a|\le1+\frac{13}3\sum_{i\lt K}\frac{h_i}{h_{i+1}\ell_i},\qquad1-eJ(a)\le\frac23\sum_{i\lt K}h_i^2\ell_i+h_K^2 .
```

*Proof.* Put $`t_1=0`$ and $`t_{i+1}=t_i+\ell_i`$. Let $`u=e^{x/2}`$ for $`x\le0`$. On $`[t_i,t_{i+1}]`$ let $`(-1)^{i-1}u`$ be the solution of $`v''=v/4`$ with $`v(t_i)=h_i`$ and $`v(t_{i+1})=-h_{i+1}`$. For $`x\ge t_K`$ let $`u=(-1)^{K-1}h_Ke^{-(x-t_K)/2}`$. On the $`i`$-th interval, with $`\xi=x-t_i`$ and $`\ell=\ell_i`$,

```math
v=\frac{h_i\sinh((\ell-\xi)/2)-h_{i+1}\sinh(\xi/2)}{\sinh(\ell/2)}.
```

This decreases. The absolute slopes at the left and the right end are

```math
\sigma_i=\frac{h_i\cosh(\ell/2)+h_{i+1}}{2\sinh(\ell/2)},\qquad\pi_i=\frac{h_i+h_{i+1}\cosh(\ell/2)}{2\sinh(\ell/2)} .
```

Both are at most $`(h_i+h_{i+1})\frac12\coth(\ell/2)\le(h_i+h_{i+1})(\frac1\ell+\frac\ell{12})\le\frac{13}{12}\frac{h_i+h_{i+1}}\ell\le\frac{13}6\frac{h_i}\ell`$. We used $`\coth y\le1/y+y/3`$. The function $`u`$ is an eigenfunction of $`H_a`$ at $`-1/4`$ for $`a=\sum a_i\delta_{t_i}`$ with $`a_i=-(u'(t_i+)-u'(t_i-))/u(t_i)`$. This gives $`a_1=\frac12+\sigma_1`$, $`a_i=(\pi_{i-1}+\sigma_i)/h_i`$ for $`1\lt i\lt K`$, and $`a_K=\pi_{K-1}/h_K+\frac12`$. (For $`K=1`$ it gives $`a_1=1`$.) All are positive. Since $`1/h_i+1/h_{i+1}\le2/h_{i+1}`$, the mass bound follows. By convexity of $`\sinh`$ on $`[0,\infty)`$, $`\sinh((\ell-\xi)/2)\le(1-\xi/\ell)\sinh(\ell/2)`$. So $`v^2\le h_i^2(1-\xi/\ell)^2+h_{i+1}^2(\xi/\ell)^2`$ and the integral over the interval is at most $`(h_i^2+h_{i+1}^2)\ell/3\le\frac23h_i^2\ell`$. The last piece has $`\int u^2=h_K^2`$. Let $`I=\int_0^\infty u^2`$. The normalized function has $`\psi(-1)^2=e^{-1}/(1+I)`$, and the other states contribute nonnegative terms. So $`1-eJ(a)\le I/(1+I)\le I`$. $`\square`$

**Choice of the heights.** Let $`m\ge160`$ and $`m'=\frac3{13}(m-1)`$. Let $`K_0`$ be the least integer with $`3^{K_0-1}\ge\ln m`$, and let $`K\le K_0`$. We count heights from the end, $`H_j=h_{K-j}`$. For $`0\le j\le K-2`$ put $`n=K-1-j`$ and

```math
H_0=\sqrt D,\qquad H_{j+1}^3=D\,m'\,4^{-n}H_j,\qquad \text{length of the interval between }H_{j+1}\text{ and }H_j:\ \ell=\frac{D\,2^{-n}}{H_{j+1}^2}.
```

Solving the recursion gives $`H_{K-1}=D^{1/2}m'^{\,e_{K-1}}\prod_{n=1}^{K-1}4^{-n3^{-n}}`$. We fix $`D`$ by $`H_{K-1}=1`$. Since $`\sum_{n\ge1}n3^{-n}=3/4`$,

```math
D\le4^{3/2}m'^{-\gamma_K}=8\,m'^{-\gamma_K}.
```

*Admissibility.* We claim $`H_j^2\le Dm'4^{-n}`$ with $`n=K-1-j`$. For $`j=0`$ this says $`4^{K-1}\le m'`$. It holds because $`K-1\le K_0-1\lt 1+\log_3\ln m`$, so $`4^{K-1}\lt 4(\ln m)^{\log_34}`$, and this is at most $`\frac3{13}(m-1)`$ for $`m\ge160`$. (At $`m=160`$ the two sides are below $`31.1`$ and above $`36.6`$. The derivative of the left side is $`4\log_34\,(\ln m)^{\log_34-1}/m`$. It decreases for $`m\geq160`$ and is below $`0.05`$, and the right side has slope $`3/13`$.) If the claim holds for $`j`$, then $`H_{j+1}^3=Dm'4^{-n}H_j\le(Dm'4^{-n})^{3/2}`$. So $`H_{j+1}^2\le Dm'4^{-n}\le Dm'4^{-(n-1)}`$, which is the claim for $`j+1`$. The claim for $`j`$ also gives $`H_{j+1}^3\ge H_j^3`$. So the heights are ordered as Lemma 6 needs, and $`H_{j+1}\ge\sqrt D`$ gives $`\ell\le2^{-n}\le1/2`$.

*Mass and deficit.* We have $`\frac{H_{j+1}}{H_j\ell}=\frac{H_{j+1}^3}{H_jD2^{-n}}=m'2^{-n}`$. So the mass is at most $`1+\frac{13}3m'\sum_n2^{-n}\le1+\frac{13}3m'=m`$. Also $`H_{j+1}^2\ell=D2^{-n}`$, so

```math
1-eJ\le\tfrac23D+D=\tfrac53D\le\tfrac{40}3m'^{-\gamma_K}\le\tfrac{40}3\cdot4.361\,m^{-\gamma_K}\le58.2\,m^{-\gamma_K}.
```

We used $`m/m'=\frac{13}3\cdot\frac m{m-1}\le\frac{13}{3}\cdot\frac{160}{159}\lt 4.361`$ and $`0\le\gamma_K\lt 1`$.

*Conclusion.* For $`m\ge160`$ and $`K\le K_0`$ the deficit is at most $`58.2\,m^{-\gamma_K}`$. For $`K\gt K_0`$ use the design for $`K_0`$. Since $`m^{3^{1-K_0}}\le e`$, its deficit is at most $`58.2\,m^{-1}m^{3^{1-K_0}}\le58.2\,e\,m^{-1}\le160\,m^{-1}\le160\,m^{-\gamma_K}`$. For $`1\le m\le160`$ the deficit is at most $`1\le160/m\le160\,m^{-\gamma_K}`$. The bound $`1-eC(m)\le160/m`$ follows because $`C\ge C_K`$ and $`\gamma_K\to1`$. This proves Theorem A. $`\square`$

**Proof of Corollary A.** By Lemma 0 the limit equals $`C_K(m)/C(m)`$. If it is 1, then $`m^{-\gamma_K}/289\le1-eC_K(m)=1-eC(m)\le160/m`$. So $`m^{3^{1-K}}\le46240`$ and $`3^{1-K}\ln m\le\ln46240\lt 10.75`$. For fixed $`K`$ this fails when $`m`$ is large. The converse statement is the case $`K\ge K_0`$ above, because $`2+\log_3\ln m\ge K_0`$. $`\square`$

*Remark (strict gains).* The same comparison gives $`C_K(m)\lt C_{K+1}(m)`$ as soon as $`m^{2\cdot3^{-K}}\gt 46240`$.

## 5. Proof of Corollary B

The lower bound for $`K_{\min}`$ is Corollary A. For the second statement we use item 2 from #15916. $`C`$ is locally Lipschitz, hence absolutely continuous on bounded intervals away from 0. By Theorem A, $`C(m)\lt 1/e`$ for all $`m\ge1`$ and $`C(m)\to1/e`$. Since $`C`$ does not decrease, it is not constant on any half-line $`[m_0,\infty)`$. So $`C'(m)\gt 0`$ on a set of positive measure in $`[m_0,\infty)`$. At such $`m`$ a maximizer $`a`$ has finite support by item 2. Then $`C_K(m)=C(m)`$ for $`K=|\mathrm{supp}\,a|`$, and the limit is 1 for this $`K`$ by Lemma 0. $`\square`$

## 6. Proof of Theorem C

Let $`a`$ be a maximizer of $`J`$ on $`\{|a|\le m\}`$, and let $`H_a`$ have finitely many negative eigenvalues $`z_n=-k_n^2`$, $`1\le n\le N`$. ($`N=0`$ is impossible because $`C(m)\gt 0`$.) Steps 1 and 1b hold for every finite $`N`$. From Step 2 on we assume $`S(a)=0`$, and Step 5 needs $`N\le2`$. The eigenvalues are simple, because an eigenfunction is fixed by its value on $`x\lt 0`$. Let $`z=-k^2`$ with $`\mathrm{Re}\,k\gt 0`$, and let $`q_z=(H_a-z)^{-1}\delta_{-1}`$. Near $`z_n`$ the function $`q_z(x)`$ has a simple pole with residue $`-\psi_n(-1)\psi_n(x)`$. Fix small disjoint circles around the $`z_n`$, inside $`\mathbb C\setminus[0,\infty)`$. For $`x\ge0`$ and $`j\ge0`$ put

```math
E_j=-\sum_n\mathrm{Res}_{z_n}z^jq_z(x)^2,\quad D_j=-\sum_n\mathrm{Res}_{z_n}z^jq_z(x)q_z'(x),\quad C_j=-\sum_n\mathrm{Res}_{z_n}z^jq_z'(x)^2,\quad G=E_0 .
```

All are real. $`E_j`$ is continuous. $`D_j`$ and $`C_j`$ have one-sided limits, and we use right limits unless we say otherwise. On $`(0,\infty)`$ we have $`dq'=-zq\,dx-q\,da`$, hence

```math
E_j'=2D_j,\qquad dD_j=(C_j-E_{j+1})dx-E_j\,da,\qquad dC_j=-2D_{j+1}dx-2\bar D_j\,da,\tag{6.1}
```

where $`\bar D_j`$ is the mean of the left and right limits.

**Step 1. $`G\le\lambda`$ on $`[0,\infty)`$ and $`G=\lambda`$ on $`\mathrm{supp}\,a`$, with $`\lambda=S(a)/|a|`$.** Let $`\eta`$ be a finite signed measure with $`a+t\eta\ge0`$ and $`|a+t\eta|\le m`$ for small $`t\ge0`$. Let $`J_\Gamma(t)`$ be the part of $`J(a+t\eta)`$ that comes from eigenvalues inside the circles. It is differentiable, because $`\eta`$ is a bounded operator from $`H^1`$ to $`H^{-1}`$. Other negative eigenvalues contribute nonnegative terms, so $`J(a+t\eta)\ge J_\Gamma(t)`$ and $`J(a)=J_\Gamma(0)`$. Maximality gives $`J_\Gamma'(0)\le0`$. The derivative of the resolvent in direction $`\eta`$ is $`(H_a-z)^{-1}\eta(H_a-z)^{-1}`$, so $`J_\Gamma'(0)=\int G\,d\eta`$.

Put $`\lambda=|a|^{-1}\int G\,da`$. The choice $`\eta=\delta_x-a/|a|`$ gives $`G(x)\le\lambda`$ for every $`x\ge0`$. Integration against $`a`$ gives equality $`a`$-almost everywhere, and by continuity $`G=\lambda`$ on $`\mathrm{supp}\,a`$.

It remains to show $`\lambda|a|=S(a)`$. For $`c,s`$ near 1 let $`a_{c,s}`$ be $`c`$ times the image of $`a`$ under $`x\mapsto sx`$. The substitution $`\psi(x)=s^{-1/2}\varphi(x/s)`$ shows that $`H_{a_{c,s}}`$ is unitarily equivalent to $`s^{-2}H_{csa}`$. Let $`k_n(\tau)`$ and $`A_n(\tau)=\psi_n(0)^2`$ belong to $`H_{\tau a}`$. They are analytic near $`\tau=1`$. The part of $`J(a_{c,s})`$ from the $`N`$ continued eigenvalues is

```math
J_\Gamma(c,s)=\sum_ns^{-1}A_n(cs)\,e^{-2k_n(cs)/s}.
```

So at $`(1,1)`$ we get $`\partial_sJ_\Gamma=\partial_cJ_\Gamma-\sum_n(1-2k_n)A_ne^{-2k_n}=\partial_cJ_\Gamma-S(a)`$. The measures $`a_{1,s}`$ are admissible for $`s`$ on both sides of 1, so $`\partial_sJ_\Gamma=0`$. Also $`\partial_cJ_\Gamma=\int G\,da=\lambda|a|`$. Hence $`\lambda|a|=S(a)`$, and Step 1 is proved. In particular $`G\le0`$ on $`[0,\infty)`$ and $`G=0`$ on the support if $`S(a)=0`$.

**Step 1b. The case $`S(a)\gt 0`$, for any finite $`N`$.** This case is a theorem of #15916 (section 4 there). We give a proof so that Theorem C does not depend on it. By Step 1 now $`\lambda=S(a)/|a|\gt 0`$, $`G\le\lambda`$ on $`[0,\infty)`$ and $`G=\lambda`$ on the support. Since $`q_z\in H^1`$ depends continuously on $`z`$ on the circles, $`G(x)\to0`$ as $`x\to\infty`$. So the support is bounded.

Suppose that it has an accumulation point $`x_0`$. Let $`I`$ be an open interval of length at most 1 around $`x_0`$. Then $`I`$ contains two disjoint Borel sets $`U,V`$ with $`a(U)\gt 0`$ and $`a(V)\gt 0`$. Put $`\eta=a|_U/a(U)-a|_V/a(V)`$. Then $`\eta\ne0`$ has total mass 0, and $`a+t\eta\ge0`$ has mass $`|a|`$ for small $`|t|`$. The Neumann series of the resolvent gives, with $`R_z`$ the resolvent kernel,

```math
J(a+t\eta)\ge J_\Gamma(t)=J(a)+t\int G\,d\eta+t^2Q+O(t^3),\quad Q=-\sum_n\mathrm{Res}_{z_n}\iint q_z(x)R_z(x,y)q_z(y)\,d\eta(x)d\eta(y).
```

The linear term is $`\lambda\,\eta(I)=0`$. Let $`F(x)=\eta((-\infty,x])`$. It is bounded, vanishes outside $`\bar I`$, and is not zero almost everywhere. We claim that

```math
Q\ge\int_IG F^2dx-C|I|\int_IF^2dx\tag{6.2}
```

with $`C`$ independent of $`I`$. For $`z`$ on the circles $`R_z(x,y)=y_1(\min(x,y))\,y_2(\max(x,y))`$, where $`y_1,y_2`$ solve $`-y''-ay=zy`$, are bounded on $`[x_0-1,x_0+1]`$ together with their one-sided derivatives, and satisfy $`y_1'y_2-y_1y_2'=1`$. Also $`q_z`$ is Lipschitz there. All these bounds are uniform on the circles. For a Lipschitz function $`f`$ we have $`\int f\,d\eta=-\int f'F\,dx`$. If $`f`$ is Lipschitz on both sides of a point $`x`$ that is not an atom of $`\eta`$, and jumps by $`c`$ at $`x`$, then $`\int f\,d\eta=-cF(x)-\int f'F\,dy`$. Let $`K(x,y)=q_z(x)R_z(x,y)q_z(y)`$. For each $`x`$ that is not an atom of $`a`$ the function $`y\mapsto\partial_xK(x,y)`$ is Lipschitz on both sides of $`x`$ and jumps at $`y=x`$ by $`q_z(x)^2(y_1'y_2-y_1y_2')(x)=q_z(x)^2`$. Hence

```math
\iint K\,d\eta\,d\eta=-\int F(x)\Bigl(\int\partial_xK(x,y)\,d\eta(y)\Bigr)dx=\int q_z^2F^2dx+\iint K_1(x,y)F(x)F(y)\,dx\,dy
```

with a bounded function $`K_1`$. We integrate over the circles and use $`(\int|F|)^2\le|I|\int F^2`$. This proves (6.2).

By continuity $`G\ge\lambda/2`$ on $`I\cap[0,\infty)`$ for short $`I`$, and $`F=0`$ on $`x\lt 0`$. So $`Q\ge(\lambda/2-C|I|)\int F^2dx\gt 0`$ for short $`I`$, and $`J(a+t\eta)\gt J(a)`$ for small $`t\gt 0`$. This contradicts maximality. So the support is finite if $`S(a)\gt 0`$. From now on $`S(a)=0`$ and $`N\le2`$.

**Step 2. The support is bounded.** For $`\mathrm{Re}\,k\gt 0`$ let $`f(x,k)=e^{-kx}h(x,k)`$ be the solution of $`-f''-af=-k^2f`$ with

```math
h(x,k)=1-\int_{(x,\infty)}\frac{1-e^{-2k(y-x)}}{2k}\,h(y,k)\,da(y).
```

The kernel is bounded by $`1/|k|`$ and $`a`$ is finite. So $`h\to1`$ as $`x\to\infty`$, uniformly for $`k`$ near each $`k_n`$, and $`h`$ is analytic in $`k`$. By Cauchy's formula $`\partial_kh\to0`$. For $`x\gt -1`$ we have $`q_z(x)=\phi(k)f(x,k)`$, where $`\phi`$ has a simple pole at $`k_n`$ with a real residue $`r_n\ne0`$. With $`dz=-2k\,dk`$ we get $`-2k\phi^2=-2k_nr_n^2(k-k_n)^{-2}+d_n(k-k_n)^{-1}+\dots`$ and therefore

```math
G(x)=\sum_n\Bigl(2k_nr_n^2\,\partial_k(f^2)-d_nf^2\Bigr)(x,k_n)=\sum_ne^{-2k_nx}\bigl(-4k_nr_n^2x+o(x)\bigr).
```

The smallest $`k_n`$ dominates, so $`G(x)\lt 0`$ for all large $`x`$. By Step 1 no such $`x`$ is in the support.

**Step 3. A conserved quantity.** Points of the support in $`(0,\infty)`$ are maxima of $`G`$. By (6.1) and $`E_0\,da=0`$ the function $`D_0`$ is continuous on $`(0,\infty)`$, so $`G`$ is $`C^1`$ there and $`D_0=G'/2=0`$ on the support in $`(0,\infty)`$. Hence $`\bar D_0\,da=0`$ on $`(0,\infty)`$, and (6.1) gives $`d(C_0+E_1)=0`$. To the right of the bounded support $`q_z`$ is a multiple of $`e^{-kx}`$, so $`C_0+E_1\to0`$ as $`x\to\infty`$. Thus on $`(0,\infty)`$, and for the right limits at $`0`$,

```math
C_0=-E_1,\qquad D_0'=-2E_1,\qquad G''=-4E_1.\tag{6.3}
```

**Step 4. Conditions at an accumulation point.** Suppose that $`\mathrm{supp}\,a`$ is infinite. It is compact, so there are distinct support points $`x_i\gt 0`$ that converge monotonically to some $`x_0\ge0`$ from one side. From now on limits at $`x_0`$ are taken from this side. Put $`h=|x-x_0|`$, and let $`\sigma=1`$ if the side is the right one and $`\sigma=-1`$ otherwise. We claim that at $`x_0`$

```math
E_0=E_1=0,\qquad D_0=D_1=D_2=0,\qquad C_0=0,\qquad C_1=E_2.\tag{6.4}
```

$`E_0=D_0=0`$ follows by continuity from the values at $`x_i`$ (for $`D_0`$ as a one-sided limit). By Rolle's theorem for $`D_0`$ and (6.3) there is a zero $`y_i`$ of $`E_1`$ strictly between $`x_i`$ and $`x_{i+1}`$. So $`E_1`$ has infinitely many zeros that converge to $`x_0`$ from this side, $`E_1(x_0)=0`$, and $`C_0=0`$. Consequently

(*) $`D_1`$ cannot have a constant strict sign for all small $`h\gt 0`$, because $`E_1'=2D_1`$ would make $`E_1`$ strictly monotone there.

By (*) the limit of $`D_1`$ is 0. So $`E_1=o(h)`$. The $`a`$-mass of the open interval between $`x_0`$ and $`x`$ tends to 0. With $`\kappa=C_1-E_2`$ at $`x_0`$, (6.1) gives $`D_1=\sigma\kappa h+o(h)`$. By (*) $`\kappa=0`$. So $`D_1=o(h)`$ and $`E_1=o(h^2)`$. Let $`\delta`$ be the limit of $`D_2`$. By (6.1)

```math
d(C_1-E_2)=-4D_2\,dx-2\bar D_1\,da ,
```

so $`C_1-E_2=-4\sigma\delta h+o(h)`$. One more integration gives $`D_1=-2\delta h^2+o(h^2)`$, where the term $`\int E_1\,da`$ is $`o(h^2)`$. By (*) $`\delta=0`$. This proves (6.4).

**Step 5. Contradiction.** Put $`\Pi(z)=\prod_n(z-z_n)^2`$. Let $`A,D,B`$ be the polynomials of degree less than $`2N`$ that agree with $`\Pi q^2`$, $`\Pi qq'`$, $`\Pi q'^2`$ (at $`x_0`$, with the one-sided $`q'`$) to second order at each $`z_n`$. Then $`q^2-A/\Pi`$ is analytic at each $`z_n`$, and the same holds for the other two. For a polynomial $`F`$ of degree at most $`2N-1`$ the sum of the residues of $`F/\Pi`$ is the coefficient of $`z^{2N-1}`$ in $`F`$. So the numbers $`E_0,E_1,\dots`$ control the top coefficients of $`A`$: if $`E_0=\dots=E_{j-1}=0`$, then $`\deg A\le2N-1-j`$ and the coefficient of $`z^{2N-1-j}`$ is $`-E_j`$. The same holds for $`D`$ and $`B`$. Moreover $`(\Pi q^2)(\Pi q'^2)=(\Pi qq')^2`$, so

```math
\Pi\ \text{ divides }\ AB-D^2.\tag{6.5}
```

The ground state has no zeros, so $`A(z_1)=\psi_1(-1)^2\psi_1(x_0)^2\prod_{n\ne1}(z_1-z_n)^2\gt 0`$, where $`z_1`$ is the lowest eigenvalue.

*Case $`N=1`$.* Here $`\deg A\le1`$, and $`E_0=E_1=0`$ gives $`A=0`$. This contradicts $`A(z_1)\gt 0`$.

*Case $`N=2`$.* Let $`P=E_2=C_1`$ at $`x_0`$. By (6.4) $`A=-Pz+\alpha`$, $`D`$ is a constant, and $`B=-Pz^2+\dots`$ has degree at most 2. So $`AB-D^2`$ has degree at most 3, while $`\deg\Pi=4`$. By (6.5) $`AB=D^2`$ identically. The coefficient of $`z^3`$ is $`P^2`$, so $`P=0`$. Then $`A=\alpha=A(z_1)\gt 0`$ is constant and $`D`$ is constant. Near $`z_1`$ we get

```math
\frac{q_z'}{q_z}(x_0)=\frac{\Pi qq'}{\Pi q^2}=\frac{D}{\alpha}+O((z-z_1)^2),
```

so the derivative of $`q'/q`$ in $`z`$ vanishes at $`z_1`$. But $`q_z'/q_z=f'/f`$ for the decaying solution $`f`$. With $`\dot f=\partial_zf`$ we have $`(f'\dot f-f\dot f')'=f^2`$ on $`(x_0,\infty)`$, and this Wronskian is continuous across atoms. So

```math
\partial_z\frac{f'}{f}(x_0)=\frac{1}{f(x_0)^2}\int_{x_0}^\infty f^2dx\gt 0\quad\text{at }z=z_1 .
```

This is a contradiction. So the support is finite. $`\square`$

**Where three states escape.** For every finite $`N`$ and $`S(a)=0`$ Steps 1 to 4 hold without change. In (6.5) the degree of $`AB-D^2`$ is at most $`4N-5`$, and this is less than $`2N`$ only for $`N\le2`$. For $`N\ge3`$ the count gives no contradiction.

**Proof of Corollary C.** (i) Let $`a`$ be a maximizer at $`m=4\theta`$ with at most two negative eigenvalues. By Theorem C it has finite support. Put $`K=|\mathrm{supp}\,a|`$. Then $`C_K(m)=J(a)=C(m)\gt 0`$, and Lemma 0 gives the limit 1. (ii) If every $`K`$ fails, then by Lemma 0 no maximizer has finite support. Always $`S\ge0`$ (section 0), and $`S\gt 0`$ is excluded by item 1. So $`S=0`$, and Theorem C excludes one and two negative eigenvalues. $`\square`$

## 7. A number for the open case

Item 3 with $`D=\frac34`$ gives $`C(3)\ge\frac34e^{1/4}C(4)`$ if some maximizer at $`m=4`$ has $`S=0`$. At every maximizer $`S\ge0`$ (section 0). `verify.py` certifies $`C(4)\ge0.251827`$ with a design with two atoms (#15916 has the sharper bound $`0.2518279928`$). Since $`\frac34e^{1/4}\cdot0.251827\gt 0.2425`$, the inequality $`C(3)\le0.2425`$ would imply a positive answer at $`\theta=1`$. The best value for $`C(3)`$ found in our search is $`0.2353`$. We tried to prove the inequality with relaxations that keep only a few moments of the bound states. They did not reach the required accuracy of 3 percent.

## 8. Numerical remarks (not part of the proofs)

A search over designs with 2, 3 and 4 masses gave the following best values found. They are not proved to be optimal.

| $`\theta`$ | $`m`$ | $`eJ`$, 2 masses | $`eJ`$, 3 masses | $`eJ`$, 4 masses |
|---|---|---|---|---|
| 0.75 | 3 | 0.63961 | 0.63961 | 0.63961 |
| 1 | 4 | 0.68453 | 0.68453 | 0.68453 |
| 2.5 | 10 | 0.81077 | 0.81077 | 0.81077 |
| 3 | 12 | 0.83063 | 0.83163 | 0.83163 |
| 4 | 16 | 0.85822 | 0.86343 | 0.86343 |
| 10 | 40 | 0.92088 | 0.93534 | 0.93534 |
| 20 | 80 | 0.94970 | 0.96472 | 0.96526 |

The values are truncated after five digits, not rounded to nearest, so each entry is a lower bound for the value found (for example $`0.639616\dots`$ is printed as $`0.63961`$). Designs with 3 or 4 masses include designs with fewer masses.

At $`\theta=1`$ the third and fourth mass did not help in this search. From about $`\theta=3`$ on a third mass helps. At $`\theta=1`$ the best design found has $`a=(1.26186,\,2.73814)`$ at positions $`0`$ and $`1.62909`$, two bound states, and $`S\approx0.057\gt 0`$. This is evidence for a positive answer at $`\theta=1`$ and not a proof.
