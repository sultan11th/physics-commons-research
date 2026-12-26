# Spherical diffusion encoding pays an unavoidable inverse-order penalty

## 0. Statement

Throughout $`n\ge0`$ is the nulling order and $`N=n+2`$. A waveform is a measurable $`g:[0,1]\to\mathbb R^3`$ with $`|g|\le1`$ a.e. and $`\int_0^1t^jg\,dt=0`$ for $`0\le j\le n`$. We write $`q(t)=\int_0^tg`$, $`B=\int_0^1qq^{\mathsf T}dt`$, $`\kappa=4\operatorname{tr}B`$. $`F_n`$ is the maximum of $`\kappa`$. $`S_n`$ is the maximum under the extra condition $`B=(\operatorname{tr}B)I/3`$. For $`0\lt \beta\le1/3`$ let $`S_n^\beta`$ be the supremum of $`\kappa`$ over waveforms with $`\lambda_{\min}(B)\ge\beta\operatorname{tr}B`$. An isotropic $`B`$ satisfies this with $`\beta=1/3`$, and $`\lambda_{\min}(B)\ge\frac13\operatorname{tr}B`$ forces isotropy, so $`S_n=S_n^{1/3}`$.

**Theorem 1 (every $`n\ge0`$).** The free problem equals its convex relaxation (Section 2), and every free maximiser takes values in a fixed plane through the origin.

**Theorem 2 (every $`n\ge0`$, every $`\beta`$).** $`F_n-S_n^\beta\ge\frac{9\beta^4}{16}\,(S_n^\beta)^4/F_n`$. In particular $`F_n-S_n\ge S_n^4/(144F_n)`$, so $`S_n\lt F_n`$ for every $`n`$.

**Theorem 3 (answer to the question: yes).** For every $`\beta\in(0,1/3]`$

```math
\liminf_{n\to\infty}N\left(1-\frac{S_n^\beta}{F_n}\right)\gt 0 .
```

The case $`\beta=1/3`$ is the question. Equivalently $`F_n-S_n\ge c/N^3`$ for some $`c\gt 0`$ and all large $`n`$.

The constant in Theorem 3 comes from a compactness argument and is not computed. $`C`$ denotes constants that do not depend on $`N`$ or on the waveform. They may depend on $`\beta`$ and on a fixed point $`\zeta_0`$ where one is present, and may change from line to line.

**What is taken from earlier work.** The frequency gap, the energy formula, the splitting of the loss and the logarithmic planar carrier (parts of Sections 5, 6 and 8) follow the proposal of this problem (Zhang and Cui, repository `DelicateNorman/spherical-encoding`, commit 0ca7a8f5, `proof.md`, Sections 3 to 12). They are proved again here so that the text is complete. The convex relaxation with a multiplier is standard. Sections 3, 4, 7, 9, 10 and the Green remainder in Section 6 are new.

## 1. Scalar gap functions

Let $`\mathcal G_n`$ be the real Hilbert space of scalar $`g\in L^2(0,1)`$ with $`\int t^jg=0`$ for $`0\le j\le n`$. Let $`Jg(t)=\int_0^tg`$ and

```math
Q(g_1,g_2)=\int_0^1 Jg_1\,Jg_2\,dt,\qquad Q(g)=Q(g,g).
```

Norms without index are $`L^2(0,1)`$ norms. For $`g\in\mathcal G_n`$ and $`1\le k\le n+1`$ we have $`J^kg(1)=\int_0^1\frac{(1-s)^{k-1}}{(k-1)!}g(s)\,ds=0`$, and $`J^kg(0)=0`$.

**Lemma 1.** For $`n\ge2`$ and $`g\in\mathcal G_n`$: $`\|Jg\|\le\frac{\|g\|}{2n+1}`$, $`\|J^2g\|\le\frac{\|g\|}{(2n+1)(2n-1)}`$, $`\|J^3g\|\le\frac{\|g\|}{(2n+1)(2n-1)(2n-3)}`$. So $`\|J^kg\|\le CN^{-k}\|g\|`$ for $`k\le3`$.

*Proof.* Let $`P_m`$ be the Legendre polynomials moved to $`[0,1]`$ and $`p_m=\sqrt{2m+1}P_m`$, which are orthonormal. From $`(2m+1)P_m=\frac12(P_{m+1}-P_{m-1})'`$ (derivative in $`t`$) and $`P_{m+1}(0)=P_{m-1}(0)`$ we get, for $`m\ge1`$,

```math
Jp_m=\frac{1}{2\sqrt{2m+1}}\left(\frac{p_{m+1}}{\sqrt{2m+3}}-\frac{p_{m-1}}{\sqrt{2m-1}}\right).
```

A function in $`\mathcal G_n`$ is a sum over $`m\ge n+1`$. Both coefficients are at most $`\frac1{2(2m-1)}\le\frac1{2(2n+1)}`$, and $`J`$ is a sum of two weighted shifts. This gives the first bound. Since $`Jg`$ is a sum over $`m\ge n`$, it lies in $`\mathcal G_{n-1}`$, and the bound can be repeated. $`\square`$

## 2. The convex relaxation and its multiplier

Let $`K=J^*J`$ on $`\mathcal G_n`$, that is $`\langle Kg,g\rangle=Q(g)`$. It is compact and nonnegative. For a nonnegative trace class operator $`X=\sum_i\mu_i\,\varphi_i\otimes\varphi_i`$ on $`\mathcal G_n`$ (orthonormal $`\varphi_i`$, $`\mu_i\gt 0`$) let $`\rho_X=\sum_i\mu_i\varphi_i^2\in L^1(0,1)`$, so $`\int\rho_X=\operatorname{tr}X`$. Call $`X`$ feasible if $`\rho_X\le1`$ a.e., and let

```math
D_n=\sup\{\operatorname{tr}(KX):X\text{ feasible}\}.
```

A waveform $`g`$ gives the feasible $`X=\sum_{i=1}^3g_i\otimes g_i`$ with $`\operatorname{tr}(KX)=\operatorname{tr}B`$. So $`F_n\le4D_n`$.

**Lemma 2.** (a) The supremum $`D_n`$ is attained. (b) For every $`\varepsilon\gt 0`$ there is a bounded $`\lambda\ge0`$ on $`[0,1]`$ with

```math
\int_0^1\lambda\,dt\le D_n+\varepsilon,\qquad R(g):=\int_0^1\lambda g^2\,dt-Q(g)\ge0\quad\text{for all }g\in\mathcal G_n .
```

*Proof.* Let $`\mathcal X`$ be the set of nonnegative $`X`$ with $`\operatorname{tr}X\le1`$. It contains all feasible $`X`$. It is convex and weak-* compact, because the trace class is the dual of the compact operators. Let $`\Lambda`$ be the convex cone of nonnegative $`\lambda\in L^\infty`$ with the norm topology, and

```math
\Phi(X,\lambda)=\operatorname{tr}(KX)+\int\lambda(1-\rho_X)\,dt .
```

The first term is weak-* continuous in $`X`$ since $`K`$ is compact. We have $`\int\lambda\rho_X=\operatorname{tr}(M_\lambda X)`$, where $`M_\lambda\ge0`$ is the compression to $`\mathcal G_n`$ of multiplication by $`\lambda`$. With finite rank projections $`\Pi_k\uparrow I`$ this is the supremum over $`k`$ of the weak-* continuous functions $`\operatorname{tr}(M_\lambda^{1/2}\Pi_kM_\lambda^{1/2}X)`$, so it is lower semicontinuous. Hence $`\Phi`$ is affine and upper semicontinuous in $`X`$, and affine and continuous in $`\lambda`$. Sion's minimax theorem gives

```math
\max_{X}\inf_{\lambda}\Phi=\inf_{\lambda}\max_X\Phi .
```

If $`\rho_X\gt 1`$ on a set of positive measure, large multiples of its indicator show $`\inf_\lambda\Phi=-\infty`$. Otherwise the infimum is $`\operatorname{tr}(KX)`$, taken at $`\lambda=0`$. So the left side is $`D_n`$, and it is attained. On the right side, $`\max_X\operatorname{tr}((K-M_\lambda)X)=\theta(\lambda)`$, where $`\theta(\lambda)\ge0`$ is the larger of $`0`$ and the top of the spectrum of $`K-M_\lambda`$. Choose $`\lambda_0\in\Lambda`$ with $`\int\lambda_0+\theta(\lambda_0)\le D_n+\varepsilon`$ and put $`\lambda=\lambda_0+\theta(\lambda_0)`$. Then $`\int\lambda\le D_n+\varepsilon`$ and $`M_\lambda-K\ge0`$. $`\square`$

$`R(\cdot,\cdot)`$ denotes the symmetric bilinear form of $`R`$. As $`R\ge0`$, Cauchy-Schwarz gives $`|R(a,b)|\le R(a)^{1/2}R(b)^{1/2}`$, and $`R^{1/2}`$ satisfies the triangle inequality.

## 3. The surgery identity and Theorems 1 and 2

**Lemma 3.** Let $`u\in\mathcal G_{n+2}`$ and $`r=J^2u`$. Then $`tu,t^2u\in\mathcal G_n`$ and

```math
Q(tu)-Q(u,t^2u)=3\int_0^1r^2\,dt .
```

*Proof.* The first claim is clear. Put $`q=Ju=r'`$ and $`p=Jr`$. Integration by parts gives $`J(tu)=tq-r`$ and $`J(t^2u)=t^2q-2J(tq)=t^2q-2tr+2p`$. Hence

```math
Q(tu)-Q(u,t^2u)=\int(tq-r)^2-q(t^2q-2tr+2p)=\int r^2-2\int qp .
```

Since $`r(0)=r(1)=0`$, $`\int qp=\int r'p=-\int rp'=-\int r^2`$. $`\square`$

**Corollary 4.** Let $`\lambda,R`$ be as in Lemma 2 and $`u\in\mathcal G_{n+2}`$. Then

```math
3\|J^2u\|^2\le R(u)^{1/2}\left(\int\lambda u^2\,dt\right)^{1/2}.
```

*Proof.* The functions $`u\cdot t^2u`$ and $`(tu)^2`$ coincide, so the $`\lambda`$ terms cancel and $`R(u,t^2u)-R(tu)=Q(tu)-Q(u,t^2u)=3\|J^2u\|^2`$. Now $`R(tu)\ge0`$ and $`R(u,t^2u)\le R(u)^{1/2}R(t^2u)^{1/2}`$ with $`R(t^2u)\le\int\lambda t^4u^2\le\int\lambda u^2`$. $`\square`$

**Proof of Theorem 1.** Let $`X=\sum\mu_i\varphi_i\otimes\varphi_i`$ be a maximiser for $`D_n`$. Suppose its rank is at least three. The two linear conditions $`\int t^{n+1}u=\int t^{n+2}u=0`$ on the span of $`\varphi_1,\varphi_2,\varphi_3`$ have a solution $`u=\sum_{i\le3}c_i\varphi_i\in\mathcal G_{n+2}`$ with $`\sum c_i^2=1`$. For $`\varepsilon\gt 0`$ take $`\lambda=\lambda_\varepsilon`$ from Lemma 2. Then

```math
\sum_i\mu_iR(\varphi_i)=\int\lambda\rho_X-\operatorname{tr}(KX)\le\int\lambda-D_n\le\varepsilon .
```

So $`R(\varphi_i)\le\varepsilon/\mu_i`$, and $`R(u)\le C_X\varepsilon`$ with $`C_X=3/\min(\mu_1,\mu_2,\mu_3)`$. Also $`\int\lambda u^2=R(u)+Q(u)\le C_X\varepsilon+\|K\|`$. By Corollary 4, $`3\|J^2u\|^2\le(C_X\varepsilon)^{1/2}(C_X\varepsilon+\|K\|)^{1/2}`$ for every $`\varepsilon\gt 0`$. Hence $`J^2u=0`$ and $`u=0`$, a contradiction. So $`X`$ has rank at most two.

Consequently $`g=(\sqrt{\mu_1}\varphi_1,\sqrt{\mu_2}\varphi_2,0)`$ (with a missing term replaced by $`0`$) is a waveform with $`|g|^2=\rho_X\le1`$ and $`\operatorname{tr}B=D_n`$. So $`F_n=4D_n`$. If $`g`$ is any free maximiser, then $`\sum g_i\otimes g_i`$ is a maximiser for $`D_n`$, so $`g_1,g_2,g_3`$ span a space of dimension at most two. Some unit vector $`e`$ has $`e\cdot g=0`$ a.e., and $`g`$ stays in the plane $`e^\perp`$. $`\square`$

**Proof of Theorem 2.** Let $`g`$ be a waveform with $`\lambda_{\min}(B)\ge\beta\operatorname{tr}B`$, and put $`s=4\operatorname{tr}B`$ and $`\delta=(F_n-s)/4\ge0`$. Take $`\lambda`$ from Lemma 2. By Theorem 1, $`\int\lambda\le F_n/4+\varepsilon`$. For orthonormal axes

```math
\sum_{i=1}^3R(g_i)=\int\lambda|g|^2-\operatorname{tr}B\le\delta+\varepsilon. \tag{3.1}
```

All terms are nonnegative, so $`R(c\cdot g)\le\delta+\varepsilon`$ for every unit vector $`c`$. Choose a unit $`c\in\mathbb R^3`$ with $`\int t^{n+1}c\cdot g=\int t^{n+2}c\cdot g=0`$ (two equations, three unknowns) and let $`u=c\cdot g\in\mathcal G_{n+2}`$. Then $`|u|\le1`$ and $`Q(u)=c^{\mathsf T}Bc\ge\beta s/4`$. With $`r=J^2u`$, $`Q(u)=\int(r')^2=-\int ru\le\|r\|`$, so $`\|r\|^2\ge\beta^2s^2/16`$. Corollary 4 and $`\int\lambda u^2\le\int\lambda`$ give $`\frac{3\beta^2s^2}{16}\le(\delta+\varepsilon)^{1/2}(F_n/4+\varepsilon)^{1/2}`$. Let $`\varepsilon\to0`$. Then $`\frac{3\beta^2s^2}{16}\le\frac14\sqrt{(F_n-s)F_n}`$, that is $`F_n-s\ge\frac{9\beta^4}{16}\frac{s^4}{F_n}`$. Take $`s\to S_n^\beta`$. For $`\beta=1/3`$ the factor is $`\frac{9}{16\cdot81}=\frac1{144}`$. $`S_n\gt 0`$ for every $`n`$ (three waveforms on orthogonal axes with disjoint time supports, suitably scaled, are feasible: each $`q_i`$ is supported in its own interval, so $`B`$ is diagonal), so $`S_n\lt F_n`$. $`\square`$

## 4. Surgery and commutator with a pole at a general point

Let $`\zeta_0`$ be in the open upper half plane $`\mathbb H`$. For $`u\in L^2(0,1)`$ put $`\hat u(\zeta)=\int_0^1\frac{u(t)}{t-\zeta}dt`$, analytic off $`[0,1]`$, and

```math
\mathcal B(t)=\frac{t-\zeta_0}{t-\bar\zeta_0},\qquad|\mathcal B(t)|=1\ (t\in\mathbb R),\qquad \mathcal B'(t)=\frac{\zeta_0-\bar\zeta_0}{(t-\bar\zeta_0)^2}.
```

**Lemma 5.** Let $`u\in\mathcal G_n`$ be real with $`\hat u(\zeta_0)=0`$. Then $`u\mathcal B`$ and $`u\bar{\mathcal B}`$ satisfy the same moment conditions, so $`u\operatorname{Re}\mathcal B,\ u\operatorname{Im}\mathcal B\in\mathcal G_n`$. Moreover $`(u\bar{\mathcal B})^\wedge(\zeta_0)=(\zeta_0-\bar\zeta_0)\hat u'(\zeta_0)`$ and $`(u\mathcal B)^\wedge(\zeta_0)=0`$.

*Proof.* $`u\bar{\mathcal B}=u+(\zeta_0-\bar\zeta_0)\frac{u}{t-\zeta_0}`$. For $`0\le j\le n`$ the quotient $`(t^j-\zeta_0^j)/(t-\zeta_0)`$ is a polynomial of degree less than $`n+1`$, so $`\int\frac{t^ju}{t-\zeta_0}=\zeta_0^j\hat u(\zeta_0)=0`$. Since $`u`$ is real, $`u\mathcal B`$ is the conjugate. From $`\frac1{(t-\zeta_0)(t-\zeta)}=\frac1{\zeta-\zeta_0}\left(\frac1{t-\zeta}-\frac1{t-\zeta_0}\right)`$ the transform of $`\frac u{t-\zeta_0}`$ at $`\zeta`$ is $`\frac{\hat u(\zeta)}{\zeta-\zeta_0}`$. It tends to $`\hat u'(\zeta_0)`$ at $`\zeta_0`$, and at $`\bar\zeta_0`$ it equals $`\hat u(\bar\zeta_0)/(\bar\zeta_0-\zeta_0)=0`$. This gives the first value and $`(u\bar{\mathcal B})^\wedge(\bar\zeta_0)=0`$. Conjugation gives $`(u\mathcal B)^\wedge(\zeta_0)=0`$. $`\square`$

**Lemma 6.** Let $`n\ge2`$, $`\rho_1=\operatorname{Re}\mathcal B`$, $`\rho_2=\operatorname{Im}\mathcal B`$, and $`u`$ as in Lemma 5. Then

```math
\left|Q(\rho_1u)+Q(\rho_2u)-Q(u)\right|\le CN^{-4}\|u\|^2,\qquad R(\rho_iu)\le R(u)+CN^{-4}\|u\|^2 .
```

*Proof.* Let $`q=Ju`$, $`U=J^2u`$. Then $`J(\rho_iu)=\rho_iq-r_i`$ with $`r_i=J(\rho_i'q)=\rho_i'U-J(\rho_i''U)`$, so $`\|r_i\|\le CN^{-2}\|u\|`$. Because $`\rho_1^2+\rho_2^2=1`$,

```math
\sum_iQ(\rho_iu)-Q(u)=\sum_i\int\left(r_i^2-2\rho_iqr_i\right).
```

As $`q=U'`$ and $`U(0)=U(1)=0`$, $`-2\int\rho_iqr_i=2\int U(\rho_i'r_i+\rho_i\rho_i'q)`$. The last terms cancel in the sum since $`\sum\rho_i\rho_i'=0`$. So the sum is $`\sum_i\int(r_i^2+2U\rho_i'r_i)=O(N^{-4})\|u\|^2`$. Finally $`\sum_i(\rho_iu)^2=u^2`$ gives $`\sum_iR(\rho_iu)=R(u)-\left(\sum_iQ(\rho_iu)-Q(u)\right)`$, and both terms on the left are nonnegative. $`\square`$

**Lemma 7.** Let $`n\ge2`$, let $`\chi`$ be real and smooth on $`[0,1]`$, and let $`u,\alpha,\chi u,\chi\alpha\in\mathcal G_n`$. Then

```math
R(u,\chi\alpha)-R(\alpha,\chi u)=Q(\alpha,\chi u)-Q(u,\chi\alpha),
```

```math
Q(u,\chi\alpha)-Q(\alpha,\chi u)=2\int_0^1\chi'\,J\alpha\,J^2u\,dt+O(N^{-4})\|u\|\|\alpha\| .
```

*Proof.* The first line holds because $`\lambda\,u\,\chi\alpha=\lambda\,\alpha\,\chi u`$. For the second, write $`q_u=Ju`$, $`U_u=J^2u`$ and the same for $`\alpha`$. As $`J(\chi\alpha)=\chi q_\alpha-J(\chi'q_\alpha)`$, the difference is $`\int q_\alpha J(\chi'q_u)-q_uJ(\chi'q_\alpha)`$. Here $`J(\chi'q_u)=\chi'U_u-J(\chi''U_u)`$ and $`J(\chi''U_u)=\chi''J^3u-J(\chi'''J^3u)`$ has norm $`O(N^{-3})\|u\|`$ by Lemma 1. So the difference is $`\int\chi'(q_\alpha U_u-q_uU_\alpha)+O(N^{-4})\|u\|\|\alpha\|`$. Integration by parts gives $`-\int\chi'U_u'U_\alpha=\int\chi'U_uq_\alpha+\int\chi''U_uU_\alpha`$, and the last integral is $`O(N^{-4})\|u\|\|\alpha\|`$. $`\square`$

## 5. Angular variable and energy

Put $`t=(1-\cos\theta)/2`$ and extend $`G(\theta)=g(t)`$ to an odd function on the circle. Let $`z=e^{i\theta}`$. The functions $`\sin\theta\,p(\cos\theta)`$ with $`\deg p\le n`$ span $`\sin k\theta`$, $`1\le k\le n+1`$, and $`dt=\frac12\sin\theta\,d\theta`$. So the moment conditions say

```math
G=\sum_{k\ge N}v_k\sin k\theta=\operatorname{Im}(z^Nf),\qquad f(z)=\sum_{j\ge0}v_{N+j}z^j,\quad v_k\in\mathbb R^3. \tag{5.1}
```

$`\langle\cdot\rangle`$ is the normalised integral over the circle and $`\|f\|^2=\langle|f|^2\rangle=\sum|v_k|^2=2\langle|G|^2\rangle\le2`$. A dot between complex vectors is the bilinear product. The coefficients are real, so $`f(\bar z)=\overline{f(z)}`$. Lemma 8 is also needed under the weaker bound $`|G|\le2`$, where only the constants change. Everywhere else $`|G|\le1`$.

Let $`y=|\sin\theta|`$, $`w=y^3`$, $`s_0=\langle w\rangle=\frac4{3\pi}`$, $`D(z)=((1-z^2)/2)^{3/2}`$ (branch positive at $`0`$), $`A=Df`$. On the circle $`|D|^2=w`$. $`D^2`$ is a polynomial of degree six, and the Taylor coefficients satisfy $`|D_j|\le C(1+j)^{-5/2}`$. $`T`$ multiplies the $`j`$-th Taylor coefficient by $`N/(N+j)`$.

**Lemma 8.** Uniformly over waveforms (also with $`|G|\le2`$)

```math
N^2\operatorname{tr}B=\frac\pi{16}\|TA\|^2+O(N^{-1}),\qquad \|A\|^2=2\langle w|G|^2\rangle+O(N^{-3}).
```

In $`L^2((0,\pi),d\theta)`$, for each scalar component,

```math
Jg=-\frac{\sin\theta}{2N}\operatorname{Re}(z^NTf)+O(N^{-2}),\qquad J^2g=-\frac{\sin^2\theta}{4N^2}\operatorname{Im}(z^NT^2f)+O(N^{-3}). \tag{5.2}
```

Also $`\|D\,Tf-T(Df)\|\le C/N`$.

*Proof.* For $`k\ge2`$, $`J\sin k\theta=\frac14\left(\frac{\sin(k-1)\theta}{k-1}-\frac{\sin(k+1)\theta}{k+1}\right)`$. Replacing both denominators by $`k`$ gives $`-\frac1{2k}\sin\theta\cos k\theta`$, and the change in each coefficient is $`O(k^{-2})`$. Only two shifts occur, so Parseval bounds the total change by $`O(N^{-2})`$. This is the first formula in (5.2). Applying $`J`$ twice, and replacing all denominators by $`k^2`$ with change $`O(k^{-3})`$, gives $`\frac1{16k^2}(\sin(k-2)\theta-2\sin k\theta+\sin(k+2)\theta)=-\frac{\sin^2\theta}{4k^2}\sin k\theta`$. This is the second.

The commutator $`DT-TD`$ has entries $`D_i\left(\frac N{N+j-i}-\frac N{N+j}\right)`$, bounded by $`|D_i|\,i/N`$, so its norm is at most $`N^{-1}\sum_ii|D_i|\le C/N`$.

By (5.2) and $`dt=\frac12\sin\theta d\theta`$, $`\operatorname{tr}B=\frac1{8N^2}\int_0^\pi\sin^3\theta\,|\operatorname{Re}(z^NTf)|^2d\theta+O(N^{-3})`$, and $`|\operatorname{Re}(z^NTf)|^2=\frac12|Tf|^2+\frac12\operatorname{Re}(z^{2N}Tf\cdot Tf)`$. The Fourier coefficients of $`w`$ are $`O((1+|j|)^{-4})`$ and the Taylor coefficients of $`Tf\cdot Tf`$ are bounded by $`\|f\|^2`$. So the oscillating part contributes at most $`C\sum_{m\ge2N}m^{-4}=O(N^{-3})`$ to the integral. Hence $`\operatorname{tr}B=\frac{\pi}{16N^2}\|D\,Tf\|^2+O(N^{-3})`$, and the commutator bound gives the first claim. The second follows in the same way from $`|G|^2=\frac12|f|^2-\frac12\operatorname{Re}(z^{2N}f\cdot f)`$. $`\square`$

## 6. The loss and the compactness lemma

Let $`\Omega=\{|z|\lt 1,\operatorname{Im}z\gt 0\}`$ and $`\sigma=\frac14(3y-3x^2y+y^3)=\frac14\operatorname{Im}(3z-z^3)`$ with $`z=x+iy`$ (only here $`y`$ is the coordinate). $`\sigma`$ is harmonic, positive in $`\Omega`$, zero on the diameter, equal to $`\sin^3\theta`$ on the upper arc, and $`\partial_y\sigma(x,0)=\frac34(1-x^2)`$.

**The weight.** Let $`\mu(z)=\frac2\pi\arctan\frac{1-|z|^2}{2\operatorname{Im}z}`$ in $`\Omega`$. Since $`\frac{1+z}{1-z}`$ has argument $`\arctan\frac{2\operatorname{Im}z}{1-|z|^2}`$, $`\mu`$ is harmonic, with values $`1`$ on the diameter and $`0`$ on the arc. The map $`-(z+1/z)`$ sends $`\Omega`$ onto $`\mathbb H`$ and the diameter to $`\{|X|\gt 2\}`$. The Poisson kernel of $`\mathbb H`$ gives the density of harmonic measure on the diameter,

```math
L_z(x)=\frac{\operatorname{Im}z\,(1-|z|^2)(1-x^2)}{\pi|z-x|^2|1-xz|^2}.
```

Let $`E(z)=\int_{-1}^1L_z(x)\log\frac1{1-x^2}dx\ge0`$. It is harmonic with values $`\log\frac1{1-x^2}`$ on the diameter and $`0`$ on the arc. Put

```math
H=\tfrac12\log N\cdot\mu-3E,\qquad h=e^{-(H+i\tilde H)/2},
```

with $`\tilde H`$ a harmonic conjugate. Then $`h`$ is analytic without zeros in $`\Omega`$, $`|h|=1`$ on the open arc, and $`|h(x)|^{-2}=e^{H(x)}=\sqrt N(1-x^2)^3`$ on the diameter. By reflection $`H`$ and $`h`$ are real analytic up to the open arc and up to the open diameter. As $`E\ge0`$, $`H\le\frac12\log N`$. On the arc

```math
-\partial_\rho\mu=\frac2{\pi\sin\theta},\qquad 0\le-\partial_\rho E=\frac{2\sin\theta}\pi\int_{-1}^1\frac{(1-x^2)\log\frac1{1-x^2}}{|e^{i\theta}-x|^4}dx\le C\,\frac{1+|\log\sin\theta|}{\sin\theta}, \tag{6.1}
```

where $`\partial_\rho`$ is the outward radial derivative. For the last bound let $`d=1-|x|`$ and use $`|e^{i\theta}-x|^2\ge\frac12(d^2+\sin^2\theta)`$ and the substitution $`d=s\sin\theta`$ in $`\int_0^1\frac{d(1+|\log d|)}{(d^2+\sin^2\theta)^2}dd`$.

**Lemma 9 (Green identity).** Let $`\phi`$ be analytic in a neighbourhood of the closed disc with values in $`\mathbb C^3`$ and real Taylor coefficients, and $`V=\phi/h`$ in $`\Omega`$. Then

```math
\int_0^\pi\sin^3\theta\,\partial_\rho|\phi|^2d\theta=4\iint_\Omega\sigma|V'|^2dA+\int_0^\pi|\phi|^2\left(\partial_\rho\sigma+\sin^3\theta(-\partial_\rho H)\right)d\theta-\frac34\sqrt N\int_{-1}^1(1-x^2)^4|\phi(x)|^2dx .
```

*Proof.* Let $`\mathcal U=|V|^2=|\phi|^2e^H`$. It is bounded, smooth up to the open sides, and $`\Delta\mathcal U=4|V'|^2`$. Let $`\psi_\delta`$ be a smooth cutoff that vanishes for $`|z\mp1|\lt \delta`$, equals $`1`$ for $`|z\mp1|\gt 2\delta`$, with $`|\nabla\psi_\delta|\le C/\delta`$ and $`|\Delta\psi_\delta|\le C/\delta^2`$. Green's formula with $`\sigma\psi_\delta`$ reads

```math
\iint\sigma\psi_\delta\Delta\mathcal U-\iint\mathcal U\Delta(\sigma\psi_\delta)=\int_{\partial\Omega}\left(\sigma\psi_\delta\partial_\nu\mathcal U-\mathcal U\partial_\nu(\sigma\psi_\delta)\right).
```

Near $`\pm1`$ we have $`\sigma\le C\delta^2`$ and $`|\nabla\sigma|\le C\delta`$ on $`|z\mp1|\le2\delta`$. So $`\Delta(\sigma\psi_\delta)=2\nabla\sigma\cdot\nabla\psi_\delta+\sigma\Delta\psi_\delta`$ is bounded and lives on a set of area $`C\delta^2`$, and the boundary terms with $`\nabla\psi_\delta`$ are at most $`C\delta`$. On the arc $`\partial_\rho\mathcal U=\partial_\rho|\phi|^2+|\phi|^2\partial_\rho H`$ and $`\sin^3\theta|\partial_\rho H|`$ is integrable by (6.1). Let $`\delta\to0`$, with monotone convergence in the first term. On the diameter $`\sigma=0`$ and $`-\mathcal U\partial_\nu\sigma=\mathcal U\partial_y\sigma=\frac34\sqrt N(1-x^2)^4|\phi|^2`$. This gives $`4\iint\sigma|V'|^2=\int_0^\pi(\sin^3\theta\,\partial_\rho\mathcal U-|\phi|^2\partial_\rho\sigma)d\theta+\frac34\sqrt N\int(1-x^2)^4|\phi|^2dx`$, which is the claim. $`\square`$

**Proposition 10.** Let $`C_0\gt 0`$. Let $`g`$ be a waveform of order $`n`$, $`N\ge N_0(C_0)`$, with

```math
4\operatorname{tr}B\ge\frac2{3N^2}\left(1-\frac{3\log N}{8N}-\frac{C_0}N\right). \tag{6.2}
```

Put $`\ell=\langle w(1-|G|^2)\rangle\ge0`$. Then $`\ell+\sum_j\min(1,\frac jN)|A_j|^2\le C\frac{\log N}N`$, and there is $`X\in[1,2]`$ such that with $`r=e^{-X/N}`$ and $`V(z)=f(rz)/h(z)`$ in $`\Omega`$,

```math
\iint_\Omega\sigma|V'|^2dA\le C .
```

Here $`C`$ depends only on $`C_0`$.

*Proof.* *Step 1, the loss.* By Lemma 8 and $`\frac\pi4\cdot2s_0=\frac23`$, (6.2) says $`2s_0-\|TA\|^2\le\frac{\log N}{\pi N}+\frac CN`$, and $`\|A\|^2=2s_0-2\ell+O(N^{-3})`$. With $`m(x)=1-(1+x)^{-2}`$ this is

```math
2\ell+\sum_jm(j/N)|A_j|^2\le\frac{\log N}{\pi N}+\frac CN. \tag{6.3}
```

$`m`$ is concave with $`m(0)=0`$, $`m(1)=\frac34`$, so $`m(x)\ge\frac34\min(1,x)`$. This proves the first claim. In particular $`\ell`$ and $`p:=\sum_{j\ge N}|A_j|^2`$ are at most $`C\log N/N`$.

For $`x\ge0`$, $`m(x)\ge\frac12\left(1-(1+2x)^{-2}\right)+\frac14\mathbf 1_{x\ge1}`$. Indeed $`\frac12-(1+x)^{-2}+\frac12(1+2x)^{-2}`$ vanishes at $`0`$, has derivative $`2(1+x)^{-3}-2(1+2x)^{-3}\ge0`$, and equals $`\frac14+\frac1{18}`$ at $`1`$. Let $`X`$ be a random variable with density $`xe^{-x}`$ on $`(0,\infty)`$, $`\tau=X/N`$, $`r=e^{-\tau}`$ and $`A_r(z)=A(rz)`$. Then $`\mathbb EX=2`$ and $`\mathbb Er^{2j}=(1+2j/N)^{-2}`$. So (6.3) gives

```math
2\ell+\tfrac14p+\tfrac12\mathbb E\left(\|A\|^2-\|A_r\|^2\right)\le\frac{\log N}{\pi N}+\frac CN. \tag{6.4}
```

The expression under $`\mathbb E`$ is nonnegative. As $`1-e^{-a}\ge ae^{-a}`$, it is at least $`2\tau\Lambda(r)`$ with $`\Lambda(r)=\sum_jjr^{2j}|A_j|^2=\frac12\langle\partial_\rho|A_r|^2\rangle`$.

*Step 2, from $`A_r`$ to $`f_r`$.* Let $`f_r(z)=f(rz)`$ and suppose $`X\le N^{1/6}`$. We have $`|A_r|^2=|D(rz)|^2|f_r|^2`$. The function $`|D|^2=|1-z^2|^3/8`$ has bounded gradient on the closed disc, so $`|\partial_\rho|D(rz)|^2|\le C`$ and $`||D(rz)|^2-w|\le C\tau`$ on the circle. Also $`\langle|\partial_\rho|f_r|^2|\rangle\le2\|f_r\|\|f_r'\|\le C\sup_jjr^j\le C/\tau`$. Hence, using the symmetry $`f(\bar z)=\overline{f(z)}`$,

```math
2\Lambda(r)\ge\langle w\,\partial_\rho|f_r|^2\rangle-C=\frac1\pi\int_0^\pi\sin^3\theta\,\partial_\rho|f_r|^2d\theta-C .
```

*Step 3, Green.* Apply Lemma 9 to $`\phi=f_r`$, so $`V=V_r=f_r/h`$, and put $`I_r=\iint_\Omega\sigma|V_r'|^2`$. $`\partial_\rho\sigma`$ is bounded. By (6.1), $`-\partial_\rho H\ge\frac{\log N}{\pi\sin\theta}-C\frac{1+|\log\sin\theta|}{\sin\theta}`$, and $`\sin^2\theta(1+|\log\sin\theta|)`$ is bounded. Therefore

```math
2\Lambda(r)\ge\frac1\pi\left[4I_r+\frac{\log N}\pi\int_0^\pi\sin^2\theta|f_r|^2d\theta\right]-C-C\sqrt N\int_{-1}^1(1-x^2)^4|f(rx)|^2dx. \tag{6.5}
```

*Step 4, the diameter.* Let $`v=\ell+\sqrt p+N^{-3/2}`$. We show $`\int_{-1}^1(1-x^2)|A(x)|^2dx\le Cv`$. From $`-4|G|^2=z^{2N}f\cdot f+z^{-2N}\bar f\cdot\bar f-2|f|^2`$ on the circle, multiplied by $`D^2`$,

```math
z^{2N}A\cdot A=2(DA)\cdot\bar f-4D^2+4D^2(1-|G|^2)-z^{-2N}D^2\,\bar f\cdot\bar f .
```

Take the Fourier coefficient of index $`2N+j`$, $`j\ge0`$, for $`N\ge4`$. The second and fourth terms contribute zero because $`D^2`$ has degree six. The third contributes at most $`4\langle w(1-|G|^2)\rangle=4\ell`$. In the first only coefficients of $`DA`$ of index at least $`2N`$ occur, so it is at most $`2\|f\|\,\|(DA)_{\ge2N}\|\le C\left(\sqrt p+\|A\|\sum_{i\ge N}|D_i|\right)\le C(\sqrt p+N^{-3/2})`$, where $`A`$ was split at index $`N`$. So all Taylor coefficients of $`A\cdot A`$ are at most $`Cv`$, and $`|A\cdot A(x)|\le Cv/(1-|x|)`$. For real $`x`$ the vector $`A(x)`$ is real and $`A\cdot A(x)=|A(x)|^2`$. This proves the bound. Since $`(1-x^2)^4\le(1-r^2x^2)^4`$ and $`(1-x^2)^3|f(x)|^2=8|A(x)|^2`$, the last integral in (6.5) is at most $`\frac8r\int_{-1}^1(1-x^2)|A|^2dx\le Cv`$.

*Step 5, the main term.* $`y^2`$ is a trigonometric polynomial of degree two, so $`\langle y^2|f|^2\rangle=2\langle y^2|G|^2\rangle=1-2\langle y^2(1-|G|^2)\rangle\ge1-2\ell^{2/3}`$ by Hölder's inequality with $`0\le1-|G|^2\le1`$. Let $`\delta=N^{-1/6}`$ and $`\varphi=y^3/\max(y,\delta)`$. Then $`y^2-\delta^2\le\varphi\le y^2`$, and $`\varphi=w\eta`$ with $`0\le\eta\le1/\delta`$. By Step 2 and the first claim of the proposition,

```math
\|A_r-A\|^2\le\sum_j\min(1,jX/N)|A_j|^2\le C(1+X)\frac{\log N}N,
```

```math
\langle y^2|f_r|^2\rangle\ge\langle\eta w|f_r|^2\rangle\ge\langle\eta|A_r|^2\rangle-\frac{C\tau}\delta\ge\langle\eta|A|^2\rangle-\frac C\delta\|A_r-A\|-\frac{C\tau}\delta\ge\langle y^2|f|^2\rangle-2\delta^2-\frac C\delta\|A_r-A\|-\frac{C\tau}\delta .
```

For $`X\le N^{1/6}`$ all errors are at most $`CN^{-1/4}(\log N)^{1/2}\le C/\log N`$. So $`\int_0^\pi\sin^2\theta|f_r|^2d\theta=\pi\langle y^2|f_r|^2\rangle\ge\pi-\frac C{\log N}`$.

*Step 6, conclusion.* For $`X\le N^{1/6}`$ we get $`2\Lambda(r)\ge\frac1\pi(4I_r+\log N)-C-C\sqrt Nv`$. The event $`X\gt N^{1/6}`$ is discarded, and $`\mathbb E[X\mathbf 1_{X\gt N^{1/6}}]=o(1/\log N)`$. Since $`\|A\|^2-\|A_r\|^2\ge\frac XN2\Lambda(r)`$, (6.4) becomes

```math
2\ell+\frac p4+\frac{\log N}{\pi N}+\frac2{\pi N}\mathbb E\left[X\mathbf 1_{X\le N^{1/6}}I_r\right]-\frac CN-\frac{C(\ell+\sqrt p+N^{-3/2})}{\sqrt N}\le\frac{\log N}{\pi N}+\frac CN .
```

For large $`N`$, $`C\ell/\sqrt N\le\ell`$ and $`C\sqrt{p/N}\le\frac p4+\frac{C^2}N`$. So $`\mathbb E[X\mathbf 1_{X\le N^{1/6}}I_r]\le C`$. The event $`1\le X\le2`$ has positive probability, so $`I_r\le C`$ for some $`X\in[1,2]`$. $`\square`$

## 7. Limits of nearly optimal waveforms

**Proposition 11.** Let $`N\to\infty`$ along a sequence, with waveforms $`g_N`$ that satisfy (6.2) with a fixed $`C_0`$. Let $`V_N(z)=f_N(r_Nz)/h_N(z)`$ be the functions of Proposition 10. For a subsequence there is an analytic $`V:\Omega\to\mathbb C^3`$ with

1. $`V_N\to V`$ locally uniformly in $`\Omega`$. For every $`\delta\gt 0`$, $`f_N-h_NV\to0`$ in $`L^2`$ of the arc $`\Gamma_\delta=\{e^{i\theta}:\delta\lt \theta\lt \pi-\delta\}`$, where $`V`$ on the arc is the trace.
2. $`|V|^2=2`$ a.e. on the upper arc, and $`V\cdot V=0`$ on the arc and in $`\Omega`$.
3. $`N^2B_N\to B_*=\frac1{16}\int_0^\pi\sin^3\theta\,\operatorname{Re}(V\bar V^{\mathsf T})\,d\theta`$, and $`\operatorname{tr}B_*=\frac16`$.

*Proof.* *(1)* Let $`\Omega_\delta=\{\frac12\lt |z|\lt 1,\ \delta\lt \arg z\lt \pi-\delta\}`$. There $`\sigma\ge c_\delta\gt 0`$, so $`\iint_{\Omega_\delta}|V_N'|^2\le C_\delta`$. On the arc $`|V_N|=|f_N(r_N\cdot)|`$ has $`L^2`$ norm at most $`C`$. Integrating the derivative along radii bounds $`V_N`$ in $`L^2(\Omega_\delta)`$. So $`V_N`$ is bounded in $`W^{1,2}(\Omega_\delta)`$, and the trace map to $`L^2(\Gamma_\delta)`$ is compact. On compact subsets of $`\Omega`$ the function $`\sigma`$ is bounded below, so $`V_N'`$ is bounded in $`L^2`$ on every compact subset, and by the mean value property of analytic functions it is bounded uniformly on every compact subset. The $`L^2(\Omega_\delta)`$ bound and the mean value property bound $`V_N(z_1)`$ at one fixed point $`z_1\in\Omega_\delta`$. Writing $`V_N(z)=V_N(z_1)+\int_{z_1}^zV_N'`$ along a path in a compact connected subset of $`\Omega`$, we see that $`V_N`$ is bounded uniformly on every compact subset. By Montel's theorem and a diagonal choice, a subsequence converges locally uniformly in $`\Omega`$, weakly in every $`W^{1,2}(\Omega_\delta)`$, and strongly in every $`L^2(\Gamma_\delta)`$ to an analytic $`V`$ and its trace. By Proposition 10 (and Step 5 of its proof) $`\|A-A_{r_N}\|\to0`$. As $`|D(r_Nz)|^2\to w`$ uniformly and $`w\ge c_\delta`$ on $`\Gamma_\delta`$, $`f_N-f_N(r_N\cdot)\to0`$ in $`L^2(\Gamma_\delta)`$. Since $`|h_N|=1`$ on the arc, (1) follows.

*(2)* On the arc $`h_N=e^{i\psi_N}`$ with $`\psi_N=\frac12\log N\,\psi_1+\psi_2`$ and fixed smooth $`\psi_1,\psi_2`$ on $`(0,\pi)`$. So $`\Phi_N=2(N\theta+\psi_N)`$ satisfies $`\Phi_N'\ge N`$ and $`|\Phi_N''|\le C_\delta\log N`$ on $`\Gamma_\delta`$ for large $`N`$. Integration by parts and density give

```math
\int_{\Gamma_\delta}\xi e^{i\Phi_N}d\theta\to0,\quad\int_{\Gamma_\delta}\xi e^{2i\Phi_N}d\theta\to0\qquad\text{for every fixed }\xi\in L^1(\Gamma_\delta). \tag{7.1}
```

Since $`\ell\to0`$ and $`0\le1-|G_N|^2\le1`$, $`|G_N|^2\to1`$ in $`L^1(\Gamma_\delta)`$. By (1), $`G_N=\operatorname{Im}(z^Nh_NV)+o(1)`$ in $`L^2(\Gamma_\delta)`$. So

```math
M_N:=|\operatorname{Im}(z^Nh_NV)|^2=\tfrac12|V|^2-\tfrac12\operatorname{Re}(e^{i\Phi_N}V\cdot V)\to1\quad\text{in }L^1(\Gamma_\delta).
```

Testing with bounded functions and (7.1) give $`|V|^2=2`$ a.e. Now $`0\le M_N\le2`$, so also $`\int M_N^2\to|\Gamma_\delta|`$. Expanding with (7.1), $`\int M_N^2\to|\Gamma_\delta|+\frac18\int_{\Gamma_\delta}|V\cdot V|^2`$. So $`V\cdot V=0`$ a.e. on the arc. The function $`V\cdot V`$ is analytic in $`\Omega_\delta`$, lies in $`W^{1,1}(\Omega_\delta)`$ and has zero trace on $`\Gamma_\delta`$. Extend it by zero across $`\Gamma_\delta`$ and call the extension $`\Phi`$. For a smooth $`\xi`$ with compact support near a point of $`\Gamma_\delta`$, integration by parts in $`\Omega_\delta`$ gives $`\int\Phi\,\partial_{\bar z}\xi\,dA=-\int_{\Omega_\delta}\xi\,\partial_{\bar z}(V\cdot V)\,dA+`$ a boundary term. The first integral is zero because $`V\cdot V`$ is analytic, and the boundary term is zero because the trace is zero. So $`\partial_{\bar z}\Phi=0`$ in the sense of distributions, and $`\Phi`$ is analytic near $`\Gamma_\delta`$ by Weyl's lemma. It vanishes on the open set outside the disc, so it vanishes near $`\Gamma_\delta`$, and by the identity theorem on $`\Omega`$. Hence $`V\cdot V\equiv0`$ in $`\Omega`$.

*(3)* By (5.2), $`N^2B_N=\frac18\int_0^\pi\sin^3\theta\operatorname{Re}(z^NTf_N)\operatorname{Re}(z^NTf_N)^{\mathsf T}d\theta+O(N^{-1})`$. By Lemma 8, $`\|D\,Tf_N-Df_N\|\le\|TA-A\|+C/N`$, and $`\|TA-A\|^2\le\sum_j\min(1,j/N)|A_j|^2\to0`$. So $`T`$ may be removed with error $`o(1)`$. The part outside $`\Gamma_\delta`$ is at most $`C\delta^3`$. On $`\Gamma_\delta`$ replace $`f_N`$ by $`h_NV`$ and use (7.1). The entries tend to $`\frac12\int\sin^3\theta\operatorname{Re}(V_i\bar V_j)`$. Let $`\delta\to0`$. The trace is $`\frac1{16}\cdot2\cdot\frac43=\frac16`$. $`\square`$

On the arc write $`V=a+ib`$ with real $`a,b`$. By (2), $`|a|=|b|=1`$ and $`a\cdot b=0`$. So $`\nu:=a\times b`$ is a unit vector and

```math
\operatorname{Re}(V\bar V^{\mathsf T})=aa^{\mathsf T}+bb^{\mathsf T}=I-\nu\nu^{\mathsf T},\qquad\operatorname{Im}\left((c\cdot V)(d\cdot\bar V)\right)=(c\cdot b)(d\cdot a)-(c\cdot a)(d\cdot b)=-(c\times d)\cdot\nu\quad(c,d\in\mathbb R^3). \tag{7.2}
```

## 8. Lower bound for $`F_n`$ from a planar waveform

**Proposition 12.** $`F_n\ge\frac2{3N^2}\left(1-\frac{3\log N}{8N}-\frac CN\right)`$ for all large $`N`$.

*Proof.* Let $`e_1,e_2`$ be orthonormal, $`V_0=e_1+ie_2`$, $`c=\frac{\log N}{2\pi}`$, $`\epsilon=e^{-\pi c}=N^{-1/2}`$, and

```math
L(z)=e^{-\pi c/2}\exp\left(-ic\log\frac{1+z}{1-z}\right),\quad L^\#(z)=\overline{L(\bar z)},\quad f=(LV_0+L^\#\bar V_0)(1+\epsilon z^{2N}).
```

$`L`$ and $`L^\#`$ are bounded by $`1`$ in the disc, $`LL^\#=\epsilon`$, and $`f`$ has real Taylor coefficients. So $`G=\operatorname{Im}(z^Nf)`$ satisfies the moment conditions. On the upper arc $`L=e^{i\phi}`$ and $`L^\#=\epsilon e^{-i\phi}`$ with $`\phi=-c\log\cot(\theta/2)`$. Since $`\operatorname{Im}(\bar V_0\omega)=-\operatorname{Im}(V_0\bar\omega)`$,

```math
G=\operatorname{Im}\left[V_0e^{i(\phi+N\theta)}\left(1-\epsilon e^{-2iN\theta}+\epsilon e^{2iN\theta}-\epsilon^2e^{-4iN\theta}\right)\right],
```

and $`|\operatorname{Im}(V_0\omega)|=|\omega|`$. With $`s=\sin2N\theta`$ the bracket $`1+2i\epsilon s-\epsilon^2e^{-4iN\theta}`$ has squared modulus

```math
1+4\epsilon^2s^2-2\epsilon^2\cos4N\theta+4\epsilon^3s\sin4N\theta+\epsilon^4\le1+6\epsilon^2+4\epsilon^3+\epsilon^4 .
```

So $`|G|\le1+3/N+2N^{-3/2}+\frac1{2N^2}`$, on the lower arc also, by oddness.

*Energy.* Let $`A_0=D(LV_0+L^\#\bar V_0)`$. The vectors $`V_0,\bar V_0`$ are orthogonal in the Hermitian product and $`|V_0|^2=2`$. So $`\|A_0\|^2=\langle2w(|L|^2+|L^\#|^2)\rangle=2s_0(1+\epsilon^2)`$. $`A_0`$ is continuous on the circle with weak derivative in $`L^2`$, $`\|\partial_\theta A_0\|\le C\log N`$, because $`|D|=y^{3/2}`$, $`|\partial_\theta D|\le Cy^{1/2}`$ and $`|\phi'|=c/y`$. Next

```math
\sum_jj|(A_0)_j|^2=\langle\operatorname{Im}(\partial_\theta A_0\cdot\bar A_0)\rangle=\left\langle2w\frac cy(1-\epsilon^2)\right\rangle+O(1)=c+O(1),
```

where the term with $`\partial_\theta D`$ is bounded, both arcs contribute equally by symmetry, $`\langle y^2\rangle=\frac12`$ and $`c\epsilon^2=O(1)`$. By convexity $`(1+x)^{-2}\ge1-2x`$, so

```math
\|TA_0\|^2\ge\|A_0\|^2-\frac2N\sum_jj|(A_0)_j|^2\ge2s_0-\frac{\log N}{\pi N}-\frac CN .
```

Here $`A=Df=A_0+\epsilon z^{2N}A_0`$. The second term has indices at least $`2N`$, where $`A_0`$ has norm at most $`\|\partial_\theta A_0\|/(2N)`$. So $`\|TA\|^2\ge\|TA_0\|^2-C\epsilon\frac{\log N}N`$. Lemma 8 gives $`4\operatorname{tr}B\ge\frac\pi{4N^2}\left(2s_0-\frac{\log N}{\pi N}-\frac CN\right)`$ for $`G`$. Divide $`G`$ by $`1+4/N`$ to meet the amplitude limit for large $`N`$. This changes $`\operatorname{tr}B`$ by a factor $`1+O(1/N)`$. Since $`\frac\pi4\cdot2s_0=\frac23`$, the claim follows. $`\square`$

## 9. Proof of Theorem 3

Suppose the lower limit is not positive for some $`\beta`$. It is nonnegative, so along a sequence $`N\to\infty`$ there are waveforms $`g_N`$ with $`\lambda_{\min}(B_N)\ge\beta\operatorname{tr}B_N`$ and $`4\operatorname{tr}B_N\ge F_n(1-o(1/N))`$. Lemma 8 and $`\|TA\|\le\|A\|`$ give $`F_n\le C/N^2`$. So

```math
\delta_N:=\tfrac14F_n-\operatorname{tr}B_N=o(N^{-3}).
```

By Proposition 12 the $`g_N`$ satisfy (6.2) with a fixed $`C_0`$. Pass to the subsequence of Proposition 11, with limit $`V`$ and $`B_*`$. Then $`\lambda_{\min}(B_*)\ge\beta/6\gt 0`$, so

```math
B_*\ \text{has rank }3 . \tag{9.1}
```

For each $`N`$ take $`\lambda`$ from Lemma 2 with $`\varepsilon=N^{-5}`$. By Theorem 1 and (3.1),

```math
R(c\cdot g_N)\le\eta_N:=\delta_N+N^{-5}=o(N^{-3})\quad\text{for all unit }c\in\mathbb R^3. \tag{9.2}
```

**The two pictures.** For $`\zeta\in\mathbb H`$ let $`z=z(\zeta)\in\Omega`$ be the solution of $`\frac12(z+\frac1z)=1-2\zeta`$ in the unit disc. Then $`\zeta\mapsto z(\zeta)`$ is a conformal map from $`\mathbb H`$ onto $`\Omega`$. From $`\sum_{k\ge1}z^k\sin k\theta=\frac{\sin\theta}{2(\frac12(z+\frac1z)-\cos\theta)}`$ and $`t-\zeta=\frac12\left(\frac12(z+\frac1z)-\cos\theta\right)`$ we get

```math
\hat g_N(\zeta)=\int_0^\pi\frac{G_N\sin\theta\,d\theta}{\frac12(z+\frac1z)-\cos\theta}=2\sum_{k}z^k\int_0^\pi G_N\sin k\theta\,d\theta=\pi z^Nf_N(z). \tag{9.3}
```

Put $`\mathcal V(\zeta)=V(z(\zeta))`$, analytic in $`\mathbb H`$. Since $`f_N(z)=h_N(z/r_N)V_N(z/r_N)`$ for $`|z|\lt r_N`$, near any fixed $`\zeta_0\in\mathbb H`$ and for large $`N`$

```math
\hat g_N=\omega_N\mathcal V_N,\qquad\omega_N=\pi z^Nh_N(z/r_N)\ne0\text{ scalar analytic},\qquad\mathcal V_N(\zeta)=V_N(z(\zeta)/r_N)\to\mathcal V\text{ uniformly near }\zeta_0. \tag{9.4}
```

**A good point.** $`\mathcal V\not\equiv0`$ since $`|V|^2=2`$ on the arc. If $`\mathcal V\wedge\mathcal V'\equiv0`$, then $`\mathcal V=s(\zeta)V_0`$ with a scalar $`s`$ and a constant vector $`V_0`$, and $`\operatorname{Re}(V\bar V^{\mathsf T})=|s|^2(\operatorname{Re}V_0\operatorname{Re}V_0^{\mathsf T}+\operatorname{Im}V_0\operatorname{Im}V_0^{\mathsf T})`$. Then $`B_*`$ has rank at most two, against (9.1). So there is an open disc $`\Delta\subset\mathbb H`$ on which $`\mathcal V\ne0`$ and $`\mathcal V\wedge\mathcal V'\ne0`$. Let $`\zeta_0\in\Delta`$. As $`\mathcal V(\zeta_0)\cdot\mathcal V(\zeta_0)=0`$ and $`\mathcal V(\zeta_0)\ne0`$, its real and imaginary parts are orthogonal with equal positive length. Let $`n_0=n_0(\zeta_0)\in\mathbb R^3`$ be a unit vector orthogonal to both. We claim

```math
n_0\cdot\mathcal V'(\zeta_0)\ne0 .
```

From $`\mathcal V\cdot\mathcal V\equiv0`$ we get $`\mathcal V\cdot\mathcal V'=0`$. The space of $`\xi\in\mathbb C^3`$ with $`\mathcal V(\zeta_0)\cdot\xi=0`$ has dimension two and contains the independent vectors $`\mathcal V(\zeta_0)`$ and $`n_0`$. So $`\mathcal V'(\zeta_0)=x_1\mathcal V(\zeta_0)+x_2n_0`$ with $`x_2=n_0\cdot\mathcal V'(\zeta_0)`$, and $`x_2=0`$ would give $`\mathcal V\wedge\mathcal V'=0`$ at $`\zeta_0`$.

**The test functions.** Fix $`\zeta_0\in\Delta`$ and a unit vector $`d\in\mathbb R^3`$. For large $`N`$ choose a unit $`c_N\in\mathbb R^3`$ orthogonal to the real and imaginary parts of $`\mathcal V_N(\zeta_0)`$. For a suitable sign $`c_N\to n_0`$. Let

```math
u=c_N\cdot g_N,\qquad\pi_N=d\cdot g_N .
```

By (9.4), $`\hat u(\zeta_0)=0`$ and $`\hat u'(\zeta_0)=\omega_N(\zeta_0)\,c_N\cdot\mathcal V_N'(\zeta_0)`$. Put

```math
\alpha=\pi_N-x_Nu\bar{\mathcal B}-\bar x_Nu\mathcal B,\qquad x_N=\frac{\hat\pi_N(\zeta_0)}{(\zeta_0-\bar\zeta_0)\hat u'(\zeta_0)}=\frac{d\cdot\mathcal V_N(\zeta_0)}{(\zeta_0-\bar\zeta_0)\,c_N\cdot\mathcal V_N'(\zeta_0)}\to\frac{d\cdot\mathcal V(\zeta_0)}{(\zeta_0-\bar\zeta_0)\,n_0\cdot\mathcal V'(\zeta_0)} .
```

The factor $`\omega_N`$, which can be extremely small, has cancelled, and $`x_N`$ is bounded. By Lemma 5, $`\alpha`$ is a real function in $`\mathcal G_n`$ and $`\hat\alpha(\zeta_0)=\hat\pi_N(\zeta_0)-x_N(\zeta_0-\bar\zeta_0)\hat u'(\zeta_0)=0`$. Also $`\|u\|\le1`$ and $`\|\alpha\|\le C`$.

Let $`\eta'_N=\eta_N+N^{-4}=o(N^{-3})`$. By (9.2), $`R(u)\le\eta_N`$ and $`R(\pi_N)\le\eta_N`$. By Lemma 6, $`R(u\operatorname{Re}\mathcal B)`$ and $`R(u\operatorname{Im}\mathcal B)`$ are at most $`C\eta_N'`$. As $`x_N\bar{\mathcal B}+\bar x_N\mathcal B=2\operatorname{Re}x_N\operatorname{Re}\mathcal B+2\operatorname{Im}x_N\operatorname{Im}\mathcal B`$, the triangle inequality gives $`R(\alpha)\le C\eta'_N`$. Since $`\hat\alpha(\zeta_0)=0`$, Lemma 6 applies to $`\alpha`$ too. So for $`\chi=\operatorname{Re}\mathcal B`$ and for $`\chi=\operatorname{Im}\mathcal B`$ we have $`\chi u,\chi\alpha\in\mathcal G_n`$ and $`R(\chi u),R(\chi\alpha)\le C\eta'_N`$. By Lemma 7 and Cauchy-Schwarz for $`R`$,

```math
2\int_0^1\chi'\,J\alpha\,J^2u\,dt=O(\eta'_N)+O(N^{-4})=o(N^{-3}). \tag{9.5}
```

**Its limit.** Let $`b_N=2\operatorname{Re}(x_N\bar{\mathcal B})`$, a real smooth function with bounded derivatives. Then $`J(b_Nu)=b_NJu-J(b_N'Ju)=b_NJu+O(N^{-2})`$ in $`L^2`$, and

```math
\int\chi'b_N\,Ju\,J^2u\,dt=-\tfrac12\int(\chi'b_N)'(J^2u)^2dt=O(N^{-4}).
```

So in (9.5) $`J\alpha`$ may be replaced by $`J\pi_N`$ with error $`O(N^{-4})`$. By (5.2) and $`dt=\frac12\sin\theta\,d\theta`$,

```math
2\int_0^1\chi'J\pi_N\,J^2u\,dt=\frac1{8N^3}\int_0^\pi\chi'\sin^4\theta\,\operatorname{Re}(z^NT\,d\cdot f_N)\operatorname{Im}(z^NT^2c_N\cdot f_N)\,d\theta+O(N^{-4}).
```

The factors $`T`$ and $`T^2`$ can be removed as follows. Let $`A_N=Df_N`$. In (3) of Proposition 11 we saw $`\|TA_N-A_N\|\to0`$ and $`\|D\,(Tf_N-f_N)\|\to0`$. As $`\|T\|\le1`$, also $`\|T^2A_N-A_N\|\le2\|TA_N-A_N\|\to0`$. From $`DT^2-T^2D=(DT-TD)T+T(DT-TD)`$ and Lemma 8 we get $`\|D\,T^2f_N-T^2A_N\|\le C/N`$, so $`\|D\,(T^2f_N-f_N)\|\to0`$. Since $`\sin^4\theta\le\sin^3\theta=|D|^2`$ on the arc and $`\chi'`$ is bounded, Cauchy-Schwarz with weight $`w`$ removes $`T`$ and $`T^2`$ from the integral with error $`o(1)`$, that is $`o(N^{-3})`$ after the factor $`\frac1{8N^3}`$. The part outside $`\Gamma_\delta`$ is $`O(\delta N^{-3})`$. On $`\Gamma_\delta`$ replace $`f_N`$ by $`h_NV`$ and $`c_N`$ by $`n_0`$. With $`\operatorname{Re}(a)\operatorname{Im}(b)=\frac12\operatorname{Im}(ab)+\frac12\operatorname{Im}(b\bar a)`$, (7.1) and $`|h_N|=1`$, multiply (9.5) by $`N^3`$ and let $`N\to\infty`$, then $`\delta\to0`$. The result is

```math
\int_0^\pi\chi'\sin^4\theta\,\operatorname{Im}\left((n_0\cdot V)(d\cdot\bar V)\right)d\theta=0 .
```

Use (7.2), $`\sin\theta\,d\theta=2dt`$, and combine the real and imaginary parts of $`\mathcal B`$. With $`W(t)=\sin^3\theta=(4t(1-t))^{3/2}`$, for every $`d`$,

```math
(n_0\times d)\cdot\int_0^1\frac{W(t)\nu(t)}{(t-\bar\zeta_0)^2}dt=0 .
```

Put $`m(\zeta)=\int_0^1\frac{W\nu}{(t-\zeta)^2}dt`$, analytic in $`\mathbb C\setminus[0,1]`$, with $`m(\bar\zeta)=\overline{m(\zeta)}`$. After conjugation we have proved

```math
n_0(\zeta)\times m(\zeta)=0\qquad\text{for every }\zeta\in\Delta,\quad n_0(\zeta)\in\mathbb R^3\text{ a unit vector}. \tag{9.6}
```

**Rigidity.** Suppose $`m\not\equiv0`$ in $`\mathbb H`$. Shrink $`\Delta`$ so that some component $`m_i`$ has no zero in $`\Delta`$. By (9.6) $`m`$ is a complex multiple of the real vector $`n_0`$, so each ratio $`m_j/m_i`$ is real on $`\Delta`$. A real-valued analytic function is constant. So $`m=m_i\,k`$ on $`\Delta`$ with a constant real vector $`k\ne0`$, and by uniqueness on $`\mathbb H`$, and by conjugation on the lower half plane. If $`m\equiv0`$ let $`k`$ be any nonzero real vector. In both cases, for every real $`e\perp k`$ the function $`e\cdot m`$ vanishes off $`\mathbb R`$. It is the derivative of $`\int_0^1\frac{We\cdot\nu}{t-\zeta}dt`$, which is therefore constant on each half plane, and the constant is $`0`$ because the transform tends to $`0`$ at infinity. By Stieltjes inversion $`We\cdot\nu=0`$ a.e. So $`\nu(t)`$ is parallel to $`k`$ for a.e. $`t`$. By (7.2) $`\operatorname{Re}(V\bar V^{\mathsf T})=I-\nu\nu^{\mathsf T}`$ annihilates $`k`$ a.e. on the arc, so $`B_*k=0`$. This contradicts (9.1). $`\square`$

**The equivalent form.** By Lemma 8 (upper bound) and Proposition 12 (lower bound) $`F_n`$ lies between two positive multiples of $`N^{-2}`$ for large $`N`$. So $`1-S_n/F_n\ge c/N`$ and $`F_n-S_n\ge c'/N^3`$ are equivalent.

## 10. What is and is not proved

- The answer to the question is yes. No value for the lower limit is proved. The finite-order numbers in `runs/` are floating point evidence and are not used.
- Theorem 2 is explicit and holds for every order, but its size is $`N^{-6}`$, much weaker than Theorem 3 for large orders.
- The hypotheses are those of the question: Euclidean amplitude limit, exact moment nulling, three simultaneous axes, no slew or other hardware limits.
- Theorem 3 needs a covariance with smallest eigenvalue at least a fixed fraction of the trace. It says nothing about planar or nearly planar tensors, and it could not, because free optima are planar.
