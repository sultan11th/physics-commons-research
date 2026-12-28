# The leading tail coefficient of a Hertz pulse always depends on the lattice phase

## 1. Statement

Let $`p\gt 1`$ and $`K(s)=(1-|s|)_+`$. The class $`\mathcal U_p`$ consists of all even continuous $`u:\mathbb R\to(0,\infty)`$ with $`\log u`$ concave, $`u(x)\to0`$ as $`x\to\pm\infty`$ and

```math
u(x)=\int_{-1}^{1}(1-|s|)\,u(x-s)^p\,ds\qquad(x\in\mathbb R).\tag{1}
```

**Theorem 1 (the question, $`p=3/2`$).** For every $`u\in\mathcal U_{3/2}`$ the limit $`\lim_{x\to+\infty}p^{-x}\log(1/u(x))`$ does not exist, neither as a finite number nor as $`+\infty`$.

**Theorem 2 (other exponents).** The same holds for every rational $`p\ge5/2`$, integers included.

**Theorem 3 (rigidity, every $`p\gt 1`$).** Suppose that $`u\in\mathcal U_p`$ and that the limit exists in $`[0,\infty]`$. Then it is a number $`c\in(0,\infty)`$, and for all large $`x`$

```math
u(x)=C_p\,w^{\alpha}e^{-w}h(w),\qquad w=c\,p^x,\quad \alpha=\frac2{p-1},\quad C_p^{\,p-1}=P\,(\log p)^2,\quad P=p^{2p/(p-1)},
```

where $`h`$ is an analytic function on a half plane $`\{\operatorname{Re}w\gt K\}`$ that depends on $`p`$ only.

No uniqueness of pulses is used. The class is not empty (the proposers' note, Section 3), but this is not needed for the statements above.

**Idea.** A constant coefficient makes the tail analytic and universal (Theorem 3). The wave equation, read as a backward shift, then continues $`u`$ and $`F=u^p`$ to the whole strip $`|\operatorname{Im}z|\lt \pi/(2\log p)`$, because a branch point could never disappear again on the way to the left tail, and the left tail is analytic by evenness. High up in the strip $`F`$ is close to an explicit function $`G`$. For $`p=3/2`$ this $`G`$ has a simple zero. But $`F^2=u^3`$ with $`u,F`$ analytic allows only zeros of $`F`$ of order divisible by three.

**Notation.** $`\Lambda=\log p`$, $`F=u^p`$, $`W=-\log u`$, $`V=W'`$, $`g_1=p^2-p`$, $`g_2=p^3-p=(p+1)g_1`$. The letter $`C`$ is a positive constant that depends on $`p`$ and $`u`$ and may change from line to line. Other dependences are named.

Differentiating (1) twice gives

```math
u''(x)=F(x+1)-2F(x)+F(x-1).\tag{2}
```

Since $`u\gt 0`$ is continuous, (1) and (2) give $`u\in C^2`$ and then $`u\in C^\infty`$ by repetition. $`W`$ is even, smooth and convex, so $`V\ge0`$ and $`V'\ge0`$ on $`[0,\infty)`$.

## 2. The tail when the limit exists

Assume from here to the end of Section 8 that $`p^{-x}W(x)\to c\in[0,\infty]`$ as $`x\to\infty`$.

**Lemma 1.** $`0\lt c\lt \infty`$. With $`w=c\,p^x`$, for $`x\to\infty`$,

```math
W(x)=w-\alpha\log w-\log C_p+O(p^{-x}),\qquad V(x)=\Lambda w+O(1),\qquad 0\le V'(x)\le Cp^x.\tag{3}
```

*Proof.* Put $`k(s)=\min(s,2-s)`$ on $`[0,2]`$. For $`x\ge0`$, equation (1) at $`x+1`$ reads

```math
u(x+1)=\int_0^2k(s)e^{-pW(x+s)}ds.\tag{4}
```

$`W`$ is nondecreasing on $`[0,\infty)`$ and $`\int_0^2k=1`$, $`\int_0^dk=d^2/2`$ for $`0\lt d\le1`$. Hence

```math
pW(x)\le W(x+1)\le pW(x+d)+\log(2/d^2).
```

By the left inequality $`p^{-n}W(x+n)`$ is nondecreasing in $`n`$. Its limit is $`c\,p^x`$, so $`W(x)\le c\,p^x`$ for $`x\ge0`$. Since $`W(x)\gt 0`$ for some $`x`$, $`c\gt 0`$. For $`0\lt h\le1`$ put $`d_j=h(1-1/p)p^{-j}`$, so $`\sum_jd_j=h`$. Use the right inequality for the step from level $`j+1`$ to level $`j`$ with $`d=d_j`$, for $`j=n-1,\dots,0`$, and divide by $`p^n`$. This gives $`p^{-n}W(x+n)\le W(x+h)+\sum_{j\ge0}p^{-j-1}\log(2/d_j^2)`$. The series is at most $`C+\alpha\log(1/h)`$ with $`C=C(p)`$. So $`c\lt \infty`$ and

```math
W(x)\le c\,p^x\le W(x+h)+C+\alpha\log(1/h)\qquad(x\ge0).
```

Take $`x\ge1`$, use this at $`x-h`$ with $`h=p^{-x}`$, and note $`c\,p^x(1-p^{-h})\le c\Lambda`$. The result is $`0\le c\,p^x-W(x)\le C(1+x)`$ for $`x\ge1`$.

*Slope.* By convexity $`W(x)-W(x-1)\le V(x)\le W(x+1)-W(x)`$. So there are $`c_1\gt 0`$ and $`X`$ with

```math
c_1p^x\le V(x)\le Cp^x\qquad(x\ge X).
```

*Averages.* Put $`g_s(x)=p(W(x+s)-W(x))`$, $`Q(x)=\int_0^2k(s)e^{-g_s(x)}ds`$. Then

```math
W(x+1)=pW(x)-\log Q(x).\tag{5}
```

Let $`\mathbb E_x`$ be the mean over $`s\in[0,2]`$ with density $`k(s)e^{-g_s(x)}/Q(x)`$. For $`x\ge X`$ we have $`g_s(x)\ge pV(x)s\ge c_1p^xs`$ and $`g_s(x)\le Cp^xs`$. Restricting to $`s\le p^{-x}`$ gives $`Q(x)\ge C^{-1}p^{-2x}`$, and $`k(s)\le s`$ gives $`Q(x)\le Cp^{-2x}`$. In the same way

```math
\mathbb E_x[s]\le Cp^{-x},\qquad \mathbb E_x[1_{s\gt \delta}]\le Cp^{2x}e^{-c_1p^x\delta}.
```

*Curvature.* Differentiating (4) gives $`V(x+1)=p\,\mathbb E_xV(x+s)`$ and $`V'(x+1)=p\,\mathbb E_xV'(x+s)-p^2\operatorname{Var}_xV(x+s)\le p\,\mathbb E_xV'(x+s)`$. Also $`V'=V^2-u''/u\le V^2+2u^{p-1}\le Cp^{2x}`$ by (2). With $`\delta(x)=p^{-x/2}`$ the part $`s\gt \delta(x)`$ of the mean contributes at most $`1`$ for large $`x`$. After increasing $`X`$, for $`x\ge X`$,

```math
V'(x+1)\le p\sup_{[x,x+\delta(x)]}V'+1,\qquad \delta(x)\le\tfrac12 .
```

For $`t\ge X+1`$ choose $`t_1\in[t-1,t-1+\delta(t-1)]`$ where the supremum is attained and repeat until a point $`t_m\in[X,X+1)`$ is reached. Consecutive points decrease by at least $`1/2`$. So the slips $`\delta`$ have a sum of at most $`\sigma=\sum_jp^{-(X+j/2)/2}\lt \infty`$, and $`m\le t-X+\sigma`$. Hence $`V'(t)\le p^m(\sup_{[X,X+1]}V'+\frac1{p-1})\le Cp^t`$.

*Refined slope.* Now $`0\le V(x+1)-pV(x)=p\,\mathbb E_x[V(x+s)-V(x)]\le Cp^x\,\mathbb E_x[s]\le C`$. So $`p^{-n}V(x+n)`$ converges uniformly on compact sets to a function that differs from $`V(x)`$ by at most $`C`$. Since $`p^{-n}W(x+n)\to c\,p^x`$, this function is $`(c\,p^x)'=\Lambda w`$.

*Logarithm.* Let $`\lambda=pV(x)`$. Then $`0\le g_s(x)-\lambda s\le Cp^xs^2`$. On $`[0,1]`$ we have $`k(s)=s`$ and $`0\le e^{-\lambda s}-e^{-g_s}\le Cp^xs^2e^{-\lambda s}`$. On $`s\ge1`$ all terms are at most $`Cse^{-\lambda s}`$. Thus $`|Q(x)-\lambda^{-2}|\le Cp^x\lambda^{-4}+Ce^{-\lambda/2}\le Cp^{-3x}`$ and

```math
W(x+1)-pW(x)=2\log\lambda+O(p^{-x})=2\log(p\Lambda w)+O(p^{-x}).
```

Let $`A(x)=w-\alpha\log w-\log C_p`$. Then $`A(x+1)-pA(x)=(p-1)\alpha\log w-\alpha\Lambda+(p-1)\log C_p`$. This equals $`2\log(p\Lambda w)`$, because $`(p-1)\alpha=2`$, $`\alpha+2=2p/(p-1)`$ and $`C_p^{p-1}=p^{\alpha+2}\Lambda^2`$. So $`\varrho=W-A`$ satisfies $`\varrho(x+1)=p\varrho(x)+O(p^{-x})`$, and $`p^{-n}\varrho(x+n)\to0`$ since $`\varrho=O(1+x)`$. Therefore $`\varrho(x)=-\sum_{n\ge0}p^{-n-1}O(p^{-x-n})=O(p^{-x})`$. $`\square`$

This lemma is a short version, for constant coefficient, of the proposers' Sections 5 to 9.

## 3. Pointwise Gevrey norms and a first bound for all derivatives

For a smooth function $`g`$ near $`x`$ and $`r\gt 0`$ let

```math
|g|_{r,x}=\sum_{k\ge0}\frac{r^k}{(k!)^2}|g^{(k)}(x)|\in[0,\infty].
```

We write $`|g-g(x)|_{r,x}`$ for the same sum over $`k\ge1`$. Functions of a second variable are treated for fixed value of it.

* (N1) $`|fg|_{r,x}\le|f|_{r,x}|g|_{r,x}`$, since $`\binom kj/(k!)^2=1/(j!(k-j)!\,k!)\le1/(j!(k-j)!)^2`$. Also $`|\int g_s\,ds|_{r,x}\le\int|g_s|_{r,x}ds`$.
* (N2) $`|e^g|_{r,x}\le e^{g(x)}e^{\theta}`$ and $`|e^g-e^{g(x)}|_{r,x}\le e^{g(x)}(e^\theta-1)`$ with $`\theta=|g-g(x)|_{r,x}`$, by the exponential series.
* (N3) If $`|g-1|_{r,x}\le\frac12`$ then $`|\log g|_{r,x}\le2|g-1|_{r,x}`$ and $`|1/g-1|_{r,x}\le2|g-1|_{r,x}`$, by the power series.
* (N4) If $`r/2\le r'\lt r`$ then $`|g'|_{r',x}\le\frac{2r}{(r-r')^2}|g-g(x)|_{r,x}`$. The factor is at most $`\sup_{k\ge1}k^2r'^{k-1}r^{-k}\le\frac1{r'}\cdot\frac4{e^2\log^2(r/r')}\le\frac2r\cdot\frac4{e^2}\cdot\frac{r^2}{(r-r')^2}`$, using $`\log(r/r')\ge(r-r')/r`$.
* (N5) $`|g-g(x)|_{r,x}\le r|g'|_{r,x}`$.
* (N6) $`|g-g(x)|_{r',x}\le(r'/r)|g-g(x)|_{r,x}`$ for $`r'\le r`$.

**Lemma 2.** There are $`M,\kappa\ge1`$ such that with $`a(x)=p^{|x|}`$ and $`G_k(a)=(a+\kappa k)^k`$, for all $`x\in\mathbb R`$ and $`k\ge1`$,

```math
|u^{(k)}(x)|\le\tfrac1{12}\,k!\,\frac{M^kG_k(a(x))}{(k+1)^2}\,u(x).\tag{6}
```

Consequently there are $`r_*\in(0,1]`$ and $`C`$ such that for $`0\lt r\le r_*`$, all $`x`$, and each of $`f=u,\ 1/u,\ F,\ 1/F`$, we have $`|f|_{r,x}\le Cf(x)e^{Crp^{|x|}}`$.

*Proof.* First, $`G_jG_k\le G_{j+k}`$ and $`G_{k+2}(a)\ge a^2G_k(a)`$ for $`a\ge1`$. Second,

```math
\sum_{i+j=k,\ i,j\ge1}\frac1{(i+1)^2(j+1)^2}\le\frac6{(k+1)^2},
```

since the larger index, say $`j`$, has $`(k+1)/(j+1)\le2`$, and $`8\sum_{i\ge1}(i+1)^{-2}\lt 6`$. *Powers.* Suppose (6) holds at $`x`$ for the orders $`1,\dots,k`$. Let $`q`$ be real. Expand $`(u(x+t)/u(x))^q=(1+S(t))^q=\sum_m\binom qmS(t)^m`$ as formal series in $`t`$. The two facts give, for $`0\le j\le k`$,

```math
|(u^q)^{(j)}(x)|\le c_q\,j!\,\frac{M^jG_j(a)}{(j+1)^2}u(x)^q,\qquad c_q=\max\Big(1,\sum_{m\ge1}\Big|\binom qm\Big|12^{-m}6^{m-1}\Big)\lt \infty.
```

The value $`1`$ is needed for $`j=0`$ only.

*Shifts.* By evenness let $`x\ge0`$ and $`a=a(x)`$. We claim that with suitable $`\kappa`$ and $`C`$, for all $`k\ge0`$,

```math
\frac{F(x+1)}{u(x)}G_k(a(x+1))+2\frac{F(x)}{u(x)}G_k(a)+\frac{F(x-1)}{u(x)}G_k(a(x-1))\le C\,a^2\,G_k(a).
```

For the first term, $`pW(x+1)-W(x)\ge(p^2-1)W(x)\ge\varepsilon a-C`$ for some $`\varepsilon\in(0,p-1]`$ by Lemma 1. With $`\kappa=(p-1)/\varepsilon`$, $`G_k(pa)\le G_k(a)\exp\big(\frac{k(p-1)a}{a+\kappa k}\big)\le G_k(a)e^{\varepsilon a}`$. The product is at most $`C\,G_k(a)`$. The second term is at most $`2u(0)^{p-1}G_k(a)`$. For the third, (2) gives $`F(x-1)\le u''(x)+2F(x)\le(V^2+2u^{p-1})u(x)\le Ca^2u(x)`$. If $`x\ge1`$ then $`a(x-1)\le a`$. If $`0\le x\lt 1`$ then $`a(x-1)\le pa`$ and $`G_k(pa)\le e^{\varepsilon p}G_k(a)`$.

*Induction.* For $`k=1`$, (6) says $`V(x)\le\frac1{48}M(a+\kappa)`$, true for large $`M`$ by (3) and continuity. Let (6) hold for the orders $`1,\dots,k`$ at all points ($`k\ge0`$, nothing is assumed when $`k=0`$). Differentiate (2) $`k`$ times and use the power bound with $`q=p`$ and the shift bound:

```math
|u^{(k+2)}(x)|\le C\,k!\,\frac{M^k}{(k+1)^2}a^2G_k(a)u(x)\le 9C\,(k+2)!\,\frac{M^{k}G_{k+2}(a)}{(k+3)^2}u(x).
```

This is (6) for the order $`k+2`$ if $`M^2\ge108\,C`$. The constant $`C`$ does not depend on $`k`$ or $`M`$. The orders $`1`$ and $`2`$ start the induction.

*Norms.* Since $`G_k(a)\le2^k(a^k+\kappa^kk^k)`$ and $`k^k\le e^kk!`$, (6) gives $`|u|_{r,x}/u(x)\le1+\sum_{k\ge1}\frac{(2rMa)^k}{k!}+\sum_{k\ge1}(2erM\kappa)^k\le3e^{2rMa}`$ if $`4erM\kappa\le1`$. For $`1/u`$, $`F`$, $`1/F`$ use the power bound with $`q=-1,p,-p`$. $`\square`$

This bound alone is too weak in the tail, since the exponent $`Crp^{|x|}`$ grows. The next section removes this growth.

## 4. The derivatives stay bounded on the scale of the lattice

For $`x\ge X`$ let

```math
y_r(x)=p^{-x}\,|V-V(x)|_{r,x}.
```

**Lemma 3 (one step).** There are $`r_1\in(0,r_*]`$, $`\eta_0\in(0,1]`$, $`X_1\ge X`$, $`C_0\ge1`$ with the following property. Let $`0\lt r\le r_1`$, $`x\ge X_1`$, and $`Y=\sup_{0\le s\le1/2}y_r(x+s)\le\eta_0`$. Then

* (i) $`|\log Q-\log Q(x)|_{r,x}\le C_0(Y+r\,p^{-x})`$,
* (ii) $`y_r(x+1)\le(1+C_0Y+C_0p^{-x})\sup_{0\le s\le1/2}y_r(x+s)+C_0\,r\,p^{-x}`$.

*Proof.* *Far part, $`s\in[1/2,2]`$.* Here $`e^{-g_s}=F(\cdot+s)/F`$ and $`g_s(x)\ge c_1p^x/2`$. By Lemma 2, $`|e^{-g_s}|_{r_1,x}\le Ce^{-c_1p^x/2+Cr_1p^x}`$. Also $`V=-u'/u`$, so (N4) and Lemma 2 give $`|V|_{r_1,z}\le C_{r_1}e^{C r_1p^{z}}`$ if $`2r_1\le r_*`$. Choose $`r_1`$ so small that for all $`s\in[0,2]`$ the first bound is at most $`C_{r_1}e^{-c_1p^x/4}`$ (for $`s\ge1/2`$) and $`|V|_{r_1,x+s}\le C_{r_1}e^{c_1p^x/16}`$. This $`r_1`$ is now fixed and $`C`$ may depend on it. By (N6), for $`r\le r_1`$ and $`s\in[1/2,2]`$,

```math
|e^{-g_s}-e^{-g_s(x)}|_{r,x}\le Cr\,e^{-c_1p^x/4},\qquad y_r(x+s)\le Cr\,e^{c_1p^x/16}.\tag{a}
```

*Near part, $`s\in[0,1/2]`$.* Since $`g_s=p\int_0^sV(\cdot+t)dt`$, we have $`|g_s-g_s(x)|_{r,x}\le p\int_0^sp^{x+t}y_r(x+t)dt\le p^2p^xsY`$. Let $`\eta_0\le c_1/(2p^2)`$. By (N2) and $`e^\theta-1\le\theta e^\theta`$,

```math
|e^{-g_s}-e^{-g_s(x)}|_{r,x}\le p^2p^xs\,Y\,e^{-c_1p^xs/2}.\tag{b}
```

*Proof of (i).* Integrating (a) and (b) against $`k(s)`$ gives $`|Q-Q(x)|_{r,x}\le C(p^{-2x}Y+re^{-c_1p^x/4})`$. As $`Q(x)\ge C^{-1}p^{-2x}`$, we get $`|Q/Q(x)-1|_{r,x}\le C(Y+rp^{-2x})`$. This is at most $`1/2`$ if $`\eta_0`$ is small and $`X_1`$ is large. Apply (N3).

*Proof of (ii).* Let $`\rho_s=k(s)e^{-g_s}/Q`$, so $`\int_0^2\rho_sds=1`$ identically and $`V(\cdot+1)=p\int_0^2\rho_sV(\cdot+s)ds`$. Split $`V(\cdot+s)=V(x)+[V(x+s)-V(x)]+[V(\cdot+s)-V(x+s)]`$, where the first two parts are constants. Subtract the value at $`x`$:

```math
|V(\cdot+1)-V(x+1)|_{r,x}\le p\int_0^2|\rho_s-\rho_s(x)|_{r,x}\,(V(x+s)-V(x))\,ds+p\int_0^2|\rho_s|_{r,x}\,p^{x+s}y_r(x+s)\,ds.\tag{c}
```

From (a), (b), (i) and $`1/Q(x)\le Cp^{2x}`$,

```math
|\rho_s-\rho_s(x)|_{r,x}\le Cp^{2x}s(1+p^xs)e^{-c_1p^xs/2}(Y+rp^{-2x})\quad(s\le\tfrac12),\qquad\le Cp^{2x}e^{-c_1p^x/4}(Y+r)\quad(s\ge\tfrac12).
```

Since $`V(x+s)-V(x)\le Cp^xs`$ by (3), the first integral in (c) is at most $`C(Y+rp^{-2x})+Cp^{3x}e^{-c_1p^x/4}(Y+r)\le C(Y+r)`$. After division by $`p^{x+1}`$ it contributes at most $`Cp^{-x}(Y+r)`$ to $`y_r(x+1)`$.
In the second integral the part $`s\le1/2`$, divided by $`p^{x+1}`$, is at most $`\sup_{s\le1/2}y_r(x+s)`$ times

```math
\int_0^{1/2}|\rho_s|_{r,x}p^sds\le\mathbb E_x[p^s]+p^{1/2}\int_0^{1/2}|\rho_s-\rho_s(x)|_{r,x}ds\le1+Cp^{-x}+C(Y+rp^{-2x}).
```

In the part $`s\ge1/2`$ we have $`|\rho_s|_{r,x}\le Cp^{2x}e^{-c_1p^x/4}`$, and (a) bounds it by $`Cr\,p^{2x}e^{-c_1p^x/8}\le Crp^{-x}`$. Finally $`Cp^{-x}Y=Cp^{-x}\sup_{s\le1/2}y_r(x+s)`$. Adding up gives (ii). $`\square`$

**Lemma 4.** For every $`\eta\in(0,\eta_0]`$ there are $`X_2`$ and $`r_2\gt 0`$ with $`y_{r_2}(x)\le\eta`$ for all $`x\ge X_2`$.

*Proof.* It suffices to treat small $`\eta`$. Let $`\gamma=4C_0\eta`$ and assume $`C_0\eta\le\frac12`$ and $`\gamma\le\Lambda/2`$. Choose $`X_2\ge X_1`$ with $`2C_0p^{-X_2}\le\frac12C_0\eta`$. Let $`A=\max(1,\sup_{[X_2,X_2+1]}y_{r_1}/r_1)`$, finite by Lemma 2. By (N6), $`y_r\le Ar`$ on $`[X_2,X_2+1]`$ for $`r\le r_1`$. Let $`\vartheta\in(0,1]`$ be a constant that is fixed in phase 2 and depends only on $`p`$ and $`C_0`$. For $`r\le r_1`$ put $`T=\log_p(1/(\vartheta r))`$.

*Phase 1.* Claim: if $`r`$ is small then $`y_r(t)\le\Phi(t):=Ar\,e^{\gamma(t-X_2)}`$ for $`X_2\le t\le T`$. For these $`t`$, $`\Phi(t)\le Ar(\vartheta r)^{-\gamma/\Lambda}\le A\vartheta^{-1/2}r^{1/2}\le\eta/4`$ once $`r`$ is small, and $`T\gt X_2+2`$. The claim is true on $`[X_2,X_2+1]`$. Suppose it holds up to $`t-\frac12`$, where $`t\in(X_2+1,T]`$. Use Lemma 3 (ii) at $`x=t-1`$. There $`Y\le\Phi(t-\frac12)\le\eta`$ and $`r\le\Phi(t-\frac12)`$, so

```math
y_r(t)\le(1+C_0\eta+2C_0p^{-X_2})\,\Phi(t-\tfrac12)\le(1+\tfrac32C_0\eta)e^{-2C_0\eta}\Phi(t)\le\Phi(t).
```

So the claim extends by steps of length $`1/2`$ up to $`T`$.

*Phase 2.* Let $`R(t)=r`$ for $`t\le T-1`$ and $`R(t)=\frac r2\big(1+\frac1{2+t-T}\big)`$ for $`t\ge T-1`$. $`R`$ is continuous, nonincreasing and at least $`r/2`$. Claim: $`y_{R(t)}(t)\le\eta`$ for all $`t\ge X_2`$. For $`t\le T`$ even $`y_{R(t)}(t)\le y_r(t)\le\eta/4`$. Let $`t\gt T`$, suppose the claim holds up to $`t-\frac12`$, and put $`\tau=t-T`$, $`x=t-1`$, $`\varrho=R(t-\frac12)`$. By (5), $`V(\cdot+1)=pV-(\log Q)'`$. With (N4),

```math
y_{R(t)}(t)\le y_{R(t)}(t-1)+p^{-t}\frac{2\varrho}{(\varrho-R(t))^2}|\log Q-\log Q(x)|_{\varrho,x}.
```

The condition $`\varrho/2\le R(t)\lt \varrho`$ holds, and

```math
\varrho-R(t)=\frac r2\cdot\frac{1/2}{(\frac32+\tau)(2+\tau)}\ge\frac{r}{4(2+\tau)^2}.
```

For $`0\le s\le\frac12`$ we have $`\varrho\le R(x+s)`$, so $`y_\varrho(x+s)\le\eta`$, and Lemma 3 (i) bounds the last norm by $`C_0(\eta+rp^{-x})\le2C_0\eta`$ (as $`r\le\eta`$). Also $`R(t)\le R(t-1)`$. Since $`p^{-T}=\vartheta r`$,

```math
y_{R(t)}(t)\le y_{R(t-1)}(t-1)+64C_0\,\vartheta\,(2+\tau)^4p^{-\tau}\,\eta.
```

Going back by unit steps to a point of $`(T-1,T]`$, the increments add up to at most $`64C_0\vartheta\eta\sum_{m\ge0}(3+m)^4p^{-m}`$. Fix $`\vartheta`$ so that this is at most $`\eta/2`$. Then $`y_{R(t)}(t)\le\frac34\eta`$. Set $`r_2=r/2`$. $`\square`$

## 5. The universal analytic tail

Write a function on the tail as $`u=C_pw^\alpha e^{-w}h(w)`$, $`w=c\,p^x`$, and put $`F=C_p^pw^{\alpha p}e^{-pw}H(w)`$, so that $`F=u^p`$ means $`H=h^p`$. Since $`d/dx=\Lambda\,w\,d/dw`$ and

```math
\Big(w\frac d{dw}\Big)^2\big(w^\alpha e^{-w}h\big)=w^{\alpha+2}e^{-w}\,\mathcal Dh,\qquad \mathcal Dh=h-2h'+h''+\frac{(2\alpha+1)(h'-h)}w+\frac{\alpha^2h}{w^2},
```

equation (2), taken at $`x+1`$ and solved for $`F(x)`$, that is

```math
F(x)=u''(x+1)+2F(x+1)-F(x+2),
```

is equivalent to

```math
H(w)=(\mathcal Dh)(pw)+2P\,e^{-g_1w}H(pw)-P^2e^{-g_2w}H(p^2w).\tag{7}
```

The constants match because $`\Lambda^2C_pp^{\alpha+2}=C_p^{\,p}`$, $`\alpha+2=\alpha p`$ and $`P=p^{\alpha p}`$. The number $`c`$ does not occur in (7).

**Lemma 5.** There is $`A_0=A_0(p)`$, and for each $`A\ge A_0`$ a number $`K_0(A)`$, such that for each $`K\ge K_0(A)`$ there is exactly one analytic $`h`$ on $`\Omega=\{\operatorname{Re}w\gt K\}`$ with

```math
|h(w)-1|\le A\mu(w),\qquad \mu(w)=\frac1{|w|}+e^{-g_1\operatorname{Re}w},
```

that satisfies (7) with $`H=h^p`$ (principal power). It is real on $`(K,\infty)`$, and $`|h-1|\le\frac12`$.

*Proof.* Let $`B_A`$ be the set of analytic $`h`$ on $`\Omega`$ with $`\|h-1\|:=\sup_\Omega|h-1|/\mu\le A`$. It is a complete metric space. As $`\mu\le2/K`$ for large $`K`$, $`|h-1|\le2A/K\le\frac12`$ for large $`K`$. Let $`\mathcal Th=\widetilde H^{1/p}`$, where $`\widetilde H`$ is the right side of (7) with $`H=h^p`$. For $`w\in\Omega`$ the disc of radius $`\varrho=(p-1)K`$ about $`pw`$ lies in $`\Omega`$, and every $`\zeta`$ in it has $`\operatorname{Re}\zeta\ge\operatorname{Re}w`$ and $`|\zeta|\ge|w|`$, so $`\mu(\zeta)\le\mu(w)`$. Hence for a difference $`\delta`$ of two elements, or for $`\delta=h-1`$, Cauchy's estimate gives $`|\delta'(pw)|\le\|\delta\|\mu(w)/\varrho`$, $`|\delta''(pw)|\le2\|\delta\|\mu(w)/\varrho^2`$, and $`|\delta(p^jw)|\le\|\delta\|\mu(w)`$. It follows that

```math
|\widetilde H(w)-1|\le\Big(A\big(1+\tfrac{C'}K\big)+C'\Big)\mu(w),\qquad|\widetilde H_1(w)-\widetilde H_2(w)|\le\Big(1+\tfrac{C'}K+C'e^{-g_1K}\Big)\|h_1-h_2\|\mu(w)
```

with $`C'=C'(p)`$. (The terms with $`h/w`$, $`h/w^2`$ and the two exponentials applied to $`h=1`$ give the last $`C'`$ in the first bound.) For $`z_1,z_2`$ in a disc about $`1`$ of radius $`\epsilon\le\frac12`$, $`|z_1^{1/p}-z_2^{1/p}|\le\frac1p(1+C'\epsilon)|z_1-z_2|`$. Let $`A_0=2C'/(p-1)`$ and $`A\ge A_0`$. Then $`\frac1p(A+C')\lt A`$, so for $`K`$ large, depending on $`A`$, the map $`\mathcal T`$ sends $`B_A`$ to itself and is a contraction with a factor below $`\theta=\frac12(1+\frac1p)\lt 1`$. The fixed point is unique, and real on the real axis since $`\overline{h(\bar w)}`$ is also a fixed point. The solutions for different $`A`$ and $`K`$ agree on the smaller half plane, because the solution for the smaller $`A`$ also lies in the larger ball and is unique there. From now on $`A\ge A_0`$ and $`K\ge K_0(A)`$ are fixed, and they may be increased later without changing $`h`$. $`\square`$

Let $`v(x)=C_pw^\alpha e^{-w}h(w)`$, $`w=c\,p^x`$, with this $`h`$. For large real $`x`$, $`v\gt 0`$ satisfies $`v^p(x)=v''(x+1)+2v^p(x+1)-v^p(x+2)`$, and by (3) $`\log v(x)-\log u(x)=O(p^{-x})`$. On the real axis $`h-1=O(1/w)`$, also on unit discs about $`w`$, so $`w\,h'(w)=O(1)`$ and $`-(\log v)'(x)=\Lambda w+O(1)`$.

## 6. The pulse equals the universal tail

**Lemma 6.** $`u(x)=v(x)`$ for all large $`x`$. In particular Theorem 3 holds.

*Proof.* Let $`W_u=W`$, $`W_v=-\log v`$, $`V_v=W_v'`$, $`D=W_v-W_u`$. So $`D(x)=O(p^{-x})`$.

*Norms of $`W_v`$.* For large $`x`$ the function $`W_v`$ is analytic in the disc of a fixed radius $`\varrho_0`$ about $`x`$ in the $`x`$-plane, and $`|W_v'|\le Cp^x`$ there. By Cauchy, $`p^{-x}|V_v-V_v(x)|_{r,x}\le Cr`$ for $`r\le\varrho_0/2`$. Fix a small $`\eta\gt 0`$ (the conditions are listed below and depend only on $`c,p`$). By Lemma 4 and (N6) there is $`r_3\in(0,1]`$ such that for all large $`x`$ and $`r\le r_3`$

```math
p^{-x}|V_u-V_u(x)|_{r,x}\le\eta,\qquad p^{-x}|V_v-V_v(x)|_{r,x}\le\eta .
```

We may decrease $`r_3`$ later.

*Backward equation.* Divide $`F(x)=u''(x+1)+2F(x+1)-F(x+2)`$ by $`u(x+1)`$ and take logarithms. This gives $`W(x+1)-pW(x)=2(x+1)\Lambda+\log B_u(x+1)`$ with

```math
B_u(t)=p^{-2t}\big[V_u^2-V_u'+2e^{-(p-1)W_u}-e^{W_u-pW_u(\cdot+1)}\big](t).
```

The same holds for $`v`$. Subtracting,

```math
pD(x)=D(x+1)-[\log B_v-\log B_u](x+1).\tag{8}
```

*Estimate of the bracket.* Here $`r\in[r_3/4,r_3/2]`$, norms are at a large point $`x`$ with the factor $`p^{-2x}`$ frozen, and $`C`$ may not depend on $`\eta,r_3`$ while $`C_3`$ may. We have $`|V_u|_{r,x}\le Cp^x`$, so $`p^{-2x}|V_u^2-V_u(x)^2|_{r,x}\le C\eta`$. By (N4), $`p^{-2x}|V_u'|_{r,x}\le C_3p^{-x}`$. By (N5), $`|W_u-W_u(x)|_{r,x}\le Crp^x`$, so by (N2) and $`W_u(x)\ge\frac c2p^x`$ the two exponential terms have norm at most $`Ce^{-c'p^x}`$ with $`c'=c'(c,p)\gt 0`$ if $`r_3`$ is small. The value $`B_u(x)`$ tends to $`\Lambda^2c^2\gt 0`$. So for $`\eta`$ small and $`x`$ large $`|B_u/B_u(x)-1|_{r,x}\le\frac14`$, hence $`|1/B_u|_{r,x}\le C`$ by (N3). Next,

```math
V_v^2-V_u^2=(V_v+V_u)D',\qquad e^{-(p-1)W_v}-e^{-(p-1)W_u}=e^{-(p-1)W_u}(e^{-(p-1)D}-1).
```

By (3) and the end of Section 5, $`D'(x)=O(1)`$. So $`|D|_{r,x}\le|D(x)|+r|D'|_{r,x}\le C+Crp^x`$. For small $`r_3`$ the factor $`e^{(p-1)|D|_{r,x}}`$ is absorbed, and the second difference has norm at most $`Ce^{-c'p^x}|D|_{r,x}`$ with a smaller $`c'\gt 0`$. The third exponential is treated in the same way with the exponent $`D-pD(\cdot+1)`$. Altogether

```math
|B_v-B_u|_{r,x}\le C\big(p^{-x}|D'|_{r,x}+p^{-2x}|D''|_{r,x}\big)+Ce^{-c'p^x}\big(|D|_{r,x}+|D|_{r,x+1}\big).\tag{9}
```

Since $`|D'|_{r,x}\le|D'(x)|+2\eta p^x\le C+2\eta p^x`$ and $`|D''|_{r,x}\le C_3p^x`$, the right side of (9) is at most $`C\eta+C_3p^{-x}+Ce^{-c'p^x}(C+Cp^{x+1})`$. So for $`\eta`$ small and $`x`$ large $`|(B_v-B_u)/B_u|_{r,x}\le\frac12`$, and (N3) shows that $`|\log B_v-\log B_u|_{r,x}`$ is also bounded by the right side of (9), with another $`C`$.

*Iteration.* Let $`e_r(x)=p^{-x}|D|_{r,x}`$, which is bounded for large $`x`$ and $`r\le r_3`$. For $`r_3/4\le r\lt r'\le r_3/2`$, (8), (9) and (N4) (used once, and twice through the midpoint of $`r,r'`$) give for large $`x`$

```math
e_r(x)\le e_r(x+1)+C_3\big(p^{-x}(r'-r)^{-4}+e^{-c'p^x/2}\big)\sup_{z\ge x+1}e_{r'}(z).
```

Let $`r_n=r_3\big(\frac12-\frac1{4(n+1)}\big)`$, so $`r_0=r_3/4`$ and $`r_{n+1}-r_n=\frac{r_3}{4(n+1)(n+2)}`$. For a large fixed $`X_3`$ let $`E_n=\sup_{x\ge X_3+n}e_{r_n}(x)`$. Then $`E_n\le(1+\epsilon_n)E_{n+1}`$ with $`\epsilon_n=C_3(n+2)^8p^{-n}+C_3e^{-c'p^{n}/2}`$, and $`\sum\epsilon_n\lt \infty`$. So $`E_0\le C_3E_n`$ for all $`n`$.

*$`E_n\to0`$.* It is enough that $`e_{r_3/2}(x)\to0`$ as $`x\to\infty`$. Put $`E(x)=p^{-x}D(x)`$. Then $`E\to0`$. As $`e_{r_3}`$ is bounded, each derivative of $`E`$ is bounded. The inequality $`\sup|f'|\le\frac2\ell\sup|f|+\frac\ell2\sup|f''|`$ on half lines (any $`\ell\gt 0`$) shows, by induction on the order, that each derivative of $`E`$ tends to $`0`$. Hence $`p^{-x}D^{(k)}(x)=\sum_j\binom kj\Lambda^{k-j}E^{(j)}(x)\to0`$ for each $`k`$. The $`k`$-th term of $`e_{r_3/2}(x)`$ is at most $`2^{-k}\sup e_{r_3}`$, so the sum tends to $`0`$.

Therefore $`E_0=0`$ and $`D=0`$ on $`[X_3,\infty)`$. $`\square`$

## 7. Continuation to the whole strip

Let $`\mathcal S=\{|\operatorname{Im}z|\lt \pi/(2\Lambda)\}`$. The map $`z\mapsto w=c\,p^z`$ is a conformal bijection from $`\mathcal S`$ onto $`\{\operatorname{Re}w\gt 0\}`$. From here on $`p=a/b\gt 1`$ is rational in lowest terms, with $`b\ge1`$ and $`a\ge2`$. Integers $`p`$ (that is $`b=1`$) are allowed.

**Lemma 7.** $`u`$ and $`F=u^p`$ extend from $`\mathbb R`$ to analytic functions on $`\mathcal S`$, and $`F^b=u^a`$ there.

*Proof.* *Tails.* Let $`0\lt y\lt \pi/(2\Lambda)`$. If $`|\operatorname{Im}z|\le y`$ and $`\operatorname{Re}z\ge X(y)`$, then $`\operatorname{Re}(c\,p^z)=c\,p^{\operatorname{Re}z}\cos(\Lambda\operatorname{Im}z)\gt K`$. By Lemma 6 the formulas $`C_pw^\alpha e^{-w}h(w)`$ and $`C_p^pw^{\alpha p}e^{-pw}h(w)^p`$ continue $`u`$ and $`F`$ analytically to a neighbourhood of this set. By $`u(-z)=u(z)`$ the same holds for $`\operatorname{Re}z\le-X(y)`$.

*A first strip.* If $`u,F`$ are analytic near the real points $`x+1,x+2`$, then $`F(z)=u''(z+1)+2F(z+1)-F(z+2)`$ continues $`F`$ to a neighbourhood of $`x`$. Since $`F(x)\gt 0`$, also $`u=F^{1/p}`$ is analytic near $`x`$. Going left from the right tail by unit steps, $`u`$ and $`F`$ are analytic near every real point. With the tails and compactness they are analytic in some strip $`|\operatorname{Im}z|\lt y_0`$, $`y_0\gt 0`$.

*The critical height.* Let $`y_*\le\pi/(2\Lambda)`$ be the largest number such that $`u,F`$ are analytic in $`\mathcal S_*=\{|\operatorname{Im}z|\lt y_*\}`$. By the identity theorem $`F^b=u^a`$ and

```math
F(z)=u''(z+1)+2F(z+1)-F(z+2)\tag{10}
```

hold in $`\mathcal S_*`$. Suppose $`y_*\lt \pi/(2\Lambda)`$. Let $`\Sigma`$ be the set of $`z`$ with $`\operatorname{Im}z=y_*`$ near which $`u`$ or $`F`$ has no analytic continuation from $`\mathcal S_*`$. $`\Sigma`$ is closed, and by the tails it is bounded. If it were empty, then by compactness and the symmetry $`u(\bar z)=\overline{u(z)}`$ the functions would extend to a larger strip. So $`\Sigma\ne\emptyset`$, and there is $`z_1\in\Sigma`$ with $`z_1+n\notin\Sigma`$ for all integers $`n\ge1`$. For $`n\ge-1`$ let $`\zeta`$ be in the half disc $`D^-=\{|\zeta|\lt \epsilon_n,\operatorname{Im}\zeta\lt 0\}`$ and

```math
F_n(\zeta)=F(z_1-n+\zeta),\qquad u_n(\zeta)=u(z_1-n+\zeta).
```

We show that for each $`n\ge1`$ the function $`F_n`$ has no analytic continuation to $`\zeta=0`$. This contradicts the left tail at height $`y_*`$ and proves $`y_*=\pi/(2\Lambda)`$.

*Start.* By (10) $`F_0`$ is analytic at $`0`$, because $`u,F`$ are analytic at $`z_1+1`$ and $`z_1+2`$. So $`u_0`$ is not. If $`F_0(0)\ne0`$ then $`u_0`$, a constant root of unity times a branch of $`F_0^{1/p}`$, would be analytic. So $`F_0`$ has a zero of some order $`m\ge1`$ (it is not identically zero), $`u_0=\zeta^{m/p}\cdot`$(analytic, nonzero at $`0`$), and $`m/p=mb/a`$ is not an integer.

*Puiseux series.* By (10) for $`n\ge0`$

```math
F_{n+1}=u_n''+2F_n-F_{n-1},\qquad u_n^a=F_n^b.\tag{11}
```

By induction every $`F_n,u_n`$ is given in a half disc by a convergent series in $`\zeta^{1/q}`$ with some $`q=a^k`$ and finitely many negative exponents. (Sums and derivatives keep this form. A nonzero series with leading exponent $`e`$ has the $`b/a`$-th power $`\zeta^{eb/a}`$ times a convergent series.) All exponents lie in $`\mathbb Z[1/a]`$. Such a function continues analytically to $`0`$ if and only if all exponents with nonzero coefficient are nonnegative integers. Call an exponent *bad* if it is negative or not an integer. Let $`e(f)`$ be the smallest exponent of $`f`$ and $`\nu(f)`$ its smallest bad exponent, $`\nu(f)=\infty`$ if there is none. So $`\nu(F_{-1})=\nu(F_0)=\infty`$ and $`0\lt \nu(u_0)=m/p\lt \infty`$. Let $`s_*=2p/(p-1)\gt 2`$.

We claim that for every $`n\ge0`$, $`F_{n+1}\not\equiv0`$, $`\nu(F_{n+1})\lt \infty`$, and

* (A) if $`\nu(F_n)\gt 0`$ then $`\nu(F_{n+1})=\nu(u_n)-2`$ and $`-2\lt \nu(F_{n+1})\lt \min(\nu(F_n),\nu(F_{n-1}))`$,
* (B) if $`\nu(F_n)=-s\lt 0`$, with $`0\lt s\lt s_*`$, then $`\nu(F_{n+1})=e(F_{n+1})=-s'`$, $`s'=\frac sp+2`$, $`s\lt s'\lt s_*`$.

A bad exponent is not $`0`$, so these are all cases, and by induction the hypothesis $`s\lt s_*`$ in (B) holds since $`2\lt s_*`$.

*Case (A).* All exponents of $`F_n`$ are $`\ge0`$. We first show $`0\lt \nu(u_n)`$ and $`\nu(u_n)\le\nu(F_n)`$, with $`\nu(u_n)\lt \infty`$. For $`n=0`$ this is known. Let $`n\ge1`$, so $`\nu(F_n)\lt \infty`$, and let $`e=e(F_n)\ge0`$.
 - If $`e`$ is not an integer then $`\nu(F_n)=e`$ and $`u_n`$ has the leading exponent $`e/p`$. Suppose $`e/p=j`$ is an integer. Then $`e=ja/b\in\mathbb Z[1/a]`$. As $`\gcd(a,b)=1`$, $`b`$ divides $`j`$, and $`e`$ is an integer, a contradiction. So $`\nu(u_n)=e/p\in(0,e)`$.
 - If $`e`$ is an integer and $`e/p`$ is not, then $`e\gt 0`$ and $`\nu(u_n)=e/p\lt e\lt \nu(F_n)`$.
 - If $`e`$ and $`e/p`$ are integers, write $`F_n=\zeta^e(A(\zeta)+\beta\zeta^{\nu(F_n)-e}+\text{higher})`$ with a polynomial $`A`$ in $`\zeta`$, $`A(0)\ne0`$, $`\beta\ne0`$. The $`1/p`$-th power of the bracket is an analytic function plus $`\frac\beta pA(0)^{1/p-1}\zeta^{\nu(F_n)-e}`$ plus higher exponents. So $`\nu(u_n)=\nu(F_n)-(e-e/p)`$. This is not an integer, it is positive, and it is at most $`\nu(F_n)`$.

Let $`\nu=\nu(u_n)`$, positive and not an integer. The exponents of $`u_n`$ below $`\nu`$ are nonnegative integers and give nonnegative integers in $`u_n''`$ (the exponents $`0,1`$ disappear). The term with $`\nu`$ gives $`\zeta^{\nu-2}`$ with the factor $`\nu(\nu-1)\ne0`$. So $`\nu(u_n'')=\nu-2`$. By (A) or the start, $`\nu(F_{n-1})\geq\nu(F_n)`$, so $`\nu-2\lt \nu(F_n)\le\nu(F_{n-1})`$. By (11) $`\nu(F_{n+1})=\nu-2\gt -2`$.

*Case (B).* Now $`e(F_n)=-s`$ and $`n\ge1`$. The leading exponent of $`u_n`$ is $`-s/p`$, and that of $`u_n''`$ is $`-s'`$ with the factor $`\frac sp(\frac sp+1)\ne0`$. Since $`s\lt s_*=\frac{s_*}p+2`$, we have $`s\lt s'\lt s_*`$. The exponents of $`F_n`$ are at least $`-s`$. Those of $`F_{n-1}`$ are $`\ge0`$ or at least $`-s`$, by (A) or (B) at the previous step. So (11) has the leading exponent $`-s'`$.

This proves the claim. In particular $`\nu(F_n)\lt \infty`$ for all $`n\ge1`$, as was to be shown. The relation $`F^b=u^a`$ on $`\mathcal S`$ follows from the identity theorem. $`\square`$

## 8. The limit at large height

By Lemma 7 the functions $`h(w)=u/(C_pw^\alpha e^{-w})`$ and $`H(w)=F/(C_p^pw^{\alpha p}e^{-pw})`$, with $`w=c\,p^z`$ and principal powers of $`w`$, are analytic on $`\{\operatorname{Re}w\gt 0\}`$. They satisfy (7) and $`H^b=h^a`$ there, and on $`\operatorname{Re}w\gt K`$ they are the functions of Lemma 5.

**Lemma 8.** There are analytic functions $`g,G`$ on $`\{\operatorname{Re}w\gt 0\}`$ with $`G^b=g^a`$, $`G=g^p`$ and $`|g-1|\le Ae^{-g_1\operatorname{Re}w}\le\frac12`$ on $`\{\operatorname{Re}w\gt K\}`$, and

```math
G(w)=(g-2g'+g'')(pw)+2P\,e^{-g_1w}G(pw)-P^2e^{-g_2w}G(p^2w)\qquad(\operatorname{Re}w\gt 0).\tag{12}
```

Moreover, for every $`A'\ge A_0`$ there is $`K'`$ such that for $`K\ge K'`$ the solution of (12) on $`\{\operatorname{Re}w\gt K\}`$ with $`G=g^p`$ and $`|g-1|\le A'e^{-g_1\operatorname{Re}w}`$ is unique.

*Proof.* *Uniqueness.* Let $`(g_j)_{j\ge0}`$ and $`(\hat g_j)_{j\ge0}`$ be two sequences of analytic functions on $`\Omega`$ with $`|g_j-1|,|\hat g_j-1|\le A'e^{-g_1\operatorname{Re}w}`$ and, with $`G_j=g_j^p`$,

```math
G_j(w)=(g_{j+1}-2g_{j+1}'+g_{j+1}'')(pw)+2P\,e^{-g_1w}G_{j+1}(pw)-P^2e^{-g_2w}G_{j+2}(p^2w),
```

and the same for $`\hat g_j`$. The estimates of Lemma 5, with the sup norm in place of $`\|\cdot\|`$, give $`\sup_j\sup_\Omega|g_j-\hat g_j|\le\theta\sup_j\sup_\Omega|g_j-\hat g_j|`$ with $`\theta\lt 1`$ if $`K`$ is large, depending on $`A'`$. So the sequences agree. In particular, a sequence of this kind agrees with its own shift $`(g_{j+1})_j`$, so it is constant in $`j`$. A constant sequence is a solution of (12).

*Limit on $`\Omega`$.* Let $`T_N=2\pi N\,b^N`$ for $`N\ge1`$, so $`T_N\to\infty`$ also if $`b=1`$. For $`N\ge j+3`$ the numbers $`g_1p^jb^N`$ and $`g_2p^jb^N`$ are integers, so $`e^{-ig_1p^jT_N}=e^{-ig_2p^jT_N}=1`$. Put $`g_{j,N}(w)=h(w+ip^jT_N)`$, $`G_{j,N}(w)=H(w+ip^jT_N)`$ for $`\operatorname{Re}w\gt 0`$. On $`\Omega`$ all $`g_{j,N}`$ are bounded by $`\frac32`$. By Montel's theorem and a diagonal choice there is a subsequence of $`N`$ along which $`g_{j,N}\to g_j`$ locally uniformly on $`\Omega`$ for every $`j\ge0`$. Lemma 5 gives $`|g_j-1|\le Ae^{-g_1\operatorname{Re}w}`$, since $`1/|w+ip^jT_N|\to0`$. In (7) at $`w+ip^jT_N`$ the arguments on the right are $`pw+ip^{j+1}T_N`$ and $`p^2w+ip^{j+2}T_N`$, the phases are $`1`$, and the terms with $`1/w`$ and $`1/w^2`$ tend to $`0`$. So the $`g_j`$ satisfy the system above, and $`g_j=g`$ for all $`j`$.

*Going down.* Suppose that for some $`K'\in(0,K]`$ and all $`j`$, along the subsequence, $`g_{j,N}`$ and $`G_{j,N}`$ converge locally uniformly on $`\{\operatorname{Re}w\gt K'\}`$ to limits $`g,G`$ that do not depend on $`j`$. This holds for $`K'=K`$. By (7) $`G_{j,N}`$ converges locally uniformly on $`\{\operatorname{Re}w\gt K'/p\}`$, and the limit continues $`G`$ and satisfies (12). Since $`|g_{j,N}|^a=|G_{j,N}|^b`$, the $`g_{j,N}`$ are locally bounded there. They converge on the open subset $`\{\operatorname{Re}w\gt K'\}`$. By Vitali's theorem they converge locally uniformly on $`\{\operatorname{Re}w\gt K'/p\}`$. The relation $`G^b=g^a`$ passes to the limit. Repeating this gives all of $`\{\operatorname{Re}w\gt 0\}`$. $`\square`$

**Corollary.** The order of every zero of $`G`$ in $`\{\operatorname{Re}w\gt 0\}`$ is divisible by $`a`$. Indeed $`b\cdot\operatorname{ord}G=a\cdot\operatorname{ord}g`$ and $`\gcd(a,b)=1`$, and $`G\not\equiv0`$.

It remains to find a simple zero of $`G`$. This function does not depend on $`u`$ or $`c`$.

## 9. The simple zero for $`p=3/2`$

Let $`\mathcal E`$ be the smallest set of real numbers that contains $`0`$ and is closed under addition and under $`\lambda\mapsto p\lambda`$, $`\lambda\mapsto p\lambda+g_1`$, $`\lambda\mapsto p^2\lambda+g_2`$. Its positive elements are at least $`g_1`$, and it has finitely many elements below every bound. (An element is built from $`0`$ by these operations. Each addition of positive elements and each shift adds at least $`g_1`$, and each multiplication of a positive element by $`p`$ adds at least $`(p-1)g_1`$.) Look for

```math
g=\sum_{\lambda\in\mathcal E}a_\lambda e^{-\lambda w},\qquad G=\sum_{\lambda\in\mathcal E}b_\lambda e^{-\lambda w},\qquad a_0=b_0=1,\qquad G=g^p.
```

Equation (12) is equivalent to $`g=G^{1/p}`$ and

```math
b_\mu=a_{\mu/p}(1+\mu/p)^2+2P\,b_{(\mu-g_1)/p}-P^2\,b_{(\mu-g_2)/p^2}\qquad(\mu\gt 0),\tag{13}
```

where coefficients with an index outside $`\mathcal E`$ are zero. This determines all coefficients one after the other, since the indices on the right are smaller than $`\mu`$ and $`a_\mu`$ depends on $`b_\nu`$ with $`\nu\le\mu`$.

*Convergence.* For $`\sigma\gt 0`$ and $`L\gt 0`$ let $`B_L=\sum_{0\lt \lambda\le L}|b_\lambda|e^{-\lambda\sigma}`$ and $`A_L`$ the same sum for $`a_\lambda`$. The coefficients of $`(1+x)^{1/p}-1`$ are bounded in absolute value by those of $`1-(1-x)^{1/p}`$, which are nonnegative. So $`A_L\le1-(1-B_L)^{1/p}`$ if $`B_L\lt 1`$. By (13), using $`p\lambda=\lambda+(p-1)\lambda`$ and $`\lambda\ge g_1`$, $`B_L\le\Psi(B_{L/p})`$ with

```math
\Psi(\beta)=q\,\big(1-(1-\beta)^{1/p}\big)+2Pe^{-g_1\sigma}\big(1+e^{-(p-1)g_1\sigma}\beta\big)+P^2e^{-g_2\sigma}\big(1+e^{-(p^2-1)g_1\sigma}\beta\big),\tag{14}
```

$`q=\sup_{\lambda\ge g_1}(1+\lambda)^2e^{-(p-1)\lambda\sigma}`$. $`\Psi`$ is increasing. If $`\Psi(\beta)\le\beta\lt 1`$ for some $`\beta\gt 0`$, then $`B_L\le\beta`$ for all $`L`$ by induction, because $`B_L=0`$ for $`L\lt g_1`$. In this case both series converge absolutely and uniformly on $`\operatorname{Re}w\ge\sigma`$, with $`\sum_{\lambda\gt 0}|b_\lambda|e^{-\lambda\sigma}\le\beta`$ and $`\sum_{\lambda\gt 0}|a_\lambda|e^{-\lambda\sigma}\le1-(1-\beta)^{1/p}`$. Then $`g`$ and $`G`$ solve (12) for $`\operatorname{Re}w\ge\sigma`$, $`G=g^p`$, and since every $`\lambda\gt 0`$ in $`\mathcal E`$ is at least $`g_1`$,

```math
|g(w)-1|\le C_\sigma e^{-g_1\operatorname{Re}w},\qquad C_\sigma=e^{g_1\sigma}\big(1-(1-\beta)^{1/p}\big)\qquad(\operatorname{Re}w\ge\sigma).
```

The constant $`C_\sigma`$ can be larger than the $`A`$ of Lemma 5. So we use the uniqueness part of Lemma 8 with $`A'=\max(A,C_\sigma)`$ and a correspondingly larger $`K\ge\sigma`$. Both the function of Lemma 8 and the series satisfy the bound with $`A'`$ on this smaller half plane, so they agree there. By the identity theorem they agree on $`\operatorname{Re}w\ge\sigma`$. Hence the functions of Lemma 8 are given by the two series for $`\operatorname{Re}w\ge\sigma`$.

*Numbers for $`p=3/2`$.* Here $`g_1=3/4`$, $`g_2=15/8`$, $`P=(3/2)^6=729/64`$, and all $`a_\lambda,b_\lambda`$ are rational. Take $`\sigma_0=5.4`$ and $`\beta=0.7`$. The supremum $`q`$ is attained at $`\lambda=3/4`$, since $`\frac2{1+\lambda}\le\frac87\lt \frac{\sigma_0}2`$. The program computes an upper bound with outward rounding and finds $`\Psi(0.7)\le0.6619`$ and $`C_{\sigma_0}\le31.7`$. The size of $`C_{\sigma_0}`$ plays no role, only that it is finite.

**Lemma 9.** Let $`p=3/2`$ and $`w_0=4.0795753826+3.8224233671\,i`$. In the disc $`|w-w_0|\lt 0.05`$ the function $`G`$ has exactly one zero, and it is simple.

*Proof (computer assisted).* For $`|w-w_0|\le0.05`$ we have $`p\operatorname{Re}w\ge6.04\gt \sigma_0`$. So (12) and the two series at $`pw`$ and $`p^2w`$ give an absolutely convergent series for $`G`$ in this disc,

```math
G(w)=\sum_\lambda\Big(a_\lambda(1+\lambda)^2e^{-p\lambda w}+2P\,b_\lambda e^{-(p\lambda+g_1)w}-P^2b_\lambda e^{-(p^2\lambda+g_2)w}\Big).
```

The program sums all terms with $`\lambda\le L=20`$ from exact rational coefficients with ball arithmetic. Let $`s=\operatorname{Re}w_0-0.05`$. The rest of the $`k`$-th derivative, $`k=0,1,2`$, over $`\lambda\gt L`$ is bounded by the majorant. For the first group the bound is

```math
\sup_{\lambda\ge L}(1+\lambda)^2(p\lambda)^ke^{-\lambda(ps-\sigma_0)}\cdot\sum_{\lambda\gt 0}|a_\lambda|e^{-\lambda\sigma_0}.
```

The supremum is attained at $`\lambda=L`$, because the logarithmic derivative is at most $`\frac{2+k}\lambda-(ps-\sigma_0)`$ and $`L(ps-\sigma_0)\ge4`$. The other two groups are bounded in the same way, with $`(p\lambda+g_1)^k`$ and $`(p^2\lambda+g_2)^k`$ and the exponents $`ps-\sigma_0`$ and $`p^2s-\sigma_0`$. The program gets

```math
|G(w_0)|\le0.00063,\qquad|G'(w_0)|\ge0.6095,\qquad|G''|\le3.993\ \text{ on }|w-w_0|\le0.05.
```

The first number is almost entirely the bound for the omitted terms $`\lambda\gt L`$. In floating point $`|G(w_0)|`$ is about $`4\cdot10^{-12}`$, $`|G'(w_0)|`$ about $`0.628`$ and $`|G''|`$ at most about $`0.3`$ on the disc, so the certified bounds are generous. On $`|w-w_0|=0.05`$ they give $`|G(w)-G'(w_0)(w-w_0)|\le0.00063+3.993\cdot\frac{0.05^2}2\lt 0.0057\lt 0.030\lt |G'(w_0)|\cdot0.05`$. By Rouché's theorem $`G`$ has as many zeros in the disc as the linear function, one with multiplicity. $`\square`$

*Proof of Theorem 1.* If the limit existed for some $`u\in\mathcal U_{3/2}`$, then by the Corollary (with $`a=3`$) every zero of $`G`$ in $`\operatorname{Re}w\gt 0`$ would have an order divisible by $`3`$. Lemma 9 gives a zero of order one. $`\square`$

## 10. The simple zero for $`p\ge5/2`$

**Lemma 10.** For every real $`p\ge5/2`$ the function $`G`$ defined by the series of Section 9 (and continued by (12)) has a simple zero in $`\{\operatorname{Re}w\gt 0\}`$.

*Proof.* Let $`S=2P=2p^{2p/(p-1)}`$ and $`t=\frac3{2S}`$. The derivative of $`\log S`$ in $`p`$ is $`\frac{2(p-1-\log p)}{(p-1)^2}\gt 0`$, and $`S(5/2)=2(5/2)^{10/3}\ge42`$ since $`(5/2)^{10}\ge21^3`$. So $`t\le\frac1{28}`$. Note $`1+g_1=p^2-p+1\le p^2`$. Let $`\sigma_-=\frac{\log(1/t)}{g_1}`$, so $`e^{-g_1\sigma_-}=t`$, and $`\sigma_1=(p-\frac34)\sigma_-`$.

*Majorant at $`\sigma_1`$ with $`\beta=\frac15`$.* In (14), $`q=(1+g_1)^2e^{-(p-1)g_1\sigma_1}`$, because $`\frac2{1+\lambda}\le(p-1)\sigma_1`$ for $`\lambda\ge g_1`$. (This follows from $`\frac{2g_1}{1+g_1}\le2\le(p-1)(p-\frac34)\log28`$.) So $`q\le p^4t^{(p-1)(p-3/4)}\le p^4\,28^{-\frac74(p-1)}`$. This decreases in $`p\ge\frac52`$ since $`\frac4p\le1.6\lt \frac74\log28`$, and at $`p=\frac52`$ it is at most $`0.01`$. Further $`Se^{-g_1\sigma_1}=\frac32t^{p-7/4}`$ and $`\frac{S^2}4e^{-g_2\sigma_1}=\frac9{16}t^{(p-3/4)(p+1)-2}`$, where the last exponent is at least $`4`$. As $`1-(1-\beta)^{1/p}\le\beta`$ and the two factors $`1+e^{-\cdots}\beta`$ are at most $`\frac65`$,

```math
\Psi(\tfrac15)\le\frac{0.01}5+\frac65\cdot\frac32\cdot28^{-3/4}+\frac65\cdot\frac9{16}\cdot28^{-4}\le\frac15 .
```

Let $`B=\sum_{\lambda\gt 0}|b_\lambda|e^{-\lambda\sigma_1}\le\frac15`$ and $`A`$ the same sum for $`a_\lambda`$. By the mean value theorem $`A\le1-(1-B)^{1/p}\le\frac B{p(1-B)}\le\frac{5B}{4p}\le\frac B2`$. So $`B\le\frac q2B+\frac95t^{p-7/4}+\frac{27}{40}t^{(p-3/4)(p+1)-2}`$. The last exponent exceeds $`p-\frac74`$ by $`p^2-\frac34p-1\ge3`$. This gives $`B\le\frac{37}{20}t^{p-7/4}`$.

*Rouché.* Put $`\xi=Se^{-g_1w}`$ and consider the region $`|\xi+1|\le\frac12`$ with $`|\operatorname{Im}g_1w-\pi|\lt \pi`$. The map $`w\mapsto\xi`$ is injective there and has a nonzero derivative. In this region $`|\xi|\le\frac32`$, so $`\operatorname{Re}w\ge\sigma_-\gt 0`$, and $`p\operatorname{Re}w\ge p\sigma_-\gt \sigma_1`$. By (12) $`G(w)=1+\xi+R(w)`$ with

```math
R(w)=\sum_{\lambda\gt 0}a_\lambda(1+\lambda)^2e^{-p\lambda w}+\xi\,(G(pw)-1)-P^2e^{-g_2w}G(p^2w).
```

 - Since $`p\sigma_-=\sigma_1+\frac34\sigma_-`$, the first sum is at most $`\sup_{\lambda\ge g_1}(1+\lambda)^2t^{3\lambda/(4g_1)}\cdot A`$. The supremum is attained at $`g_1`$, because $`\frac{2g_1}{1+g_1}\le2\le\frac34\log28`$. With $`A\le\frac54\cdot\frac{37}{20}\cdot\frac1pt^{p-7/4}`$ and $`(1+g_1)^2\le p^4`$ this is at most $`\frac{37}{16}p^3t^{p-1}\le\frac{37}{16}p^328^{-(p-1)}`$. It decreases in $`p\ge\frac52`$ since $`\frac3p\le\frac65\lt \log28`$. So it is at most $`\frac{37}{16}(\frac52)^328^{-3/2}`$.
 - The second term is at most $`\frac32t^{3/4}B\le\frac3{10}28^{-3/4}`$.
 - The third is at most $`\frac{S^2}4t^{p+1}\cdot\frac65=\frac{27}{40}t^{p-1}\le\frac{27}{40}28^{-3/2}`$.

The sum is at most $`0.2731\lt \frac12`$ (checked exactly by the program). On the boundary $`|\xi+1|=\frac12\gt |R|`$. So $`G`$ has as many zeros in the region as $`1+\xi`$, one with multiplicity. $`\square`$

*Proof of Theorem 2.* Let $`p=a/b\ge5/2`$ be rational in lowest terms, so $`a\ge2`$. The function of Lemma 10 is the function of Lemma 8 by the uniqueness argument in Section 9. If the limit existed, its simple zero would contradict the Corollary, since $`1`$ is not divisible by $`a`$. $`\square`$

## 11. What is written proof and what is computed

The written proof covers Sections 2 to 8, the reduction in Section 9 and Section 10. The computer part of Theorem 1 is only Lemma 9 with the number $`\Psi(0.7)`$. Sections 3 to 6 are a long hand proof that no program verifies. Inequality (ii) of Lemma 3 and inequality (9) of Lemma 6 were tested in floating point on random oscillating tails (`src/lemma_test.py`), which is evidence and not a proof. No pulse profile is computed and no uniqueness of pulses is used. The program also tests the algebra of (7), the phases, the exponent rule of Lemma 7 on exact examples, and the constants of Section 10.

**What stays open.** Nothing stays open for the question itself, which is about $`p=3/2`$. Not treated here are irrational $`p`$ and rational $`p\lt 5/2`$ other than $`3/2`$. No lower bound for the size of the modulation of the coefficient is proved. For $`p\ge48`$ the proposers proved nonconstancy for all real $`p`$ by a different method.
