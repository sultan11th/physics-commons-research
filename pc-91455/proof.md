# The long-wave limit gives the worst peak-trough spacing error: full proof

## 0. Statement

Model (as in the question). $`K(\phi)=\max(\cos\phi,0)`$, $`s=\sin\theta`$, $`T(\cdot,s)`$ is the nonnegative $`2\pi`$-periodic solution of
$`eT'=sK-T^4`$. $`B_b(T)=b/(e^{b/T}-1)`$ for $`b\gt 0`$, $`B_0(T)=T`$, $`B_b(0)=0`$, and

```math
F_b(A)=\int_0^{\pi/2}s^2\int_{-\pi/2}^{\pi/2}\cos v\,B_b(T(A+v,s))\,dv\,d\theta .
```

$`\Delta(e,b)`$ is the largest value of $`\pi-d`$ over all pairs (global maximum point, global minimum point) of $`F_b`$, with $`d`$ the shorter circular distance.

**Theorem.** $`\sup_{e\gt 0,\,b\ge0}\Delta(e,b)=\sup_{e\gt 0}\Delta(e,0)`$. More precisely:

1. $`\Delta(3/4,0)\gt 23.0^\circ`$.
2. $`\Delta(e,b)\le 23.0^\circ`$ for all $`e\gt 0`$, $`b\ge0`$ outside the strip $`S=\{0.44\le e\le1.5,\ 0\le b\lt 1.4\}`$.
3. For $`0.44\le e\le1.5`$ and $`0\le b\le1.4`$ the peak and the trough are unique and $`\Delta(e,b)`$ is strictly decreasing in $`b`$.

The common supremum is attained, at some $`e\in[0.44,1.5]`$, and only at $`b=0`$.

*How 1 to 3 give the rest.* Let $`M=\sup_{e}\Delta(e,0)`$. By 1, $`M\gt 23.0^\circ`$. If $`(e,b)`$ is outside $`S`$ then $`\Delta(e,b)\le23.0^\circ\lt M`$. If it is in $`S`$ and
$`b\gt 0`$ then $`\Delta(e,b)\lt \Delta(e,0)\le M`$. So the two suprema agree and no point with $`b\gt 0`$ attains $`M`$. By 2, $`M`$ is the supremum over $`e\in[0.44,1.5]`$ at $`b=0`$. There peak and
trough are nondegenerate and unique (Section 8), so $`\Delta(\cdot,0)`$ is continuous on this compact interval and $`M`$ is attained. $`\square`$

The three items are proved by the lemmas below together with a finite computation. The computation is `verify.py`, with the list of boxes in `certificate.json`.
Sections 1 to 4 hold for all parameters and use no computation. Sections 5 to 9 derive every bound that the program evaluates, and Section 10 treats rounding.

Notation. Angles of observers are written $`A`$, in degrees when numbers appear. $`x=\phi+\pi/2`$ is the angle from dawn. Primes are derivatives in the angle.
Put $`\mu=s^{3/4}/e`$ and $`T=s^{1/4}\tau`$. Then $`\tau'=\mu(K-\tau^4)`$, so $`\tau`$ depends on the latitude and on $`e`$ only through $`\mu`$. Put $`\tau_0=\pi^{-1/4}`$. The mean of $`K`$ is $`1/\pi=\tau_0^4`$.

## 1. Facts on the temperature

**Lemma 1.** (a) $`0\lt \tau\le1`$, the mean of $`\tau^4`$ is $`1/\pi`$, and $`\tau\ge(\pi^{3/4}+6\pi\mu)^{-1/3}`$.
(b) On one period $`T`$ has exactly one critical minimum, in $`(-\pi/2,0)`$, and one critical maximum, in $`(0,\pi/2)`$, and it is strictly monotone between them.
(c) $`T(\phi,s)`$ is strictly increasing in $`s`$.
(d) $`T(v)\gt T(-v)`$ for $`0\lt v\lt \pi`$.

*Proof.* (a) Integrate the equation over a period for the mean. If $`\tau\gt 1`$ somewhere then $`\tau'\lt 0`$ there, and periodicity excludes this. There is a point with $`\tau\ge\tau_0`$. From $`\tau'\ge-\mu\tau^4`$ we get
$`(\tau^{-3})'\le3\mu`$, so within one period $`\tau^{-3}\le\pi^{3/4}+6\pi\mu`$.
(b) At night $`T'=-T^4/e\lt 0`$. At a critical point in the open morning $`T''=sK'/e\gt 0`$, in the open afternoon $`T''=sK'/e\lt 0`$. So there is at most one critical point in each, a minimum and a maximum. At night, dawn and dusk $`T'\lt 0`$.
Suppose $`T'(0)\le0`$. If $`T'(0)=0`$ then $`T''(0)=0`$ and $`T'''(0)=-s/e\lt 0`$, so $`T'\lt 0`$ on both sides of $`0`$ in either case. A critical point in the open morning is a passage of $`T'`$ from negative to positive, and no passage back can follow before noon, so there is none. A critical point in the open afternoon is a passage from positive to negative, so there is none either. Then $`T'\le0`$ everywhere with at most one zero, against periodicity.
So $`T'(0)\gt 0`$. As $`T'\lt 0`$ at dawn and at dusk, each half of the day contains exactly one critical point.
(c) Let $`s_1\lt s_2`$ and $`d=T(\cdot,s_2)-T(\cdot,s_1)`$. Then $`ed'=(s_2-s_1)K-c\,d`$ with a positive periodic $`c`$. The periodic solution of this linear equation is positive.
(d) Let $`D(v)=T(v)-T(-v)`$. Then $`D(0)=D(\pi)=0`$ and $`eD'(v)=2sK(v)-T(v)^4-T(-v)^4`$. On $`(\pi/2,\pi)`$ this is negative, so $`D\gt 0`$ on $`[\pi/2,\pi)`$. At noon $`T'(0)\gt 0`$ by (b), so $`D\gt 0`$ for small $`v\gt 0`$.
Suppose $`v_0\in(0,\pi/2)`$ is the first zero. Then $`D'(v_0)\le0`$ and $`T(v_0)=T(-v_0)`$, so $`sK(\pm v_0)\le T(\pm v_0)^4`$ and $`T'(\pm v_0)\le0`$. Hence $`v_0`$ is at or past the maximum and $`-v_0`$ is at or before the minimum.
For $`v\in(v_0,\pi/2]`$ the value $`T(v)`$ decreases in $`v`$ and $`T(-v)`$ increases in $`v`$, so $`D\lt 0`$, which contradicts $`D(\pi/2)\gt 0`$. $`\square`$

(The inequality (d) is also in Section 3 of the note of Zhang and Cui.)

**Lemma 2 (derivatives in $`z=\ln\mu`$).** Let $`\lambda=4\mu\tau^3`$, $`a=\max\tau-\min\tau`$. Then $`\tau_z=\tau-Z`$ and $`\tau_{zz}=\tau_z-P`$, where $`Z`$ and $`P`$ are the periodic solutions of $`Z'=\lambda(\tau-Z)`$, $`P'=\lambda(2\tau_z+3\tau_z^2/\tau-P)`$. Consequently

```math
\tau-\max\tau\le\tau_z\le\tau-\min\tau,\qquad |\tau_{zz}|\le3a+3a^2/\min\tau .
```

$`\max\tau`$ and $`a`$ increase with $`\mu`$, $`\min\tau`$ decreases with $`\mu`$. In terms of $`T`$ the amplitude $`\max T-\min T`$ increases with $`s`$ and decreases with $`e`$.
Moreover, if $`Z_c=\int\lambda\tau/\int\lambda`$ over a period and $`\Phi'=\lambda(\tau-Z_c)`$, then $`Z-Z_c\in[\Phi-\max\Phi,\Phi-\min\Phi]`$.

*Proof.* The period map is smooth in $`\mu`$ with derivative in $`(0,1)`$ in the initial value, so $`\tau`$ is smooth in $`z`$. Differentiating the equation, $`\tau_z'=\tau'-\lambda\tau_z`$, so $`Z=\tau-\tau_z`$ has $`Z'=\lambda\tau_z=\lambda(\tau-Z)`$.
Differentiating again with $`\lambda_z=\lambda(1+3\tau_z/\tau)`$ gives $`P'=\lambda\tau_{zz}+\lambda\tau_z(1+3\tau_z/\tau)`$, which is the stated equation. $`Z`$ and $`P`$ are weighted means over the past of $`\tau`$ and of $`2\tau_z+3\tau_z^2/\tau`$. This gives the bounds. At a maximum point $`\tau_z\ge0`$
and at a minimum point $`\tau_z\le0`$, which gives the monotonicity in $`\mu`$. For $`T=s^{1/4}\tau`$ and $`\ell=\ln s`$ at fixed $`e`$ we have $`T_\ell=T/4+\frac34T_z`$, so the amplitude has derivative at least a quarter of itself. For the last claim put $`Y=Z-Z_c`$ and $`Y=\Phi-\tilde Y`$. Then
$`\tilde Y'=\lambda(\Phi-\tilde Y)`$, so $`\tilde Y`$ is a weighted mean of $`\Phi`$. $`\square`$

## 2. The level measure and persistence in $`b`$

Let $`g(z)=\left(\frac{z/2}{\sinh(z/2)}\right)^2`$, $`g(0)=1`$. Then $`\partial_TB_b(T)=g(b/T)`$, so $`B_b(T)=\int_0^Tg(b/t)\,dt`$. Since $`F_b'(A)=\int s^2\int\sin v\,B_b(T(A+v,s))\,dv\,d\theta`$ (integrate by parts in $`v`$),

```math
F_b'(A)=\int_0^\infty g(b/t)\,M_A(t)\,dt,\qquad M_A(t)=\int_0^{\pi/2}s^2\int_{-\pi/2}^{\pi/2}\sin v\;\mathbf 1\{T(A+v,s)\gt t\}\,dv\,d\theta .\tag{1}
```

**$`M_A`$ does not depend on $`b`$.** This is the main point of the proof.

**Lemma 3 (ratio order).** For $`t\gt t'`$ the ratio $`g(b/t)/g(b/t')`$ is increasing in $`b\ge0`$. *Proof.* $`z\,\partial_z\ln g(z)=2-z\coth(z/2)`$ and $`z\coth(z/2)`$ is increasing with value $`2`$ at $`0`$. So $`b\,\partial_b\ln[g(b/t)/g(b/t')]=\frac{b}{t'}\coth\frac b{2t'}-\frac bt\coth\frac b{2t}\gt 0`$. $`\square`$

**Lemma 4 (persistence).** Let $`w_1,w_2`$ be positive weights on the levels with $`w_2/w_1`$ nondecreasing, and let $`w`$ be any positive weight such that $`w/w_1`$ and $`w_2/w`$ are nondecreasing. Let $`M=M^+-M^-`$ be integrable and let $`t_p\gt 0`$.

(up) If $`\int w_1M\,dt\gt \int_{t\lt t_p}w_1M^+dt+\int_{t\gt t_p}\left(\frac{w_2(t)w_1(t_p)}{w_1(t)w_2(t_p)}-1\right)w_1M^-dt`$ then $`\int wM\,dt\gt 0`$.
If $`M\ge0`$ on $`t\gt t_p`$, then the second integral can be dropped and no $`w_2`$ is needed.

(down) If $`\int w_2M\,dt\gt \int_{t\gt t_p}w_2M^+dt+\int_{t\lt t_p}\left(\frac{w_1(t)w_2(t_p)}{w_2(t)w_1(t_p)}-1\right)w_2M^-dt`$ then $`\int wM\,dt\gt 0`$.

*Proof.* (up) Let $`\rho=\frac{w}{w_1}\big/\frac{w(t_p)}{w_1(t_p)}`$. For $`t\lt t_p`$ we have $`0\le\rho\le1`$ and $`\rho M\ge M-M^+`$. For $`t\gt t_p`$ we have $`1\le\rho\le\frac{w_2(t)w_1(t_p)}{w_1(t)w_2(t_p)}`$ and
$`\rho M\ge M-(\rho-1)M^-`$. Multiply by $`w_1`$ and integrate. (down) is the same with $`w_2`$ and the order of the levels reversed. $`\square`$

Lemmas 3 and 4 are the standard ratio order (total positivity, variation diminishing) argument, written with an explicit loss. What is specific here is formula (1) with a measure that does not depend on $`b`$. By Lemma 3 this applies to $`w_i=g(b_i/\cdot)`$, $`w=g(b/\cdot)`$ with $`b_1\le b\le b_2`$. So the sign of $`F'_{b_1}(A)`$ or of $`F'_{b_2}(A)`$ carries over to all $`b\in[b_1,b_2]`$, or to all $`b\ge b_1`$, at the cost of an explicit loss. The loss vanishes when $`M_A`$ has a single sign change of the right type. The same statements for $`-M`$ give negative signs.

## 3. Two comparisons that need no $`b`$

For one latitude and one level $`t`$ the contribution to (1) is $`m_A(t)=\int_0^{\pi/2}\sin v\,\big[\mathbf 1\{T(A+v)\gt t\}-\mathbf 1\{T(A-v)\gt t\}\big]dv`$. So

```math
T(A+v)\ge T(A-v)\ \text{ for all } v\in[0,\pi/2]\quad\Longrightarrow\quad m_A(t)\ge0\ \text{ for all } t. \tag{2}
```

Write $`x_{\min}\in(-\pi/2,0)`$ and $`x_{\max}\in(0,\pi/2)`$ for the critical points of $`T`$. $`T`$ increases on $`[x_{\min},x_{\max}]`$ and decreases on $`[x_{\max},x_{\min}+2\pi]`$.

**Lemma 5.** Let $`0\le A_0\lt \pi/2`$ and $`T(A_0+v)\ge T(A_0-v)`$ for all $`v\in[0,\pi/2]`$. Then the same inequality holds with $`A_0`$ replaced by any $`A\in[0,A_0]`$.

*Proof.* Small $`v`$ give $`T'(A_0)\ge0`$, so $`A_0\le x_{\max}`$. Let $`A\in[0,A_0]`$ and $`v\in[0,\pi/2]`$.
*Case 1, $`A+v\le x_{\max}`$.* If $`A-v\ge x_{\min}`$, both points are on the rising branch and the claim holds. If $`A-v\lt x_{\min}`$, then $`0\lt v-A\le A+v\le x_{\max}`$, so $`T(A+v)\ge T(v-A)\gt T(A-v)`$ by Lemma 1(d).
*Case 2, $`A+v\gt x_{\max}`$.* Then $`A+v\le\pi`$ is on the falling branch. If $`A-v\lt x_{\min}`$, then $`A-v\in[-\pi/2,x_{\min})`$, so $`T(A-v)\le T(-\pi/2)=T(3\pi/2)\le T(A+v)`$. If $`A-v\ge x_{\min}`$, let $`v_0=v+A_0-A\ge v`$. Then $`A_0-v_0=A-v`$ and $`A_0+v_0\ge A+v`$.
If $`v_0\le\pi/2`$, then $`T(A+v)\ge T(A_0+v_0)\ge T(A_0-v_0)=T(A-v)`$, because $`A_0+v_0\le\pi`$ is on the falling branch. If $`v_0\gt \pi/2`$, then $`x_{\min}\le A-v\lt A_0-\pi/2\lt 0`$, so $`T(A-v)\le T(A_0-\pi/2)\le T(A_0+\pi/2)`$. As $`A+v\le A_0+\pi/2`$, the last value is at most $`T(A+v)`$. $`\square`$

**Lemma 6.** Let $`-\pi/2\lt A_-\lt 0`$ with $`T(A_-)\gt T(-\pi/2)`$ and $`T(A_-)\gt T(A_--\pi/2)`$. Then $`T(A+v)\ge T(A-v)`$ for all $`A\in[A_-,0]`$, $`v\in[0,\pi/2]`$.

*Proof.* $`T`$ decreases on $`[-\pi/2,x_{\min}]`$, so the first inequality gives $`A_-\gt x_{\min}`$. On $`[A_-,0]`$ the value $`T(A)`$ increases and $`T(A-\pi/2)`$ decreases (night). So $`A\gt x_{\min}`$ and $`T(A)\gt T(A-\pi/2)`$ for every $`A\in[A_-,0]`$. Fix such an $`A`$ and $`v`$.
If $`A+v\gt x_{\max}`$, then $`x_{\max}\lt A+v\le v-A\lt \pi`$, so $`T(A+v)\ge T(v-A)\gt T(A-v)`$ by Lemma 1(d).
Let $`A+v\le x_{\max}`$. If $`A-v\ge x_{\min}`$ both points are on the rising branch. If $`A-v\lt x_{\min}`$, then $`A-v\in[A-\pi/2,x_{\min})`$ lies on the falling branch, so $`T(A-v)\le T(A-\pi/2)\lt T(A)\le T(A+v)`$. $`\square`$

**Corollary 7.** Let the hypotheses of Lemma 6 with $`A_-=-20^\circ`$ hold for every latitude, and let the hypothesis of Lemma 5 hold at $`A_0=A_f`$ for every latitude. Then $`F_b'(A)\gt 0`$ for every $`b\ge0`$ and every $`A\in[-20^\circ,A_f)`$. For $`A_f=0`$ Lemma 5 needs no hypothesis, by Lemma 1(d), and then the conclusion holds on $`[-20^\circ,0]`$.

*Proof.* By (2) and (1), $`F_b'(A)\ge0`$. In each case $`x_{\min}\lt A\lt x_{\max}`$ (if $`A\lt A_f\le x_{\max}`$, or if $`A\le0`$), so $`T'(A)\gt 0`$ and $`T(A+v)\gt T(A-v)`$ for small $`v\gt 0`$. As $`B_b`$ is strictly increasing, $`F_b'(A)=\int s^2\int_0^{\pi/2}\sin v\,[B_b(T(A+v))-B_b(T(A-v))]\,dv\,d\theta\gt 0`$. $`\square`$

The hypotheses depend on $`\mu`$ only. They are checked for all $`\mu\in(0,40]`$ in a table, and for $`\mu\ge39`$ the hypothesis of Lemma 6 is checked again and $`A_f=0`$ is used (Sections 5.6 and 6). All latitudes at a given $`e`$ have $`\mu\le1/e`$, so $`A_f(e)`$ is the smallest table value over $`\mu\le1/e`$.

## 4. From signs of $`F'`$ to $`\Delta`$

**Lemma 8 (reflection).** $`F_b(A)\gt F_b(-A)`$ for $`0\lt A\lt \pi`$, all $`e\gt 0`$, $`b\ge0`$. So every maximum point of $`F_b`$ lies in $`[0^\circ,180^\circ]`$ and every minimum point in $`[180^\circ,360^\circ]`$.

*Proof.* Let $`I(\phi)=\int s^2B_b(T(\phi,s))d\theta`$ and $`J(\phi)=I(\phi)-I(-\phi)`$. $`J`$ is odd and by Lemma 1(d) positive on $`(0,\pi)`$. With $`c(u)=\max(\cos u,0)`$, $`F_b(A)=\int_{-\pi}^{\pi}c(\phi-A)I(\phi)d\phi`$, hence
$`F_b(A)-F_b(-A)=\int_{-\pi}^{\pi}c(\phi-A)J(\phi)d\phi=\int_0^\pi J(\phi)\,[c(\phi-A)-c(\phi+A)]\,d\phi`$. For $`\phi,A\in(0,\pi)`$ the circular distance of $`\phi`$ and $`A`$ is $`|\phi-A|`$, and that of $`\phi`$ and $`-A`$ is $`\min(\phi+A,2\pi-\phi-A)\ge|\phi-A|`$, strictly larger. As $`c`$ is a nonincreasing function of the distance, the bracket is $`\ge0`$, and it is positive for $`\phi`$ near $`A`$.
A maximum point at $`-A`$ with $`0\lt A\lt \pi`$ is impossible, and so is a minimum point at $`A`$. $`\square`$

**Lemma 9 (afternoon).** $`F_b'\lt 0`$ on $`[90^\circ,180^\circ]`$ for all $`e\gt 0`$, $`b\ge0`$.

*Proof.* Fix a latitude with $`s\gt 0`$.
*Step 1: $`T(0)\gt T(\pi)`$.* We have $`\int_{-\pi}^{\pi}T^4=2s`$ and, by Lemma 1(d), $`\int_0^\pi T^4\gt \int_{-\pi}^0T^4`$. So $`\int_0^\pi T^4\gt s`$ and $`e(T(\pi)-T(0))=s-\int_0^\pi T^4\lt 0`$.
*Step 2: $`R(u)=T(\frac\pi2-u)-T(\frac\pi2+u)\gt 0`$ for $`0\lt u\le\frac\pi2`$.* We have $`R(0)=0`$ and $`eR'(u)=-s\sin u+T(\frac\pi2-u)^4+T(\frac\pi2+u)^4`$, so $`R'(0)\gt 0`$. Let $`u_0\in(0,\pi/2]`$ be the first zero of $`R`$. By Step 1, $`u_0\lt \pi/2`$. Then $`R'(u_0)\le0`$ and the two temperatures agree, so
$`2T(\frac\pi2-u_0)^4\le s\sin u_0=sK(\frac\pi2-u_0)`$. So $`T'\gt 0`$ at $`\frac\pi2-u_0\in(0,\pi/2)`$, and this point is on the rising branch. For $`u\in(u_0,\pi/2]`$ the point $`\frac\pi2-u\ge0`$ stays on the rising branch, so $`T(\frac\pi2-u)`$ decreases in $`u`$. $`T(\frac\pi2+u)`$ decreases too (night), and $`\sin u`$ increases. Hence $`R'\lt 0`$ on $`(u_0,\pi/2]`$ and $`R(\pi/2)\lt 0`$, against Step 1.
*Step 3.* Let $`A\in[\pi/2,\pi]`$ and $`0\lt v\le\pi/2`$. Then $`A+v\in(\pi/2,3\pi/2]`$ is on the falling branch. If $`A-v\ge x_{\max}`$ then $`T(A-v)\gt T(A+v)`$. If $`w=A-v\lt x_{\max}`$, then $`w\ge0`$ and, by Step 2, $`T(w)\gt T(\pi-w)`$. As $`\frac\pi2\lt \pi-w\le2A-w=A+v`$, we get $`T(\pi-w)\ge T(A+v)`$. So $`T(A-v)\gt T(A+v)`$ in all cases, and $`F_b'(A)=\int s^2\int_0^{\pi/2}\sin v\,[B_b(T(A+v))-B_b(T(A-v))]dv\,d\theta\lt 0`$. $`\square`$

**Lemma 10.** Let $`0\le A_l`$, $`D\le180^\circ`$, and suppose $`F_b'\gt 0`$ on $`[180^\circ+D,\,360^\circ+A_l]`$ and $`F_b'\lt 0`$ on $`[A_h,\,180^\circ+B_l]`$ with $`A_h\le90^\circ`$ and $`B_l\ge-90^\circ`$. Then every maximum point lies in $`(A_l,A_h)`$ and every minimum point in $`180^\circ+(\max(B_l,0),D)`$. If $`D-A_l\le23^\circ`$ and $`A_h-B_l\le23^\circ`$ then $`\Delta(e,b)\le23^\circ`$.

*Proof.* A maximum point lies in $`[0^\circ,180^\circ]`$ by Lemma 8 and has $`F_b'=0`$. $`F_b'\ne0`$ on $`[0,A_l]`$, on $`[A_h,90^\circ]`$ and, by Lemma 9, on $`[90^\circ,180^\circ]`$. A minimum point lies in $`[180^\circ,360^\circ]`$, and $`F_b'\ne0`$ at $`180^\circ`$ (Lemma 9), on $`[180^\circ,180^\circ+B_l]`$ and on $`[180^\circ+D,360^\circ]`$.
For a maximum point $`A`$ and a minimum point $`180^\circ+B`$ we get $`-23^\circ\le B_l-A_h\lt B-A\lt D-A_l\le23^\circ`$, and $`\pi-d=|B-A|`$. $`\square`$

If only $`A_l\ge-20^\circ`$ is found by the program and the hypotheses of Corollary 7 hold, then $`F_b'\gt 0`$ also on $`[-20^\circ,A_f)`$ (and at $`0`$ if $`A_f=0`$). If $`A_f\gt A_l`$, all maximum points lie in $`[A_f,A_h)`$, the minimum points are as before, and the same estimate holds with $`A_l`$ replaced by $`A_f`$.

## 5. Enclosures on a box of $`e`$

The program covers $`[0.03,150]`$ by 288 boxes $`[e_1,e_2]`$. $`h=2\pi/N`$ is the step in the angle, the nodes contain dawn, noon and dusk. Observer cells and $`x`$ cells have width $`h`$, blocks are 4 cells. All bounds below are uniform for $`e\in[e_1,e_2]`$.

### 5.1 Periodic solutions

*Approximation.* On the day the program takes nodal values $`P_i`$ from a Runge-Kutta scheme with a Newton step for periodicity. $`P`$ is the cubic Hermite interpolant with the nodal slopes $`\mu(K-P_i^4)`$. At night $`P=(P_{dusk}^{-3}+3\mu(x-\pi))^{-1/3}`$ is an exact solution. How the $`P_i`$ were found does not matter.

*Error.* Let $`R=P'-\mu(K-P^4)`$. $`R`$ vanishes at the nodes, so on a cell $`|R|\le\frac{h^2}8\sup|R''|`$ with $`R''=P'''+\mu\sin x+\mu(12P^2P'^2+4P^3P'')`$. As $`P''''=0`$, $`|R'''|\le\mu(1+4M_0^3|P'''|+36M_0^2M_1M_2+24M_0M_1^3)`$ with $`M_j`$ bounds of $`|P^{(j)}|`$ on the cell. So $`\sup|R''|\le|R''(\text{midpoint})|+\frac h2\sup|R'''|`$.
Let $`L=\int|R|+|P(2\pi)-P(0)|+10^{-12}(1+\mu)`$. The difference $`E=P-\tau`$ satisfies $`E'=-\mu(P+\tau)(P^2+\tau^2)E+R`$. The program asserts $`\min(P_i,P_{i+1})\gt hM_1`$ on every day cell. As every point of the cell is within $`\frac h2`$ of a node, $`P\gt 0`$ there, and $`P\gt 0`$ at night by its formula. Since $`P\ge0`$, $`\int(P+\tau)(P^2+\tau^2)\ge\int\tau^3\ge\int\tau^4=2`$ (Lemma 1(a)). So over one period the homogeneous factor is at most $`e^{-2\mu}`$, and $`|E(0)|\le L/(1-e^{-2\mu})`$, $`\sup|E|\le L/(1-e^{-2\mu})+L=:\eta`$ (multiplied by $`s^{1/4}`$ for $`T`$).

*Inside a cell.* If $`T`$ has an interior extremum in a cell, let $`M=\sup|T'|`$ on the cell. $`|T''|\le s/e+4T^3M/e`$ and $`T'`$ has a zero, so $`M\le h(s+4T^3M)/e`$, and $`T`$ exceeds its nodal values by at most $`hM\le h^2s/(e(1-4h\,T_{\max}^3/e))`$. Adding $`\eta`$ gives the padding $`dd`$ of the nodal values.

*Blocks.* From bounds $`T\in[T_l,T_h]`$ on a block, $`|T'|\le\max(|sK_{hi}-T_l^4|,|sK_{lo}-T_h^4|)/e`$ and $`|T''|\le(s\sup|K'|+4T_h^3\sup|T'|)/e`$.

### 5.2 Derivatives in the parameters

$`T_z`$ and $`T_{zz}`$ mean derivatives in $`z=\ln\mu`$ of $`\tau`$ times $`s^{1/4}`$. Lemma 2 bounds them by the amplitude $`a`$ and by $`3a+3a^2/T_{\min}`$. A second bound of $`|T_z|`$ at the nodes comes from the last claim of Lemma 2: $`T_z=T-Z_c-(Z-Z_c)`$ with $`Z-Z_c\in[\Phi-\max\Phi,\Phi-\min\Phi]`$. This is evaluated as follows. $`Z_c`$ is a computed number between the smallest and the largest nodal value, $`f=\lambda(T-Z_c)`$, and $`\Phi`$ is the integral of $`f`$ from dawn, computed by the trapezoid rule.
Its error is at most $`E_\Phi=\sum_{cells}\frac{h^2}4\sup|f'|+2\pi\eta\frac{4}{e}4T_{\max}^3`$, with $`|f'|\le\frac{|T'|}e(12T^2a+4T^3)`$. The second term is the effect of $`\eta`$, because $`|\partial_T[T^3(T-Z_c)]|\le4T^3`$. Since $`Z_c`$ is not the exact mean, $`\Phi`$ has a closure defect of at most $`\delta=|\Phi_{end}|+E_\Phi`$ over the period.
With $`\Lambda\le\int\lambda`$, replacing $`Z_c`$ by the exact mean changes $`Z_c`$ by at most $`\delta/\Lambda`$ and $`\Phi`$ by at most $`\delta`$. The maximum of $`\Phi`$ over all angles exceeds the nodal maximum by at most $`\frac{h^2}8\sup|f'|`$ of one cell, because $`f=0`$ at an interior maximum and a node is within $`h/2`$. The minimum is treated in the same way. So the bound at the nodes is enlarged by
$`2E_\Phi+2\delta+\delta/\Lambda+\max\frac{h^2}8\sup|f'|+\eta`$. Between nodes $`|T_z'|\le|T'|+\lambda a`$ is used over the distance $`\frac h2`$.
With $`\ell=\ln s`$ at fixed $`e`$, $`z=\frac34\ell-\ln e`$ and

```math
T_\ell=\tfrac14T+\tfrac34T_z,\qquad (T_z)_\ell=\tfrac14T_z+\tfrac34T_{zz}. \tag{3}
```

Between latitude nodes at distance $`d\ell`$ and between the two values of $`e`$ at distance $`dz=\ln(e_2/e_1)`$, $`|T_z|`$ grows by at most $`\frac{d\ell}8a+\frac12(\frac34d\ell+dz)\sup|T_{zz}|`$ from the nearest computed point. For $`T`$ itself linear interpolation in $`\ln e`$ has error at most $`\frac{dz^2}8\sup|T_{zz}|`$. $`T`$ increases with $`s`$ (Lemma 1(c)), so the bounds at $`\theta_i`$ and $`\theta_{i+1}`$ enclose $`T`$ between them. The largest amplitude and the smallest minimum over the box are those at $`e_1`$ (Lemma 2).

### 5.3 $`F_b'`$

As $`\int_{-\pi/2}^{\pi/2}\sin v\,dv=0`$, $`F_b'(A)=\int s^2\int\sin v\,D(A+v,s)\,dv\,d\theta`$ with $`D=B_b(T)-B_b(T^0)`$ for any $`T^0`$ that does not depend on the angle. Take $`T^0=c\,s^{1/4}`$. The bounds are computed for two values of $`c`$ and the better one is used (a change of $`c`$ does not change the exact window integral, and at nodes the numerical window integral of a constant is zero up to rounding). All quantities are divided by $`g(b/k)`$ for a fixed $`k`$, which avoids underflow. Put
$`r=g(b/T)/g(b/k)`$, $`Z=b/T`$, $`p=Z\coth(Z/2)-1`$, $`Y=\sup|T-T^0|`$. As functions of $`T`$, $`r`$ increases and $`p`$ decreases. So on an interval $`[T_l,T_h]`$ the bound of $`r`$ is its value at $`T_h`$ and the bound of $`p`$ is its value at $`T_l`$. The intervals contain $`T^0`$ as well.

*Latitude quadrature.* We have $`\frac{d}{dT}[Tg(b/T)]=g\,p`$ and $`\frac{d}{dT}\big[T\frac{d}{dT}(Tg)\big]=g\,(p^2-Z\frac{dp}{dZ})`$, and $`0\le\frac{dp}{dZ}=\frac{\sinh Z-Z}{\cosh Z-1}\le1`$. With (3), after division by $`g(b/k)`$,

```math
|D|\le Yr,\quad |D_\ell|\le\tfrac14Yrp+\tfrac34r|T_z|,
```

```math
|D_{\ell\ell}|\le\tfrac1{16}Yr\max(p^2,Z)+\tfrac3{16}rp|T_z|+\tfrac34\Big(\tfrac{r(p-1)}{T}\big(\tfrac T4+\tfrac34|T_z|\big)|T_z|+r\big(\tfrac14|T_z|+\tfrac34|T_{zz}|\big)\Big).
```

For $`\psi=s^2D`$, from $`d\ell=\cot\theta\,d\theta`$, $`\psi_{\theta\theta}=(\cos^2\theta-s^2)(2D+D_\ell)+\cos^2\theta(2D_\ell+D_{\ell\ell})`$, so
$`|\psi_{\theta\theta}|\le\cos^2\theta\,(4|D|+4|D_\ell|+|D_{\ell\ell}|)+2|D|+|D_\ell|`$. The trapezoid rule on a latitude cell of width $`d`$ has error at most $`\frac{d^3}{12}\sup|\psi_{\theta\theta}|`$. Between the nodes, $`\tilde D=T-T^0`$ has $`\tilde D_\ell=\frac14\tilde D+\frac34T_z`$, so $`Y\le(Y_{nodes}+\frac34t_2a)/(1-\frac{t_2}4)`$ with $`t_2=\frac d2\cot\theta_i`$.
The polar cap $`\theta\lt \theta_0=0.04`$ contributes at most $`2\cdot\frac{\theta_0^3}3\cdot T_cr(T_c)`$ with $`T_c\ge T,T^0`$ there.

*Angle quadrature.* Let $`f`$ have a bounded second derivative on a cell $`[\alpha,\beta]`$, $`\beta-\alpha=h`$. With the Peano kernel $`\kappa(x)=\frac12(x-\alpha)(\beta-x)\ge0`$, the trapezoid value minus the integral is $`\int\kappa f''`$. For $`f=\sin v\,D`$, $`f''=\sin v\,D''+2\cos v\,D'-\sin v\,D`$. The nodes contain $`v=0`$ and $`v=\pm\frac\pi2`$, so $`\sin v`$ and $`\cos v`$ keep their sign on each cell. Hence the error on a cell is at most

```math
\sup(|D''|+|D|)\int\kappa|\sin v|\,dv+2\sup|D'|\int\kappa|\cos v|\,dv .
```

Apply the same formula to $`f=\sin v`$ and $`f=\cos v`$, where $`f''=-f`$. It gives $`\int\kappa|\sin v|=\int|\sin v|-\mathrm{trap}(|\sin v|)=(1-\frac h2\cot\frac h2)\int|\sin v|`$, and the same factor for $`\cos v`$. This is the exact weight. From $`1-x\cot x=\frac{x^2}3(1+\frac{x^2}{15}+\frac{2x^4}{315}+\cdots)`$ with $`x=\frac h2\le0.01`$,

```math
1-\tfrac h2\cot\tfrac h2=\tfrac{h^2}{12}\big(1+\tfrac{h^2}{60}+\tfrac{h^4}{2520}+\cdots\big)\le\tfrac{h^2}{12}\big(1+\tfrac{h^2}{50}\big)=:q_2 .
```

The program uses $`q_2`$ times $`\int|\sin v|`$ or $`\int|\cos v|`$ over the cell and block suprema of $`|D''|+|D|`$ and $`2|D'|`$. Here $`|D'|\le r|T'|`$ and $`|D''|\le r\frac{p-1}T T'^2+r|T''|`$ with $`T`$ in its block interval, and $`|D|\le Yr`$ with $`r`$ at the larger of $`T_h`$ and $`T^0`$. $`D''`$ jumps only at nodes.
The error $`\eta`$ of the nodal values of $`T`$ changes $`D`$ at a node by at most $`r\eta`$. The trapezoid value of $`|\sin v|`$ on a cell is below its integral ($`|\sin v|`$ is concave there), so this contributes at most $`r\eta\int|\sin v|`$.

*Interpolation in $`e`$.* $`|\partial_z^2B_b(T)|\le r|T_{zz}|+\frac{r(p-1)}TT_z^2`$ (divided by $`g(b/k)`$), and linear interpolation costs $`\frac{dz^2}8`$ times this. So the lower bound for the box is the smaller of the two bounds at $`e_1,e_2`$ minus this term, integrated with $`|\sin v|`$.

*Observer cells.* $`F'''(A)=I'(A+\frac\pi2)+I'(A-\frac\pi2)-F'(A)`$ with $`I=\int s^2B_b(T)d\theta`$. On a cell $`F'`$ is within $`\frac{h^2}8\sup|F'''|`$ of its chord. $`|I'|`$ is bounded on blocks by $`\int s^2r|T'|`$ plus the cap.

### 5.4 The level measure

$`W(t,x)=\int_{\{T(x,\cdot)\gt t\}}s^2d\theta`$. By Lemma 1(c) the set is $`\{\theta\gt \theta^*\}`$, so $`W=G(\theta^*)`$ with $`G(\theta)=\frac12(\frac\pi2-\theta)+\frac14\sin2\theta`$. The program has bounds of $`T`$ at latitude nodes, on $`x`$ cells, for all $`e`$ in the box (Section 5.2). For a level cell $`[t_l,t_{l+1}]`$ they give nodes below and above $`\theta^*`$, hence numbers $`W_l\le W\le W_h`$ on $`x`$ cells.
$`M_A=\mathcal R-\mathcal L`$, where $`\mathcal R=\int_0^{\pi/2}\sin v\,W(A+v)dv`$ and $`\mathcal L=\int_0^{\pi/2}\sin v\,W(A-v)dv`$. Replacing $`W`$ by the piecewise constant bounds gives $`\mathcal R_l-\mathcal L_h\le M_A\le\mathcal R_h-\mathcal L_l`$. For $`A`$ inside an observer cell $`i`$, the functions of $`A`$ on the left and right satisfy $`f''=-f\pm(W_{l,i}-W_{h,i})`$, because each piece of the window integral is a constant times $`\cos(x_j-A)`$, or $`1-\cos(x_j-A)`$ for the two pieces next to $`v=0`$. So $`|f''|\le2\max W_h`$, and $`f`$ is within $`\frac{h^2}8\cdot2\max W_h`$ of its chord.
If the cells in the windows of both nodes have $`W_h=0`$ on the left side, then $`\mathcal L=0`$ exactly and the lower bound is raised to $`0`$. The same is done for the right side.

### 5.5 Persistence on a box

With $`p\ge M^+`$ and $`n\ge M^-`$ on level cells, the losses of Lemma 4 are bounded by sums. The increasing weight is taken at the upper end of the cell for upper bounds and at the lower end for lower bounds. The pivot $`t_p`$ runs over the level nodes and the best one is used. For "all $`b\ge b_1`$" the pivot is the top of the cells with $`n\gt 0`$, and no upper weight is needed.
For a box and a list $`b_0\lt b_1\lt \dots\lt b_m`$ from the certificate, let $`C_j`$ be the set of observer cells where $`F_b'\gt 0`$ is proved for all $`b\ge b_j`$ (from $`b_j`$, up). $`C_j`$ also contains all cells of $`C_i`$, $`i\lt j`$. The program proves $`F_b'\gt 0`$ on $`C_j`$ and on further cells for $`b\in[b_j,b_{j+1}]`$ (up from $`b_j`$ or down from $`b_{j+1}`$). $`F_b'\lt 0`$ is proved once, for all $`b\ge0`$, from $`b=0`$. From the arc of positive cells through $`335^\circ`$ and the arc of negative cells through $`90^\circ`$ the numbers of Lemma 10 are read off. $`A_l`$ is raised to $`A_f(e_1)`$ if it is at least $`-20^\circ`$. The box passes when $`A_h\le90^\circ`$, $`A_h-B_l\le23^\circ`$, and both $`A_l\ge A_f(e_1)`$ and $`D-A_l\le23^\circ`$ hold on every $`[b_j,b_{j+1}]`$ and for all $`b\ge b_m`$. As $`A_f\ge0`$, the condition $`A_l\ge0`$ of Lemma 10 holds.

### 5.6 The comparison table

The interval $`(0,40]`$ of $`\mu`$ is cut into 4 slices of $`(0,0.0101]`$ (this overlaps the next part, so rounding of the end points leaves no gap) (treated with the bounds of Section 7) and 727 intervals from $`0.01`$ to $`40`$ (treated with Sections 5.1 and 5.2 for $`\tau`$). On each, for a node $`A`$, the program checks the hypothesis of Lemma 5 as follows. Near $`v=0`$ it checks $`2\cos A\cos v\gt \tau(A+v)^4+\tau(A-v)^4`$ cell by cell. As $`K\ge\cos`$, this is a lower bound for the $`v`$ derivative of $`\tau(A+v)-\tau(A-v)`$ divided by $`\mu`$, so the difference increases from $`0`$. From the first cell where this fails it compares the lower bound of $`\tau(A+v)`$ with the upper bound of $`\tau(A-v)`$ on each cell.
$`A_f`$ of the interval is the largest node found, or $`0`$. The hypotheses of Lemma 6 at $`-20^\circ`$ are two comparisons of nodal bounds. $`A_f(e)`$ is the minimum over all intervals that meet $`(0,1/e]`$.

## 6. Small $`e`$: $`0\lt e\le0.03`$

Put $`\epsilon=1/\mu=e/s^{3/4}`$. Then $`\epsilon\tau'=K-\tau^4`$. For $`\epsilon\in[\epsilon_a,\epsilon_b]`$, $`\epsilon_a=0`$ allowed (then $`\epsilon\gt 0`$), the program builds nodal lower and upper bounds for all $`\epsilon`$ at once.

*One cell, lower bound.* Let $`K\ge\kappa`$ on the cell and $`\tau\ge z`$ at its left end. By comparison $`\tau\ge v`$, where $`\epsilon v'=\kappa-v^4`$, $`v=z`$ at the left end. If $`z^4\le\kappa`$, $`v`$ increases and stays $`\le\kappa^{1/4}`$, and $`v(h)=z+\frac1\epsilon\int(\kappa-v^4)\ge z+\frac h{\epsilon}(\kappa-v(h)^4)`$. So $`v(h)\ge w`$, where $`w+\frac h{\epsilon}w^4=z+\frac h{\epsilon}\kappa`$. This $`w`$ decreases with $`\epsilon`$ because $`w^4\le\kappa`$, so $`\epsilon=\epsilon_b`$ gives a bound for all $`\epsilon`$.
If $`z^4\gt \kappa`$, $`v`$ decreases and stays $`\ge\kappa^{1/4}`$, and $`v(h)\ge z-\frac h\epsilon(z^4-\kappa)\ge z-\frac h{\epsilon_a}(z^4-\kappa)`$. The program takes the larger of this and $`\kappa^{1/4}`$.
*Upper bound.* The same with all inequalities reversed: with $`K\le\kappa`$, $`\tau\le y`$, if $`y^4\ge\kappa`$ the implicit step with $`\epsilon_b`$, otherwise $`\min(\kappa^{1/4},y+\frac h{\epsilon_a}(\kappa-y^4))`$.
*Night.* $`\tau=(\tau_{dusk}^{-3}+3x/\epsilon)^{-1/3}`$, with $`\epsilon_a`$ below and $`\epsilon_b`$ above. For $`\epsilon_a=0`$ the lower bound after dusk is $`0`$.
Each comparison function is monotone inside a cell, so the smaller lower bound and the larger upper bound of the two nodes hold on the whole cell. The sweep starts at dawn from $`0\le\tau\le1`$ and is repeated once from the values after a period.

*Use.* For $`e\in[e_a,e_b]`$ and latitude nodes $`\theta\ge0.12`$ these bounds give $`W_l\le W\le W_h`$ as in Section 5.4 (below the first node $`W`$ is bounded by monotonicity only, up to the full value $`\frac\pi4`$), so enclosures of $`M_A`$ for all $`e`$ in the box. Then $`F_0'(A)=\int M_Adt\ge\sum dt\,M_{lo}`$, and Lemma 4 (up, from $`b=0`$) gives signs of $`F_b'`$ for all $`b\ge0`$. In Lemma 10, $`A_l=0`$ is used, from Corollary 7 with $`A_f=0`$. The hypothesis of Lemma 6 is checked for all $`\epsilon\in(0,\frac1{39}]`$ with the same bounds, and for $`\mu\le40`$ in the table. Ten boxes $`[0,0.001],\dots,[0.02,0.03]`$ cover this range.

## 7. Large $`e`$: $`e\ge150`$

All latitudes have $`\mu\in(0,\mu_0]`$, $`\mu_0=1/150`$. Four slices $`(\mu_1,\mu_2]`$ of this interval are treated separately, and a sign counts only if it is found in every slice.

*Expansion.* Write $`\tau=\tau_0+\mu V`$. Then $`V'=K-\tau^4`$. Let $`U`$ be the odd function with $`U'=K-\frac1\pi`$, that is $`U=\sin\phi-\phi/\pi`$ on $`[-\frac\pi2,\frac\pi2]`$ and $`U=\pm1-\phi/\pi`$ beyond. $`\sup|U|=\sqrt{1-\pi^{-2}}-\frac1\pi\arccos\frac1\pi=:u_m`$. The mean of $`\tau^4`$ is $`\tau_0^4`$, so $`V`$ has a zero and $`|V|\le\mathrm{osc}\,V\le\frac12\int|K-\tau^4|\le2`$.
Let $`V_m`$ be any proved bound of $`|V|`$ (start with $`\pi`$). $`|\tau^4-\tau_0^4|\le4(\tau_0+\mu V_m)^3\mu V_m`$, so $`\mathrm{osc}(V-U)\le4\pi(\tau_0+\mu V_m)^3\mu V_m`$ and $`|V|\le2u_m+\mathrm{osc}(V-U)`$, a new bound. This is iterated.
Next $`\tau^4-\tau_0^4-4\tau_0^3\mu V=\mu q_V`$ with $`0\le q_V\le q=\mu(6\tau_0^2V_m^2+4\tau_0\mu V_m^3+\mu^2V_m^4)`$. The mean of $`V`$ is in $`[-q/(4\tau_0^3),0]`$, so $`|V-U|\le\rho=\mathrm{osc}(V-U)+q/(4\tau_0^3)`$.
With $`W_1'=-4\tau_0^3U`$, $`(V-U-\mu W_1)'=-4\tau_0^3\mu(V-U)-\mu q_V`$ is at most $`\mu(4\tau_0^3\rho+q)`$ in size. So $`V=U+\mu W_1+c+\varepsilon`$ with a constant $`c`$ and $`|\varepsilon|\le\frac\pi2\mu(4\tau_0^3\rho+q)`$. The second derivative of $`U+\mu W_1`$ is at most $`1+4\mu\tau_0^3|K-\frac1\pi|\le1+4\mu\tau_0^3(1-\frac1\pi)`$ in size. As $`1-\frac1\pi\lt 0.69`$ and $`2u_m\gt 1.1`$, the chord error on a cell is at most $`\frac{h^2}8(1+8\mu\tau_0^3u_m)`$, which is the number the program uses.

*Levels.* For one latitude use the level $`y`$ of $`V-c`$. Then $`t=s^{1/4}(\tau_0+\mu(y+c))`$ and the contribution of the latitude to $`F_b'(A)`$ is $`\frac{s^3}e\int w_s(y)\,m_A(y)\,dy`$, where $`w_s(y)=g(b/t)`$ and $`m_A(y)=\int\sin v\,\mathbf1\{V(A+v)-c\gt y\}dv`$, because $`dt=s^{1/4}\mu\,dy=\frac se\,dy`$. The measure $`m_A`$ is enclosed as in Section 5.4 with indicator functions for $`W`$.
Since $`\partial_y\ln g(b/t)=\frac{\mu}{\tau}(Z\coth\frac Z2-2)`$ with $`Z=b/t`$ and $`Z\le Z\coth\frac Z2\le Z+2`$, and $`\mu Z/\tau=b\sqrt s/(e\tau^2)`$, $`\tau_0^{-2}=\sqrt\pi`$, the log slope of $`w_s`$ lies in

```math
\Big[\max\Big(0,\frac{k\sqrt s}{(1+x)^2}-\frac{2\mu_0}{\tau_0(1-x)}\Big),\ \frac{k\sqrt s}{(1-x)^2}\Big],\qquad k=\frac{\sqrt\pi\,b}e,\quad x=\frac{\mu_0V_m}{\tau_0}. \tag{4}
```

*Signs for all $`b`$.* Slopes are $`\ge0`$, so Lemma 4 (up, with $`w_1=1`$) gives the sets $`P_0`$ and $`N_0`$ where the contribution of every latitude is positive or negative for every $`b`$. $`A_h`$ and $`B_l`$ come from $`N_0`$.

*Left end $`A_l`$ for $`k\le k_{j+1}`$.* All slopes lie in $`[0,K_b]`$ with $`K_b=k_{j+1}/(1-x)^2`$. Lemma 4 (down, from $`e^{K_by}`$, with $`w_1=1`$) gives positivity of every latitude contribution. $`A_l`$ is raised to $`A_f`$ as before. After the last node $`k_m`$ only $`A_f`$ is used, which holds for all $`b`$.

*Right end $`D`$ for $`k\ge k_j\gt 0`$.* Fix $`s_1\lt s_2=0.98`$. For $`s\ge s_1`$ the slope is at least $`K_l`$, the lower end of (4) at $`k=k_j`$, $`s=s_1`$. Let $`G`$ be the lower bound of $`\int e^{K_ly}m_A\,dy`$ minus the loss of Lemma 4 (up, no upper weight). If $`G\gt 0`$ these latitudes contribute a positive amount. By the proof of Lemma 4, $`\int w_sm_A\,dy\ge w_s(y_p)e^{-K_ly_p}G`$ with the pivot $`y_p`$. The pivot may be moved to the nearest point of the range of $`V-c`$, because $`m_A=0`$ outside and this only lowers the loss.
So for $`s\ge s_2`$ the integral is at least $`g(b/t_2)e^{-K_ly_{top}}G`$, where $`t_2=s_2^{1/4}\tau_0(1-x)`$ and $`y_{top}`$ is the largest level. For $`s\lt s_1`$ we have $`|m_A|\le1`$, the levels fill an interval of length at most $`\mathrm{osc}`$, and $`w_s\le g(b/t_1)`$, $`t_1=s_1^{1/4}\tau_0(1+x)`$. As $`\partial_{\ln t}\ln g(b/t)=Z\coth\frac Z2-2\ge Z-2`$ and $`Z\ge z_2:=k_j/(\sqrt\pi\mu_0\tau_0(1+x))`$ for $`t\le t_2`$, we get $`g(b/t_1)\le g(b/t_2)\,e^{-(z_2-2)\,\delta}`$ with $`\delta=\frac14\ln\frac{s_2}{s_1}-\ln\frac{1+x}{1-x}\gt 0`$.
Hence $`F_b'(A)\gt 0`$ if

```math
G\,e^{-K_ly_{top}}\int_{s\ge s_2}s^3d\theta\gt 2\,\mathrm{osc}\;e^{-(z_2-2)\delta}\int_{s\lt s_1}s^3d\theta .
```

(The factor 2 is not needed.) Here $`s^3d\theta`$ integrates in closed form. The condition at $`k_j`$ covers all $`k\ge k_j`$, because $`K_l`$ and $`z_2`$ are lower bounds for them. For $`k_0=0`$ the set $`P_0`$ is used. For $`k\in[k_j,k_{j+1}]`$ Lemma 10 is applied with $`D`$ from $`k_j`$ and $`A_l`$ from $`k_{j+1}`$.

## 8. The strip: $`0.44\le e\le1.5`$, $`0\le b\le1.4`$

Put $`w=b^2`$ and $`y=w/t^2`$. From $`\frac{\sinh(z/2)}{z/2}=\prod_n(1+\frac{z^2}{4\pi^2n^2})`$ we get $`g(z)=G(z^2)`$ with $`G(y)=\prod_{n\ge1}(1+\frac y{4\pi^2n^2})^{-2}`$, a completely monotone function, $`G=1-\frac y{12}+\frac{y^2}{240}-\frac{y^3}{6048}+\cdots`$. Put $`h(z)=-G'(z^2)`$. Then $`0\lt h\le\frac1{12}`$, $`h`$ decreases, and

```math
Q(A):=-\partial_wF_b'(A)=\int s^2\int\sin v\,q_b(T(A+v,s))\,dv\,d\theta,\qquad \frac{dq_b}{dT}=\frac{h(b/T)}{T^2}. \tag{5}
```

**Lemma 11.** Let $`b_1\lt b_2`$, and suppose for all $`e`$ in the box and $`b\in[b_1,b_2]`$: $`F_b'\gt 0`$ on $`[180^\circ+D,360^\circ+A_l]`$, $`F_b'\lt 0`$ on $`[A_h,180^\circ+B_l]`$, $`0\le A_l`$, $`A_h\lt B_l`$, $`D\le90^\circ`$, $`F_b''\lt 0`$ on $`[A_l,A_h]`$ and $`F_b''\gt 0`$ on $`180^\circ+[B_l,D]`$. Then the maximum point $`\alpha`$ and the minimum point $`180^\circ+\beta`$ are unique, $`\Delta(e,b)=\beta-\alpha`$, and they are smooth in $`w`$ with

```math
\frac{d(\beta-\alpha)}{dw}=\frac{Q(180^\circ+\beta)}{F_b''(180^\circ+\beta)}+\frac{Q(\alpha)}{|F_b''(\alpha)|}.
```

*Proof.* By Lemma 10 all maximum points lie in $`[A_l,A_h]`$, where $`F_b'`$ is strictly decreasing, so there is one. The same holds for the minimum. As $`\beta\gt \alpha`$ and $`\beta-\alpha\lt 180^\circ`$, $`\Delta=\beta-\alpha`$. Differentiate $`F_b'(\alpha)=0`$: $`-Q(\alpha)+F_b''(\alpha)\alpha_w=0`$, so $`\alpha_w=-Q(\alpha)/|F_b''(\alpha)|`$, and $`\beta_w=Q(180^\circ+\beta)/F_b''(180^\circ+\beta)`$. $`F_b`$ is smooth enough: $`T`$ is $`C^1`$ in the angle with bounded $`T''`$, $`T`$ is bounded below by a multiple of $`s^{1/4}`$, and $`s^2h(b/T)T^{-2}`$ is integrable. $`\square`$

So the claim on a box follows from upper bounds $`Q(\alpha)\le q_a`$, $`|F''|\ge f_a`$ on the first window, $`-Q\ge q_b`$ and $`0\lt F''\le f_b`$ on the second window, and

```math
q_b\,f_a\gt q_a\,f_b,\qquad q_b,f_a\gt 0 . \tag{6}
```

*Sharper $`Q`$.* At the critical points $`F_b'=0`$. So $`Q`$ may be replaced by $`Q-lF_b'`$ with any constant $`l`$. The program takes the best of 31 values of $`l`$ for each window. The supremum over the window is then taken.

*Enclosure of $`Q`$.* As in Section 5.3 with $`B_b`$ replaced by $`q_b`$ (for $`b=0`$, $`q_0=-1/(12T)`$). For a general kernel $`C`$ with $`C'\le u_1`$, $`|C''|\le u_2`$ and $`|(TC')'|\le e_1=u_1+Tu_2`$ the bounds are
$`|D|\le Yu_1`$, $`|D_\ell|\le\frac14Ye_1+\frac34u_1|T_z|`$, $`|D_{\ell\ell}|\le\frac18Te_1+\frac3{16}e_1|T_z|+\frac34(u_2(\frac T4+\frac34|T_z|)|T_z|+u_1(\frac14|T_z|+\frac34|T_{zz}|))`$. For $`q_b`$: $`u_1=h(b/T_h)/T_l^2`$ and $`u_2=\frac1{6T_l^3}`$. Indeed $`q_b''=-(2h+zh_z)/T^3`$, the two terms have opposite signs, $`2h\le\frac16`$, and $`z|h_z|=2y\,G''(y)\le\frac2e\cdot\frac1{12}\lt \frac16`$, because $`\lambda ye^{-\lambda y}\le1/e`$ (here $`e=2.718\ldots`$) in the representation of $`-G'`$ as a mixture of $`e^{-\lambda y}`$.
In the polar cap $`|q_b(T)-q_b(T^0)|\le\frac1{12}\max(\frac1T,\frac1{T^0})`$ and $`\frac1T\le(\pi^{3/4}+6\pi\mu)^{1/3}s^{-1/4}`$ by Lemma 1(a), which is integrable with $`s^2`$.

*Enclosure of $`F''`$.* $`F_b''(A)=I(A+\frac\pi2)+I(A-\frac\pi2)-\int\cos v\,I(A+v)dv`$, and $`I`$ may be replaced by $`\int s^2D\,d\theta`$, because the right side vanishes for constants. In detail, let $`\varepsilon_p`$ be a block bound for the error of $`\int s^2D\,d\theta`$ at one angle: the latitude quadrature term, $`\int s^2u_1\eta`$ and the error of the interpolation in $`\ln e`$. Let $`\varepsilon_x=q_2\int s^2(\sup|D''|+\sup|D|+2\sup|D'|)d\theta`$. The first two terms of $`F''`$ have error at most $`\varepsilon_p(A+\frac\pi2)+\varepsilon_p(A-\frac\pi2)`$.
For the integral, $`|\sin v|,|\cos v|\le1`$, so its error is at most the sum of (block width) times $`(\varepsilon_p+\varepsilon_x)`$ over the blocks that meet the window. The program takes one more block and a factor $`1.01`$. The polar cap enters with total weight $`1+1+\int\cos v\,dv=4`$. The bounds of $`|D|`$, here and for $`Q`$, take $`u_1`$ on an interval that contains $`T`$ and $`T^0`$. On an observer cell $`F''`$ changes by at most $`\frac h2\sup|F'''|`$ from the nearest node.

*Interpolation in $`w`$.* The values are computed at $`w_i=i\,b_s^2/n`$ and interpolated linearly. $`|\partial_w^2g(b/t)|=G''/t^4\le\frac1{120t^4}`$ and $`|\partial_w^2(h/t^2)|=|G'''|/t^6\le\frac1{1008t^6}`$. So the interpolation error is at most $`\frac{dw^2}8`$ times the integrals of $`Y/(120T^4)`$ and $`Y/(1008T^6)`$. In the polar cap $`\int_T^{T^0}t^{-4}dt`$ and $`\int_T^{T^0}t^{-6}dt`$ are bounded through Lemma 1(a) again.
The interpolation in $`\ln e`$ is as before with $`C'|T_{zz}|+|C''|T_z^2`$. The upper bound of $`Q-lF_b'`$ is taken over the four corners in $`(e,w)`$, and then the two interpolation errors and the observer cell error are added.

The windows for $`b\in[b_1,b_2]`$ come from Section 5.5. There are 71 boxes in $`e`$ on this strip. For $`b\ge1.4`$ the same boxes satisfy $`\Delta\le23^\circ`$ as in Section 5.5 with $`b_0=1.4`$.

*Continuity.* On the compact interval $`[0.44,1.5]`$ at $`b=0`$ the two critical points are unique and nondegenerate and depend continuously on $`e`$. So $`\Delta(\cdot,0)`$ is continuous there.

## 9. The lower bar

At $`e=\frac34`$, $`b=0`$ the bounds of Section 5.3 with $`N=3600`$ and 400 latitude steps give $`F_0'\gt 0`$ on the cells up to $`26.5^\circ`$ and $`F_0'\lt 0`$ from $`26.6^\circ`$ to $`180^\circ+49.6^\circ`$, and $`F_0'\gt 0`$ again from $`180^\circ+49.7^\circ`$. The signs hold on closed cells, so the maximum points lie in the open interval $`(26.5^\circ,26.6^\circ)`$ and the minimum points in $`180^\circ+(49.6^\circ,49.7^\circ)`$ (Lemma 10 without its last sentence). So $`\Delta(\frac34,0)\gt 49.6^\circ-26.6^\circ=23.0^\circ`$. The node angles are multiples of $`0.1^\circ`$, so this comparison is exact.

## 10. Rounding, and what the program does

*Rounding.* The program works in double precision with explicit allowances, not with directed rounding. Let $`u=2^{-53}`$. We assume the standard model: the operations $`+,-,\times,/,\sqrt{\ }`$ have relative error at most $`u`$, and the library functions exp, expm1, tanh, sin, cos, log and power have relative error at most $`8u`$. (The second part is an assumption on the installed library.)

(i) Kernel functions. $`g(b/T)/g(b/k)`$ is computed as $`e^{b/k-b/T}(\zeta(b/T)/\zeta(b/k))^2`$ with $`\zeta(z)=z/(1-e^{-z})`$. $`\zeta`$ has relative condition number at most 1, so each $`\zeta`$ has relative error at most $`12u`$ and the squared ratio at most $`60u`$. The exponent has absolute error at most $`2u(\frac bk+\frac bT)`$, so the total relative error is at most $`2u(\frac bk+\frac bT)+100u`$.
In the certificate $`\frac bk\le3300`$. If $`\frac bT\gt \frac bk+745`$ the result underflows and is negligible. Otherwise the error is at most $`2u\cdot7345+100u\lt 1.7\cdot10^{-12}`$. The same holds for $`B_b(T)/g(b/k)`$. If $`\frac bk-\frac bT\gt 709`$ the result overflows, the bounds become infinite or undefined, and every test that uses them is false. This can only make the program reject.
$`z\coth\frac z2-2`$ is computed from its Taylor series for $`z\lt \frac12`$ (terms up to $`z^{14}`$, next term below $`10^{-15}`$ of the sum), so there is no cancellation. The smallest positive value of $`b`$ in the certificate is $`0.1039`$. The kernels $`q_b`$ and $`h`$ occur only for $`b\le1.4`$. $`q_b`$ is a power series for $`b/T\le1`$. For $`b/T\gt 1`$ it is a sum of three terms of size at most $`1`$ whose total is at least $`0.16`$, so its relative error is below $`10^{-13}`$.
As a test, `src/selftest.py` compares all kernels with 50 digit arithmetic on random and extreme arguments. The largest relative error is $`8\cdot10^{-13}`$. As a test of robustness, `src/test_allowances.py` repeats the checks of Claims 1 to 5 with every allowance $`10^{-11}`$ and $`10^{-12}`$ of the program multiplied by 100. They all pass, so the result does not depend on the exact size of the allowances.
(ii) Window sums of $`F'`$, $`Q`$, $`F''`$. Every value is a sum of at most $`2211`$ terms along any summation path (at most 410 latitudes, then at most 1801 angles), so with (i) the error is below $`2.1\cdot10^{-12}`$ of the sum of absolute values. The allowance is $`10^{-11}`$ of this sum.
(iii) Window sums of $`W`$ are direct sums of at most $`900`$ nonzero products with weights of total $`1`$. The matrix form adds zeros, at most $`3600`$ terms in all, so the error is below $`3600\,u\max W_h\lt 5\cdot10^{-13}\max W_h`$. The allowance is $`10^{-12}\max W_h`$. (iv) Solver. The allowance $`10^{-12}(1+\mu)`$ is added to $`L`$. It covers the following. Let $`P`$ be the Hermite polynomial of the stored nodal values and stored slopes. The stored slopes $`S=\mu(\sin x_i-P_i^4)`$ have error at most $`20u\mu`$, so $`R`$ is not exactly zero at the nodes. This adds at most $`20u\mu\cdot\pi`$ to $`\int|R|`$.
The coefficient $`c_3=(S_i+S_{i+1}-2d)/h^2`$ with $`d=(P_{i+1}-P_i)/h`$ is a difference of nearly equal numbers. By the assertion of Section 5.1, $`|P_{i+1}-P_i|\le hM_1\lt \min(P_i,P_{i+1})`$, so the two values differ by a factor below $`2`$ and their difference is computed without error. Since $`|\tau'|\le\mu`$ and the nodal errors are far below $`h\mu`$, $`|d|\le1.01\mu`$, and $`|S_i|\le1.01\mu`$. Counting each operation,
the errors are at most $`4u\mu`$ for $`d`$, $`80u\mu/h^2`$ for $`c_3`$ and $`120u\mu/h`$ for $`c_2=(3d-2S_i-S_{i+1})/h`$. So the errors at the midpoint are at most $`480u\mu/h^2`$ for $`P'''`$, $`480u\mu/h`$ for $`P''`$, $`300u\mu`$ for $`P'`$ and $`150u\mu h`$ for $`P`$ (each up to a rounding of the final sums of the same or smaller order, which is included in the total below).
In $`L`$ the quantity $`R''=P'''+\mu\sin x+\mu(12P^2P'^2+4P^3P'')`$ has total weight $`\pi\frac{h^2}8`$. In all uses $`\mu h\le0.18`$. The four contributions are therefore at most $`189u\mu`$ (from $`P'''`$), $`\frac\pi8\cdot4\cdot480\,u\mu(\mu h)\le136u\mu`$ (from $`P''`$), $`\frac\pi8\cdot24\cdot1.02\cdot300\,u\mu(\mu h)^2\le94u\mu`$ (from $`P'`$) and at most $`40u\mu`$ (from $`P`$).
The night formula and the closure term have error at most $`40u`$. The total is below $`1000u(1+\mu)\lt 1.2\cdot10^{-13}(1+\mu)`$, less than an eighth of the allowance. Rounding in the sum of the positive terms of $`L`$ is covered by a factor $`1.0001`$.
 (v) Each step of Section 6 has the allowance $`10^{-11}`$.
(vi) Level sums and losses. The logarithms of the weights are at most $`3700`$ in size, so the weights have relative error below $`5\cdot10^{-12}`$. The losses carry factors $`1\pm10^{-9}`$ and, where a tail is a difference of two partial sums, an extra $`10^{-12}`$ of the full sums. The level sums of Sections 6 and 7 carry an allowance of $`10^{-11}`$ of the sum of absolute values. Error terms carry the factor $`1+10^{-9}`$ or larger.

*Claims and program.* `verify.py` checks, in this order: Claim 1 (Section 9), Claim 2 (Section 6 and the table of Section 5.6), Claim 3 (Section 5 on 288 boxes, and that the boxes cover $`[0.03,150]`$ without a gap), Claim 4 (Section 8 on the 71 strip boxes, and that they cover $`[0.44,1.5]`$ without a gap), Claim 5 (Section 7). Claim 6 says that all five hold and that three wrong inputs are rejected.
Lemmas 1 to 11, the reduction in Section 0 and the validity of each bound in Sections 5 to 8 rest on this text.

*Conclusion.* Claims 2, 3 and 5 give item 2 of the theorem. Claim 1 gives item 1. Claim 4 gives item 3. By Section 0 the theorem is proved. $`\square`$
