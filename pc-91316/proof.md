# The minimum output entropy of a SIC measurement in dimension 4

## 1. Setting and result

Let $`x=\sqrt{2+\sqrt5}`$ and $`N=5+\sqrt5=x^2+3`$. Let $`v_1,\dots,v_{16}\in\mathbb C^4`$ be the vectors of the question. For a unit vector $`\psi`$ put
$`z_k=\langle v_k|\psi\rangle/\sqrt{4N}`$, $`p_k=|z_k|^2`$ and $`H(\psi)=-\sum_k p_k\ln p_k`$ with $`0\ln0=0`$.
For two rays let $`T(\psi,\phi)=\sqrt{1-|\langle\psi|\phi\rangle|^2}`$. This is the trace distance of the two pure states, so it is a metric.
It equals $`\sin\theta`$, where $`\theta\in[0,\pi/2]`$ is the angle between the rays.

Let $`\hat\psi`$ be the normalized real vector with entries proportional to the four integers `PSI` in `verify.py`. It is close to (0.602077916, 0.390066493, -0.650442160, 0.249550215).

**Theorem 1.**

(a) $`H_{\min}=\min_\psi H(\psi)`$ lies in $`[2.3795273174310818072234514437266795,\ 2.3795273174310818072234514437266796]`$ nats. In particular every unit vector satisfies $`H(\psi)\ge2.3795273174`$. The answer to the question is yes.

(b) The minimum is attained at exactly 48 rays $`\phi_1,\dots,\phi_{48}`$. They form one orbit of the 96 symmetries of Lemma 2. One of them is a real vector $`\phi`$ with $`|\phi-\hat\psi|\lt 10^{-30}`$. Each of the 48 rays is fixed by an antiunitary symmetry. Two different ones satisfy $`T^2\ge0.23`$.

(c) For every unit vector $`\psi`$, $`\ H(\psi)\ \ge\ H_{\min}+\frac1{20}\min_jT(\psi,\phi_j)^2`$.

(d) The constant $`\frac1{20}`$ in (c) cannot be replaced by $`0.0617`$.

(e) The informational power is $`W=\ln16-H_{\min}\in[0.3930614048086994304454770421060267,\ 0.3930614048086994304454770421060268]`$ nats, which is between $`0.5670677394823600228749348487479335`$ and $`0.5670677394823600228749348487479336`$ bits.

The proof is computer-assisted. Sections 2 to 6 contain the mathematics. The finite computations are done by `verify.py` with exact or outward-rounded arithmetic. Section 7 lists what is computed and where.

## 2. Exact facts

**Lemma 1.** $`\langle v_k|v_k\rangle=N`$, $`|\langle v_j|v_k\rangle|^2=N^2/5`$ for $`j\ne k`$, and $`\sum_k|v_k\rangle\langle v_k|=4N\,I`$. Hence for every $`\delta\in\mathbb C^4`$ the numbers $`w_k=\langle v_k|\delta\rangle/\sqrt{4N}`$ satisfy $`\sum_k|w_k|^2=|\delta|^2`$ and $`|w_k|\le|\delta|/2`$.

*Proof.* Since $`\sqrt5=x^2-2`$, we have $`x^4=9+4\sqrt5=4x^2+1`$, $`N=x^2+3`$ and $`N^2/5=(30+10\sqrt5)/5=6+2\sqrt5=2x^2+2`$. All inner products are polynomials in $`x`$ with Gaussian integer coefficients. Claim 1 reduces them modulo $`x^4-4x^2-1`$ and compares coefficients. Equality of the coefficients implies equality of the numbers. The two consequences follow from the frame identity and from the Cauchy-Schwarz inequality with $`|v_k|/\sqrt{4N}=1/2`$. ∎

**Lemma 2.** Consider the maps $`(g\psi)_j=i^{a_j}\psi_{\pi(j)}`$, or the same with $`\psi`$ conjugated first, where $`\pi`$ is a permutation and $`a_0=0`$. Exactly 96 of them permute the 16 rays $`\mathbb Cv_k`$. They include $`\mathrm{diag}(1,-1,1,-1)`$, $`\mathrm{diag}(1,1,-1,-1)`$ and complex conjugation, and for each $`m`$ a unitary one with $`(g\psi)_0=\psi_m`$. There are two unitary ones $`A,B`$ with $`AB=iBA`$ such that the 16 products $`A^aB^b`$, $`0\le a,b\le3`$, map $`v_1`$ to all 16 rays. For every such $`g`$, $`H(g\psi)=H(\psi)`$ and $`T(g\psi,g\phi)=T(\psi,\phi)`$.

*Proof.* Claim 1 enumerates all $`24\cdot64\cdot2`$ maps exactly, with entries stored as $`x^ei^k`$. The two invariances hold because $`g`$ is unitary or antiunitary, so it preserves $`|\langle\cdot|\cdot\rangle|`$, and it permutes the rays of the $`v_k`$, which all have the same norm. ∎

**Lemma 3 (reduced domain).** Every ray has an image under the 96 symmetries of the form $`(1,c_1,c_2,c_3)`$ with $`|c_j|\le1`$, $`\mathrm{Re}\,c_1\ge0`$, $`\mathrm{Im}\,c_1\ge0`$, $`\mathrm{Re}\,c_2\ge0`$.

*Proof.* Move a coordinate of largest modulus to position 0 and divide by it. Then $`|c_j|\le1`$. The map $`\mathrm{diag}(1,1,-1,-1)`$ changes the signs of $`c_2,c_3`$ and keeps $`c_1`$. The map $`\mathrm{diag}(1,-1,1,-1)`$ changes the signs of $`c_1,c_3`$ and keeps $`c_2`$. Conjugation changes the signs of the imaginary parts and keeps the real parts. So first make $`\mathrm{Re}\,c_1\ge0`$ with the second map, then $`\mathrm{Re}\,c_2\ge0`$ with the first, then $`\mathrm{Im}\,c_1\ge0`$ with conjugation. Each step keeps what was reached before. ∎

**Lemma 4 (informational power).** $`W=\ln16-H_{\min}`$.

*Proof.* Let an ensemble have weights $`q_i`$ and states $`\rho_i`$. The mutual information is $`H(Y)-\sum_iq_iH(Y|i)`$. Here $`H(Y)\le\ln16`$. The entropy of the outcomes is concave in the state, so $`H(Y|i)\ge H_{\min}`$. This gives $`W\le\ln16-H_{\min}`$. For the converse take a minimizer $`\phi`$ and the 16 states $`A^aB^b\phi`$ with equal weights. Each has entropy $`H_{\min}`$. Let $`\bar\rho`$ be their average. The powers $`A^4`$ and $`B^4`$ commute with $`A`$ and $`B`$, because $`i^4=1`$. The pair $`A,B`$ is irreducible on $`\mathbb C^4`$: on an invariant subspace, $`B`$ maps an eigenvector of $`A`$ with eigenvalue $`\alpha`$ to one with eigenvalue $`i\alpha`$, so $`A`$ has at least four different eigenvalues there. By Schur's lemma $`A^4`$ and $`B^4`$ are scalars, so conjugation by $`A`$ or $`B`$ permutes the 16 states and $`\bar\rho`$ commutes with $`A`$ and $`B`$. Hence $`\bar\rho=I/4`$. All outcome probabilities are then $`|v_k|^2/(4\cdot4N)=1/16`$, and $`H(Y)=\ln16`$. ∎

## 3. A quadratic lower bound on a ball

For $`z\in\mathbb C=\mathbb R^2`$ put $`F(z)=-|z|^2\ln|z|^2`$ and $`F(0)=0`$. Then $`H(\psi)=\sum_kF(z_k)`$.

**Lemma 5.** Let $`\psi_0`$ be a unit vector, $`z_k`$ its amplitudes and $`a_k=|z_k|`$. Let $`R\gt 0`$ and $`|\delta|\le R`$, such that $`\psi_0+\delta`$ is a unit vector. Put $`w_k=\langle v_k|\delta\rangle/\sqrt{4N}`$. Then

```math
H(\psi_0+\delta)\ \ge\ H(\psi_0)+\sum_k(-4\ln a_k-2)\,\mathrm{Re}(\bar z_kw_k)+\frac12\sum_k\Big[\big(-4\ln(a_k+\tfrac R6)-6\big)|w_k|^2+\frac{4\,(\mathrm{Im}\,\bar z_kw_k)^2}{(a_k+R/6)^2}\Big].
```

Terms of the first sum with $`a_k=0`$ are zero.

*Proof.* Fix $`k`$ and drop the index. If $`w=0`$ there is nothing to show. Let $`\rho=|z|`$, so $`F=-2\rho^2\ln\rho`$. As a function of $`\rho`$ its derivatives are $`f'=-4\rho\ln\rho-2\rho`$ and $`f''=-4\ln\rho-6`$. For $`z\ne0`$ the Hessian in $`\mathbb R^2`$ is $`f''rr^T+(f'/\rho)nn^T`$ with the radial unit vector $`r`$ and the tangential unit vector $`n`$. This equals $`(-4\ln\rho-6)I+4nn^T`$. The gradient is $`(-4\ln\rho-2)z`$, and it extends continuously by $`0`$ to $`z=0`$, so $`F`$ is $`C^1`$.

Let $`h(s)=F(z+sw)`$ for $`0\le s\le1`$. The segment meets $`0`$ for at most one $`s`$. Away from it $`h`$ is smooth, and near it $`|h''|`$ is at most a constant times $`1+|\ln|s-s_*||`$, which is integrable. So $`h'`$ is absolutely continuous and Taylor's formula holds with integral remainder, $`h(1)=h(0)+h'(0)+\frac12\int_0^12(1-s)h''(s)\,ds`$.

Put $`e=R/2`$. By Lemma 1, $`|w|\le e`$, so $`\rho(s)=|z+sw|\le a+se`$. The tangential component of $`w`$ at $`z+sw`$ has the square $`(\mathrm{Im}\,\overline{(z+sw)}w)^2/\rho(s)^2=(\mathrm{Im}\,\bar zw)^2/\rho(s)^2`$, because $`\mathrm{Im}(s\bar ww)=0`$. So

```math
h''(s)\ \ge\ \big(-4\ln(a+se)-6\big)|w|^2+4(\mathrm{Im}\,\bar zw)^2/(a+se)^2 .
```

For $`a=0`$ the last term is zero. The weight $`2(1-s)`$ is a probability density on $`[0,1]`$ with mean $`1/3`$. The function $`\ln(a+se)`$ is concave in $`s`$ and $`(a+se)^{-2}`$ is convex in $`s`$. Jensen's inequality bounds the average of the first by $`\ln(a+e/3)`$ from above and the average of the second by $`(a+e/3)^{-2}`$ from below. Finally $`e/3=R/6`$. Sum over $`k`$. ∎

**Constraints on $`\delta`$.** Let $`\psi`$ be a unit vector with angle $`\theta`$ to $`\psi_0`$. Choose its phase so that $`\langle\psi_0|\psi\rangle=\cos\theta\ge0`$, and put $`\delta=\psi-\psi_0`$. Then

```math
\mathrm{Im}\langle\psi_0|\delta\rangle=0,\qquad\mathrm{Re}\langle\psi_0|\delta\rangle=\cos\theta-1=-\tfrac12|\delta|^2,\qquad|\delta|^2=2(1-\cos\theta)=\frac{2\sin^2\theta}{1+\sqrt{1-\sin^2\theta}} .\tag{1}
```

The last expression increases with $`\sin\theta`$. If $`|\delta|\le R`$, then also $`(\mathrm{Re}\langle\psi_0|\delta\rangle)^2=\frac14|\delta|^4\le\frac14R^2|\delta|^2`$.

Identify $`\delta`$ with a vector of $`\mathbb R^8`$. Let $`u_0,u_1\in\mathbb R^8`$ represent $`\psi_0`$ and $`i\psi_0`$, so $`\mathrm{Re}\langle\psi_0|\delta\rangle=u_0\cdot\delta`$ and $`\mathrm{Im}\langle\psi_0|\delta\rangle=u_1\cdot\delta`$. Write the bound of Lemma 5 as $`H_0+g\cdot\delta+\frac12\delta^TA\delta`$.

**Lemma 6.** Let $`\psi_0,\psi,\delta,R`$ be as above with $`|\delta|\le R`$. Let $`\lambda\in\mathbb R`$, $`K\ge0`$, $`\mu\ge0`$, and put

```math
g'=g+\lambda u_0,\qquad A'=A+\lambda I+2K\,u_0u_0^T-\tfrac12KR^2I+100\,u_1u_1^T .
```

(i) $`H(\psi)\ge H_0+g'\cdot\delta+\frac12\delta^TA'\delta`$.
(ii) Let $`\tau\in\mathbb R`$. If the symmetric $`9\times9`$ matrix 
```math
M=\begin{pmatrix}A'+\mu I&g'\\g'^T&2(H_0-\tau)-\mu R^2\end{pmatrix}
```
 is positive definite, then $`H(\psi)\gt \tau`$.

*Proof.* (i) By (1) the three quantities $`\lambda(u_0\cdot\delta+\frac12|\delta|^2)`$ and $`50(u_1\cdot\delta)^2`$ and $`K((u_0\cdot\delta)^2-\frac14R^2|\delta|^2)`$ are zero, zero and at most zero. Adding them to the bound of Lemma 5 keeps it valid.
(ii) Apply $`M`$ to the vector $`(\delta,1)`$. This gives $`\delta^TA'\delta+\mu(|\delta|^2-R^2)+2g'\cdot\delta+2(H_0-\tau)\gt 0`$. Since $`\mu(|\delta|^2-R^2)\le0`$, half of the rest is at least the right side of (i) minus $`\tau`$, and it is positive. ∎

**Monotonicity.** Positive definiteness of $`M`$ follows from that of any matrix $`M'`$ with $`M-M'`$ positive semidefinite. So in $`M`$ the coefficients $`-4\ln(a_k+R/6)-6`$, the coefficients $`4/(a_k+R/6)^2`$, the coefficient of $`I`$ and the last diagonal entry may each be replaced by a lower bound, because $`|w_k|^2`$ and $`(\mathrm{Im}\,\bar z_kw_k)^2`$ are positive semidefinite forms. Also $`R`$ may be replaced by any larger number, because the hypotheses $`|\delta|\le R`$ still hold.

## 4. The local ball

**Lemma 7.** Let $`\hat\psi`$ be as in Section 1, $`r=0.0121`$, $`\kappa=0.07`$ and $`\varepsilon=10^{-30}`$. Let $`\psi_0`$ be a unit vector whose 8 real coordinates differ from those of $`\hat\psi`$ by at most $`\varepsilon`$. Let $`g'`$ be the vector of Lemma 6 with $`\lambda=-g\cdot u_0`$. Then $`H(\psi)\ge H(\psi_0)-|g'||\delta|+\kappa|\delta|^2`$ for all $`\psi`$ with $`T(\psi,\psi_0)\le r`$. For $`\psi_0=\hat\psi`$ one has $`|g'|\le8\cdot10^{-46}`$.

*Proof.* Use Lemma 6 (i) with $`R^2=2r^2/(1+\sqrt{1-r^2})`$ and $`K=1/0.0121`$. By (1), $`|\delta|\le R`$. Claim 2 shows with 50 digit interval arithmetic that $`A'-2\kappa I`$ is positive definite, for all $`\psi_0`$ in the box at once. The elimination without pivoting has only positive pivots, which is equivalent to positive definiteness. The same run encloses $`|g'|`$ at $`\hat\psi`$. ∎

**Lemma 8.** Assume that some global minimizer $`\psi'`$ of $`H`$ satisfies $`T(\psi',\hat\psi)\le0.012`$. Then there is a real unit vector $`\phi`$ with $`|\phi-\hat\psi|\lt \varepsilon`$ that is a global minimizer. For all $`\psi`$ with $`T(\psi,\hat\psi)\le0.012`$ one has $`H(\psi)\ge H_{\min}+\kappa\,T(\psi,\phi)^2`$. Moreover $`H(\hat\psi)-|g'|^2/(4\kappa)\le H_{\min}\le H(\hat\psi)`$, with $`g'`$ taken at $`\hat\psi`$.

*Proof.* Take the phase of $`\psi'`$ as in Section 3 with $`\psi_0=\hat\psi`$, and $`\delta=\psi'-\hat\psi`$. By Lemma 7, $`H(\hat\psi)\ge H(\psi')\ge H(\hat\psi)-|g'||\delta|+\kappa|\delta|^2`$. So $`|\delta|\le|g'|/\kappa\lt \varepsilon`$. The last inequality is tested in Claim 2. The minimum over $`|\delta|`$ of the right side is $`H(\hat\psi)-|g'|^2/(4\kappa)`$. This is the last statement.

Put $`\phi=\psi'`$. It lies in the box of Lemma 7. The function $`H`$ is $`C^1`$ on the unit sphere, so its derivative at the minimizer $`\phi`$ vanishes in all tangent directions. The vector $`g`$ at $`\phi`$ is the gradient of $`\sum_kF(z_k)`$ on $`\mathbb R^8`$. It is therefore a multiple of $`u_0`$, and $`g'=g-(g\cdot u_0)u_0=0`$. If $`T(\psi,\hat\psi)\le0.012`$, then $`T(\psi,\phi)\le0.012+T(\hat\psi,\phi)\le0.012+\varepsilon\lt r`$, since $`T(\hat\psi,\phi)\le|\hat\psi-\phi|`$. Lemma 7 at $`\psi_0=\phi`$ gives $`H(\psi)\ge H_{\min}+\kappa|\delta|^2`$, now with $`\delta`$ measured from $`\phi`$. Here $`|\delta|^2=2(1-\cos\theta)\ge1-\cos^2\theta=T(\psi,\phi)^2`$.

So $`\phi`$ is the only minimizing ray in this ball. The ball is mapped to itself by conjugation, because $`\hat\psi`$ is real. Hence the ray of $`\phi`$ is invariant under conjugation, so it contains a real unit vector. With the phase $`\langle\hat\psi|\phi\rangle\gt 0`$ chosen above, $`\phi`$ is that real vector. ∎

## 5. The cover

A cell is a box $`B\subset\mathbb R^6`$ of values $`(\mathrm{Re}\,c_1,\mathrm{Im}\,c_1,\mathrm{Re}\,c_2,\mathrm{Im}\,c_2,\mathrm{Re}\,c_3,\mathrm{Im}\,c_3)`$. The root box is $`[0,1]^3\times[-1,1]^3`$ in this order. It contains the reduced domain of Lemma 3. The certificate describes a tree. Each inner node is bisected along its longest side (the first one in case of a tie). The two halves cover the node, so the leaves cover the root box. Each leaf has one of three types.

**Lemma 9 (geometry).** Let $`c`$ be the centre of a cell, $`y=(1,c)`$, and $`c'`$ any point of the cell, $`y'=(1,c')`$. Then the angle $`\theta`$ between the rays satisfies $`\sin\theta\le|c-c'|/|y|\le\mathrm{rad}(B)/|y|`$, where $`\mathrm{rad}(B)`$ is half of the diagonal.

*Proof.* $`\sin\theta`$ is the distance from $`y'/|y'|`$ to the line $`\mathbb Cy`$, and it is also the distance from $`y/|y|`$ to the line $`\mathbb Cy'`$. The latter is at most $`|y-y'|/|y|=|c-c'|/|y|`$. ∎

Let $`\hat\psi_j=g_j\hat\psi`$, $`j=1,\dots,48`$, be the images of $`\hat\psi`$ under the 96 symmetries, one for each ray. Let $`U=2.379527317432`$.

* **Type 1 (bound).** For the leaf there is an index $`j`$ and a number $`\bar T\ge T(y,\hat\psi_j)+\sin\theta`$ (or $`\bar T=1`$), and $`M`$ of Lemma 6 is positive definite for $`\tau\geq U+\frac1{20}\bar T^2`$, $`\psi_0=y/|y|`$, $`R`$ from (1) and Lemma 9, and the stored $`\mu`$. By the triangle inequality for $`T`$, every state $`\psi`$ of the leaf has $`T(\psi,\hat\psi_j)\le\bar T`$. So $`H(\psi)\gt U+\frac1{20}T(\psi,\hat\psi_j)^2`$.
* **Type 2 (local).** $`T(\psi,\hat\psi_j)\le0.012`$ for some $`j`$ and all states $`\psi`$ of the leaf, by the same triangle inequality.
* **Type 3 (outside).** Some $`|c_j|\gt 1`$ in the whole leaf. The leaf contains no point of the reduced domain.

Claim 3 checks every leaf. The certificate has 718,624 leaves of type 1, 4,586 of type 2 and 6,058 of type 3.

## 6. Proof of Theorem 1

$`H`$ is continuous on a compact set, so a global minimizer exists. By Lemmas 2 and 3 it has an image $`\psi'`$ in the reduced domain, which is also a global minimizer. Its leaf is not of type 3. It is not of type 1, because there $`H\gt U\gt H(\hat\psi)\ge H_{\min}`$. So it is of type 2, and $`T(\psi',\hat\psi_j)\le0.012`$ for some $`j`$. Apply $`g_j^{-1}`$. This gives a global minimizer within $`0.012`$ of $`\hat\psi`$, and Lemma 8 applies. Claim 4 evaluates the enclosure of $`H_{\min}`$ from Lemma 8. This proves (a), and (e) follows with Lemma 4.

Put $`\phi_j=g_j\phi`$. Then $`T(\phi_j,\hat\psi_j)=T(\phi,\hat\psi)\le\varepsilon`$. Let $`\psi`$ be any state. Both sides of (c) are invariant under the symmetries, because these permute the rays $`\phi_j`$ (shown in the next paragraph). So let $`\psi`$ be in the reduced domain. If its leaf is of type 2, Lemma 8 and the symmetry $`g_j`$ give $`H(\psi)\ge H_{\min}+0.07\,T(\psi,\phi_j)^2`$. If its leaf is of type 1, then $`T(\psi,\phi_j)^2\le(T(\psi,\hat\psi_j)+\varepsilon)^2\le T(\psi,\hat\psi_j)^2+3\varepsilon`$ and

```math
H(\psi)\gt U+\tfrac1{20}T(\psi,\hat\psi_j)^2\ge U-\tfrac3{20}\varepsilon+\tfrac1{20}T(\psi,\phi_j)^2\gt H_{\min}+\tfrac1{20}T(\psi,\phi_j)^2 .
```

The last step uses $`U\gt H_{\min}+10^{-13}`$, which Claim 3 tests. This proves (c), and (c) shows that every minimizer is one of the rays $`\phi_j`$.

The symmetries form a group $`G`$ of maps of rays, because it is the set of all maps of the finite group of monomial maps with entries in $`\{\pm1,\pm i\}`$ (modulo scalars) that preserve a set of rays. The rays $`\hat\psi_j`$ are all images of $`\hat\psi`$, so $`G`$ permutes them. If $`g\hat\psi=\hat\psi_j`$ as rays, then $`g\phi`$ is a minimizer within $`\varepsilon`$ of $`\hat\psi_j`$, and by uniqueness in the ball it is $`\phi_j`$. So $`G`$ permutes the $`\phi_j`$, and they form one orbit. Claim 5 shows $`T(\hat\psi,\hat\psi_j)^2\gt 0.23`$ for all $`j`$ with $`\hat\psi_j\ne\hat\psi`$, with an excess much larger than $`4\varepsilon`$. By transitivity this holds for all pairs, so the 48 rays $`\phi_j`$ are different and (b) holds. The ray $`\phi`$ is fixed by conjugation $`C`$, so $`\phi_j`$ is fixed by the antiunitary symmetry $`g_jCg_j^{-1}`$.

For (d), Claim 6 encloses $`(H(\omega)-H_{\min})/T(\omega,\phi_j)^2`$ for the state $`\omega\propto(639616,-443806,-443806,-443806)`$ and the nearest $`\phi_j`$. The value is at most $`0.0616506`$. The errors from replacing $`\phi_j`$ by $`\hat\psi_j`$ are included with $`T(\omega,\phi_j)\ge T(\omega,\hat\psi_j)-\varepsilon`$. ∎

**Remark 1 (other SICs in dimension 4).** $`H_{\min}`$ and $`W`$ do not change when a unitary or antiunitary map is applied to all 16 vectors. By Lemma 2 the SIC of the question is covariant under a pair $`A,B`$ with $`AB=iBA`$. After multiplication by scalars $`A^4=B^4=I`$, and such an irreducible pair is unitarily equivalent to the standard shift and phase operators in dimension 4. So the SIC is equivalent to a standard Weyl-Heisenberg covariant one. Appleby (arXiv:quant-ph/0412001, section on dimension 4) shows that the extended Clifford group maps one such SIC to 16 different ones, and he quotes Renes, Blume-Kohout, Scott and Caves for the statement that there are only 16. If this count is used, Theorem 1 holds for all 16 covariant SICs in dimension 4, with the minimizers mapped accordingly. These are the SICs of the numerical study in arXiv:1402.0602. A preprint of X. Li (Zenodo 25644914, December 2026) claims that all SICs in dimension 4 are unitarily equivalent. If it is correct, Theorem 1 holds for every SIC in dimension 4. Theorem 1 itself uses neither statement.

**Remark 2 (best constant).** A numerical search suggests that the best constant in (c) is about 0.06165, reached near the state $`\omega`$. This is a numerical observation only.

## 7. The computation

**Lemma 10 (outward rounding).** Let $`r`$ be the double precision result, rounded to nearest, of one addition, subtraction, multiplication, division or square root with exact value $`t`$, without overflow. Let $`s`$ be the computed value of $`|r|\cdot2.3\cdot10^{-16}+10^{-300}`$. Then the computed values of $`r-s`$ and $`r+s`$ are a lower and an upper bound of $`t`$.

*Proof.* Let $`\mathrm{ulp}(r)`$ be the spacing of doubles just above $`|r|`$. Then $`|r-t|\le\frac12\mathrm{ulp}(r)`$. For normal $`r`$, $`\mathrm{ulp}(r)\le2^{-52}|r|\lt 2.2205\cdot10^{-16}|r|`$. The constant $`2.3\cdot10^{-16}`$ exceeds this by more than 3 percent, which covers the rounding errors in $`s`$. If the product in $`s`$ or $`r`$ itself is subnormal, the term $`10^{-300}`$ exceeds $`\mathrm{ulp}(r)`$. So $`s\ge\mathrm{ulp}(r)`$. The number $`r-\mathrm{ulp}(r)`$ is a double and rounding is monotone, so the computed $`r-s`$ is at most $`r-\mathrm{ulp}(r)\le t`$. The other case is symmetric. ∎

*Logarithm.* Write $`v=m2^e`$ with $`m\in[0.7071,1.4142]`$, exactly. Then $`\ln m=2f\sum_{j\ge0}u^j/(2j+1)`$ with $`f=(m-1)/(m+1)`$, $`u=f^2\leq0.0295`$. The program sums 13 terms with Lemma 10 and adds the bound $`1.1\cdot10^{-20}`$ for the rest to the upper end. The rest is at most $`u^{13}/(27(1-u))`$, which Claim 3 compares with this constant. The subtraction $`m-1`$ is exact.

*Small probabilities.* The amplitude of a cell centre may be zero or nearly zero. If the lower end of $`p_k`$ is below $`10^{-20}`$, the program uses $`0`$ as lower bound of $`-p\ln p`$ at that end. This is valid since $`0\leq p\lt 1`$. In general $`-p\ln p`$ is concave, so its minimum over an interval is at an end. For the gradient, $`|(-2\ln p-2)z|=-4\rho\ln\rho-2\rho`$ with $`\rho=\sqrt p`$. This is nonnegative and increasing for $`\rho\lt e^{-3/2}`$. So it is at most $`\sqrt{p^+}\,(-2\ln p^+)`$, where $`p^+`$ is the upper end. A cell with $`p^+\gt 10^{-6}`$ in this branch would be rejected.

*Cells.* All box corners are dyadic numbers with few binary digits. The program refuses sides below $`2^{-20}`$. So bisection, centres, half sides and the test for type 3 are exact in double precision. The pivots of the elimination of $`M`$ are enclosed with Lemma 10. If all nine lower ends are positive, $`M`$ is positive definite. The replacements by lower bounds are those of the paragraph on monotonicity. The multiplier $`\mu`$ comes from the certificate and is only tested for $`\mu\ge0`$. The numbers $`\lambda`$ and $`K=1/R`$ are plain doubles, and every real $`\lambda`$ and every $`K\ge0`$ is allowed. The index $`j`$ is chosen by an approximate computation, and every choice is allowed.

*Certificate data.* The program first checks the types. The codes must be unsigned bytes with values 0 (split), 1, 2 or 3, and the multipliers must be finite nonnegative 32 bit floats. The number of codes and of multipliers must match the tree exactly. So no node can be dropped, and every leaf is tested as type 1, 2 or 3.

*What is trusted.* IEEE 754 double arithmetic of numpy, with addition, subtraction, multiplication, division and square root rounded correctly to nearest (as on standard x86-64 and aarch64 builds), for the operations of Lemma 10, the interval arithmetic of mpmath with 50 digits, and Python integers. The search program `src/search.py` is not trusted and not needed for the check.

*Claims.* Claim 1 is Lemmas 1 and 2. Claim 2 is Lemma 7 with $`|g'|/\kappa\lt \varepsilon`$. Claim 3 is the cover. Claim 4 is the printed digits of (a) and (e). Claim 5 is the distance statement of (b), and it prints (c) as a consequence of Claims 1 to 3 and this proof. Claim 6 is (d). As a further test, Claim 3 recomputes the last pivot for 60 random cells with 50 digits from the formulas in complex form. The program also rejects ten wrong inputs.
