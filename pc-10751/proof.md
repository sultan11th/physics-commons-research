# An explicit limit-cycle bound for even-degree Liénard systems

## 1. Statement

Let $`n\ge 2`$ be even, $`C\ge 0`$ real, and
$`F(x)=x^n+a_{n-1}x^{n-1}+\dots+a_1x`$ with real $`a_i`$, $`|a_i|\le C`$. We study

(1) $`\dot x=y-F(x),\quad \dot y=-x`$.

The system $`\dot x=-y+F(x),\ \dot y=x`$ of the question is (1) with time reversed, so it has the same closed orbits. A limit cycle is a closed orbit that is isolated among closed orbits. Put $`Q(n,C)=(100\,n^2(C+1))^{3n}`$.

**Theorem 1.** System (1) has at most $`B(n,C)=\exp(\exp(\exp(Q(n,C))))`$ limit cycles in the whole plane.

**Theorem 2.** If $`n\ge4`$, at most $`n/2`$ limit cycles of (1) meet the outside of the disc of radius $`R(n,C)=\exp(Q(n,C))`$ around the origin.

There is no condition on $`a_1`$. Focus, centre and node are all covered.

**Notation used everywhere for $`n\ge 4`$.**
$`l=n/2`$, $`c=C+1\ge1`$, $`b=10n^2c\ge160`$, $`M=(4b)^n`$, $`r_1=1/(8c)`$, $`\psi=\frac1{2n}`$, $`\alpha=\frac1{8n}`$, $`\theta_Y=\frac1{16n}`$.
$`P(x)=F(x)-x^n`$, $`k(x)=F'(x)/x`$, $`F^-(x)=F(-x)`$, $`B_r`$ is the open disc of radius $`r`$ around the origin. $`n`$ is even, so $`F^-`$ has the same form as $`F`$, with $`a_j`$ replaced by $`(-1)^ja_j`$. $`\log`$ is the natural logarithm. Numerical constants are rounded in the safe direction, and `verify.py` rechecks the chain of constants in interval arithmetic on a grid.

**The case $`n=2`$.** Multiply (1) by $`e^{-2y}`$. The divergence of the product is $`e^{-2y}(-2x-a_1+2x)=-a_1e^{-2y}`$. If $`a_1\ne0`$, Green's formula excludes closed orbits. If $`a_1=0`$, then $`F`$ is even, the reflection $`(x,y,t)\to(-x,y,-t)`$ preserves (1), and the argument at the start of Section 8 shows that no closed orbit is isolated. So there are no limit cycles. From now on $`n\ge4`$.

**Reduction.** The map $`(x,y,t)\to(-x,y,-t)`$ turns (1) for $`F`$ into (1) for $`F^-`$. So we may assume $`a_1\ge0`$.

## 2. Arcs, return functions, and two general lemmas

For $`Y\gt 0`$ the *right arc* of $`F`$ from $`(0,Y)`$ is the forward orbit from $`(0,Y)`$ as long as $`x\gt 0`$.

**Lemma 1.** Let $`F`$ be as above.
(a) On a right arc $`y`$ decreases strictly. The arc either reaches the $`y`$-axis at a point $`(0,-h)`$ with $`h\gt 0`$, or tends to the origin. Once $`\dot x\lt 0`$ on the arc, $`\dot x\lt 0`$ until the exit.
(b) On the arc $`x\le X(Y):=\max(b,1.03\,Y^{1/n})`$, and $`h\le b^n+X(Y)`$. For an orbit in $`x\gt 0`$ that starts at a point where $`0\lt y\le M`$ and $`0\lt x\le4.1b`$ one has $`x\le 4.1b`$ and $`h\le b^n+4.1b`$.
(c) Let $`0\lt \sigma\le1`$, and suppose that an orbit in $`x\gt 0`$ starts at height $`y_0\gt 0`$, with $`x=0`$ or with $`x\ge\sigma/(8c)`$ at the start, exits at $`(0,-h)`$, and stays outside $`B_\sigma`$. Then its time length is at most $`1+8c(y_0+h)/\sigma`$.

*Proof.* First, for every complex polynomial with $`|a_i|\le c`$ $`(i\lt n)`$ and every complex $`x`$,

(2) $`|P(x)|\le\frac1{10n}\max(|x|,b)^n`$, and $`|P(x)|\le \frac{b}{10n}|x|^{n-1}`$ if $`|x|\ge1`$.

Indeed $`|P(x)|\le c\sum_{i\lt n}|x|^i\le c(n-1)|x|^{n-1}`$ for $`|x|\ge1`$, and $`c(n-1)\le b/(10n)`$. For $`|x|\le b`$ use $`|P(x)|\le c(n-1)b^{n-1}`$.

(a) $`\dot y=-x\lt 0`$. By (2) $`F(x)\to\infty`$ as $`x\to\infty`$, and $`y\le Y`$, so $`x`$ is bounded. Let $`-m=\min_{x\ge0}F\le 0`$. If $`y\lt -m-1`$ then $`\dot x\lt -1`$, so the arc exits in finite time. If the arc does not exit, it is therefore bounded and $`y`$ converges. Its limit set is invariant with constant $`y`$, so $`x=0`$ on it, and the limit set is an equilibrium, the origin. At an exit $`\dot x=y\le0`$, and $`y\ne0`$ because the origin is an equilibrium. At a point of $`x\gt 0`$ with $`\dot x=0`$ we have $`\ddot x=\dot y=-x\lt 0`$. So $`\dot x`$ changes sign at most once, from $`+`$ to $`-`$.

(b) At the largest $`x`$ of an arc from $`(0,Y)`$ we have $`F(x)=y\le Y`$. If $`x\ge b`$, (2) gives $`x^n(1-\frac1{40})\le Y`$. For an orbit from height at most $`M`$: $`\dot x=y-F(x)\lt 0`$ whenever $`x\ge4.1b`$, because then $`F(x)\ge0.97(4.1b)^n\gt M`$. Next, $`m\le b^n/(10n)`$ by (2). Put $`p=-m-y`$. While $`p\ge0`$ we have $`\dot x\le-p`$ and $`\dot p=x`$, so $`x\dot x+p\dot p\le0`$, and $`p`$ never exceeds the value of $`x`$ at the level $`y=-m`$. Hence $`h\le m+\max x`$.

(c) Put $`\omega=\sigma/(8c)\le1/8`$. For $`0\le x\le\omega`$ we have $`|F(x)|\le cx/(1-x)\le\sigma/7`$. Where $`x\lt \omega`$ and $`r\ge\sigma`$ we have $`|y|\ge0.99\sigma`$, hence $`|\dot x|\ge\sigma/2`$ and $`\dot x`$ has the sign of $`y`$. So an orbit that starts on the axis leaves the strip $`x\lt \omega`$ within time $`2\omega/\sigma`$. It can enter the strip again only with $`\dot x\le0`$, that is with $`y\lt 0`$, and then it exits within time $`2\omega/\sigma`$. An orbit that starts with $`x\ge\omega`$ has only the second passage. Both passages take at most $`4\omega/\sigma\le1/2`$. Where $`x\ge\omega`$, $`y`$ decreases at rate at least $`\omega`$, which takes time at most $`(y_0+h)/\omega`$. $`\square`$

When the arc exits we write $`h=h_F(Y)`$, $`H=h^2/2`$, $`V=Y^2/2`$ and $`I_F(Y)=\int F'(x)\,dt`$ over the arc.

**Variation formula.** For a smooth family $`F_\varepsilon`$ and start points $`(0,Y(\varepsilon))`$, let $`\delta`$ denote the derivative in $`\varepsilon`$. For $`f=(y-F,-x)`$ and $`z=(x,y)`$ one has $`\frac{d}{dt}(f\wedge\delta z)=-F'(x)\,f\wedge\delta z+f\wedge\delta f`$ with $`\delta f=(-\delta F,0)`$ and $`f\wedge\delta f=-x\,\delta F`$. At the start $`f\wedge\delta z=Y\delta Y`$. At the exit $`f=(-h,0)`$ and $`f\wedge\delta z=-h\,\delta y=h\,\delta h`$, where a shift along $`f`$ does not matter. Hence, with $`T`$ the exit time,

(3) $`\delta H=e^{-I_F}\,\delta V-\int_0^T e^{-\int_t^TF'(x)dt'}\,x\,\delta F(x)\,dt`$.

In particular $`dH/dV=e^{-I_F(Y)}\gt 0`$.

**Closed orbits.** A closed orbit surrounds the only equilibrium, the origin, so it meets the positive $`y`$-axis. On that half-axis $`\dot x=y\gt 0`$. The orbit follows a right arc to $`(0,-h)`$ and then an arc in $`x\lt 0`$. By the reflection, the arc in $`x\lt 0`$ traversed backward is a right arc of $`F^-`$. As $`h`$ increases strictly with $`Y`$, the return map on the half-axis is increasing, and a closed orbit meets the half-axis exactly once. So closed orbits correspond to the zeros of

(4) $`\Delta(Y)=h_F(Y)-h_{F^-}(Y)`$,

on the set of $`Y\gt 0`$ where both arcs exit. Limit cycles correspond to isolated zeros.

**Lemma 2 (complex extension).** Let $`A\ge1`$, $`X\ge1`$, $`0\lt \sigma\le1`$, $`T\gt 0`$. Let $`G(x)=\sum_{i=1}^na_ix^i`$ with real $`|a_i|\le A`$. Let $`z(t)=(x(t),y(t))`$, $`0\le t\le T`$, be a real solution of $`\dot x=y-G(x),\dot y=-x`$ with $`0\lt x\le X`$ for $`0\lt t\lt T`$, with $`x(0)\ge0`$ and $`y(0)\gt 0`$, and with $`z(T)=(0,-h)`$, $`h\ge\sigma`$. Suppose $`|y|\ge\sigma/2`$ wherever $`0\le x\le\sigma/(4A)`$ on it. Put
$`\Lambda=2An^2(X+1)^n`$, $`\eta=\sigma/(8A)`$, $`\delta=\frac\eta2e^{-\Lambda T}`$.
Then the exit height $`h`$ and the integral $`J=\int G'(x)dt`$ up to the exit extend to holomorphic functions $`h',J'`$ of the complex start point $`z_0'`$ and the complex coefficients $`a'`$ in the polydisc $`|z_0'-z(0)|\lt \delta`$ (maximum norm), $`|a_i'-a_i|\lt \delta`$. There $`|h'-h|\le2\eta`$ and $`|J'|\le\Lambda(T+1)`$. At real points with $`x'(0)\ge 0`$ (and $`x'(0)=0`$ if $`x(0)=0`$) they are the true values.

*Proof.* Let $`z'`$ be the solution with data $`z_0',a'`$, and $`D=|z'-z|`$ in the maximum norm. Note $`|a_i'|\le2A`$. As long as $`D\le1`$, the mean value theorem on the segment from $`z`$ to $`z'`$ gives $`D'\le\Lambda D+\delta\Lambda`$, because $`1+\sup_{|x|\le X+1}|G_{a'}'|\le1+2A\frac{n(n+1)}2(X+1)^{n-1}\le\Lambda`$ and $`\sum_{i\le n}X^i\le nX^n\le\Lambda`$. So $`D(t)\le2\delta e^{\Lambda T}-\delta\lt \eta`$, which is less than 1, and the solution exists on $`[0,T]`$. Put $`(x',y')=z'(T)`$. Then $`|x'|\lt \eta`$ and $`|y'+h|\lt \eta`$. On $`|x|\le\eta\le1/8`$ we have $`|G_{a'}(x)|\le2A\eta\cdot\frac87\le0.3\sigma`$. Solve $`dy/dx=-x/(y-G_{a'}(x))`$ along the segment from $`x'`$ to $`0`$. While $`|y+h|\le2\eta\le\sigma/4`$ we have $`|y-G_{a'}|\ge0.45\sigma`$, so $`y`$ changes by at most $`\eta\cdot\eta/(0.45\sigma)\le0.28\eta`$. So the solution reaches $`x=0`$ with $`|y+h|\le1.28\eta`$. Define $`-h'`$ as this end value, and $`J'=\int_0^TG_{a'}'(x')dt+\int_{x'}^0\frac{G_{a'}'(x)dx}{y-G_{a'}(x)}`$. Solutions of analytic differential equations depend holomorphically on start data and parameters, so $`h'`$ and $`J'`$ are holomorphic. Also $`|J'|\le\Lambda T+\Lambda\eta/(0.45\sigma)\le\Lambda(T+1)`$.

For real data, $`z'`$ cannot leave $`x\gt 0`$ where $`y'\gt 0`$, since $`\dot x=y`$ on the axis. Where $`|x'|\le\eta`$ and $`y'\lt 0`$, we have $`x\le2\eta=\sigma/(4A)`$ on the reference orbit, so $`|y'|\ge\frac\sigma2-\eta\ge0.375\sigma\gt 0.3\sigma\ge|G_{a'}(x')|`$ and $`\dot x'\lt 0`$. Here $`x'(t)\ge x(t)-\eta\ge-\eta`$ for all $`t\le T`$. So the crossing of the axis is unique, it lies on the orbit piece $`|x|\le\eta`$ just described, and $`h'`$, $`J'`$ are the true values. $`\square`$

If $`r\ge\sigma`$ along $`z`$, the condition $`|y|\ge\sigma/2`$ for $`x\le\sigma/(4A)`$ holds, since $`x\le\sigma/4`$ there. When two polydiscs of Lemma 2 with real centres overlap, their intersection is convex and contains real points with a real neighbourhood, and there both extensions are the true values. So the extensions agree, and together they define one holomorphic function on the union.

## 3. The part of a large arc above the level M

Here the coefficients are complex: $`|a_i|\le c`$ for $`i\lt n`$ and $`a_n=1`$. Let
$`D=\{Y\in\mathbb C:\ |\arg Y|\le\theta_Y,\ |Y|\ge4M\}`$.
For $`Y\in D`$ put $`L=|Y-M|`$, $`\nu=(Y-M)/L`$ and $`y(\tau)=Y-\nu\tau`$, $`0\le\tau\le L`$. This is the segment from $`Y`$ to $`M`$. With $`w=x^2/2`$ the equation $`dx/dy=(F(x)-y)/x`$ becomes

(5) $`\frac{dw}{d\tau}=\nu\,(y(\tau)-F(x)),\quad x=\sqrt{2w},\quad w(0)=0`$,

with the principal root. For real data this is the real arc, parametrised by $`y`$.

**Facts about the path.** $`|\arg y(\tau)|\le\theta_Y`$ and $`|y(\tau)|\ge\mathrm{Re}\,y(\tau)\ge M`$, because $`\mathrm{Re}\,Y\gt M`$. Also $`|\arg\nu|\le\alpha`$, since $`\tan|\arg(Y-M)|\le\tan\theta_Y/(1-\frac1{4\cos\theta_Y})\le\tan2\theta_Y`$. Moreover $`\frac{d|y|}{d\tau}=-\cos(\arg\nu-\arg y)\in[-1,-0.998]`$, and $`L\ge|Y|-M\ge\frac34|Y|`$.

**Lemma 3 (slow branch).** For $`|\arg y|\le\theta_Y`$, $`|y|\ge M`$ there is exactly one root $`x_s(y)`$ of $`F(x)=y`$ with $`|x_sy^{-1/n}-1|\lt \rho:=\frac b{4n^2|y|^{1/n}}\le\frac1{16n^2}`$. It is holomorphic in $`y`$ and in the $`a_i`$.

*Proof.* On $`|\zeta-1|=\rho`$ we have $`|\zeta^n-1-n(\zeta-1)|\le\frac{n^2\rho^2}2(1+\rho)^n\le0.04\,n\rho`$, so $`|\zeta^n-1|\ge0.8n\rho=\frac{b}{5n|y|^{1/n}}`$. By (2), $`|P(y^{1/n}\zeta)|/|y|\le\frac b{10n}|\zeta|^{n-1}|y|^{-1/n}\le\frac{0.102\,b}{n|y|^{1/n}}`$. Rouché's theorem compares $`F(y^{1/n}\zeta)/y-1`$ with $`\zeta^n-1`$, which has one zero in the disc. Holomorphy follows from the implicit function theorem. $`\square`$

**Lemma 4.** Let $`Y\in D`$. Then (5) has a solution on $`[0,L]`$ with the following properties.
(a) $`w\ne0`$ and $`|\arg w|\le\psi`$ for $`\tau\gt 0`$, and $`|x|^n\le4|Y|`$.
(b) There is $`\tau_1\le0.73|Y|^{\frac2n-1}\lt 1`$ with $`|x|^n\le|y|/4`$ for $`\tau\le\tau_1`$ and $`|x|^n\ge|y|/4`$ for $`\tau\ge\tau_1`$. For $`\tau\le\tau_1`$: $`|F(x)|\le0.26|y|`$ and $`d|w|/d\tau\ge0.7|y|\ge0.69|Y|`$.
(c) For $`\tau\ge\tau_1`$: $`\mathrm{Re}(\nu k(x))\ge0.24\,n|y|^{1-2/n}`$.
(d) The end value $`x_M:=x(L)`$ satisfies $`3.9b\le|x_M|\le4.1b`$.
(e) $`I_{top}(Y,a):=\int_0^L\nu k(x)\,d\tau`$ converges and $`\mathrm{Re}\,I_{top}\ge2|Y|`$.
(f) $`x_M`$ and $`I_{top}`$ are holomorphic in $`(Y,a)`$, and $`\partial x_M/\partial Y=\frac{Y}{x_M}e^{-I_{top}}`$. Hence $`|\partial x_M/\partial Y|\le e^{-|Y|}`$.

For real data, $`I_{top}=\int F'(x)dt`$ over the part of the arc with $`y\ge M`$.

*Proof.* *Start.* Let $`y=\eta(x,Y,a)`$ solve $`dy/dx=-x/(y-F(x))`$, $`\eta(0)=Y`$. It is holomorphic near $`x=0`$ and $`\eta=Y-\frac{x^2}{2Y}+O(x^3)`$. So $`2Y(Y-\eta)=x^2(1+O(x))`$, and $`v=(2Y(Y-\eta))^{1/2}=x(1+O(x))`$ is a local coordinate. Its inverse $`x=\mathcal X(v,Y,a)=v+O(v^2)`$ is holomorphic. Put $`v=(2Y\nu\tau)^{1/2}`$ with the principal root. This gives a solution of (5) for small $`\tau\gt 0`$ with $`w=\nu Y\tau(1+o(1))`$ and $`\arg w\to\arg(\nu Y)`$, where $`|\arg(\nu Y)|\le\alpha+\theta_Y\lt \psi`$.

*(a)* Suppose $`\arg w=\psi`$ at some $`\tau\gt 0`$. Then
$`|w|\frac{d\arg w}{d\tau}=\mathrm{Im}\big(e^{-i\psi}\nu(y-x^n-P(x))\big)`$.
The angle of $`e^{-i\psi}\nu y`$ lies in $`[-\psi-\alpha-\theta_Y,-\psi+\alpha+\theta_Y]`$, so this term contributes at most $`-|y|\sin\frac5{16n}`$. The angle of $`e^{-i\psi}\nu x^n`$ is $`(l-1)\psi+\arg\nu\in[\psi-\alpha,\frac14]`$, as $`l\psi=\frac14`$ and $`l\ge2`$, so the second term contributes at most $`-|x|^n\sin\frac3{8n}`$. Both sines exceed $`\sin\frac1{4n}\gt \frac1{5n}`$. By (2) $`|P(x)|\le\frac1{10n}(|x|^n+b^n)\le\frac1{10n}(|x|^n+|y|)`$. So $`\arg w`$ decreases strictly there. The case $`\arg w=-\psi`$ is symmetric. Hence the sector $`|\arg w|\le\psi`$ is not left as long as $`w\ne0`$. If $`|x|^n\ge4|y|`$, then $`|w|'=\mathrm{Re}(e^{-i\arg w}\nu(y-F))\le|y|+|P|-|x|^n\cos\frac14\le(0.25+0.04-0.96)|x|^n\lt 0`$. So $`|x|^n`$ never exceeds $`4|Y|`$. That $`w\ne0`$ for $`\tau\gt 0`$ follows from (b), which shows that $`|w|`$ increases where it is small. Away from $`w=0`$ equation (5) is regular, so the solution exists up to $`\tau=L`$.

*(b)* If $`|x|^n\le|y|/4`$, (2) gives $`|F(x)|\le\frac{|y|}4(1+\frac1{40})+\frac{b^n}{40}\le0.26|y|`$, as $`b^n\le|y|/256`$. Hence $`d|w|/d\tau\ge|y|(\cos(\psi+\alpha+\theta_Y)-0.26)\ge0.7|y|`$. So $`|x|^n-|y|/4`$ increases strictly wherever it is $`\le0`$, and it changes sign at most once. While $`\tau\le1`$ we have $`|y|\ge|Y|-1\ge0.99|Y|`$ and $`|w|\ge0.69|Y|\tau`$. As long as the sign has not changed, $`|w|\le\frac12(|Y|/4)^{2/n}\le\frac12|Y|^{2/n}`$. This gives $`\tau_1\le0.73|Y|^{2/n-1}\lt 1\lt L`$.

*(c)* For $`\tau\ge\tau_1`$ we have $`|x|\ge(M/4)^{1/n}\ge4b/\sqrt2\ge2.8b`$. Then $`xP'(x)`$ is at most $`(n-1)c\sum_{i\lt n}|x|^i\le1.01\,nc|x|^{n-1}`$. So $`k=nx^{n-2}(1+\epsilon)`$ with $`|\epsilon|\le1.01c/|x|\le0.003`$. The angle of $`\nu x^{n-2}`$ is at most $`\alpha+\frac{n-2}2\psi\lt \frac14`$. So $`\mathrm{Re}(\nu k)\ge0.96\,n|x|^{n-2}\ge0.96\,n(|y|/4)^{1-2/n}\ge0.24\,n|y|^{1-2/n}`$. In the same way, $`\mathrm{Re}(\nu k)\gt 0`$ whenever $`|x|\ge b`$, since then $`|\epsilon|\le0.01`$.

*(d)* Put $`q=y-F(x)`$. From (5), $`\frac{dw}{d\tau}=\nu q`$ and

(6) $`\frac{dq}{d\tau}=-\nu-\nu k(x)\,q`$, so $`\frac{d|q|}{d\tau}\le1-\mathrm{Re}(\nu k)|q|`$ for almost every $`\tau`$.

By (b), $`|q(\tau_1)|\le1.26|y(\tau_1)|`$. By (c) and $`|y|^{1-2/n}\ge M^{1/2}`$, integration over $`[\tau_1,L]`$, whose length is at least $`0.7|Y|`$, gives $`|q(L)|\le1.26|Y|e^{-0.67M^{1/2}|Y|}+(0.96M^{1/2})^{-1}\le0.01`$. So $`|F(x_M)-M|\le0.01`$. With $`F(x_M)=x_M^n(1+\epsilon')`$ and $`|\epsilon'|\le\frac b{10n|x_M|}\le0.009`$ from (2) and $`|x_M|\ge2.8b`$, we get $`|x_M|^n\in[0.98M,1.02M]`$, and $`4\cdot0.98^{1/4}\ge3.9`$, $`4\cdot1.02^{1/4}\le4.1`$.

*(e)* By (b), $`|x|\,d|x|=d|w|\ge0.69|Y|d\tau`$ while $`|x|\le b`$. So the time with $`|x|\le b`$ is at most $`0.73b^2/|Y|`$. There $`|k(x)|\le\frac c{|x|}+\sum_{i=2}^{n-1}ic\,b^{i-2}+nb^{n-2}\le\frac c{|x|}+1.1\,nb^{n-2}`$. Hence $`\int|k|d\tau`$ over this time is at most $`\frac{cb}{0.69|Y|}+\frac{0.81\,nb^n}{|Y|}\le0.01`$, as $`|Y|\ge4(4b)^n`$. This also shows convergence at $`\tau=0`$. For the other $`\tau\le\tau_1`$ the real part is positive. By (c) $`\mathrm{Re}\,I_{top}\ge0.24n\cdot M^{1/2}\cdot0.7|Y|-0.01\ge2|Y|`$.

*(f)* For small $`\tau\gt 0`$, $`x=\mathcal X(v,Y,a)`$ is holomorphic in $`(y,Y,a)`$ near the path point. Along the rest of the path $`x\ne0`$, so the solution of $`dw/dy=F(\sqrt{2w})-y`$ extends holomorphically to a neighbourhood of (path piece) × (parameters). For $`Y'`$ near $`Y`$ the segment from $`Y'`$ to $`M`$ lies, after its start piece, in this neighbourhood, and the start pieces are given by the same $`\mathcal X`$. So $`x_M`$ is holomorphic in $`(Y,a)`$. The same holds for $`I_{top}`$, whose start piece is $`\int_0^x\frac{F'(\xi)d\xi}{\eta(\xi)-F(\xi)}`$. Let $`z=\partial w/\partial Y`$ at fixed $`y`$. It satisfies $`dz/dy=k(x)z`$. As $`x^2=v^2+O(v^3)`$ with $`v^2=2Y(Y-y)`$ and $`\partial v/\partial Y=(2Y-y)/v`$, we get $`w=Y(Y-y)+O(v^3)`$ and $`z\to Y`$ as $`y\to Y`$. So $`z(M)=Ye^{-I_{top}}`$, and $`z(M)=x_M\,\partial x_M/\partial Y`$. Finally $`|Y|e^{-2|Y|}/|x_M|\le e^{-|Y|}`$.

Holomorphy is used only in the interior of $`D`$ and of the coefficient polydisc. For real data $`dt=-dy/x=\nu d\tau/x`$, which gives the last statement. $`\square`$

Put $`s=Y^{1/n}`$ (principal root) and
$`\mathcal A(Y,a)=\int_M^Yk(x_s(y))\,dy`$, $`\mathcal R=I_{top}-\mathcal A`$.

**Lemma 5.** For $`Y\in D`$ and $`|a_i|\le c`$: $`|\mathcal R|\le6n(1+\log|s|)`$.

*Proof.* On the path, $`\mathcal R=\int_0^L\nu(k(x)-k(x_s))d\tau`$ with $`x_s=x_s(y(\tau))`$. Put $`r=|x|`$, $`r_s=|x_s|\ge0.996|y|^{1/n}\ge3.98b`$, $`r_m=\max(r,r_s)`$ and $`S_i=\sum_{p=0}^{i-1}r^pr_s^{i-1-p}`$. Then $`|x^i-x_s^i|\le|x-x_s|S_i`$ and $`S_{i}\ge r_mS_{i-1}`$. Both $`|\arg x|`$ and $`|\arg x_s|`$ are at most $`\frac1{4n}`$, by Lemma 4(a) and by $`|\arg x_s|\le\frac{\theta_Y}n+\frac{1.01}{16n^2}`$. So every term of $`\sum_px^px_s^{n-1-p}`$ has argument at most $`\frac14`$ in size, and $`|x^n-x_s^n|\ge0.96|x-x_s|S_n`$. The lower terms of $`F`$ contribute at most $`|x-x_s|\,c\sum_{i\lt n}S_i\le|x-x_s|S_n\cdot1.01c/r_m\le0.01|x-x_s|S_n`$. As $`q=F(x_s)-F(x)`$,

(7) $`|q|\ge0.9\,|x-x_s|\,S_n`$.

Next $`k(x)-k(x_s)=\sum_{i=3}^{n}ia_i(x^{i-2}-x_s^{i-2})+a_1\big(\frac1x-\frac1{x_s}\big)`$. The sum is at most $`n|x-x_s|S_{n-2}(1+1.01c/r_m)\le1.01n|x-x_s|S_n/r_s^2\le1.2n|q|/r_s^2`$. If $`r\ge1`$, the last term is at most $`c|x-x_s|/r_s\le\frac{c|q|}{0.9S_nr_s}\le0.01|q|/r_s^2`$, because $`S_n\ge r_s^{n-1}\ge r_s^3`$. The sum of both parts is at most $`1.21n|q|/r_s^2`$. So with $`r_s^{-2}\le1.01|y|^{-2/n}`$ and $`1.21\cdot1.01\le1.32`$:
$`|k(x)-k(x_s)|\le1.32\,n|q||y|^{-2/n}+c\big(\tfrac1r+1\big)1_{r\lt 1}`$.
The time with $`r\lt 1`$ lies in $`[0,\tau_1]`$ and $`r\,dr\ge0.69|Y|d\tau`$ there. So the last part contributes at most $`\frac{c}{0.69|Y|}\int_0^1(1+r)dr\le1`$.

It remains to bound $`\int_0^L|q||y|^{-2/n}d\tau`$. On $`[0,\tau_1]`$ we have $`|q|\le1.26|Y|`$ and $`|y|\ge0.99|Y|`$, so this piece is at most $`1.26|Y|\cdot1.01|Y|^{-2/n}\cdot0.73|Y|^{2/n-1}\le0.94`$. Let $`J_1`$ be the integral over $`[\tau_1,L]`$. By Lemma 4(c) and (6), $`|q||y|^{-2/n}\le\frac{1}{0.24n}|y|^{-1}(1-\frac{d|q|}{d\tau})`$. Integrate by parts, with $`\int|y|^{-1}d\tau\le1.003\log\frac{|Y|}M`$, $`|q(\tau_1)|/|y(\tau_1)|\le1.26`$ and $`\frac d{d\tau}|y|^{-1}\le|y|^{-2}\le M^{-3/2}|y|^{-2/n}`$:
$`J_1\le\frac{4.17}n\big(1.003\log\tfrac{|Y|}M+1.26+M^{-3/2}J_1\big)`$, so $`J_1\le\frac{4.2}n(1.01\log|Y|+1.26)`$.
Altogether $`|\mathcal R|\le1+1.32n\cdot0.94+1.32\cdot4.2(1.01\,n\log|s|+1.26)\le6n(1+\log|s|)`$, as $`n\ge4`$. $`\square`$

**Lemma 6.** For $`Y`$ in the interior of $`D`$, $`|a_i|\lt c`$, $`1\le j\le n-1`$ and $`\kappa_j=\frac{n(j+2-n)}{n+j-2}`$:
$`\frac{\partial\mathcal A}{\partial a_j}=s^{n+j-2}(\kappa_j+\rho)`$ with $`|\rho|\le\frac{0.82b}{|s|}+|\kappa_j|\big(\frac{4b}{|s|}\big)^{n+j-2}`$.
If $`j`$ is odd, $`\frac12\le|\kappa_j|\le n`$.

*Proof.* From $`F(x_s)=y`$, $`\partial x_s/\partial a_j=-x_s^j/F'(x_s)`$. As $`k'=F''/x-F'/x^2`$,
$`\frac{\partial}{\partial a_j}k(x_s)=jx_s^{j-2}+k'(x_s)\frac{\partial x_s}{\partial a_j}=x_s^{j-2}\Big(j+1-\frac{x_sF''(x_s)}{F'(x_s)}\Big)`$.
Write $`F'=x^{n-1}(n+\epsilon_1)`$ and $`xF''=x^{n-1}(n(n-1)+\epsilon_2)`$ with $`|\epsilon_1|\le1.01cn/|x|`$ and $`|\epsilon_2|\le1.01cn^2/|x|`$. Then $`|\frac{xF''}{F'}-(n-1)|\le\frac{|\epsilon_2|+(n-1)|\epsilon_1|}{n-|\epsilon_1|}\le\frac{2.05cn}{|x|}=\frac{0.205b}{n|x|}`$. By Lemma 3, $`x_s^{j-2}=y^{(j-2)/n}(1+\epsilon_3)`$ with $`|\epsilon_3|\le1.1n\cdot\frac{b}{4n^2|y|^{1/n}}`$. As $`|j+2-n|\le n-1`$, the derivative equals $`y^{(j-2)/n}(j+2-n+E)`$ with $`|E|\le(0.275+\frac{0.23}n)\frac b{|y|^{1/n}}\le\frac{0.4b}{|y|^{1/n}}`$. Integrate along the segment. The main term gives $`\kappa_j(s^{n+j-2}-(4b)^{n+j-2})`$. On the segment $`|dy|\le1.003\,d|y|`$, so the error is at most $`0.41b\int_0^{|Y|}u^{(j-3)/n}du=\frac{0.41\,bn}{n+j-3}|s|^{n+j-3}\le0.82b|s|^{n+j-3}`$.

If $`j`$ is odd, $`j+2-n`$ is odd, so it is not zero, and $`\frac n{n+j-2}\ge\frac n{2n-3}\gt \frac12`$. The upper bound holds since $`|j+2-n|\le n-3`$ for $`j=1`$, $`|j+2-n|\le n-2`$ otherwise, and $`n+j-2\ge n-1`$. $`\square`$

**Corollary.** Let $`a`$ be real with $`|a_i|\le C`$. By Cauchy's estimate in a disc of radius 1 in the variable $`a_j`$, Lemma 5 gives $`|\partial\mathcal R/\partial a_j|\le6n(1+\log|s|)`$. So for odd $`j`$

(8) $`\frac{\partial I_{top}}{\partial a_j}=s^{n+j-2}(\kappa_j+\rho)`$, $`|\rho|\le\big(0.82b+4nb+6n\big)\frac1{|s|}\le\frac{5nb}{|s|}`$,

where $`|s|\ge4b`$ and $`(1+\log|s|)|s|^{-(n+j-2)}\le|s|^{-1}`$ were used.

## 4. Two cases at small scale

**Lemma 7 (Case A, $`a_1\ge1`$).** Let $`E`$ be the set of $`Y\gt 0`$ for which the right arc of $`F`$ exits with $`h_F(Y)\ge r_1`$. If $`E`$ is empty, there are no closed orbits. Otherwise $`E=[Y_*,\infty)`$ with $`Y_*\ge1.6r_1`$, $`h_F(Y_*)=r_1`$, and all closed orbits have $`Y\gt Y_*`$. For $`Y\in E`$ the right arcs of $`F`$ and of $`F^-`$ from $`(0,Y)`$ stay outside $`B_{r_1}`$, the arc of $`F^-`$ exits, and $`\Delta(Y_*)\le-0.6r_1`$.

*Proof.* For $`|x|\le2r_1=\frac1{4c}`$ we have $`\sum_{i\ge2}|a_i||x|^{i-1}\le\frac{1/4}{1-1/4}=\frac13`$. Hence $`xF(x)\ge(a_1-\frac13)x^2\ge\frac{a_1}2x^2`$ there. Since $`\frac12\frac{d}{dt}r^2=-xF(x)`$, the radius does not increase along orbits of $`F`$ in $`B_{2r_1}`$, and by the same computation with $`F^-`$ it does not decrease along orbits of $`F^-`$ in $`B_{2r_1}`$.

If a closed orbit met the closed disc of radius $`r_1`$, it would stay in it, with $`r`$ non-increasing and periodic, so constant. Then $`xF(x)=0`$ along it, so $`x=0`$ along it, which is impossible. So a closed orbit has $`h\gt r_1`$, hence $`Y\in E`$.

If $`Y\in E`$, the arc of $`F`$ never enters $`B_{r_1}`$, as it could not reach a radius $`\ge r_1`$ again. Let $`Y\in E`$ and $`Y'\gt Y`$. The arc from $`(0,Y)`$ and the segment from $`(0,-h)`$ to $`(0,Y)`$ bound a region that contains $`B_{r_1}\cap\{x\gt 0\}`$. The arc from $`(0,Y')`$ starts outside this region and cannot enter it, so it does not tend to the origin. By Lemma 1 it exits below $`-h`$. So $`E`$ is an up-set, and $`h_F`$ is increasing on it. Let $`Y_*=\inf E`$. If $`Y\lt r_1`$, the arc stays in $`B_{r_1}`$, so $`Y_*\ge r_1`$. Let $`Y\downarrow Y_*`$ in $`E`$. By Lemma 1(b),(c) the time lengths are bounded, so the arcs converge to an orbit from $`(0,Y_*)`$ that stays outside $`B_{r_1}`$ and exits, with $`h_F(Y_*)=\lim h_F(Y)\ge r_1`$. The exit is transversal. If $`h_F(Y_*)\gt r_1`$, slightly smaller $`Y`$ would be in $`E`$. So $`h_F(Y_*)=r_1`$.

If $`Y_*\lt 2r_1`$, the whole arc lies in $`B_{2r_1}`$ and $`Y_*^2-r_1^2=2\int xF(x)dt\ge a_1\int x^2dt`$. Here $`\int x^2dt=\int x\,(-dy)`$ is the area between the arc and the axis. It contains the half disc of radius $`r_1`$, so it is at least $`\pi r_1^2/2`$. Hence $`Y_*\ge r_1\sqrt{1+\pi/2}\gt 1.6r_1`$. Otherwise $`Y_*\ge2r_1`$.

An arc of $`F^-`$ from $`(0,Y)`$ with $`Y\ge Y_*`$ has $`r\ge\min(Y,2r_1)`$ throughout, since $`r`$ does not decrease in $`B_{2r_1}`$. So it does not tend to the origin, it exits, and $`h_{F^-}(Y_*)\ge1.6r_1`$. $`\square`$

**Lemma 8 (Case B, $`|a_1|\le1`$).** For every $`Y\gt 0`$ the right arc of $`F`$ exits and stays outside $`B_\sigma`$ with $`\sigma=e^{-4\pi}\min(Y,r_1)`$.

*Proof.* For $`|x|\le2r_1`$, $`|F(x)|\le\frac43|x|`$. In polar coordinates $`\dot r=-\cos\varphi\,F(r\cos\varphi)`$ and $`\dot\varphi=-1+\frac{\sin\varphi F(r\cos\varphi)}r`$. In $`B_{2r_1}`$ this gives $`|\dot r|\le\frac43r`$ and $`\dot\varphi\le-1+\frac43\cdot\frac12=-\frac13`$. An arc in $`x\gt 0`$ turns by at most $`\pi`$ while it stays in $`B_{2r_1}`$, which takes time at most $`3\pi`$. So it cannot tend to the origin. If $`r(t)\lt r_1`$ at some time, go back to the last time before $`t`$ with $`r=r_1`$, or to the start if there is none. From that time on $`\log r`$ changes by at most $`\frac43\cdot3\pi=4\pi`$. $`\square`$

## 5. The part of a large arc below the level M

Put
$`\sigma_b=e^{-4\pi}r_1`$, $`\eta_b=\frac{\sigma_b}{8c}`$, $`\Lambda_b=2cn^2(5b+1)^n`$, $`T_b=1+\frac{16cM}{\sigma_b}`$, $`\delta_b=\frac{\eta_b}2e^{-\Lambda_bT_b}`$, $`\varrho=\frac{\delta_b}{20bn}`$,
$`K_1=10nb+\frac{2\Lambda_b(T_b+1)}{\varrho}`$, $`s_a=2K_1(32n^3)^l`$, $`Y_a=s_a^n`$, $`Y_0=(2s_a)^n`$, and $`D_a=\{|\arg Y|\lt \theta_Y,\ |Y|\gt Y_a\}`$.
As $`s_a\ge10nb`$, $`D_a\subset D`$.

Let $`I_{bot}`$ be $`\int F'(x)dt`$ over the part of a right arc below $`y=M`$, so that $`I_F=I_{top}+I_{bot}`$ for real $`Y\in D_a`$ whose arc exits.

**Lemma 9.** (A) Let $`a_1\ge1`$ and suppose $`E`$ of Lemma 7 is not empty. Then $`I_{bot}`$, for $`F`$ and for $`F^-`$, extends from the real $`Y\in E`$, $`Y\gt Y_a`$, to a holomorphic function on $`D_a`$ with $`|I_{bot}|\le\Lambda_b(T_b+1)`$.
(B) Let $`a^\circ`$ be real, $`|a_i^\circ|\le C`$, $`|a_1^\circ|\le1`$. Then $`I_{bot}`$ extends to a holomorphic function of $`(Y,a)`$ for $`Y\in D_a`$, $`|a_i-a_i^\circ|\lt \varrho`$, bounded by $`\Lambda_b(T_b+1)`$.

*Proof.* Take a real reference arc from some $`(0,Y_r)`$ with $`Y_r\gt Y_a`$, in case (A) with $`Y_r\in E`$. At height $`M`$ it is at $`x_r=x_M(Y_r,a)`$, and by Lemma 4(d) $`x_r\in[3.9b,4.1b]`$. By Lemma 1(b) the rest of it has $`x\le4.1b\le5b`$ and $`h\le b^n+4.1b\le M`$. By Lemma 7 or 8 it stays outside $`B_{\sigma_b}`$. By Lemma 1(c) its time length is at most $`1+8c\cdot2M/\sigma_b=T_b`$. So Lemma 2 applies with $`A=c`$, $`X=5b`$, $`\sigma=\sigma_b`$, and gives a holomorphic extension to starts $`(x',M)`$ with $`|x'-x_r|\lt \delta_b`$ and coefficients within $`\delta_b`$. (Lemma 2 with the true time length has a larger $`\delta`$ and a smaller bound for $`J'`$.)

It remains to see that $`|x_M(Y,a)-x_r|\lt \delta_b`$. For fixed $`a`$, join $`Y`$ and $`Y_r`$ in $`D_a`$ by two radial pieces and an arc of modulus close to $`Y_a`$. By Lemma 4(f) $`|x_M(Y)-x_M(Y_r)|\le2\int_{Y_a}^\infty e^{-u}du+2Y_ae^{-Y_a}\le e^{-Y_a/2}\le\frac{\delta_b}2`$. The last step holds as $`Y_a\ge K_1\ge40/\delta_b\ge2\log(2/\delta_b)`$. In case (B), $`x_M`$ is holomorphic in $`|a_i|\lt c`$ and bounded by $`5b`$. So at points within $`\varrho\le\frac12`$ of $`a^\circ`$ each $`|\partial x_M/\partial a_i|\le10b`$, and the change of $`a`$ moves $`x_M`$ by less than $`10bn\varrho=\delta_b/2`$. Composition of holomorphic maps gives the claim. In (A) for $`F^-`$ all arcs from $`Y\in E`$ stay outside $`B_{r_1}`$ by Lemma 7, so the same argument applies. $`\square`$

## 6. Large cycles

**Lemma 10 (division and derivation).** Let $`m\ge1`$, let $`e_1\lt \dots\lt e_m`$ be integers with gaps at least 2, $`0\lt \theta\le\frac12`$, $`s_a\ge1`$, $`S=\{|\arg s|\lt \theta,|s|\gt s_a\}`$. Let $`\rho_j`$ be holomorphic on $`S`$, real on the real axis, $`|\rho_j|\le\mu`$ with $`\mu\le\frac12(4m/\theta)^{-(m-1)}`$, and $`c_j\ne0`$ real. Then $`f(s)=\sum_{j=1}^mc_js^{e_j}(1+\rho_j(s))`$ has at most $`m-1`$ real zeros in $`s\gt s_ae^\theta`$, counted with multiplicity.

*Proof.* Put $`u=\log s`$ and $`S_p=\{|\mathrm{Im}\,u|\lt \theta(1-\frac pm),\ \mathrm{Re}\,u\gt \log s_a+\frac{\theta p}m\}`$, $`\mu_p=\mu(4m/\theta)^p`$, so $`\mu_p\le\frac12`$ for $`p\le m-1`$. Suppose that $`f_p=\sum_{j\gt p}c_j^{(p)}e^{g_ju}(1+\rho_j^{(p)})`$ on $`S_p`$ with nonzero real $`c_j^{(p)}`$, real exponents $`g_j`$ with the same gaps, and $`|\rho^{(p)}_j|\le\mu_p`$. For $`p=0`$ this is $`f`$. If $`p\lt m-1`$, divide by $`e^{g_{p+1}u}(1+\rho^{(p)}_{p+1})`$ and differentiate. The quotient is $`c^{(p)}_{p+1}+\sum_{j\gt p+1}c_j^{(p)}e^{(g_j-g_{p+1})u}(1+\sigma_j)`$ with $`\sigma_j=\frac{\rho_j^{(p)}-\rho^{(p)}_{p+1}}{1+\rho^{(p)}_{p+1}}`$, $`|\sigma_j|\le4\mu_p`$. On $`S_{p+1}`$ Cauchy's estimate with radius $`\theta/m`$ gives $`|\sigma_j'|\le4\mu_pm/\theta`$. So the derivative $`f_{p+1}`$ has the same form with $`\rho_j^{(p+1)}=\sigma_j+\frac{\sigma_j'}{g_j-g_{p+1}}`$, and $`|\rho_j^{(p+1)}|\le4\mu_p(1+\frac m{2\theta})\le4\mu_p\frac m\theta=\mu_{p+1}`$, since $`\frac m{2\theta}\ge1`$. By Rolle's theorem on the half-line $`u\gt \log s_a+\theta`$, $`f_p`$ has at most one zero more than $`f_{p+1}`$. The function $`f_{m-1}`$ has one term and no zero. $`\square`$

**Proposition 11.** Suppose some $`a_j`$ with $`j`$ odd is not zero. Then $`\Delta`$ has at most $`l`$ zeros in $`Y\gt Y_0`$ (Case B), or in $`Y\gt \max(Y_0,Y_*)`$ (Case A).

*Proof.* The range is an interval on which both arcs exit. By (3), $`\frac d{dV}(H_F-H_{F^-})=e^{-I_F}-e^{-I_{F^-}}`$. Zeros of $`\Delta`$ are zeros of $`H_F-H_{F^-}`$. By Rolle's theorem there are at most one more than zeros of $`\Psi=I_F-I_{F^-}`$.

Write $`F=\mathcal E+\mathcal O`$ with the even part $`\mathcal E`$ and the odd part $`\mathcal O=\sum_{j\,odd}a_jx^j`$. Then $`F^-=\mathcal E-\mathcal O`$. The polynomials $`\mathcal E+\vartheta\mathcal O`$, $`-1\le\vartheta\le1`$, have coefficients bounded by $`C`$. By the chain rule, for $`Y\in D_a`$,

(9) $`I_{top}(Y,\mathcal E+\mathcal O)-I_{top}(Y,\mathcal E-\mathcal O)=\sum_{j\,odd}a_j\int_{-1}^1\frac{\partial I_{top}}{\partial a_j}(Y,\mathcal E+\vartheta\mathcal O)d\vartheta`$.

By (8) this is $`\sum_ja_js^{n+j-2}(2\kappa_j+\rho_j^{top}(s))`$ with $`|\rho_j^{top}|\le10nb/|s|`$.

*Case B.* Every $`\mathcal E+\vartheta\mathcal O`$ satisfies the hypothesis of Lemma 9(B). The extensions agree on overlaps, since they agree at real points. So (9) holds for $`I_{bot}`$ too, and Cauchy's estimate gives $`|\partial I_{bot}/\partial a_j|\le\Lambda_b(T_b+1)/\varrho`$. So $`\Psi=\sum_ja_js^{n+j-2}(2\kappa_j+\rho_j)`$ with $`|\rho_j|\le\frac{10nb}{|s|}+\frac{2\Lambda_b(T_b+1)}{\varrho|s|^{n-1}}\le\frac{K_1}{|s|}`$.

*Case A.* By Lemma 9(A) $`G=I_{bot}[F]-I_{bot}[F^-]`$ is holomorphic on $`D_a`$ with $`|G|\le2\Lambda_b(T_b+1)`$. Since $`a_1\ge1`$, we can write $`G=a_1s^{n-1}\cdot\frac{G}{a_1s^{n-1}}`$ and add the quotient to $`\rho_1`$. Again $`|\rho_j|\le K_1/|s|`$.

In both cases $`|2\kappa_j|\ge1`$. So $`\Psi=\sum_{j\,odd,\,a_j\ne0}2\kappa_ja_js^{n+j-2}(1+\tilde\rho_j(s))`$ with $`|\tilde\rho_j|\le K_1/s_a=\frac12(32n^3)^{-l}`$ on $`D_a`$. The $`\tilde\rho_j`$ are real for real $`s`$, because all integrands are. In the variable $`s`$ the domain $`D_a`$ is $`|\arg s|\lt \theta:=\frac1{16n^2}`$, $`|s|\gt s_a`$. There are $`m\le l`$ terms, with exponents of gap at least 2, and $`4m/\theta\le32n^3`$. By Lemma 10 $`\Psi`$ has at most $`l-1`$ zeros for $`s\gt s_ae^\theta`$, in particular for $`s\gt 2s_a`$, that is $`Y\gt Y_0`$. $`\square`$

## 7. Lower bound near the origin in Case B

Let $`|a_1|\le1`$, $`\varepsilon=\max_{j\,odd}|a_j|\gt 0`$. Put $`\delta_g=e^{-8n^25^n}`$, $`r_g=\delta_g/c`$.

**Scaling.** With $`x=Y\xi`$, $`y=Y\zeta`$, system (1) becomes $`\dot\xi=\zeta-\sum_ib_i\xi^i`$, $`\dot\zeta=-\xi`$, with $`b_i=a_iY^{i-1}`$. Let $`g(b_1,\dots,b_n)`$ be the exit height of the right arc from $`(0,1)`$ for the polynomial $`\sum b_i\xi^i`$. Then

(10) $`h_F(Y)=Y\,g(a_1,a_2Y,\dots,a_nY^{n-1})`$.

**Lemma 12.** (a) For real $`b_1^\circ\in[-1,1]`$, $`g`$ is holomorphic and $`|g|\le7`$ for $`|b_1-b_1^\circ|\lt \delta_g`$, $`|b_i|\lt \delta_g`$ $`(i\ge2)`$.
(b) $`-\frac{\partial g}{\partial b_j}(b_1,0,\dots,0)\ge\frac\pi{n+1}e^{-1.814(n-1)}`$ for $`b_1\in[-1,1]`$, $`1\le j\le n-1`$.
(c) Put $`r_0=\frac{\delta_g^2}{114\,cn\,3^ne^{3n}}`$. Then $`\sup_{0\lt Y\le r_0}|\Delta(Y)|\ge m\varepsilon`$ with $`m=\frac12 3^{-n}e^{-3n}r_0^n`$.

*Proof.* (a) For $`b=(b_1^\circ,0,\dots,0)`$ the arc is $`\xi=e^{-b_1^\circ t/2}\frac{\sin\omega t}\omega`$, $`\omega=\sqrt{1-(b_1^\circ)^2/4}\ge\frac{\sqrt3}2`$, $`0\le t\le T=\frac\pi\omega\le3.628`$, with $`g=e^{-b_1^\circ T/2}\in[0.163,6.14]`$. The largest $`\xi`$ is $`e^{|b_1^\circ|t/2}`$ at the time $`\omega t=\arccos(-|b_1^\circ|/2)`$ for $`b_1^\circ\le0`$, and smaller for $`b_1^\circ\gt 0`$. So $`\xi\le e^{1.21}\le4`$. We use Lemma 2 with $`\sigma=0.16`$, $`A=1`$, so we need $`|\zeta|\ge0.08`$ where $`\xi\le0.04`$. We have $`\zeta=\dot\xi+b_1^\circ\xi=e^{-b_1^\circ t/2}(\cos\omega t+\frac{b_1^\circ}{2\omega}\sin\omega t)`$. If $`\xi\le0.04`$, then $`e^{-b_1^\circ t/2}\sin\omega t\le0.04`$, so $`\sin\omega t\le0.04/0.163\le0.25`$ and $`|\cos\omega t|\ge0.96`$. Hence $`|\zeta|\ge0.163\cdot0.96-0.58\cdot0.04\ge0.13`$. Lemma 2 with $`X=4`$ has $`\Lambda=2n^25^n`$, $`\eta=0.02`$, and $`\delta=0.01e^{-\Lambda T}\ge\delta_g`$, because $`\log100\le0.74\,n^25^n`$. So $`|g|\le6.14+0.04\le7`$.

(b) By (3) with $`\delta F=\xi^j`$, $`-g\,\partial g/\partial b_j=\int_0^Te^{-b_1(T-t)}\xi^{j+1}dt`$. Divide by $`g=e^{-b_1T/2}`$. The integrand becomes $`\exp(-b_1(\frac T2+\frac{t(j-1)}2))(\frac{\sin\omega t}\omega)^{j+1}`$, and the exponent is at most $`\frac{jT}2\le1.814(n-1)`$ in size. As $`\omega\le1`$, $`\int_0^T(\frac{\sin\omega t}\omega)^{j+1}dt\ge\int_0^\pi\sin^nu\,du\ge2\int_0^{\pi/2}(\frac{2u}\pi)^ndu=\frac\pi{n+1}`$.

(c) By the chain rule as in (9), and (10), for $`0\lt Y\le r_g/2`$
$`\Delta(Y)=\sum_{j\,odd}a_jY^jG_j(Y)`$, $`G_j(Y)=\int_{-1}^1\frac{\partial g}{\partial b_j}(b(\vartheta,Y))d\vartheta`$,
where $`b_i(\vartheta,Y)=\vartheta a_iY^{i-1}`$ for odd $`i`$ and $`a_iY^{i-1}`$ for even $`i`$. At $`Y=0`$ this is $`(\vartheta a_1,0,\dots,0)`$, and $`|b_i|\le cY\le\delta_g/2`$ for $`i\ge2`$. By (b) $`|G_j(0)|\ge\frac{2\pi}{n+1}e^{-1.814(n-1)}\ge e^{-3n}`$. By (a) and Cauchy's estimates the second derivatives of $`g`$ are at most $`56/\delta_g^2`$ at the points used. So
$`|G_j(Y)-G_j(0)|\le2\cdot\frac{56}{\delta_g^2}\sum_{i\ge2}cY^{i-1}\le K_gY`$, $`K_g=\frac{114c}{\delta_g^2}`$.
Put $`c_j=a_jr_0^jG_j(0)`$ and $`p(u)=\sum_{j\,odd}c_ju^j`$. For a polynomial $`p`$ of degree $`d`$ with $`|p|\le1`$ on $`[-1,1]`$, the Bernstein-Walsh inequality gives $`|p(z)|\le|z+\sqrt{z^2-1}|^d\le(1+\sqrt2)^d`$ on $`|z|\le1`$ (root with modulus at least 1), so by Cauchy all coefficients are at most $`(1+\sqrt2)^d\le3^n`$. As $`p`$ is odd, $`\max_j|c_j|\le3^n\sup_{[0,1]}|p|`$. For $`Y=r_0u`$, $`u\in[0,1]`$, $`|\Delta(Y)-p(u)|\le\sum_j|a_j|r_0^jK_gr_0\le lK_gr_0e^{3n}\max_j|c_j|=\frac12 3^{-n}\max_j|c_j|`$. So $`\sup|\Delta|\ge\frac12 3^{-n}\max_j|c_j|\ge\frac12 3^{-n}e^{-3n}r_0^{n}\varepsilon`$. Note that $`r_0\le r_g/2`$. $`\square`$

## 8. All remaining cycles

**No odd part.** If all $`a_j`$ with $`j`$ odd vanish, then $`F=F^-`$ and $`\Delta=0`$ wherever it is defined. The domain of $`\Delta`$ is open, since exits are transversal, so no closed orbit is isolated. So we may assume $`\varepsilon=\max_{j\,odd}|a_j|\gt 0`$.

**Lemma 13 (growth and zeros, a form of the theorem of Ilyashenko and Yakovenko).** Let $`\Sigma`$ be a real segment of length $`d`$, $`U`$ its open $`\epsilon`$-neighbourhood in $`\mathbb C`$, $`f`$ holomorphic on $`U`$ with $`|f|\le K`$, and $`|f(z_0)|\ge m_0\gt 0`$ for some $`z_0\in\Sigma`$. Then $`f`$ has at most $`\frac12e^{2d/\epsilon}\log\frac K{m_0}`$ zeros on $`\Sigma`$, with multiplicity.

*Proof.* $`U`$ is convex, so there is a conformal map $`\phi`$ of $`U`$ onto the unit disc with $`\phi(z_0)=0`$. Jensen's formula for $`f\circ\phi^{-1}`$ gives $`\sum_i\log\frac1{|\phi(z_i)|}\le\log\frac K{m_0}`$ for the zeros $`z_i`$. Let $`d_i`$ be the distance from $`z_0`$ to $`z_i`$ in the metric of $`U`$ that corresponds to $`\frac{2|dz|}{1-|z|^2}`$. Then $`|\phi(z_i)|=\tanh\frac{d_i}2`$ and $`\log\coth\frac{d_i}2=2\,\mathrm{artanh}(e^{-d_i})\ge2e^{-d_i}`$. By the Schwarz lemma the density of this metric at a point is at most that of the inscribed disc of radius $`\epsilon`$ around it, $`\frac2\epsilon`$ for points of $`\Sigma`$. So $`d_i\le2d/\epsilon`$. $`\square`$

Put
$`\sigma'=\frac12r_ge^{-4\pi}`$, $`\eta'=\frac{\sigma'}{8c}`$, $`X_0=4s_a=2Y_0^{1/n}`$, $`\Lambda_0=2cn^2(X_0+1)^n`$, $`T_0=1+\frac{16cY_0}{\sigma'}`$, $`\epsilon_0=\frac{\eta'}2e^{-\Lambda_0T_0}`$.

**Proposition 14.** (B) In Case B, $`\Delta`$ has at most $`N_0:=\frac12e^{2Y_0/\epsilon_0}\log\frac{2nY_0}{\epsilon_0m}`$ zeros in $`(0,Y_0]`$. (A) In Case A, if $`Y_*\lt Y_0`$, $`\Delta`$ has at most $`N_0`$ zeros in $`[Y_*,Y_0]`$.

*Proof.* Let $`Y\le Y_0`$ be real, with $`Y\ge\frac{r_g}2`$ in Case B and $`Y\ge Y_*`$ in Case A, and consider a right arc of $`F`$ or $`F^-`$ from $`(0,Y)`$. By Lemma 1(b), $`x\le X_0`$ and $`h\le b^n+X_0`$. By Lemmas 7 and 8 the arc stays outside $`B_{\sigma'}`$, as $`\sigma'\le e^{-4\pi}r_1`$. Since $`Y+h\le2Y_0`$, its time length is at most $`T_0`$. Lemma 2 with $`A=c`$, $`X=X_0`$, $`\sigma=\sigma'`$ extends $`h`$ to complex $`Y`$ and $`a`$ within $`\epsilon_0`$, with $`|h|\le b^n+X_0+1\le\frac12Y_0`$.

(A) $`\Delta`$ is holomorphic in the $`\epsilon_0`$-neighbourhood of $`[Y_*,Y_0]`$, $`|\Delta|\le Y_0`$ there, and $`|\Delta(Y_*)|\ge0.6r_1`$. Lemma 13 gives at most $`\frac12e^{2Y_0/\epsilon_0}\log(14cY_0)`$ zeros, which is at most $`N_0`$, because $`\frac{2nY_0}{\epsilon_0m}\ge14cY_0`$.

(B) For $`|Y|\lt r_g`$, (10) and Lemma 12(a) give a holomorphic extension of $`h`$, also for $`a_1`$ within $`\delta_g`$ of its real value and the other $`|a_i|\lt c`$, and $`|h|\le7r_g\le Y_0`$. It agrees with the extension above on overlaps, by agreement at real points. As $`\epsilon_0\le r_g/2`$, $`h`$ is holomorphic and bounded by $`Y_0`$ for $`Y`$ in the $`\epsilon_0`$-neighbourhood $`U`$ of $`[0,Y_0]`$ and $`a`$ within $`\epsilon_0`$ of any real $`a^\circ`$ with $`|a^\circ_i|\le C`$, $`|a_1^\circ|\le1`$. By the chain rule as in (9) and Cauchy's estimate in $`a_j`$, $`|\Delta|\le\sum_{j\,odd}|a_j|\cdot2\cdot\frac{Y_0}{\epsilon_0}\le\frac{2nY_0}{\epsilon_0}\varepsilon`$ on $`U`$. By Lemma 12(c) $`|\Delta|\ge m\varepsilon`$ at some point of $`[0,Y_0]`$. Lemma 13 gives the bound, and $`\varepsilon`$ cancels. $`\square`$

## 9. End of the proof

**Count.** In Case B all closed orbits have $`0\lt Y\le Y_0`$ or $`Y\gt Y_0`$. In Case A they have $`Y_*\lt Y\le Y_0`$ or $`Y\gt \max(Y_0,Y_*)`$. By Propositions 11 and 14 the number $`N`$ of limit cycles satisfies $`N\le l+N_0`$.

**Simplification.** Put $`W=\Lambda_bT_b`$. All inequalities below hold for all $`n\ge4`$, $`c\ge1`$.

(i) $`W\ge(5b)^n(4b)^n=(20b^2)^n`$, as $`\Lambda_b\ge(5b)^n`$ and $`T_b\ge(4b)^n`$. Since $`10n^2\le10n^2c=b`$, all of the following are at most $`W`$: $`16n^25^n\le1.6b\cdot5^n`$ (so $`8n^25^n\le\frac12W`$), $`nb\le b^2`$, $`n\log(114cn)\le114cn^2=11.4b`$, and $`n^2(\log3+3)\le0.42b`$. Each right-hand side is below $`(20b^2)^n`$ because $`b\ge160`$.

(ii) $`W\le\frac{Q}{8n}`$. Indeed $`2cn^2=\frac b5`$, and $`T_b=1+128c^2e^{4\pi}M`$ with $`c\le\frac b{160}`$ and $`e^{4\pi}\le286752`$, so $`T_b\le1435\,b^2(4b)^n`$. Also $`5b+1\le5.01b`$. So $`W\le287\,b^3(20.04\,b^2)^n`$. As $`Q=(10b)^{3n}`$, $`\frac{Q}{8nW}\ge\frac{49.9^n\,b^{n-3}}{2296\,n}`$. At $`n=4`$, $`b=160`$ this is larger than $`10^5`$. It increases in $`b`$. When $`n`$ grows by 2 it is multiplied by at least $`49.9^2b^2\frac n{n+2}\gt 1`$. So it is larger than 1 for all $`n\ge4`$ and $`b\ge160`$.

(iii) $`W\le\log Y_0^{1/n}=\log(2s_a)\le3W`$. Indeed $`\frac2{\eta_b}=\frac{16c}{\sigma_b}\le T_b\le W`$, so $`\frac1\varrho=20bn\cdot\frac2{\eta_b}e^W\le20bnWe^W`$. As $`2\Lambda_b(T_b+1)\le4W`$, $`K_1\le10nb+80bnW^2e^W\le90W^3e^W\le e^{2W}`$. Moreover $`32n^3\le b^2`$ gives $`\log4+l\log(32n^3)\le W`$. The lower bound holds since $`K_1\ge1/\varrho\ge e^W`$.

So $`nW\le\log Y_0\le3nW`$.

(iv) Put $`Z=\Lambda_0T_0`$. Then $`Y_0\le Z`$ and $`\log Z\le7nW`$. The first holds as $`\Lambda_0\ge(4s_a)^n`$. For the second, $`\log\frac1{\sigma'}=\log(2ce^{4\pi})+8n^25^n\le W`$. Since $`4s_a+1\le5s_a`$, $`\Lambda_0\le2cn^2\,2.5^n\,Y_0`$, and $`T_0\le17cY_0/\sigma'`$. Therefore $`\log Z\le\log(34c^2n^22.5^n)+6nW+W\le6nW+2W\le7nW`$.

(v) $`X_1:=2Y_0/\epsilon_0`$ satisfies $`Z\le\log X_1\le2Z`$. Indeed $`\log\frac1{\epsilon_0}=Z+\log\frac{16c}{\sigma'}\le Z+2W`$, and $`\log2+3nW+2W\le5nW\le e^{nW}\le Z`$.

(vi) $`X_2:=\log\frac{2nY_0}{\epsilon_0m}\le3Z`$. Indeed $`X_2=\log X_1+\log n+\log2+n(\log3+3)+n\log\frac1{r_0}`$ and $`\log\frac1{r_0}=16n^25^n+\log(114cn)+n(\log3+3)`$. By (i) the terms after $`\log X_1`$ sum to at most $`5nW\le Z`$.

Hence $`N\le l+\frac12e^{X_1}X_2\le e^{X_1+X_2+l}\le e^{2X_1}`$, because $`X_2+l\le4Z\le e^Z\le X_1`$. So $`\log\log N\le\log X_1+1\le3Z`$, and $`\log\log\log N\le\log3+7nW\le8nW\le Q`$. This proves Theorem 1. (If $`N\le e^{e}`$ there is nothing to prove.)

**Theorem 2.** If all odd coefficients vanish there is no limit cycle. Otherwise by Proposition 11 at most $`l`$ limit cycles have $`Y\gt Y_0`$. A closed orbit with $`Y\le Y_0`$ satisfies $`|x|\le X_0`$ and $`-(b^n+X_0)\le y\le Y_0`$ by Lemma 1(b) for $`F`$ and $`F^-`$. So it lies in the disc of radius $`2Y_0`$, and $`\log(2Y_0)\le3nW+1\le Q`$. $`\square`$

## 10. What is used from the literature, and what is new

The reduction of large cycles to the derivative of the difference map, followed by division and derivation, is the method of Caubergh and Dumortier (2008), described in the survey of Caubergh (2012). There the radius comes from compactness. The survey states the count of large cycles as at most $`l+1`$, while Kolutsky quotes the 2008 theorem with $`l`$. This difference does not matter here, because Proposition 11 proves the count $`l`$ directly. The growth-and-zeros theorem is due to Ilyashenko and Yakovenko. Its use for Liénard systems is due to Ilyashenko and Panov (odd degree) and to Kolutsky (even degree, focus case). Lemma 13 is proved here so that no constant is imported.

New here are the explicit radius (Sections 3 to 6), the complex coefficient trick that gives error terms proportional to each $`a_j`$ by Cauchy's estimate, the threshold $`Y_*`$ that covers the node and large $`a_1`$, and the lower bound near the centre that is uniform as all odd coefficients tend to zero (Section 7).
