# The sharp coefficient for a Dolinar receiver on a mean displacement budget

## 0. Statement

**Model.** Fix a horizon $`T\gt 0`$ (the mean number of signal photons). The question is the case $`T=1`$. A sign $`H=\pm1`$ with equal priors is sent. The control $`u_t`$ is a deterministic real function of time and of the strictly earlier click times, bounded by a constant that may depend on the policy. Given $`H`$ and the past, clicks have intensity $`(H-u_t)^2`$. At time $`T`$ the more probable sign is chosen. $`P(B)`$ is the infimum of the error probability subject to $`E\int_0^Tu_t^2dt\le B`$. Put

```math
A=\sqrt{1-e^{-4T}},\quad P_*=\tfrac{1-A}2,\quad K=e^{4T}-1,\quad R(B)=\frac{P(B)-P_*}{e^{4T}A\,e^{-8B}} .
```

**Limit equation.** For a continuous $`f`$ on $`(0,\infty)`$ with at most logarithmic growth at infinity put

```math
N_f(x,z)=f(x)-f(z)-\tfrac1{16}(z^2-x^2)^2-1,\qquad F[f](x)=\max_{z\ge x}\frac{N_f(x,z)}{x+z}\qquad(x\gt 0).
```

The maximum exists, because the quotient is continuous in $`z`$ and tends to $`-\infty`$ as $`z\to\infty`$.

**Theorem 1.** (a) There is exactly one $`W\in C^1(0,\infty)`$ with $`W'=F[W]`$ and $`W(x)+\frac12\ln x\to0`$ as $`x\to\infty`$. It has a finite limit $`W(0)`$ at $`0`$.
(b) For every $`T\gt 0`$ the limit of $`R(B)`$ as $`B\to\infty`$ exists and

```math
\lim_{B\to\infty}R(B)=R_\infty:=\tfrac18e^{8W(0)-1}.
```

It does not depend on $`T`$. In particular this holds for the question, $`T=1`$.
(c) $`0.3794259881068\le W(0)\le0.3794259881073`$ and $`0.95692176912\le R_\infty\le0.95692176913`$.
(d) For $`x\ge0`$ let $`\hat z(x)`$ be the maximizer in $`F[W](x)`$. It is unique. Put $`\hat v=(x+\hat z)/2`$. The limit is attained by the policies $`u=\mathrm{sign}(x_t)/(\epsilon\hat v(|x_t|/\epsilon))`$ until $`|x_t|\ge M\epsilon`$ and $`u=1/x_t`$ afterwards, where $`x_t`$ is the posterior mean of $`H`$ and $`\epsilon\to0`$ first, then $`M\to\infty`$. Their normalized excess $`A^3e^{4T}\epsilon^{-4}(P-P_*)`$ tends to $`1/8`$.

Parts (a), (b), (d) are proved below by hand. Part (c) is a computer-assisted proof with exact integer arithmetic (Section 6). Polynomial identities marked [I] are checked exactly by `verify.py`, claim 1.

**Notation.** $`q=1-x^2`$, $`\lambda=1+u^2-2ux`$, $`v=1/u`$ for $`u\ne0`$, $`\tau=e^{-4(T-t)}`$, $`a=q\tau`$, $`c=1-u^2`$, $`\rho=1/\tau-1`$, $`s=\rho+x^2`$, $`p=(1-ux)^2/(1+u^2)`$. $`C`$ is a constant that may change from line to line. It never depends on the policy, on $`\epsilon`$ or on the bound of the control.

## 1. The posterior and the exact loss rate

Let $`x_t=E[H\mid\text{record to }t]`$. Without a click the log likelihood ratio of $`+`$ against $`-`$ has derivative $`(1+u)^2-(1-u)^2=4u`$. A click multiplies the ratio by $`(1-u)^2/(1+u)^2`$. As $`x=\tanh(\frac12\cdot`$ log ratio$`)`$, between clicks $`\dot x=2uq`$, and at a click

```math
x\to x_+=\frac{x(1+u^2)-2u}{\lambda}.
```

The click intensity given the record alone is $`\frac{1+x}2(1-u)^2+\frac{1-x}2(1+u)^2=\lambda`$. (These filter equations are standard and are in the proposers' note.) We have $`\lambda=(u-x)^2+q=u^2q+(1-ux)^2`$ and $`\lambda\ge(1-|x|)(1+u^2)`$. If $`|x|\lt 1`$ then $`\lambda\ge q\gt 0`$. If $`|x|=1`$ then $`x`$ stays constant and the record contributes nothing below. The following hold identically [I].

```math
x_++x=-\frac{2(u-x)(1-ux)}\lambda,\qquad x_+-(x-2v)=\frac{2(1-ux)^2}{u\lambda},\qquad 1-x_+^2=\frac{q\,c^2}{\lambda^2}.\tag{1}
```

With $`L=q(1-ux)^2/\lambda`$,

```math
4uxq+\lambda(x_+^2-x^2)=4(q-L),\qquad \lambda(x_+^2-x^2)^2=16L\cdot\frac{u^2q}{\lambda}\cdot\frac{(u-x)^2}\lambda\le16L.\tag{2}
```

**Dynkin formula.** For $`f(t,x)`$ that is $`C^1`$ in $`t`$ and locally Lipschitz and piecewise $`C^1`$ in $`x`$ write $`\mathcal Gf=f_t+2uqf_x+\lambda(f(t,x_+)-f(t,x))`$. For a bounded control the intensity is bounded, the path is absolutely continuous between clicks, and $`E f(\sigma,x_\sigma)-f(0,x_0)=E\int_0^\sigma\mathcal Gf\,dt`$ for every bounded stopping time $`\sigma`$ up to which $`f`$ is bounded and Lipschitz. We use functions whose only kink in $`x`$ is at $`x=0`$. On the set of times with $`x_t=0`$ we have $`\dot x_t=0`$ for almost every such time, hence $`u_t=0`$ there. So the value given to $`f_x`$ at $`x=0`$ plays no role, and $`x_t=0`$ occurs only together with $`u_t=0`$, up to a null set of times.

**Lemma 1 (loss rate).** Let $`V(t,x)=\sqrt{1-q\tau}`$. For every policy $`P-P_*=E\int_0^T\ell\,dt`$ with

```math
\ell=\frac{2a(1-ux)^2}{V\,[\lambda+ac+V\sqrt{\lambda^2-ac^2}\,]}\ \ge\ \frac{a(1-ux)^2}{V(\lambda+ac)}\ \ge\ \tfrac12e^{-4T}L\ \ge0\qquad(|x|\lt 1,\ t\lt T).\tag{3}
```

*Proof.* The error is $`(1-E|x_T|)/2`$, and $`V(T,x)=|x|`$, $`V(0,0)=A`$. So $`P-P_*=\frac12(V(0,0)-EV(T,x_T))`$. $`V`$ is smooth for $`t\lt T`$. Apply the Dynkin formula up to $`T'\lt T`$ and let $`T'\uparrow T`$. This gives the claim with $`\ell=-\frac12\mathcal GV`$, once $`\ell\ge0`$ is known (monotone convergence). Now $`V_t=-2a/V`$, $`V_x=x\tau/V`$, and by (1) $`\lambda V(t,x_+)=\sqrt{\lambda^2-ac^2}`$. Using $`\lambda(1-a)+2a(1-ux)=\lambda+ac`$ [I],

```math
2\ell=\frac{2a-2uax+\lambda(1-a)}V-\sqrt{\lambda^2-ac^2}=\frac{\lambda+ac}V-\sqrt{\lambda^2-ac^2}.
```

Since $`(\lambda+ac)^2-(1-a)(\lambda^2-ac^2)=4a(1-ux)^2`$ [I], rationalizing gives the equality in (3). By (1) $`\lambda^2-qc^2=\lambda^2x_+^2\ge0`$, so $`\lambda\ge\sqrt q|c|\ge a|c|`$, because $`a\le q\le\sqrt q`$. Hence $`0\le\lambda+ac\le2\lambda`$. It is positive: equality to $`0`$ would force $`c\ne0`$ and $`\sqrt q=a`$, so $`q=1`$, $`a=1`$, which needs $`t=T`$. The same identity shows $`V\sqrt{\lambda^2-ac^2}\le\lambda+ac`$, which gives the first inequality. The second follows from $`V\le1`$, $`\lambda+ac\le2\lambda`$ and $`\tau\ge e^{-4T}`$. $`\square`$

**Lemma 2 (concentration).** Let $`m(t)=1-e^{-4t}`$ and $`D=E\int_0^TL\,dt`$. Then $`D\le2e^{4T}(P-P_*)`$, and

```math
\sup_{t\le T}E|x_t^2-m(t)|\le C(\sqrt D+D),\qquad \Pr\big(\sup_{t\le T}|x_t^2-m(t)|\gt \delta\big)\le C_\delta D .
```

*Proof.* The first bound is (3). By (2) the process $`Y=e^{4t}(x_t^2-m(t))`$ has drift $`-4e^{4t}L`$, because $`4(q-L)-4(1-m)=-4(x^2-m)-4L`$. Its martingale part $`M`$ has $`EM_T^2=E\int e^{8t}(x_+^2-x^2)^2\lambda\,dt\le16e^{8T}D`$. So $`E|Y_t|\le4e^{4T}\sqrt D+4e^{4T}D`$. For the supremum use Doob's inequality for $`M`$ and Markov's inequality for $`4e^{4T}\int L\,dt`$. $`\square`$

## 2. The limit equation

**Lemma 3 (comparison).** Let $`0\le\alpha\lt X`$ and let $`f,h`$ be continuous on $`(\alpha,\infty)`$ with at most logarithmic growth and with left derivatives on $`(\alpha,X]`$ such that there $`f'\le F[f]`$ and $`h'\ge F[h]`$. If $`h-f\le M`$ on $`[X,\infty)`$ then $`h-f\le M`$ on $`(\alpha,\infty)`$.

*Proof.* Put $`d=h-f`$ and, for $`\delta\gt 0`$, $`e=d+\delta(x-X)`$ on $`(\alpha,X]`$ and $`e=d`$ beyond. Suppose $`e(x)\gt M`$ for some $`x\lt X`$. Let $`x_1`$ be the supremum of such $`x`$. By continuity $`e(x_1)=M`$, $`e\le M`$ on $`[x_1,\infty)`$, and $`e\gt M`$ at points arbitrarily close to $`x_1`$ from the left. So the left derivative satisfies $`e'(x_1)\le0`$, that is $`d'(x_1)\le-\delta`$. On the other hand, for $`z\ge x_1`$, $`d(z)\le M+\delta(X-z)_+\le M+\delta(X-x_1)=d(x_1)`$. Let $`z`$ be a maximizer in $`F[f](x_1)`$. Then

```math
d'(x_1)\ge F[h](x_1)-F[f](x_1)\ge\frac{N_h(x_1,z)-N_f(x_1,z)}{x_1+z}=\frac{d(x_1)-d(z)}{x_1+z}\ge0,
```

a contradiction. So $`e\le M`$ for every $`\delta\gt 0`$. Let $`\delta\to0`$. $`\square`$

A function with $`f'\le F[f]`$ is called an upper barrier and one with $`h'\ge F[h]`$ a lower barrier. A solution is both.

**Lemma 4 (explicit barriers).** Let $`b_0=-\frac12\ln x`$, $`b_1=b_0-\frac1{8x^4}`$ and $`b_2=b_1+\frac5{16x^8}`$. Then $`b_0`$ is an upper barrier on $`(0,\infty)`$. On $`[1,\infty)`$ $`b_1`$ is a lower barrier and $`b_2`$ is an upper barrier.

*Proof.* Taking $`z=x`$ gives $`F[f](x)\ge-1/(2x)`$ for every $`f`$. This is $`b_0'`$.

*$`b_1`$.* Let $`x\ge1`$, $`z\ge x`$ and $`w=(z^2-x^2)/(4x^2)\ge0`$. Then $`b_1(x)-b_1(z)\le\frac12\ln(z/x)=\frac14\ln(1+4w)\le w`$, and $`(z^2-x^2)^2/16=x^4w^2`$. So $`N_{b_1}\le-(1-w+x^4w^2)`$, and the bracket is positive since its discriminant is $`1-4x^4\lt 0`$. Also $`x+z=x+x\sqrt{1+4w}\le2x(1+w)`$. As $`(1-w+x^4w^2)-(1+w)(1-x^{-4})=(x^2w-x^{-2})^2+wx^{-4}\ge0`$,

```math
\frac{N_{b_1}(x,z)}{x+z}\le-\frac1{2x}\cdot\frac{1-w+x^4w^2}{1+w}\le-\frac1{2x}(1-x^{-4})=b_1'(x).
```

*$`b_2`$.* Let $`x\ge1`$, $`r=x^{-4}\le1`$ and take $`z=x\sqrt{1+4r}`$. Then $`\frac14\ln(1+4r)\ge r-2r^2`$. Further $`-\frac r8+\frac1{8z^4}=-\frac r8+\frac r8(1+4r)^{-2}\ge-r^2`$, and $`\frac5{16}(x^{-8}-z^{-8})\ge0`$, and $`(z^2-x^2)^2/16=r`$. So $`N_{b_2}(x,z)\ge-1-3r^2`$. With $`\sqrt{1+4r}\ge1+2r-2r^2`$ on $`[0,1]`$ we get $`x+z\ge2x(1+r-r^2)\gt 0`$. Hence

```math
F[b_2](x)\ge-\frac1{2x}\cdot\frac{1+3r^2}{1+r-r^2}\ge-\frac1{2x}(1-r+5r^2)=b_2'(x).
```

The last step is $`(1+r-r^2)(1-r+5r^2)-(1+3r^2)=6r^3-5r^4\ge0`$ on $`[0,1]`$. $`\square`$

**Lemma 5 (existence, uniqueness, tail).** Theorem 1(a) holds, except for the finiteness of $`W(0)`$, which is in Lemma 6. Moreover $`W\le b_0`$ on $`(0,\infty)`$ and $`b_1\le W\le b_2`$ on $`[1,\infty)`$.

*Proof.* For an integer $`n\ge2`$ let $`W_n=b_0`$ on $`[n,\infty)`$ and solve $`W_n'=F[W_n]`$ on $`(0,n]`$ backward from $`n`$. This is possible. $`F[f]`$ is continuous for continuous $`f`$, and for $`x\ge\alpha\gt 0`$

```math
|F[f](x)-F[h](x)|\le\sup_{z\ge x}\frac{2|f-h|}{x+z}\le\frac1\alpha\sup_{[x,\infty)}|f-h|.\tag{4}
```

So the Picard map is a contraction on backward steps of length $`\alpha/2`$, and finitely many steps reach $`\alpha`$. Then let $`\alpha\to0`$.
Lemma 3 with $`f=b_0`$ gives $`W_n\le b_0`$. Lemma 3 on $`(1,\infty)`$ with $`h=b_1`$, $`f=W_n`$ gives $`b_1\le W_n`$ on $`[1,\infty)`$ (at $`1`$ by continuity). For $`n'\gt n`$ both functions lie between $`b_1`$ and $`b_0`$ on $`[n,\infty)`$, so they differ there by at most $`1/(8n^4)`$. By Lemma 3 in both orders they differ by at most $`1/(8n^4)`$ on $`(0,\infty)`$. So $`W_n\to W`$ uniformly. By (4) $`F[W_n]\to F[W]`$ uniformly on $`[\alpha,\infty)`$. Hence $`W\in C^1`$, $`W'=F[W]`$, $`W\le b_0`$, and $`b_1\le W`$ on $`[1,\infty)`$. On $`[X,\infty)`$ we have $`W-b_2\le b_0-b_1\le1/(8X^4)`$. Lemma 3 on $`(1,\infty)`$ and $`X\to\infty`$ give $`W\le b_2`$. If $`\tilde W`$ is another solution with the same behaviour at infinity, then $`\sup_{[X,\infty)}|W-\tilde W|\to0`$, and Lemma 3 in both orders gives $`W=\tilde W`$. $`\square`$

**Lemma 6 (properties).** Extend $`W`$ to an even function on the line.
1. $`-\frac1{2x}\le W'(x)\lt 0`$ for $`x\gt 0`$.
2. $`\zeta(x):=xW'(x)+\frac12`$ satisfies $`0\le\zeta\le\frac12`$ for $`x\gt 0`$, and $`\zeta(x)\le\frac9{16}x^{-4}`$ for $`x\ge1`$.
3. $`|W'|\le\frac{17}{16}`$. So $`W(0)`$ is finite and $`W`$ is Lipschitz with constant $`\frac{17}{16}`$.
4. For every $`y\ne0`$ and every real $`\nu`$, with $`W'`$ odd,

```math
\mathcal H(y,\nu):=2\nu W'(y)+W(y-2\nu)-W(y)+\nu^2(y-\nu)^2+1\ \ge0.\tag{5}
```

 For $`y\gt 0`$ equality holds when $`2\nu-y`$ is a maximizer in $`F[W](y)`$.
5. $`W`$ is convex on $`(0,\infty)`$. The maximizer $`\hat z(x)`$ is unique, continuous on $`[0,\infty)`$, and $`\hat z\ge\frac8{17}`$. Here $`F[W](0)`$ is the maximum of $`N_W(0,z)/z`$ over $`z\gt 0`$.

*Proof.* 1. The lower bound is $`F[W]\ge-1/(2x)`$. For $`x\ge1`$, as in Lemma 4 with $`W(x)\le b_0(x)`$ and $`W(z)\ge b_1(z)`$,

```math
N_W(x,z)\le-(1-w+x^4w^2)+\tfrac1{8x^4}\le-1+\tfrac1{4x^4}+\tfrac1{8x^4}\lt 0,
```

so $`W'\lt 0`$ on $`[1,\infty)`$. Suppose $`W'`$ vanishes somewhere and let $`x_1`$ be the largest zero. Then $`W'\lt 0`$ on $`(x_1,\infty)`$. A maximizer $`z_*`$ at $`x_1`$ has $`N_W(x_1,z_*)=0`$, so $`z_*\gt x_1`$, as $`N_W(x_1,x_1)=-1`$. The derivative of $`x\mapsto N_W(x,z_*)`$ at $`x_1`$ is $`W'(x_1)+\frac14x_1(z_*^2-x_1^2)\gt 0`$. So $`N_W(x,z_*)\gt 0`$ and $`W'(x)\gt 0`$ for $`x`$ slightly above $`x_1`$, a contradiction.

2. The range is item 1. For $`x\ge1`$ the computation of Lemma 4 with the extra term gives $`W'(x)\le-\frac1{2x}(1-x^{-4}-\frac18x^{-4})`$, so $`\zeta\le\frac9{16}x^{-4}`$.

3. For $`x\ge\frac12`$ use item 1. For $`x\lt \frac12`$ take $`z=1`$. Since $`W(x)\ge W(1)`$, $`W'(x)\ge-(\frac1{16}+1)/(1+x)\ge-\frac{17}{16}`$.

4. By symmetry let $`y\gt 0`$. *Case $`\nu\ge y`$.* Put $`z=2\nu-y\ge y`$. Then $`2\nu=y+z`$, $`W(y-2\nu)=W(z)`$ and $`16\nu^2(y-\nu)^2=(z^2-y^2)^2`$ [I]. So $`\mathcal H=(y+z)W'(y)-N_W(y,z)\ge0`$ by $`W'=F[W]`$, with equality at maximizers. *Case $`0\le\nu\lt y`$.* Then $`|y-2\nu|\le y`$, so $`W(y-2\nu)\ge W(y)`$ by item 1, and $`2\nu W'(y)+1\ge1-\nu/y\ge0`$. *Case $`\nu=-\beta\lt 0`$.* Put $`z=y+2\beta`$. Then $`(z^2-y^2)^2/16=\beta^2(y+\beta)^2=\nu^2(y-\nu)^2`$. So $`\mathcal H=[(y+z)W'(y)-N_W(y,z)]-(y+z+2\beta)W'(y)\ge0`$.

5. Fix $`x\gt 0`$ and a maximizer $`z`$. If $`z\gt x`$, then for small $`\delta\gt 0`$ $`W'(x+\delta)\ge N_W(x+\delta,z)/(x+\delta+z)`$, with equality at $`\delta=0`$, and the right side has derivative

```math
\frac{W'(x)+\frac14x(z^2-x^2)}{x+z}-\frac{W'(x)}{x+z}=\frac{x(z-x)}4\gt 0
```

at $`\delta=0`$. If $`z=x`$, then $`W'(x)=-1/(2x)`$ and $`W'(x+\delta)\ge-1/(2(x+\delta))`$. In both cases the lower right derivative of the continuous function $`W'`$ is positive. So $`W'`$ is increasing and $`W`$ is convex. By monotonicity $`W'(0+)`$ exists. The maximizers are the zeros $`z\ge x`$ of the nonnegative function $`(x+z)W'(x)-N_W(x,z)`$, which is strictly convex in $`z`$, because $`W`$ is convex and $`(z^2-x^2)^2`$ is strictly convex on $`z\ge x`$. So the zero is unique. For $`x=0`$ the same function with $`W'(0+)`$ is strictly convex, nonnegative by continuity, equal to $`1`$ at $`z=0`$, and has a zero because the zeros $`\hat z(x)`$ stay bounded as $`x\to0`$ (by item 3 a maximizer satisfies $`\frac1{16}(z^2-x^2)^2\le\frac{17}8z`$). Uniqueness and local boundedness give continuity. At a maximizer, by item 3, $`-\frac{17}{16}(x+z)\le N_W(x,z)\le\frac{17}{16}(z-x)-1`$, so $`\frac{17}8z\ge1`$. $`\square`$

## 3. Lower bound for every policy

For a policy and $`\epsilon\gt 0`$ put

```math
\mu=\frac{A^3e^{4T}}{\epsilon^4},\qquad J=\mu(P-P_*),\qquad b=E\int_0^Tu^2dt-\tfrac14\ln K+\tfrac12\ln\epsilon .
```

**Proposition 7.** Let $`\epsilon_n\to0`$ and take policies with $`J_n`$ bounded and $`b_n`$ bounded above. Then $`\liminf(J_n+b_n)\ge W(0)`$. Moreover for every $`k\gt 0`$

```math
\liminf(kJ_n+b_n)\ge W(0)+\tfrac18\ln k.\tag{6}
```

*The second statement follows from the first.* Replace $`\epsilon_n`$ by $`\epsilon_n'=k^{-1/4}\epsilon_n`$. Then $`J_n'=kJ_n`$ and $`b_n'=b_n-\frac18\ln k`$.

*Proof of the first statement.* Drop the index $`n`$. Fix $`\theta\in(0,1)`$ and $`\eta\in(0,T/2)`$. Below $`C`$ may depend on $`\theta,\eta,T`$. Use the test function

```math
\Phi(t,x)=\tfrac14\ln(\rho(t)+x^2)+W(x/\epsilon)-\tfrac12\ln\epsilon .
```

Let $`\kappa=\frac12e^{-4T}`$, let $`\sigma`$ be the first time with $`x_t^2\ge1-\kappa`$, and $`\sigma'=\sigma\wedge(T-\eta)`$. On $`t\le T-\eta`$ we have $`\rho\ge\rho_\eta:=e^{4\eta}-1\gt 0`$.

**Step 1 (the inequality).** Let $`S=\mathcal G\Phi+u^2+(1+\theta)\mu\ell`$. *For all small $`\epsilon`$, all $`t\le T-\eta`$, all $`x^2\lt 1-\kappa`$ and all real $`u`$ (with $`u=0`$ if $`x=0`$)*

```math
S\ \ge\ -C\big[\zeta(|x|/\epsilon)+\epsilon^2+\epsilon u^2\big],\qquad \zeta(0):=\tfrac12.\tag{7}
```

Write $`y=x/\epsilon`$, $`y_+=x_+/\epsilon`$. In this region $`\lambda\ge C^{-1}(1+u^2)`$, so $`L\le Cp`$. By (3) with $`\lambda+ac\le2\lambda\le4(1+u^2)`$ also $`\ell\ge C^{-1}p`$. Note $`p\le2`$ and $`|1-ux|\le\sqrt p\,(1+|u|)`$.

*The logarithm.* Let $`g=\frac14\ln s`$, $`s=\rho+x^2`$, and $`\varrho=(x_+^2-x^2)/s`$. As $`\rho_t=-4(\rho+1)`$, (2) shows that $`s`$ has mean drift $`-4(\rho+1)+4(q-L)=-4s-4L`$. So

```math
\mathcal Gg=-1-\frac Ls+\frac\lambda4\big(\ln(1+\varrho)-\varrho\big)\ge-1-Cp.\tag{8}
```

Indeed $`1+\varrho=(\rho+x_+^2)/s`$ is bounded below by $`\rho_\eta e^{-4T}`$. So $`\ln(1+\varrho)-\varrho\ge-C\varrho^2`$, and $`\lambda\varrho^2\le16L/\rho_\eta^2`$ by (2).

*Case A: $`|x|\le x_0`$ and $`u\neq0`$, $`|v|\le c_0`$*, with $`x_0\le c_0/2\le\frac14`$ chosen now. By (3)

```math
\ell\ge\frac{a\,(x-v)^2}{\sqrt{1-a}\,[(1-a)+(1+a)v^2-2xv]}.
```

The bracket is $`(\lambda+ac)/u^2\gt 0`$ and decreases in $`a`$, so the right side increases in $`a`$. Here $`a\ge(1-x_0^2)e^{-4T}`$. At $`a=e^{-4T}`$ and $`x=v=0`$ the factor of $`(x-v)^2`$ is $`e^{-4T}/A^3`$. By continuity we can choose $`c_0,x_0`$, depending on $`\theta`$ and $`T`$ only, so that

```math
(1+\theta)\mu\ell\ge(1+\tfrac\theta2)\frac{(x-v)^2}{\epsilon^4}.
```

Let $`\nu=v/\epsilon`$. Dividing (5) by $`\epsilon^2\nu^2=v^2`$ gives, for $`x\ne0`$,

```math
\mathcal M:=\frac{2u}\epsilon W'(y)+u^2\big(W(y-2\nu)-W(y)\big)+u^2+\frac{(x-v)^2}{\epsilon^4}\ge0 .
```

Subtracting $`\mathcal M`$ from $`S`$ and using $`\lambda-u^2=1-2ux`$ we get

```math
S\ge\mathcal Gg-\frac{2ux^2}\epsilon W'(y)+(1-2ux)\big(W(y_+)-W(y)\big)+u^2\big(W(y_+)-W(y-2\nu)\big)+\frac{\theta(x-v)^2}{2\epsilon^4}.
```

Here $`p\le(x-v)^2`$, since $`p=(x-v)^2u^2/(1+u^2)`$. So any term bounded by $`o(1)p/\epsilon^4`$ is absorbed by the last term.
(i) $`-\frac{2ux^2}\epsilon W'(y)=ux-2ux\,\zeta(|y|)=1-(1-ux)-2ux\,\zeta`$. Moreover $`2|ux|\zeta\le2\zeta+|1-ux|`$, and $`2|1-ux|=2|u||x-v|\le\frac{\theta(x-v)^2}{8\epsilon^4}+\frac8\theta\epsilon^4u^2`$. The $`1`$ cancels the $`-1`$ in (8).
(ii) By (1) and $`|u-x|\le\sqrt\lambda`$, $`\big||x_+|-|x|\big|\le|x_++x|\le2|1-ux|/\sqrt\lambda\le C\sqrt p`$. If $`|u|\le1/\epsilon`$, then $`|1-2ux|\le1+2|1-ux|\le1+C\sqrt p/\epsilon`$. So the third term is at least $`-C\sqrt p/\epsilon-Cp/\epsilon^2`$. The second part is absorbed, and $`C\sqrt p/\epsilon\le\delta p/\epsilon^4+C_\delta\epsilon^2`$ for any $`\delta\gt 0`$. If $`|u|\gt 1/\epsilon`$, use $`|x_+-x|=2|u|q/\lambda\le C/|u|`$. The third term is at least $`-C(1+|u|)/(|u|\epsilon)\ge-C/\epsilon\ge-C\epsilon u^2`$.
(iii) By (1) the fourth term is at least $`-\frac{17}{16}u^2\frac{2(1-ux)^2}{|u|\lambda\epsilon}\ge-C|u|p/\epsilon`$. If $`|u|\le\epsilon^{-2}`$ this is at least $`-C\epsilon\,p/\epsilon^4`$ and is absorbed. If $`|u|\gt \epsilon^{-2}`$ it is at least $`-2C|u|/\epsilon\ge-2C\epsilon u^2`$.
Together with (8) this proves (7) in case A, for $`x\ne0`$. For $`x=0`$ only $`u=0`$ is needed, which is in case B.

*Case B: $`|x|\le x_0`$ and ($`u=0`$ or $`|v|\gt c_0`$).* Then $`|ux|\le\frac12`$ and $`|u|\le1/c_0`$, so $`p\ge C^{-1}`$ and $`(1+\theta)\mu\ell\ge C^{-1}\epsilon^{-4}`$. All other terms are at least $`-C/\epsilon`$: $`\mathcal Gg\ge-C`$, $`|2uqW'(y)/\epsilon|\le C/\epsilon`$, and $`\lambda(W(y_+)-W(y))\ge-C(W(0)-W(1/\epsilon))\ge-C\ln(1/\epsilon)`$. So $`S\ge0`$ for small $`\epsilon`$.

*Case C: $`x_0\lt |x|`$, $`x^2\lt 1-\kappa`$.* Now $`\zeta(|y|)\le C\epsilon^4`$ by Lemma 6. Then $`\frac{2uq}\epsilon W'(y)=-\frac{uq}x+\frac{2uq}x\zeta\ge-\frac{uq}x-C\epsilon^4|u|`$.
If $`|x_+|\ge x_0/2`$, then $`W(y_+)\ge-\frac12\ln|y_+|-C\epsilon^4`$ and $`W(y)\le-\frac12\ln|y|`$ by Lemma 5. So $`W(y_+)-W(y)\ge-\frac14\ln(x_+^2/x^2)-C\epsilon^4\ge-\frac{x_+^2-x^2}{4x^2}-C\epsilon^4`$. With (2),

```math
-\frac{uq}x-\frac{\lambda(x_+^2-x^2)}{4x^2}=-\frac{q-L}{x^2}\ge1-\frac1{x^2}.
```

Adding (8), $`S\ge u^2-\frac1{x^2}-Cp-C\epsilon^4(1+u^2)+C^{-1}p/\epsilon^4`$. If $`|u|\ge1/|x|`$ the first difference is nonnegative. Otherwise $`|u|\lt 1/x_0`$ and it equals $`-(1-ux)(1+ux)/x^2\ge-C\sqrt p\ge-\delta p/\epsilon^4-C_\delta\epsilon^4`$. So $`S\ge-C\epsilon^4(1+u^2)`$.
If $`|x_+|\lt x_0/2`$, then $`W(y_+)\ge W(y)`$, and $`C\sqrt p\ge|x_++x|\ge x_0/2`$, so $`p\ge C^{-1}`$. As $`|W'(y)|/\epsilon\le1/(2|x|)`$, $`S\ge-C-C|u|+u^2+C^{-1}\epsilon^{-4}\ge0`$ for small $`\epsilon`$. This proves (7).

**Step 2 (the errors vanish).** Since $`J`$ is bounded, Lemma 2 gives $`D\le C\epsilon^4`$, so $`E|x_t^2-m(t)|\le C\epsilon^2`$ for all $`t\le T`$. As $`b`$ is bounded above, $`E\int u^2dt\le C\ln(1/\epsilon)`$. So $`E\int(\epsilon^2+\epsilon u^2)dt\to0`$. For $`M\ge1`$, $`\zeta(|y|)\le1_{|y|\le M}+M^{-4}`$. If $`m(t)\ge2M^2\epsilon^2`$ then $`\Pr(|x_t|\le M\epsilon)\le C\epsilon^2/(m(t)-M^2\epsilon^2)\le2C\epsilon^2/m(t)`$. Since $`m(t)\ge C^{-1}t`$ on $`[0,T]`$,

```math
E\int_0^T\zeta(|x_t|/\epsilon)dt\le CM^2\epsilon^2+C\epsilon^2\ln(1/\epsilon)+TM^{-4}
```

for small $`\epsilon`$. Let $`\epsilon\to0`$, then $`M\to\infty`$.

**Step 3 (the end value).** We show $`\limsup E\Phi(\sigma',x_{\sigma'})\le C_T\eta`$ with $`C_T`$ independent of $`\theta`$ and $`\eta`$. By $`W\le b_0`$, $`\Phi\le\frac14\ln(1+\rho/x^2)`$ for $`x\neq0`$. Always $`\Phi\le T+W(0)+\frac12\ln(1/\epsilon)`$. *On $`\sigma\le T-\eta`$*, $`x_\sigma^2\ge1-\kappa\ge\frac12`$, so $`\Phi\le C`$, and the probability is at most $`\Pr(\sup_t|x_t^2-m|\ge\kappa)\to0`$ by Lemma 2, because $`m\le1-2\kappa`$. *On $`\sigma\gt T-\eta`$* let $`m_0=m(T/2)`$. If $`x_{T-\eta}^2\ge m_0/2`$, then $`\Phi\le\rho_\eta/(2m_0)`$. The other event has probability at most $`C\epsilon^2`$, and contributes at most $`C\epsilon^2(1+\ln(1/\epsilon))`$. As $`\rho_\eta\le C_T\eta`$, the claim follows.

**Step 4 (conclusion).** We have $`\Phi(0,0)=\frac14\ln K+W(0)-\frac12\ln\epsilon`$. Dynkin's formula, $`\ell\ge0`$ and $`u^2\ge0`$ after $`\sigma'`$ and (7) give

```math
(1+\theta)J+E\int_0^Tu^2dt\ \ge\ E\int_0^{\sigma'}\big((1+\theta)\mu\ell+u^2\big)dt=\Phi(0,0)-E\Phi(\sigma',x_{\sigma'})+E\int_0^{\sigma'}S\,dt .
```

Hence $`\liminf((1+\theta)J+b)\ge W(0)-C_T\eta`$. Let $`\eta\to0`$, then $`\theta\to0`$, using that $`J`$ is bounded. $`\square`$

## 4. Explicit policies

**Proposition 8.** Fix $`M\ge1`$. For small $`\epsilon`$ let $`u=\mathrm{sign}(x_{t-})/(\epsilon\hat v(|x_{t-}|/\epsilon))`$ with $`\mathrm{sign}(0)=1`$, up to the first time $`T_1`$ with $`|x_t|\ge M\epsilon`$, and $`u=1/x_{t-}`$ afterwards. This is an allowed policy, its $`J`$ is bounded as $`\epsilon\to0`$, and $`\limsup_{\epsilon\to0}(J+b)\le W(0)+\frac1{8M^4}`$.

*Proof.* On $`[0,M]`$ $`\hat v`$ is continuous and lies between two positive constants, by Lemma 6. So $`|u|`$ lies between $`C_M^{-1}/\epsilon`$ and $`C_M/\epsilon`$. Between clicks $`|x|`$ solves a scalar equation with a positive continuous right side, which has a unique solution. So $`u`$ is a function of time and of the earlier click times. Let $`x\ge0`$ (the other sign is symmetric). As $`\hat v(y)\ge y`$ we have $`ux\le1`$, and $`u\ge x`$ for small $`\epsilon`$. So (1) gives $`x_+\le-x`$, and $`x_+=-2u/\lambda\lt 0`$ if $`x=0`$. Thus $`|x|`$ never decreases. Between clicks $`|x|`$ grows at rate $`2|u|q\ge C_M^{-1}/\epsilon`$. Hence $`T_1\le C_M\epsilon^2`$ for every record.

*After $`T_1`$.* With $`u=1/x`$ we have $`\ell=0`$, a click maps $`x`$ to $`-x`$ by (1), and $`\frac d{dt}x^2=4(1-x^2)`$. So $`|u|\le1/(M\epsilon)`$, and the energy used after $`T_1`$ is

```math
\int_{T_1}^T\frac{dt}{x_t^2}=\frac14\ln\frac{\rho(T_1)+x_{T_1}^2}{x_{T_1}^2}=\Phi(T_1,x_{T_1})-\omega(|x_{T_1}|/\epsilon),\qquad\omega(y)=W(y)+\tfrac12\ln y .
```

By Lemma 5, $`-\frac1{8M^4}\le\omega\le0`$ at $`|x_{T_1}|/\epsilon\ge M`$.

*Before $`T_1`$.* Consider $`S`$ with $`\theta=0`$. By Lemma 6 $`\mathcal M=0`$ for this $`u`$. So

```math
S=\mathcal Gg-\frac{2ux^2}\epsilon W'(y)+(1-2ux)(W(y_+)-W(y))+u^2(W(y_+)-W(y-2\nu))+\mu\ell-\frac{(x-v)^2}{\epsilon^4}.
```

Every term is bounded by some $`C_M`$. For the first, $`g`$ is smooth near $`s=\rho+x^2\ge\rho(T_1)`$, $`ux=O(1)`$, and $`\lambda|x_+^2-x^2|=O(1)`$. For the second and third, $`ux`$, $`y`$ and $`y_+`$ are $`O(1)`$, and the second has $`x^2|u|/\epsilon=O(1)`$. For the fourth, $`|x_+-(x-2v)|=O(\epsilon^3)`$ by (1), and $`u^2\epsilon^3/\epsilon=O(1)`$. For the last two, $`\lambda/u^2=1+O(\epsilon^2)`$, $`c/u^2=-1+O(\epsilon^2)`$ and $`a=e^{-4T}+O(\epsilon^2)`$, because $`t\le C_M\epsilon^2`$. So (3) gives $`\ell=\frac{e^{-4T}}{A^3}(x-v)^2(1+O(\epsilon^2))`$, and the difference is $`O(\epsilon^2)(x-v)^2/\epsilon^4=O(1)`$. Therefore $`E\int_0^{T_1}|S|dt\le C_M\epsilon^2`$. Also $`\mu\ell=O(\epsilon^{-2})`$, so $`J=E\int_0^{T_1}\mu\ell\,dt=O_M(1)`$.

*Sum.* By Dynkin's formula up to $`T_1`$,

```math
J+E\int_0^Tu^2dt=\Phi(0,0)+E\int_0^{T_1}S\,dt-E\,\omega(|x_{T_1}|/\epsilon)\le\Phi(0,0)+C_M\epsilon^2+\tfrac1{8M^4}.\qquad\square
```

## 5. Proof of Theorem 1(b) and (d)

Write $`w=W(0)`$. Since $`K=e^{4T}A^2`$ we have $`K^2=e^{8T}A^4`$. If a policy has energy $`E`$, then $`e^{-8E}=K^{-2}\epsilon^4e^{-8b}`$, so

```math
\frac{P-P_*}{e^{4T}A\,e^{-8E}}=\frac{J\epsilon^4}{A^3e^{4T}}\cdot\frac{K^2e^{8b}}{e^{4T}A\,\epsilon^4}=J\,e^{8b}.\tag{9}
```

**The policies of Proposition 8.** Let $`J_\epsilon,b_\epsilon`$ belong to them and $`\gamma=1/(8M^4)`$. $`J_\epsilon`$ is bounded and $`b_\epsilon`$ is bounded above. By (6) and Proposition 8, for every fixed $`k\gt 0`$

```math
(k-1)J_\epsilon\ge\tfrac18\ln k-\gamma-o(1)\qquad(\epsilon\to0).
```

Take $`k=1+h`$ and $`k=1-h`$ with $`h=1/(2M^2)`$. Since $`\ln(1+h)\ge h-h^2`$ and $`-\ln(1-h)\le h+h^2`$ for $`0\lt h\le\frac12`$,

```math
\limsup_{\epsilon\to0}|J_\epsilon-\tfrac18|\le\frac h8+\frac\gamma h\le\frac1{2M^2},\qquad \limsup_{\epsilon\to0}b_\epsilon\le w-\tfrac18+\gamma+\tfrac1{2M^2}\lt w-\tfrac18+\tfrac1{M^2}.\tag{10}
```

This contains the last statement of (d).

**Upper bound.** Fix $`M`$ and put $`\delta=1/M^2`$. For given $`B`$ define $`\epsilon`$ by $`\frac14\ln K-\frac12\ln\epsilon+w-\frac18+\delta=B`$. As $`B\to\infty`$, $`\epsilon\to0`$. By (10) the energy is at most $`B`$ for large $`B`$. The computation in (9) with $`B`$ in place of $`E`$ gives $`R(B)\le J_\epsilon e^{8(w-\frac18+\delta)}`$. So $`\limsup R(B)\le(\frac18+\frac1{2M^2})e^{8w-1+8/M^2}`$. Let $`M\to\infty`$ to get $`\limsup R\le\frac18e^{8w-1}`$. This also proves that the policies of (d) attain the limit.

**Lower bound.** Choose $`B_n\to\infty`$ with $`R(B_n)\to r:=\liminf R`$, which is finite. Define $`\epsilon_n`$ by $`\frac14\ln K-\frac12\ln\epsilon_n=B_n`$. Choose policies with energy at most $`B_n`$ and $`P-P_*\le P(B_n)-P_*+\epsilon_n^5`$. Then $`b_n\le0`$, and by the computation in (9) with $`B_n`$ in place of $`E`$ $`J_n\le R(B_n)+o(1)`$, which is bounded. By (6), $`kr\ge w+\frac18\ln k`$ for every $`k\gt 0`$. With $`k=e^{1-8w}`$ this is $`r\ge\frac18e^{8w-1}`$. $`\square`$

## 6. The enclosure of $`W(0)`$

`certificate.json` holds $`X=32`$, a function $`\hat W`$ on $`[0,X]`$ that is a polynomial on each interval of length $`\frac14`$, and a function $`Z`$ of the same type, here called the landing polynomial. Coefficients are dyadic rationals. Set $`\tau_X=\hat W(X)-b_2(X)`$ and extend $`\hat W`$ by $`b_2+\tau_X`$ to $`x\gt X`$. For this section

```math
Q(x,z)=(x+z)\hat W'(x)-N_{\hat W}(x,z),\qquad Q_z(x,z)=\hat W'(x)+\hat W'(z)+\tfrac14z(z^2-x^2).
```

The program proves the following with integers. Functions on a subinterval are held as polynomials of degree at most 34 in a variable $`t\in[-1,1]`$ with integer coefficients over $`2^{170}`$, plus an integer bound for the sup norm of the error. Products are cut and rounded, and everything cut or rounded is added to the error. The bound of a polynomial is the sum of the absolute values of its coefficients.
- (c1) $`\hat W`$ is exactly $`C^1`$ on $`[0,X]`$ (integer equality at every inner breakpoint), and the derivative jump at $`X`$ has size at most $`j_X`$.
- (c2) For $`x\in[0,X]`$: $`Z(x)\gt x`$, $`1\le Z(x)\le x+2`$, $`|Q(x,Z(x))|\le r_0`$, and $`|Q_z(x,Z(x))|\le g_0`$. If $`Z(x)`$ lies near a breakpoint the bound is proved with both neighbouring polynomials. If it may exceed $`X`$, $`b_2`$ and $`b_2'`$ are replaced by their Taylor polynomials at $`X`$. The remainder uses $`|b_2''''(z)|\le3z^{-4}+105z^{-8}+2475z^{-12}\le4X^{-4}`$ for $`z\ge X\ge8`$.
- (c3) $`\hat W''\ge-e_2`$ inside every piece, with $`e_2\le10^{-6}`$. For $`z\ge8`$ $`b_2''(z)=\frac12z^{-2}-\frac52z^{-6}+\frac{45}2z^{-10}\gt 0`$.
- (c4) With $`G=g_0+j_X`$: $`\frac1{64}-r_0-4G-8e_2\gt 0`$.

**Lemma 9.** Let $`c=2r_0+G`$. Then for $`0\lt x\le X`$ and all $`z\ge x`$, $`Q(x,z)\ge-c(x+z)`$. Consequently

```math
\hat W(0)-\tfrac5{16X^8}-|\tau_X|-cX\ \le\ W(0)\ \le\ \hat W(0)+|\tau_X|+cX.
```

*Proof.* Fix $`x`$ and write $`z_0=Z(x)`$. Away from the point $`X`$, where $`Q_z`$ jumps by at most $`j_X`$ in size, $`Q_{zz}=\hat W''(z)+\frac14(3z^2-x^2)\ge\frac12z^2-e_2`$ for $`z\ge x`$. *If $`z\ge z_0/2`$*, then $`Q_{zz}\ge\frac18-e_2\gt 0`$ between $`z`$ and $`z_0`$. So $`Q(x,z)\ge Q(x,z_0)-G|z-z_0|\ge-r_0-G|z-z_0|`$. Here $`|z-z_0|\le z\le x+z`$, and $`x+z\ge\frac12`$, so $`r_0\le2r_0(x+z)`$. *If $`x\le z\lt z_0/2`$*, then $`x\lt z_0/2`$ and $`z_0\le x+2`$ give $`z_0\lt 4`$. Moreover

```math
Q(x,z)\ge-r_0-G(z_0-z)+\int_z^{z_0}(t-z)\big(\tfrac{t^2}2-e_2\big)dt\ge-r_0-4G-8e_2+\frac{z_0^2}8\int_{z_0/2}^{z_0}\Big(t-\frac{z_0}2\Big)dt,
```

and the last term is $`z_0^4/64\ge\frac1{64}`$. So $`Q\gt 0`$ by (c4).

*Upper bound.* Let $`U=\hat W+|\tau_X|+c(X-x)_+`$. On $`[X,\infty)`$ $`U\ge b_2\ge W`$. For $`x\le X`$ $`N_U(x,z_0)\ge N_{\hat W}(x,z_0)`$, because $`(X-x)_+`$ is nonincreasing. So $`F[U](x)\ge N_{\hat W}(x,z_0)/(x+z_0)\ge\hat W'(x)-r_0/(x+z_0)\ge\hat W'(x)-c=U'(x)`$ with left derivatives. Lemma 3 with $`h=W`$, $`f=U`$, $`M=0`$ gives $`W\le U`$.
*Lower bound.* Let $`\underline U=\hat W-|\tau_X|-\frac5{16X^8}-c(X-x)_+`$. On $`[X,\infty)`$ $`\underline U\le b_2-\frac5{16X^8}\le b_1\le W`$. For $`x\le X`$ and all $`z\ge x`$, $`N_{\underline U}(x,z)\le N_{\hat W}(x,z)\le(x+z)(\hat W'(x)+c)`$ by the first part. So $`F[\underline U]\le\underline U'`$, and Lemma 3 with $`h=\underline U`$, $`f=W`$ gives $`\underline U\le W`$. Let $`x\to0`$ in both. $`\square`$

The program finds $`c\le6.3\cdot10^{-16}`$ and $`|\tau_X|\le1.2\cdot10^{-34}`$. The term $`5/(16X^8)\le2.9\cdot10^{-13}`$ dominates. Here $`\ln X=5\ln2`$ is enclosed by the series $`\sum k^{-1}2^{-k}`$ with its remainder. The exponential in $`R_\infty`$ is enclosed by its Taylor polynomial of degree 60. On $`0\lt y\lt 3`$ the remainder is at most the last term used. This proves Theorem 1(c). $`\square`$

**Convergent brackets.** The value can be bracketed to any accuracy. Let $`W_n`$ be the functions in the proof of Lemma 5. Each one solves the equation on the finite interval $`(0,n]`$ with known data $`-\frac12\ln x`$ beyond $`n`$. On $`[n,\infty)`$ we have $`0\le W_n-W\le b_0-b_1\le\frac1{8n^4}`$. By Lemma 3 in both orders the same holds on $`(0,\infty)`$, so

```math
W_n(0)-\frac1{8n^4}\le W(0)\le W_n(0),\qquad n\ge2 .
```

In Lemma 9 the bracket has width $`\frac5{16X^8}+2|\tau_X|+2cX`$. The first term is the price of a finite $`X`$ and falls like $`X^{-8}`$. The others measure the quality of the certificate. The same checker, applied to certificates with $`X=8,16,32`$, gives nested brackets (`runs/brackets.txt`):

| $`X`$ | $`W(0)`$ | $`R_\infty`$ |
|---|---|---|
| 8 | [0.379425969005, 0.379425988632] | [0.956921622895, 0.956921773135] |
| 16 | [0.379425988034, 0.379425988108] | [0.956921768565, 0.956921769126] |
| 32 | [0.3794259881068, 0.3794259881073] | [0.95692176912, 0.95692176913] |

## 7. Remarks

1. **Closest earlier result.** The proposers' note proves $`0.202\lt \liminf R\le\limsup R\lt 1.075`$, and $`1.0736`$ with a tuned parameter. It has no limit, no value and no limiting control problem. We use its filter equations and the idea of continuing with $`u=1/x`$. The scale $`e^{-8B}`$ is also theirs. The reduction, the matching lower bound for every feedback rule, the existence of the limit and its value are new here, as far as the search in `sources.md` shows.
2. **Shape of good receivers.** The landing point satisfies $`\hat z\ge x`$. So the receiver overshoots the point where the more probable sign would be nulled, by a relative amount that decays like $`(\epsilon/|x|)^4`$, and it keeps doing so after every early click.
3. **What is not covered.** There is no rate of convergence and no bound at a given finite $`B`$. Dark counts, inefficiency, delay and unequal priors are outside the model. The strict cap on every record is a different problem.
4. $`R_\infty`$ is defined by an equation with a certified enclosure. No closed form is claimed.
