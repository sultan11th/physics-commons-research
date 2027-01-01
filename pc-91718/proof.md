# Proof: the thermal spanning tree has diameter $`n^{(1-\gamma)/2+o(1)}`$ for every $`0\lt \gamma\lt 1/3`$

## 0. Statement, conventions, outside results

**Main theorem.** Fix $`0\lt \gamma\lt 1/3`$ and deterministic $`\beta=\beta_n\gt 0`$ with $`\log\beta_n/\log n\to 1+\gamma`$. Let $`U_e`$ be i.i.d. uniform on $`[0,1]`$ over the edges of $`K_n`$. Given $`U`$, let $`T`$ be a spanning tree with probability proportional to $`\exp(-\beta\sum_{e\in T}U_e)`$, and let $`D_n`$ be its diameter in number of edges. Then for every $`\kappa\gt 0`$

```math
P\big(n^{(1-\gamma)/2-\kappa}\le D_n\le n^{(1-\gamma)/2+\kappa}\big)\to 1
```

under the joint law of $`U`$ and $`T`$. So $`\log D_n/\log n\to(1-\gamma)/2`$ in probability.

This is the middle line of Conjecture 1.3 of Makowiec, Salvi and Sun (arXiv:2410.16830v4), and it settles the exponent asked for in Problem 1 of Kúsz (arXiv:2410.18269v2).

**Conventions.** "Whp" means with probability tending to one. Graphs are finite multigraphs. Loops play no role in spanning trees. For a connected graph $`G`$ with edge weights (conductances) $`w`$, $`\mathrm{UST}(G)`$ is the law on spanning trees proportional to $`\prod_{e\in t}w_e`$, and $`Z(G)`$ is the sum of these products. $`G/A`$ is $`G`$ with the edge set (or vertex set) $`A`$ contracted. $`R(x\leftrightarrow y)`$ is effective resistance and $`C(x\leftrightarrow y)=1/R(x\leftrightarrow y)`$. For a vertex set $`A`$, $`\partial A`$ is the set of edges with exactly one endpoint in $`A`$. An edge is "inside $`W`$" when both endpoints are in $`W`$. "Polylog" means at most $`(\log n)^C`$ for a constant $`C`$ not depending on $`n`$.

**Standard facts on weighted spanning trees and walks.** These are textbook facts. Section 2 of arXiv:2410.16830v4 recalls Kirchhoff's formula, the series law, Rayleigh's principle, the spatial Markov property and Wilson's algorithm. We add one-line proofs of the less common forms.

- (F1) Kirchhoff: $`P(e\in T)=w_eR(e)`$. For a set $`Q`$ of roots let $`Z_Q`$ be the total weight of spanning forests in which every component contains exactly one root. Then $`Z_{Q\cup\{x\}}/Z_Q=R(x\leftrightarrow Q)`$. Indeed by the matrix tree theorem $`Z_Q`$ is the determinant of the weighted Laplacian with the rows and columns of $`Q`$ removed. So the ratio is the diagonal entry at $`x`$ of the inverse of this matrix, which is the voltage at $`x`$ when a unit current flows from $`x`$ to $`Q`$.
- (F2) Spatial Markov property: given which edges of a set $`F`$ are in $`T`$, the rest of $`T`$ is the UST of the graph in which the chosen edges are contracted and the others deleted.
- (F3) Rayleigh: $`R`$ does not increase when edges are added, weights are raised or vertices are identified.
- (F4) Wilson: the path of $`T`$ from $`x`$ to $`r`$ has the law of the loop erasure of the network walk from $`x`$ stopped at $`r`$. Lazy steps do not change this.
- (F5) For disjoint $`A,B`$ and $`x\notin A\cup B`$: $`P_x(\tau_A\lt \tau_B)\le C(x\leftrightarrow A)\,R(x\leftrightarrow B)`$. Indeed, looking at the last visit to $`x`$ before $`A\cup B`$, the left side is at most $`P_x(\tau_A\lt \tau_x^+)/P_x(\tau_{A\cup B}\lt \tau_x^+)\le P_x(\tau_A\lt \tau_x^+)/P_x(\tau_B\lt \tau_x^+)`$, and $`C(x\leftrightarrow A)`$ is the total weight at $`x`$ times $`P_x(\tau_A\lt \tau_x^+)`$.
- (F6) $`C(A\leftrightarrow B)\le\sum_{e\in\Pi}w_e`$ for every edge set $`\Pi`$ separating $`A`$ from $`B`$. $`R(x\leftrightarrow y)\le\sum_{e\in\pi}1/w_e`$ for every path $`\pi`$ from $`x`$ to $`y`$.

**Outside theorems used.**

- (T1) Makowiec, Salvi, Sun, arXiv:2410.16830v4, Proposition 4.2. There is a constant $`g_0\ge1`$ such that for $`\beta\ge n(\log n)^2`$, $`n^{-1/3}\le\epsilon\le1/\log n`$, $`\beta\epsilon\ge n\log n`$ and $`p_0=(1+g_0\epsilon)/n`$, whp $`\mathrm{diam}(T)\le\mathrm{diam}(T_{\mathcal C_1(p_0)})+O\big(n^{1/3}(\epsilon n^{1/3})^{-1/2}+(\log n)^6\big)`$. Here $`\mathcal C_1(p)`$ is the largest component of $`G_p=\{e:U_e\le p\}`$, and $`T_A`$ is the smallest subtree of $`T`$ that contains the vertex set $`A`$.
- (T2) Ding, Kim, Lubetzky, Peres, arXiv:0906.1839, Theorem 2. For $`p=(1+\epsilon)/n`$, $`\epsilon\to0`$, $`\epsilon^3n\to\infty`$, every graph property that has probability $`o(1)`$ in the following model has probability $`o(1)`$ for $`\mathcal C_1(p)`$. Let $`\mu\lt 1`$ solve $`\mu e^{-\mu}=(1+\epsilon)e^{-(1+\epsilon)}`$. Let $`\Lambda\sim\mathcal N(1+\epsilon-\mu,1/(\epsilon n))`$ and let $`D_u`$, $`u\in[n]`$, be i.i.d. Poisson$`(\Lambda)`$ conditioned so that $`\sum D_u1_{D_u\ge3}`$ is even. The kernel $`K`$ is a multigraph on the vertices with $`D_u\ge3`$, chosen uniformly among all multigraphs with these degrees. (Lemma 1.0(a) replaces this by a uniform matching of half-edges.) Each kernel edge is replaced by a path whose length is geometric, $`P(\mathsf L=j)=\mu^{j-1}(1-\mu)`$, independently. An independent Poisson$`(\mu)`$ Galton-Watson tree is attached to each vertex.
- (T3) Janson and Luczak, arXiv:0707.1786, Theorem 2.3 (after Molloy and Reed). Giant component of the uniform matching model with a given degree sequence.
- (T4) Cheeger bound, as stated in Makowiec, Salvi, Sun, arXiv:2311.01808, Theorem 2.2. If $`\Phi`$ is the bottleneck ratio of a lazy reversible chain with stationary law $`\pi`$, then $`|q_t(x,y)/\pi(y)-1|\le\frac12`$ for all $`t\ge 2\Phi^{-2}\log(2/\pi_{\min})`$. (Once it holds for one $`t`$ it holds for all later ones, because $`q_{t+1}(x,y)/\pi(y)`$ is an average of the numbers $`q_t(z,y)/\pi(y)`$.)

**Structure.** Section 1 reduces $`D_n`$ to the tree on the kernel. Section 2 is a square-root theorem for spanning trees on fast mixing weighted graphs, with a self-contained proof. Section 3 is percolation on the kernel. Section 4 is the new part: bumping, the depth bound and the merge bound. Section 5 concludes.

---

## 1. Reduction to the kernel

Fix a constant $`\kappa_0\ge1`$ with $`g_0\kappa_0\ge40`$ and put $`\epsilon_*=\kappa_0n\log n/\beta`$, $`\epsilon_0=g_0\epsilon_*`$, $`\epsilon_1=\frac54\epsilon_0`$, $`p_i=(1+\epsilon_i)/n`$, and $`g=\frac54g_0\kappa_0`$. So

```math
\epsilon_1=g\,\frac{n\log n}{\beta}=n^{-\gamma+o(1)},\qquad \beta(p_1-p_0)=\tfrac14g_0\kappa_0\log n\ge10\log n .
```

For $`n`$ large the hypotheses of (T1) hold, and those of (T2) hold for $`\epsilon_0`$ and $`\epsilon_1`$, because $`0\lt \gamma\lt 1/3`$.

Let $`G_1`$ be the graph $`\mathcal C_1(p_1)`$ with all its edges of $`G_{p_1}`$ and weights $`e^{-\beta U_e}`$. Let $`T_1\sim\mathrm{UST}(G_1)`$. For a tree $`t`$ and $`A_0:=V(\mathcal C_1(p_0))`$ write $`\mathrm{hull}(t)`$ for the smallest subtree of $`t`$ containing $`A_0`$.

**Lemma 1.0 (preliminaries on the giant).** Let $`p=(1+\epsilon)/n`$ with $`\epsilon=n^{-\gamma+o(1)}`$.

- (a) Whp the degrees in the model of (T2) are at most $`\Delta:=\lceil2/\gamma\rceil+3`$. Given such degrees, every event (also one that involves further randomness with a law depending only on the multigraph) that has probability $`o(1)`$ when $`K`$ is a uniform matching of the half-edges has probability $`o(1)`$ when $`K`$ is uniform among the multigraphs with these degrees.
- (b) Whp $`|\mathcal C_1(p)|\ge\frac32\epsilon n`$.
- (c) Whp $`G_p`$ has at most one component with at least $`1.2\,\epsilon n`$ vertices.

*Proof.* *Degrees.* We have $`1-\mu=(1+o(1))\epsilon`$ and $`\Lambda=(2+o(1))\epsilon`$ whp. Conditioning on an even sum costs a factor bounded by a constant, as both parities have probability bounded below. As $`P(D_u\ge k)\le(3\epsilon)^k`$, whp all degrees are at most $`\Delta`$. By Chebyshev, whp the kernel has $`N=(\frac43+o(1))\epsilon^3n`$ vertices, all but $`o(N)`$ of degree $`3`$, and $`(2+o(1))\epsilon^3n`$ edges.

(a) Let the degrees $`d_v\in[3,\Delta]`$ have sum $`2M`$ and number $`N`$, so $`2M\ge3N`$. Let $`\mathsf Q`$ be the law of the multigraph of a uniform matching and $`\mathsf U`$ the uniform law. A multigraph $`G`$ with $`\ell_v`$ loops at $`v`$ and $`m_{uv}`$ edges between $`u\ne v`$ comes from exactly $`\prod_vd_v!/f(G)`$ matchings, where $`f(G)=\prod_v2^{\ell_v}\ell_v!\prod_{u\lt v}m_{uv}!`$ (empty products and $`0!`$ are $`1`$). So $`d\mathsf U/d\mathsf Q=f/E_{\mathsf Q}f`$, and $`f\ge1`$. For every function $`h`$ of $`G`$ with values in $`[0,1]`$ (the conditional probability of the event given $`G`$), Cauchy-Schwarz gives

```math
E_{\mathsf U}h\le E_{\mathsf Q}[fh]\le(E_{\mathsf Q}f^2)^{1/2}(E_{\mathsf Q}h)^{1/2}.
```

It remains to bound $`E_{\mathsf Q}f^2`$. We have $`2^\ell\ell!\le(2\Delta)^\ell`$ and $`m!\le\Delta^{m-1}\le\Delta^{2\lfloor m/2\rfloor}`$ for $`m\ge1`$. So $`f^2\le y^S`$ with $`y=4\Delta^4`$ and $`S=\sum_v\ell_v+\sum_{u\lt v}\lfloor m_{uv}/2\rfloor`$. The number $`S`$ is the size of a family of pairwise disjoint objects, each a loop or a pair of parallel edges. Since $`y^S\le\sum_ky^k\binom Sk`$, it suffices to bound the expected number of sets of $`i`$ loops and $`j`$ pairs of parallel edges that are pairwise disjoint. Put $`r=i+2j\le M`$. There are at most $`(N\Delta^2)^i(N^2\Delta^4)^j/(i!\,j!)`$ possible sets, and each is present with probability $`\prod_{s=1}^r(2M-2s+1)^{-1}`$. By Stirling's formula with error bounds $`(2M-1)!!=\frac{(2M)!}{2^MM!}\ge(2M/e)^M`$. The geometric mean of the $`r`$ largest of the $`M`$ factors is at least that of all, so $`\prod_{s=1}^r(2M-2s+1)\ge(2M/e)^r\ge(3N/e)^r\ge N^r`$. Hence

```math
E_{\mathsf Q}f^2\le\sum_{i,j\ge0}\frac{(y\Delta^2)^i(y\Delta^4)^j}{i!\,j!}=\exp(y\Delta^2+y\Delta^4),
```

a constant. This proves (a).

(b) By (T2) it is enough to prove this in the model of (T2). Given the kernel with $`(2+o(1))\epsilon^3n`$ edges, the number of vertices of the 2-core has mean $`(2+o(1))\epsilon^2n`$ and variance $`O(\epsilon^3n\cdot\epsilon^{-2})`$, as a geometric length has mean $`1/(1-\mu)`$ and variance at most $`1/(1-\mu)^2`$. A Poisson$`(\mu)`$ Galton-Watson tree has expected size $`1/(1-\mu)`$ and variance $`\mu/(1-\mu)^3`$. So, given a 2-core with $`(2+o(1))\epsilon^2n`$ vertices, the number of all vertices has mean $`(2+o(1))\epsilon n`$ and variance $`O(\epsilon^2n\cdot\epsilon^{-3})`$. In both steps the variance divided by the squared mean is $`O(1/(\epsilon^3n))\to0`$. By Chebyshev the size is $`(2+o(1))\epsilon n`$ whp.

(c) Let $`S`$ be a vertex set with $`|S|\ge1.2\,\epsilon n`$. The event that $`S`$ is a component of $`G_p`$ is independent of the edges inside $`S^c`$. There $`(n-|S|)p\le(1-1.2\epsilon)(1+\epsilon)\le1-x`$ with $`x=0.2\,\epsilon`$. If the component of a vertex in $`G_p[S^c]`$ has at least $`j+1`$ vertices, then the first $`j`$ steps of its exploration find at least $`j`$ new vertices. The number found is dominated by a binomial variable with mean at most $`(1-x)j`$. By the Chernoff bound $`P(\mathrm{Bin}\ge\nu+t)\le\exp(-t^2/(2\nu+2t/3))`$ (used with a mean raised to $`\nu=(1-x)j`$ and $`t=xj`$) this has probability at most $`e^{-x^2j/2}`$. Take $`j=\lceil1.2\,\epsilon n\rceil-1`$. Sum over the at most $`n`$ start vertices and over $`S`$, where the expected number of components is at most $`n`$. The probability of two such components is at most $`n^2\exp(-0.02\,\epsilon^3n)`$ for $`n`$ large. This tends to zero because $`\epsilon^3n=n^{1-3\gamma+o(1)}`$. $`\square`$

*Remark.* Theorem 2.9 of arXiv:2410.16830v4 also concerns the size of $`\mathcal C_1(p)`$. As printed it bounds the probability that the size is atypical *and* the excess is large, so we do not use it for (b).

**Lemma 1.1 (confinement).** For every $`U`$, the probability (over $`T`$) that some $`T`$-path between two vertices of $`A_0`$ uses an edge with $`U_e\gt p_1`$ is at most $`n^4e^{-\beta(p_1-p_0)}\le n^{-6}`$.

*Proof.* Suppose $`f\in T`$ has $`U_f\gt p_1`$ and lies on the $`T`$-path between $`x,y\in A_0`$. Then $`T-f`$ has two parts separating $`x`$ from $`y`$. A path from $`x`$ to $`y`$ in $`G_{p_0}`$ contains an edge $`h`$ joining the two parts, and $`U_h\le p_0`$. The tree $`T-f+h`$ has weight at least $`e^{\beta(p_1-p_0)}`$ times that of $`T`$. For fixed $`(f,h)`$ the map $`T\mapsto T-f+h`$ is injective. Sum over at most $`n^4`$ pairs. $`\square`$

**Lemma 1.2 (hull comparison).** Suppose $`\mathcal C_1(p_0)\subset\mathcal C_1(p_1)`$. Then the laws of $`\mathrm{hull}(T)`$ and $`\mathrm{hull}(T_1)`$, given $`U`$, are within total variation distance $`n^{-6}`$.

*Proof.* Let $`S`$ be a tree in $`G_1`$ that contains $`A_0`$ and whose leaves are in $`A_0`$. For a spanning tree $`t`$ of $`K_n`$ or of $`G_1`$ we have $`\mathrm{hull}(t)=S`$ if and only if $`S\subset t`$. Order the edges of $`S`$ as $`f_1,\dots,f_k`$. By (F1) and (F2), $`P(S\subset T)=\prod_iw_{f_i}R^{(i)}(f_i)`$, where $`R^{(i)}`$ is the resistance in $`K_n/\{f_1,\dots,f_{i-1}\}`$. The same formula holds for $`T_1`$ with $`G_1`$ in place of $`K_n`$. As $`G_1`$ is a subgraph of $`K_n`$, (F3) gives $`P(S\subset T)\le P(S\subset T_1)`$ for every such $`S`$. By Lemma 1.1 the sum over $`S`$ of the left side is at least $`1-n^{-6}`$: if no edge above $`p_1`$ is used, the hull is a connected subgraph of $`G_{p_1}`$ containing $`A_0`$, so it lies in $`G_1`$. The sum of the right side is $`1`$. Two such families with one dominated by the other differ in total variation by at most $`n^{-6}`$. $`\square`$

**Lemma 1.3.** Whp $`\mathcal C_1(p_0)\subset\mathcal C_1(p_1)`$, and every vertex of $`G_1`$ is within $`T_1`$-distance $`\ell_1+1`$ of $`A_0`$, where $`\ell_1=\lceil 12\,\epsilon_0^{-1}\log n\rceil`$.

*Proof.* By Lemma 1.0(b), whp $`|\mathcal C_1(p_0)|\ge\frac32\epsilon_0n=1.2\,\epsilon_1n`$. So the component of $`G_{p_1}`$ that contains $`\mathcal C_1(p_0)`$ and the largest component $`\mathcal C_1(p_1)`$ both have at least $`1.2\,\epsilon_1n`$ vertices. By Lemma 1.0(c) with $`\epsilon=\epsilon_1`$ they are equal whp. This gives the inclusion. The $`T_1`$-path from a vertex to its first vertex in $`A_0`$ is, without its last edge, a simple path of $`G_{p_1}`$ that avoids $`A_0`$. For a fixed vertex set $`S`$ with $`|S|\ge\frac32\epsilon_0n`$, the event that $`S`$ is a component of $`G_{p_0}`$ depends only on edges touching $`S`$. It is independent of the edges inside $`S^c`$. The expected number of simple paths with $`\ell_1`$ edges in $`G_{p_1}[S^c]`$ is at most $`n\big((n-|S|)p_1\big)^{\ell_1}\le n\big((1-\frac32\epsilon_0)(1+\frac54\epsilon_0)\big)^{\ell_1}\le ne^{-\epsilon_0\ell_1/4}\le n^{-2}`$. Summing over $`S`$ and using that $`G_{p_0}`$ has at most $`n`$ components, the probability that such a path exists outside some component with at least $`\frac32\epsilon_0n`$ vertices is at most $`n\cdot n^{-2}`$. $`\square`$

**Corollary 1.4.** There is a coupling of $`T`$ and $`T_1`$ such that whp

```math
\mathrm{diam}(T_1)-2(\ell_1+1)\le D_n\le\mathrm{diam}(T_1)+O\big(n^{1/6}\epsilon_*^{-1/2}+(\log n)^6\big).
```

*Proof.* Couple so that the hulls agree with probability at least $`1-n^{-6}`$. Then $`D_n\ge\mathrm{diam}(\mathrm{hull}(T))=\mathrm{diam}(\mathrm{hull}(T_1))\ge\mathrm{diam}(T_1)-2(\ell_1+1)`$. The upper bound is (T1) with $`\mathrm{diam}(\mathrm{hull}(T_1))\le\mathrm{diam}(T_1)`$. $`\square`$

**The kernel tree.** Given the graph $`G_1`$, the energies on its edges are i.i.d. uniform on $`[0,p_1]`$. Any event about ($`G_1`$, energies, $`T_1`$) with conditional probability $`h(G_1)`$ given $`G_1`$ has probability $`o(1)`$ as soon as $`h\to0`$ in probability in the model of (T2), because $`\{h\gt \xi\}`$ is a graph property for each $`\xi\gt 0`$. So from now on $`G_1`$ is the model of (T2) with $`\epsilon=\epsilon_1`$. Its kernel is $`K`$, with $`N`$ vertices. By Lemma 1.0(a) we may and do take $`K`$ to be a uniform matching of the half-edges. The path lengths, the trees, the energies and the spanning trees are the further randomness in that lemma.

*Facts on $`K`$.* By the proof of Lemma 1.0, $`1-\mu=(1+o(1))\epsilon_1`$, and whp $`N=(\frac43+o(1))\epsilon_1^3n=n^{1-3\gamma+o(1)}`$, all degrees are in $`[3,\Delta]`$, and all but $`o(N)`$ of them equal $`3`$.

Give the kernel edge $`e`$ with path $`e_1,\dots,e_{\mathsf L}`$ the resistance $`r_e=\sum_{k}e^{-\beta(p_1-U_{e_k})}`$ and the conductance $`w_e=1/r_e=:n^{X_e}`$. This is the series law, with all conductances multiplied by $`e^{\beta p_1}`$, which changes no tree law. The $`X_e`$ are i.i.d. given the graph $`K`$. Let $`T_K\sim\mathrm{UST}(K,w)`$.

**Lemma 1.5 (law of the kernel weights).** For every fixed $`s\gt 0`$, $`P(X_e\gt s)\to q(s):=\dfrac{g}{g+s}`$.

*Proof.* The variables $`V_k=\beta(p_1-U_{e_k})`$ are i.i.d. uniform on $`[0,\beta p_1]`$. Let $`M_*=\min_kV_k`$. With $`z=1-\frac{s\log n}{\beta p_1}`$,

```math
P(M_*\gt s\log n)=E[z^{\mathsf L}]=\frac{(1-\mu)z}{1-\mu z}=\frac{(1-\mu)z}{(1-\mu)+\mu(1-z)}\longrightarrow\frac{g}{g+s},
```

since $`1-\mu\sim\epsilon_1=g\,n\log n/\beta`$ and $`1-z\sim s\,n\log n/\beta`$. Clearly $`r_e\ge e^{-M_*}`$, so $`X_e\le M_*/\log n`$. Given $`\mathsf L`$ and $`M_*\le\beta p_1/2`$, the other $`V_k`$ are i.i.d. uniform on $`[M_*,\beta p_1]`$, so $`E[r_ee^{M_*}\mid\mathsf L,M_*]\le1+\mathsf L\cdot\frac{2}{\beta p_1}`$. Its mean over $`\mathsf L`$ is bounded, because $`E[\mathsf L]/(\beta p_1)\sim(\epsilon_1\beta/n)^{-1}\to0`$. So $`r_e\le e^{-M_*}\log n`$ with probability tending to one, and $`X_e\ge M_*/\log n-\frac{\log\log n}{\log n}`$. The limit is continuous in $`s`$. $`\square`$

**Lemma 1.6 (from $`T_K`$ to $`T_1`$).** Let $`\kappa\gt 0`$. Whp, if $`\mathrm{diam}(T_K)\ge n^{\kappa}`$, then

```math
\tfrac18\,\epsilon_1^{-1}n^{-\kappa}\,\mathrm{diam}(T_K)\le\mathrm{diam}(T_1)\le(\mathrm{diam}(T_K)+6)\,20\,\epsilon_1^{-1}\log n .
```

(The coupling of $`T_1`$ and $`T_K`$ is the one in the proof.)

*Proof.* $`T_1`$ consists of the attached trees and a UST of the 2-core. In the 2-core, by the series law, the set of kernel edges whose whole path lies in the tree has the law of $`T_K`$, and every other kernel path misses exactly one of its edges. *Upper bound.* All path lengths are at most $`20\epsilon_1^{-1}\log n`$ whp, since $`P(\mathsf L\gt h)=\mu^h`$ and there are at most $`n^2`$ paths. All attached trees have height at most this, since a Poisson$`(\mu)`$ tree has height at least $`h`$ with probability at most $`\mu^h`$ and there are at most $`n`$ trees. A path of $`T_1`$ has at most $`\mathrm{diam}(T_K)`$ full kernel paths, at most two partial ones at each end, and at most two tree parts. *Lower bound.* Call a kernel edge short if $`\mathsf L\le\epsilon_1^{-1}n^{-\kappa}`$. This has probability at most $`2n^{-\kappa}`$. Take $`\ell_0=\lceil8/\kappa\rceil`$. There are at most $`N\Delta^{\ell_0}`$ simple paths in $`K`$ with $`\ell_0`$ edges. The probability that one of them has at least $`\ell_0/2`$ short edges is at most $`n\Delta^{\ell_0}2^{\ell_0}(2n^{-\kappa})^{\ell_0/2}=O(n^{-3})`$. So whp in every simple path with $`d\ge\ell_0`$ edges at least $`\frac12\lfloor d/\ell_0\rfloor\ell_0\ge d/4`$ edges are not short. Apply this to a longest path of $`T_K`$. $`\square`$

*Remark.* $`n^{\kappa}`$ is only needed to exceed $`\ell_0`$.

So the Main theorem follows from the following statement (the final arithmetic is in section 5).

> **Theorem B (kernel theorem).** In the setting above, for every $`\kappa\gt 0`$, whp $`N^{1/2}n^{-\kappa}\le\mathrm{diam}(T_K)\le N^{1/2}n^{\kappa}`$.

*Numerical illustration.* Sizes that can be sampled exactly are small, and no step of the proof rests on them. See `runs/kernel_summary.txt`.

All that is used about $`(K,w)`$ in sections 3 to 5 is the following. Given the degrees (between $`3`$ and $`\Delta`$, all but $`o(N)`$ equal to $`3`$), $`K`$ is a uniform matching of half-edges, $`N=n^{a+o(1)}`$ with $`a=1-3\gamma\gt 0`$, and the edge marks $`X_e`$ are i.i.d. with $`P(X_e\gt s)\to q(s)=g/(g+s)`$ for $`s\gt 0`$.

---

## 2. A square-root theorem with explicit losses

**Theorem 2.1.** Let $`G`$ be a connected weighted multigraph with $`m`$ vertices, let $`X`$ be its lazy walk, with transition kernel $`q_t`$ and stationary law $`\pi`$. Let $`\Theta`$ be a real number such that

- (a) $`\frac1{\Theta m}\le\pi(x)\le\frac{\Theta}m`$ for all $`x`$,
- (b) there is an integer $`1\le t_1\le\Theta`$ with $`|q_t(x,y)/\pi(y)-1|\le\frac12`$ for all $`t\ge t_1`$ and all $`x,y`$,
- (c) $`\Theta\ge100+10\log m`$ and $`\Theta^{40}\le m`$.

Then $`T\sim\mathrm{UST}(G)`$ satisfies $`P\big(\tfrac12\Theta^{-11}m^{1/2}\le\mathrm{diam}(T)\le4\Theta^4m^{1/2}\big)\ge1-100/\Theta`$.

Michaeli, Nachmias and Shalev (arXiv:1911.12319) and the extension in arXiv:2311.01808, Theorem 2.3, give much sharper statements. We only need powers of $`\Theta`$, and for this the following short proof suffices.

**Lemma 2.2 (hitting).** For every start $`y`$, nonempty $`A\subset V`$ and integer $`r\ge1`$, $`P_y(X\text{ visits }A\text{ during }[t_1,t_1+r))\ge\min\big(\frac1{12},\frac{r\pi(A)}{8\Theta}\big)`$.

*Proof.* Let $`R`$ be the number of visits in this time window. By (b), $`E R\ge\frac12r\pi(A)`$. Also $`E R^2\le2E[R]\sup_x\sum_{u=0}^{r-1}P_x(X_u\in A)\le2E[R]\big(t_1+\frac32r\pi(A)\big)`$. By Cauchy-Schwarz $`P(R\gt 0)\ge(ER)^2/E R^2\ge\frac{r\pi(A)/2}{2\Theta+3r\pi(A)}`$. If $`3r\pi(A)\le2\Theta`$ this is at least $`r\pi(A)/(8\Theta)`$. Otherwise it is at least $`1/12`$. $`\square`$

Let $`LE_s`$ be the chronological loop erasure of $`X[0,s]`$ and $`|LE_s|`$ its number of edges. From $`s`$ to $`s+1`$ the length goes up by one, stays, or drops. If $`X_{s+1}\in V(LE_s)`$ the path is cut at that vertex.

**Lemma 2.3.** Put $`k_0=\lceil\Theta^4m^{1/2}\rceil`$ and $`\ell=2k_0\le4\Theta^4m^{1/2}`$. For every start and every $`s_0\le m^3`$, $`P(|LE_\sigma|\ge\ell\text{ for }\sigma=s_0)\le(m^3+1)m^{-10}`$. The same bound holds for $`\sigma=s_0\wedge\tau`$ with $`\tau`$ the hitting time of any vertex.

*Proof.* If $`|LE_\sigma|\ge\ell`$, let $`s`$ be the last time before $`\sigma`$ with $`|LE_s|=k_0`$. It exists since the length starts at $`0`$ and rises by at most one. After $`s`$ and up to $`\sigma`$ the length stays above $`k_0`$, so the walk does not visit $`V(LE_s)`$, and $`\sigma-s\ge k_0`$. So at time $`s`$ the walk starts a stretch of $`k_0`$ steps in which it avoids $`A=V(LE_s)\setminus\{X_s\}`$, a set with $`k_0`$ vertices. For fixed $`s`$ apply the Markov property and Lemma 2.2 with $`r=\lceil m^{1/2}\rceil`$. Here $`r\pi(A)\ge\Theta^3`$, so each block of $`t_1+r\le3m^{1/2}`$ steps hits $`A`$ with probability at least $`1/12`$. There are at least $`\Theta^4/6`$ disjoint blocks, so the avoidance probability is at most $`e^{-\Theta^4/72}\le e^{-\Theta}\le m^{-10}`$. Sum over $`s\le m^3`$. $`\square`$

**Lemma 2.4.** For every start and every vertex $`v`$, $`P(\tau_v\gt m^3)\le m^{-10}`$ and $`P(\tau_v\gt m\Theta^4)\le e^{-\Theta}`$.

*Proof.* Use Lemma 2.2 with $`A=\{v\}`$ and $`r=m`$. Each block of at most $`2m`$ steps hits $`v`$ with probability at least $`1/(8\Theta^2)`$. For the second bound there are at least $`\Theta^4/4`$ blocks, and $`\Theta^4/4\cdot1/(8\Theta^2)=\Theta^2/32\ge\Theta`$. For the first bound there are at least $`m^2/4`$ blocks and $`m^2/(32\Theta^2)\ge\Theta\ge10\log m`$. $`\square`$

*Proof of Theorem 2.1, upper bound.* By (F4) the $`T`$-path from $`u`$ to $`v`$ is $`LE_{\tau_v}`$ for the walk from $`u`$. By Lemmas 2.3 and 2.4 it has at least $`\ell`$ edges with probability at most $`(m^3+1)m^{-10}+m^{-10}`$. Sum over at most $`m^2`$ pairs. The total is at most $`3m^{-5}`$.

*Lower bound.* Fix $`u`$ and let $`v`$ be uniform on $`V`$, independent of the walk from $`u`$. Put $`T_0=\lceil\Theta^{-10}m^{1/2}\rceil`$, so $`T_0+1\le3\Theta^{-10}m^{1/2}`$ and $`T_0\ge\Theta^{10}\ge4t_1`$. For an integer $`s\ge0`$ let $`\mathrm{Bad}_s`$ be the union of

1. $`|LE_s|\ge\ell`$,
2. $`|LE_s|\lt \ell`$ and $`X_t\in V(LE_s)`$ for some $`t\in[s+t_1,s+T_0]`$,
3. $`X_a=X_b`$ for some $`a\ge s`$ and $`a+t_1\le b\le s+T_0`$.

*Claim.* If $`\mathrm{Bad}_s`$ fails then $`|LE_{s+T_0}|\ge T_0/(2t_1)`$. Let $`y_0,\dots,y_h`$ be $`LE_{s+T_0}`$ and let $`\lambda_j`$ be the last visit to $`y_j`$ up to time $`s+T_0`$. Then $`\lambda_0\lt \dots\lt \lambda_h=s+T_0`$ and $`y_{j+1}=X_{\lambda_j+1}`$. Let $`j_0`$ be the first $`j`$ with $`\lambda_j\ge s+t_1`$. If $`j_0\ge1`$ and $`\lambda_{j_0-1}\lt s`$, or if $`j_0=0`$, then $`y_{j_0}\in V(LE_s)`$. Indeed $`\lambda_0,\dots,\lambda_{j_0-1}\lt s`$ are then also the last visits up to time $`s`$, so $`LE_s`$ starts with $`y_0,\dots,y_{j_0-1},X_{\lambda_{j_0-1}+1}=y_{j_0}`$ (and for $`j_0=0`$, $`y_0=X_0\in V(LE_s)`$). Then $`y_{j_0}`$ is visited at time $`\lambda_{j_0}\in[s+t_1,s+T_0]`$, which contradicts the failure of 1 and 2. So $`s\le\lambda_{j_0-1}\lt s+t_1`$. For every $`j`$ with $`\lambda_j\ge s`$ the vertex $`y_{j+1}`$ is visited at times $`\lambda_j+1`$ and $`\lambda_{j+1}`$, so the failure of 3 gives $`\lambda_{j+1}\le\lambda_j+t_1`$. Hence $`\lambda_{j_0}\lt s+2t_1`$ and $`h-j_0\ge(T_0-2t_1)/t_1\ge T_0/(2t_1)`$. This proves the claim.

*Probabilities.* For $`s\le m\Theta^4\le m^2`$, Lemma 2.3 bounds 1 by $`2m^{-7}`$. By (b) and (a), a fixed vertex is hit at a fixed time at least $`t_1`$ later with conditional probability at most $`\frac32\Theta/m`$. So 2 has probability at most $`(T_0+1)\ell\cdot\frac32\Theta/m\le18\,\Theta^{-5}`$ and 3 at most $`(T_0+1)^2\cdot\frac32\Theta/m\le14\,\Theta^{-19}`$. Thus $`P(\mathrm{Bad}_s)\le33\Theta^{-5}`$. As $`v`$ is uniform and independent, $`P(\mathrm{Bad}_s,X_{s+T_0}=v)=\frac1mP(\mathrm{Bad}_s)`$. So

```math
P\big(\exists s\le m\Theta^4:\ \tau_v=s+T_0,\ \mathrm{Bad}_s\big)\le\frac{m\Theta^4+1}m\cdot33\Theta^{-5}\le67/\Theta .
```

Moreover $`P(\tau_v\lt T_0)\le T_0/m\le1/\Theta`$, and $`P(\tau_v\gt m\Theta^4)\le e^{-\Theta}`$. Outside these events $`d_T(u,v)=|LE_{\tau_v}|\ge T_0/(2t_1)\ge\frac12\Theta^{-11}m^{1/2}`$. The sum of all exceptional probabilities in both bounds is below $`100/\Theta`$. $`\square`$

---

## 3. Percolation on the kernel

### 3.1 Parameters

Fix $`\delta\in(0,g/4)`$. Put $`t_0=g-\delta`$ and $`q_0=q(t_0)=\frac g{2g-\delta}\gt \frac12`$. An edge is *strong* if $`X_e\gt g+\delta`$. The limit probability of this is $`q_S=\frac g{2g+\delta}\lt \frac12`$. Put $`\zeta=\frac12\min(2q_0-1,1-2q_S)\gt 0`$.

Later we choose, in this order and depending only on $`\Delta,g,\delta`$: a small $`\epsilon_\star\gt 0`$, a small spacing $`\tau\in(0,1]`$, and $`\eta\gt 0`$. Let $`t_b`$ be defined by $`q(t_b)=1-\epsilon_\star`$. The levels are $`t_0\gt t_1\gt \dots\gt t_b\gt 0`$, equally spaced with spacing at most $`\tau`$, and $`\eta=\min(t_0-t_1,t_b/2)`$. So $`b\ge1`$ is a constant, and all numbers $`t_i`$ and $`t_i-\eta`$ are positive.

For $`0\le i\le b`$ let $`O_i=\{e:X_e\gt t_i\}`$ (the *open* edges of level $`i`$) and let $`W_i`$ be the vertex set of the largest component of $`O_i`$. Put $`W_{b+1}=V(K)`$. Define the edge sets

- $`H_i=\{e\text{ not inside }W_i:\ X_e\gt t_{i+1}-\eta\}`$ for $`0\le i\lt b`$, and $`H_b=\{e\text{ not inside }W_b\}`$,
- $`H_*=\{e\text{ inside }W_0:\ e\text{ strong}\}\cup\{e\text{ not inside }W_0:\ X_e\gt t_0-\eta\}`$.

For an edge set $`H`$, an $`H`$-cluster is a component of $`(V(K),H)`$.

**Proposition 3.1.** For suitable constants $`\epsilon_\star,\tau`$ there are constants $`c,C\gt 0`$ and a number $`L=O((\log n)^3)`$ such that whp all of the following hold.

- (P1) $`K`$ is connected.
- (P2) $`W_0\subset W_1\subset\dots\subset W_b`$ and $`|W_0|\ge cN`$. 
- (P3) $`|\partial_{O_0}A|\ge\frac{c}{\log n}|A|`$ for every $`A\subset W_0`$ with $`|A|\le\frac12|W_0|`$, where $`\partial_{O_0}A`$ is the set of $`O_0`$-edges between $`A`$ and $`W_0\setminus A`$.
- (P4) Every $`H_i`$-cluster ($`0\le i\le b`$) and every $`H_*`$-cluster has at most $`L`$ vertices.

The rest of section 3 proves this. Throughout, $`2M=\sum_vd_v\in[3N,\Delta N]`$, and $`2M=(3+o(1))N`$.

### 3.2 Marks and matchings

Fix finitely many disjoint mark classes that cover the line, for example (at level $`i`$) open, window, rest. *Given the numbers of edges in each class, the half-edges are split into classes uniformly at random (with class sizes twice the edge numbers), and inside each class the matching is uniform, independently over the classes.* Indeed, given the numbers, all pairs (matching, assignment of classes to edges) have the same probability, and these pairs correspond one to one to pairs (split of the half-edges, one matching inside each class). The class numbers divided by $`M`$ converge in probability to the limit probabilities.

So the graph $`O_i`$ is a uniform matching on a uniformly random set of half-edges. Let $`o_v`$ be the number of $`O_i`$-half-edges at $`v`$. By Chebyshev, whp $`\#\{v:o_v=j\}/N\to P(\mathrm{Bin}(3,q)=j)`$ for each $`j`$, with $`q=q(t_i)`$. Hence whp

```math
\frac{\sum_vo_v(o_v-2)}{\sum_vo_v}\longrightarrow\frac{6q^2}{3q}-1=2q-1. \tag{3.1}
```

The same holds for the graph of strong edges with $`q=q_S`$. Below we condition on half-edge sets for which these limits hold within any fixed small error.

### 3.3 Expansion of $`K`$

**Lemma 3.2.** There is a constant $`h_0\gt 0`$, depending only on $`\Delta`$, such that whp $`|\partial A|\ge h_0\min(|A|,|V(K)\setminus A|)`$ for all $`A\subset V(K)`$. In particular $`K`$ is connected.

*Proof.* (See also section 3 of arXiv:0906.1839.) For a set $`A`$ with degree sum $`\alpha\le M`$, and $`j\equiv\alpha`$ mod 2, the event $`|\partial A|=j`$ needs a choice of $`j`$ half-edges of $`A`$, and the other $`\alpha-j=2s`$ matched among themselves. So

```math
P(|\partial A|=j)\le\binom\alpha j\frac{(2s-1)!!\,(2M-2s-1)!!}{(2M-1)!!}=\binom\alpha j\frac{\binom Ms}{\binom{2M}{2s}}\le\binom\alpha j\binom Ms^{-1},
```

using $`(2r-1)!!=(2r)!/(2^rr!)`$ and $`\binom{2M}{2s}\ge\binom Ms^2`$. Such an $`A`$ has at most $`\alpha/3`$ vertices and $`N\le2M/3`$. Let $`H(x)=-x\log x-(1-x)\log(1-x)`$ and $`f=\alpha/(2M)\le\frac12`$. The number of such sets is at most $`e^{\frac{2M}3H(f)}`$. (If $`\alpha/3\le N/2`$ use $`\sum_{k\le x}\binom Nk\le e^{NH(x/N)}`$ and that $`y\mapsto yH(x/y)`$ increases. If $`\alpha/3\gt N/2`$ use $`2^N\le e^{yH(x/y)}`$ with $`x=\alpha/3`$, $`y=2x\le2M/3`$ and the same monotonicity.) Let $`j\le\xi\alpha`$ with $`\xi\in(0,\frac12)`$. Then $`\binom\alpha j\le e^{\alpha H(\xi)}`$, $`\binom Ms\ge\frac1{M+1}e^{MH(s/M)}`$, and $`H(s/M)\ge H((1-\xi)f)\ge(1-\xi)H(f)`$ by monotonicity, concavity and $`H(0)=0`$. Also $`H(f)\ge2f\log2`$, so $`\alpha H(\xi)=2MfH(\xi)\le MH(f)H(\xi)/\log2`$. For $`\xi`$ a small absolute constant the expected number of sets with degree sum $`\alpha`$ and $`|\partial A|=j\le\xi\alpha`$ is at most

```math
(M+1)\exp\{-MH(f)(\tfrac13-\xi-H(\xi)/\log2)\}\le(M+1)e^{-MH(f)/4}.
```

As $`MH(f)\ge\frac\alpha2\log\frac{2M}\alpha`$, this is at most $`M^{-3}`$ for all $`\alpha\in[\alpha_0,M]`$ with an absolute constant $`\alpha_0`$ and $`M`$ large. Sum over $`\alpha`$ and $`j`$. For $`\alpha\lt \alpha_0`$ decrease $`\xi`$ below $`1/\alpha_0`$, so that $`j=0`$ and $`\alpha`$ is even. The expected number of such sets is at most $`C N^{\alpha/3}M^{-\alpha/2}\to0`$. So whp $`|\partial A|\ge\xi\alpha\ge3\xi|A|`$ when $`\alpha\le M`$. Otherwise apply this to the complement. $`\square`$

### 3.4 Local exploration

**Lemma 3.3.** There are constants $`c_1,c_2,c_3,C_1\gt 0`$, depending only on $`\Delta,g,\delta`$ (not on $`\epsilon_\star,\tau,\eta`$), such that for each level $`0\le i\le b`$, for $`N`$ large:

- (a) $`P(|\mathcal C_{O_i}(v)|=k)\le C_1e^{-c_1k}`$ for every vertex $`v`$ and every $`1\le k\le c_2N`$,
- (b) whp every set $`A`$ that is connected in $`O_i`$ with $`C_1\log N\le|A|\le c_2N`$ has at least $`c_3|A|`$ edges of $`O_i`$ leaving it,
- (c) the cluster $`\mathcal C_S(v)`$ of $`v`$ in the strong graph has $`P(|\mathcal C_S(v)|\ge k)\le C_1e^{-c_1k}`$ for $`1\le k\le(\log N)^2`$.

*Proof.* Let $`q=q(t_i)\ge q_0`$ and let $`2m_O`$ be the number of $`O_i`$-half-edges. Fix a start vertex $`v`$ and a set $`J\subset\{1,2,\dots\}`$ of *cut times*. The $`J`$-exploration keeps a list of active half-edges, at first those of $`v`$. In step $`r`$ it takes the first active half-edge (in a fixed order), reveals its partner, and removes both. If $`r\notin J`$ and the partner was not active, all unmatched half-edges of the partner's vertex become active. If $`r\in J`$, nothing is activated. It stops when the list is empty. Let $`S_r`$ be the number of active half-edges after step $`r`$.

Let $`A\ni v`$ be connected in $`O_i`$ with $`|A|=k`$ and exactly $`j`$ edges of $`O_i`$ leaving it. Let $`J`$ be the set of steps at which the partner is outside $`A`$. Then the $`J`$-exploration finds exactly $`A`$ and stops after $`s`$ steps, where $`s`$ is the number of $`O_i`$-edges touching $`A`$. So $`k-1\le s\le\Delta k`$, $`|J|=j`$ and $`S_s=0`$.

Now fix $`J`$ with $`|J|=j`$. In a step $`r\notin J`$ with $`r\le\Delta c_2N`$ the partner is uniform among the unmatched half-edges. At most $`r`$ vertices have been touched. A partner at an untouched vertex $`u`$ changes $`S`$ by $`o_u-2`$, every other partner by at least $`-2`$. So the conditional mean of the change is at least $`\big(\sum_uo_u(o_u-2)-(\Delta^2+2\Delta)r\big)/(2m_O-2r+1)\ge\zeta`$, by (3.1), if $`c_2`$ is small. In steps $`r\in J`$ the change is at least $`-2`$. All changes are at most $`\Delta`$ in size.

*Stopping.* These bounds hold only while the exploration is running. Let $`\sigma`$ be the step at which it stops. Put $`S'_r=S_r`$ for $`r\le\sigma`$, and for $`r\gt \sigma`$ let $`S'_r-S'_{r-1}`$ be $`\zeta`$ if $`r\notin J`$ and $`-2`$ if $`r\in J`$. Then $`S'`$ satisfies the same bounds on conditional means and on the size of changes at every step $`r\le\Delta c_2N`$. If $`\sigma=s`$ then $`S'_s=0`$.

If $`j\le c_3k`$ with $`c_3`$ small then $`\zeta(s-j)-2j\ge\frac12\zeta s`$ for $`s\ge\max(k-1,1)`$ (for $`k=1`$ we have $`j=0`$). The centred changes of $`S'`$ are at most $`2\Delta`$ in size, so Azuma's inequality for $`S'`$ gives $`P(\sigma=s)\le P(S'_s\le0)\le\exp(-\zeta^2s/(32\Delta^2))`$.

(a) Here $`J=\emptyset`$. Sum over $`s\ge k-1`$. (For $`k=1`$ the bound is trivial.) (b) The number of sets $`J\subset\{1,\dots,\lfloor\Delta k\rfloor\}`$ with $`|J|\le c_3k`$ is at most $`e^{\Delta kH(c_3/\Delta)}`$, which is at most $`e^{c_1k}`$ with $`c_1=\zeta^2/(128\Delta^2)`$ if $`c_3`$ is small. Sum over $`v`$, $`J`$, $`s\ge k-1`$ and $`k\ge C_1\log N`$. (c) In the strong graph the change is $`o_u-2`$ or $`-2`$. Its conditional mean is at most $`\big(\sum_uo_u(o_u-2)+\Delta r\big)/(2m_S-2r)\le-\zeta`$ for $`r\le(\log N)^3`$, as leaving out touched vertices removes terms that are at least $`-o_u`$. This holds while the exploration runs. After it stops, continue with changes $`-\zeta`$ and call the result $`S'`$ again. If the cluster has at least $`k\ge3`$ vertices, the exploration is still running after step $`k-2`$, so $`S'_{k-2}=S_{k-2}\ge1`$. Azuma's inequality for $`S'`$ again gives the bound, and we adjust $`C_1`$. $`\square`$

Put $`\ell=\lceil C_1\log N\rceil+\lceil(3/c_1)\log N\rceil`$.

**Lemma 3.4 (giants).** Let $`\theta(q)=1-\big(\frac{1-q}q\big)^3`$. Whp for each level $`0\le i\le b`$: $`|W_i|=(\theta(q(t_i))+o(1))N`$, every other component of $`O_i`$ has at most $`\ell`$ vertices, and $`W_i\subset W_{i+1}`$. Whp all strong clusters have at most $`\ell`$ vertices. So (P1) and (P2) hold.

*Proof.* Apply (T3), conditionally on the half-edge set, to the degree sequence $`(o_v)`$. Its empirical law converges in probability by 3.2, so along every subsequence there is a further subsequence on which it converges almost surely, and (T3) applies there. The limit law is $`D\sim\mathrm{Bin}(3,q)`$ with $`\frac12\lt q\lt 1`$. Then $`P(D=1)\gt 0`$ and $`E D(D-2)=3q(2q-1)\gt 0`$. The equation $`E[D\xi^{D-1}]=\xi E D`$ is $`\xi=(1-q+q\xi)^2`$, with root $`\xi=\big(\frac{1-q}q\big)^2`$ in $`(0,1)`$. The fraction of vertices in the largest component tends to $`1-E\xi^D=1-(1-q+q\xi)^3=\theta(q)`$, and the second component has $`o(N)`$ vertices. By Lemma 3.3(b) no component has between $`\ell`$ and $`c_2N`$ vertices. So all components but the largest have at most $`\ell`$. Since $`O_i\subset O_{i+1}`$, $`W_i`$ lies in one component of $`O_{i+1}`$, and its linear size forces this component to be $`W_{i+1}`$. For strong clusters use Lemma 3.3(c) and a union bound over $`v`$. (P1) is Lemma 3.2. $`\square`$

### 3.5 Expansion of $`W_0`$: proof of (P3)

It suffices to treat sets $`A`$ that are connected in $`O_0`$. In general split $`A`$ into its $`O_0`$-connected parts. Their boundaries are disjoint sets of edges with union $`\partial_{O_0}A`$.

If $`|A|\lt \ell`$ then $`|\partial_{O_0}A|\ge1\ge|A|/\ell`$, because $`W_0`$ is connected in $`O_0`$ and $`A\ne W_0`$. If $`\ell\le|A|\le c_2N`$ use Lemma 3.3(b). It remains to show:

**Lemma 3.5.** There is a constant $`\xi\gt 0`$ such that whp $`|\partial_{O_0}A|\ge\xi N`$ for all $`A\subset W_0`$ with $`c_2N\le|A|\le\frac12|W_0|`$.

*Proof.* Let $`0\lt \tau'\lt \delta/2`$, $`O'=\{X_e\gt t_0+\tau'\}`$ and $`P'=\{t_0\lt X_e\le t_0+\tau'\}`$. So $`O_0=O'\cup P'`$. The level $`t_0+\tau'`$ is below $`g`$, so $`O'`$ has a giant $`W'`$ as in Lemma 3.4, with $`W'\subset W_0`$. As $`\theta`$ is continuous we can fix $`\tau'`$ such that whp $`|W_0\setminus W'|\le\frac14c_2N`$. Suppose $`A`$ violates the claim. Put $`A'=A\cap W'`$ and $`A''=W'\setminus A`$. Then $`|A'|\ge\frac34c_2N`$ and $`|A''|\ge\frac12|W_0|-\frac14c_2N\ge\frac14c_2N`$. At most $`\xi N`$ edges of $`O'`$ join $`A'`$ and $`A''`$, and at most $`\xi N`$ edges of $`P'`$ do.

*Many free half-edges.* All $`O'`$-edges leaving $`A'`$ go to $`A''`$, since $`W'`$ is a component of $`O'`$. By Lemma 3.2 at least $`\frac14h_0c_2N`$ edges of $`K`$ leave $`A'`$. So if $`\xi\le\frac18h_0c_2`$, at least $`c_4N`$ half-edges at $`A'`$ with $`c_4=\frac18h_0c_2`$ are not $`O'`$-half-edges. The same holds for $`A''`$.

*Few candidates.* Condition on the $`O'`$-half-edges and their matching. Removing at most $`\xi N`$ edges from the connected graph $`(W',O')`$ leaves at most $`\xi N+1`$ components, and $`A'`$ is a union of them. So the number of candidate pairs $`(A',A'')`$ is at most $`2^{\xi N+1}\sum_{j\le\xi N}\binom{\lfloor\Delta N\rfloor}j\le e^{\kappa(\xi)N}`$ for $`N`$ large, with $`\kappa(\xi)\to0`$ as $`\xi\to0`$.

*Each candidate is unlikely.* Given $`O'`$, the edges of $`P'`$ are obtained as follows by 3.2. Their number $`m_P`$ is at least $`c_5N`$ whp. Draw $`m_P`$ pairs one after the other, each uniform among the half-edges not yet used and not in $`O'`$. Take a candidate for which both sides have at least $`c_4N`$ free half-edges. During the first $`\lfloor\min(c_5,c_4/4)N\rfloor`$ draws at least $`\frac12c_4N`$ of them remain on each side, so each draw joins $`A'`$ to $`A''`$ with conditional probability at least $`c_4^2/(2\Delta^2)`$. By Chernoff the number of $`P'`$-edges between $`A'`$ and $`A''`$ is at most $`\xi N`$ with probability at most $`e^{-c_6N}`$, for all $`\xi\le\xi_0`$, where $`c_6,\xi_0\gt 0`$ do not depend on $`\xi`$. Choose $`\xi`$ with $`\kappa(\xi)\lt c_6/2`$ and use a union bound. $`\square`$

This proves (P3).

### 3.6 Small clusters: proof of (P4)

The sets $`H_i`$ and $`H_*`$ have the same form: a *base graph* and *window edges*.

- For $`H_i`$, $`i\lt b`$: base edges are the $`O_i`$-edges not inside $`W_i`$. Window edges are those with $`X_e\in(t_{i+1}-\eta,t_i]`$.
- For $`H_b`$: base edges are the $`O_b`$-edges not inside $`W_b`$. Window edges are all edges with $`X_e\le t_b`$.
- For $`H_*`$: base edges are the strong edges inside $`W_0`$ and the $`O_0`$-edges not inside $`W_0`$. Window edges are those with $`X_e\in(t_0-\eta,t_0]`$.

In each case the edge set is contained in base plus window. A component of the base graph is called a base cluster. It is a single vertex, or a component of the open graph other than the giant, or a strong cluster inside $`W_0`$. By Lemma 3.4 whp all base clusters have at most $`\ell`$ vertices.

Given the open graph with its marks (this determines the giants and the base clusters), the window half-edges are a uniform subset, of size $`2m_w`$, of the set $`\mathcal R`$ of non-open half-edges, and they are matched uniformly (3.2). Let $`d_B`$ be the number of window half-edges in the base cluster $`B`$. So base clusters joined by window edges form a uniform matching model with degrees $`d_B\le\Delta\ell`$.

**Lemma 3.6.** With suitable $`\epsilon_\star`$ and $`\tau`$, whp in all cases $`\sum_Bd_B(d_B-1)\le\frac14\cdot2m_w`$.

*Proof.* *Sums of squares.* Let $`F_k=\sum_v|\mathcal C(v)|1_{k\lt |\mathcal C(v)|\le\ell}`$ for clusters of an open or strong graph, $`k\ge0`$ constant. By Lemma 3.3, $`E F_k\le\phi(k)N`$ with $`\phi(k)=\sum_{r\gt k}rC_1e^{-c_1r}`$. Given the half-edge set, switching two matched pairs changes at most four clusters before and four after, so it changes $`F_k`$ by at most $`8\ell^2`$. Revealing the matching pair by pair and Azuma's inequality give $`P(|F_k-E F_k|\gt \rho N)\le2\exp(-c\rho^2N/\ell^4)\to0`$ for every $`\rho\gt 0`$. So whp $`\sum_B|B|^2\le N+F_0^{\rm open}+F_0^{\rm strong}\le C_2N`$, with $`C_2`$ depending only on $`\Delta,g,\delta`$.

*Cases $`H_i`$ ($`i\lt b`$) and $`H_*`$.* Here $`|\mathcal R|\ge2M\cdot\frac{\epsilon_\star}2`$, as $`q(t_i)\le1-\epsilon_\star`$. The window probability tends to a positive number at most $`2\tau/g`$, since $`|q'|\le1/g`$ and $`\eta\le\tau`$. So whp $`cN\le2m_w\le2M\cdot4\tau/g`$. Each ordered pair of half-edges in $`\mathcal R`$ lies in the window set with probability at most $`(2m_w/|\mathcal R|)^2`$. So

```math
E\Big[\sum_Bd_B(d_B-1)\Big]\le\sum_B\Delta^2|B|^2\Big(\frac{2m_w}{|\mathcal R|}\Big)^2\le\Delta^2C_2N\,\frac{4\tau/g}{2M(\epsilon_\star/2)^2}\,2m_w\le\frac18\cdot2m_w
```

if $`\tau`$ is small depending on $`\epsilon_\star`$. Exchanging one element of the window set changes the sum by at most $`4\Delta\ell`$. Azuma's inequality for sampling without replacement shows that the sum exceeds its mean by $`\frac18\cdot2m_w`$ with probability $`o(1)`$.

*Case $`H_b`$.* Now every non-open half-edge is a window half-edge, $`q=q(t_b)=1-\epsilon_\star`$ and $`2m_w=(1+o(1))2M\epsilon_\star`$. Base clusters inside $`W_b`$ are single vertices. The numbers of vertices with $`r`$ non-open half-edges are $`(P(\mathrm{Bin}(3,\epsilon_\star)=r)+o(1))N`$ whp, so these clusters contribute at most $`(6\epsilon_\star^2+o(1))N`$. The others contribute at most $`\Delta^2\sum_{v\notin W_b}|\mathcal C_{O_b}(v)|\le\Delta^2\big(k\,|V\setminus W_b|+F_k\big)`$ for every $`k`$. Here $`|V\setminus W_b|=(1-\theta(q)+o(1))N\le9\epsilon_\star^3N`$ for small $`\epsilon_\star`$, and $`F_k\le(\phi(k)+o(1))N`$. Take $`k=\lceil\frac4{c_1}\log\frac1{\epsilon_\star}\rceil`$. Then the total is at most $`N\cdot C\epsilon_\star^2\log(1/\epsilon_\star)`$, with $`C`$ independent of $`\epsilon_\star`$. This is at most $`\frac14\cdot2m_w`$ if $`\epsilon_\star`$ is small, as $`2m_w\ge2\epsilon_\star N`$. $`\square`$

So we first fix $`\epsilon_\star`$ by the last case, with also $`1-\epsilon_\star\gt q_0`$, and then $`\tau`$ and $`\eta`$.

*Proof of (P4).* Explore the component of a base cluster in the matching model on base clusters: take an active window half-edge, reveal its partner, and activate the others of the partner's base cluster if it is new. Let $`S_r`$ be the number of active half-edges, $`S_0\le\Delta\ell`$. For $`r\le(\log N)^4`$ the conditional mean of the change is at most $`-2+\frac{\sum_Bd_B^2}{2m_w-2r}\le-2+\frac{5/4}{1-o(1)}\le-\frac23`$. Changes are at most $`\Delta\ell`$ in size. These bounds hold while the exploration runs. After it stops, continue with changes $`-\frac23`$ and call the result $`S'`$. If the exploration is still running after $`r\ge3\Delta\ell`$ steps, then $`S'_r=S_r\ge1`$, so the martingale part of $`S'_r`$ is at least $`\frac23r-\Delta\ell\ge\frac13r`$, and Azuma's inequality for $`S'`$ bounds the probability by $`\exp(-r/(72\Delta^2\ell^2))`$. With $`r_*=\lceil288\Delta^2\ell^2\log N\rceil`$ this is at most $`N^{-4}`$. So whp every cluster consists of at most $`r_*+1`$ base clusters, each with at most $`\ell`$ vertices. Put $`L=\ell(r_*+1)=O((\log n)^3)`$. $`\square`$

---

## 4. The tree on the kernel

From now on the kernel and its marks are fixed such that (P1) to (P4) hold and $`N\le n`$. All statements in this section are deterministic in the environment, and "probability" refers to the tree or to a walk. Constants depend only on $`\Delta,g,\delta`$ and the parameters of section 3.

### 4.1 Bumping

The following is the bumping argument of Makowiec (arXiv:2507.07702, section 20, Lemma 20.3). We include the proof.

**Lemma 4.1.** Let $`G`$ be a connected weighted multigraph, $`F`$ a set of edges and $`w_e\ge M_e\gt 0`$ for $`e\in F`$. Let $`\mathcal E`$ be a set of spanning trees of $`G`$. There is a graph $`G''`$ obtained from $`G`$ by contracting some edges of $`F`$ that contain no cycle, and resetting $`w_e`$ to $`M_e`$ for all other $`e\in F`$, such that

```math
P(T\in\mathcal E)\ge P(T''\cup\{\text{contracted edges}\}\in\mathcal E),\qquad T''\sim\mathrm{UST}(G'').
```

*Proof.* Treat the edges of $`F`$ one at a time in the current graph. If $`e`$ has become a loop, it is in no tree and we reset it. Otherwise, if $`e`$ is a bridge, $`P(e\in T)=1`$ for all weights and we reset it. Otherwise $`P(T\in\mathcal E)=\lambda_1P(e\in T)+\lambda_2P(e\notin T)`$, where $`\lambda_1,\lambda_2`$ are the conditional probabilities given $`e\in T`$ and $`e\notin T`$. By (F2) these do not depend on $`w_e`$. $`P(e\in T)`$ increases with $`w_e`$. If $`\lambda_1\le\lambda_2`$ contract $`e`$, which replaces the value by $`\lambda_1`$. If $`\lambda_1\gt \lambda_2`$ reset $`w_e`$ to $`M_e\le w_e`$, which lowers $`P(e\in T)`$. In both cases the probability does not increase. $`\square`$

Apply this to $`(K,w)`$ with $`F=H_*`$ (loops left out), and

```math
M_e=n^{g+\delta}\ \text{ for strong }e\text{ inside }W_0,\qquad M_e=n^{t_0-\eta}\ \text{ for }e\in H_*\text{ not inside }W_0 .
```

We use it once with $`\mathcal E=\{\mathrm{diam}\le D\}`$ and once with $`\mathcal E=\{\mathrm{diam}\ge D'\}`$. The two resulting networks may differ. *Everything below holds for every network $`K''`$ that arises by contracting an acyclic subset of $`H_*`$ and resetting the other edges of $`H_*`$ in this way.* Fix such a $`K''`$.

**Notation.** A *class* is a vertex of $`K''`$, seen as a set of vertices of $`K`$. Each class lies in one $`H_*`$-cluster, so it has at most $`L`$ vertices, and at most $`\Delta L`$ edges of $`K''`$ are at it. A class *meets* $`W_i`$ if it contains a vertex of $`W_i`$. Let $`\mathcal W_i`$ be the set of classes that meet $`W_i`$, and $`\mathcal W=\mathcal W_0`$. Every class is in $`\mathcal W_{b+1}`$. Let $`E_{\rm in}`$ be the set of edges of $`K''`$ that come from edges inside $`W_0`$. All other edges of $`K''`$ are called *outer*. Then

- (4.1) every outer edge has weight at most $`n^{t_0-\eta}`$,
- (4.2) every $`O_0`$-edge inside $`W_0`$ is contracted or has weight at least $`n^{t_0}`$ and at most $`n^{g+\delta}`$ in $`K''`$, and all edges in $`E_{\rm in}`$ have weight at most $`n^{g+\delta}`$,
- (4.3) $`R(x\leftrightarrow y)\le\varrho:=C(\log n)^2n^{-t_0}`$ for $`x,y\in\mathcal W`$ in $`K''`$, and the same after further contractions or additions.

For (4.3): by (P3) and bounded degree, balls in $`(W_0,O_0)`$ grow by a factor at least $`1+\frac c{\Delta\log n}`$ per step until they contain half of $`W_0`$. So any two vertices of $`W_0`$ are joined by a path of at most $`C(\log n)^2`$ edges of $`O_0`$ inside $`W_0`$. Use (4.2), (F6) and (F3).

Write $`\theta_0=n^{-\eta}(\log n)^{C_3}`$, where $`C_3`$ is a constant large enough for the finitely many uses below. For $`n`$ large $`\theta_0\le n^{-\eta/2}`$.

### 4.2 The walk reaches $`\mathcal W`$ after few new vertices

For a class $`x\notin\mathcal W`$ let $`i(x)\in\{0,\dots,b\}`$ be the largest $`i`$ with $`x\notin\mathcal W_i`$. So $`x`$ meets $`W_{i(x)+1}`$.

**Lemma 4.2 (one climb).** Let $`x\notin\mathcal W`$, $`i=i(x)`$. There is an $`H_i`$-cluster $`B`$ that contains $`x`$. The walk of $`K''`$ from $`x`$ visits only classes contained in $`B`$, until it either enters a class of $`\mathcal W_i`$ that contains a vertex of $`B`$ (success) or makes a *failing step*. A failing step is a step through an edge with $`X_e\le t_{i+1}-\eta`$ to a class that contains no vertex of $`B`$ (this class may or may not be in $`\mathcal W_i`$). The probability that a failing step comes first is at most $`\theta_0`$. For $`i=b`$ it is zero.

*Proof.* A class $`y\notin\mathcal W_i`$ is connected by contracted edges, and none of them is inside $`W_i\supset W_0`$. So these edges have $`X_e\gt t_0-\eta\ge t_{i+1}-\eta`$ and belong to $`H_i`$ (for $`i=b`$ every edge not inside $`W_b`$ is in $`H_b`$). So each class outside $`\mathcal W_i`$ lies in a single $`H_i`$-cluster. Let $`B\supset x`$ be that cluster. An edge at a class $`y\subset B`$, $`y\notin\mathcal W_i`$, is not inside $`W_i`$. If it is in $`H_i`$, its other end is in $`B`$, and the class there either meets $`W_i`$ or is contained in $`B`$. If it is not in $`H_i`$, then $`i\lt b`$ and $`X_e\le t_{i+1}-\eta`$. Call such an edge *low*. A step through a low edge leads to a class that is contained in $`B`$, or to a class of $`\mathcal W_i`$ with a vertex in $`B`$, or it is a failing step. (A class with a vertex in $`B`$ that is not contained in $`B`$ meets $`W_i`$.) This gives all claims but the probability.

For $`i=b`$ there is no low edge, and the walk reaches $`\mathcal W_b`$ because $`K''`$ is connected and finite. Let $`i\lt b`$. The class $`x`$ contains a vertex $`v\in W_{i+1}`$. As $`W_{i+1}\supset W_i`$ is connected in $`O_{i+1}`$, there is an $`O_{i+1}`$-path from $`v`$ to $`W_i`$ that is outside $`W_i`$ up to its last vertex. Its edges have $`X_e\gt t_{i+1}`$ and are not inside $`W_i`$, so they are in $`H_i`$ and the path stays in $`B`$. It has at most $`L`$ edges. In $`K''`$ each of them is contracted or has weight at least $`\min(n^{t_{i+1}},n^{t_0-\eta})=n^{t_{i+1}}`$, as $`t_{i+1}\le t_1\le t_0-\eta`$. So the resistance from $`x`$ to $`\mathcal W_i`$ is at most $`Ln^{-t_{i+1}}`$. The low edges at classes contained in $`B`$ have total weight at most $`\Delta Ln^{t_{i+1}-\eta}`$ (resetting does not raise weights). Put an extra vertex in the middle of each of these low edges, splitting the edge into two edges of twice its weight, and let $`Q`$ be the set of these extra vertices. By the series law the walk seen on the old classes has the same law. It makes a failing step only after visiting $`Q`$. The edges at $`Q`$ have total weight at most $`4\Delta Ln^{t_{i+1}-\eta}`$. The edges on the path are not low, so its resistance is unchanged. By (F5) and (F6) the probability of visiting $`Q`$ before $`\mathcal W_i`$ is at most $`4\Delta Ln^{t_{i+1}-\eta}\cdot Ln^{-t_{i+1}}\le\theta_0`$. $`\square`$

**Relation.** For classes $`x,y`$ write $`x\sim y`$ if they are adjacent in $`K''`$ or if some $`H_i`$-cluster, $`0\le i\le b`$, meets both. Every class has at most $`\Delta L+(b+1)L^2`$ such neighbours. So a ball of radius $`\rho`$ for this relation has at most $`(\log n)^{C\rho}`$ classes.

**Lemma 4.3.** Let $`J=\lceil24/\eta\rceil`$, $`L_1=2(b+1)J(L+1)`$. From every $`x\notin\mathcal W`$, with probability at least $`1-n^{-10}`$, the walk visits at most $`L_1`$ distinct classes before it enters $`\mathcal W`$, all of them and the entered class at relation distance at most $`2(b+2)J`$ from $`x`$.

*Proof.* Divide the walk into climbs as in Lemma 4.2. A climb without failure moves from a class $`x`$ to a class in $`\mathcal W_{i(x)}`$, that is, to $`\mathcal W`$ or to a class with smaller index $`i`$. So at most $`b+1`$ climbs without failure happen in a row before $`\mathcal W`$ is entered. (If a failing step leads into $`\mathcal W`$, the walk has arrived and we stop.) If there are $`J`$ failures before $`\mathcal W`$, they happen within the first $`(b+2)J`$ climbs. This has probability at most $`\binom{(b+2)J}J\theta_0^J\le n^{-10}`$ for $`n`$ large. Otherwise there are at most $`(b+2)J`$ climbs. Each visits at most $`L`$ classes plus the last one, and moves relation distance at most $`2`$: one inside the cluster and one for a failing step. (Here $`(b+2)J(L+1)\le L_1`$.) $`\square`$

### 4.3 Depth

Fix a root $`r\in\mathcal W`$ and orient $`T''\sim\mathrm{UST}(K'')`$ to $`r`$. For a class $`x\notin\mathcal W`$ let $`I(x)`$ be the part of the $`T''`$-path from $`x`$ to $`r`$ before its first class in $`\mathcal W`$, and let $`\varphi(x)\in\mathcal W`$ be that first class.

**Lemma 4.4 (depth).** There are constants $`C_4`$ and $`n_0`$ such that with probability at least $`1-n^{-5}`$, for all $`x\notin\mathcal W`$: $`|I(x)|\le L_2:=(\log n)^{C_4}`$, and $`\varphi(x)`$ is at relation distance at most $`n_0`$ from $`x`$.

*Proof.* By (F4) the path is the loop erasure of the walk from $`x`$ stopped at $`r`$. Define stages. Stage 1 is the walk until it first enters $`\mathcal W`$. Let $`Z_1`$ be the set of classes visited in stage 1 before that. At the end of stage $`k`$ the walk is in $`\mathcal W`$ and we have a set $`Z_k`$ of classes outside $`\mathcal W`$. If the walk hits $`Z_k`$ again before $`r`$, then stage $`k+1`$ starts at this hitting time and ends at the next entrance to $`\mathcal W`$. Then $`Z_{k+1}`$ is $`Z_k`$ with the classes outside $`\mathcal W`$ visited during stage $`k+1`$.

*Claim: at all times after stage $`k`$ ends and before stage $`k+1`$ starts, the initial part of the current loop-erased path before its first class in $`\mathcal W`$ is contained in $`Z_k`$, and its first class in $`\mathcal W`$ is one at which some stage $`\le k`$ ended.* For $`k=1`$, at the end of stage 1 the path is the loop erasure of stage 1, which is outside $`\mathcal W`$ except for its last class. As long as the walk does not hit the initial part, and it cannot do so before stage 2 starts, this part and the next class remain, unless the walk returns to that next class, which changes nothing in the claim. When stage $`k+1`$ starts at $`z\in Z_k`$, either $`z`$ is not in the initial part, and then the initial part and the next class stay as they are unless stage $`k+1`$ hits the initial part later, or $`z`$ is in it, and then the path is cut at $`z`$. From the last cut in the initial part during stage $`k+1`$, if there is one, the path up to the end of the stage consists of classes outside $`\mathcal W`$ visited in $`Z_k`$ or in stage $`k+1`$, followed by the class at which stage $`k+1`$ ends. This proves the claim.

*Number of stages.* Suppose $`|Z_k|\le JL_1`$. At the end of stage $`k`$ the walk is at some $`y\in\mathcal W`$. By (F5), (F6), (4.1) and (4.3) the probability to hit $`Z_k`$ before $`r`$ is at most $`C(y\leftrightarrow Z_k)R(y\leftrightarrow r)\le|Z_k|\,\Delta L\,n^{t_0-\eta}\varrho\le\theta_0`$, since all edges at classes of $`Z_k`$ are outer. (If $`y=r`$ we stop.) By the strong Markov property and Lemma 4.3, with probability at least $`1-Jn^{-10}-\theta_0^{J-1}\ge1-n^{-7}`$ there are fewer than $`J`$ stages after the first, hence at most $`J`$ in all, each adds at most $`L_1`$ classes, and each moves the relation distance by at most $`2(b+2)J`$ from a class in the set before. Take $`n_0=2(b+2)J^2`$ and a union bound over at most $`n`$ classes $`x`$. Here $`|I(x)|\le JL_1`$. $`\square`$

### 4.4 Few merges

Let $`F''=T''\setminus E_{\rm in}`$, the set of outer edges of $`T''`$. Consider the components of the forest $`F''`$ on all classes.

**Lemma 4.5 (outward steps are rare).** Let $`y_1,\dots,y_k\in\mathcal W\setminus\{r\}`$ be distinct. The probability that for every $`j`$ the first edge of the $`T''`$-path from $`y_j`$ to $`r`$ is outer is at most $`\theta_0^k`$.

*Proof.* Fix outer edges $`e_j`$ at $`y_j`$. If $`t`$ is a spanning tree in which $`e_j`$ is the first edge from $`y_j`$ towards $`r`$ for each $`j`$, then $`t\setminus\{e_1,\dots,e_k\}`$ is a spanning forest with $`k+1`$ components, each containing exactly one of $`r,y_1,\dots,y_k`$. This map is injective for fixed $`(e_j)`$. By (F1) the probability of such trees is at most

```math
\prod_jw_{e_j}\cdot\frac{Z_{\{r,y_1,\dots,y_k\}}}{Z_{\{r\}}}=\prod_jw_{e_j}\cdot\prod_jR\big(y_j\leftrightarrow\{r,y_1,\dots,y_{j-1}\}\big)\le\prod_jw_{e_j}\varrho .
```

Sum over the choices of $`e_j`$. Each $`y_j`$ has at most $`\Delta L`$ outer edges, each with weight at most $`n^{t_0-\eta}`$, so the sum is at most $`(\Delta Ln^{t_0-\eta}\varrho)^k\le\theta_0^k`$. $`\square`$

**Proposition 4.6 (few merges).** Let $`k_1=\lceil8/\eta\rceil`$. With probability at least $`1-2n^{-2}`$, every component of $`F''`$ contains at least one and at most $`k_1`$ classes of $`\mathcal W`$, and any two classes in one component are joined in $`F''`$ by at most $`L_3:=2(k_1+1)(L_2+1)`$ edges.

*Proof.* Let $`Q`$ be a component of $`F''`$ and $`a`$ its class closest to $`r`$ in $`T''`$. Then $`a\in\mathcal W`$: if $`a\ne r`$, the first edge from $`a`$ to $`r`$ is not in $`F''`$, so it is in $`E_{\rm in}`$, and its ends are in $`\mathcal W`$. Let $`y\in Q\cap\mathcal W`$, $`y\ne a`$. The path from $`y`$ to $`a`$ is in $`Q`$, so the first edge from $`y`$ towards $`r`$ is outer. Let $`\varphi(y)`$ be the next class of $`\mathcal W`$ on the path from $`y`$ to $`r`$. It is in $`Q`$, because the path from $`y`$ to $`a`$ is in $`Q`$ and ends in $`\mathcal W`$. The first edge leads from $`y`$ to a class $`z`$, and $`\varphi(y)=z`$ or $`\varphi(y)=\varphi(z)`$ in the notation of 4.3. On the event of Lemma 4.4, $`\varphi(y)`$ is at relation distance at most $`n_0+1`$ from $`y`$ and at most $`L_2+1`$ edges away in $`T''`$.

So $`\varphi`$ makes $`Q\cap\mathcal W`$ a tree with sink $`a`$, in which each edge joins classes at relation distance at most $`n_0+1`$. Suppose $`|Q\cap\mathcal W|\gt k_1`$. Then there is a set of $`k_1+1`$ classes of $`Q\cap\mathcal W`$ that contains $`a`$ and is closed under $`\varphi`$ (away from $`a`$). It is connected in the graph on $`\mathcal W`$ that joins classes at relation distance at most $`n_0+1`$. This graph has maximal degree at most $`V_1=(\log n)^{C}`$. The number of connected sets with $`k_1+1`$ vertices in it is at most $`n(eV_1)^{k_1+1}`$, and there are $`k_1+1`$ choices of the sink. By Lemma 4.5 (the other $`k_1`$ classes have outer first edges, and none of them is $`r`$) the probability is at most $`n(k_1+1)(eV_1)^{k_1+1}\theta_0^{k_1}\le n^{-2}`$ for $`n`$ large, as $`\theta_0^{k_1}\le n^{-4}`$. The exceptional event of Lemma 4.4 has probability at most $`n^{-5}`$.

For the distances: a class outside $`\mathcal W`$ reaches $`\mathcal W`$ within $`L_2+1`$ edges, and then at most $`k_1`$ applications of $`\varphi`$ reach $`a`$, each with at most $`L_2+1`$ edges. All these paths are in $`Q`$. $`\square`$

### 4.5 The remaining graph is balanced and mixes fast

Condition on $`F''`$, and assume it satisfies the conclusion of Proposition 4.6. By (F2) the rest $`T_f:=T''\cap E_{\rm in}`$ is a UST of the graph $`G_f`$, whose vertices are the components of $`F''`$ and whose edges are $`E_{\rm in}`$ (loops dropped). Let $`m_f`$ be its number of vertices. Each vertex of $`G_f`$ contains between $`1`$ and $`k_1L`$ vertices of $`W_0`$, so

```math
\frac{cN}{k_1L}\le m_f\le N. \tag{4.4}
```

**Lemma 4.7.** For $`n`$ large $`G_f`$ satisfies the hypotheses of Theorem 2.1 with $`\Theta=n^{5\delta}`$, provided $`\delta\le a/250`$, where $`a=1-3\gamma`$.

*Proof.* For a set $`Q`$ of vertices of $`G_f`$ let $`A(Q)\subset W_0`$ be the set of vertices of $`W_0`$ in it, and let $`c(Q)`$ be the sum over its vertices of the total weight of edges at them. By (4.2), $`c(Q)\le\Delta n^{g+\delta}|A(Q)|`$. For each vertex $`x`$ of $`G_f`$, as $`(W_0,O_0)`$ is connected and $`m_f\ge2`$, some $`O_0`$-edge inside $`W_0`$ leaves $`x`$, so $`c(x)\ge n^{t_0}=n^{g-\delta}`$. And $`c(x)\le\Delta k_1Ln^{g+\delta}`$. So $`\pi(x)m_f`$ is between $`n^{-2\delta}/\mathrm{polylog}`$ and $`n^{2\delta}\,\mathrm{polylog}`$, which gives (a).

Let $`\pi(Q)\le\frac12`$ and $`A=A(Q)`$. The edges of $`\partial_{O_0}A`$ are edges of $`G_f`$ between $`Q`$ and its complement with weight at least $`n^{t_0}`$. By (P3) their total weight is at least $`n^{t_0}\frac c{\log n}\min(|A|,|W_0\setminus A|)`$. Since $`c(Q)\le c(Q^c)`$, we have $`c(Q)\le\Delta n^{g+\delta}\min(|A|,|W_0\setminus A|)`$. So the bottleneck ratio of the lazy walk is at least $`\frac{c}{2\Delta\log n}n^{-2\delta}`$. By (T4) we can take $`t_1\le n^{4\delta}\,\mathrm{polylog}\le\Theta`$. This is (b). Finally $`\Theta\ge100+10\log m_f`$, and $`\Theta^{40}=n^{200\delta}\le n^{4a/5}\le m_f`$ for $`n`$ large, since $`m_f=n^{a+o(1)}`$. This is (c). $`\square`$

---

## 5. Conclusion

**Proof of Theorem B.** It is enough to treat small $`\kappa`$. Fix $`\delta\le\min(a/250,g/5)`$ with $`61\delta\le\kappa`$, and all other parameters as in section 3. Whp the environment satisfies (P1) to (P4). Let $`K''`$ be any of the two networks of 4.1, let $`T''\sim\mathrm{UST}(K'')`$, and let $`T^{\rm ext}`$ be the spanning tree of $`K`$ formed by $`T''`$ and the contracted edges.

*Comparison of diameters.* On the event of Proposition 4.6,

```math
\mathrm{diam}(T_f)\le\mathrm{diam}(T^{\rm ext})\le(\mathrm{diam}(T_f)+1)(L_3+1)(L+1). \tag{5.1}
```

For the left side: $`T_f`$ arises from $`T^{\rm ext}`$ by contracting connected subgraphs, which does not increase distances. For the right side: a path in $`T^{\rm ext}`$ visits at most $`\mathrm{diam}(T_f)+1`$ components of $`F''`$, each once. In each it visits at most $`L_3+1`$ classes by Proposition 4.6. In each class it uses at most $`L-1`$ contracted edges, and one further edge leads to the next class.

*Size.* By Lemma 4.7, Theorem 2.1 and (4.4), with probability tending to one

```math
\tfrac12n^{-55\delta}\big(cN/(k_1L)\big)^{1/2}\le\mathrm{diam}(T_f)\le4n^{20\delta}N^{1/2}.
```

With (5.1), $`N^{1/2}n^{-56\delta}\le\mathrm{diam}(T^{\rm ext})\le N^{1/2}n^{21\delta}`$ with probability tending to one, uniformly over all networks $`K''`$ of the kind described in 4.1.

*Transfer.* By Lemma 4.1 with $`\mathcal E=\{\mathrm{diam}\le N^{1/2}n^{21\delta}\}`$, $`P(T_K\in\mathcal E)\ge P(T^{\rm ext}\in\mathcal E)\to1`$ for the first network. With $`\mathcal E=\{\mathrm{diam}\ge N^{1/2}n^{-56\delta}\}`$ the same holds for the second network. $`\square`$

**Proof of the Main theorem.** Let $`\kappa\gt 0`$ be small. We have $`\epsilon_1=n^{-\gamma+o(1)}`$ and $`N=(\frac43+o(1))\epsilon_1^3n`$ whp, so

```math
\epsilon_1^{-1}N^{1/2}=n^{o(1)}(\epsilon_1n)^{1/2}=n^{\frac{1-\gamma}2+o(1)} .
```

Theorem B and Lemma 1.6 give $`\mathrm{diam}(T_1)=n^{(1-\gamma)/2+O(\kappa)}`$ whp (here $`\mathrm{diam}(T_K)\ge N^{1/2}n^{-\kappa}\ge n^{\kappa}`$ for $`\kappa\lt a/5`$). In Corollary 1.4 the error terms are $`\ell_1=n^{\gamma+o(1)}`$ and $`n^{1/6}\epsilon_*^{-1/2}=n^{1/6+\gamma/2+o(1)}`$. For $`\gamma\lt \frac13`$ we have

```math
\frac{1-\gamma}2-\gamma=\frac{1-3\gamma}2\gt 0,\qquad\frac{1-\gamma}2-\Big(\frac16+\frac\gamma2\Big)=\frac{1-3\gamma}3\gt 0 .
```

So both errors are smaller than $`\mathrm{diam}(T_1)`$ by a power of $`n`$ when $`\kappa`$ is small, and $`D_n=n^{(1-\gamma)/2+O(\kappa)}`$ whp. As $`\kappa`$ is arbitrary, the theorem follows. $`\square`$

**What is used about $`\beta_n`$.** Only $`\log\beta_n/\log n\to1+\gamma`$ with $`0\lt \gamma\lt \frac13`$. No regularity of the sequence is needed, because $`g`$ is a constant and $`\epsilon_1`$ is defined from $`\beta_n`$.

**What the proof does not give.** The loss $`n^{o(1)}`$ is not made explicit. The proof does not give the constant, the logarithmic factors or the scaling limit. The end points $`\gamma=0`$ and $`\gamma=\frac13`$ are not treated here.
