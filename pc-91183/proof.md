# The minimum thrust of six particles

## 1. Statement

For $`p_1,\dots,p_6\in\mathbb R^3`$ with $`\sum_i p_i=0`$ and $`L(p)=\sum_i|p_i|\gt 0`$ let $`T(p)=\max_{|n|=1}\sum_i|p_i\cdot n|/L(p)`$.
(The proposal numbers the particles 0 to 5. Here they are numbered 1 to 6.)

**Theorem.** $`\min_p T(p)=T_*`$, where

```math
T_*=0.53634655741811263267353775942910512174757717564675\ldots
```

is the thrust of the event $`p^*`$ of Section 3, an isolated nondegenerate zero of an explicit algebraic system. Hence
$`\tau_{\max}=1-T_*=0.46365344258188736732\ldots`$ for six particles. Every event with $`T(p)=T_*`$ is obtained from $`p^*`$ by a scaling, an orthogonal
map and a relabelling.

The proof is computer assisted. It has an exact local part (Sections 3 and 4), and a finite case distinction (Sections 5 to 7) in which each case is
closed by a weak-duality inequality. All cases are listed in `tree.txt.xz`. The program `verify.py` checks everything.

## 2. Reformulation

There are 32 sign vectors $`s\in\{-1,1\}^6`$ with $`s_1=1`$. For the 31 that are not all $`+1`$ (index $`c=0,\dots,30`$, with $`s_{c,k+2}=+1`$ exactly when bit
$`k`$ of $`c`$ is set) put $`P_c=\frac12\sum_i s_{ci}p_i`$. When $`\sum_i p_i=0`$, $`P_c`$ is the subset sum over $`\{i:s_{ci}=1\}`$.

**Lemma 1.** $`T(p)\,L(p)=2\max_c|P_c|`$.

*Proof.* $`\sum_i|p_i\cdot n|=\max_s n\cdot\sum_i s_ip_i`$. The maximum over unit vectors $`n`$ is $`\max_s|\sum_i s_ip_i|`$. The vectors $`s`$ and $`-s`$ give the
same norm, and the all-plus vector gives 0. $`\square`$

A nonzero event has $`\max_c|P_c|\gt 0`$, because each $`|p_i|`$ is the norm of a cut. Scale it so that $`\max_c|P_c|=1`$. Then $`T=2/L`$. So the theorem says:
the maximum of $`L`$ over events with all $`|P_c|\le1`$ is $`L_*=2/T_*=3.7289322963\ldots`$, with the stated uniqueness.

**Canonical frame.** Relabelling and orthogonal maps change neither $`L`$ nor the set of numbers $`|P_c|`$ (a relabelling permutes the cuts up to sign).
So one may assume:

1. $`p_1`$ is a longest vector and $`p_1=(0,0,a)`$ with $`a\gt 0`$.
2. $`p_2`$ is a longest vector among $`p_2,\dots,p_6`$ and lies in the half-plane $`y=0`$, $`x\ge0`$ (rotate about the $`z`$ axis).
3. $`z(p_3)\ge z(p_4)\ge z(p_5)\ge z(p_6)`$ (relabel).
4. $`y(p_3)\ge0`$ (reflect $`y\mapsto-y`$, which keeps 1 to 3).

Ties, zero vectors among $`p_3,\dots,p_6`$ and $`p_2`$ parallel to $`p_1`$ are allowed. No genericity is used. The vector $`p_2`$ is not zero, since otherwise $`p_1=0`$.

## 3. The critical event (Claim 1)

Use the 12 coordinates $`x=(a,b,c,p_3,p_4,p_5)`$ with $`p_1=(0,0,a)`$, $`p_2=(b,0,c)`$, $`p_6=-(p_1+\dots+p_5)`$. Let $`\mathcal A`$ be the ten cuts

```math
12,\ 13,\ 15,\ 24,\ 25,\ 56,\ 124,\ 125,\ 134,\ 156,
```

each written by the labels of one side. Consider the system of 22 equations in $`(x,\lambda)\in\mathbb R^{12}\times\mathbb R^{10}`$

```math
\nabla_x\Big(L-\tfrac12\sum_{c\in\mathcal A}\lambda_c|P_c|^2\Big)=0,\qquad |P_c|^2=1\ \ (c\in\mathcal A).
```

`event.json` holds a decimal centre $`m`$. `verify.py` contains a small interval class with integer end points (unit $`2^{-400}`$, every operation rounded outward). With it the program encloses the Krawczyk map
$`m-CF(m)+(I-CF'(X))(X-m)`$ for the box $`X`$ of half-width $`10^{-80}`$ about $`m`$ and finds it in the interior of $`X`$. By the Krawczyk theorem $`X`$ contains
exactly one zero $`(x^*,\lambda^*)`$ of $`F`$, and $`F'`$ is invertible there. Adding the six lengths $`\ell_i`$ as unknowns with $`\ell_i^2=|p_i|^2`$ makes the system
polynomial with rational coefficients and an invertible Jacobian at the zero. An isolated zero of such a system has algebraic coordinates, so $`T_*`$ is an
algebraic number. The program also checks on the whole box:
$`a\gt 0`$, $`b\gt 0`$, all $`\lambda_c\gt 0.08`$, all other cuts have $`|P_c|^2\lt 0.95`$, $`L\gt 3.7289322`$, and the 50 digits of $`T_*`$ given above. All interval checks of Claims 1 and 2 are run a second time with the interval type of mpmath (120 digits), and both runs must succeed. In particular $`p^*`$ is an
event with $`\max_c|P_c|=1`$, so $`T(p^*)=2/L(p^*)=T_*`$ and $`T_6\le T_*`$.

To six digits the event is
```
p1 = ( 0         0         0.903771)
p2 = ( 0.744260  0        -0.235881)
p3 = (-0.262528  0.338050  0       )
p4 = ( 0.070995  0.362160 -0.216005)
p5 = (-0.191533 -0.700209 -0.216005)
p6 = (-0.361193  0        -0.235881)
```

### 3.1 An explicit form of the optimum

The ten ties can be solved by hand. This gives $`L_*`$ as a critical value of an explicit function of two variables. For real $`a`$, $`c`$ put

```math
b_2=1-(a+c)^2,\quad \beta=\tfrac12(1-a^2-3ac),\quad R=1-\tfrac{a^2}4,\quad M=b_2R-\beta^2,\quad \eta=\frac{\beta(1-a^2)-\sqrt{3M(1-a^2)}}{2R},
```

```math
f(a,c)=a+\sqrt{1-a^2}+\sqrt{1+2ac}+\sqrt{1-a^2-2ac}-c\sqrt{\frac{1-4ac}{b_2}}+\sqrt{1+2ac+2\eta}.
```

**Proposition 5.** $`T_*=2/f(a_*,c_*)`$, where $`(a_*,c_*)=(0.90377079514613\ldots,\ -0.23588073095605\ldots)`$ is the pair $`(|p_1^*|,z(p_2^*))`$, and $`\partial_af=\partial_cf=0`$ there.

*Proof.* Let an event in the gauge satisfy the ten ties. Write $`h=-a/2-c`$.
From $`|P_{124}|=|P_{24}|`$, $`P_{124}=p_1+P_{24}`$ follows $`a^2+2a\,z(P_{24})=0`$, so $`z(p_2)+z(p_4)=-a/2`$. In the same way 125 with 25 gives $`z(p_2)+z(p_5)=-a/2`$ and 156 with 56 gives $`z(p_5)+z(p_6)=-a/2`$.
So $`z(p_4)=z(p_5)=h`$, $`z(p_6)=c`$ and $`z(p_3)=0`$.

Let $`B=(b,0)`$, $`D=(d,e)`$, $`K=(k,m)`$, $`W`$, $`N`$ be the horizontal parts of $`p_2,p_3,p_5,p_4,p_6`$. The cuts 25 and 56 have the same height, so $`|B+K|=|K+N|`$. The cut 134 has the vector $`-P_{256}`$ of height $`c-a/2`$ up to sign, and the cut 15 has
height $`a/2-c`$, so $`|B+K+N|=|K|`$. With $`U=K+\frac12(B+N)`$ these equations say $`U\cdot(B-N)=0`$ and $`U\cdot(B+N)=0`$, so $`U\cdot B=U\cdot N=0`$. For $`p^*`$ the $`y`$ coordinate of $`U`$ is negative (checked). Since $`b\ne0`$, $`U`$ is parallel to the
$`y`$ axis. Hence $`N=(n,0)`$ and $`k=-\frac12(b+n)`$.

The cut 12 gives $`b^2=b_2`$. Subtracting the ties 25 and 15 gives $`b^2+2bk+ac-c^2=0`$, and $`b^2+2bk=-bn`$, so $`n=c(a-c)/b`$. Therefore
$`|p_6|^2=n^2+c^2=c^2(1-4ac)/b_2`$ and $`|p_2|^2=b_2+c^2=1-a^2-2ac`$. The cut 15 gives $`k^2+m^2=1-(a/2-c)^2`$, so $`|p_5|^2=k^2+m^2+h^2=1+2ac`$. The cut 13 gives $`|p_3|^2=1-a^2`$.
Further $`b(b+k)=\frac12(b^2+(b^2+2bk))=\frac12(b_2-ac+c^2)=\beta`$, and the cut 25 gives $`(b+k)^2+m^2=R`$, so $`b^2m^2=M`$.

Put $`V=(b+k,-m)`$, so $`|V|^2=R`$. The horizontal part of $`p_2+p_4`$ is $`-(D+K+N)=V-D`$, because $`k+n=-(b+k)`$. The cut 24 gives $`|V-D|^2=R`$, so $`2V\cdot D=|D|^2=1-a^2`$. Splitting $`D`$ along $`V`$ and its normal $`(m,b+k)`$ gives

```math
d=\frac1R\Big(\tfrac12(b+k)(1-a^2)\pm m\sqrt{R(1-a^2)-\tfrac14(1-a^2)^2}\Big),\qquad R-\tfrac14(1-a^2)=\tfrac34 .
```

Hence $`bd=\frac1{2R}\big(\beta(1-a^2)\pm\sqrt{3M(1-a^2)}\big)`$. For $`p^*`$ the program checks $`2R\,bd\lt \beta(1-a^2)`$, which selects the minus sign, so $`bd=\eta`$.
Finally $`W=V-D-B=(k,-m)-D`$, so $`|p_4|^2=k^2+m^2-2(V\cdot D-bd)+|D|^2+h^2=1+2ac+2\eta`$. Adding the six lengths, with $`c\lt 0`$, gives $`L_*=f(a_*,c_*)`$.

The steps can be reversed. For $`(a,c)`$ near $`(a_*,c_*)`$ the formulas define a smooth family of events that satisfy all ten ties and pass through $`p^*`$, with length $`f(a,c)`$. At $`p^*`$ the gradient of $`L`$ in the gauge space is
$`\frac12\sum_c\lambda_c\nabla|P_c|^2`$, and every $`|P_c|^2`$ is constant along the family. So both partial derivatives of $`f`$ vanish at $`(a_*,c_*)`$. $`\square`$

As a check on the algebra, `verify.py` encloses $`f(a_*,c_*)-L_*`$ and both derivatives in intervals inside $`[-10^{-60},10^{-60}]`$.

**Lemma 2.** Let $`u^*_i=p^*_i/|p^*_i|`$. There is $`q\in\mathbb R^3`$ with $`u_i^*=\frac12\sum_{c\in\mathcal A}\lambda_c s_{ci}P^*_c+q`$ for all $`i`$. Moreover $`\sum_c\lambda_c=L_*`$.

*Proof.* Let $`\Phi=L-\frac12\sum\lambda_c|P_c|^2`$ as a function of $`(p_1,\dots,p_5)\in\mathbb R^{15}`$, with $`p_6=-\sum_{i\le5}p_i`$. It is invariant under rotations, so its
derivative vanishes along $`\omega\times p^*`$ for every $`\omega`$. It vanishes on the 12 gauge directions by the system. These two spaces together span $`\mathbb R^{15}`$:
the missing coordinates are $`x_1,y_1,y_2`$, and the rotation $`\omega`$ changes them by $`(\omega_y a,\,-\omega_x a,\,\omega_z b-\omega_x c)`$, which is an invertible map
because $`a,b\gt 0`$. So $`\nabla\Phi=0`$ in $`\mathbb R^{15}`$, that is $`u_i^*-u_6^*=\frac12\sum_c\lambda_c(s_{ci}-s_{c6})P_c^*`$ for $`i\le5`$. Take $`q=u_6^*-\frac12\sum_c\lambda_cs_{c6}P^*_c`$.
Finally multiply by $`p_i^*`$ and sum over $`i`$. The left side is $`L_*`$. The right side is $`\sum_c\lambda_c|P_c^*|^2+q\cdot0=\sum_c\lambda_c`$. $`\square`$

## 4. The local theorem (Claim 2)

**Proposition 3.** Let $`r=0.02`$. Let $`p`$ be an event in the gauge $`p_1=(0,0,a')`$, $`a'\geq0`$, $`p_2=(b',0,c')`$, with all $`|P_c|\le1`$ and $`p_i\cdot u^*_i\ge\cos r\,|p_i|`$ for all $`i`$.
If $`L(p)\ge L_*`$ then $`p=p^*`$.

*Proof.* Write $`L=L(p)`$, $`d_i=p_i-p_i^*`$, $`D_c=P_c-P_c^*`$, $`\delta_c=1-P_c^*\cdot P_c`$. All sums over $`c`$ are over $`\mathcal A`$. Lemma 2 and $`\sum p_i=0`$ give
$`\sum_ip_i\cdot u_i^*=\sum_c\lambda_cP_c\cdot P_c^*`$, hence

```math
L-L_*=\sum_i(|p_i|-p_i\cdot u_i^*)-\sum_c\lambda_c\delta_c .\tag{1}
```

*Step 1, size of the deviation.* Since $`|P_c|\le1=|P_c^*|`$, one has $`\delta_c\ge0`$ and $`|D_c|^2=|P_c|^2+1-2P_c\cdot P_c^*\le2\delta_c`$. The first sum in (1) is at most
$`(1-\cos r)L`$. So $`L\cos r\le L_*`$. Since $`L\ge L_*`$, (1) gives

```math
\sum_c\lambda_c\delta_c\le\sum_i(|p_i|-p_i\cdot u_i^*)\le\sigma:=\frac{(1-\cos r)L_*}{\cos r}.\tag{2}
```

Hence $`\delta_c\le\sigma/\lambda_c`$ and $`\sum_c\lambda_c|D_c|^2\le2\sigma`$. The vector $`d`$ lies in the 12-dimensional gauge space. The program proves for the constants $`\rho_i`$ of
`event.json` that the quadratic form $`\rho_i^2\sum_c\lambda_c|D_c|^2-2\sigma|d_i|^2`$ is positive definite on that space. Hence $`|d_i|\le\rho_i`$. It also checks $`\rho_i\lt |p_i^*|`$.

*Step 2, a quadratic inequality.* Let $`d_i^\perp`$ be the part of $`d_i`$ orthogonal to $`u_i^*`$. It equals the part of $`p_i`$ orthogonal to $`u_i^*`$. Since
$`p_i\cdot u_i^*\ge|p_i^*|-\rho_i\gt 0`$,

```math
|p_i|-p_i\cdot u_i^*=\frac{|d_i^\perp|^2}{|p_i|+p_i\cdot u_i^*}\le\frac{|d_i^\perp|^2}{2(|p_i^*|-\rho_i)}.
```

For any $`\theta_c\in[0,1]`$ the bounds $`\delta_c\ge\frac12|D_c|^2`$ and $`\delta_c\ge\lambda_c\delta_c^2/\sigma`$ (from $`0\le\delta_c\le\sigma/\lambda_c`$) give
$`\delta_c\ge\frac{1-\theta_c}2|D_c|^2+\frac{\theta_c\lambda_c}{\sigma}(P_c^*\cdot D_c)^2`$, because $`\delta_c=-P_c^*\cdot D_c`$. Insert both in the first inequality of (2):

```math
Q(d):=\sum_c\Big(\tfrac{(1-\theta_c)\lambda_c}{2}|D_c|^2+\tfrac{\theta_c\lambda_c^2}{\sigma}(P_c^*\cdot D_c)^2\Big)-\sum_i\frac{|d_i^\perp|^2}{2(|p_i^*|-\rho_i)}\le0 .
```

*Step 3.* For the rational weights $`\theta_c`$ of `event.json` the program proves that $`Q`$ is positive definite on the gauge space, by an interval $`LDL^T`$ factorisation with
positive pivots over the box $`X`$. Hence $`d=0`$. $`\square`$

With all $`\theta_c=0`$ the same test fails, as it must, since the plain Hessian of the Lagrangian is not definite. This is the negative control of Claim 2.

## 5. Cells (Claim 3)

A **cell** is given by unit vectors: $`e_3`$ for particle 1, two unit vectors in the half-plane $`y=0`$, $`x\ge0`$ for particle 2, and three unit vectors for each of the particles 3 to 6.
An event belongs to the cell when each $`p_i`$ is a combination with nonnegative coefficients of the vectors of particle $`i`$.

*Roots.* Particle 2 has the arcs $`(e_1,e_3)`$ and $`(e_1,-e_3)`$. Particle 3 has the four coordinate octants with $`y\ge0`$. The particles 4, 5, 6 have all eight octants. These
$`2\cdot4\cdot8^3=4096`$ cells contain every canonical event.

*Splitting.* Choose one particle and two of its vectors $`A`$, $`B`$. Replace $`A`$, respectively $`B`$, by $`M=(A+B)/|A+B|`$. Each combination $`\alpha A+\beta B+\gamma C`$ with nonnegative coefficients is one
of $`M,B,C`$ (if $`\beta\ge\alpha`$) or of $`A,M,C`$ (if $`\alpha\ge\beta`$). So the two new cells cover the old one.

The file `tree.txt.xz` has one line per root. A line is the preorder walk of a binary tree. A letter from J to V names the split (which particle and which pair of vectors), "." is a leaf to be excluded and "+" is a leaf near the
optimum. The checker rebuilds the cells from the splits and refuses a line whose tree is not complete. There are 976,280 nodes and 490,188 leaves.

*Leaves near the optimum.* For each of the 149 leaves marked "+", all vectors $`v`$ of particle $`i`$ satisfy $`v\cdot u_i^*\ge\cos r`$, for all $`i`$, for $`p^*`$ or for $`p^*`$ with
the labels 4 and 5 exchanged. (Both images are canonical, because $`p^*_4`$ and $`p^*_5`$ have the same $`z`$ to all computed digits. This remark is not used.)
If $`p_i=\sum_v\alpha_vv`$ with $`\alpha_v\ge0`$, then $`p_i\cdot u_i^*\ge\cos r\sum_v\alpha_v\ge\cos r|p_i|`$. So Proposition 3 applies to every canonical event in such a leaf, after exchanging the labels 4 and 5 if
needed. The exchange keeps the gauge of $`p_1`$ and $`p_2`$ and the constraints $`|P_c|\le1`$.

*Rounding.* The exact cells have exact unit vectors. The program stores floating-point approximations with a proved error bound. If $`x=A+B`$ and $`\hat x`$ is computed from approximations with
errors $`e_A,e_B`$, then $`|x-\hat x|\le e_A+e_B`$ plus rounding, and for nonzero vectors

```math
\Big|\frac x{|x|}-\frac{\hat x}{|\hat x|}\Big|\le\frac{2|x-\hat x|}{|x|+|\hat x|}.
```

(Put $`D=|x-\hat x|^2`$, $`s=(|x|+|\hat x|)^2`$, $`m=(|x|-|\hat x|)^2`$. The square of the left side is $`4(D-m)/(s-m)`$, which is at most $`4D/s`$ since $`D\le s`$.)
Two vectors of one particle always lie in one closed octant or quarter circle, so $`|A+B|\ge\sqrt2`$. The program uses the recursion $`e_M=(e_A+e_B)(1+10^{-9})/|\hat x|+2\cdot10^{-15}`$. The last
term covers the rounding of the computation itself. With $`u=2^{-53}\lt 1.12\cdot10^{-16}`$, each component of the sum $`\hat A+\hat B`$ is at most about 2 in size and is rounded by at most $`2u`$. That moves the sum by at most $`2\sqrt3u`$, and
the unit vector by at most $`2\sqrt3u/1.41\lt 2.5u`$. The computed length has relative error below $`4u`$ and the division adds a relative error $`u`$. The total is below $`8u\lt 10^{-15}`$. The largest bound that occurs is below $`2\cdot10^{-14}`$.

## 6. The bound for one leaf (Claim 4)

**Proposition 4.** Fix a cell. Let $`y_c\in\mathbb R^3`$ (31 vectors), $`q\in\mathbb R^3`$, $`w_2,\dots,w_6\in\mathbb R^3`$, $`w_3',\dots,w_6'\in\mathbb R^3`$ and $`o_3,o_4,o_5\ge0`$ be arbitrary. Put $`w_1=0`$, $`w'_1=w'_2=0`$, $`o_1=o_2=o_6=0`$ and

```math
Y_i=\tfrac12\sum_cs_{ci}y_c+q+w_i+w_i'-o_ie_3+o_{i-1}e_3 ,\qquad n_1=\sum_j|w_j|,\quad n_2=\sum_j|w_j'| .
```

Suppose $`\kappa\gt 0`$ satisfies $`Y_1\cdot e_3-n_1\ge\kappa`$, $`Y_2\cdot v-n_2\ge\kappa`$ for both vectors $`v`$ of particle 2, and $`Y_i\cdot v\ge\kappa`$ for all vectors $`v`$ of particle $`i=3,\dots,6`$.
Then every canonical event in the cell with all $`|P_c|\le1`$ satisfies $`\kappa L\le\sum_c|y_c|`$.

*Proof.* Write $`p_i=\sum_v\alpha_{iv}v`$ with $`\alpha\ge0`$. Since the $`v`$ are unit vectors, $`|p_i|\le\sum_v\alpha_{iv}`$. Therefore $`Y_i\cdot p_i\ge\kappa|p_i|`$ for $`i\ge3`$, $`Y_2\cdot p_2\ge(\kappa+n_2)|p_2|`$,
and $`Y_1\cdot p_1\ge(\kappa+n_1)|p_1|`$. Summing gives

```math
\kappa L+n_1|p_1|+n_2|p_2|\le\sum_iY_i\cdot p_i=\sum_cy_c\cdot P_c+q\cdot\sum_ip_i+\sum_jw_j\cdot p_j+\sum_jw_j'\cdot p_j-\sum_{j=3}^5o_j\big(z(p_j)-z(p_{j+1})\big).
```

On the right, $`\sum_cy_c\cdot P_c\le\sum_c|y_c|`$ and $`q\cdot\sum_i p_i=0`$. Further $`w_j\cdot p_j\le|w_j||p_1|`$, since $`p_1`$ is longest, and $`w_j'\cdot p_j\le|w_j'||p_2|`$ for $`j\ge3`$, since $`p_2`$ is second longest. The last sum is
not positive after its sign, by the ordering of the $`z`$ coordinates. Cancel $`n_1|p_1|+n_2|p_2|`$. $`\square`$

*What is checked.* For each of the 490,039 leaves marked ".", `verify.py` computes multipliers with its own barrier method (they come from the search in no way) and tests
$`\sum_c|y_c|\lt \kappa\cdot3.7289322`$. The multipliers are floating-point numbers and are taken as exact inputs. Let $`A=\sum|y_c|+|q|+n_1+n_2+2\sum o_j`$. Each quantity in the hypothesis is a sum of fewer than
200 products whose absolute values add up to at most a small multiple of $`A`$. By the standard bound for floating-point sums, in any order of summation, its rounding error is below $`10^{-12}A`$. The vertex errors add less than $`2\cdot10^{-12}A`$. The program
subtracts $`10^{-11}A`$ from the computed $`\kappa`$ and enlarges $`\sum|y_c|`$ by the factor $`1+10^{-11}`$, so an accepted test proves the exact inequality. Then $`L\lt 3.7289322\lt L_*`$ in the whole leaf.

*Second check in exact arithmetic.* `src/exact_recheck.py` repeats Claim 4 for all 490,039 leaves, and the ball test for the 149 marked leaves, with integers only. It walks the tree with its own code and keeps the vertices to 240 bits. The multipliers of the solver are cut to
100 bits after the point and then treated as exact. One splitting step changes the vertex error by $`e_M\le(e_A+e_B)/1.4+3`$ in units of $`2^{-240}`$, so the error stays below $`2^{94}`$ units at depth 92. The program subtracts $`2^{-140}A`$ from $`\kappa`$. All leaves are proved. The smallest
relative margin depends slightly on how the leaves are grouped for the solver, and was above $`2\cdot10^{-10}`$ in every run. So the result does not depend on the floating-point error analysis above.

*Controls.* Four leaves contain the optimal event itself. The same test must fail there, and it does. A tree with one leaf removed is refused.

## 7. Conclusion (Claim 5)

Let $`p`$ be an event with $`T(p)\le T_*`$, scaled so that $`\max_c|P_c|=1`$ and put in the canonical frame. Then $`L(p)\ge L_*`$. By Claim 3 it lies in some leaf. By Claim 4 the leaf is not marked ".".
So it is marked "+", and Proposition 3 gives $`p=p^*`$ up to the exchange of the labels 4 and 5. Hence $`T(p)=T_*`$. With Claim 1 this proves $`T_6=T_*`$ and the uniqueness statement. $`\blacksquare`$

## 8. Relation to earlier work

- M. Cacciari (arXiv:2512.04244, Table 1) found $`\tau_6=0.46365344258188`$ numerically and calls the values for 6 to 8 particles "very likely" the true ones (Section 4).
- X. Zhang and Z. Cui (the note linked in the proposal) defined $`T_*`$ by an isolated critical system with ten tied cuts, proved that it is a strict local minimum, and proved $`0.5262\lt T_6\le T_*`$. They state that
  $`T_6=T_*`$ is open. The value, the event and the local minimality are theirs. The event was recomputed here with separate code, and the local theorem here is a different one, with a much larger explicit region.
- A. Joos and Z. Langi (arXiv:2206.03204, Theorem 5) solve the same extremal problem for $`d+1`$ vectors in $`\mathbb R^d`$, which is the case of four particles.
- Large signed sums of six **unit** vectors in $`\mathbb R^3`$ (arXiv:2609.31389) are a different problem, with equal lengths and no closure. It does not imply the result here.

New here: the global lower bound $`T_6\ge T_*`$, hence the exact minimum, and the uniqueness of the minimiser up to symmetry.

## 9. What is not claimed

The minimal polynomial of $`T_*`$ was not computed. $`T_*`$ is given exactly in two ways: by a polynomial system with an isolating box, and by the critical point of the explicit function of Section 3.1.
A numerical search for integer relations (PSLQ, `src/small_degree.py`) found no polynomial of degree at most 20 in $`T_*`$ or in $`T_*^2`$ with coefficients up to $`10^{12}`$. This is an observation and not part of the proof. It suggests that the
minimal polynomial is not short. Nothing is claimed for seven or more particles.
