# The lifetime tail of a barely overloaded fiber bundle, full range

## 0. Statement

Let $`U_1\gt \dots\gt U_n`$ be the order statistics of $`n`$ independent uniform variables on $`(0,1)`$, $`C_U=\max_k kU_k`$, $`K_0=n`$, $`K_{i+1}=\#\{j:U_j\gt C_U/K_i\}`$ while $`K_i\gt 0`$, and $`T_n=\min\{i:K_i=0\}`$.

**Theorem.** Let $`b_n\gt 0`$ with $`b_n/n^{1/3}\to\infty`$ and $`b_n/n\to0`$. Then

```math
\lim_{n\to\infty}\frac{\sqrt n}{b_n^{3/2}}\log P(T_n\gt b_n)=-\frac{2\sqrt2}{3}.
```

So the answer to the question is yes, for every sequence in the range.

**Notation.** Write $`b=b_n`$ and

```math
\lambda=\sqrt{2b/n},\qquad N=\lambda^3n=2\lambda b=2^{3/2}b^{3/2}/\sqrt n .
```

The hypotheses are equivalent to $`\lambda\to0`$ and $`N\to\infty`$. Since $`N/3=\frac{2\sqrt2}{3}b^{3/2}/\sqrt n`$, the theorem says

```math
\log P(T_n\gt b)=-(1+o(1))N/3. \tag{0}
```

We also use $`\lambda^2n=N/\lambda\to\infty`$, so $`1/n=o(\lambda^2)`$, and $`\lambda n\to\infty`$.

$`C`$ denotes positive absolute constants that may change from line to line. "For small $`\lambda`$" and "for large $`n`$" may depend on the fixed parameters $`\delta,\eta,\delta_1,M`$ that are named, never on ranks, loads or starting states. All estimates are uniform in those. Put $`h=\lceil n/2\rceil`$.

## 1. Exponential form and round counts

Let $`E_1,\dots,E_n`$ be independent exponential variables of mean one, $`E_0`$ another one, and $`H_k=\sum_{i=k}^nE_i`$. Then $`(H_k/(H_1+E_0))_{1\le k\le n}`$ has the law of $`(U_k)`$. The common factor cancels in the definition of $`T_n`$. So we may and do replace $`U_k`$ by $`H_k`$, with

```math
\mathcal C=\max_kkH_k .
```

The points $`H_n\lt H_{n-1}\lt \dots\lt H_1`$ are the first $`n`$ points of a Poisson process of rate one on $`(0,\infty)`$.

For a load $`c\ge\mathcal C`$ define $`f_c(0)=0`$ and, for $`1\le k\le n`$,

```math
f_c(k)=\#\{j:H_j\gt c/k\}=\max\{j:c/H_j\lt k\}\quad(\max\emptyset=0),
```

```math
X_k=c/H_k-k,\qquad Q_k=c/k-H_k .
```

Here $`X_k\ge0`$, and $`X_k\gt 0`$ iff $`Q_k\gt 0`$ iff $`kH_k\lt c`$. The orbit of $`n`$ under $`f_{\mathcal C}`$ is $`(K_i)`$.

For $`0\le b'\le a\le n`$ let $`\nu_c(a,b')=\min\{i\ge0:f_c^i(a)\le b'\}`$. We omit $`c`$ when it is fixed.

**Lemma 1.** Let $`c\ge\mathcal C`$.

(a) $`f`$ is nondecreasing and $`f(k)\lt k`$ for $`k\ge1`$.

(b) If $`f(k)=j`$ and $`D=k-j`$, then $`X_{j+1}\ge D-1`$, and $`D\gt X_j`$ if $`j\ge1`$.

(c) For $`a\ge b'\ge d`$: $`\nu(a,b')+\nu(b',d)-1\le\nu(a,d)\le\nu(a,b')+\nu(b',d)`$.

(d) If $`c'\ge c`$ then $`\nu_{c'}(n,0)\le\nu_c(n,0)`$. Also $`\nu(a',d)\ge\nu(a,d)`$ for $`a'\ge a`$.

(e) Let $`g(k)=\lfloor c/H_k\rfloor+1`$. Let $`k_0=r`$ and $`k_{i+1}=g(k_i)`$, as long as $`k_i\le n`$. Let $`M_1\ge r`$ and let $`u`$ be the largest $`i`$ with $`k_i\le M_1`$. Then $`\nu(M_1,r-1)\le u+1`$.

*Proof.* (a) Monotonicity is clear. If $`c/H_j\lt k`$ then $`j\le c/H_j\lt k`$. (b) $`f(k)=j`$ means $`c/H_j\lt k`$ (if $`j\ge1`$) and $`c/H_{j+1}\ge k`$. Subtract $`j`$ and $`j+1`$. (c) Put $`i=\nu(a,b')`$. Then $`f^i(a)\le b'`$, so $`f^{i+l}(a)\le f^l(b')`$ for all $`l`$, which gives the upper bound. If $`i\ge1`$ then $`f^{i-1}(a)\gt b'`$, so $`f^{i-1+l}(a)\ge f^l(b')\gt d`$ for $`l\lt \nu(b',d)`$, which gives the lower bound. If $`i=0`$ then $`a=b'`$ and both bounds hold. (d) $`f_{c'}\le f_c`$, and both are monotone, so orbits are ordered. (e) $`f(p)\ge k`$ iff $`c/H_k\lt p`$ iff $`p\ge g(k)`$. Since $`M_1\lt k_{u+1}=g(k_u)`$, we get $`f(M_1)\lt k_u`$. If $`u\ge1`$, then $`f(M_1)\lt g(k_{u-1})`$, so $`f^2(M_1)\lt k_{u-1}`$, and so on. After $`u+1`$ steps $`f^{u+1}(M_1)\lt k_0=r`$. (If $`g(k_u)\gt n`$ the first step still holds since $`M_1\le n`$.) ∎

## 2. The good event

From here to Section 6, $`c=\mathcal C`$ unless a fixed load is named. Fix $`\eta\in(0,1/40]`$ and put

```math
L=\lceil4\lambda n\rceil,\quad M_1=h+L,\quad M_2=h-L,\quad \Delta=8\eta\lambda n,\quad \kappa=\sqrt c .
```

Let $`\mathcal G`$ be the event that both of these hold.

* (G1) For $`L\le j\le n-h`$: $`\sum_{i=h}^{h+j-1}E_i\ge j-\frac{j^2}{8h}`$. For $`L\le j\le h-1`$: $`\sum_{i=h-j}^{h-1}E_i\le j+\frac{j^2}{8h}`$.
* (G2) $`|H_k-(n-k+1)|\le\eta\lambda n`$ for all $`1\le k\le n`$.

**Lemma 2.** For large $`n`$, $`P(\mathcal G^c)\le4e^{-64N/70}+2e^{-\eta^2N/(3\lambda)}`$. In particular $`\limsup N^{-1}\log P(\mathcal G^c)\le-64/70`$.

*Proof.* For $`0\le\theta\lt 1`$, $`\log\mathbb E e^{\theta(E-1)}=-\theta-\log(1-\theta)\le\frac{\theta^2}{2(1-\theta)}`$, and $`\log\mathbb Ee^{-\theta(E-1)}=\theta-\log(1+\theta)\le\theta^2/2`$. By Doob's inequality with $`\theta=t/(J+t)`$, the partial sums $`S_j`$ of $`J`$ mean one exponentials satisfy

```math
P(\max_{j\le J}\pm(S_j-j)\ge t)\le\exp\Big(-\frac{t^2}{2(J+t)}\Big). \tag{1}
```

Split $`j\ge L`$ into shells $`2^iL\le j\lt 2^{i+1}L`$ with $`2^iL\le h`$. In shell $`i`$ use (1) with $`J\le2^{i+1}L`$ and $`t=(2^iL)^2/(8h)\le2^iL/8=2^{i+1}L/16`$. The exponent is at least

```math
\frac{(2^iL)^4}{64h^2}\cdot\frac{1}{2\cdot\frac{17}{16}\cdot2^{i+1}L}=\frac{(2^iL)^3}{272h^2}\ge\frac{8^i\,64\,N}{70},
```

because $`L\ge4\lambda n`$ and $`272h^2\le68(n+1)^2\le70n^2`$ for large $`n`$. Summing over $`i`$ and the two sides gives at most $`4e^{-64N/70}`$ for large $`N`$. For (G2) use (1) with $`J=n`$, $`t=\eta\lambda n`$, both signs, and $`2(1+\eta\lambda)\le3`$. The last claim follows since $`\lambda\to0`$. ∎

**Lemma 3.** For small $`\lambda`$ and large $`n`$ the following holds on $`\mathcal G`$ with $`c=\mathcal C`$.

(a) $`X_k\ge(k-h)^2/(4n)`$ for all $`k`$ with $`|k-h|\ge L`$. The maximizing rank $`r`$ satisfies $`|r-h|\lt L`$.

(b) $`|\kappa-n/2|\le2\eta\lambda n`$.

(c) $`X_k\le7\eta\lambda n`$ for $`|k-h|\le L`$.

(d) $`\lambda\,[\nu(n,M_1)+\nu(M_2,0)]\le5`$.

*Proof.* (a) Note $`\eta\lambda n\le L/8`$. Let $`k=h+j`$, $`j\ge L`$, and $`S=H_h-H_k`$. By (G1), (G2) and $`2h\ge n`$,

```math
hH_h-kH_k=hS-jH_k\ge hj-\tfrac{j^2}8-j\big(n-h-j+1+\tfrac L8\big)\ge j^2-j-\tfrac{j^2}8-\tfrac{j^2}8\ge\tfrac{j^2}2
```

since $`j\ge L\ge4`$. Let $`k=h-j`$, $`j\ge L`$, and $`S=H_k-H_h`$. Since $`n-h+1\ge h`$,

```math
hH_h-kH_k=jH_h-(h-j)S\ge j\big(h-\tfrac L8\big)-(h-j)j-\tfrac{j^2}8\ge\tfrac{j^2}2 .
```

As $`\mathcal C\ge hH_h`$ and $`H_k\le H_1\le2n`$, we get $`X_k=(\mathcal C-kH_k)/H_k\ge j^2/(4n)\gt 0`$. The maximizing rank has $`X_r=0`$, so $`|r-h|\lt L`$.

(b) $`\mathcal C\ge h(n-h+1)-h\eta\lambda n\ge\frac{n^2}4-\frac{n+1}2\eta\lambda n`$ and $`\mathcal C\le\frac{(n+1)^2}4+\eta\lambda n^2`$. Take square roots and use $`1/n=o(\lambda)`$.

(c) $`\mathcal C-kH_k\le\frac{(n+1)^2}4-k(n-k+1)+2\eta\lambda n^2=(k-\frac{n+1}2)^2+2\eta\lambda n^2\le(L+1)^2+2\eta\lambda n^2`$, and $`H_k\ge n/3`$. As $`L+1\le4\lambda n+2`$, for large $`n`$ we get $`X_k\le6\eta\lambda n+49\lambda^2n\le7\eta\lambda n`$ for $`\lambda\le\eta/49`$. (The leading constant is $`3\cdot4^2=48`$, and $`49`$ absorbs the rounding in $`L`$.)

(d) Consider the orbit of $`n`$ until it is at most $`M_1`$. All landing ranks except the last one exceed $`M_1`$. Let two successive landings $`j'\gt j`$ lie in the shell $`2^iL\le j-h`$, $`j'-h\lt 2^{i+1}L`$. By Lemma 1(b) and (a), $`j'-j\gt X_j\ge4^iL^2/(4n)`$. So this shell contains at most $`1+4n/(2^iL)`$ landings. Summing over $`i\le\log_2(n/L)`$ gives $`\nu(n,M_1)\le2+\log_2(n/L)+8n/L`$. The same argument for the orbit of $`M_2`$, with landing ranks $`j\ge1`$ and one last landing at $`0`$, gives the same bound for $`\nu(M_2,0)`$. Now $`16\lambda n/L\le4`$, and $`\lambda\log_2(1/\lambda)\to0`$. ∎

So the regions far from rank $`n/2`$ cost only $`O(1/\lambda)=o(b)`$ rounds, on an event whose complement is negligible.

## 3. Splitting at the maximizing rank

For a rank $`r`$ and a level $`y\gt 0`$ put $`c=ry`$. The event {the maximizing rank is $`r`$, $`H_r\in dy`$} is {$`H_r\in dy`$, $`X_k\gt 0`$ for all $`k\ne r`$}. The density of $`H_r`$ is the Gamma density $`\gamma_q`$ with $`q=n-r+1`$. Given $`H_r=y`$, the variables $`E_1,\dots,E_{r-1}`$ are independent exponentials of mean one. They are independent of $`(E_r,\dots,E_n)`$, whose law is that of $`q`$ exponentials conditioned to have sum $`y`$.

**Lemma 4 (removing the conditioning).** Let $`q\ge30`$, $`y\gt 0`$, $`\rho=q/y`$, and $`1\le g\lt q`$ with $`q-g-1\ge q/3`$. The joint density of the first $`g`$ of $`q`$ independent exponentials, conditioned to have sum $`y`$, is at most $`2`$ times the joint density of $`g`$ independent exponentials of rate $`\rho`$.

*Proof.* The conditional law does not depend on the common rate, so take rate $`\rho`$. The ratio of densities is $`\gamma^\rho_{q-g}(y-s)/\gamma^\rho_q(y)`$, where $`s`$ is the sum of the $`g`$ values and $`\gamma^\rho_m`$ is the Gamma density with shape $`m`$ and rate $`\rho`$. By Stirling's bounds $`\sqrt{2\pi m}(m/e)^m\le m!\le e^{1/(12m)}\sqrt{2\pi m}(m/e)^m`$, we have $`\gamma_q^\rho(q/\rho)=\rho\,q^qe^{-q}/q!\ge\rho e^{-1/(12q)}(2\pi q)^{-1/2}`$. The maximum of $`\gamma^\rho_m`$ is $`\rho(m-1)^{m-1}e^{-(m-1)}/(m-1)!\le\rho(2\pi(m-1))^{-1/2}`$. The ratio is at most $`e^{1/360}\sqrt3\lt 2`$. ∎

On $`\mathcal G`$ let $`k_i`$ and $`u`$ be as in Lemma 1(e), started at $`r`$, and let $`v=\nu(r-1,M_2)`$. By Lemma 1(c),(e),

```math
T_n\le\nu(n,M_1)+(u+1)+v+\nu(M_2,0). \tag{2}
```

*What $`\mathcal G`$ gives on the two sides of $`r`$.* Let $`x_*=L^2/(4n)\ge4\lambda^2n=4N/\lambda`$.

Down side. Put $`K_0=r`$, $`K_1=r-1`$, $`K_{i+1}=f(K_i)`$, $`D_i=K_{i-1}-K_i`$. (This is consistent with $`f`$: at $`c=rH_r`$ we have $`c/H_r=r`$ and $`c/H_{r-1}\lt r`$, so $`f(r)=r-1`$.) Then $`v=\min\{i:K_{i+1}\le M_2\}`$. On $`\mathcal G`$ the event $`\mathcal D`$ holds:

```math
\mathcal D=\{1\le D_i\le\Delta\ (1\le i\le v),\quad D_{v+1}\ge x_*\}.
```

Indeed $`D_i\ge1`$ by Lemma 1(a). For $`2\le i\le v`$ the landing rank satisfies $`K_i\gt M_2`$, so $`D_i\le1+X_{K_i+1}\le1+7\eta\lambda n\le\Delta`$. Finally $`K_{v+1}\le M_2`$, so $`D_{v+1}\gt X_{K_{v+1}}\ge x_*`$ by Lemma 3(a), or $`K_{v+1}=0`$ and $`D_{v+1}=K_v\gt M_2\geq x_*`$. (If $`r-1=M_2`$ then $`v=0`$, and $`\mathcal D`$ would need $`D_1=1\ge x_*`$. By Lemma 3(a) this case does not occur on $`\mathcal G`$, because $`X_{r-1}\le X_r+1=1`$ by the definition of $`X`$ and $`H_{r-1}\gt H_r`$.)

Up side. By Lemma 3(c), $`k_{i+1}-k_i=\lfloor X_{k_i}\rfloor+1\le\Delta`$ for $`0\le i\le u`$. So $`k_{u+1}\le M_1+\Delta\le n`$, and Lemma 3(a) applies at $`k_{u+1}\gt M_1`$. So on $`\mathcal G`$ the event $`\mathcal U`$ holds:

```math
\mathcal U=\{X_k\gt 0\ (r\lt k\le k_{u+1}),\quad k_{i+1}-k_i\le\Delta\ (0\le i\le u),\quad X_{k_{u+1}}\ge x_*\}.
```

$`\mathcal U`$ and $`u`$ depend only on $`H_r`$ and on $`E_r,\dots,E_{r+g-1}`$ with $`g=M_1+\lfloor\Delta\rfloor-r\le2L+\Delta`$. For small $`\lambda`$ this $`g`$ satisfies the hypothesis of Lemma 4, as $`q\ge0.45n`$.

Let $`\mathbf P^\rho`$ be the law under which $`H_r=y`$ is fixed and $`E_r,E_{r+1},\dots`$ are independent exponentials of rate $`\rho=q/y=r(n-r+1)/c`$. Integrating over $`y`$, with $`\int\gamma_q(y)dy=1`$, we get

```math
\mathbb E[e^{\lambda(u+v)}\mathbf 1_{\mathcal G}]\le2\sum_{|r-h|\lt L}\ \sup_{y:\,|\sqrt{ry}-n/2|\le2\eta\lambda n}\mathbf E^\rho[e^{\lambda u}\mathbf 1_{\mathcal U}]\cdot\mathbf E[e^{\lambda v}\mathbf 1_{\mathcal D}]. \tag{3}
```

For the loads in (3), put

```math
\epsilon_k=2\log(k/\kappa),\qquad\phi(k)=\tfrac12(\lambda^2-\epsilon_k^2)_+ .
```

For $`M_2\le k\le M_1+\Delta`$, small $`\lambda`$ and large $`n`$:

```math
|\epsilon_k|\le17\lambda,\qquad|\epsilon_k-\epsilon_l|\le\tfrac{4.2}n|k-l|,\qquad|\rho-1|\le C\eta\lambda. \tag{4}
```

Here and **from now on $`\eta\le1/200`$**. The first holds as $`|k-\kappa|\le L+\Delta+2\eta\lambda n+2\le4.06\lambda n`$ and $`k,\kappa\ge0.49n`$, so $`|\epsilon_k|\le8.12\lambda n/(0.49n)\lt 17\lambda`$. The second holds as $`2/k\le4.2/n`$. The third holds as $`r(n-r+1)=n^2/4+O(\lambda^2n^2)`$ and $`c=(n^2/4)(1+O(\eta\lambda))`$, for $`\lambda\le\eta`$.

## 4. The downward chain

**Lemma 5.** For every $`\delta\in(0,1)`$ there is $`C_\delta`$ such that for all $`\eta\le1/200`$, small $`\lambda`$, and all $`r,y`$ as in (3),

```math
\mathbf E[e^{\lambda v}\mathbf 1_{\mathcal D}]\le C_\delta\,\lambda\exp\Big(\sum_{M_2\lt k\le r}\phi(k)+C(\delta+\eta)N\Big).
```

*Proof.* *Step 1, the chain.* Given $`H_r=y=c/r`$, the points $`H_{r-1}\lt H_{r-2}\lt \cdots`$ form a Poisson process of rate one on $`(c/r,\infty)`$ (continue it beyond $`H_1`$ by further points). Almost surely $`r-1-K_{i+1}`$ is the number of points in $`(c/r,c/K_i]`$. So, given the past, $`D_{i+1}`$ is Poisson with mean

```math
\frac c{K_i}-\frac c{K_{i-1}}=\mu D_i,\qquad\mu=\frac c{pk},\quad p=K_{i-1},\ k=K_i,\ D_i=p-k .
```

We follow the chain while $`K_i\gt M_2`$. If $`D_{i+1}=0`$ it is stopped and the test function below is set to $`0`$.

*Step 2, first test function.* Let $`\alpha(k)=\lambda-\epsilon_k`$ and $`F_1(p,k)=De^{-\alpha(p)D}`$, $`D=p-k`$. For a Poisson variable $`D'`$ of mean $`m`$, $`\mathbb E[D's^{D'}]=mse^{m(s-1)}`$. With $`k'=k-D'`$ this gives

```math
\frac{e^\lambda\mathbf E[F_1(k,k')]}{F_1(p,k)}=e^\lambda\mu e^{-\alpha(k)}\exp\big(D[\alpha(p)-\mu(1-e^{-\alpha(k)})]\big).
```

Here $`\mu=e^{-\epsilon_k}k/p`$, so the prefactor is $`k/p\le1`$. Let $`z=\log(p/k)\ge0`$ and $`G=e^{-\epsilon_k}(1-e^{-\alpha(k)})`$, so $`|G|\le1`$ for small $`\lambda`$. Then $`\alpha(p)=\alpha(k)-2z`$ and

```math
\alpha(p)-e^{-z}G\le\alpha(k)-2z-G+z|G|\le\alpha(k)-G .
```

Taylor expansion with $`|\epsilon_k|\le17\lambda`$ and $`|\alpha(k)|\le18\lambda`$ gives

```math
\alpha(k)-G=\tfrac12\alpha(k)^2+\epsilon_k\alpha(k)+O(\lambda^3)=\tfrac12\big((\alpha(k)+\epsilon_k)^2-\epsilon_k^2\big)+O(\lambda^3)=\tfrac12(\lambda^2-\epsilon_k^2)+O(\lambda^3).
```

So for all $`D\ge1`$ and all $`k`$ in the zone,

```math
e^\lambda\mathbf E[F_1(k,k')]\le F_1(p,k)\exp\big(D(\phi(k)+C\lambda^3)\big). \tag{5}
```

*Step 3, second test function.* Let $`\sigma=50`$, $`F_2(D)=1-e^{-\sigma\lambda D}`$, $`Y=\lambda D`$. Then $`\mathbf E[F_2(D')]=1-\exp(-\mu D(1-e^{-\sigma\lambda}))`$. For small $`\lambda`$, $`\mu\le e^{17\lambda}\le1+18\lambda`$, and

```math
\mu(1-e^{-\sigma\lambda})\le(1+18\lambda)\big(\sigma\lambda-\tfrac12\sigma^2\lambda^2+\tfrac16\sigma^3\lambda^3\big)\le\sigma\lambda(1-2\lambda),
```

as $`18-\sigma/2=-7`$. So $`\mathbf E[F_2(D')]\le1-e^{-\sigma Y}e^{2\lambda\sigma Y}\le F_2-2\lambda\sigma Ye^{-\sigma Y}`$. If $`Y\le Y_1:=1/(2\sigma)`$, then, since $`e^\lambda-1\le1.1\lambda`$ and $`F_2\le\sigma Y`$,

```math
e^\lambda\mathbf E[F_2(D')]\le F_2+1.1\lambda\sigma Y-2e^{-1/2}\lambda\sigma Y\le F_2,
```

as $`2e^{-1/2}\gt 1.2`$. For all $`Y`$ we have $`e^\lambda\mathbf E[F_2(D')]\le(1+2\lambda)F_2`$.

*Step 4, gluing.* Let $`Y_2=4/\delta`$, $`\tau=\frac14\delta Y_1^2e^{-19Y_2}`$ and $`\mathcal H=\lambda F_1+\tau F_2`$. We claim

```math
e^\lambda\mathbf E[\mathcal H(k,k')]\le\mathcal H(p,k)\exp(Dw(k)),\qquad w(k)=\phi(k)+C\lambda^3+\delta\lambda^2. \tag{6}
```

By (5) and Step 3 the left side is at most $`e^{D(\phi(k)+C\lambda^3)}\mathcal H+2\lambda\tau F_2\mathbf 1\{Y\ge Y_1\}`$. If $`Y\ge Y_2`$ then $`2\lambda\le\delta\lambda Y=\delta\lambda^2D`$, so the last term is at most $`\delta\lambda^2D\,\mathcal H`$. If $`Y_1\le Y\lt Y_2`$, then $`\lambda F_1=Ye^{-\alpha(p)D}\ge Y_1e^{-19Y_2}`$, so $`\delta\lambda^2D\cdot\lambda F_1\ge\delta\lambda Y_1^2e^{-19Y_2}=4\lambda\tau`$, and the last term is again at most $`\delta\lambda^2D\,\mathcal H`$. Now use $`e^x+x'\le e^{x+x'}`$ for $`x,x'\ge0`$.

*Step 5, conclusion.* Apply (6) for $`i=1,\dots,v`$ (here $`v\le n`$). The process $`e^{\lambda i}\mathcal H(K_i,K_{i+1})\exp(-\sum_{l\le i}D_lw(K_l))`$, stopped at $`i=v`$, is a supermartingale, with initial value $`\mathcal H(r,r-1)=\lambda e^{-\alpha(r)}+\tau(1-e^{-\sigma\lambda})\le C\lambda`$. On $`\mathcal D`$ we have $`\sigma\lambda D_{v+1}\ge\sigma\lambda x_*\ge4\sigma N`$, so the final value of $`\mathcal H`$ is at least $`\tau/2`$. The function $`t\mapsto\frac12(\lambda^2-t^2)_+`$ has Lipschitz constant $`\lambda`$. With (4), $`|\phi(k)-\phi(l)|\le4.2\lambda\Delta/n\le34\eta\lambda^2`$ for $`|k-l|\le\Delta`$. The intervals $`(K_l,K_{l-1}]`$, $`1\le l\le v`$, are disjoint subsets of $`(M_2,r]`$. So on $`\mathcal D`$

```math
\sum_{l=1}^vD_lw(K_l)\le\sum_{M_2\lt k\le r}\phi(k)+(2L)(34\eta\lambda^2+C\lambda^3+\delta\lambda^2)\le\sum_{M_2\lt k\le r}\phi(k)+C(\delta+\eta)N
```

for $`\lambda\le\delta`$. This proves the lemma with $`C_\delta=2C/\tau`$. ∎

## 5. The upward chain

**Lemma 6.** For every $`\delta\in(0,1)`$ there are $`C_\delta`$ and $`\eta_\delta\gt 0`$ such that for all $`\eta\le\eta_\delta`$, small $`\lambda`$, and all $`r,y`$ as in (3),

```math
\mathbf E^\rho[e^{\lambda u}\mathbf 1_{\mathcal U}]\le C_\delta\,\lambda\exp\Big(\sum_{r\le k\le M_1+\Delta}\phi(k)+C(\delta+\eta)N\Big).
```

*Proof.* *Step 1, the chain.* We have $`Q_{k+1}-Q_k=E_k-\mu_k`$ with $`\mu_k=c/(k(k+1))`$, and $`Q_r=0`$. From a state $`k`$ with $`Q=Q_k\ge0`$ the chain moves to $`k'=k+D`$, $`D=\lfloor X_k\rfloor+1`$, where $`X_k=k^2Q/(c-kQ)`$. So $`D`$ is a function of $`(k,Q)`$, and the next state depends on $`E_k,\dots,E_{k+D-1}`$. We consider only states with $`r\le k\le M_1`$ and $`D\le\Delta`$, and we kill the walk at

```math
T=\min\{j\ge1:Q_{k+j}\le0\}\quad\text{if }T\le D .
```

On $`\mathcal U`$ no killing occurs in the steps $`i=0,\dots,u`$. Put $`y=Q+2`$ (the level $`y`$ of $`H_r`$ plays no role inside this proof except through $`c`$ and $`\rho`$).

We record facts, for small $`\lambda`$ and large $`n`$, and $`k\le l\lt k+D`$:

* $`\mu_l=e^{-\epsilon_l}\frac l{l+1}`$, $`|\epsilon_l-\epsilon_k|\le34\eta\lambda`$, so $`\mu_l=1-\epsilon_k+O(\eta\lambda)`$ for $`\lambda\le\eta`$, and $`\mu_l\le1.1`$.
* $`D\ge X_k\ge k^2Q/c=e^{\epsilon_k}Q\ge(1-17\lambda)Q`$, and $`D\ge1`$. Since $`X_k=\frac{k(k+X_k)}cQ`$ and $`X_k\le\Delta`$, also $`D\le1+1.1Q`$.
* At a killing time $`T`$ the walk came from a value $`\ge0`$ by a step $`\ge-1.1`$. So $`Q_{k+T}+2\ge0.9\gt 0`$.

*Step 2, first test function.* Let $`a_k=(1+\delta)\lambda+\epsilon_k`$ and, with $`B\ge1`$ to be chosen depending on $`\delta`$ only,

```math
F_1(k,Q)=\Gamma(Q+2)e^{-a_kQ},\qquad\Gamma(s)=s+B\lambda\sqrt s .
```

$`\Gamma`$ is positive, increasing and concave on $`(0,\infty)`$. Write $`a=a_k`$, $`|a|\le19\lambda`$, and $`M_l=\mathbf E^\rho e^{-a(E_l-\mu_l)}=e^{a\mu_l}\rho/(\rho+a)`$. Let $`\tilde{\mathbf P}`$ be the law under which the $`E_l`$ have rate $`\rho+a`$. As $`F_1\ge0`$ at the killing time,

```math
\mathbf E^\rho[\Gamma(Q_{k+D}+2)e^{-aQ_{k+D}}\mathbf 1_{\{T\gt D\}}]\le\mathbf E^\rho[\Gamma(Q_{k+D\wedge T}+2)e^{-aQ_{k+D\wedge T}}]
```

```math
=e^{-aQ}\tilde{\mathbf E}\Big[\Gamma(Q_{k+D\wedge T}+2)\prod_{l=k}^{k+D\wedge T-1}M_l\Big]\le e^{-aQ}\exp\Big(\sum_{l=k}^{k+D-1}(\log M_l)_+\Big)\tilde{\mathbf E}[\Gamma(Q_{k+D\wedge T}+2)]. \tag{7}
```

By the facts above and (4),

```math
\log M_l=a\big(\mu_l-\tfrac1\rho\big)+\tfrac{a^2}{2\rho^2}+O(\lambda^3)=\tfrac12\big((a-\epsilon_k)^2-\epsilon_k^2\big)+O(\eta\lambda^2)=\tfrac12(\lambda^2-\epsilon_l^2)+O((\delta+\eta)\lambda^2),
```

so $`(\log M_l)_+\le\phi(l)+C(\delta+\eta)\lambda^2`$.

*Drift under $`\tilde{\mathbf P}`$.* The mean step is $`\frac1{\rho+a}-\mu_l=-a+\epsilon_k+O(\eta\lambda)=-(1+\delta)\lambda+O(\eta\lambda)`$. We choose $`\eta_\delta`$ so small that it lies in $`[-2.5\lambda,-(1+\delta/2)\lambda]`$. Hence

```math
\tilde{\mathbf E}[Q_{k+D\wedge T}+2]\le y-(1+\tfrac\delta2)\lambda\tilde{\mathbf E}[D\wedge T]. \tag{8}
```

*The square root.* Before time $`T`$ the steps have negative mean, and $`\sqrt\cdot`$ is increasing and concave, so $`\sqrt{Q_{k+j\wedge T}+2}`$ is a supermartingale. In the first step $`\xi=E_k-\mu_k`$, starting at $`y\ge2`$. For $`\xi\ge0`$, $`\sqrt{y+\xi}\le\sqrt y+\frac\xi{2\sqrt y}`$. For $`-1.1\le\xi\le0`$, Taylor's formula gives $`\sqrt{y+\xi}\le\sqrt y+\frac\xi{2\sqrt y}-\frac{\xi^2}{8y^{3/2}}`$. For small $`\lambda`$, $`\tilde{\mathbf P}(\xi\le-\frac12)\ge\tilde{\mathbf P}(E_k\le0.4)\ge0.3`$. So

```math
\tilde{\mathbf E}\sqrt{Q_{k+D\wedge T}+2}\le\sqrt y-\frac{0.3}{32}y^{-3/2}\le\sqrt y-\frac1{200}y^{-3/2}. \tag{9}
```

*Killing is rare from high states.* Let $`Q\ge1`$. If $`T\lt D`$, then the centered walk under $`\tilde{\mathbf P}`$ goes below $`-Q+2.5\lambda D\le-Q/2`$ within $`D\le1+1.1Q\le2.1Q`$ steps. The exponentials have mean $`m\le1.1`$, and the lower tail bound in the proof of Lemma 2, in the form $`P(\min_{j\le J}(S_j-j)\le-t)\le e^{-t^2/(2J)}`$ (use $`\theta=t/J`$), gives

```math
\tilde{\mathbf P}(T\lt D)\le\exp\Big(-\frac{(Q/2)^2}{2\cdot2.1Q\cdot1.21}\Big)\le e^{-Q/21}.
```

Since $`T\ge1`$ and $`D\ge(1-17\lambda)(y-2)`$,

```math
\tilde{\mathbf E}[D\wedge T]\ge\max\big(1,\ (1-17\lambda)(y-2)(1-e^{-(y-2)/21})\big)\quad(Q\ge1),\qquad\tilde{\mathbf E}[D\wedge T]\ge1\quad(Q\ge0). \tag{10}
```

*Choice of $`B`$.* We claim that for suitable $`B=B_\delta`$ and small $`\lambda`$,

```math
e^\lambda\tilde{\mathbf E}[\Gamma(Q_{k+D\wedge T}+2)]\le\Gamma(y). \tag{11}
```

By (8) and (9), with $`e^\lambda\le1+\lambda+\lambda^2`$ and $`\tilde{\mathbf E}[\Gamma]\le\Gamma(y)-\lambda R`$, where $`R=(1+\frac\delta2)\tilde{\mathbf E}[D\wedge T]+\frac B{200}y^{-3/2}`$, it suffices that $`R\ge(1+\lambda)\Gamma(y)`$. (Indeed $`e^\lambda(\Gamma-\lambda R)\le\Gamma+(\lambda+\lambda^2)\Gamma-\lambda R`$ if $`\Gamma-\lambda R\geq 0`$, and if $`\Gamma-\lambda R\lt 0`$ the claim (11) is trivial.) By (10) there are $`y_\delta\ge3`$ and $`\lambda_\delta`$ with $`(1+\frac\delta2)\tilde{\mathbf E}[D\wedge T]\ge(1+\frac\delta4)y`$ for $`y\ge y_\delta`$, $`\lambda\le\lambda_\delta`$. Choose $`B=400y_\delta^{5/2}`$. For $`y\ge y_\delta`$ we need $`(1+\lambda)(1+B\lambda)\le1+\frac\delta4`$, true for small $`\lambda`$. For $`2\le y\le y_\delta`$ we have $`R\ge\frac B{200}y_\delta^{-3/2}=2y_\delta\ge(1+\lambda)(1+B\lambda)y`$ for small $`\lambda`$. This proves (11).

Finally $`a_{k'}\ge a_k`$ for $`k'\ge k`$ and $`Q_{k'}\gt 0`$ when $`T\gt D`$, so $`F_1(k',Q_{k'})\le\Gamma(Q_{k'}+2)e^{-a_kQ_{k'}}`$. With (7) and (11),

```math
e^\lambda\mathbf E^\rho[F_1(k',Q_{k'})\mathbf 1_{\{T\gt D\}}]\le F_1(k,Q)\exp\Big(\sum_{l=k}^{k+D-1}\big[\phi(l)+C(\delta+\eta)\lambda^2\big]\Big). \tag{12}
```

*Step 3, second test function.* Under $`\mathbf P^\rho`$ the mean step is $`O(\lambda)`$, at most $`18\lambda`$ in absolute value for small $`\eta`$ and $`\lambda`$. As in (10), $`\mathbf P^\rho(T\lt D)\le e^{-Q/21}`$ for $`Q\ge1`$ and small $`\lambda`$. So $`\mathbf E^\rho[D\wedge T]\ge c_3y`$ for all states with $`c_3=1/23`$: for $`y\le23`$ use $`D\wedge T\ge1`$, and for $`y\ge23`$ use $`\mathbf E^\rho[D\wedge T]\ge(1-17\lambda)(y-2)(1-e^{-1})\ge y/2`$. Let $`\sigma\ge80`$ be an absolute constant with $`\sigma\ge14/c_3`$, and $`F_2(Q)=1-e^{-\sigma\lambda(Q+2)}`$, $`s=\sigma\lambda`$, $`Y=\lambda y`$. For small $`\lambda`$ and $`\eta`$,

```math
\log\mathbf E^\rho e^{-s(E_l-\mu_l)}=s\mu_l-\log(1+s/\rho)\ge s(\mu_l-\tfrac1\rho)+\tfrac{s^2}{2\rho^2}-\tfrac{s^3}{3\rho^3}\ge-18\sigma\lambda^2+\tfrac{49}{100}\sigma^2\lambda^2\ge\tfrac14\sigma^2\lambda^2 ,
```

as $`0.24\sigma\ge19.2`$. Let $`V_j=e^{-s(Q_{k+j\wedge T}+2)}`$ for $`0\le j\le D`$. This is the walk stopped at $`T`$, so $`V_0=e^{-\sigma Y}`$ and the last value is $`V_D=e^{-s(Q_{k+D\wedge T}+2)}`$, taken at time $`D\wedge T`$. On $`\{j\lt T\}`$ the conditional mean of $`V_{j+1}`$ exceeds $`V_j`$ by at least $`\frac14\sigma^2\lambda^2V_j`$. So $`V`$ is a submartingale and

```math
\mathbf E^\rho V_D\ge V_0+\text{gain},\qquad\text{gain}=\tfrac14\sigma^2\lambda^2\,\mathbf E^\rho\sum_{j\lt D\wedge T}V_j .
```

Let $`Y\le Y_1:=1/(2\sigma)`$. Then $`Q\le1/(2\sigma\lambda)`$ and $`D\le1+1.1Q\le0.6/(\sigma\lambda)\le1/\lambda`$ for small $`\lambda`$. Let $`A`$ be the event that $`Q_{k+j}\le Q+1/(10\sigma\lambda)`$ for all $`j\le D`$. On $`A`$, $`V_j\ge e^{-1/10}V_0`$. The drift adds at most $`18\lambda D\le18`$ in $`D`$ steps, so (1), applied to $`\rho E_l`$, gives $`\mathbf P^\rho(A^c)\le e^{-c'/\lambda}`$ with an absolute $`c'\gt 0`$. Since $`\mathbf E^\rho[D\wedge T]\ge1`$, for small $`\lambda`$

```math
\mathbf E^\rho[(D\wedge T)\mathbf 1_A]\ge\mathbf E^\rho[D\wedge T]-\lambda^{-1}e^{-c'/\lambda}\ge0.99\,\mathbf E^\rho[D\wedge T]\ge0.99\,c_3y .
```

As $`V_0\ge e^{-1/2}`$, this gives for $`Y\le Y_1`$

```math
\text{gain}\ge\tfrac14\sigma^2\lambda^2\cdot0.99\,e^{-0.1}\,c_3y\,e^{-1/2}\ge0.13\,\sigma^2\lambda^2c_3y\ge1.8\,\sigma\lambda^2y .
```

Since $`F_2\ge0`$ at the killing time, $`\mathbf E^\rho[F_2(Q_{k'})\mathbf 1_{\{T\gt D\}}]\le\mathbf E^\rho F_2(Q_{k+D\wedge T})=1-\mathbf E^\rho V_D`$. With $`F_2\le\sigma\lambda y`$, for $`Y\le Y_1`$

```math
e^\lambda\mathbf E^\rho[F_2(Q_{k'})\mathbf 1_{\{T\gt D\}}]\le F_2+1.1\lambda\cdot\sigma\lambda y-1.8\,\sigma\lambda^2y\le F_2 .
```

For every $`Y`$, $`V`$ is a submartingale, so $`e^\lambda\mathbf E^\rho[F_2(Q_{k'})\mathbf 1_{\{T\gt D\}}]\le e^\lambda F_2\le(1+2\lambda)F_2`$.

*Step 4, gluing.* Let $`Y_2=8/\delta`$, $`\tau=\frac14\delta Y_1^2e^{-19Y_2}`$ and $`\mathcal H=\lambda F_1+\tau F_2`$. For $`Y\ge Y_1`$ and small $`\lambda`$, $`y`$ is large and $`\lambda D\ge(1-17\lambda)(Y-2\lambda)\ge Y/2`$. If $`Y\ge Y_2`$ then $`2\lambda\le\frac12\delta\lambda Y\le\delta\lambda^2D`$. If $`Y_1\le Y\lt Y_2`$ then $`\lambda F_1\ge Ye^{-19Y}\geq Y_1e^{-19Y_2}`$ and $`\delta\lambda^2D\cdot\lambda F_1\ge\frac12\delta\lambda Y_1^2e^{-19Y_2}=2\lambda\tau`$. As in the proof of Lemma 5 we get, for every state with $`r\le k\le M_1`$, $`D\le\Delta`$,

```math
e^\lambda\mathbf E^\rho[\mathcal H(k',Q_{k'})\mathbf 1_{\{T\gt D\}}]\le\mathcal H(k,Q)\exp\Big(\sum_{l=k}^{k+D-1}\big[\phi(l)+C(\delta+\eta)\lambda^2\big]\Big).
```

*Step 5, conclusion.* Apply this for the steps $`i=0,\dots,u`$. The initial value is $`\mathcal H(r,0)=\lambda\Gamma(2)+\tau(1-e^{-2\sigma\lambda})\le C\lambda`$ for small $`\lambda`$. On $`\mathcal U`$ the final state $`k_{u+1}\le M_1+\Delta`$ has $`X\ge x_*`$. Since $`Q`$ is increasing in $`X`$ at fixed $`k`$, $`Q\ge cx_*/(k(k+x_*))\ge x_*/2`$, so $`\sigma\lambda Q\ge2\sigma N`$ and $`\mathcal H\ge\tau/2`$. The number of ranks used is at most $`2L+\Delta\le9\lambda n`$. This proves the lemma. ∎

## 6. Upper bound

The function $`\phi`$ is unimodal in $`k`$ with maximum $`\lambda^2/2`$. With $`k=\kappa e^{t/2}`$,

```math
\sum_k\phi(k)\le\frac{\lambda^2}2+\int_0^\infty\phi(k)dk=\frac{\lambda^2}2+\frac\kappa2\int_{-\lambda}^\lambda\frac{\lambda^2-t^2}2e^{t/2}dt\le\frac{\lambda^2}2+\frac\kappa2\cdot\frac{2\lambda^3}3e^{\lambda/2}\le\frac N6+C(\eta+\lambda)N+\lambda^2 .
```

The rank $`r`$ occurs in both lemmas, which adds at most $`\lambda^2`$. Insert Lemmas 5 and 6 into (3). There are at most $`2L+1\le9\lambda n`$ ranks $`r`$, so for $`\eta\le\eta_\delta`$ and small $`\lambda`$

```math
\mathbb E[e^{\lambda(u+v)}\mathbf 1_{\mathcal G}]\le C_\delta\,\lambda n\cdot\lambda^2\exp\big(\tfrac N6+C(\delta+\eta)N\big)=C_\delta N\exp\big(\tfrac N6+C(\delta+\eta)N\big). \tag{13}
```

No power of $`n`$ is lost: the prefactor depends on $`N`$ only. On $`\mathcal G\cap\{T_n\gt b\}`$, (2) and Lemma 3(d) give $`\lambda(u+v)\ge\lambda b-6=\frac N2-6`$. By Markov's inequality

```math
P(T_n\gt b)\le P(\mathcal G^c)+C_\delta e^6N\exp\big(-\tfrac N2+\tfrac N6+C(\delta+\eta)N\big).
```

With Lemma 2 and $`64/70\gt 1/3`$, $`\limsup N^{-1}\log P(T_n\gt b)\le-\frac13+C(\delta+\eta)`$. Let $`\eta\to0`$ and then $`\delta\to0`$. So

```math
\limsup_{n\to\infty}N^{-1}\log P(T_n\gt b_n)\le-\tfrac13. \tag{14}
```

## 7. A tilted diffusion

**Lemma 7.** Let $`\delta_1\in(0,1)`$. There are $`M\ge1`$ and $`\chi\in(0,1/5)`$ such that for all $`y\in[\frac12,5]`$ and $`|e|\le2`$, the process $`Y_s=y+W_s+es`$ ($`W`$ a standard Brownian motion) satisfies

```math
P\Big(\chi\lt Y_s\lt \tfrac1\chi\ (0\le s\le M),\ \ Y_M\in(1,4),\ \ \int_0^M\frac{ds}{Y_s}\gt (1-\delta_1)M\Big)\ge\exp\Big(-\Big(\frac{1+e^2}2+\delta_1\Big)M\Big).
```

*Proof.* Let $`\varphi(y)=ye^{-y}`$. Then $`\varphi'/\varphi=\frac1y-1`$ and $`\varphi''/\varphi=1-\frac2y`$. Let $`\mathbf Q^y`$ be the law of the solution of $`dY=dW+(\frac1Y-1)ds`$, $`Y_0=y`$. It has scale density $`y^{-2}e^{2y}`$ and speed density proportional to $`y^2e^{-2y}`$. So it never reaches $`0`$ or $`\infty`$ and is positive recurrent, with stationary density $`\pi(y)=4y^2e^{-2y}`$, and $`\int\pi(y)y^{-1}dy=1`$.

*Change of measure.* Let $`\mathbf P_0`$ be Brownian motion started at $`y`$. By Itô's formula applied to $`\log\varphi`$ and Girsanov's theorem (on the event that the path stays in a compact subset of $`(0,\infty)`$), on $`[0,M]`$

```math
\frac{d\mathbf Q^y}{d\mathbf P_0}=\frac{\varphi(Y_M)}{\varphi(y)}\exp\Big(-\frac12\int_0^M\frac{\varphi''}\varphi(Y_s)ds\Big)=\frac{\varphi(Y_M)}{\varphi(y)}\exp\Big(\int_0^M\frac{ds}{Y_s}-\frac M2\Big).
```

The law $`\mathbf P_e`$ of $`y+W_s+es`$ has density $`\exp(e(Y_M-y)-\frac12e^2M)`$ with respect to $`\mathbf P_0`$. So

```math
\frac{d\mathbf P_e}{d\mathbf Q^y}=\frac{\varphi(y)}{\varphi(Y_M)}e^{e(Y_M-y)}\exp\Big(-\int_0^M\frac{ds}{Y_s}+\frac M2-\frac{e^2M}2\Big).
```

On the event $`\{Y_M\in(1,4),\ |\frac1M\int_0^M\frac{ds}{Y_s}-1|\lt \frac{\delta_1}2\}`$ this is at least $`c_0\exp(-(\frac{1+e^2}2+\frac{\delta_1}2)M)`$, where $`c_0\gt 0`$ is the minimum of $`\frac{\varphi(y)}{\varphi(z)}e^{-2|z-y|}`$ over $`y\in[\frac12,5]`$, $`z\in[1,4]`$.

*Uniform ergodicity.* Drive the solutions $`Y^y`$, $`y\in[\frac12,5]`$, by one Brownian motion. They are ordered in $`y`$. The ergodic theorem for positive recurrent one dimensional diffusions gives $`\frac1M\int_0^MY_s^{-1}ds\to1`$ almost surely for the starting points $`\frac12`$ and $`5`$, so uniformly for all $`y`$ between. The difference $`\Theta=Y^5-Y^{1/2}`$ satisfies $`\Theta'=-\Theta/(Y^5Y^{1/2})`$, so $`\Theta_M\le4.5\exp(-\int_0^M(Y^5_s)^{-2}ds)\to0`$ almost surely by recurrence. $`Y^5_M`$ converges in law to $`\pi`$. Fix $`a\in(0,1)`$ with $`\pi((1+a,4))\ge\frac34\pi((1,4))`$. If $`Y^5_M\in(1+a,4)`$ and $`\Theta_M\lt a`$, then $`1\lt Y^{1/2}_M\le Y^y_M\le Y^5_M\lt 4`$ for all $`y\in[\frac12,5]`$. As $`M\to\infty`$ the first of these two events has probability tending to $`\pi((1+a,4))`$. The second one, and the event that $`|\frac1M\int_0^M(Y^y_s)^{-1}ds-1|\lt \frac{\delta_1}2`$ for all $`y`$, have probability tending to one. So for large $`M`$, with probability at least $`\frac12\pi((1,4))=:c_1\gt 0`$, both requirements on $`Y_M`$ and on the integral hold for all $`y\in[\frac12,5]`$ at once. Choose $`M`$ with this property and $`c_0c_1/2\ge e^{-\delta_1M/2}`$. The paths $`Y^{1/2}`$ and $`Y^5`$ on $`[0,M]`$ stay in a compact subset of $`(0,\infty)`$ almost surely. So there is $`\chi`$ such that all $`Y^y`$ stay in $`(\chi,1/\chi)`$ with probability at least $`1-c_1/2`$. The $`\mathbf Q^y`$ probability of all requirements is then at least $`c_1/2`$. The bound follows. ∎

*Remark.* The exponent is an entropy: $`\frac12\int(\frac1y-1-e)^2\pi(y)dy=\frac{1+e^2}2`$, at one unit of $`\int ds/Y`$ per unit of time.

## 8. Lower bound

Fix $`\delta\in(0,\frac12)`$, $`\delta_1=\delta/6`$, $`\eta\in(0,1/200]`$, and $`M,\chi`$ from Lemma 7. Put

```math
\hat\lambda=(1+\delta)\lambda,\quad\hat N=\hat\lambda^3n,\quad m=\Big\lceil\frac n2\Big(1+\frac{\hat\lambda}2\Big)\Big\rceil,\quad x_0=\frac4{\hat\lambda},\quad c=H_m(m+x_0).
```

Here $`c`$ depends only on $`(E_i)_{i\ge m}`$, and $`X_m=x_0`$. If $`X_k\gt 0`$ for all $`1\le k\le n`$ with this $`c`$, then $`c\gt \mathcal C`$. By Lemma 1(d), then $`T_n\ge\nu_c(n,0)\ge\nu_c(m,0)`$. We bound below the probability that all $`X_k\gt 0`$ and $`\nu_c(m,0)\gt b`$. Let $`\mathcal A=\{|H_m-(n-m)|\le\eta\lambda n\}`$. By Chebyshev's inequality $`P(\mathcal A)\to1`$, as $`\lambda^2n\to\infty`$. On $`\mathcal A`$, $`\kappa^2=c=(n-m+O(\eta\lambda n))(m+x_0)`$, so

```math
\kappa=\frac n2\big(1+O(\eta\lambda)+O(\lambda^2)\big). \tag{15}
```

**Step 1, ranks above $`m`$.** We show $`P(X_k\gt 0\ \forall k\gt m\mid H_m)\ge\frac12`$ on $`\mathcal A`$ for large $`n`$. Let $`H_m=y`$, $`q=n-m`$, $`S_j=H_m-H_{m+j}`$. Then $`X_{m+j}\gt 0`$ iff $`H_{m+j}\lt c/(m+j)`$ iff $`S_j\gt y\frac{j-x_0}{m+j}`$. This is trivial for $`j\le x_0`$. The $`q+1`$ variables $`E_m,\dots,E_n`$ are exponentials conditioned to have sum $`y`$.

For $`x_0\lt j\le q/2`$ use Lemma 4 with $`\rho=(q+1)/y`$. The failure probability is at most twice the probability that rate one Gamma sums $`\Gamma_j`$ satisfy $`\Gamma_j\le\frac{q+1}m(j-x_0)`$ for some $`j\gt x_0`$. For large $`n`$, $`\frac{q+1}m\le1-\zeta`$ with $`\zeta=\hat\lambda/2`$. Take $`\theta=2\zeta`$. Then $`\log(1+\theta)\ge\theta-\frac{\theta^2}2=\theta(1-\zeta)`$, so $`\exp(-\theta(\Gamma_j-(1-\zeta)j))`$ is a supermartingale. A failure makes it at least $`\exp(\theta(1-\zeta)x_0)=\exp(4(1-\zeta))`$. So this failure has probability at most $`2e^{-4(1-\zeta)}\le\frac14`$.

For $`q/2\lt j\le q`$, $`S_j/y`$ is the $`j`$-th smallest of $`q`$ independent uniform variables. By the Dvoretzky-Kiefer-Wolfowitz-Massart inequality, with probability at least $`1-2e^{-2q/49}`$ all of them satisfy $`S_j/y\ge\frac jq-\frac17`$. As $`m\ge q`$ and $`j\gt q/2`$, $`\frac{j-x_0}{m+j}\lt \frac jq\cdot\frac q{m+j}\le\frac{2j}{3q}`$, and $`\frac jq-\frac17\gt \frac{2j}{3q}`$ because $`\frac j{3q}\gt \frac16`$. So no failure occurs there. The total failure probability is at most $`\frac12`$ for large $`n`$.

**Step 2, the blocks.** Given $`(E_i)_{i\ge m}`$ on $`\mathcal A`$, the variables $`E_i`$, $`i\lt m`$, are independent exponentials of mean one, and $`c`$ is a constant. Going down,

```math
Q_{k-1}=Q_k+\mu_{k-1}-E_{k-1},\qquad\mu_{k}=\frac c{k(k+1)} .
```

Let $`\ell=\lceil M/\hat\lambda^2\rceil`$, $`m_i=m-i\ell`$, and let $`I`$ be the least integer with $`m_I\le\frac n2(1-\frac{\hat\lambda}2)`$. Since $`\hat\lambda^2n\cdot\hat\lambda=\hat N\to\infty`$, $`\ell=o(\hat\lambda n)`$ and

```math
\frac{(1-\delta_1)\hat N}{2M}\le I\le\frac{\hat N}{2M}+2 \tag{16}
```

for large $`n`$ (the upper bound uses $`\ell\ge M/\hat\lambda^2`$ and $`m\le\frac n2(1+\frac{\hat\lambda}2)+1`$). Let $`e_i=\frac2{\hat\lambda}\log\frac\kappa{m_i}`$. By (15),

```math
e_i=-1+\frac{4i\ell}{n\hat\lambda}+O(\eta)+o(1), \tag{17}
```

uniformly in $`i\le I`$, so $`|e_i|\le2`$ for $`\eta`$ below an absolute constant and large $`n`$. For $`k`$ in block $`i`$ (from $`m_i`$ to $`m_{i+1}`$), $`\mu_k=1+\hat\lambda e_i+O(\ell/n)+O(\lambda^2)=1+\hat\lambda(e_i+o(1))`$ uniformly.

In block $`i`$ put $`\hat Y(s)=\hat\lambda Q_{m_i-\lceil s/\hat\lambda^2\rceil}`$, $`0\le s\le M`$, so $`\hat Y(M)=\hat\lambda Q_{m_{i+1}}`$. Let $`\mathcal B_i`$ be the event that $`\chi\lt \hat Y\lt \frac1\chi`$ on $`[0,M]`$, $`\hat Y(M)\in(1,4)`$, $`\int_0^M\hat Y^{-1}ds\gt (1-\delta_1)M`$, and $`|\hat Y(s)-\hat Y(s')|\lt \delta_1\chi`$ whenever $`|s-s'|\le4\hat\lambda/\chi`$. We claim that for large $`n`$, for all $`i\lt I`$ and all starting values $`\hat Y(0)\in[\frac12,5]`$,

```math
P(\mathcal B_i\mid Q_{m_i})\ge\exp\Big(-\Big(\frac{1+e_i^2}2+2\delta_1\Big)M\Big). \tag{18}
```

Otherwise there are sequences of $`n\to\infty`$, blocks, and starting values that violate it. Pass to a subsequence with $`\hat Y(0)\to y\in[\frac12,5]`$ and $`e_i\to e\in[-2,2]`$. The steps of $`\hat Y`$ are independent with mean $`\hat\lambda^2(e+o(1))`$ and variance $`\hat\lambda^2`$, and $`M`$ is fixed. Let $`\bar Y`$ be the continuous path that interpolates the values of $`\hat Y`$ at the points $`j\hat\lambda^2`$ linearly. By Donsker's theorem $`\bar Y`$ converges in law, in the space of continuous paths on $`[0,M]`$ with the sup norm, to $`Y_s=y+W_s+es`$. The sup distance of $`\hat Y`$ and $`\bar Y`$ is at most the largest step, $`\hat\lambda\max|\mu_k-E_k|`$ over the block, which tends to zero in probability. So by Skorokhod's representation we may assume that $`\hat Y\to Y`$ in the sup norm, in probability, on one probability space. If a continuous path satisfies the first three requirements, then so does every step function close enough to it in the sup norm, because the inequalities are strict, $`[0,M]`$ is compact, and the integral of $`1/Y`$ is continuous in the sup norm on paths bounded away from $`0`$. The fourth requirement has probability tending to one, because the limit is uniformly continuous and $`\hat\lambda\to0`$. So the lower limit of the probabilities is at least the probability in Lemma 7, which is at least $`\exp(-(\frac{1+e^2}2+\delta_1)M)`$. This contradicts the choice of the sequence.

At the start $`\hat\lambda Q_m=\hat\lambda(\frac cm-H_m)=4H_m/m\in[\frac12,5]`$ for large $`n`$. On $`\mathcal B_i`$ the next start lies in $`(1,4)`$. By the Markov property, (18), (16) and (17),

```math
P\Big(\bigcap_{i\lt I}\mathcal B_i\,\Big|\,(E_j)_{j\ge m}\Big)\ge\exp\Big(-\sum_{i\lt I}\Big(\frac{1+e_i^2}2+2\delta_1\Big)M\Big)\ge\exp\Big(-\hat N\Big(\frac13+C\delta_1+C\eta+o(1)\Big)\Big). \tag{19}
```

The sum is a Riemann sum: the $`e_i`$ have spacing $`(4+o(1))M/\hat N`$, so $`\sum_{i\lt I}\frac{1+e_i^2}2M=\frac{\hat N}4\int_{-1}^1\frac{1+e^2}2de+O(\eta\hat N)+o(\hat N)`$, and the integral is $`\frac43`$.

*Rounds in a block.* On $`\mathcal B_i`$ all $`Q_k`$ in the block are positive and at least $`\chi/\hat\lambda`$. Since $`X_k=\frac{k^2}c\,\frac{Q_k}{1-kQ_k/c}`$ and $`k^2/c=1+O(\lambda)`$, $`kQ_k/c=O(1/(\chi\hat\lambda n))`$, we have $`X_k=(1+o(1))Q_k`$ uniformly. Consider a round of $`f_c`$ from $`k`$ to $`j`$ with $`m_{i+1}\le j\lt k\le m_i`$, $`D=k-j`$. By Lemma 1(b), $`D\le1+X_{j+1}\le\frac3{\chi\hat\lambda}`$. So the ranks in $`(j,k]`$ lie within scaled time $`4\hat\lambda/\chi`$, and for each such rank $`l`$, $`Q_l\ge Q_{j+1}-\delta_1\chi/\hat\lambda\ge(1-\delta_1)Q_{j+1}`$. Hence $`D\le1+(1+o(1))Q_{j+1}\le(1+2\delta_1)Q_l`$ for large $`n`$, and

```math
1=\sum_{l\in(j,k]}\frac1D\ge(1-2\delta_1)\sum_{l\in(j,k]}\frac1{Q_l}.
```

The orbit of $`m_i`$ covers the block by such rounds, except for the ranks in $`(m_{i+1},k]`$, where $`k`$ is the start of the round that lands at or below $`m_{i+1}`$ (if it lands exactly there, nothing is lost). For $`l=m_{i+1}+1`$ this landing gives $`c/H_l\ge k`$, so $`k-l\le X_l`$. So at most $`1+X_l\le3/(\chi\hat\lambda)`$ ranks are left out, and their $`1/Q_l`$ sum to at most $`3/\chi^2`$. Also $`\sum_l1/Q_l\ge\hat\lambda^{-1}\int_0^M\hat Y^{-1}ds-2\hat\lambda/\chi`$, where the sum is over the block. So for large $`n`$

```math
\nu_c(m_i,m_{i+1})\ge(1-2\delta_1)\Big(\frac{(1-\delta_1)M}{\hat\lambda}-\frac{2\hat\lambda}\chi-\frac3{\chi^2}\Big)\ge\frac{(1-4\delta_1)M}{\hat\lambda}.
```

By Lemma 1(c), which holds for this $`c`$ once all $`X_k\gt 0`$, and by (16),

```math
\nu_c(m,0)\ge\sum_{i\lt I}(\nu_c(m_i,m_{i+1})-1)\ge I\,\frac{(1-5\delta_1)M}{\hat\lambda}\ge(1-6\delta_1)\frac{\hat N}{2\hat\lambda}=(1-\delta)(1+\delta)^2b\gt b,
```

because $`\hat N/(2\hat\lambda)=(1+\delta)^2N/(2\lambda)=(1+\delta)^2b`$ and $`(1-\delta^2)(1+\delta)\gt 1`$ for $`0\lt \delta\lt \frac12`$.

**Step 3, ranks below $`m_I`$.** On $`\mathcal B_{I-1}`$, $`Q_{m_I}\ge1/\hat\lambda`$. By (15), for $`\eta`$ below an absolute constant and large $`n`$, $`\mu_k\ge(\kappa/m_I)^2\ge1+\zeta`$ for $`k\lt m_I`$, with $`\zeta=\hat\lambda/2`$. So $`Q_{m_I-j}\ge Q_{m_I}+(1+\zeta)j-S'_j`$, where $`S'_j`$ are partial sums of independent mean one exponentials. For $`\zeta\le\frac12`$, $`-\log(1-\zeta)\le\zeta+\zeta^2`$, so $`\exp(\zeta(S'_j-(1+\zeta)j))`$ is a supermartingale. The probability that $`Q`$ reaches $`(-\infty,0]`$ is at most $`e^{-\zeta/\hat\lambda}=e^{-1/2}`$. So all $`X_k`$, $`k\lt m_I`$, are positive with conditional probability at least $`1-e^{-1/2}\gt 0`$.

**Conclusion.** The events of Step 1 depend on $`(E_i)_{i\ge m}`$. Steps 2 and 3 are conditional on them. So

```math
P(T_n\gt b)\ge P(\mathcal A)\cdot\tfrac12\cdot(1-e^{-1/2})\cdot\exp\Big(-\hat N\Big(\frac13+C\delta_1+C\eta+o(1)\Big)\Big).
```

As $`\hat N=(1+\delta)^3N`$ and $`N\to\infty`$, $`\liminf N^{-1}\log P(T_n\gt b)\ge-(1+\delta)^3(\frac13+C\delta+C\eta)`$. Let $`\eta\to0`$ and $`\delta\to0`$. With (14) this proves (0) and the theorem. ∎

## 9. An exact formula for finite $`n`$

This section is not used in the proof. It gives an exact test of the picture and of the programs.

For a load $`c`$ and a path $`n=p_0\gt p_1\gt \dots`$ of survivor numbers, the number of points in $`(c/p_{i-1},c/p_i]`$ is Poisson with mean $`c\ell`$, $`\ell=1/p_i-1/p_{i-1}`$ (with $`1/p_{-1}=0`$). Before the maximum the chain at load $`c`$ stops at rank $`r`$ when an interval is empty. The maximum lies at rank $`r`$ with $`\mathcal C\in dc`$ when in addition a point lies in $`(c,c+dc)/r`$, which has intensity $`dc/r`$. Then one round removes one fiber, and the chain restarts from $`(r,r-1)`$. It must not see an empty interval again. In the last round from a pair $`(p,k)`$ all $`k`$ remaining points lie in $`(c/p,c/k]`$. The exponential factors multiply to $`e^{-c/p}`$, the powers of $`c`$ to $`c^{n-k-1}`$, and

```math
\int_0^\infty c^{n-k-1}e^{-c/p}P(\text{Poisson}(c(\tfrac1k-\tfrac1p))\ge k)\,dc=(n-k-1)!\,p^{n-k}\,P(\text{Bin}(n-1,\tfrac{p-k}p)\ge k),
```

because for independent Gamma variables $`\Gamma_{n-k}`$ and $`\Gamma_k`$ the event $`\Gamma_k\le(\frac pk-1)\Gamma_{n-k}`$ says that among the first $`n-1`$ points of two merged Poisson processes at least $`k`$ are of the second type, which has share $`1-k/p`$. So with weights $`\ell^d/d!`$ for a round that removes $`d`$ fibers, $`1/r`$ for the maximum, and the factor above for the last round, $`P(T_n=t)`$ is a finite sum of rational numbers. It is evaluated by a recursion over $`(p,k)`$. The program `verify.py` does this in exact arithmetic. `src/tail.cpp` does it in floating point for large $`n`$.

## 10. What is not claimed

The theorem gives the leading exponential rate only. It gives no prefactor and no rate of convergence. For $`b_n=\theta n`$ with fixed $`\theta\gt 0`$ the law with the same constant is not claimed. Exact values for $`n\le2000`$ in `runs/` show steeper local slopes at $`\theta`$ of order $`0.1`$.
