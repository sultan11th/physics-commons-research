# Two illuminated intervals are optimal at every thermal length

## 0. Statement

Notation of the problem: $`k=2\pi`$, $`T-\ell^2T''=m`$ with $`T(0)=T(1)=0`$, balance $`\int_0^1T\cos kt\,dt=0`$, and $`A_c=J^{-1/2}`$ with $`J=\frac12\int_0^1y^2`$. A relaxed mask is a measurable $`m`$ with $`0\le m\le1`$. It is balanced if its temperature is balanced.

**Theorem.** Let $`\ell\gt 0`$ be finite. The maximum of $`J`$ over all balanced relaxed masks is attained and positive. Every maximiser is, up to a null set, the indicator of a union of exactly two disjoint intervals. After a reflection $`t\mapsto1-t`$ one of them starts at the clamp $`t=0`$. So for every finite $`\ell\gt 0`$ the minimum of $`A_c`$ over all balanced masks is attained by two illuminated intervals, and by no mask that is not of this form.

**Addition.** For $`0.002\le\ell\le0.120`$ the second interval ends before the clamp $`t=1`$. For $`\ell\ge0.138`$ it ends at the clamp $`t=1`$.

The proof has an analytic part (Sections 1 to 6) and a finite computation in ball arithmetic (`verify.py` with the box list `cover.json`). The analytic part reduces the theorem to a finite list of strict inequalities between explicit elementary functions. The program proves these inequalities on 1 + 305 + 118 boxes that cover all $`\ell\gt 0`$. Statements that rest on the program are marked **[C]**.

The comparison of an arbitrary mask with one candidate through a loss $`\delta`$ along the candidate and an orthogonal part $`E`$ was used by Y. Soga in issue 15857 (file finite.md) for exact stationary candidates in five narrow bands of $`\ell`$. Here it is used with approximate candidates, with a free vector $`z`$, with a multiplier for the reflection, and it is followed by a stability argument (Section 4) which does not need the exact optimum. This is what allows wide boxes and the two unbounded ranges.

## 1. Modal form of the problem

**Lemma 1 (modes).** Let $`r`$ run through the functions

```math
r_\nu(t)=\sqrt2\,\hat r_\nu(t),\qquad \hat r_\nu(t)=\cos\nu t-q_\nu\sin\nu t,
```

with (parity $`p=1`$) $`\nu=2\pi j`$, $`j\ge1`$, $`q_\nu=0`$, and (parity $`p=-1`$) $`\nu`$ a positive root of $`\tan(\nu/2)=\nu/2`$, $`q_\nu=2/\nu`$. They are an orthonormal basis of $`\{1,t\}^\perp\subset L^2(0,1)`$. There is exactly one odd root in each interval $`(2\pi j,(2j+1)\pi)`$, $`j\ge1`$, and no other. Also $`r_\nu(1-t)=p\,r_\nu(t)`$.

*Proof.* The map $`u\mapsto u''`$ is an isometry of $`H^2_0(0,1)`$ with norm $`\|u''\|`$ onto $`\{1,t\}^\perp`$. (If $`g\perp1,t`$ then $`u(t)=\int_0^t(t-s)g(s)ds`$ lies in $`H^2_0`$. The converse is an integration by parts.) The form $`\int u'^2`$ is compact and positive on $`H_0^2`$. So the eigenfunctions of $`\int u''\phi''=\nu^2\int u'\phi'`$ are complete and their second derivatives, normalised, are an orthonormal basis of $`\{1,t\}^\perp`$. The eigenvalue equation is $`u''''=-\nu^2u''`$. So $`r=u''`$ solves $`r''=-\nu^2r`$ and is orthogonal to $`1`$ and $`t`$. Conversely each such $`r`$ gives an eigenfunction. Split $`r`$ into parts even and odd about $`t=1/2`$. An even $`r=\cos(\nu(t-\frac12))`$ is orthogonal to $`1`$ iff $`\sin(\nu/2)=0`$, and it is then orthogonal to $`t`$. An odd $`r=\sin(\nu(t-\frac12))`$ is orthogonal to $`1`$, and to $`t`$ iff $`\tan(\nu/2)=\nu/2`$. With $`x=\nu/2`$, the function $`\tan x-x`$ is increasing on each branch, vanishes at $`0`$, so it has no zero in $`(0,\pi/2)`$, and it has exactly one zero in each $`(j\pi-\frac\pi2,j\pi+\frac\pi2)`$, which lies in $`(j\pi,j\pi+\frac\pi2)`$ because $`\tan j\pi-j\pi\lt 0`$. In the odd case $`\cos\nu t-\frac2\nu\sin\nu t=-A\sin(\nu(t-\frac12))`$ with $`A^2=1+4/\nu^2`$, since $`\tan(\nu/2)=\nu/2`$. Its squared norm is $`A^2(\frac12-\frac{\sin\nu}{2\nu})`$ and $`\sin\nu=\frac{4\nu}{4+\nu^2}`$, which gives $`\frac{\nu^2+4}{\nu^2}\cdot\frac{\nu^2}{2(\nu^2+4)}=\frac12`$. The even case is immediate. Parity is clear. $`\square`$

Order the frequencies above $`k`$ as $`\nu_1\lt \nu_2\lt \dots`$. By Lemma 1, for even $`n`$ we have $`\nu_n=(n+2)\pi`$ with parity $`1`$, and for odd $`n`$ the frequency $`\nu_n\in((n+1)\pi,(n+2)\pi)`$ has parity $`-1`$. In both cases $`\nu_n\ge(n+1)\pi`$. Put $`\lambda=\nu_1`$, which lies in $`(2\pi,3\pi)`$. The value $`\nu=k`$ is the first mode $`\sqrt2\cos kt`$.

**Lemma 2 (objective).** If $`T`$ is balanced then

```math
J=\sum_{\nu\gt k}B(\nu)\langle T,r_\nu\rangle^2,\qquad B(\nu)=\frac{\nu^2}{2(\nu^2-k^2)^2}.
```

*Proof.* Put $`v_\nu(t)=\int_0^tr_\nu`$. The derivatives of functions in $`V_0`$ are exactly the $`g\in L^2`$ with $`\int g=0`$, $`\int tg=0`$ (from $`\int v=0`$) and $`\int g\cos kt=0`$ (from $`\int v\sin kt=0`$). So $`\{v_\nu'\}_{\nu\gt k}`$ is an orthonormal basis of $`V_0'`$. Since $`r_\nu=-r_\nu''/\nu^2`$, we have $`v_\nu=-(r_\nu'-r_\nu'(0))/\nu^2`$, and with $`\int v_\mu=0`$, $`v_\mu(0)=v_\mu(1)=0`$ an integration by parts gives $`\int v_\nu v_\mu=\nu^{-2}\int r_\nu r_\mu=\nu^{-2}\delta_{\nu\mu}`$. Write $`y=\sum c_\nu v_\nu`$. The equation for $`y`$ gives $`c_\nu(1-k^2/\nu^2)=\langle T,r_\nu\rangle`$. So $`\frac12\int y^2=\frac12\sum c_\nu^2/\nu^2`$, which is the formula. $`\square`$

**Moving to the mask.** Let $`H_\ell=(1-\ell^2D^2)^{-1}`$ with zero boundary values. It is self-adjoint and $`T=H_\ell m`$. Let

```math
e_c(t)=\frac{\cosh((\frac12-t)/\ell)}{\cosh(1/2\ell)},\quad e_s(t)=\frac{\sinh((\frac12-t)/\ell)}{\sinh(1/2\ell)},\quad D_\nu=\hat r_\nu-\begin{cases}e_c&(p=1)\\ e_s&(p=-1)\end{cases},\quad f=e_c-\cos kt .
```

$`D_\nu`$ vanishes at both ends, because $`\hat r_\nu(0)=1`$ and $`\hat r_\nu(1)=p`$, and $`(1-\ell^2D^2)D_\nu=(1+\ell^2\nu^2)\hat r_\nu`$. So $`H_\ell\hat r_\nu=D_\nu/(1+\ell^2\nu^2)`$. In the same way $`H_\ell\cos kt=-f/(1+\ell^2k^2)`$. Hence balance is $`\int mf=0`$, and for balanced $`m`$

```math
J(m)=|v(m)|^2,\qquad v(m)=\int_0^1m(t)\varphi(t)\,dt\in\ell^2,\qquad \varphi_\nu=\sqrt{2B(\nu)}\,\frac{D_\nu}{1+\ell^2\nu^2},\qquad \sqrt{2B(\nu)}=\frac{\nu}{\nu^2-k^2}. \tag{1}
```

The vectors $`\varphi(t)`$ have uniformly bounded norm since $`\sqrt{2B(\nu)}=O(1/\nu)`$.

**Free scalings.** All tests below compare $`v(m)`$ with $`v`$ of a candidate at the same $`\ell`$. They do not change if $`\varphi`$, or $`f`$, or the measure $`dt`$ is multiplied by a positive function of $`\ell`$. We use $`\Phi=(1+\ell^2\lambda^2)\varphi`$, so

```math
\Phi_\nu=\sigma_\nu D_\nu,\qquad \sigma_\nu=\sqrt{2B(\nu)}\,\frac{1+\ell^2\lambda^2}{1+\ell^2\nu^2}.
```

**Lemma 3 (maximisers).** The maximum of $`J`$ over balanced relaxed masks is attained and positive. For each maximiser $`m`$ there is $`\tau_m\in\mathbb R`$ such that, with $`G_m=\varphi\cdot v(m)-\tau_mf`$, we have $`m=1`$ a.e. on $`\{G_m\gt 0\}`$ and $`m=0`$ a.e. on $`\{G_m\lt 0\}`$.

*Proof.* The set $`C`$ of balanced relaxed masks is convex and weak-* compact. $`m\mapsto v(m)`$ is weak-* to norm continuous, because each coordinate is continuous and the tails are uniformly small. So the maximum is attained. It is positive because $`J=0`$ on $`C`$ would force $`H_\ell m\in\mathrm{span}\{1,t\}`$ for all $`m\in C`$ by Lemma 1 (balance removes $`\cos kt`$), so $`H_\ell m=0`$ and $`m=0`$, but $`C`$ contains nonzero masks since $`f\lt 0`$ near the clamps ($`f(0)=0`$, $`f'(0)\lt 0`$) and $`f(1/2)\gt 0`$. Let $`m`$ be a maximiser and $`m'\in C`$. By convexity $`0\ge J(m')-J(m)\ge2v(m)\cdot(v(m')-v(m))`$. So $`m`$ maximises $`\int m'\,\varphi\cdot v(m)`$ over $`C`$. The set $`\{(\int m'f,\int m'\,\varphi\cdot v(m)):0\le m'\le1\}`$ is compact and convex in $`\mathbb R^2`$, and $`0`$ is an interior point of its projection to the first axis because $`f`$ takes both signs. So its upper boundary has a supporting line of finite slope $`\tau_m`$ over $`0`$. This says that $`m`$ maximises $`\int m'G_m`$ over all $`0\le m'\le1`$. $`\square`$

**Reflection.** If $`m`$ is balanced, so is $`m(1-\cdot)`$, and $`v_\nu(m(1-\cdot))=p_\nu v_\nu(m)`$. So $`J`$ is unchanged. The number of intervals is unchanged too. We may replace a maximiser by its reflection.

**Monotonicity facts.** (a) $`e_c(t)`$ and $`e_s(t)`$ increase with $`\ell`$ for $`0\le t\le\frac12`$, since $`\cosh(ux)/\cosh x`$ and $`\sinh(ux)/\sinh x`$ decrease in $`x`$ for $`0\le u\le1`$. (b) $`0\le e_s\le e_c\le1`$ on $`[0,\frac12]`$, both decrease in $`t`$ there, $`e''=e/\ell^2`$, $`e_c'=-\ell^{-1}e_s\tanh(1/2\ell)`$, $`e_s'=-\ell^{-1}e_c\coth(1/2\ell)`$. (c) $`(1+\ell^2\lambda^2)/(1+\ell^2\nu^2)`$ is monotone in $`\ell`$. (d) $`|\hat r_\nu|\le(1+4/\nu^2)^{1/2}`$ and $`|\hat r_\nu'|\le\nu(1+4/\nu^2)^{1/2}`$.

## 2. The comparison test

Fix $`\ell`$. Fix a balanced mask $`m_1=\mathbf 1_{U_1}`$ (the candidate), a vector $`w\neq0`$ in $`\ell^2`$, a number $`\tau`$ and a vector $`z\in\ell^2`$. No optimality of these objects is needed. Let $`P`$ be the orthogonal projection onto $`w^\perp`$, $`\hat w=w/|w|`$ and

```math
g=\Phi\cdot w-\tau f,\qquad \rho(t)=|P(\Phi(t)-f(t)z)|,\qquad s=+1\text{ on }U_1,\ -1\text{ off }U_1 .
```

```math
p_1=v(m_1)\cdot\hat w\gt 0,\qquad E_1=|Pv(m_1)|.
```

For a balanced relaxed mask $`m`$ put $`d=m-m_1`$. Then $`|d|\le1`$, $`d=-s|d|`$ and $`\int df=0`$. Put

```math
L=\int g\,(m_1-m)=\int|d|\,g\,s,\qquad \delta=\frac{L}{p_1|w|},\qquad E=|Pv(m)|.
```

**Lemma 4.**
(i) $`v(m)\cdot\hat w=p_1(1-\delta)`$.
(ii) For all real $`q,\kappa`$: $`E\le E_1+qL+\int[\rho-q\,g\,s+\kappa fs]_+`$.
(iii) Let $`w_o`$ be the part of $`w`$ in the coordinates with $`p=-1`$. If $`v(m)\cdot w_o\ge0`$ and $`\kappa_2\ge0`$, then
$`E\le E_1+\kappa_2\,v(m_1)\cdot w_o+qL+\int[\rho-q\,g\,s+\kappa fs-\kappa_2s\,\Phi\cdot w_o]_+`$.
(iv) $`|P(v(m)-v(m_1))|\le qL+\int[\rho-q\,g\,s]_+`$ for $`q\ge0`$.
(v) If $`J(m)\ge J(m_1)`$ then $`(E/p_1)^2\ge2\delta-\delta^2`$.

*Proof.* (i) By balance of $`m`$ and $`m_1`$, $`L=(v(m_1)-v(m))\cdot w`$. (iv) and (ii): $`P(v(m)-v(m_1))=\int dP\Phi=\int dP(\Phi-fz)`$, so its norm is at most $`\int|d|\rho=qL+\int|d|(\rho-qgs)`$. For (ii) add $`0=-\kappa\int df=\int|d|\kappa fs`$ and use $`0\le|d|\le1`$. (iii) Add $`\kappa_2v(m)\cdot w_o=\kappa_2v(m_1)\cdot w_o-\kappa_2\int|d|s\,\Phi\cdot w_o\ge0`$. (v) $`p_1^2(1-\delta)^2+E^2=|v(m)|^2\ge|v(m_1)|^2\ge p_1^2`$. $`\square`$

So each choice of $`q,\kappa,\kappa_2`$ gives a line $`E/p_1\le A+Q\delta`$ for $`\delta\ge0`$, with $`Q=q|w|`$. If $`(A+Q\delta)^2\lt 2\delta-\delta^2`$ at two values of $`\delta`$, then it holds between them, because the difference of the two sides is a convex quadratic polynomial in $`\delta`$. By (v) no $`m`$ with $`J(m)\ge J(m_1)`$ has its $`\delta`$ there. The program uses the lines with $`q\in\{64,32,16,8,4,2,1,\frac12\}`$, $`\kappa=\kappa_2=0`$ and the 27 lines of type (iii) with $`q\in\{2,1,\frac12\}`$, $`\kappa\in\{0,0.3\tau,0.8\tau\}`$, $`\kappa_2\in\{0,0.6,1.2\}`$ (here $`\kappa`$ may have any sign, only $`\kappa_2\ge0`$ is needed).

**Upper limit for $`\delta`$.** One of two arguments is used.

*(O) Orientation by $`w_o`$.* After a reflection $`v(m)\cdot w_o\ge0`$. With $`w_e=w-w_o`$ and any real $`c`$, $`v(m)\cdot w\ge v(m)\cdot w_e=\int m(\Phi\cdot w_e-cf)\ge-\int[-(\Phi\cdot w_e-cf)]_+=:-I_c`$. By (i), $`\delta\le1+I_c/(p_1|w|)`$.

*(S) Orientation by the first mode* (used for $`\ell\le0.06`$, where only the lines with $`\kappa_2=0`$ are used). After a reflection $`v_1(m)\ge0`$, where $`v_1`$ is the coordinate of $`\nu_1=\lambda`$. Let $`b_1=B(\nu_1)\gt b_2=B(\nu_2)`$ and $`\theta=\langle T,r_\lambda\rangle`$. Since $`0\le T\le1`$, $`\sum_\nu\langle T,r_\nu\rangle^2\le\int T^2-(\int T)^2\le\int T-(\int T)^2\le\frac14`$. As $`B`$ decreases, $`J(m)\le\frac{b_2}4+(b_1-b_2)\theta^2`$. So

```math
\frac{v_1(m)^2}{|v(m)|^2}=\frac{b_1\theta^2}{J(m)}\ge c^2:=\frac{1-b_2/(4J_-)}{1-b_2/b_1}\quad\text{if }J(m)\ge J_-,
```

where $`J_-\le J(m_1)`$ is computed from $`p_1`$. Splitting off the first coordinate gives $`v(m)\cdot\hat w\ge|v(m)|\,\chi_0`$, $`\chi_0=c\,\hat w_1-\sqrt{1-c^2}\sqrt{1-\hat w_1^2}`$. If $`\chi_0\gt 0`$ then $`v(m)\cdot\hat w\ge p_1\chi_0`$, so $`\delta\le1-\chi_0`$.

**Conclusion of the test.** If the excluded intervals of $`\delta`$ cover $`(\delta_*,\delta_{\max}]`$, then every (suitably reflected) $`m`$ with $`J(m)\ge J(m_1)`$, in particular every maximiser, has $`\delta\le\delta_*`$. By (iv), $`|P(v(m)-v(m_1))|\le X`$ with a computed $`X`$. **[C]** In all boxes this succeeds with $`\delta_*\lt 0.0154`$. (A negative $`\delta`$ is possible a priori and is included in $`\delta\le\delta_*`$.)

## 3. What changes for approximate comparison functions

For the range of small $`\ell`$ (Section 6) $`m_1`$ is replaced by a function that is not the best comparison mask itself. Then (v) becomes: if $`J(m)\ge J(m_2)`$ for another balanced mask $`m_2`$ with loss $`L(m_2)\le\Lambda`$ and $`\Lambda'=\Lambda/(p_1|w|)\lt 1`$, then

```math
(E/p_1)^2\ge(1-\Lambda')^2-(1-\delta)^2=(\delta-\Lambda')(2-\delta-\Lambda'), \tag{2}
```

because $`|v(m_2)|\ge v(m_2)\cdot\hat w\ge p_1(1-\Lambda')`$. The right side decreases in $`\Lambda'`$, so an upper bound of $`\Lambda'`$ may be used. Convexity in $`\delta`$ is used as before. In (S) the conclusion becomes $`\delta\le1-(1-\Lambda')\chi_0`$, with $`J_-`$ computed from $`p_1(1-\Lambda')`$.

## 4. From closeness to the number of intervals

Let $`m`$ be a maximiser with $`\delta\le\delta_*\lt 1`$ and $`|P(v(m)-v(m_1))|\le X`$. Put $`v_\perp=Pv(m)`$, so $`|v_\perp|\le E_1+X`$, and $`\gamma=p_1(1-\delta)/|w|\gt 0`$.

**Lemma 5.** There is $`\theta\in\mathbb R`$ with $`G_m=\gamma\,(g+\xi-\theta f)`$, where $`|\xi|\le\chi\rho`$, $`|\xi'|\le\chi\rho_1`$, $`\rho_1=|P(\Phi'-f'z)|`$ and $`\chi=(E_1+X)|w|/(p_1(1-\delta_*))`$.

*Proof.* $`\Phi\cdot v(m)=(\Phi\cdot\hat w)\,p_1(1-\delta)+\Phi\cdot v_\perp=\gamma(g+\tau f)+(\Phi-fz)\cdot v_\perp+f\,z\cdot v_\perp`$. Take $`\xi=(\Phi-fz)\cdot v_\perp/\gamma`$ and collect all multiples of $`f`$ in $`\theta`$. As $`v_\perp\perp w`$, only $`P(\Phi-fz)`$ enters. The same holds for the derivative. $`\square`$

**Lemma 6 (size of $`\theta`$).** Suppose $`\vartheta\gt 0`$ and the following integral is negative: over the set where $`f\gt 0`$ integrate $`f`$ where $`g+\chi\rho-\vartheta f\ge0`$, and over the set where $`f\lt 0`$ integrate $`f`$ where $`g-\chi\rho-\vartheta f\gt 0`$. Then $`\theta\lt \vartheta`$. The mirrored statement gives $`\theta\gt -\vartheta`$.

*Proof.* If $`\theta\ge\vartheta`$, then where $`f\gt 0`$ and $`g+\chi\rho-\vartheta f\lt 0`$ we have $`G_m\lt 0`$ and $`m=0`$. Where $`f\lt 0`$ and $`g-\chi\rho-\vartheta f\gt 0`$ we have $`G_m\gt 0`$ and $`m=1`$. So $`\int mf`$ is at most the stated integral, which contradicts balance. $`\square`$

On a cell where $`f`$ changes sign the program adds the positive bound for $`f`$ in full. **[C]** In each box a $`\vartheta`$ is found and used below.

**Lemma 7 (counting).** Divide $`[0,1]`$ into cells. Mark a cell $`+`$ or $`-`$ if $`g\pm(\chi\rho+\vartheta|f|)`$ has that sign on the whole cell. Mark other cells $`\uparrow`$ or $`\downarrow`$ if $`g'\pm(\chi\rho_1+\vartheta|f'|)`$ has that sign on the whole cell. If every maximal run of cells without a sign mark consists of only $`\uparrow`$ or only $`\downarrow`$, then the zeros of $`G_m`$ in $`(0,1)`$ are finitely many. The number of components of $`\{G_m\gt 0\}`$ is at most the number of groups of $`+`$ in the resulting sign sequence, where a run next to an end of $`[0,1]`$ contributes the sign forced by $`G_m(0)=G_m(1)=0`$. It is at least two if marks $`+,-,+`$ occur in this order.

*Proof.* By Lemmas 5 and 6 the marks give true signs of $`G_m`$ and $`G_m'`$. In a run between two sign marks $`G_m`$ is strictly monotone. So it changes sign at most once, and only if the two signs differ. In a run at $`t=0`$, $`G_m`$ is monotone and starts at $`0`$, so it has one sign. The same holds at $`t=1`$. The last statement is clear. $`\square`$

**Lemma 8 (a cut close to the clamp).** Let $`(t_*,1]`$ be the set after the last $`+`$ cell. Suppose it starts with $`\downarrow`$ cells (possibly none) and on all later cells $`G_m''\gt 0`$. Then there is no component of $`\{G_m\gt 0\}`$ inside $`(t_*,1]`$ apart from the one that contains $`t_*`$, and $`G_m`$ has at most one zero in $`(t_*,1)`$.

*Proof.* On the $`\downarrow`$ part $`G_m`$ decreases from a positive value. Let $`x`$ be the start of the convex part. If $`G_m(x)\le0`$, strict convexity and $`G_m(1)=0`$ give $`G_m\lt 0`$ on $`(x,1)`$. If $`G_m(x)\gt 0`$, a strictly convex function that is positive at $`x`$ and zero at $`1`$ has at most one zero in $`(x,1)`$ and is negative after it. $`\square`$

The sign of $`G_m''`$ comes from $`\ell^2G_m''=G_m-H_m`$, $`H_m=(1-\ell^2D^2)G_m`$. By linearity $`H_m=\gamma(g^H+\xi^H-\theta f^H)`$ with the same formulas, where $`\Phi`$ and $`f`$ are replaced by $`\Phi^H_\nu=\sqrt{2B(\nu)}(1+\ell^2\lambda^2)\hat r_\nu`$ and $`f^H=-(1+\ell^2k^2)\cos kt`$. (The series for $`H_m`$ converges absolutely because $`\Phi^H`$ and $`v(m)`$ are in $`\ell^2`$.) The program uses this test in 10 boxes near $`\ell=0.13`$, where the end of the second interval reaches the clamp.

If the count is at most two, then $`\{G_m=0\}`$ is a finite set and Lemma 3 shows $`m=\mathbf 1_{\{G_m\gt 0\}}`$ a.e. This is the claim of the theorem for this $`\ell`$.

## 5. The boxes for $`\ell\ge0.002`$

### 5.1 Middle range $`0.002\le\ell\le1`$

A box is $`[\ell_0,\ell_1]`$ with stored dyadic numbers $`a,b,c`$. The reference set is $`U_0=[0,a]\cup[b,c]`$, $`\frac12\le b\lt c\le1`$. For each $`\ell`$ in the box the candidate is $`U_1=[0,a]\cup[b_1,c]`$ with $`b_1=b_1(\ell)`$ fixed by balance. If $`|\int_{U_0}f|\le F`$ and $`f\ge f_{\min}\gt 0`$ on the window $`|t-b|\le\Delta`$ with $`\Delta f_{\min}\ge F`$, then the intermediate value theorem gives such a $`b_1`$ with $`|b_1-b|\le\Delta`$. The program checks this and treats all cells that meet the window as cells with unknown $`s`$, where the larger of the two integrands is taken. The vectors $`w,z`$ and the number $`\tau`$ are floating numbers computed from the centre of the box: $`w\approx v(U_0)/|v(U_0)|`$, $`\tau`$ such that $`g(a)\approx0`$, and $`z`$ the weighted mean $`\sum_i(f\,P\Phi/|g'|)(t_i)/\sum_i(f^2/|g'|)(t_i)`$ over the cuts. They are exact dyadic data for the proof.

*Folding.* By parity $`\Phi_\nu(1-t)=p\,\Phi_\nu(t)`$ and $`f(1-t)=f(t)`$. So only cells in $`[0,\frac12]`$ are evaluated, for the two sides $`t`$ and $`1-t`$.

*Cells.* On a cell with centre $`t_c`$ and half width $`h`$, $`|D_\nu(t)-D_\nu(t_c)|\le(|D_\nu'(t_c)|+M_2h/2)h`$ and $`|D'_\nu(t)-D'_\nu(t_c)|\le M_2h`$ with $`M_2=\nu^2(1+4/\nu^2)^{1/2}+\ell_0^{-2}\sup e_c`$. By (b) the supremum of $`e_c`$ is its value at the left end of the cell for $`\ell=\ell_1`$. The same holds for $`f`$ with $`k^2`$ in place of the first term. The dependence on $`\ell`$ enters through $`e_c,e_s`$ and $`\sigma_\nu`$ (by (a) and (c) the values at $`\ell_0,\ell_1`$ enclose them) and through products with $`1/\ell`$ and $`\tanh(1/2\ell)`$ (enclosed as balls).

*Norms.* Let $`C`$ be the vector of centres and $`R`$ the vector of radii of $`\Phi`$. Then $`\rho\le|P(C-f_cz)|+|R|+f_r|z|`$. The first term is computed from $`|C|^2`$, $`w\cdot C`$, $`z\cdot C`$, $`|w|^2`$, $`w\cdot z`$, $`|z|^2`$.

*Tails.* Modes with $`n\gt N`$ have $`w_\nu=z_\nu=0`$. Here $`N\ge60`$, so $`\nu\gt 60\pi`$ and $`|D_\nu|\le1+(1+4/\nu^2)^{1/2}\le2.01`$ and $`|D_\nu'|\le1.01\nu+\ell^{-1}\coth(1/2\ell)`$. With $`\nu_n\ge(n+1)\pi`$ and the monotone majorants $`\sigma_\nu\le\frac{\nu}{\nu^2-k^2}\frac{1+\ell_0^2\lambda^2}{1+\ell_0^2\nu^2}`$ the $`\ell^2`$ norms of the tails of $`\Phi`$, $`\Phi'`$, $`\Phi^H`$ are bounded by a sum over 60000 terms and an integral for the rest. They are added to $`\rho`$, $`\rho_1`$, $`\rho^H`$ in quadrature, and to $`E_1`$ after multiplication with $`|U_1|`$.

*The vector $`v(m_1)`$* comes from exact primitives. $`\int e_c`$ and $`\int e_s`$ over fixed subsets of $`[0,\frac12]`$ increase with $`\ell`$. The change from $`b`$ to $`b_1`$ is bounded by $`\Delta`$ times the supremum of $`|\Phi_\nu|`$ on the window.

**[C]** 305 boxes with common end points cover $`[0.002,1]`$. In each the test of Section 2 succeeds and the count of Section 4 is exactly two.

### 5.2 Large lengths $`\ell\ge1`$

Put $`s=\ell^{-2}\in(0,1]`$. The boxes are $`s\in[s_0,s_1]`$, the first one with $`s_0=0`$ (only $`s\gt 0`$ is meant). Near a clamp write $`t=sx`$. We divide $`\Phi`$ and $`f`$ by the positive function $`st`$ and use the measure $`x\,dx`$, since $`st\,dt=s^3x\,dx`$. With $`\operatorname{sinc}y=\sin y/y`$ put

```math
A_\nu=\frac{2\sin^2(\nu t/2)}{st}=\frac{\nu^2x}2\operatorname{sinc}^2\frac{\nu sx}2,\quad C_\nu=\frac{2(1-\operatorname{sinc}\nu t)}{s},\quad \mathcal E_c=\frac{1-e_c}{st},\quad \mathcal E_s=\frac{1-2t-e_s}{st}.
```

From $`\hat r_\nu-e=(\cos\nu t-1)+(1-e_c)`$ for $`p=1`$, and $`\hat r_\nu-e=(\cos\nu t-1)+(2t-\frac2\nu\sin\nu t)+(1-2t-e_s)`$ for $`p=-1`$,

```math
\frac{\Phi_\nu}{st}=\sigma_\nu(-A_\nu+\mathcal E_c)\ (p=1),\qquad \sigma_\nu(-A_\nu+C_\nu+\mathcal E_s)\ (p=-1),\qquad \frac f{st}=A_k-\mathcal E_c,\qquad \sigma_\nu=\sqrt{2B(\nu)}\frac{s+\lambda^2}{s+\nu^2}.
```

With $`u=1-2t`$, $`h(q)=\sum_{n\ge0}q^n/(2n+1)!`$ and $`c(q)=\sum_{n\ge0} q^n/(2n)!`$,

```math
\mathcal E_c=\frac{1-t}2\,\frac{h(\frac{st^2}4)h(\frac{s(1-t)^2}4)}{c(\frac s4)},\qquad \mathcal E_s=u(1-t)\,\frac{\sum_{n\ge1}(\frac s4)^{n-1}\frac{1}{(2n+1)!}\sum_{j\lt n}u^{2j}}{h(\frac s4)} .
```

The first formula is $`1-\cosh(\alpha u)/\cosh\alpha=2\sinh(\alpha t)\sinh(\alpha(1-t))/\cosh\alpha`$ with $`\alpha=1/2\ell`$, $`\alpha^2=s/4`$. The second is $`1-u^{2n}=4t(1-t)\sum_{j\lt n}u^{2j}`$ applied to the series of $`h(\alpha^2)-h(\alpha^2u^2)`$. All expressions are regular down to $`s=0`$, so one ball for $`s`$ gives finite enclosures also for $`s_0=0`$.

*Bounds used.* $`0\le\mathcal E_c,\mathcal E_s\le\frac12`$, because $`1-e_c`$ and $`1-2t-e_s`$ vanish at $`0`$ and $`1`$ (the second one is considered on $`[0,\frac12]`$, where it vanishes at both ends) and have second derivatives $`-se_c`$ and $`-se_s`$ in $`[-s,0]`$. Comparison with $`st(1-t)/2`$ gives the bound. $`|\operatorname{sinc}'y|\le\min(y/3,\frac12)`$, $`|\operatorname{sinc}''|\le\frac13`$ (from $`\operatorname{sinc}y=\int_0^1\cos(yr)dr`$). $`(1-\operatorname{sinc}y)/y\le\min(y/6,1.22/y)\le0.451`$, because $`1-\operatorname{sinc}y\le y^2/6`$ and $`\operatorname{sinc}y\ge-0.2173`$. (For $`y\ge4.61`$ use $`|\operatorname{sinc}y|\le1/y`$. On $`(0,4.61)`$ the only critical point is $`y=4.4934\ldots`$ with $`\tan y=y`$ and value $`-0.21723\ldots`$) $`\partial_xA_\nu=\nu^2\mu(y)`$ with $`y=\nu sx/2`$, $`\mu(y)=\operatorname{sinc}2y-\frac12\operatorname{sinc}^2y`$, and $`|\mu|\le0.521`$. Indeed $`2\mu=2ab-b^2`$ with $`a=\cos y`$, $`b=\operatorname{sinc}y`$, so $`2\mu\le a^2\le1`$. If $`ab\ge0`$ then $`-2\mu\le b^2\le1`$. If $`ab\lt 0`$ then $`y\gt \pi/2`$ and $`-2\mu=b^2+|\sin2y|/y\le4/\pi^2+2/\pi\lt 1.042`$. Also $`|\mu'|\le\min(5y/3,1.32)`$, since $`\mu'(y)=2\operatorname{sinc}'(2y)-\operatorname{sinc}y\operatorname{sinc}'y`$ and $`|\operatorname{sinc}'|\le0.4362`$. (For $`y\ge4.6`$ use $`|\operatorname{sinc}'y|\le(1+1/y)/y\lt 0.27`$. Critical points of $`\operatorname{sinc}'`$ are the zeros of $`h_0(y)=(y^2-2)\sin y+2y\cos y`$. As $`h_0(0)=0`$ and $`h_0'=y^2\cos y`$, there is exactly one in $`(0,3\pi/2)`$, at $`y=2.0815\ldots`$ with value $`-0.43618\ldots`$) $`|\partial_sA_\nu|\le\nu^2x\min(y/3,\frac12)\,\nu x/2`$ and $`|\partial_sC_\nu|=2s^{-2}|Y\operatorname{sinc}'Y+1-\operatorname{sinc}Y|\le\frac23\nu^2x^2`$ with $`Y=\nu sx`$. (Here $`0\le1-\operatorname{sinc}Y\le Y^2/6`$ and $`|Y\operatorname{sinc}'Y|\le Y^2/3`$. For $`Y\le\pi`$ the two terms have opposite signs, for $`Y\gt \pi`$ the sum of the absolute values is at most $`1.22+\frac12Y\le Y^2/3`$.) $`\partial_xC_\nu=-2\nu\operatorname{sinc}'Y`$. The logarithmic derivatives of $`\mathcal E_c`$ and $`\mathcal E_s`$ in $`t`$ are at most $`\frac1{1-t}+\frac s6`$ and $`\frac2{1-2t}+\frac1{1-t}+\frac s{10}`$ in absolute value.

*Proof of the last two bounds.* The coefficients of $`h'`$ are $`\frac{n+1}{(2n+3)!}=\frac1{2(2n+3)}\cdot\frac1{(2n+1)!}`$, so $`0\le h'/h\le\frac16`$ on $`[0,\infty)`$. The logarithmic derivative of $`\mathcal E_c`$ is $`-\frac1{1-t}+\frac{st}2\frac{h'}h(\frac{st^2}4)-\frac{s(1-t)}2\frac{h'}h(\frac{s(1-t)^2}4)`$. The last two terms have opposite signs and each is at most $`\frac s{12}`$ in absolute value. This gives the first bound. For $`\mathcal E_s`$ let $`W=\sum_{n\ge1}c_nS_n(u)`$ with $`c_n=(\frac s4)^{n-1}\frac1{(2n+1)!}`$ and $`S_n=\sum_{j\lt n}u^{2j}`$. For $`0\le u\le1`$ we have $`0\le S_n'(u)\le\sum_{j\lt n}2j=n(n-1)`$ and $`W\ge c_1=\frac16`$. As $`du/dt=-2`$,

```math
\Bigl|\frac{\partial_tW}W\Bigr|\le12\sum_{n\ge2}n(n-1)c_n=\frac s{20}+\frac{s^2}{1120}+\dots\lt \frac s{10}\qquad(0\lt s\le1),
```

since from $`n=3`$ on each term is less than $`\frac1{100}`$ of the one before. The factors $`u`$ and $`1-t`$ of $`\mathcal E_s`$ give $`\frac2{1-2t}`$ and $`\frac1{1-t}`$. $`\square`$

*Cell means.* For $`v(m_1)`$ the mean over a cell of width $`\Delta`$ and centre $`x_c`$ with weight $`x\,dx`$ is used. The mean of $`x-x_c`$ is $`\Delta^2/(12x_c)`$, so the mean of a function $`F`$ differs from $`F(x_c)`$ by at most $`|F'(x_c)|\Delta^2/(12x_c)+\sup|F''|\Delta^2/8`$.

*Inner and outer zone.* The inner zone is $`0\le x\le X=0.3`$ at each clamp. The outer zone is $`t\in[Xs,\frac12]`$ on each side. There everything is divided once more by $`x`$. With $`\eta=1/x=s/t`$,

```math
\frac{\Phi_\nu}{stx}=\sigma_\nu\Bigl(-\frac{\nu^2}2\operatorname{sinc}^2\frac{\nu t}2+[p=-1]\frac{2(1-\operatorname{sinc}\nu t)}t+\eta\,\mathcal E\Bigr),\qquad \frac f{stx}=\frac{k^2}2\operatorname{sinc}^2\frac{kt}2-\eta\,\mathcal E_c .
```

For fixed $`t`$ and fixed value of $`\mathcal E`$ this is affine in $`\eta`$. In the outer zone $`s=-1`$ (no candidate interval), so the integrands of Section 2 before taking $`[\cdot]_+`$, and the upper bounds of $`g+\xi-\theta f`$, are convex functions of $`\eta`$. It suffices to check them at the two ends of the range $`\eta\in[s_0/t,\min(1/X,s_1/t)]`$. The program requires the integrand to be $`\le0`$ on every outer cell. Otherwise the line is not used. So the outer zone contributes nothing to the integrals. It also requires $`G_m\lt 0`$ on every outer cell.

*Sign of $`f`$ in the outer zone.* The program checks $`f\gt 0`$ at both ends of the range of $`\eta`$ on every outer cell **[C]**. As $`f/(stx)`$ is affine in $`\eta`$, $`f\gt 0`$ holds on the whole outer zone. So in Lemma 6 only the case $`f\gt 0`$ occurs there, and the condition $`g+\chi\rho-\vartheta f\lt 0`$ is convex in $`\eta`$ and may be tested at the two ends.

*Width of the outer cells.* Let $`h`$ be the half width of a cell in $`t`$, $`t_c`$ its centre and $`t_u`$ its right end. For $`A=\frac{\nu^2}2\operatorname{sinc}^2\frac{\nu t}2`$ we have $`|\partial_tA|=\frac{\nu^3}2|\operatorname{sinc}\operatorname{sinc}'|\le\frac{\nu^3}2\min(\frac{\nu t_u}6,\frac12)`$. Also $`0\le A\le\frac{\nu^2}2`$, so the deviation from $`A(t_c)`$ is also at most $`\max(A(t_c),\frac{\nu^2}2-A(t_c))`$. For $`C=2(1-\operatorname{sinc}\nu t)/t`$ and $`Y=\nu t`$ we have $`|\partial_tC|=2t^{-2}|Y\operatorname{sinc}'Y+1-\operatorname{sinc}Y|`$. This is at most $`\frac23\nu^2\le\nu^2`$ by the bound shown above for $`\partial_sC_\nu`$, and at most $`(\nu+2.44/t)/t`$ from $`|\operatorname{sinc}'|\le\frac12`$ and $`1-\operatorname{sinc}\le1.22`$. The program takes the smaller bound at the left end of the cell. $`\mathcal E_c,\mathcal E_s`$ are evaluated on the whole cell. In a block, $`\operatorname{sinc}^2\frac{\nu t}2`$ deviates from its value at $`(\nu_b,t_c)`$ by at most $`\min(\frac{(\nu_b+d_b)t_u}6,\frac12)((\nu_b+d_b)h+t_ud_b)`$, and never by more than $`\max(q,1-q)`$, where $`q`$ is the central value. The other terms of $`\Phi_\nu/(stx)`$ divided by $`a_\nu=\sigma_\nu\nu^2/2`$ are at most $`\frac2{\nu^2}\cdot\frac{2(1-\operatorname{sinc}\nu t)}t\le\frac{4\cdot0.451}\nu\lt \frac{1.82}\nu`$ and $`\frac{2\eta\mathcal E}{\nu^2}\le\frac\eta{\nu^2}`$.

*Tail constants for $`n\gt N_2=10^5`$.* Put $`a=s_1+\lambda^2`$. Since $`\nu^2/(s+\nu^2)\le1`$, $`\sigma_\nu\nu^2\le g_\nu:=\frac{\nu a}{\nu^2-k^2}`$, and $`g_\nu`$ decreases in $`\nu`$, so $`\nu_n`$ may be replaced by the lower bound $`(n+1)\pi`$. In the inner zone $`A_\nu\le\frac{\nu^2x}2`$, $`C_\nu\le0.91\nu x`$ and $`\mathcal E\le\frac12`$ give $`|\Phi_\nu/(st)|\le T_ax+T_b`$ in $`\ell^2`$ norm with

```math
T_a^2=\sum_{n\gt N_2}g_\nu^2(\tfrac12+\tfrac{0.91}\nu)^2,\qquad T_b^2=\tfrac14\sum_{n\gt N_2}g_\nu^2\nu^{-4}.
```

In the outer zone the same bounds after division by $`x`$ give $`T_a+T_b\eta`$. For the derivative in $`x`$, $`|\partial_xA_\nu|\le0.521\nu^2`$, $`|\partial_xC_\nu|\le\nu`$, and $`|\partial_x\mathcal E|\le s\cdot\frac12\cdot(\frac2{0.4}+\frac1{0.7}+\frac1{10})\lt 5`$, because $`t\le0.3`$ in the inner zone. So $`T_c^2=\sum g_\nu^2(0.521+\frac1\nu+\frac5{\nu^2})^2`$. The first $`M=60000`$ terms are summed. Put $`V=(N_2+M+1)\pi`$. Beyond them $`g_\nu\le1.0001a/\nu`$, and the brackets are below $`0.5001`$ and $`0.5211`$. With $`\sum_{n\gt N_2+M}((n+1)\pi)^{-2}\le\frac1{\pi V}`$ and $`\sum_{n\gt N_2+M}((n+1)\pi)^{-6}\le\frac1{5\pi V^5}`$ the rest is at most $`\frac{(0.51a)^2}{\pi V}`$ for $`T_a^2`$, $`\frac14\cdot\frac{1.01a^2}{5\pi V^5}`$ for $`T_b^2`$ and $`\frac{(0.53a)^2}{\pi V}`$ for $`T_c^2`$. The program adds these values.

*Ends.* The marks of Lemma 7 are here marks of $`G_m/(st)`$ and of its derivative in $`x`$. This function has the same sign as $`G_m`$, but it does not vanish at the clamps. So the rule for a run at an end is not available. The program requires that the first and the last cell carry a sign mark, and then the rule is not needed.

*Blocks of high modes.* Here the tail in $`n`$ decays slowly, so it is not bounded by its norm at once. For $`N\lt n\le10^5`$ the modes of equal parity are grouped into blocks with $`\nu\in[\nu_b-d_b,\nu_b+d_b]`$. With $`a_\nu=\sigma_\nu\nu^2/2`$ and $`\alpha_b^2=\sum_{\nu\in b}a_\nu^2`$ the unit vector $`(a_\nu/\alpha_b)_{\nu\in b}`$ is used as one coordinate. In the block $`\Phi_\nu/(st)=a_\nu(-x\operatorname{sinc}^2(\nu sx/2)+\epsilon_\nu)`$ with $`|\epsilon_\nu|\le1.82x/\nu+\nu^{-2}`$. So the vector $`(\Phi_\nu/(st))_{\nu\in b}`$ differs from $`-\alpha_bx_c\operatorname{sinc}^2(\nu_bs_cx_c/2)`$ times the unit vector by a vector of norm at most $`\alpha_b`$ times the largest scalar deviation over the block, the cell and the $`s`$ box. This norm is added to the radii. The unit vector depends on $`s`$, which is harmless because the test is done for each $`s`$ separately. $`w`$ and $`z`$ have components along these coordinates. Modes with $`n\gt 10^5`$ are bounded by $`\sigma_\nu(\frac{\nu^2x}2+0.91\nu x+\frac12)`$ and summed as in 5.1. The derivative and the outer zone are treated in the same way.

**[C]** 118 boxes with common end points cover $`0\lt s\le1`$. In each the test succeeds and the count is exactly two. The first box is $`0\lt s\le0.001`$, which contains all $`\ell\ge31.63`$.

## 6. All lengths $`0\lt \ell\le\ell_*=0.002`$

Here one test at the level of the temperature serves all $`\ell`$ at once. Let $`\varphi^0_\nu=\sqrt{2B(\nu)}\hat r_\nu`$ and $`f^0=-\cos kt`$. By Lemma 2, $`J=|v^0(T)|^2`$ with $`v^0(T)=\int T\varphi^0`$, and balance is $`\int Tf^0=0`$. The analogue of $`g,\rho`$ is $`g=\varphi^0\cdot w-\tau f^0`$, $`\rho=|P(\varphi^0-f^0z)|`$. Fix $`a=0.1500007`$. Exponentially small terms are collected in $`\epsilon=4e^{-0.148/\ell_*}\lt 10^{-31}`$. For $`\ell\le\ell_*`$ they are at most $`\epsilon`$, and at most $`10^{-20}\ell^2`$.

**The comparison temperature.** Every relaxed mask has $`0\le T\le H_\ell1=1-e_c`$. Put $`U(b)=[0,a]\cup[b,1-a]`$ and

```math
\tilde T=(1-e_c)\mathbf 1_{U(b_1)},\qquad\int\tilde T\cos kt=0 .
```

*Existence and place of $`b_1`$.* $`\int_{U(1/2)}\cos kt=0`$, since the sines at $`a`$ and $`1-a`$ cancel. So the condition is $`\int_{1/2}^{b_1}(1-e_c)|\cos kt|\,dt=\int_{U(1/2)}e_c\cos kt\,dt`$. The right side is positive and at most $`\int_0^ae_c+\epsilon\le\ell(1+\epsilon)`$. For $`b_1=\frac12+1.01\ell`$ the left side exceeds $`1.01\ell\cos(1.01k\ell_*)(1-\epsilon)\gt 1.009\ell`$. So $`b_1\in(\frac12,\frac12+1.01\ell]`$.

$`\tilde T`$ plays the role of $`m_1`$ and $`T`$ the role of $`m`$ in Section 2. With $`d=T-\tilde T`$ we have $`|d|\le1`$, $`d\le0`$ on $`U(b_1)`$ (as $`T\le1-e_c`$), $`d\ge0`$ off $`U(b_1)`$, $`\int df^0=0`$. So Lemma 4 (i), (ii), (iv) hold word for word with $`L=\int g(\tilde T-T)=\int|d|gs`$.

**The competitor that a maximiser must beat.** Let $`m_2=\mathbf 1_{U(b_2)}`$ be balanced for $`\ell`$ and $`T_2=H_\ell m_2`$. We bound $`\Lambda\ge L(T_2)=\int g(\tilde T-T_2)`$.

*Profile of $`T_2`$.* Let $`P_e`$ be the bounded solution of $`P-\ell^2P''=\mathbf 1_{(-\infty,a]\cup[b_2,1-a]}`$ on $`\mathbb R`$. Then $`|P_e-\mathbf 1_{(-\infty,a]\cup[b_2,1-a]}|\le\frac12\sum_{x\in\{a,b_2,1-a\}}e^{-|t-x|/\ell}`$. $`T_2`$ is $`P_e`$ minus the homogeneous solution with the boundary values $`P_e(0)=1+O`$ and $`P_e(1)=O`$, where the errors are at most $`\frac32e^{-a/\ell}`$. The homogeneous solution with values $`1,0`$ is at most $`e^{-t/\ell}`$ and is $`\le e^{-a/\ell}`$ off $`[0,a]`$. Therefore $`|T_2-\mathbf 1_{U(b_2)}(1-e_c)|\le\frac12\sum_xe^{-|t-x|/\ell}+\epsilon`$.

*$`b_2`$ is close to $`b_1`$.* Subtract the balance conditions of $`T_2`$ and $`\tilde T`$. Up to $`\epsilon`$ terms, $`\int(\mathbf 1_{U(b_2)}-\mathbf 1_{U(b_1)})(1-e_c)\cos kt=-\int(P_e-\mathbf 1)\cos kt`$. Near a cut $`x`$ the function $`P_e-\mathbf 1`$ is $`\pm\frac12\operatorname{sgn}(t-x)e^{-|t-x|/\ell}`$, and $`\int\frac12\operatorname{sgn}(r)e^{-|r|/\ell}\cos(k(x+r))dr=-\sin(kx)\frac{k\ell^2}{1+k^2\ell^2}`$. So the right side is at most $`3k\ell^2+\epsilon`$ and $`|b_2-b_1|\le19\ell^2`$. (The existence of $`b_2`$ in this range follows from the same estimate and the intermediate value theorem.)

*The bound.* Let $`G_1=\sup|g'|`$, let $`b_r=1-r_b`$ be the stored reference cut and $`\Delta=\sup|b_1-b_r|`$. With $`|g(t)|\le|g(x)|+G_1|t-x|`$ and $`\int\frac12e^{-|r|/\ell}dr=\ell`$, $`\int\frac12|r|e^{-|r|/\ell}dr=\ell^2`$,

```math
\Lambda=3G_1\ell_*^2+\ell_*\bigl(|g(a)|+|g(b_r)|+|g(1-a)|+G_1(\Delta+19\ell_*^2)\bigr)+19\ell_*^2\bigl(|g(b_r)|+G_1(\Delta+19\ell_*^2)\bigr)+\epsilon\sup|g| .
```

Then (2) and the argument (S) of Section 2 apply, since a maximiser $`m`$ has $`J(m)\ge J(m_2)`$.

**Enclosures.** $`w`$ is the floating value of $`v^0(\mathbf 1_{U(b_r)})/c_0`$, $`c_0=|v^0(\mathbf 1_{U(b_r)})|`$, cut at $`n\le N=2000`$. The vector $`v^0(\tilde T)`$ differs from $`v^0(\mathbf 1_{U(b_r)})`$ in each coordinate by at most $`\sqrt{2B(\nu)}(1+4/\nu^2)^{1/2}(1.01\ell_*+\Delta)`$. The tail of $`\varphi^0`$ has norm at most $`1.0121/\sqrt{\pi V}`$, $`V=(N+1)\pi`$, and $`|\int_{U(b_r)}\hat r_\nu|\le4.1/\nu`$ (three cuts with amplitude at most $`(1+4/\nu^2)^{1/2}`$ and the value $`q_\nu\le2/\nu`$ at $`t=0`$). The program uses the larger constant $`6.1`$ here and $`6.2`$ below. **[C]** The test gives $`\delta_*\le0.0031`$, and $`\Lambda'\le0.0005`$.

**Closeness in $`L^1`$.** As in Lemma 4, $`\int|d|\le qL+\int[1-q\,g\,s]_+`$. **[C]** This gives $`\int|T-\tilde T|\le M\le0.037`$.

**The function $`H`$.** Let $`H=\varphi^0\cdot v^0(T)-\tau_m'f^0`$ with $`\tau_m'=(1+\ell^2k^2)\tau_m`$, so that $`G_m-\ell^2G_m''=H`$ and $`G_m(0)=G_m(1)=0`$ (in the unscaled form of (1)). As in Lemma 5, $`H=\gamma(g+\xi-\theta f^0)`$, $`|\xi|\le\chi\rho`$.

**Lemma 9.** Suppose $`H`$ has finitely many zeros. Then $`\{G_m=0\}`$ is a null set. Each component of $`\{G_m\gt 0\}`$ contains a point with $`H\gt 0`$. Between two components that are separated by more than one point there is a point with $`H\lt 0`$. If $`H\gt 0`$ on $`(0,x)`$, then no component $`(x_1,x_2)`$ with $`0\lt x_1\lt x`$ has $`G_m\le0`$ on $`(0,x_1)`$.

*Proof.* On a set of positive measure where $`G_m=0`$ we have $`G_m'=G_m''=0`$ a.e., hence $`H=0`$ a.e. on it, which is impossible. At a positive maximum of $`G_m`$ over a component $`G_m''\le0`$, so $`H\ge G_m\gt 0`$. Let $`[x,y]`$, $`x\lt y`$, separate two components, with $`G_m\le0`$ there. $`G_m`$ is not identically zero on $`[x,y]`$, so it has a negative minimum, where $`H\le G_m\lt 0`$. For the last statement, if $`G_m\le0`$ on $`(0,x_1)`$ then $`G_m`$ is not identically zero there and has a negative minimum in $`(0,x_1)`$, where $`H\lt 0`$. $`\square`$

So up to null sets the number of components is at most the number of positive groups in the sign sequence of $`H`$, and distinct components belong to distinct groups. The sign sequence of $`H`$ is found as in Lemma 7 from marks of $`H`$ and $`H'`$. $`H(0)`$ and $`H(1)`$ need not vanish, so a monotone run at an end is allowed to contain one sign change.

**The size of $`\theta`$.** Let $`C_0=8`$ and $`I=[\frac12+1.01\ell_*,\ \frac12+1.01\ell_*+4C_0\ell_*+0.012]`$. There $`s=1`$, $`f^0\gt 0`$. Suppose $`\theta\ge\vartheta`$ and $`\vartheta f^0-g-\chi\rho\ge h_1\gt 0`$ on $`I`$. Then $`H\le-\gamma h`$ on $`I`$ with $`h=\min_I(\theta f^0-g-\chi\rho)`$, and $`|H|\le\gamma(S+\theta)`$ on $`[0,1]`$ with $`S=\sup|g|+\chi\sup\rho`$. By the maximum principle $`|G_m|\le\gamma(S+\theta)`$. Comparison on $`I=[x_0,x_1]`$ with $`-h+(S+\theta+h)(e^{-(t-x_0)/\ell}+e^{-(x_1-t)/\ell})`$ gives $`G_m\lt 0`$ at distance at least $`C_0\ell_*`$ from the ends of $`I`$, if $`2e^{-C_0}((S+\theta)/h+1)\lt 1`$. To cover all $`\theta\ge\vartheta`$, let $`f_0=\min_If^0\gt 0`$. Then $`h\ge h_1+(\theta-\vartheta)f_0`$, and $`(S+\theta)/(h_1+(\theta-\vartheta)f_0)`$ is a monotone function of $`\theta`$ with the limits $`(S+\vartheta)/h_1`$ at $`\vartheta`$ and $`1/f_0`$ at infinity. So it is enough to check $`2e^{-C_0}(\max\{(S+\vartheta)/h_1,1/f_0\}+1)\lt 1`$, which the program does **[C]**. Then $`m=0`$ on this smaller interval, and $`T\le2e^{-C_0}`$ at distance at least $`2C_0\ell_*`$ from the ends of $`I`$. This would give a loss $`L\ge\int g(1-e_c-2e^{-C_0})-\int[gs]_-`$ over that part, which is larger than the bound $`\delta_*p_1|w|`$ of $`L`$ **[C]**. The integrand is bounded below by $`g(1-2e^{-C_0}-10^{-12})`$, which needs $`g\gt 0`$ there. The program checks this sign on every cell used, and $`g\lt 0`$ for the mirror interval **[C]**. This is a contradiction. So $`\theta\lt \vartheta`$. The mirror interval to the left of $`\frac12`$, where $`s=-1`$ and $`T`$ would be at least $`1-2e^{-C_0}`$, gives $`\theta\gt -\vartheta`$.

**The derivative of $`\xi`$.** $`\varphi^{0\prime}(t)`$ is not in $`\ell^2`$, so Lemma 5 is refined. Write $`\gamma\xi'=\sum_\nu(\varphi^{0\prime}_\nu-f^{0\prime}z_\nu-w_\nu(w\cdot\varphi^{0\prime})/|w|^2)(v_\perp)_\nu`$. The series converges absolutely, since $`\varphi^{0\prime}_\nu=O(1)`$ and $`v^0_\nu(T)=\sqrt{B(\nu)}\langle T,r_\nu\rangle`$. The first $`N_0=12`$ modes are bounded by the Cauchy inequality with $`|v_\perp|\le E_1+X`$. For the other modes put $`\eta=v^0(T)\cdot\hat w/(|w|c_0)`$. Then $`(v_\perp)_\nu=\sqrt{B(\nu)}\langle T-\eta\mathbf 1_{U(b_r)},r_\nu\rangle+\eta\,(v^0_\nu(\mathbf 1_{U(b_r)})-c_0w_\nu)`$. The second part is a rounding error for $`n\le N`$ and at most $`\eta\sqrt{2B(\nu)}\,4.1/\nu`$ for $`n\gt N`$. The first part contributes at most $`\|T-\eta\mathbf 1_{U(b_r)}\|_2\,K_b`$ with

```math
K_b^2=\sum_{n\gt N_0}B(\nu)\,2B(\nu)(\nu^2+4)=\sum_{n\gt N_0}\frac12\Bigl(\frac\nu{\nu^2-k^2}\Bigr)^4(\nu^2+4),
```

```math
\|T-\eta\mathbf 1_{U(b_r)}\|_2\le\sqrt M+\sqrt{\Delta+0.51\ell_*+\epsilon}+|1-\eta|\sqrt{0.52}.
```

Here $`\int|T-\tilde T|^2\le\int|d|\le M`$ and $`\int e_c^2\le0.51\ell`$. The terms with $`w_\nu`$ and $`z_\nu`$ for $`n\gt N_0`$ are bounded by the Cauchy inequality.

**[C]** With these bounds the sign sequence of $`H`$ starts with $`+`$ and has at most two positive groups. So there are at most two components for every $`\ell\in(0,0.002]`$.

**Exactly two, and contact with the clamp.** Suppose $`m=\mathbf 1_I`$ for one interval $`I`$, or $`m=0`$. For an interval $`S`$, $`\int_ST\le|I\cap S|+\int_{S^c}H_\ell\mathbf 1_S\le|I\cap S|+\ell`$. If $`I`$ misses $`S=(0,a)`$ or $`S=(b_1,1-a)`$, then $`\int_S|T-\tilde T|\ge|S|-1.1\ell-\ell\gt 0.14`$. If $`I`$ meets both, it contains $`(a,b_1)`$, and there $`\tilde T=0`$ and $`\int T\ge|b_1-a|-2\ell\gt 0.34`$. Both contradict $`M\le0.037`$. So there are exactly two components. They belong to the two positive groups of $`H`$. The first group is an interval $`(0,x)`$, and by the last statement of Lemma 9 the first component starts at $`t=0`$.

For $`\ell\ge0.002`$ the first mark in each box is $`+`$ or (only for $`\ell\le1`$) $`\uparrow`$ at $`t=0`$, so $`G_m\gt 0`$ next to $`t=0`$ and the first interval starts at the clamp. The behaviour at $`t=1`$ is read from the last marks. **[C]** This gives the Addition.

The three ranges $`(0,0.002]`$, $`[0.002,1]`$, $`[1,\infty)`$ cover all $`\ell\gt 0`$. This proves the theorem. $`\square`$

## 7. The computation

`verify.py` uses balls (centre, radius) of double precision numbers. Each operation adds $`2^{-53}`$ times the size of the result to the radius and enlarges the radius by the factor $`1+2^{-48}`$ for the rounding of the radius itself. Sums and matrix products of $`n`$ terms add $`(n+2)2^{-53}`$ times the sum of absolute values. This is a valid bound for every order of summation. Stored rounded coefficients, for example $`1/(2n+1)!`$, enter as balls too. The program uses no library function for $`\sin,\cos,\exp`$ in a bound. It has its own routines, and Lemma 10 gives their errors. What is trusted is the double precision arithmetic of IEEE 754 with rounding to nearest ($`+,-,\times,/`$, square root, rounding to an integer, scaling by a power of 2) as carried out by numpy.

The frequencies are enclosed by a sign change of $`\sin(\nu/2)-\frac\nu2\cos(\nu/2)`$ inside the interval that contains exactly one root. All cuts and box ends are exact binary numbers and the box ends are compared exactly.

**Lemma 10 (elementary functions).** Let $`\varepsilon=2^{-53}`$. The routine for $`\sin x,\cos x`$ has absolute error at most $`12\varepsilon`$ for $`|x|\le2^{20}`$. The routine for $`e^x`$ has relative error at most $`5\varepsilon`$ for $`|x|\le700`$. The program allows $`16\varepsilon`$ in each case.

*Proof.* *Reduction for sin and cos.* $`\pi/2=P_1+P_2+\eta`$, where $`P_1`$ has 33 significant bits, $`P_2\lt 6.1\cdot10^{-11}`$ and $`|\eta|\le\varepsilon P_2`$ (tested with 50 digits). Let $`K`$ be the integer nearest to the computed value of $`x\cdot2/\pi`$. Then $`|K|\lt 2^{20}`$, so $`KP_1`$ is exact. The exact remainder $`r_*=x-K\pi/2`$ satisfies $`|r_*|\le\pi/4+10^{-9}\lt 0.79`$. The computed $`r=(x-KP_1)-KP_2`$ has two subtractions with error at most $`0.8\varepsilon`$ each. The errors from $`KP_2`$ and $`K\eta`$ are below $`0.001\varepsilon`$. So $`|r-r_*|\le1.7\varepsilon`$, and this changes sine and cosine by at most $`1.7\varepsilon`$.

*Polynomials.* With $`z=r^2`$ the program evaluates $`r+r\sum_{j=1}^8s_jz^j`$ and $`1+\sum_{j=1}^8c_jz^j`$ by Horner's rule, $`s_j=(-1)^j/(2j+1)!`$, $`c_j=(-1)^j/(2j)!`$. In the final sum the term with index $`j`$ carries at most $`3j+3\le27`$ relative rounding errors: one from the coefficient, one from each of the $`j`$ squares $`z`$, at most $`2j+1`$ from Horner's rule, and one from the factor $`r`$ of the sine. As $`\sum|c_j|z^j\le\cosh0.79-1\lt 0.33`$ and $`\sum|s_j|z^j\le\sinh(0.79)/0.79-1\lt 0.112`$, these errors are at most $`8.92\varepsilon`$ for the cosine and $`2.4\varepsilon`$ for the sine, up to a factor $`1+10^{-14}`$. The last addition adds at most $`\varepsilon`$. The omitted terms are at most $`0.79^{18}/18!\lt 0.03\varepsilon`$. The sum is below $`8.92\varepsilon+\varepsilon+0.03\varepsilon+1.7\varepsilon\lt 12\varepsilon`$. The choice of $`\pm\sin r,\pm\cos r`$ from $`K`$ modulo 4 is exact.

*Exponential.* $`\log2=L_1+L_2+\eta'`$ with $`L_1`$ of 32 significant bits, $`L_2\lt 2\cdot10^{-10}`$, $`|\eta'|\le\varepsilon L_2`$. The integer $`K`$ nearest to the computed $`x/L_1`$ has $`|K|\le1011`$, so $`KL_1`$ is exact, and $`r=(x-KL_1)-KL_2`$ has an error below $`0.8\varepsilon`$ with $`|r|\lt 0.3467`$. In Horner's rule for $`\sum_{j=0}^{13}r^j/j!`$ the term with index $`j\ge1`$ carries at most $`2j+2`$ relative errors and the term $`j=0`$ one. As $`\sum_{j\ge1}(2j+2)|r|^j/j!+1=2|r|e^{|r|}+2(e^{|r|}-1)+1\lt 2.81`$ and $`e^r\gt 0.707`$, the relative error is at most $`3.98\varepsilon`$. The omitted terms add at most $`0.06\varepsilon`$ and the reduction $`0.8\varepsilon`$. The sum is below $`5\varepsilon`$. The scaling by $`2^K`$ is exact, because the result is a normal number. $`\square`$

For $`x\lt -700`$ the program returns the value at $`-700`$. The true value and the returned one are both below $`e^{-699}\lt 10^{-303}`$, and the radius contains the constant $`10^{-290}`$. For an argument ball of radius $`r\le1`$ it uses $`e^r-1\le r+\frac12r^2+0.2184r^3`$, since $`\sum_{j\ge3}1/j!=e-\frac52\lt 0.2183`$. Larger radii are refused. In a direct test the largest errors seen are $`1.4\varepsilon`$ for sine and cosine and $`1.3\varepsilon`$ for the exponential.

Two further programs in `src/` test the result with other formulas. `audit.py` compares $`g,\rho,g',\rho_1`$ and $`v(m_1)`$ with 40-digit evaluations of the defining formulas at random points of random boxes, and $`J`$ with a finite difference solution of the two boundary value problems. `audit_masks.py` tests the inequalities of Section 2 on random balanced masks with one to five intervals in all three ranges. They are tests and not part of the proof. `make_cover.py` is the floating point search that produced `cover.json`. `crosscheck.py` optimises the cuts in floating point and compares with three published numbers. At $`\ell=1`$ it finds $`A_c=482111`$, and issue 15857 gives the bracket $`(481000,483000)`$ for the minimum. At $`\ell=10^4`$ it finds $`\ell^{-8}A_c=326566.0`$ and the width ratio $`0.52352`$. The proposers' note thermal.md gives the brackets $`(326565,326567)`$ and $`(0.5235,0.5236)`$ for the limits. The reference cuts in `cover.json` are not optimal. Their width ratio in the first large box is about $`0.5231`$, and the proof does not need optimal cuts.
