# The two-rate Markov ring: $`C(R)=B(R)`$ for every $`R\gt 1`$

## 0. Statement

Fix $`R\gt 1`$ and put $`b=R^{-1/2}\in(0,1)`$. For even $`n\ge4`$ take a generator on the ring of $`n`$ states,

```math
(Lf)_i=k_i^+(f_{i+1}-f_i)+k_i^-(f_{i-1}-f_i),\qquad k_i^\pm\gt 0 .
```

Half of the exit rates $`r_i=k_i^++k_i^-`$ equal $`1`$, the other half equal $`R`$, in any order, and $`\sum_i\log(k_i^+/k_i^-)=2\pi`$.
$`Q_n(R)`$ is the supremum of $`|\Im\lambda|/(-\Re\lambda)`$ over all such generators and all nonreal eigenvalues (zero if there are none). Put $`s=2\pi/n`$ and

```math
C(R)=\liminf_{n\to\infty,\ n\text{ even}}\frac{6(1-Q_n(R))}{s^2},\qquad
B(R)=\begin{cases}4(1+b^3)/(1+b)^3,&1\lt R\le4,\\16(1-b^2)/9,&R\gt 4.\end{cases}
```

**Theorem.** $`C(R)=B(R)`$ for every $`R\gt 1`$.

No restriction is placed on the ordering, on the number of interfaces, on the dependence on $`n`$, or on how small a directional rate may be.

Sections 1 and 2 reduce the lower bound to a problem on edge widths. Sections 3 to 7 solve that problem. Section 8 concludes. Section 9 proves the upper bound.
The reduction and the upper bound follow the proposers' note (Zhang and Cui, sections 3 to 6 and 11 to 14). They are derived again here so that the argument is complete.
The ratio variables come from Kolchinsky, Ohga and Ito (arXiv 2605.15884). The new part is sections 3 to 8.

## 1. Exact angles

Let $`Lu=\lambda u`$ with $`\lambda=d(-1+iQ)`$ and $`Q\gt 0`$ (take the conjugate if needed). Gershgorin discs give $`\Re\lambda\lt 0`$ for $`\lambda\neq0`$, so $`d\gt 0`$.

**No zero entries.** Put $`j_i=k_i^+\Im(\overline{u_i}u_{i+1})`$. Multiply row $`i`$ by $`\overline{u_i}`$ and take imaginary parts. This gives $`j_i=dQ|u_i|^2+(k_i^-/k_{i-1}^+)\,j_{i-1}`$.
The product of the multipliers around the ring is $`e^{-2\pi}\lt 1`$. Iterating once around the ring gives $`(1-e^{-2\pi})j_i=`$ a sum of the $`dQ|u_l|^2`$ with positive weights.
That sum is positive because $`u\ne0`$. So every $`j_i\gt 0`$, and every $`u_i\ne0`$. Hence $`u_{i+1}/u_i=e^{l_i+i\theta_i}`$ with $`0\lt \theta_i\lt \pi`$, $`\sum\theta_i=2\pi w`$ for an integer $`w\ge1`$, and $`\sum l_i=0`$.

**Intervals.** Define $`L_i,U_i\in(-\pi/2,\pi/2)`$ by $`\tan L_i=(\cos\theta_i-e^{-l_i})/\sin\theta_i`$ and $`\tan U_i=(e^{l_i}-\cos\theta_i)/\sin\theta_i`$.
Then $`\cos(L_i+\theta_i)=\cos L_i(\cos\theta_i-\sin\theta_i\tan L_i)=e^{-l_i}\cos L_i\gt 0`$. Since $`L_i+\theta_i\in(-\pi/2,3\pi/2)`$, it lies in $`(-\pi/2,\pi/2)`$.
Its tangent is $`\tan U_i`$. So

```math
U_i-L_i=\theta_i,\qquad e^{l_i}=\frac{\cos L_i}{\cos U_i},\qquad l_i=\int_{L_i}^{U_i}\tan y\,dy. \tag{1}
```

**Rates.** Put $`A_i=k_i^+e^{l_i}\sin\theta_i`$ and $`B_i=k_i^-e^{-l_{i-1}}\sin\theta_{i-1}`$, both positive. Dividing row $`i`$ by $`u_i`$ gives
$`A_i(\tan L_i+i)-B_i(\tan U_{i-1}+i)=d(-1+iQ)`$, where $`i`$ inside the brackets is the imaginary unit. The two real equations are $`A_i-B_i=dQ`$ and $`A_i\tan L_i-B_i\tan U_{i-1}=-d`$. Together they give

```math
A_i(1+Q\tan L_i)=B_i(1+Q\tan U_{i-1}). \tag{2}
```

Because $`\sum l_i=0`$, some $`l_m\ge0`$, and then $`\tan U_m\gt 0`$. By (2) and $`U_i\gt L_i`$, positivity of $`1+Q\tan U_m`$ passes to $`1+Q\tan L_{m+1}`$, then to $`1+Q\tan U_{m+1}`$, and so on around the ring.
Since $`A_i\gt B_i`$, (2) gives $`L_i\lt U_{i-1}`$. Write $`\delta_i=U_{i-1}-L_i\gt 0`$. Solving the two equations,

```math
k_i^+=d\,\frac{\cos U_i(\cos U_{i-1}+Q\sin U_{i-1})}{\sin\theta_i\sin\delta_i},\qquad
k_i^-=d\,\frac{\cos L_{i-1}(\cos L_i+Q\sin L_i)}{\sin\theta_{i-1}\sin\delta_i}. \tag{3}
```

**Loss.** Taking the logarithm of the product of (2) over $`i`$, and using $`\sum l_i=0`$ and the affinity condition,

```math
2\pi=\sum_i\log\frac{1+Q\tan U_i}{1+Q\tan L_i}=\sum_i\int_{L_i}^{U_i}\frac{Q(1+\tan^2y)}{1+Q\tan y}dy
=2\pi wQ+Q(1+Q^2)\,I,\quad I=\sum_i\int_{L_i}^{U_i}\frac{\tan^2y}{1+Q\tan y}dy. \tag{4}
```

The last step uses $`\frac{Q(1+T^2)}{1+QT}=Q-Q^2T+\frac{Q(1+Q^2)T^2}{1+QT}`$ with $`T=\tan y`$, and $`\sum\int\tan y\,dy=0`$. All denominators are positive. So $`I\gt 0`$ and $`Q\lt 1/w\le1`$.

## 2. Reduction to widths and midpoints

Consider a sequence of rings and modes with $`n\to\infty`$ and $`6(1-Q)/s^2`$ bounded. Then $`Q\to1`$, so $`w=1`$ for large $`n`$, and $`I=2\pi(1-Q)/(Q(1+Q^2))=O(s^2)`$.

**Uniform smallness.** The integrand in (4) is at least $`y^2/3`$. For $`y\lt 0`$ the denominator is at most $`1`$ and $`\tan^2y\ge y^2`$.
For $`y\gt 0`$ it is at least $`T^2/(1+T)`$, which increases in $`T\ge y`$, so it is at least $`y^2/(1+y)\ge y^2/3`$ on $`(0,\pi/2)`$.
The union of the intervals $`[L_i,U_i]`$ is connected. Otherwise some point $`x`$ outside the union has intervals on both sides, and going around the ring gives an $`i`$ with $`U_i\lt x\lt L_{i+1}`$, against $`\delta_{i+1}\gt 0`$.
The union contains $`0`$. Otherwise all $`l_i`$ have the same strict sign by (1). So with $`M=\max_i\max(|L_i|,|U_i|)`$ we get $`M^3/9\le I`$, that is $`M=O(s^{2/3})`$.

**Variables.** Put $`t_i=\theta_i/s`$, $`z_i=(L_i+U_i)/(2s)`$, $`D_i=\delta_i/s`$, $`U_i^*=(t_i+t_{i-1})/2`$, $`H_i=2t_it_{i-1}/(t_i+t_{i-1})`$. Let $`\langle\cdot\rangle`$ be the average over the ring. Since $`\sum\theta_i=\sum\delta_i=2\pi=ns`$,

```math
\langle t\rangle=\langle D\rangle=1,\qquad z_i-z_{i-1}=U_i^*-D_i. \tag{5}
```

The integrand is $`y^2(1+O(M))`$ and $`\int_{L_i}^{U_i}y^2dy=s^3(t_i^3+12t_iz_i^2)/12`$. With (4) this gives

```math
\frac{6(1-Q)}{s^2}=(1+o(1))\,\mathcal J,\qquad\mathcal J=\langle t^3+12tz^2\rangle, \tag{6}
```

so $`\mathcal J`$ is bounded. In (3) all cosines and the factors with $`Q`$ are $`1+O(M)`$, and $`\sin\theta_i\sin\delta_i=s^2t_iD_i(1+O(M^2))`$ with relative error. Both terms of $`r_i=k_i^++k_i^-`$ are positive, so
$`r_i=\frac{d}{s^2D_i}\left(\frac1{t_i}+\frac1{t_{i-1}}\right)(1+O(M))`$. With $`a_i=r_i^{-1/2}\in\{1,b\}`$,

```math
D_iH_i=\frac{2d}{s^2}\,a_i^2(1+\rho_i),\qquad \rho:=\max_i|\rho_i|\to0. \tag{7}
```

**Constants and scaling.** Put

```math
\text{case A }(b\le\tfrac12):\ \mu_0=\tfrac34,\ \kappa=3(1-b^2),\qquad \text{case B }(b\ge\tfrac12):\ \mu_0=\tfrac{1+b}2,\ \kappa=3(1-b+b^2).
```

In both cases $`\kappa=3B\mu_0^2`$, and the cases agree at $`b=\tfrac12`$. Multiply all $`t,z,D`$ (hence $`U^*,H`$) by $`\mu_0`$ and keep the names. Then

```math
\langle t\rangle=\langle D\rangle=\mu_0,\quad z_i-z_{i-1}=U_i^*-D_i,\quad D_iH_i=\theta a_i^2(1+\rho_i),\quad \theta=2d\mu_0^2/s^2\gt 0, \tag{8}
```

and $`\mathcal J=\langle t^3+12tz^2\rangle/\mu_0^3`$. **We must show** $`\liminf\langle t^3+12tz^2\rangle\ge B\mu_0^3`$.

**Range of $`\theta`$.** Since $`H\le U^*`$, $`\langle\sqrt{DH}\rangle\le\langle(D+U^*)/2\rangle=\mu_0`$. Half the sites have $`a_i=1`$ and half have $`a_i=b`$. So $`\sqrt{\theta(1-\rho)}\,(1+b)/2\le\mu_0`$, that is

```math
\theta\le\theta_{\max}/(1-\rho),\qquad\theta_{\max}=\Big(\frac{2\mu_0}{1+b}\Big)^2 . \tag{9}
```

In case A, $`\theta_{\max}=\frac{9}{4(1+b)^2}\lt \frac94`$, so $`\theta\le\frac94`$ for large $`n`$. In case B, $`\theta_{\max}=1`$. If $`\theta\gt 1`$ there, replace $`\theta`$ by $`1`$ and absorb the factor $`\theta\le1/(1-\rho)`$ in $`\rho_i`$. So we may assume

```math
0\lt \theta\le\tfrac94\ \text{(case A)},\qquad 0\lt \theta\le1\ \text{(case B)},\qquad\rho\to0. \tag{10}
```

No positive lower bound on $`\theta`$ is assumed or needed.

## 3. The potential and the site function

Define $`h`$ on $`(0,\infty)`$ by

```math
\text{A: }h(t)=\tfrac32b^2-\tfrac92t(1-t),\qquad\text{B: }h(t)=\tfrac32b(1-b)+\tfrac32(1+b)(t-1)+\tfrac92(t-b)(t-1)\qquad(0\lt t\le1),
```

and $`h(t)=h(1)=:h_1`$ for $`t\gt 1`$. Then $`h`$ is bounded and continuous, and $`h_1=(3-\kappa)/2\ge0`$ in both cases.

Let site $`i`$ have $`p=t_{i-1}`$, $`t=t_i`$, $`y=z_{i-1}`$, $`z=z_i`$, $`U=(p+t)/2`$, $`H=2pt/(p+t)`$, $`\Delta=z-y=U-D`$ and $`A=DH`$. Put

```math
S_i=\tfrac12(p^3+t^3)+6(py^2+tz^2)-\kappa U-z\,h(t)+y\,h(p).
```

The terms with $`h`$ telescope around the ring, so

```math
\langle S\rangle=\langle t^3+12tz^2\rangle-\kappa\mu_0. \tag{11}
```

**Lemma 1.** $`S_i\ge F(p,t,A)`$, where

```math
F(p,t,A)=4U^3-(6A+\kappa)U+\frac{3A^2}H-UW+\frac{AW}H-E,\quad W=\frac{t\,h(p)+p\,h(t)}{p+t},\quad E=\frac{(h(p)-h(t))^2}{24(p+t)} .
```

*Proof.* Put $`z=y+\Delta`$ and complete the square in $`y`$:

```math
6(py^2+tz^2)-zh(t)+yh(p)=6(p+t)\Big(y+\frac{12t\Delta+h(p)-h(t)}{12(p+t)}\Big)^2+3H\Delta^2-\Delta W-E .
```

Drop the square. Use $`\frac12(p^3+t^3)=4U^3-3U^2H`$ and $`\Delta=U-A/H`$. Then $`\frac12(p^3+t^3)+3H\Delta^2=4U^3-6AU+3A^2/H`$. $`\square`$

$`F`$ is symmetric in $`p,t`$. The rest of the work is the next proposition. Write $`\varepsilon=\theta-1`$ and

```math
m_b=-1\ \text{(A)},\quad m_b=b^3-\kappa b\ \text{(B)},\qquad c_0=\tfrac14\ \text{(A)},\quad c_0=\tfrac{7-6b}{16}\ \text{(B)}.
```

**Proposition 2.** For all $`p,t\gt 0`$ and all $`\theta`$ in the range (10),

```math
\begin{aligned}F(p,t,\theta)&\ge 1-\kappa+h_1\varepsilon+c_0\varepsilon^2&&\text{(slow site)},\\
F(p,t,\theta b^2)&\ge m_b-h_1\varepsilon-c_0\varepsilon^2&&\text{(fast site)}.\end{aligned}
```

The two $`\varepsilon`$ terms cancel when the inequalities are added. At $`\varepsilon=0`$ equality holds for $`p=t=1`$ (slow), for $`p+t=1`$, $`pt=b^2`$ (fast, A) and for $`p=t=b`$ (fast, B).

**Certificates.** Some steps below end in a statement "polynomial $`P\ge0`$ on a box". Each is proved by exact Bernstein subdivision. The box is cut into sub-boxes listed in `certificate.json`, and on each sub-box all Bernstein coefficients are integers $`\ge0`$ after a positive rescaling.
A polynomial lies in the convex hull of its Bernstein coefficients, so it is $`\ge0`$ there. `verify.py` rebuilds every polynomial from the definition of $`F`$ and replays the subdivision in integer arithmetic. The labels A1, A2, and so on are the labels it prints.
Where $`P`$ vanishes to second order on $`\{v=v_0,\theta=1\}`$ we write $`P=\alpha(v-v_0)^2+2\gamma(v-v_0)\varepsilon+\beta\varepsilon^2`$ with polynomial $`\alpha,\beta,\gamma`$, and certify $`\alpha\ge0`$, $`\beta\ge0`$ and $`\alpha\beta-\gamma^2\ge0`$. We call this the *form test*.
The polynomial steps done by hand below (the final square of A4, the range $`p\ge2q`$ in A5, the signs of $`G'`$ in section 6, and the positivity of $`m_1`$, $`Y`$ and $`\alpha_0`$) are certified in the same way under labels that start with H. The limits in sections 1, 2, 7, 8 and 9 are not machine checked. They rest on the written argument.

Let $`\tau`$ denote the right side in Proposition 2 for the site type under study.

## 4. Region I: $`p,t\le1`$

Here $`h(t)=\alpha_0+\beta_0t+\frac92t^2`$ with $`(\alpha_0,\beta_0)=(\frac32b^2,-\frac92)`$ in A and $`(-\frac32+\frac92b-\frac32b^2,\,-3(1+b))`$ in B. Note $`\alpha_0\ge0`$ in both cases.
Since $`pt=UH`$ and $`(p-t)^2=4U(U-H)`$, substitution gives

```math
F=\Phi_0(U)+Y(U)\,H+\frac{X}{H},\qquad X=3A^2+\alpha_0A\ge0,\tag{12}
```

```math
\Phi_0=4U^3-(6A+\kappa+\alpha_0-\tfrac92A)U+\beta_0A-\tfrac1{12}U(\beta_0+9U)^2,\qquad Y=-\beta_0U-\tfrac92U^2+\tfrac1{12}(\beta_0+9U)^2 .
```

In A, $`Y=\frac98+\frac94(U-\frac12)^2`$. In B, $`Y=\frac94(U-\frac{1+b}3)^2+\frac12(1+b)^2`$. So $`Y\gt 0`$. In region I we have $`0\lt H\le U\le1`$.

**Lemma 3.** Put $`N=U(\Phi_0+YU+X/U-\tau)`$. If $`U^2Y\le X`$ then $`U(F-\tau)\ge N`$. If $`U^2Y\gt X`$ then $`U(F-\tau)\ge N-\dfrac{(U^2Y-X)^2}{U^2Y+3X}`$.

*Proof.* The function $`H\mapsto YH+X/H`$ decreases on $`(0,\sqrt{X/Y}\,]`$. In the first case this interval contains $`(0,U]`$, so the minimum is at $`H=U`$.
In the second case $`YH+X/H\ge2\sqrt{XY}`$, and

```math
U\big(YU+X/U-2\sqrt{XY}\big)=(U\sqrt Y-\sqrt X)^2=\frac{(U^2Y-X)^2}{(U\sqrt Y+\sqrt X)^2}\le\frac{(U^2Y-X)^2}{U^2Y+3X},
```

since $`2U\sqrt{XY}\ge2X`$ in this case. $`\square`$

So in region I it is enough that at every point one of these holds: (i) $`N\ge0`$ and $`X-U^2Y\ge0`$, or (ii) $`N(U^2Y+3X)-(U^2Y-X)^2\ge0`$.

**Slow, A (label A1).** For fixed $`p,t,\theta`$ both sides of the slow inequality are affine in $`q=b^2`$. Indeed $`\kappa`$ and $`h`$ are affine in $`q`$, $`h(p)-h(t)`$ does not contain $`q`$, and $`A=\theta`$. So $`q=0`$ and $`q=\frac14`$ suffice.
For each of these the certificate covers $`(U,\theta)\in[0,1]\times[0,\frac94]`$ by (i) and (ii), with the form test for $`N`$ at $`U=1`$ together with $`X-U^2Y\ge0`$ on the corner box $`[\frac78,1]\times[\frac{63}{64},\frac98]`$.

**Slow, B (label B1).** The same on $`(b,U,\theta)\in[\frac12,1]\times[0,1]\times[0,1]`$, with the form test at $`U=1`$ on the corner box $`U\ge\frac78`$, $`\theta\ge\frac{15}{16}`$.

**Fast, A (by hand, label A4).** Here $`A=\theta q`$ and $`X=q^2\theta(3\theta+\frac32)`$. Put $`\nu=U-\frac12`$. By (12) and $`YH+X/H\ge2\sqrt{XY}`$,

```math
F+1\ge\nu^2(4-\tfrac{11}4U)+q\Big[-\tfrac32\varepsilon U-\tfrac92\theta+2\sqrt{\theta(3\theta+\tfrac32)Y}\Big].
```

Since $`Y\ge\frac98`$, $`2\sqrt{\theta(3\theta+\frac32)Y}\ge\sqrt{\frac{27}2\theta^2+\frac{27}4\theta}`$. We claim

```math
\sqrt{\tfrac{27}2\theta^2+\tfrac{27}4\theta}\ \ge\ \tfrac{21}4\theta-\tfrac34\theta^2\qquad(0\lt \theta\le\tfrac94).
```

The right side is positive. After squaring and dividing by $`\frac9{16}\theta`$ the claim is $`12-25\theta+14\theta^2-\theta^3=(1-\theta)^2(12-\theta)\ge0`$. True.
Also $`\frac{21}4\theta-\frac34\theta^2-\frac92\theta-\frac34\varepsilon=-\frac32\varepsilon-\frac34\varepsilon^2`$. With $`-\frac32\varepsilon U=-\frac34\varepsilon-\frac32\varepsilon\nu`$ and $`4-\frac{11}4U\ge\frac54`$,

```math
F+1\ \ge\ \tfrac54\nu^2-\tfrac32q\varepsilon\nu-\tfrac32q\varepsilon-\tfrac34q\varepsilon^2\ \ge\ -\tfrac32q\varepsilon-\big(\tfrac34q+\tfrac9{20}q^2\big)\varepsilon^2 .
```

For $`q\le\frac14`$ the bracket is at most $`\frac3{16}+\frac9{320}\lt \frac14`$. This is the fast inequality, because $`h_1=\frac32q`$.

**Fast, B (label B4).** The certificate covers $`(b,U,\theta)\in[\frac12,1]\times[0,1]^2`$ by (i), (ii) and two form tests at $`U=b`$.
The first is the form test for $`N`$ together with $`X-U^2Y\ge0`$. The second is the form test for $`N(U^2Y+3X)-(U^2Y-X+g)^2`$ with $`g=\frac94b^2(2b-1)\ge0`$, which is the value of $`X-U^2Y`$ at $`U=b`$, $`\theta=1`$.
The second test suffices. It gives $`N\ge0`$, which is enough if $`U^2Y\le X`$. If $`U^2Y\gt X`$ then $`(U^2Y-X+g)^2\ge(U^2Y-X)^2`$, which gives (ii).

This proves Proposition 2 in region I.

## 5. Region II: $`p\le1\le t`$

By symmetry this also covers $`t\le1\le p`$. Now $`h(t)=h_1`$. Put $`X_1=3A^2+h_1A`$. Fix $`p`$ and $`A`$ and let $`f(t)=F(p,t,A)`$ for $`t\ge1`$.

**Lemma 4.** Put $`E_2(p)=\dfrac{(h(p)-h_1)^2}{12(1+p)^3}`$. Then $`f`$ is convex on $`[1,\infty)`$ and $`f''\ge m_1:=3p+3-E_2(p)\gt 0`$ there. If the site is slow and $`\theta\ge\frac9{10}`$, then $`f''\ge m_2:=3p+4.99-E_2(p)`$.

*Proof.* The terms $`-(6A+\kappa)U`$ and $`UW=\frac12(t\,h(p)+p\,h_1)`$ are affine in $`t`$. Also $`\frac{AW}H=\frac A2\big(\frac{h(p)}p+\frac{h_1}t\big)`$ and $`\frac{3A^2}H=\frac{3A^2}2\big(\frac1p+\frac1t\big)`$. So

```math
f''(t)=3(p+t)+\frac{X_1}{t^3}-\frac{(h(p)-h_1)^2}{12(p+t)^3}.
```

The last fraction is at most $`E_2(p)`$ for $`t\ge1`$, and $`X_1\ge0`$, so $`f''\ge m_1`$. In A, $`h(p)-h_1=-\frac92p(1-p)`$. In B, $`h(p)-h_1=-(1-p)(\frac92p+\frac32-3b)`$, whose modulus is at most $`\frac32`$ (see below). In A the modulus is at most $`\frac98`$. So $`E_2\le\frac{9/4}{12}\lt 1`$ and $`m_1\gt 0`$.
For a slow site $`X_1\ge3\theta^2\ge2.43`$ when $`\theta\ge\frac9{10}`$. By the inequality of the means $`3t+X_1t^{-3}\ge4X_1^{1/4}\ge4.99`$, since $`(4.99/4)^4\lt 2.43`$. This gives $`m_2`$.
For the bound $`\frac32`$ in B, the factor $`\frac92p+\frac32-3b`$ lies between $`\frac92p-\frac32`$ and $`\frac92p`$. Its modulus is at most $`\max(\frac32,\frac92p)`$, and $`(1-p)\frac32\le\frac32`$, $`(1-p)\frac92p\le\frac98`$. $`\square`$

**Lemma 5.** For $`t_0\ge1`$ and a constant $`m\gt 0`$ with $`f''\ge m`$ on $`[1,\infty)`$, $`f(t)\ge f(t_0)-f'(t_0)^2/(2m)`$ for all $`t\ge1`$. If $`f'(1)\ge0`$ then $`f(t)\ge f(1)`$ for all $`t\ge1`$. (At $`t=1`$ the right derivative is meant.)

*Proof.* Taylor's formula gives $`f(t)\ge f(t_0)+f'(t_0)(t-t_0)+\frac m2(t-t_0)^2`$. Minimise over $`t-t_0`$. The second statement is convexity. $`\square`$

The value $`f(1)=F(p,1,A)`$ belongs to region I, where the proposition is proved. Hence if $`f'(1)\ge0`$ we are done. Explicitly,

```math
f'(1)=\tfrac32(1+p)^2-\tfrac12(6A+\kappa+h(p))-\tfrac12(3A^2+h_1A)+\frac{(h(p)-h_1)^2}{24(1+p)^2}. \tag{13}
```

This decreases in $`A`$. The polynomial statements below are multiplied by positive powers of $`p`$, $`1+p`$, $`t_0`$, $`p+t_0`$.

**Slow, A (label A2).** By affinity in $`q`$ again $`q\in\{0,\frac14\}`$ suffices.
- For $`\theta\le\frac9{10}`$ each point satisfies $`f(1)\ge\tau`$ and $`f'(1)\ge0`$, or $`2m_1(f(1)-\tau)-f'(1)^2\ge0`$.
- For $`\frac9{10}\le\theta\le1`$ the same holds with $`m_2`$. The form test at $`p=1`$ is used on $`[\frac{15}{16},1]\times[\frac{39}{40},1]`$.
- For $`1\le\theta\le\frac94`$ take $`t_0=1+\frac35\varepsilon\ge1`$. Then $`2m_2(f(t_0)-\tau)-f'(t_0)^2\ge0`$ on the whole box.

**Slow, B (label B2).** The first two items hold on $`b\in[\frac12,1]`$, with the same corner box.

**Fast, A (label A5).** Here $`A=\theta q`$. First let $`p\ge2q`$. In (13) the last term is $`\ge0`$, and $`h(p)=h_1-\frac92p(1-p)`$, $`\kappa+h_1=3-\frac32q`$. So

```math
f'(1)\ge\tfrac{21}4p-\tfrac34p^2+\tfrac34q-3\theta q-\tfrac12\big(3\theta^2q^2+\tfrac32\theta q^2\big)\ge\tfrac92p+\tfrac34q-6.75q-9.29q^2 .
```

With $`q\le\frac14`$ this is at least $`\frac92p-8.33q`$, which is positive for $`p\ge2q`$. So this range is done.
Now let $`p=qr`$ with $`0\lt r\le2`$. Since $`q\le\frac14`$, it is enough to prove the bound with $`\tau'=-1-\frac32q\varepsilon-q\varepsilon^2\ge\tau`$. Then $`f'(1)`$ and $`2m_1(f(1)-\tau')-f'(1)^2`$ are divisible by $`q`$.
The certificate shows on $`(r,q,\theta)\in[0,2]\times[0,\frac14]\times[0,\frac94]`$ that $`f'(1)/q\ge0`$ or $`(2m_1(f(1)-\tau')-f'(1)^2)/q\ge0`$, after clearing denominators.

**Fast, B (label B5).** Put $`\eta=1-b`$ and $`\xi=1-p`$.
- $`b\le\frac45`$. At each point $`f'(1)\ge0`$ or $`2m_1(f(1)-\tau)-f'(1)^2\ge0`$.
- $`b\ge\frac45`$ and $`\xi\le2\eta`$. Put $`\xi=2\eta s`$, $`s\in[0,1]`$. The certificate shows $`f'(1)\ge0`$ at $`\theta=1`$ (after division by $`\eta`$). By monotonicity in $`A`$ this holds for all $`\theta\le1`$.
- $`b\ge\frac45`$ and $`\xi\ge2\eta`$. Put $`\eta=\xi s`$, $`s\in[0,\frac12]`$. If $`f'(1)\lt 0`$ then $`f'(1)^2\le g_1^2`$, where $`g_1`$ is the value of $`f'(1)`$ at $`\theta=1`$, because $`g_1\le f'(1)\lt 0`$. So it is enough that $`f'(1)\ge0`$, or $`2m_1(f(1)-\tau)-f'(1)^2\ge0`$, or $`2m_1(f(1)-\tau)-g_1^2\ge0`$. The last two are also certified by the form test at $`\xi=0`$. Boxes with $`\xi s\ge\frac15`$ belong to $`b\le\frac45`$ and are skipped.

This proves Proposition 2 in region II.

## 6. Region III: $`p,t\ge1`$

Here $`W=h_1`$, $`E=0`$ and $`H\le U`$, so

```math
F\ge G(U):=4U^3-(6A+\kappa+h_1)U+\frac{3A^2+h_1A}U,\qquad U\ge1,
```

with $`G`$ convex and $`G(1)=F(1,1,A)`$, which is covered by region I. If $`G'(1)\ge0`$ we are done. We have $`G'(1)=12-6A-\kappa-h_1-3A^2-h_1A`$, which decreases in $`A`$.
- Slow site, $`\theta\le1`$. $`G'(1)\ge12-9-\kappa-2h_1=0`$, because $`h_1=(3-\kappa)/2`$.
- Fast site, B. $`A=\theta b^2\le1`$, so $`G'(1)\ge0`$ by the same computation.
- Fast site, A. $`A\le\frac9{16}`$, $`\kappa+h_1\le3`$, $`h_1\le\frac38`$. So $`G'(1)\ge12-3.375-3-0.95-0.22\gt 0`$.
- Slow site, A, $`1\le\theta\le\frac94`$ (label A3). Again $`q\in\{0,\frac14\}`$ suffices. The certificate shows $`U(G(U)-\tau)\ge0`$ for $`U\in[1,2]`$, with the form test at $`U=1`$ on $`[1,\frac54]\times[1,\frac{37}{32}]`$. For $`U\ge2`$, $`G'(U)\ge48-13.5-3-\frac14(15.19+0.85)\gt 0`$, so $`G(U)\ge G(2)\ge\tau`$.

Proposition 2 is proved. $`\square`$

## 7. Replacing $`A_i`$ by $`\theta a_i^2`$

At site $`i`$ the true value is $`A=D H=\theta a_i^2(1+\rho_i)`$. Put $`\bar A=\theta a_i^2\le\frac94`$. For $`\rho\le\frac12`$ we have $`\bar A/H\le2D`$ and

```math
|F(p,t,A)-F(p,t,\bar A)|\le|\rho_i|\Big(6\bar AU+\frac{3\bar A(2+|\rho_i|)\bar A}{H}+\frac{|W|\bar A}H\Big)\le K\rho\,(U+D),
```

with $`K`$ depending only on $`b`$, because $`|W|\le\sup|h|`$. The average of $`U+D`$ is $`2\mu_0`$. So the average change is at most $`2K\mu_0\rho\to0`$. This holds even when some widths or $`\theta`$ tend to zero.

## 8. The lower bound

By (11), Lemma 1, section 7 and Proposition 2, with half of the sites of each type,

```math
\langle t^3+12tz^2\rangle-\kappa\mu_0\ \ge\ \tfrac12(1-\kappa+m_b)-o(1).
```

The $`\varepsilon`$ terms have cancelled. In both cases $`\frac12(1-\kappa+m_b)=B\mu_0^3-\kappa\mu_0`$.
In A both sides equal $`-\frac32(1-b^2)`$. In B, $`B\mu_0^3=\frac12(1+b^3)`$ and $`\kappa\mu_0=\frac12\kappa(1+b)`$. So $`\langle t^3+12tz^2\rangle\ge B\mu_0^3-o(1)`$, that is

```math
\liminf\frac{6(1-Q)}{s^2}=\liminf\mathcal J\ge B(R)
```

along every sequence of rings and modes with bounded $`6(1-Q)/s^2`$.

To pass to $`C(R)`$, suppose $`C(R)\lt \infty`$ (otherwise there is nothing to prove). Take even $`n\to\infty`$ along which $`6(1-Q_n)/s^2\to C(R)`$. Then $`Q_n\to1`$, so nonreal eigenvalues exist, and we can choose a generator and a mode with $`Q\ge Q_n-s^3`$. Its cost has the same limit. Hence $`C(R)\ge B(R)`$. $`\square`$

## 9. The upper bound

**Cells.** Let a cell be a cyclic list of $`m`$ sites with $`a_i\in\{1,b\}`$, half of each, and edge widths $`t_i\gt 0`$ of mean $`1`$. With $`U_i^*,H_i`$ as before put $`D_i=C_0a_i^2/H_i`$, with $`C_0`$ chosen so that $`\langle D\rangle=1`$. Define $`z_i`$ by $`z_i-z_{i-1}=U_i^*-D_i`$ and $`\langle tz\rangle=0`$. Let $`J=\langle t^3+12tz^2\rangle`$.

**Lemma 6.** $`C(R)\le J`$ for every such cell.

*Proof.* Keep the $`t_i`$. For unknowns $`(\zeta_1,\dots,\zeta_m,c,Q)`$ and small $`\sigma`$ put $`L_i=\sigma(\zeta_i-t_i/2)`$, $`U_i=\sigma(\zeta_i+t_i/2)`$, $`d=c\sigma^2/2`$, and define $`k_i^\pm`$ by (3) with cyclic indices in the cell. Consider the $`m+2`$ equations

```math
k_i^++k_i^-=r_i,\qquad\frac1{\sigma^2}\sum_i\log\frac{\cos L_i}{\cos U_i}=0,\qquad\frac1{m\sigma}\sum_i\log\frac{1+Q\tan U_i}{1+Q\tan L_i}=1 .
```

*Analytic extension to $`\sigma=0`$.* Put $`D_i(\zeta)=U_i^*-\zeta_i+\zeta_{i-1}`$. Then $`\delta_i=U_{i-1}-L_i=\sigma D_i(\zeta)`$ and $`\theta_i=\sigma t_i`$. We work near the point $`(\zeta,c,Q)=(z,C_0,1)`$, where $`D_i(\zeta)=D_i\gt 0`$.
- Write $`\sin x=x\,S(x)`$ with $`S`$ entire and $`S(0)=1`$. The factor $`\sigma^2`$ in $`d=c\sigma^2/2`$ cancels the two zeros of the sines in (3), and

```math
k_i^+=\frac c2\cdot\frac{\cos U_i\,(\cos U_{i-1}+Q\sin U_{i-1})}{t_iD_i(\zeta)\,S(\sigma t_i)\,S(\sigma D_i(\zeta))},\qquad
k_i^-=\frac c2\cdot\frac{\cos L_{i-1}\,(\cos L_i+Q\sin L_i)}{t_{i-1}D_i(\zeta)\,S(\sigma t_{i-1})\,S(\sigma D_i(\zeta))}.
```

The denominators do not vanish near $`\sigma=0`$, so both rates are real analytic in $`(\sigma,\zeta,c,Q)`$ there. At $`\sigma=0`$ their sum is $`\frac c{2D_i(\zeta)}\big(\frac1{t_i}+\frac1{t_{i-1}}\big)=\frac c{D_i(\zeta)H_i}`$.
- The function $`\log\cos y`$ is analytic near $`0`$ with a double zero there. So $`\log\cos y=y^2g(y)`$ with $`g`$ analytic and $`g(0)=-\frac12`$. Hence

```math
\frac1{\sigma^2}\log\frac{\cos L_i}{\cos U_i}=(\zeta_i-\tfrac{t_i}2)^2g(L_i)-(\zeta_i+\tfrac{t_i}2)^2g(U_i),
```

which is analytic and equals $`t_i\zeta_i`$ at $`\sigma=0`$.
- The function $`\log(1+Q\tan y)`$ is analytic in $`(y,Q)`$ near $`(0,1)`$ and vanishes at $`y=0`$. So it equals $`y\,\psi(y,Q)`$ with $`\psi`$ analytic and $`\psi(0,Q)=Q`$. Hence

```math
\frac1\sigma\log\frac{1+Q\tan U_i}{1+Q\tan L_i}=(\zeta_i+\tfrac{t_i}2)\psi(U_i,Q)-(\zeta_i-\tfrac{t_i}2)\psi(L_i,Q),
```

which is analytic and equals $`Qt_i`$ at $`\sigma=0`$.

So the system extends analytically to $`\sigma=0`$. There it reads $`c/(D_i(\zeta)H_i)=r_i`$, then $`\sum t_i\zeta_i=0`$, then $`Q\langle t\rangle=Q=1`$. The point $`(z,C_0,1)`$ solves it, because $`D_i=C_0a_i^2/H_i`$.

*Invertible derivative.* Let $`(\dot\zeta,\dot c,\dot Q)`$ be in the kernel of the derivative in $`(\zeta,c,Q)`$ at $`\sigma=0`$. The logarithmic derivative of the exit equations gives $`\dot D_i/D_i=\dot c/C_0`$, that is $`-\dot\zeta_i+\dot\zeta_{i-1}=\dot c\,a_i^2/H_i`$. Summing over the cell gives $`\dot c=0`$. Then all $`\dot\zeta_i`$ are equal, and $`\sum t_i\dot\zeta_i=0`$ makes them zero. The last equation gives $`\dot Q=0`$. The derivative is a square matrix, so it is invertible.
By the implicit function theorem there is a solution for all small $`\sigma\gt 0`$, and it tends to $`(z,C_0,1)`$. For small $`\sigma`$ the two expressions above are close to $`\frac{C_0}{2t_iD_i}`$ and $`\frac{C_0}{2t_{i-1}D_i}`$, so all rates are positive. Also $`0\lt \theta_i,\delta_i\lt \pi`$ and all $`L_i,U_i`$ lie in $`(-\frac\pi2,\frac\pi2)`$.

*The ring.* Take $`\sigma=2\pi/(m\ell)`$ and repeat the cell $`\ell`$ times. This is a ring with $`n=m\ell`$ and $`s=\sigma`$, with the right exit rates. The second equation gives $`\sum l_i=0`$ and $`\sum\theta_i=\ell\sigma m=2\pi`$, so the ratios $`e^{l_i+i\theta_i}`$ define a periodic vector. Reversing the algebra of section 1 shows that it is an eigenvector with eigenvalue $`d(-1+iQ)`$. By (3) and $`\sum l_i=0`$ the affinity is $`\sum_i\log\frac{1+Q\tan U_i}{1+Q\tan L_i}=\ell m\sigma=2\pi`$.
All angles are $`O(\sigma)`$ at fixed $`m`$, so (4) and (6) give $`6(1-Q)/s^2\to J`$ as $`\ell\to\infty`$. $`\square`$

**The cell.** Let $`k`$ be even. Take $`k`$ slow sites, then $`k`$ fast sites. Before normalisation use $`D_i=a_i^2/H_i`$. Put $`v=\max(b,\frac12)`$, $`P=v+\sqrt{v^2-b^2}`$, $`T=b^2/P`$, so $`PT=b^2`$ and $`P+T=2v`$. The $`k-1`$ edges inside the slow run have width $`1`$. The $`k-1`$ edges inside the fast run have widths $`T,P,T,\dots,T`$. The two interface edges have width

```math
w_0=\tfrac14\Big(P-T+\sqrt{(P-T)^2+8(1+b^2)}\Big).
```

At an inner slow site $`U^*=D=1`$. At an inner fast site $`U^*=D=v`$. A site with neighbours $`x,x'`$ has $`U^*-D=\frac12(x+x'-a^2/x-a^2/x')`$.
At the slow end this is $`\frac12(w_0-1/w_0)=:\zeta`$. At the fast end it is $`\frac12(w_0+T-b^2/w_0-P)`$. Their sum is zero by the choice of $`w_0`$, since $`2w_0^2-(P-T)w_0-(1+b^2)=0`$.
So the midpoints are $`0`$ inside both runs, $`\zeta`$ on one interface and $`-\zeta`$ on the other. The increments close up, $`\sum t_iz_i=0`$ and $`\langle U^*\rangle=\langle D\rangle`$. Dividing all lengths by the mean width $`\bar t`$ gives an admissible cell. As $`k\to\infty`$ the two interfaces do not contribute, and

```math
\bar t\to\tfrac12(1+v),\qquad J\to\frac{\frac12\big(1+\frac12(P^3+T^3)\big)}{\bar t^{\,3}}=\frac{4(1+4v^3-3b^2v)}{(1+v)^3}=B(R).
```

For $`v=b`$ this is the first branch. For $`v=\frac12`$ the numerator is $`6(1-b^2)`$ and the denominator $`\frac{27}8`$, which gives $`\frac{16}9(1-b^2)`$. Lemma 6 gives $`C(R)\le J`$ for each even $`k`$, and $`k\to\infty`$ gives $`C(R)\le B(R)`$.

These rings have only the sizes $`n=2k\ell`$ with $`k`$ even and $`\ell`$ large. That is enough here. $`C(R)`$ is a liminf over even $`n`$, so a bound along any sequence of even sizes tending to infinity bounds $`C(R)`$ from above. With section 8, $`C(R)=B(R)`$ for every $`R\gt 1`$. $`\blacksquare`$

## 10. What is not claimed

The theorem concerns the liminf in the question. We do not claim that the ordinary limit exists over all even $`n`$, and we give no explicit error term at finite $`n`$.
At small $`n`$ the best cost can lie below $`B(R)`$. For example the search in `runs/` finds about $`1.546`$ at $`R=9`$, $`n=12`$, rising to about $`1.580`$ at $`n=80`$. This does not conflict with a statement about the limit.
