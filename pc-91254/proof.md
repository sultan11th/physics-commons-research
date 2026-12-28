# There is exactly one length at which the two effective tube lengths agree

## 0. Statement

Tube of radius one and length $`L\gt 0`$, absorbing ends, unit speed, cosine law at every side hit. $`T(L)`$ is the transmission probability and
$`\gamma(L)`$ the exponential decay rate of the survival probability in real time. $`D=2/3`$, $`a=2D=4/3`$,

```math
\ell_s=\frac{4D}{T},\qquad \ell_e=\pi\sqrt{D/\gamma},\qquad \Delta=\ell_e-\ell_s .
```

**Theorem.** There is exactly one $`L_*\gt 0`$ with $`\ell_e(L_*)=\ell_s(L_*)`$. It satisfies $`86.133\lt L_*\lt 86.140`$. Moreover $`\Delta\lt 0`$ on $`(0,L_*)`$,
$`\Delta\gt 0`$ on $`(L_*,\infty)`$, and $`\Delta'(L_*)\gt 0`$, so the crossing is transversal.

The proof is computer assisted. It has five parts.

| range | statement | where |
|---|---|---|
| $`(0,32]`$ | $`\Delta\lt 0`$ | Lemma 6, claim 2 |
| $`[32,85.2]`$ | $`\Delta\lt 0`$ | Lemmas 7 and 8, claim 3 |
| $`[85.2,87.1]`$ | $`\Delta'\gt 0`$, with a sign change | Lemmas 7 and 8, claim 4 |
| $`[87.1,30000]`$ | $`\Delta\gt 0`$ | Lemmas 7 and 8, claim 3 |
| $`[30000,\infty)`$ | $`\Delta\gt 0`$ | Lemma 9, claim 5 |

The table gives the theorem at once. $`\Delta`$ is analytic on $`[85.2,87.1]`$ by Lemma 7. It has no zero outside
$`[85.2,87.1]`$, and it is strictly increasing there from a negative to a positive value.

The existence of a crossing in $`(86,87)`$, the inequality on $`(0,1/4]`$, the limit $`0.1955\ldots`$ of $`\Delta`$ and the variational formulas of Section 1 are due to
X. Zhang and Z. Cui (the proposers, https://github.com/DelicateNorman/knudsen-escape-length). They left uniqueness open. Short proofs of what is used are repeated here.

Conventions. $`\|\cdot\|`$ and $`\langle\cdot,\cdot\rangle`$ are those of $`L^2(0,L)`$. For a function $`u`$ on the line, $`F_u(s)=\int_{\mathbb R}(u(x+s)-u(x))^2dx`$.
Functions on $`(0,L)`$ are extended by zero unless other exterior values are given. $`t=t(s)=\sqrt{s^2+4}`$.

## 1. The two problems as integral equations

**Flights.** Let $`s`$ be the axial displacement and $`\varphi`$ the change of azimuth between side hits, $`b=2\sin(\varphi/2)`$, $`d=\sqrt{s^2+b^2}`$. The flight time is $`d`$, and both
normal cosines equal $`b^2/(2d)`$. The density of $`(s,\varphi)`$ is therefore $`\frac1\pi\big(\frac{b^2}{2d}\big)^2\frac1{d^2}`$, that is

```math
w(s,\varphi)=\frac{b^4}{4\pi d^4}.
```

Successive pairs are independent. Put $`J_i(s)=\int_0^{2\pi}d^i\,w\,d\varphi`$, $`p=J_0`$, $`q(s)=\int_s^\infty p`$, $`g(s)=\int_s^\infty q`$.

**Lemma 1 (kernels).** For $`s\ge0`$, with $`m_1=s^2/t^2`$, $`m=4/t^2`$ and complete elliptic integrals $`K,E`$ of parameter $`m`$:

1. $`p=\frac12\big(1-\frac{s(s^2+6)}{t^3}\big)=\frac{4(2+s/t)}{(s+t)^2t^2}`$, $`q=\frac{4}{t(s+t)^2}`$, $`g=\frac2{(s+t)^2}`$, $`p'=-12t^{-5}`$, $`p''=60\,s\,t^{-7}`$, $`|p'''|\le420\,t^{-7}`$.
2. $`J_2=\frac{4(t+2s)}{t(t+s)^2}`$, $`J_1=\frac{16}{\pi t^3m^2}[(1+m_1)E-2m_1K]`$, $`J_3=\frac{16}{3\pi tm^2}[(2-4m_1)E+(3m_1^2-m_1)K]`$.
3. $`\int_0^\infty p=\frac12`$, $`\int_0^\infty g=\frac23`$, $`\int_0^\infty J_1=1`$, $`\int_0^\infty J_2=\frac83`$, $`\int_0^LJ_3\le3.4\operatorname{arsinh}(L/2)`$.
4. $`3s^{-4}-20s^{-6}\le p\le\min(\frac12,3s^{-4})`$, $`q\le s^{-3}`$, $`g\le\frac1{2s^2}`$, $`J_1\le t\,p`$. All $`J_i`$ and $`p`$ decrease in $`s`$.
5. For $`i=1,2,3`$ and $`n=4-i`$: $`|J_i''|\le n(n+1)J_i/s^2`$. Also $`|J_1''|\le12p/s`$ and $`|J_1'''|\le60J_1/s^3`$.

*Proof.* (1) $`\int_0^{2\pi}\frac{d\varphi}{s^2+b^2}=\frac{2\pi}{st}`$, because $`b^2=2-2\cos\varphi`$. Differentiation in $`s^2`$ gives $`\int\frac{d\varphi}{(s^2+b^2)^2}=\frac{2\pi(s^2+2)}{s^3t^3}`$.
Insert this in $`\frac{b^4}{d^4}=1-\frac{2s^2}{d^2}+\frac{s^4}{d^4}`$ to get the first formula. With $`y=s+t`$ one has $`t-s=4/y`$ and
$`(t^3-s^3-6s)y^2=12y+16/y=8(2t+s)`$, which is the second formula. Direct differentiation gives $`g'=-q`$ and $`q'=-p`$ for the stated $`q,g`$, and they vanish at infinity.
Differentiating the first formula gives $`p'=-12t^{-5}`$. Then $`p'''=(60t^2-420s^2)t^{-9}`$, which lies between $`-420t^{-7}`$ and $`60t^{-7}`$.
(2) $`J_2=\frac12\cdot\frac1{2\pi}\int\frac{b^4}{d^2}d\varphi=\frac12\big(2-s^2+\frac{s^3}{t}\big)`$, and this equals the stated form because $`1-\frac st=\frac4{t(t+s)}`$ and $`t-s=\frac4{t+s}`$. With $`b=2\sin\theta`$ and $`x=\frac\pi2-\theta`$ one has
$`d^2=t^2(1-m\sin^2x)`$. So $`J_1=\frac{16}{\pi t^3}\int_0^{\pi/2}\cos^4x\,\delta^{-3}dx`$ and $`J_3=\frac{16}{\pi t}\int_0^{\pi/2}\cos^4x\,\delta^{-1}dx`$ with $`\delta^2=1-m\sin^2x`$. Insert $`\cos^2x=(\delta^2-m_1)/m`$ and
$`\int\delta^{-3}=E/m_1`$, $`\int\delta^3=\frac13(2(1+m_1)E-m_1K)`$.
(3) $`q(0)=\frac12`$. With $`s=2\sinh\theta`$, $`\int g=\int_0^\infty\frac12(e^{-\theta}+e^{-3\theta})d\theta=\frac23`$. Integrating in $`s`$ first, $`\int_{\mathbb R}d^{-3}ds=2/b^2`$ and $`\int_{\mathbb R}d^{-2}ds=\pi/b`$, and $`\int b^2d\varphi=4\pi`$, $`\int b^3d\varphi=\frac{64}3`$. Finally
$`\int_0^LJ_3=\frac1{4\pi}\int b^4\operatorname{arsinh}(L/b)d\varphi`$, the function $`b\operatorname{arsinh}(L/b)`$ increases in $`b\le2`$, and $`\frac{2}{4\pi}\cdot\frac{64}3\lt 3.4`$.
(4) $`t\ge s`$ gives $`s^4p\le\frac{4\cdot3}{4}=3`$, $`q\le\frac4{s\cdot4s^2}`$ and $`g\le\frac{2}{4s^2}`$. From $`t^{-5}\ge s^{-5}(1-10s^{-2})`$ and $`p=\int_s^\infty12t^{-5}`$ we get the lower bound. $`d\le t`$ gives $`J_1\le tp`$. Each $`d^{-n}`$ decreases in $`s`$.
(5) $`\partial_s^2d^{-n}=-nd^{-n-2}+n(n+2)s^2d^{-n-4}`$ has modulus at most $`n(n+1)d^{-n-2}`$, and $`d\ge s`$. For $`n=3`$ this is $`\le12d^{-5}\le\frac{12}sd^{-4}`$. Next
$`\partial_s^3d^{-3}=45sd^{-7}-105s^3d^{-9}`$ has modulus at most $`60sd^{-7}\le60s^{-3}d^{-3}`$. $`\square`$

**Steady problem.** On $`(0,L)`$ let $`\mathsf K`$ be convolution with $`p(|\cdot|)`$, $`A=1-\mathsf K`$, $`b_R(x)=q(L-x)`$. The probability $`u(x)`$ of leaving at the right end after a side hit at $`x`$ solves $`Au=b_R`$.
By reciprocity of the cosine law the first side hit from the left opening has density $`2q(x)`$, and direct passage has probability $`2g(L)`$. So $`T=2g(L)+2\int_0^Lq\,u`$.
Give $`u`$ the exterior values 0 on the left and 1 on the right. Then

```math
E_L:=\min_u\int_0^\infty pF_u\,ds=\min_u\{\tfrac12+\langle u,Au\rangle-2\langle b_R,u\rangle\}=\tfrac12-\langle b_R,u\rangle=\tfrac12T(L),\qquad \ell_s=\frac a{E_L}. \tag{1}
```

The constant $`\frac12=g(0)`$ is the energy of the step. The last equality in (1) follows from the symmetry $`u(L-x)=1-u(x)`$ and $`\int_0^Lq=g(0)-g(L)`$. The row sums of $`\mathsf K`$ are at most $`1-2q(L)`$, so $`A`$ is
positive definite and $`A^{-1}=\sum\mathsf K^n`$ is positivity preserving, which gives $`0\le u\le1`$.

**Escape problem.** Let $`\mathsf K_\lambda`$ have the kernel $`k_\lambda(|x-y|)`$, $`k_\lambda(s)=\int w\,e^{\lambda d}d\varphi`$. The kernel is positive, symmetric and continuous. So its top eigenvalue $`\rho_L(\lambda)`$ is simple with a positive
continuous eigenfunction, which is even about $`L/2`$. It increases strictly and continuously from $`\rho_L(0)\lt 1`$ to infinity.

**Lemma 2 (rate and monotonicity).** (i) $`\gamma(L)`$ is the unique root of $`\rho_L(\gamma)=1`$. (ii) $`E_L`$ and $`\gamma(L)`$ do not increase in $`L`$, so $`\ell_s`$ and $`\ell_e`$ do not decrease.
(iii) $`\gamma\gt \lambda`$ if and only if $`B_\lambda(v):=\|v\|^2-\langle v,\mathsf K_\lambda v\rangle\gt 0`$ for all $`v\ne0`$. (iv) For zero exterior values $`\langle v,Av\rangle=\int_0^\infty pF_v`$.

*Proof.* (i) *Setting.* Start at a side hit $`x\in(0,L)`$. Let $`X_n`$ be the position of the $`n`$-th later side hit, $`d_n`$ the time of the $`n`$-th flight, $`S_n=d_1+\dots+d_n`$, and $`\zeta`$ the exit time. A path inside the tube between two hits, or between a hit and the exit, is a straight segment in the tube, so it lasts at most $`H=\sqrt{L^2+4}`$.
Let $`\lambda=\lambda_*`$ be the root of $`\rho_L(\lambda)=1`$. It exists and is unique, because $`\rho_L`$ is continuous and strictly increasing from a value below 1 to infinity. Let $`v=\mathsf K_\lambda v`$ be the positive continuous eigenfunction on $`[0,L]`$. Since $`k_\lambda`$ is continuous and positive on $`[0,L]`$, there are constants with $`0\lt m\le v\le M`$.

*Change of law.* Let $`\hat{\mathbb P}_x`$ be the law of the walk whose step from $`x`$ to $`y\in(0,L)`$ with azimuth $`\varphi`$ has density $`w(|y-x|,\varphi)e^{\lambda d}v(y)/v(x)`$. This integrates to 1 by $`\mathsf K_\lambda v=v`$, so this walk never leaves. Multiplying $`n`$ steps gives, for every event $`B`$ that depends on the first $`n`$ flights,

```math
\mathbb P_x(B,\ X_1,\dots,X_n\in(0,L))=v(x)\,\hat{\mathbb E}_x\big[e^{-\lambda S_n}v(X_n)^{-1}\mathbf 1_B\big].
```

*Time tends to infinity.* The density of a step under $`\hat{\mathbb P}`$ is at most $`Cw`$ with $`C=e^{\lambda H}M/m`$. Since $`d\ge|y-x|`$ and $`p\le\frac12`$, a step has $`d\lt \delta`$ with probability at most $`2C\int_0^\delta p\le C\delta`$, from every starting point. Take $`\delta=\frac1{2C}`$. Each step then has $`d\ge\delta`$ with conditional probability at least $`\frac12`$, whatever happened before. So infinitely many steps have $`d\ge\delta`$ and $`S_n\to\infty`$, almost surely. The same holds for the original flights with $`C=1`$.

*Side hits after time $`r`$.* For $`r\gt 0`$ let $`N`$ be the first $`n\ge1`$ with $`S_n\ge r`$. It is finite $`\hat{\mathbb P}_x`$-almost surely, and $`r\le S_N\le r+H`$. Let $`h_r(x)`$ be the probability that a side hit occurs at a time at least $`r`$ after the start. This is the event that the walk is still inside at step $`N`$. Apply the formula to $`B=\{N=n\}`$ and sum over $`n`$. All terms are positive, so

```math
h_r(x)=v(x)\,\hat{\mathbb E}_x\big[e^{-\lambda S_N}v(X_N)^{-1}\big],\qquad \frac mM\,e^{-\lambda(r+H)}\le h_r(x)\le\frac Mm\,e^{-\lambda r}.
```

*Survival.* A side hit at a time at least $`r`$ implies $`\zeta\gt r`$. Conversely let $`\zeta\gt r\gt H`$. The segment in progress at time $`r`$ began at a side hit at a time larger than $`r-H\gt 0`$. Hence $`h_r(x)\le\mathbb P_x(\zeta\gt r)\le h_{r-H}(x)`$, and the survival probability lies between two positive multiples of $`e^{-\lambda r}`$, uniformly in $`x`$.

*Start in the volume.* For a uniform isotropic start in the volume the first side hit or the exit comes within time $`H`$. The side is hit first with a probability $`\pi_0\gt 0`$, because directions close to a cross-section hit the side. After the first hit the process is the one above. So for $`r\gt 2H`$ the survival probability is at least $`\pi_0\inf_xh_r(x)`$ and at most $`\sup_xh_{r-2H}(x)`$. Both are positive multiples of $`e^{-\lambda r}`$. Therefore $`-\frac1r\log\mathbb P(\zeta\gt r)\to\lambda_*`$, that is $`\gamma=\lambda_*`$. The proposers prove the same limit.

(ii) A trial function for $`E_L`$, extended by 1, is a trial function for $`E_{L'}`$, $`L'\gt L`$, with the same energy. A trial function for $`\rho_L(\lambda)`$ extended by 0 is one for $`\rho_{L'}(\lambda)`$. (iii) Both say $`\rho_L(\lambda)\lt 1`$.
(iv) $`F_v(s)=2\|v\|^2-2\int v(x)v(x+s)dx`$ and $`2\int_0^\infty p=1`$. $`\square`$

## 2. A model kernel with closed solutions

Fix the 75 numbers $`\kappa_j\gt 0`$ and the coefficients $`c^i_j`$ of `kernel_fit.json` ($`i=0,\dots,3`$). Put $`\tilde J_i(s)=\sum_jc^i_je^{-\kappa_js}`$, $`\tilde p=\tilde J_0`$, and $`S=4\cdot10^5`$, $`S_1=3.3\cdot10^4`$.

**Lemma 3 (certified fit, claim 1).** With $`\varepsilon=7.6\cdot10^{-9}`$, $`\eta_1=5.8\cdot10^{-9}`$, $`\eta_2=1.6\cdot10^{-5}`$, $`\eta_3=5\cdot10^{-5}`$:

```math
|p-\tilde p|\le\varepsilon\tilde p\ \text{ on }[0,S],\qquad \int_0^{S_1}|J_i-\tilde J_i|ds\le\eta_i,\qquad |J_i-\tilde J_i|\le0.05J_i\ \text{ on }[0,S_1].
```

In particular $`\tilde p\gt 0`$ on $`[0,S]`$ and $`\tilde J_i\gt 0`$ on $`[0,S_1]`$. Also $`\int_S^\infty|\tilde p|s\,ds\le t_1\lt 5\cdot10^{-11}`$ and $`\tilde q(S):=\int_S^\infty\tilde p\gt 0`$.

*Proof.* On a cell of width $`h`$ a $`C^2`$ function $`f`$ satisfies $`|f|\le\max(\text{end values})+\frac{h^2}8\sup|f''|`$ and $`\int|f|\le\frac h2(|f(\alpha)|+|f(\beta)|)+\frac{h^3}{12}\sup|f''|`$, by linear interpolation. Take $`f=p-\tilde p`$ or $`J_1-\tilde J_1`$ ($`s\ge\frac12`$) and
$`\sup|f''|\le|f''(\text{mid})|+\frac h2\sup|f'''|`$ with Lemma 1 and $`|\tilde J_i^{(r)}(s)|\le\sum|c_j^i|\kappa_j^re^{-\kappa_js}`$ at the left end. For $`J_1`$ with $`s\lt \frac12`$, and for $`J_2,J_3`$, use the bounds of $`f''`$ in Lemma 1(5). In the first cell $`[0,h]`$ use that $`J_i`$ decreases and that $`\tilde J_i`$ has Lipschitz constant $`\sum|c^i_j|\kappa_j`$.
The program evaluates these bounds on about 160000 cells. For $`s\ge\frac12`$ it computes $`J_1,J_1'',J_3`$ by the trapezoidal rule with 128 nodes per period of $`\sin^4\theta\,(s^2+4\sin^2\theta)^{-n/2}`$ (and the second derivative of this function). This function is analytic and bounded in $`|\operatorname{Im}\theta|\le0.2`$, because
$`\operatorname{Re}\sin^2\theta\ge-\sinh^20.2`$ there and $`s^2-4\sinh^20.2\ge0.35s^2`$. So the relative error is below $`10^{-15}`$ (the factor is $`2/(e^{51.2}-1)`$). For $`s\lt \frac12`$ the elliptic integrals are computed by the arithmetic-geometric mean. Rounding allowances are added to every value, and claim 1 compares all functions with 50-digit values. $`\square`$

**Rounding.** $`\mathbf u=2^{-53}`$. Every sum $`\sum_ix_i`$ of at most $`J+2`$ products below is evaluated in double precision, and its error is bounded by $`K_e\sum|x_i|`$, $`K_e=4(J+64)\mathbf u`$. This leaves at least $`400\mathbf u`$ for the relative error of each product. The products have at most ten operations, each with
relative error at most $`8\mathbf u`$ including complex ones, and at most one value of $`\tanh`$, for which $`64\mathbf u`$ is allowed (tested in claim 1). Differences $`\kappa^2-z^2`$ are computed as $`(\kappa-z)(\kappa+z)`$, so no cancellation occurs. All numbers $`\kappa_j,c_j^i,\lambda,L`$, and the trial parameters $`z_k,a_k,\ldots`$ below are the exact values of the stored doubles.
The factors UP and DN of the program are $`1\pm10^{-13}`$, that is about $`900\mathbf u`$. They cover expressions with at most a few dozen operations on positive numbers. Four places need a remark.
(1) The sum for $`\tilde q(S)`$ is tested as positive after subtracting $`2\mathbf u\sum_j|c^0_j|\kappa_j^{-1}e^{-\kappa_jS}(J+20+2\kappa_jS)`$. The term $`2\kappa_jS`$ covers the rounding of the exponent. The sums for $`\tilde q(S_1)`$ and its analogues are tested with $`10^{-12}`$ times the sum of the moduli subtracted.
(2) The upper bound of $`\phi`$ in Lemma 5 uses 30 terms of $`\phi=6\sum_{i\ge0}X^i/(i+3)!`$ and the remainder bound $`12X^{30}/33!`$, valid for $`0\lt X\le10`$, because the remaining terms are at most $`\frac{6X^{30}}{33!}\sum_{i\ge0}(\frac{10}{34})^i`$.
(3) The stored $`\pi`$ is below the true value. Where a value above $`\pi`$ is needed, the next double is used, or the factor UP covers it.
(4) The sum $`A_1=A+\sigma c_0`$ in the test of Lemma 5 is rounded. Its allowance is derived there.
Linear solvers and eigenvalue routines only propose trial parameters. Nothing is assumed about their accuracy.

**Exact integrals.** Let $`h=L/2`$ and $`y=x-h\in[-h,h]`$. For complex $`z\ne\pm\kappa`$,

```math
\int_{-h}^he^{-\kappa|y-y'|}\cosh(zy')dy'=\frac{2\kappa\cosh zy}{\kappa^2-z^2}-2e^{-\kappa h}\cosh(\kappa y)\frac{\kappa\cosh zh+z\sinh zh}{\kappa^2-z^2}, \tag{2}
```

and the same with $`\sinh zy`$, $`\sinh\kappa y`$, $`\kappa\sinh zh+z\cosh zh`$. Both follow by integrating exponentials. Dividing the second by $`z`$ and letting $`z\to0`$ gives $`\int e^{-\kappa|y-y'|}y'dy'=\frac{2y}\kappa-2e^{-\kappa h}\sinh(\kappa y)\frac{\kappa h+1}{\kappa^2}`$.

**Lemma 4 (steady enclosure).** Let $`\tilde a=\sum_j2c^0_j\kappa_j^{-3}`$, $`G(z)=\sum_j\frac{2c^0_j}{\kappa_j(\kappa_j^2-z^2)}`$, and for real $`\beta`$ and complex $`z_k,a_k`$ with $`\operatorname{Re}z_k\gt 0`$ put

```math
\tilde u=\tfrac12+\operatorname{Re}\Big(\beta y+\sum_ka_k\frac{\sinh z_ky}{\cosh z_kh}\Big),\qquad R_j=\beta\frac{\kappa_jh+1}{\kappa_j^2}+\sum_ka_k\frac{\kappa_j\tanh z_kh+z_k}{\kappa_j^2-z_k^2}-\frac1{2\kappa_j}.
```

Let $`\chi_k=\frac{1+e^{-2\operatorname{Re}z_kh}}{|1+e^{-2z_kh}|}`$ and

```math
N_1=\sum_k|a_kz_k^2G(z_k)|\chi_k\min(L,\tfrac2{\operatorname{Re}z_k})+2\sum_j|c^0_jR_j|\min(L,\tfrac1{\kappa_j}),\quad
N_2=\sum_k\Big|\frac{a_kz_k}{\cosh z_kh}G(z_k)\Big|+2\sum_j\frac{|c^0_jR_j|}{\kappa_j}e^{-\kappa_jh}.
```

Then for $`L\le S`$, with $`e=\frac32N_1+N_2`$ and $`t_2=\frac32S^{-2}`$,

```math
(1-\varepsilon)(\tilde a\beta-e-t_1)\le E_L\le(1+\varepsilon)(\tilde a\beta+e+t_1)+t_2 .
```

*Proof.* Let $`\tilde m=\sum_j2c_j^0/\kappa_j=2\int_0^\infty\tilde p`$, $`\tilde{\mathsf K}`$ the convolution with $`\tilde p`$ on $`(0,L)`$, $`\tilde A=\tilde m-\tilde{\mathsf K}`$, $`\tilde b(x)=\tilde q(L-x)`$, $`\tilde q(s)=\int_s^\infty\tilde p\gt 0`$ for $`s\le S`$. For exterior values 0 and 1,
$`\int_0^\infty\tilde pF_u=\tilde g(0)+\langle u,\tilde Au\rangle-2\langle\tilde b,u\rangle`$, $`\tilde g(0)=\int_0^\infty s\tilde p`$. The row sums of $`\tilde{\mathsf K}`$ are $`\tilde m-\tilde b(x)-\tilde b(L-x)\lt \tilde m`$ and its kernel is positive. So $`\tilde A`$ is positive definite with positive inverse, and the minimizer $`u^*=\tilde A^{-1}\tilde b`$ satisfies $`0\le u^*\le1`$ and
$`u^*(L-x)=1-u^*(x)`$. The minimum is $`\tilde E=\tilde g(0)-\langle\tilde b,u^*\rangle`$.
By (2) and $`\tilde m-\sum_j\frac{2c_j^0\kappa_j}{\kappa_j^2-z^2}=-z^2G(z)`$ the residual of $`\tilde u`$ is

```math
r:=\tilde b-\tilde A\tilde u=\operatorname{Re}\Big(\sum_ka_kz_k^2G(z_k)\frac{\sinh z_ky}{\cosh z_kh}-2\sum_jc_j^0R_je^{-\kappa_jh}\sinh\kappa_jy\Big).
```

Since $`|\sinh zy|\le\cosh(y\operatorname{Re}z)`$ and $`|\cosh zh|=\frac12e^{h\operatorname{Re}z}|1+e^{-2zh}|`$, the first quotient is at most $`\chi_k`$ and its $`L^1`$ norm is at most $`\frac{2\chi_k}{\operatorname{Re}z_k}`$. Also $`e^{-\kappa h}\int_{-h}^h|\sinh\kappa y|dy\le\frac1\kappa`$. So $`\|r\|_{L^1}\le N_1`$.
From $`\langle\tilde b,u^*-\tilde u\rangle=\langle\tilde Au^*,u^*-\tilde u\rangle=\langle u^*,r\rangle`$ we get $`|\tilde E-P|\le N_1`$ for $`P=\tilde g(0)-\langle\tilde b,\tilde u\rangle`$.
Next let $`\bar u`$ be $`\tilde u`$ with its exterior values and $`\Phi(c)=\iint_{x\lt c\lt y}\tilde p(y-x)(\bar u(y)-\bar u(x))dxdy`$. Then $`\Phi'(c)=\int\tilde p(|y-c|)(\bar u(y)-\bar u(c))dy=r(c)`$ on $`(0,L)`$, and by symmetry $`\Phi(0)=\tilde g(L)+\int_0^L\tilde q\tilde u=P`$. So $`|P-\Phi(h)|\le\frac12N_1`$, as $`|r|`$ is even about the middle.
At the middle, with $`\bar u(h-y)=1-\bar u(h+y)`$,

```math
\Phi(h)=\sum_j\frac{c_j^0}{\kappa_j}\int_0^\infty e^{-\kappa_jy}(2\bar u(h+y)-1)dy=\operatorname{Re}\Big(\tilde a\beta+\sum_k\frac{a_kz_k}{\cosh z_kh}G(z_k)-2\sum_j\frac{c_j^0}{\kappa_j}e^{-\kappa_jh}R_j\Big),
```

by $`\int_0^he^{-\kappa y}\sinh(zy)dy=\frac{z-e^{-\kappa h}(\kappa\sinh zh+z\cosh zh)}{\kappa^2-z^2}`$ and its limit for $`y`$. Hence $`|\tilde E-\tilde a\beta|\le e`$.
Now compare with $`E_L`$. For $`s\ge L`$ and values in $`[0,1]`$, $`F_u(s)=s-L+\int_0^L(u^2+(1-u)^2)\le s`$. With the true minimizer $`u`$, $`E_L\ge\int_0^SpF_u\ge(1-\varepsilon)\int_0^S\tilde pF_u\ge(1-\varepsilon)(\tilde E-t_1)`$. Here $`\varepsilon`$ is relative to $`\tilde p`$.
With $`u^*`$, $`E_L\le(1+\varepsilon)(\tilde E+t_1)+\int_S^\infty ps\,ds`$, and the last integral is at most $`t_2`$. $`\square`$

**Lemma 5 (escape enclosure).** Let $`0\lt L\le S_1`$, $`\lambda\gt 0`$, $`X\ge\lambda\sqrt{L^2+4}`$, $`\phi=6\frac{e^X-1-X-X^2/2}{X^3}`$. Let $`\Lambda=(\lambda,\frac{\lambda^2}2,\phi\frac{\lambda^3}6)`$, $`M=(1,\frac83,3.4\operatorname{arsinh}\frac L2)`$ and

```math
\tau=\frac1{1-\varepsilon}\Big(2|\tilde q|(S)+2S^{-3}+2\sum_i\Lambda_i\eta_i+2\varepsilon\sum_i\Lambda_i(M_i+\eta_i)\Big),
```

where $`|\tilde q|(S)=\sum|c^0_j|\kappa_j^{-1}e^{-\kappa_jS}`$. Let $`\tilde{\mathsf K}_\lambda`$ be the convolution with $`\tilde k=\tilde p+\sum_i\Lambda_i\tilde J_i`$.

(a) If a continuous $`v\gt 0`$ on $`[0,L]`$ satisfies $`(\tilde m-\tau-\tilde{\mathsf K}_\lambda)v\gt 0`$ on $`[0,L]`$, then $`\gamma(L)\gt \lambda`$.
(b) If, with $`\phi`$ replaced by 1 in $`\Lambda_3`$, a continuous $`v\gt 0`$ satisfies $`(\tilde m+\tau-\tilde{\mathsf K}_\lambda)v\lt 0`$, then $`\gamma(L)\lt \lambda`$.

*Proof.* For $`0\le x\le X`$, $`1+x+\frac{x^2}2+\frac{x^3}6\le e^x\le1+x+\frac{x^2}2+\phi\frac{x^3}6`$. So $`k_\lambda\le p+\sum\Lambda_iJ_i`$ on $`(0,L)`$, and $`\ge`$ with $`\phi=1`$. For every $`v`$ and every even kernel $`f`$, $`|\langle v,f*v\rangle|\le2\int_0^L|f|\,\|v\|^2`$. Write $`\tilde B(v)=\tilde m\|v\|^2-\langle v,\tilde{\mathsf K}_\lambda v\rangle=\int_0^\infty\tilde pF_v-\sum\Lambda_i\langle v,\tilde J_i*v\rangle`$. For $`s\gt S\ge L`$, $`F_v=2\|v\|^2`$.
(a) By Lemma 3, $`B_\lambda(v)\ge(1-\varepsilon)\int_0^S\tilde pF_v-\sum\Lambda_i\langle v,J_i*v\rangle\ge(1-\varepsilon)\tilde B(v)-(1-\varepsilon)\tau\|v\|^2`$. The kernel of $`\tilde{\mathsf K}_\lambda`$ is positive. Pair the hypothesis with its positive top eigenfunction. This shows that its top eigenvalue is below $`\tilde m-\tau`$, so $`\tilde B(v)\gt \tau\|v\|^2`$ for all $`v\ne0`$ and $`B_\lambda\gt 0`$. Use Lemma 2(iii).
(b) In the same way $`B_\lambda(v)\le(1+\varepsilon)\tilde B(v)+(1+\varepsilon)\tau\|v\|^2`$ for the given $`v`$, because $`2q(S)\le2S^{-3}`$. Pairing the hypothesis with $`v`$ gives $`\tilde B(v)\lt -\tau\|v\|^2`$, so $`\rho_L(\lambda)\gt 1`$. $`\square`$

*How the hypotheses are tested.* Write $`\sigma=+1`$ in case (a), $`\sigma=-1`$ in case (b), $`\ell_j=\sum_i\Lambda_ic_j^i`$, $`C_j=c_j^0+\ell_j`$, and

```math
\mathcal D(z)=-\sigma\tau-z^2G(z)-\sum_j\frac{2\ell_j\kappa_j}{\kappa_j^2-z^2}=\tilde m-\sigma\tau-\sum_j\frac{2C_j\kappa_j}{\kappa_j^2-z^2}.
```

The trial is $`v=A_1+\cos\omega y+\operatorname{Re}\sum_ka_k\frac{\cosh z_ky}{\cosh z_kh}`$ with $`A_1=A+\sigma c_0`$, $`c_0=60K_e`$. By (2),

```math
(\tilde m-\sigma\tau-\tilde{\mathsf K}_\lambda)v=A_1\mathcal D(0)+\sigma c_0\big(Q(x)+Q(L-x)\big)+\rho(x),\qquad Q(s)=\sum_j\frac{C_j}{\kappa_j}e^{-\kappa_js},
```

```math
\rho=\mathcal D(i\omega)\cos\omega y+\operatorname{Re}\Big(\sum_ka_k\mathcal D(z_k)\frac{\cosh z_ky}{\cosh z_kh}+\sum_j2C_je^{-\kappa_jh}\cosh(\kappa_jy)R_j\Big),\quad
R_j=\frac A{\kappa_j}+\frac{\kappa_j\cos\omega h-\omega\sin\omega h}{\kappa_j^2+\omega^2}+\sum_ka_k\frac{\kappa_j+z_k\tanh z_kh}{\kappa_j^2-z_k^2}.
```

Here $`\mathcal D(0)\lt 0`$. The parameters are chosen so that $`\mathcal D(i\omega)`$, $`\mathcal D(z_k)`$, $`R_j`$ vanish up to rounding, and then $`\sigma A\lt 0`$ exactly when $`\lambda`$ is on the correct side of the model root. The program checks $`-\sigma A_1|\mathcal D(0)|+c_0Q(x)\gt |\rho(x)|`$ on $`0\le x\le h`$. It uses a grid $`x_i`$, the value $`Q(x_{i+1})`$ and the bound of $`|\rho|`$ at $`x_i`$.
The stored $`A_1`$ is $`A+\sigma c_0+\delta`$ with $`|\delta|\le\mathbf u|A_1|`$. The exact residual of the stored trial is therefore the one above with $`\sigma c_0+\delta`$ in place of $`\sigma c_0`$. Since $`0\lt Q(L-x)\le Q(x)`$, we have $`(c_0+\sigma\delta)(Q(x)+Q(L-x))\ge(c_0-2\mathbf u|A_1|)Q(x)`$ when $`c_0\gt 2\mathbf u|A_1|`$. The program tests this condition and uses $`c_0-2\mathbf u|A_1|`$ in place of $`c_0`$ in the inequality.
This is correct because $`Q`$ decreases on $`[0,S_1]`$ ($`Q'=-\tilde k\lt 0`$), because $`Q(L-x)\gt 0`$, and because $`e^{-\kappa h}\cosh\kappa y`$ and $`\cosh(y\operatorname{Re}z)/|\cosh zh|`$ decrease in $`x\in[0,h]`$. Here $`Q(L-x)\ge Q(S_1)\gt 0`$, because $`\sum_j\frac{c^i_j}{\kappa_j}e^{-\kappa_jS_1}\gt 0`$ for $`i=0,1,2,3`$, which is part of claim 1. The program does not use the term $`Q(L-x)`$ otherwise.
Positivity of $`v`$ is checked at the grid points with the Lipschitz constant $`\omega\min(1,\omega|y|)+\sum_k|a_kz_k|\frac{\cosh(y\operatorname{Re}z_k)}{|\cosh z_kh|}`$ of each cell, evaluated at its left end. By symmetry $`0\le x\le h`$ is enough.

Together, Lemmas 4 and 5 enclose $`\ell_s(L)`$ and $`\ell_e(L)`$ at any given $`L\in[1/4,30000]`$. Near $`L=86`$ both enclosures have width below $`4\cdot10^{-6}`$.

## 3. Short tubes

**Lemma 6 (claim 2).** $`\Delta\lt 0`$ on $`(0,32]`$.

*Proof.* By (1), $`\ell_e\lt \ell_s`$ is equivalent to $`\gamma\gt \frac{3\pi^2}8E_L^2`$. For $`L\le\frac14`$ let $`\lambda=\frac{3\pi^2}{32}`$. Since $`p\le\frac12`$ and $`d\le H=\sqrt{L^2+4}`$, the row sums of $`\mathsf K_\lambda`$ are at most $`\frac L2e^{\lambda H}`$, which increases in $`L`$ and is below $`0.81`$ at $`L=\frac14`$. So $`\gamma\gt \lambda`$ and $`\ell_e\lt \frac83\le\ell_s`$, as $`T\le1`$.
On $`[\frac14,32]`$ the program finds points $`\frac14=x_0\lt x_1\lt \dots\lt x_{141}=32`$ with $`\gamma(x_{i+1})\gt \frac{3\pi^2}8E_{x_i}^2`$. For $`L\in[x_i,x_{i+1}]`$, Lemma 2(ii) gives $`\ell_e(L)\le\ell_e(x_{i+1})\lt \ell_s(x_i)\le\ell_s(L)`$. $`\square`$

## 4. Analyticity in $`\log L`$

**Lemma 7.** Let $`L_0\ge32`$, $`0\lt \varrho\le0.06`$, $`\delta=e^{2\varrho}-1`$. The functions $`\tau\mapsto\ell_s(L_0e^\tau)`$ and, under condition (6) below, $`\tau\mapsto\ell_e(L_0e^\tau)`$ extend analytically to $`|\tau|\lt \varrho`$, with

```math
\Big|\frac{\ell_s(L_0e^\tau)}{\ell_s(L_0)}-1\Big|\le\frac\delta{1-2\delta},\qquad\Big|\frac{\ell_e(L_0e^\tau)}{\ell_e(L_0)}-1\Big|\le(1-\eta)^{-1/2}-1 .
```

*Proof.* **Scaling.** Put $`\zeta=e^\tau`$. For fixed $`\varphi`$ let $`z=\zeta^2s^2/b^2`$. As $`|\arg\zeta|\le0.06`$, $`\operatorname{Re}z\ge0`$. Logarithmic derivatives in $`\tau`$ are

```math
\zeta^2w(\zeta s,\varphi):\ \frac{2(1-z)}{1+z},\qquad \zeta^2(wd)(\zeta s,\varphi):\ \frac{2-z}{1+z},\qquad d(\zeta s,\varphi):\ \frac z{1+z}.
```

For $`\operatorname{Re}z\ge0`$ their moduli are at most $`2`$, $`2`$ and $`1`$. Hence for $`|\tau|\le\varrho`$

```math
|\zeta^2w(\zeta s)-w(s)|\le\delta w(s),\quad|\zeta^2(wd)(\zeta s)-(wd)(s)|\le\delta(wd)(s),\quad|d(\zeta s)/d(s)-1|\le e^\varrho-1. \tag{3}
```

In particular $`|\zeta^2p(\zeta s)-p(s)|\le\delta p(s)`$.

**Steady problem.** Rescaling $`(0,\zeta L_0)`$ to $`(0,L_0)`$ gives, for real $`\zeta`$, $`E_{\zeta L_0}=\min_u\mathcal A_\zeta(u,u)`$ with the symmetric bilinear form $`\mathcal A_\zeta(u,v)=\int_0^\infty\zeta^2p(\zeta s)F_{u,v}(s)ds`$, $`F_{u,v}(s)=\int(u(x+s)-u(x))(v(x+s)-v(x))dx`$. Write $`\mathcal E=\mathcal A_1`$, and let $`u_1`$ be the minimizer at $`\zeta=1`$.
For complex $`\zeta`$ look for a critical point $`u_1+v`$, $`v\in L^2(0,L_0)`$ complex, $`\mathcal A_\zeta(v,f)=-\mathcal A_\zeta(u_1,f)=-(\mathcal A_\zeta-\mathcal E)(u_1,f)`$ for all $`f`$. By (3) and Cauchy-Schwarz $`|(\mathcal A_\zeta-\mathcal E)(u,f)|\le\delta\mathcal E(u)^{1/2}\mathcal E(f)^{1/2}`$ (with $`\mathcal E(f)=\mathcal E(f,\bar f)`$) and $`\operatorname{Re}\mathcal A_\zeta(v,\bar v)\ge(1-\delta)\mathcal E(v)`$.
As $`\mathcal E\ge2q(L_0)\|\cdot\|^2`$, there is a unique solution, it is analytic in $`\tau`$, and $`\mathcal E(v)^{1/2}\le\frac\delta{1-\delta}E_{L_0}^{1/2}`$. The critical value $`\mathcal A_\zeta(u_1,u_1)+\mathcal A_\zeta(u_1,v)`$ is analytic, equals $`E_{\zeta L_0}`$ for real $`\zeta`$, and differs from $`E_{L_0}`$ by at most $`(\delta+\frac{\delta^2}{1-\delta})E_{L_0}=\frac\delta{1-\delta}E_{L_0}`$. Take the reciprocal.

**Escape problem, notation.** Let $`\gamma_0=\gamma(L_0)`$ and let $`V\gt 0`$ be the eigenfunction, $`\|V\|=1`$, $`\mathsf K_{\gamma_0}V=V`$. All operators preserve parity about $`L_0/2`$. From now on all functions are even, and complex valued. For $`\hat\omega\in\mathbb C`$, $`|\hat\omega-1|\le\eta\lt 1`$, put

```math
W_{\tau,\hat\omega}(s)=\int\zeta^2w(\zeta s,\varphi)\big(e^{\hat\omega\gamma_0d(\zeta s,\varphi)}-1\big)d\varphi,\quad W_0=W_{0,1}\ge0,\qquad
\mathcal Q_{\tau,\hat\omega}(u,v)=\mathcal A_\zeta(u,v)-\iint W_{\tau,\hat\omega}(|x-y|)u(x)v(y)dxdy .
```

We have $`\int_0^\infty\zeta p(\zeta s)ds=\frac12`$ for real $`\zeta`$ and by analyticity for all $`|\tau|\le\varrho`$. So $`\mathcal Q_{\tau,\hat\omega}=\zeta(1-\mathsf K^\zeta)`$, where $`\mathsf K^\zeta`$ has the kernel $`\zeta k_\lambda(\zeta|x-y|)`$, $`\lambda=\hat\omega\gamma_0`$. For real $`\zeta`$ this operator is unitarily equivalent to $`\mathsf K_\lambda`$ on $`(0,\zeta L_0)`$. So for real $`\tau`$ and real $`\hat\omega`$, $`\mathcal Q`$ is degenerate at $`\hat\omega=\gamma(\zeta L_0)/\gamma_0`$.
Let $`\mathcal Q_0=\mathcal Q_{0,1}\ge0`$, so $`\mathcal Q_0(V,\cdot)=0`$. Put $`\mu_*=\mathcal E(V)=\langle V,W_0V\rangle`$ (convolution understood), $`X=\gamma_0(L_0+2/L_0)\ge\gamma_0\sqrt{L_0^2+4}`$ and

```math
\omega_0=2\gamma_0+\tfrac83\gamma_0^2+\tfrac{\phi(X)}3\gamma_0^3\cdot3.4\operatorname{arsinh}\tfrac{L_0}2\ \ge\ 2\int_0^{L_0}W_0 .
```

So $`W_0`$ has operator norm at most $`\omega_0`$, $`\mu_*\le\omega_0`$, and $`\omega_0\|u\|^2-\langle u,W_0u\rangle\ge0`$ is a positive semidefinite form bounded by $`2\omega_0\|u\|^2`$.

*Lower bound of $`\mu_*`$.* $`\mu_*\ge\gamma_0\langle V,J_1V\rangle=\gamma_0(2-\int_0^\infty J_1F_V)`$. With $`J_1\le tp`$ for $`s\le r`$ and $`F_V\le2`$ (as $`V\ge0`$) for $`s\ge r`$, for every $`r\gt 0`$

```math
\mu_*\ge\underline\mu:=\gamma_0\Big(2-\sqrt{r^2+4}\,\omega_0-\frac3{r^2}\sqrt{1+4/r^2}\Big). \tag{4}
```

*Lemma 7a (gap).* $`p(s)\ge0.395e^{-s}`$ for all $`s\ge0`$. On $`[0,4]`$ this is checked on 4000 cells with $`p(s_{i+1})e^{s_i}`$. For $`s\ge4`$, $`(\log(pe^s))'=1-\frac{m(s)}s`$ with $`m=-sp'/p`$. With $`e^{2\theta}=Y`$ and $`s=2\sinh\theta`$, $`m=\frac{12Y^2(Y-1)}{(Y+1)^2(3Y+1)}\le4`$, because $`3Y^3-3Y^2\le(Y+1)^2(3Y+1)`$. So $`pe^s`$ increases for $`s\ge4`$.
Hence $`\mathcal E(u)\ge\int_0^\infty0.395e^{-s}F_u=0.79\|u\|^2-\langle u,0.395e^{-|\cdot|}*u\rangle`$. By (2) with $`\kappa=1`$ the even eigenfunctions of the last operator are $`\cos\xi y`$ with $`\tan\xi h=1/\xi`$, $`h=L_0/2`$, and the form has the eigenvalues $`0.79\frac{\xi^2}{1+\xi^2}`$. (These functions are complete, since the operator inverts $`\frac12(1-\partial^2)`$ with the boundary conditions $`u'=\mp u`$.) The second one has $`\xi h\in(\pi,\frac{3\pi}2)`$, so $`\xi h=\pi+\arctan\frac1\xi\ge\pi+\arctan\frac h{1.5\pi}`$.
Thus the second even eigenvalue of $`\mathcal E`$ is at least $`\nu:=0.79\frac{\xi_0^2}{1+\xi_0^2}`$ with $`\xi_0=\frac1h(\pi+\arctan\frac h{1.5\pi})`$. The second even eigenvalue of $`\mathcal Q_0`$ is at least $`g_0:=\nu-\omega_0`$. As $`V`$ spans the lowest eigenspace of $`\mathcal Q_0`$, for $`u\perp V`$

```math
\mathcal Q_0(u,\bar u)\ge g_0\|u\|^2,\qquad\mathcal E(u)\le\mathcal Q_0(u,\bar u)+\omega_0\|u\|^2\le\chi\mathcal Q_0(u,\bar u),\quad\chi=1+\omega_0/g_0 . \tag{5}
```

*Perturbation of $`W`$.* Let $`\psi(y)=(e^y-1)/y`$. Then $`|\psi(y)|\le e^{|y|}`$ and $`|\psi'(y)|\le\frac12e^{|y|}`$. Put $`\eta'=(1+\eta)e^\varrho-1`$ and $`\mathcal X=e^{(1+\eta)e^\varrho X}`$. By (3), $`|\hat\omega\frac{d(\zeta s)}{d(s)}-1|\le\eta'`$. Writing both exponentials with $`\psi`$,

```math
|W_{\tau,\hat\omega}-\hat\omega W_0|\le|\hat\omega|\gamma_0\int wd\,\Big(\tfrac12\mathcal X\eta'X+\delta\mathcal X\Big)d\varphi\le\varepsilon_WW_0,\qquad\varepsilon_W=(1+\eta)\mathcal X\big(\tfrac12\eta'X+\delta\big)
```

on $`(0,L_0)`$, since $`\gamma_0\int wd\le W_0`$.

*Feshbach reduction.* Then

```math
|\mathcal Q_{\tau,\hat\omega}(V,V)-(1-\hat\omega)\mu_*|\le(\delta+\varepsilon_W)\mu_* .
```

For $`u\perp V`$ we have $`\mathcal Q_0(V,u)=0`$ and $`\langle V,u\rangle=0`$, so $`\langle V,W_0u\rangle=-[\omega_0\langle V,u\rangle-\langle V,W_0u\rangle]`$, and Cauchy-Schwarz for the semidefinite form gives $`|\langle V,W_0u\rangle|\le(\omega_0-\mu_*)^{1/2}(2\omega_0)^{1/2}\|u\|`$. Hence

```math
|\mathcal Q_{\tau,\hat\omega}(V,u)|\le\delta\mu_*^{1/2}\mathcal E(u)^{1/2}+\eta\sqrt{2\omega_0(\omega_0-\mu_*)}\|u\|+\varepsilon_W\omega_0\|u\|\le c_\times\mu_*^{1/2}\mathcal Q_0(u,\bar u)^{1/2},
```

```math
c_\times=\delta\sqrt\chi+\frac{\eta\sqrt{2\omega_0(\omega_0-\underline\mu)}+\varepsilon_W\omega_0}{\sqrt{g_0\underline\mu}},\qquad
\operatorname{Re}\mathcal Q_{\tau,\hat\omega}(u,\bar u)\ge q_\perp\mathcal Q_0(u,\bar u),\quad q_\perp=1-\delta\chi-(\eta+\varepsilon_W)\frac{\omega_0}{g_0}.
```

If $`q_\perp\gt 0`$, the block of $`\mathcal Q_{\tau,\hat\omega}`$ on $`V^\perp`$ is invertible (Lax-Milgram), and $`\mathcal Q_{\tau,\hat\omega}`$ is degenerate exactly when the Schur complement $`\mathcal S(\tau,\hat\omega)`$ vanishes. $`\mathcal S`$ is analytic in both variables and $`|\mathcal S-(1-\hat\omega)\mu_*|\le(\delta+\varepsilon_W+c_\times^2/q_\perp)\mu_*`$. Assume

```math
\delta+\varepsilon_W+\frac{c_\times^2}{q_\perp}\lt \eta\lt 1,\qquad q_\perp\gt 0,\ g_0\gt 0,\ \underline\mu\gt 0. \tag{6}
```

By Rouché's theorem $`\mathcal S(\tau,\cdot)`$ has exactly one zero $`f(\tau)`$ in $`|\hat\omega-1|\lt \eta`$, it is simple, and $`f`$ is analytic in $`|\tau|\lt \varrho`$. For real $`\tau`$ the function $`\gamma(L_0e^\tau)/\gamma_0`$ is continuous (the scaled kernels depend continuously on $`\tau`$ in norm, and $`\rho`$ is strictly increasing in $`\lambda`$), equals 1 at $`\tau=0`$, and is always a zero of $`\mathcal S`$ while it is in the disc. It cannot cross the circle, where $`\mathcal S\ne0`$. So it equals $`f(\tau)`$.
Finally $`\ell_e(L_0e^\tau)=\ell_e(L_0)f(\tau)^{-1/2}`$, and $`|f^{-1/2}-1|\le(1-\eta)^{-1/2}-1`$ by the binomial series. $`\square`$

For each cell the program takes the largest $`\varrho`$ in $`\{0.06,0.055,\dots,0.03\}`$ for which (6) holds with some $`\eta\in\{0.3,0.4,0.5,0.6,0.7,0.75\}`$. It uses the certified enclosure of $`\gamma_0`$, its upper end in $`\omega_0`$ and $`X`$ and its lower end in $`\underline\mu`$. All bounds are monotone in these quantities.

**Lemma 8 (cells).** Let $`\Delta`$ be analytic in $`|\tau|\lt \varrho`$ with $`|\Delta-\Delta(L_0)|\le M`$, where $`\tau=\log(L/L_0)`$ and $`M=\ell_e(L_0)((1-\eta)^{-1/2}-1)+\ell_s(L_0)\frac\delta{1-2\delta}`$. Let $`P`$ interpolate $`\Delta`$ at the $`n`$ Chebyshev nodes $`\tau_i=h\cos\frac{(2i+1)\pi}{2n}`$, $`h\lt \varrho`$, and let $`Y=\frac\varrho h+\sqrt{\varrho^2/h^2-1}`$. For real $`|\tau|\le h`$

```math
|\Delta-P|\le\frac{2M}{Y^n-Y^{-n}}\frac\varrho{\varrho-h},\qquad\Big|\frac{d(\Delta-P)}{d\tau}\Big|\le\frac{2M\varrho}{Y^n-Y^{-n}}\Big(\frac{n^2/h}{\varrho-h}+\frac1{(\varrho-h)^2}\Big).
```

*Proof.* Replace $`\Delta`$ by $`\Delta-\Delta(L_0)`$, which changes $`P`$ by the same constant. With $`T(\tau)=T_n(\tau/h)`$ and a circle of radius $`\varrho'\lt \varrho`$, Hermite's formula is $`\Delta-P=\frac1{2\pi i}\oint\frac{T(\tau)}{T(z)}\frac{\Delta(z)}{z-\tau}dz`$. Write $`z/h=\frac12(y+y^{-1})`$ with $`|y|\ge1`$. Then $`|y|+|y|^{-1}\ge2\varrho'/h`$, so $`|T(z)|\ge\frac12(|y|^n-|y|^{-n})`$ with $`|y|\ge Y(\varrho')`$. Also $`|T|\le1`$ and $`|T'|\le n^2/h`$ on $`[-h,h]`$. Differentiate the formula for the second bound and let $`\varrho'\to\varrho`$. $`\square`$

The program computes enclosures of $`\Delta`$ at the nodes, the Chebyshev coefficients $`c_k`$ of the interpolant $`\hat P`$ of their midpoints, and uses $`|\hat P-c_0|\le\sum_{k\ge1}|c_k|`$ and $`|h\hat P'-c_1|\le\sum_{k\ge2}k^2|c_k|`$. The half width $`e`$ of the node values, plus $`10^{-12}L_0`$ for the rounding of the nodes themselves, enters with the Lebesgue constant $`\frac2\pi\log n+1`$, and in the derivative with the additional Markov factor $`(n-1)^2/h`$. (By Lemma 7 and Cauchy's estimate $`\ell_e,\ell_s`$ change by less than $`5\cdot10^{-13}L_0`$ under a relative change $`10^{-14}`$ of $`L`$.)

**Result (claims 3 and 4).** 28 cells cover $`[32,85.2]`$ and give $`\Delta\lt -0.0012`$. 132 cells cover $`[87.1,30000]`$ and give $`\Delta\gt 0.0012`$. The cells that meet $`[1000,30000]`$ give $`\Delta\gt 0.11`$. A cell is accepted only if the total error is at most $`0.4`$ times the central value, so no cell passes with a thin margin. On $`[85.2,87.1]`$ one cell with $`n=9`$ gives $`0.08\lt L\Delta'(L)\lt 0.17`$. Direct enclosures give $`\Delta(86.133)\lt 0\lt \Delta(86.140)`$.

## 5. Long tubes

**Lemma 9 (claim 5).** $`\Delta\gt 0.1`$ for all $`L\ge30000`$.

*Proof.* **Corrections.** On $`(0,L)`$ let $`g_l(x)=g(x)`$, $`g_r(x)=g(L-x)`$, $`w_l=A^{-1}g_l`$, $`w_r=A^{-1}g_r`$, $`u=w_l+w_r`$, $`B=\langle g_l,w_l\rangle`$, $`C=\langle g_l,w_r\rangle`$. All are nonnegative.

*(a) Supersolution.* $`w_l\le\psi:=1.7+\frac12\log(1+x)`$, and so $`0\le u\le\bar U:=3.4+\log(1+L/2)`$.
Write $`\alpha=\frac12`$, $`\beta=1.7`$. On the half-line with zero exterior, convolution with $`p`$ sends $`1`$ to $`1-q`$, and sends $`\min(x,k)`$ to $`\min(x,k)-g(|x-k|)+g(x)`$, by the definition of $`g`$ as the convolution of $`p`$ with a kink. Since $`\log(1+x)=\int_0^\infty\min(x,k)\frac{dk}{(1+k)^2}`$,

```math
\psi-p*\psi=\beta q-\alpha g+\alpha I,\qquad I(x)=\int_0^\infty\frac{g(|x-k|)}{(1+k)^2}dk .
```

On $`k\le\frac x2`$, $`g(x-k)\ge g(x)`$. On $`|k-x|\le\frac x2`$ pair $`k=x\pm r`$ and use convexity of $`(1+k)^{-2}`$. With $`\int_0^{x/2}g\ge\frac23-\frac1x`$ this gives $`I\ge\frac{x}{x+2}g(x)+\frac{2}{(1+x)^2}(\frac23-\frac1x)_+`$. So $`\psi-p*\psi\ge g`$ follows from

```math
\frac{2\beta}t+\alpha\Big(\frac43-\frac2x\Big)_+\frac{(x+t)^2}{2(1+x)^2}\ge1+\frac{2\alpha}{x+2}, \tag{7}
```

after division by $`g=2/(x+t)^2`$, $`q/g=2/t`$. For $`x\ge17`$ the second term is at least $`(\frac43-\frac2x)(1-\frac2x)\ge\frac43-\frac{14}{3x}\ge1+\frac1x`$, because $`t\ge x`$ and $`\frac{x^2}{(1+x)^2}\ge1-\frac2x`$. On $`[0,17]`$ inequality (7) is checked on 17000 cells, with every factor at its unfavourable end. The least slack is above 0.05.
Restricting the convolution to $`(0,L)`$ makes it smaller, so $`A\psi\ge g_l`$ on $`(0,L)`$ and $`A^{-1}\ge0`$ gives $`w_l\le\psi`$. By concavity $`\psi(x)+\psi(L-x)\le2\psi(L/2)=\bar U`$.

Consequently $`2B+2C=\langle g_l+g_r,u\rangle\le\frac43\bar U`$.

*(b) Steady length.* Let $`f`$ be $`x`$ clipped to $`[0,L]`$. Convolution with $`p`$ fixes $`x`$, so $`\mathcal E(f,v)=\langle-g_l+g_r,v\rangle`$ for zero-exterior $`v`$. Completing the square,

```math
L^2E_L=\mathcal E(f)-\langle g_l-g_r,A^{-1}(g_l-g_r)\rangle=aL+\delta_f-2B+2C,\qquad\delta_f:=\mathcal E(f)-aL .
```

$`F_f(s)\le Ls^2`$ and $`\int_0^\infty ps^2=a`$ give $`\delta_f\le0`$. ($`\int_0^\infty ps^2=2\int_0^\infty g`$.) With $`y_s=(2B-\delta_f)/a\ge0`$, $`\ell_s=aL^2/(L^2E_L)\le L/(1-y_s/L)`$.

*(c) Escape length.* Let $`v=\frac L\pi\sin\frac{\pi x}L`$ on $`(0,L)`$, zero outside, $`N=\|v\|^2=\frac{L^3}{2\pi^2}`$. Let $`\hat\mu=\int_0^\infty2p(s)(1-\cos\frac{\pi s}L)ds\le\frac{a\pi^2}{L^2}`$. The uncut sine is an eigenfunction of the convolution, so

```math
Av=\hat\mu v-\tilde g_l-\tilde g_r,\qquad\tilde g_l(x)=\int_0^\infty p(x+r)\tfrac L\pi\sin\tfrac{\pi r}Ldr\le g_l(x),
```

and $`\tilde g_r`$ is its reflection. Take the trial $`z=v+u`$. With $`e=\langle g_l-\tilde g_l+g_r-\tilde g_r,u\rangle\ge0`$ and $`\langle u,Au\rangle=2B+2C`$,

```math
\langle z,Az\rangle-\hat\mu\|z\|^2=-\mathcal Y,\qquad\mathcal Y=\mathcal Y_0+\hat\mu\|u\|^2,\quad\mathcal Y_0=2B+2C+\hat\mu N-\langle v,Av\rangle-2e .
```

Let $`\|z\|^2=N(1+\kappa)`$ and $`\mathcal Y^+\ge\max(\mathcal Y,0)`$. Then $`N\frac{\langle z,Az\rangle}{\|z\|^2}=\hat\mu N-\frac{\mathcal Y}{1+\kappa}\le\hat\mu N-\mathcal Y+\kappa\mathcal Y^+\le\langle v,Av\rangle-2B+2e+\kappa\mathcal Y^+`$.
Write $`\langle v,Av\rangle=\frac{aL}2+\delta_v`$. As $`e^x\ge1+x`$ and $`z\ge0`$, $`\gamma\le\frac{\langle z,Az\rangle}{\langle z,J_1z\rangle}`$, and $`\langle z,J_1z\rangle=2\|z\|^2-\Lambda`$ with $`\Lambda=\int_0^\infty J_1F_z`$. With $`\Lambda'=\Lambda/N\ge\Lambda/\|z\|^2`$ and $`2D=a`$,

```math
\ell_e^2=\frac{\pi^2D}\gamma\ge L^2\frac{1-\Lambda'/2}{1-2y_e/L},\qquad y_e=\frac{2B-\delta_v-2e-\kappa\mathcal Y^+}a .
```

The denominator is positive because it is a positive multiple of an upper bound of $`\langle z,Az\rangle`$. Since $`(1-y)^2\ge1-2y`$, for $`0\le y_e\lt L`$ we get $`\ell_e\ge(1-\Lambda'/2)^{1/2}\frac L{1-y_e/L}`$. If $`y_e\ge y_s\ge0`$ then $`\frac L{1-y_e/L}-\frac L{1-y_s/L}\ge y_e-y_s`$. So

```math
\Delta\ge\frac{\delta_f-\delta_v-2e-\kappa\mathcal Y^+}a-\frac{\Lambda'}2\,\frac L{1-y_e/L}. \tag{8}
```

The unknown number $`B`$ has cancelled.

*(d) The main term.* On the unit scale let $`F_f(\theta)=\theta^2-\frac{\theta^3}3`$ and $`F_v`$ with $`F_v''=(1-\theta)\cos\pi\theta-\frac1\pi\sin\pi\theta`$ for $`\theta\le1`$ ($`F_f=\theta-\frac13`$, $`F_v=\pi^{-2}`$ for $`\theta\ge1`$). These are the increments of the unit ramp and of $`\frac1\pi\sin\pi x`$, since twice the autocorrelation of the derivative is the second derivative of the increment integral. Then $`\delta_f-\delta_v=L^3\int_0^\infty p(s)\mathcal W(s/L)ds`$, $`\mathcal W=F_f-F_v-\frac{\theta^2}2`$. On $`[0,1]`$

```math
\mathcal W'''=-2(1-\cos\pi\theta)+\pi(1-\theta)\sin\pi\theta,\qquad|\mathcal W'''|\le\pi^2\theta,\qquad|\mathcal W|\le\tfrac{\pi^2}{24}\theta^4,
```

and $`|\mathcal W|\le\theta^2`$ for $`\theta\ge1`$. Replace $`p`$ by $`3s^{-4}`$. By Lemma 1(4) the error is at most

```math
\frac{\pi^2}{24L}\int_0^\infty\min(3,20s^{-2})ds+\frac{20L}{3L^3}=\frac{\pi^2\sqrt{60}}{12L}+\frac{20}{3L^2}\le\frac{6.38}L+\frac{6.67}{L^2}.
```

Three integrations by parts give $`\frac3a\int_0^\infty\mathcal W\theta^{-4}d\theta=\frac1{2a}\int_0^1\frac{\mathcal W'''}\theta d\theta=\frac38\int_0^1\frac{2(\cos\pi\theta-1)+\pi(1-\theta)\sin\pi\theta}\theta d\theta=:\Delta_\infty`$. (All boundary terms vanish, since $`\mathcal W=O(\theta^4)`$ at 0 and $`\mathcal W,\mathcal W',\mathcal W''`$ are continuous at 1.)
Termwise integration gives $`\Delta_\infty=\frac38\big(-2+\sum_{k\ge1}(-1)^{k+1}\frac{\pi^{2k}}{(2k)!}(\frac{2k}{2k-1}-\frac1k)\big)`$. The terms alternate and decrease in size for $`k\ge2`$, and the partial sums to 20 and 21 give $`0.19555\lt \Delta_\infty\lt 0.19556`$. This is the limit found by the proposers.

*(e) The small terms.* First, $`\int_0^Lp(x+r)dx\le q(r)\le r^{-3}`$ and $`r-\frac L\pi\sin\frac{\pi r}L\le\min(\frac{\pi^2r^3}{6L^2},r+\frac L\pi)`$. Integrate over $`r\le L`$ and $`r\ge L`$. This gives $`\int_0^L(g_l-\tilde g_l)\le\frac1L(\frac{\pi^2}6+1+\frac1{2\pi})\le\frac{2.805}L`$, so $`2e\le\frac{11.22\bar U}L`$.
Second, $`\langle v,u\rangle\le\bar U\frac{2L^2}{\pi^2}`$ and $`\|u\|^2\le L\bar U^2`$, so $`\kappa\le\frac{8\bar U}L+\frac{2\pi^2\bar U^2}{L^2}`$.
Third, $`\hat\mu N\le\frac{aL}2`$, hence $`\hat\mu N-\langle v,Av\rangle\le-\delta_v`$. By $`F_v'''\ge-2-\pi^2\theta`$ we have $`\frac{\theta^2}2-F_v\le\frac{\theta^3}3+\frac{\pi^2\theta^4}{24}`$ for $`\theta\le1`$. So

```math
-\delta_v\le\frac13\int_0^Lps^3ds+\frac{\pi^2}{24L}\int_0^Lps^4ds+\frac L2\int_L^\infty ps^2ds\le\frac1{24}+\log L+\frac{\pi^2}8+\frac32\le\log L+2.78 .
```

With $`\hat\mu\|u\|^2\le\frac{a\pi^2\bar U^2}L`$ we may take $`\mathcal Y^+=\frac43\bar U+\log L+2.78+\frac{13.2\bar U^2}L`$. Also $`y_e\le\frac1a(\frac43\bar U+\log L+2.78)`$, which is below $`L`$.
Fourth, $`\Lambda^{1/2}\le\Lambda_v^{1/2}+\Lambda_u^{1/2}`$ with $`\Lambda_v=\int J_1F_v`$ (length-$`L`$ trial) and $`\Lambda_u=\int J_1F_u`$. $`F_v(s)\le\frac L2s^2`$ and $`F_v\le2N`$, $`J_1\le tp`$, $`t\le s+\frac2s`$, so

```math
\Lambda_v\le\frac L2\Big(\frac{\sqrt5}6+3\log L+3\Big)+\frac{L^3}{\pi^2}\Big(\frac3{2L^2}+\frac3{2L^4}\Big)\le\frac L2(3.71+3\log L).
```

For $`u\ge0`$, $`F_u\le2\|u\|^2`$, and splitting at $`s=100`$ gives $`\Lambda_u\le\sqrt{10004}\cdot\frac43\bar U+\frac{3L\bar U^2}{10^4}(1+10^{-4})`$.

*(f) Conclusion.* Insert (d) and (e) in (8). The right side is $`\Delta_\infty`$ minus a finite sum of positive terms. Each is bounded by a positive constant times a product of at most $`k`$ of the factors $`\bar U`$, $`\log L+\text{const}`$ (constants positive), divided by $`L^j`$, with $`j\ge1`$ and $`k\le4j`$, or a square root of a product of two such terms, or such a term times $`(1-y_e/L)^{-1}`$, which decreases too. Each factor $`F`$ satisfies $`F'\le\frac1L`$ and $`F\ge\log(L/2)\gt 9`$, so $`(\log F)'\lt \frac1{9L}`$ and such a term decreases for $`L\ge30000`$.
At $`L=30000`$ the four losses are at most $`0.0002`$, $`0.0037`$, $`0.0796`$ and $`0.0067`$. So $`\Delta\ge0.19555-0.0902\gt 0.1`$ for all $`L\ge30000`$. In particular $`y_e-y_s\gt 0`$, as was assumed in (8). $`\square`$

This completes the proof of the theorem. $`\square`$

## 6. What the proof needs, and what stays open

The numerical hypotheses are tested by `verify.py` in double precision with the stated rounding allowances. This is not interval arithmetic. The residuals in the certificates for $`\gamma`$ go down to about $`10^{-11}`$ near $`L=86`$ and $`10^{-17}`$ near $`L=30000`$, so these certificates rest on the rounding model of Section 2. The allowances for the library functions $`\exp,\cos,\tanh`$ and for the kernels are tested against 50-digit arithmetic at sample points. They are not formally verified. The result is for unit radius (the general radius follows by scaling), the cosine law and equal speeds.
Speed distributions, partial accommodation and other cross-sections are not treated. The value of $`L_*`$ is only located in $`(86.133,86.140)`$.
