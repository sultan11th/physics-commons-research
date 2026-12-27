# The critical limit of the finite-branch conversion problem

## 0. Result

Notation of the problem: $`P(x)=x(x+2)`$, $`W(x)=(1+x)^2`$, $`\epsilon=cN^{-9/2}`$ with $`c\gt 0`$ fixed, $`\delta=\epsilon^{1/3}`$, $`L=N\delta=c^{1/3}N^{-1/2}`$. Put

```math
D(x)=\frac{x^4(11x^3+77x^2+217x+175)}{210},\quad C=(6\sqrt3)^{1/3},\quad K=\frac{2\cdot 8^3C}{9(2D(8))^{2/3}},\quad k_0=\frac{729}{1024}K .
```

$`K=0.0401402544\ldots`$ is the coefficient found by the proposers for $`N^{9/2}\epsilon\to0`$.

**Half-cell numbers.** Section 2 defines an increasing sequence $`a(0)=\sqrt2\lt a(1)\lt a(2)\lt \dots`$ by an explicit recursion. The first values are 1.414213562, 2.506433086, 3.460182305, 4.333299732, 5.151293417, 5.928077750. Let $`\hat a`$ be the least concave majorant of $`m\mapsto a(m)`$ on $`[0,\infty)`$ and

```math
\psi(r_1,r_2)=\min(r_1,r_2)\Big[\sqrt2+\hat a\Big(\frac{\max(r_1,r_2)}{\min(r_1,r_2)}-1\Big)\Big],\qquad \psi=0\text{ if }\min(r_1,r_2)=0 .
```

For $`s\in[\sqrt2,3]`$ put $`x=s^2-1\in[1,8]`$ and $`G(s)=\dfrac{D(x)/(1+x)^3}{D(8)/729}`$, so $`G(3)=1`$.

**Theorem 1.** For every $`c\gt 0`$ the limit $`\Phi(c)`$ exists and $`\Phi(c)=\rho(c)K`$, where $`\rho(c)`$ is the largest $`\rho`$ for which there are $`s\in[\sqrt2,3]`$ and $`n_1,n_2\in(0,1]`$ with

```math
\rho^{3/2}\big(n_1^{-3/2}+G(s)\,n_2^{-3/2}\big)\le 2,\qquad 2\,(3k_0\rho)^{1/4}c^{-1/6}(3-s)\le\psi(1-n_1,1-n_2). \tag{1}
```

**Theorem 2.** Let $`c_*=(3k_0)^{3/2}\big(\tfrac{\sqrt2}{3}G'(3)\big)^{-6}`$. Then $`0.00573307\lt c_*\lt 0.00573308`$, $`\Phi(c)=K`$ for $`0\lt c\le c_*`$ and $`\Phi(c)\gt K`$ for $`c\gt c_*`$. The function $`\Phi`$ is nondecreasing and

```math
\lim_{c\to\infty}\Phi(c)=\Big(\frac{2}{1+G(\sqrt2)}\Big)^{2/3}K,\qquad 1.586495\lt \Big(\frac{2}{1+G(\sqrt2)}\Big)^{2/3}\lt 1.586496 .
```

**Values.** $`\Phi(c)/K`$ lies in $`[1.0019,1.0022]`$, $`[1.0488,1.0491]`$, $`[1.1602,1.1605]`$, $`[1.3075,1.3078]`$, $`[1.4435,1.4438]`$ for $`c=0.01,\,0.1,\,1,\,10,\,100`$.

Meaning of the variables: $`n_1`$ is the fraction of the first list spent on a narrow plateau just above 8, $`n_2`$ is the fraction of the second list spent on a narrow plateau at $`x`$, and the rest of both lists carries the compensation from 8 down to $`x`$. The function $`\psi`$ is the exact price of that transport.

Known before (proposers' note, commit a161477 of github.com/DelicateNorman/beta-bin-resolution): the identities of Section 1, the plateau estimate of Section 4, the value $`K`$ when $`N^{9/2}\epsilon\to0`$, $`\liminf\ge K`$ for fixed $`c`$ and $`\liminf\ge1.3K`$ for large $`c`$. They are proved again here where they are used. New: the transport cost, the matching upper bound, existence and value of $`\Phi`$, the threshold and the limit at infinity.

$`C_1,C_2,\dots`$ and $`O(\cdot)`$ denote bounds that depend only on $`c`$ unless other parameters are named.

## 1. Signed variables and identities

For two fits $`(A_0,B_0)`$ (list 1) and $`(\tilde A_0,\tilde B_0)`$ (list 2) put $`A=A_0-\tilde A_0`$, $`B=B_0-\tilde B_0`$, $`H=A+PB`$, $`F=(E-\tilde E)/W`$, and

```math
S(x)=B((x,12]),\quad J(x)=\int_x^{12}S,\quad T=(1+x)S-3J .
```

A positive atom of $`H`$ is an endpoint of list 1, a negative one is an endpoint of list 2. An endpoint that belongs only to list 1 has $`A,B\ge0`$ there, hence $`H\ge PB\ge3B\ge0`$, because $`P\ge3`$ on $`[1,12]`$.

**Lemma 1.** (a) $`F(x)=\int_{z\gt x}(z-x)^2\,dR(z)`$ with $`R=H-6T\,dx`$. So $`F\in C^1`$, off the endpoints $`F'''=12T`$ and $`F''''=48S`$, and $`F''`$ jumps by $`-2H(\{x\})`$ at $`x`$. (b) $`((1+x)^3J)'=-(1+x)^2T`$. (c) $`Y-\tilde Y=2[9^3J(9)-8^3J(8)]+\int Q\,dR`$ with $`Q`$ Lipschitz, $`Q(0)=0`$ and $`|\int Q\,dR|\le\frac12\|Q'\|_\infty\int_0^{12}|F''|`$. (d) With $`d_A(z)=\int_0^zW(x)(z-x)^2dx`$ and $`d_B(z)=\int_0^zW(x)(z-x)^2[P(x)+(z-x)^2]dx`$ one has $`d_B+Pd_A=D`$ and $`\int d_A\,d|A|+\int d_B\,d|B|\le2`$.

*Proof.* (a) For a unit $`B`$ atom at $`z`$ and $`x\lt z`$ the claim is the polynomial identity $`(z-x)^2[P(x)+(z-x)^2]=(z-x)^2P(z)-6\int_x^z(t-x)^2[z+1-4(z-t)]dt`$, and $`T(t)=\int_{z\gt t}[z+1-4(z-t)]dB(z)`$. For $`A`$ atoms it is the definition. Differentiation gives the rest, with $`T'=4S`$ off the endpoints. (b) is a direct computation from $`J'=-S`$. (c) Write $`A=R+6T\,dx-PB`$ in $`V-\tilde V`$. A unit $`B`$ atom at $`z=y+t`$ contributes $`y^2W(t)[P(t)+y^2-P(y+t)]+6y^2\int_0^t(1+\tau)^2[y+t+1-4(t-\tau)]d\tau=-2y^3+6y^2t`$ to the density at $`y`$, which is the contribution of the atom to $`-2y^3S(y)+6y^2J(y)=(2y^3J)'`$. Integrate over $`[8,9]`$. The part of $`R`$ is $`\int Q\,dR`$ with $`Q(z)=\int_8^9 1_{y\le z}\,y^2W(z-y)\,dy`$, and $`2R((x,12])=F''(x)`$ a.e. Integrate by parts. (d) is a polynomial identity, and the bound holds because both yields are 1. $`\square`$

The polynomial identities are checked exactly by claim 1 of the program.

By (d) and positivity of $`d_A,d_B`$ on $`[1,12]`$ the variations of $`A`$, $`B`$, $`H`$ are bounded by a constant, so $`S,J,T,F''`$ are bounded.

**Lemma 2.** If $`\|E-\tilde E\|_\infty\le\epsilon`$ then $`\int_0^{12}|F''|\le C_1N\sqrt\epsilon=o(L)`$, $`\int|T|^{1/3}\le C_1L`$, $`\int|T|\le C_1L`$, $`\|J\|_\infty+\int|S|\le C_1L`$, and $`|J|+|S|+|T|\le C_1\epsilon`$ on $`[0,1)`$.

*Proof.* The endpoints cut $`[0,12]`$ into at most $`2N+1`$ intervals. On one of length $`h`$ the function $`F`$ is a polynomial of degree at most 4 with $`|F|\le\epsilon`$, so $`|F^{(j)}|\le C\epsilon h^{-j}`$ there. Hence $`\int|F''|\le\sum C\min(h,\epsilon/h)\le CN\sqrt\epsilon`$ and $`\int|T|^{1/3}\le CN\epsilon^{1/3}`$. As $`T`$ is bounded, $`\int|T|\le CL`$. Lemma 1(b), integrated from 12, gives $`\|J\|_\infty\le CL`$, and $`S=(T+3J)/(1+x)`$ gives the rest. The interval $`[0,1)`$ is free of endpoints and has length 1, so $`S,T=O(\epsilon)`$ and then $`J=O(\epsilon)`$. Finally $`N\sqrt\epsilon=c^{1/2}N^{-5/4}`$. $`\square`$

Put $`k=(1+x)^3J/L`$. By Lemma 1(c) and Lemma 2, with $`\alpha_8=(8/9)^3`$ and $`\alpha_9=(9/10)^3`$,

```math
\frac{Y-\tilde Y}{L}=2[\alpha_9k(9)-\alpha_8k(8)]+o(1). \tag{2}
```

## 2. Half-cells and the longest cell

A **cell function** of type $`(m_1,m_2)`$ on an interval is a $`C^1`$ function $`f`$ with $`|f|\le1`$, $`f''''=48`$ off finitely many knots, $`f'''`$ continuous, and $`f''`$ jumping down at no more than $`m_1`$ knots and up at no more than $`m_2`$ knots.

**Construction.** Let $`f_\infty`$ on $`[0,\infty)`$ satisfy $`f'''=48u`$ off its knots. It starts as $`2u^4-4u^2+1`$, with maximum $`1`$ at $`w_0=0`$ and minimum $`-1`$ at $`v_0=1`$, where $`f''=\kappa_0=16`$. Suppose a minimum $`f(v)=-1`$, $`f'(v)=0`$, $`f''(v)=\kappa\ge0`$ with $`v\ge1`$ is reached. Let $`q`$ be the quartic with these data and $`q'''=48u`$. It is increasing and convex for $`u\gt v`$. Let $`a\gt v`$ be the point with $`q(a)=1`$. For $`w\gt v`$ let $`d(w)\gt 0`$ solve

```math
4wd^3+2d^4=2,\qquad \gamma(w)=24wd+8d^2, \tag{3}
```

and let $`r_w(w+y)=1-\frac{\gamma}2y^2+8wy^3+2y^4`$. Then $`r_w'''=48u`$, $`r_w(w)=1`$, $`r_w'(w)=0`$, and $`r_w`$ decreases on $`[w,w+d]`$ to $`-1`$ with $`r_w'(w+d)=0`$.

**Lemma 3.** There are $`w\gt a`$ and $`t\in(v,w)`$ such that $`r_w-q`$ has a double zero at $`t`$. The function equal to $`q`$ on $`[v,t]`$ and to $`r_w`$ on $`[t,w+d]`$ is $`C^1`$, increases on $`[v,w]`$ from $`-1`$ to $`1`$, decreases on $`[w,w+d]`$ to $`-1`$, has $`f'''=48u`$ off $`t`$, and $`f''`$ jumps down at $`t`$.

*Proof.* $`r_w''(x)=-\gamma-24(w^2-x^2)\lt 0`$ for $`0\le x\lt w`$, so $`r_w`$ is concave and increasing on $`[0,w]`$. Let $`\Delta(w)=\max_{[v,w]}(r_w-q)`$, continuous in $`w`$. For $`w=a`$ we have $`r_a(a)=1=q(a)`$ and $`r_a'(a)=0\lt q'(a)`$, so $`\Delta(a)\gt 0`$. For large $`w`$ and $`x\in(a,w]`$ we have $`q(x)\gt 1\ge r_w(x)`$. For $`x\in[v,a]`$, with $`y=w-a`$, $`r_w(x)\le r_w(a)\le1-8wy^3+2y^4\le1-6wy^3\lt -1\le q(x)`$. So $`\Delta(w)\lt 0`$ for large $`w`$. Take $`w\gt a`$ with $`\Delta(w)=0`$, attained at $`t`$. Since $`r_w(w)=1\lt q(w)`$, $`t\ne w`$. If $`t=v`$ then $`r_w'(v)\gt 0=q'(v)`$ would give $`\Delta(w)\gt 0`$. So $`t`$ is interior and $`r_w'(t)=q'(t)`$. The jump of $`f''`$ at $`t`$ is $`r_w''(t)-q''(t)\lt 0`$. $`\square`$

The next minimum is $`v'=w+d`$ with $`\kappa'=r_w''(v')=24wd+16d^2\gt 0`$. Repeating gives knots $`t_1\lt t_2\lt \dots`$, maxima $`w_i`$ and minima $`v_i`$. Let $`f_m`$ be the function with the knots $`t_1,\dots,t_m`$ only, continued after $`v_m`$ by its quartic. Let $`a(m)\gt v_m`$ be the first point where $`f_m=1`$. So $`f_m`$ on $`[0,a(m)]`$ has $`|f_m|\le1`$ and takes the values $`1,-1,1,\dots,-1,1`$ at the $`2m+3`$ points $`w_0,v_0,w_1,\dots,v_m,a(m)`$. In particular $`a(0)=\sqrt2`$.

For $`m_1,m_2\ge0`$ let $`f^*`$ on $`[-a(m_2),a(m_1)]`$ be $`f_{m_1}(u)`$ for $`u\ge0`$ and $`f_{m_2}(-u)`$ for $`u\le0`$. Then $`f^{*\prime\prime\prime}=48u`$ off the knots on both sides, and reflection turns down-jumps into up-jumps. So $`f^*`$ is a cell function of type $`(m_1,m_2)`$. It alternates between $`+1`$ and $`-1`$ at $`5+2(m_1+m_2)`$ points, starting and ending with $`+1`$ at the ends.

**Lemma 4.** A cell function of type $`(m_1,m_2)`$ lives on an interval of length at most $`h(m_1,m_2):=a(m_1)+a(m_2)`$, and $`f^*`$ attains this.

*Proof.* Put $`m=m_1+m_2`$, $`h=h(m_1,m_2)`$. Let $`g`$ be a cell function of this type on an interval of length $`\ell\gt h`$. After a translation, $`\bar g(u)=(h/\ell)^4g(\ell u/h)`$ is defined on the interval of $`f^*`$, has fourth derivative 48, the same signs of jumps, and $`|\bar g|\le(h/\ell)^4\lt 1`$. So $`\Gamma=f^*-\bar g`$ has strictly alternating signs at $`5+2m`$ points, that is at least $`4+2m`$ sign changes. By Rolle's argument $`\Gamma'`$ has at least $`3+2m`$ and $`\Gamma''`$ at least $`2+2m`$ sign changes. Now $`\Gamma'''`$ is a constant $`c_0`$ off the knots. Suppose $`c_0\ge0`$. Then $`\Gamma''`$ is nondecreasing between knots and can change from positive to negative only at a down-jump. Down-jumps of $`\Gamma''`$ are down-jumps of $`f^{*\prime\prime}`$ (at most $`m_1`$) or up-jumps of $`\bar g''`$ (at most $`m_2`$), at most $`m`$ together. So $`\Gamma''`$ has at most $`m`$ changes from positive to negative, hence at most $`2m+1`$ sign changes. This is a contradiction. If $`c_0\le0`$, use changes from negative to positive and up-jumps, again at most $`m_2+m_1=m`$. $`\square`$

In particular $`a(m)`$ does not depend on choices in Lemma 3.

**Lemma 5.** (a) A quartic with $`f'''=48u`$ and $`|f|\le1`$ on an interval of length $`d`$ with midpoint $`z\gt 0`$ satisfies $`zd^3\le4`$. (b) $`a(m)\lt (m+1)\sqrt2`$ for $`m\ge1`$. (c) $`a(m)\to\infty`$ and $`a(m)/m\to0`$. (d) For $`m\gt M`$, $`a(m)\le a(M)+(m-M)(4/v_M)^{1/3}`$.

*Proof.* (a) Around the midpoint $`f=2y^4+8zy^3+`$ quadratic. The functional $`\Lambda`$ with total weight 1 that alternates on the four extremal nodes $`\pm d/2,\pm d/4`$ of the Chebyshev polynomial $`T_3`$ kills quadratics. It is odd, so it kills $`y^4`$. Its value on $`y^3`$ is $`d^3/32`$. Hence $`8zd^3/32\le1`$. (b) Every knot is $`\gt v_0=1`$, and $`t_1\lt a(0)=\sqrt2`$ because $`q(t_1)=r_w(t_1)\lt 1`$. The pieces after $`t_1`$ start beyond 1, so $`z\gt 1+d/2`$ and $`(1+d/2)d^3\lt 4`$, which forces $`d\lt \sqrt2`$. Add $`t_1`$ and the $`m`$ later pieces. (c) If $`a(m)`$ were bounded by $`a_\infty`$, (3) would give a positive lower bound for all drops $`d(w_i)`$ with $`w_i\le a_\infty`$, a contradiction. So $`a(m)\to\infty`$, the knots tend to infinity since the last piece has length at most $`4^{1/3}`$, and the piece lengths tend to 0 by (a). (d) $`t_{M+1}\lt a(M)`$ and the $`m-M`$ pieces after $`t_{M+1}\gt v_M`$ have length at most $`(4/v_M)^{1/3}`$. $`\square`$

**Lemma 6.** $`\psi`$ is finite, continuous, nondecreasing in each variable, symmetric, homogeneous of degree 1 and concave on $`[0,\infty)^2`$. Hence $`\psi(r+r')\ge\psi(r)+\psi(r')`$. Moreover $`\psi(1+m_1,1+m_2)\ge a(m_1)+a(m_2)`$.

*Proof.* $`\hat a`$ is finite by (d). For $`r_1,r_2\gt 0`$ let $`\Psi=\sup_{0\lt q\le\min(r_1,r_2)}q[\hat a(r_1/q-1)+\hat a(r_2/q-1)]`$. The function $`q\hat a(r/q-1)`$ is the perspective of a concave function and jointly concave in $`(r,q)`$, so $`\Psi`$ is concave, and it is homogeneous and nondecreasing. The derivative of $`q\hat a(r/q-1)`$ in $`q`$ is $`\hat a(\mu)-(1+\mu)\hat a'(\mu)`$ with $`\mu=r/q-1`$. This is nondecreasing in $`\mu`$ by concavity, and at $`\mu=0`$ it is at least $`\sqrt2-\sup_{m\ge1}(a(m)-\sqrt2)/m`$. The supremum is attained or is approached as $`m\to\infty`$, where the quotient tends to 0, so by (b) it is below $`\sqrt2`$. So the bracket increases in $`q`$, the supremum is at $`q=\min(r_1,r_2)`$, and $`\Psi=\psi`$. The choice $`q=1`$ at $`r_i=1+m_i`$ gives the last claim. Continuity at the boundary follows from $`\hat a(\mu)/\mu\to0`$. A concave function that is homogeneous of degree 1 is superadditive. $`\square`$

**Lemma 7.** The mean of $`f^*`$ over each of its monotone pieces lies in $`[-0.6,1/15]`$.

*Proof.* *Falls.* On $`[w,w+d]`$ the function has values $`1,-1`$ and zero slopes at the ends and fourth derivative 48, so it is the cubic with these data plus $`2(x-w)^2(w+d-x)^2`$. Its mean is $`d^4/15`$, and $`d\le1`$ by (3). *Last rise.* From $`v_m`$ to $`a(m)`$, with length $`d`$, put $`X=\kappa d^2`$, $`Y=8vd^3`$, $`Z=2d^4`$. Then $`X/2+Y+Z=2`$ and the mean is $`-1+X/6+Y/4+Z/5\in[-0.6,-1/3]`$. *Rises with a knot.* Let $`d=w-v`$, $`t=v+\theta d`$, $`J_t`$ the size of the jump. From $`f'(w)=0`$ and $`f''(w)=-\gamma`$,

```math
J_t(1-\theta)=\kappa+24vd+8d^2,\qquad J_t=\kappa+48vd+24d^2+\gamma . \tag{4}
```

With $`X,Y,Z`$ as before, $`f(w)=1`$ and the integral of $`f`$ give

```math
\tfrac\theta2X+\tfrac{3\theta-1}2Y+(2\theta-1)Z=2,\qquad \text{mean}=-1+\tfrac X6+\tfrac Y4+\tfrac Z5-\tfrac{(1-\theta)^2}6(X+3Y+4Z).
```

We claim $`\gamma\ge\kappa`$. Let $`d_0`$ and $`w_0`$ belong to the preceding fall, so $`v=w_0+d_0`$, and let $`d'=d(w)`$. By (3), $`w=\phi(d')`$ with $`\phi(d)=(1-d^4)/(2d^3)`$ decreasing, $`\kappa=24w_0d_0+16d_0^2=12/d_0^2+4d_0^2`$ and $`\gamma=12/d'^2-4d'^2`$. Put $`\eta=d_0^4\le1`$ and $`d_1=d_0(1+2\eta/3)^{-1/2}`$. Then

```math
2d_0^3\phi(d_1)=(1+\tfrac{2\eta}3)^{3/2}-\eta(1+\tfrac{2\eta}3)^{-1/2}\le1+\eta+\tfrac{\eta^2}6-\eta+\tfrac{\eta^2}3\le1+\eta=2d_0^3(\phi(d_0)+d_0).
```

So $`\phi(d_1)\le w_0+d_0=v\lt w=\phi(d')`$, that is $`d'\le d_1`$ and $`1/d'^2\ge1/d_0^2+2d_0^2/3`$. Hence $`\gamma-\kappa\ge8d_0^2-4d_0^2-4d'^2\ge0`$.
By (4), $`1-\theta\le(\kappa+24vd+8d^2)/(2\kappa+48vd+24d^2)\le1/2`$. So $`\theta\ge1/2`$ and the three coefficients in the constraint are nonnegative. With $`\varphi=1-\theta\le1/2`$ the coefficient of $`X,Y,Z`$ in (mean $`+1`$) minus $`\frac15`$ of that in the constraint is $`\theta(\frac{2-\theta}6-\frac1{10})`$, $`-0.15+0.7\theta-0.5\theta^2`$, $`\varphi(0.4-\frac23\varphi)`$, all nonnegative. So the mean is at least $`-1+\frac25`$. The coefficient in (mean $`+1`$) minus $`\frac12`$ of that in the constraint is $`\frac\theta{12}(1-2\theta)\le0`$, $`-\frac12(\frac12-\varphi)(1-\varphi)\le0`$, and $`-0.3+\varphi-\frac23\varphi^2\le\frac1{30}`$. So the mean is at most $`Z/30`$. The constraint gives $`Y\le8`$, that is $`vd^3\le1`$, so $`d\le1`$ and $`Z\le2`$. $`\square`$

## 3. Limit objects for the upper bound

Take a sequence $`N\to\infty`$ and admissible pairs with $`\|E-\tilde E\|_\infty\le\epsilon`$. Define on $`[1,12]`$ the measures

* $`\mu_N^\pm`$: $`1/N`$ times the counting measure of the endpoints of list 1 ($`+`$) and of list 2 ($`-`$),
* $`\lambda_N=\frac12(d_A|A|+d_B|B|)`$, of mass at most 1,
* $`\mathcal P_N=(1+x)^2T^+L^{-1}dx`$ and $`\mathcal Q_N=(1+x)^2T^-L^{-1}dx`$, of bounded mass by Lemma 2.

By Lemma 1(b), $`k(x)-k(y)=\mathcal P_N((x,y))-\mathcal Q_N((x,y))`$ for $`x\lt y`$, and $`k(12)=0`$, $`k(1)=O(\epsilon/L)`$. Pass to a subsequence along which all measures converge weakly-* to $`\mu^\pm`$ (mass at most 1), $`\lambda`$ (mass at most 1), $`\mathcal P,\mathcal Q`$, the functions $`k`$ converge almost everywhere to a function $`\bar k`$ of bounded variation, and $`k(8),k(9)`$ and the four masses $`\mathcal P_N,\mathcal Q_N`$ of $`(8,12),(1,8),(9,12),(1,9)`$ converge.

**Lemma 8.** For every $`x\in[1,12]`$ there are $`s^\pm\ge0`$ with

```math
D(x)(s^++s^-)\le\lambda(\{x\}),\quad \mathcal P(\{x\})\le C(1+x)^2\mu^+(\{x\})(s^+)^{2/3},\quad \mathcal Q(\{x\})\le C(1+x)^2\mu^-(\{x\})(s^-)^{2/3},
```

and $`\mathcal P,\mathcal Q`$ are carried by the countable set of atoms of $`\lambda`$.

*Proof.* Let $`U`$ be an open interval of length at most $`\rho`$ (relative to $`[0,13]`$) containing $`x`$. Call a point good if it is not an endpoint and $`|F''|\le\epsilon^{1/12}`$. By Lemma 2 the other points have measure $`O(N\epsilon^{5/12})=o(L)`$ and, $`T`$ being bounded, they contribute $`o(1)`$ to $`\mathcal P_N`$. Let $`s_U^\pm`$ be the suprema of $`S^\pm`$ over good points of $`U`$.

*Yield.* By Lemma 2 there are good points near both ends of $`U`$ (or beyond 12, or below 1) where $`S=o(1)`$. At a good point $`A((y,12])=-P(y)S(y)+o(1)`$, because the tail of $`H`$ is $`\frac12F''(y)+6\int_y^{12}T=o(1)`$ and the tail of $`PB`$ is $`P(y)S(y)+\int_y^{12}P'S=P(y)S(y)+o(1)`$. The tail $`S`$ starts and ends at $`o(1)`$ and comes arbitrarily close to $`s_U^+`$ and $`-s_U^-`$. So $`B`$ has variation at least $`2(s_U^++s_U^-)-o(1)`$ on $`U`$, and $`A`$ at least $`2P(x)(s_U^++s_U^-)-O(\rho)-o(1)`$. With Lemma 1(d), $`\lambda_N(U)\ge(D(x)-O(\rho))(s_U^++s_U^-)-O(\rho)(s_U^++s_U^-)-o(1)`$.

*Cubic bound.* Suppose $`T\ge m_0\gt 0`$ on an open block of length $`h`$ containing $`n`$ positive atoms of $`H`$, and $`|F|\le e`$. Then $`h\le C(n+2)(e/m_0)^{1/3}`$. Indeed, let $`a=(1-1/\sqrt3)/2`$ and $`\mathcal D g=g(a)-g(1-a)+(g(1)-g(0))/\sqrt3`$. This functional kills quadratics, is a positive multiple of the third divided difference on $`0,a,1-a,1`$, and equals $`1/(6\sqrt3)`$ on $`x^3`$. Cut the block at the positive atoms. On a part of length $`l`$ rescaled to $`[0,1]`$, $`F-2m_0l^3x^3`$ has nonnegative third derivative as a measure, since the remaining jumps of $`F''`$ are nonnegative. So $`\mathcal DF\ge m_0l^3/(3\sqrt3)`$. Sum over the $`n+1`$ parts. The end terms telescope, and $`\sum l^3\ge h^3/(n+1)^2`$. This gives $`m_0h^3/(3\sqrt3(n+1)^2)\le2e(n+1+1/\sqrt3)`$.

*Blocks.* Fix $`\eta\in(0,1/4)`$. As $`B`$ has bounded variation, $`U`$ splits into $`O(\eta^{-2})`$ open blocks on which $`S`$ oscillates by at most $`\eta^2`$. Keep the blocks in which $`|S|\gt \eta`$ at some good point. On the good points of the others $`|T|\le C\eta+CL`$, and there $`\int|T|\le C(\eta+L)^{2/3}\int|T|^{1/3}\le C(\eta+L)^{2/3}L`$. In a kept block let $`s_b\gt \eta`$ be the supremum of $`|S|`$ over its good points. $`S`$ has one sign there. If it is positive, then

```math
(1+x)(s_b-\eta^2)(1-O(\rho))-O(L)\le T\le(1+x)(s_b+\eta^2)(1+O(\rho))+O(L)
```

on the block, and $`e\le\epsilon(1+x)^{-2}(1+O(\rho))`$. The cubic bound gives, with $`n_b`$ positive atoms of $`H`$ in the block,

```math
\frac{(1+x)^2}L\int_bT\le C(1+x)^2\,\frac{n_b+2}N\,s_b^{2/3}\,(1+O(\rho+\eta)+o_\eta(1)).
```

Blocks with negative $`S`$ contribute nothing to $`\mathcal P_N`$, and are treated in the same way for $`\mathcal Q_N`$ with the negative atoms of $`H`$. Positive atoms of $`H`$ are endpoints of list 1, and the number of blocks is bounded for fixed $`\eta`$. Summing,

```math
\mathcal P_N(U)\le C(1+x)^2\mu_N^+(U)(s_U^+)^{2/3}(1+O(\rho+\eta)+o_\eta(1))+O(\eta^{2/3})+o_\eta(1). \tag{5}
```

Here $`o_\eta(1)\to0`$ as $`N\to\infty`$ for fixed $`\eta`$ and $`\rho`$, and the other constants do not depend on $`\eta,\rho,N`$.

*Passage to the limit at one point.* Let $`U_\rho`$ be the open interval of length $`\rho`$ centred at $`x`$, for values of $`\rho`$ (all but countably many) for which its ends carry no mass of $`\mu^\pm,\lambda,\mathcal P,\mathcal Q`$. Then the masses of $`U_\rho`$ under the measures with index $`N`$ converge to those of the limits. (The part of $`U_\rho`$ below 1 contributes $`O(\epsilon/L)`$ to $`\mathcal P_N`$ by Lemma 2.) The numbers $`s^\pm_{U_\rho}`$ are bounded, so along a further subsequence, which may depend on $`\rho`$, they converge to numbers $`s^\pm_\rho`$. Let $`N\to\infty`$ in (5) and in the yield bound:

```math
\mathcal P(U_\rho)\le C(1+x)^2\mu^+(U_\rho)(s_\rho^+)^{2/3}(1+O(\rho+\eta))+O(\eta^{2/3}),\qquad(D(x)-O(\rho))(s_\rho^++s_\rho^-)\le\lambda(U_\rho).
```

Neither $`\mathcal P(U_\rho)`$ nor $`s_\rho^\pm`$ depends on $`\eta`$, so let $`\eta\to0`$ and drop the $`\eta`$ terms. Now let $`\rho\to0`$ along a sequence for which $`s_\rho^\pm\to s^\pm`$. The masses of $`U_\rho`$ decrease to those of $`\{x\}`$. This gives the three inequalities, for $`\mathcal Q`$ in the same way.

*The bound on intervals.* For every closed interval $`O`$ and open interval $`U\supset O`$,

```math
\limsup_N\mathcal P_N(O)\le C_2\,\mu^+(\bar U)\lambda(\bar U)^{2/3},\quad\text{and the same for }\mathcal Q_N,\mu^-. \tag{6}
```

To see this fix an absolute length $`\rho_0`$ so small that for intervals of length at most $`\rho_0`$ the factor $`1+O(\rho)`$ in (5) is at most 2 and $`D(x)-O(\rho)\ge\frac12D(1)\gt 1`$ in the yield bound. Cover $`O`$ by finitely many open intervals $`U_1,\dots,U_r\subset U`$ of length at most $`\rho_0`$, no point lying in more than two of the closures $`\bar U_i`$. The yield bound gives $`s^+_{U_i}\le\lambda_N(U_i)+o(1)`$. Insert this in (5), let $`N\to\infty`$ and then $`\eta\to0`$. As $`\limsup_N\mu_N^+(U_i)\le\mu^+(\bar U_i)`$ and $`\limsup_N\lambda_N(U_i)\le\lambda(\bar U)`$, we get

```math
\limsup_N\mathcal P_N(O)\le\sum_i2C\cdot13^2\,\mu^+(\bar U_i)\,\lambda(\bar U)^{2/3}\le4C\cdot13^2\,\mu^+(\bar U)\lambda(\bar U)^{2/3}.
```

*No mass off the atoms of $`\lambda`$.* Let $`\delta_0\gt 0`$ and let $`Z=Z(\delta_0)`$ be the set of atoms of $`\lambda`$ of mass at least $`\delta_0`$. It has at most $`1/\delta_0`$ points. Let $`A_0\subset[1,12]`$ be compact and disjoint from $`Z`$.

(i) There is $`r_0=r_0(A_0,\delta_0)\gt 0`$ such that every interval $`I`$ of length at most $`3r_0`$ that meets $`A_0`$ has $`\lambda(\bar I)\le2\delta_0`$. Otherwise there are intervals $`I_n`$ with lengths tending to 0, meeting $`A_0`$, with $`\lambda(\bar I_n)\gt 2\delta_0`$. A subsequence converges to a point $`y\in A_0`$, every neighbourhood of $`y`$ has $`\lambda`$ mass above $`2\delta_0`$, and so $`\lambda(\{y\})\ge2\delta_0`$, against $`y\notin Z`$.

(ii) Divide the line into closed cells of length $`r_0`$ and keep the cells $`O_i`$ that meet $`A_0`$. Let $`O_i\subset V_i\subset\bar V_i\subset U_i`$, where $`V_i,U_i`$ are the open intervals obtained by adding $`r_0/8`$ and $`r_0/4`$ at both ends. Each $`U_i`$ meets $`A_0`$ and has length $`\frac32r_0`$, so $`\lambda(\bar U_i)\le2\delta_0`$, and no point lies in more than two of the $`\bar U_i`$. Weak-* convergence on the open set $`V_i`$ and (6) give

```math
\mathcal P(A_0)\le\sum_i\mathcal P(V_i)\le\sum_i\limsup_N\mathcal P_N(\bar V_i)\le C_2(2\delta_0)^{2/3}\sum_i\mu^+(\bar U_i)\le2C_2(2\delta_0)^{2/3}.
```

By inner regularity $`\mathcal P([1,12]\setminus Z(\delta_0))\le2C_2(2\delta_0)^{2/3}`$. The complement of the set of all atoms of $`\lambda`$ is contained in $`[1,12]\setminus Z(\delta_0)`$ for every $`\delta_0`$. Let $`\delta_0\to0`$. The same holds for $`\mathcal Q`$. $`\square`$

**Lemma 9.** Let $`n_1`$ and $`n_2`$ be the masses that $`\mu^+`$ and $`\mu^-`$ give to the set of atoms of $`\lambda`$. Then

```math
\psi(1-n_1,1-n_2)\ \ge\ \Theta(\bar k):=(3c^{-2/3})^{1/4}\int_1^{12}|\bar k|^{1/4}(1+x)^{-1/2}dx .
```

*Proof.* *Covering.* Fix $`\delta_0\gt 0`$ and $`\zeta\gt 0`$. Let $`Z=Z(\delta_0)`$ be as in the proof of Lemma 8, $`Z'`$ its open $`\zeta`$-neighbourhood and $`A_0=[1,12]\setminus Z'`$. Let $`r_0=r_0(A_0,\delta_0)`$ be the length from (i) there, and let $`0\lt r'\lt \min(r_0,\zeta,1)/2`$. Divide $`[1,12]`$ into $`\lceil11/r'\rceil`$ closed cells of equal length, which is at most $`r'`$ and at least $`r'/2`$. Keep those that meet $`A_0`$, and shorten each by $`r'^2/4`$ at both ends. The resulting closed intervals $`O_1,\dots,O_n`$ are pairwise disjoint and disjoint from $`Z`$, because their points have distance at least $`\zeta-r'\gt 0`$ from $`Z`$. They cover $`A_0`$ up to a set of length at most $`(11/r'+1)r'^2/2\le6r'`$. Each has a neighbourhood $`U_j`$ with $`\lambda(\bar U_j)\le2\delta_0`$, by (i).

*Oscillation.* By (6) $`\limsup_N(\mathcal P_N+\mathcal Q_N)(O_j)\le\omega:=2C_2(2\delta_0)^{2/3}`$ for each $`j`$. By Lemma 1(b) $`|k(x)-k(y)|\le\omega+o(1)`$ for $`x,y\in O_j`$, with $`o(1)`$ uniform in $`j`$ because there are finitely many $`j`$. Since $`k\to\bar k`$ almost everywhere, $`|\bar k(x)-\bar k(y)|\le\omega`$ for almost all $`x,y\in O_j`$, and $`|k-\bar k(y)|\le\omega+o(1)`$ on $`O_j`$ for almost every $`y\in O_j`$. Let $`k_j=\operatorname{ess\,inf}_{O_j}|\bar k|-2\omega`$. Consider only $`j`$ with $`k_j\gt 0`$. Then $`|\bar k|\gt 2\omega`$ almost everywhere on $`O_j`$ and $`\bar k`$ oscillates by at most $`\omega`$, so $`\bar k`$ has one sign there. Suppose it is positive. (For $`\bar k\lt 0`$ exchange the lists. $`\psi`$ is symmetric.) Then $`k\ge k_j`$ on all of $`O_j`$ for large $`N`$. Let $`\sigma_j=3k_jc^{-2/3}\min_{O_j}(1+x)^{-2}`$.

*Claim.* Fix $`R\gt 0`$ and $`\theta_0\gt 0`$. For large $`N`$ every half-open interval $`\mathcal I\subset O_j`$ of length $`2R/N`$ satisfies $`\psi(n_1(\mathcal I)+1,n_2(\mathcal I)+1)\ge2R\sigma_j^{1/4}-\theta_0`$, where $`n_i(\mathcal I)`$ is the number of endpoints of list $`i`$ in $`\mathcal I`$.

Suppose the claim fails along a subsequence, with centres $`x_N\to x_0`$. By Lemma 5(c) $`\psi(1+n_1,1+n_2)\to\infty`$ as $`n_1+n_2\to\infty`$, so the numbers $`n_i(\mathcal I)`$ stay bounded. Pass to a subsequence on which they are constant and the scaled positions $`u=N(x-x_N)`$ converge. Let $`f_N(u)=F(x_N+u/N)W(x_N)/\epsilon`$, so $`|f_N|\le1+O(R/N)`$. On a gap between neighbouring limit positions $`f_N`$ is a quartic, bounded on an interval of fixed length. So its derivatives are bounded, and after another subsequence it converges with all derivatives. In original variables, on a compact part of a gap,

```math
F''=O(\epsilon N^2)=O(N^{-5/2}),\qquad T=O(\epsilon N^3)=O(N^{-3/2}),\qquad S=\frac{3J+T}{1+x}=\frac{3kL}{(1+x)^4}+O(N^{-3/2}).
```

Since $`L/(\epsilon N^4)=c^{-2/3}`$, $`f_N''''=48SW(x_N)/(\epsilon N^4)`$ has a limit $`48\sigma`$ with $`\sigma\ge\sigma_j`$ on each gap.

Consider a limit position $`p`$ approached only by endpoints of list 1. Then $`B\ge0`$ and $`H\ge3B\ge0`$ at them. Across this cluster, whose width is $`o(1/N)`$, $`S`$ is monotone between two values $`O(L)`$, so $`J`$ changes by $`o(L/N)=o(N^{-3/2})`$ and $`S-3J/(1+x)`$, being monotone up to $`o(N^{-3/2})`$ and $`O(N^{-3/2})`$ on both sides, is $`O(N^{-3/2})`$ inside. So $`T=O(N^{-3/2})`$ inside and $`\int T=o(N^{-5/2})`$ over the cluster. As $`F''`$ is $`O(N^{-5/2})`$ on both sides, the total $`H`$ mass is $`O(N^{-5/2})`$, and so is the total $`B`$ mass. Therefore $`S`$ changes by $`O(N^{-5/2})`$ and $`T`$ by $`O(N^{-5/2})+\int4|S|=o(N^{-3/2})`$. In the limit $`\sigma`$ and $`f'''`$ are the same on both sides. $`F''`$ is $`O(N^{-5/2})`$ inside, so $`f`$ and $`f'`$ are continuous at $`p`$. The jump of $`f''`$ is nonpositive. In the same way positions approached only by list 2 give a nonnegative jump of $`f''`$ and nothing else.

Let $`\varsigma`$ be the number of limit positions approached by both lists. They cut $`[-R,R]`$ into at most $`\varsigma+1`$ parts. On the $`i`$-th part the limit $`f`$ has constant $`f''''=48\sigma^{(i)}`$, $`\sigma^{(i)}\ge\sigma_j`$, $`|f|\le1`$, and jumps of $`f''`$ only, $`m_{1,i}`$ down and $`m_{2,i}`$ up. After scaling it is a cell function, and Lemma 4 bounds the length of the part by $`\sigma_j^{-1/4}h(m_{1,i},m_{2,i})`$. No matching between parts is used. A position approached by both lists uses at least one endpoint of each, so $`n_1(\mathcal I)+1\ge\sum_i(1+m_{1,i})`$ and $`n_2(\mathcal I)+1\ge\sum_i(1+m_{2,i})`$. (If there are fewer than $`\varsigma+1`$ parts, this only helps.) By Lemma 6

```math
\psi(n_1(\mathcal I)+1,n_2(\mathcal I)+1)\ge\sum_i h(m_{1,i},m_{2,i})\ge2R\sigma_j^{1/4},
```

a contradiction. The claim holds.

*Tiling.* Let $`M_N=\lfloor N|O_j|/2R\rfloor`$ and take $`M_N`$ disjoint half-open intervals $`\mathcal I`$ of length $`2R/N`$ in $`O_j`$. Add the inequalities of the claim. By superadditivity and monotonicity of $`\psi`$ the sum of the left sides is at most $`\psi(N\mu_N^+(O_j)+M_N,N\mu_N^-(O_j)+M_N)`$. Divide by $`N`$, use homogeneity, and let $`N\to\infty`$. As $`\limsup_N\mu_N^\pm(O_j)\le\mu^\pm(O_j)`$, $`M_N/N\to|O_j|/2R`$ and $`\psi`$ is continuous,

```math
\psi\Big(\mu^+(O_j)+\frac{|O_j|}{2R},\ \mu^-(O_j)+\frac{|O_j|}{2R}\Big)\ \ge\ |O_j|\sigma_j^{1/4}-\frac{\theta_0|O_j|}{2R}.
```

Let $`R\to\infty`$. So $`\psi(\mu^+(O_j),\mu^-(O_j))\ge|O_j|\sigma_j^{1/4}`$.

*Summation.* The $`O_j`$ are disjoint and disjoint from $`Z`$, so $`\sum_j\mu^\pm(O_j)\le1-\mu^\pm(Z)`$. Superadditivity gives

```math
\psi(1-\mu^+(Z),1-\mu^-(Z))\ge\sum_{j:\,k_j\gt 0}|O_j|\sigma_j^{1/4}.
```

For almost every $`x\in O_j`$ we have $`k_j\ge|\bar k(x)|-3\omega`$, and $`(1+x)^{-1/2}`$ varies on $`O_j`$ by a factor $`1+O(r')`$. If $`k_j\le0`$ then $`|\bar k(x)|\le3\omega`$. So with $`(u-v)_+^{1/4}\ge u^{1/4}-v^{1/4}`$ for $`u,v\ge0`$,

```math
\sum_{j:\,k_j\gt 0}|O_j|\sigma_j^{1/4}\ge(1-O(r'))(3c^{-2/3})^{1/4}\int_{\bigcup O_j}(|\bar k|-3\omega)_+^{1/4}(1+x)^{-1/2}dx\ge\Theta(\bar k)-C_3\big(r'+\omega^{1/4}+|Z'|\big),
```

because $`\bar k`$ is bounded and the omitted set has length at most $`6r'+|Z'|`$. Here $`|Z'|\le2\zeta/\delta_0`$. Let first $`r'\to0`$, then $`\zeta\to0`$, then $`\delta_0\to0`$. Then $`\omega\to0`$, $`Z(\delta_0)`$ increases to the set of all atoms of $`\lambda`$, and $`\mu^+(Z)\to n_1`$, $`\mu^-(Z)\to n_2`$. Continuity of $`\psi`$ gives the lemma. $`\square`$

## 4. The limit problem and its reduction to two sites

Let $`w(x)=(1+x)^2D(x)^{-2/3}`$. It is decreasing on $`[1,12]`$, because $`D(x)/(1+x)^3=w(x)^{-3/2}`$ is increasing there (claim 3, exact Bernstein coefficients on $`s^2\in[2,13]`$). Let $`x_i`$ be the atoms of $`\lambda`$, $`p_i,q_i`$ the masses of $`\mathcal P,\mathcal Q`$ there, $`\nu_i^\pm=\mu^\pm(\{x_i\})`$, $`y_i^\pm=D(x_i)s_i^\pm`$. Lemma 8 says $`p_i\le Cw(x_i)\nu_i^+(y_i^+)^{2/3}`$, and Hölder's inequality with exponents $`5/3`$ and $`5/2`$ gives

```math
\sum_i\Big(\frac{p_i}{Cw(x_i)}\Big)^{3/5}\le n_1^{3/5}\Big(\sum_iy_i^+\Big)^{2/5},\qquad \sum_i\Big(\frac{q_i}{Cw(x_i)}\Big)^{3/5}\le n_2^{3/5}\Big(\sum_iy_i^-\Big)^{2/5}. \tag{7}
```

Since $`\sum(y_i^++y_i^-)\le1`$,

```math
n_1^{-3/2}\Big(\sum_i\big(\tfrac{p_i}{Cw(x_i)}\big)^{3/5}\Big)^{5/2}+n_2^{-3/2}\Big(\sum_i\big(\tfrac{q_i}{Cw(x_i)}\big)^{3/5}\Big)^{5/2}\le1,\qquad \psi(1-n_1,1-n_2)\ge\Theta(\bar k). \tag{8}
```

(If $`n_1=0`$ then all $`p_i=0`$ and the term is read as 0.) Here $`\bar k`$ vanishes outside $`[1,12]`$, and moving left it rises by the atoms $`p_i`$ and falls by the atoms $`q_i`$. Let $`k_8,k_9`$ be the limits of $`k(8),k(9)`$. The rises and falls of $`\bar k`$ on the two sides of 8, or of 9, are sums of atoms, where the atom at 8, or 9, is divided between the sides.

Put $`g=G^{2/5}`$, so that $`w(8)/w(x)=g(s)^{5/3}`$ and $`(w(8)/w(x))^{3/5}=g(s)`$, $`s=\sqrt{1+x}`$. These are used for $`s\in[\sqrt2,\sqrt{10}]`$.

**Lemma 10.** $`g`$ is convex and increasing on $`[\sqrt2,\sqrt{10}]`$.

This is the positivity on $`X=s^2\in[2,10]`$ of two explicit polynomials with rational coefficients. Claim 3 of the program proves it with exact Bernstein coefficients.

**Lemma 11.** Suppose $`\bar k`$, moving left, goes from the value $`V\gt 0`$ at $`x_0\in\{8,9\}`$ to $`0`$ at 1. Put $`s_0=\sqrt{1+x_0}`$. There is $`\bar s\in[\sqrt2,s_0]`$ with

```math
\sum_{x_i\le x_0}\Big(\frac{q_i w(8)}{w(x_i)}\Big)^{3/5}\ge V^{3/5}g(\bar s),\qquad \int_1^{x_0}|\bar k|^{1/4}(1+x)^{-1/2}dx\ge2V^{1/4}(s_0-\bar s).
```

*Proof.* Let $`m(x)=\min(V,\inf_{[x,x_0)}\bar k)^+`$. It falls from $`V`$ to 0 moving left, only by atoms $`V\beta_i\le q_i`$ at sites $`x_i`$, $`\sum\beta_i=1`$, and $`m\le|\bar k|`$. With $`s_i=\sqrt{1+x_i}`$ and $`\bar s=\sum\beta_is_i`$, convexity gives $`\sum\beta_i^{3/5}g(s_i)\ge\sum\beta_ig(s_i)\ge g(\bar s)`$. As $`ds=\frac12(1+x)^{-1/2}dx`$ and $`(m/V)^{1/4}\ge m/V`$, the integral is at least $`2V^{1/4}\int(m/V)ds=2V^{1/4}\sum\beta_i(s_0-s_i)`$. $`\square`$

For $`P,Q\ge0`$ and $`\tau\ge0`$ let $`\mathcal M(P,Q,\tau)=\min\{Pn_1^{-3/2}+Qn_2^{-3/2}:\ n_i\in(0,1],\ \psi(1-n_1,1-n_2)\ge\tau\}`$, and $`+\infty`$ if no such $`n`$ exist. It is symmetric in $`P,Q`$ and nondecreasing in all variables.

**Lemma 12.** At a minimiser with $`P,Q\gt 0`$, $`n_1/n_2\le\max(1,P/Q)^{2/5}`$.

*Proof.* Let $`n_1\gt n_2`$, that is $`1-n_1\lt 1-n_2`$. As $`\psi`$ is symmetric and concave it does not decrease when $`(1-n_1,1-n_2)`$ moves towards the diagonal along $`(1,-1)`$. So $`(n_1-t,n_2+t)`$ is admissible for small $`t\gt 0`$, and minimality gives $`Pn_1^{-5/2}\ge Qn_2^{-5/2}`$. $`\square`$

Since $`(Cw(8))^{3/2}=2k_0^{3/2}`$, (1) says that $`V=\rho k_0`$ is **feasible**: for some $`s\in[\sqrt2,3]`$

```math
V^{3/2}\mathcal M\big(1,G(s),2\kappa_cV^{1/4}(3-s)\big)\le(Cw(8))^{3/2},\qquad\kappa_c=(3c^{-2/3})^{1/4}. \tag{9}
```

If $`V`$ is feasible so is every smaller positive value, and the largest feasible $`V=:V_{\max}`$ exists by compactness.

**Proposition 13.** $`|\alpha_9k_9-\alpha_8k_8|\le\alpha_8V_{\max}`$.

*Proof.* Replacing $`\bar k`$ by $`-\bar k`$ exchanges the lists and preserves (8). Let $`\varepsilon=\alpha_9/\alpha_8-1=0.03797\ldots`$, $`G_9=G(\sqrt{10})=1.534\ldots`$, $`g_9=G_9^{2/5}`$.

*Case A: the value is at most $`\alpha_8|k_8|`$.* This covers $`k_8,k_9`$ of equal sign when $`\alpha_8|k_8|\ge\alpha_9|k_9|`$. Let $`V=k_8\gt 0`$. The rises on $`[8,12]`$ add up to at least $`V`$ and $`w\le w(8)`$ there, so $`\sum(p_iw(8)/w(x_i))^{3/5}\ge V^{3/5}`$. Lemma 11 with $`x_0=8`$ handles the falls. (8) becomes (9) with $`s=\bar s`$.

*Case C: equal signs and $`\alpha_9|k_9|\ge\alpha_8|k_8|`$.* Let $`V=k_9\gt 0`$. The rises are on $`[9,12]`$ and Lemma 11 applies with $`x_0=9`$. So $`V^{3/2}\mathcal M(G_9,G(\bar s),2\kappa_cV^{1/4}(\sqrt{10}-\bar s))\le(Cw(8))^{3/2}`$. We show that $`V'=(1+\varepsilon)V`$ is feasible.
If $`\bar s\ge3`$, take $`s=3`$. Then $`\mathcal M(1,1,0)=2`$, and $`2(1+\varepsilon)^{3/2}\lt G_9+1\le G_9+G(\bar s)`$.
If $`\bar s\lt 3`$, let $`s'=\max(\sqrt2,\,3-(1+\varepsilon)^{-1/4}(\sqrt{10}-\bar s))`$. The transport load of $`(V',s')`$ is not larger, so the minimiser $`n`$ of the given problem is admissible. It is enough that $`(1+\varepsilon)^{3/2}[n_1^{-3/2}+G(s')n_2^{-3/2}]\le G_9n_1^{-3/2}+G(\bar s)n_2^{-3/2}`$. For $`\bar s\ge1.5625`$ claim 3 checks $`(1+\varepsilon)^{3/5}g(s')\lt g(\bar s)`$, and $`(1+\varepsilon)^{3/2}\lt G_9`$. For $`\bar s\lt 1.5625`$ we have $`s'\lt 1.4155`$ and $`(1+\varepsilon)^{3/2}G(s')\lt 0.00093`$. By Lemma 12 $`(n_1/n_2)^{3/2}\le(G_9/G(\sqrt2))^{3/5}`$, and claim 3 checks $`0.00093\,(G_9/G(\sqrt2))^{3/5}\lt G_9-(1+\varepsilon)^{3/2}`$.

*Case B: opposite signs.* Let $`k_9=b\gt 0`$, $`k_8=-a\lt 0`$, $`V=a+b`$, $`t=b/V\in(0,1)`$. (The other sign is symmetric, and $`b=0`$ or $`a=0`$ is in A or C.) Moving left, $`\bar k`$ rises by at least $`b`$ on $`[9,12]`$, falls by at least $`V`$ on $`[8,9]`$, where $`w\le w(8)`$, and rises from $`-a`$ to 0 on $`[1,8]`$. Lemma 11 for $`-\bar k`$ gives $`\bar s\in[\sqrt2,3]`$, and with $`g_1=g(\bar s)`$, $`\mathsf P=(t^{3/5}g_9+(1-t)^{3/5}g_1)^{5/2}`$,

```math
V^{3/2}\mathcal M\big(\mathsf P,1,2\kappa_c((1-t)V)^{1/4}(3-\bar s)\big)\le(Cw(8))^{3/2}.
```

The value is $`\alpha_9b+\alpha_8a=\alpha_8V'`$ with $`V'=(1+\varepsilon t)V`$. We show that $`V'`$ is feasible. Let $`\lambda=((1-t)/(1+\varepsilon t))^{1/4}`$ and $`s'=3-\lambda(3-\bar s)\in[\bar s,3]`$. The load is the same. By convexity $`g(s')\le g':=\lambda g_1+1-\lambda`$. By Lemma 12 $`(n_1/n_2)^{3/2}\le\max(1,\mathsf P)^{3/5}`$ at the minimiser. So it is enough that

```math
\mathsf P-(1+\varepsilon t)^{3/2}g'^{5/2}\ \ge\ \big((1+\varepsilon t)^{3/2}-1\big)\max(1,\mathsf P)^{3/5}\qquad(0\lt t\le1,\ g(\sqrt2)\le g_1\le1). \tag{10}
```

(By the symmetry of $`\mathcal M`$ this gives feasibility with the roles of $`n_1,n_2`$ exchanged.) For $`t\ge0.01`$ claim 3 checks (10) with interval boxes. For $`t\le0.01`$: $`(1-t)^{3/5}\ge1-t`$ gives $`\mathsf P^{2/5}\ge g_1+t^{3/5}(g_9-t^{2/5})`$. From $`\lambda\ge\lambda^4\ge1-(1+\varepsilon)t`$ we get $`g'\le g_1+1.04t`$. So $`\mathsf P^{2/5}-g'\ge t^{3/5}(1.18-2.04\cdot0.1585)\ge0.85t^{3/5}`$, and by convexity of $`z^{5/2}`$, with $`g'\ge g_1\ge0.0592`$, $`\mathsf P-g'^{5/2}\ge\frac52g'^{3/2}\cdot0.85t^{3/5}\ge2.125\cdot0.0592^{3/2}t^{3/5}`$. On the other side $`(1+\varepsilon t)^{3/2}-1\le0.058t`$, $`\mathsf P\le(1+1.187\cdot0.01^{3/5})^{5/2}\le1.2`$ and $`g'^{5/2}\le\mathsf P`$, so $`((1+\varepsilon t)^{3/2}-1)(g'^{5/2}+\max(1,\mathsf P)^{3/5})\le0.135t`$. Since $`2.125\cdot0.0592^{3/2}\cdot0.01^{-2/5}\gt 0.135`$, (10) follows. $`\square`$

**Upper bound.** Choose the pairs so that $`|Y-\tilde Y|/L`$ approaches $`\limsup M_N(\epsilon)/L`$. By (2) and Proposition 13 the limit is at most $`2\alpha_8V_{\max}=\frac{1024}{729}k_0\rho(c)=\rho(c)K`$.

## 5. Matching sequences of fits

It is enough to treat strictly feasible data. If $`\rho`$ satisfies (1) with $`s\lt 3`$, then every smaller $`\rho`$ satisfies both inequalities strictly, and after a small change $`s\gt \sqrt2`$ and $`n_i\lt 1`$. If the maximum is $`\rho=1`$ at $`s=3`$, then every $`\rho\lt 1`$ is strictly feasible with $`s\lt 3`$ close to 3 and $`n_1=n_2\lt 1`$ close to 1. So fix $`\rho`$, $`s\in(\sqrt2,3)`$, $`n_i\in(0,1)`$ with strict inequalities, and put $`x_1=s^2-1\in(1,8)`$, $`V=\rho k_0`$, $`r_i=1-n_i`$. We build fits with $`\liminf|Y-\tilde Y|/L\ge(1-\kappa)^{1/3}\rho K`$ for every small $`\kappa\gt 0`$.

We prescribe a step function $`S`$ with $`J(1)=0`$ supported in $`[1,12]`$ and a compactly supported $`C^1`$ function $`F`$ with $`F'''=12T`$ off finitely many knots. Then $`B=-dS`$, $`H(\{x\})=-\frac12[F'']_x`$, $`A=H-PB`$ define signed atoms, and by Lemma 1(a) $`F`$ is their $`(E-\tilde E)/W`$, because both sides have the same third derivative and vanish near 13. Positive parts go to list 1, negative parts to list 2.

**Plateau.** On an interval where $`S`$ is constant and $`T`$ has constant sign take $`M`$ consecutive steps of length $`h`$. With $`z\in[0,1]`$ the local coordinate, $`B_3=z^3-\frac32z^2+\frac12z`$ and $`B_4=z^2(1-z)^2`$ (so $`B_4'=4B_3`$), put

```math
F=2h^3T\,B_3(z)-\tfrac32h^4T'\,B_4(z).
```

Then $`F'=2h^2TB_3'-4h^3T'B_3`$, $`F''=2hTB_3''-2h^2T'B_3'`$, $`F'''=12T`$. At the nodes $`F=0`$, $`F'=h^2T`$, and $`F''`$ jumps by $`-12hT`$. So for $`T\gt 0`$ all interior atoms are allowed atoms of list 1, and for $`T\lt 0`$ of list 2. The extrema of $`B_3`$ on $`[0,1]`$ are $`\pm1/(12\sqrt3)`$ and $`0\le B_4\le1/16`$, so $`|F|\le h^3(\max|T|/(6\sqrt3)+\frac3{32}h|T'|)`$. At both ends add a cap of length $`\nu h`$ that brings $`F,F'`$ to 0.

**Caps.** On an interval of length $`l`$ let $`T`$ be a given affine function, and let values and slopes $`F_0,F_0'`$ at the left end and $`F_1,F_1'`$ at the right end be given. Look for

```math
F(t)=F_0+F_0't+6\int_0^t(t-\tau)^2T(\tau)d\tau+c_0t^2+c_1(t-l/2)_+^2,\qquad0\le t\le l .
```

Then $`F'''=12T`$ off $`l/2`$. With $`\hat c_i=l^2c_i`$, $`I_0=6\int_0^l(l-\tau)^2T`$ and $`I_1=12\,l\int_0^l(l-\tau)T`$ the end conditions are

```math
\hat c_0+\tfrac14\hat c_1=\varrho_0:=F_1-F_0-F_0'l-I_0,\qquad2\hat c_0+\hat c_1=\varrho_1:=(F_1'-F_0')l-I_1 .
```

The determinant is $`\frac12`$ and the solution is $`\hat c_0=2\varrho_0-\frac12\varrho_1`$, $`\hat c_1=2\varrho_1-4\varrho_0`$. Also $`|I_0|\le2l^3\max|T|`$ and $`|I_1|\le6l^3\max|T|`$. The atoms sit at the two ends and at the middle. On the open pieces $`|F''|\le2(|\hat c_0|+|\hat c_1|)l^{-2}+12l\max|T|`$.

*Plateau caps.* Here $`l=\nu h`$. One end has zero data. The other has value 0 and slope $`h^2T`$, so slope times $`l`$ is at most $`\nu h^3\max|T|`$. Hence $`|\varrho_0|,|\varrho_1|\le C\nu h^3\max|T|`$, and with an absolute constant $`C_4`$

```math
|F|\le C_4\nu h^3\max|T|,\qquad|F''|\le C_4\nu^{-1}h\max|T| .
```

Fix $`\nu`$ with $`C_4\nu\le1/(12\sqrt3)`$. Then the caps stay below half of the bound $`h^3\max|T|/(6\sqrt3)`$ of the plateau. $`\nu`$ does not depend on $`N`$ or $`\kappa`$.

*Transport caps.* Here $`l=\varpi l_c`$, where $`l_c`$ is the length parameter of the adjacent cell, $`S=el_c^{-4}`$ and $`T=4S(x-z)`$, so $`|T|\le C_5el_c^{-3}`$ on cell and cap. One end has value $`e`$ and slope of size at most $`C_5e/l_c`$, the other has zero data. $`C_5`$ depends only on the cell types used. Let the cap start at the cell (reflect it if it lies on the left of the cell). Then $`\varrho_0=-e+O(\varpi e)`$, $`\varrho_1=O(\varpi e)`$, because the slope term is at most $`C_5\varpi e`$ and $`|I_0|+|I_1|\le8C_5\varpi^3e`$. So $`\hat c_0=-2e+O(\varpi e)`$, $`\hat c_1=4e+O(\varpi e)`$, and with $`\vartheta=t/l`$

```math
F=e\big[1-2\vartheta^2+4(\vartheta-\tfrac12)_+^2\big]+O(\varpi e),\qquad|F''|=O(e\varpi^{-2}l_c^{-2}).
```

The bracket decreases from 1 to 0 on $`[0,1]`$. So $`|F|\le(1+C_6\varpi)e`$. Fix $`\varpi`$ with $`C_6\varpi\le\kappa/4`$. The atoms are allowed atoms of size $`O_\varpi(\epsilon N^2)`$.

**Step 1. Plateau at 8.** Let $`y_8=\frac12\rho^{3/2}n_1^{-3/2}`$ and $`S=s_8=y_8/D(8)`$ on $`[8,8+l_8)`$, $`l_8=(M_1+2\nu)h`$, $`M_1=\lfloor n_1N\rfloor`$. Here $`T=(1+x)s_8-3J`$ with $`0\le J\le s_8l_8`$, so $`0\lt T\le(9+l_8)s_8`$ for large $`N`$. Let $`h`$ be the solution of

```math
h^3(9+l_8)^3s_8=6\sqrt3\,(1-\kappa)\epsilon .
```

The left side increases in $`h`$, so $`h`$ is unique. It is $`O(\delta)`$ and $`l_8=O(L)`$. By the plateau bound and $`W\le(9+l_8)^2`$, $`W|F|\le(1-\kappa)\epsilon(1+O(h))`$, since $`h|T'|/\max|T|=O(h)`$. Since $`h=(1+o(1))(1-\kappa)^{1/3}C\delta s_8^{-1/3}/9`$,

```math
k(8)=\frac{729\,s_8l_8}L\to(1-\kappa)^{1/3}C\cdot81\,n_1s_8^{2/3}=(1-\kappa)^{1/3}Cw(8)n_1y_8^{2/3}=(1-\kappa)^{1/3}V=:V_\kappa .
```

**Step 2. Transport from 8 to near $`x_1`$.** Suppose $`r_1\le r_2`$, and let $`\mu=r_2/r_1-1`$. (If $`r_1\gt r_2`$ use cells of type $`(m,0)`$ in the same way.) By the definition of $`\hat a`$ there are integers $`m\le m'`$ and $`\beta\in[0,1]`$ with $`(1-\beta)m+\beta m'\le\mu`$ and $`(1-\beta)a(m)+\beta a(m')`$ as close to $`\hat a(\mu)`$ as we like. We use cells of types $`(0,m)`$ and $`(0,m')`$, evenly mixed in proportions $`1-\beta,\beta`$. We go from right to left. Let $`e(p)=(1-\kappa)\epsilon/W(p)`$.

*One cell.* Let $`p`$ be its right end, and let $`J(p)\asymp L`$ be known. Let $`f=f^*`$ be its cell function on $`[-a(m_2),a(m_1)]`$, continued by its end quartics, and let $`u_R`$ near $`a(m_1)`$ be a given number. Choose $`l`$ as the solution of

```math
J(p)=e(p)\,l^{-4}\Big[\frac{1+p}3-\frac43\,l\,u_R\Big].
```

The right side decreases from $`\infty`$ to 0 on $`0\lt l\lt (1+p)/(4u_R)`$, so $`l`$ is unique, and $`l\asymp N^{-1}`$. Put $`z=p-lu_R`$ and $`S=e(p)l^{-4}`$ on the cell. The equation says $`(1+z)S=3J(z)`$, that is $`T(z)=0`$, so $`T=4S(x-z)`$ exactly on the cell. Then

```math
F(x)=e(p)\,f\big((x-z)/l\big)\quad\text{satisfies}\quad F'''=48S(x-z)=12T,\qquad |F|\le e(p)\le(1-\kappa)\epsilon/W(x).
```

The interior knots carry $`B=0`$ and $`H=O(\epsilon N^2)`$. Down-jumps of $`F''`$ belong to list 1, up-jumps to list 2.

*Joining two cells.* Let the right cell have data $`z_r,l_r,S_r,e_r`$ and function $`F_r`$, with nominal left end $`x_r=z_r-l_ra(m_2)`$. Put $`p=x_r-N^{-9/4}`$, and let $`p`$ be the right end of the next cell, with $`u_R\lt a(m_1)`$ the number near $`a(m_1)`$ for which $`f(u_R)=e_r/e(p)`$. This ratio is $`1-O(1/N)`$ because $`W`$ is increasing. The slope of $`f`$ at its ends is not 0, so $`u_R=a(m_1)-O(1/N)`$. Extend $`S=S_r`$ and the end quartic of $`F_r`$ to $`[p,x_r]`$. The next cell gives $`F_l`$ on the left of $`p`$ with $`F_l(p)=e_r`$ and slope $`g_l=F_l'(p)\asymp\epsilon N`$. Since $`F_r(x_r)=e_r`$ and $`F_r'(x_r)\asymp-\epsilon N`$, we have $`\Delta:=F_r(p)-e_r\asymp\epsilon N\cdot N^{-9/4}\gt 0`$. Put

```math
\tau=\frac{2\Delta}{g_l-F_r'(p)}\asymp N^{-9/4},\quad q=p+\tau,\quad A_0=-\Delta/\tau^2\asymp-N^{-5/4},\quad F=F_r+A_0(x-q)^2\ \text{on }[p,q].
```

Then $`F(p)=e_r=F_l(p)`$ and $`F'(p)=F_r'(p)-2A_0\tau=g_l`$, so $`F\in C^1`$, and $`F'''=12T`$ on $`[p,q]`$. On $`[p,q]`$ $`|F|\le e_r(1+O(N^{-5/4}))`$. The atoms are:

* at $`q`$: $`B=0`$ and $`H=-\frac12(-2A_0)=A_0\lt 0`$, an allowed atom of list 2,
* at $`p`$: $`B=S_l-S_r=:\beta_p`$ and $`H=\frac12(F_l''-F_r'')(p)-A_0\ge c_1N^{-5/4}`$ for large $`N`$.

Here $`S_l=3J(z_l)/(1+z_l)\gt 3J(z_r)/(1+z_r)=S_r`$, because $`S\gt 0`$ makes $`J`$ decreasing. So $`\beta_p\gt 0`$, and $`\beta_p=O(L/N)=O(N^{-3/2})`$. Hence $`A(\{p\})=H-P(p)\beta_p\gt 0`$ for large $`N`$, and $`p`$ is an endpoint of list 1 only. A junction therefore costs one endpoint in each list.

*Ends.* At the right end of the first cell and at the left end of the last cell put transport caps, leading from the value and slope of the cell to $`F=F'=0`$. The first cap occupies $`[8-\varpi l,8]`$. There $`S`$ is constant on the cell and its cap, $`e=e(8)`$, and in the equation for $`l`$ (now with $`p=8`$) the number $`u_R`$ is replaced by $`a(m_1)+\varpi`$, since $`8-z=l(a(m_1)+\varpi)`$. The last cap continues $`S`$ and $`T`$ of the last cell to the left. In both cases $`e\le(1-\kappa)\epsilon/W`$ on the cap, because $`W`$ is increasing and $`e=e(p)`$ with $`p`$ the right end of the piece. So $`W|F|\le(1+\kappa/4)(1-\kappa)\epsilon\le(1-\kappa/2)\epsilon`$. At the points where two capped pieces meet, $`F=F'=0`$ on both sides and the atoms add. This costs $`O(1)`$ endpoints.

*Size of $`k`$ and count.* On the transport interval $`T=O(L/N)`$, so by Lemma 1(b) $`k`$ changes by $`O(1/N)`$ and equals $`V_\kappa+o(1)`$. Hence $`S=3V_\kappa L(1+x)^{-4}(1+o(1))`$ and $`l=N^{-1}(1-\kappa)^{1/4}\sigma(x)^{-1/4}(1+o(1))`$ with $`\sigma=3V_\kappa c^{-2/3}(1+x)^{-2}`$. A cell of type $`(0,m)`$ has length $`l(\sqrt2+a(m))(1+o(1))`$. So the number of cells is

```math
N\,\frac{(1-\kappa)^{-1/4}\int_{x_1}^8\sigma^{1/4}dx+o(1)}{\sqrt2+(1-\beta)a(m)+\beta a(m')},\qquad\int_{x_1}^8\sigma^{1/4}dx=2(3c^{-2/3}V_\kappa)^{1/4}(3-s)\le2(3k_0\rho)^{1/4}c^{-1/6}(3-s)\lt \psi(r_1,r_2)=r_1[\sqrt2+\hat a(\mu)].
```

For small $`\kappa`$ and a good approximation of $`\hat a(\mu)`$ it is at most $`(1-c_2)r_1N`$ with $`c_2\gt 0`$. List 1 uses one endpoint per cell and list 2 uses $`1+m`$ or $`1+m'`$, on average at most $`1+\mu`$. So the transport uses at most $`(1-c_2)r_1N+O(1)`$ and $`(1-c_2)r_2N+O(1)`$ endpoints.

**Step 3. Plateau at $`x_1`$.** Cells have length $`O(1/N)`$. Stop the transport so that its last cap ends at a point $`x_e`$ with $`x_1\lt x_e\le x_1+O(1/N)`$. On $`[x_e-l_1,x_e)`$ put $`S=-s_1`$ with $`s_1=J(x_e)/l_1`$, so $`J=0`$ on the left of it, exactly. Use $`M_2=\lfloor n_2N\rfloor`$ steps, $`l_1=(M_2+2\nu)h_1`$. On the plateau $`|T|=(1+x)s_1+3J\le(1+x_e)s_1+3J(x_e)`$. Let $`h_1`$ be the solution of

```math
h_1^3(1+x_e)^2\Big[(1+x_e)\frac{J(x_e)}{(M_2+2\nu)h_1}+3J(x_e)\Big]=6\sqrt3\,(1-\kappa)\epsilon .
```

The left side increases in $`h_1`$, so $`h_1`$ is unique. Since $`J(x_e)\asymp L`$, we get $`h_1^2\asymp\epsilon N/L\asymp N^{-3}`$, $`l_1\asymp L`$ and $`s_1\asymp1`$, and $`3J(x_e)`$ is smaller than the first term by a factor $`O(L)`$. As in Step 1, $`W|F|\le(1-\kappa)\epsilon(1+O(h_1))`$. To leading order $`h_1=(1-\kappa)^{1/3}C\delta s_1^{-1/3}/(1+x_1)`$ and $`V_\kappa=(1+x_1)^3s_1l_1/L+o(1)=(1-\kappa)^{1/3}C(1+x_1)^2n_2s_1^{2/3}+o(1)`$. Hence $`s_1D(x_1)\to(V/(Cw(x_1)))^{3/2}n_2^{-3/2}=\frac12\rho^{3/2}G(s)n_2^{-3/2}=:y_1`$. As $`l_1=O(L)`$ and $`x_1\gt 1`$, the plateau lies in $`[1,12]`$. $`T\lt 0`$ on it, so its interior atoms belong to list 2.

*Electron error so far.* The pieces are separate intervals, so the bounds do not add. For large $`N`$:

| piece | bound for $`W\lvert F\rvert/\epsilon`$ | total length |
|---|---|---|
| plateaus | $`(1-\kappa)(1+O(h+h_1))`$ | $`O(L)`$ |
| plateau caps | half of the line above | $`O(\delta)`$ |
| cells | $`1-\kappa`$ | at most 7 |
| junctions $`[p,q]`$ | $`(1-\kappa)(1+O(N^{-5/4}))`$ | $`O(N\cdot N^{-9/4})`$ |
| transport caps | $`(1-\kappa)(1+\kappa/4)`$ | $`O(1/N)`$ |

For the junctions, $`F''=F_r''+2A_0`$ is negative on $`[p,q]`$ for large $`N`$, because $`F_r''=O(N^{-5/2})`$. So $`F'`$ decreases from $`g_l`$ to $`F_r'(q)`$, $`|F'|=O(\epsilon N)`$ and $`|F-e_r|=O(\epsilon N\tau)=O(\epsilon N^{-5/4})`$. Moreover $`e_r\le(1-\kappa)\epsilon/W`$ on $`[p,q]`$, because $`q`$ lies left of the right end of the right cell. So $`W|F|\le(1-\kappa/2)\epsilon`$ everywhere.

**Step 4. Equal yields.** $`\int_0^{12}(E-\tilde E)dx=\int WF`$ must be 0. By the last column of the table the plateaus, caps and junctions contribute $`o(\epsilon)`$ to $`\int WF`$. On the cells $`WF=(1-\kappa)\epsilon(1+o(1))f`$, so by Lemma 7 the transport contributes at most $`(0.6+o(1))(1-\kappa)\epsilon\cdot(8-x_1)\le(4.2+o(1))(1-\kappa)\epsilon`$ in absolute value. Now fix a small $`\varrho\gt 0`$ and add allowed atoms ($`B=0`$, $`T`$ unchanged) that produce $`\zeta F_0`$, $`|\zeta|\le1`$, where $`F_0=\epsilon(1-\kappa)(1-x)^2`$ on $`[0,1]`$ (one atom at 1), $`F_0=0`$ on $`[1,8+\varrho]`$, and on $`[8+\varrho,12-\varrho]`$ $`F_0`$ is a compactly supported $`C^1`$ piecewise quadratic with $`0\le WF_0\le(1-\kappa)\epsilon`$ and $`\int WF_0\ge(4-5\varrho)(1-\kappa)\epsilon`$. This needs a number of atoms that depends on $`\varrho`$ only. As $`(1+x)^2(1-x)^2=(1-x^2)^2\le1`$ with integral $`8/15`$ over $`[0,1]`$, $`\int WF_0\ge(4.53-5\varrho)(1-\kappa)\epsilon`$. This exceeds $`(4.2+o(1))(1-\kappa)\epsilon`$, so some $`\zeta`$ makes $`\int WF`$ exactly 0. The supports of $`F_0`$ and of the earlier $`F`$ meet in no interval, so $`\|E-\tilde E\|_\infty\le(1-\kappa/2)\epsilon`$ still holds.

**Step 5. Yield and positivity.** Both signed parts have the same yield, which is half of $`\int d_Ad|A|+\int d_Bd|B|`$. A plateau of height $`s_i`$ near $`x`$ has $`B`$ atoms $`\pm s_i`$ at its ends and compensating $`A`$ atoms $`\mp Ps_i`$, so by $`d_B+Pd_A=D`$ it costs $`s_iD(x)+o(1)`$ in each list. The other atoms of the plateaus have total mass $`O(l_8+l_1)=o(1)`$, those inside cells and caps $`O(N\cdot\epsilon N^2)`$, the junctions $`O(N\cdot N^{-5/4})`$, the $`B`$ atoms in the transport $`O(L)`$, and those of $`F_0`$ $`O(\epsilon)`$. All tend to 0. So both yields tend to at most $`y_8+y_1=\frac12\rho^{3/2}(n_1^{-3/2}+G(s)n_2^{-3/2})\lt 1`$. Add the same allowed atom at 12 to both systems so that both yields are exactly 1. This does not change $`E-\tilde E`$ or $`V-\tilde V`$. Both fits are nonnegative by construction.

**Step 6. Count and value.** List 1 has at most $`n_1N+(1-c_2)r_1N+O(1)\le N`$ endpoints, and list 2 at most $`n_2N+(1-c_2)r_2N+O(1)\le N`$, for large $`N`$. (On the plateau at 8 the interior atoms are in list 1, on that at $`x_1`$ in list 2.) So the pair is admissible for $`M_N(\epsilon)`$. $`J(9)=0`$ for large $`N`$, and by (2) $`|Y-\tilde Y|/L\to2\alpha_8V_\kappa=(1-\kappa)^{1/3}\rho K`$. Let $`\kappa\to0`$, then let $`\rho`$ increase to $`\rho(c)`$. With Section 4 this proves Theorem 1. $`\square`$

## 6. Proof of Theorem 2 and the table

The load in (1) decreases in $`c`$ and increases in $`\rho`$. So $`\rho(c)`$ is nondecreasing, and $`\rho(c)\ge1`$ from $`s=3`$, $`n_1=n_2=1`$. As $`G\le1`$ on $`[\sqrt2,3]`$, exchanging $`n_1,n_2`$ shows that we may take $`r_1\le r_2`$.

**Facts about $`\hat a`$ (claim 2).** The increments $`a(m+1)-a(m)`$ decrease for $`m\lt 110`$, and by Lemma 5(d) all later values lie below the line of slope $`(4/v_{110})^{1/3}\lt a(51)-a(50)`$ through $`(110,a(110))`$. So $`\hat a`$ is the piecewise linear interpolation of $`a`$ on $`[0,50]`$, and $`\hat a'(0+)=B_0:=a(1)-\sqrt2`$. Put $`A_0^*=2\sqrt2-B_0`$. The supergradients of $`\psi`$ on the diagonal are the convex combinations of $`(A_0^*,B_0)`$ and $`(B_0,A_0^*)`$.

**$`\Phi=K`$ for $`c\le c_*`$.** Let $`\kappa_*=\frac{\sqrt2}3G'(3)`$. For $`c\le c_*`$ and $`\rho\ge1`$ the load is at least $`2\kappa_*(3-s)`$, because $`(3k_0)^{1/4}c_*^{-1/6}=\kappa_*`$. We show that for $`s\lt 3`$ and $`\psi(r_1,r_2)\ge2\kappa_*(3-s)`$ the cost $`(1-r_1)^{-3/2}+G(1-r_2)^{-3/2}`$ is at least 2. For $`\rho\gt 1`$ (1) then fails, also at $`s=3`$.

*$`s\ge2.84`$.* There $`G(s)\ge B_0/A_0^*`$ (claim 4), so $`\frac{2\sqrt2}{1+G}(1,G)`$ is a supergradient of $`\psi`$ on the diagonal, and by homogeneity $`\psi(r_1,r_2)\le\frac{2\sqrt2}{1+G}(r_1+Gr_2)`$. With $`\xi=G'(3)(3-s)`$ we get $`r_1+Gr_2\ge(1+G)\xi/3`$, and by Cauchy-Schwarz $`r_1^2+Gr_2^2\ge(1+G)\xi^2/9`$. Since $`(1-r)^{-3/2}\ge1+\frac32r+\frac{15}8r^2`$,

```math
\text{cost}-2\ \ge\ -(1-G)+(1+G)\Big(\frac\xi2+\frac{5\xi^2}{24}\Big).
```

$`s^6`$ times the right side is a polynomial with rational coefficients. It is $`(3-s)^2`$ times a polynomial that is positive on $`[2.84,3]`$ (claim 4, exact Bernstein coefficients).

*$`\sqrt2\le s\le2.84`$.* Put $`q=r_2/r_1\ge1`$. Then $`r_1\ge2\kappa_*(3-s)/(\sqrt2+\hat a(q-1))`$ and $`r_2\ge qr_1`$. The cost is increasing in $`r_1,r_2`$ and in $`G`$. Claim 4 verifies cost $`\gt 2`$ on boxes in $`(s,q)`$, $`q\le50`$, with outward rounding. For $`q\ge50`$ it uses that $`q/(\sqrt2+\hat a(q-1))`$ is nondecreasing, because $`\psi(1/q,1)`$ is nonincreasing in $`q`$, so $`r_2`$ is at least its bound at $`q=50`$, and $`r_1\ge0`$.

**$`\Phi\gt K`$ for $`c\gt c_*`$.** Now $`(3k_0)^{1/4}c^{-1/6}=\kappa\lt \kappa_*`$. Take $`\rho=1`$ and $`r_1=r_2=r=\kappa(3-s)/\sqrt2`$, so that $`\psi=2\sqrt2r`$ is exactly the load. As $`s\to3`$ the cost is $`(1+G)(1-r)^{-3/2}=2+(3-s)\big[-G'(3)+\tfrac{3\kappa}{\sqrt2}\big]+O((3-s)^2)`$, and the bracket is negative because $`\kappa\lt \frac{\sqrt2}3G'(3)`$. So the cost is below 2 for some $`s\lt 3`$. For $`r_1=r_2=r(1+\theta')`$ with small $`\theta'\gt 0`$ both inequalities are strict, and they persist for some $`\rho\gt 1`$.

**$`c\to\infty`$.** Since $`\psi\ge0`$ and $`n_i\le1`$, (1) gives $`\rho^{3/2}(1+G(\sqrt2))\le2`$. Conversely for $`s=\sqrt2`$ the load tends to 0, so $`n_1=n_2\to1`$ is admissible and $`\rho(c)\to(2/(1+G(\sqrt2)))^{2/3}`$. Here $`G(\sqrt2)=\frac{729}8D(1)/D(8)`$ with $`D(1)=16/7`$, $`D(8)=8513536/35`$. This proves Theorem 2. $`\square`$

**Table (claim 5).** The lower values are proved by a stored point $`(s,r_1,q)`$ for which both inequalities of (1) hold in interval arithmetic. For the upper values the box argument above shows cost$`\cdot\rho^{3/2}\gt 2`$ for all $`s\in[\sqrt2,3]`$ and all $`q\ge1`$ at the stated $`\rho`$.

## 7. A finite example

`pair.json` holds an explicit pair built by the recipe of Section 5 with $`N=987`$, as dyadic rationals. Claim 6 checks in exact arithmetic, from the defining spectra, that both fits are nonnegative with yield exactly 1, that $`\|E-\tilde E\|_\infty\le3.401421\cdot10^{-13}`$ on $`[0,12]`$ and that $`|Y-\tilde Y|\ge1.959380\cdot10^{-3}`$. The ratio is $`0.708K`$ at $`c\approx10.14`$. This is far below the limit value, which is about $`1.31K`$ at this $`c`$.

The same recipe was run in 60-digit arithmetic for larger $`N`$. This is not a proof. The ratio is $`0.914K`$, $`1.061K`$, $`1.156K`$, $`1.198K`$ at $`N=3000,10000,40000,160000`$. In these runs the electron discrepancy exceeds the target $`\epsilon`$ by a factor of about 1.073, so the ratio is evaluated at the effective $`c=N^{9/2}\sup|E-\tilde E|`$, which lies between 10.3 and 10.7. The yields are 0.966 to 0.980, and the top-up to yield 1 was not carried out.

The observed convergence is slow. Between successive examples the relative gap to the limit shrinks like a power of $`N`$ with exponent between about 0.22 and 0.39. The height of the plateau at 8 was chosen by hand for each $`N`$, so these exponents carry little meaning, and no rate is proved. No finite example computed here exceeds $`1.199K`$. The examples illustrate the recipe and do not confirm the limit value numerically. The lower bound in Theorem 2 rests on the written proof in Section 5.
