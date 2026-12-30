# The sharp constant in the prompt deficit of a delay network

## 0. Statement

Fix $`T=a=9/10`$ and $`A=11/10`$. An *admissible network of order N* is a symmetric $`2\times2`$ rational matrix $`S(z)`$, analytic on the closed unit disk and unitary on the unit circle, whose entry $`t=S_{12}=\sum_j t_jz^j`$ has winding number $`N`$ and satisfies on the whole circle

```math
|t|^2\ge T,\qquad aN\le\tau\le AN,\qquad \tau(\theta)=\frac{d}{d\theta}\arg t(e^{i\theta}).
```

Put $`t_*=1404/1369`$, so that $`Tt_*^2=0.946607\ldots`$. For a slot level $`0\lt P\lt Tt_*^2`$ let

```math
\Delta_N(P)=\frac1{37}-\sup\{|\det S(0)|:\ S\text{ admissible of order }N,\ |t_N|^2\le P\}.
```

The question is the case $`P=1/2`$. We write $`\langle\cdot\rangle`$ for averages over the circle, $`\langle f\rangle=\frac1{2\pi}\int_0^{2\pi}f`$.

**Theorem 1.** Let $`\mu=\sqrt P/(\sqrt T\,t_*)\in(0,1)`$. Then $`N^2\Delta_N(P)`$ converges as $`N\to\infty`$, and

```math
\lim_{N\to\infty}N^2\Delta_N(P)=\frac{1800}{31487}\,\mathcal E(\mu),\qquad
\mathcal E(\mu)=\min\{\langle\varphi'^2\rangle:\ \varphi\in H^1(\mathbb R/2\pi\mathbb Z,\mathbb R),\ |\langle e^{i\varphi}\rangle|\le\mu\}.
```

Moreover, with complete elliptic integrals $`K,E`$ of parameter $`m`$ (that is $`K(m)=\int_0^{\pi/2}(1-m\sin^2u)^{-1/2}du`$),

```math
\mathcal E(\mu)=\frac{16}{\pi^2}K\,\bigl(E-(1-m)K\bigr),\qquad\text{where } m\in(0,1)\text{ is the unique solution of } \frac{2E}{K}-1=\mu .
```

**Corollary (answer to the question).** For $`P=1/2`$ one has $`\mu=\frac{\sqrt5}3\cdot\frac{1369}{1404}=0.726775\ldots`$, $`m=0.263188\ldots`$, $`\mathcal E=0.588125\ldots`$, and

```math
\lim_{N\to\infty}N^2\Delta_N=L\in[0.03362104563,\ 0.03362104564].
```

What is taken from the problem's authors (Zhang and Cui, see `sources.md`): the determinant function $`B`$, the two conditional variances and the bound $`1/37`$ (our Lemma 3), the scaled smoothness (Lemma 2), the pole expansions of $`H_\pm`$, the pairing argument for one grid (first part of Lemma 5), and the idea of composing a cell with a scalar inner function. We reprove what we use. New are the rigidity identity (Lemmas 6 and 7), the drift law (Lemma 10), the lower bound, the optimal sequence, and the value of the limit.

**Conventions.** $`C`$ denotes constants that depend only on $`T,a,A,P`$ and, where test functions occur, on the test function. They may change from line to line. The scaled variable is $`x=N\theta`$ and a dot is $`d/dx`$. We put $`\lambda=\tau/N\in[a,A]`$, $`b=|t|/\sqrt T\ge1`$. For $`|\xi|=1`$ let $`K_\xi(z)=\frac{\xi+z}{\xi-z}`$. On the circle

```math
K_{e^{i\alpha}}(e^{i\theta})=i\cot\tfrac{\theta-\alpha}2 .\tag{0}
```

$`|D|`$ is the operator $`e^{inx}\mapsto|n|e^{inx}`$. For $`\varphi\in H^1`$ one has $`\langle(|D|\varphi)^2\rangle=\langle\varphi'^2\rangle`$ by Parseval.

**Map of the proof.** The lower bound rests on this written proof. The program checks the constants (claim 2), tests Lemma 6 on random matrices (claim 3) and tests Lemma 12 (claim 4). It does not check the limit passages in Lemmas 5, 7, 9, 10 and Proposition 11.

| Step | Uses | Where | Checked by program |
|---|---|---|---|
| Structure of $`S`$, scaled smoothness | delay at most $`AN`$, unitarity | Lemmas 1, 2 | no |
| $`k\ge\kappa(\bar a)`$, $`k\ge18/19`$, defects $`O(\delta)`$ | two conditional variances, $`\lvert t\rvert^2\ge T`$, delay at least $`aN`$ | Lemma 3 | constants (claim 2) |
| The grid $`p_j`$ has a phase $`\varphi`$ compact in $`L^2`$ | Lemma 3, pole expansion of $`H`$ | Lemmas 4, 5 | no |
| Exact rigidity identity | symmetry and unitarity only | Lemma 6 | random matrices (claim 3) |
| $`N\dot b(p_j)`$ tends weakly to a constant | Lemmas 2, 3, 6 | Lemma 7 | no |
| Local limit is the cell, slot coefficient | Lemmas 5, 7, 8 | Lemma 9 | cell constants (claim 2) |
| $`N\dot\lambda(p_j)`$ tends weakly to $`a\lvert D\rvert\varphi`$ plus a constant | Lemmas 5, 7, formula (10) | Lemma 10 | no |
| Lower bound | Lemmas 3, 9, 10, delay at least $`aN`$ near $`p_j`$ | Proposition 11 | constants (claim 2) |
| Variational problem | direct method, pendulum equation | Lemma 12 | claim 4 |
| Upper bound | Lemmas 8, 12 | Proposition 13 | finite cases (claim 5) |

## 1. Structure, smoothness, and the chain of inequalities

**Lemma 1.** Let $`S`$ be admissible, $`s_1=S_{11}`$, $`s_2=S_{22}`$, $`B=-\det S`$. On the circle $`t=B\bar t`$, $`s_2=-B\bar s_1`$, $`|s_1|^2=|s_2|^2=1-|t|^2`$. $`B`$ is a finite Blaschke product of degree $`2N`$ and $`\frac{d}{d\theta}\arg B=2\tau`$.

*Proof.* $`S`$ is symmetric and unitary, so $`S^{-1}=\bar S`$. The cofactor formula 
```math
S^{-1}=\frac1{\det S}\begin{pmatrix}s_2&-t\\-t&s_1\end{pmatrix}
```
 gives $`s_2=\det S\,\bar s_1`$ and $`-t=\det S\,\bar t`$. The rows have norm one. $`B`$ is rational, analytic on the closed disk and unimodular on the circle, so it is a finite Blaschke product. From $`B=t/\bar t`$ we get $`\arg B=2\arg t`$, so the degree is $`2N`$. $`\square`$

Multiplying $`S`$ by a unimodular constant changes neither $`|\det S(0)|`$ nor $`|t_N|`$ nor the constraints, so we assume $`B(0)=r\ge0`$, $`r=|\det S(0)|`$. Let $`k=(1-r)/(1+r)`$. The $`2N`$ points where $`B=1`$ are those where $`\arg t\in\pi\mathbb Z`$. As $`\arg t`$ increases by $`2\pi N`$, there are $`N`$ points with $`t\gt 0`$ and $`N`$ with $`t\lt 0`$, and they alternate. We may replace $`S`$ by $`\mathrm{diag}(1,-1)S\,\mathrm{diag}(1,-1)`$, that is $`t`$ by $`-t`$. We call the angles with $`t\gt 0`$ $`p_j`$, those with $`t\lt 0`$ $`q_j`$, and all of them $`\theta_l`$. The $`2N`$ angles with $`B=-1`$ are called $`m_l`$. Two different points $`\theta_l`$, or two different points $`m_l`$, or a point $`\theta_l`$ and a point $`m_{l'}`$, have distance at least $`\pi/(2AN)`$, because $`\arg B`$ has speed at most $`2AN`$.

**Lemma 2 (smoothness).** There is $`c\gt 0`$ depending only on $`A`$ such that for every admissible $`S`$ the entries of $`S`$ and $`B`$ are analytic and bounded by $`2`$ for $`|\log|z||\le c/N`$, and $`|B|^2\ge1/2`$ there. Consequently all derivatives $`d^i/dx^i`$ of $`S,B,\lambda,|t|^2,b`$ on the circle are bounded by constants $`C_i`$.

*Proof.* Let $`w_i`$ be the zeros of $`B`$. Then $`2\tau=\sum_i\frac{1-|w_i|^2}{|e^{i\theta}-w_i|^2}\le2AN`$. At the boundary point nearest to $`w_i`$ the $`i`$-th term is $`\frac{1+|w_i|}{1-|w_i|}`$, so $`1-|w_i|\ge\frac1{2AN}`$. Let $`z=ue^{i\theta}`$ with $`1-c_0/N\le u\le1`$ and $`c_0=1/(32A)`$. As $`|e^{i\theta}-w_i|\ge1-|w_i|\ge\frac1{2AN}`$, we get $`|1-\bar w_iz|\ge|1-\bar w_ie^{i\theta}|-c_0/N\ge\frac12|e^{i\theta}-w_i|`$. The squared modulus of the $`i`$-th Blaschke factor is $`1-\epsilon_i`$ with

```math
\epsilon_i=\frac{(1-u^2)(1-|w_i|^2)}{|1-\bar w_iz|^2}\le\frac{8c_0}N\,\frac{1-|w_i|^2}{|e^{i\theta}-w_i|^2},\qquad\sum_i\epsilon_i\le16Ac_0=\tfrac12 .
```

As $`\prod(1-\epsilon_i)\ge1-\sum\epsilon_i`$, $`|B|^2\ge1/2`$. Inside the disk the entries of $`S`$ are at most 1 in modulus by the maximum principle for $`u^{T}Sv`$ with unit vectors $`u,v`$. Outside use $`S(z)=[S(1/\bar z)^*]^{-1}`$, which holds on the circle and hence identically. The cofactor formula bounds the entries by $`1/|B(1/\bar z)|\le\sqrt2`$, and $`|B(z)|=1/|B(1/\bar z)|\ge1`$. This proves the first part, with some $`c\le c_0`$. In the variable $`x`$ the strip has fixed width, so Cauchy's estimates bound all derivatives of $`S`$ and $`B`$ on the circle. The functions $`\lambda=-\frac i2\dot B/B`$ and $`|t|^2=t^2/B`$ are analytic and bounded in a smaller strip. Finally $`b=(|t|^2/T)^{1/2}`$ with $`|t|^2\ge T`$ on the circle. $`\square`$

If $`g\ge0`$ on the real line and $`|\ddot g|\le C`$ then $`\dot g^2\le2Cg`$ (Taylor's formula at the point $`x-\dot g(x)/C`$). We use this for $`g=b-1`$ and $`g=\lambda-a`$:

```math
\dot b^2\le C(b-1),\qquad\dot\lambda^2\le C(\lambda-a).\tag{1}
```

**Lemma 3 (chain, Zhang and Cui with the averaged delay).** Let $`\bar a`$ be the harmonic mean of $`\lambda(p_j)`$ over $`j`$. For a suitable choice of the sign of $`t`$,

```math
k\ \ge\ \kappa(\bar a),\qquad\kappa(s)=\frac{2Ts}{T+s^2}.\tag{2}
```

Moreover $`k\ge\kappa(a)=\frac{18}{19}`$, that is $`r\le\frac1{37}`$ and $`\delta:=\frac1{37}-r\ge0`$ for every admissible $`S`$. If $`\delta\to0`$, then

```math
\frac1N\sum_j(\lambda(p_j)-a)\le C\delta,\quad\frac1N\sum_l(b(\theta_l)-1)\le C\delta,\quad\frac1N\sum_l(1-|t(m_l)|^2)\le C\delta,\quad|\mathrm{Im}\,t(0)|\le C\sqrt\delta.\tag{3}
```

*Proof.* Let $`u=t(0)`$. For $`v\in\mathbb R`$ consider the $`2N`$ points with $`B=e^{iv}`$, with weights $`1/(2\tau)`$, and let $`F(v)`$ be the sum of the weights. Changing variables on the $`2N`$ sheets, for every trigonometric polynomial $`G`$ and continuous $`f`$, $`\langle fG(\arg B)\rangle=\frac1{2\pi}\int G(v)\sum_{B=e^{iv}}\frac f{2\tau}\,dv`$. For $`f=1`$ and $`l\ge1`$, $`\langle B^l\rangle=r^l`$, so $`F(v)=\sum_{l\in\mathbb Z}r^{|l|}e^{-ilv}=\frac{1-r^2}{|e^{iv}-r|^2}`$, $`F(0)=1/k`$, $`F(\pi)=k`$. For $`f=t`$ and $`l\ge1`$ one has $`\langle tB^l\rangle=ur^l`$ and $`\langle t\bar B^l\rangle=\langle\bar t\bar B^{l-1}\rangle=\bar ur^{l-1}`$, and for $`f=|t|^2=t^2\bar B`$ one has $`\langle|t|^2B^l\rangle=\langle t^2B^{l-1}\rangle=u^2r^{l-1}`$. With $`\Pi=\langle|t|^2\rangle`$ the sums $`\sum t/(2\tau)`$ and $`\sum|t|^2/(2\tau)`$ over $`B=e^{iv}`$ are

```math
\frac{u}{1-re^{-iv}}+\frac{\bar ue^{iv}}{1-re^{iv}},\qquad \Pi+2\,\mathrm{Re}\frac{u^2e^{-iv}}{1-re^{-iv}} .
```

The variable $`e^{-iv/2}t`$ is real. At $`v=0`$ and $`v=\pi`$ its means are $`X_0=\frac{2\mathrm{Re}\,u}{1+r}`$, $`Y=\frac{2\mathrm{Im}\,u}{1-r}`$, and the second moments are $`W_0=k\Pi+\frac{2\mathrm{Re}(u^2)}{1+r}`$, $`W_\pi=\Pi/k-\frac{2\mathrm{Re}(u^2)}{1-r}`$. Since $`\mathrm{Re}(u^2)=(\mathrm{Re}\,u)^2-(\mathrm{Im}\,u)^2`$ and $`k=\frac{1-r}{1+r}`$, this gives

```math
W_0-X_0^2=k^2(W_\pi-Y^2),\tag{4}
```

because both sides equal $`k\Pi+\frac{2[(\mathrm{Re}u)^2-(\mathrm{Im}u)^2]}{1+r}-\frac{4(\mathrm{Re}u)^2}{(1+r)^2}=k\Pi-\frac{2(1-r)(\mathrm{Re}u)^2+2(1+r)(\mathrm{Im}u)^2}{(1+r)^2}`$.

At $`v=0`$ choose the sign of $`t`$ so that the set $`\{p_j\}`$ has probability $`\frac{1+d}2`$ with $`d\ge0`$. This probability is $`k\sum_j\frac1{2N\lambda(p_j)}=\frac k{2\bar a}`$, so $`1+d=k/\bar a`$. The values of $`|t|`$ are at least $`\sqrt T`$. Let $`M_\pm\ge\sqrt T`$ be the means of $`|t|`$ on the two groups and $`V\ge0`$ the variance within groups. By (4) and $`W_\pi\le1`$,

```math
T(1-d^2)\le(1-d^2)\Bigl(\frac{M_++M_-}2\Bigr)^2+V=k^2(W_\pi-Y^2)\le k^2.\tag{5}
```

With $`d=k/\bar a-1`$ this reads $`T(2k/\bar a-k^2/\bar a^2)\le k^2`$, which is (2).

The bound $`k\ge\kappa(a)`$ does not follow from (2) and $`\bar a\ge a`$ alone, because $`\kappa`$ is not monotone on $`[a,A]`$ (it increases up to $`\sqrt T`$ and then decreases, and $`\kappa(A)\lt \kappa(a)`$). It follows from (5) directly. As $`\bar a\ge a`$, we have $`0\le d\le k/a-1`$, so $`T(1-(k/a-1)^2)\le T(1-d^2)\le k^2`$. This reads $`T(2k/a-k^2/a^2)\le k^2`$, that is $`k\ge\kappa(a)=\frac{18}{19}`$.

Let now $`\delta\to0`$. At $`k_*=\kappa(a)=18/19`$, that is $`r=1/37`$, one has $`T(1-(k_*/a-1)^2)=k_*^2`$. Hence for $`k=k_*+O(\delta)`$ the number $`k^2-T(1-(k/a-1)^2)`$ is $`O(\delta)`$. The numbers $`T(1-d^2)-T(1-(k/a-1)^2)\ge0`$ and the two gaps in (5) add up to it, so each is $`O(\delta)`$. The derivative of $`d^2`$ at $`d_*=1/19`$ is positive and $`d\ge0`$, so $`0\le k/a-k/\bar a=k/a-1-d=O(\delta)`$. Then $`\frac1N\sum_j(\frac1a-\frac1{\lambda(p_j)})=O(\delta)`$, which is the first bound of (3). The first gap in (5) gives $`M_\pm-\sqrt T=O(\delta)`$. All conditional weights lie between $`c/N`$ and $`C/N`$, so the second bound follows. The last gap gives $`1-W_\pi+Y^2=O(\delta)`$, where both $`1-W_\pi`$ and $`Y^2`$ are nonnegative. This is the rest of (3). $`\square`$

**From here on, up to Section 6, $`S=S_N`$ is a sequence (possibly along a subsequence of orders) with $`\delta_N\le C/N^2`$.** Then (3) reads

```math
\sum_j(\lambda(p_j)-a)\le\frac CN,\quad\sum_l(b(\theta_l)-1)\le\frac CN,\quad\sum_l|s_1(m_l)|^2\le\frac CN,\quad|\mathrm{Im}\,t(0)|\le\frac CN.\tag{6}
```

In particular $`\lambda(p_j)-a`$, $`b(\theta_l)-1`$ and, by (1), $`\dot\lambda(p_j)`$ and $`\dot b(\theta_l)`$ tend to 0 uniformly in the index.

## 2. The grid of the points $`p_j`$

**Lemma 4 (pole expansion).** Let $`R`$ be rational, analytic in $`|z|\lt 1`$, with only simple poles $`e^{i\alpha_l}`$ on the circle, and purely imaginary at the other points of the circle. Then $`R=i\,\mathrm{Im}R(0)+\sum_l\rho_lK_{e^{i\alpha_l}}`$ with real $`\rho_l=\lim_{\theta\to\alpha_l}\frac{(\theta-\alpha_l)R(e^{i\theta})}{2i}`$.

*Proof.* By (0), $`K_{e^{i\alpha}}(e^{i\theta})=\frac{2i}{\theta-\alpha}+O(\theta-\alpha)`$. The number $`\rho_l`$ is real because $`R`$ is imaginary on the circle. The difference $`R-\sum\rho_lK`$ is analytic on the closed disk with real part zero on the circle, so it is an imaginary constant. Evaluate at 0, where $`K=1`$. $`\square`$

Apply this to

```math
H=\frac{1+B+2t/\sqrt T}{1-B}.
```

On the circle write $`t=\sqrt T\,b\,e^{i\phi}`$, $`B=e^{2i\phi}`$. Then

```math
H=i\,\frac{\cos\phi+b}{\sin\phi}.\tag{7}
```

Near $`p_j`$ measure $`\phi`$ from $`p_j`$, near $`q_j`$ write $`\phi=\pi+\phi'`$. The residues are, with (0), $`w_{p_j}=\frac{1+b(p_j)}{2N\lambda(p_j)}`$ and $`w_{q_j}=\frac{1-b(q_j)}{2N\lambda(q_j)}`$. So

```math
H=i\eta+\sum_jw_{p_j}K_{e^{ip_j}}+\sum_jw_{q_j}K_{e^{iq_j}},\qquad\eta=\mathrm{Im}H(0)=\frac{2\,\mathrm{Im}\,t(0)}{\sqrt T(1-r)}=O(1/N).\tag{8}
```

By (6), $`\sum_j|w_{p_j}-\frac1{aN}|\le C/N^2`$ and $`\sum_j|w_{q_j}|\le C/N^2`$.

Let $`R_j`$ be the constant term of the Laurent expansion of $`H/i`$ at $`p_j`$ in $`x`$. With $`\phi=\lambda x+\frac12\dot\lambda x^2+\dots`$ and $`b=b(p_j)+\dot bx+\dots`$, (7) gives

```math
R_j=\frac{\dot b}\lambda-\frac{(1+b)\dot\lambda}{2\lambda^2}\Big|_{p_j},\tag{9}
```

and (8) gives, with $`\cot`$ having zero constant term at its pole,

```math
R_j=\eta+\sum_{l\ne j}w_{p_l}\cot\tfrac{p_j-p_l}2+\sum_lw_{q_l}\cot\tfrac{p_j-q_l}2.\tag{10}
```

By (1) and (6), $`\sum_jR_j^2\le C/N`$, and $`R_j\to0`$ uniformly.

Rotating the circle, $`S(z)\mapsto S(e^{i\gamma}z)`$, preserves everything. We number the $`p_j`$ increasingly with $`p_{j+N}=p_j+2\pi`$ and choose $`\gamma`$ such that

```math
p_j=P_j+\frac{\varphi_j}N,\qquad P_j=\frac{2\pi j}N,\qquad\sum_{j=1}^N\varphi_j=0,\qquad\varphi_{j+N}=\varphi_j.
```

Let $`|j-l|_N`$ be the cyclic distance of indices.

**Lemma 5 (compactness).** $`\sum_{j\ne l}\frac{(\varphi_j-\varphi_l)^2}{|j-l|_N^2}\le C`$ and $`\frac1N\sum_j\varphi_j^2\le C`$, sums over $`1\le j,l\le N`$. After passing to a subsequence, the step functions $`\varphi_N(\theta)=\varphi_j`$ on $`[P_j,P_{j+1})`$ converge in $`L^2(0,2\pi)`$ to a real function $`\varphi`$.

*Proof.* In (10) replace $`w_{p_l}`$ by $`1/(aN)`$ and drop the $`q`$ terms and $`\eta`$. As $`|\cot\frac{p_j-\theta_l}2|\le CN`$, this changes $`R_j`$ by at most $`C/N`$. So $`\mathcal R_j=\frac1{aN}\sum_{l\ne j}\cot\frac{p_j-p_l}2`$ satisfies $`\sum_j\mathcal R_j^2\le C/N`$. The same sum with $`P`$ in place of $`p`$ vanishes. Pairing $`(j,l)`$ with $`(l,j)`$,

```math
\sum_j\mathcal R_j\varphi_j=\frac1{2aN}\sum_{j\ne l}\Bigl[\cot\tfrac{p_j-p_l}2-\cot\tfrac{P_j-P_l}2\Bigr](\varphi_j-\varphi_l)=-\frac1{2aN^2}\sum_{j\ne l}c_{jl}(\varphi_j-\varphi_l)^2,
```

where $`c_{jl}`$ is the mean of $`\frac12\csc^2(\cdot/2)`$ on the segment between $`p_j-p_l`$ and $`P_j-P_l`$. Take $`j-l\in\{1,\dots,N-1\}`$ modulo $`N`$. Both numbers lie in $`(0,2\pi)`$, and both have distance at most $`C|j-l|_N/N`$ to $`\{0,2\pi\}`$, because consecutive $`p`$'s differ by at most $`2\pi/(aN)`$. On the segment the distance to the nearer of the two ends $`0,2\pi`$ is then also at most $`C|j-l|_N/N`$ (the distance to the same end is a linear function), so $`c_{jl}\ge cN^2/|j-l|_N^2`$. Hence, with $`\|\varphi\|^2=\frac1N\sum\varphi_j^2`$,

```math
\sum_{j\ne l}\frac{(\varphi_j-\varphi_l)^2}{|j-l|_N^2}\le C\Bigl|\sum_j\mathcal R_j\varphi_j\Bigr|\le C\,N^{-1/2}\,N^{1/2}\|\varphi\|=C\|\varphi\| .
```

As $`|j-l|_N\le N/2`$ and $`\sum\varphi_j=0`$, $`\|\varphi\|^2=\frac1{2N^2}\sum_{j,l}(\varphi_j-\varphi_l)^2\le\frac18\sum_{j\neq l}\frac{(\varphi_j-\varphi_l)^2}{|j-l|_N^2}\le C\|\varphi\|`$. So $`\|\varphi\|\le C`$ and both bounds follow.

Let $`\hat\varphi(n)=\frac1N\sum_j\varphi_je^{-inP_j}`$, $`-N/2\lt n\le N/2`$. By Parseval

```math
\sum_{j\ne l}\frac{(\varphi_j-\varphi_l)^2}{|j-l|_N^2}\ \ge\ N\sum_n|\hat\varphi(n)|^2\sum_{1\le s\le N/2}\frac{4\sin^2(\pi ns/N)}{s^2}\ \ge\ c\sum_n|n||\hat\varphi(n)|^2 ,
```

where for $`n\ne0`$ we kept only $`s\le N/(2|n|)`$ (at least one term), used $`\sin(\pi|n|s/N)\ge2|n|s/N`$, and $`\lfloor N/(2|n|)\rfloor\ge N/(4|n|)`$. Thus $`\sum_{|n|\gt M}|\hat\varphi(n)|^2\le C/M`$ for every $`M`$. Split $`\varphi_j=\varphi_j^{\le M}+\varphi_j^{\gt M}`$ by frequencies. The step function of $`\varphi^{\gt M}`$ has squared $`L^2`$ mean at most $`C/M`$. The step function of $`\varphi^{\le M}`$ is within $`C_M/N`$ of the trigonometric polynomial $`\sum_{|n|\le M}\hat\varphi(n)e^{in\theta}`$, whose coefficients are bounded. A diagonal argument gives a subsequence that is Cauchy in $`L^2`$. $`\square`$

From the terms $`l=j+1`$ we also get $`\sum_j(\varphi_{j+1}-\varphi_j)^2\le C`$. Choose $`\varepsilon_N\to0`$ and $`M_N\to\infty`$ so slowly that $`M_N/(\varepsilon_N^2N)\to0`$. Call $`j`$ *good* if $`|\varphi_{l+1}-\varphi_l|\le\varepsilon_N`$ for all $`|l-j|\le M_N`$. At most $`C(2M_N+1)/\varepsilon_N^2=o(N)`$ indices are not good.

## 3. Rigidity

This section is the main new point. It shows that the transmission cannot use a slope of $`|t|`$ at the points $`p_j`$ to compensate a slope of the delay.

**Lemma 6 (exact identity).** Let $`S`$ be any symmetric rational inner $`2\times2`$ matrix with $`B=-\det S`$ nonconstant and $`B(0)=r\in[0,1)`$. Let $`2\tau`$ be the phase speed of $`B`$, $`\theta_l`$ and $`m_l`$ the points with $`B=1`$ and $`B=-1`$, and $`c_0^2=(1-T)/4`$ with any real $`T\le1`$. Put $`\varepsilon_l=\frac{s_1(m_l)}{4\tau(m_l)}`$ and $`e=\sum_l\varepsilon_lK_{e^{im_l}}`$. Then

(i) $`\frac{s_1}{1+B}=c+e`$ for a constant $`c`$, and on the circle $`\frac{1-|t|^2}{|1+B|^2}=|c|^2-2g+|e|^2`$, where $`g(\theta)=\sum_lg_l\cot\frac{\theta-m_l}2`$, $`g_l=\mathrm{Im}(\bar c\,\varepsilon_l)`$.

(ii) $`g(\theta_l)=\kappa_0+d_l`$ with $`\kappa_0=\frac{|c|^2-c_0^2}2`$ and $`d_l=\frac12\bigl[|e(\theta_l)|^2+\frac14(|t(\theta_l)|^2-T)\bigr]`$.

(iii) With $`B=e^{iv}`$, $`k=\frac{1-r}{1+r}`$ and $`C'=\frac1k\sum_lg_l`$,

```math
g(\theta)=\kappa_0-C'\tan\frac v2+\tan\frac v2\sum_l\frac{d_l}{2\tau(\theta_l)}\cot\frac{\theta-\theta_l}2,\qquad\kappa_0=-k\sum_l\frac{d_l}{2\tau(\theta_l)}.
```

*Proof.* (i) $`U=s_1/(1+B)`$ and $`V=s_2/(1+B)`$ are analytic in the open disk with at most simple poles at the $`m_l`$, since $`\tau\gt 0`$ for a nonconstant Blaschke product. Near $`m_l`$, $`1+B=-2i\tau(\theta-m_l)+\dots`$, so $`U=\frac{is_1(m_l)}{2\tau(\theta-m_l)}+\dots`$ has the same principal part as $`\varepsilon_lK_{e^{im_l}}`$. By Lemma 1 (its proof of $`s_2=-B\bar s_1`$ and $`t=B\bar t`$ uses only that $`S`$ is symmetric and unitary), on the circle $`V=\frac{-B\bar s_1}{1+B}=-\bar U`$, and $`s_2(m_l)=\bar s_1(m_l)`$. Since $`\bar K=-K`$ on the circle, $`V-\sum\bar\varepsilon_lK_{e^{im_l}}=-\overline{(U-\sum\varepsilon_lK_{e^{im_l}})}`$. Both brackets are analytic on the closed disk, and one is minus the conjugate of the other on the circle, so both are constant. On the circle $`\frac{1-|t|^2}{|1+B|^2}=|U|^2=|c|^2+2\mathrm{Re}(\bar ce)+|e|^2`$ and by (0) $`\mathrm{Re}(\bar ce)=\mathrm{Re}\,i\sum\bar c\varepsilon_l\cot\frac{\theta-m_l}2=-g`$.

(ii) At $`\theta_l`$, $`|1+B|^2=4`$, so $`\frac{1-|t|^2}4=|c|^2-2g+|e|^2`$. Write $`\frac{1-|t|^2}4=c_0^2-\frac{|t|^2-T}4`$ and solve for $`g`$.

(iii) Let $`G=\sum g_lK_{e^{im_l}}`$, so $`G=ig`$ on the circle, and $`M=G\,\frac{1+B}{1-B}`$. The poles of $`G`$ are cancelled by $`1+B`$. On the circle $`\frac{1+B}{1-B}=i\cot\frac v2`$, so $`M=-g\cot\frac v2`$ is real. By Lemma 4, as $`B(0)`$ is real, $`\frac{1+B}{1-B}=\sum_l\frac1{2\tau(\theta_l)}K_{e^{i\theta_l}}`$. So $`M`$ has at $`\theta_l`$ the principal part of $`\frac{i(\kappa_0+d_l)}{2\tau(\theta_l)}K_{e^{i\theta_l}}`$. Lemma 4 for $`iM`$ gives a real constant $`C''`$ with

```math
M=C''+i\kappa_0\frac{1+B}{1-B}+i\sum_l\frac{d_l}{2\tau(\theta_l)}K_{e^{i\theta_l}} .
```

Multiply by $`\frac{1-B}{1+B}`$, which is $`-i\tan\frac v2`$ on the circle, and divide by $`i`$. This is the formula for $`g`$ with $`C''`$ in place of $`C'`$. At $`z=0`$ the same product reads $`\sum g_l=G(0)=kC''+i\kappa_0+ik\sum\frac{d_l}{2\tau(\theta_l)}`$. Real and imaginary parts give $`C''=C'`$ and the value of $`\kappa_0`$. $`\square`$

**Lemma 7 (rigidity).** For the sequence $`S_N`$:

(i) $`\sum_l(|e(\theta_l)|^2+|\dot e(\theta_l)|^2)\le C/N`$, $`\sup_{|z|=1}|(1+B)e|\le CN^{-1/2}`$, and $`|c|^2=\frac{1-T}4+O(N^{-2})`$.

(ii) There are numbers $`\beta_N`$ with $`|\beta_N|\le C`$ such that for every smooth $`2\pi`$-periodic $`f`$

```math
\frac1N\sum_jf(p_j)\,N\dot b(p_j)=\beta_N\langle f\rangle+o(1).
```

*Proof.* (i) By (6), $`\sum|\varepsilon_l|^2\le CN^{-2}\sum|s_1(m_l)|^2\le CN^{-3}`$. Let $`\rho=e^{-c_1/N}`$ with a constant $`c_1\le c`$ from Lemma 2. *Claim:* the mean square of $`e`$ on $`|z|=\rho`$ is at most $`CN\sum|\varepsilon_l|^2\le CN^{-2}`$. As $`K_{e^{i\alpha}}(z)=1+2\sum_{n\ge1}z^ne^{-in\alpha}`$, this mean square is at most $`4\sum_{n\ge0}\rho^{2n}|\sum_l\varepsilon_le^{-inm_l}|^2`$. By duality its square root is twice the supremum of $`|\sum_l\varepsilon_l\,u(\rho e^{-im_l})|`$ over $`u(z)=\sum_{n\ge0}u_nz^n`$ with $`\sum|u_n|^2=1`$. By the Cauchy inequality it suffices that $`\sum_l|u(\rho e^{-im_l})|^2\le CN`$. The disks of radius $`c_2/N`$ about the points $`\rho e^{-im_l}`$ are disjoint and lie in $`1-2c_1/N\le|z|\lt 1`$ when $`c_2`$ is small and $`N`$ is large. By the mean value property the sum is at most $`\frac{N^2}{\pi c_2^2}\int_{1-2c_1/N\le|z|\lt 1}|u|^2dA\le\frac{N^2}{\pi c_2^2}\cdot2\pi\cdot\frac{2c_1}N`$. This proves the claim.

Since $`K_\xi(1/\bar z)=-\overline{K_\xi(z)}`$, the function $`e`$ has the same bound on $`|z|=1/\rho`$ (apply the claim to $`\bar\varepsilon_l`$). The function $`h=(1+B)e=s_1-c(1+B)`$ is analytic for $`\rho\le|z|\le1/\rho`$, and $`1+B`$ is bounded there. So $`h`$ has mean square at most $`CN^{-2}`$ on both boundary circles, and by its Laurent series on every circle between them (use $`s^{2n}\le\rho^{2n}+\rho^{-2n}`$). The area integral of $`|h|^2`$ over the annulus is at most $`CN^{-3}`$. The mean value property on disks of radius $`c_2/N`$ gives $`\sup_{|z|=1}|h|^2\le CN^2\cdot N^{-3}`$, and on disjoint disks about the $`e^{i\theta_l}`$, with Cauchy's estimate for the derivative, $`\sum_l(|h|^2+|\dot h|^2)(\theta_l)\le CN^{-1}`$. As $`1+B=2`$ at $`\theta_l`$ and $`\dot B`$ is bounded, the same bound holds for $`e,\dot e`$.

By this and (6), $`d_l\ge0`$ and $`\sum_ld_l\le C/N`$. So $`|\kappa_0|\le\frac C N\sum d_l\le CN^{-2}`$, which is the statement on $`|c|^2`$ since $`c_0^2=(1-T)/4`$.

(ii) Near $`p_j`$, $`|1+B|^2=4\cos^2(v/2)`$ has zero derivative at $`p_j`$. Differentiating Lemma 6 (i) at $`p_j`$ gives $`\frac{d}{dx}|t|^2=-4\frac d{dx}(-2g+|e|^2)`$, that is

```math
2Tb\dot b=8\dot g-4\tfrac{d}{dx}|e|^2\quad\text{at }p_j,\qquad\sum_j\Bigl|\tfrac d{dx}|e|^2(p_j)\Bigr|\le\frac CN .
```

Now differentiate Lemma 6 (iii) at $`p_j`$. There $`\tan\frac v2=\lambda x+\frac12\dot\lambda x^2+O(x^3)`$. The term $`l=j`$ is $`\frac{d_j}{2N\lambda}\tan\frac v2\cot\frac x{2N}=\frac{d_j}{\lambda}(\lambda+\frac12\dot\lambda x+O(x^2))`$. Hence

```math
\frac{\dot g(p_j)}{\lambda(p_j)}=-C'+\sum_{\theta_l\ne p_j}\frac{d_l}{2\tau(\theta_l)}\cot\frac{p_j-\theta_l}2+\frac{d_j\dot\lambda(p_j)}{2\lambda(p_j)^2}.
```

Multiply by $`f(p_j)`$ and sum over $`j`$. The last term contributes at most $`C\sum d_j\le C/N`$. The points $`p_j`$ are separated by $`c/N`$, so $`\sum_{p_j\ne\theta_l}|\cot\frac{p_j-\theta_l}2|\le CN\log N`$, and the middle term contributes at most $`\sum_l\frac{Cd_l}{N}\cdot CN\log N\le\frac{C\log N}N`$. So

```math
\sum_jf(p_j)\frac{\dot g(p_j)}{\lambda(p_j)}=-C'\sum_jf(p_j)+O\Bigl(\frac{\log N}N\Bigr),\qquad\sum_jf(p_j)\frac{2Tb\dot b}\lambda(p_j)=-8C'\sum_jf(p_j)+O\Bigl(\frac{\log N}N\Bigr).
```

Here $`|C'|\le\frac{|c|}k\sum_l|\varepsilon_l|\le C(2N)^{1/2}(N^{-3})^{1/2}\le C/N`$. By (1) and (6), $`\sum_j(b-1)^2`$, $`\sum_j(\lambda-a)^2`$ and $`\sum_j\dot b^2`$ (at $`p_j`$) are at most $`C/N`$. Replacing $`b/\lambda`$ by $`1/a`$ on the left therefore costs at most $`C/N`$. Finally $`\frac1N\sum_jf(p_j)=\langle f\rangle+o(1)`$ by Lemma 5. This is (ii) with $`\beta_N=-4aNC'/T`$. $`\square`$

## 4. The local shape and the slot coefficient

For $`\alpha\gt 0`$ close to $`a`$ let $`\phi_\alpha:\mathbb R\to\mathbb R`$ be the continuous increasing function with $`\phi_\alpha(0)=0`$ and

```math
2\cot\phi_\alpha(x)=\frac1\alpha\cot\frac x2-\frac\alpha T\tan\frac x2 .\tag{11}
```

The right side decreases from $`+\infty`$ to $`-\infty`$ on $`(0,\pi)`$ and on $`(\pi,2\pi)`$, so $`\phi_\alpha`$ maps $`[0,\pi]`$ to $`[0,\pi]`$ and $`[\pi,2\pi]`$ to $`[\pi,2\pi]`$, and $`\phi_\alpha(x+2\pi)=\phi_\alpha(x)+2\pi`$. Let

```math
t^{\alpha}(z)=\sqrt T\,\frac{H_+-H_-}{H_++H_-+2},\quad B^\alpha=\frac{H_++H_--2}{H_++H_-+2},\quad H_+=\frac1\alpha\frac{1+z}{1-z},\quad H_-=\frac\alpha T\frac{1-z}{1+z}.\tag{12}
```

**Lemma 8 (the cell).** $`t^\alpha`$ and $`B^\alpha`$ are rational and analytic on the closed disk. For $`z=e^{ix}`$, $`B^\alpha=e^{2i\phi_\alpha(x)}`$, $`t^\alpha=|t^\alpha|e^{i\phi_\alpha(x)}`$ and $`|t^\alpha|^2=1-(1-T)\cos^2\phi_\alpha\ge T`$. The matrix with diagonal entries $`s^\alpha=\frac i2\sqrt{1-T}(1+B^\alpha)`$ and off-diagonal entries $`t^\alpha`$ is symmetric and inner, with $`-\det=B^\alpha`$ and $`B^\alpha(0)=\frac{1-\kappa(\alpha)}{1+\kappa(\alpha)}`$. With $`k=\kappa(\alpha)`$, $`d=\frac{T-\alpha^2}{T+\alpha^2}`$ and $`X=\cos x`$,

```math
\phi_\alpha'(x)=\frac{k(1+dX)}{(X+d)^2+k^2(1-X^2)} .\tag{13}
```

For $`\alpha=a`$: $`\phi_a'=\frac{342+18X}{325+38X+37X^2}`$, $`a\le\phi_a'\lt A`$, with $`\phi_a'=a`$ only at $`X=1`$, $`\phi_a'''(0)=\frac{207}{1000}`$, and $`\frac d{dz}t^a(0)=\sqrt T\,t_*`$.

*Proof.* In the disk $`H_\pm`$ have positive real part, so $`H_++H_-+2\ne0`$. Multiplying numerator and denominator by $`1-z^2`$ gives the denominator $`\frac{(1+z)^2}\alpha+\frac{\alpha(1-z)^2}T+2(1-z^2)`$. It is not zero on the circle, since $`H_++H_-`$ is imaginary for $`z\ne\pm1`$, and at $`z=\pm1`$ the values are $`4/\alpha`$ and $`4\alpha/T`$. On the circle $`H_\pm=iX_\pm`$, $`X_+=\frac1\alpha\cot\frac x2`$, $`X_-=-\frac\alpha T\tan\frac x2`$. So $`X_++X_-=2\cot\phi_\alpha`$ and $`X_+X_-=-1/T`$, and $`(X_+-X_-)^2=4\cot^2\phi_\alpha+\frac4T=\frac{4b^2}{\sin^2\phi_\alpha}`$ with $`Tb^2=T\cos^2\phi_\alpha+\sin^2\phi_\alpha=1-(1-T)\cos^2\phi_\alpha`$. As $`X_+-X_-`$ has the sign of $`\sin x`$, which is the sign of $`\sin\phi_\alpha`$, $`X_+-X_-=\frac{2b}{\sin\phi_\alpha}`$ with $`b\gt 0`$. Then $`B^\alpha=\frac{2i\cot\phi_\alpha-2}{2i\cot\phi_\alpha+2}=e^{2i\phi_\alpha}`$ and $`t^\alpha=\sqrt T\frac{ib}{i\cos\phi_\alpha+\sin\phi_\alpha}=\sqrt T\,b\,e^{i\phi_\alpha}`$. Further $`|s^\alpha|^2=(1-T)\cos^2\phi_\alpha`$ and $`s^\alpha=i\sqrt{1-T}\cos\phi_\alpha\,e^{i\phi_\alpha}`$, so $`|s|^2+|t|^2=1`$, $`s\bar t+t\bar s=0`$ and $`s^2-t^2=-B^\alpha`$. At $`z=0`$, $`H_++H_-=\frac1\alpha+\frac\alpha T=2/\kappa(\alpha)`$.

We have $`\frac1\alpha=\frac{1+d}k`$ and $`\frac\alpha T=\frac{1-d}k`$. So $`\cot\phi_\alpha=\frac{(1+d)(1+X)-(1-d)(1-X)}{2k\sin x}=\frac{X+d}{k\sin x}`$, and minus the derivative of the right side of (11) is $`\frac{1+d}{k(1-X)}+\frac{1-d}{k(1+X)}=\frac{2(1+dX)}{k(1-X^2)}`$. Dividing half of it by $`1+\cot^2\phi_\alpha`$ gives (13). For $`\alpha=a`$, $`k=\frac{18}{19}`$ and $`d=\frac1{19}`$ and (13) reduces to the stated fraction. The inequality $`\phi_a'\ge a`$ is $`(1-X)(\frac{99}2+\frac{333}{10}X)\ge0`$. The inequality $`\phi_a'\lt A`$ is $`\frac{407}{10}X^2+\frac{119}5X+\frac{31}2\gt 0`$, whose discriminant is negative. For the third derivative insert $`\phi=ax+a_3x^3+\dots`$ in (11). The coefficient of $`x`$ on the left is $`-\frac{2a_3}{a^2}-\frac{2a}3`$ and on the right $`-\frac1{6a}-\frac a{2T}`$. So $`a_3=\frac a{12}+\frac{a^3}{4T}-\frac{a^3}3=0.0345`$ and $`\phi_a'''(0)=6a_3`$. Finally, as $`T=a`$, $`t^a=\sqrt T\,\frac{(1-a)+2(1+a)z+\dots}{(1+3a)+2(1-a)z+\dots}`$ and the derivative at 0 is $`\sqrt T\,\frac{2(1+a)(1+3a)-2(1-a)^2}{(1+3a)^2}=\sqrt T\,\frac{1404}{1369}`$. $`\square`$

**Lemma 9.** (i) Uniformly over good $`j`$: $`t(e^{i(p_j+x/N)})\to t^a(e^{ix})`$ uniformly for $`x`$ in compact sets, and $`\ddot\lambda(p_j)\to\frac{207}{1000}`$.
(ii) $`|t_N|\to\sqrt T\,t_*\,|\langle e^{i\varphi}\rangle|`$ along the subsequence of Lemma 5.

*Proof.* (i) If this fails, there is a sequence of good $`j=j_N`$ along which one of the two limits fails. By Lemma 2 the functions $`B,t,s_1`$ of $`x=N(\theta-p_j)`$ are normal families in a strip $`|\mathrm{Im}\,x|\lt c`$. Pass to a subsequence with locally uniform limits $`B_\infty,t_\infty`$, and $`c\to c_\infty`$. By Lemma 7 (i), $`s_1=c(1+B)+(1+B)e`$ converges to $`c_\infty(1+B_\infty)`$ on the real line, with $`|c_\infty|^2=\frac{1-T}4`$. On the real line $`B_\infty=e^{2i\phi}`$ with a continuous $`\phi`$, $`\phi(0)=0`$, $`\phi'\ge a`$, and $`t_\infty=|t_\infty|e^{i\phi}`$, because $`t\gt 0`$ at $`p_j`$. Therefore $`|t_\infty|^2=1-|s_{1,\infty}|^2=1-(1-T)\cos^2\phi`$.

Next consider (8). For real $`x`$ away from the limit points of the scaled poles, $`\frac{d}{dx}(H/i)=-\frac1{2N}\sum_lw_l\csc^2\frac{\theta-\theta_l}2`$. The $`q`$ terms contribute at most $`\frac CN\cdot\frac C{N^2}\cdot N^2\to0`$. In the $`p`$ terms, replacing $`w_{p_l}`$ by $`\frac1{aN}`$ costs the same. The terms with $`|l-j|\gt M`$ contribute at most $`C\sum_{i\gt M}i^{-2}`$. Fix $`M`$. For $`|l-j|\le M`$ and $`N`$ so large that $`M_N\ge M`$, goodness of $`j`$ gives $`|\varphi_l-\varphi_j|\le M\varepsilon_N\to0`$. Hence $`N(p_l-p_j)=2\pi(l-j)+\varphi_l-\varphi_j\to2\pi(l-j)`$, and the term tends to $`-\frac1a\frac2{(x-2\pi(l-j))^2}`$. Letting $`N\to\infty`$ and then $`M\to\infty`$, the limit is $`-\frac1{2a}\csc^2\frac x2`$. So the limit $`H_\infty/i`$ of $`H/i`$, which exists as a meromorphic function because $`B_\infty\not\equiv1`$, equals $`\frac1a\cot\frac x2+c'`$. The constant $`c'`$ is the limit of the constant terms $`R_j`$ at $`p_j`$ (take the Laurent coefficient by an integral over a small circle, which contains no other pole since poles are separated). As $`R_j\to0`$ uniformly, $`c'=0`$. With (7),

```math
\frac{\cos\phi+b}{\sin\phi}=\frac1a\cot\frac x2,\qquad Tb^2=1-(1-T)\cos^2\phi,\ b\gt 0.\tag{14}
```

Let $`\chi=\cot\phi`$. Then $`\frac{b^2}{\sin^2\phi}=\chi^2+\frac1T`$, and the left side of (14) is $`\ell=\chi+\mathrm{sgn}(\sin\phi)\sqrt{\chi^2+1/T}`$. So $`\ell-\frac1{T\ell}=2\chi`$ whenever $`\sin\phi\ne0`$, and (14) implies (11) with $`\alpha=a`$. Moreover $`\ell`$ has the sign of $`\sin\phi`$, so $`\sin\phi`$ has the sign of $`\cot\frac x2`$ on $`(0,2\pi)`$, positive before $`\pi`$ and negative after it. By (14), for $`0\lt x\lt 2\pi`$, $`\sin\phi=0`$ is possible only with $`\phi=\pi`$, and then $`\cot\frac x2=0`$, so $`x=\pi`$. It cannot be $`2\pi`$, since the left side of (14) is unbounded there. As $`\phi`$ is continuous and increasing from $`\phi(0)=0`$, it lies in $`(0,\pi)`$ for $`0\lt x\lt \pi`$ and in $`(\pi,2\pi)`$ for $`\pi\lt x\lt 2\pi`$. In each of these intervals the cotangent determines $`\phi`$. So $`\phi=\phi_a`$ on $`[0,2\pi]`$, and then everywhere since both sides are real analytic. So the limits do not depend on the subsequence, $`t_\infty(x)=t^a(e^{ix})`$, and $`\lambda=\dot\phi`$ converges with all derivatives, so $`\ddot\lambda(p_j)\to\phi_a'''(0)`$. This contradicts the choice of the sequence.

(ii) Split the circle at the $`p_j`$:

```math
t_N=\frac1{2\pi N}\sum_{j=1}^Ne^{-iNp_j}\int_0^{N(p_{j+1}-p_j)}t(e^{i(p_j+x/N)})e^{-ix}dx .
```

Here $`e^{-iNp_j}=e^{-i\varphi_j}`$. The integrals are bounded, and for good $`j`$ they converge uniformly to $`\int_0^{2\pi}t^a(e^{ix})e^{-ix}dx=2\pi\sqrt T\,t_*`$ by (i) and Lemma 8. Since $`o(N)`$ indices are not good, $`t_N=\sqrt T\,t_*\frac1N\sum_je^{-i\varphi_j}+o(1)`$, and the mean converges to $`\langle e^{-i\varphi}\rangle`$ by Lemma 5. $`\square`$

## 5. The drift law and the lower bound

**Lemma 10 (drift law).** Pass to a subsequence with $`N\eta\to\hat\eta`$ and $`\beta_N\to\beta`$. There is a real constant $`\beta'`$ such that for every smooth periodic $`f`$

```math
\frac1N\sum_jf(P_j)\,N\dot\lambda(p_j)\ \longrightarrow\ \beta'\langle f\rangle+a\,\langle\varphi\,|D|f\rangle .
```

*Proof.* Multiply (10) by $`w_{p_j}f(p_j)`$ and sum. The $`q`$ terms give at most $`\sum_l|w_{q_l}|\sum_j\frac CN|\cot\frac{p_j-q_l}2|\le\frac C{N^2}\log N`$. In the $`p`$ terms pair $`(j,l)`$ with $`(l,j)`$:

```math
\sum_jw_{p_j}f(p_j)R_j=\eta\sum_jw_{p_j}f(p_j)+\frac12\sum_{j\ne l}w_{p_j}w_{p_l}\,\Gamma(p_j,p_l)+O\Bigl(\frac{\log N}{N^2}\Bigr),\quad\Gamma(x,y)=(f(x)-f(y))\cot\frac{x-y}2 .
```

$`\Gamma`$ is smooth and symmetric, with $`\Gamma(x,x)=2f'(x)`$. Since $`\sum|w_{p_j}-\frac1{aN}|\le C/N^2`$ we may replace the weights by $`\frac1{aN}`$ with error $`O(N^{-2})`$, on both sides. We may add the diagonal terms, since $`\frac1{N^2}\sum_j2f'(p_j)=\frac2{N^2}\sum_jf'(P_j)+O(N^{-2})=O(N^{-2})`$. By Taylor's formula and $`\frac1N\sum\varphi_j^2\le C`$,

```math
\frac1{N^2}\sum_{j,l}\Gamma(p_j,p_l)=\frac1{N^2}\sum_{j,l}\Gamma(P_j,P_l)+\frac2N\cdot\frac1N\sum_j\varphi_j\,\frac1N\sum_l\partial_1\Gamma(P_j,P_l)+O(N^{-2}).
```

The first double sum on the right converges to $`\iint\Gamma=0`$ (oddness of the cotangent) faster than any power of $`N`$. With $`\gamma(x)=\frac1{2\pi}\int\Gamma(x,y)dy`$ one has $`\frac1N\sum_l\partial_1\Gamma(P_j,P_l)=\gamma'(P_j)+O(N^{-1})`$. For $`f=e^{inx}`$ with $`n\ne0`$, $`\gamma(x)=e^{inx}\frac1{2\pi}\int(1-e^{-inu})\cot\frac u2du=i\,\mathrm{sgn}(n)e^{inx}`$, because $`\frac1{2\pi}\int\sin(nu)\cot\frac u2du=1`$ for $`n\ge1`$. So $`\gamma'=-|D|f`$. Multiplying by $`aN`$ and using Lemma 5,

```math
\frac1N\sum_jf(p_j)NR_j\to\hat\eta\langle f\rangle-\frac1a\langle\varphi\,|D|f\rangle .
```

By (9), $`\dot\lambda=\frac{2\lambda^2}{1+b}\bigl(\frac{\dot b}\lambda-R_j\bigr)`$ at $`p_j`$. As $`\sum(\dot b^2+R_j^2)\le C/N`$ and $`\sum((\lambda-a)^2+(b-1)^2)\le C/N`$, replacing $`\lambda`$ by $`a`$ and $`b`$ by 1 in the coefficients changes $`\sum_jf(p_j)\dot\lambda(p_j)`$ by at most $`C/N`$. With Lemma 7 (ii) the limit of $`\frac1N\sum f(p_j)N\dot\lambda(p_j)`$ is $`a\beta\langle f\rangle-a^2\hat\eta\langle f\rangle+a\langle\varphi|D|f\rangle`$. Replacing $`f(p_j)`$ by $`f(P_j)`$ costs $`\frac CN\sum_j\frac{|\varphi_j|}N|N\dot\lambda(p_j)|\le C/N`$, since $`\frac1N\sum(N\dot\lambda(p_j))^2\le C`$ by (1) and (6). $`\square`$

**Proposition 11 (lower bound).** If $`S_N`$ is admissible with $`|t_N|^2\le P`$ along a sequence of orders $`N\to\infty`$, then $`\liminf N^2(\frac1{37}-|\det S_N(0)|)\ge\frac{1800}{31487}\,\mathcal E(\mu)`$.

*Proof.* Pass to a subsequence that realises the liminf. If it is infinite there is nothing to prove. By Lemma 3, $`\delta_N=\frac1{37}-|\det S_N(0)|\ge0`$ for every admissible $`S_N`$, so we may assume $`0\le\delta_N\le C/N^2`$, and all lemmas apply after passing to further subsequences. By Lemma 9 (ii), $`|\langle e^{i\varphi}\rangle|\le\sqrt P/(\sqrt T\,t_*)=\mu`$.

Let $`\Lambda_N`$ be the step function equal to $`N\dot\lambda(p_j)`$ on $`[P_j,P_{j+1})`$ if $`j`$ is good, and 0 otherwise. It is bounded in $`L^2`$. Pass to a weak limit $`\Lambda`$. The indices that are not good are $`o(N)`$ in number, so by the Cauchy inequality they contribute $`o(1)`$ to the averages in Lemma 10. Hence $`\langle\Lambda f\rangle=\beta'\langle f\rangle+a\langle\varphi|D|f\rangle`$ for all smooth $`f`$. So $`a|D|\varphi=\Lambda-\beta'\in L^2`$. This means $`\varphi\in H^1`$, and since $`|D|\varphi`$ has mean zero,

```math
\liminf_N\langle\Lambda_N^2\rangle\ge\langle\Lambda^2\rangle=\beta'^2+a^2\langle(|D|\varphi)^2\rangle\ge a^2\langle\varphi'^2\rangle .
```

Let $`j`$ be good. For all real $`y`$, $`a\le\lambda(p_j+y/N)\le\lambda(p_j)+\dot\lambda(p_j)y+\frac12\ddot\lambda(p_j)y^2+C|y|^3`$. Take $`y=-\dot\lambda(p_j)/\ddot\lambda(p_j)`$. By Lemma 9 $`\ddot\lambda(p_j)=0.207+o(1)`$, and $`\dot\lambda(p_j)\to0`$, both uniformly. So $`\lambda(p_j)-a\ge\frac{1-o(1)}{2\cdot0.207}\dot\lambda(p_j)^2`$. Since $`\lambda(p_j)\ge a`$ for all $`j`$,

```math
\liminf_NN^2\cdot\frac1N\sum_j(\lambda(p_j)-a)\ge\frac{1}{0.414}\liminf_N\langle\Lambda_N^2\rangle\ge\frac{0.81}{0.414}\langle\varphi'^2\rangle=\frac{45}{23}\langle\varphi'^2\rangle .
```

From $`\frac1a-\frac1{\bar a}=\frac1N\sum_j\frac{\lambda(p_j)-a}{a\lambda(p_j)}`$ and $`\lambda(p_j)\to a`$ uniformly, $`\bar a-a=(1+o(1))\frac1N\sum_j(\lambda(p_j)-a)`$. In particular $`\bar a\to a`$, so only the behaviour of $`\kappa`$ near $`a`$ matters below. By (2), $`r\le\frac{1-\kappa(\bar a)}{1+\kappa(\bar a)}`$. The derivative of $`s\mapsto\frac{1-\kappa(s)}{1+\kappa(s)}`$ at $`a`$ is $`-\frac{2\kappa'(a)}{(1+\kappa(a))^2}=-\frac{722}{1369}\cdot\frac{20}{361}=-\frac{40}{1369}`$, where $`\kappa'(a)=\frac{2T(T-a^2)}{(T+a^2)^2}=\frac{20}{361}`$. So $`\delta_N\ge(\frac{40}{1369}-o(1))(\bar a-a)`$ and

```math
\liminf N^2\delta_N\ge\frac{40}{1369}\cdot\frac{45}{23}\langle\varphi'^2\rangle=\frac{1800}{31487}\langle\varphi'^2\rangle\ge\frac{1800}{31487}\,\mathcal E(\mu).\qquad\square
```

## 6. The variational problem

**Lemma 12.** For $`0\lt \mu\lt 1`$ the minimum $`\mathcal E(\mu)`$ is attained, it is given by the formula of Theorem 1, and it is continuous and strictly decreasing in $`\mu`$. A minimiser is $`\varphi(x)=2\arcsin(\sqrt m\,\mathrm{sn}(\tfrac{2K}\pi x\,|\,m))`$, which is real analytic and $`2\pi`$-periodic.

*Proof.* *Existence.* Take a minimising sequence and add multiples of $`2\pi`$ so that the means lie in $`[0,2\pi)`$. It is bounded in $`H^1`$, so a subsequence converges weakly in $`H^1`$ and uniformly. The constraint passes to the limit and the energy is weakly lower semicontinuous.

*Equation.* Let $`\varphi`$ be a minimiser. If $`|\langle e^{i\varphi}\rangle|\lt \mu`$, then $`\varphi`$ is a free local minimiser, $`\varphi''=0`$, $`\varphi`$ is constant and $`|\langle e^{i\varphi}\rangle|=1`$, a contradiction. So $`|\langle e^{i\varphi}\rangle|=\mu`$, and adding a constant we get $`\langle e^{i\varphi}\rangle=\mu`$. The derivative of $`|\langle e^{i\varphi}\rangle|^2`$ in direction $`\psi`$ is $`-2\mu\langle\sin\varphi\,\psi\rangle`$. It is not the zero functional, since otherwise $`\sin\varphi=0`$ and the continuous $`\varphi`$ would be constant. So a Lagrange multiplier exists, $`\varphi''=\nu\sin\varphi`$ with real $`\nu`$, and $`\varphi`$ is smooth. $`\nu\ne0`$ because $`\varphi`$ is periodic and not constant. If $`\nu\gt 0`$ replace $`\varphi`$ by $`\varphi+\pi`$. In all cases $`\varphi''=-\omega^2\sin\varphi`$ with $`\omega\gt 0`$ and $`|\langle\cos\varphi\rangle|=\mu`$, $`\langle\sin\varphi\rangle=0`$.

*Solutions.* The quantity $`\frac12\varphi'^2-\omega^2\cos\varphi`$ is constant. A real periodic nonconstant solution (periodic as a real function, not only modulo $`2\pi`$) must have a zero of $`\varphi'`$, and is not an equilibrium or a separatrix. So it oscillates about a point of $`2\pi\mathbb Z`$, which we take to be 0, and up to a shift of $`x`$ it is $`\varphi=2\arcsin(\sqrt m\,\mathrm{sn}(\omega x|m))`$ with $`0\lt m\lt 1`$, of minimal period $`4K/\omega`$. So $`\omega=\frac{2nK}\pi`$ with an integer $`n\ge1`$. With $`\langle\mathrm{sn}^2\rangle=\frac{K-E}{mK}`$,

```math
\langle\cos\varphi\rangle=1-2m\langle\mathrm{sn}^2\rangle=\frac{2E}K-1,\qquad\langle\varphi'^2\rangle=4m\omega^2\langle\mathrm{cn}^2\rangle=\frac{16n^2}{\pi^2}K(E-(1-m)K).
```

*Comparison.* From $`\frac{dE}{dm}=\frac{E-K}{2m}`$ and $`\frac{dK}{dm}=\frac{E-(1-m)K}{2m(1-m)}`$,

```math
\frac d{dm}\frac EK=-\frac{(E-(1-m)K)^2+m(1-m)K^2}{2m(1-m)K^2}\lt 0,\qquad\frac d{dm}(E-(1-m)K)=\frac K2\gt 0 .
```

$`K`$ increases, and $`E-(1-m)K`$ is positive since it vanishes at $`m=0`$. So the energy increases strictly with $`m`$ and $`n`$, while $`\frac{2E}K-1`$ decreases strictly from 1 to $`-1`$. The condition $`\frac{2E}K-1=\pm\mu`$ has one solution for each sign, and the one for $`+\mu`$ is smaller. The least energy is $`n=1`$ with $`\frac{2E}K-1=\mu`$. The solution $`m`$ depends continuously on $`\mu`$ and decreases strictly, so $`\mathcal E`$ is continuous and strictly decreasing. $`\square`$

The equation $`\frac{2E}K-1=\mu`$ and the wavelike critical curves are classical for pinned elastica (see Yoshizawa in `sources.md`). There the global minimiser is half a period. It is excluded here because $`\varphi`$ must be periodic. We claim no novelty for this section.

## 7. The upper bound

**Proposition 13.** $`\limsup N^2\Delta_N(P)\le\frac{1800}{31487}\,\mathcal E(\mu)`$.

*Proof.* Fix $`0\lt \mu'\lt \mu`$ and $`\sigma\gt 0`$. Let $`\varphi`$ be the minimiser of Lemma 12 for $`\mu'`$ and $`h=|D|\varphi`$. Both are smooth. Put, for $`j=1,\dots,N`$,

```math
p_j=P_j+\frac{\varphi(P_j)}N,\quad\epsilon_j=\frac{45}{23}h(P_j)^2+\sigma,\quad a_j=a+\frac{\epsilon_j}{N^2},\quad\bar a=\Bigl(\frac1N\sum_j\frac1{a_j}\Bigr)^{-1},\quad w_j=\frac{\bar a}{Na_j}.
```

For large $`N`$ the $`p_j`$ are distinct. Let $`F=\sum_jw_jK_{e^{ip_j}}`$ and $`Z=\frac{F-1}{F+1}`$. $`F`$ has positive real part in the disk and is imaginary on the circle away from the poles, so $`Z`$ is a rational inner function, analytic on the closed disk. As $`\sum w_j=1`$, $`F(0)=1`$ and $`Z(0)=0`$. The degree of $`Z`$ is $`N`$, and $`Z=1`$ exactly at the $`e^{ip_j}`$. Write $`Z=e^{i\psi}`$, so $`F/i=\cot\frac\psi2`$. Comparing residues at $`p_j`$, $`\frac{d\psi}{d\theta}=\frac1{w_j}`$, that is $`\dot\psi(p_j)=\frac1{Nw_j}=\frac{a_j}{\bar a}`$.

Take the network $`S_N(z)=S^{\bar a}(Z(z))`$ with the cell of Lemma 8 at $`\alpha=\bar a`$. It is symmetric, rational, inner, with $`|t|^2\ge T`$ on the circle, and $`\arg t=\phi_{\bar a}(\psi)`$ increases by $`2\pi N`$, so the winding number is $`N`$. Its determinant at 0 has modulus $`r_N=\frac{1-\kappa(\bar a)}{1+\kappa(\bar a)}`$. The normalised delay is $`\lambda=\phi_{\bar a}'(\psi)\dot\psi`$.

*Step 1: local convergence.* We claim that $`Z(e^{i(p_j+x/N)})\to e^{ix}`$ uniformly in $`j`$ and in complex $`|x|\le7`$ with $`|\mathrm{Im}\,x|\le1`$. Let first $`x`$ have distance at least $`\frac12`$ from $`2\pi\mathbb Z`$. We compare $`F/i=\sum_lw_l\cot\frac{p_j+x/N-p_l}2`$ with $`\frac1N\sum_l\cot\frac{x/N-P_{l-j}}2=\cot\frac x2`$. The weights differ from $`\frac1N`$ by $`O(N^{-3})`$ and the cotangents are $`O(N)`$, so replacing the weights costs $`O(N^{-1})`$. The arguments differ by $`\frac{\varphi(P_j)-\varphi(P_l)}{2N}=O(\frac{|j-l|_N}{N^2})`$, and the derivative of the cotangent between them is $`O(\frac{N^2}{(1+|j-l|_N)^2})`$. So replacing the nodes costs $`\frac CN\sum_l\frac1{1+|j-l|_N}=O(\frac{\log N}N)`$. Hence $`F\to i\cot\frac x2=\frac{1+e^{ix}}{1-e^{ix}}`$, $`F+1\to\frac2{1-e^{ix}}`$, which is bounded away from 0, and $`Z\to e^{ix}`$ there. On a circle $`|x-2\pi i'|=\frac12`$, $`i'`$ an integer, $`F+1`$ is close to $`\frac2{1-e^{ix}}`$, which has winding number $`-1`$. Inside, $`F+1`$ has exactly one pole for large $`N`$, so it has no zero, and $`Z=1-\frac2{F+1}`$ is analytic there. The maximum principle extends the convergence to the disk. By Cauchy's estimates $`\psi(p_j+x/N)\to x`$ with all derivatives, uniformly for real $`|x|\le6`$ and all $`j`$. As $`\bar a\to a`$, $`\lambda(p_j+x/N)\to\phi_a'(x)`$ with all derivatives, uniformly.

*Step 2: slope at the contacts.* Let $`\rho_j`$ be the constant term of $`F/i`$ at $`p_j`$ in $`x`$. From $`\cot\frac\psi2`$ with $`\psi=\dot\psi x+\frac12\ddot\psi x^2+\dots`$ we get $`\rho_j=-\ddot\psi(p_j)/\dot\psi(p_j)^2`$. On the other hand $`\rho_j=\sum_{l\ne j}w_l\cot\frac{p_j-p_l}2=\frac1N\sum_{l\ne j}\cot\frac{p_j-p_l}2+O(\frac{\log N}{N^2})`$. Expand at $`P_j-P_l`$. The zeroth order terms cancel in pairs. The second order terms are at most $`\frac CN\sum_l\frac{N^3}{|j-l|_N^3}\cdot\frac{|j-l|_N^2}{N^4}=O(\frac{\log N}{N^2})`$. The first order terms are $`-\frac1N\cdot\frac1N\sum_{l\ne j}(\varphi(P_j)-\varphi(P_l))\frac12\csc^2\frac{P_j-P_l}2`$. Pairing $`l=j+i`$ with $`l=j-i`$, the summand becomes the smooth function $`\frac12[2\varphi(P_j)-\varphi(P_j+u)-\varphi(P_j-u)]\frac12\csc^2\frac u2`$ of $`u=P_i`$. So the average converges uniformly in $`j`$ to $`\frac1{2\pi}\int\frac12[2\varphi(P_j)-\varphi(P_j+u)-\varphi(P_j-u)]\frac12\csc^2\frac u2\,du=|D|\varphi(P_j)`$. The last equality holds for $`e^{inx}`$ since $`\frac1{2\pi}\int\frac{1-\cos nu}{2\sin^2(u/2)}du=|n|`$ (Fejér kernel). Hence $`\rho_j=-\frac{h(P_j)+o(1)}N`$ and $`N\ddot\psi(p_j)=h(P_j)+o(1)`$, uniformly in $`j`$. By (11) $`\phi_{\bar a}`$ is odd, so $`\phi_{\bar a}''(0)=0`$, and by (13) $`\phi_{\bar a}'(0)=\frac k{1+d}=\bar a`$. Therefore

```math
\lambda(p_j)=a_j,\qquad N\dot\lambda(p_j)=\bar aN\ddot\psi(p_j)=a\,h(P_j)+o(1).
```

*Step 3: the delay constraints.* As $`\phi_a'\lt A`$ on the circle, step 1 gives $`\lambda\lt A`$ for large $`N`$ (every point of the circle is $`p_j+x/N`$ with some $`j`$ and $`|x|\le6`$). For the lower bound fix $`0\lt \epsilon\lt 1`$. For $`\epsilon\le|x|\le\frac{3\pi}2`$ we have $`\phi_a'(x)\gt a`$ by Lemma 8, so $`\lambda\gt a`$ for large $`N`$. Every point of the circle is within $`\frac{3\pi}2\cdot\frac1N`$ of some $`p_j`$ for large $`N`$, since consecutive $`p_j`$ have distance $`\frac{2\pi+o(1)}N`$. Let $`|x|\le\epsilon`$. With $`q_\epsilon=\min_{|x|\le\epsilon}\phi_a'''(x)-\epsilon`$, step 1 gives $`\ddot\lambda\ge q_\epsilon`$ for large $`N`$, and $`q_\epsilon\to0.207`$ as $`\epsilon\to0`$. So

```math
\lambda(p_j+x/N)\ge a_j+\dot\lambda(p_j)x+\tfrac12q_\epsilon x^2\ge a+\frac1{N^2}\Bigl[\sigma+\frac{45}{23}h(P_j)^2-\frac{(a\,h(P_j)+o(1))^2}{2q_\epsilon}\Bigr].
```

As $`\frac{a^2}{2\cdot0.207}=\frac{45}{23}`$ and $`h`$ is bounded, the bracket is positive when $`\epsilon`$ is small enough (depending on $`\sigma`$ and $`\sup|h|`$) and $`N`$ is large. So $`S_N`$ is admissible.

*Step 4: slot and cost.* As in Lemma 9 (ii), with step 1 in place of Lemma 9 (i), $`|t_N|\to\sqrt T\,t_*|\langle e^{i\varphi}\rangle|=\sqrt T\,t_*\mu'\lt \sqrt P`$. So $`|t_N|^2\le P`$ for large $`N`$. In particular the set in the definition of $`\Delta_N(P)`$ is not empty for large $`N`$. Finally $`N^2(\bar a-a)\to\frac{45}{23}\langle h^2\rangle+\sigma`$ and, as at the end of Proposition 11,

```math
N^2\Delta_N(P)\le N^2\Bigl(\frac1{37}-r_N\Bigr)\to\frac{40}{1369}\Bigl(\frac{45}{23}\langle\varphi'^2\rangle+\sigma\Bigr)=\frac{1800}{31487}\mathcal E(\mu')+\frac{40\sigma}{1369} .
```

Let $`\sigma\to0`$ and $`\mu'\to\mu`$, using the continuity of $`\mathcal E`$. $`\square`$

## 8. End of the proof

For large $`N`$ choose admissible $`S_N`$ with $`|t_N|^2\le P`$ and $`|\det S_N(0)|\ge\sup-N^{-3}`$. Proposition 11 gives $`\liminf N^2\Delta_N(P)\ge\frac{1800}{31487}\mathcal E(\mu)`$. Proposition 13 gives the matching upper bound. With Lemma 12 this proves Theorem 1. The digits in the corollary come from an exact rational enclosure (claim 1 of `verify.py`). In it the factors $`\pi`$ cancel: with $`\hat K=2K/\pi=\sum c_n^2m^n`$ and $`\hat E=2E/\pi=1-\sum_{n\ge1}\frac{c_n^2m^n}{2n-1}`$, $`c_n=\binom{2n}n4^{-n}\le1`$, one has $`\frac{2E}K-1=\frac{2\hat E}{\hat K}-1`$ and $`\mathcal E=4\hat K(\hat E-(1-m)\hat K)`$. The tail after the terms $`n\lt M`$ is at most $`\frac{m^M}{1-m}`$ in both series. The monotonicity in $`m`$ (Lemma 12) turns an enclosure of $`m`$ into one of $`\mathcal E`$. $`\blacksquare`$

## 9. Finite networks (claim 5)

A certificate is a list of integers $`Q_0,\dots,Q_{N-1}`$ and a rational $`\bar a`$. Put $`Q(z)=\sum Q_iz^i`$ and $`Z(z)=z^NQ(1/z)/Q(z)`$. If $`Q_0\gt \sum_{i\ge1}|Q_i|`$, then $`Q`$ has no zero in the closed disk, so $`Z`$ is inner of degree $`N`$ with $`Z(0)=0`$ (the degree of $`Q`$ is below $`N`$). The network is $`S^{\bar a}(Z)`$. Then $`|t|^2\ge T`$, the winding number is $`N`$ and $`|\det S(0)|=\frac{1-\kappa(\bar a)}{1+\kappa(\bar a)}`$ by Lemma 8. On the circle let $`H=|Q|^2`$, $`G=\mathrm{Re}(z^{-N}Q^2)=\mathrm{Re}(Z)\,|Q|^2`$ and $`\mathcal L=NH-2\mathrm{Re}(zQ'\bar Q)`$, which is $`|Q|^2`$ times the phase speed of $`Z`$. By (13)

```math
\tau=\frac{k\,\mathcal L\,(H+dG)}{(G+dH)^2+k^2(H^2-G^2)} .
```

The denominator is positive. So the two delay bounds say that two polynomials in $`\cos\theta`$ with rational coefficients are positive on $`[-1,1]`$. The program proves this with Bernstein coefficients and bisection in integers. Coefficients are only rounded down, which is the safe direction since Bernstein basis functions are nonnegative. The coefficient $`t_N`$ is computed by exact integer recursion. In the variable $`Z`$ the program uses $`t^{\alpha}(z)=\sqrt T\,(1+R)\frac{z+d(1+z^2)/2}{1+(1+R)dz+Rz^2}`$ with $`R=\frac{1-k}{1+k}`$. This is (12) after multiplication of numerator and denominator by $`\frac{k(1-z^2)}{2(1+k)}`$, with $`\frac1\alpha=\frac{1+d}k`$ and $`\frac\alpha T=\frac{1-d}k`$.
