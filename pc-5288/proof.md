# Higher response moments survive at finite density: proof

## 0. Result

Equation numbers (23) to (30) refer to arXiv:2108.02407. Write $`\rho=\hat\varphi/2`$, $`\zeta=\hat\zeta`$, $`v_0=\hat v_0`$, all positive.
The interaction is purely repulsive (hard spheres, $`w_0=0`$). The temperature is zero and the persistence time is infinite, so $`G_C=v_0^2`$.

**Walls.** $`V_\lambda`$ is a regularized hard wall with force $`f_\lambda=-V_\lambda'`$. We assume that $`f_\lambda\ge 0`$ is convex, nonincreasing, Lipschitz with a constant $`\Lambda_\lambda`$, zero on $`[0,\infty)`$, and that $`f_\lambda(-b)\to\infty`$ as $`\lambda\to\infty`$ for every $`b\gt 0`$. The wall $`V=\lambda h^2\theta(-h)/2`$ of the source paper (Section IV there) is the main example, with $`f=\lambda h^-`$ and $`h^-=\max(-h,0)`$. Put $`k=V''=-f'`$ (right derivative). So $`0\le k\le\Lambda`$, and $`k(h)=0`$ for $`h\ge0`$.

**Solutions.** $`g_0`$ is a nondecreasing initial pair distribution with $`0\le g_0\le 1`$, $`g_0(+\infty)=1`$, $`g_0(-\infty)=0`$ and $`\int e^{h}dg_0(h)\lt \infty`$. Hard spheres have $`g_0=\theta`$. A solution at stiffness $`\lambda`$ is a triple $`(\kappa,M_R,M_C)`$, bounded and measurable on bounded time sets, with $`M_C`$ continuous, that satisfies (23) to (29). Here $`\Xi`$ is centred Gaussian with covariance $`v_0^2+M_C(t,s)`$.

**Stationary regime (R).** As $`t\to\infty`$, for fixed $`\lambda`$:

- (R1) There is a kernel $`M^\lambda`$ on $`(0,\infty)`$ with $`\int_0^t|M_R(t,t-\tau)-M^\lambda(\tau)|d\tau\to0`$ and $`\chi_1(t)\to\chi_1^\lambda=\int_0^\infty\tau M^\lambda(\tau)d\tau\lt \infty`$.
- (R2) The velocity autocorrelation $`R_v(t,s)=2\partial_t\partial_s C(t,s)`$ of a tagged particle is bounded, and $`R_v(t+a,t+b)\to R^\lambda(a-b)`$ for all real $`a,b`$ with $`R^\lambda`$ continuous.
- (R3) The system is not arrested: the mean-square displacement $`\Delta_r(t)`$ tends to infinity.

These conditions make precise the homogeneous stationary regime of the question. We do not prove that such a regime exists. At a density where none exists the theorem is empty.

The bound $`\chi_1^\lambda\le X`$ in the theorem is a further assumption of ours. It says that the friction correction stays finite in the hard-wall limit. See Section 9 for the excluded case.

> **Theorem.** Fix $`\hat\varphi,\zeta,v_0\gt 0`$, a wall family as above and $`X\lt \infty`$. There are $`r\gt 0`$, $`c\gt 0`$ and $`\lambda_0`$ such that every solution with (R), $`\lambda\ge\lambda_0`$ and $`\chi_1^\lambda\le X`$ satisfies
>
```math
\int_r^\infty \tau M^\lambda(\tau)\,d\tau\ \ge\ c .
```

> Consequently $`\liminf_{t\to\infty}\chi_n(t)\ge c\,r^{n-1}`$ for every real $`n\gt 1`$ and every $`\lambda\ge\lambda_0`$.

So, at every density $`\hat\varphi\gt 0`$ where solutions with (R) exist and their friction correction stays bounded in the hard-wall limit, $`\liminf_{\lambda\to\infty}\liminf_{t\to\infty}\chi_n(t)\gt 0`$ for every $`n\ge2`$. Under these conditions the answer to the question is No.

The second sentence follows from the first. By (R1) and Fatou's lemma along a subsequence, $`\liminf_t\chi_n(t)\ge\int\tau^nM^\lambda\ge r^{n-1}\int_r^\infty\tau M^\lambda`$. Here $`M_R\ge0`$ is used (Lemma 1).

**Idea.** In contact the pair response relaxes at rate $`\lambda`$. After the pair leaves the wall, $`V''=0`$ and the response does not decay. It is released at the next hit. If all memory were local, the released weight per second hit would be exactly $`\zeta+\chi_1`$. Second hits happen because the collisional noise $`M_C`$ cannot be frozen. This contradicts locality.

**By-product (Proposition 6).** At every finite $`\lambda`$ the stationary velocity variance of the relative free motion is exactly $`R^\lambda(0)=v_0^2/(\zeta(\zeta+\chi_1^\lambda))`$, and $`M_C^\lambda(0)\le v_0^2\chi_1^\lambda/\zeta`$.

## 1. Free path and forced path

Let $`G(t,s)`$ solve $`\zeta\partial_tG=-\kappa(t)G+\int_s^tM_R(t,u)G(u,s)du`$ with $`G(s,s)=1/\zeta`$. By (29), $`{\cal R}=G/2`$. Put $`y_f(t)=\int_0^tG(t,s)\Xi(s)ds`$. The function $`\frac12E[y_f(t)y_f(t')]`$ solves the first equation in (29), because $`E[\Xi(t)y_f(t')]=2\int_0^{t'}[v_0^2+M_C(t,s)]{\cal R}(t',s)ds`$. That linear equation has one solution, so $`C(t,t')=\frac12E[y_f(t)y_f(t')]`$. Hence

```math
\mathrm{Var}\,y_f(t)=2\Delta_r(t),\qquad \mathrm{Var}(y_f(t)-y_f(s))=2\Delta(t,s),\qquad R_v(t,s)=E[y_f'(t)y_f'(s)].
```

By (24), $`y=y_f+z`$ with $`z(t)=\int_0^tG(t,s)f(h(s))ds`$. Write $`h_f=h_0+y_f+\Delta_r`$, so $`h=h_f+z`$. All equations are linear Volterra equations with a Lipschitz nonlinearity, so each path is uniquely determined. Write $`\langle\cdot\rangle`$ for $`\int e^{h_0}g_0(h_0)E[\cdot\,|h_0]dh_0`$, so $`M_C=\rho\langle ff\rangle`$ and $`M_R(t,s)=\rho\langle k(h(t))H(t,s)\rangle`$.

**Lemma 1.** $`M_R\ge0`$, $`G\ge0`$, $`H\ge0`$ and $`z\ge0`$.

*Proof.* Fix $`T`$ and let $`B`$ bound $`|\kappa|`$ and $`|M_R|`$ on $`[0,T]`$. Equation (26) is linear with bounded coefficients and $`H(s,s)=k(h(s))/\zeta\in[0,\Lambda/\zeta]`$. So $`|H|\le\bar H`$ on $`[0,T]`$ for a constant $`\bar H`$ that does not depend on the path. The variation of constants formula with the integrating factor $`\exp(\int(\kappa+k)/\zeta)`$ gives

```math
H^-(t,s)\le C\int_s^t\!\!\int_s^{u}\big[B\,H^-(u',s)+\bar H\,M_R^-(u,u')\big]du'du .
```

Also $`M_R^-(u,u')\le\rho\Lambda\,N_T\,\mathrm{ess\,sup}\,H^-(u,u')`$ with $`N_T=\sup_{t\le T}\langle 1_{h(t)\lt 0}\rangle`$. This is finite. The part $`h_0\lt 0`$ contributes at most 1. For $`h_0\ge0`$ we have $`h\ge y`$ because $`\Delta_r\ge0`$, so $`f(h)\le\Lambda h^-\le\Lambda|y|`$. Gronwall gives $`|y|\le C_T\int_0^T|\Xi|`$, and $`h(t)\lt 0`$ forces $`h_0\le C_T\int_0^T|\Xi|`$. That part is at most $`E\exp(C_T\int_0^T|\Xi|)\lt \infty`$ by Jensen's inequality. Let $`\vartheta(t)`$ be the supremum over $`0\le s\le u\le t`$ of the essential supremum of $`H^-(u,s)`$. This is a bounded nondecreasing function, hence measurable. For fixed $`s`$ and $`u`$, Fubini's theorem shows that for almost every path $`H^-(u',s)\le\vartheta(u)`$ for almost every $`u'\in[s,u]`$. The bound on $`M_R^-`$ gives $`M_R^-(u,u')\le\rho\Lambda N_T\vartheta(u)`$ for every $`u'\le u`$. Insert both bounds in the double integral. The inner integral is at most $`T(B+\rho\Lambda N_T\bar H)\vartheta(u)`$. So $`H^-(t,s)\le C'\int_0^t\vartheta(u)du`$ for almost every path, with $`C'`$ independent of $`s`$ and $`t`$. The right side is nondecreasing in $`t`$, so $`\vartheta(t)\le C'\int_0^t\vartheta`$, and Gronwall's lemma gives $`\vartheta=0`$. Hence $`H\ge0`$ and $`M_R\ge0`$. With $`M_R\ge0`$ the same formula for $`G`$ is a Volterra equation with a nonnegative kernel and a positive source, so $`G\ge0`$. Then $`z\ge0`$. $`\square`$

**Lemma 2.** Let $`\gamma(t)=\kappa(t)-\int_0^tM_R(t,s)ds`$. Then

```math
\gamma(t)=\rho\int e^{h_0}E[f(h(t))|h_0]\,dg_0(h_0),\qquad 0\le\gamma(t)\le \frac{2\rho\Lambda}{e}\Big(\int e^{h}dg_0\Big)^{1/2}e^{-\Delta_r(t)/4}.
```

In particular $`\gamma(t)(1+\sqrt{\Delta_r(t)})\to0`$ under (R3).

*Proof.* Fix the noise. The map $`h_0\mapsto h(t,h_0)`$ is Lipschitz, uniformly on $`[0,T]`$. So for almost every $`h_0`$ the derivative $`q(t)=\partial_{h_0}h(t)`$ exists for almost every $`t`$. The chain rule $`\partial_{h_0}f(h(t))=-k(h(t))q(t)`$ holds almost everywhere. Indeed $`f`$ fails to be differentiable on a countable set only, and for each value $`a`$ the set where $`h(t,h_0)=a`$ and $`q\ne0`$ is countable, while both sides vanish where $`q=0`$. Differentiating the integrated equation (24) gives $`\zeta q'=-\kappa(q-1)+\int_0^tM_R(t,s)(q(s)-1)ds-kq`$ with $`q(0)=1`$. The function $`1-\int_0^tH(t,s)ds`$ solves the same linear problem by (26). So $`\int_0^tH(t,s)ds=1-q(t)`$. Put $`\Phi(h_0)=E[f(h(t))|h_0]`$. Then

```math
\int_0^tM_R(t,s)ds=\rho\langle k\rangle-\rho\langle kq\rangle=\rho\langle k\rangle+\rho\int e^{h_0}g_0\Phi'dh_0=\rho\langle k\rangle-\rho\langle f\rangle-\rho\int e^{h_0}\Phi\,dg_0 .
```

Boundary terms vanish, since $`0\le\Phi(h_0)\le\Lambda E(h_0+y_f(t)+\Delta_r(t))^-`$. By (25), $`\kappa=\rho\langle k\rangle-\rho\langle f\rangle`$. This gives the formula. For the bound use $`x^-\le\frac2e e^{-x/2}`$ and $`E\exp(-\frac12(h_0+y_f+\Delta_r))=\exp(-\frac{h_0}2-\frac{\Delta_r}{4})`$, and then $`\int e^{h/2}dg_0\le(\int e^hdg_0)^{1/2}`$. $`\square`$

For hard spheres and one collision this is the first formula of (53) in the source paper.

## 2. Gaussian paths in a weighted space

Let $`W`$ be the separable Banach space of continuous $`x:\mathbb R\to\mathbb R`$ with $`x(t)/(1+t^2)\to0`$ at $`\pm\infty`$ and norm $`\sup|x(t)|/(1+t^2)`$.

**Lemma 3.** Let $`x_j(t)=\int_0^tv_j`$ be centred Gaussian processes on $`\mathbb R`$ with $`Ev_j(t)^2\le\sigma^2`$ for all $`t`$ and $`j`$.

1. $`N_j=\sup_t|x_j(t)|/(1+|t|^{3/2})`$ satisfies $`EN_j^p\le C_p\sigma^p`$ for every $`p\ge1`$.
2. $`E\exp(q\sup_{[0,1]}|x_j|)\le2\exp(q^2\sigma^2/2)`$.
3. If the covariances of $`x_j`$ converge pointwise, then $`x_j`$ converges in law in $`W`$ to a centred Gaussian process $`x`$.

*Proof.* For $`2^i\le|t|\le2^{i+1}`$ we have $`|x_j(t)|\le\int_{|s|\le2^{i+1}}|v_j|`$. By Jensen's inequality the $`p`$-th moment of this integral is at most $`2^{(i+2)p}c_p\sigma^p`$. Dividing by $`2^{3ip/2}`$ gives a summable series in $`i\ge0`$, and $`|t|\le1`$ is similar. This is 1. Item 2 is Jensen's inequality for $`\exp(q\int_0^1|v_j|)`$. For 3, finite-dimensional laws converge. On $`[-A,A]`$, $`|x_j(t)-x_j(s)|\le|t-s|^{1/2}(\int_{-A}^Av_j^2)^{1/2}`$, and the last integral has mean at most $`2A\sigma^2`$. This gives tightness on compact sets. By 1, $`\sup_{|t|\ge A}|x_j|/(1+t^2)\le N_j\sup_{t\ge A}(1+t^{3/2})/(1+t^2)`$, which is small in probability uniformly in $`j`$ for large $`A`$. So the laws are tight in $`W`$. $`\square`$

## 3. The long-time limit

Fix $`\lambda`$ and a solution with (R). Write $`M_R(\tau)`$ for $`M^\lambda(\tau)`$, and

```math
m(\tau)=\int_\tau^\infty M_R,\quad \chi_0=m(0),\quad \chi_1=\int_0^\infty m,\quad \zeta_*=\zeta+\chi_1,\quad \hat m(\omega)=\int_0^\infty m(\tau)e^{-i\omega\tau}d\tau .
```

**The symbol does not vanish.** $`\zeta+\hat m(\omega)\ne0`$ for real $`\omega`$. This is clear for $`\omega=0`$. Let $`\omega\gt 0`$. Pair each half period with the next one. Since $`m`$ is nonincreasing, $`\int_0^\infty m\sin(\omega\tau)d\tau\ge0`$, and equality forces $`m`$ to be constant on each full period. In that case $`\hat m(\omega)=0`$ and the value is $`\zeta`$. Otherwise the imaginary part is not zero. Negative $`\omega`$ follow by conjugation. At infinity the symbol tends to $`\zeta\gt 0`$. By Wiener's theorem for the algebra of measures $`a\delta_0+L^1(\mathbb R)`$, there is $`K=\delta_0/\zeta-r_K`$ with $`r_K\in L^1(\mathbb R)`$ and $`(\zeta\delta_0+m)*K=\delta_0`$.

**Proposition 4.** Let $`S`$ be the spectral measure of $`R^\lambda`$, that is $`R^\lambda(\tau)=\int\cos(\omega\tau)S(d\omega)`$, let $`v`$ be the stationary centred Gaussian process with this covariance, $`x(t)=\int_0^tv`$, and $`\Delta(t)=\frac12\mathrm{Var}\,x(t)=\int\frac{1-\cos\omega t}{\omega^2}S(d\omega)`$.

(a) $`M_C(t+a,t+b)\to M_C(a-b)`$, a continuous positive-definite function with spectral measure $`\hat M_C\ge0`$, and

```math
|\zeta+\hat m(\omega)|^2S(d\omega)=v_0^2\delta_0(d\omega)+\hat M_C(d\omega).\tag{3.1}
```

In particular $`S(\{0\})\ge v_0^2/\zeta_*^2`$ and $`\Delta(t)\ge\frac12v_0^2t^2/\zeta_*^2`$.

(b) Let $`\mu`$ be the law of $`F(t)=u+x(t)+\Delta(t)`$, $`t\in\mathbb R`$, under $`e^udu\otimes P`$. Then $`\mu`$ is invariant under time shifts, and $`F\to+\infty`$ at $`\pm\infty`$ for almost every path. Define $`z=z[F]`$ as the solution of

```math
\zeta z'(t)=f(h(t))-\int_0^\infty M_R(\tau)[z(t)-z(t-\tau)]d\tau,\qquad h=F+z,\tag{3.2}
```

with $`z=0`$ before the first time at which $`F\lt 0`$. Define $`H(t,s)`$ for $`t\ge s`$ by $`H(s,s)=k(h(s))/\zeta`$ and

```math
\zeta\partial_tH(t,s)=-\chi_0H(t,s)-k(h(t))H(t,s)+\int_s^tM_R(t-u)H(u,s)du .
```

Then $`M_C(\tau)=\rho\int f(h(0))f(h(\tau))d\mu`$ for all $`\tau`$, and $`M_R(\tau)=\rho\int k(h(0))H(0,-\tau)d\mu`$ for almost every $`\tau\gt 0`$.

*Proof of (a).* By Scheffé's lemma and (R1), $`\int_0^t\tau|M_R(t,t-\tau)-M_R(\tau)|d\tau\to0`$. From the equation of $`G`$,

```math
\Xi(t)=\zeta y_f'(t)+\gamma(t)y_f(t)+\int_0^tM_R(t,t-\tau)\int_0^\tau y_f'(t-u)du\,d\tau .
```

The middle term has $`L^2`$ norm $`\gamma\sqrt{2\Delta_r}\to0`$ by Lemma 2. Since $`R_v`$ is bounded, dominated convergence gives that $`E[\Xi(t+a)\Xi(t+b)]`$ tends to the covariance of $`\zeta v+m*v`$ at $`a,b`$. This function is continuous with spectral measure $`|\zeta+\hat m|^2S`$. It equals $`v_0^2+\lim M_C(t+a,t+b)`$. Each $`M_C(t,s)=\rho\langle f(h(t))f(h(s))\rangle`$ is positive definite, so the limit is, and Bochner's theorem gives (3.1). At $`\omega=0`$ the symbol is $`\zeta_*`$.

*Ballistic lower bound at finite times.* There are $`c',C'\gt 0`$ with $`\Delta(t,s)\ge c'(t-s)^2-C'`$ for all $`t\ge s\ge0`$. Since $`M_C`$ is positive definite, $`\Xi=v_0\xi+\Xi'`$ in law with independent parts and $`\xi`$ standard normal. So $`y_f=v_0\xi g+y'`$ with $`g(t)=\int_0^tG(t,s)ds`$ and $`y'`$ independent of $`\xi`$. Hence $`|g'|\le\sup R_v^{1/2}/v_0`$, $`v_0|g|\le\sqrt{2\Delta_r}`$ and $`\Delta(t,s)\ge\frac12v_0^2(g(t)-g(s))^2`$. The function $`g`$ solves $`\zeta g'(t)+\gamma(t)g(t)+\int_0^tM_R(t,t-\tau)\int_0^\tau g'(t-u)dud\tau=1`$, and $`\gamma g\to0`$. Take $`t_j\to\infty`$. Along a subsequence $`g'(t_j+\cdot)\to w`$ weak-* in $`L^\infty(\mathbb R)`$, and $`\zeta w+m*w=1`$. Convolving with $`K`$ gives $`w=1/\zeta_*`$. So $`\int_t^{t+1}g'\to1/\zeta_*`$ as $`t\to\infty`$. Therefore $`g(t)-g(s)\ge(t-s)/(2\zeta_*)-C`$ for all $`t\ge s\ge0`$, and the claim follows.

*Invariance of $`\mu`$.* For real $`a`$ substitute $`u=u'-x(a)-\Delta(a)`$. Then $`e^udu=e^{u'}e^{-x(a)-\Delta(a)}du'`$, and $`e^{-x(a)-\Delta(a)}`$ is a probability density because $`\mathrm{Var}\,x(a)=2\Delta(a)`$. Under it $`x(t)-x(a)`$ has the old covariance and mean $`-\mathrm{Cov}(x(t)-x(a),x(a))=-\Delta(t)+\Delta(a)+\Delta(t-a)`$. So $`F(t)=u'+[x(t)-x(a)]+\Delta(t)-\Delta(a)`$ has the law of $`u'+\tilde x(t-a)+\Delta(t-a)`$, with $`\tilde x`$ a copy of $`x`$. (This is the Brown-Resnick construction.) By Lemma 3, $`|x(t)|\le N(1+|t|^{3/2})`$, so $`F\to\infty`$ at both ends.

*Proof of (b).* The same substitution at finite times, with $`u=h_0+y_f(t_0)+\Delta_r(t_0)`$, shows the following. Under $`e^{h_0}dh_0\otimes P`$ the path $`h_f(t_0+t)`$, $`t\ge-t_0`$, has the law of

```math
F_{t_0}(t)=u+x_{t_0}(t)+\Delta(t_0+t,t_0),\qquad x_{t_0}(t)=y_f(t_0+t)-y_f(t_0)\ \text{(in law)},
```

under $`e^udu\otimes P`$, and $`h_0=F_{t_0}(-t_0)`$. Extend $`x_{t_0}`$ by a constant for $`t\lt -t_0`$. By (R2) and Lemma 3, $`x_{t_0}\to x`$ in law in $`W`$. Fix a sequence $`t_0\to\infty`$. By Skorokhod's theorem we may assume almost sure convergence in $`W`$ along it. Also $`\Delta(t_0+t,t_0)\to\Delta(t)`$ locally uniformly. Write $`\epsilon_{t_0}=\|x_{t_0}-x\|_W\to0`$. The ballistic bound gives, for $`-t_0\le t\le0`$,

```math
F_{t_0}(t)\ge u-|x(t)|-\epsilon_{t_0}(1+t^2)+c't^2-C'.
```

Since $`x(t)=o(t^2)`$, almost every path has a $`T`$ such that $`F_{t_0}\gt 0`$ on $`[-t_0,-T]`$ for all large $`t_0`$. So there is no contact before $`-T`$ and $`z=0`$ there. Moreover $`g_0(h_0)=g_0(F_{t_0}(-t_0))\to1`$. On $`[-T,A]`$ the coefficients of (24) converge: $`\kappa(t_0+t)\to\chi_0`$ and $`M_R(t_0+t,t_0+t-\cdot)\to M_R`$ in $`L^1`$, uniformly in $`t\in[-T,A]`$. Let $`z_{t_0}`$ and $`z`$ be the two solutions, which both vanish before $`-T`$. Subtract their equations and put $`d(t)=\sup_{[-T,t]}|z_{t_0}-z|`$. The force terms differ by at most $`\Lambda|F_{t_0}-F|+\Lambda d(t)`$, and the memory terms by at most $`Cd(t)`$ plus a multiple of $`\sup_{[-T,A]}|z|`$ times

```math
\eta_{t_0}=\sup_{t\in[-T,A]}\Big(|\kappa(t_0+t)-\chi_0|+\int|M_R(t_0+t,t_0+t-\tau)-M_R(\tau)|d\tau\Big)\to0 .
```

So $`d(t)\le C\int_{-T}^td+o(1)`$, and Gronwall's lemma gives uniform convergence of $`z_{t_0}`$ to $`z`$ on $`[-T,A]`$. Hence $`h_{t_0}=F_{t_0}+z_{t_0}\to h`$ uniformly there.

Since $`z\ge0`$, $`f(h(t))\le\Lambda F_{t_0}(t)^-`$, and at $`t=0`$ this is $`\Lambda u^-`$. So $`f(h(0))f(h(\tau))\le\Lambda^21_{u\lt 0}|u|(|u|+|x_{t_0}(\tau)|)`$, which is uniformly integrable for $`e^udu\otimes P`$, because $`E|x_{t_0}(\tau)|^2\le\tau^2\sup R_v`$ is bounded and $`\int_{-\infty}^0|u|^pe^udu\lt \infty`$ for every $`p\ge0`$. This gives the formula for $`M_C`$.

For $`M_R`$, note first that $`h(t)`$ in (3.2) is strictly increasing in $`u`$. The difference $`D`$ of two such paths is a positive constant in the far past and satisfies $`\zeta D'\ge-(\chi_0+\Lambda)D+\int M_R(\tau)D(t-\tau)d\tau`$, so $`D\gt 0`$ by Lemma 5 below. Let $`E_f`$ be the countable set where $`f`$ is not differentiable. For fixed $`x`$ and $`t`$ at most countably many $`u`$ give $`h(t)\in E_f`$. So for almost every $`(u,x)`$, $`h(0)\notin E_f`$, $`h(-\tau)\notin E_f`$ and $`h(t)\notin E_f`$ for almost every $`t`$. The right derivative of a convex function is continuous at each point where the function is differentiable. So for such paths $`k(h_{t_0}(t))\to k(h(t))`$ for almost every $`t`$ and at $`t=0,-\tau`$. Let $`H_{t_0}`$ be the response along $`h_{t_0}`$ with time measured from $`t_0`$. Both $`H_{t_0}(\cdot,-\tau)`$ and $`H(\cdot,-\tau)`$ solve linear Volterra equations on $`[-\tau,0]`$ with bounded coefficients. Their difference is bounded through Gronwall's lemma by

```math
C\Big(|k(h_{t_0}(-\tau))-k(h(-\tau))|+\int_{-\tau}^0|k(h_{t_0}(t))-k(h(t))|dt+\eta_{t_0}\Big),
```

which tends to zero by bounded convergence. So $`H_{t_0}(0,-\tau)\to H(0,-\tau)`$. Finally $`0\le H\le\Lambda/\zeta`$: the function $`q=\Lambda/\zeta-H(\cdot,s)`$ starts nonnegative and satisfies $`\zeta q'=-(\kappa+k)q+\int_s^tM_Rq+\frac\Lambda\zeta[\kappa+k-\int_s^tM_R]`$ with a nonnegative last term by Lemma 2. So $`kH\le(\Lambda^2/\zeta)1_{u\lt 0}`$ at time $`t_0`$, and dominated convergence gives $`M_R(t_0,t_0-\tau)\to\rho\int k(h(0))H(0,-\tau)d\mu`$ for every $`\tau\gt 0`$. By (R1) this limit is $`M_R(\tau)`$ for almost every $`\tau`$. $`\square`$

**Tested response.** For bounded measurable $`P\ge0`$ put $`u_P(t)=\int_{-\infty}^tH(t,s)P(s)ds`$. Then

```math
\zeta u_P'=-\int_0^\infty M_R(\tau)[u_P(t)-u_P(t-\tau)]d\tau-k(h)(u_P-P),\tag{3.3}
```

with $`u_P=0`$ before the first contact. By Proposition 4 and invariance of $`\mu`$, for every interval $`I`$,

```math
\rho\int d\mu\int_Ik(h(t))u_P(t)dt=\int_Idt\int_0^\infty M_R(\tau)P(t-\tau)d\tau .\tag{3.4}
```

**Two integrated forms.** For a bounded function $`w`$ that vanishes in the far past, $`\frac{d}{dt}(m*w)=\int_0^\infty M_R(\tau)[w(t)-w(t-\tau)]d\tau`$. So with $`L=\zeta z+m*z`$ and $`J=\zeta u_P+m*u_P`$,

```math
L'=f(h)\ge0,\qquad J'=-k(h)(u_P-P).\tag{3.5}
```

## 4. Positivity

**Lemma 5.** Let $`q`$ be bounded on $`(-\infty,A]`$, nonnegative on $`(-\infty,-T]`$ and absolutely continuous on $`[-T,A]`$. Let $`a`$ be bounded and measurable, and suppose $`\zeta q'\ge-\int_0^\infty M_R(\tau)[q(t)-q(t-\tau)]d\tau-aq`$ for almost every $`t\in[-T,A]`$. Then $`q\ge0`$. If in addition $`q\gt 0`$ at $`-T`$, then $`q\gt 0`$.

*Proof.* Let $`E(t)=\exp(\int_{-T}^t(\chi_0+a)/\zeta)`$. Then $`(Eq)'\ge\frac E\zeta\int M_R(\tau)q(t-\tau)d\tau\ge-\frac{E\chi_0}\zeta n(t)`$ with $`n(t)=\sup_{[-T,t]}q^-`$. So $`n(t)\le C\int_{-T}^tn`$ and $`n=0`$. Then $`(Eq)'\ge0`$, which gives the second claim. $`\square`$

Consequences: $`z\ge0`$. If $`0\le P\le1`$ then $`0\le u_P\le1`$ (apply the lemma to $`u_P`$ and to $`1-u_P`$).

## 5. Exact energy balance

**Proposition 6.** At every finite $`\lambda`$, under (R),

```math
R^\lambda(0)=S(\mathbb R)=\frac{v_0^2}{\zeta(\zeta+\chi_1)}\qquad\text{and}\qquad M_C(0)\le\frac{v_0^2\chi_1}{\zeta}.
```

*Proof.* Put $`\sigma^2=S(\mathbb R)`$ and $`c=\frac12v_0^2/\zeta_*^2`$.

*Step 1.* $`\int V(h(t))d\mu`$ is finite, since $`V(h(0))\le\frac\Lambda2(u^-)^2`$, and it does not depend on $`t`$. We have $`h'=v+\Delta'+z'`$. On each path $`f(h)`$ is bounded with compact support, because $`h\ge F`$ and $`F\to\infty`$. Also $`z'`$ is bounded and $`\zeta z'+m*z'=f(h)`$. Convolving with $`K`$ gives $`z'=K*f(h)`$. Under the change of base point in the proof of Proposition 4, $`v(s)+\Delta'(s)`$ becomes $`v(0)`$. So

```math
\int f(h(s))|v(s)+\Delta'(s)|d\mu=\int f(h(0))|v(0)|d\mu\le\Lambda\int_{-\infty}^0|u|e^udu\,E|v(0)|\lt \infty .
```

By Cauchy-Schwarz $`\int f(h(0))|z'(0)|d\mu\le\|K\|M_C(0)/\rho\lt \infty`$. So we may integrate $`\frac{d}{dt}V(h)=-f(h)h'`$ and get

```math
\int f(h(0))v(0)d\mu+\frac1\rho\int K(d\tau)M_C(\tau)=0.\tag{5.1}
```

*Step 2.* We show

```math
\rho\int f(h(0))v(0)d\mu=-\int_0^\infty M_R(\tau)\Delta'(\tau)d\tau .\tag{5.2}
```

Let $`\psi(s)=\mathrm{Cov}(x(s),v(0))=\int_0^sR^\lambda=\Delta'(s)`$. Then $`\psi(0)=0`$, $`\psi`$ is odd and $`|\psi(s)|\le\sigma^2|s|`$. The Cameron-Martin formula gives

```math
\int f(h[F+\varepsilon\psi](0))d\mu=\int f(h[F](0))e^{\varepsilon v(0)-\varepsilon^2\sigma^2/2}d\mu .
```

The derivative of the right side at $`\varepsilon=0`$ is $`\int f(h(0))v(0)d\mu`$, since $`f(h(0))\le\Lambda u^-`$ and, for $`0\lt |\varepsilon|\le1`$, $`|e^{\varepsilon v(0)-\varepsilon^2\sigma^2/2}-1|/|\varepsilon|\le(|v(0)|+\sigma^2)e^{|v(0)|+\sigma^2}`$ by the mean value theorem. The product is integrable because $`v(0)`$ is Gaussian and independent of $`u`$. For the left side let $`\delta_\varepsilon=(z[F+\varepsilon\psi]-z[F])/\varepsilon`$, $`0\lt |\varepsilon|\le1`$. It satisfies

```math
\zeta\delta_\varepsilon'=-\int M_R(\tau)[\delta_\varepsilon(t)-\delta_\varepsilon(t-\tau)]d\tau-a_\varepsilon(\delta_\varepsilon+\psi),
```

where $`a_\varepsilon\in[0,\Lambda]`$ is minus the chord slope of $`f`$ between the two paths. It vanishes unless one of the two paths is negative, which needs $`F(t)\lt |\psi(t)|`$. Let $`T_*`$ be the largest $`|t|`$ with $`t\le0`$ and $`F(t)\le|\psi(t)|`$ ($`0`$ if there is none). On $`(-\infty,0]`$ the constants $`\pm\sigma^2T_*`$ bound $`\delta_\varepsilon`$ by Lemma 5, since $`|\psi|\le\sigma^2T_*`$ where $`a_\varepsilon\ne0`$. At $`|t|=T_*`$ we have $`ct^2\le|u|+N(1+|t|^{3/2})+\sigma^2|t|`$ with $`N=\sup_t|x(t)|/(1+|t|^{3/2})`$. One of the four terms $`|u|`$, $`N`$, $`N|t|^{3/2}`$, $`\sigma^2|t|`$ is at least $`ct^2/4`$, so

```math
T_*\le\Big(\frac{4|u|}c\Big)^{1/2}+\Big(\frac{4N}c\Big)^{1/2}+\frac{16N^2}{c^2}+\frac{4\sigma^2}c .
```

Since $`\psi(0)=0`$, the difference quotient of $`f(h(0))`$ is at most $`\Lambda|\delta_\varepsilon(0)|\le\Lambda\sigma^2T_*`$, and it vanishes unless $`F(0)=u\lt 0`$. So it is dominated by $`\Lambda\sigma^2T_*1_{u\lt 0}`$, which does not depend on $`\varepsilon`$. This is integrable for $`e^udu\otimes P`$ because $`N`$ has all moments by Lemma 3. For almost every path $`h(t)\notin E_f`$ for almost every $`t`$ and for $`t=0`$, as shown in Section 3. Since $`|z[F+\varepsilon\psi]-z[F]|\le|\varepsilon|\sigma^2T_*`$, the two paths converge to each other uniformly on $`[-T_*,0]`$. Hence $`a_\varepsilon\to k(h)`$ at almost every time. Both $`\delta_\varepsilon`$ and its limit vanish before $`-T_*`$, so Gronwall's lemma on $`[-T_*,0]`$ gives $`\delta_\varepsilon\to\delta`$, where $`\delta`$ solves the same equation with $`a_\varepsilon`$ replaced by $`k(h)`$. By (3.3) and linearity $`\delta(t)=-\int H(t,s)\psi(s)ds`$, and the quotient tends to $`k(h(0))\int_0^\infty H(0,-\tau)\psi(-\tau)d\tau`$. Integrating and using Proposition 4 gives (5.2). Fubini's theorem applies because $`\int M_R|\Delta'|\le\sigma^2\chi_1`$.

*Step 3.* We have $`\Delta'(\tau)=\int\frac{\sin\omega\tau}\omega S(d\omega)`$, and an integration by parts gives $`\int_0^\infty M_R(\tau)\frac{\sin\omega\tau}\omega d\tau=\mathrm{Re}\,\hat m(\omega)`$. Since $`M_C`$ is even, $`\int K(d\tau)M_C(\tau)=\int\mathrm{Re}\frac1{\zeta+\hat m}d\hat M_C`$. With (5.1), (5.2) and (3.1),

```math
\int\mathrm{Re}\,\hat m\,dS=\int\frac{\zeta+\mathrm{Re}\,\hat m}{|\zeta+\hat m|^2}d\hat M_C=\int(\zeta+\mathrm{Re}\,\hat m)dS-\frac{v_0^2}{\zeta_*}.
```

So $`\zeta S(\mathbb R)=v_0^2/\zeta_*`$. Finally $`|\hat m|\le\chi_1`$ gives $`v_0^2+M_C(0)=\int|\zeta+\hat m|^2dS\le\zeta_*^2\sigma^2=v_0^2\zeta_*/\zeta`$. $`\square`$

Check: for one collision $`\chi_1=\hat\varphi\zeta/4`$ and $`M_C(0)=\hat\varphi v_0^2/4`$ in the source paper, which is equality at first order.

## 6. Two pathwise lemmas

For a kernel $`M_R`$ put $`e(r)=\int_r^\infty\tau M_R(\tau)d\tau`$. Then

```math
\int_r^\infty m=\int_r^\infty(\tau-r)M_R(\tau)d\tau\le e(r),\qquad\int_r^\infty M_R\le e(r)/r.\tag{6.1}
```

**Lemma 7 (stability).** Let $`\lambda_j\to\infty`$, and let $`M_j\ge0`$ be kernels with $`\chi_0^j\lt \infty`$, $`\chi_1^j\to\chi\lt \infty`$ and $`e_j(r)\to0`$ for every $`r\gt 0`$. Let $`F_j\to F`$ be continuous functions, converging locally uniformly, with $`F_j\ge0`$ on $`(-\infty,-T]`$. Let $`z_j=z[F_j]`$ solve (3.2) with $`z_j=0`$ on $`(-\infty,-T]`$. Put $`M_j^*(t)=\sup_{s\le t}F_j^-(s)`$ and $`M^*(t)=\sup_{s\le t}F^-(s)`$. Then:

1. $`0\le z_j\le M_j^*`$ and $`0\le L_j\le(\zeta+\chi_1^j)M_j^*`$ for every $`j`$. Only $`M_j\ge0`$ and $`\chi_1^j\lt \infty`$ are used here.
2. $`z_j\to M^*`$ and $`L_j\to(\zeta+\chi)M^*`$ uniformly on $`[-T,A]`$ for every $`A`$.

*Proof.* 1. Suppose $`z_j(t)\gt M_j^*(t)`$ for some $`t`$. Let $`t_0`$ be the first point where $`z_j`$ attains its maximum over $`[-T,t]`$. Then $`z_j(t_0)\gt M_j^*(t_0)`$, so $`h_j=F_j+z_j\gt 0`$ and $`f=0`$ near $`t_0`$. Hence $`\zeta z_j'(t_0)=-\int M_j(\tau)[z_j(t_0)-z_j(t_0-\tau)]d\tau`$. The bracket is strictly positive for $`\tau\gt 0`$ by the choice of $`t_0`$. If $`M_j`$ is not zero almost everywhere then $`z_j'(t_0)\lt 0`$, which is impossible at a maximum reached from the left. If $`M_j=0`$ almost everywhere then $`z_j`$ is constant just before $`t_0`$, which contradicts the choice of $`t_0`$. The bound for $`L_j`$ follows from its definition.

2. *No deep overlap.* Let $`\omega`$ be a common modulus of continuity of the $`F_j`$ on $`[-T-1,A]`$, let $`\bar M`$ bound all $`M_j^*(A)`$, fix $`r\in(0,1)`$ and put $`\bar\omega=\omega(r)+r`$. We claim that $`h_j\ge-2\bar\omega`$ on $`[-T,A]`$ for all large $`j`$. Suppose $`h_j(t_*)\lt -2\bar\omega`$. Let $`B(s)=-F_j(t_*)-2\bar\omega-\Sigma(t_*-s)`$ for $`s\le t_*`$ with $`\Sigma=\bar M/r`$. Then $`z_j(t_*)\lt B(t_*)`$, while $`B(s)\lt 0\le z_j(s)`$ for $`s\le t_*-r`$. So there is $`s_0\in(t_*-r,t_*)`$ with $`z_j\ge B`$ on $`(-\infty,s_0]`$, $`z_j(s_0)=B(s_0)`$ and $`z_j'(s_0)\le\Sigma`$. There $`F_j(s_0)+B(s_0)\le\omega(r)-2\bar\omega\le-\bar\omega`$ and $`z_j(s_0)-z_j(s_0-\tau)\le B(s_0)-B(s_0-\tau)=\Sigma\tau`$. Therefore $`\zeta\Sigma\ge f_{\lambda_j}(-\bar\omega)-\Sigma\chi_1^j`$. This fails for large $`j`$ because $`f_{\lambda_j}(-\bar\omega)\to\infty`$.

*Lower bound for $`z_j`$.* Put $`\eta=2\bar\omega+\omega(r)`$. Let $`t\in[-T,A]`$ and $`M_j^*(t)\gt \eta`$. Choose $`s_*\in[-T,t]`$ with $`-F_j(s_*)=M_j^*(t)`$. For $`0\le\tau\le r`$, $`z_j(s_*-\tau)\ge-F_j(s_*-\tau)-2\bar\omega\ge M_j^*(t)-\eta`$. By (6.1), $`L_j(s_*)\ge(\zeta+\chi_1^j-e_j(r))(M_j^*(t)-\eta)`$. Since $`L_j`$ is nondecreasing and $`L_j(t)\le\zeta z_j(t)+\chi_1^jM_j^*(t)`$,

```math
\zeta z_j(t)\ge\zeta M_j^*(t)-(\zeta+\chi_1^j)\eta-e_j(r)\bar M .
```

Let $`j\to\infty`$ and then $`r\to0`$. With item 1 and $`M_j^*\to M^*`$ this proves uniform convergence of $`z_j`$. Since $`M^*`$ is continuous and $`\int_r^\infty m_j\le e_j(r)\to0`$, $`m_j*z_j\to\chi M^*`$ uniformly. $`\square`$

**Lemma 8 (convexity).** Let $`0\le P\le1`$ be continuous, $`w\gt 0`$, and let $`F`$, $`F+wP`$ and $`F-wP`$ be nonnegative on $`(-\infty,-T]`$. Then the response $`u_P`$ along $`h=F+z[F]`$ satisfies

```math
\frac{z[F]-z[F+wP]}w\ \le\ u_P\ \le\ \frac{z[F-wP]-z[F]}w .
```

*Proof.* Let $`D=(z[F-wP]-z[F])/w`$. Then $`F-wP+z[F-wP]=h+w(D-P)`$. Since $`f`$ is convex and $`-k(h)`$ is a subgradient at $`h`$, $`f(h+w(D-P))-f(h)\ge-k(h)w(D-P)`$. So $`\zeta D'\ge-\int M_R(\tau)[D(t)-D(t-\tau)]d\tau-k(h)(D-P)`$. Subtract (3.3) and apply Lemma 5 to $`D-u_P`$. For the left inequality let $`D_-=(z[F]-z[F+wP])/w`$. Then $`F+wP+z[F+wP]=h+w(P-D_-)`$ and $`f(h)-f(h+w(P-D_-))\le k(h)w(P-D_-)`$. So $`D_-`$ satisfies (3.3) with $`\le`$, and Lemma 5 applies to $`u_P-D_-`$. $`\square`$

**Relation to known mathematics.** The limit $`F\mapsto F+M^*`$ in Lemma 7 is the one-dimensional Skorokhod reflection map. Its directional derivatives are known. Mandelbaum and Massey (Math. Oper. Res. 20, 33, 1995) found them first, and Lipshutz and Ramanan review them in arXiv:1602.01860, Section 6, Proposition 6.1. In our notation, when $`M^*(t)\gt 0`$, the derivative of $`M^*(t)`$ under $`F\to F-\varepsilon P`$ at $`\varepsilon=0^+`$ is the maximum of $`P`$ over the times $`s\le t`$ where $`-F(s)=M^*(t)`$. So it is constant in flight and is reset at the next record. Lemmas 7 and 8 show that the response $`u_P`$ of the regularized wall with a nonlocal memory kernel follows this rule in the limit, in the form needed below. The new part of the argument is not this rule but the self-consistency in Sections 7 and 8.

## 7. The collisional noise is not frozen

From here on we argue by contradiction. Suppose the theorem fails for some $`X`$. Then for every $`j`$ there is a solution with $`\lambda_j\ge j`$, $`\chi_1^j\le X`$ and $`\int_{1/j}^\infty\tau M_j\lt 1/j`$. So $`e_j(r)\to0`$ for every $`r\gt 0`$. All objects of Section 3 carry an index $`j`$. Put $`c=\frac12v_0^2/(\zeta+X)^2`$ and $`\sigma^2=v_0^2/\zeta^2`$. By Propositions 4 and 6,

```math
S_j(\mathbb R)\le\sigma^2,\qquad S_j(\{0\})\ge2c,\qquad ct^2\le\Delta_j(t)\le\tfrac12\sigma^2t^2 .
```

Pass to a subsequence with $`\chi_1^j\to\chi`$ and $`S_j\to S`$ vaguely on $`\mathbb R`$. Mass may escape to infinite frequency. The function $`(1-\cos\omega t)/\omega^2`$ vanishes at infinity, so $`\Delta_j\to\Delta`$ pointwise with $`\Delta(t)=\int\frac{1-\cos\omega t}{\omega^2}S(d\omega)`$, and locally uniformly since $`|\Delta_j'|\le\sigma^2|t|`$. By Lemma 3, $`x_j\to x`$ in law in $`W`$, where $`x`$ has variogram $`2\Delta`$, that is, $`x(t)=\int_0^tv`$ with $`v`$ stationary of spectral measure $`S`$. By Skorokhod's theorem we assume almost sure convergence in $`W`$. Then $`F_j=u+x_j+\Delta_j\to F=u+x+\Delta`$ locally uniformly, and for almost every path and every $`b\gt 0`$ there is $`T`$ with $`F_j\ge b`$ on $`(-\infty,-T]`$ for all $`j`$ (the weighted norms of $`x_j-x`$ tend to zero, and $`\Delta_j\ge ct^2`$). So Lemma 7 applies to almost every path. Vague convergence also gives $`S(\{0\})\ge2c`$.

**Support.** The topological support of the law of $`x`$ in $`W`$ is the closure of its Cameron-Martin space. That space contains $`p(t)=E[x(t)\xi]`$ for each $`\xi`$ in the closed linear span of $`v`$. By the spectral isometry it contains $`p(t)=t`$ (take $`\xi`$ with spectral function $`1_{\{0\}}/S(\{0\})`$), and for each bounded symmetric Borel set $`B`$ with $`S(B)\gt 0`$ and $`0\notin B`$ it contains $`\psi_B(t)=\frac1{S(B)}\int_B\frac{\sin\omega t}\omega S(d\omega)`$.

**Proposition 9.** $`S`$ is not a multiple of $`\delta_0`$.

*Proof.* Suppose $`S=s\delta_0`$. For $`T\ge0`$ let $`\theta_T(\tau)=(1-|\tau-T|)^+`$ and $`A_j(T)=\int\theta_T(\tau)M_C^j(\tau)d\tau`$. By (3.1),

```math
A_j(T)+v_0^2=\int\hat\theta_T(\omega)|\zeta+\hat m_j(\omega)|^2S_j(d\omega),\qquad\hat\theta_T(\omega)=e^{i\omega T}\Big(\frac{\sin(\omega/2)}{\omega/2}\Big)^2 .
```

By (6.1), $`|\hat m_j(\omega)-\chi_1^j|\le\int m_j|e^{-i\omega\tau}-1|d\tau\le|\omega|r\chi_1^j+2e_j(r)`$. So $`\hat m_j\to\chi`$ locally uniformly. Since $`\hat\theta_T`$ vanishes at infinity and $`|\zeta+\hat m_j|\le\zeta+X`$, the integrand converges uniformly to $`\hat\theta_T(\omega)(\zeta+\chi)^2`$, which also vanishes at infinity. Hence $`A_j(T)\to A:=(\zeta+\chi)^2s-v_0^2`$ for every $`T\ge0`$, with the same $`A`$.

*$`A\gt 0`$.* By Proposition 4 and (3.5), $`A_j(0)=\rho\int(L_j(1)-L_j(0))^2d\mu_j`$. By Lemma 7 and Fatou's lemma, $`A\ge\rho(\zeta+\chi)^2\int(M^*(1)-M^*(0))^2d\mu`$, where $`\mu`$ is the law of $`F`$. By the support property, for large $`a`$ and small $`\varepsilon\le c`$ the event $`\|x+at\|_W\lt \varepsilon`$ has positive probability. Let $`u\in(-1,0)`$. On this event, for $`t\le0`$, $`F(t)\ge u+a|t|-\varepsilon(1+t^2)+ct^2\ge-1-\varepsilon`$, so $`M^*(0)\le1+\varepsilon`$. Also $`F(1)\le-a+2\varepsilon+\sigma^2/2`$. For large $`a`$, $`M^*(1)\gt M^*(0)`$. So $`A\gt 0`$.

*$`A\le0`$.* We have $`A_j(T)=\rho\int[L_j(1)-L_j(0)][L_j(T+1)-L_j(T)]d\mu_j`$. By Lemma 7.1 each bracket is at most $`(\zeta+X)M_j^*(T+1)\le C(|u|+1+N_j^4)`$, since $`F_j^-\le|u|+\sup_t(N_j(1+|t|^{3/2})-ct^2)^+`$. The product vanishes unless $`F_j`$ is negative somewhere in $`[0,1]`$ and somewhere in $`[T,T+1]`$. The first needs $`u\le Y_j:=\sup_{[0,1]}|x_j|`$. The second needs $`|u|+N_j(1+(T+1)^{3/2})\ge cT^2`$. Call the second event $`Q_T`$. By the Cauchy-Schwarz inequality,

```math
A_j(T)\le C\Big(\int e^uE\big[1_{u\le Y_j}(|u|+1+N_j^4)^4\big]du\Big)^{1/2}\Big(\int e^uE[1_{u\le Y_j}1_{Q_T}]du\Big)^{1/2}.
```

By Lemma 3 the first factor is bounded and the second tends to zero as $`T\to\infty`$, both uniformly in $`j`$. So $`A\le0`$. This is a contradiction. $`\square`$

## 8. Second hits and the contradiction

By Proposition 9 there is $`\omega_0\gt 0`$ in the support of $`S`$. Let $`\eta=1/1440`$ and let $`B`$ be the set of $`\omega`$ with $`(1-\eta)\omega_0\le|\omega|\le(1+\eta)\omega_0`$, so $`S(B)\gt 0`$. Since $`|\partial_\omega\frac{\sin\omega t}\omega|=|\int_0^ts\sin(\omega s)ds|\le t^2/2`$,

```math
|\omega_0\psi_B(s/\omega_0)-\sin s|\le\eta s^2/2\le0.05\ \text{ for }|s|\le12,\qquad|\omega_0\psi_B|\le2 .
```

**The test path.** Measure time by $`s=\omega_0t`$ and put $`q(s)=-\frac s2+\sin s`$. For $`a\gt 0`$ the function $`p_a(t)=\frac{a}{\omega_0}\left(-\frac{\omega_0t}2+\omega_0\psi_B(t)\right)`$ is in the Cameron-Martin space. Let $`U_a`$ be the set of $`(u,x)`$ with $`|u-2a/\omega_0|\lt 1`$ and $`\|x-p_a\|_W\lt \varepsilon`$, where $`\varepsilon=\min(c,1)`$. It has positive $`e^udu\otimes P`$ measure for every $`a`$. For $`(u,x)\in U_a`$ put $`\tilde F(s)=\frac{\omega_0}aF(s/\omega_0)`$. If $`a`$ is large then

```math
|\tilde F(s)-(q(s)+2)|\le0.06\ \ (|s|\le12),\qquad F\gt 0\ \ (s\le-12).\tag{8.1}
```

The first bound holds because $`|F-u-p_a|\le\varepsilon(1+t^2)+\sigma^2t^2/2`$ is bounded on the window, independently of $`a`$. For $`s\le-12`$, $`F\ge\frac{2a}{\omega_0}-1+\frac a{\omega_0}(6-2)-\varepsilon(1+t^2)+ct^2\gt 0`$.

**Numbers.** The following bounds on $`q`$ are checked with exact rational intervals in `verify.py` (claim 1). Put $`s_1=5\pi/3`$, $`r_0=1/20`$ and $`w=1/10`$.

- (i) $`q+2\gt 0.06`$ on $`[-12,\pi/3]`$.
- (ii) $`q(s_1)+2+0.06+w\lt 0`$.
- (iii) $`q(s)-q(s_1)\gt 0.12+w`$ on $`[2\pi-r_0,\frac52\pi]`$.
- (iv) $`q(s)\lt \min_{[-12,2.6\pi]}q-0.12-w`$ on $`[\frac{11}3\pi-r_0,\frac{11}3\pi]`$.

So $`\tilde F`$ is positive up to $`\pi/3`$, then reaches a negative minimum before $`2\pi-r_0`$, then stays above this minimum by more than $`w`$ on $`[2\pi-r_0,\frac52\pi]`$, and then falls far below it.

Let $`P(s)=1`$ for $`s\le2\pi`$, $`P(s)=0`$ for $`s\ge2.2\pi`$, linear in between. Let $`I`$ be the time interval $`[\frac52\pi,\frac{11}3\pi]/\omega_0`$, $`t_3=\frac52\pi/\omega_0`$, $`t_4=\frac{11}3\pi/\omega_0`$, $`w_a=wa/\omega_0`$ and $`d=0.3\pi/\omega_0`$.

**Claim.** For almost every $`(u,x)\in U_a`$, $`\liminf_j\int_Ik(h_j)u_P^jdt\ge\zeta+\chi`$.

*Proof.* Lemma 7 applies to $`F_j`$, $`F_j+w_aP`$ and $`F_j-w_aP`$, whose limits are $`F`$, $`F+w_aP`$ and $`F-w_aP`$. All are positive on a common half line $`(-\infty,-T]`$. Let $`F_{\min}=\min_{s\le2\pi}F\lt 0`$, attained at a point $`\le2\pi-r_0`$ by (i) to (iii).

*Flight.* On $`[2\pi-r_0,\frac52\pi]`$ we have $`F\gt F_{\min}+w_a`$ by (iii). So $`M^*=-F_{\min}`$ there, and $`h_j\to F-F_{\min}\ge w_a\gt 0`$ uniformly. Hence $`k(h_j)=0`$ on this set for large $`j`$. For the path $`F+w_aP`$ the running minimum there is $`F_{\min}+w_a`$, which is negative by (ii). Indeed $`P=1`$ up to $`2\pi`$, and afterwards $`F+w_aP\ge F\gt F_{\min}+w_a`$. So the left bound of Lemma 8 tends to 1 uniformly on $`[2\pi-r_0,\frac52\pi]`$. Since $`u_P^j\le1`$, $`u_P^j\to1`$ uniformly there. By (6.1) with $`r=r_0/\omega_0`$, $`\liminf_jJ_j(t_3)\ge\lim_j(\zeta+\chi_1^j-e_j(r))=\zeta+\chi`$.

*End of the second contact.* Let $`s\in[\frac{11}3\pi-r_0,\frac{11}3\pi]`$. By (iv) and (8.1), $`F(s)\lt F(s')-w_a`$ for every $`s'\le2.6\pi`$ in the window, and $`F(s)\lt -w_a`$ by (ii) and (iv), which covers $`s'\le-12`$, where $`F\gt 0`$. So the running minimum of $`F`$ up to $`s`$ is attained after $`2.2\pi`$, where $`P=0`$. The running minimum of $`F-w_aP`$ is the same number, because $`F-w_aP\ge F-w_a`$ exceeds $`F(s)`$ for $`s'\le2.2\pi`$. So the right bound of Lemma 8 tends to 0 uniformly on this set, and $`u_P^j\to0`$ uniformly there. By (6.1), $`J_j(t_4)\le(\zeta+\chi_1^j)o(1)+e_j(r)\to0`$.

On $`I`$ we have $`P=0`$, so $`J_j'=-k(h_j)u_P^j`$ by (3.5), and $`\int_Ik(h_j)u_P^jdt=J_j(t_3)-J_j(t_4)`$. $`\square`$

**Conclusion.** By Fatou's lemma and the claim,

```math
\liminf_j\ \rho\int d\mu_j\int_Ik(h_j)u_P^jdt\ \ge\ \rho(\zeta+\chi)\,(e^udu\otimes P)(U_a)\gt 0 .
```

By (3.4) the left side is $`\int_Idt\int_0^\infty M_j(\tau)P(t-\tau)d\tau`$. For $`t\in I`$, $`P(t-\tau)=0`$ when $`\tau\lt d`$. So it is at most $`|I|\int_d^\infty M_j\le|I|e_j(d)/d\to0`$. This contradiction proves the theorem. $`\blacksquare`$

## 9. Range of validity

- **Density.** Every $`\hat\varphi\gt 0`$ where the hypotheses hold is covered. The constants $`r,c`$ depend on $`\hat\varphi`$ and are not computed. There is no conflict with the first order in density, where $`\chi_n`$ vanishes for $`n\ge2`$: the surviving part is of higher order. Without collisional noise the force on a pair increases in time and there is only one collision.
- **Order of limits.** First $`t\to\infty`$, then $`\lambda\to\infty`$, as in the question.
- **Existence.** The existence of a solution with (R) is assumed, as in the question. We do not prove it at any density.
- **Bounded friction correction.** This is an assumption of the theorem and not part of the wording of the question. If $`\chi_1^\lambda\to\infty`$ along some sequence $`\lambda\to\infty`$, Proposition 6 gives a stationary velocity variance $`v_0^2/(\zeta(\zeta+\chi_1^\lambda))\to0`$. The free motion then stops in the hard-wall limit, which is arrest. The behaviour of $`\chi_n`$ for $`n\ge2`$ in that case is open.
- **$`n=1`$ and $`1\lt n\lt 2`$.** The theorem gives a positive lower bound for every real $`n\gt 1`$. For $`n=1`$ it says that part of the friction correction is not instantaneous.
- **Sticky spheres.** For $`w_0\gt 0`$ the potential has $`V''\lt 0`$ in the well. Then Lemma 1 and Lemma 8 fail in this form, and the sticky case is not treated here.
- **Level of rigor.** The starting point is the DMFT system (23) to (30). Its derivation from the $`d`$-dimensional particle system is not part of this proof.
