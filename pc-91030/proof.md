# The static term overtakes sound exactly at dimension 46

## 0. Statement

Notation of the problem: $`\epsilon=1/d`$, $`\lambda=1-2\epsilon`$, $`c=(1-\epsilon)/(2\lambda)`$, $`X=1+1/\lambda`$, $`v_E=X^{\epsilon-1}/\sqrt\lambda`$,
$`w=x^\lambda/(x^\lambda+u^2)`$, $`F=cw-w^2/2`$, and $`((1-x)w^2Z')'=F'Z`$ on $`0\lt x\le X`$. $`G`$ is analytic at $`x=1`$ with $`G(1)=1`$. $`U`$ is bounded at
$`x=0`$ and $`U+G\log|1-x|`$ is analytic at $`x=1`$. $`\mathcal LZ=Z(X)-XZ'(X)/(1-\epsilon)`$, $`\Delta R=v_E(d-1)^{3/2}`$, and

```math
R_0=\frac{v_E\lambda}{\pi\sqrt{2(1-\epsilon)}}\int_0^\infty D\,du,\qquad D=(1+u^2)^2w(X)^4\left[(\mathcal LU)^2+\pi^2(\mathcal LG)^2\right].
```

**Theorem.** (a) $`R_0\lt \Delta R`$ for every integer $`4\le d\le45`$. (b) $`R_0\gt \Delta R`$ for every integer $`d\ge46`$.
(c) For every integer $`d\ge401`$, $`R_0/\Delta R\ge1+(2\log2-1)/d-7.6\,d^{-3/2}`$ and this is larger than 1.
(d) $`R_0-\Delta R\in[-0.01407,-0.01138]`$ at $`d=45`$ and $`R_0-\Delta R\in[0.00117,0.00386]`$ at $`d=46`$.

So the answer to the question is yes.

Since $`d-1=(1-\epsilon)/\epsilon`$,

```math
\frac{R_0}{\Delta R}=\frac{\epsilon^{3/2}\lambda}{\pi\sqrt2(1-\epsilon)^2}\,I_0,\qquad I_0=\int_0^\infty D\,du. \tag{1}
```

**Plan.** Section 1 maps the problem exactly to an equation that is linear in $`b=u^2`$. Sections 2 to 4 use this to bound $`D`$ in a complex sector,
so that the trapezoidal rule has an explicit error (Section 5). Sections 6 and 7 give explicit lower and upper bounds for small $`b`$.
Section 8 encloses $`D`$ at the nodes. Sections 9 and 10 bound the tail. Section 11 treats all $`d\ge401`$ at once. Section 12 collects the proof.

**Further notation.** $`b=u^2`$, $`B=|b|`$, $`s=\log x`$, $`\mu=2\epsilon/\lambda`$, $`m=1+\mu=1/\lambda`$, so $`X=1+m=2+\mu`$, and $`n_0=(1-\epsilon)/2`$.
For $`d\ge4`$: $`0\lt \mu\le1`$, $`1\lt m\le2`$, $`\tfrac12\le\lambda\lt 1`$, $`\tfrac38\le n_0\lt \tfrac12`$. A subscript $`s`$ is a derivative in $`s`$. $`\kappa=1/x-1`$ and
$`\hat\kappa=-\kappa`$ (positive for $`x\gt 1`$). $`E=x^{-\lambda}`$, $`\beta=bE`$, so $`w=1/(1+\beta)`$. Useful: $`E/\kappa=x^{2\epsilon}/(1-x)`$, $`\kappa_s/\kappa=-1/(1-x)`$.

## 1. Exact reformulation

Define for $`0\lt x\lt X`$

```math
p=(1-x)\frac{(x+\mu)^2}{(X-x)^2},\quad q=n_0x^{-\lambda-1}\frac{(x+\mu)^2}{(X-x)^2},\quad P=\frac px,\quad W=xq,\quad y_0=\frac{x+\mu}{X-x},\quad
L=\frac{(y_0)_s}{y_0}=\frac{2mx}{(x+\mu)(X-x)}.
```

**Lemma 1.** For a solution $`Z`$ of the original equation put

```math
f=(1+b)w^2\left\{\Big[1+\beta\frac{X-x}{x+\mu}\Big]Z-\frac{4\kappa(1-x)}{x+\mu}Z_s\right\}. \tag{2}
```

Then $`(pf')'=b\,q\,f`$, that is $`(Pf_s)_s=bWf`$. Let $`f_G,f_U`$ be the images of $`G,U`$. Then $`f_G`$ is the solution analytic at 1 with $`f_G(1)=1`$. $`f_U`$ is the
unique solution with $`f_U\to0`$ at $`x=0`$ such that $`f_U+f_G\log|1-x|`$ is analytic at $`x=1`$. Moreover

```math
D=f_U(X)^2+\pi^2f_G(X)^2 .
```

*Proof.* In the variable $`s`$ the original equation is $`Z_{ss}=a_1Z_s+a_0Z`$ with $`a_1=\frac1{1-x}-2\lambda(1-w)`$ and $`a_0=\lambda\beta(c-w)/\kappa`$.
Write (2) as $`f=(1+b)(AZ+QZ_s)`$. Then $`Pf_s=(1+b)(CZ+D_1Z_s)`$ with $`C=P(A_s+Qa_0)`$, $`D_1=P(A+Q_s+Qa_1)`$, and $`(Pf_s)_s=bWf`$ is equivalent to
the two identities $`C_s+D_1a_0=bWA`$ and $`C+(D_1)_s+D_1a_1=bWQ`$. All of these are identities of rational functions in $`x,\mu,\beta`$ with the derivation
$`x\partial_x-\lambda\beta\partial_\beta`$. The checker verifies them symbolically (claim 1), together with
$`A(X)=w(X)^2`$, $`Q(X)=-w(X)^2/(1-\epsilon)`$, $`(1+b)A(1)=1`$, $`Q(1)=0`$. As $`Z_s(X)=XZ'(X)`$, the values at $`X`$ give $`f(X)=(1+b)w(X)^2\mathcal LZ`$. This is the formula for $`D`$.

At $`x=1`$: $`f_G(1)=1`$ and $`f_G`$ is analytic. Write $`U=-G\log|1-x|+A_0`$ with $`A_0`$ analytic. Then $`f_U=-f_G\log|1-x|+{}`$analytic, because the only extra term is
$`(1+b)QG\,x/(1-x)`$ and $`Q`$ has a double zero at $`x=1`$.

At $`x\to0`$: $`w=O(x^\lambda)`$. The flux $`j=(1-x)w^2Z'=\kappa w^2Z_s`$ satisfies $`j_s=F_sZ`$ with $`F_s=O(x^\lambda)`$. As $`U`$ is bounded, $`j`$ has a limit. If the limit
were not zero, $`U`$ would grow like $`\int ds/(\kappa w^2)`$, and $`1/(\kappa w^2)`$ is of the order $`x^{1-2\lambda}`$ with $`1-2\lambda\le0`$ for $`d\ge4`$, so this integral diverges.
Hence $`j\to0`$ and $`j=O(x^\lambda)`$. The two terms in (2) are $`O(w^2\beta/\mu)=O(x^\lambda)`$ and $`O(j/\mu)=O(x^\lambda)`$, so $`f_U=O(x^\lambda)`$.

Uniqueness. Let $`f`$ be a solution with $`f=O(x^\lambda)`$ at 0 and flux $`\phi=pf'`$. Then $`\phi'=bqf=O(1/x)`$, so $`\phi=O(1+|\log x|)`$ and $`f=O(x(1+|\log x|))`$. Then $`qf`$ is integrable and $`\phi`$ has a limit $`\phi(0)`$.
The Volterra equation $`f(x)=\int_0^x\frac1{p}\big(\phi(0)+b\int_0^tqf\big)dt`$ is a contraction on a short interval in the norm $`\sup|f|/x`$, because $`\int_0q(t)t\,dt\lt \infty`$. So $`f`$ is determined by $`\phi(0)`$ up to
a factor. In particular the solutions with $`f(0)=0`$ form a line. A solution on this line with $`\phi(1)=0`$ is zero for $`b\gt 0`$, since
$`\int_0^1(p f'^2+bqf^2)dx=[\phi f]_0^1=0`$. A solution with $`f+f_G\log|1-x|`$ analytic has $`\phi(1)=\lim(1-x)\cdot\frac1{1-x}=1`$. So $`f_U`$ is unique. $`\square`$

**Conventions.** $`\phi=pf'=Pf_s`$ is the flux. $`f_G`$ has flux zero at $`x=1`$ and $`f_U`$ has flux 1 there. Let $`K`$ be the solution with $`K+f_G\log|1-x|`$ analytic and
zero at $`x=1`$. Then $`f_U=K+\tau f_G`$ with $`\tau(b)=\lim_{x\to1}\big(f_U+\log|1-x|\big)`$. From now on $`G`$ means $`f_G`$. So

```math
D(b)=(K(X)+\tau G(X))^2+\pi^2G(X)^2. \tag{3}
```

**The function $`\chi`$.** Put $`\chi=\phi/y_0`$. Then (symbolic check, claim 1)

```math
\chi_{ss}+\lambda\chi_s+\Big[V-\frac{n_0bE}\kappa\Big]\chi=0,\qquad V=\frac{2\mu x}{(x+\mu)^2}. \tag{4}
```

The point $`X`$ is not singular here. From $`\phi_s=bWf`$ one gets $`f=(\chi_s+L\chi)(X-x)/((x+\mu)n_0bE)`$, hence

```math
f(X)=\frac{\lambda X^{1+\lambda}}{(1-\epsilon)b}\chi(X),\qquad \frac{\lambda X^{1+\lambda}}{1-\epsilon}=2(1+m)^{1/m}\le4 , \tag{5}
```

since $`\log(1+m)/m`$ is decreasing and $`m\ge1`$.
Since $`y_0(1)=1`$: $`\chi_U(0)=1`$ and $`\chi_G=n_0b\,(s+O(s^2))`$, and $`\chi_U+\chi_G\log|s|`$ is analytic at $`s=0`$, because $`\log|1-x|-\log|s|=\log((e^s-1)/s)`$ is analytic. The function
$`V=1/(2\cosh^2((s-\log\mu)/2))`$ satisfies $`0\lt V\le\frac12`$ on the real line, $`V\le2\mu`$ for $`x\ge1`$, and

```math
|V|\le\frac1{2\cos^2(\varphi/2)}\quad\text{for }|\mathrm{Im}\,s|\le\varphi\lt \pi, \tag{6}
```

because $`|\cosh(z/2)|^2=\cosh^2(\mathrm{Re}\,z/2)-\sin^2(\mathrm{Im}\,z/2)`$.

**The case $`b=0`$.** With unit flux $`f'=1/p=\frac1{1-x}+\frac{4m}{(x+\mu)^2}`$. So $`\tau(0)=4m/\mu-4=4/\mu`$, and $`K_0(x)=-\log|x-1|+4-\frac{4m}{x+\mu}`$, $`K_0(X)=2-\log m`$.

## 2. Real and complex $`b`$: the function $`\tau`$

**Lemma 2.** $`\tau`$ is analytic on $`\mathbb C\setminus(-\infty,0]`$ and extends continuously to $`b=0`$ along $`b\ge0`$. It is nonincreasing on $`[0,\infty)`$, so $`\tau(b)\le4/\mu`$ there. For $`|\arg b|=\theta\lt \pi`$, $`B=|b|`$ and $`R\gt B`$,

```math
|\tau(b)-\tau(R)|\le\frac1{\cos(\theta/2)}\,\frac{|R-b|}{R-B}\,\big(\tau(B)-\tau(R)\big). \tag{7}
```

*Proof.* Fix $`\delta\in(0,1)`$ and $`e=1-\delta`$. Let $`H`$ be the Hilbert space of functions on $`(0,e)`$ with $`f(0)=0`$ and norm $`\|f\|^2=\int_0^ep|f'|^2dx\lt \infty`$. On $`(0,e)`$ $`p`$ is bounded below, so $`|f(x)|^2\le C_1x\|f\|^2`$, and
$`\int_0^eq|f|^2\le C_2\|f\|^2`$ since $`\int_0x^{-\lambda}dx\lt \infty`$. Hence $`\langle Tf,g\rangle=\int_0^eqf\bar g`$ defines a bounded operator $`T\ge0`$, and $`f(e)=\langle f,\eta\rangle`$ for some $`\eta\in H`$. The solution of
$`(pf')'=bqf`$ with $`f(0)=0`$ and $`\phi(e)=1`$ is $`f=(1+bT)^{-1}\eta`$ for $`b\notin(-\infty,0)`$. So its value at $`e`$ is
$`C_\delta(b)=\int\frac{d\nu(t)}{1+bt}`$ with a finite positive measure $`\nu`$ on $`[0,\|T\|]`$. It is nonincreasing for $`b\ge0`$. Further $`|1+bt|\ge\cos(\theta/2)(1+Bt)`$, because $`|1+re^{i\theta}|^2=(1+r)^2-4r\sin^2(\theta/2)`$. Therefore

```math
|C_\delta(b)-C_\delta(R)|\le\int\frac{|R-b|\,t\,d\nu}{|1+bt|(1+Rt)}\le\frac{|R-b|}{\cos(\theta/2)(R-B)}\int\frac{(R-B)\,t\,d\nu}{(1+Bt)(1+Rt)}=\frac{|R-b|}{\cos(\theta/2)(R-B)}\big(C_\delta(B)-C_\delta(R)\big).
```

Let $`f_b`$ be a nonzero solution with $`f_b(0)=0`$. Its flux at 1 is not zero for $`b\notin(-\infty,0)`$: otherwise $`\int_0^1(p|f'|^2+bq|f|^2)=0`$, which is impossible. Normalise the flux at 1 to 1. Then $`f_b(e)=-\log\delta+\tau(b)+o(1)`$ and $`\phi_b(e)=1+O(\delta|\log\delta|)`$, so
$`C_\delta(b)+\log\delta\to\tau(b)`$. The inequalities pass to the limit. Analyticity holds because $`\tau`$ is a quotient of functions analytic in $`b`$ whose denominator, the flux at 1, does not vanish. $`\square`$

**Lemma 3.** Let $`b=B\gt 0`$ be real. Then $`-\log B-c_-\le\tau(B)\le-\log B+c_+`$ with $`c_-=2.819`$ and $`c_+=10.592`$ for $`B\ge1`$, and $`\tau(B)\le14.63/B`$ for $`B\le1`$.

*Proof.* We use two variational principles for $`C_\delta`$. For $`g\in H`$: $`C_\delta\ge2g(e)-\int(pg'^2+bqg^2)`$, with equality for the solution. For absolutely continuous $`\sigma`$ on $`[0,e]`$ with
$`\sigma(e)=1`$ that vanishes near 0: $`C_\delta\le\int\big(\frac{\sigma^2}p+\frac{\sigma'^2}{bq}\big)`$. The second follows from $`\frac{\sigma^2}p\ge2\sigma f'-pf'^2`$, $`\frac{\sigma'^2}{bq}\ge2\sigma'f-bqf^2`$ and $`\int(\sigma f)'=C_\delta`$.

*Upper bound, $`B\ge1`$.* Let $`t_1=1/(2B)\le\frac12`$ and $`\sigma_0=1-(1-x)/t_1`$ on $`[1-t_1,1]`$, zero elsewhere, $`\sigma=\sigma_0/\sigma_0(e)`$, and let $`\delta\to0`$. The factor $`\sigma_0(e)^{-2}=1+O(\delta)`$ does not matter in the limit.
(i) $`\int\sigma_0^2/(1-x)=\log(t_1/\delta)-\frac32+o(1)`$. (ii) $`\frac{4m}{(x+\mu)^2}`$ is decreasing in $`\mu`$ for $`x\le1`$, so it is at most $`4/x^2\le16`$, and $`\int16\sigma_0^2=16t_1/3\le\frac83`$.
(iii) $`\frac1q=\frac{x^{\lambda+1}}{n_0}\big(\frac{X-x}{x+\mu}\big)^2\le\frac83(2-x)^2x^{-1/2}`$, because $`\frac{2+\mu-x}{x+\mu}`$ is decreasing in $`\mu`$ and $`\lambda\ge\frac12`$. This bound is decreasing in $`x`$, so its mean over $`[1-t_1,1]`$ is at most its mean over
$`[\frac12,1]`$, which is $`\frac83\cdot2I`$ with $`I=\int_{1/2}^1(2-x)^2x^{-1/2}dx\le0.9486`$. So $`\int\frac{\sigma_0'^2}{Bq}\le\frac1{Bt_1}\cdot\frac83\cdot2I=\frac{32}3I`$. In total $`\tau\le-\log B-\log2-\frac32+\frac83+\frac{32}3I\le-\log B+10.592`$.

*Lower bound, $`B\ge1`$.* Let $`t_1=1/(4B)`$, $`g=0`$ on $`[0,1-t_1]`$ and $`g'=1/p`$ on $`[1-t_1,e]`$. Then $`2g(e)-\int pg'^2=g(e)\ge\log(t_1/\delta)`$. With $`t=1-x`$, $`g\le\log(t_1/t)+\int_{3/4}^14x^{-2}dx=\log(t_1/t)+\frac43`$. On $`[\frac34,1]`$ $`q\le\frac12\cdot\frac{16}9`$, because
$`x+\mu\le X-x`$ and $`x^{-\lambda-1}\le x^{-2}`$. And $`\int_0^{t_1}(\log\frac{t_1}t+\frac43)^2dt=t_1(2+\frac83+\frac{16}9)`$. So $`\tau\ge-\log B-\log4-\frac89\cdot\frac14\cdot\frac{58}9\ge-\log B-2.819`$.

*Upper bound, $`B\le1`$.* The solution with unit flux at 1 is increasing and its flux is increasing. So $`1\ge B\int_{1/2}^1qf\ge Bf(\frac12)\int_{1/2}^1q`$. Here $`q\ge\frac38x^{1-\lambda}(2-x)^{-2}`$, since $`\frac{x+\mu}{X-x}\ge\frac x{2-x}`$, and $`x^{1-\lambda}\ge2^{-1/2}`$. So
$`\int_{1/2}^1q\ge\frac38\cdot2^{-1/2}\cdot\frac13`$ and $`f(\frac12)\le11.32/B`$. Finally $`f(e)-f(\frac12)\le\int_{1/2}^e\frac{dx}p\le\log\frac1{2\delta}+4`$. So $`\tau\le11.32/B+3.31\le14.63/B`$. $`\square`$

## 3. Solutions beyond the horizon for complex $`b`$

For $`x\gt 1`$ write $`|p|=-p`$ and $`\Pi=|p|/x`$. The equation reads $`f_s=-\phi/\Pi`$, $`\phi_s=bWf`$. The product $`\Pi W=|p|q=n_0x^{-\lambda-1}(x-1)y_0^4`$ is increasing on $`(1,X)`$, because its logarithmic derivative in $`x`$ is at least
$`\frac1{x-1}-\frac2x+\frac4{x+\mu}+\frac4{X-x}\gt 0`$ (use $`2x\ge x+\mu`$). For $`\mathcal N\gt 0`$ let $`e=|f|^2+\frac{|\phi|^2}{\mathcal N\Pi W}`$. The derivative of $`1/(\Pi W)`$ is negative and is dropped. With $`2|f||\phi|\le\sqrt{\mathcal N\Pi W}\,e`$ we get

```math
e_s\le\frac2\Pi\mathrm{Re}\Big[\bar\phi f\Big(\frac b{\mathcal N}-1\Big)\Big]\le\Big|\frac b{\mathcal N}-1\Big|\sqrt{\mathcal N}\,\sqrt{W/\Pi}\ e. \tag{8}
```

Write $`b=u^2`$ with $`u=\sqrt B\,e^{i\theta/2}`$. For $`\mathcal N=B`$ the factor is $`2\sin(|\theta|/2)\sqrt B=2|\mathrm{Im}\,u|`$. The total "length" is

```math
J=\int_0^{\log X}\sqrt{W/\Pi}\,ds=\sqrt{n_0}\int_1^Xx^{\epsilon-1}(x-1)^{-1/2}dx\le\sqrt{n_0}X^\epsilon\,2\arctan\sqrt{X-1}\le1.55 , \tag{9}
```

checked on 2000 cells in $`\epsilon\in[0,\frac14]`$ (claim 2). Since $`e_G=1`$ at $`s=0`$, (8) gives $`|G|\le e^{J|\mathrm{Im}\,u|}`$ on $`[1,X]`$, and $`|G|\le1`$ for real $`b\gt 0`$.

**Near the horizon.** Let $`t=x-1`$, $`t_b=\frac1{8\max(1,B)}`$, $`\hat K=K+G\log t_b`$. For $`0\lt t\le t_b`$: $`\frac1{|p|}=\frac1t-\frac{4m}{(x+\mu)^2}\le\frac1t`$ and $`q\le q_*=\frac12(\frac97)^2`$. From $`G-1=-\int\frac1{|p|}\int bqG`$ we get $`|G-1|\le k_GBt`$ with
$`k_G=q_*/(1-q_*/8)\le0.922`$. So $`g_-:=1-k_G/8\le|G|\le1+k_G/8=:g_+`$. The Wronskian gives $`(K/G)'=-\frac1{|p|G^2}`$, hence with $`\frac{4m}{(x+\mu)^2}\le4`$

```math
\Big|\frac KG+\log t\Big|\le\int_0^t\Big|\frac1{|p|G^2}-\frac1{t'}\Big|dt'\le k_1:=\frac{4/8+(k_G/8)(1+g_+)}{g_-^2}\le0.951 .
```

So $`|\hat K(t_b)|\le g_+k_1\le1.06`$. The flux of $`\hat K`$ is $`1+b\int q\hat K`$, and $`|\hat K|\le g_+(k_1+\log(t_b/t))`$, so at $`t_b`$ it is at most $`1+\frac{q_*g_+}8(k_1+1)\le1.225`$. Finally $`\mathcal N|p|q\ge\frac38(\frac89)^2\frac18\ge0.0370`$ at $`t_b`$
with $`\mathcal N=\max(1,B)`$. Together $`\sqrt{e_{\hat K}(t_b)}\le e_K:=6.46`$. All constants of this and the next section are recomputed with outward rounding in claim 2, which tests each stated number.

## 4. Bound for $`D`$ in the sector $`|\arg b|\le2`$, $`|\mathrm{Im}\,u|\le1`$

Note $`f_U=\hat K+(\tau-\log t_b)G`$ and $`|D|\le(|f_U(X)|+\pi|G(X)|)^2`$. Put $`\Sigma=1/\cos1`$, so $`1/\cos(\theta/2)\le\Sigma`$.

**Lemma 4.** (a) If $`B\ge1`$ then $`|D|\le D_2/B`$ with $`D_2\le5.9\cdot10^8`$. (b) If $`B\le1`$ then $`|D|\le2A_0^2+2k_\tau^2\,(\tau^+)^2`$ with $`A_0\le124.8`$, $`k_\tau\le11.37`$, $`\tau^+=\min(4/\mu,14.63/B)`$.

*Proof of (a).* Use (7) with $`R=4B`$: $`|R-b|/(R-B)\le\frac53`$. By Lemma 3 $`|\tau(b)+\log8B|\le\Sigma\frac53(c_++c_-+\log4)+c_++\log2`$. So with $`\mathcal N=B`$ the solutions $`f_U`$ and $`\pi G`$ together satisfy
$`\sqrt{e_U}+\pi\sqrt{e_G}\le M e^{\mathcal J(x)}`$ on $`[1+t_b,X)`$, where $`\mathcal J(x)=|\mathrm{Im}\,u|\int_0^{\log x}\sqrt{W/\Pi}ds`$ and $`M=e_K+\pi+|\tau+\log8B|\le66.6`$. At $`X`$ the factor $`(X-x)^{-4}`$ in $`\Pi W`$ is not a problem for $`f`$, but we need $`\chi`$ to be able to gain the factor $`1/B`$. Let $`x_2=1+\frac m2`$. There $`y_0=3`$.
Let $`\chi`$ belong to $`f_U`$ or $`\pi G`$, and let $`M'`$ be the bound of its $`\sqrt e`$ at $`x_2`$. Then:
$`|\chi|=|\phi|/3\le\frac13\sqrt{B\,n_0x_2^{-\lambda-1}\frac m2\,81}\ M'\le1.5\sqrt B\,M'`$, as $`n_0x_2^{-\lambda-1}\frac m2\le\frac12(x_2-1)x_2^{-3/2}\le0.18`$ for $`x_2\in[1.5,2]`$. Next $`\chi_s=bWf/y_0-L\chi`$, $`W/y_0=3n_0x_2^{-\lambda}\le1.5`$ and $`L=\frac{8x_2}{3m}=\frac8{3m}+\frac43\le4`$. So $`|\chi_s|\le7.5BM'`$.

On $`[x_2,X]`$ put $`\mathcal Q=n_0E/\hat\kappa=W/\Pi`$ and $`e_\chi=|\chi|^2+\frac{|\chi_s|^2}{B\mathcal Q}`$. From (4), $`\mathcal Q_s/\mathcal Q=-\lambda-\frac1{x-1}`$, and so

```math
(e_\chi)_s\le\Big[2|\mathrm{Im}\,u|\sqrt{\mathcal Q}+\Big(\frac1{x-1}-\lambda\Big)^++\frac V{\sqrt{B\mathcal Q}}\Big]e_\chi .
```

Here $`\int\frac{ds}{x-1}=\log\frac{x-1}x\big|_{x_2}^X=\log\frac{2+m}{1+m}\le\log\frac32`$. $`\mathcal Q`$ is decreasing, so $`\mathcal Q\ge\mathcal Q(X)=n_0X^{1-\lambda}/m\ge\frac3{16}`$, and $`\log(X/x_2)\le\log\frac32`$, so $`\frac12\int V/\sqrt{\mathcal Q}\,ds\le\frac12\cdot\frac12\cdot2.31\cdot0.406\le0.24`$. At $`x_2`$, $`\mathcal Q\ge n_0\ge\frac38`$ since $`x_2-1\le1`$.
So $`\sqrt{e_\chi(x_2)}\le\sqrt B\,M'(2.25+56.25\cdot\frac83)^{1/2}\le12.34\sqrt B\,M'`$, and $`|\chi(X)|\le12.34\sqrt{1.5}\,e^{0.24}e^{|\mathrm{Im}\,u|J}\sqrt B\,M_0'`$, where $`M'_0`$ is the constant before the growth factor $`e^{\mathcal J}`$. Adding the two solutions and using (5):
$`|D|\le\frac{16}{B^2}\,B\,(12.34\sqrt{1.5}e^{0.24})^2M^2e^{2J}=D_2/B`$.

*Proof of (b).* Take $`\mathcal N=1`$ in (8). For $`B\le1`$, $`|\theta|\le2`$ we have $`|b-1|\le2\sin1`$ (the maximum of the convex function is at the corner $`B=1`$, $`|\theta|=2`$). So all $`\sqrt e`$ grow by at most $`e^{J\sin1}`$. Also $`\log t_b=-\log8`$. Use (7) with $`R=4`$: $`\frac{|4-b|}{4-B}\le\frac53`$, $`\tau(B)\le\tau^+`$ and
$`-\tau(4)\le\log4+c_-`$, $`|\tau(4)|\le\max(c_+-\log4,c_-+\log4)=:t_4`$. So $`\sqrt{|D|}\le A_0+k_\tau\tau^+`$ with $`k_\tau=\Sigma\frac53e^{J\sin1}`$ and $`A_0=e^{J\sin1}\big[e_K+\Sigma\frac53(\log4+c_-)+t_4+\log8+\pi\big]`$. $`\square`$

## 5. The trapezoidal rule

Substitute $`u=\log(1+e^v)`$, so $`I_0=\int_{\mathbb R}\Psi(v)dv`$ with $`\Psi(v)=D(u(v)^2)\varrho(v)`$, $`\varrho=\frac{du}{dv}=\frac1{1+e^{-v}}`$. The step is $`h=0.2`$.

**Lemma 5.** For $`4\le d\le400`$: $`\big|h\sum_{n\in\mathbb Z}\Psi(nh)-I_0\big|\le\dfrac{2N}{e^{2\pi/h}-1}\le5.46\cdot10^{-5}`$ with $`N=1.2\cdot10^9`$.

*Proof.* Let $`v=\xi+i\eta`$, $`0\le\eta\le1`$ (the case $`\eta\lt 0`$ is the complex conjugate). As $`\cos\eta\gt 0`$, $`|1+e^{-v}|\ge\max(1,e^{-\xi})`$, so $`|\varrho|\le\min(1,e^\xi)`$. Also $`\arg\varrho\in[0,\eta]`$. Since $`u=\int_{-\infty}^\xi\varrho(\xi'+i\eta)d\xi'`$, $`\arg u\in[0,\eta]`$ and $`|u|\le e^\xi`$. Moreover
$`\mathrm{Im}\,u=\arg(1+e^v)\in[0,\eta]`$. So $`b=u^2`$ lies in the region of Lemma 4, where $`D`$ is analytic by Lemma 2 (the functions $`K(X),G(X)`$ are entire in $`b`$). The two factors $`\varrho`$ and $`u`$ have arguments that differ by at most 1, so $`\frac{d|u|}{d\xi}\ge|\varrho|\cos1`$. Therefore on each line

```math
\int|\Psi|d\xi\le\Sigma\int_0^\infty\sup|D|\,d\rho\le\Sigma\Big[2A_0^2+2k_\tau^2\int_0^\infty\min\Big(\frac4\mu,\frac{14.63}{\rho^2}\Big)^2d\rho+D_2\int_1^\infty\frac{d\rho}{\rho^2}\Big]=\Sigma\Big[2A_0^2+\frac83k_\tau^2\Big(\frac4\mu\Big)^{3/2}\sqrt{14.63}+D_2\Big].
```

This is decreasing in $`\mu`$, and at $`d=400`$ it is at most $`N=1.2\cdot10^9`$ (claim 2). Also $`\Psi\to0`$ uniformly in the strip as $`\xi\to\pm\infty`$ by Lemma 4 and $`|\varrho|\le e^\xi`$.

The function $`\Psi(v)/(e^{2\pi iv/h}-1)`$ has residue $`\frac h{2\pi i}\Psi(nh)`$ at $`v=nh`$. Integrate it around rectangles with vertical sides at $`\pm(k+\frac12)h`$ and horizontal sides $`\mathrm{Im}\,v=\pm1`$ and let $`k\to\infty`$:
$`h\sum\Psi(nh)=\int_{\mathrm{Im}\,v=-1}\frac{\Psi\,dv}{e^{2\pi iv/h}-1}-\int_{\mathrm{Im}\,v=1}\frac{\Psi\,dv}{e^{2\pi iv/h}-1}`$. On the lower line $`|e^{2\pi iv/h}|=e^{2\pi/h}`$. On the upper line $`\frac1{\zeta-1}=-1-\frac\zeta{1-\zeta}`$ with $`|\zeta|=e^{-2\pi/h}`$, and the term $`-1`$ gives $`\int_{\mathrm{Im}\,v=1}\Psi=I_0`$.
Both remaining integrals are at most $`N/(e^{2\pi/h}-1)`$. $`\square`$

All $`\Psi(nh)`$ are positive. So any partial sum minus $`5.46\cdot10^{-5}`$ is a lower bound for $`I_0`$.

## 6. A lower bound for $`\tau`$ by a trial function

Let $`b\gt 0`$, $`\omega=b/2`$, $`\mathcal L_X=\log(X/m)`$, $`L_2=\mathcal L_X/X`$, $`L_3=\frac{1/m-\mathcal L_X}{2X}`$, $`\mathrm{Li}=\frac{\pi^2}{12}-\frac{\log^22}2=\mathrm{Li}_2(\frac12)`$, $`L_1=\mathrm{Li}-1.3863\frac\mu{2X}-mL_2`$, $`M_*=0.5823`$, $`\gamma=2\epsilon+2\omega`$ and

```math
\bar S=m^2\Big\{\omega^2\big[\mathcal L_X-\tfrac1X-2\omega L_1+2M_*\omega^2\big]+\mu\big[\tfrac1{2m^2X}-2\omega L_3+0.111\,\omega^2\big]+bn_0\big[\tfrac1{mX}-\gamma L_2+\tfrac{\gamma^2}2M_*\big]\Big\},
```

```math
\underline N=1-\omega(1-m\mathcal L_X)+m\omega^2(\mathcal L_X-\mathrm{Li})-\tfrac{0.0901}2m\omega^3-\tfrac{\mu(1+\omega)}X+m\mu(1+\omega)\big(\omega L_2-\tfrac{M_*}2\omega^2\big)-bn_0m\big(\tfrac{\mathcal L_X}m+0.9635\mu\big).
```

**Lemma 6.** If $`\underline N\gt 0`$ then $`\tau(b)\ge\underline\tau:=\dfrac4X-bn_0\Big(\dfrac{\pi^2}6+4\zeta(3)\mu+\dfrac{\pi^2}3\mu^2\Big)+\dfrac{\underline N^2}{\bar S}`$.

*Proof.* In the first principle of Lemma 3 take $`g=\ell+Ak`$ with $`\ell=-\log(1-x)`$, $`k=\frac{mx^{1+\omega}}{x+\mu}`$, $`k(1)=1`$, and let $`\delta\to0`$. All integrals below are over $`(0,1)`$. As $`(X-x)^2-(x+\mu)^2=4m(1-x)`$,

```math
2\ell(e)-\int_0^ep\ell'^2+\log\delta=\log\tfrac1\delta-\int_0^e\Big(\frac1{1-x}-\frac{4m}{(X-x)^2}\Big)\to4m\Big(\frac1m-\frac1X\Big)=\frac4X .
```

So $`\tau\ge\frac4X-bQ_{\ell\ell}+2AN-A^2S`$ with $`Q_{\ell\ell}=\int q\ell^2`$, $`N=1-\int p\ell'k'-b\int q\ell k`$, $`S=\int pk'^2+b\int qk^2`$. The choice $`A=N/S`$ gives $`N^2/S`$. It remains to show $`Q_{\ell\ell}\le n_0(\dots)`$, $`N\ge\underline N`$ and $`S\le\bar S`$. We use
$`x^a\le1+a\log x+\frac{a^2}2\log^2x`$ for $`0\lt x\le1`$, $`a\ge0`$, that is $`e^{-y}\le1-y+\frac{y^2}2`$ for $`y\ge0`$, and the elementary integrals

```math
\int\frac{dx}{(X-x)^2}=\frac1{mX},\quad\int\frac{x\,dx}{(X-x)^2}=\frac1m-\mathcal L_X,\quad\int\frac{(1-x)dx}{(X-x)^2}=\mathcal L_X-\frac1X,\quad\int\frac{x\,dx}{(X-x)^3}=\frac1{2m^2X},
```

```math
\int\frac{-\log x\,dx}{(X-x)^2}=L_2,\quad\int\frac{-x\log x\,dx}{(X-x)^3}=L_3,\quad\int\frac{-\log x\,dx}{X-x}=\mathrm{Li}_2(\tfrac1X),\quad\int\frac{\log^2x\,dx}{(X-x)^2}=\frac2X\mathrm{Li}_2(\tfrac1X)\le\mathrm{Li}_2(\tfrac12)\lt M_* .
```

(Antiderivatives: $`\frac x{X(X-x)}`$ of $`(X-x)^{-2}`$ and $`\frac{x^2}{2X(X-x)^2}`$ of $`x(X-x)^{-3}`$, then integration by parts.) The constants $`\int\frac{x\log^2x}{(2-x)^3}=0.05545\ldots\lt 0.0555`$, $`\int\frac{x\log^2x}{(2-x)^2}=0.09005\ldots\lt 0.0901`$ and $`\int\frac{-\log(1-x)}{x(2-x)^2}=0.96342\ldots\lt 0.9635`$ bound the same integrals with $`2`$ replaced by $`X\ge2`$.

*$`Q_{\ell\ell}`$.* $`q\ell^2=n_0x^{2\epsilon}(1+\frac\mu x)^2\frac{\ell^2}{(X-x)^2}`$. Use $`\int\frac{\ell^2}{(2-x)^2}=\frac{\pi^2}6`$, and with $`X-x\ge1`$, $`\int\frac{\ell^2}x=2\zeta(3)`$ and $`\int\frac{\ell^2}{x^2}=\frac{\pi^2}3`$.

*$`N`$.* $`k'=mx^\omega\frac{\omega x+\mu(1+\omega)}{(x+\mu)^2}`$ and $`p\ell'=y_0^2`$, so $`\int p\ell'k'=m\omega\int\frac{x^{1+\omega}}{(X-x)^2}+m\mu(1+\omega)\int\frac{x^\omega}{(X-x)^2}`$. Expand $`x^\omega`$. In the first integral
$`-\int\frac{x\log x}{(X-x)^2}=X L_2-\mathrm{Li}_2(\frac1X)\ge\mathcal L_X-\mathrm{Li}`$. And $`\int q\ell k=n_0m\int x^{2\epsilon+\omega}(1+\frac\mu x)\frac\ell{(X-x)^2}\le n_0m\big(\frac{\mathcal L_X}m+0.9635\mu\big)`$, where $`\int\frac\ell{(X-x)^2}=\int\frac{1-x}{m(X-x)}\frac{dx}{1-x}=\frac{\mathcal L_X}m`$.

*$`S`$.* $`pk'^2=m^2x^{2\omega}\frac{1-x}{(X-x)^2}\big(\omega+\frac\mu{x+\mu}\big)^2`$. Since $`\frac d{dx}\big[x^{2\omega}\frac{\mu x}{x+\mu}\big]=x^{2\omega}\big[\frac{2\omega\mu}{x+\mu}+\frac{\mu^2}{(x+\mu)^2}\big]`$ and $`\frac d{dx}\frac{1-x}{(X-x)^2}=-\frac{x+\mu}{(X-x)^3}`$, integration by parts gives exactly

```math
S=m^2\int\Big\{\omega^2x^{2\omega}\frac{1-x}{(X-x)^2}+\mu\frac{x^{1+2\omega}}{(X-x)^3}+bn_0\frac{x^{2\epsilon+2\omega}}{(X-x)^2}\Big\}dx .
```

Expand the powers. In the first term $`-\int\frac{(1-x)\log x}{(X-x)^2}=\mathrm{Li}_2(\frac1X)-mL_2\ge L_1`$, because $`\mathrm{Li}_2'(z)=-\frac{\log(1-z)}z`$ is increasing and equals $`2\log2\lt 1.3863`$ at $`\frac12`$, and $`\frac12-\frac1X=\frac\mu{2X}`$. $`\square`$

The checker confirms the two derivative identities symbolically.

## 7. Small real $`b`$: values at $`X`$

Let $`r_1=n_0mX^{2\epsilon}`$, $`\underline G=1-br_1(1-\log2)`$ and $`\underline K=2-\log m-br_1\big(4-2\log2-\frac{\pi^2}6\big)`$.

**Lemma 7.** Let $`b\gt 0`$ and $`\underline G\gt 0`$, $`\underline K\gt 0`$. Then $`\underline G\le G(X)\le1`$ and $`\underline K\le K(X)\le2-\log m`$. Hence:
(a) if also $`\underline N\gt 0`$ and $`\underline\tau\gt 0`$, $`D(b)\ge D_{\rm low}:=(\underline K+\underline\tau\,\underline G)^2+\pi^2\underline G^2`$.
(b) if $`b\le1`$, $`D(b)\le D_0:=(\frac4\mu+2-\log m)^2+\pi^2`$.

*Proof.* For $`x\gt 1`$: $`q\le n_0X^{2\epsilon}m^2(X-x)^{-2}`$, since $`x^{-\lambda-1}=x^{2\epsilon-2}`$ and $`\frac{x+\mu}x\le m`$. $`G=1-b\int_1^x\frac1{|p|}\int_1^{x'}qG`$. While $`G\gt 0`$ it is decreasing and at most 1, so

```math
1-G\le bn_0X^{2\epsilon}m^2\int_1^X\frac{(X-x)^2}{(x-1)(x+\mu)^2}\cdot\frac{x-1}{m(X-x)}dx=br_1\int_1^X\frac{X-x}{(x+\mu)^2}dx=br_1(1-\log2).
```

As the right side is less than 1, $`G`$ has no zero on $`[1,X]`$. In the same way $`K=K_0-b\int_1^x\frac1{|p|}\int_1^{x'}qK`$, and $`K_0`$ is decreasing with $`K_0(X)=2-\log m`$. While $`K\gt 0`$ we have $`K\le K_0`$ and
$`K\ge K_0-b\int\frac1{|p|}\int qK_0`$. The right side is decreasing in $`x`$. Put $`x+\mu=mz`$, $`1\le z\le2`$, and $`k_0(z)=-\log(z-1)+4-\frac4z\ge K_0`$. The double integral up to $`X`$ is at most $`r_1C`$ with

```math
C=\int_1^2\frac{(2-z)^2}{(z-1)z^2}\int_1^z\frac{k_0(z')}{(2-z')^2}dz'dz .
```

Let $`g=2-\frac2z-\log z`$, so $`g(1)=0`$, $`g'=\frac{2-z}{z^2}`$, and note $`k_0'=-\frac{(2-z)^2}{(z-1)z^2}`$. The inner integral is $`k_0\frac{z-1}{2-z}+g`$. So $`C=\int k_0g'-\int k_0'g=[k_0g]_1^2-2\int k_0'g=2(1-\log2)+2\int_1^2\big(\frac1{z-1}-\frac4{z^2}\big)g\,dz`$. Here
$`\int\frac g{z-1}=2\log2-\frac{\pi^2}{12}`$ and $`4\int\frac g{z^2}=2\log2-1`$. Hence $`C=4-2\log2-\frac{\pi^2}6`$. So the lower bound for $`K`$ is at least $`\underline K\gt 0`$ on $`(1,X]`$ and $`K`$ has no zero there.
(a) follows from (3) and Lemma 6. (b): by Lemma 2 $`\tau\le\frac4\mu`$, so $`K+\tau G\le2-\log m+\frac4\mu`$. By Lemmas 2 and 3 $`\tau(b)\ge\tau(1)\ge-2.819`$, so $`K+\tau G\ge-2.819\gt -\frac4\mu`$. $`\square`$

For $`4\le d\le46`$ and $`b\le1`$ the checker confirms $`\underline G\gt 0`$ and $`\underline K\gt 0`$ in ball arithmetic.

## 8. Enclosures of $`D`$ at given real $`b`$

All numbers are balls (centre, radius) in double precision. Each operation adds a bound for its rounding error (IEEE arithmetic, rounding to nearest). $`\exp`$, $`\log`$, $`\arctan`$ are evaluated by mpmath with 30 digits at both ends of the ball and widened. The self-test compares all of them, and $`D`$ itself, with 50-digit values. The bounds for the series tails below (geometric sums, the constants $`C,C_1,C_2`$ and the majorants) are computed in ordinary double precision and multiplied by slack factors between $`1+10^{-14}`$ and $`1+10^{-7}`$. The relative rounding error of these few operations is of the order $`10^{-15}`$ and each factor is chosen larger than the error it has to cover. The tail bound is then added to the radius with outward rounding. The same holds for the box radii in Section 11.

**Lemma 8 (exterior).** Let $`y=y_0f`$, where $`f`$ is the solution with $`f(0)=0`$, and $`Y=y_s/y`$. Then with $`l=bx^{2\epsilon}`$

```math
Y_s=-Y^2+\frac Y{1-x}+\frac1{1-x}\Big[n_0l-\frac{2(X-1)x^2}{(X-x)^2}\Big], \tag{10}
```

and $`1\le Y\le1+n_0l+2x`$ for $`x\le0.1`$. If $`\hat Y`$ solves (10) with $`\hat Y(s_0)\le Y(s_0)`$ and $`\hat y`$ is the solution of the linear equation with $`\hat y(s_0)=1`$, $`\hat y_s(s_0)=\hat Y(s_0)`$, and $`\hat y(s_1)\gt 0`$, then
$`0\le Y(s_1)-\hat Y(s_1)\le\dfrac{\kappa(s_0)}{\kappa(s_1)}\dfrac{Y(s_0)-\hat Y(s_0)}{\hat y(s_1)^2}`$.

*Proof.* The equation for $`y`$ is $`(\kappa y_s)_s=\big[n_0bE-\frac{2(X-1)x}{(X-x)^2}\big]y`$ (insert $`y=y_0f`$: $`P=\kappa y_0^2`$ and $`W=n_0Ey_0^2`$ give $`(\kappa y_s)_s=y_0^{-1}(Pf_s)_s+f\,(\kappa(y_0)_s)_s`$, and $`(\kappa(y_0)_s)_s=-\frac{2(X-1)x}{(X-x)^2}y_0`$ is an identity in claim 1). This gives (10). Write $`\Phi(Y)`$ for the right side of (10). $`Y\to1`$ as $`s\to-\infty`$ because $`f`$ is asymptotically a multiple of $`x`$.
*Lower bound.* $`(1-x)\Phi(1)=x+n_0l-\frac{2(X-1)x^2}{(X-x)^2}\ge0`$ since $`(X-x)^2-2(X-1)x\ge X(X-0.4)\gt 0`$. So $`z=Y-1`$ satisfies $`z_s\ge-(Y+1-\frac1{1-x})z`$. The coefficient tends to 1 at $`-\infty`$ and $`z\to0`$ there, so $`z`$ times the integrating factor starts at 0 and is nondecreasing. Hence $`z\ge0`$.
*Upper bound.* Let $`a=n_0l`$ and $`\bar Y=1+a+2x`$. Then $`\bar Y_s\ge2x`$ and
$`(1-x)(\bar Y_s-\Phi(\bar Y))\ge2x(1-x)+(1-x)\bar Y^2-\bar Y-a=3x(1-2x)+2ax(1-2x)+(1-x)(a^2+4x^2)\ge0`$. The same comparison applies.
*Difference.* Let $`y`$ be normalised by $`y(s_0)=1`$. $`\kappa(y_s\hat y-y\hat y_s)`$ is constant, so $`\kappa y\hat y(Y-\hat Y)`$ is constant. As $`(\hat y/y)_s\le0`$ and $`\hat y(s_1)\gt 0`$, $`0\lt \hat y\le y`$ on $`[s_0,s_1]`$. $`\square`$

*Taylor steps.* With $`q_1=\frac1{1-x}`$, $`a=\frac x{X-x}`$, $`l`$ we have $`(q_1)_s=q_1^2-q_1`$, $`a_s=a^2+a`$, $`l_s=2\epsilon l`$, so their Taylor coefficients at $`s_0\lt 0`$ follow from recursions and are all nonnegative. $`y_{ss}=q_1y_s+Ty`$, $`T=q_1(n_0l-2(X-1)a^2)`$. Let $`y=\sum y_nh^n`$, let $`r\lt |s_0|`$, and let $`\bar q,\bar T`$ be the values at $`s_0+r`$ of $`q_1`$ and of
$`q_1(n_0l+2(X-1)a^2)`$. Let $`C=\max_{n\le N+1}|y_n|r^n`$ for the computed coefficients. If $`\frac{r\bar q}{N+2}+\frac{r^2\bar T}{(N+1)(N+2)}\le1`$, then $`|y_n|r^n\le C`$ for all $`n`$, by induction in $`(n+1)(n+2)y_{n+2}=\sum_k\big[q_{1,k}(n-k+1)y_{n-k+1}+T_ky_{n-k}\big]`$. So the tails of $`y`$ and $`y_s`$ at $`h=H\lt r`$ are bounded by geometric series.

*Frobenius series at $`s=0`$.* Multiply (4) by $`s`$. $`-sE/\kappa=\frac{s}{e^s-1}e^{2\epsilon s}`$, so $`s\chi_{ss}+\lambda s\chi_s+K(s)\chi=0`$ with $`K=n_0b\frac s{e^s-1}e^{2\epsilon s}+sV`$. $`V=2a_s`$ for $`a=\frac x{x+\mu}`$, $`a_s=a-a^2`$. There are solutions $`\chi_1=s+\sum_{n\ge2}c_ns^n`$ and $`\chi_2=1+\sum_{n\ge2}A_ns^n-n_0b\,\chi_1\log|s|`$ with

```math
n(n+1)c_{n+1}=-\lambda nc_n-\sum_kK_kc_{n-k},\qquad n(n+1)A_{n+1}=-\lambda nA_n-\sum_kK_kA_{n-k}+n_0b\big[(2n+1)c_{n+1}+\lambda c_n\big].
```

Then $`\chi_G=n_0b\chi_1`$ and $`\chi_U=\chi_2+\tau'\chi_1`$ for a constant $`\tau'`$ that is found from the exterior value

```math
\frac{\chi_s}\chi=\frac{n_0bE}{\kappa(Y-L)}-L\quad\text{at }s=-1.25 .
```

($`f_s/f=Y-L\gt 0`$ is checked.) For the tails let $`r=2.2`$. The series $`\frac s{e^s-1}`$ has $`\sum|B_k|r^k/k!=2+\frac r2-\frac r2\cot\frac r2`$. By (6) with $`\varphi=2.6`$ and Cauchy's estimate the coefficients of $`V`$ are at most $`7.0\cdot2.6^{-k}`$. So
$`\sum|K_k|r^k\le\bar K:=n_0be^{2\epsilon r}(2+\frac r2-\frac r2\cot\frac r2)+\frac{7r}{1-r/2.6}`$. With $`\vartheta=\frac{\lambda r}{N+1}+\frac{r\bar K}{N(N+1)}\lt 0.9`$ and $`C_1=\max_{n\le N}|c_n|r^n`$, induction gives $`|c_n|r^n\le C_1`$ for all $`n`$. For $`A_n`$ the same holds with
$`C_2=\max\big(\max_{n\le N}|A_n|r^n,\ \frac{n_0bC_1(2N+1+r)}{N(N+1)(1-\vartheta)}\big)`$. The series are used at $`s=-1.25`$ and at $`s=\log X\le\log3`$, both inside $`|s|\lt 2.2`$. Then (5) gives $`D`$.

The tables use $`N=34`$ or $`42`$ Taylor terms, $`60`$ to $`92`$ Frobenius terms, and start at $`s=-26`$, $`-14`$ or $`-5`$ for $`b\le1`$, $`b\le40`$, $`b\le400`$.

## 9. Large real $`b`$: the logarithmic derivative outside

**Lemma 9.** Let $`d\ge4`$, $`b\ge256`$, $`S=\sqrt{n_0bE/\kappa}`$, $`q_1=\frac1{1-x}`$ and $`m_1=\frac\lambda4+\frac{q_1}4+\eta`$ with $`\eta=0.05`$. For $`s\lt 0`$ the solution $`\chi_U`$ satisfies $`S-m_1\le(\chi_U)_s/\chi_U\le S`$.

*Proof.* $`R=\chi_s/\chi`$ solves $`R_s=\Phi_1(R):=-R^2-\lambda R-V+S^2`$. As $`s\to-\infty`$, $`S\to0`$ and $`R\to0`$ (from $`R=bWf/\phi-L`$ with $`f=O(x)`$, $`W=O(x^{-\lambda})`$, $`\phi\to\phi(0)\gt 0`$). Also $`S_s=\frac S2(q_1-\lambda)`$.
*Upper bound.* $`S_s-\Phi_1(S)=\frac S2(q_1+\lambda)+V\gt 0`$. So $`z=S-R`$ has $`z_s\ge-(S+R+\lambda)z`$ with a coefficient that tends to $`\lambda\gt 0`$, and $`z\to0`$. Hence $`z\ge0`$.
*Lower bound.* With $`(q_1)_s=q_1^2-q_1`$,

```math
\Phi_1(S-m_1)-(S-m_1)_s=2\eta S-V-\Big[-\tfrac3{16}q_1^2+q_1\big(\tfrac14+\tfrac\eta2-\tfrac\lambda8\big)+\eta^2-\tfrac{\lambda\eta}2-\tfrac3{16}\lambda^2\Big].
```

The bracket is decreasing in $`q_1\ge1`$ (its derivative is at most $`-0.375+0.275`$). At $`q_1=1`$ it is $`0.09-0.15\lambda-0.1875\lambda^2\lt 0`$ for $`\lambda\ge\frac12`$. It remains to show $`2\eta S=0.1S\ge V`$. Put $`x=\mu z`$. $`S^2\ge n_0bx^{2\epsilon}\ge96\,\mu^{2\epsilon}z^{2\epsilon}`$ and
$`\mu^{2\epsilon}\ge(2\epsilon)^{2\epsilon}\ge e^{-1/e}\ge0.692`$. So $`0.1S\ge0.815\,z^\epsilon\ge0.815\min(1,z^{1/4})`$, because $`0\lt \epsilon\le\frac14`$. And $`V=\frac{2z}{(1+z)^2}\le\min(\frac12,2z)`$. For $`z\ge\frac14`$, $`0.815\cdot0.707\ge\frac12`$. For $`z\lt \frac14`$, $`0.815z^{1/4}\ge2z`$ as $`z^{3/4}\le0.354`$. So $`S-m_1`$ is a subsolution.
At $`-\infty`$ $`R-(S-m_1)`$ tends to a positive number, and the comparison gives $`R\ge S-m_1`$. $`\square`$

## 10. Large real $`b`$: two-sided bound for $`D`$

Use $`\sigma=n_0bs`$ and $`\delta=\frac1{n_0b}`$. Then (4) becomes $`\sigma\chi_{\sigma\sigma}+\lambda\delta\sigma\chi_\sigma+\tilde K(\sigma)\chi=0`$ with $`\tilde K_k=\delta^k\big[\frac s{e^s-1}e^{2\epsilon s}\big]_k+\delta^{k+1}V_{k-1}`$. The Frobenius series of Section 8 is used in $`\sigma`$ with the same tail argument. Lemma 9 at $`\sigma=-9`$ replaces the exterior solution
(there $`\chi_\sigma/\chi=\delta\chi_s/\chi`$). This encloses $`\chi_U`$ and $`\chi_G=\sigma+\dots`$ and their $`\sigma`$-derivatives at a point $`\sigma_0\gt 0`$ with $`\delta\sigma_0\lt \log X`$.

**Lemma 10.** Let $`\mathcal Q_0=n_0bE/\hat\kappa`$, $`M^2=x^\lambda\delta\sqrt{\mathcal Q_0}`$, $`\psi=M\chi`$, $`z=\int\sqrt{\mathcal Q_0}ds`$, and
$`\mathcal E=\psi_U^2+(\psi_U)_z^2+\pi^2\big(\psi_G^2+(\psi_G)_z^2\big)`$ at $`\sigma_0`$. Let $`t_0=e^{\delta\sigma_0}-1`$, $`t_X=X-1`$ and

```math
\varpi=\sqrt\delta\Big\{\tfrac38\big(t_0^{-1/2}-t_X^{-1/2}\big)+\tfrac{2-\lambda}4\big[\arctan\sqrt t\big]_{t_0}^{t_X}+2\big(\tfrac3{16}\lambda^2+\min(\tfrac12,2\mu)\big)\big[\sqrt t-\arctan\sqrt t\big]_{t_0}^{t_X}\Big\},\quad\bar{\mathcal E}=\mathcal Ee^\varpi .
```

Then with $`a_+=\frac12\big(\bar{\mathcal E}+\sqrt{\bar{\mathcal E}^2-4\pi^2}\big)`$ and $`a_-=\pi^2/a_+`$,

```math
\Big(\frac{\lambda X^{1+\lambda}}2\Big)^2\frac{\delta^2}{M(X)^2}\,a_-\le D\le\Big(\frac{\lambda X^{1+\lambda}}2\Big)^2\frac{\delta^2}{M(X)^2}\,a_+,\qquad M(X)^2=\sqrt\delta\,X^\lambda\sqrt{\frac{X^{-\lambda}}{1-1/X}} .
```

*Proof.* (4) is $`\frac{\mathcal Q_0}{M^2}(M^2\chi_z)_z+(\mathcal Q_0+V)\chi=0`$, so $`\psi_{zz}+\psi=\big(\frac{M_{zz}}M-\frac V{\mathcal Q_0}\big)\psi`$. With $`r=\frac1{x-1}`$: $`(\log\mathcal Q_0)_s=-\lambda-r`$, $`r_s=-(r+r^2)`$, $`\frac{M_s}M=\frac{\lambda-r}4`$, and

```math
\frac{M_{zz}}M=\frac1{\mathcal Q_0}\Big[\frac{(\lambda-r)^2}{16}+\frac{r+r^2}4+\frac{(\lambda-r)(\lambda+r)}8\Big]=\frac1{\mathcal Q_0}\Big[\frac{3r^2}{16}+\frac{(2-\lambda)r}8+\frac{3\lambda^2}{16}\Big]\gt 0 .
```

So $`|\mathcal E_z|\le\big(\frac{M_{zz}}M+\frac V{\mathcal Q_0}\big)\mathcal E`$. Since $`dz=\sqrt{\mathcal Q_0}ds`$, the logarithm of $`\mathcal E`$ changes by at most $`\int\big[\dots+V\big]\mathcal Q_0^{-1/2}ds`$. Now $`\mathcal Q_0^{-1/2}ds=\sqrt\delta\sqrt{x-1}\,x^{(\lambda-3)/2}dx\le\sqrt\delta\frac{\sqrt t}{1+t}dt`$ with $`t=x-1`$. Using $`\int\frac{t^{-3/2}}{1+t}\le\int t^{-3/2}`$, $`\int\frac{t^{-1/2}dt}{1+t}=2\arctan\sqrt t`$,
$`\int\frac{\sqrt t\,dt}{1+t}=2(\sqrt t-\arctan\sqrt t)`$ we get at most $`\varpi`$. The Wronskian $`\psi_U(\psi_G)_z-\psi_G(\psi_U)_z=x^\lambda(\chi_U\chi_{G,\sigma}-\chi_G\chi_{U,\sigma})`$ is constant and equals 1 (its value at $`\sigma\to0`$). So the complex function
$`\psi_U+i\pi\psi_G`$ satisfies $`|\psi|^2|\psi_z|^2\ge\pi^2`$ and $`|\psi|^2+|\psi_z|^2\le\bar{\mathcal E}`$ at $`X`$. Hence $`a=|\psi(X)|^2`$ obeys $`a+\pi^2/a\le\bar{\mathcal E}`$, that is $`a_-\le a\le a_+`$. By (5) and $`\frac1{(1-\epsilon)b}=\frac\delta2`$, $`D=\big(\frac{\lambda X^{1+\lambda}}2\big)^2\delta^2\frac a{M(X)^2}`$. $`\square`$

For $`u\gt 16`$ and $`v\le100`$ the bounds are evaluated at the nodes with $`\sigma_0=\min(36,\frac1{2\delta})`$. For all later nodes one evaluation with the ball $`0\le\delta\le\delta_{\max}`$ and $`\sigma_0=4`$ gives $`D\le C_du^{-3}`$. There the terms $`-t_X^{-1/2}`$ and those at $`t_0`$ in the brackets of $`\varpi`$ are dropped, which only increases $`\varpi`$. If $`v_*`$ is the last node, then $`u\ge v`$ and $`\varrho\le1`$ give
$`h\sum_{v_n\gt v_*}\varrho D\le C_dh\sum_{v_n\gt v_*}v_n^{-3}\le\frac{C_d}{2v_*^2}`$.

## 11. All $`d\ge401`$

Let $`\mathsf h=\frac\epsilon2+\frac b4`$ and $`D_{\rm app}=\mathsf h^{-2}\big(1+2\epsilon+b\log2-\frac{2\epsilon^2}{\mathsf h}\big)`$. This is the comparison function of the proposers' note. With $`\int_0^\infty\frac{du}{(u^2+a^2)^2}=\frac\pi{4a^3}`$, $`\int\frac{u^2du}{(u^2+a^2)^2}=\frac\pi{4a}`$, $`\int\frac{du}{(u^2+a^2)^3}=\frac{3\pi}{16a^5}`$ and $`a^2=2\epsilon`$,

```math
\int_0^\infty D_{\rm app}du=\pi\sqrt2\,\epsilon^{-3/2}\big[1+(2\log2-1)\epsilon\big]\quad\text{exactly.} \tag{11}
```

**Lemma 11.** $`D-D_{\rm app}\ge-17`$ for $`0\lt b\le1`$ and $`0\lt \epsilon\le\frac1{401}`$.

*Proof.* By Lemma 7(a) it is enough to show $`D_{\rm low}-D_{\rm app}\ge-17`$ together with $`\underline N,\underline G,\underline K,\underline\tau\gt 0`$. Put $`\rho=\mu+b`$, $`\mu=\rho o`$, $`b=\rho(1-o)`$, $`0\le o\le1`$. $`\bar S/\rho`$ and $`\mathsf h/\rho`$ are smooth and positive functions of $`(\rho,o)`$, so
$`\mathcal F(\rho,o)=\rho^2(D_{\rm low}-D_{\rm app})`$ is smooth on the closed region. Symbolically $`\mathcal F(0,o)=0`$ and $`\partial_\rho\mathcal F(0,o)=0`$ for all $`o`$ (claim 1 block of the checker, valid for all values of the numerical constants of Lemma 6). So for $`\rho\le0.0004`$, $`D_{\rm low}-D_{\rm app}=\frac12\partial_\rho^2\mathcal F`$ at an intermediate point, which is enclosed on
700 cells in $`o`$ by second order automatic differentiation in ball arithmetic. For $`0.0004\le\rho\le1.01`$ the region $`\mu\le\mu(\frac1{401})`$, $`b\le1`$ is covered by boxes (ratio 1.02 in $`\rho`$, 80 cells in $`o`$), and on each box $`\mathcal F`$ is bounded below by its second order Taylor formula at the centre, with the second derivatives enclosed on the whole box. There are 32380 cells.
The smallest lower bound is $`-15.83`$, and all four quantities are positive. $`\square`$

Consequently, as $`D\ge0`$ and $`D_{\rm app}\le\frac{16}{u^4}(1+2\epsilon+u^2\log2)`$,

```math
I_0\ge\int_0^1D\,du\ge\int_0^\infty D_{\rm app}du-17-16\Big[\frac{1+2\epsilon}3+\log2\Big]=:\int_0^\infty D_{\rm app}du-\Lambda,\qquad\Lambda\le33.46 .
```

Since $`\frac\lambda{(1-\epsilon)^2}=1-\frac{\epsilon^2}{(1-\epsilon)^2}`$, (1) and (11) give

```math
\frac{R_0}{\Delta R}\ge\Big(1-\frac{\epsilon^2}{(1-\epsilon)^2}\Big)\Big(1+(2\log2-1)\epsilon-\frac{\Lambda}{\pi\sqrt2}\epsilon^{3/2}\Big). \tag{12}
```

The right side is larger than 1 if and only if $`\Lambda\lt \pi\sqrt2\,\epsilon^{-1/2}\big(2\log2-1-\frac\epsilon\lambda\big)`$, since $`\frac{(1-\epsilon)^2}\lambda=1+\frac{\epsilon^2}\lambda`$. The right side of this condition decreases in $`\epsilon`$ and $`\Lambda`$ increases in $`\epsilon`$. At $`\epsilon=\frac1{401}`$ the values are $`33.46`$ and $`34.14`$. So $`R_0\gt \Delta R`$ for all $`d\ge401`$.
For (c): $`\frac{33.46}{\pi\sqrt2}\le7.532`$, and the second factor in (12) is at most $`1+0.387\epsilon`$, so the first factor costs at most $`\epsilon^2\cdot1.007\le0.051\,\epsilon^{3/2}`$. The sum is below $`7.6\,\epsilon^{3/2}`$. It is also smaller than $`(2\log2-1)\epsilon`$ for $`d\ge401`$, because $`7.6/\sqrt{401}\lt 0.3796\lt 2\log2-1`$. This is the last statement of (c).

## 12. Proof of the theorem

*(a), $`4\le d\le45`$.* $`I_0\le h\sum\Psi(nh)+5.46\cdot10^{-5}`$ by Lemma 5. The sum is bounded above by four parts. Nodes with $`v\le-12.2`$ (they have $`b\le1`$): $`D\le D_0`$ (Lemma 7(b)) and $`\varrho\le e^v`$, a geometric series. Nodes with $`v\ge-12`$ and $`u\le16`$: enclosures of Section 8. Nodes with $`u\gt 16`$ and $`v\le100`$: Lemma 10. Later nodes: the bound at the end of Section 10. With (1), all upper bounds are below 1.
The largest is at $`d=45`$: $`R_0/\Delta R\le1-7.66\cdot10^{-5}`$.

*(b), $`46\le d\le400`$.* $`I_0\ge`$ (partial sum of lower bounds) $`-5.46\cdot10^{-5}`$. For $`d=46`$ the nodes up to $`v=100`$ are used, with $`D\ge D_{\rm low}`$ at fifty nodes of very small $`u`$. The result is $`R_0/\Delta R\ge1+7.64\cdot10^{-6}`$. For $`47\le d\le90`$ the nodes up to $`u=16`$ and for $`91\le d\le400`$ those up to $`u=6.3`$ are enough. The lower bounds of the ratio are at least $`1+7.3\cdot10^{-5}`$.
All bounds are listed in `runs/enclosures.csv`, two-sided for $`4\le d\le48`$. Every decimal bound in this text is rounded outward, and claims 2 to 6 test the decimals as they are stated here.

*(b) and (c), $`d\ge401`$.* Section 11.

*(d)* Multiply the enclosures of $`R_0/\Delta R-1`$ at $`d=45,46`$ by $`\Delta R`$. $`\square`$

## 13. What is new and what is not

The closest earlier result is the note of X. Zhang and Z. Cui, "When does the static term overtake sound?" (github.com/DelicateNorman/sound-crossing, commit bea5a616). It proves $`R_0/\Delta R=1+(2\log2-1)/d+O(d^{-3/2})`$ without an effective constant or cutoff, and it gives an uncertified numerical table that locates the crossing. The question, the function $`D_{\rm app}`$, its integral (11),
the coefficient and the numerical location are theirs. The table of J. Virrueta (arXiv 2612.31489) for $`d\le10`$ is numerical. The linear equation itself is known. For every $`d`$ the equation for $`y=y_0f`$ in Lemma 8 is the scalar graviton equation of the AdS soliton found by N. R. Constable and R. C. Myers (hep-th/9908175, section 3.2). With $`x=r^{-d}`$, their dimension parameter equal to $`d-1`$, and unit horizon radius and length $`L`$,
the last term of their potential (43) corresponds to the term $`\frac{2(X-1)x}{(X-x)^2}`$ here, and their mass parameter is $`M^2=-d^2n_0b`$. For $`d=6`$ it is also the equation for $`S_4`$ in (14) of R. C. Brower, S. D. Mathur and C.-I. Tan (hep-th/0003115). The identities for this term, for every $`d`$ and for $`d=6`$, are part of claim 1.
To our knowledge the following is new: the map (2) from the capacity problem, with the horizon and boundary data, to this known equation, the exact identity (3) for the integrand, the explicit error bounds that follow from it, the certified signs for $`4\le d\le400`$, and the explicit inequality for $`d\ge401`$. Together they decide every integer $`d\ge4`$.
The question for non-integer $`d`$ (a single crossing of the continuous function) is not treated.
