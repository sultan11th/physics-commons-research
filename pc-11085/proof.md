# Shear jamming of a poorly annealed mean-field hard-sphere glass: statements and proofs

Part A is a proof for the replica functional of state following. Part B turns it into finite certificates, which `verify.py` checks.
Part C is numerical and is labelled so. Everything is a statement about the infinite-dimensional replica solution (state following from
equilibrium, $`m=1`$). Nothing is claimed about the mathematical derivation of the replica formula itself, or about finite dimension.

## 1. The model

Notation. $`\widehat\varphi_g`$ is the preparation density, $`\widehat\varphi=\widehat\varphi_g e^{\eta}`$ the working density, $`\gamma`$ the shear strain,
$`\Delta\gt 0`$ the relative displacement $`\Delta_r`$ between the prepared configuration and the followed glass, and $`Z,\zeta`$ are independent unit Gaussians.
$`v=\gamma^2\zeta^2`$. We write $`h_-=\max(-h,0)`$.
The overlap structure is described by a function $`x(D)`$ on $`(0,2\Delta)`$, where $`D`$ is the usual argument $`\Delta(x)`$ of the replica scheme, and $`G(D)=\int_0^D x`$.
A $`k`$-step solution has a piecewise constant $`x`$. There is an $`\varepsilon\gt 0`$ (the innermost cage $`\Delta(1)`$) with $`x=1`$ on $`(0,\varepsilon)`$.

The entropy of the followed glass (Rainone and Urbani, arXiv:1512.00341, Section III.5, divided by the dimension, up to a constant) is

```math
S[x,\Delta,\eta,\gamma]=\tfrac12\Big[\log\varepsilon+\int_\varepsilon^{2\Delta}\frac{dD}{G(D)}\Big]+\frac{\widehat\varphi_g}{2}\int_0^\infty dy\,e^{y}\,\mathbb E\, f\big(2\Delta,\,y-\eta+\Delta+\tfrac v2+\sqrt v Z\big),
```

where $`f`$ solves the Parisi equation $`\partial_D f=\frac12(f''+x f'^2)`$ with $`f(\varepsilon,h)=\log\Phi(h/\sqrt\varepsilon)`$ and $`\Phi`$ is the normal distribution function.
This is the same as $`f(0,h)=\log\theta(h)`$. On a layer where $`x`$ is constant the equation is solved by
$`f(D',h)=\frac1x\log\mathbb E\,e^{x f(D,h+\sqrt{D'-D}Z)}`$, and for $`x=0`$ by the plain average.
The reduced pressure is $`p/d=-\partial_\eta S`$.

The state is stationary in $`x`$ and in $`\Delta`$. In $`\Delta`$ the glass is a local maximum of $`S`$ (a local minimum of the Franz-Parisi potential $`-S`$). It yields when this maximum
merges with the neighbouring minimum at finite pressure. It jams when $`\varepsilon\to0`$ and $`p\to\infty`$.

*Class $`\mathcal B`$.* Let $`a=1/G`$. $`\mathcal B`$ is the set of nonincreasing $`a`$ on $`(0,2\Delta]`$ with $`a(D)\ge1/D`$ and $`a(D)=1/D`$ near $`0`$. This allows every $`x\ge0`$, also non-monotone ones. Put

```math
s(\Delta,\eta,\gamma)=\inf S[x,\Delta,\eta,\gamma]\in[-\infty,\infty),
```

the infimum over the piecewise constant $`x\ge0`$ with $`a\in\mathcal B`$. Proposition 2(c) shows that a marginally stable fullRSB solution attains this infimum, so
$`s`$ is the entropy that the fullRSB scheme assigns to the constrained state.

*Integrals over starting points.* We write $`\mathbb M[\cdot]=\frac{\widehat\varphi_g}2\int_0^\infty dy\,e^y\mathbb E_{\zeta,Z}[\cdot]`$ for the measure of the starting point $`h=y-\eta+\Delta+\frac v2+\sqrt vZ`$.
Let $`B`$ be a Brownian motion run from "time" $`D=2\Delta`$ down to $`D=0`$ with variance $`D'-D`$ on $`(D,D')`$, and $`Y_D=h+B_D`$.
Carrying out the integral over $`y`$ gives the density of $`Y_D`$ under $`\mathbb M`$,

```math
\rho_D(h)=\tfrac{\widehat\varphi_g}{2}e^{h'}q(h'),\qquad h'=h+\eta-\tfrac D2,\qquad q(h')=\mathbb E_\zeta\,\Phi\Big(\frac{h'+v'/2}{\sqrt{v'}}\Big),\quad v'=2\Delta-D+\gamma^2\zeta^2. \tag{1}
```

So $`\rho_D(h)\le\frac{\widehat\varphi_g}2e^{\eta+h}`$, and $`\rho_D`$ has all moments on $`h\lt 0`$.

## 2. Control form

A *policy* $`\pi`$ is a square integrable function $`\kappa(h)`$ and an adapted process $`\sigma_D`$, with
$`N_D=\kappa+\int_D^{2\Delta}\sigma\,dB`$ and $`R_D=Y_D-N_D`$, such that $`R_0\ge0`$ almost surely. Put

```math
e(D)=\mathbb M[\sigma_D^2],\qquad k=\mathbb M[\kappa^2],\qquad \int_0^{2\Delta}\frac{e(D)}{D}dD\lt \infty,\quad k\lt \infty .
```

A policy may use extra randomness that is independent of $`B`$. Averaging over it gives a policy with no larger $`e`$ and $`k`$, because both are convex. So a policy for a measure is also one for every smaller measure.
The policies form a convex set and $`e,k`$ are convex functions of the policy. For $`a\in\mathcal B`$ with $`a=1/D`$ on $`(0,\varepsilon)`$ put

```math
\ell(a,\pi)=\tfrac12\Big[\log\varepsilon+\int_\varepsilon^{2\Delta}a\,dD-\int_0^{2\Delta}a\,e\,dD-a(2\Delta)\,k\Big].
```

**Lemma 1.** For piecewise constant $`x`$: $`S[x]=\sup_\pi\ell(a,\pi)`$, and the supremum is attained.

*Proof.* Lower bound. Given $`\pi`$ let $`M_D=a(2\Delta)\kappa+\int_D^{2\Delta}a\sigma\,dB`$ and $`X_D=h+B_D-\int_D^{2\Delta}x M`$. This is the path with drift $`u=-M`$ per unit of $`x`$.
In the direction of decreasing $`D`$, $`d(GM)=-xM\,|dD|+\sigma\,dB`$, hence $`GM=N-\int_D^{2\Delta}xM`$ and $`X_D=R_D+G(D)M_D`$. Near $`0`$ one has $`G=D`$ and
$`D\,\mathbb E M_D^2\le 2D a(2\Delta)^2\kappa^2+2\int_D^{2\Delta}D a^2\,\mathbb E\sigma^2`$. This tends to $`0`$ by dominated convergence, since $`Da^2\le a`$ for small $`D`$ inside $`(D,\varepsilon)`$ and $`\int ae\lt \infty`$.
So $`X_0=R_0\ge0`$. In the same way $`d(GM^2)`$ gives $`\int_0^{2\Delta}x\,\mathbb EM^2=a(2\Delta)\kappa^2+\int_0^{2\Delta}a\,\mathbb E\sigma^2`$.
By Ito's formula and $`-\frac12f'^2+uf'\le\frac12u^2`$, $`f(2\Delta,h)\ge\mathbb E f(\varepsilon,X_\varepsilon)-\frac12\int_\varepsilon^{2\Delta} x\,\mathbb E u^2`$.
On $`(0,\varepsilon)`$ a drift that brings the path to $`X_0\ge0`$ almost surely has cost $`\frac12\mathbb E\int u^2\ge-\log\Phi(X_\varepsilon/\sqrt\varepsilon)`$, because the relative entropy of the end point with
respect to the Gaussian is at most this cost and at least $`-\log`$ of the mass of $`[0,\infty)`$. Together $`f(2\Delta,h)\ge-\frac12[a(2\Delta)\kappa^2+\int a\,\mathbb E\sigma^2]`$. Integrate with $`\mathbb M`$.

Equality. Take $`u=f'(D,X)`$. On $`[\varepsilon,2\Delta]`$ the function $`f`$ is smooth and $`-1/\varepsilon\le f''\le0`$, so the equation for $`X`$ has a strong solution, and $`f'(D,X_D)`$ is a martingale with
$`d f'=f''dB`$. On $`(0,\varepsilon)`$ this is Brownian motion conditioned to end in $`[0,\infty)`$, for which the entropy bound is an equality. Put $`M=-f'`$, $`\sigma=-Gf''`$, $`\kappa=G(2\Delta)M_{2\Delta}`$, $`R=X-GM`$. All inequalities above become equalities. $`\square`$

For a general $`a\in\mathcal B`$ we *define* $`S[a]=\sup_\pi\ell(a,\pi)`$. We also allow a downward jump of $`a`$ at the end point $`2\Delta`$.

**Smoothing.** If $`a'\ge a`$ then $`\ell(a',\pi)\le\ell(a,\pi)+\frac12\int(a'-a)`$, because $`e,k\ge0`$. So $`S[a']\le S[a]+\frac12\int(a'-a)`$.
Every $`a\in\mathcal B`$ is the $`L^1`$ limit from above of functions $`a'\in\mathcal B`$ with piecewise linear $`G'`$ and the same cut $`\varepsilon`$ (average $`a`$ over $`(D-\frac1n,D)`$, cap the average at $`1/\varepsilon`$, then replace $`G`$ by a piecewise linear nondecreasing function slightly below it).
Hence $`\inf_{\mathcal B}S=s`$.

**Proposition 2.** (a) $`f(D,\cdot)`$ is concave and nondecreasing, $`f\le 0`$. (b) $`S`$ is a convex function of $`a=1/G`$ on the convex set $`\mathcal B`$. The physical functions ($`0\le x\le1`$, $`x`$ nonincreasing) also form a convex set in the variable $`a`$.
So, at fixed $`(\Delta,\eta,\gamma)`$, every local minimum in $`x`$ is global and the stationary solution is unique up to sets where the functional is flat.
(c) Let $`a^*`$ come from a stationary solution with the marginal (fullRSB) property: $`e^*=1`$ on $`(\varepsilon,D_0)`$, where $`x`$ varies continuously, and $`x=0`$ on $`(D_0,2\Delta)`$. Then $`S[a^*]=s`$.

*Proof.* (a) $`f=\sup_u\mathbb E[\,\cdot\,]`$ of an expression that is jointly concave in $`(h,u)`$ and nondecreasing in $`h`$.
(b) $`S`$ is a supremum of affine functions of $`a`$. If $`G_1,G_2`$ are concave and nondecreasing, so is their harmonic mean, because $`(g_1,g_2)\mapsto 2/(1/g_1+1/g_2)`$ is concave and increasing in both arguments.
The conditions $`G\le D`$ and $`G=D`$ near $`0`$ are kept, and a concave $`G`$ with $`G=D`$ near $`0`$ has $`0\le x\le 1`$ nonincreasing.
(c) Let $`\pi^*`$ be the optimal policy of $`a^*`$. Then $`S[a]-S[a^*]\ge\ell(a,\pi^*)-\ell(a^*,\pi^*)=\frac12[\int(a-a^*)(1-e^*)-(a-a^*)(2\Delta)k^*]`$.
On $`(0,\varepsilon)`$, $`a\ge1/D=a^*`$ and $`e^*\le1`$: there $`\sigma^*=-Df''\in[0,1]`$ and $`e^*\le\mathbb M[\sigma^*]`$. (Stationarity in $`\varepsilon`$ and the stability of the innermost states give $`e^*\le 1`$ on $`(0,\varepsilon)`$. This is the usual replicon condition.)
On $`(\varepsilon,D_0)`$, $`e^*=1`$. On $`(D_0,2\Delta)`$, $`G^*`$ is constant and $`e^*=G^{*2}\mathbb M[f''^2]`$ is nonincreasing in $`D`$, because $`f''`$ is a martingale there. So $`e^*\le1`$. Stationarity in the value of $`G(2\Delta)`$ gives $`k^*=\int_{D_0}^{2\Delta}(1-e^*)`$, and $`a(D)\ge a(2\Delta)`$. The sum is $`\ge0`$. $`\square`$

Part (c) is used only to identify $`s`$ with the fullRSB entropy. Its hypothesis (a marginal solution exists and has $`e^*\le1`$ inside the cage) is the standard form of that solution. Everything below is about $`s`$, the infimum over all $`k`$-step functions.

**Lemma 3.** $`s`$ is nonincreasing and concave in $`\eta`$, nonincreasing in $`\gamma`$, and upper semicontinuous in $`(\Delta,\eta,\gamma)`$. If $`s=-\infty`$ at $`(\Delta,\eta,\gamma)`$ then also at $`(\Delta,\eta',\gamma')`$ for $`\eta'\ge\eta`$, $`\gamma'\ge\gamma`$.

*Proof.* Fix $`x`$ and write $`g=f(2\Delta,\cdot)`$. Integration by parts gives
$`\partial_\eta S=-\frac{\widehat\varphi_g}2\int_0^\infty e^y\mathbb E g'\,dy\le0`$ and $`\partial^2_\eta S=\frac{\widehat\varphi_g}2\int_0^\infty e^y\mathbb Eg''\,dy\le0`$.
For the strain, $`\partial_v\mathbb E g(c+\frac v2+\sqrt vZ)=\frac12\mathbb E(g'+g'')`$, and $`\int_0^\infty e^y g''(y+\cdot)dy=-g'(\cdot)-\int_0^\infty e^yg'(y+\cdot)dy`$. So the derivative of the integral in $`v`$ is
$`-\frac12\mathbb E\,g'(-\eta+\Delta+\frac v2+\sqrt vZ)\le0`$, and $`v=\gamma^2\zeta^2`$ increases with $`\gamma`$. An infimum of concave, nonincreasing, continuous functions is concave, nonincreasing and upper semicontinuous. For the continuity in $`\Delta`$ extend a fixed $`x`$ by a constant. $`\square`$

*Relation to known tools.* The control form of a Parisi functional and the proof of convexity from it are due to Auffinger and Chen (arXiv:1402.5132) and Jagannath and Tobasco (arXiv:1502.04398) for spin glasses. Mourrat (arXiv:2308.10715) writes the free energy as a supremum over martingales by convex duality, and Montanari and Zhou (arXiv:2406.02970) prove a similar duality for projections of Gaussian points. Convexity there is in $`x`$. Here it is used in the variable $`a=1/G`$, which fits the entropic term $`\int dD/G`$. We found no earlier use for state following of hard spheres.

## 3. When is the entropy finite?

For a policy put $`\Psi(t)=\int_0^t(1-e(D))dD`$ and $`\Psi_{\rm end}=\Psi(2\Delta)-k`$.

**Lemma 4 (a good policy makes $`s`$ finite).** If there is $`c\gt 0`$ with $`\Psi(t)\ge ct`$ for $`0\lt t\le2\Delta`$, $`\Psi_{\rm end}\ge c`$ and $`I=\int_0^{2\Delta}e/D\lt \infty`$, then $`s\ge-C`$, where $`C`$ depends only on $`c`$, $`I`$ and bounds on $`\Delta,1/\Delta`$.

*Proof.* Let $`\Phi(D)=\min\{\Psi_{\rm end},\inf_{t\ge D}\Psi(t)\}`$. It is nondecreasing, $`0\le\Phi'\le1`$ and $`\Phi\le\Psi`$. For $`a\in\mathcal B`$ with cut $`\varepsilon`$, integrate by parts twice and use $`-da\ge0`$, $`a\ge1/D`$:

```math
\int_\varepsilon^{2\Delta}a\,d\Psi-a(2\Delta)k\ \ge\ a(2\Delta)\Phi(2\Delta)-\frac{\Psi(\varepsilon)}\varepsilon+\int_\varepsilon^{2\Delta}\Phi\,(-da)\ =\ \frac{\Phi(\varepsilon)-\Psi(\varepsilon)}{\varepsilon}+\int_\varepsilon^{2\Delta}a\,\Phi'\ \ge\ -\frac{\Psi(\varepsilon)}{\varepsilon}+\frac{\Phi(2\Delta)}{2\Delta}+\int_\varepsilon^{2\Delta}\frac{\Phi}{D^2}dD .
```

Since $`\Psi(\varepsilon)\le\varepsilon`$, $`2\ell(a,\pi)\ge\log\varepsilon-I-1+\int_\varepsilon^{2\Delta}\Phi D^{-2}dD=\log(2\Delta)-I-1-\int_\varepsilon^{2\Delta}(D-\Phi)D^{-2}dD`$.
First, $`\int_0^{2\Delta}(D-\Psi)D^{-2}dD=\int_0^{2\Delta} e(u)(\frac1u-\frac1{2\Delta})du\le I`$. Second, $`\Psi(D)-\Psi(t)=\int_D^t(e-1)`$ is positive only if $`ct\lt D`$, so $`\Psi(D)-\inf_{t\ge D}\Psi\le\int_D^{D/c}e`$ (with $`e=0`$ beyond $`2\Delta`$), and
$`\int_0^{2\Delta}D^{-2}\int_D^{D/c}e(u)\,du\,dD\le\int e(u)\int_{cu}^{u}D^{-2}dD\,du\le I/c`$. Third, $`\Psi(D)-\Psi_{\rm end}\gt 0`$ needs $`D\gt c`$, which adds at most $`\int_c^{2\Delta}D^{-1}dD`$. All bounds are independent of $`a`$. $`\square`$

**The conditioned policy.** Let $`\lambda=\Phi'/\Phi`$ (here $`\Phi`$ is again the normal distribution function), $`r(z)=z+\lambda(z)`$ and $`K(z)=\lambda(z)r(z)`$. The map $`r`$ is an increasing bijection from $`\mathbb R`$ to $`(0,\infty)`$ and $`0\lt K\lt 1`$ (because $`r'=1-K`$ is the variance ratio of a truncated Gaussian, which lies in $`(0,1)`$).
Given $`R_s=\rho\gt 0`$ at level $`s`$, let $`X`$ start at $`z\sqrt s`$ with $`r(z)=\rho/\sqrt s`$, and let it be Brownian motion conditioned to end in $`[0,\infty)`$. Put $`R_D=\mathbb E[X_0|X_D]=\sqrt D\,r(X_D/\sqrt D)`$. Then $`R_0\ge0`$ and $`\sigma_D=K(X_D/\sqrt D)`$.

**Lemma 5.** For this policy on $`(0,s)`$: (i) $`\mathbb E\sigma_D`$ is nondecreasing in $`D`$, and $`\mathbb E\sigma_D^2\le\mathbb E\sigma_D\le K(z)`$. (ii) It minimises $`\int_0^s\mathbb E\sigma_D^2\,dD/D`$ among all policies on $`(0,s)`$ that start from $`R_s=\rho`$. (iii) The minimum is at most $`\log2\pi+2\log(1+|z|)`$ for $`z\le0`$ and at most $`-2\log\Phi(z)`$ for $`z\gt 0`$, and $`|z|\le\sqrt s/\rho`$ for $`z\lt 0`$.

*Proof.* (i) With $`f=\log\Phi(h/\sqrt D)`$ one has $`\sigma=-Df''`$. Along $`X`$, in the direction of decreasing $`D`$, $`df''=-f''^2|dD|+f'''dB`$. So the drift of $`\sigma`$ is $`f''+Df''^2=(-\sigma+\sigma^2)/D\le0`$.
(ii) Let $`M_D=-\lambda(X_D/\sqrt D)/\sqrt D`$, so $`dM=\sigma\,dB/D`$ and $`M\le0`$. For another policy with the same start, $`\mathbb E\int_D^s\sigma'\sigma/D'=\mathbb E[(N'_D-N'_s)M_D]`$ and $`N'_D-N'_s=\rho+(B_D-B_s)-R'_D`$ with $`R'_D\ge0`$. So $`\mathbb E\int_D^s\sigma'\sigma/D'\ge\mathbb E[(\rho+B_D-B_s)M_D]`$.
For the conditioned policy the difference of the two sides is $`-\mathbb E[R_DM_D]=\mathbb EK(X_D/\sqrt D)`$. This tends to $`0`$ along a sequence $`D\to0`$, since $`X_0\gt 0`$ almost surely and $`K(z)\to0`$ for $`z\to\infty`$. So $`\mathbb E\int_0^s\sigma'\sigma/D\ge\mathbb E\int_0^s\sigma^2/D`$, and the Cauchy-Schwarz inequality gives the claim.
(iii) The identity of Lemma 1 with $`x=1`$ reads $`\log\Phi(z)=-\frac12[\int_0^s\mathbb E\sigma^2/D+\lambda(z)^2]`$. For $`z\le0`$ use $`\lambda(z)\ge|z|`$ and Mills' bound $`\Phi(z)\ge\Phi'(z)/(1+|z|)`$. Finally $`K=\lambda r\lt 1`$ gives $`r\lt 1/\lambda\le1/|z|`$. $`\square`$

**Lemma 6 (a finite entropy has a good policy).** If $`s(\Delta,\eta,\gamma)\gt -\infty`$, there is a policy as in Lemma 4.

*Proof.* Let $`s\ge-C_0`$. For $`A\gt 1/\Delta`$ let $`\mathcal B_A`$ be the set of $`a\in\mathcal B`$ (with a possible jump at $`2\Delta`$) that equal $`1/D`$ on $`(0,1/A]`$. It is convex, and compact for $`L^1`$ convergence together with convergence of the value at $`2\Delta`$ (Helly). $`\ell(a,\pi)`$ is affine and continuous in $`a`$ on $`\mathcal B_A`$ and concave in $`\pi`$.
By the minimax theorem of Ky Fan (one compact variable), $`\sup_\pi\min_{\mathcal B_A}\ell=\min_{\mathcal B_A}\sup_\pi\ell\ge s`$. So for every $`A`$ there is a policy with $`\ell(a,\pi)\ge-C_0-1`$ for all $`a\in\mathcal B_A`$. Put $`C_1=2C_0+2+\log2\Delta`$.

*Tests.* $`a=1/D`$ gives $`\int_0^{2\Delta}e/D+k/(2\Delta)\le C_1`$. For $`1/A\le s\lt t\lt 2\Delta`$ take $`a=1/D`$ on $`(0,s)`$, $`1/s`$ on $`(s,t)`$, $`1/D`$ on $`(t,2\Delta)`$. Dropping negative terms,

```math
\Psi(t)-\Psi(s)\ \ge\ s\,[\log(t/s)-C_1].\tag{2}
```

With $`a=1/s`$ on $`(s,2\Delta]`$ the same holds for $`t=2\Delta`$ with $`\Psi_{\rm end}`$ on the left.

*A quiet window.* Let $`Q=e^{C_1+1}`$, $`\beta\in(0,1/(4Q))`$ and $`T\le\min(1,2\Delta/Q)`$. The windows $`[s_j/2,Qs_j]`$, $`s_j=T(2Q)^{-j}`$, $`j=1,\dots,J`$, are disjoint. If $`J\ge C_1/\beta`$ and $`A\ge2/s_J`$, there is a $`j`$ with $`\int_{s_j/2}^{Qs_j}e/D\le\beta`$. Call this level $`s_*`$.

*Mass near zero at $`s_*`$.* Let $`m(\rho)=\mathbb M[R_{s_*}\le\rho]`$. If $`R\le\rho`$ then $`Y\le\rho+1`$ or $`N\ge1`$. So $`m(\rho)\le\frac{\widehat\varphi_g}2e^{\eta+\rho+1}+\mathbb M[N_{s_*}^2]\le C_2e^{\rho}`$, because $`\mathbb M[N^2]\le k+\int_0^{2\Delta} e\le2\Delta C_1`$.
Let $`z_1\gt 2`$ and $`R_{s_*}\le z_1\sqrt{s_*}`$. Since $`R_{s_*/2}\ge0`$, the increment of $`N`$ over the window $`(s_*/2,s_*)`$ is at most $`R_{s_*}`$ plus the increment of $`B`$. It is below $`-\sqrt{s_*}`$ with conditional probability at least $`p_1=\Phi(-\sqrt2(z_1+1))`$. So $`s_*p_1m(z_1\sqrt{s_*})\le\int_{s_*/2}^{s_*}e\le\beta s_*`$, that is $`m(z_1\sqrt{s_*})\le\beta/p_1`$.

*New policy.* Keep $`\pi`$ on $`(s_*,2\Delta)`$ and use the conditioned policy below $`s_*`$. By Lemma 5 the new $`e`$ satisfies, for $`D\le s_*`$, $`e(D)\le\mathbb M[K(z)]`$ with $`r(z)=R_{s_*}/\sqrt{s_*}`$, and $`\int_0^{s_*}e/D`$ has not increased. For $`r\ge2`$, $`\lambda(z)\le e^{-(r-1)^2/2}`$ and $`K\le r\,e^{-(r-1)^2/2}=:\bar K(r)`$, which is decreasing. So
$`\mathbb M[K]\le\beta/p_1+\int_{z_1}^\infty C_2e^{r\sqrt{s_*}}(-d\bar K(r))`$. Choose first $`z_1`$ so large that the integral is at most $`\frac14`$ (uniformly in $`s_*\le1`$), then $`\beta\le p_1/4`$. So $`e\le\frac12`$ on $`(0,s_*)`$ and $`\Psi(t)\ge t/2`$ there.
For $`s_*\le t\le Qs_*`$: $`\Psi(t)\ge\frac{s_*}2+(t-s_*)-\int_{s_*}^te\ge\frac{s_*}2-\beta Qs_*\ge\frac{s_*}4`$. For $`t\ge Qs_*`$, (2) with $`s=s_*`$ (it involves $`e`$ only on $`(s_*,t)`$) gives $`\Psi(t)\ge s_*`$, and the same for $`\Psi_{\rm end}`$. $`\square`$

**Lemma 7 (finiteness is open).** If $`s(\Delta,\eta,\gamma)\gt -\infty`$ then $`s(\Delta,\eta',\gamma')\gt -\infty`$ for all $`(\eta',\gamma')`$ close to $`(\eta,\gamma)`$. This includes $`\gamma=0`$, $`\gamma'\gt 0`$.

*Proof.* Let $`\rho,\rho'`$ be the densities of the starting point $`h`$ at level $`2\Delta`$. They are given by (1) with $`D=2\Delta`$, where $`q=\theta(h')`$ for $`\gamma=0`$. Fix $`\epsilon\gt 0`$ and write $`\rho'\le(1+\epsilon)\rho+\nu`$ with $`\nu=(\rho'-(1+\epsilon)\rho)_+`$. For $`h`$ large $`\rho'/\rho\to e^{\eta'-\eta}`$ uniformly, so $`\nu=0`$ there, and by dominated convergence $`\int(1+h^2)\nu\,dh\to0`$ as $`(\eta',\gamma')\to(\eta,\gamma)`$.
Use the policy of Lemma 6 for the part $`(1+\epsilon)\rho`$ and the conditioned policy from $`s=2\Delta`$, started at $`X=h`$, for the part $`\nu`$. For the latter $`e\le1`$ per unit mass, $`\kappa^2=2\Delta\lambda(h/\sqrt{2\Delta})^2\le C(1+h^2)`$, and $`\int e/D\le C(1+\log(1+|h|))`$ by Lemma 5.
So the total has $`\int_0^te\le(1+\epsilon)(1-c)t+\nu(\mathbb R)t`$, $`\int e/D\lt \infty`$ and $`k'\le(1+\epsilon)k+o(1)`$. For small $`\epsilon`$ and close parameters the conditions of Lemma 4 hold with $`c/2`$. $`\square`$

## 4. Jamming functional

In the jamming limit one uses $`G(0)=1`$ and $`f(0,h)=-\frac12h_-^2`$:

```math
H[x,\Delta,\eta,\gamma]=\frac12\int_0^{2\Delta}\frac{dD}{G}+\mathbb M\,f(2\Delta,\cdot),\qquad G(D)=1+\int_0^Dx .
```

For constant $`G=1`$ this is the function $`H(\Delta_r)`$ of Altieri and Zamponi (arXiv:1907.05513, Eq. (11)).

**Lemma 8.** If $`H[x,\Delta,\eta,\gamma]\le0`$ for one piecewise constant nonincreasing $`x\ge0`$, then $`s(\Delta,\eta,\gamma)=-\infty`$.

*Proof.* Let $`\Lambda`$ be large and $`G_\Lambda=\min(D,G(D)/\Lambda)`$. Then $`1/G_\Lambda\in\mathcal B`$. The cut $`\varepsilon`$ satisfies $`\Lambda\varepsilon=G(\varepsilon)=1+x(0)\varepsilon\in[1,2]`$. Scaling shows that the functional with $`(G/\Lambda,\ -\frac\Lambda2h_-^2)`$ has solution $`\Lambda f`$.
At level $`\varepsilon`$, $`\log\Phi(h/\sqrt\varepsilon)\le-h_-^2/(2\varepsilon)`$, and by Jensen $`\Lambda f(\varepsilon,h)\ge-\frac\Lambda2\mathbb E(h+\sqrt\varepsilon Z)_-^2\ge-\frac\Lambda2h_-^2-\frac{\Lambda\varepsilon}2\min(1,e^{-h^2/2\varepsilon}\,1_{h\gt 0}+1_{h\le0})`$. Since $`\frac\Lambda2h_-^2-\frac1{2\varepsilon}h_-^2=\frac{x(0)}{2}h_-^2`$, we get
$`\log\Phi(h/\sqrt\varepsilon)\le\Lambda f(\varepsilon,h)+\delta(h)`$ with a fixed nonincreasing $`\delta\ge0`$, $`\delta\le C(1+h_-^2)`$ and Gaussian decay for $`h\gt 0`$. The Parisi evolution from $`\varepsilon`$ to $`2\Delta`$ is a supremum over controls, the optimal control is upward ($`u=f'\ge0`$), and $`\delta`$ is nonincreasing. So the error at $`2\Delta`$ is at most $`\mathbb E\,\delta(h+B)`$, and its integral under $`\mathbb M`$ is a constant $`C`$.
Also $`\log\varepsilon+\Lambda\int_\varepsilon^{2\Delta}\frac{dD}G\le\log\frac2\Lambda+\Lambda\int_0^{2\Delta}\frac{dD}G`$. So $`S\le\Lambda H+\frac12\log\frac2\Lambda+C\to-\infty`$. $`\square`$

## 5. The theorem: a glass behind an infinite wall jams and does not yield

**Theorem A.** Let $`\eta\gt 0`$, $`0\lt \Delta_b\lt \widehat\varphi/2`$ and $`\gamma_1\ge0`$. Suppose
(i) $`s(\Delta_b,\eta,0)=-\infty`$ (wall), and (ii) $`s(\Delta_m,\eta,\gamma_1)\gt -\infty`$ for some $`\Delta_m\lt \Delta_b`$.
Let $`M(\gamma)=\sup_{0\lt \Delta\le\Delta_b}s(\Delta,\eta,\gamma)`$. Then there is $`\gamma_J`$ with $`\gamma_1\lt \gamma_J\lt \infty`$ such that

1. for $`0\le\gamma\lt \gamma_J`$, $`M(\gamma)`$ is finite and is attained, only at points of a fixed compact subset of $`(0,\Delta_b)`$ at positive distance from $`0`$,
2. $`M(\gamma)\to-\infty`$ as $`\gamma\uparrow\gamma_J`$, and $`s=-\infty`$ on all of $`(0,\Delta_b]`$ for $`\gamma\ge\gamma_J`$,
3. the reduced pressure of every maximiser tends to infinity as $`\gamma\uparrow\gamma_J`$.

So the glass defined as the maximum of $`s`$ behind the wall exists at every strain below $`\gamma_J`$, it cannot be lost through a merger with a minimum at finite entropy, and at $`\gamma_J\gt 0`$ it jams.

*Proof.* By Lemma 3 the wall stays for all $`\gamma\ge0`$ and $`M`$ is nonincreasing. Let $`\gamma_J=\sup\{\gamma:M(\gamma)\gt -\infty\}`$. By (ii) and Lemma 7, $`\gamma_J\gt \gamma_1`$.

*$`\gamma_J\lt \infty`$.* Take $`x=0`$. Then $`H=\Delta-\frac{\widehat\varphi}4\int_{-\infty}^0e^{h}h^2\,q(h+\eta)\,dh`$, where $`q`$ has $`v'=2\Delta+\gamma^2\zeta^2`$. As $`\gamma\to\infty`$, $`q\to1`$ uniformly in $`\Delta\le\Delta_b`$ for each $`h`$, so $`H\to\Delta-\frac{\widehat\varphi}2`$ uniformly, which is negative. Use Lemma 8.

*Small $`\Delta`$.* For $`x=0`$, $`\gamma=0`$ and $`\Delta\to0`$, $`H\to-\frac{\widehat\varphi_g}4\int_0^\eta e^y(\eta-y)^2dy\lt 0`$. By Lemmas 3 and 8 there is $`\Delta_0\gt 0`$ with $`s=-\infty`$ for $`\Delta\le\Delta_0`$ and all $`\gamma\ge0`$.

*Maximisers.* $`s`$ is upper semicontinuous, so $`M`$ is attained where it is finite, and not in $`(0,\Delta_0]\cup\{\Delta_b\}`$. The distance to $`\Delta_b`$ is bounded below for $`\gamma`$ in a compact subinterval of $`[0,\gamma_J)`$, by upper semicontinuity at $`\Delta_b`$. At $`\gamma=\gamma_J`$: if $`M(\gamma_J)\gt -\infty`$, Lemma 7 would give $`M(\gamma)\gt -\infty`$ for some $`\gamma\gt \gamma_J`$. So $`M(\gamma_J)=-\infty`$. The supremum over the compact set $`[\Delta_0,\Delta_b]`$ of a jointly upper semicontinuous function is upper semicontinuous, so $`\limsup_{\gamma\to\gamma_J}M(\gamma)\le M(\gamma_J)=-\infty`$.

*Pressure.* Choose $`\eta_0\lt \eta`$ so negative that $`\frac{\widehat\varphi_g}2e^{\eta_0}`$ times the constants of the conditioned policy from level $`2\Delta`$ gives $`e\le\frac12`$ and $`k\le\frac{\Delta_0}{2}`$ for all $`\Delta\in[\Delta_0,\Delta_b]`$, $`\gamma\le\gamma_J`$. This is possible because $`\rho\le\frac{\widehat\varphi_g}2e^{\eta_0+h}`$ and $`K`$ decays like a Gaussian for $`h\to\infty`$. Lemma 4 gives $`s(\Delta,\eta_0,\gamma)\ge-C_3`$ uniformly. At a maximiser $`\Delta_*`$ concavity in $`\eta`$ gives for every slope $`-p/d`$ of $`s(\Delta_*,\cdot,\gamma)`$ at $`\eta`$

```math
\frac pd\ \ge\ \frac{s(\Delta_*,\eta_0,\gamma)-s(\Delta_*,\eta,\gamma)}{\eta-\eta_0}\ \ge\ \frac{-C_3-M(\gamma)}{\eta-\eta_0}\ \longrightarrow\ \infty.\qquad\square
```

**Corollary A1 (every state in the trap, no uniqueness needed).** Keep the hypotheses of Theorem A and let $`F(\gamma)=\{\Delta\in(0,\Delta_b):s(\Delta,\eta,\gamma)\gt -\infty\}`$. Consider any state $`\Delta(\gamma)\in F(\gamma)`$, for example a local maximum of $`s`$ that need not be the highest one, which is followed from strain $`\gamma_1`$ upward. Suppose that it moves continuously, or, where its local maximum disappears, along a path at fixed $`\gamma`$ on which $`s`$ does not decrease. Then

1. the state never reaches $`\Delta_b`$, so it does not flow,
2. it can be followed until a strain $`\gamma'\le\gamma_J`$ at which its $`s`$ tends to $`-\infty`$,
3. at a local maximum $`\Delta\in F(\gamma)`$ every slope satisfies $`\frac pd\ge\frac{-C_3-s(\Delta,\eta,\gamma)}{\eta-\eta_0}`$, so its reduced pressure tends to infinity there.

*Proof.* 1. By Lemma 3 $`s(\Delta_b,\eta,\gamma)=-\infty`$ for all $`\gamma\ge0`$. On each part of the motion $`s`$ is finite, so the path does not contain $`\Delta_b`$. 2. Suppose the motion is defined for $`\gamma\lt \gamma'`$ and $`s\ge-c`$ along a sequence $`\gamma_n\uparrow\gamma'`$. The points lie in $`[\Delta_0,\Delta_b]`$. Let $`\Delta'`$ be a limit point. By joint upper semicontinuity $`s(\Delta',\eta,\gamma')\ge-c`$, so $`\Delta'\in F(\gamma')`$, and by Lemma 7 it stays in $`F(\gamma)`$ for slightly larger $`\gamma`$. So the state has not ended at $`\gamma'`$. Since $`F(\gamma)`$ is empty for $`\gamma\ge\gamma_J`$, an end exists, and $`s\to-\infty`$ there. 3. The bound in the proof of Theorem A uses only $`\Delta\in[\Delta_0,\Delta_b]`$ and concavity in $`\eta`$, not that $`\Delta`$ is the highest maximum. $`\square`$

So behind an infinite wall the words "jams before it yields" hold for the maximiser of $`s`$ and for every other followed state as well. If there are several local maxima they may jam at different strains, all at most $`\gamma_J`$. The upper bounds on $`\gamma_J`$ in Theorem C hold for all of them, the lower bounds hold for the maximiser.

In statement 1 of Theorem A "fixed compact subset" means: fixed for $`\gamma`$ in each compact subinterval of $`[0,\gamma_J)`$.

**Corollary B (the jamming line).** Let $`\eta^*(\Delta,\gamma)=\sup\{\eta:s(\Delta,\eta,\gamma)\gt -\infty\}`$. By Lemma 7 finiteness is the same as $`\eta\lt \eta^*`$. The jamming strain of the trapped glass at density $`\eta`$ is where the local maximum of $`\eta^*(\cdot,\gamma)`$ sinks to $`\eta`$. The line of jamming points is therefore the line of local maxima of $`\eta^*(\cdot,\gamma)`$ in $`\Delta`$.
It ends at the strain $`\gamma_c`$ where this maximum merges with the minimum that forms the wall, that is where $`\partial_\Delta\eta^*=\partial^2_\Delta\eta^*=0`$. This is the condition under which Urbani and Zamponi (arXiv:1610.06804, item (iii) of the section "Marginal stability") state that the jamming and yielding lines merge ($`\Delta(1)=0`$ and $`\lambda_L=0`$). The condition is theirs. New here are the proof that the jamming line exists for poorly annealed glasses and the location of its end.

**Lemma 9 (jamming strain is monotone in density).** With the same $`\Delta_b`$, $`\gamma_J`$ is nonincreasing in $`\eta`$. This follows from Lemma 3. So bounds on $`\gamma_J`$ at one density hold in one direction for all others.

# Part B. Certificates

## 6. Finite entropy from a discrete policy

Let $`2\Delta\gt D_0\gt D_1\gt \dots\gt D_{L-1}\gt D_L=0`$, $`\beta_l(x)=b_l\,w_{s_l}(x)`$ with $`0\le b_l\lt 1`$ and $`w_s(x)=\mathbb E(x+sZ)_-=s\Phi'(x/s)-x\Phi(-x/s)`$. Let $`X_0=Y_{D_0}`$ and $`X_{l+1}=X_l+\beta_l(X_l)+\xi_l`$, where $`\xi_l`$ is the increment of $`B`$ on $`(D_{l+1},D_l)`$. Let $`X_{\rm end}=X_L`$ and

```math
N_0=\min(X_{\rm end},0)-\sum_l\beta_l(X_l),\qquad N_D=\mathbb E[N_0|\mathcal F_D].
```

Since $`Y_0=X_{\rm end}-\sum\beta_l`$, $`R_0=\max(X_{\rm end},0)\ge0`$. Put $`m_L(x)=\min(x,0)`$, $`m_l(x)=-\beta_l(x)+\mathbb E\,m_{l+1}(x+\beta_l(x)+\xi_l)`$,

```math
V_l=\mathbb M\,\mathrm{Var}(m_{l+1}(X_{l+1})|X_l),\quad \Sigma_l=\mathbb M[m_l'(X_l)^2]\ (l\lt L),\quad \Sigma_L=\mathbb M[X_{\rm end}\lt 0],\quad E_{\rm tot}=\mathbb M[N_0^2],\quad T_l=\sum_{j\gt l}V_j .
```

**Lemma 10.** Suppose $`\Sigma_L\lt 1`$, and for $`l\lt L-1`$ that $`T_l\lt D_{l+1}`$ and, if $`\Sigma_{l+1}\gt 1`$, also $`T_l+V_l\lt D_{l+1}+V_l/\Sigma_{l+1}`$. Suppose the same two conditions for the top interval $`(D_0,2\Delta)`$ with $`T=\sum_{j\ge0}V_j`$, $`V=E_{\rm tot}-T`$, slope $`\Sigma_0`$ and lower end $`D_0`$, and $`E_{\rm tot}\lt 2\Delta`$. Then $`s(\Delta,\eta,\gamma)\gt -\infty`$.

*Proof.* Let $`n(D)=\mathbb M[N_D^2]`$, so $`\int_0^te=n(0)-n(t)`$. Inside a layer $`N_D`$ is a function $`g(D,Y_D)`$ plus terms fixed at the start of the layer, with $`\sigma=\partial_hg`$, and $`\partial_hg(D,Y_D)`$ is a martingale. So $`e=\mathbb M[\sigma^2]`$ is nonincreasing in $`D`$ and $`t\mapsto\int_0^te`$ is concave on each layer.
At $`t=D_{l+1}`$ its value is $`T_l`$, its right slope is $`\Sigma_{l+1}`$ (the derivative of $`m_{l+1}`$ at $`X_{l+1}`$), and at $`t=D_l`$ its value is $`T_l+V_l`$. So on the layer it is at most $`\min(T_l+\Sigma_{l+1}(t-D_{l+1}),T_l+V_l)`$. The conditions say that this is $`\lt t`$ at the left end and, if the slope exceeds 1, at the crossing point $`t=D_{l+1}+V_l/\Sigma_{l+1}`$. So $`\Psi(t)\gt 0`$ on the closed layer. In the last layer $`e\le\Sigma_L\lt 1`$. On the top interval the same argument holds, and $`\Psi_{\rm end}=2\Delta-E_{\rm tot}\gt 0`$.
By compactness $`\Psi(t)\ge ct`$ for all $`t`$. It remains to make $`\int_0e/D`$ finite. Keep the policy on $`(\delta,2\Delta)`$ and use the conditioned policy on $`(0,\delta)`$, $`\delta\lt D_{L-1}`$. There $`e\le\mathbb M[K(z)]`$ with $`r(z)=R_\delta/\sqrt\delta=\mathbb E(X_\delta/\sqrt\delta+Z)_+`$, where $`X_\delta`$ is the driftless path of the last layer. As $`\delta\to0`$, $`K(z)\to1`$ where $`X_0\lt 0`$ and $`K(z)\to0`$ where $`X_0\gt 0`$, with an integrable bound. So $`e\le\Sigma_L+o(1)\lt 1`$ on $`(0,\delta)`$, and $`\Psi(t)\ge c't`$ still holds.
By Lemma 5(iii) $`\int_0^\delta e/D\le\mathbb M[C(1+\log(1+\sqrt\delta/R_\delta))]`$ on $`z\le0`$, and $`\log(\sqrt\delta/R_\delta)\le C+X_\delta^2/\delta`$, which is integrable. On $`z\gt 0`$ the bound $`-2\log\Phi(z)`$ decays like a Gaussian. Lemma 4 applies. $`\square`$

## 7. Error bounds of the quadratures

**Trapezoid rule.** If $`F`$ is analytic in $`|\mathrm{Im}\,u|\lt y'`$ for some $`y'\gt y`$ and integrable on the lines $`|\mathrm{Im}\,u|\le y`$, then $`|h\sum_jF(u_0+jh)-\int F|\le\frac{1}{e^{2\pi y/h}-1}\int(|F(u+iy)|+|F(u-iy)|)du`$.

**Lemma 11 (strip bounds for the policy).** Let $`\theta=\frac14`$, $`y=\theta\min_ls_l`$, $`\hat\theta=e^{\theta^2/2}`$, $`S^2=\max s_l^2+D_0`$, $`\tau=\sum_lb_ly\theta`$. Define $`C_L=e^{y^2/2D_{L-1}}`$ and $`C_l=b_l\hat\theta+(1+0.8\,\theta\hat\theta\, b_l+10^{-8})C_{l+1}`$. Put $`C=C_0+\hat\theta\sum b_l`$. Then for $`|\mathrm{Im}\,z|\le 0.99\,y`$, $`x=\mathrm{Re}\,z`$: $`|m_l(z)|\le C\,w_S(x-\tau)`$ and $`|m_l'(z)|\le2C\,\Phi(-(x-\tau)/S)`$.

*Proof.* $`|\Phi'(x+iv)|=e^{v^2/2}\Phi'(x)`$, so $`|\Phi(x+iv)|\le e^{v^2/2}\Phi(x)`$ and $`|w_s(x+iv)|\le e^{v^2/2s^2}w_s(x)`$. Also $`|\mathrm{Im}\,\Phi(x+iv)|\le e^{v^2/2}v\,\mathbb E|Z|\le0.8\,v\,e^{v^2/2}`$, and $`-2\Phi(-\frac{\pi}{2v})e^{v^2/2}\le\mathrm{Re}\,\Phi(x+iv)\le e^{v^2/2}\Phi(x)`$, because $`\cos(vt)\ge0`$ for $`|t|\le\pi/2v`$. For $`v\le\frac14`$ the lower bound is above $`-4\cdot10^{-10}`$.
With $`\beta_l'=-b_l\Phi(-z/s_l)`$ this gives: the imaginary part of $`z+\beta_l(z)`$ is at most $`(1+4\cdot10^{-10})|\mathrm{Im}\,z|`$ in size, its real part is at least $`x-b_ly\theta`$ (as $`\beta_l(x)\ge0`$), and $`|1+\beta_l'(z)|\le1+0.8\,\theta\hat\theta b_l+10^{-8}`$. An imaginary shift of $`z`$ is moved into the analytic function: $`\mathbb E\,m(z+\xi)=\int m(u+i\,\mathrm{Im}z)\,\phi(u-\mathrm{Re}z)du`$. In the last layer $`\mathbb E\min(z+\xi,0)=-w_{\sqrt{D_{L-1}}}(z)`$.
Induction over the layers with $`\mathbb E\,w_s(x+\sqrt dZ)=w_{\sqrt{s^2+d}}(x)`$, and monotonicity of $`w_s(x)`$ in $`s`$ and in $`x`$, gives the first bound. The second follows in the same way from $`\mathbb E\,\Phi(-(x+\sqrt dZ)/s)=\Phi(-x/\sqrt{s^2+d})`$ and $`\Phi(-x/s)\le2\Phi(-x/S)`$ for $`s\le S`$. $`\square`$

*Total error.* The program uses a grid of step $`h`$ with $`2\pi y/h=44`$ on $`[-A,B]=[-24,16]`$, and cuts the Gaussian kernels at 10 standard deviations. A kernel of variance $`d_l`$ has modulus $`e^{y^2/2d_l}`$ times its real value on the lines $`\mathrm{Im}=\pm y`$. Each of $`V_l,\Sigma_l,E_{\rm tot}`$ is obtained by at most $`2L+6`$ nested trapezoid sums of functions bounded by $`4C^2`$ times $`w_S(x-\tau)^2`$ (or $`\Phi(-(x-\tau)/S)`$), and averaging does not increase errors. Since $`w_S(x)^2\le\mathbb E(x+SZ)_-^2`$ and $`\int e^x\,\mathbb E(x-\tau+SZ)_-^2dx=2e^{\tau+S^2/2}`$, the sum of all errors in all $`V_l`$ together is bounded with $`\mathcal K_0=32(L+4)C^2`$ and $`\mathcal K=L\mathcal K_0`$ by the following terms, which `policy_error` evaluates.
(a) Strip error: $`\mathcal K\frac{2}{e^{43.5}-1}e^{y^2/2\min d_l}e^{y^2/2(2\Delta-D_0)}\widehat\varphi_ge^{\eta+\tau+S^2+1}`$ (the factor for $`\rho_{D_0}`$ is the bound of $`|q|`$ on the strip).
(b) Paths below $`-A`$: as $`\beta_l\ge0`$, a path lies above the driftless path with the same noise, so the driftless path is below $`-A`$ too. Starts below $`-A/2`$ have density at most $`\frac{\widehat\varphi_g}2e^{\eta+x}q(\eta-A/2)`$. Starts above $`-A/2`$ need a Gaussian step of size $`A/2`$.
(c) Paths above $`B`$: $`w_S(x-\tau)^2`$ with the Gaussian decay $`e^{-(B-\tau)^2/2S^2}`$ against $`e^x`$.
(d) Kernel tails: $`2\Phi(-10)`$ times $`(A+2)^2`$ times the total mass $`\frac{\widehat\varphi_g}2e^{\eta+B}`$.
(e) The error of $`q`$ (Lemma 12).
(f) Rounding. Two parts are added. *Sums:* with $`n`$ grid points all sums that enter one number have together at most $`3n`$ terms, and unit round-off is below $`1.2\cdot10^{-16}`$. The absolute sum for one $`V_l`$ is at most $`4C^2\widehat\varphi_ge^{\eta+\tau+S^2/2}`$. So this part is below $`1.2\cdot10^{-16}\,n\,\mathcal K_0\,\widehat\varphi_ge^{\eta+\tau+S^2+1}`$, because $`12L\le32(L+4)`$.
*Function values:* $`\Phi`$, $`\log\Phi`$ and $`\Phi'`$ are taken to have relative error below $`10^{-13}`$ on $`[-20,20]`$. This is a property of the library. It is tested against 160-digit arithmetic (largest error found $`5.6\cdot10^{-14}`$), not proved. Arguments $`u`$ of the kernels are differences of numbers below $`30`$, so their absolute error is below $`1.6\cdot10^{-14}`$ before division by $`\sqrt{d_l}`$. Since $`|u|\phi_d(u)/d\le1.22\,\phi_{2d}(u)/\sqrt d`$ (the maximum of $`\sqrt2\,v e^{-v^2/4}`$ is $`2e^{-1/2}\lt 1.22`$), such an error changes a kernel sum by at most $`1.22\cdot1.6\cdot10^{-14}/\sqrt{d_l}`$ times the same sum with the kernel of variance $`2d_l`$. With the wider kernel the bound of the sum changes from $`e^{S^2/2}`$ to at most $`e^{S^2}`$, since $`d_l\le S^2`$. Each layer kernel enters a number $`V_l`$ at most four times, and at most $`4L+6`$ function values are multiplied. Put $`\epsilon_r=(4L+6)10^{-13}+4\sum_l1.6\cdot10^{-14}/\sqrt{d_l}`$. Then the error of all $`V_l`$ together is at most $`1.22\,\epsilon_r\cdot4LC^2\widehat\varphi_ge^{\eta+\tau+S^2}`$. Since $`\frac{32e}{20}(L+4)\gt 1.22\cdot4L`$ for $`L\le32`$, this is below $`\epsilon_r\mathcal K_0\widehat\varphi_ge^{\eta+\tau+S^2+1}/20`$, which is the term that the program adds.
The sum of (a) to (f) is printed for each policy. It is below $`5\cdot10^{-6}`$, and every inequality of Lemma 10 is required with $`2\cdot10^{-5}`$ to spare. The smallest margin that remains after this allowance is $`3.0\cdot10^{-5}`$.

*Test of Lemma 11.* `src/test_strip_bound.py` evaluates $`m_l`$ and $`m_l'`$ at complex arguments for the five policies. The largest ratio to the stated bounds is $`0.546`$ for $`m_l`$ and $`0.484`$ for $`m_l'`$. A ratio above 1 would contradict the lemma.

**Lemma 12 (the average over $`\zeta`$).** The trapezoid rule with $`221`$ nodes on $`[-9,9]`$ (step $`18/220`$) for $`q(h')`$ has error at most $`\omega(h')=10^{-13}(1+\frac12e^{|h'|/2})`$ if $`a_0:=2\Delta-D\gt 0.19\,\gamma^2`$ and $`\gamma\lt 1`$.

*Proof.* Use the strip of half width $`y=0.43`$. There $`v'=a_0+\gamma^2\zeta^2`$ has real part at least $`a_0-0.185\gamma^2\gt 0`$. Let $`w=h'v'^{-1/2}+\frac12v'^{1/2}`$. Then $`\mathrm{Re}\,w^2=h'^2\mathrm{Re}\frac1{v'}+h'+\frac14\mathrm{Re}\,v'\ge h'`$. For $`\mathrm{Re}\,w\le0`$, $`|\Phi(w)|\le\frac12e^{-\mathrm{Re}(w^2)/2}`$, by $`|\Phi(x+iv)|\le e^{v^2/2}\Phi(x)`$ and $`\Phi(x)\le\frac12e^{-x^2/2}`$. For $`\mathrm{Re}\,w\gt 0`$ use $`\Phi(w)=1-\Phi(-w)`$. So $`|\Phi(w)|\le1+\frac12e^{|h'|/2}`$ on the strip. The factor in front is $`\frac{2}{e^{33.02}-1}e^{0.43^2/2}\lt 1.1\cdot10^{-14}`$, the cut at $`|\zeta|=9`$ adds less than $`10^{-18}`$, and the summation of the $`221`$ terms adds less than $`3\cdot10^{-14}`$. The relative error of the function values in the terms is counted in item (f) above and in the allowance of Section 8. $`\square`$

## 8. Infinite walls and bounds on the jamming strain

By Lemma 8 it is enough to show $`H\lt 0`$ for a trial function. One step: $`x=x_1`$ on $`(0,D_0)`$, $`0`$ above. Then $`f(D_0,\cdot)`$ is explicit,

```math
f_1(h)=\frac1{x_1}\log\Big[\Phi\Big(\frac h{\sqrt{D_0}}\Big)+\frac{1}{\sqrt g}e^{-x_1h^2/2g}\,\Phi\Big(-\frac h{\sqrt{D_0g}}\Big)\Big],\quad g=1+x_1D_0,\qquad \frac12\int_0^{2\Delta}\frac{dD}G=\frac12\Big[\frac{\log g}{x_1}+\frac{2\Delta-D_0}g\Big].
```

*Monotone sums.* In $`\mathbb M f=\frac{\widehat\varphi_g}2\int e^{h'}q(h')f(D_0,h)dh`$ the weight $`e^{h'}q`$ is increasing and $`|f|`$ is decreasing. So on a cell $`[h_i,h_{i+1}]`$ the integrand $`e^{h'}q|f|`$ is at least its weight at the left end times $`|f|`$ at the right end. The sum over cells is a lower bound of $`|\mathbb Mf|`$ without any error term. The error $`\omega`$ of $`q`$ is subtracted. For the two-step trial the inner average $`\mathbb E\,e^{x_1f_1(h+\sqrt dZ)}`$ of an increasing function is bounded above by exact Gaussian cell masses times the value at the right end of the cell, plus the two tails.

*Rounding in these sums.* The cell sums are written for $`1-e^{x_1f_1}\ge0`$. All their terms have one sign, and the Gaussian cell masses are differences taken in the tail where they are small, so no cancellation occurs. With about $`1.2\cdot10^5`$ terms the relative error of summation is below $`3\cdot10^{-11}`$. The function $`f_1`$ was compared with 140-digit arithmetic at all parameters used in the certificates, and its largest relative error is $`5.7\cdot10^{-9}`$. At a wall $`|\mathbb Mf|`$ is within one percent of the entropic term. The program adds $`10^{-7}`$ times the entropic term to every upper bound of $`H`$, and the constant trial below $`\Delta_1`$ has the same allowance. This covers all rounding, provided the library functions have the accuracy that was tested. The smallest certified gap is $`5\cdot10^{-6}`$.

*All $`\Delta`$ at once.* Fix a trial $`(D_0,x_1)`$ and $`\Delta\in[\Delta_L,\Delta_R]`$, $`2\Delta_L\gt D_0`$. The entropic term is at most its value at $`\Delta_R`$. By the computation in Lemma 3, $`\int e^{h'}q|f|`$ is nondecreasing in $`v'`$, so it is at least its value with $`v'=2\Delta_L-D_0+\gamma^2\zeta^2`$. This bounds $`H`$ above on the whole interval. The program covers $`(\Delta_1,3]`$ with such intervals. Below $`\Delta_1`$ it uses $`x=0`$: $`H\lt 0`$ if $`\Delta\lt \frac{\widehat\varphi_g}4\int_{-\infty}^0e^{h'}h^2q(h')|_{\Delta=0}dh`$ with $`h'=h+\eta`$, where the right side is again bounded below by monotone sums in $`h`$ and $`\zeta`$ over $`h'\lt 0`$. If $`H\lt 0`$ for all $`\Delta\in(0,3]`$ at strain $`\gamma`$, then $`\gamma_J\le\gamma`$.

**Theorem C (certified, $`\widehat\varphi_g=5.5`$).** Let $`\Delta_b=3`$.
1. For every $`\widehat\varphi\in[7.454,7.730]`$ the hypotheses of Theorem A hold with $`\gamma_1=0`$, $`\Delta_m=0.35`$. So the glass, defined as the maximiser of $`s`$ behind the wall, jams at a strain $`\gamma_J(\widehat\varphi)\gt 0`$ with diverging pressure. By Corollary A1 every other state followed behind the wall jams too, and none of them flows.
2. $`0.25\lt \gamma_J(7.49)\le0.34`$, $`0.20\lt \gamma_J(7.56)\le0.28`$, $`0\lt \gamma_J(7.68)\le0.17`$. By Lemma 9, $`\gamma_J\gt 0.25`$ on $`[7.454,7.495]`$ and $`\gamma_J\leq 0.34`$ on $`[7.49,7.73]`$.
3. At $`\gamma=0.30`$ and $`\widehat\varphi\in[7.416,7.442]`$, $`s`$ is finite at $`\Delta=0.72`$ and $`-\infty`$ at $`\Delta=2.6`$. So for each of these densities there is a jamming strain $`\gamma_J\gt 0.30`$, with diverging pressure, for the glass behind this wall.
4. For $`\widehat\varphi_g=5.0`$ and $`\widehat\varphi\in[7.339,7.346]`$ the hypotheses of Theorem A hold with $`\gamma_1=0`$, $`\Delta_m=0.5`$, $`\Delta_b=2.1`$.

*Proof.* The walls are in Claims 1 and 4 of `verify.py` at the lower density of each window (Lemma 3 extends them upward). Finiteness is checked at the upper density (Lemma 3 extends it downward). $`\Delta_b\lt \widehat\varphi/2`$ holds. Part 2 combines the policies at $`\gamma=0.25`$ (valid up to $`7.495`$) and $`0.20`$ (valid up to $`7.565`$) with the covers. For part 3 repeat the proof of Theorem A from $`\gamma=0.30`$ with wall $`\Delta_b=2.6`$. The proof does not change, because it uses the wall only from the starting strain on. $`\square`$

## 9. The compression: the glass is behind the barrier from the start

At $`\gamma=0`$ and $`\widehat\varphi_g=5.5`$ we compare $`s`$ at $`\Delta=3`$ with $`s`$ at smaller $`\Delta`$, at finite pressure.

**Policy.** Levels $`2\Delta\gt D_0\gt \dots\gt D_{L-1}=\delta\gt 0`$. Above $`\delta`$ the discrete layers of Section 6, below $`\delta`$ the conditioned policy of Section 3, started at $`X_{L-1}=z\sqrt\delta`$. Then $`N_\delta=-\sqrt\delta\,\lambda(z)-\sum_{l\lt L-1}\beta_l`$. So the recursion of Section 6 holds with $`m_{L-1}(x)=-\sqrt\delta\lambda(x/\sqrt\delta)`$ and $`m_{L-1}'=K(x/\sqrt\delta)`$. Put $`E_\delta=\mathbb M[N_\delta^2]`$,
$`J=\int_0^\delta e\frac{dD}D=\mathbb M[-2\log\Phi(z)-\lambda(z)^2]`$ (Lemma 5), $`\hat\Psi(t)=\int_\delta^t(1-e)`$ and $`\hat\Psi_{\rm end}=2\Delta-\delta-E_\delta`$.

**Lemma 13.** Let $`e\le\bar e\lt 1`$ on $`(0,\delta)`$, $`\hat\Phi(t)=\min\{\hat\Psi_{\rm end},\inf_{u\ge t}\hat\Psi(u)\}`$ for $`t\ge\delta`$, $`\rho=\max(-\hat\Phi(\delta),0)/(\delta(1-\bar e))\lt 1`$. Then

```math
2s(\Delta,\eta,0)\ \ge\ \log\delta-J+(1-\bar e)\log(1-\rho)+\int_\delta^{2\Delta}\frac{\hat\Phi'(D)}{D}dD .
```

*Proof.* Let $`a\in\mathcal B`$ and let $`A=a(\delta)`$. As in Lemma 4, $`\int_\delta^{2\Delta}a\,d\hat\Psi-a(2\Delta)k\ge A\hat\Phi(\delta)+\int_\delta^{2\Delta}a\hat\Phi'\ge A\hat\Phi(\delta)+\int_\delta^{2\Delta}\hat\Phi'/D`$. Note $`\hat\Phi(\delta)\le\hat\Psi(\delta)=0`$. On $`(0,\delta)`$, $`a\ge\max(1/D,A)`$. So
$`\log\varepsilon+\int_\varepsilon^\delta a(1-e)-\int_0^\varepsilon e/D\ge\log\delta-J+(1-\bar e)\int_{1/A}^\delta(A-\frac1D)dD`$, where the last term is absent if $`A\le1/\delta`$. With $`u=\max(A\delta,1)`$ the sum is at least $`\log\delta-J+(1-\bar e)[u-1-\log u-\rho u]`$ plus the integral. The bracket is smallest at $`u=1/(1-\rho)`$ with value $`\log(1-\rho)`$. $`\square`$

The program bounds $`\int_\delta^te`$ on each layer from above by the concave bound of Lemma 10. Then $`\hat\Psi`$ is bounded below by a piecewise linear function, and $`\int\hat\Phi'/D`$ by the lower sum $`\sum(\hat\Phi(t_{i+1})-\hat\Phi(t_i))/t_{i+1}`$.

**Lemma 14 (energy inside the cage).** Let $`\tau=\log(\delta/D)`$. For the conditioned policy $`\mathbb M[K]`$ at level $`D`$ is nonincreasing in $`\tau`$, and $`e(D')\le e(D)+0.17\,(\tau'-\tau)\,\mathbb M[K]_D`$ for $`\tau'\gt \tau`$.

*Proof.* $`\sigma=K(X_D/\sqrt D)`$ has drift $`-\sigma+\sigma^2`$ and quadratic variation rate $`K'^2`$ in $`\tau`$ (proof of Lemma 5 and $`K=-\lambda'`$). So $`\frac{d}{d\tau}\mathbb E\sigma^2=\mathbb E[K'^2-2K^2(1-K)]`$. It remains to show $`F=K'^2/K-2K(1-K)\le0.17`$.
Here $`K'=\lambda-K(r+\lambda)`$ with $`r=z+\lambda`$, and $`1-K`$, $`-K'`$ are the variance and third cumulant of a unit Gaussian around $`z`$ conditioned to be positive, which has mean $`r`$.
For $`z\le-10`$ this variable is stochastically below an exponential variable of rate $`|z|`$, so $`|K'|\le7/|z|^3`$, $`K\ge0.98`$ and $`F\lt 10^{-4}`$.
For $`z\ge4`$, $`|K'|\le\max(\lambda,K(r+\lambda))`$, so $`F\le\max(\lambda/r,\lambda r(r+\lambda)^2)\lt 0.009`$.
On $`[-10,4]`$, $`r\ge1/10.3`$ and $`r\le4.001`$, so $`|K'/K|=|-r+(1-K)/r|\le10.3`$, $`|K''/K|\le1+106+106+106\lt 320`$ and $`|F'|\le(640+106+2)|K'|\le7800`$. The program takes the maximum of $`F`$ on a grid of step $`10^{-5}`$ and adds $`7800\cdot10^{-5}/2=0.039`$. The result is $`0.163`$. $`\square`$

The density at level $`D`$ is explicit: $`\rho_D(x')=\Phi(x'/\sqrt D)\int\rho_\delta(x)\,\phi_{\delta-D}(x'-x)/\Phi(x/\sqrt\delta)\,dx`$. The program evaluates $`e(D)`$ on a grid of step $`0.02`$ in $`\tau`$, adds the increment of Lemma 14, and stops when $`\mathbb M[K]`$ is below the maximum found so far. From there on $`e\le\mathbb M[K]`$. Starts below $`-30\sqrt\delta`$ are counted with $`K=1`$.

**Lemma 15 (quadrature).** The errors are bounded as in Section 7 with $`y=\frac14\min(\sqrt\delta,s_l:b_l\gt 0)`$, $`S^2=D_0+\max(2\delta,s_l^2:b_l\gt 0)`$ and start constant $`C_{L-1}=5.4`$.

*Proof.* For $`|v|\le\frac14`$: $`|\Phi(x+iv)|\ge\mathrm{Re}\int_0^\infty\phi(x-t)e^{itv}dt\ge\Phi(x)(1-\frac{v^2}2(1+x\,r(x)))`$, up to the factor $`e^{v^2/2}\ge1`$ and a phase. This is at least $`0.92\,\Phi(x)`$ for $`x\le1`$. For $`x\ge1`$, $`|\Phi(x+iv)|\ge1-e^{v^2/2}\Phi(-x)\ge0.83`$.
So on the strip $`|\lambda|\le1.25\lambda(x)`$, $`|r|\le1.25r(x)`$, $`|K|\le1.57K(x)`$, $`|\log\Phi(z)|\le|\log\Phi(x)|+0.32\lambda(x)`$.
On the real line, with $`w=w_{\sqrt2}`$ and $`P(u)=\Phi(-u/\sqrt2)`$: for $`u\le0`$, $`\lambda\le|u|+0.8`$, $`w\ge\max(|u|,0.56)`$, $`P\ge\frac12`$, $`K\le1`$. For $`u\ge0`$, $`\lambda\le2\Phi'(u)`$, $`w\ge\sqrt2\,\Phi'(u/\sqrt2)/(3+u^2/2)`$ and $`P\ge\Phi'(u/\sqrt2)/(1+u/\sqrt2)`$. This gives $`\lambda\le4.25\,w`$, $`K\le6P`$ and, for $`j=-2\log\Phi-\lambda^2`$ on the strip, $`|j|\le12(w^2+P)`$.
With $`1.25\cdot4.25\lt 5.4`$, $`1.57\cdot6\lt 2\cdot5.4`$ and $`12\lt 4\cdot5.4^2`$ the induction of Lemma 11 starts at level $`\delta`$ and gives the same form of bounds. In the sums for $`e(D)`$ the grid in $`x'`$ is refined by the factor $`\lceil e^{\tau/2}\rceil`$, so that the ratio of strip and step stays the same, and the smallest kernel variance is $`(1-e^{-0.02})\delta\gt 0.0198\,\delta`$. $`\square`$

*Rounding.* The formulas $`r=z+\lambda`$ and $`K=\lambda r`$ lose digits for very negative $`z`$. For $`z\le-5`$ the program takes $`r`$ from a continued fraction for $`1/\lambda`$, all of whose terms are positive, and $`j`$ from a form without cancellation. Against arithmetic with more than 50 digits for $`z\in[-10^5,20]`$ the largest errors are $`2.1\cdot10^{-14}`$ for $`\lambda`$ and $`1.5\cdot10^{-13}`$ for $`r`$ (relative), $`1.5\cdot10^{-13}`$ for $`K`$ and $`2.8\cdot10^{-13}`$ for $`j`$ (absolute). The rounding term (f) of Section 7 is included in the error bound, with the kernel variance $`0.0198\,\delta`$ added to the list of the $`d_l`$.

The bound is below $`10^{-5}`$ for every policy, and $`5\cdot10^{-5}`$ is added in the unfavourable direction to every $`V_l,\Sigma_l,J,E_\delta`$, $`\mathbb M[K]`$ and $`e`$.

**Barrier.** Trial $`x=1`$ on $`(0,\varepsilon)`$, $`x_1`$ on $`(\varepsilon,D_0)`$, $`0`$ above. $`f(D_0,h)=\frac1{x_1}\log\mathbb E\,\Phi((h+\sqrt{D_0-\varepsilon}Z)/\sqrt\varepsilon)^{x_1}`$ is bounded above by cell sums and the integral by monotone sums, as in Section 8. The entropic part is $`\frac12[\log\varepsilon+\frac1{x_1}\log\frac{G_0}\varepsilon+\frac{2\Delta-D_0}{G_0}]`$, $`G_0=\varepsilon+x_1(D_0-\varepsilon)`$.

**Theorem D (certified, Claim 3).** Let $`\widehat\varphi_g=5.5`$, $`\gamma=0`$. For every $`\widehat\varphi\in[5.5,7.4549]`$, $`\max_{0\lt \Delta\lt 3}s\gt s(3)+0.018`$. For $`\widehat\varphi\ge7.454`$, $`s(3)=-\infty`$. So the glass stays behind the barrier at $`\Delta=3`$ during the whole compression, and behind an infinite wall when it is sheared.

*Proof.* On each of 11 intervals $`[\eta_i,\eta_{i+1}]`$ that cover $`[0,\log(7.4549/5.5)]`$, $`s(\Delta_i,\eta)\ge s(\Delta_i,\eta_{i+1})`$ and $`s(3,\eta)\le s(3,\eta_i)`$ by Lemma 3. The program checks that the lower bound of the first exceeds the upper bound of the second by more than $`0.018`$. $`\square`$

At $`\eta=0`$ the same program gives $`-1.2256\lt s(0.419,0,0)\lt -1.2171`$ for the glass as prepared. So the prepared glass is the state at $`\Delta\simeq0.42`$, far inside the barrier.

# Part C. Numerical results (not certified)

## 10. Where the jamming line joins the yielding boundary

Method. For $`k`$ steps, $`\eta^*_k(\Delta,\gamma)`$ is the minimum over the $`2k`$ parameters of the root of $`H=0`$. It is an upper bound of $`\eta^*`$ and decreases with $`k`$. By Proposition 2 there are no false minima in the limit. The end point is the solution of $`\partial_\Delta\eta_k^*=\partial_\Delta^2\eta_k^*=0`$. Table for $`\widehat\varphi_g=5.5`$:

| $`k`$ | $`\gamma_c`$ | $`\widehat\varphi_c`$ | $`\Delta_c`$ |
|---|---|---|---|
| 1 | 0.404384 | 7.400191 | 1.7331 |
| 2 | 0.421001 | 7.363391 | 1.6836 |
| 3 | 0.422063 | 7.359536 | 1.6701 |
| 4 | 0.422163 | 7.358741 | 1.6658 |
| 5 | 0.422157 | 7.358509 | 1.6641 |
| 6 | 0.422143 | 7.358426 | 1.6634 |
| 7 | 0.422131 | 7.358391 | 1.6631 |

The last differences shrink by a factor between 0.4 and 0.9 per step. We quote $`\gamma_c=0.4221(1)`$, $`\widehat\varphi_c=7.3584(2)`$, $`\Delta_c=1.663(1)`$. The errors are estimates from the sequence, not bounds. Changing the grid moves the values by less than $`10^{-6}`$.

Jamming line (maximum) and wall (minimum) for $`k=4`$:

| $`\gamma`$ | $`\widehat\varphi_J`$ (max) | $`\Delta`$ | wall (min) | $`\Delta`$ |
|---|---|---|---|---|
| 0 | 7.7512 | 0.357 | 7.4448 | 3.241 |
| 0.10 | 7.7137 | 0.393 | 7.4411 | 3.196 |
| 0.20 | 7.6168 | 0.507 | 7.4294 | 3.050 |
| 0.30 | 7.4934 | 0.726 | 7.4081 | 2.765 |
| 0.36 | 7.4211 | 0.954 | 7.3888 | 2.472 |
| 0.40 | 7.3785 | 1.219 | 7.3714 | 2.150 |
| 0.415 | 7.3646 | 1.405 | 7.3633 | 1.939 |

The jamming line bends to lower densities with strain. The range of working densities with shear jamming is $`\widehat\varphi_c\simeq7.358\lt \widehat\varphi\lt \widehat\varphi_J(0)\simeq7.751`$. For $`7.358\lt \widehat\varphi\lt 7.445`$ there is no infinite wall at $`\gamma=0`$. The barrier there is finite at small strain and becomes infinite at larger strain. This part of the range, and the part above 7.730, rest on the numerical solution.

Yielding line at finite pressure (spinodal of the maximum in $`\Delta`$):

| $`\widehat\varphi`$ | $`\gamma_y`$ ($`k=1`$) | $`p/d`$ | $`\gamma_y`$ ($`k=2`$) | $`p/d`$ |
|---|---|---|---|---|
| 6.00 | 0.42235 | 4.61 | 0.42230 | 4.61 |
| 6.50 | 0.42213 | 7.46 | 0.42223 | 7.47 |
| 7.10 | 0.41848 | 24.5 | 0.42216 | 25.7 |
| 7.30 | 0.41277 | 80.3 | 0.42181 | 112.5 |
| 7.35 | 0.40983 | 168.8 | 0.42137 | 564.4 |
| 7.3625 | | | 0.42110 | 9514 |
| 7.39 | 0.40605 | 917 | | |
| 7.399 | 0.40460 | 8428 | | |
| end point of the same $`k`$ | 0.40438 | $`\infty`$ | 0.42100 | $`\infty`$ |

With two steps the yielding strain is almost independent of density. The line runs into the end point of the jamming line of the same $`k`$, and the pressure at yielding grows like $`1/(\widehat\varphi_c-\widehat\varphi)`$: for $`k=1`$ the product $`(\widehat\varphi_c-\widehat\varphi)p/d`$ is 8.05, 8.47, 9.35 and 10.0 at 7.30, 7.35, 7.39 and 7.399.
At the end point the jamming line has the finite slope $`d\gamma/d\widehat\varphi\simeq-1.2`$ while the yielding line arrives with $`d\gamma_y/d\widehat\varphi\simeq-0.02`$ ($`k=2`$, between 7.35 and 7.3625). So the boundary of the solid has a corner there.
A corner is what the form of $`S`$ near jamming suggests. There $`S\simeq c\log H(\Delta)+S_1(\Delta)`$ with $`H\simeq A+B\delta+C\delta^3`$ near the inflection, $`\delta=\Delta-\Delta_c`$, and $`A,B`$ linear in the distance to the end point. The jamming line is $`A=0`$ to leading order. Yielding needs $`c\,\partial_\Delta H+S_1'H=0`$ with $`\delta=O(H)`$, which is the different line $`cB+S_1'A=0`$. On it $`H`$ is proportional to the distance, so $`p\propto1/(\widehat\varphi_c-\widehat\varphi)`$. This is a heuristic argument. This answers the remark in arXiv:1907.05513 (Section III.1) that a full solution might "give rise to a cusp-like trend".

Compression at zero strain ($`k=1`$). The glass maximum and the next minimum of $`S`$ in $`\Delta`$:

| $`\widehat\varphi`$ | $`S`$ at the maximum ($`\Delta`$) | $`S`$ at the minimum ($`\Delta`$) |
|---|---|---|
| 5.500 | -1.2254 (0.420) | -1.3410 (3.23) |
| 6.078 | -1.5494 (0.351) | -1.7214 (3.20) |
| 6.718 | -2.0453 (0.336) | -2.3538 (3.21) |
| 7.277 | -2.8028 (0.348) | -3.7094 (3.27) |
| 7.424 | -3.1540 (0.351) | -5.1355 (3.30) |

There is one maximum and it moves continuously. Theorem D proves that the maximiser cannot cross $`\Delta=3`$. That it is a single continuous branch is seen numerically.

Number of maxima under shear ($`k=1`$, `src/single_max.py`, all $`\Delta`$ where $`s`$ is finite below the wall). The sign of $`\partial_\Delta S`$ changes exactly once, from plus to minus, in each case:

| $`\widehat\varphi`$ | $`\gamma`$ | range of $`\Delta`$ scanned | $`S`$ at the maximum |
|---|---|---|---|
| 7.5 | 0 | 0.083 to 2.288 | -3.4015 |
| 7.5 | 0.1 | 0.109 to 2.176 | -3.5481 |
| 7.5 | 0.2 | 0.209 to 1.816 | -4.0902 |
| 7.6 | 0.1 | 0.157 to 1.186 | -4.1327 |
| 7.7 | 0 | 0.189 to 0.737 | -4.8627 |

So the maximiser and the continuously followed state are the same in these solutions. For the shear in the window of Theorem C this is not needed, by Corollary A1. It is needed for the compression from $`5.5`$ to $`7.454`$, where the barrier is finite.

Other preparation densities ($`k=4`$):

| $`\widehat\varphi_g`$ | 4.815 | 4.85 | 4.90 | 5.00 | 5.20 | 5.50 | 6.00 | 6.667 | 8.00 |
|---|---|---|---|---|---|---|---|---|---|
| $`\gamma_c`$ | 0.0409 | 0.1005 | 0.1493 | 0.2171 | 0.3136 | 0.4222 | 0.5632 | 0.7136 | 0.9478 |
| $`\widehat\varphi_c`$ | 7.263 | 7.270 | 7.278 | 7.294 | 7.323 | 7.359 | 7.405 | 7.449 | 7.509 |

$`\gamma_c`$ goes to zero where the maximum of $`\eta^*(\cdot,0)`$ disappears. For $`k=1,\dots,8`$ this happens at $`\widehat\varphi_g=4.86796,\,4.81507,\,4.80924,\,4.80804,\,4.80768,\,4.80755,\,4.80750,\,4.80747`$. The dynamical density is $`4.80678`$. So with full splitting shear jamming persists for preparation densities down to a distance below $`10^{-3}`$ of $`\widehat\varphi_d`$.
At this limit the jamming density is $`7.2615`$. Rainone and Urbani (arXiv:1512.00341, Eq. (139)) write "We estimate the jamming density" and give $`\simeq7.30`$ for the glass planted at $`\widehat\varphi_d`$. Theirs is an estimate from a numerical solution at finite pressure. Ours is the limit of values that bound $`\eta^*`$ from above for every $`k`$ and decrease with $`k`$ (7.314 for $`k=1`$, 7.2688 for $`k=2`$, 7.2615 for $`k=8`$). For $`k=2`$ and $`\gamma=0`$ the bound is $`7.0631,\,7.2476,\,7.2640,\,7.2647,\,7.2659,\,7.2735`$ at $`\Delta=0.2,\,0.6,\,1.0,\,1.19,\,1.5,\,2.0`$ (`src/phid_bound.py`). So, up to the quadrature error of these values, no glass state of this functional with $`\Delta\le2`$ exists at $`7.30`$. We conclude that $`7.30`$ is an estimate that is 0.5 percent high, and not the exact value for the functional. The source of the excess in that paper cannot be told from its text.

## 11. What is not proved

- The replica formula is taken as given. Real dynamics and finite dimension are not treated.
- During the compression from $`5.5`$ to $`7.454`$ the glass is defined as the maximiser of $`s`$ at $`\Delta\lt 3`$. That there is only one local maximum there, so that it is the same as the continuously followed state, is numerical. Under shear behind the infinite wall Corollary A1 removes this condition.
- Rounding of the elementary functions is covered by allowances (Sections 7 to 9). The accuracy of the library functions behind these allowances is tested against high precision, not proved.
- The end point, the yielding line and the lines in Section 10 are numerical. Certified are the statements of Theorem C, among them jamming points at strains above $`0.30`$.
