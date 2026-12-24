# The third coefficient of the modified two-neighbour model

## 0. Statement, inputs, notation

**Model.** $`A \subset Z^2`$ is Bernoulli($`p`$). A site is added when it has at least one infected horizontal and at least one infected vertical nearest
neighbour. $`\tau`$ is the infection time of the origin. $`\log`$ is the natural logarithm. Throughout $`a = \sqrt{2+\sqrt 2}`$, $`N = p^{-1/2}`$ (a real number),
$`q = -\log(1-p)`$, $`\lambda_1 = \pi^2/6`$, $`\lambda_2 = a/2`$, $`\lambda_3 = a(2\log 2 + 1 - \log a) = 3.27482...`$

**Theorem 1.** Let

```math
c = a\Big[1 + 3\log 2 - \tfrac{1}{\sqrt2}\log(1+\sqrt2) + \tfrac12 \log\frac{a-\sqrt2}{a+\sqrt2} - \tfrac{1}{2\sqrt2}\log\frac{a-1}{a+1}\Big] = 3.4655987...
```

Then $`c \gt  \lambda_3`$ and, in probability as $`p \to 0`$,

```math
\sqrt p\,\Big[\frac{\lambda_1}{p} - \frac{\lambda_2 \log(1/p)}{\sqrt p} - \log\max(1,\tau)\Big] \to c .
```

(The maximum only matters for $`\tau=0`$, which has probability $`p`$.)

This is Conjecture 8.2 of [HMT] (arXiv:2612.27602) with the constant identified. The same method gives Conjecture 8.1 there. That is a secondary result (it is not part of the question), and its proof in Section 11 is shorter and refers back to the main proof.

**Theorem 2.** For the local modified model, $`\sqrt p\,[\lambda_1/p - \lambda_2\log(1/p)/\sqrt p - \log\tau_{loc}] \to \lambda_3`$ in probability.

**Where the constant comes from.** $`c - \lambda_3 = \int_0^\infty \log\frac{u(x)}{x+a}\,dx`$, where $`u(x)`$ is the growth rate per line of a filled square of
side $`xN`$. It solves $`(u-x)^2 = (2+\sqrt2)\,u^2 J(u^{-2})`$, with $`J`$ the generating function of the $`\oplus`$-indecomposable separable permutations. In the
local model only one-point blocks are allowed, $`J(t)`$ is replaced by $`t`$, and $`u = x + a`$.

**Inputs taken from the literature.** Everything at side lengths up to a large constant times $`N`$ is proved here from scratch. From side $`MN`$ to side
$`\Lambda = C_1\log(1/p)/p`$ the proof uses these results of [HMT] as stated or proved there (version 1 of the preprint, 16 December 2026). If one of them is changed in a later version, Sections 8 and 9 need the same change:

- (I1) Lemma 2.6 (quoted there from Holroyd 2003, Proposition 30): if $`R`$ is internally filled and $`|R|\gt 1`$, there are rectangles $`S,T \subsetneq R`$ filled by
  disjoint subsets of $`A`$ with $`[S\cup T] = R`$. Also the BK and Harris inequalities, and Lemma 2.5 (Aizenman-Lebowitz).
- (I2) The one-dimensional bound (21), and the bounds on $`\Omega(S,T)`$ summed over $`T`$ in Section 4.3 (Lemmas 4.7, 4.12, 4.16, 4.17). The inclusions that play the role of (61) and (63) there are proved here (Lemmas 9.2a, 9.2b).
- (I3) Proposition 7.1, the upper bound for one coarse step of the double-local model.
- (I4) The lower bound (8.1) below for the best local crossing from a square of side $`\mathsf a`$ to a square of side $`\mathsf a+\lceil\mathsf a^{2/3}\rceil`$. This is not a numbered statement of [HMT]. It is what the proof of their Proposition 6.1 establishes. Section 8 says where each step is.
- (I5) Proposition 3.8, an a priori bound, used once for very elongated rectangles.

$`C_1 \ll C_2`$ are the constants of [HMT]. They are fixed large numbers and may be increased, $`C_2`$ depending on $`C_1`$.

**Notation.** Rectangles are discrete, $`w,h`$ are width and height, $`\phi = w+h`$, sh and lng are the shorter and the longer side.
Two rectangles *touch* if their Euclidean distance is at most $`\sqrt2`$. Then $`[S\cup T]`$ is their hull, and in each coordinate the two intervals leave no gap.
The closure $`[A]`$ of a finite set is a union of pairwise non-touching rectangles, each filled by the points of $`A`$ in it, and any union of pairwise non-touching
rectangles is closed. $`I(R) = P_p([A\cap R]=R)`$. For $`S\subset R`$, $`C(S,R) = P_p([S\cup(A\cap R)]=R)`$. The second event depends only on $`A\cap(R\setminus S)`$, and
filling of $`S`$ followed by crossing from $`S`$ to $`R`$ fills $`R`$. We use the same letters for the events. Normalised quantities are

```math
Z(R) = N^{\phi(R)} I(R), \qquad r = (w(R),h(R))/N .
```

If $`R`$ is filled then every row and every column of $`R`$ contains a point of $`A`$. If $`R`$ is crossed from $`S`$, then every row and column of $`R`$ that does not meet $`S`$
contains a point of $`A\cap R`$. We call these rows and columns the *new lines*, and write $`(k,l)`$ for the number of new columns and new rows.
Finally $`\rho(s) = 1-e^{-qs}`$ is the probability that $`s`$ given sites contain a point of $`A`$, and $`\rho(s)\le ps`$.

## 1. Separable blocks

A *perfect set* is a filling set of an $`n\times n`$ box with exactly one point in each row and each column. By a theorem of Shapiro and Stephens (1991, restated in arXiv:2411.00753)
these are the separable permutations, counted by the large Schröder numbers. The short proofs are included, because their steps are used again.

**Lemma 1.1.** Let $`R`$ be a box, $`S`$ a sub-box at its lower left corner, $`M`$ the complementary box at the upper right corner (rows and columns not met by $`S`$). If
$`A\subset S\cup M`$ fills $`R`$, then $`A\cap S`$ fills $`S`$ and $`A\cap M`$ fills $`M`$.

*Proof.* By symmetry it is enough to treat $`M`$. Suppose $`[A\cap M]\ne M`$. Let $`K_1`$ be the component of $`[A\cap M]`$ that contains the lower left cell of $`M`$, if there is
one, and let $`H`$ be the hull of $`S\cup K_1`$ ($`H=S`$ if there is none). Let $`X\subset M`$ be another component. $`X`$ does not touch $`H`$. Indeed take $`x\in X`$, $`y\in H`$ at distance
at most $`\sqrt2`$. If $`K_1`$ does not exist, the only cell of $`M`$ within $`\sqrt2`$ of $`S`$ is the lower left cell, which is not in $`X`$. If $`K_1`$ exists, replace each coordinate of $`y`$ by its
maximum with the smallest coordinate of $`M`$. The new point lies in $`K_1`$ and is at least as close to $`x`$, so $`X`$ touches $`K_1`$, a contradiction. So $`A`$ is contained in a
union of pairwise non-touching rectangles, one of which is $`H`$, and $`[A]=R`$ forces $`H=R`$. Then $`K_1=M`$, a contradiction. $`\square`$

If $`A\subset S\cup M`$ as in the lemma with $`S,M\neq\varnothing`$, we call $`A`$ *$`\oplus`$-decomposable*. The mirror image (upper left and lower right corners) defines *$`\ominus`$-decomposable*.

**Lemma 1.2.** Let $`\sigma(t)=\sum s_nt^n`$ count perfect sets of the $`n\times n`$ box and let $`J(t)=\sum i_nt^n`$ count those that are not $`\oplus`$-decomposable. Then
$`\sigma = J/(1-J)`$ and

```math
t = \frac{J(1-2J)}{1-J}. \tag{1.1}
```

Both series have non-negative coefficients, $`J(t)=t+t^2+3t^3+11t^4+\dots`$, radius of convergence $`t_*=3-\sqrt8`$, and converge at $`t_*`$ with
$`J(t_*) = 1/(2+\sqrt2) = 1-1/\sqrt2`$, $`\sigma(t_*)=\sqrt2-1`$.

*Proof.* Let $`A`$ be perfect, $`n\ge2`$, and take $`S,T`$ from (I1), filled by disjoint $`A_1,A_2\subset A`$. Every column of $`S`$ meets $`A_1`$, so $`w(S)\le|A_1|`$, and likewise for $`T`$. As $`S,T`$
leave no gap, $`n\le w(S)+w(T)\le|A_1|+|A_2|\le n`$. So the column ranges are disjoint, and in the same way the row ranges are disjoint. Hence $`A`$ is $`\oplus`$- or $`\ominus`$-decomposable. It is not both.
If it were, with a $`\oplus`$ cut after column $`j`$ and a $`\ominus`$ cut after column $`j'`$, the point in the first column has row at most $`j`$ and larger than $`n-j'`$, and the
point in the last column has row larger than $`j`$ and at most $`n-j'`$, which is impossible. By Lemma 1.1 a $`\oplus`$-decomposable perfect set splits at all its cuts into perfect
sets that are not $`\oplus`$-decomposable, and conversely any sequence of at least two such sets, put corner to corner, is perfect. So the $`\oplus`$-decomposable ones have generating function $`J^2/(1-J)`$,
and by reflection so do the $`\ominus`$-decomposable ones. Hence $`\sigma=J/(1-J)`$ and $`J=t+J^2/(1-J)`$, which is (1.1). The derivative of $`J(1-2J)/(1-J)`$ is
$`(1-4J+2J^2)/(1-J)^2`$, positive for $`0\le J\lt 1-1/\sqrt2`$ and zero at the end point, where the value is $`3-\sqrt8`$. So $`J`$ is analytic on $`[0,t_*)`$ and singular at $`t_*`$, and by Pringsheim's theorem the radius is $`t_*`$.
Monotone convergence gives the values at $`t_*`$. $`\square`$

## 2. Crossings with a fixed number of new lines

**The trace monoid.** Consider letters $`N,S,E,W`$ (*strip letters*) and, for each corner NE, NW, SE, SW, one letter for each indecomposable block (*corner letters*: a perfect set that is not
$`\oplus`$-decomposable for NE and SW, not $`\ominus`$-decomposable for NW and SE). A letter *uses* the sides in its name. Two letters commute if and only if they use disjoint sets of sides.
A *trace* is a word up to exchanges of neighbouring commuting letters. Give weight $`x\beta`$ to $`N,S`$, weight $`y\alpha`$ to $`E,W`$, and $`(\alpha\beta)^n`$ to a corner block of size $`n`$. Let

```math
P_{k,l}(x,y) = [\alpha^k\beta^l]\ \sum_{\text{traces}} \text{weight}.
```

**Lemma 2.1.** With $`m=(1-x\beta)(1-y\alpha)`$ and $`J=J(\alpha\beta)`$,

```math
\sum_{k,l}P_{k,l}(x,y)\alpha^k\beta^l = \frac{1}{m^2-4mJ+2J^2} = \frac{1}{(m-(2+\sqrt2)J)(m-(2-\sqrt2)J)} =: Q(\alpha,\beta).
```

The series converges for $`\alpha,\beta\ge0`$ if $`\alpha\beta\le t_*`$, $`x\beta\lt 1`$, $`y\alpha\lt 1`$ and $`m\gt (2+\sqrt2)J(\alpha\beta)`$.

*Proof.* By the Cartier-Foata theorem the generating function of traces is the inverse of $`\sum_C(-1)^{|C|}\text{weight}(C)`$ over sets $`C`$ of pairwise commuting letters. Such a set uses each side at most once. Without
corner letters the sum is $`(1-x\beta)^2(1-y\alpha)^2=m^2`$. With exactly one corner letter, the two other sides are free for strip letters, which gives $`-J m`$ for each of four
corners. Two corner letters must be at opposite corners, which gives $`2J^2`$. For the convergence look at the ray $`(s\alpha,s\beta)`$, $`0\le s\le1`$. Along it $`m`$ decreases from 1 and $`J`$ increases from 0, so
the denominator stays positive on $`[0,1]`$. It is analytic on $`[0,1)`$ and continuous on $`[0,1]`$, so by Pringsheim's theorem the series in $`s`$, which has non-negative coefficients, converges on $`[0,1)`$, and by monotone
convergence also at $`s=1`$, with a finite sum. $`\square`$

**Lemma 2.2.** Fix $`k,l`$ and $`0\lt \varepsilon\lt M`$. Uniformly over rectangles $`S`$ with sides $`xN,yN`$, $`\varepsilon\le x,y\le M`$,

```math
N^{k+l}\sum_{R}C(S,R) = P_{k,l}(x,y)+O(1/N),
```

where $`R`$ runs over the $`(k+1)(l+1)`$ rectangles that contain $`S`$ and have $`k`$ more columns and $`l`$ more rows.

*Proof.* Let $`\omega=A\cap(R\setminus S)`$. A new line is hit either by a *strip point* (a point whose other coordinate is in the range of $`S`$) or by a point in one of the four corner boxes of $`R\setminus S`$, which
lies on two new lines. Put $`D=3(k+l)+3`$. Call a set $`H\subset R\setminus S`$ *exact* if each new line contains exactly one point of $`H`$ and every point is on a new line. If $`H`$ has $`n_s`$ strip points and $`n_c`$ corner points, this means $`n_s+2n_c=k+l`$.
Call it *generic* if any two strip points differ by at least $`D`$ in the coordinate that lies in the range of $`S`$ (when both are in the row direction or both in the column direction), and if this coordinate
has distance at least $`D`$ from the ends of the range of $`S`$.

(a) *Only exact generic sets matter.* If $`R`$ is crossed, $`\omega`$ contains a minimal set $`H`$ that hits all new lines, with $`|H|\le k+l`$ and $`n_s+2n_c\ge k+l`$. There are $`O(N^{n_s})`$ such $`H`$ with given
$`(n_s,n_c)`$, each has probability $`p^{n_s+n_c}=N^{-2n_s-2n_c}`$ to be in $`\omega`$. The total is $`O(N^{-(n_s+2n_c)})`$. So the $`H`$ with $`n_s+2n_c\gt k+l`$ contribute $`O(N^{-(k+l)-1})`$. Non-generic exact
sets are a fraction $`O(1/N)`$ of all exact sets and also contribute $`O(N^{-(k+l)-1})`$. Finally, $`H`$ exact and $`\omega\ne H`$ costs another factor $`p|R\setminus S|=O(1/N)`$. Hence, with $`\mathcal H`$ the set of
exact generic $`H`$ that cross from $`S`$ to $`R`$, $`C(S,R)=\sum_{H\in\mathcal H}P(\omega=H)+O(N^{-(k+l)-1})`$, the events are disjoint, and $`P(\omega=H)=p^{|H|}(1+O(1/N))`$.

(b) *Every $`H\in\mathcal H`$ is given by a word.* Induct on $`k+l\ge1`$. Some component $`T`$ of $`[H]`$ touches $`S`$, otherwise $`S\cup[H]`$ would be closed. Suppose $`T`$ contains a strip point $`z`$ in the range of the columns of $`S`$
(the other case is the same). All columns of $`T`$ contain points of $`H\cap T`$. By genericity no other point of $`H`$ lies in the column of $`z`$ or in a column next to it. So $`T`$ has width 1 and the column of $`z`$ contains no
other point, and a filled box of width 1 is full, so $`T=\{z\}`$. Then $`z`$ lies in the new row next to $`S`$. This is a strip letter. If $`T`$ contains no strip point, it lies in one corner box, because otherwise it would have columns or rows in the range of $`S`$ without points
of $`H`$. So $`T`$ touches $`S`$ exactly at a corner, say NE. $`T`$ is filled by $`H\cap T`$, which has exactly one point in each row and column of $`T`$, so it is a perfect set. The first block $`T_1`$ of its $`\oplus`$-decomposition (Lemma 1.1) is a corner letter.
In both cases $`S_1=[S\cup\{z\}]`$ or $`[S\cup T_1]`$ is a rectangle. The remaining points of $`H`$ form an exact set for the pair $`S_1\subset R`$ and cross from $`S_1`$ to $`R`$. Points in the corner boxes stay in the corner
boxes of $`S_1`$, because each new line has only one point. Strip points stay strip points with the same free coordinate. So the induction continues with genericity understood with respect to the original $`S`$.

(c) *A trace and the free coordinates of its strip letters determine $`H`$, and conversely.* Exchanging two neighbouring letters with disjoint sides does not change the set of points, since strip points have free coordinates in the range of the original $`S`$. So $`H`$ is a
function of the trace with labelled strip letters. For the converse let $`w=a_1w'`$ and $`w''=b_1b_2\cdots`$ be two words that give the same $`H`$. We show that $`a_1`$ can be moved to the front of $`w''`$. Removing it from both and
using induction then proves the claim. Suppose first $`a_1=N`$ with strip point $`z`$, in the first new row above $`S`$. Let $`b_i`$ be the first letter of $`w''`$ that uses the side $`N`$. Its rows start at the first new row above $`S`$, so $`b_i`$ contains the only point of
$`H`$ in this row, which is $`z`$, a strip point. Thus $`b_i`$ is a strip letter equal to $`a_1`$, and $`b_1,\dots,b_{i-1}`$ do not use $`N`$ and commute with it. Now let $`a_1`$ be a NE block $`T_1`$, and let $`b_i`$ be the first letter of $`w''`$ that uses $`N`$ or $`E`$. The points of $`H`$ in the first new row above $`S`$
and in the first new column to the right of $`S`$ belong to $`T_1`$, hence lie in the NE corner box. So $`b_i`$ is not a strip letter and not a NW or SE block. It is a NE block $`T_1'`$ whose lower left cell is that of $`T_1`$. If $`T_1\ne T_1'`$, one is strictly contained in the other, say $`T_1\subsetneq T_1'`$. The rows and columns of $`T_1`$
have their only points in $`T_1`$, so $`H\cap T_1'`$ is contained in $`T_1`$ and the complementary box, and $`T_1'`$ is $`\oplus`$-decomposable, a contradiction. So $`b_i=a_1`$, and the letters before it use neither $`N`$ nor $`E`$ and commute with it. Other letters are treated in the same way.
Conversely, every word with generic labels produces a set in $`\mathcal H`$ for exactly one $`R`$.

(d) *Counting.* For a trace with $`i`$ letters among $`N,S`$ and $`j`$ letters among $`E,W`$ there are $`(xN)^i(yN)^j(1+O(1/N))`$ generic labellings, and $`|H|=i+j+n_c`$ with $`k+l=i+j+2n_c`$. So its contribution to $`N^{k+l}\sum_RC(S,R)`$ is
$`N^{k+l-2(i+j+n_c)}(xN)^i(yN)^j(1+O(1/N))=x^iy^j(1+O(1/N))`$. $`\square`$

## 3. The rate function and the potential

**Lemma 3.1.** For every $`x\ge0`$ the equation $`(u-x)^2=(2+\sqrt2)u^2J(u^{-2})`$ has a unique solution $`u=u(x)`$ with $`u\ge u_0:=1+\sqrt2`$, $`u\geq x`$. The function $`u`$ is continuous, strictly increasing, $`u(0)=u_0`$, smooth on
$`(0,\infty)`$, and $`x+a\lt u(x)\le x+u_0`$, $`u(x)=x+a+O((1+x)^{-2})`$.

*Proof.* Note $`u_0^{-2}=3-\sqrt8=t_*`$. Put $`\psi(u)=a\,(u^2J(u^{-2}))^{1/2}`$ with $`u^2J(u^{-2})=1+\sum_{n\ge2}i_nu^{-2(n-1)}`$. It is strictly decreasing on $`[u_0,\infty)`$, larger than $`a`$, and $`\psi(u)=a+O(u^{-2})`$. At $`u_0`$ it equals $`a u_0(2+\sqrt2)^{-1/2}=u_0`$.
So $`x=u-\psi(u)`$ increases strictly from 0 to $`\infty`$ on $`[u_0,\infty)`$. Its derivative is at least 1 for $`u\gt u_0`$. All claims follow. $`\square`$

Let $`\ell=\log u`$, $`L(x)=\int_0^x\ell`$, and for $`x,y\ge0`$, $`m=(x+y)/2`$ (with $`0\log0=0`$)

```math
\Phi(x,y)=2L(m)+2m\log m-x\log x-y\log y .
```

**Lemma 3.2.** Let $`x,y\gt 0`$ and $`(\mathcal A,\mathcal B)=\nabla\Phi(x,y)`$.
1. $`\mathcal A=\log\frac{m\,u(m)}{x}`$ and $`\mathcal B=\log\frac{m\,u(m)}{y}`$.
2. $`\mathcal A+\mathcal B\ge2\log u(m)\ge\log(3+\sqrt8)`$, both $`\mathcal A,\mathcal B\ge\kappa_0:=\log\frac{1+\sqrt2}2\gt 0.188`$, and $`\mathcal A\ge\log y`$, $`\mathcal B\ge\log x`$.
3. $`\alpha=e^{-\mathcal A}`$, $`\beta=e^{-\mathcal B}`$ satisfy $`x\beta\lt 1`$, $`y\alpha\lt 1`$, $`\alpha\beta\le t_*`$ and $`(1-x\beta)(1-y\alpha)\ge(2+\sqrt2)J(\alpha\beta)`$.
4. $`\Phi`$ is continuous, non-decreasing in each variable, superadditive ($`\Phi(s)+\Phi(t)\le\Phi(s+t)`$), and $`\Phi(x,y)\ge\min(x,y)\log(3+\sqrt8)+\kappa_0|x-y|`$.

*Proof.* (1) is a direct computation. (2) $`\mathcal A+\mathcal B=\log(m^2u^2/(xy))`$ and $`xy\le m^2`$, $`u\ge1+\sqrt2`$. Also $`m/x\ge1/2`$, and $`mu\ge m^2\ge xy`$. (3) $`x\beta=y\alpha=xy/(mu)\le m/u\lt 1`$, and $`\alpha\beta=xy/(m^2u^2)\le u^{-2}\le t_*`$. By the
equation for $`u`$, $`(1-x\beta)(1-y\alpha)\ge(1-m/u)^2=(2+\sqrt2)J(u^{-2})\ge(2+\sqrt2)J(\alpha\beta)`$. (4) Monotonicity follows from (2). Write $`\Phi=2(L(m)-m\log2)+E(x,y)`$ with $`E(x,y)=x\log\frac{x+y}x+y\log\frac{x+y}y`$. $`E`$ is concave and
homogeneous of degree 1, hence superadditive. $`L`$ is convex with $`L(0)=0`$, hence superadditive. The lower bound follows by integrating (2) along the diagonal up to $`\min(x,y)`$ and then along a straight segment. $`\square`$

Part 3 says that the rates given by $`\nabla\Phi`$ are admissible in Lemma 2.1 (at the boundary of the domain of convergence only for $`x=y`$). This is what makes the diagonal the optimal path.

## 4. A counting bound for all filling sets

For a box $`R(\mathsf a,\mathsf b)`$ of width $`\mathsf a`$ and height $`\mathsf b`$ let $`g_n(\mathsf a,\mathsf b)`$ be the number of inclusion-minimal filling sets with $`n`$ points. Each row and column is hit, so $`n\ge\max(\mathsf a,\mathsf b)`$.

**Lemma 4.1.** Let $`a_*,b_*\ge1`$, $`y_1,y_2\in(0,1)`$ and

```math
D=\tfrac12\Big[\Big(\frac2{1-y_1}+a_*y_1\Big)\Big(\frac2{1-y_2}+b_*y_2\Big)-4\Big].
```

If $`D\lt t_*`$ and $`x_0=t_*-D`$, then for all $`\mathsf a\le a_*`$, $`\mathsf b\le b_*`$: $`\sum_ng_n(\mathsf a,\mathsf b)\,x_0^n\,y_1^{n-\mathsf a}y_2^{n-\mathsf b}\le\sqrt2-1`$.

*Proof.* Let $`G(x)=\sum_n x^n\sum_{\mathsf a\le a_*,\mathsf b\le b_*}g_n(\mathsf a,\mathsf b)y_1^{n-\mathsf a}y_2^{n-\mathsf b}`$, and let $`G^\oplus,G^\ominus`$ count the decomposable sets and $`G^{mix}`$ those with at least two points which are neither. A $`\oplus`$-decomposable minimal set $`A\subset S\cup M`$ splits into $`A\cap S`$, $`A\cap M`$, which
fill $`S`$ and $`M`$ by Lemma 1.1 and are minimal because $`A`$ is. The number of points, the width and the height are additive. Splitting until no part is $`\oplus`$-decomposable gives, coefficient by coefficient, $`G^\oplus\le\sum_{j\ge2}\mathcal J^j`$ with $`\mathcal J=G-G^\oplus`$. By reflection $`G^\ominus=G^\oplus`$.
Hence $`\mathcal J\le x+G^{mix}+\sum_{j\ge2}\mathcal J^j`$.

Let $`A`$ be counted by $`G^{mix}`$. By (I1) there are $`S,T`$ filled by disjoint $`A_1,A_2\subset A`$ with hull $`R`$. By minimality $`A=A_1\sqcup A_2`$ and $`A_1,A_2`$ are minimal. Let $`o_1=w(S)+w(T)-w(R)\ge0`$, $`o_2=h(S)+h(T)-h(R)\ge0`$. If $`o_1=o_2=0`$ then $`S,T`$ sit corner to corner and $`A`$ is
decomposable. So $`(o_1,o_2)\ne(0,0)`$. The weight of $`A`$ is the product of the weights of $`A_1`$ and $`A_2`$ times $`y_1^{o_1}y_2^{o_2}`$. Given the shapes and $`o_1`$, the horizontal relative position of $`T`$ and $`S`$ has 2 values if $`o_1\lt \min(w(S),w(T))`$ and at most $`a_*`$ values if $`o_1=\min(w(S),w(T))\ge1`$. The same holds vertically. Summing over the two orders
of the pair and dividing by 2 gives $`G^{mix}\le D\,G^2`$ coefficientwise.

Let $`\hat J,\hat G`$ be the power series with $`\hat J=x+D\hat G^2+\hat J^2/(1-\hat J)`$, $`\hat G=\hat J/(1-\hat J)`$. The coefficient of $`x^n`$ on the right sides only involves lower coefficients of $`\hat G`$ and $`\hat J`$, so by induction the coefficients of $`G,\mathcal J`$ are at most those of $`\hat G,\hat J`$. By Lemma 1.2, $`\hat G=\sigma(x+D\hat G^2)`$. If $`\hat G_{\lt n}`$ is the truncation to powers below $`n`$ and
$`\hat G_{\lt n}(x_0)\le\sqrt2-1`$, then $`\hat G_{\lt n+1}(x_0)\le\sigma(x_0+D\hat G_{\lt n}(x_0)^2)\le\sigma(x_0+D)=\sigma(t_*)=\sqrt2-1`$. Induction on $`n`$ finishes the proof. $`\square`$

**Lemma 4.2.** Let $`B_1,B_2\gt 0`$, $`y_i=B_i/N\lt 1`$, and $`x_0`$ as in Lemma 4.1 with $`x_0B_1B_2\ge2`$. Then for $`\mathsf a\le\mathsf b`$, $`\mathsf a\le a_*`$, $`\mathsf b\le b_*`$: $`Z(R(\mathsf a,\mathsf b))\le x_0^{-\mathsf a}(x_0B_1)^{-(\mathsf b-\mathsf a)}`$.

*Proof.* By the union bound $`Z\le\sum_ng_nN^{\mathsf a+\mathsf b-2n}=\sum_n[g_nx_0^ny_1^{n-\mathsf a}y_2^{n-\mathsf b}]\,x_0^{-n}B_1^{\mathsf a-n}B_2^{\mathsf b-n}`$. The bracket is at most $`\sqrt2-1`$, $`n\ge\mathsf b`$, and the other factor decreases by at least 2 from $`n`$ to $`n+1`$. So
$`Z\le2(\sqrt2-1)x_0^{-\mathsf b}B_1^{\mathsf a-\mathsf b}`$. $`\square`$

**Corollary 4.3.** (a) For every $`\eta\gt 0`$ there are $`\delta,N_0`$ such that for $`N\ge N_0`$ and all $`R`$ with lng$`(R)\le\delta N`$: $`Z(R)\le\big((3+\sqrt8)e^\eta\big)^{sh(R)}\le\exp(N\Phi(r)+\eta\phi(R))`$.
(b) For all $`\delta,M\gt 0`$ there are $`\varepsilon,N_0`$ such that for $`N\ge N_0`$ and all $`R`$ with sh$`(R)\le\varepsilon N`$ and $`\delta N\le`$ lng$`(R)\le MN`$: $`Z(R)\le\exp(N\Phi(r))`$. In fact $`Z(R)\le6^{sh(R)}e^{-(lng(R)-sh(R))}`$.

*Proof.* (a) Take $`a_*=b_*=\delta N`$ and $`B_1=B_2=7`$. As $`\delta\to0`$ and $`N\to\infty`$, $`D\to0`$ and $`x_0\to t_*=1/(3+\sqrt8)\gt 1/7`$. So $`x_0B_1\ge1`$ and $`x_0B_1B_2\ge2`$. Use Lemma 3.2(4). (b) Let the width be the shorter side. Take $`a_*=\varepsilon N`$, $`b_*=MN`$, $`B_1=\nu/\varepsilon`$, $`B_2=\nu/M`$, $`\nu=10^{-3}`$. For $`N`$
large $`D\le\frac12[(2+\nu)^2-4]+10^{-3}\lt t_*-1/6`$, so $`x_0\ge1/6`$. If $`\varepsilon`$ is small, $`x_0B_1B_2\ge\nu^2/(6\varepsilon M)\ge2`$ and $`6\varepsilon/\nu\le1/e`$. So $`Z\le6^{\mathsf a}e^{-(\mathsf b-\mathsf a)}`$. If also $`\varepsilon\le\delta/11`$, then $`\mathsf b-\mathsf a\ge10\mathsf a`$, so $`6^{\mathsf a}e^{-(\mathsf b-\mathsf a)}\le1\leq\exp(N\Phi(r))`$. $`\square`$

## 5. Upper bound at scale $`N`$

**Proposition 5.1.** For all $`M,\eta_0\gt 0`$ there is $`N_0`$ such that $`Z(R)\le\exp(N\Phi(r)+\eta_0N)`$ for all $`N\ge N_0`$ and all rectangles $`R`$ with $`\phi(R)\le MN`$.

*Proof.* Let $`0\lt \eta\lt 1`$. Choose $`\delta`$ from Corollary 4.3(a) with $`\eta/4`$ in place of $`\eta`$, then $`\varepsilon`$ from Corollary 4.3(b), then $`K`$ large, then $`N`$ large. Constants $`C`$ below may depend on $`\eta,\delta,\varepsilon,M`$, but not on $`K,N`$. Put

```math
E(\phi)=\eta\phi+C_0\log N\,\Big(\frac{4\phi}{\delta N}-1\Big)_+ .
```

We show $`Z(R)\le\exp(N\Phi(r)+E(\phi(R)))`$ by induction on $`\phi(R)`$. This proves the proposition, as $`E(MN)\le\eta MN+O(\log N)`$.
If lng$`(R)\le\delta N`$ or sh$`(R)\le\varepsilon N`$, Corollary 4.3 gives the claim. So let lng$`(R)\gt \delta N`$, sh$`(R)\gt \varepsilon N`$.

If $`R`$ is filled, apply (I1) repeatedly and always continue with the child of larger semi-perimeter. This gives $`R=R_0\supset R_1\supset\cdots`$, ending with one site, where $`R_{j-1}=[R_j\cup T_j]`$, $`\phi(T_j)\le\phi(R_j)`$ and $`R_j,T_j`$ are filled disjointly. Let $`j`$ be the first index with $`\phi(R)-\phi(R_j)\ge K`$. Put
$`S=R_j`$, $`T=T_j`$, $`R'=R_{j-1}`$, so $`\phi(R)-\phi(R')\lt K`$. One of the following cases occurs.

**Case (i): $`\phi(R)-\phi(S)\le K^2`$.** The probability is at most $`\sum_SI(S)C(S,R)`$. Let $`R`$ have $`k`$ more columns and $`l`$ more rows than $`S`$, $`\Delta=k+l\in[K,K^2]`$, $`s=(x,y)`$. The sides of $`S`$ are at least $`\varepsilon N/2`$. By Lemma 2.2 (translate, so that a sum over the positions of $`S`$ in $`R`$ is the sum over $`R`$ there) the terms with
given $`(k,l)`$ contribute to $`Z(R)`$ at most $`Z(S)[P_{k,l}(x,y)+C_K/N]`$. Let $`(\mathcal A,\mathcal B)=\nabla\Phi(s)`$ and choose $`\eta'`$ with $`(1-\eta')^{-1}=e^{\eta/4}`$. By Lemma 3.2(3) and strict monotonicity the point $`\alpha'=(1-\eta')e^{-\mathcal A}`$, $`\beta'=(1-\eta')e^{-\mathcal B}`$ satisfies the hypothesis of Lemma 2.1
with strict inequality, and by compactness $`Q(\alpha',\beta')\le C`$ for all $`x,y\in[\varepsilon/2,M]`$. So
$`P_{k,l}(x,y)\le C\alpha'^{-k}\beta'^{-l}=Ce^{\eta\Delta/4}e^{k\mathcal A+l\mathcal B}`$. As $`\Phi`$ is smooth on $`[\varepsilon/2,M]^2`$, $`k\mathcal A+l\mathcal B\le N(\Phi(r)-\Phi(s))+C_K/N`$. For $`N`$ large the term $`C_K/N`$ added to $`P_{k,l}`$ is smaller than $`e^{N(\Phi(r)-\Phi(s))}\geq1`$. With the induction hypothesis, case (i) contributes at most

```math
e^{N\Phi(r)+E(\phi(R))}\sum_{\Delta\ge K}(\Delta+1)\,C e^{\eta\Delta/4-\eta\Delta}\le\tfrac13e^{N\Phi(r)+E(\phi(R))}
```

for $`K`$ large.

**A bound for the last lines.** For $`R'\subset R`$ with $`\phi(R)-\phi(R')=\Delta''\lt K`$ we have $`N^{\Delta''}C(R',R)\le C_K':=(2K)^{K}(M+1)^K`$. Indeed all new lines must be hit. Choose which new columns and rows are hit in pairs by a common corner point, in at most $`K^K`$ ways, each pair with probability $`p`$. Every other new line is hit with probability at most $`(MN+K)p\le2(M+1)/N`$.

In the remaining cases $`\phi(R)-\phi(S)\gt K^2`$. Then $`R'=[S\cup T]`$ has $`k`$ more columns and $`l`$ more rows than $`S`$ with $`k+l\gt K^2-K`$, and we use the BK inequality and independence: the probability is at most $`\sum C(R',R)\,P(\cdot)`$ with $`P(\cdot)`$ either $`I(S)I(T)`$ or $`I(S)C(S,R')`$. There are at most $`K^4`$ choices of $`R'`$, and $`(k+1)(l+1)`$ positions of $`S`$ in $`R'`$ for given $`k,l`$. Let
$`r',s,t`$ be the normalised side vectors of $`R',S,T`$, and $`o_1=w(T)-k\ge0`$, $`o_2=h(T)-l\ge0`$ (no gaps).

**Case (ii): $`\phi(T)\le\delta N`$, or $`k=0`$, or $`l=0`$.** If $`k=0`$, all $`l`$ new rows are hit, so $`N^lC(S,R')\le(w(S)/N)^l\le e^{N(\Phi(r')-\Phi(s))}`$ by Lemma 3.2(2) ($`\mathcal B\ge\log x`$, and $`x`$ is constant on the segment from $`s`$ to $`r'`$). The case $`l=0`$ is the same. Let $`k,l\ge1`$ and $`\phi(T)\le\delta N`$. For given $`S,R'`$ the horizontal range of $`T`$ is
determined by $`w(T)`$, since $`T`$ must contain all new columns, on one side or on both, and in the second case the range of $`T`$ is that of $`R'`$. The same holds vertically. So by Corollary 4.3(a), with sh$`(T)\le\min(k,l)+o_1+o_2`$,

```math
\sum_TN^{k+l}I(T)\le\sum_{o_1,o_2\ge0}N^{-o_1-o_2}\big((3+\sqrt8)e^{\eta/4}\big)^{\min(k,l)+o_1+o_2}\le2e^{\eta(k+l)/4}(3+\sqrt8)^{\min(k,l)}\le2e^{\eta(k+l)/4}e^{N(\Phi(r')-\Phi(s))}.
```

The last step integrates Lemma 3.2(2) along the path from $`s`$ which first increases both coordinates by $`\min(k,l)/N`$. With the induction hypothesis for $`S`$ and $`\Phi(r')\le\Phi(r)`$, case (ii) contributes at most $`e^{N\Phi(r)+E(\phi(R))}\,2K^4C_K'\sum_{\Delta'\gt K^2-K}(\Delta'+1)^3e^{-3\eta\Delta'/4}`$. As $`\log C_K'=O(K\log K)`$, this is at most $`\frac13e^{N\Phi(r)+E(\phi(R))}`$ for $`K`$ large.

**Case (iii): $`k,l\ge1`$ and $`\phi(T)\gt \delta N`$.** Then also $`\phi(S)\gt \delta N`$. Put $`o=o_1+o_2`$, so $`\phi(S)+\phi(T)=\phi(R')+o`$ and $`s+t=r'+(o_1,o_2)/N`$. The coordinates of $`r'`$ are at least $`\varepsilon/2`$, so $`\nabla\Phi`$ is bounded on the relevant region and $`\Phi(s)+\Phi(t)\le\Phi(s+t)\le\Phi(r')+Co/N`$ by Lemma 3.2(4). By the induction hypothesis for $`S`$ and $`T`$

```math
N^{\phi(R')}I(S)I(T)=N^{-o}Z(S)Z(T)\le\exp\big(N\Phi(r')+Co-o\log N+E(\phi(S))+E(\phi(T))\big),
```

```math
E(\phi(S))+E(\phi(T))\le E(\phi(R'))+\eta o+\frac{4C_0\log N}{\delta N}\,o-C_0\log N .
```

For $`N`$ large the terms with $`o`$ sum to at most 0. The number of triples $`(R',S,T)`$ is at most $`(MN+1)^{12}`$, so with $`C_0=13`$ and $`N`$ large case (iii) contributes at most $`\frac13e^{N\Phi(r)+E(\phi(R))}`$. $`\square`$

## 6. Lower bound at scale $`N`$

**Proposition 6.1.** For every $`X\gt 0`$: $`\liminf_{N\to\infty}\frac1N\log Z(R_X)\ge2L(X)`$, where $`R_X`$ is a square of side $`\lfloor XN\rfloor`$.

*Proof.* Fix $`x\gt 0`$ and put $`\alpha=\beta=1/u(x)`$ in Lemma 2.1 with $`y=x`$. Then $`m=(2+\sqrt2)J`$. On the ray $`(s\alpha,s\alpha)`$ the function $`Q`$ tends to infinity as $`s\uparrow1`$. So $`\sum_{k,l}P_{k,l}(x,x)u(x)^{-(k+l)}=\infty`$. Hence for every $`J_0`$ there are $`k,l`$ with $`j=k+l\ge J_0`$ and $`P_{k,l}(x,x)\ge u(x)^j/j^3`$, because otherwise
the sum would be finite. By symmetry $`P_{l,k}(x,x)=P_{k,l}(x,x)`$. The coefficients of $`P_{k,l}`$ are non-negative, so $`P_{k,l}(x',y')\ge P_{k,l}(x,x)`$ for $`x',y'\ge x`$.

Let $`\varepsilon\gt 0`$ and let $`\varepsilon=x_0\lt x_1\lt \dots\lt x_n=X`$ have mesh at most $`\varepsilon`$. Choose $`(k_i,l_i)`$ for $`x=x_i`$ as above. From a filled square of side in $`[x_iN,x_{i+1}N]`$ make a crossing with $`(k_i,l_i)`$ new lines, then one with $`(l_i,k_i)`$ new lines, each at the best position. Crossings through successive rectangles use disjoint sets of
sites. By Lemma 2.2 the two steps multiply $`Z`$ by at least $`(1-o(1))\,[P_{k_i,l_i}(x_i,x_i)/(j_i+1)^2]^2\ge(1-o(1))\,u(x_i)^{2j_i}j_i^{-6}(j_i+1)^{-4}`$, and the side grows by $`j_i`$. Repeat this until the side is within $`j_i`$ of $`x_{i+1}N`$, and add the missing lines one by one, each with a factor bounded below. So $`\log Z`$ grows by at least
$`N(x_{i+1}-x_i)(2\log u(x_i)-20\log(J_0+1)/J_0)-o(N)`$ (for $`J_0\geq 3`$). At the start, $`I(R_\varepsilon)\ge p^{\lfloor\varepsilon N\rfloor}`$ by a full diagonal, so $`Z(R_\varepsilon)\ge1`$. Let $`N\to\infty`$, then $`J_0\to\infty`$, then $`\varepsilon\to0`$. $`\square`$

## 7. Functions at the scale $`1/q`$

Let $`f(z)=-\log(1-e^{-z})`$, so $`\rho(s)=e^{-f(qs)}`$, $`\int_0^\infty f=\lambda_1`$, $`h(z)=\frac{a}{2\sinh(z/2)}`$ and $`h_p(z)=\log(1+\sqrt p\,h(z))`$. Put for $`z\ge0`$

```math
F(z)=\int_0^zf(qt)\,dt,\qquad G(z)=\int_0^zh_p(qt)\,dt,\qquad \mathbf P(x,y)=4F(m)-F(x)-F(y)-2G(m),\quad m=\tfrac{x+y}2 .
```

Here $`x,y,m`$ are lengths and not normalised. For a rectangle $`V`$ write $`\mathbf P(V)=\mathbf P(w(V),h(V))`$. Let $`L_{loc}(x)=\int_0^x\log(u+a)du`$, $`\Phi_{loc}(x,y)=2L_{loc}(m)+2m\log m-x\log x-y\log y`$ and

```math
\Delta(x)=L(x)-L_{loc}(x)=\int_0^x\log\frac{u(v)}{v+a}dv,\qquad \Delta_\infty=\lim_{x\to\infty}\Delta(x).
```

By Lemma 3.1 the integrand is positive and $`O((1+v)^{-3})`$, so $`0\lt \Delta_\infty\lt \infty`$.

**Lemma 7.1.** (a) $`G(\infty)=N\big[\frac a2\log(1/p)+\lambda_3\big]+o(N)`$. (b) For fixed $`M`$, uniformly over rectangles $`V`$ with $`\phi(V)\le MN`$ and $`v`$ its normalised side vector, $`-\mathbf P(V)=-\phi(V)\log N+N\Phi_{loc}(v)+o(N)`$.

*Proof.* (a) Let $`P=a\sqrt p`$ and $`\theta=p^{1/4}`$. For $`z\le\theta`$, $`h_p(z)=\log(1+P/z)+O(Pz)`$. So $`\int_0^\theta h_p=P\log(\theta/P)+P+o(P)`$. For $`z\ge\theta`$, $`h_p(z)=\sqrt p\,h(z)+O(P^2/z^2)`$ and $`\int_\theta^\infty\frac{P\,dz}{2\sinh(z/2)}=-P\log\tanh(\theta/4)=P\log(4/\theta)+o(P)`$. The sum is
$`P[\log(4/P)+1]+o(P)=a\sqrt p\,[\frac12\log(1/p)+2\log2-\log a+1]+o(\sqrt p)`$. Divide by $`q=p(1+O(p))`$. (b) $`f(z)=-\log z+O(z)`$ gives $`F(xN)=N(x\log N-x\log x+x)+O(1)`$, and $`G(mN)=N\int_0^m\log(1+a/v)dv+o(N)=N(L_{loc}(m)-m\log m+m)+o(N)`$, uniformly. Insert this in $`\mathbf P`$. $`\square`$

**Lemma 7.2 (closed form).** $`\lambda_3+\Delta_\infty=c`$, and $`\Delta_\infty\gt 0`$.

*Proof.* Let $`w=\sqrt{J(u^{-2})}`$ along the curve $`u=u(x)`$. Then $`x=u-auw`$, $`w`$ decreases from $`w_0=(2+\sqrt2)^{-1/2}=1/a`$ at $`u=u_0`$ to 0, and by (1.1) with $`t=u^{-2}`$, $`u=\frac1w\sqrt{\frac{1-w^2}{1-2w^2}}`$. For $`U=u(X)`$, integration by parts gives

```math
\int_0^X\log u(x)dx=X\log U-\int_{u_0}^U\frac{x}{u}du=X\log U-(U-u_0)+a\int_{u_0}^Uw\,du,\qquad \int_{u_0}^Uw\,du=[uw]_{u_0}^U+\int_{w(U)}^{w_0}u\,dw .
```

Here $`u_0w_0=u_0/a`$, and $`uw\to1`$ as $`u\to\infty`$. Also $`L_{loc}(X)=(X+a)\log(X+a)-a\log a-X`$ and $`U=X+a+O(X^{-2})`$. Hence

```math
\Delta_\infty=\lim_{U\to\infty}\Big[-a\log U-a+u_0+a\log a+a-u_0+a\int_{w(U)}^{w_0}u\,dw\Big]=a\lim_{U\to\infty}\Big[\log a-\log U+\int_{w(U)}^{w_0}\sqrt{\tfrac{1-w^2}{1-2w^2}}\frac{dw}w\Big].
```

Substitute $`r=\sqrt{(1-w^2)/(1-2w^2)}`$, that is $`w^2=\frac{r^2-1}{2r^2-1}`$. The integrand becomes $`\frac{r^2dr}{(2r^2-1)(r^2-1)}=\big(\frac1{r^2-1}-\frac1{2r^2-1}\big)dr`$, with primitive $`\frac12\log\frac{r-1}{r+1}-\frac1{2\sqrt2}\log\frac{\sqrt2r-1}{\sqrt2r+1}`$. At $`w_0`$ we have
$`r^2=\frac{2+\sqrt2}2`$, so $`r=a/\sqrt2`$. As $`w\to0`$, $`r=1+w^2/2+O(w^4)`$ and $`w(U)=(1+o(1))/U`$, so the primitive at the lower end is $`-\log U-\log2+\frac1{\sqrt2}\log(1+\sqrt2)+o(1)`$. Therefore

```math
\Delta_\infty=a\Big[\log a+\log2-\tfrac1{\sqrt2}\log(1+\sqrt2)+\tfrac12\log\tfrac{a-\sqrt2}{a+\sqrt2}-\tfrac1{2\sqrt2}\log\tfrac{a-1}{a+1}\Big].
```

Adding $`\lambda_3=a(2\log2+1-\log a)`$ gives $`c`$. Positivity was noted above. $`\square`$

**Lemma 7.3 (what the potential gains).** For $`x,y\gt 0`$ let $`D(x,y)=f(qx)+f(qy)-2f(qm)\ge0`$. As differential forms

```math
f(qx)dy+f(qy)dx-d\mathbf P=\big(D(x,y)+h_p(qm)\big)(dx+dy). \tag{7.1}
```

There is an absolute constant $`C`$ such that for small $`q`$ and $`0\lt x\le y\le1/q^2`$, with $`X=qx`$,

```math
\sqrt q\,h(qx)-h_p(qm)-D(x,y)\le Cq\big(X^{-2}+\log(1/q)\big). \tag{7.2}
```

*Proof.* $`\partial_x\mathbf P=2f(qm)-f(qx)-h_p(qm)`$ and the same with $`y`$, which gives (7.1). $`D\ge0`$ because $`f`$ is convex. For (7.2) note first $`\sqrt q\,h(z)-h_p(z)\le(\sqrt q-\sqrt p)h(z)+\frac p2h(z)^2\le Cq(1+z^{-2})`$, by $`\log(1+v)\ge v-v^2/2`$. It remains to bound
$`\sqrt q\,(h(X)-h(qm))-D`$. Put $`g(z)=\frac1{2\sinh(z/2)}`$. Then $`f''=g^2`$, $`h=ag`$, $`|h'(z)|=\frac a2\coth(z/2)g(z)`$. Let $`\mu=qm`$, $`\zeta=\mu-X`$. As $`f''\gt 0`$,

```math
D=\int_0^\zeta\int_{-s}^{s}f''(\mu+v)dv\,ds\ge\int_0^\zeta\int_0^sf''(\mu-v)dv\,ds=\int_0^\zeta w\,g(X+w)^2dw .
```

So the quantity is at most $`\int_0^\zeta(b\,g-w\,g^2)dw`$ with $`z=X+w`$ and $`b=\sqrt q\,\frac a2\coth(z/2)`$. For $`w\le\sqrt q`$ bound the integrand by $`bg\le C\sqrt q(1+X^{-2})`$, which contributes $`Cq(1+X^{-2})`$. For $`w\gt \sqrt q`$ the integrand is at most $`b^2/(4w)`$, and it is positive only if
$`w\lt b/g=\sqrt q\,a\cosh(z/2)`$. Where $`z\le2`$ this means $`w\le3\sqrt q`$, and $`b^2\le Cq/X^2`$, so the contribution is at most $`CqX^{-2}\int_{\sqrt q}^{3\sqrt q}dw/w\le CqX^{-2}`$. Where $`z\gt 2`$, $`b^2\le Cq`$ and the contribution is at most $`Cq\int_{\sqrt q}^{1/q}dw/w\le Cq\log(1/q)`$. $`\square`$

## 8. Lower bound for the filling probability of a critical square

**Proposition 8.1.** There is a side $`\Lambda'\in[\Lambda/2,\Lambda]`$ with $`\log I(R(\Lambda',\Lambda'))\ge-\frac{2\lambda_1}q+2G(\infty)+2\Delta_\infty N-o(N)`$.

*Input (I4).* Let $`R_{\mathsf b}`$ be a square of side $`\mathsf b=\mathsf a+\lceil\mathsf a^{2/3}\rceil\le\Lambda`$ with $`\mathsf a\ge q^{-4/9}`$, and let $`Q`$ run over the squares of side $`\mathsf a`$ in $`R_{\mathsf b}`$. Then

```math
\max_QP(C_{loc}(Q,R_{\mathsf b}))\ge\exp\Big(-\frac2q\int_{q\mathsf a}^{q\mathsf b}f+(2-q^{5/54})(\mathsf b-\mathsf a)h_p(q\mathsf a)-C_1^2\log(1/q)\Big). \tag{8.1}
```

Proposition 6.1 of [HMT] states the bound (8.1) for the ratio $`P(I_{loc}(R_{\mathsf b}))/P(I_{loc}(R_{\mathsf a}))`$. Its proof (their Section 6.2) runs as follows. The first display bounds the ratio from below by the left side of (8.1), and the ratio is not used again. By their Corollary 5.3,
$`P(C_{loc}(Q,R_{\mathsf b}))=e^{4(\mathsf b+1)q}P(\mathcal F^Q(\infty)=R_{\mathsf b})`$ with their Markov chain $`\mathcal F^Q`$. In (123) the maximum over $`Q`$ is bounded below by $`q^3`$ times the sum over $`Q`$. This sum is bounded below by the sum over good trajectories, whose probabilities are (125) and whose number is (126) with (128).
This gives (129), and the last display of the section turns (129) into the right side of (8.1). So every displayed lower bound after the first display is a lower bound for the left side of (8.1).

*Proof of Proposition 8.1.* Fix $`X`$ and start from a filled square of side $`\mathsf a_0=\lfloor XN\rfloor`$. For small $`p`$ we have $`\mathsf a_0\ge q^{-4/9}`$. Let $`\mathsf a_{i+1}=\mathsf a_i+\lceil\mathsf a_i^{2/3}\rceil`$ and let $`\Lambda'`$ be the last term not larger than $`\Lambda`$. If a square $`Q\subset R_{\mathsf a_{i+1}}`$ of side $`\mathsf a_i`$ is filled and $`C_{loc}(Q,R_{\mathsf a_{i+1}})`$ occurs, then
$`R_{\mathsf a_{i+1}}`$ is filled, and the two events are independent. So $`I(R_{\mathsf a_{i+1}})/I(R_{\mathsf a_i})`$ is at least the right side of (8.1) with $`\mathsf a=\mathsf a_i`$.
There are at most $`q^{-1/3}\log^{1/2}(1/q)`$ steps, so the logarithms cost $`o(N)`$. As $`h_p`$ decreases, $`\sum(\mathsf a_{i+1}-\mathsf a_i)h_p(q\mathsf a_i)\ge G(\Lambda')-G(\mathsf a_0)`$. By Lemma 7.1(a) the factor $`q^{5/54}`$ costs $`o(N)`$, and $`G(\infty)-G(\Lambda')=o(1)`$ for $`C_1`$ large. With Proposition 6.1 and $`\frac2q\int_{q\mathsf a_0}^\infty f=\frac{2\lambda_1}q-2F(\mathsf a_0)`$,

```math
\log I(R(\Lambda',\Lambda'))\ge-2XN\log N+2NL(X)-\frac{2\lambda_1}q+2F(\mathsf a_0)+2G(\infty)-2G(\mathsf a_0)-o(N).
```

By Lemma 7.1(b) on the diagonal, $`2F(\mathsf a_0)-2G(\mathsf a_0)=2XN\log N-2NL_{loc}(X)+o(N)`$, because $`\Phi_{loc}(X,X)=2L_{loc}(X)`$. So the error-free part is $`-\frac{2\lambda_1}q+2G(\infty)+2N\Delta(X)`$. Let $`p\to0`$ and then $`X\to\infty`$. $`\square`$

## 9. Upper bound for the filling probability of critical rectangles

**Proposition 9.1.** Uniformly over rectangles $`R`$ with sides at most $`\Lambda`$ and $`\phi(R)\ge\Lambda/2`$: $`\log I(R)\le-\frac{2\lambda_1}q+2G(\infty)+2\Delta_\infty N+o(N)`$.

Let $`b_0\ge1`$ be a large constant, sent to infinity at the end, after $`p\to0`$. Put $`s_0=b_0^2N`$. Constants $`C`$ may depend on $`C_1,C_2`$ but not on $`b_0`$. $`C_{2loc}`$, $`\Omega(S,T)`$, $`T'`$, $`\bar R`$, and *double-local split* are as in [HMT], Sections 2 and 4. $`\bar R`$ is the three-fold expansion of $`R`$.

### 9.1 Reduction to double-local growth from a base rectangle

Call $`B`$ a *base* if $`|B|\lt b_0/p`$. Let $`\mathcal I_B(R)`$ be the event that some base $`B\subset R`$ is filled and $`C_{2loc}(B,R)`$ occurs, and $`\bar{\mathcal I}_B(R)=\bigcup_{R\subset R''\subset\bar R}\mathcal I_B(R'')`$.

**Conventions for the double-local model.** For a germ $`x\in X`$ let $`[X]_2^x`$ be the double-local closure of [HMT], (8) and (11). In words: an infected neighbour of a germ becomes a germ, and if two opposite corners $`u,v`$ of a 4-cycle ($`\|u-v\|=\sqrt2`$) are infected and both within $`\sqrt5`$ of the same germ, then the two other corners become infected.
(Formula (11) of [HMT] does not repeat the condition $`\|u-v\|=\sqrt2`$. The sentence after it speaks of opposite corners of a 4-cycle, and the inclusion $`\mathcal I_{2loc}\subset\mathcal I`$ needs it. We use this reading.) $`C_{2loc}(X,Y)`$ is the event that $`[X\cup(A\cap Y)]_2^x=Y`$ for some $`x\in X`$. The closure of a finite set is a rectangle. We use three simple facts.

- (M1) *Monotonicity.* If $`X\subset X'`$ and the germs at time 0 are $`G\subset G'`$, then the germs and the infected sites from $`(G,X)`$ are at every time contained in those from $`(G',X')`$. This is an induction on time, since the rules (8) and (11) are increasing. In particular $`I(R)`$, $`C_{2loc}(X,Y)`$, $`\mathcal I_B(R)`$ and $`\bar{\mathcal I}_B(R)`$ are increasing events in $`A`$.
- (M2) *Any start in a full rectangle.* If $`Z`$ is a full rectangle and $`z\in Z`$, then after finitely many steps all sites of $`Z`$ are germs. So if $`X\subset Z`$, $`Y\cup Z\subset W`$ and $`C_{2loc}(X,Y)`$ occurs, then $`[Z\cup(A\cap W)]_2^z\supset Y`$ for every $`z\in Z`$, by (M1).
- (M3) *Touching a full connected set.* If $`z\in A`$ is within $`\sqrt2`$ of a germ, then $`z`$ becomes a germ. If a connected set of infected sites contains a germ, all of it becomes germs.

**Lemma 9.2a (which splits are needed).** Let $`R`$ be filled. Then $`\mathcal I_B(R)`$ occurs, or there are a rectangle $`Q\subset R`$ with $`|Q|\ge b_0/p`$ and rectangles $`S,T\subset Q`$ with $`[S\cup T]=Q`$ such that $`I(S)\circ I(T)\circ C_{2loc}(Q,R)`$ occurs and

```math
w(S),w(T)\lt w(Q),\qquad h(S),h(T)\lt h(Q),\qquad \text{sh}(S),\text{sh}(T)\ge2,\qquad \text{lng}(S),\text{lng}(T)\ge3. \tag{9.0}
```

Every pair with (9.0) is a split that is not double-local in the sense of [HMT], Definition 4.4.

*Proof.* Consider all rectangles $`Q\subset R`$ such that $`Q`$ is filled and $`C_{2loc}(Q,R)`$ occurs. $`Q=R`$ is one of them. Choose one with $`\phi(Q)`$ minimal. If $`|Q|\lt b_0/p`$, then $`\mathcal I_B(R)`$ occurs. Otherwise $`|Q|\gt 1`$, and (I1) gives $`S,T\subsetneq Q`$ with hull $`Q`$, filled by disjoint subsets $`A_1,A_2`$ of $`A\cap Q`$. Here $`[S\cup T]=Q`$ is the closure, so $`S`$ and $`T`$ are within distance $`\sqrt2`$ of each other. As $`C_{2loc}(Q,R)`$ depends only on $`A\cap(R\setminus Q)`$, the three
events occur disjointly. If $`C_{2loc}(S,Q)`$ occurred, then $`C_{2loc}(S,R)`$ would occur (stacking, [HMT], Observation 2.3), against the choice of $`Q`$. So neither $`C_{2loc}(S,Q)`$ nor $`C_{2loc}(T,Q)`$ occurs. We show that this forces (9.0). By symmetry we discuss $`S`$ as the growing rectangle.

*Strict sides.* Let $`w(S)=w(Q)`$. Since the hull is $`Q`$ and there are no gaps, all rows of $`Q\setminus S`$ are rows of $`T`$. $`T`$ is filled by $`A_2`$, so each of these rows contains a point of $`A`$ inside $`Q`$. By one-dimensional growth ([HMT], Observation 2.4, used above and below $`S`$) $`C_{loc}(S,Q)`$ occurs, a contradiction. The same holds for heights and for $`T`$.
*Thin rectangles.* Let sh$`(T)=1`$. A filled rectangle of width or height 1 consists of points of $`A`$. $`T`$ is connected and has a site within $`\sqrt2`$ of $`S`$. By (M2) and (M3) all of $`T`$ becomes germs from $`S`$, so the closure is a rectangle that contains $`S\cup T`$, which is $`Q`$. A contradiction. The same holds with $`S`$ and $`T`$ exchanged.
*Two by two.* Let sh$`(T)=`$ lng$`(T)=2`$. As $`T`$ is filled, $`A\cap T`$ contains two opposite corners $`u,v`$ of $`T`$. Let $`t\in T`$, $`w\in S`$ have distance at most $`\sqrt2`$. If $`t\in\{u,v\}`$, then $`t`$ becomes a germ by (M3) and then the opposite corner, which is within $`\sqrt2`$ of $`t`$, does too. If $`t\notin\{u,v\}`$, then $`u-t`$ and $`v-t`$ are unit vectors, and each coordinate of $`t-w`$ is at most 1 in absolute value. So
$`\|u-w\|,\|v-w\|\le\sqrt5`$, and by (11) all of $`T`$ becomes infected and then becomes germs by (M3). In both cases the closure is $`Q`$, a contradiction. This proves (9.0).

*Not double-local.* By Definition 4.4 of [HMT] a split is double-local if sh$`(S)=1`$, sh$`(T)=1`$, lng$`(S)=2`$, lng$`(T)=2`$, sh$`(Q)=\max(\text{sh}(S),\text{sh}(T))`$ or lng$`(Q)=\max(\text{lng}(S),\text{lng}(T))`$. The first four are excluded by (9.0). As both sides of $`Q`$ are larger than the corresponding sides of $`S`$ and of $`T`$, the minimum and the maximum of the sides are larger too, which excludes the last two. $`\square`$

*Remark.* The strict inequalities (9.0) do not follow from Definition 4.4 alone. A $`10\times5`$ rectangle below an $`8\times7`$ rectangle (width times height) has a $`10\times12`$ hull, and this split is not double-local. This is why (61) of [HMT] is replaced by Lemma 9.2a. Under (9.0) $`T`$ contains new columns of $`Q`$ on one side of $`S`$ only, since otherwise $`w(T)=w(Q)`$, and in the same way new rows on one side only.
So $`T`$ contains the site diagonally next to one corner of $`S`$, and for given $`S`$ there are at most $`4st`$ positions for $`T`$ of dimensions $`(s,t)`$. This is the count used in Section 4.3 of [HMT] (their Observation 4.15).

**Lemma 9.2b (the inclusion that replaces (63)).** Let $`S,T`$ be as in (9.0), $`Q=[S\cup T]\subset R`$, and let $`T'`$ be a translate of $`T+\{0,1\}^2`$ with $`Q\subset S+T'`$. Then

```math
\bar{\mathcal I}_B(S)\cap C_{2loc}(S,S+T')\cap C_{2loc}(Q,R)\subset\bar{\mathcal I}_B(R).
```

*Proof.* Let the three events occur. There are $`S''`$ with $`S\subset S''\subset\bar S`$ and a filled base $`B\subset S''`$ with $`C_{2loc}(B,S'')`$. Let $`W`$ be the hull of $`S''\cup(S+T')\cup R`$ and let $`V=[B\cup(A\cap W)]_2^z`$ with $`z\in B`$. $`V`$ is a rectangle in $`W`$. By (M2) with $`X=Z=B`$ it contains $`S''`$, hence $`S`$. Once $`S`$ consists of germs, (M1) and (M2) with $`X=Z=S`$ give $`S+T'\subset V`$, hence
$`Q\subset V`$, and then with $`X=Z=Q`$ they give $`R\subset V`$. So $`V`$ contains $`W`$, and $`V=W`$. Hence $`C_{2loc}(B,W)`$ and $`\mathcal I_B(W)`$ occur. Clearly $`R\subset W`$. It remains to see $`W\subset\bar R`$. $`\bar R`$ extends $`R`$ by $`w(R)`$ to the left and right and by $`h(R)`$ up and down. As $`S\subset R`$, $`\bar S\subset\bar R`$. The width of $`S+T'`$ is $`w(S)+w(T)`$ and it contains $`Q`$, so it exceeds $`Q`$ on each side by at most
$`w(S)+w(T)-w(Q)\le w(S)\le w(R)`$, and likewise for heights. So $`S+T'\subset\bar R`$. $`\square`$

**Lemma 9.2.** For all $`R`$ with sides at most $`\Lambda`$: $`I(R)\le\exp(Cb_0^{-1/4}N+o(N))\,P(\bar{\mathcal I}_B(R))`$.

*Proof.* Let $`\Psi(R)=I(R)/P(\bar{\mathcal I}_B(R))`$. If $`R`$ is a base, $`\Psi(R)\le1`$. Otherwise Lemma 9.2a applies, and we name the two rectangles so that sh$`(S)\ge`$ sh$`(T)`$. With sums over the pairs with (9.0) in $`R`$ and $`|[S\cup T]|\ge b_0/p`$,

```math
\Psi(R)\le1+\sum_{(S,T)}\frac{P(I(S)\circ I(T)\circ C_{2loc}([S\cup T],R))}{P(\bar{\mathcal I}_B(R))}\le1+\sum_{(S,T)}\Omega(S,T)\Psi(S),\qquad\Omega(S,T)=\frac{I(T)}{P(C_{2loc}(S,S+T'))}. \tag{9.1}
```

For the second inequality, the BK inequality bounds the numerator by $`I(S)I(T)P(C_{2loc}([S\cup T],R))`$. By Lemma 9.2b and the Harris inequality for three increasing events (M1), the denominator is at least $`P(\bar{\mathcal I}_B(S))P(C_{2loc}(S,S+T'))P(C_{2loc}([S\cup T],R))`$.

For $`b_0\ge C_2^5`$ all pairs in (9.1) belong to the family $`\mathcal D_0`$ of [HMT], (87), since they are not double-local and $`p|S+T'|\ge b_0`$. We apply their bounds on $`\Omega(S,T)`$ to the pairs with (9.0) only. These bounds use the dimensions of $`S`$ and $`T`$, and the sums over $`T`$ use the count of at most $`4st`$ positions, which holds under (9.0) by the remark above (or at most $`\Lambda^4`$ positions, up to a constant, for the large $`T`$). In this way their Section 4.3 bounds $`\sum_T\Omega(S,T)`$ for fixed $`S`$ of dimensions $`(c,d)`$. For long side of $`T`$ at least $`\log^5(1/p)`$ and sh$`(T)\le1/(C_2q)`$, unless both lng$`(T)`$ and sh$`(S)`$ are at most $`\log^{18}(1/p)`$, it is at most $`e^{-\log^4(1/p)}`$ (Lemma 4.16).
For sh$`(T)\gt 1/(C_2q)`$ it is at most $`\Lambda^4e^{-1/(C_2^3q)}`$ (Lemma 4.7). If lng$`(T)`$, sh$`(S)\le\log^{18}(1/p)`$, it is at most $`\Lambda^4e^{\log^{20}(1/p)}`$ (Lemma 4.12). For the remaining small $`T`$ it is at most $`C_1(pcd)^{-3}`$ if $`pcd\le\log^{18}(1/p)`$ and at most $`C_1C_2^9\log^9(1/p)(pcd)^{-3}`$ otherwise (Lemma 4.17). In this last case sh$`(S)\gt 2`$ lng$`(T)`$ by
their (96), so $`pcd\ge p|S+T'|/4\ge b_0/4`$. By (9.0) $`c\lt w([S\cup T])\le w(R)`$ and $`d\lt h([S\cup T])\le h(R)`$, and there are at most $`4(w(R)-c)(h(R)-d)`$ translates of $`S`$ in $`R`$. So with $`\Psi(\mathsf a,\mathsf b)=\Psi(R(\mathsf a,\mathsf b))`$, $`\mathsf l=\log(1/p)`$,

```math
\Psi(\mathsf a,\mathsf b)\le1+\sum_{c\lt \mathsf a,\,d\lt \mathsf b}(\mathsf a-c)(\mathsf b-d)\,\omega(c,d)\,\Psi(c,d),\qquad
\omega(c,d)=\frac{\mathsf L(c,d)}{(pcd)^3}\mathbb 1_{pcd\ge b_0/4}+e^{-\mathsf l^4/2}+\mathbb 1_{c\wedge d\le\mathsf l^{18}}e^{\mathsf l^{21}},
```

with $`\mathsf L=4C_1`$ if $`pcd\le\mathsf l^{18}`$ and $`\mathsf L=4C_1C_2^9\mathsf l^9`$ otherwise. Iterating, $`\Psi(\mathsf a,\mathsf b)`$ is at most the sum over chains $`(c_1,d_1)\lt \dots\lt (c_n,d_n)=(\mathsf a,\mathsf b)`$, increasing strictly in both coordinates, of $`\prod_i(c_{i+1}-c_i)(d_{i+1}-d_i)\omega(c_i,d_i)`$. Cut each chain into at most four consecutive parts.

*Part 1: $`c_i\wedge d_i\le\mathsf l^{18}`$.* There are at most $`\mathsf l^{18}`$ such indices, each with at most $`\Lambda^2`$ choices and a factor at most $`\Lambda^2(e^{\mathsf l^{21}}+4C_1C_2^9\mathsf l^9+1)`$. The total is $`e^{O(\mathsf l^{40})}=e^{o(N)}`$. *Part 2: $`c_i\wedge d_i\gt \mathsf l^{18}`$, $`pc_id_i\lt b_0/4`$.* Only the term $`e^{-\mathsf l^4/2}`$ is present, and the sum over all such chains is at most
$`\sum_n(\Lambda^4e^{-\mathsf l^4/2})^n\le2`$. *Parts 3 and 4: $`b_0/4\le pc_id_i\le\mathsf l^{18}`$, and $`pc_id_i\gt \mathsf l^{18}`$.* In each part $`\mathsf L`$ is constant. We show that for a chain part starting at $`(c_1,d_1)`$ with $`pc_1d_1\ge\vartheta\ge1`$ the sum over chains to any fixed end point is at most

```math
\exp\big(16\,\mathsf L^{1/4}\vartheta^{-1/4}N+O(\mathsf l^2)\big). \tag{9.2}
```

With $`\vartheta=b_0/4`$ and $`\vartheta=\mathsf l^{18}`$ this gives $`e^{Cb_0^{-1/4}N}`$ and $`e^{o(N)}`$. The at most $`\Lambda^8`$ choices of the points where the parts begin cost $`e^{O(\mathsf l)}`$, and the lemma follows.

*Proof of (9.2).* Choose $`\lambda,\mu\gt 0`$ with $`\lambda\mu=16\sqrt{\mathsf L}\,p^{-3/2}`$ and $`\lambda c_1^{-1/2}=\mu d_1^{-1/2}`$. Let

```math
V(c,d)=\exp\Big(\int_{c_1}^c\lambda t^{-3/2}dt+\int_{d_1}^d\mu t^{-3/2}dt\Big)\,\Lambda^{10(\lfloor\log_2c\rfloor+\lfloor\log_2d\rfloor)} .
```

Let $`\Sigma(c,d)`$ be the sum over chains from $`(c_1,d_1)`$ to $`(c,d)`$. Then $`\Sigma(c_1,d_1)=1\le V(c_1,d_1)`$, and $`\Sigma\le V`$ follows by induction if $`\sum_{c\lt \mathsf a,d\lt \mathsf b}(\mathsf a-c)(\mathsf b-d)\omega(c,d)V(c,d)\le V(\mathsf a,\mathsf b)`$. The terms where $`c,\mathsf a`$ or $`d,\mathsf b`$ lie in different dyadic blocks sum to at most
$`\Lambda^{-10}\Lambda^4(\mathsf L+1)V(\mathsf a,\mathsf b)\le\frac14V(\mathsf a,\mathsf b)`$, because $`pcd\ge1`$. The terms with $`e^{-\mathsf l^4/2}`$ sum to at most $`\frac14V(\mathsf a,\mathsf b)`$. In the other terms $`c\gt \mathsf a/2`$, $`d\gt \mathsf b/2`$, and with $`\theta_1=\lambda\mathsf a^{-3/2}`$, $`\theta_2=\mu\mathsf b^{-3/2}`$ they are at most

```math
\frac{64\,\mathsf L}{p^3\mathsf a^3\mathsf b^3}V(\mathsf a,\mathsf b)\sum_{i\ge1}ie^{-i\theta_1}\sum_{j\ge1}je^{-j\theta_2}\le\frac{64\,\mathsf L}{p^3\mathsf a^3\mathsf b^3}\cdot\frac{\mathsf a^3\mathsf b^3}{\lambda^2\mu^2}V(\mathsf a,\mathsf b)=\tfrac14V(\mathsf a,\mathsf b),
```

as $`\sum_iie^{-i\theta}=\frac1{4\sinh^2(\theta/2)}\le\theta^{-2}`$. Finally the exponent in $`V`$ is at most $`2\lambda c_1^{-1/2}+2\mu d_1^{-1/2}=4(\lambda\mu)^{1/2}(c_1d_1)^{-1/4}\le16\,\mathsf L^{1/4}p^{-3/4}(p/\vartheta)^{1/4}=16\,\mathsf L^{1/4}\vartheta^{-1/4}N`$. This is (9.2). $`\square`$

### 9.2 Growth from side about $`s_0`$

By Lemma 9.2 we have to bound $`P(\mathcal I_B(R''))`$ for the at most $`(3\Lambda)^4`$ rectangles $`R''`$ between $`R`$ and $`\bar R`$. Their sides are at most $`3\Lambda`$ and $`\phi(R'')\ge\Lambda/2`$.

**Lemma 9.3.** If $`C_{2loc}(S,R'')`$ occurs and $`S\ne R''`$, there is a rectangle $`V`$ with $`S\subset V\subsetneq R''`$ such that $`C_{2loc}(S,V)`$ and $`C_{2loc}(V,R'')`$ occur and $`R''`$ has $`(i,j)`$ more columns and rows than $`V`$ with $`(i,j)\in\{(1,0),(0,1),(1,1),(2,2)\}`$.

*Proof.* This is the argument for (131) in [HMT]. Let $`x\in S`$ be the germ and $`A'\subset A\cap(R''\setminus S)`$ minimal such that the double-local closure of $`S\cup A'`$ from $`x`$ is $`R''`$. Among proper subsets $`A''`$ of $`A'`$ choose one whose closure $`V`$, a rectangle, has maximal $`\phi`$. By minimality $`V\ne R''`$. By the definition of the dynamics, either some $`z\in A'\setminus V`$ is at distance at most
$`\sqrt2`$ from $`V`$, or the double-local mechanism applies to two points of $`A'\setminus V`$ at a corner of $`V`$. Adding these points gives a rectangle that is larger by $`(1,0),(0,1),(1,1)`$ or $`(2,2)`$. It is $`R''`$ by the maximality of $`V`$. $`\square`$

So on $`\mathcal I_B(R'')`$ there is a chain $`B=R_1\subset R_2\subset\dots\subset R_n=R''`$ with such steps, all $`C_{2loc}(R_i,R_j)`$, $`i\lt j`$, occur, and all $`R_i`$ are filled. We define a starting rectangle $`S`$. If $`\phi(B)\lt s_0`$, let $`S`$ be the first $`R_i`$ with $`\phi(R_i)\ge s_0`$, so $`\phi(S)\le s_0+3`$. If $`\phi(B)\ge s_0`$ let $`S=B`$.

**Lemma 9.4.** In both cases $`I(S)\le\exp(-\mathbf P(S)+2\Delta_\infty N+o(N))`$ uniformly, for $`b_0`$ large.

*Proof.* If $`\phi(S)\le s_0+3`$, Proposition 5.1 and Lemma 7.1(b) give $`\log I(S)\le-\phi(S)\log N+N\Phi(s)+o(N)=-\mathbf P(S)+N(\Phi-\Phi_{loc})(s)+o(N)`$, and $`\Phi-\Phi_{loc}=2\Delta(m)\le2\Delta_\infty`$. Let $`S=B`$ be a base with sides $`\mathsf a\le\mathsf b`$, $`\mathsf a+\mathsf b\ge s_0`$. Then $`\mathsf b\ge b_0^2N/2`$ and $`\mathsf a\le b_0N^2/\mathsf b\le2N/b_0`$, so
$`\mathsf b/\mathsf a\ge b_0^3/4`$. We show $`I(B)\le e^{-\mathbf P(B)}`$.

*(1) $`q\mathsf b\le1`$.* From $`-\log z\le f(z)\le-\log z+z`$ we get $`F(m)\le m\log\frac1{qm}+m+\frac{qm^2}2`$ and $`F(z)\ge z\log\frac1{qz}+z`$. With $`2m=\mathsf a+\mathsf b`$, $`m\ge\mathsf b/2`$, this gives $`\mathbf P(B)\le4F(m)-F(\mathsf a)-F(\mathsf b)\le(\mathsf a+\mathsf b)\log\frac1{q\mathsf b}+C\mathsf b`$ with an absolute constant $`C`$.
If $`\mathsf a\ge C_2\mathsf b^{2/3}`$, (I5) gives, in the form valid for $`C_2\mathsf b\ge p^{1/2}\mathsf a^2`$ (true since $`\mathsf a\le2N/b_0`$ gives $`p^{1/2}\mathsf a^2\le2\mathsf a/b_0\le\mathsf b`$),

```math
-\log I(B)\ge(\mathsf a+\mathsf b)f(q\mathsf a)-\mathsf a\log\frac{C_2^2\mathsf b^2N^2}{\mathsf a^4}-O(\mathsf a)\ge(\mathsf a+\mathsf b)\log\frac1{q\mathsf a}-2\mathsf a\log\frac{\mathsf b}{\mathsf a}-2\mathsf a\log\frac N{\mathsf a}-C\mathsf a .
```

As $`\mathsf a\log(N/\mathsf a)\le N\le\mathsf b`$, we get $`-\log I(B)-\mathbf P(B)\ge(\mathsf b-\mathsf a)\log\frac{\mathsf b}{\mathsf a}-C\mathsf b\ge0`$ for $`b_0`$ large. If $`\mathsf a\lt C_2\mathsf b^{2/3}`$, use that all rows (say) of length $`\mathsf a`$ are hit: $`-\log I(B)\ge\mathsf b\log\frac1{p\mathsf a}`$. Then $`-\log I(B)-\mathbf P(B)\ge\mathsf b\log\frac{\mathsf b}{\mathsf a}-\mathsf a\log\frac1{q\mathsf b}-C\mathsf b\ge0`$ for
small $`p`$, since $`\mathsf b\ge N`$ implies $`\log\frac{\mathsf b}{\mathsf a}\to\infty`$ and $`\mathsf a\log\frac1{q\mathsf b}\le C_2\mathsf b^{2/3}\log N\cdot2=o(\mathsf b)`$.
*(2) $`q\mathsf b\gt 1`$.* Then $`\mathsf a\le2b_0`$ for small $`p`$, and $`-\log I(B)\ge\mathsf b\log\frac1{p\mathsf a}\ge\frac1q\log\frac1{2b_0p}\ge\frac{4\lambda_1}q\ge\mathbf P(B)`$ for small $`p`$. $`\square`$

**Selecting a sequence.** Call a rectangle $`V`$ *strange* if lng$`(V)\ge\frac{C_2}2`$sh$`(V)`$, lng$`(V)\ge\frac1{2C_1q}`$ and sh$`(V)\le\frac{C_1}q`$. A filled $`V`$ has all its lines of length sh$`(V)`$ hit, so $`I(V)\le\exp(-\text{lng}(V)f(q\,\text{sh}(V)))`$, and this is at most $`e^{-C_1/q}`$ for strange $`V`$ if $`C_2\ge2C_1e^{2C_1^2+C_1}`$, which we assume. Indeed let $`s=q\,\text{sh}(V)\le C_1`$. If $`s\ge e^{-2C_1^2}`$, use lng$`(V)\ge\frac{C_2s}{2q}`$ and $`f(s)\ge f(C_1)\ge e^{-C_1}`$, so lng$`(V)f(s)\ge\frac{C_2}{2q}e^{-2C_1^2-C_1}\ge\frac{C_1}q`$.
If $`s\lt e^{-2C_1^2}`$, use lng$`(V)\ge\frac1{2C_1q}`$ and $`f(s)\ge\log\frac1s\gt 2C_1^2`$, so again lng$`(V)f(s)\ge\frac{C_1}q`$. So the event that some strange rectangle inside $`R''`$ is filled has probability at most
$`(3\Lambda)^4e^{-C_1/q}`$, which is negligible in Proposition 9.1 as $`C_1\gt 2\lambda_1+1`$. From now on no filled rectangle is strange.

Call $`V`$ *terminal* if $`\phi(V)\ge\Lambda/2`$, or if lng$`(V)\ge C_2`$sh$`(V)`$ and sh$`(V)\gt C_1/q`$. Starting from $`V_0=S`$ we select $`V_0\subset V_1\subset\cdots`$ from the chain $`(R_i)`$ until a terminal rectangle is reached. This happens because $`R''`$ is terminal. Let $`V_i`$ be non-terminal.
- *Elementary step*, if lng$`(V_i)\ge C_2`$sh$`(V_i)`$: $`V_{i+1}`$ is the next element of the chain. As $`V_i`$ is neither terminal nor strange, lng$`(V_i)\lt \frac1{2C_1q}`$.
- *Coarse step*, if lng$`(V_i)\lt C_2`$sh$`(V_i)`$: $`V_{i+1}`$ is the next element of the chain with $`\phi(V_{i+1})\ge\phi(V_i)+\lceil\phi(V_i)^{2/3}\rceil`$, or $`R''`$ if there is none. In the second case we would have $`\phi(R'')\lt \Lambda/2+\Lambda^{2/3}`$, and we may avoid it by calling $`V`$ terminal already if $`\phi(V)\ge\Lambda/4`$. We do this from now on.

The crossings $`V_i\to V_{i+1}`$ use disjoint sets of sites. So the probability that $`S`$ is filled and a given sequence $`S=V_0,\dots,V_n`$ is selected is at most $`I(S)\prod_iP(C_{2loc}(V_i,V_{i+1}))`$.

**Lemma 9.5 (elementary steps).** If $`C_2`$ is larger than an absolute constant and $`b_0`$ is large, then for every $`V`$ from which an elementary step is made, $`\sum_{V'}P(C_{2loc}(V,V'))e^{\mathbf P(V')-\mathbf P(V)}\le1`$, where $`V'`$ runs over all possible next rectangles.

*Proof.* Let $`V`$ have sides $`x\le y`$, $`y\ge C_2x`$, $`qy\le\frac1{2C_1}`$, $`y\ge s_0/2`$, and let $`V'`$ have $`i`$ more lines in the direction that increases $`x`$ and $`j`$ more in the other direction, $`i,j\le2`$. Since $`m\ge y/2`$ and $`1-e^{-z}\ge\frac23z`$ for $`z\le\frac12`$, $`e^{-f(qm)}\ge qy/3`$. Also $`e^{f(qx')}\ge\frac1{qx'}\ge\frac1{3qx}`$ for $`x\le x'\le x+2`$, and the same for $`y`$. By
$`\partial_x\mathbf P\le2f(qm)-f(qx)`$ and $`\partial_y\mathbf P\le2f(qm)-f(qy)`$,

```math
e^{-(\mathbf P(V')-\mathbf P(V))}\ge\Big(\frac{(qy)^2}{27qx}\Big)^i\Big(\frac{(qy)^2}{27qy}\Big)^j=\Big(\frac{qy^2}{27x}\Big)^i\Big(\frac{qy}{27}\Big)^j .
```

All new lines must be hit. A new line that increases $`x`$ has length $`y`$ and is hit within $`V`$'s range with probability at most $`qy`$, and the other kind with probability at most $`qx`$. A corner cell of $`V'\setminus V`$ hits one line of each kind and has probability $`p\le q`$. So $`P(C_{2loc}(V,V'))`$ is at most $`qy`$, $`qx`$, $`q^2xy+q`$, $`C(q^2xy+q)^2`$ for $`(i,j)=(1,0),(0,1),(1,1),(2,2)`$. (In the last case a corner
cell used for one line only is not more likely than a strip up to a constant, as $`x,y\ge1`$.) The products with $`e^{\mathbf P(V')-\mathbf P(V)}`$ are at most $`\frac{27x}y`$, $`\frac{27x}y`$, $`729\big(\frac{x^2}{y^2}+\frac x{qy^3}\big)`$ and $`C`$ times the square of the third. Now $`\frac xy\le\frac1{C_2}`$ and $`\frac x{qy^3}\le\frac1{C_2qy^2}\le\frac{8}{C_2b_0^4}`$. There are at most 17 rectangles $`V'`$, counting positions. $`\square`$

**Lemma 9.6 (coarse steps).** If a coarse step is made from $`V`$, then $`\sum_{V'}P(C_{2loc}(V,V'))e^{\mathbf P(V')-\mathbf P(V)}\le e^{\text{err}(V)}`$ with

```math
\text{err}(V)=C\big(\log(1/q)+N^2\phi(V)^{-4/3}+q\log(1/q)\phi(V)^{2/3}\big),\qquad\sum_i\text{err}(V_i)\le\frac{CN}{b_0^2}+o(N)
```

for every selected sequence, the sum being over coarse steps.

*Proof.* Let $`V'`$ be a possible next rectangle. As $`\phi(V)\ge s_0`$ is large, lng$`(V)\lt C_2`$sh$`(V)`$ implies lng$`(V')\le2C_2`$sh$`(V')`$, sh$`(V')\ge\phi(V)/(1+2C_2)\ge C_2/\sqrt q`$ for $`b_0`$ large, and lng$`(V')\le\Lambda`$. Also $`\phi(V')-\phi(V)-\lceil\phi(V)^{2/3}\rceil\in\{0,1,2,3\}`$. So (I3) applies: with $`\mathsf a=`$ sh$`(V')`$ and $`\gamma`$ the path $`\gamma_{V,V'}`$ of [HMT], (25), from the
sides of $`V`$ to those of $`V'`$,

```math
-\log P(C_{2loc}(V,V'))\ge\int_\gamma(f(qx)dy+f(qy)dx)-\sqrt q\,h(q\mathsf a)(\phi(V')-\phi(V))-C_2^6\Big(\log\frac1q+\frac1{q\mathsf a^{4/3}}\Big).
```

On $`\gamma`$ we have $`x\wedge y\le\mathsf a`$, so $`h(q\mathsf a)\le h(q(x\wedge y))`$. By (7.1) and (7.2) the right side is at least $`\mathbf P(V')-\mathbf P(V)-\int_\gamma Cq\big((q(x\wedge y))^{-2}+\log\frac1q\big)(dx+dy)-C_2^6(\dots)`$. On $`\gamma`$, $`x\wedge y\ge`$ sh$`(V)\ge\phi(V)/(1+C_2)`$, and $`\gamma`$ has length at most $`2\phi(V)^{2/3}`$ in $`dx+dy`$. There are at most $`(3\Lambda)^4`$ rectangles $`V'`$. This
gives the first claim. For the sum note that at most $`2^{i/3}+1`$ coarse steps start with $`\phi(V)\in[2^i,2^{i+1})`$. So $`\sum N^2\phi^{-4/3}\le CN^2/s_0=CN/b_0^2`$. The number of coarse steps is $`O(\Lambda^{1/3})=o(N/\log(1/q))`$, and $`\sum q\log(1/q)\phi^{2/3}\le Cq\log(1/q)\Lambda=O(\log^2(1/q))`$. $`\square`$

**Lemma 9.7 (terminal rectangles).** If $`V`$ is terminal then $`\mathbf P(V)\ge\frac{2\lambda_1}q-2G(\infty)-o(1)`$.

*Proof.* Let $`\bar\tau(z)=\int_z^\infty f(qt)dt`$, a convex function, so $`F(z)=\frac{\lambda_1}q-\bar\tau(z)`$ and $`\mathbf P(V)=\frac{2\lambda_1}q-4\bar\tau(m)+\bar\tau(x)+\bar\tau(y)-2G(m)`$. If $`\phi(V)\ge\Lambda/4`$, convexity gives $`-4\bar\tau(m)+\bar\tau(x)+\bar\tau(y)\ge-2\bar\tau(m)`$, and $`m\ge\Lambda/8`$, so $`\bar\tau(m)\le\frac2qe^{-qm}\leq \frac{2}{q}p^{C_1/8}\to0`$ for $`C_1\gt 8`$. If $`x=`$ sh$`(V)\gt C_1/q`$ and
$`y\ge C_2x`$, then $`m\ge C_2x/2`$ and $`4\bar\tau(m)\le\frac8qe^{-qC_2x/2}\le\frac1qe^{-qx}\le\bar\tau(x)`$, since $`f(z)\ge e^{-z}`$. $`\square`$

*Proof of Proposition 9.1.* Write $`\prod_iP(C_{2loc}(V_i,V_{i+1}))=e^{\mathbf P(S)-\mathbf P(V_n)}\prod_i\big[P(C_{2loc}(V_i,V_{i+1}))e^{\mathbf P(V_{i+1})-\mathbf P(V_i)}\big]`$. Let $`\text{Err}(V)`$ be the supremum of $`\sum\text{err}`$ over all sequences that can be selected from $`V`$ on. By backward induction and Lemmas 9.5 and 9.6 the sum of the products of the brackets over all sequences from $`V`$ to a terminal rectangle is at most $`e^{\text{Err}(V)}`$ times the number of terminal rectangles, which is at most $`(3\Lambda)^4`$. (An elementary step costs a factor 1, a coarse step a factor $`e^{\text{err}(V)}`$, and $`\text{err}(V)+\text{Err}(V')\le\text{Err}(V)`$.) With Lemma 9.7,

```math
P(\mathcal I_B(R''))\le(3\Lambda)^4e^{-C_1/q}+\sum_SI(S)e^{\mathbf P(S)}\exp\Big(-\frac{2\lambda_1}q+2G(\infty)+\frac{CN}{b_0^2}+o(N)\Big).
```

There are at most $`(3\Lambda)^4`$ rectangles $`S`$. Lemmas 9.4 and 9.2 give $`\log I(R)\le-\frac{2\lambda_1}q+2G(\infty)+2\Delta_\infty N+Cb_0^{-1/4}N+o(N)`$. Let $`p\to0`$, then $`b_0\to\infty`$. $`\square`$

## 10. From filling probabilities to the infection time

**Proof of Theorem 1.** Put $`\mathsf T=\frac{\lambda_1}q-G(\infty)-\Delta_\infty N`$. By Lemma 7.1(a), Lemma 7.2 and $`\frac1q=\frac1p+O(1)`$, $`\mathsf T=\frac{\lambda_1}p-\frac{\lambda_2\log(1/p)}{\sqrt p}-\frac{c+o(1)}{\sqrt p}`$. We show $`\log\tau=\mathsf T+o(N)`$ with high probability.

*Lower bound on $`\tau`$.* Let $`B_t=[-t,t]^2`$. Whether $`0`$ is infected at time $`t`$ depends only on $`A\cap B_t`$. If $`\tau\le t`$, the origin lies in a rectangle $`R\subset B_t`$ filled by $`A`$. Suppose first $`\phi(R)\ge\Lambda/2`$. By the Aizenman-Lebowitz lemma ([HMT], Lemma 2.5) there is a filled $`R'\subset B_t`$ with $`\phi(R')\in[\Lambda/2,\Lambda]`$. By Proposition 9.1 this has probability at most
$`(2t+1)^2\Lambda^2e^{-2\mathsf T+o(N)}`$, which tends to 0 if $`\log t=\mathsf T-\epsilon N`$. Now suppose $`\phi(R)\lt \Lambda/2`$. If $`\phi(R)\ge\frac1{10p}`$ (and $`R\ni0`$), there is a filled $`R'`$ within distance $`\Lambda`$ of 0 with $`\phi(R')\in[\frac1{20p},\frac1{10p}]`$. Its longer side is at least $`\frac1{40p}`$ and its shorter side at most $`\frac1{20p}`$, so $`I(R')\le20^{-1/(40p)}`$, and the number of such $`R'`$ is
$`O(\Lambda^4)`$. If $`\phi(R)\lt \frac1{10p}`$, sum over the sides $`\mathsf a\le\mathsf b`$ (and their exchange) and the at most $`\mathsf a\mathsf b`$ positions: the probability is at most $`\sum_{\mathsf b\le1/(10p)}2\mathsf b^3(p\mathsf b)^{\mathsf b}\le2p+\sum_{2\leq \mathsf b\le1/(10p)}2\mathsf b^5p^2\,10^{-(\mathsf b-2)}=O(p)`$. So $`P(\tau\le t)\to0`$.

*Upper bound on $`\tau`$.* Let $`Q`$ be a square of side $`\Lambda'`$ as in Proposition 8.1 and $`W=\lceil p^{-3}\rceil`$. Let $`M_*=\lceil p^{-1}/I(Q)\rceil`$, and place $`M_*`$ disjoint squares $`V_i`$ of side $`W`$ in $`B_n`$ with $`n\le2W(\sqrt{M_*}+1)`$. Let $`Q_i`$ be the translate of $`Q`$ at the lower left corner of $`V_i`$. Given that $`Q_i`$ is filled, $`V_i`$ is filled if for each
$`j\in[\Lambda',W)`$ the column and the row that extend a square of side $`j`$ at this corner contain points of $`A`$. This has probability at least $`1-2\sum_{j\ge\Lambda'}(e^{-qj}+e^{-q(j+1)})\ge\frac12`$ for small $`p`$, as $`e^{-q\Lambda'}\le p^{C_1/2}`$, independently of $`Q_i`$. So the probability that no $`V_i`$ is filled is at most $`(1-I(Q)/2)^{M_*}\le e^{-1/(2p)}`$. A filled $`V_i`$ is infected by time $`W^2`$, because the
process restricted to $`V_i`$ infects a site in each step until $`V_i`$ is full. Next, with probability tending to 1 every horizontal and vertical segment of $`W`$ sites in $`B_{2n}`$ contains a point of $`A`$, since $`(1-p)^W\le e^{-p^{-2}}`$ and $`\log n=O(1/p)`$. Then a full square of side $`W`$ infects the neighbouring segment of length $`W`$ on each side within $`W`$ steps. So the full square
$`V_i`$ grows to a rectangle of height $`W`$ that contains a column through the origin, and then a square of side $`W`$ inside this rectangle, whose columns include the one of the origin, grows vertically to the origin. This takes at most $`W^2+(8n+4W)W`$ steps. Hence with high probability $`\log\tau\le\log n+O(\log(1/p))=-\frac12\log I(Q)+O(\log(1/p))\le\mathsf T+o(N)`$ by Proposition 8.1.

With Lemma 7.2 for $`c\gt \lambda_3`$ this proves Theorem 1. $`\square`$

## 11. The local model: proof of Theorem 2 (secondary result)

Theorem 2 is not part of the question and nothing above depends on it. The proof is shorter than the main proof. It gives the points where the local model differs and refers back for the rest.

In the local model a filled rectangle grows by single sites at distance at most $`\sqrt2`$. $`I_{loc}`$, $`C_{loc}`$ and $`\tau_{loc}`$ are as in [HMT]. The argument is the previous one without merging, and with one-point corner blocks.

**(a) Words.** Let $`P^{loc}_{k,l}`$ be defined as $`P_{k,l}`$ but with one-point corner blocks only. Lemma 2.1 holds with $`J(\alpha\beta)`$ replaced by $`\alpha\beta`$ (no upper limit on $`\alpha\beta`$ is needed). Lemma 2.2 holds as an upper bound: $`N^{k+l}\sum_RC_{loc}(S,R)\le P^{loc}_{k,l}(x,y)+O(1/N)`$. Parts (a) and (d) of the proof are unchanged. For (b) let $`H`$ be exact and generic and let
$`C_{loc}(S,R)`$ hold with $`\omega=H`$. By Lemma 2.5 of [HMT] (as in Lemma 9.3) there is a chain $`S=V_0\subset\dots\subset V_n=R`$ with steps $`(1,0),(0,1),(1,1)`$ and $`C_{loc}(V_{i-1},V_i)`$. All new lines of $`V_i`$ (relative to $`S`$) are hit inside $`V_i`$, hence have their only point of $`H`$ in $`V_i`$. For a step $`(0,1)`$ the point in the new row lies in $`V_i`$, and its column cannot be a new column of $`V_{i-1}`$, whose
only point is in $`V_{i-1}`$. So it is a strip point. For a step $`(1,1)`$ the point in the new row is a strip point, or it lies in the new column. In the first case the point in the new column is also a strip point, and the step consists of two commuting strip letters. In the second case it is a one-point corner block. So $`H`$ is given by a word, and the trace and the labels determine $`H`$.

**(b) Scale $`N`$.** With $`u_{loc}(x)=x+a`$, which solves $`(u-x)^2=(2+\sqrt2)u^2\cdot u^{-2}`$, Lemma 3.2(1),(3) hold for $`\Phi_{loc}`$ with the same proof, and $`\Phi_{loc}`$ is continuous with $`\Phi_{loc}(0,0)=0`$. Claim: $`N^{\phi(R)}I_{loc}(R)\le\exp(N\Phi_{loc}(r)+\eta_0N)`$ for $`\phi(R)\le MN`$ and $`N\ge N_0(M,\eta_0)`$. Given $`\delta`$, take $`\varepsilon`$ from Corollary 4.3(b), for $`2\varepsilon`$ in place of $`\varepsilon`$. As $`I_{loc}\le I`$,
Corollary 4.3 gives $`N^{\phi(R)}I_{loc}(R)\le e^{CN\delta}`$ if lng$`(R)\le\delta N`$, and at most $`6^{2\varepsilon N}e^{-(\text{lng}(R)-2\varepsilon N)}`$ if lng$`(R)\gt \delta N`$ and sh$`(R)\le2\varepsilon N`$. By Lemma 3.2(1) and $`\frac12a\geq e^{-1/10}`$, $`\nabla\Phi_{loc}\ge-\frac1{10}`$ in each coordinate, so $`\Phi_{loc}(r)\ge-\frac15\text{lng}(R)/N`$. So in both cases the claim holds with an error $`o_\delta(1)N`$. For the other $`R`$ use the chain of
Lemma 2.5 of [HMT], with steps of at most 2 in $`\phi`$. Let $`V_0`$ be its first element with sh$`(V_0)\gt \varepsilon N`$. Its shorter side is at most $`2\varepsilon N`$. From $`V_0`$ to $`R`$ group the chain into steps with $`K\le\Delta\le K+1`$, and a last step with $`\Delta\leq K+1`$. The computation of case (i) in Section 5, with $`\Phi_{loc}`$ and $`P^{loc}`$, shows that each full step satisfies $`\sum_{V}N^\Delta C_{loc}(V,V')e^{-N(\Phi_{loc}(v')-\Phi_{loc}(v))}\le e^{\eta\Delta}`$ for $`K`$ large, where the sum is over the possible
$`V`$ for given $`V'`$. The last step costs a constant. Multiplying the steps, and summing over the at most $`(MN+1)^4`$ choices of $`V_0`$, proves the claim.

**(c) From side $`MN`$ to $`\Lambda`$.** Let $`\phi(R)\in[\Lambda/2,\Lambda]`$. If $`I_{loc}(R)`$ holds, let $`S`$ be the first element of the chain with $`\phi(S)\ge s_0`$. By (b) and Lemma 7.1(b), $`I_{loc}(S)\le e^{-\mathbf P(S)+o(N)}`$. Since $`C_{loc}\subset C_{2loc}`$ and $`I_{loc}\subset I`$, the selection of a sequence and Lemmas 9.5 to 9.7 apply without change and give
$`\log I_{loc}(R)\le-\frac{2\lambda_1}q+2G(\infty)+\frac{CN}{b_0^2}+o(N)`$. No analogue of Lemma 9.2 is needed. Conversely (111) of [HMT], or the proof of Proposition 8.1 started from side $`q^{-4/9}`$, gives $`\log I_{loc}(R(\Lambda',\Lambda'))\ge-\frac{2\lambda_1}q+2G(\infty)-o(N)`$.

**(d) Infection time.** The proof in Section 10 carries over. If $`\tau_{loc}\le t`$, then $`0\in X^x_t`$ for some $`x\in A`$, this depends only on $`A\cap B_{2t}`$, and the local closure of $`x`$ in $`B_{2t}`$ is a locally filled rectangle that contains 0. The chain of Lemma 2.5 of [HMT] contains a rectangle with $`\phi\in[\Lambda/2,\Lambda]`$ if $`\phi`$ of this rectangle is at least $`\Lambda/2`$, and small rectangles are treated by $`I_{loc}\le I`$. For the upper bound, a locally filled $`Q_i`$ with
the stated points in the rows and columns grows locally to $`V_i`$ and then to the origin in the same way, where each step of the restricted process adds an infection or a germ, so that a box $`V`$ is full of germs after at most $`2|V|`$ steps. By Lemma 7.1(a), $`\frac{\lambda_1}q-G(\infty)=\frac{\lambda_1}p-\frac{\lambda_2\log(1/p)}{\sqrt p}-\frac{\lambda_3+o(1)}{\sqrt p}`$. $`\square`$

## 12. Relation to earlier work

[HMT] proves $`\lambda_3-p^{1/20}\le D_p\le C`$ with high probability for $`D_p=\sqrt p[\lambda_1/p-\lambda_2\log(1/p)/\sqrt p-\log\tau]`$ (their Theorem 1.1), states Theorem 1 without a value for the constant as Conjecture 8.2 and Theorem 2 as Conjecture 8.1, and explains in Remark 8.3, by comparing separable permutations (growth $`3+\sqrt8`$) and X-class permutations (growth $`2+\sqrt2`$), why
$`\lambda_3'\neq\lambda_3`$ is expected. New here are the exact description of crossings at scale $`N`$ by a trace monoid (Lemma 2.2), the potential $`\Phi`$ and its large-scale version $`\mathbf P`$ (Lemmas 3.2 and 7.3), the counting bound for non-minimal structures (Lemma 4.1), the scaling limit at scale $`N`$ (Sections 5 and 6), the matching with the locality estimates of [HMT] (Section 9), and the value of the constant (Lemma 7.2).

[HMT] I. Hartarsky, C. Maura, A. Teixeira, *Locality for modified two-neighbour bootstrap percolation*, arXiv:2612.27602.

The Schröder numbers and the link between perfect sets and separable permutations are classical (Shapiro and Stephens 1991, as restated in arXiv:2411.00753, introduction). Hartarsky and Teixeira, arXiv:2410.01619, report the numerical
third term $`6.54/\sqrt p`$ for $`\log`$ of the density of the local modified model. This agrees with $`2\lambda_3=6.5496...`$ in Theorem 2.
