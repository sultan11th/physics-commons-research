# The excess charge of Engel-Dreizler atoms grows linearly in Z at fixed coupling

## 0. Setting and statement

Units are $`\hbar=m_e=c=1`$. The class of [BS] is: $`p\ge 0`$, $`p\in L^3\cap L^4`$, $`F(p)\in D^{1,2}(\mathbb R^3)`$, $`D[p^3]\lt \infty`$. For an atom ($`K=1`$, nucleus at $`0`$)

```math
E_Z[p]=\kappa\int|\nabla F(p)|^2+\frac1{8\pi^2}\int\tau(p)-\alpha Z\int\frac{\rho_p}{|x|}+\alpha D[\rho_p],\qquad \kappa=\frac{3\lambda}{8\pi^2},\quad \rho_p=c_0p^3,\quad c_0=\frac1{3\pi^2},
```

with $`F'=f`$, $`f(p)^2=\frac p{\sqrt{1+p^2}}+\frac{2p^2}{1+p^2}\operatorname{arsinh}p`$, $`\tau(p)=8\int_0^ps^2(\sqrt{1+s^2}-1)ds`$ and $`D[\rho]=\frac12\iint\frac{\rho(x)\rho(y)}{|x-y|}dxdy`$. The electron number is $`N[p]=\int\rho_p`$.

**Minimizers covered.** An *admissible minimizer* is a minimizer of $`E_Z`$ over the class with $`N[p]\le M`$ for some $`M\ge 2Z`$, or a free minimizer ($`M=\infty`$) of finite electron number. Its energy is at most $`E_Z[0]=0`$. Admissible minimizers exist for all $`\alpha,\lambda,Z\gt 0`$ (Lemma 9 for $`M\lt \infty`$, and [CS, Theorems 2 and 3] for the free problem, see the remark after Lemma 9).

**The limit problem.** For $`u\ge0`$ let $`\rho_u=c_0u^3`$ and

```math
G[u]=\int|\nabla u|^2,\qquad A[u]=\int\frac{\rho_u}{|x|},\qquad C[u]=A[u]-D[\rho_u].
```

Let $`X=\{u\ge0:\ u\in D^{1,2},\ D[\rho_u]\lt \infty\}`$ and

```math
I=\sup\{C[u]/G[u]:\ u\in X,\ u\ne0\}.
```

**Theorem A.** $`0.0386\le I\le0.0462`$ and $`I`$ is attained. Every maximizer $`v`$ satisfies $`1\lt \int\rho_v\lt 2`$. The number $`\nu=\inf\{\int\rho_v:\ v\text{ a maximizer}\}`$ is attained, so $`1\lt \nu\lt 2`$.

**Theorem B.** Let $`\Gamma\gt 0`$. Let $`(\alpha_n,\lambda_n,Z_n)`$ satisfy $`\alpha_n\lambda_n\le\Gamma`$ and $`\alpha_n^3Z_n^2\to\infty`$, and let $`p_n`$ be admissible minimizers with electron numbers $`N_n`$. Then

```math
\liminf_{n\to\infty}\frac{N_n}{Z_n}\ \ge\ \nu\ \gt \ 1 .
```

**Corollary C (answer to the question: no).** Fix any $`\alpha,\lambda\gt 0`$, for example with $`\alpha\lambda\le1/1233`$. For every $`\epsilon\gt 0`$ there is $`Z_0`$ such that every admissible atomic minimizer with $`Z\ge Z_0`$ has $`N-Z\ge(\nu-1-\epsilon)Z`$. In particular $`N-Z\to\infty`$ as $`Z\to\infty`$, and no constant $`C(\alpha,\lambda)`$ bounds the excess charge by $`C\,K`$, already for $`K=1`$. Since also $`N\lt 2.56Z`$ by [CS, Theorem 3], the excess of these minimizers is of exact order $`Z`$.

**Theorem D.** In the situation of Theorem B put $`\Lambda=\frac{8\pi^2\alpha Z^{4/3}I}{3\lambda}`$. Then $`-E_{Z}[p]=\alpha Z^{5/3}\exp\big((\tfrac12+o(1))\Lambda\big)`$. At fixed $`\alpha,\lambda`$ this says $`\log(-E_Z[p])=\big(\frac{4\pi^2\alpha I}{3\lambda}+o(1)\big)Z^{4/3}`$.

Chen and Siedentop write after [CS, Theorem 3]: "one might conjecture also here that the maximal excess charge $`Q`$ is – like in the nonrelativistic case – bounded by one". Corollary C disproves this for large $`Z`$ at every fixed $`\alpha,\lambda`$.

Theorem B is uniform in the parameters. With $`\Gamma=1/1233`$ it shows that in [BS, Theorem 2.1] the hypothesis on $`\alpha^3Z_k^2`$ cannot be dropped: only the numerical value of its threshold can change.

**Elementary facts.**
- (E1) $`f`$ is increasing, and $`f(p)^2\ge2\log p`$ for $`p\ge1`$. Proof: both summands of $`f^2`$ are increasing. For $`p\ge1`$, $`\operatorname{arsinh}p\ge\log(2p)`$, so $`\frac{2p^2}{1+p^2}\operatorname{arsinh}p\ge2\log(2p)-\frac{2\log(2p)}{1+p^2}`$, and $`\frac{\log(2p)}{1+p^2}\le\frac{2p-1}{1+p^2}\le\frac{\sqrt5-1}2\lt 0.6181\lt \log2`$.
- (E2) $`f(p)^2\le1+2\operatorname{arsinh}p\le1+2\log(1+2p)`$, since $`p+\sqrt{1+p^2}\le1+2p`$.
- (E3) $`0\le\tau(p)\le2p^4`$, since $`\sqrt{1+s^2}-1\le s`$.
- (E4) Sobolev: $`\|u\|_6^2\le S\,G[u]`$ with $`S=\frac4{3(2\pi^2)^{2/3}}`$. Hardy: $`\int u^2/|x|^2\le4G[u]`$.
- (E5) Let $`\mu_R`$ be the uniform unit measure on $`|x|=R`$. Its potential is $`\min(1/|x|,1/R)`$ and $`D[\mu_R]=\frac1{2R}`$. By Cauchy-Schwarz for the Coulomb form, for $`\theta\gt 0`$,

```math
\int\rho\,\min\Big(\frac1{|x|},\frac1R\Big)\le2\sqrt{D[\rho]D[\mu_R]}\le\theta D[\rho]+\frac1{2R\theta}.
```

- (E6) Scaling. For $`u_\mu(x)=\mu u(\mu x)`$: $`G[u_\mu]=\mu G[u]`$, $`A[u_\mu]=\mu A[u]`$, $`D[\rho_{u_\mu}]=\mu D[\rho_u]`$, $`\int\rho_{u_\mu}=\int\rho_u`$.
- (E7) $`\int_{|x|\lt R}\frac{u^3}{|x|}\le\|u\|_6^3\Big(\int_{|x|\lt R}|x|^{-2}\Big)^{1/2}=\|u\|_6^3(4\pi R)^{1/2}`$.

By (E5) and (E7), $`A[u]\lt \infty`$ for $`u\in X`$, and for all $`R\gt 0`$, $`\theta\gt 0`$

```math
C[u]\le\int_{|x|\lt R}\rho_u\Big(\frac1{|x|}-\frac1R\Big)-(1-\theta)D[\rho_u]+\frac1{2R\theta}.\tag{1}
```

Inequality (1) holds for every $`u\ge0`$ with $`D[\rho_u]\lt \infty`$ and $`A[u]\lt \infty`$.

## 1. The limit problem has maximizers

**Lemma 1.** $`0.0386\le I\le0.0462`$.

*Proof.* By (E6) take $`G[u]=1`$. Use (1) with $`\theta=1`$, Cauchy-Schwarz and $`\int_{|x|\lt R}(\frac1{|x|}-\frac1R)^2=\frac{4\pi R}3`$. This gives $`C[u]\le c_0S^{3/2}(4\pi R/3)^{1/2}+\frac1{2R}`$, which is below $`0.0462`$ at $`R=32.5`$. For the lower bound take $`u=a(1+|x|)^{-2}`$ with $`a=57/14`$. With $`x=\frac r{1+r}`$ all integrals are rational up to powers of $`\pi`$: $`A[u]=\frac{a^3}{15\pi}`$, $`G[u]=\frac{8\pi a^2}{15}`$ and $`D[\rho_u]=\frac{8a^6}{9\pi^2}d`$ with $`d=\int_0^1x^4(\frac13-\frac x2+\frac{x^2}5)^2dx=\frac{11}{12600}`$. So $`\frac{C[u]}{G[u]}=\frac a{8\pi^2}-\frac{5d\,a^4}{3\pi^3}\gt 0.0386`$. $`\square`$

**Lemma 2 (compactness).** Let $`u_n\in X`$ with $`\sup G[u_n]\lt \infty`$, $`\inf C[u_n]\gt -\infty`$, $`u_n\rightharpoonup u`$ weakly in $`D^{1,2}`$ and $`u_n\to u`$ a.e. Then $`u\in X`$, $`G[u]\le\liminf G[u_n]`$ and $`\limsup C[u_n]\le C[u]`$.

*Proof.* The statement on $`G`$ is weak lower semicontinuity. By (1) with $`R=1`$, $`\theta=\frac12`$ and (E7), $`\frac12D[\rho_{u_n}]\le\text{const}-C[u_n]`$ is bounded. Fatou gives $`D[\rho_u]\le\liminf D[\rho_{u_n}]\lt \infty`$, so $`u\in X`$. Fix $`R\ge1`$ and $`\theta=R^{-1/2}`$ in (1). The sequence $`u_n^3`$ is bounded in $`L^2`$ and converges a.e., hence $`u_n^3\rightharpoonup u^3`$ weakly in $`L^2`$. Since $`(\frac1{|x|}-\frac1R)_+\in L^2`$, the first term in (1) converges. With Fatou for $`D`$,

```math
\limsup C[u_n]\le\int\rho_u\Big(\frac1{|x|}-\frac1R\Big)_+-(1-R^{-1/2})D[\rho_u]+\tfrac12R^{-1/2}.
```

Let $`R\to\infty`$. Monotone convergence gives the limit $`A[u]-D[\rho_u]=C[u]`$. $`\square`$

**Lemma 3.** $`I`$ is attained. If maximizers $`v_n`$ satisfy $`G[v_n]=1`$ and $`v_n\rightharpoonup v`$, $`v_n\to v`$ a.e., then $`v`$ is a maximizer.

*Proof.* Let $`G[u_n]=1`$ and $`C[u_n]\to I`$. A subsequence converges weakly in $`D^{1,2}`$ and a.e. to some $`u`$. By Lemma 2, $`C[u]\ge I\gt 0`$, so $`u\ne0`$, and $`G[u]\le1`$. Also $`C[u]\le I\,G[u]\le I`$. So $`C[u]=I`$, $`G[u]=1`$. The second statement is the same argument. $`\square`$

**Lemma 4 (nice trial functions).** Let $`v`$ be a maximizer and $`\eta\in(0,1)`$. There is a bounded $`u_0\in X`$ with compact support, $`0\le u_0\le v`$, $`u_0\neq0`$ and $`C[u_0]\ge(1-\eta)I\,G[u_0]`$.

*Proof.* Let $`\chi\in C_c^\infty`$, $`0\le\chi\le1`$, $`\chi=1`$ on $`|x|\lt 1`$, $`\chi=0`$ for $`|x|\gt 2`$, and $`u_k=\chi(x/k)\min(v,k)`$. Then $`\|v\nabla\chi(\cdot/k)\|_2\le\|v\|_{L^6(k\lt |x|\lt 2k)}\|\nabla\chi\|_3\to0`$, so $`G[u_k]\to G[v]`$. Since $`\rho_{u_k}\le\rho_v`$ and $`\rho_{u_k}\to\rho_v`$ pointwise, dominated convergence gives $`A[u_k]\to A[v]`$ and $`D[\rho_{u_k}]\to D[\rho_v]`$. $`\square`$

## 2. Euler equation and regularity of maximizers

Let $`v`$ be a maximizer, $`U=\rho_v*\frac1{|x|}`$, $`\varphi=\frac1{|x|}-U`$, $`k=\frac{3c_0}{2I}=\frac1{2\pi^2I}`$.

**Lemma 5.** $`-\Delta v=k\,v^2\varphi`$ in the sense of distributions on $`\mathbb R^3`$. Moreover $`v\in C^2(\mathbb R^3\setminus\{0\})`$ and $`v\gt 0`$ there.

*Proof.* Let $`\zeta\in C_c^\infty`$ be real and $`t\in\mathbb R`$. Then $`|v+t\zeta|\in X`$ and $`G[|v+t\zeta|]\le G[v+t\zeta]`$, so $`h(t)=C[|v+t\zeta|]-I\,G[v+t\zeta]\le0=h(0)`$. The function $`h`$ is differentiable at $`0`$, because $`\frac d{dt}|v+t\zeta|^3=3|v+t\zeta|(v+t\zeta)\zeta`$ is dominated for $`|t|\le1`$ by $`3(v+|\zeta|)^2|\zeta|`$, which has finite Coulomb energy and finite integral against $`1/|x|`$. So $`h'(0)=0`$, that is $`3c_0\int v^2\varphi\zeta=2I\int\nabla v\cdot\nabla\zeta`$.

Regularity away from $`0`$. Since $`\int|\nabla U|^2=8\pi D[\rho_v]\lt \infty`$, $`U\in L^6`$. So $`\varphi\in L^6_{loc}(\mathbb R^3\setminus\{0\})`$, $`v^2\in L^3`$ and $`\Delta v\in L^2_{loc}(\mathbb R^3\setminus\{0\})`$. Hence $`v\in W^{2,2}_{loc}\subset C^{0,1/2}_{loc}`$ away from $`0`$. Then $`\rho_v`$ is locally Hölder continuous there, so $`U`$ is $`C^2`$ there, $`v^2\varphi`$ is locally Hölder continuous, and $`v\in C^2(\mathbb R^3\setminus\{0\})`$ by Schauder theory.

Positivity. $`-\Delta v+(kUv)v=kv^2/|x|\ge0`$ with $`kUv\ge0`$ locally bounded on the connected set $`\mathbb R^3\setminus\{0\}`$. The strong maximum principle gives $`v\gt 0`$ or $`v\equiv0`$ there, and $`v\not\equiv0`$. $`\square`$

**Lemma 6.** Suppose $`\int v^3=m_0\lt \infty`$. Then $`\beta(s):=s\max_{|x|=s}v(x)\le B`$ for all $`s\gt 0`$, with $`B`$ depending only on $`k`$ and $`m_0`$.

*Proof.* Fix $`|x_0|=s`$ and let $`\ell(x)=\frac s2-|x-x_0|`$ on the closed ball $`\overline{B(x_0,s/2)}`$, where $`|x|\ge s/2`$ and therefore $`-\Delta v\le kv^2/|x|\le\frac{2k}sv^2`$. Let $`x_1`$ be a maximum point of $`\ell v`$, $`d=\ell(x_1)\gt 0`$, $`M=v(x_1)`$, $`\Theta=dM`$. On $`B(x_1,d/2)`$ we have $`\ell\ge d/2`$, so $`v\le2M`$ and $`-\Delta v\le H:=\frac{8kM^2}s`$. So $`v+\frac H6|x-x_1|^2`$ is subharmonic there. The mean value inequality on $`B(x_1,\vartheta d)`$, $`0\lt \vartheta\le\frac12`$, and Hölder give

```math
M\le\Big(\frac{3m_0}{4\pi\vartheta^3d^3}\Big)^{1/3}+\frac{H\vartheta^2d^2}{10}.
```

Multiply by $`d`$ and use $`d\le s/2`$. With $`b=(3m_0/4\pi)^{1/3}`$ this is $`\Theta\le\frac b\vartheta+0.4\,k\,\vartheta^2\Theta^2`$. If $`k\Theta\ge4`$, choose $`\vartheta=(k\Theta)^{-1/2}\le\frac12`$. Then $`0.6\,\Theta\le b\,(k\Theta)^{1/2}`$, so $`\Theta\le b^2k/0.36`$. In all cases $`\Theta\le\max(4/k,b^2k/0.36)`$, and $`\frac s2v(x_0)\le\Theta`$. $`\square`$

## 3. Every maximizer has more than one electron per unit nuclear charge

**Proposition 7.** Every maximizer $`v`$ satisfies $`\int\rho_v\gt 1`$.

*Proof.* Suppose $`m:=\int\rho_v\le1`$. We derive a contradiction. No symmetry of $`v`$ is assumed. Write $`\bar g(s)`$ for the mean of $`g`$ over the sphere $`|x|=s`$, $`\|g\|`$ for the $`L^2`$ norm on that sphere with respect to the normalized measure, and $`\sigma=\log s`$.

*Step 1, the mean of the potential.* By Newton's theorem $`\bar\varphi(s)=\frac1s-\int\rho_v(y)\min(\frac1s,\frac1{|y|})dy\ge\frac{1-m}s\ge0`$.

*Step 2, the logarithmic mean.* Let $`L(\sigma)`$ be the mean of $`\log v`$ over $`|x|=e^\sigma`$ and $`q=L'(\sigma)`$. By Lemma 5, $`L\in C^2(\mathbb R)`$. Since $`\Delta\log v=-kv\varphi-|\nabla\log v|^2`$ and $`s^2\,\overline{\Delta g}=\bar g_{\sigma\sigma}+\bar g_\sigma`$,

```math
q'+q=-k s^2\,\overline{v\varphi}-s^2\,\overline{(\partial_r\log v)^2}-T,\qquad T=s^2\,\overline{|\nabla_{tan}\log v|^2}.
```

Jensen gives $`s^2\overline{(\partial_r\log v)^2}\ge q^2`$. By Step 1, $`\overline{v\varphi}=\bar v\bar\varphi+\overline{(v-\bar v)(\varphi-\bar\varphi)}\ge-\|v-\bar v\|\,\|\varphi-\bar\varphi\|`$. The first nonzero eigenvalue of the Laplacian on the unit sphere is $`2`$, so $`\|v-\bar v\|^2\le\frac12s^2\overline{|\nabla_{tan}v|^2}\le\frac12(\max_{|x|=s}v)^2\,T`$. Put $`h(\sigma)=s\|\varphi-\bar\varphi\|`$. Then

```math
-ks^2\,\overline{v\varphi}\le\frac{k\beta h}{\sqrt2}\sqrt T\le T+\frac{k^2\beta^2h^2}8.
```

The term $`T`$ cancels, and

```math
q'\le-q-q^2+\varepsilon,\qquad\varepsilon=\tfrac18k^2\beta^2h^2.\tag{2}
```

*Step 3, $`\varepsilon\in L^1(\mathbb R,d\sigma)`$.* Since $`1/|x|`$ is radial, $`h=s\|U-\bar U\|`$. Let $`g(\tau,\omega)=t^3\rho_v(t\omega)`$ with $`t=e^\tau`$. For the spherical harmonic coefficients of degree $`l\ge1`$ the multipole expansion gives

```math
s\,U_{lm}(s)=\frac{4\pi}{2l+1}\int_{\mathbb R}K_l(\sigma-\tau)g_{lm}(\tau)d\tau,\qquad K_l(z)=e^{-lz}\ (z\gt 0),\quad K_l(z)=e^{(l+1)z}\ (z\lt 0).
```

This is applied shell by shell. Since $`v\in L^6`$, $`\rho_v\in L^2(\mathbb R^3)`$, so $`g(\tau,\cdot)\in L^2(S^2)`$ for almost every $`\tau`$. The potential of the shell at $`\log`$-radius $`\tau\ne\sigma`$ has a multipole series that converges in $`L^2`$ of the sphere $`|x|=s`$, because $`K_l(\sigma-\tau)`$ decays geometrically in $`l`$. Since $`K_l(z)\le e^{-|z|}`$ for $`l\ge1`$, its part of degree $`l\ge1`$, multiplied by $`s`$, has norm at most $`\frac{4\pi}3e^{-|\sigma-\tau|}\|g(\tau,\cdot)\|`$. Integrating over $`\tau`$ with Minkowski's integral inequality gives $`h(\sigma)\le\frac{4\pi}3\int e^{-|\sigma-\tau|}\|g(\tau,\cdot)\|d\tau`$. By Lemma 6 (with $`m_0=m/c_0`$), $`g\le c_0B^3`$, so $`\|g(\tau,\cdot)\|^2\le c_0B^3\,\bar g(\tau)`$. Since $`\int\bar g\,d\tau=\int t^2\bar\rho_v\,dt=\frac m{4\pi}\lt \infty`$, the function $`\|g(\tau,\cdot)\|`$ is in $`L^2(d\tau)`$. Convolution with an $`L^1`$ kernel preserves $`L^2`$, so $`h\in L^2(d\sigma)`$. With $`\beta\le B`$ this gives $`\varepsilon\in L^1(d\sigma)`$.

*Step 4, the lower bound on $`q`$.* Let $`Q=1+q`$. By (2), $`Q'\le Q-Q^2+\varepsilon`$. Let $`J(\sigma)=\int_\sigma^\infty e^{\sigma-t}\varepsilon(t)dt\ge0`$, which is finite because $`\varepsilon\in L^1`$. The function $`\varepsilon`$ is continuous, because $`v`$ and $`\varphi`$ are continuous away from $`0`$. So $`J\in C^1`$ and $`J'=J-\varepsilon`$. Claim: $`Q\ge-J`$ on $`\mathbb R`$. Let $`Y=Q+J`$. Then $`Y'\le Y-Q^2`$. Suppose $`Y(\sigma_0)\lt 0`$. Then $`Y'\le Y`$ as long as $`Y\lt 0`$, so $`Y`$ stays negative and decreases for $`\sigma\ge\sigma_0`$. There $`Q\le Y\lt 0`$, so $`Q^2\ge Y^2`$ and $`Y'\le-Y^2`$. So $`Y`$ reaches $`-\infty`$ at a finite $`\sigma`$, by comparison. This contradicts the continuity of $`q`$ and $`J`$ on $`\mathbb R`$.

*Step 5, conclusion.* For $`\sigma\ge0`$, $`L(\sigma)\ge L(0)-\sigma-\int_0^\infty J\ge L(0)-\sigma-\|\varepsilon\|_1`$, by Fubini. By Jensen the mean of $`v^3`$ over $`|x|=s\ge1`$ is at least $`e^{3L}\ge c\,s^{-3}`$ with $`c\gt 0`$. So $`\int_{|x|\gt 1}v^3\ge4\pi c\int_1^\infty\frac{ds}s=\infty`$. This contradicts $`\int\rho_v\le1`$. $`\square`$

The borderline case $`m=1`$ is included, because only $`\bar\varphi\ge0`$ was used.

**Proposition 8.** Every maximizer $`v`$ satisfies $`\int\rho_v\lt 2`$.

*Proof.* This is the weight method of Benguria and Lieb. Let $`\epsilon\gt 0`$, $`r=|x|`$, $`\omega(r)=\frac r{1+\epsilon r}`$, $`\zeta=\frac\omega r=\frac1{1+\epsilon r}`$. Note $`\omega'=\omega^2/r^2`$.

First, $`\int\nabla v\cdot\nabla(\omega v)\ge0`$. Indeed, for fixed direction and $`r\gt 0`$,

```math
r^2\nabla v\cdot\nabla(\omega v)\ge\omega r^2v_r^2+\omega^2vv_r=\omega r^2\Big(v_r+\frac{\omega v}{r^2}\Big)^2-\frac d{dr}\Big(\frac{\omega^2v^2}2\Big).
```

By Hardy, $`\int_0^\infty v^2dr\lt \infty`$ for almost every direction. So $`\liminf rv^2=0`$ at $`r\to0`$ and at $`r\to\infty`$, and since $`\omega^2\le r^2`$ and $`\omega\le1/\epsilon`$, the boundary terms vanish along suitable sequences. All integrals converge absolutely, since $`\omega\le1/\epsilon`$ and $`\omega^2v|v_r|\le\epsilon^{-1}\,\frac vr\,|v_r|\,r^2`$ with $`v/r,\ v_r\in L^2(\mathbb R^3)`$.

Second, $`\omega v`$ is a valid test function in Lemma 5. Take $`\chi_j`$ smooth with $`\chi_j=0`$ for $`|x|\lt 1/j`$ and $`|x|\gt 2j`$, $`\chi_j=1`$ for $`2/j\lt |x|\lt j`$, $`|\nabla\chi_j|\le c/|x|`$. The function $`\chi_j\omega v`$ is $`C^2`$ with compact support in $`\mathbb R^3\setminus\{0\}`$, so it can be used. By Hardy, $`\int|\nabla\chi_j|^2\omega^2v^2\le c^2\epsilon^{-2}\int_{\{\nabla\chi_j\ne0\}}v^2/|x|^2\to0`$, so the gradient side converges. On the other side the integrand is dominated: $`\int\rho_v\frac\omega{|x|}=\int\rho_v\zeta\le\max(1,\frac1\epsilon)\int\rho_v\min(1,\frac1{|x|})\lt \infty`$ by (E5), and $`\int\rho_vU\omega\le\frac2\epsilon D[\rho_v]\lt \infty`$. So the limit $`j\to\infty`$ is allowed.

Hence $`0\le\int\rho_v\varphi\,\omega`$. Put $`M_\epsilon=\int\rho_v\zeta\lt \infty`$. After symmetrization

```math
M_\epsilon\ge\frac12\iint\rho_v(x)\rho_v(y)\frac{\omega(x)+\omega(y)}{|x-y|}dxdy.\tag{3}
```

Since $`\omega(x)+\omega(y)=\zeta(x)|x|+\zeta(y)|y|\ge\min(\zeta(x),\zeta(y))(|x|+|y|)\ge\zeta(x)\zeta(y)|x-y|`$, (3) gives $`M_\epsilon\ge\frac12M_\epsilon^2`$, so $`M_\epsilon\le2`$. Let $`\epsilon\to0`$. Monotone convergence gives $`m=\int\rho_v\le2`$. Now (3) and Fatou give $`m\ge\frac12\iint\rho_v\rho_v\frac{|x|+|y|}{|x-y|}\gt \frac12m^2`$, because $`|x|+|y|\gt |x-y|`$ for almost all $`(x,y)`$. So $`m\lt 2`$. $`\square`$

**End of the proof of Theorem A.** Let maximizers $`v_n`$ with $`G[v_n]=1`$ satisfy $`\int\rho_{v_n}\to\nu`$. A subsequence converges weakly and a.e. to a maximizer $`v`$ (Lemma 3), and Fatou gives $`\int\rho_v\le\nu`$. So $`\nu`$ is attained. Propositions 7 and 8 give $`1\lt \nu\lt 2`$. $`\square`$

## 4. Existence of minimizers of the full functional

**Lemma 9.** For all $`\alpha,\lambda,Z\gt 0`$ and $`0\lt M\lt \infty`$, $`E_Z`$ has a minimizer on $`\{N[p]\le M\}`$.

*Proof.* For $`P\ge1`$ let $`w=(p-P)_+`$. Then $`\nabla w=\nabla F(p)/f(p)`$ on $`\{p\gt P\}`$, so $`f(P)^2G[w]\le\int|\nabla F(p)|^2`$. By Hardy, and by $`\|w\|_4^2\le\|w\|_3\|w\|_6`$,

```math
\int\frac{w^3}{|x|}\le\Big(\int\frac{w^2}{|x|^2}\Big)^{1/2}\|w\|_4^2\le2S^{1/2}\|w\|_3\,G[w]\le2S^{1/2}(M/c_0)^{1/3}G[w].
```

With $`p^3\le8w^3+8P^3`$ this gives $`Z\int\frac{\rho_p}{|x|}\le ZM+16\pi c_0P^3Z+16c_0ZS^{1/2}(M/c_0)^{1/3}G[w]`$. Since $`f(P)\to\infty`$, we can fix $`P`$ so that $`\alpha`$ times the last term is at most $`\frac\kappa2\int|\nabla F(p)|^2`$. So $`E_Z[p]\ge\frac\kappa2\int|\nabla F(p)|^2+\alpha D[\rho_p]-c(\alpha,\lambda,Z,M)`$.

Let $`p_n`$ be a minimizing sequence. Then $`F(p_n)`$ is bounded in $`D^{1,2}`$. A subsequence converges weakly in $`D^{1,2}`$ and a.e., and since $`F`$ is a homeomorphism of $`[0,\infty)`$, $`p_n\to p`$ a.e. with $`F(p)`$ the weak limit. The gradient term is weakly lower semicontinuous. The terms with $`\tau`$ and $`D`$ and the electron number are lower semicontinuous by Fatou. For the nuclear term, $`w_n=(p_n-P)_+`$ is bounded in $`L^6`$, so $`p_n^3`$ is bounded in $`L^2(B_R)`$ for each $`R`$ and converges weakly there to $`p^3`$. Since $`1/|x|\in L^2(B_R)`$, $`\int_{B_R}\rho_{p_n}/|x|\to\int_{B_R}\rho_p/|x|`$. The part $`|x|\gt R`$ is at most $`M/R`$. So the nuclear term converges, and $`E_Z[p]\le\liminf E_Z[p_n]`$, $`N[p]\le M`$. Finally $`p\in L^3`$ and $`(p-P)_+\in L^6`$ give $`p\in L^4`$. So $`p`$ is in the class. $`\square`$

*Remark (free minimizers).* By [CS, Theorem 3] every minimizer on $`\{N\le M\}`$ has $`N\lt 2.56Z`$. So for $`M\ge2.56Z`$ the infimum over $`\{N\le M\}`$ does not depend on $`M`$, and a minimizer on $`\{N\le2.56Z\}`$ minimizes $`E_Z`$ over the whole class. This is the only place where a cited theorem is needed for existence. Corollary C holds without it for the relaxed minimizers, for example with $`M=2Z`$.

## 5. Proof of Theorem B

Write $`t=\alpha^3Z^2`$. We drop the index $`n`$ when possible. All limits are for $`n\to\infty`$. Since $`\alpha^2Z^{4/3}=t^{2/3}`$,

```math
\Lambda=\frac{\alpha Z^{4/3}I}\kappa=\frac{8\pi^2I}3\,\frac{t^{2/3}}{\alpha\lambda}\ge\frac{8\pi^2I}{3\Gamma}t^{2/3}\to\infty.\tag{4}
```

**Scaling.** For $`r\gt 0`$ write $`p(x)=\frac{Z^{1/3}}ru(\frac xr)`$. Then $`N[p]=Z\int\rho_u`$, $`\int|\nabla p|^2=\frac{Z^{2/3}}rG[u]`$ and

```math
W[p]:=Z\int\frac{\rho_p}{|x|}-D[\rho_p]=\frac{Z^2}r\,C[u].
```

Note $`\kappa\Lambda Z^{2/3}=\alpha Z^2I`$.

**Step 1, upper bound on the energy.** Fix $`\delta\in(0,\frac12)`$ and $`\delta'=\delta/2`$. Let $`u_0`$ be the function of Lemma 4 for $`\eta=\delta'/4`$ and a maximizer of $`I`$. It depends only on $`\delta`$. By Proposition 8, $`\int\rho_{u_0}\lt 2`$. Define $`r_*`$ by $`\frac{Z^{1/3}}{r_*}=q_*:=\exp(\frac{1-\delta'}2\Lambda)`$ and $`p_*(x)=q_*u_0(x/r_*)`$. Then $`N[p_*]\lt 2Z\le M`$, and $`p_*`$ is in the class since it is bounded with compact support and $`f`$ is bounded on bounded sets. By (E2), with $`b=\max(1,\|u_0\|_\infty)`$, $`f(p_*)^2\le1+2\log(3bq_*)=(1-\delta')\Lambda+c_\delta`$. By (E3), $`\frac1{8\pi^2}\int\tau(p_*)\le\frac{Z^{4/3}}{4\pi^2r_*}\int u_0^4`$, and $`\frac{Z^{4/3}}{\alpha Z^2}=t^{-1/3}`$. So

```math
E_Z[p]\le E_Z[p_*]\le\frac{\alpha Z^2}{r_*}\Big[I\,G[u_0]\Big(1-\delta'+\frac{c_\delta}\Lambda\Big)-C[u_0]+\frac{t^{-1/3}}{4\pi^2}\int u_0^4\Big].
```

Since $`C[u_0]\ge(1-\frac{\delta'}4)I\,G[u_0]`$, the bracket is at most $`-\frac{\delta'}2I\,G[u_0]=:-a_\delta\lt 0`$ for large $`n`$. The kinetic terms are nonnegative, so

```math
W[p]\ge-\frac{E_Z[p]}\alpha\ge a_\delta\frac{Z^2}{r_*}.\tag{5}
```

**Step 2, normalization.** Let $`r=Z^2/W[p]`$, and define $`u`$ by $`p(x)=\frac{Z^{1/3}}ru(\frac xr)`$. Then $`C[u]=1`$. By (5), $`q:=\frac{Z^{1/3}}r\ge a_\delta q_*`$. Note that $`r`$ and $`u`$ do not depend on $`\delta`$. ($`G[u]`$ may be infinite, since $`f`$ vanishes at $`0`$. It is not used.)

**Step 3, truncation.** Let $`P=\exp(\frac{1-\delta}2\Lambda)`$, $`w=(p-P)_+`$, $`e=P/q`$ and $`v=(u-e)_+`$. The function $`w`$ is a Lipschitz function of $`F(p)`$ that vanishes at $`0`$, because $`f\ge f(P)\gt 0`$ on $`\{p\gt P\}`$. So $`w\in D^{1,2}`$. Also $`w`$ and $`v`$ are related by the same scaling, and

```math
e\le a_\delta^{-1}\exp\Big(-\frac{\delta-\delta'}2\Lambda\Big)\to0.
```

On $`\{p\gt P\}`$, (E1) gives $`f(p)^2\ge2\log P=(1-\delta)\Lambda`$. Since $`E_Z[p]\le0`$,

```math
\kappa(1-\delta)\Lambda\,G[w]\le\kappa\int|\nabla F(p)|^2\le\alpha W[p]=\frac{\alpha Z^2}r,
```

and $`\kappa\Lambda G[w]=\frac{\alpha Z^2}rI\,G[v]`$. Hence

```math
G[v]\le\frac1{(1-\delta)I}.\tag{6}
```

**Step 4, $`\liminf C[v]\ge1`$.** For $`\eta\gt 0`$ we have $`u^3\le(1+\eta)^3v^3+(1+\frac1\eta)^3e^3`$: this is clear for $`u\le e`$, and otherwise $`u=v+e`$ is at most $`(1+\eta)v`$ if $`e\le\eta v`$ and at most $`(1+\frac1\eta)e`$ if not.

Bounds. By (1) with $`R=1`$, $`\theta=\frac12`$, and $`\eta=1`$: $`1=C[u]\le\int_{|x|\lt 1}\frac{\rho_u}{|x|}-\frac12D[\rho_u]+1`$. So $`D[\rho_u]\le2\int_{|x|\lt 1}\frac{\rho_u}{|x|}\le16c_0\int_{|x|\lt 1}\frac{v^3}{|x|}+32\pi c_0e^3`$. By (E7) and (6) this is bounded uniformly in $`n`$. Since $`v\le u`$, $`D[\rho_v]`$ is bounded, and by (E5) and (E7) $`A[v]`$ is bounded. So $`v\in X`$.

Now apply (1) with $`R\ge1`$, $`\theta=R^{-1/2}`$ and the splitting with $`\eta\gt 0`$, and use $`D[\rho_v]\le D[\rho_u]`$:

```math
1=C[u]\le C[v]+\big((1+\eta)^3-1\big)A[v]+R^{-1/2}D[\rho_v]+\tfrac12R^{-1/2}+2\pi c_0R^2\Big(1+\frac1\eta\Big)^3e^3.
```

Let $`n\to\infty`$, then $`R\to\infty`$, then $`\eta\to0`$. This gives $`\liminf_nC[v]\ge1`$ for each fixed $`\delta`$.

**Step 5, passage to a maximizer.** Pass first to a subsequence along which $`N_n/Z_n`$ converges to its lower limit. By a diagonal choice there are $`\delta_n\to0`$ so slowly that $`v_n`$, the function $`v`$ of Step 3 for $`p_n`$ and $`\delta=\delta_n`$, satisfies $`\liminf C[v_n]\ge1`$ and $`\limsup G[v_n]\le\frac1I`$. A further subsequence converges weakly in $`D^{1,2}`$ and a.e. to some $`v_\infty`$. By Lemma 2, $`C[v_\infty]\ge1`$ and $`G[v_\infty]\le\frac1I`$. Since $`C[v_\infty]\le I\,G[v_\infty]\le1`$, $`v_\infty`$ is a maximizer. With $`v_n\le u_n`$ and Fatou,

```math
\liminf\frac{N_n}{Z_n}=\liminf\int\rho_{u_n}\ge\liminf\int\rho_{v_n}\ge\int\rho_{v_\infty}\ge\nu\gt 1.\qquad\square
```

**Proof of Corollary C.** At fixed $`\alpha,\lambda`$ take $`\Gamma=\alpha\lambda`$. If the first statement failed for some $`\epsilon`$, there would be $`Z_n\to\infty`$ and admissible minimizers with $`N_n\lt (\nu-\epsilon)Z_n`$. Here $`\alpha^3Z_n^2\to\infty`$, which contradicts Theorem B. $`\square`$

## 6. Proof of Theorem D

*Lower bound on $`-E`$.* By Step 1, for each $`\delta`$ and large $`n`$, $`-E_Z[p]\ge a_\delta\alpha Z^2/r_*=a_\delta\,\alpha Z^{5/3}\exp(\frac{1-\delta'}2\Lambda)`$.

*Upper bound on $`-E`$.* $`-E_Z[p]\le\alpha W[p]=\alpha Z^2/r=\alpha Z^{5/3}q`$. We show $`\limsup\frac{\log q}\Lambda\le\frac12`$. Suppose $`q\ge\exp(\frac{1+2\delta}2\Lambda)`$ along a subsequence, for some $`\delta\gt 0`$. Take $`P=\exp(\frac{1+\delta}2\Lambda)`$ in Step 3. Then $`e=P/q\to0`$, and the argument for (6) gives $`(1+\delta)I\,G[v]\le1`$. Step 4 used only a bound on $`G[v]`$ and $`e\to0`$, so $`\liminf C[v]\ge1`$. But $`C[v]\le I\,G[v]\le\frac1{1+\delta}\lt 1`$. This is a contradiction. Both bounds together give the claim. At fixed $`\alpha,\lambda`$ the factor $`\alpha Z^{5/3}`$ only contributes $`O(\log Z)`$ to the logarithm. $`\square`$

## 7. Numerical illustration (not used in the proof)

*Core problem.* The radial Euler equations of Section 2 were solved with the unknown $`k`$. The result is $`I\approx0.040038`$, $`k\approx1.26530`$ and electron number $`\approx1.4523`$ per unit nuclear charge. If the maximizers are radial and this solution is the only one, then $`\nu\approx1.452`$. This is not proved. The proved statement is $`1\lt \nu\lt 2`$. A maximizer satisfies $`A=4D`$ and $`I\,G=3D`$ (derivatives along $`su`$ and along $`u(\cdot/s)`$), and the numerical solution does so to about $`10^{-5}`$.

*Full model at the physical constants $`\alpha=1/137`$, $`\lambda=1/9`$ (so $`\alpha\lambda=1/1233`$).* Radial solutions of the Euler equation with chemical potential zero:

| Z | alpha^3 Z^2 | excess Q | Q/Z |
|---|---|---|---|
| 500 | 0.097 | 0.0128 | 0.00003 |
| 1600 | 0.996 | 0.0122 | 0.00001 |
| 2000 | 1.56 | 0.0119 | 0.00001 |
| 2500 | 2.43 | 0.68 | 0.0003 |
| 3000 | 3.50 | 64.1 | 0.0214 |
| 5000 | 9.72 | 504 | 0.101 |
| 10000 | 38.9 | 2073 | 0.207 |
| 20000 | 156 | 5778 | 0.289 |
| 50000 | 972 | 17992 | 0.360 |

All values are rounded to nearest. They are critical points found by continuation. It is not certified that they are the minimizers. They show how the small excess of [BS] turns into linear growth when $`\alpha^3Z^2`$ passes a number of order one.

## 8. What stays open

- The exact value of $`\nu`$, and whether maximizers of $`C/G`$ are radial or unique.
- Whether $`N_Z/Z`$ converges to $`\nu`$.
- The optimal threshold for $`\alpha^3Z^2`$ below which a charge-independent bound holds.
- The size of the excess for $`K\ge2`$ nuclei. The question asks for one bound for all $`K`$, and $`K=1`$ already excludes it.

## References

- [BS] R. Benguria, H. Siedentop, Excess charge in the Engel-Dreizler model of atoms and molecules, arXiv:2611.14497.
- [CS] H. Chen, H. Siedentop, arXiv:1912.00205, Theorems 1 to 3.
- The weight method in Proposition 8 and the idea of a linear excess through a limit model go back to Benguria and Lieb (bosonic atoms, as reported in P. T. Nam, arXiv:2206.15393, Theorem 8). The contradiction at mass $`Z`$ for nonrelativistic Thomas-Fermi-Weizsäcker atoms is Lemma 13 of Benguria, Brezis and Lieb, Commun. Math. Phys. 79 (1981) 167-180. There the minimizer is radial, the mean of the potential is bounded below as in Step 1 of Proposition 7, and a comparison function finishes the proof.
- *On the method of Proposition 7.* Averaging $`\log v`$ over spheres and using Jensen's inequality is a known device, and we do not claim it as new. We recall that it is used for nonradial Thomas-Fermi-Weizsäcker molecules in E. H. Lieb's review, Rev. Mod. Phys. 53 (1981) 603-641. We could not open that text, so this attribution is from memory and not checked. There the equation is linear in $`\psi`$ for a given potential, so the average of the potential enters directly. Here the equation contains $`v\varphi`$. The new points are the control of the cross term by the Poincaré inequality on spheres, the integrability of the error $`\varepsilon`$, and the Riccati comparison.
