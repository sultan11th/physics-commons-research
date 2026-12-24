# Upper bounds for the Coulomb gap: the stated model down to exponentially small energies, and smooth disorder at all energies

## 0. Statement
Model: the lattice Coulomb glass of the problem (torus $`\Lambda_L`$, half filling, Ewald potential $`V=V_L`$, true ground state $`n^*`$, $`\varepsilon_i`$, $`\mu=\mu_L`$, $`\tilde\varepsilon_i=\varepsilon_i-\mu`$).

**Theorem A (the stated model).** Let the $`\varphi_i`$ be i.i.d. uniform on $`[-W,W]`$. There are absolute constants $`c_*\gt 0`$, $`C\lt \infty`$ and $`W_0`$ such that for all $`W\ge W_0`$ and $`0\lt \varepsilon\le1`$

```math
\limsup_{L\to\infty}N_L(\varepsilon;W)\le C\,W^{1/2}\,\varepsilon\,\big(\varepsilon^{1/7}+e^{-c_*W^{3/2}}\big).
```

So $`\overline N(\varepsilon;W)\le 2C\,W^{1/2}\varepsilon^{8/7}`$ for all $`\varepsilon\ge e^{-7c_*W^{3/2}}`$, and $`\limsup_{\varepsilon\to0}\overline N(\varepsilon;W)/\varepsilon\le C\,W^{1/2}e^{-c_*W^{3/2}}`$. The bound of the proposal is $`\overline N\le2\varepsilon/W`$ (and $`N_L\le4\varepsilon/W`$ for every L). Theorem A is smaller than this if $`W`$ is above an absolute constant, so that $`C\,W^{3/2}e^{-c_*W^{3/2}}\lt 1`$, and $`\varepsilon`$ is below a threshold $`\varepsilon_1(W)`$ with $`C\,W^{3/2}\varepsilon_1^{1/7}\lt 2-C\,W^{3/2}e^{-c_*W^{3/2}}`$.
Theorem A does **not** reach the first milestone, because a linear term with an exponentially small coefficient is left. The proof is in Section 7. It uses Sections 1 to 5.

**Theorem B (a variant with smooth disorder).** Change one thing in the model.
The $`\varphi_i`$ are i.i.d. with a density $`\rho`$ on $`\mathbb R`$ such that $`\rho`$ is locally absolutely continuous,
$`I=\int\rho'^2/\rho\lt \infty`$ and $`A=E\varphi^4\lt \infty`$. ($`\rho'/\rho`$ is set to 0 where $`\rho=0`$.) Then there is $`C=C(I,A)\lt \infty`$ with $`\limsup_{L\to\infty}N_L(\varepsilon)\le C\,\varepsilon^{8/7}`$ for all $`0\lt \varepsilon\le 1`$.

The class contains every centred Gaussian. It also contains the uniform density on $`[-W,W]`$ with its edges smoothed so that $`I`$ is finite, for example by $`\cos^2`$ ramps of any fixed width $`\eta`$, for every $`W\gt 0`$.
Continuity at the edge is not enough. A linear ramp has $`\rho'^2/\rho`$ proportional to $`1/x`$ at distance $`x`$ from the end of the support, so $`I=\infty`$ and the theorem does not apply.
**It does not contain the uniform density itself**, which jumps at $`\pm W`$, so $`I=\infty`$. For the uniform density see Theorem A. The question of the problem is not settled by either theorem (Section 8).
The exponent $`8/7`$ is above the exponent 1 of the resampling bound $`N_L\le8\varepsilon\sup\rho`$ (written out in the problem proposal, issue #5756) and below the predicted 3.
The theorem is qualitative: $`C(I,A)`$ and the constants $`c,C`$ in the lemmas below are not computed.

Conventions. In Sections 1 to 6 $`C,c`$ are positive constants that depend only on $`I,A`$. In Section 7 they are absolute. "Absolute" ones depend on nothing. $`q_a=n_a-\frac12`$, so $`\sum q_a=0`$. $`m=\max(0,-\min V)=O(1/L)`$.
By scaling, $`V_L(r)=V_1(r/L)/L`$, where $`V_1`$ is the potential of the unit torus. $`V_1(x)-1/|x|`$ extends to a smooth function on $`|x|\le1/2`$, so it is bounded there. Hence $`|V(r)-1/|r||\le C/L`$ for $`0\lt |r|\le L/2`$. The same scaling gives $`m=O(1/L)`$. Since $`\rho(x)\le\frac12\int|\rho'|\le\frac12\sqrt I`$, $`\rho`$ is bounded. All minimisers below are a.s. unique.

**Branches.** Fix $`k`$ and all $`\varphi_a`$, $`a\ne k`$. Let $`R(n)=H(n)-\varphi_kn_k`$, let $`n^{(1)},n^{(0)}`$ minimise $`R`$ over $`n_k=1`$, $`n_k=0`$, and $`T_k=R(n^{(0)})-R(n^{(1)})`$.
The ground state is $`n^{(1)}`$ for $`\varphi_k\lt T_k`$ and $`n^{(0)}`$ for $`\varphi_k\gt T_k`$. Put $`\nu=n^{(0)}-n^{(1)}`$, so $`\nu_k=-1`$ and $`\sum\nu_a=0`$.
Let $`b_k`$ be the value of $`\tilde\varepsilon_k`$ computed with $`n^{(1)}`$ at $`\varphi_k=T_k`$. $`T_k,b_k,\nu`$ do not depend on $`\varphi_k`$.

## 1. A site in the band
**Lemma 1.** With $`\delta=2\varepsilon+m`$: $`P(|\tilde\varepsilon_k|\le\varepsilon,n^*_k=1)\le 2\delta\,E[\rho(T_k)1\{b_k\ge-\varepsilon\}]+I\delta^2/2`$. Also $`b_k\le m/2`$.

Proof. On the branch $`n^{(1)}`$, $`\varepsilon_k`$ has slope 1 in $`\varphi_k`$ and the other $`\varepsilon_a`$ are constant, so $`\mu`$ has slope 0 or 1/2 and $`\tilde\varepsilon_k`$ has slope at least 1/2.
Stability under one hop gives $`\max_{occ}\varepsilon-\min_{emp}\varepsilon\le m`$ whenever $`n^{(1)}`$ is the ground state, so $`\tilde\varepsilon_k\le m/2`$ there. By continuity $`b_k\le m/2`$.
If the site is occupied and in the band, then $`b_k\ge-\varepsilon`$ and $`0\le T_k-\varphi_k\le2(b_k+\varepsilon)\le\delta`$.
For $`0\le d\le\delta`$, $`|\sqrt{\rho(T-d)}-\sqrt{\rho(T)}|\le\int_{T-d}^{T}\frac{|\rho'|}{2\sqrt\rho}\le\frac12\sqrt{I\delta}`$, so $`\rho(T-d)\le2\rho(T)+I\delta/2`$. Integrate over $`d\in[0,\delta]`$. $`\square`$

## 2. If a nearby site is filled when $`k`$ empties
**Lemma 2.** Let $`a\ne k`$ and $`V(a-k)\gt 2\varepsilon`$. Then $`E[\rho(T_k)1\{b_k\ge-\varepsilon,\ \nu_a=+1\}]\le(\sup\rho)^2(2\varepsilon+m)`$.

Proof. Fix all $`\varphi_c`$, $`c\ne k,a`$. As $`\varphi_a`$ grows, $`n^{(1)}_a`$ switches once from 1 to 0 at some $`t_1`$, and $`n^{(0)}_a`$ at some $`t_0`$. So $`\nu_a=+1`$ exactly for $`t_1\lt \varphi_a\lt t_0`$, and there both states are constant. If $`t_1\ge t_0`$ this interval is empty and there is nothing to prove.
On this interval $`T_k`$ has slope $`n^{(0)}_a-n^{(1)}_a=1`$. At $`\varphi_k=T_k`$, computed with $`n^{(1)}`$, $`\varepsilon_k`$ and $`\varepsilon_a`$ both have slope 1 in $`\varphi_a`$, and all other $`\varepsilon_c`$ are constant.
Here $`k`$ is occupied and $`a`$ is empty. So $`\max_{occ}\varepsilon`$ and $`\min_{emp}\varepsilon`$ each have slope 0 or 1, $`\mu`$ has slope in $`\{0,\frac12,1\}`$, and $`b_k`$ has slope in $`\{0,\frac12,1\}`$.
Slope 0 needs $`k`$ to be the highest occupied and $`a`$ the lowest empty site. Then $`b_k=(\varepsilon_k-\varepsilon_a)/2\le-V(a-k)/2\lt -\varepsilon`$, by stability of $`n^{(1)}`$ under the hop $`k\to a`$.
So $`b_k`$ is nondecreasing, and where $`b_k\ge-\varepsilon`$ its slope is at least 1/2. Since $`b_k\le m/2`$, the set $`\{b_k\ge-\varepsilon\}`$ in the interval has length at most $`2(\varepsilon+m/2)`$. $`\square`$

For $`1\le l\le1/(3\varepsilon)`$ and $`L`$ large, $`V(r)\gt 2\varepsilon`$ for $`0\lt |r|\lt l`$. Let $`F_l(k)`$ be the event that no $`a`$ with $`|a-k|\lt l`$ has $`\nu_a=+1`$. Summing over $`O(l^3)`$ sites,

```math
E[\rho(T_k)1\{b_k\ge-\varepsilon\}]\le C\,l^3(2\varepsilon+m)+E[\rho(T_k)1_{F_l(k)}].\qquad(1)
```

## 3. The wall measure and a response identity
The set of $`\varphi`$ where two given states $`n,n'`$ are both ground states lies in the hyperplane $`\sum_a\nu_a\varphi_a=\mathrm{const}`$ with $`\nu=n'-n\in\{-1,0,1\}^{\Lambda_L}`$.
For $`k`$ with $`\nu_k\ne0`$ parametrise this wall by $`(\varphi_a)_{a\ne k}`$. The measure $`\mathbf m=\prod_a\rho(\varphi_a)\prod_{a\ne k}d\varphi_a`$ on it does not depend on the choice of $`k`$, because the change from $`k`$ to $`k'`$ has Jacobian $`|\nu_k/\nu_{k'}|=1`$.
Hence, for functions $`\Psi_k\ge0`$ (or integrable) of the wall point that are even in $`\nu`$,

```math
\sum_kE[\rho(T_k)\Psi_k]=\sum_{walls}\int\sum_{k:\nu_k\ne0}\Psi_k\,d\mathbf m.\qquad(2)
```

**Lemma 3.** Let $`g`$ be an even function on $`\Lambda_L`$, $`\theta=g*g`$, $`(g*f)(y)=\sum_ag(y-a)f_a`$, $`s_k=\rho'(\varphi_k)/\rho(\varphi_k)`$. Then

```math
\sum_{walls}\int\sum_y(g*\nu)(y)^2d\mathbf m=E\sum_y(g*s)(y)\,(g*q)(y)\le\Big(NI\sum_xg(x)^2\Big)^{1/2}\Big(E\sum_y(g*q)(y)^2\Big)^{1/2}.
```

Proof. $`\sum_y(g*\nu)^2=\sum_k\nu_k(\theta*\nu)_k`$ is even in $`\nu`$. By (2) (with $`\Psi_k=\nu_k(\theta*\nu)_k`$, bounded for fixed $`L`$) the left side is $`-\sum_kE[\rho(T_k)(\theta*\nu)_k]`$, with $`\nu=n^{(0)}-n^{(1)}`$.
Let $`Q_k=(\theta*q)_k`$. As a function of $`\varphi_k`$ it equals $`Q^{(1)}`$ below $`T_k`$ and $`Q^{(0)}`$ above. Since $`\rho`$ vanishes at $`\pm\infty`$ and $`\rho'`$ is integrable,
$`\int\rho'(\varphi_k)Q_k\,d\varphi_k=\rho(T_k)(Q^{(1)}-Q^{(0)})=-\rho(T_k)(\theta*\nu)_k`$. So the left side is $`\sum_kE[s_kQ_k]=E\sum_y(g*s)(g*q)`$. Now use the Cauchy-Schwarz inequality.
The $`s_k`$ are independent with mean 0 and variance $`I`$, so $`E\sum_y(g*s)^2=NI\sum g^2`$. $`\square`$

## 4. Isolated flips
Take $`l\ge4`$, $`L\gt 4l`$. Let $`\eta_0`$ be a smooth radial probability density, positive on the open ball of radius $`1/4`$ and zero outside it, $`G`$ smooth, radial, $`0\le G\le1`$, $`G=1`$ for $`|x|\le5/16`$, $`G=0`$ for $`|x|\ge3/8`$,
$`g_1(x)=l^{-3/2}G(x/l)`$ and $`g=g_1*\eta_0`$. Then $`g\ge0`$, $`g=l^{-3/2}`$ for $`|x|\le l/4`$, $`g=0`$ for $`|x|\ge l/2`$, and $`\sum_xg(x)^2\le C`$.

**Lemma 4.** Call $`k`$ with $`\nu_k\ne0`$ isolated if no $`a`$ with $`|a-k|\lt l`$ has $`\nu_a=-\nu_k`$. Then $`\#\{\text{isolated }k\}\le C\sum_y(g*\nu)(y)^2`$ with an absolute $`C`$.

Proof. Let $`M_y`$ be the number of isolated $`k`$ with $`|y-k|\le l/4`$, and suppose $`M_y\ge1`$. If $`|y-a|\lt l/2`$ then $`|a-k|\lt 3l/4\lt l`$ for each such $`k`$. So all $`\nu_a\neq0`$ with $`g(y-a)\ne0`$ have the same sign.
Therefore $`|(g*\nu)(y)|\ge l^{-3/2}M_y`$, and the square is at least $`l^{-3}M_y`$. Sum over $`y`$. Each isolated $`k`$ is counted at least $`c\,l^3`$ times. $`\square`$

For $`\nu=n^{(0)}-n^{(1)}`$, $`\nu_k=-1`$, $`F_l(k)`$ says that $`k`$ is isolated. By (2), Lemmas 3 and 4 and translation invariance,

```math
E[\rho(T_k)1_{F_l(k)}]\le C\Big(\frac1NE\sum_y(g*q)(y)^2\Big)^{1/2}.\qquad(3)
```

## 5. The potential is bounded
Let $`U(x)=\sum_aq_aV(x-a)`$ on the continuous torus and $`\tilde U=U*\eta_0`$. By neutrality $`-\Delta\tilde U=4\pi\varrho`$, $`\varrho(x)=\sum_aq_a\eta_0(x-a)`$, a bounded smooth function.

**Lemma 5.** There are absolute $`c,C\gt 0`$ such that for $`L`$ large, all $`\varphi`$ and all $`x`$: $`|\tilde U(x)-\mu|\le C+\sup_{k\in\mathbb Z^3}(|\varphi_k|-c|k-x|^2)^+`$, with $`\varphi`$ and $`n^*`$ extended periodically.

Proof. *(a) Self term.* Let $`u_k=\sum_{a\ne k}q_aV(k-a)=\varepsilon_k-\varphi_k`$. Near 0, $`V(x)=1/|x|+\psi(x)`$ with $`\psi`$ smooth, $`\Delta\psi=4\pi/L^3`$, $`|\psi(0)|\le C/L`$. Away from lattice images of 0, $`\Delta V=4\pi/L^3`$.
By the mean value property $`(V*\eta_0)(k-a)-V(k-a)=\kappa_L=O(L^{-3})`$, the same for all $`a\ne k`$. So $`\tilde U(k)-u_k=-q_k\kappa_L+q_k(V*\eta_0)(0)`$, and $`|\tilde U(k)-u_k|\le C`$.

*(b) Upper bound.* Fix $`x`$ and let $`\Psi(z)=\tilde U(z)-c|z-x|^2`$ on $`\mathbb R^3`$. Since $`\tilde U`$ is bounded and continuous, $`\Psi`$ has a global maximum at some $`z^*`$.
Case A: no occupied site within distance 2 of $`z^*`$. In the ball $`B_1(z^*)`$ we have $`\Delta\Psi=2\pi\sum_a\eta_0(z-a)-6c`$. With $`\Gamma(z)=\frac1{4\pi}(\frac1{|z-z^*|}-1)`$,
$`\int_{B_1(z^*)}\Delta\Psi\,\Gamma`$ is the mean of $`\Psi`$ over the unit sphere around $`z^*`$ minus $`\Psi(z^*)`$, so it is at most 0. But some lattice point $`a`$ is within $`\sqrt3/2\lt 1`$ of $`z^*`$. Near $`a`$ both $`\eta_0(\cdot-a)`$ and $`\Gamma`$ are positive, and $`\Gamma\ge0`$ on the whole ball. So $`\int_{B_1(z^*)}2\pi\sum_a\eta_0(z-a)\Gamma\ge\kappa_0\gt 0`$,
with $`\kappa_0`$ absolute by continuity and periodicity in $`z^*`$. And $`\int_{B_1(z^*)}6c\,\Gamma=c`$. For $`c\lt \kappa_0`$ this is a contradiction.
Case B: there is an occupied $`k`$ with $`|k-z^*|\le2`$. Let $`w=\Psi(z^*)-\Psi\ge0`$. Then $`w(z^*)=0`$ and $`|\Delta w|\le K`$ with $`K`$ absolute. For such functions the mean over a ball of radius $`r`$ differs from the value at the centre by at most $`Kr^2/10`$.
So $`w(k)\le\mathrm{mean}_{B_3(k)}w+\frac{9K}{10}\le(5/3)^3\,\mathrm{mean}_{B_5(z^*)}w+\frac{9K}{10}\le(5/3)^3\frac{25K}{10}+\frac{9K}{10}\le C`$. Hence
$`\tilde U(x)=\Psi(x)\le\Psi(z^*)\le\Psi(k)+C=\tilde U(k)-c|k-x|^2+C\le u_k-c|k-x|^2+C`$. Since $`k`$ is occupied, $`u_k=\varepsilon_k-\varphi_k\le\mu+m/2-\varphi_k`$. This is the upper bound.

*(c) Lower bound.* Apply (b) after the exchange $`n\to1-n`$, $`\varphi\to-\varphi`$, which maps ground states to ground states and $`(U,\mu)`$ to $`(-U,-\mu)`$. $`\square`$

**Consequence.** $`E|\tilde U(x)-\mu|^2\le C`$, uniformly in $`x`$ and $`L`$, because $`E\sup_k((|\varphi_k|-c|k-x|^2)^+)^2\le\sum_{k}\min\{E\varphi^2,\ A\,(c|k-x|^2)^{-2}\}\le C`$. Here $`E(|\varphi|-t)_+^2\le E|\varphi|^4t^{-2}`$ was used, and the sum converges in three dimensions.

**Lemma 6.** $`E(g*q)(y)^2\le C/l`$ for every $`y`$.

Proof. $`(g*q)(y)=\int g_1(y-x)\varrho(x)dx=-\frac1{4\pi}\int\Delta g_1(y-x)\,(\tilde U(x)-\mu)\,dx`$, since $`\int\Delta g_1=0`$. And $`\int|\Delta g_1|\le C\,l^{-3/2-2+3}=Cl^{-1/2}`$. Use the Cauchy-Schwarz inequality and the consequence above. $`\square`$

## 6. End of the proof
(3) and Lemma 6 give $`E[\rho(T_k)1_{F_l(k)}]\le Cl^{-1/2}`$. With (1), Lemma 1 and $`m\to0`$,

```math
\limsup_LP(|\tilde\varepsilon_k|\le\varepsilon,n^*_k=1)\le C\varepsilon\,(l^3\varepsilon+l^{-1/2})+C\varepsilon^2,\qquad4\le l\le1/(3\varepsilon).
```

Take $`l=4\varepsilon^{-2/7}`$, which is allowed for small $`\varepsilon`$. Both terms in the bracket are of order $`\varepsilon^{1/7}`$. Empty sites follow from the exchange $`n\to1-n`$, $`\varphi\to-\varphi`$, since $`\rho(-\cdot)`$ has the same $`I`$ and $`A`$.
For $`\varepsilon`$ bounded below the bound holds trivially with a larger $`C`$, since $`N_L\le1`$. $`\blacksquare`$

## 7. The uniform law: proof of Theorem A
Now $`\rho=\frac1{2W}`$ on $`[-W,W]`$, $`W\ge W_0`$. The definitions of $`T_k,b_k,\nu`$, the wall measure and (2), Lemma 4 and Lemma 5 do not use the regularity of $`\rho`$. All constants are absolute. $`L`$ is large, depending on $`W`$ and $`l`$, so $`m\le1`$. Put $`e_W=\sup_LP(|T_k|\ge W-1)`$, the supremum over $`L\ge L_0(W)`$.
Lemma 5 holds for every smaller constant $`c\gt 0`$ as well, with another $`C`$. We fix $`c`$ small in Lemma 7. For all $`\varphi\in[-W,W]^{\Lambda_L}`$ it gives $`|\tilde U(x)-\mu|\le C+W\le CW`$, and the proof of Lemma 6 gives $`|(g*q)(y)|\le CWl^{-1/2}`$.

**Lemma 7 (large thresholds are rare).** $`e_W\le Ce^{-c'W^{3/2}}`$ with absolute $`c'\gt 0`$.

Proof. The exchange $`n\to1-n`$, $`\varphi\to-\varphi`$ maps $`T_k`$ to $`-T_k`$ and keeps the law of $`\varphi`$. So it is enough to bound $`P(T_k\le-(W-1))`$. Assume this event and set $`\varphi_k=T_k`$. Then $`n=n^{(0)}`$ is a ground state, $`k`$ is empty, and every occupied site $`a`$ has $`\varphi_a\in[-W,W]`$.
Stability gives $`\varepsilon_k\ge\mu-m/2`$, so $`u_k=\varepsilon_k-T_k\ge\mu+W-1-m/2`$ and, by (a) in the proof of Lemma 5, $`\tilde U(k)-\mu\ge W-C`$. By (b) there, $`\tilde U(x)-\mu\le C+W`$ for all $`x`$, because the site used there is occupied.

*(i) The maximum is near $`k`$.* Let $`\Psi(z)=\tilde U(z)-c|z-k|^2`$ on $`\mathbb R^3`$, with a global maximum at $`z^*`$. From $`\Psi(z^*)\ge\Psi(k)`$ we get $`c|z^*-k|^2\le\tilde U(z^*)-\tilde U(k)\le C`$. So $`|z^*-k|\le C`$.

*(ii) The potential is large in a ball of radius of order $`\sqrt W`$.* Let $`w=\Psi(z^*)-\Psi\ge0`$. Then $`w(z^*)=0`$ and $`|\Delta w|\le K`$ with $`K`$ absolute. Let $`R=\kappa\sqrt W`$ with $`\kappa\le1`$ to be chosen, $`R\ge10`$ and $`L\gt 4R`$. The mean of $`w`$ over $`B_R(z^*)`$ is at most $`KR^2/10`$. For a lattice point $`a\in B_{R-1}(z^*)`$, $`w(a)`$ is at most the mean of $`w`$ over $`B_1(a)`$ plus $`K/10`$.
The balls $`B_1(a)`$ cover each point at most $`C`$ times, so $`\sum_{a\in B_{R-1}(z^*)}w(a)\le CR^5`$. Hence the set $`X`$ of lattice points $`a\in B_{R-1}(z^*)`$ with $`w(a)\gt W/8`$ has at most $`8CR^5/W=C\kappa^2R^3`$ elements.
Let $`a\in B_{R-1}(z^*)\setminus X`$ be occupied. Then $`\tilde U(a)\ge\Psi(a)\ge\Psi(z^*)-W/8\ge\tilde U(k)-W/8\ge\mu+\frac78W-C`$. Stability gives $`\varphi_a=\varepsilon_a-u_a\le\mu+\frac m2-\tilde U(a)+C\le-\frac78W+C\le-\frac W2`$ for $`W\ge W_0`$.

*(iii) At a maximum nearly half of the sites are occupied.* Let $`r=R-2`$, $`\Gamma(z)=\frac1{4\pi}(\frac1{|z-z^*|}-\frac1r)^+`$ and $`\gamma_a=\int\eta_0(z-a)\Gamma(z)dz`$. As in Lemma 5, $`\int\Delta\Psi\,\Gamma\le0`$. Since $`\Delta\Psi=-4\pi\varrho-6c`$ and $`\int\Gamma=r^2/6`$, this reads $`\sum_aq_a\gamma_a\ge-\frac{c\,r^2}{4\pi}`$.
For $`|z-z^*|\le r/2`$ we have $`\Gamma\ge\frac1{4\pi r}`$, so $`\Sigma:=\sum_a\gamma_a\ge c_2R^2`$ with $`c_2\gt 0`$ absolute. Also $`\gamma_a\le C/(1+|a-z^*|)`$, and $`\gamma_a=0`$ unless $`a\in B_{R-1}(z^*)`$. Choose $`c\le4\pi c_2/20`$. Then $`\sum_an_a\gamma_a\ge(\frac12-\frac1{20})\Sigma`$.
The sum of $`\gamma_a`$ over $`X`$ is largest when $`X`$ is the set of the lattice points closest to $`z^*`$. So it is at most $`C(\kappa^2R^3)^{2/3}+C\le C\kappa^{4/3}R^2+C\le\frac1{20}\Sigma`$ if $`\kappa`$ is small and $`W\ge W_0`$. The occupied sites outside $`X`$ have $`\varphi_a\le-W/2`$ by (ii), and $`k`$ is empty. Hence

```math
S(z^*):=\sum_{a\ne k}\gamma_a1\{\varphi_a\le-W/2\}\ge0.4\,\Sigma .\qquad(4)
```

*(iv) This has small probability.* Fix $`z`$ with $`|z-k|\le C`$ in place of $`z^*`$. The variables in $`S(z)`$ are independent and $`P(\varphi_a\le-W/2)=\frac14`$, so $`ES(z)\le\frac14\Sigma(z)`$. Also $`\sum_a\gamma_a^2\le C\sum_{|a-z|\le R}(1+|a-z|)^{-2}\le CR`$. By Hoeffding's inequality $`P(S(z)\ge0.35\,\Sigma(z))\le\exp(-2(0.1\,\Sigma)^2/\sum\gamma_a^2)\le e^{-c''R^3}`$.
As a function of $`z`$, $`\gamma_a`$ has a gradient of size at most $`C/(1+|a-z|)`$, because the derivative can be put on $`\eta_0`$. So $`S(z)`$ and $`\Sigma(z)`$ change by at most $`ChR^2`$ when $`z`$ moves by $`h\le1`$. With a small absolute $`h`$, (4) for some $`z^*`$ in the ball $`|z^*-k|\le C`$ implies $`S(z)\ge0.35\,\Sigma(z)`$ for one of the points $`z`$ of a net with an absolute number of points. Since $`R^3=\kappa^3W^{3/2}`$, the union bound proves the lemma. $`\square`$

**Lemma 8 (response with a cutoff).** Let $`\chi(\varphi)=\min(1,W-|\varphi|)`$ for $`|\varphi|\le W`$ and $`\chi=0`$ outside. With $`g`$, $`l`$ and "isolated" from Section 4,

```math
P(|T_k|\le W-1,\ F_l(k))\le C\,W^{3/2}l^{-1/2}+C\,l^3e_W .
```

Proof. As in Lemma 3, let $`Q_k=(\theta*q)_k`$. For fixed $`\varphi_a`$, $`a\ne k`$, it equals $`Q^{(1)}`$ for $`\varphi_k\lt T_k`$ and $`Q^{(0)}`$ for $`\varphi_k\gt T_k`$. Since $`\chi(\pm W)=0`$, $`\int_{-W}^W\chi'(\varphi_k)Q_k\,d\varphi_k=\chi(T_k)(Q^{(1)}-Q^{(0)})=-\chi(T_k)(\theta*\nu)_k`$. This is also true for $`|T_k|\ge W`$, where both sides are 0.
With $`\nu_k=-1`$ and (2), and with $`(\chi\nu)_a=\chi(\varphi_a)\nu_a`$ on a wall,

```math
\sum_{walls}\int\sum_y(g*\chi\nu)(y)\,(g*\nu)(y)\,d\mathbf m=\sum_kE[\chi'(\varphi_k)Q_k]=E\sum_y(g*\chi')(y)\,(g*q)(y).\qquad(5)
```

The $`\chi'(\varphi_k)`$ are independent with mean 0 and variance $`1/W`$. So the right side is at most $`(N W^{-1}\sum g^2)^{1/2}(N\sup(g*q)^2)^{1/2}\le CN(W/l)^{1/2}`$.

*Lower bound for the left side.* Call $`a`$ an edge flip if $`\nu_a\ne0`$ and $`|\varphi_a|\gt W-1`$. Call $`y`$ mixed if there are $`a,a'`$ with $`g(y-a)g(y-a')\ne0`$ and $`\nu_a\nu_{a'}=-1`$.
If $`y`$ is not mixed, all terms of both factors have the same sign. If $`M_y`$ is the number of $`a`$ with $`|a-y|\le l/4`$, $`\nu_a\neq0`$ and $`|\varphi_a|\le W-1`$, the product is at least $`l^{-3}M_y^2\ge l^{-3}M_y`$.
For every $`y`$, with $`v=(g*\nu)(y)`$ and $`e=(g*(1-\chi)\nu)(y)`$, the product is $`(v-e)v\ge-e^2/4`$. Here $`|e|\le l^{-3/2}M^e_y`$, where $`M_y^e\le Cl^3`$ is the number of edge flips with $`|a-y|\lt l/2`$. So $`e^2\le CM^e_y`$ and $`\sum_ye^2\le Cl^3\,\#\{\text{edge flips}\}`$.
An isolated $`k`$ with $`|\varphi_k|\le W-1`$ is counted in $`M_y`$ for at least $`c\,l^3`$ points $`y`$, and none of these $`y`$ is mixed, as in the proof of Lemma 4. Hence on every wall

```math
\#\{\text{isolated }k:|\varphi_k|\le W-1\}\le C\sum_y(g*\chi\nu)(y)(g*\nu)(y)+C\,l^3\,\#\{\text{edge flips}\}.\qquad(6)
```

Integrate over the walls. By (2) and translation invariance the left side becomes $`\frac N{2W}P(|T_k|\le W-1,\nu\text{ isolated at }k)`$, and the edge flips give $`\frac N{2W}P(W-1\lt |T_k|\lt W)\le\frac N{2W}e_W`$. For $`\nu=n^{(0)}-n^{(1)}`$, "isolated at $`k`$" is $`F_l(k)`$. With (5), $`P(|T_k|\le W-1,F_l(k))\le CW(W/l)^{1/2}+Cl^3e_W`$. $`\square`$

**End of the proof of Theorem A.** Let $`\delta=2\varepsilon+m`$. By the proof of Lemma 1, a site $`k`$ that is occupied and in the band has $`b_k\ge-\varepsilon`$ and $`0\le T_k-\varphi_k\le\delta`$. Given the other variables, this has probability at most $`\delta/(2W)`$. So

```math
P(|\tilde\varepsilon_k|\le\varepsilon,n_k^*=1)\le\frac\delta{2W}\Big(P(|T_k|\le W-1,\ b_k\ge-\varepsilon)+e_W\Big).
```

The proof of Lemma 2 bounds the length of a set of values of $`\varphi_a`$ by $`2\varepsilon+m`$. For the uniform law it gives $`P(b_k\ge-\varepsilon,\nu_a=+1)\le(2\varepsilon+m)/(2W)`$ when $`V(a-k)\gt 2\varepsilon`$. Sum over $`|a-k|\lt l`$ and use Lemma 8. For $`4\le l\le1/(3\varepsilon)`$ and $`L\to\infty`$ (so $`m\to0`$), and with the same bound for empty sites by the exchange,

```math
\limsup_LN_L(\varepsilon;W)\le\frac{C\varepsilon}W\Big(\frac{l^3\varepsilon}W+W^{3/2}l^{-1/2}+l^3e_W+e_W\Big)\le C\,W^{1/2}\varepsilon\,\big(l^3\varepsilon+l^{-1/2}+l^3e_W\big).
```

Take $`l=4x^{-2/7}`$ with $`x=\min(1,\max(\varepsilon,e_W))`$. Then $`4\le l\le4\varepsilon^{-2/7}\le1/(3\varepsilon)`$ for $`\varepsilon\le12^{-7/5}`$, and the bracket is at most $`Cx^{1/7}\le C(\varepsilon^{1/7}+e_W^{1/7})`$. Lemma 7 gives Theorem A with $`c_*=c'/7`$. For $`\varepsilon\gt 12^{-7/5}`$ the bound is trivial with a larger $`C`$, since $`N_L\le1`$. $`\blacksquare`$

## 8. What this does not give
- **The first milestone for the uniform law.** Theorem A leaves the term $`C\,W^{1/2}\varepsilon\,e^{-c_*W^{3/2}}`$. It comes from walls where a site with $`\varphi_k`$ within distance 1 of $`\pm W`$ changes its occupation. A cutoff closer to the edge does not remove it: the variance of $`\chi'`$ grows like the inverse of the width, and flips at the edge with no other flip nearby are not controlled by our method.
  A proof that $`P(W-\eta\le|T_k|\le W)`$ is bounded by a power of $`\eta`$, uniformly in $`L`$, for flips that are isolated on all scales, would be the missing step.
- **Milestones 2 to 4 and the question itself.** The exponent 3, any lower bound, and the choice between a quadratic law and depletion stay open for every disorder law. An upper bound with exponent $`8/7`$ is compatible with both alternatives.
- **Constants.** $`c_*`$, $`C`$ and $`W_0`$ are absolute but not computed.
