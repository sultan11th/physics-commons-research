# Two-term count of gravity waves in a prismatic tank, for all shore angles

## 0. Statement

**Tank.** Let $`L,M\gt 0`$ and $`S=(0,L)\times\{0\}`$. Let $`\Sigma\subset\mathbb R^2`$ be a bounded simply connected Lipschitz domain whose boundary contains $`\overline S`$, which lies below $`S`$ near $`S`$, and whose boundary is straight near both endpoints of $`S`$. The interior angles there are $`\alpha`$ (left) and $`\beta`$ (right), with $`0\lt \alpha,\beta\le\pi/2`$. The triangle of the question is the special case where $`\Sigma`$ is the triangle and $`\alpha,\beta\lt \pi/2`$. Put $`\Omega=\Sigma\times(0,M)`$ and $`\Gamma=S\times(0,M)`$. $`N(T)`$ is the number of $`\sigma\lt T`$, with multiplicity and with zero included, in the weak problem $`\Delta U=0`$ in $`\Omega`$, $`\partial_\nu U=\sigma U`$ on $`\Gamma`$, $`\partial_\nu U=0`$ on the rest of $`\partial\Omega`$.

For $`0\lt \theta\le\pi/2`$ and $`p=\pi/\theta`$ let

```math
C(\theta)=\frac1{2\pi}\int_0^\infty\frac{p\coth(pu)-\coth u}{\sinh u}\,du .
```

**Theorem 1.** As $`T\to\infty`$,

```math
N(T)=\frac{LM}{4\pi}T^2+\Big[\frac L{2\pi}+\frac M\pi\big(C(\alpha)+C(\beta)\big)\Big]T+O_{\Sigma,M}(T^{2/3}).
```

So the answer to the question is **yes (proved)**, for every pair of acute angles. The theorem also covers right angles and all cross-sections as above.

**Method.** Fix $`T`$. Separate the variable along the tank, so that $`N(T)`$ is a sum over the negative levels $`-\mu^2`$ of one planar Robin operator $`A_T`$. Find these levels up to $`O(T^{-A})`$ by gluing exact solutions in the two corner wedges. Show that no level is missed, with the index theorem of Levitin, Parnovski, Polterovich and Sher for the planar problem. Then sum over a lattice, and identify the coefficient.

**Notation.** For a corner angle $`a\in(0,\pi/2]`$ put $`p=\pi/a\ge2`$ and $`d=\pi/2-a\in[0,\pi/2)`$. Call $`a`$ *special* if $`a=\pi/(2q)`$ with an integer $`q\ge1`$. Call it a *threshold* angle if also $`q`$ is odd, which means $`(2n+1)a=\pi/2`$ for some integer $`n\ge0`$. Let $`n_a=\#\{n\ge0:(2n+1)a\lt \pi/2\}`$. $`C,c\gt 0`$ are constants that depend only on $`\Sigma,M`$ (or on $`a`$) and may change from line to line.

---

## 1. The function $`G_0`$

Fix $`a\in(0,\pi/2]`$ and $`\eta\ge0`$. For $`|\operatorname{Im}t|\lt a+\pi/2`$ put

```math
\log G_0(t)=\int_0^\infty\frac{\cos(\eta\xi)\,(1-\cos(\xi t))}{\xi\cosh(\pi\xi/2)\sinh(a\xi)}\,d\xi .\tag{1.1}
```

**Lemma 1.** (a) $`G_0`$ is analytic and zero-free in $`|\operatorname{Im}t|\lt a+\pi/2`$, even, positive on $`\mathbb R\cup i(-a-\pi/2,a+\pi/2)`$, and $`G_0(\bar t)=\overline{G_0(t)}`$.
(b) For $`|\operatorname{Im}s|\lt \pi/2`$,

```math
\frac{G_0(s+ia)}{G_0(s-ia)}=\frac{\cosh\eta+i\sinh s}{\cosh\eta-i\sinh s}.\tag{1.2}
```

(c) For each $`\tau\lt a+\pi/2`$ there is $`C`$, independent of $`\eta`$, with $`|\log|G_0(t)||\le C(1+|t|)`$ for $`|\operatorname{Im}t|\le\tau`$.
(d) $`G_0(t)\le e^{p|t|/2}`$ for real $`t`$.

*Proof.* The integrand is $`O(1)`$ at $`\xi=0`$ (it is $`O(|t|^2)`$ there) and is $`O(e^{(|\operatorname{Im}t|-\pi/2-a)\xi})`$ at infinity, locally uniformly. This gives analyticity. Evenness, the reflection property and reality for real $`t`$ and for imaginary $`t`$ are visible from (1.1). This is (a).

(b) For $`|\operatorname{Im}s|\lt \pi/2`$ both $`s\pm ia`$ are in the strip. Since $`\cos(\xi(s-ia))-\cos(\xi(s+ia))=2i\sin(\xi s)\sinh(a\xi)`$,

```math
\log\frac{G_0(s+ia)}{G_0(s-ia)}=2i\int_0^\infty\frac{\cos(\eta\xi)\sin(\xi s)}{\xi\cosh(\pi\xi/2)}d\xi=i\,[g(s+\eta)+g(s-\eta)],\qquad g(z)=\int_0^\infty\frac{\sin(\xi z)}{\xi\cosh(\pi\xi/2)}d\xi .
```

Here $`g(0)=0`$ and $`g'(z)=\int_0^\infty\cos(\xi z)\operatorname{sech}(\pi\xi/2)d\xi=\operatorname{sech}z`$. The function $`(1+i\sinh z)/\cosh z`$ has value $`1`$ at $`0`$ and logarithmic derivative $`i\operatorname{sech}z`$, so $`e^{ig(z)}=(1+i\sinh z)/\cosh z`$. Use

```math
\cosh(s+\eta)\cosh(s-\eta)=\cosh^2\eta+\sinh^2s,\qquad \sinh(s+\eta)\sinh(s-\eta)=\sinh^2s-\sinh^2\eta .
```

Then

```math
(1+i\sinh(s+\eta))(1+i\sinh(s-\eta))=1+2i\sinh s\cosh\eta-\sinh^2s+\sinh^2\eta=(\cosh\eta+i\sinh s)^2,
```

and division by $`\cosh^2\eta+\sinh^2s=(\cosh\eta+i\sinh s)(\cosh\eta-i\sinh s)`$ gives (1.2).

(c) We show $`|\log|G_0(t)||\le K_0+K_1|t|`$ with

```math
K_0=\frac8{(1-e^{-2a})(\pi/2+a-\tau)},\qquad K_1=\frac{2\cosh^2(\tau/2)}a .
```

Let $`|\operatorname{Im}t|\le\tau`$. For $`\xi\ge1`$ use $`|1-\cos(\xi t)|\le1+\cosh(\tau\xi)\le2e^{\tau\xi}`$, $`\cosh(\pi\xi/2)\ge\frac12e^{\pi\xi/2}`$ and $`\sinh(a\xi)\ge\frac12(1-e^{-2a})e^{a\xi}`$. The integrand is at most $`\frac8{1-e^{-2a}}e^{-(\pi/2+a-\tau)\xi}`$, and its integral over $`\xi\ge1`$ is at most $`K_0`$. For $`\xi\le1`$ use $`1-\cos z=2\sin^2(z/2)`$ and $`|\sin(z/2)|\le\cosh(\operatorname{Im}z/2)\min(|z|/2,1)`$ with $`z=\xi t`$. (The bound with $`|z|/2`$ follows from $`\sin v=v\int_0^1\cos(\varsigma v)d\varsigma`$.) The denominator is at least $`a\xi^2`$. So this part is at most $`\frac{2\cosh^2(\tau/2)}a\int_0^\infty\min(|t|^2/4,\xi^{-2})d\xi=K_1|t|`$. Neither constant depends on $`\eta`$.

(d) For real $`t`$ use $`\cos(\eta\xi)\le1`$, $`1-\cos(\xi t)\ge0`$ and the same lower bound for the denominator: $`\log G_0(t)\le\int_0^\infty\frac{1-\cos\xi t}{a\xi^2}d\xi=\frac{\pi|t|}{2a}`$. $`\square`$

---

## 2. Exact waves in the wedge

Let $`W_a`$ be the wedge $`r\gt 0`$, $`0\lt \theta\lt a`$. The wall is $`\theta=0`$ and the surface is $`\theta=a`$. Coordinates with the surface as the positive $`x`$ axis and the fluid below are $`x=r\cos(a-\theta)`$, $`y=-r\sin(a-\theta)`$. For $`T\gt 0`$ and $`0\lt \mu\le T`$ we look for real $`\varphi`$ with

```math
\Delta\varphi=\mu^2\varphi\ \text{in }W_a,\qquad \partial_\theta\varphi=0\ (\theta=0),\qquad \tfrac1r\partial_\theta\varphi=T\varphi\ (\theta=a).\tag{2.1}
```

Write $`T=\mu\cosh\eta`$ and $`k=\mu\sinh\eta=\sqrt{T^2-\mu^2}`$, $`\eta\ge0`$.

For complex $`t`$ let $`e_t(r,\theta)=\exp(-\mu r\cosh(t-i\theta))`$. It satisfies $`\Delta e_t=\mu^2e_t`$, and $`e_{-t}(r,\theta)=e_t(r,-\theta)`$. On $`\theta=a`$

```math
\tfrac1r\partial_\theta e_t-Te_t=\mu\,(i\sinh s-\cosh\eta)\,e^{-\mu r\cosh s},\qquad s=t-ia.\tag{2.2}
```

Also $`\operatorname{Re}\cosh(t-i\theta)=\cosh(\operatorname{Re}t)\cos(\operatorname{Im}t-\theta)`$. For $`t=\eta-id`$ one has $`t-i\theta=\eta-i\pi/2+i(a-\theta)`$, hence

```math
e_{\eta-id}=e^{ikx+Ty},\qquad e_{-\eta-id}=e^{-ikx+Ty}.\tag{2.3}
```

**The phase.** Let $`x_\eta=p\eta/2`$ and $`y_a=p\pi/4=\pi^2/(4a)`$. Define

```math
\psi_a(\eta)=\Theta_a(\eta)-\tfrac12J_a(\eta),\qquad J_a(\eta)=\int_0^\infty\frac{\sin(2\eta\xi)}\xi K_a(\xi)d\xi,\qquad K_a(\xi)=\tanh\frac{\pi\xi}2\coth(a\xi)-1=\frac{\sinh(d\xi)}{\cosh(\pi\xi/2)\sinh(a\xi)} ,\tag{2.4}
```

where $`\Theta_a`$ is the continuous argument of $`1/\cosh(x_\eta-iy_a)`$ on $`\eta\gt 0`$ with $`\Theta_a(\eta)\to y_a`$ as $`\eta\to\infty`$. It is extended to $`\eta=0`$ by its limit. It exists because $`\cosh(x-iy)\ne0`$ for $`x\gt 0`$ and $`1/\cosh(x-iy)\sim2e^{-x+iy}`$.

**Proposition 2 (surface waves).** For every $`a\in(0,\pi/2]`$ and every $`\eta\gt 0`$, and also for $`\eta=0`$ when $`a`$ is a threshold angle, there is a real solution $`\varphi`$ of (2.1), smooth in $`\overline{W_a}\setminus\{0\}`$, bounded with bounded gradient, such that

```math
\varphi=\sin(kx+\psi_a(\eta))\,e^{Ty}+R,\qquad |R|+T^{-1}|\nabla R|\le C\,(e^\eta+\eta^{-1})^{C}\,e^{-c\mu r}.\tag{2.5}
```

$`C,c\gt 0`$ depend only on $`a`$. For special $`a`$ the factor $`\eta^{-1}`$ is absent.

*Proof for special $`a=\pi/(2q)`$.* Put $`t_j=\eta-i(d-2aj)`$ for $`j=0,\dots,q-1`$, $`c_j=(-1)^jG_0(t_j)`$ and

```math
\varphi_0=\sum_{j=0}^{q-1}c_j\,(e_{t_j}+e_{-t_j}).
```

Since $`2a(q-1)=\pi-2a=2d`$, one has $`t_{q-1}=\eta+id=\overline{t_0}`$ and $`|\operatorname{Im}t_j|\le d`$.
*Wall.* $`\varphi_0`$ is even in $`\theta`$, so $`\partial_\theta\varphi_0=0`$ at $`\theta=0`$.
*Surface.* For $`1\le j\le q-1`$ let $`s=t_j-ia`$. Then $`-t_{j-1}-ia=-s`$ and $`\operatorname{Im}s=-\pi/2+2aj\in(-\pi/2,\pi/2)`$. By (2.2) the terms $`e_{t_j}`$ and $`e_{-t_{j-1}}`$ together give $`\mu e^{-\mu r\cosh s}[c_j(i\sinh s-\cosh\eta)-c_{j-1}(i\sinh s+\cosh\eta)]`$. This is zero because $`c_j/c_{j-1}=-G_0(s+ia)/G_0(s-ia)`$ and (1.2) holds. The two unpaired terms are $`e_{t_0}`$, with $`s=\eta-i\pi/2`$, and $`e_{-t_{q-1}}`$, with $`s=-\eta-i\pi/2`$. For both $`i\sinh s=\cosh\eta`$, so each satisfies the surface condition alone.
*Form at infinity.* By (2.3) these two terms are $`c_0e^{ikx+Ty}+c_{q-1}e^{-ikx+Ty}`$ with $`c_{q-1}=(-1)^{q-1}\overline{c_0}`$. The sum is $`2|c_0|\cos(kx+\arg c_0)e^{Ty}`$ for $`q`$ odd and $`2i|c_0|\sin(kx+\arg c_0)e^{Ty}`$ for $`q`$ even. From $`1-\cos(\xi(\eta-id))`$ with $`\operatorname{Im}\cos(u-iv)=\sin u\sinh v`$ and (1.1),

```math
\arg G_0(\eta-id)=-\int_0^\infty\frac{\cos(\eta\xi)\sin(\eta\xi)\sinh(d\xi)}{\xi\cosh(\pi\xi/2)\sinh(a\xi)}d\xi=-\tfrac12J_a(\eta).\tag{2.6}
```

Here $`y_a=q\pi/2`$. For $`q`$ even $`\cosh(x-iy_a)=\pm\cosh x`$ and $`\Theta_a\equiv y_a\equiv0`$ mod $`\pi`$. For $`q`$ odd $`\cosh(x-iy_a)=\pm i\sinh x`$ and $`\Theta_a\equiv y_a\equiv\pi/2`$ mod $`\pi`$. So after division by $`\pm2|c_0|`$ or $`\pm2i|c_0|`$ the wave is $`\sin(kx+\psi_a)e^{Ty}`$. For $`\eta=0`$ and $`q`$ odd, $`\psi_a(0)=y_a`$, the wave is $`\pm e^{Ty}`$, and $`c_0=G_0(-id)\gt 0`$.
*Remainder.* The other terms are $`e_{\pm t}`$ with exponent angle $`\operatorname{Im}(\cdot)-\theta\in[-(\pi/2-2a),d]`$ (for $`t_j`$, $`j\ge1`$, and for $`-t_j`$, $`j\le q-2`$, the imaginary part is in $`[-(d-2a),d]`$). They occur only for $`q\ge2`$. The cosine of this angle is at least some $`c\gt 0`$, so $`|e_{\pm t}|\le e^{-c\,\mu\cosh(\eta)r}=e^{-cTr}`$, and gradients cost a factor $`CT`$. By Lemma 1(c) all $`|c_j|^{\pm1}`$ are at most $`Ce^{C\eta}`$. Dividing by $`2|c_0|`$ gives (2.5). All terms are bounded with bounded gradient. The normalised function is real: complex conjugation maps $`c_j(e_{t_j}+e_{-t_j})`$ to $`(-1)^{q-1}c_{q-1-j}(e_{t_{q-1-j}}+e_{-t_{q-1-j}})`$, because $`\overline{e_t}=e_{-\bar t}`$ and $`\bar t_j=t_{q-1-j}`$. $`\square`$ (special case)

*Proof for non-special $`a`$.* Now $`a\lt \pi/2`$, $`p\gt 2`$, $`\eta\gt 0`$ and $`\sin(p\pi/2)\ne0`$. Put

```math
w=p(\eta-i\pi/2),\qquad D(t)=(\cosh pt+\cosh w)(\cosh pt+\cosh\bar w),\qquad G(t)=\frac{G_0(t)\cosh(pt/2)}{D(t)} .
```

$`G`$ is even, $`G(\bar t)=\overline{G(t)}`$, and it is meromorphic in $`|\operatorname{Im}t|\lt a+\pi/2`$.

*Step 1. Functional equation.* Under $`t\to t+2ia`$, $`\cosh(pt/2)`$ changes sign and $`\cosh pt`$ does not. By (1.2), for $`|\operatorname{Im}s|\lt \pi/2`$,

```math
F(s):=(i\sinh s-\cosh\eta)\,G(s+ia)=(i\sinh s+\cosh\eta)\,G(s-ia).\tag{2.7}
```

Replace $`s`$ by $`-s`$ in the first form and use that $`G`$ is even: $`F(-s)=-(i\sinh s+\cosh\eta)G(s-ia)=-F(s)`$. So $`F`$ is odd.

*Step 2. Poles of $`G`$.* $`D(t)=0`$ means $`pt=\pm p(\eta\mp' i\pi/2)+i\pi(2m+1)`$ with independent signs. In the strip $`|\operatorname{Im}t|\lt a+\pi/2`$ the zeros with real part $`\eta`$ are $`A_j=\eta+i(-d+2aj)`$ and $`B_j=\overline{A_j}`$, $`j\ge0`$. (The next lower candidate $`A_0-2ia`$ has imaginary part $`-(a+\pi/2)`$ and is outside.) Those with real part $`-\eta`$ are $`-A_j,-B_j`$. $`A_i=B_j`$ would give $`a(i+j+1)=\pi/2`$, which is excluded. So all these points are different. Each is a simple zero of $`D`$, because $`\sinh pt=\mp\sinh w`$ or $`\mp\sinh\bar w`$ is nonzero for $`\eta\gt 0`$, and the other factor equals $`\pm(\cosh w-\cosh\bar w)=\mp2i\sinh(p\eta)\sin(p\pi/2)\neq0`$. None is real, since $`\operatorname{Im}A_j=0`$ would give $`(2j+1)a=\pi/2`$. Let $`U=\{A_j,-B_j\}`$ and $`V=\{B_j,-A_j\}=-U`$ (points in the strip). Then $`U\cap V=\emptyset`$.

*Step 3. The solution.* Define

```math
\varphi_0=\int_{\mathbb R}G(t)e_t\,dt+2\pi i\sum_{P\in U,\ \operatorname{Im}P\lt 0}\operatorname{Res}_P(G)\,e_P-2\pi i\sum_{P\in V,\ \operatorname{Im}P\gt 0}\operatorname{Res}_P(G)\,e_P .\tag{2.8}
```

The sums are finite and run over $`2aj\lt d`$.

*Bounds.* For real $`t`$, $`|\cosh pt+\cosh w|\ge|\operatorname{Im}\cosh w|=\sinh(p\eta)|\sin(p\pi/2)|`$. For $`|t|\ge\eta+1`$ also $`|\cosh pt+\cosh w|\ge\cosh pt-\cosh p\eta\ge c\,e^{p|t|}`$. With Lemma 1(d)

```math
|G(t)|\le Ce^{-p|t|}\ (|t|\ge\eta+1),\qquad |G(t)|\le C\eta^{-2}e^{C\eta}\ (|t|\le\eta+1).\tag{2.9}
```

Since $`p\gt 2`$, $`\int_{\mathbb R}|G(t)|\cosh t\,dt\le C(e^\eta+\eta^{-1})^C`$. Also $`|e_t|\le e^{-\mu r\cos a}`$ for real $`t`$, and $`|\nabla e_t|\le2\mu\cosh t\,|e_t|`$. So the integral and its gradient are bounded on $`W_a`$, by $`C(e^\eta+\eta^{-1})^Ce^{-c\mu r}`$ and by $`\mu`$ times this. All derivatives exist for $`r\gt 0`$ up to $`\theta=0`$ and $`\theta=a`$, because $`e^{-\mu r\cos a\cosh t}`$ decays faster than any exponential of $`|t|`$. The same is true in a neighbourhood of these rays.

*Wall condition.* Since $`G`$ is even, $`\operatorname{Res}_{-P}G=-\operatorname{Res}_PG`$, and $`V=-U`$. So the coefficients of $`e_P`$ and $`e_{-P}`$ in (2.8) are equal. Hence $`\varphi_0`$ is even in $`\theta`$ near $`\theta=0`$ and $`\partial_\theta\varphi_0=0`$ there.

*Surface condition.* Let $`g(s)=F(s)e^{-\mu r\cosh s}`$, an odd meromorphic function in $`|\operatorname{Im}s|\lt \pi/2`$. By (2.2), $`\mu^{-1}(\frac1r\partial_\theta-T)\varphi_0`$ at $`\theta=a`$ equals

```math
I=\int_{\mathbb R-ia}g\,ds+2\pi i\sum_{P\in U,\operatorname{Im}P\lt 0}\operatorname{Res}_{P-ia}g-2\pi i\sum_{P\in V,\operatorname{Im}P\gt 0}\operatorname{Res}_{P-ia}g ,\tag{2.10}
```

where for $`P=A_0`$ and $`P=-B_0`$ the residue is that of $`(i\sinh s-\cosh\eta)G(s+ia)e^{-\mu r\cosh s}`$ at $`s=\pm\eta-i\pi/2`$. It is zero there, because $`i\sinh s=\cosh\eta`$ at these points and the pole is simple.

Let $`s`$ be a pole of $`g`$ with $`|\operatorname{Im}s|\lt \pi/2`$. By the two forms in (2.7), both $`s+ia`$ and $`s-ia`$ are poles of $`G`$. They have the same real part and differ by $`2ia`$. On the line $`\operatorname{Re}=\eta`$ the points $`A_j`$ form a chain with step $`2ia`$, so do the points $`B_j`$, and the two chains are disjoint modulo $`2ia`$, since $`A_i-B_j\in2ia\mathbb Z`$ is excluded as in Step 2 (it would give $`am=\pi/2`$ with an integer $`m`$). The same holds on $`\operatorname{Re}=-\eta`$. So $`s\pm ia`$ are both in $`U`$ or both in $`V`$. Let $`\mathcal S_U,\mathcal S_V`$ be the corresponding sets of poles of $`g`$. Then $`\mathcal S_V=-\mathcal S_U`$. Conversely, for $`P\in U`$ with $`\operatorname{Im}P\lt 0`$ and $`P\ne A_0,-B_0`$, and for $`P\in V`$ with $`\operatorname{Im}P\gt 0`$, the point $`s=P-ia`$ satisfies $`|\operatorname{Im}s|\lt \pi/2`$, and it is either a pole of $`g`$ of the same type or has residue zero. In terms of $`s`$ the condition $`\operatorname{Im}P\lt 0`$ is $`\operatorname{Im}s\lt -a`$, and $`\operatorname{Im}P\gt 0`$ is $`\operatorname{Im}s\gt -a`$. Poles in $`\mathcal S_U`$ with $`\operatorname{Im}s\lt -a`$ all arise in this way, and so do poles in $`\mathcal S_V`$ with $`\operatorname{Im}s\gt -a`$.
$`g`$ is odd, so $`\operatorname{Res}_{-s}g=\operatorname{Res}_sg`$. Therefore

```math
\sum_{\mathcal S_U,\operatorname{Im}s\lt -a}\operatorname{Res}g-\sum_{\mathcal S_V,\operatorname{Im}s\gt -a}\operatorname{Res}g=\sum_{\mathcal S_V,\operatorname{Im}s\gt a}\operatorname{Res}g-\sum_{\mathcal S_V,\operatorname{Im}s\gt -a}\operatorname{Res}g=-\sum_{\mathcal S_V,|\operatorname{Im}s|\lt a}\operatorname{Res}g .
```

There are no poles on $`\operatorname{Im}s=\pm a`$, since they would give real poles of $`G`$. For the integral, the substitution $`s\to-s`$ and oddness give $`\int_{\mathbb R-ia}g=-\int_{\mathbb R+ia}g`$. In $`|\operatorname{Im}s|\le a\lt \pi/2`$ the function $`g`$ decays faster than any exponential as $`|\operatorname{Re}s|\to\infty`$, by Lemma 1(c) with $`\tau=2a\lt a+\pi/2`$ and $`\operatorname{Re}\cosh s\ge\cos a\cosh\operatorname{Re}s`$. So

```math
\int_{\mathbb R-ia}g=\tfrac12\Big(\int_{\mathbb R-ia}g-\int_{\mathbb R+ia}g\Big)=\pi i\sum_{|\operatorname{Im}s|\lt a}\operatorname{Res}g=2\pi i\sum_{\mathcal S_V,|\operatorname{Im}s|\lt a}\operatorname{Res}g .
```

Adding, $`I=0`$.

*Form at infinity.* Let $`\rho=\operatorname{Res}_{A_0}G`$. Then $`\operatorname{Res}_{-B_0}G=-\operatorname{Res}_{B_0}G=-\bar\rho`$. By (2.3) the terms $`P=A_0,-B_0`$ of (2.8) are $`2\pi i(\rho e^{ikx}-\bar\rho e^{-ikx})e^{Ty}=-4\pi|\rho|\sin(kx+\arg\rho)e^{Ty}`$. From $`pA_0=w+i\pi`$ we get $`\cosh(pA_0/2)=i\sinh(w/2)`$, $`\sinh(pA_0)=-\sinh w`$, and the second factor of $`D`$ at $`A_0`$ is $`\cosh\bar w-\cosh w=2i\sinh(p\eta)\sin(p\pi/2)`$. Hence

```math
\rho=G_0(\eta-id)\,\frac{i\sinh(w/2)}{-p\sinh w\cdot2i\sinh(p\eta)\sin(p\pi/2)}=\frac{-G_0(\eta-id)}{4p\cosh(w/2)\sinh(p\eta)\sin(p\pi/2)} .\tag{2.11}
```

Since $`w/2=x_\eta-iy_a`$, (2.6) and (2.11) give $`\arg\rho\equiv\psi_a(\eta)`$ mod $`\pi`$. Lemma 1(c) gives $`|\rho|\ge ce^{-C\eta}`$.

*Other residue terms.* For $`P=\pm A_j,\pm B_j`$ with $`2aj\lt d`$, the numbers $`|\operatorname{Res}_PG|`$ are at most $`C(e^\eta+\eta^{-1})^C`$, by the same formulas, Lemma 1(c), $`|\sinh w|\ge\sinh p\eta`$ and Step 2. For the terms other than $`A_0,-B_0`$, $`\operatorname{Im}P\in[-(d-2a),d]`$ (with the lower end present only if $`2a\lt d`$), so $`\operatorname{Im}P-\theta\in[-(\pi/2-2a),d]`$ or $`\operatorname{Im}P-\theta\in[-a,d]`$. The cosine is at least $`c\gt 0`$ and $`|e_P|\le e^{-cTr}`$, with gradient at most $`CTe^{-cTr}`$. Now $`\varphi=\varphi_0/(-4\pi|\rho|)`$, up to sign, satisfies (2.5). It is real because $`\overline{\varphi_0}=\varphi_0`$, by $`G(\bar t)=\overline{G(t)}`$, $`\overline{e_t}=e_{-\bar t}`$, evenness of $`G`$ and $`-\overline U=U`$: the terms $`P`$ and $`-\bar P`$ are conjugate, as in the case $`A_0,-B_0`$. $`\square`$

**Lemma 3 (edge waves, Ursell type).** Let $`n\ge0`$ with $`(2n+1)a\lt \pi/2`$, $`S_n=\sin((2n+1)a)`$ and $`\mu=T/S_n\gt T`$. Put $`c_0=1`$ and $`c_j=-c_{j-1}\frac{S_n-\sin((2j-1)a)}{S_n+\sin((2j-1)a)}`$ for $`1\le j\le n`$. Then

```math
\varphi=\sum_{j=-n}^nc_{|j|}\exp(-\mu r\cos(2ja-\theta))
```

is a nonzero solution of (2.1), and $`|\varphi|+T^{-1}|\nabla\varphi|\le Ce^{-cTr}`$.

*Proof.* $`\varphi`$ is even in $`\theta`$. On $`\theta=a`$, $`\frac1r\partial_\theta\exp(-\mu r\cos(2ja-\theta))=-\mu\sin((2j-1)a)\exp(-\mu r\cos((2j-1)a))`$. The indices $`j`$ and $`1-j`$ ($`1\le j\le n`$) have the same exponential at $`\theta=a`$. Their sum in $`\frac1r\partial_\theta\varphi-T\varphi`$ has the factor $`-\mu[c_j(\sin((2j-1)a)+S_n)+c_{j-1}(-\sin((2j-1)a)+S_n)]=0`$. The remaining index $`j=-n`$ gives $`\mu\sin((2n+1)a)-T=0`$. For $`|j|\le n`$ and $`0\le\theta\le a`$, $`|2ja-\theta|\le(2n+1)a\lt \pi/2`$, which gives decay. The exponentials are different, so $`\varphi\neq0`$. $`\square`$

**Lemma 4 (the phase).** Let $`s_a=1`$ if $`a`$ is a threshold angle and $`s_a=0`$ otherwise.
(a) $`\psi_a(0)=\pi(n_a+\frac12s_a)`$ and $`\lim_{\eta\to\infty}\psi_a(\eta)=\frac{\pi^2}{8a}+\frac\pi4`$.
(b) $`\psi_a\in C^\infty([0,\infty))`$ and $`|\psi_a'(\eta)|+|\psi_a''(\eta)|\le Ce^{-2\eta}`$.
(c) $`\Theta_a'=0`$ for threshold angles. Otherwise $`\Theta_a'(\eta)=\dfrac p2\cdot\dfrac{\sin2y_a}{\cosh p\eta+\cos2y_a}=-\dfrac p2\operatorname{Im}\tanh\dfrac{p(\eta-i\pi/2)}2`$.

*Proof.* (a) $`J_a(0)=0`$. $`K_a`$ is even, smooth and integrable, so $`J_a(\eta)\to\frac\pi2K_a(0)=\frac\pi2(\frac\pi{2a}-1)`$. The limit of $`\psi_a`$ is $`\frac{\pi^2}{4a}-\frac{\pi^2}{8a}+\frac\pi4`$. Next, $`\cosh(x-iy)=\cosh x\cos y-i\sinh x\sin y`$. If $`\cos y_a\ne0`$, then $`1/\cosh(x-iy_a)`$ has argument in the open quadrant (or on the half axis) of $`e^{iy_a}`$ for all $`x\gt 0`$, and tends to the real direction $`\operatorname{sign}\cos y_a`$ as $`x\to0`$. So $`\Theta_a(0)=\pi m`$ with $`m`$ the integer nearest to $`y_a/\pi=\pi/(4a)`$. Now $`(2n+1)a\lt \pi/2`$ means $`n+\frac12\lt y_a/\pi`$, and the number of such $`n\ge0`$ is this nearest integer. So $`m=n_a`$. If $`\cos y_a=0`$ then $`y_a/\pi=n+\frac12`$ with $`(2n+1)a=\pi/2`$, so $`a`$ is a threshold angle with $`n_a=n`$, and $`\Theta_a\equiv y_a=\pi(n_a+\frac12)`$.

(c) For $`\cos y_a\neq0`$, $`\Theta_a=\pi n_a+\arctan(\tanh x_\eta\tan y_a)`$. Differentiate and use $`2(\cosh^2x\cos^2y+\sinh^2x\sin^2y)=\cosh2x+\cos2y`$. The second form is $`\tanh(x-iy)=\frac{\sinh2x-i\sin2y}{\cosh2x+\cos2y}`$.

(b) If $`a`$ is not a threshold angle then $`\cos2y_a\gt -1`$, and (c) shows that $`\Theta_a'`$ is smooth on $`[0,\infty)`$ and, with its derivatives, $`O(e^{-p\eta})`$, $`p\ge2`$. Next, $`J_a'(\eta)=\int_{\mathbb R}e^{2i\eta\xi}K_a(\xi)d\xi`$. $`K_a=O(e^{-2a|\operatorname{Re}\xi|})`$ on horizontal lines away from poles. Its poles in $`\operatorname{Im}\xi\gt 0`$ are among $`i,3i,\dots`$ and $`ip,2ip,\dots`$ with $`p\ge2`$. ($`\xi=0`$ is regular. For $`a=\pi/2`$ $`K_a=0`$.) Shift the line to $`\operatorname{Im}\xi=3/2`$. Only the simple pole $`\xi=i`$ is crossed. So $`J_a'(\eta)=\kappa e^{-2\eta}+O(e^{-3\eta})`$ with a constant $`\kappa`$, and the same holds after differentiation in $`\eta`$. $`J_a`$ is smooth because $`K_a`$ decays exponentially. $`\square`$

---

## 3. The planar operator

Let $`A_T`$ be the self-adjoint operator in $`L^2(\Sigma)`$ of the form $`q_T[u]=\int_\Sigma|\nabla u|^2-T\int_S|u|^2`$, $`u\in H^1(\Sigma)`$. The trace inequality on Lipschitz domains gives $`T\int_S|u|^2\le\frac12\|\nabla u\|^2+C_1T^2\|u\|^2`$ for $`T\ge1`$. So with $`D_T=C_2T^2`$

```math
q_T[u]+D_T\|u\|^2\ge\tfrac12\|u\|_{H^1}^2 .\tag{3.1}
```

The spectrum is discrete. Let $`\lambda_1(T)\le\lambda_2(T)\le\dots`$ be the eigenvalues. Each $`\lambda_i(T)`$ is nonincreasing in $`T`$ by min-max. Let $`J(T)`$ be the number of negative ones, and $`\mu_i=\sqrt{-\lambda_i}`$ for $`i\le J(T)`$.

**Lemma 5.** $`N(T)=\sum_{i=1}^{J(T)}\lceil M\mu_i/\pi\rceil`$, and $`J(T)`$ is the number of planar sloshing eigenvalues of $`\Sigma`$ below $`T`$.

*Proof.* By min-max for the sloshing problem, $`N(T)`$ is the maximal dimension of a subspace of $`H^1(\Omega)`$ on which $`\int_\Omega|\nabla U|^2-T\int_\Gamma U^2`$ is negative definite. (If $`V`$ is such a subspace, the trace map is injective on $`V`$, and the Rayleigh quotient is below $`T`$ on $`V`$. Conversely take the span of the eigenfunctions with $`\sigma\lt T`$, on which the form is $`\sum(\sigma_j-T)c_j^2`$ for traces orthonormal in $`L^2(\Gamma)`$.) The functions $`\cos(m\pi z/M)`$, $`m\ge0`$, are orthogonal and complete in $`z`$, and the form splits into the forms $`q_T[u]+(m\pi/M)^2\|u\|^2`$ up to positive factors. So $`N(T)=\sum_{m\ge0}\#\{i:\lambda_i(T)\lt -(m\pi/M)^2\}=\sum_i\#\{m\ge0:m\pi/M\lt \mu_i\}`$, and $`\#\{m\ge0:m\lt z\}=\lceil z\rceil`$ for $`z\gt 0`$. The same argument without $`z`$ gives the second statement. $`\square`$

**Theorem 6 (Levitin, Parnovski, Polterovich, Sher, arXiv 1709.01891v5, Theorem 1.1 and Proposition 1.3).** Let $`\sigma_1\le\sigma_2\le\dots`$ be the planar sloshing eigenvalues of $`\Sigma`$, $`\sigma_1=0`$. Then $`\sigma_jL=\pi(j-\frac12)-\frac{\pi^2}8(\frac1\alpha+\frac1\beta)+o(1)`$ as $`j\to\infty`$.

Theorem 1.1 there is for $`0\lt \alpha,\beta\lt \pi/2`$ on simply connected Lipschitz domains with walls that are $`C^1`$ near the corners. Proposition 1.3 gives the same formula if one or both angles are $`\pi/2`$, under a local John condition at the right-angled corner. A straight vertical wall near the corner satisfies this condition. (Proposition 1.3 reads $`\pi(j-\frac34)-\frac{\pi^2}{8\beta}`$ for $`\alpha=\pi/2\gt \beta`$, which is the formula above at $`\alpha=\pi/2`$. For $`\alpha=\beta=\pi/2`$ the formula gives the known $`\pi(j-1)`$.)

Put

```math
X(T)=\frac{LT}\pi+\frac12+\frac\pi8\Big(\frac1\alpha+\frac1\beta\Big).
```

By Theorem 6, $`\sigma_j\lt T`$ is the same as $`j+o(1)\lt X(T)`$. So for each $`\delta_0\gt 0`$ there is $`T(\delta_0)`$ such that

```math
J(T)=\lceil X(T)\rceil-1\ \text{ if }\operatorname{dist}(X(T),\mathbb Z)\ge\delta_0,\ T\ge T(\delta_0),\qquad |J(T)-X(T)|\le2\ \text{ for all large }T.\tag{3.2}
```

---

## 4. Predicted levels

Let $`\Psi(\eta)=\psi_\alpha(\eta)+\psi_\beta(\eta)`$ and $`\Phi(\kappa)=\Psi(\operatorname{artanh}\kappa)`$ for $`0\le\kappa\lt 1`$. Since $`d/d\kappa=\cosh^2\eta\,d/d\eta`$ and $`1-\kappa^2=\cosh^{-2}\eta`$, Lemma 4(b) gives

```math
|\Phi'(\kappa)|\le C,\qquad|\Phi''(\kappa)|\le\frac C{1-\kappa}.\tag{4.1}
```

$`\Phi`$ extends continuously to $`\kappa=1`$, with $`\Phi(1)=\frac{\pi^2}8(\frac1\alpha+\frac1\beta)+\frac\pi2`$. Put $`\nu(k)=\frac1\pi(Lk+\Phi(k/T))`$ for $`0\le k\le T`$. For $`T`$ large $`\nu`$ is increasing with $`\nu'=\frac L\pi+O(1/T)`$. By Lemma 4(a) its range is $`[\nu_0,X(T)]`$, where

```math
\nu_0=n_\alpha+n_\beta+\tfrac12(s_\alpha+s_\beta),\qquad \nu(T)=X(T).
```

Let $`k(\cdot)`$ be the inverse function.

**Predicted levels at $`T`$:**
* edge levels $`-T^2/\sin^2((2n+1)\alpha)`$ for $`0\le n\lt n_\alpha`$, and $`-T^2/\sin^2((2n+1)\beta)`$ for $`0\le n\lt n_\beta`$,
* surface levels $`k(n)^2-T^2`$ for the integers $`n`$ with $`\nu_0\lt n\lt X(T)`$, and also $`n=\nu_0`$ (that is $`k=0`$) if both angles are threshold angles.

**Lemma 7.** (a) The number of predicted levels is $`P(T)=\lceil X(T)\rceil-1`$.
(b) For large $`T`$: every surface level with $`k\ne0`$ has $`k\ge c`$. Consecutive values of $`k(n)`$ differ by $`\pi/L+O(1/T)`$. Different surface levels differ by at least $`c`$. Edge levels are below $`-(1+c)T^2`$ and surface levels are at or above $`-T^2`$. Two edge levels of the same corner, and two edge levels of different corners that are not equal, differ by at least $`cT^2`$.

*Proof.* (a) Let $`m=n_\alpha+n_\beta`$, the number of edge levels. The integers $`n\lt X`$ allowed for surface levels are those with $`n\ge m+1`$ in all cases: for $`s_\alpha+s_\beta=0`$ they satisfy $`n\gt m`$, for $`s_\alpha+s_\beta=1`$ they satisfy $`n\gt m+\frac12`$, and for $`s_\alpha+s_\beta=2`$ they satisfy $`n\ge m+1`$. So there are $`\lceil X\rceil-1-m`$ of them.
(b) $`\nu_0\in\frac12\mathbb Z`$, so $`n-\nu_0\ge\frac12`$ for $`k(n)\neq0`$, and $`k(n)\ge(\pi/L-C/T)/2`$. The spacing follows from $`\nu'`$. If $`k'\gt k`$ are consecutive then $`k'^2-k^2=(k'-k)(k'+k)\ge c`$. The rest is clear from the formulas, since $`\sin((2n+1)a)\lt 1`$ takes different values for different $`n\lt n_a`$. $`\square`$

---

## 5. Trial functions

Choose $`h\gt 0`$ so small that $`Q=\{-h\lt y\lt 0,\ -y\cot\alpha\lt x\lt L+y\cot\beta\}`$ is contained in $`\Sigma`$, that $`\partial Q\cap\partial\Sigma`$ is $`\overline S`$ together with the two slanted sides of $`Q`$, and that $`h\cot\alpha,\ h\cot\beta\lt L/6`$. This is possible because $`\Sigma`$ is below $`S`$ near $`S`$, has straight walls near the endpoints, and $`\overline S`$ is compact. Let $`\zeta(y)`$ be smooth, $`\zeta=1`$ for $`y\ge-h/2`$ and $`\zeta=0`$ for $`y\le-3h/4`$. Let $`\chi_\alpha(x)+\chi_\beta(x)=1`$ be smooth with $`\chi_\alpha=1`$ for $`x\le L/3`$ and $`\chi_\alpha=0`$ for $`x\ge2L/3`$.

Let $`\varphi_\alpha`$ be a solution of Proposition 2 or Lemma 3 in the wedge at the left corner, and $`\varphi_\beta`$ the same at the right corner, in the reflected coordinate $`L-x`$. Each satisfies the weak identity

```math
\int_{W}(\nabla\varphi\cdot\nabla g+\mu^2\varphi g)=T\int_{\text{surface}}\varphi g\qquad\text{for all }g\in H^1(W)\text{ with bounded support.}\tag{5.1}
```

Indeed for smooth $`g`$ integrate by parts in $`r\gt \epsilon`$. The arc $`r=\epsilon`$ contributes $`O(\epsilon)`$ because $`\nabla\varphi`$ is bounded. Then use density.

**Proposition 8.** For every $`A\gt 0`$ there is $`C_0`$ such that for $`T`$ large and every predicted level $`e=-\mu^2`$ with $`\mu\ge C_0\log T`$ there is $`u\in H^1(\Sigma)`$ with $`\|u\|=1`$ and

```math
|q_T(u,\phi)-e\,(u,\phi)|\le T^{-A}\|\phi\|_{H^1(\Sigma)}\qquad\text{for all }\phi\in H^1(\Sigma).\tag{5.2}
```

If an edge level of the left corner equals an edge level of the right corner, there are two such functions with inner product $`O(T^{-A})`$.

*Proof.* *Surface levels.* Let $`n`$ and $`k=k(n)`$ be given, $`\eta=\operatorname{artanh}(k/T)`$. Then $`\mu=T/\cosh\eta`$. By Lemma 7(b) $`\eta\ge ck/T\ge c/T`$, or $`k=0`$ and both angles are threshold angles. Also $`e^\eta\le2T/\mu\le2T`$. So Proposition 2 applies at both corners, and $`|R|+T^{-1}|\nabla R|\le CT^Ce^{-c\mu r}`$ for both remainders. Let $`w_\alpha=\sin(kx+\psi_\alpha)e^{Ty}`$ and $`w_\beta=\sin(k(L-x)+\psi_\beta)e^{Ty}`$. From $`kL+\psi_\alpha+\psi_\beta=\pi n`$ we get $`w_\beta=(-1)^{n+1}w_\alpha`$. Put $`\tilde\varphi_\beta=(-1)^{n+1}\varphi_\beta`$ and

```math
v=\chi_\alpha\varphi_\alpha+\chi_\beta\tilde\varphi_\beta,\qquad \tilde u=\zeta v\ \text{ on }Q,\qquad\tilde u=0\ \text{ elsewhere.}
```

For $`\phi\in H^1(\Sigma)`$ the function $`\zeta\chi_\alpha\phi`$ on $`Q`$, extended by zero, is in $`H^1`$ of the left wedge with bounded support, since for $`y\gt -h`$ the right side of $`Q`$ has $`x\gt 5L/6`$. By (5.1) for $`\varphi_\alpha`$ with $`g=\zeta\chi_\alpha\phi`$ and for $`\tilde\varphi_\beta`$ with $`g=\zeta\chi_\beta\phi`$,

```math
q_T(\tilde u,\phi)+\mu^2(\tilde u,\phi)=\int_Q\Big(\varphi_\alpha\nabla(\zeta\chi_\alpha)+\tilde\varphi_\beta\nabla(\zeta\chi_\beta)\Big)\cdot\nabla\phi-\int_Q\phi\Big(\nabla\varphi_\alpha\cdot\nabla(\zeta\chi_\alpha)+\nabla\tilde\varphi_\beta\cdot\nabla(\zeta\chi_\beta)\Big).
```

Since $`\chi_\beta'=-\chi_\alpha'`$, the terms with $`\zeta\chi_\alpha'`$ contain only $`\varphi_\alpha-\tilde\varphi_\beta=R_\alpha-(\pm R_\beta)`$ on $`L/3\le x\le2L/3`$, where both distances to the corners are at least $`L/3`$. The terms with $`\zeta'`$ live on $`-3h/4\le y\le-h/2`$, where $`e^{Ty}\le e^{-hT/2}`$ and both distances are at least $`h/2`$. So the right side is at most $`CT^{C}e^{-c\mu}\|\phi\|_{H^1}`$, and $`\mu\ge C_0\log T`$ makes it at most $`T^{-A-2}\|\phi\|_{H^1}`$ if $`C_0`$ is large.
*Norm.* On $`L/3\le x\le2L/3`$, $`-1/T\le y\le0`$, $`\tilde u=w_\alpha+O(T^{-A})`$. The integral of $`\sin^2(kx+\psi)`$ over an interval of length $`L/3`$ is bounded below uniformly in $`\psi`$ and $`k\ge c`$. For $`k=0`$ in the double threshold case $`\sin^2\psi_\alpha(0)=1`$. So $`\|\tilde u\|^2\ge c/T`$, and $`u=\tilde u/\|\tilde u\|`$ satisfies (5.2).
*Edge levels.* Take $`\tilde u=\zeta\chi_\alpha\varphi_\alpha`$ with $`\varphi_\alpha`$ from Lemma 3. The same computation gives an error $`CTe^{-cT}\|\phi\|_{H^1}`$, because all cutoff gradients are supported at distance at least $`c`$ from the corner. $`\varphi_\alpha`$ is a fixed nonzero function of $`Tr`$ and $`\theta`$, so $`\|\tilde u\|\ge c/T`$. Functions from different corners have inner product $`O(T^Ce^{-cT})`$. $`\square`$

**Lemma 9.** Let $`e\in[-D_T/2,0]`$, $`0\lt \delta\le1`$, and let $`u_1,\dots,u_m`$, $`m\le2`$, be unit vectors with $`|(u_1,u_2)|\le1/100`$ that satisfy (5.2) with $`\varepsilon`$ in place of $`T^{-A}`$. If $`400D_T\varepsilon^2\le\delta^2`$, then $`A_T`$ has at least $`m`$ eigenvalues in $`[e-\delta,e+\delta]`$.

*Proof.* Enlarge $`C_2`$ so that all predicted levels are at least $`-D_T/2`$ and $`D_T\ge2`$. Let $`a_i`$ be the coordinates of a vector $`u`$ satisfying (5.2) in an orthonormal eigenbasis. The functional in (5.2) is $`\phi\mapsto\sum(\lambda_i-e)a_i\phi_i`$. By (3.1) its norm with respect to $`(q_T+D_T)^{1/2}`$ gives $`\sum_i\frac{(\lambda_i-e)^2}{\lambda_i+D_T}a_i^2\le2\varepsilon^2`$. For $`|\lambda_i-e|\gt \delta`$, $`\frac{(\lambda_i-e)^2}{\lambda_i+D_T}\ge\frac{\delta^2}{2D_T}`$: with $`z=\lambda_i-e`$ and $`E=e+D_T\in[D_T/2,D_T]`$ the quotient $`z^2/(z+E)`$ is increasing in $`z\gt 0`$, so it is at least $`\delta^2/(\delta+E)`$, and for $`-E\lt z\lt 0`$ it is at least $`z^2/E`$. So the part of $`u`$ outside the spectral subspace of $`[e-\delta,e+\delta]`$ has squared norm at most $`4D_T\varepsilon^2/\delta^2\le1/100`$. For $`m=2`$ and $`u=b_1u_1+b_2u_2`$, $`\|u\|^2\ge0.99(b_1^2+b_2^2)`$, and the outside part has norm at most $`(|b_1|+|b_2|)/10\le\sqrt{2(b_1^2+b_2^2)}/10\lt \|u\|`$. So the spectral projection is injective on the span. $`\square`$

---

## 6. No level is missed

Fix $`A=5`$ and $`\delta=T^{-3}`$. Let $`C_0`$ be the constant of Proposition 8. Let $`e_1(T)\le\dots\le e_{p(T)}(T)`$ be the predicted levels with $`\mu\ge C_0\log T`$, with multiplicity. A predicted level that is left out has $`T-k\le C\log^2T/T`$, so by Lemma 7(b) at most one is left out, the top one. So $`P(T)-1\le p(T)\le P(T)`$. If $`\operatorname{dist}(X(T),\mathbb Z)\ge\frac18`$ then $`T-k(n)\ge c`$ for all $`n\lt X(T)`$, all $`\mu\ge c\sqrt T`$, and $`p(T)=P(T)`$.

By Lemma 7(b), Proposition 8 and Lemma 9, for large $`T`$ the intervals $`[e_i-\delta,e_i+\delta]`$ of different predicted values are disjoint, and each contains at least as many eigenvalues as its multiplicity. In particular

```math
\lambda_i(T)\le e_i(T)+\delta\quad(i\le p(T)),\qquad J(T)\ge p(T).\tag{6.1}
```

**Proposition 10.** For all large $`T`$,

```math
|\lambda_i(T)-e_i(T)|\le2T^{-3}\ \ (1\le i\le p(T)),\qquad J(T)-p(T)\le C,\qquad \lambda_i(T)\ge-CT\ \ (i\gt p(T)).
```

*Proof.* The bound on $`J-p`$ follows from (3.2) and Lemma 7(a). Let $`\epsilon=\pi/(4L)`$. On $`[T,T+\epsilon]`$ the function $`X`$ runs through an interval of length $`\frac14`$. So there is $`T_+`$ in this interval with $`\operatorname{dist}(X(T_+),\mathbb Z)\ge\frac18`$. At $`T_+`$, by (3.2) and Lemma 7(a), $`J(T_+)=\lceil X(T_+)\rceil-1=P(T_+)=p(T_+)`$. The disjoint intervals at $`T_+`$ already contain $`p(T_+)`$ negative eigenvalues, so they contain all of them, each with exactly its multiplicity, and

```math
|\lambda_i(T_+)-e_i(T_+)|\le T_+^{-3}\quad(i\le p(T_+)),\qquad\lambda_i(T_+)\ge0\quad(i\gt p(T_+)).\tag{6.2}
```

Suppose that $`\lambda_i(T)\lt e_i(T)-2\delta`$ for some $`i\le p(T)`$. Let $`i_0\le i`$ be the smallest index with $`e_{i_0}=e_i`$. The interval $`(-\infty,e_i-2\delta)`$ contains at least $`i\ge i_0`$ eigenvalues. For $`j\ge i`$ such that $`e_j\lt e_{j+1}`$ or $`j=p(T)`$, the intervals around $`e_{i_0},\dots,e_j`$ are disjoint from it and contain at least $`j-i_0+1`$ further eigenvalues. So

```math
\lambda_{j+1}(T)\le e_j(T)+\delta .\tag{6.3}
```

For large $`T`$ there is a surface level with $`k\in[T/2,3T/4]`$. Let $`j_*`$ be its index, and put $`j=\max(i,j_*)`$. Surface levels are above edge levels, simple, and increasing in $`k`$. So $`e_j(T)`$ is a surface level with some $`k(n)=k\ge T/2`$, and (6.3) holds for it. By monotonicity in $`T`$,

```math
\lambda_{j+1}(T_+)\le\lambda_{j+1}(T)\le e_j(T)+\delta\lt 0 .\tag{6.4}
```

By (6.2) $`j+1\le p(T_+)`$. The number of edge levels and the first surface index are the same at $`T`$ and $`T_+`$. So $`e_{j+1}(T_+)=k_+^2-T_+^2`$, where $`k_+`$ belongs to the integer $`n+1`$ at $`T_+`$. From $`Lk+\Phi(k/T)=\pi n`$, $`Lk_++\Phi(k_+/T_+)=\pi(n+1)`$, $`|\Phi'|\le C`$ and $`|k_+/T_+-k/T|\le(|k_+-k|+\epsilon)/T`$ we get $`k_+-k\ge\pi/L-C/T`$. Hence

```math
e_{j+1}(T_+)-e_j(T)=k_+^2-k^2-(T_+^2-T^2)\ge2k\Big(\frac\pi L-\frac CT\Big)-2\epsilon T-\epsilon^2\ge\frac{\pi T}L-\frac{\pi T}{2L}-C\gt 1
```

for large $`T`$. With (6.2) this contradicts (6.4). So $`\lambda_i\ge e_i-2\delta`$ for all $`i\le p(T)`$, and (6.1) gives the other side.

For $`i\gt p(T)`$, $`\lambda_i\ge\lambda_{p(T)}\ge e_{p(T)}-2\delta`$. This top level has $`T-k\le C`$ by the spacing of the $`k(n)`$ and $`\nu(T)=X(T)`$. So $`e_{p(T)}\ge-CT`$. $`\square`$

This argument uses only the $`o(1)`$ in Theorem 6. No rate is needed. This matters for angles close to $`\pi/2`$, where the known rate is slow.

---

## 7. A sum over a sawtooth

Let $`s(x)=\lceil x\rceil-x-\frac12`$. It has period one and mean zero, and $`|s|\le\frac12`$.

**Lemma 11 (van der Corput, explicit form).** Let $`F`$ be real and $`C^2`$ on an interval $`I`$ of length $`\ell`$, $`F''`$ of one sign, $`\lambda\le|F''|\le C\lambda`$ with $`0\lt \lambda\le1`$ and $`C\ge1`$. Then

```math
\Big|\sum_{n\in I\cap\mathbb Z}s(F(n))\Big|\le16\,(C\,\ell\lambda^{1/3}+\lambda^{-1/2}).
```

*Proof.* Write $`\mathrm e(x)=e^{2\pi ix}`$.

*Step 1.* If $`f'`$ is continuous and monotone on an interval and has distance at least $`\Delta\in(0,\frac12]`$ from $`\mathbb Z`$ there, then $`|\sum\mathrm e(f(n))|\le2/\Delta`$ over the integers of the interval. Let these be $`n_a,\dots,n_b`$. If $`n_a=n_b`$ the claim is clear. Otherwise let $`g_n=f(n+1)-f(n)=\int_0^1f'(n+t)dt`$ for $`n_a\le n\lt n_b`$. It is monotone in $`n`$. By continuity $`f'`$ stays in one interval $`[j+\Delta,j+1-\Delta]`$, and so does $`g_n`$. Then $`\mathrm e(f(n))=b_n(\mathrm e(f(n))-\mathrm e(f(n+1)))`$ with $`b_n=(1-\mathrm e(g_n))^{-1}=\frac12(1+i\cot\pi g_n)`$. Here $`|b_n|=\frac1{2|\sin\pi g_n|}\le\frac1{4\Delta}`$, and the total variation of $`b_n`$ is at most $`\cot(\pi\Delta)\le\frac1{\pi\Delta}`$. Summation by parts gives at most $`\frac2{4\Delta}+\frac1{\pi\Delta}`$ for $`n\lt n_b`$. The last term adds $`1\le\frac1{2\Delta}`$. The total is at most $`2/\Delta`$.

*Step 2.* If $`f''`$ has one sign and $`\Lambda\le|f''|\le C\Lambda`$ on an interval of length $`\ell`$, then

```math
\Big|\sum\mathrm e(f(n))\Big|\le5C\ell\Lambda^{1/2}+15\Lambda^{-1/2}+1 .
```

For $`\Lambda\ge\frac14`$ this is trivial, since there are at most $`\ell+1\le2\ell\Lambda^{1/2}+1`$ terms. Let $`\Lambda\lt \frac14`$ and $`\Delta=\Lambda^{1/2}\lt \frac12`$. $`f'`$ is monotone and its range has length $`\varrho\le C\Lambda\ell`$. At most $`\varrho+2`$ integers are closer than $`\Delta`$ to this range. For each of them the set where $`f'`$ is closer than $`\Delta`$ to it is an interval of length at most $`2\Delta/\Lambda`$, with at most $`2\Delta/\Lambda+1`$ integers. At most $`\varrho+3`$ intervals remain, and Step 1 applies to each. Since $`\Delta/\Lambda=1/\Delta=\Lambda^{-1/2}`$ and $`1\le\frac12\Lambda^{-1/2}`$, the total is at most $`(\varrho+3)(2+\frac12+2)\Lambda^{-1/2}\le5(C\Lambda\ell+3)\Lambda^{-1/2}`$.

*Step 3.* For $`h\ge0`$, $`s(x+h)\ge s(x)-h`$, because $`s`$ has slope $`-1`$ and upward jumps. Let $`\delta=\lambda^{1/3}\le1`$ and let $`\kappa_\delta`$ be the convolution square of $`\delta^{-1}1_{[0,\delta]}`$, a probability density on $`[0,2\delta]`$. Then $`s(x)\le2\delta+\int s(x+h)\kappa_\delta(h)dh`$ and $`s(x)\ge-2\delta+\int s(x-h)\kappa_\delta(h)dh`$. Both integrals are continuous functions of period one. Their Fourier coefficients vanish at $`m=0`$ and are at most $`\frac1{2\pi|m|}\min(1,(\pi m\delta)^{-2})`$ in modulus for $`m\ne0`$. So the Fourier series converge absolutely to them. Put $`B=1/(\pi\delta)`$. By Step 2 with $`f=mF`$ and $`\Lambda=m\lambda`$, and since $`I`$ has at most $`\ell+1`$ integers,

```math
\Big|\sum_{n\in I}s(F(n))\Big|\le2\delta(\ell+1)+\frac1\pi\sum_{m\ge1}\frac1m\min\Big(1,\frac{B^2}{m^2}\Big)\big[5C\ell(m\lambda)^{1/2}+15(m\lambda)^{-1/2}+1\big].
```

The three sums are bounded as follows, by comparison with integrals. If $`B\ge1`$, then $`\sum m^{-1/2}\min(1,B^2/m^2)\le2B^{1/2}+B^{-1/2}+\frac23B^{1/2}\le3.7B^{1/2}`$. If $`B\lt 1`$ it is at most $`1.4B^2\le3.7B^{1/2}`$. In both cases it is at most $`2.1\,\delta^{-1/2}`$. Next, $`\sum m^{-3/2}\le2.62`$. Last, $`\sum m^{-1}\min(1,B^2/m^2)\le2.5+\log(1/\delta)`$, and $`\log(1/\delta)=\frac13\log(1/\lambda)\le\frac14\lambda^{-1/2}`$. With $`\lambda^{1/2}\delta^{-1/2}=\lambda^{1/3}`$ and $`1\le\lambda^{-1/2}`$ the right side is at most

```math
\Big(2+\frac{10.5\,C}\pi\Big)\ell\lambda^{1/3}+\Big(2+\frac{39.3+2.75}\pi\Big)\lambda^{-1/2}\le16\,(C\ell\lambda^{1/3}+\lambda^{-1/2}).\qquad\square
```

---

## 8. Summation

Let $`f(\nu)=\frac M\pi\mu(k(\nu))`$ with $`\mu(k)=\sqrt{T^2-k^2}`$, for $`\nu_0\le\nu\le X=X(T)`$. Let $`\mathcal N`$ be the set of integers $`n\lt X`$ of the surface levels.

**Reduction.** By Lemma 5 and Proposition 10,

```math
N(T)=\sum_{i\le p(T)}\Big\lceil\frac M\pi\mu_i\Big\rceil+O(\sqrt T),\qquad |\mu_i-\sqrt{-e_i}|\le2T^{-3},
```

since at most $`C`$ further levels have $`\mu_i\le C\sqrt T`$. (For $`a,b\gt 0`$ with $`b\ge1`$, $`|a-b|\le|a^2-b^2|`$.) An edge level contributes $`\frac{MT}{\pi\sin((2n+1)a)}+O(1)`$. A predicted level that was left out contributes $`O(\log T)`$ to the sums below. So

```math
N(T)=\frac{MT}\pi(E_\alpha+E_\beta)+\sum_{n\in\mathcal N}\lceil f(n)+\varepsilon_n\rceil+O(\sqrt T),\qquad E_a=\sum_{n\lt n_a}\frac1{\sin((2n+1)a)},\quad|\varepsilon_n|\le\varepsilon:=CT^{-3}.\tag{8.1}
```

The middle sum lies between $`\sum\lceil f(n)-\varepsilon\rceil`$ and $`\sum\lceil f(n)+\varepsilon\rceil`$, and

```math
\sum_{n\in\mathcal N}\lceil f(n)\pm\varepsilon\rceil=\sum_{n\in\mathcal N}f(n)+\tfrac12\#\mathcal N+\sum_{n\in\mathcal N}s(f(n)\pm\varepsilon)+O(1).\tag{8.2}
```

**Derivatives of $`f`$.** $`k'(\nu)=\pi/(L+\Phi'(\kappa)/T)=\frac\pi L+O(1/T)`$ with $`\kappa=k/T`$. Also $`k''=-\pi^{-1}T^{-2}\Phi''(\kappa)k'^3=O(T^{-2}(1-\kappa)^{-1})=O(\mu^{-2})`$, by (4.1) and $`1-\kappa\ge\mu^2/(2T^2)`$. With $`\mu'(k)=-k/\mu`$ and $`\mu''(k)=-T^2/\mu^3`$,

```math
f''=\frac M\pi\Big[-\frac{T^2}{\mu^3}k'^2-\frac k\mu k''\Big]=-\frac M\pi\frac{T^2}{\mu^3}\Big[\frac{\pi^2}{L^2}+O\Big(\frac1T\Big)\Big],\tag{8.3}
```

because $`\frac k\mu|k''|\le CT\mu^{-3}`$. So for large $`T`$ $`f`$ is concave, it is decreasing, and $`c\,T^2/\mu^3\le-f''\le C\,T^2/\mu^3`$.

**The sawtooth sum is $`O(T^{2/3})`$.** Split $`\mathcal N`$ by $`m\le\mu(k(n))\lt 2m`$ with $`m=2^{-i}T`$. Since $`T-k\le\mu^2/T`$, such a block is contained in an interval of length $`\ell\le Cm^2/T`$. On it $`-f''`$ is comparable to $`\lambda=c\,T^2/m^3`$. For $`m\ge C_3T^{2/3}`$ we have $`\lambda\le1`$, and Lemma 11 for $`f\pm\varepsilon`$ gives at most $`C(m^2T^{-1}T^{2/3}m^{-1}+m^{3/2}T^{-1})=C(mT^{-1/3}+m^{3/2}T^{-1})`$. The sum over dyadic $`m\le T`$ is $`O(T^{2/3}+T^{1/2})`$. The $`n`$ with $`\mu\le CT^{2/3}`$ have $`T-k\le CT^{1/3}`$, so there are $`O(T^{1/3})`$ of them.

**The smooth sum.** For consecutive integers, $`|\int_n^{n+1}f-\frac12(f(n)+f(n+1))|\le|f'(n+1)-f'(n)|`$, since $`f'`$ is monotone. Let $`n_1`$ be the largest integer with $`n_1\le X-1`$. There $`T-k\ge c`$ and $`\mu\ge c\sqrt T`$, so $`|f'(n_1)|\le CT/\mu\le C\sqrt T`$. On $`[n_1,X]`$, $`f\le C\sqrt T`$. So if $`n_*`$ is the first element of $`\mathcal N`$,

```math
\sum_{n\in\mathcal N}f(n)=\int_{n_*}^Xf\,d\nu+\tfrac12f(n_*)+O(\sqrt T).
```

Near $`\nu_0`$ we have $`k=O(1)`$, $`f'=O(1/T)`$ and $`f=f(\nu_0)+O(1/T)`$ with $`f(\nu_0)=MT/\pi`$. Also $`n_*-\nu_0=1,\frac12,0`$ for $`s_\alpha+s_\beta=0,1,2`$. Hence

```math
\sum_{n\in\mathcal N}f(n)=\int_{\nu_0}^Xf\,d\nu+\frac{MT}\pi\cdot\frac{s_\alpha+s_\beta-1}2+O(\sqrt T).\tag{8.4}
```

Finally, with $`\pi\,d\nu=L\,dk+d\Psi`$ and $`\mu=T\operatorname{sech}\eta`$,

```math
\int_{\nu_0}^Xf\,d\nu=\frac M{\pi^2}\Big[L\int_0^T\sqrt{T^2-k^2}\,dk+T\int_0^\infty\operatorname{sech}\eta\,\Psi'(\eta)\,d\eta\Big]=\frac{LM}{4\pi}T^2+\frac{MT}{\pi^2}\int_0^\infty\operatorname{sech}\eta\,\Psi'(\eta)\,d\eta .\tag{8.5}
```

And $`\frac12\#\mathcal N=\frac{LT}{2\pi}+O(1)`$. Collecting (8.1), (8.2), (8.4), (8.5),

```math
N(T)=\frac{LM}{4\pi}T^2+\Big[\frac L{2\pi}+\frac M\pi\big(c(\alpha)+c(\beta)\big)\Big]T+O(T^{2/3}),\qquad c(a)=E_a+\frac1\pi\int_0^\infty\operatorname{sech}\eta\,\psi_a'(\eta)\,d\eta+\frac{2s_a-1}4 .\tag{8.6}
```

---

## 9. The coefficient

**Proposition 12.** $`c(a)=C(a)`$ for every $`a\in(0,\pi/2]`$.

*Proof.* *Step 1.* $`J_a'(\eta)=2\int_0^\infty\cos(2\eta\xi)K_a(\xi)d\xi`$ and $`\int_0^\infty\operatorname{sech}\eta\cos(2\eta\xi)d\eta=\frac\pi2\operatorname{sech}(\pi\xi)`$. By Fubini

```math
-\frac1{2\pi}\int_0^\infty\operatorname{sech}\eta\,J_a'\,d\eta=-\frac12\int_0^\infty K_a(\xi)\operatorname{sech}(\pi\xi)d\xi=\frac14-\frac12I_1,\qquad I_1=\int_0^\infty\tanh\frac{\pi\xi}2\operatorname{sech}(\pi\xi)\coth(a\xi)\,d\xi,
```

because $`\int_0^\infty\operatorname{sech}(\pi\xi)d\xi=\frac12`$. So $`c(a)=E_a+\frac{s_a}2+\frac1\pi\int_0^\infty\operatorname{sech}\eta\,\Theta_a'\,d\eta-\frac12I_1`$.

*Step 2.* We show

```math
E_a+\frac{s_a}2+\frac1\pi\int_0^\infty\operatorname{sech}\eta\,\Theta_a'(\eta)\,d\eta=\frac p{2\pi}\int_0^\infty\frac{\tanh(pu/2)}{\sinh u}du .\tag{9.1}
```

Let $`f(u)=\tanh(pu/2)/\sinh u`$. It is even and regular at $`0`$. In $`-\pi/2\le\operatorname{Im}u\lt 0`$ its poles are $`u=-i\phi`$ with $`\phi=(2n+1)a\le\pi/2`$. The residue is $`\frac2p\cdot\frac1{\sinh(-i\phi)}=\frac{2i}{p\sin\phi}`$. Shift $`\mathbb R`$ down to $`\mathbb R-i\pi/2`$. A pole on the lower line (threshold angle, $`\phi=\pi/2`$) counts half, with a principal value integral. So

```math
\int_{\mathbb R}f=\mathrm{p.v.}\!\int_{\mathbb R-i\pi/2}f-2\pi i\cdot\frac{2i}p\Big(E_a+\frac{s_a}2\Big)=\mathrm{p.v.}\!\int_{\mathbb R-i\pi/2}f+\frac{4\pi}p\Big(E_a+\frac{s_a}2\Big).
```

On $`u=\eta-i\pi/2`$, $`1/\sinh u=i\operatorname{sech}\eta`$. The left side is real. For a non-threshold angle the real part of the line integral is $`-\int_{\mathbb R}\operatorname{Im}\tanh\frac{p(\eta-i\pi/2)}2\operatorname{sech}\eta\,d\eta=\frac2p\int_{\mathbb R}\Theta_a'\operatorname{sech}\eta\,d\eta=\frac4p\int_0^\infty\Theta_a'\operatorname{sech}\eta\,d\eta`$, by Lemma 4(c) and evenness. For a threshold angle $`\tanh\frac{p(\eta-i\pi/2)}2=\coth\frac{p\eta}2`$ is odd in $`\eta`$, so the principal value is $`0`$, and $`\Theta_a'=0`$. Multiply by $`\frac p{4\pi}`$ and use $`\int_{\mathbb R}f=2\int_0^\infty f`$. This is (9.1).

*Step 3.* We show

```math
I_1=\frac1\pi\int_0^\infty\Big[\coth u-\frac p{\sinh(pu)}\Big]\frac{du}{\sinh u}.\tag{9.2}
```

From $`\tanh2z-\tanh z=\tanh z\operatorname{sech}2z`$ we get $`\tanh\frac{\pi\xi}2\operatorname{sech}(\pi\xi)=\tanh(\pi\xi)-\tanh\frac{\pi\xi}2`$. The classical integral $`\int_0^\infty\frac{\sin(\xi z)}{\sinh(bz)}dz=\frac\pi{2b}\tanh\frac{\pi\xi}{2b}`$ for $`b=\frac12`$ and $`b=1`$ gives

```math
\tanh(\pi\xi)-\tanh\frac{\pi\xi}2=\int_0^\infty\sin(\xi z)\,\omega(z)\,dz,\qquad\omega(z)=\frac1\pi\Big[\frac1{\sinh(z/2)}-\frac2{\sinh z}\Big].
```

$`\omega`$ is smooth, $`O(z)`$ at $`0`$ and $`O(e^{-z/2})`$ at infinity. Write $`\coth(a\xi)=1+\frac2{e^{2a\xi}-1}`$. For the first part, $`\int_0^R\int_0^\infty\sin(\xi z)\omega(z)dz\,d\xi=\int_0^\infty\frac{1-\cos(Rz)}z\omega(z)dz\to\int_0^\infty\frac{\omega(z)}zdz`$ by the Riemann-Lebesgue lemma. For the second part Fubini applies, since $`|\sin\xi z|\le\xi z`$, and $`\int_0^\infty\frac{\sin(\xi z)}{e^{2a\xi}-1}d\xi=\frac p4\coth\frac{pz}2-\frac1{2z}`$ is classical. The terms with $`1/z`$ cancel, and

```math
I_1=\frac p2\int_0^\infty\omega(z)\coth\frac{pz}2dz .
```

Cut at $`z=\epsilon`$ and put $`z=2u`$ in the part with $`1/\sinh(z/2)`$. Since $`\coth(pu)-\coth\frac{pu}2=-\frac1{\sinh(pu)}`$,

```math
I_1=\lim_{\epsilon\to0}\Big\{\frac p\pi\int_{\epsilon/2}^\epsilon\frac{\coth(pu)}{\sinh u}du-\frac p\pi\int_\epsilon^\infty\frac{du}{\sinh(pu)\sinh u}\Big\}.
```

The first integrand is $`\frac1{pu^2}+O(1)`$, so the first term is $`\frac1{\pi\epsilon}+O(\epsilon)`$. This equals $`\frac1\pi\int_\epsilon^\infty\frac{\coth u}{\sinh u}du+O(\epsilon)`$, because that integral is $`1/\sinh\epsilon`$. The bracket in (9.2) is $`O(u)`$ at $`0`$, so the limit gives (9.2).

*Step 4.* From $`\coth z=\tanh\frac z2+\frac1{\sinh z}`$ with $`z=pu`$,

```math
C(a)=\frac p{2\pi}\int_0^\infty\frac{\tanh(pu/2)}{\sinh u}du-\frac1{2\pi}\int_0^\infty\Big[\coth u-\frac p{\sinh pu}\Big]\frac{du}{\sinh u}=\frac p{2\pi}\int_0^\infty\frac{\tanh(pu/2)}{\sinh u}du-\frac12I_1 .
```

By Steps 1 and 2 this is $`c(a)`$. $`\square`$

(8.6) and Proposition 12 prove Theorem 1. $`\blacksquare`$

---

## 10. Consequences and limits

1. **Which waves exist.** Proposition 10 says that for every tank as in Section 0 the levels of $`A_T`$ with $`\mu\ge C\sqrt T`$ are exactly the predicted edge and surface levels, one for one, with error $`O(T^{-3})`$ in $`\mu^2`$ (any fixed power is possible). So at every angle the edge and surface waves account for the whole count.
2. **Special angles.** For $`\alpha=\pi/(2q)`$, $`\beta=\pi/(2r)`$ the sum of the trial-wave counts $`N^e+N^s`$ in Theorems 1.5 and 1.6 of arXiv 2007.15160v1 has the same two terms as Theorem 1 here. This follows from (8.6), since for $`a=\pi/(2q)`$ the phase is a finite sum of arctangents. The checking program compares the two expressions for $`q\le7`$. With that identity, Theorem 1 gives Conjecture 1.9 there, with $`O(\sigma^{2/3})`$ in place of $`o(\sigma)`$. The identity itself for all $`q,r\ge2`$ is in the proposers' note (Section 16), which already claims this case.
3. **Constants.** The constant in $`O(T^{2/3})`$ depends on the tank. No uniformity as $`\alpha\to0`$, or as an angle tends to a special angle, is claimed. The bounds of Proposition 2 for non-special $`a`$ contain the factor $`1/|\sin(p\pi/2)|`$, which tends to infinity when $`a`$ tends to a special angle. So the constant that this proof gives is not bounded near special angles. We do not know whether the best constant is bounded there. The exponent $`2/3`$ is not claimed to be the best possible.
4. **What is used from the literature.** Only Theorem 6 is used without proof, besides textbook facts (min-max, trace inequality, residue theorem, two classical Fourier integrals).
5. **Not covered.** Obtuse angles, walls that are curved near the shore, and end walls that are not perpendicular to the axis of the tank.
