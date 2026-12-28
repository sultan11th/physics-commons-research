# One nuclear forward intensity trace has the resolution order of the complex field

## 0. Statement

$`\mu,\nu`$ are Borel probabilities on $`[-1,1]`$ with mean zero. For $`0\le t\le1`$ let $`\phi_\mu(t)=\int e^{-ixt}d\mu(x)`$, $`B_\mu=\sum_{k\ge1}\frac{(-1)^{k-1}}{k!}\phi_\mu^{*k}`$ with causal convolution, and $`I_\mu=|B_\mu|^2`$. Let $`\check\nu`$ be the reflection of $`\nu`$ in zero, $`d(\mu,\nu)=\min\{W_1(\mu,\nu),W_1(\mu,\check\nu)\}`$, and

```math
\Omega(\epsilon)=\sup\{d(\mu,\nu):\ \sup_{[0,1]}|I_\mu-I_\nu|\le\epsilon\},\qquad L=\log(1/\epsilon).
```

Write $`m_j(\mu)=\int x^jd\mu`$. All logarithms are natural.

**Theorem 1 (upper bound, the question).** $`\Omega(e^{-L})\le 2\cdot10^{11}\,\frac{\log L}{L}`$ for all $`L\ge2`$. So the answer to the question is yes.

**Theorem 2 (lower bound).** $`\liminf_{L\to\infty}\Omega(e^{-L})\,\frac{L}{\log L}\ge2`$. The pairs are those of the proposers (issue 11110). Only the constant is written out here.

**Theorem 3 (moments from intensity).** For every integer $`N\ge2`$ and all admissible $`\mu,\nu`$ the bound $`\sup_{[0,1]}|I_\mu-I_\nu|\le\exp(-2\cdot10^9N\log N)`$ implies that, for $`\nu'=\nu`$ or for $`\nu'=\check\nu`$, one has $`|m_j(\mu)-m_j(\nu')|\lt e^{-2N}`$ for all $`0\le j\le N`$.

The constants are not optimized. Since $`d\le2`$ always, Theorem 1 says something only when $`L/\log L\gt 10^{11}`$, that is for $`L`$ above about $`2.86\cdot10^{12}`$. It settles the order. It is not a usable bound at laboratory accuracy.

**Relation to the open statement in the source.** Section 23 of the proposers' analysis says: "One sufficient improvement in §§11–12 would be a way to recover low moments through order $`N`$ up to a common reflection from accuracy $`e^{-C N\log N}`$, to within tolerance $`e^{-cN}`$ with $`c`$ large enough for §8." Theorem 3 is this statement with $`C=2\cdot10^9`$ and $`c=2`$. Lemma 4 below shows that $`c=2`$ is large enough.

**Plan.** The problem reduces to a bilinear form $`\mathcal B(u,v)`$ of two odd power series (sections 1, 2, due to the proposers in coefficient norms, done here pointwise on complex segments). The danger is cancellation in $`\mathcal B(u,v)`$. We find a scale $`|t|\ge N^{-C}`$ at which both series grow almost like pure powers. There a rising sun argument gives a complex point $`t`$ at which both series have a record along the segment $`[0,t]`$. At such a point $`\mathcal B(u,v)(t)`$ cannot cancel and the remainder is relatively small.

## 1. Notation and size of the series

All time functions extend to entire functions of $`t\in\mathbb C`$. Write $`\phi_\mu=X_\mu+iY_\mu`$ with $`X_\mu(t)=\int\cos(xt)d\mu`$ and $`Y_\mu(t)=-\int\sin(xt)d\mu`$. These have real Taylor coefficients, $`X_\mu`$ is even, $`Y_\mu`$ is odd, $`X_\mu(0)=1`$, and $`Y_\mu=O(t^3)`$ since the mean is zero. Let $`\overline{\phi_\mu}=X_\mu-iY_\mu`$ (as entire functions) and $`\overline{B_\mu}`$ the same series as $`B_\mu`$ in $`\overline{\phi_\mu}`$. Then $`I_\mu=B_\mu\overline{B_\mu}`$ is entire and agrees with $`|B_\mu|^2`$ for real $`t`$. Put

```math
e=X_\mu-X_\nu,\quad u=Y_\mu-Y_\nu,\quad v=Y_\mu+Y_\nu .
```

Replacing $`\nu`$ by $`\check\nu`$ keeps $`e`$ and exchanges $`u`$ and $`v`$. With $`\Delta I=I_\mu-I_\nu`$ let $`A`$ be the even part of $`\Delta I`$ and $`tC_1(t)`$ its odd part. Let

```math
(f\diamond g)(t)=\int_0^1f(st)g((1-s)t)\,ds,\qquad (Jf)(t)=\int_0^1f(st)\,ds .
```

For fixed $`t\ne0`$ and entire $`f`$ let $`\|f\|=\|f\|_t=\sup_{0\le s\le1}|f(st)|`$ be the norm on the segment $`[0,t]`$. Let $`r=|t|\le1`$. Then

```math
\|X_\mu-1\|\le\cosh r-1\le\xi r^2,\quad \|X_\mu\|\le M,\quad \|Y_\mu\|\le\sinh r-r\le y\,r^3,\tag{1.1}
```

with $`M=\cosh1`$, $`\xi=\cosh1-1`$, $`y=\sinh1-1`$. In particular $`\|u\|,\|v\|\le2y\le1`$. Put $`D=\|e\|+\|u\|\|v\|`$.

For $`k\ge1`$ define the multilinear map

```math
T_k(f_1,\dots,f_k)(t)=\int_{s_i\ge0,\ \sum s_i=1}\prod_i f_i(s_it)\,ds_1\cdots ds_{k-1}.
```

The simplex has volume $`1/(k-1)!`$, so $`\|T_k(f_1,\dots,f_k)\|\le\frac1{(k-1)!}\prod\|f_i\|`$. Also $`T_1f=f`$ and $`T_2(f,g)=f\diamond g`$. Scaling the convolution integral gives $`f_1*\cdots*f_k=t^{k-1}T_k(f_1,\dots,f_k)`$, first for real $`t\gt 0`$ and then as entire functions. Hence

```math
I_\mu=\sum_{j,k\ge1}\frac{(-1)^{j+k}}{j!\,k!}\,t^{j+k-2}\,T_j(\phi_\mu,\dots,\phi_\mu)\,T_k(\overline{\phi_\mu},\dots,\overline{\phi_\mu}).\tag{1.2}
```

## 2. Reduction to a bilinear form

**Lemma 1.** For $`0\lt |t|=r\le1`$, in the norm on $`[0,t]`$,

```math
\|A-2e-uv\|\le K_Ar^2D,\qquad \|C_1+(1+2J)e-u\diamond v+uJv+vJu\|\le K_Cr^2D,
```

with $`K_A\le78`$ and $`K_C\le59`$.

*Proof.* Insert $`\phi=X+iY`$ in (1.2) and expand each slot. A term with $`n=j+k`$ slots of which $`q`$ carry $`Y`$ has parity $`(-1)^{n-2+q}`$ in $`t`$. If $`q=\alpha+\beta`$ with $`\alpha`$ of the $`Y`$ slots in $`T_j`$ and $`\beta`$ in $`T_k`$, the term has the factor $`i^{\alpha}(-i)^{\beta}`$ and the matching term of the pair $`(k,j)`$ has the factor $`(-i)^\alpha i^\beta`$ (for $`j=k`$ match inside the pair, by commuting the two factors). The two factors add up to zero when $`q`$ is odd. So only even $`q`$ remain. Hence $`A`$ collects the even $`n`$ and $`tC_1`$ the odd $`n`$.

*One slot pattern.* Take a pattern with $`p`$ slots $`X`$ and $`q`$ slots $`Y`$, $`q`$ even, $`p+q=n`$, and take the difference between $`\mu`$ and $`\nu`$. Change the $`X`$ slots one at a time, with $`Y_\mu`$ in the $`Y`$ slots. This costs at most $`p\|e\|M^{n-1}`$ (note $`\|Y\|\le1\le M`$). Then the $`X`$ slots carry $`X_\nu`$ and the $`Y`$ slots change from $`Y_\mu=(v+u)/2`$ to $`Y_\nu=(v-u)/2`$. Expanding, this difference is $`2^{-q}\sum_S(1-(-1)^{|S|})(\dots)`$ where $`S`$ is the set of slots that carry $`u`$. Only odd $`|S|`$ survive. As $`q`$ is even, both $`u`$ and $`v`$ then occur. There are $`2^{q-1}`$ such sets when $`q\ge2`$, each with factor $`2`$, and $`\|u\|,\|v\|\le1`$, so the cost is at most $`M^{p}\|u\|\|v\|`$. Together one pattern costs at most $`nM^{n-1}D`$, times the norm $`\frac1{(j-1)!(k-1)!}`$ of the multilinear form.

*Terms with $`n\ge4`$.* There are $`2^{n-1}`$ patterns with $`q`$ even. So all even $`n\ge4`$ contribute to $`A`$ at most

```math
D\sum_{n\ge4,\ n\text{ even}}r^{n-2}\sum_{j+k=n}\frac{2^{n-1}nM^{n-1}}{j!\,k!\,(j-1)!\,(k-1)!},
```

and here $`r^{n-2}\le r^2`$. The odd $`n\ge5`$ contribute to $`C_1`$ the same expression with $`r^{n-3}\le r^2`$.

*Term $`n=2`$.* It is $`\phi\overline\phi=X^2+Y^2`$. Its difference is $`e(X_\mu+X_\nu)+uv=2e+uv+e(X_\mu+X_\nu-2)`$, and the last part is at most $`2\xi r^2\|e\|`$.

*Terms $`n=3`$.* The pairs $`(1,2)`$ and $`(2,1)`$, divided by $`t`$, give $`-\frac12[\phi(\overline\phi\diamond\overline\phi)+\overline\phi(\phi\diamond\phi)]=-X(X\diamond X)+X(Y\diamond Y)-2Y(X\diamond Y)`$. Take differences.
- $`X(X\diamond X)`$. Changing one slot at a time gives $`e(X_\mu\diamond X_\mu)+X_\nu(e\diamond X_\mu)+X_\nu(X_\nu\diamond e)`$. Replacing the remaining $`X`$ by $`1`$ gives $`e+2Je`$, with error at most $`3\|e\|((1+\xi r^2)^2-1)\le3(2\xi+\xi^2)r^2\|e\|`$.
- $`Y\diamond Y`$ has difference $`\frac14[(v+u)\diamond(v+u)-(v-u)\diamond(v-u)]=u\diamond v`$, since $`\diamond`$ is commutative. The rest $`(X-1)(Y\diamond Y)`$ has difference at most $`\|e\|y^2r^6+\xi r^2\|u\|\|v\|`$.
- $`2Y(1\diamond Y)=2YJY`$ has difference $`\frac12[(v+u)(Jv+Ju)-(v-u)(Jv-Ju)]=uJv+vJu`$. The rest $`2Y((X-1)\diamond Y)`$ has difference at most $`2\|e\|y^2r^6+2\xi r^2\|u\|\|v\|`$.

So one may take

```math
K_A=2\xi+\sum_{n\ge4\text{ even}}\sum_{j+k=n}\frac{2^{n-1}nM^{n-1}}{j!k!(j-1)!(k-1)!},\quad K_C=3(2\xi+\xi^2)+3y^2+\sum_{n\ge5\text{ odd}}\sum_{j+k=n}\frac{2^{n-1}nM^{n-1}}{j!k!(j-1)!(k-1)!}.
```

(The coefficient $`3\xi`$ of $`\|u\|\|v\|`$ is below $`3(2\xi+\xi^2)`$.) Interval arithmetic gives $`K_A\le78`$, $`K_C\le59`$. For the tail use $`\sum_{j+k=n}\frac1{j!k!(j-1)!(k-1)!}\le\frac{2^n}{n!}\cdot\frac{2^{n-2}}{(n-2)!}`$. $`\square`$

**Lemma 2.** Let $`C_2=C_1+(\tfrac12+J)A`$ and $`\mathcal B(u,v)=\tfrac12uv+J(uv)+u\diamond v-uJv-vJu`$. For $`0\lt |t|=r\le1`$, $`|C_2(t)-\mathcal B(u,v)(t)|\le K_2r^2D`$ with $`K_2=K_C+\frac32K_A\le174`$. On monomials, $`\mathcal B(t^k,t^l)=b_{kl}t^{k+l}`$ with

```math
b_{kl}=\frac12+\frac1{k+l+1}+\frac{k!\,l!}{(k+l+1)!}-\frac1{k+1}-\frac1{l+1},\qquad \frac1{12}\le b_{kl}\le0.65\quad(k,l\ge3\text{ odd}).
```

*Proof.* $`(\frac12+J)(2e+uv)=(1+2J)e+\frac12uv+J(uv)`$, so the $`e`$ terms cancel. The operator $`\frac12+J`$ has norm at most $`\frac32`$. The multipliers follow from $`\int_0^1s^k(1-s)^lds=\frac{k!l!}{(k+l+1)!}`$. If $`k=l=3`$ then $`b_{33}=\frac3{20}`$. Otherwise one index is at least $`5`$ and $`b_{kl}\gt \frac12-\frac14-\frac16=\frac1{12}`$. Upper bound: $`b_{kl}\le\frac12+\frac17+\frac1{140}=0.65`$, because $`\frac{k!l!}{(k+l+1)!}`$ decreases in each index. $`\square`$

Lemmas 1 and 2 are pointwise. For a disc $`|t|\le r`$ write $`M_f(r)=\max_{|t|\le r}|f|=\max_{|t|=r}|f|`$. Applying Lemma 1 to every $`t`$ in the disc gives

```math
M_{A-2e-uv}(r)\le K_Ar^2\,(M_e(r)+M_u(r)M_v(r)).\tag{2.1}
```

## 3. From the data to the unit disc, and from moments to $`W_1`$

**Lemma 3.** Let $`L\ge10^9`$. The bound $`\sup_{[0,1]}|\Delta I|\le e^{-L}`$ implies $`|A(t)|\le e^{-L/2}`$, $`|C_1(t)|\le e^{-L/2}`$ and $`|C_2(t)|\le\frac52e^{-L/2}`$ for all $`|t|\le1`$.

*Proof.* The coefficient of $`t^{n}`$ in $`\phi^{*k}`$ is a sum over $`j_1+\dots+j_k=n-k+1`$ of $`\prod(-i)^{j_i}m_{j_i}/n!`$. There are $`\binom n{k-1}`$ terms, so $`|B_\mu^{(n)}(0)|\le\sum_k\binom n{k-1}/k!\le2^n`$. By the product rule $`|I_\mu^{(n)}(0)|\le\sum_i\binom ni2^n=4^n`$. Thus $`|\Delta I^{(n)}(0)|\le2\cdot4^n`$.

Let $`m=\lfloor L/20\rfloor\ge6`$ and let $`p`$ be the Taylor polynomial of $`\Delta I`$ of degree $`m`$. The sum of moduli of the later coefficients is at most $`\tau=4\cdot4^{m+1}/(m+1)!`$, since the ratio of consecutive bounds is at most $`4/(m+2)\le\frac12`$. So $`|p(j/m)|\le e^{-L}+\tau`$ for $`0\le j\le m`$. The Lagrange basis polynomial $`\prod_{i\ne j}\frac{mx-i}{j-i}`$ has coefficient norm (sum of moduli) at most $`\frac{(2m)^m}{j!(m-j)!}`$. The sum over $`j`$ is $`(4m)^m/m!\le(4e)^m`$, with $`e=\exp(1)`$ here. Hence the coefficient norm of $`\Delta I`$ is at most $`(4e)^m(e^{-L}+\tau)+\tau`$. Here $`(4e)^m\le e^{0.12L}`$, since $`\frac{\log(4e)}{20}\le0.12`$. By $`(m+1)!\ge(\frac{m+1}e)^{m+1}`$ and $`z=m+1\ge\frac L{20}\ge5\cdot10^7`$, $`\log\tau\le\log4-z\log\frac z{4e}\le\log4-15.3\cdot\frac L{20}`$. So $`\tau\le4e^{-0.765L}`$, and the coefficient norm is at most $`e^{-0.88L}+4e^{-0.645L}+4e^{-0.765L}\le9e^{-0.645L}\le e^{-L/2}`$.

Therefore $`|\Delta I|\le e^{-L/2}`$ on the closed unit disc. The even part $`A`$ and the odd part $`tC_1`$ satisfy the same bound. On $`|t|=1`$ this gives $`|C_1|\le e^{-L/2}`$, and the maximum principle extends it to the disc. Finally $`|C_2|\le|C_1|+\frac12|A|+\sup|A|`$. $`\square`$

**Lemma 4.** For probabilities $`\mu,\nu`$ on $`[-1,1]`$ and $`N\ge2`$,

```math
W_1(\mu,\nu)\le\frac{77}N+3.5\,(1+\sqrt2)^N\max_{0\le j\le N}|m_j(\mu)-m_j(\nu)| .
```

Consequently, if $`W_1(\mu,\nu)\gt 78/N`$ then $`|m_j(\mu)-m_j(\nu)|\ge e^{-2N}`$ for some $`j\le N`$.

*Proof.* By duality $`W_1=\sup\int f\,d(\mu-\nu)`$ over $`1`$-Lipschitz $`f`$ with $`f(0)=0`$, so $`|f|\le1`$. The function $`g(\theta)=f(\cos\theta)`$ is even, $`2\pi`$-periodic and $`1`$-Lipschitz. Let $`k=\lfloor N/2\rfloor+1`$ and let $`\kappa`$ be $`(\sin(k\theta/2)/\sin(\theta/2))^4`$ divided by its integral over $`[-\pi,\pi]`$. This is a nonnegative even trigonometric polynomial of degree $`2k-2\le N`$. So $`g*\kappa=P(\cos\theta)`$ with an algebraic polynomial $`P`$ of degree at most $`N`$, $`|P|\le1`$ on $`[-1,1]`$, and $`|f-P|\le\int|\theta|\kappa(\theta)d\theta`$. Since $`|\sin(\theta/2)|\ge|\theta|/\pi`$, the quotient is at most $`\min(k,\pi/|\theta|)`$, and

```math
\int_{-\pi}^{\pi}|\theta|\min(k,\pi/|\theta|)^4d\theta\le2\Big(k^4\frac{\pi^2}{2k^2}+\pi^4\frac{k^2}{2\pi^2}\Big)=2\pi^2k^2 .
```

For $`|\theta|\le\pi/k`$ one has $`|\sin(k\theta/2)|\ge k|\theta|/\pi`$ and $`|\sin(\theta/2)|\le|\theta|/2`$, so the unnormalized integral is at least $`\frac{2\pi}k(\frac{2k}\pi)^4=\frac{32k^3}{\pi^3}`$. Hence $`|f-P|\le\frac{2\pi^5}{32k}\le\frac{\pi^5}{8N}`$, and $`\int(f-P)d(\mu-\nu)\le\frac{\pi^5}{4N}\le\frac{77}N`$.

Write $`P=\sum_{j\le N}a_jT_j`$ with Chebyshev polynomials. Then $`|a_j|\le2`$. The recursion $`T_{j+1}=2xT_j-T_{j-1}`$ shows that the sum of moduli of the coefficients of $`T_j`$ is at most $`(1+\sqrt2)^j`$ (it is at most $`c_j`$ with $`c_0=c_1=1`$, $`c_{j+1}=2c_j+c_{j-1}`$, and $`1+\sqrt2`$ solves $`z^2=2z+1`$). So the coefficients of $`P`$ have sum of moduli at most $`2\sum_{j\le N}(1+\sqrt2)^j\le\frac{2(1+\sqrt2)}{\sqrt2}(1+\sqrt2)^N\le3.5(1+\sqrt2)^N`$. This proves the inequality.

If all differences are below $`e^{-2N}`$ then $`W_1\le\frac{77}N+3.5(1+\sqrt2)^Ne^{-2N}\le\frac{78}N`$, because $`3.5N(1+\sqrt2)^N\le e^{2N}`$ for $`N\ge2`$. (It holds at $`N=2`$. From $`N`$ to $`N+1`$ the left side grows by at most $`1.5(1+\sqrt2)\lt e^2`$.) $`\square`$

## 4. Sizes, and a window of slow growth

Fix

```math
r_0=\tfrac1{200},\quad x_0=\log r_0,\quad \eta=10^{-7},\quad K=20,\qquad b_N=\tfrac23e^{-2N}\frac{r_0^N}{N!}.
```

Then $`K_Ar_0^2\le\frac12`$ and $`K_2r_0^2\le0.0044`$. For $`f\in\{u,v\}`$, not identically zero, let $`\Lambda_f(x)=\log M_f(e^x)`$. By Hadamard's three circles theorem $`\Lambda_f`$ is convex. Since $`f=O(t^3)`$, the function $`f/t^3`$ is entire and $`\Lambda_f(x)-3x`$ is nondecreasing. So all one-sided derivatives of $`\Lambda_f`$ are at least $`3`$. By (1.1), $`\Lambda_f(0)\le0`$.

**Lemma 5.** Let $`L\ge10^9`$, $`\sup_{[0,1]}|\Delta I|\le e^{-L}`$ and $`N\ge2`$. Suppose that for each of $`\nu'=\nu`$ and $`\nu'=\check\nu`$ there is $`j\le N`$ with $`|m_j(\mu)-m_j(\nu')|\ge e^{-2N}`$. Then one of the following holds.
- (i) $`L\le2\log(2/b_N)`$.
- (ii) $`M_u(r_0)\ge b_N`$ and $`M_v(r_0)\ge b_N`$. Moreover $`M_u(r),M_v(r)\ge\frac{b_N}{2N}r^{2N}`$ for all $`0\lt r\le1`$.

In case (ii) put $`S=\log(1/b_N)/\log200`$ and $`P=\lfloor\log(S^2/9)/\log(1+\eta)\rfloor+1`$. Then there is $`a`$ with $`x_0-12P\le a\le x_0-12`$ such that for both $`f=u`$ and $`f=v`$, with $`\sigma_f`$ the right derivative of $`\Lambda_f`$ at $`a`$,

```math
\sigma_f(x-a)\le\Lambda_f(x)-\Lambda_f(a)\le(1+\eta)\sigma_f(x-a)\qquad(a\le x\le a+12).\tag{4.1}
```

*Proof.* *Sizes.* The Taylor coefficient of $`e`$ at an even $`j`$ is $`\pm(m_j(\mu)-m_j(\nu))/j!`$. At an odd $`j`$ the coefficients of $`u`$ and $`v`$ are $`\pm(m_j(\mu)-m_j(\nu))/j!`$ and $`\pm(m_j(\mu)+m_j(\nu))/j!`$. The last one is the difference for $`\check\nu`$. For even $`j`$ the differences for $`\nu`$ and $`\check\nu`$ agree. Let $`j_1,j_2\le N`$ be the two indices in the hypothesis.

If both are odd, $`u`$ has a coefficient of modulus at least $`e^{-2N}/N!`$ at $`j_1`$ and $`v`$ one at $`j_2`$. By Cauchy's estimate $`M_u(r_0),M_v(r_0)\ge e^{-2N}r_0^N/N!\ge b_N`$.

If one is even, then $`M_e(r_0)\ge e^{-2N}r_0^N/N!=\frac32b_N`$. By (2.1) and $`K_Ar_0^2\le\frac12`$, $`2M_e\le M_A+M_uM_v+\frac12(M_e+M_uM_v)`$ at $`r_0`$, so $`\frac32M_e\le e^{-L/2}+\frac32M_uM_v`$. If $`e^{-L/2}\ge\frac12M_e`$, then $`e^{-L/2}\ge\frac34b_N\ge\frac12b_N`$, which is (i). Otherwise $`M_uM_v\ge\frac23M_e\ge b_N`$, and since both factors are at most one, each is at least $`b_N`$.

*Small radii.* The coefficients of $`f`$ satisfy $`|f_j|\le2/j!`$. Then $`\sum_{j\gt 2N}|f_j|r_0^j\le\frac{4r_0^{2N}}{(2N+1)!}\le\frac{b_N}2`$. Indeed the last inequality is $`12\,(e^2r_0)^NN!\le(2N+1)!`$, and $`e^2r_0\lt 1`$, $`12N!\le(2N+1)!`$ for $`N\ge2`$ (true at $`N=2`$, and the right side grows faster). So $`\sum_{j\le2N}|f_j|r_0^j\ge\frac{b_N}2`$. Only odd $`j`$ with $`3\le j\le2N`$ occur, fewer than $`N`$ of them. So some $`j\le2N`$ has $`|f_j|\ge|f_j|r_0^j\ge\frac{b_N}{2N}`$. Cauchy's estimate gives $`M_f(r)\ge|f_j|r^j\ge\frac{b_N}{2N}r^{2N}`$.

*Window.* By convexity the left derivative of $`\Lambda_f`$ at $`x_0`$ is at most $`\frac{\Lambda_f(0)-\Lambda_f(x_0)}{-x_0}\le\frac{\log(1/b_N)}{\log200}=S`$. Let $`a_i=x_0-12(i+1)`$ for $`0\le i\lt P`$. Write $`n_f^\pm`$ for the one-sided derivatives. Suppose that for every $`i\lt P`$ some $`f`$ has $`n_f^-(a_i+12)\gt (1+\eta)n_f^+(a_i)`$. For the other function the same holds with factor $`1`$ in place of $`1+\eta`$. Since $`n_f^-\le n_f^+`$, the products multiply up and $`S^2\ge n_u^-(x_0)n_v^-(x_0)\ge(1+\eta)^Pn_u^+(a_{P-1})n_v^+(a_{P-1})\ge9(1+\eta)^P`$. This contradicts the choice of $`P`$. (Note $`S\ge n_f^-(x_0)\ge3`$, so $`P\ge1`$.) So for some $`a=a_i`$ both functions satisfy $`n_f^-(a+12)\le(1+\eta)n_f^+(a)`$, and convexity gives (4.1). $`\square`$

## 5. Near-power behaviour on the window

From here on $`a`$ is as in Lemma 5, $`c=a+6`$, and $`f\in\{u,v\}`$, $`\sigma=\sigma_f\ge3`$. We use $`w=x+i\theta=\log t`$. The function $`f(e^w)`$ is entire in $`w`$ and $`2\pi i`$-periodic. On the strip $`a\le x\le a+12`$ put

```math
g_f(w)=12\eta\sigma-h_f(w),\qquad h_f(w)=\log|f(e^w)|-\Lambda_f(a)-\sigma(x-a).
```

By (4.1), $`h_f\le\Lambda_f(x)-\Lambda_f(a)-\sigma(x-a)\le12\eta\sigma`$, so $`g_f\ge0`$. Again by (4.1), on every vertical line the maximum of $`h_f`$ is at least $`0`$. So there is $`w_0`$ with $`\mathrm{Re}\,w_0=c`$ and $`g_f(w_0)\le G:=12\eta\sigma`$.

**Lemma 6.** $`\displaystyle\int_0^{2\pi}\!\!\int_{c-1}^{c+1}g_f\,dx\,d\theta\le137\,G`$ and $`\displaystyle\int_0^{2\pi}\!\!\int_{c-1}^{c+1}|\nabla g_f|\,dx\,d\theta\le87\,G`$.

*Proof.* By periodicity we may integrate over the rectangle $`Q=\{|x-c|\le1,\ |\theta-\mathrm{Im}\,w_0|\le\pi\}`$. Its area is $`4\pi`$ and it lies in the disc of radius $`\sqrt{1+\pi^2}\le\rho:=3.3`$ about $`w_0`$. Move $`w_0`$ to the origin and let $`R=6`$. The open disc $`U`$ of radius $`6`$ lies in the strip. Let $`\zeta_1,\dots,\zeta_m`$ be the zeros of $`f(e^w)`$ in $`U`$ with multiplicity (finitely many). Put

```math
p_\zeta(w)=\log\left|\frac{36-\bar\zeta w}{6(w-\zeta)}\right|,\qquad H=g_f-\sum_jp_{\zeta_j}.
```

Each $`p_\zeta`$ is positive in $`U`$, vanishes on $`\partial U`$ and has the same singularity at $`\zeta`$ as $`g_f`$. So $`H`$ is harmonic in $`U`$. Its lower limits at $`\partial U`$ are nonnegative, since $`g_f\ge0`$ and the finite sum tends to $`0`$. By the minimum principle $`H\ge0`$. Hence

```math
H(0)+\sum_jp_{\zeta_j}(0)=g_f(0)\le G .\tag{5.1}
```

It suffices to prove for $`q=H`$ and for each $`q=p_\zeta`$ that $`\int_Qq\le137\,q(0)`$ and $`\int_Q|\nabla q|\le87\,q(0)`$. Two facts are used. A positive harmonic function $`q`$ on a disc of radius $`R'`$ about $`0`$ satisfies $`q(w)\le\frac{R'+|w|}{R'-|w|}q(0)`$ (Harnack). It also satisfies $`|\nabla q(w)|\le\frac{2q(w)}{R'-|w|}`$ (gradient of the Poisson kernel at the centre of the disc of radius $`R'-|w|`$ about $`w`$).

- $`q=H`$, $`R'=6`$. On $`Q`$, $`q\le\frac{9.3}{2.7}q(0)`$ and $`|\nabla q|\le\frac2{2.7}\cdot\frac{9.3}{2.7}q(0)`$. Multiply by $`4\pi`$.
- $`q=p_\zeta`$, $`|\zeta|\ge5`$. It is positive and harmonic for $`|w|\lt 5`$. So $`q\le\frac{8.3}{1.7}q(0)`$ and $`|\nabla q|\le\frac2{1.7}\cdot\frac{8.3}{1.7}q(0)`$ on $`Q`$. Multiply by $`4\pi`$.
- $`q=p_\zeta`$, $`|\zeta|\lt 5`$. Here $`q(0)=\log\frac6{|\zeta|}\ge\log\frac65`$. On $`Q`$, $`|36-\bar\zeta w|\le36+5\rho`$, so $`q\le\log\frac{36+5\rho}{6|w-\zeta|}`$. Among sets of area $`4\pi`$, the integral of a decreasing function of $`|w-\zeta|`$ is largest for the disc of radius $`2`$ about $`\zeta`$. So $`\int_Qq\le4\pi\left(\log\frac{36+5\rho}{12}+\frac12\right)`$. Also $`|\nabla q|\le\frac1{|w-\zeta|}+\frac5{36-5\rho}`$, and in the same way $`\int_Q\frac1{|w-\zeta|}\le4\pi`$. So $`\int_Q|\nabla q|\le4\pi\left(1+\frac5{36-5\rho}\right)`$. Divide by $`\log\frac65`$.

Interval arithmetic gives these upper values, rounded up.

| $`q`$ | $`\int_Qq\,/\,q(0)`$ | $`\int_Q\lvert\nabla q\rvert\,/\,q(0)`$ |
|---|---|---|
| $`H`$ | 43.29 | 32.07 |
| $`p_\zeta`$, $`\lvert\zeta\rvert\ge5`$ | 61.36 | 72.19 |
| $`p_\zeta`$, $`\lvert\zeta\rvert\lt 5`$ | 136.19 | 86.60 |

All are at most $`137`$ and $`87`$. Sum with (5.1). $`\square`$

**Lemma 7.** There is $`t\in\mathbb C`$ with $`x=\log|t|\in[c-\frac12,c+\frac34]`$ such that for each $`f\in\{u,v\}`$ one of the following holds.
- (H) $`\sigma_f\ge40`$, and with $`s_0=e^{-(x-a)}\le e^{-5.5}`$, $`|f(st)|\le s^{20}|f(t)|`$ for $`s_0\le s\le1`$ and $`|f(st)|\le s_0^{20}|f(t)|`$ for $`0\le s\le s_0`$.
- (L) $`\sigma_f\lt 40`$, and there is an odd $`k\ge3`$ with $`\sum_{j\ne k}|f_j||t|^j\le\varepsilon|f_k||t|^k`$, $`\varepsilon=0.0028`$, $`f_k\ne0`$.

In both cases $`|f(t)|\ge0.99\,M_f(e^a)`$ and $`f(t)\ne0`$.

*Proof.* *Low index.* Let $`\sigma\lt 40`$. Then $`G\le480\eta\lt \log\frac6{5.9}`$. By (5.1) $`f(e^w)`$ has no zero with $`|w-w_0|\le5.9`$. So $`g_f`$ is positive and harmonic for $`|w-w_0|\lt 5.9`$. For $`|w-w_0|\le3.3`$ the two facts above give $`|\nabla g_f|\le\frac{2\cdot9.2}{2.6^2}G\le1.31\cdot10^{-4}`$. Let $`\Psi`$ be a branch of $`\log f(e^w)`$ on this disc and $`\psi=\Psi-\sigma w`$. Then $`\mathrm{Re}\,\psi`$ is a constant minus $`g_f`$, so $`|\psi'|=|\nabla g_f|\le1.31\cdot10^{-4}`$. Since $`f(e^w)`$ is $`2\pi i`$-periodic, $`\Psi(w_0+i\pi)-\Psi(w_0-i\pi)=2\pi ik`$ with an integer $`k`$, and so $`|k-\sigma|\le1.31\cdot10^{-4}`$. The function $`f(e^w)e^{-kw}`$ is periodic. Its logarithm $`\psi+(\sigma-k)w`$ has derivative at most $`2.62\cdot10^{-4}`$ on $`Q`$, which is convex, contains $`w_0`$ and lies within distance $`3.3`$ of it. With $`C=f(e^{w_0})e^{-kw_0}`$ we get

```math
f(t)=Ct^k(1+\omega(t)),\quad|\omega|\le\omega_0=9\cdot10^{-4}\qquad(c-1\le\log|t|\le c+1).
```

Here $`e^{3.3\cdot2.62\cdot10^{-4}}-1\le9\cdot10^{-4}`$. Compare Laurent coefficients of $`f(t)/(Ct^k)`$. For $`j\ne k`$ and $`|y-c|\le1`$, $`|f_j|e^{jy}\le\omega_0|C|e^{ky}`$, and $`|f_k-C|\le\omega_0|C|`$, so $`f_k\ne0`$. As $`f`$ is odd and $`O(t^3)`$, $`k`$ is odd and $`k\ge3`$. Let $`|x-c|\le\frac34`$. Using $`y=x\pm\frac14`$ with the sign of $`j-k`$, $`|f_j|e^{jx}\le\omega_0|C|e^{kx}e^{-|j-k|/4}`$. Only even $`j-k`$ occur, so

```math
\sum_{j\ne k}|f_j|e^{jx}\le\omega_0|C|e^{kx}\frac2{e^{1/2}-1}\le\varepsilon|f_k|e^{kx}.
```

So (L) holds for **every** $`t`$ with $`|x-c|\le\frac34`$. Also $`|f(t)|\ge(1-\varepsilon)|f_k||t|^k\ge\frac{1-\varepsilon}{1+\varepsilon}M_f(|t|)\ge0.99M_f(e^a)`$.

*High index, choice of the ray.* If no $`f`$ has $`\sigma_f\ge40`$ we are done. Otherwise sum over the $`f`$ with $`\sigma_f\ge40`$. By Lemma 6

```math
\int_0^{2\pi}\sum_f\frac1{\sigma_f}\int_{c-1}^{c+1}(g_f+|\partial_xg_f|)\,dx\,d\theta\le2\cdot(137+87)\cdot12\eta .
```

So there is $`\theta`$, outside the finite set of arguments of zeros of $`u,v`$ in the closed annulus $`|x-c|\le1`$, for which the inner sum is at most $`\lambda=856\,\eta`$. Fix this $`\theta`$ and write $`g_f(x)`$, $`h_f(x)`$ for the values on the ray. They are smooth for $`|x-c|\le1`$.

*Records.* Fix $`f`$ with $`\sigma=\sigma_f\ge40`$. Let $`\alpha=c-1`$ and choose $`\beta\in[c+\frac34,c+1]`$ with $`g_f(\beta)\le4\lambda\sigma`$, which exists since $`\int g_f\le\lambda\sigma`$. Let $`q(x)=h_f(x)+(\sigma-K)x`$ on $`[\alpha,\beta]`$, $`m(x)=\max_{[\alpha,x]}q`$ and $`E_f=\{x\in[\alpha,\beta]:q(x)=m(x)\}`$. The function $`m`$ is Lipschitz. The complement of $`E_f`$ in $`[\alpha,\beta]`$ is relatively open and $`m`$ is locally constant there. At almost every point of $`E_f`$ both $`m`$ and $`q`$ are differentiable, and $`m-q\ge0`$ vanishes there, so $`m'=q'`$. Hence

```math
q(\beta)-q(\alpha)\le m(\beta)-m(\alpha)=\int_{E_f}q'\,dx\le(\sigma-K)|E_f|+\int_\alpha^\beta|h_f'|\,dx .
```

On the left, $`h_f(\beta)-h_f(\alpha)\ge(12\eta\sigma-g_f(\beta))-12\eta\sigma=-g_f(\beta)`$. So

```math
|[\alpha,\beta]\setminus E_f|\le\frac{g_f(\beta)+\int|h_f'|}{\sigma-K}\le\frac{5\lambda\sigma}{\sigma/2}=10\lambda .
```

The set of $`x\in[c-1,c+1]`$ with $`g_f(x)\gt \sigma/4`$ has measure at most $`4\lambda`$. For the at most two functions $`f`$ the excluded sets have total measure at most $`28\lambda\lt \frac54`$. So there is one $`x\in[c-\frac12,c+\frac34]`$ with $`x\in E_f`$ and $`g_f(x)\le\sigma_f/4`$ for every $`f`$ of high index. Let $`t=e^{x+i\theta}`$.

*Verification of (H).* Let $`F(y)=\log|f(e^{y+i\theta})|=\Lambda_f(a)+\sigma(y-a)+h_f(y)`$ (it may be $`-\infty`$ for $`y\lt c-1`$).
- $`c-1\le y\le x`$. As $`x\in E_f`$, $`q(y)\le q(x)`$, that is $`F(x)-F(y)\ge K(x-y)`$.
- $`a\le y\le c-1`$. Here $`x-y\ge\frac12`$ and $`F(x)-F(y)\ge\sigma(x-y)-g_f(x)\ge\sigma(x-y)-\frac\sigma4`$. This is at least $`K(x-y)`$, because $`(\sigma-K)(x-y)\ge\frac\sigma2\cdot\frac12`$.
- $`y\lt a`$. Here $`F(y)\le\Lambda_f(a)`$, and $`F(x)\ge\Lambda_f(a)+\sigma(x-a)-\frac\sigma4\ge\Lambda_f(a)+K(x-a)`$, because $`x-a\ge5.5`$.

With $`s=e^{y-x}`$ these are the bounds in (H). The last line also gives $`|f(t)|\ge M_f(e^a)`$. $`\square`$

## 6. No cancellation at the common point

**Lemma 8.** At the point $`t`$ of Lemma 7, $`|\mathcal B(u,v)(t)|\ge\frac1{20}|u(t)v(t)|`$. Moreover $`\|f\|\le\gamma|f(t)|`$ on $`[0,t]`$ for $`f=u,v`$, with $`\gamma=\frac{1+\varepsilon}{1-\varepsilon}`$.

*Proof.* The second claim is clear in case (H). In case (L) it follows from $`|f(st)|\le(1+\varepsilon)|f_k||t|^k`$ and $`|f(t)|\ge(1-\varepsilon)|f_k||t|^k`$. Let $`\kappa_f=\int_0^1|f(st)|ds/|f(t)|`$. In case (H), $`\kappa_f\le\frac1{21}+s_0^{21}\le\kappa_H:=\frac1{21}+e^{-115}`$. In case (L) all degrees are at least $`3`$, so $`\kappa_f\le\frac14\sum_j|f_j||t|^j/|f(t)|\le\kappa_L:=\frac\gamma4`$. For either choice of $`f`$ among $`u,v`$, with $`f'`$ the other one,

```math
|J(uv)(t)|\le\|f'\|\,\kappa_f|f(t)|\le\gamma\kappa_f|u(t)v(t)|,\qquad|(u\diamond v)(t)|\le\gamma\kappa_f|u(t)v(t)| .
```

- Both (H). Then $`\|f\|=|f(t)|`$, and $`|\mathcal B|\ge(\frac12-4\kappa_H)|uv|\ge0.3|uv|`$.
- One (H), one (L). Use $`\kappa_H`$ in the two displayed bounds. $`|\mathcal B|\ge(\frac12-\kappa_L-(1+2\gamma)\kappa_H)|uv|\ge0.1|uv|`$.
- Both (L), with degrees $`k,l`$. Expand in monomials. The main term is $`b_{kl}u_kv_lt^{k+l}`$. Since $`0\lt b_{ij}\le0.65`$, the other terms add up to at most $`0.65(2\varepsilon+\varepsilon^2)|u_kv_l||t|^{k+l}`$. And $`|u(t)v(t)|\le(1+\varepsilon)^2|u_kv_l||t|^{k+l}`$. So $`|\mathcal B|\ge\frac{1/12-0.65(2\varepsilon+\varepsilon^2)}{(1+\varepsilon)^2}|uv|\ge\frac1{20}|uv|`$. $`\square`$

**Lemma 9.** Let $`L\ge10^9`$ and $`\sup_{[0,1]}|\Delta I|\le e^{-L}`$. At the point $`t`$ of Lemma 7, $`|u(t)v(t)|\le62\,e^{-L/2}`$.

*Proof.* Note $`|t|\le r_0`$, because $`x\le c+\frac34\lt a+12\le x_0`$. Use norms on $`[0,t]`$. Lemma 1 and $`K_Ar_0^2\le\frac12`$ give $`2\|e\|\le\|A\|+\|u\|\|v\|+\frac12(\|e\|+\|u\|\|v\|)`$, so $`\frac32\|e\|\le\|A\|+\frac32\|u\|\|v\|`$, that is $`\|e\|\le\frac23\|A\|+\|u\|\|v\|`$. Hence $`D\le\frac23\|A\|+2\|u\|\|v\|\le e^{-L/2}+2\gamma^2|u(t)v(t)|`$, where the factor $`\frac23`$ is dropped. By Lemmas 2, 3 and 8

```math
\tfrac1{20}|u(t)v(t)|\le|C_2(t)|+K_2r_0^2D\le(2.5+0.0044)e^{-L/2}+0.0088\,\gamma^2|u(t)v(t)| .
```

Hence $`|u(t)v(t)|\le\frac{2.5044}{0.05-0.0088\gamma^2}e^{-L/2}\le62e^{-L/2}`$. $`\square`$

The remainder is compared with $`|u(t)v(t)|`$ at the same point. No factor that depends on $`N`$ enters here. This is what removes the loss $`e^{-CN^2}`$ of the earlier argument.

## 7. Proof of Theorem 3

Let $`N\ge2`$, $`L=2\cdot10^9N\log N`$ and $`\sup_{[0,1]}|\Delta I|\le e^{-L}`$. Then $`L\ge2\cdot10^9\cdot2\log2\ge10^9`$, so Lemmas 3, 5 and 9 apply. Suppose the conclusion fails. Then the hypothesis of Lemma 5 holds. We bound $`L`$ from above. Note $`N\log N\ge2\log2`$ and $`\log N\ge\log2`$.

*Size of $`b_N`$.* As $`N!\le N^N`$,

```math
\log\frac1{b_N}\le N\log N+(2+\log200)N+\log\tfrac32\le12\,N\log N ,
```

because $`1+\frac{2+\log200}{\log2}+\frac{\log1.5}{2\log2}\le12`$. In case (i) of Lemma 5, $`L\le2\log2+24N\log N\le25N\log N`$, a contradiction. So case (ii) holds.

*Number of windows.* The same display and $`\frac{\log1.5}N\le\frac{\log1.5}2`$ give $`\frac S3\le N\,\frac{\log N+7.5012}{3\log200}`$. For $`z\ge0`$ one has $`\frac{z+7.5012}{3\log200}\le e^{0.03z}`$. Indeed $`e^{0.03z}`$ is convex and lies above its tangent at $`z=24.7`$. At $`24.7`$ the tangent exceeds the left side by at least $`0.07`$, and its slope exceeds the slope $`\frac1{3\log200}`$ of the left side by an amount in $`[0,0.001]`$. So the difference stays positive for all $`z\ge0`$. With $`z=\log N`$ this gives $`\log\frac S3\le1.03\log N`$ and

```math
P\le\frac{2\log(S/3)}{\log(1+\eta)}+1\le\frac{2.06\,\log N}{\log(1+\eta)}+1 .
```

*Conclusion.* As $`\log(1/r)\le\log200+12P`$ for $`r=e^a`$, Lemma 5 (ii) gives for $`f=u,v`$

```math
\log\frac1{M_f(e^a)}\le\log\frac1{b_N}+\log(2N)+2N(\log200+12P).
```

Lemmas 7 and 9 give $`0.99^2M_u(e^a)M_v(e^a)\le|u(t)v(t)|\le62e^{-L/2}`$, and $`62/0.99^2\le64`$. Hence

```math
L\le2\log64+4\log\frac1{b_N}+4\log(2N)+8N\log200+96NP .
```

The part of $`96NP`$ with $`\log N`$ is at most $`\frac{192\cdot1.03}{\log(1+\eta)}N\log N\le1977600099\,N\log N`$. The rest is at most

```math
\Big(\frac{2\log64}{2\log2}+48+4+\frac{8\log200}{\log2}+\frac{96}{\log2}\Big)N\log N\le258\,N\log N ,
```

where $`\log(2N)\le2\log N\le N\log N`$ was used. So $`L\lt 2\cdot10^9N\log N`$. This is a contradiction. $`\square`$

## 8. Proof of Theorem 1

Let $`L\ge2`$. Since both measures live on $`[-1,1]`$, $`d\le W_1\le2`$. If $`L/\log L\le10^{11}`$, the claimed bound is at least $`2`$ and there is nothing to prove.

Let $`L/\log L\gt 10^{11}`$, $`q=\frac{L}{2\cdot10^9\log L}\gt 50`$ and $`N=\lfloor q\rfloor\ge50`$. Then $`N\le L`$, so $`2\cdot10^9N\log N\le2\cdot10^9q\log L=L`$. If $`\sup_{[0,1]}|I_\mu-I_\nu|\le e^{-L}`$, Theorem 3 gives $`\nu'\in\{\nu,\check\nu\}`$ with all moment differences through order $`N`$ below $`e^{-2N}`$. By Lemma 4 $`d(\mu,\nu)\le W_1(\mu,\nu')\le\frac{78}N`$. As $`N\ge\frac{N}{N+1}q\ge\frac{50}{51}q`$,

```math
d(\mu,\nu)\le78\cdot\frac{51}{50}\cdot2\cdot10^9\,\frac{\log L}L\le2\cdot10^{11}\,\frac{\log L}L .
```

The bound is uniform in $`\mu,\nu`$. $`\square`$

## 9. Proof of Theorem 2

Let $`N\ge8`$ be even. Put the weights $`2^{1-N}\binom Nj`$ at $`-1+2j/N`$, on even $`j`$ for $`\mu`$ and on odd $`j`$ for $`\nu`$. The sum $`\sum_j(-1)^j\binom Njp(j)`$ vanishes for polynomials $`p`$ of degree below $`N`$, so both are probabilities and their moments agree below order $`N`$. As $`N`$ is even, both are symmetric under $`j\mapsto N-j`$. So they have mean zero and $`\check\nu=\nu`$. The difference of distribution functions on $`(-1+\frac{2j}N,-1+\frac{2j+2}N)`$ is $`2^{1-N}(-1)^j\binom{N-1}j`$. Hence $`d=W_1=\frac2N2^{1-N}\sum_{j\lt N}\binom{N-1}j=\frac2N`$.

The derivative $`I^{(n)}(0)`$ depends only on moments of order at most $`n`$ (section 3, coefficient formula). So $`\Delta I`$ has no coefficient below order $`N`$, and $`\sup_{[0,1]}|\Delta I|\le\sum_{n\ge N}\frac{2\cdot4^n}{n!}\le\frac{4\cdot4^N}{N!}`$, as $`\frac4{N+1}\le\frac12`$. Let $`\delta\gt 0`$ and let $`N`$ be the smallest even integer at least $`(1+\delta)L/\log L`$. By Stirling $`\log\frac{N!}{4\cdot4^N}=(1+\delta+o(1))L\ge L`$ for large $`L`$. So $`\Omega(e^{-L})\ge\frac2N=\frac{2+o(1)}{1+\delta}\cdot\frac{\log L}L`$. Let $`\delta\to0`$. $`\square`$

## 10. Consequences and limits

- **Phase costs at most a constant factor.** Let $`\Omega_B`$ be the same supremum with $`\sup_{[0,1]}|B_\mu-B_\nu|\le\epsilon`$ in place of the intensity condition. For the pairs of section 9 the difference $`B_\mu-B_\nu`$ has no coefficient below order $`N`$. By $`|B^{(n)}(0)|\le2^n`$ (proof of Lemma 3), $`\sup_{[0,1]}|B_\mu-B_\nu|\le\sum_{n\ge N}\frac{2\cdot2^n}{n!}\le\frac{4\cdot2^N}{N!}`$. The Stirling step of section 9 then gives $`\liminf\Omega_B(e^{-L})\frac L{\log L}\ge2`$. With Theorem 1, $`\Omega(e^{-L})\le(10^{11}+o(1))\,\Omega_B(e^{-L})`$. This does not use the proposers' upper bound for the complex field.
- **What is used.** Mean zero (so that $`u,v=O(t^3)`$ and $`b_{kl}\ge\frac1{12}`$), support in $`[-1,1]`$, thickness one, and exact knowledge of the scale of $`I`$. If degree one were allowed, $`b_{11}=0`$ and the main term could vanish.
- **What stays open.** The sharp constant. It lies between $`2`$ and $`2\cdot10^{11}`$ in the sense of Theorems 1 and 2. The bound of Theorem 1 is below the trivial value $`2`$ only for $`L`$ above about $`2.86\cdot10^{12}`$, so it carries no information at laboratory accuracy. Other thicknesses and windows are not treated here.
- **Where an outside reader should look first.** Lemmas 6 and 7 carry the analytic step. No program certifies them. The program certifies their constants, some of which leave little room ($`136.19\le137`$, $`86.60\le87`$, $`\varepsilon`$ from $`0.0027772`$ to $`0.0028`$, and $`K_2`$ from $`173.88`$ to $`174`$).
