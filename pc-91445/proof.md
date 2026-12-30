# The metric cost of flattening Berry curvature in two bands: the sharp constant

## 0. Statement

Let $`\Lambda\subset\mathbb R^2`$ be a lattice whose cells have area one, and $`T=\mathbb R^2/\Lambda`$. The problem asks about $`\Lambda=\mathbb Z^2`$. For a smooth map $`n:T\to S^2`$ of degree one put

```math
J=\frac{n\cdot(n_x\times n_y)}{4\pi},\quad V(n)=\int_T(J-1)^2,\quad M(n)=\int_T\operatorname{tr}g=\frac14\int_T|\nabla n|^2,\quad m(\varepsilon)=\inf\{M(n):V(n)\le\varepsilon\}.
```

A *superbase* of $`\Lambda`$ is a triple $`v_0,v_1,v_2`$ with $`v_0+v_1+v_2=0`$ such that $`v_1,v_2`$ is a basis. It is *non-obtuse* if $`p=-v_1\cdot v_2`$, $`q=-v_2\cdot v_0`$, $`r=-v_0\cdot v_1`$ are all $`\ge0`$. Define

```math
S(\Lambda)=\Big(\sqrt3+p+q+r\Big)^{1/2},\qquad p+q+r=\tfrac12\big(|v_0|^2+|v_1|^2+|v_2|^2\big).
```

Lemma 1 shows that a non-obtuse superbase exists and that $`S(\Lambda)`$ does not depend on its choice. For $`\mathbb Z^2`$ take $`v_1=(1,0)`$, $`v_2=(0,1)`$. Then $`p=0`$, $`q=r=1`$ and $`S(\mathbb Z^2)^2=2+\sqrt3`$.

**Theorem.** For every lattice $`\Lambda`$ of covolume one,

```math
\lim_{\varepsilon\downarrow0}\frac{m(\varepsilon)}{\log(1/\varepsilon)}=S(\Lambda)^2 .
```

In particular the limit asked for in the problem exists and equals $`2+\sqrt3`$. Over all $`\Lambda`$ the constant is at least $`2\sqrt3`$, with equality only for the hexagonal lattice.

*Credit.* The upper bound $`2+\sqrt3`$ for $`\mathbb Z^2`$ is due to the proposers. The number $`S(\Lambda)`$ is the length of the shortest spine of $`T`$ (Martelli, Novaga, Pluda, Riolo, arXiv:1511.02367, formula after Theorem 4.9), and the least perimeter of a fundamental domain is $`2S(\Lambda)`$ (Choe, J. Differential Geom. 29 (1989), Section 4 and Appendix 1). Lemmas 1 and 2 below reprove what is needed of this in the form that is needed. New are the lower bound for the map problem (Sections 3 to 6) and the result for all $`\Lambda`$.

*Conventions.* $`|\cdot|`$ is area on $`T`$ or $`\mathbb R^2`$. $`\sigma`$ is area on $`S^2`$ divided by $`4\pi`$. $`H^1`$ is length. $`\lambda_1`$ is the length of the shortest nonzero vector of $`\Lambda`$. A closed curve on $`T`$ that is not contractible has length at least $`\lambda_1`$. A simple closed contractible curve on $`T`$ bounds a unique closed disc, and this disc lifts homeomorphically to $`\mathbb R^2`$. If the curve has length $`\ell\lt \lambda_1`$, the lifted disc has diameter at most $`\ell/2`$ and area at most $`\ell^2/4\pi`$. The diameter of a closed disc in $`T`$ always means the diameter of its lift to $`\mathbb R^2`$. "Loop" means simple closed curve.

*Fact N.* Let $`\xi_1,\xi_2`$ be a basis of the dual lattice, so that $`x\mapsto\xi_i\cdot x`$ maps $`T`$ to $`\mathbb R/\mathbb Z`$. If a set $`W\subset T`$ contains a noncontractible closed curve and $`W`$ is covered by finitely many closed discs with diameters $`d_1,d_2,\dots`$, then $`\sum d_k\ge c_\Lambda:=1/\max|\xi_i|`$. Proof. The class of the curve pairs nontrivially with some $`\xi_i`$, so $`\xi_i\cdot x`$ maps the curve onto $`\mathbb R/\mathbb Z`$. The lift of a covering disc is connected, so $`\xi_i\cdot x`$ maps it to an interval of length at most $`|\xi_i|d_k`$. The images of the discs in $`\mathbb R/\mathbb Z`$ therefore have total length at most $`|\xi_i|\sum d_k`$, and they cover $`\mathbb R/\mathbb Z`$. So $`|\xi_i|\sum d_k\ge1`$. $`\square`$

## 1. Three points of a lattice

**Lemma 1.** (a) A non-obtuse superbase exists. (b) Let $`A_1,A_2,A_3\in\Lambda`$ be not collinear and $`P\in\mathbb R^2`$. Then $`|P-A_1|+|P-A_2|+|P-A_3|\ge S(\Lambda)`$, where $`S(\Lambda)`$ is computed from any non-obtuse superbase. (c) Equality occurs for a suitable triple and point. In particular $`S(\Lambda)`$ is well defined. (d) $`S(\Lambda)^2\ge2\sqrt3`$, with equality only for the hexagonal lattice.

*Proof.* (a) Let $`v_1`$ be a shortest nonzero vector and $`v_2`$ a shortest vector independent of $`v_1`$. They form a basis, and $`|v_1\cdot v_2|\le|v_1|^2/2`$, since otherwise $`v_2\pm v_1`$ is shorter than $`v_2`$. Change the sign of $`v_2`$ so that $`v_1\cdot v_2\le0`$. Then $`v_0\cdot v_1=-|v_1|^2-v_1\cdot v_2\le-|v_1|^2/2`$ and $`v_0\cdot v_2=-|v_2|^2-v_1\cdot v_2\le-|v_2|^2+|v_1|^2/2\lt 0`$.

(b) Use complex numbers and $`\omega=e^{2\pi i/3}`$. Since $`1+\omega+\omega^2=0`$,

```math
\sum_k|P-A_k|\ge|(P-A_1)+\omega(P-A_2)+\omega^2(P-A_3)|=|A_1+\omega A_2+\omega^2A_3|. \tag{1}
```

Expanding the square gives

```math
|A_1+\omega A_2+\omega^2A_3|^2=\tfrac12(a^2+b^2+c^2)\pm2\sqrt3\,\Delta, \tag{2}
```

where $`a,b,c`$ are the side lengths and $`\Delta`$ the area of the triangle, and the sign is the orientation. Exchanging $`A_2`$ and $`A_3`$ changes the sign, so we may take the plus sign. Now $`\Delta\ge\frac12`$. Write lattice vectors as $`x=x_1v_1+x_2v_2`$. From $`|v_1|^2=p+r`$, $`|v_2|^2=p+q`$, $`v_1\cdot v_2=-p`$ we get

```math
|x|^2=r\,x_1^2+q\,x_2^2+p\,(x_1-x_2)^2 .\tag{3}
```

Let $`x,y`$ be two of the side vectors, so that $`x-y`$ is the third up to sign. Then

```math
a^2+b^2+c^2=r\{x_1^2+y_1^2+(x_1-y_1)^2\}+q\{x_2^2+y_2^2+(x_2-y_2)^2\}+p\{x_{12}^2+y_{12}^2+(x_{12}-y_{12})^2\}
```

with $`x_{12}=x_1-x_2`$, $`y_{12}=y_1-y_2`$. As $`x,y`$ are independent, none of the integer pairs $`(x_1,y_1)`$, $`(x_2,y_2)`$, $`(x_{12},y_{12})`$ is zero, so every brace is at least $`2`$. Hence $`a^2+b^2+c^2\ge2(p+q+r)`$ and (2) is at least $`p+q+r+\sqrt3`$.

(c) Take the triangle $`0,v_1,-v_2`$. Its sides are $`|v_1|,|v_2|,|v_0|`$ and its area is $`\frac12`$, so (2) is equal to $`S^2`$. Its angles have cosines with the signs of $`r,q,p`$, so all are at most $`90`$ degrees. A triangle with all angles below $`120`$ degrees has an interior point $`P`$ from which the sides are seen at $`120`$ degrees. For it the three terms in (1), taken in the matching orientation, are positive multiples of one complex number, and (1) is an equality.

(d) The covolume is one, so $`pq+qr+rp=(p+r)(p+q)-p^2=1`$. Therefore $`(p+q+r)^2\ge3(pq+qr+rp)=3`$, with equality only for $`p=q=r`$. Then $`|v_0|=|v_1|=|v_2|`$ and $`\Lambda`$ is hexagonal. $`\square`$

## 2. Perimeter of discs that almost fill the torus

**Lemma 2.** For every $`\delta\gt 0`$ there is $`a=a(\delta,\Lambda)\gt 0`$ such that every closed disc $`D\subset T`$ bounded by a piecewise smooth loop with $`|D|\ge1-a`$ satisfies $`H^1(\partial D)\ge2S(\Lambda)-\delta`$.

*Proof.* Suppose not. Then there are discs $`D_k`$ with $`|D_k|\to1`$ and $`H^1(\partial D_k)\to\ell\lt 2S`$. Lift $`D_k`$ to $`\tilde D_k\subset\mathbb R^2`$. The translates $`\tilde D_k+v`$, $`v\in\Lambda`$, are disjoint. Let $`\gamma_k:[0,1]\to\mathbb R^2`$ run around $`\partial\tilde D_k`$ with constant speed and positive orientation, starting in a fixed compact cell. By Arzelà-Ascoli a subsequence converges uniformly to a closed Lipschitz curve $`\gamma`$ of length at most $`\ell`$. Put $`K=\gamma([0,1])`$ and $`\Gamma=K+\Lambda`$, a closed set and a locally finite union. Both have measure zero.

*Step 1: a winding number identity.* Let $`w(x)=\sum_{v\in\Lambda}\operatorname{wind}(\gamma+v,x)`$ for $`x\notin\Gamma`$. This is a locally finite sum and locally constant on $`\mathbb R^2\setminus\Gamma`$. For $`x\notin\Gamma`$ we have $`\operatorname{wind}(\gamma+v,x)=\lim_k\operatorname{wind}(\gamma_k+v,x)=\lim_k1_{\tilde D_k+v}(x)`$. So $`w`$ has values in $`\{0,1\}`$. All $`\tilde D_k`$ lie in one fixed ball, so dominated convergence gives $`\int_{\mathbb R^2}\operatorname{wind}(\gamma,x)dx=\lim|\tilde D_k|=1`$. Hence $`w`$ has integral one over a cell, and $`w=1`$ on all of $`\mathbb R^2\setminus\Gamma`$.

*Step 2: the image is covered twice.* Let $`\pi:\mathbb R^2\to T`$ be the projection, $`X=\pi(K)`$, and $`N(z)=\#\{t\in[0,1):\pi\gamma(t)=z\}`$. Claim: $`H^1(X)\le\ell/2`$. By the area formula, for almost every $`c`$ the set $`\{t:\gamma_2(t)+v_2=c\}`$ is finite for every $`v\in\Lambda`$, and at its points $`\gamma_2'`$ exists and is not zero. Fix such $`c`$. On the horizontal line at height $`c`$ the winding number of a curve around $`(x_1,c)`$ is the sum of $`\operatorname{sign}\gamma_2'(t)`$ over the crossings to the right of $`x_1`$. At a point $`z`$ of $`\Gamma`$ on this line, $`w`$ is $`1`$ on both sides close to $`z`$. So the signs at all pairs $`(t,v)`$ with $`\gamma(t)+v=z`$ add up to $`0`$. Hence $`N(\pi(z))`$ is even and at least $`2`$. Let $`B=\{t\in[0,1):N(\pi\gamma(t))=1\}`$. This is a Borel set. Indeed, divide $`[0,1)`$ into $`2^k`$ half-open intervals of equal length. Their images under $`\pi\gamma`$ are countable unions of compact sets. So the number $`N_k(z)`$ of these images that contain $`z`$ is a Borel function of $`z`$, $`N_k`$ increases to $`N`$ as $`k\to\infty`$, and $`N`$ is Borel. For almost every $`c`$ no $`t\in B`$ has $`\gamma_2(t)=c`$, so $`\int_B|\gamma_2'|=0`$. Vertical lines give $`\int_B|\gamma_1'|=0`$. So $`H^1(\pi\gamma(B))\le\int_B|\gamma'|=0`$. The area formula now gives $`\ell\ge\int_0^1|\gamma'|=\int_XN\,dH^1\ge2H^1(X)`$.

*Step 3: enough translates are chained together.* Let $`H`$ be the set of $`v\in\Lambda`$ for which there is a chain $`0=u_0,u_1,\dots,u_j=v`$ in $`\Lambda`$ with $`(K+u_{i-1})\cap(K+u_i)\ne\emptyset`$. $`H`$ is a subgroup. Put $`A=K+H`$. This set is closed, and any two of its points are joined by a rectifiable path in $`A`$. If $`A\cap(A+u)\ne\emptyset`$ for some $`u\in\Lambda`$, then $`u\in H`$. Claim: $`H`$ has rank $`2`$. Suppose the rank is at most $`1`$. Put $`w_H(x)=\sum_{v\in H}\operatorname{wind}(\gamma+v,x)`$, locally constant off $`A`$. Then $`\sum_{c\in\Lambda/H}w_H(x-c)=w(x)=1`$ off $`\Gamma`$. The set $`\Gamma\setminus A=\bigcup_{c\ne0}(A+c)`$ is closed and disjoint from $`A`$. The union of small open discs centred on $`A`$ is a connected open neighbourhood $`U`$ of $`A`$ that avoids it. On $`U`$ the function $`h(x)=1-\sum_{c\ne0}w_H(x-c)`$ is locally constant, hence constant. On $`U\setminus A`$ it is equal to $`w_H`$. So $`w_H`$ on $`\mathbb R^2\setminus A`$ and $`h`$ on $`U`$ together define a locally constant function on $`\mathbb R^2`$, which is constant. As the rank is at most $`1`$, $`A`$ lies in a strip or in a bounded convex set, and $`w_H=0`$ outside it. So $`w_H=0`$ off $`A`$, and $`w=0`$, a contradiction.

*Step 4: $`H^1(X)\ge S(\Lambda)`$.* Among all rectifiable paths in $`A`$ from a point $`z`$ to $`z+v`$ with $`v\in H\setminus\{0\}`$ there is a shortest one, by Arzelà-Ascoli, because $`z`$ may be moved into a compact set by $`H`$. Call it $`c`$, with vector $`v`$. If $`\pi c(t)=\pi c(t')`$ for $`t\lt t'`$ and $`(t,t')\neq(0,1)`$, then $`c(t')=c(t)+u`$ with $`u\in H`$. For $`u\ne0`$ the piece from $`t`$ to $`t'`$ is a shorter admissible path. For $`u=0`$ this piece can be removed. Both are impossible. So $`\sigma_1=\pi c`$ is a loop in $`X`$ with class $`v\neq0`$, and $`v`$ is primitive in $`\Lambda`$, since the class of a noncontractible loop on a torus is primitive. Let $`\ell_0=c+\mathbb Zv`$. The curves $`\ell_0+u`$ with $`u\in H/\mathbb Zv`$ are pairwise disjoint simple arcs, infinite in both directions, because $`\sigma_1`$ is simple.

Let $`\beta:[0,1]\to A`$ be a shortest rectifiable path in $`A`$ from $`\ell_0`$ to $`\ell_0+u`$, over all $`u\in H\setminus\mathbb Zv`$. It exists by the same compactness argument (move the starting point by $`\mathbb Zv`$), and has positive length. For $`0\lt t\lt 1`$ the point $`\beta(t)`$ is not in any $`\ell_0+u'`$ with $`u'\in H`$, since one of the two parts of $`\beta`$ would be a shorter admissible path. So $`\pi\beta(t)\notin\sigma_1`$ for $`0\lt t\lt 1`$.

Case 1: $`\pi\beta(t)=\pi\beta(t')`$ for some $`0\le t\lt t'\le1`$. Then $`\beta(t)=\beta(t')+u'`$ with $`u'\in H`$, and $`u'\ne0`$ because $`\beta`$ is shortest. If $`u'\in\mathbb Zv`$, then $`\beta|_{[0,t]}`$ followed by $`\beta|_{[t',1]}+u'`$ is a shorter path from $`\ell_0`$ to $`\ell_0+u+u'`$ with $`u+u'\notin\mathbb Zv`$, which is impossible. So $`u'\notin\mathbb Zv`$. As $`v`$ is primitive, $`u'`$ and $`v`$ are independent. Choose the pair with $`t'-t`$ minimal. This minimum exists, because the pairs with $`u'\ne0`$ form a compact set on which $`|\beta(t)-\beta(t')|\ge\lambda_1`$. Then $`\pi\beta`$ is injective on $`[t,t')`$, so this piece has $`H^1`$ measure at least $`|u'|`$. Its interior is disjoint from $`\sigma_1`$. By Lemma 1(b) with $`P=A_1=0`$, $`A_2=v`$, $`A_3=u'`$ we get $`H^1(X)\ge|v|+|u'|\ge S(\Lambda)`$.

Case 2: $`\pi\beta`$ is injective on $`[0,1]`$. Let $`P=\beta(0)\in\ell_0`$ and $`Q=\beta(1)\in\ell_0+u`$. The points $`Q-u+kv`$, $`k\in\mathbb Z`$, lie on $`\ell_0`$ and are different from $`P`$, since $`\pi(P)\neq\pi(Q)`$. So there is $`k`$ such that $`P`$ lies on $`\ell_0`$ strictly between $`Q'=Q-u+kv`$ and $`Q'+v`$. The two pieces of $`\ell_0`$ from $`Q'`$ to $`P`$ and from $`P`$ to $`Q'+v`$ project injectively and together form $`\sigma_1`$. Hence

```math
H^1(X)\ge|P-Q|+|P-Q'|+|P-(Q'+v)| .
```

The points $`Q,Q',Q'+v`$ differ by lattice vectors, and they are not collinear, since $`Q-Q'=u-kv`$ is not in $`\mathbb Zv`$ and $`v`$ is primitive. After a translation Lemma 1(b) gives $`H^1(X)\ge S(\Lambda)`$.

Steps 2 and 4 give $`\ell\ge2S(\Lambda)`$, a contradiction. $`\square`$

## 3. Lower bound: set-up and the bad set

Write $`S=S(\Lambda)`$ and $`L=\log(1/\varepsilon)`$. Let $`n`$ be smooth of degree one with $`V(n)\le\varepsilon`$. We may assume

```math
M(n)\le2S^2L, \tag{4}
```

since otherwise $`M(n)\gt S^2L`$ and there is nothing to prove. "For small $`\varepsilon`$" always means $`\varepsilon\lt \varepsilon_0`$, where $`\varepsilon_0`$ depends on $`\Lambda`$ and on the auxiliary parameters $`\delta,d,\beta_0,R`$ below, but not on $`n`$.

**Lemma 3.** Call $`x\in T`$ *good* if $`n(x)`$ is a regular value of $`n`$, $`J(x)\gt 0`$ and $`x`$ is the only preimage of $`n(x)`$. Let $`E`$ be the set of points that are not good. Then $`|E|\le8\varepsilon`$. The set of $`q\in S^2`$ that are not of the form $`n(x)`$ with $`x`$ good has $`\sigma`$ measure at most $`\varepsilon`$.

*Proof.* Where $`J\le0`$ we have $`(J-1)^2\ge1`$ and $`(J-1)^2\ge|J|`$. So $`|\{J\le0\}|\le\varepsilon`$ and $`\int J^-\le\varepsilon`$. For a regular value $`q`$ let $`N(q)`$ be the number of preimages. Their signs add up to $`1`$, so $`N`$ is odd and $`N(q)-1`$ is twice the number of negative preimages. So $`\int(N-1)d\sigma=2\int J^-\le2\varepsilon`$. Let $`Z`$ be the set of regular values with $`N\ge3`$. Then $`\sigma(Z)\le\varepsilon`$ and $`\int_ZN\,d\sigma\le3\varepsilon`$. A regular value outside $`Z`$ has one preimage, and there $`J\gt 0`$. By Sard's theorem this proves the second statement. Let $`a=|n^{-1}(Z)|`$. Then

```math
a\le\int_{n^{-1}(Z)}|J|+\int_{n^{-1}(Z)}|1-J|\le\int_ZN\,d\sigma+\sqrt{\varepsilon a}\le3\varepsilon+\tfrac12\varepsilon+\tfrac12a,
```

so $`a\le7\varepsilon`$. The preimage of the critical values consists of points with $`J=0`$ and of a null set, because $`n`$ is a local diffeomorphism where $`J\ne0`$ and the critical values are a null set. Together $`|E|\le8\varepsilon`$. $`\square`$

By Cauchy-Schwarz and (4),

```math
\int_E|\nabla n|\le\sqrt{8\varepsilon\cdot4M(n)}\le8S\sqrt{\varepsilon L}. \tag{5}
```

*Areas of preimages.* For a Borel set $`Q\subset S^2`$ the integral of $`J`$ over $`n^{-1}(Q)`$ is $`\sigma(Q)`$, because the degree is one. So $`x=|n^{-1}(Q)|`$ satisfies $`x\le\sigma(Q)+\sqrt{\varepsilon x}`$. This implies

```math
|n^{-1}(Q)|\le2\sigma(Q)+\varepsilon,\qquad |n^{-1}(Q)|^{1/2}\le\sigma(Q)^{1/2}+\varepsilon^{1/2}. \tag{6}
```

## 4. One small cell carries the topology of the torus

Put $`r_0=\sqrt\varepsilon\,L^2`$. Divide each face of the cube $`[-1,1]^3`$ into $`N\times N`$ equal squares, $`N=\lceil3/r_0\rceil`$, and project the cube radially to $`S^2`$. This gives a cell decomposition of $`S^2`$ into $`6N^2`$ closed discs with $`6N^2+2`$ vertices and $`12N^2`$ edges. The edges are arcs of great circles. The radial projection to $`S^2`$ does not increase lengths outside the unit ball, so each edge has length at most $`2/N`$ and each cell has geodesic diameter at most $`2\sqrt2/N\lt r_0`$. For small $`\varepsilon`$ the total edge length is at most $`24N\le80/r_0`$. Let $`G`$ be the union of the edges.

**Lemma 4.** For small $`\varepsilon`$ there is a rotation $`R_*\in SO(3)`$ such that all vertices of $`R_*G`$ are images of good points, $`n`$ is transverse to every open edge of $`R_*G`$, and

```math
H^1(n^{-1}(R_*G)\cap E)\le\eta:=210\,S\,L^{-3/2}.
```

*Proof.* Let $`R`$ be random with Haar measure. A vertex is not the image of a good point with probability at most $`\varepsilon`$ by Lemma 3. The expected number of such vertices is at most $`(6N^2+2)\varepsilon\le100\,\varepsilon/r_0^2=100L^{-4}\lt \frac14`$.

Let $`e`$ be an edge of length $`\ell\le1`$, $`m_e`$ its midpoint, and $`\omega_e`$ the unit tangent vector of $`e`$ at $`m_e`$, regarded as a point of $`S^2`$. With $`\omega_e`$ as north pole, $`m_e`$ is on the equator and $`e`$ is the piece of a meridian with latitudes in $`[-\ell/2,\ell/2]`$. Rotation by the angle $`t`$ about $`\omega_e`$ shifts the longitude by $`t`$. Fix $`R`$ and let $`\operatorname{lat}`$, $`\operatorname{lon}`$ be the coordinates with pole $`R\omega_e`$. The curves $`R\operatorname{Rot}(\omega_e,t)e`$, $`0\le t\lt 2\pi`$, are the pieces $`|\operatorname{lat}|\le\ell/2`$ of the meridians. By the coarea formula and $`|\nabla\operatorname{lon}(n)|\le|\nabla n|/\cos(\ell/2)`$ on this set,

```math
\int_0^{2\pi}H^1\big(n^{-1}(R\operatorname{Rot}(\omega_e,t)e)\cap E\big)dt\le\frac1{\cos(\ell/2)}\int_{E\cap\{|\operatorname{lat}(n)|\le\ell/2\}}|\nabla n| .
```

Haar measure is invariant under $`R\mapsto R\operatorname{Rot}(\omega_e,t)`$. For fixed $`x`$ the probability of $`|\operatorname{lat}(n(x))|\le\ell/2`$ is $`\sin(\ell/2)`$. Taking expectations,

```math
\mathbb E\,H^1(n^{-1}(Re)\cap E)\le\frac{\tan(\ell/2)}{2\pi}\int_E|\nabla n|\le\frac{\ell}{2\pi}\int_E|\nabla n|,
```

where $`\tan y\le2y`$ for $`0\le y\le\frac12`$ was used. Sum over the edges and use (5). The expectation of $`H^1(n^{-1}(RG)\cap E)`$ is at most $`\frac{80}{2\pi r_0}8S\sqrt{\varepsilon L}=\frac{320}{\pi}SL^{-3/2}`$. By Markov's inequality it is at most twice this, hence at most $`\eta`$, with probability at least $`\frac12`$. By Sard's theorem, for fixed $`R`$ and $`e`$ almost every $`t`$ is a regular value of $`\operatorname{lon}(n)`$ on the set $`|\operatorname{lat}(n)|\lt 90`$ degrees. So $`n`$ is transverse to the open edges of $`RG`$ almost surely. The three events occur together with probability at least $`\frac14`$. $`\square`$

Replace $`G`$ by $`R_*G`$, and let $`Q_1,Q_2,\dots`$ be the cells. For small $`\varepsilon`$, $`\eta\lt \min(\lambda_1,1)/4`$.

**The curves.** Let $`e`$ be an edge with end points $`q,q'`$. Then $`n^{-1}(e)`$ is a compact one-dimensional manifold with boundary. Its boundary consists of the unique points $`x_q,x_{q'}`$ over $`q,q'`$, near which $`n`$ is an orientation preserving diffeomorphism. So $`n^{-1}(e)`$ consists of one arc $`c_e`$ from $`x_q`$ to $`x_{q'}`$ and of loops in the preimage of the open edge. As $`n(c_e)`$ is connected, $`n(c_e)=e`$. A good point of $`n^{-1}(e)`$ is the only preimage of its value and so lies on $`c_e`$. Hence the loops are contained in $`E`$, and the total length of all of them, over all edges, is at most $`\eta`$. They will be called *small loops*. Choose for each edge $`e`$ a homeomorphism from $`e`$ to $`c_e`$ that sends $`q`$ to $`x_q`$ and $`q'`$ to $`x_{q'}`$. Together these give an injective continuous map $`c:G\to T`$. Only the vertices satisfy $`n(c(q))=q`$ in general. For other points of $`e`$ we only know $`n(c(q))\in e`$, since $`n`$ may fold along $`c_e`$. Nothing below uses more than this. For each cell, $`C_j=c(\partial Q_j)`$ is a loop, oriented by the positive orientation of $`\partial Q_j`$.

Let $`\Omega_j=n^{-1}(Q_j)`$. Its boundary is $`C_j`$ together with the small loops on the four edges. Along $`C_j`$ the set $`\Omega_j`$ is always on the same side, by transversality and by the local diffeomorphism at the vertices. At a vertex $`J\gt 0`$, so $`\Omega_j`$ is on the left of $`C_j`$. So the boundary of $`\Omega_j`$, as an oriented cycle, is $`C_j`$ plus oriented small loops. The small loops are shorter than $`\lambda_1`$ and contractible. Therefore $`C_j`$ is null-homologous. The fundamental group of $`T`$ is abelian, so $`C_j`$ is contractible and bounds a closed disc $`D_j`$. Let $`s_j=1`$ if $`D_j`$ is on the left of $`C_j`$ and $`s_j=-1`$ otherwise. Let $`Y_i`$ be the closed discs of the small loops on $`\partial Q_j`$. The function $`1_{\Omega_j}-s_j1_{D_j}-\sum_i\pm1_{Y_i}`$, with the signs given by the orientations, has no jump across any curve. So it is constant almost everywhere, and

```math
1_{\Omega_j}=m_j+s_j1_{D_j}+\sum_i\pm1_{Y_i}\quad\text{a.e.},\qquad m_j\in\mathbb Z. \tag{7}
```

**Lemma 5.** For small $`\varepsilon`$ there is a cell $`Q_{j_0}`$ with $`m_{j_0}=1`$, $`s_{j_0}=-1`$. Its disc $`D_0:=D_{j_0}`$ satisfies $`|D_0|\ge1-r_0^2-\varepsilon-\eta^2`$. Moreover $`T\setminus D_0\subset\Omega_{j_0}\cup Y'`$, where $`Y'`$ is the union of the finitely many small discs $`Y_i`$ of this cell, whose diameters add up to at most $`\eta/2`$.

*Proof.* The fundamental group of $`G`$ is generated by conjugates of the boundary curves of the cells, because $`S^2`$ is simply connected. The map $`c`$ sends these curves to contractible curves. So $`c`$ lifts to $`\tilde c:G\to\mathbb R^2`$. The signed area enclosed by $`\tilde c(\partial Q_j)`$ is $`s_j|D_j|`$. It is also $`\int\frac12(x\,dy-y\,dx)`$ over $`\tilde c(\partial Q_j)`$. Every edge belongs to exactly two cells and is traversed once in each direction. So $`\sum_js_j|D_j|=0`$. Integrate (7) over $`T`$ and sum over $`j`$. The sets $`\Omega_j`$ cover $`T`$ and overlap in null sets, and each small loop belongs to two cells, so

```math
1=\sum_jm_j+\theta,\qquad|\theta|\le2\sum\frac{(\text{length})^2}{4\pi}\le\frac{\eta^2}{2\pi}\lt 1 .
```

So $`\sum_jm_j=1`$, and $`m_j\ge1`$ for some $`j=j_0`$. For it (7) and (6) give

```math
s_{j_0}|D_{j_0}|\le|\Omega_{j_0}|-m_{j_0}+\frac{\eta^2}{4\pi}\le2\sigma(Q_{j_0})+\varepsilon+\eta^2-m_{j_0}.
```

$`Q_{j_0}`$ lies in a geodesic disc of radius $`r_0`$, so $`\sigma(Q_{j_0})\le\sin^2(r_0/2)\le r_0^2/4`$. The right side is negative, so $`s_{j_0}=-1`$ and $`|D_{j_0}|\ge m_{j_0}-r_0^2-\varepsilon-\eta^2`$. As $`|D_{j_0}|\le1`$, $`m_{j_0}=1`$. Now (7) reads $`1_{\Omega_{j_0}}=1-1_{D_0}+\sum\pm1_{Y_i}`$. So almost every point of $`T\setminus(D_0\cup Y')`$ lies in $`\Omega_{j_0}`$. This set is open and $`\Omega_{j_0}`$ is closed, so all its points do. $`\square`$

*Remark.* This lemma covers folded maps, several collapse points and slits. In all cases the integers $`m_j`$ add up to one.

## 5. Long level curves at every scale

Fix a point $`p\in Q_{j_0}`$, and let $`\rho(x)`$ be the geodesic distance from $`n(x)`$ to $`p`$. $`\rho`$ is smooth where $`0\lt \rho\lt \pi`$, and $`|\nabla\rho|\le|\nabla n|`$. For $`0\lt s\lt \pi`$ let $`B_s`$ be the closed geodesic disc of radius $`s`$ about $`p`$, with $`\sigma(B_s)=\sin^2(s/2)\le s^2/4`$, and

```math
\Omega^s=n^{-1}(B_s),\qquad P(s)=H^1(\{\rho=s\}),\qquad b(s)=H^1(\{\rho=s\}\cap E).
```

**Lemma 6.** Let $`\delta\gt 0`$ and let $`a=a(\delta)`$ be as in Lemma 2. Choose $`R\in(0,1)`$ and $`\beta_0\gt 0`$ with

```math
R^2/2+\beta_0^2\le a/2,\quad R^2/2+\beta_0^2\lt 1/2,\quad\beta_0\lt \min(\lambda_1,c_\Lambda)/2. \tag{8}
```

For small $`\varepsilon`$ the following holds. If $`2r_0\le s\le R`$, $`s`$ is a regular value of $`\rho`$ and $`b(s)\le\beta_0`$, then $`P(s)\ge2S-\delta`$.

*Proof.* The set $`\{\rho=s\}`$ is the boundary of $`\Omega^s`$ and a finite union of smooth loops.

*(i) At most one of these loops is not contained in $`E`$.* Let $`\gamma`$ be one of them and $`x\in\gamma`$ a good point. Then $`n(x)`$ is a regular value of $`n|_\gamma:\gamma\to\partial B_s`$ with exactly one preimage. So $`n|_\gamma`$ has degree $`1`$ modulo $`2`$ and is onto. If a different loop $`\gamma'`$ also contained a good point, it would also map onto $`\partial B_s`$. Then $`n(x)`$ would have two preimages, a contradiction.

So $`\{\rho=s\}`$ consists of loops of total length at most $`b(s)\le\beta_0\lt \lambda_1`$, with closed discs $`Y_i`$, and possibly of one more loop $`C_s`$. Let $`Y=\bigcup Y_i`$. Then $`|Y|\le\beta_0^2`$, and the diameters of the $`Y_i`$ add up to at most $`\beta_0/2`$. If $`C_s`$ exists, it is null-homologous as before, so it bounds a closed disc $`D_s`$. As in (7),

```math
1_{\Omega^s}=m\pm1_{D_s}+\sum\pm1_{Y_i}\ \text{a.e.},\qquad m\in\mathbb Z, \tag{9}
```

without the term $`1_{D_s}`$ if there is no $`C_s`$. By (6), $`|\Omega^s|\le R^2/2+\varepsilon`$.

*(ii) No noncontractible closed curve lies in $`Y\cup Y'`$*, by Fact N, because the diameters add up to at most $`(\beta_0+\eta)/2\lt c_\Lambda`$ for small $`\varepsilon`$.

Since $`p\in Q_{j_0}`$ and the diameter of $`Q_{j_0}`$ is below $`r_0\lt s`$, $`Q_{j_0}`$ lies in the interior of $`B_s`$. Hence $`\Omega_{j_0}\subset\Omega^s`$, and with Lemma 5

```math
T\setminus D_0\subset\Omega^s\cup Y'. \tag{10}
```

Also $`\partial D_0\subset n^{-1}(\partial Q_{j_0})`$ is disjoint from $`\{\rho=s\}`$.

*(iii) $`C_s`$ exists.* Otherwise $`1_{\Omega^s}=m`$ almost everywhere off $`Y`$. Since $`|\Omega^s|+|Y|\lt 1`$ for small $`\varepsilon`$ by (8), $`m=0`$. Then $`\Omega^s\subset Y`$ up to a null set, and with (10) the open set $`T\setminus(D_0\cup Y\cup Y')`$ is null, hence empty. So $`T\setminus D_0\subset Y\cup Y'`$. But $`T\setminus D_0`$ contains noncontractible closed curves. This contradicts (ii).

*(iv) $`|D_s|\ge1-a`$.* The loops $`\partial D_0`$ and $`\partial D_s=C_s`$ are disjoint. If $`\partial D_0`$ meets the interior of $`D_s`$, it lies in it and bounds a disc there. By uniqueness of the disc $`D_0\subset D_s`$. Then $`|D_s|\ge|D_0|\ge1-r_0^2-\varepsilon-\eta^2\ge1-a`$ for small $`\varepsilon`$. Otherwise $`\partial D_0\cap D_s=\emptyset`$, and the connected set $`D_s`$ lies in the interior of $`D_0`$ or in $`T\setminus D_0`$. In both cases $`W=T\setminus(D_0\cup D_s)`$ is an open torus with one or two disjoint closed discs removed. It contains noncontractible closed curves. By (9), $`1_{\Omega^s}=m`$ almost everywhere on $`W\setminus Y`$. By (ii) the open set $`W\setminus(Y\cup Y')`$ is not empty, so $`m\in\{0,1\}`$. If $`m=0`$, then by (10) $`W\setminus(Y\cup Y')`$ is null, hence empty, a contradiction. So $`m=1`$, and by (9) $`\Omega^s`$ contains almost all of $`T\setminus(D_s\cup Y)`$. Therefore $`|D_s|\ge1-|\Omega^s|-|Y|\ge1-R^2/2-\varepsilon-\beta_0^2\ge1-a`$ for small $`\varepsilon`$.

Lemma 2 gives $`P(s)\ge H^1(C_s)\ge2S-\delta`$. $`\square`$

## 6. End of the lower bound

Fix $`\delta\in(0,S)`$, then $`R,\beta_0`$ as in (8), and $`d\in(0,1)`$. By the coarea formula and (5), $`\int_0^\pi b(s)ds\le\int_E|\nabla\rho|\le8S\sqrt{\varepsilon L}`$. So the set of $`s`$ with $`b(s)\gt \beta_0`$ has measure at most $`\mu=8S\sqrt{\varepsilon L}/\beta_0`$. By Sard's theorem almost every $`s`$ is a regular value.

Let $`r_k=2r_0(1+d)^k`$ for $`k=0,\dots,\kappa`$, with $`\kappa`$ the largest integer such that $`r_\kappa\le R`$. Let $`0\le k\lt \kappa`$, $`r=r_k`$, and $`\mathcal A_k=\{r\lt \rho\lt (1+d)r\}`$. By Lemma 6 and the coarea formula,

```math
\int_{\mathcal A_k}|\nabla\rho|=\int_r^{(1+d)r}P(s)ds\ge(2S-\delta)(dr-\mu).
```

The derivative of $`\sin^2(s/2)`$ is $`\frac12\sin s\le s/2`$. So the annulus in $`S^2`$ has measure at most $`\frac{r^2}4(2d+d^2)`$, and (6) gives $`|\mathcal A_k|^{1/2}\le\frac r2\sqrt{2d+d^2}+\sqrt\varepsilon`$. By Cauchy-Schwarz

```math
\int_{\mathcal A_k}|\nabla\rho|^2\ge\frac{(2S-\delta)^2(dr-\mu)^2}{\big(\frac r2\sqrt{2d+d^2}+\sqrt\varepsilon\big)^2}\ge(2S-\delta)^2\frac{4d}{2+d}\,(1-o(1)).
```

Here $`o(1)\to0`$ as $`\varepsilon\to0`$, uniformly in $`k`$ and $`n`$, because $`r\ge2r_0=2\sqrt\varepsilon L^2`$, so $`\mu/(dr)\le4S/(\beta_0dL^{3/2})`$ and $`\sqrt\varepsilon/r\le1/(2L^2)`$. The annuli are disjoint, and $`\kappa\ge\frac{\log(R/2r_0)}{\log(1+d)}-1`$ with $`\log(1/r_0)=\frac12L-2\log L`$. So

```math
4M(n)\ge\int_T|\nabla\rho|^2\ge(2S-\delta)^2\,\frac{4d}{2+d}\cdot\frac{L}{2\log(1+d)}\,(1-o(1)).
```

The bound is uniform over all admissible $`n`$ with (4). Hence

```math
\liminf_{\varepsilon\to0}\frac{m(\varepsilon)}{L}\ge\min\Big\{2S^2,\ (2S-\delta)^2\,\frac{d}{2(2+d)\log(1+d)}\Big\}.
```

Let $`d\to0`$, where the last factor tends to $`\frac14`$, and then $`\delta\to0`$. This gives $`\liminf m(\varepsilon)/L\ge S(\Lambda)^2`$. $`\square`$

## 7. Upper bound

**Proposition 7.** Let $`K`$ be a closed polygon that is star-shaped with respect to an interior ball around $`0`$ and whose translates by $`\Lambda`$ tile the plane. Then $`\limsup_{\varepsilon\to0}m(\varepsilon)/\log(1/\varepsilon)\le\frac14\operatorname{Per}(K)^2`$.

For $`\Lambda=\mathbb Z^2`$ and the best hexagon this is the bound of the proposers, who use parallel hexagons as level curves. The construction below uses other level curves, because parallel curves of a general hexagon shrink to a segment, where their map has infinite energy.

*Proof. Level curves.* Let $`\phi\in\mathbb R/2\pi\mathbb Z`$ be the polar angle, $`R_K(\phi)`$ the radial function of $`K`$ (Lipschitz and bounded below), $`A_K=\frac12R_K^2`$, and $`\dot s(\phi)=(R_K^2+R_K'^2)^{1/2}`$ the derivative of arclength along $`\partial K`$. Then $`\int A_K=1`$, $`\int\dot s=P:=\operatorname{Per}(K)`$, and $`\dot s`$ is bounded above and below by positive constants. Let $`a_0`$ be a positive Lipschitz function of $`\phi`$ with $`\int a_0=1`$. Let $`0\lt t_1\lt 1`$, $`\chi(t)=\max(0,1-t/t_1)`$, $`k=\int_0^1\chi=t_1/2`$, and

```math
a_\infty=\frac{A_K-k\,a_0}{1-k},\qquad a(t,\phi)=\chi(t)a_0(\phi)+(1-\chi(t))a_\infty(\phi),\qquad A(t,\phi)=\int_t^1a(t',\phi)dt'.
```

For small $`t_1`$ we have $`a_\infty\gt 0`$. Then $`a`$ is Lipschitz, bounded above and below by positive constants, $`\int a(t,\phi)d\phi=1`$ for every $`t`$, $`A(0,\cdot)=A_K`$, and $`A(t,\cdot)=(1-t)a_\infty`$ for $`t\ge t_1`$. For fixed $`\phi`$, $`A`$ decreases strictly from $`A_K`$ to $`0`$. So each $`x\in K\setminus\{0\}`$ with polar coordinates $`(\varrho,\phi)`$ has a unique $`t(x)\in[0,1)`$ with $`\frac12\varrho^2=A(t,\phi)`$, and $`t=0`$ exactly on $`\partial K`$. Put $`\Theta(t,\phi)=\int_0^\phi a(t,\phi')d\phi'`$ modulo $`1`$. In oriented coordinates $`dx=\varrho\,d\varrho\wedge d\phi=dA\wedge d\phi=-a\,dt\wedge d\phi=d\Theta\wedge dt`$.

*Bounds.* Differentiating $`\frac12\varrho^2=A(t,\phi)`$ gives, with $`\varrho^2=2A`$,

```math
|\nabla t|^2=\frac{2A+A_\phi^2/(2A)}{a^2}. \tag{11}
```

Since $`|A_\phi|\le C(1-t)`$ and $`A\ge c(1-t)`$, we get $`|\nabla t|^2\le C(1-t)\le C`$ and $`|\nabla\Theta|\le C/\varrho`$ with $`\varrho^2\ge c(1-t)`$. So $`t`$ is Lipschitz on $`K`$.

*The map.* Let $`0\lt \varepsilon\lt \frac12`$, $`p(u)=2u^2-u^3`$, $`h(t)=\varepsilon p(t/\varepsilon)`$ for $`t\le\varepsilon`$ and $`h(t)=t`$ for $`t\ge\varepsilon`$. This is $`C^1`$, since $`p(1)=p'(1)=1`$. Let

```math
n=\big(2\sqrt{h(1-h)}\cos2\pi\Theta,\ 2\sqrt{h(1-h)}\sin2\pi\Theta,\ 2h-1\big)
```

on $`K`$, with the north pole at $`x=0`$. All of $`\partial K`$ goes to the south pole. So $`n`$ extends to $`T`$. It is Lipschitz, because $`\sqrt h\le Ct/\sqrt\varepsilon`$ and $`h'/\sqrt h\le C/\sqrt\varepsilon`$ near $`t=0`$, and $`\sqrt{1-h}\le C\varrho`$ near $`x=0`$. The area form of $`S^2`$ is $`d\theta\wedge dz`$ with $`z=2h-1`$ and $`\theta=2\pi\Theta`$. So $`J\,dx=\frac1{4\pi}2\pi\,d\Theta\wedge2h'dt=h'(t)\,dx`$, that is $`J=h'(t)`$. Therefore the degree is $`\int_0^1h'dt=1`$ and

```math
V(n)=\varepsilon\int_0^1(4u-3u^2-1)^2du=\varepsilon\int_0^1(1-u)^2(3u-1)^2du=\frac{2\varepsilon}{15}. \tag{12}
```

*Energy.* The metric of $`S^2`$ is $`dz^2/(1-z^2)+(1-z^2)d\theta^2`$, so

```math
M(n)=\frac14\int_K\frac{h'^2|\nabla t|^2}{h(1-h)}+4\pi^2\int_Kh(1-h)|\nabla\Theta|^2 .
```

The second integral is bounded by a constant $`C`$ independent of $`\varepsilon`$, since $`1-h\le C\varrho^2`$ near $`0`$. Let $`g(t)=\int|\nabla t|^2a\,d\phi`$ over the level curve, with $`|\nabla t|^2`$ from (11). As $`dx=a\,dt\,d\phi`$, the first integral is $`\frac14\int_0^1\frac{h'^2}{h(1-h)}g(t)dt`$. For $`t\lt \varepsilon`$ we have $`h'^2/h=p'^2/(\varepsilon p)\le C/\varepsilon`$, so this part is at most $`C`$. For $`t\gt \frac12`$ the integrand is bounded, because $`g\le C(1-t)`$. For $`\varepsilon\lt t\lt \frac12`$ the integrand is $`g(t)/(t(1-t))`$, and $`g`$ is Lipschitz there. So

```math
M(n)\le\tfrac14g(0)\log(1/\varepsilon)+C,\qquad g(0)=\int\frac{\dot s(\phi)^2}{a_0(\phi)}d\phi, \tag{13}
```

where $`C`$ does not depend on $`\varepsilon`$. The value $`g(0)`$ follows from (11), since $`2A_K+(A_K')^2/(2A_K)=R_K^2+R_K'^2`$. Mollifying $`\dot s/P`$ in $`\phi`$ gives Lipschitz functions $`a_0`$ with integral one and the same upper and lower bounds that converge almost everywhere to $`\dot s/P`$. By dominated convergence $`g(0)\to P^2`$. So for each $`\delta\gt 0`$ there is a choice with $`g(0)\le P^2+\delta`$.

*Smoothing.* Let $`n_k`$ be the convolution of $`n`$ with a standard mollifier of width $`1/k`$, divided by its length. As $`n`$ is Lipschitz, $`n_k\to n`$ uniformly and in $`W^{1,4}(T)`$. So $`V(n_k)\to V(n)=2\varepsilon/15\lt \varepsilon`$, $`M(n_k)\to M(n)`$, and the degree of $`n_k`$ is one for large $`k`$. So $`m(\varepsilon)\le M(n)`$. Divide by $`\log(1/\varepsilon)`$, let $`\varepsilon\to0`$, then $`\delta\to0`$. $`\square`$

**The hexagon.** Take the triangle of Lemma 1(c) and its point $`P`$. Let $`x_1,x_2,x_3`$ be the vectors from $`P`$ to the vertices, in counterclockwise order. They have mutual angles of $`120`$ degrees and lengths with sum $`S(\Lambda)`$. Let $`K`$ be the hexagon with consecutive edge vectors $`x_1,-x_3,x_2,-x_1,x_3,-x_2`$. The directions turn by $`60`$ degrees each time, so $`K`$ is convex, and it is centrally symmetric. Its perimeter is $`2S(\Lambda)`$. The translations that take the first three edges to the opposite edges are $`x_2-x_3`$, $`x_2-x_1`$ and $`x_3-x_1`$. For example the first one is the sum of the second and third edge vectors. They are side vectors of the triangle, and they generate $`\Lambda`$. The area is $`x_1\wedge x_2+x_2\wedge x_3+x_3\wedge x_1`$, twice the area of the triangle, that is $`1`$. A centrally symmetric hexagon tiles the plane by the lattice generated by these translations. So $`K`$ is a fundamental domain. Centre it at $`0`$ and apply Proposition 7. This gives $`\limsup m(\varepsilon)/\log(1/\varepsilon)\le S(\Lambda)^2`$ and, with Section 6, the Theorem. The last statement of the Theorem is Lemma 1(d). $`\square`$

## 8. A corollary for the combined action

This functional on a flat torus, without a potential, is the one minimised numerically over parallelogram cells by Hen and Karliner (arXiv:0711.2387, for charge two per cell) and studied by Shiga and Fukui (arXiv:2608.19770) for band geometry. Neither gives this limit.

For $`\mu\to\infty`$, $`\ \inf_n\{M(n)+\mu V(n)\}=(S(\Lambda)^2+o(1))\log\mu`$ over smooth degree-one maps.

*Proof.* Upper bound: take near-minimisers for $`\varepsilon=1/\mu`$. The value is at most $`m(1/\mu)+2`$. Lower bound: if $`M+\mu V\le2S^2\log\mu`$, then $`V\le\varepsilon:=2S^2\log\mu/\mu`$. So $`M\ge m(\varepsilon)=(S^2+o(1))\log(1/\varepsilon)`$ and $`\log(1/\varepsilon)=(1+o(1))\log\mu`$. $`\square`$

## 9. What stays open

The proof of Lemma 2 is by compactness. So the lower bound comes without a rate, and it is not shown that $`m(\varepsilon)-S^2\log(1/\varepsilon)`$ is bounded below. Maps of degree two or more (higher Chern number) are not treated.
