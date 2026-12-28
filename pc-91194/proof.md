# Exactly one marginal launch parameter: full proof

Conventions. $`\ell=1/5`$, $`I=4/25`$, $`J`$ is the rotation of the plane by $`+\pi/2`$, $`[X,W]=(JX)\cdot W`$. For $`\kappa\gt 2`$ put $`r=(\kappa+\sqrt{\kappa^2-4})/2\gt 1`$, so $`\kappa=r+1/r`$, and $`\kappa`$ is an increasing function of $`r`$. The letters $`c,K,K_1,\dots`$ denote positive constants that may depend on $`\kappa`$ but not on the spin.

**Theorem.** There is exactly one marginal $`\kappa\gt 2`$. It satisfies

```math
5.45663667718\lt \kappa_*\lt 5.45663667720 .
```

For $`2\lt \kappa\lt \kappa_*`$ the normal force reaches zero at a finite shifted time for all large spins. For $`\kappa\gt \kappa_*`$ contact persists on every fixed shifted horizon and $`U(s)\ge c s^2`$ for all large $`s`$.

What is proved by hand: Sections 1 to 4, Lemmas 9 to 11, Lemmas 14 to 17 and Section 7. What is proved by computer with outward rounded interval arithmetic: Propositions 12 and 13. The program is `verify.py`.

Credit. The reduction to the planar system, the two outcomes, existence of a marginal parameter, and the bounds 2.01 and 64 are in the note attached to the problem (github.com/DelicateNorman/tippe-top-contact, commit 890cd75). Sections 1 to 4 prove again, in our own order, what we use from it. Uniqueness is new here. The bound 2.01 is not used.

## 1. Exact scaled equations

Put $`\delta=1/\Omega`$, $`\tau=\Omega t`$ and

```math
u=(\sqrt\delta X,\mathsf U),\quad \omega=(W/\sqrt\delta, w/\delta),\quad v=V/\sqrt\delta,\quad \mathsf U=\sqrt{1-\delta|X|^2},\quad d=1-\ell \mathsf U,
```

```math
S=V+J(dW+\ell wX),\quad R=\frac{\ell}{I}(dJS-\delta\ell JX),\quad p=\delta N/\ell,\quad E=V-\ell JW .
```

**Lemma 1.** With a prime for $`d/d\tau`$ the equations of motion are

```math
X'=J(wX-\mathsf UW),\quad W'=pR,\quad V'=-\ell pS,\quad w'=-\delta\frac{\ell^2}{I}p[X,S].
```

Put $`a=\ell|X|^2`$, $`x=-X\cdot W`$, $`q=[X,W]`$ and $`C=|W|^2`$. Then $`C=\ell(x^2+q^2)/a`$, $`\dot h=\ell q`$, and

```math
a'=2\ell \mathsf Uq,\quad x'=-wq-pX\cdot R,\quad q'=p-5\delta,\quad p=\frac{5\delta+\mathsf UC+wx}{D},\quad D=1-[X,R],\tag{1.1}
```

```math
E'=\ell p\left(\tfrac14(1-\mathsf U)S-\tfrac14\delta X\right),\quad R=\tfrac54\left(d(JE-(d+\ell)W-\ell wX)-\delta\ell JX\right).\tag{1.2}
```

*Proof.* For vectors $`\alpha=(\alpha_h,\alpha_3)`$ and $`\beta=(\beta_h,\beta_3)`$ the cross product has horizontal part $`\alpha_3J\beta_h-\beta_3J\alpha_h`$ and vertical part $`[\alpha_h,\beta_h]`$. Hence $`\omega\times u`$ has horizontal part $`(wJX-\mathsf UJW)/\sqrt\delta`$ and vertical part $`[W,X]=-q`$. Since $`d/d\tau=\delta d/dt`$, this gives $`X'`$, and $`\mathsf U'=-\delta q`$, so $`\dot h=-\ell\dot u_z=\ell q`$. Next $`b=(\ell\sqrt\delta X,-d)`$, so $`P(\omega\times b)=(\ell wJX+dJW)/\sqrt\delta`$ and $`v_A=S/\sqrt\delta`$. The torque vector $`G=\frac1I b\times(z-v_A)`$ has horizontal part $`\frac1I(dJS/\sqrt\delta-\ell\sqrt\delta JX)`$ and vertical part $`-\frac{\ell}{I}[X,S]`$. Multiply by $`N=\ell p/\delta`$ to get $`W'`$, $`V'`$, $`w'`$. The identity $`|X|^2|W|^2=(X\cdot W)^2+[X,W]^2`$ gives $`C`$. Differentiation gives $`a'`$ and $`x'`$. It also gives $`q'=[X',W]+[X,W']=\mathsf UC+wx+p[X,R]`$. The formula for $`N`$ becomes $`Dp=5\delta+\mathsf UC+wx`$, where $`\ell(G\times u)_z=[R,X]=-[X,R]`$ and $`[\omega\times(\omega\times u)]_z=(wW\cdot X-\mathsf U|W|^2)/\delta`$. Subtracting gives $`q'=p-5\delta`$. For $`E'`$ use $`\ell/I=5/4`$ and $`\ell^2/I=1/4`$: $`E'=-\ell p(S+JR)`$, $`JR=\frac54(-dS+\delta\ell X)`$ and $`1-\frac54d=-\frac14(1-\mathsf U)`$. Finally $`S=E+J((d+\ell)W+\ell wX)`$ and $`J^2=-1`$ give $`R`$. $`\square`$

Claim 1 of the program tests all these identities, starting from the vector definitions in the problem, with exact rational arithmetic and no tolerance.

**Launch data.** At $`t=0`$ we have $`|X|^2=5\kappa`$, $`W=V=0`$, $`w=1`$. So $`a=\kappa`$, $`x=q=0`$, $`E=0`$.

**Limit system.** For $`\delta=0`$, $`w=1`$, $`E=0`$ we have $`\mathsf U=1`$, $`d=4/5`$, $`R=-W-\ell X`$, $`D=1+q`$, $`-X\cdot R=a-x`$. So (1.1) becomes

```math
a'=\tfrac25q,\quad x'=p(a-x)-q,\quad q'=p,\quad p=\frac{x+C}{1+q},\quad C=\frac{x^2+q^2}{5a}.\tag{1.3}
```

## 2. The delay near launch

This section and the next are qualitative. The definition of a marginal parameter fixes $`\kappa`$ and $`s`$ and then lets the spin tend to infinity. So it is enough that constants exist, independent of the spin. They are not computed, and no error bound at finite spin is claimed.

Fix $`\kappa\gt 2`$. Put $`y=(a-\kappa,x,q)`$, $`Z=|E|+|w-1|`$ and $`b(\tau)=\delta e^{r\tau}\ge\delta`$.

**Local estimates.** There are $`\eta_0,\delta_0,K\gt 0`$ so that $`|y|+Z\le\eta_0`$ and $`\delta\le\delta_0`$ imply $`D\ge1/2`$ and

```math
|p-5\delta-x|\le K(|y|+\delta+Z)^2,\quad |y'-My-\delta f|\le K(|y|+\delta+Z)^2,\quad |E'|+|w'|\le K\delta|p|,\tag{2.1}
```

```math
M=\begin{pmatrix}0&0&2/5\\0&\kappa&-1\\0&1&0\end{pmatrix},\qquad f=(0,5\kappa,0)^T .
```

Indeed $`|X|^2=5a`$ and $`|W|^2=C\le K|y|^2`$, so $`X`$, $`W`$ and $`V=E+\ell JW`$ are bounded. By (1.2) and $`0\le1-\mathsf U\le\delta|X|^2`$ we get $`R=-W-\ell X+O(\delta+Z)`$. So $`D=1+q+O(\delta+Z)`$ and $`-X\cdot R=a-x+O(\delta+Z)`$. Then $`p=(5\delta+x+(w-1)x+\mathsf UC)/D`$ gives the first bound. In particular $`p=O(|y|+\delta+Z)`$. Insert this in (1.1): $`x'=-q+\kappa(5\delta+x)`$ up to products of two small quantities, $`q'=p-5\delta=x`$ up to such products, and $`a'=\frac25q+O(\delta|q|)`$. The last bound in (2.1) is (1.2) and Lemma 1.

**Linear solution.** The eigenvalues of $`M`$ are $`0,1/r,r`$, and they are distinct because $`r\gt 1`$. So $`|e^{Mt}|\le Ke^{rt}`$ for $`t\ge0`$. Let $`y_0`$ solve $`y_0'=My_0+\delta f`$, $`y_0(0)=0`$. Then $`|y_0|\le K_1b`$ and

```math
x_0=5\kappa\delta\frac{e^{r\tau}-e^{\tau/r}}{r-1/r}\ge0 .
```

The function $`(5\delta+x_0)/b=5e^{-r\tau}+5\kappa(1-e^{-(r-1/r)\tau})/(r-1/r)`$ is continuous and positive on $`[0,\infty)`$ and has a positive limit. So $`5\delta+x_0\ge c b`$ for all $`\tau\ge0`$.

**Lemma 2.** There are $`\eta\gt 0`$, $`K`$ and $`\delta_1\gt 0`$ so that for $`\delta\lt \delta_1`$ and as long as $`b\le\eta`$ the solution exists, $`D\ge1/2`$, $`p\gt 0`$, $`|y-y_0|\le Kb^2`$ and $`Z\le K\delta b`$.

*Proof.* Let $`K_0=2K_1+2`$ and choose $`\eta`$ with $`K_0\eta\le\eta_0`$. Consider the longest interval from $`\tau=0`$ on which $`b\le\eta`$ and $`|y|+Z\le K_0b`$. It is nontrivial, since the left side is zero at $`\tau=0`$. On it (2.1) holds and $`|p|\le Kb`$. Since $`\int_0^\tau b\le b(\tau)/r`$, we get $`Z\le K\delta b`$. Variation of constants gives

```math
|y-y_0|\le K\int_0^\tau e^{r(\tau-t)}b(t)^2dt=Kb(\tau)^2\int_0^\tau e^{-r(\tau-t)}dt\le\frac Krb(\tau)^2 .
```

So $`|y|+Z\le K_1b+K'b^2+K'\delta b`$, which is less than $`K_0b`$ when $`\eta`$ and $`\delta_1`$ are small. Hence the interval ends only at $`b=\eta`$. Also $`p\ge5\delta+x_0-K''b^2\ge cb-K''b^2\gt 0`$ for small $`\eta`$. $`\square`$

**Shifted time.** Let $`s=\tau-(\log\Omega)/r`$. This is the $`s`$ of the problem, and $`b=e^{rs}`$. For fixed $`s`$ and $`\delta\to0`$ the linear solution tends to

```math
Le^{rs}\left(\tfrac{2}{5r},r,1\right),\qquad L=\frac{5\kappa}{r(2r-\kappa)},
```

because $`2r-\kappa=r-1/r`$ and because $`\delta e^{\tau/r}\to0`$. (Integrate $`x_0`$ once for $`q`$ and once more for $`a`$.)

## 3. The limit and its transfer to contact

**Lemma 3.** (a) As $`\delta\to0`$, the functions $`(a,x,q)`$ converge, uniformly on compact subsets of $`s\le s_0=(\log\eta)/r`$, to the unique solution of (1.3) with

```math
(a-\kappa,x,q)=Le^{rs}\left(\tfrac{2}{5r},r,1\right)+O(e^{2rs}),\qquad s\to-\infty .\tag{3.1}
```

(b) Let $`s_1`$ be such that this solution exists on $`(-\infty,s_1]`$ with $`a\gt 0`$ and $`1+q\gt 0`$. Then $`(a,x,q,p)_\delta\to(a,x,q,p)`$ uniformly on $`[s_0,s_1]`$, where the exact equations are continued without regard to the sign of $`p`$.
(c) If $`p\gt 0`$ on $`(-\infty,s_1]`$, the regular positive branch persists up to $`s_1`$ for all large $`\Omega`$, and $`U(s_1)=q(s_1)/5`$.
(d) If $`p`$ has a first zero $`s_*`$, then for every $`s\gt s_*`$ the positive branch does not persist to $`s`$ for large $`\Omega`$. So $`\kappa`$ is not marginal.

*Proof.* (a) By Lemma 2 the functions are bounded with bounded derivatives on compact sets, and $`Z\to0`$. By the theorem of Arzela and Ascoli every sequence $`\delta\to0`$ has a subsequence that converges on compact sets. The limit solves (1.3) by (1.1) and (1.2). It satisfies (3.1) by Lemma 2 and the limit of $`y_0`$. Such a solution has $`a\to\kappa`$, $`q\gt 0`$, $`x/q\to r`$ and $`p\gt 0`$ near $`-\infty`$. By Lemma 4 below its orbit is unique as a curve over $`q`$. The time along the curve is fixed by $`ds=dq/p`$ and $`q e^{-rs}\to L`$. So the limit does not depend on the subsequence.

(b) Take a compact tube around the limit curve on $`[s_0,s_1]`$ in which $`a`$ and $`1+q`$ are bounded below. While the exact solution is in the tube and $`Z\le Z_0`$ with $`Z_0`$ small, $`X,W,V`$ are bounded and $`D=1+q+O(\delta+Z)`$ is bounded below. So $`p`$ is bounded and $`|E'|+|w'|\le K\delta`$. Hence $`Z\to0`$ uniformly, and $`(a,x,q)_\delta`$ solves (1.3) up to an error $`o(1)`$. Gronwall's inequality and convergence at $`s_0`$ keep the solution in the tube up to $`s_1`$ and give uniform convergence. The formula for $`p`$ in (1.1) then gives convergence of $`p`$.

(c) Up to $`s_0`$ use Lemma 2. On $`[s_0,s_1]`$ the limit $`p`$ has a positive minimum, so $`p_\delta\gt 0`$ and $`D\gt 0`$ for small $`\delta`$. Also $`\dot h=\ell q_\delta`$.

(d) At $`s_*`$ we have $`q\gt 0`$ and $`x+C=0`$. By (4.2) below $`C'=2p(x/5-C)=0`$ there, so $`(1+q)p'=x'+C'=-q\lt 0`$. So the continued limit has $`p\lt 0`$ at times $`s_1\gt s_*`$ arbitrarily close to $`s_*`$. By (b), $`p_\delta(s_1)\lt 0`$ for small $`\delta`$, while $`D\gt 0`$. Hence $`N`$ vanishes before $`s_1`$. $`\square`$

So $`\kappa`$ is marginal if and only if the solution of (1.3) and (3.1) has $`p\gt 0`$ for all $`s`$ and $`q(s)/(5\log s)\to1/2`$.

## 4. The planar system

As long as $`p\gt 0`$, $`q`$ increases and can be used as the independent variable. Then

```math
a_q=\frac{2q}{5p},\qquad x_q=a-x-\frac qp,\qquad p=\frac{x+C}{1+q}.\tag{4.1}
```

Direct differentiation of $`C`$ along (1.3), and of $`(1+q)p=x+C`$, gives

```math
C'=2p\left(\tfrac x5-C\right),\qquad (1+q)p_q=a+\tfrac75x-\frac qp-(2q+3)p .\tag{4.2}
```

With $`\Phi(a,x)=q/p`$ at fixed $`q`$ we have

```math
\Phi_a=m=\frac{q(x^2+q^2)}{5a^2p^2(1+q)}\gt 0,\qquad \Phi_x=-n,\quad n=\frac{q(1+2x/(5a))}{p^2(1+q)} .\tag{4.3}
```

Claim 1 of the program tests (4.2), (4.3) and (6.2) below exactly at random rational points.

We call *orbit of $`r`$* the solution of (4.1) with $`p\gt 0`$ on some $`(0,q_1)`$ and $`a\to\kappa`$, $`x/q\to r`$ as $`q\to0`$.

**Lemma 4.** For each $`r\gt 1`$ there is at most one orbit of $`r`$ near $`q=0`$.

*Proof.* Write $`x=q\mathsf y`$ and $`p=q\mathsf v`$. Then $`\mathsf v\to r`$, and (4.1) reads $`a_q=\frac2{5\mathsf v}`$, $`q\mathsf y_q=a-q\mathsf y-1/\mathsf v-\mathsf y`$. Here $`\mathsf v=(\mathsf y+q(\mathsf y^2+1)/(5a))/(1+q)`$ is a smooth function of $`(a,\mathsf y,q)`$ near $`(\kappa,r,0)`$. Let $`\alpha,\beta`$ be the differences of $`a`$ and $`\mathsf y`$ for two orbits, and let $`\lambda=1-1/r^2\gt 0`$. Then $`|\alpha_q|\le K(|\alpha|+|\beta|)`$ and $`q\beta_q=-(\lambda+o(1))\beta+O(|\alpha|)`$. Let $`B(q)=\sup_{(0,q]}|\beta|`$, which is finite. Since $`\alpha\to0`$ at $`q=0`$, Gronwall's inequality gives $`|\alpha|\le KqB(q)`$ for small $`q`$. Since $`(q^\lambda\beta)_q=q^{\lambda-1}(o(1)\beta+O(|\alpha|))`$ and $`q^\lambda\beta\to0`$, integration gives $`|\beta(q)|\le\frac1\lambda(o(1)+Kq)B(q)`$. The right side increases with $`q`$ if $`o(1)`$ is replaced by its supremum. So $`B(q)\le\frac12B(q)`$ for small $`q`$. Hence $`B=0`$ and $`\alpha=0`$. $`\square`$

**Lemma 5.** On an orbit, as long as $`p\gt 0`$:
(i) $`a\gt \kappa`$, $`C\le a/5`$, $`|x|\le a`$ and $`p\le\frac{6a}{5(1+q)}`$.
(ii) If $`x\le0`$ then $`|x|\le q^2/(4a)`$.
(iii) $`\frac{d}{dq}a^2\ge\frac23q(1+q)`$. So $`a(q)^2\ge a(q_1)^2+\frac29(q^3-q_1^3)+\frac13(q^2-q_1^2)`$ for $`q\ge q_1`$, and $`a(q)^2\ge4+\frac29q^3+\frac13q^2`$.
(iv) If $`p`$ has no zero, the orbit exists for all $`s`$ and $`q\to\infty`$. So if $`q`$ stays bounded, $`p`$ has a zero at a finite $`s`$.

*Proof.* (i) $`a`$ increases. Near $`q=0`$ we have $`C\lt a/5`$. At a first point with $`C=a/5`$ we have $`x^2+q^2=a^2`$, so $`x\le a`$ and $`C'=2p(x-a)/5\le0\lt \frac{2}{25}q=(a/5)'`$. This is impossible at a first contact from below. Then $`x^2\le5aC\le a^2`$ and $`p\le(a+a/5)/(1+q)`$. (ii) $`p\gt 0`$ gives $`|x|\lt C\le\frac15|x|+\frac{q^2}{5a}`$, using $`x^2\le a|x|`$. (iii) $`(a^2)_q=\frac{4aq}{5p}`$ and (i). Also $`\kappa^2\gt 4`$. (iv) $`a'=\frac25q`$, $`q'\le\frac65a`$ and $`|x|\le a`$ exclude blow-up in finite $`s`$, and $`a\geq\kappa`$. So if $`p`$ has no zero, the orbit exists for all $`s`$. Suppose that $`q`$ then stays below a finite bound $`q_b`$. First, $`a`$ is bounded: put $`\mathsf K=a+\frac25x`$, so $`\mathsf K\ge\frac35a`$ by (i), and (4.1) gives $`\mathsf K_q=\frac25(a-x)\le\frac45a\le\frac43\mathsf K`$. Since $`\mathsf K\to\kappa`$ as $`q\to0`$, we get $`\frac35a\le\mathsf K\le\kappa e^{4q_b/3}`$. Second, $`a`$ is unbounded: $`q`$ is positive and increasing in $`s`$, so $`a'=\frac25q`$ is bounded below by a positive constant for large $`s`$. This is a contradiction, so $`q\to\infty`$. $`\square`$

**Lemma 6 (growth).** Suppose that at some $`q_0`$ an orbit has $`p\gt 0`$, $`x\ge a/2`$, and either $`a^2\gt 340+\frac29q_0^3+\frac13q_0^2`$ or $`q_0\ge22`$. Then $`p\gt 0`$ and $`x\gt a/2`$ for all $`q\gt q_0`$, and $`q(s)\ge cs^2`$ for large $`s`$.

*Proof.* We have $`a^2\gt \frac{24}5q(1+q)`$ for all $`q\ge q_0`$ that are reached with $`p\gt 0`$. In the first case Lemma 5 (iii) gives $`a^2\gt 340+\frac29q^3+\frac13q^2`$, and this exceeds $`\frac{24}5q(1+q)`$ for all $`q\ge1/1000`$ (claim 5), and clearly also for smaller $`q`$, where $`\frac{24}5q(1+q)\lt 1`$. In the second case $`4+\frac29q^3+\frac13q^2\gt \frac{24}5q(1+q)`$ for $`q\ge22`$ (claim 5). On $`x=a/2`$ we have $`p\ge x/(1+q)=\frac a{2(1+q)}`$, so in time $`s`$

```math
(x-a/2)'=\frac{pa}2-\frac65q\ge\frac{a^2}{4(1+q)}-\frac65q\gt 0 .
```

So $`x\gt a/2`$ after $`q_0`$, and $`x\gt 0`$ keeps $`p\gt 0`$. Then $`a^2\ge\frac29q^3`$ gives $`q'=p\ge\frac{a}{2(1+q)}\ge c\sqrt q`$ for $`q\ge1`$. So $`(\sqrt q)'\ge c/2`$. $`\square`$

**Lemma 7 (three classes).** For each $`r\gt 1`$ exactly one of these holds.
(Z) $`p`$ has a zero at finite $`s`$.
(G) $`p`$ has no zero and $`x\ge a/2`$ at some $`q\ge22`$. Then $`U(s)\ge cs^2`$ for large $`s`$.
(M) $`p`$ has no zero and $`x\lt a/2`$ for all $`q\ge22`$. Then $`(\log a)/q\to2/5`$ and $`U(s)/\log s\to1/2`$.
So $`\kappa`$ is marginal exactly in case (M).

*Proof.* The cases exclude each other and exhaust all possibilities. Case (Z) is not marginal by Lemma 3 (d). In case (G) use Lemma 6, and $`U/\log s\to\infty`$. Consider case (M) and put $`\rho=x/a`$, so $`\rho\lt 1/2`$ for $`q\ge22`$. By (4.1)

```math
\rho_q=1-\rho-\left(1+\tfrac25\rho\right)\frac{q}{ap}.
```

If $`\rho\le0`$ then $`|\rho|\le q^2/(4a^2)\to0`$ by Lemma 5. Suppose $`\limsup\rho\gt 0`$. Then there is $`\eta\in(0,1/2)`$ with $`\rho\ge\eta`$ at arbitrarily large $`q_1`$. Where $`\eta\le\rho\le1/2`$ we have $`p\ge\eta a/(1+q)`$, so $`\frac q{ap}\le\frac{q(1+q)}{\eta a^2}\le\frac{9(1+q)}{2\eta q^2}\to0`$. So for large $`q_1`$ we have $`\rho_q\ge1/4`$ as long as $`\eta\le\rho\le1/2`$. Then $`\rho`$ increases from $`q_1`$ on and reaches $`1/2`$, a contradiction. Hence $`\rho\to0`$. Now $`\mathsf K=a(1+\frac25\rho)`$ satisfies $`(\log\mathsf K)_q=\frac25\frac{1-\rho}{1+2\rho/5}\to\frac25`$, so $`(\log a)/q\to2/5`$. Since $`a'=\frac25q`$ and $`q`$ increases to infinity, there are $`c,K\gt 0`$ with $`cs\le a(s)\le Ksq(s)`$ for large $`s`$. Take logarithms and divide by $`q`$. Since $`(\log q)/q\to0`$, we get $`(\log s)/q\to2/5`$, so $`U/\log s=q/(5\log s)\to1/2`$. $`\square`$

**Lemma 8.** Every $`\kappa\ge64`$ is in class (G).

*Proof.* Let $`f(q)=\frac9{10}(1-e^{-q})`$ on $`0\lt q\le1`$. Then $`f+f_q=\frac9{10}`$. Since $`e^{-1}\lt 3/8`$, $`f(1)\gt \frac9{10}\cdot\frac58\gt \frac12`$, and by concavity $`f(q)\ge qf(1)\gt q/2`$. As $`q\to0`$, $`x/(aq)\to r/\kappa=1/(1+r^{-2})\gt \frac9{10}`$, so $`x\gt af`$ for small $`q`$. At a first point with $`x=af`$ we have $`p\ge\frac{af}{1+q}\ge\frac{af}2`$ and in time $`s`$

```math
(x-af)'=pa(1-f-f_q)-\left(1+\tfrac25f\right)q\ge\tfrac1{10}\cdot\frac{a^2f}2-\tfrac75q\ge\left(\frac{64^2}{40}-\frac75\right)q\gt 0 .
```

This is impossible at a first contact from above. So $`x\gt af\gt 0`$ on $`(0,1]`$, $`p\gt 0`$ there, and $`q=1`$ is reached by Lemma 5 (iv). At $`q=1`$ we have $`x\gt a/2`$ and $`a^2\gt 64^2\gt 341\gt 340+\frac29+\frac13`$. Lemma 6 applies. $`\square`$

**Lemma 9 (zero trap).** Let $`p_0\gt 0,a_0,\mathsf K_0`$ be the values of $`p`$, $`a`$, $`\mathsf K=a+\frac25x`$ at $`q_0\gt 0`$. Let $`\Delta\gt 0`$, $`q_1=q_0+\Delta`$ and

```math
\mathsf M=\left(\mathsf K_0+\frac{7q_1^2}{20a_0}\right)e^{2\Delta/5},\qquad \gamma=q_0-\mathsf Mp_0 .
```

If $`\gamma\gt 0`$ and $`p_0^2\le2\Delta\gamma/(1+q_1)`$, then $`p`$ has a zero at some $`q\le q_1`$.

*Proof.* Suppose $`p\gt 0`$ on $`[q_0,q_1]`$. By (4.1), $`\mathsf K_q=\frac25\mathsf K-\frac{14}{25}x`$. By Lemma 5 (ii) this is at most $`\frac25\mathsf K+\frac{14}{25}\frac{q_1^2}{4a_0}=\frac25(\mathsf K+\frac{7q_1^2}{20a_0})`$. So $`\mathsf K\le\mathsf M`$ on $`[q_0,q_1]`$. Since $`C\ge0`$, $`x\le(1+q)p`$. So (4.2) gives

```math
(1+q)pp_q=(\mathsf K+x)p-q-(2q+3)p^2\le\mathsf Kp-q-(q+2)p^2\le\mathsf Mp-q_0 .
```

While $`p\le p_0`$ the right side is at most $`-\gamma\lt 0`$, so $`p`$ decreases and stays below $`p_0`$. Hence $`(p^2)_q\le-2\gamma/(1+q_1)`$ and $`p(q_1)^2\le p_0^2-2\Delta\gamma/(1+q_1)\le0`$, a contradiction. $`\square`$

## 5. Validated integration

**Lemma 10 (start at $`q=0`$).** Let $`N\ge2`$. The recursion obtained by inserting $`a=\sum a_kq^k`$, $`\mathsf y=\sum y_kq^k`$ with $`a_0=\kappa`$, $`y_0=r`$ in $`a_q=\frac2{5\mathsf v}`$, $`(q\mathsf y)_q=a-q\mathsf y-1/\mathsf v`$ determines all $`a_k,y_k`$. In it $`y_k`$ has the factor $`k+1-r^{-2}\gt 0`$. Let $`A=\sum_{k\le N}a_kq^k`$, $`Y=\sum_{k\lt N}y_kq^k`$, $`\mathsf V=\mathsf v(A,Y,q)`$,

```math
d_a=A_q-\frac2{5\mathsf V},\qquad d_y=(qY)_q-A+qY+\frac1{\mathsf V}.
```

Let $`q_0\gt 0`$ and let $`\beta_a,\beta_y`$ be numbers with $`|d_a|\le\beta_a(q/q_0)^N`$ and $`|d_y|\le\beta_y(q/q_0)^N`$ on $`(0,q_0]`$. Let $`\varepsilon\gt 0`$, $`\varepsilon_a=q_0\varepsilon`$, and let $`\nu=q n`$ and $`m`$ be as in (4.3). Suppose that for all $`q\in(0,q_0]`$ and all $`|a-A|\le\varepsilon_a`$, $`|\mathsf y-Y|\le\varepsilon`$ we have $`a\gt 0`$, $`\mathsf v\gt 0`$ and

```math
(N+1+q-\nu)\varepsilon\gt |1-m|\varepsilon_a+\beta_y,\qquad \frac{N+1}{q_0}\varepsilon_a\gt \tfrac25(m\varepsilon_a+\nu\varepsilon)+\beta_a .\tag{5.1}
```

Then the orbit of $`r`$ exists on $`(0,q_0]`$ and satisfies $`|a-A|\le\varepsilon_a(q/q_0)^{N+1}`$ and $`|\mathsf y-Y|\le\varepsilon(q/q_0)^N`$ there.

*Proof.* The coefficient of $`y_k`$ in order $`k`$ is $`k+1`$ from $`(q\mathsf y)_q`$, minus $`r^{-2}`$ from $`1/\mathsf v`$. So the recursion is solvable. Let $`\alpha=a-A`$, $`\beta=\mathsf y-Y`$. By the mean value theorem on the convex set of admitted $`(a,\mathsf y)`$, with averaged values of $`m,\nu`$,

```math
\alpha_q=\tfrac25(m\alpha-\nu\beta)-d_a,\qquad q\beta_q=-(1+q-\nu)\beta+(1-m)\alpha-d_y .
```

Start at $`q=\theta\in(0,q_0)`$ with $`\alpha=\beta=0`$. Let $`\sigma=q/q_0\leq1`$. At a first point where $`\beta=\pm\varepsilon\sigma^N`$ while $`|\alpha|\le\varepsilon_a\sigma^{N+1}`$, the first inequality in (5.1) gives $`\pm q\beta_q\lt N\varepsilon\sigma^N=q(\varepsilon\sigma^N)_q`$. At a first point where $`\alpha=\pm\varepsilon_a\sigma^{N+1}`$ while $`|\beta|\le\varepsilon\sigma^N`$, the second gives $`\pm\alpha_q\lt \frac{N+1}{q_0}\varepsilon_a\sigma^N=(\varepsilon_a\sigma^{N+1})_q`$. So the solution cannot leave the region on $`[\theta,q_0]`$. Let $`\theta\to0`$. By compactness a subsequence converges on compact subsets of $`(0,q_0]`$ to a solution in the region. It has $`a\to\kappa`$ and $`\mathsf y\to r`$, so it is the orbit of $`r`$ by Lemma 4. $`\square`$

The bounds $`\beta_a,\beta_y`$ come from polynomials. With $`\mathrm{Den}=YA+\frac q5(Y^2+1)`$ we have $`1/\mathsf V=A(1+q)/\mathrm{Den}`$. So $`d_a\mathrm{Den}`$ and $`d_y\mathrm{Den}`$ are polynomials in $`q`$. Their coefficients of order below $`N`$ vanish by the recursion. The program bounds $`\sum_{k\ge N}|c_k|q_0^k`$ above and $`\mathrm{Den}`$ below on $`[0,q_0]`$, for all $`r`$ in the box at once. The recursion and (5.1) make sense at $`r=1`$ too, so the first box may be closed at $`r=1`$. We use the result only for $`r\gt 1`$.

*Continuity.* Let (5.1) hold on a closed interval of $`r`$ with one $`q_0`$ and with a common bound for $`\varepsilon`$. Let $`r_j\to r\gt 1`$ in it. The orbits of $`r_j`$ lie in uniformly bounded regions on $`(0,q_0]`$, so a subsequence converges to an orbit of $`r`$ (the bounds keep $`a\to\kappa`$ and $`\mathsf y\to r`$). By Lemma 4 the full sequence converges. So $`(a,x)`$ at $`q_0`$ depends continuously on $`r`$, and so does $`(a,x)`$ at any later $`q`$ that is reached with $`p\gt 0`$.

**Lemma 11 (one step).** Let a set of states at $`q`$ be contained in $`\{c+J\varrho+Qe\}`$ with a point $`c`$, $`|\varrho|\le\mathrm{rad}`$, $`e`$ in a box that contains $`0`$, and let $`H`$ be its interval hull. Suppose a box $`W\supset H`$ satisfies $`p\gt 0`$ on $`W\times[q,q+h]`$ and $`H+[0,h]F(W,[q,q+h])\subset\operatorname{int}W`$, where $`F`$ is the right side of (4.1). Then all solutions from $`H`$ exist on $`[q,q+h]`$ and stay in $`W`$ with $`p\gt 0`$. Let $`\varphi`$ be the flow map of the step. If $`\varphi(c)\in[\varphi]`$ and $`D\varphi(z)\in[M]`$ for all $`z\in H`$, then

```math
\varphi(z)\in c^++J^+\varrho+Q^+e^+,\qquad e^+\supset(Q^+)^{-1}\left([\varphi]-c^++([M]J-J^+)\varrho+[M]Qe\right)
```

for every choice of $`c^+`$, $`J^+`$ and invertible $`Q^+`$.

*Proof.* The first part is the usual first exit argument. For the second use $`\varphi(z)=\varphi(c)+\bar M(z-c)`$ with $`\bar M\in[M]`$ by the mean value theorem, applied to each component on the convex box $`H`$, which contains $`c`$. $`\square`$

The program encloses $`\varphi(c)`$ and $`D\varphi`$ by Taylor polynomials of order $`N`$ in the step, with the coefficient of order $`N+1`$ evaluated on $`W\times[q,q+h]`$. For $`D\varphi`$ this coefficient is a matrix that multiplies the fundamental matrix at an intermediate point. With $`L`$ an upper bound of the row sum norm of $`DF`$ on $`W`$ and $`t=hL\lt 1`$, that matrix differs from the identity by at most $`e^t-1\le t/(1-t)`$ in each entry. The derivative $`DF`$ has the rows $`\frac25(m,-n)`$ and $`(1-m,n-1)`$. $`Q^+`$ is a rotation, and its inverse is divided by an enclosure of its determinant.

**Rounding.** Every operation is rounded outward with one step of `nextafter`. IEEE operations are correctly rounded, so this is safe. A sum of $`k`$ products is computed in floating point and widened by $`(2k+4)2^{-52}`$ times the sum of absolute values plus $`10^{-300}`$. The true error is at most $`(k+1)2^{-53}`$ times that sum, up to terms of second order and underflow. The constants $`1/5`$, $`2/5`$, $`2/9`$, $`7/20`$ are intervals. The values of $`q`$ are multiples of $`2^{-20}`$, so $`q+h`$ is exact. The bound for $`e^t`$, $`0\le t\le1`$, is the Taylor polynomial of degree 14 plus $`3\cdot10^{-12}`$, and the remainder is at most $`e/15!\lt 2.1\cdot10^{-12}`$.

**Proposition 12 (computer assisted, claims 2 and 3).** There are floating-point numbers $`\hat r_1\lt \hat r_2`$ with $`\hat r_1+1/\hat r_1\gt 5.45663658`$ and $`\hat r_2+1/\hat r_2\lt 5.45663678`$ so that every $`r\in(1,\hat r_1]`$ is in class (Z) and every $`r\in[\hat r_2,63.99]`$ is in class (G). Together with Lemma 8, all $`\kappa\geq\hat r_2+1/\hat r_2`$ are in class (G).

*Proof.* The file `certificate_boxes.txt` lists 412 closed intervals of $`r`$ that cover $`[1,\hat r_1]`$ and 101 that cover $`[\hat r_2,63.99]`$. The program checks in exact arithmetic that neighbours share their end points and that $`63.99+1/63.99\gt 64`$. For each interval it checks (5.1) at $`q_0=1/16`$ and then applies Lemma 11 step by step. It stops when the whole enclosure satisfies the hypotheses of Lemma 9 (label Z) or of the first case of Lemma 6 (label G). Both lemmas also need $`p\gt 0`$ at the point $`q_0`$ where they are applied. This holds on every orbit of the box, because Lemma 10 gives $`p\gt 0`$ on $`(0,1/16]`$ and Lemma 11 gives $`p\gt 0`$ on every completed step, up to and including its end point. Lemma 9 is used with an upper bound of $`\mathsf K_0`$ and $`p_0`$ and a positive lower bound of $`a_0`$ over the box, and its two conditions then hold for every orbit of the box, since both become weaker when $`\mathsf K_0`$ or $`p_0`$ decreases or $`a_0`$ increases. For label G, $`x\gt a/2`$ for all larger $`q`$ by Lemma 6, so the orbit is in class (G). $`\square`$

## 6. The window

Let $`I_w=[w_1,w_2]`$ be the interval of $`r`$ used in claim 4. It contains $`\hat r_1`$ and $`\hat r_2`$, and $`w_2-w_1\lt 2.1\cdot10^{-7}`$. Let $`Q=17/2`$.

**Proposition 13 (computer assisted, claim 4).** For every $`r\in I_w`$ the orbit has $`p\gt 0`$ on $`(0,Q]`$ and $`a(Q)\gt 31.7`$. For $`r_1\lt r_2`$ in $`I_w`$ let $`\xi=x_2-x_1`$ and $`\zeta=a_2-a_1`$ at equal $`q`$. Then at $`q=Q`$

```math
\xi\gt 0,\qquad -0.49\lt \zeta/\xi\lt -0.44 .
```

*Proof.* The enclosure of $`(a,x)`$ for all $`r\in I_w`$ comes from Lemmas 10 and 11. At each $`q`$ the segment between the two states lies in the convex enclosure, where $`p\gt 0`$. By the mean value theorem $`\Phi(a_2,x_2)-\Phi(a_1,x_1)=\bar m\zeta-\bar n\xi`$, where $`\bar m,\bar n`$ are averages of (4.3) over the segment. They lie in the interval enclosures of $`m`$ and $`n`$. So

```math
\zeta_q=\tfrac25(\bar m\zeta-\bar n\xi),\qquad \xi_q=(1-\bar m)\zeta+(\bar n-1)\xi .\tag{6.1}
```

This is a linear system with continuous coefficients, and $`\zeta\to\kappa_2-\kappa_1\gt 0`$ as $`q\to0`$. So $`(\zeta,\xi)\ne(0,0)`$ for $`0\lt q\le Q`$. While $`\zeta\ne0`$ the ratio $`\tau=\xi/\zeta`$ satisfies

```math
\tau_q=(1-\bar m)+(\bar n-1-\tfrac25\bar m)\tau+\tfrac25\bar n\tau^2 .
```

On $`(0,q_0]`$ with $`q_0=1/16`$ write $`\tau=q\eta`$ and $`\bar\nu=q\bar n`$. Then

```math
q\eta_q=(1-\bar m)-\eta\left(1+q+\tfrac25\bar mq-\bar\nu\right)+\tfrac25\bar\nu q\eta^2 .
```

As $`q\to0`$, $`\eta\to\frac{r_2-r_1}{\kappa_2-\kappa_1}=\frac1{1-1/(r_1r_2)}`$, and this lies in $`(0.9,1.1)`$. The right side is positive for $`\eta=0.9`$ and negative for $`\eta=1.1`$, for all $`q\in(0,q_0]`$ and all coefficients in their enclosures. So $`0.9\lt \eta\lt 1.1`$ on $`(0,q_0]`$. In particular $`\zeta\gt 0`$ and $`\xi\gt 0`$ there. From $`q_0`$ on the program encloses $`\tau`$ step by step. When $`\tau\gt 1`$ is certified it passes to $`\sigma=\zeta/\xi=1/\tau`$, which satisfies

```math
\sigma_q=-\tfrac25\bar n-(1-\bar m)\sigma^2+(1+\tfrac25\bar m-\bar n)\sigma .
```

As long as $`\sigma`$ stays bounded, $`\xi`$ does not vanish, because $`(\zeta,\xi)\ne(0,0)`$. So $`\xi\gt 0`$ up to $`Q`$. In both charts one step is done as follows. For an upper bound start at the upper end $`u`$ and let $`g`$ be the supremum of the right side over the enclosures of the coefficients. If $`[0,h]g(R)`$ lies inside $`(-\rho,\rho)`$ for $`R=[u-\rho,u+\rho]`$, then the solution of $`z_q=g(z)`$, $`z=u`$ stays in $`R`$ and ends below $`u+h\sup g(R)`$. By the comparison theorem for scalar equations it bounds the ratio. The lower bound is symmetric. $`\square`$

The program finds, rounded outward, $`a(Q)\in[31.704,31.735]`$, $`x(Q)\in[2.180,2.243]`$ and $`\zeta/\xi\in[-0.487,-0.442]`$.

In the next three lemmas $`r\in I_w`$ is in class (M). So $`p\gt 0`$ for all $`q`$, and $`a(q)^2\ge\mathcal S(q)`$ for $`q\ge Q`$, where

```math
\mathcal S(q)=31.7^2+\tfrac29(q^3-Q^3)+\tfrac13(q^2-Q^2).
```

**Lemma 14.** $`x\gt 0`$ for all $`q\ge Q`$.

*Proof.* Claim 5 checks $`\mathcal S(q)\gt \frac{25}4q^2`$ for $`q\ge Q`$, so $`q\lt \frac25a`$. Suppose $`x\le0`$ at some $`q\ge Q`$. By Lemma 5 (ii), $`|x|\le\frac{q^2}{4a}\lt \frac q{10}`$. So $`(1+q)p\le C\le\frac{1.01q^2}{5a}`$ and $`\frac qp\ge\frac{5a(1+q)}{1.01q}\gt 4.95a`$. Hence $`x_q=a+|x|-\frac qp\lt a+0.04a-4.95a\lt -3a`$. So once $`x\le0`$, $`x`$ stays negative and $`x_q\lt -3a\le-95`$. Then $`|x|\ge95(q-q_1)`$, where $`q_1`$ is the first such point, against $`|x|\lt q/10`$ for large $`q`$. $`\square`$

**Lemma 15.** $`p\le1/2`$ for all $`q\ge Q`$.

*Proof.* Let $`q\ge Q`$ be a point with $`p=1/2`$. By (4.2), $`(1+q)p_q=g`$ with $`g=a+\frac75x-3q-\frac32`$. Here $`x=\frac{1+q}2-C`$ and $`0\lt x\le\frac{1+q}2`$ by Lemma 14, so $`C\le\frac{(1+q)^2/4+q^2}{5a}`$ and

```math
ag\ge a^2-(2.3q+0.8)a-(0.35q^2+0.14q+0.07).
```

Let $`\Lambda=2.46q+0.9`$. Claim 5 checks $`\mathcal S(q)\gt \Lambda^2`$ for $`q\ge Q`$, so $`a\gt \Lambda`$. The right side increases in $`a`$ for $`a\ge\Lambda`$, because $`2\Lambda\gt 2.3q+0.8`$. At $`a=\Lambda`$ it is a polynomial in $`q`$ with positive coefficients (claim 5). So $`g\gt 0`$. Hence $`p`$ can pass the value $`1/2`$ only upwards. If $`p\gt 1/2`$ at some $`q_2\ge Q`$, then $`p\gt 1/2`$ for all $`q\ge q_2`$. Then $`a_q=\frac{2q}{5p}\lt \frac45q`$ and $`a`$ grows at most quadratically. This contradicts $`(\log a)/q\to2/5`$ from Lemma 7. $`\square`$

**Lemma 16.** At fixed $`q`$ the set $`\{a\gt 0,x\gt 0,p\le1/2\}`$ is convex. On it, for $`q\ge Q`$, $`n\ge\frac{4q}{1+q}\ge\frac{68}{19}\gt \frac{10}3`$ and $`m\gt 0`$.

*Proof.* $`(1+q)p=x+\frac{x^2}{5a}+\frac{q^2}{5a}`$ is a convex function of $`(a,x)`$ for $`a\gt 0`$. The bound on $`n`$ is (4.3) with $`x\gt 0`$, $`p\le1/2`$. $`\square`$

**Lemma 17.** At most one $`r\in I_w`$ is in class (M).

*Proof.* Let $`r_1\lt r_2`$ in $`I_w`$ both be in class (M), and let $`\zeta,\xi`$ be as in Proposition 13. By Lemmas 14 to 16 the segment between the two states lies in the convex set of Lemma 16 for all $`q\ge Q`$. So (6.1) holds with $`\bar n\ge\frac{68}{19}`$ and $`\bar m\gt 0`$. Put $`\mathcal D=\xi+\zeta`$. At $`q=Q`$ we have $`\zeta\lt 0`$ and $`\mathcal D=\xi(1+\zeta/\xi)\gt 0`$. By (6.1)

```math
\zeta_q=\tfrac25(\bar m\zeta-\bar n\xi),\qquad \mathcal D_q=\left(\tfrac35\bar n-1\right)\mathcal D+\zeta\left(2-\tfrac35(\bar m+\bar n)\right).\tag{6.2}
```

As long as $`\zeta\lt 0`$ and $`\mathcal D\gt 0`$ we have $`\xi=\mathcal D-\zeta\gt 0`$, so $`\zeta_q\lt 0`$. Also $`\bar m+\bar n\gt \frac{10}3`$ makes the last term in (6.2) positive, so $`\mathcal D_q\ge(\frac35\cdot\frac{68}{19}-1)\mathcal D\ge1.1\mathcal D`$. So both signs persist for all $`q\ge Q`$, and $`\xi\gt \mathcal D\ge\mathcal D(Q)e^{1.1(q-Q)}`$. But $`0\lt x_i\le(1+q)p\le\frac{1+q}2`$ for both orbits, so $`\xi\lt \frac{1+q}2`$. This is a contradiction for large $`q`$. $`\square`$

The idea of excluding two bounded solutions by a function of their difference that must grow is known in general form (arXiv 0911.4643, Theorem 2). The estimates for this system are new.

## 7. Proof of the theorem

*At most one.* By Proposition 12 and Lemma 8, class (M) can occur only for $`r\in(\hat r_1,\hat r_2)\subset I_w`$. By Lemma 17 it occurs there at most once.

*Openness.* Let $`r_0\in(1,63.99)`$. The hypotheses of Lemma 10 are verified on every interval of the list and on $`I_w`$, so the continuity statement of Section 5 applies near $`r_0`$ (use it on each side if $`r_0`$ is a common end point). Let $`r_0`$ be in class (Z), with the zero at $`q_*`$. As $`q\uparrow q_*`$ we have $`p\to0`$ while $`a`$, $`x`$ and $`q`$ stay bounded and $`q_*\gt 0`$. So the hypotheses of Lemma 9 with $`\Delta=1`$ hold with strict inequalities at some $`q\lt q_*`$. By continuity they hold for nearby $`r`$. So (Z) is open. Let $`r_0`$ be in class (G). By Lemma 6 there is $`q\gt 22`$ with $`x\gt a/2`$, and $`p\gt 0`$ on $`(0,q]`$. By continuity the same holds for nearby $`r`$, and Lemma 6 applies to them. So (G) is open.

*At least one.* $`\hat r_1`$ is in (Z) and $`\hat r_2`$ is in (G). The interval $`[\hat r_1,\hat r_2]`$ is connected, and (Z) and (G) are disjoint and relatively open in it. So they do not cover it. This gives a point of class (M). By Lemma 7 it is a marginal parameter, and by the first part it is the only one. Call it $`\kappa_*`$, with $`r_*`$.

*Order.* $`(1,r_*)`$ is connected and is covered by the disjoint open sets (Z) and (G). It contains $`\hat r_1\in`$ (Z). So all of it is in (Z). In the same way $`(r_*,63.99)`$ is in (G), and Lemma 8 covers the rest.

*Value.* Claim 6 certifies, by the method of Proposition 12, that $`\kappa=5.45663667718`$ is in (Z) and $`\kappa=5.45663667720`$ is in (G). By the order, $`\kappa_*`$ lies strictly between them. The physical statements follow from Lemma 3 and Lemma 7. $`\square`$

## 8. Scope

The result is for the constants of the problem: offset $`1/5`$, inertia $`4/25`$, unit friction coefficient, viscous law, the given launch, and the limit of large spin at fixed shifted time. Nothing is claimed for other constants, for finite spin with explicit error bounds, for shifted times that grow with the spin, or for the motion after loss of contact. The sharp law $`U\sim(2/125)s^2`$ above the threshold is proved in the note attached to the problem and is not used here.
