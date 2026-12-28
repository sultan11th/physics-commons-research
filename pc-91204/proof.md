# The least reverse bending selects one universal main field

## 0. Statement

Notation of the problem. $`R\ge1`$, $`k`$ is measurable on $`[0,1]`$ with $`|k|\le R`$ and $`\int k=1`$, $`\alpha=\int k_-`$, $`T(s)=\int_0^s k`$,
$`W(s)=\int_s^1 rk\,dr`$, and $`b_0\gt c\gt 0`$. Put $`\lambda=\frac{2}{3\sqrt{15}}`$, so $`\lambda^2/4=1/135`$. A design is feasible when $`F\le1`$.
$`a_R`$ is the infimum of $`\alpha`$ over feasible designs, and $`f_R(t)=k_+(s_R(t))/R`$.

**Theorem.** There is exactly one continuous positive function $`f_*`$ on $`[0,1]`$ such that every feasible sequence with $`R\to\infty`$ and
$`\alpha=a_R+o(1/R)`$ satisfies $`f_R\to f_*`$ in $`L^2(0,1)`$. There is $`t_*\in(0,1)`$ with $`f_*=1`$ on $`[0,t_*]`$ and $`f_*`$ strictly decreasing on
$`[t_*,1]`$. Moreover $`Ra_R\to d_*`$, and

```math
d_*\in[0.249134,0.249156],\quad t_*\in[0.704858,0.704934],\quad f_*(1)\in[0.159593,0.159612].
```

So the answer to the question is **yes**.

*Plan.* Sections 1 to 4 reduce the question to the minimizers of a limit problem. This reduction is due to X. Zhang and Z. Cui (the note attached
to the proposal of this problem). It is proved again here in full, with concave functions in place of their measures. Sections 5 to 9 are new. They
show that the limit problem has exactly one minimizer, that it has the stated shape, and they enclose its constants. The numerical parts are done by
`verify.py` in interval arithmetic with outward rounding, and each place where it is used is marked **[C1]** to **[C5]**.

Throughout, $`\|\cdot\|`$ is the norm of $`L^2(0,1)`$ and $`K(t,r)=1-\max(t,r)`$. For $`g\ge0`$ or $`g`$ integrable put

```math
Kg(t)=\int_0^1K(t,r)g(r)\,dr=\int_t^1\!\int_0^{r}g(s)\,ds\,dr .
```

The two forms agree by Fubini. $`K`$ is symmetric and $`\iint K=1/3`$.

## 1. Scaling and angle coordinates

Set $`x=Rs`$, $`h(x)=k(x/R)/R`$, $`\beta=Rb_0`$. Then $`|h|\le1`$ and $`\int_0^Rh\,dx=1`$. Put $`T=\int_0^xh`$, $`W=\int_x^Ryh(y)\,dy`$ (this is $`R`$ times the original
$`W`$), and

```math
D_h=\int h^2,\quad A_h=\int|h|^3T^2,\quad B_h=\int|h|^3(W+\beta c)^2 .
```

We have $`\int|k|^3\,ds=R^2\int|h|^3dx`$, $`\int k^2ds=R\int h^2dx`$, $`b_0T^2=\beta T^2/R`$, and the second square over $`b_0`$ is $`(W+\beta c)^2/(R\beta)`$. Hence
$`\lambda F=(\beta A_h+B_h/\beta)/D_h`$ and

```math
F\le1\iff J_h:=\beta A_h+B_h/\beta-\lambda D_h\le0. \tag{1}
```

Let $`p=1+\alpha=\int h_+`$ and $`x(t)=Rs_R(t)=\inf\{x:\int_0^xh_+\ge pt\}`$ for $`0\lt t\lt 1`$. Then $`\int_0^{x(t)}h_+=pt`$, $`x(\cdot)`$ is strictly increasing, and it pushes $`p\,dt`$
forward to $`h_+dx`$. So $`\int\varphi h_+dx=p\int_0^1\varphi(x(t))dt`$ for Borel $`\varphi\ge0`$. With $`f=f_R=h_+(x(\cdot))`$ we get $`0\lt f\le1`$ almost everywhere, since
$`h_+dx`$ does not charge $`\{h_+=0\}`$. Let

```math
X(t)=x(t)/p,\quad V(t)=\int_t^1X,\quad m=\int xh_-\,dx,\quad N(t)=\int_0^{x(t)}h_-,\quad L(t)=\int_0^{x(t)}yh_-\,dy .
```

At the point $`x(t)`$ the definition gives

```math
T=pt-N(t),\qquad W+\beta c=p^2V(t)-m+L(t)+\beta c, \tag{2}
```

with $`0\le N\le\alpha`$ and $`0\le L\le m\le R\alpha`$.

For $`0\lt t_1\lt t_2\lt 1`$ the set $`\{h_+\gt 0\}\cap(x(t_1),x(t_2))`$ has length $`p\int_{t_1}^{t_2}dt/f`$. Therefore

```math
X(t_2)-X(t_1)\ge\int_{t_1}^{t_2}\frac{dt}{f},\qquad X\ge0. \tag{3}
```

## 2. The limit problem

**Class $`\mathcal C`$.** Pairs $`(f,V)`$ where $`f`$ is measurable with $`0\lt f\le1`$ almost everywhere, and $`V:(0,1)\to[0,\infty)`$ is concave with $`X:=-V'`$ (left derivative)
satisfying (3) for all $`0\lt t_1\lt t_2\lt 1`$. Letting $`t_1\to0`$ gives $`X(t)\ge\int_0^t1/f`$. By Section 1 every design gives a member of $`\mathcal C`$.

For $`(f,V)\in\mathcal C`$ put $`M=V(0+)`$, which is finite because a concave function on $`(0,1)`$ is bounded above, and

```math
D=\int f,\quad Q=\int f^2,\quad A=\int t^2f^2,\quad B(d)=\int f^2(V-d)^2,\quad \Lambda(f,V,b,d)=bA+\frac{B(d)}b-\lambda D .
```

Let $`d_*`$ be the infimum of the $`d\in[0,\frac14]`$ for which some $`(f,V)\in\mathcal C`$ and $`b\gt 0`$ have $`\Lambda\le0`$. Call such $`(f,V,b,d)`$ *admissible*. Minimizing
over $`b`$ shows that $`\Lambda\le0`$ for some $`b`$ exactly when $`135\,A\,B(d)\le D^2`$.

**[C1]** An explicit step function with 100 equal bins and values in $`10^{-3}\mathbb Z`$, with $`V=K(1/f)`$, has $`135AB(d)\lt D^2`$ at $`d=0.2492`$ (exact rational
arithmetic). The inequality is strict and $`B(d)`$ is continuous in $`d`$, so $`d_*\lt \hat d:=0.2492`$.

**Lemma 1.** Let $`(f,V)\in\mathcal C`$.
(a) $`V\ge K(1/f)`$, and $`V-K(1/f)`$ is nonincreasing. (b) $`V(t)\ge(1-t)M`$ and $`V(t)\ge(1-t^2)/2`$. (c) $`MD\ge4/9`$.
(d) $`A\ge A_{\min}(D):=\frac43s^3-s^4`$ with $`s=1-\sqrt{1-D}`$. The function $`D/A_{\min}(D)`$ is nonincreasing on $`(0,1]`$.
(e) $`D^2\le\pi\sqrt{AY}`$ with $`Y=\int(1-t)^2f^2`$. (f) $`\int fV\ge1/3`$.
(g) If $`0\le d\le1/4`$ then $`\sqrt{B(d)}\ge\frac13-dD\ge\frac1{12}`$. (h) If $`0\le d\le 1/4`$ and $`135AB(d)\le D^2`$ then

```math
MD\le G_d(D):=\frac{\pi}{\sqrt{135}}\Bigl(1+\frac{d\sqrt D}{\frac13-dD}\Bigr).
```

*Proof.* (a) $`V(t)=V(1-)+\int_t^1X\ge\int_t^1\int_0^r1/f=K(1/f)(t)`$. The derivative of the difference is $`-(X-\int_0^t1/f)\le0`$.
(b) The first bound is concavity together with $`V(1-)\ge0`$. The second is (a) with $`1/f\ge1`$.
(c) By (a), $`M\ge\int(1-r)/f`$. Cauchy and Schwarz give $`\frac49=(\int\sqrt{1-r}\,dr)^2\le\int\frac{1-r}f\int f`$.
(d) Let $`\hat f=\min(1,s^2/t^2)`$. Then $`\int\hat f=2s-s^2=D`$ and $`\int t^2\hat f^2=\frac{s^3}3+s^4(\frac1s-1)=\frac43s^3-s^4`$. By convexity
$`\int t^2f^2\ge\int t^2\hat f^2+2\int t^2\hat f(f-\hat f)`$. For $`t\gt s`$ we have $`t^2\hat f=s^2`$. For $`t\le s`$ we have $`t^2\hat f=t^2\le s^2`$ and $`f-\hat f\le0`$. So the last integral is at least
$`s^2\int(f-\hat f)=0`$. Next, $`D/A_{\min}=(2-s)/(s^2(\frac43-s))`$ has logarithmic derivative
$`\frac{2/3}{(4/3-s)(2-s)}-\frac2s`$. It is $`\le0`$ exactly when $`s\le3(\frac43-s)(2-s)`$, that is $`3s^2-11s+8\ge0`$, that is $`(s-1)(3s-8)\ge0`$, which holds for $`s\le1`$.
(e) For $`a\gt 0`$, $`D^2\le\int\frac{dt}{at^2+(1-t)^2/a}\,(aA+Y/a)`$. The substitution $`y=t/(1-t)`$ turns the first integral into $`\int_0^\infty\frac{a\,dy}{a^2y^2+1}=\frac\pi2`$.
Take $`a=\sqrt{Y/A}`$.
(f) By (a) and symmetry of $`K`$, $`\int fV\ge\iint K(t,r)\frac{f(t)}{f(r)}=\frac12\iint K\bigl(\frac{f(t)}{f(r)}+\frac{f(r)}{f(t)}\bigr)\ge\iint K`$.
(g) $`\sqrt{B(d)}=\|f(V-d)\|\ge\int f(V-d)`$. Use (f) and $`D\le1`$.
(h) By (b), $`M\sqrt Y\le\|fV\|\le\sqrt{B(d)}+d\|f\|\le\sqrt{B(d)}+d\sqrt D`$. Multiply by $`\sqrt A`$, use (e) on the left, and (g) with $`\sqrt{AB(d)}\le D/\sqrt{135}`$ on the right:
$`\frac{MD^2}\pi\le\sqrt{AB(d)}\,\bigl(1+\frac{d\sqrt D}{\sqrt{B(d)}}\bigr)\le\frac D{\sqrt{135}}\bigl(1+\frac{d\sqrt D}{1/3-dD}\bigr)`$. $`\square`$

**Lemma 2 (compactness).** Let $`(f_n,V_n)\in\mathcal C`$ with $`\sup_nV_n(0+)\lt \infty`$. Then along a subsequence $`f_n\rightharpoonup f`$ weakly in $`L^2`$, $`V_n\to V`$ pointwise on $`(0,1)`$
and strongly in $`L^2`$, and $`(f,V)\in\mathcal C`$. If also $`d_n\to d`$, then $`tf_n\rightharpoonup tf`$ and $`f_n(V_n-d_n)\rightharpoonup f(V-d)`$ weakly in $`L^2`$.

*Proof.* $`V_n`$ is concave with values in $`[0,C]`$, so the $`V_n`$ are Lipschitz on compact subintervals with a common constant. Arzelà and Ascoli give a locally uniform limit $`V`$ that is concave with
values in $`[0,C]`$. Dominated convergence gives $`L^2`$ convergence. At every point where $`V`$ is differentiable the derivatives converge. So $`X\ge0`$ and
$`X(t_2)-X(t_1)\ge\limsup\int_{t_1}^{t_2}1/f_n`$ for almost all $`t_1\lt t_2`$. Let $`f`$ be a weak limit of $`f_n`$, so $`0\le f\le1`$. For $`q\ge1`$ let $`c_q=\min(1/f,q)`$ (with $`1/0=\infty`$).
From $`1/y\ge2c-c^2y`$ for $`y\gt 0`$ we get $`\int_{t_1}^{t_2}\frac1{f_n}\ge\int_{t_1}^{t_2}(2c_q-c_q^2f_n)\to\int_{t_1}^{t_2}(2c_q-c_q^2f)\ge\int_{t_1}^{t_2}c_q`$, because $`c_qf\le1`$. Let $`q\to\infty`$. Then
$`X(t_2)-X(t_1)\ge\int_{t_1}^{t_2}1/f`$ for almost all $`t_1\lt t_2`$, and by left limits for all. In particular $`f\gt 0`$ almost everywhere. For the last claim,
$`f_n(V_n-d_n)-f_n(V-d)\to0`$ strongly since $`0\le f_n\le1`$, and $`f_n(V-d)\rightharpoonup f(V-d)`$ since $`V-d`$ is bounded. $`\square`$

**Lemma 3 (existence).** If $`\Lambda(f,V,b,d)\le0`$ with $`d\le\hat d`$ then $`D\gt 0.379`$, and $`M,b,1/b`$ are bounded by absolute constants. The infimum $`d_*`$ is attained, and $`0.13\lt d_*\lt 0.2492`$.

*Proof.* $`\Lambda\le0`$ gives $`135AB(d)\le D^2`$. By Lemma 1(c),(h), $`\frac49\le G_d(D)\le G_{\hat d}(D)`$. The function $`G_{\hat d}`$ is increasing in $`D`$ and $`G_{\hat d}(0.379)\lt \frac49`$ **[C1]**, so $`D\gt 0.379`$ and
$`M\le G_{\hat d}(1)/0.379`$. From $`bA\le\lambda D`$ and Lemma 1(d), $`b`$ is bounded above. From $`B(d)/b\le\lambda D`$ and $`B(d)\ge1/144`$, $`b`$ is bounded below. Take admissible $`(f_n,V_n,b_n,d_n)`$ with $`d_n\downarrow d_*`$ and
$`d_n\le\hat d`$. This is possible as $`d_*\lt \hat d`$. By Lemma 2 and weak lower semicontinuity of the norm a subsequence has a limit with $`D_n\to D`$, $`A\le\liminf A_n`$, $`B(d_*)\le\liminf B_n(d_n)`$, hence $`\Lambda\le0`$ at $`d_*`$.
For the lower bound use $`D\le1`$ in (h): $`\frac49\le\frac\pi{\sqrt{135}}\cdot\frac{1/3}{1/3-d_*}`$, so $`d_*\ge\frac13-\frac{3\pi}{4\sqrt{135}}\gt 0.13`$ **[C1]**. $`\square`$

A **minimizer** is $`(f,V,b)`$ with $`(f,V,b,d_*)`$ admissible.

## 3. Properties of minimizers

**Lemma 4.** (a) If $`(f,V,b,d)`$ is admissible, then $`\int f^2(V-d)\gt 0`$. (b) Every minimizer has $`\Lambda=0`$ and

```math
bA=\frac{B(d_*)}b=\frac{\lambda D}2,\qquad 135\,A\,B(d_*)=D^2. \tag{4}
```

*Proof.* (a) By Lemma 1(b), $`V-d\ge\frac12-d-\frac{t^2}2\ge\frac14-\frac{t^2}2`$, so

```math
\int f^2(V-d)\ge(\tfrac12-d)Q-\tfrac12A\ge\tfrac14Q-\tfrac12A. \tag{5}
```

Suppose $`A\ge Q/2`$. Then $`135AB(d)\le D^2\le Q\le2A`$ gives $`\sqrt{B(d)}\le\sqrt{2/135}`$. By Lemma 1(g), $`D\ge4(\frac13-\sqrt{2/135})\gt 0.846`$. Then $`A\ge Q/2\ge D^2/2\gt 0.357\gt \frac13`$. But $`A\le\int t^2=\frac13`$. So $`A\lt Q/2`$ and (5) is positive.
(b) If $`\Lambda\lt 0`$, or if $`\Lambda=0`$ and $`b\ne\sqrt{B(d_*)/A}`$, then $`\Lambda\lt 0`$ for a suitable $`b`$. By continuity in $`d`$, $`\Lambda\le0`$ still holds for some $`d\lt d_*`$, and $`d_*\gt 0`$. This contradicts the definition of $`d_*`$. So $`\Lambda=0`$ and
$`b=\sqrt{B(d_*)/A}`$, which is (4). $`\square`$

**Lemma 5.** Let $`(f,V,b)`$ be a minimizer. Then $`V=K(1/f)`$. With $`z=V-d_*`$ and $`P=K(f^2z)`$ we have $`\int_0^rf^2z\gt 0`$ for $`0\lt r\le1`$. Hence $`P\gt 0`$ on $`[0,1)`$ and $`P`$ is strictly decreasing.

*Proof.* Let $`U=K(1/f)`$ and $`g=V-U`$, nonnegative and nonincreasing by Lemma 1(a). For $`0\lt \varepsilon\lt 1`$, $`(f,V-\varepsilon g)\in\mathcal C`$, since its $`X`$ is $`(1-\varepsilon)X+\varepsilon\int_0^t1/f`$. Its value of $`B(d_*)`$ is
$`B(d_*)-2\varepsilon\int f^2zg+O(\varepsilon^2)`$. The functions $`z`$ and $`g`$ are nonincreasing. Chebyshev's inequality with the probability weight $`f^2/Q`$ gives $`\int f^2zg\ge\frac1Q\int f^2z\int f^2g`$. If $`g\not\equiv0`$, this is
positive by Lemma 4(a), $`B`$ becomes smaller, and $`135AB\lt D^2`$ contradicts (4). So $`g=0`$.
Since $`X\ge t`$, $`z`$ is strictly decreasing. Let $`I(r)=\int_0^rf^2z`$. If $`I(r)\le0`$ for some $`r\in(0,1)`$, then $`z\lt 0`$ somewhere on $`(0,r)`$, so $`z\lt 0`$ on $`[r,1)`$ and $`I(1)\le I(r)\le0`$, against Lemma 4(a). Finally $`P(t)=\int_t^1I(r)\,dr`$. $`\square`$

**Lemma 6 (stationary system).** Let $`(f,V,b)`$ be a minimizer. Then $`f`$ has a continuous positive representative on $`[0,1]`$, $`z`$ and $`P`$ extend to $`C^1`$ functions on $`[0,1]`$ with absolutely continuous derivatives, and

```math
z''=-1/f,\ z'(0)=0,\ z(1)=-d_*,\qquad P''=-f^2z,\ P'(0)=0,\ P(1)=0, \tag{6}
```

```math
f(t)=\Phi(t,z(t),P(t),b), \tag{7}
```

where, for $`b\gt 0`$ and $`P\ge0`$, $`\Phi(t,z,P,b)=1`$ if $`S:=2(b^2t^2+z^2)-\lambda b-2P\le0`$, and otherwise $`\Phi`$ is the unique positive root $`\varphi`$ of

```math
2(b^2t^2+z^2)\varphi^3-\lambda b\,\varphi^2-2P=0. \tag{8}
```

*Proof.* *The root.* Let $`a=b^2t^2+z^2`$. If $`a\gt 0`$, the function $`2a\varphi-\lambda b-2P/\varphi^2`$ is strictly increasing in $`\varphi\gt 0`$. It tends to $`+\infty`$ for $`\varphi\to\infty`$, and near $`0`$ it is negative. So (8) has exactly one positive root, and the root is
less than 1 exactly when $`S\gt 0`$. (If $`a=0`$ then $`S\lt 0`$.)
*Variation.* Fix $`\delta\in(0,1/2)`$ and a bounded $`\psi`$ that vanishes outside $`\{\delta\le f\le1-\delta\}`$. For small $`|\varepsilon|`$, $`f_\varepsilon=f+\varepsilon\psi`$ and $`V_\varepsilon=K(1/f_\varepsilon)`$ form a member of $`\mathcal C`$, and
$`1/f_\varepsilon=1/f-\varepsilon\psi/f^2+O(\varepsilon^2)`$ uniformly. By minimality $`\Lambda(f_\varepsilon,V_\varepsilon,b,d_*)\ge0`$, since otherwise Lemma 4(b) fails. At $`\varepsilon=0`$ it is zero. So the derivative at $`\varepsilon=0`$ is zero. By the symmetry of $`K`$ it equals

```math
\int\psi\Bigl[2bt^2f+\frac{2fz^2}b-\lambda-\frac{2P}{bf^2}\Bigr]dt .
```

So the bracket vanishes almost everywhere on $`\{f\lt 1\}`$ (let $`\delta\to0`$), and multiplying by $`bf^2`$ gives (8) with root $`f\lt 1`$, hence $`S\gt 0`$. For bounded $`\psi\le0`$ that vanishes outside $`\{f=1\}`$ the same computation for $`\varepsilon\ge0`$ gives a one-sided derivative $`\ge0`$. So
the bracket is $`\le0`$ almost everywhere on $`\{f=1\}`$, that is $`S\le0`$. This is (7) almost everywhere.
*Regularity.* $`z`$ is bounded on $`(0,1)`$ and $`\Phi\ge\min(1,\frac{\lambda b}{2a})`$, so $`f`$ is bounded below by a positive constant. Then $`1/f`$ and $`f^2z`$ are bounded, and (6) follows from $`V=K(1/f)`$ and $`P=K(f^2z)`$. At $`t=0`$, $`z(0)=M-d_*\ge\frac12-\frac14\gt 0`$. So $`a\gt 0`$ on $`[0,1]`$,
$`\Phi`$ is continuous along the trajectory, and the right side of (7) is a continuous positive representative. $`\square`$

From now on $`f`$ is this representative. A minimizer is determined by the three numbers $`z_0=z(0)`$, $`P_0=P(0)`$, $`b`$ (this follows from uniqueness for the initial value problem, see Section 7).

## 4. From designs to minimizers

**Proposition A (lower bound and convergence).** Take feasible designs with $`R\to\infty`$ and $`R\alpha\le\frac14`$. Then a subsequence has $`f_R\rightharpoonup f`$, $`V_R\to V`$, $`\beta\to b\gt 0`$, $`m\to d`$ with $`(f,V,b,d)`$ admissible and $`d_*\le d\le\liminf R\alpha`$. If $`R\alpha\to d_*`$, then
$`(f,V,b)`$ is a minimizer and $`f_R\to f`$ strongly in $`L^2`$ along this subsequence.

*Proof.* First pass to a subsequence along which $`R\alpha`$ tends to its lower limit. Write $`D,Q,A,Y,M`$ for the quantities of $`(f_R,V_R)`$ and $`D_+=\int h_+^2=pD`$. Note $`\alpha\le\frac1{4R}`$, $`m\le R\alpha\le\frac14`$, and that $`\int h_+^3\,\varphi(x)\,dx=p\int f^2\varphi(x(t))dt`$. The triangle inequality and (2) give

```math
p^{3/2}\sqrt A\le\sqrt{A_h}+\alpha\sqrt{D_+},\qquad p^{5/2}M\sqrt Y\le p^{5/2}\|fV\|\le\sqrt{B_h}+m\sqrt{D_+}, \tag{9}
```

the second because $`0\le p^2V\le|W+\beta c|+m`$. Also

```math
\sqrt{B_h}\ge\sqrt p\int f(p^2V-m)\,dt\ge\frac{p^2}3-mD\ge\frac1{12}. \tag{10}
```

By Cauchy and Schwarz on a set of length at most $`R`$, $`D_+\ge p^2/R\ge4\alpha`$. Hence $`D_h\le D_++\alpha\le\frac54D_+`$. For $`t\ge\frac12`$ we have $`pt-N\ge\frac12-\alpha\ge\frac14`$. The part of $`h_+`$ beyond $`x(1/2)`$ has integral $`p/2`$ on a set of length at most $`R`$, so Hölder gives
$`A_h\ge\frac1{16}(p/2)^3R^{-2}\ge\frac1{128R^2}`$.

*$`D`$ stays away from zero.* Suppose $`D\to0`$ along a subsequence. By (1), $`\sqrt{A_hB_h}\le\frac\lambda2D_h\le\frac54\frac{pD}{\sqrt{135}}`$. With (10), $`\sqrt{A_h}=O(D)`$. So $`1/R=O(D)`$, and $`\sqrt{B_h}=O(RD)`$. Multiply the two estimates in (9) and use Lemma 1(e),(c):

```math
\frac49\cdot\frac{p^4D}\pi\le p^4M\sqrt{AY}\le\sqrt{A_hB_h}+m\sqrt{D_+A_h}+\alpha\sqrt{D_+B_h}+\alpha mD_+\le\frac54\frac{pD}{\sqrt{135}}+O(D^{3/2}),
```

where $`\alpha\sqrt{D_+B_h}=O(\alpha R\,D^{3/2})`$ and $`\alpha R\le\frac14`$. Dividing by $`D`$ gives $`\frac4{9\pi}\le\frac5{4\sqrt{135}}`$ in the limit. But $`\frac4{9\pi}\gt 0.141`$ and $`\frac5{4\sqrt{135}}\lt 0.108`$. This is a contradiction.

*Bounds.* So $`D\ge\delta\gt 0`$ for large $`R`$. By Lemma 1(d) $`A`$ is bounded below, and the same lemma for $`t\mapsto f(1-t)`$ bounds $`Y`$ below. Since $`\alpha\to0`$, (9) bounds $`A_h`$ below, and (10) bounds $`B_h`$ below. Also $`D_h\le p+\alpha`$ is bounded. Now (1) bounds $`\beta`$ above and below by
positive constants, and $`B_h`$ above. Then (9) bounds $`M`$ above.

*Limit.* By Lemma 2 pass to a subsequence with $`f_R\rightharpoonup f`$, $`V_R\to V`$, $`(f,V)\in\mathcal C`$, $`\beta\to b\gt 0`$, $`m\to d\in[0,\frac14]`$. We have $`p\to1`$ and $`N\le\alpha\to0`$. Since $`c\lt b_0=\beta/R`$, $`\beta c\to0`$. Finally $`0\le L\le\frac14`$ and $`\int_0^1L\,dt\le\int_0^1\alpha x(t)dt=\alpha p\int_0^1X\le\alpha pM\to0`$, so $`L\to0`$ in $`L^2`$. Hence
$`f_R(pt-N)\rightharpoonup tf`$ and $`f_R(p^2V_R-m+L+\beta c)\rightharpoonup f(V-d)`$. These are the positive field parts of $`A_h`$ and $`B_h`$ up to the factor $`p`$. The reverse field contributes nonnegative amounts to $`A_h,B_h`$ and at most $`\alpha`$ to $`D_h`$. So
$`A\le\liminf A_h`$, $`B(d)\le\liminf B_h`$, $`D_h\to\int f`$, and $`\Lambda(f,V,b,d)\le\liminf J_h\le0`$. Thus $`(f,V,b,d)`$ is admissible and $`d_*\le d\le\liminf R\alpha`$.

*Strong convergence.* If $`R\alpha\to d_*`$ then $`d=d_*`$ and $`\Lambda(f,V,b,d_*)=0`$ by Lemma 4(b). So $`bA+B(d_*)/b=\lambda\int f\ge\limsup(\beta A_h+B_h/\beta)`$, while each of the two terms has liminf at least its limit value. Hence $`A_h\to A(f)`$. Therefore
$`\limsup\|tf_R\|^2\le\limsup A_h=\|tf\|^2`$. With weak convergence this gives $`tf_R\to tf`$ strongly. On $`[0,\varepsilon]`$ we have $`\int|f_R-f|^2\le\varepsilon`$. So $`f_R\to f`$ in $`L^2`$. $`\square`$

**Proposition B (recovery).** $`\limsup Ra_R\le d_*`$.

*Proof.* Let $`(f,V,b)`$ be a minimizer. By Lemma 6, $`f`$ is bounded below. By Lemma 4(a) the derivative of $`B(d)`$ at $`d_*`$ is $`-2\int f^2z\lt 0`$. So $`\Lambda(f,V,b,d)\lt 0`$ for every $`d\gt d_*`$ close to $`d_*`$. Fix such a $`d\lt \frac14`$. For large $`R`$ set $`\alpha=d/R`$, $`p=1+\alpha`$,
$`x(t)=p\int_0^tdr/f`$ for $`0\le t\le1`$, $`h(x(t))=f(t)`$ on $`[0,x(1)]`$, $`h=-\frac12`$ on $`[R-2\alpha,R]`$, $`h=0`$ elsewhere, $`\beta=b`$ and $`c=R^{-3}`$. Then $`\int h_+=\int f\cdot\frac pf\,dt=p`$, $`\int h_-=\alpha`$, $`\int h=1`$, $`|h|\le1`$, and $`b_0=b/R\gt c\gt 0`$ for large $`R`$. Also
$`m=\alpha(R-\alpha)\to d`$. On the positive part $`T=pt`$ and $`W+\beta c=p^2V-m+\beta c`$, with $`V=K(1/f)`$. On the reverse part $`|T|\le p`$ and $`|W|\le m`$ on a length $`2\alpha\to0`$. So $`J_h\to\Lambda(f,V,b,d)\lt 0`$. The design is feasible for large $`R`$, and $`Ra_R\le d`$. Let $`d\downarrow d_*`$. $`\square`$

**Corollary C.** $`Ra_R\to d_*`$. If the limit problem has exactly one minimizer $`(f_*,V_*,b_*)`$, then every feasible sequence with $`R\to\infty`$ and $`\alpha=a_R+o(1/R)`$ has $`f_R\to f_*`$ in $`L^2(0,1)`$.

*Proof.* If $`\liminf Ra_R\lt d_*`$, there is a feasible sequence with $`\lim R\alpha\lt d_*\lt \frac14`$, against Proposition A. With Proposition B, $`Ra_R\to d_*`$. Under the hypothesis on $`\alpha`$, $`R\alpha\to d_*\lt \frac14`$. By Proposition A every subsequence has a further subsequence with $`f_R\to f_*`$. So
the whole sequence converges. $`\square`$

It remains to prove that there is one minimizer and that it has the stated shape.

## 5. A priori region for the three parameters

**Lemma 7.** Let a minimizer have parameters $`z_0`$, $`q=P_0/z_0`$, $`b`$ and let $`D=\int f`$. Then with $`\hat d=0.2492`$, $`\check d=0.13`$:
(a) $`z_0+\check d\le M\le z_0+\hat d`$, $`M\ge\frac12`$, $`\frac4{9M}\le D\le\min(1,G_{\hat d}(D)/M)`$.
(b) $`\frac{2(1/3-\hat dD)^2}{\lambda D}\le b\le\frac{\lambda D}{2A_{\min}(D)}`$, and both bounds are nonincreasing in $`D`$.
(c) $`P_0\ge\frac1{8M^2}\Bigl(\frac12-\hat d-\frac1{270(1/3-\hat dD)^2}\Bigr)`$. (d) $`0\lt q\le\frac12`$.

*Proof.* (a) $`M=z_0+d_*`$, Lemma 1(b),(c),(h) and monotonicity of $`G_d`$ in $`d`$.
(b) By (4), $`b=\lambda D/(2A)=2B(d_*)/(\lambda D)`$. Use Lemma 1(d),(g).
(c) $`P_0=\int(1-r)f^2z\,dr`$. Both $`1-r`$ and $`z`$ are nonincreasing, so by Chebyshev $`P_0\ge\int(1-r)f^2\cdot\frac1Q\int f^2z`$. Hölder with exponents $`3`$ and $`\frac32`$ gives
$`\frac12=\int(1-r)\le\bigl(\int(1-r)f^2\bigr)^{1/3}\bigl(\int\frac{1-r}f\bigr)^{2/3}`$. As $`M=\int\frac{1-r}f`$, the first factor is at least $`\frac1{8M^2}`$. By (5), $`\frac1Q\int f^2z\ge\frac12-\hat d-\frac A{2Q}`$, and by (4) and $`D^2\le Q`$, $`\frac AQ\le\frac1{135B(d_*)}\le\frac1{135(1/3-\hat dD)^2}`$. If the bracket in (c) is negative the claim is trivial since $`P_0\gt 0`$.
(d) $`P_0\le z_0\int(1-r)dr`$, as $`f\le1`$ and $`z\le z_0`$. $`\square`$

**Lemma 8.** Every minimizer has $`(z_0,q,b)\in\mathcal B:=[0.25,1.05]\times[0,0.5]\times[0.14,3.1]`$.

*Proof.* **[C1]** checks, with outward rounding, that $`M\le G_{\hat d}(D)/D\lt 1.18`$ for all $`D\in[0.379,1]`$ (cell by cell, by monotonicity of $`G_{\hat d}`$), so $`z_0\le1.05`$. $`z_0\ge\frac12-\hat d\gt 0.25`$. By Lemma 7(b) and $`D\ge0.379`$, $`b\le3.1`$. Since $`A\le\frac13`$ and $`\sqrt B\ge\frac13-\hat d`$,
$`b=\sqrt{B/A}\ge\sqrt3(\frac13-\hat d)\gt 0.14`$. $`\square`$

## 6. Exclusion outside a small cube

**Lemma 9 (root map).** Let $`\Phi`$ be as in Lemma 6. It is nonincreasing in $`t\ge0`$ and in $`z^2`$, and nondecreasing in $`P`$. For fixed $`(t,z,P)`$ it is quasi-concave in $`b`$. If $`a\gt 0`$ and $`\varphi`$ denotes the positive root of (8), then $`4t^2b\varphi\lt \lambda`$ at $`b=b_2`$ implies
$`\varphi(b)\le\varphi(b_2)`$ for $`b\le b_2`$, and $`4t^2b\varphi\gt \lambda`$ at $`b=b_1`$ implies $`\varphi(b)\le\varphi(b_1)`$ for $`b\ge b_1`$. For $`0\lt g\le1`$, $`\Phi\ge g`$ if and only if $`2ag^3-\lambda bg^2-2P\le0`$.

*Proof.* Let $`\Gamma(\varphi,b)=2(b^2t^2+z^2)\varphi^3-\lambda b\varphi^2-2P`$. It is negative on $`(0,\varphi(b))`$ and positive beyond the root (see the proof of Lemma 6). This gives the last statement, and the monotonicity follows from that of $`\Gamma`$ in $`t,z^2,P`$. For fixed $`\varphi`$, $`\Gamma`$ is a convex function of $`b`$, so
$`\{b:\varphi(b)\ge g\}=\{b:\Gamma(g,b)\le0\}`$ is an interval. This is quasi-concavity, and it passes to $`\Phi=\min(1,\varphi)`$. We have $`\partial_b\Gamma=\varphi^2(4bt^2\varphi-\lambda)`$ and $`\partial_\varphi\Gamma\gt 0`$ at the root. So $`\varphi'(b_2)\gt 0`$ in the first case. A quasi-concave function with a positive derivative at
$`b_2`$ is at most $`\varphi(b_2)`$ to the left of $`b_2`$. The second case is the mirror image. $`\square`$

**Lemma 10 (one step).** Let $`[t,u]\subset[0,1]`$ with $`h=u-t`$, and $`v=1-u`$. For a minimizer:
(a) On $`[t,u]`$, $`-\hat d\le z(s)\le z(t)`$, $`0\le P(s)\le P(t)`$, $`z'\le0`$, $`P'\le0`$. If $`f\ge f_0\gt 0`$ on $`[t,u]`$ then $`z(s)\ge z(t)+hz'(t)-\frac{h^2}{2f_0}`$. Moreover $`P(s)\ge P(t)+hP'(t)-\frac{h^2}2\max(z(t),0)`$.
(b) If $`\frac1f\in[g]`$ and $`f^2z\in[G]`$ on $`[t,u]`$ for intervals $`[g],[G]`$, then $`z(u)\in z(t)+hz'(t)-\frac{h^2}2[g]`$, $`z'(u)\in z'(t)-h[g]`$, $`P(u)\in P(t)+hP'(t)-\frac{h^2}2[G]`$, $`P'(u)\in P'(t)-h[G]`$.
(c) If $`v\gt 0`$: $`z'(u)\ge\frac{v^2/2-\hat d-z(u)}v`$, and $`-\frac{P(u)}v-\frac{\hat dv}2\le P'(u)\le\frac{\max(z(u),0)v}2-\frac{P(u)}v`$.
(d) $`b\int_0^ut^2f^2\le\frac\lambda2\bigl(\int_0^uf+v\bigr)`$ and $`\int_0^uz^2f^2\le\frac{\lambda b}2\bigl(\int_0^uf+v\bigr)`$. For $`u=1`$, $`v=0`$ both are equalities. Also $`P(1)=0`$ and $`-\hat d\le z(1)\le-\check d`$.

*Proof.* $`z`$ is decreasing with $`z(1)=-d_*`$, $`P`$ is decreasing with $`P(1)=0`$ (Lemmas 5, 6), and $`0.13\lt d_*\le0.2492`$. The rest of (a) and (b) is Taylor's formula with integral remainder and $`0\lt f\le1`$, where $`z'(t)\le0`$ and $`P'(t)\le0`$ allow $`s-t`$ to be replaced by $`h`$.
(c) $`-\hat d\le z(1)=z(u)+vz'(u)-\int_u^1\frac{1-r}f\,dr\le z(u)+vz'(u)-\frac{v^2}2`$. Similarly $`0=P(1)=P(u)+vP'(u)-\int_u^1(1-r)f^2z\,dr`$, where $`-\hat d\le f^2z\le\max(z(u),0)`$ on $`[u,1]`$.
(d) is (4) with $`\int_u^1f\le v`$. $`\square`$

**Exclusion procedure.** Take a box of parameters. Suppose a minimizer has its parameters in the box. Start with the intervals of $`z_0`$, $`P_0=qz_0`$, $`z'(0)=P'(0)=0`$ and divide $`[0,1]`$ into $`n=2^j`$ steps. On each step Lemma 10(a) and Lemma 9 give ranges of $`z,P,f`$ (first with the crude bound
$`f\ge\min(1,\frac{\lambda b}{2(b^2u^2+\max z^2)})`$, then twice with the improved range). Lemma 10(b) gives the intervals at $`u`$, and Lemma 10(c) and $`z\ge-\hat d`$, $`P\ge0`$, $`P'\le0`$ may be used to shrink them. If an interval becomes empty, or an inequality of Lemma 10(d) is impossible, there is no such
minimizer. All operations are rounded outward. A lower or upper bound for a root is accepted only after the sign of the cubic at that number has been verified in interval arithmetic (last statement of Lemma 9). An upper bound over a range of $`b`$ uses the two derivative criteria of Lemma 9, and if neither is verified it uses the
root for the smallest $`b`$ in $`a`$ and the largest $`b`$ in $`\lambda b`$.

Let $`\mathcal Q`$ be the cube of radius $`0.005`$ around $`(0.26693926,\,0.34958235,\,0.37270626)`$ in the coordinates $`(z_0,q,b)`$.
Its end points are the double precision numbers that the checker computes for centre minus $`0.005`$ and centre plus $`0.005`$. They differ from the decimal values only by rounding (less than $`10^{-15}`$). The checker uses the same numbers in [C2], [C3] and [C4], so $`\mathcal Q`$ is one and the
same set in Sections 6 to 9. In the same way the decimals that bound $`\mathcal B`$, the centre, and the clamp level $`0.3`$ of Section 7 stand for the double precision numbers used by the checker.

**[C2]** The file `exclusion_tree.txt` describes a subdivision of $`\mathcal B`$ by repeated halving into 9107 boxes. The checker decodes it, so the boxes cover $`\mathcal B`$ by construction. For 273 boxes one of the relations of Lemma 7 fails for every point. 39 boxes lie in $`\mathcal Q`$. For each of the other 8795
boxes the exclusion procedure ends with a contradiction. Consequently:

**Proposition D.** Every minimizer has $`(z_0,q,b)\in\mathcal Q`$.

## 7. At most one minimizer in the cube

**Clamped system.** For $`p=(z_0,q,b)\in\mathcal Q`$ let $`\zeta(z)=\max(-0.3,\min(z,0.3))`$, $`P_+=\max(P,0)`$, and consider

```math
z''=-\frac1f,\quad P''=-f^2\zeta(z),\quad f=\Phi(t,\zeta(z),P_+,b),\qquad z(0)=z_0,\ z'(0)=0,\ P(0)=qz_0,\ P'(0)=0 .
```

**Lemma 11.** The clamped system has exactly one solution on $`[0,1]`$ for every $`p\in\mathcal Q`$. If a minimizer has parameters $`p\in\mathcal Q`$, then its $`(z,P,f)`$ is this solution.

*Proof.* Where $`\Phi\lt 1`$ it equals $`\varphi`$, and by (8)

```math
\Gamma_\varphi=6a\varphi^2-2\lambda b\varphi=\lambda b\,\varphi+\frac{6P_+}{\varphi}\ \ge\lambda b\,\varphi\gt 0 . \tag{11}
```

The arguments $`\zeta(z)`$ and $`b`$ are bounded and $`b\ge0.36`$. So $`\Phi`$ is bounded below by a positive constant, and by the implicit function theorem the derivatives of $`\varphi`$ in $`z,P,b`$ are bounded where $`\Phi\lt 1`$. $`\Phi`$ is continuous, so it is Lipschitz in $`(z,P,b)`$, uniformly in $`t`$. The right sides are Lipschitz and bounded by a linear function, which gives global existence and uniqueness. A
minimizer satisfies (6), (7) with $`P\ge0`$ and $`-0.2492\le z\le z_0\lt 0.3`$, so the clamps are inactive. $`\square`$

For $`p\in\mathcal Q`$ let $`\mathcal A=\int t^2f^2`$, $`\mathcal B_2=\int z^2f^2`$, $`\mathcal D=\int f`$ along the clamped solution, and

```math
r(p)=\Bigl(P(1),\ b\mathcal A-\tfrac\lambda2\mathcal D,\ \tfrac{\mathcal B_2}b-\tfrac\lambda2\mathcal D\Bigr).
```

By (4), (6) and Lemma 11, $`r(p)=0`$ if $`p`$ belongs to a minimizer.

**Lemma 12 (differences).** Let $`\mathcal Q'\subset\mathcal Q`$ be a box and suppose that on each step the enclosures of the clamped solutions for all $`p\in\mathcal Q'`$ satisfy $`|z|\lt 0.3`$. For $`p,p'\in\mathcal Q'`$ there is a real matrix $`J`$ with $`r(p')-r(p)=J(p'-p)`$, and $`J`$ lies in the interval matrix $`[J](\mathcal Q')`$ that `variational` computes.

*Proof.* Write $`\Delta`$ for differences between the solutions of $`p'`$ and $`p`$. Fix $`t`$. On the straight segment between $`(z,P,b)`$ and $`(z',P',b')`$ the function $`\Phi(t,\cdot,(\cdot)_+,\cdot)`$ is Lipschitz, so it is absolutely continuous along the segment. We compute its derivative there.
Let $`y_\theta=(z_\theta,P_\theta,b_\theta)`$, $`0\le\theta\le1`$, be the affine parametrization of the segment, let $`S_\theta`$ be the value of $`S`$ at $`(z_\theta,(P_\theta)_+,b_\theta)`$, and let $`g(\theta)=\Phi(t,z_\theta,(P_\theta)_+,b_\theta)`$.

*Where $`S_\theta\gt 0`$.* This set of $`\theta`$ is open and $`g=\varphi(t,z_\theta,(P_\theta)_+,b_\theta)`$ on it. By (11) and the implicit function theorem $`\varphi`$ is $`C^1`$ in a neighbourhood of each such argument, also at $`P=0`$. As $`P_\theta`$ is affine, $`(P_\theta)_+`$ is differentiable except for at most one $`\theta`$, with derivative
$`\mathbf 1_{\{P_\theta\gt 0\}}\Delta P`$. So the chain rule gives $`g'=\varphi_z\Delta z+\mathbf 1_{\{P_\theta\gt 0\}}\varphi_P\Delta P+\varphi_b\Delta b`$ for all but at most one $`\theta`$.

*Where $`S_\theta\le0`$.* This set is closed and $`g=1`$ on it. All but countably many of its points are accumulation points of the set. At such a point, if $`g`$ is differentiable, the difference quotients along the set are $`0`$, so $`g'=0`$. The Lipschitz function $`g`$ is differentiable almost everywhere.

Put $`\chi=\mathbf 1_{\{S_\theta\gt 0\}}`$ and integrate $`g'`$ over $`[0,1]`$. This gives

```math
\Delta f=\xi_z\Delta z+\xi_P\Delta P+\xi_b\Delta b,\qquad
\xi_z=\int_0^1\chi\varphi_z\,d\theta,\quad \xi_P=\int_0^1\chi\mathbf 1_{\{P_\theta\gt 0\}}\varphi_P\,d\theta,\quad \xi_b=\int_0^1\chi\varphi_b\,d\theta .
```

*Measurability.* $`(t,\theta)\mapsto y_\theta(t)`$ is continuous, since both solutions are continuous in $`t`$. So $`\{S_\theta(t)\gt 0\}`$ is open and $`\{P_\theta(t)\gt 0\}`$ is open in $`(t,\theta)`$, and $`\varphi_z,\varphi_P,\varphi_b`$ are continuous and bounded on the first set. The three integrands are bounded Borel functions of $`(t,\theta)`$. By
Fubini's theorem $`\xi_z,\xi_P,\xi_b`$ are bounded Borel functions of $`t`$. Each coefficient lies in the convex hull of $`0`$ and the range of

```math
\varphi_z=\frac{-4z\varphi^3}{\Gamma_\varphi},\qquad\varphi_P=\frac2{\Gamma_\varphi},\qquad\varphi_b=\frac{\lambda\varphi^2-4bt^2\varphi^3}{\Gamma_\varphi}\qquad(\Gamma_\varphi\text{ from (11)})
```

over the (convex) box of enclosures. If $`S\le0`$ on the whole box, all coefficients are $`0`$. If $`S\gt 0`$ and $`P\ge0`$ on the whole box, the value $`0`$ need not be added. Furthermore

```math
\Delta z''=\frac{\Delta f}{ff'},\qquad\Delta P''=-(f')^2\Delta z-z(f+f')\Delta f ,
```

with $`\Delta z(0)=\Delta z_0`$, $`\Delta P(0)=q'\Delta z_0+z_0\Delta q`$ and zero initial derivatives (here $`f'`$ is the value of the second solution, not a derivative). This is a linear system with bounded measurable coefficients. Its solution is $`\sum_kU_k(t)\Delta p_k`$, where $`U_k`$ solves the system for the $`k`$-th unit vector. In the
same way $`\Delta\mathcal A=\int t^2(f+f')\Delta f`$, $`\Delta\mathcal B_2=\int(f'^2(z+z')\Delta z+z^2(f+f')\Delta f)`$, $`\Delta\mathcal D=\int\Delta f`$, and
$`\Delta(b\mathcal A)=b'\Delta\mathcal A+\mathcal A\Delta b`$, $`\Delta(\mathcal B_2/b)=\Delta\mathcal B_2/b'-\mathcal B_2\Delta b/(bb')`$. This defines $`J`$.

*Enclosure.* On a step, the range of $`z`$ uses $`f\ge\min(1,\lambda b/(2(b^2u^2+0.09)))`$, valid for the clamped system without any assumption, and is then improved as in Section 6 with Taylor's formula. The checker verifies $`|z|\lt 0.3`$ on every step, so the clamp is inactive. The range of $`U_k`$ on a step is found from a guess
$`[\text{guess}]`$ around the interval at the left node. Let $`\mathcal N`$ be the image of the guess under Taylor's formula with all coefficients in their intervals. The checker verifies that $`\mathcal N`$ lies in the interior of the guess. Then the solution cannot leave the guess during the step. At a first exit time the solution would still lie in $`\mathcal N`$, which is in the interior. So
$`\mathcal N`$ encloses it, and the step can be repeated from $`\mathcal N`$. Taylor's formula then gives the interval at the right node. $`\square`$

**[C3]** Let $`J_0^{-1}`$ be the fixed matrix `JINV0`. $`\mathcal Q`$ is divided into $`10^3`$ equal boxes $`\mathcal Q_i`$, with 1024 steps each. The checker computes a nonnegative matrix $`H`$ with $`|J_0^{-1}J-1|\le H`$ entrywise for all $`J\in[J](\mathcal Q_i)`$ and all $`i`$, and a vector $`v\gt 0`$ with
$`(Hv)_i\le0.8202\,v_i`$ for $`i=1,2,3`$.

**Proposition E.** $`r`$ is injective on $`\mathcal Q`$. Hence there is exactly one minimizer.

*Proof.* Let $`p,p'\in\mathcal Q`$ with $`r(p)=r(p')`$. The segment from $`p`$ to $`p'`$ is cut by the boxes into finitely many pieces with differences $`\theta_i(p'-p)`$, $`\theta_i\ge0`$, $`\sum\theta_i=1`$. By Lemma 12, $`0=r(p')-r(p)=J(p'-p)`$ with $`J=\sum\theta_iJ_i`$ and $`J_i\in[J](\mathcal Q_i)`$. So $`J_0^{-1}J=1+E`$ with $`|E|\le H`$ entrywise. Let $`y=p'-p`$
and $`\mu=\max_i|y_i|/v_i`$. From $`y=-Ey`$ we get $`|y_i|\le\mu(Hv)_i\le0.8202\,\mu v_i`$, so $`\mu\le0.8202\,\mu`$ and $`\mu=0`$. (In particular $`J_0^{-1}`$ needs no property at all.) Thus $`p=p'`$.
By Lemma 3 a minimizer exists. By Proposition D and Lemma 11 all minimizers have parameters in $`\mathcal Q`$ at which $`r=0`$, and the parameters determine the minimizer. $`\square`$

With Corollary C this proves the convergence statement of the theorem, with $`f_*`$ the profile of the unique minimizer. $`f_*`$ is continuous and positive by Lemma 6.

## 8. Shape

**[C4]** For all $`p\in\mathcal Q`$ the clamped solution satisfies: $`S(0)=2z_0^2-\lambda b-2qz_0\le-0.0959`$. There is a node $`t_1\gt 0.69`$ such that $`S\le0`$ on $`[0,t_1]`$, and on $`[t_1,1]`$

```math
\frac d{dt}(b^2t^2+z^2)=2b^2t+2zz'\ge0.1425,\qquad P'\le-0.1160 .
```

**Proposition F.** Let $`f_*`$ be the profile of the unique minimizer. There is $`t_*\in[t_1,1)`$ with $`f_*=1`$ on $`[0,t_*]`$ and $`f_*`$ strictly decreasing on $`[t_*,1]`$. The number $`x=t_*^2`$ is the unique positive root of

```math
\frac5{12}x^2+(2b^2-z_0)x+S(0)=0 . \tag{12}
```

*Proof.* On $`[t_1,1]`$, $`S'=2(b^2t^2+z^2)'-2P'\gt 0`$, so $`S`$ is strictly increasing there, and $`S(t_1)\le0`$. At $`t=1`$, $`P=0`$ and $`z=-d_*`$, so $`S(1)=2b(b+d_*^2/b)-\lambda b`$. Since $`b+d_*^2/b\ge2d_*\gt 0.26\gt \lambda/2`$, $`S(1)\gt 0`$. So there is exactly one $`t_*\in[t_1,1)`$ with $`S\le0`$ on $`[0,t_*]`$ and $`S\gt 0`$ on $`(t_*,1]`$. By (7) $`f_*=1`$ on $`[0,t_*]`$ and
$`f_*\lt 1`$ on $`(t_*,1]`$. On $`(t_*,1]`$ differentiate (8): $`\Gamma_\varphi f_*'=-2(b^2t^2+z^2)'f_*^3+2P'\lt 0`$, and $`\Gamma_\varphi\gt 0`$ by (11). So $`f_*`$ is strictly decreasing on $`[t_*,1]`$.
On $`[0,t_*]`$, $`f_*=1`$ gives $`z=z_0-\frac{t^2}2`$ and $`P=P_0-\frac{z_0t^2}2+\frac{t^4}{24}`$. Hence $`S=S(0)+(2b^2-z_0)t^2+\frac5{12}t^4`$ there. This polynomial in $`t^2`$ is convex with a negative value at $`0`$. So it has exactly one positive root. As $`S(t_*)=0`$ by continuity, the root is $`t_*^2`$. $`\square`$

At the right end (8) with $`P=0`$ gives $`f_*(1)=\frac{\lambda}{2(b_*+d_*^2/b_*)}`$.

## 9. Constants

**Lemma 13.** Let $`c`$ be the centre of $`\mathcal Q`$, $`p_*`$ the parameters of the minimizer, and $`y=|J_0^{-1}r(c)|`$. If $`|J_0^{-1}J-1|\le H`$ for the matrix $`J`$ of the segment from $`c`$ to $`p_*`$, if $`Hv\lt v`$ for some $`v\gt 0`$, and if $`X\ge0`$ satisfies $`y+HX\le X`$, then $`|p_*-c|\le X`$ entrywise.

*Proof.* $`-r(c)=r(p_*)-r(c)=J(p_*-c)`$. So $`w=p_*-c`$ satisfies $`|w|\le y+H|w|`$ and $`X-|w|\ge H(X-|w|)`$. The spectral radius of $`H`$ is below 1, so $`(1-H)^{-1}=\sum H^k\ge0`$ and $`X-|w|\ge0`$. $`\square`$

**[C5]** The checker encloses $`r(c)`$ by a second order version of the step. It uses $`f(s)\in f(t)+(s-t)[f']`$ on the step, with $`f'=(2P'-2(b^2t^2+z^2)'f^3)/\Gamma_\varphi`$ on the free branch, $`f'=0`$ on the cap, and the hull of both when the branch is undecided. In the clamped system $`P`$ enters $`\Phi`$ through $`P_+`$, whose derivative is $`P'`$ where $`P\gt 0`$ and $`0`$ where $`P\lt 0`$. So on a step where the enclosure of
$`P`$ contains negative numbers, the interval for $`P'`$ in this formula is replaced by its hull with $`0`$. This covers both cases, and no sign of $`(b^2t^2+z^2)'`$ is needed. $`\Phi`$ is Lipschitz along the trajectory, so this is the mean value
theorem for absolutely continuous functions. The same is done for $`1/f`$, $`f^2z`$, $`t^2f^2`$ and $`z^2f^2`$. Lemma 13 is applied first with $`H`$ from [C3], then with $`H`$ recomputed on the small box just found. The final box for $`p_*`$ is propagated once more. The result is

```math
\begin{aligned}
&d_*\in[0.249134,0.249156],\quad b_*\in[0.372694,0.372719],\quad t_*\in[0.704858,0.704934],\quad f_*(1)\in[0.159593,0.159612],\\
&\textstyle\int f_*\in[0.897304,0.897356],\quad z_0\in[0.266934,0.266944],\quad P_0\in[0.093315,0.093320].
\end{aligned}
```

This completes the proof of the theorem. $`\blacksquare`$

## 10. What was known, what is new, what stays open

*Known before.* Zhang and Cui (note attached to the proposal) have the reduction, existence of minimizers, the stationary system (6), (7) and $`0.130\lt d_*\lt 0.24920`$. They state in their Section 9: "We have not derived the number or placement of the contact intervals or uniqueness of the minimizing pair." Their floating point values
$`d_*\approx0.249145`$ and $`t_*\approx0.704896`$ agree with the enclosures here. Riemann and Streun observed the benefit of reverse bending numerically.

*New here.* Proposition D, Proposition E, Proposition F and the enclosures of [C5]. Lemma 7 is also new. It makes the exclusion short.

*Not claimed.* No rate of convergence of $`f_R`$ to $`f_*`$ is given. The second order coefficient of $`a_R`$ is not treated. The proof of uniqueness is computer-assisted, and a proof by pure thought is not known to us. The result concerns the ideal model of the problem statement.
