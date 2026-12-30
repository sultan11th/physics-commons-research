# Proof

Angles are written in degrees when a number is given and in radians inside formulas and derivatives.

## Statement

For $`\sqrt{1-\sqrt3/2}\lt d\lt 1/\sqrt2`$ put $`R=\arccos(1-d^2)`$, so $`30^\circ\lt R\lt 60^\circ`$. For $`0\lt t\le90^\circ`$ put $`H=R+t`$ and

- $`A=90^\circ-\psi`$ with $`\cos\psi=\sqrt3\cot H`$, and $`\beta=2\arcsin\big(\tfrac{\sqrt3}{2\sin H}\big)`$,
- $`\cos\delta=\cos t/\sin H`$, $`\cos\varepsilon=-\cot t\cot H`$, $`\cos\eta=\cos H/\sin t`$ (all in $`[0,\pi]`$),
- $`a=\tfrac{2\pi}3-\beta\cos t+2A\cos R`$, $`\quad e=\pi-\eta-\varepsilon\cos t-\delta\cos R`$, $`\quad D=2\pi(1-\cos t)`$, $`\quad c_0=2\pi\cos R-\tfrac{4\pi}3`$.

The angle $`\varepsilon`$ is called `pe` in the program. Three patterns of loops are used.

| pattern | area condition | length | contact angle $`\alpha`$ |
|---|---|---|---|
| SS | $`f_{SS}=a+2e+c_0=0`$ | $`(2\varepsilon+\beta)\sin t+\alpha\sin R`$ | $`2\pi+2A-2\delta`$ |
| SL | $`f_{SL}=a+D+c_0=0`$, $`\delta\le A`$ | $`(2\pi+\beta)\sin t+\alpha\sin R`$ | $`2\pi+2A`$ |
| aba | $`f_{aba}=2a+2e+c_0=0`$, $`\delta\le A`$ | $`(2\varepsilon+2\beta)\sin t+\alpha\sin R`$ | $`2\pi+4A-2\delta`$ |

**Theorem 1.** Let $`30^\circ\lt R\lt 60^\circ`$ and let $`F(R)`$ be the length of the shortest shape loop, so $`I(d)=F(R)^2/8`$.

1. The minimizing shape loop is unique up to rotation by $`120^\circ`$, reflection in the vertical symmetry planes, and time reversal. It has pattern SS for $`R\le R_1`$, SL for $`R_1\le R\le R_2`$ and aba for $`R\ge R_2`$, with $`R_1\in(57.083731,57.083732)`$ and $`R_2\in(58.085050,58.085051)`$. In each case $`t`$ is the only root of the area condition.
2. $`F`$ is continuously differentiable on $`(30^\circ,60^\circ)`$ with $`F'(R)=\alpha(\cos R+\sin R\cot t)\gt 0`$. Hence $`I`$ is continuously differentiable on the whole open interval, with $`I'(d)=F\,F'(R)\,d/(2\sin R)`$. **The answer to the question is yes.**
3. $`F`$ is real analytic on each of the three open pieces. $`F''`$ has a jump at $`R_1`$ and at $`R_2`$. So $`I`$ is not $`C^2`$ at $`d_1\in(0.675712,0.675713)`$ and $`d_2\in(0.686542,0.686543)`$.

The proof is computer assisted. The program `verify.py` supplies Proposition 1 (exclusion of all other patterns) and the few inequalities named (V1) to (V5). Everything else is proved below. Its interval arithmetic assumes that the library values of sin, cos, arcsin and arccos have an absolute error below $`10^{-13}`$. The largest error seen against 50-digit values is below $`4\cdot10^{-16}`$.

Sections 1 to 3 follow the structure of the note of Zhang and Cui (see `sources.md`). Their contact analysis is written for $`R\gt 60^\circ`$, so all steps are proved again here for $`R\lt 60^\circ`$. Their Theorem 4 (slope formula) is not needed as an input. Part 2 is derived directly.

## 1. Reduction to the sphere

**Lemma 1.** $`I(d)=F(R)^2/8`$, where $`F(R)`$ is the minimum length of loops on the unit sphere from $`P=(0,0,1)`$ to $`P`$ that avoid three open caps of radius $`R`$ about equatorial points $`n_0,n_1,n_2`$ at mutual distance $`120^\circ`$ and have signed area $`2\pi`$ modulo $`4\pi`$. The minimum is attained. $`F`$ is nondecreasing in $`R`$.

*Proof.* Put $`U=(z_1-z_2)/\sqrt2`$, $`V=(z_1+z_2-2z_3)/\sqrt6`$ and $`w=(U,V)`$. Then $`|w|=1`$, $`\sum|z_j'|^2=|w'|^2`$, and $`\sum\bar z_jz_j'=\bar w\cdot w'`$. Its real part vanishes since $`|w|=1`$ and its imaginary part vanishes by the momentum condition. So $`w`$ is a horizontal curve of the Hopf fibration. The Hopf image $`x=(|U|^2-|V|^2,2\mathrm{Re}\,\bar UV,2\mathrm{Im}\,\bar UV)`$ satisfies $`|x'|=2|w'|`$. Also $`|z_1-z_2|^2=2|U|^2=1+x_1=1-n\cdot x`$ with $`n=(-1,0,0)`$. The other two separations follow by the cyclic symmetry, with $`n`$ turned by $`120^\circ`$ about the third axis. The condition $`|z_i-z_j|\ge d`$ is $`n\cdot x\le1-d^2=\cos R`$. The start is the equilateral triangle, whose image is $`P`$. The holonomy of a shape loop is a phase equal to half its signed area, up to a global sign convention. The end condition is phase $`-1`$, that is area $`2\pi`$ modulo $`4\pi`$, and this set is invariant under change of sign. Conversely each admissible loop lifts uniquely to a horizontal curve from the given start. The action is $`\frac18\int|x'|^2\ge\ell^2/8`$ with equality at constant speed.

Existence. Admissible loops exist, for example a small circle through $`P`$ of radius $`s`$ followed $`m`$ times with $`m(1-\cos s)=1`$. A minimizing sequence at constant speed has a weakly convergent subsequence in $`H^1`$, which converges uniformly. The limit avoids the open caps. The area is modulo $`4\pi`$ the integral of a smooth one-form on the sphere without a cap centre, and such an integral is continuous under this convergence. Length is lower semicontinuous. If $`R`$ grows, fewer loops are admissible, so $`F`$ is nondecreasing. $`\square`$

**Area rule.** The area modulo $`4\pi`$ is twice a holonomy phase. It is additive under concatenation of loops, and retraced segments cancel. A geodesic triangle with sides less than $`\pi`$ has area plus or minus its angle excess, with plus for counterclockwise order. A closed sector (centre, along a radius to a circle of radius $`s`$, counterclockwise by the angle $`\theta\geq0`$, back to the centre) has area $`\theta(1-\cos s)`$.

## 2. Structure of minimizers

From here $`30^\circ\lt R\lt 60^\circ`$. The closed caps are pairwise disjoint and do not contain $`P`$. Let $`\gamma`$ be a minimizer with unit speed $`v`$, and $`Jv=x\times v`$ (left normal).

**Lemma 2.** $`\gamma`$ is $`C^1`$. There is one number $`\lambda`$ with $`\nabla_sv=\lambda Jv`$ on every free interval (a component of the set of times off the caps). At contact times $`v`$ is tangent to the cap.

*Proof.* $`\gamma`$ is free near its start. For a field $`Z=\zeta Jv`$ with a bump $`\zeta`$ on a free interval the area derivative is $`\mp\int\zeta\,ds\neq0`$. Let $`V`$ be any variation that stays admissible for small $`\epsilon\ge0`$. Add $`\kappa(\epsilon)Z`$ with $`\kappa`$ chosen by the implicit function theorem so that the area stays fixed. The new curve is admissible, so $`\delta L(V)-\lambda\,\delta T(V)\ge0`$ with $`\lambda=\delta L(Z)/\delta T(Z)`$. For two-sided $`V`$ equality holds, so $`\lambda`$ does not depend on the choice of $`Z`$. This gives the equation on free intervals.

Near a contact with one cap use polar coordinates $`(r,\phi)`$ about its centre, metric $`dr^2+\sin^2r\,d\phi^2`$, constraint $`r\ge R`$. Variations $`\phi+\epsilon\xi`$ are two-sided. They show that $`\sin^2 r\,\phi'`$ has a bounded weak derivative, so $`\phi'`$ is continuous. Variations $`r+\epsilon\zeta`$ with $`\zeta\ge0`$ are admissible. They give $`-r''+g=\mu`$ with $`g`$ bounded and $`\mu`$ a nonnegative measure, supported at contact times. So $`r'`$ has one-sided limits and each jump of $`r'`$ is $`-\mu(\{s\})\le0`$. At a contact time $`r`$ is minimal, so $`r'(s-)\le0\le r'(s+)`$. Hence there is no jump and $`r'(s)=0`$. $`\square`$

Reversing time changes the sign of $`\lambda`$ and preserves all conditions. Choose the direction so that $`\lambda\ge0`$ and write $`\lambda=\cot t`$ with $`0\lt t\le90^\circ`$. On a free interval the point $`c=\cos t\,x+\sin t\,Jv`$ is constant. So every free interval is a counterclockwise arc on a circle of radius $`t`$, with the same $`t`$ for all of them. Its angle about $`c`$ is called the angle of the arc.

**Lemma 3.** No free arc has angle above $`2\pi`$, and at most one free arc has angle above $`\pi`$.

*Proof.* In coordinates (arclength $`s`$, left normal displacement $`h`$) the metric is $`dh^2+(\cos h-\lambda\sin h)^2ds^2`$. A displacement $`h(s)`$ with compact support in the free intervals changes $`L-\lambda T`$ by $`\frac12\int(h_s^2-(1+\lambda^2)h^2)\,ds`$ up to higher order, because the length factor is $`1-\lambda h-h^2/2`$ and the area changes by $`-\int(h-\lambda h^2/2)\,ds`$. If $`\int h\,ds=0`$, a second-order correction by a bump field keeps the area fixed. It does not change the second-order term of $`L-\lambda T`$, since the first variation vanishes on free intervals. So minimality gives, in the angle $`u=s/\sin t`$, $`\sum\int(h_u^2-h^2)du\ge0`$ whenever $`\sum\int h\,du=0`$, for Lipschitz $`h`$ that vanish at the ends of the arcs. Suppose two disjoint free pieces have angles $`\ell_1,\ell_2\gt \pi`$. Take $`h=\kappa_i\sin(\pi u/\ell_i)`$ on them with total integral zero and $`(\kappa_1,\kappa_2)\ne0`$. The form equals $`\sum\kappa_i^2\frac{\ell_i}2(\pi^2/\ell_i^2-1)\lt 0`$, a contradiction. One arc of angle above $`2\pi`$ contains two such pieces. $`\square`$

**Types of contact.** At a contact next to a free arc the circle is tangent to the cap. If the cap lies on the right, the point $`x`$ is between $`c`$ and $`n_i`$, so $`\mathrm{dist}(c,n_i)=R+t=H`$. Call this type A (away). The travel on the cap is then clockwise about $`n_i`$. If the cap lies on the left, the arc stays outside the open cap only if $`t\ge R`$, and $`t=R`$ would make the arc part of the cap boundary. So $`t\gt R`$ and $`\mathrm{dist}(c,n_i)=t-R=:h`$. Call this type T (toward). The travel is then counterclockwise. The type is constant on a contact interval because $`v`$ is continuous.

**Lemma 4.** (a) $`\gamma`$ touches a cap. (b) A free arc from a cap to the same cap is a full circle, and there is at most one. (c) There are finitely many free arcs and contact intervals. (d) No free arc joins two T contacts. (e) If a T contact occurs, then $`t\ge60^\circ`$. (f) $`t\ge(90^\circ-R)/2`$. (g) An arc from A to A on different caps has $`60^\circ\le H\le120^\circ`$.

*Proof.* (a) Otherwise $`\gamma`$ is one arc from $`P`$ to $`P`$, so by Lemma 3 a full circle, with area $`2\pi(1-\cos t)`$. This is $`2\pi`$ modulo $`4\pi`$ only for $`t=90^\circ`$. That is a great circle through $`P`$, which meets the equator in two antipodal points. A point of the equator outside the open caps has distance at most $`60^\circ-R\lt 30^\circ`$ from one of the points $`-n_k`$. Its antipode has distance less than $`30^\circ\lt R`$ from $`n_k`$ and lies in an open cap. (b) A circle that is tangent to a cap boundary and different from it meets it once. So the angle is a multiple of $`2\pi`$, and Lemma 3 applies. (c) Arcs between different caps have length at least $`120^\circ-2R\gt 0`$. With (b) this bounds the number of free intervals, so the contact set is a finite union of closed intervals or points. (d) The triangle inequality would give $`120^\circ\le2(t-R)`$, but $`t-R\lt 60^\circ`$. (e) Every contact interval has a free arc on both sides. Skip a full circle if there is one. The next arc goes to $`P`$ or to an A contact on another cap. In the first case $`90^\circ\le t+h=2t-R`$ and $`t\ge(90^\circ+R)/2\gt 60^\circ`$. In the second case $`120^\circ\le h+H=2t`$. (f) The first arc goes from $`P`$ to a contact. For type A, $`90^\circ\le t+H`$. For type T use (e). (g) $`120^\circ\le2H`$, and the perimeter bound gives $`2H+120^\circ\le360^\circ`$. $`\square`$

## 3. Finite list of formulas

Position on the boundary of the cap $`i`$ is measured by the angle $`u`$ at $`n_i`$ from north toward east. Caps are numbered eastward. In this orientation A travel increases $`u`$ and T travel decreases $`u`$. For type A the centre $`c`$ lies in the direction $`u`$ of the contact point, for type T in the direction $`u+\pi`$.

**Lemma 5 (angles).** The triangle $`(n_i,c,n_j)`$ with sides $`H,H,120^\circ`$ has angle $`\psi`$ at $`n_i`$ and $`n_j`$, angle $`\beta`$ at $`c`$ and excess $`E=2\psi+\beta-\pi`$. The triangle $`(P,c,n_i)`$ with $`\mathrm{dist}(c,n_i)=H`$ has angle $`\varepsilon`$ at $`c`$, $`\delta`$ at $`n_i`$, $`\eta`$ at $`P`$ and excess $`E_e=\varepsilon+\delta+\eta-\pi`$. For an arc between A on cap $`i`$ and T on cap $`j`$ the triangle has $`\mathrm{dist}(c,n_i)=H`$, $`\mathrm{dist}(c,n_j)=h`$, angles $`\nu`$ at $`n_i`$, $`\mu`$ at $`n_j`$, $`\chi`$ at $`c`$ and excess $`E_T=\chi+\mu+\nu-\pi`$, with

```math
\cos\chi=\frac{-\frac12-\cos h\cos H}{\sin h\sin H},\quad \cos\mu=\frac{\cos H+\frac12\cos h}{\frac{\sqrt3}2\sin h},\quad \cos\nu=\frac{\cos h+\frac12\cos H}{\frac{\sqrt3}2\sin H}.
```

For an end arc at a T contact the angles are $`\cos\delta'=\cos t/\sin h`$, $`\cos\varepsilon'=-\cot t\cot h`$, $`\cos\eta'=\cos h/\sin t`$, with excess $`E'_e=\varepsilon'+\delta'+\eta'-\pi`$. Moreover $`0\le E_T\le2\arcsin(\sqrt3\tan\frac h2)`$ when $`\sqrt3\tan\frac h2\lt 1`$.

*Proof.* These are the spherical cosine rules with the sides $`90^\circ`$ (from $`P`$ to $`n_i`$), $`120^\circ`$, $`t`$, $`H`$, $`h`$. For $`\psi`$ and $`\beta`$ use the right triangles cut off by the midpoint of $`n_in_j`$: $`\cos\psi=\tan60^\circ\cot H`$ and $`\sin(\beta/2)=\sin60^\circ/\sin H`$. For the last bound put $`\tau=\tan\frac h2\tan60^\circ`$. The excess formula for two sides and the included angle is $`\tan\frac{E_T}2=\tau\sin\mu/(1+\tau\cos\mu)`$. The right side is the tangent of the argument of $`1+\tau e^{i\mu}`$, which is at most $`\arcsin\tau`$. $`\square`$

**Lemma 6 (arc table).** The free arcs of a minimizer, apart from full circles, are the following. In the third and fourth column $`u`$ is taken modulo $`2\pi`$. N or S says whether $`c`$ is north or south of the equator. Each long arc has the angle $`2\pi`$ minus that of the short arc.

| arc | angle | leaves at $`u`$ | arrives at $`u`$ | area term |
|---|---|---|---|---|
| P$`\to`$ A, short | $`\varepsilon`$ | | $`\delta`$ | $`-E_e`$ |
| P$`\to`$ A, long | $`2\pi-\varepsilon`$ | | $`-\delta`$ | $`+E_e`$ |
| A $`\to P`$, short | $`\varepsilon`$ | $`-\delta`$ | | $`-E_e`$ |
| A $`\to P`$, long | $`2\pi-\varepsilon`$ | $`\delta`$ | | $`+E_e`$ |
| P$`\to`$ T, short | $`\varepsilon'`$ | | $`\pi+\delta'`$ | $`-E'_e`$ |
| P$`\to`$ T, long | $`2\pi-\varepsilon'`$ | | $`\pi-\delta'`$ | $`+E'_e`$ |
| T $`\to P`$, short | $`\varepsilon'`$ | $`\pi-\delta'`$ | | $`-E'_e`$ |
| T $`\to P`$, long | $`2\pi-\varepsilon'`$ | $`\pi+\delta'`$ | | $`+E'_e`$ |
| `n`: A$`(i)\to`$ A$`(i+1)`$, N | $`\beta`$ | $`\pi/2-\psi`$ | $`-(\pi/2-\psi)`$ | $`2\pi/3-E`$ |
| `S`: A$`(i)\to`$ A$`(i+1)`$, S | $`2\pi-\beta`$ | $`\pi/2+\psi`$ | $`-(\pi/2+\psi)`$ | $`2\pi/3+E`$ |
| `s`: A$`(i+1)\to`$ A$`(i)`$, S | $`\beta`$ | $`-(\pi/2+\psi)`$ | $`\pi/2+\psi`$ | $`-2\pi/3-E`$ |
| `N`: A$`(i+1)\to`$ A$`(i)`$, N | $`2\pi-\beta`$ | $`-(\pi/2-\psi)`$ | $`\pi/2-\psi`$ | $`-2\pi/3+E`$ |
| `n+`: A$`(i)\to`$ T$`(i+1)`$, N | $`\chi`$ | $`\pi/2-\nu`$ | $`\pi/2+\mu`$ | $`2\pi/3-E_T`$ |
| `s+`: A$`(i)\to`$ T$`(i+1)`$, S | $`2\pi-\chi`$ | $`\pi/2+\nu`$ | $`\pi/2-\mu`$ | $`2\pi/3+E_T`$ |
| `s-`: A$`(i+1)\to`$ T$`(i)`$, S | $`\chi`$ | $`-(\pi/2+\nu)`$ | $`-(\pi/2-\mu)`$ | $`-2\pi/3-E_T`$ |
| `n-`: A$`(i+1)\to`$ T$`(i)`$, N | $`2\pi-\chi`$ | $`-(\pi/2-\nu)`$ | $`-(\pi/2+\mu)`$ | $`-2\pi/3+E_T`$ |
| `n+`: T$`(i)\to`$ A$`(i+1)`$, N | $`\chi`$ | $`-(\pi/2+\mu)`$ | $`-(\pi/2-\nu)`$ | $`2\pi/3-E_T`$ |
| `s+`: T$`(i)\to`$ A$`(i+1)`$, S | $`2\pi-\chi`$ | $`-(\pi/2-\mu)`$ | $`-(\pi/2+\nu)`$ | $`2\pi/3+E_T`$ |
| `s-`: T$`(i+1)\to`$ A$`(i)`$, S | $`\chi`$ | $`\pi/2-\mu`$ | $`\pi/2+\nu`$ | $`-2\pi/3-E_T`$ |
| `n-`: T$`(i+1)\to`$ A$`(i)`$, N | $`2\pi-\chi`$ | $`\pi/2+\mu`$ | $`\pi/2-\nu`$ | $`-2\pi/3+E_T`$ |

The code names are those of the table `ARC` of the program, and the end arcs are its tables `ENT` and `EXI`. For a loop with arc angles $`\theta`$ and travel angles $`a\ge0`$

```math
L=\sin t\sum\theta+\sin R\sum a,\qquad T\equiv(1-\cos t)\sum\theta-(1-\cos R)\Big(\sum_{A}a-\sum_{T}a\Big)+\sum(\text{area terms})\pmod{4\pi}.
```

Each travel angle is (departure minus arrival) for A, or (arrival minus departure) for T, plus $`2\pi k`$ with an integer $`k`$, and it is nonnegative. A full circle adds $`2\pi\sin t`$ to $`L`$ and $`2\pi(1-\cos t)`$ to $`T`$. A travel of the form $`2\mu-2\pi`$ is impossible, and one of the form $`-2\nu`$ is impossible for $`t\gt 60^\circ`$.

*Proof.* Seen from $`c`$, the direction of a contact point is the direction of the cap centre for both types. For $`c`$ north of the equator $`c\cdot(n_i\times n_{i+1})\gt 0`$, so the counterclockwise angle at $`c`$ from $`n_i`$ to $`n_{i+1}`$ is the triangle angle. For $`c`$ south it is $`2\pi`$ minus this angle. The positions follow from the triangle angles at the cap centres, since $`n_{i+1}`$ lies due east ($`u=\pi/2`$) of $`n_i`$ and $`n_i`$ due west ($`u=-\pi/2`$) of $`n_{i+1}`$. This gives the rows from cap $`i`$ to cap $`i+1`$. For example in row `n+` from A to T the centre lies north of the line of cap centres, at the angle $`\nu`$ from due east at $`n_i`$, so the contact is at $`\pi/2-\nu`$. At $`n_{i+1}`$ it lies at $`-\pi/2+\mu`$, and the T contact is opposite, at $`\pi/2+\mu`$.

The rows from cap $`i+1`$ to cap $`i`$ follow from those from $`i`$ to $`i+1`$ by reflection in the equator together with time reversal. A reflection turns counterclockwise arcs into clockwise ones and reversal turns them back, so the pair maps free arcs to free arcs with the same angle and keeps the types A and T. It exchanges N and S and the two ends of the arc, and it sends the position $`u`$ to $`\pi-u`$. The signed area of the triangle $`(n_i,c,n_j)`$ is kept, and the triangle with vertex $`P`$ is now $`(P,n_{i+1},n_i)`$, with area $`-2\pi/3`$. For example `n` becomes `s`: it leaves cap $`i+1`$ at $`\pi+(\pi/2-\psi)\equiv-(\pi/2+\psi)`$ and arrives on cap $`i`$ at $`\pi/2+\psi`$. In the same way `S` becomes `N`, and the rows `n+`, `s+` from A to T become the rows `s-`, `n-` from T to A. Reflection in the vertical plane halfway between the caps $`i`$ and $`i+1`$, together with reversal, sends $`u`$ to $`-u`$ and exchanges the two caps and the two ends. It maps the rows `n` and `S` to themselves. It maps `n+`, `s+` from A to T to `n+`, `s+` from T to A, and likewise `s-`, `n-` from T to A to `s-`, `n-` from A to T. So all rows are obtained. For the first arc with $`c`$ east of the meridian of $`n_i`$, the counterclockwise angle at $`c`$ from $`P`$ to $`n_i`$ is $`\varepsilon`$. For $`c`$ west it is $`2\pi-\varepsilon`$. Exits are the mirror images. On the equator or in line with a side the two versions coincide by continuity.

For the area insert at every contact point the geodesic from $`c`$ to $`n_i`$, which passes through the contact point (type A) or contains the contact point on its extension beyond $`n_i`$ (type T). By the area rule the loop splits into sectors about the centres $`c`$, sectors about the $`n_i`$, and the closed geodesic polygon $`P,c_1,n_{i_1},c_2,n_{i_2},\dots,P`$. The polygon splits into the triangles $`(P,n_i,n_j)`$, with area $`\pm2\pi/3`$ (angles $`120^\circ,90^\circ,90^\circ`$), the triangles $`(n_i,c,n_j)`$, and the two end triangles. The signs are read off from the orientation. For example $`n_i\to c\to n_{i+1}\to n_i`$ with $`c`$ north is clockwise.

The angle $`\mu`$ equals $`\pi`$ only if $`n_j`$ lies on the segment from $`n_i`$ to $`c`$, that is $`H=h+120^\circ`$, so $`R=60^\circ`$. The angle $`\nu`$ is zero only if $`H=h+120^\circ`$ or $`h+H=120^\circ`$, so $`R=60^\circ`$ or $`t=60^\circ`$. $`\square`$

The program names a pattern by its arcs. For example `PsA.1sA.1sP` is: short entry to A, travel with $`k=1`$, arc `s` to A, travel with $`k=1`$, short exit. At an end `s` and `l` mean short and long. Between A contacts a capital letter marks the long arc. For arcs with a T contact the sign says east or west. The suffix `+o` marks a full circle.

**The three chain patterns.** In all three the path goes from its first cap $`i+1`$ to the cap $`i`$ by the arc `s`, the short arc of angle $`\beta`$ with centre south of the equator.

- SS (`PsA.1sA.1sP`): short entry, `s`, short exit. The two travels are $`\pi+A-\delta`$ each.
- SL (`PsA.1sA.1lP`): short entry, `s`, long exit. The travels are $`\pi+A-\delta`$ and $`\pi+A+\delta`$. The mirror image is `PlA.1sA.1sP`.
- aba (`PsA.1sA.1nA.0sP`): short entry, `s`, then the short arc `n` with centre north of the equator back to cap $`i+1`$, short exit. The travels are $`\pi+A-\delta`$, $`\pi+2A`$ and $`A-\delta`$. The mirror image is `PsA.0nA.1sA.1sP`.

Mirror image means reflection in a vertical plane together with time reversal. The table gives the lengths and contact angles stated at the beginning, and $`f=T+2\pi`$. To see this, note that $`(1-\cos t)\beta+\frac{2\pi}3-E-(1-\cos R)2A=a`$, that $`(1-\cos t)\varepsilon-E_e+(1-\cos R)\delta=e`$, and that a long end arc gives $`(1-\cos t)(2\pi-\varepsilon)+E_e-(1-\cos R)\delta=D-e`$. The arc `s` contributes $`a-\frac{4\pi}3`$, and the remaining travel $`2\pi`$ contributes $`-2\pi(1-\cos R)`$. The sum of $`-\frac{4\pi}3-2\pi(1-\cos R)`$ and $`2\pi`$ is $`c_0`$.

**Lemma 7 (patterns that cannot occur).** Let $`30^\circ\lt R\lt 60^\circ`$.

(a) One contact, one short and one long end arc, and travel zero (`PsA.0lP`, `PlA.0sP`, `PsT.0lP`, `PlT.0sP`).

(b) A long exit from cap $`j`$ whose centre $`c`$ lies east, with $`t-R\lt \mathrm{dist}(c,n_{j+1})\lt t+R`$. For type A also when $`t-R\lt \mathrm{dist}(c,n_{j-1})\lt t+R`$. The mirror statements hold for long entries. Here

```math
\cos\mathrm{dist}(c,n_{j\pm1})=-\tfrac12\cos H\pm\tfrac{\sqrt3}2\sin H\sin\delta\quad(\text{type A}),
```

and for type T the same with $`h,\delta'`$ in place of $`H,\delta`$.

(c) SL with $`\delta\gt A`$ and $`t\lt 60^\circ`$.

*Proof.* (a) Both arcs have the same centre and their angles add to $`2\pi`$. The loop is a full circle through $`P`$, excluded in the proof of Lemma 4(a).

(b) The arc runs counterclockwise about $`c`$ from the direction of $`n_j`$ to the direction of $`P`$, by an angle $`2\pi-\varepsilon\ge\pi`$ (or $`2\pi-\varepsilon'\geq\pi`$). Since $`c\cdot(n_j\times n_{j+1})=\frac{\sqrt3}2\cos t\ge0`$, the direction of $`n_{j+1}`$ is at a counterclockwise angle in $`[0,\pi]`$ from that of $`n_j`$. So the arc contains the point of the circle in this direction. Its distance from $`n_{j+1}`$ is $`|\mathrm{dist}(c,n_{j+1})-t|\lt R`$. So it lies in the open cap. For $`n_{j-1}`$ and type A put $`\sin A=\sqrt3\cot H`$ (also when this is negative). Now $`\mathrm{dist}(c,n_{j-1})\lt H`$ means $`\sin A\lt -\sin\delta\le0`$. With $`c=\cos H\,n_j+\sin H(\cos\delta\,P+\sin\delta\,E_j)`$, where $`E_j=P\times n_j`$, one gets

```math
c\cdot(P\times n_{j-1})=\tfrac{\sqrt3}2\cos H-\tfrac12\sin H\sin\delta=\tfrac12\sin H(\sin A-\sin\delta)\lt 0. \tag{1}
```

So the direction of $`n_{j-1}`$ is at a counterclockwise angle in $`(\pi,2\pi)`$ from that of $`P`$. The direction of $`n_j`$ is at the angle $`\varepsilon`$ from that of $`P`$. So from $`n_j`$ to $`n_{j-1}`$ the angle is in $`(\pi-\varepsilon,2\pi-\varepsilon)`$, which the arc covers. As before the arc enters the open cap.

(c) $`\delta\gt A`$ means $`\sin\delta\gt \sqrt3\cot H`$, that is $`\mathrm{dist}(c,n_{j+1})\lt H`$. If this distance were at most $`t-R`$, then $`120^\circ\le(t-R)+(t+R)=2t`$. So for $`t\lt 60^\circ`$ part (b) applies. $`\square`$

## 4. The three chain patterns

**Lemma 8 (derivatives).** Let $`q=\sqrt{\sin^2H-3/4}\gt 0`$ and $`\rho=\sqrt{\sin^2H-\cos^2t}=\sin H\sin\delta\gt 0`$. With $`p=\beta\sin t+2A\sin R`$ and $`b=\varepsilon\sin t-\delta\sin R`$,

```math
a_t=\sin t\Big(\beta-2\tan\frac\beta2\Big),\quad p_t=\cot t\,a_t,\quad e_t=\sin t\Big(\varepsilon-2\tan\frac\varepsilon2\Big),\quad b_t=\cot t\,e_t,
```

```math
a_R=-\frac{\sqrt3\sin t}q-2A\sin R,\qquad e_R=\delta\sin R-\frac{\sin t\cos R}\rho,
```

```math
p_R-\cot t\,a_R=2A\,\sigma,\qquad b_R-\cot t\,e_R=-\delta\,\sigma,\qquad \sigma:=\cos R+\sin R\cot t.
```

*Proof.* From the definitions $`\cos\frac\beta2=q/\sin H`$ and $`\sin\psi=2q/\sin H`$. Hence $`\beta_t=\beta_R=-\sqrt3\cos H/(q\sin H)`$, $`A_t=A_R=-\sqrt3/(2q\sin H)`$ and $`2\tan\frac\beta2=\sqrt3/q`$. With $`R=H-t`$ one has $`\cos H\sin t+\sin R=\sin H\cos t`$ and $`\cos R-\cos H\cos t=\sin H\sin t`$. So $`p_t=\beta\cos t-\frac{\sqrt3}{q\sin H}(\cos H\sin t+\sin R)=\cos t(\beta-\sqrt3/q)`$ and $`a_t=\beta\sin t+\frac{\sqrt3}{q\sin H}(\cos H\cos t-\cos R)=\sin t(\beta-\sqrt3/q)`$. In the same way $`a_R=\frac{\sqrt3}{q\sin H}(\cos H\cos t-\cos R)-2A\sin R`$, as stated, and $`p_R=-\frac{\sqrt3}{q\sin H}(\cos H\sin t+\sin R)+2A\cos R=-\sqrt3\cos t/q+2A\cos R`$. This gives the first relation of the last line.

For the end arcs $`\sin t\sin H\sin\varepsilon=\sqrt{\sin^2t\sin^2H-\cos^2t\cos^2H}=\rho`$ and $`\sin t\sin\eta=\sqrt{\sin^2t-\cos^2H}=\rho`$. Differentiation of the cosines gives

```math
\delta_t=\frac{\cos R}{\rho\sin H},\ \ \varepsilon_t=-\frac{\sin(H+t)\cos R}{\rho\sin t\sin H},\ \ \delta_R=\frac{\cos t\cos H}{\rho\sin H},\ \ \varepsilon_R=-\frac{\cos t}{\rho\sin H},\ \ \eta_R=\frac{\sin H}\rho.
```

Since $`\sin(H+t)+\sin R=2\sin H\cos t`$, one gets $`b_t=\cos t(\varepsilon-2\cos R/\rho)`$. Since $`\cos R=\sin t\sin H(1-\cos\varepsilon)`$, one gets $`\cos R/\rho=(1-\cos\varepsilon)/\sin\varepsilon=\tan\frac\varepsilon2`$. For $`e_t`$ use $`\eta_t`$ from $`\sin t\cos\eta=\cos H`$: $`\eta_t=(\sin H+\cos t\cos\eta)/\rho=(\sin H\sin t+\cos H\cos t)/(\rho\sin t)=\cos R/(\rho\sin t)`$. Then

```math
e_t=\varepsilon\sin t-\frac{\cos R}{\rho}\Big(\frac1{\sin t}-\frac{\sin(H+t)\cos t}{\sin t\sin H}+\frac{\cos R}{\sin H}\Big).
```

The bracket times $`\sin t\sin H`$ is $`\sin H-\sin(H+t)\cos t+\cos(H-t)\sin t`$. Here $`\sin(H+t)\cos t=\sin H\cos^2t+\cos H\sin t\cos t`$ and $`\cos(H-t)\sin t=\cos H\cos t\sin t+\sin H\sin^2t`$, so it equals $`2\sin H\sin^2t`$. So the bracket is $`2\sin t`$ and $`e_t=\sin t(\varepsilon-2\cos R/\rho)`$.
For $`e_R`$: $`-\eta_R-\varepsilon_R\cos t-\delta_R\cos R=-[\sin^2H-\cos^2t+\cos R\cos t\cos H]/(\rho\sin H)`$, and with $`\cos R=\cos t\cos H+\sin t\sin H`$ the bracket is $`\sin H\sin t\cos R`$. For $`b_R`$: $`\varepsilon_R\sin t-\delta_R\sin R=-\cos t(\sin t+\cos H\sin R)/(\rho\sin H)=-\cos t\cos R/\rho`$, because $`\sin t=\sin H\cos R-\cos H\sin R`$. So $`b_R=-\cos t\cos R/\rho-\delta\cos R`$, which gives the last relation. $`\square`$

Consequences. For $`0\lt x\lt \pi`$ one has $`x\lt 2\tan\frac x2`$. So for fixed $`R`$, in the interior of the domain,

```math
\partial_tf_{SS}\lt 0,\qquad \partial_tf_{aba}\lt 0,\qquad \partial_tf_{SL}=\sin t\Big(\beta-2\tan\frac\beta2+2\pi\Big). \tag{2}
```

For each pattern the length is a sum of the same multiples of $`p`$, $`b`$, $`2\pi\sin t`$ and $`2\pi\sin R`$ as $`f`$ is of $`a`$, $`e`$, $`D`$ and $`c_0`$ (up to a constant). Since $`\partial_t(2\pi\sin t)=\cot t\,\partial_tD`$ and $`2\pi\cos R-\cot t\,\partial_Rc_0=2\pi\sigma`$, Lemma 8 gives for each of the three patterns

```math
L_t=\cot t\,f_t,\qquad L_R-\cot t\,f_R=\alpha\,\sigma. \tag{3}
```

**Domains.** Fix $`R\in(30^\circ,60^\circ)`$ and put $`t_0=(90^\circ-R)/2`$. Then $`\delta=0`$, $`\varepsilon=\pi`$, $`\eta=0`$ at $`t_0`$, and $`H=(90^\circ+R)/2\lt 90^\circ`$, so $`A\gt 0`$ there. By Lemma 8 $`\delta`$ increases and $`A`$ decreases in $`t`$. So $`\{\delta\le A\}`$ is an interval $`[t_0,t^*]`$, where $`H\lt 90^\circ`$ (since $`A\geq\delta\geq0`$ and $`A=\delta=0`$ would need $`H=90^\circ`$ and $`t=90^\circ`$), and $`t^*`$ solves $`\sin\delta=\sqrt3\cot H`$, that is $`4\sin^2H=3+\cos^2t`$. SS is considered on $`[t_0,120^\circ-R]`$. There $`A\ge-90^\circ`$ and $`\delta\le90^\circ`$, so the travels $`\pi+A-\delta`$ are nonnegative.

**Lemma 9 (start of the chain, and the N-long pattern).** (a) At $`t=120^\circ-R`$ one has $`f_{SS}=G(R)\lt 0`$ for $`30^\circ\lt R\le60^\circ`$. (b) The pattern `PsA.0NA.0sP` (two A contacts, long N arc, $`k=0`$ twice) has no loop of area $`2\pi`$ modulo $`4\pi`$.

*Proof.* (a) At $`H=120^\circ`$ one has $`A=-\pi/2`$ and $`\beta=\pi`$. So

```math
G(R)=\tfrac{2\pi}3-\pi\cos t-\pi\cos R+2e+2\pi\cos R-\tfrac{4\pi}3,\quad t=120^\circ-R.
```

At $`R=30^\circ`$, $`t=90^\circ`$: $`\delta=\varepsilon=\pi/2`$, $`\eta=2\pi/3`$, $`e=\frac\pi3-\frac{\sqrt3\pi}4`$ and $`G=0`$. Along $`H=120^\circ`$ the derivative of $`e`$ is $`e_R-e_t=\delta\sin R-\sin t(\varepsilon-\tan\frac\varepsilon2)`$ by Lemma 8 and $`\cos R/\rho=\tan\frac\varepsilon2`$. Hence

```math
G'(R)=-\pi(\sin R+\sin t)+2\delta\sin R-2\sin t\Big(\varepsilon-\tan\frac\varepsilon2\Big).
```

Here $`2\delta\le\pi`$. Also $`\cos\varepsilon=\cot t/\sqrt3\ge0`$, so $`0\leq\varepsilon\le\pi/2`$, and $`\varepsilon-\tan\frac\varepsilon2\ge0`$ there, because it is concave, zero at $`0`$ and positive at $`\pi/2`$. So $`G'\le-\pi\sin t\lt 0`$.

(b) The travels are $`-A-\delta\ge0`$, so $`A\lt 0`$ and $`90^\circ\lt H\le120^\circ`$. (If $`A=\delta=0`$, then $`H=t=90^\circ`$, impossible.) The area is $`D-a+2e`$ by Lemma 6. Put $`f_N=D-a+2e-2\pi`$. By Lemma 8

```math
\partial_tf_N=\sin t\Big(2\pi+2\tan\frac\beta2-\beta+2\varepsilon-4\tan\frac\varepsilon2\Big).
```

Since $`H\gt 90^\circ`$, $`\cos\varepsilon\ge0`$ and $`\varepsilon\le\pi/2`$. The function $`x-2\tan\frac x2`$ is decreasing, so $`2\varepsilon-4\tan\frac\varepsilon2\ge\pi-4`$. The bracket is at least $`3\pi-4\gt 0`$. At $`H=120^\circ`$ one has $`a=\frac{2\pi}3-\pi\cos t-\pi\cos R`$, and therefore $`f_N=f_{SS}=G(R)\lt 0`$. So $`f_N\lt 0`$ for $`90^\circ\lt H\le120^\circ`$. By (V2) $`f_N\gt -4\pi`$. So $`f_N`$ is not a multiple of $`4\pi`$. $`\square`$

**Lemma 10 (chain).** (a) For $`30^\circ\lt R\le60^\circ`$ every SS loop with $`t_0\le t\lt 120^\circ-R`$, and every SL and aba loop with $`\delta\le A`$, avoids the open caps. (b) For $`30^\circ\lt R\lt 60^\circ`$ exactly one $`t`$ on exactly one of the three patterns satisfies the area condition, where the common end loops SS = SL at $`t_0`$ and SL = aba at $`t^*`$ are counted once.

*Proof.* (a) Travel on one cap avoids the others. A circle of radius $`t`$ about $`c`$ does not meet the open cap $`k`$ if $`c\cdot n_k\le\cos H`$.

End arcs. By symmetry let $`c`$ have position $`u=\pm\delta`$ on cap $`i`$. If $`\delta\le A`$, then $`c\cdot n_{i\pm1}\le-\frac12\cos H+\frac{\sqrt3}2\sin H\sin A=\cos H`$, so the whole circle is admissible. This covers all end arcs of SL and aba. Let $`\delta\gt A`$ and consider the short entry arc of SS, $`u=\delta`$. Then $`\delta\gt 0`$ (for $`\delta=0`$ one has $`A\gt 0`$), so $`\varepsilon\lt \pi`$. The arc covers the directions at counterclockwise angles $`[0,\varepsilon]`$ from that of $`P`$. The directions in which the circle runs inside the open cap $`k`$ form an open interval centred at the direction of $`n_k`$, or the empty set. The ends of the arc are not in the open cap. So the arc avoids the cap if the direction of $`n_k`$ is at an angle in $`(\varepsilon,2\pi)`$. For $`k=i+1`$ this holds because the angle from $`n_i`$ to $`n_{i+1}`$ lies in $`(0,\pi)`$ ($`\cos t\gt 0`$ here). For $`k=i-1`$ it holds by (1), since $`\sin A\lt \sin\delta`$ gives an angle in $`(\pi,2\pi)`$. The exit arc is the mirror image.

Arcs between caps. The centre has distance $`H`$ from $`n_i`$ and $`n_j`$, and $`c\cdot n_k=-2\cos H`$ for the third cap. If $`H\le90^\circ`$ this is at most $`\cos H`$. If $`90^\circ\lt H\lt 120^\circ`$, then $`\beta\lt \pi`$, and the direction of $`n_k=-(n_i+n_j)`$ at $`c`$ is opposite to the bisector of the directions of $`n_i,n_j`$. The short arc covers only directions within $`\beta/2\lt \pi/2`$ of the bisector. So it avoids the cap by the same interval argument.

(b) At $`t_0`$ one has $`2e=D`$, so $`f_{SS}=f_{SL}`$ and the loops coincide. At $`t^*`$ one has $`\delta=A`$. So the centre of the long exit arc has distance $`H`$ also from the next cap. The long exit arc is then the short N arc to the next cap followed by the short exit arc from there, so SL and aba are the same curve, and $`2\pi-\varepsilon=\beta+\varepsilon`$. The centre lies on the vertical plane halfway between the two caps, so $`\eta=\pi/3`$. Hence

```math
a+2e-D=\tfrac{2\pi}3-2\eta-(\beta+2\varepsilon-2\pi)\cos t+2(A-\delta)\cos R=0,
```

that is $`f_{SL}=f_{aba}`$ at $`t^*`$.

By (V2) $`|f|\lt 4\pi`$ on the three patterns, so the area condition is $`f=0`$.

*Case $`R\ge36^\circ`$.* On $`[t_0,t^*]`$ one has $`63^\circ\le H\lt 90^\circ`$. There $`\beta`$ decreases in $`H`$ and $`\beta-2\tan\frac\beta2`$ decreases in $`\beta`$. So the bracket in (2) is at least its value at $`H=63^\circ`$, which is positive by (V4). So $`f_{SL}`$ increases in $`t`$. Follow the chain: SS with $`t`$ from $`120^\circ-R`$ down to $`t_0`$, SL with $`t`$ from $`t_0`$ up to $`t^*`$, aba with $`t`$ from $`t^*`$ down to $`t_0`$. By (2) $`f`$ is continuous and strictly increasing along the whole chain. It starts at $`G(R)\lt 0`$. It ends at $`g_3(R)=f_{aba}(t_0)=2a+D+c_0\gt 0`$ by (V3). So there is exactly one zero.

*Case $`R\le36^\circ`$.* By (V1) $`f_{SL}\gt 0`$ on $`[t_0,t^*]`$. So $`f_{SS}(t_0)\gt 0`$, and SS has exactly one zero. Also $`f_{aba}(t^*)=f_{SL}(t^*)\gt 0`$, and $`f_{aba}`$ increases as $`t`$ falls. So SL and aba have no zero. $`\square`$

**Lemma 11 (transition radii).** $`g_1(R)=f_{SL}(R,t_0)`$ and $`g_2(R)=f_{SL}(R,t^*)`$ are positive for $`R\le36^\circ`$ and strictly decreasing for $`36^\circ\le R\le60^\circ`$. Each has exactly one zero, $`R_1`$ and $`R_2`$, in the intervals of Theorem 1, and $`R_1\lt R_2`$. The zero of Lemma 10 is on SS for $`R\le R_1`$, on SL for $`R_1\le R\le R_2`$, on aba for $`R\ge R_2`$.

*Proof.* Positivity is (V1). On $`[t_0,t^*]`$ one has $`A\ge0`$, so $`\partial_Rf_{SL}=a_R-2\pi\sin R\lt 0`$, and $`\partial_tf_{SL}\gt 0`$ for $`R\ge36^\circ`$. Now $`t_0'=-\frac12`$. From $`4\sin^2H=3+\cos^2t`$ one gets $`t^{*\prime}=-4\sin2H/(4\sin2H+\sin2t)\in(-1,0)`$ because $`H\lt 90^\circ`$. So $`g_1',g_2'\lt 0`$. The signs at the ends of the stated intervals are (V5). The last statement follows from the monotone chain: the zero is on SS if $`g_1\ge0`$, on SL if $`g_1\le0\le g_2`$, on aba if $`g_2\le0`$. $`\square`$

## 5. Exclusion of all other patterns

**Proposition 1 (interval search, `verify.py`, parts 1 and 2).** Let $`30^\circ\lt R\lt 60^\circ`$ and let $`\gamma`$ be a minimizer, oriented with $`\lambda\ge0`$. Then its pattern is SS, SL or its mirror image with $`\delta\le A`$, or aba or its mirror image.

*Proof.* Part 1 of the program takes the 240 radii $`R_k=30^\circ+k/8`$, $`k=1,\dots,240`$. For each it certifies by intervals a sign change of $`f`$ on one chain pattern, inside the domain of Lemma 10(a), and an upper bound $`U_k`$ of the length on the bracket. So there is an admissible loop at $`R_k`$ with length at most $`U_k`$. By Lemma 1 $`F(R)\le U_k`$ for $`R\le R_k`$.

Part 2 covers $`30^\circ\le R\le60^\circ`$, $`15^\circ\le t\le90^\circ`$, $`R/2+t\ge45^\circ`$ by boxes. On each box it encloses all angles of Lemma 5 and builds the tree of all patterns of Lemma 6 with at most one arc of the long kind, or one full circle and no long arc. This covers all minimizers by Lemmas 3 and 4. (An arc of angle exactly $`\pi`$ is both short and long in the table, and it can be read as short.) A branch is cut only if an arc cannot exist on the box, if a travel is negative on the box, if the travel is one of the two impossible forms of Lemma 6, if Lemma 7(b) applies on the whole box, or if the length exceeds the bound $`U_k`$ that belongs to the upper end of $`R`$. The length bound is the larger of two valid lower bounds: the sum of lower bounds of the parts, and the enclosure of the linear form in the angles. Length and area are evaluated a second time with $`\chi=\pi+E_T-\mu-\nu`$ and the bound of Lemma 5, and the enclosures are intersected. Only $`-1\le k\le6`$ is needed. The difference of two positions lies in $`[-3\pi,3\pi]`$, so $`k\le-2`$ gives a negative travel and $`k\ge7`$ gives a travel of at least $`11\pi`$, which is too long. For a complete pattern the enclosure of $`(T-2\pi)/4\pi`$ is tested for an integer. If one is contained, or if the tree exceeds a fixed depth, the box is divided into four. The search ends with no box left.

The patterns not tested are the five chain patterns (SS, SL, aba and two mirror images), the four of Lemma 7(a) and the one of Lemma 9(b). The last five cannot occur. SL with $`\delta\gt A`$ and $`t\lt 60^\circ`$ is excluded by Lemma 7(c). For $`t\ge60^\circ`$ a second run includes SL and excludes it. (In SL with $`\delta\le A`$ one has $`H\lt 90^\circ`$ and so $`t\lt 60^\circ`$.) The travel $`A-\delta`$ in aba is nonnegative only for $`\delta\le A`$. The versions with a further turn are separate patterns, which the search excludes. $`\square`$

## 6. Proof of Theorem 1

*Part 1.* A minimizer exists by Lemma 1. By Proposition 1 it is a chain loop, and by Lemma 10 the chain has exactly one zero. The choice of the first cap is a rotation by $`120^\circ`$, the two forms of SL and of aba are exchanged by reflection in a vertical plane together with time reversal, and the choice $`\lambda\ge0`$ is time reversal. The ranges are Lemma 11.

*Part 2.* Let $`t(R)`$ be the root. On $`(30^\circ,R_1)`$, $`(R_1,R_2)`$ and $`(R_2,60^\circ)`$ it lies in the open domain of its pattern. All functions are real analytic there, since $`q\gt 0`$ and $`\rho\gt 0`$, and $`f_t\ne0`$. So $`t(R)`$ is real analytic with $`t'=-f_R/f_t`$, and by (3)

```math
F'(R)=L_R+L_tt'=L_R-\cot t\,f_R=\alpha\,\sigma .
```

The root is continuous at $`R_1`$ and $`R_2`$. Indeed any limit of roots is a zero of the chain at the limit radius by continuity of $`f`$, and this zero is unique. At $`R_1`$ the values of $`\alpha`$ and $`t`$ on both sides agree because $`\delta=0`$. At $`R_2`$ they agree because $`\delta=A`$. So $`F`$ is continuous, and $`F'=\alpha\sigma`$ on the pieces has equal one-sided limits at $`R_1`$ and at $`R_2`$. By the mean value theorem $`F`$ is $`C^1`$ on $`(30^\circ,60^\circ)`$. The factor $`\sigma`$ is positive. The angle $`\alpha`$ is positive, since for SS $`\alpha=2(\pi+A-\delta)`$ vanishes only at $`A=-\pi/2`$, $`\delta=\pi/2`$, which is not a root by Lemma 9(a), and for SL and aba $`\alpha\ge2\pi`$. Finally $`R=\arccos(1-d^2)`$ has $`dR/dd=2d/\sin R`$, and $`I=F^2/8`$.

*Part 3.* Analyticity on the pieces was shown. For the jumps use $`F''=\alpha'\sigma+\alpha(\sigma_R+\sigma_tt')`$ with $`\sigma_R=\cos R\cot t-\sin R`$ and $`\sigma_t=-\sin R/\sin^2t`$, and $`A'=A_t(1+t')`$. On SL and aba the formulas extend analytically across the ends, so the one-sided values follow from $`t'=-f_R/f_t`$. Only SS at $`R_1`$ needs care.

**Lemma 12.** At $`R_1`$ from the left, $`t'=-\frac12`$ and $`\delta'=g_1'(R_1)/(2\cos R_1)`$, so $`\alpha'=A_t-2\delta'`$, where $`g_1'=\partial_Rf_{SL}-\frac12\partial_tf_{SL}`$ at $`t_0`$.

*Proof.* Use $`(R,\delta)`$ as coordinates. From $`\cos t=\cos\delta\sin(R+t)`$ one gets $`\tan t=(1-\cos\delta\sin R)/(\cos\delta\cos R)`$. This is analytic and even in $`\delta`$, with $`t=t_0(R)`$ at $`\delta=0`$. The sine rule in the triangle $`(P,c,n_i)`$ gives $`\sin\varepsilon=\sin\delta/\sin t`$ and $`\sin\eta=\sin H\sin\delta/\sin t`$. Near $`\delta=0`$, where $`\varepsilon=\pi`$ and $`\eta=0`$, both angles are analytic in $`(R,\delta)`$, with $`\partial_\delta\varepsilon=-1/\sin t`$ and $`\partial_\delta\eta=\sin H/\sin t=\cot t`$ at $`\delta=0`$ (there $`H=90^\circ-t`$). So $`\partial_\delta e=-\cot t+\cot t-\cos R=-\cos R`$ and $`\partial_\delta a=0`$ at $`\delta=0`$. Hence $`f_{SS}=\Phi(R,\delta)`$ with $`\Phi(R,0)=g_1(R)`$ and $`\Phi_\delta(R,0)=-2\cos R\ne0`$. The implicit function theorem gives $`\delta'(R_1)=g_1'/(2\cos R_1)`$. It is negative, in agreement with $`\delta\gt 0`$ for $`R\lt R_1`$. Since $`t`$ is even in $`\delta`$, $`t'=t_0'=-\frac12`$. Then $`\alpha'=2A_t(1-\frac12)-2\delta'`$. $`\square`$

With these formulas the program encloses (per radian squared) $`F''(R_1^-)\in(88.12,88.14)`$, $`F''(R_1^+)\in(-558.40,-558.38)`$, $`F''(R_2^-)\in(-235.81,-235.80)`$ and $`F''(R_2^+)\in(329.00,329.01)`$. So $`F''`$ jumps at both radii. As $`R`$ is an analytic function of $`d`$ with nonzero derivative and $`F\gt 0`$, $`I''`$ jumps at $`d_1`$ and $`d_2`$. $`\square`$

## Inequalities supplied by the program

- (V1) $`f_{SL}\gt 0`$ for $`30^\circ\le R\le36^\circ`$ where $`\delta\le A`$. Certified lower bound 2.9.
- (V2) $`|f|\lt 4\pi`$ for SS on its domain and for SL and aba where $`\delta\le A`$, and $`f_N\gt -4\pi`$ for $`90^\circ\lt H\le120^\circ`$.
- (V3) $`g_3(R)=2a+D+c_0\gt 0`$ at $`t=(90^\circ-R)/2`$ for $`30^\circ\le R\le60^\circ`$. Certified lower bound 0.024. The true minimum is near $`R=60^\circ`$.
- (V4) $`\beta-2\tan\frac\beta2+2\pi\gt 0`$ at $`H=63^\circ`$. Certified lower bound 0.68.
- (V5) $`g_1`$ and $`g_2`$ are positive at the lower and negative at the upper ends of the intervals for $`R_1`$ and $`R_2`$.
