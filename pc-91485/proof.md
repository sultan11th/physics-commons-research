# The first correction to the fastest exact transfer time converges

## 0. Statement

**Setting.** The chain has sites $`0,\ldots,n`$. The controls $`u_j(t)`$, $`0\le j\lt n`$, are real, measurable, and $`|u_j(t)|\le 1`$. The amplitudes solve

```math
\dot x_j=u_{j-1}x_{j-1}-u_jx_{j+1},\qquad x(0)=e_0,\qquad x(T)=\pm e_n .\tag{0.1}
```

$`T_n`$ is the infimum of the possible $`T`$, and $`c_n=(T_n-n/2)/n^{1/3}`$.

**Notation.** For a positive $`C^2`$ function $`f`$ of $`y\in\mathbb R`$ put

```math
M(f)=\frac{f''}{3}-\frac{(f')^2}{4f}.
```

For $`\lambda\gt 0`$ let $`k_\lambda(y)=\frac\lambda2\operatorname{sech}^2(\lambda y)`$. This is a probability density.

**The limit class.** For $`L\ge0`$ let $`\mathcal A_L`$ be the set of families $`(\mu_s)_{0\le s\le1/2}`$ of probability measures on $`\mathbb R`$, Borel in $`s`$, such that

* (A1) $`\mu_0`$ is supported in $`(-\infty,0]`$ and $`\mu_{1/2}`$ is supported in $`[-L,\infty)`$,
* (A2) for every $`\lambda\gt 0`$, with $`\rho_\lambda(s,\cdot)=\mu_s*k_\lambda`$ and $`G_\lambda(s,y)=\int_y^\infty\rho_\lambda(s,z)\,dz`$, one has for all $`y`$ and all $`s'\lt s''`$

```math
G_\lambda(s'',y)-G_\lambda(s',y)\le\int_{s'}^{s''}M(\rho_\lambda(s,\cdot))(y)\,ds .\tag{0.2}
```

In words, mass has to get from the left of $`0`$ to the right of $`-L`$, and the current to the right is at most $`M`$. Put $`L^*=\inf\{L\ge0:\mathcal A_L\neq\emptyset\}`$.

*Remark on (A2).* The smoothing only gives a meaning to the inequality $`\partial_sG\le M(\rho)`$ for measures. If $`\mu_s`$ has a smooth positive density $`\rho`$ with bounded derivatives and integrable $`M(\rho)`$ which satisfies $`\partial_sG\le M(\rho)`$ pointwise, then (A2) holds, because $`M`$ is concave and homogeneous of degree one, so $`M(\rho)*k_\lambda\le M(\rho*k_\lambda)`$ by Jensen's inequality. We do not evaluate $`L^*`$.

**Theorem 1.** The limit $`\lim_{n\to\infty}c_n`$ exists. It is finite and positive, it equals $`L^*/2`$, and the infimum $`L^*`$ is attained.

**Theorem 2.** (a) The limit is the same if the controls are restricted to $`0\le u_j\le1`$. (b) Let $`T_n^\varepsilon`$ be the infimum of the times at which $`|x_n(T)|^2\ge1-\varepsilon`$ can be reached. Then

```math
\lim_{\varepsilon\to0}\liminf_{n\to\infty}\frac{T^\varepsilon_n-n/2}{n^{1/3}}=\lim_{\varepsilon\to0}\limsup_{n\to\infty}\frac{T^\varepsilon_n-n/2}{n^{1/3}}=\lim_{n\to\infty}c_n .
```

Zhang and Cui proved $`31/100\le\liminf c_n\le\limsup c_n\lt C_0=\frac34(4\pi^2/3)^{1/3}`$. With Theorem 1 this gives $`31/100\le\lim c_n\lt C_0`$. Neither theorem uses their bounds. Positivity of the limit, which Theorem 2(b) needs, is proved in Lemma 8'.

**Plan.** Section 1 collects facts on the lattice. Section 2 proves $`L^*\le2\liminf c_n`$ by compactness. Sections 3 to 7 prove $`\limsup c_n\le L/2`$ for every $`L`$ with $`\mathcal A_L\ne\emptyset`$. The difficulty there is that a smoothed limit path has tails at all distances, while an exact transfer has to start from a compactly supported state. The solution has three parts. First, shifting mass to the left in the moving frame costs nothing (Lemma 4). Second, the first and the last short piece of the limit path are thrown away and replaced by an explicit self-similar spreading packet. Third, in the middle the tails are cut at a front that moves with the group speed of the tail, on top of a second, exponentially small, self-similar packet.

**Constants.** $`C,c\gt 0`$ are universal constants that may change from line to line. $`C_\lambda`$ may depend on $`\lambda`$ and on parameters fixed before $`\lambda`$.

---

## 1. Facts on the lattice

A *path* on an interval of times is a family $`p(t)=(p_j(t))_{j\in\mathbb Z}`$ of probability vectors with $`p_j=0`$ outside a finite set of sites that does not depend on $`t`$, absolutely continuous in $`t`$, and measurable currents $`F_j(t)`$ with

```math
\dot p_j=F_{j-1}-F_j,\qquad |F_j|\le2\sqrt{p_jp_{j+1}}\qquad\text{for almost every }t .\tag{1.1}
```

A path is called *positive* if $`F_j\ge0`$ for all $`j`$. We also use nonnegative vectors of total mass different from one.

**Lemma 1 (controls and currents).** Let $`n\ge1`$. If a path on $`[0,T]`$ has $`p(0)`$ supported in $`\{j\le0\}`$ and $`p(T)`$ supported in $`\{j\ge n\}`$, then $`T_n\le T`$. If the path is positive, controls in $`[0,1]`$ suffice. Conversely every solution of (0.1) gives a path with $`p_j=x_j^2`$, $`F_j=2u_jx_jx_{j+1}`$, $`p(0)=e_0`$, $`p(T)=e_n`$.

*Proof.* The converse is a direct computation. For the first part collect the tails (the idea is in Haselgrove, where the added sites are called phantom spins, and in this form in Zhang and Cui, Section 5): $`\hat p_0=\sum_{j\le0}p_j`$, $`\hat p_j=p_j`$ for $`0\lt j\lt n`$, $`\hat p_n=\sum_{j\ge n}p_j`$, with the same $`F_0,\ldots,F_{n-1}`$ and all other currents zero. The equations hold, and the bounds hold because $`\hat p_j\ge p_j`$. Now $`\hat p(0)=e_0`$ and $`\hat p(T)=e_n`$. Put $`x_j=\sqrt{\hat p_j}`$ and $`u_j=F_j/(2x_jx_{j+1})`$, with $`u_j=0`$ where the denominator vanishes. Then $`|u_j|\le1`$. For $`\epsilon\gt 0`$ the function $`\sqrt{\hat p_j+\epsilon}`$ has derivative at most $`(|F_{j-1}|+|F_j|)/(2\sqrt{\hat p_j+\epsilon})\le x_{j-1}+x_{j+1}\le2`$ in absolute value. Letting $`\epsilon\to0`$, $`x_j`$ is Lipschitz. Where $`x_j\gt 0`$ the equation (0.1) follows from division by $`2x_j`$. On the set $`\{x_j=0\}`$ the derivative of $`x_j`$ is zero almost everywhere, and the right side of (0.1) is zero because $`u_{j-1}=u_j=0`$ there. $`\square`$

**Lemma 2 (operations).** (a) Sums with nonnegative coefficients of families satisfying (1.1) satisfy (1.1). (b) Translations by integers preserve (1.1). (c) If $`(p,F)`$ is a path on $`[0,T]`$, then $`p^\sharp_j(t)=p_{-j}(T-t)`$, $`F^\sharp_j(t)=F_{-j-1}(T-t)`$ is a path. (d) Paths can be concatenated if the states agree. (e) A state can rest, with $`F=0`$. All five operations preserve positivity.

*Proof.* (a) By the Cauchy-Schwarz inequality $`\sum_ia_i\sqrt{p^i_jp^i_{j+1}}\le\sqrt{\sum_i a_ip^i_j}\sqrt{\sum_i a_ip^i_{j+1}}`$. (c) $`\dot p^\sharp_j=-(F_{-j-1}-F_{-j})=F_{-j}-F_{-j-1}=F^\sharp_{j-1}-F^\sharp_j`$. The rest is clear. $`\square`$

If $`n\le n'`$, then $`T_n\le T_{n'}`$: apply Lemma 1 with $`n`$ to the path of a transfer to $`n'`$.

**Lemma 3 (point transfers).** With $`C_1=11`$, for every integer $`N\ge0`$ there is a positive path from $`e_0`$ to $`e_N`$ of duration $`\tau_N:=N/2+C_1(N^{1/3}+1)`$.

*Proof.* This is the strip protocol of Zhang and Cui, Section 4. We include the argument. For $`N=0`$ rest. Let $`N\ge1`$, $`\ell=\lceil N^{1/3}\rceil+2\ge3`$, $`\theta=\pi/\ell`$, $`v=\sin(2\theta)/\theta`$ and $`b_j(t)=\sin^2(\theta(j-vt))`$. Since $`\sin^2(x-\theta)-\sin^2(x+\theta)=-\sin(2x)\sin(2\theta)`$, we have $`\dot b_j=b_{j-1}-b_{j+1}`$. Let $`p_j=\frac{8}{3\ell}b_j^2`$ for the sites with $`0\lt j-vt\lt \ell`$ and $`p_j=0`$ otherwise. The sum of $`\sin^4`$ over one period is $`3\ell/8`$, hence $`\sum p_j=1`$. At times when $`vt`$ is not an integer there are $`\ell`$ occupied sites $`a,\ldots,a+\ell-1`$, and $`b_{a-1}=b_{a+\ell-1}`$ by periodicity. Put $`F_j=\frac{16}{3\ell}(b_jb_{j+1}-b_ab_{a+\ell-1})`$ for $`a\le j\le a+\ell-2`$ and $`F_j=0`$ otherwise. Then $`\dot p_j=F_{j-1}-F_j`$, and $`F_j\le2\sqrt{p_jp_{j+1}}`$. For $`F_j\ge0`$ write $`z=j-vt`$, $`z_a=a-vt\in(0,1)`$, so that $`z\in[z_a,z_a+\ell-2]`$. We have

```math
2\sin(\theta z)\sin(\theta(z+1))=\cos\theta-\cos(\theta(2z+1)),\qquad 2\sin(\theta z_a)\sin(\theta(1-z_a))=\cos(\theta(2z_a-1))-\cos\theta .
```

The first expression is smallest at an end of the interval, where $`\cos(\theta(2z+1))`$ equals $`\cos(\theta(1+2z_a))`$ or $`\cos(\theta(3-2z_a))`$. The first expression is at least the second, because $`\cos(\theta(2z_a+1))+\cos(\theta(2z_a-1))=2\cos\theta\cos(2\theta z_a)\le2\cos\theta`$ and $`\cos(\theta(3-2z_a))+\cos(\theta(1-2z_a))=2\cos\theta\cos(2\theta(1-z_a))\le2\cos\theta`$. Squaring gives $`b_jb_{j+1}\ge b_ab_{a+\ell-1}`$.

Start when the strip lies in $`\{j\le0\}`$ with right end $`0`$ and stop when its left end is $`N`$. The duration is $`(N+\ell)/v`$. All Taylor coefficients of $`x/\sin x`$ are nonnegative, so $`(x/\sin x-1)/x^2`$ increases on $`(0,\pi)`$. At $`x=2\pi/3`$ this gives $`1/v\le\frac12(1+2\theta^2)`$ for $`\theta\le\pi/3`$. Hence the duration is at most $`\frac N2+\frac12\big(\ell+2\pi^2(N+\ell)/\ell^2\big)`$. With $`\ell\le N^{1/3}+3`$ and $`(N+\ell)/\ell^2\le N^{1/3}+1/3`$ this is at most $`N/2+11(N^{1/3}+1)`$. Collect the tails at $`0`$ and $`N`$ as in Lemma 1, and rest for the remaining time. $`\square`$

*Remark.* The constant $`C_1=11`$ is not optimized, and the bound is not meant to be sharp. Only the form $`N/2+O(N^{1/3}+1)`$ is used, because the exchanges in Section 7 have $`N\le2\tau W^3+1`$ with $`\tau\to0`$.

For probability vectors $`p,q`$ on $`\mathbb Z`$ write $`q\preceq p`$ if $`\sum_{i\ge k}q_i\le\sum_{i\ge k}p_i`$ for all $`k`$.

**Lemma 4 (moving left is free).** Let $`p,q`$ have finite supports in an interval of length at most $`N`$, and let $`q\preceq p`$. Then there is a positive path of duration $`\tau_N`$ from $`p`$ to $`q(\cdot-N)`$.

*Proof.* The monotone coupling gives weights $`\pi(i,i')\ge0`$ with marginals $`p`$ and $`q`$ and $`\pi(i,i')=0`$ unless $`i'\le i`$. For each such pair $`0\le i'+N-i\le N`$. Lemma 3 and resting give a positive path from $`e_i`$ to $`e_{i'+N}`$ of duration $`\tau_N`$, since $`\tau_N`$ increases with $`N`$. Take the mixture of these paths with weights $`\pi`$ (Lemma 2(a)). $`\square`$

In a frame moving with speed $`2`$ the state $`q`$ is delayed by $`2\tau_N-N=2C_1(N^{1/3}+1)`$ only.

---

## 2. Compactness: $`L^*\le2\liminf c_n`$

**Elementary facts on $`k_\lambda`$.** All derivatives of $`\operatorname{sech}^2`$ are polynomials in $`\tanh`$ times $`\operatorname{sech}^2`$. Hence $`|k_\lambda^{(i)}|\le C\lambda^ik_\lambda`$ for $`i\le6`$ and $`|(\ln k_\lambda)'|\le2\lambda`$, so $`k_\lambda(y+v)\le e^{2\lambda|v|}k_\lambda(y)`$ for all $`v`$. The factor is at most a universal constant for $`|v|\le2/\lambda`$, and at most $`C_\lambda=e^{2\lambda}`$ for $`|v|\le1`$. If $`\rho=\mu*k_\lambda`$ with a probability measure $`\mu`$, then

```math
|\partial_y^i\rho|\le C\lambda^i\rho\ (i\le6),\qquad \rho(y+v)\le C\rho(y)\ (|v|\le2/\lambda),\qquad |M(\rho)|\le C\lambda^2\rho,\qquad\rho\le C\lambda G,\quad \rho\le C\lambda(1-G),\tag{2.1}
```

where $`G(y)=\int_y^\infty\rho`$. The last two follow from $`\rho(y)\le C\lambda\int_y^{y+1/\lambda}\rho`$ and its mirror image. For $`|\mu|\lt 2\lambda`$,

```math
\int e^{\mu y}k_\lambda(y)\,dy=\frac{\pi\mu/(2\lambda)}{\sin(\pi\mu/(2\lambda))},\quad\text{which is at most }\pi/2\text{ for }|\mu|\le\lambda .\tag{2.2}
```

The Fourier transform of $`k_\lambda`$, $`\frac{\pi\xi}{2\lambda}/\sinh\frac{\pi\xi}{2\lambda}`$, has no zero.

**Lemma 5 (one step of coarse graining).** Let $`(p,F)`$ be a path on $`[0,T]`$, let $`\eta\in(0,1]`$, $`z_j(t)=\eta(j-2t)`$, $`s=\eta^3t`$, and

```math
\rho(s,y)=\sum_jp_j(t)k_\lambda(y-z_j(t)),\qquad G(s,y)=\int_y^\infty\rho(s,z)\,dz .
```

Then for almost every $`s`$ and all $`y`$, $`\partial_sG\le M(\rho)+C_\lambda\eta^2\rho`$.

*Proof.* Let $`K(y)=\int_y^\infty k_\lambda`$, so $`G=\sum_jp_jK(y-z_j)`$. Since $`\dot z_j=-2\eta`$,

```math
\eta^3\partial_sG=\sum_jF_j\kappa_j-2\eta\rho,\qquad \kappa_j=K(y-z_{j+1})-K(y-z_j)=\int_0^\eta k_\lambda(y-z_j-r)\,dr\gt 0 .
```

Write $`k_j=k_\lambda(y-z_j-\eta/2)`$ and $`k_j''=k_\lambda''(y-z_j-\eta/2)`$. All shifts below are at most $`\eta\le1`$. So every Taylor remainder is bounded with $`k_\lambda(y+v)\le e^{2\lambda}k_\lambda(y)`$, also when $`\eta\gt 2/\lambda`$, and this factor goes into $`C_\lambda`$. Taylor expansion at the midpoint gives $`\kappa_j=\eta k_j+\frac{\eta^3}{24}k_j''+O_\lambda(\eta^5)k_j`$. Put $`\Delta_j=\sqrt{p_{j+1}}-\sqrt{p_j}`$ and $`\rho_\pm=\rho(y\pm\eta/2)`$. Then $`\rho_-=\sum_jp_jk_j`$ and $`\rho_+=\sum_jp_{j+1}k_j`$, and the same holds with $`k''`$ and $`\rho''`$. Using $`F_j\le2\sqrt{p_jp_{j+1}}=p_j+p_{j+1}-\Delta_j^2`$,

```math
\sum_jF_j\kappa_j\le\eta(\rho_++\rho_-)+\frac{\eta^3}{24}(\rho''_++\rho''_-)+C_\lambda\eta^5\rho-(1-C_\lambda\eta^2)\,\eta D,\qquad D=\sum_j\Delta_j^2k_j .
```

By Cauchy-Schwarz, $`(\rho_+-\rho_-)^2=\big(\sum_j\Delta_j(\sqrt{p_{j+1}}+\sqrt{p_j})k_j\big)^2\le D\cdot2(\rho_++\rho_-)`$. Taylor expansion gives

```math
\rho_++\rho_-=2\rho+\tfrac{\eta^2}4\rho''+O_\lambda(\eta^4)\rho,\qquad D\ge\frac{(\rho_+-\rho_-)^2}{2(\rho_++\rho_-)}\ge\eta^2\frac{(\rho')^2}{4\rho}-C_\lambda\eta^4\rho .
```

Also $`D\le2(\rho_++\rho_-)\le C_\lambda\rho`$. If $`1-C_\lambda\eta^2\geq 0`$ we insert the lower bound for $`D`$ and get

```math
\eta^3\partial_sG\le\eta^3\Big(\tfrac14+\tfrac1{12}\Big)\rho''-\eta^3\frac{(\rho')^2}{4\rho}+C_\lambda\eta^5\rho=\eta^3M(\rho)+C_\lambda\eta^5\rho .
```

If $`1-C_\lambda\eta^2\lt 0`$, then $`\eta`$ is bounded below by a constant depending on $`\lambda`$, and the claim follows with a larger $`C_\lambda`$ from $`\sum_jF_j\kappa_j\le C_\lambda\rho`$. $`\square`$

**Lemma 6 (compactness).** Let $`n_i\to\infty`$, $`\varepsilon_i\in[0,1)`$, $`\varepsilon_i\to0`$. Let $`(p^i,F^i)`$ be paths on $`[0,T_i]`$ with $`p^i(0)=e_0`$ and $`\sum_{j\ge n_i}p^i_j(T_i)\ge1-\varepsilon_i`$, where $`T_i=n_i/2+\gamma_in_i^{1/3}`$, $`\gamma_i\ge0`$ and $`\gamma_i\to\gamma\lt \infty`$. Then $`\mathcal A_{2\gamma}\ne\emptyset`$.

*Proof.* Take $`\eta_i=n_i^{-1/3}`$ in Lemma 5, so that $`s`$ runs through $`[0,S_i]`$ with $`S_i=T_i/n_i\ge1/2`$ and $`S_i\to1/2`$. At $`s=0`$ the coarse measure $`\mu^i_s=\sum_jp^i_j\delta_{z_j}`$ is $`\delta_0`$. At $`s=S_i`$ it has mass at least $`1-\varepsilon_i`$ in $`[-2\gamma_i,\infty)`$, because $`z_{n_i}(T_i)=-2\gamma_i`$. Write $`\rho^i_\lambda,G^i_\lambda`$ for the functions of Lemma 5.

*Tightness.* By Lemma 5 and (2.1), $`\partial_sG^i_\lambda\le C_\lambda\rho^i_\lambda\le C_\lambda G^i_\lambda`$ and $`-\partial_s(1-G^i_\lambda)=\partial_sG^i_\lambda\le C_\lambda(1-G^i_\lambda)`$. By Gronwall's inequality, for $`s\le S_i`$,

```math
G^i_\lambda(s,y)\le e^{C_\lambda s}G^i_\lambda(0,y),\qquad 1-G^i_\lambda(s,y)\le e^{C_\lambda(S_i-s)}\big(1-G^i_\lambda(S_i,y)\big).\tag{2.3}
```

The first right side tends to $`0`$ as $`y\to\infty`$, uniformly in $`i`$ and $`s`$. In the second one, $`1-G^i_\lambda(S_i,y)\le\varepsilon_i+\int_{-\infty}^{y+2\gamma_i}k_\lambda`$. So for every $`s`$ the sequence $`\mu^i_s`$, $`i\to\infty`$, is tight (use $`\lambda=1`$).

*Convergence.* For $`\lambda=1`$ the functions $`s\mapsto G^i_1(s,y)-Cs`$ are nonincreasing and bounded on $`[0,1/2]`$. By Helly's theorem and a diagonal argument there is a subsequence such that $`G^i_1(s,y)`$ converges for all $`s\in[0,1/2]`$ and all rational $`y`$. For fixed $`s`$, any two weak limit points $`\mu,\mu'`$ of $`\mu^i_s`$ satisfy $`\mu*k_1=\mu'*k_1`$, hence $`\mu=\mu'`$ because the Fourier transform of $`k_1`$ has no zero. So $`\mu^i_s`$ converges weakly to a probability measure $`\mu_s`$ for every $`s\in[0,1/2]`$, along one subsequence. Limits of Borel families are Borel.

*The limit is in the class.* For every $`\lambda`$, weak convergence gives $`\partial_y^k\rho^i_\lambda(s,y)\to\partial^k_y\rho_\lambda(s,y)`$ and $`G^i_\lambda(s,y)\to G_\lambda(s,y)`$ for all $`s,y`$, with $`\rho_\lambda\gt 0`$. Integrate Lemma 5 from $`s'`$ to $`s''`$. Since $`|M(\rho^i_\lambda)|\le C_\lambda`$, dominated convergence yields (0.2). Clearly $`\mu_0=\delta_0`$. By (2.3) with $`s=1/2`$ and $`S_i\to1/2`$, $`1-G_\lambda(1/2,y)\le\int_{-\infty}^{y+2\gamma}k_\lambda`$ for all $`y`$ and $`\lambda`$. For $`\lambda\to\infty`$ this gives $`\mu_{1/2}((-\infty,y))=0`$ for $`y\lt -2\gamma`$. $`\square`$

**Corollary 7.** $`\liminf c_n`$ is finite and $`\mathcal A_{2\liminf c_n}\ne\emptyset`$. In particular $`L^*\le2\liminf c_n\lt \infty`$.

*Proof.* By Lemmas 1 and 3, $`c_n\le C`$. By (1.1), $`\frac{d}{dt}\sum jp_j=\sum F_j\le\sum(p_j+p_{j+1})=2`$, so $`T_n\ge n/2`$ and $`c_n\ge0`$. Choose $`n_i`$ with $`c_{n_i}\to\liminf c_n`$ and paths with $`T_i\le T_{n_i}+1`$. Apply Lemma 6 with $`\varepsilon_i=0`$. $`\square`$

**Lemma 8 (tails of the class).** Let $`(\mu_s)\in\mathcal A_L`$. For all $`\mu\gt 0`$ and $`s\in[0,1/2]`$

```math
\int e^{\mu y}\,d\mu_s\le e^{\mu^3s/12},\qquad\int e^{-\mu(y+L)}\,d\mu_s\le e^{\mu^3(1/2-s)/12} .
```

*Proof.* Take $`\lambda\gt \mu`$ and write $`\rho=\rho_\lambda`$, $`G=G_\lambda`$. By (0.2) and (2.1), $`G(s,y)\le G(0,y)+C_\lambda\int_0^sG(r,y)dr`$, so $`G(s,y)\le e^{C_\lambda s}G(0,y)`$. Since $`\mu_0`$ lives on $`(-\infty,0]`$ and $`\mu\lt 2\lambda`$, $`E(s)=\int e^{\mu y}\rho(s,y)dy=\mu\int e^{\mu y}G(s,y)dy`$ is finite and bounded in $`s`$. Multiply (0.2) for $`s'=0`$ by $`\mu e^{\mu y}`$ and integrate. Two integrations by parts give $`\int e^{\mu y}\rho''=\mu^2\int e^{\mu y}\rho`$. Cauchy-Schwarz gives $`\mu^2\big(\int e^{\mu y}\rho\big)^2=\big(\int e^{\mu y}\rho'\big)^2\le\int e^{\mu y}\frac{(\rho')^2}{\rho}\int e^{\mu y}\rho`$. So $`\int e^{\mu y}M(\rho)\,dy\le(\frac{\mu^2}3-\frac{\mu^2}4)\int e^{\mu y}\rho\,dy`$ and

```math
E(s)\le E(0)+\frac{\mu^3}{12}\int_0^sE(r)\,dr,\qquad\text{hence}\qquad E(s)\le E(0)e^{\mu^3s/12}.
```

$`E(s)`$ is $`\int e^{\mu y}d\mu_s`$ times the factor (2.2), which cancels, and $`\int e^{\mu y}d\mu_0\le1`$. The second bound follows from the first applied to the mirrored family below. $`\square`$

**Lemma 8' (positivity).** $`\mathcal A_0=\emptyset`$.

*Proof.* Let $`(\mu_s)\in\mathcal A_0`$. Adding the two bounds of Lemma 8 with $`L=0`$ gives $`\int\cosh(\mu y)\,d\mu_s\le e^{\mu^3/24}`$ for all $`\mu\gt 0`$ and all $`s`$. Since $`\cosh x\ge1+x^2/2`$, $`\int y^2\,d\mu_s\le2(e^{\mu^3/24}-1)/\mu^2`$, which tends to $`0`$ as $`\mu\to0`$. So $`\mu_s=\delta_0`$ for all $`s`$, $`\rho_\lambda=k_\lambda`$, and the left side of (0.2) is $`0`$. But $`k_\lambda'(0)=0`$ and $`k_\lambda''(0)=-\lambda^3`$, so $`M(k_\lambda)(0)=-\lambda^3/3\lt 0`$, and (0.2) fails at $`y=0`$. $`\square`$

**Mirror symmetry.** For $`(\mu_s)\in\mathcal A_L`$ let $`\mu^\sharp_s`$ be the image of $`\mu_{1/2-s}`$ under $`y\mapsto-y-L`$. Then $`(\mu^\sharp_s)\in\mathcal A_L`$. Indeed $`G^\sharp_\lambda(s,y)=1-G_\lambda(1/2-s,-y-L)`$, so increments of $`G^\sharp_\lambda`$ in $`s`$ equal increments of $`G_\lambda`$ over the reflected time interval, and $`M`$ commutes with reflections.

---

## 3. A self-similar packet with an optimal tail

**The profile.** For $`\zeta\gt -15`$ let $`q=q(\zeta)\gt 0`$ be the solution of $`q-15q^{-1/2}=\zeta`$. The left side increases in $`q`$, so $`q`$ is smooth and increasing. At $`q=1`$ the left side is $`-14`$, and at $`q=0.89`$ it is below $`-15`$, so $`q\gt 0.89`$. For $`\zeta_1\ge64`$ define on $`(-15,\zeta_1)`$

```math
\varphi(\zeta)=\frac1Z\Big(\frac{\zeta_1-\zeta}{\zeta_1+15}\Big)^6(\zeta+15)^6\,q^{-15}\,e^{-\frac43q^{3/2}},\qquad \varphi=0\text{ elsewhere},\qquad\int\varphi=1,
```

and $`\Gamma(\zeta)=\int_\zeta^\infty\varphi`$.

**Lemma 9.** Let $`\zeta_1\ge64`$.

(i) On $`(-15,\zeta_1)`$: $`\ M(\varphi)-\frac\zeta3\varphi\ \ge\ \frac53q^{-1/2}\varphi`$.

(ii) For $`\zeta\ge0`$: $`\ \varphi\le Ce^{-\frac43\zeta^{3/2}}`$ and $`\Gamma\le Ce^{-\frac43\zeta^{3/2}}`$.

(iii) For $`0\le\zeta\le\zeta_1-1`$: $`\ \varphi\ge c(1+\zeta)^{-15}\big(\frac{\zeta_1-\zeta}{\zeta_1}\big)^6e^{-\frac43\zeta^{3/2}}`$. For $`0\le\zeta\le\zeta_1/2`$: $`\ \Gamma\ge c(1+\zeta)^{-16}e^{-\frac43\zeta^{3/2}}`$.

The constants do not depend on $`\zeta_1`$.

*Proof.* (i) Let $`u=\zeta+15`$, $`d=\zeta_1-\zeta`$. From $`d\zeta/dq=1+\frac{15}2q^{-3/2}`$,

```math
\frac{d}{d\zeta}\Big(-\frac43q^{3/2}-15\ln q\Big)=-2\sqrt q\,\Big(1+\tfrac{15}2q^{-3/2}\Big)\frac{dq}{d\zeta}=-2\sqrt q .
```

So $`a:=\varphi'/\varphi=\frac6u-\frac6d-2\sqrt q`$. Since $`M(\varphi)/\varphi=\frac{a'}3+\frac{a^2}{12}`$, we need $`R:=a'+\frac{a^2}4-\zeta\ge5q^{-1/2}`$. With $`q'=dq/d\zeta\in(0,1)`$ and $`q-\zeta=15q^{-1/2}`$, expansion of the square gives

```math
R=(15-q')q^{-1/2}+\frac3{u^2}-\frac{6\sqrt q}u+\frac3{d^2}+\frac{6\sqrt q}d-\frac{18}{ud}.
```

*Case $`q\ge1`$.* Then $`u=q+15(1-q^{-1/2})\ge q`$, so $`6\sqrt q/u\le6q^{-1/2}`$ and $`R\ge8q^{-1/2}+\frac6d(\sqrt q-\frac3u)`$. If $`q\ge3^{2/3}`$ the last bracket is at least $`\sqrt q-3/q\ge0`$. If $`1\le q\lt 3^{2/3}\lt 2.1`$, then $`\zeta\lt 2.1`$, $`d\gt 61`$ and the last term is at least $`-\frac{12}{61}\gt -0.2`$, while $`3q^{-1/2}\gt 2`$. In both cases $`R\ge5q^{-1/2}`$. *Case $`0.89\lt q\lt 1`$.* Then $`\zeta\lt 0`$, $`d\ge64`$, and

```math
\frac3{u^2}-\frac{6\sqrt q}u-\frac{18}{ud}\ge\frac3{u^2}-\frac{6.3}u\ge-\frac{6.3^2}{12}\gt -3.4,
```

so $`R\ge14q^{-1/2}-3.4\ge5q^{-1/2}`$.

(ii), (iii) $`Z\le\int_{-15}^\infty(\zeta+15)^6q^{-15}e^{-\frac43q^{3/2}}d\zeta\lt \infty`$, and $`Z`$ is at least the integral over $`[0,1]`$, where the first factor is at least $`(63/79)^6`$. So $`c\le Z\le C`$. For $`\zeta\ge0`$ we have $`q\ge\zeta`$ and $`q\ge q(0)=15^{2/3}\gt 6`$, so $`(\zeta+15)^6q^{-15}\le C`$ and the bound on $`\varphi`$ in (ii) follows. For $`\Gamma`$ use $`x^{3/2}\ge\zeta^{3/2}+(x-\zeta)^{3/2}`$ for $`x\ge\zeta`$. For (iii), convexity of $`x^{3/2}`$ gives $`q^{3/2}-\zeta^{3/2}\le\frac32\sqrt q\,(q-\zeta)=\frac{45}2`$, and $`q\le\zeta+7`$. This gives the lower bound for $`\varphi`$. Integrate it over $`[\zeta,\zeta+x]`$ with $`x=(1+\zeta)^{-1/2}\leq 1`$, where $`(\zeta+x)^{3/2}\le\zeta^{3/2}+\frac32x(1+\zeta)^{1/2}=\zeta^{3/2}+\frac32`$. $`\square`$

**The packet.** For $`S\gt 0`$ put $`U(S,y)=S^{-1/3}\varphi(yS^{-1/3})`$. Its right mass is $`\int_y^\infty U=\Gamma(yS^{-1/3})`$, with $`S`$-derivative $`\frac{\zeta}{3S}\varphi(\zeta)=\frac{\zeta}{3S^{2/3}}U`$ at $`\zeta=yS^{-1/3}`$. Since $`M(U)=S^{-1/3}S^{-2/3}M(\varphi)(\zeta)=S^{-1}M(\varphi)(\zeta)`$, Lemma 9(i) divided by $`S`$ says

```math
\partial_S\int_y^\infty U\ \le\ M(U)-\frac{5}{3S^{2/3}\sqrt{q(\zeta)}}\,U\qquad\text{inside the support}.\tag{3.1}
```

---

## 4. From densities to the fine lattice

Let $`W`$ be large, $`h=1/W`$. For a density $`f(s,y)`$ with right mass $`G^f`$ let

```math
P_i(t)=\int_{(i-X(t))h}^{(i+1-X(t))h}f(s,y)\,dy,\qquad s=s_a+t/W^3,\quad X(t)=X_a+2t,\qquad i\in\mathbb Z .\tag{4.1}
```

The current through the cut between $`i`$ and $`i+1`$ is the time derivative of the mass to the right of $`y=(i+1-X)h`$. As $`\dot y=-2h`$ and $`\dot s=h^3`$, it is

```math
F=2hf(s,y)+h^3\partial_sG^f(s,y).\tag{4.2}
```

Let $`P_-[f]=\int_{y-h}^yf`$, $`P_+[f]=\int_y^{y+h}f`$. The conditions (1.1) hold if $`|F|\le2\sqrt{P_-P_+}`$ at every cut. By Lemma 2(a) it is enough to split $`f`$ and $`F`$ into finitely many nonnegative parts and to compare the sums.

**Lemma 10.** (a) Suppose $`f\gt 0`$ on $`[y-h,y+h]`$ and $`|\partial^i_yf|\le Kf(y)`$ there for $`i\le4`$. Then for $`h\le h_0(K)`$: $`\ 2\sqrt{P_-P_+}\ge2hf+h^3M(f)-C(K)h^5f`$ at $`y`$.

(b) Suppose $`g\ge0`$ is $`C^2`$ on $`[y-r-h,y+r+h]`$, with $`h\leq r`$, $`|g|\le K_0`$ and $`|g''|\le K_2`$ there. Put $`K=K_2+2K_0/r^2`$. Then $`2\sqrt{P_-[g]P_+[g]}\ge2hg(y)-Kh^3`$.

(c) Suppose $`g(z)=z^6e^{A(z)}`$ for $`0\lt z\le r`$ and $`g(z)=0`$ for $`z\le0`$, with $`|A'|,|A''|\le K`$. There is $`D_0=D_0(K,r)\gt 0`$ such that for $`0\lt z\le D_0`$ and $`0\lt h\le D_0`$, with $`D=\max(z,h)`$, the masses at the cut $`z`$ satisfy $`2\sqrt{P_-P_+}\ge2hg(z)\big(1+\frac{h^2}{6D^2}\big)`$.

*Proof.* (a) $`P_\pm=hf\pm\frac{h^2}2f'+\frac{h^3}6f''\pm\frac{h^4}{24}f'''+O(h^5f)`$, so $`P_-P_+=h^2f^2+h^4\big(\frac{ff''}3-\frac{(f')^2}4\big)+O(h^6f^2)`$. Take the square root.

(b) First, $`|g'|^2\le2gK`$ on $`[y-h,y+h]`$. At such a point $`x`$, for $`0\lt v\le r`$ and a suitable sign, $`0\le g(x\pm v)\le g(x)-|g'(x)|v+\frac K2v^2`$. If $`g(x)\gt 0`$ take $`v=\sqrt{2g(x)/K}`$, which is at most $`r`$ because $`K\ge2K_0/r^2`$. This gives $`|g'(x)|\le\sqrt{2g(x)K}`$. If $`g(x)=0`$ let $`v\to0`$. (If $`K=0`$ then $`g=0`$ and there is nothing to prove.) So $`\sqrt g`$ is Lipschitz with constant $`\sqrt{K/2}`$. Next $`P_-+P_+=\int_0^h(g(y+v)+g(y-v))dv\ge2hg(y)-\frac{h^3}3K`$. By the triangle inequality in $`L^2(0,h)`$, $`(\sqrt{P_+}-\sqrt{P_-})^2\le\int_0^h(\sqrt{g(y+v)}-\sqrt{g(y-v)})^2dv\le\int_0^h4v^2\frac K2dv=\frac{2h^3}3K`$. Now use $`2\sqrt{P_-P_+}=P_-+P_+-(\sqrt{P_+}-\sqrt{P_-})^2`$.

(c) *Pure power.* Let $`A=0`$ and $`\varrho=z/h`$. Then $`P_-P_+/(hg)^2=\Pi(\varrho)=\frac{(\varrho^7-(\varrho-1)_+^7)((\varrho+1)^7-\varrho^7)}{49\varrho^{12}}`$. For $`\varrho\ge1`$ the numerator is

```math
49\varrho^{12}+49\varrho^{10}+49\varrho^8-35\varrho^6+21\varrho^4-7\varrho^2+1\ge49\varrho^{12}+49\varrho^{10}.
```

For $`\varrho\le1`$, $`\Pi=\frac1{49}\big((1+\varrho)^7\varrho^{-5}-\varrho^2\big)`$ decreases in $`\varrho`$, so $`\Pi\ge\Pi(1)=127/49\gt 2`$. Hence $`\Pi\ge1+h^2/D^2`$ in all cases.

*General case.* Let $`b=A'(z)`$. On $`|x-z|\le h`$ with $`0\lt x\leq r`$, $`A(x)\ge A(z)+b(x-z)-\frac K2h^2`$. With $`e^x\ge1+x`$,

```math
P_-P_+\ge e^{2A(z)-Kh^2}\int_0^h\!\!\int_0^h(z-v)_+^6(z+v')^6\big(1+b(v'-v)\big)dv\,dv'=e^{2A(z)-Kh^2}I_-I_+\big(1+b(m_+-m_-)\big),
```

where $`I_\pm`$ are the pure masses and $`m_\pm\in[0,h]`$ are the means of $`v`$ under the two weights. If $`z\ge2h`$, a weight on $`[0,h]`$ whose maximum is at most $`1+\epsilon`$ times its minimum has a mean within $`\epsilon h`$ of $`h/2`$. The two weights have $`\epsilon\le(1+h/z)^6-1\le21h/z`$ and $`\epsilon\le(1-h/z)^{-6}-1\le126h/z`$. So $`|m_+-m_-|\le147h^2/z`$. If $`z\lt 2h`$, $`|m_+-m_-|\le h\le2h^2/D`$. Therefore

```math
\frac{P_-P_+}{(hg)^2}\ge\Big(1-Kh^2-\frac{147Kh^2}D\Big)\Big(1+\frac{h^2}{D^2}\Big)\ge1+\frac{h^2}{D^2}\big(1-2KD^2-294KD\big)\ge1+\frac{h^2}{2D^2}
```

for $`D\le D_0`$. Finally $`\sqrt{1+x}\ge1+x/3`$ for $`0\le x\le1`$. $`\square`$

**Corollary 11 (the packet on the lattice).** Let $`0\lt S_a\lt S_b`$ and $`\zeta_1\ge64`$ be fixed. For $`h`$ small enough the cell masses (4.1) of $`U`$ with $`s=S\in[S_a,S_b]`$ form a positive path, for every offset $`X_a`$. Moreover at every cut, $`2\sqrt{P_-P_+}\ge F+\frac{h^3}2\cdot\frac{5}{3S^{2/3}\sqrt{q}}U`$ if the cut has $`\zeta\in[0,\zeta_1-1]`$.

*Proof.* By (4.2), $`F=2hU(1+\frac{h^2\zeta}{6S^{2/3}})`$, which is nonnegative for small $`h`$ because $`\zeta\geq-15`$. Near each end of its support $`U`$ has the form of Lemma 10(c) in the distance $`z`$ to that end, with $`r`$ and $`K`$ uniform for $`S\in[S_a,S_b]`$. By symmetry the lemma applies at both ends. It gives $`2\sqrt{P_-P_+}\ge2hU(1+\frac{h^2}{6D^2})\ge F`$ for cuts at distance at most $`D_1`$, if $`D_1\le D_0`$ and $`D_1^{-2}\ge\sup|\zeta|S^{-2/3}`$, and $`h\leq D_1`$. At all other cuts in the support $`|\partial_y^iU|\le KU`$ on $`[y-h,y+h]`$ with a uniform $`K`$ when $`h\le D_1/2`$. Lemma 10(a) and (3.1) give $`2\sqrt{P_-P_+}\ge F+h^3\big(\frac{5}{3S^{2/3}\sqrt q}-Ch^2\big)U`$, which is at least $`F+\frac{h^3}{2}\frac{5}{3S^{2/3}\sqrt q}U`$ for small $`h`$. The cuts with $`\zeta\in[0,\zeta_1-1]`$ are of this second type once $`D_1\lt S_a^{1/3}`$. At cuts outside the support $`F=0`$. $`\square`$

---

## 5. Parameters and the smoothed input path

Let $`(\mu_s)\in\mathcal A_L`$. We shall prove $`\limsup c_n\le L/2`$. Parameters are fixed in this order.

* $`R_0\ge17`$ is a large universal constant, chosen in Lemma 14.
* $`0\lt s_0\lt 1/8`$ is arbitrary. It tends to zero at the very end. Put $`\delta=R_0s_0^{1/3}`$.
* $`\lambda`$ is large, depending on $`s_0`$ and $`L`$. Put $`\zeta_1=\lambda^2+10`$ in the profile $`\varphi`$, and

```math
y_R=\tfrac14\lambda^2s_0,\qquad\kappa=\exp\big(-\tfrac16\lambda^3s_0-\tfrac12\lambda\delta\big),\qquad\varpi=\min(s_0,\lambda^{-3}).
```

* $`W=1/h`$ is large, depending on all the other parameters.

**Input density.** For $`s\in[s_0,\frac12-s_0]`$ let

```math
\rho(s,y)=\frac1\varpi\int_{-\varpi/2}^{\varpi/2}(\mu_{s+r}*k_\lambda)(y+\delta+s_0s)\,dr,\qquad G(s,y)=\int_y^\infty\rho(s,z)dz .
```

**Lemma 12.** (a) $`\rho`$ is a convolution of a probability measure with $`k_\lambda`$, so (2.1) holds. It is continuous in $`(s,y)`$ and positive.

(b) $`G`$ is Lipschitz in $`s`$. There is a countable set of $`s`$ outside of which $`G(\cdot,y)`$ is differentiable in $`s`$ for all $`y`$, and there

```math
-C_\lambda\le\partial_sG\le M(\rho)-s_0\rho .
```

(c) For $`0\lt \mu\le\lambda`$: $`\ G(s,y)\le2\exp\big(-\mu(y+\delta)+\frac{\mu^3s}{12}\big)`$.

(d) Let $`L'=L+2\delta+\frac{s_0}2`$. The density built from the mirrored family $`\mu^\sharp`$ is $`\rho^\sharp(s,y)=\rho(\frac12-s,-y-L')`$.

*Proof.* (a) is clear, continuity in $`s`$ comes from the average. (b) By (0.2) and (2.1), $`s\mapsto G_\lambda(s,y)-C_\lambda s`$ is nonincreasing, so $`G_\lambda(\cdot,y)`$ has at most countably many discontinuities. The functions $`G_\lambda(s,\cdot)`$ are Lipschitz uniformly in $`s`$. So outside a countable set $`\mathcal N`$ of times $`G_\lambda(\cdot,y)`$ is continuous for all $`y`$ (consider rational $`y`$ first). Let $`\bar G(s,y)=\frac1\varpi\int_{-\varpi/2}^{\varpi/2}G_\lambda(s+r,y)dr`$ and let $`\bar\rho=-\partial_y\bar G`$. If $`s\pm\frac\varpi2\notin\mathcal N`$, then

```math
\partial_s\bar G=\frac1\varpi\Big(G_\lambda(s+\tfrac\varpi2,y)-G_\lambda(s-\tfrac\varpi2,y)\Big)\le\frac1\varpi\int_{-\varpi/2}^{\varpi/2}M(\rho_\lambda(s+r,\cdot))(y)\,dr\le M(\bar\rho)(y).
```

The last step is Jensen's inequality, because $`(\rho,\rho')\mapsto(\rho')^2/\rho`$ is convex on $`\rho\gt 0`$ and $`\rho''`$ enters linearly. Also $`|\partial_s\bar G|\le1/\varpi`$. The shift adds $`-s_0\rho`$, since $`G(s,y)=\bar G(s,y+\delta+s_0s)`$. This function is differentiable in $`(s,y)`$ jointly at these $`s`$, because $`\partial_y\bar G`$ is continuous. (c) By Lemma 8 and (2.2), $`\int e^{\mu(y+\delta+s_0s)}\rho\,dy\le\frac\pi2\exp(\frac{\mu^3}{12}(s+\frac\varpi2))\le\frac\pi2e^{1/24}e^{\mu^3s/12}\le2e^{\mu^3s/12}`$. Use Markov's inequality and $`s_0s\ge0`$. (d) By definition $`\rho^\sharp(s,y)=\frac1\varpi\int(\mu_{1/2-s-r}*k_\lambda)(-(y+\delta+s_0s)-L)dr`$, and $`-(y+\delta+s_0s)-L=(-y-L')+\delta+s_0(\frac12-s)`$. $`\square`$

---

## 6. The middle phase

Let $`w(x)=140x^3(1-x)^3`$ on $`[0,1]`$, zero elsewhere, and $`\chi(x)=1-\int_{-\infty}^xw`$. So $`\chi=1`$ for $`x\le0`$, $`\chi=0`$ for $`x\ge1`$, and both are $`C^2`$. For $`s\in[s_0,\frac12-s_0]`$ put

```math
\sigma=s-s_0+\lambda^{-3},\qquad B(s)=y_R+\frac1\lambda+\frac{\lambda^2\sigma}4,\qquad X_R=\chi(\lambda(y-B)),\qquad w_R=\lambda w(\lambda(y-B)-1),
```

```math
\beta_R(s)=\int\rho(1-X_R)\,dy,\qquad U_R(s,y)=U(\sigma,y-y_R).
```

Define $`X_L,w_L,\beta_L,U_L`$ as the mirror images: apply the same definitions to $`\rho^\sharp`$ and substitute $`(s,y)\to(\frac12-s,-y-L')`$. The state of the middle phase is

```math
f=(1-2\kappa)\,g+\kappa U_R+\kappa U_L,\qquad g=\rho X_RX_L+\beta_Rw_R+\beta_Lw_L .
```

The regions of the right cut lie in $`y\ge y_R`$ and those of the left cut in $`y\le-L'-y_R`$. Hence $`1-X_RX_L=(1-X_R)+(1-X_L)`$ and $`f`$ is a probability density. It has compact support. The construction is mirror symmetric: the construction for $`\mu^\sharp`$ gives $`f^\sharp(s,y)=f(\frac12-s,-y-L')`$. The supports of $`U_R`$ and $`U_L`$ satisfy $`\operatorname{supp}U_R\subset[y_R-15,\infty)`$ and $`\operatorname{supp}U_L\subset(-\infty,-L'-y_R+15]`$, as $`\sigma\le1`$. We take $`\lambda`$ so large that $`y_R\ge40`$.

**Proposition 13.** If $`\lambda\ge\lambda_0(s_0,L)`$ and then $`h\le h_0`$, the cell masses (4.1) of $`f`$, $`s_a=s_0`$, form a positive path for $`s\in[s_0,\frac12-s_0]`$ and any offset.

*Proof.* Let $`H(s,y)=\int_y^\infty g`$. By Corollary 11 the parts $`\kappa U_R`$, $`\kappa U_L`$ satisfy (1.1) with nonnegative currents.

*Between the cuts.* Let $`y`$ be in the interval from $`\frac1\lambda`$ to the right of the left cut position to $`B-\frac1\lambda`$. There $`g=\rho`$ on $`[y-h,y+h]`$ and $`H=G`$. By Lemma 10(a) with (2.1), and Lemma 12(b),

```math
2\sqrt{P_-[g]P_+[g]}\ge2h\rho+h^3M(\rho)-C_\lambda h^5\rho\ge2h\rho+h^3\partial_sG+h^3(s_0-C_\lambda h^2)\rho .
```

So the upper bound holds for small $`h`$. On this compact set of $`(s,y)`$ the function $`\rho`$ is bounded below by a positive constant, hence $`2h\rho+h^3\partial_sG\ge2h\rho-C_\lambda h^3\ge0`$ for small $`h`$.

*At the right cut.* Let $`y\ge B-\frac1\lambda`$. Put

```math
E(s)=\exp\big(-\tfrac16\lambda^3s_0-\lambda\delta-\tfrac16\lambda^3\sigma\big).
```

Since $`s\le s_0+\sigma`$ and $`\lambda B=\frac14\lambda^3s_0+1+\frac14\lambda^3\sigma`$, Lemma 12(c) with $`\mu=\lambda`$ gives $`G(s,y)\le CE`$ for $`y\ge B-\frac3\lambda`$. By (2.1), $`|\partial_y^i\rho|\le C\lambda^{i+1}E`$ there. Also $`\beta_R\le G(s,B)\le CE`$. Hence

```math
|\partial_y^ig|\le C\lambda^{i+1}E\qquad(y\ge B-\tfrac3\lambda,\ i=0,1,2).\tag{6.1}
```

*Claim:* $`\partial_sH\le C\lambda^3E`$ for $`y\ge B-\frac1\lambda`$. For $`y\le B`$ we have $`H=G`$ and $`\partial_sG\le M(\rho)\le C\lambda^2\rho\le C\lambda^3E`$. In general, integration by parts gives $`\beta_R=-\int G\,\partial_yX_R\,dy`$ and $`\int_y^\infty\rho X_R=GX_R+\int_y^\infty G\,\partial_zX_R\,dz`$. Differentiate in $`s`$ and integrate the terms with $`\partial_s\partial_yX_R`$ by parts once more. This gives

```math
\beta_R'=-\int\partial_sG\,\partial_yX_R\,dy-\int\rho\,\partial_sX_R\,dy,
```

and, with $`W_R(y)=\int_y^\infty w_R`$,

```math
\partial_sH=X_R\,\partial_sG+\int_y^\infty\partial_sG\,\partial_zX_R\,dz+\int_y^\infty\rho\,\partial_sX_R\,dz+\beta_R'W_R+\beta_R\,\partial_sW_R .
```

Here $`\partial_yX_R\le0`$ and $`\partial_sX_R=-\lambda B'\chi'\ge0`$. For $`B\le y\le B+\frac1\lambda`$, $`W_R=1`$ and $`\partial_sW_R=0`$, so

```math
\partial_sH=X_R\,\partial_sG+\int_{-\infty}^y\partial_sG\,|\partial_zX_R|\,dz-\int_{-\infty}^y\rho\,\partial_sX_R\,dz .
```

The last term is not positive. Since $`\partial_sG\le C\lambda^3E`$ on the support of $`\partial_zX_R`$ and $`\int|\partial_zX_R|=1`$, the claim holds. For $`y\ge B+\frac1\lambda`$ the terms with $`X_R`$ vanish and $`\partial_sH=\beta_R'W_R+\beta_RB'w_R`$. The formula for $`\beta_R'`$ gives $`\beta_R'\le C\lambda^3E`$, and $`\beta_RB'w_R\le CE\cdot\lambda^2\cdot\lambda`$. This proves the claim. The point is that only the upper bound of $`\partial_sG`$ enters. By the lower bound in Lemma 12(b) the same formulas give $`\partial_sH\ge-C_\lambda`$.

*The second packet dominates.* Let $`B-\frac1\lambda\le y\le B+\frac3\lambda`$. Then $`y-y_R=\frac{\lambda^2\sigma}4+v`$ with $`0\le v\le\frac4\lambda`$. The function $`x\mapsto\frac43x^{3/2}\sigma^{-1/2}`$ has first derivative $`\lambda`$ at $`x=\lambda^2\sigma/4`$ and second derivative $`(x\sigma)^{-1/2}\le\frac2{\lambda\sigma}`$ for $`x\ge\lambda^2\sigma/4`$. As $`\sigma\ge\lambda^{-3}`$,

```math
\frac43\frac{(y-y_R)^{3/2}}{\sigma^{1/2}}\le\frac{\lambda^3\sigma}6+\lambda v+\frac{v^2}{\lambda\sigma}\le\frac{\lambda^3\sigma}6+20 .
```

The variable $`\zeta=(y-y_R)\sigma^{-1/3}`$ satisfies $`0\le\zeta\le\frac{\lambda^2}4+4\le\frac{\zeta_1}{2}`$. By Lemma 9(iii), $`U_R\ge c\lambda^{-30}e^{-\lambda^3\sigma/6}`$ (we used $`\sigma\le1`$). Hence

```math
\kappa U_R\ge c\lambda^{-30}e^{\lambda\delta/2}E .\tag{6.2}
```

*Conclusion at the right cut.* For $`B-\frac1\lambda\le y\le B+\frac3\lambda`$ apply Lemma 10(b) to $`g`$ with $`r=\frac1\lambda`$. By (6.1), $`K\le C\lambda^3E`$. So

```math
2hg+h^3\partial_sH\le2\sqrt{P_-[g]P_+[g]}+C\lambda^3Eh^3 .
```

By Corollary 11 and $`q\le\zeta+7\leq \lambda^2`$, $`2\sqrt{P_-[U_R]P_+[U_R]}`$ exceeds the current of $`U_R`$ by at least $`\frac{h^3}{2\lambda}U_R`$. By (6.2), $`\kappa\frac{1}{2\lambda}U_R\ge C\lambda^3E`$ if $`\lambda`$ is large. Here, as in Lemma 14, the gain $`e^{\lambda\delta/2}`$ comes from the delay $`\delta`$. So the sum of the two currents is at most the sum of the two bounds, and by Lemma 2(a) the upper bound in (1.1) holds. The total current is at least $`\kappa hU_R-C_\lambda h^3`$, up to nonnegative terms, and $`U_R`$ is bounded below by a positive constant in this region, so it is nonnegative for small $`h`$. For $`y\gt B+\frac3\lambda`$, $`g=0`$ on the cells next to the cut and $`H=0`$, so only $`U_R`$ is present.

*At the left cut* the statement is the mirror image. Reflection and time reversal map (4.1) for $`f^\sharp`$ to (4.1) for $`f`$, with some other offset, by Lemma 2(c). $`\square`$

---

## 7. Start, end and conclusion

**Lemma 14 (the start packet dominates).** Let $`S_2=(\delta/\zeta_1)^3`$. If $`R_0`$ is a sufficiently large universal constant and $`\lambda\ge\lambda_0(s_0,L)`$, then

```math
\int_y^\infty f(s_0,z)\,dz\le\int_y^\infty U(s_0+S_2,z)\,dz\qquad\text{for all }y .
```

*Proof.* Write $`\Gamma_A(y)`$ for the right side and $`\zeta=ys_0^{-1/3}`$. For large $`\lambda`$, $`S_2/s_0=(R_0/\zeta_1)^3`$ is so small that $`(s_0+S_2)^{1/3}\le\frac{16}{15}s_0^{1/3}`$. For $`y\ge0`$, $`\Gamma_A(y)\ge\Gamma(\zeta)`$. The support of $`f(s_0,\cdot)`$ lies in $`y\le y_R+\zeta_1/\lambda`$, because $`\sigma=\lambda^{-3}`$ at $`s=s_0`$ and $`B(s_0)+\frac2\lambda\lt y_R+\frac{\zeta_1}{\lambda}`$. In this range $`\zeta\le\zeta_1/2`$ for large $`\lambda`$, as $`s_0^{2/3}\le\frac14`$. So by Lemma 9(iii), with a universal $`c_3\gt 0`$,

```math
\Gamma_A(y)\ge c_3(1+\zeta)^{-16}e^{-\frac43\zeta^{3/2}}\qquad(0\le y\le y_R+\zeta_1/\lambda).\tag{7.1}
```

*(0)* For $`y\le-15(s_0+S_2)^{1/3}`$, $`\Gamma_A(y)=1`$. From now on $`y\gt -15(s_0+S_2)^{1/3}\geq-16s_0^{1/3}\gt -8`$. There $`U_L=0`$ and, for $`y\le B`$, $`H(s_0,y)=G(s_0,y)`$. We show $`H\le\frac12\Gamma_A`$ and $`\kappa\int_y^\infty U_R\le\frac12\Gamma_A`$.

*(1) $`y\le0`$.* $`\Gamma_A(y)\ge\Gamma_A(0)\ge c_3`$. Lemma 12(c) with $`\mu=s_0^{-1/3}\le\lambda`$ gives $`H\le2\exp(-(R_0-16)+\frac1{12})\le\frac{c_3}2`$ for $`R_0`$ large. Also $`\kappa\le\frac{c_3}2`$.

*(2) $`0\le y\le y_R`$, the part $`H`$.* Take $`x=\max(\zeta,1)`$ and $`\mu=2\sqrt x\,s_0^{-1/3}`$ in Lemma 12(c). For $`\zeta\le\frac14\lambda^2s_0^{2/3}`$, which is $`y\le y_R`$, and $`\lambda\geq 2s_0^{-1/3}`$ this is allowed. The exponent is

```math
-2\sqrt x(\zeta+R_0)+\tfrac23x^{3/2}\le-\tfrac43\zeta^{3/2}-2R_0\sqrt x+\tfrac23 .
```

For $`\zeta\ge1`$ this is an identity without the $`\frac23`$. For $`\zeta\lt 1`$ it holds since $`2\zeta\ge\frac43\zeta^{3/2}`$. So $`H\le2e^{2/3}e^{-2R_0\sqrt x}e^{-\frac43\zeta^{3/2}}\le\frac12c_3(1+\zeta)^{-16}e^{-\frac43\zeta^{3/2}}`$ if $`R_0`$ is a large universal constant. This fixes $`R_0`$.

*(3) $`y_R\le y\le B(s_0)+\frac2\lambda`$, the part $`H`$.* Here $`H(s_0,y)\le H(s_0,y_R)=G(s_0,y_R)\le2\exp(-\lambda y_R-\lambda\delta+\frac{\lambda^3s_0}{12})=2\exp(-\frac{\lambda^3s_0}6-\lambda\delta)`$. Let $`v=y-y_R\le\frac4\lambda`$. For large $`\lambda`$, $`y\le4y_R`$ and

```math
\tfrac43y^{3/2}s_0^{-1/2}\le\tfrac43y_R^{3/2}s_0^{-1/2}+2\sqrt{y/s_0}\,v\le\tfrac{\lambda^3s_0}6+2\lambda v\le\tfrac{\lambda^3s_0}6+8 .
```

By (7.1), $`\Gamma_A(y)\ge c\,\lambda^{-32}e^{-\lambda^3s_0/6}`$, which is at least $`2H`$ for large $`\lambda`$. For larger $`y`$, $`H=0`$.

*(4) The part $`\kappa U_R`$.* For $`0\leq y\le y_R`$, $`\Gamma_A(y)\ge\Gamma_A(y_R)\ge c\lambda^{-32}e^{-\lambda^3s_0/6}\ge2\kappa`$ for large $`\lambda`$. For $`y=y_R+v`$ with $`0\le v\le\zeta_1/\lambda`$, Lemma 9(ii) gives $`\kappa\int_y^\infty U_R=\kappa\Gamma(\lambda v)\le C\kappa e^{-\frac43(\lambda v)^{3/2}}`$. Let

```math
\mathcal D(v)=\tfrac43\big((y_R+v)^{3/2}-y_R^{3/2}\big)s_0^{-1/2}-\tfrac43(\lambda v)^{3/2},\qquad\mathcal D'(v)=2\sqrt{(y_R+v)/s_0}-2\sqrt{\lambda^3v}.
```

If $`\lambda^3\ge2/s_0`$ and $`v\ge\frac1{2\lambda}`$, then $`v(\lambda^3-\frac1{s_0})\ge\frac{\lambda^2}4=\frac{y_R}{s_0}`$, so $`\mathcal D'\le0`$. For $`v\le\frac1{2\lambda}`$ and large $`\lambda`$, $`\mathcal D(v)\le2\sqrt{4y_R/s_0}\,v\le1`$. Hence $`\mathcal D\le1`$ throughout. By (7.1), $`\Gamma_A(y)\ge c\lambda^{-32}e^{-\lambda^3s_0/6-1-\frac43(\lambda v)^{3/2}}\ge2\kappa\Gamma(\lambda v)`$ for large $`\lambda`$, since $`\kappa=e^{-\lambda^3s_0/6-\lambda\delta/2}`$. $`\square`$

**Assembly.** Let $`\tau\gt 0`$ be small and $`N=\lceil2\tau W^3\rceil`$. Let $`W`$ be large. Consider the following positive path. States are cell masses (4.1) with a running offset $`X`$.

1. *Start.* The packet $`U(S,\cdot)`$ for $`S`$ from $`S_2`$ to $`S_2+s_0`$, with initial offset $`X_0=-W\delta`$. Duration $`W^3s_0`$. The initial support is $`y\le\zeta_1S_2^{1/3}=\delta`$, that is, sites $`i\lt X_0+W\delta=0`$. This is a path by Corollary 11.
2. *Exchange.* The cell masses of $`U(s_0+S_2,\cdot)`$ dominate those of $`f(s_0,\cdot)`$ with the same offset, by Lemma 14 at the cell boundaries. Both have supports of length $`O_\lambda(W)\le N`$. Lemma 4 leads to the cell masses of $`f(s_0,\cdot)`$ with the offset increased by $`N`$. Duration $`\tau_N`$.
3. *Middle.* The path of Proposition 13 from $`s_0`$ to $`\frac12-s_0`$. Duration $`W^3(\frac12-2s_0)`$.
4. *Exchange and end.* The mirror images of steps 2 and 1 for the family $`\mu^\sharp`$. By Lemma 2(c) they lead from the cell masses of $`f(\frac12-s_0,\cdot)`$ to a state supported in $`y\ge-L'-\delta`$. The offset of the mirrored steps is chosen to fit. This is possible since Corollary 11 and Lemma 14 hold for all offsets.

The total duration is $`T=\frac12W^3+2\tau_N=\frac12W^3+N+2C_1(N^{1/3}+1)`$. The offset grows by $`2`$ per unit time in steps with a packet or with $`f`$, and by $`N`$ in each exchange. So the final offset is $`X_0+W^3+2N`$, and the final sites satisfy $`i+1\gt X_0+W^3+2N-W(L'+\delta)`$. So all of them are at least

```math
n(W)=\big\lfloor W^3+2N-W(L'+2\delta)\big\rfloor-1 .
```

By Lemma 1, $`T_{n(W)}\le T`$, so

```math
T_{n(W)}-\frac{n(W)}2\le\frac W2(L'+2\delta)+2C_1(N^{1/3}+1)+1 .
```

**All $`n`$.** The function $`n(W)`$ tends to infinity and is eventually nondecreasing with jumps at most $`4`$. So for every large $`n`$ there is $`W`$ with $`n\le n(W)\le n+4`$. By monotonicity $`T_n\le T_{n(W)}`$. Since $`N\ge0`$, $`W^3\le n(W)+W(L'+2\delta)+2`$, thus $`\limsup W/n^{1/3}\le1`$. Since $`N^{1/3}\le(2\tau)^{1/3}W+1`$,

```math
\limsup_{n\to\infty}c_n\le\frac{L'+2\delta}2+2C_1(2\tau)^{1/3} .
```

All other parameters are fixed here, and only $`W\to\infty`$ with $`n`$. Let $`\tau\to0`$, then $`s_0\to0`$. Since $`L'=L+2\delta+\frac{s_0}2`$ and $`\delta=R_0s_0^{1/3}`$, we get $`\limsup c_n\le L/2`$.

**Proof of Theorem 1.** The last bound holds whenever $`\mathcal A_L\ne\emptyset`$, so $`\limsup c_n\le L^*/2`$. Corollary 7 gives $`\mathcal A_{2\liminf c_n}\ne\emptyset`$, so $`L^*\le2\liminf c_n`$. Hence $`\liminf c_n=\limsup c_n=L^*/2`$, and the infimum is attained. By Lemma 8' it is not attained at $`0`$, so $`L^*\gt 0`$. $`\square`$

**Proof of Theorem 2.** (a) The path of the assembly is positive, so by Lemma 1 the upper bound holds for controls in $`[0,1]`$. The lower bound holds because fewer controls are allowed.

(b) Let $`c^*=\lim c_n`$. Clearly $`T^\varepsilon_n\le T_n`$, so the limits superior are at most $`c^*`$. All quantities are monotone in $`\varepsilon`$, so the limits $`\varepsilon\to0`$ exist. Suppose $`\lim_{\varepsilon\to0}\liminf_nc_n^\varepsilon\lt c^*`$, where $`c^\varepsilon_n=(T^\varepsilon_n-n/2)/n^{1/3}`$. Then there are $`\varepsilon_i\to0`$, $`n_i\to\infty`$ and paths starting from $`e_0`$ with $`p_{n_i}(T_i)\ge1-\varepsilon_i`$ and $`\limsup_i(T_i-n_i/2)/n_i^{1/3}\le c^*-\epsilon`$ for some $`\epsilon\in(0,c^*)`$. This uses $`c^*\gt 0`$, which is part of Theorem 1. If $`T_i\lt n_i/2+(c^*-\epsilon)n_i^{1/3}`$, let the state rest until that time. After passing to later indices all paths have duration $`n_i/2+\gamma_in_i^{1/3}`$ with $`\gamma_i\ge0`$ and $`\gamma_i\to c^*-\epsilon`$. Lemma 6 gives $`\mathcal A_{2c^*-2\epsilon}\ne\emptyset`$, which contradicts $`L^*=2c^*`$. $`\square`$

---

## 8. What is used, and what stays open

The only outside inputs to Theorems 1 and 2 are standard analysis facts (Helly, Gronwall, monotone coupling). The current form of the problem, the collection of tails and the strip protocol are due to the cited earlier work and are reproved here. The numerical bounds of Zhang and Cui are quoted for comparison only.

The proof does not give the number $`L^*`$, a rate of convergence, or a description of the minimizers. The best proved bounds on the limit remain $`31/100\le L^*/2\lt C_0`$.

**Sources.** X. Zhang and Z. Cui, *Shaping a wave at the speed limit*, https://github.com/DelicateNorman/exact-transfer-delay (commit ef9d5b501e98622c542afe9593faa0c0d077126a). H. L. Haselgrove, *Optimal state encoding for quantum walks and quantum communication over spin systems*, https://arxiv.org/abs/quant-ph/0404152.
