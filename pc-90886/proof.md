# Bidegrees of the sub-Pfaffian graph and the coupled cluster degree of the spinor variety

## 0. Setting and results

Fix $`n\ge 2`$. Put $`r=\lfloor n/2\rfloor`$, $`e=n-2r\in\{0,1\}`$, $`m=\binom n2`$ and $`s=2^{n-1}-1`$. One checks $`m=2r(r-1)+2er+r`$.
$`\mathrm{Skew}_n`$ is the space of complex skew-symmetric $`n\times n`$ matrices $`T=(t_{ij})`$. For even $`I\subseteq[n]`$ let
$`\psi_I(T)=\mathrm{Pf}(T_I)`$, with $`\psi_\varnothing=1`$ and $`\psi_{ij}=t_{ij}`$ for $`i\lt j`$.

$`G=G_n\subset\mathbb P^m\times\mathbb P^s`$ is the closure of the graph $`\Gamma=\{([1:T],[\psi(T)])\}`$. It is irreducible of dimension $`m`$.
The spinor variety $`S_+(2n)\subset\mathbb P^s`$ is the closure of the image of $`T\mapsto[\psi(T)]`$, that is, the image of $`G`$ under the second projection.
$`h_1,h_2`$ are the hyperplane classes of the two factors, and

```math
c_{n,k}=\int_{G}h_1^k h_2^{m-k},\qquad 0\le k\le m .
```

Remark on the statement of the problem. The problem writes $`[G]=\sum_k c_{n,k}h_1^kh_2^{m-k}`$. A class of $`G`$ has degree equal to its codimension $`s`$,
so this cannot be meant literally. The normalizations given there ($`c_{n,0}=\deg S_+(2n)`$, $`c_{n,m}=1`$, $`c_{4,\bullet}=2,2,2,2,2,2,1`$) fix the
meaning above.

$`\mathrm{CCdeg}(S_+(2n))`$ is the number of solutions $`(\lambda,T)`$ of $`(H\psi(T))_I=\lambda\psi_I(T)`$ for $`|I|\in\{0,2\}`$, with $`H`$ a generic
complex matrix of size $`2^{n-1}`$.

Notation: $`E_N(a)=\sum_{i=0}^N a^i/i!`$, $`(x)_+=\max(x,0)`$, and $`C_n=\prod_{k=1}^{n-1}1/k!`$. For a partition $`l=(l_1\ge\dots\ge l_r\ge0)`$ let
$`L(l)=(l_1,l_1,l_2,l_2,\dots,l_r,l_r)`$, followed by one $`0`$ if $`n`$ is odd. $`S_L`$ is the irreducible $`GL_n`$-module of highest weight $`L`$.

**Theorem 1 (graph ring).** Let $`V_{a,b}`$ be the part of the coordinate ring of $`G`$ of degree $`b`$ in the coordinates of $`\mathbb P^m`$ and degree $`a`$ in
those of $`\mathbb P^s`$. For all $`n\ge2`$ and all integers $`a,b\ge0`$

```math
V_{a,b}\cong\bigoplus_{l:\ \sum_i(l_i-a)_+\le b}S_{L(l)} .
```

**Theorem 2 (all bidegrees).** For all $`n\ge2`$

```math
F_n(a):=\sum_{k=0}^m c_{n,k}\frac{a^{m-k}}{(m-k)!}
 =C_n\,\mathrm{Pf}\Big[(k-j)\,(j+k-1+2e)!\,E_{j+k+2e}(a)\Big]_{0\le j,k\le 2r-1}.
```

(The diagonal entries are $`0`$.) So $`c_{n,k}=(m-k)!\,[a^{m-k}]F_n(a)`$, computable in time polynomial in $`n`$.

**Corollary 3 (explicit finite sum).** Let $`\pi`$ run over the perfect matchings $`\{(j_1,k_1),\dots,(j_r,k_r)\}`$, $`j_t\lt k_t`$, of $`\{0,\dots,2r-1\}`$, with
the usual sign. Then

```math
c_{n,k}=C_n\sum_\pi\mathrm{sgn}(\pi)\prod_{t=1}^r(k_t-j_t)(j_t+k_t-1+2e)!\ \sum_{\substack{0\le i_t\le j_t+k_t+2e\\ i_1+\dots+i_r=m-k}}\frac{(m-k)!}{i_1!\cdots i_r!}.
```

**Theorem 4 (CC degree).** For all $`n\ge2`$, all solutions of the CC equations with generic $`H`$ are simple, and

```math
\mathrm{CCdeg}(S_+(2n))=\sum_{k=0}^mc_{n,k}=\int_0^\infty e^{-a}F_n(a)\,da .
```

Hence it equals the sum in Corollary 3 with the condition $`i_1+\dots+i_r=m-k`$ dropped and $`(m-k)!`$ replaced by $`(i_1+\dots+i_r)!`$.

**Theorem 5 (plateau).** For $`n\ge4`$, $`c_{n,0}=c_{n,1}=\dots=c_{n,5}=\deg S_+(2n)`$.

Examples. $`F_4=2E_1E_5-2E_2E_4+E_3^2`$ and $`F_5=5E_3E_7-10E_4E_6+6E_5^2`$. They give $`c_{4,\bullet}=2,2,2,2,2,2,1`$ (sum 13) and
$`c_{5,\bullet}=12,12,12,12,12,12,11,8,4,2,1`$ (sum 98).

What is standard and what is new is stated in Section 7.

## 1. Proof of Theorem 1

**1.1 Reduction to functions of $`T`$.** Let $`x_0`$ and $`y_\varnothing`$ be the coordinates that equal $`1`$ on $`\Gamma`$. $`G`$ is irreducible and
$`x_0^by_\varnothing^a`$ does not vanish on the dense subset $`\Gamma`$. So dividing by $`x_0^by_\varnothing^a`$ and restricting to $`\Gamma\cong\mathrm{Skew}_n`$ is
injective on the $`(b,a)`$ part of the coordinate ring. The image is

```math
V_{a,b}=W_a\cdot P_{\le b},
```

where $`W_a`$ is the span of all products of $`a`$ functions $`\psi_I`$ (the constant $`1=\psi_\varnothing`$ is allowed), and $`P_{\le b}`$ is the space of
polynomials of degree $`\le b`$ in the $`t_{ij}`$.

**1.2 The group action.** $`GL_n`$ acts on $`\mathbb C[\mathrm{Skew}_n]`$ by $`(g\cdot f)(T)=f(g^TTg)`$. This is a left action. The map
$`v_1\wedge\dots\wedge v_{2i}\mapsto\mathrm{Pf}(v_p^TTv_q)_{p,q}`$ is well defined and linear on $`\Lambda^{2i}\mathbb C^n`$, because it is the evaluation of
$`\omega_T^{\wedge i}/i!`$ for the 2-form $`\omega_T(v,w)=v^TTw`$. It is equivariant and not zero, and $`\Lambda^{2i}\mathbb C^n`$ is irreducible, so it is an
isomorphism onto the span of the $`\psi_I`$ with $`|I|=2i`$. For $`i=1`$ this gives $`\langle t_{ij}\rangle\cong\Lambda^2\mathbb C^n`$. So $`W_a`$, $`P_{\le b}`$
and $`V_{a,b}`$ are $`GL_n`$-stable, and all modules that occur are direct sums of polynomial irreducible modules.

**1.3 Lemma.** $`\mathbb C[\mathrm{Skew}_n]=\bigoplus_lS_{L(l)}`$ over all partitions $`l`$ with at most $`r`$ parts, each once. The summand $`S_{L(l)}`$ consists of
polynomials of degree $`\sum l_i`$. Its highest weight vector is $`f_l=\prod_{i=1}^rp_i^{l_i-l_{i+1}}`$, where $`p_i=\mathrm{Pf}(T_{[2i]})`$ and $`l_{r+1}=0`$.

*Proof.* Let $`U`$ be the group of upper unitriangular matrices. By 1.2, $`p_i`$ is the image of $`e_1\wedge\dots\wedge e_{2i}`$. So it is $`U`$-invariant of weight
$`\varepsilon_1+\dots+\varepsilon_{2i}`$. Hence $`f_l`$ is a highest weight vector of weight $`L(l)`$. Its degree is $`\sum_ii(l_i-l_{i+1})=\sum_il_i`$.
Conversely let $`f\ne0`$ be a highest weight vector of weight $`\mu`$. Let 
```math
J=\begin{pmatrix}0&1\\-1&0\end{pmatrix}
```
 and let $`D(x)`$ be the block diagonal
matrix with blocks $`x_1J,\dots,x_rJ`$, and a last block $`(0)`$ if $`n`$ is odd. If all $`p_i(T)\ne0`$, block elimination with the leading $`2\times2`$ blocks
(adding multiples of columns to later columns, and the same for rows) gives $`g\in U`$ with $`g^TTg=D(x)`$, where $`x_i=p_i(T)/p_{i-1}(T)\neq0`$ and $`p_0=1`$. For
odd $`n`$ the last Schur complement is a skew $`1\times1`$ matrix, so it is $`0`$. So $`f`$ is determined by $`\varphi(x)=f(D(x))`$ on $`(\mathbb C^*)^r`$. For the
diagonal matrix $`z`$ we have $`z^TD(x)z=D(z_1z_2x_1,z_3z_4x_2,\dots)`$, so $`\varphi(z_1z_2x_1,z_3z_4x_2,\dots)=z^\mu\varphi(x)`$. Therefore $`\varphi`$ is a
nonzero constant times a monomial $`x_1^{l_1}\cdots x_r^{l_r}`$, and $`\mu=L(l)`$. $`\varphi`$ is a polynomial, so $`l_i\ge0`$, and $`\mu`$ is dominant, so
$`l_1\ge\dots\ge l_r`$. Since $`\varphi(x)`$ and $`f_l(D(x))=\prod x_i^{l_i}`$ are proportional, $`f`$ is a multiple of $`f_l`$. $`\square`$

By the lemma, a $`GL_n`$-stable subspace of $`\mathbb C[\mathrm{Skew}_n]`$ is the sum of the $`S_{L(l)}`$ that it contains, and it contains $`S_{L(l)}`$ if and only if
it contains $`f_l`$.

**1.4 All listed summands occur.** Let $`\sum_i(l_i-a)_+\le b`$. Put $`h_j=\#\{i:l_i\ge j\}`$ for $`1\le j\le l_1`$. Exactly $`l_i-l_{i+1}`$ of the $`h_j`$ equal $`i`$,
so $`f_l=\prod_{j=1}^{l_1}p_{h_j}`$. The product over $`j\le\min(a,l_1)`$, filled up with factors $`1`$, lies in $`W_a`$. The product over $`j\gt a`$ is a polynomial
of degree $`\sum_{j\gt a}h_j=\sum_i(l_i-a)_+\le b`$. So $`f_l\in W_aP_{\le b}=V_{a,b}`$.

**1.5 No other summand occurs.** We use the bialternant form of characters. For $`\alpha\in\mathbb Z_{\ge0}^n`$ let
$`a_\alpha=\sum_{\sigma\in S_n}\mathrm{sgn}(\sigma)\,x_{\sigma(1)}^{\alpha_1}\cdots x_{\sigma(n)}^{\alpha_n}`$ and $`\delta=(n-1,\dots,1,0)`$. The character of
$`S_\lambda`$ is the Schur polynomial $`s_\lambda=a_{\lambda+\delta}/a_\delta`$, and a polynomial module is determined up to isomorphism by its character
(the Weyl character formula for $`GL_n`$, see the article on Schur polynomials in sources.md). All modules here are completely reducible.

(i) *Bound on $`W_a`$.* $`W_a`$ is the image of a direct sum of tensor products $`\Lambda^{k_1}\mathbb C^n\otimes\dots\otimes\Lambda^{k_a}\mathbb C^n`$ under
multiplication (by 1.2). Every weight of $`\Lambda^k\mathbb C^n`$ is a vector with entries in $`\{0,1\}`$. So every weight of such a tensor product, and of its
quotient $`W_a`$, has all entries at most $`a`$. The highest weight $`M`$ of a summand $`S_M\subseteq W_a`$ is a weight of $`W_a`$, so $`M_1\le a`$. By Lemma 1.3,
$`M=L(\mu)`$ with $`\mu_1\le a`$.

(ii) *Containment.* If $`S_\lambda`$ is a summand of $`S_\mu\otimes(\mathbb C^n)^{\otimes j}`$, then $`\mu_i\le\lambda_i`$ for all $`i`$. For $`j=1`$: since
$`x_1+\dots+x_n=x_{\sigma(1)}+\dots+x_{\sigma(n)}`$ for every $`\sigma`$, we get $`(x_1+\dots+x_n)a_{\mu+\delta}=\sum_ia_{\mu+\delta+\varepsilon_i}`$. If $`\mu+\varepsilon_i`$
is not a partition, then $`\mu_{i-1}=\mu_i`$, the exponent vector $`\mu+\delta+\varepsilon_i`$ has two equal entries, and $`a_{\mu+\delta+\varepsilon_i}=0`$. So
the character of $`S_\mu\otimes\mathbb C^n`$ is $`\sum s_{\mu+\varepsilon_i}`$ over the $`i`$ with $`\mu+\varepsilon_i`$ a partition, and every summand contains $`\mu`$.
Induction on $`j`$ gives the claim.

(iii) Let $`P_j`$ be the space of forms of degree $`j\le b`$. It is isomorphic to $`\mathrm{Sym}^j(\Lambda^2\mathbb C^n)`$, a summand of
$`(\mathbb C^n)^{\otimes 2j}`$. A summand $`S_{L(l)}`$ of $`S_{L(\mu)}\cdot P_j`$ is a quotient, hence a summand, of $`S_{L(\mu)}\otimes P_j`$, and so of
$`S_{L(\mu)}\otimes(\mathbb C^n)^{\otimes2j}`$. By (ii), $`L(\mu)\subseteq L(l)`$, so $`\mu_i\le l_i`$. Comparing polynomial degrees
gives $`\sum l_i-\sum\mu_i=j`$. Since $`\mu_i\le\min(a,l_i)`$,

```math
\sum_i(l_i-a)_+\le\sum_i(l_i-\mu_i)=j\le b .\qquad\square
```

## 2. From dimensions to an integral

**2.1 Hilbert polynomial.** By 1.1, $`\dim V_{a,b}`$ is the dimension of the part of bidegree $`(b,a)`$ of the bihomogeneous coordinate ring $`R`$ of $`G`$.
For all large $`a`$ and $`b`$ this equals the bigraded Hilbert polynomial of $`R`$. Its part of degree $`m=\dim G`$ is
$`\sum_ie_i\,b^ia^{m-i}/(i!\,(m-i)!)`$, where the mixed multiplicities $`e_i`$ are the coefficients of the class of $`G`$, that is,
$`e_i=\int_Gh_1^ih_2^{m-i}`$. For graphs of rational maps this is stated by Huh (arXiv:1008.4749, Section 2, Remark 4), and for general multigraded
rings by Cid-Ruiz (arXiv:2001.00547, Introduction and Definition 5.2). So the part of degree $`m`$ is

```math
\frac1{m!}\int_G(bh_1+ah_2)^m=\sum_{k=0}^mc_{n,k}\frac{b^ka^{m-k}}{k!\,(m-k)!}=:Q(a,b).
```

**2.2 Weyl dimensions.** With $`L=L(l)`$, $`\dim S_L=\prod_{i\lt j}\frac{L_i-L_j+j-i}{j-i}`$, and $`\prod_{i\lt j}(j-i)=\prod_{k=1}^{n-1}k!=1/C_n`$. The factor for two
equal entries $`(l_i,l_i)`$ is $`1`$. Two different pairs $`i\lt j`$ give four factors $`l_i-l_j+O(1)`$. For odd $`n`$ the last entry $`0`$ gives two factors
$`l_i+O(1)`$ for each $`i`$. So, for $`l=ux`$ with $`u\to\infty`$ and $`x`$ in a bounded set,

```math
\dim S_{L(l)}=u^{m-r}\big(C_nD(x)+O(1/u)\big)\ \text{uniformly},\qquad D(x)=\prod_{i\lt j}(x_i-x_j)^4\prod_ix_i^{2e},
```

since $`\deg D=2r(r-1)+2er=m-r`$.

**2.3 Lemma.** For all real $`a,b\ge0`$

```math
Q(a,b)=C_n\int_{K(a,b)}D(x)\,dx,\quad K(a,b)=\{x_1\ge\dots\ge x_r\ge0,\ \textstyle\sum_i(x_i-a)_+\le b\}.
```

*Proof.* Let $`a,b`$ be positive integers and $`u\to\infty`$ through the integers. By 2.1, $`\dim V_{ua,ub}/u^m\to Q(a,b)`$. By Theorem 1,
$`\dim V_{ua,ub}=\sum\dim S_{L(l)}`$ over the integer points $`l`$ of $`K(ua,ub)=u\,K(a,b)`$. $`K(a,b)`$ is convex and bounded, since $`x_i\le a+b`$. So 2.2 makes
$`\dim V_{ua,ub}/u^m`$ a Riemann sum with limit the right side. Both sides are homogeneous of degree $`m`$ in $`(a,b)`$, so equality holds for positive rational
$`(a,b)`$. Let $`I(a,b)`$ be the right side. $`D\ge0`$ and $`K(a,b)\subseteq K(a',b')`$ for $`a\le a'`$, $`b\le b'`$, so $`I`$ is nondecreasing in each
variable. For real $`a,b\gt 0`$ choose positive rationals $`a_1\lt a\lt a_2`$, $`b_1\lt b\lt b_2`$. Then $`Q(a_1,b_1)=I(a_1,b_1)\le I(a,b)\le I(a_2,b_2)=Q(a_2,b_2)`$. $`Q`$ is a
polynomial, so letting $`a_1,a_2\to a`$ and $`b_1,b_2\to b`$ gives $`I(a,b)=Q(a,b)`$. This holds for all real $`a,b\gt 0`$, which is all that 2.4 uses. $`\square`$

**2.4 Laplace transform in $`b`$.** $`\int_0^\infty e^{-b}b^k/k!\,db=1`$, so $`\int_0^\infty e^{-b}Q(a,b)\,db=F_n(a)`$. By Lemma 2.3, Fubini for nonnegative
functions, and $`\int_\sigma^\infty e^{-b}db=e^{-\sigma}`$,

```math
F_n(a)=C_n\int_{x_1\ge\dots\ge x_r\ge0}D(x)\prod_{i=1}^rw_a(x_i)\,dx,\qquad w_a(x)=e^{-(x-a)_+}.\tag{1}
```

This holds for $`a\gt 0`$ (the set $`b=0`$ has measure zero). Both sides of (1) are continuous in $`a\ge0`$, since $`F_n`$ is a polynomial and the right side equals the Pfaffian of Section 3, whose entries are polynomials in $`a`$. So (1) also holds at $`a=0`$.

## 3. Proof of Theorem 2

**3.1 Moments.** For integers $`q\ge0`$, substitute $`x=a+y`$ in the second integral:

```math
M_q:=\int_0^\infty x^qw_a(x)dx=\frac{a^{q+1}}{q+1}+\int_0^\infty(a+y)^qe^{-y}dy=\frac{a^{q+1}}{q+1}+\sum_{i=0}^q\frac{q!}{i!}a^i=q!\,E_{q+1}(a).
```

**3.2 Confluent Vandermonde determinant.** Let $`v(x)=(1,x,\dots,x^{2r-1})`$ and let $`v'`$ be its derivative. The determinant with rows
$`v(x_1),v'(x_1),\dots,v(x_r),v'(x_r)`$ equals $`\prod_{i\lt j}(x_j-x_i)^4`$. To see this, take the Vandermonde determinant with rows
$`v(x_1),v(y_1),\dots,v(x_r),v(y_r)`$. It is the product of all differences (later node minus earlier node). Divide by $`\prod(y_i-x_i)`$ and let $`y_i\to x_i`$.

**3.3 De Bruijn's integration formula in this case.** Let $`\Omega=\int_0^\infty x^{2e}w_a(x)\,v(x)\wedge v'(x)\,dx\in\Lambda^2\mathbb C^{2r}`$. Its coefficient at
$`e_j\wedge e_k`$, $`j\lt k`$, is

```math
A_{jk}=\int_0^\infty x^{2e}w_a(x)\,(x^j\,k\,x^{k-1}-j\,x^{j-1}x^k)\,dx=(k-j)M_{j+k-1+2e}=(k-j)(j+k-1+2e)!\,E_{j+k+2e}(a).
```

By definition of the Pfaffian $`\Omega^{\wedge r}=r!\,\mathrm{Pf}(A)\,e_0\wedge\dots\wedge e_{2r-1}`$. On the other hand, expanding the product of integrals and using 3.2,

```math
\Omega^{\wedge r}=\int_{[0,\infty)^r}\prod_ix_i^{2e}w_a(x_i)\prod_{i\lt j}(x_j-x_i)^4dx\ e_0\wedge\dots\wedge e_{2r-1}.
```

The integrand is symmetric, so this integral is $`r!`$ times the integral over $`x_1\ge\dots\ge x_r\ge0`$. Hence the integral in (1) is $`\mathrm{Pf}(A)`$, and
Theorem 2 follows.

**3.4 Complexity.** $`F_n`$ has degree at most $`m`$. Evaluate the Pfaffian (size $`2r\le n`$) by elimination over $`\mathbb Q`$ at $`a=0,\dots,m`$ and interpolate. All
numbers have bit length polynomial in $`n`$, so all $`c_{n,k}`$ are found in time polynomial in $`n`$.

**3.5 Corollary 3** is the expansion of the Pfaffian over perfect matchings, followed by
$`(m-k)!\,[a^{m-k}]\prod_tE_{N_t}(a)=\sum(m-k)!/(i_1!\cdots i_r!)`$ over $`0\le i_t\le N_t`$ with $`\sum i_t=m-k`$. $`\square`$

## 4. Proof of Theorem 4

Only the rows of $`H`$ with $`|I|\in\{0,2\}`$ enter. They form a generic $`(m+1)\times(s+1)`$ matrix $`H_*`$. Let $`\mathcal Q`$ be the quotient of the trivial bundle
$`\mathbb C^{m+1}`$ on $`\mathbb P^m`$ by the tautological line bundle $`\mathcal O(-h_1)`$, and let $`B=\mathcal Q\otimes\mathcal O(h_2)`$ on $`G`$, of rank $`m`$.
Each matrix $`H_*`$ gives a section $`\sigma_H`$ of $`B`$, with value $`H_*y\bmod\xi`$ at $`([\xi],[y])`$. These sections generate $`B`$, since $`y\ne0`$ and so $`H_*y`$
takes every value.

Let $`\rho:\tilde G\to G`$ be a resolution of singularities that is an isomorphism over the smooth locus. $`\Gamma`$ is open in $`G`$ and smooth, being a
graph over $`\mathbb C^m`$. The sections $`\rho^*\sigma_H`$ generate $`\rho^*B`$ on the smooth projective variety $`\tilde G`$ of dimension $`m=\mathrm{rank}\,B`$.
By the Bertini type theorem of Friedland and Ottaviani (arXiv:1210.8316, Theorem 4, part 3), for generic $`H_*`$ the zero set of $`\rho^*\sigma_H`$ consists
of exactly $`\int_{\tilde G}c_m(\rho^*B)`$ simple points.

None of these points lies over $`G\setminus\Gamma`$. Indeed $`R=\rho^{-1}(G\setminus\Gamma)`$ has dimension at most $`m-1`$. For a fixed point of $`R`$ the condition
$`\sigma_H=0`$ is $`m`$ independent linear conditions on $`H_*`$. So the pairs (point of $`R`$, $`H_*`$) with $`\sigma_H=0`$ form a set of dimension less than that of the
space of matrices, and a generic $`H_*`$ is not in its image.

On $`\Gamma`$ take $`\xi=(1,t_{ij})`$ and $`y=\psi(T)`$. Then $`\sigma_H=0`$ means $`(H\psi)_I=\lambda\psi_I`$ for $`|I|\in\{0,2\}`$, with $`\lambda=(H\psi)_\varnothing`$. The map
$`z\mapsto(z_{ij}-t_{ij}z_\varnothing)`$ trivializes $`\mathcal Q`$ there, and it turns $`\sigma_H`$ into the $`m`$ equations obtained by eliminating $`\lambda`$. So
the solutions of the CC equations are the zeros of $`\sigma_H`$, with the same multiplicities, and all are simple.

Finally $`c(\mathcal Q)=1/(1-h_1)`$, so $`c_i(\mathcal Q)=h_1^i`$, and for a rank $`m`$ bundle twisted by a line bundle
$`c_m(B)=\sum_{i=0}^mc_i(\mathcal Q)h_2^{m-i}=\sum_ih_1^ih_2^{m-i}`$. As $`\rho`$ is birational, the number of solutions is $`\sum_ic_{n,i}`$. The integral form
follows from $`\int_0^\infty e^{-a}a^j/j!\,da=1`$. $`\square`$

That $`\mathrm{CCdeg}`$ is the total degree of the graph is already known (arXiv:2505.17276, Theorem 28). The argument is included to cover
generic complex $`H`$ directly and to show that all solutions are simple. That paper writes the source of the map as $`\mathbb P^{\binom n2-1}`$. We
follow the problem statement, with source $`\mathbb P^m`$ and points $`[1:T]`$, and the argument above proves Theorem 4 directly in this setting.

## 5. Proof of Theorem 5

Let $`n\ge4`$ and $`Z=\{y\in S_+(2n):y_\varnothing=0,\ y_{ij}=0\text{ for all }i\lt j\}`$.

**5.1 Lemma.** $`\dim Z\le m-6`$.

*Proof.* We first prove three facts.

(a) *The chart.* $`S_+(2n)\cap\{y_\varnothing\ne0\}`$ is the image of $`T\mapsto[\psi(T)]`$. In the affine chart $`y_\varnothing=1`$ the image is the graph of the
polynomial map $`(y_{ij})\mapsto(\mathrm{Pf}(T_I))_{|I|\ge4}`$ with $`T=(y_{ij})`$. A graph of a polynomial map is closed, so it equals its closure in the chart.

(b) *Reflections.* Identify $`\mathbb C^{s+1}`$ with the even part of $`\Lambda\mathbb C^n`$, with basis $`e_I=e_{i_1}\wedge\dots\wedge e_{i_k}`$ for $`i_1\lt \dots\lt i_k`$.
For $`\omega_T=\sum_{i\lt j}t_{ij}e_i\wedge e_j`$ the coefficient of $`e_I`$ in $`\exp(\omega_T)=\sum_k\omega_T^{\wedge k}/k!`$ is $`\mathrm{Pf}(T_I)`$ (this is the
expansion of the Pfaffian used in 1.2). So $`\psi(T)=\exp(\omega_T)`$. On $`\Lambda\mathbb C^n`$ let $`v\wedge`$ (for $`v\in\mathbb C^n`$) and $`\iota_\alpha`$ (for
$`\alpha\in(\mathbb C^n)^*`$) act as usual, and let $`W=\mathbb C^n\oplus(\mathbb C^n)^*`$ act by $`v+\alpha\mapsto v\wedge+\iota_\alpha`$. Then
$`xy+yx=2B(x,y)`$ for $`x,y\in W`$, with $`B(v+\alpha,w+\beta)=\frac12(\alpha(w)+\beta(v))`$. Call $`\phi\ne0`$ *pure* if it is killed by an $`n`$-dimensional
subspace $`L\subseteq W`$ with $`B|_L=0`$.
- $`\exp(\omega_T)`$ is pure. Since $`\iota_\alpha`$ is a derivation and $`\omega_T`$ is even, $`\iota_\alpha\exp(\omega_T)=(\iota_\alpha\omega_T)\wedge\exp(\omega_T)`$. So
  $`L_T=\{x_\alpha\}`$ with $`x_\alpha=\iota_\alpha-(\iota_\alpha\omega_T)\wedge`$ kills it. It has dimension $`n`$, and
  $`2B(x_\alpha,x_\beta)=-\beta(\iota_\alpha\omega_T)-\alpha(\iota_\beta\omega_T)=-\iota_\beta\iota_\alpha\omega_T-\iota_\alpha\iota_\beta\omega_T=0`$.
- A pure even $`\phi`$ with $`\phi_\varnothing\ne0`$ equals $`\phi_\varnothing\exp(\omega_S)`$ for a skew $`S`$. If $`v\wedge\in L`$ with $`v\ne0`$, then
  $`v\wedge\phi`$ has the degree-one part $`\phi_\varnothing v\ne0`$, a contradiction. So $`L\cap\mathbb C^n=0`$, the projection $`L\to(\mathbb C^n)^*`$ is
  bijective, and $`L=\{\iota_\alpha+A(\alpha)\wedge\}`$ for a linear $`A`$. $`B|_L=0`$ means $`\alpha(A\beta)+\beta(A\alpha)=0`$, so $`A(\alpha)=-\iota_\alpha\omega_S`$ for a
  2-form $`\omega_S`$. Put $`\chi=\exp(-\omega_S)\wedge\phi`$. Then
  $`\iota_\alpha\chi=-(\iota_\alpha\omega_S)\wedge\chi+\exp(-\omega_S)\wedge(\iota_\alpha\omega_S)\wedge\phi=0`$ for all $`\alpha`$, so $`\chi\in\Lambda^0`$, and
  $`\chi=\phi_\varnothing`$.
- Let $`u_i=e_i\wedge+\iota_{e_i^*}\in W`$. Then $`u_i^2=B(u_i,u_i)=1`$ and $`u_ixu_i=(2B(u_i,x)-xu_i)u_i=2B(u_i,x)u_i-x`$. So $`x\mapsto u_ixu_i`$ maps $`W`$ to
  $`W`$ and preserves $`B`$. If $`L`$ kills $`\phi`$, then $`u_iLu_i`$ kills $`u_i\phi`$. So $`u_i`$ maps pure vectors to pure vectors. Also $`u_ie_I=\pm e_{I\triangle\{i\}}`$.
  For an even set $`J`$ let $`g_J=\prod_{i\in J}u_i`$. It maps even forms to even forms, pure to pure, and $`e_I`$ to $`\pm e_{I\triangle J}`$. Since
  $`u_iu_j=-u_ju_i`$ for $`i\ne j`$, $`g_J^{-1}=\pm g_J`$.

(c) *$`g_J`$ preserves $`S_+(2n)`$.* $`S_+(2n)`$ is irreducible, as the closure of the image of an irreducible variety. The set $`U`$ of points
$`[\exp(\omega_T)]`$ with $`\mathrm{Pf}(T_J)\ne0`$ is dense in $`S_+(2n)`$. For $`y\in U`$ the vector $`g_Jy`$ is even, pure, and has coordinate
$`\pm\mathrm{Pf}(T_J)\ne0`$ at $`\varnothing`$. By (b) it is a point $`[\exp(\omega_S)]`$ of the image. So $`g_J(U)\subseteq S_+(2n)`$, and since $`g_J`$ is a linear
automorphism of $`\mathbb P^s`$, $`g_J(S_+(2n))\subseteq\overline{g_J(U)}\subseteq S_+(2n)`$.

(d) *Rank of skew matrices.* The rank of a skew matrix $`S`$ is the largest size of a nonsingular principal submatrix. Let $`\rho`$ be the rank and $`R`$ a
set of $`\rho`$ independent rows. By skewness the columns with index in $`R`$ span the column space, so $`S=S_{\cdot,R}Y`$ for a $`\rho\times N`$ matrix $`Y`$. Then
$`S_{R,\cdot}=S_{R,R}Y`$ has rank $`\rho`$, so $`S_{R,R}`$ is nonsingular. No submatrix has rank above $`\rho`$. Since $`\det=\mathrm{Pf}^2`$, a principal submatrix is
nonsingular exactly when its Pfaffian is nonzero.

(e) *Dimension.* Skew $`N\times N`$ matrices of rank at most $`2q`$ form a variety of dimension at most $`2q(N-2q)+q(2q-1)=q(2N-2q-1)`$. Indeed each such matrix,
seen as an element of $`\Lambda^2\mathbb C^N`$, lies in $`\Lambda^2U`$ for a subspace $`U`$ of dimension $`2q`$ that contains its column space. So the set is the
image of the vector bundle with fibre $`\Lambda^2U`$ over the Grassmannian of such $`U`$, which has dimension $`2q(N-2q)+\binom{2q}2`$.

Let $`z\in Z`$ and choose $`J`$ with $`z_J\ne0`$. By (c), $`z'=g_Jz\in S_+(2n)`$, and $`z'_\varnothing=\pm z_J\ne0`$. By (a), $`z'=[\psi(S)]`$ for a skew matrix $`S`$, and $`z=g_J^{-1}z'`$ has $`z_I=\pm\mathrm{Pf}(S_{I\triangle J})`$. Now $`z_\varnothing=0`$ gives $`\mathrm{Pf}(S_J)=0`$,
and $`z_{ij}=0`$ for $`i,j\in J`$ gives $`\mathrm{Pf}(S_{J\setminus\{i,j\}})=0`$. So no principal submatrix of $`S_J`$ of size $`|J|`$ or $`|J|-2`$ is nonsingular, and by (d) $`\mathrm{rank}\,S_J\le|J|-4`$. In particular $`|J|\ge4`$. By (e), skew matrices of size $`N`$ and rank at most $`2q`$ form a variety of dimension at most $`q(2N-2q-1)`$. For
$`N=|J|=2p`$ and $`q=p-2`$ this is $`(p-2)(2p+3)=\binom{2p}2-6`$. The part of $`Z`$ with $`z_J\ne0`$ lies in the image under $`S\mapsto g_J^{-1}[\psi(S)]`$ of $`\{S:\mathrm{rank}\,S_J\le|J|-4\}`$, which has dimension at most $`(m-\binom{2p}2)+\binom{2p}2-6=m-6`$. There are finitely many $`J`$.
$`\square`$

**5.2 Conclusion.** Let $`\pi_2:G\to S_+(2n)`$ be the second projection. Outside $`Z`$ the forms $`(y_\varnothing,y_{ij})`$ define a morphism
$`S_+(2n)\setminus Z\to\mathbb P^m`$ inverse to $`\pi_2`$ on $`\Gamma`$. So $`\pi_2`$ is an isomorphism over $`S_+(2n)\setminus Z`$, and there the line bundles of $`h_1`$ and $`h_2`$
agree. Let $`0\le k\le5`$ and let $`Y`$ be the intersection of $`S_+(2n)`$ with $`m-k`$ general hyperplanes. Then $`Y\cap Z=\varnothing`$, since
$`\dim Z\le m-6\lt m-k`$. The class $`h_2`$ is base point free on $`G`$, so $`h_2^{m-k}\cap[G]`$ is represented by $`\pi_2^{-1}(Y)\cong Y`$. On it $`h_1=h_2`$. Hence
$`c_{n,k}=\int_Yh_1^k=\int_Yh_2^k=\deg S_+(2n)=c_{n,0}`$. $`\square`$

The bound 5 cannot be raised for $`4\le n\le12`$, where the exact values have $`c_{n,6}\lt c_{n,0}`$.

## 6. Checks

`verify.py` has checks that do not use the proof. They are finite evidence, not part of the proof.
Ranks of $`V_{a,b}`$ at random points modulo a prime agree with Theorem 1 in 14 cases. The integral (1) was expanded into monomials without a Pfaffian for $`n\le8`$. Points of
random linear sections of the graph were counted modulo a prime and give all $`c_{n,k}`$ for $`n=3,4,5`$ and $`c_{6,k}`$ for $`8\le k\le15`$
(including $`c_{6,8}=164`$). An earlier separate run of the same count is kept in `runs/point_count_n6_k8.log`. The first line of CLAIM 2 and
CLAIM 5 only evaluate the formula, and the line on `bidegrees.json` is a consistency test of the stored table. The CC equations for $`n=4`$ were
solved by elimination and have 13 distinct solutions. The totals for $`n=4,\dots,7`$ are the published 13, 98, 2572, 318118.

## 7. What is known and what is new

Known before:
- $`\mathrm{CCdeg}(S_+(2n))`$ is the total degree of the graph, and the four numerical values (arXiv:2505.17276, Theorem 28 and Table 2). The question of a formula is
  left open there at the end of Section 6.
- The analogue of Theorem 1 for ordinary Grassmannians (Feigin and Makhlin, arXiv:2610.40891, Theorem A and Corollary 3.4).
- The analogue of Theorem 2 for the map to all minors of a matrix. The repository github.com/CXY-one/cc-truncation-geometry (public by 15 December 2026, the GitHub API gives created_at 2026-12-15T05:07:20Z,
  file docs/SPIN_ADAPTED.md, Section 5, formula (4)) derives a factorial determinant with the same truncated exponentials $`E_j`$ by the same route: Hilbert function,
  volume, Laplace transform, Andreief's identity. This is the closest earlier result. It treats minors of a general matrix and does not mention Pfaffians or spinor varieties.
- The integrand $`\prod(z_i-z_j)^4\prod z_i^{2e}`$ with the same constant, for the ideal of Pfaffians of one fixed size
  (Jeffries, Montano, Varbaro, arXiv:1308.0582, Theorem 6.3).
- Degrees on spherical varieties as polytope integrals in general (Brion, Kazarnovskii, see arXiv:1911.00118, Section 6).
- Lemma 1.3, the facts on characters in 1.5, the facts on pure spinors in 5.1 (proved there in full), and de Bruijn's formula are classical.

New, as far as our searches show: Theorem 1 for the graph of all sub-Pfaffians, the formula for every $`c_{n,k}`$ and for $`\mathrm{CCdeg}(S_+(2n))`$ for all $`n`$
(Theorem 2, Corollary 3, Theorem 4), and the plateau (Theorem 5).

Not addressed: the flag variety, which is the other half of the open question in arXiv:2505.17276, and a product formula without a sum or a Pfaffian.
