# Three separated drag peaks for a bed with two harmonics

## 0. Setting and results

$`\mathbb T=\mathbb R/2\pi\mathbb Z`$, $`b(x)=\cos 2x+c\cos x+s\sin x`$, $`G(x)=2\sum_{n\ge1}\sin(nx)/n^2`$.
A **pressure** for $`(c,s,e)`$, $`e\gt 0`$, is a probability measure $`\mu`$ with

```math
g_\mu(x):=\int b\,d\mu+e\,(G*\mu)(x)-b(x)\ \ge 0\qquad(x\in\mathbb T). \tag{0}
```

$`D_\mu=\int b'\,d\mu`$. For any probability measure $`\nu`$ we use the same notation $`g_\nu`$, $`D_\nu`$. Put $`L=4+|c|+|s|`$. Then $`|b''|\le L`$.

Facts on $`G`$. $`G`$ is odd and continuous, $`|G|\le \pi^2/3`$, and $`G(x)=\int_0^xK`$ with $`K(x)=-2\log|2\sin(x/2)|=\sum_{n\ne0}e^{inx}/|n|`$ (in $`L^2`$). $`K`$ is even and $`K\ge-2\log2`$. On $`(0,\pi)`$ $`G''=-\cot(x/2)\lt 0`$ and $`G(0)=G(\pi)=0`$, so $`G\gt 0`$ there.

**Theorem 2 (answer to the question: yes).** Let $`c=-3\cdot10^{-6}`$, $`s=1/2`$ and
$`e_1=0.00001715`$, $`e_2=0.0000172`$, $`e_3=0.0149`$, $`e_4=0.015`$, $`e_5=1.4`$. Then

```math
D(e_1)\gt 0.000293,\quad D(e_2)\lt 0.000222,\quad D(e_3)\gt 0.18115,\quad D(e_4)\lt 0.181147,\quad D(e_5)\gt 1.7 .
```

So $`D(e_1)\gt D(e_2)\lt D(e_3)\gt D(e_4)\lt D(e_5)`$. The same five bounds hold for every bed with $`|c+3\cdot10^{-6}|+|s-1/2|\le10^{-32}`$.

**Theorem 3 (a whole region of beds).** There are $`c_0,\sigma_0\gt 0`$ such that for all $`-c_0\lt c\lt 0`$ and $`|s-1/2|\lt \sigma_0`$ there are $`0\lt e_1\lt \dots\lt e_5`$ with $`D(e_1)\gt D(e_2)\lt D(e_3)\gt D(e_4)\lt D(e_5)`$.

Theorem 2 is proved in Sections 1 to 5 with a finite interval computation (`verify.py`). Theorem 3 is proved in Section 6. It uses the computation only at $`c=0`$, $`s=1/2`$. We give no value for $`c_0`$ and $`\sigma_0`$, and we do not claim that the bed of Theorem 2 lies in that region.

## 1. Existence, uniqueness, continuity

These facts are in the note of Zhang and Cui (Sections 3 and 4). We include short proofs. The uniqueness proof below uses averages of $`K`$ and does not need slope matching.

**Lemma 1.** For every $`(c,s,e)`$ with $`e\gt 0`$ there is exactly one pressure $`\mu`$. It satisfies $`g_\mu=0`$ on $`\operatorname{supp}\mu`$. The map $`(c,s,e)\mapsto\mu`$ is weakly continuous, and so $`D`$ is continuous.

*Existence.* Let $`a(x,y)=b(y)-b(x)+eG(x-y)`$. Then $`a(y,x)=-a(x,y)`$. On the grid $`X_N`$ of $`N`$ equispaced points the matrix $`a`$ is skew. By the minimax theorem the symmetric game has value zero, so there is a probability $`\mu_N`$ on $`X_N`$ with $`\int a(x,y)\,d\mu_N(y)\ge0`$ for $`x\in X_N`$. Take a weak limit $`\mu`$ along a subsequence. Since $`a`$ is uniformly continuous, $`\int a(x,y)\,d\mu(y)\ge0`$ for all $`x`$. This is (0).

*Contact.* $`\int g_\mu\,d\mu=e\iint G(x-y)\,d\mu\,d\mu=0`$ because $`G`$ is odd. As $`g_\mu\ge0`$ is continuous, $`g_\mu=0`$ on $`\operatorname{supp}\mu`$.

*One-sided slopes.* For $`r\gt 0`$ let $`K_r^+(z)=(G(z+r)-G(z))/r`$ and $`K_r^-(z)=(G(z)-G(z-r))/r`$. These are averages of $`K`$ over $`[z,z+r]`$ and $`[z-r,z]`$, and $`K_r^+(-z)=K_r^-(z)`$. If $`g_\mu(y)=0`$, then $`h=g_\mu+b`$ satisfies $`h\ge b`$ with equality at $`y`$, so

```math
e(K_r^+*\mu)(y)=\tfrac{h(y+r)-h(y)}r\ge\tfrac{b(y+r)-b(y)}r\ge b'(y)-\tfrac{Lr}2,\qquad
e(K_r^-*\mu)(y)\le b'(y)+\tfrac{Lr}2. \tag{1}
```

*Uniqueness.* Let $`\mu,\nu`$ be two pressures. By oddness of $`G`$, $`\int g_\nu d\mu+\int g_\mu d\nu=0`$. Both terms are nonnegative, so both vanish, and $`g_\mu=g_\nu=0`$ on $`\operatorname{supp}\mu\cup\operatorname{supp}\nu`$. So (1) holds for both measures at all these points. Let $`\sigma=\mu-\nu`$. Then

```math
e\iint K_r^+(x-y)d\sigma(y)d\sigma(x)=e\!\int\! K_r^+*\mu\,d\mu+e\!\int\! K_r^+*\nu\,d\nu-e\!\int\! K_r^+*\nu\,d\mu-e\!\int\! K_r^+*\mu\,d\nu .
```

Exchanging the two variables turns $`K_r^+`$ into $`K_r^-`$ in the first two terms. By (1) they are at most $`D_\mu+Lr/2`$ and $`D_\nu+Lr/2`$. The integrals in the last two terms are at least $`D_\mu-Lr/2`$ and $`D_\nu-Lr/2`$. So the left side is at most $`2Lr`$. The Fourier coefficients of $`K_r^+`$ are $`\frac1{|n|}\frac{e^{inr}-1}{inr}`$ for $`n\neq0`$ and $`0`$ for $`n=0`$. They are absolutely summable. The left side is real, so it equals $`e\sum_{n\ne0}|\hat\sigma_n|^2\frac{\sin nr}{|n|\,nr}`$. Multiply by $`r`$ and integrate over $`0\lt r\lt \rho`$:

```math
\sum_{n\ne0}\frac{|\hat\sigma_n|^2}{|n|}\,\frac{1-\cos n\rho}{n^2}\le\frac{2L\rho^3}{3e}.
```

All terms are nonnegative. For fixed $`n`$ divide by $`\rho^2`$ and let $`\rho\to0`$. This gives $`\hat\sigma_n=0`$. Also $`\hat\sigma_0=0`$. So $`\mu=\nu`$.

*Continuity.* If $`(c_k,s_k,e_k)\to(c,s,e)`$ with $`e\gt 0`$, every weak limit of the pressures satisfies (0) in the limit, so it is the pressure for $`(c,s,e)`$. By compactness the whole sequence converges weakly. $`b'`$ converges uniformly, so $`D`$ converges. $`\square`$

## 2. A stability bound for the drag

**Lemma 2.** Let $`F\in C^1[-1,1]`$, $`F\ge0`$, $`F(0)\le\varepsilon`$ and $`|F'(t)-F'(0)|\le M|t|^{1/2}`$, with $`M\gt 0`$ and $`3\varepsilon\le M`$. Then $`|F'(0)|\le(3M^2\varepsilon)^{1/3}`$.

*Proof.* Let $`v=|F'(0)|`$. Going from $`0`$ in the direction in which $`F`$ decreases, $`0\le F\le\varepsilon-vt+\frac23Mt^{3/2}`$ for $`0\le t\le1`$. If $`v\gt M`$, then $`t=1`$ gives $`v\le\varepsilon+\frac23M\lt \varepsilon+\frac23v`$, so $`v\lt 3\varepsilon\le M`$, a contradiction. So $`v\le M`$ and we may take $`t=(v/M)^2`$. This gives $`0\le\varepsilon-\frac{v^3}{3M^2}`$. $`\square`$

**Theorem 1.** Let $`\mu`$ be the pressure for $`(c,s,e)`$. Let $`\nu`$ be a probability measure such that $`H:=e\,G*\nu`$ is $`C^1`$ with $`|H'(x+t)-H'(x)|\le M_0|t|^{1/2}`$ for $`|t|\le1`$, and let $`g_\nu\ge-\varepsilon`$ on $`\mathbb T`$ with $`\varepsilon\ge0`$. Put $`M\ge M_0+L`$ and assume $`3\varepsilon\le M`$. Then

```math
|D_\mu-D_\nu|\le2\,(3M^2\varepsilon)^{1/3}.
```

*Proof.* As before, $`\int g_\nu d\mu+\int g_\mu d\nu=0`$, by oddness of $`G`$. Since $`g_\mu\ge0`$, $`\int g_\nu d\mu\le0`$. Since $`g_\nu\ge-\varepsilon`$, $`\int g_\mu d\nu=-\int g_\nu d\mu\le\varepsilon`$. Define

```math
\Psi(t)=\int\big(g_\nu(x+t)+\varepsilon\big)d\mu(x),\qquad \Phi(t)=\int g_\mu(x+t)\,d\nu(x).
```

Both are nonnegative, $`\Psi(0)\le\varepsilon`$ and $`\Phi(0)\le\varepsilon`$. First, $`\Psi'(t)=\int(H'-b')(x+t)\,d\mu(x)`$. Second, by Fubini and oddness of $`G`$,

```math
\Phi(t)=\int b\,d\mu-\int H(y-t)\,d\mu(y)-\int b(x+t)\,d\nu(x),\qquad \Phi'(t)=\int H'(y-t)\,d\mu(y)-\int b'(x+t)\,d\nu(x).
```

So $`\Phi`$ is $`C^1`$ although $`\mu`$ is only a measure. For $`|t|\le1`$ we have $`L|t|\le L|t|^{1/2}`$, so $`\Psi'`$ and $`\Phi'`$ satisfy the condition of Lemma 2 with $`M`$. Finally

```math
\Phi'(0)-\Psi'(0)=\Big(\int H'd\mu-D_\nu\Big)-\Big(\int H'd\mu-D_\mu\Big)=D_\mu-D_\nu .
```

Lemma 2 bounds each term on the left. $`\square`$

**Corollary (other beds).** Let $`\nu,\varepsilon,M`$ be as in Theorem 1 for $`b`$. Let $`\tilde b=b+\beta`$ with $`\beta=\Delta_c\cos x+\Delta_s\sin x`$, $`|\Delta_c|+|\Delta_s|\le\rho`$, and let $`\tilde D(e)`$ be the drag for $`\tilde b`$. If $`3(\varepsilon+2\rho)\le M`$, then $`|\tilde D(e)-D_\nu|\le2\,(3(M+2\rho)^2(\varepsilon+2\rho))^{1/3}+\rho`$.

*Proof.* The gap of $`\nu`$ for $`\tilde b`$ is $`g_\nu+\int\beta d\nu-\beta\ge-\varepsilon-2\rho`$. The constant $`L`$ grows by at most $`\rho`$. Theorem 1 compares $`\tilde D(e)`$ with $`\int\tilde b'd\nu`$, and $`|\int\beta'd\nu|\le\rho`$. $`\square`$

## 3. The explicit measures

Data: $`q_1,q_2`$ and $`w_1,w_2\gt 0`$. The contacts are $`[r_j,d_j]=[q_j-w_j,q_j+w_j]`$. The cavities are $`(d_1,r_2)`$ and $`(d_2,r_1+2\pi)`$, with half lengths $`h_1,h_2\gt 0`$. So $`h_1+h_2+w_1+w_2=\pi`$. Below $`i\in\{1,2\}`$ is a cavity, $`w_i`$ belongs to the contact on its left and $`w_{n}`$ to the contact on its right, and $`(d,r)`$ are its ends.

**The function $`S`$.** For $`|z|\lt 1`$, with principal roots,

```math
S(z)=e^{i(w_1+w_2-\pi)/2}\prod_{j=1}^2\Big(\frac{1-ze^{-id_j}}{1-ze^{-ir_j}}\Big)^{1/2}=\sum_{m\ge0}S_mz^m .
```

With $`\kappa_m=\frac1{2m}\sum_j(e^{-imr_j}-e^{-imd_j})`$ the logarithm of the product is $`\sum\kappa_mz^m`$, so $`S_0=e^{i(w_1+w_2-\pi)/2}`$ and $`S_m=\frac1m\sum_{k=1}^mk\,\kappa_kS_{m-k}`$. Note $`\operatorname{Re}S_0=\sin\frac{w_1+w_2}2\gt 0`$. $`S`$ is in the Hardy space $`H^\varrho`$ for all exponents $`1\le\varrho\lt 2`$, because only the simple factors $`(1-ze^{-ir_j})^{-1/2}`$ are unbounded.

*Boundary values.* For $`0\lt \theta\lt 2\pi`$, $`\arg(1-e^{i\theta})=(\theta-\pi)/2`$. So the root with index $`j`$ has argument $`\frac14[(x-d_j)-(x-r_j)]`$ with both differences reduced to $`(0,2\pi)`$. This is $`-w_j/2`$ if $`x`$ is not in $`[r_j,d_j]`$ and $`-w_j/2+\pi/2`$ if $`x`$ is inside. Together with the prefactor, $`S\gt 0`$ inside the contacts and $`S=-i|S|`$ in the cavities, where

```math
|S(e^{ix})|^2=\prod_j\Big|\frac{\sin\frac{x-d_j}2}{\sin\frac{x-r_j}2}\Big| .
```

**The polynomial $`P`$.** $`P(x)=p_0+2\operatorname{Re}(p_1e^{ix}+p_2e^{2ix})`$ with $`P_{-m}=\overline{p_m}`$ and

```math
P_{-2}S_0=-\frac{2i}e,\qquad P_{-1}S_0+P_{-2}S_1=-\frac{i(c+is)}{2e},\qquad p_0=\frac{1-\operatorname{Re}(P_{-1}S_1+P_{-2}S_2)}{\operatorname{Re}S_0}. \tag{2}
```

Let $`\delta=\operatorname{Im}(p_0S_0+P_{-1}S_1+P_{-2}S_2)`$, $`W=PS`$ on the circle, and

```math
p=\tfrac1{2\pi}PS\ \text{ on the contacts},\quad p=0\ \text{ in the cavities},\qquad \gamma=eP|S|\ \text{ in the cavities},\quad\gamma=0\ \text{ on the contacts}.
```

**Lemma 3.** Suppose $`P\gt 0`$ at $`r_1,d_1,r_2,d_2`$ and $`P\lt 0`$ at some point of each cavity. Then $`P`$ has exactly two zeros in each cavity, both simple, and none on the contacts. $`\nu=p\,dx`$ is a probability measure. $`H=e\,G*\nu`$ has an absolutely continuous derivative, and $`u=H-b`$ satisfies $`u''=\gamma+e\delta`$ almost everywhere.

*Proof.* $`P`$ is a nonzero trigonometric polynomial of degree at most 2, so it has at most 4 zeros in a period. Each cavity contains at least two sign changes. So the first statement holds, and $`P\gt 0`$ on the contacts. Hence $`p\ge0`$. The density $`p`$ is in $`L^\varrho`$ for all $`1\le\varrho\lt 2`$.

Write $`b=2\operatorname{Re}(b_1e^{ix}+b_2e^{2ix})`$, $`b_1=(c-is)/2`$, $`b_2=1/2`$. The coefficients of $`\frac ieb''`$ at $`-2`$ and $`-1`$ are $`-\frac{2i}e`$ and $`-\frac{i(c+is)}{2e}`$. By (2) they equal those of $`W`$. So $`f:=W-\frac ieb''`$ has only frequencies $`\ge0`$ and lies in $`H^\varrho`$ for every $`1\le\varrho\lt 2`$, with $`f(0)=1+i\delta`$. On the circle $`\operatorname{Re}f=\operatorname{Re}W=2\pi p`$. So $`\int p\,dx=\operatorname{Re}f(0)=1`$, and by the Schwarz integral formula, which holds for $`f\in H^\varrho`$ with $`1\le\varrho\lt 2`$, $`f(z)=1+i\delta+2\sum_{n\ge1}m_nz^n`$ with $`m_n=\int e^{-iny}d\nu(y)`$. The $`n`$-th Fourier coefficient of $`G`$ is $`-i/n^2`$ for $`n\ge1`$. So $`H''=2\operatorname{Re}\sum_{n\ge1}iem_ne^{inx}=-e(\operatorname{Im}f-\delta)`$ as distributions, and the right side is in $`L^\varrho`$ for $`1\le\varrho\lt 2`$. So $`H'`$ is absolutely continuous. On the circle $`\operatorname{Im}f=\operatorname{Im}W-b''/e=-\gamma/e-b''/e`$. So $`H''=\gamma+b''+e\delta`$. $`\square`$

**Lemma 4 (drag).** With $`f_1=W_1+\frac ieb_1`$, $`f_2=W_2+\frac{4i}eb_2`$, where $`W_1=P_{-2}S_3+P_{-1}S_2+p_0S_1+p_1S_0`$ and $`W_2=P_{-2}S_4+P_{-1}S_3+p_0S_2+p_1S_1+p_2S_0`$,

```math
D_\nu=\operatorname{Re}\big(i\,b_1\overline{f_1}+2i\,b_2\overline{f_2}\big).
```

*Proof.* $`b'=2\operatorname{Re}(ib_1e^{ix}+2ib_2e^{2ix})`$, $`\int e^{inx}d\nu=\overline{m_n}`$ and $`2m_n=f_n=W_n+\frac ien^2b_n`$. $`\square`$

## 4. Bounds for the gap and for its slope

For each cavity put $`A_i=\int\gamma\,dx`$ and $`B_i=\int(x-\bar x_i)\gamma\,dx`$, where $`\bar x_i`$ is the midpoint. An exact pressure with this contact set has $`A_i=B_i=\delta=0`$. Our data are decimal numbers, so these quantities are only tiny. We bound them and then use Theorem 1.

**Lemma 5 (quadrature).** Let $`h=h_i`$, $`T_1(u)=1/(1+e^{-2u})`$, $`T_2(u)=1/(1+e^{2u})`$, $`x=d+2hT_1(u)`$, and let

```math
\varphi(u)=e\,P(x)\,|S|\,4hT_1T_2 ,\qquad A_i=\int_{\mathbb R}\varphi\,du,\qquad B_i=\int_{\mathbb R}h(T_1-T_2)\varphi\,du .
```

Let $`Q^*\ge\frac{\sinh h}{\sin h}\cdot\frac{\cosh(h/2)}{\min(\sin w_i,\sin(h+w_i))}`$, $`P^*=|p_0|+2|p_1|e^h+2|p_2|e^{2h}`$ and $`C=e\,h\,P^*\sqrt{Q^*}`$. For a step $`\eta_0\gt 0`$ and integers $`k_0\lt 0\lt k_1`$,

```math
\Big|A_i-\eta_0\sum_{k=k_0}^{k_1}\varphi(k\eta_0)\Big|\le\frac{32\,C/3}{e^{\pi^2/(2\eta_0)}-1}+4Ce^{-k_1\eta_0}+\tfrac43Ce^{3k_0\eta_0}.
```

The same holds for $`B_i`$ with an additional factor $`h`$ on the right.

*Proof.* We have $`x-d=2hT_1`$, $`r-x=2hT_2`$ and $`dx/du=4hT_1T_2`$. Write $`\operatorname{sc}(y)=\sin(y/2)/(y/2)`$. In the cavity

```math
|S|=\sqrt{T_1/T_2}\,\sqrt{Q(x)},\qquad Q(x)=\frac{\operatorname{sc}(x-d)}{\operatorname{sc}(r-x)}\cdot\frac{\sin(\frac{r-x}2+w_n)}{\sin(\frac{x-d}2+w_i)} .
```

So $`\varphi=4ehP(x)\sqrt{Q(x)}\,T_1^{3/2}T_2^{1/2}`$. The map $`u\mapsto x`$ sends the strip $`|\operatorname{Im}u|\le\pi/4`$ into the closed disc $`B`$ with diameter $`[d,r]`$, because $`x=\bar x+h\tanh u`$ and $`|\tanh u|\le1`$ there.

*Bound of $`Q`$ on $`B`$.* Let $`x\in B`$ and $`y=x-d`$ or $`y=r-x`$. Then $`|y|\le2h`$, $`0\le\operatorname{Re}y\le2h\lt 2\pi`$ and $`|\operatorname{Im}y|\le h`$. From the power series $`|\operatorname{sc}(y)|\le\sinh(h)/h`$. From the product $`\operatorname{sc}(y)=\prod_{k\ge1}(1-\frac{y^2}{4\pi^2k^2})`$ and $`|1\pm\frac y{2\pi k}|\ge1\pm\frac{\operatorname{Re}y}{2\pi k}`$ we get $`|\operatorname{sc}(y)|\ge\operatorname{sc}(\operatorname{Re}y)\ge\operatorname{sc}(2h)=\sin(h)/h`$. For $`\zeta=\alpha+i\beta`$, $`|\sin\zeta|^2=\sin^2\alpha+\sinh^2\beta`$. So the last numerator is at most $`\cosh(h/2)`$, and the last denominator is at least $`\sin\alpha`$ with $`\alpha\in[w_i,h+w_i]\subset(0,\pi)`$, hence at least $`\min(\sin w_i,\sin(h+w_i))`$ by concavity. So $`|Q|\le Q^*`$ on $`B`$. The zeros of the four factors are real points outside $`B`$ (for the last numerator the first one is $`r+2w_n`$). So $`Q`$ is analytic without zeros near $`B`$, and $`\sqrt Q`$ is analytic there with the positive branch on $`[d,r]`$. On $`B`$ also $`|P|\le P^*`$.

*Bound of the rest.* On $`|\operatorname{Im}u|\le\pi/4`$ we have $`\operatorname{Re}e^{\pm2u}\ge0`$, so $`|1+e^{\pm2u}|\ge\max(1,|e^{\pm2u}|)`$. With $`t=\operatorname{Re}u`$, $`|T_1^{3/2}T_2^{1/2}|\le e^{-t}`$ for $`t\ge0`$ and $`\le e^{3t}`$ for $`t\le0`$. So $`|\varphi|\le4Ce^{-t}`$ or $`4Ce^{3t}`$, and $`\int|\varphi(t+iy)|dt\le N:=\frac{16}3C`$ for $`|y|\le\pi/4`$.

*Trapezoidal rule.* Moving the line of integration gives $`|\hat\varphi(\xi)|\le Ne^{-\pi|\xi|/4}`$ for $`\hat\varphi(\xi)=\int\varphi e^{-i\xi u}du`$. By Poisson summation $`\eta_0\sum_{k\in\mathbb Z}\varphi(k\eta_0)-\int\varphi=\sum_{m\ne0}\hat\varphi(2\pi m/\eta_0)`$. This is at most $`2N/(e^{\pi^2/(2\eta_0)}-1)`$ in modulus. The omitted terms are at most $`\eta_0\sum_{k\gt k_1}4Ce^{-k\eta_0}\le4Ce^{-k_1\eta_0}`$ and $`\eta_0\sum_{k\lt k_0}4Ce^{3k\eta_0}\le\frac43Ce^{3k_0\eta_0}`$. For $`B_i`$ use $`|x-\bar x|\le h`$ on $`B`$. $`\square`$

`verify.py` uses $`\eta_0=1/20`$, $`k_0=-720`$, $`k_1=2160`$.

**Lemma 6 (gap).** Under the hypothesis of Lemma 3 let $`\eta=e|\delta|`$, $`A=\max|A_i|`$, $`B=|B_1|+|B_2|`$ and

```math
\tau=A+2\pi\eta,\quad\tau_2=2\tau+\frac B{2\pi},\quad\tau_3=\tau_2+2\pi\eta,\quad\varepsilon=(2\pi\tau_2+B)+2\pi\tau_3 .
```

Then $`g_\nu\ge-\varepsilon`$ on $`\mathbb T`$.

*Proof.* Let $`a=u'(r_1)`$. By Lemma 3, $`u''=e\delta`$ on the contacts. So $`|u'-a|\le2\pi\eta`$ on $`[r_1,d_1]`$, and $`|u'-a|\le|A_1|+2\pi\eta`$ on $`[r_2,d_2]`$. At $`r_1+2\pi`$ periodicity gives $`u'=a`$. So $`|u'-a|\le\tau`$ on all contacts. In a cavity, integration by parts gives $`\int u'dx=h_i(u'(r)+u'(d))-B_i`$, since $`\int(x-\bar x_i)e\delta\,dx=0`$. So $`|\int_{\rm cav}u'-2h_ia|\le2h_i\tau+|B_i|`$. Adding up over the period, $`0=\int_{\mathbb T}u'`$ gives $`2\pi|a|\le2\pi\tau+B`$. So $`|u'|\le\tau_2`$ on the contacts, and $`|\int_{\rm cav}u'|\le2h_i\tau_2+|B_i|`$. Hence $`u`$ varies by at most $`\varepsilon_0:=2\pi\tau_2+B`$ over the union of the contacts.

Inside a cavity $`(d,r)`$ let $`z_1\lt z_2`$ be the zeros of $`P`$. There $`\gamma\gt 0`$ on $`(d,z_1)`$ and $`(z_2,r)`$, and $`\gamma\lt 0`$ on $`(z_1,z_2)`$. Let $`v(x)=u'(x)-e\delta(x-d)`$, so $`v'=\gamma`$. On $`(d,z_1)`$ $`v\ge v(d)\ge-\tau_2`$. On $`(z_1,z_2)`$ $`v`$ decreases. Let $`m`$ be the first point of $`[z_1,z_2]`$ with $`v\le-\tau_2`$, or $`m=z_2`$ if there is none. Then $`u'\ge-\tau_2-2\pi\eta=-\tau_3`$ on $`(d,m)`$. On $`(m,z_2)`$ $`v\le-\tau_2`$, so $`u'\le\tau_3`$. On $`(z_2,r)`$ $`u'(x)=u'(r)-\int_x^r(\gamma+e\delta)\le\tau_2+2\pi\eta=\tau_3`$. So $`u\ge\min(u(d),u(r))-2\pi\tau_3`$ in the cavity.

Finally $`g_\nu=\int b\,d\nu+u`$ and $`\int g_\nu d\nu=0`$ by oddness of $`G`$. So $`-\int b\,d\nu`$ is an average of $`u`$ over the contacts. Hence $`|g_\nu|\le\varepsilon_0`$ on the contacts and $`g_\nu\ge-\varepsilon_0-2\pi\tau_3=-\varepsilon`$ everywhere. $`\square`$

**Lemma 7 (slope).** With $`Q_i^*`$ as in Lemma 5 and $`P_c=|p_0|+2|p_1|+2|p_2|`$, Theorem 1 applies to $`\nu`$ with

```math
M=2\sum_{i=1}^2e\,P_c\sqrt{Q_i^*}\sqrt{2h_i}+2L+\eta .
```

*Proof.* On the real cavity $`T_1\le1`$ and $`T_2=(r-x)/(2h_i)`$, so $`|\gamma|\le eP_c\sqrt{Q_i^*}\sqrt{2h_i}\,(r-x)^{-1/2}`$. The integral of $`(r-x)^{-1/2}`$ over any subset of measure at most $`|t|`$ is at most $`2|t|^{1/2}`$. So for $`|t|\le1`$ the integral of $`|H''|\le|\gamma|+L+\eta`$ over an interval of length $`|t|`$ is at most $`M_0|t|^{1/2}`$ with $`M_0=M-L`$. $`\square`$

## 5. Proof of Theorem 2

`certificate.json` lists $`q_j,w_j`$ for each speed as decimal numbers with about 56 digits. They came from a Newton iteration. The proof does not use how they were found. For each state `verify.py` does the following in interval arithmetic with outward rounding.

1. It encloses $`S_m`$, $`P`$, $`\delta`$ and $`D_\nu`$ from (2) and Lemma 4.
2. It checks the signs required in Lemma 3 (at the four contact ends, and at one of 39 sample points in each cavity).
3. It encloses $`A_i,B_i`$ by Lemma 5 and computes upper bounds of $`\varepsilon`$ (Lemma 6) and $`M`$ (Lemma 7). It finds $`\varepsilon\le10^{-34}`$ (claim 1).
4. It computes an upper bound of $`2(3M^2\varepsilon)^{1/3}`$ and tests $`3\varepsilon\le M`$. The bound is at most $`10^{-8}`$ (claim 2).
5. By Theorem 1 the drag of the true pressure lies within this distance of $`D_\nu`$. The five levels follow (claim 3).
6. With the Corollary and $`\rho=10^{-32}`$ the same levels hold for all beds in the stated neighbourhood (claim 4).

The levels satisfy $`0.000293\gt 0.000222\lt 0.18115\gt 0.181147\lt 1.7`$. $`\square`$

*Arithmetic.* Only the four operations and square roots are taken from the interval library. Exponential, sine and cosine are built from Taylor polynomials with explicit remainders and doubling formulas. $`\pi`$ comes from Machin's formula with exact rational partial sums. The reason is a defect of the exponential of `mpmath.iv` (version 1.4.1). It is not always an enclosure. The size of the miss depends on the working precision. In our tests with 400,000 arguments at each precision, 60 results at 230 bits (the precision of the checker) missed the true value, by at most $`3\cdot10^{-73}`$ in relative size. At 260 bits 66 results missed it, by at most $`3\cdot10^{-82}`$. The test is `src/ivexp_test.py` (seeds 1 to 4) with output in `runs/ivexp_test.txt`. The checker does not use this function.

## 6. Proof of Theorem 3

Let $`s\in[0.4,0.6]`$, $`|c|\le0.01`$, and let $`e`$ be small. $`C`$ denotes constants that do not depend on $`c,s,e`$. All $`o(\cdot)`$ and $`O(\cdot)`$ are uniform in $`s`$, as $`c,e\to0`$.

**Two summits.** Let $`a=\arcsin(s/4)\in[0.1,0.151]`$. For $`c=0`$, $`b=1+\frac{s^2}8-2(\sin x-\frac s4)^2`$ has its two maxima at $`a`$ and $`\pi-a`$. Let $`I_+`$ and $`I_-`$ be the arcs of radius $`0.2`$ about $`a`$ and $`\pi-a`$. On them $`b''\le-2`$ for $`|c|\le0.01`$. Outside them $`|\sin x-\frac s4|\ge0.2\cos(0.351)\ge0.18`$, so $`b\le1+\frac{s^2}8-0.064+|c|`$. For $`|c|\le0.01`$ $`b`$ has exactly one local maximum $`x_\pm`$ in $`I_\pm`$, since at the ends of the arcs the slope for $`c=0`$ has size at least $`0.6`$ and the signs $`+,-`$. From $`b''\le-2`$ for $`c=0`$, $`\max_{I_\pm}b=1+\frac{s^2}8\pm c\cos a+O(c^2)`$. So

```math
\Delta:=b(x_+)-b(x_-)=2c\cos a+O(c^2),\qquad x_+\to a,\quad x_-\to\pi-a\ \text{ as }c\to0. \tag{3}
```

**Step 1. Localization and drag.** Let $`\mu`$ be the pressure and $`h=g_\mu+b`$. As $`|e\,G*\mu|\le e\pi^2/3`$, $`h`$ varies by less than $`7e`$. For $`y\in\operatorname{supp}\mu`$, $`b(y)=h(y)\ge\max h-7e\ge\max b-7e`$. So $`\operatorname{supp}\mu\subset I_+\cup I_-`$ once $`7e\lt 0.04`$. Put $`m_\pm=\mu(I_\pm)`$. We use (1) with $`r=e`$. The average of $`K`$ over an interval of length $`e\le1`$ is largest when the interval is centred at $`0`$, and $`|2\sin(z/2)|\ge2|z|/\pi`$ on $`|z|\le\pi`$. So $`K_e^\pm\le2\log\frac1e+2+2\log\pi`$. The distance between $`I_+`$ and $`I_-`$ is bounded below, and there $`|K_e^\pm|\le C`$. So for $`y\in\operatorname{supp}\mu\cap I_\pm`$

```math
-Ce\le b'(y)\le2m_\pm\,e\log\tfrac1e+Ce . \tag{4}
```

The lower bound uses $`K\ge-2\log2`$. Since $`b'(x_\pm)=0`$ and $`b''\le-2`$ on the arc, $`|y-x_\pm|\le\ell:=C\,e\log\frac1e`$. So two points of $`\operatorname{supp}\mu\cap I_\pm`$ differ by at most $`2\ell`$. On $`|z|\le2\ell+e`$ we have $`K(z)\ge-2\log(2\ell+e)\ge2\log\frac1e-2\log\log\frac1e-C`$. The second part of (1) gives

```math
b'(y)\ge2m_\pm\,e\log\tfrac1e-Ce\log\log\tfrac1e . \tag{5}
```

Integrate (4) and (5) with respect to $`\mu`$:

```math
D(e)=2(m_+^2+m_-^2)\,e\log\tfrac1e+O\big(e\log\log\tfrac1e\big). \tag{6}
```

**Step 2. Which summit carries the load.** Let $`\Gamma=G(\pi-2a)`$. As $`\pi-2a`$ stays in a compact part of $`(0,\pi)`$, $`\Gamma`$ is bounded below by a positive constant. If $`|x-x_+|\le\ell`$, then $`G*\mu(x)=o(1)+m_-(G(2a-\pi)+o(1))=-m_-\Gamma+o(1)`$. If $`|x'-x_-|\le\ell`$, then $`G*\mu(x')=m_+\Gamma+o(1)`$. As $`m_++m_-=1`$,

```math
h(x)-h(x')=-e\Gamma+o(e). \tag{7}
```

Also $`b(y)=b(x_\pm)+O(\ell^2)=b(x_\pm)+o(e)`$ when $`|y-x_\pm|\le\ell`$.

If $`m_+\gt 0`$, take $`y\in\operatorname{supp}\mu\cap I_+`$. Then $`h(y)=b(y)`$ and $`h(x_-)\ge b(x_-)`$, so $`\Delta\ge-e\Gamma+o(e)`$. If $`m_-\gt 0`$, take $`y\in\operatorname{supp}\mu\cap I_-`$. Then $`h(x_+)\ge b(x_+)`$ and $`h(y)=b(y)`$, so $`\Delta\le-e\Gamma+o(e)`$.

Let $`c\lt 0`$ and $`\tau_*=2\cos a/\Gamma`$. Put $`e=\tau|c|`$ with fixed $`\tau`$. By (3), $`\Delta=-e\Gamma\,\tau_*/\tau+o(e)`$. So for all small $`|c|`$, uniformly in $`s`$: if $`\tau=0.9\,\tau_*`$ then $`m_+=0`$, and if $`\tau=1.1\,\tau_*`$ then $`m_-=0`$.

**Step 3. The first dip.** Let $`e_1=0.9\,\tau_*|c|`$. Then $`m_+=0`$, $`m_-=1`$. For $`e\in[0.9\tau_*|c|,1.1\tau_*|c|]`$ the mass $`m_+`$ is the integral of a fixed continuous function (1 on $`I_+`$, 0 on $`I_-`$), so it is continuous in $`e`$ by Lemma 1. It goes from 0 to 1. So there is $`e_2\in(e_1,1.1\tau_*|c|)`$ with $`m_+=m_-=1/2`$. By (6)

```math
\frac{D(e_1)}{D(e_2)}=\frac{2e_1\log(1/e_1)(1+o(1))}{e_2\log(1/e_2)(1+o(1))}\ge\frac{2\cdot0.9}{1.1}(1+o(1))\gt 1\quad\text{for small }|c| .
```

**Step 4. The second dip.** For $`c=0`$, $`s=1/2`$ `verify.py` proves $`D(0.01495)\gt 0.181396`$, $`D(0.01502)\lt 0.181395`$ and $`D(1.4)\gt 1.7`$ (claim 5, by the method of Section 5). By Lemma 1 these strict inequalities persist for $`|c|\lt c_0`$, $`|s-1/2|\lt \sigma_0`$. Take $`e_3=0.01495`$, $`e_4=0.01502`$, $`e_5=1.4`$. For small $`c_0`$ also $`e_2\lt e_3`$, and $`D(e_2)\lt 0.18\lt D(e_3)`$ by (6). This proves Theorem 3. $`\square`$

**Remark (mechanism).** For $`s=1/2`$, $`\tau_*`$ is about $`5.73`$. For $`c=-3\cdot10^{-6}`$ this puts the transfer near $`e=1.72\cdot10^{-5}`$, as seen in Theorem 2. For $`c\lt 0`$ the summit $`x_-`$ is higher by about $`2|c|\cos a`$ and carries all the load at first. The roof bends under its own load and favours the summit $`x_+`$ by $`e\Gamma`$. When $`e\Gamma`$ passes the height difference, the load moves from one summit to the other. At equal shares the drag is about half as large. The lost summit is touched again near $`e=0.015`$. Computation shows that this gives the second, very shallow dip. The case $`s=0`$, $`c\gt 0`$ of the load transfer, where $`\Gamma=0`$, is in the note of Zhang and Cui (Sections 6 and 7). There the transfer happens on the scale $`c\sim(e\log(1/e))^2`$ and gives two peaks.
