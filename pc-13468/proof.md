# Weakly stable families of endomorphisms of P^k without local conjugacy on the small Julia set

**Answer to the question: no, for every k >= 2 and every d >= 2.** Part I (Sections 1 to 10) treats all $`k\ge2`$, $`d\ge3`$ with polynomial skew products and contains an explicit
cubic example on $`\mathbb P^2`$. Part I is complete in itself, and one family settles the question as it is stated. Part II (Sections 11 to 18) treats $`d=2`$, all $`k\ge2`$, with an explicit
family that is not a skew product. It uses Sections 6 to 9 of Part I as a pattern, and every changed step is written out.

Notation. $`J(F)`$ is the support of the measure of maximal entropy of $`F`$. "Conjugate on the small Julia sets" means: there is a homeomorphism
$`H`$ from $`J(F)`$ onto $`J(F')`$ with $`H\circ F=F'\circ H`$ at every point of $`J(F)`$. Nothing else is assumed about $`H`$. It need not be close to the
identity, need not depend on the parameter in any way, and need not respect the skew product structure. "Weakly stable" is the definition of
the question.

# Part I. Degree at least three

## 1. Statements

Let $`T_d`$ be the Chebyshev polynomial, $`T_d(\cos\theta)=\cos d\theta`$. Put $`\kappa=25/6`$ and $`p=\kappa T_d`$.
Let $`c=(d-1)/2`$ and

```math
P_d(w)=\frac{c}{d}\Big(\big(1+\tfrac{w}{c}\big)^d-1\Big)=w+w^2+O(w^3).
```

Let $`A(z)=\alpha+\beta z`$ be a real affine function. For $`\lambda\in\mathbb C`$ put

```math
q_{z,\lambda}(w)=A(z)w+(P_d(w)-w)+\lambda w^3 ,\qquad F_\lambda(z,w,u_1,\dots,u_{k-2})=(p(z),\,q_{z,\lambda}(w),\,p(u_1),\dots,p(u_{k-2})).
```

**Theorem 1.** Let $`k\ge 2`$ and $`d\ge 3`$. There are real numbers $`\alpha,\beta`$ and a disc $`M`$ around $`0`$ such that $`(F_\lambda)_{\lambda\in M}`$ is a
holomorphic family of degree $`d`$ endomorphisms of $`\mathbb P^k`$ with these two properties.

1. The family is weakly stable. The neighbourhood $`N=M`$ serves all repelling cycles in $`J(F_{\lambda_0})`$ and all $`\lambda_0\in M`$.
2. There is a set $`B\subset M`$ of Lebesgue measure zero such that for every $`\lambda_0\in M\setminus B`$ the set of $`\lambda\in M`$ for which $`F_\lambda|J(F_\lambda)`$
   is conjugate to $`F_{\lambda_0}|J(F_{\lambda_0})`$ has measure zero. In particular no neighbourhood of $`\lambda_0`$ has the property asked for.

**Theorem 2 (explicit example).** Let $`k=2`$, $`d=3`$, $`A(z)=1+(1+4z)/1000`$ and $`M=\{|\lambda|\lt 1/1000\}`$, that is

```math
F_\lambda(z,w)=\Big(\tfrac{25}{6}(4z^3-3z),\ \ \big(1+\tfrac{1+4z}{1000}\big)w+w^2+\big(\tfrac13+\lambda\big)w^3\Big).
```

This family is weakly stable on $`M`$. Put $`Y_0=3+i/1000`$ and $`\lambda_0=(Y_0-\tfrac1{1000})/Y_0^2-\tfrac13`$. Then $`\lambda_0\in M`$, and every $`\lambda\in M`$ for which
$`F_\lambda`$ is conjugate to $`F_{\lambda_0}`$ on the small Julia sets satisfies $`|\mu(\lambda)|=|\mu(\lambda_0)|`$, where

```math
\mu(\lambda)=\frac{499}{500}+Y(\lambda),\qquad Y(\lambda)=\frac{1+\sqrt{1-\tfrac{4}{1000}(\tfrac13+\lambda)}}{2(\tfrac13+\lambda)}\qquad\text{(principal root).}
```

The function $`\mu`$ is holomorphic and not constant on $`M`$, and $`\mu(\lambda_0)=\frac{1999}{500}+\frac{i}{1000}`$. So $`\lambda_0`$ has no neighbourhood as in the question.

The same holds for the maps of Theorem 2 multiplied by copies of $`p`$ on $`\mathbb P^k`$, $`k\ge3`$ (the proof is the same).

**Corollary.** In both theorems the sets $`J(F_\lambda)`$ do not move under an equivariant holomorphic motion (not even under a continuous
equivariant motion by homeomorphisms) over any neighbourhood of $`\lambda_0`$, since such a motion would give conjugacies.

Idea of the proof. Over the fixed point $`z_0`$ of $`p`$ the point $`w=0`$ attracts, with multiplier $`a\lt 1`$. Over the next fixed point $`z_1`$ it repels, with
multiplier $`b\gt 1`$. The line $`w=0`$ is invariant, so it is a saddle connection that persists for all $`\lambda`$, and it lies in the small Julia set. The
numbers $`a,b`$ do not depend on $`\lambda`$, so the classical modulus $`\log a/\log b`$ of Palis (Astérisque 51, 1978) is constant here. But if $`\log a/\log b`$ is irrational, then
the connection carries all real scales $`s\gt 0`$ from the fibre over $`z_1`$ into the fibre over $`z_0`$. This forces every conjugacy to be homogeneous under
multiplication by positive reals in the linearising coordinate at $`(z_1,0)`$ (Lemma 10). Homogeneity at a second repelling fixed point of the fibre
over $`z_1`$ then forces equality of the moduli of the multipliers there, and these depend on $`\lambda`$.

What is known and what is new in this argument. The invariance of $`\log a/\log b`$ and the comparison of hitting times are due to Palis. Rigidity of conjugacies at tangencies of invariant manifolds with irrational modulus is also known for real
diffeomorphisms (Posthumus, with results of de Melo, as reported in the introduction of arXiv:1710.11502, and Theorem B of that paper, where a conjugacy is a linear conformal map on an unstable manifold). A limit of rescaled high iterates along a saddle connection
in a polynomial skew product, and the discontinuity of fibre Julia sets that it causes, are due to Inou and Nakane (2019). We know their result only from a published project summary, since the paper could not be opened. Lemmas 7 and 8 are of this kind, and they are proved here in full.
New are the complex version of the rigidity for a conjugacy that is defined only on the small Julia set, so in the linearising coordinate only on a closed set $`E`$ without interior points (Lemma 10), its use at a second repelling point of the fibre (Lemma 11 and Proposition 2), and the weakly stable families themselves.

## 2. The base map

**Lemma 1.** (a) The map $`p`$ has exactly $`d`$ fixed points $`z_0\lt z_1\lt \dots\lt z_{d-1}`$ in $`\mathbb C`$. They lie in $`(-1,1)`$.
(b) $`J_p`$ is a Cantor set in $`[-1,1]`$, it equals the set of points with bounded orbit, and $`|p'|\ge d\sqrt{\kappa^2-1}\gt 12`$ at each $`z\in[-1,1]`$ with $`|p(z)|\le1`$. All
periodic points of $`p`$ are repelling and lie in $`J_p`$.
(c) There is a $`C^1`$ map $`g:[-1,1]\to[-1,1]`$ with $`p\circ g=\mathrm{id}`$, $`g(z_0)=z_0`$, $`g(J_p)\subset J_p`$ and $`|g'|\lt 1/12`$. If $`\zeta'_n\in J_p`$ ($`n\ge0`$), $`p(\zeta'_{n+1})=\zeta'_n`$ and
$`\zeta'_n\to z_0`$, then $`\zeta'_{n+1}=g(\zeta'_n)`$ for all large $`n`$. So $`\zeta'_n\to z_0`$ geometrically.

*Proof.* $`[-1,1]`$ is the union of $`d`$ intervals (laps) on each of which $`T_d`$ is strictly monotone from $`\pm1`$ to $`\mp1`$. Since $`|z/\kappa|\lt 1`$ on $`[-1,1]`$, the equation
$`T_d(z)=z/\kappa`$ has a solution in the interior of each lap. It has at most $`d`$ solutions. This gives (a), with one fixed point in each lap.
For $`x`$ real, $`|x|\gt 1`$, we have $`|T_d(x)|\ge|x|`$, so $`|p(x)|\ge\kappa|x|`$ and $`x`$ escapes. The critical values of $`p`$ are $`\pm\kappa`$ (critical points of $`T_d`$ have $`T_d=\pm1`$). So
all critical points escape, and $`J_p`$ is a Cantor set equal to the set of bounded orbits (classical theorem of Fatou and Julia).
All $`d`$ roots of $`T_d(z)=t`$ lie in $`[-1,1]`$ for $`t\in[-1,1]`$. So all backward orbits of $`z_0`$ stay in $`[-1,1]`$. They are dense in $`J_p`$. So $`J_p\subset[-1,1]`$.
For $`z=\cos\theta`$ we have $`T_d'(z)=d\sin d\theta/\sin\theta`$ (with the limit value, of modulus $`d^2`$, at $`\pm1`$), so $`|T_d'(z)|\ge d|\sin d\theta|=d\sqrt{1-T_d(z)^2}\ge d\sqrt{1-\kappa^{-2}}`$ when $`|p(z)|\le1`$. Multiply by
$`\kappa`$. Since $`\sqrt{\kappa^2-1}\gt 4.04`$ and $`d\ge3`$ the bound exceeds $`12`$. Periodic points have bounded orbits, so they are in $`J_p`$, and they are repelling.
For (c) let $`I_0`$ be the lap that contains $`z_0`$, and let $`g`$ be the inverse of $`p:I_0\cap p^{-1}([-1,1])\to[-1,1]`$. $`J_p`$ is completely invariant. Since $`z_0`$ is interior
to $`I_0`$, $`\zeta'_{n+1}\in I_0`$ for large $`n`$, and then $`\zeta'_{n+1}=g(\zeta'_n)`$. $`\square`$

We put $`\zeta_n=g^n(z_1)`$ for $`n\ge0`$. So $`\zeta_0=z_1`$, $`p(\zeta_{n+1})=\zeta_n`$, $`\zeta_n\in J_p`$ and $`\zeta_n\to z_0`$ geometrically.

## 3. The standing hypotheses

Let $`D=\{-ye^{i\eta}:0\lt y\lt r,\ |\eta|\lt \eta_0\}`$ with $`\eta_0=2/5`$ and some $`r\in(0,1/20]`$. This is an open convex sector with vertex $`0`$ around the negative real axis. $`\bar D`$ is its closure.
For $`\delta\gt 0`$ let $`I=[1-\delta,1+\delta]`$. For real $`s\in I`$ write $`q_{[s],\lambda}(w)=sw+(P_d(w)-w)+\lambda w^3`$. So $`q_{z,\lambda}=q_{[A(z)],\lambda}`$.

* **(H1)** $`A(z)\in I`$ for $`z\in[-1,1]`$, $`\beta\gt 0`$, $`a:=A(z_0)\lt 1\lt b:=A(z_1)`$, and $`\log a/\log b`$ is irrational.
* **(H2)** For all $`s\in I`$, $`\lambda\in M`$: $`q_{[s],\lambda}(\bar D\setminus\{0\})\subset D`$, and $`\sup\{|q_{[s],\lambda}(w)|:w\in D, s\in I\}\lt r`$ for each $`\lambda`$.
* **(H3)** There is $`N`$ such that for every $`\lambda\in M`$, all $`s_0,\dots,s_N\in I`$ and each critical point $`\omega`$ of $`q_{[s_0],\lambda}`$ the point
  $`q_{[s_N],\lambda}\circ\dots\circ q_{[s_0],\lambda}(\omega)`$ lies in $`D`$.
* **(H4)** $`M`$ is a disc, and the leading coefficient of $`q_{[s],\lambda}`$ is bounded away from $`0`$ on $`M`$. The multiplier functions $`\mu_1,\dots,\mu_{d-2}`$ defined in Lemma 5 are not constant on $`M`$.

Since $`\beta\gt 0`$, (H1) gives $`A(z_j)\ge b\gt 1`$ for $`j\ge1`$, and these numbers are distinct.

**Lemma 2 (trap).** Let $`K`$ satisfy $`|P_d(w)-w-w^2+\lambda w^3|\le K|w|^3`$ for $`|w|\le1`$, $`\lambda\in M`$. If $`r\le\min(1/20,1/(8K))`$ and $`\delta\lt 3r/16`$, then (H2) holds.

*Proof.* Let $`w=-ye^{i\eta}`$ with $`0\lt y\le r`$, $`|\eta|\le\eta_0`$. Then $`q_{[s],\lambda}(w)=w\,X`$ with $`X=s-ye^{i\eta}+\epsilon`$ and $`|\epsilon|\le Ky^2\le y/8`$. Note $`\delta\lt 1/100`$.
*Modulus.* If $`y\le r/2`$ then $`|X|\le1+\delta+y+y/8\lt 1.1`$, so $`|wX|\lt 0.55\,r`$. If $`y\ge r/2`$ then
$`|s-ye^{i\eta}|\le (s-y\cos\eta)+y|\sin\eta|\le1+\delta-y(\cos\eta_0-\sin\eta_0)\le1+\delta-y/2`$, since $`\cos\frac25-\sin\frac25\gt 0.53`$. So $`|X|\le1+\delta-3y/8\le1+\delta-3r/16\lt 1`$, and $`|wX|\le r(1+\delta-3r/16)\lt r`$.
This bound and $`0.55r`$ do not depend on $`w`$ or $`s`$, which gives the statement on the supremum.
*Argument.* $`\mathrm{Re}X\ge1-\delta-\frac98y\gt \frac12`$. So $`X\neq0`$ and $`\omega:=\arg X\in(-\pi/2,\pi/2)`$ satisfies $`|\omega|\le|\mathrm{Im}X|/\mathrm{Re}X\le2\cdot\frac98y\le3r\le0.15`$.
The image is $`-y'e^{i(\eta+\omega)}`$ with $`y'=y|X|\gt 0`$. If $`|\eta|\le\eta_0/2=0.2`$, then $`|\eta+\omega|\le0.35\lt \eta_0`$. If $`\eta\in[\eta_0/2,\eta_0]`$, then
$`\mathrm{Im}X\le-y\sin(0.2)+Ky^2\le y(-0.198+0.125)\lt 0`$. So $`\omega\lt 0`$, and $`0.2-0.15\le\eta+\omega\lt \eta_0`$. The case $`\eta\in[-\eta_0,-\eta_0/2]`$ is symmetric. $`\square`$

It is essential here that $`s`$ is real. The parameter $`\lambda`$ may be complex because it only enters at third order.

**Lemma 3 (the hypotheses hold).** (i) For every $`d\ge3`$ there are $`\alpha,\beta,r,\delta`$ and a disc $`M`$ around $`0`$ such that (H1) to (H4) hold.
(ii) They hold for the data of Theorem 2, with $`r=1/20`$, $`\delta=1/200`$, $`N=25`$.

*Proof of (i).* Fix $`K`$ for $`|\lambda|\le1/1000`$ and then $`r`$ as in Lemma 2. For $`s=1`$, $`\lambda=0`$ the map is $`P=P_d`$. Its only critical point is $`-c`$, and $`P(-c)=-c/d\in(-c,0)`$.
On $`(-c,0)`$ we have $`P'\gt 0`$, $`P\lt 0`$, and $`P(w)\gt w`$ by Bernoulli's inequality $`(1+x)^d\gt 1+dx`$ ($`-1\lt x\lt 0`$). So the orbit of $`-c`$ increases to a fixed point of $`P`$ in $`(-c,0]`$, that is to $`0`$. So $`P^{N+1}(-c)\in D`$
for some $`N`$. The critical points of $`q_{[s],\lambda}`$ depend continuously on $`(s,\lambda)`$ and tend to $`-c`$ as $`(s,\lambda)\to(1,0)`$. $`D`$ is open. So (H3) holds if $`\delta`$ and the
radius of $`M`$ are small enough. Take also $`\delta\lt 3r/16`$. Then (H2) holds. The leading coefficient is $`1/3+\lambda`$ for $`d=3`$ and $`c^{1-d}/d`$ for $`d\ge4`$.

(H4). First let $`s=1`$. The fixed points of $`P`$ are given by $`w=c(x-1)`$ with $`x^d-dx+d-1=0`$. The root $`x=1`$ is double. A further multiple root would satisfy $`x^{d-1}=1`$ and then
$`0=x-dx+d-1=(d-1)(1-x)`$, so $`x=1`$. So there are $`d-2`$ simple roots $`x\ne1`$. Consider one of them. Then $`x\neq0`$ and $`P'(w)=x^{d-1}\neq1`$. For small $`\lambda`$ it continues to
a fixed point $`w(\lambda)`$ of $`P+\lambda w^3`$ with $`w'(0)=w^3/(1-P'(w))`$. The derivative of the multiplier $`m(\lambda)=P'(w(\lambda))+3\lambda w(\lambda)^2`$ at $`0`$ is

```math
m'(0)=3w^2+\frac{P''(w)w^3}{1-P'(w)}=\frac{w^2}{1-x^{d-1}}\Big(3(1-x^{d-1})+(d-1)x^{d-2}(x-1)\Big),
```

because $`P''(w)=(d-1)x^{d-2}/c`$ and $`w=c(x-1)`$. Multiply the bracket by $`x^2`$ and insert $`x^d=dx-d+1`$. With $`y=x-1`$ this gives

```math
3x^2-3x(dx-d+1)+(d-1)(x-1)(dx-d+1)=(d-1)\,y\,\big((d-3)y-2\big).
```

It vanishes only for $`y=0`$, or for $`d\gt 3`$ and $`y=2/(d-3)`$. In the second case $`x\gt 1`$ is real, and then $`x^d\gt 1+d(x-1)`$ by Bernoulli, so $`x`$ is not a root. So $`m'(0)\neq0`$ at each of the $`d-2`$
fixed points. These fixed points are simple, so they, and the numbers $`m'(0)`$, depend continuously on $`s`$ near $`s=1`$. So for $`|b-1|`$ small enough the $`d-2`$ fixed points of $`q_{[b],0}`$ near them
have multipliers with nonzero derivative at $`\lambda=0`$. The other two fixed points of $`q_{[b],0}`$ are near $`0`$. One is $`0`$, the other one is in $`D`$ (Lemma 5 below shows that $`D`$ contains a fixed point if $`b\gt 1`$, and it uses only (H1) to (H3)).
So the $`d-2`$ functions are the $`\mu_j`$ of Lemma 5, near $`\lambda=0`$. We require $`\delta`$ so small that this holds for $`b\in(1,1+\delta]`$. Finally choose $`a\lt 1\lt b`$ close to $`1`$ with $`\log a/\log b`$ irrational, and let $`A`$ be the affine function with $`A(z_0)=a`$, $`A(z_1)=b`$.
Then $`\beta\gt 0`$, and $`A`$ maps $`[-1,1]`$ into $`I`$ if $`a,b`$ are close enough to $`1`$, since $`z_0,z_1`$ are fixed numbers. This gives (H1).

*Proof of (ii).* Here $`z_0=-9/10`$, $`z_1=0`$, $`z_2=9/10`$. Indeed $`\frac{25}6(4z^3-3z)=z`$ reads $`z(100z^2-81)=0`$. On $`[-1,1]`$ $`|A-1|\le5/1000=\delta`$. $`a=4987/5000`$, $`b=1001/1000`$. If $`a^m=b^n`$ with integers $`m,n`$ not both zero, then
the $`7`$-adic valuations give $`0=n`$, because $`1001=7\cdot11\cdot13`$, and $`7`$ divides none of $`4987`$, $`5000`$, $`1000`$. Then $`a^m=1`$ and $`m=0`$. This is (H1).
$`|P_3(w)-w-w^2+\lambda w^3|=|\frac13+\lambda||w|^3\le K|w|^3`$ with $`K=0.335`$, $`1/(8K)\gt 1/20`$ and $`\delta=0.005\lt 3r/16=0.009375`$. So (H2) holds by Lemma 2.

(H3). Write $`e=\frac13+\lambda`$. The critical points are $`\omega=(-1\pm\sqrt{1-3es})/(3e)`$. We have $`|1-3es|\le|1-s|+3|\lambda|s\le0.005+0.003015=0.008015`$, so the root has modulus at most $`0.0896`$. With $`|3e|\ge0.997`$,
$`|\omega+1|\le|1-\frac1{3e}|+0.0896/0.997\le0.0031+0.0899=0.093`$. Since $`P_3(-1+t)=-\frac13+\frac{t^3}3`$, $`|q_{[s],\lambda}(\omega)+\frac13|\le\frac{0.093^3}{3}+0.005\cdot1.093+0.001\cdot1.093^3\le0.0071`$.
Then use the discs $`B_n`$ with real centre $`c_n`$ and radius $`\rho_n`$, $`c_0=-1/3`$, $`\rho_0=0.0071`$. If $`w\in B_n`$, then $`|P_3'|=|1+\cdot|^2\le(1+c_n+\rho_n)^2`$ on $`B_n`$ (here $`1+c_n\gt 0`$). So $`q_{[s],\lambda}(w)`$ is in the disc with centre $`P_3(c_n)`$ and radius

```math
\rho_{n+1}=(1+c_n+\rho_n)^2\rho_n+0.005(|c_n|+\rho_n)+0.001(|c_n|+\rho_n)^3
```

for all $`s\in I`$, $`\lambda\in M`$. A disc with centre $`c\lt 0`$ and radius $`\rho`$ lies in $`D`$ if $`|c|+\rho\lt r`$ and $`\rho/|c|\lt \sin\eta_0`$. The program `verify.py` runs this recursion in exact rational arithmetic with outward rounding and finds that
one of the first $`25`$ discs lies in $`D`$. By (H2) all later images stay in $`D`$. This gives (H3) with $`N=25`$.

(H4). $`|e|\ge\frac13-\frac1{1000}`$. The fixed points of $`q_{[b],\lambda}`$ are $`0`$ and the roots of $`ew^2+w+(b-1)=0`$. With $`w=-Y`$ this is $`eY^2=Y-(b-1)`$, and the multiplier is $`b-2Y+3eY^2=3-2b+Y`$. The number $`3-2b`$ is $`499/500`$. The root in $`D`$ is the small one (Lemma 5),
so $`\mu_1=\mu=3-2b+Y`$ with the large root $`Y`$ of Theorem 2. If $`Y`$ were constant on $`M`$, then $`e=(Y-(b-1))/Y^2`$ would be constant, which is false. $`\square`$

**From here on (H1) to (H4) are assumed.** We also use that some $`R\gt 1`$ satisfies $`|q_{[s],\lambda}(w)|\ge2|w|`$ for $`|w|\ge R`$, $`s\in I`$, for $`\lambda`$ in a given compact part of $`M`$ (by the bound on the leading coefficient, as $`d\ge3`$).

$`F_\lambda`$ is a holomorphic endomorphism of $`\mathbb P^k`$ of degree $`d`$, and $`F_\lambda`$ depends holomorphically on $`\lambda`$: the parts of degree $`d`$ of the components are $`\kappa2^{d-1}z^d`$, $`\ell w^d`$, $`\kappa2^{d-1}u_i^d`$ with $`\ell\ne0`$ the leading coefficient above
($`A(z)w`$ has degree $`2\lt d`$). They have no common zero except $`0`$. So $`F_\lambda=[\,\cdot:\cdot:t^d]`$ is well defined on $`\mathbb P^k`$, and $`\mathbb C^k=\{t\ne0\}`$ is completely invariant.

## 4. The fibres

Let $`\zeta\in J_p`$. Then $`p^n(\zeta)\in J_p\subset[-1,1]`$. Put $`Q^n_{\zeta}=q_{p^{n-1}(\zeta)}\circ\dots\circ q_\zeta`$ (the index $`\lambda`$ is omitted). $`K_\zeta`$ is the set of $`w`$ with bounded orbit $`(Q^n_\zeta(w))_n`$, and $`J_\zeta=\partial K_\zeta`$.
Then $`K_\zeta\subset\{|w|\le R\}`$ and $`q_\zeta^{-1}(K_{p(\zeta)})=K_\zeta`$. Since $`q_\zeta`$ is open and continuous, $`q_\zeta^{-1}(J_{p(\zeta)})=J_\zeta`$.
By (H2), $`D\subset\mathrm{int}K_\zeta`$. So $`J_\zeta\cap D=\emptyset`$.

**Lemma 4.** (a) $`K_\zeta`$ and $`J_\zeta`$ are connected and have more than one point, and $`J_\zeta`$ has empty interior.
(b) No point of $`J_\zeta`$ is mapped to a critical point: if $`w\in J_\zeta`$ then $`(Q^n_\zeta)'(w)\ne0`$ for all $`n`$.
(c) Let $`p^n(\zeta)=\zeta`$, $`n\ge1`$, and $`Q=Q_\zeta^n`$. There is a point $`w_*\in D\cup\{0\}`$ with $`Q(w_*)=w_*`$ such that $`Q^m\to w_*`$ on $`D`$, and the forward orbit under $`Q`$ of every critical point of $`Q`$ converges to $`w_*`$. If $`w_*\in D`$, then $`|Q'(w_*)|\lt 1`$.
Every periodic point of $`Q`$ different from $`w_*`$ is repelling.

*Proof.* (a) Let $`V=\{|w|\gt R\}\cup\{\infty\}`$. The sets $`V_n=(Q^n_\zeta)^{-1}(\{|w|\gt R\})\cup\{\infty\}`$ increase with union $`\hat{\mathbb C}\setminus K_\zeta`$. By (H2), (H3) all critical points of $`Q_\zeta^n`$ have bounded orbits, bounded by $`R`$ (an orbit that leaves $`\{|w|\le R\}`$ is unbounded).
So $`Q_\zeta^n:V_n\to V`$ is branched only over $`\infty`$. $`V_n`$ is connected as every component contains $`\infty`$. By the Riemann-Hurwitz formula $`V_n`$ is a disc. So the increasing union is simply connected. It is a domain in $`\hat{\mathbb C}`$ whose complement $`K_\zeta`$ and
whose boundary are then connected. This boundary is $`\partial K_\zeta=J_\zeta`$. $`K_\zeta\supset D`$, so $`J_\zeta`$ is not a single point. $`J_\zeta`$ is the boundary of a closed set, so it has empty interior.
(b) If $`Q^j_\zeta(w)`$ is a critical point of $`q_{p^j(\zeta)}`$, then by (H3) the orbit of $`w`$ enters $`D`$. But $`J`$ is mapped to $`J`$ and does not meet $`D`$.
(c) $`D`$ is a bounded convex domain, $`Q(D)\subset D`$, and $`Q(D)\neq D`$ by the statement on the supremum in (H2). So $`Q|D`$ is not an automorphism, and by the Denjoy-Wolff theorem (transported by a Riemann map, which extends to a homeomorphism of the closures) $`Q^m\to w_*\in\bar D`$ on $`D`$. By continuity $`Q(w_*)=w_*`$. Since $`Q(\bar D\setminus\{0\})\subset D`$, $`w_*\in D\cup\{0\}`$.
If $`w_*\in D`$, the Schwarz-Pick lemma gives $`|Q'(w_*)|\lt 1`$. If $`\omega`$ is a critical point of $`Q`$, then its orbit under the maps $`q`$ passes a critical point of some $`q_{p^j(\zeta)}`$, enters $`D`$ by (H3), and stays there by (H2). So $`Q^m(\omega)\in D`$ for some $`m`$, and $`Q^m(\omega)\to w_*`$.
Let $`x`$ be a periodic point of $`Q`$ that is not repelling. We use the classical facts for polynomials: an attracting or parabolic cycle attracts a critical orbit, and a Cremer point and each boundary point of a Siegel disc are accumulated by the forward orbits of critical points. In the attracting and parabolic case $`x=w_*`$.
If there were a Siegel disc, then its boundary, an infinite set, would lie in the closure of the critical orbits. This closure is countable (the orbits and $`w_*`$), and the boundary of a bounded domain is not countable. So this is impossible. A Cremer point $`x`$ lies in $`J(Q)`$ and in the closure of the critical orbits. It is not a point of a
critical orbit: by (H3) and (H2) every critical orbit enters $`D`$ and stays there, while $`Q`$ maps $`J_\zeta`$ into itself and $`J_\zeta\cap D=\emptyset`$, so no point of a critical orbit lies in $`J_\zeta`$. So $`x=w_*`$, and $`w_*\notin D`$, so $`x=0`$. But $`Q'(0)=\prod A(p^i(\zeta))\gt 0`$ is real, so $`0`$ is not a Cremer point. $`\square`$

Note that $`J(Q)=J_\zeta`$ for periodic $`\zeta`$, where $`J(Q)`$ is the usual Julia set, because $`K_\zeta`$ is the filled Julia set of $`Q`$.

**Lemma 5 (the fixed fibres).** Let $`j\ge1`$. The fixed points of $`q_{z_j}`$ are: $`0`$, which is repelling with multiplier $`A(z_j)`$, one attracting point $`w_*\in D`$, and further points, all repelling. Every point of $`\mathrm{int}K_{z_j}`$ is mapped into $`D`$ by some iterate of $`q_{z_j}`$.
The fixed points of $`q_{z_0}`$ are $`0`$, which is attracting with multiplier $`a`$, and further points, all repelling. For $`j=1`$ the further points are $`d-2`$ simple fixed points $`w_1(\lambda),\dots,w_{d-2}(\lambda)`$, which are holomorphic functions on $`M`$. Their multipliers are denoted $`\mu_1(\lambda),\dots,\mu_{d-2}(\lambda)`$.

*Proof.* Let $`j\ge1`$. Since $`A(z_j)\gt 1`$, the orbit of a point of $`D`$ under $`q_{z_j}`$ does not converge to the repelling point $`0`$ unless it hits $`0`$, and $`0\notin D`$. So in Lemma 4(c) $`w_*\in D`$, and it is attracting. All other periodic points are repelling and all critical orbits converge to $`w_*`$. So $`q_{z_j}`$ is a hyperbolic
polynomial, and the interior of $`K_{z_j}`$ is the basin of $`w_*\in D`$. For $`j=0`$ the point $`0`$ is attracting and it attracts all critical orbits near it, so $`w_*=0`$: an attracting cycle attracts a critical orbit, and all critical orbits converge to $`w_*`$. For $`j=1`$ there are $`d`$ fixed points with multiplicity.
$`0`$ and $`w_*`$ and the repelling ones are simple. So there are $`d-2`$ others. They are never equal to each other or to $`0,w_*`$. By the implicit function theorem and since they stay in $`|w|\le R`$ they form an unbranched covering of the disc $`M`$, so they are given by $`d-2`$ holomorphic functions. $`\square`$

## 5. The small Julia set

Let $`X=J_p^{\,k-1}`$ with points $`\xi=(\zeta,u)`$, $`\zeta\in J_p`$, $`u\in J_p^{k-2}`$, and let $`\hat p=(p,\dots,p)`$ on $`X`$. We write points of $`X\times\mathbb C`$ as $`(\xi,w)`$ and $`F(\xi,w)=(\hat p(\xi),q_\zeta(w))`$. $`X`$ is compact and totally disconnected.

**Lemma 6.** $`J(F_\lambda)`$ is the closure of $`\bigcup_{\xi=(\zeta,u)\in X}\{\xi\}\times J_\zeta`$. Moreover:
(a) $`J(F_\lambda)\subset X\times\{|w|\le R\}`$, and $`J(F_\lambda)`$ does not meet $`X\times D`$.
(b) $`X\times\{0\}\subset J(F_\lambda)`$.
(c) For $`j\ge1`$ the part of $`J(F_\lambda)`$ over $`(z_j,u)`$ is $`J_{z_j}`$.

*Proof.* For $`k=2`$ the first statement is a theorem of Jonsson on polynomial skew products (quoted in arXiv:1801.01460, Theorem 2.1, and arXiv:1202.6099, Corollary 4.4). We include a proof for the present maps. Let $`k=2`$ and $`\Lambda=\overline{\bigcup_{\zeta\in J_p}\{\zeta\}\times J_\zeta}`$. Let $`\mu`$ be the measure of maximal entropy.
We use the equidistribution theorem (see Dinh-Sibony, arXiv:0810.0811, Theorem 1.4.1): there is a proper algebraic set $`E\subset\mathbb P^2`$ such that $`d^{-2n}(F^n)^*\delta_x\to\mu`$ for every $`x\notin E`$.
$`F`$ is finite and open, and $`F^{-1}(\bigcup\{\zeta\}\times J_\zeta)=\bigcup\{\zeta\}\times J_\zeta`$. So $`F^{-1}(\Lambda)=\Lambda`$. If $`\Lambda\subset E`$, then a nonzero polynomial $`\Phi(z,w)`$ vanishes on $`\Lambda`$. For each of the infinitely many $`\zeta\in J_p`$ the set $`J_\zeta`$ is infinite by Lemma 4(a), so $`\Phi(\zeta,\cdot)=0`$. Then all coefficients of $`\Phi`$ as a polynomial in $`w`$ vanish on $`J_p`$, so $`\Phi=0`$, a contradiction.
So there is $`x\in\Lambda\setminus E`$. All its preimages are in the closed set $`\Lambda`$. So $`J(F)=\mathrm{supp}\mu\subset\Lambda`$.
Conversely $`J(F)`$ is closed, not empty, and completely invariant, as $`F^*\mu=d^2\mu`$. Its projection to $`J_p`$ is closed and contains with $`\zeta`$ all $`p`$-preimages of $`\zeta`$. So it is $`J_p`$. Let $`\zeta`$ be periodic with return map $`Q`$. The part of $`J(F)`$ over $`\zeta`$ is not empty, closed, contained in $`K_\zeta`$, and contains with a point all its $`Q`$-preimages.
No $`J_{\zeta'}`$ meets the open set $`D`$, so $`\Lambda`$ does not meet $`J_p\times D`$, and neither does $`J(F)\subset\Lambda`$.
We use the classical fact that the backward orbit of a point $`x`$ under a polynomial $`Q`$ accumulates at every point of $`J(Q)`$ unless $`x`$ is exceptional. A polynomial has at most one finite exceptional point $`e`$, and then $`Q^{-1}(e)=\{e\}`$, so $`e`$ is a fixed critical point. In our case Lemma 4(c) gives $`e=w_*`$, and $`w_*\ne0`$ because $`Q'(0)\neq0`$, so $`e\in D`$.
So no point of $`J(F)`$ over $`\zeta`$ is exceptional for $`Q`$, and the part of $`J(F)`$ over $`\zeta`$ contains $`J(Q)=J_\zeta`$ for periodic $`\zeta`$. By complete invariance the same is true for all $`\zeta`$ that are mapped to a periodic point. To get $`\Lambda\subset J(F)`$ for all $`\zeta`$ use that $`\zeta\mapsto J_\zeta`$ is lower semicontinuous (Jonsson, quoted in the same places) and that periodic points are dense in $`J_p`$.
(Below we use only (a), (b), (c) and the inclusion $`J_\zeta\subset J(F)`$ for $`\zeta`$ mapped to a periodic point. So the last remark is not needed for the theorems.)

For $`k\gt 2`$, $`F`$ is the product of the map $`F^{(2)}`$ for $`k=2`$ and $`k-2`$ copies of $`p`$. The product of the measures of maximal entropy is invariant with entropy $`2\log d+(k-2)\log d=k\log d`$. This is the maximal value on $`\mathbb P^k`$, attained by one measure only (arXiv:0810.0811, Theorem 1.7.11). So $`J(F)=J(F^{(2)})\times J_p^{k-2}`$, up to the order of the coordinates.

(a) Orbits in $`K_\zeta`$ are bounded by $`R`$, and the set $`\{(\zeta,w):\zeta\in J_p,\ w\in K_\zeta\}`$ is closed, so it contains $`\Lambda`$. The second part was shown above.
(b) $`0\in J_{z_1}`$ because $`0`$ is a repelling fixed point of $`q_{z_1}`$. $`q_\zeta(0)=0`$, so $`0\in J_\zeta`$ whenever $`p^n(\zeta)=z_1`$. Such $`\zeta`$ are dense in $`J_p`$, and $`J(F)`$ is closed.
(c) Let $`((z_j,u),w)\in J(F)`$. Then $`w\in K_{z_j}`$. If $`w\in\mathrm{int}K_{z_j}`$, then by Lemma 5 some $`F^m`$ maps the point into $`X\times D`$, against (a). So $`w\in J_{z_j}`$. The converse was shown. $`\square`$

**Proposition 1 (weak stability).** Let $`\lambda_0\in M`$. All repelling cycles of $`F_{\lambda_0}`$ in $`J(F_{\lambda_0})`$ can be followed holomorphically over all of $`M`$. They stay repelling and stay in $`J(F_\lambda)`$.

*Proof.* Let $`(\zeta,u,w)`$ be a periodic point of exact period $`n`$ in $`J(F_{\lambda_0})\subset X\times\mathbb C`$. The derivative of $`F^n`$ is triangular with eigenvalues $`(p^n)'(\zeta)`$, $`(p^n)'(u_i)`$, $`Q'(w)`$ with $`Q=Q^n_{\zeta,\lambda_0}`$. So the cycle is repelling if and only if $`|Q'(w)|\gt 1`$. The base points $`\zeta,u`$ do not depend on $`\lambda`$.
Let $`Z=\{(\lambda,w)\in M\times\mathbb C: Q^n_{\zeta,\lambda}(w)=w,\ |(Q^n_{\zeta,\lambda})'(w)|\gt 1\}`$. We show that $`Z\to M`$ is a finite unbranched covering. It is a local homeomorphism by the implicit function theorem. Let $`(\lambda_i,w_i)\in Z`$ with $`\lambda_i\to\lambda_\infty\in M`$. The $`w_i`$ are bounded by some $`R`$. Pass to a limit $`w_\infty`$. We need $`(\lambda_\infty,w_\infty)\in Z`$. If not, then $`w_\infty`$ is a fixed point of
$`Q_\infty=Q^n_{\zeta,\lambda_\infty}`$ with multiplier of modulus exactly $`1`$. By Lemma 4(c) it is $`w_*`$, and it is not in $`D`$. So $`w_\infty=0`$. The multiplier of $`0`$ is the positive number $`\Pi=\prod_{i\lt n}A(p^i(\zeta))`$, independent of $`\lambda`$. So $`\Pi=1`$. Then $`w_i\ne0`$, as $`|(Q^n_{\zeta,\lambda_i})'(w_i)|\gt 1`$. But
$`Q^n_{\zeta,\lambda}(w)-w=(\Pi-1)w+Cw^2+O(w^3)`$, uniformly for $`\lambda`$ near $`\lambda_\infty`$, with $`C=\sum_{i\lt n}\big(\prod_{l\gt i}A_l\big)\big(\prod_{l\lt i}A_l\big)^2\gt 0`$, $`A_l=A(p^l(\zeta))`$, because each $`q`$ has the form $`A_lw+w^2+O(w^3)`$. With $`\Pi=1`$ there is a neighbourhood of $`0`$, the same for all $`\lambda`$ near $`\lambda_\infty`$, that contains no fixed point except $`0`$. This contradicts $`w_i\to0`$, $`w_i\neq0`$.
So $`Z\to M`$ is proper and a local homeomorphism, that is a finite covering. $`M`$ is simply connected. So through $`(\lambda_0,w)`$ there is a unique holomorphic section $`w(\lambda)`$ over $`M`$, and $`x(\lambda)=(\zeta,u,w(\lambda))`$ is a repelling fixed point of $`F_\lambda^n`$. The points $`F^i_\lambda(x(\lambda))`$, $`i\lt n`$, follow the cycle. They remain distinct for all $`\lambda`$: if $`F_\lambda^i(x(\lambda))=x(\lambda)`$ for one $`\lambda`$ and some $`0\lt i\lt n`$, then $`p^i(\zeta)=\zeta`$ and both
$`w(\lambda)`$ and $`Q^i_{\zeta,\lambda}(w(\lambda))`$ are sections of $`Z`$ which agree at one $`\lambda`$, so they agree everywhere, against the exact period $`n`$ at $`\lambda_0`$. ($`u`$ and $`\zeta`$ are fixed by $`\hat p^i`$ or not, independent of $`\lambda`$.)
A repelling periodic point of $`Q`$ lies in $`J(Q)=J_\zeta`$. So $`x(\lambda)\in J(F_\lambda)`$ by Lemma 6 and its proof (periodic $`\zeta`$). $`\square`$

This proves part 1 of Theorem 1 and the weak stability in Theorem 2.

## 6. Linearisation and the passage along the saddle connection

All statements in this section are for a fixed $`\lambda\in M`$.

**At $`z_0`$.** Let $`\mathcal B`$ be the basin of $`0`$ for $`q_{z_0}`$. For $`w\in\mathcal B`$ let $`\psi(w)=\lim a^{-n}q_{z_0}^n(w)`$. This is the Koenigs function: holomorphic on $`\mathcal B`$, $`\psi(q_{z_0}(w))=a\psi(w)`$, $`\psi(0)=0`$, $`\psi'(0)=1`$, and $`\psi(w)=0`$ only if $`q_{z_0}^n(w)=0`$ for some $`n`$ ($`\psi`$ is injective near $`0`$).

**At $`z_j`$, $`j\ge1`$.** Let $`b_j=A(z_j)\gt 1`$. So $`b_1=b`$. There is an entire function $`\ell_j`$ with $`q_{z_j}(\ell_j(t))=\ell_j(b_jt)`$, $`\ell_j(0)=0`$, $`\ell_j'(0)=1`$ (Poincaré function). Let $`E_j=\ell_j^{-1}(J_{z_j})`$. $`E_j`$ is closed, $`b_jE_j=E_j`$, $`0\in E_j`$.
$`\ell_j(E_j)=J_{z_j}`$, since the backward orbit of each point of $`J_{z_j}`$ accumulates at $`0\in J_{z_j}`$ (it is not exceptional, as in Lemma 6). If $`t\in E_j`$ then $`\ell_j'(t)\ne0`$: $`\ell_j(t)=q_{z_j}^n(\ell_j(b_j^{-n}t))`$, $`\ell_j`$ is injective near $`0`$, and Lemma 4(b) applies to the point $`\ell_j(b_j^{-n}t)\in J_{z_j}`$.

**Lemma 7 (passage).** Let $`\zeta'_n\in J_p`$, $`\zeta'_0=z_j`$ with $`j\ge1`$, $`p(\zeta'_{n+1})=\zeta'_n`$, $`\zeta'_n\to z_0`$. Let $`f_n=Q^n_{\zeta'_n}=q_{\zeta'_1}\circ\dots\circ q_{\zeta'_n}`$, a map from the fibre over $`\zeta'_n`$ to the fibre over $`z_j`$. Let $`\Pi_n=\prod_{i=1}^nA(\zeta'_i)`$. Then $`\Pi_n/a^n\to C'`$ for some $`C'\in(0,\infty)`$, which depends only on $`A`$ and the sequence $`(\zeta'_n)`$, not on $`\lambda`$, and
$`f_n/\Pi_n\to\psi`$ uniformly on compact subsets of $`\mathcal B`$.

*Proof.* $`|A(\zeta'_i)/a-1|\le(\beta/a)|\zeta'_i-z_0|`$ is summable by Lemma 1(c), and all factors are positive. This gives $`C'`$.
Write $`q_\zeta(w)=A(\zeta)w(1+\epsilon_\zeta(w))`$ with $`|\epsilon_\zeta(w)|\le K_1|w|`$ for $`|w|\le1`$, $`\zeta\in[-1,1]`$. Choose $`n_1`$, $`r_1\gt 0`$ and $`\theta\lt 1`$ such that $`|q_{\zeta'_i}(w)|\le\theta|w|`$ for $`i\ge n_1`$, $`|w|\le r_1`$, and the same for $`q_{z_0}`$. Let $`|w|\le r_1`$, $`n\gt n_1`$. Let $`w^{(n)}_0=w`$ and $`w^{(n)}_{m+1}=q_{\zeta'_{n-m}}(w^{(n)}_m)`$. Then $`|w^{(n)}_m|\le\theta^m|w|`$ for $`m\le n-n_1`$. For the last at most $`n_1`$ steps
$`|w_m^{(n)}|\le K_2\theta^{m}`$ with a constant $`K_2`$ if $`n`$ is large, since $`|q_\zeta(w)|\le (1+\delta)(1+K_1)|w|`$ for $`|w|\le 1`$ and the number of these steps is bounded. So

```math
\frac{f_n(w)}{\Pi_n}=w\prod_{m=0}^{n-1}\big(1+\epsilon_{\zeta'_{n-m}}(w^{(n)}_m)\big),\qquad |\epsilon_{\zeta'_{n-m}}(w_m^{(n)})|\le K_3\theta^m .
```

For fixed $`m`$ and $`n\to\infty`$, $`\zeta'_{n-m}\to z_0`$ and $`w_m^{(n)}\to q_{z_0}^m(w)`$ uniformly. By dominated convergence for products the limit is $`w\prod_{m\ge0}(1+\epsilon_{z_0}(q^m_{z_0}(w)))=\psi(w)`$, uniformly for $`|w|\le r_1`$. For a compact set $`L\subset\mathcal B`$ choose $`m`$ with $`q_{z_0}^m(L)\subset\{|w|\lt r_1/2\}`$. The first $`m`$ maps, $`h_n=q_{\zeta'_{n-m+1}}\circ\dots\circ q_{\zeta'_n}`$, converge uniformly on $`L`$
to $`q_{z_0}^m`$. So $`f_n/\Pi_n=(f_{n-m}\circ h_n/\Pi_{n-m})\cdot(\Pi_{n-m}/\Pi_n)\to\psi\circ q_{z_0}^m\cdot a^{-m}=\psi`$ on $`L`$. $`\square`$

For the sequence $`\zeta_n=g^n(z_1)`$ write $`C`$ for the constant $`C'`$.

**Lemma 8 (points of the small Julia set over $`z_0`$).** Let $`E=E_1`$, $`\ell=\ell_1`$. There is $`\tau\gt 0`$ such that the following holds. Let $`s\gt 0`$, let integers $`n_i,m_i\to\infty`$ satisfy $`a^{n_i}b^{m_i}\to s`$, and let $`t\in E`$ with $`0\lt |t|\lt \tau s`$. Put $`v_i=\ell(b^{-m_i}t)\in J_{z_1}`$. Then there are $`x_i\in J_{\zeta_{n_i}}`$ with $`f_{n_i}(x_i)=v_i`$ and $`x_i\to x`$, where $`x\in\mathcal B`$ is the point near $`0`$ with
$`\psi(x)=t/(Cs)`$. For each $`u\in J_p^{k-2}`$ the point $`((z_0,u),x)`$ lies in $`J(F_\lambda)`$, and $`q_{z_0}^n(x)\neq0`$ for all $`n`$. Such sequences $`n_i,m_i`$ exist for every $`s\gt 0`$.

*Proof.* The numbers $`n\log a+m\log b`$ with integers $`n,m\geq m_0`$ are dense in $`\mathbb R`$ for every $`m_0`$, since $`\log a\lt 0\lt \log b`$ and the ratio is irrational. This gives the sequences. Let $`\psi`$ be injective on a disc $`\{|w|\lt r_2\}`$ with closure in $`\mathcal B`$, and let $`\tau`$ be such that the image contains $`\{|y|\le2\tau/C\}`$. $`v_i/\Pi_{n_i}=\ell(b^{-m_i}t)/\Pi_{n_i}\to t/(Cs)`$, since $`\ell'(0)=1`$ and
$`\Pi_{n_i}b^{m_i}\to Cs`$. By Lemma 7 and Hurwitz' theorem the equation $`f_{n_i}(x_i)/\Pi_{n_i}=v_i/\Pi_{n_i}`$ has for large $`i`$ a solution $`x_i`$ near $`x`$, and $`x_i\to x`$. $`J_{\zeta_{n}}=f_{n}^{-1}(J_{z_1})`$, so $`x_i\in J_{\zeta_{n_i}}`$. $`\zeta_{n_i}`$ is mapped to the fixed point $`z_1`$. So $`((\zeta_{n_i},u'_i),x_i)\in J(F)`$ for all $`u'_i\in J_p^{k-2}`$ (Lemma 6 and its proof), and the limit is in $`J(F)`$. $`\psi(x)\ne0`$ gives the last claim. $`\square`$

(The finitely many small $`i`$ for which $`x_i`$ is not defined are dropped.)

## 7. What a conjugacy must do

Let $`\lambda_0,\lambda\in M`$ and let $`H:J(F_{\lambda_0})\to J(F_\lambda)`$ be a conjugacy. Objects for $`\lambda`$ carry a prime: $`F'=F_\lambda`$, $`q'`$, $`\psi'`$, $`\ell'_j`$, $`E'_j`$, $`J'_\zeta`$ (derivatives are not meant in this section). The numbers $`a`$, $`b_j`$ and the base map are the same for both.

**Lemma 9.** There is a homeomorphism $`\eta:X\to X`$ with $`\eta\hat p=\hat p\eta`$ and $`H(\xi,0)=(\eta(\xi),0)`$. For each fixed point $`u`$ of $`p^{\times(k-2)}`$, $`\eta(z_0,u)=(z_0,u')`$ and $`\eta(z_1,u)=(z_j,u'')`$ with some $`j\ge1`$ and fixed points $`u',u''`$.
If $`\zeta`$ is mapped to $`z_1`$ by an iterate of $`p`$, then $`H(\{(\zeta,u)\}\times J_\zeta)`$ lies in the fibre over $`\eta(\zeta,u)`$ for every $`u`$. $`H`$ maps $`\{(z_1,u)\}\times J_{z_1}`$ onto $`\{(z_j,u'')\}\times J'_{z_j}`$.

*Proof.* Let $`\Sigma`$ be the set of points $`((z_0,u),0)`$ with $`u`$ fixed. They are in $`J(F)`$ by Lemma 6(b).
*Claim: $`\Sigma`$ is the set of fixed points $`x`$ of $`F`$ in $`J(F)`$ for which there is $`y\in J(F)`$ with $`F^n(y)\to x`$ and $`F^n(y)\ne x`$ for all $`n`$.* If $`x\in\Sigma`$, take $`y=((z_0,u),x_0)`$ with a point $`x_0`$ from Lemma 8 (there is $`t\in E`$, $`t\neq0`$, since $`J_{z_1}`$ is connected with more than one point). If $`x`$ is a fixed point in $`J(F)`$ outside $`\Sigma`$, then it lies over some $`(z_j,u)`$ with $`u`$ fixed. Its $`w`$-coordinate is a repelling fixed point of
$`q_{z_j}`$ by Lemma 5 (for $`j\ge1`$ the attracting one is in $`D`$ and so not in $`J(F)`$, for $`j=0`$ the point $`0`$ is excluded). So $`x`$ is a repelling fixed point of $`F`$. For a repelling fixed point $`F^n(y)\to x`$ implies $`F^n(y)=x`$ for large $`n`$. This proves the claim.
The description in the claim is topological. So $`H(\Sigma)=\Sigma`$ (the same set for $`\lambda_0`$ and $`\lambda`$).
*Unstable sets.* For $`\sigma=((z_0,u),0)\in\Sigma`$ let $`W(\sigma)`$ be the set of $`y\in J(F)`$ that have a backward orbit $`y=y_0,y_1,\dots`$ in $`J(F)`$, $`F(y_{n+1})=y_n`$, with $`y_n\to\sigma`$. We claim $`W(\sigma)=X\times\{0\}`$. For $`\xi\in X`$ there is a backward orbit of $`\xi`$ under $`\hat p`$ that converges to $`(z_0,u)`$: small neighbourhoods of a point in $`J_p`$ are mapped onto $`J_p`$ by an iterate of $`p`$, so $`\xi`$ has a preimage $`\hat p^{-m}`$ close to the repelling
fixed point $`(z_0,u)`$, and then use the local inverse branch at $`(z_0,u)`$. With $`w=0`$ this is a backward orbit in $`J(F)`$ by Lemma 6(b). Conversely let $`y_n=(\xi_n,w_n)\to\sigma`$. Near $`\sigma`$, $`|q_\zeta(w)|\le\theta|w|`$ with $`\theta\lt 1`$. So $`|w_{n+1}|\ge\theta^{-1}|w_n|`$ for large $`n`$. As $`w_n\to0`$, $`w_n=0`$ for large $`n`$. Then $`w_0=0`$.
$`W`$ is defined topologically. So $`H(X\times\{0\})=H(W(\sigma))=W(H(\sigma))=X\times\{0\}`$. This defines the homeomorphism $`\eta`$, and it commutes with $`\hat p`$. $`H(\Sigma)=\Sigma`$ gives $`\eta(z_0,u)=(z_0,u')`$. $`(z_1,u)`$ is fixed by $`\hat p`$ and $`((z_1,u),0)\notin\Sigma`$. So its image is a fixed point outside $`\Sigma`$ and has the form $`((z_j,u''),0)`$, $`j\geq1`$.
*Fibres.* Let $`p^n(\zeta)=z_1`$. $`\{(\zeta,u)\}\times J_\zeta`$ is a connected subset of $`J(F)`$ that contains $`((\zeta,u),0)`$. Its image is connected, contains $`(\eta(\zeta,u),0)`$, and projects to a connected subset of the totally disconnected set $`X`$, that is to $`\eta(\zeta,u)`$. For $`\zeta=z_1`$ the image lies in the part of $`J(F')`$ over $`(z_j,u'')`$, which is $`J'_{z_j}`$ by Lemma 6(c). The set $`\{(z_j,u'')\}\times J'_{z_j}`$ is connected and contains
$`H((z_1,u),0)`$. So the same argument for $`H^{-1}`$ shows that $`H^{-1}`$ maps it into the fibre over $`(z_1,u)`$, where the part of $`J(F)`$ is $`J_{z_1}`$. $`\square`$

Fix a fixed point $`u`$ (nothing to choose if $`k=2`$), and let $`H_0:J_{z_1}\to J'_{z_j}`$ be the homeomorphism given by $`H`$ on the fibre over $`(z_1,u)`$. Then $`H_0(0)=0`$ and $`H_0\circ q_{z_1}=q'_{z_j}\circ H_0`$.

*The lift.* There is a unique homeomorphism $`\hat H:E\to E'_j`$ with $`\ell'_j\circ\hat H=H_0\circ\ell`$ near $`0`$ and $`\hat H(bt)=b_j\hat H(t)`$. Near $`0`$ put $`\hat H=(\ell'_j)^{-1}\circ H_0\circ\ell`$ with the local inverse at $`0`$. For small $`t`$ the conjugacy gives $`\hat H(bt)=b_j\hat H(t)`$. Extend by $`\hat H(t)=b_j^m\hat H(b^{-m}t)`$, $`m`$ large. The value does not depend on $`m`$. The inverse is built in the same way. The identity
$`\ell'_j\circ\hat H=H_0\circ\ell`$ holds on all of $`E`$, since $`\ell'_j(b_j^m\hat H(b^{-m}t))=(q'_{z_j})^m(H_0(\ell(b^{-m}t)))=H_0(\ell(t))`$.

**Lemma 10 (radial homogeneity).** $`j=1`$, and $`\hat H(\rho t)=\rho\hat H(t)`$ whenever $`\rho\gt 0`$ and both $`t`$ and $`\rho t`$ are in $`E`$.

*Proof.* Let $`s\gt 0`$, $`t\in E`$, $`0\lt |t|\lt \tau s`$, and let $`n_i,m_i,v_i,x_i,x`$ be as in Lemma 8. Put $`\xi_n=(\zeta_n,u)`$. Then $`\hat p(\xi_{n+1})=\xi_n`$ and $`\xi_n\to(z_0,u)`$. Write $`\eta(\xi_n)=(\zeta'_n,u'_n)`$. Then $`\zeta'_0=z_j`$, $`p(\zeta'_{n+1})=\zeta'_n`$ and $`\zeta'_n\to z_0`$ by Lemma 9. So Lemma 7 applies to $`(\zeta'_n)`$ and $`F'`$. Let $`C'`$, $`\Pi'_n`$, $`f'_n`$ be its data. They depend on $`\eta`$, but not on $`s`$ and $`t`$.
By Lemma 9 $`H(\xi_{n_i},x_i)=(\eta(\xi_{n_i}),x'_i)`$. As $`i\to\infty`$ this tends to $`H((z_0,u),x)`$. So $`H((z_0,u),x)=((z_0,u'),x')`$ with $`x'_i\to x'`$. The orbit of $`((z_0,u),x)`$ tends to $`((z_0,u),0)`$ and never hits it. So the orbit of $`((z_0,u'),x')`$ tends to $`((z_0,u'),0)`$ and never hits it. So $`x'`$ is in the basin $`\mathcal B'`$ and $`\psi'(x')\neq0`$. Note that $`x'`$ depends only on $`x`$, that is only on the number $`t/(Cs)`$.
Apply $`F'^{\,n_i}`$ to $`(\eta(\xi_{n_i}),x'_i)`$. We get $`H(F^{n_i}(\xi_{n_i},x_i))=H((z_1,u),v_i)`$. So $`f'_{n_i}(x'_i)=H_0(v_i)`$. By Lemma 7, uniformly near $`x'`$, $`f'_{n_i}(x'_i)=\Pi'_{n_i}(\psi'(x')+o(1))=a^{n_i}(C'\psi'(x')+o(1))`$.
On the other hand $`H_0(v_i)=H_0(\ell(b^{-m_i}t))=\ell'_j(\hat H(b^{-m_i}t))=\ell'_j(b_j^{-m_i}\hat H(t))=b_j^{-m_i}(\hat H(t)+o(1))`$. So

```math
a^{n_i}b_j^{m_i}\to\frac{\hat H(t)}{C'\psi'(x')}\in\mathbb C\setminus\{0\}.
```

Since $`a^{n_i}b^{m_i}\to s\in(0,\infty)`$, $`(b_j/b)^{m_i}`$ converges to a number different from $`0`$ and $`\infty`$. As $`m_i\to\infty`$, $`b_j=b`$. The numbers $`A(z_j)`$ are distinct, so $`j=1`$. Moreover

```math
\hat H(t)=C'\,s\,\psi'(x'),\qquad x'\ \text{depending only on}\ t/(Cs).
```

Let now $`t,\rho t\in E`$, $`\rho\gt 0`$, $`t\ne0`$. Choose $`s`$ so large that $`|t|\lt \tau s`$. Then also $`|\rho t|\lt \tau\rho s`$. Use the formula for $`(t,s)`$ and for $`(\rho t,\rho s)`$. In both cases the quotient is $`t/(Cs)`$, so $`x'`$ is the same. So $`\hat H(\rho t)=C'\rho s\psi'(x')=\rho\hat H(t)`$. The case $`t=0`$ is trivial. $`\square`$

## 8. Rays meet the Julia set near a repelling point

**Lemma 11.** Let $`G`$ be holomorphic near $`y\in\mathbb C`$, $`G(y)=y`$, $`G'(y)=\mu`$, $`|\mu|\gt 1`$, and let $`\arg\mu/(2\pi)`$ be irrational. Let $`J\subset\mathbb C`$ be compact, connected, with empty interior and more than one point, $`y\in J`$, and suppose that for all $`x`$ near $`y`$: $`x\in J`$ if and only if $`G(x)\in J`$. Let $`\sigma:[0,\epsilon)\to\mathbb C`$ be a $`C^1`$ curve with $`\sigma(0)=y`$ and $`\sigma'(0)\neq0`$. Then there are $`\epsilon_n\downarrow0`$, $`\epsilon_n\gt 0`$, with $`\sigma(\epsilon_n)\in J`$.

*Proof.* Let $`\chi`$ be the linearising coordinate at $`y`$: $`\chi(G(x))=\mu\chi(x)`$, $`\chi(y)=0`$, univalent on a neighbourhood $`V`$ of $`y`$. After scaling, $`\chi(V)`$ contains $`\{|x|\le|\mu|\}`$, the invariance of $`J`$ holds on $`\chi^{-1}(\{|x|\le1\})`$, and $`J\not\subset\chi^{-1}(\{|x|\le1\})`$. Let $`L=\chi(J\cap V)\cap\{|x|\le1\}`$. $`L`$ is closed, and for $`|x|\le1/|\mu|`$: $`x\in L`$ if and only if $`\mu x\in L`$.
Suppose that $`\sigma(\epsilon)\notin J`$ for all small $`\epsilon\gt 0`$. The curve $`\chi\circ\sigma`$ has a tangent direction $`\phi_0`$ at $`0`$ and is near $`0`$ a radial graph $`\rho\mapsto\rho e^{i\phi(\rho)}`$, $`0\lt \rho\leq\rho_0`$, $`\phi`$ continuous, $`\phi(\rho)\to\phi_0`$ as $`\rho\to0`$ (its modulus is strictly increasing near $`0`$ as $`\sigma`$ is $`C^1`$ with nonzero derivative). It does not meet $`L`$. For $`n`$ large the curve $`\sigma_n=\mu^n(\chi\circ\sigma)\cap\{0\lt |x|\le1\}`$ is a radial graph over $`(0,1]`$. It does not meet $`L`$ by the invariance.
Its arguments differ from $`\phi_n=\phi_0+n\arg\mu`$ by at most $`\sup_{\rho\le|\mu|^{-n}}|\phi(\rho)-\phi_0|\to0`$.
Let $`\Gamma`$ be the component of $`L`$ that contains $`0`$. By the boundary bumping theorem for the continuum $`J`$, $`\Gamma`$ contains a point $`y_1`$ with $`|y_1|=1`$. Let $`\Gamma'`$ be the component of $`\Gamma\setminus\{0\}`$ that contains $`y_1`$. By boundary bumping in the continuum $`\Gamma`$ the closure of $`\Gamma'`$ contains $`0`$. Let $`0\lt \epsilon\lt \pi/8`$. The $`\phi_n`$ are dense modulo $`2\pi`$, also if we omit finitely many $`n`$. So there are $`n,n'`$ such that the arguments of
$`\sigma_n`$ lie in $`(\arg y_1+\epsilon,\arg y_1+2\epsilon)`$ and those of $`\sigma_{n'}`$ in $`(\arg y_1-2\epsilon,\arg y_1-\epsilon)`$. The two radial graphs divide $`\{0\lt |x|\le1\}`$ into two parts. The part with $`y_1`$ lies in the sector $`|\arg x-\arg y_1|\lt 2\epsilon`$. $`\Gamma'`$ is connected and avoids both graphs. So it lies in this sector. This holds for all small $`\epsilon`$. So $`\Gamma'`$ lies on the segment $`(0,y_1]`$. It is connected, contains $`y_1`$, and its closure
contains $`0`$. So $`\Gamma'=(0,y_1]`$ and $`[0,y_1]\subset L`$. By the invariance of $`L`$ the segment $`\mu^n[0,|\mu|^{-n}y_1]`$, which is the unit segment in direction $`\arg y_1+n\arg\mu`$, lies in $`L`$ for all $`n\ge0`$. These directions are dense and $`L`$ is closed. So $`L`$ is the full disc, and $`J`$ has interior points. This is a contradiction. $`\square`$

## 9. End of the proof

**Proposition 2.** Let $`\lambda_0,\lambda\in M`$, let $`i\in\{1,\dots,d-2\}`$ and let $`\arg\mu_i(\lambda_0)/(2\pi)`$ be irrational. If $`F_{\lambda_0}`$ and $`F_\lambda`$ are conjugate on their small Julia sets, then $`|\mu_i(\lambda_0)|=|\mu_l(\lambda)|`$ for some $`l\in\{1,\dots,d-2\}`$.

*Proof.* Use the notation of Section 7. By Lemma 10 $`j=1`$, so $`H_0:J_{z_1}\to J'_{z_1}`$ conjugates $`q_{z_1}=q_{z_1,\lambda_0}`$ to $`q'_{z_1}=q_{z_1,\lambda}`$, and $`H_0(0)=0`$. The point $`y=w_i(\lambda_0)`$ is a repelling fixed point, so $`y\in J_{z_1}`$. Then $`y':=H_0(y)`$ is a fixed point of $`q'_{z_1}`$ in $`J'_{z_1}`$ different from $`0`$. The attracting fixed point is not in $`J'_{z_1}`$. So $`y'=w_l(\lambda)`$ for some $`l`$. Put $`\mu=\mu_i(\lambda_0)`$, $`\mu'=\mu_l(\lambda)`$.
Choose $`t_0\in E`$ with $`\ell(t_0)=y`$ (Section 6). Then $`t_0\neq0`$ and the derivative of $`\ell`$ at $`t_0`$ is not $`0`$. The curve $`\sigma(\epsilon)=\ell((1+\epsilon)t_0)`$ is $`C^1`$ with $`\sigma(0)=y`$ and nonzero derivative. Lemma 11 applies to $`G=q_{z_1}`$ and $`J=J_{z_1}`$ (Lemma 4(a), and $`q_{z_1}^{-1}(J_{z_1})=J_{z_1}`$). So there are $`\epsilon_n\downarrow0`$ with $`y_n:=\ell((1+\epsilon_n)t_0)\in J_{z_1}`$, that is $`(1+\epsilon_n)t_0\in E`$. Put $`t'_0=\hat H(t_0)`$. By Lemma 10

```math
y'_n:=H_0(y_n)=\ell'_1(\hat H((1+\epsilon_n)t_0))=\ell'_1((1+\epsilon_n)t'_0),\qquad \ell'_1(t'_0)=y',\quad t_0'\neq0 .
```

$`\ell'_1`$ has a nonzero derivative at $`t'_0\in E'_1`$. So there is a constant $`c_1\ge1`$ with $`c_1^{-1}\epsilon_n\le|y_n-y|\le c_1\epsilon_n`$ and $`c_1^{-1}\epsilon_n\le|y'_n-y'|\le c_1\epsilon_n`$ for large $`n`$.
Let $`U'`$ be a disc around $`y'`$ on which $`q'_{z_1}`$ is linearisable, and let $`U`$ be a disc around $`y`$ on which $`q_{z_1}`$ is linearisable, with $`H_0(U\cap J_{z_1})\subset U'`$. Let $`N_n`$ be the largest integer such that $`q_{z_1}^m(y_n)\in U`$ for $`0\le m\le N_n`$. It is finite as $`y_n\ne y`$, and $`N_n\to\infty`$. The points $`q_{z_1}^{N_n}(y_n)\in U\cap J_{z_1}`$ stay away from $`y`$, since their images are not in $`U`$. So $`|y_n-y|\cdot|\mu|^{N_n}`$ is bounded and bounded away from $`0`$ (linearise). The points
$`(q'_{z_1})^m(y'_n)=H_0(q_{z_1}^m(y_n))`$, $`0\le m\le N_n`$, are in $`U'`$, and for $`m=N_n`$ they stay away from $`y'`$ because $`H_0^{-1}`$ is continuous. So $`|y'_n-y'|\cdot|\mu'|^{N_n}`$ is bounded and bounded away from $`0`$. Divide. $`(|\mu|/|\mu'|)^{N_n}`$ is bounded and bounded away from $`0`$, and $`N_n\to\infty`$. So $`|\mu|=|\mu'|`$. $`\square`$

*Proof of Theorem 1.* Lemma 3(i) gives the data, and Proposition 1 gives part 1. Let $`B`$ be the set of $`\lambda_0\in M`$ with $`\arg\mu_1(\lambda_0)/(2\pi)`$ rational. $`\mu_1`$ is holomorphic, without zeros and not constant. So $`B`$ is a countable union of sets on which $`\log\mu_1`$ (a branch on the disc $`M`$) has a given imaginary part. Each of them has measure zero. Let $`\lambda_0\in M\setminus B`$. By Proposition 2 the set of $`\lambda`$ with $`F_\lambda`$ conjugate to $`F_{\lambda_0}`$ is contained in
$`\bigcup_{l}\{\lambda\in M:|\mu_l(\lambda)|=|\mu_1(\lambda_0)|\}`$. Each $`\mu_l`$ is not constant by (H4), so $`\log|\mu_l|`$ is a nonconstant harmonic function and its level sets have measure zero. $`\square`$

*Proof of Theorem 2.* Lemma 3(ii) and Proposition 1 give the weak stability. Here $`d-2=1`$ and $`\mu_1=\mu=3-2b+Y=\frac{499}{500}+Y`$. The number $`Y_0=3+i/1000`$ satisfies $`e_0Y_0^2=Y_0-(b-1)`$ with $`e_0=\frac13+\lambda_0`$, by the definition of $`\lambda_0`$. One computes $`|\lambda_0|\lt 1/6000`$. The product of the two roots $`Y`$ is $`(b-1)/e_0`$, of modulus less than $`0.0031`$. So $`Y_0`$ is the large root $`Y(\lambda_0)`$, and
$`\mu(\lambda_0)=\frac{499}{500}+3+\frac i{1000}=\frac{1999}{500}+\frac i{1000}`$. Its argument $`\phi`$ has $`\tan\phi=1/3998`$. If $`\phi/\pi`$ were rational, then the rational number $`\tan\phi`$ would be $`0`$ or $`\pm1`$ (classical, Niven). So $`\phi/(2\pi)`$ is irrational. Proposition 2 gives $`|\mu(\lambda)|=|\mu(\lambda_0)|`$ for every $`\lambda\in M`$ with $`F_\lambda`$ conjugate to $`F_{\lambda_0}`$. $`\mu`$ is not constant by (H4). So every neighbourhood of $`\lambda_0`$ contains $`\lambda`$ with $`|\mu(\lambda)|\ne|\mu(\lambda_0)|`$. $`\square`$

## 10. Remarks

1. *Where the one dimensional argument breaks.* The repelling periodic points move holomorphically and without collisions. The motion does not extend continuously to the closure at the points of $`J(F_\lambda)`$ over $`z_0`$ that lie in the basin of the saddle.
2. *What is not used.* No property of $`H`$ beyond being a conjugacy is used. The result does not contradict the conjugacies on sets of full measure that are known for weakly stable families.
3. *Degree two.* The maps above need $`d\ge3`$. For $`k=2`$, $`d=2`$ a skew product of this form has $`q_z(w)=A(z)w+w^2`$ after scaling, and there is no free parameter $`\lambda`$. Part II uses a perturbation of this map in the base variable instead.
4. *Hyperbolicity.* The maps are not uniformly expanding on $`J(F_\lambda)`$, since $`J(F_\lambda)`$ contains a saddle. This is necessary, because conjugacy on the small Julia set is known near uniformly expanding maps.

# Part II. Degree two

## 11. Statement

Let $`p(z)=70z^2-35=35\,T_2(z)`$, $`M=\{|\lambda|\lt 1/1000\}`$ and

```math
F_\lambda(z,w)=\big(70z^2-35+\lambda w^2,\ (1+\tfrac{z}{1000})w+w^2\big),\qquad F_\lambda^{(k)}(z,w,u)=(F_\lambda(z,w),p(u_1),\dots,p(u_{k-2})).
```

**Theorem 3.** Let $`k\ge2`$. $`(F^{(k)}_\lambda)_{\lambda\in M}`$ is a holomorphic family of degree $`2`$ endomorphisms of $`\mathbb P^k`$. It is weakly stable, and $`N=M`$ serves all repelling cycles in the small Julia sets and all parameters.
There is a holomorphic function $`\mu`$ on $`M`$, not constant, and a set $`B\subset M`$ of measure zero such that for $`\lambda_0\in M\setminus B`$ every $`\lambda\in M`$ for which $`F^{(k)}_\lambda`$ is conjugate to $`F^{(k)}_{\lambda_0}`$ on the small Julia sets satisfies $`|\mu(\lambda)|=|\mu(\lambda_0)|`$.
So no $`\lambda_0\in M\setminus B`$ has a neighbourhood as in the question.

The degree two part of $`F_\lambda`$ is $`(70z^2+\lambda w^2,\ zw/1000+w^2)`$. If the second component is $`0`$, then $`w=0`$ or $`w=-z/1000`$, and the first one is then $`70z^2`$ or $`(70+\lambda/10^6)z^2`$. So the only common zero is $`0`$, and $`F_\lambda`$ is an endomorphism of $`\mathbb P^2`$. The same holds for $`F_\lambda^{(k)}`$.

The fixed points of $`p`$ are $`z_0=-7/10`$ and $`z_1=5/7`$. Put $`A(z)=1+z/1000`$, $`a=A(z_0)=9993/10000\lt 1`$, $`b=A(z_1)=1401/1400\gt 1`$. $`1401=3\cdot467`$, and the prime $`467`$ divides none of $`1400,9993,10000`$. So $`\log a/\log b`$ is irrational (compare the $`467`$-adic valuations in $`a^m=b^n`$).
As in Lemma 1, $`J_p`$ is a Cantor set in $`[-1,1]`$, equal to the set of bounded orbits, all periodic points of $`p`$ are repelling, and backward orbits in $`J_p`$ that converge to $`z_0`$ do so geometrically (here $`|p'(z)|=140|z|\gt 90`$ on $`J_p`$, see (12.1)).

The line $`w=0`$ is invariant, and $`F_\lambda(z,0)=(p(z),0)`$ does not depend on $`\lambda`$. The new difficulty is that vertical lines are not mapped to vertical lines. They are replaced by the sets of points with the same itinerary.

## 12. Bounded orbits, itineraries and tubes

Let $`K_\lambda\subset\mathbb C^2`$ be the set of points with bounded orbit under $`F_\lambda`$. We often omit $`\lambda`$. For a point $`x`$ we write $`z(x),w(x)`$ for its coordinates.

**Lemma 12.** (a) $`|z|\le0.7144`$, $`|w|\le2.001`$ and $`|z^2-\frac12|\le0.0103`$ on $`K_\lambda`$. So $`\mathrm{Re}\,z\neq0`$ on $`K_\lambda`$. In particular (case $`w=0`$)

```math
|\zeta|\le0.7144,\quad |\zeta^2-\tfrac12|\le0.0103,\quad|\zeta|\ge0.699\qquad\text{for }\zeta\in J_p.\tag{12.1}
```

(b) For $`x\in K_\lambda`$ there is exactly one $`\zeta=\pi(x)\in J_p`$ such that $`\mathrm{Re}\,z(F^n(x))`$ and $`p^n(\zeta)`$ have the same sign for all $`n\ge0`$. The map $`\pi:K_\lambda\to J_p`$ is continuous and $`\pi\circ F=p\circ\pi`$. Let $`K_\zeta=\pi^{-1}(\zeta)`$. Then $`(\zeta,0)\in K_\zeta`$.
(c) If $`x,x'\in K_\zeta`$, then $`|z(x)-z(x')|\le|\lambda|\,(|w(x)|+|w(x')|)\,|w(x)-w(x')|`$. In particular $`w`$ is injective on $`K_\zeta`$ and $`|z(x)-\zeta|\le|\lambda||w(x)|^2`$.

*Proof.* (a) Let $`m_z,m_w`$ be the suprema of $`|z|,|w|`$ on a bounded orbit. From $`|w_{n+1}|\ge|w_n|(|w_n|-1-m_z/1000)`$ we get $`m_w\le2+m_z/1000`$. From the first component $`70m_z^2\le m_z+35+\frac{1}{1000}(2+\frac{m_z}{1000})^2`$. This is false for $`m_z\ge1`$, since then the right side is at most $`m_z^2(1+35+0.005)`$. So $`m_z\lt 1`$, $`m_w\le2.001`$, and
$`70m_z^2-m_z-35.0041\le0`$ gives $`m_z\le(1+\sqrt{1+280\cdot35.0041})/140\le0.7144`$. Then $`|z_n^2-\frac12|=|z_{n+1}-\lambda w_n^2|/70\le(0.7144+0.0041)/70\le0.0103`$. Finally $`0.4897\gt 0.699^2`$.
(b) $`p`$ maps each of $`[-1,1]\cap\{\pm x\gt 0\}\cap p^{-1}([-1,1])`$ diffeomorphically onto $`[-1,1]`$ with derivative of modulus $`\gt 90`$. So points of $`J_p`$ correspond bijectively and homeomorphically to sign sequences. The signs are locally constant on $`K_\lambda`$. This gives (b), and $`(\zeta,0)`$ has the orbit $`(p^n(\zeta),0)`$.
(c) Let $`\Delta z,\Delta w`$ be the differences of the coordinates and $`S=|w(x)|+|w(x')|`$. Let $`\Delta z^+,\Delta w^+,S^+`$ be the same for $`F(x),F(x')`$. By (a), $`|\arg z|\lt 0.02`$ or $`|\arg(-z)|\lt 0.02`$ for the points of $`K`$, and both $`z`$-coordinates have the same sign of the real part. So $`|z(x)+z(x')|\ge2\cdot0.699\cos0.02\ge1.39`$. We have

```math
\Delta z^+=70(z(x)+z(x'))\Delta z+\lambda(w(x)+w(x'))\Delta w,\quad \Delta w^+=(A(z(x))+w(x)+w(x'))\Delta w+\tfrac{1}{1000}w(x')\Delta z .
```

Suppose that $`|\Delta z|\gt |\lambda|S|\Delta w|`$. Then $`|\Delta z^+|\ge97.3|\Delta z|-|\Delta z|=96.3|\Delta z|`$. Moreover $`|w(F(x))|\le3.002|w(x)|`$, so $`S^+\le3.002S`$, and
$`|\lambda|S^+|\Delta w^+|\le3.002\,|\lambda|S(5.01|\Delta w|+0.0021|\Delta z|)\le15.1|\Delta z|+0.1|\Delta z|\lt |\Delta z^+|`$. So the inequality holds again for the images, and by induction $`|z(F^n(x))-z(F^n(x'))|\ge96^n|\Delta z|`$, which is unbounded. This is a contradiction. The second statement follows, with $`x'=(\zeta,0)`$. $`\square`$

**Tubes.** For $`\zeta\in J_p`$ let $`\mathcal T_\zeta=\{(z,w):|w|\lt \frac52,\ |z-\zeta|\le\frac{|w|^2}{20}\}`$. By Lemma 12, $`K_\zeta\subset\mathcal T_\zeta`$.

**Lemma 13.** (a) Let $`x'\in\mathcal T_{p(\zeta)}`$ and $`F(x)=x'`$, and let $`\mathrm{Re}\,z(x)`$ have the sign of $`\zeta`$. Then $`x\in\mathcal T_\zeta`$. There are exactly two such points $`x`$ with multiplicity.
(b) For $`x\in\mathcal T_\zeta`$, $`w=w(x)`$, $`s=A(\zeta)\in[0.999,1.001]`$: $`w(F(x))=w(s+w+\epsilon)`$ with $`|\epsilon|\le|w|^2/20000`$, and $`|w(F(x))|\le3.502|w|`$. If $`F(x)\in\mathcal T_{p(\zeta)}`$, then $`|z(x)|\ge0.696`$.

*Proof.* (b) $`A(z)-A(\zeta)=(z-\zeta)/1000`$ gives the first claim. (a) $`|z(x')|\le0.7144+0.3125\le1.03`$. From $`z^2=\frac12+(z(x')-\lambda w^2)/70`$ we get $`|z|^2\le0.52+|w|^2/70000`$ and so $`|A(z)-1|\le0.001+10^{-5}|w|`$. If $`|w|\ge\frac52`$, then $`|w(x')|\ge|w|(|w|-|A(z)|)\ge\frac52\cdot1.49\gt \frac52`$, a contradiction. So $`|w|\lt \frac52`$. Then
$`|z^2-\frac12|\le(1.03+0.0063)/70\le0.0149`$. So $`|z|\ge0.696`$ and $`|\arg(\pm z)|\lt 0.02`$ for the proper sign, and $`|z+\zeta|\ge2\cdot0.696\cdot\cos0.02\ge1.39`$. From $`70(z+\zeta)(z-\zeta)=z(x')-p(\zeta)-\lambda w^2`$ and $`|w(x')|\le3.502|w|`$

```math
|z-\zeta|\le\frac{(3.502^2/20+0.001)|w|^2}{97.3}\le\frac{|w|^2}{150}\le\frac{|w|^2}{20}.
```

(The estimate $`|w(x')|\le|w|(|A(z)|+|w|)\le3.502|w|`$ holds here.) For the number of points let $`h(w)=\pm\sqrt{\frac12+(z(x')-\lambda w^2)/70}`$ with the sign of $`\zeta`$, a holomorphic function on $`|w|\lt 3`$ with $`|h|\lt 1`$. We need the zeros of $`w^2+A(h(w))w-w(x')`$. On $`|w|=\frac52`$, $`|w^2+w-w(x')|\ge6.25-2.5-2.5\gt 0.0025\ge|A(h)-1||w|`$. By Rouché's theorem there are two zeros. The last claim of (b) was shown on the way. $`\square`$

**Lemma 14 (disc trap).** For $`\rho\gt 0`$ let $`D_\rho=\{w:|w|^2+2\rho\,\mathrm{Re}\,w\lt 0\}`$, the open disc with centre $`-\rho`$ and radius $`\rho`$. Let $`w\in\overline{D_{2/5}}\setminus\{0\}`$, $`s\in[0.999,1.001]`$ and $`|\epsilon|\le|w|^2/1000`$. Then $`w(s+w+\epsilon)\in D_{3/10}`$.

*Proof.* There is a unique $`\rho'\in(0,\frac25]`$ with $`w=\rho'(e^{i\theta}-1)`$. Put $`X=1-\cos\theta\in(0,2]`$. So $`|w|^2=2\rho'^2X`$ and $`\mathrm{Re}\,w=-\rho'X`$. For $`W=w(s+w)`$ direct computation gives

```math
|s+w|^2=s^2-2\rho'(s-\rho')X,\quad \mathrm{Re}\,W=-\rho'X(s+2\rho'-2\rho'X),\quad |W|^2+2\rho\,\mathrm{Re}\,W=2\rho'X\,\Phi,
```

```math
\Phi=\rho's^2-\rho(s+2\rho')+2\rho'X\big(\rho-\rho'(s-\rho')\big).
```

$`\Phi`$ is affine in $`X`$. Let $`\rho=\frac3{10}`$. For $`s=1`$: at $`X=0`$, $`\Phi=0.4\rho'-0.3\le-0.14`$. At $`X=2`$, $`\Phi=(1-2\rho')(\rho'-0.3-2\rho'^2)\le-0.2\cdot0.175=-0.035`$. Changing $`s`$ from $`1`$ to a value in $`[0.999,1.001]`$ changes $`\Phi`$ at $`X\in\{0,2\}`$ by at most $`0.4\cdot0.002001+0.0003+4\cdot0.16\cdot0.001\le0.002`$. So $`\Phi\le-0.033`$ for all $`X\in[0,2]`$.
Let $`W'=W+\epsilon w`$. $`|w|\le0.8`$ and $`|W|\le1.45`$. So $`|W'|^2+0.6\,\mathrm{Re}W'\le2\rho'X\Phi+|\epsilon w|(2|W|+|\epsilon w|+0.6)\le2\rho'X\Phi+0.001|w|^3\cdot3.6\le2\rho'X(\Phi+0.0036\cdot0.8\cdot\rho')\lt 0`$. $`\square`$

**Lemma 15 (comparison).** Let $`s\in[0.999,1.001]`$, $`0\lt |w|\le\frac52`$. If $`w\notin D_{2/5}`$, then $`|s+2w|^2-|s+w|^2\ge0.49|w|^2`$ and $`|s+2w|-|s+w|\ge0.05|w|^2`$. If $`w\in D_{3/10}`$, then $`|s+2w|^2-|s+w|^2\le-0.33|w|^2`$.

*Proof.* The difference of squares is $`2s\,\mathrm{Re}\,w+3|w|^2`$. If $`w\notin D_{2/5}`$, then $`2\mathrm{Re}\,w\ge-\frac52|w|^2`$, and $`3-2.5\cdot1.001\ge0.49`$. Divide by $`|s+2w|+|s+w|\le6.001+3.501`$. If $`w\in D_{3/10}`$, then $`2\mathrm{Re}\,w\lt -\frac{10}3|w|^2`$, and $`3-\frac{10}3\cdot0.999=-0.33`$. $`\square`$

## 13. Periodic points and weak stability

The derivative is $`DF(v_z,v_w)=(140z\,v_z+2\lambda w\,v_w,\ \frac{w}{1000}v_z+(A(z)+2w)v_w)`$. For $`x`$ with $`w=w(x)\neq0`$ let $`\mathcal C_x=\{(v_z,v_w):|v_z|\le|w||v_w|/100\}`$ (slow cone).

**Lemma 16.** Let $`x\in\mathcal T_\zeta`$, $`F(x)\in\mathcal T_{p(\zeta)}`$, $`w(x)\ne0`$, $`w(F(x))\neq0`$. If $`v\notin\mathcal C_x`$, then $`DF_x(v)\notin\mathcal C_{F(x)}`$, and the $`z`$-component of $`DF_x(v)`$ has modulus at least $`97|v_z|`$.

*Proof.* Let $`v'=DF_x(v)`$ and $`w'=w(F(x))`$. By Lemma 13, $`|140z|\ge97.4`$. So $`|v'_z|\ge97.4|v_z|-0.002|w||v_w|\ge(97.4-0.2)|v_z|`$. And $`|w'||v'_w|/100\le0.03502|w|(0.0025|v_z|+6.01|v_w|)\le(0.001+21.1)|v_z|\lt |v'_z|`$. $`\square`$

**Lemma 17.** Let $`x\in K_\lambda`$ be periodic with period $`n`$, $`\zeta=\pi(x)`$, and $`w_i=w(F^i(x))`$. One of the following holds.
(a) $`w_i=0`$ for all $`i`$ and $`x=(\zeta,0)`$. The eigenvalues of $`DF^n_x`$ are $`(p^n)'(\zeta)`$ and $`\prod_{i\lt n}A(p^i(\zeta))`$.
(b) $`w_i\in D_{3/10}`$ for all $`i`$. Then $`DF^n_x`$ has an eigenvalue of modulus $`\lt 1`$.
(c) $`w_i\notin\overline{D_{2/5}}`$ for all $`i`$. Then $`x`$ is repelling, with eigenvalues $`\mu_f,\mu_s`$ with $`|\mu_f|\ge97^n\gt 6.01^n\ge|\mu_s|\gt 1`$. The eigenvector of $`\mu_s`$ lies in $`\mathcal C_x`$, and the one of $`\mu_f`$ does not.

*Proof.* If one $`w_i`$ is $`0`$, all are, and Lemma 12(c) gives $`x=(\zeta,0)`$. The derivative is triangular there. Now let all $`w_i\ne0`$. If some $`w_i\in\overline{D_{2/5}}`$, then all later ones are in $`D_{3/10}`$ by Lemmas 13(b) and 14, so all are. So we are in case (b) or (c).
Suppose first that $`DF^n_x`$ is invertible. By Lemma 16, $`(DF^n_x)^{-1}`$ maps $`\mathcal C_x`$ into itself. $`\mathcal C_x`$ is a closed disc in the projective line. By Brouwer's theorem there is an eigenvector $`v^{(0)}\in\mathcal C_x`$, and $`v^{(i)}=DF^i_x v^{(0)}\in\mathcal C_{F^i(x)}`$ by Lemma 16. In particular $`v^{(i)}_w\ne0`$. With $`s_i=A(p^i(\zeta))`$,

```math
\frac{v^{(i+1)}_w}{v^{(i)}_w}=s_i+2w_i+\epsilon'_i,\quad|\epsilon'_i|\le\frac{|w_i|^2}{20000}+\frac{|w_i|}{1000}\cdot\frac{|w_i|}{100}\le\frac{6|w_i|^2}{10^5},\qquad \frac{w_{i+1}}{w_i}=s_i+w_i+\epsilon_i,\quad|\epsilon_i|\le\frac{5|w_i|^2}{10^5}.
```

The product of the second quotients over one period is $`1`$. So the eigenvalue $`\mu_s`$ of $`v^{(0)}`$ is

```math
\mu_s=\prod_{i\lt n}\frac{s_i+2w_i+\epsilon'_i}{s_i+w_i+\epsilon_i}.\tag{13.1}
```

$`|s_i+2w_i|\le6.001`$ and $`|s_i+w_i|\le3.501`$. So replacing $`\epsilon_i,\epsilon'_i`$ by $`0`$ changes the squares of the moduli by at most $`0.002|w_i|^2`$. By Lemma 15 each factor has modulus $`\lt 1`$ in case (b) and $`\gt 1`$ in case (c). In case (c) each numerator has modulus at most $`6.01`$, so $`|\mu_s|\le6.01^n`$. Take $`v\notin\mathcal C_x`$ which is not an eigenvector. By Lemma 16 the $`z`$-component of $`DF^{nm}_xv`$ grows at least like $`97^{nm}`$. So the other eigenvalue has modulus at least $`97^n`$. If its
eigenvector were in $`\mathcal C_x`$, its eigenvalue would also be given by (13.1), which is impossible.
If $`DF^n_x`$ is not invertible, then $`0`$ is an eigenvalue, and it remains to exclude case (c). $`\det DF_y=140z(A(z)+2w)-\lambda w^2/500`$. If this vanishes at a point $`y=F^i(x)`$, then $`|A(z)+2w|\le10^{-6}\cdot2\cdot6.25/97\lt 10^{-6}`$. So $`|w+\frac12|\lt 0.001`$ and $`w\in D_{2/5}`$. $`\square`$

**Proposition 3.** All repelling periodic points of $`F_{\lambda_0}`$ in $`K_{\lambda_0}`$ can be followed holomorphically over all of $`M`$. They stay repelling and stay in $`K_\lambda`$.

*Proof.* Fix $`n`$ and a periodic $`\zeta\in J_p`$ with $`p^n(\zeta)=\zeta`$. Let $`Z`$ be the set of $`(\lambda,x)`$ with $`\lambda\in M`$, $`x\in K_\lambda`$, $`\pi(x)=\zeta`$, $`F^n_\lambda(x)=x`$, $`x`$ repelling. $`1`$ is not an eigenvalue at repelling points, periodic points have bounded orbits, and the signs of $`\mathrm{Re}z`$ are locally constant. So $`Z\to M`$ is a local homeomorphism by the implicit function theorem. We show that it is proper.
Let $`(\lambda_i,x_i)\in Z`$, $`\lambda_i\to\lambda_\infty\in M`$. By the bounds in Lemma 12(a) we can pass to a limit $`x_i\to x_\infty\in K_{\lambda_\infty}`$, a periodic point over $`\zeta`$. The eigenvalues at $`x_\infty`$ have modulus at least $`1`$. So case (b) of Lemma 17 is excluded. In case (c) $`x_\infty`$ is repelling. In case (a) $`x_\infty=(\zeta,0)`$ and $`\Pi=\prod_{i\lt n}A(p^i(\zeta))\geq1`$. If $`\Pi\gt 1`$, $`x_\infty`$ is repelling. If $`\Pi=1`$, then $`(\zeta,0)`$ is not repelling for any $`\lambda`$, so $`w(x_i)\neq0`$.
Let $`\omega=w(x_i)`$ and $`\omega_l=w(F^l(x_i))`$. Then $`\omega_l=\omega\prod_{j\lt l}s_j\,(1+O(|\omega|))`$, and $`1=\prod_{l\lt n}\omega_{l+1}/\omega_l=\prod_{l\lt n}(s_l+\omega_l+\epsilon_l)=1+\sum_{l\lt n}\omega_l/s_l+O(|\omega|^2)=1+\omega\sum_{l\lt n}s_l^{-1}\prod_{j\lt l}s_j+O(|\omega|^2)`$. The sum is positive. So $`\omega=O(|\omega|^2)`$ with a constant independent of $`i`$, which is impossible for $`\omega\to0`$, $`\omega\neq0`$. So $`Z\to M`$ is a finite covering of a disc, and each point of $`Z`$ lies on a holomorphic section.
As in Proposition 1 the points of a cycle stay distinct. $`\square`$

## 14. The small Julia set

Let $`k=2`$ first and $`J=J(F_\lambda)`$, $`\mu_J`$ the measure of maximal entropy.

**Lemma 18.** (a) $`J\subset K_\lambda`$, $`F^{-1}(J)=J`$, and $`\pi(J)=J_p`$. (b) No point $`x\in J`$ has $`w(x)\in\overline{D_{2/5}}\setminus\{0\}`$.

*Proof.* (a) The line at infinity is completely invariant and attracting. So $`\mathbb P^2\setminus K_\lambda`$ is an open set, and all its points in $`\mathbb C^2`$ tend to the line at infinity and are not recurrent. $`\mu_J`$ is invariant and does not charge the line (it has no mass on proper analytic sets). By the Poincaré recurrence theorem $`\mu_J(\mathbb P^2\setminus K_\lambda)=0`$. So $`J\subset K_\lambda`$. $`J`$ is completely invariant since $`F^*\mu_J=4\mu_J`$. $`\pi(J)`$ is closed and not empty. By Lemma 13(a) it contains with $`\zeta'`$ both $`p`$-preimages of $`\zeta'`$. So $`\pi(J)=J_p`$.
(b) $`\{x\in K_\lambda:w(x)\in D_{2/5}\}`$ is relatively open in $`K_\lambda`$ and contains no repelling periodic point (Lemma 17). The repelling periodic points in $`J`$ are dense in $`J`$ (Briend-Duval, see arXiv:0810.0811, Theorem 1.4.13). So $`J`$ does not meet this set. If $`x\in J`$ and $`w(x)\in\partial D_{2/5}\setminus\{0\}`$, then $`F(x)\in J`$ and $`w(F(x))\in D_{3/10}`$ by Lemma 14, a contradiction. $`\square`$

**Lifting of paths.** Let $`\Omega_\zeta=\{x\in\mathcal T_\zeta:w(x)\notin\overline{D_{2/5}}\}`$. By Lemmas 13 and 14, and since critical points in the tubes have $`w\in D_{2/5}`$ (end of the proof of Lemma 17), $`F`$ is an unbranched covering of degree $`2`$ from
$`\Omega'_\zeta=\{x\in\mathcal T_\zeta:F(x)\in\Omega_{p(\zeta)}\}\subset\Omega_\zeta`$ onto $`\Omega_{p(\zeta)}`$. For a tangent vector $`v`$ at $`x\in\Omega_\zeta`$ put

```math
\|v\|_x=\max\big(|v_w|/|w|,\ |v_z|/|w|^2\big),\qquad w=w(x).
```

"Length" of a piecewise $`C^1`$ path in $`\Omega_\zeta`$ means length for this norm. If a path has length $`\Lambda`$, then $`|\log|w||`$ varies by at most $`\Lambda`$ on it.

**Lemma 19.** Let $`x\in\Omega'_\zeta`$, $`w=w(x)`$, $`w'=w(F(x))`$, $`v'=DF_x(v)`$. Then $`\|v'\|\ge\kappa(x)\|v\|`$ with $`\kappa(x)\ge1+0.013|w|^2`$. Moreover for each $`r\gt 0`$ there is $`c_r\gt 0`$ such that $`\kappa(x)`$ can be chosen $`\ge c_r/|w'|`$ if $`|w|\ge r`$.

*Proof.* Let $`P=|v_w|/|w|`$, $`Q=|v_z|/|w|^2`$, and $`P',Q'`$ the same for $`v'`$. As $`|v_z|\le(|v'_z|+0.002|w||v_w|)/97.4`$, $`Q\le\frac{1}{97.4}(\frac{|w'|^2}{|w|^2}Q'+0.002P)`$. If $`Q\ge P`$, then $`\|v\|=Q\le1.0001\frac{|w'|^2}{97.4|w|^2}\|v'\|`$, and $`|w'|^2\le12.3|w|^2`$. So $`\|v'\|\ge7\|v\|`$, and $`\ge\frac{90r^2}{|w'|^2}\|v\|`$ if $`|w|\ge r`$.
If $`Q\lt P`$, then with $`w'=w(s+w+\epsilon)`$ and $`v'_w=(A(z)+2w)v_w+\frac w{1000}v_z`$

```math
\frac{\|v'\|}{\|v\|}\ge\frac{P'}{P}\ge\frac{|s+2w|-|w|^2/20000-|w|^2/1000}{|s+w|+|w|^2/20000}\ge1+\frac{0.048|w|^2}{3.502}\ge1+0.013|w|^2
```

by Lemma 15. Now let also $`|w|\ge r`$. If $`|w'|\le r/10`$, then $`|s+w+\epsilon|=|w'|/|w|\le\frac1{10}`$, so $`|w|\ge0.89`$ and $`|A(z)+w|\le0.11`$. Then the numerator of the first quotient above can be replaced by $`|A(z)+2w|-|w|^2/1000\ge|w|-0.11-0.01\ge\frac12`$, and
$`P'/P\ge\frac12|w|/|w'|\ge0.4/|w'|`$. If $`|w'|\gt r/10`$, then $`\kappa\ge1\ge(r/10)/|w'|`$. As $`|w'|\lt \frac52`$, $`90r^2/|w'|^2\ge36r^2/|w'|`$. So $`c_r=\min(36r^2,\,0.4,\,r/10)`$ is possible. $`\square`$

**Lemma 20.** (a) $`J_p\times\{0\}\subset J`$. (b) Every repelling periodic point of $`F`$ in $`K_\lambda`$ lies in $`J`$. (c) For every $`x\in J`$ with $`\pi(x)=z_1`$, $`w(x)\neq0`$ there are $`x_m\in J`$, $`\pi(x_m)=z_1`$, $`F^m(x_m)=x`$, $`x_m\to(z_1,0)`$.

*Proof.* (c) and (a). $`J\cap K_{z_1}\neq\emptyset`$ by Lemma 18. It contains a point $`x`$ with $`w(x)\neq0`$: if $`(z_1,0)\in J`$, then its second preimage in $`\mathcal T_{z_1}`$ is in $`J`$ and has $`w=-A(z)\ne0`$. Let $`x`$ be such a point. $`(z_1,0)`$ is a repelling fixed point with eigenvalues $`100`$ and $`b`$. Let $`G`$ be the local inverse of $`F`$ there, contracting a neighbourhood $`V`$ of $`(z_1,0)`$. Let $`c_0=(z_1,\omega)\in V`$ with small $`\omega\gt 0`$. Then $`c_0\in\Omega_{z_1}`$,
and $`c_m=G^m(c_0)\in\Omega_{z_1}`$ by Lemma 13(a), $`c_m\to(z_1,0)`$, $`w(c_m)\neq0`$. $`\Omega_{z_1}`$ is path connected: $`\{|w|\lt \frac52\}\setminus\overline{D_{2/5}}`$ is connected, and over each $`w`$ we have the disc $`|z-z_1|\le|w|^2/20`$. Join $`c_0`$ to $`x`$ by a path of finite length $`\Lambda`$ in $`\Omega_{z_1}`$ ($`x\in\Omega_{z_1}`$ by Lemma 18(b)). Its lift under $`F^m`$ that starts at $`c_m`$ ends at a point $`x_m\in\Omega_{z_1}`$ with $`F^m(x_m)=x`$, so $`x_m\in J\cap K_{z_1}`$. By Lemma 19 the lift has length at most $`\Lambda`$.
So $`|w(x_m)|\le e^\Lambda|w(c_m)|\to0`$ and $`x_m\to(z_1,0)`$. This is (c), and $`(z_1,0)\in J`$. The points $`(\zeta,0)`$ with $`p^m(\zeta)=z_1`$ are preimages of $`(z_1,0)`$, so they are in $`J`$. They are dense in $`J_p\times\{0\}`$.
(b) Let $`y`$ be repelling with period $`n`$, $`\zeta=\pi(y)`$. If $`w(y)=0`$ use (a). Let $`w(y)\ne0`$. Then $`y\in\Omega_\zeta`$ by Lemma 17. As in (c) there is $`x\in J\cap K_\zeta`$ with $`w(x)\ne0`$ (of the two preimages of $`(p(\zeta),0)\in J`$ in $`\mathcal T_\zeta`$ one has $`w=0`$ and the other one $`w=-A(z)\ne0`$). Let $`\gamma_0:[0,1]\to\Omega_\zeta`$ be a path of finite length from $`y`$ to $`x`$, and $`\gamma_{m+1}`$ the lift of $`\gamma_m`$ under $`F^n`$ that starts at $`y`$. So $`\gamma_m(1)\in J`$. Let $`\Sigma`$ be the set of $`\tau\in[0,1]`$ for which the length of $`\gamma_m|[0,\tau]`$ tends to $`0`$.
$`0\in\Sigma`$, and $`\Sigma`$ is an interval. Let $`\tau^*=\sup\Sigma`$. Choose $`\tau\in\Sigma`$, $`\tau\le\tau^*`$, and $`\tau'\ge\tau^*`$, with $`\tau'\gt \tau^*`$ if $`\tau^*\lt 1`$, such that the length of $`\gamma_0|[\tau,\tau']`$ is less than $`\log2`$. By Lemma 19 this remains true for all $`\gamma_m`$. For large $`m`$ all points of $`\gamma_m([0,\tau'])`$ then satisfy $`|w|\ge|w(y)|/4`$. So by Lemma 19 each further lift contracts the length of $`\gamma_m|[0,\tau']`$ by a fixed factor less than $`1`$.
So $`\tau'\in\Sigma`$. Hence $`\tau^*=1\in\Sigma`$ and $`\gamma_m(1)\to y`$. $`J`$ is closed, so $`y\in J`$. $`\square`$

Proposition 3 and Lemma 20(b) prove that the family is weakly stable for $`k=2`$. For $`k\gt 2`$, $`J(F^{(k)}_\lambda)=J(F_\lambda)\times J_p^{k-2}`$ as in Lemma 6, a cycle of the product is repelling if and only if all its components are, and the components $`u`$ do not depend on $`\lambda`$. So the family is weakly stable for all $`k`$.

**The fibre over $`z_1`$.** Let $`\mathcal J=J\cap K_{z_1}`$. $`F(\mathcal J)=\mathcal J`$. For $`\zeta`$ with $`p^n(\zeta)=z_1`$ let $`\mathcal J_\zeta=J\cap K_\zeta`$. This is the set of $`x\in\mathcal T_\zeta`$ with $`F^j(x)\in\mathcal T_{p^j(\zeta)}`$ for $`j\le n`$ and $`F^n(x)\in\mathcal J`$.

**Lemma 21.** (a) $`\mathcal J`$ is compact and connected and has more than one point. (b) $`w(\mathcal J)\subset\mathbb C`$ has empty interior. (c) If $`p^n(\zeta)=z_1`$, then $`\mathcal J_\zeta`$ is connected and contains $`(\zeta,0)`$.

*Proof.* Let $`S=\{(z_1,w):|w|=2.2\}\subset\Omega_{z_1}`$. For $`p^n(\zeta)=z_1`$ and $`m\ge0`$ let $`L^\zeta_m`$ be the set of points $`x`$ with $`F^j(x)\in\mathcal T_{p^j(\zeta)}`$ for $`0\le j\le n+m`$ and $`F^{n+m}(x)\in S`$. By Lemma 13 this is the full preimage of $`S`$ along $`\zeta`$. $`L_m:=L_m^{z_1}`$.
*Step 1: $`L^\zeta_m`$ is a closed curve that generates $`\pi_1(\Omega_\zeta)\cong\mathbb Z`$.* $`\Omega_\zeta`$ is homotopy equivalent to the annulus $`\{|w|\lt \frac52\}\setminus\overline{D_{2/5}}`$ by $`w`$. For $`S`$ the claim is clear. It is enough to show: the preimage under $`F:\Omega'_\zeta\to\Omega_{p(\zeta)}`$ of a closed curve that generates $`\pi_1(\Omega_{p(\zeta)})`$ is one closed curve that generates $`\pi_1(\Omega_\zeta)`$. By homotopy lifting it is enough to check this for the generator $`(p(\zeta),2.2e^{i\theta})`$. The
$`w`$-coordinates of its preimages are the two roots of $`w^2+A(h(w))w=2.2e^{i\theta}`$ in $`|w|\lt \frac52`$ (proof of Lemma 13). Replace $`A(h(w))`$ by $`1+t(A(h(w))-1)`$, $`t\in[0,1]`$. For all $`t`$ the roots are simple and outside $`\overline{D_{2/5}}`$: on $`|w+\frac12|\le1.2`$ we have $`|w^2+w|=|(w+\frac12)^2-\frac14|\le1.69`$ and $`|A(h)-1||w|\le0.002`$, so the roots satisfy $`|w+\frac12|\gt 1.2`$, where
the derivative $`2w+1+O(0.01)`$ does not vanish, and $`\overline{D_{2/5}}\subset\{|w+\frac12|\le0.5\}`$. At $`t=0`$ the roots are $`-\frac12\pm\sqrt{\frac14+2.2e^{i\theta}}`$. As $`\theta`$ runs through $`[0,2\pi]`$ they are exchanged, because $`\frac14+2.2e^{i\theta}`$ winds once around $`0`$. So the preimage is one closed curve. At $`t=0`$ it is a simple closed curve around the disc $`|w+\frac12|\leq1.2`$, so a generator.
*Step 2: strong contraction.* Claim: for every $`r\gt 0`$ and $`C`$ there is $`m_0`$ such that $`\prod_{j\lt m}\kappa(F^j(x))\ge C`$ for $`m\geq m_0`$ and all $`x`$ with $`F^j(x)\in\Omega_{z_1}`$, $`0\le j\le m`$, $`|w(x)|\ge r`$. Let $`w_j=w(F^j(x))`$. If $`w\notin D_{2/5}`$ then $`\mathrm{Re}w\ge-\frac54|w|^2`$ and $`|b+w|^2\ge b^2-\frac52b|w|^2+|w|^2\geq b^2-1.6|w|^2`$. So there are $`r^*\in(0,r)`$ and $`b'\gt 1`$ with $`|w_{j+1}|\ge b'|w_j|`$ whenever $`|w_j|\le r^*`$. Suppose that the product is less than $`C`$. All factors are $`\ge1`$, so each one is less than $`C`$.
By Lemma 19, $`|w_{j+1}|\ge r_1:=\min(r^*,c_{r^*}/C)`$ whenever $`|w_j|\ge r^*`$. So after each visit to $`\{|w|\ge r^*\}`$ the next visit comes within $`T`$ steps, where $`T`$ depends only on $`r_1,b',r^*`$. So there are at least $`m/T-1`$ indices $`j\lt m`$ with $`|w_j|\ge r^*`$, and the product is at least $`(1+0.013r^{*2})^{m/T-1}`$. For large $`m`$ this exceeds $`C`$, a contradiction.
*Step 3: $`L_m\to\mathcal J`$ in the Hausdorff metric.* First let $`x_m\in L_m`$ and let $`x`$ be a limit point. If $`w(x)=0`$, then $`x=(z_1,0)\in\mathcal J`$. Otherwise $`|w(x_m)|\ge r`$ along a subsequence for some $`r\gt 0`$. Fix $`x'\in\mathcal J`$ with $`w(x')\ne0`$. Join $`F^m(x_m)\in S`$ to $`x'`$ by a path in $`\Omega_{z_1}`$ of length at most $`\Lambda`$ (independent of $`m`$), and lift it to a path that starts at $`x_m`$. $`|w|\ge re^{-\Lambda}`$ on the lift. By Step 2 its length tends to $`0`$. Its endpoint is in $`\mathcal J`$. So $`x\in\mathcal J`$.
Second, we show that each $`y\in\mathcal J`$ is a limit of points $`x_m\in L_m`$. The curve $`w(L_i)`$ winds around $`D_{2/5}`$. So it contains a point on the negative real axis with $`0.8\leq|w|\le2.5`$. So for each $`r\gt 0`$ there is $`\Lambda_r`$ such that each point $`x'\in\Omega_{z_1}`$, $`|w(x')|\ge r`$, $`|w(x')|\le2.2`$, can be joined to a point of $`L_i`$ in $`\Omega_{z_1}`$ by a path of length at most $`\Lambda_r`$, for all $`i\ge0`$ (we may take $`r\lt 0.1`$, the plane region $`\{r\le|w|\lt \frac52,\ |w+\frac25|\gt \frac25\}`$ is connected and bounded by finitely many circular arcs, so any two of its points are joined in it by a path of bounded Euclidean length, over each $`w`$ the tube is a disc, and for $`|w|\ge r`$ the norm $`\|\cdot\|`$ is bounded by a constant times the Euclidean norm). (i) Let $`w(F^j(y))\ne0`$ for all $`j`$.
By the growth near $`0`$ in Step 2 there are infinitely many $`j`$ with $`|w(F^j(y))|\ge r^*`$. For $`m\geq1`$ let $`j(m)`$ be the largest such $`j\le m`$. Then $`j(m)\to\infty`$. Join $`F^{j(m)}(y)`$ to a point of $`L_{m-j(m)}`$ by a path of length at most $`\Lambda_{r^*}`$, and lift it by $`F^{j(m)}`$ to a path that starts at $`y`$. It ends in $`L_m`$. Its points satisfy $`|w|\ge|w(y)|e^{-\Lambda_{r^*}}`$, so its length tends to $`0`$ by Step 2. (ii) Let $`y=(z_1,0)`$. With $`c_0,c_m`$ as in the proof of Lemma 20 join $`c_0`$ to a point of $`L_i`$ by a path of
length at most $`\Lambda`$ for all $`i`$, and lift by $`F^m`$ to a path that starts at $`c_m`$. It ends in $`L_{i+m}`$, at a point with $`|w|\le e^\Lambda|w(c_m)|`$. So the distance from $`(z_1,0)`$ to $`L_m`$ tends to $`0`$ (take $`i=0`$). (iii) Let $`F^j(y)=(z_1,0)`$. $`F^j`$ is an open map, so points of $`L_m`$ near $`(z_1,0)`$ have preimages near $`y`$. They are in the tubes by Lemma 13(a), so they are in $`L_{m+j}`$.
*Step 4.* A Hausdorff limit of connected compact sets is connected. $`\mathcal J`$ contains $`(z_1,0)`$ and a point with $`w\neq0`$. This gives (a). For (c) note that $`L^\zeta_m`$ is the full preimage of $`L_m`$ along $`\zeta`$ under $`F^n`$, and that $`F^n`$ is open and finite. So $`L^\zeta_m\to\mathcal J_\zeta`$, and $`\mathcal J_\zeta`$ is connected. $`(\zeta,0)\in J`$ by Lemma 20.
(b) Suppose that $`w(\mathcal J)`$ contains a neighbourhood of $`w(y)`$, $`y\in\mathcal J`$. By Step 3 there are $`x_m\in L_m`$, $`x_m\to y`$. For large $`m`$ there is $`x'_m\in\mathcal J`$ with $`w(x'_m)=w(x_m)`$. Let $`\Delta z_j,\Delta w_j`$ be the differences of the coordinates of $`F^j(x_m)`$ and $`F^j(x'_m)`$, $`j\le m`$. All these points are in $`\mathcal T_{z_1}`$. By the formulas in the proof of Lemma 12(c) (with $`|z+z'|\ge1.39`$ by the proof of Lemma 13 for $`j\lt m`$)
$`|\Delta z_{j+1}|\ge97.3|\Delta z_j|-0.005|\Delta w_j|`$ and $`|\Delta w_{j+1}|\le6.01|\Delta w_j|+0.0025|\Delta z_j|`$. $`\Delta w_0=0`$. By induction $`|\Delta w_j|\le0.001|\Delta z_j|`$: the right side of the second inequality is then at most $`0.0086|\Delta z_j|\le0.0001|\Delta z_{j+1}|`$. So $`|\Delta w_m|\le0.001|\Delta z_m|\le0.001`$. But $`|w(F^m(x_m))|=2.2`$ and $`|w(F^m(x'_m))|\le2.001`$, a contradiction. $`\square`$

## 15. Coordinates at the saddle connection

**The fibre over $`z_0`$.** Let $`x\in K_{z_0}`$ with $`w_j=w(F^j(x))\to0`$. Put $`\psi(x)=\lim_j a^{-j}w_j`$. Since $`w_{j+1}=w_j(a+w_j+\epsilon_j)`$ and $`w_j\to0`$ geometrically, $`\psi(x)=w_0\prod_j(1+(w_j+\epsilon_j)/a)`$ converges, $`\psi(F(x))=a\psi(x)`$, and $`\psi(x)=0`$ only if some $`w_j=0`$ (for small $`w_0`$ the product is not $`0`$).

**Lemma 22.** There is $`r_0\gt 0`$ such that all $`x\in K_{z_0}`$ with $`|w(x)|\le r_0`$ have $`w_j\to0`$, and $`\psi`$ is injective on this set, with $`|\psi(x)-\psi(x')|\ge\frac12|w(x)-w(x')|`$.

*Proof.* If $`r_0\lt 10^{-4}`$ and $`|w|\le r_0`$, then $`|a+w+\epsilon|\le0.9995`$. For $`x,x'`$ in the set with orbits $`w_j,w'_j`$ Lemma 12(c) gives $`w_{j+1}-w'_{j+1}=(w_j-w'_j)(a+O(|w_j|+|w'_j|))`$, because $`w(z-z_0)-w'(z'-z_0)=(w-w')(z-z_0)+w'(z-z')`$. The sums $`\sum_j(|w_j|+|w'_j|)`$ are at most $`C r_0`$. So $`a^{-j}(w_j-w'_j)=(w_0-w'_0)(1+\theta_j)`$ with $`|\theta_j|\le\frac12`$ for small $`r_0`$. $`\square`$

**Lemma 23 (passage).** Let $`\zeta'_n\in J_p`$, $`\zeta'_0=z_1`$, $`p(\zeta'_{n+1})=\zeta'_n`$, $`\zeta'_n\to z_0`$, $`\Pi_n=\prod_{i=1}^nA(\zeta'_i)`$. Then $`\Pi_n/a^n\to C'\in(0,\infty)`$, where $`C'`$ depends only on the sequence. Let $`n_i\to\infty`$, $`X_i\in K_{\zeta'_{n_i}}`$, $`X_i\to X\in K_{z_0}`$, and let $`w(F^j(X))\to0`$. Then $`w(F^{n_i}(X_i))/\Pi_{n_i}\to\psi(X)`$.

*Proof.* The first claim is as in Lemma 7. For the second write $`w(F^{n_i}(X_i))/\Pi_{n_i}=w(X_i)\prod_{m\lt n_i}(1+(w_m+\epsilon_m)/A(\zeta'_{n_i-m}))`$ with $`w_m=w(F^m(X_i))`$. For $`m`$ fixed the factors converge to those of $`X`$. There are $`m_1`$, $`n_1`$ and $`\theta\lt 1`$ such that $`|w_{m_1}|`$ is small for all large $`i`$, and $`|w_{m+1}|\le\theta|w_m|`$ for $`m_1\le m\le n_i-n_1`$. In the last $`n_1`$ steps $`|w_m|`$ grows at most by a bounded factor. So the factors are $`1+O(\theta^m)`$ uniformly in $`i`$, and dominated convergence for products applies. $`\square`$

**The fibre over $`z_1`$.** *Slow coordinates.* Let $`G`$ be holomorphic near a fixed point $`y\in\mathbb C^2`$, with eigenvalues $`1\lt |\mu_s|\lt |\mu_f|`$ of $`DG_y`$. There is a holomorphic function $`\chi`$ near $`y`$ with $`\chi(y)=0`$, $`\chi\circ G=\mu_s\chi`$, $`d\chi_y\ne0`$, and $`\ker d\chi_y`$ is the eigenspace of $`\mu_f`$. Indeed let $`l`$ be a linear functional with $`l\circ DG_y=\mu_sl`$, and put $`\chi(x)=\lim_m\mu_s^ml(G^{-m}(x)-y)`$ with the local inverse.
Here $`l(G^{-1}(x)-y)=\mu_s^{-1}l(x-y)+O(|x-y|^2)`$ and $`|G^{-m}(x)-y|\le C\nu^{-m}`$ for each $`\nu\lt |\mu_s|`$, so the differences of consecutive terms are $`O(|\mu_s|^m\nu^{-2m})`$, which is summable if $`\nu^2\gt |\mu_s|`$. The convergence is uniform, and $`d\chi_y=l`$.

Let $`T`$ be this function for $`F`$ at $`(z_1,0)`$, where $`DF=\mathrm{diag}(100,b)`$, normalised by $`dT(v)=v_w`$. So $`T\circ F=bT`$. By Lemma 12(c), $`|z-z_1|\le0.001|w|^2`$ on $`K_{z_1}`$, so $`T(x)=w(x)(1+O(|w(x)|))`$ on $`\mathcal J`$ near $`(z_1,0)`$. And $`T`$ is injective on $`\mathcal J\cap\{|w|\lt r_3\}`$ for small $`r_3`$, with $`T(x)-T(x')=(w(x)-w(x'))(1+O(r_3))`$, again by Lemma 12(c).
Let $`G`$ be the local inverse of $`F`$ at $`(z_1,0)`$. For small $`r_3`$, $`\mathcal J_{loc}=\mathcal J\cap\{|w|\lt r_3\}`$ satisfies $`G(\mathcal J_{loc})\subset\mathcal J_{loc}`$, because $`|b+w+\epsilon|\gt 1`$ for small $`w\notin D_{2/5}`$ (Step 2 above). Put

```math
E=\bigcup_{m\ge0}b^mT(\mathcal J_{loc}),\qquad\ell:E\to\mathcal J,\quad\ell(t)=F^m\big((T|\mathcal J_{loc})^{-1}(b^{-m}t)\big)\ \ (m\text{ large}).
```

The value does not depend on $`m`$. $`bE=E`$, $`\ell(bt)=F(\ell(t))`$. By Lemma 20(c), $`\ell`$ is onto. $`\ell`$ is continuous: for bounded $`t`$ one $`m`$ can be used.

**Lemma 24.** Let $`\zeta_n\in J_p`$ be the backward orbit of $`z_1=\zeta_0`$ with $`\zeta_n\lt 0`$ for $`n\ge1`$. So $`\zeta_n\to z_0`$. Let $`C`$ be the constant $`C'`$ of Lemma 23 for this sequence. There is $`\tau\gt 0`$ such that: let $`s\gt 0`$, $`n_i,m_i\to\infty`$, $`a^{n_i}b^{m_i}\to s`$, $`t\in E`$, $`0\lt |t|\lt \tau s`$. Put $`v_i=\ell(b^{-m_i}t)`$. Then there are $`X_i\in\mathcal J_{\zeta_{n_i}}`$ with $`F^{n_i}(X_i)=v_i`$ and $`X_i\to X\in J\cap K_{z_0}`$, where $`X`$ is the unique point of $`K_{z_0}`$ with $`|w(X)|\le r_0`$ and $`\psi(X)=t/(Cs)`$. No iterate of $`X`$ has $`w=0`$.

*Proof.* $`w(v_i)=b^{-m_i}t(1+o(1))`$. Let $`\beta_l=\prod_{i=1}^lA(\zeta_i)`$. By Lemma 23 there is $`C_5`$ with $`\beta_n/\beta_l\le C_5`$ for all $`l\le n`$ and $`|w(v_i)|/\beta_{n_i}\to|t|/(Cs)`$. Start with $`v_i`$ and take $`n_i`$ times the preimage along $`\zeta`$ whose $`w`$-coordinate is the smaller one. If $`|w'|\le10^{-2}`$, then of the two preimages exactly one satisfies $`|w|\le2|w'|`$. Indeed $`|w||s+w+\epsilon|=|w'|`$ forces $`|w|\le0.03`$ or $`|w+s|\le0.03`$, in the first case $`|w|\le1.1|w'|`$, and by Rouché's theorem on $`|w|=\frac12`$ as in Lemma 13 there is one root of each kind. Let $`w^{(l)}`$ be the $`w`$-coordinate after $`l`$ steps back. As long as $`|w^{(1)}|,\dots,|w^{(l)}|\le r_0`$
we have $`w^{(l)}=w(v_i)\beta_l^{-1}\prod_{j\le l}(1+O(|w^{(j)}|))`$. For $`j\ge j_0`$, $`A(\zeta_j)\le(1+a)/2`$ and so $`|w^{(j)}|\ge\theta^{-1}|w^{(j-1)}|`$ with $`\theta\lt 1`$ if $`r_0`$ is small. So $`\sum_{j\le l}|w^{(j)}|\le C_6\max_{j\leq l}|w^{(j)}|\leq C_6r_0`$. We may take $`r_0`$ so small that the product is in modulus between $`\frac12`$ and $`2`$. Then $`|w^{(l)}|\le2C_5|w(v_i)|/\beta_{n_i}\le4C_5|t|/(Cs)`$ for large $`i`$. If $`\tau`$ is small, this is less than $`r_0/2`$, and the next preimage has $`|w|\le r_0`$. So by induction
all $`n_i`$ steps are possible with $`|w^{(l)}|\le r_0/2`$. Let $`X_i`$ be the last point. It is in $`J`$, since $`v_i\in J`$ and $`J`$ is completely invariant. Each limit point $`X`$ of $`(X_i)`$ is in $`J\cap K_{z_0}`$, $`|w(X)|\le r_0/2`$, and by Lemma 23 $`\psi(X)=\lim w(v_i)/\beta_{n_i}=t/(Cs)`$. By Lemma 22 this determines $`X`$. So $`X_i\to X`$. $`\psi(X)\neq0`$ gives the last claim. $`\square`$

## 16. What a conjugacy must do

Let $`X=J_p^{k-1}`$, $`\hat p`$ as in Section 5, and $`J^{(k)}_\lambda=J(F_\lambda^{(k)})=J(F_\lambda)\times J_p^{k-2}`$. Let $`\hat\pi:J_\lambda^{(k)}\to X`$, $`\hat\pi(x,u)=(\pi(x),u)`$. This is continuous, and $`\hat\pi F=\hat p\hat\pi`$. Let $`\lambda_0,\lambda\in M`$ and let $`H:J^{(k)}_{\lambda_0}\to J^{(k)}_\lambda`$ be a conjugacy. Objects for $`\lambda`$ carry a prime. We write $`[\zeta,u]_0`$ for the point $`((\zeta,0),u)`$.

**Lemma 25.** There is a homeomorphism $`\eta:X\to X`$, $`\eta\hat p=\hat p\eta`$, with $`H([\xi]_0)=[\eta(\xi)]_0`$. For $`u`$ fixed, $`\eta(z_0,u)=(z_0,u')`$ and $`\eta(z_1,u)=(z_1,u'')`$ with fixed $`u',u''`$. If $`p^n(\zeta)=z_1`$ and $`u \in J_p^{k-2}`$, then $`H(\mathcal J_\zeta\times\{u\})\subset\hat\pi'^{-1}(\eta(\zeta,u))`$. $`H`$ maps $`\mathcal J\times\{u\}`$ onto $`\mathcal J'\times\{u''\}`$ if $`u`$ is fixed.

*Proof.* This is the proof of Lemma 9. The fixed points in $`J^{(k)}`$ are of three types. The points $`[z_0,u]_0`$ are saddles, and there is $`y\in J^{(k)}`$ whose orbit tends to $`[z_0,u]_0`$ without hitting it, namely $`y=(X,u)`$ with $`X`$ from Lemma 24. The points $`[z_1,u]_0`$ are repelling. The other fixed points in $`J^{(k)}`$ are repelling by Lemmas 17 and 18(b). So $`H`$ preserves the set $`\Sigma`$ of the points $`[z_0,u]_0`$, $`u`$ fixed. The set of points of $`J^{(k)}`$ with a backward orbit in $`J^{(k)}`$ that tends to a given $`\sigma\in\Sigma`$ is
$`\{[\xi]_0:\xi\in X\}`$: near $`\sigma`$ we have $`|w(F(x))|\le\theta|w(x)|`$ for $`x\in K_\lambda`$ with $`\theta\lt 1`$, so $`w=0`$ on the end of such a backward orbit, hence on all of it. Conversely use Lemma 20(a) and backward orbits in $`X`$. So $`H`$ preserves $`\{[\xi]_0\}`$ and defines $`\eta`$. $`\eta(z_1,u)`$ is a fixed point whose first component is not $`z_0`$. $`p`$ has only the fixed points $`z_0,z_1`$. So the first component is $`z_1`$.
$`\mathcal J_\zeta\times\{u\}`$ is connected and contains $`[\zeta,u]_0`$ (Lemma 21). $`X`$ is totally disconnected. So $`\hat\pi'\circ H`$ is constant on it. The last statement follows by applying the same to $`H^{-1}`$. $`\square`$

Fix a fixed $`u`$ and let $`H_0:\mathcal J\to\mathcal J'`$ be the homeomorphism defined by $`H`$ on $`\mathcal J\times\{u\}`$. $`H_0F=F'H_0`$, $`H_0(z_1,0)=(z_1,0)`$. As in Section 7 there is a homeomorphism $`\hat H:E\to E'`$ with $`\ell'\circ\hat H=H_0\circ\ell`$, $`\hat H(bt)=b\hat H(t)`$, given by $`\hat H(t)=b^mT'(H_0((T|\mathcal J_{loc})^{-1}(b^{-m}t)))`$ for large $`m`$ ($`E`$ and $`E'`$ carry the topology of $`\mathbb C`$, and on bounded sets one $`m`$ can be used).

**Lemma 26 (radial homogeneity).** If $`\rho\gt 0`$ and $`t,\rho t\in E`$, then $`\hat H(\rho t)=\rho\hat H(t)`$.

*Proof.* Let $`s\gt 0`$, $`t\in E`$, $`0\lt |t|\lt \tau s`$, and $`n_i,m_i,v_i,X_i,X`$ as in Lemma 24. Such $`n_i,m_i`$ exist for each $`s`$, as $`\log a/\log b`$ is irrational and $`\log a\lt 0\lt \log b`$. Write $`\eta(\zeta_n,u)=(\zeta'_n,u'_n)`$. By Lemma 25, $`\zeta'_0=z_1`$, $`p(\zeta'_{n+1})=\zeta'_n`$, $`\zeta'_n\to z_0`$. Let $`C'`$ be the constant of Lemma 23 for $`(\zeta'_n)`$. $`H(X_i,u)`$ is a point $`(X'_i,u'_{n_i})`$ with $`\pi'(X'_i)=\zeta'_{n_i}`$, and it tends to $`H(X,u)=(X',u')`$ with $`\pi'(X')=z_0`$. The orbit of $`(X,u)`$ tends to
$`[z_0,u]_0`$ and does not hit it, so $`w(F'^j(X'))\to0`$ and $`w(F'^j(X'))\ne0`$ for all $`j`$, and $`\psi'(X')\neq0`$. $`X'`$ depends only on $`X`$, so only on $`t/(Cs)`$. By Lemma 23, $`w(F'^{n_i}(X'_i))=a^{n_i}(C'\psi'(X')+o(1))`$. On the other hand $`F'^{n_i}(X'_i)=H_0(v_i)=\ell'(b^{-m_i}\hat H(t))`$, whose $`w`$-coordinate is $`b^{-m_i}(\hat H(t)+o(1))`$. So $`\hat H(t)=C's\,\psi'(X')`$. For given $`t,\rho t\in E`$, $`t\ne0`$, choose $`s`$ with $`|t|\lt \tau s`$ and use this for $`(t,s)`$ and $`(\rho t,\rho s)`$.
The quotient $`t/(Cs)`$ is the same. So $`\hat H(\rho t)=\rho\hat H(t)`$. $`\square`$

## 17. The 2-cycle over $`z_1`$

**Lemma 27.** For each $`\lambda\in M`$ there is exactly one cycle of exact period $`2`$ in $`\mathcal J_\lambda`$. It is repelling. Its slow multiplier $`\mu(\lambda)`$ (the eigenvalue $`\mu_s`$ of $`DF^2`$) is a holomorphic function on $`M`$ without zeros, and $`\mu'(0)\ne0`$.

*Proof.* A cycle in $`\mathcal J_\lambda`$ with $`w\ne0`$ is repelling by Lemmas 17 and 18(b), and $`(z_1,0)`$ is a fixed point. By the covering property in Proposition 3 the number of repelling points over $`z_1`$ with $`F^2(x)=x`$ does not depend on $`\lambda`$, and the same for $`F(x)=x`$. For $`\lambda=0`$, $`K_{z_1}\subset\{z=z_1\}`$ by Lemma 12(c), and $`F(z_1,w)=(z_1,bw+w^2)`$. The fixed points are $`0`$ and $`1-b\in D_{2/5}`$. The points of period $`2`$ are the two roots $`w_1,w_2`$ of
$`w^2+(1+b)w+(1+b)=0`$, which are not real, with multiplier $`(b+2w_1)(b+2w_2)=b^2-2b(1+b)+4(1+b)=4+2b-b^2\approx5`$. So for each $`\lambda`$ there is one repelling cycle of period $`2`$ over $`z_1`$. By Lemma 20(b) it is in $`J`$. $`\mu_s`$ and $`\mu_f`$ have different moduli, so $`\mu`$ is holomorphic.
*Derivative at $`\lambda=0`$.* Let $`y_i(\lambda)=(z_1+\lambda\tau_i+\dots,w_i+\lambda\delta_i+\dots)`$, $`i=1,2`$ modulo $`2`$, be the cycle, and let $`(\lambda n_i+\dots,1)`$ span the slow direction at $`y_i`$. Put $`\Pi=p'(z_1)=100`$, $`\beta=1/1000`$, $`\sigma_i=b+2w_i`$. Comparing the terms of first order in $`F(y_i)=y_{i+1}`$ and in $`DF(\lambda n_i,1)\parallel(\lambda n_{i+1},1)`$ gives the linear equations

```math
\tau_{i+1}=\Pi\tau_i+w_i^2,\quad \delta_{i+1}=\sigma_i\delta_i+\beta\tau_iw_i,\quad \sigma_in_{i+1}=\Pi n_i+2w_i .
```

The multiplier is $`\prod_i(A(z(y_i))+2w(y_i)+\beta w(y_i)\lambda n_i+\dots)`$. So

```math
\mu'(0)=\sigma_2\big(2\delta_1+\beta\tau_1+\beta w_1n_1\big)+\sigma_1\big(2\delta_2+\beta\tau_2+\beta w_2n_2\big).
```

The three systems have the determinants $`1-\Pi^2`$, $`1-\sigma_1\sigma_2`$ and $`\Pi^2-\sigma_1\sigma_2`$ up to sign. All are different from $`0`$. The solution, simplified with $`w_1+w_2=-(1+b)`$, $`w_1w_2=1+b`$, is

```math
\mu'(0)=\beta\,\frac{(b-\Pi)(1+b)^2\big(\Pi^2(b-2)+\Pi(b^2-7b+12)+b^2-2b-4\big)}{(\Pi^2-1)(\Pi^2+b^2-2b-4)} .
```

For $`\Pi=100`$, $`b=1401/1400`$ the large bracket is less than $`-9000`$, $`b-\Pi\lt 0`$, and the denominator is positive. So $`\mu'(0)\gt 0`$ (its value is between $`3.72\cdot10^{-5}`$ and $`3.73\cdot10^{-5}`$). The simplification is checked by exact algebra in `verify.py`. $`\square`$

**The set $`E`$ near a preimage of the cycle.** Fix $`\lambda`$ and let $`y\in\mathcal J`$ be a point of the 2-cycle, $`\mu=\mu(\lambda)`$, and $`\chi`$ the slow coordinate of $`F^2`$ at $`y`$. Let $`e_s`$ be the eigenvector of $`\mu`$ with $`d\chi_y(e_s)=1`$. Let $`t_0\in E`$ with $`\ell(t_0)=y`$. Then $`t_0\ne0`$.

**Lemma 28.** (a) $`\chi`$ is injective on $`\mathcal J`$ near $`y`$, and $`x-y=\chi(x)e_s+O(|\chi(x)|^2)`$ for $`x\in\mathcal J`$, $`x\to y`$. (b) There is a holomorphic function $`\Psi`$ near $`y`$ such that $`x\mapsto\Psi(x)`$ is a homeomorphism from a neighbourhood of $`y`$ in $`\mathcal J`$ onto a neighbourhood of $`t_0`$ in $`E`$, with inverse $`\ell`$. There is $`c\neq0`$ with $`\Psi(x)-t_0=c\,\chi(x)+O(|\chi(x)|^2)`$ for $`x\in\mathcal J`$, $`x\to y`$.

*Proof.* (a) By Lemma 12(c) differences $`\Delta`$ of points of $`\mathcal J`$ near $`y`$ satisfy $`|\Delta z|\le0.0021|w(y)||\Delta w|`$. So they lie in the cone $`\mathcal C_y`$. $`\ker d\chi_y`$ is the eigenspace of $`\mu_f`$, which meets $`\mathcal C_y`$ only in $`0`$ (Lemma 17(c)). So $`|d\chi_y(\Delta)|\ge c_1|\Delta|`$, and $`\chi`$ is injective on $`\mathcal J`$ near $`y`$ with $`|\chi(x)-\chi(x')|\ge\frac{c_1}2|x-x'|`$. Let $`l_f`$ be a linear functional with $`l_f\circ DF^2_y=\mu_fl_f`$, and $`G`$ the local inverse of $`F^2`$ at $`y`$, which maps $`\mathcal J`$ near $`y`$ into $`\mathcal J`$. Every $`x\in\mathcal J`$ close to $`y`$ is $`G^m(\hat x)`$ with
$`\hat x\in\mathcal J`$ in a fixed compact set away from $`y`$ in the domain of $`\chi`$. Let $`x_j=G^j(\hat x)`$. $`|x_j-y|`$ is comparable with $`|\chi(x_j)|=|\mu|^{-j}|\chi(\hat x)|`$. $`l_f(x_{j+1}-y)=\mu_f^{-1}l_f(x_j-y)+O(|\mu|^{-2j})`$. Since $`|\mu_f|\ge97^2\gt 6.01^4\ge|\mu|^2`$, this gives $`l_f(x_m-y)=O(|\mu|^{-2m})=O(|\chi(x)|^2)`$. And $`d\chi_y(x-y)=\chi(x)+O(|\chi(x)|^2)`$. As $`l_f`$ and $`d\chi_y`$ are linearly independent, $`l_f(e_s)=0`$ and $`d\chi_y(e_s)=1`$, (a) follows.
(b) Let $`m`$ be such that $`x_0=(T|\mathcal J_{loc})^{-1}(b^{-m}t_0)`$ is defined. $`F^m(x_0)=y`$. $`F^m`$ is a local biholomorphism at $`x_0`$, since critical points in the tubes have $`w\in D_{2/5}`$. Let $`\Psi=b^mT\circ(F^m)^{-1}`$ near $`y`$ with the inverse branch that maps $`y`$ to $`x_0`$. It maps $`\mathcal J`$ near $`y`$ into $`\mathcal J`$ near $`x_0`$. The definitions of $`E`$ and $`\ell`$ give the homeomorphism, since $`T`$ is injective on $`\mathcal J_{loc}`$. By (a), $`\Psi(x)-t_0=d\Psi_y(e_s)\chi(x)+O(|\chi(x)|^2)`$. Let $`c=d\Psi_y(e_s)=b^mdT_{x_0}\big((DF^m_{x_0})^{-1}e_s\big)`$.
By Lemma 16, $`(DF^m_{x_0})^{-1}e_s\in\mathcal C_{x_0}`$. If $`r_3`$ was chosen small, $`dT_{x_0}`$ is close to $`v\mapsto v_w`$ and does not vanish on $`\mathcal C_{x_0}\setminus\{0\}`$. So $`c\ne0`$. $`\square`$

**Lemma 29.** Let $`\arg\mu/(2\pi)`$ be irrational. Then there are $`\epsilon_n\downarrow0`$, $`\epsilon_n\gt 0`$, with $`(1+\epsilon_n)t_0\in E`$.

*Proof.* Scale $`\chi`$ such that Lemma 28 holds on $`\{|\chi|\le|\mu|\}`$ and such that $`\mathcal J\not\subset\{|\chi|\le1\}`$, and put $`L=\{\chi(x):x\in\mathcal J,|\chi(x)|\le1\}`$ (points near $`y`$). $`L`$ is closed, and for $`|q|\le1/|\mu|`$: $`q\in L`$ if and only if $`\mu q\in L`$, because $`\mathcal J`$ is invariant under $`F^2`$ and its local inverse. $`L`$ has empty interior: $`w\circ\chi^{-1}`$ is injective and continuous on $`L`$, so if $`L`$ contained a disc, then by invariance of domain $`w(\mathcal J)`$ would contain an open set, against Lemma 21(b).
Let $`\Theta(q)=\Psi(\chi^{-1}(q))-t_0=cq+O(|q|^2)`$ for $`q\in L`$. Suppose the lemma is false. Then for some $`\rho_0\gt 0`$ no point $`\rho t_0/|t_0|`$, $`0\lt \rho\le\rho_0`$, is in $`\Theta(L)`$. For $`q\in L`$ put $`\Theta_n(q)=\mu^nc^{-1}\Theta(\mu^{-n}q)`$. Then $`|\Theta_n(q)-q|\le C|\mu|^{-n}`$, and for large $`n`$ the set $`\Theta_n(L)`$ does not meet the segment $`\{\rho e^{i\phi_n}:0\lt \rho\le2\}`$, $`\phi_n=\arg t_0-\arg c+n\arg\mu`$.
Let $`\Gamma`$ be the component of $`L`$ that contains $`0`$. As in Lemma 11, by boundary bumping in the continuum $`\mathcal J`$ (Lemma 21(a)), there is $`q_1\in\Gamma`$ with $`|q_1|=1`$. Let $`0\lt r\lt 1`$ and let $`\Gamma_r`$ be the component of $`\Gamma\cap\{|q|\ge r\}`$ that contains $`q_1`$. By boundary bumping it contains a point with $`|q|=r`$. Let $`\vartheta=\arg q_1`$ and $`0\lt \epsilon\lt \pi/16`$. The $`\phi_n`$ are dense modulo $`2\pi`$. So there are arbitrarily large $`n,n'`$ with $`\phi_n\in(\vartheta+\epsilon,\vartheta+2\epsilon)`$ and
$`\phi_{n'}\in(\vartheta-2\epsilon,\vartheta-\epsilon)`$ modulo $`2\pi`$. Take them so large that for $`q\in\Gamma_r`$ the arguments of $`\Theta_n(q)`$ and $`\Theta_{n'}(q)`$ differ from $`\arg q`$ by less than $`\epsilon/2`$ and $`|\Theta_n(q)|,|\Theta_{n'}(q)|\le2`$. Let $`\Gamma^*`$ be the set of $`q\in\Gamma_r`$ with $`|\arg q-\vartheta|\lt 3\epsilon`$, $`\arg\Theta_n(q)\lt \phi_n`$, $`\arg\Theta_{n'}(q)\gt \phi_{n'}`$ (arguments taken near $`\vartheta`$). It is open in $`\Gamma_r`$ and contains $`q_1`$. It is closed in $`\Gamma_r`$: on $`\Gamma^*`$ we have $`|\arg q-\vartheta|\lt 2.5\epsilon`$.
So for a limit $`q\in\Gamma_r`$ of points of $`\Gamma^*`$, $`|\arg q-\vartheta|\le2.5\epsilon`$, $`\arg\Theta_n(q)\le\phi_n`$, $`\arg\Theta_{n'}(q)\ge\phi_{n'}`$, and equality is impossible as $`\Theta_n(L)`$ and $`\Theta_{n'}(L)`$ avoid the segments. So $`\Gamma^*=\Gamma_r`$, and $`\Gamma_r`$ lies in the sector $`|\arg q-\vartheta|\lt 3\epsilon`$. This holds for all small $`\epsilon`$. So $`\Gamma_r\subset[r,1]q_1`$, and as it is connected and reaches $`|q|=r`$, $`\Gamma_r=[r,1]q_1`$. With $`r\to0`$, $`[0,1]q_1\subset L`$. By the invariance of $`L`$ the unit segments in the directions
$`\vartheta+n\arg\mu`$, $`n\ge0`$, are in $`L`$. They are dense in the unit disc and $`L`$ is closed. So $`L`$ is the unit disc, a contradiction. $`\square`$

## 18. End of the proof of Theorem 3

Let $`B`$ be the set of $`\lambda_0\in M`$ with $`\arg\mu(\lambda_0)/(2\pi)`$ rational. It has measure zero, as in the proof of Theorem 1, since $`\mu`$ is holomorphic, without zeros and not constant. Let $`\lambda_0\in M\setminus B`$ and let $`H`$ be a conjugacy from $`F^{(k)}_{\lambda_0}`$ to $`F^{(k)}_\lambda`$ on the small Julia sets. We use Section 16. Let $`y`$ be a point of the 2-cycle in $`\mathcal J_{\lambda_0}`$. $`y'=H_0(y)`$ is a point of exact period $`2`$ in $`\mathcal J_\lambda`$. By Lemma 27 it is a point of the unique 2-cycle, with slow multiplier $`\mu'=\mu(\lambda)`$. Put $`\mu=\mu(\lambda_0)`$. Let $`\ell(t_0)=y`$, $`t'_0=\hat H(t_0)`$. So $`\ell'(t'_0)=y'`$ and $`t_0'\ne0`$.
Take $`\epsilon_n`$ from Lemma 29 and $`y_n=\ell((1+\epsilon_n)t_0)`$. By Lemma 26, $`y'_n:=H_0(y_n)=\ell'(\hat H((1+\epsilon_n)t_0))=\ell'((1+\epsilon_n)t'_0)`$. By Lemma 28(b) for $`\lambda_0`$ and for $`\lambda`$, $`|\chi(y_n)|`$ and $`|\chi'(y'_n)|`$ are both comparable with $`\epsilon_n`$, where $`\chi'`$ is the slow coordinate at $`y'`$.
Choose a small neighbourhood $`U`$ of $`y`$ in $`\mathcal J_{\lambda_0}`$ such that $`\chi`$ is defined and injective on $`U`$ and $`\chi'`$ is defined and injective near $`y'`$ on a neighbourhood that contains $`H_0(U)`$. Let $`N_n`$ be the largest integer with $`F^{2m}(y_n)\in U`$ for $`0\le m\le N_n`$. Then $`N_n\to\infty`$. The points $`F^{2N_n}(y_n)`$ stay away from $`y`$, and so $`H_0(F^{2N_n}(y_n))=F'^{2N_n}(y'_n)`$ stay away from $`y'`$. So $`|\mu|^{N_n}|\chi(y_n)|`$ and $`|\mu'|^{N_n}|\chi'(y'_n)|`$ are bounded and bounded away from $`0`$. Divide.
$`(|\mu|/|\mu'|)^{N_n}`$ is bounded and bounded away from $`0`$. So $`|\mu(\lambda_0)|=|\mu(\lambda)|`$. Since $`\mu`$ is not constant, the set of these $`\lambda`$ has measure zero. $`\square`$

**Conclusion.** Theorems 1 and 3 together: for every $`k\ge2`$ and every $`d\ge2`$ there is a weakly stable family of degree $`d`$ endomorphisms of $`\mathbb P^k`$, over a disc $`M`$, such that almost every $`\lambda_0\in M`$ has no neighbourhood on which the maps are conjugate to $`F_{\lambda_0}`$ on the small Julia sets.
