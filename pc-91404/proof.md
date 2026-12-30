# The rate for reversing a fermionic domain wall: full proof

## 0. Statement

$`H`$ is the $`2n\times 2n`$ matrix with $`H_{j,j+1}=H_{j+1,j}=1/2`$ and zeros elsewhere. $`L=\{1..n\}`$, $`R=\{n+1..2n\}`$,
$`D_n(t)=\det[(e^{-itH})_{R,L}]`$, and for $`T\gt 0`$

```math
P_n(T)=\max_{0\le t\le 2nT}|D_n(t)|^2,\qquad I_n(T)=-n^{-2}\log P_n(T).
```

The question is about $`T=1`$, $`P_n=P_n(1)`$, $`I_n=I_n(1)`$.

**Notation.** $`K(k),E(k)`$ are the complete elliptic integrals with modulus $`k`$. $`c_j=\binom{2j}{j}4^{-j}`$, so that
$`\hat K(k):=\frac2\pi K=\sum_{j\ge0}c_j^2k^{2j}`$. Put $`e_j=\sum_{i=0}^jc_i^2c_{j-i}^2`$, so that $`\hat K^2=\sum e_jk^{2j}`$.
The function $`\tau(k)=k\hat K(k)`$ has $`\tau'(k)=\frac2\pi\frac{E}{1-k^2}\gt 0`$ and maps $`[0,1)`$ onto $`[0,\infty)`$.
Its inverse is $`k(\tau)`$, analytic in a complex neighbourhood of $`[0,\infty)`$ and odd. Put

```math
a(\tau)=\hat K(k(\tau))=\tau/k(\tau)\ (a(0)=1),\qquad b=1/k=a/\tau ,
```

```math
F(\tau)=\frac4{\pi^2}\Big(2KE-\frac{K^2}2\Big)+\log k-2\log2+\sum_{j\ge1}\frac{e_jk^{2j}}{2j},\qquad k=k(\tau), \tag{0.1}
```

```math
B(\tau)=\log k-2\log 2+\hat K(k)+\sum_{j\ge1}\frac{c_j^2k^{2j}}{2j},\qquad k=k(\tau). \tag{0.2}
```

$`B`$ is increasing in $`\tau`$, tends to $`-\infty`$ at $`0`$ and to $`+\infty`$ as $`k\to1`$. Let $`T_c`$ be its zero. The checker encloses
$`T_c\in[1.2156411370,1.2156411371]`$ and $`B(1)\in[-0.2580748071,-0.2580748069]`$. In particular $`1\lt T_c`$.

**Theorem.** For every $`T\in(0,T_c)`$,

```math
\lim_{n\to\infty}I_n(T)=-2F(T),\qquad |I_n(T)+2F(T)|\le C_T\sqrt{\log n/n}\quad(n\ge2).
```

More precisely $`I_n(T)\ge-2F(T)-C_T\log n/n`$, and
$`\int_0^T\big|n^{-2}\log|D_n(2n\tau)|^2-2F(\tau)\big|d\tau\le C_T\log n/n`$.
The probability averaged uniformly over $`[0,2nT]`$ has the same rate $`-2F(T)`$.

For $`T=1`$ the limit asked for exists and equals

```math
I^*=-2F(1)=0.28812401713852986\ldots
```

With $`k`$ the root of $`\frac2\pi kK(k)=1`$ ($`k=0.79272623470978\ldots`$), so that $`K=\pi/(2k)`$,

```math
I^*=\frac1{k^2}-\frac{8E(k)}{\pi k}-2\log k+4\log2-\sum_{j\ge1}\frac{e_jk^{2j}}{j}.
```

**Remark (nome form, not used below).** With $`q=e^{-\pi K'/K}`$ one has
$`F=\frac4{\pi^2}(2KE-\frac{K^2}2)+\frac12\log q-4\sum_{m\ge1}(-1)^mm^2\log(1-q^{2m})`$. This follows from
$`d\log q=\frac{\pi^2}{2kk'^2K^2}dk`$, $`\frac4{\pi^2}\frac{K^2}k\,dk=\frac12\theta_4(q^2)^8\,d\log q`$ and Jacobi's eight squares formula.

**Plan.** Section 1 writes $`D_n`$ as a Hankel determinant of a complex weight. Sections 2 to 4 construct the equilibrium contour. The new point is
that this contour is the image of an explicit curve under a holomorphic flow (Lemma 3), for real and for slightly complex $`\tau`$. Section 5 gives the
upper bound for $`|D_n|`$ at complex $`\tau`$. Section 6 computes the energy. Section 7 gets the lower bound from the upper bound, from the exact value at $`\tau=0`$
and from subharmonicity.

Branches: $`\sqrt{y^2-\tau^2}:=y\sqrt{1-\tau^2/y^2}`$ with the principal root. It is analytic off the straight segment $`S_\tau=[-\tau,\tau]`$ and $`\sim y`$ at infinity.
$`Z=Z(y,\tau)=y+\sqrt{y^2-\tau^2}`$. For $`\tau\ne0`$, $`Z/\tau=z`$ with $`\frac12(z+1/z)=y/\tau`$, $`|z|\gt 1`$ off $`S_\tau`$. For $`\tau=0`$, $`Z=2y`$. $`Z`$ is analytic in $`(\tau,y)`$ for $`y\notin S_\tau`$.
$`H^\pm`$ are the open upper and lower half planes.

## 1. Hankel form

**Lemma 1.** For $`\tau\in\mathbb C`$ let

```math
W_n(y,\tau)=e^{-2iny}Z^{-2n}\frac{1-\tau^2Z^{-2}}{1-(\tau/Z)^{4n+2}},\qquad
\Delta_n(\tau)=\det\Big[\oint y^{i+j}W_n(y,\tau)\frac{dy}{2\pi i}\Big]_{i,j=0}^{n-1},
```

the contour running once around $`S_\tau`$. Then $`\Delta_n`$ is entire, $`|D_n(2n\tau)|=|2\tau|^{n^2}|\Delta_n(\tau)|`$, and
$`|\Delta_n(0)|=2^{-n^2}n^{n^2}\prod_{j=0}^{n-1}\frac{j!}{(n+j)!}`$.

*Proof.* Let $`U_m`$ be the Chebyshev polynomials of the second kind and $`p`$ any polynomial or entire function. The rows of $`H`$ give $`e_{j}=U_{j-1}(H)e_1`$ for $`1\le j\le2n`$,
since $`2He_j=e_{j-1}+e_{j+1}`$ ($`e_0=0`$, $`j\lt 2n`$) is the Chebyshev recurrence. By the reflection $`j\to2n+1-j`$ also $`e_{2n+1-i}=U_{i-1}(H)e_{2n}`$. So for $`1\le i,j\le n`$

```math
\langle e_{2n+1-i},p(H)e_j\rangle=\langle e_{2n},U_{i-1}(H)U_{j-1}(H)p(H)e_1\rangle .
```

$`U_{i-1}`$ has degree $`i-1`$ and leading coefficient $`2^{i-1}`$. Row and column operations give

```math
\det[p(H)_{R,L}]=\pm2^{n(n-1)}\det[\langle e_{2n},H^{i+j}p(H)e_1\rangle]_{i,j=0}^{n-1}.\tag{1.1}
```

The resolvent entry is $`\langle e_{2n},(x-H)^{-1}e_1\rangle=(1/2)^{2n-1}/\det(x-H)=2/U_{2n}(x)`$, because the cofactor is the product of the off-diagonal entries and $`\det(x-H)=2^{-2n}U_{2n}(x)`$.
By the Cauchy formula $`\langle e_{2n},H^mp(H)e_1\rangle=2\oint x^mp(x)U_{2n}(x)^{-1}\frac{dx}{2\pi i}`$ around $`[-1,1]`$. Take $`p(x)=e^{-itx}`$, $`t=2n\tau`$:

```math
|D_n(2n\tau)|=|2|^{n^2}\Big|\det\Big[\oint x^{i+j}\frac{e^{-2in\tau x}}{U_{2n}(x)}\frac{dx}{2\pi i}\Big]\Big|.
```

With $`z=x+\sqrt{x^2-1}`$, $`1/U_{2n}(x)=(z-z^{-1})/(z^{2n+1}-z^{-2n-1})=z^{-2n}(1-z^{-2})/(1-z^{-4n-2})`$. Substitute $`x=y/\tau`$, $`z=Z/\tau`$, $`\tau\ne0`$. The weight becomes $`\tau^{2n}W_n`$ and
$`x^{i+j}dx=\tau^{-i-j-1}y^{i+j}dy`$. The determinant acquires the factor $`\tau^{2n\cdot n-n(n-1)-n}=\tau^{n^2}`$. This is the second claim for $`\tau\ne0`$. The integrand is analytic in $`\tau`$ on a fixed large circle $`|y|=r\gt |\tau|`$
(there $`|Z|\gt |\tau|`$), so $`\Delta_n`$ is entire, and the claim at $`\tau=0`$ is trivial.
At $`\tau=0`$, $`W_n=e^{-2iny}(2y)^{-2n}`$, and the entries are $`2^{-2n}(-2in)^{2n-1-i-j}/(2n-1-i-j)!`$. Hence
$`|\Delta_n(0)|=2^{-2n^2}(2n)^{n^2}|\det[1/(2n-1-i-j)!]|`$, as $`\sum_i(2n-1-2i)=n^2`$. Reversing rows, the last determinant is, up to sign, $`\det[1/(l_i-j)!]`$ with $`l_i=n+i`$, and
$`1/(l_i-j)!=l_i(l_i-1)\cdots(l_i-j+1)/l_i!`$ gives $`\prod_{i\lt j}(l_j-l_i)/\prod l_i!=\prod_{j\lt n}j!/(n+j)!`$. $`\square`$

**Corollary.** Put $`v_n(\tau)=n^{-2}\log|\Delta_n(\tau)|`$. By Stirling's formula $`\sum_{j\le m}\log j!=\frac{m^2}2\log m-\frac34m^2+O(m\log m)`$, so
$`\log\prod_{j\lt n}\frac{j!}{(n+j)!}=2\sum_{j\lt n}\log j!-\sum_{j\lt 2n}\log j!=-n^2\log n+n^2(\tfrac32-2\log2)+O(n\log n)`$ and

```math
v_n(0)=\tfrac32-3\log2+O(\log n/n).\tag{1.2}
```

## 2. The resolvent and its algebra

Let $`V(y,\tau)=2iy+2\log Z(y,\tau)`$, $`V'=\partial_yV=2i+2/\sqrt{y^2-\tau^2}`$. $`\operatorname{Re}V`$ is single valued and continuous on $`\mathbb C`$ for $`\tau\ne0`$ (on $`S_\tau`$, $`|Z|=|\tau|`$).
For $`\tau`$ in a complex neighbourhood of $`[0,\infty)`$ and $`y\notin S_\tau`$ let

```math
J(\tau,y)=\int_{-\pi/2}^{\pi/2}\frac{d\theta}{\sqrt{a^2-\tau^2\sin^2\theta}\,(y^2-\tau^2\sin^2\theta)},\qquad M(\tau,y)=\frac i\pi\,yJ=\frac i\pi\int_{-\pi/2}^{\pi/2}\frac{d\theta}{\sqrt{a^2-\tau^2\sin^2\theta}\,(y-\tau\sin\theta)} .
```

For real $`\tau`$, $`a\gt \tau`$ as $`k\lt 1`$, so the square root is that of a positive number, and it continues analytically to complex $`\tau`$ nearby. The two formulas agree by symmetrising in $`\theta`$.
$`J`$ is analytic in $`(\tau,y)`$, even in $`\tau`$, and $`J(0,y)=\pi/y^2`$.

For real $`\tau\ge0`$, $`M\neq0`$ off $`S_\tau`$: if $`\operatorname{Im}y\ne0`$, the imaginary part of $`yJ`$ is $`-\operatorname{Im}y\int d\theta/(\sqrt\cdot\,|y-\tau\sin\theta|^2)\neq0`$, and if $`y`$ is real, $`|y|\gt \tau`$, then $`J\gt 0`$.

For $`q=RM`$ with $`R^2=y^2-a^2`$, the function $`q^2=(y^2-a^2)M^2`$ is single valued and analytic off $`S_\tau`$, whatever branch of $`R`$ is used. The **flow field** is

```math
X(\tau,y)=\frac1\tau\Big(y-\frac{i}{M}\Big)=\frac1\tau\Big(y-\frac{\pi}{yJ(\tau,y)}\Big),\qquad X(0,y)=0.
```

$`y-\pi/(yJ)`$ is analytic, even in $`\tau`$, and vanishes at $`\tau=0`$. So $`X`$ is analytic in $`(\tau,y)`$ in a neighbourhood of $`\{(\tau,y):\tau\in[0,\infty),y\notin S_\tau\}`$.

**Lemma 2.** For any local analytic branch $`q=RM`$, $`\ \partial_\tau q+\partial_y(qX)=0`$. Moreover $`a'(\tau)=X(\tau,a(\tau))`$.

*Proof.* Let $`\tau\ne0`$, $`x=y/\tau`$, $`Q(\tau,x)=\tau q(\tau,\tau x)`$, so $`q\,dy=Q\,dx`$. Then $`Q=R_xM_x`$ with $`R_x=\sqrt{x^2-b^2}`$ and, with $`s=\sin\theta`$,

```math
M_x=\frac i\pi\int_{-1}^1\frac{ds}{\sqrt{1-s^2}\sqrt{b^2-s^2}(x-s)}=\tau^2M.
```

We have $`\partial_bR_x=-b/R_x`$ and $`\partial_b(b^2-s^2)^{-1/2}=-b(b^2-s^2)^{-3/2}`$. Hence

```math
R_x\partial_b(R_xM_x)=-bM_x+(x^2-b^2)\partial_bM_x=-\frac{ib}\pi\int_{-1}^1\frac{(b^2-s^2)+(x^2-b^2)}{\sqrt{1-s^2}(b^2-s^2)^{3/2}(x-s)}ds=-\frac{ib}\pi\int_{-1}^1\frac{x+s}{\sqrt{1-s^2}(b^2-s^2)^{3/2}}ds=-\frac{ib}\pi xS,
```

$`S=\int_{-1}^1(1-s^2)^{-1/2}(b^2-s^2)^{-3/2}ds`$. On the other hand $`\tau=k\hat K(k)=\frac1\pi\int_{-1}^1(1-s^2)^{-1/2}(b^2-s^2)^{-1/2}ds`$, so $`d\tau/db=-bS/\pi`$. Therefore

```math
\partial_\tau Q=ix/R_x .\tag{2.1}
```

Put $`X_x=-i/M_x`$. Then $`QX_x=-iR_x`$ and $`\partial_x(QX_x)=-ix/R_x`$, so $`\partial_\tau Q+\partial_x(QX_x)=0`$. This says that the one-form $`Q\,dx`$ is invariant under $`\dot x=X_x`$. In the coordinate $`y=\tau x`$ the same trajectories satisfy
$`\dot y=x+\tau X_x=\frac1\tau(y-i/M)=X`$, and $`q\,dy=Q\,dx`$. This is the first claim for $`\tau\ne0`$, and for $`\tau=0`$ by continuity.
Finally, symmetrising, $`M_x(b)=\frac i\pi bS`$, so $`X_x(b)=-\pi/(bS)=db/d\tau`$, and $`a=\tau b`$ gives $`a'=b+\tau X_x(b)=X(\tau,a)`$. At $`\tau=0`$ both sides are $`0`$ since $`a`$ is even. $`\square`$

**Consequence (transport).** If $`Y(\tau)`$ solves $`\dot Y=X(\tau,Y)`$ and $`Y'`$ is its derivative with respect to the initial point, then $`\frac{d}{d\tau}\big[q(\tau,Y)Y'\big]=(\partial_\tau q+q'X)Y'+qX'Y'=0`$ along any trajectory on which the branch is
continued analytically. So $`q\,dy`$ is transported by the flow. Likewise $`q^2dy^2`$ is transported, without a choice of branch.

## 3. The start curve, $`\tau=0`$

Here $`a=1`$, $`M=i/y`$. For $`\xi=\alpha+i\beta`$, $`0\lt \alpha\lt \pi`$, $`\beta\gt 0`$ put $`y=1/\cos\xi`$. As $`\cos\xi=\cos\alpha\cosh\beta-i\sin\alpha\sinh\beta`$, $`y\in H^+`$, and $`\xi\mapsto1/\cos\xi`$ is injective there because $`\cos`$ is injective on $`0\lt \operatorname{Re}\xi\lt \pi`$.

Let $`f(\beta)=\frac{\sinh2\beta}\beta-\cosh2\beta=1+\sum_{j\ge1}\frac{2^{2j}}{(2j)!}\Big(\frac2{2j+1}-1\Big)\beta^{2j}`$. All coefficients with $`j\ge1`$ are negative, so $`f`$ decreases strictly from $`1`$ to $`-\infty`$ on $`[0,\infty)`$ and is an analytic function of $`\beta^2`$ with nonzero derivative.
For $`\alpha\in[0,\pi]`$ let $`\beta(\alpha)\ge0`$ be the solution of $`f(\beta)=\cos2\alpha`$. Then $`\beta(\alpha)\gt 0`$ for $`0\lt \alpha\lt \pi`$, $`\beta^2`$ is an analytic function of $`\sin^2\alpha`$ with a simple zero there, so $`\beta=\sin\alpha`$ times a positive analytic function. Put

```math
\xi(\alpha)=\alpha+i\beta(\alpha),\qquad \Sigma_0=\{1/\cos\xi(\alpha):0\le\alpha\le\pi\}.
```

This is a simple arc from $`1`$ to $`-1`$, inside $`H^+`$ except for its ends. As $`\operatorname{Im}\tan\xi=\frac{\sinh2\beta}{\cos2\alpha+\cosh2\beta}`$, the equation for $`\beta`$ says $`\operatorname{Im}(\tan\xi-\xi)=0`$.

Let $`R^\uparrow`$ be the branch of $`\sqrt{y^2-1}`$ on $`H^+`$ that tends to $`-i`$ as $`y\to0`$. In $`\xi`$ it is $`-\tan\xi`$ (as $`\operatorname{Im}\xi\to+\infty`$, $`y\to0`$ and $`\tan\xi\to i`$). With $`q^\uparrow=R^\uparrow i/y`$ and $`dy=\sin\xi\cos^{-2}\xi\,d\xi`$,

```math
q^\uparrow dy=-i\tan^2\xi\,d\xi=-i\,d(\tan\xi-\xi).\tag{3.1}
```

Along $`\Sigma_0`$ the function $`\tan\xi-\xi`$ is real, it goes from $`0`$ (at $`\alpha=0`$) to $`-\pi`$ (at $`\alpha=\pi`$), and its $`\alpha`$-derivative $`\tan^2\xi\,(1+i\beta')`$ is nonzero for $`0\lt \alpha\lt \pi`$. So $`m=-(\tan\xi-\xi)/\pi`$ increases from $`0`$ to $`1`$. Define the probability measure
$`\rho_0`$ on $`\Sigma_0`$ by $`d\rho_0=dm`$. Then

```math
q^\uparrow dy=i\pi\,d\rho_0\quad\text{along }\Sigma_0\text{ from }1\text{ to }-1.\tag{3.2}
```

**Hölder bound.** There is $`C`$ with $`\rho_0(\{|y-y_0|\lt r\})\le C\sqrt r`$ for all $`y_0\in\mathbb C`$, $`r\gt 0`$. Indeed for $`\alpha,\alpha'\in[0,\pi]`$, $`|\cos\xi-\cos\xi'|=2|\sin\frac{\xi+\xi'}2||\sin\frac{\xi-\xi'}2|\ge2\sin^2\frac{|\alpha-\alpha'|}2\ge\frac2{\pi^2}(\alpha-\alpha')^2`$, because $`|\sin(u+iv)|\ge|\sin u|`$ and $`\frac{\alpha+\alpha'}2`$ lies between
$`\frac{|\alpha-\alpha'|}2`$ and $`\pi-\frac{|\alpha-\alpha'|}2`$. As $`y`$ is bounded away from $`0`$ on $`\Sigma_0`$, $`|y-y'|=|y||y'||\cos\xi-\cos\xi'|\ge c(\alpha-\alpha')^2`$. So the $`\alpha`$-set of a disc of radius $`r`$ has diameter at most $`C\sqrt r`$, and $`dm/d\alpha`$ is bounded.

## 4. The contour for real and for nearly real $`\tau`$

**Lemma 3 (real $`\tau`$).** For every $`\tau_1\in[0,T_c)`$ the flow $`\dot Y=X(\tau,Y)`$ started on $`\Sigma_0`$ at $`\tau=0`$ exists up to $`\tau_1`$. It maps $`\Sigma_0`$ onto a simple arc $`\Sigma_{\tau}`$ from $`a(\tau)`$ to $`-a(\tau)`$, in $`H^+`$ except for the ends. Let $`\rho_\tau`$ be the image of $`\rho_0`$, $`U_\tau(y)=\int\log|y-s|d\rho_\tau(s)`$ and

```math
h_\tau(y)=\tfrac12\operatorname{Re}V(y,\tau)-U_\tau(y)-\log2 .
```

Then (i) $`\int\frac{d\rho_\tau(s)}{y-s}=\tfrac12V'-R_\tau M`$ off $`\Sigma_\tau`$, where $`R_\tau=\sqrt{y^2-a^2}`$ has its cut on $`\Sigma_\tau`$ and $`R_\tau\sim y`$ at infinity. (ii) $`h_\tau=0`$ on $`\Sigma_\tau`$. (iii) $`\max_{S_\tau}h_\tau=h_\tau(0)=B(\tau)\lt 0`$ for $`\tau\gt 0`$. (iv) There is a rectifiable simple arc $`\gamma_\tau`$ from $`-a`$ to $`a`$, in $`H^-`$ except for its ends, with $`h_\tau\ge0`$ on it.

*Proof.* *Step 1, as long as the flow exists.* For real $`\tau`$ the field $`X`$ is real on real $`y`$ with $`|y|\gt \tau`$. So trajectories starting in $`H^+`$ stay in $`H^+`$ as long as they stay in the domain $`\{y\notin S_\tau\}`$ of $`X`$. By Lemma 2 the trajectories of $`\pm1`$ are $`\pm a(\tau)`$ ($`X`$ is odd in $`y`$). Flow maps are injective, so $`\Sigma_\tau`$ is a simple arc.
Let $`R^\uparrow`$ be the branch on $`H^+`$, continuous up to $`\mathbb R`$, with $`R^\uparrow=-i\sqrt{a^2-y^2}`$ on $`(-a,a)`$, and $`q^\uparrow=R^\uparrow M`$. It is analytic on $`H^+`$ and continuous in $`\tau`$. By transport and (3.2),

```math
q^\uparrow dy=i\pi\,d\rho_\tau\quad\text{along }\Sigma_\tau\text{ from }a\text{ to }-a.\tag{4.1}
```

*Step 2, (i).* Let $`\tau\gt 0`$. $`R_\tau`$ equals $`R^\uparrow`$ in the region between $`\Sigma_\tau`$ and $`\mathbb R`$ and $`-R^\uparrow`$ in $`H^+`$ above $`\Sigma_\tau`$. In $`H^-`$ it equals the branch $`R_s=\sqrt{y-a}\sqrt{y+a}`$ (principal roots), and across $`(-a,a)`$ it is analytic with value $`-i\sqrt{a^2-y^2}`$.
Let $`\omega=\frac12V'-R_\tau M`$. At $`s\in(-\tau,\tau)`$ the jump of $`M`$ is, by the Plemelj formula, $`M(s\pm i0)=\text{p.v.}\pm\big(\frac i\pi\big)(-i\pi)\frac1{\sqrt{\tau^2-s^2}\sqrt{a^2-s^2}}`$, so $`R_\tau M(s\pm i0)`$ has the odd part $`\mp i/\sqrt{\tau^2-s^2}`$, which is $`1/\sqrt{y^2-\tau^2}`$ at $`s\pm i0`$.
So $`\omega`$ has no jump on $`(-\tau,\tau)`$. At $`\pm\tau`$ it is $`O(|y\mp\tau|^{-1/2})`$, hence these points are removable. So $`\omega`$ is analytic off $`\Sigma_\tau`$ and bounded near it. At infinity $`M=\frac i\pi\big(\frac{I_0}y+\frac{I_2}{y^3}+\dots\big)`$ with $`I_0=\int\frac{d\theta}{\sqrt{a^2-\tau^2\sin^2\theta}}=\frac2aK(\tau/a)=\frac{2K(k)}a=\pi`$, by the definition of $`a`$. So $`R_\tau M=i+O(y^{-2})`$ and $`\omega=\frac1y+O(y^{-2})`$.
By the Cauchy formula in the exterior of $`\Sigma_\tau`$, collapsed on $`\Sigma_\tau`$, and as the side below $`\Sigma_\tau`$ is the left side for the direction from $`a`$ to $`-a`$,

```math
\omega(y)=\frac1{2\pi i}\int_{\Sigma_\tau}\frac{\omega_{above}-\omega_{below}}{y-s}ds=\frac1{2\pi i}\int_{\Sigma_\tau}\frac{2q^\uparrow(s)ds}{y-s}=\int\frac{d\rho_\tau(s)}{y-s}.
```

For $`\tau=0`$ the same argument holds with $`\frac12V'=i+1/y`$, $`M=i/y`$, the pole at $`0`$ cancels since $`R_0(0)=-i`$.

*Step 3, (ii).* By (i), $`dh_\tau=\operatorname{Re}(R_\tau M\,dy)`$ off $`\Sigma_\tau\cup S_\tau`$. $`h_\tau`$ is continuous on $`\mathbb C`$ ($`\tau\gt 0`$). Letting a path below $`\Sigma_\tau`$ tend to $`\Sigma_\tau`$ and using (4.1), $`h_\tau`$ is constant on $`\Sigma_\tau`$. On real $`y\gt a`$, $`R_\tau`$ is real and $`M`$ is imaginary, so $`h_\tau`$ is constant on $`[a,\infty)`$ and in the same way on $`(-\infty,-a]`$. At infinity
$`\frac12\operatorname{Re}V-U_\tau=-\operatorname{Im}y+\log2+O(1/|y|)`$. So $`h_\tau=-\operatorname{Im}y+O(1/|y|)`$, the constants are $`0`$, and $`h_\tau=0`$ on $`\Sigma_\tau`$ and on real $`|y|\ge a`$.

*Step 4, (iii).* Let $`\tau\gt 0`$ and $`g_\tau(x)=h_\tau(\tau x)`$ for $`x\in[-1,1]`$, the point approached from $`H^+`$. Below $`\Sigma_\tau`$ in $`H^+`$ we have $`g_\tau(x)=\operatorname{Re}\int_b^xQ^\uparrow ds`$, $`Q^\uparrow=R_x^\uparrow M_x`$. Write $`\int_b^xQ\,ds=(x-b)\int_0^1Q(b+(x-b)u)du`$ and differentiate in $`\tau`$. The terms with $`db/d\tau`$ are $`b'\int_0^1Q'(1-u)(x-b)du-b'\int_0^1Q\,du=-b'Q(b)=0`$. So by (2.1)

```math
\partial_\tau\int_b^xQ^\uparrow ds=\int_b^x\frac{is}{R_x^\uparrow}ds=iR^\uparrow_x(x).
```

All singularities at $`b`$ are at worst $`(s-b)^{-1/2}`$ and integrable. This holds for $`x\in H^+`$ and, the right side being continuous, up to $`[-1,1]`$, where $`iR^\uparrow_x=\sqrt{b^2-x^2}`$. So

```math
\partial_\tau g_\tau(x)=\sqrt{b(\tau)^2-x^2},\qquad|x|\le1.\tag{4.2}
```

As $`\tau\to0`$: on $`S_\tau`$, $`\operatorname{Re}V=2\log\tau`$. $`\Sigma_\tau`$ stays away from $`0`$ for small $`\tau`$ and depends continuously on $`\tau`$, so $`U_\tau(\tau x)\to U_0(0)`$ uniformly. To find $`U_0(0)`$ use $`h_0`$: by (3.1) and $`h_0(1)=0`$, $`h_0=\operatorname{Re}(-i(\tan\xi-\xi))`$ below $`\Sigma_0`$, and as $`y\to0`$, $`\tan\xi\to i`$, $`e^{-i\xi}/2\sim1/y`$, so $`h_0=1+\log|y|-\log2+o(1)`$. Also $`h_0=\log|2y|-U_0(0)-\log2+o(1)`$. So

```math
U_0(0)=\log2-1,\qquad g_\tau(x)=\log\tau+1-2\log2+o(1)\ (\tau\to0)\text{ uniformly in }x.\tag{4.3}
```

By (4.2) and (4.3), $`g_\tau(x)=\lim_{\epsilon\to0}\big[\log\epsilon+1-2\log2+\int_\epsilon^\tau\sqrt{b(\sigma)^2-x^2}\,d\sigma\big]`$, largest at $`x=0`$. There $`\int b\,d\sigma=\int\frac1k\frac{d\tau}{dk}dk=\int\big(\hat K'+\frac{\hat K}k\big)dk`$, whose value between $`k_\epsilon\sim\epsilon`$ and $`k`$ is $`\hat K(k)-1+\log(k/k_\epsilon)+\sum_{j\ge1}\frac{c_j^2k^{2j}}{2j}+o(1)`$. So $`g_\tau(0)=B(\tau)`$, and it is negative exactly for $`\tau\lt T_c`$. ($`B`$ increases by this formula as $`b\gt 0`$.)

*Step 5, existence up to $`\tau_1\lt T_c`$.* Near $`\tau=0`$ the flow exists on the compact set $`\Sigma_0\not\ni0`$, say for $`\tau\le\tau_*`$. Suppose the trajectory $`Y`$ of some point of $`\Sigma_0`$ exists on $`[0,\sigma)`$ with $`\sigma\le\tau_1`$, $`\sigma`$ maximal, $`\sigma\gt \tau_*`$. For the ends this is excluded, as they are $`\pm a(\tau)`$. For an interior point $`Y\in H^+`$.
For $`\tau\le\tau_1`$ and $`|y|\ge2a(\tau_1)`$, $`yJ=\pi/y+O(|y|^{-3})`$ uniformly, so $`X=O(1/|y|)`$ is bounded and $`Y`$ stays bounded. The function $`\eta_\tau(y)=\operatorname{Re}\int_a^yq^\uparrow ds`$ is jointly continuous for $`\tau\in[\tau_*,\tau_1]`$ and $`y`$ in the closed upper half plane. This is proved in the next paragraph. The computation of Step 4 in the $`y`$ coordinate says $`\partial_\tau\eta+\operatorname{Re}(q^\uparrow X)=0`$ on $`H^+`$, so $`\eta_\tau(Y(\tau))`$ is constant. It is $`0`$ at $`\tau=0`$.
On $`S_\tau`$, $`\eta_\tau(\tau x)=\operatorname{Re}\int_b^xQ^\uparrow`$ satisfies (4.2) on all of $`(0,\tau_1]`$, with the limit (4.3) known from small $`\tau`$. So $`\eta_\tau\le B(\tau_1)\lt 0`$ on $`S_\tau`$ for all $`\tau\in[\tau_*,\tau_1]`$, whether or not the flow exists there. By joint continuity $`Y(\tau)`$ keeps a positive distance from $`S_\tau`$. So $`Y`$ stays in a compact part of the domain of $`X`$ and extends beyond $`\sigma`$, a contradiction.

*Joint continuity of $`\eta`$.* Let $`\tau\in[\tau_*,\tau_1]`$. Then $`a-\tau=\tau(1/k-1)`$ has a positive lower bound, so there is a fixed $`\epsilon_0\gt 0`$ such that $`\varphi_\tau(y)=(a^2-y^2)^{-1/2}`$ is analytic and bounded in the $`\epsilon_0`$-neighbourhood $`N_\tau`$ of $`S_\tau`$, jointly continuous in $`(\tau,y)`$. With $`\int_{-\tau}^{\tau}\frac{ds}{\sqrt{\tau^2-s^2}(y-s)}=\frac{\pi}{\sqrt{y^2-\tau^2}}`$,

```math
M(\tau,y)=\frac{i\,\varphi_\tau(y)}{\sqrt{y^2-\tau^2}}-\frac i\pi\int_{-\tau}^{\tau}\frac{\varphi_\tau(y)-\varphi_\tau(s)}{y-s}\frac{ds}{\sqrt{\tau^2-s^2}}\qquad(y\in N_\tau\setminus S_\tau).
```

The last integral is bounded and jointly continuous in $`(\tau,y)`$ on a slightly smaller neighbourhood, because the divided difference is (put $`s=\tau\sin\theta`$). Outside $`N_\tau`$, $`M`$ is jointly continuous and bounded. So for $`y`$ in a bounded part of $`H^+`$, $`|q^\uparrow(y)|\le C(1+|y-\tau|^{-1/2}+|y+\tau|^{-1/2})\le C'(1+(\operatorname{Im}y)^{-1/2})`$, with $`C'`$ independent of $`\tau`$.
Consider $`y`$ with $`0\le\operatorname{Im}y\le\Lambda`$ and $`|\operatorname{Re}y|\le\Lambda`$. $`q^\uparrow`$ is analytic in $`H^+`$, so $`\eta_\tau(y)`$ may be computed along the path from $`a`$ up to $`a+i\Lambda`$, horizontally to $`\operatorname{Re}y+i\Lambda`$, and down to $`y`$. On the first piece the integrand is jointly continuous, since $`a`$ has a positive distance from $`S_\tau`$. On the second piece it is jointly continuous too. On the third piece, with $`s=\operatorname{Re}y+iv`$, $`\operatorname{Im}y\lt v\lt \Lambda`$, it is jointly continuous for $`v\gt 0`$ and at most $`C'(1+v^{-1/2})`$, which is integrable. By dominated convergence $`\eta_\tau(y)`$ is jointly continuous down to $`\operatorname{Im}y=0`$, including the points of $`S_\tau`$ and $`\pm\tau`$.

*Step 6, (iv).* In $`H^-`$, $`R_\tau=R_s`$ and $`h_\tau(y)=\operatorname{Re}\int_a^yR_sM\,ds`$. We have $`R_s(\bar y)=\overline{R_s(y)}`$, $`M(\bar y)=-\overline{M(y)}`$ and $`R^\uparrow=-R_s`$ on $`H^+`$. Hence for $`y\in H^+`$, $`h_\tau(\bar y)=\operatorname{Re}\int_a^yq^\uparrow ds=\eta_\tau(y)`$, which vanishes on $`\Sigma_\tau`$. So $`h_\tau=0`$ on the mirror arc $`\overline{\Sigma_\tau}`$ and on real $`|y|\ge a`$. Let $`G`$ be the unbounded component of $`H^-\setminus\overline{\Sigma_\tau}`$.
$`h_\tau`$ is harmonic in $`G`$, zero on $`\partial G`$, and $`h_\tau=|\operatorname{Im}y|+O(1/|y|)`$ at infinity. 

*Positivity in $`G`$.* $`G`$ is unbounded, so the minimum principle needs control at infinity. Let $`\epsilon\gt 0`$. There is $`r_0`$ with $`h_\tau\ge|\operatorname{Im}y|-\epsilon\ge-\epsilon`$ for $`y\in G`$, $`|y|\ge r_0`$. On the bounded open set $`G\cap\{|y|\lt r_0\}`$ the function $`h_\tau`$ is harmonic, continuous up to the boundary, and at least $`-\epsilon`$ on the boundary. So $`h_\tau\ge-\epsilon`$ in $`G`$, and $`\epsilon\to0`$ gives $`h_\tau\ge0`$. As $`h_\tau\to\infty`$ along the negative imaginary axis, $`h_\tau`$ is not constant on the connected set $`G`$, so $`h_\tau\gt 0`$ in $`G`$ by the strong minimum principle.

*The arc $`\gamma_\tau`$ and its ends.* Near $`a`$ write $`\int_a^yR_sM\,ds=(y-a)^{3/2}g(y)`$ with $`g`$ analytic and $`g(a)=\frac23\sqrt{2a}\,M(\tau,a)=ic_0`$, $`c_0\gt 0`$, since $`M(\tau,a)=\frac i\pi aJ(\tau,a)`$ and $`J(\tau,a)\gt 0`$. The function $`g/g(a)`$ is real on the real line, so $`\zeta=(y-a)(g(y)/g(a))^{2/3}`$ is a conformal coordinate near $`a`$, real for real $`y`$ and with derivative $`1`$ at $`a`$. In $`H^-`$ near $`a`$, with $`\zeta=|\zeta|e^{i\theta}`$, $`-\pi\lt \theta\lt 0`$,

```math
h_\tau=\operatorname{Re}\big(ic_0\zeta^{3/2}\big)=-c_0|\zeta|^{3/2}\sin\tfrac{3\theta}2 .
```

In $`H^-`$ near $`a`$ the zeros of $`h_\tau`$ are therefore exactly the ray $`\theta=-\frac{2\pi}3`$. The arc $`\overline{\Sigma_\tau}`$ ends at $`a`$ and consists of zeros, so near $`a`$ it is this ray. Hence the sector $`-\frac{2\pi}3\lt \theta\lt 0`$ near $`a`$ does not meet $`\overline{\Sigma_\tau}`$. It lies in $`G`$, because it contains points just below the ray $`(a,\infty)`$, and these are joined to infinity below that ray without meeting $`\overline{\Sigma_\tau}`$. So the segment $`\theta=-\frac\pi3`$, $`0\lt |\zeta|\le\epsilon_1`$, is an analytic arc in $`G`$ that ends at $`a`$.
For $`-a`$ use the symmetry $`y\mapsto-\bar y`$. We have $`R_s(-\bar y)=-\overline{R_s(y)}`$ and $`M(-\bar y)=\overline{M(y)}`$, so $`q\,dy`$ goes to its complex conjugate. As $`h_\tau(\pm a)=0`$, this gives $`h_\tau(-\bar y)=h_\tau(y)`$ in $`H^-`$, and the mirror image of the segment is an arc of the same kind that ends at $`-a`$. (The mirror image of $`G`$ is $`G`$, because near $`-a`$ the image sector lies just below the ray $`(-\infty,-a)`$.) $`G`$ is open and connected, so the inner ends of the two arcs are joined by a polygon in $`G`$. Shortening at the first intersections gives a simple rectifiable arc $`\gamma_\tau`$ from $`-a`$ to $`a`$ in $`G\cup\{\pm a\}`$, with $`h_\tau\ge0`$ on it. $`\square`$

The case $`\tau=0`$. (i), (ii) and (iv) hold in the same way. Now $`S_0=\{0\}`$ and $`h_0\to-\infty`$ at $`0`$, but $`0`$ lies neither on $`\Sigma_0`$ nor in the closure of $`G`$, and Steps 3 and 6 use $`h`$ only on and below $`\Sigma_0`$ away from $`0`$, on the real rays and in $`G`$.

$`\Gamma_\tau=\Sigma_\tau\cup\gamma_\tau`$ is a closed simple curve that meets $`\mathbb R`$ only at $`\pm a`$. It has winding number one around every point of $`S_\tau`$, because $`a\gt \tau`$.

**Lemma 4 (complex $`\tau`$).** Let $`\tau_0\in[0,T_c)`$. There is $`\delta\gt 0`$ such that for $`|\tau-\tau_0|\lt \delta`$ the flow from $`\tau_0`$ to $`\tau`$ (along the straight line) defines a map $`\chi_\tau`$, analytic in $`(\tau,y)`$ and injective for $`y`$ in a neighbourhood $`N`$ of $`\Gamma_{\tau_0}`$, and with $`\Sigma_\tau=\chi_\tau(\Sigma_{\tau_0})`$, $`\gamma_\tau=\chi_\tau(\gamma_{\tau_0})`$, $`\rho_\tau=(\chi_\tau)_*\rho_{\tau_0}`$:

(a) $`\Gamma_\tau=\Sigma_\tau\cup\gamma_\tau`$ is a closed curve with winding number one around $`S_\tau`$ and stays at distance at least $`c\gt 0`$ from $`S_\tau`$.
(b) $`\int\frac{d\rho_\tau(s)}{y-s}=\frac12V'-q_\tau`$ for $`y\notin\Sigma_\tau`$, $`q_\tau=R_\tau M`$, $`R_\tau`$ with cut $`\Sigma_\tau`$.
(c) there is a real $`\ell_\tau`$ with $`2U_\tau-\operatorname{Re}V=\ell_\tau`$ on $`\Sigma_\tau`$ and $`2U_\tau-\operatorname{Re}V\le\ell_\tau`$ on $`\gamma_\tau`$.
(d) $`\rho_\tau(\{|y-y_0|\lt r\})\le C\sqrt r`$, the length of $`\Gamma_\tau`$ is at most $`C`$, and $`|\tau/Z|\le1-c`$ on $`\Gamma_\tau`$, with $`C,c`$ independent of $`\tau`$ in the disc.

For real $`\tau`$ in the disc, $`\Sigma_\tau`$ and $`\rho_\tau`$ are those of Lemma 3.

*Proof.* *Uniform constants.* $`X`$ is analytic near the compact set $`\{\tau_0\}\times\Gamma_{\tau_0}`$. So there are a compact neighbourhood $`\overline N`$ of $`\Gamma_{\tau_0}`$ and $`\delta_0\gt 0`$ such that $`\chi_\tau(y)`$ exists and is analytic in a neighbourhood of $`\overline D\times\overline N`$, $`\overline D=\{|\tau-\tau_0|\le\delta_0\}`$, and stays off $`S_\tau`$. The function

```math
\kappa(\tau,y,s)=\frac{\chi_\tau(y)-\chi_\tau(s)}{y-s}\ (y\ne s),\qquad\kappa(\tau,y,y)=\chi_\tau'(y),
```

is continuous on $`\overline D\times\overline N\times\overline N`$ and equals $`1`$ at $`\tau=\tau_0`$. By uniform continuity there is $`\delta\in(0,\delta_0)`$ with $`|\kappa-1|\le\frac12`$ for $`|\tau-\tau_0|\le\delta`$. This $`\delta`$ is used from now on. So

```math
\tfrac12|y-s|\le|\chi_\tau(y)-\chi_\tau(s)|\le\tfrac32|y-s|\qquad(y,s\in\overline N,\ |\tau-\tau_0|\le\delta).\tag{4.4}
```

In particular $`\chi_\tau`$ is injective, and the length of $`\Gamma_\tau`$ is at most $`\frac32`$ times that of $`\Gamma_{\tau_0}`$.
The distance from $`\chi_\tau(y)`$ to $`S_\tau`$ is continuous and positive on the compact set $`\{|\tau-\tau_0|\le\delta\}\times\Gamma_{\tau_0}`$, so it has a positive minimum $`c`$. The winding number is constant along the homotopy $`\chi_{\tau_0+s(\tau-\tau_0)}`$, $`0\le s\le1`$, which does not meet the segments. This is (a). In the same way $`|\tau/Z(\chi_\tau(y),\tau)|`$ is continuous and less than $`1`$ on this compact set, so its maximum is less than $`1`$.
For the Hölder bound, the flow map $`\psi`$ from $`\tau=0`$ to $`\tau_0`$ is injective and analytic near the compact arc $`\Sigma_0`$ with nonzero derivative. So its difference quotient is continuous and nonzero on $`\Sigma_0\times\Sigma_0`$, and $`|\psi(y)-\psi(s)|\ge c_1|y-s|`$ with $`c_1\gt 0`$. If a disc of radius $`r`$ meets $`\Sigma_\tau`$, its intersection with $`\Sigma_\tau`$ has diameter at most $`2r`$. By (4.4) the preimage in $`\Sigma_0`$ has diameter at most $`4r/c_1`$ and lies in a disc of that radius. So Section 3 gives $`\rho_\tau(\{|y-y_0|\lt r\})\le C\sqrt{4r/c_1}`$. No constant depends on $`\tau`$ in the disc. This is (d).
For real $`\tau`$ the last statement is the group property of the flow.
(b) Transport keeps the zeros of $`q^2`$, so the ends of $`\Sigma_\tau`$ are $`\pm a(\tau)`$ and $`R_\tau`$ is defined. Fix $`y`$ large. Both sides of (b) are analytic in $`\tau`$ in the disc (the left side is $`\int d\rho_{\tau_0}(s)/(y-\chi_\tau(s))`$) and agree for real $`\tau`$ by Lemma 3. So they agree in the disc. Then they agree for all $`y`$ off $`\Sigma_\tau\cup S_\tau`$ by continuation in $`y`$, and on $`S_\tau`$ since the left side is analytic there.
(c) Let $`h=\frac12\operatorname{Re}V-U_\tau`$. It is continuous near $`\Gamma_\tau`$, and $`dh=\operatorname{Re}(q_\tau dy)`$ off $`\Sigma_\tau`$. By transport and continuity in $`\tau`$ of the branch, $`q_\tau dy`$ on the inner side of $`\Sigma_\tau`$ is $`i\pi d\rho_\tau`$ and has real part zero. So $`h=:-\ell_\tau/2`$ is constant on $`\Sigma_\tau`$. On $`\gamma_\tau`$, $`\chi_\tau^*(q_\tau dy)=q_{\tau_0}dy`$, so for $`y\in\gamma_{\tau_0}`$
$`h(\chi_\tau(y))+\ell_\tau/2=\operatorname{Re}\int_a^yq_{\tau_0}ds=h_{\tau_0}(y)\ge0`$, the integral along $`\gamma_{\tau_0}`$. $`\square`$

## 5. Upper bound

Put $`\mathcal E_\tau=\iint\log|y-s|\,d\rho_\tau d\rho_\tau-\int\operatorname{Re}V(y,\tau)\,d\rho_\tau(y)`$.

**Lemma 5.** For $`\tau_0,\delta`$ as in Lemma 4 there is $`C`$ with $`v_n(\tau)\le\mathcal E_\tau+C\frac{\log n}n`$ for all $`|\tau-\tau_0|\lt \delta`$, $`n\ge2`$.

*Proof.* Deform the contour in Lemma 1 to $`\Gamma_\tau`$. By the Andréief identity $`\Delta_n=\frac1{n!}\oint\!\cdots\!\oint\prod_{i\lt j}(y_i-y_j)^2\prod_iW_n(y_i)\frac{dy_i}{2\pi i}`$. On $`\Gamma_\tau`$, $`|W_n|\le Ce^{-n\operatorname{Re}V}`$ by Lemma 4(d). So $`|\Delta_n|\le C^n\sup\exp\big(\sum_{i\ne j}\log|y_i-y_j|-n\sum_i\operatorname{Re}V(y_i)\big)`$, the supremum over $`\Gamma_\tau^n`$.
Let $`r=n^{-2}`$, let $`\mu_i`$ be the uniform probability measure on the circle $`|y-y_i|=r`$ and $`\sigma=\sum\mu_i`$. For distinct $`i,j`$, $`\iint\log|x-y|d\mu_id\mu_j\ge\log|y_i-y_j|`$ since $`\log|\cdot|`$ is subharmonic. For $`i=j`$ the value is $`\log r`$. The signed measure $`\sigma-n\rho_\tau`$ has compact support, total mass zero and finite logarithmic energy, so $`-\iint\log|x-y|d(\sigma-n\rho_\tau)^2\ge0`$ (the classical positivity of the logarithmic energy, for a neutral measure $`\nu`$ it equals $`\frac1{2\pi}\int|\hat\nu(\zeta)|^2|\zeta|^{-2}d^2\zeta`$). Hence

```math
\sum_{i\ne j}\log|y_i-y_j|\le2n\sum_i\int U_\tau d\mu_i-n^2\iint\log|x-y|d\rho_\tau d\rho_\tau+2n\log n .
```

$`\int U_\tau d\mu_i=\int\max(\log|y_i-s|,\log r)d\rho_\tau(s)\le U_\tau(y_i)+\int_0^r\rho_\tau(\{|s-y_i|\lt u\})\frac{du}u\le U_\tau(y_i)+C\sqrt r=U_\tau(y_i)+C/n`$.
With Lemma 4(c) the exponent is at most $`n\sum_i(2U_\tau-\operatorname{Re}V)(y_i)-n^2\iint\log|x-y|d\rho_\tau d\rho_\tau+Cn\log n\le n^2(\ell_\tau-\iint\log|x-y| d\rho_\tau d\rho_\tau)+Cn\log n`$. Integrating Lemma 4(c) over $`\rho_\tau`$ gives $`\ell_\tau=2\iint\log|x-y|d\rho_\tau d\rho_\tau-\int\operatorname{Re}V\,d\rho_\tau`$, so the bracket is $`\mathcal E_\tau`$. $`\square`$

## 6. The energy

**Lemma 6.** There is an analytic function $`\Phi`$ on a complex neighbourhood of $`[0,T_c)`$ with $`\mathcal E_\tau=\operatorname{Re}\Phi(\tau)`$, and for real $`\tau\in(0,T_c)`$, $`\Phi(\tau)=F(\tau)-\log(2\tau)`$. Also $`\mathcal E_0=\frac32-3\log2`$.

*Proof.* *Harmonicity in one disc.* In the disc $`D`$ of Lemma 4, with $`\rho=\rho_{\tau_0}`$,

```math
\mathcal E_\tau=\iint\log|y-s|d\rho d\rho+\operatorname{Re}\Big[\iint\log\frac{\chi_\tau(y)-\chi_\tau(s)}{y-s}d\rho d\rho-\int V(\chi_\tau(y),\tau)d\rho\Big].
```

The quotient is the function $`\kappa`$ of Lemma 4, analytic in $`\tau`$ with $`|\kappa-1|\le\frac12`$, so its principal logarithm is analytic in $`\tau`$ and bounded, and the bracket is analytic in $`\tau`$ (a continuous branch of $`V`$ along $`\Sigma_{\tau_0}`$ is used). Write $`\Phi_D`$ for the bracket plus the first integral. So $`\operatorname{Re}\Phi_D=\mathcal E_\tau`$ in $`D`$, where $`\mathcal E_\tau`$ is formed with the measure $`\rho_\tau`$ of this disc. The discs are glued after (6.2).

*Derivative.* Differentiating, and using that $`\rho_\tau`$ is the image measure,

```math
\Phi_D'(\tau)=\iint\frac{X(y)-X(s)}{y-s}d\rho_\tau d\rho_\tau-\int V'X\,d\rho_\tau-\int\partial_\tau V\,d\rho_\tau .
```

For $`f`$ analytic near $`\Sigma_\tau`$ and a small loop $`C`$ around $`\Sigma_\tau`$, with $`\omega=\int d\rho_\tau(s)/(y-s)`$, residues give

```math
\iint\frac{f(y)-f(s)}{y-s}d\rho_\tau d\rho_\tau-\int V'f\,d\rho_\tau=\frac1{2\pi i}\oint_Cf(\omega^2-V'\omega)dy=\frac1{2\pi i}\oint_Cf\Big(q^2-\frac{V'^2}4\Big)dy=0,\tag{6.1}
```

as $`\omega=\frac12V'-q`$ and $`q^2=(y^2-a^2)M^2`$, $`V'`$ and $`f`$ are analytic inside $`C`$. With $`f=X`$: $`\Phi_D'=-\int\partial_\tau V\,d\rho_\tau`$. With $`f=y`$: $`\int yV'd\rho_\tau=1`$.

Let $`\tau\gt 0`$ be real and $`x=y/\tau`$. $`V=2iy+2\log\tau+2\log z(y/\tau)`$ gives $`\partial_\tau V=\frac2\tau-\frac{2x}{\tau\sqrt{x^2-1}}`$. The virial identity reads $`1=\int\big(2iy+\frac{2x}{\sqrt{x^2-1}}\big)d\rho_\tau`$. So $`\Phi_D'=-\frac2\tau+\frac1\tau\big(1-2i\int y\,d\rho_\tau\big)=-\frac1\tau-2i\int x\,d\rho_\tau`$.
$`\int x\,d\rho_\tau`$ is the coefficient of $`x^{-2}`$ in $`i\tau+(x^2-1)^{-1/2}-Q`$, that is, minus the coefficient in $`Q=x\big(1-\frac{b^2}{2x^2}-\dots\big)\frac i\pi\big(\frac{\pi\tau}x+\frac{I}{x^3}+\dots\big)`$ with $`I=\int_{-1}^1\frac{s^2ds}{\sqrt{1-s^2}\sqrt{b^2-s^2}}=2b(K-E)`$. So
$`\int x\,d\rho_\tau=\frac{i\tau b^2}2-\frac i\pi2b(K-E)=\frac{ib}\pi(2E-K)`$, using $`\tau b^2=\frac{2}{\pi}bK`$. Hence

```math
\Phi_D'(\tau)=\frac{2(2E-K)}{\pi k}-\frac1\tau\qquad(\tau\in D\text{ real, }\tau\gt 0).\tag{6.2}
```

*Gluing.* The right side of (6.2) does not depend on $`D`$. Every disc $`D`$ is centred at a point of $`[0,T_c)`$ and so contains an interval of positive real numbers. If two discs $`D_1,D_2`$ meet, their intersection is convex and symmetric about $`\mathbb R`$, and its real points form an open interval with positive right end. So $`\Phi_{D_1}'=\Phi_{D_2}'`$ on an interval, hence on $`D_1\cap D_2`$. The local derivatives define one analytic function $`\Psi`$ on the union $`\mathcal U`$ of the discs. $`\mathcal U`$ is simply connected, since it meets the real line in an interval and each vertical line in a segment symmetric about $`\mathbb R`$ or not at all. Put $`\Phi(\tau)=\mathcal E_0+\int_0^\tau\Psi\,d\sigma`$ on $`\mathcal U`$.
On each disc $`\operatorname{Re}\Phi-\operatorname{Re}\Phi_D`$ is a real constant $`c_D`$. If $`D_1`$ and $`D_2`$ meet, they share positive real points, where $`\mathcal E_\tau`$ is the same for both by the last statement of Lemma 4. So $`c_{D_1}=c_{D_2}`$. For the disc centred at $`0`$ the constant is $`0`$, because $`\operatorname{Re}\Phi(0)=\mathcal E_0`$. $`\mathcal U`$ is connected, so all $`c_D=0`$ and $`\operatorname{Re}\Phi=\mathcal E_\tau`$ in every disc. In particular Lemma 5 may be used with $`\operatorname{Re}\Phi`$ in every disc, and for finitely many discs with one constant $`C`$.

*Value at 0.* $`\ell_0=-2\log2`$ by Lemma 3. $`\int y\,d\rho_0`$ is the $`y^{-2}`$ coefficient of $`i+\frac1y-\frac{i\sqrt{y^2-1}}y`$, that is $`\frac i2`$. So $`\int\operatorname{Re}V\,d\rho_0=\operatorname{Re}(2i\cdot\frac i2)+2\log2+2U_0(0)=-1+2\log2+2(\log2-1)=4\log2-3`$ by (4.3). From Lemma 5, $`\iint\log|x-y|d\rho_0d\rho_0=\frac12(\ell_0+\int\operatorname{Re}V d\rho_0)`$, so $`\mathcal E_0=\frac12(\ell_0-\int\operatorname{Re}Vd\rho_0)=\frac32-3\log2`$.

*Integration.* With $`K'=\frac{E}{k(1-k^2)}-\frac Kk`$, $`E'=\frac{E-K}k`$ one finds $`\frac d{dk}\big(2KE-\frac{K^2}2\big)=\frac{(2E-K)E}{k(1-k^2)}-\frac{K^2}k`$, and $`\frac d{dk}\big(\log k+\sum\frac{e_jk^{2j}}{2j}\big)=\frac{\hat K^2}k=\frac4{\pi^2}\frac{K^2}k`$. So (0.1) has $`\frac{dF}{dk}=\frac4{\pi^2}\frac{(2E-K)E}{k(1-k^2)}`$, and with $`\frac{d\tau}{dk}=\frac2\pi\frac E{1-k^2}`$, $`F'(\tau)=\frac{2(2E-K)}{\pi k}`$. So $`F-\log(2\tau)-\Phi`$ is constant on $`(0,T_c)`$. As $`\tau\to0`$, $`k/\tau\to1`$ and $`F-\log(2\tau)\to\frac4{\pi^2}\cdot\frac{3\pi^2}8-3\log2=\frac32-3\log2=\Phi(0)`$. $`\square`$

**Lemma 7.** $`F`$ is increasing on $`(0,T_c]`$. *Proof.* $`2E-K`$ is decreasing in $`k`$, and it is positive at $`k(T_c)`$ (enclosed by the checker: $`k(T_c)\in[0.8744570070,0.8744570071]`$, and $`\frac2\pi(2E-K)\gt 0.139`$ there). So $`F'\gt 0`$. $`\square`$

## 7. Lower bound and end of the proof

**Lemma 8.** Let $`\Omega`$ be a bounded convex open set, $`S\subset\Omega`$ a compact segment, $`0\in S`$. There is $`C=C(\Omega,S)`$ such that for every $`w\ge0`$ on $`\Omega`$ of the form $`w=u-\kappa\log|f|`$ with $`u`$ harmonic, $`\kappa\gt 0`$, $`f\not\equiv0`$ analytic in a neighbourhood of $`\overline\Omega`$ and $`u`$ harmonic there, one has $`\int_Sw\,|ds|\le C\,w(0)`$.

*Proof.* Map $`\Omega`$ conformally to the unit disc with $`0\mapsto0`$. $`S`$ goes to a smooth arc $`S'`$ in $`|z|\le r\lt 1`$ and $`|ds|`$ is comparable to arc length. So consider the unit disc. $`f`$ has finitely many zeros $`\zeta_j`$ in $`\Omega`$, and $`w=\kappa\sum_jg(z,\zeta_j)+H(z)`$, $`g(z,\zeta)=\log\big|\frac{1-\bar\zeta z}{z-\zeta}\big|`$, where $`H`$ is harmonic in the open disc. $`H\ge0`$: $`g(\cdot,\zeta_j)`$ tends to $`0`$ at the boundary, $`w\ge0`$, so $`\liminf H\ge0`$ there. The function $`f`$ may also vanish at points of $`\partial\Omega`$. Such zeros are not among the $`\zeta_j`$, they only make $`H`$ tend to $`+\infty`$ there, and the bound $`\liminf H\ge0`$ still holds at every boundary point, so the minimum principle gives $`H\ge0`$. Harnack's inequality gives $`H\le\frac{1+r}{1-r}H(0)`$ on $`S'`$. It remains to bound $`\int_{S'}g(z,\zeta)|dz|\le Cg(0,\zeta)=C\log\frac1{|\zeta|}`$.
Let $`r'=\frac{1+r}2`$. If $`|\zeta|\le r'`$, then $`\log\frac1{|\zeta|}\ge\log\frac1{r'}\gt 0`$ and $`\int_{S'}g|dz|\le\int_{S'}\log\frac2{|z-\zeta|}|dz|\le C`$. If $`r'\lt |\zeta|\lt 1`$ and $`|z|\le r`$, then $`\zeta\mapsto g(z,\zeta)`$ is harmonic in $`r'\lt |\zeta|\lt 1`$, zero on $`|\zeta|=1`$ and at most $`\log\frac{2}{r'-r}`$ on $`|\zeta|=r'`$. By the maximum principle $`g(z,\zeta)\le\log\frac{2}{r'-r}\cdot\log\frac1{|\zeta|}/\log\frac1{r'}`$. $`\square`$

**Proof of the Theorem.** Fix $`T\lt T_c`$. Cover $`[0,T]`$ by finitely many discs of Lemma 4 and let $`\Omega`$ be a convex neighbourhood $`\{\operatorname{dist}(\tau,[0,T])\lt \delta'\}`$ whose closure lies in their union. By Lemmas 5 and 6 there is $`C`$ with

```math
w_n(\tau):=\operatorname{Re}\Phi(\tau)+C\tfrac{\log n}n-n^{-2}\log|\Delta_n(\tau)|\ge0\quad\text{on }\overline\Omega .\tag{7.1}
```

*Upper bound for $`P_n(T)`$.* For $`0\lt \tau\le T`$, by Lemma 1 and (7.1), $`n^{-2}\log|D_n(2n\tau)|=\log(2\tau)+v_n(\tau)\le F(\tau)+C\frac{\log n}n\le F(T)+C\frac{\log n}n`$, by Lemma 7. At $`\tau=0`$, $`D_n=0`$. So $`I_n(T)\ge-2F(T)-2C\frac{\log n}n`$.

*Lower bound for $`P_n(T)`$.* By (1.2) and Lemma 6, $`w_n(0)=\mathcal E_0-v_n(0)+C\frac{\log n}n\le C'\frac{\log n}n`$. The function $`\Delta_n`$ is entire and $`\Delta_n(0)\neq0`$. Lemma 8 gives

```math
\int_0^Tw_n(\tau)d\tau\le C''\frac{\log n}n.\tag{7.2}
```

For $`0\lt \delta\lt T/2`$ there is $`\tau_n\in[T-\delta,T]`$ with $`w_n(\tau_n)\le\frac{C''\log n}{\delta n}`$. Then

```math
n^{-2}\log|D_n(2n\tau_n)|=F(\tau_n)+C\tfrac{\log n}n-w_n(\tau_n)\ge F(T)-C_1\delta-\frac{C''\log n}{\delta n},\qquad C_1=\sup_{[T/2,T]}F'.
```

Take $`\delta=c\sqrt{\log n/n}`$. So $`I_n(T)\le-2F(T)+C_T\sqrt{\log n/n}`$. For small $`n`$ the bound holds after increasing $`C_T`$, since $`P_n(T)\gt 0`$.

*The integral statement* is (7.2), because $`n^{-2}\log|D_n(2n\tau)|-F(\tau)=C\frac{\log n}n-w_n(\tau)`$.

*Time average.* The average over $`[0,2nT]`$ is at most $`P_n(T)`$. By (7.2) the set of $`\tau\in[T-\delta,T]`$ with $`w_n\le\frac{2C''\log n}{\delta n}`$ has measure at least $`\delta/2`$. So the average is at least $`\frac{\delta}{2T}\exp\big(2n^2(F(T)-C_1\delta-\frac{2C''\log n}{\delta n})\big)`$, and the same $`\delta`$ gives the same rate. $`\square`$

The case $`T=1`$ is allowed because $`B(1)\lt 0`$, that is $`1\lt T_c`$.

## 8. What rests on what

- The numbers $`k(1)`$, $`F(1)`$, $`B(1)`$, $`T_c`$ and the sign in Lemma 7 are enclosed in `verify.py` with outward rounded integer arithmetic. The series are truncated at $`N`$ terms. The tail bounds use $`0\lt c_j^2\le1`$ and $`0\lt e_j\le1`$. The second holds because $`c_i^2\le c_i`$ and $`\sum_ic_ic_{j-i}=1`$ (the coefficients of $`(1-x)^{-1/2}\cdot(1-x)^{-1/2}`$). For $`m=k^2\lt 1`$ the tail of $`\sum c_j^2m^j`$ after $`j=N`$ is at most $`m^{N+1}/(1-m)`$, and the same bound holds for the other series, whose coefficients are smaller. $`E`$ is computed from $`\frac2\pi E=1-\sum_{j\ge1}\frac{c_j^2m^j}{2j-1}`$.
- Everything else is proved above. The floating point tests in `verify.py` (flow, energies, finite determinants) are consistency tests and not part of the proof.

## 9. What stays open

- Whether $`t=2n`$ is the exact maximiser for every $`n`$, and convergence of the rate at each single fixed $`\tau`$. The proof gives convergence of the integral over $`\tau`$, and the maximum and the average over the window.
- The size of the correction. Numerics suggest order $`1/n`$. The proof gives $`O(\sqrt{\log n/n})`$ from above and $`O(\log n/n)`$ from below.
- Windows with $`T\ge T_c`$. At $`T_c`$ the bound $`B\lt 0`$ is lost and this construction ends. Numerically the arc $`\Sigma_\tau`$ reaches $`S_\tau`$ there. We do not prove that, and we claim nothing for $`T\ge T_c`$.
