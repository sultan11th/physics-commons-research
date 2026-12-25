# Four qutrits: 8/9 is not the maximal geometric entanglement

## 0. Setting

For a tensor $`\varphi`$ in $`(\mathbb C^d)^{\otimes 4}`$ and vectors $`a,b,c,d`$ write
$`\varphi(a,b,c,d)=\sum\varphi_{ijkl}a_ib_jc_kd_l`$ (no conjugation), $`|\varphi|`$ for the Euclidean norm, and
$`\sigma(\varphi)=\max|\varphi(a,b,c,d)|`$ over unit vectors. The complex conjugates of unit vectors are all unit vectors, so
the largest squared overlap of a unit state $`\varphi`$ with a product state is $`\sigma(\varphi)^2`$, and
$`G(\varphi)=1-\sigma(\varphi)^2`$. For general $`\varphi\ne0`$ put $`m(\varphi)=\sigma(\varphi)^2/|\varphi|^2`$.
The function $`\sigma`$ is a norm and is invariant under local unitaries. The dot product $`u\cdot v=\sum u_iv_i`$ is bilinear.
$`\langle u,v\rangle=\sum\bar u_iv_i`$.

The letter $`d`$ is the local dimension or the fourth vector, as the context shows. Define

```math
X_{abcd}=\delta_{ac}\delta_{bd},\quad Y_{abcd}=\delta_{ad}\delta_{bc},\quad T=X-Y,\quad S=X+Y.
```

Then $`X(a,b,c,d)=(a\cdot c)(b\cdot d)`$ and $`Y(a,b,c,d)=(a\cdot d)(b\cdot c)`$. Counting entries gives $`|X|^2=|Y|^2=d^2`$ and
$`\langle X,Y\rangle=d`$. For $`d=3`$: $`|T|^2=12`$, $`|S|^2=24`$, $`\langle T,S\rangle=0`$.

The counterexample is $`\psi=T/\sqrt{12}`$ for $`d=3`$. It has 12 nonzero amplitudes $`\pm1/\sqrt{12}`$.

## 1. Claim 1: $`G(\psi)=11/12\gt 8/9`$

**Theorem 1.** For $`d=3`$, $`\sigma(T)=1`$. So $`G(\psi)=11/12`$, and the answer to the question is no.
Every unit state $`\varphi`$ with Euclidean distance $`|\varphi-\psi|\le 0.044`$ also has $`G(\varphi)\gt 8/9`$.

*Proof.* The identity $`\sum_k\varepsilon_{kab}\varepsilon_{kcd}=\delta_{ac}\delta_{bd}-\delta_{ad}\delta_{bc}`$ gives
$`T(a,b,c,d)=(a\times b)\cdot(c\times d)`$. Cauchy-Schwarz gives $`|T(a,b,c,d)|\le|a\times b|\,|c\times d|`$. The Lagrange identity
$`|a\times b|^2=|a|^2|b|^2-|\langle a,b\rangle|^2`$ bounds both factors by 1 for unit vectors. The basis vectors $`(e_0,e_1,e_0,e_1)`$ give
$`T=1`$. Hence $`\sigma(T)=1`$ and $`m(T)=1/12\lt 1/9`$.
For the second statement, $`\sigma(\varphi)\le\sigma(\psi)+\sigma(\varphi-\psi)\le 1/\sqrt{12}+0.044\lt 1/3`$. $`\square`$

*Remark (the reference state).* If a unit state has two-party marginal $`\rho_{12}=I/9`$, then for unit product vectors its squared overlap is at most
$`\langle ab|\rho_{12}|ab\rangle=1/9`$, because projecting parties 3 and 4 onto $`|cd\rangle`$ cannot increase the probability of finding $`|ab\rangle`$. The reference state of the question
has this marginal and amplitude $`1/3`$ on $`|0000\rangle`$, so its largest squared overlap is exactly $`1/9`$.

## 2. Claim 2: a one-parameter family with an exact value

**Lemma 2.** Let $`x,y\in\mathbb C`$, let $`a,b\in\mathbb C^d`$ be unit vectors, $`p=|\langle a,b\rangle|^2`$, and $`W=x\,ab^T-y\,ba^T`$.
Then $`W`$ has rank at most 2, and its two largest singular values satisfy

```math
s_1^2+s_2^2=|x|^2+|y|^2-2p\,\mathrm{Re}(x\bar y),\qquad s_1s_2=|xy|(1-p).
```

*Proof.* The squared Frobenius norms of $`ab^T`$ and $`ba^T`$ are 1 and their inner product is $`\langle ba^T,ab^T\rangle=\langle b,a\rangle\langle a,b\rangle=p`$. This gives
the first formula. For the second write $`W=AJA^T`$ with $`A=[a\ b]`$ ($`d\times2`$) and 
```math
J=\begin{pmatrix}0&x\\-y&0\end{pmatrix}
```
.
Write $`A=QR`$ with $`Q`$ having orthonormal columns and $`R`$ of size $`2\times 2`$. Then $`W=Q(RJR^T)Q^T`$ has the singular values of $`RJR^T`$ (and zeros), and
$`|\det(RJR^T)|=|\det R|^2|\det J|=\det(A^*A)\,|xy|=(1-p)|xy|`$. $`\square`$

For fixed $`a,b`$ the maximum of $`|(xX-yY)(a,b,c,d)|=|c^TWd|`$ over unit $`c,d`$ is $`s_1`$. So

```math
\sigma(xX-yY)^2=\max_{0\le p\le1}\Big(h+\sqrt{h^2-|xy|^2(1-p)^2}\Big),\quad h=\tfrac12\big(|x|^2+|y|^2\big)-p\,\mathrm{Re}(x\bar y),\tag{1}
```

because every $`p\in[0,1]`$ occurs (here $`d\ge2`$). The root is real since $`h=(s_1^2+s_2^2)/2\ge s_1s_2`$.

**Theorem 2.** Let $`d\ge2`$, $`|t|\le\pi/2`$ and $`T_t=e^{it}X-e^{-it}Y`$. Then $`|T_t|^2=2d^2-2d\cos2t`$ and

```math
\sigma(T_t)^2=\frac1{\cos^2t}\ \ (|t|\le\pi/4),\qquad \sigma(T_t)^2=4\sin^2t\ \ (\pi/4\le|t|\le\pi/2).
```

For $`d=3`$ this gives $`m(T_t)=1/(12c(2-c))`$ with $`c=\cos^2t\ge\frac12`$, and $`G\gt 8/9`$ holds exactly for $`|t|\lt \pi/4`$.

*Proof.* The norm is $`d^2+d^2-2\,\mathrm{Re}(e^{2it})\,d`$. Put $`C=\cos2t`$. In (1) we have $`|xy|=1`$ and $`h=1-pC`$. A number $`m\ge h`$ satisfies
$`m\ge h+\sqrt{h^2-(1-p)^2}`$ if and only if $`q(m)=m^2-2mh+(1-p)^2\ge0`$.

*Case $`C\ge0`$.* Let $`m=2/(1+C)=1/\cos^2t`$. Then $`m\ge1\ge h`$. Since $`mC-1=-(m-1)`$,

```math
q(m)=p^2+2p(mC-1)+(m-1)^2=\big(p-(m-1)\big)^2\ge0 .
```

So $`\sigma^2\le m`$. At $`p=m-1=\tan^2t\in[0,1]`$ we have $`q(m)=0`$, so $`m`$ is a root of $`q`$ with $`m\ge h`$, which is the larger root. Hence $`\sigma^2=m`$.

*Case $`C\lt 0`$.* Let $`m=2(1-C)=4\sin^2t`$. Then $`m-h=1-(2-p)C\gt 0`$ and $`q(m)=(1-p)\big(1-p-4C(1-C)\big)\ge0`$. At $`p=1`$ the value in (1) is
$`2h=2(1-C)=m`$. Hence $`\sigma^2=m`$.

For $`d=3`$ and $`c=\cos^2t\ge\frac12`$: $`|T_t|^2=18-6(2c-1)=12(2-c)`$, so $`m(T_t)=1/(12c(2-c))`$. This is below $`1/9`$ exactly when $`c(2-c)\gt 3/4`$, that is
$`c\gt 1/2`$. For $`c\le\frac12`$: $`m(T_t)=4(1-c)/(12(2-c))=(1-c)/(3(2-c))`$, which decreases in $`c`$ and equals $`1/9`$ at $`c=\frac12`$, so it is at least $`1/9`$. $`\square`$

*Remark.* For $`d=2`$ and $`t=\pi/6`$ the value is $`2/9`$. Applying the matrix $`\varepsilon`$ to parties 3 and 4 turns $`T_{\pi/6}`$ into a multiple of the
Higuchi-Sudbery state (or its conjugate). So the known four-qubit state and the state $`\psi`$ belong to the same family. The value $`2/9`$ of that state is known.

## 3. Claim 3: optimality among the invariant states

The tensors $`xX-yY`$ are exactly the tensors fixed by all $`U\otimes U\otimes\bar U\otimes\bar U`$, $`U\in U(d)`$. (Reading a tensor as an operator on
$`\mathbb C^d\otimes\mathbb C^d`$, this is the commutant of $`\{U\otimes U\}`$, which is spanned by the identity and the swap by Schur-Weyl duality.)

**Theorem 3.** Let $`(x,y)\neq(0,0)`$. For $`d\ge3`$, $`m(xX-yY)\ge\frac1{2d(d-1)}`$, with equality for $`x=y`$. For $`d=2`$, $`m(xX-yY)\ge\frac29`$, with equality for $`t=\pi/6`$.

*Proof.* Scale so that $`|x|^2+|y|^2=2`$, and put $`C=\mathrm{Re}(x\bar y)\in[-1,1]`$. The norm $`2d^2-2dC`$ and the number $`h=1-pC`$ depend on $`C`$ only.
Since $`|xy|\le1`$, every value in (1) is at least the value with $`|xy|`$ replaced by 1. That is the value for $`T_t`$ with $`\cos2t=C`$. So

```math
\sigma(xX-yY)\ge\sigma(T_t),\qquad |xX-yY|=|T_t|,\qquad \cos 2t=C.\tag{2}
```

It remains to minimise $`m(T_t)`$. For $`C\ge0`$ it equals $`1/(d(1+C)(d-C))`$. The derivative of $`(1+C)(d-C)`$ is $`d-1-2C`$. For $`d\ge3`$ it is nonnegative on
$`[0,1]`$, so the largest value is $`2(d-1)`$ at $`C=1`$. For $`d=2`$, $`(1+C)(2-C)=\frac94-(C-\frac12)^2\le\frac94`$. For $`C\lt 0`$,
$`m(T_t)=\frac{1-C}{d(d-C)}\ge\frac1{d^2}`$, because the difference is $`\frac{-C(d-1)}{d^2(d-C)}\ge0`$. And $`\frac1{d^2}\ge\frac1{2d(d-1)}`$ for $`d\ge2`$, and $`\frac14\gt \frac29`$. $`\square`$

So $`G(T/|T|)=1-\frac1{2d(d-1)}`$ for all $`d\ge2`$. This exceeds $`1-1/d^2`$ for every $`d\ge3`$.

## 4. Claim 4: optimality among states antisymmetric in (1,2) and in (3,4)

**Theorem 4.** Let $`d=3`$ and let $`\varphi`$ be a unit state that is antisymmetric under the exchange of parties 1, 2 and of parties 3, 4. Then
$`\sigma(\varphi)^2\ge1/12`$, with equality if and only if $`\varphi`$ is locally unitarily equivalent to $`\psi`$.

*Proof.* The tensors $`\varepsilon_k/\sqrt2`$, $`(\varepsilon_k)_{ab}=\varepsilon_{kab}`$, are an orthonormal basis of the antisymmetric tensors in $`\mathbb C^3\otimes\mathbb C^3`$. So
$`\varphi=\frac12\sum M_{kl}\,\varepsilon_k\otimes\varepsilon_l`$ with $`\sum|M_{kl}|^2=1`$, and $`\varphi(a,b,c,d)=\frac12(a\times b)^TM(c\times d)`$. For unit
$`a,b`$ the vector $`a\times b`$ has norm at most 1, and every unit vector occurs. (Given a unit vector $`n`$, take $`a,b`$ orthonormal and orthogonal to $`\bar n`$, and adjust a phase.)
Hence $`\sigma(\varphi)=\frac12s_{\max}(M)`$. Since $`1=\sum s_i(M)^2\le3s_{\max}^2`$, we get $`\sigma^2\ge\frac1{12}`$, with equality if and only if $`M=V/\sqrt3`$ with $`V`$ unitary.
For unitary $`U`$ we have $`(Ua)\times(Ub)=\det(U)\,\bar U(a\times b)`$. So acting with a unitary on parties 1 and 2 multiplies $`M`$ from the left by an arbitrary unitary,
and all such $`\varphi`$ are locally equivalent to the one with $`M=I/\sqrt3`$, which is $`\psi`$. $`\square`$

## 5. Claim 5: $`\psi`$ is a strict local maximum of $`G`$

Let $`d=3`$. Let $`K`$ be the compact group of maps $`e^{i\chi}U_1\otimes U_2\otimes U_3\otimes U_4`$, and $`\mathcal O=K\psi`$.

**Theorem 5.** There is $`\delta\gt 0`$ such that every unit state $`\varphi`$ with distance less than $`\delta`$ from $`\mathcal O`$ satisfies $`G(\varphi)\le11/12`$, with equality
only for $`\varphi\in\mathcal O`$.

The number $`\delta`$ is not computed. The proof uses exact ranks computed by `verify.py` (Lemma 5.1). It needs three lemmas. All orthogonality is for the real inner product $`\mathrm{Re}\langle\cdot,\cdot\rangle`$ on
the real space $`V=(\mathbb C^3)^{\otimes4}`$ of dimension 162.

**Maximisers.** For orthonormal $`a,b`$, $`|\zeta|=1`$ and real $`\beta`$ put

```math
c=\cos\beta\,\bar a+\sin\beta\,\zeta\bar b,\qquad d=\cos\beta\,\bar b-\sin\beta\,\bar\zeta\bar a.
```

These are orthonormal, $`a\cdot c=b\cdot d=\cos\beta`$, $`a\cdot d=-\bar\zeta\sin\beta`$ and $`b\cdot c=\zeta\sin\beta`$. So $`T(v)=1`$ and $`S(v)=\cos2\beta`$ for $`v=(a,b,c,d)`$.
Let $`\mathcal M`$ be the compact set of all these $`v`$. For $`\xi\in V`$ write $`\ell_v(\xi)=\mathrm{Re}\,\xi(v)`$.

**Lemma 5.1.** Let $`\mathcal T`$ be the tangent space of $`K T`$ at $`T`$, spanned over the reals by $`iH_kT`$ with $`H`$ Hermitian acting on party $`k`$. (Scalars $`H`$ give $`iT`$.) Let
$`N=\{\xi:\ell_v(\xi)=0\ \forall v\in\mathcal M\}`$. Then $`N=\mathcal T\oplus\mathbb R\,iS`$, an orthogonal sum, and $`\dim N=26`$. Also, if $`\ell_v(\xi)=0`$ and
$`\partial_\beta\ell_v(\xi)=0`$ for all $`v\in\mathcal M`$ with $`\beta=\pi/4`$, then $`\xi\in N`$.

*Proof.* (a) $`\mathcal T\subseteq N`$: for $`v\in\mathcal M`$ and a one-parameter subgroup $`g_s`$ of $`K`$, the function $`s\mapsto\mathrm{Re}\,(g_sT)(v)`$ is at most
$`\sigma(T)=1`$ and equals 1 at $`s=0`$, so its derivative vanishes. (b) $`iS\in N`$: $`\mathrm{Re}(i\cos2\beta)=0`$. (c) $`iS\perp\mathcal T`$, and $`\mathcal T`$ has dimension at least 25: this
is an integer computation. The 36 integer vectors $`iH_kT`$ (with $`H`$ in the standard basis of Hermitian matrices) are orthogonal to $`iS`$ and have rank at least 25, since their rank
modulo the prime $`2^{31}-1`$ is 25. So $`\dim N\ge26`$. (d) Let $`N'`$ be the space of $`\xi`$ that satisfy the two conditions at $`\beta=\pi/4`$. Then $`N\subseteq N'`$. For 200 choices of rational
orthonormal $`a,b`$ and rational unit $`\zeta`$, generated by the seeded generator in `verify.py`, the functionals $`\ell_v`$ and $`\partial_\beta\ell_v`$ at $`\beta=\pi/4`$, multiplied by 2, are rational vectors.
Their rank modulo $`2^{31}-1`$ is 136. A rank modulo a prime is a lower bound for the rational rank, so $`\dim N'\le162-136=26`$. Therefore
$`26\le\dim(\mathcal T\oplus\mathbb R iS)\le\dim N\le\dim N'\le26`$, and all are equal. The ranks are computed by `verify.py`. $`\square`$

**Lemma 5.2 (averaging).** Let $`\eta\in V`$ be orthogonal to $`X,Y,iX,iY`$. Then the average of $`\eta(Ua,Ub,\bar Uc,\bar Ud)`$ over Haar measure on $`U(3)`$ is 0 for all $`a,b,c,d`$.
For $`\xi=zS+wT+\eta`$ with $`z,w\in\mathbb C`$: $`\sigma(\xi)\ge\sigma(zS+wT)`$.

*Proof.* The average of the unitary operators $`\xi\mapsto\xi(U\cdot,U\cdot,\bar U\cdot,\bar U\cdot)`$ is the orthogonal projection onto the invariant tensors, which are
$`\mathrm{span}_{\mathbb C}(X,Y)=\mathrm{span}_{\mathbb C}(S,T)`$ by Section 3. It kills $`\eta`$. The second statement holds since $`\sigma`$ is a norm that is invariant under these operators. $`\square`$

**Lemma 5.3.** There is $`\kappa\gt 0`$ with $`\max_{v\in\mathcal M}\ell_v(\xi)\ge\kappa|\xi|`$ for every $`\xi=\alpha S+\eta`$ with $`\alpha`$ real, $`\eta\perp X,Y,iX,iY`$ and $`\xi\perp N`$.

*Proof.* The set of such $`\xi`$ is a real linear space. The left side is continuous in $`\xi`$, so by compactness of the unit sphere it is enough to show that it is positive for $`\xi\neq0`$. The set
$`\mathcal M`$ is mapped to itself by $`(a,b,c,d)\mapsto(Ua,Ub,\bar Uc,\bar Ud)`$. By Lemma 5.2 the average of $`\ell_v(\xi)`$ over $`U`$ is $`\alpha\cos2\beta`$, and the average of this over
$`\beta\in[0,2\pi]`$ is 0. If $`\ell_v(\xi)\le0`$ on $`\mathcal M`$, then this continuous function with zero mean vanishes on $`\mathcal M`$. So $`\xi\in N`$ and $`\xi\perp N`$, hence $`\xi=0`$. $`\square`$

*Proof of Theorem 5.* Suppose the theorem fails. Then there are unit states $`\varphi_n\notin\mathcal O`$ with distance to $`\mathcal O`$ tending to 0 and $`m(\varphi_n)\le1/12`$.

*Step 1 (normal form).* Choose $`g\in K`$ that maximises $`\mathrm{Re}\langle g\varphi_n,T\rangle`$, and let $`r=\mathrm{Re}\langle g\varphi_n,T\rangle/12\gt 0`$.
Replace $`\varphi_n`$ by $`g\varphi_n/r=T+\xi_n`$. Then $`\xi_n\perp T`$. By maximality $`\mathrm{Re}\langle L(T+\xi_n),T\rangle=0`$ for all $`L`$ in the Lie algebra of $`K`$. These $`L`$ are
anti-Hermitian, so $`\mathrm{Re}\langle LT,T\rangle=0`$ and $`\mathrm{Re}\langle\xi_n,LT\rangle=0`$, that is $`\xi_n\perp\mathcal T`$. Also $`\xi_n\to0`$, and $`\xi_n\ne0`$ because
$`\varphi_n\notin\mathcal O`$. Since $`\xi_n\perp T,iT`$, its projection to the invariant tensors is a complex multiple of $`S`$. So (dropping $`n`$)

```math
\xi=i\tau S+\zeta,\qquad\zeta=\alpha S+\eta,\qquad \tau,\alpha\in\mathbb R,\ \eta\perp X,Y,iX,iY.
```

Because $`iS\perp\mathcal T`$ and $`\xi\perp\mathcal T`$, we have $`\zeta\perp\mathcal T`$. Also $`\zeta\perp iS`$. By Lemma 5.1, $`\zeta\perp N`$. Put $`\rho^2=\tau^2+\alpha^2`$. Then
$`|T+\xi|^2=12+24\rho^2+|\eta|^2`$, and the assumption reads

```math
\sigma(T+\xi)^2\le1+2\rho^2+\tfrac1{12}|\eta|^2.\tag{3}
```

*Step 2 (invariant part).* By Lemma 5.2, $`\sigma(T+\xi)\ge\sigma(T+(\alpha+i\tau)S)`$. Here $`T+(\alpha+i\tau)S=xX-yY`$ with $`x=1+\alpha+i\tau`$, $`y=1-\alpha-i\tau`$.
So $`|x|^2+|y|^2=2(1+\rho^2)`$ and $`\mathrm{Re}(x\bar y)=1-\rho^2`$. By (2), applied after scaling by $`(1+\rho^2)^{-1/2}`$, and Theorem 2 with
$`C=(1-\rho^2)/(1+\rho^2)\ge0`$ (for $`\rho\le1`$), $`\sigma(xX-yY)^2\ge(1+\rho^2)\cdot\frac2{1+C}=(1+\rho^2)^2`$. With (3) this gives

```math
|\eta|^2\ge12\rho^4\ge12\tau^4.\tag{4}
```

*Step 3 (first order).* For $`v\in\mathcal M`$, $`\sigma(T+\xi)\ge\mathrm{Re}(T+\xi)(v)=1+\ell_v(\zeta)`$. Lemma 5.3 gives $`\sigma(T+\xi)\ge1+\kappa|\zeta|`$. Since
$`|\zeta|^2=24\alpha^2+|\eta|^2`$, the right side of (3) is $`1+2\tau^2+\frac1{12}|\zeta|^2`$. So $`2\kappa|\zeta|\le2\tau^2+\frac1{12}|\zeta|^2`$. As soon as $`|\zeta|\le12\kappa`$ this
gives $`|\zeta|\le2\tau^2/\kappa`$. In particular $`\tau\ne0`$, since otherwise $`\xi=0`$. Put $`\omega=\zeta/\tau^2`$. The sequence $`\omega_n`$ is bounded. Pass to a subsequence with
$`\omega_n\to\omega_\infty=\alpha_\infty S+\eta_\infty`$. Then $`\omega_\infty\perp N`$, and (4) gives $`|\eta_\infty|^2\ge12`$.

*Step 4 (second order).* Let $`v=(a,b,c,d)\in\mathcal M`$, $`x=\cos2\beta`$, $`s=\sin2\beta`$. Use the test vectors

```math
b_\tau=b+\tau\mu a,\quad d_\tau=d+\tau\nu c,\qquad\mu=i\zeta s,\quad\nu=-i\bar\zeta s ,
```

where $`\zeta`$ is now the phase in the definition of $`v`$. Since $`T`$ is antisymmetric in its first two and in its last two arguments, $`T(a,b_\tau,c,d_\tau)=T(v)=1`$. Further
$`S(a,a,c,d)=2(a\cdot c)(a\cdot d)=-\bar\zeta s`$ and $`S(a,b,c,c)=2(a\cdot c)(b\cdot c)=\zeta s`$. So

```math
S(a,b_\tau,c,d_\tau)=x+\tau(-\bar\zeta s\mu+\zeta s\nu)+O(\tau^2)=x-2i\tau s^2+O(\tau^2).
```

Hence, with $`\xi=i\tau S+\tau^2\omega`$ and uniformly in $`v\in\mathcal M`$,

```math
(T+\xi)(a,b_\tau,c,d_\tau)=1+i\tau x+2\tau^2s^2+\tau^2\omega(v)+O(|\tau|^3).
```

Its modulus is $`1+\tau^2\big(2s^2+\ell_v(\omega)+\frac12x^2\big)+O(|\tau|^3)`$. Since $`a\perp b`$ and $`c\perp d`$, the product of the norms of the test vectors is $`1+\tau^2s^2`$. Therefore, with $`s^2=1-x^2`$,

```math
\sigma(T+\xi)\ge1+\tau^2\big(1-\tfrac12x^2+\ell_v(\omega)\big)+O(|\tau|^3).
```

On the other side, $`\alpha`$ and $`|\eta|`$ are $`O(\tau^2)`$, so (3) gives $`\sigma(T+\xi)\le1+\tau^2+O(\tau^4)`$. In the limit

```math
\ell_v(\omega_\infty)\le\tfrac12\cos^22\beta\qquad\text{for all }v\in\mathcal M.\tag{5}
```

*Step 5 (conclusion).* At $`\beta=\pi/4`$ the right side of (5) is 0. By Lemma 5.2 the average of $`\ell_v(\omega_\infty)`$ over the $`U(3)`$ orbit of such a $`v`$ is
$`\alpha_\infty\cos2\beta=0`$. So $`\ell_v(\omega_\infty)=0`$ whenever $`\beta=\pi/4`$. Now fix $`a,b,\zeta`$ and let $`\beta`$ vary. The function $`\beta\mapsto\ell_v(\omega_\infty)`$ vanishes at $`\pi/4`$ and
is bounded above by $`\frac12\cos^22\beta=O((\beta-\pi/4)^2)`$ on both sides. So its derivative at $`\pi/4`$ is 0. By Lemma 5.1, $`\omega_\infty\in N`$. With $`\omega_\infty\perp N`$ this gives
$`\omega_\infty=0`$, which contradicts $`|\eta_\infty|^2\ge12`$. $`\square`$

*Remark.* The direction $`iS`$ is the tangent of the family of Section 2. Along it $`m(T_t)=\frac1{12(1-\sin^4t)}`$ (for $`|t|\le\pi/4`$), so the overlap grows only to fourth order. This is why a second-order
test at $`\psi`$ alone is not enough.

## 6. What is not proved

Whether $`11/12`$ is the maximum of $`G`$ over all four-qutrit states is open here. Numerical searches found nothing better (see `README.md`). That is evidence and not a proof.
