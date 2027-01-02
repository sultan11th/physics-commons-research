# Momentum moments are not bounded by the degree budget

## 0. Setting and results

$`H=\frac12\sum_{j=1}^d p_j^2+V(q)`$, with $`V`$ a real polynomial of degree $`D`$. $`W_{\le n}`$ is the space of Weyl algebra elements of total degree at most $`n`$.
A functional $`L`$ on $`W_{\le 2K}`$ is *feasible* at level $`K`$ and energy $`E`$ if it is linear and Hermitian, $`L(1)=1`$, $`L(A^\dagger A)\ge0`$ for $`\deg A\le K`$,
$`L([H,O])=0`$ for $`\deg O\le 2K-D+2`$, and $`L(OH)=E\,L(O)`$ for $`\deg O\le 2K-D`$. This is exactly the relaxation of the question.
The question asks whether, for each $`k\ge2`$, all feasible $`L`$ at all levels with $`2k-2\le 2K-D`$ obey $`L(p_j^{2k})\le C(H,E,k)\lt \infty`$.

Let

```math
R(X)=X_1^6+X_2^6+X_3^6-\sum_{i\ne j}X_i^4X_j^2+3X_1^2X_2^2X_3^2,\qquad P(X)=X_1X_2(X_1^2-X_2^2).
```

$`R`$ is Robinson's form. Let $`T_k`$ be the Chebyshev polynomial, $`c_k(s,z)=z^kT_k(s/z)`$ (a form of degree $`k`$), and

```math
\varphi_k(x)=\big(3c_k(x_1,x_3),\ x_3^k-\tfrac32c_k(x_1,x_3),\ 3c_k(x_2,x_3)\big).
```

Put $`F_0=R\circ\varphi_k`$ (degree $`6k`$), $`V_e=P\circ\varphi_k`$ (degree $`4k`$), and for $`\varepsilon\gt 0`$

```math
F_\varepsilon=F_0+\varepsilon|q|^{6k},\qquad V_{k,\varepsilon}=F_\varepsilon+V_e .
```

Call $`\varepsilon\gt 0`$ *admissible for $`k`$* if this holds: whenever $`v=(v_1,v_2,v_3)`$ is a triple of forms in $`\mathbb R[x]`$ of one degree $`n\le2k-1`$ and $`\nabla F_\varepsilon\cdot v`$ is zero or a sum of squares of real forms in $`x`$, then $`v=0`$.
Lemma 8 shows that all sufficiently small $`\varepsilon`$ are admissible for $`k`$, and that $`10^{-3},10^{-5},10^{-8},10^{-11}`$ are admissible for $`k=1,2,3,4`$.

**Theorem 1.** Let $`k\ge1`$, $`d=3`$, and let $`\varepsilon\gt 0`$ be admissible for $`k`$. Then $`H=\frac12p^2+V_{k,\varepsilon}`$ has these properties.
1. $`V_{k,\varepsilon}`$ has degree $`D=6k`$ and is bounded below. $`H`$ is self-adjoint with discrete spectrum.
2. Let $`K=4k-1`$. This is the first level with $`2k-2\le 2K-D`$. For every real $`E`$ feasible functionals exist at level $`K`$, and
   $`\sup_L L(p_j^{2n})=\infty`$ for every $`j\in\{1,2,3\}`$ and every $`1\le n\le K`$. The case $`n=k`$ shows that no finite $`C(H,E,k)`$ exists.
3. For the same $`H`$, no finite $`C(H,E,k')`$ exists for any $`1\le k'\le k`$ and any real $`E`$.

**Corollary 2.** For every $`k\ge1`$ and every $`d\ge3`$ there is such an $`H`$ on $`L^2(\mathbb R^d)`$, for every real $`E`$.

So the answer to the question is: No, for every $`k\ge2`$ there is an $`H`$ for which no finite $`C(H,E,k)`$ exists. The case $`k=1`$ is not part of the question. A counterexample for it ($`d=5`$, $`K=2`$, $`E=0`$, confining quartic) was given in the public review of the question (issue #17952, 1 January 2027), and the question was then restricted to $`k\ge2`$. Theorems 3 and 4 below are further $`k=1`$ examples in lower dimension, found independently. They are side results. For $`k\le4`$ the potential is explicit. For $`k\ge5`$ Lemma 8 gives admissible $`\varepsilon`$ by compactness, without a numerical value.
In Theorem 1 the functionals come from a separation argument. For $`k=1`$ there are also two examples with explicit functionals.

**Theorem 3.** Let $`d=4`$, $`q=(w,x,y,z)`$ and

```math
V=w^4+x^2y^2+y^2z^2+z^2x^2-4wxyz+\tfrac1{20}(x^4+y^4+z^4)-\tfrac12(w^2+x^2+y^2+z^2).
```

$`H=\frac12p^2+V`$ is in the class. At $`K=2`$, for every real $`E`$ and every real $`T\ge20+2|E|`$ there is an explicit feasible $`L_T`$ with $`L_T(p_j^2)=(E+T)/3`$ for $`j=1,\dots,4`$.

**Theorem 4.** Let $`d=3`$ and $`V=R(q)+\frac1{100}|q|^6+P(q)`$. $`H=\frac12p^2+V`$ is in the class. At $`K=3`$, for every real $`E`$ and every real $`T\ge10+2|E|`$ there is an explicit feasible $`L_T`$ with $`L_T(p_j^2)=T`$ for $`j=1,2,3`$. The positivity part of the proof is an exact computer check of two rational matrices.

**Where these levels sit.** Theorems 3 and 4 are at $`2K=D`$. There the energy constraint is only $`L(H)=E`$. Keren (arXiv 2608.07047, Sec. VII) says about this case: "When $`\deg V=2K`$ the budget vanishes, (E) retains only $`\langle H\rangle=E`$, and no bound of this form can survive".
The example given there, due to Ye Zhou, is $`H=\frac12p^2+q^{2r}`$ at $`K=r`$, with $`\langle p^{2k}\rangle`$ unbounded for $`k\ge2`$. Those $`k`$ violate $`2k-2\le2K-D=0`$, so they are outside the question. For $`k=1`$ the bound holds in that example, because $`q^{2r}`$ is a square and $`L(H)=E`$ gives $`L(p^2)\le2E`$.
The case $`k=1`$ at $`2K=D`$ is inside the stated range of Conjecture 1 (which has $`k\le K-\frac12\deg V+1`$), but outside the question, which starts at $`k=2`$. Theorems 3 and 4 show that the bound fails there.
Theorem 1 for $`k\ge2`$ is not in this corner. It has $`2K-D=2k-2\ge2`$, so the constraints $`L(OH)=E\,L(O)`$ are active for all $`O`$ of degree up to $`2k-2`$, and $`L(p_j^2)`$ is unbounded all the same.

**Conventions.** Operators are written through Weyl symbols $`a(x,y)`$, with $`x`$ for $`q`$ and $`y`$ for $`p`$. Hermitian elements have real symbols. The product is
$`a\star b=\sum_n\frac1{n!}(\frac i2)^n(\partial_x^a\cdot\partial_y^b-\partial_y^a\cdot\partial_x^b)^n\,a\,b`$, where the superscripts show on which factor a derivative acts. The $`n`$-th term has degree at most $`\deg a+\deg b-2n`$.
The *leading symbol* of $`A\ne0`$ is the top-degree homogeneous part of its symbol. It is multiplicative, and $`A^\dagger`$ has the complex conjugate symbol.
So $`A^\dagger A`$ has leading symbol $`|a|^2=(\mathrm{Re}\,a)^2+(\mathrm{Im}\,a)^2`$ with $`a`$ the leading symbol of $`A`$.
For even $`M`$, $`\Sigma_M`$ is the cone of finite sums of squares of real forms of degree $`M/2`$ in $`(x,y)`$. For odd $`M`$ put $`\Sigma_M=\{0\}`$.

## 1. The spectral hypotheses

**Lemma 1.** If $`V`$ is a real polynomial with $`V(q)\to\infty`$ as $`|q|\to\infty`$, then $`H`$ is bounded below, essentially self-adjoint on $`C_c^\infty`$, and has compact resolvent, hence discrete spectrum.

*Proof.* Put $`W=V-\inf V+1\ge1`$ and $`A=-\frac12\Delta+W`$ on $`C_c^\infty(\mathbb R^d)`$. $`A`$ is symmetric and $`A\ge1`$. So $`A`$ is essentially self-adjoint if $`\ker A^*=\{0\}`$.
Let $`u\in L^2`$ with $`A^*u=0`$, that is $`-\frac12\Delta u+Wu=0`$ in the sense of distributions. Since $`W`$ is smooth, $`u`$ is smooth by elliptic regularity. $`W`$ is real, so we may take $`u`$ real. Let $`\eta\in C_c^\infty`$ with $`0\le\eta\le1`$ and $`\eta=1`$ near 0, and $`\eta_R(q)=\eta(q/R)`$.
Since $`\nabla u\cdot\nabla(\eta_R^2u)=|\nabla(\eta_Ru)|^2-|\nabla\eta_R|^2u^2`$, multiplying the equation by $`\eta_R^2u`$ and integrating gives

```math
\tfrac12\int|\nabla(\eta_Ru)|^2+\int W\eta_R^2u^2=\tfrac12\int|\nabla\eta_R|^2u^2\le\tfrac1{2R^2}\|\nabla\eta\|_\infty^2\|u\|^2 .
```

The left side is at least $`\int\eta_R^2u^2`$. Let $`R\to\infty`$. Then $`u=0`$.
Let $`\bar A\ge1`$ be the closure and $`\|\bar A\psi\|\le1`$. Then $`\|\psi\|\le1`$, and $`\frac12\|\nabla\psi\|^2+\int W|\psi|^2\le1`$, first for $`\psi\in C_c^\infty`$ in the form $`\frac12\|\nabla\psi\|^2+\int W|\psi|^2=\langle\psi,A\psi\rangle`$ and then by approximation in the graph norm and Fatou's lemma.
So these $`\psi`$ are bounded in $`H^1`$, and $`\int_{|q|\gt R}|\psi|^2\le1/\inf_{|q|\gt R}W\to0`$ uniformly. By Rellich's theorem on balls the set of these $`\psi`$ is precompact in $`L^2`$. So $`\bar A^{-1}`$ is compact. $`H`$ differs from $`A`$ by a constant. $`\square`$

For $`V_{k,\varepsilon}`$: $`F_0\ge0`$ by Lemma 5, so $`V_{k,\varepsilon}\ge\varepsilon|q|^{6k}-C|q|^{4k}\to\infty`$. This is part 1 of Theorem 1. The degree is exactly $`6k`$ because $`F_\varepsilon\ge\varepsilon|q|^{6k}`$ is not zero.

## 2. Duality

Fix $`K`$ and $`H`$ with $`D\le 2K`$. Let $`X`$ be the finite-dimensional real space of Hermitian elements of $`W_{\le2K}`$. Let $`\Sigma\subset X`$ be the cone of finite sums $`\sum_iA_i^\dagger A_i`$ with $`\deg A_i\le K`$. Let

```math
U=\Big\{\,i[H,O_2]+\tfrac12(HO_1+O_1H)-E\,O_1\ :\ O_1,O_2\ \text{Hermitian},\ \deg O_1\le2K-D,\ \deg O_2\le2K-D+2\Big\}.
```

$`U`$ is a real subspace of $`X`$.

A Hermitian linear $`L`$ is the same thing as a real linear functional on $`X`$. It satisfies all linear constraints exactly when $`L=0`$ on $`U`$. Indeed it is enough to test Hermitian $`O`$, because the Hermitian and anti-Hermitian parts of $`O`$ have degree at most $`\deg O`$.
For Hermitian $`O`$ we have $`OH=\frac12(HO+OH)-\frac12[H,O]`$. So $`L(OH)=E\,L(O)`$ for $`\deg O\le2K-D`$ holds if and only if $`L(\frac12(HO+OH)-EO)=0`$ and $`L(i[H,O])=0`$, and the second condition is part of the commutator constraint.

**Lemma 2.** (a) No finite sum $`\sum_iA_i^\dagger A_i`$ with some $`A_i\ne0`$ is zero. $`\Sigma`$ is closed.
(b) If $`\Sigma\cap U=\{0\}`$, then $`\Sigma+U`$ is closed, and there is a feasible functional $`L_*`$.
(c) If $`\Sigma\cap U=\{0\}`$, $`B\in X`$, and $`L(B)\le C`$ for every feasible $`L`$, then $`C\cdot1-B\in\Sigma+U`$.

*Proof.* (a) Let $`m`$ be the largest degree of the $`A_i`$. The part of degree $`2m`$ of the symbol of the sum is $`\sum|a_i|^2`$ over the $`A_i`$ of degree $`m`$, which is not zero. By Carathéodory's theorem $`N=\dim X`$ summands are enough.
On the unit sphere of $`(W_{\le K})^N`$ the continuous function $`(A_i)\mapsto\|\sum A_i^\dagger A_i\|`$ is positive, hence at least some $`c\gt 0`$. So $`\sum\|A_i\|^2\le\|\sigma\|/c`$ for $`\sigma=\sum A_i^\dagger A_i`$.
If $`\sigma_n\to\sigma`$ with $`\sigma_n\in\Sigma`$, the corresponding $`N`$-tuples are bounded, a subsequence converges, and $`\sigma\in\Sigma`$.

(b) Let $`\sigma_n+u_n\to b`$. If $`\|\sigma_n\|`$ is bounded along a subsequence, then along a further subsequence $`\sigma_n\to\sigma\in\Sigma`$ and $`u_n\to b-\sigma\in U`$, so $`b\in\Sigma+U`$.
Otherwise $`\|\sigma_n\|\to\infty`$, and along a subsequence $`\sigma_n/\|\sigma_n\|\to\sigma`$ with $`\sigma\in\Sigma`$ and $`\|\sigma\|=1`$, while $`-u_n/\|\sigma_n\|\to\sigma`$. So $`0\ne\sigma\in\Sigma\cap U`$, a contradiction.
For the functional, let $`S`$ be the convex hull of the compact set $`\{A^\dagger A:\|A\|=1,\deg A\le K\}`$. It is compact and convex, it lies in $`\Sigma`$, and $`0\notin S`$ by (a). So $`S\cap U=\emptyset`$.
Strict separation of the compact convex set $`S`$ from the closed convex set $`U`$ gives a linear $`\ell`$ and a number $`c`$ with $`\ell\ge c`$ on $`S`$ and $`\ell\lt c`$ on $`U`$. As $`U`$ is a subspace, $`\ell=0`$ on $`U`$, so $`c\gt 0`$. Then $`\ell(A^\dagger A)\gt 0`$ for all $`A\ne0`$, in particular $`\ell(1)\gt 0`$. Put $`L_*=\ell/\ell(1)`$.

(c) Suppose $`C-B\notin\Sigma+U`$. This set is a closed convex cone, so there is a linear $`\ell`$ with $`\ell\ge0`$ on $`\Sigma+U`$ and $`\ell(C-B)\lt 0`$. Then $`\ell=0`$ on $`U`$ and $`\ell(1)\ge0`$.
If $`\ell(1)\gt 0`$, then $`\ell/\ell(1)`$ is feasible and has value larger than $`C`$ on $`B`$. If $`\ell(1)=0`$, then $`\ell(B)\gt 0`$, and $`L_*+t\ell`$ is feasible for all $`t\ge0`$ with $`(L_*+t\ell)(B)\to\infty`$. Both contradict the assumption. $`\square`$

**Time reversal.** Let $`\tau`$ be the antilinear map that acts on symbols by $`a(x,y)\mapsto\overline{a(x,-y)}`$. It satisfies $`\tau(AB)=\tau(A)\tau(B)`$, commutes with $`\dagger`$, preserves degrees and fixes $`H`$. So $`\tau\Sigma=\Sigma`$.
Also $`\tau(i[H,O_2])=i[H,-\tau O_2]`$, so $`\tau U=U`$. Let $`U^+`$ be the set of elements of $`U`$ that have a representation with $`O_1`$ even in $`y`$ and $`O_2`$ odd in $`y`$. For $`u\in U`$ we have $`\frac12(u+\tau u)\in U^+`$.

## 3. The Euler relation in the Weyl calculus

Let $`d=3`$ (only $`d\ge2`$ is used in this section and the next one). Put $`t=x\cdot y`$. For a polynomial $`G(x,t)`$ let $`\partial_tG`$ be the derivative in the second argument.
For an integer $`n\ge0`$ define the real polynomials

```math
\alpha_n(s)=i\big[(1+\tfrac{is}2)^n-(1-\tfrac{is}2)^n\big]=-ns+O(s^3),\qquad \beta_n(s)=\tfrac12\big[(1+\tfrac{is}2)^n+(1-\tfrac{is}2)^n\big]=1+O(s^2),
```

and the real formal power series $`\mu(s)=-\alpha_D(s)/\beta_D(s)=Ds+O(s^3)`$, which is odd in $`s`$.

**Lemma 3.** Let $`f(x)`$ be a form of degree $`n`$, and let $`O_2=G(x,t)`$ and $`O_1=G_1(x,t)`$ be polynomials. Then
$`i[f,O_2]=f\,\alpha_n(\partial_t)G`$ and $`\frac12(fO_1+O_1f)=f\,\beta_n(\partial_t)G_1`$ as symbols.
In particular, for $`n=D`$ and $`O_1=\mu(\partial_t)G`$ the sum $`i[f,O_2]+\frac12(fO_1+O_1f)`$ is zero. For $`n=e`$ and the same $`O_1`$ it equals $`f\cdot\big((D-e)\partial_tG+\sum_{j\ge3\text{ odd}}c_j\partial_t^jG\big)`$ with real constants $`c_j`$.

*Proof.* $`f`$ does not depend on $`y`$, so $`f\star O=\sum_j\frac1{j!}(\frac i2)^j\sum_{i_1..i_j}\partial_{x_{i_1}}\!\cdots\partial_{x_{i_j}}f\ \partial_{y_{i_1}}\!\cdots\partial_{y_{i_j}}O`$, and $`O\star f`$ is the same with $`-\frac i2`$.
For $`O=G(x,x\cdot y)`$ the $`y`$ derivatives give $`x_{i_1}\cdots x_{i_j}\partial_t^jG`$. By Euler's relation $`\sum x_{i_1}\cdots x_{i_j}\partial_{i_1}\cdots\partial_{i_j}f=n(n-1)\cdots(n-j+1)f`$.
So $`f\star O=f\,(1+\frac i2\partial_t)^nG`$ and $`O\star f=f\,(1-\frac i2\partial_t)^nG`$. This gives both formulas.
The operator $`\partial_t`$ is nilpotent on polynomials, so $`\mu(\partial_t)G`$ is a polynomial. For $`n=D`$ we get $`f(\alpha_D+\beta_D\mu)(\partial_t)G=0`$.
For $`n=e`$ the series $`\alpha_e+\beta_e\mu`$ is odd with linear coefficient $`D-e`$. $`\square`$

Give $`x`$ the degree 1 and $`t`$ the degree 2. If $`G`$ is homogeneous of degree $`r`$, then $`\mu(\partial_t)G=D\partial_tG+(\text{terms of degree}\le r-6)`$.

**Lemma 4.** Let $`V=F+V_e`$ with forms $`F`$ of degree $`D`$ and $`V_e`$ of degree $`e`$, where $`2\lt e\lt D`$. Let $`2K-D=2k-2`$. Let $`0\ne u\in U^+`$. Then the leading symbol of $`u`$ is of the form

```math
\nabla F\cdot v+(D-e)V_e\,h,
```

where $`v=(v_1,v_2,v_3)`$ is a triple of forms in $`(x,y)`$ of one degree, at most $`2k-1`$, where $`h`$ is a form in $`(x,y)`$ of degree at most $`2k-2`$, and $`(v,h)\ne(0,0)`$. This holds provided that this expression is not zero for any nonzero $`(v,h)`$ with these degrees and with both terms of equal degree.
The degree of the leading symbol is then at least $`\min(D-1,e)`$.

*Proof.* Let $`u`$ come from $`(O_1,O_2)`$ with $`O_1`$ even and $`O_2`$ odd in $`y`$. Let $`Q_r`$ be the space of pairs of forms $`(O_1,O_2)`$ of degrees $`(r-2,r)`$ with these parities, $`1\le r\le2k`$, with $`O_1=0`$ for $`r=1`$. For $`r=0`$ there is nothing, since $`O_2`$ is odd in $`y`$.
Define $`\lambda_r(O_1,O_2)=\frac xDO_1-\partial_yO_2`$, a triple of forms of degree $`r-1`$.

*Kernel of $`\lambda_r`$.* Suppose $`x_iO_1=D\,\partial_{y_i}O_2`$ for all $`i`$. Let $`O_1^{(j-1)}`$ and $`O_2^{(j)}`$ be the parts of degree $`j-1`$ and $`j`$ in $`y`$. Multiply by $`y_i`$ and sum. This gives $`tO_1^{(j-1)}=Dj\,O_2^{(j)}`$.
Insert this into the relation. The result is $`t\,\partial_{y_i}O_1^{(j-1)}=(j-1)x_iO_1^{(j-1)}`$.
We claim $`O_1^{(j-1)}=c(x)t^{j-1}`$ for a polynomial $`c`$. Suppose that $`g`$ has degree $`m`$ in $`y`$ and $`t\,\partial_{y_i}g=m\,x_ig`$ for all $`i`$. If $`m=0`$ there is nothing to prove. If $`m\ge1`$, then $`t`$ divides $`x_ig`$. Since $`t`$ is irreducible for $`d\ge2`$ and does not divide $`x_i`$, $`g=tg'`$.
Then $`t x_ig'+t^2\partial_{y_i}g'=m\,x_itg'`$, so $`t\partial_{y_i}g'=(m-1)x_ig'`$, and induction on $`m`$ applies.
So $`O_2=G(x,t)`$ with $`G=\sum_jc_jt^j/(Dj)`$ and $`O_1=D\,\partial_tG`$, where $`G`$ is a polynomial, homogeneous of degree $`r`$, and odd in $`t`$ because $`O_2`$ is odd in $`y`$.

*Decomposition.* Choose a complement $`C_r`$ of $`\ker\lambda_r`$ in $`Q_r`$. For $`G`$ as above put $`\mathcal E(G)=(\mu(\partial_t)G,\,G)`$. Its part of degree $`(r-2,r)`$ is $`(D\partial_tG,G)`$, and its remaining part has lower degree and the same parities.
Working down from the top degree, every admissible pair is $`\sum_r(\mathcal E(G_r)+c_r)`$ with $`c_r\in C_r`$ and $`G_r`$ as above. Since $`u\ne0`$, some $`G_r`$ or $`c_r`$ is not zero.

*Contribution of $`c_r=(O_1,O_2)\ne0`$.* The term of first order in $`\partial_y`$ of $`i[F,O_2]`$ is $`-\nabla F\cdot\partial_yO_2`$, and the term of order zero of $`\frac12(FO_1+O_1F)`$ is $`FO_1=\frac1D(x\cdot\nabla F)O_1`$. Their sum is $`\nabla F\cdot v`$ with $`v=\lambda_r(c_r)\ne0`$. Its degree is $`D+r-2`$.
All other terms have lower degree. The higher terms with $`F`$ have degree at most $`D+r-6`$. Those with $`V_e`$ have degree at most $`e+r-2`$. Those with $`\frac12y^2`$ have degree at most $`r`$. The term $`EO_1`$ has degree $`r-2`$.

*Contribution of $`\mathcal E(G_r)`$ with $`G_r\ne0`$.* By Lemma 3 the terms with $`F`$ cancel exactly. The terms with $`V_e`$ give $`(D-e)V_e\,\partial_tG_r`$ of degree $`e+r-2`$ and terms of degree at most $`e+r-6`$.
The terms with $`\frac12y^2`$ have degree at most $`r\lt e+r-2`$, and $`EO_1`$ has degree at most $`r-2`$. Here $`h=\partial_tG_r\ne0`$, because $`G_r\ne0`$ is odd in $`t`$. Its degree is $`r-2\le2k-2`$.

Let $`M`$ be the largest of the numbers $`D+r-2`$ with $`c_r\ne0`$ and $`e+r-2`$ with $`G_r\ne0`$. The part of degree $`M`$ of $`u`$ is $`\nabla F\cdot v+(D-e)V_eh`$ with $`(v,h)\ne(0,0)`$, where $`v`$ comes from $`r=M-D+2`$ and $`h`$ from $`r=M-e+2`$.
By the proviso it is not zero, so it is the leading symbol. A nonzero $`v`$ needs $`r\ge1`$, so $`M\ge D-1`$. A nonzero $`h`$ needs $`r\ge2`$, so $`M\ge e`$. $`\square`$

**Remark (degrees do not mix).** For $`D=6k`$ and $`e=4k`$ a nonzero $`v`$ has $`M\ge6k-1`$ and a nonzero $`h`$ has $`M\le e+2k-2=6k-2`$. So the leading symbol is either $`\nabla F\cdot v`$ with $`v\ne0`$ or $`2kV_eh`$ with $`h\ne0`$.

## 4. Robinson's form

Let $`Z`$ be the set of the ten points $`(1,\pm1,\pm1)`$, $`(1,\pm1,0)`$, $`(1,0,\pm1)`$, $`(0,1,\pm1)`$. (The checker uses $`(-1,1,1)`$ in place of its negative $`(1,-1,-1)`$.)

**Lemma 5.** (a) $`R\ge0`$, and $`R=P=0`$ on $`Z`$. (b) A form of degree at most 3 that vanishes on $`Z`$ is zero.
(c) If $`w_1,w_2,w_3`$ are forms of one degree at most 2 with $`\sum w_i\partial_iR=0`$, then all $`w_i=0`$.

*Proof.* (a) With $`a=X_1^2`$, $`b=X_2^2`$, $`c=X_3^2`$ we have $`R=a(a-b)(a-c)+b(b-a)(b-c)+c(c-a)(c-b)`$. This is symmetric. For $`a\ge b\ge c\ge0`$ it equals
$`(a-b)\,[a(a-c)-b(b-c)]+c(a-c)(b-c)\ge0`$. It vanishes when $`a=b=c`$, and when two of the numbers are equal and the third is zero. $`P`$ vanishes when $`X_1X_2=0`$ or $`X_1^2=X_2^2`$.

(b) Multiplying by a power of $`X_1`$ shows that it is enough to treat degree 3. Up to signs, $`Z`$ is invariant under all changes of signs of coordinates. So for a cubic $`h`$ vanishing on $`Z`$, each component of $`h`$ of fixed parity in each variable vanishes on $`Z`$.
The component $`cX_1X_2X_3`$ has $`c=0`$ by the point $`(1,1,1)`$. The component $`X_1(\alpha X_1^2+\beta X_2^2+\gamma X_3^2)`$ at $`(1,1,0)`$, $`(1,0,1)`$, $`(1,1,1)`$ gives $`\alpha+\beta=0`$, $`\alpha+\gamma=0`$, $`\alpha+\beta+\gamma=0`$, so all three are zero. The other two components follow by symmetry.

(c) It is enough to treat degree 2, by multiplying with powers of $`X_1`$. We have $`\partial_iR=2X_iq_i`$ with $`q_1=3a^2-2a(b+c)-b^2-c^2+3bc`$ and $`q_2,q_3`$ by symmetry. Put $`g_i=X_iw_i`$, a cubic divisible by $`X_i`$. Then $`\sum g_iq_i=0`$.
The $`q_i`$ are even in each variable, so the relation holds for each parity component of $`(g_1,g_2,g_3)`$.
Parity of $`X_1X_2X_3`$: $`g_i=c_iX_1X_2X_3`$ and $`\sum c_iq_i=0`$. The coefficients of $`a^2,b^2,c^2`$ give $`4c_i-(c_1+c_2+c_3)=0`$ for each $`i`$. Summing gives $`c_1+c_2+c_3=0`$, so $`c_i=0`$.
Parity of $`X_1`$: $`g_1=X_1(\alpha_0a+\alpha_1b+\alpha_2c)`$, and divisibility gives $`g_2=X_1\beta b`$ and $`g_3=X_1\gamma c`$. So $`(\alpha_0a+\alpha_1b+\alpha_2c)q_1+\beta bq_2+\gamma cq_3=0`$.
The coefficient of $`a^3`$ is $`3\alpha_0`$, so $`\alpha_0=0`$. The coefficient of $`a^2b`$ is $`3\alpha_1-\beta`$ and the coefficient of $`b^3`$ is $`-\alpha_1+3\beta`$, so $`\alpha_1=\beta=0`$. In the same way $`\alpha_2=\gamma=0`$. The other two parities follow by symmetry. $`\square`$

## 5. Pullback by the Chebyshev map

**Freeness.** Let $`\hat\varphi=(c_k(x_1,x_3),c_k(x_2,x_3),x_3^k)`$. As a polynomial in $`x_1`$, $`c_k(x_1,x_3)`$ has degree $`k`$ and the constant leading coefficient $`2^{k-1}`$.
Repeated division with remainder shows that every polynomial in $`x_1`$ over $`\mathbb R[x_2,x_3]`$ is in a unique way $`\sum_{0\le a\lt k}\sum_jb_{aj}c_k(x_1,x_3)^jx_1^a`$ with $`b_{aj}\in\mathbb R[x_2,x_3]`$.
The same in $`x_2`$ over $`\mathbb R[x_3]`$, and sorting the powers of $`x_3`$ modulo $`k`$, show that every $`f\in\mathbb R[x]`$ is in a unique way

```math
f=\sum_{a\in\{0,\dots,k-1\}^3}g_a(\hat\varphi)\,x^a,\qquad g_a\in\mathbb R[Y_1,Y_2,Y_3].
```

$`\varphi_k`$ is an invertible linear image of $`\hat\varphi`$, so the same holds with $`\varphi=\varphi_k`$ in place of $`\hat\varphi`$. The entries of $`\varphi`$ are forms of degree $`k`$. By uniqueness, if $`f`$ is a form of degree $`n`$, then $`g_a`$ is a form of degree $`(n-|a|)/k`$, and $`g_a=0`$ when this is not a nonnegative integer.

**The points.** For $`\zeta\in Z`$ the number $`\lambda=\zeta_1+2\zeta_2`$ is one of $`-1,1,2,3`$, so $`|\lambda|\ge1`$. Put $`\alpha=\frac{2\zeta_1}{3\lambda}`$ and $`\beta=\frac{2\zeta_3}{3\lambda}`$. Then $`|\alpha|,|\beta|\le\frac23\lt 1`$, so $`T_k(s)=\alpha`$ has $`k`$ distinct real solutions $`s`$ and $`T_k(s')=\beta`$ has $`k`$ distinct real solutions $`s'`$.
For each pair, $`\varphi(s,s',1)=(3\alpha,1-\tfrac32\alpha,3\beta)=\frac2\lambda\zeta`$. Let $`Z_k`$ be the set of all these points $`(s,s',1)`$. Since $`R`$ and $`P`$ are forms, $`F_0=V_e=0`$ on $`Z_k`$. Since $`F_0\ge0`$, also $`\nabla F_0=0`$ on $`Z_k`$.

**Lemma 6.** A form $`h\in\mathbb R[x]`$ of degree $`n\le4k-1`$ that vanishes on $`Z_k`$ is zero.

*Proof.* Write $`h=\sum_ag_a(\varphi)x^a`$. For given $`a_1,a_2`$ at most one $`a_3\in\{0,\dots,k-1\}`$ has $`n-|a|`$ divisible by $`k`$. Call the corresponding form $`g_{a_1a_2}`$ (zero if its degree would be negative). Its degree is at most $`(4k-1)/k\lt 4`$, so at most 3.
For $`\zeta\in Z`$ and the $`k^2`$ points above it, $`0=h(s,s',1)=\sum_{a_1,a_2\lt k}g_{a_1a_2}(\tfrac2\lambda\zeta)\,s^{a_1}s'^{a_2}`$. This polynomial in $`(s,s')`$ has degree below $`k`$ in each variable and vanishes on a $`k\times k`$ grid, so all its coefficients are zero. Hence $`g_{a_1a_2}(\zeta)=0`$ for all $`\zeta\in Z`$, and $`g_{a_1a_2}=0`$ by Lemma 5(b). $`\square`$

**Lemma 7.** If $`v=(v_1,v_2,v_3)`$ is a triple of forms in $`\mathbb R[x]`$ of one degree at most $`2k-1`$ and $`\nabla F_0\cdot v=0`$, then $`v=0`$.

*Proof.* By the chain rule $`\nabla F_0\cdot v=\sum_i(\partial_iR)(\varphi)\,w_i`$ with $`w=(D\varphi)v`$, where $`D\varphi`$ is the Jacobian matrix. The $`w_i`$ are forms of one degree at most $`3k-2`$. Write $`w_i=\sum_aw_{i,a}(\varphi)x^a`$. The degree of $`w_{i,a}`$ is at most $`(3k-2)/k\lt 3`$, so at most 2.
By uniqueness of the expansion $`\sum_i\partial_iR\cdot w_{i,a}=0`$ in $`\mathbb R[Y]`$ for each $`a`$, so $`w_{i,a}=0`$ by Lemma 5(c), and $`w=0`$.
The determinant of $`D\varphi`$ is a nonzero constant times $`\partial_{x_1}c_k(x_1,x_3)\,\partial_{x_2}c_k(x_2,x_3)\,x_3^{k-1}`$, which is not the zero polynomial. So $`v=0`$. $`\square`$

**Lemma 8.** (i) For every $`k`$ there is $`\varepsilon_k\gt 0`$ such that every $`0\lt \varepsilon\lt \varepsilon_k`$ is admissible for $`k`$.
(ii) $`\varepsilon=10^{-3},10^{-5},10^{-8},10^{-11}`$ is admissible for $`k=1,2,3,4`$ respectively (computer-assisted, in exact arithmetic).

*Proof.* For even $`M`$ let $`\Sigma^x_M\subset\mathbb R[x]`$ be the cone of sums of squares of real forms in $`x`$ of degree $`M/2`$, and $`\Sigma^x_M=\{0\}`$ for odd $`M`$. These cones are closed (the proof of Lemma 2(a) applies word for word). For $`\deg v=n\le2k-1`$ put $`M=6k-1+n\le8k-2=2(4k-1)`$.

(i) First let $`\varepsilon=0`$ and $`\nabla F_0\cdot v\in\Sigma^x_M`$. If $`M`$ is even, $`\nabla F_0\cdot v=\sum a_i^2`$ vanishes on $`Z_k`$, so each $`a_i`$ vanishes on $`Z_k`$. Its degree is $`M/2\le4k-1`$, so $`a_i=0`$ by Lemma 6. So in all cases $`\nabla F_0\cdot v=0`$, and $`v=0`$ by Lemma 7.
Now suppose that for some $`n`$ there are $`\varepsilon_m\to0`$ and $`v_m\ne0`$ of degree $`n`$ with $`\nabla F_{\varepsilon_m}\cdot v_m\in\Sigma^x_M`$. Scale by a positive factor to $`\|v_m\|=1`$. Along a subsequence $`v_m\to v`$ with $`\|v\|=1`$, and $`\nabla F_0\cdot v\in\Sigma^x_M`$ because the cone is closed. This contradicts the case $`\varepsilon=0`$.
So each of the $`2k`$ values of $`n`$ has a positive threshold. Let $`\varepsilon_k`$ be the smallest one.

(ii) Two exact checks are enough. First, $`v\mapsto\nabla F_\varepsilon\cdot v`$ is injective on triples of degree $`2k-1`$, and then, after multiplication by a power of $`x_1`$, also on triples of lower degree. This settles odd $`M`$, that is even $`n`$.
Second, for each odd $`n\le2k-1`$ there is a linear functional $`\nu_M`$ on the forms of degree $`M`$ in $`x`$ with $`\nu_M(\nabla F_\varepsilon\cdot v)=0`$ for all $`v`$ of degree $`n`$ and $`\nu_M(a^2)\gt 0`$ for all real forms $`a\ne0`$ of degree $`M/2`$.
If $`\nabla F_\varepsilon\cdot v=\sum a_i^2`$, then $`\sum\nu_M(a_i^2)=0`$, so all $`a_i=0`$, $`\nabla F_\varepsilon\cdot v=0`$ and $`v=0`$.
The file `cert_eps.json` contains such $`\nu_M`$ for $`k\le4`$, ten functionals in all. It stores the values on all but $`3\binom{n+2}2`$ monomials, and the checker computes the remaining values exactly from the equations $`\nu_M(\nabla F_\varepsilon\cdot v)=0`$.
Positivity: the matrix $`(\nu_M(x^{\alpha+\beta}))`$ of size $`N`$ is scaled by a positive diagonal matrix on both sides and rounded to an integer matrix $`B`$. The rounding changes each entry by at most $`\frac12`$, so the scaled matrix is at least $`B-\frac N2`$ times the identity. The checker shows with integer elimination that $`B-N`$ times the identity is positive definite. $`\square`$

**Lemma 9.** Let $`\varepsilon`$ be admissible for $`k`$.
(a) If $`v\ne0`$ is a triple of forms in $`(x,y)`$ of one degree at most $`2k-1`$, then $`\nabla F_\varepsilon\cdot v\notin\Sigma_M`$, with $`M=6k-1+\deg v`$. In particular it is not zero.
(b) If $`h\ne0`$ is a form in $`(x,y)`$ of degree at most $`2k-2`$, then $`V_eh\notin\Sigma_M`$, with $`M=4k+\deg h`$. In particular it is not zero.

*Proof.* (a) Let $`v^{[q]}\ne0`$ be the part of $`v`$ of highest degree $`q`$ in $`y`$. The coefficients of $`v^{[q]}`$ as a polynomial in $`y`$ are triples of forms in $`x`$ of degree $`\deg v-q`$. By admissibility (the case where $`\nabla F_\varepsilon\cdot v`$ is zero) $`\nabla F_\varepsilon\cdot v^{[q]}\ne0`$, and this is the part of highest degree in $`y`$ of $`\nabla F_\varepsilon\cdot v`$. So $`\nabla F_\varepsilon\cdot v\neq0`$, which settles odd $`M`$.
Suppose $`M`$ is even and $`\nabla F_\varepsilon\cdot v=\sum a_i^2`$. Let $`q'`$ be the highest degree in $`y`$ of the $`a_i`$ and $`b_i`$ the part of $`a_i`$ of degree $`q'`$ in $`y`$. Then $`\sum b_i^2\ne0`$ is the part of highest degree in $`y`$, so $`\nabla F_\varepsilon\cdot v^{[q]}=\sum b_i^2`$.
For each fixed $`y=\eta\in\mathbb R^3`$ the $`b_i(\cdot,\eta)`$ are forms in $`x`$ of degree $`\frac M2-q'`$. By admissibility $`v^{[q]}(\cdot,\eta)=0`$. This holds for all $`\eta`$, so $`v^{[q]}=0`$, a contradiction.

(b) $`V_e=P\circ\varphi\ne0`$, because $`P\ne0`$ and the entries of $`\varphi`$ are algebraically independent (freeness). So $`V_eh\ne0`$, which settles odd $`M`$. Suppose $`M`$ is even and $`V_eh=\sum a_i^2`$ with real forms $`a_i`$ of degree $`M/2\le3k-1`$. For $`z\in Z_k`$ and $`y\in\mathbb R^3`$ the left side is zero at $`(z,y)`$, so $`a_i(z,y)=0`$.
Each coefficient of $`a_i`$ as a polynomial in $`y`$ is a form in $`x`$ of degree at most $`3k-1\le4k-1`$ that vanishes on $`Z_k`$. By Lemma 6 it is zero. So $`V_eh=0`$, a contradiction. $`\square`$

## 6. Proof of Theorem 1

Part 1 was shown in Section 1. Let $`\varepsilon`$ be admissible for $`k`$, $`D=6k`$, $`e=4k`$, $`K=4k-1`$. Then $`2K-D=2k-2`$ and $`2K-D+2=2k`$. A level with $`2k-2\le2K'-6k`$ has $`K'\ge4k-1`$, so $`K`$ is the first one. Let $`E`$ be real.

*Key statement.* Every nonzero $`u\in U^+`$ has a leading symbol of degree at least 4 that is not in any $`\Sigma_M`$. Indeed Lemma 9 and the remark after Lemma 4 show that the proviso of Lemma 4 holds. So the leading symbol is $`\nabla F_\varepsilon\cdot v`$ with $`v\ne0`$ or $`2kV_eh`$ with $`h\ne0`$, and neither is in $`\Sigma_M`$ by Lemma 9. Its degree is at least $`\min(6k-1,4k)\ge4`$.

*$`\Sigma\cap U=\{0\}`$.* Let $`\sigma\in\Sigma\cap U`$. Then $`\bar\sigma=\frac12(\sigma+\tau\sigma)\in\Sigma\cap U^+`$. The leading symbol of a nonzero element of $`\Sigma`$ is in some $`\Sigma_M`$, by the proof of Lemma 2(a). So $`\bar\sigma=0`$, hence $`\sigma+\tau\sigma=0`$ with both terms in $`\Sigma`$, and $`\sigma=0`$ by Lemma 2(a).
By Lemma 2(b) feasible functionals exist.

*Unboundedness for $`n=1`$.* Suppose $`L(p_j^2)\le C`$ for all feasible $`L`$. By Lemma 2(c), $`C-p_j^2=\sigma-u`$ with $`\sigma\in\Sigma`$ and $`u\in U`$. Apply $`\frac12(1+\tau)`$. This gives $`\bar\sigma=C-p_j^2+\bar u`$ with $`\bar\sigma\in\Sigma`$ and $`\bar u\in U^+`$.
If $`\bar u\ne0`$, its degree is at least 4, so $`\bar\sigma`$ is not zero and has the leading symbol of $`\bar u`$, which is in no $`\Sigma_M`$. This is a contradiction. If $`\bar u=0`$, the leading symbol of $`\bar\sigma`$ is $`-y_j^2`$, which is not a sum of squares. This is a contradiction too.

*Higher moments.* Put $`s_n=L(p_j^{2n})`$ for $`0\le n\le K`$. For $`1\le n\le K-1`$ the Cauchy-Schwarz inequality for the positive form $`(A,B)\mapsto L(A^\dagger B)`$ on $`W_{\le K}`$ gives $`s_n^2=L(p_j^{n-1}p_j^{n+1})^2\le s_{n-1}s_{n+1}`$. With $`s_0=1`$ this gives $`s_n\ge s_1^n`$ by induction
(if $`s_1\gt 0`$, then all $`s_n\gt 0`$ and the ratios $`s_{n+1}/s_n`$ do not decrease, starting from $`s_1`$). So $`\sup_LL(p_j^{2n})=\infty`$ for $`1\le n\le K`$. As $`k\le4k-1`$, this contains $`n=k`$.

*Part 3.* Let $`1\le k'\le k`$ and $`K'=3k+k'-1\le K`$. This is the first level with $`2k'-2\le2K'-D`$. The restriction of a feasible $`L`$ from $`W_{\le2K}`$ to $`W_{\le2K'}`$ is feasible at level $`K'`$, because the constraints at level $`K'`$ are among those at level $`K`$. Since $`k'\le K'`$, the restricted functionals have unbounded $`L(p_j^{2k'})`$. $`\square`$

*Proof of Corollary 2.* Let $`d\gt 3`$, $`H_3`$ as in Theorem 1 (an admissible $`\varepsilon`$ exists by Lemma 8), $`h=\frac12\sum_{j=4}^d(p_j^2+q_j^2)`$ and $`H=H_3+h`$. The potential has degree $`6k`$ and tends to infinity, so Lemma 1 applies. Let $`L'`$ be the expectation in the ground state of $`h`$, with energy $`e_0=(d-3)/2`$.
Let $`L_3`$ be feasible for $`H_3`$ at level $`K=4k-1`$ and energy $`E-e_0`$. Define $`L`$ on $`W_{\le2K}`$ by $`L(BC)=L_3(B)L'(C)`$, where $`B`$ is in the first three and $`C`$ in the other degrees of freedom. $`L`$ is Hermitian and $`L(1)=1`$.
*Positivity.* Write $`A=\sum_\nu B_\nu C_\nu`$ with $`\deg A\le K`$ and $`C_\nu`$ distinct Weyl-ordered monomials. Then $`\deg B_\nu\le K`$. The matrix $`L'(C_\nu^\dagger C_\kappa)`$ is positive semidefinite, so it is $`\sum_r\overline{g_{r\nu}}g_{r\kappa}`$, and $`L(A^\dagger A)=\sum_rL_3\big((\sum_\nu g_{r\nu}B_\nu)^\dagger(\sum_\kappa g_{r\kappa}B_\kappa)\big)\ge0`$.
*Constraints.* For $`O=BC`$ with $`\deg O\le2k`$, $`L([H,O])=L_3([H_3,B])L'(C)+L_3(B)L'([h,C])=0`$. For $`\deg O\le2k-2`$, $`L(OH)=L_3(BH_3)L'(C)+L_3(B)L'(Ch)=(E-e_0+e_0)L(O)`$.
So $`L`$ is feasible for $`H`$ at energy $`E`$, and $`L(p_1^{2k})=L_3(p_1^{2k})`$ is unbounded by Theorem 1. $`\square`$

## 7. Proof of Theorem 3

**The class.** By the inequality of arithmetic and geometric means $`w^4+x^2y^2+y^2z^2+z^2x^2\ge4|wxyz|`$. So the quartic part $`F`$ of $`V`$ is at least $`\frac1{20}(x^4+y^4+z^4)`$. If $`F=0`$, then $`x=y=z=0`$, and then $`w=0`$. So $`F\ge\kappa|q|^4`$ with $`\kappa\gt 0`$, $`V\to\infty`$, and Lemma 1 applies.

**The functional.** Put $`P=(E+T)/3`$, $`\delta=(P+T)/4`$, $`S=20T^2`$, $`m=\frac32S`$. Let $`\ell`$ be the linear functional on polynomials in $`q`$ of degree at most 4 that is zero on all monomials except
$`\ell(1)=1`$, $`\ell(q_j^2)=T`$, $`\ell(w^4)=m+\delta`$, $`\ell(x^4)=\ell(y^4)=\ell(z^4)=10S`$, $`\ell(w^2x^2)=\ell(w^2y^2)=\ell(w^2z^2)=\frac{47}{20}S`$, $`\ell(x^2y^2)=\ell(y^2z^2)=\ell(z^2x^2)=S+\delta`$, $`\ell(wxyz)=m`$.
On Weyl symbols of degree at most 4 let $`L=\ell\otimes\gamma_P`$, where $`\gamma_P`$ is the expectation over independent centred Gaussian $`y_j`$ with variance $`P`$. $`L`$ is Hermitian, $`L(1)=1`$ and $`L(p_j^2)=P=(E+T)/3`$.

**Linear constraints.** $`K=2`$ and $`D=4`$, so $`\deg O\le2`$ in the commutator and $`O`$ is constant in the energy constraint. For $`\deg O\le2`$ the symbol of $`i[H,O]`$ is $`y\cdot\partial_xO-\nabla V\cdot\partial_yO`$, without corrections, since these contain third derivatives of $`O`$.
- $`O=q_j`$, $`p_ip_j`$, $`q_iq_j`$: the symbols $`y_j`$, $`-(\partial_iV)y_j-(\partial_jV)y_i`$, $`x_iy_j+x_jy_i`$ are odd in $`y`$, so $`L=0`$. $`O=p_j`$: the symbol $`-\partial_jV`$ is odd in $`q`$, so $`L=0`$.
- $`O=q_ip_j`$ (symmetrised): the symbol is $`y_iy_j-q_i\partial_jV`$. For $`i\ne j`$, each monomial of $`q_i\partial_jV`$ is either odd in exactly the variables $`i`$ and $`j`$, or has the exponents $`2,0,1,1`$. On all of these $`\ell=0`$, and $`\gamma_P(y_iy_j)=0`$.
  For $`i=j`$ and the variable $`w`$: $`\ell(w\partial_wV)=4\ell(w^4)-4m-T=4\delta-T=P`$. For $`x`$: $`\ell(x\partial_xV)=4(S+\delta)-4m+\frac15\cdot10S-T=4\delta-T=P`$. The same holds for $`y`$ and $`z`$.
- Energy: $`L(H)=2P+(m+\delta)+3(S+\delta)-4m+\frac3{20}10S-2T=2P+4\delta-2T=3P-T=E`$.

**Reduction of positivity to $`q`$.** Let $`T\ge20+2|E|`$. Then $`|E|\lt T/2`$, so $`T/6\le P\le T/2`$. Put $`\sigma^2=1/(4P)`$. For $`r\in\mathbb R^4`$ let $`\psi_r`$ be the product Gaussian state centred at $`r`$ with position variance $`\sigma^2`$ and zero mean momentum. It is a pure state with momentum variance $`1/(4\sigma^2)=P`$.
For an element $`A`$ with symbol $`a`$, $`\langle\psi_r,A\psi_r\rangle`$ is the average of $`a(r+\sigma g,\sqrt Pg')`$ over independent standard Gaussian $`g,g'`$. Define $`\ell'(f)=\ell(e^{-\sigma^2\Delta/2}f)`$ for $`\deg f\le4`$. Since $`f\mapsto\mathbb E f(\cdot+\sigma g)`$ is $`e^{\sigma^2\Delta/2}`$, we get $`L(A)=\ell'\big(r\mapsto\langle\psi_r,A\psi_r\rangle\big)`$ for all $`A\in W_{\le4}`$.
Let $`\deg A\le2`$. We have $`p_j\psi_r=\frac{i(q_j-r_j)}{2\sigma^2}\psi_r`$ and $`q_j=r_j+(q_j-r_j)`$. So $`A\psi_r=\sum_\nu c_\nu(r)\phi^{(r)}_\nu`$, a finite sum, where $`\phi_\nu^{(r)}`$ is the Hermite orthonormal basis translated to $`r`$ and $`c_\nu`$ is a complex polynomial of degree at most 2. Hence $`L(A^\dagger A)=\sum_\nu\ell'(|c_\nu|^2)`$.
So it is enough that $`\ell'(f^2)\ge0`$ for real $`f`$ with $`\deg f\le2`$.

**Positivity of $`\ell'`$.** We have $`\ell'(1)=1`$, $`\ell'(q_j^2)=T-\sigma^2`$, $`\ell'(q_j^4)=\ell(q_j^4)-6\sigma^2T+3\sigma^4`$, $`\ell'(q_i^2q_j^2)=\ell(q_i^2q_j^2)-2\sigma^2T+\sigma^4`$ for $`i\neq j`$, $`\ell'(wxyz)=m`$, and $`\ell'=0`$ on all other monomials.
The bounds on $`P`$ give $`\frac12\le\sigma^2T\le\frac32`$ and $`\delta\le\frac38T`$. Also $`S\ge8000`$ and $`T/S=1/(20T)\le1/400`$. Since $`\sigma^2\le\frac3{40}`$, $`-2\sigma^2T+\sigma^4\lt 0`$.
The moment matrix of $`\ell'`$ on monomials of degree at most 2 splits into these blocks.
1. The entries $`\ell'(q_j^2)=T-\sigma^2\gt 0`$.
2. The pairs $`(wx,yz)`$, $`(wy,xz)`$, $`(wz,xy)`$. The diagonal entries are at least $`S(\frac{47}{20}-\frac3{8000})`$ and $`S(1-\frac3{8000})`$, and the off-diagonal entry is $`\frac32S`$. The product of the first two is larger than $`2.348\,S^2\gt \frac94S^2`$. So the blocks are positive definite.
3. The block on $`(1,w^2,x^2,y^2,z^2)`$. Subtract the contribution of the first row. Each entry of the remaining $`4\times4`$ block loses $`\theta S`$ with $`\theta=(T-\sigma^2)^2/S=\frac1{20}(1-\sigma^2/T)^2`$. As $`\sigma^2/T\le\frac3{2T^2}\le\frac3{800}`$, $`\theta_0\le\theta\le\frac1{20}`$ with $`\theta_0=\frac1{20}(1-\frac3{800})^2`$.
   In units of $`S`$ the block has the entry $`a`$ for $`w^2`$, the entries $`b`$ between $`w^2`$ and the others, $`g`$ on the other diagonal places and $`h`$ on the other off-diagonal places, with
   $`a\ge\frac32-\frac9{8000}-\frac1{20}`$, $`0\lt b\le\frac{47}{20}-\theta_0`$, $`g\ge10-\frac9{8000}-\frac1{20}`$, $`1-\frac3{8000}-\frac1{20}\le h\le1+\frac3{3200}-\theta_0`$.
   On vectors $`(0,\xi)`$ with $`\sum\xi_i=0`$ the block acts as $`g-h\gt 0`$. On the span of $`w^2`$ and $`(x^2+y^2+z^2)/\sqrt3`$ it is the matrix with diagonal $`a`$, $`g+2h`$ and off-diagonal $`\sqrt3\,b`$. It is positive definite because $`a(g+2h)\gt 17.16\gt 15.88\gt 3b^2`$.

So $`\ell'(f^2)\gt 0`$ for all real $`f\ne0`$ with $`\deg f\le2`$, and $`L=L_T`$ is feasible. $`\square`$

Since $`L_T(p_j^2)=(E+T)/3\to\infty`$, no finite $`C(H,E,1)`$ exists for this $`H`$.

## 8. Proof of Theorem 4

**The class.** $`R\ge0`$, so $`V\ge\frac1{100}|q|^6-C|q|^4\to\infty`$, and Lemma 1 applies. Put $`F=R+\frac1{100}|q|^6`$.

**The functional.** For a multi-index $`\alpha`$ let $`g(\alpha)`$ be the moment of three independent standard Gaussian variables. Let $`c=\frac12(3E-6T)`$. Define $`\ell`$ on polynomials in $`q`$ of degree at most 6 as follows. It is zero on odd degrees, $`\ell(1)=1`$, $`\ell(q^\alpha)=T\,g(\alpha)`$ for $`|\alpha|=2`$, and
$`\ell(q^\alpha)=10T^2g(\alpha)`$ for $`|\alpha|=4`$ except $`\ell(q_1^3q_2)=c`$ and $`\ell(q_1q_2^3)=-c`$. For $`|\alpha|=6`$

```math
\ell(q^\alpha)=10^4T^3\Big(\sum_{\zeta\in Z}\zeta^\alpha+\tfrac1{10}g(\alpha)\Big)+\sum_{i,j=1}^3w_{ij}\,[q^\alpha](q_i\partial_jF),
```

where $`[q^\alpha]f`$ is the coefficient of $`q^\alpha`$ in $`f`$. The numbers $`w_{ij}`$ are fixed by the nine linear equations $`\ell(q_i\partial_jV)=T\delta_{ij}`$. Their matrix is the Gram matrix of the coefficient vectors of the nine forms $`q_i\partial_jF`$. It is invertible (exact check), so $`w`$ exists and is unique.
Let $`L_T=\ell\otimes\gamma_T`$, with independent centred Gaussian $`y_j`$ of variance $`T`$. Then $`L_T(1)=1`$ and $`L_T(p_j^2)=T`$.

**Linear constraints.** $`K=3`$ and $`D=6`$, so again $`\deg O\le2`$ in the commutator and $`O`$ is constant in the energy constraint. As in Section 7 the symbols for $`O=q_j`$, $`q_iq_j`$, $`p_ip_j`$ are odd in $`y`$, the symbol for $`O=p_j`$ is odd in $`q`$, and $`O=q_ip_j`$ gives $`T\delta_{ij}-\ell(q_i\partial_jV)=0`$.
Energy: summing the equations for $`i=j`$ and using Euler's relation gives $`6\ell(F)+4\ell(P)=3T`$. Since $`\ell(P)=2c=3E-6T`$, $`\ell(F)=\frac92T-2E`$ and $`\ell(V)=E-\frac32T`$. So $`L_T(H)=\frac32T+\ell(V)=E`$.

**Positivity.** The reduction in Section 7 works for every $`d`$ and $`K`$ when $`\ell'`$ is defined on polynomials of degree at most $`2K`$. Here $`\sigma^2=1/(4T)`$, and it is enough that $`\ell'(f^2)\ge0`$ for real $`f`$ with $`\deg f\le3`$, where $`\ell'(f)=\ell(e^{-\sigma^2\Delta/2}f)`$.
Put $`u=1/T`$ and $`e=E/T`$. For $`T\ge10+2|E|`$ we have $`0\lt u\le\frac1{10}`$ and $`|e|\le\frac12`$. The numbers $`\ell'(q^\alpha)/T^{|\alpha|/2}`$ are polynomials in $`u`$ and $`e`$ with rational coefficients, because $`c/T^2=\frac32eu-3u`$, $`\sigma^2/T=u^2/4`$, and the equations for $`w_{ij}/T^3`$ have right-hand sides that are polynomials in $`u`$ and $`e`$.
So the moment matrix of $`\ell'`$ on monomials of degree at most 3, scaled by powers of $`\sqrt T`$, is $`M(u,e)=M_0+M_1(u,e)`$, where $`M_0`$ is constant and $`M_1`$ contains all nonconstant terms. It splits into the block of degrees 0 and 2 (size 7) and the block of degrees 1 and 3 (size 13).
Let $`B_{ij}`$ be the sum of the absolute values of the terms of $`(M_1)_{ij}`$ at $`u=\frac1{10}`$, $`e=\frac12`$. Then $`|(M_1)_{ij}|\le B_{ij}`$ on the whole range. For any weights $`\omega_i\gt 0`$ we have $`2|(M_1)_{ij}\xi_i\xi_j|\le B_{ij}(\xi_i^2\omega_j/\omega_i+\xi_j^2\omega_i/\omega_j)`$, so $`M(u,e)\ge M_0-\mathrm{diag}\big(\sum_jB_{ij}\omega_j/\omega_i\big)`$.
The checker forms the matrix on the right with rational weights for both blocks and shows by exact elimination that it is positive definite. $`\square`$

## 9. What was checked by computer

The proofs of Lemma 8(ii) and Theorem 4 use exact computer checks, as stated there. Nothing else in the proofs depends on a computation. `verify.py` does the following in exact arithmetic.
- The identities and rank statements of Lemma 5, and Lemmas 6 and 7 for $`k=1,2,3,4`$ (ranks modulo a prime, which are lower bounds for the true ranks).
- Lemmas 3 and 4 for all operator pairs in the budget at $`k=1,2`$, and for $`G`$ with $`t^3`$ and $`t^5`$.
- The inequalities at the end of Section 7, and the complete feasibility of the functional of Theorem 3 at four pairs $`(E,T)`$ with the full $`45\times45`$ moment matrix.
- The linear rows and the matrix inequality of Section 8 for all $`T\ge10+2|E|`$, and the complete feasibility of the functional of Theorem 4 at four pairs $`(E,T)`$ with the full $`84\times84`$ moment matrix.
- The ten functionals and the injectivity in Lemma 8(ii).

`src/numeric_k2.py` is a floating-point test at $`k=2`$ ($`D=12`$, $`K=7`$), among others at the admissible value $`\varepsilon=10^{-5}`$. It builds functionals that solve the constraint rows that are even under $`(q,p)\to(-q,-p)`$ and under time reversal (the others vanish by symmetry).
The full moment matrix of size 1716, scaled to unit diagonal, has smallest eigenvalue about $`10^{-6}`$, and $`L(p_j^2)\approx3.3\cdot10^5`$. This eigenvalue is small because forms of degree 7 are poorly separated by the 40 zeros. It is far above double-precision rounding (about $`10^{-14}`$ for a matrix of this size and norm), but no rigorous error bound was computed. This is evidence only. The proof does not use it.

## 10. Relation to earlier work and limits

- Keren (arXiv 2608.07047) states the bound as the first half of Conjecture 1 and proves the case $`d=2`$, $`V`$ quartic, $`K=3`$, $`k=2`$ (Proposition 1) from a sum-of-squares decomposition of $`V-\min V`$. The remark in Sec. VII on $`\deg V=2K`$ is compared with our results in Section 0.
- Zhou and Keren (arXiv 2610.07775, Lemma III.1) prove the bound in the whole range $`k\le K-D/2+1`$ under three sum-of-squares hypotheses.
  There is no conflict. If the hypothesis (III.1) of that lemma held for our potentials, $`\langle H\rangle=E`$ alone would bound $`L(p_j^2)`$. So it fails for them. The sum-of-squares hypothesis cannot simply be dropped.
- Origin of the method. The step "leading forms cannot cancel, so the cone is closed and contains few elements" is the stability technique for quadratic modules in commutative polynomial rings. Netzer (arXiv 0807.4403, Definition 2.2, Theorem 2.3) credits the notion and the closedness theorem to Powers and Scheiderer, and gives degree conditions of this kind.
  What is added here is the version for the truncated Weyl algebra with the constraint space $`U`$: the exact lift of the Euler relation (Lemma 3), the lower term $`V_e`$, and forms with enough real zeros for every $`k`$.
- Other known ingredients: Robinson's form and its ten zeros, the quartic form of Choi and Lam behind Theorem 3 (see Reznick, arXiv 0707.2156, Section 1), and Gaussian states.
- The potential depends on $`k`$. We do not give one $`H`$ for which the bound fails for all $`k`$ at once. Part 3 gives one $`H`$ for all $`k'\le k`$.
- For $`k\ge2`$ the unbounded functionals are shown to exist but are not written down. For $`k\ge5`$ no value of $`\varepsilon`$ is given.
- Dimensions 1 and 2 are not treated.
