# Sums of lowest eigenvalues of (id x Phi)(psi psi*) for positive trace-preserving maps

## 0. Setting and results

Let $`m,n\ge 2`$. Let $`\Phi:M_m\to M_n`$ be linear, positive and trace preserving. Let $`\psi\in C^m\otimes C^m`$ be a unit vector with Schmidt coefficients $`s_1\ge\dots\ge s_m\ge0`$. Put $`W=(\mathrm{id}\otimes\Phi)(\psi\psi^*)`$ with eigenvalues $`w_1\le w_2\le\dots\le w_{mn}`$. Let $`K=m(m-1)/2`$, and let $`R_k(s)`$ be the sum of the k largest of the numbers $`s_is_j`$, $`i\lt j`$. For the transposition, the negative eigenvalues of W are the numbers $`-s_is_j`$, so $`w_1+\dots+w_k=-R_k(s)`$ for $`k\le K`$.

**Question (P).** Is $`w_1+\dots+w_k\ge-R_k(s)`$ for all m, n, k, $`\Phi`$ and $`\psi`$?

A map is *decomposable* if it is a sum of a completely positive map and a completely positive map composed with the transposition.

**Definition (contractive type).** Let $`C_{ij}=\Phi(E_{ij})`$ and $`C=\sum E_{ij}\otimes C_{ij}`$ be the Choi matrix of $`\Phi`$ (Section 1). We say that $`\Phi`$ is *of contractive type* if $`C=C'+Q`$ with $`Q\ge0`$, C' block positive and $`C'\le(\mathrm{Tr}_BC')\otimes1`$.

**Theorem E.** Let $`m\ge3`$ and let $`\Phi`$ be positive, trace preserving and of contractive type. Then $`w_1+\dots+w_k\ge-R_k(s)`$ for every $`k\in\{1,2,K-2,K-1,K\}`$ with $`k\le mn`$. For m = 4 these are all k except k = 3. The transposition gives equality for every s. The following maps are of contractive type:

1. every decomposable map,
2. every trace-preserving map $`X\mapsto\Phi_0(AXA^*)`$ (A any matrix of fitting size), where $`\Phi_0:M_3\to M_3`$ is a positive generalized Choi map $`\Phi_0(X)_{ii}=\frac12(aX_{ii}+bX_{i+1,i+1}+cX_{i+2,i+2})`$, $`\Phi_0(X)_{ij}=-\frac12X_{ij}`$ for $`i\ne j`$, with $`a+b+c=2`$, $`0\le a\le1`$, $`b,c\ge0`$ (indices mod 3),
3. every trace-preserving map $`X\mapsto\Phi_0(AXA^*)`$, where $`\Phi_0=\frac1{q-1}\gamma_{q,l}`$ on $`M_q`$, $`q\ge3`$, $`1\le l\le q-2`$, *is positive*, with the maps $`\gamma_{q,l}(X)=(q-l)\epsilon(X)+\sum_{i=1}^l\epsilon(\sigma^iX\sigma^{i*})-X`$ ($`\epsilon`$ is the diagonal part, $`\sigma`$ the cyclic shift). For l = 1 and every $`q\ge3`$ positivity is Theorem 1 of K. Tanahashi and J. Tomiyama, Canad. Math. Bull. 31 (1988) 308-317. For l > 1 positivity is a hypothesis here (that paper introduces these maps and says that their positivity was not established there),
4. every trace-preserving map $`X\mapsto\Phi_0(AXA^*)`$, where $`\Phi_0(X)=\frac1{q-2}(\mathrm{Tr}X\,1-X-UX^TU^*)`$ is a Breuer-Hall map on $`M_q`$, q even, $`q\ge4`$, U unitary with $`U^T=-U`$.

Sums of such maps with a trace-preserving sum are also of contractive type, because the condition $`C'\le(\mathrm{Tr}_BC')\otimes1`$ is additive.

The class contains maps that are not decomposable, for example the Choi map (a,b,c) = (1,1,0) (Section 7). It does not contain all positive trace-preserving maps:

**Proposition I (the class is proper).** Let $`\Phi_0`$ be the Choi map (a,b,c) = (1,1,0), $`B=\mathrm{diag}(1,2,4)`$ and $`A=\mathrm{diag}(\sqrt{2/17},\sqrt{2/5},\sqrt{1/10})`$. The map $`\Phi(X)=B\,\Phi_0(AXA)\,B`$ is positive and trace preserving, but not of contractive type.

**Theorem G (all k).** Let $`m\ge2`$, let $`\Phi`$ be positive, trace preserving and of contractive type, let $`s_1\gt 0`$ and $`u_i=s_i/s_1`$. For every $`k\le mn`$ and every $`0\lt t\lt 1`$

```math
w_1+\dots+w_k\ \ge\ -s_1^2\Big[kt+\frac1{1-t}\sum_{i\lt j}(u_i-t)_+(u_j-t)_+\Big].
```

**Corollary H (k = 3 up to a small term).** Let $`m\ge4`$ and let $`\Phi`$ be as in Theorem G. If $`s_4\gt 0`$ put $`\sigma=\min(s_1,s_2s_3/s_4)`$ and

```math
E(s)=\frac{s_4(\sigma-s_2)(\sigma-s_3)}{\sigma-s_4}\quad(\text{and }E(s)=0\text{ if }\sigma=s_4).
```

If $`s_4=0`$ put E(s) = 0. Then $`w_1+w_2+w_3\ge-R_3(s)-E(s)`$. Moreover

- $`0\le E(s)\le\frac{5\sqrt5-11}2\,\sigma^2\le0.0902\,s_1^2`$, and E(s) = 0 if $`s_1=s_2`$, $`s_3=s_4`$ or $`s_4=0`$,
- $`R_3(s)+E(s)\le s_1^2+\dots+s_m^2=1`$. So $`w_1+w_2+w_3\ge-1`$ for every s, and Corollary H is never weaker than the known bound -1 for decomposable maps (arXiv:2508.11308, Theorem 10 (ix), see Section 9).

**Theorem A.** Let $`m\ge3`$, $`K-1\le mn`$, and let $`\Phi`$ be decomposable. Then $`w_1+\dots+w_{K-1}\ge-R_{K-1}(s)`$. Equality holds for the transposition, for every s.

(Theorem A is a special case of Theorem E. Sections 4 and 5, with Lemma 7, give a second proof of it, by one operator inequality for all projectors at once. No other result here uses Lemma 7 or Theorem A, so a reader who is interested only in the results can skip Section 4 and the proof of Theorem A.)

**Theorem B.** Let $`m\ge3`$, $`K-1\le mn`$, and let $`\Phi`$ be any positive trace-preserving map. If $`s_{m-1}\gt 0`$ put $`b=s_m/s_{m-1}`$ and $`\delta(b)=\frac b2(\sqrt{b^2+8}-b-2)`$. Then

```math
w_1+\dots+w_{K-1}\ \ge\ -R_{K-1}(s)-(m-2)\,s_{m-1}^2\,\delta(b).
```

Here $`0\le\delta(b)\le0.0934`$ on $`[0,1]`$, and $`\delta(0)=\delta(1)=0`$. If $`s_{m-1}=0`$ the bound holds without the last term.

**Corollary C.** For m = 3 and every n, (P) holds for all k = 1, 2, 3 and every $`\Phi`$ of contractive type, in particular for every decomposable $`\Phi`$. For m = 3 and n = 2 it holds for every positive trace-preserving $`\Phi`$.

**Corollary D (states).** Let $`\rho`$ be a state on $`C^m\otimes C^n`$ and let $`s_1^2\ge\dots\ge s_m^2`$ be the eigenvalues of $`\mathrm{Tr}_B\rho`$. Then for k = 1, 2, K-2, K-1, K with $`1\le k\le mn`$ the k lowest eigenvalues of the partial transpose $`\rho^\Gamma`$ sum to at least $`-R_k(s)`$. In particular the two lowest eigenvalues sum to at least $`-s_1(s_2+s_3)`$ for all $`m\ge3`$ and n. For m = 3 these values are all k. For m = 3, n = 2 the negativity (minus the sum of the negative eigenvalues of $`\rho^\Gamma`$) is at most $`s_1(s_2+s_3)`$.

**Proposition F (reduction for m = 3 and all positive maps).** Let $`m=3`$, let C be block positive on $`C^3\otimes C^n`$ with $`\mathrm{Tr}_BC=1`$, and suppose that in the eigenbasis $`e_1,e_2,e_3`$ of S

```math
|\langle u|C|e_3\otimes f\rangle|^2\le\big(1+\langle u|C|u\rangle\big)\big(2+\langle w|C|w\rangle\big)\qquad(E1)
```

for all orthonormal u, w in $`\mathrm{span}(e_1,e_2)\otimes C^n`$ and all unit vectors f in $`C^n`$. Then $`w_1+w_2\ge-s_1(s_2+s_3)`$. So (P) for m = 3 and all positive maps follows if (E1) holds for all block-positive C. We do not prove (E1) in general.

What is *not* proved: (P) with the exact constant for $`2\lt k\lt K-2`$ when $`m\ge4`$ (also for decomposable maps), and (P) with the exact constant for $`1\lt k\lt K`$ and positive maps that are not of contractive type.

The cases k = 1 and k = K (Propositions 4 and 5) hold for all positive maps. They are included for completeness. Section 9 says where they come from. They are not claimed as the new part.

## 1. Notation

By the Schmidt decomposition and local unitaries we may take $`\psi=\sum_is_ie_i\otimes e_i`$. A unitary on the first factor does not change the eigenvalues of W, and a unitary on the second one is absorbed in $`\Phi`$, which stays positive, trace preserving and decomposable if it was. Put $`C_{ij}=\Phi(E_{ij})\in M_n`$ and $`C=\sum_{ij}E_{ij}\otimes C_{ij}`$. With $`S=\mathrm{diag}(s_1,\dots,s_m)`$,

```math
W=(S\otimes1)\,C\,(S\otimes1),\qquad W_{ij}=s_is_jC_{ij}.
```

Positivity of $`\Phi`$ means that C is *block positive*: $`\langle x\otimes y|C|x\otimes y\rangle\ge0`$ for all x, y. (The value is $`\langle y|\Phi(\bar x\bar x^*)|y\rangle`$.) Equivalently, for every $`y\in C^n`$ the m x m matrix $`C(y)=(\langle y|C_{ij}|y\rangle)_{ij}`$ is positive semidefinite. Put $`\tau=\mathrm{Tr}_BC=(\mathrm{Tr}\,C_{ij})_{ij}`$. Trace preservation means $`\tau=1`$.

For $`k\le mn`$ and any real vector $`s`$ with nonnegative entries (normalised or not, ordered or not) let

```math
F_k(s)=\max\{-\mathrm{Tr}\,PW:\ P\text{ an orthogonal projector of rank }k\}=-(w_1+\dots+w_k).
```

For such a P write $`P=\sum E_{ij}\otimes P_{ij}`$. Then $`\mathrm{Tr}\,PW=\sum_{ij}s_is_j\mathrm{Tr}\,P_{ji}C_{ij}`$. For $`i\ne j`$ put

```math
x_{ij}=-2\,\mathrm{Re}\,\mathrm{Tr}\,P_{ji}C_{ij},\qquad M_{ii}=\mathrm{Tr}\,P_{ii}C_{ii}.
```

Then $`x_{ij}=x_{ji}`$ (because $`C_{ji}=C_{ij}^*`$ and $`P_{ij}=P_{ji}^*`$), $`M_{ii}\ge0`$, and

```math
-\mathrm{Tr}\,PW=\sum_{i\lt j}s_is_jx_{ij}-\sum_is_i^2M_{ii}.\qquad(1)
```

## 2. Four lemmas on block-positive operators

**Lemma 1 (block bound).** Let C be block positive. Then $`\|C_{ij}\|_1\le\sqrt{\tau_{ii}\tau_{jj}}`$. If $`\tau_{ii}=\tau_{jj}=1`$ and P is a projector, then $`x_{ij}\le1`$ for $`i\ne j`$.

*Proof.* There is a unitary U with $`C_{ij}=U|C_{ij}|`$ (polar decomposition in finite dimension). Let $`g_1,\dots,g_n`$ be an orthonormal eigenbasis of U, $`Ug_l=u_lg_l`$ with $`|u_l|=1`$. Then $`\langle g_l|C_{ij}|g_l\rangle=\langle U^*g_l||C_{ij}|g_l\rangle=u_l\langle g_l||C_{ij}||g_l\rangle`$. So $`\|C_{ij}\|_1=\sum_l|\langle g_l|C_{ij}|g_l\rangle|`$. Since $`C(g_l)\ge0`$, each term is at most $`\sqrt{\langle g_l|C_{ii}|g_l\rangle\langle g_l|C_{jj}|g_l\rangle}`$. The Cauchy-Schwarz inequality gives the first claim. For the second, let $`i\neq j`$ and let x, y be unit vectors of $`C^n`$. The compression of P to the span of the orthonormal vectors $`e_i\otimes x`$, $`e_j\otimes y`$ is a 2 x 2 matrix with eigenvalues in [0,1]. The modulus of its off-diagonal entry is at most half the difference of its eigenvalues, so at most 1/2. Hence $`\|P_{ij}\|\le1/2`$ and $`x_{ij}\le2\|P_{ji}\|\,\|C_{ij}\|_1\le1`$. QED

**Lemma 2 (separable operator).** Let $`e_1,\dots,e_m`$ be an orthonormal basis of $`C^m`$, $`y_1,\dots,y_m\in C^n`$, $`y=\sum_ie_i\otimes y_i`$, and $`\beta_1,\dots,\beta_m\gt 0`$. Then for every block-positive C

```math
\langle y|C|y\rangle+\sum_{i\ne j}\frac{\beta_i}{\beta_j}\langle e_i\otimes y_j|C|e_i\otimes y_j\rangle\ge0.
```

*Proof.* For $`\theta\in[0,2\pi]^m`$ let $`x_\theta=\sum_ie^{i\theta_i}\sqrt{\beta_i}\,e_i`$ and $`u_\theta=\sum_je^{-i\theta_j}\beta_j^{-1/2}y_j`$. Then $`\langle x_\theta\otimes u_\theta|C|x_\theta\otimes u_\theta\rangle\ge0`$ for all $`\theta`$. Average over $`\theta`$ with the uniform measure. The operator $`x_\theta x_\theta^*\otimes u_\theta u_\theta^*`$ is the sum over i, p, j, q of $`e_ie_p^*\otimes y_jy_q^*`$ times $`\sqrt{\beta_i\beta_p/(\beta_j\beta_q)}\,e^{i(\theta_i-\theta_p-\theta_j+\theta_q)}`$. The average of the exponential is 1 if $`(i=p,\ j=q)`$ or $`(i=j,\ p=q)`$ and 0 otherwise. The terms with $`i=p`$, $`j=q`$ and $`i\ne j`$ give the sum in the claim. The terms with $`i=j`$, $`p=q`$ give $`yy^*`$. The index sets overlap only in $`i=p=j=q`$, and these terms are counted once, in $`yy^*`$. QED

**Lemma 3.** If C is block positive then $`C+\tau\otimes1\ge0`$.

*Proof.* Lemma 2 with the two tensor factors exchanged and all weights 1 says the following. Let $`g_1,\dots,g_n`$ be an orthonormal basis of $`C^n`$ and $`\varphi=\sum_lx_l\otimes g_l`$ any vector. Then $`\langle\varphi|C|\varphi\rangle+\sum_{k\ne l}\langle x_l\otimes g_k|C|x_l\otimes g_k\rangle\ge0`$. Add the nonnegative terms with k = l. Since $`\sum_k\langle x_l\otimes g_k|C|x_l\otimes g_k\rangle=\langle x_l|\tau|x_l\rangle`$, the result is $`\langle\varphi|C|\varphi\rangle+\langle\varphi|\tau\otimes1|\varphi\rangle\ge0`$. QED

(Lemma 3 is Corollary 1 of arXiv:2505.15615.)

**Proposition 4 (k = K).** Let $`K\le mn`$, let C be block positive with $`\tau=1`$, and let $`s\geq 0`$. Then $`F_K(s)\le\sum_{i\lt j}s_is_j`$. More generally, $`-\mathrm{Tr}\,PW\le\sum_{i\lt j}s_is_j`$ for every projector P of any rank.

*Proof.* Use (1), $`M_{ii}\ge0`$ and $`x_{ij}\le1`$. QED

**Proposition 5 (k = 1).** Let C be block positive with $`\tau=1`$ and $`s_1\ge\dots\ge s_m\ge0`$. Then $`w_1\ge-s_1s_2`$.

*Proof.* Both sides are continuous in s, so assume $`s_m\gt 0`$. Let $`\psi_0`$ be a unit eigenvector of W for $`w_1`$, $`\varphi=(S\otimes1)\psi_0`$, so $`w_1=\langle\varphi|C|\varphi\rangle`$. Let $`\varphi=\sum_i\sigma_i\,\varepsilon_i\otimes f_i`$ with an orthonormal basis $`\varepsilon_i`$ of $`C^m`$, unit vectors $`f_i`$, orthonormal for the indices with $`\sigma_i\gt 0`$, and $`\sigma_1\ge\dots\ge\sigma_m\ge0`$. Put $`g_i=\sigma_i^2`$ and $`r=g_2+\dots+g_m`$. The reduced operator $`G=\sum g_i\varepsilon_i\varepsilon_i^*`$ of $`\varphi`$ equals $`S\varrho S`$ with a density matrix $`\varrho`$. So with $`T=S^{-2}`$ and $`T_{ii}=\langle\varepsilon_i|T|\varepsilon_i\rangle`$ we have $`1=\mathrm{Tr}\,\varrho=\mathrm{Tr}\,TG=\sum_ig_iT_{ii}`$.

*Step 1.* Put $`c_{ij}=\langle\varepsilon_i\otimes f_j|C|\varepsilon_i\otimes f_j\rangle\ge0`$. Lemma 2 in the basis $`\varepsilon_i`$ with $`y_i=\sigma_if_i`$ gives $`-w_1\le\sum_{i\ne j}(\beta_i/\beta_j)g_jc_{ij}`$, where only j with $`g_j\gt 0`$ contribute. Since $`\tau=1`$ and the $`f_j`$ with $`g_j\gt 0`$ are orthonormal, $`\sum_{j:g_j\gt 0}c_{ij}\le1`$ for each i. Let $`0\lt a\le1`$. Choose $`\beta_1=g_1a`$, $`\beta_i=g_i`$ for $`i\ge2`$ with $`g_i\gt 0`$, and $`\beta_i=\epsilon`$ if $`g_i=0`$. For i = 1 the coefficient $`(\beta_i/\beta_j)g_j`$ is $`g_1a`$. For $`i\ge2`$ it is at most $`g_i/a`$ if $`g_i\gt 0`$ and at most $`\epsilon/a`$ if $`g_i=0`$. With $`\epsilon\to0`$ we get $`-w_1\le g_1a+r/a`$. If $`g_1\ge r\gt 0`$ take $`a=\sqrt{r/g_1}`$, which gives $`-w_1\le2\sqrt{g_1r}`$. If $`r=0`$ let $`a\to0`$, which gives $`-w_1\le0`$. If $`g_1\lt r`$ take a = 1, which gives $`-w_1\le\mathrm{Tr}\,G`$.

*Step 2.* For orthonormal u, v the compression of T to their span has determinant at most $`\langle u|T|u\rangle\langle v|T|v\rangle`$. By Cauchy interlacing its two eigenvalues are at least the two smallest eigenvalues of T, which are $`s_1^{-2}`$ and $`s_2^{-2}`$. So $`T_{ii}T_{jj}\ge(s_1s_2)^{-2}`$ for $`i\ne j`$.

*Step 3.* If $`g_1\ge r`$, let $`q=\min_{i\ge2}T_{ii}`$. Then $`1\ge g_1T_{11}+rq\ge2\sqrt{g_1rT_{11}q}\ge2\sqrt{g_1r}/(s_1s_2)`$. So $`-w_1\le s_1s_2`$. If $`g_1\lt r`$, every $`g_i`$ is at most half of $`L=\mathrm{Tr}\,G`$. Then there are numbers $`h_{ij}=h_{ji}\ge0`$ with $`h_{ii}=0`$ and $`\sum_jh_{ij}=g_i`$. To see this, cut a circle of length L into consecutive half-open arcs $`I_i`$ of lengths $`g_i`$, let $`\rho`$ be the rotation by L/2, and let $`h_{ij}`$ be the length of $`I_i\cap\rho(I_j)`$. The map $`\rho`$ is its own inverse, so $`h_{ij}=h_{ji}`$. An arc of length at most L/2 meets its image in length 0, so $`h_{ii}=0`$. The images $`\rho(I_j)`$ cover the circle, so $`\sum_jh_{ij}=g_i`$. Now $`1=\sum_ig_iT_{ii}=\sum_{i\lt j}h_{ij}(T_{ii}+T_{jj})\ge\sum_{i\lt j}2h_{ij}/(s_1s_2)=L/(s_1s_2)`$. So $`-w_1\le L\le s_1s_2`$. QED

## 3. Reduction to s = (1,...,1,b)

For a set E of pairs $`i\lt j`$ put $`R_E(s)=\sum_{(i,j)\in E}s_is_j`$.

**Lemma 6.** Let C be block positive with $`\tau=1`$, let $`k\le mn`$, and let i be an index such that E contains every pair that contains i. Let $`s,s'`$ be nonnegative vectors that agree except in the i-th entry, with $`s_i\ge s_i'`$. Then $`F_k(s)-R_E(s)\le F_k(s')-R_E(s')`$.

*Proof.* Let P be a projector of rank k with $`F_k(s)=-\mathrm{Tr}\,PW(s)`$. By definition $`F_k(s')\ge-\mathrm{Tr}\,PW(s')`$. By (1) for the same P,

```math
F_k(s)-F_k(s')\le(s_i-s_i')\sum_{j\ne i}s_jx_{ij}-(s_i^2-s_i'^2)M_{ii}\le(s_i-s_i')\sum_{j\ne i}s_j,
```

because $`x_{ij}\le1`$ (Lemma 1), $`s_j\ge0`$ and $`M_{ii}\ge0`$. The right side is $`R_E(s)-R_E(s')`$. QED

Now let $`m\ge3`$ and k = K-1. Let E be the set of all pairs except (m-1,m). If $`s_1\ge\dots\ge s_m`$, the product $`s_{m-1}s_m`$ is a smallest one, so $`R_{K-1}(s)=R_E(s)`$. Each of the indices 1,...,m-2 lies in no missing pair. Lemma 6, applied to i = 1,...,m-2 one after the other, lowers $`s_1,\dots,s_{m-2}`$ to the value $`s_{m-1}`$. If $`s_{m-1}\gt 0`$, the final vector is $`s_{m-1}(1,\dots,1,b)`$ with $`b=s_m/s_{m-1}\in[0,1]`$. Both $`F_k`$ and $`R_E`$ are homogeneous of degree 2 in s. Therefore

```math
F_{K-1}(s)-R_{K-1}(s)\le s_{m-1}^2\big[F_{K-1}(1,\dots,1,b)-R_E(1,\dots,1,b)\big].\qquad(2)
```

With $`N_0=\binom{m-1}2`$ we have $`R_E(1,\dots,1,b)=N_0+(m-2)b`$ and $`K-1=N_0+m-2`$.

If $`s_{m-1}=0`$ then $`s_{m-1}s_m=0`$ and $`R_{K-1}(s)=\sum_{i\lt j}s_is_j`$. Proposition 4 (for projectors of rank K-1) gives $`F_{K-1}(s)\le R_{K-1}(s)`$. This settles both theorems for $`s_{m-1}=0`$.

## 4. The operator inequality for one completely co-positive piece

**Lemma 7.** Let $`m\geq 3`$, $`b_1,\dots,b_m\in C^n`$, $`C_{ij}=b_jb_i^*`$, $`\tau_{ij}=\langle b_i|b_j\rangle=\mathrm{Tr}\,C_{ij}`$, $`0\le b\le1`$, $`S=\mathrm{diag}(1,\dots,1,b)`$ and $`W=(S\otimes1)C(S\otimes1)`$. Then there is $`A\ge0`$ on $`C^m\otimes C^n`$ with

```math
W+b\,\tau\otimes1+(1-b)A\ge0,\qquad\mathrm{Tr}\,A\le\frac{m-2}2\sum_{i\lt m}\|b_i\|^2 .
```

*Proof.* If b = 0, the proof below also works with the obvious reading (all terms with b vanish). Let $`\varphi=\sum_ie_i\otimes y_i`$, let F be the swap on $`C^n\otimes C^n`$, and let $`S_+=(1+F)/2`$, $`S_-=(1-F)/2`$ be the projectors on symmetric and antisymmetric tensors. Put

```math
\zeta=\sum_{i\lt m}y_i\otimes b_i,\qquad z=y_m\otimes b_m .
```

*The quadratic form.* We have $`\langle\varphi|W|\varphi\rangle=\sum_{ij}s_is_j\langle y_i|b_j\rangle\langle b_i|y_j\rangle=\langle\zeta+bz|F|\zeta+bz\rangle=2\|S_+(\zeta+bz)\|^2-\|\zeta+bz\|^2`$, and $`\langle\varphi|\tau\otimes1|\varphi\rangle=\sum_{ij}\langle b_i|b_j\rangle\langle y_i|y_j\rangle=\|\zeta+z\|^2`$. The cross terms $`\mp2b\,\mathrm{Re}\langle\zeta|z\rangle`$ cancel in the next line, so

```math
\langle\varphi|W+b\,\tau\otimes1|\varphi\rangle=2\|S_+(\zeta+bz)\|^2-(1-b)\|\zeta\|^2+b(1-b)\|z\|^2.\qquad(3)
```

*Choice of A.* Let $`\mathcal E=\mathrm{span}(b_1,\dots,b_{m-1})`$, $`e=\dim\mathcal E\le m-1`$, and let $`\Pi`$ be the projector on $`\mathcal E`$. Define A by $`\langle\varphi|A|\varphi\rangle=\|S_-(\Pi\otimes\Pi)\zeta\|^2`$. This is a nonnegative quadratic form in $`\varphi`$. Since $`b_i\in\mathcal E`$ for $`i\lt m`$, $`(\Pi\otimes\Pi)\zeta=\sum_{i\lt m}\Pi y_i\otimes b_i`$. Take an orthonormal basis $`f_1,\dots,f_n`$ of $`C^n`$ whose first e members span $`\mathcal E`$. Then

```math
\mathrm{Tr}\,A=\sum_{i\lt m}\sum_{l\le e}\|S_-(f_l\otimes b_i)\|^2=\sum_{i\lt m}\sum_{l\le e}\tfrac12\big(\|b_i\|^2-|\langle f_l|b_i\rangle|^2\big)=\frac{e-1}2\sum_{i\lt m}\|b_i\|^2
```

if $`e\ge1`$, and Tr A = 0 if e = 0. This gives the bound on Tr A.

*Decomposition.* Write $`y_m=u+u'`$ and $`b_m=c+c'`$ with $`u,c\in\mathcal E`$ and $`u',c'\perp\mathcal E`$. Write $`\zeta=\zeta_0+\zeta_1`$ with $`\zeta_0=(\Pi\otimes\Pi)\zeta\in\mathcal E\otimes\mathcal E`$ and $`\zeta_1\in\mathcal E^\perp\otimes\mathcal E`$. Let

```math
x=S_+\zeta_0,\quad\omega=S_+(u\otimes c),\quad\omega_1=u'\otimes c+c'\otimes u .
```

Then $`\|\zeta\|^2-\langle\varphi|A|\varphi\rangle=\|x\|^2+\|\zeta_1\|^2`$. The vector $`\zeta+bz`$ has the components $`\zeta_0+b\,u\otimes c`$ in $`\mathcal E\otimes\mathcal E`$, $`p=\zeta_1+b\,u'\otimes c`$ in $`\mathcal E^\perp\otimes\mathcal E`$, $`q=b\,u\otimes c'`$ in $`\mathcal E\otimes\mathcal E^\perp`$, and $`b\,u'\otimes c'`$ in $`\mathcal E^\perp\otimes\mathcal E^\perp`$. The projector $`S_+`$ maps the first space, the sum of the two middle ones, and the last one into themselves. For the middle part, $`S_+(p+q)=\frac12\big((p+Fq)+F(p+Fq)\big)`$ with $`p+Fq\in\mathcal E^\perp\otimes\mathcal E`$, so $`2\|S_+(p+q)\|^2=\|p+Fq\|^2=\|\zeta_1+b\omega_1\|^2`$. Also $`2\|S_+(u'\otimes c')\|^2=\|u'\|^2\|c'\|^2+|\langle u'|c'\rangle|^2`$. By (3) the quantity $`Q=\langle\varphi|W+b\tau\otimes1+(1-b)A|\varphi\rangle`$ is

```math
Q=\big[2\|x+b\omega\|^2-(1-b)\|x\|^2\big]+\big[\|\zeta_1+b\omega_1\|^2-(1-b)\|\zeta_1\|^2\big]+b^2\big(\|u'\|^2\|c'\|^2+|\langle u'|c'\rangle|^2\big)+b(1-b)\|y_m\|^2\|b_m\|^2.
```

*Two elementary bounds.* For all vectors,

```math
2\|x+b\omega\|^2-(1-b)\|x\|^2=(1+b)\Big\|x+\tfrac{2b}{1+b}\omega\Big\|^2-\tfrac{2b^2(1-b)}{1+b}\|\omega\|^2\ge-\tfrac{2b^2(1-b)}{1+b}\|\omega\|^2,
```

```math
\|\zeta_1+b\omega_1\|^2-(1-b)\|\zeta_1\|^2=b\|\zeta_1+\omega_1\|^2-b(1-b)\|\omega_1\|^2\ge-b(1-b)\|\omega_1\|^2.
```

*End.* Put $`U=\|u\|^2`$, $`U'=\|u'\|^2`$, $`V=\|c\|^2`$, $`V'=\|c'\|^2`$, $`\delta=|\langle u|c\rangle|`$, $`\varepsilon=|\langle u'|c'\rangle|`$. Then $`\|\omega\|^2=\frac12(UV+\delta^2)`$ and $`\|\omega_1\|^2\le U'V+UV'+2\delta\varepsilon`$ (the cross term is $`2\mathrm{Re}\langle u'|c'\rangle\langle c|u\rangle`$). Hence

```math
Q\ge-\tfrac{b^2(1-b)}{1+b}(UV+\delta^2)-b(1-b)(U'V+UV'+2\delta\varepsilon)+b^2(U'V'+\varepsilon^2)+b(1-b)(U+U')(V+V').
```

Expanding the right side gives

```math
\tfrac{b(1-b)}{1+b}(UV-\delta^2)+b(U'V'-\varepsilon^2)+\tfrac b{1+b}\big((1-b)\delta-(1+b)\varepsilon\big)^2 .
```

(This is a polynomial identity after multiplication by 1+b. The checker verifies it symbolically.) The first two terms are nonnegative by the Cauchy-Schwarz inequality, so $`Q\ge0`$. QED

## 5. Proof of Theorem A and of the corollaries

Let $`\Phi`$ be decomposable and trace preserving. A completely positive map has a positive semidefinite Choi matrix, and composing with the transposition replaces $`C_{ij}`$ by $`C_{ji}`$. So C is a finite sum of pieces of two kinds. First kind: $`C^{(a)}_{ij}=c_ic_j^*`$ with vectors $`c_i\in C^n`$, that is $`C^{(a)}\ge0`$. Second kind: $`C^{(a)}_{ij}=b_jb_i^*`$. Let $`\tau^{(a)}`$ be the partial traces. They are positive semidefinite, and $`\sum_a\tau^{(a)}=1`$.

Let $`S=\mathrm{diag}(1,\dots,1,b)`$. For a piece of the first kind, $`W^{(a)}+b\,\tau^{(a)}\otimes1\ge0`$, and we put $`A^{(a)}=0`$. For a piece of the second kind take $`A^{(a)}`$ from Lemma 7. In both cases $`\mathrm{Tr}\,A^{(a)}\le\frac{m-2}2\sum_{i\lt m}\tau^{(a)}_{ii}`$. With $`A=\sum_aA^{(a)}\geq 0`$ the sum over a is

```math
W+b\,1+(1-b)A\ge0,\qquad\mathrm{Tr}\,A\le\tfrac{(m-2)(m-1)}2=N_0 .
```

For every projector P of rank $`K-1=N_0+m-2`$ this gives

```math
-\mathrm{Tr}\,PW\le b(K-1)+(1-b)\mathrm{Tr}\,PA\le b(N_0+m-2)+(1-b)N_0=N_0+(m-2)b=R_E(1,\dots,1,b).
```

So the bracket in (2) is at most 0, and $`F_{K-1}(s)\le R_{K-1}(s)`$. For the transposition $`C_{ij}=E_{ji}`$, the vector $`e_i\otimes e_j-e_j\otimes e_i`$ is an eigenvector of W with eigenvalue $`-s_is_j`$, the remaining eigenvalues $`s_i^2`$ (vectors $`e_i\otimes e_i`$) and $`s_is_j`$ are nonnegative, and equality holds. QED

*Corollary C.* The cases k = 1, 2, 3 are Proposition 5, Theorem E (Theorem A in the decomposable case) and Proposition 4 (K = 3, and $`K\le 3n`$). For n = 2, a block-positive operator on $`C^3\otimes C^2`$ is decomposable, because for $`mn\le6`$ every state with positive partial transpose is separable, and the two cones are dual to each other. QED

*Corollary D.* Let $`\rho`$ be a state with $`\tau_0=\mathrm{Tr}_B\rho`$. Assume first $`\tau_0\gt 0`$. In the eigenbasis of $`\tau_0`$ we have $`\tau_0=S^2`$, and $`C'=(S^{-1}\otimes1)\rho(S^{-1}\otimes1)\geq0`$ has $`\mathrm{Tr}_BC'=1`$. So the partial transpose C of C' in the second factor belongs to a decomposable trace-preserving map, and $`\rho^\Gamma=(S\otimes1)C(S\otimes1)`$. Apply Theorem E (for k = K-1 Theorem A is enough). The general case follows by continuity, with $`(1-\epsilon)\rho+\epsilon\,1/(mn)`$ and $`\epsilon\to0`$. For m = 2 only k = 1 = K occurs. For m = 3, n = 2, the partial transpose has at most $`(m-1)(n-1)=2`$ negative eigenvalues (arXiv:1304.6775, Theorem 1). So the negativity is at most $`-(w_1+w_2)`$ if both are negative, and at most $`s_1s_2`$ if one is. Both are at most $`s_1(s_2+s_3)`$. QED

## 6. Proof of Theorem B

Let C be block positive with $`\tau=1`$ and $`s=(1,\dots,1,b)`$, $`0\le b\le1`$. By (2) it is enough to show

```math
F_{K-1}(1,\dots,1,b)\le N_0+(m-2)b+(m-2)\,b(\kappa-1),\qquad\kappa=\tfrac12\big(\sqrt{b^2+8}-b\big),\qquad(4)
```

because $`b(\kappa-1)=\delta(b)`$. The number $`\kappa`$ is the positive root of $`\kappa^2+b\kappa=2`$. Since $`b\le1`$, $`\kappa\ge1`$. So $`b\kappa=2-\kappa^2\le1`$.

Let P be a projector of rank K-1. Put

```math
X=\sum_{i\lt j\lt m}x_{ij}-\sum_{i\lt m}M_{ii},\quad J=\sum_{i\lt m}x_{im},\quad T=M_{mm},\quad a=\mathrm{Tr}\,P_{mm}.
```

By (1), $`-\mathrm{Tr}\,PW=X+bJ-b^2T`$. Put $`\sigma=N_0-X`$. By Lemma 1, $`x_{ij}\le1`$, so $`\sigma\ge0`$. Since $`C_{mm}\ge0`$ has trace 1, $`C_{mm}\le1`$ and $`0\le T\le a`$.

Let $`D=\mathrm{diag}(\sqrt\kappa,\dots,\sqrt\kappa,1/\sqrt\kappa)`$. The operator $`(D\otimes1)C(D\otimes1)`$ is block positive with partial trace $`D^2`$. By Lemma 3, $`(D\otimes1)C(D\otimes1)+D^2\otimes1\ge0`$. Pair this with P. Since $`\sum_{i\lt m}\mathrm{Tr}\,P_{ii}=K-1-a`$,

```math
-\kappa X-J+\frac T\kappa+\kappa(K-1-a)+\frac a\kappa\ge0 .
```

With $`X=N_0-\sigma`$ and $`K-1=N_0+m-2`$ this reads

```math
J\le\kappa(\sigma+m-2-a)+\frac{T+a}\kappa .
```

Therefore

```math
-\mathrm{Tr}\,PW-N_0-(m-2)b\le-(1-b\kappa)\sigma-b^2T+b\kappa(m-2-a)+\frac{b(T+a)}\kappa-(m-2)b .
```

The coefficient of $`\sigma`$ is not positive. The coefficient $`b/\kappa-b^2=\frac b\kappa(1-b\kappa)`$ of T is nonnegative, so we may replace T by a. Then the terms with a add up to $`\frac{ab}\kappa(2-b\kappa-\kappa^2)=0`$. What remains is $`(m-2)b(\kappa-1)`$. This proves (4).

*Size of the defect.* With $`b=(2-\kappa^2)/\kappa`$ we have $`\delta=(2-\kappa^2)(\kappa-1)/\kappa`$ and $`1\le\kappa\le\sqrt2`$. The polynomial $`\frac{467}{5000}\kappa-(2-\kappa^2)(\kappa-1)`$ is positive at $`\kappa=1`$ and has no root in $`[1,3/2]`$ (Sturm sequence with rational numbers, done by the checker). So $`\delta\le467/5000=0.0934`$. Both factors $`2-\kappa^2`$ and $`\kappa-1`$ are nonnegative, so $`\delta\ge0`$. The first is zero exactly at b = 0, the second exactly at b = 1. QED

*Remark.* For m = 3 the bound reads $`w_1+w_2\ge-s_1(s_2+s_3)-\frac{s_3}2\big(\sqrt{s_3^2+8s_2^2}-s_3-2s_2\big)`$. The last term is at most $`0.0934\,s_2^2`$.

## 7. Proof of Theorem E

All block-positive operators here satisfy $`\mathrm{Tr}_BC=1`$ unless we say otherwise. For $`1\le p\le m`$ put $`K_p=p(p-1)/2`$.

**Lemma 8 (two levels).** Let C be block positive on $`C^m\otimes C^n`$ with $`\tau=1`$ and $`C\le1`$. Let $`1\le p\lt m`$, $`0\le b\le1`$ and $`s=(1,\dots,1,b,\dots,b)`$ with p entries equal to 1. Then for every $`k\le mn`$

```math
F_k(s)\le(1-b)K_p+bk .
```

*Proof.* By Lemma 3, $`-1\le C\le1`$. Let $`\alpha`$ be the span of $`e_1,\dots,e_p`$ and $`\beta`$ the span of $`e_{p+1},\dots,e_m`$. Let P be a projector of rank k. The quadratic form $`v\mapsto\|(\text{part of }v\text{ in }\beta\otimes C^n)\|^2`$ on the range of P can be diagonalised. So the range has an orthonormal basis $`v_l=x_l+y_l`$, $`x_l\in\alpha\otimes C^n`$, $`y_l\in\beta\otimes C^n`$, such that the $`y_l`$ are mutually orthogonal. Then the $`x_l`$ are mutually orthogonal too, because the $`v_l`$ are. If $`x_l\ne0`$ put $`u_l=x_l/\|x_l\|`$ and $`\nu_l=-\langle u_l|C|u_l\rangle\in[-1,1]`$. If $`x_l=0`$ put $`\nu_l=0`$. Write $`\nu^+=\max(\nu,0)`$.

*Claim:* $`-\langle v_l|W|v_l\rangle\le(1-b)\nu_l^++b`$. We drop the index l. If x = 0, the left side is $`-b^2\langle y|C|y\rangle\le b^2\le b`$. If y = 0, it is $`\nu\le(1-b)\nu^++b`$, because $`\nu\le1`$. Let $`x,y\ne0`$, $`r=y/\|y\|`$, $`t=-\langle r|C|r\rangle`$, $`j=-\langle u|C|r\rangle`$. The compression of -C to span(u, r) is 
```math
H=\begin{pmatrix}\nu&j\\ \bar j&t\end{pmatrix}
```
 and $`-1\le H\le1`$. So

```math
|j|^2\le(1-\nu)(1-t),\qquad|j|^2\le(1+\nu)(1+t).
```

With D = diag(1,b) the left side of the claim is the quadratic form of DHD at the unit vector $`(\|x\|,\|y\|)`$. So it is enough to show $`\mu1-DHD\ge0`$ with $`\mu=(1-b)\nu^++b`$. Its diagonal entries are $`\mu-\nu\ge0`$ and $`\mu-b^2t\ge b-b^2\ge0`$. It remains to show $`\Delta:=(\mu-\nu)(\mu-b^2t)-b^2|j|^2\ge0`$.

Case $`\nu\ge0`$. Then $`\mu-\nu=b(1-\nu)`$ and $`\mu-b^2t=(1-b)\nu+b-b^2t`$. If $`t\ge-\nu`$ use the first bound for $`|j|^2`$:

```math
\Delta\ge b(1-\nu)\big[(1-b)\nu+b-b^2t-b(1-t)\big]=b(1-\nu)(1-b)(\nu+bt)\ge0,
```

because $`\nu+bt\ge\nu(1-b)\geq 0`$. If $`t\lt -\nu`$ use the second bound: $`\Delta\ge b\,g(t)`$ with $`g(t)=(1-\nu)\big[(1-b)\nu+b-b^2t\big]-b(1+\nu)(1+t)`$. The function g is affine in t with slope $`-b^2(1-\nu)-b(1+\nu)\le0`$. So $`g(t)\ge g(-\nu)`$. At $`t=-\nu`$ the two bounds for $`|j|^2`$ coincide, so $`g(-\nu)=(1-\nu)(1-b)(\nu-b\nu)\ge0`$.

Case $`\nu\lt 0`$. Then $`\mu=b`$ and $`\Delta\ge b\big[(b-\nu)(1-bt)-b\,|j|^2_{\max}\big]`$. If $`bt\ge\nu`$ the first bound gives

```math
(b-\nu)(1-bt)-b(1-\nu)(1-t)=(1-b)(bt-\nu)\ge0.
```

If $`bt\lt \nu`$ the second bound gives $`(b-\nu)(1-bt)-b(1+\nu)(1+t)=-(1+b)(bt+\nu)\ge0`$, because $`bt\lt \nu\lt 0`$. This proves the claim.

*Sum.* Let $`\Pi`$ be the projector on the span of the $`u_l`$ with $`\nu_l\gt 0`$. It acts on $`\alpha\otimes C^n`$. Proposition 4 with $`s=(1,\dots,1,0,\dots,0)`$ (p ones) holds for projectors of any rank and gives $`\sum_l\nu_l^+=-\mathrm{Tr}\,\Pi C\le K_p`$. For p = 1 the sum is 0, which agrees with $`C_{11}\ge0`$. Summing the claim over $`l=1,\dots,k`$ gives $`-\mathrm{Tr}\,PW\le(1-b)K_p+bk`$. QED

**Lemma 9 (star bound).** Let C be Hermitian with $`-1\le C\le1`$ and let P be a projector of rank k. Then $`\sum_{j\ge2}x_{1j}\le k`$.

*Proof.* Let L be the operator with the blocks $`L_{1j}=C_{1j}`$, $`L_{j1}=C_{j1}`$ for $`j\ge2`$ and all other blocks 0. Its norm is the norm of the row $`(C_{12},\dots,C_{1m})`$, which is a corner of C, so $`\|L\|\le1`$. By definition $`\sum_{j\ge2}x_{1j}=-\mathrm{Tr}\,PL\le k`$. QED

**Lemma 10 (reduction to $`C\le1`$).** Let $`\Phi`$ be trace preserving and of contractive type. Then there is a block-positive $`\hat C`$ on $`C^m\otimes C^{n+m}`$ with $`\mathrm{Tr}_B\hat C=1`$ and $`\hat C\le1`$, such that for every $`s\ge0`$ and $`k\le mn`$ the operator $`\hat W=(S\otimes1)\hat C(S\otimes1)`$ satisfies $`F_k(W)\le F_k(\hat W)`$.

*Proof.* Let $`C=C'+Q`$ as in the definition and $`\tau'=\mathrm{Tr}_BC'`$. Since $`\mathrm{Tr}_BQ\ge0`$ and $`\mathrm{Tr}_BC=1`$, we have $`\tau'\le1`$. Also $`\tau'\ge0`$, because C' is block positive. Let $`T=1-\tau'`$, so $`0\le T\le1`$, and $`b_i=T^{1/2}e_i\in C^m`$, so $`\langle b_i|b_j\rangle=T_{ij}`$. Put $`C''_{ij}=b_jb_i^*`$. Then $`\mathrm{Tr}\,C''_{ij}=T_{ij}`$, and C'' is block positive: $`\langle x\otimes y|C''|x\otimes y\rangle=|\sum_ix_i\langle b_i|y\rangle|^2`$. By part 1 of Lemma 11 below, $`C''\le T\otimes1`$. Let $`\hat C=C'\oplus C''`$ on $`C^m\otimes(C^n\oplus C^m)`$. For $`y=(y',y'')`$ the matrix $`\hat C(y)=C'(y')+C''(y'')`$ is positive semidefinite, so $`\hat C`$ is block positive. Its partial trace is $`\tau'+T=1`$, and $`\hat C\le(\tau'\otimes1)\oplus(T\otimes1)\le1`$. Finally let P be a projector of rank k with $`F_k(W)=-\mathrm{Tr}\,PW`$. Since $`Q\ge0`$, $`-\mathrm{Tr}\,PW\le-\mathrm{Tr}\,P(S\otimes1)C'(S\otimes1)=-\mathrm{Tr}\,(P\oplus0)\hat W\le F_k(\hat W)`$. QED

**Lemma 11 (examples).** The maps in parts 1 to 4 of Theorem E are of contractive type.

*Proof.* *Part 1.* The Choi matrix of a decomposable map is $`Q+\sum_eC^{(e)}`$ with $`Q\ge0`$ and $`C^{(e)}_{ij}=b^e_j(b^e_i)^*`$ (Section 5). For one such piece and $`\varphi=\sum_ie_i\otimes y_i`$ put $`\zeta=\sum_iy_i\otimes b^e_i`$. As in Lemma 7, $`\langle\varphi|C^{(e)}|\varphi\rangle=\langle\zeta|F|\zeta\rangle`$ with the swap F, and $`\langle\varphi|\tau^{(e)}\otimes1|\varphi\rangle=\|\zeta\|^2`$. Since $`\|F\|=1`$, $`C^{(e)}\le\tau^{(e)}\otimes1`$. Sum over e. The sum C' of the pieces is block positive.

*Parts 2, 3 and 4.* Let $`C_0`$ be the Choi matrix of $`\Phi_0`$ and A a matrix with entries $`A_{ki}`$. The Choi matrix of $`X\mapsto\Phi_0(AXA^*)`$ has the blocks $`\sum_{kl}A_{ki}\bar A_{lj}(C_0)_{kl}`$, so it is $`(A^T\otimes1)C_0(A^T\otimes1)^*`$. Its partial trace is $`A^T\tau_0(A^T)^*`$. So the inequality $`C_0\le\tau_0\otimes1`$ is inherited, and the composed map is positive. It remains to check $`C_0\le\tau_0\otimes1`$, and here $`\tau_0=1`$.

For the generalized Choi map, $`\mathrm{Tr}(C_0)_{ii}=(a+b+c)/2=1`$ and $`\mathrm{Tr}(C_0)_{ij}=0`$ for $`i\ne j`$. On the span of $`e_i\otimes e_i`$ the matrix is $`\frac12((a+1)1-J)`$ with the all-ones matrix J, with the eigenvalues $`\frac{a+1}2,\frac{a+1}2,\frac{a-2}2`$. On the other basis vectors it is diagonal with the entries b/2 and c/2. Since $`a\le1`$ and $`b,c\le2`$, all eigenvalues are at most 1.

For $`\frac1{q-1}\gamma_{q,l}`$ the traces of the diagonal blocks are $`\frac{(q-l-1)+l}{q-1}=1`$. On the span of $`e_i\otimes e_i`$ the matrix $`C_0`$ is $`\frac1{q-1}((q-l)1-J)`$ with the eigenvalues $`\frac{q-l}{q-1}`$ and $`\frac{-l}{q-1}`$, and on the other basis vectors it is diagonal with the entries $`\frac1{q-1}`$ or 0. All eigenvalues are at most 1 because $`l\ge1`$.

For the Breuer-Hall map let $`\omega=\sum_ie_i\otimes e_i`$. The Choi matrix of $`X\mapsto UX^TU^*`$ is $`G=(1\otimes U)F(1\otimes U^*)`$, with $`G=G^*`$, $`G^2=1`$. Its trace blocks are $`\mathrm{Tr}\,UE_{ji}U^*=\delta_{ij}`$. So $`C_0=\frac1{q-2}(1-\omega\omega^*-G)`$ and $`\tau_0=\frac{q-1-1}{q-2}1=1`$. From $`\omega\omega^*\ge0`$ and $`G\ge-1`$ we get $`C_0\le\frac2{q-2}\le1`$ for $`q\ge4`$. QED

(Positivity of $`\Phi_0`$ is a hypothesis in parts 2 and 3. For l = 1 it is Theorem 1 of Tanahashi and Tomiyama, quoted above. In part 4 it holds because for a unit vector x the vector $`U\bar x`$ is a unit vector orthogonal to x, so $`\Phi_0(xx^*)=\frac1{q-2}(1-xx^*-U\bar x(U\bar x)^*)\ge0`$. The Choi map (1,1,0) is $`\frac12\gamma_{3,1}`$ up to the direction of the shift (a relabelling of the basis), so it is positive. It is not decomposable: the matrix $`\varrho=\sum_{ij}E_{ij}\otimes E_{ij}+\mu\sum_iE_{ii}\otimes E_{i+1,i+1}+\mu^{-1}\sum_iE_{ii}\otimes E_{i+2,i+2}`$ is positive semidefinite and has a positive semidefinite partial transpose for every $`\mu\gt 0`$, while the trace of the product with a decomposable Choi matrix would be nonnegative. But $`\mathrm{Tr}\,C_0\varrho=\frac12(3a-6+3c\mu+3b/\mu)=\frac32(\mu^{-1}-1)\lt 0`$ for $`\mu\gt 1`$ and (a,b,c) = (1,1,0).)

**Proof of Proposition I.** Let $`C_0`$ be the Choi matrix of $`\Phi_0`$. For $`x,y\in C^3`$ and $`z_i=x_iy_i`$

```math
F_0(x,y):=\langle x\otimes y|C_0|x\otimes y\rangle=\sum_i|z_i|^2-\tfrac12\Big|\sum_iz_i\Big|^2+\tfrac12\sum_i|x_{i+1}|^2|y_i|^2 .
```

The Choi matrix of $`\Phi`$ is $`C=GC_0G`$ with the invertible operator $`G=A\otimes B`$ (A and B are real and diagonal). With $`\beta=(1,4,16)`$, the squares of the entries of B, $`\tau_{jj}=A_{jj}^2(\beta_j+\beta_{j-1})/2=1`$ and $`\tau_{ij}=0`$ for $`i\ne j`$. So $`\Phi`$ is trace preserving, and it is positive because $`\Phi_0`$ is.

Suppose $`C=C'+Q`$ with $`Q\ge0`$, C' block positive and $`C'\le(\mathrm{Tr}_BC')\otimes1`$. Then $`C_0=C_0'+Q_0`$ with $`C_0'=G^{-1}C'G^{-1}`$ block positive and $`Q_0=G^{-1}QG^{-1}\ge0`$. So $`0\le\langle x\otimes y|Q_0|x\otimes y\rangle\le F_0(x,y)`$ for all x, y.

*$`Q_0`$ kills $`e_i\otimes e_j`$ for $`i\ne j`$.* Take $`x=(e^{i\theta_1},e^{i\theta_2},e^{i\theta_3})`$ and $`y=\bar x`$. Then $`F_0(x,y)=3-\frac92+\frac32=0`$, so $`Q_0(x\otimes y)=0`$. The vector $`e_i\otimes e_j`$ is the Fourier coefficient of $`x\otimes y`$ at $`e^{i(\theta_i-\theta_j)}`$, so $`Q_0(e_i\otimes e_j)=0`$.

*$`Q_0`$ kills $`e_i\otimes e_i+e_{i+1}\otimes e_{i+1}`$.* For r > 0 take $`x_i=y_i=1`$, $`x_{i+1}=r`$, $`y_{i+1}=1/r`$ and the third entries 0. Then $`z=(1,1)`$ in the places i, i+1, and $`F_0(x,y)=2-2+\frac12r^2`$. By the previous step only the part $`e_i\otimes e_i+e_{i+1}\otimes e_{i+1}`$ of $`x\otimes y`$ contributes to the form of $`Q_0`$, and it does not depend on r. So its value is at most $`r^2/2`$ for every r > 0. Hence it is 0.

These vectors for i = 1, 2, 3 (mod 3) span all $`e_i\otimes e_i`$. So $`Q_0=0`$, $`Q=0`$ and C' = C, and the assumption says $`C\le1`$. But for the unit vector $`v=(e_2\otimes e_2-e_3\otimes e_3)/\sqrt2`$ we have $`\langle v|C|v\rangle=\frac85\gt 1`$: with $`D_j^2=A_{jj}^2\beta_j`$ we have $`D_2^2=D_3^2=\frac85`$, the diagonal entries of C at $`e_j\otimes e_j`$ are $`\frac12D_j^2`$ and the entry between $`e_2\otimes e_2`$ and $`e_3\otimes e_3`$ is $`-\frac12D_2D_3`$. This is a contradiction. QED

**Proof of Theorem E.** By Lemma 10 we may replace C by $`\hat C`$ (and n by n+m, which only relaxes $`k\le mn`$). So let C be block positive with $`\tau=1`$ and $`-1\le C\le1`$. The cases k = K and k = 1 are Propositions 4 and 5.

*k = K-1.* Section 3 holds for every block-positive C with $`\tau=1`$. It reduces the claim to $`F_{K-1}(1,\dots,1,b)\le N_0+(m-2)b`$ with $`N_0=K_{m-1}`$. Lemma 8 with p = m-1 and k = K-1 = $`N_0+m-2`$ gives exactly this.

*k = 2.* For m = 3 this is the case K-1. Let $`m\ge4`$. Then $`R_2(s)=s_1s_2+s_1s_3`$, since $`s_1s_3`$ is at least every remaining product.

Step 1: raise $`s_4,\dots,s_m`$ to $`s_3`$. Let $`s'=(s_1,s_2,s_3,s_3,\dots,s_3)`$, W' the operator for s', and let P be a projector of rank 2 with $`F_2(s)=-\mathrm{Tr}\,PW`$. There is a diagonal D with $`0\le D\le1`$ and $`S=DS'`$ (put $`D_{jj}=0`$ if $`s'_j=0`$). So $`F_2(s)=-\mathrm{Tr}\,P'W'`$ with $`P'=(D\otimes1)P(D\otimes1)`$, $`0\le P'\le1`$, $`\mathrm{Tr}\,P'\le2`$. Hence $`F_2(s)`$ is at most the sum of the two largest numbers among $`\max(-w'_i,0)`$, that is $`\max(0,F_1(s'),F_2(s'))`$. By Proposition 5, $`F_1(s')\le s_1s_2\le R_2(s)`$. So it is enough to show $`F_2(s')\le s_1(s_2+s_3)`$.

Step 2: lower $`s_1`$ to $`s_2`$. Let $`s''=(s_2,s_2,s_3,\dots,s_3)`$ and let P be a projector of rank 2 with $`F_2(s')=-\mathrm{Tr}\,PW'`$. By (1) for the same P and $`M_{11}\ge0`$,

```math
F_2(s')-F_2(s'')\le(s_1-s_2)\Big[s_2x_{12}+s_3\sum_{j\ge3}x_{1j}\Big]=(s_1-s_2)\Big[(s_2-s_3)x_{12}+s_3\sum_{j\ge2}x_{1j}\Big].
```

By Lemma 1, $`x_{12}\le1`$, and by Lemma 9 the last sum is at most 2. So the bracket is at most $`s_2+s_3`$, and $`F_2(s')\le F_2(s'')+(s_1-s_2)(s_2+s_3)`$.

Step 3. It remains to show $`F_2(s'')\le s_2(s_2+s_3)`$. If $`s_2=0`$ then $`W''=0`$. Otherwise $`s''=s_2(1,1,b,\dots,b)`$ with $`b=s_3/s_2\in[0,1]`$, and Lemma 8 with p = 2, k = 2, $`K_2=1`$ gives $`F_2(s'')\le s_2^2(1-b+2b)=s_2(s_2+s_3)`$. QED

*k = K-2.* For m = 3 this is k = 1. Let $`m\ge4`$. We need two more lemmas. For a real symmetric r x r matrix G and an operator $`H=(H_{ij})`$ with r x r blocks let $`G\circ H=(G_{ij}H_{ij})`$. The block sizes may differ.

**Lemma 12 (sign pair).** Let P, G be real symmetric r x r matrices with $`-P\le G\le P`$, and let H be Hermitian with $`-1\le H\le1`$. Then $`G\circ H\le\mathrm{diag}(P_{11},\dots,P_{rr})\otimes1`$ (the block i of the right side is $`P_{ii}1`$).

*Proof.* Put $`X=(P+G)/2\ge0`$ and $`Y=(P-G)/2\ge0`$, so $`G=X-Y`$, $`P=X+Y`$. If $`X\ge0`$ and $`Z\ge0`$ then $`X\circ Z\ge0`$, because $`X=\sum_a\xi_a\xi_a^T`$ gives $`X\circ Z=\sum_aD_aZD_a`$ with $`D_a=\mathrm{diag}(\xi_a)`$ blockwise. So $`0\le X\circ(1-H)+Y\circ(1+H)=\mathrm{diag}(P)-G\circ H`$. QED

**Lemma 13 (three levels).** Let $`p,q\ge0`$, $`p\ge1`$, and let H be a Hermitian operator on $`C^{p+1+q}\otimes C^n`$ with $`-1\le H\le1`$ and $`H_{p+1,p+1}\le0`$. Let $`0\lt t\le a\le1`$ and $`S=\mathrm{diag}(1,\dots,1,a,t,\dots,t)`$ with p ones and q entries t. Let $`H_\alpha`$ be the compression of H to the first p blocks, and let H' be the compression to the first p+1 blocks with the block (p+1,p+1) replaced by 0. Then

```math
\mathrm{Tr}\,((S\otimes1)H(S\otimes1)-t)_+\le(1-a)\,\mathrm{Tr}\,(H_\alpha)_++(a-t)\,\mathrm{Tr}\,(H')_+ .
```

*Proof.* If t = 1 the left side is 0. Let t < 1. We write S for $`S\otimes1`$.

*Step 1 (comparison).* Let $`S_*=\mathrm{diag}(1\text{ on }\beta,\ t\text{ on }\gamma)`$, where the blocks are divided into two groups $`\beta,\gamma`$, and let $`H_\beta`$ be the compression of H to $`\beta`$. For $`\mu\ge0`$ put $`\lambda=t+(1-t)\mu`$. We claim that there is $`\kappa=\kappa(\mu)\ge1-t`$ with

```math
S_*HS_*-\lambda\ \le\ \kappa\,(H_\beta-\mu)\oplus0.\qquad(3a)
```

Let first $`0\le\mu\le1`$. Put

```math
\kappa=(1-t)\Big(1+\frac{t^2(1-\mu)}{t+\mu}\Big),\quad G=\begin{pmatrix}1-\kappa&t\\t&t^2\end{pmatrix},\quad P=\begin{pmatrix}\lambda-\kappa\mu&t\lambda\\t\lambda&\lambda\end{pmatrix}.
```

Direct computation gives

```math
(P-G)_{11}=\frac{t^2(1-t)(1-\mu)^2}{t+\mu},\quad(P-G)_{22}=(1-t)(t+\mu),\quad\det(P-G)=0,
```

```math
(P+G)_{11}=\frac{t\,(t+t^2+2\mu+t(1-t)\mu^2)}{t+\mu},\quad(P+G)_{22}=t+t^2+(1-t)\mu,\quad\det(P+G)=\frac{2\mu t(1-t)^2(1+t)\,(t+\mu-t\mu)}{t+\mu}.
```

All these numbers are nonnegative, so $`-P\le G\le P`$. Lemma 12 for the two groups gives $`S_*HS_*-\kappa(H_\beta\oplus0)=G\circ H\le(\lambda-\kappa\mu)1\oplus\lambda1`$. This is (3a). For $`\mu\gt 1`$ take $`\kappa=1-t`$. The case $`\mu=1`$, where $`\lambda=1`$ and $`\kappa=1-t`$, says $`S_*HS_*\le(1-t)(H_\beta\oplus0)+(t\oplus1)`$. Since $`\lambda-(1-t)\mu=t`$ and $`\lambda\ge1`$, (3a) follows.

*Step 2 (counting).* Let $`B\ge0`$ be an operator that acts on the blocks in $`\beta`$, and let $`0\le\theta\le1-t`$. By (3a) and $`\theta\le\kappa`$, $`S_*HS_*+\theta B-\lambda\le\kappa(H_\beta+B-\mu)\oplus0`$. So for every $`\mu\ge0`$ the number of eigenvalues of $`S_*HS_*+\theta B`$ above $`\lambda=t+(1-t)\mu`$ is at most the number of eigenvalues of $`H_\beta+B`$ above $`\mu`$. For a Hermitian Z, $`\mathrm{Tr}\,(Z-t)_+=\int_t^\infty\#\{\text{eigenvalues}\gt \lambda\}\,d\lambda`$. With $`d\lambda=(1-t)\,d\mu`$ we get

```math
\mathrm{Tr}\,(S_*HS_*+\theta B-t)_+\le(1-t)\,\mathrm{Tr}\,(H_\beta+B)_+.\qquad(3b)
```

*Step 3 (interpolation in a).* Let $`S_0=\mathrm{diag}(1^p,t,t^q)`$, $`S_1=\mathrm{diag}(1^p,1,t^q)`$ and $`\eta=(a-t)/(1-t)\in[0,1]`$, so $`a=(1-\eta)t+\eta`$. Let N be the operator with the block $`-H_{p+1,p+1}\ge0`$ at (p+1,p+1) and 0 elsewhere. All blocks of SHS except (p+1,p+1) are affine functions of a. For the exceptional block we use $`(1-\eta)t^2+\eta-a^2=(a-t)(1-a)`$. So

```math
SHS=(1-\eta)\,S_0HS_0+\eta\,\big(S_1HS_1+\theta N\big),\qquad\theta=(1-t)(1-a)\in[0,1-t].
```

Let $`\Pi`$ be the spectral projector of SHS for the eigenvalues above t. Then

```math
\mathrm{Tr}\,(SHS-t)_+=(1-\eta)\,\mathrm{Tr}\,\Pi(S_0HS_0-t)+\eta\,\mathrm{Tr}\,\Pi(S_1HS_1+\theta N-t)\le(1-\eta)(1-t)\,\mathrm{Tr}\,(H_\alpha)_++\eta(1-t)\,\mathrm{Tr}\,(H')_+.
```

Here we used (3b) for $`S_0`$ ($`\beta`$ = the first p blocks, B = 0) and for $`S_1`$ ($`\beta`$ = the first p+1 blocks, B = N, $`H_\beta+N=H'`$). Since $`(1-\eta)(1-t)=1-a`$ and $`\eta(1-t)=a-t`$, this is the claim. QED

*Proof for k = K-2.* The two smallest products are $`s_{m-1}s_m`$ and $`s_{m-2}s_m`$. Let E be the set of all pairs except these two. Then $`R_{K-2}(s)=R_E(s)`$. The indices 1,...,m-3 lie in no missing pair. Lemma 6 lowers $`s_1,\dots,s_{m-3}`$ to the value $`s_{m-2}`$. If $`s_{m-2}=0`$ the final vector is 0 and there is nothing to show. Otherwise, by homogeneity, it is enough to treat $`s=(1,\dots,1,a,t)`$ with p = m-2 ones and $`0\le t\le a\le1`$. By continuity we may assume $`t\gt 0`$. Put $`H=-C`$. Then $`-1\le H\le1`$ and $`H_{ii}=-C_{ii}\le0`$. For the projector $`\Pi`$ on the positive part of $`H_\alpha`$, $`\mathrm{Tr}\,(H_\alpha)_+=-\mathrm{Tr}\,\Pi C\le K_p`$ by Proposition 4 with $`s=(1^p,0,0)`$. For the projector $`\Pi'`$ on the positive part of H', formula (1) without the term $`M_{p+1,p+1}`$ and Lemma 1 give $`\mathrm{Tr}\,(H')_+\le\sum_{i\lt j\le p+1}x_{ij}\le K_p+p`$. For every projector P of rank k, $`-\mathrm{Tr}\,PW=kt+\mathrm{Tr}\,P(SHS-t)\le kt+\mathrm{Tr}\,(SHS-t)_+`$. So Lemma 13 gives

```math
F_k(s)\le kt+(1-a)K_p+(a-t)(K_p+p)=K_p+pa+(k-K_p-p)\,t .
```

For k = K-2 and p = m-2 we have $`K=K_p+2p+1`$, so $`k-K_p-p=p-1=m-3`$. The right side is $`K_p+(m-2)a+(m-3)t=R_E(s)`$. QED

**Proof of Theorem G.** By Lemma 10 let C be block positive with $`\tau=1`$ and $`-1\le C\le1`$, and put $`H=-C`$. By homogeneity let $`s_1=1`$, so $`u=s`$.

First raise every entry $`s_i\lt t`$ to t. Call the result s'. There is a diagonal D with $`0\le D\le1`$, $`S=DS'`$. For a projector P of rank k, $`P'=DPD`$ satisfies $`0\le P'\le1`$, $`\mathrm{Tr}\,P'\le k`$, and $`-\mathrm{Tr}\,PW=\mathrm{Tr}\,P'S'HS'\le kt+\mathrm{Tr}\,P'(S'HS'-t)\le kt+\mathrm{Tr}\,(S'HS'-t)_+`$. The right side of the theorem does not change. So let $`t\le s_i\le1`$ for all i. We show

```math
\mathrm{Tr}\,(SHS-t)_+\le\frac1{1-t}\sum_{i\lt j}(s_i-t)(s_j-t).\qquad(3c)
```

Put $`\eta_i=(s_i-t)/(1-t)\in[0,1]`$ and $`\theta_i=(1-t)(1-s_i)\in[0,1-t]`$. Let $`N_i\ge0`$ be the operator with the single diagonal block $`-H_{ii}`$ at (i,i). For a set A of indices let $`S_A=\mathrm{diag}(1\text{ on }A,\ t\text{ elsewhere})`$, $`B_A=\sum_{i\in A}\theta_iN_i`$ and $`\eta(A)=\prod_{i\in A}\eta_i\prod_{i\notin A}(1-\eta_i)`$. These numbers are nonnegative with sum 1. We claim

```math
SHS=\sum_A\eta(A)\,(S_AHS_A+B_A).
```

Read $`\eta(A)`$ as the distribution of a random set that contains each i independently with probability $`\eta_i`$. Let $`\zeta_i=1`$ if $`i\in A`$ and $`\zeta_i=t`$ if not. The mean of $`\zeta_i`$ is $`s_i`$. For $`i\ne j`$ the block (i,j) of the right side is the mean of $`\zeta_i\zeta_jH_{ij}`$, which is $`s_is_jH_{ij}`$. The block (i,i) is $`\big[\eta_i+(1-\eta_i)t^2-\eta_i\theta_i\big]H_{ii}`$, and the bracket is $`s_i^2`$, because $`\eta_i+(1-\eta_i)t^2-s_i^2=(s_i-t)(1-s_i)=\eta_i\theta_i`$. This proves the claim.

Step 2 of Lemma 13 holds with $`\theta B`$ replaced by any operator B' with $`0\le B'\le(1-t)B`$, by the same argument. We use it for $`\beta=A`$, $`B'=B_A`$ and $`B=\sum_{i\in A}N_i`$. Then $`H_A+B`$ is the compression $`H_A`$ of H to the blocks in A with the diagonal blocks replaced by 0. By (1) without the diagonal terms and Lemma 1, $`\mathrm{Tr}\,(H_A+B)_+\le|A|(|A|-1)/2`$. (For empty A the operator is $`t^2H-t\le0`$.) The function $`Z\mapsto\mathrm{Tr}\,(Z-t)_+`$ is convex. So

```math
\mathrm{Tr}\,(SHS-t)_+\le(1-t)\sum_A\eta(A)\frac{|A|(|A|-1)}2=(1-t)\sum_{i\lt j}\eta_i\eta_j,
```

which is (3c). QED

**Proof of Corollary H.** Let C be as in the proof of Theorem G. Note $`R_3(s)=s_1s_2+s_1s_3+\max(s_1s_4,s_2s_3)`$. If $`s_4=0`$ then $`R_3(s)=\sum_{i\lt j}s_is_j`$ and Proposition 4 gives $`F_3(s)\le R_3(s)`$. Let $`s_4\gt 0`$.

*Case 1: $`s_1s_4\le s_2s_3`$.* Then $`\sigma=s_1`$ and $`R_3(s)=s_1s_2+s_1s_3+s_2s_3`$. If $`s_4=s_1`$, then $`R_3(s)=3s_1^2`$ and E(s) = 0, and $`W\ge-s_1^2`$ (because $`C\ge-1`$) gives $`F_3(s)\le3s_1^2`$. Let $`s_4\lt s_1`$, $`a=s_2/s_1`$, $`c=s_3/s_1`$ and $`t=s_4/s_1\lt 1`$. In Theorem G with this t only the first three entries contribute to the sum. So

```math
\frac{F_3(s)}{s_1^2}\le3t+(a-t)+(c-t)+\frac{(a-t)(c-t)}{1-t}=a+c+ac+\frac{t(1-a)(1-c)}{1-t}.
```

The right side times $`s_1^2`$ is $`R_3(s)+E(s)`$.

*Case 2: $`s_1s_4\gt s_2s_3`$.* Then $`\sigma=s_2s_3/s_4\lt s_1`$, $`\sigma\ge s_2`$ and $`R_3(s)=s_1(s_2+s_3+s_4)`$. Let s'' be s with $`s_1`$ replaced by $`\sigma`$, and let P be a projector of rank 3 with $`F_3(s)=-\mathrm{Tr}\,PW`$. By (1) for the same P and $`M_{11}\ge0`$, $`F_3(s)-F_3(s'')\le(s_1-\sigma)\sum_{j\ge2}s_jx_{1j}`$. Put $`X_j=x_{12}+\dots+x_{1j}`$. By Lemma 1 $`X_j\le j-1`$, and the proof of Lemma 9, with the blocks $`C_{12},\dots,C_{1j}`$ only, gives $`X_j\le3`$. With $`s_{m+1}=0`$ we get $`\sum_{j\ge2}s_jx_{1j}=\sum_{j\ge2}(s_j-s_{j+1})X_j\le s_2+s_3+s_4`$. Since $`\sigma s_4=s_2s_3`$, $`R_3(s'')=\sigma(s_2+s_3+s_4)`$. So $`F_3(s)-R_3(s)\le F_3(s'')-R_3(s'')`$. The vector s'' is ordered and belongs to Case 1. So the right side is at most $`E(s'')=E(s)`$.

*Size of E.* Let $`a=s_2/\sigma`$, $`c=s_3/\sigma`$, $`t=s_4/\sigma`$. In both cases $`t\le ac\le1`$. If ac = 1 then a = 1 and E = 0. Otherwise $`E/\sigma^2=\frac t{1-t}(1-a)(1-c)\le\frac{ac}{1-ac}(1-a)(1-c)`$. Let $`g=\sqrt{ac}\lt 1`$. From $`a+c\ge2g`$ we get $`(1-a)(1-c)\le(1-g)^2`$, so $`E/\sigma^2\le g^2(1-g)/(1+g)`$. The derivative of the right side is $`-2g(g^2+g-1)/(1+g)^2`$. The maximum is at $`g=(\sqrt5-1)/2`$ with the value $`(5\sqrt5-11)/2\lt 0.0902`$. If $`s_1=s_2`$, or if $`s_3=s_4`$, then $`\sigma=s_2`$ and E = 0.

*Comparison with $`\sum s_i^2`$.* Let first $`s_1s_4\le s_2s_3`$, so $`\sigma=s_1`$. If $`s_4=s_1`$ then $`R_3+E=3s_1^2\le\sum_is_i^2`$. Let $`d=s_1-s_4\gt 0`$, $`x=s_1-s_2`$, $`y=s_1-s_3`$, so $`0\le x,y\le d`$. Then

```math
s_1^2+s_2^2+s_3^2-R_3(s)=x^2+y^2-xy\ge xy,\qquad E(s)=xy\,\frac{s_4}d .
```

So $`\sum_is_i^2-R_3-E\ge s_4^2-xy\big(\frac{s_4}d-1\big)`$. If $`s_4\le d`$ this is nonnegative. If $`s_4\gt d`$ it is at least $`s_4^2-d(s_4-d)\ge s_4^2-\frac14s_4^2\ge0`$. If $`s_4=0`$ the first formula with E = 0 is enough. Now let $`s_1s_4\gt s_2s_3`$, and put $`\Sigma=s_2+s_3+s_4`$, $`\varrho=\sum_{i\ge2}s_i^2`$ and $`h(z)=z^2-z\Sigma+\varrho`$. We have to show $`h(s_1)\ge E`$. By the first part for s'', $`h(\sigma)\ge E`$. If $`\sigma\ge\Sigma/2`$, h is increasing on $`[\sigma,\infty)`$ and we are done. If $`\sigma\lt \Sigma/2`$, then $`h(z)\ge\varrho-\frac14\Sigma^2\ge\frac13\Sigma^2-\frac14\Sigma^2=\frac1{12}\Sigma^2\gt \frac13\sigma^2\gt E`$ for all z. QED

*Remark (which k are reached).* For k = 2 and k = K-1 every s can be moved to a two-level vector, and for k = K-2 to a vector $`(1^p,a,t)`$ whose last entry is the threshold (the k-th largest product). For $`2\lt k\lt K-2`$ we do not know a reduction of this kind. For k = 3 the hard vectors are $`(1,a,c,ac,\dots,ac)`$.

*Remark (Corollary D for k = 2).* The operator $`\rho^\Gamma`$ in the proof of Corollary D belongs to a decomposable map, so Theorem E applies.

## 8. Proof of Proposition F

By Section 3 we may take $`s=(1,1,b)`$, $`0\le b\le1`$, and we have to show $`-\mathrm{Tr}\,PW\le1+b`$ for every projector P of rank 2. (Section 3 lowers $`s_1`$ to $`s_2`$ in the basis $`e_1,e_2,e_3`$ and does not change C, so (E1) is still available. If $`s_2=0`$ there is nothing to do.) For b = 0 this is Proposition 4 with s = (1,1,0). Let $`b\gt 0`$. Take the basis $`v_l=x_l+y_l`$, l = 1, 2, of the range of P as in Lemma 8 with p = 2.

If one $`x_l`$ vanishes, say $`x_1=0`$, then $`-\langle v_1|W|v_1\rangle=-b^2\langle y_1|C|y_1\rangle\le0`$ because $`C_{33}\ge0`$, and $`-\langle v_2|W|v_2\rangle\le1`$ by Proposition 5. The sum is at most 1. So let $`x_1,x_2\ne0`$ and define $`u_l,\nu_l`$ as before. The vectors $`u_1,u_2`$ are orthonormal. Let $`e_3\otimes f_l=y_l/\|y_l\|`$ (any unit vector $`f_l`$ if $`y_l=0`$), $`T_l=\langle e_3\otimes f_l|C|e_3\otimes f_l\rangle\ge0`$ and $`j_l=-\langle u_l|C|e_3\otimes f_l\rangle`$. Put $`\kappa_1=1-\nu_2`$ and $`\kappa_2=1-\nu_1`$. We use:

- $`\nu_l\le1`$ and $`|j_l|^2\le(1-\nu_l)(1+T_l)`$ (Lemma 3),
- $`\nu_1+\nu_2\le1`$ (Proposition 4 with s = (1,1,0)), so $`\nu_l\le\kappa_l`$, and $`\kappa_l\ge0`$,
- $`|j_l|^2\le(1-\nu_l)(1+\kappa_l)`$, which is (E1) for $`u=u_l`$ and w the other vector.

*Step 1.* Let $`\max(\nu_l,0)\le\mu\le1`$ and

```math
(\mu-\nu_l)(\mu+b^2\kappa_l)\ge b^2(1-\nu_l)(1+\kappa_l).\qquad(4)
```

Then $`-\langle v_l|W|v_l\rangle\le\mu`$. Proof, without the index l: the left side is the value of the form of 
```math
\begin{pmatrix}\nu&bj\\b\bar j&-b^2T\end{pmatrix}
```
 at the unit vector $`(\|x\|,\|y\|)`$. The matrix $`\mu1`$ minus this one has the diagonal entries $`\mu-\nu\ge0`$, $`\mu+b^2T\ge0`$ and the determinant $`(\mu-\nu)(\mu+b^2T)-b^2|j|^2`$. If $`T\ge\kappa`$, then by the third bound and (4) it is at least $`(\mu-\nu)(\mu+b^2\kappa)-b^2(1-\nu)(1+\kappa)\ge0`$. If $`T\lt \kappa`$, then by the first bound it is at least

```math
(\mu-\nu)(\mu+b^2T)-b^2(1-\nu)(1+T)=\big[(\mu-\nu)(\mu+b^2\kappa)-b^2(1-\nu)(1+\kappa)\big]+b^2(\kappa-T)(1-\mu)\ge0.
```

*Step 2.* Put $`z_l=(\nu_l+\kappa_l)/2`$. Then $`z_1+z_2=1`$. Suppose first $`0\le z_1,z_2\le1`$ and take $`\mu_l=(1-b)z_l+b`$. With $`e=(\kappa_l-\nu_l)/2\ge0`$ and $`z=z_l`$ we have $`\nu_l=z-e`$, $`\kappa_l=z+e`$, $`\mu_l-\nu_l=b(1-z)+e\ge0`$ and $`0\le\mu_l\le1`$. The difference of the two sides of (4) divided by $`b^2`$ is

```math
\big(b(1-z)+e\big)\Big(\tfrac{(1-b)z}{b^2}+\tfrac1b+z+e\Big)-(1-z+e)(1+z+e)=\tfrac{(1-b)^2}bz(1-z)+e\Big[\tfrac{(1-b)^2}b+\tfrac{(1-b)(1+b^2)}{b^2}z\Big]\ge0 .
```

So $`-\mathrm{Tr}\,PW\le\mu_1+\mu_2=(1-b)+2b=1+b`$.

*Step 3.* Otherwise one of the two numbers is negative, say $`z_1\lt 0`$. Then $`\nu_1\lt -\kappa_1\le0`$. Take $`\mu_1=b`$ and $`\mu_2=1`$. For l = 1 the difference in (4), divided by b, is $`(b-\nu_1)(1+b\kappa_1)-b(1-\nu_1)(1+\kappa_1)=(1-b)(-\nu_1-b\kappa_1)\ge0`$. For l = 2 we have $`\nu_2\le1=\mu_2`$ and $`(1-\nu_2)(1+b^2\kappa_2)\ge b^2(1-\nu_2)(1+\kappa_2)`$ because $`b\le1`$. So again $`-\mathrm{Tr}\,PW\le1+b`$. QED

*Remarks.* (a) If $`-1\le C\le1`$, then (E1) holds: $`|\langle u|C|e_3\otimes f\rangle|^2\le1-\nu^2=(1-\nu)(1+\nu)`$ with $`\nu=-\langle u|C|u\rangle`$, and $`\nu\le1+\langle w|C|w\rangle`$ by Proposition 4. (b) For fixed u, w, f, (E1) says that a Hermitian 2 x 2 matrix that depends linearly on C is positive semidefinite. So for each u, w, f it is a statement about the separability of explicit operators of the form $`\phi\phi^*+ww^*+N\otimes1`$. (c) In a numerical search over filtered generalized Choi maps, random decomposable maps and 24 extremal block-positive matrices found earlier by a search, with random starts and minimisation over rows and w (`src/two_vector_search.py`), no violation of (E1) was found. This is an observation, not a proof.

## 9. Relation to earlier work

- Corollary 1 of arXiv:2505.15615 is Lemma 3. Its Corollary 5 gives $`w_1\ge-s_1^2`$. We found no statement on sums of eigenvalues in it.
- **Closest earlier result for k = 2 and k = 3.** Theorem 10 (ix) of arXiv:2508.11308 says: for decomposable witnesses of trace one and $`3\le m\le n`$ the infimum of the sum of the two smallest eigenvalues is $`-\sqrt2/2`$, and the infimum of the sum of the three smallest is -1. The first value is attained by the partial transpose of a pure state with the Schmidt coefficients $`\sqrt2/2,1/2,1/2`$, the second by that of a two-qutrit maximally entangled state. These numbers do not depend on the marginal. What is new here against this result: for k = 2 the bound $`-s_1(s_2+s_3)`$ at every fixed marginal, with equality for the transposition, and a larger class of maps, which contains non-decomposable ones. It implies the known value, because $`s_1(s_2+s_3)\le s_1\sqrt{2(1-s_1^2)}\le\sqrt2/2`$ for unit vectors s, with equality at $`(\sqrt2/2,1/2,1/2)`$. For k = 3 Corollary H is not sharp for every marginal, but by its last statement it implies the bound -1, and it is strictly better for every s with $`R_3(s)+E(s)\lt 1`$. (The restriction $`m\le n`$ is no loss for decomposable witnesses, since the two factors can be exchanged. So "all n" is not an advantage of our statement there.)
- The same paper has, for trace-one witnesses, $`w_1\ge-1/2`$ (Lemma 8 and Theorem 10 (iii)), bounds on sums of lowest eigenvalues for m = 2 (Lemma 8 and Theorem 10 (viii)), and the bound $`(m-1)/2`$ on the total negativity (Lemma 8 for m = n, Theorem 10 (vi) for decomposable witnesses and $`m\le n`$). These bounds do not depend on the marginal either.
- **Closest earlier result for general k.** arXiv:2609.06617 defines the Ky Fan k-negativity $`N_k(\rho)`$, minus the sum of the k lowest eigenvalues of $`\rho^\Gamma`$. It determines the maximum of $`N_k`$ over all states for every k (by convexity it is reached on pure states), and studies it at fixed purity. It notes that $`N_k`$ can increase under local operations and classical communication. We found no bound at fixed marginal and no treatment of general positive maps in it. In that language Corollary D says: for k = 1, 2, K-2, K-1, K, a local channel on one side of a *pure* state does not increase $`N_k`$. The convexity argument does not give this, because a pure-state decomposition of $`\rho`$ does not keep the marginal.
- arXiv:2609.34255 studies (d-1)-block-positive operators, a smaller class for d > 2. Such an operator has at most one negative eigenvalue, and the partial sums bounded there are those of the positive eigenvalues.
- arXiv:1304.6775 bounds the number of negative eigenvalues of $`\rho^\Gamma`$ by (m-1)(n-1).
- T. Correia, Zenodo 25362643 (17 December 2026), has a lemma on trace-one witnesses W with diagonal marginal t. It contains $`\|W_{ij}\|_1\le\sqrt{t_it_j}`$, the bound $`\sum_{i\lt j}\sqrt{t_it_j}`$ on the total negativity, and the bound $`\sqrt{t_1t_2}`$ on the modulus of the most negative eigenvalue. There t is the diagonal of the marginal in the Schmidt basis of the lowest eigenvector of W. The block bound holds in every basis, so in the eigenbasis of the marginal the first two statements give Lemma 1 and the case k = K. The third one is close to the case k = 1 but not the same: the diagonal (1/2, 1/2) of a marginal with eigenvalues 0.9 and 0.1 gives 0.5, while $`s_1s_2=0.3`$. We found no bound on the sum of the k lowest eigenvalues for $`1\lt k\lt K`$ in it.
- The cases k = 1 and k = K are not claimed as new here. Propositions 4 and 5 are included, with proofs, so that the text is self-contained. The proof of k = 1 was found by the author in earlier unpublished work.

New here: Theorem E (k = 2, k = K-2 and k = K-1, for a class that contains all decomposable maps, the generalized Choi maps of Theorem E, part 2, and the Breuer-Hall maps), Theorem G, Corollary H, Lemmas 8 and 13, Propositions F and I, Theorem A, Theorem B, Lemma 7, and the corollaries for k = 2, K-2 and K-1.

## 10. What stays open

1. $`2\lt k\lt K-2`$ for $`m\ge4`$, also for decomposable maps. The first open case is m = 4, k = 3, where Corollary H has the extra term E(s). For all other k Theorem G gives an explicit bound, which is in general larger than $`R_k(s)`$. The argument of Section 5 is additive in the pieces of C. A linear-programming experiment suggests that a bound that is additive in this way does not exist for s = (1,1,0.6,0.6) and the threshold 0.6. This is an observation, not a proof. (The proof of Theorem E is not additive in this sense.) Numerically (P) seems to hold here too: in a local search over decomposable maps with m = 4, 5 and k = 2, 3, 4 (`src/local_search_decomposable.py`, six settings, about 34,000 runs) no run went below $`-R_k(s)`$. A possible route to all k is the following statement, which we can not prove.

   **(LC)** Let H be a Hermitian operator on $`C^m\otimes C^n`$ with $`-1\le H\le1`$ and $`H_{ii}\le0`$ for all i, let $`S=\mathrm{diag}(s_1,\dots,s_m)\ge0`$ and $`t\gt 0`$. Then $`\mathrm{Tr}\,((S\otimes1)H(S\otimes1)-t)_+\le\sum_{i\lt j}\|H_{ij}\|_1\,(s_is_j-t)_+`$.

   (LC) would give (P) for all $`k\le K`$ and all maps of contractive type. Indeed by Lemma 10 we may take $`C\le1`$ and put $`H=-C`$. Then $`H_{ii}=-C_{ii}\le0`$ and $`\|H_{ij}\|_1\le1`$ by Lemma 1. Let t be the k-th largest product $`s_is_j`$, and assume $`t\gt 0`$ (the case t = 0 follows by continuity in s). Then $`F_k(s)\le kt+\mathrm{Tr}\,(-W-t)_+\le kt+\sum_{i\lt j}(s_is_j-t)_+=R_k(s)`$. In a numerical search (`src/linear_inequality_search.py`, $`m\le4`$) the ratio of the two sides never exceeded 1 beyond rounding. For S = 1 (LC) follows from $`(x-t)_+\le(1-t)x_+`$ on [-1,1] for $`t\le1`$. Lemma 13 with the triangle inequality proves (LC) for $`S=\mathrm{diag}(1,\dots,1,a,t,\dots,t)`$ with $`t\le a\le1`$. In general it is open here. For s = (1,a,c,ac) and t = ac we looked for a decomposition of $`ss^T`$ into pieces that are compared with single blocks by Lemma 12, as in the proof of Lemma 13. A small semidefinite program (`src/pair_certificate_sdp.py`) found no such decomposition. This is a numerical observation about this method and not a sign that (LC) fails.
2. Whether the term with $`\delta`$ in Theorem B can be removed for positive maps that are not of contractive type (Proposition I gives such a map with m = n = 3). For m = 3 Proposition F reduces this to (E1). For m = 3 this is the case k = 2 of (P). In numerical searches over filtered Choi-type and Breuer-Hall maps with m = n = 3, 4, 5 no violation of (P) was found for any k. This too is only an observation. There is a second observation for m = 3, k = 2. By Section 3 it is enough to take s = (1,1,b) and to bound $`-\mathrm{Tr}\,PW`$ by 1+b for every projector P of rank 2. Write $`(S\otimes1)P(S\otimes1)=\phi_1\phi_1^*+\phi_2\phi_2^*`$ and apply Lemma 2 to $`\phi_1`$ and $`\phi_2`$, each in its own orthonormal basis of $`C^3`$ and with its own weights. If the two diagonal terms of Lemma 2 add up to at most $`N\otimes1`$, then $`-\mathrm{Tr}\,PW\le\mathrm{Tr}\,N`$ for every positive trace-preserving map. A numerical search (`src/frame_certificates.py`) found such an N with $`\mathrm{Tr}\,N\le1+b`$ for all 785 projectors that were tried, n = 3, 4, 5, 6, many of them close to projectors with equality. This suggests that the $`\delta`$ term is not needed for m = 3. We have no rule that gives the bases and weights for every P, so this is not a proof.
