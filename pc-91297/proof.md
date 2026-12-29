# A uniform gap below 1/2 for the contrast of a radical pair with one free electron

## 1. Statement

Setting. Two electron spins with Pauli vectors $`\sigma,\sigma'`$, and $`N\ge1`$ nuclear spins one half with Pauli vectors $`\tau_j`$. For real $`3\times3`$ matrices $`B_j`$ and a unit vector $`n`$ put $`b=\sum_jB_j\tau_j`$ (three operators $`b_1,b_2,b_3`$ on the nuclei),

```math
H_n=\tfrac12[\sigma\cdot(n+b)+\sigma'\cdot n],\qquad h=\sum_j\mathrm{tr}(B_jB_j^T),\qquad M=2^N,\qquad P=(I-\sigma\cdot\sigma')/4 .
```

For $`k\gt 0`$,

```math
\Phi(n)=\frac kM\int_0^\infty e^{-kt}\,\mathrm{Tr}(Pe^{-itH_n}Pe^{itH_n})\,dt,\qquad \Delta=\max_n\Phi(n)-\min_n\Phi(n).
```

**Theorem.** For all $`N\ge1`$, all $`k\gt 0`$ and all real $`B_j`$ with $`h\gt 0`$,

```math
\frac12-\Delta\ \ge\ \frac{h}{400(1+h)^2}.
```

**Corollary (answer to the question: yes).** Let $`0\lt l\lt u\lt \infty`$. The function $`h\mapsto h/(1+h)^2`$ increases on $`(0,1]`$ and decreases on $`[1,\infty)`$, so its minimum on $`[l,u]`$ is at an endpoint. Hence $`\Delta\le1/2-\eta(l,u)`$ with

```math
\eta(l,u)=\frac1{400}\min\Big\{\frac{l}{(1+l)^2},\frac{u}{(1+u)^2}\Big\}\gt 0
```

for all finite $`N`$, all $`k\gt 0`$ and all $`B_j`$ with $`l\le h\le u`$.

**Notation.** $`z=k^2`$, $`s=1/h`$. $`T`$ is the normalised trace on the nuclei ($`T(1)=1`$). $`G_j=B_jB_j^T`$, $`G=\sum_jG_j`$, $`h_j=\mathrm{tr}\,G_j`$. $`g=\lambda_{\max}(G)/h\in[1/3,1]`$, $`e=1-g`$. The letter $`e`$ is always this number. For a symmetric $`3\times3`$ matrix $`D`$, $`e_2(D)=\frac12((\mathrm{tr}D)^2-\mathrm{tr}D^2)`$. Put

```math
\rho=\frac1{h^2}\Big(4\sum_{i\lt j}\mathrm{tr}(G_iG_j)+\sum_je_2(G_j)\Big)\ge0 .
```

On operators of the full space use $`\langle A,B\rangle=M^{-1}\mathrm{Tr}A^\dagger B`$ and $`|A|^2=\langle A,A\rangle`$. On nuclear operators $`|A|^2=T(A^\dagger A)`$. Then $`|P|=1`$. For nuclear operators and distinct sites, products of Pauli matrices are orthonormal for $`T`$.

**What was known.** The note of Zhang and Cui (the proposers of the question) contains the lower bound (3), the variational bound (4), the moment test (Lemma 2) and a plain sign test. It proves $`\Delta\lt 0.53249`$ for all $`N`$, and the uniform gap for $`N\le3`$, for tensors of rank at most one, for $`u\lt 1`$ and for $`\max_jh_j\to0`$. Those ingredients are proved again below so that the text is complete. The inequality for sign sums in Section 5 is also known in a stronger form (see there). New are the hybrid test of Section 3, its cost bounds in Section 4, the cover in Section 6, and the theorem.

## 2. Lower bound for the yield, and the variational bound for the loss

Let $`\mathcal L X=[H_n,X]`$. It is self-adjoint for $`\langle\cdot,\cdot\rangle`$. Put $`f(x)=z/(z+x^2)`$. The spectral weights of $`P`$ under $`\mathcal L`$ are symmetric under $`x\to-x`$ because $`P`$ is Hermitian, so integration of the exponential gives $`\Phi(n)=\langle P,f(\mathcal L)P\rangle`$ and

```math
1-\Phi(n)=\langle\mathcal LP,(z+\mathcal L^2)^{-1}\mathcal LP\rangle. \tag{1}
```

**Lemma 1.**

```math
\Phi(n)\ge\frac14+\frac1{4(1+h)}+\frac z{2(z+h)}. \tag{3}
```

*Proof.* Take a right-handed frame with third axis $`n`$. Put $`U_+=(\sigma_1+i\sigma_2)/\sqrt2`$, $`U'_+=(\sigma'_1+i\sigma'_2)/\sqrt2`$. Then $`\sigma\cdot\sigma'=\sigma_3\sigma'_3+U_+U_+'^\dagger+U_+^\dagger U_+'`$. Let $`H_A=\frac12\sigma\cdot(n+b)`$, $`L=[H_A,\cdot]`$, and let $`(\cdot,\cdot)`$ be the normalised trace inner product on the active electron and the nuclei. On the free electron $`\frac12[\sigma_3',U'_+]=U'_+`$, $`\frac12[\sigma_3',U_+'^\dagger]=-U_+'^\dagger`$, and $`I,\sigma'_3,U_+',U_+'^\dagger`$ are orthonormal for the normalised trace. Therefore

```math
4\Phi(n)=1+(\sigma_3,f(L)\sigma_3)+(U_+,f(L-1)U_+)+(U_+^\dagger,f(L+1)U_+^\dagger).
```

Since $`L(X^\dagger)=-(LX)^\dagger`$ and $`f`$ is even and real, the last term equals the third one.

Second term. $`f\ge0`$ and $`f(0)=1`$, so $`f(L)`$ is at least the projection onto $`\ker L`$. The operator $`C=2H_A=\sigma\cdot(n+b)`$ is in $`\ker L`$, $`(C,\sigma_3)=1`$, and $`(C,C)=T(\sum_a(n_a+b_a)^2)=1+h`$ (the part $`i\sigma\cdot(b\times b)`$ of $`C^2`$ has trace zero over the electron). So the second term is at least $`1/(1+h)`$.

Third term. $`(L-1)U_+=\frac12[\sigma\cdot b,U_+]`$. For a unit vector $`v`$, $`\frac12[\sigma\cdot b,\sigma\cdot v]=i\sigma\cdot(b\times v)`$, with squared norm $`h-v^TGv`$. Both commutators for $`v`$ along axes 1 and 2 are anti-Hermitian, so their inner product is real, and the cross term with the factor $`i`$ has real part zero. Hence $`|(L-1)U_+|^2=\frac12(2h-G_{11}-G_{22})=\frac12(h+n^TGn)\le h`$. As $`(U_+,U_+)=1`$ and $`y\mapsto z/(z+y)`$ is convex and decreasing on $`y\ge0`$, Jensen gives $`(U_+,f(L-1)U_+)\ge z/(z+h)`$. $`\square`$

**Variational bound.** By (1) and Cauchy–Schwarz, for every $`Y`$ with nonzero denominator,

```math
1-\Phi(n)\ge\frac{|\langle Y,\mathcal LP\rangle|^2}{z|Y|^2+|\mathcal LY|^2}. \tag{4}
```

**Block form.** Use the singlet $`|S\rangle`$ and the three triplets $`\sigma_a|S\rangle`$. From $`\sigma_a\sigma_c=\delta_{ac}+i\sum_d\epsilon_{acd}\sigma_d`$ and $`\sigma'_a|S\rangle=-\sigma_a|S\rangle`$,

```math
H_n=\begin{pmatrix}0&V^\dagger\\V&T_0\end{pmatrix},\qquad V=b/2,\qquad T_0=i(n+b/2)\times .
```

For three nuclear operators $`U=(U_1,U_2,U_3)^T`$ with $`U_a=U_a^\dagger`$ let

```math
Y_U=[\sigma\cdot U,P]=\begin{pmatrix}0&-U^\dagger\\U&0\end{pmatrix}.
```

Then $`\mathcal LP=Y_{b/2}`$, $`|Y_U|^2=2|U|^2`$ with $`|U|^2=\sum_aT(U_a^2)`$, $`\langle Y_U,\mathcal LP\rangle=\sum_aT(U_ab_a)`$, and

```math
|\mathcal LY_U|^2=|V^\dagger U+U^\dagger V|^2+\sum_{a,c}|V_aU_c+U_aV_c|^2+2|T_0U|^2. \tag{5}
```

**Time reversal.** Let $`\Theta`$ be the antiunitary on the nuclei with $`\Theta\tau_j\Theta^{-1}=-\tau_j`$. For every nuclear operator $`A`$, $`T(\Theta A\Theta^{-1})=\overline{T(A)}`$. If all $`U_a`$ are odd under $`\Theta`$ then

```math
|T_0U|^2=|n\times U|^2+\tfrac14|b\times U|^2, \tag{6}
```

because the cross term is $`\mathrm{Re}\,T((n\times U)^\dagger\cdot(b\times U))`$, a sum of traces of products of three odd operators. Such a trace equals minus its complex conjugate, so its real part is zero.

**Lemma 2 (moment test).**

```math
1-\Phi(n)\ge\frac h{2(z+1+(1+\rho)h)} .
```

*Proof.* Take $`U=b`$. The numerator is $`h^2`$. Let $`q=\sum_ab_a^2=h+2\sum_{i\lt j}(B_i\tau_i)\cdot(B_j\tau_j)`$. Then $`T(q^2)=h^2+4\sum_{i\lt j}\mathrm{tr}(G_iG_j)`$. In (5) the first term is $`T(q^2)`$, and the second is $`\sum_{a,c}T(b_cb_a^2b_c)=T(q^2)`$. By (6) the third is $`2|n\times b|^2+\frac12|b\times b|^2\le2h+\frac12|b\times b|^2`$. A component of $`b\times b`$ is a commutator, different sites commute, and for rows $`v,w`$ of $`B_j`$ one has $`[v\cdot\tau_j,w\cdot\tau_j]=2i(v\times w)\cdot\tau_j`$. So $`|b\times b|^2=4\sum_je_2(G_j)`$. The sum is at most $`2h^2(1+\rho)+2h`$, and $`z|Y|^2=2zh`$. $`\square`$

## 3. The hybrid test

Rotate the space axes (this changes $`B_j`$, $`n`$ by a common rotation and nothing else) so that $`e_1`$ is a unit top eigenvector of $`G`$. Put $`X=b_1`$ and $`x_j=|B_j^Te_1|\ge0`$. Choose unit vectors $`w_j`$ with $`B_j^Te_1=x_jw_j`$. The commuting operators $`w_j\cdot\tau_j`$ have joint eigenvalues $`\varepsilon\in\{\pm1\}^N`$, each with weight $`2^{-N}`$. In this basis $`X`$ is diagonal, $`X(\varepsilon)=\sum_jx_j\varepsilon_j`$, with $`\mathbb EX^2=gh\gt 0`$. Let

```math
F=\mathrm{sgn}(X),\quad \mathrm{sgn}(0)=0,\qquad U=(F,\ mb_2,\ mb_3),\qquad m\ge0 .
```

$`F`$ is an odd function of $`X`$, so $`U`$ is odd under $`\Theta`$. For $`c\in\{2,3\}`$ let $`y_{jc}=(B_jw_j)_c`$ and let $`t_j=\sum_{c=2,3}(|B_j^Te_c|^2-y_{jc}^2)\ge0`$. So $`b_c`$ is the sum of its diagonal part $`\beta_c(\varepsilon)=\sum_jy_{jc}\varepsilon_j`$ and of terms that flip exactly one sign $`\varepsilon_j`$. Write $`b_\perp^2=b_2^2+b_3^2`$ and

```math
Q(\varepsilon)=\langle\varepsilon|b_\perp^2|\varepsilon\rangle=\beta_2^2+\beta_3^2+\sum_jt_j,\qquad\mathbb EQ=eh .
```

**Lemma 3 (exact cost).** The numerator of (4) is $`(\mathbb E|X|+meh)^2`$, $`|U|^2=\mathbb EF^2+m^2eh`$, and

```math
|\mathcal LY_U|^2=2\mathbb EX^2F^2+\mathbb EF^2Q+m\big(2\,\mathbb E|X|Q+\delta\big)+m^2\big(2T(b_\perp^4)+\mathbb EX^2Q+\tfrac12|[b_2,b_3]|^2\big)+2|n\times U|^2,
```

```math
\delta=2\sum_jt_jx_j\,\mathbb E[\varepsilon_jF].
```

*Proof.* The first two statements are direct. For (5):

First term. $`V^\dagger U+U^\dagger V=XF+mb_\perp^2`$, with squared norm $`\mathbb EX^2F^2+2m\,\mathbb E|X|Q+m^2T(b_\perp^4)`$.

Second term. The entry $`(1,1)`$ is $`XF`$. For $`c=2,3`$ the entries $`(1,c)`$ and $`(c,1)`$ are $`\frac12(F+mX)b_c`$ and $`\frac12b_c(F+mX)`$, each with squared norm $`\frac14T((F+mX)^2b_c^2)`$. The entries with $`a,c\in\{2,3\}`$ are $`mb_ab_c`$, with total $`m^2T(b_\perp^4)`$. The total is $`\mathbb EX^2F^2+\frac12\mathbb E(F+mX)^2Q+m^2T(b_\perp^4)`$.

Third term. By (6) it is $`2|n\times U|^2+\frac12|b\times U|^2`$. The components of $`b\times U`$ are $`m[b_2,b_3]`$, $`b_3F-mXb_3`$, $`mXb_2-b_2F`$. Further

```math
|b_cF-mXb_c|^2=T(F^2b_c^2)+m^2T(X^2b_c^2)-2m\,\mathrm{Re}\,T(Fb_cXb_c).
```

Adding, the terms without $`m`$ are $`2\mathbb EX^2F^2+\mathbb EF^2Q`$, and the $`m^2`$ terms are as stated. The terms linear in $`m`$ are $`2\mathbb E|X|Q+\mathbb E|X|Q-\sum_c\mathrm{Re}\,T(Fb_cXb_c)`$. Let $`p_c(\varepsilon,\varepsilon')=2^{-N}|\langle\varepsilon|b_c|\varepsilon'\rangle|^2`$, a symmetric kernel. Then

```math
\mathbb E|X|Q-\sum_cT(Fb_cXb_c)=\sum_c\sum_{\varepsilon,\varepsilon'}F(\varepsilon)(X(\varepsilon)-X(\varepsilon'))p_c=\tfrac12\sum_c\sum_{\varepsilon,\varepsilon'}(F(\varepsilon)-F(\varepsilon'))(X(\varepsilon)-X(\varepsilon'))p_c .
```

Only flips of one sign contribute, and $`\sum_c|\langle\varepsilon|b_c|\varepsilon^{(j)}\rangle|^2=t_j`$ where $`\varepsilon^{(j)}`$ has the $`j`$-th sign reversed. (The part of $`b_c`$ on site $`j`$ orthogonal to $`w_j`$ is $`r\cdot\tau_j`$ with $`r\perp w_j`$, and its off-diagonal element has modulus $`|r|`$.) With $`X(\varepsilon)-X(\varepsilon^{(j)})=2x_j\varepsilon_j`$ this is $`\sum_jt_jx_j\mathbb E[(F(\varepsilon)-F(\varepsilon^{(j)}))\varepsilon_j]=2\sum_jt_jx_j\mathbb E[\varepsilon_jF]=\delta`$. $`\square`$

## 4. Bounds for the cost in terms of few numbers

Put $`a_j=x_j/\sqrt{gh}`$, so $`\sum a_j^2=1`$, and

```math
Z=\sum_ja_j\varepsilon_j,\quad R=(\mathbb E|Z|)^2\le1,\quad r=\sum_ja_j^4,\quad A=\sqrt{gR}=\mathbb E|X|/\sqrt h,\quad \theta=\max_j\frac{a_j\mathbb E[\varepsilon_jF]}{\mathbb E|Z|},\quad m=\mu/\sqrt h .
```

By Section 5, $`R\ge1/2`$. Each $`a_j\mathbb E[\varepsilon_jF]`$ is nonnegative ($`F`$ is nondecreasing in $`\varepsilon_j`$), and their sum is $`\mathbb E|Z|`$. So $`0\le\theta\le1`$. Also $`\mathbb E[\varepsilon_jF]\le1`$, so $`\theta\le\sqrt2\max_ja_j\le\sqrt2\,r^{1/4}`$.

**Lemma 4.** Let $`\kappa`$ be any number with $`\max(2+2\theta,2\sqrt2)\le\kappa\le4`$. Then

```math
z|Y_U|^2+|\mathcal LY_U|^2\le h\,c_0+2(1+z)w,\qquad c_0=1+g+\kappa Ae\mu+\mu^2e(1+5e),\quad w=1+\mu^2e .
```

*Proof.* Constant terms: $`F^2\le1`$ gives $`2\mathbb EX^2F^2+\mathbb EF^2Q\le2gh+eh=(1+g)h`$.

Linear terms. Let $`\bar t=\sum t_j`$ and $`\bar y=\mathbb E(\beta_2^2+\beta_3^2)`$, so $`\bar t+\bar y=eh`$. Since $`e_1`$ is an eigenvector of $`G`$, $`\sum_jx_jy_{jc}=\sum_je_c^TB_jB_j^Te_1=e_c^TGe_1=0`$. Hence

```math
\mathbb EX^2\beta_c^2=\sum_jx_j^2\sum_jy_{jc}^2+2\Big(\sum_jx_jy_{jc}\Big)^2-2\sum_jx_j^2y_{jc}^2\le gh\sum_jy_{jc}^2. \tag{7}
```

By Cauchy–Schwarz $`\mathbb E|X|(\beta_2^2+\beta_3^2)\le(\mathbb EX^2(\beta_2^2+\beta_3^2))^{1/2}\bar y^{1/2}\le\sqrt{gh}\,\bar y\le\sqrt2A\sqrt h\,\bar y`$, because $`A\ge\sqrt{g/2}`$. And $`\delta\le2\theta A\sqrt h\,\bar t`$. So $`2\mathbb E|X|Q+\delta\le A\sqrt h\,[(2+2\theta)\bar t+2\sqrt2\,\bar y]\le\kappa Aeh^{3/2}`$.

Quadratic terms. Let $`G^\perp_j`$ be the lower right $`2\times2`$ block of $`G_j`$ and $`G^\perp=\sum_jG_j^\perp`$, of trace $`eh`$. As in Lemma 2, $`T(b_\perp^4)=e^2h^2+4\sum_{i\lt j}\mathrm{tr}(G_i^\perp G_j^\perp)=e^2h^2+2\mathrm{tr}(G^\perp)^2-2\sum_j\mathrm{tr}(G_j^\perp)^2`$ and $`\frac12|[b_2,b_3]|^2=2\sum_j\det G_j^\perp\le\sum_j\mathrm{tr}(G_j^\perp)^2`$. So $`2T(b_\perp^4)+\frac12|[b_2,b_3]|^2\le2e^2h^2+4\mathrm{tr}(G^\perp)^2\le6e^2h^2`$. By (7), $`\mathbb EX^2Q\le geh^2`$. Together at most $`(6e^2+ge)h^2=e(1+5e)h^2`$.

Finally $`2|n\times U|^2+2z|U|^2\le2(1+z)|U|^2\le2(1+z)(1+\mu^2e)`$. $`\square`$

With $`\nu=A+\mu e`$ the numerator of (4) is $`h\nu^2`$. So, for every $`\mu\ge0`$,

```math
1-\Phi(n)\ge\frac{h\nu^2}{hc_0+2(1+z)w}. \tag{8}
```

**Lemma 5 (removal of $`z`$).** For every $`\mu\ge0`$,

```math
\frac{h\nu^2}{hc_0+2(1+z)w}+\frac z{2(z+h)}\ge\frac{h\nu^2}{hc_0+2w}=\frac{\nu^2}{c_0+2sw}.
```

*Proof.* Put $`D=hc_0+2w`$. The claim is $`4h\nu^2w(z+h)\le D(D+2wz)`$. It follows from $`2h\nu^2\le D`$ and $`4h^2\nu^2w\le D^2`$, thus from $`2\nu^2\le c_0`$ and $`2\nu\sqrt w\le c_0`$.

First, $`\nu^2+w=A^2+1+2Ae\mu+\mu^2(e^2+e)\le c_0`$, since $`A^2\le g`$, $`\kappa\ge2`$ and $`e^2+e\le e+5e^2`$. So $`2\nu\sqrt w\le\nu^2+w\le c_0`$. Next, $`c_0-2\nu^2\ge1+g-2A^2-(4-\kappa)Ae\mu+\mu^2e(1+3e)\ge e-2Ae\mu+\mu^2e(1+3e)`$, using $`A^2\le g`$ and $`\kappa\ge2`$. The discriminant of this quadratic in $`\mu`$ is $`4A^2e^2-4e^2(1+3e)\le0`$ because $`A\le1`$. So $`2\nu^2\le c_0`$. $`\square`$

**Lemma 6 (what remains to be shown).** For every $`\mu\ge0`$ put $`\mathcal T=4(1+s)\nu^2-c_0-2sw`$. Then

```math
\frac12-\Delta\ge\frac{\mathcal T}{4(1+s)(c_0+2sw)} .
```

*Proof.* Let $`n`$ maximise and $`n'`$ minimise $`\Phi`$. By (3) at $`n'`$, (8) at $`n`$ and Lemma 5, $`\Delta\le1-\frac{\nu^2}{c_0+2sw}-\frac14-\frac1{4(1+h)}`$. As $`\frac14-\frac1{4(1+h)}=\frac h{4(1+h)}=\frac1{4(1+s)}`$, $`\frac12-\Delta\ge\frac{\nu^2}{c_0+2sw}-\frac1{4(1+s)}`$, which is the claim. The parameters $`\mu`$, $`\kappa`$ depend on the couplings only and not on $`n`$. $`\square`$

## 5. The first absolute moment of a sign sum

**Lemma 7.** Let $`\sum_ja_j^2=1`$, $`R=(\mathbb E|\sum a_j\varepsilon_j|)^2`$, $`r=\sum a_j^4`$. Then $`R\ge\frac12`$, and if $`1-2r\ge0`$ then $`R\ge\frac12+\frac1{36}(1-2r)`$.

This lemma is not new. The first inequality is due to Szarek. For the second, Lemma 1, eq. (6) of arXiv:2610.07526 states, from Haagerup's bound and convexity, that $`\mathbb E|\sum a_j\varepsilon_j|\ge K(1/r)`$ for every unit vector, with the function $`K`$ below. Together with the estimate $`K(1/p)^2\ge\frac12+\frac{1-2p}{16}`$ for $`0\lt p\le\frac12`$, proved below, this gives the lemma at once, with $`\frac1{16}`$ in place of $`\frac1{36}`$. Linear stability in the distance from $`(e_1+e_2)/\sqrt2`$ is due to X. Fang and T. Wang, arXiv:2608.27908 (slope $`\frac1{20}`$ in the version we opened, while arXiv:2610.07526 reports $`\frac1{36}`$ from their version 1 for the range $`a_1+a_2\le1`$). The best slope is Theorem 1 of arXiv:2610.07526. Combining Haagerup's bound with $`\mathbb E|Z|\ge a_1`$, as we do in Case 2, is also reported there as the method of Fang and Wang. We give a direct proof of the weaker constant, which is enough here, so that the text does not depend on recent preprints.

*Proof.* We may assume $`a_1\ge a_2\ge\dots\ge a_n\gt 0`$. Put $`S=1-2r`$.

*Case 1, $`a_1^2\le1/2`$.* From $`|x|=\frac2\pi\int_0^\infty(1-\cos xt)t^{-2}dt`$ and independence, $`\mathbb E|Z|=\frac2\pi\int_0^\infty(1-\prod_j\cos a_jt)t^{-2}dt`$. With $`p_j=a_j^2`$, the weighted inequality of arithmetic and geometric means gives $`\prod_j|\cos a_jt|\le\sum_jp_j|\cos a_jt|^{1/p_j}`$. Hence $`\mathbb E|Z|\ge\sum_jp_jK(1/p_j)`$ with, after $`v=a_jt`$,

```math
K(q)=\frac2{\pi\sqrt q}\int_0^\infty\frac{1-|\cos v|^q}{v^2}dv .
```

Since $`\sum_{l\in\mathbb Z}(v+l\pi)^{-2}=\sin^{-2}v`$, the integral is $`\int_0^{\pi/2}(1-\cos^qv)\sin^{-2}v\,dv`$. Integration by parts with $`-\cot v`$ gives $`q\int_0^{\pi/2}\cos^qv\,dv`$ for $`q\geq2`$ (the boundary terms vanish). So

```math
K(q)=\frac2{\sqrt{\pi q}}\frac{\Gamma((q+1)/2)}{\Gamma(q/2)} .
```

Then $`K(2)=1/\sqrt2`$, $`K(q+2)^2/K(q)^2=(q+1)^2/(q(q+2))=(1-(q+1)^{-2})^{-1}`$ and $`K(q)\to\sqrt{2/\pi}`$. Iteration gives $`K(q)^2=\frac2\pi\prod_{l\ge0}(1-(q+2l+1)^{-2})`$. Every factor increases with $`q`$. Keeping the change of the factor $`l=0`$ only, for $`q=1/p\ge2`$,

```math
K(1/p)^2\ge\frac12\cdot\frac{1-p^2/(1+p)^2}{1-1/9}=\frac9{16}\,\frac{1+2p}{(1+p)^2}=\frac12+\frac{(1-2p)(1+4p)}{16(1+p)^2}\ge\frac12+\frac{1-2p}{16},
```

since $`(1+p)^2\le1+4p`$ for $`0\le p\le2`$. The function $`\sqrt{1/2+u/16}`$ is concave on $`[0,1]`$, so it is at least its chord $`\frac1{\sqrt2}+(\frac34-\frac1{\sqrt2})u`$. Summing with weights $`p_j`$, and $`\sum p_j(1-2p_j)=S`$,

```math
\mathbb E|Z|\ge\tfrac1{\sqrt2}+(\tfrac34-\tfrac1{\sqrt2})S,\qquad R\ge\tfrac12+(\tfrac{3\sqrt2}4-1)S\ge\tfrac12+\tfrac6{100}S . \tag{9}
```

Here $`S\ge0`$ automatically, since all $`p_j\le1/2`$.

*Case 2, $`a_1^2=\frac12+x`$ with $`0\lt x\le\frac12`$.* For real $`c`$ and a symmetric variable $`W`$ independent of $`\varepsilon_1`$, $`\mathbb E|c\varepsilon_1+W|=\mathbb E\max(|c|,|W|)`$. So $`\mathbb E|Z|\ge a_1`$ and $`R\ge\frac12+x\ge\frac12`$. Let $`S\ge0`$. Then $`x\lt \frac12`$ (for $`x=\frac12`$, $`r=1`$). Put $`v=\frac12-x=\sum_{j\ge2}a_j^2`$. As $`\mathbb E\max(|c|,|W|)`$ is nondecreasing in $`|c|`$, $`\mathbb E|Z|\ge\mathbb E|\sqrt v\,\varepsilon_1+\sum_{j\ge2}a_j\varepsilon_j|`$. The last sum has variance $`2v`$, and its normalised squared weights are $`\frac12`$ and $`a_j^2/(2v)\le\frac12`$. With $`r'=\sum_{j\ge2}a_j^4`$, (9) gives

```math
R\ge2v\Big(\frac12+\frac6{100}S'\Big),\qquad S'=1-2\Big(\frac14+\frac{r'}{4v^2}\Big)=\frac{v^2-r'}{2v^2} .
```

Now $`\frac S2=\frac12-(\frac12+x)^2-r'=\frac14-x-x^2-r'\le\frac14-x+x^2-r'=v^2-r'`$, so $`S'\ge S/(4v^2)\ge S`$. If $`x\ge S/36`$ then $`R\ge\frac12+\frac S{36}`$. If $`x\lt S/36`$ then, with $`0\le S\le1`$,

```math
R\ge\Big(1-\frac{2S}{36}\Big)\Big(\frac12+\frac{6S}{100}\Big)\ge\frac12+S\Big(\frac6{100}-\frac1{36}-\frac{12}{3600}\Big)\ge\frac12+\frac S{36}. \qquad\square
```

## 6. The cover

**Lemma 8.** (i) $`\rho\le2\,\mathrm{tr}G^2/h^2\le2(g^2+e^2)`$ and $`\rho\le2g`$. (ii) $`\rho\le2g^2+2e^2-\frac53g^2r`$. (iii) $`\rho\le2g^2(1-r)+2e^2+ge`$.

*Proof.* Scale to $`h=1`$. Expanding, $`\rho=2\mathrm{tr}G^2-\sum_jq_j`$ with $`q_j=\frac12(5\mathrm{tr}G_j^2-h_j^2)\ge0`$, because $`h_j^2\le3\mathrm{tr}G_j^2`$. The other two eigenvalues of $`G`$ have sum $`e`$, so $`\mathrm{tr}G^2\le g^2+e^2`$. Also $`\mathrm{tr}G^2\le g`$. This is (i). The entry $`(1,1)`$ of $`G_j`$ is $`x_j^2=ga_j^2=:d_j`$. The trace of its lower block is $`l_j\ge0`$, with $`\sum l_j=e`$. So $`\mathrm{tr}G_j^2\ge d_j^2+l_j^2/2`$ and $`q_j\ge2d_j^2-d_jl_j+\frac34l_j^2`$. Minimising over $`l_j`$ gives $`q_j\ge\frac53d_j^2`$, and $`\sum d_j^2=g^2r`$, which is (ii). Also $`q_j\ge2d_j^2-d_jl_j`$ and $`\sum d_jl_j\le ge`$ (each $`d_j\le g`$), which is (iii). $`\square`$

**The function $`\mathcal T`$.** For a factor $`\lambda=8-\kappa`$ choose

```math
\mu=\frac{\lambda A}{2(1+e)},\qquad\text{and put } \pi_0=\frac{\lambda e}{2(1+e)} ,
```

so that $`\mu e=\pi_0A`$. Substitution gives

```math
\mathcal T=A^2\Big[4+\frac{\lambda^2e}{4(1+e)}\Big]-1-g+s\Big\{A^2\Big[4(1+\pi_0)^2-\frac{2\pi_0^2}e\Big]-2\Big\}. \tag{10}
```

(For the $`s`$-free part, $`4\nu^2-c_0=4A^2-1-g+\lambda Ae\mu-\mu^2e(1+e)`$. For the part with $`s`$, use $`\mu^2e=\pi_0^2A^2/e`$. At $`e=0`$ read $`\pi_0^2/e`$ as $`0`$.)

**Case A, $`\rho\le1+\frac s2`$.** By Lemmas 1 and 2, and with $`v=1+\rho\ge1`$,

```math
\frac h{2(1+vh)}-\frac h{2(z+1+vh)}=\frac{hz}{2(1+vh)(z+1+vh)}\le\frac z{2(z+h)},
```

because $`h(z+h)\le(1+vh)(z+1+vh)`$. So

```math
\frac12-\Delta\ge\frac h{2(1+vh)}-\frac h{4(1+h)}=\frac{h[1+(1-\rho)h]}{4(1+h)(1+vh)}\ge\frac h{8(1+h)(\frac32+2h)}=\frac h{4(1+h)(3+4h)}\ge\frac h{16(1+h)^2} .
```

From now on $`\rho\gt 1+\frac s2`$. By Lemma 8 (i), $`g\gt \frac12`$, so $`e\lt \frac12`$, and $`s\lt 2`$.

**Case B, $`\frac12\lt g\le\frac34`$.** By Lemma 8 (i), $`\rho\le2(g^2+e^2)\le\frac54`$ (convexity in $`g`$, endpoints $`\frac12`$ and $`\frac34`$). So $`s\lt \frac12`$, that is $`h\gt 2`$. By Lemma 8 (ii) and $`\rho\gt 1`$, with $`2g^2+2(1-g)^2-1=(2g-1)^2`$,

```math
r\lt \frac35\Big(\frac{2g-1}g\Big)^2=\frac35y^4,\qquad y:=\Big(\frac{2g-1}g\Big)^{1/2}\in(0,\sqrt{2/3}] .
```

So $`\theta\le\sqrt2(3/5)^{1/4}y`$ and $`2\theta\le2.49\,y`$, because $`64\cdot\frac35\le2.49^4`$. Let $`\kappa=\max(2+2\theta,2\sqrt2)\leq 4`$ and $`\lambda=8-\kappa`$. Then $`\lambda\ge\min(6-2.49y,\ 8-2\sqrt2)`$ and $`\lambda\le8-2\sqrt2\lt 5.2`$.

*Size of $`\lambda`$.* $`\lambda\ge3.96`$, since $`2.49\sqrt{2/3}\le2.04`$ and $`2\sqrt2\leq 4.04`$. Moreover $`\lambda^2\ge24-16y^2+1.9`$. For the first alternative this is $`12-1.9-29.88y+(2.49^2+16)y^2\ge0`$, a quadratic with negative discriminant. For the second, $`(8-2\sqrt2)^2=72-32\sqrt2\geq25.9`$. Note $`24-16y^2=8(2-g)/g=8(1+e)/g`$.

*The part without $`s`$.* The bracket in (10) is positive and $`A^2=gR\ge g/2`$, so this part is at least

```math
2g+\frac{g\lambda^2e}{8(1+e)}-1-g\ \ge\ -e+\frac e{1+e}\Big(1+e+\frac{1.9g}8\Big)=\frac{0.2375\,ge}{1+e}\ge0.2375\cdot0.15=0.035625,
```

where $`ge/(1+e)\ge0.15`$ on $`e\in[\frac14,\frac12]`$.

*The part with $`s`$.* The bracket $`4(1+\pi_0)^2-2\pi_0^2/e`$ is positive on the range below, since by the following computation $`\frac g2`$ times it is at least $`2`$. So it is enough to take $`A^2=g/2`$, that is, to show $`\varphi(\pi_0)=2g(1+\pi_0)^2-g\pi_0^2/e-2\ge0`$. By $`3.96\le\lambda\le6`$, $`\pi_0\in[1.98\frac e{1+e},3\frac e{1+e}]`$. On this range $`\varphi'(\pi_0)=2g[2(1+\pi_0)-\pi_0/e]\ge0`$, because $`\pi_0(1-2e)\le3e\frac{1-2e}{1+e}\le2e`$ for $`e\ge\frac18`$. So $`\varphi(\pi_0)\ge\varphi(1.98\frac e{1+e})`$, and this is nonnegative on $`[\frac14,\frac12]`$ by the polynomial inequality B6 below.

So $`\mathcal T\ge0.035625`$. Upper bounds: $`A^2\le g`$, $`\kappa\lambda\le16`$, $`\lambda/2\le2.6`$, so

```math
c_0\le2-e+\frac{8ge}{1+e}+\frac{2.6^2ge(1+5e)}{(1+e)^2}\le6,\qquad w\le1+\frac{2.6^2ge}{(1+e)^2}\le1+\frac{2.6^2}8\le1.85 .
```

(Here $`(1+e)^2-8ge=(1-3e)^2\ge0`$.) With $`s\lt \frac12`$, $`c_0+2sw\le7.85`$. By Lemma 6 and $`1+h\ge3`$,

```math
\frac12-\Delta\ge\frac{0.035625}{4\cdot7.85}\cdot\frac h{1+h}\ge\frac h{400(1+h)^2},\quad\text{as }400\cdot3\cdot0.035625=42.75\ge31.4 .
```

**Case C, $`g\ge\frac34`$.** Now $`e\le\frac14`$. Take $`\kappa=4`$, $`\lambda=4`$, $`\mu=2A/(1+e)`$, $`\pi_0=2e/(1+e)`$. In (10) the bracket without $`s`$ is $`4+\frac{4e}{1+e}\ge4`$. The $`s`$-coefficient at $`A^2=g/2`$, times $`(1+e)^2`$, is $`2g(1+3e)^2-2(1+e)^2-4ge=2e(1+4e-9e^2)\ge0`$, so the bracket with $`s`$ is positive and the $`s`$-part is nonnegative for all $`A^2\ge g/2`$. Therefore

```math
\mathcal T\ge2g+\frac{2ge}{1+e}-1-g+4g\Big(R-\frac12\Big)=\frac{e(1-3e)}{1+e}+4g\Big(R-\frac12\Big)\ge\frac e5+3\Big(R-\frac12\Big).
```

By Lemma 8 (iii), $`1+\frac s2\lt \rho\le2(1-r)+2e^2+e(1-e)\le2-2r+\frac54e`$, so $`1-2r\gt \frac s2-\frac54e`$. If $`\frac s2-\frac54e\ge0`$, Lemma 7 gives

```math
\mathcal T\ge\frac e5+\frac3{36}\Big(\frac s2-\frac54e\Big)\ge\frac s{24},
```

as $`\frac15\ge\frac5{48}`$. If $`\frac s2-\frac54e\lt 0`$ then $`e\gt \frac25s`$ and $`\mathcal T\ge\frac e5\ge\frac{2s}{25}\ge\frac s{24}`$.

Upper bounds: with $`A^2\le g`$,

```math
c_0\le2-e+\frac{8ge}{1+e}+\frac{4ge(1+5e)}{(1+e)^2}\le4.1,\qquad w\le1+\frac{4ge}{(1+e)^2}\le\frac32 .
```

By Lemma 6, with $`s=1/h`$,

```math
\frac12-\Delta\ge\frac{s/24}{4(1+s)(4.1+3s)}=\frac h{96(1+h)(4.1h+3)}\ge\frac h{400(1+h)^2}.
```

**Polynomial inequalities used.** They are checked in exact rational arithmetic by `verify.py`, by nonnegative Bernstein coefficients after subdivision (labels as printed there).

- C1: $`5(1-3e)\ge1+e`$ on $`[0,\frac14]`$, times $`e`$.
- C2: $`2g(1+3e)^2-2(1+e)^2-4ge\ge0`$ on $`[0,\frac14]`$.
- C3: the bound $`c_0\le4.1`$ on $`[0,\frac14]`$.
- BC: $`(1+e)^2-8(1-e)e=(1-3e)^2`$.
- B1: $`10.1-29.88y+(2.49^2+16)y^2\ge0`$ on $`[0,1]`$.
- B2, B3, B8: the numerical constants of Case B.
- B4: $`e(1-e)\ge0.15(1+e)`$ on $`[\frac14,\frac12]`$.
- B5: $`8e-1\ge0`$ on $`[\frac14,\frac12]`$.
- B6: $`(1-e)[2(1+2.98e)^2-1.98^2e]-2(1+e)^2\ge0`$ on $`[\frac14,\frac12]`$.
- B7: the bound $`c_0\le6`$ on $`[\frac14,\frac12]`$.

## 7. End of the proof

Cases A, B and C cover all couplings with $`h\gt 0`$: either $`\rho\le1+\frac s2`$, or $`g\gt \frac12`$ and then $`g\le\frac34`$ or $`g\ge\frac34`$. In each case $`\frac12-\Delta\ge\frac h{400(1+h)^2}`$. This is the Theorem, and the Corollary follows. $`\blacksquare`$

## 8. Remarks

1. *Why the plain sign test was not enough.* For $`\mu=0`$ the condition $`\mathcal T\gt 0`$ reads $`4(1+s)gR\gt 1+g+2s`$. For large $`h`$ this needs $`R\gt \frac12+\frac{1-g}{4g}`$, and Szarek's bound $`R\ge\frac12`$ does not give it. The term $`\mu(b_2,b_3)`$ earns a gain linear in $`e`$. Take $`\kappa=\lambda=4`$ and only $`R\ge\frac12`$. Then the part of (10) without $`s`$ is at least $`-e+\frac{2ge}{1+e}=\frac{e(1-3e)}{1+e}`$, which is positive for $`0\lt e\lt \frac13`$, that is for $`\frac23\lt g\lt 1`$. The part with $`s`$ is at least $`\frac{2se(1+4e-9e^2)}{(1+e)^2}\ge0`$ there. So for $`\frac23\lt g\lt 1`$ the hybrid test needs neither stability nor a condition on $`\rho`$ to give a strict inequality (the margin is not uniform as $`e\to0`$). For $`g\le\frac23`$ the proof uses that $`\rho\gt 1`$ limits $`\max_ja_j`$, as in Case B. This remark is not used in the proof.
2. *The gap must vanish as $`h\to0`$.* The one-nucleus example $`B_1=\mathrm{diag}(0,0,t)`$ with $`t^2\ll k\ll t\to0`$ has contrast tending to $`\frac12`$. So no positive constant independent of $`h`$ is possible.
3. *What stays open.* The constant $`400`$ and the order $`h/(1+h)^2`$ are not claimed to be best. In particular it is not decided here if the gap stays positive as $`h\to\infty`$. Models with a second coupled electron, exchange or dipolar terms, unequal rates or relaxation are not covered.
