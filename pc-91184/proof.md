# The sharp centre-of-mass tolerance of a monostable tetrahedron at density contrast 1000

## 0. Statement

**Setting.** $`K\subset\mathbb R^3`$ is a solid nondegenerate tetrahedron with diameter $`D`$ (its longest edge). The density $`\rho`$ is measurable with $`1\le\rho\le1000`$ almost everywhere, and $`p`$ is the centre of mass. A number $`r\ge0`$ is *feasible* if some $`K`$, $`\rho`$ and face $`F`$ have this property: every $`q`$ with $`|q-p|\le rD`$ lies strictly inside $`K`$, its projection onto the plane of $`F`$ lies in the relative interior of $`F`$, and its projection onto each other face plane lies outside that closed triangle. $`B(1000)`$ is the supremum of the feasible $`r`$.

**Theorem.** Let $`r^*`$ be the last coordinate (divided by 1000) of the unique solution of the system of eight equations (5.1), (5.2) in the box of Claim 1. Then

```math
B(1000)=r^*=0.000493360699966073657959794058794716\ldots
```

1. Every $`r\lt r^*`$ is feasible.
2. $`r^*`$ is not feasible, so the supremum is not attained. In particular $`r=1/2000`$ is not feasible.
3. Up to similarity (reflections included) and relabelling there is exactly one shape whose own supremum of tolerated radii equals $`r^*`$. For every other shape that supremum is smaller. The limit shape has relative edge lengths (vertices $`v_0,\dots,v_3`$, stable face opposite $`v_2`$)

| edge | $`v_1v_2`$ | $`v_0v_1`$ | $`v_2v_3`$ | $`v_1v_3`$ | $`v_0v_2`$ | $`v_0v_3`$ |
|---|---|---|---|---|---|---|
| length / $`D`$ | 1 | 0.752825151624 | 0.517654892338 | 0.501719271742 | 0.275068847104 | 0.261879078123 |

   The density is 1000 where $`\lambda_0-2.309227252\,\lambda_1-22.350680645\,\lambda_2+0.477555332\,\lambda_3\gt 0`$ and 1 elsewhere, in barycentric coordinates $`\lambda_i`$. (Table and cut are rounded to the digits shown.)

The proof reduces the question to an inequality on a five dimensional box (Sections 1 to 5). That inequality is proved by a finite certificate that `verify.py` checks with outward rounding (Sections 6 and 7).

**Claims checked by `verify.py`.**

- Claim 1. The system (5.1), (5.2) has exactly one solution in a box of half-width $`10^{-7}`$, and $`r^*`$ has the value above.
- Claim 2. Every $`r\lt r^*`$ is feasible (Section 5).
- Claim 3. The chain pattern of Section 2 is impossible for density cap 1000.
- Claim 4. No shape outside a small cube $`Q`$ around the limit shape tolerates the radius $`0.00049336069996607\lt r^*`$ (Section 6).
- Claim 5. No shape inside $`Q`$ tolerates $`r^*`$ (Section 6.5).
- Claim 6. The theorem, which follows from Claims 1 to 5 (Section 7).

## 1. Arrows

Let $`v_0,\dots,v_3`$ be the vertices, $`\lambda_i`$ the barycentric coordinates, $`g_i=\nabla\lambda_i`$, and call the face opposite $`v_i`$ face $`i`$. Then $`\sum g_i=0`$ and any three of the $`g_i`$ are linearly independent. Conversely, three independent vectors $`g_0,g_1,g_2`$ are the gradients of a tetrahedron with $`v_3=0`$ and $`v_0,v_1,v_2`$ the dual basis. Put $`k_{ij}=g_i\cdot g_j/|g_i|^2`$.

For $`q`$ in the interior of $`K`$ write $`q_i=\lambda_i(q)\gt 0`$. The projection of $`q`$ onto the plane of face $`i`$ is $`q-q_ig_i/|g_i|^2`$, and its $`j`$-th coordinate is $`q_j-k_{ij}q_i`$. So the projection is outside the closed triangle $`i`$ exactly when $`k_{ij}q_i\gt q_j`$ for some $`j\ne i`$. We then write $`i\to j`$ at $`q`$. The projection is in the relative interior of face $`i`$ exactly when $`k_{ij}q_i\lt q_j`$ for all $`j\ne i`$.

**Lemma 1.** (a) If $`i\to j`$ at $`q`$, then $`g_i\cdot g_j\gt 0`$ and $`q_j/|g_j|\lt q_i/|g_i|`$. (b) Let $`h\ge0`$. The arrow $`i\to j`$ holds at every point of the closed ball of radius $`h`$ around $`p`$ if and only if

```math
k_{ij}p_i-p_j\gt h\,\frac{|g_i\times g_j|}{|g_i|}.
```

*Proof.* (a) $`0\lt q_j\lt k_{ij}q_i`$ gives $`g_i\cdot g_j\gt 0`$, and by Cauchy's inequality $`k_{ij}q_i\le|g_j|q_i/|g_i|`$. (b) The function $`q\mapsto k_{ij}q_i-q_j`$ is affine with gradient $`k_{ij}g_i-g_j`$. Its minimum on the ball is $`k_{ij}p_i-p_j-h|k_{ij}g_i-g_j|`$. The vector $`g_j-k_{ij}g_i`$ is the component of $`g_j`$ orthogonal to $`g_i`$, so its length is $`|g_i\times g_j|/|g_i|`$. $`\square`$

## 2. Two patterns, and the chain is impossible

**Lemma 2.** Let $`r`$ be feasible with $`K,\rho,F`$. After a relabelling of the vertices, one of the following two sets of three arrows holds at every point of the ball of radius $`rD`$ around $`p`$:

```math
\text{(I)}\quad 0\to1,\ 1\to2,\ 3\to2,\qquad\qquad \text{(II)}\quad 0\to1,\ 1\to2,\ 2\to3 .
```

*Proof.* Let $`\Gamma`$ be the graph on $`\{0,1,2,3\}`$ with an edge $`ij`$ when $`g_i\cdot g_j\gt 0`$. It depends on the shape only.

*Degrees.* $`\sum_{j\ne i}g_i\cdot g_j=-|g_i|^2\lt 0`$, so each vertex has degree at most 2.

*No four-cycle.* If $`ij,jk,kl,li`$ were edges, then $`(g_i+g_k)\cdot(g_j+g_l)\gt 0`$. But $`g_j+g_l=-(g_i+g_k)`$, a contradiction.

Fix a point $`q`$ of the ball. Each of the three faces $`i\ne F`$ has an arrow $`i\to j`$ at $`q`$, and by Lemma 1(a) it runs along an edge of $`\Gamma`$ and strictly decreases $`q_i/|g_i|`$. Two arrows cannot use the same edge in opposite directions, so $`\Gamma`$ has at least three edges. A graph on four vertices with at least three edges, degrees at most 2 and no four-cycle is a path or a triangle plus an isolated vertex. In the second case the isolated vertex has no arrow, so it is $`F`$. Then the three arrows map the triangle to itself, and following them gives a cycle with strictly decreasing values, which is impossible. So $`\Gamma`$ is a path with three edges, and each edge carries exactly one of the three arrows. Following arrows must end at $`F`$. So every edge points towards $`F`$. The arrows are therefore determined by $`\Gamma`$ and $`F`$, and they are the same at every $`q`$ of the ball. Label the path $`0,1,2,3`$ in order. If $`F`$ is an inner vertex we may take $`F=2`$, which is (I). If $`F`$ is an end vertex we may take $`F=3`$, which is (II). $`\square`$

**Lemma 3.** If the arrows (I) hold at every point of the ball of radius $`rD`$ around $`p`$ and that ball lies in the interior of $`K`$, then $`r`$ is feasible with $`F=2`$.

*Proof.* Faces 0, 1 and 3 are tipping faces at every $`q`$ of the ball. For face 2, Lemma 1(a) gives $`q_2/|g_2|\lt q_1/|g_1|\lt q_0/|g_0|`$ and $`q_2/|g_2|\lt q_3/|g_3|`$. So for $`j\ne2`$ we have $`k_{2j}q_2\le|g_j|q_2/|g_2|\lt q_j`$. Hence the projection onto face 2 is in its relative interior. $`\square`$

**Moments.** Let $`\mathbb E`$ be the uniform probability on the simplex of barycentric coordinates $`\lambda=(\lambda_0,\dots,\lambda_3)`$. An affine map has constant Jacobian, so with

```math
m_i=4\,\mathbb E[\rho\lambda_i],\qquad M=\sum_i m_i,\qquad p_i=m_i/M,
```

the set of moment vectors $`m`$ does not depend on the shape. Since $`\mathbb E\lambda_i=1/4`$, we have $`1\le m_i\le1000`$.

For $`q\in\mathbb R^4`$ let $`\Phi(q)=4\,\mathbb E[(q\cdot\lambda)_+]`$ and $`S(q)=\sum_iq_i+999\,\Phi(q)`$. Pointwise maximization over $`1\le\rho\le1000`$ gives

```math
q\cdot m\le S(q)\quad\text{for every admissible density},\tag{2.1}
```

with equality for the density that is 1000 where $`q\cdot\lambda\gt 0`$ and 1 elsewhere.

**Lemma 4.** If exactly one entry $`q_0`$ of $`q`$ is positive, then $`\Phi(q)=q_0^4/\prod_{j\ne0}(q_0-q_j)`$. In particular $`m_i\le\sqrt{1000}\,m_j`$ for all $`i\ne j`$.

*Proof.* The formula is proved in Section 4. For the second part let $`s=\sqrt{1000}`$ and take $`q`$ with $`q_i=1`$, $`q_j=-s`$ and the other entries 0. Then $`m_i-sm_j\le S(q)=1-s+999/(1+s)=0`$. $`\square`$

**Lemma 5 (Claim 3).** Pattern (II) is impossible for density cap 1000. (The proof is the argument below. The program only confirms the number $`-8/3`$ and samples the inequality.)

*Proof.* Write $`(a,b,c,d)=m`$. At $`q=p`$ the arrows give $`b/a\lt k_{01}`$, $`c/b\lt k_{12}`$, $`d/c\lt k_{23}`$. Scale so that $`|g_1|=1`$, and let $`x=|g_0|`$, $`z=|g_2|`$. Let $`\alpha,\beta,\gamma`$ be the angles between $`g_0,g_1`$, between $`g_1,g_2`$ and between $`g_0,g_2`$. Then $`\alpha,\beta\lt \pi/2`$ by Lemma 1(a), and

```math
k_{01}=\frac{\cos\alpha}{x},\qquad k_{12}=z\cos\beta,\qquad k_{23}=-\frac{x\cos\gamma+\cos\beta}{z}-1,
```

the last one because $`g_3=-g_0-g_1-g_2`$. Let $`\Pi=\cos\alpha\cos\beta\gt 0`$. Multiplying positive quantities,

```math
\frac{c+d}{a}=\frac ba\cdot\frac cb\Bigl(1+\frac dc\Bigr)\lt \Pi\Bigl(-\cos\gamma-\frac{\cos\beta}{x}\Bigr)\lt -\Pi\cos\gamma .
```

The triangle inequality for angles gives $`\gamma\le\alpha+\beta\lt \pi`$, so $`-\cos\gamma\le-\cos(\alpha+\beta)=\cos(\alpha-\beta)-2\Pi\le1-2\Pi`$. Hence $`(c+d)/a\lt \Pi(1-2\Pi)\le1/8`$, that is $`a-8(c+d)\gt 0`$. But (2.1) with $`q=(1,0,-8,-8)`$ and Lemma 4 give $`a-8(c+d)\le1-16+999/81=-8/3`$. This is a contradiction. $`\square`$

The exclusion of pattern (II) at this density cap was already public (Section 9). The proof is included to keep the argument complete.

## 3. A chart for the shapes with pattern (I)

Assume pattern (I). Then $`g_0\cdot g_1`$, $`g_1\cdot g_2`$ and $`g_2\cdot g_3`$ are positive. The vector $`g_0+g_1`$ is not zero. The statement does not change under similarities, so we may assume $`g_0+g_1=e=(1,0,0)`$. Write $`U=g_0`$, $`B=g_1`$, $`C=g_2`$ and $`W=g_3=-e-C`$. By a rotation about $`e`$ and a reflection, $`B=(b_x,b_y,0)`$ with $`b_y\gt 0`$ and $`C=(c_x,c_y,c_z)`$ with $`c_z\gt 0`$. Define

```math
x=k_{01},\quad t=k_{12},\quad z=k_{32},\qquad X=\frac x{1+x},\quad Z=\frac z{1+z}.
```

These are positive. Let $`a`$ be the cotangent of the angle between $`U`$ and $`e`$, let $`c`$ be the cotangent of the angle between $`-W`$ and $`e`$, and let $`P=c_y/\sqrt{c_y^2+c_z^2}`$.

*The numbers $`a`$ and $`c`$ are positive.* $`U\cdot e=|U|^2+U\cdot B\gt 0`$ and $`-W\cdot e=W\cdot(W+C)=|W|^2+W\cdot C\gt 0`$.

*Formulas.* From $`U\cdot e=(1+x)|U|^2`$ we get $`|U|=(1-X)a/\sqrt{1+a^2}`$. In the same way $`|W|=(1-Z)c/\sqrt{1+c^2}`$. Hence

```math
b_x=\frac{1+Xa^2}{1+a^2},\quad b_y=\frac{(1-X)a}{1+a^2},\quad c_x=-\frac{1+Zc^2}{1+c^2},\quad c_y=\frac{(1-Z)cP}{1+c^2},\quad c_z=\frac{(1-Z)c\sqrt{1-P^2}}{1+c^2},
```

```math
|B|^2=\frac{1+a^2X^2}{1+a^2},\qquad |C|^2=\frac{1+c^2Z^2}{1+c^2}.
```

The definition $`t|B|^2=B\cdot C`$, multiplied by $`(1+a^2)(1+c^2)/(ac)`$, reads

```math
t\Bigl(\frac1\kappa+\frac1\varrho+X^2(\varrho+\kappa)\Bigr)=(1-X)(1-Z)P-\frac Z\varrho-X\varrho-\kappa XZ-\frac1\kappa,\qquad \varrho=\frac ac,\quad\kappa=ac.\tag{3.1}
```

So the shape is determined by $`y=(X,Z,\varrho,\kappa,P)`$, and $`t`$ is the explicit function (3.1) of $`y`$. Conversely every $`y`$ with $`X,Z\in(0,1)`$, $`\varrho,\kappa\gt 0`$ and $`P\in(-1,1)`$ gives a tetrahedron through these formulas.

*An edge.* The vector $`v_1-v_2`$ has products $`0,1,-1`$ with $`U,B,C`$, so its product with $`e`$ is 1. Solving, $`v_1-v_2=(1,a,-(c+aP)/\sqrt{1-P^2})`$. Its length $`L`$ satisfies

```math
L^2=1+\frac{a^2+c^2+2acP}{1-P^2}=1+\frac{\kappa(\varrho+1/\varrho+2P)}{1-P^2},\qquad L\le D.\tag{3.2}
```

*The right sides in Lemma 1(b).* Put $`\tau_1=L|g_0\times g_1|/|g_0|`$, $`\tau_2=L|g_1\times g_2|/|g_1|`$, $`\tau_3=L|g_3\times g_2|/|g_3|`$. Since $`g_0\times g_1=U\times e`$ and $`g_3\times g_2=e\times W`$ up to sign, and $`|B\times C|^2=|B|^2|C|^2-(B\cdot C)^2`$,

```math
\tau_1=\frac L{\sqrt{1+a^2}},\qquad\tau_3=\frac L{\sqrt{1+c^2}},\qquad\tau_2=L\sqrt{|C|^2-t^2|B|^2}.\tag{3.3}
```

**Lemma 6.** Let $`r`$ be feasible with pattern (I). Then there are a point $`y`$ of the box

```math
\mathcal R=\Bigl[\tfrac1{32.7},0.71\Bigr]^2\times\Bigl[\tfrac1{32.7},32.7\Bigr]\times[1,1070]\times[0,1]
```

with $`P\lt 1`$, and a moment vector $`m`$ of an admissible density, with

```math
xm_0-m_1\gt r\tau_1M,\qquad tm_1-m_2\gt r\tau_2M,\qquad zm_3-m_2\gt r\tau_3M.\tag{3.4}
```

*Proof.* Lemma 2 and Lemma 1(b) with $`h=rD\ge rL`$, multiplied by $`M`$, give (3.4). It remains to show $`y\in\mathcal R`$. By (3.4) and Lemma 4, $`x\gt m_1/m_0\ge1/\sqrt{1000}`$, so $`X\gt 1/(1+\sqrt{1000})\gt 1/32.7`$. In the same way $`Z\gt 1/32.7`$, and $`t\gt 0`$. The left side of (3.1) is positive, so $`P\gt 0`$, and since $`c_z\gt 0`$ we have $`P\lt 1`$. So

```math
X\varrho+\frac Z\varrho+\kappa XZ+\frac1\kappa\lt (1-X)(1-Z)\lt 1.
```

This gives $`\varrho\lt 1/X\lt 32.7`$, $`\varrho\gt Z\gt 1/32.7`$, $`\kappa\gt 1`$ and $`\kappa\lt 1/(XZ)\lt 1070`$. Also $`1-X\gt X\varrho+Z/\varrho\ge2\sqrt{XZ}\gt 2\sqrt{X/32.7}`$. At $`X=0.71`$ the left side is $`0.29`$ and the right side exceeds $`0.294`$. The left side decreases and the right side increases in $`X`$, so $`X\lt 0.71`$. By symmetry $`Z\lt 0.71`$. $`\square`$

## 4. The function $`\Phi`$

For $`h(v)=v_+^4`$ the Hermite-Genocchi formula for divided differences on four knots reads $`h[q_0,q_1,q_2,q_3]=\frac1{3!}\mathbb E[h'''(q\cdot\lambda)]`$. Since $`h'''(v)=24v_+`$, the right side is $`4\,\mathbb E[(q\cdot\lambda)_+]=\Phi(q)`$. For distinct knots this is

```math
\Phi(q)=\sum_{q_i\gt 0}\frac{q_i^4}{\prod_{j\ne i}(q_i-q_j)},\tag{4.1}
```

and repeated knots follow by continuity. The following facts are used.

- (F1) $`S`$ is nondecreasing in every $`q_i`$, because it is a maximum of the functions $`q\cdot m`$ with $`m_i\ge1`$.
- (F2) For $`q\ne0`$, $`\Phi`$ is continuously differentiable with $`\partial_i\Phi=4\mathbb E[\lambda_i\mathbf 1_{q\cdot\lambda\gt 0}]`$. So $`m(q):=\nabla S(q)`$ is the moment vector of the density 1000 on $`q\cdot\lambda\gt 0`$ and 1 elsewhere, and $`S(q)=q\cdot m(q)`$. The set $`\{q\cdot\lambda\gt 0\}`$ grows with each $`q_j`$, so every $`m_i(q)`$ is nondecreasing in every $`q_j`$.
- (F3) $`\Phi(q)=\sum_iq_i+\Phi(-q)`$, because $`v_+=v+(-v)_+`$ and $`4\mathbb E\lambda_i=1`$. So at most two positive knots are needed in formulas.
- (F4) For knots $`A,E\gt 0`$ and $`-\beta,-\gamma\le0`$,

```math
\Phi=\frac{A^2E^2(A+E)+AE(A^2+AE+E^2)(\beta+\gamma)+(A+E)(A^2+E^2)\beta\gamma}{(A+\beta)(A+\gamma)(E+\beta)(E+\gamma)} .
```

All first and second derivatives of $`\Phi`$ with respect to the $`q_i`$ are, in this sign region, quotients of polynomials with positive coefficients in $`A,E,\beta,\gamma`$ by products of powers of the four factors. They are the functions `grad_nd` and `hess_nd` in `verify.py`. The script `src/derive_formulas.py` derives them symbolically and checks the positivity of the coefficients.
- (F5) $`\nabla\Phi`$ is homogeneous of degree 0, so $`\Phi''(q)\,q=0`$.

Positive coefficients matter in two ways. Rounding errors stay at the level of a few units of $`2^{-53}`$ relative to the result. And a quotient $`n/d`$ is enclosed on a box by $`[n(\text{low})/d(\text{high}),\,n(\text{high})/d(\text{low})]`$.

## 5. The optimality system and the lower bound

For weights $`\mu=(\mu_1,\mu_2,\mu_3)`$ and a radius $`r`$ define, with $`u_i`$ the unit vectors of $`\mathbb R^4`$ and $`\mathbf1=(1,1,1,1)`$,

```math
q(y,\mu,r)=\mu_1(xu_0-u_1)+\mu_2(tu_1-u_2)+\mu_3(zu_3-u_2)-r(\mu_1\tau_1+\mu_2\tau_2+\mu_3\tau_3)\mathbf1 .
```

Then $`q\cdot m`$ is the sum of the three differences (left side minus right side) in (3.4) with weights $`\mu_e`$.

The unknowns are $`y`$, $`\mu_1`$, $`\mu_2`$ and $`r`$, with $`\mu_3=1-\mu_1-\mu_2`$. Let $`q=q(y,\mu,r)`$, $`m=m(q)`$ and $`M=\sum m_i`$. The system is

```math
xm_0-m_1=r\tau_1M,\qquad tm_1-m_2=r\tau_2M,\qquad zm_3-m_2=r\tau_3M,\tag{5.1}
```

```math
m\cdot\frac{\partial q}{\partial y_k}(y,\mu,r)=0,\qquad k=1,\dots,5.\tag{5.2}
```

By the formulas of Sections 3 and 4 these are eight equations built from rational operations and square roots, with rational coefficients. After adding one variable and one equation for each square root and clearing denominators they form a polynomial system. By Claim 1 the solution is isolated and the Jacobian is invertible there. This stays true after the added variables, because every square root has a positive argument and so depends smoothly on the old variables. A nondegenerate isolated solution of a polynomial system with rational coefficients has algebraic coordinates, so $`r^*`$ is an algebraic number.

**Claim 1.** `verify.py` evaluates the system and its Jacobian in 60 digit interval arithmetic and applies the Krawczyk operator $`c-Yf(c)+(I-YJ)(\mathbf u-c)`$ to the box $`\mathbf u`$ of half-width $`10^{-7}`$ (in the variables $`y,\mu_1,\mu_2,1000r`$) around an approximate solution $`c`$. The image lies in the interior of $`\mathbf u`$. By the Krawczyk theorem $`\mathbf u`$ contains exactly one solution, and the Jacobian is invertible at it. Iteration gives the enclosure of $`r^*`$. The solution $`(y^*,\mu^*,r^*)`$ is, to 15 decimals or digits,

| $`X`$ | $`Z`$ | $`\varrho`$ | $`\kappa`$ | $`P`$ | $`\mu_1`$ | $`\mu_2`$ |
|---|---|---|---|---|---|---|
| 0.147569229869853 | 0.0656135899384102 | 1.42829727561189 | 8.81273392174811 | 0.950973393476494 | 0.221258397674605 | 0.493600854836793 |

**Proposition 7 (Claim 2).** Every $`0\le r\lt r^*`$ is feasible.

*Proof.* Take the tetrahedron with chart values $`y^*`$ and the density that is 1000 where $`q^*\cdot\lambda\gt 0`$ and 1 elsewhere, where $`q^*=q(y^*,\mu^*,r^*)`$. Its moment vector is $`m^*=m(q^*)`$ by (F2). The interval check shows three things at the solution. The edge $`v_1v_2`$ is strictly longer than the other five edges, so $`L=D`$. The entries of $`q^*`$ have the signs $`(+,-,-,+)`$, so the formulas used are the right ones. And $`m_i^*/M^*\gt r^*D|g_i|`$ for all $`i`$, so the ball of radius $`r^*D`$ around the centre of mass is in the interior of $`K`$. By (5.1), for $`r\lt r^*`$,

```math
xm_0^*-m_1^*-r\tau_1M^*=(r^*-r)\tau_1M^*\gt 0,
```

and the other two differences are positive in the same way. By Lemma 1(b) the arrows (I) hold on the ball of radius $`rD`$. Lemma 3 finishes the proof. $`\square`$

As a separate exact test, `verify.py` rounds the shape and the cut to rational numbers with 40 decimals. It computes the moments by cutting the heavy wedge into three tetrahedra in rational arithmetic, and it checks all conditions from the vertices by comparing squares. The design passes for radius $`r^*-10^{-30}`$ and fails for $`r^*+10^{-30}`$, where $`r^*`$ is rounded to 40 decimals.

## 6. The upper bound

**Lemma 8 (duality).** Let $`y\in\mathcal R`$ with $`P\lt 1`$, let $`r\ge0`$, and let $`\mu\ge0`$ be not zero. If $`S(q(y,\mu,r))\le0`$, then no admissible moment vector satisfies (3.4) for this $`y`$ and $`r`$.

*Proof.* Multiply (3.4) by $`\mu_e\ge0`$ and add. This gives $`q(y,\mu,r)\cdot m\gt 0`$. By (2.1) $`q\cdot m\le S(q)\le0`$, a contradiction. $`\square`$

So it is enough to give for each $`y\in\mathcal R`$ one weight $`\mu`$ with $`S(q(y,\mu,r^*))\le0`$. This handles all densities at once, not only densities with two values. If (3.4) fails at some radius, it fails at every larger radius, because $`\tau_e\ge0`$.

Let $`r_0=0.00049336069996607`$ (the binary64 number). Claim 1 shows $`r_0\lt r^*`$. Let $`Q`$ be the cube stored in the certificate, with relative half-width $`0.001`$ around an 8 digit rounding of $`y^*`$ in the variables $`X,Z,\varrho,\kappa,1-P`$. The certificate `cert/cover.npz` is a binary tree. Its root is $`\mathcal R`$. Each inner node is cut in one coordinate, and both children contain the cut, so the leaves cover $`\mathcal R`$. The checker rebuilds all boxes from the root. A leaf either lies in $`Q`$ or carries weights that prove $`S\lt 0`$ on the whole box at radius $`r_0`$ by one of the four bounds below. Any nonnegative weights are allowed, so it does not matter how they were found.

Let $`\mathbf y`$ be a box with centre $`c`$ and half-widths $`w`$ (rounded up).

### 6.1 Bounds with componentwise largest $`q`$

With fixed weights, $`q_0=\mu_1x-r\sum\mu_e\tau_e`$ and the other entries are nondecreasing in $`x,t,z`$ and nonincreasing in the $`\tau_e`$. By (F1), $`S`$ at the point formed from upper bounds of $`x,t,z`$ and lower bounds of $`\tau_e`$ is an upper bound for $`S`$ on the box. Two kinds of leaves use this.

- Kind 5. The bounds for $`x,t,z,\tau_e`$ come from interval evaluation of (3.1) to (3.3). If the box reaches $`P=1`$, then $`1-P^2`$ is replaced by $`1-P^2+2^{-40}`$ in (3.2). This lowers $`L`$ and all $`\tau_e`$, so the bound stays valid.
- Kind 6. These bounds are intersected with the mean value bounds $`f(c)\pm\sum_kw_k\sup_{\mathbf y}|\partial_kf|`$ for $`f=x,t,z,r\tau_e`$.

### 6.2 Mean value bound (kind 7)

With fixed weights let $`F(y)=S(q(y,\mu,r))`$. Then

```math
F\le F(c)+\sum_kw_k\sup_{\mathbf y}\Bigl|\sum_im_i(q)\,\partial_kq_i\Bigr| .
```

The range of $`q`$ on the box is enclosed by the mean value form and by natural evaluation. The range of $`m_i`$ is $`[m_i(q_{\rm low}),m_i(q_{\rm high})]`$ by (F2). This holds for every sign pattern of $`q`$.

### 6.3 Second order bound (kind 8)

Now the weights are affine, $`\mu(y)=\mu_c+\Lambda(y-c)`$, and must be nonnegative on the box. Let $`F(y)=S(q(y,\mu(y),r))`$. The leaf is accepted only if the enclosure of $`q`$ has the signs $`(+,-,-,+)`$ on the whole box. There $`\Phi`$ is a smooth rational function, and Taylor's formula gives, with $`y=c+w\circ\xi`$ and $`|\xi_k|\le1`$,

```math
F(y)\le F(c)+\sum_kw_k\partial_kF(c)\,\xi_k+\frac12\,\xi^TH\xi,\qquad H_{kl}=w_kw_l\,\partial_{kl}F(\eta)\ \text{for some }\eta\in\mathbf y .
```

The second derivatives are

```math
\partial_{kl}F=\sum_im_i\,\partial_{kl}\bigl[q_i(y,\mu(y),r)\bigr]+999\,(J^T\Phi''J)_{kl},\qquad J_{ik}=\partial_k\bigl[q_i(y,\mu(y),r)\bigr].
```

By (F5) a multiple of $`q`$ may be added to each column of $`J`$ in the last term. This removes most of the cancellation. All factors are enclosed on the box, which gives a midpoint matrix $`\bar H`$ and radii $`R_{kl}`$. Since $`|\xi_k\xi_l|\le(\xi_k^2+\xi_l^2)/2`$, we have $`\xi^TH\xi\le\xi^T(\bar H+\mathrm{diag}(\sum_lR_{kl}))\xi=:\xi^TH_1\xi`$.

**Lemma 9.** Let $`D_0\ge0`$ be a diagonal matrix with $`A=D_0-H_1`$ positive definite. Then for every $`g\in\mathbb R^5`$

```math
\max_{|\xi_k|\le1}\Bigl(g\cdot\xi+\tfrac12\xi^TH_1\xi\Bigr)\le\tfrac12\operatorname{tr}D_0+\tfrac12\,g^TA^{-1}g .
```

*Proof.* $`\frac12\xi^TH_1\xi=\frac12\xi^TD_0\xi-\frac12\xi^TA\xi\le\frac12\operatorname{tr}D_0-\frac12\xi^TA\xi`$ on the cube, and $`\sup_\xi(g\cdot\xi-\frac12\xi^TA\xi)=\frac12g^TA^{-1}g`$. $`\square`$

The checker proves $`A\gt 0`$ and bounds $`g^TA^{-1}g`$ by an interval $`LDL^T`$ factorization. A short iteration in plain floating point proposes $`D_0`$. Any $`D_0\ge0`$ gives a valid bound.

### 6.4 Result (Claim 4)

The certificate has 836,897 boxes and 418,449 leaves: 94,173 of kind 5, 177,762 of kind 6, 45,500 of kind 7, 100,978 of kind 8, and 36 inside $`Q`$. All bounds are negative. So for every $`y\in\mathcal R\setminus Q`$ with $`P\lt 1`$, (3.4) is impossible at radius $`r_0`$, and therefore at every $`r\ge r_0`$.

### 6.5 The cube around the optimum (Claim 5)

Let $`\mu(y)=\mu^*+\Lambda(y-y^*)`$ with the fixed matrix $`\Lambda`$ printed in `verify.py`, and let $`F(y)=S(q(y,\mu(y),r^*))`$ on $`Q`$.

*Value and gradient at $`y^*`$.* By (F2) $`F(y^*)=q^*\cdot m^*`$, which is the weighted sum of the three differences in (5.1), so $`F(y^*)=0`$. The derivative is

```math
\partial_kF(y^*)=m^*\cdot\partial_kq(y^*,\mu^*,r^*)+\sum_e\Lambda_{ek}\,\bigl(\text{difference }e\text{ in }(5.1)\bigr)=0
```

by (5.2) and (5.1).

*Concavity.* The checker divides $`Q`$ into $`3^5=243`$ boxes. On each box it encloses the Hessian of $`F`$ as in Section 6.3, with intervals for $`y^*,\mu^*,r^*`$ from Claim 1. It shows that $`q`$ has the signs $`(+,-,-,+)`$, that $`\mu(y)\ge0`$, and that $`-H_1`$ is positive definite. So $`F`$ is strictly concave on the convex set $`Q`$. It also checks that $`y^*`$ is inside $`Q`$.

Hence $`F\le0`$ on $`Q`$ with equality only at $`y^*`$. By Lemma 8, (3.4) is impossible at radius $`r^*`$ for every $`y\in Q`$. ($`\mu(y)`$ is not zero, because $`q(y,\mu(y),r^*)`$ is not zero.)

## 7. Conclusion

Suppose some $`r\ge r^*`$ is feasible. By Lemma 2 and Lemma 5 it has pattern (I). By Lemma 6 there are $`y\in\mathcal R`$ and $`m`$ with (3.4) at $`r`$, hence also at $`r^*`$ and at $`r_0\lt r^*`$. If $`y\notin Q`$ this contradicts Section 6.4. If $`y\in Q`$ it contradicts Section 6.5. So no $`r\ge r^*`$ is feasible. With Proposition 7 this gives $`B(1000)=r^*`$, and the supremum is not attained. Since $`r^*\lt 1/2000`$, the radius $`1/2000`$ is not feasible.

*Uniqueness of the shape.* Shapes are compared up to similarity, reflections included, and relabelling. The chart value determines the shape in this sense, because the sign of $`c_z`$ is the only thing lost and it is changed by a reflection. Take a shape for which no labelling with pattern (I) has chart value $`y^*`$, and let $`y`$ be the value of one such labelling (there are at most two). If $`y\notin Q`$, it tolerates no radius $`r\ge r_0`$, and $`r_0\lt r^*`$. If $`y\in Q`$, then $`F(y)\lt 0`$. By continuity $`S(q(y,\mu(y),r))\lt 0`$ also for $`r`$ slightly below $`r^*`$, so its supremum of tolerated radii is below $`r^*`$. If a shape has no labelling with pattern (I), it tolerates no radius at all. $`\square`$

## 8. Rounding

- Sums, products, quotients and square roots of intervals are rounded outward by one unit with `nextafter` after each binary64 operation. A minus sign swaps the ends.
- The positive formulas for $`\Phi`$, $`\nabla\Phi`$ and $`\Phi''`$ use fewer than 100 operations on nonnegative numbers, with no subtraction. Their relative error is below $`100\cdot2^{-53}\lt 1.2\cdot10^{-14}`$. The program allows $`10^{-13}`$. The computed $`S`$ carries an extra allowance of $`10^{-11}\sum|q_i|`$. The largest need arises for three positive knots, where $`\Phi(q)=\sum q_i+\Phi(-q)`$ is used. With $`u=2^{-53}`$ and $`0\le\Phi(\pm q)\le\sum|q_i|`$, the sum of the $`q_i`$ costs at most $`3u\sum|q_i|`$ and its addition to $`\Phi(-q)`$ at most $`2u\sum|q_i|`$. Both are multiplied by 999. The product with 999 and the last addition cost at most about $`999u\sum|q_i|`$ and $`1000u\sum|q_i|`$. Together this is below $`10^{-12}\sum|q_i|`$, so the allowance has a factor of ten in reserve. Moments carry $`10^{-10}`$, which also covers the subtraction in $`\partial_i\Phi(q)=1-\partial_i\Phi(-q)`$ for three positive knots.
- Matrix products are done in midpoint and radius form with an error term $`2\cdot10^{-15}|A||B|`$, which is above the bound for sums of at most five products.
- Constants such as $`1/32.7`$ and $`r_0`$ are the binary64 numbers. The proof of Lemma 6 has room for the rounding of the ends of $`\mathcal R`$.
- The reciprocal is used only for quantities whose true value is positive: $`1-X`$, $`1-Z`$, $`\varrho`$, $`\kappa`$, the denominator of (3.1), $`1-P^2`$, $`1+a^2`$, $`1+c^2`$, the square roots in (3.3) with their arguments, and the pivots of the $`LDL^{\mathsf T}`$ test (a pivot that is not proven positive is replaced by 1 and the box is not accepted). The program stops if an interval with a negative lower end reaches the reciprocal. For $`1-P^2`$ and for the arguments of the square roots, interval arithmetic can give a negative lower end although the true value is positive. That end is cut at 0 first. The upper end of the reciprocal is then infinite, the derivative range is unbounded, and the test falls back on the bound without derivatives.
- A result that is not a number never closes a box, because every test has the form "bound < 0".
- The enclosure functions are compared in the program with 60 digit arithmetic at random and extreme arguments, and with derivatives of formulas computed from the vertices.

## 9. Relation to earlier work, and what stays open

- **Closest earlier result.** The repository Tessera868/monostable-tetrahedron-density-contrast (24 December 2026) certifies one exact tetrahedron at density ratio 1000 with tolerance $`0.00049336\,D`$ and says that no optimality is claimed. The problem statement (proposal 10659 and its repository) gives the same number as a lower bound. The repository does not state the true tolerance of its design. Our own evaluation from its published vertices and density plane, by bisection with exact rational tests (`src/public_design.py`), gives $`0.00049336069770094\ldots`$, which is $`4.6\cdot10^{-9}`$ below $`r^*`$ in relative terms. This figure is used only for the comparison. The lower half of the theorem is therefore a small step beyond public work.
- **New here.** The upper bound on $`B(1000)`$ (we found none in public), the exact value, the negative answer for $`1/2000`$, the uniqueness of the limit shape, and the fact that the supremum is not attained.
- **Known ingredients.** The arrow description and the two patterns are in the proposer's text, and the obtuse path behind them is Theorem 1 of arXiv 2304.06984. The exclusion of pattern (II) for density caps up to 1216 is in the proposer's text, and the first repository gives the exact threshold 3446.82 for that pattern. The first repository also uses fixed dual weights and a box cover for radius zero, where the diameter plays no role. That the best density for one prescribed centre has two values and a plane interface is Theorem 2.5 of arXiv 2612.20133.
- **What the positive radius adds.** The diameter and all five shape parameters enter, and the bound has to be sharp at an interior optimum. The chart (3.1) to (3.3), the second order box bound and the concavity argument deal with this.
- **Open.** The value $`B(R)`$ for other density caps $`R`$ is not treated. The method applies for each fixed $`R`$ where pattern (II) is excluded, but a new certificate would be needed. No closed form simpler than the algebraic system is given. The proof is computer assisted.
