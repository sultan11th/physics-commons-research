# The logarithmic spin ceiling is sharp for spin from rest

## 1. Statement

Fix $`g=3/10`$, $`\sigma=2\sqrt2/3`$, $`b=2\sigma=4\sqrt2/3`$. For $`0\lt e\lt 1`$ let $`P=2\pi(1-e)^{-3/2}`$ and

```math
r=\frac{1+e}{1+e\cos f},\quad f'=\frac{\sqrt{1+e}}{r^2},\quad \theta'=p,\quad p'=\frac{g}{r^3}\sin(2f-2\theta),\quad f(0)=0. \tag{1.1}
```

$`M(e)`$ is the supremum of $`p((j+\frac12)P)`$ over all $`\theta(0)`$ and all integers $`j\ge0`$, for solutions with $`p(0)=0`$.

**Theorem 1.** $`\displaystyle\lim_{e\uparrow1}\frac{M(e)}{\log P}=\frac1b=\frac{3}{4\sqrt2}`$.

The limit is along all $`e\uparrow1`$, not along a sequence. The proof gives three further statements. "Parabola" means $`e=1`$, $`P=\infty`$. An encounter is the motion from one apoapsis to the next, or from $`t=-\infty`$ to $`t=+\infty`$ for the parabola.

**Theorem 2 (kick law).** Let $`c_*=g\sqrt2\,\frac{4\sqrt\pi}{3}(2\sqrt2)^{3/2}=4.769\ldots`$. For every $`\delta\gt 0`$ there are $`\omega_\delta`$ and $`e_\delta\lt 1`$ such that for $`e_\delta\lt e\lt 1`$ and $`\omega_\delta\le\omega\le\frac{5}{4b}\log P`$ an encounter with incoming spin $`\omega`$ and free phase $`\varphi`$ (Section 2) changes the spin by

```math
K(\varphi,\omega)=-c_*\,\omega^{3/2}e^{-b\omega}\,(\sin2\varphi+E),\qquad |E|+|\partial_\varphi E|\le\delta .
```

**Theorem 3 (no gap at any spin).** For the parabola and for every incoming spin $`\omega\ge0.181`$ some orbit leaves with spin larger than $`\omega`$. For $`\omega\ge8`$ this is Section 8 (explicit constants). For $`0.181\le\omega\le8.0099`$ it is Section 9 (interval arithmetic).

**Proposition 4 (start).** For the parabola some launch from $`p=0`$ at periapsis leaves with spin at least $`0.2175`$ (Section 9).

Section 7 proves the upper half of Theorem 1 with a barrier that holds for all time. Section 11 proves the lower half. The upper half is also proved in the note of the proposer of the problem. The proof here is independent of that note. The only quoted theorem is the small twist theorem (Section 7).

The checks in `verify.py` are computations with outward rounding (midpoint-radius arithmetic and interval arithmetic), not symbolic proofs. They enter only Theorem 3 and Proposition 4. The program does not prove Theorem 1 or Theorem 2.

**Conventions.** $`C,c\gt 0`$ are constants that depend on nothing, unless a dependence is shown. They may change from line to line. $`\langle x\rangle=1+|x|`$. All angles $`\theta,\varphi`$ are taken modulo $`\pi`$. For complex $`\omega`$ write $`\omega=\omega_r+i\omega_i`$.

## 2. Generating functions and the return map

Put $`V(t,\theta)=-\frac g2r^{-3}\cos(2f-2\theta)`$. Then (1.1) is the Hamiltonian system of $`H=p^2/2+V`$. Put

```math
a(t)=r^{-3}e^{2if},\qquad \bar a(t)=r^{-3}e^{-2if},\qquad V=-\tfrac g4\left(\bar a\,e^{2i\theta}+a\,e^{-2i\theta}\right).
```

For complex $`t`$ the symbol $`\bar a(t)`$ means the analytic continuation, so $`\overline{a(\bar t)}=\bar a(t)`$, and $`a(t)=\bar a(-t)`$ because $`r`$ is even and $`f`$ is odd.

A function $`S=\omega\theta-\omega^2t/2+W(t,\theta,\omega)`$ solves $`S_t+S_\theta^2/2+V=0`$ exactly when

```math
W_t+\omega W_\theta+\tfrac12W_\theta^2+V=0. \tag{2.1}
```

With $`W=\sum_kw_k(t)e^{2ik\theta}`$ this is

```math
w_k'+2ik\omega w_k=2\sum_{j+l=k}jl\,w_jw_l+\tfrac g4\left(\delta_{k,1}\bar a+\delta_{k,-1}a\right). \tag{2.2}
```

The coefficient $`w_0`$ does not appear on the right side.

**Adiabatic part.** Put $`w^{ad}_1=\frac g4\frac{\bar a}{2i\omega}`$, $`w^{ad}_{-1}=-\frac g4\frac{a}{2i\omega}`$, $`w_k^{ad}=0`$ for other $`k`$. At apoapsis $`f=\pm\pi`$ and $`r=r_a=\frac{1+e}{1-e}`$, so there $`\sum w^{ad}_ke^{2ik\theta}`$ equals

```math
\Phi(\theta,\omega)=\frac{g}{4\omega}r_a^{-3}\sin2\theta .
```

**The functions $`W^\pm`$.** $`W^-`$ is the solution of (2.1) with $`W^-(-P/2,\theta,\omega)=\Phi(\theta,\omega)`$, and $`W^+`$ is the solution with $`W^+(P/2,\theta,\omega)=\Phi(\theta,\omega)`$. For the parabola the conditions are $`W^-\to0`$ as $`t\to-\infty`$ and $`W^+\to0`$ as $`t\to\infty`$. Existence is proved in Sections 5 and 8. By the symmetry $`(t,\theta)\to(-t,-\theta)`$ of $`V`$,

```math
W^+(t,\theta,\omega)=-W^-(-t,-\theta,\omega). \tag{2.3}
```

**Coordinates.** At each apoapsis define $`(\varphi,\omega)`$ by

```math
p=\omega+\Phi_\theta(\theta,\omega),\qquad \varphi=\theta+\Phi_\omega(\theta,\omega)+\omega P/2 .
```

For $`\omega\ge0.09`$ and $`e`$ close to 1 this is an analytic change of coordinates, because $`\Phi=O(P^{-2})`$ together with its derivatives. It has the generating function $`\omega\theta+\Phi+\omega^2P/4`$, so it is exact symplectic. $`\varphi`$ is the phase at the next periapsis of the free motion. Moreover $`|p-\omega|\le CP^{-2}`$.

By Hamilton-Jacobi theory $`p=S_\theta`$ is an invariant family of orbits and $`S_\omega`$ is constant along each of them. Evaluate at $`t=-P/2`$. The orbits with incoming coordinates $`(\varphi,\omega)`$ satisfy, as long as $`W^-`$ exists on the time interval,

```math
p=\omega+W^-_\theta(t,\theta,\omega),\qquad \varphi=\theta-\omega t+W^-_\omega(t,\theta,\omega). \tag{2.4}
```

In the same way, let $`\omega'`$ and $`\varphi'`$ be the coordinates at the next apoapsis. Then

```math
p=\omega'+W^+_\theta(t,\theta,\omega'),\qquad \varphi'-P\omega'=\theta-\omega't+W^+_\omega(t,\theta,\omega'). \tag{2.5}
```

Write $`\mathcal R(\varphi,\omega)=(\varphi',\omega')`$ for this return map, $`K=\omega'-\omega`$ and $`\varphi^+=\varphi'-P\omega'`$. The torque has period $`P`$ in $`t`$, so the same map $`\mathcal R`$ describes every encounter. It is exact symplectic.

If both functions exist at $`t=0`$, put $`D=W^+-W^-`$ at equal $`\omega`$. Then (2.4) and (2.5) at $`t=0`$ give

```math
K+W^+_\theta(0,\theta,\omega+K)-W^+_\theta(0,\theta,\omega)=-D_\theta(0,\theta,\omega). \tag{2.6}
```

Subtracting (2.1) for $`W^+`$ and $`W^-`$ gives the linear equation

```math
D_t+(\omega+A)D_\theta=0,\qquad A=\tfrac12(W^+_\theta+W^-_\theta). \tag{2.7}
```

## 3. The orbit in complex time

Let $`\varepsilon=1-e`$, $`\nu=\frac{1-e}{1+e}`$ and let $`E`$ be the eccentric anomaly, so

```math
t=\varepsilon^{-3/2}(E-e\sin E),\quad r=\frac{1-e\cos E}{\varepsilon},\quad \frac{dt}{dE}=\varepsilon^{-1/2}r,\quad D=\tan\frac f2=\nu^{-1/2}\tan\frac E2 .
```

(The letter $`D`$ for $`\tan(f/2)`$ is used only in Sections 3, 8 and 9 and never together with $`D=W^+-W^-`$.) One has $`e^{if}=\frac{1+iD}{1-iD}`$, $`r=\frac{1+D^2}{1+\nu D^2}`$ and

```math
\bar a=(1+\nu D^2)^3(1+iD)^{-5}(1-iD)^{-1},\qquad \frac{dt}{dD}=\frac{2(1+D^2)}{\sqrt{1+e}\,(1+\nu D^2)^2}. \tag{3.1}
```

For the parabola $`\nu=0`$ and $`t=\sqrt2(D+D^3/3)`$. Let $`\eta_*=\operatorname{arccosh}(1/e)`$, which satisfies $`\eta_*\le C\sqrt\varepsilon`$, and $`\sigma_e=\varepsilon^{-3/2}(\eta_*-e\sinh\eta_*)`$. By (3.1), $`\sigma_e=\int_0^1\frac{2(1-y^2)dy}{\sqrt{1+e}(1-\nu y^2)^2}`$, hence $`|\sigma_e-\sigma|\le C\varepsilon\le CP^{-2/3}`$.

**Lemma 3.1.** Let $`R_e=\{|\mathrm{Re}\,t|\le P/2,\ |\mathrm{Im}\,t|\le\sigma_e\}`$. The map $`E\mapsto t`$ has an analytic inverse from the interior of $`R_e`$ into $`\{|\mathrm{Re}E|\le\pi,|\mathrm{Im}E|\lt \eta_*\}`$, continuous on $`R_e`$. It is analytic at every point of $`R_e`$ except $`\pm i\sigma_e`$.

*Proof.* Write $`E=\xi+i\eta`$. On $`|\eta|\lt \eta_*`$ we have $`\mathrm{Re}(1-e\cos E)=1-e\cos\xi\cosh\eta\gt 0`$. The strip is convex, so $`t`$ is injective there. For fixed $`\xi\in[-\pi,\pi]`$ the function $`\eta\mapsto\eta-e\cos\xi\sinh\eta`$ is increasing on $`[0,\eta_*]`$, vanishes at $`0`$, and at $`\eta_*`$ is at least $`\eta_*-e\sinh\eta_*`$. So each level $`\tau\in[0,\varepsilon^{3/2}\sigma_e]`$ of $`\mathrm{Im}(E-e\sin E)`$ is attained once for each $`\xi`$. Along the level curve the real part increases with $`\xi`$, since the derivative $`dt/dE`$ has positive real part, and at $`\xi=\pm\pi`$ it equals $`\pm\pi`$ because $`\sin(\pm\pi+i\eta)=-i\sinh\eta`$. Thus the level curve is mapped one to one onto the horizontal segment. The derivative vanishes on the closed strip only at $`E=\pm i\eta_*`$. $`\square`$

**Lemma 3.2.** Let $`t\in R_e`$, $`\mathrm{Im}\,t\ge0`$, $`\varrho=|t-i\sigma_e|`$. For $`e`$ close to 1, with constants independent of $`e`$,

```math
|\bar a|\le C(1_{\varrho\le1}\varrho^{-5/2}+\langle t\rangle^{-2}),\quad |\bar a'|\le C(1_{\varrho\le1}\varrho^{-7/2}+\langle t\rangle^{-3}),
```

```math
|a|\le C(1_{\varrho\le1}\varrho^{-1/2}+\langle t\rangle^{-2}),\quad |a'|\le C(1_{\varrho\le1}\varrho^{-3/2}+\langle t\rangle^{-3}). \tag{3.2}
```

The same holds for the parabola on the strip $`0\le\mathrm{Im}\,t\le\sigma`$. For $`\mathrm{Im}\,t\le0`$ the roles of $`a,\bar a`$ and of $`\pm i\sigma_e`$ are exchanged. If $`\mathrm{Im}\,\zeta\lt 0`$ then

```math
\omega^{-5/2}\bar a(i\sigma_e+\zeta/\omega)\to\tfrac12\left(\tfrac{i\zeta}{\sqrt2}\right)^{-5/2},\qquad \omega^{-7/2}\bar a'(i\sigma_e+\zeta/\omega)\to\frac{d}{d\zeta}\tfrac12\left(\tfrac{i\zeta}{\sqrt2}\right)^{-5/2} \tag{3.3}
```

as $`e\to1`$, $`\omega\to\infty`$, locally uniformly, with the principal branch.

*Proof.* Let $`E=\xi+i\eta`$ correspond to $`t`$. Since $`e\cosh\eta\le1`$, $`|\mathrm{Re}\,t|=\varepsilon^{-3/2}|\xi-e\sin\xi\cosh\eta|\ge\varepsilon^{-3/2}(|\xi|-|\sin\xi|)\ge c\,\varepsilon^{-3/2}|\xi|^3`$. Also $`|E-e\sin E|\le|E-\sin E|+\varepsilon|\sin E|\le C(|\xi|^3+\varepsilon^{3/2})`$, because $`|\eta|\le C\sqrt\varepsilon`$. So $`c|\xi|^3\varepsilon^{-3/2}\le|t|+C`$ and $`|t|\le C(|\xi|^3\varepsilon^{-3/2}+1)`$.

*Far part.* Let $`|t|\ge C_0`$ with $`C_0`$ large. Then $`|\xi|/\sqrt\varepsilon\ge c|t|^{1/3}`$. We have $`\mathrm{Re}\,r=\varepsilon^{-1}(1-e\cos\xi\cosh\eta)\ge\varepsilon^{-1}\min(1,1-\cos\xi)\ge c\,\xi^2/\varepsilon`$, so $`|r|\ge c|t|^{2/3}`$ and $`|\xi|/\sqrt\varepsilon\le C|r|^{1/2}`$. From $`|\tan(E/2)|^2=\frac{\sin^2(\xi/2)+\sinh^2(\eta/2)}{\cos^2(\xi/2)+\sinh^2(\eta/2)}\ge c\,\xi^2`$ we get $`|D|\ge c|t|^{1/3}\ge3`$. Since $`|\bar a|=|r|^{-3}\frac{|D+i|^2}{|D-i|^2}`$ and $`|a|=|r|^{-3}\frac{|D-i|^2}{|D+i|^2}`$, both are at most $`4|r|^{-3}\le C|t|^{-2}`$. Moreover $`|dr/dt|=\varepsilon^{-1/2}|e\sin E|/|r|\le C|r|^{-1/2}`$ and $`|df/dt|\le\sqrt2|r|^{-2}`$, so $`|a'|+|\bar a'|\le C|r|^{-3}(|r|^{-3/2}+|r|^{-2})\le C|t|^{-3}`$.

*Near part.* Let $`|t|\le C_0`$. Then $`|\xi|\le C\sqrt\varepsilon`$, so $`|D|\le C`$, and $`\mathrm{Im}D\ge0`$, so $`|D+i|\ge1`$. For $`e`$ close to 1, $`|1+\nu D^2|\in[\frac12,2]`$, and by (3.1) $`c|D-i|\le|dt/dD|\le C|D-i|`$. Integrating from $`i`$ to $`D`$ along the segment gives $`\varrho\le C|D-i|^2`$. Now $`|\bar a|\le C|D-i|^{-5}`$, $`|d\bar a/dD|\le C|D-i|^{-6}`$, $`|a|\le C|D-i|^{-1}`$, $`|da/dD|\le C|D-i|^{-2}`$. Divide the derivatives by $`dt/dD`$ and use $`|D-i|^{-1}\le C\varrho^{-1/2}`$. This gives (3.2). For the parabola the same argument applies with $`D=x+iv`$, $`0\le v\le1`$ and (3.1) at $`\nu=0`$.

*Limit.* Put $`D=i+\delta`$. By (3.1), $`t-i\sigma_e=\sqrt2\,i\delta^2(1+o(1))`$ and $`\bar a=\frac12(i\delta)^{-5}(1+o(1))`$ as $`\delta\to0`$, $`e\to1`$. On the segment below $`i\sigma_e`$ one has $`i\delta\gt 0`$, so $`i\delta=(i\zeta/(\sqrt2\omega))^{1/2}(1+o(1))`$ with the principal branch. This is the first limit. The second follows by Cauchy's formula. $`\square`$

## 4. The majorant lemma

Let $`\gamma`$ be a path in the complex $`t`$ plane parametrised by arc length $`x\in[x_0,x_1]`$. The start may be $`x_0=-\infty`$. Let $`\nu(x)\gt 0`$ be continuous and $`\lambda(x)\ge0`$ integrable, such that for $`y\le x`$ and all $`k`$

```math
\nu(x)^k\left|e^{-2ik\omega(\gamma(x)-\gamma(y))}\right|\le\nu(y)^k\exp\Big(2|k|\int_y^x\lambda\Big). \tag{4.1}
```

Let $`w^{lin}`$ be a solution of the linear part of (2.2) along $`\gamma`$ with only the modes $`k=\pm1`$, and $`|w^{lin}_{\pm1}|\le b_{\pm1}(x)`$. We look for $`w=w^{lin}+R`$ with

```math
R_k'+2ik\omega R_k=2\sum_{j+l=k}jl\,w_jw_l,\qquad R_k(x_0)=0\qquad(k\ne0), \tag{4.2}
```

where the derivative is with respect to $`t`$ along $`\gamma`$. Fix $`d_0\gt 0`$ and put

```math
\mathbf b=e^{2d_0}(\nu b_1+\nu^{-1}b_{-1}),\qquad \rho'=4\mathbf b(\mathbf b+\rho),\ \rho(x_0)=0,\qquad d(x)=d_0-\int_{x_0}^x(2\mathbf b+2\rho+\lambda).
```

**Lemma 4.1.** If $`d(x_1)\ge0`$, then (4.2) has a solution given by an absolutely convergent series of iterated integrals, and

```math
\sum_{k\ne0}|k||R_k(x)|\nu(x)^ke^{2|k|d(x)}\le\rho(x)\le4e^{4\int\mathbf b}\int_{x_0}^x\mathbf b^2 .
```

*Proof.* Put a formal factor $`z`$ in front of $`w^{lin}`$. Then (4.2) determines $`R`$ as a formal power series in $`z`$. Each coefficient is a finite sum of iterated integrals. By (4.1) the moduli of these coefficients, multiplied by $`\nu^k`$, are bounded by the coefficients of the series obtained from the real system

```math
\hat R_k'=2|k|\lambda\hat R_k+2\sum_{j+l=k}|jl|\hat U_j\hat U_l,\qquad \hat U_k=z(\delta_{k,1}\nu b_1+\delta_{k,-1}\nu^{-1}b_{-1})+\hat R_k,\qquad\hat R_k(x_0)=0 .
```

All its coefficients are nonnegative. So it is enough to bound $`\hat R`$ at $`z=1`$. Restrict all indices to $`0\lt |k|\le N`$ and, if $`x_0=-\infty`$, start at a finite $`x_0'`$. The truncated solutions increase when $`N\to\infty`$ and $`x_0'\to-\infty`$, so a uniform bound suffices. For the truncated system put $`n=\sum|k|\hat R_ke^{2|k|d}`$ and $`n_1=\sum k^2\hat R_ke^{2|k|d}`$. Since $`e^{2|j+l|d}\le e^{2|j|d}e^{2|l|d}`$, $`|j+l|\le|j|+|l|`$, and $`|k|=1`$ for the linear modes,

```math
n'\le4(\mathbf b+n)(\mathbf b+n_1)+2\lambda n_1+2d'n_1=4\mathbf b(\mathbf b+n)+4(\mathbf b+n)n_1-4(\mathbf b+\rho)n_1 .
```

As long as $`n\le\rho`$ this gives $`n'\le4\mathbf b(\mathbf b+n)`$. Let $`\rho_h`$ solve the equation of $`\rho`$ with $`\rho_h(x_0')=h\gt 0`$. Use $`\rho_h`$ in the definition of $`d`$. Then $`(n-\rho_h)'\le4\mathbf b(n-\rho_h)`$ as long as $`n\le\rho_h`$, so $`n-\rho_h`$ stays strictly negative and the condition is never lost. The solution stays bounded, hence exists on the whole interval. Let $`h\to0`$. The last inequality of the lemma is the explicit formula for $`\rho`$. $`\square`$

*Remarks.* (i) The terms of the series are analytic in $`t`$ on a simply connected domain where $`a,\bar a`$ are analytic, and do not depend on the path. So the same functions $`w_k(t)`$ are bounded on different paths with different weights. (ii) If the bounds hold locally uniformly for parameters, the sum is analytic in $`t`$, $`\omega`$ and in $`\theta`$ on $`\left|\mathrm{Im}\,\theta+\frac12\log\nu\right|\lt d`$, because $`|e^{2ik\theta}|=e^{-2k\,\mathrm{Im}\,\theta}`$. (iii) Finally $`w_0`$ is obtained by integrating (2.2) for $`k=0`$.

## 5. Half encounters for large spin

Let $`\kappa\in(0,1)`$ and $`\kappa_0=1/32`$. We consider

```math
\omega_r\in[\omega_0(\kappa),\tfrac{5}{4b}\log P],\qquad|\omega_i|\le\kappa_0/P,\qquad P\ge P_0(\kappa), \tag{5.1}
```

where $`\omega_0(\kappa)`$, $`P_0(\kappa)`$ are taken as large as needed. $`C`$ never depends on $`\kappa`$. Put

```math
s_1=\sigma_e-1/\omega_r,\qquad\mu_*=\kappa\,\omega_r^{-1/2}.
```

Since $`\omega_r|\sigma_e-\sigma|\to0`$, we have $`e^{2\omega_rs}\le2e^{b\omega_r}\le2P^{5/4}`$ for $`0\le s\le s_1`$.

Fix $`s\in[0,s_1]`$ and a weight $`\mu`$, where $`\mu=\mu_*`$ if $`s\ge\frac12`$ and $`\mu\in[\mu_*,\mu_*^{-1}]`$ is arbitrary if $`s\le\frac12`$. Let $`\gamma`$ go from $`-P/2`$ vertically to $`-P/2+is`$ and then horizontally to $`is`$. On the vertical part put $`\nu=\mu e^{2\omega_r(s-y)}`$ at height $`y`$, on the horizontal part $`\nu=\mu`$. Then (4.1) holds with $`\lambda=|\omega_i|`$, and $`\int\lambda\le\kappa_0`$. Let $`w^{lin}`$ be the solution of the linear part of (2.2) with $`w^{lin}(-P/2)=w^{ad}(-P/2)`$. With $`R(-P/2)=0`$ the sum $`w^{lin}+R`$ is the coefficient sequence of $`W^-`$.

**Lemma 5.1.** On the vertical part $`\mathbf b\le C\kappa^{-1}P^{-3/4}`$. On the horizontal part, with $`x=\mathrm{Re}\,t`$ and $`\varrho=|t-i\sigma_e|`$,

```math
\mathbf b\le C\Big[\kappa\,\omega_r^{-3/2}1_{\varrho\le1}\varrho^{-5/2}+\kappa^{-1}\omega_r^{-1/2}\big(1_{\varrho\le1}\varrho^{-1/2}+\langle x\rangle^{-2}\big)+\kappa^{-1}P^{-7/4}\Big]
```

for $`d_0=1`$. If $`s\le\frac12`$ the two terms with $`1_{\varrho\le1}`$ can be omitted.

*Proof.* Write $`w^{lin}=w^{ad}+q`$. Then $`q_1'+2i\omega q_1=-(w_1^{ad})'`$, $`q(-P/2)=0`$, and similarly for $`q_{-1}`$. By Lemma 3.2, on the vertical part $`|w^{ad}|\le CP^{-2}/\omega_r`$ and $`|(w^{ad})'|\le CP^{-3}/\omega_r`$. So at height $`y`$ we get $`|q_1|\le Ce^{2\omega_ry}P^{-3}/\omega_r`$ and $`|q_{-1}|\le CP^{-3}/\omega_r`$. With $`\nu=\mu e^{2\omega_r(s-y)}`$, $`\mu^{\pm1}\le\kappa^{-1}\omega_r^{1/2}`$ and $`e^{2\omega_rs}\le2P^{5/4}`$ the first claim follows. On the horizontal part the propagator has modulus at most $`e^{2\kappa_0}`$. So $`|q_{\pm1}|\le C\omega_r^{-1}P^{-7/4}+C\omega_r^{-1}\int_{-P/2}^x|\bar a'|`$, with $`a'`$ in place of $`\bar a'`$ for $`q_{-1}`$. By (3.2) the integral of $`|\bar a'|`$ is at most $`C(1_{\varrho\le1}\varrho^{-5/2}+\langle x\rangle^{-2})`$, and for $`a'`$ the exponent $`5/2`$ becomes $`1/2`$. (On the horizontal part $`x`$ increases towards $`0`$, so $`\varrho`$ decreases along the path.) Multiply by $`\mu`$ and $`\mu^{-1}`$. If $`s\le\frac12`$ then $`\varrho\ge c`$ and all singular factors are bounded. $`\square`$

Since $`\varrho^2=x^2+(\sigma_e-s)^2`$ and $`\sigma_e-s\ge1/\omega_r`$, Lemma 5.1 gives, with the length $`P/2`$ of the path,

```math
\int\mathbf b\le C(\kappa+\kappa^{-1}\omega_r^{-1/2}+\kappa^{-1}P^{-3/4}),
```

```math
\int\mathbf b^2\le C(\kappa^2\omega_r^{-3}(\sigma_e-s)^{-4}+\kappa^{-2}\omega_r^{-1}\log\omega_r+\kappa^{-2}P^{-3/2}), \tag{5.2}
```

```math
\int\Big(\int_{-P/2}^{x}\mathbf b^2\Big)dx\le C(\kappa^2+\kappa^{-2}\omega_r^{-1}+\kappa^{-2}P^{-1/2}).
```

In the last line the horizontal part contributes $`\int|x|\mathbf b^2dx`$. The vertical part contributes at most $`P\cdot C\kappa^{-2}P^{-3/2}`$.

**Proposition 5.2.** There is $`\kappa_1\gt 0`$ such that for $`\kappa\le\kappa_1`$ and (5.1) the function $`W^-`$ exists on all these paths, with $`d\ge\frac12`$ at the end point. At $`t=is`$ put $`N^-(s)=\sum_{k\ne0}|k||w_k^-(is)|\mu^ke^{|k|}`$. Then

```math
N^-(s)\le C(\kappa\omega_r+\kappa^{-1})\ \ (\tfrac12\le s\le s_1),\qquad N^-(s)\le C\kappa^{-1}\omega_r^{-1/2}\ \ (0\le s\le\tfrac12), \tag{5.3}
```

```math
\int_0^{s_1}N^-(s)\,ds\le C(\kappa+\kappa^{-1}\omega_r^{-1/2}), \tag{5.4}
```

```math
\mu_*|R_1(is_1)|\le C(\kappa^2\omega_r+\kappa^{-2}\omega_r^{-1}\log\omega_r+\kappa^{-2}P^{-3/2}). \tag{5.5}
```

*Proof.* By (5.2) the loss $`\int(2\mathbf b+2\rho+\lambda)`$ is at most $`C(\kappa+\kappa^{-1}\omega_r^{-1/2}+\kappa^2+\kappa^{-2}\omega_r^{-1}+\kappa^{-2}P^{-1/2})+\kappa_0`$. This is at most $`\frac12`$ if $`\kappa`$ is small, then $`\omega_r`$ and $`P`$ are large. Lemma 4.1 applies with $`d_0=1`$, and $`N^-\le\mathbf b+\rho`$ at the end point, where $`\varrho=\sigma_e-s`$. The bounds follow from Lemma 5.1 and (5.2), where $`\int_0^{s_1}\omega_r^{-3}(\sigma_e-s)^{-4}ds\le C`$ and $`\int_0^{s_1}\omega_r^{-3/2}(\sigma_e-s)^{-5/2}ds\le C`$. For $`s\leq\frac12`$ use $`\kappa^{-2}\omega_r^{-1}\log\omega_r\le\kappa^{-1}\omega_r^{-1/2}`$ for large $`\omega_r`$. $`\square`$

By (2.3) and $`w_k(\bar t,\bar\omega)=\overline{w_{-k}(t,\omega)}`$ the same bounds hold for $`W^+`$, and for $`-s_1\le s\le0`$ with $`\mu`$ replaced by $`\mu^{-1}`$.

**Proposition 5.3 (real time).** There are $`T_0`$, $`\omega_1`$ and $`C`$ such that the following holds for $`e`$ close to 1. Let either $`T\ge T_0`$ and $`0.09\le\omega_r\le\frac5{4b}\log P`$, or $`T=0`$ and $`\omega_1\le\omega_r\le\frac5{4b}\log P`$. Let $`|\omega_i|\le\kappa_0/P`$.

(a) $`W^-(-T,\theta,\omega)`$ exists for $`|\mathrm{Im}\,\theta|\le\frac18`$, is analytic in $`(\theta,\omega)`$, and

```math
|W^-|+|W^-_\theta|\le\frac C{\omega_r\langle T\rangle^2},\qquad|W^-_\omega|+|W^-_{\omega\theta}|\le\frac C{\omega_r\langle T\rangle}. \tag{5.6}
```

(b) For real $`\omega`$ also $`|W^-_{\omega\omega}|+|W^-_{\omega\omega\theta}|\le C\log P`$.

(c) For the parabola, $`T\ge T_0`$ and real $`\omega\ge0.09`$, the function $`W^-(-T,\theta,\omega)`$ exists, is analytic in $`\theta`$ and has a continuous derivative $`W^-_\omega`$, which is also analytic in $`\theta`$. The bounds (5.6) hold.

(d) For fixed $`T\ge T_0`$ and $`\Omega\lt \infty`$ the functions $`W^-`$ and $`W^-_\omega`$ of the ellipse at $`t=-T`$ converge as $`e\to1`$ to those of the parabola, together with all their $`\theta`$ derivatives, uniformly for real $`\theta`$ and $`\omega\in[0.09,\Omega]`$.

The same holds for $`W^+(T,\cdot)`$. $`T_0`$ can be taken so large that at $`t=\pm T_0`$ and real $`\theta`$ one has $`|W^\pm_{\omega\theta}|\le\frac14`$, $`|W^\pm_\theta|\le0.004`$ for $`\omega\ge0.09`$, and $`\int_{T_0}^\infty gr^{-3}dt\le0.004`$.

No bound on $`W_{\omega\omega}`$ is claimed for the parabola, and none is used.

*Proof.* By (2.3) it is enough to treat $`W^-`$. We treat the ellipse and the parabola together. A *system* is a pair $`(e,X)`$, where $`X=P/2`$ for the ellipse, and $`e=1`$ and $`X\lt \infty`$ is arbitrary for the parabola. For a system let $`w`$ be the solution of (2.2) on the real interval $`[-X,-T]`$ with $`w_k(-X)=w_k^{ad}(-X)`$ for all $`k`$. For the ellipse this is $`W^-`$. Let $`|\omega_i|\lt 2\kappa_0/P`$ for the ellipse, and $`|\omega_i|\lt \kappa_0/X`$ for the parabola. In both cases $`\int|\omega_i|dx\le\kappa_0=\frac1{32}`$. For a sequence $`h=(h_k)`$ and a width $`\delta\ge0`$ put

```math
n_\delta(h)=\sum_{k\ne0}|k||h_k|e^{2|k|\delta},\qquad n^1_\delta(h)=\sum_{k\ne0}k^2|h_k|e^{2|k|\delta}.
```

If $`\delta\lt \delta'`$ then $`n^1_\delta(h)\le\frac1{2e_0(\delta'-\delta)}n_{\delta'}(h)`$ with $`e_0=2.718\ldots`$, because $`ke^{-2k(\delta'-\delta)}\le\frac1{2e_0(\delta'-\delta)}`$. From $`|j+l|\le|j|+|l|`$ we get for all sequences $`h,h'`$

```math
\sum_{k\ne0}|k|e^{2|k|\delta}\sum_{j+l=k}|jl||h_j||h'_l|\le n^1_\delta(h)n_\delta(h')+n_\delta(h)n^1_\delta(h'). \tag{5.7}
```

All constants $`C`$ below are independent of the system, of $`T`$ and of $`\omega`$.

*Step 1, bound for $`w`$.* Use Lemma 4.1 with $`\nu=1`$, $`d_0=1`$, $`\lambda=|\omega_i|`$. On the real line $`\varrho\ge\sigma_e\ge c`$, so by (3.2) $`|a|\le C\langle x\rangle^{-2}`$ and $`|a'|\le C\langle x\rangle^{-3}`$. As in the proof of Lemma 5.1, $`w^{lin}=w^{ad}+q`$ with $`|q_{\pm1}|\le C\omega_r^{-1}\int_{-X}^x|a'|\le C\omega_r^{-1}\langle x\rangle^{-2}`$. So $`\mathbf b\le C\omega_r^{-1}\langle x\rangle^{-2}`$ and $`\int\mathbf b\le C/(\omega_r\langle T\rangle)`$. This is as small as we like if $`T_0`$ (first case) or $`\omega_1`$ (second case) is large. Then $`\rho\le C\omega_r^{-2}\langle x\rangle^{-3}`$, and the final width is at least $`\frac12`$. Hence

```math
n_{1/2}(w)\le C_1\omega_r^{-1}\langle x\rangle^{-2},\qquad n_{1/2}(w-w^{ad})\le C_1\omega_r^{-1}\langle x\rangle^{-2}. \tag{5.8}
```

We take $`T_0`$ and $`\omega_1`$ so large that also $`\int_{-X}^{-T}n_{1/2}(w)dx\le\frac1{64}`$. From $`w_0'=2\sum_{j+l=0}jlw_jw_l`$ and $`w_0(-X)=0`$ we get $`|w_0|\le C\omega_r^{-2}\langle x\rangle^{-3}`$. On $`|\mathrm{Im}\,\theta|\le\frac18`$ we have $`|e^{2ik\theta}|\le e^{|k|/4}`$, so this gives the first bound in (5.6) for the system.

*Step 2, first derivative.* By remark (ii) after Lemma 4.1 $`w`$ is analytic in $`\omega`$ on the open range of $`\omega_i`$ above. By Cauchy's formula $`v=\partial_\omega w`$ satisfies $`n_{1/2}(v)\lt \infty`$, locally uniformly in $`x`$, on every smaller range. This finiteness is only used to justify the differential inequality. Its size does not enter. Differentiating (2.2) gives

```math
v_k'+2ik\omega v_k=-2ikw_k+4\sum_{j+l=k}jl\,v_jw_l .
```

Put $`v^{ad}=\partial_\omega w^{ad}=-w^{ad}/\omega`$ and $`z=v-v^{ad}`$. Since $`2ik\omega v^{ad}_k=-2ikw^{ad}_k`$, for $`k\ne0`$

```math
z_k'+2ik\omega z_k=-(v_k^{ad})'-2ik(w_k-w_k^{ad})+4\sum_{j+l=k}jl(v^{ad}_j+z_j)w_l,\qquad z_k(-X)=0. \tag{5.9}
```

Let $`\delta(-X)=\frac38`$ and $`\delta'=-2n_{1/2}(w)-|\omega_i|`$. Then $`\delta\ge\frac38-\frac1{32}-\frac1{32}\gt \frac14`$ on the whole interval. Put $`\zeta(x)=n_{\delta(x)}(z(x))`$. The term $`2|k||\omega_i||z_k|`$ from the propagator and the terms with $`n^1_\delta(z)`$ from (5.7) contribute to $`\zeta'`$ at most $`(2|\omega_i|+4n_\delta(w))n^1_\delta(z)`$, and the change of the width contributes $`2\delta'n^1_\delta(z)`$. The sum of these is at most 0. What remains is

```math
\zeta'\le n_\delta((v^{ad})')+2n^1_\delta(w-w^{ad})+4n^1_\delta(v^{ad})n_\delta(w)+4n_\delta(v^{ad})n^1_\delta(w)+4n^1_\delta(w)\,\zeta .
```

Since $`\delta\le\frac38\lt \frac12`$, (5.8) bounds $`n^1_\delta(w)`$ and $`n^1_\delta(w-w^{ad})`$ by $`C\omega_r^{-1}\langle x\rangle^{-2}`$. Also $`n_\delta(v^{ad})+n^1_\delta(v^{ad})\le C\omega_r^{-2}\langle x\rangle^{-2}`$ and $`n_\delta((v^{ad})')\le C\omega_r^{-2}\langle x\rangle^{-3}`$. With $`\omega_r\ge0.09`$ this is $`\zeta'\le C\omega_r^{-1}\langle x\rangle^{-2}(1+\zeta)`$, $`\zeta(-X)=0`$. By Gronwall's inequality $`\zeta\le C\omega_r^{-1}\langle x\rangle^{-1}`$, and so

```math
n_{1/4}(v)\le C_2\,\omega_r^{-1}\langle x\rangle^{-1}. \tag{5.10}
```

Finally $`v_0'=4\sum_{j+l=0}jlv_jw_l`$ and $`v_0(-X)=0`$ give $`|v_0|\le C\omega_r^{-2}\langle x\rangle^{-2}`$. On $`|\mathrm{Im}\,\theta|\le\frac18`$ we get the second bound in (5.6), since $`|W_{\omega\theta}|\le2n_{1/8}(v)`$. This proves (a).

*Step 3, second derivative.* Let $`\omega`$ be real and $`u=\partial_\omega^2w`$, which is again finite in the norms by Cauchy's formula. Then

```math
u_k'+2ik\omega u_k=-4ikv_k+4\sum_{j+l=k}jl(u_jw_l+v_jv_l),\qquad u(-X)=2w^{ad}(-X)/\omega^2 .
```

Take the width $`\delta(-X)=\frac3{16}`$, $`\delta'=-2n_{1/2}(w)`$, so $`\delta\ge\frac3{16}-\frac1{32}\gt \frac18`$. As in step 2, the terms with $`n^1_\delta(u)`$ cancel or are negative. By (5.10) and $`\delta\le\frac3{16}\lt \frac14`$ we have $`n^1_\delta(v)\le C\omega^{-1}\langle x\rangle^{-1}`$. So

```math
n_\delta(u)'\le C\omega^{-1}\langle x\rangle^{-1}+C\omega^{-2}\langle x\rangle^{-2}+C\omega^{-1}\langle x\rangle^{-2}n_\delta(u).
```

Gronwall's inequality gives $`n_{1/8}(u)\le C\log(2+X)`$. The equation $`u_0'=4\sum_{j+l=0}jl(u_jw_l+v_jv_l)`$ gives the same bound for $`u_0`$. For the ellipse $`X=P/2`$. This proves (b).

*Step 4, comparison of two systems.* Let $`(e_1,X_1)`$ and $`(e_2,X_2)`$ be systems, $`\omega\ge0.09`$ real, and $`T\lt X\le\min(X_1,X_2)`$. Denote the quantities by upper indices. Put $`\Delta_X=\sup_{[-X,-T]}|a^1-a^2|`$, $`y=w^1-w^2`$ and $`\chi=v^1-v^2`$. For $`k\ne0`$

```math
y_k'+2ik\omega y_k=2\sum_{j+l=k}jl(w^1_j+w^2_j)y_l+\tfrac g4\big(\delta_{k,1}(\bar a^1-\bar a^2)+\delta_{k,-1}(a^1-a^2)\big).
```

Take the width $`\frac7{16}`$ at $`-X`$ and $`\delta'=-n_{1/2}(w^1)-n_{1/2}(w^2)`$, so $`\delta\ge\frac7{16}-\frac1{32}\gt \frac38`$. As before $`n_\delta(y)'\le C\langle x\rangle^{-2}n_\delta(y)+C\Delta_X`$, and $`n(y)\le CX^{-2}`$ at $`-X`$ by (5.8). Hence

```math
\sup_{[-X,-T]}n_{3/8}(y)\le C(X^{-2}+X\Delta_X). \tag{5.11}
```

The derivatives satisfy

```math
\chi_k'+2ik\omega\chi_k=-2iky_k+4\sum_{j+l=k}jl(\chi_jw^1_l+v^2_jy_l).
```

Take the width $`\frac3{16}`$ at $`-X`$ and $`\delta'=-2n_{1/2}(w^1)`$, so $`\delta\gt \frac18`$. By (5.10) and (5.11), $`n_\delta(\chi)'\le C\langle x\rangle^{-2}n_\delta(\chi)+C(X^{-2}+X\Delta_X)`$, and $`n(\chi)\le CX^{-1}`$ at $`-X`$. The interval has length at most $`X`$, so

```math
\sup_{[-X,-T]}n_{1/8}(\chi)\le C(X^{-1}+X^2\Delta_X). \tag{5.12}
```

The modes $`k=0`$ satisfy the same bounds, since $`y_0'=2\sum_{j+l=0}jl(w^1_j+w^2_j)y_l`$, $`\chi_0'=4\sum_{j+l=0}jl(\chi_jw_l^1+v_j^2y_l)`$, and at $`-X`$ they are at most $`CX^{-3}`$ and $`CX^{-2}`$. (For $`\chi_0`$ the second term is at most $`C(X^{-2}+X\Delta_X)`$ and is integrated over a length at most $`X`$.)

*Step 5, conclusion.* Take two parabolic systems with $`X_1,X_2\ge X`$. Then $`\Delta_X=0`$. By (5.11) and (5.12) $`w`$ and $`v`$ at each $`x\le-T`$ are Cauchy sequences as $`X\to\infty`$, uniformly in $`\omega\ge0.09`$. Let $`w^\infty`$ and $`v^\infty`$ be the limits. They solve the same equations, satisfy (5.8) and (5.10), and are continuous in $`\omega`$. Since derivatives converge uniformly, $`v^\infty=\partial_\omega w^\infty`$. This $`w^\infty`$ is the function $`W^-`$ of the parabola. Indeed, the solution of Lemma 4.1 started at $`-\infty`$ satisfies (5.8) too, and the estimate for $`y`$ with $`\Delta_X=0`$ and $`X\to\infty`$ shows that two solutions with (5.8) agree. This proves (c). For (d) compare the ellipse with the parabola, first letting $`X_2\to\infty`$ in (5.11) and (5.12). For fixed $`X`$ we have $`\Delta_X\to0`$ as $`e\to1`$. Indeed, by (3.1) $`dt/dD`$ converges uniformly on compact sets to a positive function, so $`D(t)`$ converges uniformly on $`[-X,0]`$, and then so does $`a`$. So the upper limits of $`n_{3/8}(y)`$ and $`n_{1/8}(\chi)`$ at $`-T`$ are at most $`CX^{-2}`$ and $`CX^{-1}`$. Let $`X\to\infty`$. Then $`W^-`$ and $`W^-_\omega`$ converge uniformly on $`|\mathrm{Im}\,\theta|\le\frac18`$, and Cauchy's estimate gives the convergence of the $`\theta`$ derivatives for real $`\theta`$. The last statement on $`T_0`$ follows from (5.6) and $`r^{-3}\le C\langle t\rangle^{-2}`$. $`\square`$

## 6. The kick law

Assume (5.1) and $`\kappa\le\kappa_1`$. Put $`\eta_1=-\frac12\log\mu_*=\frac12\log(\omega_r^{1/2}/\kappa)`$. Let $`\eta(s)=\eta_1`$ for $`s\in[\frac12,s_1]`$, $`\eta(s)=2\eta_1s`$ for $`|s|\le\frac12`$, $`\eta(s)=-\eta_1`$ for $`s\in[-s_1,-\frac12]`$, and $`\mu(s)=e^{-2\eta(s)}`$. These weights are admissible in Section 5. Write $`A(is,\theta)=\sum_{k\ne0}\alpha_k(s)e^{2ik\theta}`$ for the function in (2.7). Then $`\sum|\alpha_k(s)|\mu(s)^ke^{|k|}\le N(s):=N^+(s)+N^-(s)`$. Put

```math
\vartheta=\kappa+\frac1{\kappa\omega_r}+\frac{1}{\kappa\omega_r^{1/2}} .
```

**Lemma 6.1 (straightening).** There is an analytic function $`\xi(s,\theta)`$ on $`|s|\le s_1`$, $`|\mathrm{Im}\,\theta-\eta(s)|\lt \frac14`$, with period $`\pi`$ in $`\theta`$, such that $`X_s(\theta)=\theta-i\omega s+\xi(s,\theta)`$ satisfies $`X_t+(\omega+A)X_\theta=0`$ along $`t=is`$. It satisfies $`|\xi|+|\xi_\theta|\le C\vartheta`$, and $`\xi(0,\cdot)`$ has mean value zero. For real $`\omega`$ the map $`X_0`$ is real on the real line.

*Proof.* The equation is $`\xi_s=-i\omega\xi_\theta-iA(1+\xi_\theta)`$. In coefficients, $`\xi_k'=2k\omega\xi_k-i[A(1+\xi_\theta)]_k`$. We solve

```math
\xi_k(s)=i\int_s^{s_1}e^{-2k\omega(s'-s)}[\cdot]_kds'\ (k\gt 0),\quad\xi_k(s)=-i\int_{-s_1}^se^{2k\omega(s-s')}[\cdot]_kds'\ (k\lt 0),\quad\xi_0(s)=-i\int_0^s[\cdot]_0ds'.
```

Use the norm $`\|h\|_*=\sum_k\sup_s\mu(s)^k|h_k(s)|e^{|k|/2}`$, which is submultiplicative. We have $`\|A\|_*\le\sum_ke^{-|k|/2}\sup_sN(s)\le C(\kappa\omega_r+\kappa^{-1})`$ by (5.3). The weight satisfies $`\mu(s)^k/\mu(s')^k\le e^{4|k|\eta_1|s-s'|}`$ and $`2\eta_1\le\omega_r/2`$. So for $`k\neq0`$ the integral operators, multiplied by $`2|k|`$, have norm at most $`\frac{1}{\omega_r-2\eta_1}\le\frac2{\omega_r}`$. Therefore $`\xi_\theta`$ solves a linear fixed point equation $`\xi_\theta=\mathcal L(A(1+\xi_\theta))`$ with $`\|\mathcal L(Ah)\|_*\le C(\kappa+\frac1{\kappa\omega_r})\|h\|_*`$. For small $`\kappa`$ and then large $`\omega_r`$ it has a unique solution, with $`\|\xi_\theta\|_*\le C\vartheta`$. The mean mode obeys $`|\xi_0(s)|\le\left|\int_0^s|[A\xi_\theta]_0|ds'\right|\le C\vartheta\int N\le C\vartheta`$ by (5.4). For real $`\omega`$ we have $`A(-is,\bar\theta)=\overline{A(is,\theta)}`$, and the system for $`\xi`$ has the same symmetry. By uniqueness $`\xi(-s,\bar\theta)=\overline{\xi(s,\theta)}`$, so $`\xi(0,\cdot)`$ is real on the real line. $`\square`$

**Lemma 6.2.** Let $`Y_1=\omega_rs_1-\eta_1`$. There is an analytic function $`G`$ with $`G(X+\pi)=G(X)`$ on $`|\mathrm{Im}X|\lt Y_1+\frac18`$ such that $`D(is,\theta,\omega)=G(X_s(\theta))`$ for $`|\mathrm{Im}\theta-\eta(s)|\lt \frac18`$. The Fourier coefficients of $`G'`$ satisfy $`G'_0=0`$ and

```math
|G'_k|\le C(\kappa\omega_r+\kappa^{-1})e^{-2|k|Y_1}. \tag{6.1}
```

*Proof.* $`X_s`$ is injective on its strip, since the strip is convex and $`|\xi_\theta|\le C\vartheta\lt \frac12`$. Its image contains $`T_s=\{|\mathrm{Im}X-(\eta(s)-\omega_rs)|\lt \frac18+\frac1{16}\}`$ if $`\vartheta`$ is small. (A real shift $`\omega_is`$ does not matter.) On $`T_s`$ put $`G_s=D(is,X_s^{-1}(\cdot))`$. By (2.7) and Lemma 6.1, $`\partial_sG_s(X)=0`$. The centre $`\eta(s)-\omega_rs`$ of $`T_s`$ is a decreasing function of $`s`$, because $`2\eta_1\lt \omega_r`$. So for fixed $`X`$ the set of $`s`$ with $`X\in T_s`$ is an interval, and the $`G_s`$ are restrictions of one analytic function $`G`$ on the union of the $`T_s`$. At $`s=\pm s_1`$ the centre is $`\mp Y_1`$. There $`|D_\theta|\le2N(\pm s_1)\le C(\kappa\omega_r+\kappa^{-1})`$ on $`|\mathrm{Im}\theta-\eta(s)|\leq\frac14`$, and $`G'=D_\theta/X_\theta`$. The coefficient formula on $`\mathrm{Im}X=-Y_1`$ for $`k\gt 0`$ and on $`\mathrm{Im}X=Y_1`$ for $`k\lt 0`$ gives (6.1). $`G'_0=0`$ since $`G`$ is periodic. $`\square`$

Note $`e^{-2Y_1}=e^{-2\omega_r\sigma_e+2}\mu_*^{-1}\le C\kappa^{-1}\omega_r^{1/2}e^{-b\omega_r}`$.

**Lemma 6.3 (first harmonic).** For real $`\omega`$ in (5.1)

```math
G_1'=-\tfrac{i}{2}c_*\omega^{3/2}e^{-b\omega}\,(1+\epsilon),\qquad|\epsilon|\le C\vartheta+C\kappa^{-3}\omega^{-2}\log\omega+C\kappa^{-3}P^{-3/2}+o(1),
```

where $`o(1)\to0`$ as $`\omega\to\infty`$, $`e\to1`$, for fixed $`\kappa`$, and $`C\vartheta`$ is used with $`\kappa^{2}\omega\ge1`$.

*Proof.* Substitute $`X=X_{s_1}(\theta)`$ in $`G_1'=\frac1\pi\int G'(X)e^{-2iX}dX`$, with $`\theta`$ on $`\mathrm{Im}\theta=\eta_1`$:

```math
G_1'=\frac{e^{-2\omega s_1}}{\pi}\int D_\theta(is_1,\theta)e^{-2i\theta}e^{-2i\xi(s_1,\theta)}d\theta .
```

Replacing $`e^{-2i\xi}`$ by 1 costs at most $`C(\kappa\omega+\kappa^{-1})\mu_*^{-1}\vartheta\,e^{-2\omega s_1}`$. The remaining integral is $`2i`$ times the first coefficient of $`D(is_1,\cdot)`$. That coefficient is $`D_1^{lin}+R_1^+-R_1^-`$, and by (5.5) the last two terms are at most $`C\mu_*^{-1}(\kappa^2\omega+\kappa^{-2}\omega^{-1}\log\omega+\kappa^{-2}P^{-3/2})`$. As shown below, $`|D_1^{lin}|\geq c\,\omega^{3/2}=c\,\mu_*^{-1}\kappa\omega`$. The relative errors are therefore at most $`C(1+\frac1{\kappa^2\omega})\vartheta`$ and $`C(\kappa+\kappa^{-3}\omega^{-2}\log\omega+\kappa^{-3}P^{-3/2})`$.

*The linear term.* With $`q`$ as in Lemma 5.1 and its analogue for $`W^+`$, at $`t=is_1`$

```math
D_1^{lin}=e^{-2i\omega t}\int_{-P/2}^{P/2}e^{2i\omega u}(w_1^{ad})'(u)\,du,\qquad(w_1^{ad})'=\frac{g}{8i\omega}\bar a' .
```

Move the path to height $`s_1`$. The two vertical pieces contribute at most $`Ce^{2\omega s_1}P^{-3}\omega^{-2}\le CP^{-7/4}`$. On the horizontal piece put $`u=i\sigma_e+\zeta/\omega`$, $`\mathrm{Im}\zeta=-1`$. The contribution is

```math
\frac{g}{8i}\,\omega^{3/2}\,e^{-2}\int_{\mathrm{Im}\zeta=-1}e^{2i\zeta}\,\omega^{-7/2}\bar a'(i\sigma_e+\zeta/\omega)\,d\zeta .
```

By (3.2) the integrand is at most $`C|\zeta|^{-7/2}`$ for $`|\zeta|\le\omega`$ and at most $`C\omega^{-7/2}\langle\zeta/\omega\rangle^{-3}`$ beyond. The second part contributes $`O(\omega^{-5/2})`$. By (3.3), dominated convergence and one integration by parts the integral tends to

```math
-2i\int_{\mathrm{Im}\zeta=-1}e^{2i\zeta}\tfrac12\Big(\frac{i\zeta}{\sqrt2}\Big)^{-5/2}d\zeta=-2i\cdot2^{1/4}\cdot\frac{2\pi\,2^{3/2}}{\Gamma(5/2)}=-2i\sqrt2\,\frac{4\sqrt\pi}3(2\sqrt2)^{3/2}.
```

Here we used $`\frac1{2\pi i}\int_{\mathrm{Re}\,y=1}e^{2y}y^{-5/2}dy=2^{3/2}/\Gamma(5/2)`$ with $`y=i\zeta`$ and $`\Gamma(5/2)=\frac{3\sqrt\pi}4`$. Both sides equal $`-2i\cdot15.898\ldots`$. So $`D_1^{lin}=-\frac{c_*}{4}\omega^{3/2}e^{-2}(1+o(1))`$. Multiply by $`2ie^{-2\omega s_1}=2ie^{2}e^{-2\omega\sigma_e}`$ and use $`\omega(\sigma_e-\sigma)\to0`$. $`\square`$

**Proof of Theorem 2, and two bounds.** Let $`|\mathrm{Im}\theta|\le\frac18`$. By Lemma 6.2 at $`s=0`$, $`D_\theta(0,\theta,\omega)=G'(X_0(\theta))X_0'(\theta)`$ with $`X_0(\theta)=\theta+O(\vartheta)`$. The harmonics $`|k|\ge2`$ of $`G'`$ contribute at most $`C_\kappa\omega_r^{2}e^{-2b\omega_r}`$ by (6.1). Hence for all $`\omega`$ in (5.1), complex or not,

```math
|D_\theta(0,\theta,\omega)|\le C_\kappa\,\omega_r^{3/2}e^{-b\omega_r}. \tag{6.2}
```

For real $`\omega`$ the function $`G'`$ is real on the real line, so $`G'_{-1}=\overline{G_1'}`$ and Lemma 6.3 gives

```math
D_\theta(0,\theta,\omega)=c_*\omega^{3/2}e^{-b\omega}(\sin2\theta+E_1),\qquad\sup_{|\mathrm{Im}\theta|\le1/8}|E_1|\le C(|\epsilon|+\vartheta)+C_\kappa\omega^{1/2}e^{-b\omega}. \tag{6.3}
```

Given $`\delta`$, choose $`\kappa`$ small, then $`\omega`$ and $`P`$ large. Then $`|E_1|\le\delta`$. By Cauchy's estimate its real derivatives are at most $`C\delta`$. At $`t=0`$, (2.6) and (5.6) give $`K=-D_\theta(0,\theta,\omega)(1+O(1/\omega))`$, and (2.4) gives $`\varphi=\theta+O(1/\omega)`$. Both relations hold in a complex strip of fixed width, so also for the derivatives. This is Theorem 2. $`\square`$

## 7. The barrier: $`\limsup M(e)/\log P\le1/b`$

Let $`0\lt \epsilon\lt \frac1{8b}`$ and $`\omega^*=(\frac1b+\epsilon)\log P`$. Fix one admissible $`\kappa`$. Put $`Y=P(\omega-\omega^*)`$ and consider complex $`(\varphi,Y)`$ with $`|\mathrm{Im}\varphi|\le\frac1{16}`$, $`|\mathrm{Im}Y|\le\frac{\kappa_0}2`$, $`|\mathrm{Re}Y|\le10`$. These $`\omega`$ satisfy (5.1) for $`e`$ close to 1. Use (2.4) to (2.6) at $`t=0`$.

By (5.6) the equation $`\varphi=\theta+W^-_\omega(0,\theta,\omega)`$ has a unique solution $`\theta=\varphi+O(1/\omega^*)`$, by contraction. By (6.2), $`|D_\theta|\le C\,(\log P)^{3/2}P^{-1-b\epsilon}`$. So (2.6) has a unique small solution $`K`$ with $`|K|\le P^{-1-b\epsilon/2}`$, again by contraction, since $`|W^+_{\theta\omega}|\le C/\omega^*`$. Therefore

```math
Y'=Y+O(P^{-b\epsilon/2}),\qquad\varphi'=\varphi+P\omega^*+Y+O\Big(\frac1{\log P}\Big),
```

with error terms that are analytic on this complex domain, whose size does not depend on $`e`$. By Cauchy's estimates the errors tend to 0 in $`C^4`$ on the real annulus $`|Y|\le7`$.

We quote the small twist theorem in the form of Theorem 2 in Section 4 of arXiv:1304.8017 (there attributed to Moser and Herman). For a map $`x_1=x+c+\alpha(y)+R_1`$, $`y_1=y+R_2`$ of $`\mathbb T\times[y_-,y_+]`$, $`y_+-y_-\ge\frac32`$, with $`\alpha'`$ between two positive constants, with the intersection property, and with $`R_1,R_2`$ small in $`C^4`$, there is an invariant curve. The smallness does not depend on $`c`$. We use it with $`x=\varphi/\pi`$, $`y=Y/\pi\in[-2,2]`$, $`\alpha(y)=y`$, $`c=P\omega^*/\pi`$. The intersection property holds because $`\mathcal R`$ is exact symplectic. So for $`e`$ close to 1 the return map has an essential invariant curve in $`|\omega-\omega^*|\le7/P`$.

In the coordinates $`(\theta,p)`$ at apoapsis this curve lies in $`|p-\omega^*|\le1`$. The Poincaré map on the whole cylinder $`\{(\theta,p)\}`$ is a homeomorphism which moves $`p`$ by a bounded amount, so it preserves both ends and hence each component of the complement of the curve. An orbit with $`p(0)=0`$ has $`p(P/2)\le\int_0^{\infty}gr^{-3}dt\le C\lt \omega^*-1`$, so it starts below the curve and stays below at every later apoapsis. Thus $`M(e)\le(\frac1b+\epsilon)\log P+1`$. Let $`e\to1`$, then $`\epsilon\to0`$. $`\square`$

## 8. Theorem 3 for $`\omega\ge8`$

Here $`e=1`$, $`t=\sqrt2(D+D^3/3)`$, $`\bar a=(1+iD)^{-5}(1-iD)^{-1}`$, $`a=(1+iD)^{-1}(1-iD)^{-5}`$. $`D`$ is $`\tan(f/2)`$.

**8.1 Geometry.** Let $`\mathrm{Re}\,t\le0`$ and $`0\le\mathrm{Im}\,t\lt \sigma`$. Then $`D=x+iv`$ with $`x\le0`$, $`0\le v\lt 1`$, and $`\mathrm{Im}\,t=\sqrt2(v(1+x^2)-v^3/3)`$. (For fixed $`x`$ this increases in $`v\in[0,1]`$ and at $`v=1`$ is at least $`\sigma`$.) Put

```math
h=|1-iD|,\quad q=\tfrac13|2-iD|,\quad\varrho=|t-i\sigma|=\sqrt2\,|D-i|^2q .
```

The last identity is the factorisation $`t-i\sigma=\sqrt2\,i\,\delta^2(1-\frac{i\delta}3)`$, $`\delta=D-i`$. We have $`h\ge1+v\geq1`$, $`\frac h3\le q\le\frac{h+1}3`$, and $`|D-i|^2=h^2-4v\in[h^2-4,h^2]`$.

**Lemma 8.1.** $`|\bar a|\le2^{1/4}\varrho^{-5/2}(1+0.27\varrho)^{1/2}`$ and $`|\bar a'|\le3\cdot2^{1/4}\varrho^{-7/2}(1+0.27\varrho)^{1/2}`$.

*Proof.* From the definitions $`|\bar a|=2^{5/4}q^{5/2}h^{-1}\varrho^{-5/2}`$. Differentiating, $`|\bar a'|\le|\bar a|\big(\frac5{|\delta|}+\frac1h\big)\frac1{\sqrt2|\delta|h}\le|\bar a|\frac{6}{\sqrt2|\delta|^2h}=|\bar a|\frac{6q}{\varrho h}`$, because $`|\delta|\le h`$. Let $`h\in[1,2]`$. The function $`((h+1)/3)^{5/2}/h`$ is increasing there, so it is at most $`\frac12`$. The function $`((h+1)/3)^{7/2}/h^2`$ first decreases and then increases, so it is at most the larger of its end values, which is $`\frac14`$. Let $`h\ge2`$. Then $`\frac{h+1}{3h}\le\frac12`$, so the two functions are at most $`\frac12m`$ and $`\frac14m`$ with $`m=((h+1)/3)^{3/2}`$. It remains to see $`m^2\le1+0.27\varrho`$. We have $`\varrho\ge\frac{\sqrt2}3h(h^2-4)`$. The cubic polynomials $`((h+1)/3)^3`$ and $`1+0.27\frac{\sqrt2}{3}h(h^2-4)`$ have at $`h=2`$ the values $`1,1`$, first derivatives $`1`$ and $`1.018\ldots`$, second derivatives $`\frac23`$ and $`1.52\ldots`$, third derivatives $`\frac29`$ and $`0.76\ldots`$. So the first is at most the second for $`h\ge2`$. $`\square`$

**8.2 The linear solution.** On the line $`\mathrm{Im}\,t=s`$, $`\mathrm{Re}\,t=x\le0`$, let $`w_1^{lin}(t)=\frac g4\int_{-\infty}^te^{-2i\omega(t-u)}\bar a\,du`$ and similarly for $`w_{-1}^{lin}`$. One integration by parts gives $`|w^{lin}_{1}|\le b_1:=\frac g{8\omega}(|\bar a|+\int_{-\infty}^x|\bar a'|)`$, and $`|w^{lin}_{-1}|\leq b_{-1}:=\frac g{8\omega}\cdot2\int_{-\infty}^x|a'|`$, because $`|a|\le\int|a'|`$. Also $`|w_{-1}^{lin}|\le\frac g4\int|a|`$. Put $`\tau=\sigma-s`$, so $`\varrho^2=x^2+\tau^2`$, and use $`(1+0.27\varrho)^{1/2}\le1+0.135\varrho`$. With $`J_m=\int_0^\infty(1+u^2)^{-m/2}du`$ and $`\int_x^\infty(\tau^2+u^2)^{-m/2}du\le J_m(\tau^2+x^2)^{-(m-1)/2}`$ for $`x\ge0`$ (since $`(x+u)^2\ge x^2+u^2`$), and with $`C_\omega=\frac{g}{8\omega}2^{1/4}`$,

```math
b_1\le C_\omega(k_1\varrho^{-5/2}+k_2\varrho^{-3/2}),\quad k_1=1+3J_{7/2},\ k_2=0.135(1+3J_{5/2}).
```

This gives closed upper bounds for $`B_+=\int b_1`$, $`\int b_1^2`$, $`\int|x|b_1^2`$, $`\sup b_1`$ and $`\sup|x|b_1`$. For instance

```math
B_+\le C_\omega\big[(J_{5/2}+2)\tau^{-3/2}+0.135(J_{3/2}+6)\tau^{-1/2}\big].
```

For $`a`$ we use the curve $`\mathrm{Im}\,t=s`$ in the $`D`$ plane. With $`l=|4+6iD|`$ one finds $`|da/dD|=l\,h^{-6}|\delta|^{-2}`$, $`|dt|=\sqrt2|\delta|h|dD|`$ and $`|a|=|\delta|^{-1}h^{-5}`$. Since $`|x|\le\varrho=\sqrt2|\delta|^2q`$ (here $`x=\mathrm{Re}\,t`$),

```math
B_-:=\int b_{-1}dx=\frac{g}{4\omega}\int|x||a'|dx\le\frac{g}{8\omega}\,2\sqrt2\int q\,l\,h^{-6}|dD|,
```

```math
\sup b_{-1}\le\frac{g}{8\omega}\,2\int l\,h^{-6}|\delta|^{-2}|dD|,\qquad\sup|w^{lin}_{-1}|\le\frac g4\sqrt2\int h^{-4}|dD| .
```

The first and third integrands are bounded, also at $`D=i`$. Along the curve $`|dv/dx|\le1`$. Indeed, with $`m=1-v\in(0,1]`$, the equation of the curve is $`m^2(1-\frac m3)=x^2(1-m)+\frac\tau{\sqrt2}`$, so $`m\ge|x|\sqrt{1-m}`$ and $`|dv/dx|=\frac{2|x|(1-m)}{x^2+2m-m^2}\le\frac{2\sqrt{1-m}}{2-m}\le1`$. (In these formulas the letter $`x`$ in the curve $`D=x+iv`$ is $`\mathrm{Re}D`$.) The program evaluates upper sums of these integrals for whole intervals of $`s`$, using that $`v`$ is monotone in $`|\mathrm{Re}D|`$ and in $`s`$. The sums run over $`|\mathrm{Re}D|\le50`$. For $`X=|\mathrm{Re}D|\ge50`$ we have $`h\ge X`$, $`|\delta|\ge X`$, $`q\le\frac{X+3}3`$, $`l\le6X+4`$ and $`|dD|\le\sqrt2\,dX`$. So $`qlh^{-6}\le14X^{-4}`$, $`lh^{-6}|\delta|^{-2}\le7X^{-7}`$ and $`h^{-4}\le X^{-4}`$, and the tails are at most $`\frac{14\sqrt2}{3\cdot50^3}`$, $`\frac{7\sqrt2}{6\cdot50^6}`$ and $`\frac{\sqrt2}{3\cdot50^3}`$. The constants are enclosed in intervals. $`J_{3/2},J_{5/2},J_{7/2}`$ are expressed by $`\Gamma(\frac14)=(2\pi)^{3/4}\,\mathrm{agm}(1,\sqrt2)^{-1/2}`$ and $`\Gamma(\frac34)=\pi\sqrt2/\Gamma(\frac14)`$, and the iterates of the arithmetic-geometric mean enclose their limit.

**8.3 Existence.** Apply Lemma 4.1 with $`\lambda=0`$, constant $`\nu=\mu`$, and $`E_0=e^{2d_0}`$. We have $`\int\mathbf b\le B:=E_0(\mu B_++\mu^{-1}B_-)`$. Since $`b_{-1}`$ is nondecreasing in $`x`$, $`|x|b_{-1}(x)\le B_-`$, and therefore

```math
\int|x|\mathbf b^2\le\mathcal X:=E_0^2\Big(\mu^2\int|x|b_1^2+2\sup(|x|b_1)B_-+\mu^{-2}B_-^2\Big).
```

In the same way $`\int\mathbf b^2\le E_0^2\big(\mu^2\int b_1^2+2\sup(b_1)B_-+\mu^{-2}\sup(b_{-1})B_-\big)`$, and $`\sup\rho\le4e^{4B}\int\mathbf b^2`$. Since $`\int\rho\,dx\le4e^{4B}\int|x|\mathbf b^2`$, the functions $`W^\pm`$ exist on the line if

```math
2B+8e^{4B}\mathcal X\lt d_0. \tag{8.1}
```

**8.4 The first harmonic.** Let $`s=s_1:=\sigma-3/\omega`$ and $`t=is_1`$. In (4.2) with $`k=1`$ only products with one index $`j\ge2`$ and the other $`1-j\le-1`$ occur. With $`d_1`$ the final width,

```math
\mu|R_1^-|\le4e^{-6d_1}\Big(\int\rho\Big)\big(\sup\rho+E_0\mu^{-1}\sup|w^{lin}_{-1}|\big). \tag{8.2}
```

Here $`j|w_j|\mu^je^{2jd}`$ summed over $`j\ge2`$ is at most $`\rho`$, and $`(j-1)|w_{1-j}|\mu^{1-j}e^{2(j-1)d}`$ is at most the last bracket. The product of the two exponentials is at least $`e^{6d_1}`$. By (2.3) and conjugation $`R_1^+`$ obeys the same bound. The linear part is $`D_1^{lin}=-\frac g4e^{-2i\omega t}I(\omega)`$ with $`I=\int_{\mathbb R}\bar a\,e^{2i\omega u}du`$.

**Lemma 8.2.** With $`\lambda=2\sqrt2\,\omega`$, $`I=\sqrt2e^{-b\omega}\Big[\frac{4\sqrt\pi}3\lambda^{3/2}-\frac{\pi\lambda}3+\epsilon\Big]`$, $`|\epsilon|\le\frac{\sqrt{\pi\lambda}}{36}`$.

*Proof.* In the variable $`D`$, $`I=\sqrt2\int_{\mathbb R}(1+iD)^{-4}e^{i\lambda(D+D^3/3)}dD`$. Put $`D=i+\delta`$. The exponent is $`-\frac{2\lambda}3-\lambda\delta^2+\frac{i\lambda\delta^3}3`$, and $`\frac{2\lambda}3=b\omega`$. So $`I=\sqrt2e^{-b\omega}\int\delta^{-4}e^{-\lambda\delta^2}e^{i\lambda\delta^3/3}d\delta`$ over a line below the pole $`\delta=0`$. Write $`e^{iy}=1+iy+(e^{iy}-1-iy)`$ with $`y=\lambda\delta^3/3`$. For the third part the line can be moved to the real axis, where $`|e^{iy}-1-iy|\le y^2/2`$. It contributes at most $`\frac{\lambda^2}{18}\int\delta^2e^{-\lambda\delta^2}d\delta=\frac{\sqrt{\pi\lambda}}{36}`$. The first part is $`\int\delta^{-4}e^{-\lambda\delta^2}d\delta=\frac{4\sqrt\pi}3\lambda^{3/2}`$ (two integrations by parts). The second is $`\frac{i\lambda}3\int\delta^{-1}e^{-\lambda\delta^2}d\delta=\frac{i\lambda}3\cdot i\pi`$, since the principal value vanishes and the line passes below the pole. $`\square`$

Hence at $`t=is_1`$, $`|D_1^{lin}|=\frac g4e^{b\omega-6}I(\omega)`$, and the first coefficient of $`D(is_1,\cdot)`$ is not zero if

```math
2\mu|R_1^-|_{\text{bound (8.2)}}\lt \mu\,\tfrac g4e^{b\omega-6}I(\omega). \tag{8.3}
```

**8.5 What the program checks.** The parameters $`d_0`$ and $`\mu`$ are proposed by a floating point search. The inequalities are then checked for them in interval arithmetic. All bounds in 8.2 decrease in $`\omega`$ for fixed $`s`$. So existence on the line $`s`$ for some $`\omega_s`$ implies existence for all $`\omega\ge\omega_s`$.

* (a) (8.1) for $`\omega=8`$ and all $`0\le s\le\sigma-\frac38`$ (40 intervals of $`s`$, largest quotient of left and right side $`0.875`$), and for $`s=0`$, $`\mu=1`$ (quotient $`0.866`$).
* (b) (8.1) and (8.3) on the line $`s=\sigma-3/\omega`$ for $`8\le\omega\le400`$ (199 intervals, largest quotient in (8.3) $`0.778`$). At $`\tau=3/\omega`$ each of the five bounds for $`b_1`$ in 8.2 is $`\omega^m`$ times a sum of terms $`c_j\omega^{-j}`$ with $`c_j\ge0`$. For $`\omega\ge8`$ it increases with $`\omega`$, because the terms with positive exponent dominate those with negative exponent. (The program checks the coefficients.) So on each interval of $`\omega`$ these bounds are taken at the right end, the prefactor $`1/\omega`$ of the bounds for $`b_{-1}`$ at the left end, and $`\omega^{3/2}`$ in (8.3) at the left end.
* (c) The same for all $`\omega\ge400`$ (quotient $`0.014`$). Here $`b_{-1}`$ is replaced by the smaller of $`b_{-1}`$ and $`\frac g4\int_{-\infty}^x|a|`$. This is again a nondecreasing bound for $`|w_{-1}^{lin}|`$, and its supremum is at most the third integral, which is bounded in $`\omega`$. Take $`d_0`$ fixed and $`\mu`$ proportional to $`\omega^{-3/4}`$. In terms of $`\omega`$ one has $`B_+\lesssim\omega^{1/2}`$, $`B_-\lesssim\omega^{-1}`$, $`\int|x|b_1^2\lesssim\omega`$, $`\int b_1^2\lesssim\omega^2`$, $`\sup b_1\lesssim\omega^{3/2}`$, $`\sup|x|b_1\lesssim\omega^{1/2}`$, where $`\lesssim`$ means that the bound divided by the power does not increase. So $`B`$ decreases like $`\omega^{-1/4}`$, $`\mathcal X`$ like $`\omega^{-1/2}`$, the bracket in (8.2) grows at most like $`\omega^{3/4}`$ and the right side of (8.3) grows at least like $`\omega^{3/4}`$. The quotient decreases at least like $`\omega^{-1/2}`$, and checking $`\omega=400`$ is enough.

A line $`s\le s_1(\omega)`$ is covered by (a) if $`s\le\sigma-\frac38`$, and otherwise by (b) or (c) at $`\omega_s=3/(\sigma-s)\le\omega`$.

**8.6 Conclusion.** Let $`\omega\ge8`$. By (a) with $`s=0`$, $`\mu=1`$, the functions $`W^\pm(0,\theta,\omega)`$ exist for real $`\theta`$. Suppose $`D_\theta(0,\theta)=0`$ for all real $`\theta`$. All conditions are strict and depend continuously on the right end point of the horizontal path, so $`w_k^-(t)`$ is analytic for $`\mathrm{Re}\,t`$ slightly positive too, and $`w^\pm_k`$ are both analytic in a neighbourhood of the segment from $`0`$ to $`is_1`$. At $`t=0`$ we have $`w_k^+=w_k^-`$ for $`k\ne0`$. By (2.2), which can be differentiated term by term because the series converge locally uniformly, all $`t`$ derivatives of $`w_k^+`$ and $`w_k^-`$ at $`0`$ agree. Hence $`w_k^+=w_k^-`$ on the segment for all $`k\ne0`$. This contradicts (8.3) at $`is_1`$.

So $`D_\theta(0,\cdot)`$ is not identically zero. It has mean value zero, so $`-D_\theta(0,\theta_0)\gt 0`$ for some real $`\theta_0`$. The orbit through $`\theta=\theta_0`$, $`p=\omega+W^-_\theta(0,\theta_0)`$ at $`t=0`$ has incoming spin $`\omega`$. Let $`y(t)=p-\omega-W^+_\theta(t,\theta,\omega)`$ along this orbit. Differentiating and using (2.1) gives $`y'=-W^+_{\theta\theta}y`$, and $`\int_0^\infty\sup_\theta|W^+_{\theta\theta}|dt\lt \infty`$. Since $`y(0)=-D_\theta(0,\theta_0)\gt 0`$, the limit $`y(\infty)`$ is positive, and it equals the outgoing spin minus $`\omega`$. $`\square`$

## 9. Theorem 3 for $`0.181\le\omega\le8.0099`$, and the start

For the parabola let $`F(\theta_0,y)`$ be the outgoing spin of the orbit with $`\theta=\theta_0`$, $`p=y`$ at periapsis. The map $`(t,\theta,p)\to(-t,-\theta,p)`$ sends orbits to orbits. So the incoming spin of the same orbit is $`F(-\theta_0,y)`$. Put $`\theta_*=0.78515625`$. If

```math
F(-\theta_*,y)\gt F(\theta_*,y)\qquad\text{for all }y\in[0.2,8.01], \tag{9.1}
```

then for every value $`\omega`$ of the continuous function $`y\mapsto F(\theta_*,y)`$ on this interval the orbit started from $`(-\theta_*,y)`$ has incoming spin $`\omega`$ and a larger outgoing spin. The program proves (9.1), $`F(\theta_*,0.2)\le0.181`$ and $`F(\theta_*,8.01)\ge8.0099`$. This is Theorem 3 on $`[0.181,8.0099]`$. It also proves $`F(-0.0873,0)\ge0.2175`$, which is Proposition 4.

**9.1 Integration to $`D=3`$.** With $`D=\tan(f/2)`$ as independent variable

```math
\frac{d\theta}{dD}=\sqrt2(1+D^2)p,\qquad\frac{dp}{dD}=\frac{\sqrt2\,g}{(1+D^2)^4}\big(S\cos2\theta-C\sin2\theta\big),\quad C+iS=(1+iD)^4 .
```

The program computes Taylor polynomials of degree 30 in midpoint-radius arithmetic, with explicit terms for rounding. The remainder is bounded as follows. In a complex disc $`|D-D_n|\le R`$ with $`R\lt \varrho_n:=\sqrt{1+D_n^2}`$ we have $`|1+D^2|\le(\varrho_n+R)^2`$, $`|1+D^2|\ge(\varrho_n-R)^2`$, $`|1\pm iD|\le\varrho_n+R`$. If numbers $`A,B_p`$ satisfy

```math
R\sqrt2(\varrho_n+R)^2(|p_n|+B_p)\lt A,\qquad R\sqrt2g(\varrho_n+R)^4(\varrho_n-R)^{-8}\cosh2A\lt B_p,
```

then the solution exists on the disc with $`|\theta-\theta_n|\le A`$, $`|p-p_n|\le B_p`$. (Take the first radius at which one bound fails and integrate along a ray.) So the Taylor terms of order above 30 for a step $`h_n`$ sum to at most $`A\,\beta^{31}/(1-\beta)`$ and $`B_p\beta^{31}/(1-\beta)`$ with $`\beta=h_n/R`$. The derivatives $`\partial\theta/\partial y`$, $`\partial p/\partial y`$ solve the linearised system, which is treated in the same way.

**9.2 From $`D=3`$ to infinity.** Let $`T`$ be the time of $`D=3`$. An orbit has outgoing spin $`\omega`$ exactly when $`p=\omega+W^+_\theta(T,\theta,\omega)`$ at time $`T`$. (If this holds, $`p-\omega=W_\theta^+\to0`$ along the orbit.) Use Lemma 4.1 on $`[T,\infty)`$ with $`\nu=1`$, $`d_0=\frac14`$. For $`D\ge3`$, $`|\bar a|=|a|=(1+D^2)^{-3}`$ and $`\int_t^\infty|\bar a'|dt\le6\int_D^\infty(1+D^2)^{-7/2}dD\le\frac6{5D}(1+D^2)^{-5/2}\le1.27(1+D^2)^{-3}`$. So $`b_{\pm1}\le\frac{g}{8\omega}2.27(1+D^2)^{-3}`$. Two integrations by parts give

```math
w_1^{lin}(T)=\frac g4\frac{\bar a(T)}{2i\omega}+e_1,\qquad|e_1|\le\frac{g}{16\omega^2}\Big(|\bar a'(T)|+\int_T^\infty|\bar a''|dt\Big)\le\frac{g}{16\omega^2}\,3.4\cdot10^{-4}.
```

Here $`|\bar a'|=\frac{|6D+4i|}{\sqrt2}(1+D^2)^{-5}`$ is at most $`1.31\cdot10^{-4}`$ at $`D=3`$, and $`|d\bar a'/dD|\le\frac{66}{\sqrt2}(1+D^2)^{-5}`$ has integral at most $`1.95\cdot10^{-4}`$. So

```math
p-\omega=\frac{g}{2\omega}\mathrm{Re}\big(\bar a(T)e^{2i\theta}\big)+\text{error},\qquad|\text{error}|\le\frac{g}{4\omega^2}3.4\cdot10^{-4}+2\rho(T),\qquad\bar a(T)=\frac{28+96i}{10^5},
```

with $`\rho(T)`$ from Lemma 4.1. The right side is continuous in $`\omega`$ and smaller than $`0.005`$. By the intermediate value theorem there is an $`\omega`$ with $`|\omega-p|\leq0.005`$ that solves the equation, and it is the outgoing spin. This gives the enclosure of $`F`$.

**9.3 Boxes.** The interval $`[0.2,8.01]`$ is divided into 2020 boxes. At the centre of a box the difference of the two values of $`p`$ at $`D=3`$ is enclosed directly. Over the box it is enclosed by the mean value theorem with the enclosure of $`\partial p/\partial y`$. The terms of 9.2 are evaluated over the box. The smallest certified difference is $`3.9\cdot10^{-6}`$, near $`y=8`$. $`\square`$

*Remark on signs.* $`\bar a=(1-iD)^4(1+D^2)^{-5}`$, and $`(1-3i)^4=28+96i`$, so $`\mathrm{Re}(\bar ae^{2i\theta})=(28\cos2\theta-96\sin2\theta)10^{-5}`$.

## 10. Compact ranges of spin

Let $`p_a=0.19`$ and let $`T_0`$ be as in Proposition 5.3. For the parabola, incoming coordinates are $`(\varphi,\omega)`$ with $`\varphi=\lim_{t\to-\infty}(\theta-\omega t)`$. By (5.6) the relations (2.4), (2.5) hold for $`|t|\ge T_0`$ with $`P\omega'`$ omitted. Let $`K_1(\varphi,\omega)`$ be the outgoing spin minus $`\omega`$.

**Lemma 10.0 (regularity).** (i) $`K_1`$ is continuous on $`\{\omega\ge p_a\}`$. (ii) The set $`\mathcal U=\{\omega\ge p_a,\ \omega+K_1\gt 0.1\}`$ is relatively open, and on it $`\partial_\varphi K_1`$ exists and is continuous in $`(\varphi,\omega)`$. (iii) The outgoing spin $`h(\alpha)=F(\alpha,0)`$ of a launch from $`\theta=\alpha`$, $`p=0`$ at periapsis is continuous, and it is $`C^1`$ where $`h\gt 0.1`$.

*Proof.* *Incoming side.* At $`t=-T_0`$ the second relation in (2.4) is $`\varphi=\theta+\omega T_0+W^-_\omega(-T_0,\theta,\omega)`$. Its right side has $`\theta`$ derivative $`1+W^-_{\omega\theta}\in[\frac34,\frac54]`$ and increases by $`\pi`$ when $`\theta`$ does. So it has a unique solution $`\theta=\vartheta(\varphi,\omega)`$. By Proposition 5.3 (c) $`W^-_\omega`$ and $`W^-_{\omega\theta}`$ are continuous in $`(\theta,\omega)`$. Hence $`\vartheta`$ and $`\vartheta_\varphi=(1+W^-_{\omega\theta})^{-1}`$ are continuous in $`(\varphi,\omega)`$. The same holds for $`p=\omega+W^-_\theta(-T_0,\vartheta,\omega)`$ and $`p_\varphi=W^-_{\theta\theta}\vartheta_\varphi`$.

*Middle.* The flow from $`-T_0`$ to $`T_0`$ is a smooth diffeomorphism. So the state $`(\theta,p)`$ at $`T_0`$ and its $`\varphi`$ derivative are continuous in $`(\varphi,\omega)`$. Since $`|p(t)-p(\infty)|\le\int_t^\infty gr^{-3}`$, the spin $`p(\infty)`$ is a uniform limit of continuous functions. This proves (i), and the continuity in (iii). It also shows that $`\mathcal U`$ is relatively open.

*Outgoing side.* Let the outgoing spin be larger than $`0.1`$. Then $`p(T_0)\gt 0.096`$. The function $`\omega'\mapsto\omega'+W^+_\theta(T_0,\theta,\omega')`$ on $`[0.09,\infty)`$ has derivative at least $`\frac34`$ and at $`0.09`$ it is at most $`0.094`$. So there is exactly one $`\omega'\gt 0.09`$ with $`p(T_0)=\omega'+W^+_\theta(T_0,\theta(T_0),\omega')`$. The orbit then belongs to the invariant family of $`\omega'`$, and $`W^+_\theta\to0`$, so $`\omega'`$ is the outgoing spin. The functions $`W^+_\theta`$, $`W^+_{\theta\theta}`$, $`W^+_{\theta\omega}`$ are continuous in $`(\theta,\omega')`$. By the implicit function theorem $`\omega'`$ is a $`C^1`$ function of the state at $`T_0`$, with

```math
d\omega'=\frac{dp-W^+_{\theta\theta}\,d\theta}{1+W^+_{\theta\omega}} . \tag{10.1}
```

The chain rule gives (ii) and (iii). $`\square`$

Only one derivative is claimed. A second derivative of $`\omega'`$ would involve $`W^+_{\theta\omega\omega}`$, for which we have no bound for the parabola.

**Lemma 10.1.** For each $`\omega\ge p_a`$, $`\min_\varphi K_1\le0\lt \max_\varphi K_1`$. The parabolic launch map $`h(\alpha)=F(\alpha,0)`$ satisfies $`\min h\le0`$ and $`\max h\ge0.2175`$.

*Proof.* The inequalities for the maxima are Theorem 3 and Proposition 4. At time $`-T_0`$ the orbits with incoming spin $`\omega`$ form the graph $`p=\omega+W_\theta^-`$, so $`\oint p\,d\theta=\pi\omega`$. The flow is exact symplectic, so the image curve $`\Gamma_t`$ at any later time is an embedded essential curve with the same integral. If $`p\geq\omega+c`$ on $`\Gamma_t`$ with $`c\gt 0`$, then the area between $`\Gamma_t`$ and the line $`p=\omega+c`$ would be nonnegative, so $`\oint_{\Gamma_t}p\,d\theta\ge\pi(\omega+c)`$, which is false. So $`\min_{\Gamma_t}p\le\omega`$ for every $`t`$. Let $`t\to\infty`$. For $`h`$ start from the circle $`p=0`$ at $`t=0`$. $`\square`$

**Lemma 10.2.** Let $`\Omega\gt p_a`$. There are $`m,\ell\gt 0`$ and $`e_1\lt 1`$ such that for each $`\omega\in[p_a,\Omega]`$ there is an interval $`J_\omega`$ of length $`\ell`$ on which $`K_1\ge m`$ and $`\partial_\varphi K_1\ge m`$. For $`e_1\lt e\lt 1`$ and any $`C^1`$ function $`\mathsf q`$ on $`J_\omega`$ with $`|\mathsf q-\omega|\le7/P`$, $`0\lt \mathsf q'\le2/P`$, the elliptic encounter satisfies along $`\varphi\mapsto(\varphi,\mathsf q(\varphi))`$

```math
K\ge\frac m2,\qquad\frac{d}{d\varphi}K\ge\frac m2,\qquad\Big|\frac{d}{d\varphi}\varphi^+\Big|\le C_\Omega\log P .
```

*Proof.* By compactness and Lemma 10.1, $`M:=\min_{\omega\in[p_a,\Omega]}\max_\varphi K_1\gt 0`$. For fixed $`\omega`$ the function $`K_1`$ takes a value $`\le0`$ and a value $`\ge M`$. So on some interval of length at most $`\pi`$ it rises from $`M/2`$ to $`M`$ with values in $`[M/2,M]`$. By Lemma 10.0 it is $`C^1`$ there, so by the mean value theorem at some point $`\varphi_\omega`$ of this interval $`K_1\ge\frac M2`$ and $`\partial_\varphi K_1\ge\frac M{2\pi}`$. The set $`\mathcal K=\{K_1\ge\frac M8,\ \omega\in[p_a,\Omega]\}`$ is compact and contained in $`\mathcal U`$. So $`K_1`$ is uniformly continuous on the whole range $`\omega\in[p_a,\Omega]`$, and $`\partial_\varphi K_1`$ is uniformly continuous on $`\mathcal K`$. Hence there is $`\ell\in(0,\pi)`$, independent of $`\omega`$, such that $`K_1\ge\frac M4`$ and $`\partial_\varphi K_1\ge\frac M{4\pi}`$ on an interval $`J_\omega`$ of length $`\ell`$ that starts at $`\varphi_\omega`$. (First choose $`\ell`$ by the uniform continuity of $`K_1`$, so that the interval stays in $`\mathcal K`$, then reduce it by that of $`\partial_\varphi K_1`$.) Take $`m=\frac M{4\pi}`$.

For the ellipse use (2.4) at $`t=-T_0`$ along the arc $`\omega=\mathsf q(\varphi)`$. Differentiating the two relations,

```math
\theta_\varphi(1+W^-_{\omega\theta})=1-\mathsf q'(T_0+W^-_{\omega\omega}),\qquad p_\varphi=\mathsf q'(1+W^-_{\theta\omega})+W^-_{\theta\theta}\theta_\varphi .
```

By Proposition 5.3 (b), $`|\mathsf q'W^-_{\omega\omega}|\le CP^{-1}\log P`$. By part (d) $`W^-_\theta`$, $`W^-_{\theta\theta}`$, $`W^-_\omega`$ and $`W^-_{\omega\theta}`$ converge uniformly for $`\omega\in[0.09,\Omega+1]`$ to continuous functions, and $`|\mathsf q-\omega|\le7/P`$. So $`\theta`$ and $`p`$ at $`-T_0`$ and their derivatives along the arc converge to those of the parabola at the fixed spin $`\omega`$ as $`e\to1`$, uniformly in $`\omega`$ and $`\mathsf q`$. The flow from $`-T_0`$ to $`T_0`$ converges in $`C^1`$ on compact sets. So the state at $`T_0`$ and its derivative converge. For the parabola $`\omega+K_1\ge p_a+m`$ on $`J_\omega`$. So for the ellipse $`p(T_0)\gt 0.096`$, the first relation in (2.5) has exactly one solution $`\omega'\gt 0.09`$, as in Lemma 10.0, and by part (d) $`\omega'`$ and the derivative (10.1) converge uniformly too. So $`K`$ and $`dK/d\varphi`$ converge uniformly to $`K_1`$ and $`\partial_\varphi K_1`$. Finally $`\varphi^+=\theta-\omega'T_0+W_\omega^+(T_0,\theta,\omega')`$. Its derivative is $`\theta_\varphi(1+W^+_{\omega\theta})-\omega'_\varphi(T_0-W^+_{\omega\omega})`$, which is at most $`C_\Omega\log P`$ by Proposition 5.3 (b), applied to the ellipse. $`\square`$

## 11. The climb: $`\liminf M(e)/\log P\ge1/b`$

Fix $`0\lt \epsilon\lt \frac1{2b}`$. An *admissible arc* is the graph of a $`C^1`$ function $`\omega=\mathsf q(\varphi)`$ on an interval of length $`\pi`$ with $`0\lt \mathsf q'\le2/P`$. Its values differ by at most $`2\pi/P`$.

**Lemma 11.1.** There are $`\omega_2`$ and $`e_2\lt 1`$ such that for $`e_2\lt e\lt 1`$ the following holds. Let $`\Gamma`$ be an admissible arc whose lowest point has $`\omega=\underline\omega`$ with $`p_a\le\underline\omega\le(\frac1b-\epsilon)\log P`$. Then $`\mathcal R(\Gamma)`$ contains, modulo $`\pi`$ in $`\varphi`$, an admissible arc whose lowest point is higher than $`\underline\omega`$ by at least $`\beta(e)\gt 0`$, where $`\beta(e)`$ does not depend on $`\Gamma`$.

*Proof.* *General step.* Suppose that on a subinterval $`J`$ of length $`\ell_J`$ we have along $`\Gamma`$

```math
K\ge\beta,\qquad K':=\frac{dK}{d\varphi}\ge\beta,\qquad\Big|\frac{d\varphi^+}{d\varphi}\Big|\le\frac P2(\mathsf q'+K'),\qquad\ell_JP\beta\ge2\pi. \tag{11.1}
```

Along the image $`\omega'=\mathsf q+K`$ and $`\varphi'=\varphi^++P\omega'`$, so $`\frac{d\varphi'}{d\varphi}\ge\frac P2(\mathsf q'+K')\gt 0`$. The image is a graph over an interval of length at least $`\frac P2\beta\ell_J\ge\pi`$, with slope $`\frac{\mathsf q'+K'}{d\varphi'/d\varphi}\in(0,\frac2P]`$. A part of it of length $`\pi`$ is an admissible arc, with $`\omega'\ge\underline\omega+\beta`$.

*Large spin.* Let $`\underline\omega\ge\omega_2`$. Use $`t=0`$ in (2.4) to (2.6). Let $`\mathcal A=c_*\omega^{3/2}e^{-b\omega}`$ at $`\omega=\underline\omega`$. For $`\underline\omega\le(\frac1b-\epsilon)\log P`$ we have $`\mathcal A\ge P^{-1+b\epsilon}`$. By (6.3) with small $`\delta`$, on the set $`2\theta\in[-\frac{5\pi}6,-\frac{2\pi}3]`$, where $`-\sin2\theta\ge\frac12`$ and $`-2\cos2\theta\ge1`$, we have $`-D_\theta\ge0.4\mathcal A`$ and $`-D_{\theta\theta}\ge0.9\mathcal A`$, for all $`\omega`$ on the arc. (The factor $`\omega^{3/2}e^{-b\omega}`$ varies on the arc by a factor $`1+O(1/P)`$.) Also $`|D_\theta|+|D_{\theta\theta}|\le4\mathcal A`$. Along the arc, $`\theta_\varphi(1+W^-_{\omega\theta})=1-\mathsf q'W^-_{\omega\omega}`$, so $`\theta_\varphi=1+O(1/\underline\omega)+O(P^{-1}\log P)`$. From (2.6) and (5.6), $`K=-D_\theta(1+O(1/\underline\omega))\ge0.3\mathcal A`$. Differentiating (2.6) along the arc,

```math
\big(1+W^+_{\theta\omega}(\theta,\omega')\big)K'=-D_{\theta\theta}\theta_\varphi-D_{\theta\omega}\mathsf q'-\big[W^+_{\theta\theta}\big]_{\omega}^{\omega'}\theta_\varphi-\big[W^+_{\theta\omega}\big]_\omega^{\omega'}\mathsf q' .
```

By (5.6) $`W^\pm_{\theta\omega}=O(1/\underline\omega)`$ in a complex strip, so by Cauchy's estimate in $`\theta`$ also $`W^\pm_{\theta\theta\omega}=O(1/\underline\omega)`$. So the last three terms are $`O(\frac1{P\underline\omega})`$, $`O(\frac{K}{\underline\omega})`$ and $`O(\frac1{P\underline\omega})`$. Since $`P\mathcal A\ge P^{b\epsilon}`$, this gives $`K'\ge0.8\mathcal A`$ if $`\omega_2`$ and $`P`$ are large. From (2.5), $`\varphi^+=\theta+W^+_\omega(0,\theta,\omega')`$, so $`|d\varphi^+/d\varphi|\le C+C\log P\,(\mathsf q'+K')`$. This is at most $`\frac P2(\mathsf q'+K')`$, since $`PK'\ge0.8P^{b\epsilon}`$ tends to infinity. The set of $`\theta`$ has length $`\frac\pi{12}`$, so the set of $`\varphi`$ is modulo $`\pi`$ an interval of length at least $`\frac\pi{13}`$, and $`\Gamma`$ contains a piece over a subinterval of length at least $`\frac\pi{26}`$. So (11.1) holds with $`\beta=0.3P^{-1+b\epsilon}`$, up to the choice of $`e_2`$.

*Bounded spin.* Let $`p_a\le\underline\omega\le\omega_2`$. Apply Lemma 10.2 with $`\Omega=\omega_2`$ and $`\omega=\underline\omega`$. A full circle of $`\varphi`$ is available on $`\Gamma`$, so $`\Gamma`$ contains, modulo $`\pi`$, a piece over a subinterval of $`J_{\underline\omega}`$ of length at least $`\ell/2`$. On it (11.1) holds with $`\beta=m/2`$ for $`e`$ close to 1, because $`\frac P2K'\ge\frac{Pm}4`$ exceeds $`C\log P`$. $`\square`$

**Start.** By Lemma 10.1 the continuous function $`h`$ takes the values $`0.19`$ and $`0.2175`$ and all values between them. Where $`h\gt 0.1`$ it is $`C^1`$, by Lemma 10.0 (iii). On an interval where $`h`$ rises from $`0.19`$ to $`0.2175`$ with values between these, the mean value theorem gives $`\alpha_0`$ with $`0.19\lt h(\alpha_0)\lt 0.2175`$ and $`h'(\alpha_0)\gt 0`$. Since $`h`$ and $`h'`$ are continuous, there are $`c_0\gt 0`$ and a closed interval $`I_0`$ around $`\alpha_0`$ where $`h\ge0.19+c_0`$ and $`h'\ge2c_0`$. For the ellipse let $`(\varphi^+(\alpha),\omega'(\alpha))`$ be given by (2.5) for the orbit started from $`\theta(0)=\alpha`$, $`p(0)=0`$. As in Lemma 10.2, $`\omega'\to h`$ in $`C^1(I_0)`$ and $`|d\varphi^+/d\alpha|\le C\log P`$. The next free phase is $`\varphi_1=\varphi^++P\omega'`$, with $`d\varphi_1/d\alpha\ge\frac P2\,d\omega'/d\alpha\ge\frac{Pc_0}2`$. So for $`e`$ close to 1 the launches in $`I_0`$ give at the first apoapsis a curve that contains an admissible arc $`\Gamma_0`$ with $`\omega\ge0.19=p_a`$.

**End of the proof.** Start with $`\Gamma_0`$ and apply Lemma 11.1 repeatedly. For fixed $`e`$ the lowest point rises by at least $`\beta(e)`$ each time. So after finitely many steps there is an admissible arc $`\Gamma_n\subset\mathcal R^n(\Gamma_0)`$ with lowest point above $`(\frac1b-\epsilon)\log P`$. Every point of $`\Gamma_n`$ lies on the orbit of a launch from rest at periapsis, at the apoapsis $`j=n`$. There $`p\ge\omega-CP^{-2}`$. Hence $`M(e)\ge(\frac1b-\epsilon)\log P-1`$ for all $`e`$ close to 1. With Section 7, Theorem 1 follows. $`\square`$

## 12. Remarks

1. *What is not proved.* The number of encounters needed is not estimated beyond finiteness. No explicit $`e_2(\epsilon)`$ is given. The convergence is slow, since the kick law suggests $`\omega\approx\frac1b(\log P+\frac32\log\log P)`$ for the last spin reached. This refined form is a heuristic and is not proved here.
2. *Other triaxiality.* Sections 2 to 7 use $`g=\frac3{10}`$ only through constants, so the upper half and Theorem 2 hold for every fixed $`g\gt 0`$. Theorem 3 was checked only for $`g=\frac3{10}`$. The lower half for another $`g`$ needs the same check.
3. *Closest earlier results.* The note of the proposer proves the upper half and proves that spin above $`4.04/\sqrt2`$ is reached at the fifteenth apoapsis for $`0.999\le e\lt 1`$. It states that divergence of $`M(e)`$ is not proved there. The method of comparing two Hamilton-Jacobi generating functions in complex time on a parabolic orbit is known from the restricted three-body problem (arXiv:1207.6531, Theorem 3.2). New here are the lower half of the limit, the kick law for the full nonlinear equation, Theorem 3, and the arc argument that turns the kick law into orbits from rest.
