# The half period survives for every damping and every switching rate

## 0. Statement

Let $`a\gt 0`$ and $`\lambda\gt 0`$. Let $`X`$ be the stationary solution of $`\ddot X+2a\dot X+(1+a^2)X=\sigma(t)`$, where $`\sigma=\pm1`$ changes sign at the
events of a Poisson process of rate $`\lambda`$. Put

- $`h=\pi a`$, $`q=e^{-h}`$, $`p=e^{-\lambda\pi}`$, $`c=\lambda\sqrt\pi/2`$,
- $`M=2(1+q)/(1+a^2)`$ and $`X_0=\coth(h/2)/(1+a^2)`$, so that $`2X_0=M/(1-q)`$,
- $`F(s)=\mathbb E\,e^{-s(X_0-X)}`$,
- $`H(s)=\exp[-x^2/(4h)+bx]`$ with $`x=\log s`$ and $`b=\frac14+(\log(\lambda\sqrt\pi)-\lambda\pi)/h`$.

For complex $`s`$ with $`|\arg s|\lt \pi/2`$ the logarithm is the principal one. We write $`x=\log s`$ throughout, so $`s\mapsto s/q`$ is $`x\mapsto x+h`$.

**Theorem 1 (answer to the question).** For every $`a\gt 0`$ and every $`\lambda\gt 0`$,

```math
\liminf_{s\to\infty}F(s)/H(s)\lt \limsup_{s\to\infty}F(s)/H(s).
```

There is no exceptional pair.

**Theorem 2 (the phase function).** There is a function $`P`$, analytic in the strip $`|\mathrm{Im}\,x|\lt \pi/2`$, with period $`h`$ and real on the real axis, such that
$`F(s)/H(s)=P(\log s)+O(s^{-1/2})`$ as $`s\to+\infty`$. Put

```math
G(\delta)=\max_{\xi\in\mathbb R}|P(\xi+i(\pi/2-\delta))|,\qquad 0\lt \delta\le\pi/2 .
```

Then

```math
\lim_{\delta\to0+}\frac{\log G(\delta)}{\log^2(1/\delta)}=\frac1{4h}=\frac1{4\pi a}.
```

Theorem 1 follows from Theorem 2. If $`P`$ were constant, $`G`$ would be constant and the limit would be $`0`$ (or $`-\infty`$ for $`P=0`$). So $`P`$ is a nonconstant
continuous periodic function on the strip, and it is nonconstant on the real axis by the identity theorem. Its values on the real axis are real, and
$`F/H-P(\log s)\to0`$, so the lower and upper limits are $`\min P\lt \max P`$ over one real period.

The existence of $`P`$ on the real axis, with error $`O(s^{-1/4})`$, is due to the note of Zhang and Cui that posed the question. The proof below does not rely on it.
The method in one line: a constant (or slowly growing) $`P`$ forces a second function $`b`$, built from the recessive solution of the same $`q`$-difference system,
to be almost periodic without zeros near the edge of the strip. Then the mean of $`\log|b|`$ stays bounded. But $`|b|`$ has the size of $`|H|`$ there, which is
$`\exp(-\log^2(1/\delta)/(4h))`$.

Constants $`C`$ depend only on $`a`$ and $`\lambda`$ and may change from line to line. Vectors have the maximum norm and matrices the induced norm (maximal row sum).

## 1. The system

The stationary solution is $`\int_0^\infty e^{-at}\sin t\,\sigma(-t)\,dt`$ at time $`0`$. The process $`\sigma(-t)`$ has the law of $`\sigma(t)`$, so in law
$`X=\int_0^\infty e^{-at}\sin t\,\sigma(t)\,dt`$. Since $`\int_0^\infty e^{-at}|\sin t|\,dt=\frac M2\sum_k q^k=X_0`$, the loss is

```math
X_0-X=\int_0^\infty e^{-at}(|\sin t|-\sin t\,\sigma(t))\,dt\in[0,2X_0].
```

Let $`f(t)=2e^{-at}\sin t`$ on $`[0,\pi]`$ and $`\Phi(t)=\int_0^tf`$. Then $`\Phi(\pi)=M`$. On $`[0,\pi]`$ the loss is $`\int f\,1\{\sigma=-1\}`$. For the time after $`\pi`$
put $`\sigma'(t)=-\sigma(\pi+t)`$. The rest of the loss is $`q`$ times the loss functional of $`\sigma'`$.

Let $`F_\pm(s)`$ be the transform given $`\sigma(0)=\pm1`$ and $`u=(F_+,F_-)^T`$. Then $`F=(F_++F_-)/2`$. The loss is bounded, so $`u`$ is entire. The Markov property at time $`\pi`$ gives

```math
u(s)=N(s)u(qs),\qquad N=p\begin{pmatrix}B&A\\ C&D\end{pmatrix}.\tag{1}
```

Here $`pA,pB,pC,pD`$ are the expectations of $`e^{-s\int f1\{\sigma=-1\}}`$ on the events $`(\sigma(0),\sigma(\pi))=(+,+),(+,-),(-,-),(-,+)`$, given $`\sigma(0)`$. The columns are
exchanged because of the sign in $`\sigma'`$. Removing $`e^{-\lambda t}`$, the pairs $`(A,B)`$ and $`(D,C)`$ are the values at $`t=\pi`$ of the solutions $`(\alpha,\beta)`$ of

```math
\alpha'=\lambda\beta,\qquad \beta'=\lambda\alpha-sf\beta\tag{2}
```

with initial values $`(1,0)`$ and $`(0,1)`$. So $`A,B,C,D`$ are entire in $`s`$, and Liouville's formula gives

```math
AC-BD=e^{-sM},\qquad \det N(s)=-p^2e^{-sM}.\tag{3}
```

**Lemma 1 (lower bound).** Let $`\kappa=\log(2p^{-2})/h`$. There is $`c_0\gt 0`$ with $`|u(s)|\ge c_0|s|^{-\kappa}e^{-2X_0\mathrm{Re}\,s}`$ for $`\mathrm{Re}\,s\ge0`$, $`|s|\ge1`$. Also $`|u(s)|\le1`$ for $`\mathrm{Re}\,s\ge0`$.

*Proof.* The upper bound holds since the loss is nonnegative. For $`\mathrm{Re}\,s\ge0`$ the entries of $`N(s)`$ have modulus at most $`1`$ for the same reason. The inverse is the adjugate divided by the
determinant, so $`|N(s)^{-1}|\le2p^{-2}e^{M\mathrm{Re}\,s}`$ and $`|u(qs)|\le2p^{-2}e^{M\mathrm{Re}\,s}|u(s)|`$. Apply this at $`s,qs,\dots,q^{n-1}s`$ with $`n`$ the least integer such that $`q^n|s|\le1`$. Then $`q\lt q^n|s|\le1`$ (or $`n=0`$ and $`|s|=1`$) and
$`n\le1+\log|s|/h`$. The exponents add up to at most $`M\mathrm{Re}\,s/(1-q)=2X_0\mathrm{Re}\,s`$. So $`|u(s)|\ge(2p^{-2})^{-n}e^{-2X_0\mathrm{Re}\,s}|u(q^ns)|`$, and $`(2p^{-2})^{-n}\ge(2p^{-2})^{-1}|s|^{-\kappa}`$. It remains to bound $`|u|`$ from below on the compact set
$`q\le|s|\le1`$, $`\mathrm{Re}\,s\ge0`$. If $`u(s)=0`$ there, then $`u(q^ks)=0`$ for all $`k`$ because $`N`$ is invertible, and $`k\to\infty`$ gives $`u(0)=0`$. But $`u(0)=(1,1)^T`$. So $`|u|`$ has a positive minimum on this set. $`\square`$

## 2. The matrices near the imaginary direction

**Lemma 2 (oscillatory bound).** Let $`C_1=2+\pi/q`$. For $`\mathrm{Re}\,s\ge0`$, $`s\ne0`$, and $`0\le u'\le u\le v\le v'\le\pi`$,

```math
\Big|\int_u^ve^{-s(\Phi(v')-\Phi(w))}dw\Big|\le C_1|s|^{-1/2},\qquad \Big|\int_u^ve^{-s(\Phi(w)-\Phi(u'))}dw\Big|\le C_1|s|^{-1/2}.
```

*Proof.* Let $`\epsilon=|s|^{-1/2}`$. The integrands have modulus at most $`1`$ since $`\Phi`$ increases. If $`\epsilon\ge\pi/2`$ the integrals are at most $`\pi\le2\epsilon`$. Let $`\epsilon\lt \pi/2`$. The parts of $`[u,v]`$ in $`[0,\epsilon]`$ and in $`[\pi-\epsilon,\pi]`$
contribute at most $`2\epsilon`$. On $`[\epsilon,\pi-\epsilon]`$ we have $`\sin t\ge\frac2\pi\min(t,\pi-t)`$, hence $`f\ge4q\epsilon/\pi`$. The function $`f`$ increases up to the point $`t^*`$ with $`\tan t^*=1/a`$ and decreases after it. So the rest of $`[u,v]`$ is a union of at most two intervals
$`[y,z]`$ on which $`1/f`$ is monotone. On each of them integrate by parts,

```math
\int_y^ze^{\pm s\Phi}dw=\Big[\frac{e^{\pm s\Phi}}{\pm sf}\Big]_y^z\mp\int_y^z\frac{e^{\pm s\Phi}}{s}\Big(\frac1f\Big)'dw .
```

After multiplication by $`e^{-s\Phi(v')}`$ or $`e^{s\Phi(u')}`$ all exponentials have modulus at most $`1`$. So the modulus is at most
$`\frac1{|s|}\big(\frac1{f(y)}+\frac1{f(z)}+|\frac1{f(y)}-\frac1{f(z)}|\big)\le\frac2{|s|}\cdot\frac{\pi}{4q\epsilon}=\frac{\pi\epsilon}{2q}`$. Two intervals give $`\pi\epsilon/q`$. $`\square`$

Define for $`s_0\ge e`$

```math
\mathcal D=\{s:\ |s|\ge s_0,\ |\arg s|\lt \pi/2,\ \mathrm{Re}\,s\ge(2/M)\log|s|\}.
```

If $`s\in\mathcal D`$ then $`s/q\in\mathcal D`$. Indeed $`(q^{-1}-1)\log|s|\ge q^{-1}-1=e^h-1\ge h`$, so $`\mathrm{Re}\,s/q\ge(2/M)\log|s|/q\ge(2/M)(\log|s|+h)`$.
Also $`|e^{-sM}|\le|s|^{-2}`$ on $`\mathcal D`$. The number $`s_0`$ is chosen large, depending on $`a`$ and $`\lambda`$ only. It is very large when $`a`$ is large. The constant $`C_1`$ of Lemma 2 is of order $`1/q=e^{\pi a}`$, the constants derived from it are at least of this order, and the expansion of $`R_s`$ in Lemma 3 needs $`q|s|\gg1`$. This is harmless for the proof, where $`a`$ and $`\lambda`$ are fixed. It matters for numerical tests, for example at $`a=3`$, where $`1/q`$ is about $`12400`$.

**Lemma 3 (endpoint integrals).** On $`\mathcal D`$,

```math
L_s:=\int_0^\pi e^{-s\Phi(w)}dw=\tfrac12\sqrt{\pi/s}+O(1/|s|),\qquad R_s:=\int_0^\pi e^{-s(M-\Phi(w))}dw=\tfrac12\sqrt{\pi/(qs)}+O(1/|s|).
```

*Proof.* Let $`\Phi(t_1)=M/2`$. On $`[t_1,\pi]`$ factor out $`e^{-sM/2}`$ and use Lemma 2 with $`u'=t_1`$. This part of $`L_s`$ is at most $`e^{-M\mathrm{Re}\,s/2}C_1|s|^{-1/2}\le C_1|s|^{-3/2}`$. On $`[0,t_1]`$ write $`\Phi(w)=w^2k(w)`$. The function $`k`$ is
smooth and positive on $`[0,t_1]`$ and $`k(0)=1`$. So $`z=w\sqrt{k(w)}=\sqrt{\Phi(w)}`$ is smooth, with derivative $`1`$ at $`0`$ and derivative $`f/(2z)\gt 0`$ on $`(0,t_1]`$. Its inverse $`\chi`$ is smooth on $`[0,Z]`$, $`Z=\sqrt{M/2}`$, and
$`\chi'(z)=\chi'(0)+zr(z)`$ with $`\chi'(0)=1`$ and $`r`$ continuously differentiable. Hence the part over $`[0,t_1]`$ equals $`\chi'(0)\int_0^Ze^{-sz^2}dz+\int_0^Ze^{-sz^2}zr(z)dz`$. The second integral is
$`[-e^{-sz^2}r/(2s)]_0^Z+\int_0^Ze^{-sz^2}r'/(2s)\,dz=O(1/|s|)`$. The first is $`\frac12\sqrt{\pi/s}-\int_Z^\infty e^{-sz^2}dz`$, and

```math
\int_Z^\infty e^{-sz^2}dz=\frac{e^{-sZ^2}}{2sZ}-\int_Z^\infty\frac{e^{-sz^2}}{2sz^2}dz
```

has modulus at most $`1/(|s|Z)`$. For $`R_s`$ replace $`w`$ by $`\pi-w`$. The exponent becomes $`\int_0^w2q\,e^{ay}\sin y\,dy=w^2k(w)`$ with $`k(0)=q`$, so $`\chi'(0)=q^{-1/2}`$. The rest of the argument is the same. The far part is now the original interval $`[0,t_1]`$, where $`M-\Phi(w)=\frac M2+\Phi(t_1)-\Phi(w)`$. Factor out $`e^{-sM/2}`$ and use the first bound of Lemma 2 with $`v'=t_1`$. $`\square`$

**Lemma 4.** For $`\mathrm{Re}\,s\ge0`$ and $`|s|\to\infty`$, uniformly,

```math
A=1+O(|s|^{-1/2}),\qquad B=\lambda R_s+O(1/|s|),\qquad D=\lambda L_s+O(1/|s|).
```

On $`\mathcal D`$ moreover $`C=c^2/(\sqrt q\,s)+O(|s|^{-3/2})`$.

*Proof.* Put $`\epsilon=|s|^{-1/2}`$ and take $`|s|`$ so large that $`\pi\lambda^2C_1\epsilon\le\frac12`$. Let $`K(t,v)=\int_v^te^{-s(\Phi(w)-\Phi(v))}dw`$ and $`E_t(v)=\int_0^ve^{-s(\Phi(t)-\Phi(w))}dw`$ for $`v\le t`$. By Lemma 2 both are at most $`C_1\epsilon`$ in modulus.

Start from $`(1,0)`$. The second equation of (2) gives $`\beta(t)=\lambda\int_0^te^{-s(\Phi(t)-\Phi(v))}\alpha(v)dv`$. Insert this in $`\alpha=1+\lambda\int_0^t\beta`$ and exchange the integrals. Then $`\alpha(t)=1+\lambda^2\int_0^tK(t,v)\alpha(v)dv`$. So $`\sup|\alpha|\le1+\frac12\sup|\alpha|`$, which gives
$`\sup|\alpha|\le2`$ and $`\sup|\alpha-1|\le2\pi\lambda^2C_1\epsilon`$. In particular $`A=\alpha(\pi)=1+O(\epsilon)`$. Integrate by parts in the formula for $`\beta`$, using $`\alpha'=\lambda\beta`$,

```math
\beta(t)=\lambda E_t(t)\alpha(t)-\lambda^2\int_0^tE_t(v)\beta(v)dv .\tag{4}
```

So $`\sup|\beta|\le2\lambda C_1\epsilon+\frac12\sup|\beta|`$ and $`\sup|\beta|\le4\lambda C_1\epsilon`$. Use (4) again at $`t=\pi`$, where $`E_\pi(\pi)=R_s=O(\epsilon)`$. It gives $`B=\lambda R_s(1+O(\epsilon))+O(\epsilon^2)=\lambda R_s+O(\epsilon^2)`$.

Start from $`(0,1)`$. Then $`\beta(t)=e^{-s\Phi(t)}+\lambda\int_0^te^{-s(\Phi(t)-\Phi(v))}\alpha(v)dv`$ and $`\alpha(t)=\lambda\int_0^te^{-s\Phi(v)}dv+\lambda^2\int_0^tK(t,v)\alpha(v)dv`$. By Lemma 2, $`\sup|\alpha|\le\lambda C_1\epsilon+\frac12\sup|\alpha|`$, so
$`\sup|\alpha|\le2\lambda C_1\epsilon`$. At $`t=\pi`$ this gives $`D=\alpha(\pi)=\lambda L_s+O(\epsilon^2)`$.

On $`\mathcal D`$ use (3), $`C=(BD+e^{-sM})/A`$. Lemma 3 gives $`\lambda L_s=c\,s^{-1/2}+O(1/|s|)`$ and $`\lambda R_s=c\,(qs)^{-1/2}+O(1/|s|)`$. So $`BD=c^2/(\sqrt q\,s)+O(|s|^{-3/2})`$, and $`|e^{-sM}|\le|s|^{-2}`$. $`\square`$

**Scaling.** From the definition of $`H`$ and $`b`$,

```math
\log H(s)-\log H(qs)=-\tfrac x2+\tfrac h4+bh=\log\big(2pc/\sqrt{qs}\big).\tag{5}
```

Put $`Y(s)=H(s)^{-1}(F_+(s),\ \sqrt s\,F_-(s)/c)^T`$. By (1) and (5),

```math
Y(s)=T_sY(qs),\qquad T_s=\frac{\sqrt{qs}}{2c}\begin{pmatrix}B&cA/\sqrt{qs}\\ \sqrt s\,C/c&D/\sqrt q\end{pmatrix},\qquad \det T_s=-\frac{\sqrt q\,s}{4c^2}e^{-sM}.\tag{6}
```

The determinant is $`\frac{qs}{4c^2}\cdot\frac{BD-AC}{\sqrt q}`$ and (3) applies. Lemmas 3 and 4 give, uniformly on $`\mathcal D`$,

```math
T_s=\Pi+O(|s|^{-1/2}),\qquad \Pi=\tfrac12\begin{pmatrix}1&1\\1&1\end{pmatrix}.\tag{7}
```

This is an entrywise check. The four entries tend to $`\frac{\sqrt{qs}}{2c}\frac{c}{\sqrt{qs}}`$, $`\frac12`$, $`\frac{\sqrt{qs}}{2c}\frac{\sqrt s}{c}\frac{c^2}{\sqrt q\,s}`$ and $`\frac{\sqrt{qs}}{2c}\frac{c}{\sqrt{qs}}`$, each equal to $`\frac12`$.

## 3. The phase function and a dual solution

Take $`s\in\mathcal D`$ and $`a_k=|s|^{-1/2}q^{k/2}`$. All $`sq^{-k}`$ lie in $`\mathcal D`$.

**Lemma 5.** For $`s\in\mathcal D`$ the limit $`\lim_kY(sq^{-k})=2P(x)(1,1)^T`$ exists, $`|P(x)|\le C|Y(s)|`$, and $`|Y(sq^{-k})-2P(x)(1,1)^T|\le Ca_k|Y(s)|`$. The function $`P`$ extends to an analytic $`h`$-periodic function on $`|\mathrm{Im}\,x|\lt \pi/2`$, with $`P(\bar x)=\overline{P(x)}`$.
For real $`s\to\infty`$, $`F(s)/H(s)=P(\log s)+O(s^{-1/2})`$.

*Proof.* Let $`V_k=Y(sq^{-k})`$. By (6) and (7), $`|V_k-\Pi V_{k-1}|\le Ca_k|V_{k-1}|`$. Since $`|\Pi|=1`$ and $`\sum a_k\lt \infty`$ uniformly, $`|V_k|\le C|V_0|`$. Since $`\Pi^2=\Pi`$, $`\Pi V_k-\Pi V_{k-1}=\Pi(V_k-\Pi V_{k-1})=O(a_k|V_0|)`$. So $`\Pi V_k`$ converges
with error $`O(a_k|V_0|)`$. Also $`V_k-\Pi V_k=(1-\Pi)(V_k-\Pi V_{k-1})=O(a_k|V_0|)`$. The limit is in the range of $`\Pi`$, which is spanned by $`(1,1)^T`$. This defines $`P`$ on $`\log\mathcal D`$, and $`P(x+h)=P(x)`$ there.
A compact subset of the strip is moved into $`\log\mathcal D`$ by a translation by a multiple of $`h`$, because $`\mathrm{Re}(sq^{-k})`$ grows like $`q^{-k}`$ and $`\log|sq^{-k}|`$ grows linearly in $`k`$. The convergence is uniform there and the $`Y(sq^{-k})`$ are analytic, so $`P`$ is analytic.
The symmetry holds because $`F_\pm`$ and $`H`$ are real on the positive axis. For real $`s=s_*q^{-k}`$ with $`s_*`$ in a fixed period interval of $`\mathcal D`$, $`|Y(s_*)|`$ is bounded and
$`F/H=\frac12(Y_1+c\,s^{-1/2}Y_2)=P(\log s)+O(s^{-1/2})`$. $`\square`$

The adjugate of $`T_s`$ is $`\Pi'+O(|s|^{-1/2})`$ on $`\mathcal D`$ with 
```math
\Pi'=\frac12\begin{pmatrix}1&-1\\-1&1\end{pmatrix}.
```
Put $`e=(1,-1)^T`$. Then $`\Pi'e=e`$ and $`|\Pi'|=1`$.

**Lemma 6 (dual solution).** For $`s\in\mathcal D`$ the limit

```math
\zeta(s)=\lim_{n\to\infty}\mathrm{adj}(T_{s/q})\,\mathrm{adj}(T_{s/q^2})\cdots\mathrm{adj}(T_{s/q^n})\,e
```

exists. It is continuous on $`\mathcal D`$, analytic in its interior, and $`\zeta(s)=e+O(|s|^{-1/2})`$ uniformly. It satisfies

```math
T_{s/q}\,\zeta(s)=\det(T_{s/q})\,\zeta(s/q).\tag{8}
```

Moreover for every $`s\in\mathcal D`$

```math
4P(x)=Y_2(s)\zeta_1(s)-Y_1(s)\zeta_2(s).\tag{9}
```

*Proof.* Let $`Q_n`$ be the product of the first $`n`$ adjugates. Then $`|Q_n|\le\prod(1+Ca_k)\le C`$ and $`Q_ne-Q_{n-1}e=Q_{n-1}(\mathrm{adj}\,T_{s/q^n}-\Pi')e=O(a_n)`$. This gives existence, uniform convergence, and $`\zeta-e=O(|s|^{-1/2})`$. By construction
$`\zeta(s)=\mathrm{adj}(T_{s/q})\zeta(s/q)`$, and $`T\,\mathrm{adj}\,T=\det T`$ gives (8). Let $`\omega(s)=\det(Y(s),\zeta(s))=Y_1\zeta_2-Y_2\zeta_1`$. By (6) and (8), with $`T=T_{s/q}`$,

```math
\omega(s/q)=\det\big(TY(s),\ (\det T)^{-1}T\zeta(s)\big)=\omega(s).
```

So $`\omega(s)=\omega(sq^{-k})`$ for all $`k`$. As $`k\to\infty`$, $`Y\to2P(x)(1,1)^T`$ and $`\zeta\to(1,-1)^T`$, so $`\omega(s)=-4P(x)`$. $`\square`$

From now on $`s_0`$ is so large that $`|\zeta_1|\ge\frac12`$ and $`|\zeta_1|,|\zeta_2|\le2`$ on $`\mathcal D`$.

**The function $`b`$.** Put

```math
g(s)=\exp\Big[\frac{x^2}{2h}+\frac{i\pi-\log(4c^2)}{h}\,x-2X_0s\Big].
```

Then $`g(s/q)=\det(T_{s/q})\,g(s)`$. Indeed the quadratic and linear terms change by $`x+\frac h2+i\pi-\log(4c^2)`$, the last term changes by $`-2X_0s(q^{-1}-1)=-sM/q`$, and $`\det T_{s/q}=-\frac{q^{-1/2}s}{4c^2}e^{-sM/q}`$ with $`q^{-1/2}=e^{h/2}`$. By (8) the vector
$`g\zeta`$ solves $`(g\zeta)(s/q)=T_{s/q}(g\zeta)(s)`$. Define on $`\mathcal D`$

```math
b(s)=\frac{Y_1(s)}{g(s)\zeta_1(s)} .
```

**Lemma 7.** If $`s\in\mathcal D`$ and $`Y_1(s)\ne0`$, then $`b(s/q)/b(s)=1+\rho(s)`$ with

```math
\rho(s)=\frac{4\,(T_{s/q})_{12}\,P(x)}{\zeta_1(s/q)\,\det(T_{s/q})\,Y_1(s)}.\tag{10}
```

*Proof.* Let $`Z=g\zeta`$ and $`T=T_{s/q}`$. Both $`Y`$ and $`Z`$ are multiplied by $`T`$, so
$`Y_1(s/q)Z_1(s)-Y_1(s)Z_1(s/q)=T_{12}(Y_2Z_1-Y_1Z_2)(s)=4T_{12}\,g(s)P(x)`$ by (9). Divide by $`Z_1(s)Z_1(s/q)`$ and then by $`b(s)`$, and use $`g(s/q)=\det(T)g(s)`$. $`\square`$

## 4. Proof of Theorem 2: upper bound

Let $`L=\log(1/\delta)`$. For $`s=re^{i\theta}`$ with $`\theta=\pi/2-\delta`$ we have $`|\log|H(s)|+\frac{\log^2r}{4h}|\le C(1+\log r)`$ for $`r\ge1`$, since $`\mathrm{Re}(x^2)=\log^2r-\theta^2`$.
Take $`r_\delta=4\pi L/(M\delta)`$ and $`r_\delta\le|s|\le r_\delta/q`$. Since $`\sin\delta\ge2\delta/\pi`$, $`\mathrm{Re}\,s\ge8L/M`$. For small $`\delta`$, $`\log|s|\le4L`$, so $`s\in\mathcal D`$. Lemma 5 and $`|u|\le1`$ give
$`|P(x)|\le C|Y(s)|\le C|s|^{1/2}/|H(s)|`$. Here $`\log|s|=L+O(\log L)`$. These $`x`$ cover one period. Hence

```math
\log G(\delta)\le\frac{L^2}{4h}+O(L\log L).\tag{11}
```

## 5. Proof of Theorem 2: lower bound

Suppose that $`\liminf_{\delta\to0}\log G(\delta)/L^2\lt 1/(4h)`$. We derive a contradiction.

**Step 1 (a long range of $`\delta`$).** By the maximum principle for the periodic analytic function $`P`$ on $`|\mathrm{Im}\,x|\le\pi/2-\delta`$, and since $`|P(\bar x)|=|P(x)|`$, the function $`G`$ is nonincreasing in $`\delta`$. By assumption there are $`\kappa_0\in(0,1/(4h))`$ and
$`\delta_j\to0`$ with $`\log G(\delta_j)\le\kappa_0\Lambda^2`$, $`\Lambda=\log(1/\delta_j)`$. Fix $`\eta\in(0,1/4)`$ with $`\kappa_1:=\kappa_0/(1-2\eta)^2\lt 1/(4h)`$ and let $`I_j=[\delta_j,\delta_j^{1-2\eta}]`$. For $`\delta\in I_j`$ we have $`L=\log(1/\delta)\ge(1-2\eta)\Lambda`$, so

```math
\log G(\delta)\le\log G(\delta_j)\le\kappa_1L^2 .\tag{12}
```

**Step 2 (a path).** Let $`\epsilon\in(0,1)`$ be small, to be fixed in terms of $`a,\lambda,\kappa_1,\eta`$ only. For $`\delta\in I_j`$ put $`\xi(\delta)=\log(\epsilon L^2/\delta)`$ and consider the segment

```math
S_\delta=\{x=t+i(\pi/2-\delta):\ \xi(\delta)\le t\le\xi(\delta)+h\}.
```

On it $`\epsilon L^2/\delta\le|s|\le\epsilon L^2/(q\delta)`$, so $`\log|s|=L+O_\epsilon(\log L)`$ and $`\frac2\pi\epsilon L^2\le\mathrm{Re}\,s\le\epsilon L^2/q`$. For large $`j`$ this lies in the interior of $`\mathcal D`$ for all $`\delta\in I_j`$, because $`\epsilon L^2`$ exceeds any fixed multiple of $`L`$. All estimates below are uniform
in $`\delta\in I_j`$ as $`j\to\infty`$.

**Step 3 ($`b`$ has no zero and is almost periodic).** For $`|s|\ge1`$, $`|Y(s)|\ge C^{-1}|u(s)|/|H(s)|`$. With Lemma 1, on $`S_\delta`$

```math
\log|Y(s)|\ge\frac{L^2}{4h}-\frac{2X_0\epsilon}{q}L^2-O_\epsilon(L\log L).
```

Let $`\gamma=\frac1{4h}-\kappa_1\gt 0`$ and require $`\epsilon(M/q^2+2X_0/q)\le\gamma/4`$. By (12), $`|P|\le|Y|/16`$ on $`S_\delta`$ for large $`j`$. From (9), $`|Y_2|\le2(4|P|+2|Y_1|)`$, so $`|Y|\le8|P|+4|Y_1|`$, and hence $`|Y_1|\ge|Y|/8\gt 0`$. Now (10), $`|(T_{s/q})_{12}|\le1`$ for large $`|s|`$, and
$`|\det T_{s/q}|^{-1}\le C|s|^{-1}e^{M\mathrm{Re}\,s/q}`$ give

```math
|\rho(s)|\le\exp\Big(\kappa_1L^2+\frac{M\epsilon}{q^2}L^2-\frac{L^2}{4h}+\frac{2X_0\epsilon}{q}L^2+O_\epsilon(L\log L)\Big)\le e^{-\gamma L^2/2}\tag{13}
```

for large $`j`$. So $`b`$ is analytic and nonzero in a neighbourhood of every $`S_\delta`$, $`\delta\in I_j`$.

**Step 4 (winding number).** Regard $`b`$ as a function of $`x`$. With the principal argument,

```math
N(\delta)=\frac1{2\pi}\Big[\int_{S_\delta}\mathrm{Im}\frac{b'(x)}{b(x)}\,dt-\arg(1+\rho(s_\delta))\Big],\qquad s_\delta=e^{\xi(\delta)+i(\pi/2-\delta)},
```

is an integer, because the integral is the change of $`\arg b`$ along $`S_\delta`$ and the ratio of the end values is $`1+\rho(s_\delta)`$. It is continuous in $`\delta`$. So $`N(\delta)=N`$ is constant on $`I_j`$. Let

```math
\mu(\delta)=\frac1h\int_{\xi(\delta)}^{\xi(\delta)+h}\log|b(t+i(\pi/2-\delta))|\,dt .
```

Since $`\partial_\delta\log|b(t+i(\pi/2-\delta))|=\mathrm{Re}(-ib'/b)=\mathrm{Im}(b'/b)`$,

```math
\mu'(\delta)=\frac{2\pi N}h+\frac1h\Big[\arg(1+\rho(s_\delta))+\xi'(\delta)\log|1+\rho(s_\delta)|\Big].
```

Here $`|\xi'(\delta)|=\frac1\delta+\frac2{L\delta}\le\frac3\delta`$. By (13) the integral over $`I_j`$ of the last term is at most a constant times $`\int e^{-\gamma L^2/2}\delta^{-1}d\delta=\int e^{-\gamma L^2/2}dL`$ over $`L\ge(1-2\eta)\Lambda`$. This tends to $`0`$. So

```math
\mu(\delta)-\mu(\delta')=\frac{2\pi N}h(\delta-\delta')+o(1),\qquad\delta,\delta'\in I_j.\tag{14}
```

**Step 5 (size of $`b`$).** On $`S_\delta`$ we have $`\log|g|=-2\log|H|-2X_0\mathrm{Re}\,s+O(\log|s|)`$, by the definitions of $`g`$ and $`H`$. By Lemma 1, $`\log|Y_1|\ge\log|Y|-\log8\ge-\log|H|-2X_0\mathrm{Re}\,s-O(\log|s|)`$. Since $`|u|\le1`$, $`\log|Y_1|\le-\log|H|`$. Therefore

```math
\log|H|-O(\log|s|)\le\log|b|\le\log|H|+2X_0\mathrm{Re}\,s+O(\log|s|),
```

and with $`C_4=2X_0/q`$, which does not depend on $`\epsilon`$,

```math
\Big|\mu(\delta)+\frac{L^2}{4h}\Big|\le C_4\epsilon L^2+O_\epsilon(L\log L).\tag{15}
```

**Step 6 (contradiction).** Require also $`C_4\epsilon\le\eta/(32h)`$. This fixes $`\epsilon`$. Let $`\delta^{(m)}=\delta_j^{1-m\eta}`$, $`m=0,1,2`$, with $`\log(1/\delta^{(m)})=(1-m\eta)\Lambda`$. By (15), and since $`1-(1-\eta)^2\ge\eta`$,

```math
|\mu(\delta^{(0)})-\mu(\delta^{(1)})|\ge\frac{\eta\Lambda^2}{4h}-2C_4\epsilon\Lambda^2-o(\Lambda^2)\ge\frac{\eta\Lambda^2}{8h}
```

for large $`j`$. Also by (15), $`|\mu(\delta^{(1)})-\mu(\delta^{(2)})|\le\Lambda^2/h`$ for large $`j`$. With (14) and $`\delta^{(2)}-\delta^{(1)}\ge\frac12\delta^{(2)}`$ this gives $`|N|\le C\Lambda^2/\delta^{(2)}`$. Put this back in (14),

```math
|\mu(\delta^{(0)})-\mu(\delta^{(1)})|\le\frac{2\pi|N|}h\,\delta^{(1)}+o(1)\le C\Lambda^2\,\delta_j^{\eta}+o(1)\to0 .
```

This contradicts the lower bound $`\eta\Lambda^2/(8h)`$. So $`\liminf\log G/L^2\ge1/(4h)`$. With (11) the limit exists and equals $`1/(4h)`$. Theorems 1 and 2 are proved. $`\square`$

## 6. Two consequences

**Corollary 1 (harmonics).** Let $`P(x)=\sum_np_ne^{2\pi inx/h}`$. Then

```math
\limsup_{n\to\infty}\frac{\log|p_n|+\pi^2n/h}{\log^2n}=\frac1{4h}.
```

In particular infinitely many harmonics are present, for all $`a,\lambda\gt 0`$.

*Proof.* $`P`$ is real on the real axis, so $`|p_{-n}|=|p_n|`$. Shifting the contour gives $`|p_n|\le G(\delta)e^{-(2\pi n/h)(\pi/2-\delta)}`$ for $`n\ge1`$. With $`\delta=1/n`$ and (11), $`\log|p_n|\le-\pi^2n/h+\frac{\log^2n}{4h}(1+o(1))`$. Suppose the upper limit is below some $`\kappa\lt 1/(4h)`$, with $`\kappa\gt 0`$. Then
$`G(\delta)\le C+2\sum_{n\ge1}\exp(\kappa\log^2n-2\pi n\delta/h)`$. Let $`\tau\gt 0`$. The terms with $`n\le\delta^{-1-\tau}`$ add up to at most $`\delta^{-1-\tau}\exp(\kappa(1+\tau)^2L^2)`$. For $`n\gt \delta^{-1-\tau}`$ and small $`\delta`$ we have $`\kappa\log^2n\le\pi n\delta/h`$, so these terms add up to at most $`C/\delta`$. Thus
$`\limsup\log G/L^2\le\kappa(1+\tau)^2`$ for every $`\tau\gt 0`$, against Theorem 2. $`\square`$

**Corollary 2 (moments).** Let $`s_n=2n/X_0`$. Then $`\dfrac{\mathbb E(X/X_0)^{2n}}{2H(s_n)}=P(\log s_n)+O(n^{-1/2})`$, and this sequence does not converge, for all $`a,\lambda\gt 0`$.

*Proof.* The law of $`X`$ is symmetric. With $`y=(X_0-X)/X_0`$, $`\mathbb E(X/X_0)^{2n}=2\mathbb E[(1-y)^{2n}1\{X\gt 0\}]`$ and $`F(s_n)=\mathbb E\,e^{-2ny}`$. The part of $`F(s_n)`$ with $`X\le0`$ is at most $`e^{-2n}`$. For $`0\le y\le1`$, $`0\le1-e^y(1-y)=\sum_{k\ge2}\frac{k-1}{k!}y^k\le y^2`$, since the coefficients add up to $`1`$. Hence
$`0\le e^{-2ny}-(1-y)^{2n}=e^{-2ny}[1-(e^y(1-y))^{2n}]\le2ny^2e^{-2ny}`$, and the difference of the expectations is at most $`2nX_0^{-2}F''(s_n)`$. The loss is nonnegative, so Cauchy's estimate on the circle of radius $`r=s/\log s`$ gives $`F''(s)\le2r^{-2}F(s-r)`$.
Since $`\log(s-r)=\log s+O(1/\log s)`$, $`H(s-r)\le CH(s)`$, and $`F(s-r)\le CH(s)`$. So the difference divided by $`H(s_n)`$ is $`O(\log^2n/n)`$, and $`e^{-2n}/H(s_n)`$ is smaller. Lemma 5 gives the formula. The numbers $`s_n`$ tend to infinity and $`s_{n+1}/s_n\to1`$, so $`\log s_n`$ is dense modulo $`h`$ in the limit.
Every value of $`P`$ on the real axis is a limit point, and $`P`$ is not constant there. $`\square`$

## 7. Which feature of the model is used

Nonconstancy is not automatic for such recursions. For $`\Xi(s)=\prod_{k\ge1}\frac12(1+e^{-2^{-k}s})=(1-e^{-s})/s`$ the product $`s\,\Xi(s)`$ tends to $`1`$, so the periodic factor of period $`\log2`$ is constant. In that example the normalization $`1/s`$ is a power, so its modulus is no smaller near the imaginary axis than the transform is allowed to be, and the argument of section 5 does not start.
Here the solution $`u`$ is bounded below by a power near the imaginary axis (Lemma 1), while $`|H|`$ is there as small as $`\exp(-\log^2|s|/(4h))`$. Step 5 uses exactly this gap. It holds for every $`a,\lambda\gt 0`$.

There is a general theorem of Hilberdink on forced oscillation, quoted in Bergweiler, arXiv:1912.09897, Remark 3.2. It says that no entire function $`f`$ satisfies $`\log M(r,f)=h_0(\log r)+o(1)`$ for the maximum modulus $`M(r,f)`$ when $`h_0''\gt 0`$, $`h_0'\to\infty`$ and $`h_0''`$ has a finite limit. It does not apply here. By symmetry of the law of $`X`$, $`F(-r)=e^{2X_0r}F(r)`$, so $`\log M(r,F)`$ grows linearly in $`r`$ and $`h_0''`$ has no finite limit. Moreover the question concerns the direction in which $`F`$ decays, not its maximum modulus.

The proof does not give a numerical lower bound for $`\max P-\min P`$. On the real axis the variation can be very small, since Corollary 1 allows a first harmonic of the order $`e^{-\pi^2/h}=e^{-\pi/a}`$ when $`a`$ is small.
