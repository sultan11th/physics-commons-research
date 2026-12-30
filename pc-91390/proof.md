# The third term of the hypercube bootstrap threshold

## 0. Setting and results

$`Q_n`$ is the graph on $`\{0,1\}^n`$ whose edges join points that differ in one coordinate. Every vertex is initially active with probability $`p`$, independently. The set of initially active vertices is $`A_0`$. In each round every inactive vertex with at least $`r`$ active neighbours becomes active, for ever. $`P_p(\mathrm{perc})`$ is the probability that all vertices become active, and $`p_c(n,r)=\inf\{p: P_p(\mathrm{perc})\ge 1/2\}`$. Percolation is an increasing event, so $`P_p(\mathrm{perc})`$ is nondecreasing in $`p`$. All logarithms are natural.

Notation used throughout, for $`1\le r\lt n`$:

- $`v=r(1-r/n)`$ and $`\Lambda=\log(n^2/r)`$.
- $`\theta^*=\theta^*(n,r)=1-\tfrac12\log(2\pi)+\tfrac12\log(1-r/n)`$.
- For real $`\theta`$, $`p_\theta=\frac rn-\frac{\sqrt v}{n}\bigl(\sqrt\Lambda+\frac{\theta}{\sqrt\Lambda}\bigr)`$. This is decreasing in $`\theta`$.
- $`\theta_c=\theta_c(n,r)`$ is defined by $`p_c(n,r)=p_{\theta_c}`$. It is only a rescaled form of $`p_c`$.
- For $`p\lt r/n`$: $`\lambda=r-np`$, $`\sigma^2=np(1-p)`$, $`z=\lambda/\sigma`$, $`h=\sigma/z`$, and $`\delta(p)=\frac{n(1-p)}{h}P(\mathrm{Bin}(n,p)\ge r)`$.

The number $`h`$ is the natural unit for counting neighbours, and $`\lambda=hz^2`$. The number $`\delta`$ is the mean number of neighbours of a vertex that become active in round one, in units of $`h`$ (up to one missing neighbour).

**Theorem 1 (the question).** Let $`n=m^2`$, $`r=m`$, $`a_m=\sqrt{m(1-m/n)\log(n^2/m)}/n`$ and $`D_m=p_c-m/n+a_m`$. Put

```math
b_m=\frac{1}{m^{3/2}\sqrt{3\log m}},\qquad C=-\Bigl(1-\tfrac12\log(2\pi)\Bigr)=-0.0810614667953\ldots
```

Then $`D_m=C\,b_m+o(b_m)`$ as $`m\to\infty`$. In particular $`D_m\lt 0`$ for all large $`m`$.

**Theorem 2 (general threshold).** Fix $`a\in(0,1)`$ and $`\varepsilon\gt 0`$. There is $`n_0(a,\varepsilon)`$ such that $`|\theta_c(n,r)-\theta^*(n,r)|\le\varepsilon`$ for all $`n\ge n_0`$ and all integers $`r`$ with $`(\log n)^{20}\le r\le(1-a)n`$. Equivalently, uniformly in this range,

```math
p_c(n,r)=\frac rn-\frac1n\sqrt{r\Bigl(1-\frac rn\Bigr)}\left(\sqrt{\Lambda'}+\frac{1-\frac12\log(2\pi)+o(1)}{\sqrt{\Lambda'}}\right),\qquad \Lambda'=\log\frac{n(n-r)}{r}.
```

**Theorem 3 (sharp criterion).** Fix $`a\in(0,1)`$ and $`B\gt 0`$. Let $`(\log n)^{20}\le r\le(1-a)n`$ and $`p=p_\theta`$ with $`|\theta|\le B`$, where $`r`$ and $`\theta`$ may depend on $`n`$. If $`\limsup\delta(p)\lt 1/e`$ then $`P_p(\mathrm{perc})\to0`$. If $`\liminf\delta(p)\gt 1/e`$ then $`P_p(\mathrm{perc})\to1`$.

**Corollary 4 (majority).** For $`r=\lceil n/2\rceil`$,

```math
p_c=\frac12-\frac12\sqrt{\frac{\log n}{n}}-\frac{2-\log(2\pi)}{4\sqrt{n\log n}}+o\Bigl(\frac1{\sqrt{n\log n}}\Bigr).
```

**Why $`1/e`$.** If $`xh`$ neighbours of a typical vertex have become active, the chance that a given vertex reaches the threshold is multiplied by about $`e^x`$. The number of newly active neighbours therefore follows $`x\mapsto\delta e^x`$ from round to round. This map has a fixed point if and only if $`\delta\le1/e`$. The sections below make this rigorous on both sides.

## 1. Asymptotic facts and the binomial tail

In sections 1 to 5 we fix $`a\in(0,1)`$ and $`B\gt 0`$, take $`(\log n)^{20}\le r\le(1-a)n`$ and $`p=p_\theta`$ with $`|\theta|\le B`$. The symbols $`o(1)`$, $`O(\cdot)`$ and $`c\gt 0`$, and the phrase "for large $`n`$", depend only on $`a`$, $`B`$ and on a fixed $`\varepsilon`$ where one occurs. They are uniform in $`r`$ and $`\theta`$.

**Facts.** (i) $`\log n\le\Lambda\le2\log n`$ and $`ar\le v\le r`$. Hence $`\lambda=\sqrt v(\sqrt\Lambda+\theta/\sqrt\Lambda)\le2\sqrt{2r\log n}`$ for large $`n`$. So $`0\lt p\lt r/n\le1-a`$ and $`1-p\ge a`$.

(ii) $`\sigma^2=(r-\lambda)(1-\frac rn+\frac\lambda n)=v-\lambda(1-\frac rn)+\lambda\frac rn-\frac{\lambda^2}n`$. As $`\lambda\le n`$, this gives $`|\sigma^2/v-1|\le2\lambda/v=O(\sqrt{\log n/r})`$.

(iii) $`z=\lambda/\sigma=(\sqrt\Lambda+\theta/\sqrt\Lambda)(1+O(\sqrt{\log n/r}))`$. So $`z^2=\Lambda+2\theta+O(1/\log n)+O((\log n)^{3/2}r^{-1/2})=\Lambda+2\theta+o(1)`$. For large $`n`$ we have $`\frac12\log n\le z^2\le3\log n`$.

(iv) $`\sigma\ge c\sqrt r\ge c(\log n)^{10}`$ and $`h=\sigma/z\ge c\sqrt{r/\log n}\ge c(\log n)^{9.5}`$. Also $`h\le\sigma\le\sqrt n`$. Hence $`z^3/\sigma\to0`$, $`z^2h^{-1/6}\to0`$ and $`\lambda/n=\sigma z/n\le z/\sqrt n\to 0`$.

**Lemma 1 (tail).** Let $`N\le n`$ and $`\kappa`$ be integers with $`n-N\le\lambda/a`$, and let $`y_0=(\kappa-Np)/\sigma`$ satisfy $`z/3\le y_0\le2z`$. Then

```math
P(\mathrm{Bin}(N,p)\ge\kappa)=(1+o(1))\frac{e^{-y_0^2/2}}{y_0\sqrt{2\pi}}.
```

*Proof.* Put $`\sigma_N^2=Np(1-p)=\sigma^2N/n`$, $`u=\kappa-Np`$ and $`y=u/\sigma_N=y_0\sqrt{n/N}`$. Since $`1-N/n\le\lambda/(an)\le z/(a\sqrt n)`$, we get $`y^2=y_0^2+O(z^3/\sqrt n)=y_0^2+o(1)`$ and $`y/y_0\to1`$. So it is enough to prove the claim with $`y`$ in place of $`y_0`$. Note $`y\to\infty`$ and $`y^3/\sigma_N\to0`$.

*Local estimate.* Let $`b(\kappa)=P(\mathrm{Bin}(N,p)=\kappa)`$, $`\xi=u/(Np)`$, $`\zeta=u/(N(1-p))`$ and $`\varphi(t)=(1+t)\log(1+t)-t`$. Then $`\xi=y(1-p)/\sigma_N`$ and $`\zeta=yp/\sigma_N`$ both tend to 0. Stirling's formula $`j!=\sqrt{2\pi j}(j/e)^je^{O(1/j)}`$ gives

```math
b(\kappa)=\Bigl(\frac{N}{2\pi\kappa(N-\kappa)}\Bigr)^{1/2}\exp\bigl(-Np\,\varphi(\xi)-N(1-p)\varphi(-\zeta)+O(\tfrac1\kappa+\tfrac1{N-\kappa})\bigr).
```

Here $`\kappa\ge Np\ge\sigma_N^2`$ and $`N-\kappa=N(1-p)(1-\zeta)\ge\sigma_N^2/2`$, so the last error is $`O(\sigma_N^{-2})`$. As $`\varphi(0)=\varphi'(0)=0`$, $`\varphi''(0)=1`$ and $`|\varphi'''|=(1+t)^{-2}\le4`$ for $`|t|\le\frac12`$, we have $`|\varphi(t)-t^2/2|\le|t|^3`$ there. Further $`\frac{u^2}{2Np}+\frac{u^2}{2N(1-p)}=\frac{u^2}{2\sigma_N^2}=\frac{y^2}2`$. The cubic errors are $`u^3/(Np)^2=y^3(1-p)^2/\sigma_N`$ and $`u^3/(N(1-p))^2=y^3p^2/\sigma_N`$. Finally $`\kappa(N-\kappa)/N=\sigma_N^2(1+\xi)(1-\zeta)`$. Together, $`b(\kappa)=(1+o(1))e^{-y^2/2}/(\sigma_N\sqrt{2\pi})`$.

*Ratios.* For $`j\ge0`$, $`b(\kappa+j+1)/b(\kappa+j)=\frac{(N-\kappa-j)p}{(\kappa+j+1)(1-p)}=1-\tau_j`$ with $`\tau_j=\frac{u+j+1-p}{(\kappa+j+1)(1-p)}`$. Since $`u+1-p\lt \kappa+1`$, $`\tau_j`$ is increasing in $`j`$. Also $`\tau_0=\frac{u+1-p}{\sigma_N^2(1+\xi)+1-p}=(1+o(1))\frac y{\sigma_N}`$, because $`u=y\sigma_N\to\infty`$.

*Upper bound.* The tail is at most $`b(\kappa)\sum_{j\ge0}(1-\tau_0)^j=b(\kappa)/\tau_0=(1+o(1))\frac{e^{-y^2/2}}{y\sqrt{2\pi}}`$.

*Lower bound.* Let $`j_0=\lfloor\sigma_N\rfloor`$ and $`\tau=\tau_{j_0}`$. Then $`\tau\le\frac{u+j_0+1}{\sigma_N^2}\le\frac y{\sigma_N}(1+\frac1y+\frac1{y\sigma_N})`$ and $`\tau\ge\tau_0`$. The tail is at least $`b(\kappa)\sum_{j=0}^{j_0}(1-\tau)^j\ge b(\kappa)\frac{1-e^{-\tau(j_0+1)}}{\tau}`$. Here $`\tau(j_0+1)\ge\tau_0\sigma_N=(1+o(1))y\to\infty`$. This is $`(1+o(1))\frac{e^{-y^2/2}}{y\sqrt{2\pi}}`$. ∎

**Consequence.** With $`N=n`$, $`\kappa=r`$, $`y_0=z`$: $`P(\mathrm{Bin}(n,p)\ge r)=(1+o(1))\frac{e^{-z^2/2}}{z\sqrt{2\pi}}`$. As $`z/\sigma=1/h`$,

```math
\delta=(1+o(1))\frac{n(1-p)}{\sigma\sqrt{2\pi}}e^{-z^2/2}.\tag{1.1}
```

By (i) and (ii), $`\frac{n^2(1-p)^2}{\sigma^2}=\frac{n(1-p)}p=\frac{n(n-r+\lambda)}{r-\lambda}=\frac{n^2}r(1-\frac rn)(1+O(\sqrt{\log n/r}))`$. Here we used $`\lambda/(n-r)\le\lambda/(ar)`$ for $`r\le n/2`$, where $`n-r\ge r`$, and $`\lambda/(n-r)\le\lambda/(an)`$ for $`r\gt n/2`$. Therefore

```math
\delta=(1+o(1))\exp\Bigl(\tfrac12\Lambda+\tfrac12\log(1-\tfrac rn)-\tfrac12\Lambda-\theta-\tfrac12\log(2\pi)\Bigr)=(1+o(1))\,e^{\theta^*-\theta-1}.\tag{1.2}
```

## 2. The outward process

For a vertex $`x`$ and a set $`S`$ of directions let $`x+e_S`$ be $`x`$ with the coordinates in $`S`$ flipped. For $`D\subset[n]`$ and integers $`k\ge0`$ and $`t`$ define events $`W_k^t(x,D)`$. The event $`W_0^t(x,D)`$ is empty. The event $`W_{k+1}^t(x,D)`$ holds if and only if at least $`t`$ directions $`i\in D`$ satisfy: $`x+e_i\in A_0`$ or $`W_k^t(x+e_i,D\setminus\{i\})`$.

**Lemma 2.**
(a) In the process with threshold $`t`$, $`W_k^t(x,D)`$ implies that $`x`$ is active after round $`k`$.
(b) $`W_k^t(x,D)`$ depends only on $`A_0`$ at the sites $`x+e_S`$ with $`\emptyset\ne S\subset D`$, $`|S|\le k`$. Its probability depends only on $`k,t,|D|`$ and is written $`w_k(|D|,t)`$. It is nondecreasing in $`k`$ and $`|D|`$ and nonincreasing in $`t`$.
(c) For $`G\subset D`$, $`W_k^t(x,D)\subset W_k^{t-|G|}(x,D\setminus G)`$. Hence $`w_k(N,t)\le w_k(N-1,t-1)`$ for $`N\ge1`$.
(d) For $`I\subset D`$ and any thresholds, the events $`W_k(x+e_i,D\setminus I)`$, $`i\in I`$, are independent. They are independent of $`A_0`$ on $`\{x\}\cup\{x+e_i:i\in[n]\}`$.

*Proof.* (a) Induction on $`k`$. If $`W_{k+1}^t(x,D)`$ holds, at least $`t`$ neighbours of $`x`$ are in $`A_0`$ or active after round $`k`$, so $`x`$ is active after round $`k+1`$.
(b) The first two statements follow by induction and by the symmetry of the product measure. By induction the events grow when $`k`$ or $`D`$ grows and shrink when $`t`$ grows.
(c) Induction on $`k`$. The case $`k=0`$ is trivial. If $`W_{k+1}^t(x,D)`$ holds, then at least $`t-|G|`$ of the directions that count lie in $`D\setminus G`$. For such $`i`$ with $`W_k^t(x+e_i,D\setminus\{i\})`$, the set $`G`$ is contained in $`D\setminus\{i\}`$ and the induction hypothesis gives $`W_k^{t-|G|}(x+e_i,(D\setminus G)\setminus\{i\})`$. So $`W_{k+1}^{t-|G|}(x,D\setminus G)`$ holds.
(d) The event for $`i`$ depends on sites $`x+e_i+e_S`$ with $`\emptyset\neq S\subset D\setminus I`$. From such a site $`i`$ is recovered as the only flipped direction in $`I`$, so the site sets are disjoint for different $`i`$. All these sites have distance at least 2 from $`x`$. ∎

**Lemma 3 (one step).** Let $`|D|=N`$ and $`S=\#\{i\in D:W_k^t(x+e_i,D\setminus\{i\})\}`$. For every integer $`0\le s_0\le N`$,

```math
w_{k+1}(N,t)\ge P(S\ge s_0)\,P(\mathrm{Bin}(N-s_0,p)\ge t-s_0).
```

*Proof.* The number of directions that count for $`W_{k+1}^t(x,D)`$ is $`S`$ plus the number of $`i\in D`$ outside the random set counted by $`S`$ with $`x+e_i\in A_0`$. By Lemma 2(b) the random set is determined by sites at distance at least 2 from $`x`$. So, given this set, the second number is $`\mathrm{Bin}(N-S,p)`$. For $`S\ge s_0`$ the variable $`S+\mathrm{Bin}(N-S,p)`$ stochastically dominates $`s_0+\mathrm{Bin}(N-s_0,p)`$, since replacing a Bernoulli variable by 1 only increases the sum. ∎

**Lemma 4 (concentration without an upper bound on $`w_k`$).** Let $`J\ge1`$, $`N\ge J+2`$, $`k\ge1`$, and let $`0\lt \omega\le w_k(N-1,t+J)`$. With $`S`$ as in Lemma 3 and $`0\lt \eta\lt 1`$,

```math
P\bigl(S\lt (1-\eta)(N-J)\omega\bigr)\le\eta^{-2}\Bigl(\frac1{(N-J)\omega}+\omega^{-2/J}-1\Bigr).
```

*Proof.* Put $`g(j)=w_k(N-1-j,t+J-j)`$ for $`0\le j\le J`$. By Lemma 2(c), $`g`$ is nondecreasing. Also $`g(0)\ge\omega`$ and $`g(J)\le1`$. So some $`j\in\{0,\dots,J-1\}`$ has $`g(j+1)\le\omega^{-1/J}g(j)`$. Fix such a $`j`$, remove $`j`$ directions from $`D`$ to get $`D'`$ with $`N'=N-j`$ elements, and put $`t'=t+J-j\ge t`$. Let $`S'=\#\{i\in D':W_k^{t'}(x+e_i,D'\setminus\{i\})\}`$. By monotonicity $`S'\le S`$. The mean is $`\mu=ES'=(N-j)g(j)\ge(N-J)\omega`$. For $`i\ne l`$ in $`D'`$, Lemma 2(c) with $`G=\{l\}`$, respectively $`G=\{i\}`$, shows that both events lie in the events $`W_k^{t'-1}(x+e_i,D'\setminus\{i,l\})`$ and $`W_k^{t'-1}(x+e_l,D'\setminus\{i,l\})`$. These are independent by Lemma 2(d) and have probability $`w_k(N-j-2,t+J-j-1)=g(j+1)`$. Hence $`ES'(S'-1)\le N'(N'-1)g(j+1)^2\le\mu^2\omega^{-2/J}`$ and $`\mathrm{Var}\,S'\le\mu+\mu^2(\omega^{-2/J}-1)`$. Chebyshev's inequality for $`S'\lt (1-\eta)\mu`$ gives the claim, because $`S\lt (1-\eta)(N-J)\omega`$ implies $`S'\lt (1-\eta)\mu`$. ∎

**Lemma 5 (from one vertex to all).** Let $`K'\ge0`$, $`l\ge1`$ be integers with $`l\le n-r`$. Suppose every vertex is inactive after round $`K'`$ with probability at most $`f`$, and

```math
\prod_{j=0}^{l-1}\frac{n-r+1-j}{j+1}\ge n^2(n+1)^{2K'}.\tag{2.1}
```

Then $`P_p(\text{not perc})\le2^n(n^lf)^{n^2}`$.

*Proof.* Suppose $`y`$ is inactive after round $`K'+l`$. A vertex inactive after round $`k+1`$ has at most $`r-1`$ active neighbours after round $`k`$, hence at least $`n-r+1`$ inactive ones. Let $`T_0=\{y\}`$, and let $`T_{j+1}`$ be the set of vertices at distance $`j+1`$ from $`y`$ that are inactive after round $`K'+l-j-1`$ and adjacent to $`T_j`$. A vertex at distance $`j`$ from $`y`$ has $`j`$ neighbours at distance $`j-1`$ and all others at distance $`j+1`$. So each vertex of $`T_j`$ has at least $`n-r+1-j`$ neighbours in $`T_{j+1}`$. A vertex at distance $`j+1`$ has $`j+1`$ neighbours at distance $`j`$. So $`|T_{j+1}|\ge|T_j|(n-r+1-j)/(j+1)`$. By (2.1), $`|T_l|\ge n^2(n+1)^{2K'}`$, and all vertices of $`T_l`$ are inactive after round $`K'`$. A ball of radius $`2K'`$ has at most $`(n+1)^{2K'}`$ vertices. Choosing greedily, we find $`n^2`$ vertices of $`T_l`$ with pairwise distances larger than $`2K'`$. Activity after round $`K'`$ depends on $`A_0`$ in the ball of radius $`K'`$, so for a fixed set of such vertices the events are independent, with joint probability at most $`f^{n^2}`$. There are at most $`n^l`$ vertices at distance $`l`$ from $`y`$, so at most $`n^{ln^2}`$ choices of the set. Sum over the $`2^n`$ vertices $`y`$. ∎

## 3. Percolation when $`\delta\gt 1/e`$

**Proposition U.** Fix $`\varepsilon\in(0,1)`$. If $`\delta(p)\ge(1+\varepsilon)/e`$ for all large $`n`$, then $`P_p(\mathrm{perc})\to1`$, uniformly.

*Proof.* **Parameters.** $`J=q=\lfloor h^{1/2}\rfloor`$, $`\eta=h^{-1/6}`$, $`K=\lceil(\log\log n)^2\rceil`$, $`M_k=(K-k)(J+1)+q`$ for $`1\le k\le K`$, $`M=M_1`$. By fact (iv), $`M/h\to0`$ and $`\eta z^2\to0`$. Also $`M\le h\le\lambda`$. Put $`w_k^*=w_k(n-M_k,r+M_k)`$ and

```math
x_k=\min\Bigl(\frac{z^2}2,\ \frac{n(1-p)}h\,w_k^*\Bigr),\qquad\omega_k=\frac{h\,x_k}{n(1-p)}\le w_k^*.
```

**Step 1, first round.** $`w_1^*=P(\mathrm{Bin}(n-M_1,p)\ge r+M_1)`$. In Lemma 1, $`y_0=z+M_1(1+p)/\sigma`$, so $`y_0^2=z^2+O(M/h)+o(1)=z^2+o(1)`$. Hence $`w_1^*=(1+o(1))P(\mathrm{Bin}(n,p)\ge r)`$ and $`x_1\ge(1-o(1))\delta`$. For large $`n`$, $`x_1\ge1/e`$.

**Step 2, recursion.** There is $`\varepsilon_n\to0`$, depending only on $`n,a,B`$, such that for $`1\le k\lt K`$ with $`x_k\ge1/e`$,

```math
x_{k+1}\ge\min\Bigl(\frac{z^2}2,\ (1-\varepsilon_n)\,\delta\,e^{x_k-x_k^2/(2z^2)}\Bigr).\tag{3.1}
```

Let $`N=n-M_{k+1}`$ and $`t=r+M_{k+1}`$. As $`M_k=M_{k+1}+J+1`$, monotonicity gives $`w_k(N-1,t+J)\ge w_k^*\ge\omega_k`$. So Lemma 4 applies with $`\omega=\omega_k`$. For large $`n`$ we have $`(N-J)\omega_k\ge h/6`$ and $`\omega_k\ge h/(en)\ge1/n`$. With $`e^s-1\le2s`$ for $`0\le s\le1`$ we get $`\omega_k^{-2/J}-1\le4(\log n)/J`$. So the failure probability in Lemma 4 is at most $`h^{1/3}(6/h+4(\log n)/J)=O(h^{-1/6}\log n)=o(1)`$, since $`h^{1/6}\ge c(\log n)^{1.58}`$. Let $`s_k=\lceil(1-\eta)(N-J)\omega_k\rceil`$. Then $`P(S\ge s_k)=1-o(1)`$, and Lemma 3 gives $`w_{k+1}^*\ge(1-o(1))P(\mathrm{Bin}(N-s_k,p)\ge t-s_k)`$.

Now apply Lemma 1 to this binomial. We have $`s_k(1-p)=x_kh+O((\eta+M/n)z^2h+1)`$, and

```math
y_0=\frac{t-s_k-(N-s_k)p}\sigma=\frac{\lambda+M_{k+1}(1+p)-s_k(1-p)}\sigma=z-\frac{x_k}z+\rho,\qquad z|\rho|=O\Bigl(\frac{M+1}h+\eta z^2+\frac{Mz^2}n\Bigr)=o(1).
```

Since $`0\le x_k\le z^2/2`$, $`z/3\le y_0\le2z`$. Also $`n-(N-s_k)\le M+1+\frac{\lambda}{2a}\le\frac\lambda a`$ for large $`n`$, because $`M+1=o(\lambda)`$. So Lemma 1 applies. As $`y_0^2=(z-x_k/z)^2+o(1)=z^2-2x_k+x_k^2/z^2+o(1)`$ and $`1/y_0\ge(1-o(1))/z`$,

```math
w_{k+1}^*\ge(1-o(1))\frac{e^{-z^2/2}}{z\sqrt{2\pi}}e^{x_k-x_k^2/(2z^2)}=(1-o(1))P(\mathrm{Bin}(n,p)\ge r)\,e^{x_k-x_k^2/(2z^2)}.\tag{3.2}
```

Multiply by $`n(1-p)/h`$ to get (3.1). All errors are bounded by quantities that do not depend on $`k`$.

**Step 3, growth.** Let $`1/e\le x_k\le5`$. Then $`x_k^2/(2z^2)\le25/\log n`$. As $`e^{x-1}\ge x`$, for large $`n`$ the second term in (3.1) is at least $`(1-\varepsilon_n)(1+\varepsilon)e^{-25/\log n}x_k\ge(1+\varepsilon/2)x_k`$. Let $`5\le x_k\le z^2/2`$. Then $`x_k-x_k^2/(2z^2)\ge\frac34x_k`$, and for large $`n`$ the second term is at least $`e^{-1}e^{3x_k/4}\ge2x_k`$. The last inequality holds at $`x=5`$ because $`e^{2.75}\gt 15`$, and $`e^{3x/4-1}/x`$ is increasing for $`x\gt 4/3`$. So $`x_k\ge1/e`$ is preserved. The value exceeds 5 after at most $`1+\log(5e)/\log(1+\varepsilon/2)`$ rounds and reaches $`z^2/2`$ after at most $`O(\log\log n)`$ further rounds. Hence $`x_{k_1}=z^2/2`$ for some $`k_1\le K-2`$, for large $`n`$.

**Step 4, two more rounds.** By (3.2) with $`x_k=z^2/2`$ and $`k=k_1`$, $`w_{k_1+1}^*\ge(1-o(1))\frac{e^{-z^2/8}}{z\sqrt{2\pi}}`$. As $`z^2=2\log n-\log r+2\theta+o(1)`$, we have $`e^{-z^2/8}\ge cn^{-1/4}r^{1/8}\ge cn^{-1/4}(\log n)^{2.5}`$. So $`w^*_{k_1+1}\ge n^{-1/4}`$ for large $`n`$. Apply Lemma 4 with $`k=k_1+1`$, $`\omega=n^{-1/4}`$ and $`\eta=\frac12`$, with $`N=n-M_{k_1+2}`$ and $`t=r+M_{k_1+2}`$. The failure probability is at most $`4(2n^{-3/4}+4(\log n)/J)=o(1)`$. With $`s_0=\lceil\frac12(N-J)n^{-1/4}\rceil\ge\frac13n^{3/4}`$, Lemma 3 gives $`w^*_{k_1+2}\ge(1-o(1))P(\mathrm{Bin}(N-s_0,p)\ge t-s_0)`$. The mean of this binomial exceeds $`t-s_0`$ by $`s_0(1-p)-\lambda-M_{k_1+2}(1+p)\ge\frac a4n^{3/4}`$ for large $`n`$, since $`\lambda+2M\le3\lambda=O(\sqrt{n\log n})`$. Its variance is at most $`n`$. By Chebyshev's inequality it is below $`t-s_0`$ with probability at most $`16a^{-2}n^{-1/2}`$. So $`w^*_{k_1+2}\ge1-\beta_n`$ with $`\beta_n\to0`$. By monotonicity in all three arguments, $`w_K(n-q,r)\ge w^*_{k_1+2}\ge1-\beta_n`$.

**Step 5, stretched exponential decay.** Fix a vertex $`y`$. Choose $`\lfloor n/q\rfloor`$ disjoint blocks $`I`$ of $`q`$ directions. For $`i\in I`$ consider the event $`W_K^r(y+e_i,[n]\setminus I)`$. Inside one block these events are independent by Lemma 2(d) and have probability at least $`1-\beta_n`$. The probability that more than $`aq/4`$ of them fail is at most $`2^q\beta_n^{aq/4}\le e^{-q}`$ as soon as $`\beta_n\le(2e)^{-4/a}`$. If this happens in no block, at least $`(1-\frac a4)(n-q)\ge(1-a)n\ge r`$ neighbours of $`y`$ are active after round $`K`$, by Lemma 2(a), and $`y`$ is active after round $`K'=K+1`$. So $`y`$ is inactive after round $`K'`$ with probability at most $`f=ne^{-q}`$.

**Step 6, all vertices.** Use Lemma 5 with $`l=2K'+3`$. The left side of (2.1) is at least $`(an/2)^l/l!`$, and $`(an/2)^l/(l!\,n^2(n+1)^{2K'})=n\,(a/2)^l(1+1/n)^{-2K'}/l!`$. As $`l=O((\log\log n)^2)`$, we have $`(2/a)^ll!=n^{o(1)}`$, so (2.1) holds for large $`n`$. Lemma 5 gives $`P_p(\text{not perc})\le2^n(n^{l+1}e^{-q})^{n^2}`$. Here $`q\ge c(\log n)^{4.75}`$ and $`(l+1)\log n=o(q)`$. So the bound tends to 0. ∎

## 4. No percolation when $`\delta\lt 1/e`$

For integers $`g_0,g_1,d\ge1`$ and $`\ell\ge2`$ put
- $`H=\{x\notin A_0:\ x`$ has at least $`r-g_0`$ neighbours in $`A_0\}`$,
- $`B_1=\{x:\ x`$ has at least $`g_1`$ neighbours in $`H\}`$,
- $`B_{j+1}=\{x:\ x`$ has at least $`d`$ neighbours in $`B_j\}`$ for $`1\le j\lt \ell`$,
- $`F=A_0\cup H\cup B_1\cup\dots\cup B_{\ell-1}`$.

**Lemma 6.** For $`1\le s\lt g_1`$ and $`\pi=(1-p)P(\mathrm{Bin}(n-s,p)\ge r-g_0-s)`$ we have $`P(x\in H)\le\pi`$ and $`P(x\in B_1)\le\bigl(\frac{n\pi}{g_1-s}\bigr)^s`$.

*Proof.* The first claim holds since $`\mathrm{Bin}(n,p)`$ is dominated by $`s+\mathrm{Bin}(n-s,p)`$. Let $`I`$ be a set of $`s`$ directions. If $`x+e_i\in H`$ for all $`i\in I`$, then $`x+e_i\notin A_0`$. The neighbours of $`x+e_i`$ are $`x`$, the $`s-1`$ sites $`x+e_i+e_j`$ with $`j\in I\setminus\{i\}`$, and the $`n-s`$ sites $`x+e_i+e_j`$ with $`j\notin I`$. At least $`r-g_0-s`$ of the last group lie in $`A_0`$. The groups for different $`i`$ are disjoint, and they are disjoint from the sites $`x+e_i`$. So $`P(x+e_i\in H\ \forall i\in I)\le\pi^s`$. If $`x\in B_1`$, at least $`\binom{g_1}s`$ sets $`I`$ have this property. By Markov's inequality $`P(x\in B_1)\le\binom ns\pi^s/\binom{g_1}s\le(\frac{n\pi}{g_1-s})^s`$, because $`\frac{n-j}{g_1-j}\le\frac n{g_1-s}`$ for $`0\le j\lt s`$. ∎

**Lemma 7.** Suppose $`d\ge\ell`$, $`P(x\in B_1)\le\beta`$ for every $`x`$, and $`\prod_{j=0}^{\ell-2}\frac{d-j}{j+1}\ge n(n+1)^4`$. Then $`P(B_\ell\ne\emptyset)\le2^n(n^{\ell-1}\beta)^n`$, and $`P(x\in B_j)\le n^{j-1}\beta`$ for $`1\le j\le\ell-1`$.

*Proof.* Let $`y\in B_j`$, $`1\le j\le\ell`$. Put $`T_0=\{y\}`$ and let $`T_{i+1}`$ be the set of vertices at distance $`i+1`$ from $`y`$ that lie in $`B_{j-i-1}`$ and are adjacent to $`T_i`$. As in Lemma 5, $`|T_{i+1}|\ge|T_i|\frac{d-i}{i+1}`$. So $`T_{j-1}\subset B_1`$ is not empty. It lies among at most $`n^{j-1}`$ vertices, which gives the second claim. For $`j=\ell`$ we get $`|T_{\ell-1}|\ge n(n+1)^4`$. The event $`x\in B_1`$ depends on $`A_0`$ in the ball of radius 2 around $`x`$, and a ball of radius 4 has at most $`(n+1)^4`$ vertices. So $`T_{\ell-1}`$ contains $`n`$ vertices with pairwise distances at least 5. For fixed vertices these events are independent. A union bound over at most $`n^{(\ell-1)n}`$ choices and over $`y`$ gives the first claim. ∎

**Lemma 8.** If $`B_\ell=\emptyset`$ and $`g_0\ge g_1-1+(\ell-1)(d-1)`$, then the final active set is contained in $`F`$.

*Proof.* Let $`x\notin F`$. Then $`x\notin A_0\cup H`$ has at most $`r-g_0-1`$ neighbours in $`A_0`$. As $`x\notin B_1`$, it has at most $`g_1-1`$ neighbours in $`H`$. For $`1\le j\le\ell-1`$ we have $`x\notin B_{j+1}`$, so it has at most $`d-1`$ neighbours in $`B_j`$. In total $`x`$ has at most $`r-1`$ neighbours in $`F`$. So no vertex outside $`F\supset A_0`$ is ever the first to become active. ∎

**Proposition L.** Fix $`\varepsilon\in(0,1)`$. If $`\delta(p)\le(1-\varepsilon)/e`$ for all large $`n`$, then $`P_p(\mathrm{perc})\to0`$, uniformly.

*Proof.* Take $`\ell=1+\lceil\log n/\log\log n\rceil`$, $`g_1=\lceil h\rceil`$, $`d=\lfloor\varepsilon h/(4\ell)\rfloor`$, $`g_0=g_1+(\ell-1)d`$ and $`s=\lfloor h^{1/2}\rfloor`$. For large $`n`$, $`g_0\le(1+\frac\varepsilon2)h`$.

*Density of $`H`$.* Let $`\kappa=\lceil r-(1+\frac\varepsilon2)h\rceil-s\le r-g_0-s`$. In Lemma 1 with $`N=n-s`$ we have $`y_0=z-(1+\frac\varepsilon2)\frac1z+O(\frac{s+1}\sigma)`$. As $`zs/\sigma=s/h\to0`$, $`y_0^2=z^2-2-\varepsilon+o(1)`$. So $`\pi\le(1+o(1))(1-p)e^{1+\varepsilon/2}P(\mathrm{Bin}(n,p)\ge r)=(1+o(1))e^{1+\varepsilon/2}\delta\frac hn\le(1+o(1))(1-\varepsilon)e^{\varepsilon/2}\frac hn`$. Since $`e^{-\varepsilon/2}\ge1-\frac\varepsilon2`$ and $`(1-\frac\varepsilon2)^2\ge1-\varepsilon`$, we have $`(1-\varepsilon)e^{\varepsilon/2}\le1-\frac\varepsilon2`$. So $`\pi\le(1-\frac\varepsilon4)\frac hn`$ for large $`n`$.

*Density of $`B_1`$.* Lemma 6 gives $`P(x\in B_1)\le\bigl(\frac{1-\varepsilon/4}{1-h^{-1/2}}\bigr)^s\le(1-\frac\varepsilon8)^s\le e^{-\varepsilon s/8}=:\beta`$ for large $`n`$.

*Layers.* By fact (iv), $`d\ge c\varepsilon(\log n)^{8.5}`$ for large $`n`$. So $`\frac{d-j}{j+1}\ge\frac{d-\ell}\ell\ge(\log n)^7`$ for $`0\le j\le\ell-2`$, and the product in Lemma 7 is at least $`(\log n)^{7(\ell-1)}\ge n^7\ge n(n+1)^4`$. As $`s\ge c(\log n)^{4.75}`$ and $`\ell\log n=O((\log n)^2)`$, Lemma 7 gives $`P(B_\ell\neq\emptyset)\le2^n(n^{\ell-1}e^{-\varepsilon s/8})^n\to0`$ and $`\sum_{j\lt \ell}P(x\in B_j)\le\ell n^{\ell-2}\beta\to0`$.

*End.* By Lemma 8, percolation implies $`B_\ell\ne\emptyset`$ or $`F=\{0,1\}^n`$. We have $`P(x\in F)\le p+\pi+o(1)\le1-\frac a2`$ for large $`n`$. The event $`x\in F`$ depends on $`A_0`$ in the ball of radius $`\ell`$ around $`x`$. For fixed $`k`$ and large $`n`$ there are $`k`$ vertices with pairwise distances larger than $`2\ell`$. So $`\limsup P_p(\mathrm{perc})\le(1-\frac a2)^k`$ for every $`k`$. ∎

## 5. Proofs of the theorems

*Theorem 3.* This is Proposition U and Proposition L with a suitable $`\varepsilon`$.

*Theorem 2.* Note that $`\theta^*`$ stays in the bounded interval $`[1-\frac12\log(2\pi)+\frac12\log a,\,1-\frac12\log(2\pi)]`$. Let $`0\lt \varepsilon\lt 1`$. For $`\theta=\theta^*-\varepsilon`$, (1.2) gives $`\delta\to e^{\varepsilon-1}\gt 1/e`$, so $`P_{p_\theta}(\mathrm{perc})\to1`$ and $`p_c\le p_\theta`$ for large $`n`$. For $`\theta=\theta^*+\varepsilon`$, $`\delta\to e^{-\varepsilon-1}\lt 1/e`$, so $`P_{p_\theta}(\mathrm{perc})\to0`$ and $`p_c\ge p_\theta`$ for large $`n`$. As $`p_\theta`$ decreases in $`\theta`$, $`|\theta_c-\theta^*|\le\varepsilon`$. The threshold for $`n`$ is uniform in $`r`$ because the estimates are. For the second form, $`\Lambda'=\Lambda+\log(1-r/n)`$ gives $`\sqrt\Lambda=\sqrt{\Lambda'}-\frac{\log(1-r/n)}{2\sqrt{\Lambda'}}+O(\Lambda^{-3/2})`$. Insert this into $`\sqrt\Lambda+\theta_c/\sqrt\Lambda`$. ∎

*Theorem 1.* Take $`n=m^2`$, $`r=m`$. The hypotheses hold with $`a=\frac12`$ for large $`m`$. Here $`\Lambda=\log(m^3)=3\log m`$, and $`a_m=\sqrt{v\Lambda}/n`$. So

```math
D_m=-\frac{\sqrt v}{n}\frac{\theta_c}{\sqrt\Lambda}=-\theta_c\sqrt{1-\tfrac1m}\,b_m.\tag{5.1}
```

As $`\theta^*=1-\frac12\log(2\pi)+\frac12\log(1-\frac1m)\to1-\frac12\log(2\pi)`$, Theorem 2 gives $`D_m/b_m\to-(1-\frac12\log(2\pi))`$. ∎

*Corollary 4.* Here $`1-\frac rn=\frac12+O(\frac1n)`$, $`\sqrt v=\frac{\sqrt n}2(1+O(\frac1{n}))`$ and $`\Lambda'=\log n+O(\frac1n)`$. The second form of Theorem 2 gives $`p_c=\frac12+O(\frac1n)-\frac1{2\sqrt n}\bigl(\sqrt{\log n}+\frac{1-\frac12\log(2\pi)+o(1)}{\sqrt{\log n}}\bigr)`$. ∎

## 6. Rigorous finite brackets

The same lemmas give rigorous bounds at single finite sizes. The parameters are in `certificate.json`. The program evaluates each condition with outward rounded interval arithmetic and exact integers.

**Proposition F1.** Let $`0\lt p\lt 1`$, let $`K\ge2`$, $`J\ge1`$, $`1\le l\le n-r`$ and $`q\ge4`$ be integers with $`4\mid q`$, let $`0\lt \eta\lt 1`$, and put $`M_k=(K-k)(J+1)+q`$. Assume $`M_1\lt n`$. Let $`\omega_1,\dots,\omega_K\in(0,1]`$ satisfy $`\omega_1\le P(\mathrm{Bin}(n-M_1,p)\ge r+M_1)`$ and, for $`1\le k\lt K`$ with $`N=n-M_{k+1}`$ and $`t=r+M_{k+1}`$,

```math
\omega_{k+1}\le(1-\nu_k)P(\mathrm{Bin}(N-s_k,p)\ge t-s_k),\quad\nu_k=\eta^{-2}\Bigl(\frac1{(N-J)\omega_k}+\xi_k+\xi_k^2\Bigr)\lt 1,
```

where $`\xi_k=\frac2J\log\frac1{\omega_k}\le1`$ and $`s_k`$ is any integer with $`0\le s_k\le(1-\eta)(N-J)\omega_k`$. Let $`\beta\ge1-\omega_K`$ and $`f=\frac nq2^q\beta^{q/4}`$. If $`\frac34q\lfloor n/q\rfloor\ge r`$, condition (2.1) holds with $`K'=K+1`$, and $`2^n(n^lf)^{n^2}\lt \frac12`$, then $`P_p(\mathrm{perc})\gt \frac12`$ and $`p_c\le p`$.

*Proof.* We show $`w_k(n-M_k,r+M_k)\ge\omega_k`$ by induction. For $`k=1`$ this is the definition. For the step, $`w_k(N-1,t+J)\ge\omega_k`$ because $`M_k=M_{k+1}+J+1`$. Lemma 4 applies because $`N-J-2=n-M_k-1\ge0`$. The event $`S\lt s_k`$ implies $`S\lt (1-\eta)(N-J)\omega_k`$. Since $`e^\xi-1\le\xi+\xi^2`$ on $`[0,1]`$, Lemma 4 bounds its probability by $`\nu_k`$. Lemma 3 holds for every integer $`0\le s_0\le N`$, so it may be used with $`s_0=s_k`$, and this finishes the step. So $`w_K(n-q,r)\ge\omega_K`$. As in Step 5, a block has fewer than $`\frac34q`$ successes with probability at most $`\binom q{q/4}\beta^{q/4}\le2^q\beta^{q/4}`$. If every block has at least $`\frac34q`$ successes, $`y`$ is active after round $`K+1`$. So $`f`$ bounds the probability of the opposite. Lemma 5 gives the result. ∎

**What the program tests for F1.** It takes for $`s_k`$ the integer part of a lower bound of $`(1-\eta)(N-J)\omega_k`$ from interval arithmetic. This can be smaller than the integer part of the number itself, and F1 allows it. The program is also more restrictive than F1. It demands $`2r\le n`$, $`l\le n/4`$, $`4M_1\le r`$ and $`q\ge16`$. The first two give $`l\le n-r`$, and the third gives $`M_1\lt n`$. The number $`\beta`$ is replaced by $`10^{-50}`$ when it is smaller, which only weakens the bound. The program bounds the left side of (2.1) from below by $`(n-r+1-l)^l/l!`$. When $`t-s_k`$ is below the mean, it bounds the binomial probability from below by Chebyshev's inequality.

**Proposition F2.** Let $`\ell\ge2`$, $`1\le s\lt g_1`$, $`d\gt \ell`$, $`g_0=g_1+(\ell-1)d`$ and $`n\ge4\ell+6`$. Let $`\pi`$ be as in Lemma 6 (or larger) and $`\beta=\min(1,(\frac{n\pi}{g_1-s})^s)`$. If $`(\frac{d-\ell}\ell)^{\ell-1}\ge n(n+1)^4`$ and

```math
\bigl(p+\pi+(\ell-1)n^{\ell-2}\beta\bigr)^2+2^n(n^{\ell-1}\beta)^n\lt \tfrac12,
```

then $`P_p(\mathrm{perc})\lt \frac12`$ and $`p_c\ge p`$.

*Proof.* Lemmas 6, 7 and 8 apply. Two vertices at distance larger than $`2\ell`$ exist and lie in $`F`$ independently, each with probability at most the bracket. ∎

**What the program tests for F2.** It also demands $`p\le\frac12`$, $`g_0+s\lt r`$ and $`r-g_0-s\gt (n-s)p`$. These are not needed for F2. They only ensure that the tail bound below can be used.

**Binomial tails in the program.** With $`u=\kappa-Np\gt 0`$ computed exactly and $`\varphi`$ from Lemma 1, $`\log P(\mathrm{Bin}(N,p)=\kappa)=-Np\,\varphi(\frac u{Np})-N(1-p)\varphi(-\frac u{N(1-p)})-\frac12\log\frac{2\pi\kappa(N-\kappa)}N+R`$. By Robbins' form of Stirling's formula, $`e^{1/(12j+1)}\lt j!/(\sqrt{2\pi j}(j/e)^j)\lt e^{1/(12j)}`$, the number $`R`$ lies between $`\frac1{12N+1}-\frac1{12\kappa}-\frac1{12(N-\kappa)}`$ and $`\frac1{12N}-\frac1{12\kappa+1}-\frac1{12(N-\kappa)+1}`$. For $`|t|\le\frac1{100}`$, $`\varphi(t)=\sum_{i\ge2}\frac{(-t)^i}{i(i-1)}`$ is summed up to $`i=8`$. The rest is at most $`\frac{|t|^9}{72}\sum_{i\ge0}|t|^i\le\frac{2|t|^9}{72}`$. The tail is split into blocks of length $`g`$. In a block that starts at $`\kappa+j`$, all ratios are between $`1-\tau_{j+g-1}`$ and $`1-\tau_j`$, because $`\tau`$ is increasing. So the block sum divided by its first term is at most $`\frac{1-(1-\tau_j)^g}{\tau_j}\le\frac{1-e^{-g(\tau_j+\tau_j^2)}}{\tau_j}`$ for $`\tau_j\le\frac12`$. It is at least $`\frac{1-(1-\tau)^g}{\tau}\ge\frac{1-e^{-g\tau}}\tau`$ with $`\tau=\tau_{j+g-1}`$. The upper bound ends with a geometric series, and the lower bound drops the rest.

**Results.** The enclosures below are rounded outward. For $`r=\sqrt n=m`$, (5.1) gives $`D_m=-\theta_c\sqrt{1-1/m}\,b_m`$, so $`D_m\lt 0`$ in every one of these cases.

| $`n`$ | $`r`$ | $`\theta_c`$ lies in | $`\theta^*`$ (rounded) |
|---|---|---|---|
| $`10^{60}`$ | $`10^{30}`$ | $`[0.06669, 0.08380]`$ | $`0.08106`$ |
| $`10^{80}`$ | $`10^{40}`$ | $`[0.07191, 0.07985]`$ | $`0.08106`$ |
| $`10^{120}`$ | $`10^{60}`$ | $`[0.07923, 0.08046]`$ | $`0.08106`$ |
| $`10^{200}`$ | $`10^{100}`$ | $`[0.07971, 0.08094]`$ | $`0.08106`$ |
| $`10^{600}`$ | $`10^{300}`$ | $`[0.08020, 0.08131]`$ | $`0.08106`$ |
| $`10^{2000}`$ | $`10^{1000}`$ | $`[0.08048, 0.08152]`$ | $`0.08106`$ |
| $`5\cdot10^{60}`$ | $`10^{60}`$ | $`[-0.03461, -0.03343]`$ | $`-0.03051`$ |
| $`10^{200}`$ | $`10^{60}`$ | $`[0.07989, 0.08095]`$ | $`0.08106`$ |
| $`2\cdot10^{40}`$ | $`10^{40}`$ | $`[-0.27915, -0.27063]`$ | $`-0.26551`$ |
| $`2\cdot10^{60}`$ | $`10^{60}`$ | $`[-0.26991, -0.26880]`$ | $`-0.26551`$ |
| $`2\cdot10^{200}`$ | $`10^{200}`$ | $`[-0.26723, -0.26612]`$ | $`-0.26551`$ |

For $`r=n/2`$ define $`\kappa_n`$ by $`p_c=\frac12-\frac12\sqrt{\frac{\log n}n}-\frac{\kappa_n}{\sqrt{n\log n}}`$. By Corollary 4, $`\kappa_n\to\frac{2-\log(2\pi)}4=0.04053073\ldots`$ The certificates give these enclosures of $`\kappa_n`$: $`[0.03391, 0.03815]`$ at $`n=2\cdot10^{40}`$, $`[0.03845, 0.03901]`$ at $`n=2\cdot10^{60}`$, $`[0.03971, 0.04027]`$ at $`n=2\cdot10^{200}`$.

## 7. Comparison with earlier results

- **Zhu, arXiv:2610.26615, Theorem 1**, is the closest earlier result. It gives the first two terms for $`\log n\ll r\le(1-a)n`$, that is $`\theta_c=o(\Lambda)`$ in our notation. Question 1 there asks for the third term and says "we do not even have a conjecture regarding the form of the third-order term". Theorem 2 answers it for $`r\ge(\log n)^{20}`$. The heuristic in the introduction of that paper balances the first round against the full deficit $`\lambda`$. It would give an additional term with $`\log z`$. This term is not there. The first round need not cover the full deficit. About $`h=\lambda/z^2`$ new neighbours are enough to start the feedback over the following rounds.
- **Koval and Peres, arXiv:2611.33087, Section 4**, is the closest method. For threshold $`d`$ on tori of degree $`2d`$ at densities bounded away from 0, they prove an error $`O((d\log d)^{-1/2})`$ after the second term, by a layered closed set and an exponential recursion for the number of helpers. Our two sections have the same general plan. New here are the vanishing density, the sharp value $`1/e`$ on both sides, and hence the constant. The tool that makes the upper side sharp is Lemma 4.
- **Majority case.** Balogh, Bollobás and Morris (arXiv:math/0702373, Theorem 1 and Conjecture 1) place the coefficient $`\mu`$ of $`\frac{\log\log n}{\sqrt{n\log n}}`$ in $`[-2,\frac12]`$ and conjecture $`\mu=\frac12`$. Collares, Erde, Geisler and Kang (arXiv:2507.06597, Theorem 1.5) improve the lower end to $`-\frac14`$. Corollary 4 gives $`\mu=0`$. This contradicts Conjecture 1, and it is consistent with the proven range $`[-\frac14,\frac12]`$. For even $`n`$ the value $`\mu=0`$ already follows from Theorem 4.1 of Koval and Peres at side length 4, because the cycle of length 4 is $`Q_2`$. This is our reading, that paper does not state it. New in Corollary 4 is the constant.

## 8. What stays open

- The range $`\log n\ll r\lt (\log n)^{20}`$. The exponent 20 is not optimised. Below about $`(\log n)^3`$ the Gaussian form of the tail in Lemma 1 fails ($`z^3/\sigma`$ no longer tends to 0), so we expect a different form of the expansion there.
- The next term. The proof gives no rate for the $`o(1)`$. The certificates only bound it at single sizes.
- The certificates start at $`m=10^{30}`$. Nothing is certified for moderate or small $`m`$, and the asymptotic theorems do not say from which $`m`$ on the sign is negative. A mean field computation (not a proof) suggests that $`D_m`$ is positive for $`m`$ below a few million. Simulations of small cubes can therefore not show the asymptotic sign.
