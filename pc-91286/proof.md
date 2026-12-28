# The logarithmic transmission bound on material changes is not approached

## 1. Statement

Let $`\rho\gt 0`$, $`\rho\ne1`$. Choose an infinite sequence $`a_i\in\{1,\rho\}`$. As in the question,

```math
M_a=\begin{pmatrix}\cos\theta&a^{-1}\sin\theta\\-a\sin\theta&\cos\theta\end{pmatrix},\quad P_N=M_{a_N}\cdots M_{a_1},\quad T_N=\frac{4}{2+\|P_N\|_F^2},\quad G_N=\frac12\int_0^\pi T_N(\theta)\cos(\theta/2)\,d\theta,
```

and $`J_N`$ is the number of unequal adjacent pairs in $`1,a_1,\dots,a_N,1`$. The question is the case $`\rho=2`$. Logarithms are natural. Put

```math
\Gamma=\log\frac{(1+\rho)^2}{4\rho}\gt 0,\qquad \Lambda=\max(\rho,1/\rho)\gt 1,\qquad \ell=\log\Lambda\gt 0 .
```

For $`\rho=2`$ these are $`\Gamma=\log(9/8)`$ and $`\ell=\log2`$.

**Theorem 1.** If $`\sup_{N\ge1}NG_N\lt \infty`$, then

```math
\limsup_{N\to\infty}\frac{J_N}{\log N}\ \ge\ \frac1\Gamma+\frac1\ell .
```

For $`\rho=2`$ the right side is $`1/\log(9/8)+1/\log2`$, which lies in $`(9.932882,\,9.932883)`$, while $`1/\log(9/8)`$ lies in $`(8.490187,\,8.490188)`$. The bound does not depend on the value of $`\sup_N NG_N`$. So the infimum in the question is larger than $`1/\log(9/8)`$ by at least $`1/\log 2\gt 1.442695`$, and **the answer to the question is no**.

The proof uses one finite estimate, which may be of independent use.

**Theorem 2.** Take a finite sample with $`J\ge2`$ changes at positions $`0\le x_1\lt \dots\lt x_J`$ (the position is the number of cells already passed). Let $`1\le j_1\lt J`$, $`j_2=J-j_1`$, $`L=x_{j_1+1}-x_{j_1}`$ and

```math
m=\Gamma j_1+2\log2\,\frac{x_{j_1}-x_1}{L}.
```

Then the mean of $`T`$ over $`\theta\in(0,\pi)`$ satisfies

```math
\frac1\pi\int_0^\pi T\,d\theta\ \ge\ \frac{1}{2(m+1)}\min\bigl(e^{-m-1},\Lambda^{-j_2}\bigr).
```

**What is known and what is new.** The bounds $`G_N\ge(\pi/4)e^{-\Gamma J_N}`$ and $`1/\Gamma\le\inf`$ are from the proposal of this problem (issue #11453). The proposal also has a lower gap for each fixed bound on $`NG_N`$ that tends to zero as that bound grows. The density in Lemma 3 is the standard Schur function formula for a density on the circle (for example R. V. Bessonov, arXiv:2104.11196, section 2). The estimate in Lemma 4 at $`|w|=1`$ is equivalent in strength to the extremal majorant of $`\log|1-e(x)|`$ of Carneiro and Vaaler (arXiv:0809.4050, Theorem 1.5). A short direct proof is given here, so nothing is taken on trust. New are the use of these tools at a long run, Theorem 2, and Theorem 1.

## 2. Wave coordinates

$`E`$ is the mean over $`|z|=1`$ with respect to normalized arc length. Put $`z=e^{-2i\theta}`$. When $`\theta`$ runs through $`(0,\pi)`$, $`z`$ runs once around the circle, so $`E`$ is also the mean over $`\theta\in(0,\pi)`$.

Let 
```math
S_a=\begin{pmatrix}1&1\\ia&-ia\end{pmatrix}.
```
A direct multiplication gives $`M_aS_a=S_a\,\mathrm{diag}(e^{i\theta},e^{-i\theta})=e^{i\theta}S_a\,D(1)`$ with $`D(g)=\mathrm{diag}(1,z^g)`$. The change from material $`a`$ to $`a'`$ is 
```math
S_{a'}^{-1}S_a=\frac12\begin{pmatrix}1+q&1-q\\1-q&1+q\end{pmatrix}
```
 with $`q=a/a'`$. Its determinant is $`q`$. Divided by $`\sqrt q`$ it is

```math
B=g_0\begin{pmatrix}1&\sigma r\\\sigma r&1\end{pmatrix},\qquad r=\frac{|\rho-1|}{\rho+1}\in(0,1),\quad g_0=(1-r^2)^{-1/2},\quad \sigma=\pm1,
```

and $`\sigma`$ alternates from one change to the next, because $`q`$ alternates between $`1/\rho`$ and $`\rho`$. We have

```math
g_0^2=\frac{(1+\rho)^2}{4\rho}=e^{\Gamma},\qquad \|B\|^2=g_0^2(1+r)^2=\frac{1+r}{1-r}=\Lambda. \tag{1}
```

The sample $`1,a_1,\dots,a_N,1`$ starts and ends in material 1, so the number of changes is even and the product of the factors $`q`$ is 1. Hence $`S_1^{-1}P_NS_1`$ equals a phase times the product $`F`$ of the matrices $`B`$ and $`D(g)`$ in order. The matrix $`S_1/\sqrt2`$ is unitary, so $`\|P_N\|_F=\|F\|_F`$. The matrices $`B`$ and $`D(g)`$ belong to $`U(1,1)`$, the group of $`X`$ with $`X^*\mathrm{diag}(1,-1)X=\mathrm{diag}(1,-1)`$. This group is closed under products and adjoints. Its elements 
```math
\begin{pmatrix}a&b\\c&d\end{pmatrix}
```
 satisfy

```math
|a|^2-|c|^2=1,\quad |a|^2-|b|^2=1,\quad |d|=|a| . \tag{2}
```

So $`\|F\|_F^2=4|a|^2-2`$ and $`T_N=1/|a|^2`$. Cells before the first change and after the last one multiply $`a`$ by a number of modulus one and do not matter.

For any finite product of matrices $`B`$ (alternating signs) and $`D(g)`$, $`g\ge1`$, starting and ending with a $`B`$, define $`T=1/|a|^2`$ with $`a`$ the upper left entry. For an odd number of changes this is only notation.

**Lemma 1.** Let $`a,c`$ be the first column of a product with $`n\ge1`$ changes at positions $`y_1\lt \dots\lt y_n`$, and $`a,b`$ its first row. All three are polynomials in $`z`$. Moreover $`a(0)=g_0^n`$, $`\deg a\le y_n-y_1`$, $`a`$ has no zero in $`|z|\le1`$, and $`|c/a|\lt 1`$ and $`|b/a|\lt 1`$ in $`|z|\le1`$. Hence $`E\log T=-\Gamma n`$.

*Proof.* Column: for $`n=1`$, $`(a,c)=g_0(1,\sigma r)`$. Adding a run of $`g\ge1`$ cells and a change gives $`a'=g_0(a+\sigma rz^gc)`$ and $`c'=g_0(\sigma ra+z^gc)`$. By induction, with $`f=c/a`$ and $`|f|\lt 1`$ on the closed disk, $`a'=g_0a(1+\sigma rz^gf)`$ has no zero there, and $`c'/a'=(\sigma r+z^gf)/(1+\sigma rz^gf)`$ has modulus below 1, because the map $`u\mapsto(\sigma r+u)/(1+\sigma ru)`$ sends the open unit disk into itself. The value at 0 and the degree bound (for both $`a`$ and $`c`$) follow from the same recursion. Row: start from the last change and append the earlier runs and changes on the right, one at a time. When a run of $`g\ge1`$ cells and a change are appended on the right, the first row $`(a,b)`$ becomes $`g_0(a+\sigma rz^gb,\ \sigma ra+z^gb)`$, which is the same recursion. Finally $`\log|a|^2`$ is harmonic in a neighbourhood of the closed disk, so $`E\log|a|^2=\log|a(0)|^2=n\log g_0^2=\Gamma n`$. $`\square`$

**Lemma 2.** $`G_N\ge\frac\pi4\,E\,T_N\ge\frac\pi4e^{-\Gamma J_N}`$.

*Proof.* The polynomial $`a`$ has real coefficients, so $`T_N`$ takes equal values at $`z`$ and $`\bar z`$, that is, at $`\theta`$ and $`\pi-\theta`$. Averaging the integral over this reflection gives $`G_N=\frac14\int_0^\pi T_N\,(\cos(\theta/2)+\sin(\theta/2))\,d\theta`$. For $`\theta/2\in[0,\pi/2]`$ the bracket is at least 1, since its square is $`1+\sin\theta`$. This is the first inequality. The second is Jensen's inequality with $`E\log T_N=-\Gamma J_N`$ (for $`J_N=0`$ we have $`T_N=1`$). $`\square`$

## 3. Cutting at a run

Use the notation of Theorem 2. Let $`U`$ be the product of the first $`j_1`$ changes and the runs between them, and $`V`$ the product of the last $`j_2`$ changes and the runs between them. Then $`F=V\,D(L)\,U`$. Let $`(a,c)`$ be the first column of $`U`$, $`(\alpha,\beta)`$ the first row of $`V`$, $`T_U=1/|a|^2`$, $`T_V=1/|\alpha|^2`$ and $`h=z^L\dfrac{\beta}{\alpha}\dfrac ca`$.

**Lemma 3.** On $`|z|=1`$ put $`W=\dfrac{1-|h|^2}{|1+h|^2}`$. Then

1. $`T=\dfrac{W}{1/T_U+(1-T_V)/T_V}\ \ge\ \tfrac12W\min(T_U,T_V)`$.
2. $`W\gt 0`$, $`E\,W=1`$, and $`E(Wz^k)=0`$ for $`1\le|k|\le L-1`$.
3. $`T_V\ge\Lambda^{-j_2}`$ at every point of the circle.

*Proof.* The upper left entry of $`F`$ is $`\alpha a+\beta z^Lc=\alpha a(1+h)`$, so $`T=T_UT_V/|1+h|^2`$. By (2), $`|c/a|^2=1-T_U`$ and $`|\beta/\alpha|^2=1-T_V`$. Hence

```math
1-|h|^2=1-(1-T_U)(1-T_V)=T_V+(1-T_V)T_U .
```

Dividing $`T_UT_V`$ by this gives the equality in item 1. The denominator is at most $`1/T_U+1/T_V\le2/\min(T_U,T_V)`$.

By Lemma 1, $`h`$ is analytic in a neighbourhood of the closed disk, $`|h|\lt 1`$ on the closed disk, and $`h`$ has a zero of order at least $`L`$ at 0. So $`H=(1-h)/(1+h)`$ is analytic there and $`H=1+O(z^L)`$ at 0. On the circle $`W=\mathrm{Re}\,H`$. The Fourier coefficients of $`\mathrm{Re}\,H`$ are the real part of the Taylor coefficient at 0, and half of the Taylor coefficients (or their conjugates) at the other orders. This proves item 2.

Item 3: $`|\alpha|\le\|V\|\le\Lambda^{j_2/2}`$, because every $`D(g)`$ is unitary on the circle and every change has norm $`\Lambda^{1/2}`$ by (1). $`\square`$

By item 2, $`d\nu=W\,dE`$ is a probability measure on the circle. Write $`E_\nu`$ for its mean.

## 4. A logarithm under a measure without low modes

**Lemma 4.** Let $`L\ge1`$ and let $`\nu`$ be a probability measure on the circle with a bounded density and $`E_\nu z^k=0`$ for $`1\le|k|\le L-1`$. Then for $`|w|\lt 1`$

```math
E_\nu\log|1-wz|^2\ \le\ \frac2L\log(1+|w|^L)\ \le\ \frac{2\log2}{L}.
```

*Proof.* Let $`0\lt s\lt 1`$ and $`P_s(\zeta)=\dfrac{1-s^2}{|1-s\zeta|^2}=1+2\,\mathrm{Re}\sum_{k\ge1}s^k\zeta^k`$ for $`|\zeta|=1`$. Put $`\kappa_s=\dfrac{s^L}{(1+s^L)^2}`$ and

```math
m_s(\zeta)=P_s(\zeta)\bigl(1-\kappa_s|1+\zeta^L|^2\bigr)\le P_s(\zeta).
```

*$`m_s`$ is a trigonometric polynomial of degree at most $`L-1`$.* On the circle $`\zeta|1-s\zeta|^2=(1-s\zeta)(\zeta-s)`$ and $`|1+\zeta^L|^2=2+\zeta^L+\zeta^{-L}`$. So

```math
\zeta^{L-1}m_s(\zeta)=(1-s^2)\,\frac{Q(\zeta)}{(1-s\zeta)(\zeta-s)},\qquad Q(\zeta)=\zeta^L-\kappa_s(1+\zeta^L)^2 .
```

$`Q`$ is a polynomial of degree $`2L`$. At $`\zeta=s`$ and at $`\zeta=1/s`$ we have $`(1+\zeta^L)^2/\zeta^L=2+s^L+s^{-L}=1/\kappa_s`$, so $`Q=0`$. These are the two distinct simple zeros of the denominator. The quotient is a polynomial of degree $`2L-2`$, which is the assertion.

*Its mean is $`1-2s^L/(1+s^L)`$.* The mean of a trigonometric polynomial of degree at most $`L-1`$ equals its average over the $`L`$ points with $`\zeta^L=-1`$. At these points $`m_s=P_s`$. The average of $`\zeta^k`$ over them is $`0`$ if $`L\nmid k`$ and $`(-1)^n`$ if $`k=nL`$. So the average of $`P_s`$ is $`1+2\sum_{n\ge1}(-1)^ns^{nL}=1-2s^L/(1+s^L)`$.

*Conclusion.* The case $`w=0`$ is trivial. Otherwise write $`w=|w|e^{i\varphi}`$ and $`\zeta=e^{i\varphi}z`$. Integrating the series term by term (it converges uniformly, since $`|w|\lt 1`$) gives

```math
-\log|1-wz|^2=2\,\mathrm{Re}\sum_{k\ge1}\frac{w^kz^k}{k}=\int_0^1\bigl(P_{t|w|}(\zeta)-1\bigr)\frac{dt}{t}.
```

The integrand is bounded by $`2\sum_{k\ge1}|w|^k`$, so $`E_\nu`$ and the integral may be exchanged. The rotation by $`\varphi`$ keeps the vanishing modes, so $`E_\nu m_s(\zeta)`$ is the mean of $`m_s`$. With $`s=t|w|`$,

```math
E_\nu\log|1-wz|^2\le\int_0^1\frac{2(t|w|)^L}{1+(t|w|)^L}\frac{dt}{t}=\frac2L\log(1+|w|^L).\qquad\square
```

**Lemma 5.** With $`m`$ as in Theorem 2 and $`\nu`$ as in section 3, $`E_\nu\log T_U\ge-m`$.

*Proof.* By Lemma 1, $`a=g_0^{j_1}\prod_i(1-w_iz)`$ with at most $`x_{j_1}-x_1`$ factors and $`0\lt |w_i|\lt 1`$. The density $`W`$ is continuous on the circle, hence bounded. Lemma 4 for each factor gives $`E_\nu\log|a|^2\le\Gamma j_1+(x_{j_1}-x_1)\,2\log2/L=m`$. $`\square`$

*Proof of Theorem 2.* Let $`X=-\log T_U`$. By (2) $`X\ge0`$, and $`E_\nu X\le m`$. Markov's inequality gives $`\nu(X\gt m+1)\le m/(m+1)`$, so $`\nu(T_U\ge e^{-m-1})\ge1/(m+1)`$. By Lemma 3,

```math
E\,T\ge\tfrac12E_\nu\min(T_U,T_V)\ge\tfrac12E_\nu\min(T_U,\Lambda^{-j_2})\ge\frac{1}{2(m+1)}\min(e^{-m-1},\Lambda^{-j_2}).\qquad\square
```

Edge cases. If $`j_1=1`$, then $`a`$ is constant and $`m=\Gamma`$. If $`L=1`$, item 2 of Lemma 3 says only $`E\,W=1`$, and $`m_s`$ in Lemma 4 is the constant $`(1-s)/(1+s)`$, the minimum of $`P_s`$. If $`j_2=1`$, $`V`$ is a single change. The first change may be at position 0.

## 5. Proof of Theorem 1

Let $`NG_N\le C`$ for all $`N\ge1`$. By Lemma 2, $`e^{-\Gamma J_N}\le 4C/(\pi N)`$, so $`J_N\to\infty`$ and the sequence $`1,a_1,a_2,\dots`$ has infinitely many changes. Let $`0\le x_1\lt x_2\lt \dots`$ be their positions, where the change between $`a_i`$ and $`a_{i+1}`$ has position $`i`$ and $`a_0=1`$. Put

```math
\lambda=\liminf_{j\to\infty}\frac{\log x_j}{j},\qquad R=\limsup_{j\to\infty}\frac{\log x_j}{j}.
```

The sample of length $`N`$ contains exactly the changes with positions at most $`N-1`$, and one more at position $`N`$ if $`a_N=\rho`$.

**(a) $`R\le\Gamma`$.** For $`N=x_{j+1}`$ the sample has $`j`$ changes of the sequence and at most one more. So $`J_N\le j+1`$ and $`\log x_{j+1}\le\Gamma(j+1)+\log(4C/\pi)`$ by Lemma 2.

**(b) $`\limsup J_N/\log N\ge1/\lambda`$**, read as $`+\infty`$ if $`\lambda=0`$. For $`N=x_j+1`$ we have $`J_N\ge j`$, so $`J_N/\log N\ge j/\log(x_j+1)`$. Take the limsup over $`j`$.

**(c) Claim: $`\lambda\le\kappa\Gamma`$ with $`\kappa=\ell/(\ell+\Gamma)\in(0,1)`$.** Since $`1/(\kappa\Gamma)=1/\Gamma+1/\ell`$, the claim and (b) prove the theorem. Note that

```math
(1-\kappa)\ell=\frac{\Gamma\ell}{\ell+\Gamma}=\kappa\Gamma. \tag{3}
```

Suppose $`\lambda\gt \kappa\Gamma`$. Then $`0\lt \lambda\le R\le\Gamma`$ and $`\kappa R/\lambda\lt R/\Gamma\le1`$. Put $`\sigma_0=\max(\kappa,\kappa R/\lambda)\lt 1`$ and take any $`s\in(\sigma_0,1)`$.

*There is a long run in the window.* There are $`\eta\gt 0`$ and $`J_0`$ such that for every $`J\ge J_0`$ some integer $`i\in[\kappa J,sJ]`$ has $`x_{i+1}-x_i\gt \eta x_i`$. To see this, choose $`\varepsilon\gt 0`$ and $`\eta\gt 0`$ so small that

```math
\kappa(R+\varepsilon)+(s-\kappa)\log(1+\eta)\lt s(\lambda-\varepsilon), \tag{4}
```

which is possible because $`\kappa R\lt s\lambda`$. Let $`p=\lceil\kappa J\rceil`$ and $`u=\lfloor sJ\rfloor`$, with $`J`$ so large that $`2\le p\le u`$ and $`\lambda-\varepsilon\le(\log x_j)/j\le R+\varepsilon`$ for all $`j\ge p`$. If all $`i\in[p,u]`$ had $`x_{i+1}\le(1+\eta)x_i`$, then

```math
(\lambda-\varepsilon)sJ\le(\lambda-\varepsilon)(u+1)\le\log x_{u+1}\le\log x_p+(u-p+1)\log(1+\eta)\le(R+\varepsilon)(\kappa J+1)+((s-\kappa)J+1)\log(1+\eta).
```

(We take $`\varepsilon\lt \lambda`$.) Dividing by $`J`$ and letting $`J\to\infty`$ contradicts (4). So this fails for all large $`J`$.

*Use Theorem 2 there.* Let $`J\ge J_0`$ and take $`i`$ as above. Consider the sample of length $`N=x_{J+1}`$. It contains the changes $`1,\dots,J`$ and possibly one terminal change at position $`N\gt x_J`$. Its number of changes $`J'`$ is $`J`$ or $`J+1`$. Since $`i\le sJ\lt J`$, we can apply Theorem 2 with $`j_1=i`$. Then $`L=x_{i+1}-x_i\gt \eta x_i`$ and $`j_2=J'-i\le J+1-\kappa J`$. So

```math
m\le\Gamma i+\frac{2\log2}{\eta}\le\Gamma sJ+\frac{2\log2}{\eta},\qquad j_2\ell\le(1-\kappa)\ell J+\ell=\kappa\Gamma J+\ell\le\Gamma sJ+\ell ,
```

by (3) and $`\kappa\lt s`$. With $`c=1+\ell+2\log2/\eta`$, which does not depend on $`J`$, Theorem 2 and Lemma 2 give

```math
\frac{C}{x_{J+1}}\ge G_N\ge\frac\pi4\cdot\frac{1}{2(\Gamma sJ+c)}\,e^{-\Gamma sJ-c}.
```

Therefore $`\log x_{J+1}\le\Gamma sJ+O(\log J)`$ and $`R\le\Gamma s`$.

*Contradiction.* Let $`s`$ decrease to $`\sigma_0`$. Then $`R\le\Gamma\max(\kappa,\kappa R/\lambda)`$. If the maximum is $`\kappa`$, then $`R\le\kappa\Gamma\lt \lambda\le R`$, which is impossible. If it is $`\kappa R/\lambda`$, then $`\lambda\le\kappa\Gamma`$, because $`R\gt 0`$, against the assumption. This proves the claim and Theorem 1. $`\square`$

The constant $`C`$ entered only through additive terms in $`\log x_{J+1}`$, so it does not appear in the result.

## 6. What the checker adds, and its error allowances

The program `verify.py` does not test the limit argument of section 5. Its checks use the following facts.

**Explicit designs (claims 1 and 6).** Fix integer positions $`x_1\lt \dots\lt x_{J+1}`$ with $`x_1=1`$ and $`J`$ even, and take $`N=x_{J+1}`$. The sample has exactly the $`J`$ changes $`x_1,\dots,x_J`$ and ends in material 1. Lemma 2 and Theorem 2 give, for every cut $`i`$ with $`1\le i\lt J`$,

```math
NG_N\ \ge\ \frac{\pi N}{8(m_i+1)}\min\bigl(e^{-m_i-1},\Lambda^{-(J-i)}\bigr),\qquad m_i=\Gamma i+2\log2\,\frac{x_i-x_1}{x_{i+1}-x_i}.
```

Any choice of cuts gives a valid lower bound, so the program takes the best of about 60 cuts near $`\kappa J`$. The positions are exact integers and the logarithms are intervals. The designs grow by a rational factor per change on average. Some have bursts of changes at distance 1 followed by one long run. For nine designs with $`J/\log N`$ below the constant of Theorem 1 the program certifies $`NG_N\gt 10^6`$ at this one length. This shows the mechanism on examples. It does not replace the proof for all designs.

**Integrals in Lemma 4 (claim 4).** For $`0\lt w\lt 1`$ let $`f(t)=2w^Lt^{L-1}/(1+(tw)^L)`$ on $`[0,1]`$. For $`L=1`$ it is decreasing. For $`L\ge2`$ and $`0\lt t\le1`$,

```math
\frac{f'(t)}{f(t)}=\frac{(L-1)-(tw)^L}{t\,(1+(tw)^L)}\gt 0,
```

so it is increasing. In both cases the left and right step sums enclose $`\int_0^1f\,dt`$, which must equal $`(2/L)\log(1+w^L)`$. For the other integral let $`g(t)=(P_{tw}(\zeta)-1)/t=2\,\mathrm{Re}\,\dfrac{w\zeta}{1-tw\zeta}`$. Then $`|g'(t)|\le K`$ with $`K=2w^2/(1-w)^2`$. On a cell of width $`1/n`$ the midpoint rule is wrong by at most $`2\int_0^{1/(2n)}Ku\,du=K/(4n^2)`$, so by at most $`K/(4n)`$ in total. The program uses $`n=400`$, hence the allowance $`K/1600`$.

**Exact means (claim 5).** Let $`A(z)=\sum_{k=0}^na_kz^k`$ be real with $`a_0=1`$ and no zeros in the closed disk. Put $`k_n=a_n`$ and $`A_{n-1}=(A-k_nA^*)/(1-k_n^2)`$ with $`A^*(z)=z^nA(1/z)`$. The product of the inverse zeros gives $`|k_n|\lt 1`$. On the circle $`|A^*|=|A|`$, so $`A-k_nA^*`$ has no zero in the closed disk by Rouché's theorem. Its coefficient of $`z^n`$ is $`a_n-k_n=0`$, and $`A_{n-1}(0)=1`$. The mean satisfies

```math
E\,\frac1{|A|^2}=\frac{1}{1-k_n^2}\,E\,\frac{1}{|A_{n-1}|^2}.
```

Indeed, let $`\phi=A^*/A`$, which is analytic on the closed disk with $`\phi(0)=k_n`$ and $`|\phi|=1`$ on the circle. Then

```math
\frac{1}{|A_{n-1}|^2}=\frac{(1-k_n^2)^2}{|A|^2\,|1-k_n\phi|^2},\qquad \frac{1-k_n^2}{|1-k_n\phi|^2}=1+2\,\mathrm{Re}\sum_{j\ge1}k_n^j\phi^j .
```

On the circle $`\phi^j/|A|^2=\phi^{j-1}\,z^n/A^2`$, because $`A^*=z^n\bar A`$ there. For $`j\ge1`$ and $`n\ge1`$ this is analytic with value 0 at 0, so its mean is 0. Hence $`E|A_{n-1}|^{-2}=(1-k_n^2)E|A|^{-2}`$. Repeating this down to degree 0 gives $`E|A|^{-2}=\prod_i(1-k_i^2)^{-1}`$, a rational number.

## 7. What stays open

- The exact infimum for $`\rho=2`$. It is at least $`9.932882`$ by Theorem 1. The proposal gives an upper bound $`33.712597\ldots`$ by a construction. That construction was read here but not checked again, and Theorem 1 does not use it.
- Item 3 of Lemma 3 is the lossy step. It charges the full norm $`\Lambda^{1/2}`$ to every change after the long run. A better estimate of $`T_V`$ under $`\nu`$ would raise the constant.
- Theorem 1 is about the limsup. It makes no new statement about the liminf.
