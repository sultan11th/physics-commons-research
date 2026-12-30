# The weakest one-sided bond changes for half transmission: $`B_*=\sqrt{2\log 2}`$

## 0. Statement

The chain is $`a_ju_{j+1}+a_{j-1}u_{j-1}=2\cos k\,u_j`$ on $`\mathbb Z`$ with $`a_j\gt 0`$ and $`a_j=1`$ outside $`1\le j\le n`$. $`T(k)`$ is the transmission probability, $`S(a)=\frac12\int_0^\pi H(T(k))\sin k\,dk`$ and $`H(x)=-x\log x-(1-x)\log(1-x)`$. Write $`h=n^{-1/2}`$ and

```math
S_n(B)=\max\{S(a):\ 0\le-\log a_j\le Bh,\ 1\le j\le n\}.
```

The maximum exists because the set is compact and $`S`$ is continuous (Section 1).

**Theorem.** (i) If $`S_{n}(B)\to\log2`$ along some subsequence of lengths, then $`B\ge\sqrt{2\log2}`$.
(ii) If $`B\ge\sqrt{2\log2}`$, then $`S_n(B)\to\log 2`$ as $`n\to\infty`$ through all integers.
Hence $`B_*=\sqrt{2\log 2}=1.17741002\ldots`$, and the infimum in the definition of $`B_*`$ is attained.

**What is known and what is new.** Part (i) is due to the proposers of the problem (X. Zhang and Z. Cui, source 1 in `sources.md`), who also proved $`B_*\le2\sqrt{\log2}`$. Sections 1 and 2 give a proof of (i) for completeness. Lemma 4 (a bounded real polynomial with controlled widths) is Proposition "An auxiliary polynomial with controlled widths" of the unrefereed OpenAI preprint on Littlewood polynomials (source 2). Both the statement and the method of proof (the same recursion, the same tuning by $`\tau`$, the same spreading, and Lemma 3) are taken from that preprint. The proof is written out in full here, so that nothing rests on the preprint being correct. The packing problem of Section 5 is also from that preprint, which solves it with the Pippenger-Spencer theorem. Lemma 5 is a weaker statement with a different and self-contained proof. New are the use of bond pairs, the nonlinear transfer theorem for many overlapping chirps (Theorem 6), and part (ii).

**Conventions.** $`e(t)=e^{2\pi it}`$, $`\mathbb T=\mathbb R/\mathbb Z`$, measures on tori are probability Haar measures, $`|E|`$ is the measure of $`E`$. Matrix norms are operator norms. "Mode" means a frequency of a trigonometric polynomial. Two integer vectors are parallel if they are linearly dependent over $`\mathbb Q`$.

## 1. Transfer matrices

Use the states $`(u_{j+1},a_ju_j)^t`$. With $`E=2\cos k`$ the step across site $`j`$ and bond $`j`$ is

```math
M_j=\begin{pmatrix}E/a_j&-1/a_j\\a_j&0\end{pmatrix}=\operatorname{diag}(a_j^{-1},a_j)M_0,\qquad M_0=\begin{pmatrix}E&-1\\1&0\end{pmatrix}.
```

Let $`z=e^{ik}`$ and 
```math
P_k=\begin{pmatrix}z&\bar z\\1&1\end{pmatrix}.
```
Then $`P_k^{-1}M_0P_k=\operatorname{diag}(z,\bar z)`$. A real matrix $`M`$ with determinant one becomes

```math
P_k^{-1}MP_k=\begin{pmatrix}\alpha&\beta\\\bar\beta&\bar\alpha\end{pmatrix},\qquad|\alpha|^2-|\beta|^2=1. \tag{1}
```

Call the group of matrices of this form $`\mathcal G`$. The first column of $`P_k`$ belongs to the wave $`e^{ikj}`$ and the second to $`e^{-ikj}`$. The scattering solution has coefficients $`(r',\tau)`$ on the left and $`(0,t')`$ on the right, where $`|\tau|=1`$ and $`|t'|=|t|`$. So $`0=\alpha r'+\beta\tau`$ and $`t'=\bar\beta r'+\bar\alpha\tau=\tau(|\alpha|^2-|\beta|^2)/\alpha=\tau/\alpha`$. Hence

```math
T(k)=1/|\alpha|^2 ,\tag{2}
```

with $`\alpha`$ taken from the product $`M_n\cdots M_1`$. In particular $`0\lt T\le1`$, $`T`$ is continuous in the hoppings, and $`S`$ is continuous by dominated convergence.

**Lemma 1 (removing a common factor).** Let $`\lambda=e^{-ch}`$ with fixed $`c\gt 0`$, let $`a'_j=a_j/\lambda`$ for $`1\le j\le n`$ and $`a'_j=1`$ outside, and let $`T'`$ be the transmission of $`a'`$. For $`p\in(0,\pi)`$ put $`k(p)=\arccos(\lambda\cos p)`$. Then $`T(k(p))=T'(p)(1+O(h))`$. The constant depends only on $`c`$ and on a compact subinterval of $`(0,\pi)`$ containing $`p`$, and not on the contact.

*Proof.* With $`D=\operatorname{diag}(1,\lambda)`$ one checks entry by entry that $`M_j(2\lambda\cos p,a_j)=D\,M_j(2\cos p,a_j')\,D^{-1}`$. So the two products, written in the bases $`P_{k(p)}`$ and $`P_p`$, are related by $`L=QL'Q^{-1}`$ with $`Q=P_{k(p)}^{-1}DP_p`$. On compact subintervals $`k(p)=p+O(h)`$ and $`D=I+O(h)`$, so $`Q`$ and $`Q^{-1}`$ are $`I+O(h)`$. By (1) $`\|L'\|\le|\alpha'|+|\beta'|\le2|\alpha'|`$. Therefore $`|\alpha-\alpha'|\le\|L-L'\|=O(h)|\alpha'|`$, and (2) gives the claim. ∎

**Lemma 2 (sum rule, a form of the Killip-Simon sum rules).** For all positive $`a_1,\dots,a_n`$, also above one,

```math
\frac1\pi\int_0^\pi\sin^2k\,(-\log T(k))\,dk\ \le\ \sum_{j=1}^n\Bigl[-\log a_j+\tfrac12(a_j^2-1)\Bigr].\tag{3}
```

*Proof.* Put $`a_0=1`$ and

```math
F(z)=\frac{(1,-z)(zM_n)\cdots(zM_1)(1,z)^t}{1-z^2},\qquad E=z+z^{-1}.
```

The entries of $`zM_j`$ are polynomials in $`z`$, so $`F`$ is a polynomial with real coefficients divided by $`1-z^2`$.

*Modulus.* On $`|z|=1`$ the vector $`(1,z)^t`$ is $`z`$ times the second column of $`P_k`$. The second row of $`P_k^{-1}`$ is $`(-1,z)/(z-\bar z)=z(1,-z)/(1-z^2)`$. So $`|F|`$ is the modulus of the lower right entry in (1), and $`|F|=T^{-1/2}\ge1`$ on the circle away from $`\pm1`$.

*Taylor data at zero.* Let $`(x_j,y_j)`$ be the vector after $`j`$ steps, with $`(x_0,y_0)=(1,z)`$. Then $`x_j=((1+z^2)x_{j-1}-zy_{j-1})/a_j`$ and $`y_j=za_jx_{j-1}`$. Induction gives $`y_j/x_j=a_j^2z+O(z^3)`$ and $`x_j/x_{j-1}=(1+(1-a_{j-1}^2)z^2+O(z^4))/a_j`$. Also $`x_n-zy_n=x_n(1-a_n^2z^2+O(z^4))`$. Dividing by $`1-z^2`$ yields

```math
\log F(z)=-\sum_{j=1}^n\log a_j+z^2\sum_{j=1}^n(1-a_j^2)+O(z^3).\tag{4}
```

*Zeros.* Let $`F(x)=0`$ with $`|x|\lt 1`$. By (4) $`x\ne0`$. The solution that equals $`x^{-j}`$ for $`j\le1`$ starts from a multiple of $`(1,x)^t`$ and decays at $`-\infty`$. The vanishing of the row $`(1,-x)`$ says that the final state is a multiple of $`(x,1)^t`$, so the solution is a multiple of $`x^{j}`$ on the right and decays at $`+\infty`$. So $`x+x^{-1}`$ is an eigenvalue of a bounded self-adjoint operator and is real. As $`|x|\lt 1`$, $`x`$ is real.

*Coefficients.* Let $`x_1,\dots,x_q`$ be the zeros in the open disk with multiplicity, $`\beta_i(z)=(x_i-z)/(1-x_iz)`$ and $`E_0=F/\prod\beta_i`$. Then $`|E_0|=|F|`$ on the circle. On the closed disk $`E_0`$ equals $`(1-z)^{\mu}(1+z)^{\nu}R(z)`$ with integers $`\mu,\nu`$ and a rational function $`R`$ without zeros or poles there. So $`\log|E_0|=\operatorname{Re}\log E_0`$ is given on the circle by $`e_0+\sum_{l\ge1}e_l\cos lk`$ with convergence in $`L^2`$, where $`e_l`$ are the Taylor coefficients of a branch of $`\log E_0`$ with $`e_0`$ replaced by its real part. The $`e_l`$ with $`l\ge 1`$ are real since $`E_0`$ is real on the real axis. From $`\sin^2k=(1-\cos2k)/2`$ and $`-\log T=2\log|E_0|`$ the left side of (3) equals $`e_0-\frac12e_2`$. The factor $`\beta_i`$ contributes $`\log|x_i|`$ to the constant coefficient of $`\log|F|`$ and $`\frac12(x_i^2-x_i^{-2})`$ to the second one. With $`s_i=-\log|x_i|\gt 0`$ and (4),

```math
e_0-\tfrac12e_2=\sum_j\Bigl[-\log a_j-\tfrac12(1-a_j^2)\Bigr]+\sum_i\Bigl[s_i-\tfrac12\sinh2s_i\Bigr].
```

The last sum is at most $`0`$ because $`\sinh y\ge y`$ for $`y\ge0`$. ∎

## 2. Part (i): the lower bound

Let $`S(a^{(n)})\to\log2`$ along a subsequence of lengths with $`0\le-\log a_j^{(n)}\le Bh`$. As $`H\le\log2`$ with equality only at $`1/2`$, $`T\to1/2`$ in measure on compact subintervals of $`(0,\pi)`$. Apply Lemma 1 with $`c=B/2`$. The maps $`p\mapsto k(p)`$ converge to the identity with their derivatives on compact subintervals. So $`T'(p)\to1/2`$ in measure there, and almost everywhere along a further subsequence. The rescaled contact has $`d_j=-\log a'_j\in[-Bh/2,Bh/2]`$. Fatou's lemma and Lemma 2 give

```math
\tfrac12\log2=\frac1\pi\int_0^\pi\sin^2p\,\log2\,dp\le\liminf\sum_{j=1}^n\Bigl[d_j+\tfrac12(e^{-2d_j}-1)\Bigr]\le\liminf\sum_{j=1}^n\bigl(d_j^2+|d_j|^3e^{2|d_j|}\bigr)\le\frac{B^2}4,
```

since $`nh^3\to0`$. Here $`|e^{-y}-1+y-y^2/2|\le|y|^3e^{|y|}/6`$ was used with $`y=2d_j`$. So $`B\ge\sqrt{2\log2}`$. ∎

## 3. Bond pairs

Fix $`b\gt 0`$. Let $`N=\lfloor n/2\rfloor`$ and let $`F_0,\dots,F_{N-1}\in[-1,1]`$. Define the contact

```math
-\log a_{2m+1}=bh(1+F_m),\qquad-\log a_{2m+2}=bh(1-F_m),\qquad0\le m\lt N,\tag{5}
```

and $`-\log a_n=bh`$ if $`n`$ is odd. Then $`0\le-\log a_j\le2bh`$ for every $`j`$. Lemma 1 with $`\lambda=e^{-bh}`$ leads to the rescaled contact with $`-\log a'_{2m+1}=d_m`$, $`-\log a'_{2m+2}=-d_m`$, $`d_m=bhF_m`$, and a free last bond if $`n`$ is odd.

Fix $`p\in(0,\pi)`$ and write $`R=\operatorname{diag}(e^{ip},e^{-ip})`$. Since $`M_j=\operatorname{diag}(e^{d},e^{-d})M_0`$ with $`d=-\log a_j'`$, the step in the basis $`P_p`$ is $`e^{dK}R`$ with

```math
K=P_p^{-1}\operatorname{diag}(1,-1)P_p=\begin{pmatrix}-i\cot p&e^{-ip}/(i\sin p)\\-e^{ip}/(i\sin p)&i\cot p\end{pmatrix},\qquad K^2=I.
```

Multiplying the product of the first $`j`$ steps by $`R^{-j}`$ from the left, for every $`j`$, replaces step $`j`$ by $`e^{d\sigma_j}`$, $`\sigma_j=R^{-j}KR^{j}`$. This does not change $`|\alpha|`$. The upper right entry of $`\sigma_j`$ is $`\zeta_j=e^{-i(2j+1)p}/(i\sin p)`$. Since $`\sigma_j^2=I`$, $`e^{d\sigma_j}=\cosh d+\sinh d\,\sigma_j`$. The pair $`m`$ gives, with $`\sigma=\sigma_{2m+1}`$ and $`\sigma'=\sigma_{2m+2}`$,

```math
V_m=e^{-d_m\sigma'}e^{d_m\sigma}=\cosh^2\!d_m\,I+\sinh d_m\cosh d_m(\sigma-\sigma')-\sinh^2\!d_m\,\sigma'\sigma .
```

The matrix $`\sigma-\sigma'`$ has zero diagonal, and its upper right entry is

```math
\zeta_{2m+1}-\zeta_{2m+2}=\frac{e^{-i(4m+3)p}(1-e^{-2ip})}{i\sin p}=2e^{-4i(m+1)p}.
```

The upper right entry of $`\sigma'\sigma`$ is $`-i\cot p\,\zeta_{2m+1}+i\cot p\,\zeta_{2m+2}=-2i\cot p\,e^{-4i(m+1)p}`$. So

```math
V_m=I+hA_m+h^2B_m+O(h^3),\quad (A_m)_{12}=2bF_me^{-4i(m+1)p},\quad(B_m)_{12}=2ib^2\cot p\,F_m^2e^{-4i(m+1)p},\tag{6}
```

where $`A_m`$ is off-diagonal and Hermitian, $`B_m`$ is bounded, and all constants depend only on $`b`$ and $`p`$. The first-order diagonal has cancelled and the first-order coupling has modulus $`2b|F_m|`$ at every momentum.

## 4. A bounded real polynomial with controlled widths

**Lemma 3.** Let $`g\in C_c^\infty(\mathbb R)`$, $`0\le g\le1`$, and $`\beta\ne0`$. There is $`C=C(g,\beta)`$ with

```math
\Bigl|\int_{\mathbb R}g(x)e(X\beta x^2/2-ux)\,dx\Bigr|\le\frac{1+C/X}{\sqrt{X|\beta|}}\qquad(X\gt 0,\ u\in\mathbb R).
```

*Proof.* Put $`x_0=u/(X\beta)`$. Completing the square, the integral has the modulus of $`\int g(x_0+y)e(X\beta y^2/2)dy`$. Insert the factor $`e^{-\pi\rho y^2}`$ with $`\rho\gt 0`$ and write $`g(x_0+y)=\int\hat g(\xi)e(\xi x_0+\xi y)d\xi`$. The double integral converges absolutely, and the Gaussian integral in $`y`$ is $`(\rho-iX\beta)^{-1/2}\exp(-\pi\xi^2/(\rho-iX\beta))`$, whose modulus is at most $`(X|\beta|)^{-1/2}`$. Let $`\rho\downarrow0`$ with dominated convergence on both sides. The modulus of the integral is

```math
(X|\beta|)^{-1/2}\Bigl|\int\hat g(\xi)e(\xi x_0)e\bigl(-\xi^2/(2X\beta)\bigr)d\xi\Bigr|.
```

Replacing the last exponential by one costs at most $`\frac{\pi}{X|\beta|}\int\xi^2|\hat g|`$, and then the integral is $`g(x_0)\in[0,1]`$. ∎

**Lemma 4.** Let $`0\lt \delta\lt 1/20`$. There are $`m\ge2`$, a finite set $`\mathcal A=\{\pm a_1,\dots,\pm a_r\}\subset\mathbb Z^m\setminus\{0\}`$ with pairwise nonparallel $`a_i`$, a real trigonometric polynomial $`F=\sum_{a\in\mathcal A}c_ae(a\cdot y)`$ on $`\mathbb T^m`$ and $`v\in\mathbb R^m`$ such that, with $`w_a=|a\cdot v|`$ and $`K_\delta^2=(1+\delta)^3/(1-\delta)`$,

```math
|F|\le1,\qquad\sum_{a}|c_a|^2\ge(1-3\delta)^2,\qquad w_a\gt 0,\qquad\sum_aw_a\lt 1,\qquad|c_a|^2\le K_\delta^2w_a .\tag{7}
```

Some $`c_a`$ may be zero.

*Proof.* *Step 1, a polynomial with energy near one.* Put $`p_0=0`$ and

```math
p_j(y_1,\dots,y_j)=p_{j-1}+\tfrac12(1-p_{j-1}^2)\cos(2\pi y_j).
```

As $`\frac12(1-x^2)\le1-|x|`$ for $`|x|\le1`$, $`|p_j|\le1`$. Each $`p_j`$ has mean zero. The energies $`M_j=\int p_j^2`$ satisfy $`M_j=M_{j-1}+\frac18\int(1-p_{j-1}^2)^2\ge M_{j-1}+\frac18(1-M_{j-1})^2`$ by Jensen's inequality. So $`M_j`$ increases to $`1`$. Fix $`d\ge2`$ with $`M_d\ge1-\delta`$. Let $`\mathcal S`$ be the set of frequencies of $`p_d`$ with nonzero coefficient $`c^0_s`$. In each step the old frequencies get last coordinate $`0`$ and the new ones get $`\pm1`$. So the two groups do not cancel, and the last nonzero coordinate of every $`s\in\mathcal S`$ is $`\pm1`$. Hence parallel members of $`\mathcal S`$ are equal or opposite. Zero is not in $`\mathcal S`$. Let $`s_1,\dots,s_D`$ be representatives of the pairs $`\pm s`$.

*Step 2, tuning.* Choose $`\gamma\in\mathbb R^d`$ with $`\rho_s=|s\cdot\gamma|\gt 0`$ for all $`s\in\mathcal S`$. For each $`j`$ choose $`b_j^0\in s_j^\perp`$ with $`s_l\cdot b_j^0\ne0`$ for all $`l\ne j`$. This is possible, since each condition excludes a proper subspace of $`s_j^\perp`$. Choose $`b_j^1`$ with $`s_j\cdot b_j^1=|c^0_{s_j}|^2/(\rho_{s_j}\prod_{l\ne j}|s_j\cdot b_l^0|)`$. Put $`b_j=b_j^0+\tau b_j^1`$ and $`\Delta_s=\prod_{j=1}^D|s\cdot b_j|`$. For $`s=\pm s_j`$ the factor with index $`j`$ is $`\tau s_j\cdot b_j^1`$, and the others tend to $`|s_j\cdot b^0_l|`$. So $`\Delta_s/\tau\to|c^0_s|^2/\rho_s`$ as $`\tau\downarrow0`$. Fix $`\tau\gt 0`$ so small that all $`\beta_{s,j}=s\cdot b_j`$ are nonzero and

```math
(1-\delta)\tau|c_s^0|^2/\rho_s\le\Delta_s\le(1+\delta)\tau|c^0_s|^2/\rho_s\qquad(s\in\mathcal S).\tag{8}
```

*Step 3, spreading.* Choose $`g\in C_c^\infty((-\frac12,\frac12))`$ with $`0\le g\le1`$ and $`(\int g^2)^D\ge1-\delta`$. For $`X\gt 0`$ and $`z\in[-\frac12,\frac12]^D`$ let

```math
\Gamma(y,z)=\prod_{j=1}^Dg(z_j)\;p_d\Bigl(y+\frac X2\sum_jb_jz_j^2\Bigr).
```

It extends to a smooth real function on $`\mathbb T^{d+D}`$ with $`|\Gamma|\le1`$ and $`\|\Gamma\|_2^2=M_d(\int g^2)^D\ge(1-\delta)^2`$. Its Fourier coefficients are zero except at $`(s,u)`$ with $`s\in\mathcal S`$, $`u\in\mathbb Z^D`$, where

```math
\hat\Gamma(s,u)=c^0_s\prod_jI_{s,j}(u_j),\qquad I_{s,j}(q)=\int g(x)e(X\beta_{s,j}x^2/2-qx)dx .
```

By Lemma 3, for large $`X`$ and all $`(s,u)`$, $`|\hat\Gamma(s,u)|\le(1+\delta)|c_s^0|(X^D\Delta_s)^{-1/2}`$.

Keep the boxes $`\mathcal U_s=\{u\in\mathbb Z^D:|u_j|\le X|\beta_{s,j}|/2\text{ for all }j\}`$. For large $`X`$

```math
|\mathcal U_s|\le\prod_j(X|\beta_{s,j}|+1)\le(1+\delta)X^D\Delta_s .\tag{9}
```

*Tail.* Let $`\operatorname{supp}g\subset[-\kappa,\kappa]`$ with $`\kappa\lt \frac12`$. If $`|q|\gt X|\beta|/2`$, then on the support $`|X\beta x-q|\ge|q|-\kappa X|\beta|\ge c(X+|q|)`$ with $`c=c(\kappa,\beta)\gt 0`$. Integrate by parts $`l`$ times with $`e(\phi)=\phi'^{-1}(2\pi i)^{-1}\frac{d}{dx}e(\phi)`$, $`\phi'=X\beta x-q`$, $`\phi''=X\beta`$. Every term is bounded by $`C_lX^i(X+|q|)^{-l-i}`$ with some $`0\le i\le l`$. So $`|I(q)|\le C_l(X+|q|)^{-l}`$. The sum of $`|I_{s,j}(q)|`$ over integers outside the box is $`O(X^{1-l})`$ for $`l\ge2`$, and the sum over all integers is $`O(X)`$. Hence the sum of $`|\hat\Gamma(s,u)|`$ over $`s\in\mathcal S`$ and $`u\notin\mathcal U_s`$ is $`O(X^{D-l})`$, which tends to zero when $`l\gt D+1`$. Fix $`X`$ such that it is at most $`\delta`$ and the two bounds above hold.

*Step 4, the result.* Let $`F`$ be $`(1+\delta)^{-1}`$ times the part of the Fourier series of $`\Gamma`$ with $`u\in\mathcal U_s`$. It is real, because $`\mathcal U_{-s}=\mathcal U_s=-\mathcal U_s`$. The removed part is at most $`\delta`$ in supremum norm, so $`|F|\le1`$ and $`\|F\|_2\ge(1-2\delta)/(1+\delta)\ge1-3\delta`$. Put $`m=d+D`$, $`\mathcal A=\{(s,u):s\in\mathcal S,u\in\mathcal U_s\}`$ and $`v=(\gamma,0)/(\tau X^D(1+\delta)^3)`$. If two elements of $`\mathcal A`$ are parallel, their $`s`$ parts are parallel, so the factor is $`\pm1`$ and the elements are equal or opposite. For $`a=(s,u)`$, $`w_a=\rho_s/(\tau X^D(1+\delta)^3)\gt 0`$. By (9) and (8)

```math
\sum_aw_a\le\sum_s\frac{\Delta_s\rho_s}{\tau(1+\delta)^2}\le\sum_s\frac{|c_s^0|^2}{1+\delta}=\frac{M_d}{1+\delta}\lt 1,\qquad
\frac{|c_a|^2}{w_a}\le\frac{|c_s^0|^2}{X^D\Delta_s}\cdot\frac{\tau X^D(1+\delta)^3}{\rho_s}\le\frac{(1+\delta)^3}{1-\delta}.\ \ ∎
```

## 5. Packing arcs so that most points are covered exactly once

For a block with parameter $`\theta\in\mathbb T^m`$ and length $`\ell\gt 0`$, mode $`a\in\mathcal A`$ owns the closed arc $`I_a(\theta,\ell)\subset\mathbb T`$ with centre $`a\cdot\theta`$ and length $`w_a\ell`$.

**Lemma 5.** Let $`\mathcal A=\{\pm a_1,\dots,\pm a_r\}\subset\mathbb Z^m\setminus\{0\}`$ with pairwise nonparallel $`a_i`$, let $`w_a=w_{-a}\gt 0`$ and $`W=\sum_{a\in\mathcal A}w_a\lt 1`$. For every $`\varepsilon\in(0,\frac14)`$ there are finitely many blocks $`(\theta_k,\ell_k)`$ with $`\sum_k\ell_k\le1`$ such that the set of points of $`\mathbb T`$ that lie in exactly one of the arcs $`I_a(\theta_k,\ell_k)`$ has measure at least $`W-4\varepsilon`$.

*Proof.* *Facts on characters.* For nonzero $`a\in\mathbb Z^m`$, $`a\cdot\theta`$ is uniform on $`\mathbb T`$ when $`\theta`$ is uniform on $`\mathbb T^m`$. Let $`a,a'`$ be nonparallel. Then no nontrivial integer combination of $`a,a'`$ vanishes, so $`(a\cdot\theta,a'\cdot\theta)`$ is uniform on $`\mathbb T^2`$. In particular $`a'\cdot\theta`$ is uniform on $`\mathbb T`$ conditionally on $`a\cdot\theta=f`$, for a.e. $`f`$.

*State of the construction.* After some stages let $`U\subset\mathbb T`$ be the set not covered so far. It is a finite union of intervals, symmetric under $`f\mapsto-f`$, since the arcs of $`a`$ and $`-a`$ are mirror images. Let $`u=|U|`$ and

```math
D_i(f)=\mathbf E\Bigl[\prod_{j\ne i}1_U(a_j\cdot\theta)\ \Big|\ a_i\cdot\theta=f\Bigr].
```

Say that $`U`$ is $`\eta`$-regular if $`\|D_i-u^{r-1}\|_{L^1(\mathbb T)}\le\eta`$ for all $`i`$. At the start $`U=\mathbb T`$, $`D_i=1`$, and $`U`$ is $`0`$-regular.

*One stage.* Let $`U`$ be $`\eta`$-regular with $`u\gt 0`$, and let $`G=\{\theta:a_i\cdot\theta\in U\text{ for all }i\}`$, $`g=|G|=\int_UD_i`$. We assume $`\eta\lt u^r`$, so that $`g\gt 0`$. Draw $`\theta^1,\dots,\theta^\nu`$ independently and uniformly from $`G`$ and give each block the length $`\ell=\varepsilon u/\nu`$. Let $`U'`$ be $`U`$ minus all new arcs. We let $`\nu\to\infty`$ with $`U`$ fixed.

Under the uniform law on $`G`$ the point $`a\cdot\theta`$ with $`a=\pm a_i`$ has the density $`\rho_a=1_UD_i/g\le1/g`$. (For $`-a_i`$ use the symmetry of $`U`$, which gives $`D_i(-f)=D_i(f)`$.) Put $`\Lambda=\sum_{a}w_a\rho_a`$ and $`\lambda=e^{-\varepsilon u\Lambda}`$. Let $`t_1,\dots,t_q`$ be fixed points of $`\mathbb T\setminus\{0,\frac12\}`$ with $`t_i\ne\pm t_j`$ for $`i\ne j`$, all of them Lebesgue points of all $`\rho_a`$. One random block covers $`t_i`$ through mode $`a`$ with probability $`\ell w_a\rho_a(t_i)+o(\ell)`$. Two different events of this kind, for $`(t_i,a)`$ and $`(t_j,a')`$, occur together with probability $`O(\ell^2)`$. Indeed, if $`a'`$ and $`a`$ are nonparallel, the probability is at most $`w_aw_{a'}\ell^2/g`$. If $`a'=a`$, both can occur only if $`t_i`$ and $`t_j`$ have distance at most $`w_a\ell`$. If $`a'=-a`$, both can occur only if $`t_i`$ and $`-t_j`$ have distance at most $`w_a\ell`$. For small $`\ell`$ the last two cases are impossible (for $`i=j`$ because $`2t_i\ne0`$). So one block covers none of the points with probability $`1-\ell\sum_i\Lambda(t_i)+o(\ell)`$. Let $`Y(t)`$ be the indicator that $`t`$ is not covered by new arcs. As $`\nu\ell=\varepsilon u`$,

```math
\mathbf E\prod_{i=1}^qY(t_i)\longrightarrow\prod_{i=1}^q\lambda(t_i).\tag{10}
```

Let $`D_i'`$ be the function $`D_i`$ for $`U'`$, and let $`D_i^*(f)=\mathbf E[\prod_{j\ne i}(1_U\lambda)(a_j\cdot\theta)\mid a_i\cdot\theta=f]`$. We claim

```math
\mathbf E\|D_i'-D_i^*\|_{L^2(\mathbb T)}^2\to0,\qquad\mathbf E\bigl||U'|-\textstyle\int1_U\lambda\bigr|^2\to0.\tag{11}
```

Expand the square. $`D_i'(f)^2`$ is an average over two independent points $`\theta,\theta'`$ of the fibre $`a_i\cdot\theta=f`$, and its integrand contains $`Y`$ at the $`2(r-1)`$ points $`a_j\cdot\theta`$, $`a_j\cdot\theta'`$, $`j\ne i`$. For almost all $`(f,\theta,\theta')`$ these points are different from each other up to sign, different from $`0,\frac12`$, and Lebesgue points. Indeed, for $`j\ne l`$ the vector $`a_j\mp a_l`$ is nonzero, so $`a_j\cdot\theta\ne\pm a_l\cdot\theta`$ for a.e. $`\theta`$. Given $`(f,\theta)`$ the point $`a_l\cdot\theta'`$ is uniform, so it avoids $`\pm a_j\cdot\theta`$ almost surely, also for $`l=j`$. In detail, let $`\Psi(f,\theta,\theta')=\prod_{j\ne i}1_U(a_j\cdot\theta)1_U(a_j\cdot\theta')`$. By Fubini's theorem

```math
\mathbf E\int D_i'(f)^2df=\int\Psi\;\mathbf E\Bigl[\prod_{j\ne i}Y(a_j\cdot\theta)Y(a_j\cdot\theta')\Bigr]d(f,\theta,\theta'),
```

where $`f`$ is uniform and $`\theta,\theta'`$ are independent on the fibre over $`f`$. The points do not depend on $`\nu`$. By (10) the inner expectation converges for almost all $`(f,\theta,\theta')`$ to $`\prod_{j\ne i}\lambda(a_j\cdot\theta)\lambda(a_j\cdot\theta')`$. The integrand lies in $`[0,1]`$ and the measure is a probability measure. So dominated convergence applies, and the limit is $`\int D_i^{*2}`$, because $`\theta`$ and $`\theta'`$ are independent given $`f`$. The function $`D_i^*`$ is not random. The same argument with the $`r-1`$ points of $`\theta`$ alone gives $`\mathbf E\int D_i'D_i^*\to\int D_i^{*2}`$. The two limits prove the first claim. For the second claim write $`|U'|=\int1_UY`$ and $`|U'|^2=\iint1_U(t)1_U(t')Y(t)Y(t')`$, and use (10) for almost all $`t`$ and $`(t,t')`$ in the same way.

*Regularity is inherited.* In the following $`C`$ depends on $`r`$ and $`u`$ only. From $`\|D_i-u^{r-1}\|_1\le\eta`$ we get $`|g-u^r|\le\eta`$ and $`\|\rho_a-1_U/u\|_1\le C\eta`$ for $`\eta\le u^r/2`$. So $`\|1_U(\varepsilon u\Lambda-\varepsilon W)\|_1\le C\eta`$. Since $`|e^{-x}-e^{-y}|\le|x-y|`$ for $`x,y\ge0`$, $`\|1_U\lambda-e^{-\varepsilon W}1_U\|_1\le C\eta`$. Each $`a_j\cdot\theta`$ is uniform, and all functions are bounded by one. So replacing the factors one by one gives $`\|D_i^*-e^{-\varepsilon W(r-1)}D_i\|_1\le C\eta`$. Hence $`\|D_i^*-(e^{-\varepsilon W}u)^{r-1}\|_1\le C\eta`$ and $`|\int1_U\lambda-e^{-\varepsilon W}u|\le C\eta`$. 

*One sample for all $`i`$.* Consider the random number

```math
Z=\sum_{i=1}^r\|D_i'-D_i^*\|_{L^2(\mathbb T)}^2+\Bigl||U'|-\int1_U\lambda\Bigr|^2 .
```

It has finitely many terms, so $`\mathbf EZ\to0`$ by (11). Let $`\eta\gt 0`$. For large $`\nu`$ we have $`\mathbf EZ\le\eta^2/2`$, and Markov's inequality gives $`Z\le\eta^2`$ with probability at least $`\frac12`$. Fix one sample $`\theta^1,\dots,\theta^\nu`$ with $`Z\le\eta^2`$. As the $`L^1`$ norm on $`\mathbb T`$ is at most the $`L^2`$ norm, this sample satisfies $`\|D_i'-D_i^*\|_1\le\eta`$ for all $`i`$ at once and $`||U'|-\int1_U\lambda|\le\eta`$. So $`||U'|-e^{-\varepsilon W}u|\le C\eta`$, and $`U'`$ is $`C\eta`$-regular with a new $`C`$, since $`|x^{r-1}-y^{r-1}|\le(r-1)|x-y|`$ on $`[0,1]`$. If $`\eta=0`$ (first stage), use any $`\eta'\gt 0`$ in place of $`\eta`$.

*All stages.* Let $`u_k^*=e^{-\varepsilon Wk}`$. By induction on $`k`$, for every $`\eta\gt 0`$ the first $`k`$ stages can be chosen so that the uncovered set $`U_k`$ is $`\eta`$-regular and $`||U_k|-u_k^*|\le\eta`$. (Ask for a much smaller $`\eta`$ in the earlier stages. The constants stay bounded because $`u_k^*`$ is bounded below for a bounded number of stages.) The sum $`\sum_{k\ge0}\varepsilon u_k^*=\varepsilon/(1-e^{-\varepsilon W})\ge1/W`$ exceeds $`1`$. Let $`K`$ be the largest integer with $`\sum_{k\lt K}\varepsilon u^*_k\le1-\varepsilon`$. Then this sum is at least $`1-2\varepsilon`$, as each term is at most $`\varepsilon`$. Perform $`K`$ stages with a small $`\eta`$ chosen at the end. The total length is $`L=\sum_{k\lt K}\varepsilon|U_k|`$. It lies in $`[1-2\varepsilon-K\varepsilon\eta,\,1]`$ if $`K\eta\le1`$.

*Counting.* The total arc length is $`WL`$. The covered measure is $`1-|U_K|=\sum_{k\lt K}(|U_k|-|U_{k+1}|)`$. So the waste (total arc length minus covered measure) is at most

```math
\sum_{k\lt K}u_k^*\bigl(\varepsilon W-1+e^{-\varepsilon W}\bigr)+4K\eta\le\frac{\varepsilon W^2}{2}\sum_{k\lt K}\varepsilon u_k^*+4K\eta\le\frac\varepsilon2+4K\eta .
```

Let $`\mu_1`$ and $`\mu_2`$ be the measures of the sets covered once and at least twice. Then $`\mu_2\le`$ waste and $`\mu_1+\mu_2=WL-`$ waste. So $`\mu_1\ge WL-2\cdot`$ waste $`\ge W-2\varepsilon-\varepsilon-9K\eta\ge W-4\varepsilon`$ for small $`\eta`$. ∎

## 6. The transfer theorem for many chirps

**Data.** Let $`F=\sum_{a\in\mathcal A}c_ae(a\cdot y)`$ be a real trigonometric polynomial on $`\mathbb T^m`$ with $`|F|\le1`$, where $`\mathcal A`$ is finite and symmetric. Let $`v\in\mathbb R^m`$ with $`\mu_a=a\cdot v\ne0`$ and $`w_a=|\mu_a|`$ for all $`a\in\mathcal A`$. Let $`0=x_0\lt x_1\lt \dots\lt x_K\le1`$, $`\ell_k=x_k-x_{k-1}`$, $`z_k=(x_{k-1}+x_k)/2`$, $`w_a\ell_k\lt 1`$ and $`\theta_k\in\mathbb T^m`$. In (5) put

```math
F_m=F\Bigl(\theta_km+\frac N2v\Bigl(\frac mN-z_k\Bigr)^2\Bigr)\quad\text{if }x_{k-1}\le\frac mN\lt x_k,\qquad F_m=0\text{ if }\frac mN\ge x_K.\tag{12}
```

All data are fixed while $`n\to\infty`$. Let $`T'_n(p)`$ be the transmission of the rescaled contact of Section 3.

**Theorem 6.** For all but finitely many $`p\in(0,\pi)`$ the following holds with $`f=2p/\pi`$ mod $`1`$. If $`f`$ lies in none of the arcs $`I_a(\theta_k,\ell_k)`$, then $`T_n'(p)\to1`$. If $`f`$ lies in exactly one of them, that of $`(k,a)`$, then

```math
T_n'(p)\to\exp\Bigl(-2b^2\frac{|c_a|^2}{w_a}\Bigr).
```

**Exceptional momenta.** We exclude the finitely many $`p`$ for which $`f`$ is an endpoint of an arc, and those for which $`(a+a')\cdot\theta_k\equiv f`$ for some $`k`$ and some $`a,a'\in\mathcal A`$ with $`(a+a')\cdot v=0`$. There are finitely many blocks and modes, so in total finitely many $`p`$ are excluded. The two limits are proved for every other $`p`$ in the two cases of the theorem. Nothing is claimed if $`f`$ lies in two or more arcs. Fix a $`p`$ that is not excluded. Constants $`C`$ and $`c\gt 0`$ may depend on $`p`$ and all fixed data, but not on $`n`$ or on the number $`R`$ below.

**Lemma 7 (Kusmin-Landau).** Let $`\phi_M,\dots,\phi_{M'+1}`$ be real, $`\delta_j=\phi_{j+1}-\phi_j`$ monotone in $`j`$, and $`\delta_j\in[i+\kappa,i+1-\kappa]`$ for all $`M\le j\le M'`$ with an integer $`i`$ and $`0\lt \kappa\le\frac12`$. Then $`|\sum_{j=M}^{M'}e(\phi_j)|\le1/\kappa`$.

*Proof.* Put $`q_j=1/(e(\delta_j)-1)=-\frac12-\frac i2\cot\pi\delta_j`$. Then $`e(\phi_j)=q_j(e(\phi_{j+1})-e(\phi_j))`$, and summation by parts gives

```math
\sum_{j=M}^{M'}e(\phi_j)=q_{M'}e(\phi_{M'+1})-q_Me(\phi_M)-\sum_{j=M+1}^{M'}(q_j-q_{j-1})e(\phi_j).
```

Here $`|q_j|=1/(2|\sin\pi\delta_j|)\le1/(4\kappa)`$. By monotonicity the last sum is at most $`\frac12\cdot2\cot\pi\kappa\le1/(\pi\kappa)`$. The total is below $`1/\kappa`$. ∎

**Lemma 8.** Let $`\mu\ne0`$ be fixed and let $`\phi_{j+1}-2\phi_j+\phi_{j-1}=\mu/N`$ for all $`j`$. Then every sum of at most $`N`$ consecutive terms $`e(\phi_j)`$ is at most $`C_\mu\sqrt N`$ in modulus.

*Proof.* The increments $`\delta_j`$ form an arithmetic progression with step $`\mu/N`$ and total variation at most $`|\mu|`$. So they come near at most $`|\mu|+2`$ integers. Let $`\kappa=N^{-1/2}`$ (for $`N\ge4`$). At most $`(|\mu|+2)(2\kappa N/|\mu|+1)`$ of them are within $`\kappa`$ of an integer. The other indices form at most $`|\mu|+3`$ runs, and Lemma 7 bounds each run by $`1/\kappa`$. ∎

**The phases.** In block $`k`$ the entry $`(A_m)_{12}`$ of (6) is $`\sum_a2bc_ae(\phi_a(m))`$ with

```math
\phi_a(m)=a\cdot\theta_km+\frac N2\mu_a\Bigl(\frac mN-z_k\Bigr)^2-\frac{2p}\pi(m+1),
```

```math
\phi_a(m+1)-\phi_a(m)=a\cdot\theta_k-\frac{2p}\pi+\mu_a\Bigl(\frac mN-z_k\Bigr)+\frac{\mu_a}{2N}.\tag{13}
```

The increments are monotone in $`m`$. When $`x=m/N`$ runs through the block, $`a\cdot\theta_k+\mu_a(x-z_k)`$ runs through the arc $`I_a(\theta_k,\ell_k)`$. So if $`f`$ is not in this arc, the increments stay at distance at least $`c`$ from all integers for large $`n`$. We call the mode nonresonant in block $`k`$. If $`f`$ is in the arc, it is an interior point, and there is exactly one $`x_*`$ in the interior of the block at which $`a\cdot\theta_k-2p/\pi+\mu_a(x_*-z_k)`$ is an integer $`i_*`$. As $`w_a\ell_k\lt 1`$, the increments keep a distance at least $`c`$ from the other integers.

The entry $`(B_m)_{12}`$ is a linear combination of $`e((a+a')\cdot(\theta_km+\frac N2v(\frac mN-z_k)^2)-\frac{2p}\pi(m+1))`$ with $`a,a'\in\mathcal A`$. If $`(a+a')\cdot v\ne0`$, Lemma 8 applies. If $`(a+a')\cdot v=0`$, the phase is linear with an increment that is not an integer, by the choice of $`p`$, and the sums are bounded. So for all intervals $`J`$ inside one block

```math
\Bigl|\sum_{m\in J}h^2(B_m)_{12}\Bigr|\le Ch^2\sqrt N\le Ch.\tag{14}
```

**Lemma 9 (stretches without resonance).** Let $`J=\{M,\dots,M'\}`$ lie in one block, and let $`S_M,\dots,S_{M'+1}`$ be off-diagonal Hermitian matrices with $`S_{m+1}-S_m=hA_m`$ and $`\|S_m\|\le1`$. Put

```math
\omega=h+\sum_{m\in J}(h\|S_m\|^2+h^2\|S_m\|).
```

If $`\omega\le1`$, then $`V_{M'}\cdots V_M=e^{S_{M'+1}}(I+X)\Delta e^{-S_M}`$ with a diagonal unitary $`\Delta`$ and $`\|X\|\le C\omega`$.

*Proof.* Put $`W_m=e^{-S_{m+1}}V_me^{S_m}`$. The exponential of an off-diagonal Hermitian $`2\times2`$ matrix lies in $`\mathcal G`$, so $`W_m\in\mathcal G`$. Expand $`W_m`$ in $`S_m`$, $`hA_m`$ and $`V_m-I`$, using $`S_{m+1}=S_m+hA_m`$. The first-order terms are $`-S_{m+1}+hA_m+S_m=0`$. The second-order terms are $`h^2B_m`$ and products of two of the off-diagonal matrices $`S_m,A_m`$, and such products are diagonal. The function

```math
(S,A,Q)\mapsto e^{-S-A}(I+A+Q)e^{S}
```

is analytic and equals $`I`$ for $`A=Q=0`$. So every term of its power series contains $`A`$ or $`Q`$ (here $`A=hA_m`$ and $`Q=V_m-I-hA_m=O(h^2)`$). Hence the terms not yet listed are at most $`C(h\|S_m\|^2+h^2\|S_m\|+h^3)=:r_m`$. Write $`\alpha_m,\beta_m`$ for the entries of $`W_m`$ as in (1). We obtain

```math
\beta_m=h^2(B_m)_{12}+O(r_m),\qquad|\alpha_m-1|\le C(h^2+h\|S_m\|).
```

Since $`|\alpha_m|^2=1+|\beta_m|^2`$, $`\bigl||\alpha_m|-1\bigr|\le|\beta_m|^2\le C(h^4+r_m^2)\le C(h^3+r_m)`$. Let $`\Delta_m=\operatorname{diag}(\alpha_m/|\alpha_m|,\bar\alpha_m/|\alpha_m|)`$, and let $`N_m`$ be the off-diagonal part of $`h^2B_m`$, in the form 
```math
\begin{pmatrix}0&\nu\\\bar\nu&0\end{pmatrix}.
```
Then

```math
W_m=\Delta_m+N_m+E_m,\qquad\|E_m\|\le Cr_m,\qquad\|\Delta_m-I\|\le C(h^2+h\|S_m\|).
```

(The off-diagonal entries of a matrix in $`\mathcal G`$ are conjugate, so the lower one is covered too.) Let $`\Sigma_m=\sum_{M\le j\lt m}N_j`$. By (14) $`\|\Sigma_m\|\le Ch`$. For large $`n`$ we have $`\|\Sigma_m\|\le\frac12`$ and

```math
(I+\Sigma_{m+1})^{-1}W_m(I+\Sigma_m)=\Delta_m+(I+\Sigma_{m+1})^{-1}\bigl[W_m(I+\Sigma_m)-(I+\Sigma_{m+1})\Delta_m\bigr].
```

The bracket equals $`N_m(I-\Delta_m)+(\Delta_m\Sigma_m-\Sigma_m\Delta_m)+N_m\Sigma_m+E_m(I+\Sigma_m)`$. The commutator is unchanged if $`\Delta_m`$ is replaced by $`\Delta_m-I`$. So the bracket is at most

```math
C\bigl[(h^2+h)\,\|\Delta_m-I\|+h^3+r_m\bigr]\le C\bigl[h^3+h^2\|S_m\|+r_m\bigr].
```

The sum over $`m\in J`$ is at most $`C\omega`$, since $`|J|\le h^{-2}`$. The factors $`\Delta_m`$ are unitary. Expanding the product of the factors $`\Delta_m+(\text{error})`$ shows that it differs from $`\Delta=\prod\Delta_m`$ by at most $`e^{C\omega}-1\le C\omega`$. The factors $`I+\Sigma`$ at the two ends are $`I+O(h)`$. Undoing the changes of basis gives the statement, because $`(I+Y)\Delta(I+Y')=(I+Y+\Delta Y'\Delta^{-1}+Y\Delta Y'\Delta^{-1})\Delta`$. ∎

**Blocks without resonance.** If all modes are nonresonant in block $`k`$, take $`S_m=\sum_{j\lt m}hA_j`$ (sum from the first index of the block). By Lemma 7 $`\|S_m\|\le Ch`$. So $`\omega\le Ch`$, and the product over the block is $`(I+O(h))\Delta(I+O(h))`$. On the part $`m/N\ge x_K`$ and on the last bond for odd $`n`$ the steps are the identity. If no arc contains $`f`$, the whole product is a finite product of such factors, so $`|\alpha|\to1`$ and $`T_n'(p)\to1`$. This proves the first statement.

**The resonant block, tails.** Let now $`(k,a)`$ be the only pair whose arc contains $`f`$, with $`x_*`$ as above. Let $`R\ge1`$. Split the block into the centre $`|m-Nx_*|\le R/h`$ and a left and a right tail. For large $`n`$ the centre is inside the block. On the left tail take $`S_m=\sum_{j\lt m}hA_j`$ from the start of the block. For $`j\lt m`$ the increments (13) of the mode $`a`$ have distance at least $`c|x_*-\frac mN|`$ from the integers, for large $`n`$, because the term $`\mu_a/(2N)`$ is smaller than half of $`w_a|x_*-\frac mN|`$. Lemma 7 gives

```math
\|S_m\|\le C\Bigl(h+\frac h{|x_*-m/N|}\Bigr).
```

On the right tail take $`S_m=-\sum_{j\ge m}hA_j`$ to the end of the block and get the same bound. (At the index next to the centre the distance changes by at most $`1/N`$, which only changes $`C`$.) On the tails $`|x_*-\frac mN|\ge R/(hN)\ge2Rh`$. So $`\|S_m\|\le C/R+Ch`$, and

```math
\sum h^2\|S_m\|\le Ch\log(n+1),\qquad\sum h\|S_m\|^2\le Ch+Ch^3N^2\sum_{j\ge R/h}\frac1{j^2}\le Ch+\frac CR .
```

In Lemma 9 this gives $`\omega\le C/R+Ch\log(n+1)`$. For $`R\ge R_0`$ and large $`n`$ the hypotheses $`\|S_m\|\le1`$ and $`\omega\le1`$ hold. So each tail has a product $`(I+X)\Delta(I+X')`$ with a diagonal unitary $`\Delta`$ and $`\limsup_n(\|X\|+\|X'\|)\le C/R`$.

**The resonant block, centre.** For the other modes let $`S^\circ_m`$ be the partial sums from the start of the centre of their part of $`hA_j`$. By Lemma 7 $`\|S^\circ_m\|\le Ch`$. So $`e^{-S^\circ_{m+1}}V_me^{S^\circ_m}=I+hA^{(a)}_m+O(h^2)`$, where $`A_m^{(a)}`$ contains only the mode $`a`$ in its upper entry. As a function of the real variable $`m`$, $`\phi_a`$ is a quadratic polynomial with second derivative $`\mu_a/N`$ and first derivative $`i_*`$ at $`m=Nx_*`$. So $`\phi_a(m)=\text{const}+i_*m+\frac{\mu_a}{2N}(m-Nx_*)^2`$. With $`t_m=(m-Nx_*)h`$ we get

```math
(A^{(a)}_m)_{12}=2bc_ae^{i\gamma_n}e^{i\beta_nt_m^2/2},\qquad\beta_n=\frac{2\pi\mu_a}{Nh^2}\to\beta=4\pi\mu_a .
```

If $`c_a=0`$, the centre product tends to $`I`$ and $`T_n'(p)\to1`$ as claimed. Let $`c_a\ne0`$. Conjugation with a constant diagonal unitary removes the phases of $`c_a`$ and $`e^{i\gamma_n}`$. The $`t_m`$ have spacing $`h`$ and fill $`[-R,R]`$. So the centre product converges, up to this conjugation and factors $`I+O(h)`$, to the transfer matrix $`Y_R`$ from $`t=-R`$ to $`t=R`$ of

```math
\dot x=Ge^{i\beta t^2/2}y,\qquad\dot y=Ge^{-i\beta t^2/2}x,\qquad G=2b|c_a| .\tag{15}
```

Indeed, each step differs from the step of (15) by $`O_R(h^2)+O_R(h|\beta_n-\beta|)`$, there are $`O(R/h)`$ steps, and all products are bounded for fixed $`R`$.

**The crossing.** Assume $`\beta\gt 0`$. For $`\beta\lt 0`$ take complex conjugates, which does not change moduli. Let $`U(t)`$ be the fundamental matrix of (15) with $`U(0)=I`$, and let $`(x,y)`$ be its first column. If $`(x(t),y(t))`$ solves (15), so does $`(x(-t),-y(-t))`$. So $`U(-t)=JU(t)J`$ with $`J=\operatorname{diag}(1,-1)`$, and $`Y_R=U(R)JU(R)^{-1}J`$. As $`U(R)\in\mathcal G`$, the upper left entry of $`Y_R`$ is $`|x(R)|^2+|y(R)|^2=2|x(R)|^2-1`$. Eliminating $`y`$ gives $`\ddot x-i\beta t\dot x-G^2x=0`$ with $`x(0)=1`$, $`\dot x(0)=0`$. With $`\rho=G^2/(2\beta)`$ the solution is Kummer's function $`x(t)={}_1F_1(-i\rho;\frac12;i\beta t^2/2)`$. By DLMF 13.7.2 with $`\operatorname{ph}z=\pi/2`$ and $`z=i\beta t^2/2`$

```math
x(t)=\frac{\Gamma(\frac12)}{\Gamma(\frac12+i\rho)}e^{\pi\rho}z^{i\rho}(1+O(|z|^{-1}))+O(|z|^{-1/2}).
```

Here $`|z^{i\rho}|^2=e^{-\pi\rho}`$ and $`|\Gamma(\frac12+i\rho)|^2=\pi/\cosh\pi\rho`$. So

```math
\alpha(Y_R)\to2e^{\pi\rho}\cosh\pi\rho-1=e^{2\pi\rho}=e^{\pi G^2/\beta}\qquad(R\to\infty).\tag{16}
```

In particular $`\|Y_R\|\le2|\alpha(Y_R)|`$ is bounded in $`R`$.

**Conclusion.** The full product is $`\Delta_1(I+X_1)C_{n,R}(I+X_2)\Delta_2`$, where $`C_{n,R}`$ is the centre product, $`\Delta_1,\Delta_2`$ are diagonal unitaries and $`\limsup_n(\|X_1\|+\|X_2\|)\le C/R`$. (The finitely many other blocks give factors $`I+o(1)`$ between diagonal unitaries. Diagonal unitaries can be moved outwards, which only conjugates the small matrices.) The factors $`\Delta_1,\Delta_2`$ do not change the modulus of the upper left entry. So all limit points of $`|\alpha|`$ as $`n\to\infty`$ differ from $`|\alpha(Y_R)|`$ by at most $`C/R`$ for every $`R\ge R_0`$. Let $`R\to\infty`$. By (16) $`|\alpha|\to e^{\pi G^2/|\beta|}`$ and

```math
T'_n(p)\to e^{-2\pi G^2/|\beta|}=\exp\Bigl(-\frac{2\pi\cdot4b^2|c_a|^2}{4\pi w_a}\Bigr)=\exp\Bigl(-2b^2\frac{|c_a|^2}{w_a}\Bigr).\ \ ∎
```

## 7. Part (ii): the construction at $`B=\sqrt{2\log2}`$

It is enough to treat $`B=\sqrt{2\log2}`$, since $`S_n(B)`$ is nondecreasing in $`B`$ and at most $`\log2`$. Let $`b=B/2`$, so $`2b^2=\log2`$.

Let $`0\lt \delta\lt 1/20`$. Take $`F,\mathcal A,v,w_a,c_a`$ from Lemma 4 and put $`W=\sum_aw_a`$, $`K^2=K_\delta^2`$, $`E=(1-3\delta)^2`$. By (7) $`E\le\sum|c_a|^2\le K^2W`$, so $`E/K^2\le W\lt 1`$. Take blocks from Lemma 5 with $`\varepsilon=\delta`$ and place them side by side in $`[0,1]`$, which defines $`x_0,\dots,x_K`$. Here $`w_a\ell_k\lt 1`$. Let (5) and (12) define the contact for every $`n\ge2`$. As $`|F|\le1`$,

```math
0\le-\log a_j\le2bh=\sqrt{2\log2}\;n^{-1/2}\qquad(1\le j\le n),
```

so the contact is allowed.

*Good frequencies.* Let $`\eta=\sqrt{K^2-E}`$, which tends to $`0`$ with $`\delta`$. Let $`\delta`$ be so small that $`\eta\lt 1`$. Call a mode bad if $`|c_a|^2/w_a\lt 1-\eta`$. All terms of $`\sum_a(K^2w_a-|c_a|^2)\le K^2-E=\eta^2`$ are nonnegative, and a bad mode contributes at least $`(K^2-1+\eta)w_a\ge\eta w_a`$. So the bad modes have total width at most $`\eta`$, and their arcs in all blocks have total length at most $`\eta`$. By Lemma 5 the set $`\mathcal F`$ of $`f\in\mathbb T`$ that lie in exactly one arc, belonging to a mode that is not bad, satisfies

```math
|\mathcal F|\ge\frac E{K^2}-4\delta-\eta=:1-\epsilon(\delta),\qquad\epsilon(\delta)\to0\quad(\delta\to0).
```

*Entropy.* The map $`p\mapsto2p/\pi`$ mod $`1`$ sends the normalized Lebesgue measure on $`(0,\pi)`$ to that of $`\mathbb T`$. So the set $`\mathcal P`$ of $`p`$ with $`2p/\pi\in\mathcal F`$ has measure at least $`\pi(1-\epsilon(\delta))`$. By Theorem 6, for all but finitely many $`p\in\mathcal P`$ the limit of $`T_n'(p)`$ exists and lies in $`[2^{-K^2},2^{-(1-\eta)}]`$. By Lemma 1 $`T_n(k(p))`$ has the same limit. Substitute $`k=k(p)`$ in $`S`$, where $`\sin k\,dk=\lambda\sin p\,dp`$ and $`\lambda=e^{-bh}\to1`$. With $`H\ge0`$ and dominated convergence

```math
\liminf_{n\to\infty}S_n(B)\ge\liminf_{n\to\infty}\frac\lambda2\int_{\mathcal P}H(T_n(k(p)))\sin p\,dp\ge H_{\min}(\delta)\Bigl(1-\frac\pi2\epsilon(\delta)\Bigr),
```

where $`H_{\min}(\delta)=\min\{H(2^{-K^2}),H(2^{-(1-\eta)})\}`$ is the minimum of the concave function $`H`$ on that interval. The left side does not depend on $`\delta`$. As $`\delta\to0`$, $`K^2\to1`$, $`\eta\to0`$ and $`H_{\min}(\delta)\to H(\frac12)=\log2`$. So $`\liminf S_n(B)\ge\log2`$, and $`S_n(B)\le\log2`$ always. ∎

Parts (i) and (ii) show that $`\{B\gt 0:S_n(B)\to\log2\}=[\sqrt{2\log2},\infty)`$, so $`B_*=\sqrt{2\log2}`$.

## 8. Remarks

- The proof fixes $`\delta`$ first and lets $`n\to\infty`$ afterwards. It gives contacts for every large $`n`$, but no rate of convergence in $`n`$, and the number of modes grows very fast as $`\delta\to0`$.
- At the exact band edges, at the endpoints of arcs and at finitely many other momenta nothing is claimed. These momenta do not matter for $`S`$.
- The proof of (ii) uses $`2p/\pi`$ mod $`1`$, so each frequency serves the two momenta $`p`$ and $`p+\pi/2`$ at once. This is an effect of the bond pairs.
