# The helix is the unique best path up to its linear threshold for every b >= b*

## 0. Statement

For $`A\gt 0`$ and $`b\gt 0`$ let $`\mathcal Q(A,b)`$ be the set of real Lipschitz $`q`$ on $`[0,1]`$ with $`|q'|\le A`$ almost everywhere and $`\int_0^1\sinh q\,dx=b`$. Put

```math
G_A[q]=\int_0^1\operatorname{sech}q\,\sqrt{1-q'^2/A^2}\,dx,\qquad g(z)=\frac1{\sqrt{1+z^2}},\qquad F(q)=\operatorname{sech}q=g(\sinh q),
```

```math
b_*=\sqrt{\frac{\sqrt{17}-1}4},\qquad A_{\rm lin}(b)=\pi\sqrt{\frac{1+b^2}{2b^2-1}}\quad(b\gt 1/\sqrt2).
```

The helix is the constant $`q=\operatorname{arsinh}b`$. It has $`G_A=g(b)`$.

**Theorem 1.** Let $`b\ge b_*`$ and $`0\lt A\le A_{\rm lin}(b)`$. Then $`G_A[q]\le g(b)`$ for every $`q\in\mathcal Q(A,b)`$, with equality only for the helix.

The case $`A=A_{\rm lin}(b)`$ is the question asked. The answer is yes, with $`b=b_*`$ included.

A *stationary path* is a $`q\in\mathcal Q(A,b)`$ for which a real $`\lambda`$ and a Lipschitz $`P`$ exist such that $`(q,P)`$ solves system (3) below with $`P(0)=P(1)=0`$. Lemma 2 shows that every maximiser is stationary.

**Theorem 2.** Let $`b\ge b_*`$ and let $`q\in\mathcal Q(A,b)`$ be a nonconstant stationary path. Let $`m\ge1`$ be its number of monotone arcs. Let $`t\in(0,1)`$ be the amplitude of an arc, defined in Lemma 5. Then

```math
A^2\gt m^2\Big(1+\frac{t^4}2\Big)A_{\rm lin}(b)^2 .
```

So for $`A\le A_{\rm lin}(b)`$ the helix is the only stationary path. For $`A\gt A_{\rm lin}(b)`$ every nonconstant stationary path has $`t^4\lt 2(A^2/A_{\rm lin}(b)^2-1)`$.

**Corollary 3.** For $`b\ge b_*`$ the global threshold $`A_c(b)=\inf\{A:\max G_A\gt g(b)\}`$ equals $`A_{\rm lin}(b)`$.

Zhang and Cui (the note cited in `sources.md`) proved $`A_c(b)\lt A_{\rm lin}(b)`$ for $`0\lt b\lt b_*`$, with $`A_{\rm lin}=\infty`$ for $`b\le1/\sqrt2`$. Together with that result, $`A_c(b)=A_{\rm lin}(b)`$ holds if and only if $`b\ge b_*`$.

**What is by hand and what is by computer.** Lemmas 1 to 8 are proved by hand. Lemmas 9 and 10 state one inequality in two real variables on an explicit region. They are proved by the interval program `verify.py` (claims 2 and 3), whose method is proved correct here. A second program, `src/second.cpp`, proves $`H\gt 0`$ on the same region with another quadrature. It does not reproduce the constant $`0.0414`$ of Lemma 9, which the theorems do not need.

**Credit.** The reduction in Lemmas 1 to 5, the Jensen step in Lemma 6 and the question whether the two-parameter inequality holds come from the note of Zhang and Cui. The proofs are written out here in full. New are the inequality of Proposition 6 with its $`t^4`$ margin, its proof, and so Theorems 1 and 2.

## 1. Reduction to two parameters

Let $`J(u)=\sqrt{1-u^2}`$ on $`[-1,1]`$. It is continuous and strictly concave.

**Lemma 1 (a maximiser exists).** For all $`A,b\gt 0`$ the functional $`G_A`$ attains its maximum on $`\mathcal Q(A,b)`$.

*Proof.* Let $`q_j`$ be a maximising sequence and $`u_j=q_j'/A`$. The mean of $`\sinh q_j`$ is $`b`$, so $`q_j`$ takes the value $`\operatorname{arsinh}b`$ somewhere, and $`|q_j-\operatorname{arsinh}b|\le A`$. The $`q_j`$ are equicontinuous. Along a subsequence $`q_j\to q`$ uniformly and $`u_j\to u`$ weakly in $`L^2`$. From $`q_j(x)-q_j(0)=A\int_0^xu_j`$ we get $`q'=Au`$. The set $`\{|u|\le1\}`$ is convex and closed in $`L^2`$, hence weakly closed, so $`|u|\le1`$. Uniform convergence preserves the mean, so $`q\in\mathcal Q(A,b)`$. The map $`v\mapsto\int F(q)J(v)`$ is concave on $`\{|v|\le1\}`$ and continuous in $`L^2`$ (pass to almost everywhere convergent subsequences and use dominated convergence). So its superlevel sets are convex and closed, hence weakly closed, and the map is weakly upper semicontinuous. Since $`0\le J\le1`$ and $`F(q_j)\to F(q)`$ uniformly, $`\limsup G_A[q_j]\le G_A[q]`$. $`\square`$

**Lemma 2 (first order conditions).** Let $`q`$ be a maximiser and $`u=q'/A`$. Then there are $`\lambda\in\mathbb R`$ and a Lipschitz $`P`$ with $`P(0)=P(1)=0`$ such that, after a change of $`u`$ on a null set,

```math
u=\frac{AP}{\sqrt{F(q)^2+A^2P^2}},\qquad q'=\mathcal H_P,\quad P'=-\mathcal H_q,\qquad \mathcal H(q,P)=\sqrt{F(q)^2+A^2P^2}-\lambda\sinh q. \tag{3}
```

In particular $`|u|\lt 1`$, and $`\mathcal H`$ is constant along the path.

*Proof.* Let $`v`$ be measurable with $`|v|\le1`$, and put $`u_\tau=(1-\tau)u+\tau v`$ for $`0\le\tau\le1`$. Let $`q_\tau(x)=c_\tau+A\int_0^xu_\tau`$ with $`c_\tau`$ fixed by $`\int\sinh q_\tau=b`$. The left side is smooth in $`(c,\tau)`$ with $`c`$-derivative $`\int\cosh q_\tau\gt 0`$, and it runs from $`-\infty`$ to $`\infty`$ in $`c`$. So $`c_\tau`$ exists, is unique and is continuously differentiable. The derivative $`\dot q=\partial_\tau q_\tau|_{\tau=0}`$ satisfies

```math
\dot q(x)=\dot c+A\int_0^x(v-u),\qquad\int_0^1\cosh q\,\dot q\,dx=0. \tag{4}
```

Concavity gives $`J(u_\tau)-J(u)\ge\tau(J(v)-J(u))`$. Since $`q`$ is a maximiser and $`q_\tau\in\mathcal Q(A,b)`$,

```math
0\ge\int(F(q_\tau)-F(q))J(u_\tau)+\tau\int F(q)(J(v)-J(u)).
```

Divide by $`\tau`$ and let $`\tau\to0`$. Here $`J(u_\tau)\to J(u)`$ pointwise with $`0\le J\le1`$, and $`(F(q_\tau)-F(q))/\tau\to F'(q)\dot q`$ uniformly. So

```math
0\ge\int F'(q)J(u)\,\dot q+\int F(q)(J(v)-J(u)). \tag{5}
```

Put $`\lambda=\int F'(q)J(u)\big/\int\cosh q`$ and $`P(x)=\int_x^1\big(F'(q)J(u)-\lambda\cosh q\big)`$. Then $`P`$ is Lipschitz and $`P(1)=P(0)=0`$. By (4) we may subtract $`\lambda\int\cosh q\,\dot q=0`$ in (5). The first integral becomes $`\int(-P')\dot q=\int P\,\dot q'=A\int P(v-u)`$, because $`P`$ vanishes at both ends. So for every admissible $`v`$

```math
\int_0^1\big[F(q)J(v)+APv-F(q)J(u)-APu\big]dx\le0. \tag{6}
```

For fixed $`x`$ the function $`w\mapsto F(q)J(w)+APw`$ is strictly concave on $`[-1,1]`$. Its unique maximiser is $`w=AP/\sqrt{F(q)^2+A^2P^2}`$. This is a continuous function of $`x`$, so it is admissible as $`v`$ in (6). The integrand in (6) is then nonnegative with integral at most zero, so it vanishes almost everywhere, and $`u`$ equals this $`w`$ almost everywhere. Now $`q'=Au=A^2P/\sqrt{F^2+A^2P^2}=\mathcal H_P`$. Since $`J(u)=F/\sqrt{F^2+A^2P^2}`$, also $`P'=-F'J(u)+\lambda\cosh q=-\mathcal H_q`$. The right sides are continuous, so $`q`$ and $`P`$ are $`C^1`$, and $`\mathcal H`$ is conserved. $`\square`$

**Lemma 3 (arcs).** Let $`(q,P)`$ be a nonconstant solution of (3) with $`P(0)=P(1)=0`$. Then the zeros of $`P`$ are $`0,\frac1m,\dots,1`$ for some $`m\ge1`$. On each arc between consecutive zeros $`q`$ is strictly monotone. Consecutive arcs are mirror images of each other. If $`q`$ is a maximiser, then $`m=1`$.

*Proof.* The vector field in (3) is smooth because $`F\gt 0`$. If $`P(x_0)=0`$ and $`P'(x_0)=0`$, then $`(q(x_0),0)`$ is an equilibrium and the solution is constant by uniqueness. So for a nonconstant solution the zeros of $`P`$ are simple, and there are finitely many. The sign of $`q'`$ is the sign of $`P`$. The Hamiltonian is even in $`P`$. So $`(q(2x_i-x),-P(2x_i-x))`$ is again a solution, and at a zero $`x_i`$ of $`P`$ it has the same data as $`(q,P)`$. Hence $`q(2x_i-x)=q(x)`$ and $`P(2x_i-x)=-P(x)`$ whenever both points lie in $`[0,1]`$. For an interior zero $`x_i`$, reflect the shorter neighbouring arc in $`x_i`$. Its image lies inside the longer one, and its far end is a zero of $`P`$. The longer arc has no interior zero, so both arcs have equal length. All arcs therefore have length $`1/m`$.

Let $`m\ge2`$ and $`Q(x)=q(x/m)`$. All arcs carry the same distribution of $`(q,|q'|)`$, so $`\int_0^1\sinh Q=\int_0^1\sinh q=b`$. Moreover $`|Q'|=|q'(x/m)|/m\le A`$ and

```math
G_A[Q]=\int_0^1F(q(\tfrac xm))\sqrt{1-\frac{q'(x/m)^2}{m^2A^2}}\,dx\gt \int_0^1F(q(\tfrac xm))\sqrt{1-\frac{q'(x/m)^2}{A^2}}\,dx=G_A[q].
```

The inequality is strict because $`q'\ne0`$ inside the arc. So $`q`$ is not a maximiser. $`\square`$

Consider one arc of a nonconstant stationary path, stretched to $`[0,1]`$. Its variable is $`\xi=mx`$ (up to a shift), so $`d\xi=m\,dx`$. After a reflection $`x\mapsto1-x`$ the arc is increasing. Let $`a\lt d`$ be its end values of $`z=\sinh q`$.

**Lemma 4 (order of the end slopes).** Let $`b\gt 0`$. Then $`0\lt a\lt d`$. There are $`\delta\gt 0`$ and $`h\gt d`$ such that $`\mu(z):=\mathcal H+\lambda z=\delta(h-z)`$ satisfies $`\mu(a)=g(a)`$, $`\mu(d)=g(d)`$ and $`\mu\gt g`$ on $`(a,d)`$.

*Proof.* By (3), $`\mu(z)=\sqrt{F(q)^2+A^2P^2}`$ on the path. This equals $`g(z)`$ at the ends, where $`P=0`$, and exceeds $`g(z)`$ inside. Each arc has mean slope $`b`$ by Lemma 3, so $`d\gt 0`$. If $`a\lt 0`$, then $`0\in(a,d)`$, and the affine $`\mu`$ satisfies $`\mu(0)\le\max(g(a),g(d))\lt 1=g(0)`$, against $`\mu\gt g`$. If $`a=0`$, then $`\mu(0)=1`$ and $`\mu(d)=g(d)\lt 1`$, so $`\mu`$ has slope $`\lambda\lt 0`$. But $`g(z)\ge1-z^2/2\gt 1+\lambda z=\mu(z)`$ for small $`z\gt 0`$, a contradiction. So $`a\gt 0`$. As $`g`$ is strictly decreasing on $`(0,\infty)`$, $`\lambda=(g(d)-g(a))/(d-a)\lt 0`$. Put $`\delta=-\lambda`$. From $`\mu(d)=g(d)\gt 0`$ we get $`h\gt d`$. $`\square`$

**Lemma 5 (two parameters).** Put $`k=\frac{a+d}2`$, $`T=h-k`$, $`p=k/T`$, $`t=\frac{d-a}{2T}`$. Then

```math
0\lt t\lt 1,\qquad\frac{1+t}{3-t}\lt p\lt 1,\qquad T^{-2}=(1-p)(p-t^2). \tag{D0}
```

With $`s=t\cos y`$, $`\langle\cdot\rangle`$ the average over $`y\in[0,\pi]`$, and

```math
V=3p-1-pt^2+2(1-p)s-s^2,\quad W=\frac{1-s}{\sqrt V},\quad Z=\langle W\rangle,\quad N=\langle(p+s)W\rangle,
```

one has $`V\gt 0`$ on $`[-t,t]`$ and

```math
\frac Am=\pi Z,\qquad b=T\,\frac NZ .
```

*Proof.* We have $`T\gt d-k=(d-a)/2\gt 0`$, so $`0\lt t\lt 1`$, and $`k\gt 0`$ gives $`p\gt 0`$. Points of the arc are $`z=T(p+s)`$ with $`s\in[-t,t]`$, and $`\mu=\delta T(1-s)`$. From $`a\gt 0`$ we get $`p\gt t\gt t^2`$. Put $`\varepsilon=T^{-2}`$ and $`C(s)=\varepsilon+(p+s)^2`$. Then $`(1+z^2)\mu^2=\delta^2T^4(1-s)^2C(s)`$, and this equals $`1`$ at $`s=\pm t`$. Direct expansion gives

```math
(1-t)^2C(t)-(1+t)^2C(-t)=4t\big[(1-p)(p-t^2)-\varepsilon\big],
```

so $`\varepsilon=(1-p)(p-t^2)`$. As $`\varepsilon\gt 0`$ and $`p\gt t^2`$, we get $`p\lt 1`$. With this $`\varepsilon`$, direct expansion gives

```math
(1-s)^2C(s)-p(1-t^2)^2=(t^2-s^2)V(s).
```

At $`s=t`$ this shows $`\delta^2T^4p(1-t^2)^2=1`$. Hence $`(1+z^2)\mu^2-1=\delta^2T^4(t^2-s^2)V(s)`$. By Lemma 4 the left side is positive for $`|s|\lt t`$, so $`V\gt 0`$ there. (`verify.py`, claim 1, checks these identities symbolically.)

On the increasing arc $`AP=\sqrt{\mu^2-g^2}`$. With $`d\xi=m\,dx`$,

```math
\frac Am\,\frac{d\xi}{dz}=\frac{\mu g}{\sqrt{\mu^2-g^2}}=\frac\mu{\sqrt{(1+z^2)\mu^2-1}}, \tag{7}
```

because $`dz/dx=q'\cosh q=g^{-1}A^2P/\mu`$. Insert $`dz=T\,ds`$ to get

```math
\frac Am\,d\xi=\frac{(1-s)\,ds}{\sqrt{(t^2-s^2)V(s)}}. \tag{8}
```

By continuity $`V(\pm t)\ge0`$. Direct expansion gives

```math
V(t)-V(-t)=4(1-p)t\gt 0,\qquad V(-t)=(1+t)\big(p(3-t)-(1+t)\big).
```

If $`V(-t)=0`$, then the right side of (8) is at least a positive constant times $`ds/(s+t)`$ near $`s=-t`$, and its integral diverges. That contradicts $`\int d\xi=1`$. So $`V(-t)\gt 0`$, which is $`p\gt \frac{1+t}{3-t}`$. The concave function $`V`$ is positive at both ends, so $`V\gt 0`$ on $`[-t,t]`$. The substitution $`s=t\cos y`$ in (8) gives $`A/m=\int_0^\pi W\,dy=\pi Z`$. In the same way $`b=\int_0^1z\,d\xi=\langle T(p+s)W\rangle/Z=TN/Z`$. $`\square`$

## 2. The two-parameter inequality

Write $`\tau=t^2`$, $`E=(1-p)(p-\tau)`$, $`X=Z^2`$, $`n=N^2`$, $`p_*=\frac{5-\sqrt{17}}2`$, $`p_+=\frac{5+\sqrt{17}}2`$. For $`(p,t)`$ in (D0) let $`B=N/(Z\sqrt E)`$ and

```math
\Phi=Z^2\,\frac{2B^2-1}{1+B^2},\qquad c_2=\frac{B^2}{1+B^2}=\frac n{n+EX}.
```

Then $`\Phi=X(3c_2-1)`$. Since $`b_*^2/(1+b_*^2)=p_*`$, the condition $`B\ge b_*`$ is the same as $`c_2\ge p_*`$. In Lemma 5, $`B=b`$ and $`\Phi=\dfrac{A^2}{m^2A_{\rm lin}(b)^2}`$ when $`b\gt 1/\sqrt2`$. Define

```math
F_1=X(2n-EX)-(n+EX)=(n+EX)(\Phi-1),\qquad F_2=(1-p_*)n-p_*EX=(n+EX)(c_2-p_*),
```

```math
\kappa(p)=\frac{3(p_+-p)}{2(3p-1)^2},\qquad H=F_1-\kappa\,\tau F_2-\tfrac12\tau^2(n+EX).
```

For $`p\le1`$ we have $`\kappa(p)\gt 0`$. The function $`\kappa`$ is chosen so that the coefficients of $`\tau^0`$ and $`\tau^1`$ in the expansion of $`H`$ at $`\tau=0`$ vanish identically in $`p`$.

**Proposition 6.** If $`(p,t)`$ satisfies (D0) and $`B\ge b_*`$, then $`\Phi\gt 1+\dfrac{t^4}2`$.

*Proof from Lemmas 9 and 10.* Let $`\mathcal D`$ be the set of $`(p,t)`$ that satisfy (D0) and

```math
p\ge p_*+\tfrac12\tau-0.053\,\tau^2,\qquad(3p_*-1)X\le1+\tfrac12\tau^2. \tag{D1}
```

Lemmas 9 and 10 say that $`H\gt 0`$ on $`\mathcal D`$. Suppose that $`B\ge b_*`$ and $`\Phi\le1+\tau^2/2`$. We show $`(p,t)\in\mathcal D`$.

First, $`3c_2-1\ge3p_*-1\gt 0`$, so $`(3p_*-1)X\le\Phi\le1+\tau^2/2`$. Second, $`1-s\gt 0`$ and $`\langle1-s\rangle=1`$. Jensen's inequality for the convex function $`v^{-1/2}`$ with the weight $`1-s`$ gives

```math
Z\ge\langle(1-s)V\rangle^{-1/2}=\big(3p-1-\tfrac32\tau\big)^{-1/2}.
```

The value of the average follows from $`\langle s\rangle=\langle s^3\rangle=0`$ and $`\langle s^2\rangle=\tau/2`$. Hence

```math
3p-1-\tfrac32\tau\ge\frac1X\ge\frac{3p_*-1}{1+\tau^2/2}\ge(3p_*-1)\big(1-\tfrac12\tau^2\big),
```

that is $`p\ge p_*+\frac12\tau-\frac{3p_*-1}6\tau^2`$. Here $`3p_*-1=\frac{13-3\sqrt{17}}2\lt 0.31535`$, and $`0.31535/6\lt 0.0526\lt 0.053`$. So (D1) holds and $`(p,t)\in\mathcal D`$.

Therefore $`H\gt 0`$. Since $`F_2\ge0`$ and $`\kappa\gt 0`$,

```math
(n+EX)(\Phi-1)=F_1=H+\kappa\tau F_2+\tfrac12\tau^2(n+EX)\gt \tfrac12\tau^2(n+EX).
```

As $`n+EX\gt 0`$, this gives $`\Phi\gt 1+\tau^2/2`$, a contradiction. $`\square`$

**Proof of Theorem 2.** By Lemma 5 one arc gives $`(p,t)`$ in (D0) with $`B=b\ge b_*`$ and $`\Phi=A^2/(m^2A_{\rm lin}(b)^2)`$. Apply Proposition 6. $`\square`$

**Proof of Theorem 1.** Let $`q`$ be a maximiser (Lemma 1). It is stationary (Lemma 2). If it were nonconstant, Theorem 2 would give $`A\gt A_{\rm lin}(b)`$. So every maximiser is constant, and the only constant in $`\mathcal Q(A,b)`$ is the helix. $`\square`$

**Proof of Corollary 3.** Theorem 1 gives $`A_c\ge A_{\rm lin}`$. Let $`A\gt A_{\rm lin}(b)`$ and take the slope $`z=b+\epsilon\cos\pi x`$, which is admissible for small $`\epsilon`$. In terms of $`z`$ the integrand is $`(1+z^2)^{-1/2}\sqrt{1-z'^2/(A^2(1+z^2))}`$. With $`g''(b)=(2b^2-1)(1+b^2)^{-5/2}`$, expansion to second order gives

```math
G_A-g(b)=\frac{\epsilon^2}4(1+b^2)^{-3/2}\Big(\frac{2b^2-1}{1+b^2}-\frac{\pi^2}{A^2}\Big)+O(\epsilon^3),
```

which is positive for small $`\epsilon\neq0`$. So $`A_c\le A_{\rm lin}`$. $`\square`$

## 3. Tools for the computer part

**Lemma 7 (lower bound of $`Z`$ without quadrature error).** Let $`[p_1,p_2]\times[t_1,t_2]\subset(0,1]\times(0,1]`$, and let $`(p,t)`$ be a point of it that satisfies (D0). Divide $`[0,\pi]`$ into equal cells $`Y_1,\dots,Y_M`$, and let $`\gamma_i`$ be an upper bound of $`\cos`$ on $`Y_i`$. Let $`s_i\ge\max(t_1\gamma_i,t_2\gamma_i)`$. Put $`V_i=3p_2-1-p_2t_1^2+2(1-p_2)s_i-s_i^2`$. Then $`Z(p,t)\ge\frac1M\sum_i\omega_i`$, where $`\omega_i=(1-s_i)V_i^{-1/2}`$ if $`V_i\gt 0`$ and $`s_i\lt 1`$, and $`\omega_i=0`$ otherwise.

*Proof.* $`W\gt 0`$, so $`\omega_i=0`$ is always allowed. Let $`V_i\gt 0`$ and $`s_i\lt 1`$, let $`y\in Y_i`$ and $`s=t\cos y\le s_i`$. Write $`V(s,p,\tau)`$ for the polynomial $`V`$. We have $`\partial_pV=3-\tau-2s\gt 0`$ for $`s\lt 1`$, $`\tau\le1`$, and $`\partial_\tau V=-p\lt 0`$. So $`V(s,p_2,t_1^2)\ge V(s,p,\tau)\gt 0`$, and hence $`W(s,p,\tau)\ge W(s,p_2,t_1^2)`$. The function $`s'\mapsto V(s',p_2,t_1^2)`$ is concave and positive at $`s`$ and at $`s_i`$, so it is positive between them. There

```math
\partial_{s'}\frac{1-s'}{\sqrt V}=-\frac{p_2(1-t_1^2)+p_2(1-s')}{V^{3/2}}\le0 .
```

So $`W(s,p_2,t_1^2)\ge(1-s_i)V_i^{-1/2}`$. Average over the cells. $`\square`$

**Lemma 8 (midpoint rule).** Let $`f`$ be a $`2\pi`$-periodic even function that is analytic and bounded by $`M_f`$ on a strip $`|\operatorname{Im}y|\le\eta`$ (continuous up to its boundary, analytic inside). Let $`y_j=(j+\frac12)\pi/n`$ for $`0\le j\lt n`$. Then

```math
\Big|\frac1\pi\int_0^\pi f\,dy-\frac1n\sum_{j=0}^{n-1}f(y_j)\Big|\le\frac{2M_f}{e^{2n\eta}-1}.
```

*Proof.* Let $`f=\sum_ka_ke^{iky}`$. Shifting the contour gives $`|a_k|\le M_fe^{-|k|\eta}`$. As $`f`$ is even, the sum over the $`n`$ nodes is the mean over the $`2n`$ equally spaced points $`(j+\frac12)\pi/n`$, $`0\le j\lt 2n`$. That mean equals $`\sum_l(-1)^la_{2nl}`$, and $`a_0`$ is the integral. The error is at most $`2\sum_{l\ge1}M_fe^{-2nl\eta}`$. $`\square`$

*Use for a box.* Let $`p\in[p_1,p_2]`$ and $`t\in[t_1,t_2]`$, let $`x=e^\eta\gt 1`$, $`\gamma=(x+1/x)/2`$ and $`\rho=t_2\gamma`$. On the strip $`|\cos y|\le\cosh\eta=\gamma`$ and $`|s|\le\rho`$. Put

```math
v=3p_1-1-p_1t_2^2-2(1-p_1)\rho-\rho^2 .
```

The expression $`3p-1-p\tau-2(1-p)\rho-\rho^2`$ increases in $`p`$ and decreases in $`\tau`$, so $`|V|\ge v`$ on the strip for every $`(p,t)`$ of the box. When $`v\gt 0`$, the branch of $`V^{-1/2}`$ that is positive for real $`y`$ is analytic on the strip. Differentiation under the average is allowed. With $`r=v^{-1/2}`$ the following bounds hold on the strip:

- $`|W|\le(1+\rho)r`$ and $`|(p+s)W|\le(p_2+\rho)(1+\rho)r`$.
- $`|\partial_pW|=\frac12|1-s||V|^{-3/2}|3-\tau-2s|\le\frac12(1+\rho)r^3(3+t_2^2+2\rho)=:w_p`$.
- $`|\partial_tW|\le\frac12(1+\rho)r^3\cdot2\big(\gamma(1-p_1+\rho)+p_2t_2\big)+\gamma r=:w_t`$, because $`\partial_tV=2(\cos y\,(1-p-s)-pt)`$.
- $`|\partial_p((p+s)W)|\le(1+\rho)r+(p_2+\rho)w_p`$ and $`|\partial_t((p+s)W)|\le\gamma(1+\rho)r+(p_2+\rho)w_t`$.

The program uses $`n=64`$. The choice of $`x`$ is heuristic, and every $`x\gt 1`$ with $`v\gt 0`$ gives a valid bound. The bound $`v`$ and the factor $`2/(x^{128}-1)`$ are computed with outward rounding. If $`v`$ is not certified positive (the program asks for $`v\gt 10^{-6}`$ and $`x^{128}\gt 10^3`$), the box is not closed by this route.

**Arithmetic.** An interval has double end points. Each sum, difference, product, reciprocal and square root is computed in IEEE 754 double precision, rounded to nearest, and then moved outward to the next double. So it contains the exact result. The numbers $`\sqrt{17}`$, $`p_*`$, $`p_+`$ and the cosines at the nodes are enclosed from 50-digit values.

## 4. The inequality H > 0

**Lemma 9 (small amplitudes).** For $`0\lt t\le\frac1{16}`$ and $`p_*\le p\le1`$ one has $`H\ge0.0414\,t^4`$.

*Proof.* Fix $`p`$ and set $`R=3p-1\ge3p_*-1\gt 0`$. For complex $`t`$ with $`|t|\le\rho`$ and real $`y`$ we have $`|V|\ge v=R-p\rho^2-2(1-p)\rho-\rho^2`$. If $`v\gt 0`$, then $`Z`$, $`N`$ and $`H`$ are analytic in $`t`$ on a neighbourhood of $`|t|\le\rho`$. They are even in $`t`$, because $`t\mapsto-t`$ corresponds to $`y\mapsto\pi-y`$. So $`H=\sum_kh_k(p)\tau^k`$ for $`|\tau|\le\rho^2`$.

*Coefficients.* Write $`\sqrt R\,V^{-1/2}=\sum_mr_m(c)t^m`$ with $`c=\cos y`$. Since $`V=R+2(1-p)c\,t-(p+c^2)t^2`$, the identity $`V\,\partial_tV^{-1/2}=-\frac12(\partial_tV)V^{-1/2}`$ gives $`r_0=1`$ and

```math
mR\,r_m=-(2m-1)(1-p)\,c\,r_{m-1}+(m-1)(p+c^2)\,r_{m-2}.
```

The average of $`c^{2j}`$ is $`\binom{2j}j4^{-j}`$, and odd powers average to zero. This gives the coefficients of $`\sqrt RZ`$ and $`\sqrt RN`$, and those of $`X`$, $`n`$, $`H`$ by multiplication of series. All are polynomials in $`p`$ and $`1/R`$. The first ones are

```math
\sqrt RZ=1+\frac{3p(p+1)}{4R^2}\tau+\dots,\qquad\sqrt RN=p+\frac{p(3p^2-9p+4)}{4R^2}\tau+\dots
```

At $`\tau=0`$ we have $`X=1/R`$, $`n=p^2/R`$ and $`EX=p(1-p)/R`$. So $`n+EX=p/R`$, $`\Phi=1`$ and $`h_0=0`$. The $`\tau`$-coefficient of $`F_1`$ is $`-\dfrac{3p(p^2-5p+2)}{2R^3}`$. The value of $`F_2`$ at $`\tau=0`$ is $`p(p-p_*)/R`$. As $`p^2-5p+2=(p-p_*)(p-p_+)`$, the choice of $`\kappa`$ gives $`h_1=0`$. The program verifies $`h_0=h_1=0`$ symbolically (claim 1).

*Tail.* On $`|t|=\rho`$ put $`\bar X=(1+\rho)^2/v`$, $`\bar n=(p+\rho)^2\bar X`$ and $`\bar E=(1-p)(p+\rho^2)`$. Then $`|X|\le\bar X`$, $`|n|\le\bar n`$, $`|E|\le\bar E`$, and

```math
|H|\le S:=\bar X(2\bar n+\bar E\bar X)+\bar n+\bar E\bar X+\kappa\rho^2\big((1-p_*)\bar n+p_*\bar E\bar X\big)+\tfrac12\rho^4(\bar n+\bar E\bar X).
```

Cauchy's estimate gives $`|h_k|\le S\rho^{-2k}`$. With $`\theta=\tau/\rho^2\lt 1`$,

```math
\Big|\sum_{k\gt 12}h_k\tau^{k-2}\Big|\le S\rho^{-4}\,\frac{\theta^{11}}{1-\theta}.
```

On a $`p`$-interval the program takes the end point that makes each factor largest (lower end for $`v`$, $`1-p`$ and $`\kappa`$, upper end for $`p+\rho`$ and $`p+\rho^2`$). It covers $`[p_*,1]`$ by 4000 intervals. On each it bounds $`h_2+\sum_{k=3}^{12}h_k\tau^{k-2}`$ from below for $`\tau\in[0,\frac1{256}]`$ and subtracts the tail bound. The smallest result exceeds $`0.0414`$ (claim 2). For comparison, $`h_2(1)=11/256=0.04296875`$. $`\square`$

**Lemma 10 (all other amplitudes).** $`H\gt 0`$ at every point of $`\mathcal D`$ with $`\frac1{16}\le t\lt 1`$.

*Proof.* Since $`\frac12\tau-0.053\tau^2\ge0`$ for $`\tau\le1`$, these points lie in $`[p_*,1]\times[\frac1{16},1]`$. The program covers this rectangle by closed boxes $`[p_1,p_2]\times[t_1,t_2]`$. Each box is closed for one of three reasons.

1. *Outside.* $`p_2\lt p_*+\frac12t_1^2-0.053\,t_1^4`$ or $`p_2(3-t_1)\lt 1+t_1`$. The function $`\frac12\tau-0.053\tau^2`$ increases on $`[0,1]`$, and $`(1+t)/(3-t)`$ increases in $`t`$. So no point of the box is in $`\mathcal D`$.
2. *$`H\gt 0`$.* On the box $`v\gt 0`$, so $`H`$ is continuously differentiable there. With $`(p_0,t_0)`$ a point of the box, the mean value theorem gives

```math
H(p,t)\in H(p_0,t_0)+\partial_pH(\text{box})\,(p-p_0)+\partial_tH(\text{box})\,(t-t_0).
```

The three enclosures come from Lemma 8, with the derivatives of $`H`$ obtained by the product and quotient rules. The lower end is positive.
3. *$`X`$ large.* The bound $`\zeta`$ of Lemma 7 with 256 cells satisfies $`(3p_*-1)\zeta^2\gt 1+\frac12t_2^4`$. Then every point of the box that satisfies (D0) violates the second condition in (D1).

A box that is not closed is cut into four. The program ends with no open box after visiting 111220 boxes (claim 3). $`\square`$

**Second proof that $`H\gt 0`$ on $`\mathcal D`$.** The program `src/second.cpp` shares no code with `verify.py`. It encloses each average cell by cell. On a cell of length $`\ell`$ with midpoint $`y_i`$ it uses $`\frac1\ell\int f=f(y_i)+\frac{\ell^2}{24}f''(\xi)`$, with $`f''`$ enclosed over the whole cell. The derivatives in $`p`$ and $`t`$ are enclosed by their ranges over the cells. For $`0\lt t\le\frac1{16}`$ it uses Taylor's formula in $`t`$ with the coefficients up to order 9 at $`t=0`$ (exact with 12 midpoint nodes, because the order $`m`$ term is a trigonometric polynomial of degree at most $`m`$) and the order 10 coefficient enclosed over $`t\in[0,\frac1{16}]`$. It closes every box (`runs/second.log`). For $`0\lt t\le\frac1{16}`$ its lower bound of $`H/t^4`$ is only about $`4.5\cdot10^{-5}`$, so it confirms the positivity in Lemma 9 and not the constant $`0.0414`$. Proposition 6 uses only the positivity. It uses the same functions $`H`$, the same region $`\mathcal D`$ and Lemma 7, so it is a check of the computation and not of Lemmas 1 to 6.

## 5. Remarks

- *Where the cutoff enters.* $`H`$ is built from $`p_*`$, and $`h_1=0`$ holds only for this value. With the cutoff $`b=0.85`$ instead of $`b_*`$ the statement of Proposition 6 is false. Claim 6 certifies grid points with $`B\gt 0.85`$ and $`\Phi\lt 1`$. This agrees with the example at $`b=0.85`$ in the note of Zhang and Cui.
- *The constant.* The constant $`\frac12`$ in Proposition 6 is not optimal. It is limited by the choice of $`H`$. In a floating-point sample of 5650 pairs with $`B\ge b_*`$ (`src/random_check.py`) the smallest value of $`(\Phi-1)/t^4`$ was above $`2.42`$. This is a sample and not a proved bound.
- *What is not covered.* The theorem concerns the functional and the class $`\mathcal Q(A,b)`$ of the question. Nothing is claimed about the exact value of $`A_c(b)`$ for $`b\lt b_*`$.
