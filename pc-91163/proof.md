# The slope threshold of a bent Coulomb chain is $`(\sqrt3-1)/\sqrt2`$

## 0. Statement

Sites $`P_0,\dots,P_{M-1}`$ lie in the plane with strictly increasing $`x`$-coordinates. The largest absolute bond slope is $`s(P)`$. The pair weights are $`w_{ij}=1/|P_i-P_j|`$. The Hamiltonian is

```math
H=-\sum_i t_i(c_i^\dagger c_{i+1}+c_{i+1}^\dagger c_i)+\sum_i v_in_i+\sum_{i\lt j}w_{ij}n_in_j ,\qquad t_i\gt 0,\ v_i\in\mathbb R,
```

for spinless fermions. $`E_k`$ is the lowest energy with $`k`$ particles, $`E_0=0`$, and $`\Delta_k=E_{k-1}+E_{k+1}-2E_k`$ for $`1\le k\lt M`$. The number $`s_c`$ is the infimum of $`s(P)`$ over all data with some $`\Delta_k\lt 0`$. Put

```math
s_0=\frac{\sqrt3-1}{\sqrt2}=0.517638\ldots,\qquad s_0=\tan\theta_0,\quad \tan2\theta_0=\sqrt2,\quad \cos2\theta_0=1/\sqrt3 .
```

**Theorem 1.** $`s_c=s_0`$. More precisely:

- (A) If $`s(P)\le s_0`$, then $`\Delta_k\ge 1/|P_{M-1}-P_0|\gt 0`$ for all $`k`$, all $`v_i`$ and all $`t_i\gt 0`$.
- (B) Let $`0\lt \varepsilon\le1/10`$ and let $`N`$ be an integer with $`N+1\ge2\varepsilon^{-4}`$. The chain of Section 2 has $`M=4N+2`$ sites and $`s_0\lt s(P)\lt s_0(1+\varepsilon)`$. With $`v_i=-\frac12\sum_{j\ne i}w_{ij}`$ and any $`t_i\gt 0`$ with $`\sum t_i\le0.0375\,\varepsilon^4`$ it has $`\Delta_{M/2}\le-0.2\,\varepsilon^4\lt 0`$.

Consequently for each $`0\lt \delta\le s_0/10`$ there is a chain with $`s(P)\lt s_0+\delta`$, with at most $`0.58\,\delta^{-4}+2`$ sites, and with $`\Delta_{M/2}\lt 0`$. The infimum is not attained, by (A).

**Theorem 2 (asymptotic, without explicit constants).** Replace the repulsion by $`w_{ij}=|P_i-P_j|^{-\alpha}`$ with a fixed $`\alpha\gt 0`$. Then the threshold is

```math
s_c(\alpha)=\tan\left(\tfrac12\arctan\sqrt{1+\alpha}\right),
```

and $`\Delta_k\ge|P_{M-1}-P_0|^{-\alpha}`$ whenever $`s(P)\le s_c(\alpha)`$.

**What is known and what is new.** Part (A) is the result of X. Zhang and Z. Cui (note *How straight must a Coulomb array be?*, repository DelicateNorman/bent-coulomb-arrays, commit 3cef8f1, Sections 3 to 7). It extends the straight-chain argument of Carvalho Corso (arXiv:2611.40980, Section 2). Section 1 below gives a full proof along their lines, so that the text is complete. The same note proves $`s_c\lt 0.519355`$ with a 110-site array and states in Section 17 as open "whether one can push a strict counterexample down to every slope budget above $`s_0`$". Part (B), the equality $`s_c=s_0`$, and Theorem 2 are new.

**Bond notation.** There are $`M+1`$ bonds $`l=0,\dots,M`$. Bond $`l`$ joins site $`l-1`$ to site $`l`$. Bonds $`0`$ and $`M`$ are the two outer half-lines. For $`0\le l`$, $`l+2\le l'\le M`$ define

```math
a_{ll'}=w_{l,l'-1}-w_{l-1,l'-1}-w_{l,l'}+w_{l-1,l'},\tag{0.1}
```

where a weight is $`0`$ if one of its indices is $`-1`$ or $`M`$. The pair $`(l,l')`$ stands for the interval of sites $`l,\dots,l'-1`$, which has at least two sites. For $`i\lt j`$ the sum of $`a_{ll'}`$ over all intervals containing both $`i`$ and $`j`$ (that is $`l\le i`$, $`l'\ge j+1`$) telescopes to $`w_{ij}`$. Therefore, for any numbers $`z_i`$,

```math
\sum_{i\lt j}w_{ij}z_iz_j=\sum_{l\lt l'}a_{ll'}\sum_{l\le i\lt j\lt l'}z_iz_j .\tag{0.2}
```

**Mixed difference formula.** Let $`f(D)=|D|^{-\alpha}`$. Let a first segment have start $`A`$ and displacement $`a`$, and a second segment start $`C`$ and displacement $`b`$, at positive distance from each other. Then with $`X=A+sa`$, $`Y=C+tb`$, $`D=Y-X`$, $`r=|D|`$, $`e=D/r`$,

```math
f(C-A-a)-f(C-A)-f(C+b-A-a)+f(C+b-A)=\int_0^1\!\!\int_0^1 \frac{\alpha}{r^{\alpha+2}}\big[(\alpha+2)(a\cdot e)(b\cdot e)-a\cdot b\big]\,ds\,dt .\tag{0.3}
```

Indeed the left side is $`-\int\!\!\int\partial_s\partial_tf(Y-X)`$, and $`-\partial_s\partial_tf(Y-X)=a\cdot(\nabla^2f)(D)\,b`$. If $`a`$, $`b`$ make signed angles $`A',B'`$ with $`e`$, the bracket equals $`|a||b|`$ times

```math
(\alpha+2)\cos A'\cos B'-\cos(A'-B')=\cos A'\cos B'\,(\alpha+1-\tan A'\tan B').\tag{0.4}
```

## 1. The lower bound (part A, and the lower half of Theorem 2)

Let $`\alpha\gt 0`$, let $`\theta_\alpha=\frac12\arctan\sqrt{1+\alpha}\lt \pi/4`$ and assume $`s(P)\le\tan\theta_\alpha`$. For $`\alpha=1`$ this is $`s(P)\le s_0`$.

**Lemma 1.1.** All $`a_{ll'}\ge0`$, and $`a_{0M}=w_{0,M-1}\gt 0`$.

*Proof.* Every bond makes an angle at most $`\theta_\alpha`$ in absolute value with the $`x`$-axis. A chord between two points of the path, taken in the direction of increasing $`x`$, is a positive combination of bond directions, so it lies in the same cone. Two vectors in this cone make an angle at most $`2\theta_\alpha\lt \pi/2`$. For $`1\le l`$, $`l'\le M-1`$ use (0.3) for bonds $`l`$ and $`l'`$. They are separated by at least one bond, so by a positive horizontal gap. The angles satisfy $`|A'|,|B'|\le2\theta_\alpha`$, so the cosines are positive and $`\tan A'\tan B'\le\tan^22\theta_\alpha=1+\alpha`$. By (0.4) the integrand is nonnegative. For $`l=0\lt l'\lt M`$ we have $`a_{0l'}=w_{0,l'-1}-w_{0,l'}`$. The chord from $`P_0`$ to $`P_{l'}`$ is the chord from $`P_0`$ to $`P_{l'-1}`$ plus a vector at an acute angle to it, so it is longer and $`a_{0l'}\gt 0`$. The case $`l\gt 0`$, $`l'=M`$ is the mirror image. Finally $`a_{0M}=w_{0,M-1}`$. $`\square`$

For an occupation $`n`$ let $`h_l=\sum_{i\lt l}n_i`$, $`0\le l\le M`$. Heights start at $`h_0=0`$, have steps in $`\{0,1\}`$ and end at the particle number. By (0.2) the diagonal energy is

```math
D(h)=\sum_iv_in_i+\sum_{l\lt l'}a_{ll'}\binom{h_{l'}-h_l}{2}.
```

**Lemma 1.2.** Let $`h`$ have $`k-1`$ and $`q`$ have $`k+1`$ particles. Put $`u=\min(h+1,q)`$ and $`u'=\max(h,q-1)`$ coordinatewise. Both are height vectors with $`k`$ particles, and $`D(h)+D(q)\ge D(u)+D(u')+w_{0,M-1}`$.

*Proof.* If two integer sequences have steps in $`\{0,1\}`$, so do their minimum and their maximum. The end values are $`u_0=\min(1,0)=0`$, $`u_M=k`$, $`u'_0=\max(0,-1)=0`$, $`u'_M=k`$. Since $`u+u'=h+q`$, the terms with $`v_i`$ agree on both sides. At each coordinate, $`(u,u'+1)`$ is the sorted version of $`(h+1,q)`$. For real numbers $`a\le b`$, $`c\le d`$ we have $`(a-c)^2+(b-d)^2\le(a-d)^2+(b-c)^2`$, because the difference of the two sides is $`2(b-a)(d-c)`$. Hence for each $`l\lt l'`$ the pair of counts $`(u_{l'}-u_l,\,u'_{l'}-u'_l)`$ has the same sum as $`(h_{l'}-h_l,\,q_{l'}-q_l)`$ and no larger sum of squares, so no larger sum of $`\binom{\cdot}{2}`$. With $`a_{ll'}\ge0`$ every interval contributes with the right sign. For $`(l,l')=(0,M)`$ the gain is $`\binom{k-1}2+\binom{k+1}2-2\binom k2=1`$, which is worth $`a_{0M}=w_{0,M-1}`$. $`\square`$

**Lemma 1.3 (four functions).** Let $`F,G,H,I\ge0`$ be finitely supported on $`\mathbb Z^r`$ with $`F(x)G(y)\le H(\min(x,y))\,I(\max(x,y))`$ for all $`x,y`$. Then $`\sum F\sum G\le\sum H\sum I`$. (This is the finite form of the four functions theorem that is recalled in Section 5 of the note of Zhang and Cui. The proof below is self-contained.)

*Proof.* All supports lie in a box. Encode a coordinate with $`m+1`$ possible values by $`m`$ bits, the value $`j`$ being $`1^j0^{m-j}`$. This respects minimum and maximum. Extend the functions by zero to all bit strings. The hypothesis stays true, because the set of codes is closed under both operations. So assume the domain is $`\{0,1\}^d`$. Sum over the last bit in all four functions. For fixed remaining bits $`x,y`$ write $`F_i,G_i`$ for the values at $`x,y`$ with last bit $`i`$, and $`H_i,I_i`$ for those at $`\min(x,y),\max(x,y)`$. Then $`F_0G_0\le H_0I_0`$, $`F_1G_1\le H_1I_1`$, and $`a=F_0G_1`$, $`b=F_1G_0`$ are both at most $`P=H_0I_1`$. Also $`ab\le PQ`$ with $`Q=H_1I_0`$. If $`P=0`$ then $`a+b=0`$. If $`P\gt 0`$ then $`(P-a)(P-b)\ge0`$ gives $`a+b\le P+ab/P\le P+Q`$. Adding up, $`(F_0+F_1)(G_0+G_1)\le(H_0+H_1)(I_0+I_1)`$. So the hypothesis survives the summation of one bit, and $`d`$ steps give the claim. $`\square`$

*Proof of (A).* Order the creation operators by site. A hop between neighbouring sites passes no other particle, so in the occupation basis $`H`$ has diagonal $`D(h)`$ and off-diagonal entry $`-t_{l-1}`$ between two height vectors that differ by $`1`$ at the single coordinate $`l`$, $`1\le l\le M-1`$. For $`a\gt 0`$ let, in each particle sector,

```math
K_a(h,g)=e^{-aD(h)}\prod_{l=1}^{M-1}(a\,t_{l-1})^{|h_l-g_l|}.
```

Then $`K_a=1-aH+O(a^2)`$, so for fixed $`\beta\gt 0`$ and $`a=\beta/p`$ we get $`\operatorname{Tr}K_a^p\to Z_k(\beta)=\operatorname{Tr}_ke^{-\beta H}`$ as $`p\to\infty`$. The trace is a sum over cyclic sequences $`h^{(1)},\dots,h^{(p)}`$ of height vectors, with weight $`\Omega_k(h^{(\cdot)})`$ equal to the product of the entries. Let $`p`$ be so large that $`a\,t_i\le1`$ for all $`i`$. Take a sequence $`h^{(\cdot)}`$ with $`k-1`$ and a sequence $`q^{(\cdot)}`$ with $`k+1`$ particles and form $`u^{(\tau)},u'^{(\tau)}`$ in every slice. By Lemma 1.2 the diagonal factors satisfy $`e^{-a\sum(D(h)+D(q))}\le e^{-\beta w_{0,M-1}}e^{-a\sum(D(u)+D(u'))}`$. For $`a\le b`$, $`c\le d`$ also $`|a-c|+|b-d|\le|a-d|+|b-c|`$. (The function $`x\mapsto|x-c|-|x-d|`$ is nondecreasing for $`c\le d`$.) So for each $`l`$ and each time step the sum of the two exponents of $`a\,t_{l-1}\le1`$ does not increase when $`(h+1,q)`$ is sorted. Together

```math
\Omega_{k-1}(h^{(\cdot)})\,\Omega_{k+1}(q^{(\cdot)})\le e^{-\beta w_{0,M-1}}\,\Omega_k(u^{(\cdot)})\,\Omega_k(u'^{(\cdot)}).
```

Apply Lemma 1.3 on $`\mathbb Z^{(M+1)p}`$ with $`F(x)=\Omega_{k-1}(x-1)`$, $`G(y)=\Omega_{k+1}(y)`$, $`H(z)=e^{-\beta w_{0,M-1}}\Omega_k(z)`$, $`I(z)=\Omega_k(z-1)`$, where the weights are $`0`$ outside the admissible sequences. Since $`\min(h+1,q)=u`$ and $`\max(h+1,q)=u'+1`$, the hypothesis is the last display. The result is $`\operatorname{Tr}_{k-1}K_a^p\operatorname{Tr}_{k+1}K_a^p\le e^{-\beta w_{0,M-1}}(\operatorname{Tr}_kK_a^p)^2`$. Let $`p\to\infty`$, take logarithms, divide by $`-\beta`$ and let $`\beta\to\infty`$. This gives $`E_{k-1}+E_{k+1}\ge2E_k+w_{0,M-1}`$. $`\square`$

So $`s_c\ge s_0`$, and no array with $`s(P)\le s_0`$ has a negative gap.

## 2. The chain

Now $`\alpha=1`$ until Section 6. Let $`0\lt \varepsilon\le1/10`$. Let $`p\gt 0`$ be the positive root of

```math
3p^2+4\varepsilon p=1,\qquad p=\frac{\sqrt{3+4\varepsilon^2}-2\varepsilon}{3},\tag{2.1}
```

and $`\theta\in(0,\pi/4)`$ with $`\cos2\theta=p`$. Put

```math
v=(\cos\theta,\sin\theta),\quad u=(\cos\theta,-\sin\theta),\quad v\cdot u=p,\qquad \omega=v+\varepsilon u .
```

The chain has a central bond from $`-v`$ to $`v`$. The right half has the sites

```math
v+j\omega\ (0\le j\le N),\qquad v+j\omega+\varepsilon u\ (0\le j\le N-1),
```

in the order $`v,\ v+\varepsilon u,\ v+\omega,\ v+\omega+\varepsilon u,\dots,v+N\omega`$. The left half is the image under $`P\mapsto-P`$. There are $`M=2(2N+1)=4N+2`$ sites, the $`x`$-coordinates increase, and every bond has slope $`\pm\tan\theta`$. The bonds are named as follows.

- Inactive bonds are parallel to $`v`$: the central bond $`I_0`$ (length $`2`$), $`I_j`$ from $`v+(j-1)\omega+\varepsilon u`$ to $`v+j\omega`$ for $`1\le j\le N`$, and their mirror images $`I_{-j}`$.
- Active bonds are $`R_k`$ from $`v+(k-1)\omega`$ to $`v+(k-1)\omega+\varepsilon u`$ for $`1\le k\le N`$, their mirror images $`L_k`$, and the two outer half-lines $`R_{N+1}`$, $`L_{N+1}`$.

From left to right active and inactive bonds alternate, starting and ending with a half-line. Bonds of the same kind have indices of equal parity, and bonds of different kinds have indices of different parity.

**Lemma 2.1.** $`0.5145\lt p\lt 1/\sqrt3\lt 0.57736`$, $`\ 1+\varepsilon p\le|\omega|`$, $`\ |\omega|^2\le1.1255`$, $`\ |\omega|^5\le1.344`$, and $`s_0\lt \tan\theta\lt s_0(1+\varepsilon)`$.

*Proof.* By (2.1) $`p`$ decreases in $`\varepsilon`$ and $`p\lt 1/\sqrt3`$. At $`\varepsilon=0.1`$ the value $`0.5145`$ gives $`3p^2+4\varepsilon p\lt 1`$, so the root is larger. $`|\omega|^2=1+2\varepsilon p+\varepsilon^2`$ lies between $`(1+\varepsilon p)^2`$ and $`1+0.2\cdot0.57736+0.01\lt 1.1255`$, and $`1.1255^5\lt 1.344^2`$. Next, $`\tan\theta=g(p)`$ with $`g(x)=\sqrt{(1-x)/(1+x)}`$, and $`g(1/\sqrt3)=s_0`$ since $`\cos2\theta_0=1/\sqrt3`$. As $`g`$ decreases, $`\tan\theta\gt s_0`$. Further $`-g'(x)=\big((1+x)^3(1-x)\big)^{-1/2}`$, and $`(1+x)^3(1-x)`$ has derivative $`2(1+x)^2(1-2x)\lt 0`$ for $`x\gt 1/2`$. So on $`[p,1/\sqrt3]`$ we have $`-g'\le-g'(1/\sqrt3)=\frac{3}{\sqrt2(\sqrt3+1)}=\frac32s_0`$. By (2.1) $`1/\sqrt3-p=\frac{2\varepsilon-(\sqrt{3+4\varepsilon^2}-\sqrt3)}{3}\lt \frac23\varepsilon`$. Hence $`\tan\theta-s_0\lt \varepsilon s_0`$. $`\square`$

## 3. Couplings of the chain

Let $`f(D)=1/|D|`$ and $`F(D)=f(D-\varepsilon u)+f(D+\varepsilon u)-2f(D)`$. If two active bonds with displacement $`\varepsilon u`$ have starting points at separation $`D`$, then (0.1) gives the coupling $`F(D)`$. Every $`D`$ below is $`v+n\omega`$ or $`n\omega`$ with $`n\ge1`$. For such $`D`$ we have $`D\cdot v\ge1`$, so $`|D|\ge1`$. Let $`c=u\cdot D/|D|`$ and $`\delta=\varepsilon/|D|\le1/10`$. The Legendre expansion of $`|D\pm\varepsilon u|^{-1}`$ gives

```math
F(D)=\frac2{|D|}\sum_{m\ge1}P_{2m}(c)\,\delta^{2m}=\frac{\varepsilon^2G(D)}{|D|^5}+\frac{2\varepsilon^4P_4(c)}{|D|^5}+\frac{2\rho}{|D|},\qquad G(D)=3(u\cdot D)^2-|D|^2,\quad|\rho|\le\frac{\delta^6}{1-\delta^2}.\tag{3.1}
```

Here $`2P_2(c)=3c^2-1`$ and $`|P_{2m}|\le1`$. Also $`P_4(c)=\frac{35}{8}(c^2-\frac37)^2-\frac37\ge-\frac37`$.

**Lemma 3.1.** $`G(n\omega)=2\varepsilon^2n^2`$ and $`G(v+n\omega)=2\varepsilon^2n^2-4\varepsilon p(n+1)`$.

*Proof.* We have $`u\cdot\omega=p+\varepsilon`$ and $`v\cdot\omega=1+\varepsilon p`$. By (2.1), $`3p^2-1=-4\varepsilon p`$. So $`G(\omega)=3(p+\varepsilon)^2-(1+2\varepsilon p+\varepsilon^2)=3p^2-1+4\varepsilon p+2\varepsilon^2=2\varepsilon^2`$. The mixed term is $`3p(p+\varepsilon)-(1+\varepsilon p)=3p^2-1+2\varepsilon p=-2\varepsilon p`$, and $`G(v)=3p^2-1=-4\varepsilon p`$. Therefore $`G(v+n\omega)=-4\varepsilon p-4n\varepsilon p+2n^2\varepsilon^2`$. $`\square`$

**Lemma 3.2 (same side).** The coupling of $`R_k`$ and $`R_{k+n}`$ with $`n\ge1`$, $`k+n\le N`$, is $`A(n)=F(n\omega)\ge0.83\,\varepsilon^4/n^3\gt 0`$. The coupling of $`R_N`$ with the half-line $`R_{N+1}`$ is $`1-1/|\omega|\ge0.83\,\varepsilon^4`$. The same holds on the left.

*Proof.* Here $`|D|=n|\omega|\ge n`$. By (3.1) and Lemma 3.1

```math
A(n)\ge\frac{\varepsilon^4}{n^3|\omega|^5}\Big(2-\frac{6}{7n^2}-\frac{2\varepsilon^2}{n^4|\omega|^2(1-\varepsilon^2)}\Big)\ge\frac{\varepsilon^4}{1.344\,n^3}\Big(\frac87-\frac{2\varepsilon^2}{1-\varepsilon^2}\Big)\ge\frac{0.83\,\varepsilon^4}{n^3}.
```

For the half-line, $`a_{lM}=w_{l,M-1}-w_{l-1,M-1}`$. The last site is at distance $`|v|=1`$ from the end of $`R_N`$ and at distance $`|\omega|`$ from its start. Finally $`1-1/|\omega|\ge\varepsilon p/(1+\varepsilon p)\ge0.48\,\varepsilon\ge0.83\,\varepsilon^4`$. $`\square`$

**Lemma 3.3 (across the centre).** For $`1\le k,l\le N`$ the coupling of $`L_k`$ and $`R_l`$ is $`B(n)=F(v+n\omega)`$ with $`n=k+l-1`$. We have

```math
B(n)=\frac{2\varepsilon^3}{|D|^5}\big[\varepsilon n^2-2p(n+1)+r_n\big],\qquad|r_n|\le1.003\,\varepsilon,\qquad n+1\le|D|\le(n+1)|\omega| .\tag{3.2}
```

Consequently, with $`B^+=\max(B,0)`$ and $`B^-=\min(B,0)`$,

1. $`B(1)\le-0.086\,\varepsilon^3`$,
2. $`\sum_{n\ge1}n\,B^+(n)\le2.05\,\varepsilon^5`$,
3. $`\sum_{n\ge1}n(n-1)|B^-(n)|\le1.6\,\varepsilon^3`$.

*Proof.* $`L_k`$ starts at $`-(v+(k-1)\omega+\varepsilon u)`$ and $`R_l`$ starts at $`v+(l-1)\omega`$. The separation is $`2v+(k+l-2)\omega+\varepsilon u=v+(k+l-1)\omega`$. Now $`D\cdot v=1+n(1+\varepsilon p)\ge n+1`$ and $`|D|\le1+n|\omega|\le(n+1)|\omega|`$. Formula (3.2) is (3.1) with Lemma 3.1 and $`r_n=\varepsilon P_4(c)+|D|^4\rho/\varepsilon^3`$. Since $`|D|\ge2`$, $`|r_n|\le\varepsilon\big(1+\frac{\varepsilon^2/4}{1-\varepsilon^2/4}\big)\le1.003\,\varepsilon`$.

(1) For $`n=1`$ the bracket is at most $`2.003\,\varepsilon-4p\le0.2003-2.058\lt 0`$, and $`|D|^5\le32\cdot1.344`$. So $`B(1)\le-\frac{2\cdot1.8577}{43.008}\varepsilon^3\le-0.086\,\varepsilon^3`$.

(2) If $`B(n)\gt 0`$, then $`\varepsilon(n^2+1.003)\gt 2p(n+1)`$. As $`n^2+1.003\le(n+1)^2`$, this gives $`n+1\gt 2p/\varepsilon\ge1.029/\varepsilon`$. For these $`n`$, $`n\,B^+(n)\le2\varepsilon^4\frac{n(n^2+1.003)}{(n+1)^5}\le\frac{2\varepsilon^4}{(n+1)^2}`$. From $`\frac1{m^2}\le\frac1{m-1/2}-\frac1{m+1/2}`$ we get $`\sum_{m\gt z}m^{-2}\le\frac1{z-1/2}`$ for $`z\gt 1/2`$. So the sum is at most $`2\varepsilon^4\cdot\frac{\varepsilon}{1.029-\varepsilon/2}\le2.05\,\varepsilon^5`$.

(3) $`|B^-(n)|\le\frac{2\varepsilon^3}{(n+1)^5}\big(2p(n+1)+1.003\,\varepsilon\big)\le\frac{2.42\,\varepsilon^3}{(n+1)^4}`$, because $`2p\le1.15472`$ and $`1.003\,\varepsilon/(n+1)\le0.0502`$. Then $`\sum n(n-1)(n+1)^{-4}\le\sum(n+1)^{-2}=\pi^2/6-1\lt 0.645`$, and $`2.42\cdot0.645\lt 1.6`$. $`\square`$

**Lemma 3.4 (half-lines).** A half-line has a positive coupling with every bond that is not next to it. The sum of the couplings of $`R_{N+1}`$ with $`L_1,\dots,L_N`$, of $`L_{N+1}`$ with $`R_1,\dots,R_N`$, and of $`L_{N+1}`$ with $`R_{N+1}`$ is at most $`0.7/(N+1)`$.

*Proof.* The coupling of bond $`l\ge1`$ with $`R_{N+1}`$ is $`w_{l,M-1}-w_{l-1,M-1}`$. It is positive by the acute angle argument of Lemma 1.1, which needs only $`\theta\lt \pi/4`$. The last site is $`v+N\omega`$. Its separations from the end and the start of $`L_k`$ are $`2v+(N+k-1)\omega`$ and this vector plus $`\varepsilon u`$. Both have length at least $`N+k+1`$, as the scalar product with $`v`$ shows, and the lengths differ by at most $`\varepsilon`$. So the coupling is at most $`\varepsilon/(N+k+1)^2`$. The sum over $`k\ge1`$ is at most $`\varepsilon/(N+1)`$. The mirror image gives the same. The coupling of the two half-lines is $`1/|2v+2N\omega|\le\frac1{2(N+1)}`$. The total is at most $`(\frac12+2\varepsilon)/(N+1)`$. $`\square`$

**Lemma 3.5 (active with inactive).** Every coupling of an active and an inactive bond is positive.

*Proof.* For half-lines this is Lemma 3.4. Otherwise the two bonds have indices of different parity that differ by at least $`2`$, so by at least $`3`$, and they are separated by a positive horizontal gap. Use (0.3) with directions $`v`$ and $`u`$. The unit chord $`e`$ has an angle $`\varphi\in[-\theta,\theta]`$. The angles of $`v`$ and $`u`$ relative to $`e`$ are $`\theta-\varphi\ge0`$ and $`-\theta-\varphi\le0`$, both of absolute value at most $`2\theta\lt \pi/2`$. The product of their tangents is at most $`0`$, so (0.4) is positive. $`\square`$

**Lemma 3.6 (inactive pairs).** Every coupling of two inactive bonds is positive. For two consecutive inactive bonds it is at least $`1/\varepsilon-2`$.

*Proof.* Let $`I_i`$, $`I_j`$ with $`i\lt j`$ and $`j-i=n\ge2`$. Between them there are $`n`$ active bonds and $`n-1`$ other inactive bonds, each of length at least $`1`$. So the separation of a point of $`I_i`$ and a point of $`I_j`$ is $`D=\sigma v+n\varepsilon u`$ with $`\sigma\ge n-1`$. Then $`D\cdot v\ge\sigma`$ and the component of $`D`$ orthogonal to $`v`$ is at most $`n\varepsilon`$. The angle $`\gamma`$ of $`v`$ and $`D`$ satisfies $`\tan\gamma\le\frac{n\varepsilon}{n-1}\le2\varepsilon\le0.2`$, so $`3\cos^2\gamma-1\gt 0`$ and (0.3) is positive. For $`n=1`$ the four distances in (0.1) are $`\varepsilon`$ between the near ends (positive sign), two distances of vectors $`\sigma v+\varepsilon u`$ with $`\sigma\ge1`$ (negative sign), and one further distance (positive sign). The two negative terms are each at least $`-1`$. So the coupling is at least $`1/\varepsilon-2\ge8`$. $`\square`$

**Summary.** The only couplings that can be negative are $`B(k+l-1)`$ between $`L_k`$ and $`R_l`$ with $`1\le k,l\le N`$. Let

```math
X^-=\sum_{1\le k,l\le N}B^-(k+l-1),\quad X^+=\sum_{1\le k,l\le N}B^+(k+l-1)+(\text{the sum in Lemma 3.4}),\quad Y=\sum_{1\le k,l\le N}(k+l-2)\,|B^-(k+l-1)|,
```

```math
J=\min\{A(1),\,1-1/|\omega|\},\qquad a_*=1/\varepsilon-2 .
```

At most $`n`$ pairs $`(k,l)`$ have $`k+l-1=n`$, and exactly one has $`n=1`$. With $`N+1\ge2\varepsilon^{-4}`$ and $`\varepsilon\le0.1`$ the lemmas give

```math
J\ge0.83\,\varepsilon^4,\quad X^-\le-0.086\,\varepsilon^3\le-0.86\,\varepsilon^4,\quad X^+\le(2.05\,\varepsilon+0.35)\,\varepsilon^4\le0.555\,\varepsilon^4,\quad Y\le1.6\,\varepsilon^3,\quad a_*\ge8.\tag{3.3}
```

## 4. The energy of all balanced states

With $`\sigma_i=2n_i-1`$ and $`v_i=-\frac12\sum_{j\ne i}w_{ij}`$ one gets by expansion

```math
D(n)=\frac14\sum_{i\lt j}w_{ij}\sigma_i\sigma_j-\frac14\sum_{i\lt j}w_{ij}.\tag{4.1}
```

Let $`h_0`$ be any number and $`h_{l+1}=h_l+\sigma_l`$. Then $`\sum_{l\le i\lt j\lt l'}\sigma_i\sigma_j=\frac12\big((h_{l'}-h_l)^2-(l'-l)\big)`$, and (0.2) gives

```math
2\sum_{i\lt j}w_{ij}\sigma_i\sigma_j=\mathcal E(h)-\text{const},\qquad\mathcal E(h)=\sum_{l\lt l'}a_{ll'}(h_l-h_{l'})^2,\qquad D=\tfrac18\mathcal E+\text{const}.\tag{4.2}
```

The constant does not depend on $`\sigma`$. Heights on bonds of the same kind differ by even numbers, and heights on bonds of different kinds by odd numbers.

**Reference state.** Let $`h=0`$ on all inactive bonds, $`h=-1`$ on $`L_1,\dots,L_{N+1}`$ and $`h=1`$ on $`R_1,\dots,R_{N+1}`$. All steps are $`\pm1`$, so this is a spin state. It has $`\sum\sigma=h_M-h_0=2`$, so $`M/2+1`$ particles. Let $`S`$ be the sum of all couplings between active and inactive bonds. Then

```math
\mathcal E_{\rm ref}=S+4(X^-+X^+).\tag{4.3}
```

**Proposition 4.1.** Every state with $`\sum\sigma=0`$ satisfies $`\mathcal E(h)\ge\mathcal E_{\rm ref}+1.1\,\varepsilon^4`$.

*Proof.* Shift $`h`$ by a constant so that it is even on inactive bonds and odd on active bonds. Now $`h_0=h_M`$, so the two half-lines carry the same height. By Lemma 3.5 the active-inactive pairs contribute at least $`S`$, because each squared difference is at least $`1`$. All other couplings except the cross couplings $`B`$ are nonnegative.

*Case 1: $`h`$ is constant on the inactive bonds.* Shift by an even number so that this constant is $`0`$. Then $`h=\pm1`$ on each active bond. After a change of the global sign $`h=1`$ on both half-lines.

If $`h=1`$ on all active bonds, then $`\mathcal E(h)=S`$ and $`\mathcal E(h)-\mathcal E_{\rm ref}=-4(X^-+X^+)\ge4(0.86-0.555)\varepsilon^4\gt 1.1\,\varepsilon^4`$.

Otherwise $`h=-1`$ on some active bond, say on the right. Going outwards from it we reach the half-line with $`h=1`$, so two consecutive active bonds $`R_k,R_{k+1}`$ have different signs. They contribute at least $`4J`$ by Lemma 3.2. The other same-side pairs contribute at least $`0`$. Every cross pair has $`(h-h')^2\in\{0,4\}`$, so these pairs contribute at least $`4X^-`$. Hence $`\mathcal E(h)-\mathcal E_{\rm ref}\ge4(J-X^+)\ge4(0.83-0.555)\varepsilon^4=1.1\,\varepsilon^4`$. The left side is the same.

*Case 2: $`h`$ is not constant on the inactive bonds.* Let $`V=\sum_{j=-N}^{N-1}\big(h(I_{j+1})-h(I_j)\big)^2`$. The steps are even and not all zero, so $`V\ge4`$. By Lemma 3.6 the inactive pairs contribute at least $`a_*V`$. Take a cross pair $`L_k,R_l`$ with $`k,l\le N`$ and $`n=k+l-1`$. The bond $`R_l`$ is adjacent to $`I_{l-1}`$ and $`L_k`$ is adjacent to $`I_{-(k-1)}`$. So $`|h(R_l)-h(L_k)|\le2+x`$ with $`x=|h(I_{l-1})-h(I_{-(k-1)})|`$, an even number. The two inactive bonds are $`n-1`$ steps apart, so $`x^2\le(n-1)V`$ by the Cauchy-Schwarz inequality. Since $`x=0`$ or $`x\ge2`$, we have $`4x\le2x^2`$ and $`(2+x)^2\le4+3x^2\le4+3(n-1)V`$. The cross pairs with negative coupling therefore contribute at least $`4X^--3VY`$. The cross pairs with positive coupling and those with a half-line contribute at least $`0`$. So

```math
\mathcal E(h)-\mathcal E_{\rm ref}\ge V(a_*-3Y)-4X^+\ge4(a_*-3Y-X^+)\ge4(8-0.0048-0.0001)\gt 1.1\,\varepsilon^4.\qquad\square
```

## 5. Proof of (B) and of $`s_c=s_0`$

Let $`k=M/2`$. By (4.2) and Proposition 4.1 every state with $`k`$ particles has $`D\ge D_{\rm ref}+0.1375\,\varepsilon^4`$. The reference state has $`k+1`$ particles. Its flip $`\sigma\mapsto-\sigma`$ has $`k-1`$ particles and by (4.1) the same energy $`D_{\rm ref}`$. Each hopping term $`t_i(c_i^\dagger c_{i+1}+c_{i+1}^\dagger c_i)`$ has operator norm $`t_i`$, and it has zero diagonal in the occupation basis. So $`E_k\ge D_{\rm ref}+0.1375\,\varepsilon^4-\sum t_i`$. The two reference states as trial states give $`E_{k\pm1}\le D_{\rm ref}`$. Therefore

```math
\Delta_{M/2}\le-2\big(0.1375\,\varepsilon^4-\textstyle\sum_it_i\big)\le-0.2\,\varepsilon^4\qquad\text{if}\quad\textstyle\sum_it_i\le0.0375\,\varepsilon^4 .
```

The slope bound is Lemma 2.1. This proves (B). For $`0\lt \delta\le s_0/10`$ take $`\varepsilon=\delta/s_0`$ and $`N+1=\lceil2\varepsilon^{-4}\rceil`$. Then $`s(P)\lt s_0+\delta`$ and $`M=4(N+1)-2\le8\varepsilon^{-4}+2=8s_0^4\delta^{-4}+2\le0.58\,\delta^{-4}+2`$. So $`s_c\le s_0`$, and with (A) $`s_c=s_0`$. This proves Theorem 1. $`\square`$

**Remark (finite certificates).** For one given chain the proof of Proposition 4.1 needs only $`A(n)\gt 0`$ for $`1\le n\le N-1`$, the positivity statements of Lemmas 3.4 to 3.6, and

```math
X^-+X^+\lt 0,\qquad J\gt X^+,\qquad a_*\gt 3Y+X^+ .\tag{5.1}
```

The gap of $`\mathcal E`$ is then at least $`4\min\{-X^--X^+,\,J-X^+,\,a_*-3Y-X^+\}`$. The proofs of Lemmas 3.4 and 3.5 (signs only) hold for all $`\varepsilon\gt 0`$, and that of Lemma 3.6 (positivity) holds whenever $`2\varepsilon\lt \sqrt2`$. The bound $`a_*`$ of Lemma 3.6 holds for every $`\varepsilon\gt 0`$. The program checks (5.1) with integer arithmetic for $`\varepsilon\approx0.09986`$, $`M=80454`$, and for $`\varepsilon\approx0.3023`$, $`M=3202`$. Their slopes are about $`0.5661`$ and $`0.6469`$, so neither of them is below the earlier bound $`0.519355`$. Below that bound the examples come from part (B): for $`\varepsilon=1/302`$ the slope is below $`0.519353`$ and $`M=66545356926`$ sites suffice. That chain is covered by the proof and not by a separate numerical certificate.

## 6. Power-law repulsion (upper half of Theorem 2)

Fix $`\alpha\gt 0`$ and let $`f(D)=|D|^{-\alpha}`$. Section 1 gives $`s_c(\alpha)\ge\tan\theta_\alpha`$ and the bound for $`\Delta_k`$. For the upper bound use the chain of Section 2 with $`p\gt 0`$ defined by

```math
(\alpha+2)p^2+2(\alpha+1)\varepsilon p=1 .\tag{6.1}
```

Then $`p\lt 1/\sqrt{\alpha+2}`$ and $`p\to1/\sqrt{\alpha+2}`$ as $`\varepsilon\to0`$. If $`\cos2\theta=1/\sqrt{\alpha+2}`$ then $`\tan^22\theta=\alpha+1`$. So the slopes tend to $`\tan\theta_\alpha`$ from above. In this section $`K`$ denotes positive constants that depend only on $`\alpha`$ and may change from line to line, and $`\varepsilon`$ is small depending on $`\alpha`$. We show that (5.1) holds for small $`\varepsilon`$ and then large $`N`$, with the quantities formed with the new $`f`$, with $`J=\min\{A(1),1-|\omega|^{-\alpha}\}`$ and $`a_*=\varepsilon^{-\alpha}-2`$. Section 4 uses only the signs of the couplings and (5.1), so it applies without change, and Section 5 then gives $`\Delta_{M/2}\lt 0`$ for small hopping.

*Expansion.* Let $`\mu=\alpha/2`$ and let $`C_{j}^{(\mu)}`$ be the Gegenbauer polynomials, $`(1-2c\delta+\delta^2)^{-\mu}=\sum_jC_j^{(\mu)}(c)\delta^j`$. For $`\mu\gt 0`$ and $`|c|\le1`$ one has $`|C_j^{(\mu)}(c)|\le C_j^{(\mu)}(1)`$, and $`\sum_jC_j^{(\mu)}(1)\delta^j=(1-\delta)^{-2\mu}`$ converges for $`\delta\lt 1`$. As $`2C_2^{(\mu)}(c)=\alpha\big((\alpha+2)c^2-1\big)`$, for $`|D|\ge1`$ and $`\varepsilon\le1/2`$

```math
F(D)=\frac{\alpha\varepsilon^2G_\alpha(D)}{|D|^{\alpha+4}}+\frac{2\varepsilon^4C_4^{(\mu)}(c)}{|D|^{\alpha+4}}+O\Big(\frac{\varepsilon^6}{|D|^{\alpha+6}}\Big),\qquad G_\alpha(D)=(\alpha+2)(u\cdot D)^2-|D|^2 ,
```

with a constant in $`O`$ that depends only on $`\alpha`$. By (6.1) $`(\alpha+2)p^2-1=-2(\alpha+1)\varepsilon p`$. As in Lemma 3.1, $`G_\alpha(v)=-2(\alpha+1)\varepsilon p`$, the mixed term is $`(\alpha+2)p(p+\varepsilon)-(1+\varepsilon p)=-(\alpha+1)\varepsilon p`$, and $`G_\alpha(\omega)=(\alpha+1)\varepsilon^2`$. So

```math
G_\alpha(n\omega)=(\alpha+1)\varepsilon^2n^2,\qquad G_\alpha(v+n\omega)=(\alpha+1)\big[\varepsilon^2n^2-2\varepsilon p(n+1)\big].
```

*Same side.* For $`D=n\omega`$ the cosine $`c`$ does not depend on $`n`$, and $`c^2=\big(1+(\alpha+1)\varepsilon^2/|\omega|^2\big)/(\alpha+2)\to1/(\alpha+2)`$. Since $`|\omega|\to1`$, uniformly in $`n\ge1`$

```math
\frac{n^{\alpha+2}A(n)}{\varepsilon^4}=\alpha(\alpha+1)+\frac{2C_4^{(\mu)}(1/\sqrt{\alpha+2})}{n^2}+o(1)\qquad(\varepsilon\to0).
```

From $`C_4^{(\mu)}(c)=\frac23\mu(\mu+1)(\mu+2)(\mu+3)c^4-2\mu(\mu+1)(\mu+2)c^2+\frac12\mu(\mu+1)`$ one computes

```math
\alpha(\alpha+1)+2C_4^{(\mu)}(1/\sqrt{\alpha+2})=\frac{\alpha(\alpha+1)(5\alpha+6)}{6(\alpha+2)}\gt 0 .
```

The main term is monotone in $`n`$, so it lies between this positive number (at $`n=1`$) and $`\alpha(\alpha+1)\gt 0`$ (as $`n\to\infty`$). So $`A(n)\gt 0`$ for all $`n`$ and $`A(1)\ge\varepsilon^4/K`$. Also $`1-|\omega|^{-\alpha}\ge\varepsilon/K`$. Hence $`J\ge\varepsilon^4/K`$.

*Across the centre.* For $`D=v+n\omega`$ again $`n+1\le|D|\le(n+1)|\omega|`$ and

```math
B(n)=\frac{\alpha(\alpha+1)\varepsilon^3}{|D|^{\alpha+4}}\big[\varepsilon n^2-2p(n+1)+r_n\big],\qquad|r_n|\le K\varepsilon .
```

So $`X^-\le B(1)\le-\varepsilon^3/K`$. If $`B(n)\gt 0`$ then $`K\varepsilon(n+1)^2\gt 2p(n+1)`$, so $`n+1\gt 1/(K\varepsilon)`$, and then $`nB^+(n)\le K\varepsilon^4(n+1)^{-\alpha-1}`$. The sum over these $`n`$ is at most $`K\varepsilon^{4+\alpha}`$. Further $`|B^-(n)|\le K\varepsilon^3(n+1)^{-\alpha-3}`$, so $`Y\le K\varepsilon^3\sum_n(n+1)^{-\alpha-1}\le K\varepsilon^3`$.

*Half-lines.* Their couplings are positive, since $`f`$ decreases with distance. As in Lemma 3.4 the sum of those across the centre is at most $`2\sum_{k\ge1}\alpha\varepsilon(N+k+1)^{-\alpha-1}+(2N+2)^{-\alpha}\le KN^{-\alpha}`$. Hence $`X^+\le K\varepsilon^{4+\alpha}+KN^{-\alpha}`$.

*Other signs.* Lemma 3.5 holds since (0.4) is positive when the product of the tangents is at most $`0`$. In Lemma 3.6 the condition is $`(\alpha+2)\cos^2\gamma\gt 1`$, which holds since $`\cos^2\gamma\ge1/(1+4\varepsilon^2)`$. For consecutive inactive bonds the coupling is at least $`\varepsilon^{-\alpha}-2=a_*`$, by the same four terms, and $`a_*\to\infty`$ as $`\varepsilon\to0`$.

*Conclusion.* Choose $`\varepsilon`$ so small that $`K\varepsilon^{4+\alpha}`$ is less than one third of the lower bounds for $`-X^-`$ and $`J`$ and that $`a_*\gt 3Y+1`$. Then choose $`N`$ so large that $`KN^{-\alpha}`$ is also less than one third of these bounds and $`X^+\lt 1`$. Then (5.1) holds. Since the slopes tend to $`\tan\theta_\alpha`$ as $`\varepsilon\to0`$, $`s_c(\alpha)\le\tan\theta_\alpha`$. $`\square`$

For $`\alpha=1`$ this is Theorem 1 again. The threshold increases from $`\sqrt2-1`$ (limit $`\alpha\to0`$) to $`1`$ (limit $`\alpha\to\infty`$).

## 7. What stays open

Theorem 1 answers the question as posed. We do not claim that the number of sites is of the best order in $`\delta`$, and Theorem 2 is an asymptotic theorem: it does not say how small $`\varepsilon`$ and how large $`N`$ must be for a given $`\alpha`$. Slopes are measured in a frame in which the $`x`$-coordinates increase, as in the statement of the problem.
