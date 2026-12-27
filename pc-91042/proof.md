# Every optimal Gaussian spring lattice has a mirror line

## 0. Statement and reductions

For an area-one planar lattice with basis $`v_1,v_2`$ and $`t\gt 0`$ let $`\lambda(u,v)=\sum_{m,n}e^{-\pi t|mv_1+nv_2|^2}[1-\cos 2\pi(mu+nv)]`$ and $`F_t=\int_{[-1/2,1/2]^2}\log\lambda`$.

**Theorem.** For every $`t\gt 0`$ the minimum of $`F_t`$ over all area-one planar Bravais lattices is attained, and every minimizer is invariant under reflection in a line through the origin. Hence
$`\min_\Lambda F_t(\Lambda)=\min_{\Lambda\in\mathcal M}F_t(\Lambda)`$, and there are no nonsymmetric ties. For $`0\lt t\le 1/4`$ every minimizer is rectangular. For $`t\ge1`$ the triangular lattice is the unique minimizer up to isometry.

The last sentence is the public result of issue #10376 (author fykuang02), an accepted partial solution of this problem that came first. The present text is the second result on the problem. Section 5 gives the argument of #10376 again with our own numerical checks. Everything for $`0\lt t\lt 1`$ is new here.
The proof is computer assisted. The program `verify.py` checks Claims 1 to 5 below. Its floating point rules are stated in Section 6.

**Shapes.** Up to isometry a lattice has a basis $`(1,0)/\sqrt y`$, $`(x,y)/\sqrt y`$ with $`0\le x\le 1/2`$, $`x^2+y^2\ge1`$ (Gauss reduction and reflection), so $`y\ge\sqrt3/2`$. Write $`F(t,x,y)`$ for the energy and $`z=x+iy`$. The formula makes sense for all $`x\in\mathbb R`$, $`y\gt 0`$. Changing the basis or reflecting gives

```math
F(-x,y)=F(x,y),\quad F(x+1,y)=F(x,y),\quad F(z/|z|^2)=F(z).\tag{0.1}
```

The shapes with $`x=0`$ (rectangular), $`x=1/2`$ (the reflection in the first axis maps $`(1/2,y)`$ to $`(1,0)-(1/2,y)`$) and $`|z|=1`$ (two shortest vectors of equal length can be swapped) all have a mirror line. We call them *mirror shapes*. A shape with $`0\lt x\lt 1/2`$, $`|z|\gt 1`$ is called *interior*. So it is enough to prove that no interior shape is a global minimizer.

**Smoothness.** On compact sets of $`(t,x,y)`$ one has $`\lambda\ge c\,(u^2+v^2)`$ on the unit cell (keep the two basis pairs), and every parameter derivative of $`\lambda`$ is $`O(u^2+v^2)`$. So all derivatives of $`\log\lambda`$ in $`(t,x,y)`$ are bounded and $`F`$ is smooth, with derivatives taken under the integral. The weights strictly decrease in $`t`$, so $`F`$ strictly decreases in $`t`$.

**Existence.** Fix $`t`$. Keep the bonds with $`n=0`$, $`1\le m\le M`$. They have weight at least $`c=e^{-\pi tM^2/y}`$, so $`\lambda\ge\sum_{m\le M}2c(1-\cos2\pi mu)`$. By concavity of the logarithm $`\log\lambda\ge\frac1M\sum_{m\le M}\log(2Mc(1-\cos 2\pi mu))`$. Since $`\int_0^1\log(2-2\cos2\pi mu)\,du=0`$, we get $`F\ge\log M-\pi tM^2/y`$. Hence $`\liminf_{y\to\infty}F\ge\log M`$ for every $`M`$, so $`F\to\infty`$ as $`y\to\infty`$, uniformly in $`x`$. The minimum over the reduced domain exists.

**Plan.** At an interior global minimizer $`\nabla F=0`$. We cover all $`(t,y)`$ by four sets.

* Region I $`=\bigcup_i\{t\le t_i,\ y\ge y_i\}`$ with $`(t_i,y_i)=(.25,.866),(.30,.95),(.35,1.11),(.40,1.32),(.45,1.65)`$. There $`F_x\gt 0`$ for $`0\lt x\lt 1/2`$ (Claim 1, Section 1). The number $`.866`$ is slightly below $`\sqrt3/2`$ (the program checks $`.866^2\lt 3/4`$). So the first set contains every reduced shape with $`t\le.25`$. The same holds for the boxes below, which start at $`y=.866`$. The extra strip only enlarges the covered set.
* A union of 118 boxes with $`.25\le t\le1`$. There no interior shape is critical (Claim 2, Sections 2 and 3), apart from shapes in a small neighbourhood of the triangle for $`t\in[.552,.5536]`$, whose energy exceeds that of the square (Claim 3, Section 4).
* Large $`y`$ for $`.45\le t\le1`$. There the energy exceeds the energy of a mirror shape (Claim 3, Section 4).
* $`t\ge1`$. The triangle is the unique minimizer (Claim 4, Section 5).

Claim 5 is the Theorem. The program checks that these sets cover $`\{0\lt t\le1,\ y\ge\sqrt3/2\}`$ by comparing box ends.

For $`t\le1/4`$ Claim 1 holds for all $`y\ge.866`$, so at fixed $`y`$ the value at $`x=0`$ is strictly smaller than at any $`0\lt x\le1/2`$. So every minimizer is rectangular in that range.

## 1. Claim 1: $`F_x\gt 0`$ on Region I

**Row form.** Put $`H^2=y/t`$, $`h=\pi H^2`$, $`\tau=ty`$, $`q=e^{-\pi\tau}`$, $`g(u)=e^{-hu^2}`$, $`G=e^{-h}`$, $`\vartheta(v)=\sum_{n\in\mathbb Z}q^{n^2}\cos2\pi nv`$. Poisson summation in $`m`$ gives
$`\sum_m e^{-\pi(m+nx)^2/H^2}e^{2\pi imu}=H\sum_k g(u+k)e^{-2\pi inx(u+k)}`$. Multiply by $`q^{n^2}e^{2\pi inv}`$ and sum over $`n`$. After the measure preserving shift $`v\mapsto v+ux`$,

```math
\lambda=H\hat\lambda,\quad \hat\lambda=D-p,\quad D=\sum_kg(k)\vartheta(kx),\quad p=\sum_kg(u+k)\vartheta(v-kx),\quad F=\log H+\iint\log(D-p).
```

Integrals are over $`|u|,|v|\le1/2`$. With $`D'=dD/dx`$ and $`N=D'-p_x`$ we have $`F_x=\iint N/\hat\lambda`$. Here $`0\lt p\le D`$. Write $`T_0=\vartheta(0)`$, so $`D\ge T_0\ge1`$, and $`\int\vartheta=1`$.

**Notation.** $`A_2=4\pi\sum_{n\ge1}n^2q^{n^2}`$, $`A_4=4\pi\sum n^4q^{n^2}`$, $`B_j=\sup|\vartheta^{(j)}|\le2(2\pi)^j\sum n^jq^{n^2}`$, $`\sigma=\sin2\pi x\gt 0`$ for $`0\lt x\lt 1/2`$. We use $`|\sin2\pi Nx|\le N\sigma`$.

**Product formula.** With $`c=\cos2\pi v`$, Jacobi's product gives $`\vartheta=C\prod_j(1+2p_jc+p_j^2)`$, $`C\gt 0`$, $`0\lt p_j\lt 1`$. So $`\vartheta`$ increases in $`c`$, that is, $`\vartheta`$ is even and decreasing on $`[0,1/2]`$. Also $`d\vartheta/dc=C\sum_j2p_j\prod_{i\ne j}(1+2p_ic+p_i^2)`$ increases in $`c`$.

**Expansion.** Let $`J=4`$ and $`T_i=\iint p^i`$ for $`i\ge1`$, so $`T_1=\int_{\mathbb R}g\,du=1/H`$. From $`\frac1{D-p}=\sum_{j=0}^J\frac{p^j}{D^{j+1}}+\frac{p^{J+1}}{D^{J+1}(D-p)}`$ and $`\iint p_xp^j=T_{j+1}'/(j+1)`$,

```math
F_x=D'\sum_{j=0}^J\frac{\iint p^j}{D^{j+1}}-\sum_{i=2}^{J+1}\frac{T_i'}{iD^i}+R,\qquad R=\iint\frac{N\,p^{J+1}}{D^{J+1}\hat\lambda}.\tag{1.1}
```

The term $`i=1`$ vanishes since $`\iint p`$ does not depend on $`x`$.

**Words.** Expanding $`p^i`$ and unfolding $`u`$ from $`[-1/2,1/2]`$ to $`\mathbb R`$ gives

```math
T_i=\sum_{w}\frac{e^{-hV}}{\sqrt i\,H}\,c_w(x),\quad c_w(x)=\int\prod_{l=1}^i\vartheta(v-k_lx)\,dv,\quad V=\sum_l(k_l-\bar k)^2,
```

with $`w=(k_1,\dots,k_i)\in\mathbb Z^i`$ modulo a common shift, because $`\sum_l(u+k_l)^2=i(u+\bar k)^2+V`$.

*Lemma 1 (adjacent words).* If all $`k_l\in\{a,a+1\}`$ then $`c_w'\le0`$ on $`(0,1/2)`$. Proof. Then $`c_w(x)=\int f_1(v)f_2(v-x)dv`$ with $`f_1,f_2`$ powers of $`\vartheta`$, even and decreasing on $`[0,1/2]`$. By the layer cake formula $`c_w`$ is an average of overlap lengths of two arcs on the circle, one centred at $`0`$ and one at $`x`$. The overlap of two arcs does not increase when the distance of the centres grows on $`[0,1/2]`$. $`\square`$

*Lemma 2 (other words).* If two $`k_l`$ differ by at least $`2`$, then $`V\ge2`$, and $`|c_w'|\le iVA_2T_0^{i-2}\sigma`$. Proof. Two numbers at distance $`d`$ contribute at least $`d^2/2`$ to $`V`$. In Fourier form $`c_w=\sum_{n_1+\dots+n_i=0}\prod q^{n_l^2}\cos(2\pi x\sum n_lk_l)`$. So $`|c_w'|\le2\pi\sigma\sum(\sum n_lk_l)^2\prod q^{n_l^2}`$. As $`\sum n_l=0`$, $`(\sum n_lk_l)^2=(\sum n_l(k_l-\bar k))^2\le V\sum n_l^2`$. By symmetry the sum is at most $`2\pi\sigma Vi\sum_{n_1}n_1^2q^{n_1^2}\,\widehat{\vartheta^{i-1}}(-n_1)`$, and $`\widehat{\vartheta^{i-1}}\le\int\vartheta^{i-1}\le T_0^{i-2}`$. Finally $`\sum_{n\in\mathbb Z}n^2q^{n^2}=A_2/(2\pi)`$. $`\square`$

*Lemma 3.* The sum over words of length $`i`$ with $`V\ge2`$ satisfies $`\sum_wVe^{-hV}\le e^{-2(h-1)}\frac2e(1+\sqrt{2\pi i})^{i-1}=:\omega_i(h)`$ for $`h\ge1`$. Proof. $`Ve^{-hV}\le e^{-2(h-1)}Ve^{-V}`$ and $`Ve^{-V}\le\frac2ee^{-V/2}`$. Normalize $`k_1=0`$. Then $`\sum k_l^2=V+i\bar k^2`$ and $`V\ge\frac i{i-1}\bar k^2`$, so $`\sum k_l^2\le iV`$. Sum $`e^{-k^2/(2i)}`$ over $`k\in\mathbb Z`$, which is at most $`1+\sqrt{2\pi i}`$, in each of $`i-1`$ variables. $`\square`$

**The leading term.** For $`i=2`$, $`c_w(x)=\vartheta_2(mx)`$ with $`m=k_1-k_2`$, $`V=m^2/2`$ and $`\vartheta_2(x)=\sum q^{2n^2}\cos2\pi nx`$. The words $`m=\pm1`$ contribute to $`-T_2'/(2D^2)`$ the amount

```math
\frac{e^{-h/2}}{\sqrt2HD^2}(-\vartheta_2'(x))\ \ge\ L\,\sigma,\qquad L=\frac{\mu e^{-h/2}}{\sqrt2HD_+^2},\quad D\le D_+=T_0\Big(1+2\sum_{k\ge1}G^{k^2}\Big).
```

Here $`-\vartheta_2'(x)/\sigma=2\pi\,d\vartheta_2/dc`$ at $`c=\cos2\pi x`$, which is smallest at $`c=-1`$ by the product formula. So $`\mu=4\pi\sum_{n\ge1}(-1)^{n-1}n^2q^{2n^2}`$. For $`\tau\ge1/2`$ the series alternates with decreasing terms and $`\mu\ge4\pi q^2(1-4q^6)`$. For $`\tau\lt 1/2`$ use $`\mu=\vartheta_2''(1/2)/(2\pi)`$ and $`\vartheta_2(x)=(2\tau)^{-1/2}\sum_ke^{-\pi(x-k)^2/(2\tau)}`$. All terms of $`\vartheta_2''(1/2)`$ are positive for $`\tau\lt \pi/4`$, and $`k=0,1`$ give $`\mu\ge(2\tau)^{-1/2}\frac{\pi}{\tau^2}\big(\frac14-\frac\tau\pi\big)e^{-\pi/(8\tau)}`$.

**Harmful terms.** Each bound below has the factor $`\sigma`$.

(a) $`|D'|\le\sum_k|k|g(k)|\vartheta'(kx)|\le2\sum_{k\ge1}k^2G^{k^2}A_2\sigma`$. Since $`p\le D`$, $`\iint p^j\le D^{j-1}/H`$ for $`j\ge1`$. The first sum in (1.1) is at most $`\frac1D(1+\frac J{HD})`$ times $`|D'|`$.

(b) Words of length 2 with $`|m|\ge2`$. $`|\vartheta_2'(mx)|\le mA_2\sigma`$, so they give at most $`\frac{A_2}{\sqrt2HD^2}\sum_{m\ge2}m^2e^{-hm^2/2}\,\sigma`$.

(c) Words of length $`3\le i\le J+1`$. By Lemma 1 adjacent words help. By Lemmas 2 and 3 the others give at most $`\frac{A_2}{\sqrt iHD^2}\omega_i(h)\sigma\le\frac{A_2}{\sqrt iHT_0}\omega_i(h)\sigma`$, using $`T_0\le D`$.

(d) *Main part of $`R`$.* Put $`\hat\lambda_0=T_0-g(u)\vartheta(v)`$, $`\theta=g(u)\vartheta(v)/T_0\le g(u)`$ and let $`N_1`$ be the part of $`N`$ with $`k=\pm1`$. Let $`W=\theta^{J+1}/\hat\lambda_0`$, which is even in $`u`$ and in $`v`$ and is an increasing function of $`\vartheta(v)`$. As $`g(u\pm1)=Gg(u)e^{\mp2hu}`$, averaging over $`u\mapsto-u`$ replaces $`N_1`$ by $`2G\vartheta'(x)+G\,g(u)\cosh(2hu)\,B(v)`$ with $`B(v)=\vartheta'(v-x)-\vartheta'(v+x)`$. Now $`\int B\,W\,dv=-2\frac{d}{dx}\int\vartheta(v-x)W\,dv\ge0`$ as in Lemma 1. Moreover $`g(u)\cosh(2hu)\ge1`$ for $`|u|\le1/2`$, $`h\ge1`$. Indeed $`w\mapsto\log\cosh(2h\sqrt w)-hw`$ is concave because $`\tanh(s)/s`$ decreases, vanishes at $`w=0`$, and at $`w=1/4`$ is at least $`h-\log2-h/4\gt 0`$. So we may replace $`g\cosh`$ by $`1`$ for a lower bound. Then

```math
2\vartheta'(x)+B(v)=-8\pi\sum_{n\ge1}nq^{n^2}(1-\cos2\pi nv)\sin2\pi nx\ge-2A_4(1-\cos2\pi v)\sigma,
```

by $`1-\cos2\pi nv\le n^2(1-\cos2\pi v)`$. Since $`T_0-\vartheta(v)\ge2q(1-\cos2\pi v)`$, $`\hat\lambda_0\ge T_0(1-g)+2qg(1-\cos2\pi v)`$. The quotient $`(1-\cos)/\hat\lambda_0`$ is largest at $`1-\cos=2`$. Hence

```math
\iint N_1W\ \ge\ -\sigma\cdot2GA_4\int_{-1/2}^{1/2}\frac{2g^{J+1}}{T_0(1-g)+4qg}\,du.
```

The integrand increases with $`g`$ because $`T_0\ge4q`$. This holds since $`T_0\ge\tau^{-1/2}`$ and $`\min_\tau\tau^{-1/2}e^{\pi\tau}=\sqrt{2\pi e}\gt 4.13`$.

(e) *Rest of $`R`$.* $`\mathcal E(x)=R-\iint N_1W`$ is odd and 1-periodic in $`x`$ (substitute $`v\mapsto-v`$). So $`\mathcal E(0)=\mathcal E(1/2)=0`$ and $`|\mathcal E(x)|\le\min(x,\frac12-x)\sup|\mathcal E'|\le\frac\sigma4\sup|\mathcal E'|`$ by concavity of the sine on $`[0,\pi]`$. With $`P_1=p/D`$ and $`\hat\lambda_x=N`$,

```math
\partial_x\frac{NP_1^{J+1}}{\hat\lambda}=\frac{N_xP_1^{J+1}}{\hat\lambda}+\frac{(J+1)NP_1^JP_{1,x}}{\hat\lambda}-\frac{N^2P_1^{J+1}}{\hat\lambda^2},\qquad \partial_x(N_1W)=N_{1,x}W .
```

Let $`s_a(u)=\sum_{j\ge1}j^a\,(g(j-|u|)+g(j))`$, and let $`z_a`$ be the same with $`j\ge2`$. For $`h\ge2`$ and $`a\le4`$ the functions $`w^ae^{-hw^2}`$ decrease on $`w\ge1`$, so $`s_a`$ bounds $`\sum_{k\neq0}|k|^b|u+k|^{a-b}g(u+k)`$ for every $`0\le b\le a`$, and also the same sums at every point of the segment from $`0`$ to $`u`$. Put $`d=\hat\lambda-\hat\lambda_0`$. The functions $`d`$, $`N`$, $`N_x`$, $`N_x-N_{1,x}`$ are even under $`(u,v)\mapsto(-u,-v)`$ and vanish at the origin. So Taylor's formula to second order applies without linear term. For $`|w|\ge1/2`$ and $`h\ge1`$ one has $`|g''(w)|\le4h^2w^2g(w)`$. Also

```math
\hat\lambda_0\ge T_0(1-g)+g(T_0-\vartheta(v))\ge\alpha u^2+\beta v^2,\quad\alpha=4(1-e^{-h/4})T_0,\quad\beta=16qg(u),
```

by concavity of $`1-e^{-hw}`$ in $`w=u^2`$ and $`1-\cos2\pi v\ge8v^2`$. With $`2|uv|\le(\alpha u^2+\beta v^2)/\sqrt{\alpha\beta}`$ this gives

```math
\frac{|d|}{\hat\lambda_0}\le r_d=\min\Big\{\tfrac12\Big(\frac{4h^2s_2T_0}{\alpha}+\frac{2hs_1B_1}{\sqrt{\alpha\beta}}+\frac{s_0B_2}{\beta}\Big),\ \frac{s_0T_0}{T_0(1-g)}\Big\},
```

and in the same way $`|N|/\hat\lambda_0\le r_N`$ from $`(s_1,s_2,s_3)`$ with $`(B_1,B_2,B_3)`$ and direct bound $`2B_1s_1`$, $`|N_x|/\hat\lambda_0\le r_{N_x}`$ from $`(s_2,s_3,s_4)`$ with $`(B_2,B_3,B_4)`$ and direct bound $`2B_2s_2`$, and $`|N_x-N_{1,x}|/\hat\lambda_0\le r_2`$ from $`(z_2,z_3,z_4)`$. The arguments are in the order used in $`r_d`$, where the largest index goes with $`4h^2`$. If $`r_d\lt 1`$ then $`\hat\lambda\ge(1-r_d)\hat\lambda_0`$. With $`P=g+s_0`$ we have $`P_1,\theta\le P`$, $`|P_1-\theta|\le s_0`$ and $`|P_{1,x}|\le s_1B_1(1+P)/T_0`$. Therefore $`\sup_x|\mathcal E'|\le\int I(u)du`$ with

```math
I=\frac{r_{N_x}}{1-r_d}\big[(J+1)P^Js_0+g^{J+1}r_d\big]+r_2g^{J+1}+\frac{r_N}{1-r_d}\Big[(J+1)P^J\frac{s_1B_1}{T_0}(1+P)+\frac{P^{J+1}r_N}{1-r_d}\Big].
```

So $`F_x\ge\sigma L(1-\rho)`$, where $`\rho(\tau,h)`$ is the sum of the five bounds, without $`\sigma`$, divided by $`L`$. It remains to show $`\rho\lt 1`$.

**Reduction to one variable.** Fix $`\tau`$. We show that $`\rho`$ does not increase in $`h`$ for $`h\ge8`$. Let $`K(\alpha,a)`$ be the class of $`f\ge0`$ with $`f\,h^{-a}e^{\alpha h}`$ nonincreasing on $`h\ge8`$. Lowering $`\alpha`$ or raising $`a`$ enlarges the class. It is closed under sums, maxima and minima. Products add the parameters. A function in $`K(\alpha,a)`$ is nonincreasing on $`h\ge8`$ if $`a\le8\alpha`$. Up to nonincreasing factors ($`D_+^2`$), $`1/L`$ is $`h^{1/2}e^{h/2}`$, so it is enough that every harmful term lies in $`K(\frac12+\alpha,a)`$ with $`a+\frac12\le8\alpha`$.

The terms (a), (b), (c), (d) are products of $`e^{-h}`$, or a faster exponential, and nonincreasing functions. For (d) note that $`2g^{J+1}/(T_0(1-g)+4qg)`$ increases with $`g`$. So $`\alpha\ge1/2`$, $`a=0`$. For (e) work at fixed $`u`$, on a cell $`u\in[l,l+\frac1{240}]`$ of $`[0,1/2]`$ with $`g`$ evaluated at $`l`$ in upper bounds, and $`s_a`$, and $`g`$ in $`\beta`$, evaluated at the right end $`r`$. Then $`s_a\in K((1-r)^2,0)`$, $`z_a\in K((2-r)^2,0)`$ up to the terms $`g(j)`$, which decay faster, $`g\in K(l^2,0)`$, $`P\in K(l^2,0)`$, and $`1/\alpha`$ is nonincreasing. The three Taylor terms lie in $`K((1-r)^2,2)`$, $`K((1-r)^2-r^2/2,1)`$, $`K(1-2r,0)`$, all inside $`K(1-2r,2)`$. The direct bounds lie in $`K((1-r)^2,0)\subset K(1-2r,2)`$. So $`r_N,r_{N_x},r_d\in K(1-2r,2)`$ and $`r_2\in K(4-4r,2)`$.

The factor $`1/(1-r_d)`$ is nonincreasing because $`r_d`$ is. If $`l\ge0.1`$, the first Taylor term is at least $`h^2s_2/2\ge s_0/(1-g(l))`$, since $`s_2\ge s_0`$ and $`\frac{h^2}2(1-e^{-h/100})\gt 1`$ for $`h\ge8`$. So $`r_d`$ is the direct bound, which is nonincreasing. If $`l\lt 0.1`$ then $`r\le0.105`$, and $`K(1-2r,2)`$ with $`2\le8(1-2r)`$ is nonincreasing.

The products in $`I`$ then have the exponents $`4l^2+(1-2r)+(1-r)^2`$ with $`a\le2`$ (first and third products), $`5l^2+2(1-2r)`$ with $`a\le4`$ (the products with $`g^{J+1}r_dr_{N_x}`$ and $`P^{J+1}r_N^2`$), and $`5l^2+4-4r`$ with $`a=2`$. The first is at least $`2-4u+5u^2`$ up to the cell width, and the second is $`2-4u+5u^2`$ up to the cell width. The minimum over $`u`$ is $`6/5`$ and the cell width costs less than $`0.03`$. So $`\alpha\ge0.67`$ and $`a+\frac12\le4.5\le8\cdot0.67`$. $`\square`$

On Region I, $`h=\pi y/t`$ satisfies $`h=\pi\tau/t^2=\pi y^2/\tau`$. So $`h\ge h_b(\tau)=\min_i\pi\max(\tau/t_i^2,\,y_i^2/\tau)`$. The program checks $`h_b\ge9.94`$. Thus $`\rho(\tau,h)\le\rho(\tau,h_b(\tau))`$.

**The check in $`\tau`$.** For $`\tau\in[.08,1.6]`$ the program covers the interval by 1498 cells $`[\tau_a,\tau_b]`$. In each it uses the upper values of all theta sums at $`\tau_a`$, the lower values of $`T_0`$ and $`q`$ at $`\tau_b`$, and the smaller bound for $`h_b`$. The largest value of $`\rho`$ is below $`0.95`$.

*Tail $`\tau\to\infty`$.* For $`\tau\ge1.6`$, $`h\ge\pi\tau/t_5^2`$ with $`t_5=.45`$. We move along $`h=\pi\tau/t_5^2`$, so $`q=e^{-t_5^2h}`$. Each sum $`\sum n^aq^{n^2}`$ divided by $`q`$ is nonincreasing in $`\tau`$, $`T_0`$ is nonincreasing with the lower bound $`1`$ in denominators, and $`\mu/q^2`$ is increasing. Every harmful term contains one factor $`q`$ from $`A_2`$, $`A_4`$ or $`B_j`$ beyond the factors that cancel the $`q`$ in $`\beta`$. Indeed $`B_2/\beta`$, $`B_1/\sqrt\beta`$ and their analogues are $`K`$-functions with the same exponents as before, and in (d) $`A_4/(T_0(1-g)+4qg)=(A_4/q)/(T_0(1-g)/q+4g)`$ with $`T_0`$ replaced by $`1`$. We drop these gains. Then $`\rho`$ is bounded by functions with exponential rate reduced by $`2t_5^2=.405`$. The rates $`\alpha\ge\frac12`$ of (a) to (d) become at least $`.095`$ with power $`h^{1/2}`$, which decreases for $`h\ge5.3`$. The rates $`.67`$ of (e) become at least $`.265`$ with powers at most $`4.5`$, which decrease for $`h\ge17`$. As $`h\ge24.8`$ here, the value at $`\tau=1.6`$ bounds the tail. It is below $`0.05`$.

*Tail $`\tau\to0`$.* For $`\tau\le.08`$, $`h_b\ge\frac{3\pi}{4\tau}`$ since $`y\ge\sqrt3/2`$. We move along $`h=\frac{3\pi}{4\tau}\ge29`$. Use $`\tau^{-1/2}\le T_0\le(1+10^{-9})\tau^{-1/2}`$ and
$`\sum_{n\ge1}n^aq^{n^2}\le\frac12\Gamma(\frac{a+1}2)(\pi\tau)^{-(a+1)/2}+(\frac a{2e\pi\tau})^{a/2}`$, which is integral plus maximum of a unimodal function. These majorants divided by $`\tau^{-(a+1)/2}`$ do not increase as $`\tau\to0`$. So $`B_a`$ and $`A_a`$ have power $`h^{(a+1)/2}`$ and $`T_0`$ has power $`h^{1/2}`$, while $`q`$ increases. The lower bound of $`L`$ is $`e^{-h/2-h/6}`$ times a factor of order $`h`$ that does not decrease (because $`\frac\pi{8\tau}=\frac h6`$ and $`\mu/(HT_0^2)\sim\tau^{-1}`$). So $`1/L\in K(-\frac23,-1)`$. Terms (a) to (d) have rate at least $`1`$ and powers at most $`1`$, $`1`$, $`1`$, $`\frac52`$, so after division the rate is at least $`\frac13`$ with powers at most $`\frac32`$. This decreases for $`h\ge4.5`$. In (e) use only the Taylor bounds for $`u\le\frac14`$ and only the direct bounds for $`u\gt \frac14`$. For $`u\le\frac14`$: $`r_d,r_N,r_{N_x}`$ lie in $`K(1-2r,a)`$ with $`a=2,\frac52,3`$. The products have rates at least $`\min(2-4u+5u^2)=1.2`$ up to the cell width, and after division at least $`.5`$ with powers at most $`4`$. For $`u\gt \frac14`$ the exponents are at least $`4u^2+2(1-u)^2\ge\frac43`$ with powers at most $`1`$. All decrease for $`h\ge8`$. The same holds for $`r_d`$. So the value at $`\tau=.08`$ bounds the tail. It is below $`0.01`$.

This proves Claim 1. $`\square`$

## 2. Claim 2: the tests on a box

Let $`\lambda=\sum_b w_b\,2(1-\cos2\pi\ell_b)`$ over the half lattice of bonds $`b=(m,n)`$ with $`n\gt 0`$ or $`n=0\lt m`$, $`\ell_b=mu+nv`$ and $`w_b=\exp(-\pi t((m+nx)^2/y+n^2y))`$. For a word $`k`$ in the letters $`x,y,t`$ write $`\lambda_k`$ for the derivative and $`a_k=\lambda_k/\lambda`$. Then

```math
(\log\lambda)_{ab}=a_{ab}-a_aa_b,\quad(\log\lambda)_{abc}=a_{abc}-a_{ab}a_c-a_{ac}a_b-a_{bc}a_a+2a_aa_ba_c.
```

$`F_k`$ is the integral of $`(\log\lambda)_k`$.

A box is $`[t_0,t_1]\times[x_0,x_1]\times[y_0,y_1]`$ with centre $`c`$. For an extended box $`Q`$ that contains it and radii $`r_i`$ that reach all of $`Q`$ from $`c`$, a function $`f`$ has no zero in $`Q`$ when

```math
|f(c)|\gt \sum_ir_i\sup_Q|\partial_if|.\tag{2.1}
```

Each leaf of the tree carries one of these tests.

* `x`, `y`: $`F_x\ne0`$ or $`F_y\ne0`$ on the box.
* `xx`: $`F_{xx}\ne0`$ on the box extended in $`x`$ to the line $`x=0`$, or to $`x=1/2`$. By (0.1) $`F_x=0`$ on both lines. So $`F_x\ne0`$ at every other point of the box.
* `s`: let $`\partial_s=x\partial_x+y\partial_y`$, the derivative in $`\log|z|`$ along rays. By (0.1) $`\partial_sF=0`$ on $`|z|=1`$. The test is $`\partial_s^2F\ne0`$, with $`\partial_s^2F=x^2F_{xx}+2xyF_{xy}+y^2F_{yy}+xF_x+yF_y`$, on a box extended to $`[x_0/\rho,x_1]\times[y_0/\rho,y_1]`$ with $`\rho\ge\max(1,|x_1+iy_1|)`$. It contains the segment from $`z/|z|`$ to $`z`$ for every $`z`$ in the box with $`|z|\gt 1`$. So $`\partial_sF\ne0`$ at such $`z`$.
* `outside`: $`x_1^2+y_1^2\lt 1`$. The box has no reduced shape.
* `triangle`: the box lies in $`t\in[.552,.5536]`$, $`x\ge.48`$, $`y\le.89`$. This set is treated in Section 4.

In each of the first four cases the box contains no interior critical shape. Other nodes are split in $`t`$, $`x`$ or $`y`$, or get new derivative bounds. The certificate `certificate.npz` stores one code per node. The checker rebuilds all boxes from the 118 root slabs, so it never trusts a stored box, and evaluates (2.1) for each leaf. It does not repeat the search for the tree. The derivative bounds on $`Q`$ are those of the last ancestor where they were computed. This is valid because the extended box of a descendant lies in that of its ancestor: the corner $`(x_0,y_0)`$ moves up, the side lengths and $`\rho`$ go down, and a descendant uses an extended test only if the ancestor's box was extended. An extended box near $`x=0`$ has $`x_1\le.1`$, and near $`x=1/2`$ it has $`x_1\ge.45`$, so the two sides are not mixed up.

The number of nodes is 1526015. All tests hold.

## 3. Quadrature with proved error

**Coordinates.** By $`(u,v)\mapsto(-u,-v)`$ and the diagonals, the cell is the union of the images of $`u=r/2`$, $`v=rs/2`$ and $`u=rs/2`$, $`v=r/2`$ with $`0\le r\le1`$, $`|s|\le1`$, each counted twice. So $`\iint f=\frac12\sum_{2}\int_{-1}^1\int_0^1f\,r\,dr\,ds`$. We split $`s`$ at $`0`$ and use $`n`$ Gauss nodes in $`r`$ and in each half of $`s`$ ($`n=20`$ for centre values, $`n=16`$ for derivative bounds). Also $`\iint\log r^2=-1`$, so $`F=-1+\iint\log(\lambda/r^2)`$.

**Gauss error.** Let $`f`$ be analytic in a neighbourhood of the closed ellipse $`E_\rho`$ around $`[0,1]`$ (foci $`0,1`$, half axes $`(\rho\pm\rho^{-1})/4`$) with $`|f|\le M`$. The Chebyshev coefficients satisfy $`|a_k|\le2M\rho^{-k}`$. The rule is exact up to degree $`2n-1`$, and integral and rule are at most $`1`$ in modulus on each Chebyshev polynomial. So the error is at most $`4M\rho^{-2n}/(1-\rho^{-1})`$.

If $`|(\log\lambda)_k|\le M_r`$ on the $`r`$-ellipse for all real $`s`$, and $`\le M_s`$ on the $`s`$-ellipse of each half for all real $`r\in(0,1]`$, then the four panels give total error at most
$`9.2\,M_r\rho_r^{-2n}/(1-\rho_r^{-1})+4\,M_s\rho_s^{-2n}/(1-\rho_s^{-1})`$. Here $`|r|\le1.15`$ on the $`r`$-ellipse, each panel has the factor $`\frac12`$, and the weights of the other variable sum to $`1`$.

**Bounds on the ellipses.** By the maximum principle it is enough to bound $`\lambda_k/\lambda`$ on the boundary, once $`\lambda/\zeta^2`$ (with $`\zeta`$ the complex $`r`$) has no zero inside. By conjugation we use the upper half of the boundary, cut into 48 arcs. The real variable is cut into 48 or 20 cells. On each piece the following hold with $`G_b=\ell_b/r`$ real in the $`r`$-direction.

* $`\operatorname{Re}2(1-\cos(a+ib))=2(1-\cos a\cosh b)`$ and $`|1-\cos(a+ib)|=\cosh b-\cos a`$. These give a lower bound of $`\operatorname{Re}\lambda`$ and upper bounds of $`|\lambda_k|`$.
* $`|2(1-\cos z)-z^2|\le2(\cosh|z|-1)-|z|^2`$. So with $`\hat Q=\sum w_b(2\pi G_b)^2`$ and $`f\ge|\zeta|`$, $`|\lambda/\zeta^2-\hat Q|\le\sum_bw_b\frac{2(\cosh2\pi fG_b-1)}{f^2}-\hat Q=:\Delta`$ and $`|\lambda/\zeta^2|\ge\hat Q-\Delta`$.

*No zeros, $`r`$-direction.* Go along the upper half from the right end $`\zeta_+\gt 1`$ to the left end $`\zeta_-\lt 0`$. The program finds an arc end $`\zeta_*`$ with $`\operatorname{Re}\zeta\ge0`$ before it, such that $`\operatorname{Re}\lambda\gt 0`$ on all arcs before $`\zeta_*`$ and $`\Delta\lt \hat Q`$ on all arcs after it. Before $`\zeta_*`$ the continuous argument of $`\lambda`$ that starts at $`0`$ stays in $`(-\frac\pi2,\frac\pi2)`$ and $`\arg\zeta\in[0,\frac\pi2]`$. So $`\arg(\lambda/\zeta^2)\in(-\frac{3\pi}2,\frac\pi2)`$ at $`\zeta_*`$. After $`\zeta_*`$, $`\operatorname{Re}(\lambda/\zeta^2)\gt 0`$, so this argument stays in one interval $`(-\frac\pi2,\frac\pi2)+2\pi j`$. Only $`j=0`$ meets the first range. At the left end the value is real and positive, so the argument is $`0`$. By conjugation the total winding of $`\lambda/\zeta^2`$, an entire function of $`\zeta`$, is zero, so it has no zero in the ellipse. On each arc $`|\lambda_k/\lambda|`$ is bounded by one of the two estimates.

*No zeros, $`s`$-direction.* For real $`r\in(0,1]`$ the program checks $`\operatorname{Re}(\lambda/r^2)\gt 0`$ on the boundary. The real part is harmonic in $`s`$, so it is positive inside. For small $`r`$ it uses $`\frac{1-\cos a\cosh b}{r^2}\ge\frac{a^2}{2r^2}-\frac{a^4}{24r^2}-\frac{\cosh b-1}{r^2}`$, where $`a`$ and $`b`$ are proportional to $`r`$. The right side is concave in $`a^2`$, so the ends of the range of $`a^2`$ suffice, and $`(\cosh b-1)/r^2`$ increases with $`r`$.

These bounds are computed with intervals for $`(t,x,y)`$ over each extended root box. A root box is subdivided when the test fails or is crude. The errors are added to centre values and derivative bounds. For $`F`$ itself the integrand is $`\log(\lambda/\zeta^2)`$. Its imaginary part is harmonic, so its modulus is largest on the boundary. In the $`r`$-direction the argument count above gives $`\arg(\lambda/\zeta^2)\in(-\frac{3\pi}2,\frac\pi2)`$ before $`\zeta_*`$ and $`(-\frac\pi2,\frac\pi2)`$ after it. In the $`s`$-direction the real part is positive and the range is $`(-\frac\pi2,\frac\pi2)`$. So the modulus is at most $`\frac{3\pi}2\lt 4.7124`$. The real part is bounded by the bounds of $`|\lambda/\zeta^2|`$, which hold on the boundary and hence inside.

**Omitted bonds.** The list has $`0\le n\le25`$, $`|m|\le45`$. For each slab only bonds with $`\sup w_b\gt e^{-34}`$ are kept. For the other bonds in the list the program sums $`\sup|\partial_kw_b|`$ times an upper bound of the bond factor. With $`\kappa=|m|+|n|`$ and $`\beta_r,\beta_s`$ the minor half axes, these factors are $`\pi^2\kappa^2`$ for real nodes (divided by $`r^2`$), $`2(1+\cosh\pi\beta_r\kappa)`$ and $`2(\cosh\pi f\kappa-1)/f^2`$ in the $`r`$-direction, and $`\pi^2(1.1\kappa)^2+4\sinh^2(\pi\beta_s\kappa/2)`$ in the $`s`$-direction. The last one uses $`|\sin(a+ib)|^2=\sin^2a+\sinh^2b`$ and $`|\operatorname{Re}s|\le1.1`$.

Bonds outside the list contribute less than $`10^{-14}`$ to each sum. In all uses $`ty\ge.2`$, $`t/y\ge.166`$, $`x\in[0,\frac12]`$. Put $`X=|m+nx|`$. The exponent is at least $`.62n^2+.52X^2`$, and $`\kappa\le X+\frac32n`$. Every bond factor is at most $`C\kappa^2e^{3.5\kappa}`$ with $`C\le100`$ and derivatives add a polynomial of degree at most $`6`$ in $`X,n`$ with coefficients below $`10^4`$. If $`n\ge26`$, then $`.62n^2-5.25n\ge282`$ and $`.52X^2-3.5X\ge-6`$. If $`n\le25`$ and $`|m|\ge46`$ then $`X\ge33.5`$ and $`.52X^2-3.5X\ge466`$, while $`.62n^2-5.25n\ge-12`$. So each term is below $`e^{-270}`$ times the polynomial, and the sums are far below $`10^{-14}`$.

## 4. Claim 3: exclusions by value

**Why they are needed.** The Hessian of $`F`$ at the triangle is a multiple of the identity and changes sign near $`t=.5528`$. No derivative test can work in a full neighbourhood there. But there the square already has less energy, by about $`2\cdot10^{-4}`$.

**Near the triangle.** Let $`t\in[.552,.5536]`$, $`x\in[.48,.5]`$, $`y\in[.866,.89]`$. By symmetry the gradient of $`F`$ in $`(x,y)`$ vanishes at the triangle $`(\frac12,\frac{\sqrt3}2)`$. Taylor's formula gives $`F(t,x,y)\ge F(t,\triangle)-\omega`$ with $`\omega=\frac12(\delta_x^2\sup|F_{xx}|+2\delta_x\delta_y\sup|F_{xy}|+\delta_y^2\sup|F_{yy}|)`$, $`\delta_x=.02`$, $`\delta_y=.024`$. The suprema over the rectangle are bounded by Section 3 on 512 pieces, and $`\omega\lt 5.7\cdot10^{-5}`$. Cut the $`t`$-interval into 160 pieces $`[a,b]`$. As $`F`$ decreases in $`t`$, $`F(t,x,y)-F(t,\square)\ge F(b,\triangle)-\omega-F(a,\square)`$. The program finds this above $`6\cdot10^{-5}`$ on every piece. The number $`\frac{\sqrt3}2`$ is not a floating point number. So $`F(b,\triangle)`$ is enclosed for all $`y`$ in an interval of neighbouring floating point numbers that contains $`\frac{\sqrt3}2`$. The same is done for the triangle values below.

**Large $`y`$.** For $`t`$ in the ranges ending at $`.50,.55,.60,.70,.80,.90,1`$, starting at $`.45`$, let $`y\ge Y`$ with $`Y=2.70,2.50,2.25,2.10,1.75,1.50,1.50`$. Keep the rows $`n=0,\pm1`$. With $`R(u)=\sum_{m\ge1}2e^{-\pi tm^2/y}(1-\cos2\pi mu)`$ and $`W=\sum_me^{-\pi t((m+x)^2/y+y)}`$ these rows give $`R+2W-2\operatorname{Re}(e^{2\pi iv}\widehat W(u))`$ with $`|\widehat W|\le W`$. From $`\int_0^1\log(A-2|c|\cos2\pi v)dv=\log\frac{A+\sqrt{A^2-4|c|^2}}2`$,

```math
F\ge\int_{-1/2}^{1/2}\log\frac{R+2W+\sqrt{R^2+4RW}}2\,du .
```

The right side increases in $`R`$ and in $`W`$. $`R`$ increases in $`y`$ and decreases in $`t`$. By Poisson summation and the product formula (minimum at $`x=\frac12`$, alternating series), $`W\ge e^{-\pi ty}H(1-2e^{-\pi H^2})`$ with $`H^2=y/t`$. For $`t\in[a,b]`$ and $`y\in[y_a,y_b]`$ the program uses $`R`$ at $`(b,y_a)`$, $`e^{-\pi by_b}`$ and $`H^2=y_a/b`$, with $`W=0`$ for $`y\ge8`$. $`R(u)`$ increases on $`[0,\frac12]`$ by the product formula, so left end sums on 400 cells are lower bounds. On the first cell $`[0,e]`$ it uses $`R\ge16e^{-\pi b/y_a}u^2`$ and $`\int_0^e\log(Cu^2)du=e(\log(Ce^2)-2)`$. The result is compared with the smaller of the values at the square and the triangle at $`t=a`$, which bounds the mirror minimum on $`[a,b]`$. The margin is at least $`.0049`$ in all cases.

## 5. Claim 4: $`t\ge1`$ (argument of issue #10376)

This section follows the published note of fykuang02 (issue #10376), restricted to one Gaussian. The scalar checks are ours.

Let $`a_0=2/\sqrt3`$, $`A=\pi ta_0\ge A_0=3.62`$ and $`F^{sc}=F+A`$, the energy with weights multiplied by $`e^A`$. The triangular lattice has squared lengths $`a_0k`$, $`k=m^2+mn+n^2`$, with $`6,0,6,6`$ vectors for $`k=1,2,3,4`$ and at most $`16k`$ for $`k\ge5`$.

**Energy of the triangle.** Let $`T`$ be the sum of its scaled weights. Then $`6\le T\lt 6.01`$. The symbol is $`T(1-P)`$ with $`-1\le P\lt 1`$, mean $`0`$, $`\iint P^2\ge6/T^2`$ and $`\iint P^3\ge12/T^3`$ (closed walks of two and three unit steps). As $`\log(1-P)\le-P-\frac{P^2}2-\frac{P^3}3`$ on $`[-1,1)`$, $`F^{sc}(\triangle)\le\log T-\frac3{T^2}-\frac4{T^3}`$, which is below $`1.70`$.

**Range of a competitor.** Let $`s=\frac{\sqrt3}{2y}\le1`$ and $`\delta=\frac3{4s}+(x^2-1)s\ge0`$. In units $`a_0`$ the basis vectors have squared lengths $`s`$ and $`s+\delta`$. Keep these two pairs, integrate one variable with $`\int_0^1\log(4\sin^2\pi u+4b^2)du=2\operatorname{arsinh}b`$, and use $`\operatorname{arsinh}b\ge b-\frac{b^3}6`$. With $`\varrho=e^{-A\delta/2}`$,

```math
F^{sc}\ge A(1-s)+\tfrac4\pi\big(\varrho-\tfrac{\varrho^3}9\big).\tag{5.1}
```

If $`F^{sc}\le F^{sc}(\triangle)`$ then $`s\gt .61`$, and $`s\gt .68`$ if $`x\le\frac18`$. First, $`s\gt \frac12`$ since $`A_0/2\gt 1.70`$. For $`\frac12\le s\le.68`$ the right side of (5.1) increases in $`A`$, because its derivative is at least $`1-s-\frac4{\pi eA_0}\gt 0`$. It decreases in $`\delta`$, hence in $`x`$, and $`\delta`$ decreases in $`s`$. So $`A=A_0`$, $`x=\frac12`$ or $`x=\frac18`$, and monotone cells in $`s`$ suffice. The margin is above $`.03`$.

**Distortion.** Let $`M`$ be the linear map from the triangular basis to the reduced basis, and let $`e^{\pm\gamma}`$ be the eigenvalues of $`M^TM`$. Half the trace is $`\cosh\gamma=\frac{s+1/s}2+\frac{2s}3(x-\frac12)^2`$. This is convex in $`s`$. The ends of $`[.68,1]`$ with $`|x-\frac12|\le\frac12`$ and of $`[.61,1]`$ with $`|x-\frac12|\le\frac38`$ give $`\varepsilon:=\tanh\frac\gamma2\lt .294`$.

**Three rotations.** Group the nonzero triangular vectors in sixes $`\pm v,\pm Sv,\pm S^2v`$, where $`S`$ is the rotation by $`60^\circ`$. Let $`\ell_0,\ell_1,\ell_2`$ be the phases of $`v,Sv,S^2v`$ at a torus point, $`w_i=1-\cos2\pi\ell_i`$ and $`a_i=w_i/\sum w_j`$. As $`S^2v=Sv-v`$, the numbers $`\sqrt{2w_i}`$ are the side lengths of the triangle with vertices $`1,e^{2\pi i\ell_0},e^{2\pi i\ell_1}`$. Heron's formula, area squared $`\ge0`$, gives $`\sum a_i^2\le\frac12`$.

*Lemma 4.* If $`b_i\gt 0`$, $`\prod b_i=1`$, $`B=\frac13\sum b_i`$, $`C=\frac13\sum b_i^{-1}`$, then $`\prod_j\sum_ia_ib_{i+j}\ge BC`$ (indices mod 3). Proof. The factors are $`B+d\cos(\phi+\frac{2\pi j}3)`$ with $`d=\frac23|\sum a_i\omega^i||\sum b_i\omega^i|`$, $`\omega=e^{2\pi i/3}`$. Here $`|\sum a_i\omega^i|^2=\frac{3\sum a_i^2-1}2\le\frac14`$ and $`|\sum b_i\omega^i|^2=9B^2-3\sum_{i\lt j}b_ib_j=9(B^2-C)`$. So $`d^2\le B^2-C`$. The product is $`B^3-\frac34Bd^2+\frac{d^3}4\cos3\phi\ge B^3-\frac34Bd^2-\frac{d^3}4\ge B(B^2-d^2)\ge BC`$, as $`d\le B`$. $`\square`$

After the deformation $`M`$ the three squared lengths of a group with parameter $`k`$ are $`a_0k(\cosh\gamma+\sinh\gamma\cos(\phi+\frac{2\pi i}3))`$ in some order. With $`z=Ak\sinh\gamma`$ the weights divided by the common triangular weight are $`e^{-\varepsilon z}b_i`$, $`b_i=e^{u_i}`$, $`u_i=-z\cos(\phi+\frac{2\pi i}3)`$, because $`\cosh\gamma-1=\varepsilon\sinh\gamma`$. The product of the $`b_i`$ is $`1`$. For $`d_i=u_i-u_{i+1}`$ we have $`\sum d_i=0`$, $`\sum d_i^2=\frac92z^2`$, so $`\sum d_i^4=\frac12(\sum d_i^2)^2`$. Jensen's inequality with weights proportional to $`d_i^2`$ gives $`\sum d_i^{2m}\ge2(\frac{3z}2)^{2m}`$ for $`m\ge1`$. So

```math
BC=\frac{3+2\sum\cosh d_i}9\ge\frac{5+4\cosh(3z/2)}9 .
```

*Lemma 5.* For $`0\lt \varepsilon\lt .294`$ and $`z\ge z_0(\varepsilon)=\frac{2A_0\varepsilon}{1-\varepsilon^2}`$, $`\ g(z):=\frac13\log\frac{5+4\cosh(3z/2)}9\gt \varepsilon z`$. Proof. $`g`$ is convex with $`g(0)=0`$, so $`g(z)/z`$ is nondecreasing and $`z=z_0`$ suffices. For $`\varepsilon\le\frac1{20}`$, $`g(z_0)\ge\frac{z_0^2}{3(2+z_0^2)}`$ and $`2A_0\gt 3(2+z_0(\frac1{20})^2)`$. For $`\varepsilon\in[l,u]\subset[.05,.294]`$ the program checks $`\frac{5+4\cosh(3z_0(l)/2)}9\gt e^{3uz_0(l)}`$ on 4000 cells. For $`\varepsilon\in[l,u]`$ this gives $`g(z_0(\varepsilon))/z_0(\varepsilon)\ge g(z_0(l))/z_0(l)\gt u\ge\varepsilon`$. $`\square`$

As $`\sinh\gamma=\frac{2\varepsilon}{1-\varepsilon^2}`$ and $`k\ge1`$, every group has $`z\ge z_0(\varepsilon)`$. For a deformed competitor with $`\gamma\gt 0`$ take the contribution of one group at the three torus points obtained by the automorphism induced by $`S`$. By Lemmas 4 and 5 the geometric mean of the three values is strictly larger than the contribution of the group to the triangular symbol, unless that is zero. By Hölder's inequality the geometric mean of three sums of nonnegative terms is at least the sum of the geometric means. So the geometric mean of the deformed symbol at three torus points exceeds the triangular symbol almost everywhere. Take logarithms and integrate. The automorphism preserves the measure, so $`F(\text{competitor})\gt F(\triangle)`$, a contradiction. Hence $`\gamma=0`$ and the competitor is triangular. $`\square`$

## 6. Floating point rules

The checks run in double precision with directed (outward) rounding or with proved allowances. The unit roundoff is $`\mathsf u=2^{-53}`$. The one assumption on the numerical library is that `exp`, `log`, `sin`, `cos`, `sinh` and `cosh` have relative error at most $`10^{-14}`$ (about 45 units in the last place). For `sin` and `cos` at arguments of modulus above $`1`$ only absolute error at most $`10^{-14}`$ is assumed. Basic operations and `sqrt` follow the IEEE standard. The proof is not written in a formally verified system.

**Interval operations.** After each rounded operation both ends move to the next floating point number outward. The exact value of an operation lies between the two neighbours of the computed value, so this is a true enclosure. The number $`\pi`$ is an interval. For $`m+nx`$, with $`|m|\le45`$, $`n\le25`$, $`x\le\frac12`$, the two rounding errors are below $`5\cdot10^{-15}`$ and the ends move by $`10^{-14}`$. Exponentials get the library allowance and $`10^{-300}`$ for underflow. Claims 1 and 4, the large-$`y`$ bound and all weights and their derivatives use only such intervals. In Claim 1 the sums over $`k`$ stop at $`5`$. For $`h\ge8`$ the rest is below $`10^{-3}`$ of the first term, which the factors $`1.001`$ and $`2.001`$ cover.

**Sums and matrix products.** A sum of $`n`$ products has error at most $`\frac{(n+1)\mathsf u}{1-(n+1)\mathsf u}`$ times the sum of the moduli, in any order of summation. The program checks that a slab keeps at most 100 bonds, all with $`\kappa=|m|+|n|\le30`$. So products over bonds have relative error below $`1.2\cdot10^{-14}`$, and sums over at most 1600 nodes below $`1.8\cdot10^{-13}`$.

**Nodes and weights.** The program compares the Gauss nodes and weights with 50 digit values. The errors are below $`10^{-15}`$ for nodes and $`10^{-13}`$ (relative) for weights. The matrix entry of a bond at a node is $`C=4\sin^2(ar)/r^2=4a^2S(ar)`$ with $`a=\frac\pi2|m+ns|`$ or $`\frac\pi2|ms+n|`$, $`S(w)=(\sin w/w)^2`$, $`|S|\le1`$, $`|S'|\le1`$. So $`C\le\pi^2\kappa^2`$, and a node error $`\eta`$ changes $`C`$ by at most $`\pi^2\kappa^2(2+\pi\kappa)\eta\le10^{-13}\pi^2\kappa^2`$. Its computation adds at most $`5\cdot10^{-14}\pi^2\kappa^2`$. The program allows $`10^{-12}\sum_b\pi^2\kappa_b^2\sup|\partial_kw_b|`$ for each value of $`\lambda_k/r^2`$ and $`10^{-12}\max|\cdot|`$ for each integral. These exceed the sum of all errors listed.

**Derivative suprema.** They use midpoint and radius, $`f\in m\pm R`$. Every product or sum of midpoints has rounding error at most a few $`\mathsf u`$ times the product or sum of the upper bounds of the moduli, and $`10^{-12}`$ of that quantity is added to the radius each time. The radii are sums of nonnegative terms, so their own rounding is a relative error below $`10^{-13}`$. The final factor $`1+10^{-11}`$ covers it.

**Boxes.** The centre of a box is a floating point number near the middle. The radii are increased by the relative amount $`10^{-12}`$ and by $`10^{-15}`$, so they reach the ends from this centre. The two halves of a split box share the same floating point number as an end.

**Ellipse tables.** Ends of cells move by $`10^{-13}`$, cosine bounds by $`10^{-12}`$, and all sums get a relative allowance of $`10^{-9}`$. These exceed the rounding errors, whose sizes are at most $`10^{-13}`$. The factor $`1.0001`$ in the error formula covers the rest.

**Tests.** These do not enter the proof. The weight enclosures and the interval operations are compared with 50 digit values on random and extreme arguments (weights that underflow, $`m+nx=0`$, width zero). Each entry of the ellipse tables is compared for five slabs with a direct complex evaluation at random points of its piece, by code written from the definitions in Section 3 (14779592 comparisons). The same test counts the zeros of $`\lambda/\zeta^2`$ in the ellipse by the argument principle and finds none. The integrals are compared with sums over a full torus grid.

## 7. What is new

The proposal's note proves the statement for all sufficiently small and all sufficiently large $`t`$, without explicit thresholds. Issue #10376, the first result posted on this problem, proves it for $`t\ge1`$. The new part is the whole range $`0\lt t\lt 1`$: the sign of $`F_x`$ with explicit region (Section 1), the certified exclusion of interior critical points (Sections 2 and 3) and the two value exclusions (Section 4). Together with Section 5 they answer the question for every $`t\gt 0`$.

The proof does not determine which mirror shape is optimal for $`\frac14\lt t\lt 1`$.
