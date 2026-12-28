# A universal strong-field offset for the Brownian hysteresis loss peak exists

## 0. Statement

Notation. $`L=\log A`$, $`\lambda=A/\omega`$, $`u\in[-1,1]`$, and $`p`$, $`m`$, $`J`$, $`J_*`$ are as in the question:

```math
\omega\partial_\theta p=\partial_u\{(1-u^2)(\partial_u p-A\sin\theta\,p)\},\quad m(\theta)=\int u\,p\,du,\quad J=-\tfrac14\int_0^{2\pi}m\cos\theta\,d\theta,\quad J_*(A)=\sup_{\omega\gt 0}J .
```

For $`t\gt 0`$ let $`R_{\rm next}=|R^{-1}e_1+\sqrt{2t}\,Z|`$ with a fresh standard planar normal vector $`Z`$ at each step, and let $`V(t)`$ be the stationary mean of $`\log^2R`$.

**Theorem A (reduction).** Suppose that $`V`$ has exactly one global minimizer $`t_*`$ on $`(0,\infty)`$ and that $`V(t_*)\lt \pi^2/16`$. Then

```math
\lim_{A\to\infty}L^2(1-J_*(A))=2\Big(\frac{\pi^2}{12}+V(t_*)\Big),
```

and for every sequence $`A\to\infty`$, $`\omega\gt 0`$ with $`L^2[J_*(A)-J(A,\omega)]\to0`$ one has

```math
\frac{2A}{\omega}-\log A+\tfrac12\log\log A\ \longrightarrow\ c_*:=\log\big(4\sqrt{2/\pi}\,t_*\big).
```

**Theorem B (uniqueness).** $`V`$ is twice continuously differentiable on $`(0,\infty)`$. It has exactly one global minimizer $`t_*`$, and

```math
0.34818\lt t_*\lt 0.34822,\qquad 0.558749\lt V(t_*)\lt 0.558750 .
```

**Corollary (answer to the question).** The constant $`c_*`$ exists. It equals $`\log(4\sqrt{2/\pi}\,t_*)`$, where $`t_*`$ is the unique global minimizer of $`V`$, and

```math
0.10546\lt c_*\lt 0.10559,\qquad 2.76243\lt \lim_{A\to\infty}L^2(1-J_*)\lt 2.76244 .
```

Theorem A is due to the proposers of the question (X. Zhang and Z. Cui, public repository, `proof.md` of commit 2e719970). Part I restates its proof in our own words after a line by line check, so that this file is complete. Theorem B is new. It is proved in Part II, with a finite computation done by `verify.py`. The proposers state that their results do not decide uniqueness.

# Part I. The reduction

## R1. Coordinates

*The periodic solution.* On the unit sphere let $`n`$ denote the position and $`u`$ its axial coordinate. Consider for fixed $`A,\omega`$ the operator $`\mathcal L_\theta g=\omega^{-1}(\Delta g+A\sin\theta\,\nabla u\cdot\nabla g)`$. On axial functions $`\Delta g=\partial_u[(1-u^2)\partial_ug]`$ and $`\nabla u\cdot\nabla g=(1-u^2)\partial_ug`$, so the equation of the question is the forward equation of $`\mathcal L_\theta`$ for axial densities. Regularity at the poles and zero flux there say exactly that $`p`$ is a solution on the whole sphere. The operator is uniformly elliptic with smooth coefficients that are periodic in $`\theta`$, on a compact manifold. By standard parabolic theory it has a fundamental solution $`k(\theta',n',\theta,n)`$, the density at $`n`$ at phase $`\theta`$ when started from $`n'`$ at phase $`\theta'\lt \theta`$. It is smooth for $`\theta\gt \theta'`$, and strictly positive by the strong maximum principle. Let $`K(n',n)=k(0,n',2\pi,n)`$. By compactness $`K\ge\beta\gt 0`$ for some $`\beta`$. With normalized area this gives $`\|\mu K-\nu K\|_{TV}\le(1-\beta)\|\mu-\nu\|_{TV}`$ for probability laws $`\mu,\nu`$. So $`K`$ has exactly one invariant probability law $`\mu_0`$, and the periodic probability solutions are exactly the evolution of $`\mu_0`$. There is one such solution. It is smooth in $`(\theta,n)`$, because by periodicity its value at any phase is the evolution over a positive time. It is axially symmetric, because rotations about the axis commute with $`\mathcal L_\theta`$ and the solution is unique. The map $`(\theta,u)\mapsto(\theta+\pi,-u)`$ preserves the equation, so uniqueness also gives $`p(\theta+\pi,u)=p(\theta,-u)`$.

The backward generator in phase is $`\omega^{-1}\{(1-u^2)\partial_{uu}+[-2u+A(1-u^2)\sin\theta]\partial_u\}`$. Put $`y=\operatorname{artanh}u`$. Since $`y'=1/(1-u^2)`$ and $`y''=2u/(1-u^2)^2`$, the drift of $`y`$ is $`\omega^{-1}\{2u/(1-u^2)-2u/(1-u^2)+A\sin\theta\}=\lambda\sin\theta`$ and its second-order coefficient is $`\omega^{-1}\cosh^2y`$. Put $`q=y+\lambda\cos\theta`$. The drift of $`q`$ is zero, and its generator is $`\omega^{-1}\cosh^2(q-b)\,\partial_{qq}`$ with $`b=\lambda\cos\theta`$.

Put $`x=\tanh q`$ and $`\Delta f=\partial_x[(1-x^2)\partial_xf]`$, the axial part of the Laplacian of the unit sphere. Then $`\partial_{qq}=(1-x^2)\Delta`$ and $`\cosh^2(q-b)=\cosh^2q\,(\cosh b-x\sinh b)^2`$. So the generator is $`d\,\Delta`$ with

```math
d=\omega^{-1}(\cosh b-x\sinh b)^2=a_+(1-x)^2+a_-(1+x)^2+a_0(1-x^2),\quad a_\pm=\frac{e^{\pm2\lambda\cos\theta}}{4\omega},\ a_0=\frac1{2\omega},
```

because $`\cosh b-x\sinh b=\frac12[e^b(1-x)+e^{-b}(1+x)]`$. The change from $`u`$ to $`x`$ is, for each phase, a conformal dilation of the sphere, so it is smooth. Let $`f_\theta`$ be the density of $`x`$ on this sphere with respect to normalized area. It is smooth and solves $`\partial_\theta f=\Delta(df)`$.

## R2. Pulse mass

Each of $`a_+,a_-`$ has integral $`t_A=\frac{\pi\lambda}{2A}I_0(2\lambda)`$ over a period, with $`I_0(s)=\frac1{2\pi}\int_0^{2\pi}e^{s\cos\theta}d\theta\ge1`$. The integral of $`a_0`$ is $`\pi\lambda/A\le2t_A`$. For fixed $`A`$ the map $`\lambda\mapsto t_A`$ is continuous and strictly increasing from $`0`$ to $`\infty`$. As $`\lambda\to\infty`$, $`I_0(2\lambda)=(1+o(1))e^{2\lambda}/\sqrt{4\pi\lambda}`$, so

```math
t_A=(1+o(1))\frac{\sqrt{\pi\lambda}}{4A}e^{2\lambda}.\tag{1}
```

By Laplace's method the measure $`a_+d\theta/t_A`$ concentrates at $`\theta=0`$, with asymptotically half of its mass on each side of $`0`$, and $`a_-d\theta/t_A`$ concentrates at $`\pi`$. The ratio $`\int a_0/t_A=2/I_0(2\lambda)`$ tends to $`0`$.

If $`A\to\infty`$ and $`t_A\to t\in(0,\infty)`$, then $`\lambda\to\infty`$, since bounded $`\lambda`$ gives $`t_A\to0`$. Taking logarithms in (1) gives $`2\lambda/L\to1`$, hence $`\log\lambda=\log L-\log2+o(1)`$, and

```math
2\lambda-L+\tfrac12\log L\to\log t+\log4-\tfrac12\log\pi+\tfrac12\log2=\log(4\sqrt{2/\pi}\,t).\tag{2}
```

## R3. A uniform density bound

**Claim.** For every $`T\lt \infty`$ there is $`C_T`$ with $`\sup_\theta\|f_\theta\|_{L^2}\le C_T`$ whenever $`0\lt t_A\le T`$.

Use the clock $`ds=(a_++a_-+a_0)d\theta`$. The new coefficient $`D=d/(a_++a_-+a_0)`$ is a convex combination of $`(1-x)^2`$, $`(1+x)^2`$, $`1-x^2`$ with phase-dependent weights $`\alpha_+,\alpha_-,\alpha_0`$. So $`0\le D\le4`$, and two derivatives of $`D`$ are bounded by an absolute constant. The period $`P`$ of the clock satisfies $`2t_A\le P\le4t_A`$, so the means of $`\alpha_+`$ and of $`\alpha_-`$ over a period are $`t_A/P\ge1/4`$. Brackets $`[\cdot]`$ denote period means in $`s`$, and $`C`$ denotes absolute constants. Let $`M=\max_s\int f^2`$.

For smooth $`\psi\ge0`$, two integrations by parts give

```math
\frac d{ds}\int\psi f^2=2\int\psi f\Delta(Df)=-2\int\psi D|\nabla f|^2+\int(\psi\Delta D+D\Delta\psi)f^2.\tag{3}
```

Indeed $`2\int\Delta(\psi f)Df=\int D\psi(\Delta(f^2)-2|\nabla f|^2)+2\int D\nabla\psi\cdot\nabla(f^2)+2\int Df^2\Delta\psi`$, and moving derivatives off $`f^2`$ gives the stated coefficient. With $`\psi=1`$ and periodicity, $`[\int D|\nabla f|^2]\le CM`$. Since $`|\nabla(Df)|^2\le2D^2|\nabla f|^2+2f^2|\nabla D|^2`$, also $`[\|\nabla(Df)\|_2^2]\le CM`$.

For each $`\delta\gt 0`$, $`\|w\|_2^2\le\delta\|\nabla w\|_2^2+C_\delta\|w\|_1^2`$. This follows by splitting $`w`$ into spherical harmonics with eigenvalue at least $`1/\delta`$ and the finitely many others, whose coefficients are bounded by $`C_\delta\|w\|_1`$. Apply it to $`w=Df`$, where $`\|Df\|_1\le4`$. By Cauchy-Schwarz,

```math
\Big[\int Df^2\Big]\le[\|Df\|_2^2]^{1/2}M^{1/2}\le(\delta CM+C_\delta)^{1/2}M^{1/2}\le\epsilon M+C_\epsilon\tag{4}
```

for every $`\epsilon\gt 0`$, with $`\delta`$ chosen small in terms of $`\epsilon`$.

Let $`\psi_-`$ be a smooth function of $`x`$ with $`0\le\psi_-\le1`$, $`\psi_-=1`$ for $`x\le0`$ and $`\psi_-=0`$ for $`x\ge1/2`$. On its support $`D\ge\alpha_+(1-x)^2\ge\alpha_+/4`$. So $`[\alpha_+\int\psi_-f^2]\le4[\int Df^2]`$. As $`[\alpha_+]\ge1/4`$, at some time $`\int\psi_-f^2\le16[\int Df^2]`$. From this time on, (3) gives $`\frac d{ds}\int\psi_-f^2\le C\int\psi_-f^2+C\int Df^2`$. Gronwall's inequality over one period of length at most $`4T`$ gives $`\int\psi_-f^2\le C_T[\int Df^2]`$ at all times. The function $`\psi_+(x)=\psi_-(-x)`$ and the weight $`\alpha_-`$ give the same bound for $`\int\psi_+f^2`$. As $`\psi_-+\psi_+\ge1`$, $`M\le C_T(\epsilon M+C_\epsilon)`$. Choose $`\epsilon=1/(2C_T)`$. This proves the claim.

**Consequence.** The set $`|q|\gt r`$ is $`|x|\gt \tanh r`$ and has normalized area $`1-\tanh r\le2e^{-2r}`$. By Cauchy-Schwarz

```math
\Pr_\theta(|q|\gt r)\le C_Te^{-r}\qquad(r\ge0,\ t_A\le T).\tag{5}
```

## R4. One pulse

In the stereographic chart $`z`$ with $`|z|=R=e^q`$ we have $`x=(R^2-1)/(R^2+1)`$. The round metric is $`4|dz|^2/(1+|z|^2)^2`$ and $`1-x=2/(1+R^2)`$, so $`(1-x)^2\Delta`$ is the planar Laplacian in $`z`$. Its heat operator is $`U_sg(z)=\mathbb E\,g(z+\sqrt{2s}Z)`$, with the pole $`z=\infty`$ fixed. The operator $`(1+x)^2\Delta`$ is its image under inversion of the radius.

*Smooth tests stay smooth.* Write a point of the sphere as $`(Y,X_3)`$ with $`Y=\frac{2z}{1+|z|^2}`$ and $`X_3=\frac{|z|^2-1}{|z|^2+1}`$. Then $`\frac1{1+|z|^2}=\frac{1-X_3}2`$. The translation $`z\mapsto z+w`$ becomes the map $`\tau_w`$ with

```math
\tau_w(Y,X_3)=\Big(\frac{Y+(1-X_3)w}{N_w},\ 1-\frac{1-X_3}{N_w}\Big),\qquad N_w=\frac{1+|z+w|^2}{1+|z|^2}=1+w\cdot Y+\tfrac12|w|^2(1-X_3).
```

It fixes the pole $`X_3=1`$, where $`N_w=1`$. From $`1+|z|^2\le1+2|z+w|^2+2|w|^2\le2(1+|w|^2)(1+|z+w|^2)`$ we get $`N_w\ge\frac1{2(1+|w|^2)}`$ on the whole sphere. The numerators and $`N_w`$ are polynomials in $`(Y,X_3)`$ and $`w`$ of degree at most $`2`$ in $`w`$. The derivatives of order $`k`$ of a quotient $`P/N_w`$ are sums of products of derivatives of $`P`$ and $`N_w`$ divided by powers of $`N_w`$ up to $`k+1`$. So for each $`k`$ the derivatives of $`\tau_w`$ up to order $`k`$ are bounded on the sphere by $`C_k(1+|w|)^{m_k}`$. By the chain rule $`\|g\circ\tau_w\|_{C^k}\le C_k(1+|w|)^{m_k}\|g\|_{C^k}`$ with new constants. All moments of $`|\sqrt{2s}Z|`$ are bounded for $`0\le s\le T`$, so we may differentiate under the expectation and

```math
\|U_sg\|_{C^k}\le C_{k,T}\|g\|_{C^k}\qquad(0\le s\le T).
```

In particular $`U_sg`$ is smooth for smooth $`g`$. In the plane $`U_{s'}g-U_sg=\int_s^{s'}U_r[(1-x)^2\Delta g]dr`$ and $`U_r`$ commutes with the planar Laplacian. Both sides are continuous on the sphere, so $`\partial_sU_sg=(1-x)^2\Delta U_sg=U_s[(1-x)^2\Delta g]`$ holds on the whole sphere, uniformly. At the pole all terms vanish.

*Comparison.* Let $`[l,r]`$ be a phase interval, $`s(\theta)=\int_\theta^ra_+`$, $`s(l)\le T`$. Since $`s'(\theta)=-a_+`$ and the backward generator is $`d\Delta`$,

```math
\frac d{d\theta}\mathbb E_\theta U_{s(\theta)}g=\mathbb E_\theta\big[d\,\Delta U_{s(\theta)}g-a_+(1-x)^2\Delta U_{s(\theta)}g\big]=\mathbb E_\theta\big[\big(a_-(1+x)^2+a_0(1-x^2)\big)\Delta U_{s(\theta)}g\big].
```

The $`a_+`$ term has cancelled, and $`|\Delta U_{s(\theta)}g|\le C_{g,T}`$ by the $`C^2`$ bound above. So for smooth $`g`$

```math
|\mathbb E_rg-\mathbb E_lU_{s(l)}g|\le C_{g,T}\int_l^r(a_-+a_0)d\theta,\tag{6}
```

for every initial law at phase $`l`$.

## R5. Convergence to the recursion

Let $`A\to\infty`$, $`t_A\to t\in(0,\infty)`$. Take $`l=-\pi/2`$, $`r=\pi/2`$. On this interval $`a_-\le1/(4\omega)`$ and $`a_0=1/(2\omega)`$, so the right side of (6) is at most $`C\lambda/A\to0`$. Also $`s(l)\to t`$ by R2. By the half-turn relation the law of $`q`$ at $`-\pi/2`$ is the law of $`-q`$ at $`\pi/2`$. So the radius at $`-\pi/2`$ has the law of $`1/R`$, with $`R`$ the radius at $`\pi/2`$. Therefore every weak limit on the compact sphere of the laws at $`\pi/2`$ is stationary for the recursion $`R\mapsto|R^{-1}e_1+\sqrt{2t}Z|`$. By (5) it has no atom at the poles. By Lemma 8 below the stationary law is unique, so the laws at $`\pi/2`$ converge to it. The same limit holds at phases tending to $`\pi/2`$ with $`|\lambda\cos\theta|`$ bounded, because the three rates integrate to $`O(\lambda/A)\cdot O(1/\lambda)\to0`$ between such a phase and $`\pi/2`$. By (5) all moments of $`|q|`$ converge as well. In particular $`\mathbb E_\theta q^2\to V(t)`$ at these phases.

## R6. Vanishing pulses

Let $`A\to\infty`$, $`\lambda\to\infty`$, $`t_A\to0`$. For a smooth test $`g`$ the total variation of $`\mathbb E_\theta g`$ over a period is $`O_g(t_A)`$. So along a subsequence the laws at all phases have one common weak limit $`\mu`$. Integrate the evolution of $`\mathbb E_\theta g`$ over a period and divide by $`t_A`$. With R2 this gives $`\int[(1-x)^2+(1+x)^2]\Delta g\,d\mu=0`$ for all smooth $`g`$. So $`(1+x^2)\mu`$ is orthogonal to all spherical harmonics of positive degree and is a multiple of area. Hence $`\mu`$ has density $`\frac2{\pi(1+x^2)}`$ in $`x`$, that is $`\frac2\pi\operatorname{sech}(2q)`$ in $`q`$. Its characteristic function is $`\operatorname{sech}(\pi k/4)`$, so its second moment is $`\pi^2/16`$. By (5) $`\mathbb E_\theta q^2\to\pi^2/16`$ along the full sequence.

## R7. The shortfall

The largest conceivable value of $`J`$ is $`1`$, attained by $`m=-\operatorname{sgn}\cos\theta`$. By the half-turn relation $`1-J=\frac12\int_0^\pi|\cos\theta|(1+\operatorname{sgn}(\cos\theta)m)d\theta`$. With $`w=\lambda\cos\theta`$ and $`u=\tanh(q-w)`$,

```math
2\lambda^2(1-J)=\int_{-\lambda}^\lambda\frac{|w|\{1+\operatorname{sgn}(w)\mathbb E_\theta\tanh(q-w)\}}{\sqrt{1-w^2/\lambda^2}}dw.\tag{7}
```

The integrand is nonnegative.

Let $`\lambda\to\infty`$ and $`t_A\to t\in[0,\infty)`$ (with $`V(0):=\pi^2/16`$). For fixed $`w`$ the law of $`q`$ converges by R5 or R6. For $`|q|\le|w|/2`$ the brace for a single $`q`$ is at most $`2e^{-|w|}`$, since $`1-\tanh(a)\le2e^{-2a}`$. The event $`|q|\gt |w|/2`$ has probability at most $`C_Te^{-|w|/2}`$. So on $`|w|\le\lambda/2`$ the integrand has an integrable majorant, and the part $`\lambda/2\le|w|\le\lambda`$ contributes $`O(\lambda^2e^{-\lambda/4})`$. By dominated convergence $`2\lambda^2(1-J)\to\mathbb E\,H(q)`$ under the limit law, with

```math
H(q)=\int_0^\infty w[2+\tanh(q-w)-\tanh(q+w)]dw.
```

Let $`Y`$ have distribution function $`(1+\tanh y)/2`$. The bracket is $`2\Pr(|q+Y|\gt w)`$, so $`H(q)=\mathbb E(q+Y)^2=q^2+\mathbb EY^2`$. Finally $`\mathbb EY^2=4\int_0^\infty\frac{w\,dw}{1+e^{2w}}=\sum_{j\ge1}(-1)^{j-1}j^{-2}=\pi^2/12`$. So

```math
2\lambda^2(1-J)\to\frac{\pi^2}{12}+V(t).\tag{8}
```

## R8. Excluded regimes

*(a) $`\lambda`$ bounded.* Then $`t_A\to0`$. By (5) there is a fixed $`r`$ with $`\Pr_\theta(|q|\le r)\ge1/2`$ at all phases. On this event $`|u|`$ is bounded away from $`1`$. So $`1-J`$ is bounded below and $`L^2(1-J)\to\infty`$.

*(b) $`\lambda\to\infty`$, $`t_A\to0`$.* By (1), $`2\lambda\le L`$ for large $`A`$. So $`L^2(1-J)\ge4\lambda^2(1-J)`$, and by (8) with $`t=0`$ the lower limit is at least $`2(\pi^2/12+\pi^2/16)`$.

*(c) A fact for $`t_A\to\infty`$.* Suppose that before an observation phase the $`a_+`$ mass is at least $`T`$, and that on the final portion of $`a_+`$ mass exactly $`T`$ the integral of $`a_-+a_0`$ tends to $`0`$. For every start, a planar Gaussian step of variance parameter $`T`$ puts probability at most $`K^2/(4T)`$ in the disk $`|z|\le K`$, since its density is at most $`1/(4\pi T)`$. By (6), applied to a smooth majorant of the indicator of the disk, the limiting probability of $`R\le K`$ at observation is at most $`(K+1)^2/(4T)`$, uniformly over all earlier histories. If this holds for every $`T`$, then $`R\to\infty`$ in probability at observation.

*(d) $`t_A\to\infty`$, $`\lambda/L`$ bounded.* Then $`\lambda\to\infty`$. Fix $`w\gt 0`$ and observe at $`\theta=\arccos(w/\lambda)`$. The $`a_+`$ mass on $`[0,\theta]`$ is $`(1/2+o(1))t_A\to\infty`$, and $`a_-+a_0`$ integrates there to at most $`C\lambda/A=O(L/A)\to0`$. By (c) $`q\to+\infty`$ in probability, so $`\mathbb E_\theta\tanh(q-w)\to1`$. By Fatou's lemma in (7) on $`0\lt w\lt W`$, $`\liminf2\lambda^2(1-J)\ge\int_0^W2w\,dw=W^2`$ for every $`W`$. So $`\lambda^2(1-J)\to\infty`$, and $`L^2(1-J)\to\infty`$.

*(e) $`\lambda/L\to\infty`$.* Fix $`\theta_*\in[\pi/4,\pi/3]`$ and use $`\tilde q=q-\lambda\cos\theta_*`$, which only replaces $`b`$ by $`\tilde b=\lambda(\cos\theta-\cos\theta_*)`$ in R1. Then $`\tanh\tilde q=u`$ at $`\theta_*`$, and (6) and (c) hold for the new rates. On the interval of length $`4L/\lambda\to0`$ before $`\theta_*`$ we have $`\sin\theta\ge1/2`$ for large $`A`$, so $`\tilde b\ge\frac\lambda2(\theta_*-\theta)\ge0`$, and $`\tilde b\ge L`$ on its first half. There $`\tilde a_+\ge\lambda e^{2L}/(4A)=\lambda A/4`$, with integral at least $`\frac{\lambda A}4\cdot\frac{2L}\lambda=\frac{AL}2\to\infty`$. The other two rates integrate to at most $`\frac{3\lambda}{4A}\cdot\frac{4L}\lambda=\frac{3L}A\to0`$. By (c) $`m(\theta_*)\to1`$. By Fatou's lemma $`\liminf(1-J)\ge\frac12\int_{\pi/4}^{\pi/3}2\cos\theta\,d\theta\gt 0`$, and $`L^2(1-J)\to\infty`$.

## R9. Proof of Theorem A

Tune $`\lambda`$ so that $`t_A=t_*`$. By (8) and $`2\lambda/L\to1`$, $`L^2(1-J)\to2(\pi^2/12+V(t_*))`$. So $`\limsup L^2(1-J_*)\le2(\pi^2/12+V(t_*))`$.

Take any sequence with $`L^2[J_*-J]\to0`$. Then $`\limsup L^2(1-J)\le2(\pi^2/12+V(t_*))`$. Take any subsequence, and a further one along which $`t_A`$ converges in $`[0,\infty]`$, $`\lambda`$ converges in $`[0,\infty]`$ and $`\lambda/L`$ converges in $`[0,\infty]`$. The cases $`t_A\to\infty`$ are excluded by R8 (d) and (e). The case $`t_A\to0`$ is excluded by R8 (a) and by R8 (b) with $`V(t_*)\lt \pi^2/16`$. So $`t_A\to t\in(0,\infty)`$ and (8) gives $`L^2(1-J)\to2(\pi^2/12+V(t))`$. Hence $`V(t)\le V(t_*)`$ and $`t=t_*`$ by uniqueness. This also shows $`L^2(1-J)\to2(\pi^2/12+V(t_*))`$. By (2) the offset converges to $`c_*`$ along the further subsequence. Every subsequence has such a further subsequence with the same limit, so the whole sequence converges. Near-optimal sequences exist (choose $`J\ge J_*-L^{-3}`$), so the limit of $`L^2(1-J_*)`$ is as stated. $`\square`$

# Part II. Uniqueness of the minimizer

## Conventions

The state is $`S=1/R\in(0,\infty)`$ and $`X=\log S`$, so $`V(t)=\mathbb EX^2`$. For a function $`\varphi`$ on $`(0,\infty)`$ put

```math
Q_t\varphi(s)=\mathbb E\,\varphi(1/R'),\qquad R'=|se_1+\sqrt{2t}Z| .
```

For a function $`f`$ of the radius, $`H_tf(r)=\mathbb Ef(|re_1+\sqrt{2t}Z|)`$. Put $`\xi=|Z|^2/2`$, which is exponential with mean $`1`$. The weight is $`W(s)=s+1/s=2\cosh x`$, $`x=\log s`$. Note $`W\ge2`$ and $`x^2\le W`$. The space $`B_W`$ consists of measurable $`\varphi`$ with $`\|\varphi\|=\sup|\varphi|/W\lt \infty`$. Write $`\pi_t`$ for the stationary law of $`S`$ and $`\pi_t\varphi`$ for its integral.

**Lemma 1 (moment bounds).** Put $`B=\frac{\sqrt\pi}{2\sqrt t}`$, $`A_1=\sqrt{\pi t}+B`$, $`p=A_1+B`$. For all $`s`$: $`\mathbb E(1/R')\le B`$, $`\mathbb ER'\le s+\sqrt{\pi t}`$, $`Q_tW(s)\le s+A_1`$, and $`Q_t^2W\le p`$.

*Proof.* $`\mathbb E\,h(|Z-c|)`$ is largest at $`c=0`$ for decreasing $`h\ge0`$, by the rearrangement inequality for the Gaussian density. So $`\mathbb E(1/R')\le\mathbb E(4t\xi)^{-1/2}=\Gamma(1/2)/(2\sqrt t)=B`$. Also $`R'\le s+\sqrt{4t\xi}`$ and $`\mathbb E\sqrt{4t\xi}=2\sqrt t\,\Gamma(3/2)=\sqrt{\pi t}`$. As $`W(1/R')=R'+1/R'`$, the third bound follows. Then $`Q_t^2W(s)\le\mathbb E(1/R')+A_1\le B+A_1`$. $`\square`$

**Lemma 2 (stationary law).** For each $`t\gt 0`$ there is exactly one stationary law $`\pi_t`$, and $`\pi_tW\le p`$.

*Proof.* Lemma 8 shows that $`Q_t^2`$ contracts the oscillation of bounded functions by a factor $`\kappa\lt 1`$. So the laws $`\nu Q_t^n`$ form a Cauchy sequence in total variation for every initial $`\nu`$, with a limit that does not depend on $`\nu`$. The limit is stationary and unique. For $`M\gt 0`$, $`\pi_t(W\wedge M)=\pi_tQ_t^2(W\wedge M)\le p`$. Let $`M\to\infty`$. $`\square`$

**Lemma 3 (duality).** Let $`f`$ be bounded and measurable on $`(0,\infty)`$ and

```math
\rho(x)=x^2-H_tf(e^x)+f(e^{-x}).
```

Then $`V(t)=\mathbb E\rho(X)`$ under the stationary law. In particular $`V(t)\ge\inf\rho`$.

*Proof.* Let $`S`$ be stationary and $`R'=|Se_1+\sqrt{2t}Z|`$. Then $`\mathbb EH_tf(S)=\mathbb Ef(R')`$, and $`1/R'`$ has the law of $`S`$, so $`\mathbb Ef(R')=\mathbb Ef(1/S)`$. Both terms are finite and cancel, and $`\mathbb EX^2\le\pi_tW\lt \infty`$. $`\square`$

**Lemma 4 (large $`t`$).** $`V(t)\ge\frac14(\log4t-\gamma)^2`$ for $`t\ge2`$, where $`\gamma`$ is Euler's constant. So $`V(t)\gt 0.564`$ for $`t\ge2`$.

*Proof.* For fixed $`r\geq 0`$, $`\mathbb E\log R'\ge\mathbb E\log\sqrt{4t\xi}`$, since the circular mean of $`\log|re_1+z|`$ over $`|z|=a`$ is $`\max(\log r,\log a)\ge\log a`$. And $`\mathbb E\log\xi=-\gamma`$. So the stationary mean of $`\log R`$ is at least $`\frac12(\log4t-\gamma)`$, which is positive for $`t\ge2`$. By Jensen's inequality $`V\ge(\mathbb E\log R)^2`$. The bound increases in $`t`$, and its value at $`t=2`$ is checked with intervals (claim 2). $`\square`$

**Lemma 5 (Gaussian test functions).** Let $`f(r)=\sum_jc_je^{-r^2/b_j}`$ with $`b_j\gt 0`$. Then

```math
H_tf(r)=\sum_jc_j\frac{b_j}{b_j+4t}\exp\Big(-\frac{r^2}{b_j+4t}\Big).
```

*Proof.* The function $`e^{-|z|^2/b}`$ is $`\pi b`$ times the planar Gaussian density with variance $`b/2`$ per coordinate. Adding an independent vector with variance $`2t`$ per coordinate gives variance $`(b+4t)/2`$. $`\square`$

So for each $`t`$ the function $`\rho`$ of Lemma 3 is an explicit finite sum of exponentials.

**Lemma 6 (heat flow near $`t=0`$).** Let $`z=(r^2-1)/(r^2+1)`$ and let $`g`$ be a polynomial in $`z`$. Put $`\Lambda g=(1-z)^2\frac d{dz}\big((1-z^2)\frac{dg}{dz}\big)`$. Then for $`n\ge1`$

```math
H_tg=\sum_{i\lt n}\frac{t^i}{i!}\Lambda^ig+\int_0^t\frac{(t-s)^{n-1}}{(n-1)!}H_s\Lambda^ng\,ds .
```

*Proof.* By R4, $`\Lambda`$ is the planar Laplacian acting on functions of $`z`$. It maps polynomials in $`z`$ to polynomials in $`z`$, which are bounded smooth functions on the plane. So $`\frac d{ds}H_sg=H_s\Lambda g`$, and the formula is Taylor's formula with integral remainder. $`\square`$

**Lemma 7 (small $`t`$).** Let $`G`$ be an even and $`h`$ an odd polynomial in $`z`$. Put

```math
R_0=\Lambda G+2h,\quad R_1=\tfrac12\Lambda^2G+\Lambda h,\quad \Sigma=\tfrac12\max\Big(0,\ \sup\Lambda^2h,\ \sup(\tfrac12\Lambda^3G+\Lambda^2h)\Big),
```

with suprema over $`z\in[-1,1]`$. Suppose $`x^2-R_0\ge g`$ and $`x^2-R_0-t_0R_1-t_0^2\Sigma\ge g`$ for all real $`x`$, where $`z=\tanh x`$. Then $`V(t)\ge g`$ for $`0\lt t\le t_0`$.

*Proof.* Use Lemma 3 with $`f=G/t+h`$. Since $`r\mapsto1/r`$ is $`z\mapsto-z`$, $`f(1/r)=G/t-h`$ in terms of $`z=z(r)`$. So $`\rho=x^2-\frac{H_tG-G}t-(H_th-h)-2h`$. By Lemma 6 with $`n=3`$ for $`G`$ and $`n=2`$ for $`h`$,

```math
\rho=x^2-R_0-tR_1-\int_0^t(t-s)H_s\Big[\tfrac{t-s}{2t}\Lambda^3G+\Lambda^2h\Big]ds .
```

The factor $`\frac{t-s}{2t}`$ lies in $`[0,\frac12]`$, so the bracket is a convex combination of $`\Lambda^2h`$ and $`\frac12\Lambda^3G+\Lambda^2h`$ and is at most $`2\Sigma`$. The integral is at most $`t^2\Sigma`$. Put $`\tau=t/t_0\in(0,1]`$. Then

```math
\rho\ge(1-\tau)(x^2-R_0)+\tau(x^2-R_0-t_0R_1)-\tau^2t_0^2\Sigma\ge g+\tau t_0^2\Sigma-\tau^2t_0^2\Sigma\ge g.\ \square
```

*Computation for claim 1.* `cert/small.json` gives rational $`G`$ (degree 20) and $`h`$ (degree 19) and $`t_0=1/2000`$. All polynomials are formed in exact rational arithmetic. On a cell $`|z-z_0|\le e`$ a polynomial is bounded above by its exact Taylor coefficients at $`z_0`$: the value plus $`\sum_{k\ge1}|T_k|e^k`$. The cells cover $`[-1,1]`$. On each cell $`x^2=\operatorname{artanh}^2z`$ is bounded below by its value at the point of the cell closest to $`0`$, computed in interval arithmetic. Cells are bisected where the bound is not yet good enough. The result is $`V(t)\gt 0.561`$ for $`0\lt t\le1/2000`$.

**Lemma 8 (two-step contraction).** For bounded $`\psi`$ let $`\operatorname{osc}\psi=\sup\psi-\inf\psi`$. Then $`\operatorname{osc}(Q_t\psi)\le\operatorname{osc}\psi`$ and $`\operatorname{osc}(Q_t^2\psi)\le\kappa\operatorname{osc}\psi`$ with $`\kappa=1-e^{-1/(4t)}`$.

*Proof.* The first bound is clear. The laws of $`ae_1+\sqrt{2t}Z`$ and $`a'e_1+\sqrt{2t}Z`$ have total variation distance $`\operatorname{erf}(|a-a'|/(4\sqrt t))`$. So $`|Q_t\psi(a)-Q_t\psi(a')|\le\operatorname{osc}(\psi)\operatorname{erf}(|a-a'|/(4\sqrt t))`$. Let $`s,s'`$ be two starting points and $`R_1,R_1'`$ the radii after one step. Each is stochastically at least $`\sqrt{4t\xi}`$, because a centred disk has the largest Gaussian mass when the Gaussian is centred. Couple $`R_1`$, $`R_1'`$ and $`\xi`$ through their quantile functions. Then $`1/R_1`$ and $`1/R_1'`$ both lie in $`(0,(4t\xi)^{-1/2}]`$, so their difference is at most $`(4t\xi)^{-1/2}`$. Therefore

```math
|Q_t^2\psi(s)-Q_t^2\psi(s')|\le\operatorname{osc}(\psi)\,\mathbb E\operatorname{erf}\Big(\frac1{8t\sqrt\xi}\Big)=\operatorname{osc}(\psi)(1-e^{-1/(4t)}).
```

The last step is the Laplace transform $`\int_0^\infty e^{-\xi}\operatorname{erfc}(c/\sqrt\xi)d\xi=e^{-2c}`$ with $`c=1/(8t)`$. $`\square`$

**Lemma 9 (perturbation bounds).** Fix $`t`$ and put

```math
\mathcal G=2+\tfrac12\Big(A_1+2p+\frac{4p}{1-\kappa}\Big),\quad q_1=\frac1t\Big(\frac2e+\frac12\Big[2\sqrt t+\frac{3\sqrt\pi}{4\sqrt t}\Big]\Big),\quad q_2=\frac1{t^2}\Big(2+\frac12\Big[4\sqrt t+\frac{15\sqrt\pi}{4\sqrt t}\Big]\Big).
```

(i) For $`\varphi\in B_W`$ the series $`G_t\varphi=\sum_{n\ge0}(Q_t^n\varphi-\pi_t\varphi)`$ converges in $`B_W`$. The function $`v=G_t\varphi`$ solves $`v-Q_tv=\varphi-\pi_t\varphi`$, $`\pi_tv=0`$, and $`\|G_t\varphi\|\le\mathcal G\|\varphi\|`$.

(ii) $`t\mapsto Q_t`$ is twice continuously differentiable in the operator norm of $`B_W`$, with $`\|Q_t'\|\le q_1`$ and $`\|Q_t''\|\le q_2`$.

(iii) Let $`\varepsilon_t\in B_W`$ be twice continuously differentiable in $`t`$ as a $`B_W`$-valued function, with $`\|\varepsilon_t\|\le\eta_0`$, $`\|\dot\varepsilon_t\|\le\eta_1`$, $`\|\ddot\varepsilon_t\|\le\eta_2`$ at the given $`t`$. Then $`\Phi(t)=\pi_t\varepsilon_t`$ is twice continuously differentiable and

```math
|\Phi|\le p\eta_0,\quad|\Phi'|\le pq_1\mathcal G\eta_0+p\eta_1,\quad|\Phi''|\le(2pq_1^2\mathcal G^2+pq_2\mathcal G)\eta_0+2pq_1\mathcal G\eta_1+p\eta_2 .
```

In particular $`V(t)=\pi_t[\log^2 s]`$ is twice continuously differentiable on $`(0,\infty)`$.

*Proof.* (i) Let $`\|\varphi\|\le1`$. By Lemma 1, $`|\varphi|\le W`$, $`|Q_t\varphi|\le s+A_1`$, $`|Q_t^2\varphi|\le p`$ and $`|\pi_t\varphi|\le p`$. For $`n\ge2`$ the number $`\pi_t\varphi=\pi_tQ_t^n\varphi`$ lies between the infimum and the supremum of $`Q_t^n\varphi`$. So $`|Q_t^n\varphi-\pi_t\varphi|\le\operatorname{osc}(Q_t^n\varphi)`$, which by Lemma 8 is at most $`2p\,\kappa^{\lfloor(n-2)/2\rfloor}`$. The sum over $`n\ge2`$ is at most $`4p/(1-\kappa)`$. Altogether $`|v|\le W+p+(s+A_1)+p+4p/(1-\kappa)`$. With $`s\le W`$ and $`1\le W/2`$ this is at most $`\mathcal GW`$. The equation and $`\pi_tv=0`$ follow from the convergent series.

(ii) The law of $`se_1+\sqrt{2t}Z`$ has density $`k_t(z)=\frac1{4\pi t}e^{-|z-se_1|^2/(4t)}`$. With $`\xi=|z-se_1|^2/(4t)`$, $`\partial_tk_t=k_t(\xi-1)/t`$ and $`\partial_t^2k_t=k_t(\xi^2-4\xi+2)/t^2`$. Also $`\partial_t^3k_t=k_tP(\xi)/t^3`$ with a cubic polynomial $`P`$. So for $`\|\varphi\|\le1`$

```math
|Q_t'\varphi|(s)\le\frac1t\mathbb E|\xi-1|(R'+1/R').
```

Here $`\mathbb E|\xi-1|=2/e`$. By Cauchy-Schwarz $`\mathbb E|\xi-1|\sqrt\xi\le(1\cdot1)^{1/2}=1`$, so $`\mathbb E|\xi-1|R'\le\frac2es+2\sqrt t`$. For the last term $`|\xi-1|\le1+\xi`$, and $`(1+\xi)e^{-\xi}`$ is decreasing, so $`k_t(1+\xi)`$ is a decreasing function of the distance to $`se_1`$. By rearrangement $`\mathbb E(1+\xi)/R'\le\mathbb E(1+\xi)(4t\xi)^{-1/2}=\frac{\Gamma(1/2)+\Gamma(3/2)}{2\sqrt t}=\frac{3\sqrt\pi}{4\sqrt t}`$. This gives $`q_1`$. For the second derivative, $`\xi^2-4\xi+2`$ is twice the Laguerre polynomial $`L_2`$, so its square has mean $`4`$ and $`\mathbb E|\xi^2-4\xi+2|\le2`$, $`\mathbb E|\xi^2-4\xi+2|\sqrt\xi\le2`$. Moreover $`|\xi^2-4\xi+2|\le2(\xi^2+2\xi+2)`$ and $`(\xi^2+2\xi+2)e^{-\xi}`$ is decreasing, so by rearrangement

```math
\mathbb E\frac{|\xi^2-4\xi+2|}{R'}\le\frac{\Gamma(5/2)+2\Gamma(3/2)+2\Gamma(1/2)}{\sqrt t}=\frac{15\sqrt\pi}{4\sqrt t}.
```

This gives $`q_2`$. 

It remains to prove differentiability in operator norm. Since $`\partial_t\xi=-\xi/t`$ at fixed $`z`$, one has $`\partial_t[k_t\,g(\xi)t^{-n}]=k_tt^{-n-1}[(\xi-1)g-\xi g'-ng]`$. This confirms the two formulas above and gives

```math
P(\xi)=\xi^3-9\xi^2+18\xi-6,\qquad|P(\xi)|\le3(6+6\xi+3\xi^2+\xi^3).
```

The function $`(6+6\xi+3\xi^2+\xi^3)e^{-\xi}`$ has derivative $`-\xi^3e^{-\xi}`$ and is decreasing. For $`j\le3`$ let $`Q_t^{(j)}\varphi(s)=\int\varphi(1/|z|)\partial_t^jk_t(z)dz`$. Then as before, for $`\|\varphi\|\le1`$,

```math
|Q_t^{(3)}\varphi|(s)\le\int W(|z|)|\partial_t^3k_t(z)|dz\le\frac1{t^3}\Big(s\,\mathbb E|P(\xi)|+2\sqrt t\,\mathbb E|P(\xi)|\sqrt\xi+3\,\mathbb E\frac{6+6\xi+3\xi^2+\xi^3}{\sqrt{4t\xi}}\Big)\le M_3(t)W(s)
```

with $`M_3`$ finite and continuous on $`(0,\infty)`$. For fixed $`z`$ Taylor's formula in $`t`$ gives

```math
k_r-k_t-(r-t)\partial_tk_t=\int_t^r(r-\tau)\partial_\tau^2k_\tau d\tau,\qquad\partial_rk_r-\partial_tk_t-(r-t)\partial_t^2k_t=\int_t^r(r-\tau)\partial_\tau^3k_\tau d\tau .
```

Multiply by $`\varphi(1/|z|)`$ and integrate over $`z`$. Fubini's theorem applies, because $`\int W(|z|)|\partial_\tau^jk_\tau(z)|dz`$ is finite and bounded for $`\tau`$ between $`t`$ and $`r`$, for $`j=2,3`$. With suprema over $`\tau`$ between $`t`$ and $`r`$ this gives

```math
\|Q_r-Q_t-(r-t)Q_t^{(1)}\|\le\tfrac12(r-t)^2\sup q_2(\tau),\quad\|Q_r^{(1)}-Q_t^{(1)}-(r-t)Q_t^{(2)}\|\le\tfrac12(r-t)^2\sup M_3(\tau),
```

and in the same way $`\|Q_r^{(2)}-Q_t^{(2)}\|\le|r-t|\sup M_3(\tau)`$. So $`Q_t'=Q_t^{(1)}`$ and $`Q_t''=Q_t^{(2)}`$ in operator norm, and $`Q_t''`$ is continuous.

(iii) Let $`\varphi\in B_W`$ and $`v_t=G_t\varphi`$. Apply $`\pi_r`$ to $`v_t-Q_tv_t=\varphi-\pi_t\varphi`$ and use $`\pi_r=\pi_rQ_r`$:

```math
\pi_r\varphi-\pi_t\varphi=\pi_r(Q_r-Q_t)v_t.\tag{9}
```

Since $`|\pi_r\psi|\le p(r)\|\psi\|`$, (9) shows that $`r\mapsto\pi_r`$ is continuous in the dual norm of $`B_W`$. Dividing by $`r-t`$ gives $`\frac d{dt}\pi_t\varphi=\pi_tQ_t'G_t\varphi`$, also in the dual norm. Next, subtract the equations for $`v_r`$ and $`v_t`$:

```math
(1-Q_r)(v_r-v_t)=(Q_r-Q_t)v_t-(\pi_r\varphi-\pi_t\varphi).
```

By (9) the right side has $`\pi_r`$-mean zero, so $`v_r-v_t=G_r[(Q_r-Q_t)v_t]+{\rm const}`$ (a solution $`u\in B_W`$ of $`u=Q_ru`$ is constant, because $`\operatorname{osc}Q_r^nu\to0`$), where the constant is $`-\pi_rv_t=O(|r-t|)`$. Since $`\|G_r\|`$ is locally bounded, $`v_r\to v_t`$ in $`B_W`$, and by the same formula $`G_r\psi\to G_t\psi`$ for each fixed $`\psi\in B_W`$. So $`v_t`$ is differentiable in $`B_W`$ with $`\dot v_t=G_t[Q_t'v_t]+{\rm const}`$. The operator $`Q_t'`$ kills constants. The product rule applied to $`\pi_tQ_t'v_t`$ gives

```math
\frac{d^2}{dt^2}\pi_t\varphi=2\pi_tQ_t'G_tQ_t'G_t\varphi+\pi_tQ_t''G_t\varphi,
```

which is continuous in $`t`$. For a $`t`$-dependent $`\varepsilon_t`$ the product rule adds $`\pi_t\dot\varepsilon_t`$ to the first derivative and $`2\pi_tQ_t'G_t\dot\varepsilon_t+\pi_t\ddot\varepsilon_t`$ to the second. The bounds follow from $`|\pi_t\psi|\le p\|\psi\|`$ (Lemma 2), (i) and (ii). For $`V`$ take $`\varphi=\log^2s=x^2\in B_W`$. $`\square`$

**Lemma 10 (convexity from an approximate solution).** On an interval let $`f_t(r)=\sum_jc_j(t)e^{-r^2/b_j}`$ with polynomial coefficients $`c_j`$, let $`v`$ be a polynomial, and put

```math
\varepsilon_t(x)=x^2-H_tf_t(e^x)+f_t(e^{-x})-v(t).
```

Then $`V(t)=v(t)+\pi_t\varepsilon_t`$. So $`|V-v|`$, $`|V'-v'|`$ and $`|V''-v''|`$ are bounded by the three bounds of Lemma 9 (iii).

*Proof.* This is Lemma 3 for each $`t`$, and Lemma 9 (iii). The function $`\varepsilon_t`$ is twice continuously differentiable into $`B_W`$, since by Lemma 5 it is $`x^2`$ plus a finite sum of functions that are smooth in $`t`$ with bounded derivatives. $`\square`$

**Lemma 11 (Taylor coefficients).** For $`y\ge0`$ write

```math
\frac1{1+\sigma}\exp\Big(-\frac{y\,e^{2h}}{1+\sigma}\Big)=e^{-y}\sum_{n,k\ge0}F_{nk}(y)\sigma^nh^k .
```

Then $`F_{n0}=(-1)^nL_n`$ with the Laguerre polynomials $`L_n`$, and $`F_{n,k+1}=\frac{2y}{k+1}(F_{nk}'-F_{nk})`$. So $`F_{nk}`$ is a polynomial of degree at most $`n+k`$ with explicit rational coefficients. Moreover $`|F_{nk}(y)|e^{-y}\le2\cdot2^n2^k`$ for all $`y\ge0`$. For $`n=0`$ the bound $`|F_{0k}(y)|e^{-y}\le2^k`$ also holds.

*Proof.* At $`h=0`$ the left side is $`e^{-y}\frac1{1+\sigma}\exp(\frac{y\sigma}{1+\sigma})`$, the generating function of $`L_n(y)(-\sigma)^n`$ times $`e^{-y}`$. The function depends on $`h`$ only through $`ye^{2h}`$, so $`\partial_h=2y\partial_y`$, which gives the recursion. The left side is analytic for $`|\sigma|\lt 1`$. For $`|\sigma|\le\frac12`$ and $`|h|\le\frac12`$ we have $`|\arg(1+\sigma)|\le\frac\pi6`$ and $`|\operatorname{Im}2h|\le1`$, and $`\frac\pi6+1\lt \frac\pi2`$. So $`\operatorname{Re}\frac{e^{2h}}{1+\sigma}\gt 0`$ and the modulus is at most $`\frac1{|1+\sigma|}\le2`$. Cauchy's estimate on this polydisc gives the first bound. For $`\sigma=0`$ the modulus is at most $`1`$. $`\square`$

*Use.* Let $`t=t_c+wT`$, $`x=x_0+dH`$ with $`|T|,|H|\le1`$. With $`B_j=b_j+4t_c`$ and $`\sigma=\frac{4w}{B_j}T`$,

```math
\frac{b_j}{b_j+4t}e^{-e^{2x}/(b_j+4t)}=\frac{b_j}{B_j}\cdot\frac1{1+\sigma}\exp\Big(-\frac{y\,e^{2dH}}{1+\sigma}\Big),\qquad y=\frac{e^{2x_0}}{B_j}.
```

Here $`b_j/B_j\le1`$ and $`4w/B_j\le w/t_c`$. The term $`e^{-e^{-2x}/b_j}`$ is the case $`\sigma=0`$ with $`y=e^{-2x_0}/b_j`$ and $`h=-dH`$. So on the box $`|T|,|H|\le1`$ the function $`\rho`$ (or $`\varepsilon`$) is a polynomial $`\sum e_{nk}T^nH^k`$ plus a remainder. The remainder is at most $`\sum_{p,j}|c_{pj}|`$, where $`c_j(t)=\sum_{p\le P}c_{pj}T^p`$, times

```math
\sum_{(n,k)\notin[0,N]\times[0,K]}2\Big(\frac{2w}{t_c}\Big)^n(2d)^k+\sum_{k\gt K}(2d)^k .\tag{10}
```

For the first and second $`T`$-derivative every term gets a factor of at most $`(n+P)`$ and $`(n+P)^2`$. The program sums (10) and these variants with an outward factor.

**Lemma 12 (rounding).** The program computes $`e_{nk}`$ in IEEE double precision, unit roundoff $`U=2^{-53}`$, together with the majorant $`\bar e_{nk}`$, the same sum with every coefficient of $`F_{nk}`$ and every $`c_{pj}`$ replaced by its absolute value. The error of $`e_{nk}`$ is at most $`2000\,U\,\bar e_{nk}+\delta\sum|c_{pj}|`$, where $`\delta`$ is the stated allowance for $`y\gt 200`$ and for underflow.

*Proof.* Each term is a product $`c\cdot\frac bB(\frac{4w}B)^n\cdot f_i\,y^ie^{-y}`$ with $`i\le n+k\le19`$ and $`n\le11`$. We count relative errors in units of $`U`$ and round each count up. The centers $`x_0`$ are dyadic and exact, and $`e^{\pm2x_0}`$ is a rounded 40 digit value (1). So $`y`$ has error at most 4. For $`y\le200`$ the effect on $`e^{-y}`$ is at most $`4\cdot200=800`$. The exponential itself: $`m`$ is the integer nearest to $`64y`$, $`r=m/64-y`$ is exact (Sterbenz) with $`|r|\le1/128`$, $`e^{-m/64}`$ is a rounded 40 digit value, and the degree 6 Taylor polynomial of $`e^r`$ has truncation error below $`|r|^7/5000\lt 10^{-18}`$. The total for $`e^{-y}`$ is below 8. The power $`y^i`$ costs at most $`5\cdot19=95`$. The coefficient $`f_i`$ costs 1, the prefactor with its power $`n\le11`$ at most $`4+5\cdot11=59`$, and multiplying by $`c`$ and by the power of two $`d^k`$ at most 2. The sum over $`i`$ costs at most 20. The sum over at most 295 indices $`j`$ costs at most 296, in any order and with or without fused multiply-add. Accumulating over $`p`$ costs at most 20. The sum is below 1400. Second-order terms and the relative error of the computed majorant are covered by the difference to 2000. For $`y\gt 200`$ the program uses $`y=200`$. Since $`y^ie^{-y}`$ decreases for $`y\ge200\gt i`$, both the exact and the computed terms are at most $`c_0=\max_{n,k}\bar F_{nk}(200)e^{-200}`$, where $`\bar F_{nk}`$ has the absolute coefficients. So the difference is at most $`2c_0`$ for each of the two exponentials. The program uses $`\delta=4c_0+10^{-290}`$, and the last term covers underflow. $`\square`$

All later sums of nonnegative numbers are multiplied by $`1+10^{-9}`$, which exceeds their rounding error. The additions of $`x_0^2`$ and of the coefficients of $`v`$ carry an allowance of $`8U`$ times the size of the terms.

**Lemma 13 (bounds on boxes).** On a box with coefficients $`e_{nk}`$ and remainder bound $`\varrho`$, $`\rho\ge e_{00}-\sum_{(n,k)\ne(0,0)}|e_{nk}|-\varrho`$, $`\sup|\varepsilon|\le\sum|e_{nk}|+\varrho`$, $`\sup|\partial_t\varepsilon|\le\frac1w(\sum n|e_{nk}|+\varrho_1)`$, $`\sup|\partial_t^2\varepsilon|\le\frac1{w^2}(\sum n(n-1)|e_{nk}|+\varrho_2)`$. Here $`\varrho_1,\varrho_2`$ are the variants of (10) described above.

*Proof.* $`|T|,|H|\le1`$. $`\square`$

*Tails in $`x`$, outer cells.* The boxes cover $`|x|\le X=9`$. For $`x\lt -X`$ the term $`f(e^{-x})`$ is at most $`\sum|c|\exp(-e^{2X}/b_{\max})`$, which is below $`10^{-80}\sum|c|`$. The term $`H_tf(e^x)`$ differs from $`H_tf(0)`$ by at most $`\sum_j|c_j|e^{-2X}/b_j`$, and $`H_tf(0)`$ is bounded on the subcell by the same Taylor data with $`y=0`$. For $`x\gt X`$ the roles are exchanged, with $`f(0)=\sum_jc_j`$. In both cases $`\rho\ge X^2`$ minus these bounds.

*Tails in $`x`$, central cells.* The boxes cover $`|x|\le X=32`$. For $`|x|\gt X`$ we use $`W\ge e^{|x|}`$, the crude bounds of Lemma 11 for all terms, and the fact that $`(x^2+K)e^{-|x|}`$ decreases in $`|x|`$ for $`|x|\ge2`$ and $`K\ge0`$.

*End points.* Decimal end points of cells are stored as doubles. In each outer subcell $`w`$ is enlarged by more than $`10^{-15}`$. Each central cell is valid for $`|T|\le1+10^{-10}`$, by a factor $`1+10^{-7}`$ in the bounds of $`\varepsilon`$ and an allowance of $`10^{-6}`$ in $`v''`$. This exceeds all rounding errors of the end points, so the closed cells cover the closed intervals.

## Proof of Theorem B

*Step 1.* $`V(t)\gt 0.561`$ for $`0\lt t\le1/2000`$ (Lemma 7, claim 1).

*Step 2.* `cert/outer.json` contains 30 cells that cover $`[1/2000,1/4]`$ and $`[9/20,2]`$. Each has 31 widths $`b_j`$ and coefficients $`c_j(t)`$ quadratic in $`t`$. Lemmas 3, 5, 11, 12, 13 give $`V\gt 0.559`$ on them. For $`t\ge2`$ Lemma 4 gives $`V\gt 0.564`$ (claim 2).

*Step 3.* `cert/central.json` contains 10 cells of half width $`0.01`$ that cover $`[1/4,9/20]`$, with 295 widths $`b_j`$ and polynomials $`c_j`$, $`v`$ of degree 6. Lemma 13 gives $`\|\varepsilon_t\|\le2.61\cdot10^{-8}`$ and the corresponding bounds for its derivatives. Lemmas 9 and 10, with the constants evaluated in interval arithmetic for the worst $`t`$ of each cell, give $`V''\ge v''-|\Phi''|\gt 0.85`$ on $`[1/4,9/20]`$ (claim 3). So $`V`$ is strictly convex there.

*Step 4.* On the cell $`[0.33,0.35]`$ the bounds of Lemma 10 give $`V'(0.34818)\lt 0\lt V'(0.34822)`$. So $`V`$ restricted to $`[1/4,9/20]`$ has exactly one minimizer $`t_*`$, and $`0.34818\lt t_*\lt 0.34822`$. By convexity $`V(a)-|V'(a)|(0.34822-a)\le V(t_*)\le V(a)`$ with $`a=0.34818`$. This gives $`0.558749\lt V(t_*)\lt 0.558750`$ (claim 4).

*Step 5.* Outside $`[1/4,9/20]`$ we have $`V\gt 0.559\gt V(t_*)`$ by Steps 1 and 2. So $`t_*`$ is the only global minimizer on $`(0,\infty)`$. $`\square`$

## Proof of the Corollary

$`V`$ has exactly one global minimizer (Theorem B), and $`V(t_*)\lt 0.558750\lt 0.6168\lt \pi^2/16`$. Theorem A applies. The enclosures of $`c_*`$ and of $`2(\pi^2/12+V(t_*))`$ follow from those of $`t_*`$ and $`V(t_*)`$ by monotonicity, in interval arithmetic. $`\square`$

## Remarks

1. Uniqueness is proved for the global minimizer. Whether $`V`$ has other stationary points outside $`[1/4,9/20]`$ is not decided, and it is not needed.
2. The rate of convergence at finite field is not studied, and nothing in this remark is proved. From the factor $`(1-w^2/\lambda^2)^{-1/2}`$ in (7) we expect corrections to $`2\lambda^2(1-J)`$ of relative order $`1/\lambda^2`$, that is $`1/\log^2A`$. The numbers agree with this. At $`t_A=0.35`$ the value of $`2\lambda^2(1-J)`$ is about $`1.637`$ for $`A=10^3`$ and about $`1.529`$ for $`A=10^4`$, still about 11 percent above the limit $`\pi^2/12+V(0.35)\approx1.381`$. So agreement at realistic fields should be slow. In the same runs the second moment of $`q`$ at a field zero is much closer to its limit (claim 5 and `runs/pde_test.log`). Claim 5 of the checker is therefore a test of the recursion, not of the value of $`c_*`$.
3. The certificates were found by linear programming and by least squares. The proof does not use how they were found.
