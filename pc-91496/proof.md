# First narrowing of a drying elastic array: the Gumbel law holds at every fixed width fraction

## 0. Statement

Indices $`j`$ are taken modulo $`N=2m^3`$. Put $`E=m^{-4}`$, $`T=1/(2E)`$, and consider

```math
F_j=\frac{V_j^3}{h_j^6}\dot h_j+\frac{V_j}{h_j^2},\qquad F_{j+1}-2F_j+F_{j-1}=4(h_j-1),\qquad \dot V_j=-Eh_j ,\tag{0.1}
```

with mean width one. The number $`A_*`$, the constants $`G=(3\pi)^{-1/4}`$, $`b_m=\sqrt{2\log(2m\sqrt{2/3}/\pi)}`$, $`u_m=b_m+z/b_m`$ and the random data

```math
V_j(0)=1,\qquad h_j(0)=1+\frac{A_*e^{-m^4/2}}{mGu_m}(\xi_j-\bar\xi)\tag{0.2}
```

are those of the question, and the data are conditioned on $`\max_j|h_j(0)-1|\le 1/8`$.

**Theorem.** Fix $`z\in\mathbb R`$ and $`\kappa\in(0,1)`$. Then

```math
\lim_{m\to\infty}\Pr\{\text{some }h_j(t)\le 1-\kappa\text{ at some }0\le t\le T\text{ while the solution exists}\}=1-\exp(-e^{-z}).
```

The case $`\kappa=1/4`$ is the question. Moreover the probability that some width reaches $`1-(\log m)/m`$ but no width reaches $`1-\kappa`$ tends to zero.

**What was known.** The proposal note (Zhang and Cui, repository evaporating-gap-onset, version f6b2b28) states the same limit with $`1-\kappa`$ replaced by $`1-(\log m)/m`$, which gives the upper bound for the limit above. It leaves the growth of a localized peak from $`(\log m)/m`$ to a fixed size open. The scaling, the entry into the final window (Section 2), the shooting comparison (Section 3.2) and the form of the energy inequality (Section 7) follow that note. They are proved again here, so that the argument does not depend on it. This includes the existence and uniqueness of $`A_*`$, which the question takes as given and which is proved in Lemma 3.0. New are Sections 4, 5, 6 and 8, which carry the comparison to amplitude of order one. The general strategy (an approximate solution of high order plus an energy estimate with a polynomial loss) is the one used by Grenier for nonlinear instability of flows.

**Plan.** The array is compared with an approximate solution whose residual is smaller than any prescribed power of $`1/m`$. The approximate solution is built by iteration on complex strips in the slow space variable. The strips shrink like the inverse of the current maximal amplitude. An energy estimate with a loss $`m^{C}`$, where $`C`$ does not depend on the order of the approximation, then controls the true array until the amplitude is $`\kappa'\gt \kappa`$.

## 1. Notation and exact reductions

### 1.1 Constants

Put $`\delta=1/m`$, $`B=\log m`$, $`q=\Delta=\delta^2`$. Then $`N\Delta=2m`$. Fix $`\kappa'=(1+\kappa)/2`$ and $`\kappa''=(1+\kappa')/2`$, so $`\kappa\lt \kappa'\lt \kappa''\lt 1`$. An integer $`k\ge2`$ (the order of the approximation) is fixed at the end, in Section 8, in terms of $`\kappa`$ only.

The letters $`C,c\gt 0`$ denote constants that may depend on $`\kappa,z`$ and $`k`$ but not on $`m`$. The constant $`C_E`$ and all constants called *absolute* depend on $`\kappa`$ and $`z`$ only, and not on $`k`$. The symbol $`B^C`$ stands for a power of $`\log m`$ whose exponent may change from line to line and may depend on $`k`$. The letter $`E`$ is the evaporation rate and $`\mathbb E`$ is the expectation. All statements are for $`m`$ large. Any fixed power of $`\delta`$ beats any $`B^C`$, and $`e^{-cB^2}`$ beats any power of $`\delta`$. A bound of the type $`m^Ce^{-cB^2}`$ is called *negligible*.

### 1.2 Equations for deviations

Let $`u=1-Et`$, $`a_j=h_j-1`$, $`b_j=u-V_j`$. Both arrays have mean zero, because the mean of $`h_j`$ is one. Let $`P`$ be the projection off constants, and let $`D`$ be minus one quarter of the periodic second difference,

```math
(Df)_j=\tfrac14(2f_j-f_{j+1}-f_{j-1}).
```

Let $`\mathcal A`$ be the inverse of $`D`$ on arrays of mean zero. On the Fourier mode of angle $`\varphi`$ the symbol of $`D`$ is $`\sin^2(\varphi/2)`$. With

```math
R(a,b)=\frac{(u-b)^3}{(1+a)^6},\qquad p(a,b)=\frac{u-b}{(1+a)^2},
```

applied componentwise, (0.1) is equivalent to

```math
P[R(a,b)\dot a+p(a,b)]+\mathcal Aa=0,\qquad \dot b=Ea .\tag{1.1}
```

Indeed $`F=R\dot a+p`$ and (0.1) says $`-DF=a`$. Applying $`\mathcal A`$ gives (1.1), and applying $`D`$ to (1.1) returns (0.1). While $`\min(1+a_j)\gt 0`$ and $`\min(u-b_j)\gt 0`$ the form $`\langle v,R v\rangle`$ is positive on mean-zero $`v`$, so $`PRP`$ is invertible there and (1.1) is a smooth ordinary differential equation. The solution exists as long as $`|a_j|\le\kappa''`$ and $`|b_j|\le1/4`$ (recall $`u\ge1/2`$).

### 1.3 The final window

Let $`s=\delta^2(t-T)`$. Then $`dt=m^2ds`$, $`\partial_t=\delta^2\partial_s`$ and $`u=\frac12-\delta^2s`$. The final window is $`-B\le s\le0`$. Its initial time is $`t_0`$. The sites are placed at $`y_j=j\Delta`$ on the circle $`\mathbb R/2m\mathbb Z`$.

### 1.4 Splitting into two parities

For a function $`f`$ of $`y`$ put

```math
(\mathcal Df)(y)=\tfrac14\big(2f(y)-f(y+\Delta)-f(y-\Delta)\big).
```

For sampled functions one computes directly

```math
D[f(y_j)]=(\mathcal Df)(y_j),\qquad D[(-1)^jf(y_j)]=(-1)^j\big((1-\mathcal D)f\big)(y_j).\tag{1.2}
```

For functions $`X,Z,Y,Q`$ of $`(t,y)`$ consider arrays $`a_j=(-1)^jX+Z`$, $`b_j=(-1)^jY+Q`$ at $`y=y_j`$. Put $`a_\pm=\pm X+Z`$, $`b_\pm=\pm Y+Q`$, $`R_\pm=R(a_\pm,b_\pm)`$, $`p_\pm=p(a_\pm,b_\pm)`$, and let the index $`e`$ or $`o`$ denote half the sum or half the difference of the values with sign $`+`$ and $`-`$. Then $`R\dot a+p-u=(-1)^jF_o+F_e`$ with

```math
F_o=R_eX_t+R_oZ_t+p_o,\qquad F_e=R_eZ_t+R_oX_t+p_e-u .\tag{1.3}
```

Under $`(X,Y,X_t)\to-(X,Y,X_t)`$ with $`(Z,Q,Z_t)`$ fixed, $`F_o`$ changes sign and $`F_e`$ does not. Also $`F_e=0`$ when all arguments vanish.

By direct computation, for $`Z=Q=0`$,

```math
p_o+X=-\frac{(2u-1)X+(1+X^2)Y+2X^3-X^5}{(1-X^2)^2}.\tag{1.4}
```

Thus $`F_o+X=0`$ with $`Z=Q=0`$ is the equation of the exactly alternating array,

```math
X_t=\mathfrak g(u,X,Y):=\frac{(2u-1)X+(1+X^2)Y+2X^3-X^5}{\mathcal R},\qquad \mathcal R=(1-X^2)^2R_e(X,0,Y,0).\tag{1.5}
```

In the scaled variables $`X=\delta H`$, $`Y=\delta^3W`$ the relation $`Y_t=EX`$ reads $`W_s=H`$. Put

```math
g_0(s,H,W)=-16sH+8W+16H^3 .
```

Since $`2u-1=-2\delta^2s`$, equation (1.5) becomes $`H_s=g_0+\Psi`$ with

```math
\Psi(s,H,W)=g_0\Big(\frac1{8\mathcal R}-1\Big)+\frac{\delta^2H^2(W-H^3)}{\mathcal R}.\tag{1.6}
```

At $`X=Y=0`$ we have $`\mathcal R=u^3=\frac18+O(\delta^2|s|)`$, and $`\mathcal R`$ is even in $`(X,Y)`$. Therefore $`\frac1{8\mathcal R}-1=O(\delta^2|s|+|X|^2+|Y|^2)`$ for small complex $`X,Y`$.

## 2. Entry into the final window

### 2.1 A time weight

Let $`\lambda=(2u-1)/u^3\ge0`$ and $`L(t)=\exp(-\int_t^T\lambda)`$. Since $`dt=-du/E`$ and $`\int_{1/2}^{1}(2v-1)v^{-3}dv=\frac12`$, we get $`L(0)=e^{-m^4/2}`$. With $`v=\frac12+x`$ one has $`(2v-1)v^{-3}=16x(1+O(x))`$, hence uniformly on the window

```math
L(t)=e^{-8s^2}(1+O(\delta^2B^3))=\theta(s)(1+o(1)),\qquad \theta(s):=e^{-8s^2}.\tag{2.1}
```

Because $`u\le1`$, $`\lambda(w)\ge2u(w)-1=2E(T-w)`$. So for $`v\le t`$

```math
\frac{L(v)}{L(t)}\le\exp\{-2E(T-t)(t-v)-E(t-v)^2\},
```

```math
\mathfrak w(t):=\int_0^t\frac{L(v)}{L(t)}dv\le\frac{Cm^2}{1+|s|},\qquad \int_0^TE\mathfrak w\,dt\le C\log m,\qquad \int_{t_0}^TE\mathfrak w\,dt\le C\log B .\tag{2.2}
```

The last two bounds use $`E\,m^2\,dt=ds`$ and $`|s|\le m^2/2`$. All constants in (2.2) are absolute.

### 2.2 Linear transfer

Linearize (1.1) at zero. On the mode of angle $`\pi+\vartheta`$, $`-\pi\lt \vartheta\lt \pi`$, the symbol of $`\mathcal A`$ is $`\alpha=\sec^2(\vartheta/2)\ge1`$. The linearization is $`u^3\dot f-2uf-g+\alpha f=0`$, that is

```math
\dot f=\frac{2u-\alpha}{u^3}f+\frac g{u^3},\qquad\dot g=Ef,\qquad(f,g)(0)=(1,0).\tag{2.3}
```

Solutions are nonnegative. By comparison $`f`$ and $`g`$ decrease when $`\alpha`$ increases.

**Lemma 2.1.** (i) For all $`\alpha\ge1`$ and $`t\le T`$, $`f(t)+g(t)\le m^CL(t)/L(0)`$. (ii) For $`|\vartheta|\le\Delta B`$ and $`\omega=\vartheta/\Delta`$,

```math
L(0)f(t_0)=\frac{e^{-8B^2}}{\delta\sqrt{2B}}e^{-3\omega^2/8}(1+O(B^{-2})),\qquad\frac{g(t_0)}{f(t_0)}=\frac{\delta^2}{16B}(1+O(B^{-2})).
```

*Proof.* (i) By monotonicity take $`\alpha=1`$. Let $`\zeta(t)=\sup_{v\le t}f(v)L(0)/L(v)`$. From (2.3), $`(fL(0)/L)^{\cdot}=gL(0)/(Lu^3)`$ and $`g(t)L(0)/L(t)\le E\mathfrak w(t)\zeta(t)`$. So $`\zeta(t)\le1+8\int_0^tE\mathfrak w\,\zeta`$, and Gronwall with (2.2) gives $`\zeta\le m^C`$. The bound for $`g`$ follows.

(ii) Put $`d=2u-\alpha`$. On $`[0,t_0]`$ we have $`0\lt d\le1`$, because $`\alpha-1\le C\delta^4B^2`$ and $`2u-1\ge2\delta^2B`$. Moreover $`d(t_0)=2\delta^2B(1+O(\delta^2B))`$ and $`\dot d=-2E`$. Let $`r=g/f`$ and $`r_0=Eu^3/d`$. Then $`\dot r=E-dr/u^3-r^2/u^3`$ and

```math
(r-r_0)^{\cdot}=-\frac{d+r+r_0}{u^3}(r-r_0)-\frac{r_0^2}{u^3}-\dot r_0,\qquad|\dot r_0|+8r_0^2\le CE^2/d^2 .
```

Since $`r,r_0\ge0`$ and $`u\le1`$, the damping rate is at least $`d`$. As $`d`$ decreases, variation of constants gives

```math
|r-r_0|(t)\le CEe^{-\int_0^td}+\frac{CE^2}{d(t)^2}\int_0^te^{-(t-v)d(t)}dv\le CEe^{-\int_0^td}+\frac{CE^2}{d(t)^3}.
```

The time integral of the first term is $`O(E)`$ up to a negligible quantity, because $`d\ge c`$ on $`[0,T/2]`$, so that the exponential is at most $`e^{-cT}`$ afterwards. The integral of the second one is at most $`CE/d(t_0)^2=O(B^{-2})`$. At $`t_0`$ one gets $`|r-r_0|/r_0\le CE/d(t_0)^2+o(B^{-2})=O(B^{-2})`$, and $`r_0(t_0)=\delta^2/(16B)\,(1+O(\delta^2B))`$. This is the second claim. For the first one integrate $`\dot f/f=d/u^3+r_0/u^3+(r-r_0)/u^3`$. The middle term gives $`\int E\,dt/d=\frac12\log\frac{2-\alpha}{2u_0-\alpha}`$, where $`u_0=\frac12+\delta^2B`$, and its exponential is $`(\delta\sqrt{2B})^{-1}(1+O(\delta^2B))`$. The first term gives

```math
\frac1E\int_{u_0}^1\frac{2v-\alpha}{v^3}dv=\frac1E\Big(-2+\frac\alpha2+\frac2{u_0}-\frac\alpha{2u_0^2}\Big).
```

At $`u_0=\frac12`$ this is $`E^{-1}(2-\frac{3\alpha}2)`$. The derivative in $`u_0`$ is $`-(2u_0-\alpha)u_0^{-3}`$. With $`x=\delta^2B`$ and $`\alpha=1+\vartheta^2/4+O(\vartheta^4)`$ the bracket is $`\frac12-\frac38\vartheta^2-8x^2+O(x^3+x\vartheta^2+\vartheta^4)`$. Division by $`E=\delta^4=\Delta^2`$ gives $`\frac{m^4}2-\frac38\omega^2-8B^2+O(\delta^2B^3)`$. $`\square`$

### 2.3 The Gaussian field

Let $`\widehat\xi`$ be the unitary discrete Fourier transform of the real array $`((-1)^j\xi_j)`$, with frequencies $`\vartheta_n=2\pi n/N`$, and put $`\omega_n=\vartheta_n/\Delta=\pi n/m`$. Define for complex $`y`$

```math
U_m(y)=\frac1{G\delta\sqrt N}\sum_{|\omega_n|\le B}e^{-3\omega_n^2/8}\,\widehat\xi_n\,e^{i\omega_ny},\qquad A(y)=A_*\frac{U_m(y)}{u_m}.\tag{2.4}
```

It is real for real $`y`$. The removed sample mean corresponds to $`\vartheta=\pm\pi`$ and is outside this band.

**Lemma 2.2.** Let $`\mathcal M`$ be a family of real even multipliers $`\mu(\omega)`$ with $`|\mu|\le1`$, one for each $`m`$. With probability tending to one, the field obtained from (2.4) by inserting $`\mu(\omega_n)`$ satisfies $`\sup_{|\mathrm{Im}\,y|\le1}|U|\le C\sqrt B`$.

*Proof.* Let $`|\mathrm{Im}\,y|\le2`$. The real and the imaginary part of $`U(y)`$ are centered Gaussian variables. Since $`|e^{i\omega y}|\le e^{2|\omega|}`$, their variances are at most

```math
\frac{C}{\delta^2N}\sum_ne^{-3\omega_n^2/4+4|\omega_n|}\le\sigma_0^2
```

with an absolute $`\sigma_0`$, because the spacing of the $`\omega_n`$ is $`\pi/m`$ and $`\delta^2N=2m`$. For an integer $`p\ge1`$ and real $`a,b`$ we have $`(a^2+b^2)^p\le2^{p-1}(a^{2p}+b^{2p})`$, and a centered Gaussian variable of variance at most $`\sigma_0^2`$ has $`2p`$-th moment at most $`(2p-1)!!\,\sigma_0^{2p}\le(2p\sigma_0^2)^p`$. So $`\mathbb E|U(y)|^{2p}\le(4p\sigma_0^2)^p`$.

The function $`U^p`$ is holomorphic, so $`|U|^{2p}=|U^p|^2`$ is subharmonic, and its value at a point is at most its mean over a disc about this point. For $`|\mathrm{Im}\,y_0|\le1`$ the unit disc about $`y_0`$ lies in $`|\mathrm{Im}\,y|\le2`$. If $`y_0`$ runs through a unit square $`J_1`$ in the strip $`|\mathrm{Im}\,y|\le1`$, all these discs lie in one rectangle $`J_2`$ of area at most $`12`$ in $`|\mathrm{Im}\,y|\le2`$. Therefore

```math
\mathbb E\sup_{J_1}|U|^{2p}\le\frac1\pi\int_{J_2}\mathbb E|U(y)|^{2p}\,dy\le4(4p\sigma_0^2)^p .
```

The strip modulo $`2m`$ is covered by $`4m`$ unit squares, so $`\mathbb E\sup|U|^{2p}\le16m(4p\sigma_0^2)^p`$. Take $`p=\lceil B\rceil`$. By Markov's inequality $`\Pr\{\sup|U|^2\gt 4e^2\sigma_0^2p\}\le16m\,e^{-2p}\le16/m\to0`$. $`\square`$

### 2.4 The true array at $`s=-B`$

Let $`\phi,\psi`$ be the linear solution of Section 3.1.

**Lemma 2.3.** There are functions $`H(-B,y)`$, $`W(-B,y)`$, entire in $`y`$, real for real $`y`$, with frequencies in $`|\omega|\le B`$, such that with probability tending to one the solution of (1.1), (0.2) exists on $`[0,t_0]`$, satisfies $`\max_j|a_j(t)|\le m^{C}e^{-cB^2}`$ there, and

```math
\|a(t_0)-((-1)^j\delta H(-B,y_j))\|_2+\|b(t_0)-((-1)^j\delta^3W(-B,y_j))\|_2\le m^{C}e^{-cB^2}\theta(-B).\tag{2.5}
```

Moreover, uniformly for $`|\mathrm{Im}\,y|\le1`$,

```math
\frac{H(-B,y)}{\phi(-B)}=A(y)+O(B^{-2}),\qquad\frac{W(-B,y)}{\psi(-B)}=A(y)+O(B^{-2}).\tag{2.6}
```

*Proof.* Let $`(a^L,b^L)`$ be the linear evolution of (0.2). We work on the event $`\max|\xi_j|\le m`$, whose probability tends to one. The conditioning event also has probability tending to one, so it does not change limits. The largest value of $`\alpha`$ on nonconstant modes is at most $`N^2`$. By Lemma 2.1(i), $`\|a^L\|_2+\|\dot a^L\|_2+\|b^L\|_2\le m^CL(t)`$ on $`[0,t_0]`$.

*Omitted modes.* For $`|\vartheta|\gt \Delta B`$ monotonicity in $`\alpha`$ and Lemma 2.1(ii) at $`|\vartheta|=\Delta B`$ give the transfer factors an extra factor at most $`Ce^{-3B^2/8}`$. So the part of $`a^L(t_0),b^L(t_0)`$ with $`|\vartheta|\gt \Delta B`$ has 2-norm at most $`m^Ce^{-3B^2/8}\theta(-B)`$. Let $`(-1)^j\delta H(-B,y_j)`$ and $`(-1)^j\delta^3W(-B,y_j)`$ be the remaining parts, and extend them by the exponentials $`e^{i\omega_ny}`$.

*Relation (2.6).* The mode coefficient of $`a^L(t_0)`$ is $`\delta L(0)A_*(Gu_m)^{-1}f(t_0)\widehat\xi_n`$. By Lemma 2.1(ii) and the asymptotics (3.2),

```math
\delta H(-B,y)=\delta\,\frac{A_*}{u_m}\,\frac{e^{-8B^2}}{\sqrt{2B}}\,\frac1{G\delta\sqrt N}\sum_{|\omega_n|\le B}(1+O(B^{-2}))e^{-3\omega_n^2/8}\widehat\xi_ne^{i\omega_ny},
```

and $`e^{-8B^2}/\sqrt{2B}=\phi(-B)(1+O(B^{-2}))`$. The error multipliers are deterministic, real and even. Lemma 2.2 applied to them (divided by $`CB^{-2}`$) bounds the error field by $`CB^{-2}\sqrt B/u_m=O(B^{-2})`$. For $`W`$ use in addition $`g/f=\delta^2/(16B)\,(1+O(B^{-2}))`$ and $`\psi(-B)/\phi(-B)=(16B)^{-1}(1+O(B^{-2}))`$.

*Nonlinear error.* Apply Lemma 7.1 and (7.3) below on $`[0,t_0]`$ with the comparison path $`(a^L,b^L)`$ and zero initial error. The residual of this path is $`r=P[(R(a^L,b^L)-u^3)\dot a^L+p(a^L,b^L)-u+2ua^L+b^L]`$, so $`\|r\|_2\le m^CL(t)^2`$ by Taylor's formula. As long as $`\|e\|_2\le L(t)`$ we have $`\|d\|_2\le m^CL(t)`$ and $`\int M\,dt\le C+m^CL(t_0)\le C`$, since all terms of $`M`$ except $`E`$ are bounded by $`m^CL(t)`$ and $`\int_0^TE\,dt=\frac12`$. Then (7.3) and (2.2) give $`\|e(t)\|_2\le m^CL(t)\int_0^{t}L\,dv\le m^CL(t)L(t_0)`$. This is much smaller than $`L(t)`$, so the condition $`\|e\|_2\le L`$ never fails and the solution exists on $`[0,t_0]`$. At $`t_0`$ the error in $`a`$ and in $`b`$ is at most $`m^CL(t_0)^2`$. $`\square`$

## 3. The scalar shooting problem

### 3.1 Linear solution and shots

For $`c_1=\sqrt{2/\pi}`$ and $`I_\beta(s)=\int_0^\infty t^\beta e^{-8(t-s)^2}dt`$ put $`\phi=2c_1I_{-1/2}`$ and $`\psi=4c_1I_{1/2}`$. Integration by parts gives $`I_{1/2}'=\frac12I_{-1/2}`$, and differentiation under the integral gives $`I_{-1/2}'=16(I_{1/2}-sI_{-1/2})`$. So

```math
\phi'=-16s\phi+8\psi,\qquad\psi'=\phi.\tag{3.1}
```

For $`s=-r`$, $`r\to\infty`$, $`I_\beta(-r)=e^{-8r^2}\int_0^\infty t^\beta e^{-16rt-8t^2}dt=e^{-8r^2}(16r)^{-\beta-1}(\Gamma(\beta+1)+O(r^{-2}))`$. Therefore

```math
\phi(-r)=\frac{e^{-8r^2}}{\sqrt{2r}}(1+O(r^{-2})),\qquad\frac{\psi(-r)}{\phi(-r)}=\frac1{16r}(1+O(r^{-2})),\qquad\phi+\psi\le C\theta\text{ on }(-\infty,0].\tag{3.2}
```

The propagator $`\mathcal U(s,s')`$ of (3.1), $`s'\le s\le0`$, has nonnegative entries, because the off-diagonal coefficients are positive. Since $`(\phi,\psi)`$ is a solution,

```math
|v|\le c\,(\phi,\psi)(s')\ \text{componentwise}\ \Longrightarrow\ |\mathcal U(s,s')v|\le c\,(\phi,\psi)(s).\tag{3.3}
```

A *shot* $`(H_A,W_A)`$ with $`A\gt 0`$ is the solution of $`H'=g_0(s,H,W)`$, $`W'=H`$ on a maximal interval from $`-\infty`$ with $`W(-\infty)=0`$ and $`H\sim A\phi`$. It solves $`(H,W)=A(\phi,\psi)+\int_{-\infty}^s\mathcal U(s,s')(16H^3,0)ds'`$. For $`A`$ in a compact set, (3.3) and $`\int_{-\infty}^s\phi^2\to0`$ make the right side a contraction in the norm $`\sup(|H|/\phi+|W|/\psi)`$ on a ball, on $`(-\infty,s_0]`$ with $`s_0`$ sufficiently negative. This gives existence and

```math
|H_A-A\phi|\le C\phi\int_{-\infty}^s\phi^2,\qquad|W_A-A\psi|\le C\psi\int_{-\infty}^s\phi^2\qquad(s\le s_0).\tag{3.4}
```

Two solutions with the stated behaviour at $`-\infty`$ have difference $`o(1)(\phi,\psi)`$ there, and Gronwall's inequality with the integrable factor $`C\phi^2`$ shows that they agree. So the shot is unique. It is positive. For $`A_1\lt A_2`$ the difference $`(h,w)`$ satisfies $`h'=-16sh+8w+16(H_1^2+H_1H_2+H_2^2)h`$, $`w'=h`$, hence

```math
H_2-H_1\ge(A_2-A_1)\phi,\qquad W_2-W_1\ge(A_2-A_1)\psi\tag{3.5}
```

as long as both exist.

### 3.2 Near-critical shots

**Lemma 3.0.** There is exactly one $`A_*\gt 0`$ whose shot is finite for all $`s\lt 0`$ and satisfies $`H(s)\to+\infty`$ as $`s\uparrow0`$.

*Proof.* For $`s\le0`$ a shot has $`H'\ge16H^3\gt 0`$, so $`H`$ increases. If $`H`$ is bounded up to some time, so is $`W`$, and the shot continues. Hence a shot either is finite on $`(-\infty,0]`$ or has $`H\to\infty`$ at a time $`s_A\le0`$. Let $`\mathcal F`$ be the set of $`A\gt 0`$ with a finite shot on $`(-\infty,0]`$ and $`\mathcal B`$ the set of $`A\gt 0`$ with $`s_A\lt 0`$.

*Both sets are nonempty.* The integral $`\int_{-\infty}^0\phi^2`$ is finite, so for small $`A`$ the contraction above works on all of $`(-\infty,0]`$, and $`A\in\mathcal F`$. By (3.5) in the limit $`A_1\to0`$, or directly from the integral equation, $`H_A(-1)\ge A\phi(-1)`$ if the shot reaches $`-1`$. Then $`(H^{-2})'\le-32`$ gives $`s_A\le-1+\frac1{32A^2\phi(-1)^2}\lt 0`$ for large $`A`$.

*Both sets are open.* The values of a shot at an early time depend continuously on $`A`$, by the contraction. So $`\mathcal F`$ is open by continuous dependence on a compact interval. If $`A\in\mathcal B`$, choose $`s'\lt s_A`$ with $`H_A(s')=M'`$ and $`M'^{-2}\lt |s_A|`$. For amplitudes near $`A`$ we have $`H(s')\ge M'/2`$, and then the explosion happens before $`s'+\frac{4}{32M'^2}\lt s_A+|s_A|=0`$. So $`\mathcal B`$ is open.

*Existence.* By (3.5) $`A\in\mathcal B`$ and $`A'\gt A`$ imply $`A'\in\mathcal B`$. Let $`A_*=\inf\mathcal B\gt 0`$. It is not in $`\mathcal B`$, because $`\mathcal B`$ is open. It is not in $`\mathcal F`$, because $`\mathcal F`$ is open and every neighbourhood of $`A_*`$ meets $`\mathcal B`$. So $`s_{A_*}=0`$.

*Uniqueness.* Let $`A_1\lt A_2`$ both have $`s_A=0`$. The comparison in the proof of Lemma 3.1 below uses only that one of the two shots explodes exactly at $`0`$. It gives $`H_{A_1}^{-2}\ge c(A_2-A_1)`$ on $`[-1,0)`$ with $`c\gt 0`$, which contradicts $`H_{A_1}\to\infty`$. $`\square`$

**Lemma 3.1.** There are $`\tau_0,c,C\gt 0`$ such that for $`0\lt \tau\lt \tau_0`$: the shot with amplitude $`A_*-\tau`$ exists on $`(-\infty,0]`$ and satisfies $`H\le C\tau^{-1/2}`$ there, and the shot with amplitude $`A_*+\tau`$ explodes at a time $`s_\tau\le-c\tau`$. The time $`s_\tau`$ tends to $`0`$ when $`\tau\to0`$.

*Proof.* Let $`S=H^{-2}`$. Then

```math
S'=32sS-16WH^{-3}-32 .\tag{3.6}
```

For amplitudes near $`A_*`$ the shots exist up to $`-1`$ and are bounded above and below there by continuous dependence. On $`[-1,0)`$ all $`S`$ considered are bounded, because $`H`$ increases. Denote by $`1`$ and $`2`$ two shots with $`A_1\lt A_2`$ and one of them equal to $`A_*`$. The first one has bounded $`W_1`$ up to the first explosion: if it is the shot $`A_*`$, then $`S'\le-32+CS`$ near $`s=0`$ by (3.6) and $`W\le C+H`$, so $`H\le C|s|^{-1/2}`$, which is integrable. If $`A_1\lt A_*`$, then $`W_1\le W_{A_*}`$. With $`\Theta_*=S_1-S_2\gt 0`$ and $`H^{-3}=S^{3/2}`$,

```math
\Theta_*'=32s\Theta_*-16W_1(S_1^{3/2}-S_2^{3/2})+16(W_2-W_1)S_2^{3/2}\ge-C\Theta_* .
```

By (3.5) $`\Theta_*(-1)\ge c(A_2-A_1)`$, so $`\Theta_*\ge c(A_2-A_1)`$ up to the first explosion. For $`A_1=A_*-\tau`$, $`A_2=A_*`$ this gives $`S_1\ge c\tau`$ on $`[-1,0)`$, hence existence up to $`0`$ and beyond, and the bound on $`H`$. On $`(-\infty,-1]`$ the shot is bounded. For $`A_1=A_*`$, $`A_2=A_*+\tau`$ we have $`S_2\le S_{A_*}-c\tau`$ as long as both shots exist. Since $`S_{A_*}\to0`$ at $`0`$, the second shot explodes at some $`s_\tau\lt 0`$. There $`S_{A_*}(s_\tau)\ge c\tau`$. As $`S_{A_*}(0^-)=0`$ and $`|S_{A_*}'|\le C`$ on $`[-1,0)`$, we get $`|s_\tau|\ge c\tau`$. Finally $`s_\tau\to0`$ by continuous dependence on compact intervals of $`(-\infty,0)`$. $`\square`$

## 4. The leading profile on complex strips

Let $`\nu\gt 0`$ be a small absolute constant such that the shot with amplitude $`A_*+3\nu`$ exists on $`(-\infty,-1/2]`$. By Section 9, $`\sup_{\mathbb R}|U_m|/u_m\to1`$ in probability. So with probability tending to one

```math
\sup_{y\in\mathbb R}|A(y)|\le A_*+\nu,\qquad\sup_{|\mathrm{Im}\,y|\le1}|A(y)|\le C .\tag{4.1}
```

By Cauchy's estimate for $`A'`$ there is an absolute $`\eta_0\in(0,1/2)`$ with $`|A(y)|\le A_*+2\nu`$ for $`|\mathrm{Im}\,y|\le2\eta_0`$.

For each complex $`y`$ with $`|\mathrm{Im}\,y|\le2\eta_0`$ let $`(H^0,W^0)(s,y)`$ solve

```math
H_s=g_0(s,H,W),\qquad W_s=H,\qquad(H,W)(-B,y)\text{ as in Lemma 2.3}.\tag{4.2}
```

**On $`[-B,-1]`$.** By (2.6), (3.4) and (3.3), taking absolute values in the Duhamel formula, $`|H^0|\le H_{A_*+3\nu}`$ and $`|W^0|\le W_{A_*+3\nu}`$. Hence $`|H^0|+|W^0|\le C\theta`$ on $`[-B,-1]\times\{|\mathrm{Im}\,y|\le2\eta_0\}`$ and by Cauchy's estimate the first two $`y`$-derivatives are bounded by $`C\theta`$ for $`|\mathrm{Im}\,y|\le\eta_0`$. All these constants are absolute.

**Definitions.** Let $`\mathcal H(s)=\max_{y\in\mathbb R}|H^0(s,y)|`$ and $`\Lambda(s)=1+\max_{-B\le s'\le s}\mathcal H(s')`$. This function is nondecreasing. Let $`\mathsf p\ge2`$ be an integer, chosen later in terms of $`k`$ and $`\kappa`$. Let

```math
s_1=\min\big(0,\ \inf\{s:\Lambda(s)\ge mB^{-\mathsf p}\}\big),\qquad\varepsilon(s)=\delta^2\Lambda(s)^2,\qquad\rho(s)=\frac1{B\Lambda(s)}.
```

So $`\delta^2\le\varepsilon\le B^{-2\mathsf p}`$ on $`[-B,s_1]`$. If $`s_1\lt 0`$ then $`\varepsilon(s_1)=B^{-2\mathsf p}`$.

### 4.1 Real points

**Lemma 4.1.** There is an absolute $`M\ge2`$ such that the following holds on $`[-1,s_1]`$. If $`|H^0(\cdot,x)|`$, $`x`$ real, first reaches $`M`$ at time $`\sigma(x)`$, then $`|H^0(\cdot,x)|`$ increases on $`[\sigma(x),s_1]`$, and $`S=H^0(\cdot,x)^{-2}`$ satisfies there

```math
-33\le S'\le-31,\qquad S'\le-32+CS .\tag{4.3}
```

Let $`s_M`$ be the first time with $`\mathcal H\ge M`$ (if it exists before $`s_1`$). For $`s_M\le s''\le s\le s_1`$

```math
\mathcal H(s'')^{-2}\ge\mathcal H(s)^{-2}+31(s-s'').\tag{4.4}
```

For $`-B\le s\le s_1`$

```math
\int_{-B}^s\Lambda^\beta ds'\le C_\beta(B+\Lambda(s)^{\beta-2})\ (\beta\gt 2),\qquad\int_{-1}^s\Lambda^2ds'\le\tfrac2{31}\log m+C,\qquad\int_{-1}^s\Lambda\,ds'\le C.\tag{4.5}
```

*Proof.* Changing the sign of both components if necessary, let $`H=H^0(\sigma,x)=M`$. We have $`|W(s,x)|\le C_0+\int_{-1}^s|H|`$ with an absolute $`C_0`$. As long as $`H`$ has not decreased after $`\sigma`$, $`|H|\le H(s)`$ on $`[-1,s]`$ (before $`\sigma`$ it is at most $`M`$), so $`|W(s)|\le C_0+H(s)`$. In (3.6) then $`|16WH^{-3}|\le16(C_0+H)H^{-3}\le CS`$, which is at most $`\frac12`$ when $`M`$ is large, and $`-\frac12\le-32/M^2\le32sS\le0`$. This gives (4.3), so $`H`$ increases strictly, and the argument continues up to $`s_1`$. For (4.4) let $`x'`$ be a point where $`|H^0(s'',\cdot)|`$ is maximal. Its value is at least $`M`$, because the point that hit $`M`$ first keeps a larger value. By (4.3) $`\mathcal H(s)^{-2}\le H^0(s,x')^{-2}\le\mathcal H(s'')^{-2}-31(s-s'')`$. On $`[-B,s_M]`$ we have $`\Lambda\le C`$. After $`s_M`$ the running maximum equals $`\mathcal H`$ up to the additive constant $`1`$ and $`\Lambda\le\frac32\mathcal H`$. By (4.4) $`\mathcal H(s')\le(\mathcal H(s)^{-2}+31(s-s'))^{-1/2}`$, and integration gives the first and the third bound of (4.5) and $`\int\mathcal H^2\le\frac1{31}\log(1+31\mathcal H(s)^2)`$. Since $`\Lambda^2\le\mathcal H^2+2\mathcal H+1`$ and $`\int\mathcal H\le C`$, the second bound follows. $`\square`$

### 4.2 Complex points

**Lemma 4.2.** For $`-B\le s\le s_1`$, $`x`$ real and $`|\eta|\le2\rho(s)`$ the function $`H^0`$ exists at $`(s,x+i\eta)`$ and

```math
|H^0(s,x+i\eta)|^2\le|H^0(s,x)|^2+\frac{C\Lambda(s)^2}B,\qquad|H^0(s,x+i\eta)|\le C\Lambda(s)\theta(s),\qquad|W^0(s,x+i\eta)|\le CB\theta(s).
```

*Proof.* Note $`2\rho\le2/B\le\eta_0`$, and $`\rho`$ is nonincreasing, so $`(s',x+i\eta)`$ is in the region for all $`s'\le s`$. For $`s\le-1`$ the claims follow from the bounds on $`[-B,-1]`$ and the mean value theorem. Let $`s\ge-1`$. Then $`\theta\ge e^{-8}`$.

*Before $`\sigma(x)`$.* As long as $`|H^0(\cdot,x+i\eta)|\le2M`$, the differences of $`(H^0,W^0)`$ between $`x+i\eta`$ and $`x`$ satisfy a linear equation with bounded coefficients and have initial size $`C/B`$ at $`-1`$. So they are at most $`C/B`$, and the bound $`2M`$ is not reached. The first two $`y`$-derivatives satisfy linear equations with bounded coefficients and bounded forcing, and are therefore bounded by an absolute $`C`$ at all points $`x+i\eta`$ considered.

*After $`\sigma(x)`$.* Write $`S=H^0(s,x)^{-2}`$ and $`\hat S=H^0(s,x+i\eta)^{-2}`$, and denote by a hat the other quantities at $`x+i\eta`$. Let $`\bar s`$ be the largest time such that on $`[\sigma(x),\bar s]`$ the inequality $`\frac12S\le|\hat S|\le2S`$ holds for all $`|\eta|\le2\rho`$. On this interval $`|\hat H|\le2|H|`$ and, by (4.3), $`\int|\hat H|\le C`$, so $`|\hat W|\le C`$. Differentiation of (3.6) gives, with $`H_y=-\frac12H^3S_y`$,

```math
\hat S_y'=(32s-24\hat W\hat H^{-1})\hat S_y-16\hat W_y\hat H^{-3},\qquad\hat W_y'=-\tfrac12\hat H^3\hat S_y,\tag{4.6}
```

```math
\hat S_{yy}'=(32s-24\hat W\hat H^{-1})\hat S_{yy}-12\hat W\hat H\hat S_y^2-48\hat W_y\hat H^{-1}\hat S_y-16\hat W_{yy}\hat H^{-3},\tag{4.7}
```

```math
\hat W_{yy}'=\tfrac34\hat H^5\hat S_y^2-\tfrac12\hat H^3\hat S_{yy}.
```

Since $`S`$ decreases, $`|\hat H(s)|^{-3}|\hat H(s')|^3\le C`$ for $`s'\le s`$. So $`|\hat W_y\hat H^{-3}|\le C(1+\int_{\sigma}^s|\hat S_y|)`$, and Gronwall's inequality in (4.6) gives $`|\hat S_y|\le C`$. It follows that $`|\hat W_y|\le C+C\int S^{-3/2}\le CS^{-1/2}`$ by (4.3). In (4.7) the second term is at most $`CS^{-1/2}`$, which is integrable by (4.3). The third is at most $`CS^{-1/2}S^{1/2}=C`$. For the last, $`|\hat W_{yy}\hat H^{-3}|\le CS(s)^{3/2}(1+\int_\sigma^sS^{-5/2}ds'+\int_\sigma^sS^{-3/2}|\hat S_{yy}|ds')\le C(1+\int_\sigma^s|\hat S_{yy}|)`$. Gronwall's inequality gives

```math
|\hat S_y|+|\hat S_{yy}|\le C\quad\text{on }[\sigma(x),\bar s].\tag{4.8}
```

*The derivative at real points is small where $`S`$ is small.* We claim $`|S_y(s,x)|\le CS(s,x)^{1/2}`$. If $`S(s,x)\ge\frac14M^{-2}`$, this follows from (4.8). Otherwise, by (4.8) at real points and continuity, $`S(s,x')\lt M^{-2}`$ on an interval $`|x'-x|\le c_2`$ with an absolute $`c_2`$, all these points have passed their time $`\sigma(x')`$, and $`|S_{yy}|\le C`$ there. As $`S\gt 0`$, for $`|w|\le c_2`$ we have $`0\lt S(x)+wS_y(x)+\frac C2w^2`$. With $`w=-\mathrm{sgn}(S_y)\min(c_2,S^{1/2})`$ we get $`|S_y|\le C S^{1/2}`$.

*Closing.* By Taylor's formula in $`\eta`$ and (4.8), $`|\hat S-S|\le|\eta||S_y(s,x)|+C\eta^2\le C|\eta|S^{1/2}+C\eta^2`$. Since $`S(s,x)\ge(\Lambda-1)^{-2}\ge\Lambda^{-2}`$ we have $`|\eta|\le2\rho\le2S^{1/2}/B`$, so

```math
|\hat S-S|\le CS/B .\tag{4.9}
```

This is stronger than the condition that defines $`\bar s`$. Hence $`\bar s=s_1`$ and the solution at $`x+i\eta`$ exists as long as the one at $`x`$. From (4.9) $`|\hat H|^2\le|H|^2(1+C/B)\le|H|^2+C\Lambda^2/B`$. The bound for $`W^0`$ follows by integration. $`\square`$

(In the last lemma the constants are absolute.)

### 4.3 Growth of perturbations

**Lemma 4.3.** Let $`s\le s_1`$, $`y=x+i\eta`$ with $`|\eta|\le2\rho(s)`$. Let $`\eta_1,\omega_1`$ solve on $`[-B,s]`$

```math
\eta_1'=\alpha_1\eta_1+\alpha_2\omega_1+f,\qquad\omega_1'=\eta_1,\qquad\eta_1(-B)=\omega_1(-B)=0,
```

where $`\mathrm{Re}\,\alpha_1(s')\le-16s'+48|H^0(s',x)|^2+\kappa_1(s')`$ with $`\kappa_1\ge0`$, $`\int\kappa_1\le C`$, $`|\alpha_2|\le9`$ and $`|f|\le\Lambda^3\theta f_1`$. Then

```math
|\eta_1(s)|\le B^C\Lambda(s)^3\theta(s)\int_{-B}^sf_1,\qquad|\omega_1(s)|\le B^C\Lambda(s)\theta(s)\int_{-B}^sf_1 .
```

*Proof.* First we show for $`s'\le s`$

```math
\exp\int_{s'}^s(-16v+48|H^0(v,x)|^2)dv\le C\frac{\theta(s)}{\theta(s')}\Big(\frac{\Lambda(s)}{\Lambda(s')}\Big)^3.\tag{4.10}
```

The first summand gives $`\theta(s)/\theta(s')`$ exactly. The integral of $`|H^0|^2`$ over $`[-B,-1]`$ and over the part of $`[-1,\sigma(x)]`$ is bounded. Let $`s''=\max(s',\sigma(x))\le s`$. By (4.3) $`32-CS\le-S'`$, and for $`M`$ large $`\frac{48}{S}\le\frac32\cdot\frac{-S'}S(1+CS)`$, so $`\int_{s''}^s48S^{-1}dv\le\frac32\log\frac{S(s'')}{S(s)}+C`$. By (4.3) and (4.4)

```math
\frac{S(s'')}{S(s)}\le1+\frac{33(s-s'')}{S(s)}\le1+\frac{33(s-s'')}{\mathcal H(s)^{-2}}\le\frac{33}{31}\cdot\frac{\mathcal H(s)^2}{\mathcal H(s'')^2}\le C\frac{\Lambda(s)^2}{\Lambda(s'')^2}\le C\frac{\Lambda(s)^2}{\Lambda(s')^2}.
```

This proves (4.10). Let $`n(s)=\sup_{s'\le s}|\eta_1|/(\Lambda^3\theta)`$. As $`\Lambda`$ is nondecreasing and $`\int_{-B}^{s'}\theta(v)dv\le C\theta(s')/(1+|s'|)`$, we have $`|\omega_1(s')|\le C\Lambda(s')^3\theta(s')n(s')/(1+|s'|)`$. Duhamel's formula and (4.10) give

```math
n(s)\le C\int_{-B}^s\Big(\frac{n(s')}{1+|s'|}+f_1(s')\Big)ds',
```

and Gronwall's inequality gives $`n(s)\le B^C\int f_1`$. Finally $`|\omega_1(s)|\le n(s)\theta(s)\int_{-B}^s\Lambda^3\le n(s)\theta(s)C(B+\Lambda(s))`$ by (4.5). $`\square`$

## 5. The approximate solution up to amplitude $`B^{-\mathsf p}`$

### 5.1 Function classes

For $`n=0,1,\dots,k+1`$ let $`\Sigma_n(s)=\{|\mathrm{Im}\,y|\lt (2-\frac n{k+1})\rho(s)\}`$. These strips shrink as $`s`$ or $`n`$ grows. For a positive function $`w(s)`$ write $`f\in O_n(w)`$ if $`f`$ is holomorphic in $`y`$ on $`\Sigma_n(s)`$, smooth in $`s\in[-B,s_1]`$, and for every $`i\ge0`$ there is a constant such that

```math
|\partial_s^if(s,y)|\le B^C\Lambda(s)^{2i}w(s)\qquad(y\in\Sigma_n(s)).
```

Only finitely many $`i`$ are used for fixed $`k`$. The rules are as follows.

1. $`O_n(w)O_n(w')\subset O_n(ww')`$ by Leibniz' rule. If $`f_1,\dots,f_l\in O_n(w)`$ with $`B^Cw\le c`$ small and $`\Phi`$ is holomorphic near $`0\in\mathbb C^l`$, then $`\Phi(f_1,\dots,f_l)\in O_n(1)`$. Indeed, by the chain rule $`\partial_s^i\Phi(f)`$ is a finite sum of terms $`(\partial^\beta\Phi)(f)\prod_\nu\partial_s^{i_\nu}f_{l_\nu}`$ with $`\sum_\nu i_\nu=i`$. The first factor is bounded. Each other factor is at most $`B^C\Lambda^{2i_\nu}w\le\Lambda^{2i_\nu}B^C`$, and the exponents add up to $`2i`$. The functions $`u`$ and $`s`$ may occur as additional arguments, since $`|s|\le B`$ and each $`\partial_s`$ of them is bounded.
2. $`\delta^2\partial_sO_n(w)\subset O_n(\varepsilon w)`$, because $`\varepsilon=\delta^2\Lambda^2`$.
3. $`\mathcal D^iO_n(w)\subset O_{n+1}((\delta^2\varepsilon)^iw)`$ for $`1\le i\le k+1`$. Indeed $`|\mathcal Df|\le\frac{\Delta^2}4\sup|f_{yy}|`$, where the supremum is over a segment parallel to the real axis. By Cauchy's estimate $`|f_{yy}|\le2r^{-2}\sup|f|`$ on a strip narrower by $`r=\rho/((k+1)i)`$. One application costs at most $`C\delta^4B^2\Lambda^2=CB^2\delta^2\varepsilon`$. After $`i`$ applications the strip has been narrowed by $`\rho/(k+1)`$. The operator $`\mathcal D`$ commutes with $`\partial_s`$.
4. If $`w=\Lambda^\beta\theta^\gamma`$ with $`\beta\ge0,\gamma\in\{1,2\}`$, then $`\int_{-B}^sw\le B^C\Lambda^{\max(\beta-2,0)}\theta^\gamma`$ by (4.5), because $`\theta`$ increases.
5. *Differences.* Let $`\Phi`$ be holomorphic near $`0`$, and let $`f=(f_1,\dots,f_l)`$ and $`f'=(f_1',\dots,f_l')`$ have entries as in rule 1. Then

```math
\Phi(f)-\Phi(f')=\sum_\nu(f_\nu-f_\nu')\,\Phi_\nu,\qquad\Phi_\nu=\int_0^1(\partial_\nu\Phi)(f'+\vartheta(f-f'))\,d\vartheta .
```

By rule 1, $`\Phi_\nu\in O_n(1)`$. If $`\Phi`$ is even under a sign change of the first group of variables and these variables are in $`O_n(w_1)`$, then $`\partial_\nu\Phi`$ is odd for $`\nu`$ in this group. It is then a sum of products of one variable of the group with a holomorphic function, so $`\Phi_\nu\in O_n(w_1)`$. For $`\nu`$ outside the group $`\Phi_\nu\in O_n(1)`$. If $`\Phi`$ is odd, the two cases are exchanged. In this way every bound below for a difference holds together with all its $`s`$-derivatives.
6. *Differential equations.* Let $`f_s=\Phi_1`$, where $`\Phi_1`$ is built from $`f`$ and from functions whose $`s`$-derivatives of all orders are already known to satisfy the class bounds. Suppose that $`|f|\le B^Cw`$ is known, and that the class bounds for $`f`$ up to order $`i`$ imply the class bounds with $`\Lambda^2w`$ for $`\Phi_1`$ up to order $`i`$. Then $`\partial_s^{i+1}f=\partial_s^i\Phi_1`$ is at most $`B^C\Lambda^{2i+2}w`$, and $`f\in O_n(w)`$ follows by induction on $`i`$.

### 5.2 The iteration

Let $`\mathcal G=\sum_{i=0}^k\mathcal D^i`$. Level $`0`$ is $`(H^0,W^0)`$ from Section 4 with $`Z^0=Q^0=0`$. For $`n\ge1`$ put $`X^n=\delta H^n`$, $`Y^n=\delta^3W^n`$, let $`F_o^n,F_e^n`$ be the expressions (1.3) formed with the functions of level $`n`$, and define

```math
Z^n=-\mathcal DF_e^{n-1},\qquad Q^n_t=EZ^n,\quad Q^n(-B)=0,\tag{5.1}
```

```math
F_o^n+X^n+(\mathcal G-1)X^{n-1}=0,\qquad Y^n_t=EX^n,\qquad(H^n,W^n)(-B)=(H^0,W^0)(-B).\tag{5.2}
```

Given level $`n-1`$, (5.1) is explicit and (5.2) is an ordinary differential equation for $`(X^n,Y^n)`$ at each $`y`$. Solved for the derivative it reads $`W^n_s=H^n`$ and

```math
H^n_s=g_0(s,H^n,W^n)+\Psi(s,H^n,W^n)+\mathcal T_n,\tag{5.3}
```

```math
\mathcal T_n=\delta^{-3}\Big\{\Big[\frac{p_o+X^n}{R_e}\Big]_{(X^n,0,Y^n,0)}-\Big[\frac{p_o+X^n}{R_e}\Big]_{(X^n,Z^n,Y^n,Q^n)}-\frac{R_oZ^n_t+(\mathcal G-1)X^{n-1}}{R_e}\Big\}.
```

**Proposition 5.1.** If $`\mathsf p`$ is large enough (depending on $`k`$ and $`\kappa`$), then for $`0\le n\le k`$ the functions of level $`n`$ exist on $`\Sigma_n(s)`$, $`-B\le s\le s_1`$, and

(a) $`H^n\in O_n(\Lambda\theta)`$, $`W^n\in O_n(\theta)`$, and $`|H^n-H^0|\le B^{-2}\Lambda\theta`$,

(b) $`Z^n\in O_n(\delta^2\varepsilon^2\theta^2)`$, $`Q^n\in O_n(\delta^6\varepsilon\theta^2)`$, $`F_e^n\in O_n(\varepsilon\theta^2)`$,

(c) for $`n\ge1`$: $`H^n-H^{n-1}\in O_n(q^n\Lambda^3\theta)`$, $`W^n-W^{n-1}\in O_n(q^n\Lambda\theta)`$, $`Z^n-Z^{n-1}\in O_n(q^{n-1}\varepsilon^3\theta^2)`$, $`Q^n-Q^{n-1}\in O_n(q^{n-1}\delta^4\varepsilon^2\theta^2)`$.

*Proof.* We use induction on $`n`$. In terms of $`X=\delta H`$ the claims say $`X^n\in O_n(\varepsilon^{1/2}\theta)`$, $`Y^n\in O_n(\delta^3\theta)`$ and $`X^n_t\in O_n(\varepsilon^{3/2}\theta)`$. On the whole range $`\varepsilon\le B^{-2\mathsf p}`$, so rule 1 applies to all these quantities when $`\mathsf p`$ is large.

*Level 0.* The bounds without derivatives are in Lemma 4.2. The $`s`$-derivatives follow from rule 6 and (4.2), because $`g_0(s,H^0,W^0)`$ is at most $`B^C\Lambda^3\theta=\Lambda^2\cdot B^C\Lambda\theta`$ and has the corresponding derivatives. By (1.3), $`F_e^0`$ is even in $`(X,Y,X_t)`$ and vanishes at zero, so it is a sum of terms with at least two factors from $`(X,Y,X_t)`$. This gives $`F_e^0\in O_0(\varepsilon\theta^2)`$.

*(b) and (c) for $`Z^n,Q^n`$, $`n\ge1`$.* By rule 3 and (b) at level $`n-1`$, $`Z^n\in O_n(\delta^2\varepsilon\cdot\varepsilon\theta^2)`$. As $`Q^n_s=\delta^2Z^n`$, rule 4 gives $`|Q^n|\le B^C\delta^4\int\varepsilon^2\theta^2=B^C\delta^8\int\Lambda^4\theta^2\le B^C\delta^8\Lambda^2\theta^2=B^C\delta^6\varepsilon\theta^2`$, and the derivatives follow from the equation. For $`n=1`$ the differences are $`Z^1`$ and $`Q^1`$, and $`\delta^2\le\varepsilon`$ gives (c). For $`n\ge2`$ consider $`F_e^{n-1}-F_e^{n-2}`$. By parity and rule 5 (with the group $`(X,Y,X_t)`$) it is bounded by

```math
C(|X|+|Y|+|X_t|)(|\delta X|+|\delta Y|+|\delta X_t|)+C(|\delta Z|+|\delta Q|+|\delta Z_t|),
```

where here $`\delta X`$ and so on denote the differences between the levels $`n-1`$ and $`n-2`$, and the first bracket contains both levels. The derivatives in $`s`$ have the corresponding bounds by rules 1 and 5. The first product is in $`O_{n-1}(\varepsilon^{1/2}\theta\cdot\delta q^{n-1}\Lambda^3\theta)=O_{n-1}(q^{n-2}\varepsilon^2\theta^2)`$, because $`\varepsilon^{1/2}\delta\Lambda^3=\delta^2\Lambda^4=\varepsilon^2/q`$. The second sum is in $`O_{n-1}(q^{n-2}\varepsilon^3\theta^2+q^{n-2}\delta^4\varepsilon^2\theta^2)`$. So

```math
F_e^{n-1}-F_e^{n-2}\in O_{n-1}(q^{n-2}\varepsilon^2\theta^2).\tag{5.4}
```

Rule 3 gives the claim for $`Z^n-Z^{n-1}`$. Integration of $`\delta^2(Z^n-Z^{n-1})`$ gives $`q^{n-1}\delta^2\delta^6\Lambda^4\theta^2=q^{n-1}\delta^4\varepsilon^2\theta^2`$ for $`Q`$.

*Size of the terms in (5.3).* Assume for the moment (a) at level $`n`$. By (1.6) and the remark after it

```math
|\Psi|\le B^C\varepsilon\Lambda^3\theta,\qquad|\partial_H\Psi|\le B^C\varepsilon\Lambda^2,\qquad|\partial_W\Psi|\le B^C\varepsilon.\tag{5.5}
```

The function $`(p_o+X)/R_e`$ is odd in $`(X,Y)`$, so its change due to $`(Z,Q)`$ is at most $`C(|X|+|Y|)(|Z|+|Q|)`$. Also $`|R_o|\le C(|X|+|Y|)`$. With $`(\mathcal G-1)X^{n-1}\in O_n(\delta^2\varepsilon\,\varepsilon^{1/2}\theta)`$ we get

```math
|\mathcal T_n|\le B^C\delta^{-3}\big(\varepsilon^{1/2}\delta^2\varepsilon^2+\delta^2\varepsilon^{3/2}\big)\theta\le B^C\delta^{-1}\varepsilon^{3/2}\theta=B^Cq\Lambda^3\theta,\qquad|\partial_H\mathcal T_n|+|\partial_W\mathcal T_n|\le B^C\varepsilon .\tag{5.6}
```

In the last bound the derivatives are taken with level $`n-1`$ and $`Z^n,Q^n`$ fixed. A derivative in $`H`$ gives a factor $`\delta\cdot\delta^{-3}`$ and leaves $`|Z|+|Q|+|Z_t|+|(\mathcal G-1)X^{n-1}|\le B^C\delta^2\varepsilon`$. A derivative in $`W`$ gives $`\delta^3\delta^{-3}`$ and leaves the same quantity.

*(c) for $`H^n,W^n`$.* Let $`\eta_1=H^n-H^{n-1}`$ and $`\omega_1=W^n-W^{n-1}`$. Then Lemma 4.3 applies with

```math
\alpha_1=-16s+16\big((H^n)^2+H^nH^{n-1}+(H^{n-1})^2\big)+O(B^C\varepsilon\Lambda^2),\qquad\alpha_2=8+O(B^C\varepsilon).
```

By (a) and Lemma 4.2, at $`y=x+i\eta`$, $`|H^n|^2`$, $`|H^{n-1}|^2`$ and their product are at most $`|H^0(s,x)|^2+C\Lambda^2/B`$. So $`\kappa_1=C\Lambda^2/B+B^C\varepsilon\Lambda^2`$. By (4.5), $`\int\Lambda^2/B\le C`$ and $`\int\varepsilon\Lambda^2=\delta^2\int\Lambda^4\le C(\delta^2B+\varepsilon)`$, so $`\int\kappa_1\le C`$ if $`\mathsf p`$ is large. The forcing is as follows.

- For $`n=1`$, level $`0`$ solves the equation with $`\Psi`$ and $`\mathcal T`$ removed. The forcing is $`\Psi+\mathcal T_1`$ evaluated at level $`1`$, which is at most $`B^C(\varepsilon\Lambda^3+q\Lambda^3)\theta`$. So $`f_1=B^Cq\Lambda^2`$. (In this case the terms $`\varepsilon`$ in $`\alpha_1,\alpha_2`$ are absent.)
- For $`n\ge2`$ the differences of $`\Psi`$ and of $`\mathcal T`$ in $`(H,W)`$ are in $`\alpha_1,\alpha_2`$. The remaining forcing comes from the changes of $`Z,Q,Z_t`$ and of $`X^{n-1}`$ in $`\mathcal T`$. It is at most

```math
B^C\delta^{-3}\big\{\varepsilon^{1/2}\theta\cdot q^{n-1}\varepsilon^3\theta^2+\varepsilon^{1/2}\theta\,q^{n-1}\delta^4\varepsilon^2\theta^2+\delta^2\varepsilon\cdot\delta q^{n-1}\Lambda^3\theta\big\}.
```

The first term is $`q^{n-1}\varepsilon^2\Lambda^3\theta^3=q^n\Lambda^3\theta^3\,\varepsilon\Lambda^2`$, the second is smaller because $`\delta^4\le\varepsilon`$, and the third is $`q^n\Lambda^2\Lambda^3\theta`$. So $`f_1=B^Cq^n\Lambda^2`$.

In both cases $`\int f_1\le B^Cq^n`$ by (4.5), and Lemma 4.3 gives $`|\eta_1|\le B^Cq^n\Lambda^3\theta`$ and $`|\omega_1|\le B^Cq^n\Lambda\theta`$. The $`s`$-derivatives follow from rule 6 applied to the pair $`(\eta_1,\omega_1)`$. All derivatives of the functions of level $`n-1`$ and of $`Z^n,Z^n_t,Q^n`$ are known at this stage. Each $`s`$-derivative costs $`B^C\Lambda^2`$, since the coefficients are in $`O_n(\Lambda^2)`$ and $`O_n(1)`$ and the forcing is in $`O_n(q^n\Lambda^5\theta)`$. This is (c).

*(a) and existence.* Fix $`y`$ and a time $`s`$ with $`y\in\Sigma_n(s)`$, and let $`[-B,s^*]`$ be the largest subinterval of $`[-B,s]`$ on which $`|H^n-H^0|\le B^{-2}\Lambda\theta`$ holds at $`y`$. Equation (5.2) at $`y`$ involves level $`n`$ only at $`y`$, so the arguments above are valid on this interval. There (c) for levels $`1,\dots,n`$ gives $`|H^n-H^0|\le B^Cq\Lambda^3\theta=B^C\varepsilon\Lambda\theta\le B^{C-2\mathsf p}\Lambda\theta\lt \frac12B^{-2}\Lambda\theta`$ for $`\mathsf p`$ large. By continuity $`s^*=s`$, and the solution exists up to $`s`$. The bound for $`W^n`$ follows from that for $`W^0`$ and (c). Solutions depend holomorphically on $`y`$, since $`\Sigma_n(s)\subset\Sigma_n(s')`$ for $`s'\le s`$. The claim on $`F_e^n`$ in (b) follows as at level $`0`$, the terms linear in $`Z,Q,Z_t`$ being in $`O_n(\delta^2\varepsilon^2\theta^2+\delta^6\varepsilon\theta^2)`$. $`\square`$

The exponents $`C`$ in this proof do not depend on $`\mathsf p`$, except through harmless inequalities $`B^{C-2\mathsf p}\le1`$. So the choice of $`\mathsf p`$ is not circular.

### 5.3 The path and its residual

Let $`\Phi=(-1)^jG_o+G_e`$ with $`G_o=-\mathcal GX^k`$, $`G_e=F_e^{k-1}`$, sampled at $`y_j`$, and put

```math
a_0=-D\Phi,\qquad\dot b_0=Ea_0,\qquad b_0(t_0)=((-1)^j\delta^3W(-B,y_j)).\tag{5.7}
```

By (1.2), (5.1) and $`(1-\mathcal D)\mathcal G=1-\mathcal D^{k+1}`$,

```math
a_0=(-1)^j\big(X^k-\mathcal D^{k+1}X^k\big)+Z^k .\tag{5.8}
```

Both $`a_0`$ and $`b_0`$ have mean zero. For $`b_0(t_0)`$ this holds because the angles $`\pi+\vartheta_n`$ in the band are not multiples of $`2\pi`$. The residual of a path is defined by

```math
r=P[R(a_0,b_0)\dot a_0+p(a_0,b_0)]+\mathcal Aa_0.\tag{5.9}
```

**Lemma 5.2.** On $`[-B,s_1]`$, $`|r|_\infty\le B^Cq^{k-1}\theta`$. At $`s=-B`$, $`|a_0-((-1)^j\delta H(-B,y_j))|_\infty\le B^Cq^{k+1}\theta(-B)`$.

*Proof.* Since $`\mathcal Aa_0=-P\Phi`$, $`r=P(R(a_0,b_0)\dot a_0+p(a_0,b_0)-u-\Phi)`$. First replace $`(a_0,b_0)`$ by the arrays formed with $`(X^k,Z^k,Y^k,Q^k)`$. By (5.8) and rule 3 the change of $`a_0`$ and of $`\dot a_0`$ is in $`O((\delta^2\varepsilon)^{k+1}\theta)`$, and the change of $`b_0`$, which is $`E\int(-1)^j\mathcal D^{k+1}X^k\,dt`$, is smaller. After the replacement the bracket is $`(-1)^j(F_o^k-G_o)+F_e^k-G_e`$. By (5.2), $`F_o^k-G_o=(\mathcal G-1)(X^k-X^{k-1})`$, which is in $`O(\delta^2\varepsilon\,\delta q^k\Lambda^3\theta)=O(q^k\varepsilon^{5/2}\theta)`$. By (5.4) at the next level, $`F_e^k-F_e^{k-1}\in O(q^{k-1}\varepsilon^2\theta^2)`$. At $`s=-B`$ the difference in the second claim is $`-(-1)^j\mathcal D^{k+1}X^k+Z^k`$, where $`|Z^k|\le B^C\theta(-B)^2`$ is negligible compared with $`\theta(-B)`$. $`\square`$

## 6. From amplitude $`B^{-\mathsf p}`$ to $`\kappa'`$

Assume $`s_1\le-B^{-2}`$. (Section 8 verifies this in the case where the present section is used.) Then $`\varepsilon(s_1)=B^{-2\mathsf p}`$, $`\Lambda(s_1)=mB^{-\mathsf p}`$ and $`\rho(s_1)=\delta B^{\mathsf p-1}\ge\delta`$. Let $`t_1`$ be the time of $`s_1`$, and let $`X_*,Y_*,Q_*`$ be the values of $`X^k,Y^k,Q^k`$ at $`t_1`$. They are holomorphic on $`|\mathrm{Im}\,y|\le\delta`$, with $`|X_*|\le B^{C-\mathsf p}`$, $`|Y_*|\le B^C\delta^3`$, $`|Q_*|\le B^C\delta^6`$. Time is now measured by $`t`$. We restart the iteration, because the explosion time of level $`0`$ is wrong by $`B^C\delta^2`$ in $`s`$, which is no longer small compared with the remaining time.

**Level 0.** Let $`(\bar X^0,\bar Y^0)`$ solve (1.5) and $`\bar Y^0_t=E\bar X^0`$ with data $`(X_*,Y_*)`$ at $`t_1`$, and let $`t_2`$ be the first time with $`\max_{y\in\mathbb R}|\bar X^0|=\kappa'`$. Put $`\bar Z^0=\bar Q^0=0`$.

**Lemma 6.1.** (i) $`t_2-t_1\le CB^{2\mathsf p}`$. (ii) For $`x`$ real, $`\int_{t_1}^{t_2}|\bar X^0(t,x)|^2dt\le C\log B`$, and $`\int_{t_1}^{t_2}\max_x|\bar X^0|^2dt\le C\log B`$, $`\int_{t_1}^{t_2}\max_x|\bar X^0|^3dt\le C_E`$. (iii) There is $`r_1`$ depending on $`\mathsf p,k,\kappa`$ such that for $`|\mathrm{Im}\,y|\le2\delta B^{-r_1}`$ and $`t_1\le t\le t_2`$ the solution exists, $`|\bar X^0(t,y)-\bar X^0(t,\mathrm{Re}\,y)|\le B^{-\mathsf p}`$, and $`|\bar X^0_y|\le B^C\delta^{-1}`$.

*Proof.* The second phase will be shown to last at most $`CB^{2\mathsf p}`$ in $`t`$, that is $`CB^{2\mathsf p}\delta^2\lt B^{-2}`$ in $`s`$. So it lies in $`s\lt 0`$, where $`2u-1\ge0`$. Let $`x`$ be real and $`|\bar X^0|\le\kappa'`$. For $`t-t_1\le B^{2\mathsf p+1}`$ we have $`|\bar Y^0|\le B^C\delta^3`$. The function $`\mathcal R`$ lies between two positive absolute constants, $`2u-1\ge0`$, and $`2|X|^3-|X|^5\ge|X|^3`$. So if $`|\bar X^0|\ge B^{-2\mathsf p}`$, then $`|\bar X^0|_t\ge c|\bar X^0|^3`$ with an absolute $`c\gt 0`$, and $`|\bar X^0|`$ increases from then on. At $`t_1`$ the maximum of $`|X_*|`$ is at least $`\delta((\Lambda(s_1)-1)-B^{-2}\Lambda(s_1))\ge\frac12B^{-\mathsf p}`$ by Proposition 5.1(a), since at $`s_1`$ the running maximum is attained. So $`\kappa'`$ is reached after a time at most $`CB^{2\mathsf p}`$. This is (i). For a fixed $`x`$, the times with $`|\bar X^0|\lt B^{-2\mathsf p}`$ contribute at most $`B^{-4\mathsf p}CB^{2\mathsf p}\le1`$ to the first integral. After them $`|X|^2\le c^{-1}|X|_t/|X|`$ gives at most $`C\log B`$. The maximum $`\mathcal M(t)`$ of $`|\bar X^0|`$ is locally Lipschitz with $`\mathcal M_t\ge c\mathcal M^3`$ almost everywhere, so $`\int\mathcal M^2\le c^{-1}\log(2\kappa'B^{\mathsf p})`$ and $`\int\mathcal M^3\le c^{-1}\kappa'`$.

(iii) For complex $`X`$ within an absolute distance of $`[-\kappa',\kappa']`$ and small $`Y`$, (1.5) gives $`|\partial_X\mathfrak g|\le C(\delta^2|s|+|Y|+|X|^2)`$ and $`|\partial_Y\mathfrak g|\le C`$. As long as $`|\bar X^0(t,y)-\bar X^0(t,x)|\le B^{-\mathsf p}`$ with $`x=\mathrm{Re}\,y`$, the integral of $`|\partial_X\mathfrak g|`$ along $`y`$ is at most $`C\log B+C`$ by (i) and (ii). By Cauchy's estimate $`|\partial_yX_*|+|\partial_yY_*|\le C\delta^{-1}`$ on $`|\mathrm{Im}\,y|\le\delta/2`$. Gronwall's inequality for $`(\bar X_y^0,\bar Y_y^0)`$ gives $`|\bar X^0_y|\le B^{C_3}\delta^{-1}`$. If $`r_1\ge C_3+\mathsf p+1`$, then $`|\bar X^0(t,y)-\bar X^0(t,x)|\le2B^{C_3-r_1}\lt B^{-\mathsf p}`$. So the assumption is never violated. $`\square`$

**Higher levels.** Let $`\bar\Sigma_n=\{|\mathrm{Im}\,y|\lt \delta B^{-r_1}(2-\frac n{k+1})\}`$, and write $`f\in\bar O_n(w)`$ if every $`t`$-derivative of $`f`$ is bounded by $`B^Cw`$ on $`\bar\Sigma_n\times[t_1,t_2]`$, where now the exponents may depend on $`\mathsf p`$ and $`r_1`$. By Cauchy's estimate as in rule 3, $`\mathcal D^i\bar O_n(w)\subset\bar O_{n+1}(q^iw)`$ for $`1\le i\le k+1`$, because $`\Delta^2(\delta B^{-r_1})^{-2}=q\,B^{2r_1}`$. For $`1\le n\le k`$ define $`\bar Z^n,\bar X^n,\bar Y^n`$ by (5.1) and (5.2) with barred quantities, with initial values $`\bar X^n(t_1)=X_*`$, $`\bar Y^n(t_1)=Y_*`$, $`\bar Q^n(t_1)=Q_*`$.

**Lemma 6.2.** For $`1\le n\le k`$ these functions exist on $`[t_1,t_2]\times\bar\Sigma_n`$, and the differences of $`\bar X,\bar Y,\bar Z,\bar Q`$ between the levels $`n`$ and $`n-1`$ are in $`\bar O_n(q^n)`$.

*Proof.* Level $`0`$ is in $`\bar O_0(1)`$. Suppose the claim holds up to level $`n-1`$. Then $`\bar Z^1=-\mathcal D\bar F_e^0\in\bar O_1(q)`$, and for $`n\ge2`$ $`\bar Z^n-\bar Z^{n-1}=-\mathcal D(\bar F_e^{n-1}-\bar F_e^{n-2})\in\bar O_n(q\cdot q^{n-1})`$. The same holds for $`\bar Q`$ after integration, since $`E(t_2-t_1)\le1`$ and $`|Q_*|\le B^C\delta^6\le q`$. The difference of $`\bar X^n`$ and $`\bar X^{n-1}`$ solves a linear equation with initial value zero. Its coefficient is bounded by $`C(\delta^2|s|+|Y|+|\bar X^0|^2+B^{-2\mathsf p})+B^Cq`$ as long as $`|\bar X^n-\bar X^0|\le\delta`$, and the integral of this bound is at most $`C\log B+C`$. The forcing is in $`\bar O_n(q^n)`$ and comes from $`\bar Z`$, $`\bar Z_t`$, $`\bar Q`$ and $`(\mathcal G-1)\bar X^{n-1}`$. For $`n=1`$ the forcing is the whole effect of $`\bar Z^1,\bar Q^1`$ and $`(\mathcal G-1)\bar X^0`$, because level $`0`$ solves $`\bar F_o^0+\bar X^0=0`$. Gronwall's inequality over a time $`CB^{2\mathsf p}`$ gives a bound $`B^Cq^n`$, which also shows that the condition $`|\bar X^n-\bar X^0|\le\delta`$ is never violated. The time derivatives follow from the equations. $`\square`$

**The path on $`[t_1,t_2]`$.** Define $`a_0`$ and $`\dot b_0=Ea_0`$ by (5.7) with $`\bar X^k`$ and $`\bar F_e^{k-1}`$, where $`b_0`$ is continuous at $`t_1`$. As in Lemma 5.2 the residual satisfies $`|r|_\infty\le B^Cq^{k-1}`$. In fact the bracket $`(\mathcal G-1)(\bar X^k-\bar X^{k-1})`$ is in $`\bar O(q^{k+1})`$, $`\bar F_e^k-\bar F_e^{k-1}`$ is in $`\bar O(q^k)`$, $`\mathcal D^{k+1}\bar X^k`$ is in $`\bar O(q^{k+1})`$, and $`b_0`$ differs from the barred array by its difference at $`t_1`$ plus $`E\int\mathcal D^{k+1}\bar X^k`$, which is $`O(B^Cq^{k+1})`$ by Section 5.3.

**Lemma 6.3.** At $`t_1`$ the jump of $`a_0`$ is at most $`B^Cq^{k-1}`$ in maximum norm.

*Proof.* At $`s_1`$ we have $`\Lambda\delta\le1`$, so $`\partial_t=\delta^2\partial_s`$ costs at most $`B^C`$, and Proposition 5.1(c) gives $`X^n-X^{n-1}=O(q^n\delta\Lambda^3)=O(B^Cq^{n-1})`$ with all $`t`$-derivatives, at $`t_1`$ on $`\Sigma_n(s_1)\supset\bar\Sigma_n`$. The same bound holds for $`Y,Z`$ and $`Q`$. We claim that for $`1\le\ell\le k`$ and all levels $`n,n'\in[\ell,k]`$, all $`t`$-derivatives of $`\bar X^n-X^{n'}`$, $`\bar Y^n-Y^{n'}`$, $`\bar Z^n-Z^{n'}`$, $`\bar Q^n-Q^{n'}`$ at $`t_1`$ are $`O(B^Cq^{\ell-1})`$ on $`\bar\Sigma_\ell`$. For $`\ell=1`$ this says that the quantities are at most $`B^C`$. Let $`\ell\ge2`$, suppose the claim for $`\ell-1`$ and all orders of derivatives, and let $`n,n'\in[\ell,k]`$. Then $`n-1,n'-1\in[\ell-1,k]`$.

*The functions $`Z`$.* $`\bar F_e^{n-1}`$ and $`F_e^{n'-1}`$ are the same holomorphic function of $`u`$ and of $`(X,Y,Z,Q,X_t,Z_t)`$ at the respective levels. By the difference formula of rule 5, a $`t`$-derivative of order $`i`$ of their difference is a sum of products of bounded factors (at most $`B^C`$) with one $`t`$-derivative of order at most $`i+1`$ of a difference of $`X,Y,Z`$ or $`Q`$ between the levels $`n-1`$ and $`n'-1`$. So it is $`O(B^Cq^{\ell-2})`$ on $`\bar\Sigma_{\ell-1}`$. Applying $`-\mathcal D`$, which commutes with $`\partial_t`$, gives $`\partial_t^i(\bar Z^n-Z^{n'})=O(B^Cq^{\ell-1})`$ on $`\bar\Sigma_\ell`$ for every $`i`$.

*Values of $`X,Y,Q`$.* The values of $`\bar X^n,\bar Y^n,\bar Q^n`$ at $`t_1`$ are those of level $`k`$ of Section 5. They differ from $`X^{n'},Y^{n'},Q^{n'}`$ by $`\sum_{i=n'+1}^kO(B^Cq^{i-1})=O(B^Cq^{n'})`$, which is $`O(B^Cq^{\ell-1})`$.

*Derivatives of $`X,Y,Q`$.* We use induction on the order $`i`$. The case $`i=0`$ was just treated. Suppose that all derivatives of the differences of $`X,Y,Q`$ up to order $`i`$ are $`O(B^Cq^{\ell-1})`$. For $`Q`$ and $`Y`$ the order $`i+1`$ follows from $`Q_t=EZ`$ and $`Y_t=EX`$. Equation (5.2) solved for $`X_t`$ has in both families the form $`X_t=\mathfrak X(u,X,Y,Z,Q,Z_t,g)`$ with the same function $`\mathfrak X`$, holomorphic on the range in question, and with $`g=(\mathcal G-1)\bar X^{n-1}`$ or $`g=(\mathcal G-1)X^{n'-1}`$. All $`t`$-derivatives of the difference of the two functions $`g`$ are $`O(B^Cq\cdot q^{\ell-2})`$ on $`\bar\Sigma_\ell`$ by the claim for $`\ell-1`$. All derivatives of the differences of $`Z`$ and $`Z_t`$ have been estimated. So $`\partial_t^i`$ of the difference of the right sides is $`O(B^Cq^{\ell-1})`$, which is the order $`i+1`$ for $`X`$. This proves the claim for $`\ell`$. By (5.8) the jump of $`a_0`$ is that of $`Z^k`$ up to $`O(B^Cq^{k+1})`$. Take $`\ell=k`$. $`\square`$

## 7. The energy inequality

Let $`(a_0,b_0)`$ be a path with mean zero, $`\dot b_0=Ea_0`$ and residual $`r`$ as in (5.9). Let $`(a,b)`$ be the solution of (1.1), and $`e=a-a_0`$, $`d=b-b_0`$. Let $`\mathsf S`$ be the shift by one site, $`\|\cdot\|_2`$ the unnormalized 2-norm and $`|\cdot|_\infty`$ the maximum norm. Define $`Y_e\ge0`$ by

```math
Y_e^2=\sum_j2u^{-3}\int_0^{e_j}xR(a_{0,j}+x,b_j)dx .\tag{7.1}
```

**Lemma 7.1.** Suppose $`|a_0|_\infty,|a|_\infty\le\kappa''`$, $`|b|_\infty,|b_0|_\infty\le\frac14`$ and $`|\dot a_0|_\infty\le C_1`$ with an absolute $`C_1`$. Then $`Y_e`$ and $`\|e\|_2`$ are equivalent up to absolute factors, and

```math
\dot Y_e\le(\lambda+C_EM)Y_e+C_E(\|d\|_2+\|r\|_2),\tag{7.2}
```

```math
M=E+|\dot a_0|_\infty+|b|_\infty+\lambda(|a_0|_\infty+|e|_\infty)+|a_0|_\infty^2+|e|_\infty^2+|(1+\mathsf S)a_0|_\infty .
```

*Proof.* On the stated range $`R`$ and its derivatives are bounded and $`R\ge c`$. This gives the equivalence. Differentiating (7.1), and using $`\dot b=Ea`$, $`\dot u=-E`$,

```math
\tfrac12\tfrac d{dt}Y_e^2=u^{-3}\langle e,R(a,b)\dot e\rangle+O(|\dot a_0|_\infty+E)\|e\|_2^2 .
```

Subtract (5.9) from (1.1) and pair with $`e`$, which has mean zero:

```math
\langle e,R(a,b)\dot e\rangle=-\langle e,(R(a,b)-R(a_0,b_0))\dot a_0\rangle-\langle e,p(a,b)-p(a_0,b_0)\rangle-\langle e,\mathcal Ae\rangle-\langle e,r\rangle .
```

The first term is at most $`C|\dot a_0|_\infty(\|e\|_2^2+\|e\|_2\|d\|_2)`$. For the second, $`|p(a_0,b)-p(a_0,b_0)|\le C|d|`$ and

```math
p(a,b)-p(a_0,b)=(u-b)\big[-2e+3(2a_0e+e^2)+O((a_0^2+e^2)|e|)\big].
```

So

```math
-\langle e,p(a,b)-p(a_0,b_0)\rangle\le2u\|e\|_2^2-6u\sum a_{0,j}e_j^2-3u\sum e_j^3+C(|b|_\infty+|a_0|_\infty^2+|e|_\infty^2)\|e\|_2^2+C\|d\|_2\|e\|_2 .
```

Averaging with the shifted sums,

```math
2\sum e_j^3=\sum(e_j+e_{j+1})(e_j^2-e_je_{j+1}+e_{j+1}^2)\le3|e|_\infty\|e\|_2\|(1+\mathsf S)e\|_2,
```

```math
2\sum a_{0,j}e_j^2=\sum(a_{0,j}+a_{0,j+1})e_{j+1}^2+\sum a_{0,j}(e_j-e_{j+1})(e_j+e_{j+1}),
```

and the last sum is at most $`2|a_0|_\infty\|e\|_2\|(1+\mathsf S)e\|_2`$. On nonconstant modes of angle $`\varphi`$ the symbol of $`\mathcal A-1`$ is $`\cot^2(\varphi/2)\ge\cos^2(\varphi/2)`$, and $`\cos^2(\varphi/2)`$ is the symbol of $`\frac14(1+\mathsf S)^*(1+\mathsf S)`$. Hence $`\langle e,\mathcal Ae\rangle\ge\|e\|_2^2+\frac14\|(1+\mathsf S)e\|_2^2`$. By Young's inequality the terms with $`\|(1+\mathsf S)e\|_2`$ are absorbed at the cost $`C(|a_0|_\infty^2+|e|_\infty^2)\|e\|_2^2`$. What remains is $`(2u-1)\|e\|_2^2`$. After division by $`u^3`$ it is $`\lambda\|e\|_2^2\le\lambda Y_e^2(1+C(|a_0|_\infty+|e|_\infty+|b|_\infty))`$, because $`R(a_0+x,b)=u^3(1+O(|a_0|+|e|+|b|))`$, and $`\lambda|b|_\infty\le C|b|_\infty`$. Division by $`Y_e`$ gives (7.2), as an upper derivative where $`Y_e=0`$. $`\square`$

**Integrated form.** Let $`t_a\lt t_b`$ and $`\zeta(t)=\sup_{t_a\le v\le t}Y_e(v)/L(v)`$. As $`\dot d=Ee`$ and $`L`$ increases, $`\|d(t)\|_2/L(t)\le\|d(t_a)\|_2/L(t_a)+C_EE\mathfrak w(t)\zeta(t)`$. By (7.2) $`(Y_e/L)^{\cdot}\le C_EMY_e/L+C_E(\|d\|_2+\|r\|_2)/L`$, and Gronwall's inequality gives

```math
\zeta(t_b)\le C_E\Big[\frac{Y_e(t_a)+(t_b-t_a)\|d(t_a)\|_2}{L(t_a)}+\int_{t_a}^{t_b}\frac{\|r\|_2}L\,dt\Big]\exp\Big(C_E\int_{t_a}^{t_b}(M+E\mathfrak w)dt\Big).\tag{7.3}
```

## 8. Tracking the array and conclusion for given data

Let $`\tau=B^{-3/2}`$. In this section the data are fixed and satisfy the conclusions of Lemma 2.3 and (4.1).

**Proposition 8.1.** (i) If $`\sup_{\mathbb R}|A|\le A_*-2\tau`$, then the solution exists on $`[0,T]`$ and $`\max_{j,t}|a_j(t)|\le\delta B`$ for $`m`$ large. (ii) If $`\sup_{\mathbb R}|A|\ge A_*+2\tau`$, then there are a time $`t_2\lt T`$ and a site $`j`$ such that the solution exists on $`[0,t_2]`$ and $`a_j(t_2)\le-\kappa`$.

*Proof. The loss in (7.3).* Let $`(a_0,b_0)`$ be the path of Section 5 on $`[t_0,t(s_1)]`$, continued by the path of Section 6 on $`[t_1,t_2]`$ in case (ii). (In case (ii) we show $`s_1\lt 0`$ below.) Consider the largest interval starting at $`t_0`$ on which $`\|e\|_2\le\delta^3L(t)`$. On it $`|a|_\infty\le|a_0|_\infty+\delta^3\le\kappa''`$. Also $`|b_0|_\infty\le B^C\delta^3`$, and $`\|d(t)\|_2\le\|d(t_0)\|_2+C_EE\mathfrak w\,\delta^3\le\delta^4`$. So $`u-b_j\ge\frac14`$, the solution continues, and Lemma 7.1 applies. We claim

```math
C_E\int(M+E\mathfrak w)\,dt\le C_E'\log m+C\log B,\tag{8.1}
```

where $`C_E'`$ is absolute, that is, independent of $`k`$. The terms are as follows. Recall $`dt=m^2ds`$.

- $`\int E\mathfrak w\,dt\le C\log B`$ by (2.2), and $`\int E\,dt\le\frac12`$.
- $`\int|a_0|_\infty^2dt`$. In the first phase, by (5.8) and Proposition 5.1(a), it is at most $`C_E+2\int_{-1}^{s_1}\Lambda^2ds\le\log m+C_E`$ by (4.5). In the second phase it is at most $`C\log B`$ by Lemma 6.1(ii).
- $`\int|\dot a_0|_\infty dt`$. In the first phase, for $`s\ge-1`$, (5.3), (5.5) and (5.6) give $`|H^k_s|\le C_E\Lambda^3`$, and by (4.5) $`\delta\int\Lambda^3ds\le C_E\delta(B+\Lambda)\le C_E`$. For $`s\le-1`$ the contribution is $`B^C\delta`$. The parts $`Z^k`$ and $`\mathcal D^{k+1}X^k`$ contribute at most $`B^C\int\Lambda^2(\delta^2\varepsilon^2+\delta^2\varepsilon^{3/2})ds=o(1)`$. In the second phase $`|\bar X^0_t|\le C_E|\bar X^0|^3+B^C\delta^2`$, and Lemma 6.1 gives $`C_E+o(1)`$. The higher levels add $`B^Cq`$. The same formulas show $`|\dot a_0|_\infty\le C_1`$.
- $`\int|(1+\mathsf S)a_0|_\infty dt`$. For smooth $`f`$, $`|(1+\mathsf S)[(-1)^jf(y_j)]|\le\Delta\sup|f_y|`$. In the first phase $`|X^k_y|\le CB\Lambda\cdot B^C\delta\Lambda`$ by Cauchy's estimate, so this part is at most $`B^Cm^2\delta^2\int\delta\Lambda^2ds=o(1)`$. The part of $`Z^k`$ is at most $`B^Cm^2\delta^2\int\varepsilon^2ds=o(1)`$. In the second phase $`\Delta\sup|\bar X_y^k|\le B^C\delta`$ and $`|\bar Z^k|\le B^Cq`$, over a time $`B^C`$.
- $`\int|b|_\infty dt\le m^2B(B^C\delta^3+\delta^4)=o(1)`$, and $`\int|e|_\infty^2dt=o(1)`$.
- $`\int\lambda(|a_0|_\infty+|e|_\infty)dt\le C_E\int|s|(|a_0|_\infty+|e|_\infty)ds\le C_E`$, because $`\lambda\le C_E\delta^2|s|`$ on the window, $`|a_0|_\infty\le B^C\delta`$ for $`s\le-1`$ and $`|a_0|_\infty\le1`$ always.

This proves (8.1). So the exponential in (7.3) is at most $`m^{C_E'}B^C`$.

*The error.* At $`t_0`$, by Lemma 2.3, Lemma 5.2 and (5.7), $`\|e\|_2\le B^C\sqrt N\,q^{k+1}\theta(-B)+\text{negligible}\cdot\theta(-B)`$ and $`\|d\|_2`$ is negligible compared with $`\theta(-B)`$. By (2.1) $`\theta`$ and $`L`$ are comparable. At $`t_1`$ the error jumps by at most $`B^C\sqrt N\,q^{k-1}`$ in 2-norm by Lemma 6.3, and (7.3) is applied on the two intervals separately. The residuals are at most $`B^C\sqrt N\,q^{k-1}L`$ in 2-norm on a time interval of length at most $`m^2B`$. Hence

```math
\|e(t)\|_2\le m^{2C_E'}B^C\sqrt N\,m^2q^{k-1}L(t)\le B^Cm^{2C_E'+4-2(k-1)}L(t).
```

Now fix $`k`$ with $`2(k-1)\ge2C_E'+8`$. This is allowed because $`C_E'`$ does not depend on $`k`$. Then $`\mathsf p`$ and $`r_1`$ are fixed according to Sections 5 and 6. We get $`\|e\|_2\le B^C\delta^4L\lt \delta^3L`$, so the condition $`\|e\|_2\le\delta^3L`$ holds on the whole interval where the path is defined.

*Case (i).* By (2.6), at $`s=-B`$ and real $`x`$, $`|H^0|\le\phi(-B)(A_*-2\tau+CB^{-2})`$ and the same for $`W^0`$ with $`\psi`$. By (3.4) this is below the shot with amplitude $`A_*-\tau`$, whose relative error at $`-B`$ is $`O(e^{-cB^2})`$. Comparison, valid since (4.2) is cooperative and odd, and Lemma 3.1 give $`|H^0|\le C\tau^{-1/2}=CB^{3/4}`$ on $`[-B,0]`$. So $`s_1=0`$, and by Proposition 5.1(a) and (5.8) $`|a_0|_\infty\le C\delta B^{3/4}`$ on $`[t_0,T]`$. Adding $`e`$ gives the claim there. On $`[0,t_0]`$ use Lemma 2.3.

*Case (ii).* Let $`|A(x_0)|\ge A_*+2\tau`$ with $`x_0`$ real. After a common change of sign $`A(x_0)\gt 0`$. By (2.6) and (3.4) the data at $`x_0`$ dominate the shot with amplitude $`A_*+\tau`$ at $`s=-B`$. By comparison $`H^0(s,x_0)\ge H_{A_*+\tau}(s)`$ as long as both exist, so $`H^0(\cdot,x_0)`$ becomes infinite before $`s_\tau\le-c\tau`$. Therefore $`s_1\le-c\tau\lt -B^{-2}`$. By Lemma 6.1 the second phase takes at most $`CB^{2\mathsf p}\delta^2=o(\tau)`$ in the variable $`s`$, so $`t_2\lt T`$. Let $`|\bar X^0(t_2,x_1)|=\kappa'`$ with $`x_1`$ real. Two neighbouring sites $`j,j+1`$ satisfy $`|y-x_1|\le\Delta`$ on the circle. Since $`N`$ is even they have opposite parity, also across the seam. For the one with $`(-1)^j\bar X^0(t_2,x_1)=-\kappa'`$, Lemmas 6.1(iii) and 6.2 and (5.8) give

```math
a_{0,j}(t_2)\le-\kappa'+\Delta B^C\delta^{-1}+B^Cq=-\kappa'+o(1),
```

and $`a_j(t_2)\le-\kappa'+o(1)\lt -\kappa`$. The solution exists on $`[0,t_2]`$ by the continuation argument above. $`\square`$

## 9. The extreme value law

**Proposition 9.1.** If $`v_m=u_m+o(1/b_m)`$, then $`\Pr\{\sup_{y\in\mathbb R}|U_m(y)|\le v_m\}\to\exp(-e^{-z})`$. In particular $`\sup_{\mathbb R}|U_m|/u_m\to1`$ in probability.

*Proof.* Let $`L_0=2m`$ be the length of the circle.

*Compact kernels.* Let $`K(x)=G^{-1}(2\pi)^{-1}\int e^{-3\omega^2/8}e^{i\omega x}d\omega=c_Ke^{-2x^2/3}\gt 0`$. The convolution $`K*K`$ has Fourier transform $`G^{-2}e^{-3\omega^2/4}`$, so

```math
K*K(x)=e^{-x^2/3},\qquad\text{because }\frac1{2\pi}\int e^{-3\omega^2/4}d\omega=\frac1{\sqrt{3\pi}}=G^2 .
```

Let $`\chi`$ be a smooth even function with $`0\le\chi\le1`$, equal to $`1`$ on $`[-\frac12,\frac12]`$ and to $`0`$ outside $`[-1,1]`$, and $`K_c(x)=K(x)\chi(x/B)`$. Let $`dw`$ be real white noise on the circle, $`\hat U=K_{\rm per}*dw`$ with the periodized kernel, and $`U^c=K_c*dw`$. The Fourier coefficients of $`\hat U`$ with $`|\omega_n|\le B`$ have exactly the joint law of the coefficients in (2.4). Indeed both are $`e^{-3\omega_n^2/8}G^{-1}(2m)^{-1/2}`$ times the coordinates of a real unit white noise, as $`\delta^2N=2m`$. (If $`\pi m^2\gt B`$, the frequencies in the band are distinct and the coordinates for $`\pm\omega_n`$ are conjugate.) So $`U_m`$ can be realized as the band part of $`\hat U`$. The processes $`U_m-\hat U`$ and $`\hat U-U^c`$ are stationary Gaussian processes, and their variances and those of their first derivatives are at most $`Ce^{-cB^2}`$. As $`\sup|f|\le\int_I(|f|+|f'|)`$ over a unit interval $`I`$, the expected supremum of $`|U_m-U^c|`$ over the circle is at most $`CL_0e^{-cB^2}\to0`$ faster than any power. So $`U_m`$ may be replaced by $`U^c`$ at the cost of a change $`o(1/b_m)`$ of the level. The covariance $`r_c=K_c*K_c\ge0`$ differs from $`e^{-x^2/3}`$ by at most $`Ce^{-cB^2}`$, with all derivatives of order at most $`6`$. Dividing by the standard deviation $`1+O(e^{-cB^2})`$ changes the level negligibly. We keep the notation $`U^c`$, $`r_c`$ after this normalization.

*Two crossing formulas.* They are classical (Rice, Cramér and Leadbetter, see the survey of Kratz). We include a proof of the form that is used, so that no outside statement is needed.

**Lemma 9.2.** Let $`f`$ be a stationary centered Gaussian process on a bounded interval $`J`$ with $`C^1`$ paths, unit variance and a $`C^2`$ covariance function $`\varrho(h)`$ with $`|\varrho(h)|\lt 1`$ for $`0\lt h\le|J|`$, and let $`\lambda_2=-\varrho''(0)\gt 0`$. Suppose that $`(f(x),f(y),\dot f(x),\dot f(y))`$ is nondegenerate for $`x\ne y`$. Let $`N^+(v)`$ be the number of $`x`$ in the interior of $`J`$ with $`f(x)=v`$, $`\dot f(x)\gt 0`$, and $`N^-(v)`$ the same number for $`-f`$. For almost every $`v`$

(i) $`\mathbb EN^\pm(v)=|J|\frac{\sqrt{\lambda_2}}{2\pi}e^{-v^2/2}`$,

(ii) $`\mathbb EN^+(v)(N^+(v)-1)\le\iint_{J\times J}\mathbb E[\dot f(x)^+\dot f(y)^+\mid f(x)=f(y)=v]\,\pi_{x,y}(v,v)\,dx\,dy`$, where $`\pi_{x,y}`$ is the density of $`(f(x),f(y))`$. The same holds for $`\mathbb EN^+(v)N^-(v)`$ with $`\dot f(y)^+`$ replaced by $`(-\dot f(y))^+`$ and the condition $`f(x)=v,f(y)=-v`$.

*Proof.* By Sard's theorem almost every $`v`$ is, for a given path, a regular value of $`f`$ and of $`-f`$ and is not attained by $`\pm f`$ at the end points of $`J`$. By Fubini's theorem almost every $`v`$ has this property with probability one. Fix such levels. Then the number of crossings is finite. (i) For a $`C^1`$ path and bounded measurable $`g\ge0`$ the change of variables formula gives $`\int_Jg(f)\dot f^+dx=\int g(v)N^+(v)dv`$. Take expectations. For fixed $`x`$, $`f(x)`$ and $`\dot f(x)`$ are independent and $`\mathbb E\dot f(x)^+=\sqrt{\lambda_2/(2\pi)}`$. So $`\int g(v)\mathbb EN^+(v)dv=|J|\sqrt{\lambda_2/(2\pi)}\int g(v)\frac{e^{-v^2/2}}{\sqrt{2\pi}}dv`$ for every $`g`$, which is (i). (ii) Near each upcrossing $`x_i`$ of $`v`$ the path is a diffeomorphism, so $`\frac1{2\epsilon}\int1_{|f-v|\lt \epsilon}\dot f^+dx=1`$ for small $`\epsilon`$ when the integral is taken over a small neighbourhood of $`x_i`$. Hence for every $`\eta\gt 0`$ the number of ordered pairs of upcrossings with distance larger than $`\eta`$ is at most

```math
\liminf_{\epsilon\to0}\frac1{4\epsilon^2}\iint_{|x-y|\gt \eta}1_{|f(x)-v|\lt \epsilon}1_{|f(y)-v|\lt \epsilon}\dot f(x)^+\dot f(y)^+dx\,dy .
```

By Fatou's lemma its expectation is at most the lower limit of the expectations. For $`|x-y|\gt \eta`$ the Gaussian densities are uniformly nondegenerate and continuous in the levels, so this limit is the integral in (ii) restricted to $`|x-y|\gt \eta`$. Let $`\eta\to0`$ and use monotone convergence. The case $`N^+N^-`$ is the same. $`\square`$

The process $`U^c`$ satisfies the hypotheses on blocks of length $`B^3`$ for $`m`$ large, by (9.1) and the bounds for $`h\ge1`$ below. On such a block the law of $`U^c`$ is that of $`K_c*dw`$ on the line. For the four variables one uses in addition that a nontrivial finite combination of $`U^c(x),U^c(y),\dot U^c(x),\dot U^c(y)`$ has variance $`\int|\cdot|^2|\hat K_c|^2\gt 0`$, since the exponential sum in it is not identically zero and $`\hat K_c`$ is analytic and not identically zero. For each $`m`$ we replace $`v_m`$ by a level $`v`$ with $`|v-v_m|\le e^{-m}`$ outside the exceptional null set. Such levels exist on both sides of $`v_m`$, and the probability in question is monotone in the level. So it suffices to treat such $`v`$.

*Crossings in a block.* Let $`J`$ be an interval of length $`\ell=B^3`$ and $`v`$ a level as just described. Let $`N^+`$ and $`N^-`$ be the numbers of upcrossings of $`v`$ in $`J`$ by $`U^c`$ and by $`-U^c`$, and $`\mathcal N=N^++N^-`$. By Lemma 9.2(i)

```math
\mathbb E\mathcal N=2\ell\,\frac{\sqrt{\lambda_2}}{2\pi}e^{-v^2/2}=\ell\,\frac{\sqrt{2/3}}\pi e^{-v^2/2}(1+o(1)),\qquad\lambda_2=-r_c''(0)=\tfrac23+O(e^{-cB^2}).
```

We claim $`\mathbb E\mathcal N(\mathcal N-1)=o(\mathbb E\mathcal N)`$.

For $`h\gt 0`$ put $`\varrho=r_c(h)`$ and $`\varrho'=r_c'(h)`$. Conditionally on $`U^c(x)=U^c(x+h)=v`$ the derivatives at $`x`$ and $`x+h`$ are Gaussian with means $`\mu,-\mu`$ and common variance $`\sigma^2`$, where

```math
\mu=-\frac{\varrho'v}{1+\varrho},\qquad\sigma^2=\lambda_2-\frac{\varrho'^2}{1-\varrho^2}.
```

By Lemma 9.2(ii) and stationarity $`\mathbb EN^+(N^+-1)\le2\int_0^\ell(\ell-h)\,\mathbb E[\dot U(x)^+\dot U(x+h)^+\mid\cdot\,]\,\pi_h(v,v)\,dh`$, with $`\pi_h(v,v)=\frac{e^{-v^2/(1+\varrho)}}{2\pi\sqrt{1-\varrho^2}}`$. For the limiting covariance $`e^{-h^2/3}`$, with $`w=2h^2/3`$, we have $`\mu=\frac{2h}3\frac{\varrho v}{1+\varrho}`$ and $`\sigma^2=\frac23(1-\frac w{e^w-1})`$. Hence on $`0\lt h\le1`$

```math
c\,hv\le\mu\le C\,hv,\qquad c\,h\le\sigma\le C\,h,\qquad1-\varrho^2\ge c\,h^2,\tag{9.1}
```

and these bounds persist for $`r_c`$, because $`\varrho'/h`$, $`\sigma^2/h^2=[\lambda_2(1-\varrho^2)-\varrho'^2]/[h^2(1-\varrho^2)]`$ and $`(1-\varrho^2)/h^2`$ depend continuously on $`r_c`$ in $`C^6`$, uniformly for $`h\in(0,1]`$ by Taylor's formula for even functions. Let $`\gamma`$ be standard normal. For $`v\ge1`$, by the Cauchy–Schwarz inequality and $`\mathbb E((\gamma-t)^+)^2\le e^{-t^2/2}`$ for $`t\ge0`$,

```math
\mathbb E[\dot U(x)^+\dot U(x+h)^+\mid\cdot\,]\le(\mu^2+\sigma^2)^{1/2}\sigma e^{-\mu^2/(4\sigma^2)}\le C\,h^2v\,e^{-cv^2}.
```

As $`\pi_h(v,v)\le\frac Che^{-v^2/2}`$, the part $`h\le1`$ contributes at most $`C\ell v\,e^{-cv^2}e^{-v^2/2}`$. For $`h\ge1`$, $`\varrho\le e^{-1/3}+o(1)\lt 1`$, so $`\pi_h(v,v)\le Ce^{-(1/2+c)v^2}`$, the conditional moment is at most $`Cv^2`$, and the contribution is at most $`C\ell^2v^2e^{-(1/2+c)v^2}`$. Since $`v^2=2B+O(1)`$ and $`\ell=B^3`$, both are $`o(\ell e^{-v^2/2})`$. The same holds for $`N^-`$.

For $`N^+N^-`$ the density is $`\pi_h(v,-v)=\frac{e^{-v^2/(1-\varrho)}}{2\pi\sqrt{1-\varrho^2}}`$ and the conditional means of the derivatives are $`\pm\varrho'v/(1-\varrho)=O(v/h)`$ for $`h\le1`$. As $`\varrho\ge0`$ we have $`\frac1{1-\varrho}\ge\frac34+\frac1{4(1-\varrho)}`$ with $`1-\varrho\le Ch^2`$. So the integrand is at most $`Cv^2h^{-3}e^{-3v^2/4}e^{-cv^2/h^2}\le Cv^2e^{-3v^2/4}`$ for $`h\le1`$, and at most $`Cv^2e^{-v^2}`$ for $`h\ge1`$. Hence $`\mathbb EN^+N^-\le C\ell^2v^2e^{-3v^2/4}=o(\ell e^{-v^2/2})`$. This proves the claim.

*Probability for a block.* If $`\sup_J|U^c|\gt v`$, then $`|U^c|\ge v`$ at the left end or $`\mathcal N\ge1`$. If $`\mathcal N\ge1`$, then $`\sup_J|U^c|\gt v`$, because the derivative at an upcrossing is positive. With $`1_{\mathcal N\ge1}\ge\mathcal N-\frac12\mathcal N(\mathcal N-1)`$,

```math
p_J:=\Pr\{\sup_J|U^c|\gt v\}=\mathbb E\mathcal N(1+o(1))+O(e^{-v^2/2})=\ell\frac{\sqrt{2/3}}\pi e^{-v^2/2}(1+o(1)).
```

*All blocks.* Divide the circle into $`n_0`$ intervals of length $`\ell`$ separated by gaps of length $`2B`$ and one remaining piece of length at most $`\ell+2B`$. So $`n_0\ell=L_0(1+o(1))`$. The values of $`U^c`$ in different intervals depend on the noise on disjoint sets, hence are independent. The probability of an exceedance in the gaps or in the remaining piece is at most $`C(n_0(1+B)+1+\ell)e^{-v^2/2}=o(1)`$ by the same upper bound. Since $`v^2=b_m^2+2z+o(1)`$ and $`e^{-b_m^2/2}=\pi/(2m\sqrt{2/3})`$,

```math
n_0p_J\to\lim2m\frac{\sqrt{2/3}}\pi e^{-v^2/2}=e^{-z},\qquad(1-p_J)^{n_0}\to\exp(-e^{-z}).
```

The last statement follows because $`z`$ is arbitrary and $`b_m\to\infty`$. $`\square`$

(In Section 4 only the last statement of the proposition was used, and its proof does not use Section 4.)

## 10. End of the proof of the Theorem

Let $`\mathcal E_m`$ be the event that the conclusions of Lemma 2.3 and (4.1) hold and that the conditioning event $`\max_j|h_j(0)-1|\le1/8`$ occurs. Its probability tends to one. The last part follows from $`\max|\xi_j-\bar\xi|\le2m`$ with probability tending to one and the factor $`e^{-m^4/2}`$. So conditioning changes no limit. Since $`A=A_*U_m/u_m`$,

```math
\{\sup|A|\le A_*\pm2\tau\}=\{\sup|U_m|\le u_m(1\pm2\tau/A_*)\},\qquad u_m\tau\le CB^{1/2}B^{-3/2}=o(1/b_m).
```

By Proposition 9.1 both events have probability tending to $`\exp(-e^{-z})`$. By Proposition 8.1(i), on $`\mathcal E_m\cap\{\sup|A|\le A_*-2\tau\}`$ the solution exists up to $`T`$ and every width stays above $`1-\delta B`$, so it stays above $`1-\kappa`$. Thus the upper limit of the probability in the Theorem is at most $`1-\exp(-e^{-z})`$. By Proposition 8.1(ii), on $`\mathcal E_m\cap\{\sup|A|\ge A_*+2\tau\}`$ some width reaches $`1-\kappa`$ before $`T`$ while the solution exists. Thus the lower limit is at least $`1-\exp(-e^{-z})`$. The last statement of the Theorem holds because an array that reaches $`1-(\log m)/m`$ but not $`1-\kappa`$ must lie outside $`\mathcal E_m`$ or satisfy $`|\sup|A|-A_*|\le2\tau`$. $`\square`$

**Remarks.** (a) By symmetry between the two parities the neighbour of the narrowing gap widens. The proof of Proposition 8.1(ii) with the other neighbour shows that the same limit holds for the event that some $`h_j\ge1+\kappa`$, for every fixed $`\kappa\in(0,1)`$.

(b) The constants in the energy inequality depend on $`\kappa`$ and grow when $`\kappa\to1`$. The proof says nothing about contact, that is about $`h_j\to0`$. It gives no rate of convergence. The windows $`\tau`$ in Section 8 suggest corrections of the size of a power of $`1/\log m`$ in the law. In addition the effective threshold at finite $`m`$ lies above $`A_*`$. The factor $`1+O(\delta^2B^3)`$ in Lemma 2.1(ii) is $`\exp(32\delta^2B^3)`$ to leading order and is large for small $`m`$, and the last window has its own shift. For exactly alternating data prescribed at $`s=-1.2`$ the checking program finds an excess of about $`70/m^2`$ relative to $`A_*`$.

(c) The numerical value of $`A_*`$ is not used. Only its definition enters.
