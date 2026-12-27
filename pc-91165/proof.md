# The ambiguity exponent of the CMB column against warm dust

## 1. Setting and result

Let $`X=[x_0,x_1]`$ and $`B=[b_0,b_1]`$ with $`0\lt x_0\lt x_1`$ and $`0\lt b_0\lt b_1`$. Put

```math
g(x)=\frac{e^x}{(e^x-1)^2},\qquad k(u)=\frac{u}{e^u-1},\qquad K\mu(x)=\int_B k(bx)\,d\mu(b).
```

For $`\epsilon\gt 0`$ let $`\Omega(\epsilon)`$ be the supremum of $`|A|`$ over real $`A`$ and real signed Borel measures $`\mu`$ on $`B`$ with $`\|\mu\|_{TV}\le1`$ and $`\sup_X|Ag+K\mu|\le\epsilon`$. The question is posed for $`X=[1,6]`$ and $`B=[1/8,1/5]`$. We treat all bands with

```math
x_0b_1\lt 2\pi\quad\text{and}\quad x_1b_0\lt 2\pi. \tag{1}
```

The bands of the question satisfy (1), since $`x_0b_1=1/5`$ and $`x_1b_0=3/4`$.

Use the variable $`s=x^2`$ and set

```math
S=[\alpha,\beta]=[x_0^2,x_1^2],\qquad I=[t_1,t_2]=\left[-\frac{4\pi^2}{b_0^2},-\frac{4\pi^2}{b_1^2}\right],\qquad Q(s)=(s-t_1)(s-t_2)(s-\alpha)(s-\beta).
```

Then $`t_1\lt t_2\lt 0\lt \alpha\lt \beta`$. Condition (1) says exactly $`\alpha+t_2\lt 0`$ and $`\beta+t_1\lt 0`$. Let $`\omega`$ be the harmonic measure of $`S`$ in $`\hat{\mathbb C}\setminus(S\cup I)`$, so $`\omega=1`$ on $`S`$ and $`\omega=0`$ on $`I`$. Let

```math
a=\omega(0)=\int_{t_2}^{0}\frac{ds}{\sqrt{|Q(s)|}}\Big/\int_{t_2}^{\alpha}\frac{ds}{\sqrt{|Q(s)|}}\in(0,1).
```

**Theorem.** Assume (1). There are constants $`C,p,\epsilon_0\gt 0`$ that depend only on the bands such that, for $`0\lt \epsilon\lt \epsilon_0`$,

```math
C^{-1}\left(\log\tfrac1\epsilon\right)^{-p}\epsilon^{a}\ \le\ \Omega(\epsilon)\ \le\ C\left(\log\tfrac1\epsilon\right)^{p}\epsilon^{a}.
```

In particular $`\lim_{\epsilon\to0}\log\Omega(\epsilon)/\log\epsilon`$ exists and equals $`a`$, with error $`O(\log\log(1/\epsilon)/\log(1/\epsilon))`$.

**Corollary (the question).** For $`X=[1,6]`$, $`B=[1/8,1/5]`$ the limit exists and

```math
0.94864023639844292136\lt a\lt 0.94864023639844292137.
```

Only the first pole band $`I`$ of the dust kernel enters the exponent. The bands $`n^2I`$ with $`n\ge2`$ do not.

**Conventions.** $`\ell=\log(1/\epsilon)`$. The letters $`C`$ and $`p`$ denote positive constants that depend only on the bands and on two levels $`c_1\lt c_2`$ fixed below. They may change from line to line. We always take $`\epsilon`$ so small that $`\ell`$ exceeds a constant of the same kind. $`\mathrm{M}(n)`$ is the Möbius function. Repeatedly used: if $`0\lt v\le C\epsilon^{-C}`$ and $`0\le\eta\le C/\ell`$ then $`v^{\eta}\le C`$.

## 2. The function $`\omega`$ and the value of $`a`$

Let $`q=\sqrt Q`$ be the branch on $`\mathbb C\setminus(S\cup I)`$ with $`q(s)\sim s^2`$ at infinity. In the open upper half-plane $`\arg q`$ is half the sum of the four arguments $`\arg(s-e)\in(0,\pi)`$. Hence $`q\gt 0`$ on $`(\beta,\infty)`$ and on $`(-\infty,t_1)`$, $`q\lt 0`$ on the gap $`(t_2,\alpha)`$, and $`q`$ is imaginary on the upper sides of $`S`$ and $`I`$. Let $`N=\int_{t_2}^{\alpha}|Q|^{-1/2}ds`$ and, in the closed upper half-plane,

```math
f(s)=-\int_{t_2}^{s}\frac{d\xi}{N\,q(\xi)}.
```

The integrals converge at the four endpoints and at infinity. On the gap $`f`$ is real and increases from $`0`$ to $`1`$. On $`I`$ and $`S`$ the real part of $`f`$ is constant, so it is $`0`$ on $`I`$ and $`1`$ on $`S`$. Extend $`\mathrm{Re} f`$ by $`\omega(\bar s)=\omega(s)`$. On the gap, on $`(\beta,\infty)`$ and on $`(-\infty,t_1)`$ the derivative $`f'`$ is real, so $`\partial_y\omega=-\mathrm{Im} f'=0`$ there, and the even extension is harmonic across these intervals. It is bounded and continuous near infinity, so it is harmonic at infinity. Therefore this function is the harmonic measure $`\omega`$. It is continuous on $`\hat{\mathbb C}`$ and $`0\lt \omega\lt 1`$ off $`S\cup I`$. We record

```math
\omega_x-i\omega_y=f'=-\frac1{Nq},\qquad |\nabla\omega|=\frac{1}{N|Q|^{1/2}}. \tag{2}
```

On the gap $`\omega`$ is strictly increasing. On $`(\beta,\infty)`$ it is strictly decreasing. The formula for $`a`$ in section 1 follows.

**Elliptic form.** The Möbius map

```math
w(s)=\frac{(\alpha-t_1)(s-t_2)}{(\alpha-t_2)(s-t_1)}
```

sends $`t_2,\alpha,t_1`$ to $`0,1,\infty`$ and $`\beta`$ to $`1/\kappa_0^2`$, where $`\kappa_0^2=\frac{(\alpha-t_2)(\beta-t_1)}{(\beta-t_2)(\alpha-t_1)}\in(0,1)`$. A Möbius map carries $`ds/\sqrt{|Q|}`$ to a constant multiple of $`dw/\sqrt{|w(1-w)(1-\kappa_0^2w)|}`$. With $`w=\sin^2v`$ this gives

```math
a=\frac{F(\varphi,\kappa_0)}{K(\kappa_0)},\qquad \sin^2\varphi=w(0)=\frac{4\pi^2+b_0^2x_0^2}{4\pi^2+b_1^2x_0^2},\qquad \kappa_0^2=\frac{(4\pi^2+b_1^2x_0^2)(4\pi^2+b_0^2x_1^2)}{(4\pi^2+b_1^2x_1^2)(4\pi^2+b_0^2x_0^2)}, \tag{3}
```

with $`F`$ and $`K`$ the incomplete and complete elliptic integrals of the first kind of modulus $`\kappa_0`$.

**Certified value.** In Carlson form $`a=\sin\varphi\,R_F(1-\sin^2\varphi,\,1-\kappa_0^2\sin^2\varphi,\,1)/R_F(0,1-\kappa_0^2,1)`$. The program `verify.py` runs the duplication formula $`R_F(x,y,z)=R_F(\frac{x+\lambda}4,\frac{y+\lambda}4,\frac{z+\lambda}4)`$, $`\lambda=\sqrt{xy}+\sqrt{xz}+\sqrt{yz}`$, in integer interval arithmetic with outward rounding. It stops with the bound $`\max(x,y,z)^{-1/2}\le R_F(x,y,z)\le\min(x,y,z)^{-1/2}`$, which holds because $`R_F(x,y,z)=\frac12\int_0^\infty\frac{dt}{\sqrt{(t+x)(t+y)(t+z)}}`$ is decreasing in each argument and equals $`x^{-1/2}`$ when $`x=y=z`$. The constant $`\pi`$ is enclosed by Machin's formula. This gives the enclosure in the Corollary.

## 3. Level sets of $`\omega`$

Put $`\sigma^*=\max\left(\frac{t_1+\beta}2,\frac{t_2+\alpha}2\right)`$. By (1), $`\sigma^*\lt 0`$. Also $`\sigma^*\ge\frac{t_2+\alpha}{2}\gt t_2`$. So $`\sigma^*`$ lies in the gap and $`c^*:=\omega(\sigma^*)\lt \omega(0)=a`$. For $`c\in(0,1)`$ let

```math
K_c=\{\omega\ge c\},\qquad E_c=\{\omega\le c\}\subset\hat{\mathbb C}.
```

**Lemma 1.** In the quadrant $`D^+=\{\mathrm{Re}\,s\gt \sigma^*,\ \mathrm{Im}\,s\gt 0\}`$ we have $`\mathrm{Im}\,q\gt 0`$ and $`\mathrm{Re}\,q'\gt 0`$.

*Proof.* Let $`z_1=s-\frac{t_1+\beta}2`$, $`r_1=\frac{\beta-t_1}2`$, $`z_2=s-\frac{t_2+\alpha}2`$, $`r_2=\frac{\alpha-t_2}2`$. Then $`(s-t_1)(s-\beta)=z_1^2-r_1^2`$ and $`(s-t_2)(s-\alpha)=z_2^2-r_2^2`$. In the upper half-plane let $`q_j=\sqrt{z_j^2-r_j^2}`$ be the branch with $`q_j\sim z_j`$ at infinity. Then $`q=q_1q_2`$ there. Let $`s\in D^+`$ and $`A_j=\arg z_j`$. Since $`\mathrm{Re}\,z_j\gt 0`$ and $`\mathrm{Im}\,z_j\gt 0`$, we have $`A_j\in(0,\pi/2)`$. The number $`z_j^2`$ lies in the upper half-plane with argument $`2A_j`$. Subtracting $`r_j^2\gt 0`$ keeps it in the upper half-plane and increases the argument. The branch $`q_j`$ has argument equal to half the sum of two arguments in $`(0,\pi)`$, so $`\arg q_j\in(0,\pi)`$, and therefore it is half the argument in $`(0,\pi)`$ of $`z_j^2-r_j^2`$. Hence $`B_j:=\arg q_j`$ satisfies $`0\lt A_j\lt B_j\lt \pi/2`$. So $`\arg q=B_1+B_2\in(0,\pi)`$ and $`\mathrm{Im}\,q\gt 0`$. Next $`q_j'=z_j/q_j`$ gives

```math
q'=z_1\frac{q_2}{q_1}+z_2\frac{q_1}{q_2}.
```

The first term has argument $`A_1-B_1+B_2`$. Here $`A_1-B_1\in(-\pi/2,0)`$ and $`B_2\in(0,\pi/2)`$, so this argument lies in $`(-\pi/2,\pi/2)`$. The second term is treated in the same way. Both terms have positive real part. $`\square`$

**Lemma 2.** Let $`c^*\lt c\lt 1`$. Then $`K_c`$ is a compact convex subset of $`\{\mathrm{Re}\,s\gt \sigma^*\}`$, symmetric about the real axis. $`K_c\cap\mathbb R=[r_c,r_c']`$, where $`r_c\in(\sigma^*,\alpha)`$ is the point of the gap with $`\omega(r_c)=c`$. The interior of $`K_c`$ is $`\{\omega\gt c\}`$, and $`\{\omega=c\}`$ is its boundary, a Jordan curve.

*Proof.* Choose $`\sigma`$ with $`\sigma^*\lt \sigma\lt \min(r_c,0)`$. By (2), $`\omega_y=\mathrm{Im}(1/q)/N=-\mathrm{Im}\,q/(N|q|^2)`$, which is negative in $`D^+`$ by Lemma 1. So on the line $`\mathrm{Re}\,s=\sigma`$ we have $`\omega\le\omega(\sigma)\lt c`$. By continuity $`\omega(\infty)\le\omega(\sigma)`$. The open set $`\{\mathrm{Re}\,s\lt \sigma\}\setminus I`$ has boundary contained in this line, $`I`$ and $`\infty`$. The maximum principle gives $`\omega\le\omega(\sigma)\lt c`$ on it. So $`K_c\subset\{\mathrm{Re}\,s\gt \sigma\}`$ and $`K_c`$ is bounded, because $`\omega(\infty)\lt c`$. It is closed by continuity.

On the real axis to the right of $`\sigma`$, $`\omega`$ increases on the gap, equals $`1`$ on $`S`$, and decreases from $`1`$ to $`\omega(\infty)\lt c`$ on $`(\beta,\infty)`$. This gives $`K_c\cap\mathbb R=[r_c,r_c']`$, and $`\omega\gt c`$ on $`(r_c,r_c')`$. For real $`x\gt \sigma`$ the function $`y\mapsto\omega(x+iy)`$ is strictly decreasing on $`[0,\infty)`$ with limit $`\omega(\infty)\lt c`$. Hence for $`x\in(r_c,r_c')`$ there is exactly one $`Y(x)\gt 0`$ with $`\omega(x+iY(x))=c`$, for $`x\in\{r_c,r_c'\}`$ we put $`Y(x)=0`$, and

```math
K_c=\{x+iy:\ r_c\le x\le r_c',\ |y|\le Y(x)\}.
```

By the implicit function theorem and $`\omega_y\lt 0`$, $`Y`$ is smooth on $`(r_c,r_c')`$. Its graph is an integral curve of $`\dot s=i/f'(s)=-iNq(s)`$, since $`f`$ then moves along a line with constant real part. We have $`\mathrm{Re}\,\dot s=N\,\mathrm{Im}\,q\gt 0`$. Further $`\ddot s=-iNq'\dot s=-N^2qq'`$ and

```math
\mathrm{Im}(\overline{\dot s}\,\ddot s)=\mathrm{Im}\left(iN\bar q\cdot(-N^2qq')\right)=-N^3|q|^2\,\mathrm{Re}\,q'\lt 0.
```

So $`Y''=\mathrm{Im}(\overline{\dot s}\ddot s)/(\mathrm{Re}\,\dot s)^3\lt 0`$. Thus $`Y`$ is concave and positive on the open interval. It is $`0`$ at the two ends, so it is concave on the closed interval. Hence $`K_c`$ is convex. $`Y`$ is continuous at the ends because $`K_c`$ is closed and has only one point over each end. So the boundary of $`K_c`$ is a Jordan curve. The set $`\{\omega\gt c\}`$ is open. A point with $`\omega=c`$ is not interior to $`K_c`$, by the minimum principle for the nonconstant function $`\omega`$. $`\square`$

**Lemma 3 (dilations).** Let $`c^*\lt c\le a`$. Then $`0\in K_c`$, and $`0`$ is an interior point of $`K_c`$ if $`c\lt a`$. If $`s\in K_c`$ and $`0\le\lambda\le1`$ then $`\lambda s\in K_c`$. If $`z\in E_c`$ and $`\lambda\ge1`$ then $`\lambda z\in E_c`$. The set $`\{\omega\lt c\}`$ is also stable under $`z\mapsto\lambda z`$, $`\lambda\ge1`$.

*Proof.* $`\omega(0)=a\ge c`$, so $`0\in K_c`$, and $`0`$ is interior if $`a\gt c`$ by Lemma 2. The second statement is convexity. Let $`z\in E_c`$, $`\lambda\ge1`$, and suppose that $`\lambda z`$ is interior to $`K_c`$. The point $`z=\frac1\lambda(\lambda z)+(1-\frac1\lambda)0`$ has positive weight on an interior point of the convex set $`K_c`$, and $`0\in K_c`$. So $`z`$ is interior to $`K_c`$, a contradiction. If $`\omega(z)\lt c`$ and $`\lambda z\in K_c`$, then $`z\in K_c`$ by the second statement, a contradiction. $`\square`$

**Lemma 4 (two constants between levels).** Let $`0\le c'\lt c''\le1`$. Let $`h`$ be continuous on $`\{c'\le\omega\le c''\}`$ and analytic in $`\{c'\lt \omega\lt c''\}`$ (also at $`\infty`$ if this point belongs to the set). If $`|h|\le M'`$ on $`\{\omega=c'\}`$ and $`|h|\le M''`$ on $`\{\omega=c''\}`$ with $`M',M''\gt 0`$, then on the level $`\omega=v`$, $`c'\le v\le c''`$,

```math
|h|\le (M')^{1-\lambda}(M'')^{\lambda},\qquad \lambda=\frac{v-c'}{c''-c'}.
```

*Proof.* Compare the subharmonic function $`\log|h|`$ with the harmonic function $`(1-\lambda)\log M'+\lambda\log M''`$, where $`\lambda=(\omega-c')/(c''-c')`$. $`\square`$

**Lemma 5 (distances).** For $`s\in\mathbb C`$, $`\omega(s)\le C\,\mathrm{dist}(s,I)^{1/2}`$ and $`1-\omega(s)\le C\,\mathrm{dist}(s,S)^{1/2}`$. Near $`0`$, $`|\omega(s)-a|\le C|s|`$.

*Proof.* Let $`d=\mathrm{dist}(s,I)`$ and $`d_0=(\alpha-t_2)/2`$. If $`d\ge d_0`$ the first bound holds with $`C=d_0^{-1/2}`$. Let $`0\lt d\lt d_0`$ and let $`s_0\in I`$ be the nearest point. For $`\xi=s_0+\lambda(s-s_0)`$, $`0\lt \lambda\le1`$, the distance of $`\xi`$ to $`I`$ is $`\lambda d`$. So $`|\xi-t_1|,|\xi-t_2|\ge\lambda d`$, the larger of the two is at least $`(t_2-t_1)/2`$, and $`|\xi-\alpha|,|\xi-\beta|\ge d_0`$. By (2), $`|\nabla\omega(\xi)|\le C(\lambda d)^{-1/2}`$. Integration over the segment gives $`\omega(s)\le Cd^{1/2}`$. The second bound is proved in the same way, and the third holds because $`\nabla\omega`$ is bounded near $`0`$. $`\square`$

**Lemma 6 (derivatives).** Let $`J\subset(0,\infty)`$ be a compact interval of positive length, and let $`h`$ be analytic with $`|h|\le M`$ on a fixed closed ellipse with the end points of $`J`$ as foci. Let $`|h|\le\eta`$ on $`J`$ with $`0\lt \eta\le M\le C\eta/\epsilon`$. Then $`|h''|\le C\ell^4\eta`$ on $`J`$, where $`C`$ depends on $`J`$, the ellipse and the constant in the hypothesis.

*Proof.* Rescale to $`J=[-1,1]`$ and let $`\mathcal E_r=\{|z-1|+|z+1|\le r+1/r\}`$, with $`\mathcal E_{R}`$ the given ellipse. The function $`\log r/\log R`$ is harmonic between $`J`$ and $`\partial\mathcal E_R`$, so $`|h|\le\eta^{1-\log r/\log R}M^{\log r/\log R}`$ on $`\mathcal E_r`$. Take $`\log r=1/\ell`$. Then $`|h|\le\eta\,(C/\epsilon)^{1/(\ell\log R)}\le C\eta`$ on $`\mathcal E_r`$. A disc of radius $`\rho=\frac12(r+1/r)-1\ge\frac{1}{2\ell^2}`$ about a point of $`J`$ lies in $`\mathcal E_r`$ by the triangle inequality. Cauchy's estimate gives $`|h''|\le2C\eta/\rho^2\le C\ell^4\eta`$. $`\square`$

## 4. The pole expansion and the two dilation sums

For $`u\gt 0`$,

```math
k(u)=1-\frac u2+2\sum_{n\ge1}\frac{u^2}{u^2+4\pi^2n^2}. \tag{4}
```

Fix levels $`c_1\lt c_2`$ with

```math
c^*\lt c_1\lt c_2\lt a,\qquad r_{c_1}\gt -4\pi^2. \tag{5}
```

This is possible since $`r_c\to0`$ as $`c\to a`$. For a function $`h`$ write $`Th(s)=\sum_{n\ge1}h(s/n^2)`$ and $`T_\infty h(z)=\sum_{n\ge1}h(n^2z)`$.

**Lemma 7.** Let $`c\in\{c_1,c_2\}`$.

(i) Let $`h`$ be analytic in a neighbourhood of $`K_c`$ of the form $`\{\omega\gt c-\eta_0\}`$, with $`c-\eta_0\gt c^*`$ and $`h(0)=0`$. Then $`Th`$ is analytic there, $`Th(0)=0`$ and
$`C^{-1}\sup_{K_c}|h|\le\sup_{K_c}|Th|\le C\sup_{K_c}|h|`$.

(ii) Let $`h`$ be analytic in a neighbourhood of $`E_c`$ of the form $`\{\omega\lt c+\eta_0\}`$, with $`c+\eta_0\lt a`$ and $`h(\infty)=0`$. Then $`T_\infty h`$ is analytic there, $`T_\infty h(\infty)=0`$ and $`C^{-1}\sup_{E_c}|h|\le\sup_{E_c}|T_\infty h|\le C\sup_{E_c}|h|`$.

*Proof.* (i) Let $`m=\sup_{K_c}|h|`$. A disc $`|s|\le r`$ lies in $`K_c`$, and $`K_c`$ lies in $`|s|\le R`$. Schwarz's lemma gives $`|h(s)|\le m|s|/r`$ for $`|s|\le r`$, and for the other points of $`K_c`$ this holds since $`|s|/r\ge1`$. By Lemma 3, $`s/n^2\in K_c`$, so $`|h(s/n^2)|\le mR/(rn^2)`$ and the sum converges uniformly with the upper bound. The same argument on slightly larger compact level sets gives analyticity. The double series $`\sum_{m,n}|h(s/(mn)^2)|`$ converges, so $`\sum_n\mathrm M(n)(Th)(s/n^2)=\sum_{N}h(s/N^2)\sum_{n|N}\mathrm M(n)=h(s)`$. The function $`Th`$ vanishes at $`0`$, so the upper bound argument applied to $`Th`$ gives the lower bound.

(ii) $`E_c`$ contains $`\{|z|\ge R\}`$ and lies in $`\{|z|\ge r\}`$. Schwarz's lemma in the variable $`1/z`$ gives $`|h(z)|\le mR/|z|`$ for $`|z|\ge R`$, and hence on $`E_c`$. By Lemma 3, $`n^2z\in E_c`$, so $`|h(n^2z)|\le mR/(rn^2)`$. The rest is the same. $`\square`$

## 5. Upper bound for $`\Omega`$

Let $`A\gt 0`$ and $`\mu`$ be admissible, $`F=Ag+K\mu`$, so $`|F|\le\epsilon`$ on $`X`$. Since $`0\lt k\lt 1`$ on $`(0,\infty)`$, we have $`|K\mu|\le1`$ and $`A\le2/g(x_0)\le C`$ for $`\epsilon\le1`$.

**Step 1 (removing the odd term).** The functions $`g(x)`$ and $`k(bx)`$ are analytic in $`\mathrm{Re}\,x\gt 0`$. They are bounded on a closed ellipse in this half-plane with foci $`x_0,x_1`$, uniformly in $`b\in B`$. Lemma 6 with $`\eta=\epsilon`$ gives $`|x^2F''|\le C\ell^4\epsilon`$ on $`X`$. The operator $`x^2\partial_x^2`$ annihilates $`1`$ and $`x`$. With $`\tau=4\pi^2/b^2`$ and $`s=x^2`$,

```math
x^2\partial_x^2\,\frac{2x^2}{x^2+\tau}=\frac{4s\tau(\tau-3s)}{(s+\tau)^3}.
```

The operator commutes with dilations of $`x`$, and the series (4) may be differentiated term by term. So for $`x\in X`$

```math
x^2F''(x)=H(s):=A\,G(s)+T\Psi(s),\qquad \Psi(s)=\int_B\frac{4s\tau(\tau-3s)}{(s+\tau)^3}\,d\mu(b),\qquad G=x^2g''. \tag{6}
```

Here $`g(x)=\frac1{4\sinh^2(x/2)}`$ is even in $`x`$. So $`g`$ and $`G`$ are meromorphic functions of $`s\in\mathbb C`$, with poles only at $`0`$ and at $`-4\pi^2n^2`$, $`n\ge1`$. At $`s=0`$ the pole of $`G`$ is simple and $`sG(s)\to6`$. By (5) no pole except $`0`$ lies in $`K_{c_1}`$.

$`\Psi`$ is analytic in $`\hat{\mathbb C}\setminus I`$ with $`\Psi(0)=\Psi(\infty)=0`$, and $`|\Psi(s)|\le C(1+\mathrm{dist}(s,I)^{-3})`$. By Lemma 5, $`|\Psi|\le C\ell^6`$ on $`\{\omega=1/\ell\}`$. Also $`|\Psi|\le C`$ on $`K_{c_1}`$. Lemma 7(i) applies to $`\Psi`$.

**Step 2 (the loop).** Let $`m=\sup_{K_{c_2}}|T\Psi|\le C`$ and $`m_*=\max(m,\epsilon)`$. Put

```math
\theta=\frac{c_1}{c_2},\qquad \lambda_2=\frac{c_2-c_1}{1-c_1},\qquad\lambda_a=\frac{a-c_1}{1-c_1}.
```

By Lemma 7(i), $`|\Psi|\le Cm_*`$ on $`K_{c_2}`$. Apply Lemma 4 to $`\Psi`$ between the levels $`1/\ell`$ and $`c_2`$. On $`\{\omega=c_1\}`$ it gives $`|\Psi|\le(C\ell^6)^{1-\theta'}(Cm_*)^{\theta'}`$ with $`\theta'=\frac{c_1-1/\ell}{c_2-1/\ell}`$, $`0\le\theta-\theta'\le C/\ell`$. Since $`m_*\ge\epsilon`$, replacing $`\theta'`$ by $`\theta`$ costs a constant factor. By the maximum principle on $`K_{c_1}`$ and Lemma 7(i),

```math
|\Psi|,\ |T\Psi|\le C\ell^6m_*^{\theta}\quad\text{on }K_{c_1}. \tag{7}
```

The function $`Y(s)=s\,(AG(s)+T\Psi(s))`$ is analytic in a neighbourhood of $`K_{c_1}`$, and $`Y(0)=6A`$. Put $`N_1=A+\ell^6m_*^{\theta}`$. Then $`|Y|\le CN_1`$ on $`K_{c_1}`$, and $`|Y|\le C\ell^4\epsilon`$ on $`S`$ by Step 1. Lemma 4 between the levels $`c_1`$ and $`1`$ gives, at $`s=0`$ (level $`a`$) and on $`\{\omega=c_2\}`$,

```math
A\le C\ell^4\epsilon^{\lambda_a}N_1^{1-\lambda_a}, \tag{8}
```

```math
m_*\le C\left(\ell^4\epsilon^{\lambda_2}N_1^{1-\lambda_2}+A\right). \tag{9}
```

For (9) use $`T\Psi=Y/s-AG`$ on $`\{\omega=c_2\}`$, where $`|s|`$ is bounded below and $`G`$ is bounded, and the maximum principle for $`T\Psi`$ on $`K_{c_2}`$. The term $`\epsilon`$ in $`m_*`$ is absorbed because $`N_1\ge\epsilon^\theta\ge\epsilon`$, so $`\epsilon\le\epsilon^{\lambda_2}N_1^{1-\lambda_2}`$.

**Step 3 (conclusion).** We show $`A\le C\ell^p\epsilon^a`$ in every case.

*Case 1: $`A\ge\ell^6m_*^\theta`$.* Then $`N_1\le2A`$ and (8) gives $`A^{\lambda_a}\le C\ell^4\epsilon^{\lambda_a}`$, so $`A\le C\ell^p\epsilon\le C\ell^p\epsilon^a`$.

*Case 2: $`A\lt \ell^6m_*^\theta`$ and the first term in (9) is at least the second.* Then $`N_1\le2\ell^6m_*^\theta`$ and $`m_*\le C\ell^{10}\epsilon^{\lambda_2}m_*^{\theta(1-\lambda_2)}`$. A computation gives

```math
1-\theta(1-\lambda_2)=\frac{c_2-c_1}{c_2(1-c_1)}=\frac{\lambda_2}{c_2}\gt 0. \tag{10}
```

Hence $`m_*\le C\ell^p\epsilon^{c_2}`$ and $`N_1\le C\ell^p\epsilon^{c_1}`$. By (8), $`A\le C\ell^p\epsilon^{\lambda_a+(1-\lambda_a)c_1}=C\ell^p\epsilon^{a}`$, because $`\lambda_a+(1-\lambda_a)c_1=c_1+\lambda_a(1-c_1)=a`$.

*Case 3: $`A\lt \ell^6m_*^\theta`$ and the second term in (9) is larger.* Then $`m_*\le CA`$ and $`N_1\le C\ell^6A^\theta`$. By (8), $`A^{1-\theta(1-\lambda_a)}\le C\ell^{10}\epsilon^{\lambda_a}`$. The resulting exponent of $`\epsilon`$ is

```math
t^*=\frac{\lambda_a}{1-\theta(1-\lambda_a)}=\frac{a-c_1}{(1-c_1)-\frac{c_1}{c_2}(1-a)}.
```

The inequality $`t^*\gt a`$ is equivalent to $`a-c_1\gt a(1-c_1)-\frac{a}{c_2}c_1(1-a)`$, that is, to $`\frac a{c_2}c_1(1-a)\gt c_1(1-a)`$, which holds since $`a\gt c_2`$. So $`A\le C\ell^p\epsilon^{a}`$.

The constants do not depend on $`\mu`$ or $`A`$. This proves the upper bound of the Theorem. $`\square`$

## 6. Lower bound for $`\Omega`$

**Step 1 (duality).** For a real measure $`w`$ on $`X`$ put $`h_w(b)=\int_Xk(bx)\,dw(x)`$ and $`J(w)=\epsilon\|w\|_{TV}+\sup_B|h_w|`$. We claim: for every $`A_0\gt \Omega(\epsilon)`$ there is a $`w`$ with $`\int g\,dw=1`$ and $`J(w)\le A_0`$.

The set $`\mathcal C=\{K\mu+\epsilon\varphi:\|\mu\|_{TV}\le1,\ \varphi\in C(X),\ \|\varphi\|_\infty\lt 1\}`$ is open, convex and symmetric in $`C(X)`$. It does not contain $`A_0g`$, since otherwise $`A_0`$ with the measure $`-\mu`$ would be admissible. By the Hahn-Banach and Riesz theorems there is a real measure $`w\ne0`$ with $`A_0\int g\,dw\ge\sup_{\mathcal C}\int\cdot\,dw=\sup_B|h_w|+\epsilon\|w\|_{TV}\gt 0`$. Scale $`w`$ so that $`\int g\,dw=1`$.

So it suffices to prove

```math
\int_Xg\,dw=1\ \Longrightarrow\ J(w)\ge C^{-1}\ell^{-p}\epsilon^a. \tag{11}
```

Fix such a $`w`$, let $`M=\|w\|_{TV}\gt 0`$ and $`J=J(w)`$. Then $`\epsilon M\le J\le2M`$.

**Step 2 (the dual analytic functions).** The function $`h_w`$ is analytic in $`\mathrm{Re}\,b\gt 0`$ and bounded by $`CM`$ on a closed ellipse in this half-plane with foci $`b_0,b_1`$. On $`B`$ it is bounded by $`J`$. Lemma 6 gives $`|b^2h_w''|\le C\ell^4J`$ on $`B`$. Let

```math
U(z)=\int_X\frac{s}{s-z}\,dw(x)\quad(s=x^2),\qquad V(z)=\int_X\frac{2zs(3s+z)}{(s-z)^3}\,dw(x),\qquad L=T_\infty V.
```

With $`z=-4\pi^2/b^2`$ one has $`\frac{sb^2}{sb^2+4\pi^2n^2}=\frac{s}{s-n^2z}`$ and $`b\,\partial_b=-2z\,\partial_z`$. Let $`D=-2z\partial_z`$. Then $`b^2\partial_b^2=D(D-1)`$ and $`V=D(D-1)U`$. This operator commutes with dilations and annihilates $`1`$ and $`b`$. So (4) gives

```math
\tfrac12b^2h_w''(b)=L(z),\qquad z=-4\pi^2/b^2\in I. \tag{12}
```

$`U`$ and $`V`$ are analytic in $`\hat{\mathbb C}\setminus S`$ and vanish at $`\infty`$. We have $`|V(z)|\le CM(1+\mathrm{dist}(z,S)^{-3})`$ and $`|U(z)|\le CM(1+\mathrm{dist}(z,S)^{-1})`$. By Lemma 5, $`|V|\le C\ell^6M`$ and $`|U|\le C\ell^2M`$ on $`\{\omega=1-1/\ell\}`$. By Lemma 7(ii), $`L`$ is analytic in a neighbourhood of $`E_{c_2}`$, which contains $`I`$. By (12), $`|L|\le C\ell^4J`$ on $`I`$.

**Step 3 (the loop).** Let $`m=\sup_{E_{c_1}}|V|`$ and $`m_*=\max(m,J)`$. Lemma 4 for $`V`$ between the levels $`c_1`$ and $`1-1/\ell`$ gives a bound on $`\{\omega=c_2\}`$ with weight $`\lambda'=\frac{c_2-c_1}{1-1/\ell-c_1}`$, and $`0\le\lambda'-\lambda_2\le C/\ell`$. Since $`M/m_*\le M/J\le1/\epsilon`$, replacing $`\lambda'`$ by $`\lambda_2`$ costs a constant factor. With the maximum principle on $`E_{c_2}`$ and Lemma 7(ii),

```math
|V|,\ |L|\le C\ell^6\left(\frac J\epsilon\right)^{\lambda_2}m_*^{1-\lambda_2}\quad\text{on }E_{c_2}.
```

Lemma 4 for $`L`$ between the levels $`0`$ and $`c_2`$ gives on $`\{\omega=c_1\}`$, and by the maximum principle on $`E_{c_1}`$, where $`L`$ is analytic,

```math
|L|\le C\ell^6J^{1-\theta}\left[\left(\frac J\epsilon\right)^{\lambda_2}m_*^{1-\lambda_2}\right]^{\theta}=C\ell^6J\,\epsilon^{-\theta\lambda_2}Z^{\theta(1-\lambda_2)},\qquad Z:=\frac{m_*}J\ge1.
```

By Lemma 7(ii) the same bound holds for $`m`$. It holds trivially for $`J`$. So $`Z^{1-\theta(1-\lambda_2)}\le C\ell^6\epsilon^{-\theta\lambda_2}`$. By (10), $`\theta\lambda_2/(1-\theta(1-\lambda_2))=\theta c_2=c_1`$. Hence

```math
\sup_{E_{c_1}}|V|\le m_*\le C\ell^pJ\epsilon^{-c_1}. \tag{13}
```

**Step 4 (from $`V`$ back to $`U`$).** For $`z\in\{\omega\lt c_2\}`$,

```math
U(z)=\int_1^\infty V(\lambda z)\,\kappa(\lambda)\,d\lambda,\qquad \kappa(\lambda)=\tfrac12\left(\lambda^{-1/2}-\lambda^{-1}\right). \tag{14}
```

Indeed, for $`|z|\gt \beta`$ we have $`U(z)=-\sum_{j\ge1}z^{-j}\int s^j\,dw`$, and $`D(D-1)z^{-j}=2j(2j-1)z^{-j}`$, while $`\int_1^\infty\lambda^{-j}\kappa\,d\lambda=\frac12\left(\frac1{j-1/2}-\frac1j\right)=\frac1{2j(2j-1)}`$. This proves (14) for $`|z|\gt \beta`$. In $`\{\omega\lt c_2\}`$ the points $`\lambda z`$ stay in this set by Lemma 3, and $`|V(\lambda z)|\le C\lambda^{-1}\sup_{E_{c_2}}|V|`$ as in Lemma 7(ii). So the integral converges uniformly and is analytic in $`z`$. The set $`\{\omega\lt c_2\}`$ is connected, since by the minimum principle the closure of each of its components meets the connected set $`I`$, on which $`\omega=0`$. So (14) holds on all of it. The same bound with $`c_1`$ in place of $`c_2`$ and (13) give

```math
|U|\le C\ell^pJ\epsilon^{-c_1}\quad\text{on }E_{c_1}. \tag{15}
```

**Step 5 (conclusion).** Let $`v=a+1/\ell`$ and $`\Gamma=\{\omega=v\}`$. Apply Lemma 4 to $`U`$ between the levels $`c_1`$ and $`1-1/\ell`$, with (15), $`|U|\le C\ell^2M`$ and $`M\le J/\epsilon`$. The weight at level $`v`$ differs from $`\lambda_a`$ by at most $`C/\ell`$, and the ratio of the two boundary bounds is at most $`C\ell^p\epsilon^{-1}`$. So

```math
|U|\le C\ell^pJ\,\epsilon^{-\lambda_a-(1-\lambda_a)c_1}=C\ell^pJ\epsilon^{-a}\quad\text{on }\Gamma.
```

By Lemma 2, $`\Gamma`$ is a closed convex curve inside the bounded set $`K_{c_1}`$, so its length is at most $`C`$. It surrounds $`S`$. The point $`0`$ is outside, since $`\omega(0)=a\lt v`$, and so are the points $`-4\pi^2n^2`$, by (5). By Lemma 5, $`|z|\ge1/(C\ell)`$ on $`\Gamma`$. As a function of $`s`$, $`g`$ has a simple pole at $`0`$ and no other pole in $`K_{c_1}`$, so $`|g(z)/z|\le C\ell^2`$ on $`\Gamma`$. The function $`g(z)/z`$ is analytic inside and on $`\Gamma`$. For $`s\in S`$ the residue theorem gives $`\frac1{2\pi i}\oint_\Gamma\frac{g(z)}z\frac s{s-z}\,dz=-g(s)`$. Integrate over $`w`$:

```math
1=\int_Xg\,dw=-\frac1{2\pi i}\oint_\Gamma\frac{g(z)}z\,U(z)\,dz\le C\ell^{p}J\epsilon^{-a}.
```

This is (11), and the lower bound of the Theorem follows. $`\square`$

## 7. Remarks

1. *What is used from the kernel.* The only property of the higher harmonics is that they are dilations of the first one. Lemma 3 makes the inner set $`K_c`$ stable under $`s\mapsto s/n^2`$ and the outer set $`E_c`$ stable under $`z\mapsto n^2z`$. The Möbius inverse is then bounded on both sides, and the bands $`n^2I`$, $`n\ge2`$, leave no trace in the exponent.
2. *Relation to the earlier bounds.* The proposal note for this question proves that the liminf and the limsup lie between $`0.94458`$ and $`0.96172`$. The value $`a`$ lies inside this interval.
3. *Relation to a remark in the literature.* Hovsepyan's thesis (introduction and section 5.7.1) says that the exponent of an analytic continuation problem can differ from the harmonic measure, with reference to the half-plane with an interior interval. What is proved there is one inequality, an upper bound $`\gamma\le\gamma_1`$ for the exponent (Corollary 5.3). The comparison of the two is a numerical fit (Figure 5.5). That problem has another domain and Hilbert space norms. Nothing here depends on the remark. For the present problem and its norms both bounds are proved.
4. *Numerical tests.* They are evidence and are not used in the proof. The program `verify.py` builds explicit mixtures and filters for three band pairs down to $`\epsilon=10^{-60}`$. A least-squares version of the problem was also run at $`\epsilon=10^{-100},10^{-200},10^{-300}`$ (`runs/l2_deep.log`). For $`X=[3,6]`$, $`B=[1/2,9/10]`$ the runs support $`a=0.69197`$ and exclude $`0.66646`$, the value for a slit along the whole ray $`(-\infty,t_2]`$. For the bands of the question the corresponding two values are $`0.94864`$ and $`0.94462`$. The slopes vary with the window by a few thousandths, so the numerics are consistent with $`a`$ but do not separate it reliably from nearby values. For the question the claim rests on the proof.
5. *Not covered.* The proof needs (1). It gives no sharp power of $`\log(1/\epsilon)`$ and no leading constant. The question asks for neither.
