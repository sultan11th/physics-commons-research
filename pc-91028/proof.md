# A cubic tip patch above the threshold is stable at every drag strength

## 0. Statement

For a load $`\chi\in[0,1]`$, drag $`\gamma\gt 0`$ and a patch $`I=[1-s-h,1-s+h]`$ consider

```math
y_{tt}+y_{xxxx}+\chi y_{xx}+\frac{\gamma}{2h}1_I(x)y_t=0,\quad y=y_x=0\ (x=0),\quad y_{xx}=y_{xxx}=0\ (x=1).
```

The question of the problem is the case $`\chi=1`$. A mode is $`e^{zt}u(x)`$ with $`0\ne u\in H^4(0,1)`$. Put

```math
B(t)=\cos t-\sin t+e^{-t},\qquad \Phi(t)=\frac{\sqrt3\,e^{-t}}{2|\sin t|\,t^3},
```

let $`\tau`$ be the smallest positive zero of $`B`$ and $`\lambda_*=\Phi(\tau)=0.31778437740\ldots`$

**Theorem 1.** For every $`\lambda\gt \lambda_*`$ there is $`\varepsilon_0(\lambda)\gt 0`$ such that for all $`0\lt \varepsilon\lt \varepsilon_0`$, all $`s\in[\varepsilon/2,\varepsilon]`$, $`h=\lambda\varepsilon^3`$, all $`\gamma\gt 0`$ and all loads $`\chi\in[0,1]`$ every mode has $`\mathrm{Re}\,z\lt 0`$.

With $`\chi=1`$ this is the positive answer to the problem. No upper bound on $`\gamma`$ is used.

**Theorem 2 (no crossing).** Under the same quantifiers there is no mode with $`z=i\omega`$, $`\omega`$ real.

**Theorem 3 (what a high-frequency crossing must satisfy).** Fix $`\lambda\gt 0`$. Let $`\varepsilon_n\to0`$, and let $`s_n\in[\varepsilon_n/2,\varepsilon_n]`$, $`h_n=\lambda\varepsilon_n^3`$, $`\gamma_n\gt 0`$, $`\chi_n\in[0,1]`$ have modes $`z_n=ik_n^2`$ with $`k_n\to\infty`$. Then $`\gamma_n/k_n`$ is bounded, and along a subsequence $`k_ns_n\to L_0`$ with $`B(L_0)=0`$, $`\gamma_n/k_n\to G`$, $`\chi_n\to\chi_0`$ and

```math
\lambda\sqrt{1+g(L_0)^2G^2}\le\chi_0\Phi(L_0)\le\chi_0\lambda_*,\qquad g(t)=\tfrac12e^{-t}(\sinh t+\sin t).
```

So strength only helps: the width that a crossing can tolerate decreases with $`G`$.

Sections 1 to 3 are preparation. Theorem 2 and Theorem 3 are proved in Sections 4 to 6, and Theorem 1 in Section 7.

Conventions. $`C,c\gt 0`$ are constants that do not depend on the index $`n`$ of the sequences below. They may change from line to line. $`o(1)`$ refers to $`n\to\infty`$. A bar is complex conjugation.

## 1. Lemmas at fixed frequency

Let $`\omega\ge0`$, $`\chi\in[0,1]`$. For $`\omega\gt 0`$ let $`a,b\gt 0`$ be defined by $`b^2-a^2=\chi`$, $`ab=\omega`$. The solutions of $`u''''+\chi u''-\omega^2u=0`$ are spanned by $`\cosh ax,\sinh ax,\cos bx,\sin bx`$. The clamped ones ($`u(0)=u'(0)=0`$) are spanned by

```math
f_1=\cosh ax-\cos bx,\qquad f_2=b\sinh ax-a\sin bx .
```

**Energy.** $`H=u'''u'-\tfrac12u''^2+\tfrac{\chi}{2}u'^2-\tfrac{\omega^2}2u^2`$ is constant for real solutions, because $`H'=u'(u''''+\chi u''-\omega^2u)`$.

**Lemma 1 (static case).** For $`\omega=0`$ the following real clamped solutions vanish identically: (a) those with $`u''(1)=u'''(1)=0`$, (b) those with $`u(1)=u''(1)=0`$. Moreover some clamped solution has $`u''(1)\ne0`$.

*Proof.* (a) $`w=u''`$ solves $`w''+\chi w=0`$ with $`w(1)=w'(1)=0`$, so $`w=0`$ and then $`u=0`$. (b) Put $`y=1-x`$. For $`\chi\gt 0`$ and $`b=\sqrt\chi\le1`$ we have $`u=c_1y+c_2\sin by`$. The clamp gives $`c_1+c_2\sin b=0`$ and $`c_1+c_2b\cos b=0`$. A nonzero solution needs $`\tan b=b`$, which is false on $`(0,1]`$ since $`\tan b\gt b`$ there. For $`\chi=0`$, $`u=c_1y+c_2y^3`$ with $`c_1+c_2=0=c_1+3c_2`$, so $`u=0`$. For the last claim take $`1-\cos bx`$ (second derivative $`b^2\cos b\neq0`$ at $`1`$), or $`x^2`$ if $`\chi=0`$. ∎

**Lemma 2.** Let $`\omega\gt 0`$. The numbers $`f_1''(1)`$ and $`f_2''(1)`$ are not both zero.

*Proof.* $`f_1''(1)=a^2\cosh a+b^2\cos b`$ and $`f_2''(1)=ab(a\sinh a+b\sin b)`$. If both vanish then $`\cos b\lt 0`$ and $`\sin b\lt 0`$, so $`b\gt \pi`$ and $`a^2=b^2-\chi\gt \pi^2-1`$, $`a\gt 2.97`$. Then $`\sinh a\gt 9`$ and $`a\sinh a\gt 9a\gt 1+a\ge b\ge -b\sin b`$ (we used $`b\le a+1`$, true since $`(a+1)^2\geq a^2+\chi`$). This contradicts $`a\sinh a=-b\sin b`$. ∎

**Lemma 3 (tip values).** Let $`\omega\gt 0`$ and let $`u\neq0`$ be a real clamped solution.
(a) If $`u''(1)=u'''(1)=0`$ then $`u(1)\ne0`$.
(b) If $`u''(1)+\chi u(1)=0`$ and $`u'''(1)+\chi u'(1)=0`$ then $`u(1)\neq0`$.

*Proof.* (a) Suppose $`u(1)=0`$. Then $`H=\chi u'(1)^2/2\ge0`$ at $`x=1`$ and $`H=-u''(0)^2/2\le0`$ at $`x=0`$. So $`u''(0)=0`$ and $`u`$ is a multiple of $`f_2`$. But $`f_2'=ab(\cosh ax-\cos bx)\gt 0`$ for $`x\gt 0`$, so $`f_2(1)\gt 0`$. Contradiction.
(b) Suppose $`u(1)=0`$. Then $`u''(1)=0`$, so with $`y=1-x`$ we have $`u=c_1\sinh ay+c_2\sin by`$. The other condition reads $`a(a^2+\chi)c_1-b(b^2-\chi)c_2=0`$, that is $`ab^2c_1=ba^2c_2`$, so up to a factor $`c_1=a`$, $`c_2=b`$. The clamp gives $`a\sinh a+b\sin b=0`$ and $`a^2\cosh a+b^2\cos b=0`$. This was excluded in the proof of Lemma 2. ∎

**Lemma 4 (pinned end).** Let $`\omega\ge0`$ and let $`u\ne0`$ be a real clamped solution with $`u(1)=u''(1)=0`$. Then $`u'(1)\neq0`$ and $`|u'''(1)|\gt 7|u'(1)|`$.

*Proof.* By Lemma 1, $`\omega\gt 0`$. With $`y=1-x`$, $`u=c_1\sinh ay+c_2\sin by`$. The condition $`u(0)=0`$ gives $`(c_1,c_2)`$ proportional to $`(\sin b,-\sinh a)`$, and with $`u'(0)=0`$ it gives $`a\coth a\,\sin b=b\cos b`$. Here $`\sin b\ne0`$ (otherwise $`\cos b=0`$ too), so $`b\cot b=a\coth a\gt 1`$. On $`(0,\pi)`$ we have $`b\cot b\lt 1`$, so $`b\gt \pi`$ and $`a\gt 2.97`$, $`\sinh a\gt 9`$. In the variable $`y`$ the slope and third derivative at $`y=0`$ are $`a\sin b-b\sinh a`$ and $`a^3\sin b+b^3\sinh a`$. The slope is not zero since $`b\sinh a\gt a`$. Since $`a\le b`$,

```math
\frac{|a^3\sin b+b^3\sinh a|}{|a\sin b-b\sinh a|}\ge\frac{b^3(\sinh a-1)}{b(\sinh a+1)}\ge\pi^2\cdot\frac{8}{10}\gt 7 .\ ∎
```

**Lemma 5 (nodes).** $`\tau\in(1,1.1)`$, and every zero $`t`$ of $`B`$ satisfies $`\Phi(t)\le\Phi(\tau)=\lambda_*`$. Also $`\sin t\ne0`$ and $`B'(t)=-2\sin t`$ there.

*Proof.* On $`[0,1.1]`$, $`B'=-(\sin t+\cos t)-e^{-t}\lt 0`$, $`B(1)\gt 0\gt B(1.1)`$. The checker shows with rational arithmetic that $`B\lt 0`$ on $`[1.1,3.6]`$. At a zero, $`\sin t-\cos t=e^{-t}`$, which gives $`B'(t)=-2\sin t`$. For a zero $`t\ge3.6`$, $`(\sin t+\cos t)^2=2-e^{-2t}\ge2-1/400`$ and $`|\sin t-\cos t|\le1/20`$, so $`|\sin t|\ge0.68`$ and $`\Phi(t)\le\sqrt3e^{-3.6}/(2\cdot0.68\cdot3.6^3)\lt 0.001\lt \Phi(\tau)`$. And $`\sin\tau\gt 0`$. ∎

## 2. Setting for the crossing argument

Suppose modes $`z=i\omega`$ exist for a sequence of parameters with $`\varepsilon_n\to0`$. By complex conjugation and Lemma 1(a) (which excludes $`z=0`$, where the drag term vanishes) we take $`\omega=k^2\gt 0`$. The index $`n`$ is suppressed. Put $`\nu=\omega\gamma/(2h)\gt 0`$. Then

```math
u''''+\chi u''-\omega^2u+i\nu1_Iu=0 .
```

$`u`$ does not vanish identically on $`I`$. Otherwise $`u`$ solves the undamped equation on $`(0,1)`$ and vanishes on an interval, so $`u=0`$.

After passing to a subsequence, either (A) $`k`$ is bounded, or (B) $`k\to\infty`$. Set $`\kappa=1`$ in case A, $`\kappa=k`$ in case B, and

```math
\xi=\kappa(1-x),\quad U(\xi)=u(x),\quad \mu=\chi\kappa^{-2},\quad w=\omega^2\kappa^{-4},\quad \Gamma=\nu\kappa^{-4},\quad L=\kappa s,\quad \ell=\kappa h .
```

The equation is $`U''''+\mu U''-wU+i\Gamma1_JU=0`$ on $`(0,\kappa)`$, $`J=[L-\ell,L+\ell]`$, with $`U''=U'''=0`$ at $`\xi=0`$ and $`U=U'=0`$ at $`\xi=\kappa`$. In case B, $`w=1`$. In case A, $`w`$ is bounded. "Undamped" means $`\Gamma=0`$. We use throughout

```math
\ell/L=h/s\le2\lambda\varepsilon^2\to0,\qquad k^3h=\lambda(k\varepsilon)^3\ge\lambda (ks)^3. \tag{1}
```

**Flux identity.** Multiply by $`\bar U`$, integrate over $`(0,\kappa)`$ and take imaginary parts. The boundary conditions leave

```math
\Gamma\int_J|U|^2d\xi=\mu\,\mathrm{Im}\big(U'(0)\overline{U(0)}\big). \tag{2}
```

If $`\chi=0`$ the right side is zero and $`u=0`$ on $`I`$, which is impossible. So $`\chi\gt 0`$.

**Pairing.** For functions $`U,v`$ put $`\Omega(U,v)=U'''v-U''v'+\mu U'v-(v'''U-v''U'+\mu v'U)`$. If $`v`$ is undamped then $`\Omega(U,v)'=-i\Gamma1_JUv`$. It is constant when both are undamped.

**Two extensions.** Let $`U_t`$ be the undamped solution on the line that equals $`U`$ on the tip part $`[0,L-\ell]`$, and $`U_\ell`$ the one that equals $`U`$ on $`[L+\ell,\kappa]`$. Put $`K=U_\ell-U_t`$. For every undamped $`v`$

```math
\Omega(K,v)=-i\Gamma\int_JUv\,d\xi. \tag{3}
```

Let $`T`$ be the real two-dimensional space of real undamped solutions with $`U''=U'''=0`$ at $`0`$, and $`\Lambda`$ the one with $`U=U'=0`$ at $`\kappa`$. Then $`U_t\in T\otimes\mathbb C`$ and $`U_\ell\in\Lambda\otimes\mathbb C`$. On $`\Lambda`$ the form $`\Omega`$ vanishes. Hence for $`v\in\Lambda`$

```math
\Omega(U_t,v)=i\Gamma\int_JUv\,d\xi. \tag{4}
```

$`T`$ has the basis $`\varphi_1,\varphi_2`$ with data $`(1,0,0,0)`$ and $`(0,1,0,0)`$ for $`(U,U',U'',U''')`$ at $`0`$.

The *data* of an undamped solution at a point is the vector of its value and first three derivatives. Limits of solutions and of the planes $`T,\Lambda`$ are taken in the space $`\mathbb R^4`$ of data.

**Limits in case B.** The exponents satisfy $`b^2-a^2=\mu\to0`$, $`ab=1`$, so $`a,b\to1`$. Let $`\xi_0`$ be a reference point ($`L`$ or $`L-\ell`$) and $`\eta=\xi-\xi_0`$. Since $`\kappa-\xi_0\ge k(1-\varepsilon)\to\infty`$, a subsequence of $`\Lambda`$ converges to

```math
\Lambda_0=\mathrm{span}\{e^{-\eta},\ \cos(\eta+\phi)\}. \tag{5}
```

Indeed with $`X=\kappa-\xi`$ the solutions $`2e^{-a(\kappa-\xi_0)}(\cosh aX-\cos bX)`$ and $`(\cosh aX-\cos bX)-(\sinh aX-\frac ab\sin bX)=e^{-aX}-\cos bX+\frac ab\sin bX`$ belong to $`\Lambda`$. The first tends to $`e^{-\eta}`$, and the second to $`\sin X-\cos X`$, with the phase converging along a subsequence.

(B0) If $`L\to L_0\in[0,\infty)`$, then $`T\to T_0=\mathrm{span}\{\frac{\cosh\xi+\cos\xi}2,\frac{\sinh\xi+\sin\xi}2\}`$. We use the basis $`\psi_1=\varphi_1-\varphi_2\to\frac12B(\xi)`$ and $`\psi_2=\varphi_2`$, and write $`U_t=c_1\psi_1+c_2\psi_2`$. Then $`\mathrm{Im}(U'(0)\overline{U(0)})=\mathrm{Im}(c_2\bar c_1)`$.

(B1) If $`L\to\infty`$, a solution in $`T`$ has the form $`A\cosh a\xi+D\sinh a\xi+\frac{a^2}{b^2}A\cos b\xi+\frac{a^3}{b^3}D\sin b\xi`$, by $`U''(0)=U'''(0)=0`$. Take $`\psi_1`$ with $`A=-D=1`$ and $`\psi_2`$ with $`A=D=e^{-a\xi_0}`$. Then along a subsequence

```math
\psi_1\to\sqrt2\cos(\eta+\theta),\qquad\psi_2\to e^{\eta},
```

locally with all derivatives. For $`U_t=c_1\psi_1+c_2\psi_2`$ we have $`U(0)=(1+\frac{a^2}{b^2})A`$, $`U'(0)=a(1+\frac{a^2}{b^2})D`$ with $`A=c_1+c_2e^{-a\xi_0}`$, $`D=-c_1+c_2e^{-a\xi_0}`$, so

```math
\mathrm{Im}(U'(0)\overline{U(0)})=2a(1+\tfrac{a^2}{b^2})^2e^{-a\xi_0}\,\mathrm{Im}(c_2\bar c_1).
```

In both cases (2) reads

```math
\Gamma\int_J|U|^2=\mu\sigma\,\mathrm{Im}(c_2\bar c_1),\qquad \sigma=1\ \text{(B0)},\quad 0\lt \sigma\le Ce^{-a\xi_0}\ \text{(B1)}, \tag{6}
```

and in both cases $`\Lambda_0\cap T_0`$ contains only multiples of the limit of $`\psi_1`$, because $`e^{\eta},e^{-\eta},\cos\eta,\sin\eta`$ are independent and only $`\psi_2`$ has a growing part in the limit. (In B0, $`\psi_2\to\frac12(\sinh\xi+\sin\xi)`$ contains $`\frac14e^\xi`$ and $`\frac12B`$ contains no $`e^{\xi}`$.) In particular the limit of $`\psi_2`$ is not in $`\Lambda_0`$.

**Lemma 6 (two coordinates on $`T_0`$).** Let $`(P,Q,R)`$ be the first three data at the reference point. In case B at least one of the coordinate pairs $`(P,Q)`$, $`(P,R)`$ is nondegenerate on $`T_0`$. In case A the pair $`(P,Q)`$ is.

*Proof.* Case A: $`L\to0`$ and $`T`$ tends to $`\{(P,Q,0,0)\}`$. Case B0: direct computation gives for $`\varphi_1,\varphi_2\to\frac{\cosh+\cos}2,\frac{\sinh+\sin}2`$

```math
\varphi_1\varphi_2'-\varphi_1'\varphi_2=\tfrac12(1+\cos\xi\cosh\xi),\qquad \varphi_1\varphi_2''-\varphi_1''\varphi_2=\tfrac12(\cos\xi\sinh\xi-\sin\xi\cosh\xi).
```

If the first vanishes at $`L_0`$ then $`L_0\gt 0`$, $`\cos L_0=-1/\cosh L_0`$ and $`\sin L_0=\pm\tanh L_0`$, so the second is $`\frac12(-\tanh L_0\mp\sinh L_0)\ne0`$. Case B1: on $`\sqrt2\cos(\eta+\theta),e^\eta`$ the two determinants at $`\eta=0`$ are $`\sqrt2(\cos\theta+\sin\theta)`$ and $`2\sqrt2\cos\theta`$. They do not vanish together. ∎

Since $`\mathrm{Im}(c_2\bar c_1)`$ changes only by the determinant under a real linear change of coordinates, Lemma 6 gives, with $`(P,Q,R)`$ the data of $`U_t`$ at the reference point,

```math
|\mathrm{Im}(c_2\bar c_1)|\le C|P||Q|\quad\text{or}\quad|\mathrm{Im}(c_2\bar c_1)|\le C|P||R|. \tag{7}
```

In case A we write $`c_1=U(0)=:\alpha`$ and $`c_2=U'(0)=:\beta`$, $`\sigma=1`$, and the first alternative holds.

## 3. The three drag regimes

Pass to a subsequence such that $`\Gamma,\ell,\Gamma\ell^4`$ converge in $`[0,\infty]`$. Exactly these cases can occur.

* (S) $`\Gamma\to\infty`$ and $`\Gamma\ell^4\ge c_0\gt 0`$.
* (T) $`\ell\to0`$ and $`\Gamma\ell^4\to0`$.
* (W) $`\ell\ge c_0\gt 0`$ and $`\Gamma`$ bounded. By (1) then $`L\to\infty`$, so this is a subcase of B1.

(If $`\Gamma\to\infty`$ and $`\Gamma\ell^4\to0`$ then $`\ell\to0`$. If $`\Gamma`$ is bounded and $`\ell\to0`$ then $`\Gamma\ell^4\to0`$.) No assumption on the size of $`\gamma`$ is made.

### 3.1 Case S is impossible

Put $`\delta=\Gamma^{-1/4}\to0`$, so $`\delta\le C\ell`$. Take the reference point $`\xi_0=L-\ell`$ and let $`(P,Q,R,V)`$ be the data of $`U`$ there. They are also the data of $`U_t`$. Put $`W(\zeta)=U(\xi_0+\delta\zeta)`$ for $`0\le\zeta\le\zeta_1:=2c_0^{1/4}`$. This range lies in $`J`$. Then $`W''''+\mu\delta^2W''-w\delta^4W+iW=0`$. The integral $`\int_0^{\zeta_1}|W|^2`$ is a quadratic form in the data of $`W`$ at $`0`$. It depends continuously on the coefficients, and it is positive definite for the limit equation $`W''''+iW=0`$. So it is at least $`c`$ times the squared norm of the data, and

```math
\Gamma\int_J|U|^2\ge c\,(\delta^{-3}|P|^2+\delta^{-1}|Q|^2+\delta|R|^2+\delta^3|V|^2). \tag{8}
```

The left side is positive. By (6) and (7) it is at most $`C\mu|P||Q|`$ or at most $`C\mu|P||R|`$. In the first case (8) and $`x^2+y^2\ge2xy`$ give $`2c\,\delta^{-2}|P||Q|\le C\mu|P||Q|`$ with $`|P||Q|\gt 0`$, so $`\delta^{-2}\le C\mu\leq C`$. In the second case, which occurs only in case B, $`2c\,\delta^{-1}|P||R|\le C\mu|P||R|`$ and $`\delta^{-1}\le C\mu`$. Both contradict $`\delta\to0`$. ∎

### 3.2 Case W is impossible

Take $`\xi_0=L-\ell`$, which tends to $`\infty`$, and normalize $`|c_1|^2+|c_2|^2=1`$. The data of $`U`$ at $`\xi_0`$ then lie between two positive constants. On $`[\xi_0,\xi_0+c_0]\subset J`$ the equation has coefficients in a compact set, so $`\int_J|U|^2\ge c_1'\gt 0`$ by the same compactness argument. By (6), $`\Gamma\le C\mu e^{-a\xi_0}`$. So $`\Gamma\to0`$.

The first order system for the data has a matrix of norm at most $`3`$ for large $`n`$. So $`U`$ and the undamped solutions $`v`$ with unit data at $`\xi_0`$ are bounded by $`Ce^{3(\xi-\xi_0)}`$ on $`J`$. By (3), tested with four such $`v`$, the data of $`K`$ at $`\xi_0`$ satisfy $`|K|\le C\Gamma e^{13\ell}\le C\mu e^{13\ell-a\xi_0}\to0`$, because $`\ell/\xi_0\to0`$ and $`a\to1`$.

So $`U_t`$ and $`U_\ell`$ have a common nonzero limit in $`(\Lambda_0\cap T_0)\otimes\mathbb C`$. Hence $`c_2\to0`$ and $`|c_1|\to1`$. Multiply $`U`$ by a unit number so that $`c_1\gt 0`$. Then $`\mathrm{Im}\,U_\ell=(\mathrm{Im}\,c_2)\psi_2+\mathrm{Im}\,K`$ belongs to $`\Lambda`$. The distance of $`\psi_2`$ to $`\Lambda`$ is bounded below, so $`|\mathrm{Im}\,c_2|\le C|K|\le C\Gamma e^{13\ell}`$. By (6)

```math
c_1'\Gamma\le\mu\sigma c_1|\mathrm{Im}\,c_2|\le C\mu\Gamma e^{13\ell-a\xi_0},
```

so $`c_1'\le o(1)`$. Contradiction. ∎

### 3.3 Estimates in case T

Take $`\xi_0=L`$ and normalize $`|c_1|^2+|c_2|^2=1`$. Then the data $`(P,Q,R,V)`$ of $`U_t`$ at $`L`$ lie between two positive constants in norm. Let $`\langle\cdot\rangle`$ be the mean over $`J`$, $`N=\langle|U|^2\rangle^{1/2}\gt 0`$ and $`m=\langle U\rangle`$. Variation of constants from $`L-\ell`$ with a kernel bounded by $`C|\xi-\xi'|^3`$ gives

```math
\sup_J|U-U_t|\le C\Gamma\ell^3\int_J|U|\le C\Gamma\ell^4N=o(N). \tag{9}
```

On $`J`$, $`U_t=P+Q\eta+R\eta^2/2+V\eta^3/6+O(\ell^4)`$. The scaled $`L^2`$ norm of a cubic polynomial controls its coefficients, so $`\langle|U_t|^2\rangle^{1/2}\ge c(|P|+\ell|Q|+\ell^2|R|+\ell^3|V|)-C\ell^4`$. The data have norm at least $`c`$, so the last term is absorbed. With (9)

```math
N\ge c(|P|+\ell|Q|+\ell^2|R|+\ell^3|V|). \tag{10}
```

From (3), tested with the undamped $`v`$ of unit data at $`L`$,

```math
|K|\le C\Gamma\ell N. \tag{11}
```

## 4. Case T with $`k\to\infty`$

Since the functional $`P`$ does not vanish on $`T_0`$ (Lemma 6), it can be completed to coordinates $`(P,Z)`$ with $`|Z|\le C`$, and $`|\mathrm{Im}(c_2\bar c_1)|\le C|P||Z|\le CN`$ by (10). By (6), $`2\Gamma\ell N^2\le C\mu\sigma N`$, so

```math
\Gamma\ell N\le C\mu\sigma\to0. \tag{12}
```

By (11), $`K\to0`$. As in 3.2, $`U_t`$ and $`U_\ell`$ have a common nonzero limit in $`(\Lambda_0\cap T_0)\otimes\mathbb C`$, so $`c_2\to0`$, and we may take $`c_1\gt 0`$, $`c_1\to1`$. Again $`\mathrm{Im}\,U_\ell=(\mathrm{Im}\,c_2)\psi_2+\mathrm{Im}\,K\in\Lambda`$ and $`\psi_2`$ stays away from $`\Lambda`$. So $`|\mathrm{Im}\,c_2|\le C|K|\le C\Gamma\ell N`$. Insert this into (6), $`2\Gamma\ell N^2=\mu\sigma c_1\mathrm{Im}\,c_2\le C\mu\sigma\Gamma\ell N`$. Therefore

```math
N\le C\mu\sigma. \tag{13}
```

**4.1 $`L\to\infty`$ is impossible.** The limit of $`U_t`$ is $`\sqrt2\cos(\eta+\theta)`$, so $`|P|+|Q|\ge c`$ and $`N\ge c\ell`$ by (10). By (1), $`\mu\le k^{-2}=\ell/(k^3h)\le\ell/(\lambda L^3)`$. So (13) gives $`c\ell\le C\ell L^{-3}`$. Contradiction.

**4.2 $`L\to L_0`$ with $`B(L_0)\ne0`$ is impossible.** The limit of $`U_t`$ is $`\frac12B`$, so $`|P|\ge c`$ and $`N\ge c`$. This contradicts (13), since $`\mu\to0`$. This includes $`L_0=0`$, as $`B(0)=2`$.

**4.3 $`L\to L_0\gt 0`$ with $`B(L_0)=0`$.** Now $`P\to0`$ and $`Q\to\frac12B'(L_0)=-\sin L_0\ne0`$. By (1), $`\mu\le\ell/(\lambda L^3)\le C\ell`$. With (10) and (13)

```math
c\ell\le N\le C\ell. \tag{14}
```

Put $`G_n=2\Gamma\ell=\gamma/k`$. By (5) there are real $`v\in\Lambda`$ whose data at $`L`$ tend to the data of $`e^{-\xi}`$. The imaginary part of (4) is

```math
\mathrm{Im}\,c_2\,\Omega(\psi_2,v)=\Gamma\,\mathrm{Re}\int_JUv=G_n\big(v(L)\,\mathrm{Re}\,m+O(\ell N)\big).
```

At $`\xi=0`$ the limit of $`\Omega(\psi_2,v)`$ is $`v''\varphi_2'=1`$. With $`|m|\le N\le C\ell`$ we get

```math
\mathrm{Im}\,c_2=G_n\big(e^{-L_0}\mathrm{Re}\,m+o(\ell)\big). \tag{15}
```

The flux identity (6) with $`\sigma=1`$ is $`G_nN^2=\mu c_1\mathrm{Im}\,c_2`$. Therefore

```math
N^2=\mu(1+o(1))\big(e^{-L_0}\mathrm{Re}\,m+o(\ell)\big). \tag{16}
```

By (14) and $`\mu\le C\ell`$ this forces $`\mathrm{Re}\,m\ge c\ell`$ for large $`n`$. By (9), $`m=c_1\langle\psi_1\rangle+c_2\langle\psi_2\rangle+O(G_n\ell^3N)`$, and $`\langle\psi_2\rangle\to q_0:=\frac12(\sinh L_0+\sin L_0)\gt 0`$. So

```math
\mathrm{Im}\,m=(q_0+o(1))\,\mathrm{Im}\,c_2+O(G_n\ell^4). \tag{17}
```

By (15) and $`\mathrm{Re}\,m\ge c\ell`$, $`\mathrm{Im}\,m\ge cG_n\ell`$. Since $`|m|\le C\ell`$, $`G_n`$ is bounded. Finally by (9) $`U-m=Q\eta+O(\ell^2)`$ on $`J`$, since $`G_n\ell^3N=O(\ell^4)`$. So

```math
N^2=|m|^2+\langle|U-m|^2\rangle=|m|^2+\tfrac13\sin^2L_0\,\ell^2+o(\ell^2). \tag{18}
```

Pass to a subsequence with $`G_n\to G`$, $`\mathrm{Re}\,m/\ell\to X\gt 0`$, $`\mu/\ell\to\rho`$, $`\chi\to\chi_0`$. By (15) and (17), $`\mathrm{Im}\,m/\ell\to gGX`$ with $`g=g(L_0)=e^{-L_0}q_0`$. Divide (16) and (18) by $`\ell^2`$.

```math
(1+g^2G^2)X^2-\rho e^{-L_0}X+\tfrac13\sin^2L_0=0 .
```

A real solution $`X`$ exists, so $`\rho^2e^{-2L_0}\ge\frac43(1+g^2G^2)\sin^2L_0`$. By (1), $`\mu/\ell=\chi/(k^3h)\le\chi/(\lambda L^3)`$, so $`\rho\le\chi_0/(\lambda L_0^3)`$. Hence

```math
\lambda\sqrt{1+g^2G^2}\le\chi_0\frac{\sqrt3\,e^{-L_0}}{2|\sin L_0|L_0^3}=\chi_0\Phi(L_0)\le\chi_0\lambda_* \tag{19}
```

by Lemma 5. This proves Theorem 3, because cases S and W and 4.1, 4.2 were excluded for every $`\lambda\gt 0`$. If $`\lambda\gt \lambda_*`$, (19) is a contradiction. So for $`\lambda\gt \lambda_*`$ no crossing sequence has $`k\to\infty`$. ∎

## 5. Case T with $`k`$ bounded

Now $`\kappa=1`$, $`\Gamma=\nu`$, $`\mu=\chi`$, $`\ell=h\to0`$, $`L=s\to0`$. Pass to limits $`\omega\to\omega_0\in[0,\infty)`$, $`\chi\to\chi_0\in[0,1]`$. The planes $`\Lambda`$ converge to the plane $`\Lambda_0`$ of clamped solutions at $`(\omega_0,\chi_0)`$, with data taken at the tip in the variable $`\xi=1-x`$. $`T`$ converges to $`\{(P,Q,0,0)\}`$. Normalize $`|\alpha|^2+|\beta|^2=1`$ and pass to limits $`\alpha\to p`$, $`\beta\to q`$. The data of $`U_t`$ tend to $`(p,q,0,0)\ne0`$.

By (6), (7) and (10), $`2\nu hN^2\le C|P||Q|\le CN^2/h`$ and $`2\nu hN^2\le C|P|\le CN`$. So

```math
\nu h^2\le C,\qquad \nu hN\le C. \tag{20}
```

In (3) use $`v_j`$ with data the $`j`$-th unit vector at $`L`$. For $`j\ge1`$, $`|v_j|\le Ch`$ on $`J`$, and $`v_0=1+O(h^4)`$. The numbers $`\Omega(K,v_j)`$ for $`j=1,2,3`$ are $`-K''-\mu K`$, $`K'`$, $`-K`$ at $`L`$, so $`K,K',K''=O(\nu h^2N)=O(h)`$. For $`j=0`$, $`K'''+\mu K'=-i\nu\int_JUv_0`$, so $`K'''=-2i\nu hm+o(1)`$, which is bounded. Pass to a limit $`J_0=\lim(-2i\nu hm)`$. The data of $`U_\ell`$ tend to

```math
(p,q,0,J_0)\in\Lambda_0\otimes\mathbb C .
```

By Lemma 1 and Lemma 2 the subspace of $`\Lambda_0`$ with vanishing second derivative at the tip is exactly one-dimensional, because $`\Lambda_0`$ has dimension two and the second derivative at the tip is a nonzero linear functional on it. It is spanned by a real vector $`e`$. So after multiplying $`U`$ by a unit number, $`p,q,J_0`$ are real. By (9) and $`L,h\to0`$, $`U\to p`$ uniformly on $`J`$, so $`m\to p`$.

**5.1 $`J_0\ne0`$ is impossible.** Here $`\nu h|m|\to|J_0|/2`$. If $`p\ne0`$ then $`\nu h`$ has a finite limit and $`-2i\nu hm`$ tends to an imaginary number. This contradicts that $`J_0`$ is real and not zero. So $`p=0`$ and $`|q|=1`$. From (20), $`|m|\ge c/(\nu h)\ge c'h`$. By (9), $`U-m=O(h)+o(N)`$ on $`J`$, so $`N\le|m|+Ch+o(N)`$ and $`N\le C|m|`$. Next, $`\langle U_t\rangle=\alpha\langle\varphi_1\rangle+\beta\langle\varphi_2\rangle`$ gives $`\mathrm{Im}(\beta\overline{\langle U_t\rangle})=\langle\varphi_1\rangle\mathrm{Im}(\beta\bar\alpha)`$ with $`\langle\varphi_1\rangle\to1`$, and $`|m-\langle U_t\rangle|=o(N)=o(|m|)`$ by (9). So $`|\mathrm{Im}(\beta\bar\alpha)|\le(1+o(1))|\beta||m|`$. The flux identity gives

```math
2\nu h|m|^2\le2\nu hN^2=\chi\,\mathrm{Im}(\beta\bar\alpha)\le(1+o(1))\chi|\beta||m| .
```

Divide by $`|m|`$ and take the limit. We get $`|J_0|\le\chi_0|q|\leq |q|`$. But $`(0,q,0,J_0)`$ is the tip data of a nonzero clamped solution with $`u(1)=u''(1)=0`$, so $`|J_0|\gt 7|q|`$ by Lemma 4. Contradiction.

**5.2 $`J_0=0`$ is impossible.** Now $`(p,q,0,0)\in\Lambda_0`$ is the tip data of a nonzero undamped mode. By Lemma 1(a), $`\omega_0\gt 0`$. By Lemma 3(a), $`p\ne0`$. Multiply $`U`$ by a unit number so that $`\alpha\gt 0`$, thus $`p\gt 0`$. (The numbers $`p,q`$ remain real, since the limits of $`\beta/\alpha`$ are real.) Since $`m\to p`$ and $`\nu hm\to0`$, $`\nu h\to0`$. Also $`N\to p`$, so $`|K|\le C\nu h`$ by (11).

The space $`\Lambda_0\cap T_0`$ is spanned by $`(p,q,0,0)`$, so $`(0,1,0,0)`$, the limit of $`\varphi_2`$, is not in $`\Lambda_0`$. Since $`\mathrm{Im}\,U_\ell=(\mathrm{Im}\,\beta)\varphi_2+\mathrm{Im}\,K\in\Lambda`$, we get $`|\mathrm{Im}\,\beta|\le C\nu h`$.

There is an adjoint mode. Let $`\varphi_1^0,\varphi_2^0`$ be the limits of $`\varphi_1,\varphi_2`$, and $`\rho_1,\rho_2`$ a basis of $`\Lambda_0`$. The matrix $`\Omega(\varphi_i^0,\rho_j)`$ is singular, because $`p\varphi_1^0+q\varphi_2^0\in\Lambda_0`$ and $`\Omega`$ vanishes on $`\Lambda_0`$. So there is a real $`v^*\in\Lambda_0`$, $`v^*\ne0`$, with $`\Omega(\varphi_i^0,v^*)=0`$ for $`i=1,2`$. Evaluated at the tip these are $`v^{*\prime\prime\prime}+\chi_0v^{*\prime}=0`$ and $`v^{*\prime\prime}+\chi_0v^*=0`$. By Lemma 3(b), $`v^*(0)\ne0`$ in the variable $`\xi`$.

Choose real $`v\in\Lambda`$ converging to $`v^*`$. The imaginary part of (4) is

```math
\mathrm{Im}\,\beta\,\Omega(\varphi_2,v)=\nu\,\mathrm{Re}\int_JUv=2\nu h\,(p\,v^*(0)+o(1)).
```

Here $`\Omega(\varphi_2,v)\to0`$, so the left side is $`o(\nu h)`$. Divide by $`2\nu h`$. It follows that $`p\,v^*(0)=0`$. Contradiction. ∎

## 6. Proof of Theorem 2

If Theorem 2 fails for some $`\lambda\gt \lambda_*`$, there are $`\varepsilon_n\to0`$ and admissible $`s_n,\gamma_n,\chi_n`$ with a mode on the imaginary axis. Section 2 applies. Sections 3.1 and 3.2 exclude cases S and W. Section 4 excludes case T with $`k\to\infty`$ and Section 5 case T with $`k`$ bounded. This proves Theorem 2 with some $`\varepsilon_0(\lambda)\gt 0`$. We also take $`\varepsilon_0\lt 1/2`$ and $`\lambda\varepsilon_0^2\lt 1/2`$.

## 7. From the imaginary axis to the half plane

Fix $`\varepsilon\lt \varepsilon_0`$, $`s`$, $`h`$ and $`\gamma\gt 0`$. We deform the load $`\chi`$ from $`0`$ to $`1`$. The strength $`\gamma`$ is not changed.

Let $`F_\chi(z)`$ be the determinant of $`(u''(1),u'''(1))`$ over the two solutions of the separated equation with $`(u,u',u'',u''')(0)=(0,0,1,0)`$ and $`(0,0,0,1)`$. It is entire in $`z`$, jointly continuous in $`(\chi,z)`$, and $`F_\chi(z)=0`$ exactly when $`z`$ is a mode.

**No mode with $`\mathrm{Re}\,z\ge0`$ at $`\chi=0`$.** Pairing with $`\bar u`$ gives $`z^2\|u\|^2+z\gamma\langle|u|^2\rangle_I+\|u''\|^2=0`$ with $`\langle|u|^2\rangle_I`$ the mean over $`I`$, which is positive as in Section 2 (if $`u`$ vanishes on $`I`$ it solves the drag-free equation everywhere and is zero). Let $`z=x+iy`$, $`x\ge0`$. The imaginary part is $`y(2x\|u\|^2+\gamma\langle|u|^2\rangle_I)=0`$, so $`y=0`$. Then the real part is at least $`\|u''\|^2\gt 0`$. Contradiction.

**Lemma 7 (free circles).** There are $`r_j\to\infty`$, depending on $`\gamma,h`$ only, such that $`F_\chi(z)\ne0`$ for $`|z|=r_j`$ and all $`\chi\in[0,1]`$.

*Proof.* Let $`A_0=D^4`$ on $`\{u\in H^4:u(0)=u'(0)=u''(1)=u'''(1)=0\}`$. It is selfadjoint and positive with compact resolvent and $`\|A_0^{1/2}u\|=\|u''\|`$. Its eigenvalues are $`\theta_n^4`$ with $`\cos\theta_n\cosh\theta_n=-1`$, $`\theta_n=(n-\frac12)\pi+o(1)`$. So $`d_j:=\frac12(\theta_{j+1}^2-\theta_j^2)\to\infty`$. Let $`r_j=\frac12(\theta_j^2+\theta_{j+1}^2)`$. For $`|z|=r=r_j`$ and every $`n`$, $`|\theta_n^2+iz|^2+|\theta_n^2-iz|^2=2(\theta_n^4+r^2)`$, so the larger factor is at least $`(\theta_n^2+r)/\sqrt2`$. The smaller one is at least $`|\theta_n^2-r|\ge d_j`$. Hence $`(\theta_n^2+r)/|\theta_n^4+z^2|\le\sqrt2/d_j`$. A mode satisfies $`(A_0+z^2)u=-\chi u''-\frac{\gamma}{2h}z1_Iu`$. With $`Y=\|u''\|+r\|u\|`$ the spectral theorem gives

```math
Y\le\frac{2\sqrt2}{d_j}\Big(\|u''\|+\frac{\gamma}{2h}r\|u\|\Big)\le\frac{2\sqrt2}{d_j}\Big(1+\frac{\gamma}{2h}\Big)Y .
```

For large $`j`$ the factor is below $`1`$ and $`u=0`$. ∎

**Conclusion.** Consider the half disk $`\{|z|\lt r_j,\mathrm{Re}\,z\gt 0\}`$ with $`j`$ large. For every $`\chi\in[0,1]`$, $`F_\chi`$ has no zero on the arc (Lemma 7) and none on the segment of the imaginary axis (Theorem 2, including $`z=0`$ by Lemma 1(a)). By the argument principle the number of zeros in the half disk does not depend on $`\chi\in[0,1]`$. At $`\chi=0`$ it is zero. So it is zero for every $`\chi\in[0,1]`$. Let $`j\to\infty`$. No mode has $`\mathrm{Re}\,z\gt 0`$, and none has $`\mathrm{Re}\,z=0`$. This proves Theorem 1. ∎

## 8. Remarks

* The value $`\lambda_*`$ is the constant of the problem. The proposers' note argues that for $`\lambda\lt \lambda_*`$ and small $`\varepsilon`$ some placement is unstable at weak drag. That note is not peer reviewed, and we do not use or reprove its instability part. Theorem 1 does not depend on it. Only the further statement that $`\lambda_*`$ cannot be lowered would rest on it.
* The proof gives existence of $`\varepsilon_0(\lambda)`$ by compactness. It gives no explicit value, and no decay rate.
* The proof does not use the bounded-strength result of the note. That range is covered again here by a different argument.
