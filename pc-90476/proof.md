# Equal spacing minimizes the Dick energy for every pulse width up to one

## 1. Statements

Notation of the problem: $n\ge2$, $1\le k\le n-1$, $0<d\le1$, $g$ the Ramsey sensitivity with period $n$,
$f_X=\sum_j g(\cdot-x_j)$, $a_m(X)$ its Fourier coefficients, $U=(0,1,\dots,n-1)$.

**Theorem 1.** For all such $n,k,d$ and every multiset $X$ of $n$ starts modulo $n$, $E(X)\ge E(U)$. Equality holds only
if $X$ is a translate of $U$.

**Theorem 2.** For every $\lambda>0$,
$$\sum_{m\ne0}\frac{|a_m(X)|^2}{(2\pi m/n)^2+\lambda^2}\ \ge\ \sum_{m\ne0}\frac{|a_m(U)|^2}{(2\pi m/n)^2+\lambda^2},$$
with equality only for translates of $U$. Hence $\sum_{m\ge1}|a_m(X)|^2m^{-p}\ge\sum_{m\ge1}|a_m(U)|^2m^{-p}$ for $0\le p\le2$.
For $0<p<2$ equality again holds only for translates of $U$. For $p=0$ and $p=2$ we claim the inequality only.

**Addition to Theorem 2 (independent edges).** Use the pulse length as unit and $T=1/d$. Let $(a_i)_{i\in\mathbb Z}$ and $(b_i)_{i\in\mathbb Z}$ be nondecreasing with
$a_{i+n}=a_i+nT$, $b_{i+n}=b_i+nT$ and $\sum_{i=1}^n(b_i-a_i)=n$. Put $F=\sum_iH_{b_i-a_i}(\cdot-a_i)$ with $H$ from section 2. Then the resolvent comparison with the grid
($a_i=iT$, $b_i=iT+1$) holds for $F$, with equality only for translates of the grid.

Theorem 1 follows from Theorem 2. For $0<p<2$ one has $\int_0^\infty \lambda^{1-p}(\omega^2+\lambda^2)^{-1}d\lambda=c_p\,\omega^{-p}$ with
$0<c_p<\infty$. The case $p=1$ is $E$. A strict inequality at every $\lambda$ stays strict after integration. These cases keep the equality statement. The case $p=2$ is the
limit $\lambda\to0$ and the case $p=0$ is the limit $p\to0$ (the series $\sum|a_m|^2$ converges, so dominated convergence applies). Limits keep only the non-strict inequality.

**What is taken from earlier work.** The resolvent variational principle with one common boundary value goes back to the
proposers' note (sections 13 and 14, boxes). The representation of a pulse by an outer box minus two deficits, the profile $V$,
the slopes $\beta$ and $\gamma$, the two supporting lines and the computation of the slope for $s\ge1$ are in issue #4277
(sections 1 to 4), which proves the case $d\le1/25$. The present proof reuses this frame. New here are the pairing of section 3, the single maximum trial of
section 6 that needs no merging of intervals, the treatment of short pairs, the bound for $s<1$, and the explicit two-parameter
form of $V$ that makes the remaining inequalities checkable for all $\lambda$ and all $d\le1$ at once.

## 2. Units, forcing and the variational principle

Use the pulse as the unit of time. Put $T=1/d\ge1$, $B=T-1\ge0$, $a=\pi/2$. The cycle has length $nT$. Let
$$r(t)=(1-\sin at)\,1_{[0,1]}(t),\qquad h(t)=\sin at+\cos at-1=1-r(t)-r(1-t)\ \ (0\le t\le1),\quad h=0\text{ elsewhere}.$$
$h$ is symmetric about $1/2$, nonnegative, increasing on $[0,1/2]$, with maximum $\sqrt2-1<1$.
For $s\in\mathbb R$ define the signed pulse
$$H_s(t)=1_{\{t\ge0\}}-1_{\{t\ge s\}}-r(t)-r(s-t).$$
So the first two terms are $1_{[0,s)}$ for $s\ge0$ and $-1_{[s,0)}$ for $s<0$. Also $H_1=h$ almost everywhere.

Let $A=-\partial_t^2+\lambda^2$ on functions of period $nT$, and $Q(F)=\int FA^{-1}F$. Completing the square,
$$Q(F)=\max_{u}\int(2Fu-u'^2-\lambda^2u^2),\qquad u\in H^1_{\rm per}.\tag{2.1}$$
$Q(F)$ is a positive constant times $\sum_m|\hat F_m|^2/(\omega_m^2+\lambda^2)$ with $\omega_m=2\pi m/(nT)$. Changing units multiplies $\lambda$ by $d$.
So Theorem 2 is equivalent to $Q(f_X-k)\ge Q(f_U-k)$ for every $\lambda>0$ (the $m=0$ terms agree).

## 3. The pairing

Let $a_i$, $i\in\mathbb Z$, be the starts in nondecreasing order, lifted to the line with $a_{i+n}=a_i+nT$. The outer end of the pulse with start $a_i$
is $b'_i=a_i+kT+1$. Define
$$b_i=b'_{i-k}=a_{i-k}+kT+1,\qquad s_i=b_i-a_i,\qquad z_i=a_{i+1}-b_i .$$
Then $b_i$ is nondecreasing and $b_{i+n}=b_i+nT$. An index shift by one lowers $\sum_{i=1}^na_i$ by $nT$, so
$$\sum_{i=1}^ns_i=n(kT+1)-knT=n,\qquad \sum_{i=1}^nz_i=nT-n=nB.\tag{3.1}$$

**Lemma 1.** Almost everywhere $F:=f_X-k=\sum_{i\in\mathbb Z}H_{s_i}(t-a_i)$. For $X=U$ all $s_i=1$, all $z_i=B$ and $F_U=\sum_ih(t-iT)$.

*Proof.* On the line one pulse equals $1_{\{t\ge a_i\}}-1_{\{t\ge b'_i\}}-r(t-a_i)-r(b'_i-t)$, because $1-r=\sin(a\,\cdot)$ on the rise and
$1-r(b'_i-t)=\sin(a(b'_i-t))=\cos(a(t-a_i-kT))$ on the fall. (The rise and the fall do not overlap since $kT\ge1$.) Summing over $i$ and replacing the family
$(b'_i)$ by $(b_i)=(b'_{i-k})$ changes only the counting: if $I$ is the largest index with $b'_I\le t$, then the largest index with $b_i\le t$ is $I+k$. So the
sum decreases by $k$. The deficit terms are unchanged as a set. The grid values are immediate. $\square$

All that follows uses only: $a_i,b_i$ nondecreasing, quasi-periodic with period $n$ in the index and $nT$ in value, and (3.1).
These are exactly the hypotheses of the addition to Theorem 2, with $F:=\sum_iH_{s_i}(t-a_i)$.

Let $N(t)=\#\{a_i\le t\}-\#\{b_i\le t\}$ be the (relative) count, $N(t)=q-p$ if $a_q\le t<a_{q+1}$ and $b_p\le t<b_{p+1}$. Then $F(t)=N(t)-(\text{sum of deficits})$ and the deficits are nonnegative.

**Lemma 2.** Fix $t$ that is not an edge, with $p,q$ as above.
(a) If $a_j<t<b_j$ for some $j$ then $N(t)\ge1$.
(b) If exactly $m\ge1$ indices $i$ satisfy $b_i<t<a_{i+1}$ then $N(t)=1-m\le0$.
(c) If $i<j$ and $a_j<t<b_j$ then $\min(t-a_j,b_j-t)\le t-a_i$. If $j<i$ and $a_j<t<b_j$ then $\min(t-a_j,b_j-t)\le b_i-t$.

*Proof.* (a) $j\le q$ and $j\ge p+1$. (b) $b_i<t$ means $i\le p$ and $a_{i+1}>t$ means $i\ge q$. So $m=p-q+1$. (c) Monotonicity of $a$ and $b$. $\square$

## 4. The grid potential

Let $u_*=A^{-1}F_U$, $c=u_*(0)$, $C=\lambda^2c$, $V=u_*-c$ on $[0,1]$. For a trial $u=c+v$ in (2.1), using that $\int F$ is the same for $X$ and $U$,
$$Q(F)-Q(F_U)\ \ge\ \Phi(v)-\Phi_U,\qquad \Phi(v)=\int_{\rm cycle}[2(F-C)v-v'^2-\lambda^2v^2],\tag{4.1}$$
where $\Phi_U$ is the value of the same expression for $F_U$ and $v_U=u_*-c$. The number $C$ is an average of $F_U$ against the kernel of $\lambda^2A^{-1}$, which is positive of total mass one.
Hence $0<C\le\sqrt2-1<1$.

On $[0,1]$: $-V''+\lambda^2V=h-C$, $V(0)=V(1)=0$, and $V$ is symmetric. On the following low interval of length $B$ the function $v_U$ equals $-y_B$, where
$$y_z(t)=\frac C{\lambda^2}\Bigl(1-\frac{\cosh\lambda(t-z/2)}{\cosh(\lambda z/2)}\Bigr),\quad 0\le t\le z,\qquad -y_z''+\lambda^2y_z=C,\quad y_z(0)=y_z(z)=0 .$$
Matching derivatives gives $V'(0)=C\tanh(\lambda B/2)/\lambda\ge0$. On $(0,1/2)$ the function $V'$ satisfies $-(V')''+\lambda^2V'=h'>0$ with $V'(0)\ge0$, $V'(1/2)=0$. By the maximum principle
**$V'>0$ on $(0,1/2)$**. Put $M=V(1/2)$ and
$$W(t)=V(\min(t,1/2))\ (t\ge0),\quad \beta=V'(0)^2,\quad \gamma=2a\int_0^1\cos(at)V\,dt,\quad J=\int_0^1(h-C)V\,dt,\quad \alpha=\beta+\gamma,\quad K=\alpha-J .$$

**Low intervals.** Let $L(z)=\int_0^z(2Cy_z-y_z'^2-\lambda^2y_z^2)=\int_0^zCy_z=\frac{C^2}{\lambda^2}\bigl(z-\frac2\lambda\tanh\frac{\lambda z}2\bigr)$ for $z\ge0$. Then $L'(z)=\frac{C^2}{\lambda^2}\tanh^2\frac{\lambda z}2$, so $L$ is
strictly convex, $L\ge0$, $L(0)=0$ and $L'(B)=\beta$. With $S=\beta B-L(B)\ge0$,
$$L(z)\ge\beta z-S\quad(z\ge0),\qquad 0\ge\beta z-S\quad(z\le0).\tag{4.2}$$
Integrating by parts on $[0,1]$ gives $\Phi_U=n(J+L(B))$.

**Lemma 3 (explicit form).** Let $\nu=\lambda^2+a^2$ and
$$\varphi_\lambda(t)=\frac{\cosh(\lambda/2)-\cosh(\lambda(t-1/2))}{\lambda\sinh(\lambda/2)} .$$
Then $\nu V=h-\theta\varphi_\lambda$ on $[0,1]$ with
$$\theta=\frac{a+a^2\tau/\lambda}{1+\tau\coth(\lambda/2)},\quad\tau=\tanh(\lambda B/2)\in[0,1),\qquad \nu C=\theta\lambda\coth(\lambda/2)-a^2,\qquad \nu V'(0)=a-\theta .$$
Moreover $\theta_\infty(\lambda)\le\theta\le a$, where $\theta_\infty(\lambda)=(a\lambda+a^2)/(\lambda+\lambda\coth(\lambda/2))>0$ is the value at $\tau=1$. For fixed $t\in[0,1]$, $\varphi_\lambda(t)\ge0$ is nonincreasing in $\lambda$, with
limit $t(1-t)$ at $\lambda\to0$, and $t(1-t)\le\frac{\sinh(\lambda/2)}{\lambda/2}\varphi_\lambda(t)$.

*Proof.* $h/\nu$ solves $-y''+\lambda^2y=h+1-\lambda^2/\nu$, since $\sin at+\cos at$ is an eigenfunction. The symmetric solutions of the homogeneous equation are multiples of $\cosh(\lambda(t-1/2))$. So $V$, being symmetric with $V(0)=0$, has the stated form
for some $\theta$. Since $\varphi_\lambda'(0)=1$ and $h'(0)=a$, $\nu V'(0)=a-\theta$. Since $V(0)=h(0)=0$, $C=V''(0)$ and $\nu C=h''(0)-\theta\varphi_\lambda''(0)=-a^2+\theta\lambda\coth(\lambda/2)$. Insert both into $V'(0)=C\tau/\lambda$ and solve for $\theta$.
The formula is a Möbius function of $\tau$, so it is monotone on $[0,1]$ and lies between its values $a$ and $\theta_\infty$. Here $\theta_\infty\le a$ because $a\le2\le\lambda\coth(\lambda/2)$. Next,
$$\varphi_\lambda(t)=\frac{\sinh(\lambda t/2)\,\sinh(\lambda(1-t)/2)}{(\lambda/2)\sinh(\lambda/2)}$$
is the diagonal value $G(t,t)$ of the Dirichlet Green function of $-\partial^2+(\lambda/2)^2$ on $[0,1]$. This Green function decreases when the constant term increases. The last bound is $\sinh x\ge x$ used in both factors of the numerator. $\square$

## 5. Three facts about single pairs

For $s\ge2/3$ let $w_s(t)=W(\min(t,s-t))$ on $[0,s]$, zero elsewhere, and
$$q(v)=v'^2+\lambda^2v^2+2Cv,\qquad J_t(s)=\int(2H_sw_s-q(w_s)) .$$
On $[0,s]$ one has $H_s=1-r(t)-r(s-t)$. By symmetry, with $e=2(1-C)V-V'^2-\lambda^2V^2$ and $x=\min(s/2,1/2)$,
$$J_t(s)=2\int_0^{x}e\,dt+(s-1)_+\,e(1/2)-4\int_0^sr(t)W(\min(t,s-t))dt,\qquad J_t(1)=J .$$

**Lemma 4 ($s\ge1$).** $J_t(s)\ge\alpha s-K$ for $s\ge1$, with equality only at $s=1$. Also $J_t'(1^\pm)=\alpha$.

*Proof.* For $s\ge1$ differentiate. The part of $W(\min(t,s-t))$ that depends on $s$ is where $s-t<1/2$. Put $u=s-t$:
$$J_t'(s)=e(1/2)-4\int_0^{1/2}r(s-u)V'(u)\,du .$$
$r$ is nonincreasing on $[0,\infty)$ and strictly decreasing on $[0,1]$, and $V'>0$. So $J_t'$ is nondecreasing and $J_t'(s)>J_t'(1)$ for $s>1$. It remains to compute $J_t'(1)$. Multiply $-V''+\lambda^2V=h-C$ by $2V'$ and integrate over $[0,1/2]$. With $V'(1/2)=0$,
$$\beta+\lambda^2M^2+2CM=2\int_0^{1/2}hV'=2M-2\int_0^{1/2}(r(u)+r(1-u))V'(u)\,du .$$
Therefore $e(1/2)=2(1-C)M-\lambda^2M^2=\beta+2\int_0^{1/2}(r(u)+r(1-u))V'$ and
$$J_t'(1)=\beta+2\int_0^{1/2}(r(u)-r(1-u))V'(u)\,du=\beta+2a\int_0^{1/2}(\cos au+\cos a(1-u))V(u)\,du=\beta+\gamma .$$
The boundary terms vanish since $V(0)=0$ and $r(1/2)-r(1/2)=0$. For $s\le1$ the derivative is $e(s/2)-4\int_0^{s/2}r(s-u)V'(u)du$, which has the same value at $s=1$. $\square$

**Lemma 5 ($0.8\le s<1$).** With $\kappa=0.4552$ and $x=1-s$,
$$J_t(s)-(\alpha s-K)\ \ge\ x^2R,\qquad R=2a\int_0^{0.3}\sin(at)V'(t)\,dt,\qquad R>\kappa M,\tag{5.1}$$
$$2\int_{\mathbb R}(H_s)_-\,dt\ \le\ \kappa x^2 .\tag{5.2}$$

*Proof of (5.1).* Put $p=s/2\in[0.4,0.5]$, $J_t'(s)=e(p)-4\int_0^pr(2p-u)V'(u)du=:D_1(p)$. From $V''=\lambda^2V-h+C$ one gets
$e'(p)=2V'(p)[1-C-V''-\lambda^2V]=2V'(p)[1-h(p)-2V''(p)]$. With $1-h(p)=r(p)+r(1-p)$ and $-r'(t)=a\cos at$,
$$D_1'(p)=V'(p)\bigl[2r(1-p)-2r(p)-4V''(p)\bigr]+8a\int_0^p\cos(a(2p-u))V'(u)\,du .$$

*Sign of $V''$.* $\nu V''(t)=-a^2(\sin at+\cos at)+\theta\lambda\cosh(\lambda(1/2-t))/\sinh(\lambda/2)$. Both terms are nonincreasing on $[0,1/2]$. At $t=0.3$ we have $\lambda\cosh(0.2\lambda)\le2\sinh(0.5\lambda)$. Compare the power series: the claim for the coefficient of
$\lambda^{2j+1}$ is $(2j+1)\,0.04^j\le0.25^j$, that is $2j+1\le6.25^j$, which holds for all $j\ge0$. So $\nu V''(0.3)\le a(2-a(\sin0.3a+\cos0.3a))<0$ (Claim 5). Hence $V''\le0$ on $[0.3,0.5]$, and $V'(u)\ge V'(p)$ for $0.3\le u\le p$.

*Lower bound of $D_1'$.* On $[0.3,p]$ the cosine is nonnegative, so
$8a\int_{0.3}^p\cos(a(2p-u))V'\ge8V'(p)[\sin a(2p-0.3)-\sin ap]$. Also $2r(1-p)-2r(p)=-2[\sin a(1-p)-\sin ap]$. The sum of these two is nonnegative if
$4\sin a(2p-0.3)\ge3\sin ap+\sin a(1-p)$ on $[0.4,0.5]$. This is checked in Claim 5. On $[0,0.3]$, $0\le 2p-u\le1-u$ gives $\cos(a(2p-u))\ge\cos(a(1-u))=\sin au$. So $D_1'(p)\ge8a\int_0^{0.3}\sin(au)V'(u)du=4R$.
As $D_1(p)=J_t'(2p)$, $J_t''(s)=\frac12D_1'(p)\ge2R$. Taylor's formula at $s=1$ with $J_t(1)=J$ and $J_t'(1)=\alpha$ gives $J_t(s)\ge J-\alpha x+Rx^2$. Since $J-\alpha x=\alpha s-K$, the first part of (5.1) follows. The inequality $R>\kappa M$ is Claim 4. By parts, $R=2a[\sin(0.3a)V(0.3)-a\int_0^{0.3}\cos(at)V]$.

*Proof of (5.2).* Outside $[0,s]$ the function $H_s$ equals $-r(t)$ on $(s,1)$ and $-r(s-t)$ on $(s-1,0)$. Since $r(t)\le a^2(1-t)^2/2$, this part of the integral is at most $a^2x^3/3$. On $[0,s]$, $H_s(t)=\sin at+\sin a(s-t)-1$ is concave and symmetric, with
$H_s(0)=-r(s)$ and $H_s(0.1)\ge\eta:=\sin0.1a+\sin0.7a-1>0$, since $0.7\le s-0.1\le 0.9$. By concavity $H_s$ lies above its chord on $[0,0.1]$ and is nonnegative between $0.1$ and $s-0.1$. So its negative part has integral at most
$2\cdot\frac12r(s)\cdot\frac{0.1\,r(s)}{r(s)+\eta}$. This increases with $r(s)\le y:=a^2x^2/2$. Altogether
$$2\int(H_s)_-\le2x^2\Bigl[\frac{a^2x}3+\frac{0.1\,(a^4/4)\,x^2}{y+\eta}\Bigr],$$
and the bracket increases with $x\le0.2$ (note $x^2/(a^2x^2/2+\eta)$ is increasing). At $x=0.2$ twice the bracket is below $\kappa$ (Claim 4). $\square$

**Lemma 6 (short pairs).** For $0\le s\le0.8$ let
$$D(s)=4\int_s^1r(t)W(t)\,dt+2\int_0^s\bigl(r(t)+r(s-t)-1\bigr)_+W(\max(t,s-t))\,dt .$$
Then $K-\alpha s-D(s)>0$ for every $\lambda>0$ and $T\ge1$ (Claim 3).

*Reduction to a finite check.* Multiply by $\nu$ and write $v=\nu V=h-\theta\varphi_\lambda$, extended by $v(1/2)$ beyond $1/2$ when it stands for $W$. By Lemma 3,
$$\nu(K-\alpha s-D(s))=\frac{(a-\theta)^2}\nu(1-s)+\gamma[v](1-s)-\int_0^1hv+C\int_0^1v-D_s[v],\tag{5.3}$$
where $\gamma[\cdot]$ and $D_s[\cdot]$ are the linear functionals above and $\nu C=\theta\lambda\coth(\lambda/2)-a^2$.

1. *Dependence on $\theta$.* In (5.3) replace $(a-\theta)^2$ by a tangent line of this convex function. This lowers the value. The result is a quadratic polynomial in $\theta$ with leading coefficient $-\lambda\coth(\lambda/2)\int\varphi_\lambda/\nu\le0$, so it is concave.
 It is positive on an interval of $\theta$ if it is positive at both ends. The ends used are $a$ and a lower bound of $\theta_\infty$ on the $\lambda$-cell.
2. *Dependence on $s$.* By symmetry $D_s[v]=4\int_s^1rW+4\int_{s/2}^s(1-\sin at-\sin a(s-t))_+W(t)dt$. Its derivative in $s$ is
 $-4r(s)W(s)+4r(s)W(s)-2(1-2\sin(as/2))_+W(s/2)-4a\int\cos(a(s-t))W\,dt\le0$, the last integral being over the part of $(s/2,s)$ where the bracket is positive. So on $[\sigma_0,\sigma_1]$, $D_s\le D_{\sigma_0}$.
 The positive terms with factor $1-s$ are bounded with $\sigma_1$, and negative ones with $\sigma_0$.
3. *Dependence on $\lambda$.* The functionals $\gamma$, $\int h\,\cdot$, $\int\cdot$ and $D_s$ have nonnegative kernels, and $\varphi_\lambda$ is monotone in $\lambda$. On a cell $[\lambda_0,\lambda_1]$ each functional of $\varphi_\lambda$ lies between its values at $\lambda_1$ and $\lambda_0$.
 At $\lambda_0=0$ use the last bound of Lemma 3. The last cell is $[\lambda_0,\infty)$ with lower value $0$. Also $\lambda\coth(\lambda/2)$ is increasing from $2$.
4. All functionals of $h$ and $\varphi_\lambda$ are elementary. For $y''=-a^2y$ and $E''=\lambda^2E$, $\int yE=(yE'-y'E)/\nu$. For $s\le2/3$ the bracket in item 2 is nonnegative on all of $(s/2,s)$. For $s>2/3$ it is positive exactly beyond $t_0=s/2+\frac1a\arccos\frac1{2\sin(as/2)}$.

The program evaluates the resulting lower bounds in outward rounded interval arithmetic on 512 cells in $s$ and a few thousand cells in $\lambda$ covering $(0,\infty)$. The enclosures of sine, cosine and
exponential are computed in the program from Taylor polynomials with explicit remainders. Only correctly rounded IEEE addition, subtraction, multiplication and division are assumed. The smallest lower bound is above $0.0011$. The same reduction (linear in $\theta$, monotone in $\lambda$) proves $R>\kappa M$. $\square$

For $s<0$ set $D(s)=4\int_0^1rW=D(0)$. As $\alpha\ge0$, $K-\alpha s\ge K>D(0)$. So Lemma 6 holds for all $s\le0.8$.

## 6. The trial function and the comparison

Call $i$ *long* if $s_i\ge0.8$ and *short* otherwise. Let $w_i=w_{s_i}(\cdot-a_i)$ for long $i$, supported on $[a_i,b_i]$. For $z_i>0$ let $y_i=y_{z_i}(\cdot-b_i)$ on $[b_i,a_{i+1}]$, zero elsewhere. Put
$$v_+=\max_{i\ \rm long}w_i,\qquad v_-=-\max_{i:\,z_i>0}y_i,\qquad v=v_++v_- .$$
(An empty maximum is $0$.) These are periodic Lipschitz functions. By Lemma 2, $v_+>0$ only where $N\ge1$ and $v_-<0$ only where $N\le0$. So their supports have disjoint interiors and $\Phi(v)=\Phi_++\Phi_-$ with
$$\Phi_+=\int_{\rm cycle}[2Fv_+-q(v_+)],\qquad \Phi_-=\int_{\rm cycle}[2(F-C)v_--v_-'^2-\lambda^2v_-^2] .$$

**Step 1, lows.** Let $t$ be a point where exactly $m\ge1$ of the intervals $(b_i,a_{i+1})$ contain $t$. By Lemma 2(b), $F(t)\le1-m$. With $|v_-|=\max y_i$ and $0<C<1$,
$$2(F-C)v_-\ \ge\ 2(m-1)|v_-|+2C|v_-|\ \ge\ 2Cm|v_-|\ \ge\ 2C\sum_iy_i(t).$$
Almost everywhere $v_-$ and $v_-'$ coincide with $-y_i$ and $-y_i'$ for one of the indices $i$, so $v_-'^2+\lambda^2v_-^2\le\sum_i(y_i'^2+\lambda^2y_i^2)$. Integrating over a cycle and using (4.2) and (3.1),
$$\Phi_-\ \ge\sum_{1\le i\le n,\ z_i>0}L(z_i)\ \ge\ \sum_{i=1}^n(\beta z_i-S)=n(\beta B-S)=nL(B).$$

**Step 2, energy of the maximum.** $q(v)\ge0$ for $v\ge0$. Almost everywhere $(v_+,v_+')$ equals $(w_j,w_j')$ for some long $j$, or is zero. Hence $q(v_+)\le\sum_jq(w_j)$ pointwise and $\int_{\rm cycle}q(v_+)\le\sum_{j\ {\rm long},\,1\le j\le n}\int_{\mathbb R}q(w_j)$. Therefore
$$\Phi_+\ \ge\sum_{j\ \rm long}\int_{\mathbb R}\bigl[2H_{s_j}(t-a_j)v_+-q(w_j)\bigr]dt+\sum_{i\ \rm short}\int_{\mathbb R}2H_{s_i}(t-a_i)v_+\,dt,$$
both sums over $1\le i,j\le n$.

**Step 3, long pairs.** Since $0\le v_+-w_j\le M$, the $j$-th term is at least $J_t(s_j)-2M\int(H_{s_j})_-$. If $s_j\ge1$ then $H_{s_j}\ge0$: outside $[0,s_j]$ it vanishes, and inside $r(t)+r(s_j-t)\le1$. This is because both terms are nonzero only for $s_j-1\le t\le1$, where $r(s_j-t)\le r(1-t)$ and $r(t)+r(1-t)=1-h(t)\le1$. So Lemma 4 gives
at least $\alpha s_j-K$. If $0.8\le s_j<1$, Lemma 5 gives at least $\alpha s_j-K+x^2(R-\kappa M)\ge\alpha s_j-K$.

**Step 4, short pairs.** Let $i$ be short and write $s=s_i$, $t=a_i+\tau$. Every $j$ in the maximum is long, so $j\ne i$. By Lemma 2(c) and the monotonicity of $W$,
$$v_+(a_i+\tau)\le\begin{cases}W(\max(\tau,s-\tau))&\text{if }\max(\tau,s-\tau)>0,\\0&\text{otherwise.}\end{cases}$$
*Case $s\ge0$.* For $\tau>s$ the maximum is $\tau$ and $-H_s=r(\tau)$. For $\tau<0$ it is $s-\tau$ and $-H_s=r(s-\tau)$. For $0<\tau<s$, $-H_s=r(\tau)+r(s-\tau)-1$. Hence $\int2H_sv_+\ge-D(s)$.
*Case $s<0$.* For $\tau>0$, $-H_s=r(\tau)$ and $v_+\le W(\tau)$. For $\tau<s$, $-H_s=r(s-\tau)$ and $v_+\le W(s-\tau)$. For $s<\tau<0$, $v_+=0$. Hence $\int2H_sv_+\ge-4\int_0^1rW=-D(s)$.
In both cases Lemma 6 gives $\int2H_{s_i}v_+\ge-D(s_i)>\alpha s_i-K$.

**Step 5, sum.** By (3.1), $\Phi_+\ge\sum_{i=1}^n(\alpha s_i-K)=n(\alpha-K)=nJ$. With Step 1, $\Phi(v)\ge n(J+L(B))=\Phi_U$, and (4.1) gives $Q(F)\ge Q(F_U)$.

**Equality.** Suppose $Q(F)=Q(F_U)$ for some $\lambda$. Then every inequality above is an equality. Step 4 is strict, so there is no short pair. By Lemma 4 and $R>\kappa M$, all $s_i=1$.
If $T>1$ then $B,C,\beta>0$ and $S>0$. In (4.2) equality needs $z_i=B$, by strict convexity for $z_i>0$ and by $\beta z_i-S<0$ for $z_i\le0$. So $a_{i+1}=b_i+B=a_i+T$ for all $i$, a grid.
If $T=1$ then $\sum z_i=0$. If some $z_i\neq0$ then some $z_i<0$, so $a_{i+1}<b_i$ and the windows $i$ and $i+1$, both of length one, overlap on an interval where $w_i,w_{i+1}>0$. There $q(v_+)<\sum_jq(w_j)$, and Step 2 is strict. So all $z_i=0$, again a grid. $\square$

This proves Theorem 2, and with section 1 also Theorem 1.

## 7. Remarks

* The hypothesis $d\le1$ enters through $B\ge0$ (sign of $V'(0)$, convexity at $B$) and through $\tau\ge0$ in Lemma 3. For some $d>1$ the statement is false, by the examples in section 15 of the proposers' note.
* The pulse shape is used in Lemmas 3, 5 and 6. Other shapes would need their own version of the scalar checks.
* Claims 3 to 5 are inequalities between explicit elementary functions. No search over schedules enters the proof.
