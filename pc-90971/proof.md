# Strict log-concavity of the Einstein-phonon Eliashberg eigenvalue

## 1. Statement

For $`x\gt 0`$ put $`a_j=x^2/(x^2+j^2)`$ for $`j\ge1`$, $`a_0=0`$ and $`w_n=2n+1`$. On $`\ell^2(\{0,1,\dots\})`$ let

```math
K_{nm}(x)=\frac{a_{|n-m|}+a_{n+m+1}-2\delta_{nm}\sum_{j=1}^n a_j}{\sqrt{w_nw_m}},\qquad h(x)=\max\operatorname{spec}K(x),\qquad F(X)=\log h(e^X).
```

**Theorem 1.** $`F''(X)\lt 0`$ for every real $`X`$. Hence, with $`\lambda h(\Omega/(2\pi T_c))=1`$, the response $`d\log T_c/d\log\lambda=1/F'(X)`$ is strictly decreasing in $`\lambda`$ on $`(0,\infty)`$. It decreases from $`+\infty`$ (as $`\lambda\to0`$) to $`1/2`$ (as $`\lambda\to\infty`$).

**Corollary 2.** For every $`0\lt s\lt 2`$ the function $`h(x)/x^s`$ has exactly one maximizer $`x_s`$ on $`(0,\infty)`$, and it has no other critical point. The map $`s\mapsto x_s`$ is strictly decreasing and maps $`(0,2)`$ onto $`(0,\infty)`$.

The proof has three parts: $`0\lt x\le1`$ and $`1\le x\le300`$ by certified closed cells (sections 3 to 5), and $`x\ge300`$ by an explicit tail argument (sections 6 and 7). The finite numerical inequalities are checked by `verify.py`.

**Credit.** The question, the split $`I+K=uu^T+R`$, the cell method with a residual bound, and the result for $`x\le3`$ and for all sufficiently large $`x`$ (without a starting point) are due to Zhang and Cui [1]. New here are the explicit tail from $`x=300`$, its short form (only $`u^TRu`$ needs a mesh comparison), and the certified range from 3 to 300. The range $`x\le3`$ is proved again, so nothing below depends on their computation.

**Conventions.** A prime is $`d/dX`$ with $`X=\log x`$, unless another variable is named. $`r_n=n+\frac12`$ and $`\varphi(S)=1/(1+S^2)`$.

**Regularity.** Write $`K=\sum_j a_jT_j`$ with constant matrices $`T_j`$. Each $`T_j`$ is a weighted shift with its adjoint, a finite antidiagonal, and a diagonal with entries $`-2/w_n`$ for $`n\ge j`$. Its weights tend to zero, so $`T_j`$ is compact, and $`\|T_j\|\le2+1+1=4`$. Since $`\sum_j|a_j|`$ converges locally uniformly for complex $`x`$ near the positive axis, $`K`$ is compact and analytic in norm. The bounds below show at every $`x\gt 0`$ that the second eigenvalue is smaller than $`h`$. So $`h`$ is a simple isolated eigenvalue and is analytic.

## 2. Derivative formulas

Let $`T(p)`$ be a self-adjoint family, smooth in norm, with top eigenvalue $`\lambda(p)`$, unit eigenvector $`v`$, and the rest of the spectrum at most $`B\lt \lambda`$. Then

```math
\dot\lambda=\langle v,\dot Tv\rangle,\qquad \ddot\lambda=\langle v,\ddot Tv\rangle+2\langle(\dot T-\dot\lambda)v,(\lambda-T)^{-1}(\dot T-\dot\lambda)v\rangle\le\langle v,\ddot Tv\rangle+\frac{2\|(\dot T-\dot\lambda)v\|^2}{\lambda-B}.\tag{2.1}
```

The inverse acts on $`v^\perp`$. The formula follows by differentiating $`Tv=\lambda v`$ with $`\dot v\perp v`$.

**Form X.** $`T=K`$, $`p=X`$. Then $`a'=2a(1-a)`$, $`a''=4a(1-a)(1-2a)`$, $`a'''=8a(1-a)(1-6a+6a^2)`$, $`a''''=16a(1-a)(1-2a)(1-12a+12a^2)`$. We have $`F''\lt 0`$ if and only if $`hh''-h'^2\lt 0`$.

**Form L.** Put $`t=x^2`$ and $`h=t\,\ell(t)`$. Here $`\ell`$ is the top eigenvalue of $`L=K/t`$, which has the transfers $`b_j=1/(t+j^2)`$. Since $`d/dX=2t\,d/dt`$,

```math
F''=\frac{4t}{\ell^2}\,Q(t),\qquad Q=\ell\ell_t+t(\ell\ell_{tt}-\ell_t^2).\tag{2.2}
```

So $`Q\lt 0`$ on $`[0,1]`$ gives $`F''\lt 0`$ for $`0\lt x\le1`$. The $`k`$-th $`t`$-derivative of $`b`$ is $`(-1)^kk!\,b^{k+1}`$.

## 3. One cell

Let a cell have centre $`p_c`$ and half-width $`\delta`$. In form X with $`x\in[x_-,x_+]`$ and centre $`x_c`$ we use $`\delta=\max(x_+/x_c-1,\ x_c/x_--1)`$. This is at least $`|\log(x/x_c)|`$ because $`\log(1+y)\le y`$. Let $`M_k`$ bound $`\|T^{(k)}\|`$ on the cell (section 4) and let $`B`$ bound the second eigenvalue on the cell (section 5). Let $`z`$ be a unit vector supported on $`n\lt N`$. At the centre put

```math
q=\langle z,Tz\rangle,\ m=\langle z,\dot Tz\rangle,\ e=\langle z,\ddot Tz\rangle,\ e_3=\langle z,\dddot Tz\rangle,\quad \varrho_0=\|(T-q)z\|,\ \varrho_1=\|(\dot T-m)z\|,\ \varrho_2=\|(\ddot T-e)z\|.
```

Taylor's formula in norm gives, for every $`p`$ in the cell:

1. $`\langle z,T(p)z\rangle\ge q_-:=q-\delta|m|-\frac{\delta^2}2M_2`$, and it is at most $`q+\delta|m|+\frac{\delta^2}2M_2`$. Put $`\gamma=q_--B`$ and require $`\gamma\gt 0`$.
2. The residual of $`z`$ at its own Rayleigh quotient is minimal among all shifts, so it is at most $`\varrho=\varrho_0+\delta\varrho_1+\frac{\delta^2}2M_2`$.
3. $`\langle z,Tz\rangle\le\lambda\le\langle z,Tz\rangle+\varrho^2/\gamma`$, because $`\langle z,(\lambda-T)(T-B)z\rangle\le0`$. The angle between $`z`$ and $`v`$ satisfies $`\sin\angle\le\sigma=\varrho/\gamma`$, by projecting the residual on $`v^\perp`$.
4. For bounded self-adjoint $`A`$, $`|\langle v,Av\rangle-\langle z,Az\rangle|\le2\|A\|\sigma`$, since the difference of the two projections has trace norm $`2\sin\angle`$. So $`|\dot\lambda-m|\le\delta|e|+\frac{\delta^2}2M_3+2M_1\sigma`$, and $`\langle v,\ddot Tv\rangle\le e+\delta|e_3|+\frac{\delta^2}2M_4+2M_2\sigma`$.
5. $`\|v-z\|\le\sqrt2\sigma`$ for the right sign of $`v`$, and $`\dot\lambda`$ minimizes $`\|(\dot T-c)v\|`$ over $`c`$. With $`c=m+(p-p_c)e`$ this gives $`\|(\dot T-\dot\lambda)v\|\le g:=\varrho_1+\delta\varrho_2+\frac{\delta^2}2M_3+(M_1+|m|+\delta|e|)\sqrt2\sigma`$.

Then (2.1) bounds $`\ddot\lambda`$ from above, with $`2g^2/\gamma`$ for the last term. In form X the test is $`\lambda_+\max(\ddot\lambda_+,0)\lt (|\dot\lambda|_-)^2`$. In form L the test is that the resulting upper bound of $`Q`$ is negative, where $`t`$ is replaced by the end of the cell that makes each term largest.

**Exact evaluation.** Write $`z_n=\sqrt{w_n}y_n/\sqrt{\sum w_ny_n^2}`$ with integers $`y_n`$. The transfers of $`T,\dot T,\ddot T,\dddot T`$ at the rational centre are rounded down to multiples of $`2^{-60}`$. This changes the compression to $`n\lt N`$ by at most $`\eta=3N2^{-60}`$ in norm. (The off-diagonal part is bounded by row sums with at most $`2N`$ entries, and the diagonal by $`2n2^{-60}/w_n`$.) The unnormalized outputs $`Z_n`$ for $`n\lt N`$ are exact integers, computed by one product of two large integers. All later operations are rational with outward rounding, and $`2\eta`$ is added to every quantity.

**Omitted rows.** For $`n\ge N`$ the row has no diagonal action. In form X, $`a_k\le\min(1,t/k^2)`$, so $`\sum_{k\ge\kappa}a_k^2\le\tau(\kappa)`$ with $`\tau(\kappa)=t^2\kappa^{-4}+t^2\kappa^{-3}/3`$ for $`\kappa\ge\kappa_0`$, and $`\tau(\kappa)=\kappa_0-\kappa+\tau(\kappa_0)`$ for $`\kappa\lt \kappa_0`$, where $`\kappa_0\ge x_c`$ is an integer. Summing column by column, the omitted output of $`T`$ has norm at most

```math
\frac{1}{\sqrt{2N+1}}\sum_{m\lt N}|y_m|\left(\sqrt{\tau(N-m)}+\sqrt{\tau(N+m+1)}\right)\Big/\Big(\sum w_ny_n^2\Big)^{1/2}.
```

For $`\dot T`$ and $`\ddot T`$ multiply by 2 and 4, since $`|a'|\le2a`$ and $`|a''|\le4a`$. In form L take $`t^2`$ replaced by 1 and $`\kappa_0=1`$, with factors 1 and 2, since $`0\lt b_j\le\min(1,j^{-2})`$. Expectations on $`z`$ have no omitted part.

The vectors $`y`$ come from floating point power iteration or a dense eigenvalue routine. No property of them is assumed.

## 4. Norm bounds

**Lemma 3.** Let $`|c_j|\le d_j`$ for $`j\ge1`$ with $`d_1\ge d_2\ge\dots\to0`$, and let $`d_0\ge d_1`$. The operator with transfers $`c`$ has norm at most $`d_0+\sum_{j\ge1}\frac{4j}{4j^2-1}d_j+\sup_n\frac{2}{w_n}\sum_{j\le n}d_j`$.

*Proof.* The last term bounds the diagonal part. For the rest use the Schur test with weights $`1/\sqrt{w_n}`$. The row ratio is at most $`\sum_m(d_{|n-m|}+d_{n+m+1})/w_m`$. Place the values $`1/|p|`$ at the odd integers $`p`$ and centre at $`p=w_n`$. The ratio is then the sum of $`d_{|i|}/|w_n+2i|`$ over $`i\in\mathbb Z`$. Decompose $`d`$ into nonnegative multiples of indicators of $`\{|i|\le k\}`$. Moving the window one step to the right removes $`1/|w_n-2k|`$ and adds $`1/(w_n+2k+2)`$, which is smaller. So each window sum is largest at $`n=0`$, where it is $`1+\sum_{j\le k}\left(\frac1{2j-1}+\frac1{2j+1}\right)`$. $`\square`$

**Form X.** Take $`d_j=\frac12`$ for $`j\le x_+`$ and $`d_j=2a_j(1-a_j)`$ at $`x_+`$ for $`j\gt x_+`$. This majorizes $`a'_j`$ for every $`x\le x_+`$ and is non-increasing. The diagonal term is at most $`\frac12`$. So $`M_1=1+\sum_j\frac{4j}{4j^2-1}d_j`$. The part $`j\gt J`$ is at most $`\sum_{j\gt J}\frac4{3j}\cdot\frac{2t}{j^2}\le\frac{4t}{3J^2}`$. The formulas of section 2 give $`|a''|\le2a'`$, $`|a'''|\le4a'`$ and $`|a''''|\le16a'`$, so $`M_2=2M_1`$, $`M_3=4M_1`$ and $`M_4=16M_1`$ are valid.

**Form L.** Take $`d_j=k!\,b_j^{k+1}`$ at the left end of the cell and $`d_0=d_1`$. The diagonal term is at most $`d_1`$.

## 5. The second eigenvalue

**5.1. For $`0\lt x\le3`$.** The second eigenvalue of $`K`$ is at most the top of the compression to $`n\ge1`$. Off-diagonal entries are nonnegative, so this top is at most the largest row ratio with weights $`1/\sqrt{w_n}`$, with the signed diagonal kept. Write $`a=\sum_{k\ge1}(a_k-a_{k+1})\mathbf 1_{j\le k}`$. For the transfers $`\mathbf 1_{1\le j\le k}`$ let $`c_k(n)`$ be the ratio in row $`n\ge1`$, and let $`\omega_k(n)`$ be the window sum of $`1/|p|`$ over the $`2k+1`$ odd integers centred at $`w_n`$.

- For $`1\le n\lt k`$: $`c_k(n)=\omega_k(n)-1-2`$. Here $`-1`$ collects the centre term $`1/w_n`$ and the diagonal $`-2n/w_n`$, and $`-2`$ removes the two contributions of $`m=0`$. By the shift argument in Lemma 3 the maximum is at $`n=1`$.
- For $`n=k`$: $`c_k(k)=\sum_{i=0}^{2k}\frac1{2i+1}-1-1`$, since only one contribution of $`m=0`$ is present.
- For $`n\gt k`$: $`c_k(n)=\sum_{j\le k}\frac{8j^2}{w_n(w_n^2-4j^2)}`$. It decreases in $`n`$, so the maximum is at $`n=k+1`$.

With $`\hat c_k=\max(0,\sup_{n\ge1}c_k(n))`$ the second eigenvalue is at most $`\sum_k(a_k-a_{k+1})\hat c_k`$. Here $`a_k-a_{k+1}=t(2k+1)/((t+k^2)(t+(k+1)^2))`$, bounded on a cell by using the upper end in the numerator and the lower end in the denominator. For $`k\ge2000`$ we have $`\hat c_k\le\log k`$. To see this, use $`\sum_{i=1}^m\frac1{2i+1}\le\frac12\log(2m+1)`$. The case $`n=1`$ gives at most $`-1+\frac12\log((2k+3)(2k-3))\lt \log k`$. The case $`n=k`$ gives at most $`-1+\frac12\log(4k+1)\lt \log k`$. For $`n=k+1`$ and $`w=2k+3`$, $`\frac{8j^2}{w(w^2-4j^2)}\le\frac{2w}{w^2-4j^2}=\frac1{w-2j}+\frac1{w+2j}`$, and the sum over $`1\le j\le k`$ is at most $`\frac12\log(4k+3)\lt \log k`$. Since $`\log k\le\sqrt k`$, the terms $`k\gt 2000`$ add at most $`3t\sum_{k\gt 2000}k^{-5/2}\le2t/2000^{3/2}`$. For form L divide by $`t`$.

**5.2. For $`x\ge3`$.** Use the split of section 6 on the real axis. $`K-uu^T=R-I`$ and $`uu^T`$ has rank one, so the second eigenvalue is at most $`\|R\|-1`$. Lemma 6 with $`C=2`$ and $`b=3`$ gives $`\|R\|\le1.2324`$ for all $`x\ge3`$. So $`B=0.2324`$ there.

## 6. The rank-one split and its majorants

Let $`x=e^X`$ with $`b=|x|`$, $`\theta=\Im X`$, $`|\theta|\le\pi/6`$. Put $`f(z)=1/(1+z^2)`$, $`s_n=r_n/x`$, $`S_n=|s_n|=r_n/b`$ and $`\varepsilon=1/b`$, the mesh of the points $`S_n`$.

**Lemma 4** (split, as in [1]). $`I+K=uu^T+R`$ with $`u_n=f(s_n)/\sqrt{r_n}`$,

```math
R_{nm}=\frac{G(s_n,s_m)}{\sqrt{r_nr_m}}+\delta_{nm}D_n,\quad D_n=\frac1{r_n}\sum_{j=1}^n(1-f(j/x)),\quad G(s,t)=s^2t^2(5+s^2+t^2)f(s-t)f(s+t)f(s)f(t).
```

*Proof.* With $`a_0`$ replaced by 1 the off-diagonal numerator over 2 is $`\frac12(f(s-t)+f(s+t))`$. On the diagonal, $`r_n(1+K_{nn})=\frac12a_{2n+1}-\sum_{j\le n}a_j+n+\frac12=\frac12(1+a_{2n+1})+\sum_{j\le n}(1-a_j)`$. It remains to compute $`G=\frac12(f(s-t)+f(s+t))-f(s)f(t)`$. Put $`A=1+s^2+t^2`$. Then $`(1+(s-t)^2)(1+(s+t)^2)=A^2-4s^2t^2`$ and $`(1+s^2)(1+t^2)=A+s^2t^2`$. The numerator is $`A(A+s^2t^2)-(A^2-4s^2t^2)=s^2t^2(A+4)`$. $`\square`$

**Majorants.** Let $`C=2`$ if $`\theta=0`$ and $`C=1`$ on the whole strip. Put $`\mathsf m(r)=(1+Cr^2+r^4)^{-1/2}`$ and $`\mathsf p(r)=r^2\mathsf m(r)`$. For $`|z|=r`$ with argument $`\pm\theta`$ or opposite, $`|1+z^2|^2=1+2r^2\cos2\theta+r^4\ge1+Cr^2+r^4`$. So $`|f(z)|\le\mathsf m(r)`$. Here $`\mathsf m`$ is decreasing, $`\mathsf p`$ is increasing, and $`\mathsf p(r)\le\min(1,r^2)`$. Moreover $`(5+S^2+T^2)\mathsf m(S+T)\le5`$, since $`(5+r^2)^2\le25(1+Cr^2+r^4)`$. For $`S\ge L`$ this factor is at most $`1+5/L^2`$. Therefore

```math
|G(s,t)|\le\mathsf p(S)\,T^2\mathsf m(T)\,(5+S^2+T^2)\mathsf m(S+T)\,\mathsf m(S-T).
```

**Lemma 5** (mesh sums). (a) If $`\Phi\ge0`$ is a step function that first increases and then decreases, then $`\varepsilon\sum_n\Phi(S_n)\le\int\Phi+\varepsilon\max\Phi`$. (b) $`|D_n|\le\min\left(\frac{S^2}3,\ \frac1S\left[\int_0^S\mathsf p+\frac\varepsilon2\mathsf p(S+\tfrac\varepsilon2)\right]\right)`$ at $`S=S_n`$.

*Proof.* (a) The level sets are intervals. An interval of length $`l`$ contains at most $`l/\varepsilon+1`$ of the points. Integrate over the levels. (b) $`\sum_{j\le n}j^2=(r_n^2-\frac14)\frac{2r_n}6\le r_n^3/3`$ gives the first bound. For the second, $`\varepsilon\,\mathsf p(j\varepsilon)\le\int_{j\varepsilon}^{(j+1)\varepsilon}\mathsf p`$, and the sum ends at $`(n+1)\varepsilon=S+\varepsilon/2`$. $`\square`$

**Lemma 6** (computed bounds). Put $`w=Ru`$.

- For real $`x\ge3`$: $`\|R\|\le1.2324`$. For real $`x\ge300`$: $`0\le u^TRu\le0.3715`$.
- For $`|\Im X|\le\pi/6`$ and $`b\ge177.7`$: $`\|R\|\le\kappa:=1.3352`$ and $`\|w\|^2\le W:=0.4684`$.

*Proof.* $`R`$ is symmetric, and the Schur test with weights $`1/\sqrt{r_n}`$ gives $`\|R\|\le\sup_n\left(\sum_m|G(s_n,s_m)|/r_m+|D_n|\right)`$. Also $`|w_n|\le\frac1{\sqrt{r_n}}\left(\sum_m|G(s_n,s_m)|\frac{\mathsf m(S_m)}{r_m}+|D_n|\mathsf m(S_n)\right)`$, and $`\frac1{r_m}=\frac{\varepsilon}{S_m}`$. So all sums are mesh sums. Cover $`0\le S\le32`$ and $`0\le T\le64`$ by dyadic boxes. On a box $`[S_0,S_1]\times[T_0,T_1]`$ use $`\mathsf p(S_1)`$, $`T_1\mathsf m(T_0)`$ or $`T_1\mathsf m(T_0)^2`$, $`\min\left(5,(5+S_1^2+T_1^2)\mathsf m(S_0+T_0)\right)`$, and $`\mathsf m`$ at the distance of the two intervals. For fixed $`S`$ box replace the step function of $`T`$ by its least majorant that increases and then decreases, and apply Lemma 5(a). The sum over $`n`$ for $`\|w\|^2`$ and for $`u^TRu=\sum u_nw_n`$ is treated in the same way. In the first box $`w_n`$ is bounded by $`S^{3/2}\sqrt\varepsilon`$ times a constant, since $`\mathsf p(S)\le S^2`$ and $`|D_n|\le S^2/3`$. The remaining parts are as follows.

- $`T\ge64`$, $`S\le32`$: the summand of $`w`$ is at most $`5T^{-3}`$, and that of the row sum is at most $`20T^{-3}`$ because $`\mathsf m(S-T)\le4/T^2`$.
- $`S\ge L=32`$: split at $`T=S/2`$. For $`T\le S/2`$ use $`\mathsf m(S-T)\le4/S^2`$ with $`\int T\mathsf m^2\le0.61`$, $`T\mathsf m^2\le\frac12`$, $`T\mathsf m\le\min(T,1/T)`$. For $`T\gt S/2`$ use $`T\mathsf m^2\le8/S^3`$, $`T\mathsf m\le2/S`$, and $`\varepsilon\sum\mathsf m(S-S_m)\le\int_{\mathbb R}\mathsf m+\varepsilon`$. The integral is $`\pi`$ for $`C=2`$ and at most $`2\pi/\sqrt3`$ for $`C=1`$, because $`1+r^2+r^4\ge\frac34(1+r^2)^2`$. With $`|D_n|\le1`$ on the real axis this gives a row ratio at most $`1+(1+\frac5{L^2})\left[\frac4{L^2}(\frac12+\log\frac L2+\varepsilon)+\frac2L(\int\mathsf m+\varepsilon)\right]`$, and $`|w_n|\le a_LS_n^{-2}/\sqrt{r_n}`$ with $`a_L=(1+\frac5{L^2})\left[4(0.61+\frac\varepsilon2)+\frac8L(\int\mathsf m+\varepsilon)\right]+1`$. On the strip $`|D_n|\le1`$ holds as well, since $`\mathsf p\le1`$.

All expressions increase with $`\varepsilon`$, so one evaluation at the smallest $`b`$ covers all larger $`b`$. The function `boxes` in `verify.py` evaluates them. Nonnegativity of $`u^TRu`$ on the real axis holds because all entries are nonnegative. $`\square`$

## 7. The tail $`x\ge300`$

**7.1. Scalar equation.** For real $`x\ge300`$ put $`\mu=1+h`$, $`N=u^Tu`$, $`B_1=u^TRu`$ and $`w=Ru`$. The trial vector $`u/\|u\|`$ gives $`\mu\ge(N^2+B_1)/N\ge N`$. Below we find $`N\gt 7\gt \kappa\ge\|R\|`$. So $`\mu`$ is not in the spectrum of $`R`$, and $`(\mu-R)z=u(u^Tz)`$ with $`u^Tz\ne0`$ gives $`1=u^T(\mu-R)^{-1}u`$. Insert $`(\mu-R)^{-1}=\frac1\mu+\frac R{\mu^2}+\frac{R(\mu-R)^{-1}R}{\mu^2}`$ and multiply by $`\mu`$:

```math
\mu=N(X)+\Sigma(\mu,X),\qquad\Sigma=\frac{B_1(X)+V(\mu,X)}\mu,\qquad V(\mu,X)=w^T(\mu-R)^{-1}w.\tag{7.1}
```

**7.2. Midpoint rule.** If $`g`$ is $`C^2`$ on $`[0,\infty)`$ and $`g,g''`$ are integrable, then $`\left|\varepsilon\sum_ng(S_n)-\int_0^\infty g\right|\le\frac{\varepsilon^2}8\int_0^\infty|g''|`$. On one interval with midpoint $`c`$ the error is $`\int\frac12(\frac\varepsilon2-|y-c|)^2g''(y)\,dy`$.

**7.3. The term $`N`$ (real $`x`$).** $`N=\sum\varphi(S_n)^2/r_n`$, so $`N'=\varepsilon\sum g_1(S_n)`$ with $`g_1=-(\varphi^2)'=4S\varphi^3`$, and $`N''=\varepsilon\sum g_2(S_n)`$ with $`g_2=-(Sg_1)'`$ (primes in $`S`$ on $`\varphi`$ and $`g`$). Also $`\int g_1=1`$ and $`\int g_2=0`$. From

```math
(\varphi^k)'''=12k(k+1)S\varphi^{k+2}-8k(k+1)(k+2)S^3\varphi^{k+3},\quad\int_0^\infty S\varphi^i=\frac1{2(i-1)},\quad\int_0^\infty S^3\varphi^i=\frac1{2(i-1)(i-2)}
```

we get $`\int|(\varphi^2)'''|\le12+8=20`$ and $`\int|(\varphi^3)'''|\le18+12=30`$. Since $`g_1''=-(\varphi^2)'''`$ and $`Sg_1=4(\varphi^2-\varphi^3)`$,

```math
|N'-1|\le\frac{2.5}{x^2},\qquad|N''|\le\frac{25}{x^2}.
```

Moreover $`N'\gt 0`$, so $`N(X)\ge N(\log300)\gt 7.167`$ for $`x\ge300`$, by summing finitely many positive terms. For an upper bound, the term $`n=0`$ is at most 2, and the terms $`n\ge1`$ are at most $`\int_{1/2}^\infty\varphi(r/x)^2\frac{dr}r\le\log(2x)`$. The last step uses the antiderivative $`\log S-\frac12\log(1+S^2)+\frac12\varphi(S)`$, which tends to 0 at infinity, and $`\frac12\log(1+y^2)-\frac12\varphi(y)\le0`$ at $`y=\frac1{2x}`$. So $`N\le2+\log(2x)`$.

**7.4. The term $`B_1`$ on the strip.** *Claim: there is a constant $`\beta`$ such that for $`|\Im X|\le\pi/6`$ and $`b\ge100`$*

```math
|B_1(X)-\beta|\le e_B(b):=\frac{41+0.75\,(2.1+\log(2b))}{b^2}.
```

Let $`c=\sqrt3/2`$. Then $`|1+z^2|\ge c(1+|z|^2)`$ on the relevant rays, and in the same way $`|5+s^2+t^2|\ge c(5+S^2+T^2)`$. Put $`D(s)=\int_0^1q(sv)\,dv`$ with $`q(z)=z^2f(z)=1-f(z)`$, and define

```math
B^c(X)=\iint\frac{f(s)G(s,t)f(t)}{ST}\,dS\,dT+\int\frac{f(s)^2D(s)}S\,dS,\qquad s=Se^{-i\theta},\ t=Te^{-i\theta}.
```

Substituting $`S=r/b`$, $`T=r'/b`$, this is an integral over $`r,r'\gt 0`$ with measure $`dr\,dr'/(rr')`$ of an analytic function of $`X`$ through $`s=re^{-X}`$, $`t=r'e^{-X}`$, dominated locally uniformly. So $`B^c`$ is analytic in $`|\Im X|\lt \pi/6`$ and continuous up to the boundary. A real shift of $`X`$ is undone by rescaling $`r`$ and $`r'`$, so $`B^c`$ is invariant under real shifts. Hence $`B^c`$ is a constant $`\beta`$.

*Double sum.* Let $`g(S,T)=f(s)G(s,t)f(t)/(ST)`$. Then $`|g|\le5c^{-6}\,S\varphi(S)^2\,T\varphi(T)^2`$, by $`(5+S^2+T^2)\varphi(S+T)\varphi(S-T)\le5`$. As a function of $`T`$, $`g`$ is $`T`$ times a nonvanishing smooth factor with logarithmic derivative $`e^{-i\theta}\Lambda`$, where

```math
\Lambda=\frac{2t}{5+s^2+t^2}+2(s-t)f(s-t)-2(s+t)f(s+t)-4tf(t).
```

From $`|zf(z)|\le\frac1{2c}`$ and $`\frac{2T}{5+T^2}\le\frac1{\sqrt5}`$ we get $`|\Lambda|\le k_1:=(4+1/\sqrt5)/c\lt 5.136`$. From $`(zf)'=f^2(1-z^2)`$, $`|(zf)'|\le\varphi/c^2`$, we get $`|\Lambda'|\le k_2:=(2+2+4+\frac25)/c^2=11.2`$. Hence $`|g_{TT}|=|g|\left|\frac{2\Lambda e^{-i\theta}}T+e^{-2i\theta}(\Lambda^2+\Lambda')\right|\le|g|\left(\frac{2k_1}T+k_1^2+k_2\right)`$. Using $`\int S\varphi^2=\frac12`$ and $`\int\varphi^2=\frac\pi4`$,

```math
\iint|g_{TT}|\le5c^{-6}\left[2k_1\cdot\tfrac12\cdot\tfrac\pi4+(k_1^2+k_2)\tfrac14\right]\lt 160.
```

By symmetry the same holds for $`g_{SS}`$. Apply 7.2 first in $`T`$ at each $`S_n`$ and then in $`S`$ to $`\int g\,dT`$. In the first step the sum over $`n`$ of $`S\varphi^2`$ replaces its integral $`\frac12`$, and it is at most $`\frac12+0.325\varepsilon`$ since the maximum of $`S\varphi^2`$ is below $`0.325`$ (argument of Lemma 5(a)). The total error is at most $`\frac{\varepsilon^2}8\cdot160\,(2+0.65\varepsilon)\le40.2\,\varepsilon^2`$.

*Diagonal sum.* First, $`D_n`$ is compared with $`D(s_n)`$. The sum over $`j`$ is a midpoint rule for $`q`$ on $`[\frac\varepsilon2,S_n]`$, and on $`[0,\frac\varepsilon2]`$ we have $`q(0)=q'(0)=0`$, so the same kernel bound applies. This gives $`|D_n-D(s_n)|\le\frac{\varepsilon^2}8\sup|q''|`$. Here $`q''=2f^2-8z^2f^3`$, so $`|q''|\le\frac2{c^2}+\frac8{c^3}\cdot\frac4{27}\lt 4.5`$. With $`|f(s_n)|^2\le\varphi^2/c^2`$ and $`\sum\varphi(S_n)^2/r_n\le2+\log(2b)`$ the contribution is at most $`0.75\,(2+\log(2b))\varepsilon^2`$.

Second, the midpoint rule is applied to $`g_3=f(s)^2E(s)`$ up to a constant phase, where $`E(s)=D(s)/s=\int_0^1v\,k(sv)\,dv`$ and $`k(z)=zf(z)`$. We have $`|k|\le\frac1{2c}`$, $`|k'|\le\frac1{c^2}`$, and $`k''=-4zf^3(1-z^2)-2zf^2`$, so $`|k''|\le\left(\frac4{c^3}+\frac2{c^2}\right)S\varphi^2\le2.87`$. Therefore $`|E|\le0.2887`$, $`|E'|\le0.4445`$, $`|E''|\le0.7175`$. Also $`(f^2)'=-4zf^3`$ and $`(f^2)''=-4f^3+24z^2f^4`$. With $`\int\varphi^2=\frac\pi4`$, $`\int S\varphi^3=\frac14`$, $`\int\varphi^3=\frac{3\pi}{16}`$ and $`\int S^2\varphi^4=\frac\pi{32}`$,

```math
\int|g_3''|\le\frac{0.7175}{c^2}\cdot\frac\pi4+2\cdot0.4445\cdot\frac4{c^3}\cdot\frac14+0.2887\left(\frac4{c^3}\cdot\frac{3\pi}{16}+\frac{24}{c^4}\cdot\frac\pi{32}\right)\lt 4.5.
```

The contribution is at most $`0.57\,\varepsilon^2`$. The sum $`40.2+0.57+0.75(2+\log(2b))`$ is below the numerator of $`e_B(b)`$. $`\square`$

**7.5. Derivatives of $`\Sigma`$.** Let $`X`$ be real with $`x=e^X\ge300`$, let $`\rho\lt \pi/6`$ be the number $`0.5235987755`$, and let $`b_0=xe^{-\pi/6}\ge177.7`$ (`verify.py` uses a slightly smaller $`b_0`$). The disc of radius $`\rho`$ around $`X`$ lies in the strip, and $`b\ge b_0`$ on it. The matrix $`R`$ and the vector $`w`$ have analytic entries and are uniformly bounded there, so they are analytic. For fixed real $`\mu\gt \kappa`$ the functions $`V`$ and $`V_\mu=-w^T(\mu-R)^{-2}w`$ are analytic in $`X`$. They are bounded by $`\hat V=W/(\mu-\kappa)`$ and $`\hat V_1=W/(\mu-\kappa)^2`$. Cauchy's estimates give

```math
|V_X|\le\frac{\hat V}\rho,\quad|V_{XX}|\le\frac{2\hat V}{\rho^2},\quad|V_{\mu X}|\le\frac{\hat V_1}\rho,\quad|V_\mu|\le\hat V_1,\quad|V_{\mu\mu}|\le\hat V_2=\frac{2W}{(\mu-\kappa)^3},\quad|B_1'|\le\frac{e_B(b_0)}\rho,\quad|B_1''|\le\frac{2e_B(b_0)}{\rho^2}.
```

On the real axis $`B_1\ge0`$, $`V\ge0`$ and $`V_\mu\le0`$, since all entries of $`R`$, $`w`$ and of the Neumann series of $`(\mu-R)^{-1}`$ are nonnegative. Hence $`\Sigma_\mu=-\frac{B_1+V}{\mu^2}+\frac{V_\mu}\mu\le0`$.

**7.6. Conclusion.** Differentiate (7.1) twice along the solution:

```math
\mu'(1-\Sigma_\mu)=N'+\Sigma_X,\qquad\mu''(1-\Sigma_\mu)=N''+\Sigma_{\mu\mu}\mu'^2+2\Sigma_{\mu X}\mu'+\Sigma_{XX}.
```

Put $`\sigma_X=(e_B(b_0)+\hat V)/(\rho\mu)`$ and $`\mu'_+=1+\frac{2.5}{x^2}+\sigma_X`$. Let $`\bar B=0.3715`$. Since $`1-\Sigma_\mu\ge1`$ and $`h\lt \mu\le\log(2x)+2.4`$ (by 7.3 and $`\Sigma\lt 0.1`$),

```math
\mu'\ge\frac{1-2.5x^{-2}-\sigma_X}{1+(\bar B+\hat V)\mu^{-2}+\hat V_1\mu^{-1}},\tag{7.2}
```

```math
h\mu''\le\frac{25(\log(2x)+2.4)}{x^2}+\left(\frac{2(\bar B+\hat V)}{\mu^2}+\frac{2\hat V_1}\mu+\hat V_2\right)\mu_+'^2+2\mu'_+\left(\sigma_X+\frac{\hat V_1}\rho\right)+\frac{2e_B(b_0)}{\rho^2}+\frac{2\hat V}{\rho^2}.\tag{7.3}
```

The right side of (7.3) is non-increasing in $`x\ge300`$ and in $`\mu`$, and the right side of (7.2) is non-decreasing. Also $`\mu\ge N(X)\ge7.167`$. So it is enough to insert $`x=300`$ and $`\mu=7.167`$. The result is $`h\mu''\le0.7247`$ and $`\mu'^2\ge0.9366`$. Since $`h'=\mu'`$ and $`h''=\mu''`$, we get $`hh''-h'^2\le-0.21`$ for every $`x\ge300`$. $`\square`$

## 8. End of the proof

`verify.py` covers $`t=x^2\in[0,1]`$ by 25 closed cells in form L and $`x\in[1,300]`$ by 295 closed cells in form X. Consecutive cells share end points. All tests of section 3 are strictly negative, with $`F''\le-0.002`$ in every cell of form X. Section 7 covers $`x\ge300`$. So $`F''\lt 0`$ on the whole line.

**The slope.** By (2.2), $`F'=2+2t\ell_t/\ell\to2`$ as $`X\to-\infty`$. For $`X\to\infty`$, (7.1) gives $`h\ge N-1\to\infty`$, since $`N'\to1`$. Also $`h'`$ is bounded by $`\mu'_+`$, so $`F'=h'/h\to0`$. As $`F'`$ is strictly decreasing, it maps the real line onto $`(0,2)`$. In particular $`h`$ is strictly increasing with $`h\to0`$ at $`x\to0`$, so the crossing $`\lambda h=1`$ is unique. Differentiating $`\log\lambda+F(X)=0`$ with $`X=\log(\Omega/(2\pi T_c))`$ at fixed $`\Omega`$ gives $`d\log T_c/d\log\lambda=1/F'(X)`$. When $`\lambda`$ increases, $`X`$ decreases strictly, $`F'(X)`$ increases strictly, and $`1/F'`$ decreases strictly. This proves Theorem 1.

**Corollary 2.** For $`0\lt s\lt 2`$ the function $`F(X)-sX`$ is strictly concave and its derivative $`F'-s`$ has exactly one zero $`X_s`$. This is the unique critical point and the unique maximizer. It decreases strictly in $`s`$ and takes all real values. $`\square`$

For orientation, `verify.py` also certifies the signs of $`F'-s`$ that locate three maximizers: $`3.6\lt x_{1/2}\lt 3.7`$, $`1.2\lt x_1\lt 1.21`$ and $`0.62\lt x_{3/2}\lt 0.64`$. The interval for $`s=1`$ contains the much sharper interval of [1].

## 9. Hypotheses and limits

The theorem concerns the linearized isotropic Eliashberg problem with one Einstein phonon at fixed $`\Omega`$, zero Coulomb pseudopotential and no frequency cutoff. It says nothing about $`\mu^*\gt 0`$, about spectra with more than one frequency, or about finite truncations of the matrix. The constants of the tail are not optimized.

## Reference

[1] X. Zhang and Z. Cui, *Does stronger pairing give diminishing relative returns?*, notes in github.com/DelicateNorman/einstein-response, commit 19b41d7 (26 December 2026), sections 2 to 6 and 9 to 12.
