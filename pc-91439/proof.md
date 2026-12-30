# Unit coupling stabilizes every synchronous critical cycle

## 0. Statement

Let $`a\gt 0`$, $`b=1+a`$, $`M\gt 1`$. Let $`(X,Y)`$ be the periodic orbit of

```math
X'=aX(Y-1),\qquad Y'=Y(1-X),\qquad (X(0),Y(0))=(M,1),
```

and let $`T`$ be its (minimal) period. Let $`P`$ be the map from $`0`$ to $`T`$ of

```math
d'=-Xd+bv,\qquad v'=-Xd-v .
```

This is the transverse system of the question at $`K=1`$ (that is, $`r=2K-1=1`$).

Where this system comes from. The pair of sliders obeys $`\dot\theta_i=1-V_i\theta_i`$ and $`\frac d{dt}(\log V_i+b\log\theta_i)=a(1-V_i)+K(V_j-V_i)`$. Linearize at the synchronous orbit with $`V=X/Y`$, $`\theta=Y`$, and let $`d,v`$ be the half differences of the variations of $`\log V_i,\log\theta_i`$. Then $`\frac{dv}{dt}=-\frac vY-\frac XYd`$ and $`\frac{d}{dt}(d+bv)=-(a+2K)\frac XYd`$. With $`ds=dt/Y`$ this is $`v'=-Xd-v`$ and $`d'=-(2K-1)Xd+bv`$, which is the system above at $`K=1`$.

**Theorem.**

1. For every $`a\gt 0`$ and every $`M\gt 1`$ one has $`|\operatorname{tr}P|\lt 1+e^{-2T}`$. Hence both eigenvalues of $`P`$ have modulus strictly below one.
2. For every $`a\ge 2`$ and every $`M\gt 1`$ one has the stronger uniform bound

```math
\bigl|\operatorname{tr}P-2e^{-T}\bigr|\lt \tfrac{9}{10}\,(1-e^{-T})^2 .
```

Part 2 gives $`1+e^{-2T}-|\operatorname{tr}P|\gt \frac1{10}(1-e^{-T})^2`$ for $`a\ge2`$, because $`2e^{-T}+(1-e^{-T})^2=1+e^{-2T}`$.

**Notation.** $`F(u)=u-1-\log u`$. The function $`F(X)+aF(Y)`$ is constant on the orbit. Write its value as $`aE`$, so $`F(M)=aE`$ and $`E\gt 0`$. For fixed $`a`$ the map $`M\mapsto E`$ is a smooth increasing bijection from $`(1,\infty)`$ to $`(0,\infty)`$. Put

```math
P_1=\int_0^T\frac{ds}{Y},\qquad \mathcal H=4\sinh^2(T/2)=e^{T}+e^{-T}-2,\qquad c=T\,P_1 .
```

Note $`e^{-T}\mathcal H=(1-e^{-T})^2`$.

**Known parts.** The case $`a\le2`$ (Section 1) and the exact solution $`\varphi`$ in Section 3 are in the proposal note that posed the question. They are proved again here so that the text is complete. The increase of the period with the energy is a known theorem (Waldvogel 1986 and Rothe 1985, as cited in the reference list of arXiv 2612.11835). The two papers were not opened and nothing here depends on them. Lemma 7 proves the fact again with the explicit bounds that are needed.

## 1. The determinant and the case $`a\le2`$

The coefficient matrix has trace $`-X-1`$. From $`X'/X=a(Y-1)`$ and $`Y'/Y=1-X`$ and periodicity,

```math
\int_0^T Y\,ds=T,\qquad \int_0^T X\,ds=T. \tag{1}
```

So $`\det P=e^{-2T}\in(0,1)`$. For a real $`2\times2`$ matrix with determinant $`\Delta\in(0,1)`$, both eigenvalues lie in the open unit disk if and only if $`|\operatorname{tr}|\lt 1+\Delta`$. (A non-real pair has modulus $`\sqrt\Delta\lt 1`$ and $`|\operatorname{tr}|\lt 2\sqrt\Delta\lt 1+\Delta`$. For real roots of the same sign, with product $`\Delta\lt 1`$, the condition says that the characteristic polynomial is positive at $`\pm1`$, which excludes exactly the case that one root has modulus at least one.)

**Lemma 1 (known).** If $`0\lt a\le2`$ then both eigenvalues of $`P`$ have modulus below one.

*Proof.* Along solutions

```math
\Bigl(d^2+\frac bX v^2\Bigr)'=-2Xd^2+2bdv-2bdv-\frac{2b}{X}v^2-\frac bXa(Y-1)v^2=-2Xd^2-\frac bX(2-a+aY)v^2 .
```

For $`a\le2`$ the right side is negative unless $`d=v=0`$, since $`aY\gt 0`$. The quadratic form $`d^2+(b/X)v^2`$ is positive definite and takes the same coefficients at $`s=0`$ and $`s=T`$. So $`P`$ is a strict contraction in this norm (the unit sphere is compact). $`\square`$

From now on $`a\ge2`$, except where another range is stated.

## 2. A periodic string

Put $`d=e^{-s}p`$, $`v=e^{-s}q`$, $`p=Yu`$. Then $`p'=(1-X)p+bq`$ and $`q'=-Xp`$. Since $`Y'/Y=1-X`$,

```math
u'=\lambda\,\frac{q}{Y},\qquad q'=-XY\,u \tag{2}
```

with $`\lambda=b=a+1`$. Let $`D(\lambda)`$ be the trace of the monodromy matrix of (2) over $`[0,T]`$, for any complex $`\lambda`$. The factor $`Y`$ is $`T`$-periodic, so

```math
\operatorname{tr}P=e^{-T}D(a+1).\tag{3}
```

Both claims follow from bounds of $`D(a+1)-2`$ against $`\mathcal H`$. Indeed

```math
|D(a+1)-2|\lt \tfrac9{10}\mathcal H \iff |\operatorname{tr}P-2e^{-T}|\lt \tfrac9{10}(1-e^{-T})^2 ,
```

and then $`|\operatorname{tr}P|\lt 2e^{-T}+(1-e^{-T})^2=1+e^{-2T}`$.

**Lemma 2 (all $`a\gt 0`$).** $`D`$ is entire. All zeros of $`D-2`$ are real and nonnegative. Zero is a simple zero, with $`D'(0)=-c`$. If $`\lambda_1\le\lambda_2\le\dots`$ are the positive zeros, listed with multiplicity, then

```math
D(\lambda)-2=-c\,\lambda\prod_{k\ge1}\Bigl(1-\frac{\lambda}{\lambda_k}\Bigr),\qquad \sum_k\lambda_k^{-1}\lt \infty. \tag{4}
```

*Proof.* $`D`$ is entire because (2) is linear in $`\lambda`$. The matrix in (2) has trace zero, so the monodromy matrix has determinant one, and $`D(\lambda)=2`$ holds exactly when $`1`$ is an eigenvalue. Then (2) has a nonzero $`T`$-periodic solution $`(u,q)`$. Multiply $`q'=-XYu`$ by $`\bar u`$, integrate, and integrate by parts:

```math
-\int XY|u|^2=\int q'\bar u=-\int q\,\bar u'=-\bar\lambda\int\frac{|q|^2}{Y}.
```

So $`\bar\lambda\int|q|^2/Y=\int XY|u|^2\ge0`$. If $`q\equiv0`$ then $`u\equiv0`$, which is excluded. So $`\lambda`$ is real and $`\lambda\ge0`$.

At $`\lambda=0`$ the monodromy matrix is lower triangular with unit diagonal, so $`D(0)=2`$. The part of the trace that is linear in $`\lambda`$ comes from one factor $`\lambda/Y`$ and one factor $`-XY`$ in the Dyson series, in either order. The two orders together fill the square $`[0,T]^2`$, so $`D'(0)=-\int XY\int 1/Y`$. From $`Y'=Y-XY`$ and (1), $`\int XY=\int Y=T`$. So $`D'(0)=-TP_1=-c\neq0`$.

For $`\lambda\neq0`$ put $`q=\lambda^{-1/2}w`$. Then $`u'=\lambda^{1/2}w/Y`$ and $`w'=-\lambda^{1/2}XYu`$, so $`|D(\lambda)|\le2\exp\bigl(|\lambda|^{1/2}\int_0^T\max(1/Y,XY)\,ds\bigr)`$. So $`D-2`$ has order at most $`1/2`$. Hadamard's factorization theorem for order below one gives (4). $`\square`$

## 3. The exact eigenvalue $`\lambda=a`$

**Lemma 3 (all $`a\gt 0`$).** At $`\lambda=a`$ the system for $`(p,q)`$ has the periodic solution $`\varphi=(a(1-Y),\,X-1)`$. Moreover $`D(a)=2`$ and

```math
D'(a)=T'(E)\,(P_1-T),\qquad P_1-T=\frac1a\int_0^T\frac{(X-1)^2}{Y}ds\gt 0,\tag{5}
```

where $`T'(E)`$ is the derivative of the period at fixed $`a`$.

*Proof.* At $`\lambda=a`$ the system is $`p'=(1-X)p+aq`$, $`q'=-Xp`$. For $`\varphi`$: $`p'=-aY(1-X)`$, and $`(1-X)a(1-Y)+a(X-1)=-aY(1-X)`$. Also $`q'=aX(Y-1)=-Xp`$. So $`\varphi`$ is a solution.

Let $`\xi=\partial_E\log X`$ and $`\eta=\partial_E\log Y`$ at fixed $`s`$, where the initial point is $`(M(E),1)`$. These derivatives exist because the flow and $`M(E)`$ are smooth. From $`(\log X)'=a(Y-1)`$, $`(\log Y)'=1-X`$ we get $`\xi'=aY\eta`$, $`\eta'=-X\xi`$. Differentiating $`F(X)+aF(Y)=aE`$ gives

```math
(X-1)\xi+a(Y-1)\eta=a. \tag{6}
```

Put $`\psi=(\xi,1+\eta)`$. By (6), $`(1-X)\xi+a(1+\eta)=a(Y-1)\eta-a+a+a\eta=aY\eta=\xi'`$, and $`(1+\eta)'=-X\xi`$. So $`\psi`$ is a solution too.

The period $`T(E)`$ is smooth by the implicit function theorem. Differentiating $`\log X(s+T(E),E)=\log X(s,E)`$ in $`E`$ gives $`\xi(s+T)=\xi(s)-T'a(Y-1)`$, and in the same way $`\eta(s+T)=\eta(s)-T'(1-X)`$. So

```math
\psi(s+T)=\psi(s)+T'(E)\,\varphi(s),\qquad \varphi(s+T)=\varphi(s). \tag{7}
```

In the variables $`(u,q)`$ the Wronskian is

```math
W_0=\frac{a(1-Y)(1+\eta)-(X-1)\xi}{Y}=\frac{a(1-Y)-a}{Y}=-a ,
```

by (6). So $`\varphi,\psi`$ are a basis. By (7) the monodromy matrix in this basis is 
```math
N=\begin{pmatrix}1&T'\\0&1\end{pmatrix},
```
and $`D(a)=2`$.

Let $`\Phi`$ be the matrix with columns $`\varphi,\psi`$ in the variables $`(u,q)`$. Variation of parameters gives 
```math
D'(a)=\operatorname{tr}\bigl(N\int_0^T\Phi^{-1}\begin{pmatrix}0&1/Y\\0&0\end{pmatrix}\Phi\,ds\bigr).
```
The integrand is

```math
\frac1{W_0Y}\begin{pmatrix}\psi_q\varphi_q&\psi_q^2\\-\varphi_q^2&-\varphi_q\psi_q\end{pmatrix}.
```

The diagonal terms cancel in the trace, and $`D'(a)=T'\int-\varphi_q^2/(W_0Y)=\frac{T'}{a}\int(X-1)^2/Y`$.

Last, $`(1/Y)'=(X-1)/Y`$ and $`(X/Y)'=aX-aX/Y+X(X-1)/Y`$. The first gives $`\int X/Y=P_1`$. The second, with (1), gives $`\int X(X-1)/Y=aP_1-aT`$. Subtract $`\int(X-1)/Y=0`$ to get $`\int(X-1)^2/Y=a(P_1-T)`$. It is positive since $`X`$ is not constant. $`\square`$

## 4. The bound $`c\lt \mathcal H`$

**Lemma 4 (all $`a\gt 0`$).** $`T\,P_1\lt 4\sinh^2(T/2)`$.

*Proof.* Let $`z`$ be the $`T`$-periodic function with $`z(s)=s`$ on $`[0,T)`$. Put $`y=\log Y`$. Then for some constant $`k`$

```math
y(s)=k+\frac1T\int_0^TX(\vartheta)\,z(s-\vartheta)\,d\vartheta .
```

Indeed the right side is periodic and, since $`z`$ has slope one and one jump of size $`-T`$ per period, its derivative is $`\frac1T\int X-X(s)=1-X(s)=y'(s)`$. The weight $`X/T`$ is a probability density. By convexity of the exponential function,

```math
e^{y(s)-y(t)}\le\frac1T\int_0^TX(\vartheta)\,e^{z(s-\vartheta)-z(t-\vartheta)}d\vartheta .
```

For $`s\ne t`$ in $`[0,T)`$ the exponent takes two different values, each on a set of positive measure (it changes by $`\pm T`$ when $`\vartheta`$ passes $`s`$ or $`t`$), and $`X\gt 0`$. So the inequality is strict. Integrate over $`(s,t)\in[0,T]^2`$. The inner double integral does not depend on $`\vartheta`$ by periodicity. So

```math
\int Y\int\frac1Y\lt \int_0^Te^{s}ds\int_0^Te^{-t}dt=(e^T-1)(1-e^{-T})=\mathcal H .
```

The left side is $`TP_1`$ by (1). $`\square`$

## 5. The logarithmic well

For $`h\gt 0`$ let $`u_-\lt 1\lt u_+`$ be the two solutions of $`F(u)=h`$. Put

```math
g(h)=\frac{d}{dh}\log\frac{u_+}{u_-},\qquad W(h)=h\,g(h)^2,\qquad G=\sqrt W .
```

**Lemma 5.** Let $`2\theta=\log(u_+/u_-)\gt 0`$ and $`m=\theta\coth\theta-1`$. Then $`u_\pm=1+m\pm\theta`$. With $`\alpha=1/(u_+-1)`$, $`\beta=1/(1-u_-)`$, $`\delta=\beta-\alpha`$ we have $`g=\alpha+\beta`$, $`\alpha\gt 0`$, $`\beta\gt 1`$ and

```math
\tfrac23\lt \delta\lt 1. \tag{8}
```

The function $`W`$ extends to a real analytic function near $`h=0`$ with $`W(0)=2`$, and for $`h\gt 0`$

```math
h\,W'=W\Bigl(1-\frac W2+h\kappa\Bigr),\qquad \kappa=2\delta-\tfrac32\delta^2,\qquad \tfrac12\lt \kappa\lt \tfrac23,\qquad \kappa\le1-\frac{h}{2W}. \tag{9}
```

*Proof.* From $`F(u_+)=F(u_-)`$ we get $`u_+-u_-=2\theta`$, and $`u_+=e^{2\theta}u_-`$. So $`u_\pm=\theta e^{\pm\theta}/\sinh\theta=\theta\coth\theta\pm\theta`$. From $`u_\pm'=u_\pm/(u_\pm-1)`$ we get $`(\log u_\pm)'=1/(u_\pm-1)`$, so $`g=\alpha+\beta`$. Clearly $`\alpha\gt 0`$, and $`0\lt u_-\lt 1`$ gives $`\beta\gt 1`$. Also $`\alpha=1/(\theta+m)`$, $`\beta=1/(\theta-m)`$, so

```math
g=\frac{2\theta}{\theta^2-m^2},\qquad\delta=\frac{2m}{\theta^2-m^2},\qquad (m+1)^2-\theta^2=\frac{\theta^2}{\sinh^2\theta}. \tag{10}
```

*Upper bound in (8).* $`\delta\lt 1`$ means $`(m+1)^2\lt 1+\theta^2`$, that is $`\theta^2/\sinh^2\theta\lt 1`$. This holds.
*Lower bound in (8).* $`\delta\gt 2/3`$ means $`m^2+3m-\theta^2\gt 0`$. With (10) this is $`\theta^2/\sinh^2\theta+\theta\coth\theta-2\gt 0`$. Multiply by $`\sinh^2\theta`$ and put $`x=2\theta`$. We need

```math
\frac{x^2}4+\frac x4\sinh x-\cosh x+1=\sum_{k\ge1}\frac{k/2-1}{(2k)!}x^{2k}+\frac{x^2}4=\sum_{k\ge3}\frac{k/2-1}{(2k)!}x^{2k}\gt 0 .
```

This holds. (The $`k=1`$ term is $`-x^2/4`$ and cancels. The $`k=2`$ term is zero.)

*Analyticity.* $`h=u_+-1-\log u_+=m-\log(\theta/\sinh\theta)`$ is an even analytic function of $`\theta`$ near $`0`$, with $`h=\theta^2/2+O(\theta^4)`$. So $`h`$ is an analytic function of $`\theta^2`$ with nonzero derivative at $`0`$, and $`\theta^2`$ is analytic in $`h`$. Also $`dh/d\theta=2/g=(\theta^2-m^2)/\theta`$ is $`\theta`$ times an even analytic function with value $`1`$ at $`0`$. So $`W=4h/(dh/d\theta)^2`$ is analytic in $`h`$, with $`W(0)=4\cdot\frac12=2`$.

*Equation.* $`\alpha'=-u_+/(u_+-1)^3=-(\alpha^3+\alpha^2)`$ and $`\beta'=-u_-/(1-u_-)^3=-(\beta^3-\beta^2)`$. With $`\alpha^3+\beta^3=\frac g4(g^2+3\delta^2)`$ and $`\beta^2-\alpha^2=g\delta`$,

```math
2gg'=-\frac{g^2}2\bigl(g^2+3\delta^2-4\delta\bigr). \tag{11}
```

So $`W'=g^2+2hgg'=g^2\bigl(1-\frac{hg^2}2+h\frac{4\delta-3\delta^2}2\bigr)`$, which is the equation in (9). On $`(\frac23,1)`$ the function $`\kappa`$ decreases from $`\frac23`$ to $`\frac12`$. So $`\frac12\lt \kappa\lt \frac23`$.

*Last bound in (9).* Since $`h/W=1/g^2`$, it says $`g^2(3\delta^2-4\delta+2)\ge1`$. We have $`g\gt \beta\gt 1`$. If $`g\ge\frac43`$, use $`3\delta^2-4\delta+2\ge\frac23`$ and $`\frac{16}9\cdot\frac23=\frac{32}{27}\gt 1`$. If $`1\lt g\lt \frac43`$, then $`\delta=2\beta-g\gt 2-g\gt \frac23`$. The quadratic increases on $`[\frac23,\infty)`$, so it is at least $`3(2-g)^2-4(2-g)+2=3g^2-8g+6`$. The function $`g^2(3g^2-8g+6)`$ equals $`1`$ at $`g=1`$ and has derivative $`12g(g-1)^2\ge0`$. $`\square`$

**Lemma 6.** For every $`h\gt 0`$:

- (i) $`2+\frac h2\le W\le2+h`$.
- (ii) $`G'\gt 0`$, so $`G\gt \sqrt2`$, and $`hG'/G\lt \frac12`$.
- (iii) $`G'\le\frac5{24}\sqrt{2+h/2}`$ and $`G'\le\dfrac{1+1/(2h)}{2\sqrt{2+h/2}}`$.
- (iv) $`G'\lt \frac4{15}\sqrt2`$.

*Proof.* (i), upper bound. Put $`Z=2+h-W`$. By (9) with $`\kappa\le1-h/(2W)`$,

```math
hW'\le W\Bigl(1+h-\frac W2\Bigr)-\frac{h^2}2. \tag{12}
```

Insert $`W=2+h-Z`$, so $`1+h-\frac W2=\frac{h+Z}2`$ and $`\frac12(2+h-Z)(h+Z)=h+Z+\frac{h^2}2-\frac{Z^2}2`$. So $`hZ'=h-hW'\ge-Z+\frac{Z^2}2`$, that is $`(hZ)'\ge\frac{Z^2}2\ge0`$. Since $`hZ\to0`$ as $`h\to0`$, $`Z\ge0`$.

(i), lower bound. By (9) with $`\kappa\gt \frac12`$, $`hW'\ge W(1-\frac W2+\frac h2)`$. So

```math
\frac{d}{dh}\frac{he^{h/2}}{W}=e^{h/2}\Bigl(\frac{1+h/2}{W}-\frac{hW'}{W^2}\Bigr)\le\frac{e^{h/2}}2 .
```

Integrate from $`0`$: $`he^{h/2}/W\le e^{h/2}-1`$, so $`W\ge h/(1-e^{-h/2})`$. For $`x\gt 0`$ we have $`x/(1-e^{-x})=\frac x2+\frac x2\coth\frac x2\ge1+\frac x2`$. With $`x=h/2`$ this gives $`W\ge2+\frac h2`$.

(ii) By (i) and $`\kappa\gt \frac12`$, $`1-\frac W2+h\kappa\gt 1-\frac{2+h}2+\frac h2=0`$, so $`W'\gt 0`$. Next $`hG'/G=\frac12+hg'/g`$, and $`g'=\alpha'+\beta'\lt 0`$, because $`\alpha'\lt 0`$ and $`\beta'=-\beta^2(\beta-1)\lt 0`$.

(iii) First bound. $`\kappa\lt \frac23`$ gives

```math
G'=\frac{W'}{2\sqrt W}\le\frac{\sqrt W}{2h}\Bigl(1+\frac{2h}3-\frac W2\Bigr).
```

The right side is a decreasing function of $`W`$ for $`W\ge\frac23(1+\frac{2h}3)`$. The value $`2+\frac h2`$ is in this range, and $`W\ge2+\frac h2`$. So we may replace $`W`$ by $`2+\frac h2`$, and the bracket becomes $`\frac{2h}3-\frac h4=\frac{5h}{12}`$. Second bound. In (12) the maximum of $`W(1+h)-\frac{W^2}2`$ over $`W`$ is $`\frac{(1+h)^2}2`$, so $`W'\le\frac{(1+h)^2-h^2}{2h}=1+\frac1{2h}`$. Divide by $`2\sqrt W\ge2\sqrt{2+h/2}`$.

(iv) The first bound in (iii) increases in $`h`$ and the second decreases. At $`h=2`$ both equal $`\frac{5\sqrt3}{24}`$. So $`G'\le\frac{5\sqrt3}{24}`$ for all $`h`$, and $`\bigl(\frac{5\sqrt3}{24}\bigr)^2=\frac{25}{192}\lt \frac{32}{225}=\bigl(\frac{4\sqrt2}{15}\bigr)^2`$. $`\square`$

## 6. The period

**Lemma 7 (all $`a\gt 0`$, $`E\gt 0`$).** With $`d\omega=dt/\sqrt{t(1-t)}`$ on $`(0,1)`$,

```math
T(E)=\frac1{\sqrt a}\int_0^1G(Et)\,G(aE(1-t))\,d\omega(t). \tag{13}
```

Moreover, with $`\rho(x)=\dfrac{1}{2\max(x,15/4)}`$,

```math
0\lt \frac{T'(E)}{T(E)}\le\rho(E)+a\,\rho(aE),\qquad T^2\le S:=\frac{\pi^2}a\Bigl(2+\frac E2\Bigr)\Bigl(2+\frac{aE}2\Bigr). \tag{14}
```

*Proof.* In $`(x,y)=(\log X,\log Y)`$ the orbit system is Hamiltonian, $`x'=\partial_yH`$, $`y'=-\partial_xH`$, $`H=F(e^x)+aF(e^y)`$. So $`dx\,dy=ds\,dH`$ in the coordinates (time, energy), and $`T`$ is the derivative of the area of $`\{H\le\eta\}`$ with respect to $`\eta`$, at $`\eta=aE`$. The image of $`dx`$ under $`F(e^x)`$ is $`g(h)dh`$, since $`\log(u_+/u_-)`$ is the length of $`\{F(e^x)\le h\}`$. The image of $`dy`$ under $`aF(e^y)`$ is $`\frac1ag(h/a)dh`$. So the area is $`\int_0^\eta\bigl(\int_0^{\eta'}g(\eta'-h)\frac1ag(h/a)dh\bigr)d\eta'`$. By $`g=G/\sqrt h`$ the inner integral is continuous in $`\eta'`$, so it is the derivative. At $`\eta=aE`$ with $`h=aEt`$ it becomes $`\int_0^1g(aE(1-t))\,g(Et)\,E\,dt`$, which is (13).

$`G`$ is $`C^1`$ on $`[0,\infty)`$ by Lemma 5, so we may differentiate under the integral:

```math
\sqrt a\,T'=\int tG'(Et)G(aE(1-t))\,d\omega+a\int(1-t)G(Et)G'(aE(1-t))\,d\omega=:I_1+aI_2 .
```

Both are positive by Lemma 6 (ii). Since $`xG'(x)\lt \frac12G(x)`$, $`I_1\le\frac1{2E}\sqrt aT`$ and $`aI_2\le a\frac1{2aE}\sqrt aT`$.

Second bound for $`I_1`$: by Lemma 6 (iv), $`I_1\le\frac{4\sqrt2}{15}\int tG(aE(1-t))d\omega`$. Here $`t`$ increases and $`G(aE(1-t))`$ decreases. By Chebyshev's integral inequality for the probability measure $`\omega/\pi`$, whose mean of $`t`$ is $`\frac12`$, this is at most $`\frac{4\sqrt2}{15}\cdot\frac12\int G(aE(1-t))d\omega`$. Since $`G(Et)\ge\sqrt2`$, this is at most $`\frac2{15}\sqrt aT`$. In the same way (exchange $`t`$ and $`1-t`$) $`I_2\le\frac2{15}\sqrt aT`$. Together, $`I_1\le\rho(E)\sqrt aT`$ and $`aI_2\le a\rho(aE)\sqrt aT`$, because $`\rho(x)=\min(\frac2{15},\frac1{2x})`$.

For $`T^2`$ use the Cauchy-Schwarz inequality in (13), $`W\le2+h`$ and the mean $`\frac12`$ of $`t`$ and of $`1-t`$:

```math
aT^2\le\int W(Et)d\omega\int W(aE(1-t))d\omega\le\pi\Bigl(2+\frac E2\Bigr)\pi\Bigl(2+\frac{aE}2\Bigr).\ \square
```

**Lemma 8.** For every $`T\gt 0`$, $`\Theta:=1-\dfrac{T^2}{\mathcal H}`$ satisfies $`0\lt \Theta\lt 1`$ and $`\Theta\le\dfrac{5T^2}{60+3T^2}`$.

*Proof.* Let $`\tau=T^2`$. Then $`\mathcal H=\tau+\frac{\tau^2}{12}k`$ with $`k=\sum_{j\ge0}c_j\tau^j`$, $`c_j=\frac{24}{(2j+4)!}`$, $`c_0=1`$. Since $`c_{j+1}/c_j=\frac1{(2j+5)(2j+6)}\le\frac1{30}`$, we have $`k-1\le\frac{\tau k}{30}`$. So $`\Theta=\frac{\tau k/12}{1+\tau k/12}`$ and

```math
\frac1\Theta=1+\frac{12}{\tau k}=1+\frac{12}\tau-\frac{12(k-1)}{\tau k}\ge1+\frac{12}\tau-\frac{12}{30}=\frac{60+3\tau}{5\tau}.\ \square
```

**Lemma 9.** Let $`a\ge2`$, $`E\gt 0`$. Then

```math
\Bigl(1+\frac1a\Bigr)\frac{T'(E)}{T}\,\Theta\lt \frac9{10} .
```

*Proof.* Put $`z=1/a\in(0,\frac12]`$ and let $`x=(1+z)B`$, where $`B`$ is any upper bound of $`\rho(E)+a\rho(aE)`$. By (14) and Lemma 8 the left side is at most $`x\Theta`$, and $`\Theta\lt 1`$, $`\Theta\le\frac{5S}{60+3S}`$ (the right side increases with $`S`$). So it is enough to show one of

```math
\text{(A)}\ \ x\lt \tfrac9{10},\qquad\text{(B)}\ \ S\bigl(5x-\tfrac{27}{10}\bigr)\lt 54 .
```

We use $`\pi\lt 3.1416`$, so $`\pi^2\lt 9.87`$ and $`\frac{31}6\pi^2\lt 51`$. (The bound for $`\pi`$ follows from Machin's formula $`\pi=16\arctan\frac15-4\arctan\frac1{239}`$ and partial sums of the alternating series. The program checks this in fractions.)

*Case 1: $`aE\le\frac{15}4`$.* Then $`E\le\frac{15}8`$ and $`B=\frac2{15}(1+a)`$, $`x=\frac2{15}\frac{(1+z)^2}z`$. If $`5x\le\frac{27}{10}`$, (B) is clear. Otherwise the left side of (B) increases with $`E`$ at fixed $`a`$, so we may insert $`aE=\frac{15}4`$, which gives $`S\le\frac{31}8\pi^2z(2+\frac{15}8z)`$. Then

```math
S\Bigl(5x-\frac{27}{10}\Bigr)\le\frac{31}8\pi^2\Bigl(2+\frac{15}8z\Bigr)\Bigl(\frac23(1+z)^2-\frac{27}{10}z\Bigr).
```

As $`z^2\le\frac z2`$, the last bracket is at most $`\frac23-\frac{31}{30}z`$. The product of the two brackets is then at most $`\frac43+\bigl(\frac54-\frac{31}{15}\bigr)z-\frac{31}{16}z^2\le\frac43`$. So the bound is $`\frac{31}6\pi^2\lt 51\lt 54`$.

*Case 2: $`aE\ge\frac{15}4`$ and $`E\le\frac{15}8`$.* Then $`B=\frac2{15}+\frac1{2E}`$ and $`z\le\frac{4E}{15}\le\frac12`$. Again only $`5x\gt \frac{27}{10}`$ matters. Both $`S=\pi^2(2+\frac E2)(2z+\frac E2)`$ and $`x`$ increase with $`z`$ at fixed $`E`$, so we may insert $`z=\frac{4E}{15}`$. Then $`S=\frac{31}{30}\pi^2E(2+\frac E2)`$ and

```math
E\Bigl(5x-\frac{27}{10}\Bigr)=E\Bigl(\Bigl(1+\frac{4E}{15}\Bigr)\Bigl(\frac23+\frac5{2E}\Bigr)-\frac{27}{10}\Bigr)=\frac52-\frac{41}{30}E+\frac8{45}E^2\le\frac52-\frac{31}{30}E ,
```

since $`E\le\frac{15}8`$. The product with $`2+\frac E2`$ is at most $`5+\bigl(\frac54-\frac{31}{15}\bigr)E-\frac{31}{60}E^2\le5`$. So the left side of (B) is at most $`\frac{31}6\pi^2\lt 51\lt 54`$.

*Case 3: $`\frac{15}8\le E\le\frac{15}4`$.* Then $`aE\ge\frac{15}4`$, $`B=\frac2{15}+\frac1{2E}\le\frac25`$ and $`x\le\frac32\cdot\frac25=\frac35`$. So (A) holds.

*Case 4: $`E\ge\frac{15}4`$.* Then $`B=\frac1E\le\frac4{15}`$ and $`x\le\frac25`$. So (A) holds. $`\square`$

## 7. $`\lambda=a`$ is the first positive zero

**Lemma 10 (all $`a\gt 0`$, $`E\gt 0`$).** $`\lambda_1=a`$, and $`\lambda_k\gt a`$ for $`k\ge2`$.

*Proof.* Fix $`a`$ and write $`D_E(\lambda)`$. By Lemmas 3 and 7, $`D_E'(a)=T'(P_1-T)\gt 0`$. So $`a`$ is a simple zero of $`D-2`$ for every $`E\gt 0`$. The point $`0`$ is a simple zero by Lemma 2. It remains to show that $`D-2`$ has no zero in $`(0,a)`$. Let $`\mathcal E`$ be the set of $`E\gt 0`$ with this property.

*Small $`E`$ belong to $`\mathcal E`$.* On the orbit $`F(X)\le aE`$ and $`F(Y)\le E`$, because both terms of $`F(X)+aF(Y)=aE`$ are nonnegative. Since $`F`$ vanishes only at $`1`$, $`X\to1`$ and $`Y\to1`$ uniformly in $`s`$ as $`E\to0`$. By (13), the continuity of $`G`$ and $`G(0)=\sqrt2`$, $`T\to\frac1{\sqrt a}\cdot2\cdot\pi=2\pi/\sqrt a`$. Rescale time to $`s=T\sigma`$ with $`0\le\sigma\le1`$. The coefficient matrix of (2) becomes 
```math
T\begin{pmatrix}0&\lambda/Y\\-XY&0\end{pmatrix}.
```
As $`E\to0`$ it converges to 
```math
\frac{2\pi}{\sqrt a}\begin{pmatrix}0&\lambda\\-1&0\end{pmatrix},
```
uniformly in $`\sigma\in[0,1]`$ and in $`\lambda`$ in any compact set. By Gronwall's inequality the monodromy matrices converge uniformly for $`\lambda`$ in that set. The limit system $`u'=\lambda q`$, $`q'=-u`$ over the length $`2\pi/\sqrt a`$ has the trace $`2\cos(2\pi\sqrt{\lambda/a})`$. So $`D_E(\lambda)-2\to2\cos(2\pi\sqrt{\lambda/a})-2=-4\sin^2(\pi\sqrt{\lambda/a})`$ uniformly on compact sets of complex $`\lambda`$. The limit has in $`|\lambda|\le\frac35a`$ only the simple zero $`0`$, and in $`|\lambda-a|\le\frac35a`$ only the double zero $`a`$. By Hurwitz's theorem, for small $`E`$ the first disk contains one zero of $`D-2`$, which is $`0`$, and the second contains two zeros, one of which is $`a`$. Call the other one $`\mu`$. It is real by Lemma 2, and $`\mu\neq a`$ since $`a`$ is simple. The two disks cover $`[0,a]`$. If $`\mu\lt a`$, then $`\mu`$ is the only zero in $`(0,a)`$, and it is simple. Since $`D'(0)\lt 0`$, $`D-2`$ is negative on $`(0,\mu)`$ and positive on $`(\mu,a)`$, so $`D'(a)\le0`$. This contradicts $`D'(a)\gt 0`$. So $`\mu\gt a`$ and $`E\in\mathcal E`$.

*$`\mathcal E`$ is open and closed in $`(0,\infty)`$.* $`D_E(\lambda)`$ is continuous in $`E`$, uniformly for $`\lambda`$ in compact sets. (The orbit and $`T`$ depend continuously on $`E`$, so the rescaled coefficient matrix does so uniformly in $`\sigma`$, and Gronwall's inequality applies as before.) Let $`E_0\gt 0`$ and choose $`\varepsilon\gt 0`$ such that the closed disks of radius $`\varepsilon`$ around $`0`$ and $`a`$ contain no other zero of $`D_{E_0}(\cdot)-2`$. For $`E`$ near $`E_0`$ each disk contains exactly one zero, by Hurwitz's theorem, and it is $`0`$ or $`a`$. If $`E_0\in\mathcal E`$, then $`|D_{E_0}(\cdot)-2|`$ has a positive minimum on $`[\varepsilon,a-\varepsilon]`$, so there is no zero there for $`E`$ near $`E_0`$, and $`E\in\mathcal E`$. If $`E_0\notin\mathcal E`$, there is a zero $`\mu_0\in(0,a)`$. For $`E`$ near $`E_0`$ there is a zero in a small disk around $`\mu_0`$ (Hurwitz). It is real, so it lies in $`(0,a)`$, and $`E\notin\mathcal E`$.

As $`(0,\infty)`$ is connected, $`\mathcal E=(0,\infty)`$. $`\square`$

## 8. End of the proof

Let $`a\ge2`$. Put $`\Lambda=a+1`$. By (4), Lemma 10 and $`\lambda_1=a`$,

```math
D(\Lambda)-2=c\,\frac{a+1}a\prod_{k\ge2}\Bigl(1-\frac{a+1}{\lambda_k}\Bigr). \tag{15}
```

*Case I: $`\lambda_2\le a+1`$.* Each $`\lambda_k\in(a,a+1]`$ gives a factor with $`|1-\frac{a+1}{\lambda_k}|\le\frac1a\le1`$. Each $`\lambda_k\gt a+1`$ gives a factor in $`(0,1)`$. The factor with $`k=2`$ is of the first kind. By Lemma 4,

```math
|D(\Lambda)-2|\le c\,\frac{a+1}{a^2}\le\frac34\,c\lt \frac34\,\mathcal H .
```

*Case II: $`\lambda_2\gt a+1`$ (or there is no $`\lambda_2`$).* On $`[a,a+1]`$ every factor $`1-\lambda/\lambda_k`$ with $`k\ge2`$ is positive and decreasing in $`\lambda`$. From (4), $`D'(a)=c\prod_{k\ge2}(1-a/\lambda_k)`$. So by (15), (5) and Lemma 4 (which gives $`P_1\lt \mathcal H/T`$), and $`T'\gt 0`$,

```math
0\lt D(\Lambda)-2\le\Bigl(1+\frac1a\Bigr)D'(a)=\Bigl(1+\frac1a\Bigr)T'(P_1-T)\lt \Bigl(1+\frac1a\Bigr)\frac{T'}{T}\Bigl(1-\frac{T^2}{\mathcal H}\Bigr)\mathcal H\lt \frac9{10}\mathcal H ,
```

where the last step is Lemma 9.

In both cases $`|D(a+1)-2|\lt \frac9{10}\mathcal H`$. By Section 2 this is part 2 of the Theorem, and it implies $`|\operatorname{tr}P|\lt 1+e^{-2T}`$ for $`a\ge2`$. For $`a\le2`$ use Lemma 1. This proves part 1 for all $`a\gt 0`$, $`M\gt 1`$. $`\blacksquare`$

## 9. Remarks

- No limit or region of parameters is excluded. Joint limits are covered because every estimate holds for all $`E\gt 0`$ and all $`a\ge2`$ with fixed constants.
- The constant $`\frac9{10}`$ is not optimal. In the numerical tests the ratio $`(\operatorname{tr}P-2e^{-T})/(1-e^{-T})^2`$ stays far below it.
- Part 2 is proved only for $`a\ge2`$. For $`a\lt 2`$ only part 1 is claimed.
- The result is about linear stability transverse to synchrony at $`K=1`$, as in the question. Nothing is claimed about nonlinear basins, other couplings or more than two sliders.
- Standard facts used without proof: Hadamard's factorization theorem, Hurwitz's theorem, smooth dependence of solutions on parameters, Chebyshev's integral inequality, Gronwall's inequality, Machin's formula.
