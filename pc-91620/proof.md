# Linear instability of elliptic kites for 7/8 < e < 1, outside a thin set of shapes

## 1. Statement

**Shapes.** Put the two equal masses at $`(0,\pm1)`$ with mass 1 (this fixes the units). The inner axial mass $`m`$ sits at $`(x,0)`$ and the outer axial mass $`n`$ at $`(b,0)`$ with $`0\lt x\lt b`$. Write

```math
k=\sqrt3,\quad r=\sqrt{1+x^2},\quad h=\sqrt{1+b^2},\quad d=b-x .
```

**Lemma 1 (chart).** The strictly concave axisymmetric central configurations with positive masses are exactly the shapes $`b=k+t(x+r-k)`$ with $`0\lt x\lt \sqrt3`$ and $`0\lt t\lt 1`$. The masses are

```math
m=\frac{2bd^2(1/8-h^{-3})}{1-d^3/r^3},\qquad n=\frac{2xd^2(r^{-3}-1/8)}{1-d^3/h^3}
```

when $`x\neq1/\sqrt3`$. For $`x=1/\sqrt3`$ one has $`b=k`$, $`n=1`$ and $`m=t/(2k(1-t))`$.

*Proof.* The planar central configuration equations are equivalent to the Laura-Andoyer equations. For the pairs (inner, outer) and (wing, wing) they hold by symmetry. The pair (wing, inner) gives $`-2x(1/8-r^{-3})+nd(h^{-3}-d^{-3})=0`$. The pair (wing, outer) gives $`-2b(1/8-h^{-3})-md(r^{-3}-d^{-3})=0`$. These are the two mass formulas. Since $`0\lt x`$ we have $`d\lt b\lt h`$, so $`n\gt 0`$ exactly when $`r\lt 2`$, that is $`x\lt \sqrt3`$. The number $`m`$ is positive exactly when $`(b-k)(x+r-b)\gt 0`$, because $`h\gt 2`$ is the same as $`b\gt k`$ and $`d\lt r`$ is the same as $`b\lt x+r`$. So $`b`$ lies strictly between $`k`$ and $`x+r`$, in either order. This is $`b=k+t(x+r-k)`$ with $`0\lt t\lt 1`$. If $`b=k`$ then $`d=r`$ is forced by the second equation, so $`x+r=k`$ and $`x=1/\sqrt3`$. Then $`n=1`$ by the first equation and $`m\gt 0`$ is free. With $`\lambda`$ as in Section 2 the product $`m(1-t)`$ extends analytically through $`x=1/\sqrt3`$ (factor $`1/8-h^{-3}=(b-k)(b+k)(h^2+2h+4)/(8h^3(h+2))`$ and $`1-d^3/r^3=(r-d)(r^2+rd+d^2)/r^3`$ with $`b-k=t(x+r-k)`$ and $`r-d=(1-t)(x+r-k)`$), and its value there is $`t/(2k)`$. $`\square`$

The number $`t`$ is a shape parameter. The limit $`t\to1`$ is the limit in which the inner mass dominates.

Let $`\ell(x)`$ be the step function

| $`x`$ in | $`[0.25,0.45]`$ | $`[0.45,0.5]`$ | $`[0.5,0.63]`$ | $`[0.63,0.7]`$ | $`[0.7,1]`$ |
|---|---|---|---|---|---|
| $`\ell(x)`$ | 0.07 | 0.055 | 0.04 | 0.055 | 0.075 |

(at a common endpoint take the larger value). Let $`R`$ be the $`4\times4`$ shape stiffness of Section 2. Define the exceptional set

```math
\mathcal E=\{(x,t):\ \tfrac14\lt x\lt 1,\ \ 0.86\lt t\lt 1-\ell(x),\ \ \det R(x,t)\ge0,\ \ (x,t)\notin[0.5,0.65625]\times[0.86,0.92]\}.
```

**Theorem.** Let $`7/8\lt e\lt 1`$. For every strictly concave axisymmetric kite with positive masses whose shape $`(x,t)`$ is not in $`\mathcal E`$, the monodromy matrix of the full planar Newtonian variational equations along the homographic solution of eccentricity $`e`$ has a Floquet multiplier of modulus strictly greater than one.
The set $`\mathcal E`$ lies in $`0.414\le x\le0.768`$ and $`0.86\le t\le0.961`$. Its area is at most 0.0162, which is at most 0.0094 of the area $`\sqrt3`$ of the shape rectangle.

**Corollary.** Let the wing masses be 1. If the inner mass is outside $`[1.633,7.382]`$ or the outer mass is outside $`[0.849,1.065]`$, then the conclusion holds for every $`e\in(7/8,1)`$. Together with the result of Hu and Wu for $`0\le e\le7/8`$ these kites are spectrally unstable for every $`e\in[0,1)`$.

**What is not proved.** For shapes in $`\mathcal E`$ and eccentricities in the interval $`(7/8,e_H]`$ of Hu and Wu the question stays open. The theorem is a partial answer. Floating point evidence for $`\mathcal E`$ is described in the README and is not used here.

**Comparison.** Public issue #16105, posted on the same day and not used here, proves instability for all $`7/8\lt e\lt 1`$ if the inner mass is in $`[1/24,1/9]`$ or the outer mass is in $`(0,27/100]\cup[23/64,7/10]\cup[9/8,4/3]`$ (wing masses 1). These bands lie in the ranges of the corollary. Its two shape rectangles have $`t\le49/256`$ and lie in the main region below. Its explicit bounds for the trace and the spectral radius on these rectangles are not implied by our theorem.

**Method.** The proof has three parts.
(P1) If $`\det R\lt 0`$ there is a real multiplier greater than one for every $`e`$. This is a theorem of Hu and Wu.
(P2) A quadratic form that grows along the flow, checked by computer on the main rectangles $`[1/4,1]\times[0,0.86]`$ and $`[0.5,0.65625]\times[0.86,0.92]`$ for all $`e\in(7/8,1)`$ at once.
(P3) A trace formula and a comparison argument for $`1-\ell(x)\le t\lt 1`$.

For $`0\lt x\le1/4`$ and $`1\le x\lt \sqrt3`$ Proposition 7.1 of Hu and Wu (arXiv:2612.05960) gives $`\det R\lt 0`$, so (P1) applies. The rest of the text treats $`1/4\le x\le1`$.

## 2. The reduced equation

Let $`a=(a_i)`$ be the configuration, and identify the plane with $`\mathbb C`$. In the coordinates $`q_i=z(t)(a_i+\zeta_i)`$ with the true anomaly $`\theta`$ as time, the variational equations become

```math
\zeta''+2i\zeta'=\frac{1}{1+e\cos\theta}\,\mathcal R\zeta,\qquad \mathcal R=I+\lambda^{-1}DF(a),
```

where $`F_i(a)=\sum_j m_j(a_j-a_i)/|a_j-a_i|^3`$ and $`F(a)=-\lambda(a-c)`$ with the centre of mass $`c`$. The change of variables is linear, invertible and $`2\pi`$-periodic, so it does not change the multipliers. The formula holds for each homographic scale, so the unnormalized $`a`$ may be used with its $`\lambda`$. The vertical component of the equation of a wing gives $`\lambda=\frac14+mr^{-3}+nh^{-3}`$.

$`\mathcal R`$ preserves $`V=\mathbb C(1,1,1,1)+\mathbb Ca`$. On the translations $`\mathcal R=I`$. On $`\mathbb Ca`$ it is $`3`$ on $`a-c`$ and $`0`$ on $`i(a-c)`$. The solutions in $`V`$ are drifts of the centre of mass and variations of the Kepler orbit, and all their multipliers equal one. Hence a multiplier of modulus greater than one exists for the full 16-dimensional system exactly when it exists for the 8-dimensional system on the quotient $`\mathbb C^4/V`$.

On the quotient use the coordinates $`\zeta_{in}-\alpha-\beta x`$ and $`\zeta_{out}-\alpha-\beta b`$, where $`\alpha+\beta q`$ is the complex affine function equal to $`\zeta`$ at the two wings. With $`D=a_j-a_i`$ the derivative of the attraction is

```math
d\Big(\frac{D}{|D|^3}\Big)\delta=-|D|^{-3}\Big(\tfrac12\delta+\tfrac32\frac{D}{\bar D}\bar\delta\Big).
```

All coefficients are real in these coordinates. So the operator maps real parts to real parts by a matrix $`A`$ and imaginary parts to imaginary parts by a matrix $`B`$. With $`s=1`$ for $`A`$, $`s=-1`$ for $`B`$, $`c_s=\frac12+\frac32s`$, $`p_x=(x^2-1)/r^2`$, $`p_b=(b^2-1)/h^2`$ one finds

```math
\begin{aligned}
R_{00}&=1+\lambda^{-1}\big[nd^{-3}c_s+(1+3sp_x)r^{-3}+mr^{-3}(\tfrac12+\tfrac32sp_x-3sx^2/r^2)\big],\\
R_{01}&=\lambda^{-1}n\big[h^{-3}(\tfrac12+\tfrac32sp_b-3sbx/h^2)-d^{-3}c_s\big],\\
R_{10}&=\lambda^{-1}m\big[r^{-3}(\tfrac12+\tfrac32sp_x-3sxb/r^2)-d^{-3}c_s\big],\\
R_{11}&=1+\lambda^{-1}\big[md^{-3}c_s+(1+3sp_b)h^{-3}+nh^{-3}(\tfrac12+\tfrac32sp_b-3sb^2/h^2)\big].
\end{aligned}
```

(The terms with $`c_s`$ come from the pair inner-outer, the terms $`1+3sp`$ from the attraction by the wings, and the last terms from the acceleration of the wings, which enters through $`\alpha`$ and $`\beta`$.) With $`y=(u,v)\in\mathbb R^2\times\mathbb R^2`$, $`J(u,v)=(-v,u)`$ and $`R=\mathrm{diag}(A,B)`$ the reduced equation is

```math
y''+2Jy'=\frac{Ry}{1+e\cos\theta}.\tag{1}
```

The program multiplies numerator and denominator by $`1-t`$, so $`R`$ is analytic up to $`t=1`$ (part 1 of `verify.py`).

**Symmetries.** (a) $`\operatorname{tr}J=0`$, so the monodromy $`M`$ of (1) has determinant one. (b) If $`y(\theta)`$ solves (1) then $`\mathrm{diag}(1,-1)y(-\theta)`$ solves (1). So the set of multipliers is closed under $`\mu\mapsto1/\mu`$ and $`\operatorname{tr}M=\operatorname{tr}M^{-1}`$. (c) $`A`$ and $`B`$ are symmetric for one common inner product, because $`\mathcal R`$ is self-adjoint for the mass metric, which is the real part of a Hermitian form with real coefficients on the orthogonal complement of $`V`$.

By (a), if not all multipliers have modulus one, then one of them has modulus greater than one.

**Part P1.** Hu and Wu, arXiv:2611.40162, Theorem A: if $`R`$ is nonsingular and $`0\le e\lt 1`$, the parity of the number of real multipliers greater than one is given by the sign of $`\det R`$. In particular $`\det R\lt 0`$ gives a real multiplier greater than one for every $`e\in[0,1)`$.

## 3. Regular form of the equation

Put $`q=1+e\cos\theta`$, $`r=\sqrt q`$, $`d\theta=r\,d\tau`$, $`h=-e\sin\theta/r`$ (from here on $`r,h`$ are these functions, not the distances of Section 1), $`y=\sqrt r\,Y`$ and $`p=Y'+rJY`$, where the prime now means $`d/d\tau`$.

**Lemma 2.** With $`X=(Y,p)`$,

```math
X'=LX,\quad L=\begin{pmatrix}-rJ&I\\R+c_0I&-rJ\end{pmatrix},\quad c_0=\tfrac{3h^2}{16}-\tfrac14-\tfrac{3r^2}{4},\qquad r'=\tfrac{rh}2,\quad h'=1-r^2-\tfrac{h^2}2 .
```

The function $`F=r^2(2-r^2-h^2)`$ is constant and equal to $`1-e^2`$. Also $`\operatorname{tr}L=0`$. The monodromy of $`X`$ over one period of $`(r,h)`$ is conjugate to $`M`$.

*Proof.* $`dr/d\theta=-e\sin\theta/(2r)=h/2`$, so $`r'=rh/2`$. Next $`h'=r\,\frac{d}{d\theta}(-e\sin\theta/r)=-e\cos\theta+e\sin\theta\,h/(2r)=1-r^2-h^2/2`$. Further $`F=2q-q^2-e^2\sin^2\theta=1-(q-1)^2-e^2\sin^2\theta=1-e^2`$. From $`(\sqrt r)'=\sqrt r\,h/4`$ we get $`y_\theta=r^{-1/2}(Y'+hY/4)`$ and $`y_{\theta\theta}=r^{-3/2}(Y''+(h'/4-h^2/16)Y)`$. So (1) becomes $`Y''+2rJY'+\frac{rh}2JY+(\frac{1-r^2}4-\frac{3h^2}{16})Y=RY`$. With $`p=Y'+rJY`$ and $`p'=Y''+\frac{rh}2JY+rJY'`$ this gives $`p'=(R-\frac{1-r^2}4+\frac{3h^2}{16})Y-rJY'`$, and $`-rJY'=-rJp-r^2Y`$. The last claim holds because $`X`$ is a periodic invertible linear function of $`(y,y_\theta)`$. $`\square`$

The condition $`7/8\lt e\lt 1`$ is $`0\lt F\lt 15/64`$. The equation has no singularity at $`F=0`$ in the half plane $`r\ge0`$. This is what makes a check uniform up to $`e=1`$ possible.

**Polar angle.** Write $`r=0.7+\rho\cos\varphi`$, $`h=-\rho\sin\varphi`$.

**Lemma 3.** For $`0\lt c\lt 0.73`$ each ray from $`(0.7,0)`$ meets the curve $`\{F=c\}`$ in $`\{r\gt 0,\ 2-r^2-h^2\gt 0\}`$ exactly once.
*Proof.* There $`\log F=2\log r+\log(2-r^2-h^2)`$ is a sum of two concave functions (the logarithm of a positive concave function is concave). So $`\{F\ge c\}`$ is convex. It is compact, and $`F(0.7,0)=0.49\cdot1.51=0.7399\gt c`$, so the centre is an interior point. $`\square`$

Hence $`\varphi`$ and $`u=F^{1/3}`$ are coordinates on the region filled by the orbits, and $`\varphi'=\big(-(1-r^2-h^2/2)\cos\varphi-\frac{rh}2\sin\varphi\big)/\rho`$.

## 4. Part P2: the growing form

**Proposition 4.** Let $`\mathcal B`$ be a box in the $`(x,t)`$ plane and $`I\subset(0,\infty)`$ an interval of values of $`F`$. Let $`\hat Q(\varphi,x,t,F)`$ be a symmetric $`8\times8`$ matrix, continuous, $`2\pi`$-periodic and piecewise $`C^1`$ in $`\varphi`$, and let $`\lambda(\varphi)`$ be continuous. Suppose that along every orbit with $`F\in I`$ and for every $`(x,t)\in\mathcal B`$

```math
W=\varphi'\,\partial_\varphi\hat Q+L^T\hat Q+\hat QL+2\lambda\hat Q\succ0,\tag{2}
```

and that $`\hat Q(0,x_*,t_*,F_*)`$ is indefinite at one point. Then for all $`(x,t)\in\mathcal B`$ and $`F\in I`$ the matrix $`M`$ has a multiplier of modulus greater than one.

*Proof.* Fix the parameters. Let $`\Lambda=\oint\lambda\,d\tau`$, $`N=e^\Lambda M`$ (monodromy from $`\varphi=0`$) and $`Q_0=\hat Q(0)`$. By (2) the function $`e^{2\int\lambda}X^T\hat QX`$ increases strictly, so $`D:=N^TQ_0N-Q_0\succ0`$.
If $`Nz=\mu z`$ with $`|\mu|=1`$ then $`z^*Dz=(|\mu|^2-1)z^*Q_0z=0`$, a contradiction. So $`N`$ has no eigenvalue of modulus one. Let $`E_s,E_u`$ be the stable and unstable subspaces of $`N`$. For $`0\ne z\in E_s`$, summation gives $`z^TQ_0z=-\sum_{j\ge0}(N^jz)^TD(N^jz)\lt 0`$. For $`0\ne z\in E_u`$, summation over negative powers gives $`z^TQ_0z=\sum_{j\ge1}(N^{-j}z)^TD(N^{-j}z)\gt 0`$. Since $`\dim E_s+\dim E_u=8`$, the form $`Q_0`$ is nonsingular with inertia $`(\dim E_u,\dim E_s)`$.
This holds for all parameters in the connected set $`\mathcal B\times I`$, and $`Q_0`$ is continuous, so the inertia is constant. It is indefinite at one point, hence everywhere, and both $`E_s`$ and $`E_u`$ are nonzero for all parameters.
If all multipliers of $`M`$ had modulus one, all eigenvalues of $`N`$ would have modulus $`e^\Lambda`$. Then $`E_s=0`$ or $`E_u=0`$ or $`N`$ would have eigenvalues of modulus one. All three are excluded. So not all multipliers have modulus one, and by symmetry (a) one is larger than one. $`\square`$

**How (2) is checked.** The levels $`0\lt u=F^{1/3}\le0.6167`$ are divided into the seven rings with end points $`0,0.01,0.025,0.06,0.14,0.28,0.43,0.6167`$. Note $`0.6167^3\gt 15/64`$. For each ring the angle is divided into cells. For each box of the certificate the program builds $`\hat Q`$ by a floating point recipe (approximate Lyapunov equations in the frames of an approximate invariant splitting). Nothing about this recipe has to be trusted. The result is a set of explicit floating point numbers that define $`\hat Q`$ exactly: in each cell $`\hat Q`$ is the cubic Hermite polynomial in $`\varphi`$ with values and slopes at the nodes that are quadratic polynomials in the box coordinates $`(\xi,\tau)\in[-1,1]^2`$ and quadratic polynomials in the ring coordinate $`z\in[-1,1]`$ (constant in $`z`$ for the innermost ring). The certificate stores the boxes, the parameters of the recipe and the bisection trees, but not these numbers. They are generated again in each run. With another linear algebra library the last digits can differ. This does not affect the logic, because (2) is checked for the numbers of the current run, whatever they are. A stored tree can then be too coarse for a box. The program bisects such a box further, and the claim fails if this does not succeed. So a different library can cause a failure but never a wrong pass. Neighbouring cells use the same node data, so $`\hat Q`$ is continuous. $`\lambda`$ is piecewise linear in $`\varphi`$. On an orbit $`z`$ is constant, so no derivative in $`z`$ occurs in (2).

*Enclosures.* In each cell the scalars $`\varphi'`$, $`r`$ and $`c_0`$ are replaced by polynomials in the cell variable $`\sigma`$ and in $`z`$ with error bounds valid for the whole cell. The bounds are obtained in interval arithmetic: for a polynomial approximation of the primary variable ($`r`$ on the left part, $`2-r^2-h^2`$ on the right part) the sign of $`F-u^3`$ is checked at a distance $`\pm\eta`$. By Lemma 3 the true point lies between, and mean value forms bound the errors. In the innermost ring the primary variable is divided by its value on the outer edge and the resulting coordinate runs over $`[0,1]`$, which includes the limit $`F\to0`$. The matrix $`R`$ is replaced by a cubic polynomial in $`(\xi,\tau)`$ with entrywise error bounds from an interval mean value form on a $`16\times16`$ grid.

*Leaf test.* The cell times $`[-1,1]^3`$ (variables $`z,\xi,\tau`$) is bisected by a stored binary tree. On each leaf $`W`$ is a polynomial with matrix coefficients plus the error terms. Let $`T`$ be the floating point matrix with $`T^TW_cT\approx I`$, where $`W_c`$ is the value at the centre. The program expands $`T^TWT`$ in Chebyshev polynomials of the leaf variables, keeps the constant and the four linear terms as an affine matrix function, and sums the Frobenius norms of all other coefficients, of the error terms and of the rounding allowance into a number $`\epsilon`$. Chebyshev polynomials are bounded by one, so (2) holds on the leaf if the affine part is $`\succ\epsilon I`$ on the cube. The smallest eigenvalue is a concave function of the matrix, so it is enough to test the 16 corners. This is done by Cholesky factorization of the corner matrices minus $`\epsilon I`$ (function `items2`). Since $`T`$ is only used as a congruence, positivity of $`T^TWT`$ gives positivity of $`W`$ ($`T`$ is then invertible, because $`T^TWT`$ is).

*Indefiniteness* is checked at the centre of the box, at $`\varphi=0`$, by two Rayleigh quotients with a rounding margin.

**Rounding allowance.** Let $`u_0=2^{-53}`$. Each entry of a coefficient of $`T^TWT`$ is computed as a sum of products along at most 2000 additions and multiplications in total. (The inner dimensions are at most 8 for the matrix products, at most 60 for the sums over basis functions and at most 54 for the change to the Chebyshev basis, whose rows have absolute sums one.) By the standard error analysis the total error is at most $`2000u_0(1+10^{-9})`$ times the same expression with absolute values, and this is at most $`\|T\|_F^2B`$ times a factor 8 for the passage from entries to norms, where the program computes

```math
B=\Big(\sum\|\hat Q_{coef}\|_F\Big)\big(a_D g_0+2a_H(4g_1+4g_2+3+|R|+|\lambda|)\big),
```

with $`a_D,a_H`$ the absolute sums of the Hermite coefficients, $`g_i`$ those of the scalar polynomials, and $`4\ge\|\mathrm{diag}(J,J)\|_F`$, $`3\gt 2=\|E\|_F`$ for the matrix $`E`$ with one identity block. The basic allowance is $`8\cdot10^{-12}\|T\|_F^2B`$. This exceeds $`8\cdot2000u_0\|T\|_F^2B\approx1.8\cdot10^{-12}\|T\|_F^2B`$ by a factor above four. The remainder also covers the backward error of the $`8\times8`$ Cholesky factorization, which is at most $`8\cdot10u_0`$ times the largest diagonal entry, and this entry is at most $`\|T\|_F^2B`$. The program requires each leaf to pass with ten times the basic allowance, so the bound would still hold with more than $`80000`$ operations in place of $`2000`$. Another $`10^{-11}`$ is added for the summation of $`\epsilon`$. This leaf test is floating point arithmetic with an a priori error bound. It is not interval arithmetic. The program prints how many leaves pass even with $`1000`$ times the basic allowance and the smallest factor that the other leaves tolerate.

**Result of the check.** All boxes pass (claim 2). For each ring the boxes, together with boxes on which $`\det A\det B\lt 0`$ is certified in interval arithmetic, cover both main rectangles (claim 3). The covering is checked with integers. So for every $`e\in(7/8,1)`$ every shape in the main rectangles with $`0\lt t\lt 1`$ is unstable, by Proposition 4 or by P1. Every box is enlarged by $`10^{-13}`$ on all sides before the check, so rounding of the box coordinates is harmless.

## 5. Part P3: shapes with t close to 1

Let $`l=1-t`$. We show $`\operatorname{tr}M\gt 8`$ for $`0\lt l\le\ell(x)`$ wherever $`\det R\ge0`$, which gives a multiplier of modulus greater than one, since eight numbers of modulus at most one have a sum of modulus at most 8.

### 5.1 A Fuchsian equation and a trace formula

Let $`s_e=\sqrt{1-e^2}`$, $`p=(1-s_e)/(1+s_e)`$ and $`y=-e^{i\theta}/\sqrt p`$ (now $`y`$ is a complex variable). Then $`e=2\sqrt p/(1+p)`$ and

```math
\frac1{1+e\cos\theta}=-k(y),\qquad k(y)=\frac{(1+p)y}{(1-y)(1-py)}=\sum_{j\ge1}(1+p)(1+p+\dots+p^{j-1})y^j .
```

For $`7/8\lt e\lt 1`$ one has $`s_e\lt 0.4842`$, so $`0.3475\lt p\lt 1`$. With $`D=y\,d/dy`$, $`v=i\tilde v`$ and $`Z(u,\tilde v)=(\tilde v,u)`$ equation (1) becomes $`D^2Y-2ZDY=kRY`$, $`Z^2=I`$. As a first order system for $`\Psi=(Y,DY)`$

```math
D\Psi=(A_o+kS)\Psi,\qquad A_o=\begin{pmatrix}0&I\\0&2Z\end{pmatrix},\quad S=\begin{pmatrix}0&0\\R&0\end{pmatrix}.
```

$`A_o`$ is diagonalizable with eigenvalues $`0,2,-2`$ of multiplicity $`4,2,2`$.

**Lemma 5.** There are an analytic $`P(y)`$ on $`|y|\lt 1`$ with $`P(0)=I`$ and matrices $`N_2,N_4`$ with $`[A_o,N_j]=jN_j`$ such that $`\Phi=P\,y^{A_o}y^{N}`$, $`N=N_2+N_4`$, is a fundamental matrix. $`N^3=0`$. The function $`\mathcal L=\Phi N\Phi^{-1}=P(y^2N_2+y^4N_4)P^{-1}`$ is analytic in $`|y|\lt 1`$, $`\mathcal L^3=0`$, and $`D\mathcal L=[A_o+kS,\mathcal L]`$.
*Proof.* Insert the ansatz. The coefficient of $`y^j`$ on the block between the eigenspaces of $`A_o`$ for $`\alpha`$ and $`\beta`$ gives $`(j-\alpha+\beta)P_j^{\alpha\beta}=r_j^{\alpha\beta}`$ with known right side. The factor vanishes only for $`\alpha-\beta=j\in\{2,4\}`$, and there $`N_j^{\alpha\beta}=r_j^{\alpha\beta}`$ is chosen. $`N_2`$ raises the eigenvalue by 2 and $`N_4`$ by 4, so products of three factors vanish. $`y^{A_o}N_jy^{-A_o}=y^jN_j`$ gives the formula for $`\mathcal L`$. The differential equation follows from $`D\Phi=(A_o+kS)\Phi`$. Convergence is the standard theorem on regular singular points. $`\square`$

**Proposition 6.** Let $`\kappa=(1+p)/(1-p)`$ and let $`a(y)`$ be the upper right $`4\times4`$ block of $`\mathcal L(y)`$. Then

```math
\operatorname{tr}M=8+4\pi^2\kappa\lim_{y\to1^-}\operatorname{tr}(R\,a(y)).
```

*Proof.* When $`\theta`$ runs over $`[0,2\pi]`$, $`y`$ runs once around the circle of radius $`1/\sqrt p`$. It encloses $`0`$ and $`1`$ but not $`1/p`$. So $`M`$ is conjugate to $`M_0M_1`$ with the loops around 0 and 1 from a base point $`y\in(0,1)`$. Since $`e^{2\pi iA_o}=I`$, $`M_0=\Phi e^{2\pi iN}\Phi^{-1}=\exp(2\pi i\mathcal L(y))=I+2\pi i\mathcal L-2\pi^2\mathcal L^2`$. At $`y=1`$ the residue of $`(A_o+kS)/y`$ is $`-\kappa S`$ with $`S^2=0`$. So there is a solution $`G(y)(y-1)^{-\kappa S}`$ with $`G`$ analytic at 1 and $`G(1)=I`$, and $`M_1=I+\nu(y)`$ with $`\nu=-2\pi i\kappa GSG^{-1}`$, $`\nu^2=0`$. As $`\mathcal L`$ and $`\nu`$ are nilpotent, their traces and that of $`\mathcal L^2`$ vanish and

```math
\operatorname{tr}M=8+2\pi i\operatorname{tr}(\mathcal L\nu)-2\pi^2\operatorname{tr}(\mathcal L^2\nu),\qquad \operatorname{tr}M^{-1}=\operatorname{tr}\big((I-\nu)e^{-2\pi i\mathcal L}\big)=8+2\pi i\operatorname{tr}(\mathcal L\nu)+2\pi^2\operatorname{tr}(\mathcal L^2\nu).
```

By symmetry (b) the last terms vanish. So $`\operatorname{tr}M=8+2\pi i\operatorname{tr}(\mathcal L\nu)`$ for each $`y\in(0,1)`$. For $`y\to1`$ the entries of $`\mathcal L`$ grow at most like $`\log^2(1-y)`$, since $`\mathcal L=\Phi N\Phi^{-1}`$ and $`\Phi`$ is $`G(y)(y-1)^{-\kappa S}`$ times a constant matrix. And $`\nu(y)=-2\pi i\kappa S+O(1-y)`$. So the limit of $`-2\pi i\kappa\operatorname{tr}(\mathcal LS)=-2\pi i\kappa\operatorname{tr}(aR)`$ exists and equals that of $`\operatorname{tr}(\mathcal L\nu)`$. $`\square`$

It remains to show $`\lim\operatorname{tr}(Ra)\gt 0`$.

### 5.2 Coordinates

By symmetry (c) choose a common orthonormal frame in which $`A,B`$ are symmetric. Let $`a_1\gt a_2`$ be the eigenvalues of $`A`$ with unit eigenvectors $`e_1,e_2`$ and $`b_1\lt b_2`$ those of $`B`$ with $`f_1,f_2`$. At $`l=0`$ one computes from the formulas of Section 2, with $`d=r`$ and $`n(1-t)=0`$,

```math
A|_{l=0}=\begin{pmatrix}0&0\\ \alpha&3\end{pmatrix},\qquad B|_{l=0}=\begin{pmatrix}3&0\\-\alpha&0\end{pmatrix},\qquad\alpha=-3b/r .\tag{3}
```

So $`a_1,b_2=3+O(l)`$ and $`a_2,b_1=O(l)`$. Signs of the vectors can be chosen such that the matrix $`(e_i\cdot f_j)`$ is 
```math
\begin{pmatrix}c&s\\s&-c\end{pmatrix}
```
 with $`s\ge0`$. From $`\operatorname{tr}AB=\sum a_ib_j(e_i\cdot f_j)^2`$,

```math
s^2=\frac{\operatorname{tr}AB-a_1b_1-a_2b_2}{(a_1-a_2)(b_2-b_1)} .
```

The numerator is $`O(l^2)`$. Indeed $`\operatorname{tr}AB-\det A-\det B`$ vanishes at $`l=0`$ by (3). Its first derivative is $`\operatorname{tr}(A'B)+\operatorname{tr}(AB')-(\det A)'-(\det B)'`$. With (3) this equals $`(3A'_{00}-\alpha A'_{01})+(\alpha B'_{01}+3B'_{11})-(3A'_{00}-\alpha A'_{01})-(3B'_{11}+\alpha B'_{01})=0`$. And $`\det A+\det B-a_1b_1-a_2b_2=(a_1-b_2)(a_2-b_1)=O(l^2)`$. So $`s=l\,\sigma`$ with $`\sigma`$ bounded, and the program encloses $`\sigma^2`$ and checks that it is positive. The program computes with functions of the form $`f_0+lf_1+l^2f_2`$ and exact values $`f_0`$, so all quantities that vanish at $`l=0`$ are divided by $`l`$ without loss.

Write $`u=\sum u_ie_i`$, $`\tilde v=\sum v_if_i`$ and use $`w_1=(u_1+v_1)/\sqrt2`$, $`\bar w_1=(u_1-v_1)/\sqrt2`$, $`w_2=(v_2-u_2)/\sqrt2`$, $`\bar w_2=(v_2+u_2)/\sqrt2`$. In the order $`(w_1,\bar w_1,w_2,\bar w_2)`$ the matrix $`R`$ becomes $`H=\mathrm{diag}(H_1,H_2)`$ with

```math
H_1=\tfrac12\begin{pmatrix}a_1+b_1&a_1-b_1\\a_1-b_1&a_1+b_1\end{pmatrix},\quad H_2=\tfrac12\begin{pmatrix}b_2+a_2&b_2-a_2\\b_2-a_2&b_2+a_2\end{pmatrix},\quad Z=\begin{pmatrix}c&0&0&s\\0&-c&s&0\\0&s&c&0\\s&0&0&-c\end{pmatrix}.
```

We call the first two coordinates copy 1 and the last two copy 2. Put 
```math
G_o=\begin{pmatrix}-2Z&I\\-I&0\end{pmatrix}
```
 and 
```math
\mathcal T=\mathcal LG_o^{-1}=\begin{pmatrix}a&b\\c&d\end{pmatrix}
```
 (blocks, not to be confused with earlier letters). Then $`a=\mathcal L_{12}`$, $`b=-\mathcal L_{11}-2aZ`$, $`c=\mathcal L_{22}`$, $`d=-\mathcal L_{21}-2cZ`$, and $`D\mathcal L=[A_o+kS,\mathcal L]`$ becomes

```math
\begin{aligned}Da&=b+c,& Db&=d-2bZ+k\,aH,\\ Dc&=2Zc+d+k\,Ha,& Dd&=2Zd-2dZ+k(Hb+cH).\end{aligned}\tag{4}
```

### 5.3 The series up to $`y_0`$

**Lemma 7.** At $`l=0`$, $`N_2=N_4=0`$ for all $`p`$. So $`\mathcal T=l\,X`$ with $`X`$ bounded as $`l\to0`$.
*Proof.* At $`l=0`$ the matrices are constant with rational entries ($`a_1=b_2=3`$, $`a_2=b_1=0`$, $`s=0`$, $`c=1`$). $`N_2`$ and $`N_4`$ are polynomials in $`p`$ of degree at most 4, because $`k_j`$ has degree $`j`$ in $`p`$ and $`N_j`$ is a sum of products $`k_{j_1}\cdots k_{j_m}`$ with $`\sum j_i=j`$. Claim 1 evaluates them in exact rational arithmetic at seven values of $`p`$ and finds zero. $`\mathcal L`$ is linear in $`(N_2,N_4)`$. $`\square`$

The coefficients of $`X=\sum_{j\ge2}T_jy^j`$ for $`j=2,3,4`$ are computed from $`\mathcal L_2=N_2`$, $`\mathcal L_3=[P_1,N_2]`$, $`\mathcal L_4=P_2N_2+N_4-\mathcal L_3P_1-N_2P_2`$. For $`j\ge5`$ equation (4) gives, with $`V_j=\sum_{i\le j}T_i`$, $`W_j=pW_{j-1}+V_j`$ (so that $`(1+p)W_{j-1}`$ is the coefficient of $`y^j`$ in $`kX`$),

```math
\begin{aligned}d_j&=(j-2\,\mathrm{ad}_Z)^{-1}(1+p)(HW^b_{j-1}+W^c_{j-1}H),\\ b_j&=\big(d_j+(1+p)W^a_{j-1}H\big)(j-2Z)/(j^2-4),\\ c_j&=(j+2Z)\big(d_j+(1+p)HW^a_{j-1}\big)/(j^2-4),\qquad a_j=(b_j+c_j)/j .\end{aligned}
```

Here $`Z^2=I`$ was used, and $`\mathrm{ad}_Z^3=4\,\mathrm{ad}_Z`$ gives $`(j-2\mathrm{ad}_Z)^{-1}=\frac1j+\frac{2\,\mathrm{ad}_Z}{j^2-16}+\frac{4\,\mathrm{ad}_Z^2}{j(j^2-16)}`$.

**Lemma 8 (tail).** Let $`q\gt 1`$, $`qy_0\lt 1`$, let $`\hbar`$ bound the absolute row sums of $`H`$, $`z=c+s`$, $`\omega=q/(q-1)^2`$, $`j_0=N+1`$, $`\vartheta=j_0/2`$ and

```math
\vartheta_d=2(1+p)\hbar\omega\vartheta\Big(\frac1{j_0}+\frac{4z}{j_0^2-16}+\frac{8(1+z^2)}{j_0(j_0^2-16)}\Big).
```

Suppose $`(\vartheta_d+(1+p)\hbar\omega)(j_0+2z)/(j_0^2-4)\le\vartheta`$. If the largest entries satisfy $`|a_j|\le\mathcal Mq^j`$, $`|b_j|,|c_j|\le\vartheta\mathcal Mq^j`$, $`|d_j|\le\vartheta_d\mathcal Mq^j`$ for $`2\le j\le N`$, then these bounds hold for all $`j`$. The tail of the series at $`y_0`$ is at most $`\mathcal M(qy_0)^{N+1}/(1-qy_0)`$ times $`1,\vartheta,\vartheta,\vartheta_d`$.
*Proof.* If $`|T_i|\le wq^i`$ for $`i\lt j`$ then $`|V_i|\le wq^{i+1}/(q-1)`$ and, since $`p\le1`$, $`|W_{j-1}|\le\sum_{i\lt j}|V_i|\le wq^{j}\,q/(q-1)^2=w\omega q^j`$. The row sums of $`Z`$ are at most $`z`$, so $`\mathrm{ad}_Z`$ enlarges the largest entry at most by $`2z`$, and $`\mathrm{ad}_Z^2X=2X-2ZXZ`$ by at most $`2(1+z^2)`$. Insert this in the recursion. All factors decrease in $`j`$, so it is enough to have the inequalities at $`j_0`$. For $`a_j`$ we get $`2\vartheta/j\le1`$. $`\square`$

The program takes $`q=y_0^{-0.35}`$ and evaluates the recursion with Taylor models of degree at most 4 in the box variables $`(x,l,p)`$ with rigorous remainders. The values of $`y_0`$ and $`N`$ depend on the box. They are 0.922, 0.937, 0.952, 0.968 and 0.974 with $`N`$ between 239 and 900.

### 5.4 From $`y_0`$ to 1

One copy is called dominant and gets the index $`D`$, the other gets $`S`$. Blocks of a $`4\times4`$ matrix are compared entry by entry after identifying $`(w_1,\bar w_1)`$ with $`(w_2,\bar w_2)`$. For an index $`i`$ let $`\bar i`$ be the other index of the same copy.

**Lemma 9 (dominance).** For $`0\lt l\le0.08`$: if $`0.3\le x\le1/\sqrt3`$ then $`H_2\ge H_1`$ entry by entry. If $`1/\sqrt3\le x\le0.9`$ then $`H_1\ge H_2`$.
*Proof.* $`H_2\ge H_1`$ means $`(b_2-b_1)\ge(a_1-a_2)`$ and $`b_1+b_2\ge a_1+a_2`$, that is $`\operatorname{disc}B\ge\operatorname{disc}A`$ and $`\operatorname{tr}B\ge\operatorname{tr}A`$. At $`x=1/\sqrt3`$ both are equalities. Here the three outer masses are equal and form an equilateral triangle with the inner mass at the centre. The rotation by $`120`$ degrees together with the cyclic permutation acts on the quotient by a complex linear map $`\mathcal W`$ that commutes with the operator. Its eigenvalues there are $`\omega_3`$ and $`\omega_3^2`$, with $`\omega_3=e^{2\pi i/3}`$ (on $`\mathbb C^4`$ they are $`1,\omega_3,\omega_3,\omega_3^2`$, and $`\mathbb C(1,1,1,1)`$, $`\mathbb Ca`$ carry $`\omega_3`$ and $`1`$). The reflection in the axis acts as complex conjugation and conjugates $`\mathcal W`$ to $`\mathcal W^{-1}`$, so $`\overline{\mathcal W}=\mathcal W^{-1}`$ and the eigenvectors $`v_1,v_2`$ can be taken real. Write the operator as $`\zeta\mapsto P\zeta+Q\bar\zeta`$, with $`A=P+Q`$, $`B=P-Q`$. Then $`P\mathcal W=\mathcal WP`$ and $`Q\mathcal W^{-1}=\mathcal WQ`$. So $`P`$ is diagonal in the basis $`v_1,v_2`$ and $`Q`$ maps $`v_1`$ to a multiple of $`v_2`$ and $`v_2`$ to a multiple of $`v_1`$. Hence $`A`$ and $`B`$ have the same trace and determinant.
Away from $`1/\sqrt3`$ claim 1 bounds $`(\operatorname{tr}B-\operatorname{tr}A)/l`$ and $`(\operatorname{disc}B-\operatorname{disc}A)/l`$ from below by $`0.44`$ for $`x\in[0.3,1/\sqrt3-0.01]`$ and their negatives by $`0.44`$ for $`x\in[1/\sqrt3+0.01,0.9]`$. In the remaining zone their $`x`$-derivatives are below $`-43`$. $`\square`$

**Lemma 10 (propagation).** Let $`0\lt l`$, $`s\gt 0`$, $`H_D\ge H_S\gt 0`$ entry by entry. Suppose that at $`y_0`$, for each $`X\in\{a,b,c,d\}`$,

```math
X_{DD}\gt 0,\quad |X_{DS}|,|X_{SD}|\lt \phi_0X_{DD},\quad -\psi_0X_{DD}\lt X_{SS}\lt \Gamma_0X_{DD},
```

that the ratios of the two entries in each row of $`b_{DD},d_{DD}`$ and $`H_D`$ and in each column of $`c_{DD},d_{DD}`$ and $`H_D`$ are less than $`\zeta_0`$, and that numbers $`\bar\phi,\bar\psi,\bar\Gamma,\bar\zeta`$ satisfy, with $`\kappa_1=4+8s\bar\phi\bar\zeta`$ and $`I=\zeta_0(y_0^{-\kappa_1}-1)/\kappa_1`$,

```math
\begin{aligned}&\phi_0+2sI(1+\max(\bar\Gamma,\bar\psi)+2\bar\phi^2)\lt \bar\phi,\quad \psi_0+4s\bar\phi I(1+\bar\psi)\lt \bar\psi\lt 1,\\&\Gamma_0+4s\bar\phi I(1+\bar\Gamma)\lt \bar\Gamma,\quad \zeta_0y_0^{-\kappa_1}\lt \bar\zeta .\end{aligned}
```

Then $`\lim_{y\to1}\operatorname{tr}(Ha)\ge(1-\bar\psi)\operatorname{tr}(H_Da_{DD}(y_0))\gt 0`$.

*Proof.* Put $`\zeta(y)=\zeta_0(y/y_0)^{\kappa_1}`$ and let $`\phi,\psi,\Gamma`$ be the functions with the values $`\phi_0,\psi_0,\Gamma_0`$ at $`y_0`$ and

```math
D\phi=2s\zeta(1+\max(\bar\Gamma,\bar\psi)+2\bar\phi^2),\quad D\psi=4s\bar\phi\zeta(1+\bar\psi),\quad D\Gamma=4s\bar\phi\zeta(1+\bar\Gamma).
```

As $`\int_{y_0}^1\zeta\,dy/y=I`$, they stay below the barred numbers on $`[y_0,1]`$, and $`1\le\zeta\lt \bar\zeta`$. Claim: on $`[y_0,1)`$ the strict inequalities of the hypothesis hold with $`\phi_0,\psi_0,\Gamma_0,\zeta_0`$ replaced by $`\phi,\psi,\Gamma,\zeta`$. Suppose not and let $`y_1`$ be the first point where one of them becomes an equality. At $`y_1`$ all hold in the weak form. We show that the difference in question has a positive derivative at $`y_1`$, or in the case of $`X_{DD}`$ that it cannot vanish. This is a contradiction.

Entries of (4). Let $`z_i=\pm1`$ be the sign of the diagonal entry of $`Z`$ divided by $`c`$, and $`i^*`$ the index with $`Z_{ii^*}=s`$. It belongs to the other copy and is identified with $`\bar i`$. Then

```math
\begin{aligned}Db_{ij}&=d_{ij}-2cz_jb_{ij}-2sb_{ij^*}+k(aH)_{ij},\quad Dc_{ij}=2cz_ic_{ij}+2sc_{i^*j}+d_{ij}+k(Ha)_{ij},\\ Dd_{ij}&=2c(z_i-z_j)d_{ij}+2s(d_{i^*j}-d_{ij^*})+k(Hb+cH)_{ij}.\end{aligned}
```

*Positivity.* For $`i,j\in D`$ we have $`|b_{ij^*}|\le\phi b_{i\bar j}\le\phi\zeta b_{ij}`$, and $`d_{DD},a_{DD}H_D\ge0`$. So $`Db_{ij}\ge-Kb_{ij}`$ with a constant $`K`$, and $`b_{ij}`$ stays positive. The same holds for $`c`$ and $`d`$, and $`Da_{DD}=b_{DD}+c_{DD}\ge0`$.

*The bound for $`X_{DS}`$, $`X_{SD}`$.* Take $`d`$. The difference $`\phi d_{DD}\mp d_{DS}`$ at an entry $`(i,j)`$ has a derivative which is the sum of five parts. First $`D\phi\,d_{ij}`$. Second the diagonal part $`2c(z_i-z_j)(\phi d_{DD}\mp d_{DS})_{ij}`$, which is zero at $`y_1`$, because identified indices have the same sign $`z`$. Third the part with $`k`$, namely $`\phi(H_Db_{DD}+c_{DD}H_D)\mp(H_Db_{DS}+c_{DS}H_S)`$. It is nonnegative, because $`|b_{DS}|\le\phi b_{DD}`$, $`|c_{DS}|\le\phi c_{DD}`$ and $`H_S\le H_D`$. Fourth the coupling terms of $`\phi d_{DD}`$, at least $`-4s\phi^2\zeta d_{ij}`$. Fifth the coupling terms of $`d_{DS}`$. The row flip leads to $`d_{SS}`$ and the column flip to $`d_{DD}`$, so they are at least $`-2s\zeta(\max(\Gamma,\psi)+1)d_{ij}`$. In total the derivative is at least $`\big(D\phi-2s\zeta(1+\max(\Gamma,\psi)+2\phi^2)\big)d_{ij}\gt 0`$. For $`b`$ and $`c`$ there is only one flip, so the errors are smaller, and the terms $`d`$ and $`aH`$, $`Ha`$ are treated as the part with $`k`$. For $`a`$ the derivative is the corresponding difference for $`b+c`$, which is a sum of strict inequalities or of inequalities whose own first contact is excluded by the cases before.

*The bounds for $`X_{SS}`$.* For $`\psi d_{DD}+d_{SS}`$ the diagonal part vanishes at $`y_1`$, the part with $`k`$ is at least $`\psi(H_D-H_S)b_{DD}+\psi c_{DD}(H_D-H_S)\ge0`$, and each of the four coupling terms is at most $`2s\phi\zeta d_{ij}`$ (with the factor $`\psi`$ for two of them). So the derivative is at least $`(D\psi-4s\phi\zeta(1+\psi))d_{ij}\gt 0`$. The bound with $`\Gamma`$ is the same.

*The ratios.* For $`\zeta d_{ij}-d_{i\bar j}`$ with $`i,j\in D`$ the diagonal part at contact is $`-4cz_j\zeta d_{ij}\ge-4\zeta d_{ij}`$. The part with $`k`$ is $`H_D(\zeta b_{\cdot j}-b_{\cdot\bar j})+c(\zeta H_{\cdot j}-H_{\cdot\bar j})\ge0`$. The coupling terms are at most $`2s\phi(\zeta^2+1)d_{ij}`$ for the column flips and $`4s\phi\zeta^2d_{ij}`$ for the row flips, together at most $`8s\phi\zeta^2d_{ij}`$ since $`\zeta\ge1`$. So the derivative is at least $`(\kappa_1-4-8s\phi\zeta)\zeta d_{ij}\gt 0`$. The rows of $`d`$ and the cases $`b`$, $`c`$ are the same or simpler.

This proves the claim. All these comparisons are strict because $`s\gt 0`$, $`\phi\lt \bar\phi`$ and $`\zeta\lt \bar\zeta`$. Now $`H_S\ge0`$ gives

```math
\operatorname{tr}(Ha)=\operatorname{tr}(H_Da_{DD})+\operatorname{tr}(H_Sa_{SS})\ge\operatorname{tr}(H_Da_{DD})-\psi\sum(H_S)_{ij}(a_{DD})_{ij}\ge(1-\bar\psi)\operatorname{tr}(H_Da_{DD}),
```

where the symmetry of $`H`$ was used, and $`a_{DD}`$ does not decrease. $`\square`$

**Conclusion of P3.** Claim 1 checks the hypotheses of Lemmas 8 and 10 for $`X=\mathcal T/l`$ on 5062 boxes in $`(x,l,p)`$. The hypotheses include $`\sigma\gt 0`$ and $`H_S\gt 0`$. Copy 2 is dominant for $`x\le1/\sqrt3`$ and copy 1 for $`x\ge1/\sqrt3`$. A box is used only for its points on the correct side, and the boxes of the first kind end, and those of the second kind start, within $`2\cdot10^{-15}`$ of $`1/\sqrt3`$. The program takes two floating point numbers $`X_L\lt X_U`$ from the box data and checks in rational arithmetic that $`3X_L^2\lt 1\lt 3X_U^2`$. It then checks that the boxes with copy 2 dominant together with the boxes $`\det R\lt 0`$ cover $`x\le X_U`$, that the boxes with copy 1 dominant together with the boxes $`\det R\lt 0`$ cover $`x\ge X_L`$, and that each copy covers the slab $`X_L\le x\le X_U`$. So no point next to $`1/\sqrt3`$ is covered by the wrong copy only. (The program numbers the copies 0 and 1, so its copy 1 is copy 2 here.) Lemma 9 supplies $`H_D\ge H_S`$. Together with boxes on which $`\det R\lt 0`$ these boxes cover $`1/4\le x\le1`$, $`0\le l\le\ell(x)`$, $`0.3475\le p\le1`$. For $`l\gt 0`$ and $`p\lt 1`$ Proposition 6 gives $`\operatorname{tr}M-8=4\pi^2\kappa\,l\lim\operatorname{tr}(HX_a)\gt 0`$, where $`X_a`$ is the block of $`X`$ that belongs to $`a`$. $`\square`$

## 6. End of the proof and the size of the exceptional set

Let $`(x,t)\notin\mathcal E`$. If $`x\le1/4`$ or $`x\ge1`$ or $`\det R\lt 0`$, use P1. Otherwise $`1/4\lt x\lt 1`$, and either $`t\le0.86`$, or $`(x,t)`$ is in the second main rectangle (use Section 4), or $`t\ge1-\ell(x)`$ (use Section 5). This proves the theorem.

For the area, claim 4 divides $`[1/4,1]\times[0.86,1]`$ into $`768\times560`$ equal cells, drops the cells that lie outside $`\mathcal E`$ by the first, second or fourth condition of its definition, and drops the cells on which $`\det A\det B\lt 0`$ is certified in interval arithmetic. The remaining cells contain $`\mathcal E`$. Their total area and their extreme coordinates give the printed bounds. The masses $`m`$ and $`n`$ of Lemma 1 are enclosed on each remaining cell in interval arithmetic. The extreme values lie in the intervals of the Corollary, so a kite with a mass outside these intervals has its shape outside $`\mathcal E`$.

## 7. Role of the program

Claims 1 to 4 are the finite checks used above. They rely on IEEE double precision arithmetic with outward rounding (class `IV`), on remainder bounds with a factor $`4\cdot10^{-15}`$ per operation (classes `TM` and `M`) and on the allowance of Section 4. Claim 5 compares the reduced equation with the unreduced 16-dimensional variational equations and the enclosures with 50-digit arithmetic. This includes the orbit tables of all seven rings, and the matrix $`X`$ at $`y_0`$ from the recursion of Section 5.3, compared with a Frobenius series in the coordinates of (1) that shares no code with the recursion. Claim 6 shows that wrong input is rejected. Claims 5 and 6 are tests and not parts of the proof.
