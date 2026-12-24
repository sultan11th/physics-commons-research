# In a pure point phase at r = d = 3 the fractional moments exceed the order of the hopping by an unbounded factor

## 0. Setting and results

$`V_x`$, $`x\in\mathbb Z^3`$, are i.i.d. uniform on $`[-1,1]`$. $`K(n)=(|n|^2-3n_3^2)/|n|^5`$ for $`n\ne0`$ and $`K(0)=0`$.
$`(Tu)(x)=\sum_yK(x-y)u(y)`$ and $`H=V+\lambda T`$ on $`\ell^2(\mathbb Z^3)`$ with a fixed real $`\lambda\neq0`$.
For $`\mathrm{Im} z\gt 0`$ put $`G_z=(H-z)^{-1}`$. $`H`$ is real and symmetric, so $`G_z(x,y)=G_z(y,x)`$.
$`P_Y(E)=\frac1\pi\frac{Y}{E^2+Y^2}`$ is the Poisson kernel. The letter $`K`$ always denotes the kernel. Scales are $`R=2^k`$, and $`m`$ is the largest scale index in use.

For $`R=2^k`$, $`k\ge2`$, let $`A_R=\{y: R\le y_1\le 5R/4,\ |y_2|\le R,\ |y_3|\le R/3\}`$. Write $`\mathrm{Av}_{y}`$ for the average over $`y\in A_R`$.

**Theorem 1.** Let $`\lambda\ne0`$ and suppose that $`H`$ has pure point spectrum almost surely. Then there are $`c\gt 0`$, $`C\lt \infty`$, $`Y\geq1`$,
$`k_0`$ and $`m_0`$, depending only on $`\lambda`$ (they come from monotone convergence and are not effective), with the following property. For every $`m\ge m_0`$ there is a set $`B_m\subset\{1,\dots,m\}`$ with at most
$`Cm^{3/4}`$ elements, such that for all $`k\in\{k_0,\dots,m\}\setminus B_m`$, with $`R=2^k`$ and $`\eta=2^{-4m}`$,

```math
\mathrm{Av}_{y}\,\mathbb E\int\log^+\!\big(R^3|G_{E+i\eta}(0,y)|\big)\,P_Y(E)\,dE\ \ge\ c\log m-C .
```

**Corollary 2 (fractional moments).** Under the same hypothesis, for each $`s\in(0,1)`$ and the same $`m,k,R,\eta`$,

```math
\mathrm{Av}_y\,\mathbb E\int(R^3|G_{E+i\eta}(0,y)|)^sP_Y(E)\,dE\ge e^{-sC}m^{cs}-1 .
```

**Corollary 3 (the fractional-moment bound of the order of the hopping fails in a pure point phase).** Let $`\lambda\neq0`$. Suppose that for some $`s\in(0,1)`$, some $`C'\lt \infty`$ and a set of integers $`k`$ of positive upper density

```math
\sup_{0\lt \eta\le1}\mathrm{Av}_y\,\mathbb E\int(R^3|G_{E+i\eta}(0,y)|)^s\,P_1(E)\,dE\le C' ,\qquad R=2^k .
```

Then almost surely $`H`$ does not have pure point spectrum. In particular this holds if $`\mathbb E|G_z(0,y)|^s\le C|y|^{-3s}`$ for all $`y\ne0`$ and all $`z`$ with $`0\lt \mathrm{Im}z\le1`$.

The last bound is the fractional-moment bound in the style of Aizenman and Molchanov, with the decay of the hopping itself. So at $`r=d=3`$ this bound and pure point spectrum exclude each other, at every coupling.

*What is not proved.* Corollary 3 is not offered as a route to delocalization. Its hypothesis is expected to fail at every $`\lambda\neq0`$, in every phase. The second-order term of $`R^3G(0,y)`$ is $`\lambda^2\sum_wR^3K(w)K(y-w)/((V_0-z)(V_w-z)(V_y-z))`$, a sum of independent terms with tails of index one. For $`y=(R,0,0)`$ the sum of the weights $`R^3|K(w)K(y-w)|`$ over $`w\in[-2R,3R]\times[-2R,2R]^2`$ is 30.0, 43.0, 56.4 and 69.8 for $`R=4,8,16,32`$, which grows like $`19\log R`$. So chains of three sites are expected to give moments of order $`s`$ a factor $`(\log R)^s`$. This is a heuristic, because higher orders are not controlled.
The question of the problem stays open.

*Generality.* The proof uses only these facts about $`K`$ (in dimension $`d`$, with 3 replaced by $`d`$): $`K`$ is real and even, $`K(0)=0`$, $`T`$ is bounded,
$`|K(n)|\le C|n|^{-d}`$, and $`|K|\ge c_0R^{-d}`$ on a subset $`A_R`$ of $`\{R\le|y|\le2R\}`$ with at least $`c_0R^d`$ points, for all large $`R=2^k`$. (Lemma 9 is written for boxes. For general $`A_R`$ see the remark after it.)
It does not apply to $`|n|^{-d}`$ itself, because then $`T`$ is unbounded. It does not apply to $`r\gt d`$, because then the lower bound on $`A_R`$ fails.

## 1. Facts on the kernel

**Lemma 1.** (a) On $`A_R`$: $`R\le|y|\le2R`$, $`K(y)\ge\frac1{12}R^{-3}`$, and $`|A_R|\ge R^3/4`$. (b) $`|K(n)|\le2|n|^{-3}`$. (c) $`T`$ is bounded.

*Proof.* (a) $`|y|\ge y_1\ge R`$ and $`|y|^2\le(25/16+1+1/9)R^2\lt 4R^2`$. Also $`y_3^2\le R^2/9\le|y|^2/9`$, so $`K(y)\ge\frac23|y|^{-3}\ge\frac1{12}R^{-3}`$.
The number of values of $`y_1`$ is $`R/4+1`$, of $`y_2`$ is $`2R+1`$, of $`y_3`$ is $`2\lfloor R/3\rfloor+1\ge(2R-1)/3\ge7R/12`$ for $`R\ge4`$. The product is at
least $`\frac R4\cdot2R\cdot\frac{7R}{12}\ge R^3/4`$.
(b) $`-2|n|^2\le|n|^2-3n_3^2\le|n|^2`$.
(c) It is enough to bound the truncated symbols $`\sigma_L(\xi)=\sum_{0\lt |n|\le L}K(n)e^{in\cdot\xi}`$ uniformly in $`L`$ and $`\xi\in[-\pi,\pi]^3\setminus\{0\}`$, because the truncated operators
converge to $`T`$ on finitely supported vectors. By permuting coordinates, $`\sum_{|n|=\rho}(|n|^2-3n_3^2)=0`$ for every $`\rho`$. Let $`N=\min(L,1/|\xi|)`$. $`K`$ is even, so the part $`|n|\le N`$ equals
$`\sum_{0\lt |n|\le N}K(n)(\cos n\cdot\xi-1)`$, which is at most $`\sum_{0\lt |n|\le N}|n|^{-3}|n|^2|\xi|^2\le CN^2|\xi|^2\le C`$. If $`N\lt L`$, let $`S=\sum_{N\lt |n|\le L}K(n)e^{in\cdot\xi}`$ and
choose $`j`$ with $`|\xi_j|\ge|\xi|/\sqrt3`$. In $`(e^{i\xi_j}-1)S=\sum_n[K(n-e_j)1_{N\lt |n-e_j|\le L}-K(n)1_{N\lt |n|\le L}]e^{in\cdot\xi}`$ the terms with both indicators equal to one
are at most $`C|n|^{-4}`$ and sum to at most $`C/\max(N,1)`$. The other terms lie within distance 1 of the spheres of radius $`N`$ and $`L`$ and sum to at most $`C/\max(N,1)`$ as well. Since
$`|e^{i\xi_j}-1|\ge\frac2\pi|\xi_j|\ge c|\xi|`$ and $`|\xi|\max(N,1)\ge1`$, $`|S|\le C`$. $`\square`$

Put $`h=1+|\lambda|\|T\|`$, so $`\|H\|\le h`$.

## 2. The value high above the axis

For a random operator $`A`$ whose law is invariant under translations, with $`A(x,y)=A(y,x)`$, let $`a_A(R)^2=\mathbb E\sum_{|y|\ge R}|A(0,y)|^2`$ for real $`R\gt 0`$.

**Lemma 2.** Let $`A,B`$ be polynomials in $`H`$. Then $`a_{AB}(R)\le\|B\|_\infty a_A(R/4)+C_\varphi\|A\|_\infty a_B(R/2)`$, where $`\|\cdot\|_\infty`$ is the essential supremum of the operator norm and
$`C_\varphi`$ is an absolute constant.

*Proof.* Fix a smooth even $`\varphi:\mathbb R^3\to[0,1]`$ with $`\varphi=1`$ on $`|\xi|\le1/4`$ and $`\varphi=0`$ for $`|\xi|\ge1/2`$. Let $`A^n(x,y)=\varphi((x-y)/R)A(x,y)`$ and $`A^f=A-A^n`$. Writing $`\varphi`$ as a
Fourier integral shows that $`A^n`$ is an average of the operators $`e^{-ip\cdot x/R}Ae^{ip\cdot x/R}`$ against $`(2\pi)^{-3}\hat\varphi(p)dp`$. So $`\|A^n\|\le C_\varphi\|A\|`$ with $`C_\varphi=(2\pi)^{-3}\|\hat\varphi\|_1`$.
Now $`AB=A^fB+A^nB`$. First, $`\sum_y|(A^fB)(0,y)|^2\le\|B\|^2\sum_a|A^f(0,a)|^2\le\|B\|^2\sum_{|a|\ge R/4}|A(0,a)|^2`$.
Second, if $`|y|\ge R`$ and $`A^n(0,a)\neq0`$, then $`|a|\le R/2`$ and $`|y-a|\ge R/2`$. So $`(A^nB)(0,y)=(A^nB^F)(0,y)`$ with $`B^F(a,y)=B(a,y)1_{|a-y|\ge R/2}`$. By translation invariance of the law,
$`\mathbb E\sum_y|(A^nB^F)(0,y)|^2=\mathbb E\sum_y|(A^nB^F)(y,0)|^2=\mathbb E\|A^nB^F\delta_0\|^2\le C_\varphi^2\|A\|_\infty^2\,\mathbb E\|B^F\delta_0\|^2=C_\varphi^2\|A\|_\infty^2a_B(R/2)^2`$.
The triangle inequality in $`L^2`$ finishes the proof. $`\square`$

**Lemma 3.** There is $`C_2\ge1`$ with $`a_{H^n}(R)\le C_2^nR^{-3/2}`$ for all $`n\ge1`$ and $`R\gt 0`$.

*Proof.* Let $`\alpha_n=\sup_{R\gt 0}R^{3/2}a_{H^n}(R)`$. For $`n=1`$, $`a_H(R)^2=\lambda^2\sum_{|y|\ge R,\,y\neq0}K(y)^2\le C\lambda^2R^{-3}`$ for $`R\ge1`$, and it is constant for $`0\lt R\le1`$. So $`\alpha_1\lt \infty`$.
Lemma 2 with $`A=H`$ and $`B=H^n`$ gives $`\alpha_{n+1}\le8h^n\alpha_1+2^{3/2}C_\varphi h\,\alpha_n`$. Induction gives a geometric bound. $`\square`$

**Lemma 4.** There are $`Y_0`$ and $`C_4`$ such that for $`Y\ge Y_0`$, $`0\lt \eta\le1`$ and $`R=2^k\ge4`$,

```math
\mathrm{Av}_y\,\mathbb P\Big(R^3|G_{i(Y+\eta)}(0,y)|\lt \frac{|\lambda|}{96Y^2}\Big)\le\frac{C_4}{Y^2}.
```

*Proof.* Let $`z=i(Y+\eta)`$ and $`Y\ge2C_2+2h`$. Then $`G_z=-\sum_{n\ge0}H^nz^{-n-1}`$. For $`y\neq0`$, $`G_z(0,y)=-\lambda K(y)z^{-2}-r(y)`$ with $`r=\sum_{n\ge2}H^n(0,y)z^{-n-1}`$.
By Lemma 3, $`(\mathbb E\sum_{|y|\ge R}|r(y)|^2)^{1/2}\le\sum_{n\ge2}C_2^nY^{-n-1}R^{-3/2}\le2C_2^2Y^{-3}R^{-3/2}`$. As $`|A_R|\ge R^3/4`$, $`\mathrm{Av}_y\mathbb E\,R^6|r(y)|^2\le16C_2^4Y^{-6}`$.
By Lemma 1 and $`(Y+\eta)^2\le4Y^2`$ the main term satisfies $`R^3|\lambda K(y)z^{-2}|\ge|\lambda|/(48Y^2)`$. The event forces $`R^3|r(y)|\ge|\lambda|/(96Y^2)`$.
Chebyshev's inequality gives the claim. $`\square`$

## 3. Removing one site

Fix $`z=E+i\eta`$, $`\eta\gt 0`$, and a site $`y`$. Write $`G=G_z`$. Since $`\mathrm{Im}\,G(y,y)\gt 0`$, we can define

```math
c_y=V_y-\frac1{G(y,y)},\quad w^{(y)}=\frac{G(y,\cdot)}{G(y,y)},\quad W_y=\|w^{(y)}\|^2,\quad b_y=\frac{G(0,y)}{G(y,y)},\quad u=G(0,\cdot),\quad u^{(y)}=u-u(y)w^{(y)}\ (y\ne0).
```

**Lemma 5.** (a) $`c_y,w^{(y)},W_y,b_y,u^{(y)}`$ do not depend on $`V_y`$. (b) $`u(y)=b_y/(V_y-c_y)`$. (c) $`\mathrm{Im}\,c_y=\eta W_y`$.
(d) For fixed $`E`$ and $`\omega`$, $`W_y(E+i\eta)`$ and $`\|G_{E+i\eta}\delta_0\|`$ do not decrease when $`\eta`$ decreases.

*Proof.* Let $`H'`$ be $`H`$ with $`V_y`$ replaced by $`V_y+t`$, and $`G'`$ its resolvent. The resolvent identity gives $`G'=G-\frac{t}{1+tG(y,y)}G\delta_y\delta_y^{T}G`$. So $`G'(y,\cdot)=G(y,\cdot)/(1+tG(y,y))`$. This gives
$`1/G'(y,y)=1/G(y,y)+t`$ and the invariance of $`c_y`$, $`w^{(y)}`$, $`W_y`$ and $`b_y`$. Next, $`u'=u-\frac{t\,G(0,y)}{1+tG(y,y)}G(y,\cdot)`$. The two vectors $`u-u(y)w^{(y)}`$ and $`u'-u'(y)w^{(y)}`$ differ by a multiple of $`w^{(y)}`$
and both vanish at $`y`$, where $`w^{(y)}(y)=1`$. So they are equal. (b) follows from the definitions. (c) $`\mathrm{Im}\,c_y=\mathrm{Im}\,G(y,y)/|G(y,y)|^2`$ and $`\mathrm{Im}\,G(y,y)=\eta\|G(y,\cdot)\|^2`$.
(d) $`\|G_{E+i\eta}\delta_0\|^2=\int d\mu_{00}(t)/((t-E)^2+\eta^2)`$. For $`W_y`$: let $`\hat H`$ be the restriction of $`H`$ to $`\ell^2(\mathbb Z^3\setminus\{y\})`$ and $`\tau=\lambda K(\cdot-y)`$. The equation $`(H-z)G\delta_y=\delta_y`$ gives
$`w^{(y)}=-(\hat H-z)^{-1}\tau`$ off $`y`$. So $`W_y=1+\|(\hat H-z)^{-1}\tau\|^2`$, which has the same monotonicity. $`\square`$

**Lemma 6 (counting resonances).** Let $`M\ge1`$, $`0\lt \delta\lt 1`$, $`\eta\gt 0`$, and let $`\mathcal E_y`$ be the event $`\{W_y\le M,\ |\mathrm{Re}\,c_y|\le1-\delta,\ \|u^{(y)}\|\le M\}`$ at $`z=E+i\eta`$. Then

```math
\sum_{y\ne0}\mathbb E\big[|b_y|\,1_{\mathcal E_y}1(2\eta M\le|b_y|\le\delta)\big]\le 40M^2 .
```

*Proof.* The event $`\mathcal E_y'=\mathcal E_y\cap\{2\eta M\le|b_y|\le\delta\}`$ does not depend on $`V_y`$. Let $`J_y`$ be the set of $`v`$ with $`\frac12|b_y|\le|v-\mathrm{Re}\,c_y|\le|b_y|`$. On $`\mathcal E_y'`$ it lies in $`[-1,1]`$ and has length $`|b_y|`$, so
$`\mathbb P(V_y\in J_y\,|\,V_x,x\ne y)=|b_y|/2`$. On $`\mathcal E'_y\cap\{V_y\in J_y\}`$ we have $`\mathrm{Im}\,c_y=\eta W_y\le\frac12|b_y|`$. So $`|u(y)|=|b_y|/|V_y-c_y|`$ lies in $`[(5/4)^{-1/2},2]`$, and
$`\|u\|\le\|u^{(y)}\|+|u(y)|\sqrt{W_y}\le M+2\sqrt M\le3M`$. The number of $`y`$ with $`|u(y)|^2\ge4/5`$ is at most $`\frac54\|u\|^2`$. So
$`\frac12\sum_y\mathbb E[|b_y|1_{\mathcal E_y'}]\le\mathbb E\big[\#\{y:|u(y)|^2\ge4/5\}1(\|u\|\le3M)\big]\le\frac{45}4M^2`$, and $`\frac{45}{2}M^2\le40M^2`$. $`\square`$

## 4. Consequences of pure point spectrum

From here on $`H`$ has pure point spectrum almost surely.

**Lemma 7.** For almost every $`E`$ the following holds almost surely. The limit $`a=c_0(E+i0)`$ exists, is real and $`|a|\ne1`$. If $`|a|\lt 1`$, then $`\sup_{\eta\gt 0}W_0(E+i\eta)\lt \infty`$ and
$`\sup_{\eta\gt 0}\|G_{E+i\eta}\delta_0\|\lt \infty`$.

*Proof.* By Fubini's theorem we may fix $`(V_x)_{x\ne0}`$ outside a null set and prove the claim for almost every $`E`$ and almost every $`V_0`$. Let $`H_v`$ be $`H`$ with $`V_0=v`$ and $`\mu_v`$ its spectral measure for $`\delta_0`$. For almost
every $`v\in[-1,1]`$, $`\mu_v`$ is purely atomic. Let $`g(z)=\langle\delta_0,(H_0-z)^{-1}\delta_0\rangle`$. By Lemma 5, $`c_0(z)=-1/g(z)`$, and $`\langle\delta_0,(H_v-z)^{-1}\delta_0\rangle=1/(v-c_0(z))`$.
$`c_0`$ is analytic with $`\mathrm{Im}\,c_0\gt 0`$. So for almost every $`E`$ the limits $`g(E+i0)`$ and $`a=c_0(E+i0)`$ exist, are finite, and differ from $`0`$ and from $`\pm1`$ respectively. (A function with positive imaginary part
has finite and nonzero boundary values almost everywhere. Apply this to $`g`$ and to $`c_0\mp1`$.)
Let $`S(E)=\sup_{\eta\gt 0}\|(H_0-E-i\eta)^{-1}\delta_0\|^2=\int d\mu_0(t)/(t-E)^2`$ and $`N=\{E:S(E)=\infty\}`$.

(i) No $`E\in N`$ is an atom of $`\mu_v`$ for $`v\ne0`$. Let $`H_v\psi=E\psi`$ with $`\psi(0)\neq0`$. Then $`(H_0-E)\psi=-v\psi(0)\delta_0`$. So $`\delta_0=(H_0-E)\phi`$ with $`\phi\in\ell^2`$, and
$`d\mu_0(t)=(t-E)^2d\mu_\phi(t)`$, where $`\mu_\phi`$ is the spectral measure of $`\phi`$ for $`H_0`$. In particular $`\mu_0(\{E\})=0`$ and $`S(E)\le\|\phi\|^2\lt \infty`$. So $`E\notin N`$.

(ii) So $`\mu_v(N)=0`$ for almost every $`v\in[-1,1]`$, and $`\bar\mu(N)=0`$ for $`\bar\mu=\int_{-1}^1\mu_vdv`$.

(iii) The Poisson integral of $`\bar\mu`$ at $`E+i\eta`$ is $`\frac1\pi\int_{-1}^1\mathrm{Im}\frac{1}{v-c_0(E+i\eta)}dv\le1`$. So $`\bar\mu`$ is absolutely continuous, and its density is almost everywhere the limit as $`\eta\to0`$. The limit is positive
if $`\mathrm{Im}\,a\gt 0`$, and it equals 1 if $`a`$ is real with $`|a|\lt 1`$. By (ii), almost every $`E`$ with $`\mathrm{Im}\,a\gt 0`$ or $`|a|\lt 1`$ satisfies $`S(E)\lt \infty`$.

(iv) If $`S(E)\lt \infty`$ then $`\mathrm{Im}\,g(E+i\eta)\le\eta S(E)\to0`$. So $`g(E+i0)`$ and $`a`$ are real. Hence $`\mathrm{Im}\,a\gt 0`$ happens only on a null set of $`E`$.
Let $`a`$ be real with $`|a|\lt 1`$ and $`S(E)\lt \infty`$. By Lemma 5, $`W_0`$ does not depend on $`V_0`$. So $`W_0(E+i\eta)=\|(H_0-E-i\eta)^{-1}\delta_0\|^2/|g(E+i\eta)|^2`$ stays bounded as $`\eta\to0`$, and by monotonicity its supremum is finite.
Finally $`\|G_{E+i\eta}\delta_0\|^2=W_0/|V_0-c_0(E+i\eta)|^2`$ has a finite limit if $`V_0\ne a`$, which holds for almost every $`V_0`$. By monotonicity the supremum over $`\eta`$ is this limit. $`\square`$

Let $`J=[-h-1,h+1]`$ and $`|J|=2h+2`$.

**Lemma 8.** $`\int_J\mathbb P(|c_0(E+i0)|\lt 1)\,dE\ge2`$.

*Proof.* $`\int_{\mathbb R}\mathbb E\,\mathrm{Im}\,G_{E+i\eta}(0,0)dE=\pi`$. The part outside $`J`$ is at most $`\int_{|E|\gt h+1}\eta(|E|-h)^{-2}dE=2\eta`$. With $`c_0(E+i\eta)=\alpha+i\beta`$, $`\beta\gt 0`$, averaging over $`V_0`$ alone gives
$`\frac12\int_{-1}^1\frac{\beta\,dv}{(v-\alpha)^2+\beta^2}\le\frac\pi2`$. By Lemma 7, for almost every $`E`$, almost surely $`\beta\to0`$ and $`\alpha\to a`$ with $`|a|\neq1`$. Then this average tends to $`\frac\pi2`$ if $`|a|\lt 1`$ and to $`0`$ if $`|a|\gt 1`$.
Dominated convergence on $`J`$ gives $`\pi=\frac\pi2\int_J\mathbb P(|a|\lt 1)dE`$. $`\square`$

For $`M\ge1`$, $`0\lt \delta\lt 1`$ and $`0\lt \eta_0\le1`$ let $`g_y(E)`$ be the event

```math
\sup_{\eta\gt 0}W_y(E+i\eta)\le M,\quad \sup_{\eta\gt 0}\|G_{E+i\eta}\delta_y\|\le M/2,\quad \sup_{0\lt \eta\le\eta_0}|\mathrm{Re}\,c_y(E+i\eta)|\le1-\delta .
```

By Lemmas 7 and 8 and monotone convergence we can fix $`M,\delta,\eta_0`$, depending only on $`\lambda`$, with $`\int_J\mathbb P(g_0(E))dE\ge1`$. By the Cauchy-Schwarz inequality

```math
2\kappa:=\int_J\mathbb P(g_0(E))^2dE\ge1/|J|\gt 0 .
```

**Lemma 9.** $`\int_J\mathrm{Av}_y\,\mathbb P(g_0(E)\cap g_y(E))\,dE\to2\kappa`$ as $`R=2^k\to\infty`$.

*Proof.* $`g_y(E)`$ is the translate of $`g_0(E)`$ by $`y`$, and $`A_R`$ is the set of lattice points of a box whose three sides tend to infinity. By von Neumann's mean ergodic theorem (the convergence is uniform in the position of the box, since a
translation is an isometry of $`L^2`$) and the ergodicity of the i.i.d. field, $`\mathrm{Av}_y1_{g_y(E)}\to\mathbb P(g_0(E))`$ in $`L^2(\mathbb P)`$. Multiply by $`1_{g_0(E)}`$, take expectations, and use dominated convergence in $`E`$. $`\square`$

*Remark (general sets).* If $`A_R`$ is any set of lattice points with $`|A_R|\to\infty`$, the lemma still holds. The covariance of $`1_{g_y(E)}`$ and $`1_{g_{y'}(E)}`$ depends only on $`y-y'`$ and tends to 0 as $`|y-y'|\to\infty`$, because the i.i.d. field is mixing.
So the variance of $`\mathrm{Av}_y1_{g_y(E)}`$ tends to 0.

## 5. The Green function is small at many pairs

Fix $`m`$ and $`\eta=2^{-4m}\le\eta_0`$. All quantities are at $`z=E+i\eta`$, with $`E\in J`$. The sets $`A_{2^k}`$ are disjoint for different $`k`$, because $`2^k\le y_1\le\frac54 2^k`$. Let

```math
\beta_k=\int_J\sum_{y\in A_{2^k}}\mathbb E\big[|b_y|1_{\mathcal E_y}1(2\eta M\le|b_y|\le\delta)\big]dE .
```

Lemma 6 gives $`\sum_k\beta_k\le40M^2|J|`$. Let $`B_m=\{k\le m:\beta_k\gt m^{-3/4}\}`$. Then $`|B_m|\le40M^2|J|m^{3/4}`$.

**Lemma 10.** There are $`k_0,m_0`$ such that for $`m\ge m_0`$ and $`k\in\{k_0,\dots,m\}\setminus B_m`$, with $`R=2^k`$,

```math
\int_J\mathrm{Av}_y\,\mathbb P\big(R^3|G_{E+i\eta}(0,y)|\le m^{-1/4}\big)dE\ge\kappa .
```

*Proof.* Work on $`g_0(E)\cap g_y(E)`$ and recall $`u=G(0,\cdot)`$, $`\|u\|\le M/2`$. We remove four exceptional events.

1. $`|u(y)|\gt \sqrt M/2`$. The number of such $`y`$ is at most $`(M/2)^2\cdot4/M=M`$. So the average over $`A_R`$ of its probability is at most $`4MR^{-3}`$. Outside it, $`\|u^{(y)}\|\le\|u\|+|u(y)|\sqrt{W_y}\le M`$, and $`\mathcal E_y`$ holds.
2. $`|b_y|\gt \delta`$. We may take $`\eta M\le1`$. Then $`|V_y-c_y|\le1+1+\eta M\le3`$, and $`|b_y|\le3|u(y)|`$. The number of $`y`$ with $`|u(y)|\gt \delta/3`$ is at most $`9M^2/(4\delta^2)`$. The averaged probability is at most $`9M^2\delta^{-2}R^{-3}`$.
3. $`\mathcal E_y`$ holds and $`m^{-1/2}R^{-3}\lt |b_y|\le\delta`$. For large $`m`$, $`2\eta M=2M2^{-4m}\le m^{-1/2}2^{-3m}\le m^{-1/2}R^{-3}`$. By Markov's inequality the average over $`y`$ and the integral over $`J`$ of its probability is at most
$`\frac4{R^3}m^{1/2}R^3\beta_k\le4m^{-1/4}`$.
4. $`|V_y-\mathrm{Re}\,c_y|\lt m^{-1/4}`$. As $`c_y`$ does not depend on $`V_y`$, the probability is at most $`m^{-1/4}`$.

Outside these events $`R^3|G(0,y)|=R^3|b_y|/|V_y-c_y|\le m^{-1/2}m^{1/4}=m^{-1/4}`$. So the left side of the lemma is at least $`\int_J\mathrm{Av}_y\mathbb P(g_0\cap g_y)dE-|J|(4M+9M^2\delta^{-2})R^{-3}-(4+|J|)m^{-1/4}`$. Use Lemma 9. $`\square`$

## 6. Proof of Theorem 1

Choose $`Y\ge\max(Y_0,h+1)`$ with $`C_4/Y^2\le\kappa/(4\pi Y)`$. Let $`k,m`$ be as in Lemma 10 and $`y\in A_R`$. The function $`F_y(z)=R^3G_z(0,y)`$ is analytic, and bounded for $`\mathrm{Im}z\ge\eta`$. The Poisson majorant of $`\log|F_y|`$ gives

```math
\log|F_y(i(Y+\eta))|\le\int\log|F_y(E+i\eta)|\,P_Y(E)\,dE. \tag{1}
```

*Proof of (1).* Let $`F=F_y`$ and $`\epsilon\gt 0`$. The function $`v=\frac12\log(|F|^2+\epsilon)`$ is subharmonic, continuous and bounded on $`\{\mathrm{Im}z\ge\eta\}`$. Let $`p`$ be the Poisson integral of its values on the line $`\mathrm{Im}z=\eta`$.
Then $`v-p`$ is subharmonic and bounded, with boundary values 0. By the Phragmén-Lindelöf maximum principle $`v\le p`$. At $`z=i(Y+\eta)`$ this reads $`\log|F(z)|\le\int\frac12\log(|F(E+i\eta)|^2+\epsilon)P_Y(E)dE`$. Let $`\epsilon\to0`$ and use monotone convergence. $`\square`$

Let $`\mathcal A_y`$ be the event $`|F_y(i(Y+\eta))|\ge|\lambda|/(96Y^2)`$ and $`\mathcal S_y=\{E\in J:|F_y(E+i\eta)|\le m^{-1/4}\}`$. On $`\mathcal A_y`$, (1) gives

```math
\log\frac{|\lambda|}{96Y^2}\le-\frac{\log m}4\int_{\mathcal S_y}P_Y\,dE+\int\log^+|F_y(E+i\eta)|\,P_Y\,dE. \tag{2}
```

$`P_Y\ge\frac1{2\pi Y}`$ on $`J`$, since $`|E|\le h+1\le Y`$. By Lemma 10, $`\mathrm{Av}_y\mathbb E\int_{\mathcal S_y}P_Y\ge\kappa/(2\pi Y)`$. By Lemma 4 and $`\int P_Y=1`$ the part of this from the complement of $`\mathcal A_y`$ is at most $`C_4/Y^2\le\kappa/(4\pi Y)`$.
Multiply (2) by $`1_{\mathcal A_y}`$, take expectations and average:

```math
\mathrm{Av}_y\mathbb E\int\log^+|F_y(E+i\eta)|P_Y\,dE\ge\frac{\kappa}{16\pi Y}\log m-\Big|\log\frac{|\lambda|}{96Y^2}\Big| .
```

This is Theorem 1 with $`c=\kappa/(16\pi Y)`$. $`\square`$

## 7. Proofs of the corollaries

**Corollary 2.** $`s\log^+X\le\log(1+X^s)`$ for $`X\ge0`$. Jensen's inequality for the probability measure given by $`\mathrm{Av}_y`$, $`\mathbb P`$ and $`P_Y dE`$ yields $`s(c\log m-C)\le\log(1+\mathrm{Av}_y\mathbb E\int|F_y|^sP_Y\,dE)`$. $`\square`$

**Corollary 3.** The event that $`H`$ has pure point spectrum is invariant under translations, so its probability is 0 or 1. Suppose it is 1. Let $`D`$ be the given set of $`k`$. There are $`\epsilon\gt 0`$ and arbitrarily large $`m`$ with
$`|D\cap\{1,\dots,m\}|\ge\epsilon m`$. For large $`m`$ this exceeds $`k_0+|B_m|`$, so there is $`k\in D\cap\{k_0,\dots,m\}`$ outside $`B_m`$. Since $`Y\ge1`$, $`P_Y\le Y\,P_1`$. Corollary 2 at $`\eta=2^{-4m}`$ gives
$`e^{-sC}m^{cs}-1\le YC'`$. This is false for large $`m`$. So the probability is 0. For the last statement use $`|y|\ge R`$ on $`A_R`$ and $`\int P_1=1`$. $`\square`$

## 8. Why the exponent must be below one

**Lemma 11 (isolated pair).** Let 
```math
q=\begin{pmatrix}V_0&t\\t&V_1\end{pmatrix}
```
 with $`V_0,V_1`$ independent and uniform on $`[-1,1]`$ and $`0\lt t\le1`$. Let $`g_z=(q-z)^{-1}(0,1)`$ and let $`\|\nu\|`$ be the total variation of the spectral measure of $`q`$ for the pair $`(0,1)`$.

(a) $`\mathbb E\|\nu\|=t\big(2\,\mathrm{arsinh}(1/t)-\sqrt{4+4t^2}+2t\big)=2t(\log(2/t)-1)(1+o(1))`$ as $`t\to0`$.
(b) For $`s\in(0,1)`$ and every $`z`$ with $`\mathrm{Im}z\gt 0`$, $`\mathbb E|g_z|^s\le t^s/(1-s)^2`$. So $`\mathbb E\log^+(|g_z|/t)\le\frac1{s(1-s)^2}`$.

*Proof.* (a) With $`\Delta=|V_0-V_1|`$ the two eigenvectors give $`\|\nu\|=2t/\sqrt{\Delta^2+4t^2}`$. The density of $`\Delta`$ is $`(2-\Delta)/2`$ on $`[0,2]`$. Integrate.
(b) $`g_z=b/(V_1-c)`$ with $`b=-t/(V_0-z)`$ and $`c=z+t^2/(V_0-z)`$, both independent of $`V_1`$. For every complex $`c`$, $`\frac12\int_{-1}^1|v-c|^{-s}dv\le\frac12\int_{-1}^1|v|^{-s}dv=\frac1{1-s}`$. Use this for $`V_1`$ and then for $`V_0`$.
The last bound follows from $`\log^+X\le X^s/s`$. $`\square`$

*Consequence.* Take $`t=|\lambda K(y)|`$. In an isolated pair the moments with $`s\lt 1`$ and the logarithmic mean of $`R^3|g_z|`$ stay bounded on $`A_R`$. So the growth in Theorem 1 and Corollary 2 cannot come from resonances of isolated pairs. Chains of three sites are the first candidates (Section 0).
The total variation behaves differently. It has the extra factor $`\log|y|`$ already for an isolated pair, whatever the spectral type of $`H`$ is.

**Remark 12 (the correlator, exponent one).** Let $`\|\mu_{0y}\|`$ be the total variation of the spectral measure of $`H`$ for $`\delta_0,\delta_y`$. If $`H`$ has pure point spectrum almost surely, then
$`\mathrm{Av}_y\,R^3\,\mathbb E\|\mu_{0y}\|\ge c'(\log R)^{c}-C'`$ for $`R=2^k`$ and $`k`$ in a set of density one, with $`c`$ from Theorem 1.
This is true but it does not separate phases. By Lemma 11(a) one expects a lower bound of order $`\log R`$ in every phase, and in particular one does not expect $`\mathbb E\|\mu_{0y}\|\le C|y|^{-3}`$ at any $`\lambda\ne0`$. This expectation is not proved here for the
infinite model. So the correlator form gives no usable criterion, and Corollary 3 is stated for $`s\lt 1`$ only.

*Proof of the inequality.* Let $`\mu\ge0`$ be a finite nonzero measure and $`F(z)=\int d\mu(t)/(t-z)`$. Then $`F/i`$ has positive real part, and the principal root $`q=(F/i)^{1/2}`$ satisfies $`|q|\le\sqrt2\,\mathrm{Re}\,q`$. $`\mathrm{Re}\,q`$ is harmonic and bounded for $`\mathrm{Im}z\ge\eta`$. So
$`\int|F(E+i\eta)|^{1/2}P_YdE\le\sqrt2\,|F(i(Y+\eta))|^{1/2}\le\sqrt2(\mu(\mathbb R)/Y)^{1/2}`$. The positive and negative parts of the real measure $`\mu_{0y}`$ together give
$`\int|G_{E+i\eta}(0,y)|^{1/2}P_YdE\le2\sqrt2\,(\|\mu_{0y}\|/Y)^{1/2}`$. With Corollary 2 for $`s=1/2`$, $`Y\ge1`$ and the Cauchy-Schwarz inequality, $`e^{-C/2}m^{c/2}-1\le2\sqrt2\,(\mathrm{Av}_yR^3\,\mathbb E\|\mu_{0y}\|)^{1/2}`$.
Square this for $`m`$ large, and use $`m\ge k=\log_2R`$. For the density, take $`m=2^j`$ and $`k\in(m/2,m]\setminus B_m`$ for all large $`j`$. The omitted integers have density zero, because $`|B_m|=O(m^{3/4})`$. $`\square`$

## 9. What stays open

The question asks for the spectral type for small $`\lambda`$. Nothing here decides it. A proof of the hypothesis of Corollary 3 for a sequence $`\lambda_k\to0`$ would give the negative answer. We have no such proof, and the estimate in Section 0 suggests that the hypothesis is false at every coupling.
A pure point phase in which the averaged fractional moments of $`R^3|G(0,y)|`$ grow at least like a small power of $`\log R`$ is not excluded.
