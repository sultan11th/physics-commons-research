# Certified bounds on the four-point function of a scalar in unitary 3D conformal field theories

This is a related result for PC-10886, block N6. It is not a rung of that block (see "What stays open").

## 1. Setting and theorems

**Hypothesis (H).** $`\sigma`$ is a real scalar primary of dimension $`x=\Delta_\sigma\ge 1/2`$ in a unitary (reflection positive) conformal field theory in three Euclidean dimensions with a unique vacuum. Its two-point function is $`|x_{12}|^{-2x}`$.

By conformal invariance $`\langle\sigma\sigma\sigma\sigma\rangle=G(z,\bar z)/(|x_{12}|^{2x}|x_{34}|^{2x})`$ with $`u=|z|^2=x_{12}^2x_{34}^2/(x_{13}^2x_{24}^2)`$ and $`v=|1-z|^2=x_{14}^2x_{23}^2/(x_{13}^2x_{24}^2)`$. Put

```math
Q=\frac{\langle\sigma\sigma\sigma\sigma\rangle}{\text{sum of the three Wick products}}=\frac{G}{W},\qquad W=1+u^x+(u/v)^x .
```

$`Q`$ depends only on the configuration of the four points, and it does not change when the points are permuted. The square has $`z=1/2`$ and $`W=2+4^{-x}`$. The regular tetrahedron has $`z=e^{i\pi/3}`$, $`u=v=1`$ and $`W=3`$.

**Assumption (S), used only in Theorems 1 to 3.** $`(\Delta_\sigma,\Delta_\epsilon)\in R=[0.51811,0.51820]\times[1.41205,1.41315]`$, where $`\epsilon`$ is the only scalar of dimension below 3 in $`\sigma\times\sigma`$ apart from the identity. No gap is assumed for spin 2 or higher.

**Theorem 1 (square).** (H) and (S) imply $`1.76801\lt G(1/2)\lt 1.76926`$ and $`0.71072\lt Q\lt 0.71126`$.

**Theorem 2 (regular tetrahedron).** (H) and (S) imply $`2.04730\lt G\lt 2.04912`$ and $`0.68243\lt Q\lt 0.68304`$.

**Theorem 3 (all configurations).** (H) and (S) imply $`Q\gt 0.682`$ for all configurations of four distinct points. The minimum of $`Q`$ over all configurations exists, and with Theorem 2 it is in $`(0.682,0.68304)`$.

**Theorem 4 (no assumption on the spectrum).** (H) alone implies, for all configurations of four distinct points,
$`Q\gt 0.68`$ if $`\Delta_\sigma\le0.5182`$, $`Q\gt 0.675`$ if $`\Delta_\sigma\le0.5205`$, and $`Q\gt 0.65`$ if $`\Delta_\sigma\le0.5405`$.

**Theorem 5 (near the free dimension, no assumption on the spectrum).** (H) alone implies, for all configurations of four distinct points,
$`Q\gt 0.98`$ if $`\Delta_\sigma\le0.50002`$, $`Q\gt 0.95`$ if $`\Delta_\sigma\le0.5002`$, $`Q\gt 0.86`$ if $`\Delta_\sigma\le0.501`$, $`Q\gt 0.80`$ if $`\Delta_\sigma\le0.502`$, $`Q\gt 0.75`$ if $`\Delta_\sigma\le0.505`$, and $`Q\gt 0.70`$ if $`\Delta_\sigma\le0.51`$.

Sections 2 to 9 reduce the theorems to finitely many strict polynomial inequalities. `verify.py` proves these inequalities for the functionals in `certificates.json`. The programs print PASS only for the inequalities. The reduction rests on this text.

## 2. States

Let $`z=4\rho/(1+\rho)^2`$, $`\rho=re^{i\varphi}`$, $`|\rho|\lt 1`$. The point $`z=1/2`$ is $`\rho=r_*=3-2\sqrt2`$, and the tetrahedron is $`\rho=i(2-\sqrt3)`$. In this frame the points are $`x_1=-x_2`$ with $`|x_1|=r`$ and $`x_4=-x_3`$ with $`|x_3|=1`$ (Hogervorst and Rychkov, arXiv:1303.1111, Section 3).

**Lemma 1.** (a) $`G=1+\sum_O p_O\,g_O`$ with $`p_O\gt 0`$. The sum runs over the primaries in $`\sigma\times\sigma`$ other than the identity. They have even spin $`l`$, dimension $`D\ge l+1`$ for $`l\ge2`$ and $`D\gt 1/2`$ for $`l=0`$.
(b) $`g_{D,l}=(4r_*)^D\sum_{n\ \mathrm{even}}\sum_j B_{nj}(D)\,r_*^{\,n}\,(r/r_*)^{D+n}P_j(\cos\varphi)`$ with $`B_{0l}=1`$, $`j`$ even, $`|j-l|\le n`$ and $`B_{nj}\ge0`$.
(c) Every term ("state") has energy $`E=D+n`$ with $`j\le E-1/2`$. If all scalars have $`D\ge1`$, then $`j\le E-1`$.
(d) $`B_{nj}`$ is determined by $`B_{0l}=1`$ and

```math
\tfrac12\,[\,n(2D+n-3)+(j-l)(j+l+1)\,]\,B_{nj}=\sum_{k=1}^{n/2}\mathrm{proj}_j\Big[\big((2\cos2k\varphi+1)(D+n-2k)+2\sin 2k\varphi\,\partial_\varphi\big)\sum_{j'}B_{n-2k,j'}P_{j'}(\cos\varphi)\Big].
```

*Proof.* (a) and (b). Radial quantisation writes the four-point function at the $`\rho`$ configuration as $`\langle\Psi(\mathbf n')|r^{\,H}|\Psi(\mathbf n)\rangle`$ with $`\Psi(\mathbf n)=\sigma(\mathbf n)\sigma(-\mathbf n)|0\rangle`$ (up to the common prefactor), where $`H`$ is the dilatation operator and $`\mathbf n\cdot\mathbf n'=\cos\varphi`$. Insert the projectors on the irreducible multiplets. At level $`n`$ of a multiplet, the states of SO(3) spin $`j`$ contribute $`r^{D+n}`$ times $`\sum_a|c_a|^2`$ times a positive multiple of $`P_j(\mathbf n\cdot\mathbf n')`$, because the invariant part of $`\sum_m Y_{jm}Y_{jm}^*`$ is a positive multiple of $`P_j`$. The inner product is positive for a unitary theory. So all coefficients are nonnegative. For $`D`$ above the unitarity bound the multiplet with its invariant inner product is unitary, so $`B_{nj}(D)\ge0`$ holds for all $`D\gt l+1`$ ($`l\ge 2`$) and all $`D\gt 1/2`$ ($`l=0`$), and by continuity for $`D=l+1`$, $`l\ge2`$ (the denominators in (d) do not vanish there). $`\Psi(\mathbf n)=\Psi(-\mathbf n)`$ because the two operators are equal. So only even $`l`$ and even $`j`$ occur, and only even $`n`$, since the parity of $`n+l-j`$ is fixed by the number of derivatives. The unitarity bounds are $`D\ge l+1`$ and $`D\ge1/2`$. A unique vacuum means that the identity occurs once, with coefficient 1.

It remains to exclude a scalar $`O`$ with $`D=1/2`$. Its two-point function is $`|x|^{-1}`$, so the vector $`\Box O|0\rangle`$ has norm zero and $`\Box O=0`$ in all correlators at separate points. But $`\langle\sigma\sigma O(y)\rangle=\lambda\,|x_{12}|^{1/2-2x}(r_1r_2)^{-1/2}`$ with $`r_i=|y-x_i|`$, and with $`\mathbf n_i=(y-x_i)/r_i`$ one finds

```math
\Box_y (r_1r_2)^{-1/2}=-\tfrac14(r_1r_2)^{-1/2}\,\big|\mathbf n_1/r_1-\mathbf n_2/r_2\big|^2 ,
```

which is not identically zero. So $`\lambda=0`$. (Here $`\Box r^{-1/2}=-\frac14r^{-5/2}`$, and the cross term is $`2\cdot\frac14\,\mathbf n_1\cdot\mathbf n_2/(r_1r_2)`$ times the function.)

(c) $`j\le l+n`$. For $`l\ge2`$, $`E-j\ge D-l\ge1`$. For $`l=0`$, $`E-j\ge D`$, which is above $`1/2`$, or at least 1 if $`D\ge1`$.

(d) The quadratic Casimir equation is $`\mathcal D g=\frac12[D(D-3)+l(l+1)]g`$ with $`\mathcal D=D_z+D_{\bar z}+\frac{z\bar z}{z-\bar z}[(1-z)\partial_z-(1-\bar z)\partial_{\bar z}]`$ and $`D_z=z^2(1-z)\partial_z^2-z^2\partial_z`$. Let $`\theta=\rho\partial_\rho`$ and $`s=(1+\rho)/(1-\rho)`$. Then $`z\partial_z=s\theta`$ and $`1-z=s^{-2}`$, so
$`D_z=(1-z)(z\partial_z)^2-z\partial_z=\theta^2+(s^{-1}\theta s-s)\theta=\theta^2-\theta-\frac{2\rho^2}{1-\rho^2}\theta`$, because $`s^{-1}\theta s=2\rho/(1-\rho^2)`$.
For the last term use $`\frac{1-z}{z}s=\frac14(\rho^{-1}-\rho)`$ and $`\bar z^{-1}-z^{-1}=\frac14(\rho-\bar\rho)(r^{-2}-1)`$. It equals $`\frac{r^2}{1-r^2}\cdot\frac{(\rho^{-1}-\rho)\theta-(\bar\rho^{-1}-\bar\rho)\bar\theta}{\rho-\bar\rho}`$. With $`\theta=\frac12(r\partial_r-i\partial_\varphi)`$ this is $`-\frac12\frac{1+r^2}{1-r^2}r\partial_r-\frac12\cot\varphi\,\partial_\varphi`$. Together

```math
\mathcal D=\tfrac12\big[(r\partial_r)^2-3r\partial_r-\partial_\varphi^2-\cot\varphi\,\partial_\varphi\big]-\Big(\frac{2\rho^2}{1-\rho^2}\theta+\text{c.c.}\Big)-\frac{r^2}{1-r^2}\,r\partial_r .
```

The first bracket acts on $`r^EP_j`$ as $`\frac12[E(E-3)+j(j+1)]`$. The other terms are $`-\sum_{k\ge1}r^{2k}[(2\cos2k\varphi+1)r\partial_r+2\sin2k\varphi\,\partial_\varphi]`$. Comparing the coefficients of $`r^{D+n}P_j`$ gives (d). The left bracket is positive in the allowed range. For $`|j-l|\le n`$, $`n\ge2`$ and $`l\ge2`$ it is smallest at $`j=\max(l-n,0)`$. For $`n\le l`$ this gives $`2n(D-l+n-2)\ge2n(n-1)\gt 0`$. For $`n\gt l`$ it is at least $`n(2l+n-1)-l(l+1)\ge(l+1)3l-l(l+1)\gt 0`$. For $`l=0`$ it is $`n(2D+n-3)+j(j+1)`$, which vanishes only for $`n=2`$, $`j=0`$, $`D=1/2`$. ∎

The pole at $`D=1/2`$ is simple. All tables for $`l=0`$ without a gap are therefore multiplied by $`D-1/2\gt 0`$, which does not change any sign. From now on $`g_O`$ is divided by $`(4r_*)^D`$ and $`p_O`$ is multiplied by it. A state is then $`(r/r_*)^EP_j(\cos\varphi)`$, with weight $`b=p_OB_{nj}r_*^{\,n}\ge0`$. At $`z=1/2`$ each state equals 1 and $`G(1/2)=1+\sum b`$.

**Lemma 2 (elementary bounds).** (a) $`|P_j(\cos\varphi)|\le1`$, and $`P_j(\cos\varphi)\ge-\frac12`$ for even $`j`$ and all real $`\varphi`$.
(b) $`G`$ on the ray $`\varphi=0`$ increases with $`r`$. (c) For $`1/2\lt z\lt 1`$ on this ray $`G(z)\le\big(\frac{z}{1-z}\big)^{2x}G(1/2)`$.

*Proof.* (a) The first bound is standard. For $`0\le\varphi\le2\pi/3`$ there are three unit vectors $`\mathbf n_1,\mathbf n_2,\mathbf n_3`$ in space with pairwise angle $`\varphi`$. By the addition theorem $`\sum_{a,b}P_j(\mathbf n_a\cdot\mathbf n_b)=\frac{4\pi}{2j+1}\sum_m|\sum_aY_{jm}(\mathbf n_a)|^2\ge0`$. The left side is $`3+6P_j(\cos\varphi)`$. For even $`j`$ replace $`\varphi`$ by $`\pi-\varphi`$ to reach the other angles. (b) All states are nonnegative and nondecreasing there. (c) Crossing reads $`v^xG(z)=u^xG(1-z)`$, so $`G(z)=(z/(1-z))^{2x}G(1-z)`$, and $`1-z\lt 1/2`$, so (b) applies. ∎

## 3. Functionals and duality

Let $`y=2z-1`$ and $`\bar y=2\bar z-1`$, taken as independent complex variables near 0. For a function $`f`$ let $`F_{mn}[f]`$ be the coefficient of $`y^m\bar y^n`$ in $`((1-y)(1-\bar y))^xf`$. A functional is $`\alpha=\sum\alpha_{mn}F_{mn}`$ over $`m\gt n`$, $`m+n`$ odd, $`m+n\le L`$. Write $`I_{mn}=F_{mn}[1]`$, $`V_O=F[g_O]`$, $`\alpha\cdot I=\alpha[1]`$ and $`\alpha\cdot V_O=\alpha[g_O]`$.

**Lemma 3.** $`0=\alpha\cdot I+\sum_Op_O\,\alpha\cdot V_O`$, and the double sum over $`O`$ and its states converges absolutely.

*Proof.* Since $`4^{-x}((1-y)(1-\bar y))^x=v^x`$, crossing says that $`((1-y)(1-\bar y))^xG`$ is invariant under $`(y,\bar y)\to(-y,-\bar y)`$. So its coefficients with $`m+n`$ odd vanish. For independent $`\rho,\bar\rho`$ we have $`r^EP_j=\sum_ka_ka_{j-k}\rho^{(E-j)/2+k}\bar\rho^{(E+j)/2-k}`$ with $`a_k=\binom{2k}k4^{-k}\geq 0`$ and $`\sum_ka_ka_{j-k}=1`$. Put $`\rho=r_*e^{\tau}`$ and $`\bar\rho=r_*e^{\bar\tau}`$. The powers are $`r_*^{E}e^{a\tau+b\bar\tau}`$ with real $`a,b\ge0`$, $`a+b=E`$, so for $`|\tau|,|\bar\tau|\le\delta`$ the state is at most $`(r_*e^{\delta})^E`$ in absolute value. If $`r_*e^\delta\lt 1`$, the sum over all states is dominated by $`G`$ at the real point $`\rho=r_*e^\delta`$, which is finite. So the sum of analytic functions converges absolutely and uniformly on the polydisc, and it may be differentiated term by term. ∎

**Lemma 4 (duality).** Let $`h_O`$ be numbers with $`|G(z_0)-1-\sum_Op_Oh_O|\le\varepsilon`$. If $`h_O-\alpha\cdot V_O\ge0`$ for all allowed $`O`$, then $`G(z_0)\ge1-\alpha\cdot I-\varepsilon`$. If $`h_O-\alpha\cdot V_O\le0`$ for all allowed $`O`$, then $`G(z_0)\le1-\alpha\cdot I+\varepsilon`$.

*Proof.* $`G(z_0)\ge1+\sum p_Oh_O-\varepsilon\ge1+\sum p_O\,\alpha\cdot V_O-\varepsilon=1-\alpha\cdot I-\varepsilon`$. The other case is the same with the signs reversed. ∎

**Lemma 5 (one state).** $`F_{mn}[(r/r_*)^EP_j(\cos\varphi)]=M_{mn}(E,J,x)`$ with $`J=j(j+1)`$. $`M_{mn}`$ is a polynomial. The coefficient of $`E^iJ^kx^b`$ is a rational number times $`\sqrt2^{\,i}`$, and $`i+2k\le m+n`$.

*Proof.* Let $`\tau=\log(\rho/r_*)`$ as a function of $`y`$. From $`\rho\,z'(\rho)/z=\sqrt{1-z}`$ we get $`d\tau/dy=\sqrt2/((1+y)\sqrt{1-y})`$ and $`\tau(0)=0`$. Then $`\log(r/r_*)=(\tau+\bar\tau)/2`$ and $`\cos\varphi=\cosh s`$ with $`s=(\tau-\bar\tau)/2`$. The Legendre equation is $`w''+\coth(s)w'=Jw`$. So $`P_j(\cosh s)=\sum_kc_k(J)s^{2k}`$, where $`c_k`$ is a polynomial of degree $`k`$ with rational coefficients. With $`e_m(E)=[y^m](1-y)^xe^{E\tau/2}`$, which is a polynomial in $`E\sqrt2`$ and $`x`$ of degree at most $`m`$ in $`E`$,

```math
M_{mn}=\sum_kc_k(J)\sum_{t=0}^{2k}\binom{2k}t(-1)^t\,\partial_E^te_m\,\partial_E^{2k-t}e_n .
```

Here $`s^{2k}`$ has total order at least $`2k`$ in $`(y,\bar y)`$ and every power of $`E`$ comes with a power of $`\tau`$ or $`\bar\tau`$, so $`i+2k\le m+n`$. ∎

For $`\alpha\in\mathbb R^{\#}`$ write $`P_\alpha(E,J)=\sum\alpha_{mn}M_{mn}(E,J,x)`$.

## 4. High energies

Fix $`E_s=22`$ and let $`j_0=1/2`$ (no gap) or $`j_0=1`$ (under (S)).

**Lemma 6 (tail).** Suppose $`-P_\alpha(E,J)\gt 0`$ for all real $`E\ge E_s`$ and $`0\le j\le E-j_0`$. Then $`-\alpha\cdot V_O\geq 0`$ for every $`O`$ with $`D\ge E_s`$. In a block with $`D\lt E_s`$ every state with $`E\ge E_s`$ contributes a nonnegative amount to $`-\alpha\cdot V_O`$. The same holds with $`h-\alpha\cdot V`$ and $`1-P_\alpha`$ at $`z=1/2`$, where $`h=1`$ for each state, and with all signs reversed.

*Proof.* By Lemma 1 all these states are in the stated range and their weights are nonnegative. ∎

*Check.* Put $`E=E_s/s`$ and $`j=w(E-j_0)`$ with $`s\in(0,1]`$ and $`w\in[0,1]`$. Then $`s^2J=w(E_s-j_0s)\,(w(E_s-j_0s)+s)`$, so $`s^LP_\alpha`$ is a polynomial in $`(s,w)`$. Its Bernstein coefficients on $`[0,1]^2`$ are shown to have one sign after subdivision. The factor $`s^L`$ is positive. The case $`s=0`$ is included and is stronger than needed.

So only $`l\in\{0,2,\dots,20\}`$ and $`D\le22`$ remain. There all levels $`n\le N=22`$ are kept. A dropped level $`n\ge24`$ has $`E\gt 24\gt E_s`$, so by Lemma 6 dropping it is allowed in all inequalities below. For $`l=22`$ and higher the bound $`D\ge l+1`$ puts the whole block in the tail.

**Lemma 7 (cut of the target).** Let $`0\lt r\lt R\lt 1`$ and $`E_c\gt 0`$. The states with $`E\ge E_c`$ contribute to $`G(r,\varphi)`$ at most $`\varepsilon=(r/R)^{E_c}\,\big(\frac{4R}{(1-R)^2}\big)^{2x}G(1/2)`$ in absolute value, if $`R\geq r_*`$.

*Proof.* Their sum is at most $`\sum b(r/r_*)^E\le(r/R)^{E_c}\sum b(R/r_*)^E\le(r/R)^{E_c}G(R)`$. At $`\rho=R`$ we have $`z/(1-z)=4R/(1-R)^2`$, and Lemma 2(c) applies. ∎

For targets other than the square we take $`R=57/64`$ and let $`h_O`$ be the sum over the states with $`n\le22`$ of the blocks with $`D\le E_c`$, and $`h_O=0`$ for $`D\gt E_c`$. All states left out have $`E\ge E_c`$, so Lemma 4 holds with the $`\varepsilon`$ of Lemma 7. We use $`E_c=14`$ for the cells and $`E_c=18`$ for the tetrahedron. $`G(1/2)`$ is replaced by an upper bound: 1.76926 from Theorem 1 under (S), and otherwise the certified functional `upper` of the tile, which bounds $`G(1/2)`$ without any assumption on the spectrum. For the square no cut is needed: $`h_O`$ is the full block, $`\varepsilon=0`$, and Lemma 6 is used in the form $`1-P_\alpha\gt 0`$ (lower bound) or $`P_\alpha-1\gt 0`$ (upper bound).

The conditions that remain are
- (T) the tail inequality of Lemma 6,
- (M) $`-\alpha\cdot V_O^{(N)}\gt 0`$ for $`E_c\le D\le E_s`$, $`l\le20`$ (not for the square),
- (L) $`h_O-\alpha\cdot V_O^{(N)}\gt 0`$ for $`D\le E_c`$ (for the square $`D\le E_s`$),

where $`(N)`$ means levels $`n\le22`$, and all signs are reversed for an upper bound. In an interval that contains $`E_c`$ both (M) and (L) are checked.

## 5. Dependence on $`D`$

The $`D`$ range is covered by intervals $`D=c+t`$, $`|t|\le d`$, with $`d=1/8`$ (and one interval of half width $`0.00055`$, rounded up, for $`\epsilon`$ under (S)). All quantities are analytic in $`t`$ for $`|t|\le R_D=3/4`$: the coefficients $`B_{nj}`$ (times $`D-1/2`$ for $`l=0`$) are rational in $`D`$, and the recursion of Lemma 1(d) runs in truncated power series in $`t`$ up to order $`K=16`$. For the remainder the program carries a majorant $`m_{nj}\ge\max_{|t|\le R_D}|B_{nj}|`$ through the same recursion. In it every coefficient is replaced by its absolute value, $`E'`$ by $`|c|+n-2k+R_D`$, and the bracket $`a+nt`$ by its lower bound $`a-nR_D`$. The program stops with an error if this bound is not positive. For $`l=0`$, $`n=2`$, $`j=0`$ the bracket is $`2(D-1/2)`$ and the source is $`(D-1/2)`$ times the linear function $`eD+k_0`$, so the product of $`B_{20}`$ with $`D-1/2`$ is $`(eD+k_0)/2`$ exactly. If $`f`$ is analytic with $`|f|\le m`$ on $`|t|\le R_D`$, then Cauchy's estimate gives

```math
\Big|\sum_{k\gt K}f_kt^k\Big|\le m\,\frac{(d/R_D)^{K+1}}{1-d/R_D}\quad(|t|\le d).
```

This is the allowance `rem` for $`V`$, with the majorant $`\sum_{n,j}m_{nj}r_*^{\,n}\sum_{i,k}|M_{ik}|(|c+n|+R_D)^iJ^k`$, and the allowance `trunc` for $`h`$. A polynomial in $`t/d\in[-1,1]`$ is positive if its Bernstein coefficients are positive after subdivision (de Casteljau). The program demands that they exceed the sum of all allowances.

## 6. Dependence on $`\Delta_\sigma`$

**Lemma 8.** Let $`f`$ be a polynomial in $`x`$ with values in a finite-dimensional space, let $`\ell`$ be a linear functional on that space, and let $`[x_0,x_1]`$ have width $`w`$ and midpoint $`x_m`$. Put $`C_0=f(x_0)`$, $`C_1=2f(x_m)-\frac12(f(x_0)+f(x_1))`$, $`C_2=f(x_1)`$. Then $`\ell(f(x))`$ lies in the convex hull of $`\ell(C_0),\ell(C_1),\ell(C_2)`$ enlarged on both sides by $`\frac{w^3}{124}\max_{[x_0,x_1]}|\ell(f''')|`$.

*Proof.* The quadratic interpolant at $`x_0,x_m,x_1`$ has the Bernstein coefficients $`C_i`$. The error is $`(x-x_0)(x-x_m)(x-x_1)f[x_0,x_m,x_1,x]`$, and by the Hermite–Genocchi formula the divided difference is an average of $`f'''`$ over $`[x_0,x_1]`$ times $`1/6`$, with the same weights for all components, so $`\ell`$ may be applied inside. The product is at most $`w^3/(12\sqrt3)`$ in absolute value, and $`1/(72\sqrt3)\lt 1/124`$. ∎

The program stores $`\frac{w^3}{124}f'''(x_m)`$ as a fourth table and puts $`\frac{w^4}{248}\max|f''''|`$ into its radius, because $`|f'''(x)-f'''(x_m)|\le\frac w2\max|f''''|`$. The maximum is bounded by the sum of the absolute values of the terms at $`x_1`$ (all exponents are nonnegative). The fourth table goes through the same linear operations as the others. At the end its absolute value, Bernstein coefficient by Bernstein coefficient, is added to the allowance of the three controls. All conditions (T), (M), (L) and the value $`\alpha\cdot I`$ are treated in this way. So every statement holds for all $`x`$ in the interval.

## 7. All configurations

**Lemma 9 (domain).** Every configuration of four distinct points has, after a relabelling and a reflection, $`\varphi\in[0,\pi/2]`$ and $`r^2-2(2+\cos\varphi)r+1\ge0`$, $`0\lt r\lt 1`$.

*Proof.* Let $`a=|x_{12}||x_{34}|`$, $`b=|x_{13}||x_{24}|`$, $`c=|x_{14}||x_{23}|`$. Relabel the points so that $`a\le c\le b`$. Then $`u=(a/b)^2\le v=(c/b)^2\le1`$. So $`|z|\le|1-z|\le1`$, hence $`\mathrm{Re}\,z\le1/2`$ and $`z\notin[1,\infty)`$, and $`|\rho|\lt 1`$. Also $`z\ne0`$. $`G`$ does not change under $`z\to\bar z`$. Since $`|1-z|=|(1-\rho)/(1+\rho)|^2`$, the condition $`|1-z|\le1`$ is $`\mathrm{Re}\,\rho\ge0`$. Since $`|z/(1-z)|=4r/|1-\rho|^2`$, the condition $`|z|\le|1-z|`$ is $`4r\le1-2r\cos\varphi+r^2`$. ∎

In these variables $`\sqrt u=4/(Y+2\cos\varphi)`$ and $`\sqrt{u/v}=4/(Y-2\cos\varphi)`$ with $`Y=r+1/r`$.

**Cells.** Let $`S=\log(r/r_*)`$. A cell is a rectangle in $`(S,\varphi)`$ whose corners are multiples of $`1/64`$, with $`0\le\varphi\le101/64`$ (the program rejects other cells). On it $`\alpha`$ is the bilinear interpolation of four corner values $`\alpha^{(i)}`$. A cell passes for the bound $`t`$ if (T), (M) and (L) hold on it and

```math
1-\alpha\cdot I-\varepsilon-tW\gt 0\quad\text{on the cell.}\tag{F}
```

Then Lemma 4 gives $`G\gt tW`$, that is $`Q\gt t`$, on the cell.
- (T) and (M) do not contain $`h`$. They are affine in $`\alpha`$, and $`\alpha`$ is a convex combination of the corner values. So the four corners suffice.
- (L). With cell coordinates $`p,q\in[-1,1]`$ the function $`h_O-\alpha(p,q)\cdot V_O`$ is expanded in $`(t,p,q)`$ to orders $`(16,11,11)`$. The factor $`(r/r_*)^E=e^{ES}`$ is expanded in $`p`$. With $`\zeta=\frac{\Delta S}2(|c+n|+d)`$ the remainder is at most $`\sum_{i\gt 11}\zeta^i/i!\le\zeta^{12}e^{\zeta}/12!`$ times $`e^{|S_c|d}`$, where $`S_c`$ is the centre of the cell. For $`P_j(\cos\varphi)=\sum_ma_ma_{j-m}\cos((j-2m)\varphi)`$ Taylor's theorem in $`q`$ gives the remainder $`\sum_ma_ma_{j-m}(|j-2m|\Delta\varphi/2)^{12}/12!`$, and the sum of the absolute values of the kept coefficients is at most $`\sum_ma_ma_{j-m}e^{|j-2m|\Delta\varphi/2}`$. The truncation in $`t`$ is bounded by Cauchy's estimate with the majorant $`m_{nj}e^{|S_c|R_D+\frac{\Delta S}2(|c+n|+R_D)}`$ times this last sum. The three remainders are added with the weights $`e^{S_cc}r_*^{\,n}e^{S_cn}m_{nj}`$. The resulting polynomial is shown to be positive by Bernstein coefficients and subdivision in three variables. In this step $`|\alpha|`$ in the allowances is replaced by the maximum over the corners.
- (F). The left part $`1-\alpha\cdot I-\varepsilon`$ is bilinear in $`(p,q)`$. On each mesh of a $`64\times64`$ grid, $`W`$ is at most its bilinear interpolant plus $`\frac{h_S^2}8\max|W_{SS}|+\frac{h_\varphi^2}8\max|W_{\varphi\varphi}|`$. (Interpolate first in $`S`$, then in $`\varphi`$. The second derivative in $`\varphi`$ of an interpolant in $`S`$ is a convex combination of values of $`W_{\varphi\varphi}`$.) So the inequality with this allowance is needed only at the nodes. With $`a=2x`$, $`g_\pm=Y\pm2\cos\varphi`$ and $`A_\pm=(4/g_\pm)^a`$ one has $`W=1+A_++A_-`$. From $`Y_{SS}=Y`$ and $`|Y_S|\le Y`$ follow
 $`|A_{SS}|\le A\,(a(a+1)Y^2/g^2+aY/g)`$ and $`|A_{\varphi\varphi}|\le A\,(4a(a+1)/g^2+2a/g)`$. $`Y`$ falls with $`S`$, and $`\cos\varphi`$ falls with $`\varphi`$ on the cell because $`0\le\varphi\le101/64\lt \pi`$, so the extreme values of $`Y`$, $`1/g_\pm`$ and $`A_\pm`$ occur at grid nodes. $`A_\pm`$ is monotone in $`x`$. So its maximum over $`x`$ is at an endpoint. The factor in $`a`$ is taken at the larger $`a`$. In $`x`$ the function $`W`$ is convex, so it lies below its chord, whose quadratic Bernstein coefficients are $`W(x_0)`$, $`\frac12(W(x_0)+W(x_1))`$, $`W(x_1)`$. These are compared with the three controls of $`\alpha\cdot I`$.

**Lemma 10 (small $`r`$).** For $`r\le r_*`$, $`G(r,\varphi)\ge1-\frac12(r/r_*)^{5/2}\,(G(1/2)-1)`$.

*Proof.* States with $`j=0`$ are nonnegative. States with $`j\ge2`$ have $`E\ge5/2`$: in a scalar block they start at level 2, so $`E\ge2+D\ge5/2`$, and for $`l\ge2`$, $`E\ge l+1\ge3`$. By Lemma 2(a) each such state is at least $`-\frac12b(r/r_*)^E\ge-\frac12b(r/r_*)^{5/2}`$, and $`\sum b\le G(1/2)-1`$. ∎

**Coverage.** For each interval of $`\Delta_\sigma`$ the program checks on the $`1/64`$ grid that the cells cover all pixels with $`S\ge S_0`$ and $`0\le\varphi\le101/64`$ that meet the domain of Lemma 9. A pixel with $`S\ge i/64`$ and $`\varphi\le j/64`$ is outside the domain if $`r^2-2(2+\cos(j/64))r+1\lt 0`$ at $`S=i/64`$. This is a convex function of $`r`$ that is negative at this $`r`$ and at $`r=1`$, so it is negative between them, and it decreases when $`\cos\varphi`$ grows. The same test disposes of the region beyond the largest $`S`$ of the cells. For $`S\le S_0`$ Lemma 10 gives $`Q\ge(1-\frac12e^{5S/2}(G(1/2)-1))/W`$. The right side decreases in $`S`$, because $`W`$ increases with $`r`$. In $`\varphi`$ it is bounded on each interval $`[k/64,(k+1)/64]`$ with the largest $`A_+`$ (right end) and the largest $`A_-`$ (left end). In $`x`$ the largest $`W`$ is at $`x_0`$, because $`u\lt 1`$ and $`u/v\lt 1`$ there. The value at $`S_0`$ exceeds $`t`$ in all cases (it is printed).

## 8. Proof of the theorems

*Theorem 1.* The first two functionals of `certificates.json` ($`L=15`$) satisfy (T) and (L) for all $`x\in[0.51811,0.51820]`$ and the spectrum (S). Lemma 4 with $`\varepsilon=0`$ gives the bounds on $`G(1/2)`$. $`W=2+4^{-x}`$ decreases with $`x`$. So the lower bound on $`Q`$ uses $`W(0.51811)`$ and the upper bound uses $`W(0.51820)`$.

*Theorem 2.* The next two functionals ($`L=15`$, $`E_c=18`$) satisfy (T), (M) and (L) at $`\rho=i(2-\sqrt3)`$. Lemma 7 with the bound of Theorem 1 gives $`\varepsilon\lt 3\cdot10^{-7}`$, which is included in the printed values. $`W=3`$ exactly.

*Theorem 3.* The cells of the tile `island` pass with $`t=0.682`$ and cover the domain for $`S\ge S_0`$. Lemma 10 covers the rest. The value at the tetrahedron is below $`0.68304`$ by Theorem 2. The minimum exists: $`Q`$ is continuous on the domain of Lemma 9, this domain is compact apart from $`r=0`$, and $`Q\to1`$ as $`r\to0`$.

*Theorems 4 and 5.* The other tiles use no assumption on scalars: the $`D`$ range for $`l=0`$ starts at $`1/2`$. For each tile the functional `upper` certifies the bound on $`G(1/2)`$ used in Lemmas 7 and 10. The cells and Lemma 10 give the bound $`t`$ of the tile. The program checks that the tiles with bound at least $`t`$ cover the interval of $`\Delta_\sigma`$ in the claim. At $`x=1/2`$ the bound also holds (there $`\sigma`$ is a free field and $`Q=1`$). ∎

## 9. Arithmetic

Numbers are pairs $`(m,\delta)`$ of doubles that stand for the interval $`[m-\delta,m+\delta]`$. For $`+,-,\times,/`$ the radius is the exact propagated radius plus $`2^{-53}|m|`$, multiplied by $`1+8\cdot2^{-53}`$ or more for the rounding of the radius itself, plus $`10^{-290}`$ for underflow. Sums and matrix products of length $`n`$ add $`1.01(n+2)2^{-53}\sum|a_i|`$ and $`1.01(n+3)2^{-53}\sum|a_i||b_i|`$, which hold for every order of summation and with or without fused operations. Tables with rational entries are computed exactly and then rounded with a radius. $`\sqrt2`$ and $`\sqrt3`$ are enclosed with 50 digits. $`\exp`$ uses the Taylor polynomial of degree 18 at $`|y|\le1/4`$ (remainder at most $`1.3\cdot4^{-19}/19!`$, since $`e^{1/4}\lt 1.3`$) and repeated squaring. $`\cos`$ and $`\sin`$ use Taylor polynomials at $`|y|\le1/2`$ (remainder below $`10^{-25}`$, because $`2^{-22}/22!\lt 3\cdot10^{-28}`$) and three doublings. A logarithm is a guess $`\ell`$ that is corrected by $`|\log(1+\eta)|\le|\eta|/(1-|\eta|)`$ with $`\eta=v/e^{\ell}-1`$. $`\pi/2`$ is the double $`1.5707963267948966`$ with radius $`7\cdot10^{-17}`$. The functionals are dyadic rationals with integer numerators below $`2^{53}`$, so they are exact doubles.

## 10. Remarks

1. *What is conditional.* Theorems 1 to 3 are statements about every theory with (H) and (S). For the critical 3D Ising model one also needs that its scaling limit is such a theory. The rectangle $`R`$ is the certified enclosure of PC-10886 issue #9800, which has its own spectrum assumptions. Its full interval run was not repeated in its review. The theorems do not use #9800, because $`R`$ is part of the hypothesis (S). Theorems 4 and 5 need neither.
2. *Sharpness.* arXiv:2612.29505 (Figure 10) quotes the uncertified numerical minimum $`0.6827`$ of $`Q`$ at $`z=e^{\pm i\pi/3}`$ for the 3D Ising model. It lies in the interval of Theorem 2. So $`0.68`$ in Theorem 4 cannot be raised by more than about $`0.003`$ if the Ising model satisfies (H) with this value.
   The uncertified form of Theorems 2 to 4 is known. arXiv:2107.01215 establishes numerically that every 3D CFT correlator with $`\Delta_\phi=0.518149`$ is at least the Ising correlator on the whole Euclidean section (eq. (1.4)), and at least the correlator with the largest scalar gap for $`\Delta_\phi\lesssim d/2`$ (eq. (1.3)). With the value $`0.6827`$ above this gives $`Q\ge0.6827`$ at that dimension, as a numerical statement. Theorem 4 for $`\Delta_\sigma\le0.5182`$ is a proved form of this with $`0.68`$, uniform over an interval of dimensions. Theorem 5 is in the same way a proved form of the numerical lower bound near dimension $`1/2`$.
3. *Analytic bound on the line.* arXiv:2012.10454, eq. (1.5), proves $`G(w)\ge1+(w/(1-w))^{2x}-w^{2x}`$ (in our normalisation) on the line $`z=\bar z=w`$ for every $`x`$. At $`w=1/2`$ this is $`2-4^{-x}`$, which is $`1.5123`$ (rounded) at $`x=0.518`$, so $`Q\geq 0.607`$ there. It is valid for all $`x`$ but only on the line. At the square Theorem 4 is stronger for $`x\le0.5405`$, and it covers all configurations. Near coinciding points on the line the analytic bound is the stronger one, because it tends to 1.
4. *Random currents.* On the lattice $`Q=1/(1+2p)`$, where $`p\in[0,1]`$ is a probability for certain curves (arXiv:1612.02436, eq. (8)). If the scaling limit of the critical Ising model satisfies (H) and (S), then in the limit $`0.2320\lt p\lt 0.2327`$ for the regular tetrahedron, $`0.2029\lt p\lt 0.2036`$ for the square, and $`p\lt 0.2332`$ for all configurations. Two recent papers that are not refereed (hexagonmath.org 2612.02172 and 2612.03251) report that this scaling limit exists and is a conformal field. They also report that the negative fourth cumulant is comparable to the smallest Wick product, uniformly over all four-site configurations, with an unspecified constant. The bounds here give explicit numbers.
5. *Large N.* arXiv:1612.02436 closes with the question "Can one find a lower bound on Q which approaches 1 in the large N limit?" Take one component of the O(N) vector as $`\sigma`$. Theorem 5 is then a bound that depends on its dimension only, and it applies to a given N only if that dimension is known to be below one of the thresholds of Theorem 5. We do not certify the dimension for any N. The limit itself is not proved here: we have finitely many intervals, and no proof that the infimum of $`Q`$ tends to 1 as $`\Delta_\sigma\to1/2`$. The numerical bounds of arXiv:2107.01215 (Section 5.1) at $`z=1/2`$ meet at the free value for $`\Delta_\sigma=1/2`$, which supports the limit there.

## 11. What stays open

- The targets of block N6 themselves (certified $`\lambda_{\sigma\sigma\epsilon}`$ and $`\lambda_{\epsilon\epsilon\epsilon}`$ intervals sharper than the accepted ones) are not touched.
- The exact place of the minimum of $`Q`$. We prove that the minimum is in an interval of length $`0.00104`$, not that it is at the tetrahedron.
- A universal positive lower bound with a certificate for all $`\Delta_\sigma\gt 0.5405`$, and a proof that the bound tends to 1 at $`\Delta_\sigma\to1/2`$.
- An upper bound on $`Q`$ off the two special configurations. Without a gap assumption $`Q`$ has no such bound here.
