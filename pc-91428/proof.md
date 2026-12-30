# The two-arc eight is optimal for every heading window with 4/5 < c < 1

## 1. Statement

Fix $`\pi/2\lt a\lt \pi`$ and put $`c=-\cos a`$, $`s=\sin a`$, $`t=s/c`$. An admissible path is an absolutely continuous $`L`$-periodic $`r=(x,y)`$, for any $`L\gt 0`$, with a real-valued Lipschitz $`L`$-periodic heading $`\theta`$ such that
$`r'=(\cos\theta,\sin\theta)`$, $`|\theta'|\le1`$ almost everywhere, and $`-a\le\theta\le a`$. Let $`m(a)`$ be the infimum of $`\frac1L\int_0^L|r|^2du`$ over all admissible paths and all $`L`$, and

```math
M=2+t^2\,\frac{a+t/3}{a+t}.
```

**Theorem.** Let $`4/5\lt c\lt 1`$. Then $`m(a)=M`$. The infimum is attained only by the centred eight of Section 2, up to phase and up to repetition of the period.

The range $`0\lt c\le4/5`$ was settled in the note that posed the question (DelicateNorman, kite-heading-window, commit 94d74f4, Sections 3 to 7). That range is cited here, not reproved or checked, and the note is not refereed. If it is accepted, the two results together give $`m(a)=M`$ for all $`\pi/2\lt a\lt \pi`$. The theorem above does not depend on it. The proof below does not use the comparison argument of that note. It uses its feasible eight, its multiplier $`\lambda`$ and its splitting at the zeros of the heading. These are re-derived here.

What is proved by hand and what by computer: everything is proved by hand except three families of strict inequalities in three real parameters (Lemma 7), which `verify.py` proves by outward rounded interval arithmetic on a finite cover of compact boxes. The boxes include the limit $`c=1`$, so there is no loss of uniformity there.

Notation: points of the plane are complex numbers, $`p\cdot q`$ is the real inner product, $`v=v(\theta)=e^{i\theta}`$. Put

```math
\lambda=2+\frac{2at}{c}+\frac{2t^3}{3c(a+t)},\qquad \varepsilon(\theta)=(M-2)-(\lambda-2)\cos\theta,\qquad d(\theta)=(\lambda-2)\sin\theta-(M-2)\theta .
```

So $`d'=-\varepsilon`$, $`d(0)=0`$, and $`\varepsilon`$ is strictly increasing on $`[0,\pi]`$.

**Facts on the constants for $`4/5\le c\lt 1`$.** Here $`0\lt t\le3/4`$ and $`\pi-0.6436\lt a\lt \pi`$.

1. $`M\le5/2`$. Indeed $`M-2=t^2\bigl(1-\frac{2t/3}{a+t}\bigr)\le t^2\frac{\pi+t/3}{\pi+t}`$ since $`a\le\pi`$. The logarithmic derivative of the right side in $`t`$ is $`\frac2t+\frac{1/3}{\pi+t/3}-\frac1{\pi+t}\gt 0`$. So the right side is at most its value at $`t=3/4`$, which is $`0.490228\ldots\lt 0.49023\lt \frac12`$.
2. $`\lambda\gt M`$, because $`\lambda-2\gt 2at/c\gt t^2\gt M-2`$ (as $`2a/c\gt \pi\gt t`$).
3. $`(M-2)/(\lambda-2)\lt t^2/(2at/c)=s/(2a)\lt 0.1202\lt 0.1699\lt \cos(1.4)`$. Hence $`\varepsilon(\theta)\lt 0`$ for $`0\le\theta\le1.4`$.
4. $`(M-2)+c(\lambda-2)=t^2+2at`$. This is direct: $`\frac{t^2(a+t/3)+2t^3/3}{a+t}=t^2`$.

## 2. The upper bound

Raise $`\theta`$ from $`-a`$ to $`a`$ at unit rate along $`r=(\sin\theta,-1/c-\cos\theta)`$, hold $`\theta=a`$ for time $`2t`$, lower $`\theta`$ to $`-a`$ along the negative of that arc, and hold $`\theta=-a`$ for time $`2t`$. The first straight starts at $`(s,-1/c+c)=(s,-st)`$ and ends at $`(s-2tc,-st+2ts)=(-s,st)`$, where the second arc starts. The second straight closes the path in the same way. On one arc $`|r|^2=1+c^{-2}+2c^{-1}\cos\theta`$, so one arc costs $`2a(1+c^{-2})+4s/c`$. A straight passes through the origin at its midpoint and costs $`2t^3/3`$. The period is $`4(a+t)`$, and with $`1+c^{-2}=2+t^2`$ the mean is

```math
\frac{a(2+t^2)+2t+t^3/3}{a+t}=2+\frac{t^2(a+t/3)}{a+t}=M .
```

So $`m(a)\le M`$.

## 3. Splitting at the zeros of the heading

On a closed path $`\int\cos\theta\,du=0`$, so

```math
\int_0^L|r|^2du-ML=\int_0^L\mathcal L\,du,\qquad \mathcal L=|r|^2-M+\lambda\cos\theta .
```

Where $`\theta=0`$ we have $`\mathcal L\ge\lambda-M\gt 0`$. The heading takes both signs or vanishes identically, because $`\int\sin\theta\,du=0`$ and $`|\theta|\le a\lt \pi`$. If $`\theta\equiv0`$ then $`\int\cos\theta=L\neq0`$, impossible. So the open set $`\{\theta\ne0\}`$ on the time circle is a nonempty union of at most countably many disjoint open intervals, and $`\theta=0`$ at the ends of each. Call each one an excursion. The function $`\mathcal L`$ is bounded, so the integral is the sum over the excursions plus a nonnegative part. The map $`(x,y,\theta)\mapsto(x,-y,-\theta)`$ keeps $`\mathcal L`$ and the path equations. Therefore the bound $`m(a)\ge M`$ follows from

**Proposition 1.** Let $`\theta:[0,T]\to[0,a]`$ be 1-Lipschitz, $`\theta(0)=\theta(T)=0`$, $`\theta\gt 0`$ in between, and $`r'=v(\theta)`$ with any starting point. Then $`I=\int_0^T\mathcal L\,du\ge0`$.

## 4. Splitting at the largest heading

Let $`\theta_1\in(0,a]`$ be the maximum of $`\theta`$ in the excursion, attained at $`u_m`$, and $`r_0=r(u_m)`$. The second half is a path that starts at $`(r_0,\theta_1)`$ and ends with heading 0. The first half, run as $`\tilde r(u)=-r(u_m-u)`$, $`\tilde\theta(u)=\theta(u_m-u)`$, satisfies $`\tilde r'=v(\tilde\theta)`$. It starts at $`(-r_0,\theta_1)`$, ends with heading 0, and has the same integral of $`\mathcal L`$. So it is enough to find an **odd** function $`O`$ on the plane, depending on $`\theta_1`$ and $`a`$ only, with

**Proposition 2.** For every half path, meaning $`\theta:[0,T]\to[0,\theta_1]`$ 1-Lipschitz, $`\theta(0)=\theta_1`$, $`\theta(T)=0`$, $`\theta\gt 0`$ on $`[0,T)`$, $`r'=v(\theta)`$, $`r(0)=r_0`$, one has $`\int_0^T\mathcal L\,du\ge O(r_0)`$.

Then $`I\ge O(r_0)+O(-r_0)=0`$.

**An exact identity.** Put $`b(\theta)=(e^{i\theta}-1)-i\theta e^{i\theta}`$ and

```math
D(r,\theta)=\theta|r|^2+2b(\theta)\cdot r+d(\theta),\qquad S(r,\theta)=|r|^2+2\theta\,r\cdot v-\varepsilon(\theta).
```

We have $`b'(\theta)=\theta v`$ and $`b\cdot v=\mathrm{Re}(1-e^{-i\theta}-i\theta)=1-\cos\theta`$. Along a path, almost everywhere,

```math
\tfrac{d}{du}D=\theta'\bigl(|r|^2+2\theta r\cdot v-\varepsilon\bigr)+2\theta r\cdot v+2-2\cos\theta .
```

Since $`\mathcal L=|r|^2-\varepsilon-2+2\cos\theta`$, this gives

```math
\mathcal L+\tfrac{d}{du}D=(1+\theta')\,S(r,\theta). \tag{1}
```

As $`D(\cdot,0)=0`$, every half path satisfies

```math
\int_0^T\mathcal L\,du=D(r_0,\theta_1)+\int_0^T(1+\theta')S\,du. \tag{2}
```

**The moving coordinate.** Put $`\hat r(\theta)=i(e^{i\theta}-e^{i\theta_1})`$ and $`e=r-\hat r(\theta)`$. Since $`\hat r'(\theta)=-v`$,

```math
e'=(1+\theta')\,v(\theta),\qquad e(0)=r_0. \tag{3}
```

Write $`e=e^{i\theta_1}(\xi+i\eta)`$ and $`\beta=\theta_1-\theta\in[0,\theta_1]`$.

**The odd function.** Let $`E=\max(\varepsilon(\theta_1),0)`$ and let $`\zeta\ge0`$ solve $`\zeta^2+2\theta_1\zeta=E`$. Let $`\rho=1`$ and $`\mu=(\rho^2+\zeta^2)/(2\rho)`$. Then $`\mu\ge\zeta`$. Define $`Z:[0,\infty)\to[0,\infty)`$ by $`Z(0)=0`$ and

```math
Z'(p)=\begin{cases}p^2,&p\le\zeta,\\ \zeta^2,&p\gt \zeta,\end{cases}\quad\text{if }\theta_1\lt 1.8,\qquad
Z'(p)=\begin{cases}p^2,&p\le\zeta,\\ \max(\zeta^2,2\rho p-\rho^2),&p\gt \zeta,\end{cases}\quad\text{if }\theta_1\ge1.8 .
```

In the second case the maximum switches at $`p=\mu`$. $`Z'`$ is continuous and $`0\le Z'(p)\le p^2`$, because $`2\rho p-\rho^2\le p^2`$. Let $`X`$ be the odd function with $`X(p)=Z(p)-Ep`$ for $`p\ge0`$. It is $`C^1`$ with the even derivative

```math
X'(\xi)=Z'(|\xi|)-E\le\xi^2-E .\tag{4}
```

Put $`O(r)=2b(\theta_1)\cdot r-X(r\cdot v(\theta_1))`$, which is odd, and

```math
A(e)=\theta_1|e|^2+X(\xi)+d(\theta_1).
```

Then $`D(r_0,\theta_1)=O(r_0)+A(r_0)`$, and by (2)

```math
\int_0^T\mathcal L\,du-O(r_0)=A(r_0)+\int_0^T(1+\theta')S\,du. \tag{5}
```

It remains to show that the right side is nonnegative.

## 5. The Lyapunov function

Let $`\gamma=4`$, $`Y_0=5/2`$, $`Y=y+\cos\theta`$ (with $`y=\mathrm{Im}\,r`$), $`G=\gamma\max(Y_0-Y,0)`$, $`g=\gamma\sin\theta`$ if $`Y\lt Y_0`$ and $`g=0`$ otherwise, and

```math
\Lambda_2(r,\theta)=2\theta|r|^2+2d(\theta)+G,\qquad S^-(r,\theta)=S(-r,\theta)=|r|^2-2\theta r\cdot v-\varepsilon(\theta),
```

```math
K(r,\theta)=S(r,\theta)-\nabla A(e)\cdot v=S(r,\theta)-2\theta_1e\cdot v-X'(\xi)\cos\beta .
```

Let $`\Lambda=A`$ if $`\theta_1\lt 1.8`$ and $`\Lambda=\min(A,\Lambda_2)`$ if $`\theta_1\ge1.8`$.

**Lemma 3.** Along a half path, almost everywhere,

```math
(1+\theta')S-\tfrac{d}{du}A=(1+\theta')K,\qquad (1+\theta')S-\tfrac{d}{du}\Lambda_2=(1-\theta')(S^-+g).
```

*Proof.* The first equation is (3). For the second, $`\frac d{du}(2\theta|r|^2+2d(\theta))=2\theta'(|r|^2-\varepsilon)+4\theta r\cdot v`$, and
$`(1+\theta')(|r|^2+2\theta r\cdot v-\varepsilon)`$ minus this equals $`(1-\theta')(|r|^2-2\theta r\cdot v-\varepsilon)`$. Next $`Y'=\sin\theta-\sin\theta\,\theta'=(1-\theta')\sin\theta`$. The function $`u\mapsto\max(Y_0-Y,0)`$ has derivative $`-Y'`$ where $`Y\lt Y_0`$ and $`0`$ where $`Y\gt Y_0`$. On $`\{Y=Y_0\}`$ both derivatives vanish almost everywhere. So $`-\frac d{du}G=(1-\theta')g`$ almost everywhere. $`\square`$

**Lemma 4.** $`A\ge0`$ everywhere, $`A(e)=0`$ only if $`\theta_1=a`$ and $`e=t\,v(a)`$, and $`\Lambda_2\ge0`$ at $`\theta=0`$.

*Proof.* The last claim holds since $`\Lambda_2=G`$ at $`\theta=0`$. Let $`h(p)=\theta_1p^2+p^3/3-Ep`$ and $`m_0=d(\theta_1)+h(\zeta)`$.

*(a) $`m_0\ge0`$, with equality only for $`\theta_1=a`$.* If $`\varepsilon(\theta_1)\le0`$ then $`\zeta=0`$ and $`M-2\le(\lambda-2)\cos\theta_1`$, so $`m_0=d(\theta_1)\ge(\lambda-2)(\sin\theta_1-\theta_1\cos\theta_1)\gt 0`$. The set where $`\varepsilon(\theta_1)\gt 0`$ is an interval $`(\theta_*,a]`$ by monotonicity. There $`\zeta\gt 0`$ is smooth, $`h'(\zeta)=0`$ by the definition of $`\zeta`$, and

```math
\tfrac{d m_0}{d\theta_1}=-\varepsilon+\zeta^2-\varepsilon'(\theta_1)\zeta=-2\theta_1\zeta-(\lambda-2)\zeta\sin\theta_1\lt 0 .
```

At $`\theta_1=a`$, fact 4 gives $`\varepsilon(a)=t^2+2at`$, so $`\zeta=t`$ and $`m_0=(\lambda-2)s-(M-2)a-at^2-\frac23t^3`$. Insert $`s=ct`$:
$`(\lambda-2)ct=2at^2+\frac{2t^4}{3(a+t)}`$ and $`(M-2)a=\frac{at^2(a+t/3)}{a+t}`$. Multiplied by $`a+t`$ the sum is
$`at^2(a+t)+\frac23t^4-a^2t^2-\frac13at^3-\frac23at^3-\frac23t^4=0`$. So $`m_0\gt 0`$ on $`(\theta_*,a)`$ and $`m_0=0`$ at $`a`$.

*(b) $`\xi\ge0`$.* The derivative of $`\theta_1\xi^2+X(\xi)`$ is $`2\theta_1\xi+\xi^2-E\lt 0`$ for $`0\le\xi\lt \zeta`$, and for $`\xi\gt \zeta`$ it is at least $`2\theta_1\xi+\zeta^2-E=2\theta_1(\xi-\zeta)\gt 0`$. The minimum is $`h(\zeta)`$. So $`A\ge\theta_1\eta^2+m_0\ge0`$, with equality only if $`m_0=0`$, $`\eta=0`$ and $`\xi=\zeta`$.

*(c) $`\xi=-p\lt 0`$.* Since $`h(\zeta)\le h(0)=0`$, we have $`d(\theta_1)\ge m_0\ge0`$. By $`Z'(q)\le\zeta^2+2\rho\max(q-\mu,0)`$, where the last term is absent for $`\theta_1\lt 1.8`$, we get $`X(-p)=Ep-Z(p)\ge2\theta_1\zeta p-\rho\max(p-\mu,0)^2`$. Because $`\mu\gt 0`$ and $`\rho=1\lt 1.8\le\theta_1`$ when the term is present, $`A\ge\theta_1p^2-\rho\max(p-\mu,0)^2\gt 0`$. $`\square`$

**Proposition 5 (pointwise conditions).** Let $`0\lt \theta\le\theta_1\le a`$, $`4/5\le c\lt 1`$, $`r`$ arbitrary.

(i) If $`\theta_1\lt 1.8`$, then $`K\ge0`$, and $`K\gt 0`$ if $`\theta\lt \theta_1`$.

(ii) If $`\theta_1\ge1.8`$ and $`A\le\Lambda_2`$, then $`K\ge0`$, and $`K\gt 0`$ if $`\theta\lt \theta_1`$.

(iii) If $`\theta_1\ge1.8`$ and $`\Lambda_2\le A`$, then $`S^-+g\gt 0`$.

**Proof of Proposition 2 from Proposition 5.** All functions are locally Lipschitz along the path. For two such functions $`f_1,f_2`$ of $`u`$, the derivative of $`\min(f_1,f_2)`$ equals $`f_1'`$ almost everywhere on $`\{f_1\le f_2\}`$ and $`f_2'`$ almost everywhere on $`\{f_2\le f_1\}`$, because $`(f_1-f_2)'=0`$ almost everywhere on $`\{f_1=f_2\}`$. By Lemma 3, Proposition 5 and $`|\theta'|\le1`$,

```math
(1+\theta')S\ge\tfrac d{du}\Lambda\quad\text{almost everywhere.}\tag{6}
```

Also $`\Lambda\le A`$ at $`u=0`$, where $`e=r_0`$, and $`\Lambda\ge0`$ at $`u=T`$ by Lemma 4. So the right side of (5) is at least $`A(r_0)+\Lambda(T)-\Lambda(0)\ge0`$. $`\square`$

This proves $`m(a)=M`$ once Proposition 5 is shown. Note that nothing was assumed on the number of reversals or on the duration.

## 6. Proof of Proposition 5 for $`\beta\le\pi/2`$, and the easy parts of (iii)

Put $`C=\cos\beta`$, $`\sigma=\sin\beta`$, $`u=1-C`$. In the frame $`e^{i\theta_1}`$ we have $`v=C-i\sigma`$, $`\hat r=\sigma-iu`$, and therefore

```math
|r|^2=\xi^2+\eta^2+2\sigma\xi-2u\eta+2u,\quad r\cdot v=C\xi-\sigma\eta+\sigma,\quad e\cdot v=C\xi-\sigma\eta,\quad Y=\xi\sin\theta_1+\eta\cos\theta_1+2\cos\theta-\cos\theta_1. \tag{7}
```

**Lemma 6.** If $`0\le\beta\le\pi/2`$ then $`K\ge0`$, and $`K\gt 0`$ if $`\beta\gt 0`$.

*Proof.* For $`\beta=0`$ we have $`r=e`$ and $`K=|e|^2-\varepsilon(\theta_1)-X'(\xi)\ge\xi^2+\eta^2-E-X'(\xi)\ge0`$ by (4). Let $`0\lt \beta\le\pi/2`$. As $`C\ge0`$, (4) gives $`-X'(\xi)C\ge-(\xi^2-E)C\ge-(\xi^2-\varepsilon(\theta_1))C`$. With (7), $`\theta-\theta_1=-\beta`$ and $`\cos\theta=\cos\theta_1C+\sin\theta_1\sigma`$ this becomes

```math
K\ge u\xi^2+\eta^2+2p\xi+2q\eta+(4-M)u+2\theta\sigma+(\lambda-2)\sin\theta_1\sigma,\qquad p=\sigma-\beta C,\quad q=\beta\sigma-u .
```

The last two terms are nonnegative and $`4-M\ge\frac32`$. Completing squares, $`K\ge\frac32u-\frac{p^2}u-q^2`$.

*$`0\le p\le u`$:* $`p'=\beta\sigma\ge0`$. Also $`(p-u)'=(\beta-1)\sin\beta`$, so $`p-u`$ first falls and then rises, and it is $`0`$ at both $`\beta=0`$ and $`\beta=\pi/2`$. Hence $`p^2/u\le u`$.

*$`q^2\lt 0.38\,u`$:* with half angles, $`u=2\sin^2\frac\beta2`$ and $`q=2\sin\frac\beta2\,f`$ with $`f(\beta)=\beta\cos\frac\beta2-\sin\frac\beta2`$, so $`q^2/u=2f^2`$. Here $`f(0)=0`$ and $`f(\pi/2)\gt 0`$. Since $`f''=-\frac34\sin\frac\beta2-\frac\beta4\cos\frac\beta2\le0`$, $`f`$ is concave, so $`f\ge0`$ and $`f`$ lies below its tangent at $`1.3`$. As $`f(1.3)\lt 0.4298`$ and $`0\lt f'(1.3)\lt 0.0047`$, we get $`f\lt 0.4298+0.0047\cdot0.271\lt 0.4312`$ on $`[0,\pi/2]`$ and $`2f^2\lt 0.38`$.

So $`K\ge(\frac32-1-0.38)u\gt 0`$. $`\square`$

**Easy parts of (iii).** We have $`S^-=|r-\theta v|^2-\theta^2-\varepsilon(\theta)\ge-\theta^2-\varepsilon(\theta)`$.

* *$`Y\lt Y_0`$ and $`0\lt \theta\le1.4`$.* By fact 3, $`\varepsilon(\theta)\lt 0`$. As $`\sin\theta/\theta`$ decreases, $`4\sin\theta\ge4\frac{\sin1.4}{1.4}\theta\gt 2.8\,\theta\gt \theta^2`$. So $`S^-+g\gt 0`$.
* *$`Y\ge Y_0`$ and $`0\lt \theta\le1`$.* If $`S^-\le0`$, then $`|r-\theta v|\lt \theta`$ since $`\varepsilon(\theta)\lt 0`$, so $`y\lt \theta\sin\theta+\theta`$ and $`Y\lt \theta+\theta\sin\theta+\cos\theta`$. The right side has derivative $`1+\theta\cos\theta\gt 0`$ and equals at most $`2.382`$ at $`\theta=1`$. This contradicts $`Y\ge\frac52`$. So $`S^-\gt 0`$.

## 7. The remaining inequalities

What is left of Proposition 5 is this. In all three families $`\frac45\le c\lt 1`$ and $`\theta_1\le a`$.

* **(P)** $`\theta_1\le1.8`$, $`\beta\ge\pi/2`$: $`K\gt 0`$ for all $`r`$, with $`X'\ge-E`$ as the only information on $`X`$.
* **(Q)** $`\theta_1\ge1.8`$, $`\beta\ge\pi/2`$: if $`K\le0`$ then $`A\gt \Lambda_2`$.
* **(R)** $`\theta_1\ge1.8`$: if $`S^-+g\le0`$ then $`A\lt \Lambda_2`$, where $`\theta\ge1`$ if $`Y\ge Y_0`$, and $`\theta\ge1.4`$ if $`Y\lt Y_0`$.

(Q) is the contrapositive of (ii), (R) that of (iii). In each family $`r`$ is eliminated by a nonnegative multiplier (the easy direction of the S-lemma). This needs quadratic bounds for $`X`$.

**Bounds for $`X`$ when $`\theta_1\ge1.8`$.** For all real $`\xi`$ and all $`q\ge0`$:

* (X1) $`X(\xi)\ge-2\theta_1\zeta\xi-\rho(\xi+\mu)^2`$.
* (X2) $`X(\xi)\le-2\theta_1\zeta\xi+\frac23\zeta^3+\rho(2q\xi+2q\mu+q^2)`$ if $`\xi\le\mu`$.
* (X3) $`X(\xi)\le-2\theta_1\zeta\xi+\frac23\zeta^3+\rho(\xi-\mu)^2`$ if $`\xi\ge\mu`$.
* (X4) $`X'(\xi)\ge-E-2\rho\xi-\rho^2`$.

*Proof.* Recall $`E=\zeta^2+2\theta_1\zeta`$. For $`p\ge0`$, integrating $`Z'`$ gives

```math
\zeta^2p-\tfrac23\zeta^3+\rho\max(p-\mu,0)^2\le Z(p)\le\zeta^2p+\rho\max(p-\mu,0)^2. \tag{8}
```

Indeed $`Z'(p)=\zeta^2+2\rho\max(p-\mu,0)`$ for $`p\ge\zeta`$, and on $`[0,\zeta]`$ the difference $`\int(\zeta^2-p^2)`$ lies between $`0`$ and $`\frac23\zeta^3`$.
(X1): for $`\xi=-p\le0`$, $`X=Ep-Z(p)\ge2\theta_1\zeta p-\rho\max(p-\mu,0)^2\ge2\theta_1\zeta p-\rho(p-\mu)^2`$. For $`\xi\ge0`$, $`X\ge-E\xi=-2\theta_1\zeta\xi-\zeta^2\xi`$, and $`\rho(\xi+\mu)^2\ge4\rho\mu\xi=2(\rho^2+\zeta^2)\xi\ge\zeta^2\xi`$.
(X2): for $`\xi=-p\le0`$, (8) gives $`X\le2\theta_1\zeta p+\frac23\zeta^3-\rho\max(p-\mu,0)^2`$. And $`-\max(p-\mu,0)^2\le-2q(p-\mu)+q^2`$: for $`p\ge\mu`$ this is $`(p-\mu-q)^2\ge0`$, for $`p\lt \mu`$ the right side is nonnegative. For $`0\le\xi\le\mu`$, $`X=Z(\xi)-E\xi\le-2\theta_1\zeta\xi`$ and the other terms are nonnegative.
(X3): from (8), $`X=Z(\xi)-E\xi\le-2\theta_1\zeta\xi+\rho(\xi-\mu)^2`$.
(X4): $`X'(\xi)+E=Z'(|\xi|)\ge0`$ and, if $`|\xi|\ge\zeta`$, $`Z'(|\xi|)\ge2\rho|\xi|-\rho^2\ge-2\rho\xi-\rho^2`$. If $`|\xi|\lt \zeta`$, $`Z'=\xi^2\ge2\rho|\xi|-\rho^2`$ as well. $`\square`$

Denote by $`A_{low}`$ the function $`A`$ with $`X`$ replaced by (X1), by $`A_{up}`$ the one with (X2) or (X3), and for $`C\le0`$

```math
K_{low}=S-2\theta_1e\cdot v+C\,(E+2\rho\xi+\rho^2)\le K .
```

The inequality holds because $`-X'C=|C|X'`$ and (X4).

**The quadratic forms.** Let $`D_Y=Y_0-Y`$ and $`L_2=2\theta|r|^2+2d(\theta)`$. For multipliers $`\tau,\sigma_Y,q,\omega\ge0`$ consider the following functions of $`(\xi,\eta)`$.

* $`F_P=S-2\theta_1e\cdot v+CE`$ in family (P).
* $`F_Q^{0}=A_{low}-L_2+\tau K_{low}`$ and $`F_Q^{1}=A_{low}-L_2-\gamma D_Y+\tau K_{low}`$ in family (Q).
* $`F_R^{0}=L_2-A_{up}+\tau S^-+\sigma_YD_Y-\omega(\xi-\mu)`$ for $`Y\ge Y_0`$, and
  $`F_R^{1}=L_2+\gamma D_Y-A_{up}+\tau(S^-+\gamma\sin\theta)-\sigma_YD_Y-\omega(\xi-\mu)`$ for $`Y\lt Y_0`$. Each is used twice: with (X2) and $`\omega=0`$ for $`\xi\le\mu`$, and with (X3) for $`\xi\ge\mu`$.

**Lemma 7 (computer-assisted).** For every $`(c,\theta_1,\theta)`$ in the respective domain there are multipliers from the finite lists in `verify.py` (nine values of $`\tau`$ in (Q), two or three quadruples in each of the four cases of (R)) such that the function is strictly positive on the whole plane. In (R) the points with $`\theta^2+\varepsilon(\theta)\lt 0`$, those with $`\gamma\sin\theta\gt \theta^2+\varepsilon(\theta)`$ (for $`F^1_R`$), and those with $`\theta\sin\theta+\sqrt{\max(\theta^2+\varepsilon(\theta),0)}+\cos\theta\lt Y_0`$ (for $`F^0_R`$) are excluded, since there the hypothesis $`S^-+g\le0`$ cannot hold.

*Why this suffices.* (P): $`K\ge F_P\gt 0`$ since $`-X'C\ge-E|C|`$.
(Q): let $`K\le0`$. Then $`K_{low}\le0`$, and both $`F_Q\gt 0`$ give $`A\ge A_{low}\gt L_2+\max(0,\gamma D_Y)=\Lambda_2`$.
(R): let $`S^-+g\le0`$. If $`Y\ge Y_0`$, then $`D_Y\le0`$ and $`F^0_R\gt 0`$ gives $`A\le A_{up}\lt L_2=\Lambda_2`$. If $`Y\lt Y_0`$, then $`D_Y\gt 0`$ and $`F^1_R\gt 0`$ gives $`A\le A_{up}\lt L_2+\gamma D_Y=\Lambda_2`$. The three exclusions are justified by $`S^-\ge-\theta^2-\varepsilon(\theta)`$ and by $`y\le\theta\sin\theta+|r-\theta v|`$.

*Why positivity is a condition in three variables.* By (7) every form is $`\alpha_1\xi^2+\alpha_2\eta^2+2\beta_1\xi+2\beta_2\eta+\kappa`$ without a mixed term. It is positive on the plane if $`\alpha_1,\alpha_2\gt 0`$ and $`\kappa-\beta_1^2/\alpha_1-\beta_2^2/\alpha_2\gt 0`$. With $`k_0=Y_0-2\cos\theta+\cos\theta_1`$, so that $`D_Y=k_0-\xi\sin\theta_1-\eta\cos\theta_1`$, and $`g_*=0`$ or $`\gamma`$ in $`F_Q^0`$, $`F_Q^1`$, the coefficients are as follows.

* $`F_P`$: $`\alpha_1=\alpha_2=1`$, $`\beta_1=\sigma-\beta C`$, $`\beta_2=\beta\sigma-u`$, $`\kappa=2u+2\theta\sigma-\varepsilon(\theta)+CE`$.
* $`F_Q`$: $`\alpha_1=\theta_1-\rho-2\theta+\tau`$, $`\alpha_2=\theta_1-2\theta+\tau`$,
  $`\beta_1=(\tau-2\theta)\sigma-\theta_1\zeta-\rho\mu+\frac12g_*\sin\theta_1+\tau C(\rho-\beta)`$,
  $`\beta_2=(2\theta-\tau)u+\frac12g_*\cos\theta_1+\tau\beta\sigma`$,
  $`\kappa=d(\theta_1)-\rho\mu^2-4\theta u-2d(\theta)-g_*k_0+\tau\bigl(2u+2\theta\sigma-\varepsilon(\theta)+CE+C\rho^2\bigr)`$.
* $`F_R`$ with $`g_*=\sigma_Y`$ (for $`F_R^0`$) or $`\gamma-\sigma_Y`$ (for $`F_R^1`$):
  $`\alpha_2=2\theta-\theta_1+\tau`$, and $`\alpha_1=\alpha_2`$ with (X2), $`\alpha_1=\alpha_2-\rho`$ with (X3),
  $`\beta_1=2\theta\sigma+\theta_1\zeta+\tau(\sigma-\theta C)-\frac12g_*\sin\theta_1+\{-\rho q\ \text{or}\ \rho\mu-\frac12\omega\}`$,
  $`\beta_2=-(2\theta+\tau)u+\tau\theta\sigma-\frac12g_*\cos\theta_1`$,
  $`\kappa=4\theta u+2d(\theta)-\frac23\zeta^3-d(\theta_1)+\tau\bigl(2u-2\theta\sigma-\varepsilon(\theta)+[\gamma\sin\theta]\bigr)+g_*k_0+\{-\rho(2q\mu+q^2)\ \text{or}\ -\rho\mu^2+\omega\mu\}`$, where $`[\gamma\sin\theta]`$ is present only in $`F_R^1`$.

*The computation.* The parameters are $`\delta=\pi-a`$, $`\theta_1`$ and $`\theta`$. Then $`s=\sin\delta`$, $`c=\cos\delta`$, $`t=\tan\delta`$, and $`c\ge4/5`$ means $`0\lt \delta\le\arccos(4/5)\lt 0.6436`$. All coefficients are continuous on the closed boxes
$`[0,0.6436]\times[1.57,1.8]\times[0,0.2293]`$ for (P), $`[0,0.6436]\times[1.8,3.1416]\times[0,1.5709]`$ for (Q), and $`[0,0.6436]\times[1.8,3.1416]\times[1,3.1416]`$ or $`[1.4,3.1416]`$ for (R). These contain the domains, because $`1.8-\pi/2\lt 0.2293`$ and $`a-\pi/2\le\pi/2\lt 1.5709`$. The program bisects the boxes. It accepts a cell if the cell lies outside the domain, or is excluded as above, or if one listed multiplier gives certified lower bounds $`\alpha_1,\alpha_2\gt 0`$ and $`\kappa-\beta_1^2/\alpha_1-\beta_2^2/\alpha_2\gt 0`$ on the whole cell. Every arithmetic operation is rounded outward by one unit in the last place. Sine and cosine are Taylor polynomials in that arithmetic with a remainder bound below $`10^{-16}`$, evaluated at the cell ends and extended by monotonicity. All cells are accepted, 48 466 in total for the seven covers. The program also compares the coefficients above with the definitions at random points in 50-digit arithmetic. $`\square`$

Lemma 6 and (P) prove (i). Lemma 6 and (Q) prove (ii). Section 6 and (R) prove (iii). At $`\theta_1=1.8`$ the definitions of Sections 4 and 5 use the second case, which (Q) and (R) cover. So Proposition 5 holds, and $`m(a)=M`$ for $`4/5\lt c\lt 1`$.

## 8. Uniqueness

Let a closed admissible path have mean exactly $`M`$. By Section 3 the set $`\{\theta=0\}`$ has measure zero and $`I=0`$ on every excursion. Take one excursion, reflected so that $`\theta\gt 0`$. Both of its half paths have equality in Proposition 2. So for each half path (6) is an equality almost everywhere and $`\Lambda(T)=0`$.

**Claim.** $`\theta=\theta_1`$ on an initial interval (possibly one point), then $`\theta'=-1`$ until $`\theta=0`$. Moreover $`A(e(T))=0`$.

*Proof.* Let $`J=(u_1,u_2)`$ be a component of $`\{u\lt T:\theta(u)\lt \theta_1\}`$. Then $`\theta(u_1)=\theta_1`$. On $`J`$ we have $`\beta\gt 0`$. Equality in (6), Lemma 3 and Proposition 5 give: $`\theta'=-1`$ almost everywhere where $`\Lambda=A`$ (as $`K\gt 0`$), and, for $`\theta_1\ge1.8`$, $`\theta'=1`$ almost everywhere where $`\Lambda=\Lambda_2`$ (as $`S^-+g\gt 0`$). So $`\{A=\Lambda_2\}\cap J`$ has measure zero.
Suppose $`w=\Lambda_2-A\lt 0`$ somewhere in $`J`$, and let $`(p_1,p_2)`$ be the largest open interval in $`J`$ around that point with $`w\lt 0`$. There $`\theta'=1`$ almost everywhere. If $`p_1=u_1`$, then $`\theta\gt \theta_1`$ just after $`u_1`$, which is impossible. So $`p_1\gt u_1`$ and $`w(p_1)=0`$. At $`p_1`$ we have $`A=\Lambda_2`$ and $`\beta\gt 0`$, hence $`K\gt 0`$, and by continuity $`K\gt 0`$ on some $`[p_1,p_1+\delta_0]`$. By Lemma 3 with $`\theta'=1`$, $`w'=2S-(2S-2K)=2K\gt 0`$ there. So $`w\gt 0`$ just after $`p_1`$, a contradiction. Hence $`w\ge0`$ on $`J`$, $`\Lambda=A`$ on $`J`$, and $`\theta'=-1`$ almost everywhere on $`J`$. (For $`\theta_1\lt 1.8`$ this is immediate.) Therefore $`\theta`$ cannot return to $`\theta_1`$ at the end of $`J`$, so $`u_2=T`$ and $`J`$ is the only component. By continuity $`\Lambda(T)=A(e(T))`$, which is $`0`$. $`\square`$

By Lemma 4, $`\theta_1=a`$ and $`e(T)=t\,v(a)`$. By (3), $`e`$ is constant during the fall. So the fall starts at $`r=t\,v(a)`$. If the hold before it lasts $`l`$, then $`r_0=(t-l)v(a)`$. The other half path starts at $`-r_0`$, and with its hold $`l'`$ we get $`-r_0=(t-l')v(a)`$. So $`l+l'=2t`$. The excursion rises at unit rate from $`0`$ to $`a`$, holds for $`2t`$ on the segment from $`-t\,v(a)`$ to $`t\,v(a)`$, and falls at unit rate to $`0`$. It ends at $`\hat r(0)+t\,v(a)=i(1-e^{ia})+te^{ia}`$. With $`e^{ia}=-c+is`$ and $`s=tc`$ this is $`(0,1+c+ts)=(0,1+1/c)`$. By the symmetry it starts at $`(0,-1-1/c)`$. It lasts $`2(a+t)`$.

So only finitely many excursions fit into one period. The complement of finitely many open arcs with measure zero is a finite set of points, so consecutive excursions touch. An excursion with $`\theta\gt 0`$ goes from $`(0,-1-1/c)`$ to $`(0,1+1/c)`$ and one with $`\theta\lt 0`$ goes back. Hence they alternate, and the path is the eight of Section 2 repeated a whole number of times. $`\square`$

## 9. Remarks

* The hypotheses are exactly those of the question. No bound on the period, on the number of reversals or on the size of the path is used.
* The proof uses $`c\ge4/5`$ only through fact 1, fact 3 and the boxes of Lemma 7. We did not try to extend it below $`4/5`$, where the result is known.
* The failure of the earlier comparison near $`c=1`$ is a failure of its fixed test function. Here the comparison is replaced by the two-branch function $`\Lambda`$. The branch $`A`$ is exact for paths that hold and then fall. The branch $`\Lambda_2`$ is needed only for paths that have already dropped to a small heading and may rise again.
