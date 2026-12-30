# One forward cross section does not identify a mixture potential

## 1. Statement

Notation of the question. $`V(r)=A\int d\mu(s)/(r^2+s)`$, $`D(r)=1-V(r)/E`$, $`c=A/E`$, $`x=b^2`$, $`t=r^2`$. We write $`D`$ also as a function of $`t`$. $`\mathbb H`$ is the open upper half plane.

Put $`\hat\kappa(l)=30(l-1)^2(2-l)^2`$ on $`[1,2]`$ and $`0`$ elsewhere, so $`\int\hat\kappa=1`$. Define

```math
G(u)=\frac\pi2\int_1^2\frac{\hat\kappa(l)\,dl}{(u+l)^{3/2}},\qquad \hat f(x)=\sqrt x\,G(x)\quad(x\gt 0).
```

Let $`W=4\cdot10^6`$. For a real power series $`h(w)=\sum_{k\ge1}h_kw^k`$ put $`\nu(h)=\sum_{k\ge1}k|h_k|W^{k-1}`$. Let $`\mathcal B`$ be the set of all $`h`$ with $`\nu(h)\le10^{-10}`$. For $`h\in\mathcal B`$ let

```math
T_h(x)=x-h(\hat f(x)^2).
```

**Theorem.** Let $`E\gt 0`$, $`0\lt c\le10^{-5}`$ and $`A=cE`$. For every $`h\in\mathcal B`$ there is a probability measure $`\mu_h`$ with these properties.

1. $`\mu_h`$ has a continuous density on a compact interval $`[s_A,s_B]\subset(0,\infty)`$, positive inside the interval and zero outside. The potential $`V_h`$ with parameters $`A,\mu_h`$ satisfies $`V_h(0)\lt E`$.
2. $`T_h`$ is an increasing bijection of $`(0,\infty)`$ and $`\chi_h(b)=c\,\hat f(T_h^{-1}(b^2))`$ for all $`b\gt 0`$.
3. $`\Sigma_h(\theta)=\Sigma_0(\theta)`$ for every $`\theta\gt 0`$.
4. If $`h\ne h'`$ then $`\mu_h\ne\mu_{h'}`$. If $`n`$ is the smallest index with $`h_n\neq h'_n`$, then the moments $`m_j=\int s^jd\mu`$ agree for $`j\le 2n`$, and

```math
m_{2n+1}(\mu_h)-m_{2n+1}(\mu_{h'})=\frac{h_n-h'_n}{\pi}\Big(\frac\pi2\Big)^{2n+1}B\big(2n+2,\tfrac12\big).
```

So equality of $`\Sigma_E`$ at every positive angle, with the same $`A`$ and the same $`E`$, does not force equality of $`\mu`$. The answer to the question is **no**. An explicit pair is $`c=10^{-5}`$, $`h=0`$ and $`h(w)=10^{-10}w`$. For it $`m_1,m_2`$ agree and $`m_3`$ differs by $`\frac{4\pi^2}{35}10^{-10}`$. The set $`\mathcal B`$ is infinite dimensional, so each $`\mu_h`$ lies in an infinite dimensional family with one common $`\Sigma`$.

**Idea.** Shifting $`b^2`$ by a function of the angle keeps the area. This is the device of Section 4 of the proposers' note, where the shift has compact support and the new potential leaves the class. Here the shift is $`h(\chi^2/c^2)`$ with $`h`$ analytic. The square makes the shift single valued across $`x=0`$ and across the far part of the negative axis. This keeps the analytic structure of a mixture. The work is to show that the new density is positive.

The map $`T_h`$ does not contain $`c`$, and the construction below is linear in $`c`$ at the level of $`\log D`$. This separates the two smallness conditions. Smallness of $`h`$ gives positivity (Section 5). Smallness of $`c`$ gives injectivity (Section 6).

All numerical bounds below are recomputed in exact rational arithmetic by `verify.py`, Part A.

## 2. The function $`G`$

**Domain.** Let $`\varphi(x)=\min(x+2,-1-x)`$ for $`-2\le x\le-1`$ and $`\varphi=0`$ elsewhere. Let $`\Omega=\{y:\operatorname{Im}y\gt -\varphi(\operatorname{Re}y)\}`$. The closed triangle $`\Delta=\{-\varphi(\operatorname{Re} y)\le\operatorname{Im}y\le0,\ -2\le\operatorname{Re}y\le-1\}`$ is called the dip. Then $`\overline\Omega=\overline{\mathbb H}\cup\Delta`$. Roots of $`u+1`$ and $`u+2`$ on $`\overline\Omega`$ are continued from $`\mathbb H`$, where they have argument in $`(0,\pi/2)`$. On $`\overline\Omega`$ the arguments of $`u+1,u+2`$ lie in $`[-\pi/4,5\pi/4]`$, so this is well defined.

**Lemma 1 (closed form).** With $`a=u+1`$,

```math
G(u)=\frac{16\pi}7\Big[(1+a)^{3/2}(1-12a-48a^2)+a^{3/2}(35+84a+48a^2)\Big].
```

*Proof.* Let $`b=a+1`$, $`s=a+b`$, $`p=ab`$ and $`y=u+l`$. Then $`\int_1^2(l-1)^2(2-l)^2(u+l)^{-3/2}dl=\int_a^b(y^2-sy+p)^2y^{-3/2}dy`$. An antiderivative is $`y^{-1/2}\mathcal A(y)`$ with $`\mathcal A(y)=\frac27y^4-\frac45sy^3+\frac23(s^2+2p)y^2-4spy-2p^2`$. Here $`\mathcal A(b)=\frac{16}{105}b^2(b^2-14ab-35a^2)=\frac{16}{105}b^2(1-12a-48a^2)`$ and $`\mathcal A(a)=\frac{16}{105}a^2(a^2-14ab-35b^2)=-\frac{16}{105}a^2(48a^2+84a+35)`$. Multiply by $`\frac\pi2\cdot30`$. $`\square`$

So $`G`$ is analytic in $`\Omega`$, and $`G`$, $`G'`$ are continuous on $`\overline\Omega`$. It is real for real $`u\ge-1`$. The integral formula holds on $`\overline{\mathbb H}\setminus[-2,-1]`$.

**Edge form.** Let

```math
\mathcal G(\zeta)=\frac{16\pi}7\Big[(1+\zeta^2)^{3/2}(1-12\zeta^2-48\zeta^4)+\zeta^3(35+84\zeta^2+48\zeta^4)\Big],\qquad|\zeta|\lt 1.
```

It is a power series with real coefficients and no linear term.

* At $`-1`$: $`G(u)=\mathcal G(\zeta)`$ with $`\zeta=(u+1)^{1/2}`$, $`\arg\zeta\in[0,5\pi/8]`$.
* At $`-2`$: put $`u+2=e^{i\pi}z`$, $`\arg z\in[-5\pi/4,0]`$, and $`\zeta=z^{1/2}`$, $`\arg\zeta\in[-5\pi/8,0]`$. Then $`(u+2)^{3/2}=-i\zeta^3`$. Also $`u+1=-(1+z)`$ has argument near $`\pi`$, so $`(u+1)^{3/2}=-i(1+z)^{3/2}`$. In terms of $`z`$, $`1-12a-48a^2=-(35+84z+48z^2)`$ and $`35+84a+48a^2=-(1-12z-48z^2)`$. Lemma 1 gives $`G(u)=i\,\mathcal G(\zeta)`$.

In particular $`G`$ is $`i`$ times a real number for real $`u\le-2`$, because there $`\zeta\ge0`$ for $`-3\lt u\le -2`$, and for all $`u\lt -2`$ the integral formula has $`(u+l)^{-3/2}=e^{-3\pi i/2}|u+l|^{-3/2}=i|u+l|^{-3/2}`$.

**Lemma 2 (bounds).**
(a) $`|G|\le51.4`$ and $`|G'|\le533.3`$ on $`\overline{\mathbb H}`$.
(b) $`|G|\le1100`$ and $`|G'|\le3980`$ on $`\Delta`$.
(c) $`|G(u)|\le4.5|u|^{-3/2}`$ and $`|G'(u)|\le13.34|u|^{-5/2}`$ for $`u\in\overline{\mathbb H}`$, $`|u|\ge4`$.
(d) $`|\mathcal G|\le1200`$ and $`|\mathcal G'|\le6620`$ for $`|\zeta|^2\le3/4`$.

*Proof.* (a) Let $`p(l)=(l-1)^2(2-l)^2`$. Since $`p,p'`$ vanish at $`1`$ and $`2`$, integration by parts gives $`G(u)=30\pi\int_1^2p'(l)(u+l)^{-1/2}dl`$ and $`G'(u)=-30\pi\int_1^2p''(l)(u+l)^{-1/2}dl`$. With $`l=\frac32+v`$ we have $`p=(\frac14-v^2)^2`$, $`p'=-4v(\frac14-v^2)`$, $`p''=12v^2-1`$. So $`|p'|\le\sqrt3/9`$ (at $`v^2=1/12`$) and $`|p''|\le2`$. Also $`\int_1^2|u+l|^{-1/2}dl\le\int_1^2|\operatorname{Re}u+l|^{-1/2}dl\le\int_{-1/2}^{1/2}|v|^{-1/2}dv=2\sqrt2`$. For $`u\in[-2,-1]`$ use continuity.
(b) Let $`G_-(u)=\overline{G(\bar u)}`$ for $`u`$ in the lower half plane. It satisfies (a). It is given by Lemma 1 with principal roots. In the dip, continuation from above changes the sign of $`a^{3/2}`$ against the principal root and keeps $`(1+a)^{3/2}`$. So $`G=G_--\frac{32\pi}7a^{3/2}Q`$, where $`a^{3/2}`$ is principal and $`Q=35+84a+48a^2`$. In the half $`\operatorname{Re}u\ge-\frac32`$ of $`\Delta`$ we have $`|a|\le1/\sqrt2`$. So $`|G|\le51.4+\frac{32\pi}7|a|^{3/2}(35+84|a|+48|a|^2)`$ and $`|G'|\le533.3+\frac{32\pi}7[\frac32|a|^{1/2}(35+84|a|+48|a|^2)+|a|^{3/2}(84+96|a|)]`$ at $`|a|=1/\sqrt2`$. In the other half write $`G=-G_-+\frac{32\pi}7b^{3/2}P`$ with $`b=u+2`$ and $`P=1-12a-48a^2=-35+84b-48b^2`$. The same majorants hold with $`|b|\le1/\sqrt2`$.
(c) $`|u+l|\ge|u|-2\ge|u|/2`$ gives $`|G|\le\frac\pi2(|u|/2)^{-3/2}`$ and $`|G'|\le\frac{3\pi}4(|u|/2)^{-5/2}`$.
(d) Replace each term by its absolute value at $`|\zeta|=\sqrt{3/4}`$. $`\square`$

## 3. The shear on $`\overline\Omega`$

Fix $`h\in\mathcal B`$, put $`\nu=10^{-10}`$, and write $`h(w)=wk(w)`$. For $`|w|\le W`$ the definition of $`\nu(h)`$ gives

```math
|k(w)|\le\nu,\quad|h(w)|\le\nu|w|,\quad|h'(w)|\le\nu,\quad|wk'(w)|\le\nu,\quad W|k'(w)|\le\nu.\tag{1}
```

The last two follow from $`k'(w)=\sum(k-1)h_kw^{k-2}`$. On $`\overline\Omega`$ let

```math
w=uG(u)^2,\qquad T(u)=u-h(w)=u\,(1-G^2k(w)),\qquad g(u)=G(u)\,(1-G^2k(w))^{-1/2}.
```

For $`x\gt 0`$ this $`T`$ is $`T_h`$, since $`\hat f(x)^2=xG(x)^2`$. The root is the principal one.

**Lemma 3.** On $`\overline\Omega`$: $`|w|\le W`$, $`|T'-1|\le\frac1{500}`$, $`|G^2k(w)|\le\frac1{8000}`$, and $`T(u)-u`$ is bounded. Also $`|g'|\le4000`$ on $`\Delta`$, $`|g'|\le535`$ on $`\overline{\mathbb H}`$, and $`|g'(u)|\le13.4|u|^{-5/2}`$ for $`u\in\overline{\mathbb H}`$, $`|u|\ge4`$. The function $`T`$ is real on $`\mathbb R\setminus(-2,-1)`$. The function $`g`$ is real on $`[-1,\infty)`$ and in $`i\mathbb R`$ on $`(-\infty,-2]`$.

*Proof.* On $`\Delta`$ we have $`|u|\le2`$. So $`|w|\le2\cdot1100^2`$ there, $`|w|\le4\cdot51.4^2`$ on $`\overline{\mathbb H}\cap\{|u|\le4\}`$, and $`|w|\le4.5^2|u|^{-2}`$ for the rest. All are below $`W`$. Next $`w'=G^2+2uGG'`$ is at most $`1100^2+4\cdot1100\cdot3980`$ on $`\Delta`$, at most $`51.4^2+8\cdot51.4\cdot533.3`$ on $`\overline{\mathbb H}\cap\{|u|\le4\}`$, and at most $`(4.5^2+2\cdot4.5\cdot13.34)/64`$ for the rest. Since $`T'-1=-h'(w)w'`$, (1) gives $`|T'-1|\le\frac1{500}`$. Further $`|G^2k|\le1100^2\nu`$ and $`|T-u|\le\nu W`$. Put $`q=1-G^2k(w)`$. Then

```math
q'=-2GG'k(w)-G^2k'(w)(G^2+2uGG')=-2GG'k-G^4k'-2wk'\,GG',
```

so $`|q'|\le\nu(4|G||G'|+|G|^4/W)`$ by (1). From $`g'=q^{-1/2}(G'-\frac12Gq'/q)`$ we get

```math
|g'|\le|q|^{-1/2}\Big(|G'|+\frac{\nu|G|}{2|q|}\big(4|G||G'|+|G|^4/W\big)\Big).
```

Insert Lemma 2. For $`|u|\ge4`$ the second term decays faster than $`|u|^{-5/2}`$. Reality. For real $`u\ge-1`$, $`G`$ is real. For real $`u\le-2`$, $`G^2`$ is real. So $`w,T,q`$ are real in both cases, and $`q\gt 0`$. $`\square`$

## 4. The mapping lemma

**Lemma 4.** Let $`\phi`$ be continuous on $`\overline\Omega`$, analytic in $`\Omega`$, with $`|\phi'-1|\le\frac14`$ in $`\Omega`$, $`\phi(y)-y`$ bounded, and $`\phi`$ real on $`\mathbb R\setminus(-2,-1)`$. Then:
(a) $`|\phi(y_1)-\phi(y_2)-(y_1-y_2)|\le\frac{\sqrt2}4|y_1-y_2|`$ on $`\overline\Omega`$. So $`\phi`$ is injective.
(b) $`\phi`$ maps $`(-\infty,-2]`$ and $`[-1,\infty)`$ increasingly onto $`(-\infty,\phi(-2)]`$ and $`[\phi(-1),\infty)`$, and $`\phi(-2)\lt \phi(-1)`$.
(c) $`\overline{\mathbb H}\subset\phi(\overline\Omega)`$, $`\mathbb H\subset\phi(\Omega)`$, and $`\phi^{-1}`$ maps the open interval $`(\phi(-2),\phi(-1))`$ into $`\Omega`$.
(d) $`\phi^{-1}`$ is continuous on $`\overline{\mathbb H}`$ and analytic in $`\mathbb H`$, and $`\phi^{-1}(t)-t`$ is bounded.

*Proof.* (a) $`-\varphi`$ is Lipschitz with constant $`1`$. Take $`y_1,y_2\in\Omega`$ with different real parts. Join them by the graph of the larger one of the two functions "chord" and "$`-\varphi+\varepsilon`$", with $`\varepsilon`$ below the height of both points over the boundary. This curve lies in $`\Omega`$. Its slope is at each point that of the chord or at most $`1`$ in absolute value. So its length is at most $`\sqrt2|y_1-y_2|`$. With equal real parts the vertical segment works. Integrate $`\phi'-1`$ and pass to the closure by continuity. Since $`\frac{\sqrt2}4\lt 1`$, $`\phi`$ is injective.
(b) $`\phi`$ is real, continuous and injective on each half line, and (a) with $`y_1\gt y_2`$ real gives $`\phi(y_1)\gt \phi(y_2)`$. The images are unbounded because $`\phi(y)-y`$ is bounded.
(c) Let $`y\in\partial\Omega`$ be in the open lower half plane, say on the segment from $`-1`$. Then $`\operatorname{Im}(y+1)=-|y+1|/\sqrt2`$, and (a) with $`y_2=-1`$ gives $`\operatorname{Im}\phi(y)\le(-\frac1{\sqrt2}+\frac{\sqrt2}4)|y+1|\lt 0`$. The same holds on the segment from $`-2`$. So $`\phi(\partial\Omega)`$ does not meet $`\mathbb H`$, and it meets $`\mathbb R`$ only in the two half lines of (b). The set $`\phi(\Omega)\cap\mathbb H`$ is open, and it is not empty since $`\phi(y)-y`$ is bounded. It is closed in $`\mathbb H`$: if $`\phi(y_j)\to t\in\mathbb H`$ then $`(y_j)`$ is bounded, a subsequence tends to some $`y\in\overline\Omega`$ with $`\phi(y)=t`$, and $`y\notin\partial\Omega`$. So $`\phi(\Omega)\supset\mathbb H`$. The same compactness argument gives $`\phi(\overline\Omega)\supset\overline{\mathbb H}`$. A point of the open interval has a preimage, which is not in $`\partial\Omega`$ by the above.
(d) (a) gives $`|\phi^{-1}(t_1)-\phi^{-1}(t_2)|\le(1-\frac{\sqrt2}4)^{-1}|t_1-t_2|`$. Analyticity is the inverse function theorem. $`\square`$

By Lemma 3, Lemma 4 applies to $`\phi=T`$. Put $`A'=-T(-1)`$, $`B'=-T(-2)`$. Then $`|A'-1|,|B'-2|\le\nu W=4\cdot10^{-4}`$. Note that $`T`$ increases on $`(0,\infty)`$ from $`T(0)=0`$ to $`\infty`$.

**The function $`\Lambda`$.** For $`y\in\overline\Omega`$ let

```math
\Lambda(y)=\frac1{2\pi}\int_y^{y+i\infty}\frac{g(u)T'(u)\,du}{(T(u)-T(y))^{1/2}},
```

with the vertical path $`u=y+iv`$, which stays in $`\overline\Omega`$. By Lemma 3, $`\rho=(T(u)-T(y))/(u-y)`$ satisfies $`|\rho-1|\le\frac1{500}`$ on the path. The root is $`(iv)^{1/2}\rho^{1/2}`$ with $`\arg(iv)^{1/2}=\pi/4`$ and $`\rho^{1/2}`$ principal.

**Lemma 5.** (a) $`\Lambda`$ is continuous on $`\overline\Omega`$, analytic in $`\Omega`$, $`|\Lambda|\le290`$, and $`\Lambda(y)=O(1/|y|)`$.
(b) $`\Lambda'(y)=\dfrac{T'(y)}{2\pi}\displaystyle\int_y^{y+i\infty}\frac{g'(u)\,du}{(T(u)-T(y))^{1/2}}`$ in $`\Omega`$, and $`|T\Lambda'|\le10400`$ there.
(c) $`\Lambda`$ is real on $`\mathbb R\setminus(-2,-1)`$. For real $`y\ge-1`$ the path may be replaced by $`[y,\infty)`$, in $`\Lambda`$ and in the integral of (b).
(d) $`y\Lambda(y)\to\frac12`$ for $`y\to+\infty`$.

*Proof.* (a) The integrand is continuous in $`y`$ and bounded by $`1.01|G(y+iv)|v^{-1/2}`$, because $`(1+\frac1{500})(1-\frac1{8000})^{-1/2}(1-\frac1{500})^{-1/2}\le1.01`$. For $`v\ge\frac12`$ the point $`y+iv`$ is in $`\overline{\mathbb H}`$. For $`v\ge5`$ its imaginary part is at least $`v-\frac12\ge0.9v\ge4.5`$. So

```math
\int_0^\infty\!|G(y+iv)|\frac{dv}{\sqrt v}\le1100\cdot2\sqrt{\tfrac12}+51.4\cdot2\sqrt5+4.5\cdot0.9^{-3/2}\int_5^\infty\!\frac{dv}{v^2}\le1800.
```

This gives a majorant that does not depend on $`y`$, hence continuity, and analyticity by Morera's theorem. It gives $`|\Lambda|\le1.01\cdot1800/(2\pi)\le290`$. For $`|y|\ge4`$, $`y\in\overline{\mathbb H}`$, use $`|y+iv|^2\ge|y|^2+v^2`$ and Lemma 2(c). The integral is at most $`4.5|y|^{-1}\int_0^\infty(1+s^2)^{-3/4}s^{-1/2}ds`$, and the last integral is finite.
(b) For the path $`u=y+iv`$ put $`R=T(u)-T(y)`$. Since $`\frac{d}{du}2R^{1/2}=T'(u)R^{-1/2}`$, integration by parts gives $`\Lambda(y)=-\frac1\pi\int_0^\infty g'(y+iv)R^{1/2}\,i\,dv`$. The boundary terms vanish because $`R=0`$ at $`v=0`$ and $`gR^{1/2}=O(v^{-1})`$. Let $`y\in\Omega`$. The $`y`$ derivative of the integrand is

```math
g''(u)R^{1/2}+\tfrac12g'(u)R^{-1/2}(T'(u)-T'(y))=\frac{1}{i}\frac{d}{dv}\big[g'(u)R^{1/2}\big]-\tfrac12g'(u)R^{-1/2}T'(y).
```

Near $`y`$ the whole path keeps a positive distance from $`\partial\Omega`$. So Cauchy's estimate on small discs gives $`g''=O((1+v)^{-5/2})`$ locally uniformly, and differentiation under the integral is allowed. The bracket vanishes at $`v=0`$ and tends to $`0`$ at infinity. This gives the formula. As in (a), $`|\Lambda'|\le\frac{1.01}{2\pi}I`$ with $`I=\int_0^\infty|g'(y+iv)|v^{-1/2}dv`$. By Lemma 3

```math
I\le4000\cdot2\sqrt{\tfrac12}+535\cdot2\sqrt5+13.4\cdot0.9^{-5/2}\int_5^\infty\frac{dv}{v^3}\le8060 .
```

With $`|T(y)|\le(1+\frac1{8000})|y|`$ this gives $`|T\Lambda'|\le10400`$ for $`|y|\le8`$. For $`|y|\ge8`$ we have $`y\in\overline{\mathbb H}`$ and $`I\le13.4|y|^{-2}\int_0^\infty(1+s^2)^{-5/4}s^{-1/2}ds\le13.4\cdot\frac52|y|^{-2}`$, so $`|T\Lambda'|\le1`$.
(c) Let $`y\ge-1`$ be real. In the closed quarter plane $`y+\{\operatorname{Re}\ge0,\operatorname{Im}\ge0\}`$ the ratio $`\rho`$ satisfies $`|\rho-1|\le\frac{\sqrt2}{500}`$ (straight segments in $`\overline{\mathbb H}`$ even give $`\frac1{500}`$). So the integrand is $`(u-y)^{-1/2}`$ times a function continuous there and analytic inside. It is $`O(|u|^{-2})`$ at infinity. Cauchy's theorem turns the path into $`[y,\infty)`$. There $`g`$, $`T'`$ are real and $`T(u)\gt T(y)`$, so $`\Lambda(y)`$ is real. The same argument works in (b), where the integrand is $`O(|u|^{-3})`$. Let $`y\le-2`$ be real. Turn the path to $`(-\infty,y]`$ in the same way. There $`g\in i\mathbb R`$, $`T'`$ is real, and $`(T(u)-T(y))^{1/2}=i|T(u)-T(y)|^{1/2}`$. So $`\Lambda(y)`$ is real.
(d) On $`[y,\infty)`$, $`g(u)=\frac\pi2u^{-3/2}(1+O(1/u))`$ and $`T(u)=u+O(u^{-1})`$, $`T'(u)=1+O(u^{-2})`$. Since $`\rho`$ is the mean of $`T'`$ on $`[y,u]`$, $`\rho=1+O(y^{-2})`$. So $`\Lambda(y)=\frac14\int_y^\infty u^{-3/2}(u-y)^{-1/2}du\,(1+O(1/y))`$. The integral is $`2/y`$ by (2) below with $`m=0`$. $`\square`$

We use the elementary formula, for $`m\ge 0`$ and $`y\in\mathbb H`$ on the vertical path or $`y\gt 0`$ on $`[y,\infty)`$,

```math
\int_y^\infty\frac{du}{(u+m)^{3/2}(u-y)^{1/2}}=\frac2{y+m}.\tag{2}
```

An antiderivative is $`\frac{2}{y+m}\big(\frac{u-y}{u+m}\big)^{1/2}`$, which is $`0`$ at $`u=y`$ and tends to $`\frac2{y+m}`$.

## 5. Positivity between the edges

Work in the plane of $`x=T(u)`$. By Lemma 4, $`g_2=g\circ T^{-1}`$ and $`\hat L=\Lambda\circ T^{-1}`$ are continuous on $`\overline{\mathbb H}`$ and analytic in $`\mathbb H`$. For $`l\in(A',B')`$ put

```math
K_h(l)=-\frac2\pi\operatorname{Im}\hat L(-l).
```

**Lemma 6.** For $`h=0`$, $`K_0=\hat\kappa`$ on $`(1,2)`$.
*Proof.* Then $`T(u)=u`$ and $`g=G`$. By Fubini and (2), $`\Lambda(y)=\frac12\int_1^2\hat\kappa(m)\,dm/(y+m)`$ for $`y\in\mathbb H`$. Let $`y\to-l`$. The Plemelj formula gives $`\operatorname{Im}\Lambda(-l)=-\frac\pi2\hat\kappa(l)`$. $`\square`$

**Lemma 7.** $`K_h\gt 0`$ on $`(A',B')`$ for every $`h\in\mathcal B`$.

*Proof. Step 1, contour.* Let $`y=T^{-1}(-l)`$. By Lemma 3, $`\operatorname{Im}(T(y+iv)-T(y))\ge\frac{499}{500}v`$. So the image of the path of $`\Lambda(y)`$ lies in $`\overline{\mathbb H}`$, and $`\hat L(-l)=\frac1{2\pi}\int g_2(x)(x+l)^{-1/2}dx`$ along it, with the root that has argument in $`[0,\pi/2]`$. Here $`g_2(x)=O(|x|^{-3/2})`$. So by Cauchy's theorem in $`\overline{\mathbb H}`$ the path may be replaced by $`[-l,\infty)`$ or by $`(-\infty,-l]`$ run from $`-l`$ to $`-\infty`$.

Right path. For $`x\ge-A'`$, $`g_2(x)`$ is real by Lemmas 3 and 4. Hence

```math
\operatorname{Im}\hat L(-l)=\frac1{2\pi}\int_{-l}^{-A'}\frac{\operatorname{Im}g_2(x)}{\sqrt{x+l}}\,dx.\tag{3}
```

Left path. For $`x\lt -l`$ the root is $`i\sqrt{|x+l|}`$, and $`dx`$ is negative. For $`x\le-B'`$, $`g_2(x)\in i\mathbb R`$. Hence

```math
\operatorname{Im}\hat L(-l)=-\frac1{2\pi}\int_{-B'}^{-l}\frac{\operatorname{Im}(g_2(x)/i)}{\sqrt{|x+l|}}\,dx.\tag{4}
```

*Step 2, local variable.* Consider the edge $`-1`$ and put $`\zeta=(u+1)^{1/2}`$, or the edge $`-2`$ and put $`\zeta`$ as in Section 2. Then $`w=(\zeta^2-1)\mathcal G(\zeta)^2`$ at $`-1`$, and $`w=(-2-\zeta^2)(i\mathcal G)^2=(2+\zeta^2)\mathcal G(\zeta)^2`$ at $`-2`$. These are real power series in $`\zeta`$ without linear term. For $`|\zeta|^2\le\frac34`$, $`|w|\le\frac{11}4\cdot1200^2\le W`$. The distance variable is $`X=T(u)-T(-1)`$ at $`-1`$ and $`X=T(-2)-T(u)`$ at $`-2`$. In both cases

```math
X=\zeta^2(1-S(\zeta)),\qquad S(\zeta)=\pm\frac{h(w(\zeta))-h(w(0))}{\zeta^2},
```

with the sign $`+`$ at $`-1`$ and $`-`$ at $`-2`$. By the strict bound $`\frac{11}4\cdot1200^2\lt W`$, $`S`$ is analytic in a neighbourhood of $`|\zeta|\le R_1:=\sqrt{3/4}`$, with real coefficients. The maximum principle on $`|\zeta|=R_1`$ and (1) give $`|S|\le s:=2\nu W/\frac34=\frac{16}{15}\cdot10^{-3}`$ for $`|\zeta|\le R_1`$. Put $`\omega(\zeta)=\zeta(1-S)^{1/2}`$, so $`\omega^2=X`$. Since $`|(1-S)^{1/2}-1|=|S|/|1+(1-S)^{1/2}|\le|S|`$, we have $`|\omega(\zeta)-\zeta|\le s|\zeta|`$.

Let $`R_2^2=0.74`$. Then $`R_2\lt R_1(1-s)`$. For $`|\omega_0|\le R_2`$ and $`|\zeta|=R_1`$ we get $`|\zeta-\omega_0|\ge R_1-R_2\gt sR_1\ge|\omega(\zeta)-\zeta|`$. By Rouché's theorem $`\omega(\zeta)=\omega_0`$ has exactly one solution $`\zeta=Z(\omega_0)`$ in $`|\zeta|\lt R_1`$. $`Z`$ is analytic on a neighbourhood of $`|\omega|\le R_2`$, has real coefficients, $`Z(0)=0`$, and $`|Z(\omega)-\omega|\le s|Z(\omega)|\le sR_1`$.

Let $`\mathfrak g=g`$ at $`-1`$ and $`\mathfrak g=g/i`$ at $`-2`$. As a function of $`\zeta`$, $`\mathfrak g=\mathcal G\,(1\mp\mathcal G^2k(w))^{-1/2}`$. This is a real power series without linear term, and so is $`\gamma(\omega)=\mathfrak g(Z(\omega))=\sum_{j\ne1}c_j\omega^j`$. For $`h=0`$ it is $`\mathcal G(\omega)=\sum c_j^0\omega^j`$. From $`|(1-q)^{-1/2}-1|\le|q|`$ for $`|q|\le\frac12`$ and Lemma 2(d),

```math
|\gamma(\omega)-\mathcal G(\omega)|\le|\mathfrak g-\mathcal G|(Z(\omega))+|\mathcal G(Z(\omega))-\mathcal G(\omega)|\le1200\cdot1200^2\nu+6620\,sR_1=:\delta\lt 6.29\qquad(|\omega|\le R_2).
```

Cauchy's estimate gives $`|c_j-c_j^0|\le\delta R_2^{-j}`$.

*Step 3, the points used.* Let $`\xi`$ be the distance of $`l`$ to the chosen edge, $`\xi=l-A'`$ or $`\xi=B'-l`$. Choose the nearer edge. Then $`0\lt \xi\le\frac12(B'-A')\le\frac12+4\cdot10^{-4}`$. For $`0\lt q\le\xi`$ the point $`x=-A'-q`$ on the upper side has $`X=-q`$ and $`\omega=i\sqrt q`$. The point $`x=-B'+q`$ has $`X=-q`$ and $`\omega=-i\sqrt q`$, since there $`X`$ lies in the lower half plane when $`x\in\mathbb H`$. We claim that $`T^{-1}(x)`$ is the point $`y^*`$ with local variable $`Z(\omega)`$. We have $`|\omega|\le R_2`$ and $`Z=\omega(1+e)`$ with $`|e|\le s/(1-s)\lt 0.0011`$. So $`Z^2=-q(1+e)^2`$, with $`|\arg(1+e)^2|\lt 0.0023`$ and $`|Z^2|\lt 0.502`$. The point $`y^*=-1+Z^2`$ (or $`y^*=-2-Z^2`$) has real part at distance at least $`0.99q`$ from the chosen edge and at least $`0.49`$ from the other edge. Its imaginary part is at least $`-0.0024q`$. So $`y^*\in\overline\Omega`$, $`\zeta=Z(\omega)`$ is the branch of Section 2, and $`T(y^*)=x`$. Lemma 4(a) gives $`y^*=T^{-1}(x)`$. So $`g_2(x)=\gamma(i\sqrt q)`$ at the edge $`-1`$ and $`g_2(x)/i=\gamma(-i\sqrt q)`$ at the edge $`-2`$.

*Step 4, the density.* $`\operatorname{Im}(i^{2j+3})=-(-1)^j`$ and $`\operatorname{Im}((-i)^{2j+3})=(-1)^j`$. The even powers are real. With (3) at $`-1`$ and (4) at $`-2`$ both edges give the same formula

```math
K_h(l)=\frac1{\pi^2}\sum_{j\ge0}(-1)^jc_{2j+3}\int_0^\xi\frac{q^{j+3/2}dq}{\sqrt{\xi-q}}=\frac1{\pi^2}\sum_{j\ge0}(-1)^jc_{2j+3}B(j+\tfrac52,\tfrac12)\,\xi^{j+2}.
```

The series converge uniformly since $`\xi\lt R_2^2`$. For $`h=0`$ the left side is $`\hat\kappa=30\xi^2(1-\xi)^2`$ by Lemma 6. Since $`B(j+\frac52,\frac12)\le B(\frac52,\frac12)=\frac{3\pi}8`$,

```math
K_h(l)\ge30\xi^2(1-\xi)^2-\frac{3\delta}{8\pi R_2^3}\,\frac{\xi^2}{1-\xi/R_2^2}.
```

For $`\xi\le0.5004`$ the first factor $`30(1-\xi)^2`$ is at least $`7.48`$, and the coefficient of $`\xi^2`$ in the second term, $`\frac{3\delta}{8\pi R_2^3(1-\xi/R_2^2)}`$ with $`\delta\lt 6.29`$, is at most $`3.65`$. So $`K_h(l)\ge3.8\,\xi^2\gt 0`$. $`\square`$

**Lemma 8.** $`\operatorname{Im}\hat L\lt 0`$ on $`\mathbb H\cup(-B',-A')`$, and $`\hat L`$ is real on the rest of $`\mathbb R`$.
*Proof.* On $`(-B',-A')`$ this is Lemma 7. On the rest of $`\mathbb R`$ it is Lemma 5(c) with Lemma 4(b). $`\operatorname{Im}\hat L`$ is harmonic in $`\mathbb H`$, continuous on $`\overline{\mathbb H}`$, tends to $`0`$ at infinity by Lemma 5(a), and is at most $`0`$ and not identically $`0`$ on $`\mathbb R`$. Use the maximum principle. $`\square`$

## 6. The second map

Let $`0\lt c\le10^{-5}`$ and

```math
\tau(y)=T(y)\exp(2c\Lambda(y)),\qquad y\in\overline\Omega.
```

**Lemma 9.** Lemma 4 applies to $`\phi=\tau`$. Also $`\tau(0)=0`$ and $`\tau(-1)\lt 0`$.
*Proof.* $`|2c\Lambda|\le0.0058`$, so $`|e^{2c\Lambda}-1|\le0.0058/(1-0.0058)`$. From $`\tau'=e^{2c\Lambda}(T'+2cT\Lambda')`$ and Lemmas 3 and 5, $`|\tau'-1|\le\big(1+\frac{0.0058}{0.9942}\big)(1+0.002+0.208)-1\lt \frac14`$. $`\tau-y`$ is bounded because $`T-y`$ is bounded and $`T\,(e^{2c\Lambda}-1)=O(|y|\cdot|y|^{-1})`$. Reality is Lemma 3 and Lemma 5(c). $`T(0)=0`$ and $`T(-1)=-A'\lt 0`$. $`\square`$

Put $`s_A=-\tau(-1)`$ and $`s_B=-\tau(-2)`$. By Lemma 4(b), $`0\lt s_A\lt s_B`$.

## 7. The mixture

Define on $`\overline{\mathbb H}`$

```math
D_h(t)=\exp\big(-2c\Lambda(\tau^{-1}(t))\big),\qquad F(t)=T(\tau^{-1}(t)).
```

By the definition of $`\tau`$, $`F(t)=t\,D_h(t)`$.

**Lemma 10.** $`D_h`$ is continuous on $`\overline{\mathbb H}`$, analytic in $`\mathbb H`$, tends to $`1`$ at infinity, and is real on $`\mathbb R\setminus(-s_B,-s_A)`$. For $`s_A\lt s\lt s_B`$, $`\operatorname{Im}D_h(-s)\gt 0`$.

*Proof.* The first part follows from Lemmas 4, 5 and 9. Let $`s_A\lt s\lt s_B`$, $`y=\tau^{-1}(-s)`$ and $`F=T(y)`$. So $`-s=F\exp(2c\hat L(F))`$ whenever $`F\in\overline{\mathbb H}`$. We exclude $`\operatorname{Im}F\ge0`$.

* If $`F\in\mathbb H`$, then $`\arg F\in(0,\pi)`$ and $`2c\operatorname{Im}\hat L(F)\in[-0.0058,0)`$ by Lemma 8. So $`Fe^{2c\hat L}`$ has an argument in $`(-0.0058,\pi)`$. It is not a negative number.
* If $`F\in(-B',-A')`$, the argument is $`\pi+2c\operatorname{Im}\hat L(F)\in[\pi-0.0058,\pi)`$. The number is not real.
* If $`F`$ is real and outside $`(-B',-A')`$, then Lemma 4(b) for $`T`$ and injectivity give $`y\in\mathbb R\setminus(-2,-1)`$. Then Lemma 4(b) for $`\tau`$ gives $`\tau(y)\notin(-s_B,-s_A)`$, a contradiction.

So $`\operatorname{Im}F\lt 0`$ and $`\operatorname{Im}D_h(-s)=\operatorname{Im}F/(-s)\gt 0`$. $`\square`$

By the reflection principle $`D_h`$ extends to an analytic function on $`\mathbb C\setminus[-s_B,-s_A]`$ with $`D_h(\bar t)=\overline{D_h(t)}`$. Its boundary values from both sides are continuous. Since $`D_h-1`$ vanishes at infinity, Cauchy's formula gives

```math
D_h(t)=1-\int_{s_A}^{s_B}\frac{\rho(s)\,ds}{t+s},\qquad\rho(s)=\frac1\pi\operatorname{Im}D_h(-s+i0).
```

The density $`\rho`$ is continuous, zero at both ends, and positive inside. Let $`t\to+\infty`$ and $`y=\tau^{-1}(t)`$. Then $`y/t\to1`$ and $`t(1-D_h(t))=2ct\Lambda(y)(1+o(1))\to c`$ by Lemma 5(d). So $`\int\rho=c`$. Put $`d\mu_h=\rho\,ds/c`$. It is a probability measure with compact support in $`(0,\infty)`$. With $`A=cE`$ we have $`V_h(r)=E(1-D_h(r^2))`$. Finally $`D_h(0)=\exp(-2c\Lambda(0))\gt 0`$ since $`\tau(0)=0`$ and $`\Lambda(0)`$ is real. So $`V_h(0)\lt E`$. This proves part 1 of the Theorem.

## 8. The deflection and equal areas

**Part 2.** For $`t\gt 0`$, $`D_h(t)\in(0,1)`$ increases. So $`F(t)=tD_h(t)=r^2D(r)`$ increases from $`0`$ to $`\infty`$, and $`t=F\exp(2c\hat L(F))`$ for $`F\gt 0`$. With $`r=\sqrt t`$,

```math
\frac{dr}r=\frac{dF}{2F}+c\hat L'(F)\,dF.
```

Use $`\int_{b^2}^\infty dF/(F\sqrt{F-b^2})=\pi/b`$ in the definition of $`\chi`$. The first term cancels $`\pi`$, and

```math
\chi_h(b)=-2bc\int_{b^2}^\infty\frac{\hat L'(F)}{\sqrt{F-b^2}}\,dF.
```

Lemma 5(b), (c) with $`x=T(u)`$ gives $`\hat L'(F)=\frac1{2\pi}\int_F^\infty g_2'(x)(x-F)^{-1/2}dx`$ for $`F\gt 0`$. Here $`g_2'`$ is continuous and $`O(x^{-5/2})`$. By Fubini and $`\int_{b^2}^x(F-b^2)^{-1/2}(x-F)^{-1/2}dF=\pi`$,

```math
\chi_h(b)=-\frac{bc}\pi\int_{b^2}^\infty g_2'(x)\,\pi\,dx=bc\,g_2(b^2).
```

Let $`x=b^2`$ and $`u=T^{-1}(x)\gt 0`$. Then $`g_2(x)=G(u)(T(u)/u)^{-1/2}=\sqrt u\,G(u)/\sqrt x=\hat f(u)/b`$. So $`\chi_h(b)=c\hat f(T_h^{-1}(b^2))`$.

**Part 3.** Let $`\theta\gt 0`$ and $`\vartheta=\theta/c`$. The function $`\hat f`$ is positive, real analytic and not constant on $`(0,\infty)`$, and it tends to $`0`$ at $`0`$ and at $`\infty`$. So $`\{\hat f\ge\vartheta\}`$ is a compact subset of $`(0,\infty)`$ and a finite union of disjoint closed intervals $`[\alpha_i,\beta_i]`$ (possibly points, possibly none) with $`\hat f(\alpha_i)=\hat f(\beta_i)=\vartheta`$. By Part 2 the set of $`x=b^2`$ with $`\chi_h(b)\ge\theta`$ is the union of the disjoint intervals $`T_h([\alpha_i,\beta_i])`$. Since $`2\pi b\,db=\pi\,dx`$,

```math
\frac{\Sigma_h(\theta)}\pi=\sum_i\big(T_h(\beta_i)-T_h(\alpha_i)\big)=\sum_i\big(\beta_i-\alpha_i-h(\vartheta^2)+h(\vartheta^2)\big)=\sum_i(\beta_i-\alpha_i)=\frac{\Sigma_0(\theta)}\pi .
```

This holds for every $`\theta\gt 0`$ and every $`h\in\mathcal B`$. $`\square`$

## 9. The measures are different

Let $`h\ne h^*`$ in $`\mathcal B`$ and let $`n`$ be the smallest index with $`\eta:=h_n-h^*_n\neq0`$. A star marks the objects that belong to $`h^*`$, for example $`T_*`$, $`g_{2*}`$, $`\hat L_*`$, $`F_*`$, $`D_*=D_{h^*}`$. A prime is a derivative. All limits are along the positive real axis.

As $`u\to\infty`$, $`\hat f(u)=\frac\pi2u^{-1}(1+O(1/u))`$ and $`\hat f'(u)=-\frac\pi2u^{-2}(1+O(1/u))`$. Let $`u=T^{-1}(x)`$ and $`u_*=T_*^{-1}(x)`$. Then $`u-u_*=h(\hat f(u)^2)-h^*(\hat f(u_*)^2)`$. This equals $`(h-h^*)(\hat f(u)^2)+O(x^{-3})|u-u_*|`$, so

```math
u-u_*=\eta\,(\pi/2)^{2n}x^{-2n}(1+O(1/x)).
```

Since $`g_2(x)=\hat f(T^{-1}(x))/\sqrt x`$ for $`x\gt 0`$ (Section 8), the mean value theorem gives

```math
g_2(x)-g_{2*}(x)=-\eta\,(\pi/2)^{2n+1}x^{-2n-5/2}(1+O(1/x)).
```

By Lemma 5(c), $`\hat L(F)=\frac1{2\pi}\int_F^\infty g_2(x)(x-F)^{-1/2}dx`$ for $`F\gt 0`$. With $`\int_F^\infty x^{-2n-5/2}(x-F)^{-1/2}dx=F^{-2n-2}B(2n+2,\frac12)`$ this gives

```math
\hat L(F)-\hat L_*(F)=-\frac{\eta}{2\pi}\Big(\frac\pi2\Big)^{2n+1}B(2n+2,\tfrac12)\,F^{-2n-2}(1+O(1/F)).
```

Let $`\mathcal D(F)=\exp(-2c\hat L(F))`$, so $`D_h(t)=\mathcal D(F(t))`$ with $`F(t)=tD_h(t)`$, and $`D_*(t)=\mathcal D_*(F_*(t))`$ with $`F_*(t)=tD_*(t)`$. Then

```math
D_h(t)-D_*(t)=[\mathcal D-\mathcal D_*](F(t))+\big[\mathcal D_*(F(t))-\mathcal D_*(F_*(t))\big].
```

The derivative of $`\mathcal D_*`$ is $`O(F^{-2})`$ by Lemma 5(b), and $`F-F_*=t(D_h-D_*)`$. So the second bracket is $`O(1/t)|D_h-D_*|`$. Hence

```math
D_h(t)-D_*(t)=\frac{c\,\eta}\pi\Big(\frac\pi2\Big)^{2n+1}B(2n+2,\tfrac12)\,t^{-2n-2}(1+O(1/t)).
```

On the other hand $`D_h(t)-D_*(t)=-c\sum_{j\ge0}(-1)^j\big(m_j(\mu_h)-m_j(\mu_{h^*})\big)t^{-j-1}`$ for large $`t`$. Compare the coefficients. The moments agree for $`j\le2n`$, and the coefficient for $`j=2n+1`$ gives the formula in part 4 with $`h'=h^*`$. It is not zero, so $`\mu_h\ne\mu_{h^*}`$. For $`n=1`$, $`B(4,\frac12)=\frac{32}{35}`$ and the difference is $`\frac{4\pi^2}{35}\eta`$. $`\blacksquare`$

## 10. Remarks

**Relation to known results.** The proposers' note proves that data at two energies determine $`A`$ and $`\mu`$, and that one energy suffices for two measures with at most two atoms each. The Theorem is consistent with both. At another energy the ratio $`A/E`$ changes, and the two members no longer share the same cross section. Section 2 of the note shows that the first coefficients of the cross section fix $`m_1`$ and $`m_2`$ once $`c`$ is known, and part 4 shows this pattern. Formula (10) of the note with $`j=4`$ ties the change of $`m_4`$ to the change of $`m_3`$ at equal cross section. `verify.py` confirms this relation for two pairs. The equal-area shift itself is older. Section 2 of arXiv:0707.4465 uses the same shear for one-dimensional wells with equal periods.

**What part of the construction is special.** Only the square in $`h(\hat f^2)`$ is structural. An odd term such as $`\hat f^3`$ also preserves areas, but it is not real on $`(-1,0)`$, so the new potential would not be a mixture on a compact set away from zero. `verify.py` includes this as a control.

**The constants are not sharp.** They were chosen so that the estimates can be checked by hand. The numerical part of `verify.py` finds positive densities and equal areas also for $`c=10^{-3}`$, $`h(w)=3\cdot10^{-6}w`$. That is numerical evidence and not part of the Theorem.

**What stays open.** The measures here are absolutely continuous. The question allows them and prescribes no class of atomic measures. Whether one energy identifies measures with finitely many atoms, at least three in one of them, is not decided here.
