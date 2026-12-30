# The joint limit exists

Setting: $`R=24`$, $`K=\{|v|\le R\}\subset\mathbb R^3`$, $`K_r=\{|v|\le r\}`$, $`v=(w,z)`$ with $`w\in\mathbb R^2`$, $`T=|v|^2`$, $`e(a)=(\cos a,\sin a,0)`$, $`L_a(v)=|v|^2-2e(a)\cdot v`$. The quantities $`P_\epsilon`$, $`\eta_\mu`$, $`\Omega(\epsilon,B)`$ and $`A_m`$ are those of the question. "Joint limit" means $`\epsilon\to0`$ and $`B\to\infty`$ with no relation between them. The note of Zhang and Cui that poses the question is cited as [ZC].

**Theorem.** There is one number $`L`$ with $`0\lt L\lt \infty`$ such that $`B\,\Omega(\epsilon,B)\to L`$ along every joint limit. Moreover $`L=\lim_{m\to\infty}mA_m`$.

**What is used from elsewhere.** [ZC] is an unrefereed note by the authors of the question. Its Theorem 1 states $`0\lt \liminf B\Omega\le\limsup B\Omega\le\sqrt2\pi R`$ and its Theorem 2 states $`\Omega\to A_m`$ for fixed $`m-1\lt B\lt m`$. The proof below does not use these two theorems. Finiteness of $`L`$ is proved in Lemma 3, positivity in Lemma 14, and $`L=\lim mA_m`$ in Section 9. The scan geometry, the expansion in Lemma 2, the smoothing in Lemma 13 and the pairs in Lemma 14 follow the methods of [ZC], and the arguments are written out here. Only the explicit bound $`L\le\sqrt2\pi R`$ needs Theorem 1 of [ZC], and it is not part of the theorem. The one deep external input is Hörmander's $`L^2`$ theorem, called (H) in Section 5. Standard facts (Bernstein's inequalities, Hahn-Banach, Riesz representation, Kantorovich duality) are used by name.

Put $`L^+=\limsup B\Omega`$ and $`L^-=\liminf B\Omega`$ over all joint limits, with values in $`[0,\infty]`$.

**Conventions.** $`C`$ is a constant that depends only on the fixed geometry and may change. Other dependences are written as indices. A measure is a finite signed (sometimes complex) Borel measure and $`\|\cdot\|`$ is total variation. $`B_r`$ is a ball about $`0`$. For a measure $`\sigma`$ on $`\mathbb R^3`$, $`\hat\sigma(\xi)=\int e^{-i\xi\cdot t}d\sigma(t)`$, $`\xi\in\mathbb C^3`$, with $`\xi\cdot t`$ bilinear. For a compact convex set $`Q`$, $`H_Q(y)=\max_{t\in Q}t\cdot y`$. Then $`|\hat\sigma(\xi)|\le\|\sigma\|e^{H_Q(\mathrm{Im}\,\xi)}`$ when $`\sigma`$ lives on $`Q`$. Degree means total degree.

**Idea.** A pair that is nearly optimal at one order is localized at scale $`1/m`$. The frequencies in its rescaled limit are shown to be available, at the same place and with exponentially small error, at every larger order. This uses convolution powers in the variable $`t`$ below. The limit pair is then rebuilt at every large order. The constants are chosen in this order: $`\gamma,\theta`$ (Section 3), $`\gamma_2,\eta`$ (Section 8), $`\varepsilon,A_1,h`$ (Section 4), $`r_0,A,h_1,\Lambda`$ (Sections 5 and 6), then the index $`j`$, then the power $`k`$ (Section 7), and last $`A_2`$ (Section 9).

## 1. Algebra

Let $`t(v)=(2w_1,2w_2,T-4)`$, $`\mathcal T=t(K)`$. In these coordinates

```math
z^2=4+t_3-(t_1^2+t_2^2)/4,\qquad \mathcal T=\{t: |w|^2\le T\le R^2\}.
```

$`\mathcal T`$ is compact and convex, because $`|w|^2`$ is a convex function of $`w`$. The point $`t=0`$ ($`w=0`$, $`T=4`$) is interior. Let $`\Box=\partial_3^2-\partial_1^2-\partial_2^2`$ and $`D(\xi)=\xi_3^2-\xi_1^2-\xi_2^2`$. Let $`\ker\Box^m`$ be the space of real polynomials $`u(t)`$ with $`\Box^mu=0`$, with $`\ker\Box^0=\{0\}`$. Every polynomial in $`v`$ is uniquely $`u_0(t(v))+z\,u_1(t(v))`$ with polynomials $`u_0,u_1`$. If its degree is at most $`q`$, then $`u_0,u_1`$ have degree at most $`q`$ in $`t`$ (replace $`z^2`$). If $`u_0,u_1`$ have degree at most $`q`$, the polynomial has degree at most $`2q+1`$ in $`v`$. For $`m\ge1`$ let

```math
\mathcal N_m=\mathrm{span}\{v^\beta\phi(L_a(v)):|\beta|\lt m,\ a\in[0,2\pi),\ \phi\text{ a polynomial}\}.
```

For homogeneous polynomials $`u,P`$ of degree $`k`$ in three variables put $`\langle u,P\rangle=u(\partial_\xi)P=\sum_\alpha\alpha!\,u_\alpha P_\alpha`$. Then $`\langle u,(\xi\cdot t)^k\rangle=k!\,u(t)`$ and $`\langle u,D^mG\rangle=\langle\Box^mu,G\rangle`$. By finite dimensional duality, $`P`$ of degree $`k`$ is orthogonal to all homogeneous $`u\in\ker\Box^m`$ of degree $`k`$ if and only if $`D^m`$ divides $`P`$.

**Lemma 1.** (a) $`\mathcal N_m=\{u_0+zu_1:u_0\in\ker\Box^m,\ u_1\in\ker\Box^{m-1}\}`$.
(b) $`\ker\Box^m`$ is the span of $`t^\alpha\phi(\omega\cdot t)`$ with $`|\alpha|\lt m`$, $`\omega=(-\cos a,-\sin a,1)`$. Hence a measure $`\sigma`$ on a compact set annihilates $`\ker\Box^m`$ if and only if $`\hat\sigma`$ vanishes to order $`m`$ (all derivatives of order below $`m`$ vanish) at every real $`\xi`$ with $`D(\xi)=0`$.
(c) If $`p\in\mathcal N_m`$ then $`v_ip,\ \partial_{v_i}p,\ (v\cdot\nabla)p\in\mathcal N_{m+1}`$, and $`\Delta_vp\in\mathcal N_m`$. A polynomial of degree $`d`$ maps $`\mathcal N_m`$ to $`\mathcal N_{m+d}`$ by multiplication.
(d) If $`b`$ is a bounded radial function with compact support and $`p\in\mathcal N_m`$ then $`p*b\in\mathcal N_m`$, with no larger degree.

*Proof.* (b) $`\Box`$ annihilates every function of $`\omega\cdot t`$ since $`D(\omega)=0`$. In the product rule each application of $`\Box`$ to $`t^\alpha\phi(\omega\cdot t)`$ differentiates the monomial at least once. So these functions are in $`\ker\Box^m`$ for $`|\alpha|\lt m`$. For the converse, $`\ker\Box^m`$ is the sum of its homogeneous parts. Let $`P`$ be homogeneous of degree $`k`$ and orthogonal to all $`t^\alpha(\omega\cdot t)^{k-|\alpha|}`$ with $`|\alpha|\lt m`$, $`|\alpha|\le k`$. Now $`\langle t^\alpha(\omega\cdot t)^{k-|\alpha|},P\rangle=(k-|\alpha|)!\,(\partial^\alpha P)(\omega)`$. So $`\partial^\alpha P`$ vanishes at all $`\omega`$ for $`|\alpha|\lt m`$, $`|\alpha|\le k`$, and trivially for $`|\alpha|\gt k`$. Write

```math
P(-y,1)=\sum_l\rho^{|l|}e^{ila}p_l(\rho^2),\qquad y=\rho(\cos a,\sin a),\tag{1.1}
```

where $`p_l`$ has degree at most $`(k-|l|)/2`$. (A monomial $`(\xi_1+i\xi_2)^p(\xi_1-i\xi_2)^q\xi_3^{k-p-q}`$ has $`l=\pm(p-q)`$.) The derivatives in $`\rho`$ of order below $`m`$ vanish at $`\rho=1`$, so each $`p_l(X)`$ is divisible by $`(1-X)^m`$, with quotient of degree at most $`(k-|l|)/2-m`$. After homogenizing with $`\xi_3`$, $`1-\rho^2`$ becomes $`D`$. So $`D^m`$ divides $`P`$, and $`P`$ is orthogonal to $`\ker\Box^m`$. This proves the span statement. For the measure, $`\int t^\alpha(\omega\cdot t)^id\sigma=0`$ for all $`|\alpha|\lt m`$, $`i\ge0`$ and all $`\omega`$ is equivalent, by the convergent power series in $`s`$, to $`(\partial^\alpha\hat\sigma)(s\omega)=0`$ for all real $`s`$. The vectors $`s\omega`$ are all real zeros of $`D`$.

(a) $`L_a=4+\omega\cdot t`$. Expand $`v^\beta`$ and replace $`z^2`$ by its value. Even powers of $`z`$ give $`t^\alpha`$ with $`|\alpha|\le|\beta|`$, odd powers give $`zt^\alpha`$ with $`|\alpha|\le|\beta|-1`$. With (b) this gives one inclusion. Conversely $`t_1,t_2`$ are multiples of $`w_1,w_2`$, and $`t_3=\omega\cdot t+t_1\cos a+t_2\sin a`$. So $`t^\alpha\phi(\omega\cdot t)`$ is in $`\mathcal N_m`$ for $`|\alpha|\lt m`$, and $`zt^\alpha\phi(\omega\cdot t)`$ for $`|\alpha|\lt m-1`$.

(c) It is enough to treat a generator $`v^\beta\phi(L_a)`$, $`|\beta|\lt m`$. Multiplication is clear. $`\partial_{v_i}`$ gives terms with $`v^{\beta'}\phi`$, $`|\beta'|\lt |\beta|`$, and $`2(v_i-e_i)v^\beta\phi'(L_a)`$. $`v\cdot\nabla`$ gives $`|\beta|v^\beta\phi+(2|v|^2-2e\cdot v)v^\beta\phi'(L_a)`$, and $`2|v|^2-2e\cdot v=2L_a+2e\cdot v`$. For $`\Delta`$ use $`x=v-e(a)`$, $`L_a=|x|^2-1`$. The space $`\mathcal N_m`$ is also the span of $`x^\beta\Phi(|x|^2)`$, $`|\beta|\lt m`$, $`a`$, $`\Phi`$. Then

```math
\Delta(x^\beta\Phi)=(\Delta x^\beta)\Phi+4|\beta|x^\beta\Phi'+x^\beta(4|x|^2\Phi''+6\Phi').
```

(d) For a polynomial $`p`$ and radial $`b`$, Taylor's formula and rotation invariance give $`p*b=\sum_ic_i\Delta^ip`$, a finite sum. Use (c). $`\square`$

For a measure $`f`$ on $`K`$ put $`\sigma_0=t_*f`$, $`\sigma_1=t_*(zf)`$. By Lemma 1, $`f`$ annihilates $`\mathcal N_m`$ if and only if $`\sigma_0`$ annihilates $`\ker\Box^m`$ and $`\sigma_1`$ annihilates $`\ker\Box^{m-1}`$.

**Definition.** Let $`m_j\to\infty`$ be integers and $`f_j`$ real measures on $`K`$ with $`\sup\|f_j\|\lt \infty`$. The sequence *has asymptotic order $`m_j`$* if for every $`\Lambda`$ there are $`c\gt 0`$ and $`j_0`$ with

```math
\Big|\int p\,df_j\Big|\le e^{-cm_j}\sup_K|p|\qquad(j\ge j_0,\ p\in\mathcal N_{m_j},\ \deg p\le\Lambda m_j).
```

It has *strong* asymptotic order $`m_j`$ if for every $`\Lambda`$ this holds for every $`c`$ (with $`j_0`$ depending on $`\Lambda,c`$).

**Polynomial growth.** A polynomial of degree at most $`n`$ bounded by $`1`$ on $`[-1,1]`$ is bounded by $`(2e\ell_0)^n`$ for complex $`|x|\le \ell_0`$, $`\ell_0\ge1`$. Indeed, interpolate at the $`n+1`$ equally spaced points of $`[-1,1]`$. The numerators are at most $`(2\ell_0)^n`$, the denominators are $`(2/n)^ni!(n-i)!`$, and $`\sum_i1/(i!(n-i)!)=2^n/n!`$. The total is $`(2\ell_0n)^n/n!\le(2e\ell_0)^n`$. So extrapolation from an interval of length $`\epsilon'\le 1`$ to a fixed disk, or to coefficients, costs $`(C/\epsilon')^n`$. We need the same on an arc: if $`U(a)=\sum_{|l|\le n}c_le^{ila}`$ and $`|U|\le1`$ for $`|a|\le a_0`$, then $`|U|\le C_{a_0}^{n+1}`$ everywhere. Indeed $`e^{ina}U`$ is a polynomial of degree $`2n`$ in $`e^{ia}`$. Interpolate at $`2n+1`$ equally spaced angles in $`[-a_0,a_0]`$. The numerators are at most $`2^{2n}`$. The denominators are at least $`(2a_0/\pi n)^{2n}i!(2n-i)!\ge(2a_0/\pi e)^{2n}`$.

## 2. Noisy data give strong asymptotic order

**Lemma 2.** Let $`\epsilon_j\to0`$, $`B_j\to\infty`$, and let $`\mu_j,\nu_j`$ be admissible for $`\Omega(\epsilon_j,B_j)`$. Fix $`0\lt \gamma\lt 1`$ and $`m_j=\lfloor(1-\gamma)B_j\rfloor`$. Then $`f_j=\mu_j-\nu_j`$ has strong asymptotic order $`m_j`$.

*Proof.* Drop $`j`$. Let $`\ell=\log(1/\epsilon)`$, $`H=B\ell`$, so $`H/B\to\infty`$. Fix $`\Lambda\ge1`$. Let $`Q_i(x)=\int|v-x|^{2i}df`$.

*Step 1.* We claim $`|Q_i(x)|\le e^{-H+o(H)}`$ for all $`0\le i\le\Lambda B+1`$ and all

```math
x=(\rho\cos a,\rho\sin a,h'),\quad|\sin a|\le\tfrac13,\ |\rho-1|\le\tfrac\epsilon{50},\ |h'|\le\tfrac\epsilon{50}.\tag{2.1}
```

This is (5) of [ZC] with $`3B`$ replaced by $`\Lambda B+1`$. We give the argument in full.

*The scan.* Use the linear coordinates $`X=x_1`$, $`Y=x_2-cx_3/s`$, $`Z=x_3/s`$, where $`s=2/5`$, $`c=\sqrt{21}/5`$ are the numbers of the question. (Elsewhere $`s`$ has other meanings.) At $`x=P_\epsilon(a,b)`$ they are $`X=\cos a+\epsilon\cos b`$, $`Y=\sin a`$, $`Z=\epsilon\sin b`$. So the scan consists, for each $`Y\in[-1,1]`$, of the two circles of radius $`\epsilon`$ in the $`(X,Z)`$ plane with centers $`(\pm(1-Y^2)^{1/2},0)`$. Let $`U_+`$ be the bounded open set of points with $`|Y|\lt 1`$ that are strictly inside the circle with center $`((1-Y^2)^{1/2},0)`$ and strictly outside the other one. A boundary point of $`U_+`$ with $`|Y|\lt 1`$ is on one of the circles. At a boundary point with $`|Y|=1`$ both centers have moved to $`0`$, so $`X^2+Z^2\le\epsilon^2`$ and $`X^2+Z^2\ge\epsilon^2`$. So $`\partial U_+`$ is in the scan. Take a point (2.1) with $`\cos a\gt 0`$. Then $`|Z|\le\epsilon/20`$. As $`c/s\lt 2.292`$, $`|Y-\sin a|\le\frac\epsilon{50}(\frac13+2.292)\lt 0.0526\epsilon`$, so $`|Y|\lt \frac12`$. On $`|Y|\lt \frac12`$ the function $`(1-Y^2)^{1/2}`$ has Lipschitz constant below $`0.578`$, so $`|X-(1-Y^2)^{1/2}|\le0.02\epsilon+0.0305\epsilon`$. The distance to the first center is less than $`0.08\epsilon`$, and the distance to the second is more than $`\sqrt3-\epsilon\gt \epsilon`$. So the point is in $`U_+`$. For $`\cos a\lt 0`$ use the mirror image $`U_-`$ under $`X\to-X`$.

*The expansion.* The function $`F(s,x)=\int\frac{\sinh(s|v-x|)}{s|v-x|}df=\int_0^\infty\cosh(su)\eta_f(u,x)du`$ satisfies $`\Delta_xF=s^2F`$. For real $`s`$ it is bounded by $`(R+3)e^{-H+(R+3)|s|}`$ on the scan. The maximum principle for $`\Delta-s^2`$ on $`U_\pm`$ gives the same bound at the points (2.1). Expand $`F`$ in powers of $`s`$ to degree $`N=\lceil3H/\log\ell\rceil`$. Then $`N=o(H)`$ and $`N/B\to\infty`$. For $`|s|\le B`$ the remainder is at most $`4(e(R+3)B/(N+1))^{N+1}\le e^{-2H}`$ eventually, because $`\log((N+1)/B)\sim\log\ell`$. So the polynomial in $`s/B`$ is at most $`e^{-H+O(B)}`$ on $`[-1,1]`$. Its coefficient of $`(s/B)^{2i}`$ is $`B^{2i}Q_i/(2i+1)!`$ and is at most $`(2e)^Ne^{-H+O(B)}`$. Finally $`(2i+1)!/B^{2i}\le e^{O_\Lambda(B)}`$.

*Step 2.* For $`k\in\{0,1\}`$ and $`i\le\Lambda B`$ let $`p_{i,k}(y)=\int z^k(T-2y\cdot w)^idf`$. For $`x=(y,h')`$ we have $`T-2y\cdot w-2h'z=|v-x|^2-|x|^2`$. So $`\int(T-2y\cdot w-2h'z)^{i+k}df`$ is a combination of $`Q_0,\dots,Q_{i+k}`$ with coefficient sum at most $`C^{i+1}`$. Its coefficient of $`(h')^k`$ is $`(-2)^k\binom{i+k}kp_{i,k}(y)`$. For fixed $`y`$ this integral is a real polynomial $`g(h')`$ of degree at most $`i+k`$, and $`|g|\le C^{i+1}e^{-H+o(H)}`$ on $`|h'|\le\epsilon/50`$. For $`k=0`$ the coefficient is $`g(0)`$. For $`k=1`$ it is $`g'(0)`$, and Bernstein's inequality at the center of the interval gives $`|g'(0)|\le\frac{50(i+1)}\epsilon\max_{|h'|\le\epsilon/50}|g|`$. The factor $`50(i+1)`$ is absorbed in $`C^{i+1}`$. So $`|p_{i,k}(y)|\le C^{i+1}\epsilon^{-k}e^{-H+o(H)}`$ for $`y=\rho(\cos a,\sin a)`$ in (2.1).

*Step 3.* Let $`P_{k,q}(\xi)=\int(\xi\cdot t)^qd\sigma_k(t)`$ for $`q\le\Lambda B`$. Since $`(-y,1)\cdot t=T-2y\cdot w-4`$, Step 2 gives $`|P_{k,q}(-y,1)|\le C^{q+1}\epsilon^{-k}e^{-H+o(H)}`$ for the same $`y`$. Use the decomposition (1.1) of $`P_{k,q}(-y,1)`$. For fixed $`\rho`$ the arc estimate and Fourier coefficients give $`|\rho^{|l|}p_l(\rho^2)|\le C^{q+1}\epsilon^{-k}e^{-H+o(H)}`$. This holds for $`X=\rho^2`$ in $`|X-1|\le\epsilon/50`$. Write $`p_l(X)=\sum_ic_{l,i}(X-1)^i`$. Then $`|c_{l,i}|\le C^{q+1}\epsilon^{-i-k}e^{-H+o(H)}`$. Put $`n=m-k`$. The terms with $`i\ge n`$ give, after homogenizing, $`D^nG`$ with a polynomial $`G`$. The terms with $`i\lt n`$ give $`R_{k,q}=\sum_l\sum_{i\lt n}c_{l,i}\,\xi_h^{(l)}(\xi_1^2+\xi_2^2-\xi_3^2)^i\xi_3^{q-|l|-2i}`$, where $`\xi_h^{(l)}`$ is $`(-1)^l(\xi_1\pm i\xi_2)^{|l|}`$. Since $`i+k\le m-1`$, all coefficients of $`R_{k,q}`$ are at most

```math
C^{q+1}\epsilon^{-(m-1)}e^{-H+o(H)}\le e^{O_\Lambda(B)-\gamma H+o(H)}\le e^{-\gamma H/2}.
```

*Step 4.* Let $`p=u_0+zu_1\in\mathcal N_m`$, $`\deg p\le\Lambda m`$, $`\sup_K|p|\le1`$. Averaging over the sign of $`z`$ gives $`|u_0|\le1`$ and $`|zu_1|\le1`$ on $`\mathcal T`$. Both are bounded by $`1`$ on a fixed ball about $`t=0`$, where $`z\ge1`$. So their coefficients are at most $`C^{\Lambda m+1}`$. Let $`u`$ be the homogeneous part of degree $`q`$ of $`u_k`$. It is in $`\ker\Box^{m-k}`$, and $`\int u\,d\sigma_k=\langle u,P_{k,q}\rangle/q!=\langle u,R_{k,q}\rangle/q!`$. Since $`\alpha!\le q!`$, this is at most $`C(q+1)^2C^{\Lambda m+1}e^{-\gamma H/2}`$. Sum over $`q\le\Lambda m`$ and $`k`$. As $`H/m\to\infty`$, the total is at most $`e^{-cm}`$ for every $`c`$, eventually. $`\square`$

## 3. Localization

For $`N\ge1`$ and $`0\le x\le1`$ let $`S_N(x)=\dfrac{\sin((2N+1)\arcsin x)}{(2N+1)x}`$, $`S_N(0)=1`$. It is a polynomial of degree $`N`$ in $`x^2`$. We have $`|S_N(x)|\le\min(1,\frac1{(2N+1)x})`$, and $`S_N\ge2/\pi`$ when $`(2N+1)\arcsin x\le\pi/2`$.

**Lemma 3.** Let $`(\mu_j,\nu_j)`$ be probability pairs on $`K`$ whose differences have strong asymptotic order $`m_j`$, and put $`\lambda_j=m_jW_2(\mu_j,\nu_j)`$. Let $`\gamma,\theta\in(0,1)`$ with $`C_\gamma\theta\lt \liminf\lambda_j^2`$, where $`C_\gamma`$ is a constant from the proof. Then $`\sup_j\lambda_j\lt \infty`$. Let $`\lambda=\lim\lambda_j`$ along a subsequence. After passing to a subsequence there are $`y_j\in K`$ and probability pairs $`(\bar\mu_j,\bar\nu_j)`$ on $`K`$ such that $`\bar\mu_j-\bar\nu_j`$ has strong asymptotic order $`m_j'=m_j-\lfloor\gamma m_j\rfloor`$,

```math
\sup_j\int(1+m_j|v-y_j|)^4d(\bar\mu_j+\bar\nu_j)\lt \infty,\qquad\liminf m_j^2W_2^2(\bar\mu_j,\bar\nu_j)\ge\lambda^2-C_\gamma\theta.
```

*Proof.* Drop $`j`$. Let $`N=\lfloor\gamma m/16\rfloor`$, $`\Phi(s)=S_N(|s|/3R)^8`$ for $`|s|\le3R`$, a nonnegative polynomial in $`s`$ of degree at most $`\gamma m`$, and $`I=\int_{|s|\le3R}\Phi`$. The two bounds on $`S_N`$ give $`I\ge cN^{-3}`$ and

```math
I^{-1}\!\!\int_{|s|\le3R}(1+m|s|)^4\Phi\,ds\le C_\gamma,\qquad I^{-1}\!\!\int_{R\le|s|\le3R}\Phi\,ds\le C_\gamma m^{-5}.
```

For $`|y|\le2R`$ put $`\mu^y=I^{-1}\Phi(\cdot-y)\mu`$, $`a(y)=\mu^y(K)`$, and $`\nu^y`$, $`b(y)`$ in the same way. Let $`W(v)=I^{-1}\int_{|y|\le2R}\Phi(v-y)dy`$. On $`K`$ we have $`0\le1-W\le C_\gamma m^{-5}`$. Then $`\mu=\int\mu^ydy+(1-W)\mu`$, and the same for $`\nu`$. Constants are in $`\mathcal N_1`$, so by (c) of Lemma 1, $`\Phi(\cdot-y)\in\mathcal N_m`$ for large $`m`$, and $`|a-b|\le I^{-1}e^{-cm}`$ for every $`c`$.

By Kantorovich duality $`W_2^2(\mu,\nu)`$ is the supremum of $`\int\phi\,d\mu+\int\psi\,d\nu`$ over continuous $`\phi(x)+\psi(x')\le|x-x'|^2`$, and one may take $`|\phi|,|\psi|\le4R^2`$. Insert the decomposition. With $`r=\min(a,b)`$ and the normalized laws $`\bar\mu^y=\mu^y/a`$, $`\bar\nu^y=\nu^y/b`$,

```math
m^2W_2^2(\mu,\nu)\le\int_{|y|\le2R}r(y)\,m^2W_2^2(\bar\mu^y,\bar\nu^y)dy+o(1).
```

The part with $`r(y)\lt e^{-m}`$ contributes $`o(1)`$. Let $`\Pi(y)=\int(1+m|v-y|)^4d(\bar\mu^y+\bar\nu^y)`$. Then $`\int r\Pi\,dy\le2C_\gamma`$. The errors $`o(1)`$ do not depend on $`\lambda_j`$, because $`W_2\le2R`$ always. So $`\int_{r\ge e^{-m}}r\,(m^2W_2^2(\bar\mu^y,\bar\nu^y)-\theta\Pi)\,dy\ge\lambda_j^2-2C_\gamma\theta-o(1)`$, which is positive for large $`j`$ (rename $`2C_\gamma`$ as $`C_\gamma`$). Since $`\int r\,dy\le1`$, there is $`y`$ with $`r(y)\ge e^{-m}`$ and

```math
m^2W_2^2(\bar\mu^y,\bar\nu^y)-\theta\Pi(y)\ge\lambda_j^2-C_\gamma\theta-o(1)\gt 0.
```

Also $`m^2W_2^2(\bar\mu^y,\bar\nu^y)\le2\int m^2|v-y|^2d(\bar\mu^y+\bar\nu^y)\le C\,\Pi(y)^{1/2}`$. So $`\theta\Pi\le C\Pi^{1/2}`$ and $`\Pi\le C\theta^{-2}`$. The same display gives $`\lambda_j^2\le C\Pi^{1/2}+C_\gamma+1\le C\theta^{-1}+C_\gamma+1`$ for large $`j`$. So $`\lambda_j`$ is bounded. Then some point of $`K`$ is within $`C_\theta/m`$ of $`y`$. Replacing $`y`$ by its nearest point in $`K`$ changes $`1+m|v-y|`$ by a bounded factor.

For $`p\in\mathcal N_{m'}`$ with $`\deg p\le\Lambda m'`$ and $`\sup_K|p|\le1`$, the product $`p\,\Phi(\cdot-y)`$ is in $`\mathcal N_m`$ with degree at most $`(\Lambda+1)m`$, and is at most $`1`$ on $`K`$. So

```math
\Big|\int p\,d(\bar\mu^y-\bar\nu^y)\Big|\le\frac1a\Big|\int p\,d(\mu^y-\nu^y)\Big|+\Big|\frac1a-\frac1b\Big|\int|p|\,d\nu^y\le CN^3e^{3m}e^{-cm}
```

for every $`c`$, eventually. $`\square`$

**Blow-up.** For measures $`f_j`$, centers $`y_j`$ and scales $`m_j`$, the blow-up is the image of $`f_j`$ under $`v\mapsto m_j(v-y_j)`$. Vague convergence means convergence against $`C_c(\mathbb R^3)`$, hence for bounded total variation also against $`C_0(\mathbb R^3)`$. It is metrizable on sets of bounded variation. Under Lemma 3, pass to a subsequence such that $`y_j\to y_0`$, $`m_j'/m_j\to1-\gamma`$, and the blow-ups of $`\bar\mu_j,\bar\nu_j`$ at $`y_j`$ with scale $`m_j'`$ converge weakly to probabilities $`\mu_0,\nu_0`$. The bounded fourth moments make squares uniformly integrable, so $`W_2`$ converges too:

```math
W_2(\mu_0,\nu_0)^2\ge(1-\gamma)^2(\lambda^2-C_\gamma\theta),\qquad\int|x|^4d(\mu_0+\nu_0)\lt \infty.\tag{3.1}
```

From now on write $`m_j`$ for $`m_j'`$, $`f_j=\bar\mu_j-\bar\nu_j`$, $`f_0=\mu_0-\nu_0`$.

## 4. Leaving the plane $`z=0`$ and the sphere

**Kernels.** Fix $`\beta\in\mathcal S(\mathbb R^3)`$, radial, $`\beta\ge0`$, $`\int\beta=1`$, with $`\hat\beta\in C_c^\infty(B_1)`$. (Take $`\beta=|\check\chi|^2`$ up to a factor, with $`\chi\in C_c^\infty(B_{1/2})`$ real and radial.) For any unit vector $`u`$, $`|(u\cdot\nabla)^i\beta|`$ is bounded by $`C2^i`$ in $`L^\infty`$ and in $`L^1`$. For $`N\ge1`$, $`\kappa_0\gt 0`$ let $`g_{N,\kappa_0}(s)=(1-|s|^2/\kappa_0^2)_+^N`$.

**Lemma 4.** $`|(u\cdot\nabla)^ig_{N,\kappa_0}|\le(e^3N/\kappa_0)^i`$ for $`0\le i\le N`$ and unit $`u`$ (for $`i=N`$ almost everywhere and as a weak derivative).

*Proof.* Take $`\kappa_0=1`$ and $`|s|\lt 1`$. For complex $`|x|\le r=i/N\le1`$, $`|1-(s+xu)\cdot(s+xu)|\le1+3r`$. Cauchy's estimate gives $`i!\,r^{-i}(1+3r)^N\le i^i(N/i)^ie^{3i}`$. The function is $`C^{N-1}`$ with bounded piecewise derivatives of order $`N`$. $`\square`$

**Proposition 5.** Let $`f_j,y_j,f_0`$ be as at the end of Section 3. After reflecting $`z\to-z`$, passing to a subsequence and replacing $`\mu_0,\nu_0`$ by a common translate, the following holds. For every $`\gamma_2\in(0,1/4)`$ and every vague neighborhood $`\mathcal U`$ of $`f_0`$ there are real measures $`f_j^\sharp`$ on $`K`$ with $`\|f_j^\sharp\|\le2`$, of asymptotic order $`m_j-\lceil\gamma_2m_j\rceil`$, and points $`y_j^\sharp\to y^\sharp\in K`$ with $`z(y^\sharp)\gt 0`$, such that along a subsequence the blow-ups of $`f_j^\sharp`$ at $`y_j^\sharp`$ with scale $`m_j`$ converge vaguely to some $`f_0^\sharp\in\mathcal U`$.

*Proof.* The class $`\mathcal N_m`$ is invariant under $`z\to-z`$. So assume $`z(y_j)\ge0`$ for all $`j`$. If $`z(y_0)\gt 0`$ take $`f_j^\sharp=f_j`$. Let $`z(y_0)=0`$ and $`y_j=(w_j,z_j)`$, $`\varrho_j=|w_j|`$, $`z_j\to0`$. Rotate about the $`z`$ axis so that $`w_j=(\varrho_j,0)`$. Pass to a subsequence with $`\varrho_j\ge12`$ for all $`j`$ or $`\varrho_j\le12`$ for all $`j`$.

*Step 1. Exact maps that make room.* Let $`0\lt \varepsilon\le1/8`$, $`\lambda=1-4\varepsilon`$, $`c=1-5\varepsilon`$. Let $`o=(w_j,0)`$ and $`s=t(v)-t(o)`$, $`s_h=(s_1,s_2)=2(w-w_j)`$. With $`n(v)=s_3-\varrho_js_1`$ we have $`n=z^2+|w-w_j|^2`$. We define a map $`v\mapsto t'`$ on $`K`$.

If $`\varrho=\varrho_j\ge12`$, let $`\varrho'=\varrho-\varepsilon`$, $`\tanh\varphi=\varepsilon/(\varrho\varrho'-1)`$, $`\mathrm{ch}=\cosh\varphi`$, $`\mathrm{sh}=\sinh\varphi`$, and

```math
t'=(2\varrho',0,\varrho'^2-4)+\lambda(\mathrm{ch}\,s_1+\mathrm{sh}\,s_3,\ s_2,\ \mathrm{sh}\,s_1+\mathrm{ch}\,s_3).
```

If $`\varrho_j\le12`$, let $`t'=t(o)+\lambda s`$. In both cases the linear part is $`\lambda`$ times a Lorentz transformation. So $`\Box(u(t'))=\lambda^2(\Box u)(t')`$, and composition with the map preserves each $`\ker\Box^i`$. Define $`w'`$ and $`z'^2`$ from $`t'`$ by the formulas of Section 1. Let $`w'_o`$ be the value at $`s=0`$ and $`t'_o`$ the value of $`t'`$ there. We claim

```math
w'-w'_o=\lambda\big(a(w-w_j)_1+\tfrac12\mathrm{sh}\,n,\ (w-w_j)_2\big),\qquad z'^2=\lambda\kappa\,n-|w'-w'_o|^2,\tag{4.1}
```

where $`a=\mathrm{ch}+\varrho\,\mathrm{sh}`$, $`\kappa=\mathrm{ch}\,(\varrho'^2-1)/(\varrho\varrho'-1)`$ in the first case and $`a=\kappa=1`$, $`\mathrm{sh}=0`$ in the second. *Proof of (4.1).* Put $`s'=t'-t'_o`$. In the first case $`s'_h=\lambda(\mathrm{ch}\,s_1+\mathrm{sh}\,s_3,\ s_2)`$, and $`s_3=\varrho s_1+n`$. So $`(w'-w'_o)_1=\frac12s'_1=\frac\lambda2\big((\mathrm{ch}+\varrho\,\mathrm{sh})s_1+\mathrm{sh}\,n\big)`$, and $`s_1=2(w-w_j)_1`$. This is the first formula. At $`t'_o=(2\varrho',0,\varrho'^2-4)`$ the value $`4+t_3-(t_1^2+t_2^2)/4`$ is $`0`$. So $`z'^2=s'_3-\frac14(4\varrho's'_1+|s'_h|^2)=s'_3-\varrho's'_1-|w'-w'_o|^2`$, and

```math
s'_3-\varrho's'_1=\lambda\big[(\mathrm{sh}-\varrho'\mathrm{ch})s_1+(\mathrm{ch}-\varrho'\mathrm{sh})s_3\big].
```

As $`\tanh\varphi=(\varrho-\varrho')/(\varrho\varrho'-1)`$, we have $`\mathrm{ch}-\varrho'\mathrm{sh}=\mathrm{ch}\,\frac{\varrho\varrho'-1-\varrho'\varrho+\varrho'^2}{\varrho\varrho'-1}=\kappa`$ and $`\mathrm{sh}-\varrho'\mathrm{ch}=\mathrm{ch}\,\frac{\varrho-\varrho'-\varrho\varrho'^2+\varrho'}{\varrho\varrho'-1}=-\varrho\kappa`$. So the bracket is $`\kappa(s_3-\varrho s_1)=\kappa n`$. In the second case $`s'=\lambda s`$, $`\varrho'=\varrho`$, and the same lines hold with $`\mathrm{ch}=1`$, $`\mathrm{sh}=0`$.

We claim next that on $`K`$

```math
cz^2\le z'^2\le(1+\varepsilon)z^2+5\varepsilon|w-w_j|^2,\qquad |w'|^2+z'^2\le R'^2\tag{4.2}
```

with some $`R'=R'(\varepsilon)\lt R`$ that does not depend on $`j`$. In the second case $`z'^2=\lambda z^2+\lambda(1-\lambda)|w-w_j|^2`$ and $`T'=\varrho_j^2+\lambda(T-\varrho_j^2)\le\lambda R^2+144(1-\lambda)`$. In the first case $`\varrho\varrho'-1\ge12\cdot11.875-1\gt 140`$, so $`\mathrm{sh}\le\varepsilon/139`$, $`1\le a\le1+\varepsilon/4`$ and $`1-\varepsilon/9\le\kappa\le1`$. For $`\kappa\le1`$ note $`\kappa=\mathrm{ch}(1-\varrho'\tanh\varphi)`$ and $`\mathrm{ch}\le1+\tanh^2\varphi\le1+\tanh\varphi`$. On $`K`$, $`|s_1|\le4R=96`$ and $`0\le n\le5R^2=2880`$. So $`4|w'-w'_o|^2/\lambda^2=(as_1+\mathrm{sh}\,n)^2+s_2^2`$ differs from $`a^2s_1^2+s_2^2`$ by at most $`n\,\mathrm{sh}(2a\cdot96+2880\,\mathrm{sh})\le2\varepsilon n`$. With $`a^2\le1+\varepsilon`$ and $`|s_h|^2/4=|w-w_j|^2=n-z^2`$,

```math
z'^2\ge n(\lambda\kappa-\lambda^2\varepsilon/2)-\lambda^2(1+\varepsilon)|w-w_j|^2\ge n(\lambda-\varepsilon)-\lambda^2(1+\varepsilon)|w-w_j|^2\ge(\lambda-\varepsilon)z^2+(\lambda-\lambda^2-2\varepsilon)|w-w_j|^2,
```

and $`\lambda-\lambda^2=4\varepsilon(1-4\varepsilon)\ge2\varepsilon`$. Similarly $`z'^2\le n(1+\varepsilon/2)\lambda-\lambda^2|w-w_j|^2+\lambda^2\varepsilon n/2`$, and $`\lambda-\lambda^2\le4\varepsilon`$ gives the upper bound. Last, $`s_3\le R^2-\varrho^2`$, $`s_1\le2(R-\varrho)`$ and $`\lambda\,\mathrm{ch}\le1`$, so $`T'\le\varrho'^2+(R^2-\varrho^2)+2\,\mathrm{sh}(R-\varrho)\le R^2-2\varrho\varepsilon+\varepsilon^2+\varepsilon\le R^2-\varrho\varepsilon`$.

Let $`f_j'`$ be the image of $`f_j`$ under the Markov kernel that sends $`v`$ to $`(w',\pm|z'|)`$ with probabilities $`\frac12(1\pm\sqrt c\,z/|z'|)`$. By (4.2) these are in $`[0,1]`$. If $`z'=0`$ then $`z=0`$ and both points agree. The conditional mean of the new height is $`\sqrt c\,z`$. So $`f_j'`$ lives on $`K_{R'}`$, $`\|f_j'\|\le2`$, and for $`P=u_0+zu_1\in\mathcal N_{m}`$, $`m=m_j`$,

```math
\int P\,df_j'=\int\big(u_0(t')+\sqrt c\,z\,u_1(t')\big)df_j(v).
```

The integrand on the right is in $`\mathcal N_m`$, has degree at most $`2\deg P+1`$, and is at most $`2\sup_{K_{R'}}|P|`$ on $`K`$, because $`\sqrt c|z|\le|z'|`$. Hence for all $`\Lambda`$ and $`C`$, for large $`j`$,

```math
\Big|\int P\,df_j'\Big|\le e^{-Cm}\sup_{K_{R'}}|P|\qquad(P\in\mathcal N_m,\ \deg P\le\Lambda m).\tag{4.3}
```

*Blow-up of $`f_j'`$.* Pass to a subsequence with (i) $`m_jz_j\to Z\lt \infty`$ or (ii) $`m_jz_j\to\infty`$. We give centers $`y_j'\in K_{R'}`$ with $`z(y_j')\to0`$ and show that the blow-ups converge vaguely to a measure $`f'_{0,\varepsilon}`$, and that $`f'_{0,\varepsilon}\to f_0`$ vaguely as $`\varepsilon\to0`$. Let $`Q`$ be $`\lambda\,\mathrm{diag}(a,1)`$ with $`\varrho_j`$ replaced by its limit.

(i) Replace $`\mu_0,\nu_0`$ by their translates by $`(0,0,Z)`$. Then $`f_0`$ is the limit of the blow-ups at $`o`$. Let $`y_j'=(w'_o,0)`$. For $`v=o+X/m`$, $`n=|X|^2/m^2`$. By (4.1), $`m(w'-w'_o)\to QX_h`$ and $`m^2z'^2\to G_\varepsilon(X)=\lambda\kappa|X|^2-|QX_h|^2\ge cX_3^2`$, locally uniformly. So for $`\phi\in C_c`$ the averages of $`\phi`$ under the rescaled kernels converge locally uniformly to the average $`P_\varepsilon\phi(X)`$ of $`\phi(QX_h,\pm G_\varepsilon^{1/2})`$ with weights $`\frac12(1\pm\sqrt cX_3G_\varepsilon^{-1/2})`$. This is continuous also at $`G_\varepsilon=0`$, where the two points agree. The blow-ups of $`\bar\mu_j,\bar\nu_j`$ are tight, so the blow-ups of $`f_j'`$ converge to $`\phi\mapsto\int P_\varepsilon\phi\,df_0`$. As $`\varepsilon\to0`$, $`QX_h\to X_h`$ and $`G_\varepsilon\to X_3^2`$ locally uniformly. The weight of the wrong sign tends to $`0`$ uniformly on $`|X_3|\ge\eta_0`$. For $`|X_3|\lt \eta_0`$ the two points are within $`2\eta_0+o(1)`$. So $`P_\varepsilon\phi\to\phi`$ locally uniformly and boundedly, and $`\int P_\varepsilon\phi\,df_0\to\int\phi\,df_0`$.

(ii) Let $`y_j'=(w'(y_j),|z'(y_j)|)`$. For $`v=y_j+x/m`$ with $`x`$ bounded, $`n(v)-n(y_j)=2z_jx_3/m+|x|^2/m^2`$. By (4.1), $`w'(v)-w'(y_j)=Qx_h/m+o(1/m)`$, and $`|w'(y_j)-w'_o|=O(z_j^2)`$. So $`z'^2(v)-z'^2(y_j)=2\lambda\kappa z_jx_3/m+O(m^{-2}+z_j^2/m)`$. Also $`z'(y_j)^2=z_j^2(\lambda\kappa+o(1))`$, and the same for $`z'(v)^2`$. Dividing by the sum of the heights, $`|z'(v)|-|z'(y_j)|=\sqrt{\lambda\kappa}\,x_3/m+o(1/m)`$. The upper point gets weight $`\to\frac12(1+\sqrt{c/\lambda\kappa})`$. The lower point is at distance at least $`\sqrt cz_j\gg1/m`$. The blow-ups of $`\bar\mu_j,\bar\nu_j`$ at $`y_j`$ are tight, so the part of $`f_j`$ with $`|x|`$ large contributes arbitrarily little. So the vague limit $`f'_{0,\varepsilon}`$ is this weight times the image of $`f_0`$ under $`(Qx_h,\sqrt{\lambda\kappa}x_3)`$. As $`\varepsilon\to0`$ it tends to $`f_0`$.

*Step 2. Smoothing and shift.* Let $`\kappa_0=(R-R')/2`$, $`A_1\ge1`$, $`b_j(s)=(A_1m)^3\beta(A_1ms)g_{m,\kappa_0}(s)`$, and $`S(v)=e_3+(1-h)(v-e_3)`$ with $`e_3=(0,0,1)`$, $`0\lt h\lt 1`$. Since $`R'\ge1`$, $`S(K_{R'})\subset K_{R'}`$. Put $`f_j^\sharp=(S_*f_j')*b_j`$. It lives on $`K`$, and $`\|f_j^\sharp\|\le2`$. Let $`J=\lceil\gamma_2m\rceil`$, $`p\in\mathcal N_{m-J}`$, $`\deg p\le\Lambda m`$, $`\sup_K|p|\le1`$, and $`\tilde p=p*b_j`$. By Lemma 1(d), $`\tilde p\in\mathcal N_{m-J}`$ with $`\deg\tilde p\le\deg p`$. For $`|x|\le R'`$ only values of $`p`$ on $`K`$ enter $`\tilde p(x)`$. By the product rule and Lemma 4, for unit $`u`$ and $`i\le m`$,

```math
|(u\cdot\nabla)^i\tilde p|\le(2A_1m+e^3m/\kappa_0)^iC\le(D_1m)^i\,C\quad\text{on }K_{R'},\qquad D_1=2A_1+e^3/\kappa_0.
```

Fix $`v\in K_{R'}`$ and let $`\phi(r)=\tilde p(e_3+r(v-e_3))`$, $`1-h\le r\le1`$. The points stay in $`K_{R'}`$ and $`|v-e_3|\le2R`$, so $`|\phi^{(i)}|\le C(2RD_1m)^i`$. Let $`E=(v-e_3)\cdot\nabla`$. Then $`r^i\phi^{(i)}(r)`$ is $`x(x-1)\cdots(x-i+1)`$ evaluated at $`x=r\frac d{dr}`$, so

```math
\phi^{(i)}(1)=\big[E(E-1)\cdots(E-i+1)\tilde p\big](v),
```

which as a polynomial in $`v`$ is in $`\mathcal N_{m-J+i}`$ with degree at most $`\deg p`$, by Lemma 1(c). Let $`P(v)=\sum_{i\lt J}(-h)^i\phi^{(i)}(1)/i!`$. Then $`P\in\mathcal N_m`$, $`|P|\le Ce^{2RD_1hm}`$ on $`K_{R'}`$, and by Taylor's formula

```math
|\tilde p(S(v))-P(v)|\le C\frac{(2RD_1hm)^J}{J!}\le C\Big(\frac{2eRD_1h}{\gamma_2}\Big)^J\le Ce^{-\gamma_2m}\quad\text{if }h\le h_*:=\frac{\gamma_2}{2e^2RD_1}.
```

For such $`h`$ also $`|P|\le Ce^{\gamma_2m}`$. With (4.3),

```math
\Big|\int p\,df_j^\sharp\Big|=\Big|\int\tilde p\circ S\,df_j'\Big|\le Ce^{\gamma_2m}e^{-3m}+2Ce^{-\gamma_2m}
```

for large $`j`$. This holds for every $`\Lambda`$ with the same rate. So $`f_j^\sharp`$ has asymptotic order $`m-J`$.

Let $`y_j^\sharp=S(y_j')`$. Its height tends to $`h\gt 0`$. The blow-ups of $`S_*f_j'`$ at $`y_j^\sharp`$ converge vaguely to the image of $`f'_{0,\varepsilon}`$ under $`x\mapsto(1-h)x`$. The rescaled kernels converge in $`L^1`$ to $`\beta_{A_1}(x)=A_1^3\beta(A_1x)`$. So the blow-ups of $`f_j^\sharp`$ converge vaguely to $`((1-h)_*f'_{0,\varepsilon})*\beta_{A_1}`$. Choose $`\varepsilon`$ small, then $`A_1`$ large, then $`h\le h_*(\varepsilon,A_1,\gamma_2)`$ small. The limit is then in $`\mathcal U`$. Finally pass to a subsequence with $`y_j^\sharp\to y^\sharp`$. $`\square`$

## 5. From bounded degree to all degrees

We use two standard facts.

**(H)** (Hörmander, in the form of [Co, Theorem 5.1].) Let $`\varphi`$ be plurisubharmonic on $`\mathbb C^3`$ with $`\partial\bar\partial\varphi\ge\kappa(\xi)\gt 0`$, and $`\omega`$ a $`\bar\partial`$-closed $`(0,1)`$ form. Then $`\bar\partial u=\omega`$ has a solution with $`\int|u|^2e^{-\varphi}\le\int|\omega|^2e^{-\varphi}/\kappa`$, if the right side is finite. We apply it only with $`\varphi`$ smooth and strictly plurisubharmonic, $`\kappa`$ continuous and $`\omega`$ smooth with compact support.

**(PW)** Let $`F`$ be entire on $`\mathbb C^3`$ with $`|F(\xi)|\le C'(1+|\xi|)^{-4}e^{H_Q(\mathrm{Im}\,\xi)}`$, $`Q`$ compact and convex. Then $`F=\hat\sigma`$ with a continuous function $`\sigma`$ supported in $`Q`$. *Proof.* Let $`\sigma`$ be the inverse transform. If $`t\notin Q`$ there is $`y`$ with $`t\cdot y\gt H_Q(y)`$. Shift the integration to $`\xi+iry`$. This is allowed by the decay, and $`|\sigma(t)|\le C''e^{r(H_Q(y)-t\cdot y)}\to0`$ as $`r\to\infty`$.

Fix a compact convex $`Q_1`$ and $`h_1\in(0,1)`$ with $`Q_1+B_{2h_1}\subset\mathcal T`$, and $`A\ge1`$. For $`n\ge3`$ let

```math
b_n(s)=(An)^3\beta(Ans)\,g_{4n,h_1}(s).
```

It is even, nonnegative, supported in $`B_{h_1}`$, and $`\|b_n\|_1\le1`$.

**Lemma 6.** For $`\xi\in\mathbb C^3`$ with $`|\xi|\ge2An`$, $`|\hat b_n(\xi)|\le C(Anh_1)^3\Big(\dfrac{C_1n}{h_1|\xi|}\Big)^{4n}e^{h_1|\mathrm{Im}\,\xi|}`$ with $`C_1=8\sqrt2e^3`$.

*Proof.* $`\hat b_n(\xi)=(2\pi)^{-3}(An)^3\int\hat\beta(\zeta)\hat g(\xi-An\zeta)d\zeta`$, over real $`|\zeta|\le1`$. For $`\xi'\in\mathbb C^3`$ let $`u`$ be the direction of the larger of $`\mathrm{Re}\,\xi',\mathrm{Im}\,\xi'`$. Then $`|\xi'\cdot u|\ge|\xi'|/\sqrt2`$. Integrate by parts $`4n`$ times along $`u`$ and use Lemma 4: $`|\hat g(\xi')|\le Ch_1^3(4e^3n/h_1)^{4n}(\sqrt2/|\xi'|)^{4n}e^{h_1|\mathrm{Im}\,\xi'|}`$. Here $`|\xi-An\zeta|\ge|\xi|/2`$ and the imaginary part is unchanged. $`\square`$

**Lemma 7 (exact correction).** There are $`\Lambda,n_0`$, depending on $`Q_1,h_1,A`$, such that for $`n\ge n_0`$ the following holds. Let $`\sigma`$ be a real measure on $`Q_1`$ with $`\|\sigma\|\le1`$ that annihilates all $`u\in\ker\Box^n`$ of degree at most $`\Lambda n`$. Then there is a real continuous function $`\sigma'`$ supported in $`\mathcal T`$ that annihilates $`\ker\Box^n`$ and satisfies $`\|\sigma*b_n*b_n-\sigma'\|_{L^1}\le e^{-n}`$.

*Proof.* Let $`\mathsf r=\max_{\mathcal T}|t|`$, $`c_2=1/(e^2\mathsf r)`$, $`F=\hat\sigma=\sum_k(-i)^kP_k/k!`$ with $`P_k(\xi)=\int(\xi\cdot t)^kd\sigma`$. For $`k\le\Lambda n`$ and homogeneous $`u\in\ker\Box^n`$ of degree $`k`$, $`\langle u,P_k\rangle=k!\int u\,d\sigma=0`$. By Section 1, $`P_k=D^nG_k`$. Let $`G=\sum_{k\le\Lambda n}(-i)^kG_k/k!`$, a polynomial, and $`E=F-D^nG`$. For $`|\xi|\le c_2\Lambda n`$, using $`k!\ge(k/e)^k`$,

```math
|E(\xi)|\le\sum_{k\gt \Lambda n}\Big(\frac{e\mathsf r|\xi|}k\Big)^k\le\sum_{k\gt \Lambda n}e^{-k}\le2e^{-\Lambda n}.
```

*Bound for $`G`$.* Let $`|\xi|\le c_2\Lambda n-4n`$. As a function of $`\xi_3`$, $`D`$ has two roots. There is a radius $`\varrho\in[n,4n]`$ such that the circle $`|\zeta-\xi_3|=\varrho`$ has distance at least $`n/2`$ from both, since each root excludes an open interval of radii of length at most $`n`$. On it $`|D|\ge n^2/4`$. By the maximum principle

```math
|G(\xi)|\le(4/n^2)^n\max(|F|+|E|)\le C(4e^{4\mathsf r}/n^2)^ne^{H_{Q_1}(\mathrm{Im}\,\xi)}.\tag{5.1}
```

*The $`\bar\partial`$ problem.* Let $`\Lambda_1\ge2A+1`$ be a large number, chosen at the end, and $`\Lambda=(\Lambda_1+5)/c_2`$. Let $`\vartheta`$ be a smooth function on $`\mathbb C^3`$, equal to $`1`$ for $`|\xi|\le\Lambda_1n`$ and to $`0`$ for $`|\xi|\ge\Lambda_1n+1`$, with $`|\nabla\vartheta|\le C`$. Let $`\omega=G\hat b_n\bar\partial\vartheta`$, and $`\psi(\xi)=2H_{Q_1}(\mathrm{Im}\,\xi)+2h_1|\mathrm{Im}\,\xi|`$, a convex function. By (5.1) and Lemma 6, $`|\omega|\le\varpi e^{\psi/2}`$ with

```math
\varpi=C(Anh_1)^3\Big(\frac{4e^{4\mathsf r}}{n^2}\Big)^n\Big(\frac{C_1}{h_1\Lambda_1}\Big)^{4n}.
```

The weight $`\psi`$ is convex but not smooth, so we first smooth it. Let $`\psi_1`$ be the convolution of $`\psi`$ on $`\mathbb C^3=\mathbb R^6`$ with a smooth radial probability density supported in the unit ball. Then $`\psi_1`$ is smooth and convex, hence plurisubharmonic. Jensen's inequality gives $`\psi\le\psi_1`$, and since $`\psi`$ is Lipschitz, $`\psi_1\le\psi+C`$. The function $`\log(1+|\xi|^2)`$ is smooth with Levi form at least $`(1+|\xi|^2)^{-2}`$. So $`\varphi=\psi_1+\log(1+|\xi|^2)`$ is smooth and strictly plurisubharmonic. Apply (H) with this $`\varphi`$ and $`\kappa=(1+|\xi|^2)^{-2}`$, and replace $`\psi_1`$ by $`\psi`$ at the cost of a constant factor. There is $`u`$ with $`\bar\partial u=\omega`$ and

```math
\int|u|^2e^{-\psi}(1+|\xi|^2)^{-1}\le\int|\omega|^2e^{-\psi}(1+|\xi|^2)\le C\varpi^2(\Lambda_1n)^8.
```

$`u`$ is smooth, by ellipticity. The Bochner-Martinelli formula for $`\chi_1u`$, with a cutoff $`\chi_1`$ that is $`1`$ near $`\xi`$ and supported in the unit ball about $`\xi`$, bounds $`|u(\xi)|`$ by $`C`$ times the supremum of $`|\omega|`$ plus the $`L^2`$ norm of $`u`$ on that ball. (Its kernel is $`O(|\zeta-\xi|^{-5})`$ in real dimension six, and $`\bar\partial\chi_1`$ vanishes near $`\xi`$.) Since $`\psi`$ is Lipschitz,

```math
|u(\xi)|\le C\varpi(\Lambda_1n)^4(1+|\xi|)e^{\psi(\xi)/2}\qquad(\xi\in\mathbb C^3).\tag{5.2}
```

*The corrected function.* $`F_1=\vartheta G\hat b_n-u`$ is entire. Put $`F'=D^nF_1\hat b_n`$. By (5.1), (5.2) and Lemma 6, $`|F'(\xi)|\le C_n(1+|\xi|)^{2n+1-4n}e^{\psi/2+h_1|\mathrm{Im}\,\xi|}`$ and $`2n+1-4n\le-4`$ for $`n\ge3`$. The exponent is $`H_Q(\mathrm{Im}\,\xi)`$ for $`Q=Q_1+B_{2h_1}\subset\mathcal T`$. By (PW), $`F'=\hat\sigma'`$ with $`\sigma'`$ continuous and supported in $`\mathcal T`$. $`F'`$ vanishes to order $`n`$ on real zeros of $`D`$. By Lemma 1(b), $`\sigma'`$ annihilates $`\ker\Box^n`$, and so does its real part, which we take instead of $`\sigma'`$ (the target is real).

*The error.* On real $`\xi`$,

```math
F\hat b_n^2-F'=(F-\vartheta D^nG)\hat b_n^2+D^nu\,\hat b_n .
```

For $`|\xi|\le\Lambda_1n`$ the first term is $`E\hat b_n^2`$, at most $`2e^{-\Lambda n}`$. For $`|\xi|\gt \Lambda_1n`$ it is at most $`4|\hat b_n|^2`$, since $`|D^nG|\le|F|+|E|\le3`$ where $`\vartheta\neq0`$. By Lemma 6 this is at most $`C(Anh_1)^6(C_1n/(h_1|\xi|))^{8n}`$. For the second term and $`|\xi|\le\Lambda_1n`$, (5.2) gives

```math
|D^nu\hat b_n|\le C(\Lambda_1n)^{2n+5}\varpi\le\mathrm{poly}(n)\Big(\frac{C_2}{\Lambda_1^2}\Big)^n,\qquad C_2=4e^{4\mathsf r}C_1^4h_1^{-4}.
```

For $`|\xi|\ge\Lambda_1n`$, Lemma 6 gives in addition the factor $`C(Anh_1)^3(C_1n/(h_1|\xi|))^{4n}`$, and

```math
|\xi|^{2n}\Big(\frac{C_1n}{h_1|\xi|}\Big)^{4n}=(\Lambda_1n)^{2n}\Big(\frac{C_1}{h_1\Lambda_1}\Big)^{4n}\Big(\frac{\Lambda_1n}{|\xi|}\Big)^{2n}.
```

Here $`\mathrm{poly}(n)`$ is a power of $`n`$ times a constant depending on $`\Lambda_1,A,h_1`$. Choose $`\Lambda_1`$ with $`\Lambda_1\ge2A+1`$, $`\Lambda_1\ge eC_1/h_1`$ and $`\Lambda_1^2\ge e^3C_2`$. The constants $`C_1,C_2`$ do not depend on $`\Lambda_1`$. Then the $`L^2(\mathbb R^3)`$ norm of the difference is at most $`\mathrm{poly}(n)e^{-3n}+\mathrm{poly}(n)e^{-\Lambda n}`$. Both functions $`\sigma*b_n*b_n`$ and $`\sigma'`$ live in $`\mathcal T`$, so by Plancherel and Cauchy-Schwarz the $`L^1`$ norm is at most $`e^{-n}`$ for $`n\ge n_0`$. $`\square`$

**Lemma 8 (approximation).** With $`\Lambda,n_0`$ of Lemma 7 and $`n\ge n_0`$: for every $`p\in\ker\Box^n`$, of any degree, with $`|p|\le1`$ on $`\mathcal T`$, there is $`q\in\ker\Box^n`$ of degree at most $`\Lambda n`$ with $`|p*b_n*b_n-q|\le e^{-n}`$ on $`Q_1`$. In particular $`|q|\le2`$ on $`Q_1`$.

*Proof.* Let $`V`$ be the space of $`q\in\ker\Box^n`$ of degree at most $`\Lambda n`$, restricted to $`Q_1`$. By Hahn-Banach and Riesz, the distance from $`p*b_n*b_n`$ to $`V`$ in $`C(Q_1)`$ is the maximum of $`\int p*b_n*b_n\,d\sigma`$ over real $`\sigma`$ on $`Q_1`$ with $`\|\sigma\|\le1`$ that annihilate $`V`$. For such $`\sigma`$ take $`\sigma'`$ from Lemma 7. As $`b_n`$ is even,

```math
\int p*b_n*b_n\,d\sigma=\int p\,(\sigma*b_n*b_n-\sigma')\,dt+\int p\,\sigma'dt\le e^{-n}+0.
```

$`V`$ has finite dimension, so the distance is attained. $`\square`$

## 6. Exact localized measures

Let $`f_j^\sharp,y_j^\sharp,y^\sharp,f_0^\sharp`$ be from Proposition 5, of asymptotic order $`m_j-\lceil\gamma_2m_j\rceil`$. Let $`N=\lfloor\gamma_2m_j/40\rfloor`$ and

```math
\Psi_j(s)=S_N(|s|/3R)^{16}(1-|s|^2/9R^2)^{2N},\qquad\chi_{\alpha,j}(v)=(m_j(v-y_j^\sharp))^\alpha\Psi_j(v-y_j^\sharp),\quad|\alpha|\le4.
```

$`\chi_{\alpha,j}`$ is a polynomial of degree at most $`36N+4\le\lfloor\gamma_2m_j\rfloor`$ for large $`j`$. On $`K`$ we have $`|v-y_j^\sharp|\le2R`$, and

```math
|\chi_{\alpha,j}(v)|\le C_{\gamma_2}(1+m_j|s|)^{-12}e^{-\sqrt{m_j}|s|},\qquad s=v-y_j^\sharp,\tag{6.1}
```

because $`\sqrt{m_j}|s|-2N|s|^2/9R^2\le C_{\gamma_2}`$. Locally uniformly in $`x`$, $`\Psi_j(x/m_j)\to q_0(x)`$, where

```math
q_0(x)=\Big(\frac{\sin(\gamma_2|x|/60R)}{\gamma_2|x|/60R}\Big)^{16}.
```

Let $`n_j=m_j-\lceil\gamma_2m_j\rceil-\lfloor\gamma_2m_j\rfloor`$. Then $`m_j/n_j\to\lambda_*:=1/(1-2\gamma_2)`$. By Lemma 1(c), $`\chi_{\alpha,j}f_j^\sharp`$ has asymptotic order $`n_j`$.

Fix $`r_0\in(0,1/4)`$ and $`A\ge1`$. Let $`\delta(t)=(1-r_0)t`$, $`Q_1=(1-r_0)\mathcal T`$. Since $`0`$ is interior to $`\mathcal T`$ there is $`h_1`$ with $`Q_1+B_{2h_1}\subset\mathcal T`$. Let $`b_n`$ be the kernel of Section 5 for $`Q_1,h_1,A`$. Let $`t_\infty=(1-r_0)^2t(y^\sharp)`$, an interior point of $`Q_1`$. Let $`M_0=(1-r_0)^2Dt(y^\sharp)`$, which is invertible because $`\det Dt=8z`$.

**Proposition 9.** For $`|\alpha|\le4`$ and all large $`j`$ there are measures $`\sigma_j=\sigma_{j,\alpha}`$ on $`(1-r_0/2)\mathcal T`$ that annihilate $`\ker\Box^{n_j}`$ and satisfy, with $`a_0=1/50`$,

```math
\sup_j\int e^{a_0\sqrt{m_j}|t-t_\infty|}d|\sigma_j|\lt \infty.\tag{6.2}
```

With $`F_j(\zeta)=\int e^{-i\zeta\cdot(t-t_\infty)}d\sigma_j(t)`$, locally uniformly in $`\tau\in\mathbb R^3`$,

```math
F_j(m_j\tau)\to\widehat{x^\alpha q_0f_0^\sharp}(M_0^T\tau)\cdot\hat\beta\big((1-r_0)\lambda_*\tau/A\big)^2.\tag{6.3}
```

*Proof.* Let $`m=m_j`$, $`n=n_j`$, $`\sigma=t_*(\chi_{\alpha,j}f_j^\sharp)`$. Take $`\Lambda`$ from Lemma 7. A polynomial $`q\in\ker\Box^n`$ of degree at most $`\Lambda n`$ gives $`q(t(v))\in\mathcal N_n`$ of degree at most $`2\Lambda n`$. So there is $`c\gt 0`$ with $`|\int q\,d\sigma|\le e^{-cm}\sup_{\mathcal T}|q|`$ for large $`j`$. Let $`\sigma^{(1)}=\delta_*\sigma`$, a measure on $`Q_1`$. Let $`p\in\ker\Box^n`$ have any degree, $`|p|\le1`$ on $`\mathcal T`$, and take $`q`$ from Lemma 8. Since $`q\circ\delta\in\ker\Box^n`$ and $`\sup_{\mathcal T}|q\circ\delta|=\sup_{Q_1}|q|\le2`$,

```math
\Big|\int p\,d(\sigma^{(1)}*b_n*b_n)\Big|\le\Big|\int q\circ\delta\,d\sigma\Big|+e^{-n}\|\sigma\|\le2e^{-cm}+Ce^{-n}.
```

So $`p\mapsto\int p\,d(\sigma^{(1)}*b_n*b_n)`$ is a functional on the subspace $`\ker\Box^n`$ of $`C(\mathcal T)`$ with exponentially small norm. By Hahn-Banach and Riesz it is given by a measure $`\varrho_j`$ on $`\mathcal T`$ with $`\|\varrho_j\|\le e^{-c'm}`$. Then $`\sigma^{(2)}=\sigma^{(1)}*b_n*b_n-\varrho_j`$ lives on $`\mathcal T`$ and annihilates $`\ker\Box^n`$. Let $`\sigma_j`$ be the translate of $`\delta_*\sigma^{(2)}`$ by $`t_\infty-(1-r_0)^2t(y_j^\sharp)\to0`$. Dilations and translations preserve $`\ker\Box^n`$. For large $`j`$ the support is in $`(1-r_0/2)\mathcal T`$.

For (6.2): $`|t(v)-t(v')|\le50|v-v'|`$ on $`K`$, so (6.1) bounds the exponential integral of $`\sigma`$ about $`t(y_j^\sharp)`$. For the kernel, $`(1-|s|^2/h_1^2)_+^{4n}\le e^{-4n|s|^2/h_1^2}`$ and $`a_0\sqrt m|s|\le4n|s|^2/h_1^2+a_0^2mh_1^2/16n`$, so $`\int e^{a_0\sqrt m|s|}b_n(s)ds\le C`$. The integral is submultiplicative under convolution and decreases under $`\delta`$. The part $`\varrho_j`$ contributes at most $`e^{-c'm+C\sqrt m}`$.

For (6.3): the centered transform of $`\sigma`$ at $`m(1-r_0)^2\tau`$ is $`\int\chi_{\alpha,j}(v)e^{-i(1-r_0)^2\tau\cdot m(t(v)-t(y_j^\sharp))}df_j^\sharp`$. With $`v=y_j^\sharp+x/m`$ the integrand converges locally uniformly to $`x^\alpha q_0(x)e^{-iM_0^T\tau\cdot x}`$, and it is $`O((1+|x|)^{-12})`$ uniformly. The blow-ups converge vaguely with bounded variation. This gives the first factor. Second, $`\hat b_n(m(1-r_0)\tau)\to\hat\beta((1-r_0)\lambda_*\tau/A)`$, by rescaling. The convergence is locally uniform, because by (6.2) the functions $`F_j(m_j\cdot)`$ are equicontinuous up to $`o(1)`$: they are products of transforms of measures with bounded first moments at scale $`1/m`$, plus $`O(e^{-c'm})`$. $`\square`$

Let $`\mathcal A\subset\mathbb R^3`$ be the open set of $`\tau`$ at which the right side of (6.3) is not zero for some $`|\alpha|\le4`$. Let

```math
G_0(\tau)=\widehat{q_0f_0^\sharp}(M_0^T\tau).
```

Since $`\hat\beta(0)=1`$, for every $`A_0`$ the second factor of (6.3) is nonzero on $`|\tau|\le A_0`$ once $`A`$ is large. The derivatives of $`G_0`$ of order $`i`$ at $`\tau`$ are linear combinations of the first factors with $`|\alpha|=i`$. Hence

```math
|\tau|\le A_0,\ \tau\notin\mathcal A\ \Longrightarrow\ \partial^\alpha G_0(\tau)=0\ \text{ for all }|\alpha|\le4.\tag{6.4}
```

## 7. Transfer to all higher orders

**Proposition 10.** Let $`\tau_0\in\mathcal A`$. There are $`r\gt 0`$ and $`j_0`$ such that for every $`j\ge j_0`$ there are $`c'\gt 0`$ and $`k_0`$ with the following property. For all $`k\ge k_0`$, $`\kappa\in[\frac12,2]`$ and real $`|\tau-\tau_0|\le r/2`$, put $`M=km_j`$ and

```math
V(t)=\exp\big(iM\tau\cdot(t-t_\infty)-\kappa M|t-t_\infty|^2\big).
```

There is a complex measure $`\rho`$ on $`(1-r_0/4)\mathcal T`$ that annihilates $`\ker\Box^{kn_j}`$, with $`\|\rho-V\,dt\|\le e^{-c'M}`$ on $`\mathcal T`$. It depends continuously on $`\tau`$ in total variation.

*Proof.* Choose $`\alpha`$ with nonzero limit in (6.3) at $`\tau_0`$. There are $`c_1,r\gt 0`$ with $`|F_j(m_j\tau)|\ge c_1`$ for real $`|\tau-\tau_0|\le2r`$ and large $`j`$. Let $`C_0\ge1`$ be the supremum in (6.2). Write $`m=m_j`$, $`n=n_j`$, $`\sigma=\sigma_j`$, $`F=F_j`$. All constants except those marked with $`m`$ are independent of $`j`$. For real $`y`$ with $`|y|\le a_1/\sqrt m`$, $`a_1\le a_0/2`$,

```math
|F(m(\tau+iy))-F(m\tau)|\le\int(e^{m|y||t-t_\infty|}-1)d|\sigma|\le a_1\sqrt m\int|t-t_\infty|e^{a_0\sqrt m|t-t_\infty|/2}d|\sigma|\le\frac{2a_1C_0}{a_0}.
```

Choose $`a_1`$ so that this is at most $`c_1/2`$. Then

```math
|F(m\zeta)|\ge c_1/2\quad\text{for }|\mathrm{Re}\,\zeta-\tau_0|\le2r,\ |\mathrm{Im}\,\zeta|\le\varsigma:=a_1/\sqrt m .
```

Let $`\sigma_k`$ be the image of $`\sigma^{\otimes k}`$ under $`(t_1,\dots,t_k)\mapsto\frac1k\sum t_i`$. It lives on the convex set $`(1-r_0/2)\mathcal T`$, $`\|\sigma_k\|\le C_0^k`$, and its transform centered at $`t_\infty`$ is $`F(\xi/k)^k`$. By Lemma 1(b) this vanishes to order $`kn`$ on real zeros of $`D`$. Choose $`\delta_1\gt 0`$ with $`(1-r_0/2)\mathcal T+B_{\delta_1}\subset(1-r_0/4)\mathcal T`$. With $`s=t-t_\infty`$ and $`\hat V`$ the transform centered at $`t_\infty`$,

```math
\hat V(M\zeta)=\Big(\frac\pi{\kappa M}\Big)^{3/2}\exp\Big(-\frac{M(\zeta-\tau)\cdot(\zeta-\tau)}{4\kappa}\Big).
```

Define

```math
c(s)=\Big(\frac M{2\pi}\Big)^3\int_{|\zeta-\tau_0|\le2r}e^{iM\zeta\cdot s}\,\frac{\hat V(M\zeta)}{F(m\zeta)^k}\,d\zeta,\qquad\rho=\sigma_k*\big(c\,1_{B_{\delta_1}}\big).
```

$`\rho`$ lives on $`(1-r_0/4)\mathcal T`$. Its transform is $`F(\xi/k)^k`$ times an entire function. So $`\rho`$ annihilates $`\ker\Box^{kn}`$.

*$`c`$ is small off the center.* Let $`|s|\ge\delta_1`$, $`s`$ bounded. Let $`\chi_2`$ be smooth with $`\chi_2=1`$ on $`|\zeta-\tau_0|\le3r/2`$ and $`\chi_2=0`$ near $`|\zeta-\tau_0|=2r`$, $`0\le\chi_2\le1`$. Replace $`\zeta`$ by $`\zeta+i\varsigma\chi_2(\zeta)s/|s|`$. The integrand is holomorphic in the tube above and the boundary is fixed, so by Stokes' theorem the integral does not change. On the deformed contour $`|F(m\zeta)|^{-k}\le(2/c_1)^k=e^{MC_3/m}`$, $`C_3=\log(2/c_1)`$. Where $`\chi_2=1`$, the other factors are at most $`CM^{-3/2}e^{-M\varsigma\delta_1+M\varsigma^2/4\kappa}`$. Where $`\chi_2\lt 1`$, $`|\mathrm{Re}\,\zeta-\tau|\ge r`$ and they are at most $`CM^{-3/2}e^{-M(r^2-\varsigma^2)/4\kappa}`$. So

```math
|c(s)|\le CM^{3/2}\Big[e^{-M(a_1\delta_1m^{-1/2}-(a_1^2/2+C_3)m^{-1})}+e^{-M(r^2/8-(a_1^2/2+C_3)m^{-1})}\Big].
```

Let $`C_4=\log C_0`$. For $`m=m_j`$ large, both exponents exceed $`M(2c'+C_4/m)`$ with some $`c'=c'(m)\gt 0`$. Since $`C_0^k=e^{MC_4/m}`$, the measure $`\sigma_k*(c\,1_{|s|\ge\delta_1})`$ has on $`\mathcal T`$ total variation at most $`e^{-3c'M/2}`$ for large $`k`$.

*Comparison with $`V`$.* $`\sigma_k*c`$ has centered transform $`\hat V(M\zeta)1_{|\zeta-\tau_0|\le2r}`$. So $`|\sigma_k*c-V|\le(M/2\pi)^3\int_{|\zeta-\tau|\ge r}|\hat V(M\zeta)|d\zeta\le CM^{3/2}e^{-Mr^2/16}`$ pointwise. Decrease $`c'`$ if necessary. Continuity in $`\tau`$ is clear from the formula. $`\square`$

## 8. Rebuilding the limit pair at every large order

Let $`\mu_0,\nu_0,f_0`$ be as in Section 3, translated as in Proposition 5. For $`\eta\gt 0`$ let $`\beta^\eta(x)=\eta^{-3}\beta(x/\eta)`$. Put $`\langle x\rangle=(1+|x|^2)^{1/2}`$.

**Lemma 11.** Let $`\eta,\eta'\in(0,1)`$. One can choose $`\gamma_2\le\eta'`$, the data of Proposition 5, $`r_0`$ and $`A`$ such that there is a real continuous function $`h_0`$ on $`\mathbb R^3`$ with these properties. Its transform is $`\hat h_0=\frac12(\Theta(\tau)+\overline{\Theta(-\tau)})`$, where $`\Theta`$ is continuous with compact support in $`\mathcal A`$. Let $`v_\infty`$ be the point of $`K`$ with $`t(v_\infty)=t_\infty`$, $`z(v_\infty)\gt 0`$, let $`M_\infty=Dt(v_\infty)`$ and $`H(X)=|\det M_\infty|h_0(M_\infty X)`$. Then

```math
\int\langle X\rangle^2\,|H-f_0*\beta^\eta|\,dX\le\eta'.
```

*Proof.* $`\int\langle x\rangle^2|q_0-1|d|f_0|\to0`$ as $`\gamma_2\to0`$, by dominated convergence and (3.1). As $`\langle X\rangle^2\le2\langle x\rangle^2\langle X-x\rangle^2`$, convolution with $`\beta^\eta`$ is bounded in the weighted $`L^1`$ norm. So fix $`\gamma_2`$ with $`\int\langle X\rangle^2|(q_0f_0)*\beta^\eta-f_0*\beta^\eta|\le\eta'/4`$. Next, $`|q_0|\le C_{\gamma_2}\langle x\rangle^{-16}`$ and $`\|f_0^\sharp\|\le2`$. If $`f_0^\sharp\to f_0`$ vaguely then $`(q_0f_0^\sharp)*\beta^\eta\to(q_0f_0)*\beta^\eta`$ pointwise, with a common bound $`C\langle X\rangle^{-10}`$. So with $`\mathcal U`$ small, Proposition 5 gives an $`f_0^\sharp`$ for which these are within $`\eta'/4`$ in the weighted norm. This fixes $`y^\sharp`$. As $`r_0\to0`$, $`v_\infty\to y^\sharp`$ and $`M_\infty^{-1}M_0\to I`$. So for small $`r_0`$, $`H_1=((M_\infty^{-1}M_0)_*(q_0f_0^\sharp))*\beta^\eta`$ is within $`\eta'/4`$ of $`(q_0f_0^\sharp)*\beta^\eta`$. This fixes $`r_0`$ and $`t_\infty`$.

Let $`h_1^*(t)=|\det M_\infty|^{-1}H_1(M_\infty^{-1}t)`$. Its transform is $`g_*(\tau)=G_0(\tau)\widehat{\beta^\eta}(M_\infty^T\tau)`$. It is of class $`C^5`$ and supported in some ball $`|\tau|\le A_0/2`$. Choose $`A`$ for this $`A_0`$ in (6.4). Let $`Z=\mathbb R^3\setminus\mathcal A`$. If $`\tau`$ is in the support of $`g_*`$ and its distance $`d(\tau)`$ to $`Z`$ is at most $`A_0/2`$, the nearest point of $`Z`$ is in $`|\tau|\le A_0`$. There all derivatives of $`g_*`$ of order at most $`4`$ vanish. By Taylor's formula $`|\partial^\alpha g_*(\tau)|\le C\,d(\tau)^{5-|\alpha|}`$ for $`|\alpha|\le4`$. For small $`d_0\gt 0`$ let $`\chi`$ be a smooth function with $`\chi=0`$ where $`d(\tau)\le d_0`$, $`\chi=1`$ where $`d(\tau)\ge2d_0`$ and $`|\partial^\alpha\chi|\le Cd_0^{-|\alpha|}`$. (If $`Z`$ is empty take $`\chi=1`$.) Then $`(1-\chi)g_*`$ has all derivatives of order at most $`4`$ bounded by $`Cd_0`$, on a fixed bounded set. By Plancherel its inverse transform $`g'`$ has $`\int\langle t\rangle^8|g'|^2\le Cd_0^2`$, and by Cauchy-Schwarz $`\int\langle t\rangle^2|g'|\le Cd_0`$, since $`\int\langle t\rangle^{-4}dt\lt \infty`$. Let $`\Theta=\chi g_*`$ and let $`h_0`$ be the real part of its inverse transform. As $`f_0*\beta^\eta`$ and $`h_1^*`$ are real, taking real parts does not increase the error. For small $`d_0`$ the last error is at most $`\eta'/4`$. $`\square`$

Define finite positive measures on $`\mathbb R^3`$

```math
\mathsf M_1=\mu_0*\beta^\eta+(H-f_0*\beta^\eta)_+dX,\qquad\mathsf M_2=\nu_0*\beta^\eta+(H-f_0*\beta^\eta)_-dX .
```

Then $`\mathsf M_1-\mathsf M_2=H\,dX`$. As $`\eta,\eta'\to0`$ they converge to $`\mu_0,\nu_0`$ weakly and with second moments. In Proposition 12 we see that $`\int H=0`$. So both have the same mass $`\mathsf m=1+O(\eta')`$, and

```math
W_2(\mathsf M_1/\mathsf m,\mathsf M_2/\mathsf m)\to W_2(\mu_0,\nu_0)\qquad(\eta,\eta'\to0).\tag{8.1}
```

**Proposition 12.** Fix the choices of Lemma 11. There is $`\kappa_1\gt 0`$ such that for all large integers $`m'`$ there are probabilities $`\mu',\nu'`$ on $`K_{R-\kappa_1}`$ such that $`\mu'-\nu'`$ annihilates $`\mathcal N_{m'}`$ and

```math
\liminf_{m'\to\infty}\lambda_*m'\,W_2(\mu',\nu')\ge W_2(\mathsf M_1/\mathsf m,\mathsf M_2/\mathsf m).
```

*Proof.* Let $`M^*=\lambda_*m'`$. For each $`\tau_i`$ in the support of $`\Theta`$ take $`r_i`$ from Proposition 10. Then choose $`j_i\ge j_0(\tau_i)`$ so large that $`\lambda_*n_{j_i}/m_{j_i}`$ is as close to $`1`$ as needed below. Finitely many balls $`|\tau-\tau_i|\le r_i/8`$ cover the support. Split it into disjoint Borel sets $`E_i`$ inside these balls. Let $`k_i=\lceil m'/n_{j_i}\rceil`$, $`M_i=k_im_{j_i}`$, $`\kappa_i=M^*/M_i`$. As $`m'\to\infty`$, $`\kappa_i\to\lambda_*n_{j_i}/m_{j_i}`$. So for large $`m'`$, $`\kappa_i\in[\frac12,2]`$ and $`|\kappa_i\tau-\tau_i|\le r_i/2`$ for $`\tau\in E_i`$. Let $`\rho_{i,\tau}`$ be the measure of Proposition 10 for $`k_i`$, $`\kappa_i`$ and the frequency $`\kappa_i\tau`$. Its target is $`\exp(iM^*\tau\cdot s-M^*|s|^2)`$, $`s=t-t_\infty`$. It annihilates $`\ker\Box^{k_in_{j_i}}\supset\ker\Box^{m'}`$. Put

```math
\sigma_0'=M^{*3}\,\mathrm{Re}\,(2\pi)^{-3}\sum_i\int_{E_i}\Theta(\tau)\rho_{i,\tau}\,d\tau .
```

This real measure lives on $`\mathcal T_1=(1-r_0/4)\mathcal T`$ and annihilates $`\ker\Box^{m'}`$. For some $`c''\gt 0`$ and all large $`m'`$,

```math
\|\sigma_0'-M^{*3}h_0(M^*s)e^{-M^*|s|^2}dt\|\le e^{-c''m'}\quad\text{on }\mathcal T.\tag{8.2}
```

$`\mathcal T_1`$ is a compact subset of the interior of $`\mathcal T`$. So there $`z(t)=(4+t_3-(t_1^2+t_2^2)/4)^{1/2}\ge z_{\min}\gt 0`$ and $`T\le(R-2\kappa_1)^2`$ for some $`\kappa_1\gt 0`$. Let $`z_\infty=z(v_\infty)`$. Define a measure $`f'`$ on $`K`$ by giving the points $`(w,\pm z(t))`$ over $`t\in\mathcal T_1`$ the weights $`\frac12(1\pm z_\infty/z(t))`$ relative to $`\sigma_0'`$. Then $`t_*f'=\sigma_0'`$ and $`t_*(zf')=z_\infty\sigma_0'`$. Both annihilate $`\ker\Box^{m'}`$. By Lemma 1, $`f'`$ annihilates $`\mathcal N_{m'}`$. In particular $`f'(K)=0`$.

Let $`\Gamma`$ be the inverse of $`t`$ on the upper sheet over $`\mathcal T_1`$, and $`X(t)=M^*(\Gamma(t)-v_\infty)`$. For $`l=1,2`$ let $`\mathsf M_l^*`$ be the image of $`e^{-|X|^2/M^*}1_{|X|\le\kappa_2M^*}\mathsf M_l`$ under $`X\mapsto v_\infty+X/M^*`$, with $`\kappa_2`$ small enough that these points are upper points over $`\mathcal T_1`$. We claim $`\|f'-(\mathsf M_1^*-\mathsf M_2^*)\|\to0`$. By (8.2), up to an exponentially small error $`f'`$ has on the upper sheet density $`M^{*3}h_0(M^*s)e^{-M^*|s|^2}\frac12(1+z_\infty/z)`$ in $`t`$, and $`\frac12(1-z_\infty/z)`$ on the lower sheet. By Lemma 11, $`H`$ and $`h_0`$ are integrable, because $`f_0*\beta^\eta`$ is. Rescale by $`M^*s=\tilde s`$. The weights tend to $`1`$ and $`0`$ locally uniformly and are bounded by a constant. So in the variable $`\tilde s`$ the densities on the two sheets are dominated by $`C|h_0(\tilde s)|`$, and they converge pointwise to $`h_0(\tilde s)`$ and to $`0`$. By dominated convergence the total variation on the lower sheet tends to $`0`$, and on the upper sheet it tends to $`\int|h_0|=\int|H|`$. Let $`u_{m'}(X)`$ be the density on the upper sheet in the variable $`X`$, extended by $`0`$. Since $`M^*s=M_\infty X+O(|X|^2/M^*)`$ and $`h_0`$ is continuous, $`u_{m'}\to|\det M_\infty|h_0(M_\infty X)=H(X)`$ pointwise. We also have $`\int|u_{m'}|\to\int|H|`$. Pointwise convergence and convergence of the $`L^1`$ norms imply $`u_{m'}\to H`$ in $`L^1`$. (Apply Fatou's lemma to $`|u_{m'}|+|H|-|u_{m'}-H|\ge0`$.) In the variable $`X`$ the measure $`\mathsf M_1^*-\mathsf M_2^*`$ is $`e^{-|X|^2/M^*}1_{|X|\le\kappa_2M^*}H\,dX`$, which tends to $`H\,dX`$ in $`L^1`$ by dominated convergence. This proves the claim. It also gives $`\int H=\lim f'(K)=0`$.

Let $`D'=f'-(\mathsf M_1^*-\mathsf M_2^*)`$ and $`\mu'=(\mathsf M_1^*+D'_+)/\mathsf m'`$, $`\nu'=(\mathsf M_2^*+D'_-)/\mathsf m'`$, where $`\mathsf m'`$ is the mass of $`\mathsf M_1^*+D'_+`$. The two masses agree since $`f'(K)=0`$. Then $`\mu'-\nu'=f'/\mathsf m'`$ annihilates $`\mathcal N_{m'}`$. The images of $`\mu',\nu'`$ under $`v\mapsto M^*(v-v_\infty)`$ converge weakly to $`\mathsf M_1/\mathsf m,\mathsf M_2/\mathsf m`$, because $`\|D'\|\to0`$. $`W_2`$ is lower semicontinuous under weak convergence and scales by $`M^*`$. $`\square`$

## 9. Data of exact pairs, positivity and conclusion

**Lemma 13.** Fix $`\kappa_1\in(0,1]`$ and $`A_2\ge1`$. There are $`C'\gt 1`$ and $`m_0'`$ with the following property. Let $`m'\ge m_0'`$, and let $`\mu',\nu'`$ be probabilities on $`K_{R-\kappa_1}`$ such that $`\mu'-\nu'`$ annihilates $`\mathcal N_{m'}`$. Then there are smooth probability densities $`\mu'',\nu''`$ on $`K`$ with

```math
\sup_{a,b,u}|\eta_{\mu''}-\eta_{\nu''}|(u,P_\epsilon(a,b))\le(C'\epsilon)^{m'}\quad(0\lt \epsilon\lt \tfrac14),\qquad W_2(\mu'',\nu'')\ge W_2(\mu',\nu')-\frac C{A_2m'}.
```

*Proof.* Let $`\varkappa_0(s)=I^{-1}(A_2m')^3\beta(A_2m's)g_{m',\kappa_1/2}(s)`$ with $`I`$ such that $`\int\varkappa_0=1`$. $`I\to1`$, so $`I\ge1/2`$ for large $`m'`$. Let $`\varkappa=\varkappa_0*\varkappa_1`$ with a smooth radial probability $`\varkappa_1`$ of radius at most $`\min(\kappa_1/2,1/m')/A_2`$. Let $`\mu''=\mu'*\varkappa`$, $`\nu''=\nu'*\varkappa`$. These are smooth densities on $`K`$. Moving mass by $`\varkappa`$ costs at most $`(\int|s|^2\varkappa)^{1/2}\le C/(A_2m')`$ in $`W_2`$. By Lemma 1(d), $`f''=\mu''-\nu''`$ annihilates $`\mathcal N_{m'}`$. By Lemma 4, $`|(u\cdot\nabla)^{i}\varkappa|\le C(A_2m')^3(D_2m')^{i}`$ for $`i\le m'`$, with $`D_2=2A_2+2e^3/\kappa_1`$, and the same bound with a factor $`2`$ holds for $`f''`$.

For $`|\beta|\lt m'`$, $`\partial_x^\beta|v-x|^{2i}`$ at $`x=e(a)`$ is a combination of $`(v-e(a))^{\beta'}\Phi(|v-e(a)|^2)`$ with $`|\beta'|\le|\beta|`$, so it is in $`\mathcal N_{m'}`$. Hence $`\partial_x^\beta\int|v-x|^{2i}df''=0`$ at $`x=e(a)`$ for all $`i\ge0`$. Now

```math
\eta_{f''}(u,x)=\int_{|y|\gt u}\frac{f''(x+y)}{|y|}dy,\qquad\int|v-x|^{2i}df''=(2i+1)\int_0^{R+2}u^{2i}\eta_{f''}(u,x)du\quad(|x|\le2).
```

One may differentiate under the integrals. So $`\partial_x^\beta\eta_{f''}(\cdot,e(a))`$ is a continuous function of $`u\in[0,R+2]`$ that is orthogonal to all even powers. These span a dense set, so it is zero. (This is the argument of [ZC, Section 7].) The derivatives of $`\eta_{f''}`$ of order $`m'`$ in $`x`$ along a unit vector are, for $`|x|\le2`$, at most $`C(A_2m')^3(D_2m')^{m'}`$. Taylor's formula along the segment from $`e(a)`$ to $`P_\epsilon(a,b)`$, of length $`\epsilon`$, gives the bound

```math
\epsilon^{m'}C(A_2m')^3(D_2m')^{m'}/m'!\le(C'\epsilon)^{m'} .
```

This proves the lemma. $`\square`$

**Lemma 14 (exact pairs of size $`1/m`$).** There is $`c\gt 0`$ such that for every $`m\ge1`$ there are probabilities $`\mu,\nu`$ on $`K_{R-1}`$ such that $`\mu-\nu`$ annihilates $`\mathcal N_m`$ and $`W_2(\mu,\nu)\ge c/m`$.

*Proof.* The construction is the one of [ZC, Sections 8 to 10]. Let $`Q=[-1,1]^3`$ and $`G=\Box^m\prod_i(1-t_i^2)^{4m}`$ on $`Q`$, $`G=0`$ outside. On $`Q`$ we have $`4+t_3-(t_1^2+t_2^2)/4\ge\frac52`$ and $`T=4+t_3\le5`$. So over each $`t\in Q`$ there are two points $`(t_1/2,t_2/2,\pm z(t))`$ of $`K_{R-1}`$ with $`z(t)\gt 0`$. Let $`g`$ be the measure that gives each of the two the weight $`\frac12`$ relative to $`G\,dt`$. Then $`t_*g=G\,dt`$ and $`t_*(zg)=0`$. The product is of class $`C^{4m-1}`$ on $`\mathbb R^3`$ when extended by $`0`$, and $`2m\le4m-1`$. So integration by parts shows that $`G\,dt`$ annihilates $`\ker\Box^m`$, and $`\int G=0`$. By Lemma 1, $`g`$ annihilates $`\mathcal N_m`$. The Fourier transform of $`G`$ is $`(-D)^m`$ times a nonzero entire function, so $`\Gamma:=\|G\|_1\gt 0`$. Since the two sheets are disjoint, $`\|g\|=\Gamma`$.

*Claim.* $`\|\nabla G\|_1\le Cm\,\Gamma`$. Fix $`i`$ and all coordinates except $`t_i=x`$. In $`G`$ at most $`2m`$ derivatives fall on $`(1-x^2)^{4m}`$. So $`G=p(x)=(1-x^2)^{2m}q(x)`$ with a polynomial $`q`$ of degree at most $`4m`$. Let $`I=\int_{-1}^1|p|dx`$. On $`|x|\le\frac12`$ we have $`1-x^2\ge\frac34`$, so $`\int_{-1/2}^{1/2}|q|\le(4/3)^{2m}I`$. The polynomial $`\int_0^xq`$ has degree at most $`4m+1`$ and is at most $`(4/3)^{2m}I`$ on $`[-\frac12,\frac12]`$. By the polynomial growth of Section 1 it is at most $`C^mI`$ for complex $`|x|\le2`$. Cauchy's estimate gives $`|q|\le C_5^mI`$ on $`[-1,1]`$ with some $`C_5\ge1`$. Let $`\delta_2=C_5^{-2/3}`$. Where $`1-x^2\ge\delta_2`$, $`|p|(1-x^2)^{-1/2}\le\delta_2^{-1/2}|p|`$. Where $`1-x^2\lt \delta_2`$, $`|p|(1-x^2)^{-1/2}\le\delta_2^{2m-1/2}C_5^mI\le\delta_2^{3m/2}C_5^mI=I`$. So

```math
\int_0^\pi|p(\cos u)|du=\int_{-1}^1|p|(1-x^2)^{-1/2}dx\le(\delta_2^{-1/2}+2)I .
```

The function $`p(\cos u)`$ is a trigonometric polynomial of degree at most $`8m`$. By Bernstein's inequality in $`L^1`$,

```math
\int_{-1}^1|p'(x)|dx=\int_0^\pi\Big|\frac d{du}p(\cos u)\Big|du\le8m\int_0^\pi|p(\cos u)|du\le Cm\,I .
```

Integrate over the other coordinates. This proves the claim.

*The distance.* $`G`$ is of class $`C^{2m-1}`$, so it is Lipschitz with compact support. Let $`k_h`$ be a smooth even probability density supported in $`B_h`$ with $`\int|\nabla k_h|\le C/h`$, and $`\psi_0=(\mathrm{sgn}\,G)*k_h`$. Then $`|\nabla\psi_0|\le C/h`$ and

```math
\int\psi_0G\,dt=\int\mathrm{sgn}(G)\,(G*k_h)\,dt\ge\Gamma-\|G*k_h-G\|_1\ge\Gamma-h\|\nabla G\|_1\ge\Gamma/2
```

for $`h=c_6/m`$ with a small $`c_6\gt 0`$. Let $`\mu=2g_+/\Gamma`$ and $`\nu=2g_-/\Gamma`$, which are probabilities because $`g(K)=0`$. The function $`\psi_0(t(v))`$ has Lipschitz constant at most $`50C/h`$ on $`K`$, since $`|t(v)-t(v')|\le50|v-v'|`$ there. Its integral against $`\mu-\nu=2g/\Gamma`$ is at least $`1`$. So $`W_2(\mu,\nu)\ge W_1(\mu,\nu)\ge h/(50C)`$. $`\square`$

**Lemma 15 (choice of the order).** Let $`\kappa_1\in(0,1]`$ and $`\mathcal L\ge0`$. Suppose that for all large $`m'`$ there are probabilities $`\mu'_{m'},\nu'_{m'}`$ on $`K_{R-\kappa_1}`$ whose difference annihilates $`\mathcal N_{m'}`$, with $`\liminf m'W_2(\mu'_{m'},\nu'_{m'})\ge\mathcal L`$. Then $`L^-\ge\mathcal L`$ and $`\liminf mA_m\ge\mathcal L`$.

*Proof.* The second statement follows from the definition of $`A_m`$. For the first fix $`A_2\ge1`$ and take $`C'`$ from Lemma 13. Let $`(\epsilon,B)`$ be any joint sequence and $`\ell=\log(1/\epsilon)`$. For $`\ell\gt \log C'`$ put $`m'=\lceil B\ell/(\ell-\log C')\rceil`$. Then $`(C'\epsilon)^{m'}\le\epsilon^B`$, $`m'\to\infty`$ and $`m'/B\to1`$. The pair $`\mu'',\nu''`$ of Lemma 13 is admissible for $`\Omega(\epsilon,B)`$, so

```math
\liminf B\,\Omega(\epsilon,B)\ge\liminf m'W_2(\mu'',\nu'')\ge\mathcal L-C/A_2 .
```

The left side does not depend on $`A_2`$. Let $`A_2\to\infty`$. $`\square`$

**Proposition 16.** Let $`m_j\to\infty`$, let $`(\mu_j,\nu_j)`$ be probability pairs on $`K`$ whose differences have strong asymptotic order $`m_j`$, and let $`\liminf m_jW_2(\mu_j,\nu_j)\ge\lambda_0\gt 0`$. Then $`L^-\ge\lambda_0`$ and $`\liminf mA_m\ge\lambda_0`$.

*Proof.* Let $`\gamma\in(0,1/4)`$ and $`\theta\in(0,1)`$ with $`C_\gamma\theta\lt \lambda_0^2`$. By Lemma 3 and (3.1) there are $`\mu_0,\nu_0`$ with

```math
W_2(\mu_0,\nu_0)^2\ge(1-\gamma)^2(\lambda_0^2-C_\gamma\theta).\tag{9.1}
```

Fix $`\eta,\eta'`$ and use Lemma 11 and Proposition 12. (We may decrease $`\kappa_1`$ to at most $`1`$.) They give pairs as in Lemma 15 with $`\mathcal L=(1-2\gamma_2)W_2(\mathsf M_1/\mathsf m,\mathsf M_2/\mathsf m)`$, because $`1/\lambda_*=1-2\gamma_2`$. So $`L^-`$ and $`\liminf mA_m`$ are at least this $`\mathcal L`$. They do not depend on the choices. Let $`\eta,\eta'\to0`$, so that $`\gamma_2\to0`$, and use (8.1). Both are at least $`W_2(\mu_0,\nu_0)`$. Then let $`\theta\to0`$ and after that $`\gamma\to0`$ in (9.1). $`\square`$

**Conclusion.** *Finiteness.* Choose $`(\epsilon_j,B_j)`$ joint with $`B_j\Omega(\epsilon_j,B_j)\to L^+\in[0,\infty]`$, and admissible pairs with $`W_2(\mu_j,\nu_j)\ge(1-1/j)\Omega(\epsilon_j,B_j)`$. Let $`\gamma\in(0,1/4)`$. By Lemma 2 the differences have strong asymptotic order $`m_j=\lfloor(1-\gamma)B_j\rfloor`$, and $`m_jW_2(\mu_j,\nu_j)\to(1-\gamma)L^+`$. If $`L^+=\infty`$ this contradicts the bound $`\sup_j\lambda_j\lt \infty`$ of Lemma 3. So $`L^+\lt \infty`$.

*Positivity.* Lemma 14 and Lemma 15 with $`\kappa_1=1`$ and $`\mathcal L=c`$ give $`L^-\ge c\gt 0`$ and $`\liminf mA_m\ge c`$.

*The joint limit.* $`L^+\ge L^-\gt 0`$. Proposition 16 for the pairs above gives $`L^-\ge(1-\gamma)L^+`$ and $`\liminf mA_m\ge(1-\gamma)L^+`$ for every $`\gamma\in(0,1/4)`$. So $`L^-=L^+=:L`$ and $`\liminf mA_m\ge L`$.

*The hierarchy.* Take $`m_j\to\infty`$ with $`m_jA_{m_j}\to\limsup mA_m`$, which is positive, and pairs in the definition of $`A_{m_j}`$ with $`W_2\ge(1-1/j)A_{m_j}`$. Their differences annihilate $`\mathcal N_{m_j}`$, so they have strong asymptotic order $`m_j`$. By Lemma 3 the limit is finite. Proposition 16 gives $`L=L^-\ge\limsup mA_m`$. So $`\lim mA_m=L`$. $`\blacksquare`$

## 10. Remarks

1. No rate of convergence and no value of $`L`$ is obtained. The proof uses compactness several times. Theorem 1 of [ZC] gives in addition $`L\le\sqrt2\,\pi R`$.
2. $`A_m`$ does not depend on the tilt $`s=2/5`$. So $`L`$ depends on $`R`$ only.
3. The uniformity in the two limits enters at two places. In Lemma 2 every loss except powers of $`1/\epsilon`$ is $`e^{O(B)+o(H)}`$. In Lemma 13 the constant $`C'`$ does not depend on $`m'`$.

## References

- [ZC] X. Zhang and Z. Cui, Dark matter velocity resolution from annual and daily modulation, https://github.com/DelicateNorman/annual-daily-velocity-resolution (commit d6d5c84).
- [Co] A. Cohen, Fractal uncertainty in higher dimensions, arXiv:2305.05022, Theorem 5.1, which quotes L. Hörmander.
