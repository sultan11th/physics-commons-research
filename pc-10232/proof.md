# The Bedford-Smillie map to the exterior solenoid has covering degree one

## 0. Statement

**Setting.** $`F`$ is a polynomial automorphism of $`\mathbb C^2`$ with dynamical degree $`d\ge 2`$ and $`|\det DF|\le 1`$. The set $`J`$ is connected and $`F`$ is uniformly hyperbolic on $`J`$. Write $`J^-_+=J^-\setminus K^+`$. The exterior solenoid is

```math
\Sigma_+=\{z=(z_n)_{n\in\mathbb Z}: |z_n|\gt 1,\ z_{n+1}=z_n^d\}
```

with the product topology, and $`\Phi:J^-_+\to\Sigma_+`$ is $`\Phi(p)=(\varphi(F^n(p)))_{n\in\mathbb Z}`$.

**Theorem.** $`\Phi`$ has covering degree one. So $`\Phi`$ is a homeomorphism from $`J^-_+`$ onto $`\Sigma_+`$, it conjugates $`F`$ to the shift, and each sequence in $`\Sigma_+`$ comes from exactly one point of $`J^-_+`$.

**Results used from the literature.**

- (BS6) Bedford and Smillie, Polynomial diffeomorphisms of C^2: VI. Theorem 0.2: if $`|\det DF|\le1`$, then $`J`$ is connected if and only if $`F`$ is unstably connected. Theorem 2.1 (it applies to unstably connected maps): $`\varphi`$ extends continuously to $`J^-_+`$ with $`\varphi\circ F=\varphi^d`$, and $`J^-_+`$ has a lamination by Riemann surfaces, each of which is a disk and is dense in $`J^-_+`$.
- (BS7) Bedford and Smillie, Polynomial diffeomorphisms of C^2: VII. Theorem 4.3(1): if $`F`$ is hyperbolic and unstably connected, then $`\Phi`$ is a covering map of finite degree $`k`$ with $`\gcd(k,d)=1`$.

These are the facts already contained in the question. In BS7 the value of $`k`$ is left open. The new part is the proof that $`k=1`$.

**Idea.** The covering gives a continuous $`k`$-th root of $`\varphi`$ on $`J^-_+`$. The abstract solenoid does not forbid this (Section 6). The position of $`J^-_+`$ in $`\mathbb C^2`$ does. Near $`K^-`$ there are closed curves on which $`\varphi`$ winds $`d^n`$ times in total, by the argument principle. A $`k`$-th root forces $`k\mid d^n`$.

## 1. Normal form and filtration

By the theorem of Friedland and Milnor, in the form used in BS6 Section 1, $`F`$ is conjugate by a polynomial automorphism $`g`$ to $`h=f_m\circ\dots\circ f_1`$ with

```math
f_j(x,y)=(y,\ p_j(y)-a_jx),\qquad p_j \text{ monic of degree } d_j\ge2,\quad a_j\ne0,\quad d=d_1\cdots d_m .
```

The conjugacy respects $`K^\pm`$, $`J^\pm`$, $`J`$, hyperbolicity on the compact set $`J`$ and the Jacobian determinant.

*The choice of $`\varphi`$ does not matter.* The function $`\varphi`$ is normalized for $`h`$ and carried to $`F`$ by $`g`$. Suppose $`\varphi_1,\varphi_2`$ are two continuous choices on $`J^-_+`$, holomorphic on leaves, with $`\varphi_i\circ F=\varphi_i^d`$ and $`\log|\varphi_i|=G^+`$. The quotient $`u=\varphi_1/\varphi_2`$ has modulus one and is holomorphic on leaves, so it is constant on each leaf. One leaf is dense, so $`u`$ is constant on $`J^-_+`$, and $`u=u^d`$. The two maps $`\Phi`$ then differ by multiplication with the constant sequence $`(u)_n`$, which is a homeomorphism of $`\Sigma_+`$. The covering degree is the same.

So let $`F=h`$. For $`R\gt 0`$ put

```math
V=\{|x|\le R,|y|\le R\},\quad V^-=\{|y|\ge R,|y|\ge|x|\},\quad V^+=\{|x|\ge R,|x|\ge|y|\}.
```

These three sets cover $`\mathbb C^2`$. Since $`d_j\ge 2`$, there is $`R_0\ge1`$ such that for all $`j`$ and all $`|t|\ge R_0`$

```math
|p_j(t)|\ge(3+2|a_j|)\,|t|, \tag{1}
```

```math
|p_j(t)/t^{d_j}-1|+|a_j|\,|t|^{1-d_j}\le \tfrac12 . \tag{2}
```

**Lemma 1.** Let $`R\ge R_0`$ and let $`f`$ be one of the $`f_j`$.

- (a) $`f(V^-)\subset V^-`$, and $`|\pi_yf(q)|\ge2|\pi_yq|`$ for $`q\in V^-`$.
- (b) $`f(V)\subset V\cup V^-`$.
- (c) $`f^{-1}(V^+)\subset V^+`$, and $`|\pi_xf^{-1}(q)|\ge2|\pi_xq|`$ for $`q\in V^+`$.
- (d) $`f^{-1}(V)\subset V\cup V^+`$.

All four hold for $`h`$ as well. Also $`K^-\cap V^+=\emptyset`$, $`K^+\cap V^-=\emptyset`$ and $`h^{-1}(K^-\cap V)\subset K^-\cap V`$.

*Proof.* Let $`q=(x,y)`$.

(a) Let $`f(q)=(y,y')`$. By (1) and $`|x|\le|y|`$ we get $`|y'|\ge(3+2|a|)|y|-|a||y|\ge2|y|`$. So $`|y'|\ge R`$ and $`|y'|\ge|y|`$, which means $`f(q)\in V^-`$.

(b) The first coordinate of $`f(q)`$ is $`y`$ with $`|y|\le R`$. If the second coordinate $`y'`$ has $`|y'|\le R`$, then $`f(q)\in V`$. Otherwise $`|y'|\gt R\ge|y|`$ and $`f(q)\in V^-`$.

(c) $`f^{-1}(x,y)=(x',x)`$ with $`x'=(p(x)-y)/a`$. By (1) and $`|y|\le|x|`$ we get $`|x'|\ge(2+2|a|)|x|/|a|\ge2|x|`$. So $`f^{-1}(q)\in V^+`$.

(d) The second coordinate of $`f^{-1}(q)`$ is $`x`$ with $`|x|\le R`$. If $`|x'|\le R`$ then $`f^{-1}(q)\in V`$. Otherwise $`|x'|\gt R\ge|x|`$ and $`f^{-1}(q)\in V^+`$.

The inclusions compose, so they hold for $`h`$, with growth factor at least $`2^m\ge2`$. A point of $`V^+`$ has an unbounded backward orbit by (c), and a point of $`V^-`$ has an unbounded forward orbit by (a). Finally $`h^{-1}(K^-\cap V)\subset K^-\cap(V\cup V^+)=K^-\cap V`$. ∎

**Lemma 2.** Let $`R\ge R_0`$. On $`V^-`$ one has $`\varphi=y\,e^{g}`$ with a bounded continuous function $`g:V^-\to\mathbb C`$, holomorphic in the interior. The bound $`C`$ of $`|g|`$ does not depend on $`R\ge R_0`$.

*Proof.* For $`q=(x,y)\in V^-`$ and $`f_j(q)=(y,y')`$ put $`u_j(q)=y'/y^{d_j}=p_j(y)/y^{d_j}-a_jx/y^{d_j}`$. By (2) and $`|x|\le|y|`$ we have $`|u_j-1|\le\frac12`$. So the principal logarithm $`\operatorname{Log}u_j`$ is continuous on $`V^-`$. It is bounded by $`\log 2`$, because for $`|v|\le\frac12`$ the power series gives $`|\operatorname{Log}(1+v)|\le\sum_{i\ge1}|v|^i/i=-\log(1-|v|)\le\log2`$. (The value $`\log 2`$ is reached at $`v=-\frac12`$. Only boundedness is used below.) Going through the factors of $`h`$, which keep $`V^-`$ invariant, gives $`\pi_y h=y^d e^{g_1}`$ with

```math
g_1=\sum_{j=1}^m d_{j+1}\cdots d_m\ \operatorname{Log}u_j\circ f_{j-1}\circ\dots\circ f_1 ,\qquad |g_1|\le m\,d\log2 .
```

Put $`g=\sum_{i\ge0}d^{-i-1}\,g_1\circ h^i`$. The series converges uniformly on $`V^-`$ and $`|g|\le C`$ with $`C=\frac{m\,d\log2}{d-1}`$. The partial sum up to $`i=n-1`$ satisfies $`\bigl(y\exp(\sum_{i\lt n}d^{-i-1}g_1\circ h^i)\bigr)^{d^n}=\pi_y h^n`$. So $`ye^g`$ is the limit of the roots $`(\pi_yh^n)^{1/d^n}`$ with the branch close to $`y`$. This is the definition of $`\varphi`$ near forward escape infinity in BS6 Section 1. ∎

*Agreement with the extension.* BS6 fixes, at the start of Section 2 after Theorem 2.1, a constant $`\rho_0`$ so large that the original function $`\varphi`$ is defined on $`J^-_+\cap\{G^+\ge\log\rho_0\}`$. The extension is built in the proof of BS6 Theorem 2.6. It starts from the original function on this set and is unique, so it equals the original function there. (BS6 Theorem 2.6 is stated for the closure $`\hat{\mathcal O}`$ of the orbit of one leaf in the complement of $`K^+`$, and BS6 Corollary 2.14 shows $`\hat{\mathcal O}=J^-_+`$.) By Lemma 2, $`G^+=\log|\varphi|\ge\log R-C`$ on $`\{|y|=R,|x|\le R\}`$. From now on $`R`$ is so large that $`\log R-C\gt \log\rho_0`$. Then $`\varphi=ye^g`$ at every point of $`J^-_+`$ with $`|y|=R`$, $`|x|\le R`$.

**Lemma 3.** $`K^-\setminus K^+=J^-\setminus K^+`$.

*Proof.* The set $`K^-`$ is closed and $`J^-=\partial K^-`$. So we must show $`\operatorname{int}K^-\subset K^+`$. Fix any $`R\ge R_0`$ and let $`A=K^-\cap V`$, a compact set. By Lemma 1, $`h^{-1}(A)\subset A`$. With $`\delta=\det Dh`$ we get $`\operatorname{vol}(A)\ge\operatorname{vol}(h^{-1}A)=|\delta|^{-2}\operatorname{vol}(A)`$ for the real four-dimensional volume.

If $`|\delta|\lt 1`$ then $`\operatorname{vol}(A)=0`$. If $`|\delta|=1`$ then $`\operatorname{vol}(A\setminus h^{-1}A)=0`$. The set $`h^{-i}A\setminus h^{-i-1}A`$ is the image of $`A\setminus h^{-1}A`$ under $`h^{-i}`$ and has volume zero too. So almost every point of $`A`$ lies in $`\bigcap_{n\ge0}h^{-n}A`$. Such a point $`q`$ has $`h^n(q)\in A\subset V`$ for all $`n\ge0`$ and belongs to $`K^+`$. In both cases $`\operatorname{vol}(A\setminus K^+)=0`$, for every $`R\ge R_0`$.

Suppose $`q\in\operatorname{int}K^-\setminus K^+`$. The set $`K^+=\{G^+=0\}`$ is closed because $`G^+`$ is continuous, so a neighbourhood $`U`$ of $`q`$ lies in $`K^-\setminus K^+`$. Choose $`R\ge R_0`$ so large that $`q`$ is an interior point of $`V`$. Then $`U\cap V`$ has positive volume and lies in $`A\setminus K^+`$, a contradiction. ∎

## 2. The k-th root of φ

**Lemma 4.** Let $`X`$ be a connected space and $`\Phi:X\to\Sigma_+`$ a covering map of finite degree $`k`$. Put $`\varphi=\Phi_0`$, the coordinate with index $`0`$. Then there is a continuous $`w:X\to\mathbb C\setminus\{0\}`$ with $`w^k=\varphi`$.

This lemma is known. We prove it again for completeness and do not claim it as new. For the compact solenoid it follows from Theorem 2 of Grigorian and Gumerov, On finite-sheeted covering mappings onto solenoids, arXiv math/0312288: every $`k`$-fold connected covering of a solenoid is equivalent to the coordinatewise $`k`$-th power map, and none exists if $`k`$ has a prime factor that occurs infinitely often in the defining sequence of primes. The exterior solenoid is the product of the compact solenoid with a line, so the same holds for it. In particular that theorem confirms $`\gcd(k,d)=1`$ for connected coverings.

BS7 Theorem 4.3(2a) contains the lemma for $`X=J^-_+`$, up to a constant factor: there is a homeomorphism $`\Psi:\Sigma_+\to J^-_+`$ with $`\Phi\circ\Psi=m_s\circ\Theta_k`$, where $`\Theta_k`$ is the coordinatewise $`k`$-th power and $`m_s`$ is multiplication by some $`s`$ in the unit solenoid. Then $`\varphi=s_0\,\bigl((\Psi^{-1})_0\bigr)^k`$. The following direct proof makes the present text independent of that part. It follows the same return map as BS7.

*Proof.* For $`t,\tau\in\mathbb R`$ define homeomorphisms of $`\Sigma_+`$ by

```math
(e_tz)_n=e^{itd^n}z_n,\qquad (m_\tau z)_n=|z_n|^{e^\tau-1}z_n .
```

They respect $`z_{n+1}=z_n^d`$, they are commuting flows, and they are jointly continuous. Homotopies lift uniquely through covering maps, from any space. So $`(x,t)\mapsto e_t\Phi(x)`$ and $`(x,\tau)\mapsto m_\tau\Phi(x)`$ lift to continuous maps $`X\times\mathbb R\to X`$ that start at the identity. By uniqueness of lifts these are commuting flows $`\tilde e_t`$, $`\tilde m_\tau`$ on $`X`$.

Let $`T=\{z\in\Sigma_+:z_0=e\}`$ with the number $`e=\exp(1)`$. It is compact, and the sets $`P=\{z\in T:z_{-n}=\zeta\}`$ with $`\zeta^{d^n}=e`$ are open and closed and form a basis of its topology. There are $`d^n`$ of them for each $`n`$, and we call them the level $`n`$ classes. Let $`\tilde T=\Phi^{-1}(T)`$. It is a $`k`$-fold cover of $`T`$, so it is compact. Let $`\chi=\tilde e_{2\pi}|_{\tilde T}`$. Since $`e_{2\pi}`$ fixes the coordinate $`z_0`$, $`\chi`$ is a homeomorphism of $`\tilde T`$. It covers $`z\mapsto e_{2\pi}z`$, which multiplies $`z_{-n}`$ by $`e^{2\pi i/d^n}`$ and so permutes the $`d^n`$ level $`n`$ classes in one cycle.

By compactness there is $`n_0`$ such that every class of level $`n_0`$ is evenly covered. So $`\tilde T`$ is a disjoint union of $`k\,d^{n_0}`$ open and closed sets, each mapped homeomorphically onto a class of level $`n_0`$. Call this partition $`\mathcal Q_{n_0}`$. For $`n\ge n_0`$ let $`\mathcal Q_n`$ be the partition into the sets $`Q\cap\Phi^{-1}(P)`$ with $`Q\in\mathcal Q_{n_0}`$, $`P`$ of level $`n`$ and $`P\subset\Phi(Q)`$. It has $`k\,d^n`$ members. The map that sends $`q\in\tilde T`$ to the member of $`\mathcal Q_{n_0}`$ that contains $`\chi(q)`$ is locally constant. By compactness it is constant on the members of $`\mathcal Q_n`$ for some $`n\ge n_0`$, which we fix. The level $`n`$ class of $`\Phi(\chi(q))`$ depends only on the level $`n`$ class of $`\Phi(q)`$. So $`\chi`$ maps each member of $`\mathcal Q_n`$ into one member of $`\mathcal Q_n`$. Since $`\chi`$ is onto and $`\mathcal Q_n`$ is finite, $`\chi`$ permutes the members of $`\mathcal Q_n`$.

*The permutation is a single cycle.* For $`x\in X`$ there is exactly one $`\tau`$ with $`|\Phi_0(\tilde m_{-\tau}x)|=e`$, and then a $`t`$, unique modulo $`2\pi`$, with $`q=\tilde e_{-t}\tilde m_{-\tau}x\in\tilde T`$. So $`x=\tilde m_\tau\tilde e_tq`$ with $`q`$ unique up to powers of $`\chi`$. The cycle of $`\chi`$ on $`\mathcal Q_n`$ that contains the class of $`q`$ depends only on $`x`$. Near a given point, $`\tau`$ and $`t`$ can be chosen continuously in $`x`$. Then $`q`$ is continuous in $`x`$ and its class is locally constant. So the cycle is a locally constant function of $`x\in X`$. It takes every cycle as a value, and $`X`$ is connected. So there is only one cycle. Its length is $`M=k\,d^n`$.

*The root.* Fix $`Q_*\in\mathcal Q_n`$. For $`q\in\tilde T`$ let $`i(q)\in\mathbb Z/M`$ be the number with $`q\in\chi^{i(q)}(Q_*)`$. For $`x=\tilde m_\tau\tilde e_tq`$ as above put

```math
\theta(x)=\exp\Bigl(\tfrac{i}{M}\bigl(t+2\pi\, i(q)\bigr)\Bigr).
```

Replacing $`(t,q)`$ by $`(t-2\pi,\chi q)`$ does not change the value, so $`\theta`$ is well defined, and it is continuous. We have $`\varphi(x)=|\varphi(x)|\,e^{it}`$ because $`\Phi_0(q)=e\gt 0`$. So $`\theta^M=\varphi/|\varphi|`$. The function $`w=|\varphi|^{1/k}\,\theta^{d^n}`$ is continuous and $`w^k=|\varphi|\,\theta^{M}=\varphi`$. ∎

$`J^-_+`$ is connected, because it is the closure in itself of one leaf, and a leaf is a disk (BS6 Theorem 2.1). So Lemma 4 applies to $`X=J^-_+`$ and gives a continuous

```math
w:J^-_+\to\mathbb C\setminus\{0\},\qquad w^k=\varphi . \tag{3}
```

## 3. Extending the root to a neighbourhood

Let $`B=\{|y|=R,\ |x|\le R\}`$, a compact solid torus in $`V\cap V^-`$. Let $`S=K^-\cap B`$. It is compact. Since $`B\subset V^-`$ is disjoint from $`K^+`$, Lemma 3 gives $`S\subset J^-_+`$. By Tietze's theorem $`w|_S`$ extends to a continuous $`W:B\to\mathbb C`$. Put

```math
N=\{q\in B:\ |W(q)^k/\varphi(q)-1|\lt 1\},\qquad \varphi=ye^g \text{ on } B .
```

$`N`$ is open in $`B`$. It contains $`S`$, because the expression inside is $`0`$ on $`S`$. And $`W\ne0`$ on $`N`$. On $`N`$ the function $`W^k/\varphi`$ takes values in the disk of radius $`1`$ around $`1`$, so along every closed curve in $`N`$ its winding number about $`0`$ is zero.

For $`n\ge0`$ let $`E_n=\{q\in V:\ h^{-j}(q)\in V\text{ for }0\le j\le n\}`$. These are compact decreasing sets. Their intersection is $`K^-\cap V`$: a point of the intersection has a bounded backward orbit, and for a point of $`K^-\cap V`$ the backward orbit stays in $`V`$ by Lemma 1. So the compact decreasing sets $`E_n\cap B`$ have intersection $`S\subset N`$. By compactness there is $`n`$ with

```math
E_n\cap B\subset N . \tag{4}
```

## 4. Curves in N on which φ winds d^n times in total

Let $`P_n(t)=\pi_yh^n(0,t)`$. This is a monic polynomial of degree $`d^n`$. Indeed, if $`(x(t),y(t))`$ are polynomials with $`\deg x\lt \deg y`$ and $`y`$ monic, then $`f_j`$ gives the pair $`y`$ and $`p_j(y)-a_jx`$, whose second entry is monic of degree $`d_j\deg y\gt \deg y`$. The start is $`(0,t)`$.

The polynomials $`P_n`$, $`n\ge1`$, have countably many critical values. We choose $`R`$ so that $`R\ne|c|`$ for each of these critical values $`c`$. This is possible together with all earlier conditions on $`R`$, which only ask that $`R`$ is large. The $`n`$ in (4) is chosen after $`R`$.

**Lemma 5.** If $`|P_n(t)|\le R`$, then $`h^i(0,t)\in V`$ for $`0\le i\le n`$. If $`|P_n(t)|=R`$, then $`h^n(0,t)\in E_n\cap B`$.

*Proof.* If $`|t|\gt R`$ then $`(0,t)\in V^-`$, and by Lemma 1 $`|P_n(t)|\ge|t|\gt R`$. So $`|t|\le R`$ and $`(0,t)\in V`$. Let $`i\lt n`$ and $`h^i(0,t)\in V`$. Then $`h^{i+1}(0,t)\in V\cup V^-`$. If it is not in $`V`$, it is in $`V^-`$ and its second coordinate has modulus greater than $`R`$, since in $`V^-`$ the second coordinate is the larger one. By Lemma 1 the moduli of the later second coordinates are not smaller, so $`|P_n(t)|\gt R`$, a contradiction. This proves the first part. If $`|P_n(t)|=R`$, then $`q=h^n(0,t)`$ is in $`V`$ with $`|\pi_yq|=R`$, so $`q\in B`$. Moreover $`h^{-j}(q)=h^{n-j}(0,t)\in V`$ for $`0\le j\le n`$. ∎

Let $`D=\{t:|P_n(t)|\lt R\}`$ with $`n`$ from (4). It is bounded and open. Since $`R`$ is not the modulus of a critical value, $`\partial D=\{|P_n|=R\}`$ is a finite union of disjoint smooth closed curves $`c_1,\dots,c_r`$, which we orient as the boundary of $`D`$. All $`d^n`$ zeros of $`P_n`$, counted with multiplicity, are in $`D`$. By the argument principle

```math
\sum_{l=1}^r\operatorname{wind}(P_n|_{c_l})=d^n . \tag{5}
```

## 5. End of the proof

Let $`\gamma_l=h^n(0,c_l)`$. By Lemma 5 and (4) it is a closed curve in $`N`$. On it $`\varphi=ye^g`$ with $`g`$ continuous, so $`\operatorname{wind}(\varphi|_{\gamma_l})=\operatorname{wind}(y|_{\gamma_l})=\operatorname{wind}(P_n|_{c_l})`$. By Section 3 also $`\operatorname{wind}(\varphi|_{\gamma_l})=k\operatorname{wind}(W|_{\gamma_l})`$. Summing over $`l`$ and using (5),

```math
d^n=k\sum_{l=1}^r\operatorname{wind}(W|_{\gamma_l}) .
```

The sum on the right is an integer, so $`k`$ divides $`d^n`$. By BS7 Theorem 4.3(1), $`\gcd(k,d)=1`$. So $`k=1`$.

A covering map of degree one is a bijective local homeomorphism, so $`\Phi`$ is a homeomorphism. The relation $`\Phi\circ F=\sigma\circ\Phi`$ with the shift $`\sigma`$ holds by definition. ∎

**Corollary.** In BS7 Theorem 4.3 one can take $`\Psi=\Phi^{-1}`$. If $`F`$ and $`G`$ are two maps as in the Theorem with the same $`d`$, then $`\Phi_G^{-1}\circ\Phi_F`$ is a conjugacy from $`F`$ on $`J^-_F\setminus K^+_F`$ to $`G`$ on $`J^-_G\setminus K^+_G`$ that respects the Böttcher coordinates. It is the only conjugacy with this property, because $`\Phi_G`$ is injective.

## 6. Remarks

**The embedding is needed.** For every $`k`$ prime to $`d`$, the map $`\Theta_k:\Sigma_+\to\Sigma_+`$, $`(z_n)\mapsto(z_n^k)`$, is a covering of degree $`k`$ with connected total space that commutes with the shift. The function $`\Theta_k(z)_0=z_0^k`$ has the continuous $`k`$-th root $`z_0`$. So no argument that uses only the abstract space and the shift can give $`k=1`$. The proof above uses that $`J^-_+`$ is part of the decreasing intersection of the sets $`E_n`$ in $`\mathbb C^2`$.

**Where the hypotheses enter.** Hyperbolicity, connectedness and $`|\det DF|\le1`$ are used through BS6 and BS7 (existence of $`\Phi`$ on all of $`J^-_+`$, finite covering, $`\gcd(k,d)=1`$, dense leaves). The bound on the determinant is also used in Lemma 3. Sections 1, 3, 4 and 5 use nothing else.

**What the program tests.** `verify.py` tests the ingredients on instances. It is not part of the proof. For claim 5 it follows the curve $`\{\varphi=\rho e^{i\vartheta}\}`$ in the unstable leaf of a saddle point $`p_0`$ from a point $`p`$ and prints $`|\chi^{2^n}(p)-p|`$, where $`\chi`$ is the first return $`\vartheta\mapsto\vartheta+2\pi`$. The points $`\chi^{d^n}(p)`$ and $`p`$ have the same coordinates $`z_{-j}`$ for $`0\le j\le n`$. If $`\Phi`$ is a homeomorphism the distance tends to $`0`$. Suppose $`k\gt 1`$ and fix a partition $`\mathcal Q_N`$ as in Lemma 4, which $`\chi`$ permutes in one cycle of length $`kd^N`$. Since $`k\nmid d^{n-N}`$ for $`n\ge N`$, the map $`\chi^{d^n}`$ sends every member of $`\mathcal Q_N`$ to a different member. The members are compact and disjoint, so the distance does not tend to $`0`$. The hyperbolicity of the five test maps was not certified. Their Jacobian determinants have modulus at most $`0.3`$. They may lie in the parameter component treated by Mummert, so this test does not probe the new part of the theorem.
