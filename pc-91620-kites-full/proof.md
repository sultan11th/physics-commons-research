# Every strictly concave axisymmetric four-body kite is spectrally unstable for 7/8 < e < 1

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

(at a common endpoint take the larger value). Let $`R`$ be the $`4\times4`$ shape stiffness of Section 2. Define the set

```math
\mathcal E=\{(x,t):\ \tfrac14\lt x\lt 1,\ \ 0.86\lt t\lt 1-\ell(x),\ \ \det R(x,t)\ge0,\ \ (x,t)\notin[0.5,0.65625]\times[0.86,0.92]\}.
```

We call it the exceptional set, because the first three parts of the proof do not reach it.

**Theorem.** Let $`7/8\lt e\lt 1`$. For every strictly concave axisymmetric central configuration of four positive masses, the monodromy matrix of the full planar Newtonian variational equations along the homographic solution of eccentricity $`e`$ has a Floquet multiplier of modulus strictly greater than one.

**Corollary.** Together with Theorem C of Hu and Wu (arXiv:2612.05960), which treats $`0\le e\le7/8`$, every such kite is spectrally unstable for every $`0\le e\lt 1`$.

**The question.** Hu and Wu prove instability for $`e\in[0,7/8]\cup(e_H,1)`$ with a common $`e_H\lt 1`$ that is not explicit. They write after Theorem C: "the intermediate interval $`(7/8,e_H]`$ remains open for general axisymmetric kites". The Theorem closes this interval. It does not use their result near $`e=1`$.

**Earlier partial results.** Public issue #16159 (by the same author) proves the statement for all shapes outside $`\mathcal E`$. Sections 2 to 5 below are that proof. Section 6 is new and removes the exceptional set. Its criterion, Lemma 11, is the half-period test of Hu and Wu (arXiv:2612.05960, Appendix B.1, see Section 6.3). Public issue #16105 proves instability for all $`7/8\lt e\lt 1`$ for four ranges of the masses. It is not used here. Public issue #17211 (by DTitovAI, posted when the present text was almost finished) proves instability for $`7/8\le e\le2047/2049`$ on a set of shapes that contains $`\mathcal E`$, by four related inequalities on the half orbit. With #16159 this covers all kites in this range of $`e`$. It leaves $`2047/2049\lt e\le e_H`$ open. The Theorem covers all $`7/8\lt e\lt 1`$ and contains it. It was found independently and is not used here.

**Method.** The proof has four parts.
(P1) If $`\det R\lt 0`$ there is a real multiplier greater than one for every $`e`$. This is a theorem of Hu and Wu.
(P2) A quadratic form that grows along the flow, checked by computer on the main rectangles $`[1/4,1]\times[0,0.86]`$ and $`[0.5,0.65625]\times[0.86,0.92]`$ for all $`e\in(7/8,1)`$ at once.
(P3) A trace formula and a comparison argument for $`1-\ell(x)\le t\lt 1`$.
(P4) On the exceptional set, four explicit analytic functions of the shape and of $`\log\sqrt{(1-e)/(1+e)}`$ that would have to stay in small intervals for a stable kite. Interpolation with explicit error bounds shows that at every point one of them is too large. A limit form covers $`e\to1`$.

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

## 6. Part P4: the exceptional set

### 6.1 What is left

Let $`\mathcal E`$ be the set of Section 1. It lies in $`[1/4,1]\times[0.86,1]`$. We divide this rectangle into $`768\times560`$ equal cells, with $`x=\frac14+\frac i{1024}`$ and $`t=0.86+0.00025j`$. A cell is dropped if it lies outside $`\mathcal E`$ by the condition on $`1-t`$ or by the second main rectangle, or if $`\det A\det B\lt 0`$ is certified on it in interval arithmetic. The other 66194 cells are called exceptional. They contain $`\mathcal E`$. In this section we prove instability for every shape in an exceptional cell and for every $`e`$ with $`7/8\le e\lt 1`$. Neither the sign of $`\det R`$ nor any earlier part is used here.

The parameter is

```math
\beta=\sqrt{\frac{1-e}{1+e}},\qquad 1+e=\frac2{1+\beta^2},\qquad e\ge\tfrac78\iff\beta\le15^{-1/2}.
```

### 6.2 The half orbit

Let $`c(s)\gt 0`$ and let $`m_0\gt 0`$ be constant. For a new time $`s`$ with $`\vartheta=d\theta/ds`$ put $`Y=c\,y`$ and $`P=\frac{m_0}c(y_\theta+Jy)`$. With $`c^2\kappa=m_0`$, $`\alpha=c^2\vartheta/m_0`$, $`\eta=c'/c`$ and $`\gamma=\kappa\vartheta/(1+e\cos\theta)`$ equation (1) is equivalent to

```math
Z=P-\kappa JY,\qquad Y'=\alpha Z+\eta Y,\qquad P'=\gamma RY-\kappa\alpha JZ-\eta P.\tag{5}
```

*Proof.* $`Z=\frac{m_0}cy_\theta`$, so $`\alpha Z=c\vartheta y_\theta=Y'-\eta Y`$. Let $`p=m_0(y_\theta+Jy)=cP`$. By (1), $`p'=m_0\vartheta(\frac{Ry}{1+e\cos\theta}-Jy_\theta)`$. So $`P'=p'/c-\eta P=\gamma RY-\kappa\alpha JZ-\eta P`$, because $`m_0\vartheta/(c^2(1+e\cos\theta))=\gamma`$ and $`m_0\vartheta y_\theta/c=\kappa\alpha Z`$. $`\square`$

Let $`E`$ be the eccentric anomaly and $`a=\tan(E/2)=\beta\tan(\theta/2)`$. Put $`g=\beta/a`$. We use three charts on the half orbit $`0\le\theta\le\pi`$.

| part | time | range | $`\alpha`$ | $`\kappa`$ | $`\eta`$ | $`\gamma`$ |
|---|---|---|---|---|---|---|
| inner | $`v`$ with $`a=\beta\sinh v`$ | $`0\le v\le\operatorname{asinh}1`$ | $`1/\cosh v`$ | $`2`$ | $`0`$ | $`\dfrac{2\cosh v\,(1+\beta^2)}{1+\beta^2\sinh^2v}`$ |
| middle | $`w=\log a`$ | $`\log\beta\le w\le0`$ | $`\dfrac1{1+g^2}`$ | $`2g`$ | $`\frac12`$ | $`\dfrac{2(1+\beta^2)}{1+a^2}`$ |
| outer | $`E`$ | $`\frac\pi2\le E\le\pi`$ | $`\dfrac1{(1-\cos E)+\beta^2(1+\cos E)}`$ | $`2\beta`$ | $`0`$ | $`1+\beta^2`$ |

*Proof.* Inner part: $`\tan(\theta/2)=\sinh v`$, so $`\vartheta=2/\cosh v`$ and $`1+e\cos\theta=(1+e)(1+\beta^2\sinh^2v)/\cosh^2v`$. Middle part: $`\tan(\theta/2)=1/g`$, so $`\vartheta=2g/(1+g^2)`$, and $`1+e\cos\theta=(1+e)(1+a^2)g^2/(1+g^2)`$. Also $`c^2=m_0/(2g)`$ gives $`\eta=\frac12`$. Outer part: $`\vartheta=\sqrt{1-e^2}/(1-e\cos E)`$ with $`\sqrt{1-e^2}=2\beta/(1+\beta^2)`$ and $`(1+\beta^2)(1-e\cos E)=(1-\cos E)+\beta^2(1+\cos E)`$, and $`1+e\cos\theta=(1-e^2)/(1-e\cos E)`$. Insert these in the definitions. $`\square`$

The function $`\kappa`$ is continuous at the two transitions ($`g=1`$ and $`a=1`$). So $`c`$ is continuous and $`(Y,P)`$ is continuous. Let $`N=N(x,t,\beta)`$ be the $`8\times8`$ matrix that maps $`(Y,P)`$ at $`\theta=0`$ to $`(Y,P)`$ at $`\theta=\pi`$. The coefficients extend analytically to complex $`x,t,\beta`$ as long as the denominators do not vanish.

### 6.3 The criterion

Write $`y=(y_0,y_1,y_2,y_3)`$ and number the components of $`P`$ in the same way as $`p_0,\dots,p_3`$. Let $`\mathsf P=\{y_0,y_1,p_2,p_3\}`$ and $`\mathsf Q=\{p_0,p_1,y_2,y_3\}`$. Let $`K=N^{-1}`$ and

```math
G=N_{\mathsf{PP}}K_{\mathsf{PP}}.
```

*Origin of the criterion.* The criterion below is not new. It is the reversible half-period test of Hu and Wu (arXiv:2612.05960, Appendix B.1). They write $`I-X=K_{EE}H_{EE}`$ for the blocks of the half-period map $`H`$ and its inverse $`K`$ on the $`+1`$ space $`E`$ of the reversal, and note that a complete unit-circle spectrum forces every eigenvalue of $`X`$ into $`[0,1]`$. Our $`G`$ has the same eigenvalues as their $`I-X`$. They refer to Proposition 3.5 of arXiv:2611.40162 for the general half-period reduction, and they use tests of this kind for $`0\le e\le7/8`$. We prove the form that we need in full, so the proof does not depend on these passages. New here is the use of the criterion on the set $`\mathcal E`$ for the whole range $`7/8\lt e\lt 1`$: the functions $`e_k(G)`$ are treated as analytic functions of the shape and of $`\log\beta`$, they are interpolated with explicit error bounds, and a limit form covers $`e\to1`$.

**Lemma 11.** If all multipliers of $`M`$ have modulus one, then the elementary symmetric functions $`e_k(G)`$ of the eigenvalues of $`G`$ are real and

```math
0\le e_1\le4,\quad0\le e_2\le6,\quad0\le e_3\le4,\quad0\le e_4\le1.
```

*Proof.* Use the variables $`y`$ and $`p=m_0(y_\theta+Jy)`$. The matrix $`N`$ changes to $`N'=D_1^{-1}ND_0`$ with diagonal $`D_0,D_1`$. Then $`N'_{\mathsf{PP}}K'_{\mathsf{PP}}`$ is conjugate to $`G`$ by a diagonal matrix. So we may use $`N',K'`$ and drop the primes. By symmetry (b) of Section 2, $`\hat y(\theta)=Sy(-\theta)`$ with $`S=\mathrm{diag}(1,1,-1,-1)`$ solves (1) with $`y`$. Since $`JS=-SJ`$ its momentum is $`-Sp(-\theta)`$. So the reversal acts on $`(y,p)`$ by $`\Gamma=\mathrm{diag}(S,-S)`$, which is $`+1`$ on $`\mathsf P`$ and $`-1`$ on $`\mathsf Q`$. The reflection at $`\theta=\pi`$ gives the map from $`\theta=\pi`$ to $`2\pi`$ as $`\Gamma N^{-1}\Gamma`$. So $`M`$ is conjugate to $`\Gamma K\Gamma N`$, and $`NMN^{-1}=T\Gamma`$ with $`T=N\Gamma K`$. Both $`T`$ and $`\Gamma`$ are involutions, so $`NM^{-1}N^{-1}=\Gamma T`$. The matrix $`T\Gamma+\Gamma T`$ is block diagonal for the splitting $`\mathsf P,\mathsf Q`$, and its $`\mathsf{PP}`$ block is $`2T_{\mathsf{PP}}`$. If $`E`$ is the projector on $`\mathsf P`$ then $`\Gamma=2E-I`$ and $`T=2NEK-I`$. So $`2T_{\mathsf{PP}}=4G-2I`$. Hence for every eigenvalue $`\nu`$ of $`G`$ the number $`4\nu-2`$ is an eigenvalue of $`M+M^{-1}`$, that is $`4\nu-2=\mu+1/\mu`$ for a multiplier $`\mu`$. If $`|\mu|=1`$ then $`4\nu-2\in[-2,2]`$ and $`\nu\in[0,1]`$. The four symmetric functions of four numbers in $`[0,1]`$ satisfy the stated bounds. $`\square`$

So it is enough to show that for each $`(x,t,\beta)`$ at least one of

```math
|e_1(G)|\gt 4,\qquad|e_2(G)|\gt 6,\qquad|e_3(G)|\gt 4,\qquad|e_4(G)|\gt 1\tag{6}
```

holds. By symmetry (a) of Section 2 a multiplier of modulus greater than one then exists.

*Remark.* All four functions are needed. The equations $`e_1=e_2=0`$ hold on curves inside the set. The first three functions vanish together at a point near $`x=0.4520844118`$, $`t=0.8935955469`$, $`\beta=0.0199365606`$. There $`e_4\approx2.455\cdot10^{17}`$, so all eigenvalues of $`G`$ have modulus about $`2.2\cdot10^4`$ and the leading multiplier has modulus about $`8.9\cdot10^4`$. The functions change very fast there. At the point with five digits $`(0.45208,0.89360,0.01994)`$ already $`e_1\approx1.7\cdot10^5`$, $`e_2\approx-8.8\cdot10^{13}`$, and the leading modulus is about $`3.8\cdot10^7`$. (This remark is numerical and not used.)

**The inverse.** Let $`\mathsf g`$ be the $`2\times2`$ matrix of the inner product of symmetry (c). Then $`K=W^{-1}N^TW`$ with 
```math
W=\begin{pmatrix}0&\mathsf G\\-\mathsf G&0\end{pmatrix},
```
$`\mathsf G=\mathrm{diag}(\mathsf g,\mathsf g)`$, because (5) is a linear Hamiltonian system for this form ($`\mathsf GR`$ is symmetric and $`\mathsf GJ`$ is antisymmetric). The inverse of $`\mathsf g`$ is the Gram matrix of the two coordinates $`\zeta_{in}-\alpha-\beta x`$, $`\zeta_{out}-\alpha-\beta b`$ in the dual mass metric, so

```math
\mathsf g^{-1}=\begin{pmatrix}\frac1m+\frac{r^2}2&\frac{1+xb}2\\\frac{1+xb}2&\frac1n+\frac{h^2}2\end{pmatrix}.
```

Indeed the first coordinate is $`\zeta_{in}-\frac12(1-ix)\zeta_2-\frac12(1+ix)\zeta_3`$ up to the order of the wings, its dual norm squared is $`\frac1m+\frac12|1-ix|^2`$, and the other entries follow in the same way.

### 6.4 Frames and norms

Fix a box of shapes with centre $`(x_c,t_c)`$ and a centre value $`\beta_c=b`$ (or $`b=0`$ in Section 6.9). Let $`O=\mathrm{diag}(O_A,O_B)`$ with $`O^T\mathsf G_cO=I`$ such that $`O^{-1}R_cO=\mathrm{diag}(d_0,\dots,d_3)`$. It exists because $`A_c,B_c`$ are symmetric for $`\mathsf g_c`$. The program computes $`O`$ in floating point. It treats the computed $`O`$ as exact and the small defects as part of the deviations below. Let $`s_i=\max(2|d_i|,1)^{1/4}`$, $`s=\mathrm{diag}(s_i)`$ and use the frame $`D=\mathrm{diag}(Os^{-1},Os)`$ for $`(Y,P)`$. All norms are operator norms for the Euclidean norm in this frame. In the frame the matrix of (5) is

```math
\begin{pmatrix}\eta-\alpha\kappa\,s\hat Js^{-1}&\alpha s^2\\s^{-1}(\gamma\hat R-\alpha\kappa^2)s^{-1}&-\eta-\alpha\kappa\,s^{-1}\hat Js\end{pmatrix},\qquad\hat J=O^{-1}JO,\ \hat R=O^{-1}RO,
```

where $`J^2=-I`$ was used. Let $`n_J=\max(\|s\hat Js^{-1}\|,\|s^{-1}\hat Js\|)`$, $`n_A=\max s_i^2`$, $`n_I=\max s_i^{-2}`$, $`n_R=\|s^{-1}\hat R_cs^{-1}\|`$. A matrix of this form with entries bounded in this way has norm at most the larger diagonal bound plus the larger off-diagonal bound. The frame is block diagonal with respect to $`y_0y_1`$, $`y_2y_3`$, $`p_0p_1`$, $`p_2p_3`$, so $`G`$ in the frame is conjugate to $`G`$.

**Deviation of the shape.** For $`\rho\gt 1`$ let $`\mathcal B_\rho`$ be the product of the closed Bernstein ellipses with parameter $`\rho`$ over the two sides of the box. The program covers the product of the two boundary curves by discs around 48 points per curve and evaluates $`R`$ and $`\mathsf g^{-1}`$ there in complex ball arithmetic with first derivatives (mean value form). By complex conjugation half of the discs is enough. Write $`\mathcal X=O^{-1}\mathsf G^{-1}O^{-T}-I`$, which is block diagonal, symmetric and zero at the centre (up to the defect of the computed $`O`$, which is added to the bounds). The program obtains, on the product of the curves, $`\delta_R\ge\|s^{-1}(\hat R-\hat R_c)s^{-1}\|`$, $`\epsilon\ge\max(\|s^{-1}\mathcal Xs\|,\|s\mathcal Xs^{-1}\|)`$ and, for Section 6.9 only, $`\epsilon'\ge\|\mathcal X\|`$ without weights. For each denominator and each radicand $`\sigma`$ in the formulas it checks $`|\sigma-\sigma(x_c,t_c)|\lt |\sigma(x_c,t_c)|`$ there. By the maximum principle, applied to each such function in the order of evaluation, this holds on all of $`\mathcal B_\rho`$. So no denominator vanishes, each radicand has positive real part (its centre value is positive), all functions are analytic on $`\mathcal B_\rho`$, and the bounds $`\delta_R,\epsilon,\epsilon'`$ hold on all of $`\mathcal B_\rho`$ by the maximum principle for matrix norms.

**Lemma 12.** On $`\mathcal B_\rho`$, $`|e_k(G)|\le\binom4k\kappa_W^k\|\wedge^kN\|^2`$ with $`\kappa_W=\frac{1+\epsilon}{1-\epsilon}`$.
*Proof.* By the Cauchy-Binet formula $`e_k(G)=\operatorname{tr}(\wedge^kN_{\mathsf{PP}}\wedge^kK_{\mathsf{PP}})`$, a trace on a space of dimension $`\binom4k`$. A compression does not increase the norm. Let $`D=\mathrm{diag}(Os^{-1},Os)`$ be the frame and $`N_f=D^{-1}ND`$, $`K_f=D^{-1}KD`$. From $`K=W^{-1}N^TW`$ we get $`K_f=W_f^{-1}N_f^TW_f`$ with

```math
W_f=D^TWD=\begin{pmatrix}0&s^{-1}Hs\\-sHs^{-1}&0\end{pmatrix},\qquad H=O^T\mathsf GO=(I+\mathcal X)^{-1}.
```

The weights $`s`$ commute with $`H`$ at the centre of the box, where $`H=I`$, but not at other points. We have $`s^{-1}Hs=(I+s^{-1}\mathcal Xs)^{-1}`$ and $`sHs^{-1}=(I+s\mathcal Xs^{-1})^{-1}`$. (These two matrices are transposes of each other, because $`\mathcal X`$ is symmetric.) So $`\|W_f\|\le(1-\epsilon)^{-1}`$ and $`\|W_f^{-1}\|\le1+\epsilon`$ if $`\epsilon\lt 1`$, which the program checks. Hence $`\|W_f\|\|W_f^{-1}\|\le\kappa_W`$ and $`\|\wedge^kK_f\|\le\|\wedge^kW_f^{-1}\|\|\wedge^kN_f\|\|\wedge^kW_f\|\le\kappa_W^k\|\wedge^kN_f\|`$. $`\square`$

### 6.5 Chain bounds

Let $`\beta=be^\eta`$ with $`|\operatorname{Re}\eta|\le\varrho`$ and $`|\operatorname{Im}\eta|\le\iota`$ (from here on $`\eta`$ is this number, and the coefficient $`\eta`$ in (5) is written $`\frac12`$ or $`0`$). Put $`\Delta=\varrho`$, $`g_s=a_s=\sqrt b\,e^{\Delta/2}\lt 1`$. The path of integration is

1. $`v`$ from $`0`$ to $`\operatorname{asinh}1`$ (kind 0), then $`g`$ real from $`1`$ to $`g_s`$ with $`a=\beta/g`$ (kind 1),
2. the junction: $`w`$ on the segment from $`\log(\beta/g_s)`$ to $`\log a_s`$, of complex length $`\Delta-\eta`$,
3. $`a`$ real from $`a_s`$ to $`1`$ with $`g=\beta/a`$ (kind 2), then $`E`$ from $`\frac\pi2`$ to $`\pi`$ (kind 3).

For real $`\beta`$ this is the real path. The result is analytic in $`\eta`$, so it is the analytic continuation of $`N`$. Write $`N=N_2UN_1`$ for the three parts. Parts 1 and 3 are divided into cells of fixed real length at most $`\frac14`$ (half of that for the bounds). The centre path has the centre shape and $`\eta=0`$.

**Cell bounds.** In a cell of length $`\ell`$ let $`L_c`$ bound the matrix of (5) on the centre path and $`\delta L`$ its deviation. Then the propagators satisfy $`\|S-S^c\|\le\delta:=\ell\,\delta L\,e^{\ell(L_c+\delta L)}`$ (Gronwall). Put $`\tau=|\eta|_{max}=\sqrt{\varrho^2+\iota^2}`$, $`E_1=e^\tau-1`$, $`E_2=e^{2\tau}-1`$, $`X_d=b^2E_2`$ and $`X=b^2(1+E_2)`$. Then $`|\beta^2-b^2|\le X_d`$, $`|\beta|^2\le X`$. If $`\iota\le\pi/4`$ then $`\operatorname{Re}\beta^2,\operatorname{Re}a^2,\operatorname{Re}g^2\ge0`$ on the whole path and all denominators have modulus at least $`1`$. We write $`D_e=1`$ in this case. Otherwise $`D_e`$ is one minus the largest modulus of the small term in the denominator, and the program checks $`D_e\gt 0.3`$. The denominators of the centre path are at least 1. Let $`q_a,q_g`$ be upper bounds of $`|a|,|g|`$ on the centre path in the cell. The deviations are bounded by

| kind | $`\delta\alpha`$ | $`\delta(\alpha\kappa)`$ | $`\delta(\alpha\kappa^2)`$ | $`\delta\gamma`$ |
|---|---|---|---|---|
| 0 | 0 | 0 | 0 | $`2\cosh v\,X_d/D_e`$ |
| 1 | 0 | 0 | 0 | $`(2X_d+2(1+b^2)q_a^2E_2)/D_e`$ |
| 2 | $`q_g^2E_2/D_e`$ | $`2q_g(E_1/D_e+\delta\alpha)`$ | $`4\,\delta\alpha`$ | $`2X_d`$ |
| 3 | $`X_d/D_e`$ | $`2b(E_1/D_e+\delta\alpha)`$ | $`4\,\delta\alpha`$ | $`X_d`$ |

*Proof.* Kind 0: with $`S=\sinh v\le1`$ the difference of $`\frac{1+\beta^2}{1+\beta^2S^2}`$ is $`\frac{(\beta^2-b^2)(1-S^2)}{(1+\beta^2S^2)(1+b^2S^2)}`$. Kind 1: $`g`$ and hence $`\alpha,\kappa`$ do not depend on $`\eta`$, and $`\frac{1+\beta^2}{1+a^2}-\frac{1+b^2}{1+a_c^2}=\frac{\beta^2-b^2}{1+a^2}+\frac{(1+b^2)(a_c^2-a^2)}{(1+a^2)(1+a_c^2)}`$. Kind 2: $`\alpha-\alpha_c=\frac{g_c^2-g^2}{(1+g^2)(1+g_c^2)}`$, $`\alpha\kappa=2g\alpha`$, $`\alpha\kappa^2=4g^2\alpha=4-4\alpha`$. Kind 3: let $`\mathsf a=1-\cos E\ge1`$, $`\mathsf b=1+\cos E\in[0,1]`$. Then $`\alpha-\alpha_c=\frac{(b^2-\beta^2)\mathsf b}{(\mathsf a+\beta^2\mathsf b)(\mathsf a+b^2\mathsf b)}`$, $`\alpha\kappa=2\beta\alpha`$, and $`\alpha\kappa^2=\frac{4\beta^2}{\mathsf a+\beta^2\mathsf b}`$ differs from its centre value by $`\frac{4\mathsf a(\beta^2-b^2)}{(\mathsf a+\beta^2\mathsf b)(\mathsf a+b^2\mathsf b)}`$, which is at most $`4X_d/D_e`$. $`\square`$

With $`\gamma R-\gamma_cR_c=\gamma(R-R_c)+(\gamma-\gamma_c)R_c`$ this gives

```math
\delta L=\delta(\alpha\kappa)n_J+\max\big(\delta\alpha\,n_A,\ (\gamma_c+\delta\gamma)\delta_R+\delta\gamma\,n_R+\delta(\alpha\kappa^2)n_I\big).
```

To $`\delta`$ the program adds $`10^{-9}`$ for the error of the computed centre propagators. For every line it checks that the bound of Section 6.7 for this error, with the unit $`2^{-49}`$ in place of $`2^{-92}`$ because these cells are computed in double precision, is below one third of this number. (The factor $`\sqrt8\lt 3`$ leads from the columns to the operator norm.)

**Chain.** Let $`S_1,\dots,S_n`$ be the cells of part 1 (or of part 3), $`\mathsf T_i=S_i\cdots S_1`$, and let $`B^{(k)}_{ij}\ge\|\wedge^k(S^c_i\cdots S^c_{j+1})\|`$ be computed from the products of the singular values. Define

```math
\delta^{(k)}_j=(\|S^c_j\|+\delta_j)^k-\|S^c_j\|^k,\qquad n^{(k)}_0=1,\qquad n^{(k)}_i=B^{(k)}_{i0}+\sum_{j=1}^iB^{(k)}_{ij}\delta^{(k)}_jn^{(k)}_{j-1}.
```

**Lemma 13.** (i) $`\|\wedge^k\mathsf T_i\|\le n^{(k)}_i(\delta)`$. (ii) If $`\|S_j-S^c_j\|\le\delta_j`$ and $`\|S'_j-S_j\|\le\varepsilon_j`$ for all $`j`$, then $`\|\wedge^k\mathsf T'_i-\wedge^k\mathsf T_i\|\le n^{(k)}_i(\delta+\varepsilon)-n^{(k)}_i(\delta)`$.
*Proof.* $`\wedge^k(\mathsf A+\mathsf B)-\wedge^k\mathsf A`$ is a sum of products with at least one factor $`\mathsf B`$, so its norm is at most $`(\|\mathsf A\|+\|\mathsf B\|)^k-\|\mathsf A\|^k`$. Now (i) follows by induction from $`\wedge^k\mathsf T_i=\wedge^k(S^c_i\cdots S^c_1)+\sum_j\wedge^k(S^c_i\cdots S^c_{j+1})\big(\wedge^kS_j-\wedge^kS^c_j\big)\wedge^k\mathsf T_{j-1}`$. For (ii) expand both products completely in the centre products and the differences $`\Delta_j=\wedge^kS_j-\wedge^kS_j^c`$, $`\Delta'_j`$. Here $`\|\Delta_j\|\le\delta_j^{(k)}(\delta)`$ and $`\|\Delta_j'-\Delta_j\|\le\delta_j^{(k)}(\delta+\varepsilon)-\delta_j^{(k)}(\delta)`$. The difference of two products $`\prod(p_j+q_j)-\prod p_j`$ is bounded by the same expression in the norms, and the sum of these bounds is the difference of the two chains. $`\square`$

**Junction.** On the junction $`|a|^2,|g|^2\le a_2:=be^\Delta`$, because this holds at both ends and $`\log|a|`$ is monotone. Let $`L_0`$ be the matrix of (5) for $`a=g=\beta=0`$ and the centre shape,

```math
L_0=\begin{pmatrix}\frac12&s^2\\2s^{-1}\hat R_cs^{-1}&-\frac12\end{pmatrix},
```

$`\mathcal H`$ its symmetric part, $`\mathcal K`$ its antisymmetric part, $`\Lambda_k`$ the sum of the $`k`$ largest eigenvalues of $`\mathcal H`$ and $`\mathcal A_k=k\|\mathcal K\|`$. With $`D_e=1`$ or $`1-a_2`$ as above the deviation from $`L_0`$ is at most

```math
d_L=\frac1{D_e}\Big[\max\big(2(1+X)\delta_R+(2X_d+2b^2)n_R+2(1+X)a_2(n_R+\delta_R)+4a_2n_I,\ a_2n_A\big)+2\sqrt{a_2}\,n_J\Big].
```

**Lemma 14.** $`\|\wedge^kU\|\le\exp\big((\Delta-\operatorname{Re}\eta)\Lambda_k+\iota\mathcal A_k+|(\Delta+\varrho,\iota)|\,k\,d_L\big)`$.
*Proof.* On the segment $`X'=zL(\sigma)X`$ for $`\sigma\in[0,1]`$ with $`z=\Delta-\eta`$. The logarithmic derivative of $`\|\wedge^kX\|`$ is at most the sum of the $`k`$ largest eigenvalues of the Hermitian part of $`zL`$. The Hermitian part of $`zL_0`$ is $`\operatorname{Re}z\,\mathcal H+\operatorname{Im}z\,(i\mathcal K)`$, and $`\operatorname{Re}z\ge0`$. The rest contributes at most $`k|z|d_L`$. $`\square`$

Put

```math
f_k(x,t,\eta)=e_k(G)\,e^{2\Lambda_k\eta}.
```

By Lemmas 12 to 14 the factor $`e^{-2\Lambda_k\operatorname{Re}\eta}`$ cancels, and with the chain numbers $`r_1^{(k)},r_2^{(k)}`$ of parts 1 and 3

```math
|f_k|\le\binom4ke^{\mathsf b_k},\qquad\mathsf b_k=2\log(r^{(k)}_1r^{(k)}_2)+2\Delta\Lambda_k+2\iota\mathcal A_k+2|(\Delta+\varrho,\iota)|k\,d_L+k\log\kappa_W.\tag{7}
```

### 6.6 Interpolation

A band is an interval $`-\log\beta\in[\ell_0,\ell_1]`$. Let $`\log b=-(\ell_0+\ell_1)/2`$, $`\mathsf h=(\ell_1-\ell_0)/2`$ and $`\eta=\mathsf h\zeta`$, $`\zeta\in[-1,1]`$. For $`\zeta`$ in the Bernstein ellipse with parameter $`\rho_z`$ the number $`\eta`$ satisfies the bounds with $`\varrho=\frac{\mathsf h}2(\rho_z+\rho_z^{-1})`$ and $`\iota=\frac{\mathsf h}2(\rho_z-\rho_z^{-1})`$. Let $`p_k`$ be the polynomial that interpolates $`f_k`$ at the Chebyshev nodes $`\cos\frac{\pi(j+1/2)}n`$ with $`n_x,n_x,n_z`$ nodes in $`x,t,\zeta`$.

**Lemma 15.** With $`M_k=\binom4ke^{\mathsf b_k}`$, $`S_\rho=(1-1/\rho)^{-1}`$, $`\mathsf t_x=\rho_x^{-n_x}S_{\rho_x}`$ and $`\mathsf t_z=\rho_z^{-n_z}S_{\rho_z}`$,

```math
\sup_{box\times band}|f_k-p_k|\le16M_k\big(2\mathsf t_xS_{\rho_x}S_{\rho_z}+S_{\rho_x}^2\mathsf t_z\big).
```

*Proof.* $`f_k=\sum c_{ijl}T_iT_jT_l`$ with $`|c_{ijl}|\le8M_k\rho_x^{-i-j}\rho_z^{-l}`$. At the nodes each $`T_m`$ with $`m\ge n`$ coincides with $`\pm T_{m'}`$, $`m'\lt n`$, or with $`0`$. So interpolation keeps the terms with all indices below the node numbers, and each other term contributes at most $`2|c_{ijl}|`$ to the error. The sum of $`\rho_x^{-i-j}\rho_z^{-l}`$ over the other terms is at most $`2\mathsf t_xS_{\rho_x}S_{\rho_z}+S_{\rho_x}^2\mathsf t_z`$. $`\square`$

### 6.7 Rounding

The values at the nodes are computed by Taylor steps on the real path in double-double arithmetic. The coefficients of (5) are expanded in quadruple precision. The order is between 32 and 46 and is stored in the certificate. (In the second attempt described below it is larger, at most 47.)

*One step.* The norm of a step is the Euclidean norm of $`(Y,P/\sigma)`$ with $`\sigma=1.6`$ in the frame $`O`$. Let $`c_T`$ be the condition number of the diagonal change from this norm to the frame of Section 6.4. Let $`\ell_j`$ bound the norm of the $`j`$-th Taylor coefficient of the matrix of (5) and $`\ell_j^{abs}`$ the same with absolute values in all products. The exact Taylor coefficients of the propagator have norms at most $`c_k`$ with $`c_0=1`$, $`c_{k+1}=\frac1{k+1}\sum_{j\le k}\ell_jc_{k-j}`$. The rounding errors of a column of the state are at most $`u\,\mathsf r_k`$ times the norm of the column at the start of the step, with

```math
\mathsf r_{k+1}=\frac1{k+1}\sum_{j\le k}\big(\ell_j\mathsf r_{k-j}+(4j+20)\ell^{abs}_jc_{k-j}\big)+(6k+440)c_{k+1},\qquad u=2^{-92}.
```

The counts are as follows. Let $`v=2^{-53}`$. All sums are compensated sums of $`n\le64`$ products of double-double numbers. The high parts are added without error, and the low parts are added in double precision. This gives an error of at most $`a'(n)v^2\Sigma`$ with $`a'(n)=\frac{n^2}2+9.5n+38`$, where $`\Sigma`$ is the sum of the absolute values of the products. For $`n\le64`$ this is below $`2^{-94}\Sigma`$. *Proof.* A state number $`h+l`$ satisfies $`|l|\le4v|h|`$ and a coefficient $`|l|\le v|h|`$. For one product $`\pi`$ the error of the product of the high parts is computed exactly by a fused multiplication. The mixed products, their sum and the omitted product of the low parts give at most $`20v^2|\pi|`$. The $`m`$-th addition of high parts has an exactly computed error of size at most $`v\Sigma`$. So the $`m`$-th low part has size at most $`(m+6)v\Sigma`$. The two additions to it have rounding errors of at most $`v^2(\Sigma+6|\pi|)`$ and $`v^2(m+6)\Sigma`$. The sum over $`m\le n`$ is $`\frac{n^2}2+7.5n+26`$. The final normalisation is exact if the high part is not smaller than the low part. In the other case it adds at most $`2v`$ times the low part, that is $`(2n+12)v^2\Sigma`$. In this case it also gives $`|l|\le4v|h|`$. Terms of order $`v^3`$ are covered by the factor in the next step. On the way from the old coefficients to a new one each term passes at most five such sums (the product with $`\kappa`$, the variable $`P\pm\kappa Jy`$, the product with $`\alpha`$, $`\alpha\kappa`$ or $`\gamma`$, the product with $`J`$ or $`R`$, and the division by $`k+1`$). So the true error is at most $`5\cdot2^{-94}`$ times the composite sum with absolute values. The recurrence charges at least $`20\cdot2^{-92}`$, which is 16 times as much. The rounding of the input is covered by this factor as well. The Taylor coefficients of $`\alpha,\alpha\kappa,\gamma`$ are rounded from quadruple to double-double precision with a relative error of $`2^{-106}`$. The node value of $`\log\beta`$ has an absolute error below $`100\,u_4`$ with $`u_4=2^{-113}\lt 10^{-34}`$. The matrix $`R`$ in the frame has an error of norm below $`10^{-28}`$ (see the count at the end of part (a)). The sum of the Taylor series by Horner's rule has at most 47 levels and an error below $`2^{-96}\cdot\sum c_k\ell^k`$ for each level, and $`60u`$ is charged. The error of a step has two parts,

```math
\varepsilon_t=c_T\sum_{k\gt order}c_k\ell^k\quad\text{(truncation)},\qquad\varepsilon_r=c_T\,u\sum_{k\le order}(\mathsf r_k+60c_k)\ell^k\quad\text{(rounding)},
```

where $`\ell`$ is the length. The terms of the first sum up to order 121 are summed. The rest is bounded by Cauchy's estimate on a disc on which the coefficients are analytic, with explicit bounds for them.

*All steps, truncation.* The two parts act differently. The truncation replaces the propagator $`S`$ of a cell by $`S+\mathsf E`$ with an operator $`\|\mathsf E\|\le\varepsilon_t`$, the same for all columns. A cell of the node path is one centre cell or two centre cells, $`S=S_2S_1`$. In the second case $`S+\mathsf E=S_2(S_1+S_2^{-1}\mathsf E)`$. By Lemma 12 (with $`S_2`$ in place of $`N`$ and $`k=1`$, since the relation $`K=W^{-1}N^TW`$ holds for each propagator) $`\|S_2^{-1}\|\le F:=\kappa_W\max\big(1,\max_j(\|S^c_j\|+\delta_j)\big)`$. So Lemma 13 (ii) holds with $`\varepsilon_j=F\varepsilon_t`$ in both cases. The errors of $`\wedge^kN_1`$ and $`\wedge^kN_2`$ are at most the differences of the chains. Let $`q_1,q_2`$ be these differences divided by $`n^{(k)}`$ of the two parts. The program computes each difference by its own recursion,

```math
v_i=\sum_{j\le i}B^{(k)}_{ij}\big((\delta^{(k)}_j+\epsilon_j^{(k)})v_{j-1}+\epsilon_j^{(k)}n^{(k)}_{j-1}\big),\qquad v_0=0,\quad\epsilon_j^{(k)}=\delta_j^{(k)}(\delta+\varepsilon)-\delta_j^{(k)}(\delta),
```

and not by a subtraction, because a subtraction in double precision would lose differences below $`10^{-16}`$. The $`n_j`$ cells of the junction are expanded in the same way with Lemma 14. The relative error of $`\wedge^kN`$ with respect to the bound of (7) on the real box is at most

```math
\mathsf t_k=1.01\big(q_1(1+q_2)+q_2+k\,n_j\,\varepsilon_t\,e^{(k-1)\ell(\Lambda_1+d_L)}\big).
```

The factor $`1.01`$ covers the terms with two or more errors in the junction.

*All steps, rounding.* Rounding acts on each column separately. It is not a perturbation of the propagator by a small operator, and for $`k\ge2`$ the exterior power of the computed matrix can have a larger relative error than the matrix. So the rounding is treated for $`N`$ itself first. In a cell the computed state is $`SX+\mathsf D`$, where the $`c`$-th column satisfies $`|\mathsf D_c|\le\varepsilon_r|X_c|`$. Hence $`\|\mathsf D\|\le\sqrt8\,\varepsilon_r\|X\|`$. The chain for $`k=1`$ uses only such norms, so with $`\sqrt8F\varepsilon_r`$ in place of $`\varepsilon_j`$ it bounds the error of $`N_1`$, $`N_2`$ and $`N`$. The result is $`\|\mathsf D_N\|\le\varrho_r\,n`$ with $`n`$ the bound of (7) for $`\|N\|`$ and

```math
\varrho_r=1.01\big(q_1(1+q_2)+q_2+n_j\sqrt8\,\varepsilon_r\big)+10^4u\,c_T^2 .
```

(The last term is an extra allowance. It is not needed for the argument.) Then $`\wedge^k(N+\mathsf D_N)-\wedge^kN`$ has norm at most $`\sum_{j=1}^k\binom kj\|\mathsf D_N\|^j\|\wedge^{k-j}N\|`$. The reason is the one given in part (b) below. Let $`\bar n_k`$ be the bound of (7) for $`\|\wedge^kN\|`$. The total relative error of $`\wedge^kN`$ is at most

```math
\mathsf e_k=\mathsf t_k+\sum_{j=1}^k\binom kj\varrho_r^j(1+\mathsf t_{k-j})\frac{\bar n_1^j\bar n_{k-j}}{\bar n_k},\qquad\mathsf t_0=0,\ \bar n_0=1 .
```

The quotient is evaluated at the end of the band where it is largest. Both $`N`$ and $`K=W^{-1}N^TW`$ enter $`e_k`$, so the error of $`f_k`$ is at most $`\binom4ke^{\mathsf b_k^{real}}\mathsf e_k(2+\mathsf e_k)`$. In all lines of the certificate $`\varrho_r`$ is below $`10^{-20}`$. The quotients can be large for $`k\ge3`$ near the set where $`e_1,e_2,e_3`$ are small, and this is the reason for the second attempt below.

*Second attempt with a sharp count.* The unit $`u=2^{-92}`$ and the counts above are far larger than needed. For most boxes this does not matter. If the test of Section 6.8 fails with them or passes only with a margin below 1.09, the program repeats it with a Taylor order larger by 8 (at most 47) and with the actual counts. Now the unit is $`v^2=2^{-106}`$. To form the coefficient of order $`k+1`$ each term passes at most two sums with at most $`k+2`$ products, two sums with at most 3 and 5 products and one product, and it uses at most five rounded coefficients. So the count is at most $`2a'(k+2)+a'(3)+a'(5)+a'(1)+5=2a'(k+2)+222`$. The program uses

```math
\mathsf r_{k+1}=\frac1{k+1}\sum_{j\le k}\big(\ell_j\mathsf r_{k-j}+\chi_k\ell^{abs}_jc_{k-j}\big),\quad\chi_k=2\big(2a(k+2)+134\big)+4000\max(1,1/\bar n_R),\quad a(n)=\frac{n^2}2+7n+16,
```

where $`\bar n_R`$ is the bound of the block $`R`$ in the norm of the step. For $`n\ge2`$ we have $`2a(n)-a'(n)=\frac{n^2}2+4.5n-6\gt 0`$ and $`2\cdot134\gt 222`$, so the first part of $`\chi_k`$ is large enough. The second part covers the errors of the input. The program checks $`\kappa_W\lt 1.2`$ here. Then the error of $`R`$ in the frame has norm below $`20\cdot1.2\cdot2\cdot9900\,u_4\lt 3800v^2`$ by the count in part (a), and the errors of the other coefficients are below $`100v^2`$ relative to their majorants. Horner's rule uses sums with 2 products, and the term of order $`k`$ passes at most $`k+1`$ of them. Since $`a'(2)+1=60`$ the charge $`70(k+1)c_k\ell^k`$ is enough. So $`\varepsilon_r=c_Tv^2\sum_{k\le order}(\mathsf r_k+70(k+1)c_k)\ell^k`$ in this attempt, and in the last term of $`\varrho_r`$ the unit $`u`$ is replaced by $`v^2`$. The rest is unchanged. In the test with quadruple precision (`runs/test_checker.txt`) the errors of 5532 steps and of the propagators $`N`$ stay below these sharp bounds with a factor of more than $`10^3`$.

*The invariants.* From the computed $`N`$ the $`e_k`$ are evaluated in quadruple precision with the unit $`u_4`$. The program works in the frame $`O`$ without the weights $`s`$. For $`e_1,e_2,e_3`$ the weights play no role, because each term in the expansion of these traces and minors is a product of entries along closed index cycles, and its value does not change under the diagonal scaling $`s`$. So we may count in the frame of Section 6.4. All norms here are norms there.

*(a) The matrix $`K_{\mathsf{PP}}`$.* The program checks for each node that $`\sum O_{ij}^2\sum|\mathsf g_{ij}|\lt 20`$ for each block of $`O`$ and that $`\mathsf g^{-1}_{11}\mathsf g^{-1}_{22}/\det\mathsf g^{-1}\lt 2`$, and for each box that $`s_i^4\lt 8`$.

*Count for the entries of $`\mathsf g^{-1}`$.* We count to first order in units of $`u_4`$. The terms of second order are below $`10^{-30}`$ of the first ones. Each sum, product and quotient adds a relative error of 1 unit, a square root adds 2 units, and factors that are powers of two add nothing. A sum of positive terms has at most the largest relative error of its terms plus 1. The nodes $`x`$ and $`t`$ are computed too. Their absolute errors are at most 2 units, because the half widths of the boxes are below $`0.1`$. We have $`\frac14\le x\le1`$ and $`0.86\le t\lt 1`$ up to $`10^{-11}`$. The following ranges are used.

- $`1.03\le r\le1.415`$. If $`x\le1/\sqrt3`$ then $`x+r\le b\le\sqrt3`$. Otherwise $`\sqrt3\le b\le x+r\le2.415`$. So $`b\ge1.28`$.
- If $`x\le1/\sqrt3`$ then $`d\ge r\ge1.03`$. Otherwise $`d=r-(1-t)(x+r-\sqrt3)\ge1.154-0.14\cdot0.683\gt 1.05`$.
- $`q:=d^3/h^3\le0.29`$. For fixed $`x`$ the quotient $`d/h`$ grows with $`b`$. If $`x\ge1/\sqrt3`$ it is at most its value at $`b=x+r`$, whose square is $`\frac{r}{2(r+x)}\le\frac13`$. If $`x\le1/\sqrt3`$ it is at most its value at $`t=0.86`$. There $`b`$ and $`d`$ grow with $`x`$. On $`[\frac14,0.35]`$ we have $`d\le1.105`$ and $`h\ge1.675`$, on $`[0.35,1/\sqrt3]`$ we have $`d\le1.155`$ and $`h\ge1.765`$. Both quotients are below $`0.661`$, and $`0.661^3\lt 0.29`$.
- $`m(1-t)\ge0.1`$. Write $`m(1-t)=2b\,c_1\,t\,\frac{r^3d^2}{r^2+rd+d^2}`$ with $`c_1=\frac{b+\sqrt3}{8h^2}\big(1+\frac4{h(h+2)}\big)`$. The last quotient grows with $`r`$ and with $`d`$, and $`c_1`$ decreases in $`b`$. If $`x\le1/\sqrt3`$ the value is at least $`2\cdot1.28\cdot0.162\cdot0.86\cdot0.364\gt 0.12`$, otherwise at least $`2\cdot1.73\cdot0.101\cdot0.86\cdot0.46\gt 0.13`$.

The errors are at most as follows (abs is absolute, all others are relative).

| quantity | error | reason |
|---|---|---|
| $`r^2=x^2+1`$ | 3.5 | $`4x/(1+x^2)\le2`$, then $`\frac12+1`$ |
| $`r`$ | 3.75, abs 5.31 | half, plus 2 |
| $`b=\sqrt3+t(x+r-\sqrt3)`$ | abs 18.5, relative 14.5 | abs: $`x+r`$ 9.74, minus $`\sqrt3`$ 12.17, times $`t`$ 14.22, plus $`\sqrt3`$ 18.4 |
| $`d=b-x`$ | abs 22, relative 21.4 | $`18.5+2+1.42`$, divided by $`1.03`$ |
| $`h^2`$, $`h`$ | 20.5, 12.3 | $`2b/h^2\le1`$, then two operations. Half, plus 2 |
| $`r^3`$, $`h^3`$, $`d^3`$ | 8.3, 33.8, 66.2 | products |
| $`c_1`$ | 88.5 | numerator $`15.5+22.5+1`$, denominator $`33.8+13.3+1`$, quotient 1 |
| $`m(1-t)`$ | 209 | $`b\,d\,d`$ 59.3, times $`c_1`$ 148.8, times $`t`$ 152.2, times $`r^3`$ 161.5, denominator 45.8, quotient 1 |
| $`\frac1{r^3}-\frac18`$ | 15.4 | $`9.3`$ times $`1/(1-r^3/8)\le1.55`$, plus 1 |
| $`1-q`$ | 42.5 | $`101`$ times $`q/(1-q)\le0.41`$, plus 1 |
| $`n`$ | 113 | $`x\,d\,d`$ 52.8, times the last but one 69.2, divided by the last 112.7 |
| $`\mathsf g^{-1}_{11}=\frac{1-t}{m(1-t)}+\frac{r^2}2`$ | 250 | $`2/(0.1\cdot0.53)\lt 38`$ from the error of $`t`$, then $`1+209+1+1`$ |
| $`\mathsf g^{-1}_{12}=\frac{1+xb}2`$ | 26 | $`8+14.5+1+1`$ |
| $`\mathsf g^{-1}_{22}=\frac1n+\frac{h^2}2`$ | 116 | $`113+1+1`$ |

(A running error count by a program on a grid of $`2.1\cdot10^6`$ shapes gives at most 77, 10 and 54 units for the three entries.) The determinant of $`\mathsf g^{-1}`$ has a relative error of at most $`2(250+116+1)+1\cdot(2\cdot26+1)+1=788`$ units, because the product of the diagonal entries is below twice the determinant. So the entries of $`\mathsf g`$ have relative errors of at most $`788+250+1\lt 1100`$ units.

*Count for the entries of $`R`$.* The same rules apply to the four entries of $`A`$ and $`B`$. Here $`\mathsf s=1`$ for $`A`$, $`\mathsf s=-1`$ for $`B`$, $`c=\frac12+\frac32\mathsf s`$, and $`L=(1-t)(\frac n{h^3}+\frac14)+\frac{m(1-t)}{r^3}`$. The ranges give $`n\le1.75`$ (since $`x(\frac1{r^3}-\frac18)\le0.31`$), $`1/r^3\le0.92`$, $`1/d^3\le0.92`$, $`h^3\ge4.28`$, $`bx/r^2\le1.25`$, $`L\ge0.0459`$, $`(1-t)/L\le1.73`$ and $`m(1-t)/L\le2.83`$. The error of $`L`$ is at most 251 units relative. In it $`m(1-t)/r^3`$ has 219 units, and the error of $`1-t`$ has size at most $`2.14`$ and contributes $`2.14\cdot0.66/0.0459\lt 31`$. Let $`p_x=\frac{x^2-1}{r^2}`$, $`p_b=\frac{b^2-1}{h^2}`$. The brackets in the entries have the following sizes (sums of absolute values) and absolute errors.

| bracket | size | error |
|---|---|---|
| $`\frac{nc}{d^3}+\frac{3\mathsf sp_x+1}{r^3}`$ | 6.9 | 660 |
| $`\frac12+\frac32\mathsf sp_x-3\mathsf s\frac{x^2}{r^2}`$ | 3.5 | 60 |
| $`\frac1{h^3}(\frac12+\frac32\mathsf sp_b-3\mathsf s\frac{bx}{h^2})-\frac c{d^3}`$ | 2.7 | 200 |
| $`\frac1{r^3}(\frac12+\frac32\mathsf sp_x-3\mathsf s\frac{bx}{r^2})-\frac c{d^3}`$ | 6.9 | 290 |

The first diagonal entry has an error of at most $`21.8\cdot2.14\cdot6.9+1.73(6.9\cdot255+660)+3.5\cdot474+60+20\lt 6300`$. The entry with $`n`$ has at most $`21.8\cdot2.14\cdot1.75\cdot2.7+1.73\cdot1.75(2.7\cdot368+200)\lt 3900`$. The entry with $`m`$ has at most $`2.83(6.9\cdot463+290)\lt 9900`$. The second diagonal entry has at most $`5100`$. (The running count on the grid gives at most 1604 for all entries.) So the error matrix of a $`2\times2`$ block has Frobenius norm at most $`2\cdot9900`$ units. The change to the frame $`O`$ multiplies it by at most $`\|O\|_F\|O^{-1}\|_F`$. At a node $`O^{-1}=(I+\mathcal X)O^T\mathsf G`$, so this factor is at most $`20\,\kappa_W`$ by the first check of this part. Since $`\kappa_W\lt 2`$ the error of the frame matrix is below $`20\cdot2\cdot2\cdot9900\,u_4\lt 10^{-28}`$.

*From $`\mathsf g`$ to $`K_{\mathsf{PP}}`$.* Each entry of the computed $`H=O^T\mathsf GO`$ has an absolute error below $`20\cdot1110\,u_4\lt 2.2\cdot10^{-30}`$, and a $`2\times2`$ block has an error of norm below $`4.4\cdot10^{-30}`$. On the real box $`\|H^{-1}\|=\|I+\mathcal X\|\le1+\epsilon\lt 2`$, because $`\mathcal X`$ is symmetric and its norm is its spectral radius. So the computed $`H^{-1}`$ has an error of norm below $`4\cdot4.4\cdot10^{-30}\cdot1.01+10^{-31}\lt 2\cdot10^{-29}`$. With the weights, which multiply an entry by at most $`s_{max}^2\lt 2.83`$, the error of a block of $`H`$ or $`H^{-1}`$ has norm below $`2\cdot2.83\cdot2\cdot10^{-29}\lt 1.2\cdot10^{-28}`$. The proof of Lemma 12 bounds the norms of $`H`$ and $`H^{-1}`$ with the weights by $`\kappa_W`$. So the computed $`K_{\mathsf{PP}}`$ has an error of norm at most $`\epsilon_2\kappa_W\|N\|`$ with $`\epsilon_2=3\cdot10^{-28}`$. This includes the few operations of the products.

*(b) $`k\le3`$.* An error $`\mathsf E`$ of $`K_{\mathsf{PP}}`$ changes $`\wedge^kK_{\mathsf{PP}}`$ by at most $`\sum_{j\ge1}\binom kj\|\mathsf E\|^j\|\wedge^{k-j}K_{\mathsf{PP}}\|`$ in norm (expand the $`k`$-fold tensor power on antisymmetric tensors. A term with $`j`$ factors $`\mathsf E`$ has norm at most $`\|\mathsf E\|^j\|\wedge^{k-j}K_{\mathsf{PP}}\|`$, because an antisymmetric tensor is also antisymmetric in the other $`k-j`$ places). So $`e_k`$ changes by at most $`\binom4k\|\wedge^kN\|`$ times this number, which is below $`\binom4k10^{-27}\|\wedge^kN\|\|N\|\|\wedge^{k-1}N\|\kappa_W^k`$ plus terms with a factor $`3\cdot10^{-55}`$ in place of $`10^{-27}`$ and two or three factors $`\mathsf E`$. They are covered by the larger number below. The arithmetic itself adds a relative error below $`100\,u_4`$ of the sums of the absolute values of all products. These sums are at most $`23\|N\|^2\kappa_W`$, $`400\|N\|^4\kappa_W^2`$ and $`1700\|N\|^6\kappa_W^3`$. (An entry of $`K_{\mathsf{PP}}`$ is a sum of products with absolute sum at most $`\sqrt2\kappa_W\|N\|`$, because a $`2\times2`$ block of $`N`$ has Frobenius norm at most $`\sqrt2\|N\|`$. There are 16 products in $`e_1`$. An entry of $`G`$ has absolute sum at most $`4\sqrt2\kappa_W\|N\|^2`$, and $`e_2`$ is a sum of 12 products of two such entries. And $`e_3`$ is a sum of 16 products of two minors with 6 terms each, that is at most $`16\cdot6\cdot6\cdot2\sqrt2`$.) So the error of $`e_k`$ is at most $`\binom4k`$ times

```math
10^{-26}\|\wedge^kN\|\|N\|\|\wedge^{k-1}N\|\kappa_W^k+10^{-28}\|N\|^{2k}\kappa_W^k .
```

For $`k=1`$ the first term alone is enough.

*(c) $`k=4`$.* For $`e_4=\det N_{\mathsf{PP}}\det K_{\mathsf{PP}}`$ the second term would be too crude. Each determinant is computed by Gaussian elimination with row pivoting. The computed product of the pivots is $`(1+\epsilon_1)\det(\mathsf A+\mathsf E)`$ with $`|\epsilon_1|\le5u_4`$. The multipliers are at most 1 and the entries grow at most by the factor 8, so $`\|\mathsf E\|\le2^{10}u_4\|\mathsf A\|`$ in the frame $`O`$. The change to the frame of Section 6.4 multiplies the norms of $`\mathsf A`$ and $`\mathsf E`$ by at most $`s_{max}^2`$ each, so there $`\|\mathsf E\|\le2^{10}s_{max}^4u_4\|\mathsf A\|\lt 10^{-30}\|\mathsf A\|`$. With (a) both matrices have errors of norm at most $`\epsilon_2`$ times $`\|N\|`$ or $`\kappa_W\|N\|`$, up to a factor $`1.01`$. From $`|\det(\mathsf A+\mathsf E)-\det\mathsf A|\le\sum_{j\ge1}\binom4j\|\mathsf E\|^j\|\wedge^{4-j}\mathsf A\|`$ and $`\|\wedge^2N\|\le\|N\|^2`$ the errors of the two determinants are at most $`\mathsf e`$ and $`\kappa_W^4\mathsf e`$ with

```math
\mathsf e=1.3\cdot10^{-27}\|N\|\|\wedge^3N\|+6\cdot10^{-55}\|N\|^4 .
```

So the error of $`e_4`$ is at most $`\kappa_W^4(2\|\wedge^4N\|\mathsf e+\mathsf e^2)`$. The program uses the larger number

```math
\kappa_W^4\big(\|\wedge^4N\|(10^{-26}\mathsf a_1+10^{-53}\mathsf a_2)+10^{-53}\mathsf a_1^2+10^{-107}\mathsf a_2^2\big),\quad\mathsf a_1=\|N\|\|\wedge^3N\|,\ \mathsf a_2=\|N\|^4 .
```

*(d) Band 31.* The invariants of $`N(u)`$ and $`F_A+F_B`$ are computed in the same way. The projectors come from the entries of $`R`$ in double-double precision. The program checks that the gap between the two eigenvalues of $`A`$, and of $`B`$, is above $`0.4`$ on the box. So the projectors have errors below $`10^{-27}`$. The program allows $`10^{-26}(16\kappa_W\mathsf n^2)^k`$ with the bound $`\mathsf n`$ for $`\|F_A\|`$ and $`\|F_B\|`$. This covers the bound of (b) with $`\|F_A+F_B\|\le2\mathsf n`$ and the errors of the projectors. The errors of $`N_1`$ and $`N_2`$ enter as follows. The truncation gives $`\mathsf t_k`$ as above. The rounding changes $`F_A`$ and $`F_B`$, and so their sum, by an operator of norm at most $`\varrho_r`$ and $`2\varrho_r`$ times $`\mathsf n`$. For $`k=2`$ the exterior power therefore changes by at most $`2\cdot2\varrho_r\cdot2(1+\mathsf t_1)+(2\varrho_r)^2=8\varrho_r(1+\mathsf t_1)+4\varrho_r^2`$ times $`\mathsf n^2`$.

*Coefficients.* If the node values have errors at most $`\varepsilon`$, then the sum of the absolute errors of the Chebyshev coefficients is at most $`\sqrt{8n_x^2n_z}\,\varepsilon`$. This follows from the discrete orthogonality relation $`\sum|c|^2\le\frac8{n_x^2n_z}\sum|\text{values}|^2`$ and the Cauchy-Schwarz inequality.

*Change to coefficients and bisection.* The products of $`e_k`$ with the weights, the change to Chebyshev coefficients and the bisection of Section 6.8 are done in quadruple precision with the unit $`u_4=2^{-113}`$. Let $`\Sigma_k`$ be the sum of the absolute coefficients of $`p_k`$. The program adds $`10^{-12}\Sigma_k`$ to $`\mathsf l_k`$ for the first two operations, and subtracts $`4\cdot10^{-13}(j+1)\Sigma_k`$ from the lower bound on a leaf after $`j`$ bisections. The true errors are much smaller. In the certificate $`n\le80`$ for every number of nodes, and $`\mathsf M=n_x^2n_z\lt 1.7\cdot10^5`$. We use that the functions $`\exp`$, $`\cos`$ and $`\arccos`$ of the library libquadmath have relative errors below $`5u_4`$.

(i) *Change to coefficients.* For one variable the matrix is $`V_{ij}=\frac{2-\delta_{i0}}n\cos\frac{\pi m}{2n}`$ with $`m=i(2j+1)`$ reduced modulo $`4n`$ in integers. The angle is below $`2\pi`$ and has an error below $`26u_4`$, so $`V_{ij}`$ has an error below $`\frac2n40u_4`$. The absolute column sums of $`V`$ are at most 2. A sum of $`n`$ products has an error of at most $`(n+2)u_4`$ times the sum of the absolute products. So the application of $`V`$ to an array $`v`$ has an error of at most $`(2(n+2)+80)u_4\|v\|_1\le244u_4\|v\|_1`$ in the norm $`\|v\|_1=\sum|v|`$. It multiplies this norm by at most 2. After the three variables the error is at most $`3\cdot4\cdot244u_4\|v\|_1`$ up to terms of second order. Here $`v`$ are the values of $`p_k`$ at the nodes, so $`\|v\|_1\le\mathsf M\Sigma_k`$, and the error is below $`5\cdot10^{-26}\Sigma_k`$. The weights have relative errors below $`10^{-30}`$, which changes the coefficients by less than $`\sqrt{8\mathsf M}\,10^{-30}\Sigma_k\lt 2\cdot10^{-27}\Sigma_k`$.

(ii) *One bisection.* The matrix is $`H_{ij}=\sum_kV_{ik}\cos j\theta_k`$ with $`\theta_k=\arccos y_k`$, $`y_k=(x_k\pm1)/2`$ and the nodes $`x_k`$. The error of $`y_k`$ is below $`12u_4`$. Since $`1-|y_k|\ge\sin^2\frac\pi{4n}`$ we have $`\sin\theta_k\ge\sin\frac\pi{4n}\ge\frac1{2n}`$. So $`\theta_k`$ has an error below $`(24n+16)u_4`$, and $`\cos j\theta_k`$ has an error below $`(24n^2+20n+10)u_4\lt 1.6\cdot10^{-29}`$. Hence $`H_{ij}`$ has an error below $`10^{-28}`$. The absolute column sums of $`H`$ are at most $`\sqrt{2n}`$, because $`T_j((y\pm1)/2)`$ is bounded by 1 and has coefficients with $`\sum c^2\le2`$. So the application of $`H`$ to coefficients $`q`$ has an error of at most $`(n10^{-28}+(n+2)u_4\sqrt{2n})\|q\|_1\lt 10^{-26}\|q\|_1`$ in the sum of the absolute values. Let $`\mathsf S`$ be the maximum of the absolute value of the polynomial with the coefficients $`q`$ on its leaf. Then $`\|q\|_1\le\sqrt{8\mathsf M}\,\mathsf S\lt 1200\,\mathsf S`$ by the same inequality as above.

(iii) *Many bisections.* The error of one bisection is a polynomial on the new leaf whose absolute value is at most the sum of its absolute coefficients. On smaller leaves this maximum cannot grow. So the errors of the steps add up and are not amplified. By induction $`\mathsf S\le1.001\,\Sigma_k`$ on every leaf, and after $`j\le90`$ bisections the stored polynomial differs from $`p_k`$ on the leaf by at most $`j\cdot1.3\cdot10^{-23}\Sigma_k\lt 1.2\cdot10^{-21}\Sigma_k`$. (The program stops with a failure if more than 90 bisections are needed.) The lower bound of Section 6.8 is applied to the stored polynomial. The sums are formed in quadruple precision. The final conversions, the subtraction and the comparison are done in double precision. The accepted lower bounds are at most $`1.001\,\Sigma_k`$, so this adds less than $`10^{-15}\Sigma_k`$. Together all this is far below the two allowances. `src/test_checker.cpp` compares the matrices for all sizes up to 82, and whole polynomials with up to 40 bisections, with the three term recurrence. The errors are below $`10^{-30}`$ there.

### 6.8 The leaf test

Suppose (6) fails at a point of the box and the band. Then $`|f_k|\le\binom4ke^{2\Lambda_k\eta}\le\binom4ke^{2\Lambda_k\mathsf h}`$ there for $`k=1,\dots,4`$. Let $`\mathsf l_k`$ be this number plus the bounds of Sections 6.6 and 6.7. The cube $`[-1,1]^3`$ is bisected. On a leaf $`p_k`$ has Chebyshev coefficients $`c^{(k)}_{ijl}`$ in the leaf variables, and $`|p_k|\ge2|c^{(k)}_{000}|-\sum|c^{(k)}_{ijl}|`$. A leaf is accepted if this lower bound exceeds $`\mathsf l_k`$ for one $`k\le k_{max}`$. If all leaves are accepted then (6) holds at every point of the box and the band. (The matrix $`\mathcal H`$ has trace zero, so $`\Lambda_k\ge0`$.)

The bands have the end points $`-\log\beta=`$ 1.35, 1.45, 1.57, 1.73, 1.93, 2.2, 2.55, 3, 3.6, 4.4, 5.4, 6.8, 8.4, 10.2, 12.2 and then every 2 up to 46.2. These are 31 bands, numbered 0 to 30. Since $`e^{2\cdot1.35}\lt 15`$ they cover $`e^{-46.2}\le\beta\le15^{-1/2}`$.

### 6.9 The limit $`e\to1`$

Let $`0\lt \beta\le\beta_0=e^{-46.2}`$. This is band 31. Now $`g_s=10^{-10}`$, $`a_s=10^{-5}`$, and the junction is the real segment of length $`T=\log(a_sg_s/\beta)\ge T_0=46.2-15\log10`$. Let $`N_1^0,N_2^0`$ be the maps of parts 1 and 3 at $`\beta=0`$, that is with $`a\equiv0`$ in kind 1 and $`g\equiv0`$ in kind 2. They depend on the shape only.

**The model.** At $`a=g=\beta=0`$ the matrix of (5) is 
```math
\mathcal L_0=\begin{pmatrix}\frac12&I\\2R&-\frac12\end{pmatrix}.
```
It splits into the blocks of $`A`$ and $`B`$. If $`\varpi`$ is a simple eigenvalue of $`A`$ with spectral projector $`\mathsf p`$ then $`\pm\lambda`$, $`\lambda=\sqrt{\frac14+2\varpi}`$, are eigenvalues of $`\mathcal L_0`$, and the projector for $`\lambda`$ is

```math
\Pi=\frac1{2\lambda}\begin{pmatrix}(\lambda+\frac12)\mathsf p&\mathsf p\\2\varpi\mathsf p&(\lambda-\frac12)\mathsf p\end{pmatrix},
```

of rank one. Let $`\varpi_A,\varpi_B`$ be the larger eigenvalues of $`A,B`$, with $`\lambda_A,\lambda_B,\Pi_A,\Pi_B`$, and $`F_X=N_2^0\Pi_XN_1^0`$. The model is $`N\approx e^{\lambda_AT}F_A+e^{\lambda_BT}F_B`$. Put $`\Sigma=e^{\lambda_AT}+e^{\lambda_BT}`$ and $`u=e^{\lambda_AT}/\Sigma\in(0,1)`$. Then with $`N(u)=uF_A+(1-u)F_B`$

```math
e_1(G)=\Sigma^2\big(e_1[N(u)]+\text{error}\big),\qquad e_2(G)=e^{2(\lambda_A+\lambda_B)T}\big(e_2[F_A+F_B]+\text{error}\big).\tag{8}
```

Here $`e_k[N]=\operatorname{tr}(\wedge^kN_{\mathsf{PP}}\wedge^k(W^{-1}N^TW)_{\mathsf{PP}})`$. For the second formula note that $`\wedge^2(\mathsf aF_A+\mathsf bF_B)=\mathsf a\mathsf b\wedge^2(F_A+F_B)`$, because both matrices have rank one. The first main term is a polynomial of degree 2 in $`u`$. The difference $`\lambda_A-\lambda_B`$ changes sign in the set, so $`u`$ is kept as a variable.

**Size on the polyellipse.** At the centre, in the frame, the matrix $`\mathcal L_0`$ is a direct sum of the blocks 
```math
\begin{pmatrix}\frac12&s_i^2\\2d_i/s_i^2&-\frac12\end{pmatrix}.
```
Consider the circle of radius 1 around $`\lambda`$ for the larger eigenvalue $`d`$ of the block $`A`$, with $`s^2=\sqrt{2d}`$. On it the resolvent of the first block has norm at most $`\max(1,\frac1{2\lambda-1})`$. The resolvent of the other block, with eigenvalue $`d'`$ and weight $`s'`$, has norm at most $`\frac{z+\nu}{z^2-|\frac14+2d'|}`$ with $`z=\lambda-1`$ and $`\nu=\frac12+\max(s'^2,2|d'|/s'^2)`$. Let $`\mathsf m`$ be the maximum of these. On $`\mathcal B_\rho`$ the block $`A`$ of $`\mathcal L_0`$ deviates by at most $`2\delta_R`$. If $`2\delta_R\lt 1/\mathsf m`$, checked by the program, the circle stays in the resolvent set and contains exactly one eigenvalue, so $`\Pi_A`$ is analytic and $`\|\Pi_A\|\le\mathsf P_A:=(1/\mathsf m-2\delta_R)^{-1}`$. The same holds for $`B`$. The chain bounds of Section 6.5 with $`b=0`$, where only $`R`$ varies, give $`n^{(k)}_1,n^{(k)}_2`$. So on $`\mathcal B_\rho\times[0,1]`$

```math
|e_1[N(u)]|\le4\kappa_W\big(n_1^{(1)}n_2^{(1)}\max(\mathsf P_A,\mathsf P_B)\big)^2,\qquad|e_2[F_A+F_B]|\le6\kappa_W^2\big(n_1^{(2)}n_2^{(2)}\mathsf P_A\mathsf P_B\big)^2 .
```

We interpolate with $`n_x`$ nodes in $`x`$ and $`t`$ and 3 nodes in $`u`$. The interpolation in $`u`$ is exact, and its operator norm is $`\frac53\lt 2`$. As in Lemma 15 the error is at most $`32M\,S_{\rho_x}\mathsf t_x`$ for a bound $`M`$.

**Eigenvalues on the real box.** On each of $`8\times8`$ subboxes the eigenvalues of $`A`$ and $`B`$ lie within the deviation of $`R`$ of those at the centre of the subbox (Bauer-Fike for a matrix that is symmetric at the centre). The program checks that the larger and the smaller eigenvalues are separated and that the smaller ones are below $`\frac12`$ in modulus. This gives ranges of $`\lambda_A,\lambda_B`$, a lower bound $`\lambda_*`$ of both, and a range $`[u_0,u_1]`$ of $`u`$. If $`\lambda_A-\lambda_B\ge\omega\gt 0`$ on the box then $`u\ge(1+e^{-\omega T_0})^{-1}`$ for all $`T\ge T_0`$. The case $`\lambda_B-\lambda_A\ge\omega\gt 0`$ is the same, and otherwise the end point $`0`$ or $`1`$ is used.

**Error of the model.** Fix a real shape and use the frame of Section 6.4 built from this shape instead of the centre. In this frame each block of $`\mathcal L_0`$ for a larger eigenvalue is symmetric with eigenvalues $`\pm\lambda`$, and for a smaller eigenvalue $`\varpi'`$, $`|\varpi'|\lt \frac12`$, the block 
```math
\begin{pmatrix}\frac12&1\\2\varpi'&-\frac12\end{pmatrix}
```
 has a symmetric part with largest eigenvalue $`\sqrt{\frac14+\frac14(1+2\varpi')^2}\le\mu`$. The program checks $`\mu\lt \lambda_*`$. The norms $`\|\Pi_A\|=\|\Pi_B\|=1`$. At this shape $`\mathcal X=0`$ in this frame, so Lemma 12 holds with $`\kappa_W=1`$.

*Change of frame.* Let $`V`$ be the change from the centre frame to this frame. Then $`\|V\|\|V^{-1}\|\le\kappa_D`$ with

```math
\kappa_D=\Big(\mathsf q\nu_0+\tau_0\mathsf q\,\max_is_i\Big)^2,\quad\mathsf q=\Big(\frac{d_*}{d_*-\delta}\Big)^{1/4},\quad\nu_0=(1-\epsilon')^{-1/2},\quad\tau_0=\frac{\nu_0\delta}{\Gamma_*-\delta}\cdot\frac{1+\epsilon'}{1-\epsilon'} .
```

Here $`\delta`$ bounds $`\|\hat R-\hat R_c\|`$ on the real box, $`d_*`$ is the smaller of the two larger centre eigenvalues, $`\Gamma_*`$ the smallest gap inside $`A_c`$ and $`B_c`$ and $`\epsilon'`$ the bound of Section 6.4 for $`\|\mathcal X\|`$ on the real box. The deviation without weights is the right one here, because the relation used in the proof contains no weights. *Proof.* The columns $`\mathsf w`$ of $`\Omega=O_c^{-1}O`$ are eigenvectors of $`\mathrm{diag}(d)+\mathcal X`$, $`\|\mathcal X\|\le\delta`$. So the component along the other centre eigenvector is at most $`\delta\|\mathsf w\|/(\Gamma_*-\delta)`$. The relation $`\Omega^TH\Omega=I`$ with the $`H`$ of Lemma 12 gives $`\|\Omega\|,\|\Omega^{-1}\|\le\nu_0`$ and $`|\det\Omega|\ge1-\epsilon'`$ for each $`2\times2`$ block, which bounds the off-diagonal entries of $`\Omega^{-1}`$. The weights $`s_i`$ of the smaller eigenvalues are 1 at the centre and at the point. The weights of the larger ones differ by a factor at most $`\mathsf q`$. So the diagonal part of $`V`$ and of $`V^{-1}`$ is at most $`\mathsf q\nu_0`$ and the off-diagonal part at most $`\tau_0\mathsf q\max s_i`$. $`\square`$

*Junction.* On the junction the matrix of (5) is $`\mathcal L_0`$ plus a term whose integral over the junction is at most

```math
\delta_J=\kappa_D\big(2g_sn_J+g_s^2(n_A+4n_I)+(a_s^2(1+\beta_0^2)+2\beta_0)(n_R+\delta_R)\big).
```

Indeed $`\int g\,dw\le g_s`$, $`\int g^2dw\le\frac12g_s^2`$ and $`\int a^2dw\le\frac12a_s^2`$, and $`2\beta^2T\le2\beta_0`$ since $`\beta T\le1`$. The $`k`$ largest growth rates of the symmetric part of $`\mathcal L_0`$ add up to $`\max(\lambda_A,\lambda_B)`$ for $`k=1`$ and to $`\lambda_A+\lambda_B`$ for $`k=2`$. By Gronwall $`\|\wedge^kU-\wedge^ke^{T\mathcal L_0}\|`$ is at most $`e^{k\delta_J}-1`$ times the exponential of $`T`$ times this sum. The parts of $`\wedge^ke^{T\mathcal L_0}`$ not in the model are smaller than the same exponential by the factor $`e^{-(\lambda_*-\mu)T}`$.

*Ends.* $`N_1`$ and $`N_2`$ for $`0\lt \beta\le\beta_0`$ differ from $`N_1^0,N_2^0`$ cell by cell by at most $`\varepsilon_c=\frac18\delta_ce^{(L_m+2\delta_c+1)/8}`$, where $`\delta_c`$ bounds the change of the coefficient matrix and $`L_m`$ its norm. Here $`a\le\beta_0/g_s`$ in part 1 and $`g\le\beta_0/a_s`$ in part 3. Lemma 13 (ii) turns this into bounds $`\mathsf d_1,\mathsf d_2`$ for the changes of $`\wedge^kN_1`$, $`\wedge^kN_2`$. Let $`\mathsf n_1,\mathsf n_2`$ be the chain bounds of $`\wedge^kN_1^0`$, $`\wedge^kN_2^0`$ on the real box. All four are multiplied by $`\kappa_D^k`$. Then the relative error of $`\wedge^kN`$ is at most

```math
\mathsf D_k=\mathsf d_2e^{k\delta_J}(\mathsf n_1+\mathsf d_1)+\mathsf n_2e^{k\delta_J}\mathsf d_1+\mathsf n_1\mathsf n_2\big(e^{k\delta_J}-1+e^{-(\lambda_*-\mu)T_0}\big),
```

relative to $`\Sigma`$ for $`k=1`$ and to $`e^{(\lambda_A+\lambda_B)T}`$ for $`k=2`$. The errors in (8) are at most $`\binom4k(2\mathsf n_1\mathsf n_2\mathsf D_k+\mathsf D_k^2)`$, by the argument of Lemma 12 with $`\kappa_W=1`$. (In the bound for the rounding errors of the node values the program keeps the factor $`\kappa_W`$ of the real box in the centre frame. This only enlarges the bound.)

**Test.** If (6) fails, then the two main terms in (8) are at most $`4\Sigma^{-2}\le4e^{-2\lambda_*T_0}`$ and $`6e^{-2(\lambda_A+\lambda_B)T_0}`$ in modulus, up to the errors. The bisection of Section 6.8 in $`(x,t,u)\in box\times[u_0,u_1]`$ shows that on every leaf one of the two is larger. The bounds do not depend on $`\beta`$, so this covers all $`0\lt \beta\le\beta_0`$ at once.

### 6.10 Result of the check

The certificate `exceptional_boxes.txt` has 5610 lines. Each line is a rectangle of cells, a band, and the parameters $`\rho_x,\rho_z,n_x,n_z`$, the order and $`k_{max}`$. The program `src/check_exceptional.cpp` tests every line as described. All lines pass (`runs/check_exceptional.txt`), 30 of them with the second attempt of Section 6.7 (these lines end with the word `second`). Claim 4 of `verify.py` checks with integers that in each of the 32 bands the rectangles cover all 66194 exceptional cells. Each rectangle is enlarged by $`10^{-12}`$ before the test, so its boundary is included. This proves

**Proposition 16.** For every shape in an exceptional cell and every $`7/8\le e\lt 1`$ the matrix $`M`$ has a multiplier of modulus greater than one.

## 7. End of the proof

Let $`7/8\lt e\lt 1`$ and $`0\lt x\lt \sqrt3`$, $`0\lt t\lt 1`$. If $`x\le1/4`$ or $`x\ge1`$ or $`\det R\lt 0`$, use P1. Otherwise $`1/4\lt x\lt 1`$. If $`t\le0.86`$ or $`(x,t)\in[0.5,0.65625]\times[0.86,0.92]`$, use Section 4. If $`t\ge1-\ell(x)`$, use Section 5. In all other cases $`(x,t)\in\mathcal E`$, and Proposition 16 applies. This proves the Theorem. $`\square`$

## 8. Role of the programs

The proof uses finite checks. They are done by two programs.

*`verify.py`, claims 1 to 3.* They rely on IEEE double precision arithmetic with outward rounding (class `IV`), on remainder bounds with a factor $`4\cdot10^{-15}`$ per operation (classes `TM` and `M`) and on the allowance of Section 4. Claims 1 and 3 are always complete. Claim 2 is complete with the argument `full` (log `runs/verify_full.txt`). The default run repeats it on a sample of boxes.

*`src/check_exceptional.cpp`.* It does the complete test of Section 6. The bounds are computed in double precision with small extra factors where a bound is formed, the node values in double-double precision, and the change to Chebyshev coefficients and the bisection in quadruple precision, with the error bounds of Section 6.7. This is floating point arithmetic with derived error bounds, not interval arithmetic. `verify.py` (claim 4) checks the cover exactly, compares the log of this program with the certificate line by line, and repeats the test for a sample of the lines with a second implementation in numpy. That second implementation uses the same formulas for the frames and the bounds, so it tests the code and not the formulas. It works in double precision without a bound for the rounding at the nodes. It was also run on all lines (`runs/numpy_all.txt`). For each line the sizes $`S_k`$ (the sums of the absolute Chebyshev coefficients) of the two programs are compared. In band 31 only $`S_2`$ is compared, because $`S_1`$ depends on the range of the third variable $`u`$ and the two programs choose this range differently.

Claim 5 compares the reduced equation and the invariants of $`G`$ with the unreduced 16-dimensional variational equations, the enclosures with 50-digit arithmetic, the identity $`K_f=W_f^{-1}N_f^TW_f`$ and the constant $`\kappa_W`$ of Lemma 12 with direct values at shapes away from the centres of boxes, the bound (7) with values at random complex points and the model of Section 6.9 with the propagator. `src/test_checker.cpp` compares the bounds of Sections 6.4, 6.5 and 6.7 with separately computed values, among them the whole double-double propagator $`N`$ at a node with the same propagator in quadruple precision (`runs/test_checker.txt`). `src/deep_test.py` compares $`e_1`$ and $`e_2`$ at $`-\log\beta`$ from 3 to 45 with a direct integration in other variables and with another integrator, where $`N^{-1}`$ comes from a backward integration (`runs/deep_test.txt`). Claim 6 shows that wrong input is rejected. Claims 5 and 6 are tests and not parts of the proof.
