# The sharp exponential rate of the largest reverse power through a wide strip

## 0. Statement

Let $`0\lt \theta_0\lt \pi/2`$ and $`c_0=\cos\theta_0`$. The aperture cone is $`|u|\le a=\sin\theta_0`$. The question is the case $`\theta_0=\pi/3`$. Put

```math
c=c_0/3,\qquad \theta_c=\arccos c,\qquad
\Lambda(\theta_0)=2\int_{\theta_0}^{\theta_c}\frac{(\cos t-c)^{3/2}}{(c_0-\cos t)^{1/2}}\,dt .\tag{0.1}
```

$`B(L)`$ is the largest reverse fraction defined in the problem.

**Theorem.** For every $`\kappa\lt \Lambda(\theta_0)`$ there is $`C`$ with $`B(L)\le Ce^{-\kappa L}`$ for all $`L\ge1`$. For every $`\kappa\gt \Lambda(\theta_0)`$ there is $`L_0`$ with $`B(L)\ge e^{-\kappa L}`$ for all $`L\ge L_0`$. Hence $`\lim_{L\to\infty}-L^{-1}\log B(L)`$ exists and equals $`\Lambda(\theta_0)`$. Moreover

```math
\Lambda(\theta_0)=4(c_0-c)^2\int_0^{\pi/2}\frac{\sin^4\psi\,d\psi}{\sqrt{1-(c+(c_0-c)\sin^2\psi)^2}},\qquad
\frac{\pi}{3}c_0^2\lt \Lambda(\theta_0)\lt \frac{\pi}{3}\frac{c_0^2}{\sin\theta_0},\tag{0.2}
```

and $`0.2933631298739432642\lt \Lambda(\pi/3)\lt 0.2933631298739432643`$.

The upper bound on $`B`$ uses an explicit analytic contraction (Section 4). The lower bound uses an explicit trial beam (Section 5). Section 2 has the two lemmas that turn these objects into bounds. Section 3 has the common functions.

**What is taken from earlier work.** The angular kernel, the projection formula and the contraction principle (Lemmas 1 and 2 below) are in the proposers' note (X. Zhang and Z. Cui, Sections 1 and 2). We prove them again for completeness. Lemma 3 and everything after it is new here as far as our search shows.

**Notation.** $`\mathbb T=\mathbb R/2\pi\mathbb Z`$ with measure $`dt`$, $`\|\cdot\|`$ is the norm of $`L^2(\mathbb T)`$, and $`\langle f,g\rangle=\int f\bar g`$. We write $`z=e^{it}`$. The upper half-plane $`\operatorname{Im}t\gt 0`$ modulo $`2\pi`$ is the punctured unit disc $`0\lt |z|\lt 1`$, and $`z=0`$ corresponds to $`\operatorname{Im}t=+\infty`$. $`\mathbb D`$ is the open unit disc. A function of $`t`$ that is $`2\pi`$-periodic is also regarded as a function of $`z`$. Put

```math
e(t)=e^{iL\sin t},\qquad \varphi=e^2=e^{2iL\sin t}=e^{L(z-1/z)},\qquad I=[-\theta_0,\theta_0].
```

$`|\varphi|=1`$ on $`\mathbb T`$. Constants $`C`$, $`a\gt 0`$ may depend on $`\theta_0`$ and on the auxiliary parameters $`s,\eta`$ but never on $`L`$.

## 1. The kernel

With $`u=\sin t`$ and $`f(t)=\cos t\,A(\sin t)`$ we get $`\int w|A|^2du=\int_I|f|^2dt`$. Integrating $`j=\tfrac12(\bar ED+E\bar D)`$ over $`[-L,L]`$ gives the kernel

```math
K(t,s)=\frac{(\cos t+\cos s)\,\sin(L(\sin t-\sin s))}{2\pi(\sin t-\sin s)}=\frac1{2\pi}\cot\frac{t-s}2\,\sin(L(\sin t-\sin s)),
```

because $`\int_{-L}^Le^{i(u-v)x}dx=2\sin(L(u-v))/(u-v)`$, the factor $`\frac12(w(u)+w(v))/(2\pi)`$ comes from the Hermitian part, and $`\sin t-\sin s=2\cos\frac{t+s}2\sin\frac{t-s}2`$, $`\cos t+\cos s=2\cos\frac{t+s}2\cos\frac{t-s}2`$. So

```math
B(L)=\sup\{-\langle f,Kf\rangle:\ f\in L^2(I),\ \|f\|=1\}.\tag{1.1}
```

Functions in $`L^2(I)`$ are extended by $`0`$ to $`\mathbb T`$.

**Lemma 1.** Let $`P_0`$ and $`P_1`$ be the orthogonal projections of $`L^2(\mathbb T)`$ onto the closed spans of $`\{e^{int}:n\ge0\}`$ and $`\{e^{int}:n\ge1\}`$. For $`f\in L^2(\mathbb T)`$ and $`k=ef`$,

```math
\langle f,Kf\rangle=\tfrac12\sum_{R\in\{P_0,P_1\}}\big(\|Rk\|^2-\|R(\bar\varphi k)\|^2\big).
```

*Proof.* Let $`\Pi=\frac12(P_0+P_1)`$. For $`\frac14\le\rho\lt 1`$ let $`\Pi_\rho`$ multiply the $`n`$-th mode by $`\rho^n`$ for $`n\ge1`$, by $`\frac12`$ for $`n=0`$ and by $`0`$ for $`n\lt 0`$. Its kernel is $`\frac1{2\pi}h_\rho(t-s)`$ with $`h_\rho(\tau)=\frac12+\sum_{n\ge1}\rho^ne^{in\tau}=\frac{1+\rho e^{i\tau}}{2(1-\rho e^{i\tau})}`$. The operator $`\bar e\,\Pi_\rho e-e\,\Pi_\rho\bar e`$ has kernel $`\frac1{2\pi}h_\rho(t-s)(-2i)\sin(L(\sin t-\sin s))`$. Since $`|1-\rho e^{i\tau}|^2=(1-\rho)^2+4\rho\sin^2(\tau/2)\ge\sin^2(\tau/2)`$ and $`|\sin t-\sin s|\le2|\sin\frac{t-s}2|`$, this kernel is bounded by $`2L/\pi`$ for all $`\rho`$. As $`\rho\to1`$, $`h_\rho(\tau)\to\frac i2\cot\frac\tau2`$ for $`\tau\ne0`$, so the kernel tends to $`K(t,s)`$ off the diagonal. Dominated convergence on one side and strong convergence $`\Pi_\rho\to\Pi`$ on the other give $`\langle f,Kf\rangle=\langle ef,\Pi ef\rangle-\langle\bar ef,\Pi\bar ef\rangle`$. Finally $`\bar ef=\bar\varphi k`$. $`\square`$

## 2. Two lemmas for bounds

**Lemma 2 (upper bound).** Let $`m`$ be analytic in $`\mathbb D`$ with $`|m|\le1`$, and suppose its boundary values satisfy $`|\varphi-m|\le\varepsilon`$ on $`I`$. Then $`B(L)\le2\varepsilon+\varepsilon^2`$.

*Proof.* Let $`R`$ be $`P_0`$ or $`P_1`$. Multiplication by $`\bar m`$, whose modes are all $`\le0`$, maps the range of $`1-R`$ into itself. So $`R\bar m=R\bar mR`$. For $`k\in L^2(I)`$,
$`\|R(\bar\varphi k)\|\le\|R\bar mRk\|+\|\overline{(\varphi-m)}k\|\le\|Rk\|+\varepsilon\|k\|`$. Squaring and using $`\|Rk\|\le\|k\|`$ gives $`\|R(\bar\varphi k)\|^2-\|Rk\|^2\le(2\varepsilon+\varepsilon^2)\|k\|^2`$. Average over $`R`$ and use Lemma 1. $`\square`$

**Lemma 3 (lower bound).** Let $`\theta_0\lt t_2\lt \pi`$, $`A=[-t_2,t_2]`$, $`J=A\setminus I`$ and $`A^c=\mathbb T\setminus A`$. Let $`x`$ be bounded and analytic in $`\mathbb D`$ with $`x(0)=0`$, and suppose $`\varphi x^2\ge0`$ almost everywhere on $`J`$. If $`\varphi x-\bar x`$ is not zero almost everywhere on $`I`$, then

```math
B(L)\ \ge\ \frac{-2\operatorname{Re}\int_A\varphi x^2\,dt-3\int_{A^c}|x|^2dt}{\int_I|\varphi x-\bar x|^2dt}.
```

*Proof.* Put $`k=(\varphi x-\bar x)1_A`$. On $`J`$ we have $`\varphi x^2=|x|^2=x\bar x`$, so $`\varphi x=\bar x`$ there. Hence $`k`$ is supported on $`I`$ and $`f=\bar ek`$ is admissible in (1.1) after normalization. Put $`u=\varphi x1_A`$ and $`d=x1_{A^c}`$, so $`\bar u=\bar\varphi\bar x1_A`$. Let $`R`$ be $`P_0`$ or $`P_1`$. Since $`x(0)=0`$ we have $`Rx=x`$ and $`R\bar x=0`$. Therefore

```math
Rk=Ru-R(\bar x1_A)=Ru+R\bar d,\qquad R(\bar\varphi k)=R(x1_A)-R\bar u=x-Rd-R\bar u .
```

We use $`\langle x,Rv\rangle=\langle x,v\rangle`$. It gives $`\langle x,Rd\rangle=\|d\|^2`$ and $`\langle x,R\bar u\rangle=\int xu=\int_A\varphi x^2=:S`$. Also $`\|x\|^2=\|u\|^2+\|d\|^2`$ because $`|\varphi|=1`$. So

```math
\|R(\bar\varphi k)\|^2=\|u\|^2-\|d\|^2-2\operatorname{Re}S+\|Rd+R\bar u\|^2,\qquad
\|Rk\|^2=\|Ru\|^2+2\operatorname{Re}\langle Ru,\bar d\rangle+\|R\bar d\|^2 .
```

The supports of $`u`$ and $`d`$ are disjoint, so $`\langle u,\bar d\rangle=0`$ and $`\langle Ru,\bar d\rangle=-\langle(1-R)u,\bar d\rangle`$. With $`n=\|(1-R)u\|`$ we have $`\|u\|^2-\|Ru\|^2=n^2`$, and

```math
\|R(\bar\varphi k)\|^2-\|Rk\|^2\ge n^2-2n\|d\|-2\|d\|^2-2\operatorname{Re}S\ge-3\|d\|^2-2\operatorname{Re}S .
```

Average over $`R`$, use Lemma 1, and divide by $`\|f\|^2=\|k\|^2=\int_I|\varphi x-\bar x|^2`$. $`\square`$

## 3. The common functions

Fix $`0\lt c_2\lt c_0`$ and put $`t_2=\arccos c_2`$, so $`\theta_0\lt t_2\lt \pi/2`$. Write $`\zeta=\cos t=\frac12(z+1/z)`$. Let

```math
D(z)=(z^2-2c_0z+1)(z^2-2c_2z+1)=4z^2(\zeta-c_0)(\zeta-c_2),\qquad q(t)=\frac{2z}{\sqrt{D(z)}},\quad \sqrt{D(0)}=1 .
```

The zeros of $`D`$ are $`e^{\pm i\theta_0},e^{\pm it_2}`$, so $`\sqrt D`$ is analytic in $`\mathbb D`$. It is $`q=((\zeta-c_0)(\zeta-c_2))^{-1/2}`$ for a definite branch. $`q`$ is analytic in $`\mathbb D`$ and vanishes at $`z=0`$. Call $`J_\pm`$ the arcs $`\theta_0\lt \pm t\lt t_2`$ and $`J_c`$ the arc $`t_2\lt |t|\le\pi`$.

**(3.1) Boundary values.** $`q=|q|`$ on the interior of $`I`$, $`q=\pm i|q|`$ on $`J_\pm`$, and $`q=-|q|`$ on $`J_c`$. Indeed $`D\gt 0`$ on $`(-1,1)`$ and $`D(1)\gt 0`$, so $`\sqrt{D(1)}\gt 0`$ and $`q(0)\gt 0`$ at $`t=0`$. $`D`$ has no other zeros on the circle, and $`q^2`$ is real there, so $`q`$ keeps a constant value of $`q/|q|`$ on each open arc. Near $`t=\theta_0`$ we have $`\zeta-c_0=-\sin\theta_0\,(t-\theta_0)(1+o(1))`$. Going from the left of $`\theta_0`$ to the right through the upper half-plane, $`\arg(t-\theta_0)`$ falls from $`\pi`$ to $`0`$, so $`\arg q`$ grows by $`\pi/2`$. The same happens at $`t_2`$. The values for negative $`t`$ follow from the symmetry $`q(-\bar t)=\overline{q(t)}`$, which holds because $`D`$ has real coefficients.

**(3.2) Argument formula.** For $`0\lt \operatorname{Re}t\lt \pi`$ and $`\operatorname{Im}t\gt 0`$ we have $`\operatorname{Im}\zeta\lt 0`$. For real $`b`$ let $`\alpha_b=\arg(\zeta-b)\in(-\pi,0)`$. Then $`q=|q|\exp(-\frac i2(\alpha_{c_0}+\alpha_{c_2}))`$. Both sides are continuous branches of the same root on a connected set, and for $`\operatorname{Im}t\to\infty`$ both are $`\zeta^{-1}(1+o(1))`$. For fixed $`\zeta`$, $`\alpha_b`$ is strictly decreasing in $`b`$.

**(3.3) The function $`E`$.** Let $`E(t)=\int_0^tq`$. Since $`q\,dt=q\,dz/(iz)`$ and $`q`$ vanishes at $`z=0`$, $`E`$ is analytic in $`\mathbb D`$. The boundary singularities of $`q`$ are inverse square roots, so $`E`$ is continuous on $`\overline{\mathbb D}`$. Also $`E(-\bar t)=-\overline{E(t)}`$. Put $`x_0=\int_0^{\theta_0}|q|`$ and $`y_0=\int_{\theta_0}^{t_2}|q|`$. By (3.1), $`E`$ is real on $`I`$ with values in $`[-x_0,x_0]`$. On $`J_\pm`$ we have $`E=\pm x_0+iY(|t|)`$ with $`Y`$ increasing from $`0`$ to $`y_0`$. On $`J_c`$ we have $`\operatorname{Im}E=y_0`$, and $`\operatorname{Re}E`$ is monotone from $`x_0`$ at $`t_2`$ to $`0`$ at $`\pi`$ (the symmetry gives the value $`0`$ at $`\pi`$). By the maximum principle for the harmonic function $`\operatorname{Im}E`$ on $`\mathbb D`$, and for $`\operatorname{Re}E`$ on the half disc $`0\lt \operatorname{Re}t\lt \pi`$, whose diameter carries $`\operatorname{Re}E=0`$ by symmetry,

```math
0\lt \operatorname{Im}E\lt y_0\ \text{ in }\mathbb D,\qquad 0\lt \operatorname{Re}E\lt x_0\ \text{ for }0\lt \operatorname{Re}t\lt \pi,\ \operatorname{Im}t\gt 0 .\tag{3.4}
```

**(3.5) The functions $`p`$, $`w`$, $`\mathcal U`$.** Let $`N(\zeta)=\zeta^2-\frac{c_0+c_2}2\zeta+N_0`$ with real $`N_0`$, and $`p=N(\zeta)q`$. Then
$`4z^2N=1-(c_0+c_2)z+O(z^2)`$ and $`\sqrt D=1-(c_0+c_2)z+O(z^2)`$, so $`p=\frac1{2z}(1+O(z^2))`$ and $`\cos t-p=O(z)`$ at $`z=0`$. This is the only place where the linear coefficient of $`N`$ is used. Define $`w`$ by $`\frac{dw}{dt}=2i(\cos t-p)`$. As a function of $`z`$, $`\frac{dw}{dz}=\frac{2(\cos t-p)}z`$ is analytic in $`\mathbb D`$ with real Taylor coefficients. So $`w`$ is analytic in $`\mathbb D`$, continuous on $`\overline{\mathbb D}`$, and real on $`(-1,1)`$ once the additive constant is real. Put

```math
\mathcal U=w-2i\sin t=U+iV,\qquad \frac{d\mathcal U}{dt}=-2ip,\qquad \varphi e^{-Lw}=e^{-L\mathcal U},\qquad \mathcal U(-\bar t)=\overline{\mathcal U(t)} .
```

On $`\mathbb T`$ we have $`U=\operatorname{Re}w`$. On $`I`$ and $`J_c`$, $`p`$ is real and $`U`$ is constant on each. On $`J_+`$, $`p=iN|q|`$, so $`V`$ is a constant $`V_+`$ and $`dU/dt=2N|q|`$. On $`J_-`$, $`V=-V_+`$. In $`\operatorname{Im}t\gt 0`$,

```math
U=\operatorname{Re}w+2\cos(\operatorname{Re}t)\sinh(\operatorname{Im}t),\qquad \tfrac{d}{dy}U(x+iy)=2\operatorname{Re}p(x+iy).\tag{3.6}
```

**(3.7) Phase correction.** Let $`\beta\in[-\pi,\pi]`$ with $`\beta\equiv LV_+\pmod{2\pi}`$. On $`J_\pm`$,

```math
e^{-L\mathcal U}e^{i\beta E/x_0}=e^{-LU}e^{\mp iLV_+}e^{\pm i\beta}e^{-\beta Y/x_0}=e^{-LU}e^{-\beta Y/x_0}\gt 0 .
```

Everywhere in $`\overline{\mathbb D}`$, $`Q^{-1}\le|e^{i\beta E/x_0}|\le Q`$ with $`Q=e^{\pi y_0/x_0}`$.

## 4. Upper bound on $`B`$

Let $`0\lt s\lt c`$ and put

```math
b_1=c+s,\quad b_2=c-\tfrac34s,\quad c_2=c+\tfrac12s,\qquad N(\zeta)=(\zeta-b_1)(\zeta-b_2).
```

Then $`b_2\lt c_2\lt b_1\lt c_0`$, $`c_2\gt 0`$, and $`b_1+b_2=2c+\frac s4=\frac{c_0+c_2}2`$ because $`c_0=3c`$. So Section 3 applies. Let $`t_1=\arccos b_1\in(\theta_0,t_2)`$ and normalize $`w`$ by $`U(t_1)=0`$. Put

```math
\kappa_s=2\int_{\theta_0}^{t_1}\frac{(\cos t-b_1)(\cos t-b_2)}{\sqrt{(c_0-\cos t)(\cos t-c_2)}}dt .
```

**Lemma 4.** $`U=-\kappa_s`$ on $`I`$. For some $`a\gt 0`$, $`U(\tau)\le-a(\tau-t_1)^2`$ for $`\tau\in[0,\pi]`$. Also $`\kappa_s\to\Lambda(\theta_0)`$ as $`s\to0`$.

*Proof.* On $`J_+`$, $`dU/dt=2N|q|`$. Here $`N\gt 0`$ for $`\theta_0\lt t\lt t_1`$, and $`N\lt 0`$ for $`t_1\lt t\lt t_2`$ because there $`b_2\lt c_2\lt \cos t\lt b_1`$. This gives the value on $`I`$ and shows that $`t_1`$ is the only maximum on $`[0,\pi]`$ ($`U`$ is constant on $`J_c`$, equal to $`U(t_2)\lt 0`$). Moreover $`U''(t_1)=-2\sin t_1(b_1-b_2)|q(t_1)|\lt 0`$. Continuity and compactness give $`a`$. For the limit substitute $`v=\cos t`$. On $`b_1\lt v\lt c_0`$ we have $`0\lt v-b_1\lt v-c_2`$, so the integrand is at most $`C(c_0-v)^{-1/2}`$ with $`C`$ independent of $`s`$. It converges pointwise to $`(v-c)^{3/2}(c_0-v)^{-1/2}(1-v^2)^{-1/2}`$. Use dominated convergence. $`\square`$

**Lemma 5.** $`\operatorname{Re}p(t_1+iy)\gt 0`$ for all $`y\gt 0`$. Hence $`U(t_1+iy)`$ increases from $`0`$ to $`+\infty`$, and, with $`a`$ made smaller if necessary, $`U(t_1+iy)\ge ay^2`$ for $`0\le y\le1`$.

*Proof.* On this line $`\zeta=b_1\cosh y-i\sin t_1\sinh y`$ and $`\operatorname{Re}(\zeta-b_1)=b_1(\cosh y-1)\gt 0`$. So $`-\frac\pi2\lt \alpha_{b_1}\lt 0`$. By monotonicity $`\alpha_{b_1}\lt \alpha_{c_2}\lt \alpha_{b_2}\lt 0`$ and $`-\pi\lt \alpha_{c_0}\lt \alpha_{b_1}`$. By (3.2) $`\arg p=\alpha_{b_1}+\alpha_{b_2}-\frac12\alpha_{c_0}-\frac12\alpha_{c_2}`$. From $`\alpha_{c_0}\lt \alpha_{b_1}`$ and $`\alpha_{c_2}\lt \alpha_{b_2}`$ it is larger than $`\frac12(\alpha_{b_1}+\alpha_{b_2})\gt -\frac\pi2`$. From $`\alpha_{c_2}\gt \alpha_{b_1}`$ and $`\alpha_{c_0}\gt -\pi`$ it is smaller than $`\frac12\alpha_{b_1}+\alpha_{b_2}+\frac\pi2\lt \frac\pi2`$. So $`\operatorname{Re}p\gt 0`$, and (3.6) gives monotonicity. $`U\to+\infty`$ by (3.6), because $`\operatorname{Re}w`$ is bounded and $`\cos t_1=b_1\gt 0`$. Near $`t_1`$ the function $`\mathcal U-iV_+`$ is analytic and real on $`J_+`$ with vanishing first derivative, so $`U(t_1+iy)=\frac12|U''(t_1)|y^2+O(y^4)`$. With monotonicity this gives the quadratic bound on $`[0,1]`$. $`\square`$

**Construction.** Put

```math
F=4Q\,e^{-L\mathcal U}e^{i\beta E/x_0},\qquad W=\varphi/F=\tfrac1{4Q}e^{Lw}e^{-i\beta E/x_0}.
```

$`W`$ is analytic in $`\mathbb D`$, continuous and without zeros on $`\overline{\mathbb D}`$. $`F`$ is analytic in $`0\lt |z|\lt 1`$ and continuous up to $`\mathbb T`$. By (3.7) $`F\gt 0`$ on $`J_\pm`$. So $`F(t)=\overline{F(\bar t)}`$ continues $`F`$ analytically through $`J_+`$ (and likewise through $`J_-`$). In particular $`F`$ is analytic near the segments $`\{\pm t_1-iy:0\le y\le1\}`$, which lie outside $`\mathbb D`$. Let $`\Gamma`$ be the path in the $`z`$-plane that comes in along the segment over $`-t_1`$ from $`y=1`$ to $`y=0`$, follows the arc $`-t_1\le t\le t_1`$, and goes out along the segment over $`t_1`$. Define

```math
c(z)=\frac1{2\pi i}\int_\Gamma\frac{F(\xi)\,d\xi}{\xi-z},\qquad m(z)=W(z)\,(c(z)-1),\qquad z\in\mathbb D .
```

$`m`$ is analytic in $`\mathbb D`$ because $`\Gamma`$ does not meet $`\mathbb D`$.

**Boundary values.** Let $`\Sigma`$ be the path made of the same two outer segments joined by the two radii through $`e^{-it_1}`$, $`0`$, $`e^{it_1}`$. On the radii $`t=\pm t_1+iy`$. By Lemma 5 and (3.6), $`F\to0`$ at $`z=0`$ in the closed sector $`\Omega=\{|\operatorname{Re}t|\le t_1\}`$, because $`U\ge\min\operatorname{Re}w+2\cos t_1\sinh y`$ there. Cauchy's formula in $`\Omega\cap\mathbb D`$ gives, with $`c_\Sigma(z)=\frac1{2\pi i}\int_\Sigma\frac{F(\xi)d\xi}{\xi-z}`$,

```math
c=F+c_\Sigma\ \text{ inside }\Omega\cap\mathbb D,\qquad c=c_\Sigma\ \text{ in }\mathbb D\setminus\Omega .
```

So $`m`$ extends continuously to every point of $`\mathbb T`$ other than $`e^{\pm it_1}`$: near the open arc $`|t|\lt t_1`$ use the first formula and $`WF=\varphi`$, near the complementary arc use the definition. Near $`e^{\pm it_1}`$ the function $`F`$ is analytic in a full neighbourhood, so the corner of $`\Gamma`$ can be cut off outside $`\overline{\mathbb D}`$ without changing $`c`$ in $`\mathbb D`$. So $`m`$ is continuous there too. Altogether $`m`$ is continuous on $`\overline{\mathbb D}`$, and for $`\tau\in[0,\pi]`$, $`\tau\ne t_1`$,

```math
m(e^{i\tau})=W(e^{i\tau})\big(c_\Sigma(e^{i\tau})-1\big)+\varphi(e^{i\tau})\,1_{\tau\lt t_1}.\tag{4.1}
```

All functions have the symmetry $`m(\bar z)=\overline{m(z)}`$, so it is enough to bound $`m`$ for $`\tau\in[0,\pi]`$.

**Lemma 6.** Let $`\sigma=t_1-\tau`$ and $`F_1=F(t_1)`$. There are $`C,L_1`$ such that for $`L\ge L_1`$ and all $`\tau\in[0,\pi]\setminus\{t_1\}`$

```math
c_\Sigma(e^{i\tau})=-\operatorname{sgn}(\sigma)\,n(\tau)+\epsilon(\tau),\qquad 0\le n(\tau)\le\tfrac12F_1,\qquad|\epsilon(\tau)|\le CL^{-1/2}.
```

*Proof.* With $`\xi=e^{it}`$ we have $`\frac{d\xi}{\xi-e^{i\tau}}=\frac12\big(\cot\frac{t-\tau}2+i\big)dt`$. The part of $`\Sigma`$ over $`t_1`$ has $`t=t_1+iy`$ with $`y`$ running from $`+\infty`$ to $`-1`$. It contributes

```math
c_+=-\frac1{4\pi}\int_{-1}^\infty F(t_1+iy)\Big(\cot\frac{\sigma+iy}2+i\Big)dy .
```

*Size of $`F`$.* Near $`t_1`$ the functions $`\mathcal U-iV_+`$ and $`-i(E-x_0)`$ are real on $`J_+`$. The first has a critical point at $`t_1`$. So for $`0\le y\le1`$ the numbers $`V(t_1+iy)-V_+`$, $`\operatorname{Re}E(t_1+iy)-x_0`$ and $`\operatorname{Im}E(t_1+iy)-Y(t_1)`$ are bounded by $`Cy^3`$, $`Cy`$ and $`Cy^2`$. (The line $`t_1+i[0,1]`$ is compact and lies in the set where these functions are analytic, so the Taylor bounds at $`y=0`$ extend to $`[0,1]`$ with a larger $`C`$.) With Lemma 5, for large $`L`$ and $`0\le y\le1`$,

```math
|F(t_1+iy)|\le F_1e^{-Lay^2+Cy^2}\le F_1e^{-Lay^2/2},\qquad |\operatorname{Im}F|+(|F|-\operatorname{Re}F)\le C|F|(Ly^3+y).\tag{4.2}
```

Here $`F_1\le4Q^2`$. For $`y\ge1`$, $`|F|\le4Q^2e^{-LU}`$ and $`U(t_1+iy)\ge U(t_1+i)\gt 0`$, so $`\int_1^\infty|F|dy\le4Q^2e^{-(L-1)U(t_1+i)}\int_1^\infty e^{-U}dy=O(e^{-aL})`$ after decreasing $`a`$. The last integral converges by (3.6). Also $`F(t_1-iy)=\overline{F(t_1+iy)}`$. Hence $`\int_{-1}^\infty|F(t_1+iy)|dy=O(L^{-1/2})`$.

*The part over $`-t_1`$.* For $`\tau\in[0,\pi]`$ the distance from $`-t_1-\tau`$ to $`2\pi\mathbb Z`$ is at least $`\min(t_1,\pi-t_1)`$. So the kernel is bounded and this part is $`O(L^{-1/2})`$. The term with $`i`$ in $`c_+`$ is $`O(L^{-1/2})`$, and so is the part with $`y\ge1`$, where the cotangent is bounded by $`\coth\frac12`$.

*The main part.* Pairing $`y`$ with $`-y`$ for $`0\lt y\le1`$ leaves

```math
-\frac1{2\pi}\int_0^1\operatorname{Re}\Big(F(t_1+iy)\cot\frac{\sigma+iy}2\Big)dy,\qquad \cot\frac{\sigma+iy}2=\frac{\sin\sigma-i\sinh y}{\cosh y-\cos\sigma}.
```

The real part is $`\frac{\operatorname{Re}F\sin\sigma+\operatorname{Im}F\sinh y}{\cosh y-\cos\sigma}`$. We have $`\frac{\sinh y}{\cosh y-\cos\sigma}\le\coth\frac y2\le\frac3y`$ on $`(0,1]`$, and $`\frac{|\sin\sigma|}{\cosh y-\cos\sigma}\le\frac1{\sinh y}\le\frac1y`$ (the maximum over $`\sigma`$ is at $`\cos\sigma=1/\cosh y`$). By (4.2), replacing $`\operatorname{Re}F`$ by $`|F|`$ and dropping $`\operatorname{Im}F`$ costs at most $`C\int_0^1|F|(Ly^2+1)dy=O(L^{-1/2})`$. What remains is $`-\operatorname{sgn}(\sigma)n(\tau)`$ with

```math
n(\tau)=\frac1{2\pi}\int_0^1|F(t_1+iy)|\frac{|\sin\sigma|}{\cosh y-\cos\sigma}dy\le\frac{F_1}{2\pi}\int_0^\infty\frac{|\sin\sigma|\,dy}{\cosh y-\cos\sigma}=\frac{F_1}{2\pi}(\pi-|\sigma|)\le\frac{F_1}2 .
```

We used $`|F|\le F_1`$ from (4.2) and $`0\lt |\sigma|\lt \pi`$, which gives $`\operatorname{sgn}(\sin\sigma)=\operatorname{sgn}(\sigma)`$. $`\square`$

**Proposition A.** For every $`s\in(0,c)`$ there are $`C,L_2`$ with $`B(L)\le Ce^{-\kappa_sL}`$ for $`L\ge L_2`$.

*Proof.* Write $`\epsilon_L=CL^{-1/2}`$ for the bound in Lemma 6. Note $`|W|=1/|F|`$ on $`\mathbb T`$. On $`\mathbb T`$ we have $`U\le0`$, so $`|F|\ge4Q\cdot Q^{-1}=4`$. For $`\tau\in[0,\pi]`$, we have $`|\operatorname{Im}E(\tau)-Y(t_1)|\le C|\tau-t_1|`$. Near $`t_1`$ this holds because $`\operatorname{Im}E=Y`$ is smooth inside $`J_+`$. At a fixed positive distance from $`t_1`$ it holds because $`0\le\operatorname{Im}E\le y_0`$ on $`\mathbb T`$. (At $`\theta_0`$ and $`t_2`$ the function $`\operatorname{Im}E`$ is only Hölder continuous of order $`\frac12`$, but these points are at a positive distance from $`t_1`$.) With Lemma 4 this gives

```math
\frac{F_1}{|F(\tau)|}\le e^{-La(\tau-t_1)^2+C|\tau-t_1|}\le e^{C^2/(4aL)}\le1.1\quad\text{for large }L .\tag{4.3}
```

*Case $`t_1\lt \tau\le\pi`$.* By (4.1), $`|m|\le\frac{1+n+\epsilon_L}{|F|}\le\frac{1+\epsilon_L}4+0.55\lt 1`$ for large $`L`$.

*Case $`\theta_0\lt \tau\lt t_1`$.* Here $`F(\tau)\gt 0`$, and (4.1) gives $`m/\varphi=1-X+iX'`$ with $`X=\frac{1+n-\operatorname{Re}\epsilon}{F(\tau)}`$ and $`|X'|\le\frac{\epsilon_L}{F(\tau)}`$. For large $`L`$, $`\frac1{2F(\tau)}\le X\le\frac{1+\epsilon_L}4+0.55\lt 1`$. So $`|m|^2\le1-X+X'^2\le1-\frac1{2F(\tau)}+\frac{\epsilon_L^2}{F(\tau)^2}\le1`$ as soon as $`\epsilon_L^2\le2`$.

*Case $`0\le\tau\le\theta_0`$.* Here $`|F|=4Qe^{\kappa_sL}`$, because $`U=-\kappa_s`$ and $`E`$ is real. So $`|m-\varphi|\le\frac{1+F_1/2+\epsilon_L}{4Q}e^{-\kappa_sL}\le C_1e^{-\kappa_sL}`$.

By continuity and the maximum principle $`|m|\le1+\delta`$ in $`\mathbb D`$ with $`\delta=C_1e^{-\kappa_sL}`$. The function $`\hat m=m/(1+\delta)`$ satisfies $`|\hat m|\le1`$ and $`|\varphi-\hat m|\le\frac{|\varphi-m|+\delta}{1+\delta}\le2\delta`$ on $`I`$. Lemma 2 gives $`B\le4\delta+4\delta^2`$. $`\square`$

Given $`\kappa\lt \Lambda`$, choose $`s`$ with $`\kappa_s\gt \kappa`$ (Lemma 4). For $`1\le L\le L_2`$ use $`B\le1`$, which follows from Lemma 1. This proves the first half of the Theorem.

## 5. Lower bound on $`B`$

Let $`\eta\gt 0`$ and

```math
c_2=c=c_0/3,\quad t_2=\theta_c,\qquad N(\zeta)=(\zeta-c)^2+\eta^2 .
```

The linear coefficient is $`-2c=-\frac{c_0+c}2`$, so Section 3 applies. Normalize $`U=0`$ on $`J_c`$. On $`J_+`$, $`dU/dt=2N|q|\gt 0`$. So $`U\lt 0`$ on $`J_\pm`$ and $`U=-\kappa(\eta)`$ on $`I`$ with

```math
\kappa(\eta)=2\int_{\theta_0}^{\theta_c}\frac{(\cos t-c)^2+\eta^2}{\sqrt{(c_0-\cos t)(\cos t-c)}}dt=\Lambda(\theta_0)+2y_0\eta^2 .
```

**Saddle point.** $`\cos`$ maps the half-strip $`0\lt \operatorname{Re}t\lt \pi`$, $`\operatorname{Im}t\gt 0`$ bijectively onto the lower half-plane. Let $`t_s=x_s+iy_s`$ be the point there with $`\cos t_s=\zeta_s:=c-i\eta`$. Then $`\cos x_s\cosh y_s=c\gt 0`$, so $`\theta_c\lt x_s\lt \pi/2`$, and $`\sin x_s\sinh y_s=\eta`$.

**Lemma 7.** $`\operatorname{Re}p(x_s+iy)\lt 0`$ for $`0\lt y\lt y_s`$ and $`\gt 0`$ for $`y\gt y_s`$. With $`\mu=\frac{d^2}{dy^2}\mathcal U(x_s+iy)|_{y=y_s}`$ we have $`\operatorname{Re}\mu\gt 0`$. Hence $`U`$ on this line starts from $`0`$ at $`y=0`$, has a strict minimum $`U_s=U(t_s)\lt 0`$, is quadratic there, and tends to $`+\infty`$.

*Proof.* We have $`N=(\zeta-\zeta_s)(\zeta-\bar\zeta_s)`$. On the line, $`\operatorname{Re}(\zeta-c)=\cos x_s(\cosh y-\cosh y_s)`$, $`\operatorname{Im}(\zeta-\zeta_s)=-\sin x_s(\sinh y-\sinh y_s)`$, $`\operatorname{Im}(\zeta-c)=-\sin x_s\sinh y`$ and $`\operatorname{Im}(\zeta-\bar\zeta_s)=-\sin x_s\sinh y-\eta`$. All three numbers $`\zeta-\zeta_s`$, $`\zeta-c`$, $`\zeta-\bar\zeta_s`$ have the same real part. Let $`\alpha_2=\arg(\zeta-\bar\zeta_s)\in(-\pi,0)`$.

*Case $`y\gt y_s`$.* The common real part is positive. Let $`\alpha_1=\arg(\zeta-\zeta_s)`$. The imaginary parts are negative with increasing modulus in the order above, so $`-\frac\pi2\lt \alpha_2\lt \alpha_c\lt \alpha_1\lt 0`$. Also $`-\pi\lt \alpha_{c_0}\lt \alpha_c`$. By (3.2) $`\arg p=\alpha_1+\alpha_2-\frac12\alpha_{c_0}-\frac12\alpha_c`$. It is larger than $`\alpha_1+\alpha_2-\alpha_c\gt \alpha_2\gt -\frac\pi2`$. It is smaller than $`\frac\pi2+\alpha_1+\alpha_2-\frac12\alpha_2\lt \frac\pi2`$.

*Case $`0\lt y\lt y_s`$.* The common real part is negative. Let $`\alpha_1=\arg(\zeta_s-\zeta)`$. Now $`\zeta_s-\zeta`$ has positive real and negative imaginary part, so $`-\frac\pi2\lt \alpha_1\lt 0`$. The numbers $`\zeta-c`$ and $`\zeta-\bar\zeta_s`$ have negative real part, and the second has the larger imaginary modulus, so $`-\pi\lt \alpha_c\lt \alpha_2\lt -\frac\pi2`$. Again $`-\pi\lt \alpha_{c_0}\lt \alpha_c`$. We have $`\arg(-p)=\alpha_1+\alpha_2-\frac12\alpha_{c_0}-\frac12\alpha_c`$. It is larger than $`\alpha_1+\alpha_2-\alpha_c\gt \alpha_1\gt -\frac\pi2`$. It is smaller than $`0-\frac\pi2+\frac\pi2+\frac\pi2=\frac\pi2`$.

*The second derivative.* $`\mu=-\mathcal U''(t_s)=2ip'(t_s)`$ and $`p'(t_s)=-\sin t_s(\zeta_s-\bar\zeta_s)q(t_s)=2i\eta\sin t_s\,q(t_s)`$. So $`\mu=-4\eta\sin t_s\,q(t_s)`$. At $`t_s`$, $`\alpha_c=-\frac\pi2`$ and $`\alpha_{c_0}\in(-\pi,-\frac\pi2)`$, so $`\arg q\in(\frac\pi2,\frac{3\pi}4)`$. Also $`\sin t_s=\sin x_s\cosh y_s+i\cos x_s\sinh y_s`$ has argument in $`(0,\frac\pi2)`$. So $`\arg\mu=\arg q+\arg\sin t_s-\pi\in(-\frac\pi2,\frac\pi4)`$.

The last sentence follows from (3.6), $`U(x_s)=0`$ (as $`x_s\in J_c`$) and $`\cos x_s\gt 0`$. $`\square`$

**The trial function.** Let $`G=\cos(\pi E/x_0)`$. It is analytic in $`\mathbb D`$, continuous on $`\overline{\mathbb D}`$, and $`|G|\le\cosh(\pi y_0/x_0)`$. On $`J_\pm`$, $`G=-\cosh(\pi Y/x_0)`$ is real. By symmetry $`E`$ is purely imaginary at $`z=0`$, so $`G(0):=G|_{z=0}`$ is real. Put $`E_s=E(t_s)`$ and $`G_s=G(t_s)`$. By (3.4) $`0\lt \operatorname{Re}E_s\lt x_0`$ and $`\operatorname{Im}E_s\gt 0`$, so $`\operatorname{Im}G_s=-\sin\frac{\pi\operatorname{Re}E_s}{x_0}\sinh\frac{\pi\operatorname{Im}E_s}{x_0}\ne0`$. Therefore for each complex number $`\rho`$ with $`|\rho|=1`$ there are unique real $`a_1,b_1`$ with $`(G_s-G(0))(a_1+b_1G_s)=\rho`$, and they are bounded by a constant independent of $`\rho`$. Put

```math
r=(G-G(0))(a_1+b_1G),\qquad x=e^{-Lw/2}\,e^{i\beta E/(2x_0)}\,r ,
```

where $`\rho`$ is chosen so that

```math
\rho^2\,h=-i|h|,\qquad h=e^{-iLV(t_s)}e^{i\beta E_s/x_0}\mu^{-1/2},\quad\operatorname{Re}\mu^{-1/2}\gt 0 .
```

Then $`x`$ is bounded and analytic in $`\mathbb D`$, $`x(0)=0`$, and by (3.7) $`\varphi x^2=e^{-LU}e^{-\beta Y/x_0}r^2\ge0`$ on $`J_\pm`$, since $`r`$ is real there. So Lemma 3 applies with $`A=[-\theta_c,\theta_c]`$.

**Lemma 8.** $`\displaystyle\int_{-x_s}^{x_s}\varphi x^2dt=-2e^{-LU_s}\Big(e^{-\beta\operatorname{Im}E_s/x_0}\sqrt{\tfrac{2\pi}{L|\mu|}}+O(L^{-1})\Big)`$.

*Proof.* Let $`H=\varphi x^2=e^{-L\mathcal U}g`$ with $`g=e^{i\beta E/x_0}r^2`$. $`g`$ is bounded, uniformly in $`L`$. In the half-strip $`|\operatorname{Re}t|\le x_s`$, (3.6) gives $`|H|\le Ce^{-L(\min\operatorname{Re}w+2\cos x_s\sinh\operatorname{Im}t)}`$, which tends to $`0`$ as $`\operatorname{Im}t\to\infty`$. $`H`$ is analytic inside and continuous up to the real segment. By Cauchy's theorem and $`H(-\bar t)=\overline{H(t)}`$,

```math
\int_{-x_s}^{x_s}H\,dt=i\int_0^\infty\big(H(-x_s+iy)-H(x_s+iy)\big)dy=2\operatorname{Im}\Phi,\qquad\Phi=\int_0^\infty H(x_s+iy)dy .
```

Laplace's method applies to $`\Phi`$. Fix a small $`\delta_0`$. For $`v=y-y_s`$, $`|v|\le\delta_0`$, we have $`\mathcal U=\mathcal U(t_s)+\frac12\mu v^2+O(|v|^3)`$, $`U-U_s\ge a'v^2`$ and $`g=g(t_s)+O(|v|)`$, uniformly in $`\beta`$ and $`\rho`$. So replacing $`H`$ by $`e^{-L\mathcal U(t_s)}g(t_s)e^{-L\mu v^2/2}`$ costs at most $`Ce^{-LU_s}\int(L|v|^3+|v|)e^{-a''Lv^2}dv=O(e^{-LU_s}/L)`$. For $`|v|\ge\delta_0`$, $`U-U_s\ge a'''\gt 0`$ by Lemma 7, and $`\int e^{-LU}dy\le e^{-(L-1)(U_s+a''')}\int_0^\infty e^{-U}dy`$, which is $`O(e^{-LU_s}/L)`$. The complete Gaussian integral is $`\sqrt{2\pi/L}\,\mu^{-1/2}`$. So $`\Phi=e^{-LU_s}\big(\sqrt{2\pi/L}\,h\rho^2+O(L^{-1})\big)`$, and $`h\rho^2=-i|h|`$ with $`|h|=e^{-\beta\operatorname{Im}E_s/x_0}|\mu|^{-1/2}`$. $`\square`$

**Proposition B.** For every $`\eta\gt 0`$ there is $`L_3`$ with $`B(L)\ge e^{-\kappa(\eta)L}`$ for $`L\ge L_3`$.

*Proof.* On $`J_c`$ we have $`U=0`$, so $`|x|^2\le C`$ there. Hence $`\int_{A^c}|x|^2\le C`$, and $`\int_A\varphi x^2`$ differs from the integral in Lemma 8 by at most $`C`$. So the numerator in Lemma 3 is at least $`a_2L^{-1/2}e^{L|U_s|}-C`$ with $`a_2\gt 0`$ for large $`L`$. In particular it is positive, so $`\varphi x-\bar x`$ is not zero almost everywhere on $`I`$, because otherwise the inequality in the proof of Lemma 3 would read $`0\ge`$ a positive number. On $`I`$, $`|x|^2=e^{L\kappa(\eta)}r^2`$, so the denominator is at most $`4\int_I|x|^2\le Ce^{L\kappa(\eta)}`$. Therefore $`B(L)\ge\big(a_3L^{-1/2}e^{L|U_s|}-C\big)e^{-\kappa(\eta)L}`$ with $`a_3\gt 0`$, where $`U_s\lt 0`$. The bracket exceeds $`1`$ for large $`L`$. $`\square`$

Given $`\kappa\gt \Lambda`$, choose $`\eta`$ with $`\kappa(\eta)=\Lambda+2y_0\eta^2\le\kappa`$. This proves the second half of the Theorem.

## 6. The value

Substitute $`\cos t=v=c+(c_0-c)\sin^2\psi`$ in (0.1). With $`g_0=c_0-c`$, $`dv=2g_0\sin\psi\cos\psi\,d\psi`$ and $`(v-c)^{3/2}(c_0-v)^{-1/2}=g_0\sin^3\psi/\cos\psi`$. This gives the first formula in (0.2). Since $`0\lt v\lt c_0`$ inside the interval, $`1\lt (1-v^2)^{-1/2}\lt 1/\sin\theta_0`$, and $`4(\frac23c_0)^2\cdot\frac{3\pi}{16}=\frac\pi3c_0^2`$. This gives the two bounds in (0.2). In particular $`\Lambda(\pi/2-\delta)=\frac\pi3\delta^2(1+O(\delta^2))`$.

Expand $`(1-v^2)^{-1/2}=\sum_{j\ge0}4^{-j}\binom{2j}jv^{2j}`$ and use $`\frac2\pi\int_0^{\pi/2}\sin^{2n}\psi\,d\psi=\omega_n:=4^{-n}\binom{2n}n`$. Then

```math
\frac{\Lambda}\pi=2(c_0-c)^2\sum_{j\ge0}4^{-j}\binom{2j}j\sum_{k=0}^{2j}\binom{2j}kc^{2j-k}(c_0-c)^k\omega_{k+2}.\tag{6.1}
```

All terms are positive. For $`j\ge J`$ use $`4^{-j}\binom{2j}j\le1`$ and $`v\le c_0`$. The tail of the sum over $`j`$ is at most $`\frac38c_0^{2J}/(1-c_0^2)`$. For $`\theta_0=\pi/3`$, $`c_0=\frac12`$ and $`c=\frac16`$, every partial sum is rational. The checker takes $`J=90`$, encloses $`\pi`$ by Machin's formula with rational bounds, and obtains in exact arithmetic

```math
0.293363129873943264257270076426104141160480133\lt \Lambda(\pi/3)\lt 0.293363129873943264257270076426104141160480134 .
```

More terms give any accuracy. $`\square`$

## 7. What is not proved

- No rate of convergence is proved. The computed values of $`-\log B(L)-\Lambda L`$ are about $`10.09`$, $`11.33`$, $`13.02`$, $`15.29`$ and $`17.57`$ at $`L=64`$, $`128`$, $`256`$, $`512`$ and $`1024`$. This is much slower than $`L`$, as the Theorem requires. The order of this growth is not determined.
- The constants $`C,L_0`$ are not made explicit. The threshold $`L_3`$ in Proposition B can be large when $`\eta`$ is small, because $`L|U_s|`$ has to dominate $`\log L`$ and the constants. For $`\theta_0=\pi/3`$, $`\eta=0.12`$, $`L=128`$ we have $`L|U_s|\approx2.4`$, and the trial beam has reverse fraction about $`e^{-52.86}`$, below $`e^{-\kappa(\eta)L}\approx e^{-49.97}`$.
- The regime where $`\theta_0\to\pi/2`$ together with $`L\to\infty`$ (the momentum floor problem of quantum backflow) needs uniformity in $`\theta_0`$, which is not claimed here.
