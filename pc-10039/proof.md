# Two (in fact three) isochronal steady Euler flows in one vessel

## 0. Statement

For $`0\lt \varepsilon\le 1`$ and $`1/4\le\alpha\le 3/5`$ let $`M_{\alpha,\varepsilon}`$ be the region inside the curve

```math
\theta\mapsto\Big(\cos\theta,\ \varepsilon\big(\sin\theta-\tfrac{2\alpha}{3}\sin^3\theta\big)\Big).
```

Equivalently $`|y|\lt \varepsilon\big(\sqrt{1-x^2}-\tfrac{2\alpha}{3}(1-x^2)^{3/2}\big)`$ and $`|x|\lt 1`$. The curve is closed, simple and real analytic. Its velocity is $`(-\sin\theta,\varepsilon\cos\theta(1-2\alpha\sin^2\theta))`$. This is nonzero, because $`\sin\theta=0`$ forces $`\cos\theta=\pm1`$ and then the second entry is $`\pm\varepsilon`$. So $`M_{\alpha,\varepsilon}`$ is a smooth bounded simply connected vessel, symmetric under $`x\to-x`$ and $`y\to-y`$. It has one hump on top for $`\alpha\le 1/2`$ and two humps for $`\alpha\gt 1/2`$.

**Theorem.** There is $`\delta_*\gt 0`$ such that for every $`\delta\in(0,\delta_*]`$ there is $`\varepsilon(\delta)\gt 0`$ with the following property. For every $`\varepsilon\in(0,\varepsilon(\delta))`$ there is $`\alpha\in(1/2-\delta,1/2+\delta)`$ such that $`M_{\alpha,\varepsilon}`$ carries three isochronal steady Euler flows, smooth up to the wall, no two of which are constant multiples of one another. One is symmetric under $`x\to-x`$. The other two are not, and they are mirror images of each other.

So the answer to the question is yes, two such flows can exist. Open Question 4 of Drivas and Elgindi (arXiv:2203.17221), "For each simply connected domain $`M\subset\mathbb{R}^2`$, is there at most one (modulo scaling) smooth isochronal flow?", has the answer no.

The number $`\varepsilon(\delta)`$ is not computed. The proof is by hand. No step uses numerical evidence.

**Plan.** Section 1 turns the problem into one for the stream function. Section 2 gives an explicit flow in the limit $`\varepsilon\to0`$, and Section 3 corrects it to every order in $`\varepsilon^2`$. Section 4 proves the coercivity estimates. Sections 5 and 6 set up unknowns and linear theory. Section 7 gives exact symmetric flows. Section 8 proves smoothness. Section 9 shows that the lowest odd eigenvalue of the linearised operator changes sign and that off-centre flows branch off.

**Conventions.** $`C`$ denotes a constant that may change from line to line. "Polynomially bounded" means bounded by $`C\varepsilon^{-K}`$ with $`C,K`$ independent of $`\varepsilon`$ and $`\alpha`$. When an order $`J`$ of approximation is present, $`C`$ may depend on $`J`$, but $`K`$ never does (Section 5 explains why). A function is even-even if it is even in $`x`$ and even in the second variable. $`\langle f\rangle(R)=\frac1{2\pi}\int_0^{2\pi}f(R\cos\tau,R\sin\tau)\,d\tau`$ is the circle mean. "Zero mean" means $`\langle f\rangle=0`$ for (almost) every $`R`$.

## 1. Reduction to the stream function

**Lemma 1.** Let $`M`$ be a smooth bounded simply connected vessel and $`\psi\in C^\infty(\bar M)`$ with $`\psi=0`$ on $`\partial M`$, $`\psi\gt 0`$ in $`M`$, exactly one critical point in $`\bar M`$, a nondegenerate maximum. Suppose $`\Delta\psi=F(\psi)`$ for some function $`F`$, and $`|\{\psi\gt s\}|=|M|(1-s/I)`$ for $`0\le s\le I=\max\psi`$. Then $`u=\nabla^\perp\psi`$ is a smooth nonzero steady Euler flow tangent to the wall, and it is isochronal with period $`T=|M|/I`$.

*Proof.* $`u`$ is divergence free and tangent to the wall. The curl of $`u\cdot\nabla u`$ is $`u\cdot\nabla\Delta\psi=\nabla^\perp\psi\cdot\nabla F(\psi)=0`$. (Away from the critical point $`F`$ is smooth, and at the critical point $`u=0`$.) As $`M`$ is simply connected, $`u\cdot\nabla u=-\nabla P`$. For $`0\le s\lt I`$ the level set $`\{\psi=s\}`$ is one closed curve without critical points, so it is one periodic orbit. Its period is $`\oint d\ell/|\nabla\psi|=-\frac{d}{ds}|\{\psi\gt s\}|=|M|/I`$. The critical point is fixed. So the particle map at time $`T`$ is the identity. $`\square`$

## 2. The limit flow

Put $`\rho=x^2+p^2`$, $`q=1-\rho`$ and let $`D=\{\rho\lt 1\}`$. Define

```math
Y_\alpha(x,p)=(1-\alpha+\alpha x^2)p+\tfrac{\alpha}{3}p^3,\qquad j=\partial_pY_\alpha=1-\alpha+\alpha\rho=1-\alpha q,\qquad \nu=1/j .
```

For $`\alpha\le3/5`$ we have $`j\ge 2/5`$ for all $`(x,p)`$. So $`(x,p)\mapsto(x,Y_\alpha)`$ is an analytic diffeomorphism from $`\bar D`$ onto a closed region $`\bar D'_\alpha`$. At $`\rho=1`$ we get $`Y_\alpha=p-\frac{2\alpha}3p^3`$, so $`M_{\alpha,\varepsilon}=\{(x,\varepsilon Y):(x,Y)\in D'_\alpha\}`$. Below we use the coordinates $`(x,Y)`$ with $`y=\varepsilon Y`$, and $`(x,p)`$ as a chart for them. $`\partial_Y`$ and $`\partial_x`$ are taken in the coordinates $`(x,Y)`$, so $`\partial_Y=\nu\partial_p`$.

**Lemma 2.** Let $`\psi_0=q-\alpha q^2/2`$ and $`I_1=1-\alpha/2`$. Then $`\partial_Y\psi_0=-2p`$ and $`\partial_Y^2\psi_0=-2/j=F_0(\psi_0)`$ with $`F_0`$ smooth near $`[0,I_1]`$. Moreover $`|\{\psi_0\gt s\}|=\pi(I_1-s)`$ in the measure $`dx\,dY`$, and $`F_0'(\psi_0)=-2\alpha/j^3`$.

*Proof.* $`\partial_p\psi_0=(1-\alpha q)(-2p)=-2pj`$. Divide by $`j`$. Then $`\partial_Y(-2p)=-2/j`$. As $`\psi_0`$ is strictly increasing in $`q`$ with $`d\psi_0/dq=j\gt 0`$, $`-2/j`$ is a smooth function of $`\psi_0`$. Its derivative is $`\nu\frac{d}{dq}(-2(1-\alpha q)^{-1})=-2\alpha\nu^3`$. The area of $`\{\rho\lt \rho_0\}`$ is $`\pi\int_0^{\rho_0}j\,d\rho`$, and $`d\psi_0/d\rho=-j`$. $`\square`$

The equation $`\Delta\psi=F(\psi)`$ in $`M_{\alpha,\varepsilon}`$ reads $`\partial_Y^2\psi+\varepsilon^2\partial_x^2\psi=\varepsilon^2F(\psi)`$. At $`\varepsilon=0`$ it is solved by $`\psi_0`$. The linearisation of $`\partial_Y^2\psi-F_0(\psi)`$ at $`\psi_0`$ is

```math
\mathcal L\varphi=\partial_Y^2\varphi+2\alpha\nu^3\varphi=\nu\big[\partial_p(\nu\,\partial_p\varphi)+2\alpha\nu^2\varphi\big].\tag{2.1}
```

As $`dx\,dY=j\,dx\,dp`$, for $`\varphi=0`$ on $`\partial D`$ we have $`-\int\varphi\mathcal L\varphi\,dx\,dY=\mathcal B_\alpha(\varphi)`$ with

```math
\mathcal B_\alpha(\varphi)=\int_D\big(\nu\varphi_p^2-2\alpha\nu^2\varphi^2\big)\,dx\,dp.\tag{2.2}
```

## 3. Approximate flows to every order

Smooth even-even functions on a neighbourhood of $`\bar D`$ are the smooth functions of $`(x^2,p^2)`$ (Whitney's theorem on even functions). On $`C^\infty([0,1])`$ define

```math
(\mathcal Au)(t)=\frac1{2\pi}\int_0^{2\pi}u(t\cos^2\tau)\,d\tau,\qquad(\mathcal B\kappa)(t)=\int_0^1\kappa(t(1-s^2))\,ds .
```

(The letter $`\mathcal B`$ without index is used only in this section.) On monomials, $`\mathcal At^n=c_nt^n`$ with $`c_n=\binom{2n}n4^{-n}`$ and $`\mathcal Bt^n=d_nt^n`$ with $`d_n=\int_0^1(1-s^2)^nds`$, and $`c_nd_n=1/(2n+1)`$. So $`(1+2t\frac d{dt})\mathcal A\mathcal B=\mathcal A\mathcal B(1+2t\frac d{dt})=1`$ on polynomials, and $`\mathcal A,\mathcal B`$ and $`t\frac{d}{dt}`$ commute. All these operators are continuous on $`C^\infty([0,1])`$ and polynomials are dense, so $`\mathcal A`$ and $`\mathcal B`$ are bijective on $`C^\infty([0,1])`$ with inverses $`(1+2t\frac d{dt})\mathcal B`$ and $`(1+2t\frac d{dt})\mathcal A`$.

**Lemma 3.** Let $`f`$ be smooth and even-even near $`\bar D`$, and $`m\in C^\infty([0,1])`$ with $`m(1)=0`$. There are a smooth even-even $`\varphi`$ on $`\bar D`$ and $`G\in C^\infty([0,1])`$ with

```math
\mathcal L\varphi=f+G(\rho),\qquad\langle\varphi\rangle=m(\rho),\qquad\varphi=0\ \text{on}\ \partial D .
```

The construction is linear in $`(f,m)`$, continuous in the $`C^\infty`$ topology, and smooth in $`\alpha\in[1/4,3/5]`$.

*Proof.* *Step 1.* Extend $`f`$ smoothly and evenly to $`[-1,1]^2`$ and solve $`\mathcal L\varphi_a=f`$ there as an ordinary differential equation in $`p`$ with $`\varphi_a=\partial_p\varphi_a=0`$ at $`p=0`$. As $`j\geq 2/5`$ on the square, $`\varphi_a`$ is smooth, and it is even-even. It remains to find $`\varphi'=\varphi-\varphi_a`$ with $`\mathcal L\varphi'=G`$, $`\langle\varphi'\rangle=m':=m-\langle\varphi_a\rangle`$ and $`\varphi'=-\varphi_a`$ on $`\partial D`$. Note that $`m'(1)=-\langle\varphi_a\rangle(1)`$.

*Step 2 (correct the mean).* Let $`\bar e=1-\alpha+\alpha x^2-\alpha p^2`$. A direct computation gives $`\nu\bar e_p=-2\alpha p\nu`$ and $`\partial_p(-2\alpha p\nu)=-2\alpha\nu+4\alpha^2p^2\nu^2=-2\alpha\nu^2(j-2\alpha p^2)=-2\alpha\nu^2\bar e`$. So $`\mathcal L(a(x)\bar e)=0`$ for every function $`a`$. Let $`a(x)=u(x^2)`$ and $`m_0=\langle a\rangle=\mathcal Au`$. On monomials $`u=t^n`$ we have $`\bar e=1-\alpha-\alpha\rho+2\alpha x^2`$ and $`c_{n+1}=c_n\frac{2n+1}{2n+2}`$, so

```math
\langle x^{2n}\bar e\rangle=c_n\Big[(1-\alpha)\rho^n+\alpha\tfrac n{n+1}\rho^{n+1}\Big],\quad\text{hence}\quad\langle a\bar e\rangle=j\,m_0-\alpha\int_0^\rho m_0 .
```

The second formula holds for all $`u\in C^\infty`$ by density. With $`\mathcal M=\int_0^\rho m_0`$ and $`j'=\alpha`$, the equation $`\langle a\bar e\rangle=m'`$ is $`j\mathcal M'-\alpha\mathcal M=m'`$, that is $`j^2(\mathcal M/j)'=m'`$. It is solved by $`\mathcal M=j\int_0^\rho m'/j^2`$. Take $`m_0=\mathcal M'`$ and $`u=\mathcal A^{-1}m_0`$. Now $`\varphi''=\varphi'-a\bar e`$ must satisfy $`\mathcal L\varphi''=G`$, $`\langle\varphi''\rangle=0`$ and $`\varphi''=b`$ on $`\partial D`$, where $`b=-\varphi_a-a\bar e`$ on $`\partial D`$. By Step 1, $`b`$ is a smooth function of $`p^2`$ on $`\partial D`$ (put $`x^2=1-p^2`$). Its circle mean is $`\langle b\rangle=m'(1)-m'(1)=0`$.

*Step 3 (correct the wall values).* For $`k\in C^\infty([0,1])`$ let

```math
\varphi_k=-\mathcal K(\rho)+2p\int_0^pk(x^2+r^2)\,dr,\qquad\mathcal K(\rho)=\int_0^\rho k .
```

Then $`\partial_p\varphi_k=2\int_0^pk(x^2+r^2)dr`$ and, with $`\partial_p\nu=-2\alpha p\nu^2`$, $`\partial_p(\nu\partial_p\varphi_k)+2\alpha\nu^2\varphi_k=2\nu k-2\alpha\nu^2\mathcal K`$. This is a function of $`\rho`$, so $`\mathcal L\varphi_k=G(\rho)`$. The mean of $`\varphi_k`$ is zero. Indeed let $`w=\int_0^pk(x^2+r^2)dr`$. By the divergence theorem on the disc of radius $`R`$, $`\int_0^{2\pi}p\,w\,d\tau=\int_{\{\rho\lt R^2\}}\partial_pw\,dx\,dp=\int_{\{\rho\lt R^2\}}k=\pi\mathcal K(R^2)`$, so $`\langle2pw\rangle=\mathcal K`$. On $`\partial D`$, with $`k(s)=\kappa(1-s)`$ and $`t=p^2`$,

```math
\varphi_k=-\mathcal K(1)+2p\int_0^p\kappa(p^2-r^2)\,dr=-\mathcal K(1)+2t\,(\mathcal B\kappa)(t).
```

Write $`b=b(0)+t\,b_1(t)`$ with $`b_1`$ smooth, and choose $`\kappa=\frac12\mathcal B^{-1}b_1`$. Then $`\varphi_k-b`$ is constant on $`\partial D`$. Both have circle mean zero, so the constant is zero. Take $`\varphi''=\varphi_k`$. All steps are linear, continuous, and smooth in $`\alpha`$. $`\square`$

**Proposition 4.** For every integer $`J\ge0`$ there are $`\varepsilon_J\gt 0`$ and a family of even-even functions $`\psi_{app}=\psi_{app}(\alpha,\varepsilon)`$ on $`\bar D'_\alpha`$, smooth jointly in the space variables, $`\alpha\in[1/4,3/5]`$ and $`\varepsilon^2\in[0,\varepsilon_J^2]`$, such that
(a) $`\psi_{app}=\psi_0`$ at $`\varepsilon=0`$, $`\psi_{app}=0`$ on the wall, $`\psi_{app}\gt 0`$ inside, and the centre is the only critical point, a nondegenerate maximum,
(b) $`|\{\psi_{app}\gt s\}|=\pi(I_1-s)`$ for $`0\le s\le I_1`$, in the measure $`dx\,dY`$,
(c) $`\partial_Y^2\psi_{app}+\varepsilon^2\partial_x^2\psi_{app}=G_{app}(\psi_{app})+\varepsilon^{2J+2}r`$, where $`G_{app}`$ is smooth near $`[0,I_1]`$, $`G_{app}-F_0=O(\varepsilon^2)`$ in $`C^1`$, and $`r`$ is smooth jointly in all variables.

*Proof.* *Area functions.* Let $`\psi(\cdot,\lambda)`$ be a smooth family of even-even functions that vanish on the wall and are close to $`\psi_0`$ in $`C^\infty`$, with parameter $`\lambda=(\alpha,\varepsilon^2)`$. Then the centre is the only critical point. We claim that $`W(v,\lambda)=|\{\psi\gt \max\psi-v\}|`$ is smooth in $`(v,\lambda)`$ for $`0\le v\le\max\psi`$, up to $`v=0`$.

Near the centre Taylor's formula with integral remainder gives $`\max\psi-\psi(\zeta)=\langle\mathcal Q(\zeta,\lambda)\zeta,\zeta\rangle`$ for $`\zeta=(x,Y)`$, where $`\mathcal Q`$ is a smooth symmetric matrix, positive definite near $`\zeta=0`$. Put $`\Xi(\zeta,\lambda)=\mathcal Q^{1/2}\zeta`$. Its derivative at $`\zeta=0`$ is $`\mathcal Q(0,\lambda)^{1/2}`$, so $`\Xi`$ is a smooth chart near $`0`$, smooth in $`\lambda`$, and $`\psi=\max\psi-|\Xi|^2`$. Let $`\mathcal J(\cdot,\lambda)`$ be the Jacobian of the inverse chart. In polar coordinates, with $`w`$ the squared radius,

```math
W(v,\lambda)=\int_{|\eta|^2\lt v}\mathcal J(\eta,\lambda)\,d\eta=\frac12\int_0^v\Big(\int_0^{2\pi}\mathcal J(\sqrt w\,e^{i\theta},\lambda)\,d\theta\Big)dw .
```

The inner integral is a smooth function of $`\varrho=\sqrt w`$ that is even in $`\varrho`$, because $`\varrho\to-\varrho`$ is the shift $`\theta\to\theta+\pi`$. By Whitney's theorem it is a smooth function of $`(w,\lambda)`$ for $`w\ge0`$. So $`W`$ is smooth for small $`v\ge0`$. For $`v`$ bounded away from zero, $`\nabla\psi\ne0`$ on the level curve and $`\partial_vW=\oint d\ell/|\nabla\psi|`$. The level curves are parametrised smoothly by the flow of $`-\nabla\psi/|\nabla\psi|^2`$, so $`W`$ is smooth there too. By Seeley's extension operator, which is linear, continuous and keeps smoothness in parameters, we extend $`W`$ slightly beyond both ends $`v=0`$ and $`v=\max\psi`$. In the variable $`s=\max\psi-v`$ the area function is then a smooth function of $`(s,\lambda)`$ on a fixed neighbourhood of $`[0,I_1]`$, also when $`\max\psi\lt I_1`$.

We construct by induction $`\psi^{(i)}=\psi_0+\varepsilon^2\varphi_1+\dots+\varepsilon^{2i}\varphi_i`$ and $`F^{(i)}=F_0+\varepsilon^2G_1+\dots+\varepsilon^{2i}G_i`$, with $`\varphi_l`$ smooth, even-even and zero on $`\partial D`$, such that

```math
\partial_Y^2\psi^{(i)}+\varepsilon^2\partial_x^2\psi^{(i)}-F^{(i)}(\psi^{(i)})=\varepsilon^{2i+2}(f_i+O(\varepsilon^2)),\qquad |\{\psi^{(i)}\gt s\}|=\pi(I_1-s)+\varepsilon^{2i+2}(m_i(s)+O(\varepsilon^2)),
```

in the $`C^\infty`$ sense, with $`f_i`$ smooth even-even. For $`i=0`$ this is Lemma 2, with $`f_0=\partial_x^2\psi_0`$ and $`m_0=0`$. (The vector field $`\partial_x`$ at fixed $`Y`$ is $`\partial_x-\nu(\partial_xY_\alpha)\partial_p`$, so it is smooth and $`\partial_x^2`$ keeps parity.) As $`\psi^{(i)}=0`$ on the wall, the area at $`s=0`$ is exactly $`\pi I_1`$, so $`m_i=0`$ at $`s=0`$. Adding $`\varepsilon^{2i+2}\varphi_{i+1}`$ and $`\varepsilon^{2i+2}G_{i+1}`$ changes the coefficients of $`\varepsilon^{2i+2}`$ to $`f_i+\mathcal L\varphi_{i+1}-G_{i+1}(\psi_0)`$ and to $`m_i+\pi\langle\varphi_{i+1}\rangle`$. The second statement is the first variation of area $`\oint\varphi\,d\ell/|\nabla\psi_0|`$. Its measure on the circle is $`\pi\frac{d\tau}{2\pi}`$, because $`dx\,dY=j\,dx\,dp`$ and $`\psi_0`$ depends only on $`\rho`$ with $`d\psi_0=-j\,d\rho`$. For $`s\lt I_1`$ the extension of the area function plays no role when $`\varepsilon`$ is small, and $`s=I_1`$ follows by continuity. Both coefficients vanish if we choose $`\varphi_{i+1},G_{i+1}`$ by Lemma 3 with $`f=-f_i`$ and $`m=-m_i/\pi`$, viewed as a function of $`\rho`$. This closes the induction.

Finally let $`g(s)=I_1-\frac1\pi|\{\psi^{(J)}\gt s\}|`$ (extended as above) and $`\psi_{app}=g(\psi^{(J)})`$. Then $`g(0)=0`$ and $`g-\mathrm{id}=O(\varepsilon^{2J+2})`$ in $`C^\infty`$ on the range of $`\psi^{(J)}`$. For $`s\le I_1`$ this is the induction statement. The range may exceed $`I_1`$, but only by $`O(\varepsilon^2)`$. There the lower Taylor coefficients of $`g-\mathrm{id}`$ in $`\varepsilon^2`$ are smooth functions of $`s`$ that vanish for $`s\le I_1`$, so with all derivatives they are smaller than any power of $`\varepsilon`$. Since $`|\{\psi_{app}\gt g(s)\}|=|\{\psi^{(J)}\gt s\}|=\pi(I_1-g(s))`$, (b) holds. (c) holds with $`G_{app}=F^{(J)}`$, because composing with $`g`$ changes every term by $`O(\varepsilon^{2J+2})`$. (a) holds for small $`\varepsilon`$, since $`\psi_0`$ has these properties and they are stable. $`\square`$

## 4. Coercivity

**Lemma 5 (trace identity).** Let $`0\lt r_0\le1`$. Let $`\varphi`$ be even-even on $`D_{r_0}=\{\rho\lt r_0^2\}`$ with $`\varphi,\varphi_p\in L^2(D_{r_0})`$ and zero circle means. Then for almost every $`X\in(0,r_0)`$, with $`s=\sqrt{X^2-x^2}`$,

```math
\varphi(X,0)=-\frac2\pi\int_0^X\int_0^{\pi/2}\varphi_p(x,s\sin\beta)\,\sin\beta\,\frac Xs\,d\beta\,dx,\qquad \|\varphi(\cdot,0)\|_{L^2(0,r_0)}^2\le \frac{\pi r_0}{2}\,\|\varphi_p\|^2_{L^2(D_{r_0}\cap\{x,p\gt 0\})}.
```

*Proof.* Multiply $`0=\frac2\pi\int_0^R\varphi(x,\sqrt{R^2-x^2})\frac{dx}{\sqrt{R^2-x^2}}`$ by $`R/\sqrt{X^2-R^2}`$ and integrate over $`0\lt R\lt X`$. For fixed $`x`$ substitute $`\sqrt{R^2-x^2}=s\sin\beta`$. Then $`R\,dR=s^2\sin\beta\cos\beta\,d\beta`$ and $`\sqrt{X^2-R^2}=s\cos\beta`$. This gives

```math
\int_0^X\int_0^{\pi/2}\varphi(x,s\sin\beta)\,d\beta\,dx=0\qquad\text{for all }X\lt r_0.\tag{4.1}
```

Let $`g(X)`$ be the double integral on the right side of the claim, without the factor $`-2/\pi`$. For $`h\ge0`$ in $`L^2(0,r_0)`$ and fixed $`\beta`$ substitute $`p=s\sin\beta`$, so $`dp=\sin\beta\frac Xs\,dX`$ and $`X^2=x^2+p^2/\sin^2\beta`$. By Fubini and Cauchy-Schwarz,

```math
\int_0^{r_0}h\,|g|\,dX\le\int_0^{\pi/2}\!\!\iint|\varphi_p(x,p)|\,h\Big(\sqrt{x^2+\tfrac{p^2}{\sin^2\beta}}\Big)dx\,dp\,d\beta\le\|\varphi_p\|\int_0^{\pi/2}\Big(\sin\beta\,\frac\pi2\int_0^{r_0}h^2X\,dX\Big)^{1/2}d\beta .
```

The integrals run over the quarter disc of radius $`r_0`$, because $`x^2+p^2\le X^2`$. As $`\int_0^{\pi/2}\sqrt{\sin\beta}\,d\beta\le\pi/2`$, we get $`\|g\|\le\frac\pi2\sqrt{\pi r_0/2}\,\|\varphi_p\|`$. The same substitution without absolute values gives $`\int_0^{X'}g\,dX=\int_0^{X'}\int_0^{\pi/2}\int_0^{s'\sin\beta}\varphi_p(x,p)\,dp\,d\beta\,dx`$ with $`s'=\sqrt{X'^2-x^2}`$. Insert $`\varphi(x,p)=\varphi(x,0)+\int_0^p\varphi_p`$ in (4.1). The result is $`\frac\pi2\int_0^{X'}\varphi(x,0)dx+\int_0^{X'}g\,dX=0`$ for all $`X'`$. Differentiate. $`\square`$

For fixed $`x`$ put $`l=\sqrt{1-x^2}`$ and, for $`f\in H^1_0(-l,l)`$, $`Q_x(f)=\int_{-l}^l(\nu f_p^2-2\alpha\nu^2f^2)dp`$. So $`\mathcal B_\alpha(\varphi)=\int Q_x(\varphi(x,\cdot))dx`$. On the wall $`p^2=1-x^2`$ we have

```math
\bar e=1-2\alpha+2\alpha x^2=1-2\alpha(1-x^2).\tag{4.2}
```

If $`\bar e\gt 0`$ on $`[-l,l]`$, write $`f=\bar e\zeta`$. As $`\partial_p(\nu\bar e_p)=-2\alpha\nu^2\bar e`$, we get $`Q_x(f)=\int\nu\bar e^2\zeta_p^2\,dp`$, so $`Q_x`$ is positive definite. $`\bar e`$ is smallest at the ends of the section, so this applies whenever (4.2) is positive.

**Lemma 6.** There are $`\delta_*\in(0,1/10]`$ and $`c_0\gt 0`$ such that for $`|\alpha-1/2|\le\delta_*`$ and every even-even $`\varphi`$ with $`\varphi,\varphi_p\in L^2(D)`$, zero circle means and $`\varphi(x,\cdot)\in H_0^1(-l,l)`$ for almost every $`x`$,

```math
\mathcal B_\alpha(\varphi)\ge c_0\int_D(\varphi_p^2+\varphi^2)\,dx\,dp .
```

*Proof.* $`|\mathcal B_\alpha(\varphi)-\mathcal B_{1/2}(\varphi)|\le C|\alpha-\frac12|\int(\varphi_p^2+\varphi^2)`$, so it suffices to treat $`\alpha=1/2`$. Suppose the claim fails. Then there are $`\varphi_n`$ with $`\int(\varphi_{n,p}^2+\varphi_n^2)=1`$ and $`\limsup\mathcal B_{1/2}(\varphi_n)\le0`$. By (4.2) the wall value of $`\bar e`$ is $`x^2`$, so $`Q_x\ge0`$ for $`x\neq0`$.

For every $`\eta\gt 0`$ there is $`c(\eta)\gt 0`$ with $`Q_x(f)\ge c(\eta)\int(f_p^2+f^2)`$ for $`|x|\ge\eta`$. For $`l`$ small this follows from $`1\le\nu\le2`$ and the Poincaré inequality $`\int f_p^2\ge(\pi/2l)^2\int f^2`$. For the other $`x`$ the lowest eigenvalue of $`Q_x`$ is positive and continuous in $`x`$ on a compact set, which bounds $`\int f^2`$, and then $`\int f_p^2\le Q_x(f)+C\int f^2`$. Hence $`\int_{|x|\ge\eta}(\varphi_{n,p}^2+\varphi_n^2)\to0`$.

Next, there are $`C`$ and $`\eta_0\gt 0`$ with $`\int(f_p^2+f^2)\le C(Q_x(f)+f(0)^2)`$ for all even $`f\in H^1_0(-l,l)`$ and $`|x|\le\eta_0`$. Otherwise there are $`x_n\to0`$ and $`f_n`$, extended by zero, with $`\int(f_{n,p}^2+f_n^2)=1`$, $`Q_{x_n}(f_n)\to0`$ and $`f_n(0)\to0`$ (recall $`Q_x\ge0`$, also at $`x=0`$ by continuity). A subsequence converges weakly in $`H^1_0(-1,1)`$ and uniformly to an even $`f`$ with $`Q_0(f)\le0`$ and $`f(0)=0`$. As $`Q_0\ge0`$, $`f`$ minimises $`Q_0`$, so $`\partial_p(\nu f_p)+2\alpha\nu^2f=0`$. As $`f`$ is even, $`f_p(0)=0`$, and with $`f(0)=0`$ this gives $`f=0`$. Then $`\int\nu f_{n,p}^2=Q_{x_n}(f_n)+\int2\alpha\nu^2f_n^2\to0`$, a contradiction.

Let $`0\lt r_0\le\eta_0`$. The last inequality and Lemma 5 on $`D_{r_0}`$ give

```math
\int_{|x|\lt r_0}(\varphi_{n,p}^2+\varphi_n^2)\le C\Big(\mathcal B_{1/2}(\varphi_n)+\int_{-r_0}^{r_0}\varphi_n(x,0)^2dx\Big)\le C\mathcal B_{1/2}(\varphi_n)+C'r_0 .
```

The part $`|x|\ge r_0`$ tends to zero. So $`1\le C'r_0+o(1)`$, which is false for small $`r_0`$. $`\square`$

**Lemma 7.** (i) For each $`\delta\in(0,1/4]`$ there is $`c(\delta)\gt 0`$ with $`\mathcal B_{1/2-\delta}(\varphi)\ge c(\delta)\int(\varphi_p^2+\varphi^2)`$ for all $`\varphi`$ with $`\varphi(x,\cdot)\in H^1_0(-l,l)`$, without any mean condition. (ii) For $`\varphi=a(x)(1-\rho)`$,

```math
\mathcal B_\alpha(\varphi)=2\int_Da(x)^2\big(1-2\alpha(1-x^2)\big)\nu^2(1-\rho)\,dx\,dp .
```

So for $`\alpha\gt 1/2`$ there is a smooth odd $`a\ne0`$ with $`\mathcal B_\alpha(a(x)(1-\rho))\lt 0`$.

*Proof.* (i) By (4.2) $`\bar e\ge2\delta`$ on every section, and the argument for $`|x|\ge\eta`$ in the last proof applies to all $`x`$. (ii) Let $`f=1-\rho`$. Then $`\partial_p(\nu f_p)=-2\nu+4\alpha p^2\nu^2=\nu^2(-2j+4\alpha p^2)`$, and adding $`2\alpha\nu^2(1-\rho)`$ gives $`-2\nu^2(1-\alpha+\alpha x^2-\alpha p^2-\alpha+\alpha x^2+\alpha p^2)=-2\nu^2(1-2\alpha+2\alpha x^2)`$. Multiply by $`-a^2f`$ and integrate by parts. For the last statement take $`a`$ supported where $`1-x^2\gt 1/(2\alpha)`$. $`\square`$

From now on $`\delta\in(0,\delta_*]`$ is fixed and $`A=[\frac12-\delta,\frac12+\delta]`$.

## 5. Unknowns

**Charts.** Let $`\mathbb D`$ be the unit disc with points $`z=Re^{i\tau}=(z_1,z_2)`$, and $`t=\log R`$. A *base chart* for a vessel $`M`$ is a smooth diffeomorphism $`X_b:\bar{\mathbb D}\to\bar M`$ with constant Jacobian determinant and $`X_b(\bar z)=\overline{X_b(z)}`$ (bars denote reflection in the horizontal axis). It has the function $`\psi_b=I_1(1-|X_b^{-1}|^2)`$.

**Lemma 8.** Let $`\psi`$ be smooth and even-even on a vessel symmetric in both axes, zero on the wall, with the centre as only critical point, a nondegenerate maximum of value $`I_1`$, and $`|\{\psi\gt s\}|`$ linear in $`s`$. Then there is a base chart $`X`$ with $`\psi\circ X=I_1(1-|z|^2)`$ that commutes with both reflections. It depends continuously on $`\psi`$ in $`C^\infty`$, and smoothly on parameters if $`\psi`$ does. Its $`C^m`$ norms and those of its inverse are bounded in terms of $`C^{m'}`$ norms of $`\psi`$, a lower bound for the Hessian at the centre and for $`|\nabla\psi|`$ away from it.

*Proof.* Let $`H=I_1-\psi`$ and let $`\Phi_t`$ be its Hamiltonian flow. By Lemma 1's computation all orbits have the same period $`T`$. On the positive horizontal axis $`H(s,0)=s^2h(s^2)`$ with $`h\gt 0`$, so $`H(s,0)=I_1R^2`$ defines $`s=s(R)`$, a smooth odd increasing function. Put $`X(Re^{i\tau})=\Phi_{T\tau/2\pi}(s(R),0)`$, with the orientation chosen so that $`X`$ preserves orientation. This is a bijection, smooth with smooth inverse for $`R\gt 0`$, and $`\psi\circ X=I_1(1-R^2)`$. The area element is $`dH\,dt=2I_1R\,dR\,\frac T{2\pi}d\tau`$, so the determinant is constant. Near $`0`$ let $`B_t=D\Phi_t(0)`$ and $`\Lambda(v)=\frac1T\int_0^TB_{-t}\Phi_t(v)dt`$. Then $`D\Lambda(0)=1`$ and $`\Lambda\Phi_t=B_t\Lambda`$. By the reflection symmetries $`B_t=A\,\mathrm{Rot}\,A^{-1}`$ with $`A`$ diagonal. Both reflections conjugate $`\Phi_t`$ to $`\Phi_{-t}`$, so $`\Lambda`$ commutes with them, and $`\Lambda(s,0)=(\ell(s),0)`$ with $`\ell`$ smooth and odd. Hence $`X(z)=\Lambda^{-1}\big(AA_{11}^{-1}\frac{\ell(s(R))}Rz\big)`$ near $`0`$. As $`\ell(s(R))/R`$ is a smooth even function of $`R`$, $`X`$ is smooth at $`0`$, and $`DX(0)`$ is invertible.

*Bounds and dependence on $`\psi`$.* Each ingredient is an explicit function of $`\psi`$. The number $`T`$ is $`|M|/I_1`$. The function $`s(R)`$ comes from the implicit function theorem for $`s\sqrt{h(s^2)}=\sqrt{I_1}R`$. The derivative of the left side in $`s`$ is $`\partial_sH/(2\sqrt H)`$, which is bounded below by the stated lower bounds. The flow $`\Phi_t`$, $`0\le t\le T`$, solves an ordinary differential equation with right side $`J\nabla\psi`$, so its $`C^m`$ norms are bounded by $`C^{m+1}`$ norms of $`\psi`$. $`\Lambda`$ is an integral of $`\Phi_t`$, and $`D\Lambda(0)=1`$. So on a disc whose radius is bounded below by the $`C^2`$ norm of $`\Lambda`$, the inverse $`\Lambda^{-1}`$ exists with controlled $`C^m`$ norms. The matrix $`A`$ is given by the Hessian at the centre. This bounds $`X`$ in $`C^m`$, both near $`0`$ by the last formula and away from $`0`$ by the first one. The Jacobian determinant is the constant $`|M|/\pi`$, so $`DX^{-1}`$ is the cofactor matrix divided by $`|M|/\pi`$, and the norms of $`X^{-1}`$ are bounded too. All these operations (solving differential equations, the implicit function theorem, integrals, composition and inversion) are continuous in $`C^\infty`$ and keep smooth dependence on parameters. $`\square`$

**Base chart of the approximate flow.** Apply Lemma 8 in the $`(x,Y)`$ plane to $`\psi_{app}`$, and compose with $`(x,Y)\mapsto(x,\varepsilon Y)`$. Call the result $`X_{app}`$. In $`(x,Y)`$ coordinates it is bounded in every $`C^m`$ together with its inverse, uniformly in $`\alpha\in A`$ and $`\varepsilon\in(0,\varepsilon_J]`$. The bounds are constants $`C_{J,m}`$, because $`\psi_{app}`$ is smooth up to $`\varepsilon^2=0`$ and Lemma 8 applies uniformly.

**Why the exponents do not depend on $`J`$.** Apart from the size of the error in Proposition 4(c), the parameter $`\varepsilon`$ enters the estimates of Sections 5 to 7 in three ways only. The first is through the chart in $`(x,Y)`$ coordinates, whose norms are bounded by $`C_{J,m}`$ without any power of $`\varepsilon`$. The second is the factor $`\varepsilon^{-2}`$ in $`\Delta=\varepsilon^{-2}(\partial_Y^2+\varepsilon^2\partial_x^2)`$, which also enters the potential $`V=F_{app}'(\psi_{app})`$ and always has the exponent $`2`$. The third is through the metric $`dx^2+\varepsilon^2dY^2`$. Its coefficients are bounded, its lowest eigenvalue is $`\varepsilon^2`$ and its determinant is $`\varepsilon^2`$. So a further negative power of $`\varepsilon`$ appears only when we divide by an ellipticity constant or by a determinant of this metric. The number of such divisions, and the number of factors $`V`$, is fixed by the argument (by the number of derivatives, which is bounded there, and the number of steps) and not by $`J`$. The coercivity constants of Lemmas 6 and 7 do not depend on $`J`$ or $`\varepsilon`$. Only the threshold for $`\varepsilon`$ depends on $`J`$. Hence every bound has the form $`C_J\varepsilon^{-K}`$ with $`K`$ independent of $`J`$. This is the meaning of "polynomially bounded".

**The unknowns.** For $`c\in\mathbb R^4`$ let $`\Phi_c`$ be the time-one map of the Hamiltonian $`H_c=(1-|z|^2)^2h_c`$ with $`h_c=c_1z_2+c_2z_1z_2+c_3z_1+\frac{c_4}2(z_1^2-z_2^2)`$ and $`\dot z=(\partial_2H_c,-\partial_1H_c)`$. It is an area preserving diffeomorphism of $`\bar{\mathbb D}`$, equal to the identity on $`\partial\mathbb D`$, smooth in $`(c,z)`$. If $`c_3=c_4=0`$ it commutes with $`z\mapsto\bar z`$. For a small function $`\xi`$ on $`\mathbb D`$ with zero circle means and $`\xi=0`$ at $`R=1`$ let $`S_\xi(z)=z\sqrt{1+2\xi(z)}`$. Put

```math
X=X_b\circ\Phi_c\circ S_\xi,\qquad\psi\circ X=I_1(1-|z|^2).\tag{5.1}
```

If $`2|\xi|+|\partial_t\xi|\lt 1`$ then $`S_\xi`$ is a homeomorphism of $`\bar{\mathbb D}`$, since $`\partial_t(R^2(1+2\xi))=2R^2(1+2\xi+\partial_t\xi)\gt 0`$. So $`\psi`$ is well defined on $`M`$. The curve $`\{\psi=I_1(1-R^2)\}`$ is the image of the circle of radius $`R`$, and $`X_b\circ\Phi_c`$ has constant Jacobian determinant, so the enclosed area is a constant times $`\int_0^{2\pi}\frac12R^2(1+2\xi)d\tau=\pi R^2`$. **So the area condition of Lemma 1 holds exactly for every $`\xi`$ with zero mean.** Only $`\Delta\psi=F(\psi)`$ remains.

**Function spaces.** Let $`\mathcal C=(-\infty,0]\times S^1`$ with coordinates $`(t,\tau)`$. For $`\kappa\in\mathbb R`$ let $`Y^m_\kappa=\{f:e^{-\kappa t}f\in H^m(\mathcal C)\}`$ with the obvious norm. For $`m\ge2`$ and $`\kappa\ge0`$ we have $`\|fg\|_{Y^m_{2\kappa}}\le C\|f\|_{Y^m_\kappa}\|g\|_{Y^m_\kappa}`$ and $`Y^m_{2\kappa}\subset Y^m_\kappa`$. A *conormal symbol* is a function on $`\mathcal C`$ all of whose $`(t,\tau)`$ derivatives are bounded. Conormal symbols act on $`Y^m_\kappa`$ by multiplication. A smooth function on $`\bar{\mathbb D}`$ is a conormal symbol, and if it vanishes at $`0`$ it is $`R`$ times one. Fix $`\beta=2/5`$ and let

- $`\mathcal X=\{(c,\xi):c\in\mathbb R^4,\ \xi\in Y^4_\beta,\ \langle\xi\rangle=0,\ \xi|_{R=1}=0\}`$,
- $`\mathcal Z=\{f\in Y^2_\beta:\langle f\rangle=0\}`$.

**Lemma 9.** Let $`E(c,\xi)=(\Delta\psi)\circ X`$ for (5.1). Then $`N(c,\xi)=E-\langle E\rangle`$ defines a smooth map from a ball $`\{|c|+\|\xi\|\le r_0\}`$ of $`\mathcal X`$ to $`\mathcal Z`$. For $`X_b=X_{app}`$, $`r_0`$ can be chosen independent of $`\varepsilon`$, and each derivative of $`N`$ on the ball is polynomially bounded. $`N(c,\xi)=0`$ if and only if $`\Delta\psi=F(\psi)`$ for some $`F`$. $`N`$ is equivariant under every reflection that commutes with $`X_b`$.

*Proof.* Let $`g`$ be the pull-back of the Euclidean metric in the coordinates $`(t,\tau)`$, and $`\hat g=R^{-2}g`$. In two dimensions $`\sqrt g\,g^{ik}=\sqrt{\hat g}\,\hat g^{ik}`$. With $`\partial_t(\psi\circ X)=-2I_1R^2`$ we get

```math
E=-\frac{2I_1}{\sqrt{\hat g}}\Big[\partial_i\big(\sqrt{\hat g}\,\hat g^{it}\big)+2\sqrt{\hat g}\,\hat g^{tt}\Big].\tag{5.2}
```

*The metric.* Let $`X'=X_b\circ\Phi_c`$, $`\hat e=(\cos\tau,\sin\tau)`$, $`\hat e'=(-\sin\tau,\cos\tau)`$ and $`\eta=(\xi,\partial_t\xi,\partial_\tau\xi)`$. From $`S_\xi=R\sqrt{1+2\xi}\,\hat e`$,

```math
R^{-1}\partial_tX=DX'(S_\xi)\Big[\sqrt{1+2\xi}+\tfrac{\partial_t\xi}{\sqrt{1+2\xi}}\Big]\hat e,\qquad R^{-1}\partial_\tau X=DX'(S_\xi)\Big[\sqrt{1+2\xi}\,\hat e'+\tfrac{\partial_\tau\xi}{\sqrt{1+2\xi}}\hat e\Big].
```

So $`\hat g=\mathbb G(c,z,\eta)`$, where $`\mathbb G`$ is smooth for $`|c|\le1`$, $`z\in\bar{\mathbb D}\setminus\{0\}`$, $`|\eta|\le1/8`$. (Extend $`X_b`$ smoothly to a slightly larger disc, so that the formula makes sense for all these $`\eta`$.) For frozen $`(c,\eta)`$ it is a smooth function of the point $`R\sqrt{1+2\xi}\,\hat e`$ and of $`\tau`$, so it and all its $`(c,\eta)`$ derivatives are conormal symbols in $`z`$, with uniform bounds. Since $`\Phi_c`$ is area preserving, $`\sqrt{\det\hat g}=|\det DX_b|\,(1+2\xi+\partial_t\xi)\ge\frac12|\det DX_b|`$. By (5.2), $`E=\mathbb E_0(c,z,\eta)+\sum_i\mathbb E_i(c,z,\eta)\,\partial_i\eta`$, where $`\mathbb E_0,\mathbb E_i`$ are polynomials in $`\mathbb G`$ and its first derivatives, divided by powers of $`\sqrt{\det\hat g}`$. (The $`\mathbb E_i`$ are row vectors.) So they have the same properties. For $`X_b=X_{app}`$ the entries of $`\mathbb G`$ and its derivatives are bounded by $`C_J`$ and $`|\det DX_b|\ge\varepsilon/C_J`$, so all derivatives of $`\mathbb E_0,\mathbb E_i`$ are bounded by $`C_J\varepsilon^{-K}`$, and the range $`|\eta|\le1/8`$ does not depend on $`\varepsilon`$.

*Composition.* Let $`\mathbb B(c,z,\eta)`$ be smooth for $`|c|\le1`$, $`|\eta|\le1/8`$, with all derivatives in $`(c,\eta)`$ conormal symbols in $`z`$, uniformly. We claim that $`(c,\eta)\mapsto\mathbb B(c,\cdot,\eta)-\mathbb B(c,\cdot,0)`$ is a smooth map from $`\{|c|\lt 1\}\times\{\eta\in Y^3_\beta:\|\eta\|\text{ small}\}`$ to $`Y^3_\beta`$. Cut $`\mathcal C`$ into windows $`\Omega_i=\{-i-1\lt t\lt -i\}`$. In dimension two $`H^3(\Omega_i)`$ is an algebra contained in $`C^1`$, with constants independent of $`i`$. So for smooth $`\mathbb B'`$ with the same properties, the chain rule and Hölder's inequality give $`\|\mathbb B'(c,\cdot,\eta)\|_{H^3(\Omega_i)}\le C(1+\|\eta\|_{H^3(\Omega_i)})^3\le C`$. Now $`\mathbb B(c,z,\eta)-\mathbb B(c,z,0)=\mathbb B'(c,z,\eta)\eta`$ with $`\mathbb B'=\int_0^1\partial_\eta\mathbb B(c,z,\theta\eta)d\theta`$. Hence the $`H^3(\Omega_i)`$ norm of the difference is at most $`C\|\eta\|_{H^3(\Omega_i)}`$. On $`\Omega_i`$ the weight $`e^{-\beta t}`$ is constant up to a factor $`e`$. Multiply by it, square and sum over $`i`$. This gives the bound $`C\|\eta\|_{Y^3_\beta}`$. For differentiability write the Taylor remainder of order $`k`$ in $`(\dot c,\dot\eta)`$ in the same way, as a smooth function times a product of $`k+1`$ factors $`\dot c`$ or $`\dot\eta`$. If it contains a factor $`\dot\eta`$, estimate one of these in the weighted space and the others in $`H^3(\Omega_i)`$. Terms with factors $`\dot c`$ only have a coefficient that is a difference between $`\eta`$ and $`0`$, which supplies a factor $`\eta`$. This proves the claim, with bounds given by finitely many derivatives of $`\mathbb B`$.

*The map $`N`$.* Let $`\|\xi\|_{Y^4_\beta}\le r_0`$, so $`\eta\in Y^3_\beta`$ is small and $`\partial_i\eta\in Y^2_\beta`$. By the claim, $`\mathbb E_0(c,\cdot,\eta)-\mathbb E_0(c,\cdot,0)\in Y^3_\beta`$, and $`\mathbb E_i(c,\cdot,\eta)`$ is a conormal symbol plus an element of $`Y^3_\beta`$. On each window $`H^3\cdot H^2\subset H^2`$. So $`E(c,\xi)-E(c,0)\in Y^2_\beta`$, and it depends smoothly on $`(c,\xi)`$. $`E(c,0)`$ is the Laplacian of the smooth function $`I_1(1-|X'^{-1}|^2)`$ composed with $`X'`$, so it is smooth on $`\bar{\mathbb D}`$ and smooth in $`c`$. A smooth function minus its circle mean is $`R`$ times a conormal symbol, so it lies in $`Y^2_\beta`$, because $`\beta\lt 1`$. The projection $`1-\langle\cdot\rangle`$ is bounded on $`Y^2_\beta`$. Hence $`N`$ maps into $`\mathcal Z`$ and is smooth. For $`X_b=X_{app}`$ the bounds are $`C_J\varepsilon^{-K}`$. $`N=0`$ means that $`\Delta\psi`$ is constant on each curve $`\{\psi=s\}`$. $`\square`$

**Derivative at a base chart.** Let $`(\dot c,\dot\xi)\in\mathcal X`$ and let $`\dot X`$ be the variation of $`X`$ at $`(0,0)`$. Then $`\dot X=DX_b(J\nabla H_{\dot c}+\dot\xi z)`$ with $`J\nabla H=(\partial_2H,-\partial_1H)`$. As $`\psi\circ X`$ is fixed, the variation of $`\psi`$ at fixed position, read in the chart, is $`\varphi=-\nabla\psi_b\cdot\dot X=2I_1z\cdot(J\nabla H_{\dot c}+\dot\xi z)`$, that is

```math
\varphi=2I_1\Big[(1-R^2)^2\big(\dot c_1z_1+\dot c_2(z_1^2-z_2^2)-\dot c_3z_2-2\dot c_4z_1z_2\big)+R^2\dot\xi\Big].\tag{5.3}
```

Let $`\mathcal E`$ be the space of these $`\varphi`$, with the norm $`|\dot c|+\|\dot\xi\|_{Y^4_\beta}`$. All of them have zero mean and vanish on the wall. Write $`\Delta\psi_b=F_b(\psi_b)+r_b`$ with $`F_b(\psi_b)=\langle\Delta\psi_b\rangle`$, and let $`V=F_b'(\psi_b)`$, a smooth function of $`R^2`$ in the chart. Then

```math
DN(0,0)(\dot c,\dot\xi)=(1-\langle\cdot\rangle)\big[\Delta\varphi-V\varphi+\nabla r_b\cdot\dot X\big].\tag{5.4}
```

This is because $`\frac{d}{ds}(\Delta\psi)\circ X=(\Delta\varphi)\circ X_b+\nabla(\Delta\psi_b)\cdot\dot X`$ and $`\nabla F_b(\psi_b)\cdot\dot X=-V\varphi`$.

## 6. Linear theory

**Lemma 10 (behaviour at the centre).** Let $`a_1,a_2\gt 0`$ and $`P=a_1\partial_1^2+a_2\partial_2^2`$. For $`\mu\in\mathbb C`$ and $`g`$ on $`S^1`$ with $`\langle g\rangle=0`$ let $`\mathcal P(\mu)g=R^{2-\mu}(1-\langle\cdot\rangle)P(R^\mu g(\tau))`$.
(i) If $`\mathrm{Re}\,\mu\notin\mathbb Z`$, then $`\mathcal P(\mu)`$ has an inverse on zero-mean functions in $`L^2(S^1)`$. On each line $`\mathrm{Re}\,\mu=\kappa\notin\mathbb Z`$ its norm is bounded uniformly in $`\mathrm{Im}\,\mu`$, and the bound is polynomial in $`a_i^{\pm1}`$.
(ii) $`\mathcal P(\mu)^{-1}`$ is meromorphic in $`\mathbb C`$ with poles only at integers, and the poles at the integers $`n\ge1`$ are at most simple. If $`\varrho`$ is in the range of the residue at $`n`$, then $`R^n\varrho`$ is a homogeneous polynomial $`\pi_n`$ of degree $`n`$ with zero circle means and $`P\pi_n\in\mathbb CR^{n-2}`$. For $`n=1`$ these are the combinations of $`z_1,z_2`$, and for $`n=2`$ those of $`z_1^2-z_2^2`$ and $`z_1z_2`$.

*Proof.* Let $`w=z_1/\sqrt{a_1}+iz_2/\sqrt{a_2}`$. Then $`P=\Delta_w`$. On $`R=1`$, $`w=W(\tau)=c_+e^{i\tau}+c_-e^{-i\tau}`$ with $`c_\pm=\frac12(a_1^{-1/2}\pm a_2^{-1/2})`$ and $`|c_-|\lt c_+`$. Let $`\omega=\arg w`$. Then $`d\omega=\mathcal D\,d\tau/|W|^2`$ with $`\mathcal D=c_+^2-c_-^2=(a_1a_2)^{-1/2}`$. To solve $`P(R^\mu g)=R^{\mu-2}f`$ write $`R^\mu g=|w|^\mu G(\omega)`$, so $`g=|W|^\mu G`$ and $`G''+\mu^2G=|W|^{2-\mu}f`$. If $`\mu\notin\mathbb Z`$ there is a unique solution $`g=:g_f`$. In the Fourier basis $`e^{in\omega}`$ the inverse of $`\partial_\omega^2+\mu^2`$ is $`1/(\mu^2-n^2)`$. As $`\max(|\mu-n|,|\mu+n|)\ge\max(|\mu|,|n|)`$ and $`\min\ge\mathrm{dist}(\mathrm{Re}\,\mu,\mathbb Z)`$, we get $`\|g_f\|\le C(1+|\mu|)^{-1}\|f\|`$ on each line $`\mathrm{Re}\,\mu=\kappa\notin\mathbb Z`$. The periodic Green function of $`\partial_\omega^2+\mu^2`$ is $`\cos(\mu(\pi-\vartheta))/(2\mu\sin\pi\mu)`$ for $`\vartheta=\omega-\omega'\in(0,2\pi)`$. Hence

```math
g_f(\tau)=\frac{\mathcal D}{4\mu\sin\pi\mu}\int_{\tau-2\pi}^\tau\Big[e^{-i\pi\mu}\Big(\frac{W(\tau)}{W(\tau')}\Big)^\mu+e^{i\pi\mu}\Big(\frac{\overline{W(\tau)}}{\overline{W(\tau')}}\Big)^\mu\Big]f(\tau')\,d\tau',\tag{6.1}
```

where $`W^\mu=c_+^\mu e^{i\mu\tau}(1+\varkappa e^{-2i\tau})^\mu`$ with $`\varkappa=c_-/c_+`$, $`|\varkappa|\lt 1`$, and $`\overline W^{\,\mu}=c_+^\mu e^{-i\mu\tau}(1+\varkappa e^{2i\tau})^\mu`$ (continuous branches).

*The mean of $`g_1`$.* Take $`f=1`$ and $`\tau'=\tau-s`$. The first term is $`e^{-i\pi\mu}e^{i\mu s}(1+\varkappa e^{-2i\tau})^\mu(1+\varkappa e^{2is}e^{-2i\tau})^{-\mu}`$. It is a convergent power series in $`e^{-2i\tau}`$ with constant term $`e^{-i\pi\mu}e^{i\mu s}`$. Its mean over $`\tau`$ is this constant term, and $`\int_0^{2\pi}e^{-i\pi\mu}e^{i\mu s}ds=2\sin(\pi\mu)/\mu`$. The second term gives the same. So

```math
\langle g_1\rangle=\mathcal D/\mu^2 .\tag{6.2}
```

(i) $`\mathcal P(\mu)g=f`$ with $`\langle f\rangle=0`$ means $`P(R^\mu g)=R^{\mu-2}(f+\gamma)`$ for a constant $`\gamma`$, that is $`g=g_f+\gamma g_1`$. By (6.2) the condition $`\langle g\rangle=0`$ gives exactly one $`\gamma=-\mu^2\langle g_f\rangle/\mathcal D`$. Also $`|\gamma|\le C(1+|\mu|)\|f\|`$ (use $`|\langle g_f\rangle|\le\|g_f\|`$) and $`\|g_1\|\le C(1+|\mu|)^{-1}`$. This proves (i).

(ii) The integrand in (6.1) is entire in $`\mu`$. So $`g_f`$ is meromorphic with poles only at integers, at most simple ones at $`n\ge1`$. With (6.2) and $`\gamma=-\mu^2\langle g_f\rangle/\mathcal D`$ the same holds for $`\mathcal P(\mu)^{-1}f=g_f+\gamma g_1`$, up to the order of the poles. The residue of $`g_1`$ at $`n`$ is a combination of $`W^n\int_0^{2\pi}W^{-n}d\tau`$ and its conjugate. As $`W^{-n}=c_+^{-n}e^{-in\tau}(1+\varkappa e^{-2i\tau})^{-n}`$ contains only the frequencies $`-n,-n-2,\dots`$, the integral is zero, so $`g_1`$ is regular at $`n`$. Hence $`g_f+\gamma g_1`$ has at most a simple pole. Its residue $`\varrho`$ has zero mean and satisfies $`\mathcal P(n)\varrho=0`$, that is $`P(R^n\varrho)=\gamma'R^{n-2}`$. If $`\gamma'=0`$, then $`R^n\varrho`$ is a single-valued harmonic function of $`w`$, homogeneous of degree $`n`$, so it is a combination of $`\mathrm{Re}\,w^n`$ and $`\mathrm{Im}\,w^n`$. If $`n`$ is even, $`R^{n-2}`$ is a polynomial, $`P`$ maps homogeneous polynomials of degree $`n`$ onto those of degree $`n-2`$, and so $`R^n\varrho`$ is a polynomial also when $`\gamma'\ne0`$. If $`n`$ is odd, the part of $`\varrho`$ even under $`\tau\to\tau+\pi`$ solves the same equation with the same $`\gamma'`$. It is unique, since the kernel consists of odd functions, so it equals $`\gamma'g_1(n)`$, with mean $`\gamma'\mathcal D/n^2`$ by (6.2) and continuity. The odd part has zero mean. So $`\gamma'=0`$. For $`n=1`$ we get $`\mathrm{Re}\,w,\mathrm{Im}\,w`$. For $`n=2`$ the space of quadratic forms with zero mean is spanned by $`z_1^2-z_2^2`$ and $`z_1z_2`$. $`\square`$

**Proposition 11.** Let $`X_b`$ be a base chart, $`V`$ a smooth function of $`R^2`$, and $`\mathcal K_V\varphi=(1-\langle\cdot\rangle)(\Delta\varphi-V\varphi)`$, with $`\Delta`$ read in the chart. Then $`\mathcal K_V:\mathcal E\to\mathcal Z`$ is bounded. If $`f\in\mathcal Z`$ and $`\varphi\in H^1_0(\mathbb D)`$ has zero circle means and satisfies

```math
\int_M(\nabla\varphi\cdot\nabla\chi+V\varphi\chi)=-\int_Mf\chi\quad\text{for all }\chi\in H^1_0\text{ with zero circle means},\tag{6.3}
```

then $`\varphi\in\mathcal E`$, $`\mathcal K_V\varphi=f`$ and $`\|\varphi\|_{\mathcal E}\le C(\|f\|_{\mathcal Z}+\|\varphi\|_{H^1})`$. For $`X_b=X_{app}`$ and $`V`$ with polynomially bounded derivatives, $`C`$ is polynomially bounded. $`C`$ is uniform for base charts in a compact subset of $`C^\infty`$.

*Proof.* As the Jacobian determinant $`d_b`$ of $`X_b`$ is constant, $`\Delta\varphi=\frac1{d_bR^2}\partial_i(a^{ik}\partial_k\varphi)`$ in the coordinates $`(t,\tau)`$, where $`a^{ik}=\sqrt{\hat g}\hat g^{ik}`$ is a conormal symbol, uniformly elliptic, $`\det a=1`$. Boundedness: for $`\varphi=R^2\dot\xi`$ it is clear. For the first four functions in (5.3), $`\Delta\varphi-V\varphi`$ is smooth on $`\bar{\mathbb D}`$, and a smooth function minus its mean is in $`Y^2_\beta`$.

*Step 1 (regularity on windows).* For $`t_0\le0`$ let $`\Omega=\{t_0-1\lt t\lt t_0\}`$ and $`\Omega'=\{t_0-2\lt t\lt \min(t_0+1,0)\}`$. Write $`\mathcal A\varphi=\partial_i(a^{ik}\partial_k\varphi)`$, let $`\theta\gt 0`$ be the ellipticity constant of $`a`$, and let $`\varphi\in H^1(\Omega')`$ satisfy $`\langle\varphi\rangle=0`$, $`\varphi=0`$ at $`t=0`$ if $`0\in\bar\Omega'`$, and

```math
\int a^{ik}\partial_k\varphi\,\partial_i\chi=-\int g\chi\quad\text{for all }\chi\in H^1_0(\Omega')\text{ with }\langle\chi\rangle=0.\tag{6.4}
```

Then for every $`m\ge2`$, with $`C`$ depending on $`m`$, $`\theta`$ and the bounds of $`a`$, polynomially in $`\theta^{-1}`$,

```math
\|\varphi\|_{H^m(\Omega)}\le C\big(\|g\|_{H^{m-2}(\Omega')}+\|\varphi\|_{L^2(\Omega')}\big).\tag{6.5}
```

Let $`\eta(t)`$ be a cut-off, $`1`$ on $`\Omega`$ and supported in $`\Omega'`$ (it need not vanish at $`t=0`$). Several nested cut-offs are used, and all are functions of $`t`$ only. So multiplication by them keeps zero means.

*First derivatives.* Take $`\chi=\eta^2\varphi`$. Then $`\int\eta^2a^{ik}\partial_k\varphi\partial_i\varphi=-\int2\eta\eta'\varphi\,a^{tk}\partial_k\varphi-\int g\eta^2\varphi`$. By Young's inequality $`\frac\theta2\int\eta^2|\nabla\varphi|^2\le C\int_{\mathrm{supp}\,\eta}(\varphi^2+g^2)`$.

*Angular derivatives.* Let $`D_hf=(f(\cdot,\tau+h)-f)/h`$. The function $`\chi=D_{-h}(\eta^2D_h\varphi)`$ is in $`H^1_0`$, has zero mean, and $`\|\chi\|_{L^2}\le\|\partial_\tau(\eta^2D_h\varphi)\|\le\|\eta\nabla D_h\varphi\|`$. Move $`D_{-h}`$ to the other factor and use $`D_h(a^{ik}\partial_k\varphi)=a^{ik}(\cdot,\tau+h)\partial_kD_h\varphi+(D_ha^{ik})\partial_k\varphi`$. This gives

```math
\int\eta^2a^{ik}(\cdot,\tau+h)\,\partial_kD_h\varphi\,\partial_iD_h\varphi\le C\big(\|\nabla\varphi\|+\|g\|\big)\big(\|\eta\nabla D_h\varphi\|+\|\nabla\varphi\|\big),
```

with norms over the support of $`\eta`$. So $`\|\eta\nabla D_h\varphi\|\le C(\|\nabla\varphi\|+\|g\|)`$ uniformly in $`h`$, and $`\nabla\partial_\tau\varphi\in L^2`$ with the same bound.

*Second radial derivative.* By (6.4) the distribution $`\mathcal A\varphi-g`$ vanishes on zero-mean test functions, so it is a distribution $`G(t)`$ in $`t`$ alone. Hence $`a^{tt}\partial_t^2\varphi=G+g_1`$ with $`g_1=g-2a^{t\tau}\partial_t\partial_\tau\varphi-a^{\tau\tau}\partial_\tau^2\varphi-(\partial_ia^{ik})\partial_k\varphi\in L^2`$. Divide by the smooth function $`a^{tt}\ge\theta`$ and take the mean. As $`\langle\partial_t^2\varphi\rangle=\partial_t^2\langle\varphi\rangle=0`$,

```math
G=-\frac{\langle g_1/a^{tt}\rangle}{\langle1/a^{tt}\rangle},\qquad\partial_t^2\varphi=\frac{G+g_1}{a^{tt}}.\tag{6.6}
```

So $`G`$ and $`\partial_t^2\varphi`$ are in $`L^2`$ with the required bound. This is (6.5) for $`m=2`$.

*Induction.* Let (6.5) hold for some $`m\ge2`$ and let $`g\in H^{m-1}`$. Test (6.4) with $`-\partial_\tau\chi`$ for smooth $`\chi`$. It follows that $`\partial_\tau\varphi`$ satisfies (6.4) with $`g`$ replaced by $`\partial_\tau g-\partial_i((\partial_\tau a^{ik})\partial_k\varphi)`$, which is in $`H^{m-2}`$ because $`\varphi\in H^m`$. Here $`G`$ drops out because it does not depend on $`\tau`$. So $`\partial_\tau\varphi\in H^m`$. The only derivative of order $`m+1`$ that is left is $`\partial_t^{m+1}\varphi`$. Differentiate (6.6) $`m-1`$ times in $`t`$. On the right side $`\varphi`$ appears only in derivatives of order at most $`m+1`$ that contain at least one $`\partial_\tau`$, or of order at most $`m`$. All of them are controlled. This proves (6.5) for $`m+1`$. The number of divisions by $`\theta`$ depends on $`m`$ only.

*Step 2 (starting point).* As $`\langle\varphi\rangle=0`$, the Poincaré inequality on circles gives

```math
\int_{\mathbb D}R^{-2}\varphi^2dz\le\int_{\mathbb D}|\nabla\varphi|^2dz.\tag{6.7}
```

So $`\varphi\in Y^1_0`$. Multiply the equation by $`d_bR^2`$. This is (6.4) with $`g=d_bR^2(f+V\varphi)`$. Sum the squares of (6.5) over windows, first for $`m=2`$ and then for $`m=3,4`$. (The term $`V\varphi`$ is of lower order.) This gives $`\varphi\in Y^4_0`$ with the stated type of bound, and in the same way $`\varphi\in Y^0_\kappa`$, $`f\in\mathcal Z`$ imply $`\varphi\in Y^4_\kappa`$ for $`\kappa\le2+\beta`$.

*Step 3 (centre).* As $`X_b`$ commutes with $`z\mapsto\bar z`$, the matrix of $`d_b\Delta`$ at $`z=0`$ is diagonal with entries $`a_1,a_2\gt 0`$. Let $`P=a_1\partial_1^2+a_2\partial_2^2`$. In $`(t,\tau)`$ coordinates $`R^2(d_b\Delta-P)`$ is a second order operator in $`\partial_t,\partial_\tau`$ whose coefficients are $`R`$ times conormal symbols. So it maps $`Y^4_\kappa`$ to $`Y^2_{\kappa+1}`$. Let $`\chi(t)`$ be a cut-off, $`1`$ for $`t\le-2`$ and $`0`$ for $`t\ge-1`$. Then

```math
R^2(1-\langle\cdot\rangle)P(\chi\varphi)=g,\qquad\varphi\in Y^4_\kappa\Rightarrow g\in Y^2_{\min(\kappa+1,\,2+\beta)}.\tag{6.8}
```

Take the transform $`\hat\varphi(\mu)=\int e^{-\mu t}\chi\varphi\,dt`$, which is analytic for $`\mathrm{Re}\,\mu\lt \kappa`$, with $`L^2`$ norms on vertical lines given by Plancherel. Then $`\mathcal P(\mu)\hat\varphi=\hat g`$.

*Moving the line.* Let $`\kappa_0\lt \kappa\lt \kappa'`$ with $`\kappa_0,\kappa'\notin\mathbb Z`$ and $`g\in Y^2_{\kappa'}`$. We claim

```math
\chi\varphi=\sum_{\kappa_0\lt n\lt \kappa'}\pi_n+\varphi_{\kappa'},\qquad\varphi_{\kappa'}\in Y^0_{\kappa'},\tag{6.9}
```

where $`\pi_n`$ is minus the residue of $`e^{\mu t}\mathcal P(\mu)^{-1}\hat g(\mu)`$ at the integer $`n`$. The support of $`g`$ lies in $`t\le-1`$, so for $`\mathrm{Re}\,\mu\le\kappa'`$ we have $`|e^{-\mu t}|\le e^{-\kappa't}`$ there. By Plancherel $`\int\|\hat g(\sigma'+i\omega)\|^2_{L^2(S^1)}d\omega\le C\|g\|^2_{Y^0_{\kappa'}}`$ for all $`\sigma'\le\kappa'`$, and $`\hat g`$ is analytic for $`\mathrm{Re}\,\mu\lt \kappa'`$ with $`L^2`$ boundary values on $`\mathrm{Re}\,\mu=\kappa'`$. By (6.1) and (6.2) $`\mathcal P(\mu)^{-1}`$ is meromorphic in $`\mathbb C`$, and it can have poles only at integers. For $`\omega\gt 0`$ let $`h(\omega)=\int_{\kappa_0}^{\kappa'}\big(\|\hat g(\sigma'+i\omega)\|^2+\|\hat g(\sigma'-i\omega)\|^2\big)d\sigma'`$. By Fubini $`\int_0^\infty h\,d\omega\lt \infty`$, so there is a sequence $`\omega_i\to\infty`$ with $`h(\omega_i)\to0`$. For $`|\mathrm{Im}\,\mu|\ge1`$ we have $`|\mu\pm n|\ge1`$ for all integers $`n`$. So the proof of Lemma 10(i) bounds $`\mathcal P(\mu)^{-1}`$ by a constant $`C`$ for $`\kappa_0\le\mathrm{Re}\,\mu\le\kappa'`$, $`|\mathrm{Im}\,\mu|\ge1`$. Apply Cauchy's theorem to $`e^{\mu t}\mathcal P(\mu)^{-1}\hat g(\mu)`$ on the rectangle with sides $`\mathrm{Re}\,\mu=\kappa_0`$, $`\mathrm{Re}\,\mu=\kappa'-\epsilon`$ and $`\mathrm{Im}\,\mu=\pm\omega_i`$. For fixed $`t`$ the two horizontal sides contribute at most

```math
C\,e^{\max(|\kappa_0|,|\kappa'|)|t|}\int_{\kappa_0}^{\kappa'}\big(\|\hat g(\sigma'+i\omega_i)\|+\|\hat g(\sigma'-i\omega_i)\|\big)d\sigma'\le C(t)\,h(\omega_i)^{1/2}\to0 .
```

The vertical integrals over $`|\mathrm{Im}\,\mu|\le\omega_i`$ converge in $`L^2`$ on compact sets of $`t`$ as $`i\to\infty`$, and then for $`\epsilon\to0`$, by Plancherel. The left one (upward) is $`2\pi i\,\chi\varphi`$. The right one (upward) is $`2\pi i\,\varphi_{\kappa'}`$ with $`\|\varphi_{\kappa'}\|_{Y^0_{\kappa'}}\le C\|\hat g\|_{L^2(\mathrm{Re}\,\mu=\kappa')}`$, by the bound of $`\mathcal P(\mu)^{-1}`$ on that line. Right minus left is $`2\pi i`$ times the sum of the residues. This is (6.9).

If $`\kappa_0\lt 0\lt \kappa'`$ and $`\chi\varphi\in Y^0_0`$, there is no pole at $`\mu=0`$. Indeed $`\int\|\hat\varphi(-\sigma'+i\omega)\|^2d\omega\le C\|\chi\varphi\|^2_{Y^0_0}`$ for all $`\sigma'\gt 0`$, since $`e^{\sigma't}\le1`$. A pole of $`\hat\varphi`$ at $`0`$ would make this integral unbounded as $`\sigma'\downarrow0`$. In each use of (6.9) below, $`\varphi_{\kappa'}=\chi\varphi-\sum\pi_n`$ again satisfies an equation of type (6.4) near the centre, with the same $`g`$, because $`P\pi_n`$ depends on $`R`$ only (Lemma 10(ii)). So Step 1 improves $`Y^0_{\kappa'}`$ to $`Y^4_{\kappa'}`$.

Fix $`\sigma=1/10`$. Start with $`\kappa=0`$. Then $`g\in Y^2_1`$ and $`\varphi\in Y^4_{1-\sigma}`$. Now $`g\in Y^2_{2-\sigma}`$, and crossing $`n=1`$ gives $`\varphi=\gamma_1z_1+\gamma_2z_2+Y_{2-2\sigma}`$ near the centre. Let $`\varphi_1`$ be the matching combination of $`(1-R^2)^2z_1`$ and $`(1-R^2)^2z_2`$, and $`\varphi'=\varphi-\varphi_1`$. Since $`\mathcal K_V\varphi_1\in\mathcal Z`$, $`\varphi'\in Y^4_{2-2\sigma}`$ solves an equation of the same kind, now with $`g\in Y^2_{2+\beta}`$, because $`3-2\sigma\gt 2+\beta`$. Crossing $`n=2`$ gives $`\varphi'=\gamma_3(z_1^2-z_2^2)+\gamma_4z_1z_2+Y^0_{2+\beta}`$ near the centre. Subtract the matching combination of $`(1-R^2)^2(z_1^2-z_2^2)`$ and $`(1-R^2)^2z_1z_2`$. By Step 2 the rest is in $`Y^4_{2+\beta}`$. It has zero mean and vanishes on the wall, so it is $`2I_1R^2\dot\xi`$ with $`\dot\xi\in Y^4_\beta`$. So $`\varphi\in\mathcal E`$. All constants are polynomial in the bounds of the data. $`\square`$

**Corollary 12.** Suppose the form $`B(\varphi)=\int_M|\nabla\varphi|^2+V\varphi^2`$ satisfies $`B(\varphi)\ge b_0\|\varphi\|^2_{H^1}`$ on the zero-mean functions in $`H^1_0`$ of a given parity class. Then $`\mathcal K_V`$ is an isomorphism from $`\mathcal E`$ to $`\mathcal Z`$ in that class, and its inverse is bounded by $`C(1+b_0^{-1})`$ with $`C`$ as in Proposition 11.

*Proof.* Solve (6.3) by the Lax-Milgram lemma in the parity class. For test functions of another parity (6.3) holds trivially. Apply Proposition 11. Injectivity follows from $`B(\varphi)=-\int f\varphi`$. $`\square`$

The parity classes used below are those in $`z_1`$ and $`z_2`$ when the base chart commutes with both reflections. Functions even in $`z_2`$ have $`\dot c_3=\dot c_4=0`$ in (5.3). Among them $`z_1`$-odd functions have $`\dot c_2=0`$ and $`z_1`$-even functions have $`\dot c_1=0`$.

## 7. Exact symmetric flows

**Proposition 13.** For all small $`\varepsilon`$ and every $`\alpha\in A`$ there is a solution $`(c,\xi)=(c(\alpha),\xi(\alpha))`$ of $`N(c,\xi)=0`$ for the base chart $`X_{app}`$, symmetric under both reflections, with $`|c|+\|\xi\|_{Y^4_\beta}\le\varepsilon^L`$, continuous in $`\alpha`$. Here $`L`$ can be any number fixed in advance, if $`J`$ is chosen large. Let $`\psi_\alpha`$ be the flow, $`\Delta\psi_\alpha=F_\alpha(\psi_\alpha)`$, and $`B_\alpha(\varphi)=\int_M|\nabla\varphi|^2+F_\alpha'(\psi_\alpha)\varphi^2`$ on $`H_0^1(M_{\alpha,\varepsilon})`$. Then
(i) $`B_\alpha(\varphi)\ge b\|\varphi\|^2_{H^1}`$ with $`b=b(\varepsilon)\gt 0`$ for all even-even $`\varphi`$ with zero mean on the orbits of $`\psi_\alpha`$,
(ii) for $`\alpha=\frac12-\delta`$ the same holds for all $`\varphi`$ odd in $`x`$ and even in $`y`$,
(iii) for $`\alpha=\frac12+\delta`$ there is $`\varphi`$ odd in $`x`$ and even in $`y`$ with $`B_\alpha(\varphi)\lt 0`$.

*Proof.* Let $`\|\varphi\|_\varepsilon^2=\int_{D'}(\varphi_Y^2+\varepsilon^2\varphi_x^2+\varphi^2)dx\,dY`$.

*Step 1 (forms at the approximate flow).* Let $`F_{app}(\psi_{app})=\langle\Delta\psi_{app}\rangle`$. By Proposition 4, $`\varepsilon^2F_{app}'(\psi_{app})=F_0'(\psi_0)+O(\varepsilon^2)`$ uniformly. In $`(x,Y)`$ coordinates

```math
B_{app}(\varphi)=\int_M|\nabla\varphi|^2+F'_{app}(\psi_{app})\varphi^2=\frac1\varepsilon\int_{D'}\varphi_Y^2+\varepsilon^2\varphi_x^2+\varepsilon^2F_{app}'(\psi_{app})\varphi^2 .
```

So $`\varepsilon B_{app}(\varphi)=\mathcal B_\alpha(\varphi)+\varepsilon^2\int\varphi_x^2+O(\varepsilon^2)\int\varphi^2`$. By Lemma 7, for small $`\varepsilon`$ we have $`\varepsilon B_{app}(\varphi)\ge c\|\varphi\|_\varepsilon^2`$ for all $`\varphi\in H^1_0`$ if $`\alpha=\frac12-\delta`$. If $`\alpha=\frac12+\delta`$ the function $`\varphi=a(x)(1-\rho)`$ of Lemma 7 has $`\varepsilon B_{app}(\varphi)\le-c\lt 0`$.

Now let $`\varphi`$ be even-even with zero mean on the orbits of $`\psi_{app}`$. Let $`X_{app}`$ and $`X_0`$ be the charts of Lemma 8 in the $`(x,Y)`$ plane for $`\psi_{app}`$ and $`\psi_0`$, and $`\Theta=X_{app}\circ X_0^{-1}`$. It preserves $`dx\,dY`$, maps level sets to level sets, respects parity, and $`\Theta-\mathrm{id}=O(\varepsilon^2)`$ in $`C^1`$, because $`\psi_{app}`$ and so $`X_{app}`$ are smooth in $`\varepsilon^2`$. So $`\tilde\varphi=\varphi\circ\Theta`$ has zero mean on the circles $`\rho=`$ const. The chain rule gives $`\tilde\varphi_Y=\varphi_Y\circ\Theta+O(\varepsilon^2)(|\varphi_x|+|\varphi_Y|)`$, and $`\varepsilon^2|\varphi_x|=\varepsilon\cdot\varepsilon|\varphi_x|`$. Hence $`\varepsilon B_{app}(\varphi)=\mathcal B_\alpha(\tilde\varphi)+\varepsilon^2\int\tilde\varphi_x^2+O(\varepsilon)\|\tilde\varphi\|^2_\varepsilon`$. By Lemma 6, $`\varepsilon B_{app}(\varphi)\ge c\|\varphi\|_\varepsilon^2`$ for small $`\varepsilon`$ and all $`\alpha\in A`$. Since $`\|\cdot\|_\varepsilon`$ and $`\|\cdot\|_{H^1(M)}`$ are polynomially equivalent, Corollary 12 applies with $`b_0^{-1}`$ polynomially bounded.

*Step 2 (solution).* Work in the closed subspace of even-even $`(c,\xi)`$. By Proposition 4(c), with the factor $`\varepsilon^{-2}`$ from $`\Delta=\varepsilon^{-2}(\partial_Y^2+\varepsilon^2\partial_x^2)`$, $`r_b=\Delta\psi_{app}-F_{app}(\psi_{app})`$ is $`O(\varepsilon^{2J})`$ in every $`C^m`$ in $`(x,Y)`$ coordinates. So $`\|N(0,0)\|_{\mathcal Z}\le C_J\varepsilon^{2J-K}`$, and the term with $`\nabla r_b`$ in (5.4) has norm at most $`C_J\varepsilon^{2J-K}`$ as a map from $`\mathcal X`$ to $`\mathcal Z`$. By Step 1 and Corollary 12 with $`V=F_{app}'(\psi_{app})`$, $`DN(0,0)`$ is invertible with inverse bounded by $`C\varepsilon^{-K}`$, once $`J`$ is large and $`\varepsilon`$ is small. By Lemma 9 $`D^2N`$ is bounded by $`C\varepsilon^{-K}`$ on a ball of radius $`C^{-1}\varepsilon^K`$. Here $`K`$ does not depend on $`J`$. The contraction principle for $`v\mapsto v-DN(0,0)^{-1}N(v)`$ gives a unique zero in a ball of radius $`C^{-1}\varepsilon^{3K}`$, of norm at most $`C_J\varepsilon^{2J-2K}`$. Take $`J`$ large. $`N`$ depends continuously on $`\alpha`$, so the solution does.

*Step 3 (forms at the exact flow).* Let $`X=X_{app}\circ\Phi_c\circ S_\xi`$ be the chart of the solution. $`S_\xi`$ has Jacobian $`1+2\xi+\partial_t\xi`$, so $`\varphi`$ has zero mean on the orbits of $`\psi_\alpha`$ if and only if $`\tilde\varphi=(\varphi\circ X)(1+2\xi+\partial_t\xi)`$ has zero circle means. By $`H^4\subset C^2`$ in two dimensions, $`\xi`$ and its $`(t,\tau)`$ derivatives up to order 2 are $`O(\varepsilon^L)`$. So $`D(\Phi_c\circ S_\xi)-1=O(\varepsilon^L)`$, and $`|\nabla(\varphi\circ X)-\nabla\tilde\varphi|\le C\varepsilon^L(|\nabla\tilde\varphi|+R^{-1}|\tilde\varphi|)`$. The function $`e(R)=F_\alpha(\psi_\alpha)\circ X=\langle E(c,\xi)\rangle`$ differs from $`\langle E(0,0)\rangle=F_{app}(\psi_{app})\circ X_{app}`$ by the mean of a smooth function of size $`O(\varepsilon^{L-K})`$ plus an element of $`Y^2_\beta`$ of norm $`O(\varepsilon^{L-K})`$. Since $`F_\alpha'(\psi_\alpha)\circ X=-e'(R)/(2I_1R)`$, we get

```math
|F'_\alpha(\psi_\alpha)\circ X-F'_{app}(\psi_{app})\circ X_{app}|\le C\varepsilon^{L-K}R^{\beta-2}.
```

If $`\tilde\varphi`$ has zero circle means, (6.7) bounds $`\int R^{\beta-2}\tilde\varphi^2`$ and $`\int R^{-2}\tilde\varphi^2`$ by $`\int|\nabla\tilde\varphi|^2`$. So $`|B_\alpha(\varphi)-B_{app}(\tilde\varphi\circ X_{app}^{-1})|\le C\varepsilon^{L-K}\int_{\mathbb D}|\nabla\tilde\varphi|^2dz`$. The map $`\varphi\mapsto\tilde\varphi`$ is a bijection of $`H^1_0`$ that keeps parity. Functions odd in $`z_1`$ and even in $`z_2`$ have zero circle means. With $`L`$ large, (i), (ii), (iii) follow from Step 1. $`\square`$

## 8. Smoothness

A function near a point is $`O_\infty(R^\kappa)`$ if its $`(t,\tau)`$ derivatives of all orders are $`O(R^\kappa)`$, where $`R`$ is the distance to the point.

**Proposition 14.** Let $`X_b`$ be a base chart. There is $`r_1\gt 0`$ such that if $`N(c,\xi)=0`$, $`c_3=c_4=0`$, $`\xi`$ is even in $`z_2`$ and $`|c|+\|\xi\|_{Y^4_\beta}\le r_1`$, then the flow $`\psi`$ is in $`C^\infty(\bar M)`$. The number $`r_1`$ and bounds for every $`C^m`$ norm are uniform for $`X_b`$ in a compact set of $`C^\infty`$. For the flows of Proposition 13 the same conclusion holds, for each small $`\varepsilon`$ and uniformly in $`\alpha\in A`$.

*Proof.* *Step 1 (angular derivatives).* $`X'=X_b\circ\Phi_c`$ is again a base chart, so we may take $`c=0`$ and $`X_b=X'`$. From Proposition 11 with $`V=0`$ and (5.4), for $`\varphi=2I_1R^2\dot\xi`$,

```math
\|\dot\xi\|_{Y^4_\beta}\le C\big(\|DN(0,0)(0,\dot\xi)\|_{\mathcal Z}+\|(1-\langle\cdot\rangle)(V\varphi-\nabla r_b\cdot\dot X)\|_{\mathcal Z}+\|R^2\dot\xi\|_{H^1}\big).
```

Here $`\nabla r_b\cdot\dot X=\dot\xi\,\partial_t(r_b\circ X_b)`$, and $`\partial_t(r_b\circ X_b)`$ is $`R`$ times a conormal symbol. So the middle term is at most $`C\|R\dot\xi\|_{Y^2_\beta}`$. For every $`\sigma\gt 0`$ we have $`\|R\dot\xi\|_{Y^2_\beta}\le\sigma\|\dot\xi\|_{Y^4_\beta}+C_\sigma\|R^2\dot\xi\|_{L^2(\mathcal C)}`$. (For $`t\lt -t_\sigma`$ use $`R\le e^{-t_\sigma}`$, and for $`t\ge-t_\sigma`$ interpolate $`H^2`$ between $`H^4`$ and $`L^2`$.) So the middle term can be absorbed. As $`\|DN(0,\xi)-DN(0,0)\|\le C\|\xi\|`$, for $`\|\xi\|\le r_1`$ we get

```math
\|\dot\xi\|_{Y^4_\beta}\le C\big(\|DN(0,\xi)(0,\dot\xi)\|_{\mathcal Z}+\|\dot\xi\|_{Y^3_\beta}\big).\tag{8.1}
```

(For Proposition 13, $`C`$ is polynomially bounded in this argument, because $`\sigma`$ and $`t_\sigma`$ can be chosen polynomially, and $`\|\xi\|\le\varepsilon^L`$ with $`L`$ large. So the same estimate holds.)

Let $`\xi_h(R,\tau)=\xi(R,\tau+h)`$ and let $`N_h`$ be the map $`N(0,\cdot)`$ for the base map $`X_b\circ\mathrm{Rot}_h`$. Since $`X_b\circ S_\xi\circ\mathrm{Rot}_h=(X_b\circ\mathrm{Rot}_h)\circ S_{\xi_h}`$ and rotations keep circles, $`N_h(\xi_h)=0`$. As in Lemma 9, $`N_h(\xi)`$ is smooth in $`(h,\xi)`$. (The symmetry under $`z\mapsto\bar z`$ was used only in Step 3 of Proposition 11, and we apply (8.1) only at $`h=0`$.) With $`D_h\xi=(\xi_h-\xi)/h`$,

```math
\int_0^1DN_0(\xi+\theta(\xi_h-\xi))d\theta\,[D_h\xi]=\frac{N_0(\xi_h)-N_0(\xi)}h=-\frac{(N_h-N_0)(\xi_h)}h ,
```

because both $`N_h(\xi_h)`$ and $`N_0(\xi)`$ vanish. The right side is bounded in $`\mathcal Z`$. The operator on the left differs from $`DN_0(\xi)`$ by $`O(\|\xi_h-\xi\|)\to0`$. $`D_h\xi`$ is bounded in $`Y^3_\beta`$, as $`\xi\in Y^4_\beta`$. By (8.1) $`D_h\xi`$ is bounded in $`Y^4_\beta`$, so $`\partial_\tau\xi\in Y^4_\beta`$. Suppose $`\partial_\tau^i\xi\in Y^4_\beta`$ for $`i\le i_0`$, $`i_0\ge1`$. Then $`h\mapsto\xi_h`$ is $`C^{i_0}`$ with values in $`Y^4_\beta`$. Differentiate $`N_h(\xi_h)=0`$ $`i_0`$ times. This gives $`DN_h(\xi_h)\partial_h^{i_0}\xi_h=\mathcal G(h)`$, where $`\mathcal G`$ is a smooth expression in $`h`$ and $`\partial_h^i\xi_h`$ with $`i\lt i_0`$. So $`\mathcal G`$ is $`C^1`$ in $`h`$. Take difference quotients at $`h=0`$ and use (8.1) as before. So $`\partial_\tau^{i_0+1}\xi\in Y^4_\beta`$. By induction all $`\partial_\tau^i\xi`$ are in $`Y^4_\beta`$.

*Step 2 (radial derivatives).* By (5.2) $`E=\mathcal A_0\,\partial_t^2\xi+\mathcal A_1`$, where $`\mathcal A_0\neq0`$ and $`\mathcal A_1`$ are smooth functions of $`z,\tau,\xi,\partial\xi,\partial_t\partial_\tau\xi,\partial_\tau^2\xi`$. Indeed, by (5.4) the coefficient of $`\partial_t^2\xi`$ is at $`\xi=0`$ a nonzero multiple of $`a^{tt}`$, and it stays nonzero for small $`\xi`$. As $`E=e(R)`$ and $`\langle\partial_t^2\xi\rangle=0`$, we find $`\partial_t^2\xi=(e-\mathcal A_1)/\mathcal A_0`$ with $`e=\langle\mathcal A_1/\mathcal A_0\rangle/\langle1/\mathcal A_0\rangle`$. By induction all $`\partial_t^i\partial_\tau^k\xi`$ exist and are bounded by $`CR^\beta`$, up to the wall. (The right side vanishes at $`\xi=0`$ up to $`R`$ times a conormal symbol, by Lemma 9.) So $`\xi=O_\infty(R^\beta)`$, and $`\psi`$ is smooth in $`\bar M`$ away from its maximum point.

*Step 3 (the centre).* Place the origin at the maximum point $`X'(0)`$ and choose linear coordinates, again called $`z`$, in which the quadratic part of $`q=I_1-\psi`$ is $`I_1|z|^2`$. By the symmetry in $`y`$ they are $`x`$ and $`y`$ up to factors, so $`\Delta`$ is a constant multiple of an operator $`P`$ as in Lemma 10. Let $`(\mathbf P_\kappa)`$, for $`\kappa\gt 2`$ not an integer, be the statement: $`q=p+O_\infty(R^\kappa)`$ with a polynomial $`p`$ of degree less than $`\kappa`$. By (5.1) $`|S_\xi(z)|^2=R^2(1+2\xi)`$, so $`q=I_1|X'^{-1}|^2(1+O_\infty(R^\beta))`$, and $`(\mathbf P_{2+\beta})`$ holds. We show that $`(\mathbf P_\kappa)`$ implies $`(\mathbf P_{\kappa'})`$ for every non-integer $`\kappa'\in(\kappa,\kappa+\delta')`$, where $`\delta'=\min(\kappa-2,1)`$. Starting from $`2.4`$ this reaches every $`\kappa`$ (for example $`2.4,2.75,3.45,4.4,\dots`$), and so $`q`$ is smooth at the centre.

(a) *Structure of $`F`$.* Write $`\Delta q=\Upsilon(q)`$. On a line through $`0`$ with signed parameter $`\varrho`$, $`\varsigma=\mathrm{sgn}(\varrho)\sqrt q`$ equals a polynomial in $`\varrho`$ with nonzero linear term plus $`O_\infty(|\varrho|^{\kappa-1})`$. Inverting, $`\Upsilon(\varsigma^2)=\Delta q`$ is a polynomial in $`\varsigma`$ plus $`O_\infty(|\varsigma|^{\kappa-2})`$. The left side is even in $`\varsigma`$, so the odd coefficients of degree less than $`\kappa-2`$ vanish. Hence $`\Upsilon(s)=\Pi(s)+e(s)`$ with a polynomial $`\Pi`$ and $`e=O_\infty(s^{(\kappa-2)/2})`$.

(b) *Equation for $`\chi=q-p`$.* $`\Pi(q)=\Pi(p)+O_\infty(R^\kappa)`$. As $`q-I_1R^2=O_\infty(R^{2+\delta'})`$, $`e(q)=e(I_1R^2)+O_\infty(R^{\kappa-2+\delta'})`$. So $`\Delta\chi=e(I_1R^2)+(\Pi(p)-\Delta p)+O_\infty(R^{\kappa-2+\delta'})`$. The polynomial $`\Pi(p)-\Delta p`$ is $`O(R^{\kappa-2})`$, so its terms have degree at least $`n-2`$ with $`n=\lceil\kappa\rceil`$. Hence it is $`h+O(R^{n-1})`$ with $`h`$ homogeneous of degree $`n-2`$, and $`n-1\gt \kappa-2+\delta'`$.

(c) *Mean of $`\chi`$.* The area of $`\{q\lt s\}`$ is a constant times $`s`$. Let $`r_p(R,\tau)`$ and $`r_q(R,\tau)`$ be the polar radii of the levels $`\{p=I_1R^2\}`$ and $`\{q=I_1R^2\}`$. Since $`p`$ is a polynomial, $`r_p^2=R^2(1+\sum_{i\ge1}R^ib_i(\tau))`$ with $`b_i(\tau+\pi)=(-1)^ib_i(\tau)`$, so $`\int r_p^2d\tau`$ is a smooth function of $`R^2`$. Also $`I_1(r_q^2-r_p^2)=-\chi+O_\infty(R^{\kappa+\delta'})`$, because $`\partial q/\partial(R^2)=I_1+O(R^{\delta'})`$ and $`\chi`$ changes by $`O_\infty(R^{\kappa+\delta'})`$ when $`R`$ is replaced by $`r_q`$. As $`\int r_q^2d\tau`$ is a multiple of $`R^2`$, $`\langle\chi\rangle`$ is a smooth function of $`R^2`$ plus $`O_\infty(R^{\kappa+\delta'})`$. It is $`O(R^\kappa)`$, so $`\langle\chi\rangle=\gamma R^n+O_\infty(R^{\kappa+\delta'})`$ with $`\gamma=0`$ if $`n`$ is odd.

(d) *Removing degree $`n`$.* There is a homogeneous polynomial $`\pi`$ of degree $`n`$ with $`P\pi-h'\in\mathbb CR^{n-2}`$ and $`\langle\pi\rangle=\gamma R^n`$, where $`h'`$ is the multiple of $`h`$ that corresponds to $`\Delta`$ and $`P`$. For $`n`$ even take any homogeneous $`\pi`$ with $`P\pi=h'`$ and add a multiple of $`R^ng_1(n)`$. This is a polynomial with $`P(R^ng_1)=R^{n-2}`$ and mean $`\mathcal DR^n/n^2\ne0`$, by (6.2) and the proof of Lemma 10. For $`n`$ odd $`\langle\pi\rangle=0`$ holds for every homogeneous $`\pi`$. Then $`\chi'=\chi-\pi`$ satisfies $`\Delta\chi'=\tilde e(R)+O_\infty(R^{\kappa-2+\delta'})`$ and $`\langle\chi'\rangle=O_\infty(R^{\kappa+\delta'})`$. (If $`n\gt \kappa+\delta'`$, omit $`\pi`$.) So $`\chi''=\chi'-\langle\chi'\rangle`$ has zero circle means, is $`O_\infty(R^\kappa)`$ (for $`n\gt \kappa`$) and $`(1-\langle\cdot\rangle)P\chi''=O_\infty(R^{\kappa-2+\delta'})`$. Cut off near the centre and move the line in the transform of Proposition 11, Step 3, from below $`\kappa`$ to $`\kappa'`$. At most the integer $`n`$ is crossed. By Lemma 10 $`\chi''`$ is a homogeneous polynomial of degree $`n`$ plus an element of $`Y^0_{\kappa'}`$, and Step 1 of Proposition 11, for every $`m`$, gives all derivatives. As $`\kappa'`$ was arbitrary below $`\kappa+\delta'`$, this is $`(\mathbf P_{\kappa'})`$. All bounds are uniform. $`\square`$

**Corollary 15.** Fix a small $`\varepsilon`$. The flows $`\psi_\alpha`$, $`\alpha\in A`$, of Proposition 13 are smooth, satisfy the hypotheses of Lemma 1, and are continuous in $`\alpha`$ in $`C^\infty`$. (Functions on different vessels are compared after composition with $`(x,\varepsilon Y_\alpha(x,p))`$, $`(x,p)\in\bar D`$.) Their charts $`X_\alpha`$ from Lemma 8 are base charts and continuous in $`\alpha`$ in $`C^\infty`$.

*Proof.* Proposition 14 gives uniform bounds in every $`C^m`$. By Proposition 13 the flows are continuous in $`\alpha`$ in $`C^0`$. By compactness they are continuous in every $`C^m`$. The maximum of $`\psi_\alpha`$ is nondegenerate, because its quadratic part is that of $`I_1|X'^{-1}|^2`$, and there is no other critical point, by (5.1). Apply Lemma 8. $`\square`$

## 9. Off-centre flows

Fix $`\delta\in(0,\delta_*]`$ and a small $`\varepsilon`$. For $`\alpha\in A`$ use the base chart $`X_\alpha`$ of the exact symmetric flow, and let $`N_\alpha`$ be the map of Lemma 9 for it. Then $`N_\alpha(0,0)=0`$ and $`r_b=0`$, so by (5.4) $`DN_\alpha(0,0)`$ is $`\mathcal K_\alpha\varphi=(1-\langle\cdot\rangle)(\Delta\varphi-V_\alpha\varphi)`$ with $`V_\alpha=F_\alpha'(\psi_\alpha)`$. By Corollary 15 $`N_\alpha`$ and its derivatives are continuous in $`\alpha`$. We work with $`(c,\xi)`$ even in $`z_2`$, so $`c_3=c_4=0`$, and write $`\mathcal X^+,\mathcal Z^+`$ for these subspaces.

**The odd eigenvalue.** On functions odd in $`x`$ the circle mean vanishes, so there $`\mathcal K_\alpha\varphi=\Delta\varphi-V_\alpha\varphi`$. Let $`\lambda(\alpha)`$ be the lowest eigenvalue of $`-\Delta+V_\alpha`$ in $`H^1_0(M_{\alpha,\varepsilon})`$ among functions odd in $`x`$ and even in $`y`$. Restriction to $`x\gt 0`$ shows that this is at least the lowest Dirichlet eigenvalue of $`-\Delta+V_\alpha`$ on the half vessel $`M\cap\{x\gt 0\}`$. That domain is connected, so the lowest eigenvalue there is simple with a positive eigenfunction. By uniqueness this eigenfunction is even in $`y`$. So the two numbers are equal, and $`\lambda(\alpha)`$ is a simple eigenvalue. Let $`e_\alpha`$ be the eigenfunction, odd in $`x`$, positive for $`x\gt 0`$, with $`\|e_\alpha\|_{L^2}=1`$. It is smooth on $`\bar M`$. In the chart $`X_\alpha`$ the forms depend continuously on $`\alpha`$, so $`\lambda(\alpha)`$ and $`e_\alpha`$ (in $`C^\infty`$) are continuous. By Proposition 13

```math
\lambda(\tfrac12-\delta)\gt 0\gt \lambda(\tfrac12+\delta).\tag{9.1}
```

Let $`b=\inf\{\alpha\in A:\lambda(\alpha)\lt 0\}`$ and $`a=\sup\{\alpha\le b:\lambda(\alpha)\gt 0\}`$. Then $`\lambda=0`$ on $`[a,b]`$, and arbitrarily close to $`a`$ on the left there are points with $`\lambda\gt 0`$, and arbitrarily close to $`b`$ on the right there are points with $`\lambda\lt 0`$. (Possibly $`a=b`$.) As $`\lambda(\alpha)`$ is simple and the spectrum is continuous in $`\alpha`$, there is an interval $`A'=[\alpha_-,\alpha_+]\supset[a,b]`$ inside the interior of $`A`$ with $`\lambda(\alpha_-)\gt 0\gt \lambda(\alpha_+)`$, such that for $`\alpha\in A'`$ all other eigenvalues in the odd class are at least some $`\lambda'\gt 0`$.

**Reduction to one equation.** For $`\alpha\in A'`$ let $`v_\alpha\in\mathcal X^+`$ be the element that gives $`\varphi=e_\alpha`$ in (5.3). It exists by Proposition 11, because $`\mathcal K_\alpha e_\alpha=-\lambda(\alpha)e_\alpha\in\mathcal Z`$ (a smooth function odd in $`z_1`$ vanishes at $`0`$). Let $`k_\alpha\in\mathcal Z^+`$ be $`e_\alpha`$ read in the chart, and $`\ell_\alpha(v)=\int_M\varphi_ve_\alpha`$, where $`\varphi_v`$ is given by (5.3). Consider for $`q\in\mathcal X^+`$ and $`\sigma\in\mathbb R`$

```math
\mathcal F(s,\alpha,q,\sigma)=\big(N_\alpha(sv_\alpha+q)-\sigma k_\alpha,\ \ell_\alpha(q)\big)=0\in\mathcal Z^+\times\mathbb R .\tag{9.2}
```

$`\mathcal F`$ is smooth in $`(s,q,\sigma)`$, and $`\mathcal F`$ and its derivatives are continuous in $`\alpha`$. At $`(0,\alpha,0,0)`$ it vanishes. The derivative in $`(q,\sigma)`$ there is $`(q,\sigma)\mapsto(\mathcal K_\alpha q-\sigma k_\alpha,\ell_\alpha(q))`$. It is an isomorphism. In the class even in $`z_1`$ this is Corollary 12 with Proposition 13(i). In the odd class one has to solve $`(\Delta-V_\alpha)\varphi-\sigma e_\alpha=f`$ and $`\int\varphi e_\alpha=\gamma`$. Pairing with $`e_\alpha`$ gives $`\sigma=-\int fe_\alpha-\lambda(\alpha)\gamma`$. Then $`\varphi=\gamma e_\alpha+\varphi^\perp`$, where $`\varphi^\perp`$ is unique, since the other eigenvalues are at least $`\lambda'\gt 0`$. Proposition 11 gives $`\varphi\in\mathcal E`$. The inverse is bounded uniformly on the compact set $`A'`$. By the implicit function theorem there are $`s_0\gt 0`$ and unique small solutions $`q(s,\alpha),\sigma(s,\alpha)`$ for $`|s|\le s_0`$, $`\alpha\in A'`$, $`C^1`$ in $`s`$, with $`q,\sigma,\partial_sq,\partial_s\sigma`$ continuous in $`(s,\alpha)`$. As $`N_\alpha(0)=0`$, $`q(0,\alpha)=0`$ and $`\sigma(0,\alpha)=0`$. Differentiate (9.2) in $`s`$ at $`s=0`$: $`\mathcal K_\alpha(v_\alpha+\partial_sq)=\partial_s\sigma\,k_\alpha`$ and $`\ell_\alpha(\partial_sq)=0`$. As $`\mathcal K_\alpha v_\alpha=-\lambda(\alpha)k_\alpha`$, uniqueness gives

```math
\partial_sq(0,\alpha)=0,\qquad\partial_s\sigma(0,\alpha)=-\lambda(\alpha).
```

So $`\sigma(s,\alpha)=s\,m(s,\alpha)`$ with $`m(s,\alpha)=\int_0^1\partial_s\sigma(\theta s,\alpha)d\theta`$ continuous and $`m(0,\alpha)=-\lambda(\alpha)`$.

**Conclusion.** $`m(0,\alpha_-)\lt 0\lt m(0,\alpha_+)`$. By continuity $`m(s,\alpha_-)\lt 0\lt m(s,\alpha_+)`$ for all small $`s`$. By the intermediate value theorem, for every small $`s\neq0`$ there is $`\alpha(s)\in(\alpha_-,\alpha_+)`$ with $`m(s,\alpha(s))=0`$. Then $`\sigma=0`$ and $`N_{\alpha(s)}(sv+q)=0`$ with $`q=q(s,\alpha(s))=o(s)`$ and $`v=v_{\alpha(s)}`$. Let $`\psi`$ be the flow (5.1) of $`(c,\xi)=sv+q`$, for one such small $`s\ne0`$. It has the following properties.

- It is smooth on $`\bar M`$ by Proposition 14, since $`(c,\xi)`$ is small. By (5.1) it vanishes on the wall, is positive inside, has one critical point, and this is a nondegenerate maximum of value $`I_1`$. The area condition holds by Section 5, and $`\Delta\psi=F(\psi)`$ by Lemma 9. So by Lemma 1 $`\nabla^\perp\psi`$ is an isochronal steady Euler flow in $`M_{\alpha(s),\varepsilon}`$.
- It is not symmetric under $`x\to-x`$. Suppose it is. Then its maximum point $`X_\alpha(\Phi_c(0))`$ lies on $`x=0`$, so $`\Phi_c(0)`$ has first coordinate zero. For small $`c=(c_1,c_2,0,0)`$ this first coordinate is $`c_1(1+O(|c|))`$, because it is smooth in $`c`$, has derivative $`c_1`$ at $`c=0`$, and vanishes when $`c_1=0`$. So $`c_1=0`$. Then $`\Phi_c`$ commutes with $`z_1\mapsto-z_1`$. The level curves of $`\psi`$ are symmetric, so $`\xi`$ is even in $`z_1`$. So the odd part of $`(c,\xi)`$ vanishes. But the odd part is $`sv+o(s)`$ with $`v\ne0`$ odd, which is not zero for small $`s\neq0`$. This is a contradiction.

The vessel is symmetric, so $`\psi^*(x,y)=\psi(-x,y)`$ satisfies all hypotheses of Lemma 1 in the same vessel. The symmetric flow $`\psi_{\alpha(s)}`$ of Proposition 13 also lives in this vessel. The three functions $`\psi,\psi^*,\psi_{\alpha(s)}`$ are positive inside with the same maximum $`I_1`$. If the velocities of two of them were proportional, then, since all vanish on the wall, the functions would be proportional, with factor $`1`$. But $`\psi\ne\psi^*`$, and $`\psi,\psi^*`$ are not symmetric while $`\psi_{\alpha(s)}`$ is. So no two of the three flows are constant multiples of one another. As $`\alpha(s)\in(\frac12-\delta,\frac12+\delta)`$, the Theorem is proved. $`\blacksquare`$

## 10. Remarks

1. **Consistency with known results.** On the disk the isochronal flow is unique (Lemma 3.20 of arXiv:2203.17221). The vessels here are long and thin and have aspect ratio of order $`\varepsilon`$, so there is no conflict. Existence near an ellipse follows there from structural stability of flows that satisfy a positivity condition. At the crossing $`\lambda(\alpha)=0`$ the operator $`-\Delta+F'(\psi)`$ has a kernel, so that condition fails.
2. **Mechanism.** At $`\varepsilon=0`$ the wall value of $`\bar e`$ in (4.2) is $`1-2\alpha(1-x^2)`$. It is a positive multiple of the slope of the half-height of the vessel as a function of $`1-x^2`$. When the middle of the vessel stops being its thickest part ($`\alpha\gt 1/2`$), the centre of the eddy prefers to move to one side.
3. **Size of $`\alpha-1/2`$ (formal, not used in the proof).** Near $`x=0`$ and $`\alpha=1/2`$ insert $`\varphi=a(x)(1-p^2)`$ in the form of Section 7. By Lemma 7 its potential part is about $`8\int(x^2-(2\alpha-1))a^2dx`$, because $`2\int_{-1}^1\nu^2(1-p^2)dp=8\int_{-1}^1\frac{1-p^2}{(1+p^2)^2}dp=8`$ at $`x=0`$. The gradient part is $`\varepsilon^2\cdot\frac{64}{105}\int a'^2dx`$, because $`\int_{-1}^1(1-p^2)^2\frac{1+p^2}2dp=\frac{64}{105}`$. This is a harmonic oscillator with length of order $`\sqrt\varepsilon`$. Its lowest odd state has zero energy when $`2\alpha-1=3\varepsilon\sqrt{8/105}`$. So one expects the crossing at $`\alpha-\frac12\approx\frac32\sqrt{8/105}\,\varepsilon\approx0.414\,\varepsilon`$. The numerical crossings agree with this. The ratio $`(\alpha-\frac12)/\varepsilon`$ is 0.424, 0.434, 0.442, 0.449, 0.460, 0.469 at $`\varepsilon=0.05, 0.1, 0.15, 0.2, 0.3, 0.5`$ (computed values, `runs/crossings.log`).
4. **What is not shown.** $`\varepsilon(\delta)`$ is not explicit, so the theorem names a family of vessels but no single numerical vessel. The direction of the branch and the stability of the flows are not studied.
