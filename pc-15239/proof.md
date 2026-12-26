# Edge universality of the mean eigenvalue density for complex symmetric matrices

## 0. Setting, result, conventions

**Model.** $`X=X^T`$ is $`N\times N`$. The entries $`X_{ab}`$, $`a\le b`$, are independent and centered. For $`a\lt b`$ they have a common law with $`E|X_{ab}|^2=1/N`$ and $`E X_{ab}^2=0`$. The diagonal entries have a common law with $`E|X_{aa}|^2=v/N`$ and $`E X_{aa}^2=u/N`$, where $`v`$ and $`|u|\le v`$ are bounded. Light-tailed is taken to mean that all moments are bounded uniformly in $`N`$: $`E|\sqrt N X_{ab}|^p\le\mu_p`$ for all $`p`$, with $`\mu_p`$ independent of $`N`$. No density, no symmetry of the law and no matching of third or fourth moments is assumed. The laws may depend on $`N`$. Eigenvalues are $`\lambda_1,\dots,\lambda_N`$.

The Gaussian reference $`X^G`$ has density proportional to $`\exp(-N\mathrm{Tr}XX^*/2)`$. It belongs to the model with $`v=2`$, $`u=0`$.

For $`|z_0|=1`$ and $`f\in C_c^2(\mathbb C)`$ put $`f_{z_0}(z)=f(\sqrt N(\bar z_0z-1))`$.

**Theorem 1.** For every $`\xi\gt 0`$ there is $`C`$, depending on $`\xi`$, $`f`$ and the numbers $`\mu_p`$, such that for all $`N`$ and all $`|z_0|=1`$

```math
\Big|E\sum_i f_{z_0}(\lambda_i(X))-E\sum_i f_{z_0}(\lambda_i(X^G))\Big|\le C N^{-1/16+\xi}.
```

**Theorem 2.** Let $`\Theta(s)=\frac14\mathrm{erfc}(\frac s{\sqrt2})+\frac1{2\sqrt2}\mathrm{erfc}(-\frac s2)\big[e^{-s^2/4}-\sqrt{\tfrac\pi2}\,\tfrac s2e^{s^2/4}\mathrm{erfc}(\tfrac s{\sqrt2})\big]`$. For every continuous $`f`$ with compact support

```math
\lim_{N\to\infty}E\sum_if_{z_0}(\lambda_i(X))=\frac1\pi\int_{\mathbb C}f(w)\,\Theta(2\,\mathrm{Re}\,w)\,d^2w .
```

Theorem 1 is proved here. Theorem 2 is Theorem 1 together with the exact finite $`N`$ density of the Gaussian ensemble, which is due to Akemann, Fyodorov and Savin (arXiv 2511.21643, eq. (9)) and is quoted.

**Conventions.** $`C,c\gt 0`$ are constants that may change from line to line. They depend only on the numbers $`\mu_p`$ and on fixed parameters. $`N`$ is large. An event has *very high probability* if its complement has probability at most $`C_DN^{-D}`$ for every $`D`$. For nonnegative $`A,B`$ (random or not) we write $`A\prec B`$ if for every $`\xi\gt 0`$ the inequality $`A\le N^\xi B`$ has very high probability, uniformly in all parameters. If $`A\le N^{C}`$ always (or $`E A^2\le N^C`$) and $`A\prec B`$ with deterministic $`B\ge N^{-C}`$, then $`EA\le N^{\xi}B`$ for large $`N`$. We use this without comment. All random quantities below with $`\eta\ge N^{-2}`$ have such polynomial bounds. A bound $`\prec`$ that holds for each point of a parameter domain of polynomial size holds simultaneously on the domain if both sides are Lipschitz with polynomial constants. This follows from a union bound over a grid of spacing $`N^{-C}`$.

**Notation.** $`Y=X-z`$, $`r=|z|`$, $`R_0=10`$. 
```math
H=\begin{pmatrix}0&Y\\Y^*&0\end{pmatrix}=W-Z
```
 with 
```math
W=\begin{pmatrix}0&X\\X^*&0\end{pmatrix}
```
, 
```math
Z=\begin{pmatrix}0&z\\\bar z&0\end{pmatrix}.
```
$`G=G(z,w)=(H-w)^{-1}`$ for $`\mathrm{Im}\,w\gt 0`$, with $`N\times N`$ blocks $`G_{ij}`$. Indices of the second block are written $`\hat a=a+N`$. We often take $`w=i\eta`$, $`\eta\gt 0`$. The singular values of $`Y`$ are $`\sigma_1,\dots,\sigma_N`$, and the eigenvalues of $`H`$ are $`\pm\sigma_i`$. $`R=(Y^*Y+\eta^2)^{-1}`$, $`\tilde R=(YY^*+\eta^2)^{-1}`$,

```math
h_\eta(z)=\log\det(Y^*Y+\eta^2)=\sum_i\log(\sigma_i^2+\eta^2),\quad h_0(z)=2\log|\det(X-z)|,\quad t(z,\eta)=\frac\eta N\mathrm{Tr}R=\frac1N\sum_i\frac{\eta}{\sigma_i^2+\eta^2},\quad\tau=t+\eta .
```

$`\eta_1=N^{-3/4}`$. $`\langle A\rangle=\frac1{2N}\mathrm{Tr}A`$ for $`2N\times2N`$ matrices.

## 1. Exact identities

**Lemma 1.1.** (a) $`G_{11}=w(YY^*-w^2)^{-1}`$, $`G_{22}=w(Y^*Y-w^2)^{-1}`$, $`G_{12}=Y(Y^*Y-w^2)^{-1}`$, $`G_{21}=(Y^*Y-w^2)^{-1}Y^*`$. (b) $`G_{22}^T=G_{11}`$. (c) With $`m=m(z,w)=\frac1N\mathrm{Tr}G_{11}=\frac1N\mathrm{Tr}G_{22}`$ we have $`m(z,i\eta)=it(z,\eta)`$. (d) $`\eta\,t`$ and $`\eta\,\mathrm{Im}\,G_{xx}(i\eta)`$ are nondecreasing in $`\eta`$, and $`t/\eta`$ is nonincreasing.

*Proof.* (a) $`(H-w)(H+w)=H^2-w^2`$ is block diagonal with blocks $`YY^*-w^2`$ and $`Y^*Y-w^2`$. (b) $`Y^T=Y`$, so $`\bar Y=Y^*`$ and $`(Y^*Y)^T=Y^T\bar Y=YY^*`$. (c) $`YY^*`$ and $`Y^*Y`$ have the same eigenvalues. (d) By the spectral theorem these are sums of nonnegative multiples of $`\eta^2/(\lambda^2+\eta^2)`$, respectively $`1/(\sigma^2+\eta^2)`$. $`\square`$

Define

```math
Q(z,w)=\frac1N\mathrm{Tr}XG_{21}(z,w)+m(z,w)^2 .
```

**Lemma 1.2 (basic equation).** At $`w=i\eta`$, with $`\partial_z=\frac12(\partial_x-i\partial_y)`$,

```math
\partial_\eta h_\eta=2Nt,\qquad z\,\partial_zh_\eta=N\big(1-\eta t-t^2-Q(z,i\eta)\big).
```

Hence for $`\ell=h_\eta/(2N)`$ and $`s=\log r`$ at fixed angle

```math
\partial_\eta\ell=t,\qquad \partial_s\ell=1-\eta t-t^2-\mathrm{Re}\,Q,\tag{1.1}
```

and the angular derivative is $`\partial_\theta h_\eta=2N\,\mathrm{Im}\,Q`$.

*Proof.* $`\partial_\eta h_\eta=2\eta\mathrm{Tr}R`$. Since $`\partial_zY=-1`$ and $`\partial_zY^*=0`$, $`\partial_zh_\eta=\mathrm{Tr}R\,\partial_z(Y^*Y)=-\mathrm{Tr}RY^*=-\mathrm{Tr}G_{21}`$. The $`(1,1)`$ block of $`HG=1+wG`$ is $`YG_{21}=1+wG_{11}`$. So $`\frac1N\mathrm{Tr}XG_{21}=1+wm+\frac zN\mathrm{Tr}G_{21}`$. At $`w=i\eta`$ this reads $`Q+t^2=1-\eta t-\frac1Nz\partial_zh_\eta`$. For real $`h`$, $`r\partial_rh=2\mathrm{Re}\,z\partial_zh`$ and $`\partial_\theta h=-2\mathrm{Im}\,z\partial_zh`$. $`\square`$

Equation (1.1) is a Hamilton-Jacobi equation for $`\ell`$ in the variables $`(s,\eta)`$ with a small error $`Q`$. Differentiating the second equation in $`\eta`$ and using the first one,

```math
\partial_st+(2t+\eta)\,\partial_\eta t=-t+q,\qquad q(z,\eta)=-\partial_\eta\mathrm{Re}\,Q(z,i\eta).\tag{1.2}
```

**Lemma 1.3 (characteristics).** Fix the angle of $`z`$. Let $`s\mapsto\eta(s)`$ solve $`\eta'=2t+\eta`$, where $`t=t(e^se^{i\theta},\eta(s))`$. Along this curve, with $`\Phi=t(r^2-1+\tau^2)-\eta`$,

```math
t'=-t+q,\qquad\tau'=\tau+q,\qquad\Phi'=\Phi+q\,(r^2-1+\tau^2+2t\tau).
```

*Proof.* The first equation is (1.2). Then $`\tau'=-t+q+2t+\eta=\tau+q`$. Write $`\Phi=t(r^2+\tau^2)-\tau`$. With $`(r^2)'=2r^2`$ we get $`\Phi'=(-t+q)(r^2+\tau^2)+t(2r^2+2\tau^2+2\tau q)-\tau-q=t(r^2+\tau^2)-\tau+q(r^2+\tau^2+2t\tau-1)`$. $`\square`$

Finally put $`D_0=WG+mG`$. Since $`WG=(H+Z)G=1+wG+ZG`$, we have $`D_0=1+(w+m+Z)G`$, that is

```math
G=M(1-D_0),\qquad M=-(w+m+Z)^{-1}.\tag{1.3}
```

At $`w=i\eta`$, $`w+m=i\tau`$ and $`M=\dfrac{i\tau-Z}{r^2+\tau^2}`$, because $`Z^2=r^2`$. Taking $`\langle\cdot\rangle`$ in (1.3) at $`w=i\eta`$, and using $`\langle Z\rangle=0`$, gives $`it(r^2+\tau^2)=i\tau-\langle(i\tau-Z)D_0\rangle`$, so

```math
\Phi=-\tau\langle D_0\rangle-i\langle ZD_0\rangle .\tag{1.4}
```

## 2. The stochastic input

Let $`\tilde W`$ be an independent copy of $`W`$, $`S[A]=\tilde E\,\tilde WA\tilde W`$ and $`D=WG+S[G]G`$.

**Lemma 2.1.** $`S[G]=m+T`$ with

```math
T_{11}=\tfrac1NG_{11}+\tfrac{v-2}N\mathrm{diag}G_{11},\quad T_{22}=\tfrac1NG_{22}+\tfrac{v-2}N\mathrm{diag}G_{22},\quad T_{12}=\tfrac uN\mathrm{diag}G_{21},\quad T_{21}=\tfrac{\bar u}N\mathrm{diag}G_{12}.
```

In particular $`D=D_0+TG`$.

*Proof.* The hypotheses give $`E X_{ac}\bar X_{bd}=\frac1N(\delta_{ab}\delta_{cd}+\delta_{ad}\delta_{cb})+\frac{v-2}N\delta_{a=b=c=d}`$ and $`E X_{ac}X_{db}=\frac uN\delta_{a=b=c=d}`$. So for a matrix $`A`$, $`E XAX^*=\frac1N(\mathrm{Tr}A+A^T)+\frac{v-2}N\mathrm{diag}A`$, the same formula holds for $`E X^*AX`$, and $`E XAX=\frac uN\mathrm{diag}A`$, $`E X^*AX^*=\frac{\bar u}N\mathrm{diag}A`$. The blocks of $`S[G]`$ are $`E XG_{22}X^*`$, $`E XG_{21}X`$, $`E X^*G_{12}X^*`$, $`E X^*G_{11}X`$. Use Lemma 1.1(b). $`\square`$

For random variables and matrices let $`\|\xi\|_p=(E|\xi|^p)^{1/p}`$ and $`\|A\|_p=\sup\|\langle x,Ay\rangle\|_p`$, the supremum over deterministic unit vectors.

**Theorem 2.2 (Erdős, Krüger, Schröder, arXiv 1705.10661, Theorem 4.1 and Appendix C).** There are $`C_*`$ and $`\mu\gt 0`$ such that for all $`p\ge1`$, $`\varepsilon\gt 0`$ there is $`q`$ with the following property. For all $`|z|\le R_0`$, $`\mathrm{Im}\,w\ge N^{-1}`$, $`|w|\le C`$, all deterministic unit vectors $`x,y`$ and all deterministic $`B`$ with $`\|B\|\le1`$,

```math
\|\langle x,Dy\rangle\|_p\le C_{\varepsilon,p}N^\varepsilon\sqrt{\frac{\|\mathrm{Im}\,G\|_q}{N\,\mathrm{Im}\,w}}\,\mathcal G,\qquad \|\langle BD\rangle\|_p\le C_{\varepsilon,p}N^\varepsilon\frac{\|\mathrm{Im}\,G\|_q}{N\,\mathrm{Im}\,w}\,\mathcal G,\qquad\mathcal G=(1+\|G\|_q)^{C_*/\mu}\Big(1+\frac{\|G\|_q}{N^\mu}\Big)^{C_*p/\mu}.
```

*Form of the bounds in the source.* Theorem 4.1 there is stated under Assumptions (A) (bounded $`\|A\|`$), (B) (finite moments) and (D) (decay of higher correlations) for $`H=A+\mathcal N^{-1/2}\mathcal W`$ of size $`\mathcal N`$ with $`A`$ deterministic. Flatness (E) is not assumed. Its two bounds (4.1a) and (4.1b) carry the prefactors $`1+\|\kappa\|_2^{iso}+\|\kappa\|^{iso}_{\le R}`$ and $`1+\|\kappa\|_2^{iso}+\|\kappa\|^{av}_{\le R}`$ with $`R=4p/\mu`$, and (4.1b) also carries a factor $`\langle w\rangle`$, which is of the size $`1+|w|`$. For $`|w|\le C`$ this factor is bounded. The prefactors are bounded by a constant depending on $`p`$ by the next lemma. So all three are absorbed in $`C_{\varepsilon,p}`$, and the bounds take the form stated above.

Here $`\mathcal N=2N`$, $`A=-Z`$ with $`\|Z\|=r\le R_0`$, and $`\mathcal W=\sqrt{2N}W`$. So (A) and (B) hold. For complex Hermitian $`\mathcal W`$ the norms are applied to the cumulants of the real and imaginary parts (Appendix C there, (C.3) and Assumption (C)').

**Lemma 2.2a (cumulant norms).** For $`\mathcal W=\sqrt{2N}W`$, Assumption (D) holds for large $`N`$ with any fixed $`\mu\lt \frac12`$, and for every $`k`$ the norms $`\|\kappa\|_k^{av}`$ and $`\|\kappa\|_k^{iso}`$ of (2.8) in arXiv 1705.10661, applied as in (C.3), are at most $`C_k`$.

*Proof.* Write $`\hat{\hat a}=a`$. Labels $`(x,y)`$ with both indices in the same block have entry zero and are ignored. The labels that carry the variable $`X_{ab}`$ or its conjugate are $`(a,\hat b),(b,\hat a),(\hat b,a),(\hat a,b)`$. This is the orbit of $`(a,\hat b)`$ under the group of the four maps

```math
(x,y)\mapsto(x,y),\quad(\hat x,\hat y),\quad(\hat y,\hat x),\quad(y,x).
```

Call two labels in one orbit *direct* if one of the first two maps relates them, and *cross* otherwise. The first two maps form a subgroup of index two, so being direct is an equivalence relation on an orbit with at most two classes. If $`a=b`$, the orbit has two labels and they are direct.

*Assumption (D).* Let all $`\mathcal N_k(\alpha)`$ be the orbit of $`\alpha`$. It has at most $`4\le\mathcal N^{1/2-\mu}`$ elements for large $`N`$. The function $`f`$ in (D) depends only on entries outside the orbits of $`\alpha_1,\dots,\alpha_q`$. It is independent of $`g_1,\dots,g_q`$, so the cumulant is zero.

*Notation.* Fix $`k`$ and a choice of real or imaginary part for each of the $`k`$ labels. There are $`2^k`$ choices, so it suffices to treat one. By (B), $`|\kappa(\alpha_1,\dots,\alpha_k)|\le c_k`$. The cumulant vanishes unless all $`k`$ labels lie in one orbit, because different orbits carry independent variables. So if one label is given, at most $`4^{k-1}`$ choices of the others give a nonzero term.

*Averaged norms, $`k=2`$ and $`k\ge4`$, and isotropic norms, $`k\ge3`$.* The norm $`\|\kappa\|_2^{av}`$ is the operator norm of the matrix $`|\kappa(\alpha,\beta)|`$, which has row and column sums at most $`4c_2`$. By Schur's test it is at most $`4c_2`$. For $`k\ge4`$, $`\|\kappa\|_k^{av}=\mathcal N^{-2}\sum|\kappa|\le4^{k-1}c_k`$. For $`k\ge3`$, $`\|\kappa\|_k^{iso}`$ is the operator norm of the matrix $`\sum_{\alpha_1,\dots,\alpha_{k-2}}|\kappa(\alpha_1,\dots,\alpha_{k-2},\cdot,\cdot)|`$. Its row and column sums are at most $`4^{k-1}c_k`$, and Schur's test applies again. The first term of $`\|\kappa\|_3^{av}`$ is bounded in the same way.

*Isotropic norm, $`k=2`$.* Let $`\kappa_d`$ be $`\kappa`$ restricted to direct pairs and $`\kappa_c`$ the rest. Let $`\|x\|\le1`$. For the direct part the matrix is $`A(i,j)`$, the Euclidean norm in $`l`$ of $`\sum_ax_a\kappa_d(ai,lj)`$. It vanishes unless $`j\in\{i,\hat i\}`$, and the component $`l`$ is at most $`c_2(|x_l|+|x_{\hat l}|)`$. So $`A(i,j)\le2c_2`$. The matrix has at most two nonzero entries in each row and column, and $`\|A\|\le4c_2`$. For the cross part it is $`A(i,j)`$, the norm in $`l`$ of $`\sum_ax_a\kappa_c(ai,jl)`$. A cross pair $`(a,i),(j,l)`$ has $`(j,l)=(\hat i,\hat a)`$ or $`(i,a)`$. So again $`A(i,j)=0`$ unless $`j\in\{i,\hat i\}`$, the component $`l`$ is at most $`c_2(|x_l|+|x_{\hat l}|)`$, and $`\|A\|\le4c_2`$.

*Second term of the averaged norm, $`k=3`$.* Split $`\kappa=\kappa_{dd}+\kappa_{dc}+\kappa_{cd}+\kappa_{cc}`$, where the first letter is the type of the pair $`(\alpha_1,\alpha_2)`$ and the second letter the type of $`(\alpha_1,\alpha_3)`$. Since there are at most two classes, $`(\alpha_2,\alpha_3)`$ is direct for $`dd`$ and for $`cc`$. With $`\alpha_i=(a_i,b_i)`$, the norms are $`\mathcal N^{-1}`$ times the square root of a sum over two outer indices of the square of an inner sum. The outer indices are $`(b_2,a_3)`$ for $`dd`$ and $`cc`$, $`(b_3,a_1)`$ for $`cd`$, and $`(b_1,a_2)`$ for $`dc`$. In each case they are one second coordinate and one first coordinate of the two labels of a *direct* pair. For a direct pair $`(a,b),(a',b')`$ we have $`a\in\{a',\hat a'\}`$ and $`b'\in\{b,\hat b\}`$, and $`(a',b')`$ is $`(a,b)`$ or $`(\hat a,\hat b)`$. So given $`b`$ and $`a'`$ there are at most two such pairs. The third label has at most two values, since its type is fixed. So the inner sum is at most $`4c_3`$, and the norm is at most $`\mathcal N^{-1}(\mathcal N^2\cdot16c_3^2)^{1/2}=4c_3`$. $`\square`$

The paper calls the four parts symmetric functions. Its proof (Section 4, the bound for the fifth graph after (4.34)) uses only the size of the four norms, so no further symmetry of the parts is needed. The third order cumulants of a Wigner matrix split in the same way. The authors treat this type of symmetry themselves. In the paragraph after Example 2.13 (fourfold symmetry) they state that (C) and (D) also hold for symmetries that identify $`w_{a,b}`$ with $`w_{f_1(a),f_2(b)}`$ and $`w_{g_1(b),g_2(a)}`$ for a finite collection of functions. Here $`f_1,f_2,g_1,g_2`$ are all the block swap $`x\mapsto\hat x`$, with a complex conjugation in the first case. They add that the replacement of flatness has to be checked case by case. Flatness is not used here, since Section 4 below replaces the stability analysis.

**Lemma 2.3.** $`\|X\|\le3`$ with very high probability.

*Proof.* Apply Corollary 2.3 of the same paper to $`W`$, that is with $`A=0`$. It needs (A), (B), (C)', (D) and states that with very high probability $`\mathrm{Spec}W`$ lies in the $`N^{-\delta}`$ neighbourhood of the support of the measure $`\mu`$ belonging to the solution of $`1+(w+S[M])M=0`$, $`\mathrm{Im}M\gt 0`$. By the proof of Lemma 2.1, $`\|S[A]\|\le s\|A\|`$ with $`s=1+C/N`$. For $`|w|\ge5/2`$ the map $`M\mapsto-(w+S[M])^{-1}`$ maps the ball $`\|M\|\le4/5`$ into itself, since $`1/(5/2-\frac45s)\le4/5`$, and it is a contraction with constant at most $`\frac{16}{25}s\lt 1`$. So it has a unique fixed point there. The fixed point is analytic in $`w`$, and it is selfadjoint for real $`w`$ by uniqueness. For $`\mathrm{Im}w\ge5/4`$ the solution of the Dyson equation satisfies $`\|M\|\le1/\mathrm{Im}w\le4/5`$, so both agree there. By analytic continuation they agree on $`\{\mathrm{Im}w\gt 0,|w|\gt 5/2\}`$. Hence $`\mathrm{Im}M`$ vanishes at real $`w`$ with $`|w|\gt 5/2`$, and $`\mathrm{supp}\mu\subset[-5/2,5/2]`$. $`\square`$

For $`\eta\gt 0`$ let $`U(\eta)=\{w:|w-i\eta|\le\eta/8\}`$.

**Lemma 2.4.** For $`w\in U(\eta)`$ and $`r\ge1/2`$: (a) $`\mathrm{Im}\,G_{xx}(w)\le2\,\mathrm{Im}\,G_{xx}(i\eta)`$. (b) $`\|M(z,w)\|\le3`$.

*Proof.* (a) $`\mathrm{Im}(\lambda-w)^{-1}=\mathrm{Im}w/|\lambda-w|^2`$, $`\mathrm{Im}w\le\frac98\eta`$ and $`|\lambda-w|\ge|\lambda-i\eta|-\frac\eta8\ge\frac78|\lambda-i\eta|`$ for real $`\lambda`$. Note $`\frac98(\frac87)^2\lt 2`$. (b) Write $`w=i\eta'e^{i\beta}`$ with $`\eta'\gt 0`$. Then $`|\sin\beta|\le1/8`$. We have $`m=w\frac1N\sum_i(\sigma_i^2+\eta'^2e^{2i\beta})^{-1}`$. Each summand has argument between $`0`$ and $`-2\beta`$, so $`w+m`$ lies in the sector $`\{i\rho e^{i\gamma}:\rho\gt 0,|\gamma|\le3|\beta|\}`$ and $`3|\beta|\lt 0.38`$. The eigenvalues of $`Z`$ are $`\pm r`$, and the distance from $`\pm r`$ to this sector is at least $`r\cos(0.38)\gt 0.9r`$. As $`Z`$ is Hermitian, $`\|M\|\le1/(0.45)\lt 3`$. $`\square`$

**Proposition 2.5.** Let $`1/2\le r\le R_0`$ and $`N^{-4/5}\le\eta\le1100`$.

(a) $`|\langle x,G(z,w)y\rangle|\prec1`$ for $`w\in U(\eta)`$ and deterministic unit vectors $`x,y`$.

(b) Let $`\varrho`$ be a deterministic number with $`\eta+\frac1{N\eta}\le\varrho\le N^2`$ and $`t(z,\eta)\prec\varrho`$. Then for deterministic unit $`x,y`$, and for $`w\in U(\eta)`$,

```math
\mathrm{Im}\,G_{xx}(z,w)\prec\varrho,\qquad|\langle x,D_0y\rangle|\prec\sqrt{\frac{\varrho}{N\eta}},\qquad|Q(z,w)|\prec\frac{\varrho}{N\eta},\qquad|q(z,\eta)|\prec\frac{\varrho}{N\eta^2}.
```

(c) If $`4\le r\le R_0`$ then $`|\langle D_0\rangle|+|\langle ZD_0\rangle|+|Q(z,i\eta)|\prec1/N`$.

*Proof.* We first bound $`TG`$. Since $`G`$ is normal, $`\|Gy\|^2=\|G^*y\|^2=\mathrm{Im}G_{yy}/\mathrm{Im}w`$. Let $`P_1,P_2`$ be the block projections. By Lemma 2.1, $`\langle x,TGy\rangle`$ is the sum of $`\frac1N\sum_i\langle P_iG^*P_ix,Gy\rangle`$ and of terms with diagonal matrices with entries $`O(\max|G_{jk}|/N)`$. So

```math
|\langle x,TGy\rangle|\le\frac{C\sup_{x'}\mathrm{Im}G_{x'x'}}{N\,\mathrm{Im}w}+\frac CN\max_{jk}|G_{jk}|\Big(\frac{\mathrm{Im}G_{yy}}{\mathrm{Im}w}\Big)^{1/2},\tag{2.1}
```

where $`x'`$ runs over the unit vectors in the directions $`P_ix`$ and $`y`$. For $`B\in\{P_1,1,Z\}`$,

```math
|\langle BTG\rangle|\le\frac{C}{N^2}\|G\|_{HS}^2+\frac CN\max_{jk}|G_{jk}|^2\le\frac{C\,\mathrm{Im}\,m}{N\,\mathrm{Im}w}+\frac CN\max_{jk}|G_{jk}|^2 .\tag{2.2}
```

(a) For $`\mathrm{Im}w\ge\frac78`$ we have $`\|G\|\le2`$. Let $`\gamma\gt 0`$ be small and suppose the claim holds for all $`\eta'\ge\tilde\eta`$. Let $`\eta\in[\frac87N^{-\gamma}\tilde\eta,\tilde\eta]`$, $`w=E+iy\in U(\eta)`$ and $`w'=E+iN^\gamma y`$. Then $`|E|\le\eta/8`$ and $`y\ge\frac78\eta`$. So $`N^\gamma y\ge\tilde\eta`$, and $`w'\in U(N^\gamma y)`$ because $`|E|\le y/7\le N^\gamma y/8`$ for large $`N`$. So the claim holds at $`w'`$ by assumption (or trivially if $`N^\gamma y\ge1`$). The function $`y\mapsto y\,\mathrm{Im}G_{xx}(E+iy)`$ is nondecreasing, and $`|\partial_yG_{xy'}|\le\|G^*x\|\|Gy'\|=(\mathrm{Im}G_{xx}\mathrm{Im}G_{y'y'})^{1/2}/y`$. Integrating from $`y`$ to $`N^\gamma y`$ gives $`|G_{xy'}(w)|\le|G_{xy'}(w')|+N^\gamma\sup_{x''\in\{x,y'\}}\mathrm{Im}G_{x''x''}(w')\prec N^\gamma`$. Hence $`\|G(w)\|_q\le N^{2\gamma}`$ for every fixed $`q`$. For $`\gamma`$ small, depending on $`C_*`$ and $`\mu`$, Theorem 2.2 gives $`|\langle x,Dy\rangle|\prec N^{C\gamma}(N\eta)^{-1/2}\le N^{C\gamma-1/10}\le N^{-1/20}`$, and (2.1) gives the same bound for $`TG`$. So $`|\langle x,D_0y\rangle|\prec N^{-1/20}`$. In (1.3), $`M`$ is a $`2\times2`$ matrix tensored with the identity, with entries at most $`3`$. Therefore $`|G_{xy}|\le3\big(2+\sum|\langle x',D_0y\rangle|\big)`$, where $`x'`$ runs over four deterministic vectors of norm at most one (the block components of $`x`$ placed in either block). So $`|G_{xy}(w)|\prec1`$. After $`O(1/\gamma)`$ steps all $`\eta\ge N^{-4/5}`$ are reached.

(b) By (a), $`t\prec1`$. So the hypothesis also holds with $`\min(\varrho,1200)`$ in place of $`\varrho`$, and this number is still at least $`\eta+\frac1{N\eta}`$. The conclusions become stronger. So we may assume $`\varrho\le1200`$. First let $`w=i\eta`$. Suppose $`\varrho\le\Theta\le1200`$ is deterministic with $`\mathrm{Im}G_{xx}\prec\Theta`$ for all deterministic unit $`x`$. This holds with $`\Theta=1200`$ by (a). By the Cauchy-Schwarz inequality for the positive matrix $`\mathrm{Im}G`$, $`\|\mathrm{Im}G\|_q\le N^\varepsilon\Theta`$ for all $`q`$, $`\varepsilon`$ and large $`N`$. By Theorem 2.2, (a) and (2.1), $`|\langle x,D_0y\rangle|\prec\sqrt{\Theta/(N\eta)}+\Theta/(N\eta)\le C\sqrt{\Theta/(N\eta)}`$, since $`\Theta/(N\eta)\le1200`$. By (1.3), $`\mathrm{Im}\langle x,Gx\rangle=\frac{\tau}{r^2+\tau^2}\|x\|^2-\mathrm{Im}\langle x,MD_0x\rangle`$, because $`\langle x,Zx\rangle`$ is real. Hence $`\mathrm{Im}G_{xx}\prec\varrho+\sqrt{\Theta/(N\eta)}`$. Since $`N\eta\ge N^{1/5}`$, iterating this a fixed number of times replaces $`\Theta`$ by $`N^{\xi}(\varrho+\frac1{N\eta})\le2N^\xi\varrho`$ for any $`\xi\gt 0`$. So $`\mathrm{Im}G_{xx}(i\eta)\prec\varrho`$. By Lemma 2.4(a) this holds for $`w\in U(\eta)`$. Now Theorem 2.2 and (2.1) give the bound on $`D_0`$ for $`w\in U(\eta)`$ in the same way. Next, $`\frac1N\mathrm{Tr}P_1D_0=\frac1N\mathrm{Tr}XG_{21}+m^2=Q`$. So $`|Q|\le2|\langle P_1D\rangle|+2|\langle P_1TG\rangle|\prec\frac\varrho{N\eta}+\frac1N`$ by Theorem 2.2 and (2.2), and $`\frac1N\le\frac{\varrho}{N\eta}`$. Finally $`Q(z,\cdot)`$ is analytic, so by Cauchy's formula on $`\partial U(\eta)`$, $`|q|\le|\partial_wQ(z,i\eta)|\le\frac8\eta\max_{\partial U(\eta)}|Q|`$.

(c) On the event $`\|X\|\le3`$ all $`\sigma_i\ge1`$, so $`\mathrm{Im}G_{xx}(i\eta)\le\eta`$. The complement has very small probability and $`\mathrm{Im} G\le1/\eta`$, so $`\|\mathrm{Im}G\|_q\le C\eta`$. Theorem 2.2 and (2.2) with $`\mathrm{Im}m\le\eta`$ give the claim. $`\square`$

The bounds of Proposition 2.5 will be used simultaneously for all $`z,\eta`$ in the stated domain. This is allowed by the remark in Section 0, since $`Q,q,t`$ are Lipschitz with polynomial constants for $`\eta\ge N^{-1}`$ on $`\|X\|\le3`$, and since the functions $`\varrho=\varrho(r,\eta)`$ used below change by a factor at most $`2`$ between neighbouring grid points (Lemma 3.1(f)).

## 3. The deterministic profile

Fix $`K\ge1`$, put $`r_-=1-KN^{-1/2}`$ and $`\mathcal D=\{(r,\eta):r_-\le r\le R_0,\ N^{-3/4}\le\eta\le1100\}`$. Constants may depend on $`K`$. For $`(r,\eta)\in\mathcal D`$ let $`t_*=t_*(r,\eta)\gt 0`$ be the solution of

```math
t\,(r^2-1+(t+\eta)^2)=\eta,\qquad a_*=r^2-1+(t_*+\eta)^2=\eta/t_* .
```

**Lemma 3.1.** (a) $`t_*`$ exists, is unique, and $`a_*\gt 0`$, $`t_*\lt 1/\eta`$. (b) $`t_*`$ is nonincreasing in $`r`$, $`t_*/\eta`$ is nonincreasing in $`\eta`$, $`\eta t_*`$ is nondecreasing in $`\eta`$. (c) $`c\eta\le t_*\le C\eta^{1/3}\le C'`$, and $`t_*\le\eta/(r^2-1)`$ if $`r\gt 1`$. (d) $`(1-r^2)_+\le C\eta^{2/3}`$, and if $`r\lt 1`$ then $`\eta\le Ct_*^3`$ and $`1-r^2\le Ct_*^2`$. (e) $`\eta\le Ct_*\big((r^2-1)_++t_*^2\big)`$. (f) $`\log t_*`$ is Lipschitz on $`\mathcal D`$ with constant $`CN`$. (g) $`\partial_{\log r}t_*=\partial_\eta(-\eta t_*-t_*^2)`$.

*Proof.* (a) Where $`r^2-1+(t+\eta)^2\le0`$ the left side is at most $`0`$. Where it is positive the left side is strictly increasing in $`t`$ and tends to infinity. If $`t\ge1/\eta`$ then $`(t+\eta)^2\gt \eta^2+2`$, so the left side exceeds $`\eta^{-1}(\eta^2+1)\gt \eta`$. (b) The first statement is clear from (a). Let $`y=t_*/\eta=1/a_*`$. Then $`a_*=r^2-1+\eta^2(1+1/a_*)^2`$. The right side is increasing in $`\eta`$ and decreasing in $`a_*`$, so $`a_*`$ is nondecreasing in $`\eta`$ and $`y`$ is nonincreasing. With $`\kappa=r^2-1\gt -1`$ the equation gives $`\eta^2=(\frac1y-\kappa)(1+y)^{-2}`$, so $`\eta t_*=\eta^2y=(1-\kappa y)(1+y)^{-2}`$, whose $`y`$-derivative is $`(\kappa y-\kappa-2)(1+y)^{-3}`$. Since $`1-\kappa y=\eta t_*(1+y)^2\gt 0`$, we have $`\kappa y\lt 1`$ and $`\kappa y-\kappa-2\lt 1+1-2=0`$. (d), first part: $`1-r^2\le2KN^{-1/2}\le2K\eta^{2/3}`$. (c) The bound for $`r\gt 1`$ holds since $`a_*\ge r^2-1`$. For $`r\ge1`$, $`\eta\ge t_*^3`$. For $`r\lt 1`$ let $`\tau_*=t_*+\eta`$. If $`\tau_*^2\ge2(1-r^2)`$ then $`a_*\ge\tau_*^2/2`$ and $`\eta\ge t_*^3/2`$. Otherwise $`t_*^2\le2(1-r^2)\le4K\eta^{2/3}`$. So $`t_*\le C\eta^{1/3}`$. Then $`a_*\le R_0^2+(t_*+\eta)^2\le C`$ and $`t_*=\eta/a_*\ge c\eta`$. (e) $`\eta=t_*a_*\le t_*((r^2-1)_++(1+1/c)^2t_*^2)`$. (d), second part: use (e) with $`(r^2-1)_+=0`$ and the first part. (f) Differentiate $`F=t(r^2-1+(t+\eta)^2)-\eta=0`$. $`F_t=a_*+2t_*\tau_*\ge a_*=\eta/t_*`$, $`|F_r|=2rt_*`$, $`|F_\eta|=|2t_*\tau_*-1|\le C`$. So $`|\partial_rt_*|+|\partial_\eta t_*|\le Ct_*/\eta`$. (g) With $`s=\log r`$, $`F_s=2r^2t_*`$. The claim $`\partial_st_*+(\eta+2t_*)\partial_\eta t_*+t_*=0`$ is equivalent to $`-2r^2t_*+(\eta+2t_*)(1-2t_*\tau_*)+t_*(a_*+2t_*\tau_*)=0`$. Insert $`r^2=a_*+1-\tau_*^2`$ and $`\eta+2t_*=\tau_*+t_*`$. The left side becomes $`-t_*a_*-t_*+\tau_*=-\eta-t_*+\tau_*=0`$. $`\square`$

## 4. The local law at the edge

Let $`\rho(r,\eta)=t_*(r,\eta)+\frac1{N\eta}`$.

**Proposition 4.1.** Uniformly for $`|z|=r`$, $`(r,\eta)\in\mathcal D`$: $`\ t(z,\eta)\prec\rho(r,\eta)`$. If moreover $`\eta\le50`$ then $`|t(z,\eta)-t_*(r,\eta)|\prec\dfrac1{N\eta}`$.

*Proof.* **Step 1. Paths.** Work on the event $`\|X\|\le3`$. Fix the angle, a start $`(r_0,\eta_0)\in\mathcal D`$ with $`\eta_0\le50`$, and $`t_0=t(z,\eta_0)`$ at $`|z|=r_0`$. Solve the characteristic equation of Lemma 1.3 from $`s_0=\log r_0`$ to $`s_1=\log R_0`$, and put $`\sigma=s-s_0\in[0,\log(2R_0)]`$. Since $`t\le1/\eta`$, $`(\eta^2)'\le4+2\eta^2`$, so $`\eta(s)^2\le(\eta_0^2+2)(2R_0)^2`$ and $`\eta(s)\le1100`$. As $`\eta`$ and $`r`$ increase, the path stays in $`\mathcal D`$. Lemma 1.3 gives

```math
\Phi(s_0)=e^{-(s_1-s_0)}\Phi(s_1)-\int_{s_0}^{s_1}e^{-(s-s_0)}q\,(r^2-1+\tau^2+2t\tau)\,ds.\tag{4.1}
```

By (1.4) and Proposition 2.5(c), $`|\Phi(s_1)|\prec1/N`$.

*Assume* $`t_0\ge\frac12t_*(r_0,\eta_0)`$ and $`J:=2R_0\int|q|ds\le t_0/10`$. Integrating $`t'=-t+q`$ gives $`|e^\sigma t(s)-t_0|\le J`$, so $`ct_0\le t(s)\le1.1t_0`$. From $`\eta'=2t+\eta`$ we get

```math
\eta_0+ct_0\sigma\le\eta(s)\le C(\eta_0+t_0\sigma).\tag{4.2}
```

Write $`\kappa_0=r_0^2-1`$ and $`t_{*0},a_{*0},\rho_0`$ for the values at the start. Since $`r_0^2\ge\frac12`$, $`r(s)^2-1\ge\kappa_0+\sigma`$, and also $`r(s)^2-1\le\kappa_0+C\sigma`$. By Lemma 3.1(c), $`\eta_0\le Ct_{*0}\le Ct_0`$. We claim

```math
t_*(r(s),\eta(s))\le Ct_0,\qquad\rho(r(s),\eta(s))\le\frac{\eta(s)}{\eta_0}\rho_0 .\tag{4.3}
```

The second bound holds because $`t_*(r,\eta)\le t_*(r_0,\eta)\le\frac\eta{\eta_0}t_{*0}`$ by Lemma 3.1(b), and $`\frac1{N\eta}\le\frac1{N\eta_0}`$. For the first one, Lemma 3.1(e) and monotonicity in $`t_*`$ give $`\eta_0\le Ct_0(\kappa_0^++t_0^2)`$, so $`\eta(s)\le C_1t_0(\kappa_0^++t_0^2+\sigma)`$ by (4.2). If $`\kappa_0\ge0`$ and $`\kappa_0+\sigma\ge t_0^2`$, then $`t_*\le\eta(s)/(\kappa_0+\sigma)\le2C_1t_0`$. If $`\kappa_0\ge0`$ and $`\kappa_0+\sigma\lt t_0^2`$, then $`\eta(s)\le2C_1t_0^3`$ and $`t_*\le C\eta(s)^{1/3}\le Ct_0`$. If $`\kappa_0\lt 0`$, then $`|\kappa_0|\le C_2t_0^2`$ by Lemma 3.1(d). For $`\sigma\ge2C_2t_0^2`$ we have $`r(s)^2-1\ge\sigma/2`$ and $`t_*\le2\eta(s)/\sigma\le Ct_0`$. For $`\sigma\lt 2C_2t_0^2`$ we have $`\eta(s)\le Ct_0^3`$ and again $`t_*\le Ct_0`$.

By (4.2) and $`\tau=t+\eta\le C(t_0+\eta_0+t_0\sigma)\le Ct_0`$, the weight in (4.1) satisfies

```math
|r^2-1+\tau^2+2t\tau|\le|\kappa_0|+C\sigma+Ct_0^2 .\tag{4.4}
```

Also $`ds=d\eta/(2t+\eta)\le C\,d\eta/t_0`$ and $`\sigma\le C\eta(s)/t_0`$.

**Step 2. Upper bound.** Suppose that $`t\prec N^\kappa\rho`$ on $`\mathcal D`$ for some $`\kappa\ge0`$. We show $`t\prec N^{\kappa/2}\rho`$ on $`\mathcal D`$. For $`\eta\ge1`$ this is clear, because $`t\le1\le C\rho`$. Let $`\eta_0\lt 1`$ and $`\xi\gt 0`$. By Proposition 2.5(b) with $`\varrho=CN^\kappa\rho`$ (which is at least $`\eta+\frac1{N\eta}`$ by Lemma 3.1(c)), with very high probability

```math
|q|\le N^{\xi}N^\kappa\frac{\rho}{N\eta^2}\quad\text{on }\mathcal D.\tag{4.5}
```

Let $`K'=N^{\kappa/2+2\xi}`$ and suppose $`t_0\ge K'\rho_0`$. Then $`t_0\ge2t_{*0}`$. As long as $`J\le t_0/10`$ (with the integral up to the current point), (4.3) gives

```math
J\le C\int N^{\xi+\kappa}\frac{\rho_0}{N\eta_0\,\eta}\,\frac{d\eta}{t_0}\le CN^{\xi+\kappa}\log N\,\frac{\rho_0}{N\eta_0t_0}\le CN^{\xi+\kappa}\log N\,\frac{\rho_0^2}{t_0}\le CN^{-3\xi}\log N\,t_0 .
```

So by continuity $`J\le t_0/10`$ holds up to $`s_1`$, with this better bound. The part of (4.1) with weight $`|\kappa_0|+Ct_0^2`$ is at most $`CN^{-3\xi}\log N\,t_0(|\kappa_0|+t_0^2)`$. For the part with weight $`C\sigma`$ use $`\rho(r(s),\eta(s))\le C t_0`$, which follows from (4.3) and $`\frac1{N\eta}\le\rho_0\le t_0`$. It is at most

```math
C\int N^{\xi+\kappa}\frac{t_0}{N\eta^2}\cdot\frac{\eta}{t_0}\cdot\frac{d\eta}{t_0}\le CN^{\xi+\kappa}\log N\,\frac1{Nt_0}.
```

Here $`\frac1N=\frac{1}{N\eta_0}\,t_{*0}a_{*0}\le\rho_0^2a_{*0}\le\frac{t_0^2}{K'^2}a_{*0}`$ and $`a_{*0}\le|\kappa_0|+Ct_0^2`$. So this part is also at most $`CN^{-3\xi}\log N\,t_0(|\kappa_0|+t_0^2)`$. By Proposition 2.5(a) we may assume $`t_0\le N^\xi`$, so $`|\Phi(s_1)|\le N^\xi/N\le CN^{\xi}\frac{t_0^2}{K'^2}(|\kappa_0|+t_0^2)\le CN^{-2\xi}t_0(|\kappa_0|+t_0^2)`$. Altogether $`|\Phi(s_0)|\le CN^{-2\xi}\log N\,t_0(|\kappa_0|+t_0^2)`$. On the other hand, with $`\tau_0=t_0+\eta_0`$ and $`\tau_{*0}=t_{*0}+\eta_0`$,

```math
\Phi(s_0)=t_0(\kappa_0+\tau_0^2)-t_{*0}(\kappa_0+\tau_{*0}^2)=(t_0-t_{*0})a_{*0}+t_0(\tau_0^2-\tau_{*0}^2)\ge\tfrac12t_0a_{*0}+\tfrac34t_0^3,
```

since $`\tau_0^2-\tau_{*0}^2\ge t_0^2-t_{*0}^2\ge\frac34t_0^2`$. If $`\kappa_0\ge0`$ then $`a_{*0}\ge\kappa_0`$. If $`\kappa_0\lt 0`$ then $`|\kappa_0|\le Ct_0^2`$. In both cases $`\Phi(s_0)\ge ct_0(|\kappa_0|+t_0^2)`$, a contradiction for large $`N`$. So $`t_0\lt K'\rho_0`$ for all starts, on one event of very high probability. This proves the claim. Since $`t\le1/\eta\le N^{3/4}\le N^{3/2}\rho`$, we can start with $`\kappa=3/2`$. After $`n`$ steps $`t\prec N^{3\cdot2^{-n-1}}\rho`$. As $`n`$ is arbitrary, $`t\prec\rho`$.

**Step 3. Accuracy.** Let $`\xi\gt 0`$ be small. By Step 2, (4.5) holds with $`\kappa=0`$ on an event of very high probability. We work on it. *Claim:* if $`\eta_0\le50`$, $`\frac12t_{*0}\le t_0\le2t_{*0}`$ and $`N\eta_0t_{*0}\ge N^{4\xi}`$, then $`|t_0-t_{*0}|\le N^{2\xi}/(N\eta_0)`$. Here $`\rho_0\le2t_{*0}\le4t_0`$. As in Step 2, $`J\le CN^\xi\log N\,\rho_0/(N\eta_0t_0)\le CN^\xi\log N/(N\eta_0)\le t_0/10`$. The part of (4.1) with weight $`|\kappa_0|+Ct_0^2`$ is at most $`CN^\xi\log N(|\kappa_0|+t_0^2)/(N\eta_0)`$. The part with weight $`C\sigma`$ is at most $`CN^\xi\log N/(Nt_0)`$, and $`\frac1{Nt_0}=\frac{t_{*0}a_{*0}}{N\eta_0t_0}\le\frac{2a_{*0}}{N\eta_0}`$. Also $`|\Phi(s_1)|\le N^\xi/N=N^\xi t_{*0}a_{*0}/(N\eta_0)`$. As before $`|\kappa_0|\le C(a_{*0}+t_0^2)`$. So $`|\Phi(s_0)|\le CN^\xi\log N(a_{*0}+t_0^2)/(N\eta_0)`$. And

```math
|\Phi(s_0)|=|t_0-t_{*0}|\,\big(a_{*0}+t_0(t_0+t_{*0}+2\eta_0)\big)\ge|t_0-t_{*0}|(a_{*0}+t_0^2).
```

This proves the claim.

Now fix $`z`$ and vary $`\eta`$. At $`\eta=50`$, both $`t`$ and $`t_*`$ lie in $`[0.018,0.02]`$, because $`\sigma_i\le13`$ gives $`t\ge\frac{50}{2500+169}`$, and $`a_*\le100+(50+\frac1{50})^2`$. So $`\frac12t_*\lt t\lt 2t_*`$ there. Let $`\eta_c\in[N^{-3/4},50]`$ be the smallest number such that $`N\eta t_*\ge N^{4\xi}`$ for $`\eta\in[\eta_c,50]`$. By Lemma 3.1(b) $`\eta t_*`$ is monotone, so either $`\eta_c=N^{-3/4}`$ or $`N\eta_ct_*(\eta_c)=N^{4\xi}`$. The set of $`\eta\in[\eta_c,50]`$ with $`\frac12t_*\le t\le2t_*`$ is closed. By the claim, on this set $`|t-t_*|\le N^{-2\xi}t_*`$, so the set is open in $`[\eta_c,50]`$. Hence it is all of $`[\eta_c,50]`$, and $`|t-t_*|\le N^{2\xi}/(N\eta)`$ there. For $`\eta\lt \eta_c`$ the monotonicity of $`\eta t`$ and $`\eta t_*`$ gives $`N\eta t\le2N^{4\xi}`$ and $`N\eta t_*\le N^{4\xi}`$, so $`|t-t_*|\le3N^{4\xi}/(N\eta)`$. $`\square`$

**Corollary 4.2.** Let $`||z|-1|\le KN^{-1/2}`$. (a) $`t(z,\eta_1)\prec N^{-1/4}`$. So the number of $`\sigma_i\le\eta_1`$ is $`\prec1`$, and $`\sum_i(\sigma_i^2+\eta_1^2)^{-1}\prec N^{3/2}`$. (b) Let $`M_0(z)=-Z/|z|^2`$ and $`N^{-2}\le\eta\le\eta_1`$. For deterministic unit vectors $`x,y`$,

```math
|\langle x,(G(z,i\eta)-M_0(z))y\rangle|\prec\psi(\eta):=N^{-1/4}+\frac1{N\eta}.
```

*Proof.* (a) $`t_*\le C\eta_1^{1/3}=CN^{-1/4}`$ and $`\frac1{N\eta_1}=N^{-1/4}`$. The number of $`\sigma_i\le\eta_1`$ is at most $`2N\eta_1t(z,\eta_1)`$, and the sum equals $`Nt(z,\eta_1)/\eta_1`$. (b) At $`\eta=\eta_1`$ use Proposition 2.5(b) with $`\varrho=CN^{-1/4}`$. It gives $`|\langle x,D_0y\rangle|\prec N^{-1/4}`$. Also $`\|M-M_0\|\le C\tau\prec N^{-1/4}`$. So (1.3) gives the claim, and $`\mathrm{Im}G_{xx}(i\eta_1)\prec N^{-1/4}`$. For smaller $`\eta`$, $`\mathrm{Im}G_{xx}(iy)\le\frac{\eta_1}y\mathrm{Im}G_{xx}(i\eta_1)`$ and $`|\partial_yG_{xx'}(iy)|\le(\mathrm{Im}G_{xx}\mathrm{Im}G_{x'x'})^{1/2}/y`$. Integration from $`\eta`$ to $`\eta_1`$ gives a change $`\prec\eta_1N^{-1/4}/\eta=1/(N\eta)`$. $`\square`$

**Corollary 4.3.** There is a random number $`c_X`$, independent of $`z`$, such that for $`r_-\le|z|\le R_0`$

```math
|h_{\eta_1}(z)-2N\log|z|-c_X|\prec1 .
```

Let $`\mathsf v(z)=h_0(z)-2N\log|z|-c_X`$. With very high probability $`\mathsf v\le N^\xi`$ for all $`r_-\le|z|\le R_0`$, and $`\mathsf v\ge-N^\xi`$ for all $`4\le|z|\le R_0`$.

*Proof.* Let $`c_X=h_{\eta_1}(R_0)-2N\log R_0`$. By Lemma 1.2 and Proposition 2.5(c), $`|\partial_\theta h_{\eta_1}|\prec1`$ on $`|z|=R_0`$, so the claim holds there. Fix the angle and use $`\ell=h/(2N)`$, $`L=50`$, $`s_0=\log|z|`$, $`s_1=\log R_0`$. By (1.1), going from $`(s_0,\eta_1)`$ up to $`(s_0,L)`$, then to $`(s_1,L)`$, then down to $`(s_1,\eta_1)`$,

```math
\ell(s_1,\eta_1)-\ell(s_0,\eta_1)=\int_{\eta_1}^Lt(s_0,\eta)d\eta+\int_{s_0}^{s_1}(1-Lt-t^2-\mathrm{Re}Q)(s,L)\,ds-\int_{\eta_1}^Lt(s_1,\eta)d\eta .
```

Replace $`t`$ by $`t_*`$. By Proposition 4.1 the error is $`\prec\int_{\eta_1}^L\frac{d\eta}{N\eta}+\frac1N\prec\frac1N`$, and $`|Q(\cdot,iL)|\prec\frac1N`$ by Proposition 2.5(b). By Lemma 3.1(g) the form $`t_*d\eta+(1-\eta t_*-t_*^2)ds`$ is closed. So the result is $`\int_{s_0}^{s_1}(1-\eta_1t_*-t_*^2)(s,\eta_1)ds`$ up to an error $`\prec\frac1N`$. By Lemma 3.1(c), with $`\kappa=r^2-1`$, $`\int t_*^2ds\le C\int_{-CN^{-1/2}}^{100}\min\big(\eta_1^{2/3},\eta_1^2/\kappa_+^2\big)d\kappa\le C(N^{-1/2}\eta_1^{2/3}+\eta_1^{4/3})\le C/N`$, and $`\eta_1\int t_*ds\le C\eta_1\cdot\eta_1^{1/3}\le C/N`$. So $`\ell(s_1,\eta_1)-\ell(s_0,\eta_1)=\log(R_0/|z|)+O_\prec(1/N)`$. This is the first claim. The upper bound on $`\mathsf v`$ follows from $`h_0\le h_{\eta_1}`$. For $`|z|\ge4`$ all $`\sigma_i\ge1`$ on $`\|X\|\le3`$, so $`h_{\eta_1}-h_0\le N\eta_1^2\le1`$. $`\square`$

## 5. An $`L^p`$ bound for the log-determinant near the edge

**Lemma 5.1.** Let $`v(z)=2\sum_{i=1}^N\log|z-\lambda_i|+g_0(z)`$ with $`g_0`$ harmonic near the closed disc $`\overline{D(\zeta,2\varrho)}`$. Suppose $`v\le A`$ on this disc and $`v(\zeta)\ge-A`$, $`A\gt 0`$. Then $`\varrho^{-2}\int_{D(\zeta,\varrho)}|v|^pd^2z\le C_pA^p`$ for every $`p\ge1`$.

*Proof.* We may take $`\zeta=0`$. Choose $`\varrho'\in(\frac32\varrho,\frac74\varrho)`$ with no $`\lambda_i`$ on $`|z|=\varrho'`$. For $`|\lambda|\lt \varrho'`$ let $`B_\lambda(z)=\varrho'(z-\lambda)/(\varrho'^2-\bar\lambda z)`$. Then $`|B_\lambda|\le1`$ on $`D(0,\varrho')`$ with equality on the boundary, and $`v=2\sum_{|\lambda_i|\lt \varrho'}\log|B_{\lambda_i}|+g`$ with $`g`$ harmonic on $`D(0,\varrho')`$. On the boundary $`g=v\le A`$, so $`g\le A`$. And $`g(0)\ge v(0)\ge-A`$. By Harnack's inequality for $`A-g\ge0`$, with constant $`\frac{\varrho'+\varrho}{\varrho'-\varrho}\le5`$, we have $`A-g\le5\cdot2A`$ on $`D(0,\varrho)`$. So $`|g|\le9A`$ there. Let $`n'`$ be the number of $`\lambda_i`$ in $`D(0,\varrho')`$. Jensen's formula on a circle $`|z|=\varrho''`$ with $`\varrho''\in(\frac{15}8\varrho,2\varrho)`$ gives $`2n'\log(\varrho''/\varrho')\le A-v(0)\le2A`$. As $`\varrho''/\varrho'\ge\frac{15}{14}`$, $`n'\le CA`$. For $`|z|\lt \varrho`$, $`|\varrho'^2-\bar\lambda z|\le2\varrho'^2`$, so $`0\le-\log|B_\lambda(z)|\le\log\frac{2\varrho'}{|z-\lambda|}`$, whose $`L^p(D(0,\varrho))`$ norm is at most $`C_p\varrho^{2/p}`$. Minkowski's inequality gives the claim. $`\square`$

Fix $`f`$ and choose $`k_f`$ such that $`f`$ is supported in $`|w|\le k_f`$. Let $`0\le\phi_0\le1`$ be smooth, $`\phi_0=1`$ on $`|w|\le k_f`$, $`\phi_0=0`$ for $`|w|\ge2k_f`$, and $`\phi(z)=\phi_0(\sqrt N(\bar z_0z-1))`$. Then

```math
|\Delta f_{z_0}|\le CN\phi,\qquad\int N\phi\,d^2z\le C .\tag{5.1}
```

**Lemma 5.2.** For every $`p\ge1`$ and $`\xi\gt 0`$, with very high probability $`\int N\phi\,|\mathsf v|^p\,d^2z\le N^{p/2+\xi}`$, provided $`K`$ is large enough, depending on $`k_f`$.

*Proof.* Let $`d=N^{-1/2}`$ and $`z_1=5z_0`$. The disc $`D(z_1,4)`$ lies in $`1\le|z|\le9`$. There $`\mathsf v`$ is subharmonic, since $`\log|z|`$ is harmonic away from $`0`$. By Corollary 4.3, $`\mathsf v\le N^\xi`$ on it and $`\mathsf v(z_1)\ge-N^\xi`$. The mean of $`\mathsf v`$ over a circle $`|z-z_1|=\varrho\le4`$ is at least $`\mathsf v(z_1)`$, so the mean of the negative part $`\mathsf v^-`$ over it is at most $`2N^\xi`$. Integrating over $`4-3d\le\varrho\le4-d`$ gives $`\int\mathsf v^-d^2z\le CdN^\xi`$ over this annulus. The annulus contains $`D(z_0(1+2d),d)`$. So this small disc contains a point $`z_3`$ with $`\mathsf v(z_3)\ge-CN^\xi/d=-CN^{1/2+\xi}`$. Let $`\varrho=(2k_f+4)d`$. Then $`D(z_3,\varrho)`$ contains the support of $`\phi`$, and $`D(z_3,2\varrho)`$ lies in $`|z|\ge r_-`$ if $`K\ge4k_f+8`$. Apply Lemma 5.1 on $`D(z_3,2\varrho)`$ with $`A=CN^{1/2+\xi}`$. $`\square`$

## 6. Small singular values, for discrete laws included

For $`\eta\gt 0`$ let $`\Pi(\eta)=\int N\phi(z)\,P(\sigma_{\min}(X-z)\le\eta)\,d^2z`$. Let $`\Gamma_\eta(z)=1+\max_{j,k\le2N}|G_{jk}(z,i\eta)|`$ and $`c_1=1/20`$.

**Lemma 6.1.** For $`N^{-1-c_1}\le\eta\le\eta_1`$ and $`z`$ in the support of $`\phi`$,

```math
-\mathrm{Re}\,EQ(z,i\eta)\le CN^{-1/2+\xi}E\,\Gamma_\eta^3+CN^{-1},\qquad|EQ(z,i\eta_1)|\le N^{-1/2+\xi}.
```

*Proof.* We have $`Q=\frac1N\sum_{a,b}X_{ab}(G_{21})_{ba}+m^2`$. For fixed $`(a,b)`$ regard $`F=(G_{21})_{ba}`$ as a function $`F(x)`$ of the complex variable $`x=X_{ab}=X_{ba}`$, the others fixed. Taylor's formula at $`0`$, $`Ex=0`$ and independence give

```math
E\,xF(x)=E|x|^2\,E\bar\partial F(0)+Ex^2\,E\partial F(0)+O\big(E|x|^3\sup|F''|\big),
```

the supremum over the segment from $`0`$ to $`x`$. Replacing $`\bar\partial F(0),\partial F(0)`$ by $`\bar\partial F(x),\partial F(x)`$ costs $`O(N^{-1}E|x|\sup|F''|)`$. The second derivatives of $`F`$ are sums of at most $`C`$ products of three entries of $`G`$, since $`\partial G=-G(\partial H)G`$ and $`\partial H`$ has at most two nonzero entries. By Corollary 4.2(b), $`\Gamma_\eta\prec N^{c_1}`$. If $`|x|\le N^{-1/2+\xi}`$, $`\Gamma_\eta\le N^{1/8}`$ and $`G'`$ is the resolvent with $`x`$ replaced by a point of the segment, then $`G'=G-G(H'-H)G'`$ gives $`\max|G'_{jk}|\le2\max|G_{jk}|`$. The complementary event has very small probability, and there we use $`|G|\le\eta^{-1}\le N^2`$. So the total error in $`EQ`$ is at most $`\frac1N\cdot N^2\cdot CN^{-3/2+\xi}E\Gamma_\eta^3`$ plus a negligible term. The first order terms are $`\frac1N\sum_{ab}E\tilde E\,\tilde X_{ab}(\partial_{\tilde W}G_{21})_{ba}=-\frac1NE\,\mathrm{Tr}(S[G]G)_{11}`$, where $`\partial_{\tilde W}G=-G\tilde WG`$. By Lemma 2.1 this is $`-Em^2-\frac1NE\mathrm{Tr}(TG)_{11}`$. The term $`-Em^2`$ cancels. And

```math
-\frac1N\mathrm{Tr}(TG)_{11}=-\frac1{N^2}\mathrm{Tr}G_{11}^2+O\Big(\frac{\Gamma_\eta^2}N\Big)=\frac{\eta^2}{N^2}\mathrm{Tr}\tilde R^2+O\Big(\frac{\Gamma_\eta^2}N\Big).
```

The first term on the right is nonnegative, and it is at most $`\frac{t}{N\eta}`$. This gives the first claim. At $`\eta=\eta_1`$, $`\Gamma\prec1`$ and $`\frac t{N\eta_1}\prec N^{-1/2}`$, which gives the second one. $`\square`$

**Proposition 6.2.** For every $`\xi\gt 0`$: $`\Pi(\eta)\le N^{\xi}(N^{3/4}\eta)^2`$ for $`N^{-1}\le\eta\le\eta_1`$, and $`\Pi(N^{-1-c_1})\le N^{-1/2-2c_1+\xi}`$.

*Proof.* On $`\{\sigma_{\min}\le\eta\}`$ we have $`t(z,\eta)\ge\frac1{2N\eta}`$. So $`\Pi(\eta)\le4N^2\eta^2A(\eta)`$ with $`A(\eta)=\int N\phi\,E\,t(z,\eta)^2d^2z`$. Take the expectation of (1.1) at $`\eta`$ and at $`\eta_1`$, subtract, multiply by $`N\phi`$ and integrate. Here $`\partial_s=x\cdot\nabla`$ with $`x\in\mathbb R^2`$ the position vector, so we may integrate by parts:

```math
A(\eta)-A(\eta_1)=\int N\phi\,\big[\eta_1Et(\eta_1)-\eta Et(\eta)+\mathrm{Re}EQ(\eta_1)-\mathrm{Re}EQ(\eta)\big]d^2z+\int N\,E(\ell_\eta-\ell_{\eta_1})\,\nabla\!\cdot(x\phi)\,d^2z.
```

We have $`|\nabla\cdot(x\phi)|\le CN^{1/2}`$ on a set of area $`C/N`$. By Lemma 1.1(d), $`t(z,y)\le\frac{\eta_1}yt(z,\eta_1)`$ for $`y\le\eta_1`$, so

```math
0\le\ell_{\eta_1}-\ell_\eta=\int_\eta^{\eta_1}t(z,y)dy\le\eta_1t(z,\eta_1)\log\frac{\eta_1}\eta\prec N^{-1}.
```

So the last integral is at most $`N^{-1/2+\xi}`$. By Corollary 4.2(a), $`A(\eta_1)\le N^{-1/2+\xi}`$ and $`\eta_1Et(\eta_1)\le N^{-1+\xi}`$. With Lemma 6.1 we get

```math
A(\eta)\le N^{-1/2+\xi}\Big(1+\int N\phi\,E\Gamma_\eta^3d^2z\Big).\tag{6.1}
```

For $`\eta\ge N^{-1}`$ Corollary 4.2(b) gives $`\Gamma_\eta\prec1`$. So $`A(\eta)\le N^{-1/2+\xi}`$, which is the first claim. In particular $`\Pi(N^{-1})\le N^{-1/2+\xi}`$.

Let $`\eta_b=N^{-1-c_1}`$ and $`\eta_a=N^{-1}`$. If $`\sigma_{\min}\gt \eta_a`$, then for every eigenvalue $`\lambda=\pm\sigma_i`$ of $`H`$, $`|\lambda-i\eta_b|\ge|\lambda|\ge\frac1{\sqrt2}|\lambda-i\eta_a|`$, so

```math
\Big|\frac1{\lambda-i\eta_b}-\frac1{\lambda-i\eta_a}\Big|\le\frac{\sqrt2\,\eta_a}{|\lambda-i\eta_a|^2},\qquad|G_{jk}(i\eta_b)-G_{jk}(i\eta_a)|\le\sqrt2\,(\mathrm{Im}G_{jj}\,\mathrm{Im}G_{kk})^{1/2}(i\eta_a),
```

and $`\Gamma_{\eta_b}\le4\Gamma_{\eta_a}\prec1`$. If $`\sigma_{\min}\le\eta_a`$ we only use $`\Gamma_{\eta_b}\prec N^{c_1}`$. So $`\int N\phi E\Gamma_{\eta_b}^3\le N^\xi(1+N^{3c_1}\Pi(\eta_a))\le N^\xi(1+N^{3c_1-1/2+\xi})\le2N^\xi`$. By (6.1) $`A(\eta_b)\le N^{-1/2+2\xi}`$, and $`\Pi(\eta_b)\le4N^2\eta_b^2A(\eta_b)\le N^{-1/2-2c_1+3\xi}`$. $`\square`$

## 7. Regularization of the log-determinant

Let $`\delta=1/16`$ and $`\eta_0=N^{-3/4-\delta}`$.

**Proposition 7.1.** $`\displaystyle\int|\Delta f_{z_0}|\,E\,(h_{\eta_0}-h_0)\,d^2z\le N^{-\delta+\xi}`$ for every $`\xi\gt 0`$.

*Proof.* By (5.1) it suffices to bound $`\int N\phi\,Eg\,d^2z`$ with $`g=h_{\eta_0}-h_0=\sum_i\log(1+\eta_0^2/\sigma_i^2)\ge0`$. Let $`\eta_2=N^{-3/4-\delta/2}`$, $`\eta_b=N^{-1-c_1}`$.

*Case 1, $`\sigma_{\min}\gt \eta_2`$.* Then $`\sigma_i^{-2}\le2N^\delta(\sigma_i^2+\eta_1^2)^{-1}`$ for all $`i`$. So $`g\le2N^\delta\eta_0^2\sum_i(\sigma_i^2+\eta_1^2)^{-1}\prec N^\delta N^{-3/2-2\delta}N^{3/2}=N^{-\delta}`$ by Corollary 4.2(a).

*Case 2, $`\eta_b\lt \sigma_{\min}\le\eta_2`$.* The singular values above $`\eta_1`$ contribute $`\prec\eta_0^2N^{3/2}\le1`$. There are $`\prec1`$ others, each contributing at most $`C\log N`$. So $`g\prec1`$. The measure of this case is at most $`\Pi(\eta_2)\le N^{-\delta+\xi}`$.

*Case 3, $`\sigma_{\min}\le\eta_b`$.* By Corollary 4.3, with very high probability $`g\le(h_{\eta_1}-2N\log|z|-c_X)-\mathsf v\le N^\xi+|\mathsf v|`$ for all $`z`$ in the support of $`\phi`$. By Hölder's inequality on the product of the probability space and the plane with measure $`N\phi\,d^2z`$, Lemma 5.2 and Proposition 6.2, the contribution of this event is at most

```math
N^\xi\Pi(\eta_b)+N^{1/2+\xi}\,\Pi(\eta_b)^{1-1/p}\le2N^{1/2+\xi}N^{-(1/2+2c_1-\xi)(1-1/p)} .
```

For $`p`$ large and $`\xi`$ small this is at most $`N^{-2c_1+\xi'}=N^{-1/10+\xi'}`$ with $`\xi'`$ arbitrarily small.

*Exceptional events.* Let $`\mathcal E`$ be an event with $`P(\mathcal E)\le N^{-D}`$ that may depend on nothing but $`X`$. Then $`\int N\phi\,E1_{\mathcal E}(|h_{\eta_0}|+|h_0|)d^2z\le CP(\mathcal E)^{1/2}\big(\int N\phi\,E(|h_{\eta_0}|^2+|h_0|^2)d^2z\big)^{1/2}`$. The last integral is at most $`N^{C}`$, since $`\int N\phi\log^2|z-\lambda|\,d^2z\le C\log^2N\,(1+\log^2(1+|\lambda|))`$ for all $`\lambda`$, and $`E\log^2(1+\|X\|)`$ is bounded by a power of $`N`$. The high probability statements used above hold simultaneously in $`z`$, so their exceptional events depend on $`X`$ only. $`\square`$

## 8. Comparison of the regularized log-determinants

Take $`X`$ and $`X^G`$ independent and $`X_s=\sqrt{1-s}\,X+\sqrt s\,X^G`$, $`0\le s\le1`$. Every $`X_s`$ belongs to the model of Section 0 with moment bounds independent of $`s`$. So all results above hold for $`X_s`$ uniformly in $`s`$.

**Proposition 8.1.** $`\displaystyle\Big|\int\Delta f_{z_0}(z)\,E\big[h_{\eta_0}^{X}(z)-h_{\eta_0}^{X^G}(z)\big]d^2z\Big|\le N^{-1/4+3\delta+\xi}`$ for every $`\xi\gt 0`$.

*Proof.* Let $`F(X)=h_{\eta_0}^X(z)=\log|\det(H-i\eta_0)|`$ with $`z`$ in the support of $`\phi`$. Set $`\psi=N^{-1/4+\delta}`$. By Corollary 4.2(b), with $`\frac1{N\eta_0}=N^{-1/4+\delta}`$, for $`X_s`$ and deterministic unit vectors $`x,y`$

```math
|\langle x,(G-M_0)y\rangle|\prec\psi,\qquad\Gamma:=\Gamma_{\eta_0}\prec1.\tag{8.1}
```

*Derivatives.* For $`a\lt b`$ let $`\Delta_{ab}=\partial_{X_{ab}}H=e_ae_{\hat b}^T+e_be_{\hat a}^T`$, $`\Delta_{ab}^*=\bar\partial_{X_{ab}}H`$, and $`\Delta_{aa}=e_ae_{\hat a}^T`$. For $`k\ge1`$ a derivative of order $`k`$ of $`F`$ in $`X_{ab},\bar X_{ab}`$ is $`(-1)^{k-1}`$ times a sum of terms $`\mathrm{Tr}\,G\Delta^{(1)}G\Delta^{(2)}\cdots G\Delta^{(k)}`$ with $`\Delta^{(i)}\in\{\Delta_{ab},\Delta_{ab}^*\}`$. Each term is a sum of at most $`2^k`$ products of $`k`$ entries of $`G`$, and it is bounded by $`C_k\Gamma^k`$.

*Expansion in one entry.* Let $`x_s=\sqrt{1-s}\,x+\sqrt s\,x^G`$ be the entry $`(a,b)`$ of $`X_s`$ and $`\mu_{jk}(s)=E x_s^j\bar x_s^k`$. By the chain rule $`\frac d{ds}EF(X_s)`$ is the sum over $`a\le b`$ of the derivatives in which only the $`s`$ in the entry $`(a,b)`$ is differentiated, that is of $`E[\dot x_s\partial F+\dot{\bar x}_s\bar\partial F]`$ with $`\dot x_s=-\frac{x}{2\sqrt{1-s}}+\frac{x^G}{2\sqrt s}`$. Expand $`\partial F,\bar\partial F`$ in $`x_s`$ at $`0`$ to order three. This gives

```math
\sum_{2\le j+k\le4}\frac{\mu_{jk}'(s)}{j!\,k!}\,E\,\partial^j\bar\partial^kF\big|_{x_s=0}+O\big(E|\dot x_s||x_s|^4\sup|\nabla^5F|\big).
```

Since $`x`$ and $`x^G`$ are independent and centered, $`\mu_{jk}(s)`$ is a combination of $`(1-s)^{i/2}s^{l/2}`$ with $`i+l=j+k`$ and $`i,l\ne1`$. So $`|\mu'_{jk}|\le CN^{-(j+k)/2}`$. Next, for $`j+k=3`$ a Taylor expansion gives $`E\partial^j\bar\partial^kF|_{x_s=0}=E\partial^j\bar\partial^kF(X_s)+O(E|x_s|^2\sup|\nabla^5F|)`$. The first order term vanishes because $`Ex_s=0`$ and $`x_s`$ is independent of the other entries. For $`j+k=4`$ the replacement costs $`O(E|x_s|\sup|\nabla^5F|)`$. As in Lemma 6.1 the suprema over the segment are $`\prec1`$ by (8.1), and exceptional events are negligible since all derivatives are bounded by powers of $`\eta_0^{-1}`$. So for $`a\lt b`$, where $`\mu_{jk}'=0`$ for $`j+k=2`$,

```math
\text{contribution of }(a,b)=\sum_{3\le j+k\le4}\frac{\mu'_{jk}(s)}{j!k!}E\,\partial^j\bar\partial^kF(X_s)+O\big(N^{-5/2+\xi}(s^{-1/2}+(1-s)^{-1/2})\big).
```

The errors sum to $`N^{-1/2+\xi}`$ times an integrable function of $`s`$. The numbers $`\mu'_{jk}`$ do not depend on $`(a,b)`$, because the entries above the diagonal have a common law.

*Third order.* Let $`j+k=3`$. By symmetry in $`a,b`$ we may sum over $`a\ne b`$ with a factor $`\frac12`$. Each term is a product of three entries of $`G`$. The row and column indices of these entries are the ends of three matrices $`\Delta^{(i)}`$, and each $`\Delta^{(i)}`$ has one end in $`\{a,\hat a\}`$ and one in $`\{b,\hat b\}`$. So three of the six indices are of $`a`$-type and three of $`b`$-type. Call an entry *mixed* if it has one index of each type. The number of mixed entries is odd, so it is $`1`$ or $`3`$. For mixed entries $`(M_0)_{jk}=0`$ since $`a\neq b`$, so they are $`\prec\psi`$. Three mixed entries contribute to the sum over $`a\ne b`$ at most $`N^{2+\xi}\psi^3`$. With one mixed entry the term is $`G_{xy}\,G_{x'x''}\,G_{y'y''}`$ (or with $`G_{yx}`$, treated in the same way), where $`x,x',x''\in\{a,\hat a\}`$ and $`y,y',y''\in\{b,\hat b\}`$, and the choice of hats does not depend on $`a,b`$. Write $`G_{x'x''}=\alpha+\Lambda_a`$, $`G_{y'y''}=\beta+\Lambda'_b`$, where $`\alpha,\beta`$ are the corresponding entries of $`M_0`$. They do not depend on $`a,b`$, and $`\Lambda_a,\Lambda_b'\prec\psi`$. Let $`e`$ be the unit vector $`N^{-1/2}\sum_be_y`$ and $`e'=N^{-1/2}\sum_ae_x`$. Then $`\sum_{b\ne a}G_{xy}=\sqrt N\,G_{xe}-O(\Gamma)`$, and $`|G_{xe}|\prec N^{-1/2}+\psi`$ because $`|(M_0)_{xe}|\le CN^{-1/2}`$. So

```math
\Big|\sum_{a\ne b}\alpha\beta G_{xy}\Big|\le CN|G_{e'e}|+CN\Gamma\prec N,\qquad\Big|\sum_{a\neq b}\beta\Lambda_aG_{xy}\Big|\prec N\psi(\sqrt N\psi+1)\le2N^{3/2}\psi^2,
```

the same for $`\alpha\Lambda_b'`$, and $`|\sum_{a\ne b}\Lambda_a\Lambda'_bG_{xy}|\prec N^2\psi^3`$. Since $`|\mu'_{jk}|\le CN^{-3/2}`$, the third order terms contribute

```math
\prec N^{-1/2}+\psi^2+N^{1/2}\psi^3\le3N^{-1/4+3\delta}.
```

*Fourth order.* Let $`j+k=4`$. Now four indices are of $`a`$-type and four of $`b`$-type, so the number of mixed entries is even. Terms with at least two mixed entries contribute $`\prec N^{-2}N^2\psi^2=\psi^2`$. In terms without mixed entries replace each entry of $`G`$ by the entry of $`M_0`$. This costs $`\prec\psi`$. The entries of $`M_0`$ that occur are $`(M_0)_{aa}=(M_0)_{\hat a\hat a}=0`$, $`(M_0)_{a\hat a}=-1/\bar z`$, $`(M_0)_{\hat aa}=-1/z`$. So the leading part is $`\sum_{i+j=4}C_{ij}(s,N)z^{-i}\bar z^{-j}`$ with bounded $`C_{ij}`$, up to an error $`\prec\psi+\psi^2`$.

*Diagonal entries.* For $`a=b`$ the terms with $`j+k\ge3`$ and the remainders contribute $`\prec N\cdot N^{-3/2}`$. For $`j+k=2`$ we have $`|\mu'_{jk}|\le C/N`$, and the replacement of $`x_s=0`$ by $`X_s`$ costs $`N\cdot N^{-1}\cdot N^{-1/2+\xi}`$. The second derivatives are sums of products of two entries of $`G`$ with both indices in $`\{a,\hat a\}`$. Replace them by the entries of $`M_0`$ with an error $`\prec\psi`$. The leading part is $`\sum_{i+j=2}C'_{ij}(s,N)z^{-i}\bar z^{-j}`$.

*Conclusion.* We have shown $`\frac d{ds}EF(X_s)=g_s(z)+O\big(N^{-1/4+3\delta+\xi}(s^{-1/2}+(1-s)^{-1/2})\big)`$ uniformly on the support of $`\phi`$, where $`g_s`$ is a smooth function on $`\frac12\lt |z|\lt 2`$ with derivatives bounded uniformly in $`s`$ and $`N`$. (Note $`\psi=N^{-1/4+\delta}\le N^{-1/4+3\delta}`$.) Integrate against $`\Delta f_{z_0}`$ and over $`s`$. The error contributes $`CN^{-1/4+3\delta+\xi}`$ by (5.1). The leading part contributes $`\int f_{z_0}\Delta g_s\,d^2z=O(N^{-1})`$, since $`f_{z_0}`$ is bounded with support of area $`C/N`$. $`\square`$

## 9. Proof of the theorems

*Proof of Theorem 1.* Since $`\frac1{2\pi}\Delta\log|z-\lambda|=\delta_\lambda`$ in the sense of distributions and $`h_0(z)=2\sum_i\log|z-\lambda_i|`$,

```math
E\sum_if_{z_0}(\lambda_i)=\frac1{4\pi}\int\Delta f_{z_0}(z)\,Eh_0(z)\,d^2z .
```

The exchange of expectation and integral is justified by the last estimate in the proof of Proposition 7.1. Replace $`h_0`$ by $`h_{\eta_0}`$ for $`X`$ and for $`X^G`$ with Proposition 7.1, which holds for both. The error is $`N^{-\delta+\xi}`$. Compare $`h_{\eta_0}`$ for $`X`$ and $`X^G`$ with Proposition 8.1. The error is $`N^{-1/4+3\delta+\xi}`$. For $`\delta=\frac1{16}`$ both are $`N^{-1/16+\xi}`$. All bounds are uniform in $`|z_0|=1`$. For bounded $`N`$ the claim is trivial. $`\square`$

*Proof of Theorem 2.* Akemann, Fyodorov and Savin work with $`\sqrt2X^G`$, whose limiting spectrum has radius $`\sqrt2`$. For its radial density $`\rho(r)`$, normalized to total mass one, they derive for every $`N\ge2`$, with $`x=\frac N2r^2`$ and $`k(x)=x^{N/2}e^{-x/2}`$

```math
\rho(r)=\frac{2\sqrt N}{\Gamma(N+2)}\Big\{\sqrt{\tfrac x2}\Big[k^2+\Big(N-\frac x2\Big)\Gamma(N,x)\Big]+2^{N/2}\gamma\Big(\tfrac{N+3}2,\tfrac x2\Big)\Big[k+\frac{(N-1-x)\Gamma(N,x)}{2k}\Big]\Big\}.
```

Let $`x=N+\sqrt N\varsigma`$ with $`\varsigma`$ in a compact set. All limits below are uniform there. By Stirling's formula and the central limit theorem for Gamma variables (whose limit distribution function is continuous, so convergence is uniform), $`\Gamma(N,x)/\Gamma(N)\to\frac12\mathrm{erfc}(\varsigma/\sqrt2)`$, $`\gamma(\frac{N+3}2,\frac x2)/\Gamma(\frac{N+3}2)\to\frac12\mathrm{erfc}(-\varsigma/2)`$, $`k(x)=N^{N/2}e^{-N/2}e^{-\varsigma^2/4}(1+o(1))`$ and $`\Gamma(N)=N^Ne^{-N}\sqrt{2\pi/N}(1+o(1))`$. As $`r\to\sqrt2`$ and $`\sqrt{x/2}=\sqrt Nr/2`$, the first part of $`\rho(r)/r`$ is $`\frac{N}{\Gamma(N+2)}[k^2+(N-\frac x2)\Gamma(N,x)]\to\frac14\mathrm{erfc}(\varsigma/\sqrt2)`$, because $`Nk^2/\Gamma(N+2)=O(N^{-1/2})`$. In the second part

```math
\frac{2\sqrt N}{\sqrt2\,\Gamma(N+2)}2^{N/2}\Gamma\Big(\frac{N+3}2\Big)N^{N/2}e^{-N/2}\to\frac1{\sqrt2},\qquad\frac{(N-1-x)\Gamma(N,x)}{2k\,N^{N/2}e^{-N/2}}\to-\sqrt{\frac\pi2}\,\frac\varsigma2\,e^{\varsigma^2/4}\mathrm{erfc}\Big(\frac\varsigma{\sqrt2}\Big).
```

So $`\rho(r)/r\to\Theta(\varsigma)`$. This is their eq. (12) and (13).

The mean density of $`\sqrt2X^G`$ per unit area is $`N\rho(r)/(2\pi r)`$. For $`X^G`$ at $`z`$ it is $`\frac N\pi\,\rho(r)/r`$ with $`r=\sqrt2|z|`$. At $`z=z_0(1+N^{-1/2}w)`$ we have $`\varsigma=\sqrt N(|z|^2-1)=2\mathrm{Re}w+O(N^{-1/2})`$ for $`w`$ in a compact set. After the change of variables the density in $`w`$ is $`\frac1\pi\rho(r)/r\to\frac1\pi\Theta(2\mathrm{Re}w)`$, uniformly on compact sets. This is Theorem 2 for $`X^G`$. With Theorem 1 it follows for $`X`$ and $`f\in C_c^2`$. For continuous $`f`$ with compact support, approximate $`f`$ uniformly by $`C_c^2`$ functions supported in a fixed ball, and dominate the indicator of that ball by a nonnegative $`C_c^2`$ function, whose expectation stays bounded. $`\square`$

## 10. Remarks

1. **What is used from the literature.** The bound on the error matrix (arXiv 1705.10661, Theorem 4.1, and Corollary 2.3 for the norm of $`X`$) and, only for Theorem 2, the exact Gaussian density (arXiv 2511.21643, eq. (9)). No least singular value theorem for discrete matrices is used. No comparison with the Gaussian ensemble is used for the small singular values.
2. **Closest earlier result.** Cipolloni, Erdős and Schröder, arXiv 1908.00969, Theorem 1, prove edge universality for matrices with independent identically distributed entries and no symmetry, for all correlation functions. The general strategy (Girko's formula, local law, Green function comparison) is theirs. The limit there is the Ginibre one. For correlated entries an extension is announced as an expectation in arXiv 2404.17512, Section 2.2.1, footnote 8, without proof. What is new here is the result for $`X=X^T`$, and three steps of the proof: the local law from the characteristics of (1.1) in the variable $`\log|z|`$ (Section 4), the bound on small singular values by integrating (1.1) over a window in $`z`$ (Section 6), and the removal of extremely small singular values by a subharmonicity argument (Section 5). Characteristics are a known tool for local laws. For instance arXiv 2509.15189, Section 3, uses them for independent entries at the edge, along a stochastic flow of the matrix. Here the matrix is fixed and only $`z`$ and $`\eta`$ move. Cusp universality for correlated Hermitian matrices (arXiv 2410.06813) concerns eigenvalues of Hermitian matrices and says nothing about the eigenvalues of $`X`$.
3. **Not covered.** Only the mean density is treated. Higher correlation functions, and laws without all moments, are not. The rate $`N^{-1/16+\xi}`$ is not claimed to be sharp. In simulations the deviation from the Gaussian density at the same $`N`$ is much smaller and falls by a factor of about 2.7 to 4.4 from $`N=25`$ to $`N=400`$ in the largest of six bins (file `runs/edge_decay.txt`).
