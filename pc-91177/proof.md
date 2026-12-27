# At least a fraction P_* of the photons escapes from every stable spherical Kerr orbiter

## 1. Statement

Units $`G=c=M=1`$, spin $`0\le a\le1`$, $`\kappa=\sqrt{1-a^2}`$, $`r_+=1+\kappa`$, $`\Delta(y)=(y-1)^2-\kappa^2`$. The source is a future-directed timelike geodesic with constant Boyer-Lindquist radius $`r\gt r_+`$, energy $`E`$, axial angular momentum $`J`$, Carter constant $`Q_C`$ and $`K=Q_C+(J-aE)^2`$. With

```math
R(y)=[(y^2+a^2)E-aJ]^2-\Delta(y)(y^2+K)
```

we require $`R(r)=R'(r)=0`$ and $`R''(r)\le0`$. The event is any point of the orbit off the axis, turning points of the polar motion included. $`P`$ is the fraction of the solid angle of the rest sky whose photons reach future null infinity in the same exterior. Inward photons that turn and escape count. Put

```math
P_*=\frac5{12}+\frac1{2\pi}\sum_\pm\frac{\arctan(b_\pm/\sqrt3)}{b_\pm},\qquad b_\pm=\sqrt{9\pm4\sqrt3},\qquad P_*=0.53964675812678\ldots
```

**Theorem.** For every such source and every such event

```math
P\ \ge\ P_*+\tfrac1{25}\min\left(\sqrt{r-1},\,1\right).
```

In particular $`P\gt P_*`$ always, so the answer to the question is yes. $`P_*`$ is the infimum of $`P`$ and it is not attained.

The condition $`0\lt E\lt 1`$ of the question is not used. The proof is analytic for $`r\ge24`$. For $`r_+\lt r\le24`$ it combines two analytic lower bounds (Theorems A and B) with a finite cover of the parameter set that is checked in outward rounded interval arithmetic.

**Credit.** The Carter-frame reduction (sections 2 and 3), the function $`F`$ of Lemma 3, the value $`P_*`$, its sharpness as a limit and the bound $`P\ge4/5`$ for $`r\ge24`$ are due to Zhang and Cui (proposal issue #10605, proof text in their repository). They are proved again here so that the argument is complete. New are the splitting of $`P`$ around the plane $`u=v`$ with a closed main term, the bounds of Lemmas 4 to 6 (which hold uniformly down to the horizon end), Theorem B, and the cover.

## 2. The source

Put $`x=r-1`$, $`S=\sqrt{\Delta(r)}`$, $`b=a\sin\theta`$, $`\zeta=\cos^2\theta`$, $`\Sigma=r^2+a^2\zeta`$, $`W=\sqrt{r^2+K}`$. Since $`K=p_\theta^2+a^2\cos^2\theta+(J/\sin\theta-aE\sin\theta)^2\ge0`$ we have $`W\ge r`$. In the orthonormal frame

```math
e_0=\frac{(r^2+a^2)\partial_t+a\partial_\phi}{S\sqrt\Sigma},\quad e_r=\frac{S\partial_r}{\sqrt\Sigma},\quad e_\theta=\frac{\partial_\theta}{\sqrt\Sigma},\quad e_\phi=\frac{b\,\partial_t+\csc\theta\,\partial_\phi}{\sqrt\Sigma}
```

the time component of the source momentum is $`((r^2+a^2)E-aJ)/(S\sqrt\Sigma)`$. It is positive, and $`R(r)=0`$ gives $`(r^2+a^2)E-aJ=SW`$. So the four-velocity is $`\gamma(e_0+ve_\phi+he_\theta)`$ with

```math
\gamma=\frac W{\sqrt\Sigma},\quad v=\frac{J/\sin\theta-bE}W,\quad h=\frac{p_\theta}W,\quad v^2+h^2=1-g,\quad g:=\frac\Sigma{W^2}\in(0,1]. \tag{1}
```

From $`R'(r)=0`$, that is $`4rE\,SW=2x\,W^2+2rS^2`$, and from $`E`$ in terms of the frame components we get

```math
D:=\frac{2rE}W=\frac xS+\frac{rS}{W^2},\qquad \frac{\Sigma E}W=S+bv. \tag{2}
```

The second derivative of $`R`$ at $`r`$, with (2) inserted, is

```math
\frac{R''(r)}2=\frac{\kappa^2W^2}{S^2}+\frac{xW^2}r-2rx+\frac{r^2S^2}{W^2}. \tag{3}
```

These identities are also tested in exact rational arithmetic (claim 1 of the checker).

**Parameters.** Put $`k=\kappa/x\in[0,1)`$, $`e=\sqrt{1-k^2}`$, so $`S=xe`$ and $`x/S=1/e`$. Put $`q=W^2/r^2\ge1`$ and $`z^2=2/q-1`$, so $`1/q=(1+z^2)/2`$. Dividing (3) by $`W^2`$, the condition $`R''(r)\le0`$ reads

```math
\frac{k^2}{e^2}+\frac{x^2e^2}{r^2q^2}\le\frac xr z^2. \tag{4}
```

Hence $`z^2\ge0`$ is consistent and $`0\le z\le1`$, $`1/q\in[1/2,1]`$. Also $`k^2\le k^2/e^2\le xz^2/r\lt 1`$. So $`k^2\lt 1/2`$ and $`k\le\sqrt x\,z`$. With $`\sigma=\sqrt x`$ we can therefore write

```math
x=\sigma^2,\qquad k=\sigma zs,\qquad \kappa=\sigma^3zs,\qquad (\sigma,z,s,\zeta)\in(0,\infty)\times[0,1]^3 . \tag{5}
```

Every source with event has such parameters. (If $`z=0`$ then $`k=0`$ and any $`s`$ will do.) Furthermore $`g=\frac1q(1+a^2\zeta/r^2)\in[1/2,1]`$, thus $`v^2+h^2\le1/2`$.

If $`b\gt 0`$, (2) gives $`v=(\Sigma D/(2r)-S)/b`$. With $`c':=\Sigma/(2rbe)`$ this is

```math
v=c'-\frac Sb\left(1-\frac g2\right). \tag{6}
```

**Lemma 2.** (a) $`v^2\le1-g\le1/2`$. (b) $`g\ge(1+z^2)/2`$. (c) If $`b\gt 0`$ and $`\frac12-\frac x4(1-z^2)\ge0`$, then $`v\ge\frac12-\frac x4(1-z^2)`$.

Proof. (a) and (b) are contained in the above. (c) The numerator of $`v`$ is $`N=\Sigma D/(2r)-S\ge rD/2-S=\frac r{2e}+\frac{xe}{2q}-xe`$. Since $`e\le1`$ and $`1-\frac1{2q}\gt 0`$ this is at least $`\frac{1+x}2-x\left(1-\frac1{2q}\right)=\frac12-\frac x2\left(1-\frac1q\right)=\frac12-\frac x4(1-z^2)`$. This is nonnegative by hypothesis and $`0\lt b\le1`$, so $`v=N/b\ge N`$. $`\square`$

**Remark (the case $`b=0`$).** The checker uses the lower bound of (c) on every box on which $`\frac12-\frac x4(1-z^2)\ge0`$ is verified, also when the box contains points with $`b=0`$. This is correct, since no source with $`b=0`$ satisfies that hypothesis. Indeed, for an event off the axis $`b=0`$ means $`a=0`$, so $`\kappa=1`$, $`k=1/x\gt 0`$ and $`e\lt 1`$. By (2), $`N=\Sigma D/(2r)-S=bv=0`$. The estimate in the proof of (c) does not use $`b\gt 0`$, and its first step $`\frac r{2e}\gt \frac r2`$ is strict when $`e\lt 1`$. So $`0=N\gt \frac12-\frac x4(1-z^2)`$.

When $`b=0`$ (which for an event off the axis means $`a=0`$), (6) is not available. This case occurs only in Theorem B, where only a lower bound of $`v`$ is used and any $`v`$ with $`v^2\le1-g`$ is admitted.

## 3. The photon

Let a photon have frame momentum $`e_0+n_re_r+pe_\theta+ue_\phi`$ with $`n_r^2+p^2+u^2=1`$, and put $`n=|n_r|`$, $`\rho=\sqrt{u^2+p^2}=\sqrt{1-n^2}`$. Isotropy in the rest frame means that the probability measure on the sphere of these directions is

```math
d\mu=\frac{g}{(1-uv-ph)^2}\,\frac{d\Omega}{4\pi}, \tag{7}
```

because $`1-v^2-h^2=g`$ and solid angle transforms under a boost by this factor. The map $`n_r\mapsto-n_r`$ preserves $`\mu`$.

The conserved energy is $`(S+bu)/\sqrt\Sigma`$, the constant $`K`$ of the photon is $`\Sigma\rho^2`$ and $`(r^2+a^2)E_\gamma-aJ_\gamma=S\sqrt\Sigma`$. Put

```math
L=\frac{2r(S+bu)}\Sigma,\qquad f(y)=\sqrt{\Delta(y)},\qquad G_\pm(y)=S+\frac{y^2-r^2}{2r}L\pm\rho f(y).
```

Then $`(y^2+a^2)E_\gamma-aJ_\gamma=\sqrt\Sigma\,(S+\frac{y^2-r^2}{2r}L)`$ and the radial potential of the photon is $`\Sigma\,G_-(y)G_+(y)`$. Polar motion separates from the radial motion in Mino time and does not limit it. By (2), $`L=D`$ exactly when $`u=v`$, and

```math
L-D=\frac{2rb}\Sigma(u-v). \tag{8}
```

**Lemma 1 (sufficient conditions for escape).** Let $`0\lt \rho\lt 1`$.
(a) If $`n_r\gt 0`$, $`L\gt 0`$ and $`G_-(y)\gt 0`$ for all $`y\gt r`$, the photon escapes.
(b) If $`n_r\lt 0`$, $`L\gt 0`$ and $`G_-(y_0)\lt 0`$ for some $`y_0\in(r_+,r)`$, the photon escapes.

Proof. In (a) the potential is positive for all $`y\gt r`$ and grows like a positive multiple of $`y^4`$. So $`r`$ increases without a turning point to infinity. In (b), $`f`$ is concave, so $`G_-`$ is strictly convex. $`G_-(r)=S(1-\rho)\gt 0\gt G_-(y_0)`$, so $`G_-`$ has exactly one zero $`y_1`$ in $`(y_0,r)`$, the zero is simple, and $`G_-\gt 0`$ on $`(y_1,\infty)`$ by convexity. Where $`G_-\ge0`$ we have $`G_+\gt 0`$ as well for $`y\gt r_+`$. So the photon moves inward to the simple zero $`y_1\gt r_+`$ of the potential, turns there, and then escapes as in (a). $`\square`$

**The two cuts.** $`G_-(y)\gt 0`$ for $`y\gt r`$ means $`L\gt B(y):=2r\frac{\rho f(y)-S}{y^2-r^2}`$. For $`y\lt r`$, $`G_-(y)\lt 0`$ means $`L\gt B(y)`$ with the same formula.

*Outer cut.* $`f`$ is concave with $`f(r)=S`$, $`f'(r)=x/S=1/e`$. So for $`y=r+d`$, $`d\gt 0`$,

```math
B(y)\le\frac{2r(\rho d/e-(1-\rho)S)}{d(d+2r)} .
```

The maximum of $`2r(Gd-A)/(d(d+2r))`$ over $`d\gt 0`$ for $`G,A\gt 0`$ is at $`d^*=\bar q+\sqrt{\bar q^2+2r\bar q}`$ with $`\bar q=A/G`$, and it equals $`Gr/(r+d^*)`$. (The derivative vanishes when $`Gd^2-2Ad-2rA=0`$, and there the value is $`2rG/(2d+2r)`$.) Here $`\bar q=xe^2\tau`$ with $`\tau=\frac1\rho-1`$. So every outward photon with

```math
L\gt \frac\rho e\,\frac r{r+d^*},\qquad d^*=xe^2\tau+\sqrt{xe^2\tau(xe^2\tau+2r)} \tag{9}
```

escapes. The right side is positive, so $`L\gt 0`$ is automatic.

*Inner cut.* Take $`y_0=r_++\lambda(x-\kappa)`$ with $`0\le\lambda\lt 1`$. ($`\lambda=0`$ is allowed. Then $`L\gt B(r_+)`$ gives $`L\gt B(y)`$ for $`y`$ slightly above $`r_+`$ by continuity.) With $`d=r-y_0=x(1-\lambda)(1-k)`$ and $`f(y_0)=x\sqrt{\lambda(1-k)(2k+\lambda(1-k))}`$ a direct computation gives

```math
B(y_0)=\frac{E_1+1/e}{1-d/(2r)},\qquad E_1=\frac{k+\lambda-\rho\sqrt{1+k}\sqrt{\lambda(2k+\lambda(1-k))}}{e(1-\lambda)} . \tag{10}
```

(Use $`\frac{e}{(1-\lambda)(1-k)}-\frac1e=\frac{(k+\lambda)}{e(1-\lambda)}`$, which follows from $`e^2-(1-k)(1-\lambda)=(1-k)(k+\lambda)`$, and $`e/\sqrt{1-k}=\sqrt{1+k}`$.) $`B(y_0)\gt 0`$ since $`f(y_0)\lt S`$. So every inward photon with $`L\gt B(y_0)`$ escapes, for any choice of $`\lambda`$. The choice may depend on $`\rho`$. For fixed $`\lambda`$, $`B(y_0)`$ decreases in $`\rho`$. Subtracting $`D=\frac1e+\frac{xe}{rq}`$ gives

```math
B(y_0)-D=\frac{E_1}{1-d/(2r)}+\frac{d}{(2r-d)e}-\frac{xe}{rq}. \tag{11}
```

For $`\lambda=k\ell`$ this has the form $`k\,\frac{(1+\ell)-\rho\sqrt{1+k}\sqrt{\ell(2+\ell(1-k))}}{e(1-k\ell)(1-d/2r)}+O(x)`$ with an explicit remainder. So it can be divided by $`\sigma`$ without loss as $`\sigma\to0`$, because $`k/\sigma=zs`$.

## 4. The main term

The set $`u\gt v`$ has $`\mu`$-measure $`1/2`$: in the rest frame it is a half sphere, since the functional $`k^\phi-vk^0`$ on photon momenta vanishes on the source velocity. By reflection its outward and inward halves have measure $`1/4`$ each.

For $`0\le c\lt 1`$, $`0\le w\lt 1`$ let

```math
F(c,w^2)=\frac1{2\pi}\int_0^1\arcsin\left(c\sqrt{\frac{1-y}{1+y}}\right)dM_w(y),\quad M_w(y)=\frac{(1-w^2)y}{1-w^2y^2},
```

and $`F(-c,w^2)=-F(c,w^2)`$.

**Lemma 3.** Let $`w=h/\sqrt{1-v^2}`$, so $`1-w^2=g/(1-v^2)`$ and $`w^2\le1/2`$.
(a) $`\mu(n_r\gt 0,\ u\gt v\rho)=\frac14+F(v,w^2)`$.
(b) $`F`$ increases in $`c`$. For $`c\ge0`$ it decreases in $`w^2`$.
(c) With $`B_\pm=\frac{1\pm w}{1\mp w}`$,

```math
F(c,w^2)=\frac1{2\pi}\left[-\arcsin c+\sum_\pm\frac c{\sqrt{B_\pm+c^2}}\arctan\sqrt{\frac{B_\pm+c^2}{1-c^2}}\right],\qquad F(\tfrac12,\tfrac13)=P_*-\tfrac12 .
```

Proof. (a) Let $`v\ge0`$. Boost along $`e_\phi`$ with speed $`v`$. The new components are

```math
t=\frac{u-v}{1-uv},\quad y=\frac{p\sqrt{1-v^2}}{1-uv},\quad n'=\frac{n_r\sqrt{1-v^2}}{1-uv},
```

and the source now has velocity $`w`$ along $`e_\theta`$. So $`\mu`$ has density $`\frac1{4\pi}\frac{1-w^2}{(1-wy)^2}`$ with respect to the new solid angle, which on $`n'\gt 0`$ is $`dt\,dy/n'`$. The set $`u\gt v`$ is $`t\gt 0`$ and contributes $`1/4`$. On $`v\rho\lt u\le v`$ (for $`v\gt 0`$) we have $`u\gt 0`$ and $`u^2(1-v^2)\gt v^2p^2`$. With $`u=\frac{t+v}{1+vt}`$ and $`p=\frac{y\sqrt{1-v^2}}{1+vt}`$ this is $`|y|\lt 1+t/v`$, $`-v\lt t\le0`$. Integrating $`dt/\sqrt{1-y^2-t^2}`$ over $`-v(1-|y|)\lt t\lt 0`$ gives $`\arcsin\left(v\sqrt{\frac{1-|y|}{1+|y|}}\right)`$. Adding the values at $`y`$ and $`-y`$ gives $`F(v,w^2)`$, since $`M_w'(y)`$ is the mean of $`\frac{1-w^2}{(1\mp wy)^2}`$. For $`v\lt 0`$ apply the case $`|v|`$ to the complement after $`u\mapsto-u`$. It gives $`\frac12-(\frac14+F(|v|,w^2))`$.
(b) Monotonicity in $`c`$ is clear from the integrand. For $`c\ge0`$ integrate by parts: $`F=\frac1{2\pi}\int_0^1M_w\,d\left(-\arcsin(c\sqrt{(1-y)/(1+y)})\right)`$ with a nonnegative measure of total mass $`\arcsin c`$, and

```math
\frac{\partial M_w}{\partial(w^2)}=-\frac{y(1-y^2)}{(1-w^2y^2)^2}\le0. \tag{12}
```

(c) In the last integral put $`y=\frac{1-t^2}{1+t^2}`$. Then $`F=\frac1{2\pi}\int_0^1\frac{(1-w^2)(1-t^4)}{(1+t^2)^2-w^2(1-t^2)^2}\frac{c\,dt}{\sqrt{1-c^2t^2}}`$. The denominator is $`(1-w^2)(1+B_+t^2)(1+B_-t^2)`$ and $`B_+B_-=1`$. So the rational factor is $`\frac{1-t^4}{(1+B_+t^2)(1+B_-t^2)}=-1+\sum_\pm\frac1{1+B_\pm t^2}`$. With $`ct=\sin\chi`$ each term is elementary. For $`c=\frac12`$, $`w^2=\frac13`$ we have $`B_\pm=2\pm\sqrt3`$, $`B_\pm+\frac14=b_\pm^2/4`$ and $`\arcsin\frac12=\frac\pi6`$, which gives the last statement. $`\square`$

**Lemma 4 (lower bounds of the main term).**
(a) If $`v\ge v_0\ge0`$ and $`g\ge g_0`$, then $`F(v,w^2)\ge F\left(v_0,1-\frac{g_0}{1-v_0^2}\right)`$. If $`v\ge-v_0`$ with $`v_0\ge0`$ and $`w^2\ge w_0^2`$, then $`F(v,w^2)\ge-F(v_0,w_0^2)`$.
(b) If $`b\gt 0`$ and $`x\lt 1`$, then with $`Z=\min(z^2,\frac12)`$

```math
F(v,w^2)\ge F\left(\tfrac12,1-\tfrac23(1+Z)\right)-\frac x{12},\qquad F\left(\tfrac12,1-\tfrac23(1+Z)\right)\ge F(\tfrac12,\tfrac13).
```

Proof. (a) $`w^2=1-\frac g{1-v^2}\le1-\frac{g_0}{1-v_0^2}`$, and Lemma 3(b). The second part follows from oddness.
(b) By Lemma 2, $`v\ge v_0:=\frac12-\frac x4(1-z^2)\in(\frac14,\frac12]`$ and $`g\ge g_0:=\frac{1+Z}2`$. By (a), $`F(v,w^2)\ge\Phi(v_0)`$ with $`\Phi(c)=F(c,1-\frac{g_0}{1-c^2})`$. For $`c\in[v_0,\frac12]`$ the second argument $`\omega`$ lies in $`[0,\frac12]`$, because $`\frac12\le g_0\le\frac34\le1-c^2`$. We bound $`\Phi'`$. First, $`\partial_cF\le\frac1{2\pi}\frac1{\sqrt{1-c^2}}\le\frac1{2\pi}\frac2{\sqrt3}\lt 0.184`$, because $`M_w`$ has total mass one. Second, by (12) and $`(1-y^2)\le(1-y^2/2)^2`$ we have $`|\partial_{w^2}F|\le\frac1{2\pi}\arcsin\frac12=\frac1{12}`$. Third, $`|\omega'(c)|=\frac{2cg_0}{(1-c^2)^2}\le\frac{3/4}{9/16}=\frac43`$. So $`0\le\Phi'\le0.184+\frac19\lt \frac13`$ and $`\Phi(v_0)\ge\Phi(\frac12)-\frac13\cdot\frac x4`$. Finally $`1-\frac23(1+Z)\le\frac13`$ and $`F`$ decreases in $`w^2`$. $`\square`$

**Remark (negative second argument).** In (a) put $`\omega_0=1-\frac{g_0}{1-v_0^2}`$. Every source with $`v\ge v_0\ge0`$ and $`g\ge g_0`$ has $`0\le w^2\le\omega_0`$. So if $`\omega_0\lt 0`$, there is no source with these bounds and nothing has to be shown. The enclosures on a box can lead to $`\omega_0\lt 0`$. The checker then replaces $`\omega_0`$ by 0. This is harmless, because such a box contains no source and any statement about its sources holds. If $`\omega_0\ge0`$, nothing is replaced. The upper limit 0.9 in the same line of the checker is never active, because $`g_0\ge\frac12`$ gives $`\omega_0\le\frac12`$.

## 5. First bound

Let $`b\gt 0`$. By (9) and (8), an outward photon escapes if $`u\gt \rho z_1`$, where, by (6),

```math
v-z_1=\frac{c'd^*}{r+d^*}+\frac Sb\left(\tau+\frac g2\right)\gt 0. \tag{13}
```

(Write (9) as $`u\gt \left[\frac\rho e\frac r{r+d^*}\frac\Sigma{2r}-S\right]/b`$ and divide by $`\rho`$.)

**Lemma 5 (outward gain).** Let $`u=\rho\cos\alpha`$, $`p=\rho\sin\alpha`$. The outward escaping measure is at least $`\frac14+F(v,w^2)+X`$ with

```math
X=\frac1{4\pi}\int_0^1dn\int_{\max(z_1,-1)}^{v}\frac{2g(A^2+H^2)}{(A^2-H^2)^2}\frac{d\xi}{\sqrt{1-\xi^2}},\quad A=1-v\rho\xi,\ \ H^2=h^2\rho^2(1-\xi^2).
```

Proof. The set $`\cos\alpha\gt v`$ has measure $`\frac14+F(v,w^2)`$ by Lemma 3(a). The set $`z_1\lt \cos\alpha\le v`$ is disjoint from it. In the coordinates $`(n,\alpha)`$ solid angle is $`dn\,d\alpha`$. Put $`\xi=\cos\alpha`$ and add the densities at $`\alpha`$ and $`-\alpha`$. $`\square`$

**Lemma 6 (inward loss).** Let $`\lambda(\psi)\in[0,1)`$ be any piecewise constant function on $`[0,\frac\pi2]`$ and let $`\rho_0(\psi)=\sqrt{1-n_0(\psi)^2}`$, where $`n_0(\psi)`$ is any upper bound for $`n`$ on the inward directions $`u\gt v`$ with $`n=\sqrt{1-u^2}\cos\psi`$. Let $`\Lambda=\max(0,\frac\Sigma{2rb}(B(y_0)-D))`$ with $`\rho=\rho_0(\psi)`$. Let $`T=\frac\Lambda{1-v(v+\Lambda)}`$ if $`v+\Lambda\lt 1`$ and $`T=1`$ otherwise. Then the inward escaping measure is at least $`\frac14-Y`$ with

```math
Y=\frac1{4\pi}\int_0^{\pi/2}T(\psi)\,\frac{2(1-w^2)(1+w^2\sin^2\psi)}{(1-w^2\sin^2\psi)^2}\,d\psi .
```

Proof. Use the axis $`e_\phi`$ as polar axis: $`|n_r|=\sqrt{1-u^2}\cos\psi`$, $`p=\sqrt{1-u^2}\sin\psi`$, $`|\psi|\lt \frac\pi2`$. The boost of Lemma 3 changes $`n_r`$ and $`p`$ by the same factor, so it keeps $`\psi`$ and maps $`u`$ to $`t=\frac{u-v}{1-uv}`$. The new solid angle is $`dt\,d\psi`$. Inward photons with $`u\gt v`$ that do not escape have $`L\le B(y_0)`$ for the actual $`\rho\ge\rho_0`$, hence for $`\rho_0`$, because $`B(y_0)`$ decreases in $`\rho`$. By (8), $`0\lt u-v\le\Lambda`$. As $`t`$ increases in $`u`$, $`0\lt t\le T`$. The density is $`\frac1{4\pi}\frac{1-w^2}{(1-wy)^2}`$ with $`y=\sqrt{1-t^2}\sin\psi`$. Its sum over $`\pm\psi`$ is $`\frac{2(1-w^2)(1+w^2y^2)}{(1-w^2y^2)^2}`$ and this increases with $`y^2\le\sin^2\psi`$. $`\square`$

In the checker $`n_0=\sqrt{1-\max(v,0)^2}\cos\psi`$. For $`v\ge0`$ this bounds $`n`$ since $`u\gt v`$. For $`v\lt 0`$ it bounds $`n`$ since $`\sqrt{1-u^2}\le1`$.

**Theorem A.** If $`b\gt 0`$ then $`P\ge\frac12+F(v,w^2)+X-Y`$. $`\square`$

At the horizon end $`X`$ and $`Y`$ are of size $`\sigma`$. All the formulas above can be divided by $`\sigma`$ in closed form: $`d^*/\sigma=\sigma e^2\tau+\sqrt{e^2\tau(\sigma^2e^2\tau+2r)}`$, $`S/\sigma=\sigma e`$ and $`k/\sigma=zs`$. This is why one finite cover reaches $`\sigma=0`$.

## 6. Second bound

It removes $`v`$ almost completely and also covers $`b=0`$. By (7) and rotation, the law of $`n`$ is explicit: integrating $`\alpha`$ out,

```math
\mu(n_r\gt 0,\ n\in dn)=\tfrac12\eta_g(n)\,dn,\qquad \eta_g(n)=\frac g{(g+(1-g)n^2)^{3/2}},\qquad\int_0^1\eta_g=1, \tag{14}
```

since $`\int_0^{2\pi}\frac{d\alpha}{(1-m\cos\alpha)^2}=\frac{2\pi}{(1-m^2)^{3/2}}`$ with $`m^2=\rho^2(v^2+h^2)`$ and $`1-m^2=g+(1-g)n^2`$. The same holds for $`n_r\lt 0`$.

**Lemma 7.** $`\eta_g(n)`$ decreases in $`n`$. For fixed $`n`$, as a function of $`g\in(0,1]`$ it first increases and then decreases. So on $`g_1\le g\le g_2`$ it is at least $`\min(\eta_{g_1}(n),\eta_{g_2}(n))`$.
Proof. $`\partial_g\log\eta_g`$ has the sign of $`n^2-\frac g2(1-n^2)`$, which decreases in $`g`$. $`\square`$

**Lemma 8.** Fix $`n\in(0,1)`$, put $`m=\rho\sqrt{1-g}`$ and let $`-1\le\xi\le1`$, $`\vartheta=\arccos(\xi)/\pi`$. Let $`\ell`$ be the conditional probability of $`\cos\alpha\le\xi`$ given $`n`$ (outward or inward). Define $`\ell_0=1-\vartheta`$ if $`\xi\le0`$ and $`\ell_0=1-\vartheta(1-m^2)^{3/2}`$ if $`\xi\gt 0`$.
(a) If $`v\ge0`$ then $`\ell\le\ell_0`$.
(b) If $`v\lt 0`$ then $`\ell\le\ell_0\left(1-\frac{\rho|v|}{1-\rho\bar h}\right)^{-2}`$ with $`\bar h=\sqrt{1-g}`$, whenever the bracket is positive.
(c) Always $`\ell\le(1-\vartheta)\frac{(1+m)^2}{\sqrt{1-m^2}}`$.
Proof. Given $`n`$, the density of $`\alpha`$ is $`\delta(\alpha)/I`$ with $`\delta=(1-\rho v\cos\alpha-\rho h\sin\alpha)^{-2}`$, $`I=2\pi(1-m^2)^{-3/2}`$. We may take $`h\ge0`$, since the sets are symmetric in $`\alpha`$.
(c) $`\delta\le(1-m)^{-2}`$ on a set of length $`2\pi(1-\vartheta)`$.
(a), case $`\xi\le0`$. On the lost set $`\cos\alpha\le0`$, so $`\delta\le\delta_0:=(1-\rho h\sin\alpha)^{-2}`$. And $`I\ge I_0:=2\pi(1-\rho^2h^2)^{-3/2}`$, the total of $`\delta_0`$. So $`\ell\le\ell^0`$, the value for $`v=0`$. With $`\alpha'=\pi-\alpha`$ the mean of $`\delta_0`$ at $`\pm\alpha'`$ increases in $`\alpha'\in[0,\frac\pi2]`$. So its mean over $`[0,\pi(1-\vartheta)]`$ is at most the mean over $`[0,\frac\pi2]`$, which is $`I_0/2\pi`$. Thus $`\ell^0\le1-\vartheta`$.
(a), case $`\xi\gt 0`$. On the kept set $`\cos\alpha\gt 0`$, so the mean of $`\delta`$ at $`\pm\alpha`$ is at least $`(1-\rho v\cos\alpha)^{-2}\ge1`$ by convexity. The kept mass is at least $`2\pi\vartheta`$, a fraction $`\vartheta(1-m^2)^{3/2}`$ of $`I`$.
(b) For $`v\lt 0`$ we have $`1-\rho v\cos\alpha-\rho h\sin\alpha\ge(1-\rho h\sin\alpha)\left(1-\frac{\rho|v|}{1-\rho\bar h}\right)`$, as $`h\le\bar h`$. So $`\delta\le\delta_0`$ times the stated factor. Again $`I\ge I_0`$. The value $`\ell^0`$ for $`v=0`$ is at most $`\ell_0`$ by (a) and by $`m\ge\rho h`$. $`\square`$

**Theorem B.** For $`n\in(0,1)`$ let $`T_o`$ be the right side of (9) and $`T_i=B(y_0)`$ from (10) with any $`\lambda\in[0,1)`$. Outward (inward) photons with $`S+bu\gt \frac{\Sigma}{2r}T_o`$ (respectively $`T_i`$) escape. For $`b\gt 0`$ this is $`\cos\alpha\gt \xi_{o,i}`$, $`\xi_{o,i}=\frac{\Sigma T_{o,i}/(2r)-S}{b\rho}`$. With $`\ell_{o,i}`$ any upper bound from Lemma 8 for the lost fraction at $`\xi_{o,i}`$ (0 below $`-1`$, and 1 above $`1`$),

```math
P\ge\frac12\int_0^1\eta_g(n)\left[(1-\ell_o)_++(1-\ell_i)_+\right]dn. \tag{15}
```

For $`b=0`$ all photons with given $`n`$ escape or none, and (15) holds with $`\xi=-\infty`$ or $`+\infty`$. $`\square`$

## 7. The cover for $`r\le24`$

By (5) it is enough to treat $`(\sigma,z,s,\zeta)\in[0,4.8]\times[0,1]^3`$, since $`4.8^2\gt 23`$. The file `cover.bin` contains a subdivision tree of this box. The interval $`[0,4.8]`$ is first divided into 55 pieces. After that each step halves one side of a box. So the leaves cover the whole box by construction, whatever the file contains. There are 864,473 leaves. For each leaf the checker verifies one of three statements for all sources with parameters in the leaf.

* No source (169,683 leaves). One of these necessary conditions fails on the whole leaf: (4), $`k\le1/\sqrt2`$, $`\kappa\le1`$, $`g\le1`$, $`v^2\le1-g`$.
* First bound (527,189 leaves, all with $`\sigma\le1.4125`$ and $`b\gt 0`$). $`F(v,w^2)-F(\frac12,\frac13)+X-Y\ge0.04\,\sigma`$, verified after division by $`\sigma`$.
* Second bound (167,601 leaves, $`\sigma\ge1.4125`$). The right side of (15) is at least $`P_*+0.04`$.

Both leaf statements imply the Theorem on the leaf. In detail:

*Main term.* A lower bound for $`(F(v,w^2)-F(\frac12,\frac13))/\sigma`$ is the larger of two numbers. The first comes from Lemma 4(a) at the ends of the enclosures of $`v,g,w^2`$. The second is $`\max(0,F(\frac12,1-\frac23(1+Z))-F(\frac12,\frac13))/\sigma_{\max}-\sigma_{\max}/12`$ from Lemma 4(b), used if $`x\lt 1`$. It is finite for leaves that touch $`\sigma=0`$.

*Outward gain.* $`[0,1]`$ is divided into 20 equal cells in $`n`$. On a cell (13) is bounded below by its value at the smallest $`\tau`$, as $`d^*`$ increases with $`\tau`$. The $`\xi`$-interval of that length (shortened where it would pass below $`-0.95`$) is divided into three equal parts. On each part the integrand is bounded below with the largest $`A^2`$ and the smallest $`H^2`$.

*Inward loss.* $`[0,\frac\pi2]`$ is divided into 10 cells, equal in $`\tan(\psi/2)`$. The test radius $`\lambda`$ on each cell is picked by ordinary floating point. This choice does not affect validity.

*Second bound.* $`[0,1]`$ is divided into 32 cells in $`n`$. On each cell $`\eta_g`$ is bounded by Lemma 7, $`\xi_o`$ and $`\xi_i`$ are bounded above, and Lemma 8 is applied.

*Arithmetic.* All enclosures are intervals with binary64 ends. The operations $`+,-,\times,/,\sqrt{\ }`$ are correctly rounded in IEEE arithmetic with rounding to nearest, and each result is moved outward by one unit in the last place. The arctangent is computed from three half-angle steps in interval arithmetic and an alternating series with 13 terms, with the remainder $`0.2^{27}/27`$ added. No library value of a transcendental function enters a bound, and $`\pi`$ is an interval. A box that can contain $`b=0`$ gives an infinite upper end in a quotient, which weakens the bound and never strengthens it. A result that is not a number counts as a failure.

*Marginal and extreme cases.* Marginal stability is equality in (4) and is included. The case $`a=1`$ is $`s=0`$ or $`z=0`$. The case $`a=0`$ is $`\kappa=1`$, which by (4) is excluded for all first-bound leaves (the checker verifies $`b\gt 0`$ there, and $`b=0`$ only at $`\zeta=1`$ or $`\kappa=1`$). Polar turning points are $`h=0`$ and are included.

## 8. The range $`r\ge24`$

Here $`b\le1`$, $`\Sigma\le r^2+1`$ and $`S^2\ge(r-1)^2-1\ge(r-2)^2`$. So $`L\ge\frac{2r(S-1)}{\Sigma}\ge\frac{2r(r-3)}{r^2+1}`$, which increases with $`r`$ and exceeds $`\sqrt2`$ at $`r=24`$. By (4), $`(x/S)^2=1+k^2/e^2\lt 2`$. The right side of (9) is below $`\rho/e\lt \sqrt2`$. So all outward photons escape. At $`y_0=r/2\gt r_+`$, using $`S\le r`$ and $`f(r/2)^2\ge(\frac r2-1)^2-1=\frac{r^2}4-r`$,

```math
\frac{G_-(r/2)}r\le1-\frac34\,\frac{r(r-3)}{r^2+1}-\frac\rho2\sqrt{1-\frac4r}\lt 0\qquad(\rho\ge\tfrac45).
```

The middle expression decreases in $`r`$ and is negative at $`r=24`$, $`\rho=\frac45`$. So inward photons with $`n\le\frac35`$ escape. By (14) and Lemma 7 they have measure at least $`\frac12\cdot\frac35`$. Hence $`P\ge\frac12+\frac3{10}=\frac45\gt P_*+\frac1{25}`$. The two inequalities at $`r=24`$ are checked in exact arithmetic (claim 3). With section 7 this proves the Theorem. $`\square`$

## 9. $`P_*`$ is the infimum

This is due to the proposal. Here is a short argument. Take $`\kappa=x^2`$, $`W^2=2r^2(1-4x)`$, $`\theta=\frac\pi2`$ and $`x\to0`$. Then $`k=x`$, $`z^2=4x+O(x^2)`$, the left side of (4) is $`\frac54x^2+O(x^3)`$ and the right side is $`4x^2+O(x^3)`$, so the source is stable. By (6) and (1), $`v\to\frac12`$, $`g\to\frac12`$ and $`h^2\to\frac14\gt 0`$. So the source exists, and $`E=WD/(2r)\to\frac1{\sqrt2}\lt 1`$. Also $`L\to2u`$ uniformly. The outer threshold $`\sup_{y\gt r}B(y)`$ tends to $`\rho`$ for each $`\rho\lt 1`$: it is at most the right side of (9), which tends to $`\rho`$, and at least $`B(r+\sqrt x)\to\rho`$. The inner threshold $`\inf_{y\lt r}B(y)`$ tends to 1: it is at most $`B(r_+)\to1`$. It is at least 1, because $`f'\ge1`$ gives $`S-\rho f(r-d)\ge d`$, and $`r^2-(r-d)^2\le2rd`$. By dominated convergence $`P`$ tends to the measure of $`\{n_r\gt 0,u\gt \rho/2\}\cup\{n_r\lt 0,u\gt \frac12\}`$ for $`v=h=\frac12`$. By Lemma 3 this is $`\frac14+F(\frac12,\frac13)+\frac14=P_*`$. (Failure to satisfy the thresholds means capture, up to sets of measure zero.) By the Theorem the value $`P_*`$ is never attained.

The order $`\sqrt{r-1}`$ in the Theorem cannot be improved near the horizon end. The proposal shows $`P=P_*+A_*\sqrt x+o(\sqrt x)`$ on this family with $`A_*\simeq0.07698`$. So the constant $`\frac1{25}`$ cannot be raised above $`A_*`$. We do not determine the best constant.

## 10. Status of the proof

Sections 2 to 6, 8 and 9 are proved by hand. Section 7 depends on the correctness of the interval program `verify.py` and of binary64 arithmetic. The program does not rerun the search that produced the tree.

**Second implementation.** `src/second_check.py` tests the same certificate again and shares no code with `verify.py`. It uses the interval library mpmath.iv with 60 bits, takes the arctangents from mpmath with 40 digits, widened by $`10^{-35}`$, and has its own tree reader and its own choice of the test radii $`\lambda`$. It was written from sections 2 to 7 and uses the same cells in $`n`$, $`\psi`$ and $`\xi`$. It was run on all 864,473 leaves. No leaf failed. On 4 leaves its own radii gave a bound slightly below the goal on the whole leaf, and it reached the goal after halving them. The output is in `runs/second_check.txt`. This guards against slips in the hand-written interval arithmetic. It does not guard against an error in the lemmas, which are proved by hand and tested in claim 5.
