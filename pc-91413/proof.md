# One velocity-delay map for mass 1 and for every mass M >= 2

## 0. Statement

An orbit law is a Borel probability law of $`(r,a)`$ on $`[1,2]\times[0,1/2]`$. The phase $`\phi`$ is uniform on $`[0,2\pi)`$ and independent. The map of mass $`m`$ is the joint law of

```math
Q=r(1+a\cos\phi),\qquad V=\sqrt{m/r}\,a\sin\phi .
```

**Theorem 1.** Put $`r_0=7/5`$ and $`H=1/2500`$. Let $`\mu_1`$ be the law of $`(r_0,\sqrt h)`$, where $`h`$ has density $`2(H-h)/H^2`$ on $`(0,H)`$. For every real $`M\ge2`$ there is a law $`\mu_M`$ on $`[1,2]\times(0,1/2]`$ such that the map of mass $`M`$ under $`\mu_M`$ is identical to the map of mass 1 under $`\mu_1`$. This common map has $`E V^2=1/21000`$ and $`E[QV^2]=1/15000`$.

The case $`M=2`$ answers the question: yes, $`m=1`$ and $`m=2`$ can give identical joint laws with $`E V^2\gt 0`$.

**Theorem 2.** For every $`M_0\gt 1`$ there is $`H\gt 0`$ such that the same statement holds for all $`M\ge M_0`$, with this $`H`$ in $`\mu_1`$ (and $`EV^2=H/(6r_0)`$). Consequently any two different masses $`m_1\lt m_2`$ can give identical maps with $`EV^2\gt 0`$.

The last sentence follows from the first because $`V`$ is proportional to $`\sqrt m`$. Dividing $`V`$ by $`\sqrt{m_1}`$ turns the masses $`m_1,m_2`$ into $`1,m_2/m_1`$ and does not change the orbit laws.

What rests on what. Sections 1 to 7 are the proof. The program verify.py checks the algebraic identities exactly (Claim 1) and the numerical conditions (C1) to (C7) in rational arithmetic (Claim 2). Claims 3 and 4 are extra tests and are not used in the proof. Claim 5 repeats the support bounds and the widths of Section 6.

**Notation.** $`M\ge M_0\gt 1`$, $`s=1/M\in(0,s_0]`$, $`s_0=1/M_0`$. For real $`r`$ near 1 put

```math
k(r)=\frac M{r^3},\quad A(r)=k(r)-1,\quad \kappa(r)=\frac{k(r)}{A(r)}=\frac1{1-sr^3},\quad q_*(r)=\frac{rk(r)-1}{A(r)}=1+\kappa(r)(r-1),\quad B(r)=H-\kappa(r)(r-1)^2 .
```

Note $`1/A=\kappa-1`$, and $`\kappa\gt 1`$ wherever $`A\gt 0`$. The function $`\kappa`$ increases in $`r`$ and in $`s`$.

## 1. Orbits are parabolas

Scale lengths by $`r_0`$. Write $`r=r_0\hat r`$, $`Q=r_0\hat Q`$, $`V=\hat V/\sqrt{r_0}`$. Then $`\hat Q=\hat r(1+a\cos\phi)`$ and $`\hat V=\sqrt{m/\hat r}\,a\sin\phi`$. So two maps agree if and only if the scaled maps agree. From here on all quantities are scaled and the hats are dropped. Radii are now near 1.

**Lemma 1.** Let $`k_m(r)=m/r^3`$. Let the scaled orbit law have the property that $`a\gt 0`$ and that $`(r,h)`$ with $`h=ma^2/r`$ has density $`w(r,h)`$ in $`dr\,dh`$. Put $`n=w\sqrt{k_m}`$ and $`u=V^2`$. Then $`(Q,u)`$ has density

```math
\frac1{\pi\sqrt u}\int n\big(r,\,u+k_m(r)(q-r)^2\big)\,dr\qquad(q\in\mathbb R,\ u\gt 0),
```

and $`(Q,V)`$ is determined by this density. If instead $`r=1`$ almost surely, $`m=1`$, and $`h`$ has density $`w(h)`$, the density is $`w(u+(q-1)^2)/(\pi\sqrt u)`$.

*Proof.* We have $`u=h\sin^2\phi`$ and $`k_m(q-r)^2=(m/r^3)r^2a^2\cos^2\phi=h\cos^2\phi`$. Hence $`u=h-k_m(q-r)^2`$. The variable $`q=r+ra\cos\phi`$ has density $`1/(\pi\sqrt{r^2a^2-(q-r)^2})`$, and $`r^2a^2=h/k_m`$, so this equals $`\sqrt{k_m}/(\pi\sqrt u)`$. For a test function $`f\ge0`$ the expectation of $`f(Q,u)`$ is the integral of $`w(r,h)\sqrt{k_m}\,f(q,h-k_m(q-r)^2)/(\pi\sqrt{h-k_m(q-r)^2})`$ over $`r,h,q`$ with positive root argument. At fixed $`(q,r)`$ substitute $`h=u+k_m(q-r)^2`$. This gives the formula. The replacement $`\phi\to-\phi`$ keeps $`Q`$ and changes the sign of $`V`$, so given $`(Q,u)`$ the two signs of $`V=\pm\sqrt u`$ have probability $`1/2`$ each. Also $`u\gt 0`$ almost surely. So the law of $`(Q,u)`$ determines that of $`(Q,V)`$. The case of one radius is the same computation without the integral over $`r`$. $`\square`$

For $`\mu_1`$ we have $`w(h)=2(H-h)/H^2`$ on $`(0,H)`$. So its map has density $`\frac{2}{H^2}\,\frac{\tau_+}{\pi\sqrt u}`$ with

```math
\tau=\tau(q,u)=H-u-(q-1)^2 .
```

**Lemma 2.** If $`A(r)\neq0`$, then for all $`q,u`$

```math
B(r)-u-k(r)(q-r)^2=\tau(q,u)-A(r)\,(q-q_*(r))^2 .
```

*Proof.* Expand: $`k(q-r)^2-(q-1)^2=Aq^2-2q(kr-1)+kr^2-1=A(q-q_*)^2+kr^2-1-(kr-1)^2/A`$. Further $`(kr^2-1)(k-1)-(kr-1)^2=-k(r-1)^2`$. So $`k(q-r)^2-(q-1)^2=A(q-q_*)^2-\kappa(r-1)^2`$. Insert this in the left side. $`\square`$

**Reduction.** Let $`I`$ be an open set of radii near 1 on which $`B\gt 0`$. We look for a function $`N(r,t)\gt 0`$, defined for $`r\in I`$, $`0\lt t\lt B(r)`$, such that for all real $`q`$ and all $`u\gt 0`$

```math
\int_{\{r\in I:\ t(r)\gt 0\}}N(r,t(r))\,dr=\tau_+,\qquad t(r)=\tau-A(r)(q-q_*(r))^2. \tag{1}
```

Given such $`N`$, put $`n_M(r,h)=\frac2{H^2}N(r,B(r)-h)`$ for $`r\in I`$, $`0\lt h\lt B(r)`$, and zero otherwise. Put $`w_M=n_M/\sqrt{k}`$ and $`a^2=hr/M`$. In Lemma 1 the argument is $`h=u+k(q-r)^2`$, which is positive because $`u\gt 0`$. By Lemma 2, $`B(r)-h=t(r)`$. So (1) says that the density of Lemma 1 for $`(M,w_M)`$ equals that of $`\mu_1`$. It remains to see that $`w_M`$ has total mass 1. The computation in the proof of Lemma 1 holds for every nonnegative measurable $`w`$, by Tonelli's theorem. With the test function $`f=1`$ it says that the integral of $`w`$ over $`(r,h)`$ equals the integral over $`(q,u)`$ of the density of Lemma 1, because each arc carries total mass 1. For $`w_M`$ this density is that of the map of $`\mu_1`$, whose integral is 1. So $`w_M\ge0`$ is a probability density. Only (1) and the positivity of $`N`$ remain.

## 2. The conditions

Let $`R,L,\eta\gt 0`$ and let $`\sqrt H`$ be small. Put

```math
\kappa_x=\frac1{1-s_0(1+x)^3},\quad \rho=\sqrt{\max(2,\kappa_{\sqrt H})\,H},\quad c_H=(1-\sqrt H)^{-3},\quad J=[1-\eta,1+\eta],\quad f(k)=k!\,e^k/k^k,\ f(0)=1 .
```

Let $`c_n=\binom{3n}n/(2n+1)`$ and $`\varphi(W)=\sum_{n\ge0}(n+1)c_{n+1}W^n`$. Since $`\binom{3n}n\le(27/4)^n`$, this series converges for $`|W|\lt 4/27`$. Put

```math
F(z,\vartheta)=\frac{P^3}8\,\varphi\Big(\frac{s_0(2R+z+\vartheta)P^2}8\Big),\ P=2+2R+z,\qquad \Lambda=\sum_{k\ge1}f(k)L^{-k}\,[\vartheta^k]F(R,\vartheta),
```

```math
e(x)=\sum_{j=1}^{6}x^j\max\Big(\tbinom3j,\ \big|\tbinom3j-6s_0\tbinom5{j-1}\big|\Big)+\sum_{n\ge2}(n+1)c_{n+1}(s_0x)^n(1+x)^{2n+3}.
```

- (C1) $`s_0(1+\eta)^3\lt 1`$ and $`\sqrt H\lt \eta\le1/4`$.
- (C2) $`\frac{3(2-\sqrt H)}{2(1+\eta)}\gt 2`$ and $`\frac32(2-\kappa_0\eta-\sqrt H)\gt 2`$.
- (C3) $`\eta-\sqrt H\gt \sqrt{H(\kappa_\eta-1)}`$.
- (C4) $`\rho+LH\lt R`$.
- (C5) $`\big[s_0(\sqrt H+\rho)+\sqrt{H s_0c_H}\big]\frac{(2+\sqrt H+\rho)^2}8\lt \frac1{10}`$, $`\ \frac{3\sqrt H+\rho}{2-\sqrt H-\rho}\lt \frac12`$, $`\ s_0\cdot4\sqrt H\,\frac{(2+3\sqrt H)^2}8\lt \frac4{27}`$.
- (C6) $`\frac{3Rs_0(2+3R)^2}8\lt \frac4{27}`$, $`e(R)\lt 1`$ and $`\Lambda\le1-e(R)`$.
  The first term of $`e(R)`$ is at least $`3R`$, so $`e(R)\lt 1`$ gives $`R\lt 1/3`$. With (C1) and (C4), $`\sqrt H+\rho\lt \frac14+\frac13\lt 1`$. So the denominator in (C5) is positive.
- (C7) With $`x=LH/(R-\rho)`$: $`x\lt 1`$ and $`\frac{x}{1-x}\cdot\frac1{1-e(R)}\lt \frac1{1+e(\rho)}`$.

**Lemma 3.** (a) For $`M_0=2`$ the conditions hold with $`H=1/2500`$, $`R=1/20`$, $`L=18`$, $`\eta=1/10`$. (b) For every $`M_0\gt 1`$ they hold for suitable $`\eta,R,L`$ and all sufficiently small $`H\gt 0`$.

*Proof.* (a) This is a finite computation in rational numbers, done by verify.py (Claim 2). Upper bounds are used for $`\kappa_{\sqrt H}`$, $`\rho`$, $`e(R)`$, $`e(\rho)`$ and $`\Lambda`$, and each of them enters the conditions in the direction where an upper bound is needed. The bounds found are $`\kappa_{\sqrt H}\le2.1305`$, $`\rho\le0.0292`$, $`e(R)\le0.2220`$, $`e(\rho)\le0.1100`$, $`\Lambda\le0.7281`$, $`x\le0.3462`$. The first quantity in (C5) is at most $`0.0206`$, and the first quantity in (C6) is at most $`0.0434`$, while $`4/27\gt 0.148`$. The infinite sums are bounded as follows.

- Coefficients. $`(j+1)c_{j+1}\le\frac12(27/4)^{j+1}`$ because $`(j+1)/(2j+3)\le1/2`$.
- $`\varphi^{(k)}(W)/k!=\sum_n\binom{n+k}k(n+k+1)c_{n+k+1}W^n`$. After the terms $`n\le80`$ the rest is at most the sum of $`\binom{n+k}k\frac12(27/4)^{n+k+1}W^n`$. The ratio of consecutive terms is $`\frac{n+k+1}{n+1}\cdot\frac{27W}4`$ and decreases in $`n`$. So the rest is at most its first term divided by one minus its first ratio.
- The sum in $`e(x)`$ after $`n=60`$ is at most a geometric series with ratio $`\frac{27}4s_0x(1+x)^2`$.
- $`\Lambda`$ after $`k=25`$. All coefficients of $`F`$ are nonnegative, so $`[\vartheta^k]F(R,\vartheta)\le F(R,\rho_2)\rho_2^{-k}`$ with $`\rho_2=1/4`$. Also $`f(k)\le ek`$. Indeed $`f(k)/\sqrt k`$ decreases, since $`\ln`$ of the ratio of consecutive terms is $`1-(k+\frac12)\ln(1+\frac1k)\lt 0`$, and it equals $`e`$ at $`k=1`$. The rest is at most $`eF(R,\rho_2)\sum_{k\ge26}kz^k`$ with $`z=1/(\rho_2L)`$, and $`\sum_{k\ge a}kz^k=\frac{z^a}{1-z}\big(a+\frac z{1-z}\big)`$.
- $`e`$ is replaced by $`2.7182818285\gt e`$.

(b) Choose $`\eta`$ with $`s_0(1+\eta)^3\lt 1`$, $`\eta\le1/4`$, $`\kappa_0\eta\lt 2/3`$. Then (C1), (C2) and (C3) hold for small $`H`$, because at $`H=0`$ they read $`\eta\gt 0`$, $`3/(1+\eta)\gt 2`$, $`\frac32(2-\kappa_0\eta)\gt 2`$ and $`\eta\gt 0`$. As $`R\to0`$ we have $`e(R)\to0`$. Choose $`R`$ with $`e(R)\lt 1/2`$ and with the first inequality of (C6). The power series $`F(R,\vartheta)`$ in $`\vartheta`$ has a positive radius of convergence and $`f(k)\le ek`$, so $`\Lambda\to0`$ as $`L\to\infty`$. Choose $`L`$ with $`\Lambda\le1/2`$. With $`\eta,R,L`$ fixed let $`H\to0`$. Then $`\kappa_{\sqrt H}\to\kappa_0`$, $`\rho\to0`$, $`x\to0`$, and (C4), (C5), (C7) hold. $`\square`$

From now on the conditions are assumed, and $`M\ge M_0`$ is arbitrary.

**Lemma 4 (geometry).** Let $`|q-1|\lt \sqrt H`$. Put $`x_q(r)=\sqrt{A(r)}\,(q_*(r)-q)`$.

(a) $`A\gt 0`$ on $`J`$. The function $`x_q`$ is strictly increasing on $`J`$, with nonzero derivative, and $`x_q(1-\eta)\lt -\sqrt H`$, $`x_q(1+\eta)\gt \sqrt H`$.

(b) Let $`I=\{r\in J:B(r)\gt 0\}`$. Then $`|r-1|\lt \sqrt H`$ on $`I`$, so $`I`$ lies inside $`J`$.

(c) If $`r\in I`$ and $`y`$ is real with $`y^2\le B(r)`$, then $`q'=q_*(r)+iy/\sqrt{A(r)}`$ satisfies $`|q'-1|\le\rho`$.

(d) If $`0\lt \tau`$, $`(q-1)^2+\tau\lt H`$, $`|\zeta|\le\sqrt\tau/\min(1,\sqrt{A(r)})`$ and $`r\in I`$, then $`|q-1|+|\zeta|\lt \rho`$.

*Proof.* (a) $`A\gt 0`$ follows from (C1). From $`A'=-3k/r`$ and $`(rk)'=-2k`$ one gets

```math
x_q'(r)=\frac{k}{\sqrt A}\Big(\frac{3(q_*(r)+q)}{2r}-2\Big).
```

For $`r\ge1`$ we have $`q_*\ge1`$ and $`q\gt 1-\sqrt H`$, and the bracket is positive by the first part of (C2). For $`r\le1`$ we have $`\kappa(r)\le\kappa_0`$, so $`q_*\ge1-\kappa_0\eta`$ and $`1/r\ge1`$, and the bracket is positive by the second part of (C2). At $`r=1+\eta`$ we have $`q_*-q\gt \kappa\eta-\sqrt H\ge\eta-\sqrt H`$ and $`\sqrt A\ge(\kappa_\eta-1)^{-1/2}`$. So $`x_q\gt \sqrt H`$ by (C3). At $`r=1-\eta`$ in the same way $`q-q_*\gt \eta-\sqrt H`$ and $`x_q\lt -\sqrt H`$.

(b) $`B\gt 0`$ gives $`(r-1)^2\lt H/\kappa\lt H`$, and $`\sqrt H\lt \eta`$ by (C1).

(c) $`|q'-1|^2=\kappa^2(r-1)^2+y^2/A\le\kappa(H-B)+(\kappa-1)B\le\kappa H\le\rho^2`$, since $`\kappa(r)\le\kappa_{\sqrt H}`$ by (b).

(d) By the Cauchy-Schwarz inequality $`|q-1|+|\zeta|\le\sqrt{(q-1)^2+\tau}\,\sqrt{1+\max(1,1/A)}\lt \sqrt H\sqrt{\max(2,\kappa(r))}\le\rho`$. $`\square`$

## 3. The kernel

For complex $`q,\zeta,\theta`$ put $`p=2q+\zeta`$. (Below $`\zeta=q'-q`$ and $`p=q+q'`$.) Put

```math
w=\frac{s(p-2+\theta)p^2}8,\qquad \mathcal V(w)=\sum_{n\ge0}(-1)^nc_nw^n,\qquad \mathcal R(p,\theta)=\frac p2\mathcal V(w),\qquad \beta(q,\zeta,\theta)=-2\,\partial_\theta\mathcal R .
```

**Lemma 5.** (a) For $`|w|\lt 4/27`$ we have $`\mathcal V+w\mathcal V^3=1`$. For $`|w|\lt 1/10`$ the value $`\mathcal V(w)`$ is the only solution $`v`$ of $`v+wv^3=1`$ with $`|v-1|\le1/2`$.

(b) Let $`q,r`$ be real with $`|q-1|\lt \sqrt H`$, $`r\in I`$. Let $`\zeta`$ be complex with $`|q-1|+|\zeta|\le\rho`$ and $`q'=q+\zeta`$. Suppose that $`\theta=A(r)(q+q'-2q_*(r))`$ and $`|w|\lt 1/10`$. Then $`r=\mathcal R(p,\theta)`$.

(c) $`\beta=\frac{sp^3}8\sum_{n\ge0}(n+1)c_{n+1}(-w)^n`$ for $`|w|\lt 4/27`$. For $`|q-1|\le R`$ expand $`\beta=\sum_{j,k}\beta_{jk}(q)\zeta^j\theta^k`$. The $`\beta_{jk}`$ are holomorphic in $`q`$ and real for real $`q`$. They satisfy $`M|\beta_{jk}(q)|\le[z^j\vartheta^k]F`$, and $`|M\beta_{00}(q)-1|\le e(|q-1|)`$.

*Proof.* (a) By Lagrange inversion the solution of $`v=1-wv^3`$ that equals 1 at $`w=0`$ has coefficients $`(-1)^n\frac1n[z^{n-1}](1+z)^{3n}=(-1)^n\frac1n\binom{3n}{n-1}=(-1)^nc_n`$ for $`n\ge1`$. The series converges for $`|w|\lt 4/27`$, so the equation holds there. Let $`|w|\lt 1/10`$. Using $`c_n\le(27/4)^n/(2n+1)`$ for $`n\ge3`$ and $`c_1=1`$, $`c_2=3`$, we get $`|\mathcal V-1|\le0.1+0.03+\frac17\cdot\frac{0.675^3}{1-0.675}\lt 0.27`$. If $`v_1\ne v_2`$ both solve the equation with $`|v_i-1|\le1/2`$, then $`1+w(v_1^2+v_1v_2+v_2^2)=0`$, so $`1\le\frac1{10}\cdot3\cdot\frac94=0.675`$, a contradiction.

(b) We have $`q_*A=rk-1`$. So $`\theta=(Mr^{-3}-1)p-2(Mr^{-2}-1)`$, that is $`(p-2+\theta)r^3+2Mr=Mp`$. With $`r=pv/2`$ this reads $`v+wv^3=1`$. Further $`|p-2|\le|q-1|+|q-1|+|\zeta|\le\sqrt H+\rho`$ and $`|2r-p|\le2|r-1|+|p-2|\le3\sqrt H+\rho`$. By (C5) $`|v-1|=|2r-p|/|p|\lt 1/2`$. Now use (a).

(c) $`\partial_\theta\mathcal R=\frac p2\mathcal V'(w)\frac{sp^2}8`$ and $`-\mathcal V'(w)=\sum_{n\ge0}(n+1)c_{n+1}(-w)^n`$. This gives the formula. With $`\delta=q-1`$ we have $`p=2+2\delta+\zeta`$ and $`w=s(2\delta+\zeta+\theta)p^2/8`$. The coefficients of $`M\beta`$ as a series in $`(\delta,\zeta,\theta)`$ are bounded in modulus by those of $`\frac{p^3}8\varphi\big(\frac{s_0(2\delta+\zeta+\theta)p^2}8\big)`$, which are nonnegative. Set $`|\delta|\le R`$. This gives the bound by $`F`$, and with it the convergence for $`|q-1|\le R`$ and small $`\zeta,\theta`$, by the first inequality of (C6). At $`\zeta=\theta=0`$ we have $`w=s\delta(1+\delta)^2`$ and

```math
M\beta_{00}=(1+\delta)^3-6s\delta(1+\delta)^5+\sum_{n\ge2}(n+1)c_{n+1}(-s\delta)^n(1+\delta)^{2n+3}.
```

In the first two terms the coefficient of $`\delta^j`$, $`j\ge1`$, is $`\binom3j-6s\binom5{j-1}`$. It is linear in $`s\in[0,s_0]`$, so its modulus is at most the maximum of the moduli at the two ends. The other terms are bounded by their moduli. $`\square`$

## 4. The auxiliary function g

**Lemma 6.** There are functions $`g_m(q)`$, holomorphic in $`|q-1|\lt R`$ and real for real $`q`$, with

```math
\pi\sum_{k+m=n}(-1)^kk!\sum_{l=0}^k\beta_{k-l,k}(q)\,\frac{g_m^{(l)}(q)}{l!}=\delta_{n0}\qquad(n\ge0). \tag{2}
```

With $`d=R-|q-1|`$ and $`G=\frac{M}{\pi(1-e(R))}`$ they satisfy

```math
|g_n(q)|\le G\,n!\,(L/d)^n . \tag{3}
```

*Proof.* By Lemma 5(c) and $`e(R)\lt 1`$, $`\beta_{00}`$ has no zero in $`|q-1|\le R`$ and $`1/|\beta_{00}|\le M/(1-e(R))`$. So (2) determines $`g_0=1/(\pi\beta_{00})`$ and then $`g_n`$ for $`n\ge1`$ from $`g_0,\dots,g_{n-1}`$. Holomorphy and reality are clear, and (3) holds for $`n=0`$.

Let $`n\ge1`$ and suppose that (3) holds for all smaller indices. Let $`j\lt n`$ and $`l\ge0`$. Cauchy's estimate on the circle of radius $`\lambda d`$ around $`q`$, $`0\lt \lambda\lt 1`$, gives

```math
\frac{|g_j^{(l)}(q)|}{l!}\le\frac{G\,j!\,L^j}{(1-\lambda)^{j}d^{j}\,(\lambda d)^{l}} .
```

Choose $`\lambda=l/(j+l)`$ if $`j,l\ge1`$, let $`\lambda\to1`$ if $`j=0`$, and use (3) itself if $`l=0`$. With $`0^0=1`$ this gives

```math
\frac{|g_j^{(l)}(q)|}{l!}\le G\,j!\,L^j\,\frac{(j+l)^{j+l}}{j^j\,l^l}\,d^{-(j+l)} .
```

Now let $`j=n-k`$, $`1\le k\le n`$, $`0\le l\le k`$. We claim

```math
k!\,j!\,\frac{(j+l)^{j+l}}{j^jl^l}\le n!\,f(l) .
```

(All quantities are taken with $`0^0=0!=1`$.) Indeed $`i^i=i!\,e^i/f(i)`$ for all $`i\ge0`$, so the left side is $`k!\,j!\cdot\frac{(j+l)!}{j!\,l!}\cdot\frac{f(j)f(l)}{f(j+l)}`$. The sequence $`f`$ is nondecreasing, because $`f(1)/f(0)=e`$ and $`f(i+1)/f(i)=e(1+1/i)^{-i}\gt 1`$. So $`f(j)/f(j+l)\le1`$. Also $`k!/l!\le(j+k)!/(j+l)!`$, since $`(j+i)\ge i`$ for each factor $`i=l+1,\dots,k`$. The product of these bounds is $`n!f(l)`$.

Since $`d\le R`$, $`d^{-(j+l)}=d^{-n}d^{k-l}\le d^{-n}R^{k-l}`$. Also $`f(l)\le f(k)`$. From (2) for $`n`$, solved for $`\beta_{00}g_n`$, and from Lemma 5(c),

```math
|g_n(q)|\le\frac{G\,n!\,L^n}{d^n(1-e(R))}\sum_{k=1}^nL^{-k}f(k)\sum_{l=0}^{k}R^{k-l}\,[z^{k-l}\vartheta^k]F .
```

The inner sum is at most $`[\vartheta^k]F(R,\vartheta)`$. So the double sum is at most $`\Lambda\le1-e(R)`$ by (C6). $`\square`$

**Definition of g.** Put $`g(q,t)=\sum_{m\ge0}g_m(q)\,t^m/m!`$. By (3) it is holomorphic in $`D=\{(q,t):|q-1|+L|t|\lt R\}`$, and $`\overline{g(\bar q,\bar t)}=g(q,t)`$.

**Lemma 7.** If $`|q'-1|\le\rho`$ and $`0\le t\le H`$, then $`(q',t)\in D`$ and $`\mathrm{Re}\,g(q',t)\gt 0`$.

*Proof.* $`(q',t)\in D`$ by (C4). By (3), $`|g-g_0|\le G\sum_{m\ge1}x^m=Gx/(1-x)`$ with $`x=LH/(R-\rho)`$. By Lemma 5(c), $`z=M\beta_{00}(q')`$ satisfies $`|z-1|\le e(\rho)\lt 1`$. The map $`z\mapsto1/z`$ sends the disc $`|z-1|\le e`$ to the disc with real diameter $`[1/(1+e),1/(1-e)]`$. So $`\mathrm{Re}\,g_0\ge\frac M{\pi(1+e(\rho))}`$. Now use (C7). Here $`e(\rho)\le e(R)\lt 1`$ since $`\rho\lt R`$. $`\square`$

## 5. The function N and the composition formula

For $`r\in I`$ and $`0\le t\le B(r)`$ put

```math
N(r,t)=\frac1{\sqrt{A(r)}}\int_{-\sqrt t}^{\sqrt t}g\Big(q_*(r)+\frac{iy}{\sqrt{A(r)}},\ t-y^2\Big)dy .
```

By Lemma 4(c) and Lemma 7 the integrand is defined, and $`N`$ is continuous. The points $`y`$ and $`-y`$ give complex conjugate values, so $`N`$ is real and equals the integral of the real part. By Lemma 7, $`N(r,t)\gt 0`$ for $`t\gt 0`$.

**Lemma 8.** Let $`q`$ be real, $`\tau\gt 0`$ and $`(q-1)^2+\tau\lt H`$. Then

```math
\int_{\{r\in J:\ x_q(r)^2\lt \tau\}}N\big(r,\tau-x_q(r)^2\big)dr=\iint_{|\zeta|^2\lt \tau}\beta(q,\zeta,-\bar\zeta)\,g(q+\zeta,\tau-|\zeta|^2)\,dA(\zeta), \tag{4}
```

where $`dA`$ is the area measure, provided that $`B(r)\ge\tau-x_q(r)^2`$ and $`B(r)\gt 0`$ for all $`r`$ with $`x_q(r)^2\le\tau`$.

*Proof.* The proviso and Lemma 4(c) make the left side well defined, including at the ends of the interval. By Lemma 4(a) $`x=x_q(r)`$ maps the domain on the left bijectively and smoothly to $`(-\sqrt\tau,\sqrt\tau)`$. Let $`r(x)`$ be the inverse. By Fubini's theorem the left side is

```math
\iint_{x^2+y^2\lt \tau}g\Big(q_*(r)+\frac{iy}{\sqrt A},\ \tau-x^2-y^2\Big)\frac{r'(x)}{\sqrt A}\,dx\,dy,\qquad r=r(x),\ A=A(r(x)).
```

Put $`q'=q_*(r)+iy/\sqrt A`$, $`\zeta=q'-q`$ and $`\theta=A(q+q'-2q_*(r))`$. Since $`q_*(r)-q=x/\sqrt A`$,

```math
\zeta=\frac{x+iy}{\sqrt A},\qquad \theta=-\sqrt A\,(x-iy),\qquad \zeta\theta=-(x^2+y^2). \tag{5}
```

Also $`dr\wedge dq'=r'(x)\frac{i}{\sqrt A}\,dx\wedge dy`$. Hence the left side of (4) is $`\frac1i\int_{\Gamma_0}g(q+\zeta,\tau+\zeta\theta)\,dr\wedge dq'`$, where $`\Gamma_0`$ is the image of the closed disc $`\bar D_\tau=\{x^2+y^2\le\tau\}`$ under (5), with the orientation $`dx\wedge dy`$.

*Homotopy.* For $`\sigma\in[0,1]`$ put $`a_\sigma=(1-\sigma)\sqrt{A(r(x))}+\sigma`$ and

```math
\Gamma_\sigma:\ \zeta=\frac{x+iy}{a_\sigma},\quad \theta=-a_\sigma(x-iy),\quad(x,y)\in\bar D_\tau .
```

Then $`\zeta\theta=-(x^2+y^2)`$ for all $`\sigma`$. The number $`a_\sigma`$ lies between $`1`$ and $`\sqrt{A(r)}`$ with $`r\in I`$. By Lemma 4(d) $`|q-1|+|\zeta|\lt \rho`$. So $`(q+\zeta,\tau+\zeta\theta)\in D`$ by (C4). Next, $`|p-2|\le|q-1|+(|q-1|+|\zeta|)\le\sqrt H+\rho`$. Also $`A(r)\lt Mc_H`$ by Lemma 4(b), so $`s|\theta|\le\sqrt H\max(s,\sqrt{sc_H})\le\sqrt{Hs_0c_H}`$. By (C5) $`|w|\lt 1/10`$ on the whole homotopy. So $`\mathcal R`$ and $`\beta`$ are holomorphic near its image, and by Lemma 5(b) $`r=\mathcal R(2q+\zeta,\theta)`$ on $`\Gamma_0`$. At fixed $`q`$ this gives $`dr\wedge dq'=\partial_\theta\mathcal R\,d\theta\wedge d\zeta=-\frac12\beta\,d\theta\wedge d\zeta`$ on $`\Gamma_0`$.

*Stokes.* The form $`\omega=\beta(q,\zeta,\theta)\,g(q+\zeta,\tau+\zeta\theta)\,d\theta\wedge d\zeta`$ is a holomorphic 2-form in two complex variables, so it is closed. The homotopy is a smooth map of $`[0,1]\times\bar D_\tau`$ into the open set where $`\omega`$ is holomorphic, because $`r(x)`$ and $`\sqrt{A(r(x))}\gt 0`$ are smooth on a neighbourhood of $`|x|\le\sqrt\tau`$ by Lemma 4(a). By Stokes' theorem for the pullback of $`\omega`$ to $`[0,1]\times\bar D_\tau`$, the difference $`\int_{\Gamma_1}\omega-\int_{\Gamma_0}\omega`$ is, up to sign, the integral of $`\omega`$ over the image of $`[0,1]\times\partial D_\tau`$. This image lies in the set $`\zeta\theta=-\tau`$, which is a smooth complex curve because $`\tau\neq0`$. A holomorphic 2-form restricted to a complex curve is zero, since in a local coordinate $`\xi`$ of the curve it is a multiple of $`d\xi\wedge d\xi=0`$. So $`\int_{\Gamma_0}\omega=\int_{\Gamma_1}\omega`$.

*Evaluation.* On $`\Gamma_1`$ we have $`\zeta=x+iy`$, $`\theta=-\bar\zeta`$ and $`d\theta\wedge d\zeta=-(dx-i\,dy)\wedge(dx+i\,dy)=-2i\,dx\wedge dy`$. The left side of (4) is therefore $`\frac1i\cdot(-\frac12)\cdot(-2i)\iint\beta(q,\zeta,-\bar\zeta)\,g(q+\zeta,\tau-|\zeta|^2)\,dA`$, and the constant is 1. $`\square`$

**Lemma 9.** For $`q`$ and $`\tau`$ as in Lemma 8 (without the proviso) the right side of (4) equals $`\tau`$.

*Proof.* Expand $`\beta(q,\zeta,-\bar\zeta)=\sum\beta_{jk}(q)\zeta^j(-\bar\zeta)^k`$ and $`g(q+\zeta,t)=\sum_{m,l}\frac{g_m^{(l)}(q)}{l!}\zeta^l\frac{t^m}{m!}`$. The first series converges absolutely and uniformly for $`|\zeta|\le\sqrt\tau`$. Indeed $`|\zeta|,|\theta|,|\delta|\le\sqrt H`$, and its majorant is a convergent series by the last part of (C5). For the second, $`|q-1|+\sqrt\tau\le\sqrt{2H}\le\rho`$ and $`\rho+LH\lt R`$. Choose $`d''`$ with $`\sqrt\tau\lt d''`$ and $`|q-1|+d''+LH\lt R`$. By (3), $`|g_m|\le G\,m!\,(L/(R-|q-1|-d''))^m`$ on the circle of radius $`d''`$ around $`q`$. Cauchy's estimate bounds the terms by $`G(\sqrt\tau/d'')^l\,(LH/(R-|q-1|-d''))^m`$, a convergent double geometric series. So we may integrate term by term. In polar coordinates

```math
\iint_{|\zeta|^2\lt \tau}\zeta^{j+l}(-\bar\zeta)^k\frac{(\tau-|\zeta|^2)^m}{m!}dA=\delta_{j+l,k}\,(-1)^k\pi\int_0^\tau\sigma^k\frac{(\tau-\sigma)^m}{m!}d\sigma=\delta_{j+l,k}\,(-1)^k\pi\,k!\,\frac{\tau^{k+m+1}}{(k+m+1)!} .
```

The sum is $`\sum_{n\ge0}\frac{\tau^{n+1}}{(n+1)!}`$ times the left side of (2), which is $`\tau`$. $`\square`$

## 6. End of the proof of Theorems 1 and 2

*Equation (1).* Let $`q`$ be real, $`u\gt 0`$, $`\tau=H-u-(q-1)^2`$ and $`t(r)=\tau-A(r)(q-q_*(r))^2=\tau-x_q(r)^2`$. If $`\tau\le0`$, then $`t(r)\le0`$ for all $`r\in I`$ and both sides of (1) are zero. Let $`\tau\gt 0`$. Then $`(q-1)^2+\tau=H-u\lt H`$. By Lemma 2, $`B(r)=t(r)+u+k(r)(q-r)^2`$. So $`x_q(r)^2\le\tau`$ implies $`B(r)\ge t(r)+u\gt 0`$. This is the proviso of Lemma 8, and it shows $`\{r\in I:t(r)\gt 0\}=\{r\in J:x_q(r)^2\lt \tau\}`$. Lemmas 8 and 9 give (1).

*Positivity.* $`N\gt 0`$ was shown in Section 5. By the Reduction in Section 1, $`w_M`$ is a probability density and the two scaled maps are identical.

*Allowed orbits.* On the support of $`\mu_M`$ we have $`|r-1|\lt \sqrt H`$ in scaled units and $`0\lt a^2=hr/M\lt H(1+\sqrt H)`$. For $`\mu_1`$ we have $`r=1`$ and $`0\lt a^2=h\lt H`$. For $`H=1/2500`$ and $`r_0=7/5`$ the radii in original units lie in $`[1.372,1.428]\subset[1,2]`$, and $`0\lt a\le1/2`$. In Theorem 2 take $`H`$ small enough that $`r_0(1-\sqrt H)\ge1`$, $`r_0(1+\sqrt H)\le2`$ and $`H(1+\sqrt H)\le1/4`$.

*Width.* For $`\mu_1`$, $`E h=\frac2{H^2}\int_0^H(H-h)h\,dh=H/3`$. So $`E V^2=\frac1{r_0}E h\,E\sin^2\phi=\frac H{6r_0}`$, which is $`1/21000`$ for $`H=1/2500`$. Since $`E[\cos\phi\sin^2\phi]=0`$, $`E[QV^2]=r_0E V^2=H/6=1/15000`$. $`\blacksquare`$

## 7. Remarks

1. *The law $`\mu_M`$ is explicit.* $`g`$ is given by the recursion (2) with the kernel of Lemma 5, $`N`$ by an integral of $`g`$, and $`\mu_M`$ by the Reduction. The first terms for $`M=2`$ at $`r=1`$ are printed by src/example.py.
2. *Consistency with the known uniqueness results.* The proposers' note proves uniqueness of the mass when inclinations have a gap from face-on, and when $`r`$ and $`a`$ are independent in each model. Here the inclinations in both models reach down to zero (without an atom at zero), and $`r`$ and $`a`$ are dependent under $`\mu_M`$. The note also proves $`E[QV^2]\lt 3/40`$ for any coincidence, and here the value is $`1/15000`$.
3. *The maximum in the question.* The proposers ask whether the largest common value of $`E[QV^2]`$ for masses 1 and 2 is positive. It is, and it is at least $`1/15000`$. Its exact value stays open.
4. *Relation to known theory.* Lemma 6 is an elementary, quantitative relative of the theorem that an elliptic classical analytic symbol has an inverse of the same type (Boutet de Monvel and Krée, as stated in Theorem 2.2.3 of Hitrik and Sjöstrand, arXiv:1508.00649). That theorem is not used here.
5. *Tests of the two main lemmas.* These are tests and not part of the proof. The combinatorial inequality in Lemma 6 is checked exactly for $`1\le k\le40`$, $`0\le j\le40`$, $`0\le l\le k`$ in Claim 3. Lemma 8 is checked pointwise in src/extra_checks.py for three masses, with a test function $`g`$ that does not solve (2).
