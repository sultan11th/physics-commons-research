# The limiting coefficient of $`C_N/\log N`$ lies in $`[0.115515,\,0.1155173]`$

## 0. Statement

$`H_N`$ is the matrix with corner entry $`0`$, border $`v_j=\sqrt{a_j/N}`$ and diagonal $`t_j=-\frac12+\frac{j-1/2}N`$, $`a_j\gt 0`$ arbitrary and allowed to depend on $`N`$. $`w_k=|\langle e_0,\psi_k\rangle|^2`$, $`R_N=\sum_{k=0}^N w_k^2`$, $`D_N=1/R_N`$, and $`C_N`$ is the infimum of $`\max a/\min a`$ subject to $`D_N\ge 0.9(N+1)`$. Logarithms are natural and $`b=1/2`$.

A **continuum pair** $`(q,\rho)`$ consists of densities $`q,\rho\ge0`$ on $`[-b,b]`$ with $`q`$ bounded, $`\int\rho=1`$, $`\int\rho^2\le 10/9`$, $`E(q)=\max_\pm\int\frac{q(t)}{b\mp t}dt\lt b`$ and

```math
\int\frac{\rho(t)}{z-t}dt=\Big(z-\int\frac{q(t)}{z-t}dt\Big)^{-1}\qquad(\operatorname{Im}z\ne0). \tag{1}
```

$`c_*`$ is the infimum of $`\|q\|_\infty/(1-2E(q))`$ over all continuum pairs. No reflection symmetry is assumed.

**Theorem.** 
With $`L=\frac{115515}{1000000}=0.115515`$ and $`U=\frac{1155173}{10000000}=0.1155173`$,

```math
L\le c_*\le U,\qquad L\le\liminf_N\frac{C_N}{\log N}\le\limsup_N\frac{C_N}{\log N}\le U,\qquad U-L=2.3\cdot10^{-6}.
```

The problem's source ([proof.md](https://github.com/DelicateNorman/mode-spreading/blob/75514f7c034a7f075e0ef56a091b4fb59fe12f14/proof.md), §§14 to 18) proves that the limit exists and equals $`c_*`$. With that theorem the limit lies in the stated interval of width $`2.3\cdot10^{-6}`$. The question asks for width at most $`10^{-4}`$. The two displayed chains are proved here in full and do not use it. The necessary side in Section 1 and the floor construction in Section 6 follow the ideas of that source (its §§3, 4, 7 to 9, 18), written out again for completeness. The new parts are the lower bound (Sections 2 to 4) and the exact trigonometric design (Section 5).

Numerical facts are checked by `verify.py` and are quoted as Claims 1 to 5. Section 7 explains why its arithmetic is rigorous.

## 1. From finite designs to continuum pairs

**Lemma 1.** If $`\liminf C_N/\log N\lt c`$, then there is a continuum pair with $`\|q\|_\infty/(1-2E(q))\le c`$. Hence $`\liminf C_N/\log N\ge c_*`$.

*Proof.* On a subsequence of $`N`$ choose feasible designs with $`\max a/\min a\le c\log N`$. Put $`M_N=\max a_j`$. Let $`F_N(z)=z-\frac1N\sum_j\frac{a_j}{z-t_j}`$. Then $`\langle e_0,(z-H_N)^{-1}e_0\rangle=1/F_N(z)`$. On each of the $`N+1`$ intervals between and outside the $`t_j`$ the function $`F_N`$ increases from $`-\infty`$ to $`+\infty`$, so it has one simple zero $`\lambda`$ there. These are the $`N+1`$ eigenvalues, and

```math
\frac1{w(\lambda)}=F_N'(\lambda)=1+\frac1N\sum_j\frac{a_j}{(\lambda-t_j)^2}. \tag{2}
```

Feasibility says $`(N+1)\sum w^2\le10/9`$, so every weight is $`O(N^{-1/2})`$.

*Outer roots.* Let $`\lambda\gt t_N`$ be the largest root and $`d=\lambda-t_N`$. By (2) and $`F_N(\lambda)=0`$, $`\frac1w\le1+\frac1d\cdot\frac1N\sum_j\frac{a_j}{\lambda-t_j}=1+\frac{\lambda}{d}=2+\frac{t_N}d`$. So $`d(1-2w)\le w\,t_N`$ and $`d=O(N^{-1/2})`$. In particular $`\lambda\to b`$. The smallest root is treated by reflection.

*The cap.* We have $`\frac1N\sum_j\frac1{\lambda-t_j}=\sum_{k=0}^{N-1}\frac1{Nd+k}\ge\int_0^N\frac{dx}{Nd+x}=\log\frac{1+d}d\ge\frac12\log N-O(1)`$. Since $`a_j\ge M_N/(c\log N)`$, the equation $`\lambda=\frac1N\sum\frac{a_j}{\lambda-t_j}`$ gives $`\limsup M_N\le 2bc=c`$. Pass to a subsequence with $`M_N\to M`$.

*Limits.* Write $`a_j=\frac{M_N}{c\log N}+a_j'`$ with $`a_j'\ge0`$. The measures $`\frac1N\sum a_j\delta_{t_j}`$ and $`\frac1N\sum a'_j\delta_{t_j}`$ are bounded by $`M_N`$ times $`\frac1N\sum\delta_{t_j}`$. On a further subsequence both converge weakly to the same measure $`q\,dt`$ with $`0\le q\le M`$. In the equation for the upper root the constant part contributes at least $`\frac{M}{2c}-o(1)`$. For each $`\eta\gt 0`$ the terms $`a'_j`$ with $`t_j\le b-\eta`$ contribute in the limit at least $`\int_{-b}^{b-\eta'}\frac{q}{b-t}dt`$ for every $`\eta'\gt \eta`$. Letting $`\eta\to0`$, and reflecting for the other edge,

```math
E_\pm(q)+\frac M{2c}\le b,\qquad E_\pm(q)=\int\frac{q(t)}{b\mp t}dt. \tag{3}
```

*The density $`\rho`$.* Each of the $`N-1`$ interior gaps has length $`1/N`$ and holds one root. Let $`\rho_N`$ be equal to $`Nw`$ on that gap, with the weight of its root. Then $`\int\rho_N^2\le N\sum w^2\le\frac{N}{N+1}\cdot\frac{10}9`$. A subsequence converges weakly in $`L^2`$ to $`\rho\ge0`$ with $`\int\rho^2\le10/9`$. Moving each interior weight within its own gap changes integrals of continuous functions by $`o(1)`$, and the two outer weights tend to $`0`$. So the spectral measures $`\sum w\,\delta_\lambda`$ converge weakly to $`\rho\,dt`$, $`\int\rho=1`$, and $`1/F_N(z)=\sum\frac{w}{z-\lambda}`$ passes to the limit (1) for $`\operatorname{Im}z\ne0`$. The right side of (1) is finite because $`z-\int\frac{q}{z-t}`$ has nonzero imaginary part.

*Moment.* $`\sum w\lambda^2=\langle e_0,H_N^2e_0\rangle=\frac1N\sum a_j\le M_N`$, so $`M\ge\int t^2\rho\gt 0`$ by the weak limit. By (3), $`1-2E(q)\ge M/c\gt 0`$. So $`(q,\rho)`$ is a continuum pair and $`\|q\|_\infty/(1-2E(q))\le M/(1-2E(q))\le c`$. $`\square`$

## 2. Four consequences of the transform identity

Let $`(q,\rho)`$ be a continuum pair with $`M=\|q\|_\infty`$. Extend $`\rho`$ by $`0`$ to the line. Let $`H\rho(t)=\mathrm{pv}\!\int\frac{\rho(s)}{t-s}ds`$ and $`g=H\rho-i\pi\rho`$. For real functions in $`L^2(\mathbb R)`$ the operator $`H`$ is antisymmetric and $`\|Hf\|=\pi\|f\|`$.

**Lemma 2.**

(a) $`\rho\le M|g|^2`$ almost everywhere on the band.

(b) With $`W(t)=\frac12\big[\frac1{b-t}+\frac1{b+t}\big]=\frac2{1-4t^2}`$ one has $`\int W\rho\le\frac{2}{1-2E(q)}`$. So the cost satisfies $`\frac{M}{1-2E(q)}\ge\frac M2\int W\rho`$.

(c) $`\int_{\mathbb R}|g|^2=2\pi^2\int\rho^2`$, and the same holds for any real $`f\in L^2`$ supported on the band in place of $`\rho`$, with $`g`$ replaced by $`Hf-i\pi f`$.

(d) $`M\ge\int t^2\rho\,dt\ge\frac1{12}-\frac1{\sqrt{1620}}\gt 0.058`$.

*Proof.* (a) Both sides of (1) have boundary values almost everywhere as $`z\to t+i0`$, since $`\rho,q\in L^2`$. This gives $`g\cdot(t-Hq+i\pi q)=1`$ almost everywhere. So $`g\neq0`$ and $`\pi q=\operatorname{Im}(1/g)=\pi\rho/|g|^2`$. Hence $`\rho=q|g|^2\le M|g|^2`$.

(b) For real $`x\gt b`$ we have $`\int\frac{q}{x-t}\le E_+(q)\lt b\lt x`$. So the right side of (1) is analytic near $`x`$, and (1) holds at $`x`$ by continuation. Let $`x\downarrow b`$. By monotone convergence $`\int\frac{\rho}{b-t}=\frac1{b-E_+(q)}\le\frac1{b-E(q)}=\frac2{1-2E(q)}`$. The same argument at $`-b`$ gives the other edge. Take the mean.

(c) $`\|Hf\|^2=\pi^2\|f\|^2`$.

(d) Expand (1) at infinity. The left side is $`\frac1z+\frac{m_1}{z^2}+\frac{m_2}{z^3}+\dots`$ with $`m_k=\int t^k\rho`$. Its reciprocal is $`z-m_1-\frac{m_2-m_1^2}z+\dots`$, and it equals $`z-\frac{\int q}z-\dots`$. So $`m_1=0`$ and $`\int q=m_2`$. As the band has length one, $`M\ge\int q=m_2`$. Further $`\|\rho-1\|_2^2=\int\rho^2-1\le\frac19`$ and $`\|t^2-\frac1{12}\|_2^2=\frac1{80}-\frac1{144}=\frac1{180}`$. So $`m_2=\frac1{12}+\int(\rho-1)(t^2-\tfrac1{12})\ge\frac1{12}-\frac1{3\sqrt{180}}=\frac1{12}-\frac1{\sqrt{1620}}`$. The comparison with $`0.058`$ is checked in exact arithmetic in Claim 4. $`\square`$

## 3. The dual functional

Let $`\mathcal C`$ be the set of all probability densities $`\rho\in L^2`$ on the band with $`\int W\rho\lt \infty`$. By Lemma 2 the $`\rho`$ of every continuum pair lies in $`\mathcal C`$. Fix a number $`\alpha\gt 0`$ and a bounded function $`\kappa\ge0`$ on the band. For $`s\gt 0`$ and $`\rho\in\mathcal C`$ put

```math
F_s(\rho)=\int W\rho+\alpha\Big(\int\rho^2-\frac{10}9\Big)-\int\kappa\,\big(|g|^2-s\rho\big),\qquad D(s)=\inf_{\rho\in\mathcal C}F_s(\rho).
```

**Lemma 3.** For a continuum pair with $`\|q\|_\infty=M`$ and $`s=1/M`$ the cost is at least $`\frac{D(s)}{2s}`$.

*Proof.* $`\int\rho^2\le\frac{10}9`$, and $`|g|^2-s\rho\ge0`$ by Lemma 2(a). So $`\int W\rho\ge F_s(\rho)\ge D(s)`$. Use Lemma 2(b). $`\square`$

**Lemma 4 (intervals of $`M`$).** Let $`0\lt s_1\lt s_2`$ and $`L\gt 0`$. If $`D(s_1)\ge2Ls_1`$ and $`D(s_2)\ge2Ls_2`$ with the same $`\alpha,\kappa`$, then $`D(s)\ge2Ls`$ for all $`s\in[s_1,s_2]`$.

*Proof.* For fixed $`\rho`$ the number $`F_s(\rho)`$ is an affine function of $`s`$. So $`D`$ is an infimum of affine functions and is concave. $`D(s)-2Ls`$ is concave and nonnegative at both ends. $`\square`$

**Lemma 5 (explicit lower bound).** Suppose $`\beta:=\alpha-2\pi^2\sup\kappa\gt 0`$. Let $`\rho_0`$ be a bounded real function on the band with $`\int\rho_0=1`$, $`W\rho_0\in L^1`$ and $`H\rho_0`$ bounded. The sign of $`\rho_0`$ is free. Let $`m_0\in\mathbb R`$ and

```math
r=W+2\alpha\rho_0+2H(\kappa H\rho_0)-2\pi^2\kappa\rho_0+s\kappa-m_0 .
```

Assume $`r_-=\max(-r,0)`$ is bounded. Then, with $`g_0=H\rho_0-i\pi\rho_0`$,

```math
D(s)\ \ge\ m_0-\frac{10}9\alpha-\alpha\int\rho_0^2+\int\kappa|g_0|^2-\int r_-(\rho_0)_+-\frac1{4\beta}\int r_-^2 .
```

*Proof.* Let $`\rho\in\mathcal C`$ and $`\delta=\rho-\rho_0\in L^2`$, so $`\int\delta=0`$. $`F_s`$ is a quadratic functional. Its second order part is $`\alpha\int\delta^2-\int\kappa|H\delta-i\pi\delta|^2`$. By Lemma 2(c) it is at least $`\alpha\|\delta\|^2-2\pi^2\sup\kappa\,\|\delta\|^2=\beta\|\delta\|^2`$. Its first order part at $`\rho_0`$ is $`\int(r+m_0)\delta=\int r\delta`$. Here the derivative of $`-\int\kappa(H\rho)^2`$ is $`-2\int\kappa H\rho_0\,H\delta=2\int H(\kappa H\rho_0)\,\delta`$, by antisymmetry of $`H`$. All products are integrable because $`W\rho,W\rho_0\in L^1`$ and the other terms are in $`L^2`$. So

```math
F_s(\rho)\ge F_s(\rho_0)+\int r\rho-\int r\rho_0+\beta\|\delta\|^2 .
```

As $`\rho\ge0`$, $`\int r\rho\ge-\int r_-\rho=-\int r_-\delta-\int r_-\rho_0\ge-\frac{\|r_-\|^2}{4\beta}-\beta\|\delta\|^2-\int r_-(\rho_0)_+`$. Hence

```math
F_s(\rho)\ge F_s(\rho_0)-\int r\rho_0-\int r_-(\rho_0)_+-\frac{\|r_-\|^2}{4\beta}.
```

Finally insert the definition of $`r`$. With $`\int\rho_0H(\kappa H\rho_0)=-\int\kappa(H\rho_0)^2`$ one gets $`\int r\rho_0=\int W\rho_0+2\alpha\int\rho_0^2-2\int\kappa|g_0|^2+s\int\kappa\rho_0-m_0`$. So $`F_s(\rho_0)-\int r\rho_0=m_0-\frac{10}9\alpha-\alpha\int\rho_0^2+\int\kappa|g_0|^2`$. $`\square`$

The competitor $`\rho`$ in this proof is arbitrary in $`\mathcal C`$. The certificates below use even $`\rho_0`$ and $`\kappa`$, which is a choice of the certificate and not an assumption on $`\rho`$ or $`q`$.

## 4. The certificates and the lower bound

**Trigonometric form.** Put $`t=\frac12\cos\theta`$, $`0\lt \theta\lt \pi`$, $`dt=\frac12\sin\theta\,d\theta`$ in absolute value. If $`f=\sum_{n\ge1}f_n\sin n\theta`$ is a finite sum on the band, extended by $`0`$, then

```math
\int\frac{f(s)}{z-s}ds=\pi\sum f_n\omega^n,\quad z=\tfrac14(\omega+\omega^{-1}),\ |\omega|\lt 1,\qquad Hf=\pi\sum f_n\cos n\theta \text{ on the band}. \tag{4}
```

Indeed $`\frac{\sin\varphi}{2(z-\frac12\cos\varphi)}=2\sum_{n\ge1}\omega^n\sin n\varphi`$ by the geometric series. The first formula follows by orthogonality of the sines. The upper boundary value at $`t=\frac12\cos\theta`$ corresponds to $`\omega\to e^{-i\theta}`$, where it equals $`\pi\sum f_n(\cos n\theta-i\sin n\theta)=Hf-i\pi f`$.

The certificates use rational numbers $`a_n`$ ($`n`$ odd, $`a_1=4`$, $`n\le901`$), $`\alpha'`$, $`p_j`$ ($`0\le j\le40`$), $`m_0`$ and $`\sigma`$, with

```math
\pi\rho_0=R=\sum a_n\sin n\theta,\quad H\rho_0=C=\sum a_n\cos n\theta,\quad \alpha=\pi\alpha',\quad \kappa=\frac{\lambda}{2\pi},\quad\lambda=\sin\theta\sum_jp_j\cos2j\theta,\quad s=2\pi\sigma .
```

Then $`\int\rho_0=\frac{a_1}4=1`$. Let $`\widetilde{\lambda C}`$ be the cosine sum obtained from the finite sine sum $`\lambda C`$ by $`\sin n\theta\mapsto\cos n\theta`$. By (4), $`2H(\kappa H\rho_0)=\widetilde{\lambda C}`$. So

```math
r=\frac2{\sin^2\theta}+2\alpha'R+\widetilde{\lambda C}-\lambda R+\sigma\lambda-m_0, \tag{5}
```

which is $`2/\sin^2\theta`$ plus a trigonometric polynomial with rational coefficients. In particular $`r_-`$ is bounded. All hypotheses of Lemma 5 hold, because $`\rho_0`$ is $`O(\sin\theta)`$ and $`C`$ is bounded. The bound of Lemma 5 becomes

```math
D(2\pi\sigma)\ge m_0-\frac{10\pi}9\alpha'-\frac{\alpha'}{2\pi}\int_0^\pi R^2\sin\theta\,d\theta+\frac1{4\pi}\int_0^\pi\lambda\,(R^2+C^2)\sin\theta\,d\theta-\frac1{2\pi}\int_0^\pi r_-\Big(R_++\frac{r_-}{4(\alpha'-\sup\lambda)}\Big)\sin\theta\,d\theta . \tag{6}
```

The condition $`\beta\gt 0`$ reads $`\alpha'\gt \sup\lambda`$, since $`\beta=\pi(\alpha'-\sup\lambda)`$. The first two integrals are explicit. If $`R^2=\sum e_k\cos k\theta`$ (only even $`k`$ occur), then $`\int_0^\pi R^2\sin\theta\,d\theta=\sum e_k\frac{2}{1-k^2}`$, a rational number. The second integral is $`\pi`$ times the constant Fourier coefficient of $`\lambda\sin\theta\,(R^2+C^2)`$, also rational up to the factor $`\pi`$. Only the last integral needs cells. It is not negligible. The number $`m_0`$ is chosen so that $`r`$ is slightly negative on almost all of the mass of $`\rho_0`$ (about $`99.94`$ percent in floating point, with $`\int r_-\rho_0\approx0.005`$). In units of $`D/(2s)`$ the linear part of the integral is between $`1.5\cdot10^{-4}`$ and $`2.6\cdot10^{-4}`$, and the quadratic part is below $`10^{-7}`$. The linear part is much larger than the margin of Claim 3. Most of it is balanced by the larger $`m_0`$ in the first term of (6), since $`\int\rho_0=1`$. The checker therefore bounds the whole integral rigorously from above (Section 7).

**The three blocks.** With $`M=1/s=1/(2\pi\sigma)`$ the file `lower_cert.json` holds three multipliers $`(\alpha',p)`$, each with reference data $`(a,m_0)`$ at both ends of an interval of $`\sigma`$.

| block | $`\sigma`$ interval | $`M`$ interval (rounded) | certified $`D(s)/(2s)`$ at the left and right end of the $`\sigma`$ interval |
|---|---|---|---|
| C | $`[1.3767,\,2.2638]`$ | $`[0.070304,\,0.115606]`$ | $`\ge0.12235`$, $`\ge0.1155217`$ |
| B | $`[2.2638,\,2.2769]`$ | $`[0.069900,\,0.070304]`$ | $`\ge0.1155157`$, $`\ge0.1155154`$ |
| A | $`[2.2769,\,2.7441]`$ | $`[0.057999,\,0.069900]`$ | $`\ge0.1155182`$, $`\ge0.11669`$ |

*Claim 2* certifies $`\lambda\ge0`$ and $`\alpha'\gt \sup\lambda`$ for each block. *Claim 3* certifies $`\frac{D(s)}{2s}\ge L`$ at all six ends, from (6). *Claim 4* certifies that the intervals are adjacent, that $`\frac1{2\pi\cdot1.3767}\ge L`$ and that $`\frac1{2\pi\cdot2.7441}\le0.058`$.

**Proposition 6.** Every continuum pair has cost at least $`L=0.115515`$. So $`c_*\ge L`$, and $`\liminf C_N/\log N\ge L`$ by Lemma 1.

*Proof.* Let $`M=\|q\|_\infty`$. If $`M\ge L`$ the cost is at least $`M\ge L`$, because $`0\lt 1-2E(q)\le1`$. Otherwise $`0.058\lt M\lt L`$ by Lemma 2(d). By Claim 4, $`s=1/M`$ lies in one of the three intervals. Claims 2 and 3 with Lemma 5 give $`D\ge2Ls`$ at its two ends, and Lemma 4 gives $`D(s)\ge2Ls`$. Lemma 3 finishes the proof. $`\square`$

## 5. The upper bound: an exact design

The file `upper_cert.json` holds rational $`a_n`$, $`n`$ odd, $`a_1=4`$, $`n\le1001`$, and $`M=0.07006002`$. Put $`R=\sum a_n\sin n\theta`$, $`C=\sum a_n\cos n\theta`$, $`\rho=R/\pi`$ and $`A=\sum a_n`$. *Claim 1* certifies

```math
\frac{R}{\sin\theta}\gt 0,\qquad M(R^2+C^2)-\frac R\pi\gt 0\quad\text{on }[0,\pi],\qquad\int\rho^2=\frac1{2\pi^2}\int_0^\pi R^2\sin\theta\,d\theta\lt \frac{10}9,\qquad\frac{MA}2\lt U .
```

At the ends $`R/\sin\theta`$ is understood as the cosine polynomial $`\sum a_n\big(1+2\sum_{j\le(n-1)/2}\cos2j\theta\big)`$.

**Lemma 7.** Let $`\gamma(\omega)=\sum a_n\omega^n`$. There is a continuous $`q`$ on the band with $`(q,\rho)`$ a continuum pair, and

```math
q=\frac{\rho}{|g|^2},\quad g=C-iR,\quad 0\lt q\le M\text{ inside},\quad q(\pm b)=0,\quad E_+(q)=E_-(q)=b-\frac1A .
```

So $`\frac{\|q\|_\infty}{1-2E(q)}\le\frac{MA}2\lt U`$ and $`c_*\le U`$. Moreover $`q`$ is Hölder continuous of order $`\frac12`$, and $`t-H q(t)=\operatorname{Re}\frac1{g}`$ extends continuously to the closed band.

*Proof.* $`\rho\gt 0`$ inside the band and $`\int\rho=\frac{a_1}4=1`$. By (4) the transform of $`\rho`$ is $`G(z)=\gamma(\omega)`$ with $`z=J(\omega)=\frac14(\omega+\omega^{-1})`$. The function $`\gamma`$ has no zero in $`0\lt |\omega|\le1`$. For $`|\omega|\lt 1`$ this is because $`G`$ is the transform of a probability density: $`\operatorname{Im}G\ne0`$ off the real line, and $`G\ne0`$ for real $`|z|\gt b`$ by sign. For $`\omega=e^{\pm i\theta}`$, $`0\lt \theta\lt \pi`$, the imaginary part is $`\pm R\neq0`$. At $`\omega=\pm1`$ the value is $`\pm A`$, and $`A\gt 2\gt 0`$. Since $`a_1=4`$ and $`a_2=0`$, $`\frac1{\gamma(\omega)}=\frac1{4\omega}+O(\omega)`$ near $`0`$. So $`S(\omega)=J(\omega)-\frac1{\gamma(\omega)}`$ is analytic in a neighbourhood of the closed disk, has real coefficients and vanishes at $`0`$. Write $`S=\sum s_n\omega^n`$ and define $`q=\frac1\pi\sum s_n\sin n\theta`$. The coefficients decay geometrically, so (4) holds for this series by uniform convergence, and $`\int\frac{q}{z-t}dt=S(\omega)`$. This is (1). On the circle, $`\pi q=-\operatorname{Im}S(e^{-i\theta})=\operatorname{Im}\frac1{g}=\frac{R}{|g|^2}`$, as $`J`$ is real there. So $`q=\rho/|g|^2`$, it is positive inside, and Claim 1 gives $`q\le M`$. Similarly $`Hq=\operatorname{Re}S(e^{-i\theta})=t-\operatorname{Re}\frac1g`$. By monotone convergence $`E_+(q)=\lim_{z\downarrow b}S=S(1)=b-\frac1A`$. As $`S`$ is odd, $`E_-(q)`$ has the same value. $`A\gt 2`$ gives $`E(q)\gt 0`$, and $`E(q)\lt b`$ is clear. Finally $`1-2E(q)=\frac2A`$.

As a function of $`\theta`$, $`q`$ is smooth, hence Lipschitz. For $`\theta,\theta'\in[0,\pi]`$ with $`d=|\theta-\theta'|`$ we have $`|\cos\theta-\cos\theta'|=2\sin\frac{\theta+\theta'}2\sin\frac d2\ge2\sin^2\frac d2\ge\frac{2d^2}{\pi^2}`$, because $`\frac{\theta+\theta'}2`$ has distance at least $`\frac d2`$ from $`0`$ and from $`\pi`$. So $`d\le C|t-t'|^{1/2}`$ and $`q`$ is Hölder of order $`\frac12`$ in $`t`$. $`\square`$

## 6. Finite designs that reach the upper bound

Let $`q,\rho`$ be as in Lemma 7, $`E=E(q)`$, $`0\lt \sigma\lt 1-2E`$, $`\delta=\delta_N=\frac{\sigma}{\log N}`$ and $`a_j=q(t_j)+\delta`$.

**Proposition 8.** For this design $`\limsup_N N R_N\le\int\rho^2\lt \frac{10}9`$. So it is feasible for all large $`N`$. As $`\frac{\max a}{\min a}\le\frac{M+\delta}{\delta}`$, we get $`\limsup\frac{C_N}{\log N}\le\frac M\sigma`$. Letting $`\sigma\uparrow1-2E`$ gives $`\limsup\frac{C_N}{\log N}\le\frac{M}{1-2E}=\frac{MA}2\lt U`$.

(Here $`\sigma`$ is the floor constant, not the parameter of Section 4.) Note $`(N+1)R_N`$ and $`NR_N`$ have the same upper limit. $`K`$ denotes constants that do not depend on $`N`$ or on the root considered.

*Proof. Step 1, outer roots.* Since $`\sigma\lt 1-2E=2(b-E)`$, we can choose $`\frac12\lt \eta\lt 1`$ with $`E+\eta\sigma\lt b`$. Let $`x_N=b+N^{-\eta}`$. First,

```math
\frac1N\sum_j\frac1{x_N-t_j}=\sum_{k=0}^{N-1}\frac1{N^{1-\eta}+\frac12+k}\le1+\log\frac{N^{1-\eta}+N}{N^{1-\eta}}\le\eta\log N+K .
```

Second, $`\frac1N\sum_j\frac{q(t_j)}{x_N-t_j}\le\frac1N\sum_j\frac{q(t_j)}{b-t_j}\to E`$. Here $`q(t)\le K(b-t)^{1/2}`$, so the part of the sum and of the integral over $`[b-\epsilon,b]`$ is at most $`K\sqrt\epsilon`$, and on the rest the midpoint sum converges. Therefore $`F_N(x_N)\ge b-E-\eta\sigma-o(1)\gt 0`$ for large $`N`$. $`F_N`$ increases on $`(t_N,\infty)`$, so the largest root is below $`x_N`$, and its distance $`d`$ to $`t_N`$ is at most $`2N^{-\eta}`$. By (2),

```math
\frac1w\ge\frac\delta N\sum_{k=0}^{N-1}\frac1{(d+k/N)^2}\ge\delta\int_0^1\frac{dx}{(d+x)^2}=\delta\Big(\frac1d-\frac1{1+d}\Big)\ge\delta\Big(\frac{N^\eta}2-1\Big).
```

So $`w=O(N^{-\eta}\log N)`$ and $`Nw^2=O(N^{1-2\eta}\log^2N)\to0`$. The smallest root is treated by reflection.

*Step 2, roots near the edges.* Let $`l=(\log N)^{-3}`$. An interior root $`x`$ has some $`t_i`$ within $`\frac1{2N}`$. By (2), $`\frac1w\ge\frac{\delta}{N}(2N)^2=4N\delta`$. At most $`2(Nl+1)`$ interior roots have distance less than $`l`$ from an end of the band. Together they contribute at most $`N\cdot2(Nl+1)\cdot\frac1{16N^2\delta^2}=O(l\log^2N)=O(1/\log N)`$ to $`NR_N`$.

*Step 3, the other interior roots.* Let $`x=t_j+\frac\vartheta N`$, $`0\lt \vartheta\lt 1`$, be a root at distance at least $`l`$ from both ends, and $`u=\min(\vartheta,1-\vartheta)`$. Let $`\Lambda(x)=\log\frac{b+x}{b-x}=\mathrm{pv}\!\int\frac{dt}{x-t}`$, so $`|\Lambda(x)|\le\log\frac1l`$. Uniformly,

```math
\frac1N\sum_i\frac1{x-t_i}=\pi\cot\pi\vartheta+\Lambda(x)+O\Big(\frac1{Nl}\Big),\qquad\frac1{N^2}\sum_i\frac1{(x-t_i)^2}=\frac{\pi^2}{\sin^2\pi\vartheta}+O\Big(\frac1{Nl}\Big). \tag{7}
```

For the first formula the sum is $`\frac1\vartheta+\sum_{k=1}^{j-1}\frac1{\vartheta+k}+\sum_{k=1}^{N-j}\frac1{\vartheta-k}`$. Subtract $`\frac1k`$ from the terms of the first sum and add $`\frac1k`$ to those of the second. The corrected terms are $`O(k^{-2})`$ and their full series is $`\pi\cot\pi\vartheta`$. The tails are $`O(\frac1j+\frac1{N-j})=O(\frac1{Nl})`$. The harmonic sums taken out leave $`\log\frac{j}{N-j}+O(\frac1{Nl})=\Lambda(x)+O(\frac1{Nl})`$. The second formula is the series $`\sum_{k\in\mathbb Z}(\vartheta+k)^{-2}`$ with the same tails.

Let $`T(x)=\int\frac{q(t)-q(x)}{x-t}dt`$ and $`T_N(x)=\frac1N\sum_i\frac{q(t_i)-q(x)}{x-t_i}`$. Then $`Hq(x)=q(x)\Lambda(x)+T(x)`$. We claim

```math
|T_N(x)-T(x)|\le KN^{-1/2}\big(\log N+u^{-1/2}\big). \tag{8}
```

Compare each term with the integral over the cell $`|t-t_i|\le\frac1{2N}`$. For the cells with $`|t_i-x|\lt \frac2N`$ the integral is at most $`K\int_{|t-x|\le3/N}|t-x|^{-1/2}dt\le KN^{-1/2}`$. There are at most four such $`t_i`$, all at distance at least $`\frac uN`$ from $`x`$, so their terms in $`T_N`$ are at most $`\frac KN(\frac Nu)^{1/2}=K(Nu)^{-1/2}`$. For the other cells

```math
\frac{q(t_i)-q(x)}{x-t_i}-\frac{q(t)-q(x)}{x-t}=\frac{q(t_i)-q(t)}{x-t_i}+\big(q(t)-q(x)\big)\frac{t_i-t}{(x-t_i)(x-t)},
```

and $`|x-t|\ge\frac34|x-t_i|`$. This is at most $`K\big(N^{-1/2}|x-t_i|^{-1}+N^{-1}|x-t_i|^{-3/2}\big)`$. The mean over the cells is at most $`K(N^{-1/2}\log N+N^{-1}N^{1/2})`$. This proves (8).

Put $`Q=q(x)+\delta`$. The equation $`F_N(x)=0`$, (7) and (8) give

```math
\pi Q\cot\pi\vartheta=x-Hq(x)-\delta\Lambda(x)+e,\qquad|e|\le K\Big(N^{-1/2}(\log N+u^{-1/2})+\frac1{Nl}\Big). \tag{9}
```

Here $`x-Hq(x)`$ is bounded by Lemma 7, and $`\delta|\Lambda|\le\delta\cdot3\log\log N\to0`$. So $`Q|\cot\pi\vartheta|\le K(1+(Nu)^{-1/2})`$. Since $`|\cot\pi\vartheta|\ge\frac1{\pi u}-K`$ and $`Q\ge\delta`$ is bounded, we get $`\delta\le K\big(u+(u/N)^{1/2}\big)`$. So $`u\ge K^{-1}\delta`$ or $`u\ge K^{-1}N\delta^2`$, and $`\frac1u=O(\log N)`$ uniformly. Hence $`e\to0`$ uniformly.

For the derivative, (2), (7) and the Hölder bound give

```math
\frac1{Nw}=\frac1N+Q\Big[\frac{\pi^2}{\sin^2\pi\vartheta}+O\Big(\frac1{Nl}\Big)\Big]+O\Big(\frac1{N^2}\sum_i|x-t_i|^{-3/2}\Big).
```

The last term is $`O(N^{-1/2}(1+u^{-3/2}))`$. All errors tend to $`0`$ uniformly. Multiply by $`Q`$ and use $`\sin^{-2}=1+\cot^2`$, (9) and $`\delta\to0`$:

```math
\frac{Q}{Nw}=\pi^2q(x)^2+(x-Hq(x))^2+o(1)=\frac1{|g(x)|^2}+o(1)
```

uniformly. The last equality holds because $`\frac1g=(t-Hq)+i\pi q`$ on the band. $`|g|^{-2}`$ is continuous and bounded below by a positive constant on the closed band. So $`Nw=q|g|^2+o(1)=\rho(x)+o(1)`$ uniformly. There is one root in each gap of length $`\frac1N`$ and $`\rho`$ is continuous, so the roots of this step contribute $`\frac1N\sum(\rho(x)+o(1))^2\le\int\rho^2+o(1)`$ to $`NR_N`$. With Steps 1 and 2, $`\limsup NR_N\le\int\rho^2`$. $`\square`$

Lemma 1, Proposition 6, Lemma 7 and Proposition 8 prove the Theorem (*Claim 5* collects the numbers).

## 7. Why the computation is rigorous

1. All certificate data are rational. Products of trigonometric polynomials, the integrals of $`R^2\sin\theta`$ and of $`\lambda(R^2+C^2)\sin\theta`$, and the final sums are exact fractions. $`\pi`$ enters only through a rational enclosure of width below $`10^{-80}`$ from Machin's formula, and each use takes the end that weakens the claim.
2. By the symmetry $`\theta\mapsto\pi-\theta`$ of cosine sums of even order and sine sums of odd order it is enough to treat $`[0,\frac\pi2]`$. It is cut into $`N=100000`$ cells of width $`h`$.
3. Node values use a table of $`\cos\frac{i\pi}{2N}`$. It is made by integer rotation with 240 bits, where the error grows by less than 100 units per step, and then rounded to double precision. All arguments $`k\cdot\frac{i\pi}{2N}`$ are reduced exactly in integers. For $`n`$ coefficients, the rounding of coefficients, table and scalar product in any order is below $`(n+4)2^{-53}\sum|c_k|`$ up to second order. The program uses $`1.01(n+12)2^{-53}\sum|c_k|`$, which also covers the later additions.
4. If $`f''\le B`$ on a cell then $`f\ge\min(\text{end values})-\frac{h^2}8B`$ there. For a trigonometric polynomial $`B=\sum k^2(|c_k|+|s_k|)`$. The term $`\frac2{\sin^2\theta}`$ in (5) has second derivative $`\frac{4\sin^2\theta+12\cos^2\theta}{\sin^4\theta}\le\frac{12}{\sin^4\theta}`$, taken at the left end of the cell. The program also uses the bound $`\frac{2}{\sin^2\theta}\ge`$ its value at the right end, minus the sum of all absolute coefficients. It takes the larger of the two. On the first cell only the second is used. Both carry an explicit slack for rounding, an absolute amount $`10^{-12}`$ and a relative amount of at least $`10^{-14}`$ of the term $`\frac2{\sin^2\theta}`$.
5. The last integral in (6) is bounded by the sum over cells of upper bounds of the factors. The sum is enlarged by the relative amount $`10^{-9}`$.
6. Eight wrong inputs are rejected by the same functions (Claim 5).

A second program, `src/independent_check.py`, shares no code for the bounds with the checker. It recomputes the six bounds with direct principal value quadrature, tests $`F_s`$ and the cost on random densities without symmetry, and diagonalizes finite designs. One further part loads `verify.py` on purpose and compares its node and cell enclosures with 50 digit values. Its output is in `runs/independent_check.txt`. These are consistency tests and not part of the proof.

## 8. What is new, and what stays open

The closest earlier result is the source of the problem, with $`0.11385\le c_*\lt 0.11551718386`$. Its upper end is smaller than $`U`$ by about $`1.2\cdot10^{-7}`$, so the design of Section 5 is not an improvement of the upper bound. It is an independent proof of nearly the same value. Taking the published upper end together with Proposition 6 would give the interval $`[0.115515,\,0.11551718386]`$. New here are the lower bound $`0.115515`$ for every pair, the enclosure of the requested width, the dual functional in $`\rho`$ alone with its explicit residual bound, and a design whose cost, mass and square integral are exact expressions. The exact value of $`c_*`$ stays open. No rate of convergence in $`N`$ is claimed. Near the critical floor the convergence is slow, because the bound for the outer roots is of order $`N^{1-2\eta}\log^2N`$ with $`\eta`$ close to $`\frac12`$. For a floor constant $`\sigma=0.9(1-2E)`$ the computed $`(N+1)R_N`$ is between $`26`$ and $`71`$ for $`500\le N\le4000`$ and still grows, far above $`\frac{10}9`$. Such designs are not feasible at these sizes. Proposition 8 is a statement about the limit only, and the finite computations are not evidence of feasibility at moderate $`N`$.
