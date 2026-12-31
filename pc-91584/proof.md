# The low-intensity time constant of random interlacements in every dimension $`d\ge5`$

## 0. Statement, conventions, plan

Fix $`d\ge5`$. All constants $`C,c\gt 0`$ depend only on $`d`$ unless indices show more, and may change from line to line. $`S`$ is simple symmetric nearest-neighbour walk on $`\mathbb Z^d`$, $`P_x`$ its law from $`x`$, $`p_j(x)=P_0(S_j=x)`$, $`G(x)=\sum_{j\ge0}p_j(x)`$. For integers $`i\le j`$, $`R[i,j]=\{S_i,\dots,S_j\}`$ and $`\mathcal G[i,j]`$ is the graph with vertex set $`R[i,j]`$ and the edges traversed between times $`i`$ and $`j`$. $`|\cdot|`$ is the Euclidean norm on vectors and the number of elements on finite sets. $`B(x,r)`$ is the closed Euclidean ball, intersected with $`\mathbb Z^d`$ when it is used as a set of vertices. For finite $`K`$, $`e_K(x)=P_x(S_k\notin K\ \forall k\ge1)`$ for $`x\in K`$, $`e_K=0`$ off $`K`$, and $`\mathrm{cap}(K)=\sum_x e_K(x)`$.

$`D_u`$ is the graph distance in the interlacement graph at level $`u`$ (visited vertices, traversed edges), $`[x]_u`$ is the visited vertex nearest to $`x`$, and $`\rho_u`$ is the function with

```math
n^{-1}D_u([0]_u,[nz]_u)\to\rho_u(z)\quad\text{almost surely, } z\in\mathbb Z^d. \tag{0.1}
```

Existence of $`\rho_u`$ is known (Hernandez-Torres, Li, Procaccia, Shiraishi, arXiv 2612.01051, eq. (1)) and is part of the question. In the notation of the question $`a_d(u)=\rho_u(e_1)`$. Almost sure connectedness of the graph is also known and is part of the question.

Define two constants of one single walk,

```math
\gamma=\gamma_d=\lim_{N\to\infty}\frac1N E\big[d_{\mathcal G[0,N]}(S_0,S_N)\big],\qquad \kappa=\kappa_d=\lim_{N\to\infty}\frac1N E\big[\mathrm{cap}(R[0,N])\big].
```

Lemmas 2.1 and 3.1 show that both limits exist and lie in $`(0,1]`$.

**Theorem.** For every $`d\ge5`$,

```math
\lim_{u\downarrow0}\ \sup_{|v|=1}\Big|\sqrt u\,\rho_u(v)-\frac{\gamma_d}2\sqrt{\frac d{\kappa_d}}\Big|=0 .
```

In particular $`\lim_{u\downarrow0}\sqrt u\,a_d(u)=\frac{\gamma_d}{2}\sqrt{d/\kappa_d}\in(0,\infty)`$.

**Scales.** Throughout $`n=n_u=1/(\kappa u)`$ (a real number), $`\varsigma=\sqrt d/2`$ and

```math
H=H_u=\varsigma\gamma\sqrt n ,\qquad\text{so that}\qquad \sqrt u\,H_u=\frac\gamma2\sqrt{\frac d\kappa}. \tag{0.2}
```

So the theorem says $`\rho_u(v)/H_u\to1`$ uniformly.

**Idea.** A piece of $`n`$ steps of a trajectory has capacity close to $`\kappa n=1/u`$, so it is met by a Poisson number of mean close to 1 of other trajectories. At each contact two new arms start. In the time unit $`n`$ and the space unit $`\sqrt n`$ the arms are Brownian motions with covariance $`tI/d`$, and one particle is replaced by three at rate one. The mean growth is $`e^{2t}`$. The speed of this branching Brownian motion is $`\min_{\vartheta\gt 0}(\vartheta/(2d)+2/\vartheta)=2/\sqrt d=1/\varsigma`$, attained at $`\vartheta=2\sqrt d`$. Following an arm for one time unit costs $`\gamma n`$ steps in the graph. So distance $`\sqrt n`$ costs $`\varsigma\gamma n`$, which is (0.2). Sections 6 to 10 prove the upper bound and Sections 11 to 18 the lower bound.

**Directions.** For the question itself, that is for $`v=e_1`$, only the existence of the limit (0.1) for $`z=e_1`$ is used. For the uniform statement we need that $`\rho_u`$ extends to a continuous function on $`\mathbb R^d`$ that is homogeneous under positive factors. This is stated after eq. (1) of arXiv 2612.01051. It also follows from (0.1). Clearly $`\rho_u(kz)=k\rho_u(z)`$ for integers $`k\ge1`$. By the triangle inequality $`D_u([0]_u,[n(z+z')]_u)\le D_u([0]_u,[nz]_u)+D_u([nz]_u,[nz+nz']_u)`$. By translation invariance the last term divided by $`n`$ tends to $`\rho_u(z')`$ in probability. So $`\rho_u(z+z')\le\rho_u(z)+\rho_u(z')`$, and $`|\rho_u(z)-\rho_u(z')|\le C(u)|z-z'|`$ with $`C(u)=\sqrt d\max_i\max(\rho_u(e_i),\rho_u(-e_i))`$. The homogeneous extension to $`\mathbb Q^d`$ has the same Lipschitz constant, so it extends to $`\mathbb R^d`$.

It therefore suffices to prove the bounds for unit vectors $`v=z/|z|`$ with $`z\in\mathbb Z^d\setminus\{0\}`$, uniformly. They are dense in the unit sphere, and $`e_1`$ is one of them. For such $`v`$ and fixed $`u`$,

```math
\Lambda^{-1}D_u([0]_u,[\Lambda v]_u)\to\rho_u(v)\quad\text{in probability as the real number }\Lambda\to\infty. \tag{0.3}
```

Indeed let $`k=\lfloor\Lambda/|z|\rfloor`$. Then $`|\Lambda v-kz|\le|z|`$, and $`D_u([kz]_u,[\Lambda v]_u)`$ is at most the maximum of $`D_u([kz]_u,[kz+y]_u)`$ over the finitely many possible projections of points $`kz+y`$ with real $`|y|\le|z|`$. (All these projections lie in $`B(kz,2|z|+\mathrm{dist}(kz,\mathcal I^u))`$, where $`\mathcal I^u`$ is the set of visited vertices.) By translation invariance the law of this maximum does not depend on $`k`$, and it is finite because the graph is connected. So it is $`o(\Lambda)`$ in probability, and (0.1) gives (0.3).

## 1. Facts on the walk and on capacity

**(1.1)** $`\sup_xp_j(x)\le C(j+1)^{-d/2}`$. By Fourier inversion the left side is at most the average of $`|\varphi|^j`$ over the torus, $`\varphi(t)=\frac1d\sum_l\cos t_l`$. Near its two points of modulus one ($`t=0`$ and $`t=(\pi,\dots,\pi)`$) one has $`|\varphi|\le1-c|t-t_0|^2`$, and elsewhere $`|\varphi|\le1-c`$.

**(1.2)** $`P_0(\max_{i\le j}|S_i|\ge\lambda)\le2d\exp(-\lambda^2/(2dj))`$ for $`j\ge1`$. If $`|S_i|\ge\lambda`$, some coordinate has modulus at least $`\lambda/\sqrt d`$. Each coordinate is a martingale with increments bounded by one, so the maximal form of the Azuma-Hoeffding inequality applies.

**(1.3)** $`G(x)\le C(1+|x|)^{2-d}`$. Let $`x\neq0`$, $`j\ge1`$, and split $`j`$ steps into two parts of $`\lfloor j/2\rfloor`$ and $`\lceil j/2\rceil`$ steps. One part has displacement at least $`|x|/2`$. Bound its probability by (1.2) and the transition probability of the other part by (1.1). This gives $`p_j(x)\le Cj^{-d/2}\exp(-c|x|^2/j)`$, and the sum over $`j\ge1`$ is at most $`C|x|^{2-d}`$.

**(1.4)** Last exit. For finite $`K`$, $`k\ge0`$ and any $`x`$,

```math
P_x(S_j\in K\text{ for some }j\ge k)=\sum_{y\in K}\sum_{j\ge k}P_x(S_j=y)e_K(y),
```

by decomposing at the last visit to $`K`$, which is finite by transience. By (1.1) the probability is at most $`C\,\mathrm{cap}(K)k^{1-d/2}`$ for $`k\ge1`$. By (1.3), with $`k=0`$, it is at most $`C\,\mathrm{cap}(K)\,\mathrm{dist}(x,K)^{2-d}`$ for $`x\notin K`$.

**(1.5)** $`\mathrm{cap}`$ is translation invariant, $`\mathrm{cap}(K)\le|K|`$, and $`\mathrm{cap}(K)\ge1/G(0)`$ for $`K\ne\emptyset`$. If $`K'\subset K`$ then $`e_K\le e_{K'}`$ on $`K'`$. The measure $`\nu`$ of Section 4 satisfies $`\nu(H_K)=\mathrm{cap}(K)`$, where $`H_K`$ is the set of trajectories that meet $`K`$. So $`\mathrm{cap}`$ is monotone and subadditive.

**(1.6)** $`cL^{d-2}\le\mathrm{cap}(B(x,L))\le CL^{d-2}`$ for $`x\in\mathbb R^d`$ and $`L\ge C`$. Put $`K=B(x,L)`$. By (1.4) with $`k=0`$, $`|K|=\sum_{z\in K}P_z(\text{hit }K)=\sum_ye_K(y)\sum_{z\in K}G(z-y)\le\mathrm{cap}(K)\,CL^2`$ by (1.3). This is the lower bound. For the upper bound sum over $`z\in B(x,3L)`$. For $`y\in K`$, $`\sum_{z\in B(x,3L)}G(z-y)`$ is the expected time spent in $`B(x,3L)`$ from $`y`$. Since $`E_y|S_j-y|^2=j`$, the walk is within $`2L`$ of $`y`$ at each time $`j\le2L^2`$ with probability at least $`1/2`$. So this expected time is at least $`cL^2`$, and $`\mathrm{cap}(K)cL^2\le|B(x,3L)|\le CL^d`$.

**(1.7)** Reversal. The measure $`\sum_{x\in\mathbb Z^d}P_x`$ on paths of $`j`$ steps is invariant under time reversal, and so is the graph $`\mathcal G[0,j]`$.

## 2. The graph metric of one walk

Write $`d_N`$ for the metric of $`\mathcal G[0,N]`$ and $`\alpha_N=E[d_N(S_0,S_N)]`$.

**Lemma 2.1.** $`\gamma=\lim\alpha_N/N=\inf_N\alpha_N/N`$ exists and $`0\lt \gamma\le1`$.

*Proof.* Joining a path in $`\mathcal G[0,N]`$ and one in $`\mathcal G[N,N+M]`$ gives $`\alpha_{N+M}\le\alpha_N+\alpha_M`$. Fekete's lemma gives the limit, and $`\alpha_1=1`$. For positivity call $`j\in\{0,\dots,N-1\}`$ a cut index if $`R[0,j]\cap R[j+1,N]=\emptyset`$. Every edge of $`\mathcal G[0,N]`$ other than $`\{S_j,S_{j+1}\}`$ then has both ends in $`R[0,j]`$ or both in $`R[j+1,N]`$. So every path from $`S_0`$ to $`S_N`$ uses the edge $`\{S_j,S_{j+1}\}`$. For cut indices $`j\lt j'`$ these edges differ, since $`S_j,S_{j+1}\in R[0,j']`$ and $`S_{j'+1}\notin R[0,j']`$. Hence $`d_N(S_0,S_N)`$ is at least the number of cut indices, and $`\alpha_N\ge Np_*`$ with

```math
p_*=P\big(S^+[1,\infty)\cap S^-[0,\infty)=\emptyset\big)
```

for two independent walks $`S^\pm`$ from $`0`$.

We show $`p_*\gt 0`$. Let $`L\ge1`$ and let $`F_L`$ be the event that the first $`L`$ steps of $`S^+`$ all equal $`e_1`$ and those of $`S^-`$ all equal $`-e_1`$. It has probability $`(2d)^{-2L}\gt 0`$. Given $`F_L`$, the walks continue from $`\pm Le_1`$ as independent walks. The continuation of $`S^+`$ meets $`\{-le_1:0\le l\le L\}`$ with probability at most $`(L+1)CL^{2-d}`$ by (1.3). The continuation of $`S^-`$ meets $`\{le_1:1\le l\le L\}`$ with probability at most $`LCL^{2-d}`$. The two continuations meet with probability at most

```math
\sum_{i,j\ge0}p_{i+j}(2Le_1)=\sum_{k\ge2L}(k+1)p_k(2Le_1)\le C\sum_{k\ge2L}(k+1)^{1-d/2}\le CL^{2-d/2}.
```

Here $`p_k(2Le_1)=0`$ for $`k\lt 2L`$ was used. All three bounds tend to zero because $`d\ge5`$. The straight parts $`\{le_1:1\le l\le L\}`$ and $`\{-le_1:0\le l\le L\}`$ are disjoint. For $`L`$ large the conditional probability of no intersection is at least $`1/2`$. $`\square`$

**Lemma 2.2.** $`\max_{0\le i\le j\le N}|d_N(S_i,S_j)-\gamma(j-i)|/N\to0`$ in probability.

*Proof.* Let $`m'=\lfloor\sqrt N\rfloor`$. Cut $`[0,N]`$ into consecutive intervals of $`m'`$ steps and a last one of fewer steps. Let $`X_k`$ be the endpoint distance in the graph of the $`k`$-th complete interval. The $`X_k`$ are independent, lie in $`[0,m']`$ and have mean $`\alpha_{m'}`$. Let $`F(i)`$ be the sum of $`X_k`$ over the intervals completed by time $`i`$. Since $`\alpha_{m'}/m'\to\gamma`$, $`\max_i|EF(i)-\gamma i|=o(N)`$. The variance of $`F(N)`$ is at most $`(N/m')m'^2=o(N^2)`$. By Kolmogorov's maximal inequality $`\max_i|F(i)-\gamma i|=o(N)`$ in probability. The variable $`A=F(N)+m'-d_N(S_0,S_N)`$ is nonnegative by concatenation, and $`EA=\gamma N+o(N)-\alpha_N=o(N)`$. So $`A=o(N)`$ in probability.

For $`i\le j`$, following the walk on incomplete intervals and shortest paths on complete ones gives $`d_N(S_i,S_j)\le F(j)-F(i)+2m'`$. Apply this to $`(0,i)`$ and $`(j,N)`$ too. The triangle inequality gives

```math
d_N(S_i,S_j)\ge d_N(S_0,S_N)-d_N(S_0,S_i)-d_N(S_j,S_N)\ge F(j)-F(i)-A-3m'.
```

Here $`d_N(S_0,S_N)=F(N)+m'-A`$ was inserted. These two bounds prove the lemma. $`\square`$

## 3. The capacity of the range

Let $`b_N=E[\mathrm{cap}(R[0,N])]`$ and $`\beta_N=2b_N-b_{2N}`$.

**Lemma 3.1.**
(a) $`\kappa=\lim b_N/N=\inf_{N\ge1}b_N/N`$ exists and $`0\lt \kappa\le1`$. Moreover $`\beta_N\ge0`$ and $`\beta_N=o(N)`$.
(b) $`\mathrm{cap}(R[0,N])/N\to\kappa`$ in $`L^1`$.
(c) For every $`\xi\in(0,1)`$ there are $`c_\xi\gt 0`$ and $`N_\xi`$ with $`P(\mathrm{cap}(R[0,N])\gt (1+\xi)\kappa N)\le e^{-c_\xi N}`$ for $`N\ge N_\xi`$.

*Proof.* (a) Since $`R[0,N+M]=R[0,N]\cup R[N,N+M]`$, subadditivity and translation invariance give $`b_{N+M}\le b_N+b_M`$. So the limit exists, equals the infimum, and $`\beta_N\ge0`$. $`\beta_N/N\to2\kappa-2\kappa=0`$. As $`b_N\le N+1`$, $`\kappa\le1`$. For positivity let $`K`$ be finite and $`\mu`$ a probability measure on $`K`$. By (1.4) with $`k=0`$, $`\sum_yG(x-y)e_K(y)=1`$ for $`x\in K`$. The form $`\langle f,g\rangle=\sum f(x)G(x-y)g(y)`$ is nonnegative definite on finitely supported functions, because $`G`$ is a sum over $`j\ge0`$ of the operators $`\Pi^{2j}(1+\Pi)`$, where $`\Pi`$ is the symmetric transition operator with spectrum in $`[-1,1]`$. So Cauchy-Schwarz gives $`1=\langle\mu,e_K\rangle\le\langle\mu,\mu\rangle^{1/2}\langle e_K,e_K\rangle^{1/2}=\langle\mu,\mu\rangle^{1/2}\mathrm{cap}(K)^{1/2}`$. Take $`K=R[0,N]`$ and for $`\mu`$ the empirical measure of $`S_0,\dots,S_N`$. With $`Q=\sum_{i,j=0}^NG(S_i-S_j)`$ this reads $`\mathrm{cap}(R[0,N])\ge(N+1)^2/Q`$. Now

```math
EQ=\sum_{i,j}\sum_{k\ge0}p_{|i-j|+k}(0)\le2(N+1)\sum_{l\ge0}\sum_{k\ge0}p_{l+k}(0)=2(N+1)\sum_{r\ge0}(r+1)p_r(0)\le C(N+1),
```

because $`\sum(r+1)^{1-d/2}\lt \infty`$. By Jensen's inequality $`b_N\ge(N+1)^2/EQ\ge c(N+1)`$.

(c) Choose $`\ell`$ with $`b_\ell\le(1+\xi/4)\kappa\ell`$ and write $`N=J\ell+r`$, $`0\le r\lt \ell`$. By subadditivity $`\mathrm{cap}(R[0,N])\le\sum_{k=1}^JX_k+\ell+1`$, where the $`X_k\in[0,\ell+1]`$ are independent copies of $`\mathrm{cap}(R[0,\ell])`$. Hoeffding's inequality bounds the probability of $`\sum X_k\gt Jb_\ell+\frac\xi4\kappa J\ell`$ by $`\exp(-2J(\xi\kappa\ell/4)^2/(\ell+1)^2)`$. Off this event the capacity is at most $`(1+\xi/2)\kappa N+\ell+1\le(1+\xi)\kappa N`$ for large $`N`$.

(b) $`X=\mathrm{cap}(R[0,N])/N`$ is at most 2 and has mean tending to $`\kappa`$. By (c), $`E(X-\kappa)_+\to0`$. Hence $`E|X-\kappa|=2E(X-\kappa)_+-E(X-\kappa)\to0`$. $`\square`$

## 4. The interlacement process

$`\nu`$ is the intensity measure at level one on doubly infinite transient nearest-neighbour trajectories modulo time shift (Sznitman, Ann. of Math. 171 (2010), arXiv 0704.2560, Theorem 1.1). The process at level $`u`$ is Poisson with intensity $`u\nu`$. Its defining property is the entrance law: $`\nu(H_K)=\mathrm{cap}(K)`$, and under $`\nu(\cdot\,|\,H_K)`$, rooted at the first visit $`X`$ to $`K`$, one has $`P(X=x)=e_K(x)/\mathrm{cap}(K)`$. Given $`X`$, the future is an ordinary walk, and the reversed past is an independent walk from $`X`$ conditioned never to return to $`K`$ after time zero. The restriction of this process to a finite set $`A`$ is exactly the local description in the question.

**(4.1)** Occupation formula. For measurable $`\Phi\ge0`$ on one-sided paths, $`\int\sum_{i\in\mathbb Z}\Phi(w(i+\cdot))\,d\nu(w)=\sum_xE_x[\Phi(S)]`$. It suffices to take $`\Phi`$ supported on paths from one site $`x`$. Trajectories through $`x`$ have mass $`e_{\{x\}}(x)=1/G(0)`$. From the first visit the expected number of visits is $`G(0)`$, and by the Markov property the future of each visit is an ordinary walk.

**Lemma 4.2.** (a) If $`A,F`$ are finite, nonempty and at distance $`r\gt 0`$, then $`\nu(H_A\cap H_F)\le Cr^{2-d}\mathrm{cap}(A)\mathrm{cap}(F)`$.
(b) Let $`K`$ be finite and $`V`$ the range of an ordinary walk with at most $`N`$ steps from an arbitrary site. Then $`E[\nu(H_K\cap H_V)]\le\sqrt{\mathrm{cap}(K)\beta_N}`$.

*Proof.* (a) Split by the set that is visited first. If it is $`A`$, root at the first entrance to $`A`$. The future is an ordinary walk from a site of $`A`$, and it hits $`F`$ with probability at most $`Cr^{2-d}\mathrm{cap}(F)`$ by (1.4). The other case is symmetric.
(b) By monotonicity let the walk have exactly $`N`$ steps from $`y`$. Put $`\pi(w)=P_y(w\text{ meets }R[0,N])`$ for a trajectory $`w`$. For two independent copies $`V_1,V_2`$ of the range from $`y`$, Tonelli's theorem gives

```math
\int\pi^2d\nu=E[\nu(H_{V_1}\cap H_{V_2})]=E[\mathrm{cap}(V_1)+\mathrm{cap}(V_2)-\mathrm{cap}(V_1\cup V_2)]=2b_N-b_{2N}.
```

For the last step, the reversed first walk followed by the second is a $`2N`$-step walk up to translation. Then $`E[\nu(H_K\cap H_V)]=\int_{H_K}\pi\,d\nu\le\nu(H_K)^{1/2}(\int\pi^2d\nu)^{1/2}`$. $`\square`$

Since $`\beta_N=o(N)`$, part (b) gives for all fixed $`C_0,C_0'`$

```math
\sup\{u\,E[\nu(H_K\cap H_V)]:\ u\,\mathrm{cap}(K)\le C_0,\ N\le C_0'n\}\to0\qquad(u\downarrow0). \tag{4.2}
```

(For $`N\le C_0'n`$ enlarge the walk to $`\lfloor C_0'n\rfloor`$ steps.)

## 5. Avoidance sums and the past of an entering trajectory

For finite nonempty $`A`$ let $`a=\mathrm{cap}(A)`$, $`a_i=a_i(A)=\sum_{x\in A}P_x(S[1,i]\cap A=\emptyset)`$ for $`i\ge0`$ (so $`a_0=|A|`$), and $`q=q(A)=\lceil C_1a^{2/(d-2)}\rceil`$.

**Lemma 5.1.** With $`C_1`$ large enough, for all $`i\ge0`$:
(a) $`\sum_{j=0}^ia_j=\sum_zP_z(S[0,i]\cap A\ne\emptyset)\le2(i+q+1)a`$, and $`a_i\le2\big(1+\frac q{i+1}\big)a`$.
(b) $`0\le a_i-a\le C\big(1+\frac qi\big)a^2i^{1-d/2}`$ for $`i\ge1`$.

*Proof.* (a) Let $`h`$ be the first hitting time of $`A`$, time zero included. By reversal $`P_z(h=j)=\sum_{x\in A}P_x(S_j=z,\ S[1,j]\cap A=\emptyset)`$. Summing over $`z`$ gives $`\sum_zP_z(h=j)=a_j`$ and the first equality. By (1.4) and $`a\ge1/G(0)`$ we can choose $`C_1`$ so that from every site the probability of a visit to $`A`$ at a time at least $`q`$ is at most $`1/2`$. By the strong Markov property at $`h`$, given $`h\le i`$ the last visit to $`A`$ is before time $`i+q`$ with probability at least $`1/2`$. By the last-exit decomposition,

```math
\tfrac12\sum_zP_z(h\le i)\le\sum_z\sum_{j=0}^{i+q}\sum_{x\in A}P_z(S_j=x)e_A(x)=(i+q+1)a .
```

Since $`a_j`$ is nonincreasing, $`(i+1)a_i\le\sum_{j\le i}a_j`$.
(b) $`a_i-a=\sum_{x\in A}P_x(S[1,i]\cap A=\emptyset,\ S[i+1,\infty)\cap A\neq\emptyset)`$. Keep only avoidance up to $`\lfloor i/2\rfloor`$ and use the Markov property at that time and (1.4). The sum is at most $`a_{\lfloor i/2\rfloor}\,Ca(i/2)^{1-d/2}`$. Insert (a). $`\square`$

**Lemma 5.2.** Put $`m_0=\lceil u^{-5/6}\rceil`$. Fix $`C_0`$ and let $`|A|\le C_0/u`$. Let $`U_j`$, $`j\ge0`$, be the reversed past from the entrance $`X=U_0`$ of a trajectory of law $`\nu(\cdot|H_A)`$. There are errors $`\epsilon_u\to0`$ depending only on $`C_0,d,u`$ such that
(a) the law of $`(U_j)_{j\ge0}`$ is within total variation distance $`\epsilon_u`$ of the law of a path that agrees with $`U`$ up to $`m_0`$ and then has ordinary walk increments independent of $`U[0,m_0]`$,
(b) $`P(\max_{j\le m_0}|U_j-X|\gt u^{-11/24})\le\epsilon_u`$.
The future of the trajectory is, given $`X`$, an ordinary walk independent of all this.

*Proof.* The law of $`U`$ is $`a^{-1}\sum_{x\in A}P_x(\cdot,\ S[1,\infty)\cap A=\emptyset)`$. (a) Let $`\psi(y)=P_y(S[1,\infty)\cap A=\emptyset)`$. Relative to $`a^{-1}\sum_{x\in A}P_x`$ restricted to $`\{S[1,m_0]\cap A=\emptyset\}`$ the true law has density $`1\{S(m_0,\infty)\cap A=\emptyset\}`$ and the modified law has density $`\psi(S_{m_0})`$. The conditional mean of the absolute difference given the first $`m_0`$ steps is $`2\psi(1-\psi)\le2(1-\psi)`$. So the total variation distance is at most $`a^{-1}\sum_{x\in A}P_x(S[1,m_0]\cap A=\emptyset,\ S(m_0,\infty)\cap A\ne\emptyset)=(a_{m_0}-a)/a`$. As $`a\le|A|\le C_0/u`$ and $`2/(d-2)\le2/3\lt 5/6`$, $`q(A)\le m_0`$ for small $`u`$. Lemma 5.1(b) bounds the distance by $`Cam_0^{1-d/2}\le CC_0u^{\frac56(\frac d2-1)-1}\le CC_0u^{1/4}`$.
(b) Drop the avoidance condition. The probability is at most $`a^{-1}|A|\,2d\exp(-u^{-11/12}/(2dm_0))\le CC_0u^{-1}\exp(-cu^{-1/12})`$. $`\square`$

The point of the exponents is that $`m_0=o(n)`$, so the prefix costs $`o(n)`$ steps and has capacity at most $`m_0+1=o(1/u)`$, and its displacement is $`o(\sqrt n)`$.

# Upper bound

## 6. Short open paths in planar site percolation

**Lemma 6.1.** For every $`\eta\gt 0`$ there is $`q_\eta\in(0,1)`$ such that the following holds for every $`q\le q_\eta`$ and every $`L\ge1`$. If the sites of $`\mathbb Z^2`$ are independently open with probability at least $`1-q`$, then with probability at least $`1/2`$ there is a nearest-neighbour path of open sites from $`(0,0)`$ to $`(L,0)`$ with at most $`(1+\eta)L`$ steps.

*Proof.* Two sites are *-adjacent if they differ by at most one in both coordinates.

*Step 1, a deterministic fact.* Let $`\mathcal C\subset\mathbb Z^2`$ be finite, nonempty and *-connected, $`E`$ the infinite nearest-neighbour component of $`\mathbb Z^2\setminus\mathcal C`$, and $`\partial`$ the set of sites of $`E`$ that are *-adjacent to a site of $`\mathcal C`$. Then $`\partial`$ is connected by nearest-neighbour steps.

Let $`E^c=\mathbb Z^2\setminus E`$. It consists of $`\mathcal C`$ and the finite components of $`\mathbb Z^2\setminus\mathcal C`$. Each of these is adjacent to $`\mathcal C`$, so $`E^c`$ is *-connected. A site of $`E^c`$ that is a nearest neighbour of a site of $`E`$ belongs to $`\mathcal C`$. Suppose $`\partial=\partial_1\cup\partial_2`$ with $`\partial_1,\partial_2`$ disjoint, nonempty and without nearest-neighbour edges between them. Let $`\Gamma`$ be the graph on $`\mathbb Z^2`$ with all nearest-neighbour edges and all diagonal edges between two sites of $`E^c`$. Let $`\mathcal B`$ be the set of edges of $`\Gamma`$ between $`E`$ and $`E^c`$. They are nearest-neighbour edges, and their ends in $`E`$ lie in $`\partial`$. Let $`\mathcal B_i`$ be the set of those with end in $`\partial_i`$. The cycle space of $`\Gamma`$ over the field of two elements is generated by the unit squares and the triangles made of one diagonal edge and two nearest-neighbour edges, because the unit squares generate the cycle space of the nearest-neighbour graph and each diagonal can be exchanged for two nearest-neighbour edges. We claim that each generator has an even number of edges in $`\mathcal B_1`$.

- A triangle has its two diagonal corners in $`E^c`$. If its third corner is in $`E^c`$, no edge counts. If the third corner is in $`E`$, both nearest-neighbour edges share this end, so both or none lie in $`\mathcal B_1`$.
- For a unit square, list its corners cyclically. If all corners are on one side, no edge counts. If exactly one corner is in $`E`$, its two edges share it. If two opposite corners are in $`E`$, each of them carries two edges of $`\mathcal B`$. If the corners in $`E`$ are two adjacent or three consecutive ones, then all of them are in $`\partial`$, since every other corner of the square that lies in $`E^c`$ is a nearest neighbour of a corner in $`E`$, hence lies in $`\mathcal C`$, and is *-adjacent to all corners. They are joined by nearest-neighbour edges, so they belong to the same $`\partial_i`$, and the two edges of $`\mathcal B`$ lie in the same $`\mathcal B_i`$.

A set of edges that meets every cycle in an even number of edges is a cut: the vertices have a two-colouring such that exactly the edges in $`\mathcal B_1`$ join different colours. $`E`$ is connected in $`\Gamma`$ without edges of $`\mathcal B`$, and so is $`E^c`$. So each of $`E`$ and $`E^c`$ has one colour, and $`\mathcal B_1=\emptyset`$ or $`\mathcal B_1=\mathcal B`$. In the second case $`\mathcal B_2=\emptyset`$. Let $`\mathcal B_i=\emptyset`$ and take $`x\in\partial_i`$. Then $`x`$ has no nearest neighbour in $`E^c`$ and is diagonal to some $`y\in\mathcal C`$. A common nearest neighbour $`z`$ of $`x`$ and $`y`$ is in $`E`$, so $`z\in\partial`$, and $`z`$ is joined to $`x`$ by an edge, so $`z\in\partial_i`$. But the edge $`zy`$ is in $`\mathcal B_i`$. This is a contradiction, and Step 1 is proved.

*Step 2, the path.* The closed clusters are the maximal *-connected sets of closed sites. Suppose that all of them are finite and that neither $`0`$ nor $`(L,0)`$ lies in $`E(\mathcal C)^c`$ for a closed cluster $`\mathcal C`$. The sites of $`\partial\mathcal C`$ are open by maximality. Let $`I`$ be the segment of sites $`(j,0)`$, $`0\le j\le L`$. Construct a path as follows. Start at $`0`$, which is open. Move right along $`I`$ until the next site belongs to a closed cluster $`\mathcal C`$. The present site $`x`$ is joined to $`0`$ by an open path, which avoids $`\mathcal C`$. So $`x\in E(\mathcal C)`$, and hence $`x\in\partial\mathcal C`$. Let $`x'`$ be the site of $`I`$ just after the last site of $`I`$ in $`E(\mathcal C)^c`$. It exists because $`(L,0)\in E(\mathcal C)`$. It is in $`E(\mathcal C)`$, its left neighbour is in $`\mathcal C`$, so $`x'\in\partial\mathcal C`$. By Step 1 go from $`x`$ to $`x'`$ inside $`\partial\mathcal C`$, in at most $`|\partial\mathcal C|\le8|\mathcal C|`$ steps. Continue from $`x'`$. The rest of $`I`$ does not meet $`\mathcal C`$, so each cluster is used at most once. The path ends at $`(L,0)`$ and has at most $`L+8\sum_{j=0}^L|\mathcal C(j)|`$ steps, where $`\mathcal C(j)`$ is the closed cluster of $`(j,0)`$, empty if $`(j,0)`$ is open.

*Step 3, probabilities.* A *-connected set of $`k`$ sites that contains a given site is traced by a *-walk of $`2(k-1)`$ steps around a spanning tree. So there are at most $`64^k`$ such sets, and $`P(|\mathcal C(j)|\ge k)\le\sum_{i\ge k}(64q)^i`$. For $`64q\lt 1`$ all clusters are finite almost surely. If $`0\in E(\mathcal C)^c`$, both half axes from $`0`$ meet $`\mathcal C`$, in $`(j,0)`$ and $`(-j',0)`$ with $`j,j'\ge0`$, so $`|\mathcal C|\ge j+1`$. This has probability at most $`\sum_{j\ge0}\sum_{i\ge j+1}(64q)^i`$, which tends to zero with $`q`$. The same holds for $`(L,0)`$. By Markov's inequality the probability that $`8\sum_{j=0}^L|\mathcal C(j)|\gt \eta L`$ is at most $`\frac{8(L+1)}{\eta L}E|\mathcal C(0)|\le\frac{16}\eta\sum_{i\ge1}i(64q)^i`$, which also tends to zero with $`q`$. $`\square`$

A path from Lemma 6.1 with $`\eta\le1`$ stays in $`[-2L,2L]^2`$.

## 7. A branching random walk

Fix $`\delta\in(0,1)`$. In the branching random walk $`\mathcal Z^\delta`$ a particle that starts at $`y\in\mathbb R^d`$ carries a Brownian path $`y+B(t)`$, $`0\le t\le\delta`$, with covariance $`tI/d`$, and an independent Poisson number of mean $`\delta`$ of marks, independent and uniform on $`[0,\delta]`$. Its children are one particle that starts at $`y+B(\delta)`$ and, for each mark $`t`$, two particles that start at $`y+B(t)`$. Given their starting points the children behave independently in the same way. Generation 0 is one particle at $`0`$ unless stated otherwise.

**Lemma 7.1.** Let $`0\lt c_*\lt 2/\sqrt d`$. There are $`\delta\in(0,1/8)`$, $`t_0\in\delta\mathbb N`$ and $`p\in(0,1)`$ such that for all integers $`k\ge1`$ and all $`y\in\mathbb R^d`$ with $`|y|\le c_*kt_0`$, generation $`kt_0/\delta`$ has a particle that starts in $`\{x:|x-y|\le1\}`$ with probability at least $`p`$.

*Proof.* The mean measure of the displacement of the children is $`M=N(0,\delta I/d)+2\int_0^\delta N(0,tI/d)dt`$, of total mass $`1+2\delta`$. The mean measure of generation $`g`$ is the convolution power $`M^{*g}`$. Expanding, it is a sum over $`k\le g`$ of $`\binom gk2^k`$ times an integral of measures $`N(0,tI/d)`$ with $`(g-k)\delta\le t\le g\delta`$. The part with $`k\le4\delta g`$ has mass at least $`\frac12(1+2\delta)^g`$, because a binomial variable with parameters $`g`$ and $`2\delta/(1+2\delta)`$ exceeds $`4\delta g`$ with probability at most $`1/2`$ by Markov's inequality. Let $`t_0=g\delta`$ and $`|v|\le c_*`$. For a start within one of $`0`$, the displacement to a point within one of $`t_0v`$ has norm at most $`c_*t_0+2`$. So the expected number $`EJ`$ of particles of generation $`g`$ that start within one of $`t_0v`$ is at least

```math
c\,(1+2\delta)^g\,t_0^{-d/2}\exp\Big(-\frac{d(c_*t_0+2)^2}{2(1-4\delta)t_0}\Big).
```

As $`\log(1+2\delta)\ge2\delta-2\delta^2`$, the exponent is at least $`t_0\big(2-2\delta-\frac{dc_*^2}{2(1-4\delta)}\big)-C`$. Since $`dc_*^2/2\lt 2`$, we can fix $`\delta`$ so small that the bracket is positive, and then $`t_0`$ so large that $`EJ\ge2`$, uniformly in the start and in $`v`$. The number of children has all moments, so $`E[J(J-1)]\le C_2`$ for a constant $`C_2`$. Let $`p=\min(1/2,2/C_2)`$. Let $`\pi_k`$ be the infimum, over starts within one of $`0`$, of the probability that generation $`kg`$ has a particle starting within one of $`kt_0v`$. For $`k=0`$, $`\pi_0=1\ge p`$. If $`\pi_k\ge p`$, then by independence of the families of the $`J`$ particles of generation $`g`$,

```math
\pi_{k+1}\ge1-E(1-p)^J\ge pEJ-\tfrac12p^2E[J(J-1)]\ge2p-\tfrac12C_2p^2\ge p .
```

For given $`y`$ take $`v=y/(kt_0)`$. $`\square`$

## 8. The independent trial

Fix $`\delta`$, integers $`G\ge1`$, $`s\ge1`$ and put $`\ell=\lfloor\delta n\rfloor`$, $`T=G\delta`$. Let $`A`$ be a finite set with $`|A|\le C_0/u`$.

*Arms and pieces.* A trajectory $`w`$ rooted at its first entrance $`X=w_0`$ to a set has a forward arm $`w_0,w_1,\dots`$ and a backward arm $`w_0,w_{-1},\dots`$. Piece $`j\ge0`$ of the forward arm is $`w[j\ell,(j+1)\ell]`$. Piece $`0`$ of the backward arm is $`w[-m_0-\ell,0]`$ and piece $`j\ge1`$ is $`w[-m_0-(j+1)\ell,-m_0-j\ell]`$. The *start* of piece $`j`$ is the vertex with index $`j\ell`$, or $`-m_0-j\ell`$ on a backward arm.

*Trial.* Draw a Poisson process with intensity $`u\nu`$ on $`H_A`$. The trajectories found are initial. Piece $`j`$ of each of their arms has generation $`j`$. Then process the pieces of generation $`0,1,\dots,G-1`$ in order. For each such piece $`V`$ draw a new independent Poisson process with intensity $`u\nu`$ on $`H_V`$, and root the trajectories found at their first entrance to $`V`$. If $`V`$ has generation $`g`$, piece $`j`$ of the arms of these new trajectories has generation $`g+1+j`$. So every arm has exactly one piece of generation $`G`$. The *candidate* of an arm is the range of the walk along this arm during the $`sn`$ steps (rounded down) from the start of its piece of generation $`G`$ outwards. The sets $`A`$, the pieces of generation less than $`G`$, and the candidates are the *objects* of the trial. Distinct objects other than $`A`$ use step intervals on arms which overlap at most in endpoints.

*Replacement.* By Lemma 5.2(a) each backward arm can be replaced after its first $`m_0`$ steps by an ordinary walk independent of the prefix and of everything drawn before, with an error probability at most $`\epsilon_u`$ per trajectory. We do this. Since the number of trajectories is tight (shown below), the total error tends to zero.

**Lemma 8.1.** Let $`V`$ be the range of an ordinary walk of $`\ell`$ steps, or of such a walk with a prefix of $`m_0`$ steps attached at its start. For $`x\in V`$ let $`\iota(x)`$ be the least index at which $`x`$ is visited, counted in steps of the ordinary walk, and $`0`$ on the prefix. Then $`u\,\mathrm{cap}(V)\to\delta`$ in probability, and the image of $`u\,e_V`$ under $`\iota/n`$ converges weakly in probability to Lebesgue measure on $`[0,\delta]`$.

*Proof.* The prefix changes capacities by at most $`m_0+1=o(1/u)`$. By Lemma 3.1(b) the capacity of the range over an interval of $`tn`$ steps, times $`u`$, tends in probability to $`u\kappa tn=t`$. Cut $`[0,\delta]`$ into $`k`$ equal intervals $`I_1,\dots,I_k`$ and let $`V_i`$ be the range over the corresponding steps. By (1.5) the mass that $`ue_V`$ gives to $`\{x:\iota(x)/n\in I_i\}`$ is at most $`u\,\mathrm{cap}(V_i)`$, plus $`o(1)`$ from the prefix if $`i=1`$. This is at most $`\delta/k+o(1)`$. The sum over $`i`$ is $`u\,\mathrm{cap}(V)=\delta+o(1)`$. So each mass is $`\delta/k+o(1)`$ in probability. Let $`k\to\infty`$ after $`u\to0`$. $`\square`$

**Lemma 8.2.** Consider the family that descends from one forward arm that is an ordinary walk from $`0`$, that is, its pieces, the trajectories found by them, and so on, up to generation $`G`$. As $`u\downarrow0`$ the family tree of its pieces, their paths, and the walks on the candidates, in the time unit $`n`$ and the space unit $`\sqrt n`$, converge jointly in law to the branching random walk $`\mathcal Z^\delta`$ up to generation $`G`$, together with independent Brownian paths of length $`s`$ and covariance $`tI/d`$ attached to the starting points of generation $`G`$.

*Proof.* We describe the state space, one draw, and the induction.

*State space.* The family up to generation $`g`$ is a finite rooted tree. Each vertex is a piece and carries its scaled path, which is the linear interpolation of the walk with time divided by $`n`$ and space by $`\sqrt n`$, regarded as an element of $`C[0,\delta]`$ (constant after the last step). For backward pieces with a prefix the path starts after the prefix. The set of finite trees with such marks is a countable disjoint union of finite products of Polish spaces, so it is Polish, and convergence in law makes sense on it.

*One draw.* Let $`V`$ be a piece with scaled path $`\varphi_u`$ and let $`\iota:V\to\{0,\dots,\ell\}`$ be the least-index map of Lemma 8.1. It is a function of the finite walk path. As $`V`$ is finite and there are countably many finite paths, all maps here are measurable. Given $`V`$, the trajectories found by the draw form a Poisson process, and by the entrance law their entrance points $`X`$ form a Poisson process on $`V`$ with intensity $`u\,e_V`$. By the mapping theorem the points $`\iota(X)/n`$ form a Poisson process $`N_u`$ on $`[0,\delta]`$ with intensity measure $`\mu_u`$, the image of $`u\,e_V`$ under $`\iota/n`$. By Lemma 8.1 $`\mu_u`$ converges weakly in probability to Lebesgue measure on $`[0,\delta]`$. The law $`\mathrm{PP}(\mu)`$ of a Poisson process with finite intensity measure $`\mu`$ depends continuously on $`\mu`$ in the weak topology. So for bounded continuous $`f,g`$

```math
E[f(\varphi_u)g(N_u)]=E\Big[f(\varphi_u)\int g\,d\mathrm{PP}(\mu_u)\Big]=E[f(\varphi_u)]\int g\,d\mathrm{PP}(\mathrm{Leb})+o(1).
```

With Donsker's theorem for $`\varphi_u`$ this says that $`(\varphi_u,N_u)`$ converges in law to a Brownian path on $`[0,\delta]`$ and an *independent* Poisson process of rate one on $`[0,\delta]`$. The latter is a Poisson number of mean $`\delta`$ of independent uniform marks. If $`X`$ is not on the prefix, $`X/\sqrt n=\varphi_u(\iota(X)/n)`$ exactly. If $`X`$ is on the prefix, then $`\iota(X)=0`$ and $`X/\sqrt n`$ differs from $`\varphi_u(0)`$ by $`o(1)`$ with probability tending to one, by Lemma 5.2(b). The map from a path and finitely many times to the values of the path at these times is continuous for uniform convergence. So the scaled entrance points converge, jointly with the rest, to the values of the limit path at the marks.

*The new arms.* Given the entrance points, the forward arms are independent ordinary walks. For the backward arms Lemma 5.2 is an average over the entrance law and is not claimed for a fixed entrance point. This is enough. Given $`V`$, the expected number of trajectories in the draw for which the replacement fails or the prefix moves farther than $`u^{-11/24}=o(\sqrt n)`$ is at most $`2u\,\mathrm{cap}(V)\epsilon_u\le2u(\ell+m_0+2)\epsilon_u\to0`$, since the $`\epsilon_u`$ bounds hold for the law $`\nu(\cdot|H_V)`$ of each of them. Off this event all backward arms start, after the prefix, at scaled distance $`o(1)`$ from the entrance point. Their further increments are those of ordinary walks, independent of the entrance points, the prefixes, the forward arms and everything drawn before. By Donsker's theorem the scaled increments of all new arms converge to independent Brownian paths, independent of $`(\varphi_u,N_u)`$.

*Induction.* The claim holds for generation $`0`$ by Donsker's theorem. Suppose that the marked tree up to generation $`g\lt G`$ converges in law. Given this tree, the draws for its pieces of generation $`g`$ are independent of each other, and the next piece on the arm of each piece is a further stretch of an ordinary walk, independent of the draws. The pieces of generation $`g+1`$ are these continuations and the first pieces of the new arms. (The later pieces of an arm are independent of the draws made on its earlier pieces, so they may be revealed when their generation is reached.) By the two previous paragraphs, applied to the finitely many pieces of generation $`g`$, the marked tree up to generation $`g+1`$ converges in law, and the limit has the transition law of $`\mathcal Z^\delta`$. The numbers of pieces are tight because they converge in law. The candidates are stretches of ordinary walks from the starts of the pieces of generation $`G`$, independent of the tree up to generation $`G-1`$ and of these starts, and they are treated in the same way. $`\square`$

The law of the family of one forward arm, relative to its starting vertex, does not depend on $`A`$. This gives uniformity below.

**Lemma 8.3 (choice of constants).** Let $`\eta\in(0,1/4)`$ and $`q\in(0,1)`$. There are constants $`\delta,G,s,r,M`$ (with $`T=G\delta`$) that depend only on $`d,\eta,q`$ such that $`M\gt 4r`$, $`(T+s+1)\le(1+\eta)\varsigma M`$, and the following holds. Let $`x\in\mathbb R^d`$, let $`A\subset B(x,r\sqrt n)`$ be finite with $`s/2\le u\,\mathrm{cap}(A)\le2s`$ and $`|A|\le2sn`$, and let $`f_1,\dots,f_4`$ be unit vectors. Call the independent trial from $`A`$ *good* if for each $`i\le4`$ it has a candidate $`A_i`$ that lies in $`B(x+M\sqrt nf_i,r\sqrt n)`$, the four chosen candidates belong to different arms, and moreover

(i) $`s/2\le u\,\mathrm{cap}(A_i)\le2s`$ and $`|A_i|\le2sn`$,
(ii) every vertex of $`A_i`$ is joined to a vertex of $`A`$ by a path of at most $`(T+s+1)\gamma n`$ edges, all traversed by the trajectories of the trial.

Then the trial is good with probability at least $`1-q/4`$ for all $`u\le u_0`$, where $`u_0`$ depends only on $`d,\eta,q`$ and these constants.

*Proof.* Choose $`c_*\lt 1/\varsigma`$ with $`1/c_*\le(1+\eta/2)\varsigma`$. Take $`\delta,t_0,p`$ from Lemma 7.1. Choose an integer $`s`$ with $`4e^{-sp/8}\le q/8`$. Choose $`r\ge4`$ such that a Brownian path with covariance $`tI/d`$ stays within $`r/2`$ of its start during time $`s`$ with probability at least $`3/4`$. Let $`T=kt_0`$ and $`M=c_*T-r`$. For $`k`$ large $`M\gt 4r`$, and $`(T+s+1)/M\to1/c_*`$, so $`T+s+1\le(1+\eta)\varsigma M`$. Put $`G=T/\delta`$.

Consider one initial trajectory. Its forward arm starts at some $`X\in A`$, so the vector $`y=(x+M\sqrt nf_i-X)/\sqrt n`$ has $`|y|\le M+r=c_*T`$. By Lemma 7.1 the limiting family from the starting point $`0`$ has with probability at least $`p`$ a particle of generation $`G`$ that starts within one of $`y`$. Choose the first such particle in a fixed order. Its attached Brownian path stays within $`r/2`$ of its start with probability at least $`3/4`$, so within $`r/2+1\lt r`$ of $`y`$. The set of configurations with these properties, with strict margins, is open. By Lemma 8.2 and compactness of $`\{|y|\le c_*T\}`$ (take a subsequence along which $`u\to0`$ and $`y`$ converges), for small $`u`$ and all $`y`$ the discrete family has a candidate in $`B(x+M\sqrt nf_i,r\sqrt n)`$ with probability at least $`p/2`$. The initial trajectories have independent families, and their number is Poisson with mean at least $`s/2`$. So the probability that no initial trajectory gives such a candidate for a given $`i`$ is at most $`e^{-sp/4}\le q/32`$, and at most $`q/8`$ for all four $`i`$. The four balls are disjoint for different $`f_i`$ if these are at distance at least $`1`$ from each other, which is the case where the lemma is used ($`M\gt 4r`$). Then the chosen candidates are different. Different candidates belong to different arms by construction. (Below $`f_i=\pm v,\pm w`$.)

The number of initial trajectories is Poisson with mean at most $`2s`$, so the number of arms in the trial is tight uniformly in $`A`$, by Lemma 8.2 for forward and, after the replacement, backward arms. For each candidate $`u\,\mathrm{cap}\to s`$ in probability by Lemma 3.1(b), and it has at most $`sn+1`$ vertices. This gives (i) with probability tending to one. For (ii) let $`\varepsilon'=\delta/(8(T+s+1))`$. By Lemma 2.2 with probability tending to one, for each piece without its prefix any two of its vertices are joined inside the graph of the piece by at most $`(\gamma\delta+\gamma\varepsilon')n`$ edges, and similarly for each candidate by at most $`(\gamma s+\gamma\varepsilon')n`$ edges. Prefixes add at most $`m_0`$ edges. By induction on the generation, every vertex of a piece of generation $`g`$ is joined to $`A`$ by at most $`(g+1)[(\gamma\delta+\gamma\varepsilon')n+m_0]`$ edges. For a piece $`0`$ this uses the entrance vertex, which belongs to the parent piece (or to $`A`$). For a later piece it uses its start, which belongs to the piece before it on the arm. The start of the piece of generation $`G`$ belongs to a piece of generation $`G-1`$, or it is reached from the entrance vertex through a prefix. So every vertex of a candidate is reached within $`G[(\gamma\delta+\gamma\varepsilon')n+m_0]+m_0+(\gamma s+\gamma\varepsilon')n\le(T+s+1)\gamma n`$ edges for small $`u`$, because $`G\varepsilon'\le1/8`$. All errors are uniform in $`A`$ and $`x`$, since the families are translates of families with universal laws. $`\square`$

**Lemma 8.4 (overlaps in the trial).** Fix the constants of Lemma 8.3 and $`C_0`$. For every $`\delta'\gt 0`$ and every $`q\gt 0`$ there are $`J`$, $`C_3`$, $`R_0`$ such that for small $`u`$, uniformly in $`A,x`$ as in Lemma 8.3 and in finite sets $`K`$ with $`u\,\mathrm{cap}(K)\le C_0`$, with probability at least $`1-q/4`$ the independent trial has at most $`J`$ objects, each has $`u\,\mathrm{cap}\le C_3`$, each lies in $`B(x,R_0\sqrt n)`$, and

```math
u\nu(H_V\cap H_{V'})\le\delta',\qquad u\nu(H_V\cap H_K)\le\delta'
```

for any two distinct objects $`V,V'`$ of the trial and for every object $`V\ne A`$. The constants $`J,C_3,R_0`$ do not depend on $`\delta'`$ and $`C_0`$.

*Proof.* The first three properties follow from tightness (Lemma 8.2 and Lemma 3.1), with $`J,C_3,R_0`$ chosen for error probability $`q/8`$. For the overlaps reveal the objects in the following order. Reveal trajectories in the order of the draws, on each trajectory first the forward and then the backward arm, on each arm the steps outwards. Every object $`V\ne A`$ is, up to a prefix of at most $`m_0+1`$ vertices, the range of an ordinary walk with at most $`\max(\delta,s)n`$ steps. Its increments are independent of its start and of everything revealed before. So given the past, (4.2) with $`K`$ replaced by any object revealed before (with $`u\,\mathrm{cap}\le C_3`$), or by $`K`$, shows that the conditional mean of the overlap is at most $`o(1)+u(m_0+1)=o(1)`$, uniformly. Stop after $`J`$ objects or when a capacity exceeds $`C_3/u`$. There are at most $`J^2+J`$ comparisons. By Markov's inequality the probability that one of them exceeds $`\delta'`$ tends to zero. $`\square`$

## 9. The exploration

Fix a unit vector $`v=z/|z|`$, $`z\in\mathbb Z^d`$, a unit vector $`w`$ orthogonal to $`v`$, and $`\eta\in(0,1/4)`$. Take $`q=\min(q_\eta,1/4)`$ from Lemma 6.1 and then $`\delta,G,s,r,M`$ from Lemma 8.3 and $`J,C_3,R_0`$ from Lemma 8.4. For $`\mathbf z=(i,j)\in\mathbb Z^2`$ let $`x_{\mathbf z}=M\sqrt n(iv+jw)`$. Fix a large integer $`L`$ and the box $`\Lambda_L=[-2L,2L]^2\cap\mathbb Z^2`$.

*States.* The exploration keeps a list of *recorded sets*. Each has a label in $`\mathbb Z^2`$, is contained in $`B(x_{\mathbf z},R_0'\sqrt n)`$ if its label is $`\mathbf z`$, and has $`u\,\mathrm{cap}\le C_3'`$, where $`R_0'=R_0+M+r`$ and $`C_3'=\max(C_3,2s,1)`$. A recorded set is either already *queried* or *reserved*. A query of $`F`$ reveals all trajectories of the interlacement process at level $`u`$ that meet $`F`$ and were not seen before. If $`K`$ is the union of the sets queried so far, then given the history the unseen trajectories form a Poisson process of intensity $`u\nu`$ restricted to the complement of $`H_K`$. This follows by induction from the independence of Poisson processes on disjoint sets, since the next set to be queried is a function of the history.

*Start.* Let $`\Omega_0`$ be the event that exactly one trajectory visits $`0`$. It has positive probability for each $`u`$. Record $`\{0\}`$ with label $`(0,0)`$ as queried. Given $`\Omega_0`$, the future of the trajectory from its first visit to $`0`$ is an ordinary walk. Let $`A_{(0,0)}`$ be the range of its first $`\lfloor sn\rfloor`$ steps. By Lemmas 2.2 and 3.1 and the choice of $`r`$, with conditional probability at least $`1/2`$ for small $`u`$ it satisfies $`A_{(0,0)}\subset B(0,r\sqrt n)`$, $`s/2\le u\,\mathrm{cap}(A_{(0,0)})\le2s`$, $`|A_{(0,0)}|\le2sn`$, and $`D_u(0,y)\le2s\gamma n`$ for all $`y\in A_{(0,0)}`$. Let $`\Omega_1\subset\Omega_0`$ be the event that $`\Omega_0`$ occurs and all this holds. So $`P(\Omega_1)\ge\frac12P(\Omega_0)\gt 0`$. On $`\Omega_1`$ reserve $`A_{(0,0)}`$ with label $`(0,0)`$ and call $`(0,0)`$ reached. We have $`u\nu(H_{\{0\}}\cap H_{A_{(0,0)}})\le u`$.

*Tests.* As long as there is a reached untested site in $`\Lambda_L`$, take the one that was reached first and test it. The test of $`\mathbf z`$ runs the trial of Section 8 with $`A=A_{\mathbf z}`$, centre $`x_{\mathbf z}`$ and $`f_i\in\{v,-v,w,-w\}`$, with the true queries in place of the independent draws. The test stops and is called a failure as soon as one of the following would be violated. (All of these conditions are checked with the known history before the next query or reservation.)

(T1) There are at most $`J`$ objects, each with $`u\,\mathrm{cap}\le C_3`$ and contained in $`B(x_{\mathbf z},R_0\sqrt n)`$.
(T2) Every new object $`V`$ satisfies $`u\nu(H_V\cap H_O)\le\delta'`$ for all objects $`O\neq V`$ of this test and all recorded sets $`O`$ whose labels are within distance $`h+1`$ of $`\mathbf z`$.

Here $`h=4R_0'/M+4`$, and $`\delta'\gt 0`$ is fixed below. The queried pieces are recorded with label $`\mathbf z`$. The test is a success if the trial is good in the sense of Lemma 8.3. Then for each neighbour $`\mathbf z'=\mathbf z\pm(1,0),\mathbf z\pm(0,1)`$ that was not reached before, the corresponding candidate is reserved as $`A_{\mathbf z'}`$ with label $`\mathbf z'`$, and $`\mathbf z'`$ is called reached. Each site is reached at most once and tested at most once. So each label carries at most $`J+2`$ recorded sets.

**Lemma 9.1.** One can choose $`\delta'\gt 0`$, depending on the constants fixed before, such that for $`u\le u_1`$ ($`u_1`$ independent of $`L`$, $`v`$, $`w`$) each test succeeds with conditional probability at least $`1-q`$ given the history before the test.

*Proof.* Fix the history. Let $`K_{\mathrm{near}}`$ be the union of the sets recorded before the test with labels within $`h+1`$ of $`\mathbf z`$. Then $`u\,\mathrm{cap}(K_{\mathrm{near}})\le C_0:=(J+2)(2h+5)^2C_3'`$. By Lemmas 8.3 and 8.4 (with this $`C_0`$, with $`K=K_{\mathrm{near}}`$ and with $`K`$ replaced by monotonicity by any part of it) the independent trial is good and satisfies (T1) and (T2) with probability at least $`1-q/2`$ for small $`u`$.

Now compare the true test with the independent trial. Let $`F_1=A_{\mathbf z},F_2,\dots`$ be the sets queried in the true test, in this order, and let $`K_i`$ be the union of all sets queried before $`F_i`$, in earlier tests and in this one. Let $`\mathcal H_i`$ be the information revealed before the query of $`F_i`$. The set $`F_i`$ and the union $`K_i`$ are functions of $`\mathcal H_i`$. Given $`\mathcal H_i`$ the unseen trajectories form a Poisson process with intensity $`u\nu`$ on the complement of $`H_{K_i}`$, so the true answer is a Poisson process $`\eta_i`$ with intensity $`u\nu`$ on $`H_{F_i}\setminus H_{K_i}`$. Take a further Poisson process $`\eta_i'`$ with intensity $`u\nu`$ on $`H_{F_i}\cap H_{K_i}`$, independent of everything else. Then $`\eta_i+\eta_i'`$ has given $`\mathcal H_i`$ and $`\eta_1',\dots,\eta_{i-1}'`$ exactly the law of the independent draw at $`F_i`$, that is, a full Poisson process on $`H_{F_i}`$ that is new and independent. In both cases the trajectories are rooted at their first entrance to $`F_i`$. So up to the first index $`i`$ with $`\eta_i'\ne0`$ the true test is a realisation of the independent trial, and we continue the independent trial with new randomness after this index. The conditional probability of $`\eta_i'\neq0`$ given $`\mathcal H_i`$ is at most $`u\nu(H_{F_i}\cap H_{K_i})`$. If the independent trial is good and satisfies (T1) and (T2), and no $`\eta_i'\ne0`$ occurs, then the true test is a success. The conditions (T1) and (T2) for $`F_i`$ are functions of $`\mathcal H_i`$, and the query of $`F_i`$ is made only if they hold. Write $`F=F_i`$ and $`K=K_i`$. As long as (T1) and (T2) hold, we bound this number. The sets queried before $`F`$ with label within $`h`$ of $`\mathbf z`$ number at most $`(J+2)(2h+3)^2`$, and each contributes at most $`\delta'`$. For the objects of the present test and for $`F\ne A_{\mathbf z}`$ this is (T2). For $`F=A_{\mathbf z}`$ and a set $`O`$ recorded before the test, the later recorded one of the two was compared with the earlier one by (T2) when it was created. (Its creation took place in a test at a site within distance one of its label, and this is why (T2) uses $`h+1`$. For the pair $`\{0\},A_{(0,0)}`$ the overlap is at most $`u\le\delta'`$.) A set $`O`$ with label $`\mathbf y`$, $`|\mathbf y-\mathbf z|\gt h`$, is at distance at least $`M\sqrt n|\mathbf y-\mathbf z|-2R_0'\sqrt n\ge\frac12M\sqrt n|\mathbf y-\mathbf z|`$ from $`F`$. By Lemma 4.2(a) all these sets together contribute at most

```math
\frac{C(J+2)C_3'^2}{u\,(M\sqrt n)^{d-2}}\sum_{\mathbf y\in\mathbb Z^2\setminus\{0\}}|\mathbf y|^{2-d}\le C'u^{(d-4)/2}.
```

The sum converges because $`d-2\ge3\gt 2`$. This is the place where the full planar grid can be used for $`d\ge5`$. So

```math
u\nu(H_F\cap H_K)\le(J+2)(2h+3)^2\delta'+C'u^{(d-4)/2}.
```

Choose $`\delta'`$ such that the first term is at most $`q/(4J)`$, and then $`u`$ so small that the second is at most $`q/(4J)`$. There are at most $`J`$ queries. So the probability that the true test and the independent trial differ before the first violation of (T1) or (T2) is at most $`q/2`$. $`\square`$

**Lemma 9.2.** For $`u\le u_1`$, given $`\Omega_1`$, with conditional probability at least $`1/2`$ the site $`(L,0)`$ is reached, and then $`D_u(0,y)\le2s\gamma n+(1+\eta)L(T+s+1)\gamma n`$ for all $`y\in A_{(L,0)}`$.

*Proof.* Attach to the sites of $`\mathbb Z^2`$ independent uniform variables $`\xi_{\mathbf z}`$ and realise the outcome of the test at $`\mathbf z`$ such that it succeeds whenever $`\xi_{\mathbf z}\le1-q`$. This is possible by Lemma 9.1, with the rest of the test sampled from its conditional law given the outcome. Call $`\mathbf z`$ open if $`\xi_{\mathbf z}\le1-q`$. The open sites form a Bernoulli configuration. An open reached site in $`\Lambda_L`$ is tested with success, so its neighbours are reached. Define the level of $`(0,0)`$ as $`0`$ and the level of a site reached in the test of $`\mathbf z`$ as the level of $`\mathbf z`$ plus one. Since sites are tested in the order in which they are reached, levels of tested sites are nondecreasing in the order of testing. We show by induction on $`j`$ that a site joined to $`(0,0)`$ by an open path of $`j`$ steps in $`\Lambda_L`$ is reached with level at most $`j`$. For $`j=0`$ this is clear. The site $`\mathbf y`$ before the last one on the path has level at most $`j-1`$ and is open, so it is tested with success. If the last site was not reached before this test, its level is that of $`\mathbf y`$ plus one. If it was reached before, it was reached in the test of a site with level at most that of $`\mathbf y`$. In both cases its level is at most $`j`$. By Lemma 8.3(ii) and induction every vertex $`y`$ of $`A_{\mathbf z}`$ satisfies $`D_u(0,y)\le2s\gamma n+j(T+s+1)\gamma n`$ if $`\mathbf z`$ has level $`j`$. Lemma 6.1 completes the proof. $`\square`$

## 10. The upper bound

**Proposition 10.1.** $`\limsup_{u\downarrow0}\sup_{|v|=1}\rho_u(v)/H_u\le1`$.

*Proof.* Let $`\eta\in(0,1/4)`$ and $`u\le u_1`$. Fix $`v=z/|z|`$. For every $`L`$, with probability at least $`c(u):=\frac12P(\Omega_1)\ge\frac14P(\Omega_0)\gt 0`$, which does not depend on $`L`$, there is a visited vertex $`y\in B(LM\sqrt nv,r\sqrt n)`$ with $`D_u(0,y)\le2s\gamma n+(1+\eta)^2L\varsigma M\gamma n`$, by Lemmas 9.2 and 8.3. On this event $`[0]_u=0`$. Both $`y`$ and $`[LM\sqrt nv]_u`$ are visited vertices in $`B(LM\sqrt nv,r\sqrt n)`$. The largest distance $`D_u`$ between visited vertices in this ball is finite almost surely and is bounded by the same quantity for a ball of radius $`r\sqrt n+d`$ around a lattice site, whose law does not depend on $`L`$. So it is tight in $`L`$ for fixed $`u`$. By (0.3), $`D_u([0]_u,[LM\sqrt nv]_u)/(LM\sqrt n)\to\rho_u(v)`$ in probability. An event of probability at least $`c(u)/2`$ on which this ratio is at most $`(1+\eta)^2\varsigma\gamma\sqrt n+o(1)`$ as $`L\to\infty`$ is compatible with this only if $`\rho_u(v)\le(1+\eta)^2\varsigma\gamma\sqrt n=(1+\eta)^2H_u`$. Here $`u_1`$ does not depend on $`v`$. Let $`\eta\downarrow0`$. $`\square`$

# Lower bound

## 11. Time blocks

Fix $`\varepsilon\in(0,1/4)`$. The parameters $`\xi\in(0,1/10)`$, then $`\beta=\xi/(80d)`$, then $`\delta\in(0,1)`$ are fixed later, in this order, and depend only on $`d,\varepsilon`$. (This $`\delta`$ is new and has nothing to do with Sections 7 to 9.) Then $`u\downarrow0`$. Put

```math
m=\lfloor\delta n\rfloor,\qquad R=(\log(1/u))^2 .
```

The intensity of the process is $`u'\in[u,2u]`$, while $`n,m,R`$ refer to $`u`$. "For small $`u`$" means for $`u\le u_2(d,\varepsilon,\xi,\delta)`$. All $`o(1)`$ are as $`u\downarrow0`$ with the other parameters fixed, uniformly in $`u'`$ and in positions.

Give each trajectory an independent uniform phase modulo $`m`$, relative to a measurable choice of time origin. Cut it into *blocks* of $`m`$ steps that start at the times of this phase. Consecutive blocks share an endpoint. A block is identified by its trajectory and its index, so different blocks may have the same range. For a block $`P`$ let $`V(P)`$ be its range and $`D(P)`$ its Euclidean diameter. The *chronological neighbours* of $`P`$ are its predecessor and its successor on its trajectory. A *run* of length $`j`$ consists of $`j`$ consecutive blocks of one trajectory. Let

```math
\mu_j=\frac{u'}m\sum_{x\in\mathbb Z^d}P_x^{(jm)},
```

where $`P_x^{(k)}`$ is the law of $`k`$ steps from $`x`$. By (1.7) $`\mu_j`$ is invariant under reversal. Under $`\mu_j`$ each fixed block of the run has law $`\mu_1`$, and given this block the blocks after it and the reversed blocks before it are independent ordinary walks from its two endpoints.

**Lemma 11.1.** The expected number of runs of length $`j`$ in a set of paths is given by $`\mu_j`$. Consider ordered $`r`$-tuples of runs with prescribed lengths $`j_1,\dots,j_r`$ such that any two of them on the same trajectory are separated by at least one block that belongs to neither. Then for every measurable $`\Phi\ge0`$ on tuples of paths

```math
E\sum\Phi(\text{tuple})\le(1+r\chi)^r\int\Phi\prod_{i=1}^r d\mu_{j_i},\qquad\chi=\frac{C}{u'm^{d/2-1}} .
```

If $`r\le C_\delta R`$ then $`(1+r\chi)^r\le2`$ for small $`u`$.

*Proof.* The first statement is (4.1), where the phase keeps each time with probability $`1/m`$. For the second statement we split the sum over tuples by the way in which the labels are distributed over trajectories.

*Groupings.* To a tuple belongs a grouping: the partition of the labels $`1,\dots,r`$ into the sets of labels whose runs lie on the same trajectory, and in each set the chronological order. Fix a grouping with groups $`g=1,\dots,b`$. The process of pairs (trajectory, phase) is Poisson with intensity $`u'\nu\otimes\mathrm{unif}`$, with uniform measure on the $`m`$ residues. By the Mecke formula for $`b`$ distinct points, the expected sum of $`\Phi`$ over the tuples with this grouping is

```math
\int\cdots\int\ \sum_{\text{positions}}\Phi\ \prod_{g=1}^b\big(u'\nu(dw_g)\,\mathrm{unif}(d\phi_g)\big),
```

where the inner sum is over the block positions of the runs on the trajectories $`w_1,\dots,w_b`$ with phases $`\phi_1,\dots,\phi_b`$, in the given order and with gaps of at least one block. By Tonelli's theorem the groups can be treated one after the other.

*One group.* Let the group have labels $`l_1,\dots,l_s`$ in chronological order. The phase and the position of the first run together determine the starting time $`i\in\mathbb Z`$ of this run, and each $`i`$ occurs for exactly one phase and one position. So averaging over the phase gives the factor $`\frac1m`$ and a sum over all $`i\in\mathbb Z`$. The remaining runs start at the times $`i+t_2\lt \dots\lt i+t_s`$ with $`t_{a+1}=t_a+(j_{l_a}+g_{a+1})m`$, $`t_1=0`$, and gaps $`g_{a+1}\ge1`$. The sum over the gaps is a function of $`w(i+\cdot)`$. By (4.1) the group contributes

```math
\frac{u'}m\sum_xE_x\sum_{g_2,\dots,g_s\ge1}\Phi\big(\text{the runs of }S\text{ at the times }0,t_2,\dots,t_s\big).
```

Consider the last run. Given the path up to the end of the run before it, at the site $`x'`$, the last run starts after $`gm`$ further steps, $`g=g_s\ge1`$. For every measurable $`\Psi\ge0`$ the Markov property and (1.1) give

```math
\sum_{g\ge1}E_{x'}\big[\Psi(S_{gm+\cdot})\big]=\sum_y\sum_{g\ge1}p_{gm}(y-x')E_y[\Psi(S)]\le Cm^{-d/2}\sum_yE_y[\Psi(S)]=\chi\int\Psi\,d\mu_{j_{l_s}},\qquad\chi=\frac{Cm}{u'm^{d/2}},
```

because $`\sum_{g\ge1}(gm)^{-d/2}\le Cm^{-d/2}`$. The right side does not depend on $`x'`$. Repeat this for the runs $`s-1,\dots,2`$. The first run has law $`\mu_{j_{l_1}}`$. So the group contributes at most $`\chi^{s-1}\int\Phi\prod_ad\mu_{j_{l_a}}`$.

*Sum over groupings.* A grouping is determined by giving each label either no predecessor or one of the $`r-1`$ other labels as its predecessor, and each predecessor costs a factor $`\chi`$. Summing over all such assignments, admissible or not, gives at most $`(1+r\chi)^r`$. For fixed $`\delta`$, $`\chi\le C_\delta u^{(d-4)/2}`$ and $`r^2\chi\le C_\delta R^2u^{(d-4)/2}\to0`$, because $`d\ge5`$. $`\square`$

Call a block *bounded* if $`\mathrm{cap}(V(P))\le(1+\xi)\kappa m`$ and $`D(P)\le R\sqrt n`$.

**Lemma 11.2.** Let $`\theta\ge0`$ be fixed.
(a) Uniformly over nonempty $`F\subset\mathbb Z^d`$ with $`|F|\le m+1`$ and $`\mathrm{cap}(F)\le(1+\xi)\kappa m`$,

```math
\int1\{V(P)\cap F\ne\emptyset\}e^{\theta D(P)/\sqrt n}\,d\mu_1(P)\le u'm\big[(1+\xi)\kappa+C_\theta\sqrt\delta+o(1)\big].
```

(b) For small $`u`$, uniformly in $`x\in\mathbb R^d`$, $`\int1\{V(P)\cap B(x,3R\sqrt n)\ne\emptyset\}e^{\theta D(P)/\sqrt n}d\mu_1(P)\le u^{-d}`$.
(c) With probability tending to one, uniformly in $`x`$, all blocks that meet $`B(x,3R\sqrt n)`$ are bounded.

*Proof.* (a) Let $`a=\mathrm{cap}(F)`$ and let $`a_i,q`$ be as in Section 5 for $`A=F`$. Then $`a\le m+1`$ and $`q\le Cm^{2/3}=o(m)`$. The mass without the exponential is $`\frac{u'}m\sum_{i=0}^ma_i`$ by Lemma 5.1(a). Fix $`\varepsilon_1\in(0,1)`$. By Lemma 5.1(a) the terms with $`i\le\varepsilon_1m`$ have sum at most $`2(\varepsilon_1m+q+1)a`$. For $`i\gt \varepsilon_1m`$ Lemma 5.1(b) gives $`a_i\le a(1+C_{\varepsilon_1}m^{2-d/2})`$. Since $`\varepsilon_1`$ is arbitrary, the mass is at most $`u'a(1+o(1))`$, uniformly in $`F`$.

Next consider large diameters. Decompose at the first entrance to $`F`$, at time $`i`$ and at the site $`y`$. The part before it, reversed, is a walk of $`i`$ steps from $`y`$ that avoids $`F`$ after time zero. The part after it is an ordinary walk of $`m-i`$ steps. If $`D(P)\gt 4\lambda`$, one of the two parts has a vertex at distance more than $`\lambda`$ from $`y`$. By (1.2) and Lemma 5.1(a) the second part contributes at most $`\sum_{i=0}^ma_i\,2de^{-\lambda^2/(2dm)}\le Cm^2e^{-\lambda^2/(2dm)}`$. For the first part use the Cauchy-Schwarz inequality for the measure $`\sum_{y\in F}P_y`$. It contributes at most

```math
\sum_{i=0}^ma_i^{1/2}\big(|F|2de^{-\lambda^2/(2dm)}\big)^{1/2}\le\Big((m+1)\sum_{i=0}^ma_i\Big)^{1/2}\big(2d(m+1)\big)^{1/2}e^{-\lambda^2/(4dm)}\le Cm^2e^{-\lambda^2/(4dm)} .
```

So the $`\mu_1`$ mass of blocks that hit $`F`$ and have $`D(P)/\sqrt n\gt t`$ is at most $`Cu'm\exp(-t^2n/(64dm))\le Cu'm\exp(-t^2/(64d\delta))`$. Therefore

```math
\int1\{V(P)\cap F\neq\emptyset\}\big(e^{\theta D(P)/\sqrt n}-1\big)d\mu_1\le Cu'm\int_0^\infty\theta e^{\theta t-t^2/(64d\delta)}dt\le C_\theta\sqrt\delta\,u'm .
```

(b) Fix the increments of a block. At most $`C(1+R\sqrt n+D(P))^d`$ of its translates meet the ball. By (1.2) $`D(P)/\sqrt n`$ has a Gaussian tail under $`P_0`$. So the integral is at most $`\frac{u'}mC_{\delta,\theta}R^dn^{d/2}\le C_{\delta,\theta}'R^du^{2-d/2}\le u^{-d}`$ for small $`u`$.

(c) The expected number of blocks that meet the ball and are not bounded is at most $`\frac{u'}mE_0[C(1+R\sqrt n+D(P))^d1\{P\text{ not bounded}\}]`$. By Cauchy-Schwarz this is at most $`u^{-d}P_0(P\text{ not bounded})^{1/2}`$ for small $`u`$. By Lemma 3.1(c) and (1.2), $`P_0(P\text{ not bounded})\le e^{-c_\xi m}+2de^{-cR^2/\delta}`$, and this is smaller than every power of $`u`$, since $`m\ge c\delta/u`$ and $`R=(\log(1/u))^2`$. $`\square`$

Fix $`x\in\mathbb R^d`$. Let $`\mathcal G=\mathcal G_x`$ be the finite graph whose vertices are the blocks that meet $`B(x,3R\sqrt n)`$. Two blocks are adjacent if their ranges intersect. Chronological neighbours in $`\mathcal G`$ are adjacent. For a finite set $`\mathcal S`$ of blocks its *maximal runs* are the maximal strings of consecutive blocks of one trajectory in $`\mathcal S`$. Two maximal runs on one trajectory are separated by at least one block outside $`\mathcal S`$, so Lemma 11.1 applies to them.

## 12. Connected sets have few runs

**Lemma 12.1.** There is $`\delta_1(\beta,d)\gt 0`$ such that for fixed $`\delta\le\delta_1`$ and fixed $`0\lt c_1\lt c_2`$ (they may depend on $`\delta`$), with probability tending to one uniformly in $`x`$, no connected set of $`l\in[c_1R,c_2R]`$ vertices of $`\mathcal G`$ has $`\beta l`$ or more maximal runs.

*Proof.* By Lemma 11.2(c) count only sets of bounded blocks. Let $`\mathcal S`$ be connected with $`l`$ blocks and maximal runs $`\rho_1,\dots,\rho_r`$. The graph on the runs, with an edge if two runs contain intersecting blocks, is connected. Choose a spanning tree of it, for each of its edges an intersecting pair of blocks, and a root run. Together with the chronological edges inside the runs this gives a spanning tree on the $`l`$ blocks. Root it at the first block of the root run and order children arbitrarily. Mark each edge as a contact edge, as a step to the successor, or as a step to the predecessor. There are at most $`4^l`$ rooted plane trees with $`l`$ vertices and $`3^{l-1}`$ markings, so at most $`12^l`$ *templates*. A template determines the number and the lengths of the runs. So the expected number of sets $`\mathcal S`$ with $`r`$ maximal runs is at most the sum over templates with $`r`$ runs of the expected number of tuples of runs that fit the template. By Lemma 11.1 each such expectation is at most twice the integral over the product measure of the indicator that all blocks are bounded, that the root block meets $`B(x,3R\sqrt n)`$, and that the contact edges of the template are intersections.

In every run other than the root run the *designated* block is the one with the contact edge towards the root. In the root run it is the root block. Integrate the runs one at a time, a run after all of its descendants. Given its parent block $`Q`$, which is bounded, the integral over a run is at most the $`\mu_1`$ mass of blocks (its designated block) that hit $`V(Q)`$, times bounds for its descendant runs that hold uniformly in its blocks. By Lemma 11.2(a) with $`\theta=0`$ this mass is at most $`C_4u'm\le C_5\delta`$ for small $`u`$ and $`\delta\le1`$. The root run gives at most $`u^{-d}`$ by Lemma 11.2(b). So the expected number of $`\mathcal S`$ is at most $`2u^{-d}12^l\sum_{r\ge\beta l}(C_5\delta)^{r-1}\le4u^{-d}12^l(C_5\delta)^{\beta l-1}`$ if $`C_5\delta\le1/2`$. Choose $`\delta_1`$ such that also $`12(C_5\delta_1)^\beta\le e^{-1}`$. The sum over $`l\ge c_1R`$ is at most $`C_\delta u^{-d}e^{-c_1R}\to0`$, because $`R=(\log(1/u))^2`$. $`\square`$

## 13. Few defective blocks on a path

*Metric test.* For $`j\in\{1,2\}`$ a walk $`Y`$ of $`jm`$ steps passes the test if $`|d_Y(Y_i,Y_{i'})-\gamma(i'-i)|\le\xi\gamma m`$ for all $`0\le i\le i'\le jm`$, where $`d_Y`$ is the distance in the graph traversed by $`Y`$. Let $`\omega_u`$ be the larger of the two failure probabilities. By Lemma 2.2 $`\omega_u\to0`$ for fixed $`\delta,\xi`$. The test is invariant under reversal of $`Y`$.

A block $`P\in\mathcal G`$ is *defective* if

(A) $`P`$ fails the test for $`j=1`$, or for a chronological neighbour $`P'\in\mathcal G`$ the walk of $`2m`$ steps formed by $`P`$ and $`P'`$ fails the test for $`j=2`$, or
(B) $`P`$ meets a block of $`\mathcal G`$ that is neither $`P`$ nor a chronological neighbour of $`P`$.

**Lemma 13.1.** Let $`P\in\mathcal G`$ be nondefective and let $`P^-,P^+\in\mathcal G`$ be its two chronological neighbours. If $`y\in V(P)\cap V(P^-)`$ and $`y'\in V(P)\cap V(P^+)`$, then every path from $`y`$ to $`y'`$ in the graph traversed by $`P`$ has at least $`(1-3\xi)\gamma m`$ edges.

*Proof.* Let $`y'`$ have index $`i`$ on $`P`$ and index $`i'\ge m`$ on the walk formed by $`P`$ and $`P^+`$. The distance is zero, so $`\gamma(i'-i)\le\xi\gamma m`$ and $`i\ge(1-\xi)m`$. In the same way every index of $`y`$ on $`P`$ is at most $`\xi m`$. The test for $`P`$ gives distance at least $`\gamma(1-2\xi)m-\xi\gamma m`$. $`\square`$

**Lemma 13.2.** There is $`\delta_2(\xi,d)\le\delta_1(\beta,d)`$ such that for fixed $`\delta\le\delta_2`$ and fixed $`c_1\gt 0`$, $`c_2`$ (they may depend on $`\delta`$) and every integer $`k=k(u)\in[c_1R,c_2R]`$, with probability tending to one uniformly in $`x`$, every simple path of $`k`$ blocks in $`\mathcal G`$ has fewer than $`\xi k`$ defective blocks.

*Proof.* Work on the event that all blocks of $`\mathcal G`$ are bounded and that the conclusion of Lemma 12.1 holds for all $`l\in[c_1R,2c_2R]`$. Suppose a simple path has at least $`\xi k`$ defective blocks. For each of them add to the path one witness block if needed: the neighbour $`P'`$ in (A) or the block met in (B). The resulting set $`\mathcal S`$ is connected and has $`l\in[k,2k]`$ blocks, of which at least $`\xi k\ge\xi l/2`$ are defective with a witness in $`\mathcal S`$. It has $`r\lt \beta l`$ maximal runs. So at least $`\xi l/4`$ blocks of $`\mathcal S`$ satisfy (A) with witness in $`\mathcal S`$, or at least $`\xi l/4`$ satisfy (B) with witness in $`\mathcal S`$.

*Case A.* Each of these blocks $`P`$ gives a failed test on $`P`$ alone or on a pair of consecutive blocks of $`\mathcal S`$ that contains $`P`$. The tests given by $`P`$ and by a block $`P'`$ can share a block only if $`P'`$ is one of the at most four blocks on the trajectory of $`P`$ at index distance one or two. So one can select at least $`\xi l/20`$ failed tests on disjoint singles or pairs. Count as in Lemma 12.1 with templates, and in addition mark the selected tests on the runs. This costs at most a factor $`C^l`$. Discard the selected tests that contain the designated block of a run. At most $`r\lt \beta l`$ are discarded. In the integration of a run, after its descendants, fix its designated block. The other blocks before and after it are independent stretches of ordinary walks (reversed for those before it). Every remaining test lies on one side of the designated block, and the tests use disjoint sets of increments. So the integral over the run gains a factor $`\omega_u`$ for each remaining test, uniformly in the designated block, and the contact with the parent is integrated afterwards as before. The bounds for the descendants are uniform in the blocks of the run. Since $`\beta\le\xi/40`$, the expected number of such sets with $`l`$ blocks is at most $`2lu^{-d}C^l\omega_u^{\xi l/20-\beta l}\le2lu^{-d}(C\omega_u^{\xi/40})^l`$, where $`C_5\delta\le1`$ was used. As $`\omega_u\to0`$ and $`R=(\log(1/u))^2`$, the sum over $`l\ge c_1R`$ tends to zero.

*Case B.* Choose for each of the at least $`\xi l/4`$ blocks one witness, a block of $`\mathcal S`$ that it meets and that is not a chronological neighbour. Take a uniformly random order of the runs and an independent random reading direction for each run. This orders all blocks of $`\mathcal S`$. Each block comes after its witness with probability $`1/2`$. So there are an order and directions for which at least $`\xi l/8`$ of the blocks come after their witnesses. Omit those that are first in their run (at most $`\beta l\le\xi l/40`$). From the remaining ones select in each run every other one, so that no two selected blocks are consecutive. At least $`\frac12(\frac\xi8-\frac\xi{40})l=\xi l/20`$ are selected. The witness of a selected block $`P`$ lies in an earlier run or in the same run at least two blocks before $`P`$.

Now count without the connectedness. The ordered run lengths with sum $`l`$, the directions, and the set of selected blocks can be chosen in at most $`C^l`$ ways. Given these, apply Lemma 11.1 with the runs labelled in the chosen order. The product measure does not change if runs are read in the other direction. Since all blocks are bounded and meet $`B(x,3R\sqrt n)`$, the first vertex of each run lies in $`B(x,4R\sqrt n)`$. The measure of the starting vertex is $`\frac{u'}m`$ times counting measure. So each run costs a factor at most $`\frac{u'}mC(R\sqrt n)^d\le u^{-d}`$ for small $`u`$. Read the increments in the chosen order. When a selected block $`P`$ is next but one, read its predecessor (in reading direction) and $`P`$ together, as a walk $`Y`$ of $`2m`$ steps. These pairs are disjoint. Let $`F`$ be the union of the ranges of all blocks read before the pair. All of these are bounded, otherwise the configuration is not counted, so $`\mathrm{cap}(F)\le l(1+\xi)\kappa m`$. The witness of $`P`$ is among them. So $`Y`$ hits $`F`$ at a time in $`[m,2m]`$, and by (1.4) this has conditional probability at most

```math
C\,\mathrm{cap}(F)\,m^{1-d/2}\le C\,l\,m^{2-d/2}\le C_\delta\,l\,u^{(d-4)/2}.
```

To make the order of integration explicit, let the runs be $`\rho_1,\dots,\rho_r`$ in the chosen order. Under the product measure the starting vertex of $`\rho_i`$ is chosen with weight $`\frac{u'}m`$ per site and independently of $`\rho_1,\dots,\rho_{i-1}`$, and the increments of $`\rho_i`$ in the reading direction are those of an ordinary walk. Multiply the indicators in the order of reading. When a pair $`Y`$ begins, the set $`F`$ and the indicator that the blocks read before are bounded are functions of the past, and $`Y`$ is an ordinary walk of $`2m`$ steps from a site given by the past. So the bound above holds for the conditional expectation of the indicator of the contact of $`P`$, uniformly in the past. All other increments are integrated with the trivial bound one. Integrating from the last pair to the first, each of the at least $`\xi l/20`$ selected blocks gives one factor, and each of the at most $`\beta l`$ runs gives one factor $`u^{-d}`$ for its starting vertex. Hence the expected number of configurations with $`l`$ blocks is at most

```math
2l\,C^l\,u^{-d\beta l}\,\big(C_\delta lu^{(d-4)/2}\big)^{\xi l/20}\le2l\,\Big(C\,(C_\delta l)^{\xi/20}\,u^{\frac{\xi(d-4)}{40}-d\beta}\Big)^l .
```

(For small $`u`$ the bracket $`C_\delta lu^{(d-4)/2}`$ is less than one, since $`l\le2c_2R`$.) With $`\beta=\xi/(80d)`$ the exponent of $`u`$ is at least $`\xi/40-\xi/80=\xi/80\gt 0`$. Since $`l\le2c_2(\log(1/u))^2`$, the sum over $`l\ge c_1R`$ tends to zero. $`\square`$

## 14. From edge paths to block paths

**Lemma 14.1.** Let $`\pi`$ be a path with at least one edge in the traversed graph, and suppose that each of its edges is labelled by a block of $`\mathcal G`$ that traverses it.
(a) There is a path $`\Lambda_1,\dots,\Lambda_{k_0}`$ in $`\mathcal G`$ without repetitions, from the label of the first edge to the label of the last edge, such that to every nondefective $`\Lambda_i`$ with $`1\lt i\lt k_0`$ there belongs a set of at least $`(1-3\xi)\gamma m`$ steps of $`\pi`$, and the sets for different $`i`$ are disjoint.
(b) Among $`\Lambda_1,\dots,\Lambda_{k_0}`$ one can choose blocks $`L_1=\Lambda_1,L_2,\dots,L_k=\Lambda_{k_0}`$ that form a path in $`\mathcal G`$ without repetitions and without chords, that is, $`L_i`$ and $`L_j`$ are not adjacent if $`|i-j|\ge2`$.

*Proof.* Consecutive edges of $`\pi`$ share a vertex, so consecutive labels are equal or adjacent. Let $`\Lambda_1`$ be the first label. Go to its last occurrence. If this is not the last edge, let $`\Lambda_2`$ be the next label, go to its last occurrence, and so on until the last edge is reached. The labels $`\Lambda_1,\dots,\Lambda_{k_0}`$ are distinct, and consecutive ones are adjacent. Let $`1\lt i\lt k_0`$ and let $`P=\Lambda_i`$ be nondefective. Just after the last occurrence of $`\Lambda_{i-1}`$ there is a maximal string of edges of $`\pi`$ with label $`P`$. It starts at a vertex $`y\in V(\Lambda_{i-1})\cap V(P)`$. The string does not reach the end of $`\pi`$, because $`P`$ is not the last label. Let $`Q\neq P`$ be the label after the string. It starts at a vertex $`y'\in V(P)\cap V(Q)`$. We have $`Q\ne\Lambda_{i-1}`$ since $`\Lambda_{i-1}`$ does not occur any more. As $`P`$ is nondefective, $`\Lambda_{i-1}`$ and $`Q`$ are the two chronological neighbours of $`P`$. By Lemma 13.1, whose statement is symmetric under reversal, the string has at least $`(1-3\xi)\gamma m`$ steps. Strings for different $`i`$ have different labels, so they are disjoint. This is (a). For (b) take a shortest path from $`\Lambda_1`$ to $`\Lambda_{k_0}`$ in the subgraph of $`\mathcal G`$ induced by $`\{\Lambda_1,\dots,\Lambda_{k_0}\}`$. A shortest path has no chords. $`\square`$

## 15. Fast crossings of a local ball are unlikely

**Proposition 15.1.** Let $`\varepsilon\in(0,1/4)`$. There is $`\alpha\in(0,1)`$, depending on $`d,\varepsilon`$, such that, uniformly in $`x\in\mathbb R^d`$ and $`u'\in[u,(1+\alpha)u]`$, the following event has probability tending to zero as $`u\downarrow0`$: the interlacement graph at level $`u'`$ has a path inside $`B(x,3R\sqrt n)`$ whose endpoints are at distance at least $`R\sqrt n`$ and which has at most $`(1-\varepsilon)R\sqrt n\,H_u`$ edges.

*Proof.* Let $`\alpha=\varepsilon/100`$, $`\xi=\varepsilon/100`$, $`\beta=\xi/(80d)`$, and let $`\delta\le\delta_2`$ be small, to be fixed below. Recall that $`\sqrt n\,H_u=\varsigma\gamma n`$. Put

```math
K=\Big\lfloor\Big(1-\frac\varepsilon2\Big)\frac{\varsigma R}\delta\Big\rfloor ,\qquad\theta=2\sqrt d .
```

Work on the event $`\Omega_2`$ that all blocks in $`\mathcal G`$ are bounded and that every simple path of $`K`$ blocks in $`\mathcal G`$ has fewer than $`\xi K`$ defective blocks. By Lemmas 11.2(c) and 13.2 its probability tends to one. Let $`\pi`$ be a path as in the statement, from $`y_0`$ to $`y_1`$. Each edge of $`\pi`$ is traversed by a block that meets the ball. Choose one such block as its label.

*Few blocks.* Take the path $`\Lambda_1,\dots,\Lambda_{k_0}`$ of Lemma 14.1(a). If $`k_0\gt K`$, its first $`K`$ blocks form a simple path. At least $`K-1-\xi K`$ of the blocks $`\Lambda_2,\dots,\Lambda_K`$ are nondefective, and all of them have indices strictly between $`1`$ and $`k_0`$. So $`\pi`$ has at least $`(K-1-\xi K)(1-3\xi)\gamma m`$ edges. For small $`u`$ this is at least $`(1-5\xi)(1-\varepsilon/2)\varsigma\gamma Rn\gt (1-\varepsilon)\varsigma\gamma Rn`$, because $`m/n\to\delta`$ and $`5\xi=\varepsilon/20`$. This is a contradiction. So $`k_0\le K`$, and the chordless path $`L_1,\dots,L_k`$ of Lemma 14.1(b) has $`k\le K`$.

*Structure of a chordless path.* If two blocks of the path are chronological neighbours, they are adjacent in $`\mathcal G`$, so they are consecutive on the path. Hence the maximal runs of $`\{L_1,\dots,L_k\}`$ are strings of consecutive blocks of the path, each read forwards or backwards in time. Let there be $`r`$ strings, of lengths $`j_1,\dots,j_r`$. Between the last block (the *exit* block) of a string and the first block (the *entry* block) of the next one there is a contact.

*Displacement.* Choose a finite set $`\mathcal N`$ of unit vectors, depending on $`d,\varepsilon`$, such that every unit vector has inner product at least $`1-\varepsilon/8`$ with one of them. So for some $`f\in\mathcal N`$, $`f\cdot(y_1-y_0)\ge(1-\varepsilon/8)R\sqrt n`$. Choose common vertices of the exit and entry blocks at each contact. Going from $`y_0\in V(L_1)`$ through these vertices to $`y_1\in V(L_k)`$ we get $`f\cdot(y_1-y_0)\le\sum_{i=1}^r\Delta_i`$. Here, for a string with blocks $`Q_1,\dots,Q_j`$ in the direction of the path, $`\Delta_i=D(Q_1)`$ if $`j=1`$, and

```math
\Delta_i=D(Q_1)+D(Q_j)+\sum_{g=2}^{j-1}f\cdot(\text{increment of }Q_g\text{ in reading direction})\quad\text{if }j\ge2 .
```

*First moment.* So the probability of the event in the proposition, up to $`P(\Omega_2^c)`$, is at most

```math
\sum_{f\in\mathcal N}e^{-\theta(1-\varepsilon/8)R}\sum_{k\le K}\sum_{r,(j_i),\text{directions}}E\sum\ \exp\Big(\frac\theta{\sqrt n}\sum_i\Delta_i\Big),
```

where the inner sum is over tuples of runs with these lengths and directions, with all blocks bounded, with the first block meeting $`B(x,3R\sqrt n)`$, and with contacts between exit and next entry blocks. By the structure of a chordless path the strings are maximal runs of a set of blocks, so Lemma 11.1 applies, also if two strings lie on the same trajectory. With $`r\le K\le C_\delta R`$ the inner expectation is at most twice the integral over the product measure. We integrate the last string first and go backwards. When a string is integrated, the exit block $`Q`$ of the string before it is fixed and bounded, and the bound for the integral does not depend on $`Q`$. So the bounds multiply. In one string the factors are as follows.

- Interior blocks. Since $`\cosh t-1=\sum_{k\ge1}t^{2k}/(2k)!\le\frac{t^2}2e^{t^2}`$,

```math
E_0\exp\Big(\frac\theta{\sqrt n}f\cdot S_m\Big)=\Big(\frac1d\sum_{i=1}^d\cosh\frac{\theta f_i}{\sqrt n}\Big)^m\le\Big(1+\frac{\theta^2}{2dn}e^{\theta^2/n}\Big)^m\le e^{(2+o(1))\delta},
```

since $`\sum f_i^2=1`$, $`\theta^2/(2d)=2`$ and $`m\le\delta n`$.
- Exit block of a string with $`j\ge2`$. By (1.2), $`E_0e^{\theta D(P)/\sqrt n}\le1+C\sqrt\delta`$, as in Lemma 11.2(a).
- Entry block of a string that is not the first one. It must hit $`V(Q)`$ for the bounded exit block $`Q`$ of the previous string. By Lemma 11.2(a) the integral of $`e^{\theta D/\sqrt n}`$ is at most $`u'm[(1+\xi)\kappa+C\sqrt\delta+o(1)]\le\delta(1+\alpha)(1+\xi+C\sqrt\delta+o(1))`$, because $`um\le\delta/\kappa`$.
- First block of the path. By Lemma 11.2(b) it gives at most $`u^{-d}`$.

If $`j=1`$, the entry block is also the exit block and is counted once. Given the entry block, the other blocks of a string are ordinary walks from its end in the reading direction, by reversibility, so the factors multiply. Let

```math
\tau=\delta(1+\alpha)(1+\xi+C\sqrt\delta+o(1))(1+C\sqrt\delta).
```

For given $`k`$ and $`r`$ there are $`\binom{k-1}{r-1}`$ choices of lengths and at most $`2^r`$ choices of directions. So the sum over $`r,(j_i)`$ and directions for fixed $`k`$ is at most

```math
2u^{-d}(1+C\sqrt\delta)e^{(2+o(1))\delta k}\sum_{r=1}^k\binom{k-1}{r-1}2^r\tau^{r-1}=4u^{-d}(1+C\sqrt\delta)e^{(2+o(1))\delta k}(1+2\tau)^{k-1}\le Cu^{-d}e^{(2\delta+2\tau+o(1)\delta)K}.
```

*Conclusion.* With $`\alpha=\xi=\varepsilon/100`$ we can fix $`\delta`$ so small that for small $`u`$, $`2\delta+2\tau+o(1)\delta\le4\delta(1+\varepsilon/8)`$. Then the exponent is at most

```math
4\Big(1+\frac\varepsilon8\Big)\delta K\le4\Big(1+\frac\varepsilon8\Big)\Big(1-\frac\varepsilon2\Big)\varsigma R\le\Big(1-\frac{3\varepsilon}8\Big)\theta R ,
```

because $`4\varsigma=2\sqrt d=\theta`$. The total probability is at most $`P(\Omega_2^c)+C|\mathcal N|Ku^{-d}\exp(-\frac\varepsilon4\theta R)`$. This tends to zero because $`R=(\log(1/u))^2`$. All bounds are uniform in $`x`$ and $`u'`$. $`\square`$

## 16. Decoupling of two distant balls

**Lemma 16.1.** There are $`C_6,L_0,c`$ depending on $`d`$ such that the following holds. Let $`L\ge L_0`$, $`x,y\in\mathbb R^d`$, $`D=|x-y|`$, $`A=B(x,3L)`$, $`F=B(y,3L)`$, $`0\lt b\le1`$ and $`D/L\ge C_6b^{-1/(d-2)}`$. Let $`\mathcal E_A`$ and $`\mathcal E_F`$ be increasing events that depend only on the traversed edges with both ends in $`A`$ and in $`F`$, respectively. Then for every level $`a\gt 0`$, with $`\mathbb P_a`$ the law of the process at level $`a`$,

```math
\mathbb P_a(\mathcal E_A\cap\mathcal E_F)\le\mathbb P_{(1+b)a}(\mathcal E_A)\,\mathbb P_{(1+b)a}(\mathcal E_F)+2\exp(-c\,b\,a\,L^{d-2}).
```

*Proof.* Take $`C_6\ge100`$. Then $`A`$ and $`F`$ are disjoint. Let $`e_*=e_A+e_F`$ and $`\Sigma=\mathrm{cap}(A)+\mathrm{cap}(F)`$, so $`cL^{d-2}\le\Sigma\le CL^{d-2}`$ by (1.6). Let $`A'=B(x,D/4)`$ and $`F'=B(y,D/4)`$.

*The next entrance.* Let $`z\notin A'\cup F'`$, let $`h`$ be the first hitting time of $`A\cup F`$ and $`g\in A`$. We claim $`P_z(h\lt \infty,S_h=g)\le CD^{2-d}e_A(g)`$. The left side is at most the probability that the first visit to $`A`$ is at $`g`$. By reversal this is the expected number of visits to $`z`$ of a walk from $`g`$ before its first return to $`A`$. Before it can visit $`z`$ the walk must leave $`B(x,D/8)`$ without a return to $`A`$. At its exit point $`z'`$ it has distance at least $`D/8-1\ge D/16`$ from $`z`$, so the expected number of later visits to $`z`$ is at most $`CD^{2-d}`$ by (1.3). The probability to leave $`B(x,D/8)`$ before a return to $`A`$ is at most $`2e_A(g)`$, since from $`z'`$ the walk never hits $`A`$ with probability at least $`1-C(L/D)^{d-2}\ge1/2`$ by (1.4) and (1.6), if $`C_6`$ is large. This proves the claim. The same holds for $`g\in F`$. So with $`C_7`$ large and

```math
p=C_7D^{2-d}\Sigma\le C(L/D)^{d-2}\le b/16
```

(for $`C_6`$ large) we have $`P_z(h\lt \infty,S_h=g)\le p\,e_*(g)/\Sigma`$ for all $`g\in A\cup F`$.

*Construction at level $`a`$.* The edges with both ends in $`A`$ or both in $`F`$ are traversed only after the first entrance to $`A\cup F`$. The trajectories that hit $`A\cup F`$ enter it first at $`g`$ in independent Poisson numbers with means $`a\,e_{A\cup F}(g)`$ and then follow ordinary walks. Follow each walk until it leaves $`A'`$ (if $`g\in A`$) or $`F'`$ (if $`g\in F`$). This is an *excursion*. It uses edges only in the ball where it started. From its exit point $`z`$ the walk either never enters $`A\cup F`$ again or enters it next at $`g`$ with the probability above, and then makes a new excursion. Realise this as follows. Let $`(g_i,Y_i)`$, $`i\ge1`$, be a sequence of independent *spare walks*, where $`g_i`$ has law $`e_*/\Sigma`$ and $`Y_i`$ is an ordinary walk from $`g_i`$. At each exit point $`z`$ make a request with probability $`p`$, otherwise stop this trajectory. At a request take the next unused spare walk and accept it with probability $`P_z(h\lt \infty,S_h=g_i)\Sigma/(p\,e_*(g_i))\le1`$. If it is rejected, stop the trajectory. If it is accepted, continue with $`Y_i`$ until its exit. By the Markov property this gives the correct joint law of the edges in $`A`$ and in $`F`$. The exit point is the exit point of a ball $`A'`$ or $`F'`$, and it is outside $`A'\cup F'`$ because $`D/4+1\lt 3D/4`$.

*Comparison.* Let $`\mathcal P_A`$ and $`\mathcal P_F`$ be independent Poisson families of ordinary walks started in $`A`$ with intensity $`a\,e_A`$ and in $`F`$ with intensity $`a\,e_F`$. Since $`e_{A\cup F}\le e_A`$ on $`A`$ and $`\le e_F`$ on $`F`$, the initial walks can be obtained by independent thinning of $`\mathcal P_A\cup\mathcal P_F`$. Let $`N_b`$ be an independent Poisson number of mean $`ba\Sigma`$. The first $`N_b`$ spare walks split into two independent Poisson families with intensities $`ba\,e_A`$ and $`ba\,e_F`$. So the edges in $`A`$ traversed by $`\mathcal P_A`$ and by those of the first $`N_b`$ spare walks that start in $`A`$ have the law of the process at level $`(1+b)a`$ in $`A`$. The same holds in $`F`$, and the two are independent. If the total number $`N_{\mathrm{req}}`$ of requests is at most $`N_b`$, all edges in $`A`$ and in $`F`$ of the level $`a`$ process are contained in these two sets. As the events are increasing,

```math
\mathbb P_a(\mathcal E_A\cap\mathcal E_F)\le\mathbb P_{(1+b)a}(\mathcal E_A)\mathbb P_{(1+b)a}(\mathcal E_F)+P(N_{\mathrm{req}}\gt N_b).
```

*Requests.* The number of requests of one initial trajectory is dominated by a variable $`g`$ with $`P(g\ge i)=p^i`$, for which $`E2^g=\frac{1-p}{1-2p}\le1+2p`$ since $`p\le1/4`$. The number of initial trajectories is Poisson with mean at most $`a\Sigma`$. So $`E2^{N_{\mathrm{req}}}\le e^{2pa\Sigma}`$ and

```math
P(N_{\mathrm{req}}\ge ba\Sigma/2)\le\exp\big(2pa\Sigma-\tfrac{\log2}2ba\Sigma\big)\le\exp(-ba\Sigma/5),
```

because $`2p\le b/8`$. Also $`P(N_b\le ba\Sigma/2)\le\exp(-cba\Sigma)`$ by the Chernoff bound. With $`\Sigma\ge cL^{d-2}`$ the lemma follows. $`\square`$

## 17. From local balls to all scales

**Lemma 17.1.** Let $`\varepsilon\in(0,1/4)`$. For each sufficiently small $`u`$ there are $`s_j\uparrow\infty`$ such that the probability at level $`u`$ of the event $`\mathcal E_j`$, that there is a path in the interlacement graph inside $`B(0,3s_j)`$ with endpoints at distance at least $`s_j`$ and with at most $`(1-\varepsilon)s_jH_u`$ edges, tends to zero as $`j\to\infty`$.

*Proof.* Let $`\varepsilon_0=\varepsilon/2`$, $`\zeta_j=\varepsilon2^{-j-2}`$ and $`\varepsilon_{j+1}=\varepsilon_j+\zeta_j`$, so $`\varepsilon_j\lt \varepsilon`$ for all $`j`$. Let $`\alpha`$ be the constant of Proposition 15.1 for $`\varepsilon_0`$. Choose $`b_0\in(0,1)`$ such that $`\prod_{j\ge0}(1+b_02^{-j})\le1+\alpha`$, put $`b_j=b_02^{-j}`$ and $`u_j=u\prod_{i\ge j}(1+b_i)`$. Then $`u\le u_j\le(1+\alpha)u`$ and $`u_j=(1+b_j)u_{j+1}`$. Let

```math
s_0=R\sqrt n,\qquad s_{j+1}=M_js_j,\qquad M_j=M_08^j,
```

with a large integer $`M_0=M_0(d,\varepsilon,b_0)`$. Let $`\mathcal E_j(x)`$ be the event that there is a path in $`B(x,3s_j)`$ with endpoints at distance at least $`s_j`$ and at most $`(1-\varepsilon_j)s_jH_u`$ edges. Let $`p_j=\sup_{x\in\mathbb R^d}\mathbb P_{u_j}(\mathcal E_j(x))`$. By Proposition 15.1 $`p_0\to0`$ as $`u\downarrow0`$.

*Two crossings.* Let $`x_0,x_1,\dots`$ be the vertices of a path that realises $`\mathcal E_{j+1}(x)`$. Let $`I=\lfloor s_{j+1}/(s_j+2)\rfloor`$ and let $`\tau_i`$ be the first index with $`|x_{\tau_i}-x_0|\ge i(s_j+2)`$, $`0\le i\le I`$. These exist, and $`|x_{\tau_i}-x_0|\lt i(s_j+2)+1`$ for all $`i`$. So $`|x_{\tau_{i+1}}-x_{\tau_i}|\ge s_j+1`$ for $`i\lt I`$, and the first index $`\sigma_i\gt \tau_i`$ with $`|x_{\sigma_i}-x_{\tau_i}|\ge s_j`$ is at most $`\tau_{i+1}`$. The $`I`$ subpaths from $`\tau_i`$ to $`\sigma_i`$, $`0\le i\lt I`$, use disjoint sets of steps. We have $`I\ge M_j(1-2/s_j-1/M_j)\ge(1-\zeta_j/4)M_j`$, for all $`j`$, if $`M_0`$ is large and $`u`$ is small, because $`\zeta_jM_j`$ and $`\zeta_js_j`$ grow with $`j`$. The number of subpaths with more than $`(1-\varepsilon_j)s_jH_u`$ edges is at most

```math
\frac{(1-\varepsilon_{j+1})M_j}{1-\varepsilon_j}\le(1-\zeta_j)M_j .
```

So at least $`\frac34\zeta_jM_j`$ of them are cheap. For the first and the last cheap one the indices $`i`$ differ by at least $`\frac34\zeta_jM_j-1`$. So their starting vertices are at distance at least $`(\frac34\zeta_jM_j-1)(s_j+2)-1`$. Round each starting vertex to a nearest point of the grid $`x+\frac{s_j}{\sqrt d}\mathbb Z^d`$, at distance at most $`s_j/2`$. A cheap subpath stays within $`s_j+1`$ of its start, so it lies in the ball of radius $`3s_j`$ around the rounded point and realises $`\mathcal E_j`$ there. The two rounded points are at distance at least $`\frac12\zeta_jM_js_j`$ if $`M_0`$ is large. They belong to a set of at most $`C M_j^d`$ grid points in $`B(x,4s_{j+1})`$.

*Recursion.* For $`M_0`$ large, $`\frac12\zeta_jM_j=\frac\varepsilon8M_04^j\ge C_6b_j^{-1/(d-2)}`$ for all $`j`$. The events $`\mathcal E_j(\cdot)`$ are increasing and depend on edges inside the balls. So Lemma 16.1 with $`L=s_j`$, $`b=b_j`$, $`a=u_{j+1}`$ and a union bound over pairs of grid points give, with $`C_8\ge1`$ and $`A_j=C_8M_j^{2d}`$,

```math
p_{j+1}\le A_j\max\big(p_j^2,\ \exp(-c\,b_ju\,s_j^{d-2})\big).
```

Let $`\Theta=1+\sum_{j\ge0}2^{-j-1}\log A_j\lt \infty`$, and $`\Theta_j=\Theta-\sum_{i\lt j}2^{-i-1}\log A_i\ge1`$. For small $`u`$ we have $`p_0\le e^{-\Theta}`$ and $`c\,b_ju\,s_j^{d-2}\ge2^{j+1}\Theta`$ for all $`j`$. The second statement holds for $`j=0`$ because $`us_0^{d-2}=uR^{d-2}n^{(d-2)/2}\to\infty`$. It passes from $`j`$ to $`j+1`$ because the left side is multiplied by $`M_j^{d-2}/2\ge2`$. We show $`p_j\le\exp(-2^j\Theta_j)`$ by induction. It holds for $`j=0`$. If it holds for $`j`$, the maximum in the recursion is at most $`\exp(-2^{j+1}\Theta_j)`$, and $`p_{j+1}\le\exp(\log A_j-2^{j+1}\Theta_j)=\exp(-2^{j+1}\Theta_{j+1})`$. So $`p_j\to0`$. As $`\varepsilon_j\lt \varepsilon`$ and $`u\le u_j`$, monotonicity gives $`\mathbb P_u(\mathcal E_j)\le p_j`$. $`\square`$

## 18. The lower bound and the end of the proof

**Proposition 18.1.** $`\liminf_{u\downarrow0}\inf_{|v|=1}\rho_u(v)/H_u\ge1`$.

*Proof.* Let $`\varepsilon\in(0,1/4)`$ and let $`u`$ be so small that Lemma 17.1 applies. Suppose $`\rho_u(v)\lt (1-\varepsilon)H_u`$ for some $`v=z/|z|`$, $`z\in\mathbb Z^d\setminus\{0\}`$. Choose $`\lambda\in(1,2)`$ with $`\lambda\rho_u(v)\lt (1-\varepsilon)H_u`$. By (0.3), $`D_u([0]_u,[\lambda s_jv]_u)\le(1-\varepsilon)s_jH_u`$ with probability tending to one as $`j\to\infty`$. The distances $`|[0]_u|`$ and $`|[\lambda s_jv]_u-\lambda s_jv|`$ are tight in $`j`$. So with probability tending to one $`|[0]_u|\le s_j`$ and $`|[\lambda s_jv]_u-[0]_u|\ge s_j`$. Follow a shortest path from $`[0]_u`$ until its distance from its start is at least $`s_j`$ for the first time. This part lies in $`B(0,2s_j+1)\subset B(0,3s_j)`$, so $`\mathcal E_j`$ occurs. This contradicts Lemma 17.1. So $`\rho_u(v)\ge(1-\varepsilon)H_u`$ for all these $`v`$, and by continuity for all unit vectors. Let $`u\downarrow0`$ and then $`\varepsilon\downarrow0`$. $`\square`$

*Proof of the Theorem.* Propositions 10.1 and 18.1 give $`\sup_{|v|=1}|\rho_u(v)/H_u-1|\to0`$. Multiply by $`\sqrt u\,H_u=\frac\gamma2\sqrt{d/\kappa}`$, which does not depend on $`u`$ and lies in $`(0,\infty)`$ by Lemmas 2.1 and 3.1. For $`v=e_1`$ this is the assertion on $`a_d(u)`$. $`\square`$

## 19. What is taken from earlier work

- The question, the existence of $`\rho_u`$ and the bounds $`c_\epsilon u^{-1/2+\epsilon}\le\rho_u\le Cu^{-1/2}`$ are in arXiv 2612.01051 (Open problem 1, eq. (1) and (2)) and arXiv 2112.13390 (Theorems 1 and 2). The bounds are not used here. The existence of $`\rho_u`$ and the connectedness of the graph are used.
- The general strategy follows Y. Shmalo, "The low-intensity time constant of four-dimensional random interlacements" (Zenodo 25394496), which proves $`\sqrt u\,\rho_u(v)\to\gamma/\sqrt\kappa`$ in $`d=4`$, where $`\gamma,\kappa`$ are the constants with logarithmic normalisation. From there we take the comparison with branching Brownian motion, the exploration of a planar family of sites with a residual Poisson process, the block decomposition with runs and defects, the exponential tilt, the thinning coupling for two balls, and the induction over scales. That paper makes no statement for $`d\ge5`$. No lemma of it is cited here as proved. All steps are proved above for $`d\ge5`$.
- Different here: the linear scales $`n=1/(\kappa u)`$ without logarithms, the positivity of $`\gamma`$ and $`\kappa`$ and the exponential capacity tail by elementary arguments, the bounds $`u^{(d-4)/2}`$ for returns and contacts, the full grid $`\mathbb Z^2`$ with a direct proof of short open paths (Section 6), the trial in discrete generations with a universal law (Sections 7 and 8), the prefix length $`u^{-5/6}`$, the Cauchy-Schwarz proofs of Lemmas 5.2(b) and 11.2(a), and the grid $`\frac{s_j}{\sqrt d}\mathbb Z^d`$ in Section 17.
- Linear growth of the graph distance along the trace of one walk for $`d\ge5`$ is known (see the introduction of arXiv 2602.17076). Lemmas 2.1 and 2.2 give a self-contained proof of what is needed.
- Standard facts that are used: the entrance law of random interlacements (Sznitman, arXiv 0704.2560, Theorem 1.1), the Mecke formula and the mapping theorem for Poisson processes, Fekete's lemma, the inequalities of Azuma-Hoeffding, Hoeffding, Kolmogorov and Chernoff, Donsker's theorem and the Skorokhod representation.
