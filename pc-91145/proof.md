# The resolution law holds with no restriction on the ice margins

## 0. Statement

**Model.** $`S(x)=1-x^2/2`$ on $`[-1,1]`$. Open water is $`(-b,a)`$ with $`0\lt a,b\lt 1`$. For an integer $`N\ge1`$ and $`0\lt d\lt 1`$,

```math
T(x)=\sum_{j=0}^{2N}t_jP_j(x),\quad \dot t_j=-l_jt_j+\frac{2j+1}{4}\Big(\int_{-1}^1SP_j+\int_{-b}^aSP_j\Big),\quad l_j=1+d^2j(j+1),
```

```math
\dot a=T(a)-h,\qquad \dot b=T(-b)-h .
```

An equilibrium is admissible if every eigenvalue of the full linearization has strictly negative real part, $`T\gt h`$ on $`(-b,a)`$, and $`T\lt h`$ on $`[-1,-b)\cup(a,1]`$. $`M(d)`$ is the supremum of all $`N\ge1`$ for which some $`h`$ has at least two admissible equilibria (ordered pairs $`(a,b)`$), and $`0`$ if there is no such $`N`$. Put

```math
L=\log(1/d),\qquad H=d^{-3}L^{-2}.
```

**Theorem.** $`\displaystyle\lim_{d\downarrow0}d^3\log^2(1/d)\,M(d)=\frac1{3\pi}`$.

More precisely, for every $`\kappa\gt 1/(3\pi)`$ there is $`d_0(\kappa)\gt 0`$ such that for $`0\lt d\lt d_0`$ and every $`N\ge\kappa H`$ no $`h`$ has two linearly stable equilibria. The temperature sign conditions are not needed for this half. For every $`\kappa\lt 1/(3\pi)`$ and all small $`d`$ there are $`N\ge\kappa H`$ and $`h`$ with two admissible equilibria.

**Credit.** The question, the constant, the two by two stability test, the lower bound, and the upper bound for margins $`a,b\le c`$ with a fixed $`c\lt 1`$ are due to X. Zhang and Z. Cui (note, sections 4 to 20, see `sources.md`). Their section 21 lists what was missing, namely uniform control when a cap shrinks to a pole, and suggests a comparison on the scales $`1/N`$, $`d`$ and $`\gg d`$. New here are Lemmas 2 to 9 in the form uniform up to the poles, the polar exclusion (Proposition 10), the exclusion of unequal margins including the neighbourhood of the polar fold (Proposition 11), and therefore the global upper bound. The equatorial part and the lower bound are proved again below, so that the argument is complete in this file.

**Conventions.** $`\kappa\gt 0`$ is fixed and $`N\ge\kappa H`$ with no upper limit. $`n=2N`$ is the largest degree. $`C,c\gt 0`$ denote constants that depend only on $`\kappa`$ and may change from line to line. They never depend on $`N`$, $`d`$ or the margins. "For small $`d`$" means for $`0\lt d\lt d_0(\kappa)`$. The number $`d_0`$ depends on $`\kappa`$ and shrinks as $`\kappa`$ decreases (see section 10). Since $`n\ge2\kappa d^{-3}L^{-2}`$,

```math
\frac1{d^2n}\le CdL^2,\qquad \frac1{d^2n^2}\le Cd^4L^4,\qquad nd\ge 2\kappa d^{-2}L^{-2}\to\infty. \tag{0}
```

## 1. Colatitudes and the stability test

Write $`a=\cos\alpha`$, $`b=\cos\beta`$ with $`\alpha,\beta\in(0,\pi/2)`$. These are the angular radii of the two caps. From now on $`S(\alpha)=1-\tfrac12\cos^2\alpha`$ and $`P_j(\alpha)`$ is short for $`P_j(\cos\alpha)`$. Primes on functions of an angle are derivatives in the angle. Let $`s(\alpha)=S(\alpha)\sin\alpha`$, $`\lambda_j=j(j+1)`$ and

```math
w_j=\frac{2j+1}{2l_j},\qquad C_j(\beta)=\int_{\cos\beta}^1S(x)P_j(x)\,dx,\qquad C_j'=sP_j .
```

For fixed margins the stationary temperature is $`t_j=\frac{2j+1}{4l_j}(\cdot)`$. The forcing is $`S`$ minus half of $`S`$ on the two caps. Since $`S`$ has degree two, the part from $`S`$ is the exact function

```math
U(\alpha)=\frac56+\frac{S(\alpha)-5/6}{1+6d^2},\qquad U-d^2\Delta U=S,\qquad U'=\frac{\sin\alpha\cos\alpha}{1+6d^2},
```

where $`\Delta f=f''+\cot\alpha f'`$. By $`P_j(-x)=(-1)^jP_j(x)`$ the edge temperatures are $`T(a)=E_n(\alpha,\beta)`$ and $`T(-b)=E_n(\beta,\alpha)`$ with

```math
E_n(\alpha,\beta)=U(\alpha)-G_n(\alpha)-X_n(\alpha,\beta),
```

```math
G_n(\alpha)=\frac12\sum_{j\le n}w_jP_j(\alpha)C_j(\alpha),\qquad X_n(\alpha,\beta)=\frac12\sum_{j\le n}(-1)^jw_jP_j(\alpha)C_j(\beta).
```

Subscripts 1 and 2 denote partial derivatives in the first and second argument. Because $`C_j'=sP_j`$,

```math
\partial_2E_n(\alpha,\beta)=-k_n(\alpha,\beta)s(\beta),\qquad k_n(\alpha,\beta)=\frac12\sum_{j\le n}(-1)^jw_jP_j(\alpha)P_j(\beta)=k_n(\beta,\alpha).
```

**Lemma 1 (Zhang and Cui).** An equilibrium is linearly stable if and only if the symmetric matrix

```math
\mathcal M=\begin{pmatrix}s(\alpha)A&-k\,s(\alpha)s(\beta)\\-k\,s(\alpha)s(\beta)&s(\beta)D\end{pmatrix},\quad A=\partial_1E_n(\alpha,\beta),\quad D=\partial_1E_n(\beta,\alpha),\quad k=k_n(\alpha,\beta),
```

is positive definite. In particular stability implies

```math
A\gt 0,\qquad D\gt 0,\qquad AD\gt k^2s(\alpha)s(\beta).
```

*Proof.* In the variables $`(t,a,b)`$ the linearization is

```math
\mathcal A=\begin{pmatrix}-\Lambda&\Gamma V^{t}\Sigma\\V&J\end{pmatrix},
```

where $`\Lambda=\mathrm{diag}(l_j)`$, $`\Gamma=\mathrm{diag}((2j+1)/4)`$, $`\Sigma=\mathrm{diag}(S(a),S(b))`$, $`V`$ has rows $`(P_j(a))_j`$ and $`(P_j(-b))_j`$, and $`J=\mathrm{diag}(T'(a),-T'(-b))`$ with derivatives in $`x`$. Let $`Q=\mathrm{diag}(\Gamma^{-1},\Sigma)`$, which is positive. Then

```math
Q\mathcal A=\begin{pmatrix}-\Gamma^{-1}\Lambda&V^t\Sigma\\\Sigma V&\Sigma J\end{pmatrix}
```

is symmetric, and $`\mathcal A`$ is similar to the symmetric matrix $`Q^{-1/2}(Q\mathcal A)Q^{-1/2}`$. So all eigenvalues of $`\mathcal A`$ are negative if and only if $`Q\mathcal A`$ is negative definite. The block $`-\Gamma^{-1}\Lambda`$ is negative definite. By the Schur complement the condition is that $`\Sigma(J+V\Lambda^{-1}\Gamma V^t\Sigma)=\Sigma B_n`$ is negative definite. Here $`B_n`$ is the Jacobian of $`(T(a),T(-b))`$ as a function of $`(a,b)`$, with $`t`$ replaced by its stationary value. Since $`\partial_a=-(\sin\alpha)^{-1}\partial_\alpha`$, multiplying $`\Sigma B_n`$ on both sides by $`\mathrm{diag}(\sin\alpha,\sin\beta)`$ gives $`-\mathcal M`$. $`\square`$

## 2. The continuum edge temperature

Let $`I`$ be the solution of $`I-d^2\Delta I=0`$ on $`(0,\pi)`$ that is regular at $`0`$, with $`I(\pi/2)=1`$, and $`B(\alpha)=I(\pi-\alpha)`$. From $`(\sin\alpha\,I')'=d^{-2}\sin\alpha\,I`$ and the sign of $`I`$ at $`0`$ we get $`I\gt 0`$ and $`I'\gt 0`$ on $`(0,\pi)`$. Hence $`B\gt 0`$, $`B'\lt 0`$. The number

```math
W=d^2\sin\alpha\,(I'B-IB')\gt 0
```

is constant, and $`(1-d^2\Delta)^{-1}`$ acts on functions of $`\alpha`$ by the kernel $`K(\alpha,\alpha')=I(\min)B(\max)/W`$ with respect to $`\sin\alpha'd\alpha'`$. Put

```math
p=dI'/I,\qquad q(\alpha)=-dB'/B=p(\pi-\alpha),\qquad J(\alpha)=\int_0^\alpha I\,s\,dt .
```

**Lemma 2 (exact formulas).** For the full series ($`n=\infty`$),

```math
G_\infty=\frac{BJ}{2W}=\frac{Up-dU'}{2(p+q)},\qquad X_\infty(\alpha,\beta)=\tfrac12I(\alpha)D_0(\beta),\qquad D_0=\frac JW=I\,\tilde q,\qquad \tilde q=\frac dW\sin\beta\,(Up-dU').
```

With $`e:=U-G_\infty`$ and $`m:=q-p`$,

```math
e=\frac34U+\frac{U\,m}{4(p+q)}+\frac{dU'}{2(p+q)} .\tag{1}
```

Moreover $`0\lt D_0\le\frac12`$ on $`(0,\pi/2]`$, and $`0\lt I'(\alpha)\le\alpha I(\alpha)/d^2`$ on $`(0,\pi/2]`$.

*Proof.* The northern cap contributes $`\frac12\int_0^\alpha K(\alpha,t)s(t)dt=BJ/(2W)`$ at its edge. The southern cap contributes $`\frac12I(\alpha)W^{-1}\int_{\pi-\beta}^{\pi}B(t)S(t)\sin t\,dt=\frac12I(\alpha)J(\beta)/W`$. Since $`s=\sin\cdot(U-d^2\Delta U)`$ and $`\sin\cdot I=d^2(\sin\cdot I')'`$, integration by parts gives

```math
J=d^2\sin\alpha\,(UI'-IU')=d\sin\alpha\,I\,(Up-dU').
```

Also $`W=d\sin\alpha\,IB(p+q)`$. This gives the formulas for $`G_\infty`$ and $`D_0`$. Formula (1) follows from $`p/(p+q)=\frac12-\frac{m}{2(p+q)}`$.

For $`\beta\le\pi/2`$ we have $`J(\beta)\le\int_0^{\pi/2}I\sin=d^2I'(\pi/2)`$, and $`W=2d^2I'(\pi/2)`$ by evaluating at $`\pi/2`$. So $`D_0\le\frac12`$. Finally $`\sin\alpha\,I'=d^{-2}\int_0^\alpha I\sin\le d^{-2}I(\alpha)(1-\cos\alpha)`$, so $`I'\le d^{-2}I\tan(\alpha/2)\le\alpha I/d^2`$ on $`(0,\pi/2]`$. $`\square`$

The series with all degrees equals this continuum temperature at the edges. The coefficients agree by integrating the equation against $`P_j`$. The series converges uniformly on compact sets of $`(0,\pi/2)^2`$ by $`|P_j|\le1`$ and Lemma 6 below, and two continuous functions with the same Legendre coefficients are equal.

**Lemma 3 (the Riccati variable).** Let $`\delta=d\cot\theta`$, $`\rho=\sqrt{1+\delta^2/4}`$ and $`p_*=\rho-\delta/2`$. There are absolute constants $`K_0,C`$ such that for small $`d`$, for $`\theta\in[K_0d,\pi-K_0d]`$ and $`k=0,1,2,3`$,

```math
|\partial_\theta^k(p-p_*)|\le Cd^2(\sin\theta)^{-2-k}. \tag{2}
```

*Proof.* From $`d^2I''=I-d^2\cot\theta I'`$ we get

```math
dp'=1-p^2-\delta p=-(p-p_*)(p+p_*+\delta).
```

*Bounds on $`p`$.* $`p\gt 0`$. Since $`dp'\lt 1`$ and $`p(0)=0`$, $`p\le\theta/d\le1`$ on $`(0,d]`$. On $`[d,\pi/2]`$ the value $`1`$ cannot be crossed upward since there $`dp'=-\delta\le0`$ at $`p=1`$. On $`[\pi/2,\pi-d]`$ we have $`|\delta|\le d\cot d\le1`$ and at $`p=2`$ we get $`dp'=-3-2\delta\le-1`$. So $`0\lt p\le2`$ on $`(0,\pi-d]`$.

*The case $`k=0`$.* Let $`y=p-p_*`$ and $`\zeta=d\,\partial_\theta p_*`$. Then $`dy'=-(p+p_*+\delta)y-\zeta`$. On $`[d,\pi-d]`$ we have $`|\delta|\le1`$, so $`p+p_*+\delta\ge\rho+\delta/2\ge(\sqrt5-1)/2\gt 0.6`$. Also $`|\zeta|\le d|\delta'|=d^2\sin^{-2}\theta`$. Therefore

```math
|y(\theta)|\le e^{-0.6(\theta-d)/d}|y(d)|+\frac1d\int_d^\theta e^{-0.6(\theta-t)/d}\frac{d^2}{\sin^2t}\,dt .
```

For $`d\le t\le\theta\le\pi-d`$ we have $`\sin\theta\le\sin t+(\theta-t)`$ and $`\sin t\ge\sin d`$, so

```math
\frac{\sin\theta}{\sin t}\le1+C\frac{\theta-t}d. \tag{3}
```

With $`\tau=(\theta-t)/d`$ the integral is at most $`d^2\sin^{-2}\theta\int_0^\infty e^{-0.6\tau}(1+C\tau)^2d\tau`$. With $`t=d`$ in (3), $`e^{-0.6(\theta-d)/d}\le C(1+(\theta-d)/d)^{-2}\le Cd^2\sin^{-2}\theta`$. This proves $`|y|\le C_1d^2\sin^{-2}\theta`$ on $`[d,\pi-d]`$.

*Derivatives.* Choose $`K_0`$ so that $`|y|\le\frac12`$ on $`[K_0d,\pi-K_0d]`$. We have $`|\delta^{(i)}|\le Cd\,(\sin\theta)^{-1-i}\le Cd^{-i}`$ on $`[d,\pi-d]`$. Differentiating $`dp'=1-p^2-\delta p`$ $`k`$ times expresses $`dp^{(k+1)}`$ by products $`p^{(i)}p^{(k-i)}`$ and $`\delta^{(i)}p^{(k-i)}`$. If $`|p^{(i)}|\le Cd^{-i}`$ for $`i\le k`$, every product is at most $`Cd^{-k}`$, so $`|p^{(k+1)}|\le Cd^{-k-1}`$. By induction $`|p^{(k)}|\le Cd^{-k}`$ on $`[d,\pi-d]`$. The same holds for $`p_*`$, a smooth function of $`\delta`$, and so for $`y`$. Since $`p+p_*+\delta=y+2\rho`$, differentiating $`dy'=-(y+2\rho)y-\zeta`$ $`k`$ times gives

```math
dy^{(k+1)}=-2(y+\rho)y^{(k)}-R_k,
```

where by the product rule

```math
R_k=\sum_{0\lt i\lt k}\binom kiy^{(i)}y^{(k-i)}+2\sum_{0\le i\lt k}\binom kiy^{(i)}\rho^{(k-i)}+\zeta^{(k)} .
```

For $`m\ge1`$, $`|\rho^{(m)}|\le Cd^2(\sin\theta)^{-2-m}`$, because $`\rho`$ is a smooth function of $`\delta^2`$. Likewise $`|\zeta^{(k)}|\le Cd^2(\sin\theta)^{-2-k}`$. Let $`1\le k\le3`$ and assume (2) for all smaller orders. Each product in the two sums is at most $`Cd^4(\sin\theta)^{-4-k}\le Cd^2(\sin\theta)^{-2-k}`$, since $`d\le C\sin\theta`$. So $`|R_k|\le Cd^2(\sin\theta)^{-2-k}`$. On $`[K_0d,\pi-K_0d]`$ the coefficient satisfies $`2(y+\rho)\ge1`$. With $`\theta_0=K_0d`$ this gives

```math
|y^{(k)}(\theta)|\le e^{-(\theta-\theta_0)/d}|y^{(k)}(\theta_0)|+\frac1d\int_{\theta_0}^\theta e^{-(\theta-t)/d}|R_k(t)|\,dt .
```

By the crude bound, $`|y^{(k)}(\theta_0)|\le Cd^{-k}\le Cd^2(\sin\theta_0)^{-2-k}`$. By (3), $`(\sin t)^{-2-k}\le(\sin\theta)^{-2-k}(1+C\tau)^{2+k}`$ with $`\tau=(\theta-t)/d`$, for $`\theta_0\le t\le\theta`$. As $`\int_0^\infty e^{-\tau}(1+C\tau)^{2+k}d\tau\lt \infty`$ and $`e^{-\tau}(1+C\tau)^{2+k}`$ is bounded, both terms are at most $`Cd^2(\sin\theta)^{-2-k}`$. This is (2) for order $`k`$. $`\square`$

Now $`p_*(\pi-\alpha)-p_*(\alpha)=\delta(\alpha)`$ and $`p_*(\pi-\alpha)+p_*(\alpha)=2\rho`$. For $`\alpha\in[K_0d,\pi/2]`$ and up to three derivatives, each of which costs a factor $`\alpha^{-1}`$,

```math
m=d\cot\alpha+O(d^2\alpha^{-2}),\qquad p+q=2+O(d^2\alpha^{-2}).
```

Insert this in (1). For $`\alpha\in[K_0d,\pi/2]`$ and $`k=0,1,2,3`$,

```math
\partial^k\Big(e-\frac34U-\frac d8U\cot\alpha-\frac d4U'\Big)=O(d^2\alpha^{-2-k}). \tag{4}
```

**The fold.** Let $`\theta_*=(d/12)^{1/3}`$ and $`\alpha_0=\frac9{10}\theta_*`$.

**Lemma 4.** For small $`d`$ the following hold.

(a) There is an absolute constant $`K_1\ge K_0`$ with $`e'(\alpha)\le-\frac1{100}d\alpha^{-2}`$ for $`K_1d\le\alpha\le\alpha_0`$.

(b) $`e''\ge\frac12`$ and $`|e'''|\le Cd^{-1/3}`$ on $`[\alpha_0,\pi/8]`$.

(c) $`e'=\frac34\sin\alpha\cos\alpha+O(d)`$ on $`[\pi/16,\pi/2]`$. In particular $`e'\ge\frac18`$ on $`[\pi/16,3\pi/8]`$ and $`e'\ge-Cd`$ on $`[3\pi/8,\pi/2]`$.

*Proof.* We have $`(U\cot\alpha)'=-U\sin^{-2}\alpha+U'\cot\alpha`$, where $`0\le U'\cot\alpha\le1`$, and $`U\ge\frac12-Cd^2`$. By (4),

```math
e'\le\frac34\alpha-\frac{d}{16\sin^2\alpha}(1-Cd^2)+Cd+Cd^2\alpha^{-3}\le\frac d{\alpha^2}\Big[\frac{3\alpha^3}{4d}-\frac1{16}+C\alpha^2+\frac{C\,d}{\alpha}+Cd^2\Big].
```

For $`\alpha\le\alpha_0`$ the first term in the bracket is at most $`\frac34\cdot\frac{0.729}{12}\lt 0.0456`$, and $`\frac1{16}=0.0625`$. Take $`K_1`$ large and then $`d`$ small. This is (a).

For (b), $`(U\cot\alpha)''=2U\sin^{-2}\alpha\cot\alpha-2U'\sin^{-2}\alpha+U''\cot\alpha\ge-C/\alpha`$. So (4) gives $`e''\ge\frac34\cos2\alpha-Cd/\alpha-Cd-Cd^2\alpha^{-4}\ge\frac34\cos\frac\pi4-Cd^{2/3}`$, and $`\frac34\cos\frac\pi4\gt 0.53`$. The third derivative is $`O(1+d\alpha^{-4}+d^2\alpha^{-5})=O(d^{-1/3})`$. Part (c) is (4) with $`k=1`$, and $`\frac38\sin\frac\pi8\gt 0.14`$. $`\square`$

**Lemma 5 (the interaction term).** On $`[\pi/16,\pi/2]`$, $`I(\alpha)=e^{-(\pi/2-\alpha)/d}r(\alpha)`$ with $`r=(\sin\alpha)^{-1/2}(1+O_{C^3}(d))`$. Also $`W=2d(1+O(d^2))`$ and $`\tilde q=\frac12\sin\beta\,U(\beta)+O_{C^3}(d)`$ there. For $`\alpha\le\pi/8`$, $`I(\alpha)\le e^{-1/d}`$ for small $`d`$. On $`[\alpha_0,\pi/8]`$ the derivatives up to order three of $`I`$ and $`D_0`$ are at most $`e^{-1/(2d)}`$.

*Proof.* $`(\log r)'=(p-1)/d=-\frac12\cot\alpha+O_{C^3}(d)`$ by Lemma 3, and $`r(\pi/2)=1`$. $`W=2dp(\pi/2)`$ and $`p(\pi/2)=1+O(d^2)`$. The formula for $`\tilde q`$ follows from Lemma 2. Next $`I(\pi/8)=\exp(-d^{-1}\int_{\pi/8}^{\pi/2}p)`$ and the integral tends to $`3\pi/8\gt 1.1`$. On $`[\alpha_0,\pi/8]`$ all derivatives of $`p`$ and $`\tilde q`$ up to order three are bounded by powers of $`d^{-1}`$, by Lemma 3. $`\square`$

## 3. Lower bound for the polar slope in the continuum

**Lemma 6a (identity).** Let $`\Phi(\gamma)=I(0)B(\gamma)/W`$. For $`0\lt \alpha\lt \pi/2`$ define $`\gamma(\varphi)`$ by $`\sin\frac\gamma2=\sin\alpha\,|\sin\frac\varphi2|`$. Then

```math
\Sigma(\alpha):=\frac{B I+d^2B'I'}{W}=\frac1{2\pi}\int_0^{2\pi}\Phi(\gamma(\varphi))(1-\cos\varphi)\,d\varphi\gt 0 .
```

*Proof.* $`\Phi=K(0,\cdot)`$ solves $`\Phi-d^2\Delta\Phi=0`$ away from the pole, and $`-d^2\sin\gamma\,\Phi'(\gamma)\to1`$ as $`\gamma\to0`$. Hence $`\Phi/(2\pi)`$, as a function of the angular distance, is the kernel of $`(1-d^2\Delta)^{-1}`$ on the unit sphere with respect to area. Apply it to $`f(\alpha')`$ and to $`f(\alpha')\cos\varphi'`$. Let $`\gamma`$ be the distance between points with colatitudes $`\alpha,\alpha'`$ and longitude difference $`\varphi`$. The first gives $`K(\alpha,\alpha')=\frac1{2\pi}\int\Phi(\gamma)d\varphi`$. The second gives the kernel of the operator $`y\mapsto y-d^2(y''+\cot\alpha\,y'-\sin^{-2}\alpha\,y)`$ as $`K_1(\alpha,\alpha')=\frac1{2\pi}\int\Phi(\gamma)\cos\varphi\,d\varphi`$. Differentiating the equations of $`I`$ and $`B`$ shows that $`I'`$ and $`B'`$ solve the homogeneous equation of this second operator. $`I'`$ is regular at $`0`$ and $`B'`$ is regular at $`\pi`$. Using $`d^2I''=I-d^2\cot\alpha\,I'`$ and the same for $`B`$,

```math
d^2\sin\alpha\,(I''B'-I'B'')=\sin\alpha\,(IB'-I'B)=-W/d^2 .
```

So $`K_1(\alpha,\alpha')=-d^2I'(\min)B'(\max)/W`$. Let $`\alpha'\to\alpha`$. The integrals converge by dominated convergence, since $`\Phi`$ has only a logarithmic singularity. For $`\alpha'=\alpha`$, $`1-\cos\gamma=\sin^2\alpha(1-\cos\varphi)`$, which is the stated relation. Subtract the two formulas. $`\square`$

**Lemma 6b.** For $`0\lt \gamma\le\pi/2`$, $`\Phi(\gamma)\ge d^{-2}\big[K_0(\gamma/d)-K_0(\pi/(2d))\big]`$ with the modified Bessel function $`K_0`$.

*Proof.* Let $`v`$ be the right side and $`Y=\Phi-v`$. With $`V=K_0(\gamma/d)`$ we have $`V''+V'/\gamma=V/d^2`$, $`V'\lt 0`$ and $`\cot\gamma\le1/\gamma`$. So $`\Delta V\ge V/d^2`$ and $`v-d^2\Delta v\le0`$. Hence $`(\sin\gamma\,Y')'\le d^{-2}\sin\gamma\,Y`$. Since $`xK_1(x)\to1`$ as $`x\to0`$, both $`\Phi`$ and $`v`$ have $`-d^2\sin\gamma\,(\cdot)'\to1`$, so $`\sin\gamma\,Y'\to0`$ as $`\gamma\to0`$. Also $`Y(\pi/2)=\Phi(\pi/2)\gt 0`$. Suppose $`Y\lt 0`$ somewhere. Let $`(\gamma_1,\gamma_2)`$ be a component of $`\{Y\lt 0\}`$. Then $`\gamma_2\lt \pi/2`$ and $`Y(\gamma_2)=0`$. On it $`\sin\gamma\,Y'`$ is strictly decreasing. Its limit at $`\gamma_1`$ is $`0`$ if $`\gamma_1=0`$ and is at most $`0`$ if $`\gamma_1\gt 0`$. So $`Y'\lt 0`$ on the component, and $`Y(\gamma_2)\lt 0`$. This is a contradiction. $`\square`$

**Lemma 6c.** For every $`K\gt 0`$ there is $`c_K\gt 0`$ such that for small $`d`$ (depending on $`K`$) and $`0\lt \alpha\le Kd`$, $`G_\infty'(\alpha)\ge c_K\,\alpha\,d^{-2}`$.

*Proof.* $`S`$ increases on $`[0,\pi/2]`$, so $`J(\alpha)\le S(\alpha)\int_0^\alpha I\sin=S(\alpha)d^2\sin\alpha\,I'(\alpha)`$. As $`B'\lt 0`$,

```math
G_\infty'=\frac{B'J+BIs}{2W}\ge\frac{s(\alpha)}2\cdot\frac{d^2B'I'+BI}W=\frac{s(\alpha)}2\,\Sigma(\alpha).
```

In Lemma 6a, $`\gamma\le2\alpha\le2Kd`$, and $`\Phi`$ is decreasing. The mean of $`1-\cos\varphi`$ is $`1`$. So $`\Sigma(\alpha)\ge\Phi(2Kd)\ge d^{-2}[K_0(2K)-K_0(\pi/(2d))]\ge\frac12d^{-2}K_0(2K)`$ for small $`d`$. Finally $`s(\alpha)\ge\frac12\sin\alpha\ge\alpha/\pi`$. $`\square`$

## 4. Legendre sums

For sequences put $`\Delta f_j=f_{j+1}-f_j`$. A family $`f_j(\alpha)`$, $`j\ge3`$, is called a *symbol of order $`(\mu,\nu)`$* if for $`0\le k,l\le4`$

```math
|\partial_\alpha^k\Delta^lf_j(\alpha)|\le Cj^{-\mu-l}\alpha^{-\nu-k}\qquad(0\lt \alpha\le\pi/2,\ j\alpha\ge1).
```

Orders add under products. A symbol of order $`(\mu+1,\nu+1)`$ is one of order $`(\mu,\nu)`$, because $`j\alpha\ge1`$. $`\sin\alpha`$ has order $`(0,-1)`$. $`S`$ and $`\cos\alpha`$ have order $`(0,0)`$, $`1/\lambda_j`$ and $`1/(\lambda_j-6)`$ have order $`(2,0)`$. The weights $`w_j`$ are $`d^{-2}`$ times a symbol of order $`(1,0)`$ with constants that do not depend on $`d`$, because $`w_j\le(d^2j)^{-1}`$ and each derivative in $`j`$ of the rational function $`w`$ costs a factor $`C/j`$.

**Lemma 6 (representation).** For $`0\lt \alpha\le\pi/2`$ and $`j\ge0`$,

```math
P_j(\cos\alpha)=\mathrm{Im}\big(e^{i(j+1)\alpha}A_j(\alpha)\big),\qquad A_j(\alpha)=\frac2\pi\int_0^1\frac{t^j\,dt}{\sqrt{(1-t)(1-te^{2i\alpha})}},
```

with the principal root. $`A_j`$ is a symbol of order $`(\frac12,\frac12)`$. Moreover $`P_j'=\mathrm{Im}(e^{i(j+1)\alpha}A^1_j)`$ with $`A_j^1=i(j+1)A_j+A_j'`$ of order $`(-\frac12,\frac12)`$, and for $`j\ge3`$

```math
C_j=\frac1{\lambda_j-6}\Big[-\Big(S-\frac5{\lambda_j}\Big)\sin\alpha\,P_j'+\sin^2\alpha\cos\alpha\,P_j\Big]=\mathrm{Im}\big(e^{i(j+1)\alpha}\Gamma_j\big)\tag{5}
```

with $`\Gamma_j`$ of order $`(\frac32,-\frac12)`$. For all $`j\ge3`$ and $`0\lt \alpha\le\pi/2`$, $`|C_j(\alpha)|\le C\min(\alpha^2,\alpha^{1/2}j^{-3/2})`$.

*Proof.* By the generating function, $`P_j=\frac1{2\pi i}\oint r^{-j-1}(1-re^{i\alpha})^{-1/2}(1-re^{-i\alpha})^{-1/2}dr`$ over a small circle. Move the contour to infinity. The integrand is $`O(|r|^{-j-2})`$ there. What remains are the two sides of the cuts $`r=e^{\mp i\alpha}/t`$, $`0\lt t\lt 1`$. On the cut $`r=e^{-i\alpha}/t`$ one has $`r^{-j-1}dr=-e^{ij\alpha}t^{j-1}dt`$, and the two root factors equal $`t\,e^{i\alpha}(1-t)^{-1/2}(1-te^{2i\alpha})^{-1/2}`$ up to a fourth root of unity, with opposite signs on the two sides. The other cut gives the complex conjugate. So $`P_j=\mathrm{Re}(\epsilon e^{i(j+1)\alpha}A_j)`$ with $`\epsilon^4=1`$, and $`\epsilon`$ does not depend on $`j`$. It is constant in $`\alpha\in(0,\pi)`$ by continuity. At $`\alpha=\pi/2`$, $`j=0`$ we have $`A_0=\frac2\pi\int_0^1(1-t^2)^{-1/2}dt=1`$ and $`P_0=1`$, so $`\epsilon=-i`$.

For the symbol bounds, $`|1-te^{2i\alpha}|^2=(1-t)^2+4t\sin^2\alpha\ge c\sin^2\alpha`$ on $`0\le t\le1`$. So $`|\partial_\alpha^k(1-te^{2i\alpha})^{-1/2}|\le C\alpha^{-1/2-k}`$. The difference $`\Delta^l`$ in $`j`$ multiplies the integrand by $`(t-1)^l`$, and $`\int_0^1t^j(1-t)^{l-1/2}dt\le C(j+1)^{-l-1/2}`$. The statement on $`A^1`$ follows.

Formula (5): with $`x=\cos\alpha`$ the function $`\frac{1-x^2}{\lambda_j-6}[(S-5/\lambda_j)\frac{dP_j}{dx}+xP_j]`$ vanishes at $`x=1`$. Its $`x`$-derivative is $`-SP_j`$, by $`((1-x^2)\frac{dP_j}{dx})_x=-\lambda_jP_j`$ and $`((1-x^2)S_x)_x=5-6S`$. The orders of $`\Gamma_j`$ are read off. Finally $`|C_j|\le1-\cos\alpha\le\alpha^2/2`$ as $`0\le S\le1`$ and $`|P_j|\le1`$. If $`j\alpha\ge1`$ the symbol bound gives $`|C_j|\le C\alpha^{1/2}j^{-3/2}`$. If $`j\alpha\le1`$ then $`\alpha^2\le\alpha^{1/2}j^{-3/2}`$. $`\square`$

**Lemma 7 (summation by parts).** Let $`|f_j|\le gj^{-\mu}`$, $`|\Delta f_j|\le gj^{-\mu-1}`$ and $`|\Delta^2f_j|\le gj^{-\mu-2}`$ with $`\mu\ge0`$, and $`z=e^{i\omega}\ne1`$. For all $`M\gt n\ge1`$

```math
\Big|\sum_{n\lt j\le M}f_jz^j\Big|\le\frac{C_\mu g\,n^{-\mu}}{|1-z|}\Big(1+\frac{\mathbf 1_{\mu=0}}{n|1-z|}\Big).
```

*Proof.* $`(1-z)\sum_{n\lt j\le M}f_jz^j=f_{n+1}z^{n+1}-f_Mz^{M+1}+\sum_{n+1\lt j\le M}(f_j-f_{j-1})z^j`$. For $`\mu\gt 0`$ the last sum is at most $`\sum_{j\gt n}gj^{-\mu-1}\le C_\mu gn^{-\mu}`$. For $`\mu=0`$ apply the case $`\mu=1`$ to the last sum. $`\square`$

Define for $`n\lt M\le\infty`$

```math
Z^s_{M}(\alpha)=\frac12\sum_{n\lt j\le M}w_jP_jC_j(\alpha),\qquad Z^c_{M}(\alpha,\beta)=\frac12\sum_{n\lt j\le M}(-1)^jw_jP_j(\alpha)C_j(\beta),
```

and $`Z^s=Z^s_\infty`$, $`Z^c=Z^c_\infty`$. Then

```math
E_n(\alpha,\beta)=e(\alpha)+Z^s(\alpha)-X_\infty(\alpha,\beta)+Z^c(\alpha,\beta). \tag{6}
```

**From partial sums to limits.** All bounds below are proved for the partial sums with constants that do not depend on $`M`$. As $`M\to\infty`$ the partial sums converge locally uniformly, since $`|w_jP_jC_j|\le Cd^{-2}j^{-5/2}`$. The limits are smooth in $`(0,\pi/2)^2`$, because $`e`$, $`X_\infty`$ and the finite sums are. If the $`r`$-th derivatives of the partial sums are bounded by a continuous function $`b`$, then the $`r`$-th difference quotients of the limit obey the same bound on small neighbourhoods, and so $`|\partial^r\lim|\le b`$. No divergent series is differentiated term by term.

**Lemma 8 (tails).** Let $`n\ge3`$.

(a) For $`1/n\le\alpha\le\pi/2`$ and $`r=0,1,2,3`$, $`\ |\partial^rZ^s(\alpha)|\le Cd^{-2}\alpha^{-1}n^{r-3}`$.

(b) For $`\alpha,\beta\in[1/n,\pi/2)`$ and all partial derivatives of total order $`r=0,1,2`$, and also $`r=3`$ if $`\alpha+\beta\le3\pi/4`$,

```math
|\partial^rZ^c(\alpha,\beta)|\le C\sqrt{\beta/\alpha}\,\frac{n^{r-3}}{d^2(\pi-\alpha-\beta)} .
```

(c) For $`\alpha,\beta\in[\pi/16,\pi/2)`$ the first derivatives of $`Z^s`$ and $`Z^c`$ are at most $`Cd^{-2}n^{-1}`$.

(d) For $`0\lt \alpha\le\pi/8`$ and $`0\lt \beta\lt \pi/2`$, $`\ |\partial_1Z^c(\alpha,\beta)|\le Cd^{-2}\min(\alpha n^{-1/2},\alpha^{-1/2}n^{-2})`$.

*Proof.* (a) By (5), $`P_jC_j=\frac1{\lambda_j-6}[-\frac12(S-\frac5{\lambda_j})\sin\alpha\,(P_j^2)'+\sin^2\alpha\cos\alpha\,P_j^2]`$, and

```math
P_j^2=\tfrac12|A_j|^2-\tfrac12\mathrm{Re}\big(e^{2i(j+1)\alpha}A_j^2\big).
```

The part without oscillation comes from $`|A_j|^2`$ of order $`(1,1)`$ and its derivative of order $`(1,2)`$. So it is a symbol of order $`(3,1)`$ in $`P_jC_j`$ and $`d^{-2}`$ times order $`(4,1)`$ after multiplication by $`w_j`$. Its $`r`$-th derivatives sum to at most $`Cd^{-2}n^{-3}\alpha^{-1-r}\le Cd^{-2}\alpha^{-1}n^{r-3}`$, since $`n\alpha\ge1`$. The oscillating part of $`w_jP_jC_j`$ is $`\mathrm{Re}(e^{2i(j+1)\alpha}h_j)`$ with $`h_j`$ equal to $`d^{-2}`$ times a symbol of order $`(3,0)`$. Its $`r`$-th derivative is $`e^{2i(j+1)\alpha}`$ times $`d^{-2}`$ times a symbol of order $`(3-r,0)`$. Apply Lemma 7 with $`|1-e^{2i\alpha}|=2\sin\alpha\ge4\alpha/\pi`$ and $`n\alpha\ge1`$.

(b) $`P_j(\alpha)C_j(\beta)=\frac12\mathrm{Re}(e^{i(j+1)(\alpha-\beta)}A_j(\alpha)\overline{\Gamma_j(\beta)})-\frac12\mathrm{Re}(e^{i(j+1)(\alpha+\beta)}A_j(\alpha)\Gamma_j(\beta))`$. Consider the second term, the first is the same. A derivative in $`\alpha`$ falls either on the exponential, which multiplies the amplitude by $`i(j+1)`$, or on $`A_j(\alpha)`$, which by the symbol bounds costs a factor $`C/\alpha\le Cn\le Cj`$. The same holds in $`\beta`$ with $`\Gamma_j(\beta)`$ and $`1/\beta\le n`$. So after derivatives of total order $`r`$, and after multiplication by $`w_j`$, the term is $`e^{i(j+1)(\alpha+\beta)}f_j`$ with

```math
|\Delta^lf_j|\le Cd^{-2}\alpha^{-1/2}\beta^{1/2}j^{r-3-l},\qquad l=0,1,2 .
```

The factors $`1/j`$ for the differences come from the product rule for $`\Delta`$, because $`w_j`$, $`j+1`$, $`A_j(\alpha)`$, $`\Gamma_j(\beta)`$ and their derivatives in the angles are symbols. With the sign $`(-1)^j`$ the frequencies are $`\pi+\alpha\mp\beta`$, and $`|1+e^{i\sigma}|=2\cos(\sigma/2)`$. For $`\sigma=\alpha+\beta`$ this is at least $`\frac2\pi(\pi-\alpha-\beta)`$. For $`\sigma=\alpha-\beta`$ it is at least $`\sqrt2`$. Apply Lemma 7 with $`\mu=3-r`$ and $`g=Cd^{-2}\alpha^{-1/2}\beta^{1/2}`$. For $`r=3`$ we have $`\pi-\alpha-\beta\ge\pi/4`$, so the factor in parentheses there is bounded.

(c) Sum absolutely. By the bounds in (a) and (b) each term is at most $`Cd^{-2}j^{-2}`$.

(d) Split the range $`j\gt n`$ at $`1/\alpha`$ and at $`1/\beta`$ into at most three intervals of integers. On each of them the sign of $`j\alpha-1`$ does not change, and neither does that of $`j\beta-1`$. So $`P_j'(\alpha)`$ has one of the two forms below on the whole interval, and so has $`C_j(\beta)`$. Differences $`\Delta`$ are only used between neighbours inside one interval.

For $`j\alpha\ge1`$, $`P_j'(\alpha)`$ is a sum of terms $`e^{\pm ij\alpha}f_j`$ with $`|f_j|\le Cj(j\alpha)^{-1/2}`$ and $`|\Delta f_j|\le C(j\alpha)^{-1/2}`$. For $`j\alpha\le1`$ we have $`|P_j'(\alpha)|\le\frac12\lambda_j\alpha\le j^2\alpha`$, since $`|dP_j/dx|\le\lambda_j/2`$. Moreover $`|\Delta P_j'(\alpha)|\le Cj\alpha`$ by the recurrence $`\frac{dP_{j+1}}{dx}-\frac{dP_j}{dx}=(j+1)P_j-(1-x)\frac{dP_j}{dx}`$, whose right side is $`O(j)`$ when $`1-x\le\alpha^2/2\le j^{-2}/2`$.

For $`j\beta\ge1`$, $`C_j(\beta)`$ is a sum of terms $`e^{\pm ij\beta}f_j`$ with $`|f_j|\le C\beta^{1/2}j^{-3/2}`$ and $`|\Delta f_j|\le C\beta^{1/2}j^{-5/2}`$. For $`j\beta\le1`$, $`|C_j|\le\beta^2/2`$. The same recurrence gives $`|\Delta P_j(t)|\le Cjt^2`$ for $`jt\le1`$, so $`|\Delta C_j(\beta)|\le Cj\beta^4\le C\beta^2/j`$. Both are at most the bounds of the case $`j\beta\ge1`$.

Multiply the two forms with $`(-1)^jw_j`$, where $`w_j\le(d^2j)^{-1}`$ and $`|\Delta w_j|\le Cw_j/j`$. By the product rule $`\Delta(f_jh_j)=(\Delta f_j)h_{j+1}+f_j\Delta h_j`$, a relative gain of $`1/j`$ in each factor gives a relative gain of $`1/j`$ in the product. So on each interval the summand is a sum of at most four terms $`e^{ij\sigma}f_j`$ with $`\sigma\in\pi+\{0,\pm\alpha\}+\{0,\pm\beta\}`$, $`|f_j|\le Cg_j`$ and $`|\Delta f_j|\le Cg_j/j`$, where

```math
g_j=d^{-2}\beta^{1/2}j^{-3/2}\min\big(j\alpha,(j\alpha)^{-1/2}\big).
```

Since $`\alpha\le\pi/8`$ and $`\beta\le\pi/2`$, $`|1-e^{i\sigma}|\ge c`$. By the first line in the proof of Lemma 7, applied on one interval, the two boundary terms are at most $`\sup g_j`$ and the sum of differences is at most $`\sum g_j/j`$. So the sum over each interval is at most $`C(\sup_{j\gt n}g_j+\sum_{j\gt n}g_j/j)`$. For $`\alpha\le1/n`$ use $`g_j\le Cd^{-2}\alpha j^{-1/2}`$. This gives $`Cd^{-2}\alpha n^{-1/2}`$, and here $`\alpha n^{-1/2}\le\alpha^{-1/2}n^{-2}`$. For $`\alpha\ge1/n`$ use $`g_j\le Cd^{-2}\alpha^{-1/2}j^{-2}`$. This gives $`Cd^{-2}\alpha^{-1/2}n^{-2}`$, and here $`\alpha^{-1/2}n^{-2}\le\alpha n^{-1/2}`$. $`\square`$

## 5. The leading tail near the equator

Write $`u=\pi/2-\alpha`$ and $`\vartheta=(4N+3)u`$. Let $`F_n(u)=E_n(\alpha,\alpha)`$ and $`F_\infty(u)=e(\alpha)-X_\infty(\alpha,\alpha)`$, both as functions of $`u`$.

**Lemma 9.** For $`0\lt u\le\pi/4`$ with $`Nu\ge1`$, with $`S=S(\alpha)`$,

```math
F_n''=F_\infty''+\frac{S\cos\vartheta}{\pi d^2N\sin2u}+O\Big(\frac1{d^2N}+\frac1{d^4N^2}+\frac1{d^2N^2u^2}\Big),
```

```math
F_n'=F_\infty'+\frac{S\sin\vartheta}{4\pi d^2N^2\sin2u}+O\Big(\frac1{d^2N^2}+\frac1{d^4N^3}+\frac1{d^2N^3u^2}\Big).
```

*Proof.* By (6), $`F_n-F_\infty=\sum_{k\gt N}w_{2k}P_{2k}C_{2k}(\alpha)`$, because the odd terms of $`Z^s`$ and $`Z^c`$ cancel. For $`\alpha\in[\pi/4,\pi/2]`$ replace $`(1-te^{2i\alpha})^{-1/2}`$ in Lemma 6 by its value at $`t=1`$. The error is $`O(1-t)`$ with all derivatives in $`\alpha`$, so

```math
A_j=\frac2\pi\sqrt{\frac\pi j}\,(1-e^{2i\alpha})^{-1/2}+O(j^{-3/2}),\qquad\Gamma_j=-\frac{iS\sin\alpha}jA_j+O(j^{-5/2}).
```

Since $`1-e^{2i\alpha}=-2i\sin\alpha\,e^{i\alpha}`$, this gives $`A_j\Gamma_j=\frac{2S}{\pi j^2}e^{-i\alpha}+O(j^{-3})`$. So the oscillating part of $`P_jC_j`$ is

```math
-\tfrac12\mathrm{Re}\big(e^{2i(j+1)\alpha}A_j\Gamma_j\big)=-\frac S{\pi j^2}\cos((2j+1)\alpha)+\text{(an oscillating term of amplitude }O(j^{-3})).
```

The part without oscillation has order $`(3,1)`$. Two derivatives in $`\alpha`$ give $`\frac{4S}\pi\cos((2j+1)\alpha)+O(1/j)`$, and one derivative gives $`\frac{2S}{\pi j}\sin((2j+1)\alpha)+O(j^{-2})`$. Further $`w_j=\frac1{d^2j}(1+O(\frac1j)+O(\frac1{d^2j^2}))`$. For $`j=2k`$, $`\cos((4k+1)\alpha)=\sin((4k+1)u)`$ and $`\sin((4k+1)\alpha)=\cos((4k+1)u)`$. The error terms are summed absolutely. They contribute $`O(\sum_{j\gt n}(d^{-2}j^{-2}+d^{-4}j^{-3}))`$ for two derivatives and one more power of $`1/j`$ for one derivative. The main terms, with $`\partial_\alpha=-\partial_u`$ for one derivative, are

```math
\frac{4S}{\pi d^2}\sum_{k\gt N}\frac{\sin((4k+1)u)}{2k},\qquad-\frac{2S}{\pi d^2}\sum_{k\gt N}\frac{\cos((4k+1)u)}{4k^2}.
```

For $`z=e^{4iu}`$ and $`\mu=1,2`$, summation by parts gives

```math
\sum_{k\gt N}\frac{z^k}{k^\mu}=\frac{z^{N+1}}{N^\mu(1-z)}+O\Big(\frac1{N^{\mu+1}|1-z|^2}\Big),\qquad \frac{e^{iu}z^{N+1}}{1-z}=\frac{i\,e^{i\vartheta}}{2\sin2u}.
```

Taking imaginary and real parts gives the claim. Uniform convergence of the differentiated series on compact subsets of $`u\gt 0`$ follows from Lemma 7, which justifies the two termwise derivatives here. $`\square`$

## 6. Polar exclusion

**Proposition 10.** For small $`d`$, all $`N\ge\kappa H`$, all $`0\lt \alpha\le\alpha_0=\frac9{10}(d/12)^{1/3}`$ and all $`\beta\in(0,\pi/2)`$,

```math
\partial_1E_n(\alpha,\beta)\lt 0 .
```

So both margins of a linearly stable equilibrium have colatitude larger than $`\alpha_0`$.

*Proof.* Let $`K_1`$ be the constant of Lemma 4(a) and $`c_{K_1}`$ that of Lemma 6c. Since $`I'\gt 0`$ and $`D_0\gt 0`$, $`\partial_1X_\infty\gt 0`$, and this term only helps. Let $`K\ge1`$ be a constant to be fixed in range 2.

*Range 1, $`\alpha\le K/n`$.* Use the finite sum for $`G_n`$:

```math
G_n'=\frac12\sum_{j\le n}w_j\big[s(\alpha)P_j^2+P_j'C_j\big].
```

Here $`s(\alpha)\ge\alpha/\pi`$. From $`|dP_j/dx|\le\lambda_j/2`$ we get $`P_j\ge1-\lambda_j\alpha^2/4`$, hence $`P_j^2\ge1-\lambda_j\alpha^2/2`$. (If $`\lambda_j\alpha^2\gt 4`$ the right side is negative.) Also $`|P_j'C_j|\le\frac{\lambda_j\alpha}2\cdot\frac{\alpha^2}2`$. So

```math
G_n'\ge\frac\alpha{2\pi}\sum_{j\le n}w_j-C\alpha^3\sum_{j\le n}w_j\lambda_j\ge\frac\alpha{d^2}\big(c\log(nd)-C_K\big).
```

For the first sum, $`l_j\le3d^2j^2`$ when $`jd\ge1`$, so $`w_j\ge1/(3d^2j)`$ there, and $`\sum_{1/d\le j\le n}1/j\ge\log(nd/2)`$. For the second sum, $`w_j\lambda_j\le(2j+1)/(2d^2)`$, so it is at most $`n^2/d^2`$ up to a constant, and $`\alpha^2n^2\le K^2`$. By Lemma 8(d), $`|\partial_1Z^c|\le C_Kd^{-2}\alpha n^{-1/2}`$. Finally $`U'\le\alpha`$. Since $`\partial_1E_n=U'-G_n'-\partial_1X_\infty+\partial_1Z^c`$,

```math
\partial_1E_n\le\frac\alpha{d^2}\big(d^2-c\log(nd)+C_K+C_Kn^{-1/2}\big)\lt 0
```

for small $`d`$, because $`nd\to\infty`$ by (0).

*Range 2, $`K/n\le\alpha\le K_1d`$.* By (6), $`\partial_1E_n\le U'-G_\infty'+|(Z^s)'|+|\partial_1Z^c|`$. Lemma 6c gives $`G_\infty'\ge c_{K_1}\alpha d^{-2}`$. Lemma 8(a) gives $`|(Z^s)'|\le Cd^{-2}n^{-2}\alpha^{-1}\le CK^{-2}\alpha d^{-2}`$. Lemma 8(d) gives $`|\partial_1Z^c|\le Cn^{-1/2}\alpha d^{-2}`$. Fix $`K`$ with $`CK^{-2}\le\frac14c_{K_1}`$. The constants $`C`$ and $`c_{K_1}`$ do not depend on $`K`$. Then $`\partial_1E_n\lt 0`$ for small $`d`$.

*Range 3, $`K_1d\le\alpha\le\alpha_0`$.* By Lemma 4(a), $`e'\le-\frac1{100}d\alpha^{-2}`$. By Lemma 8 and (0),

```math
\frac{|(Z^s)'|+|\partial_1Z^c|}{d\alpha^{-2}}\le C\frac{\alpha+\alpha^{3/2}}{d^3n^2}\le Cd^3L^4\to0 .
```

So $`\partial_1E_n\lt 0`$. The last sentence is Lemma 1. $`\square`$

## 7. Stable margins are equal

**Proposition 11.** For small $`d`$ and all $`N\ge\kappa H`$ every linearly stable equilibrium has $`\alpha=\beta`$.

*Proof.* Suppose a stable equilibrium has $`\alpha\gt \beta`$ (the other case is its reflection). By Proposition 10, $`\beta\gt \alpha_0`$. Put $`\Delta=\alpha-\beta`$. Being an equilibrium gives $`E_n(\alpha,\beta)=E_n(\beta,\alpha)`$, which by (6) reads

```math
0=e(\alpha)-e(\beta)+Z^s(\alpha)-Z^s(\beta)+\Psi(\alpha,\beta)-\Psi(\beta,\alpha),\qquad\Psi=Z^c-X_\infty. \tag{7}
```

Let

```math
\eta=\frac1{d^2n^2\alpha_0}\le Cd^{11/3}L^4 .
```

**Case A: $`\alpha\le\pi/8`$.** By Lemma 8, first derivatives of $`Z^s`$ and $`Z^c`$ on $`[\alpha_0,\pi/8]^2`$ are at most $`C\eta`$ (for $`Z^c`$ use $`\sqrt{\beta/\alpha}\le C\alpha_0^{-1/2}`$). By Lemma 5 those of $`X_\infty`$ are at most $`e^{-1/(2d)}\le\eta`$. Stability of the second margin gives $`0\lt \partial_1E_n(\beta,\alpha)`$, so $`e'(\beta)\ge-C\eta`$. By Lemma 4(b), $`e(\alpha)-e(\beta)\ge-C\eta\Delta+\frac14\Delta^2`$. The other differences in (7) are at most $`C\eta\Delta`$, by integrating the gradient of $`\Psi`$ along the segment from $`(\beta,\alpha)`$ to $`(\alpha,\beta)`$. Hence

```math
\Delta\le C\eta. \tag{8}
```

It remains to exclude such close pairs. Put $`\mu=\frac{\alpha+\beta}2`$, $`\tau_0=\Delta/2`$ and

```math
\psi(\tau)=E_n(\mu+\tau,\mu-\tau)-E_n(\mu-\tau,\mu+\tau),\qquad|\tau|\le\tau_0 .
```

$`\psi`$ is odd and $`\psi(\tau_0)=0=\psi(0)`$. So $`\psi'`$ is even and vanishes at some $`\xi\in(0,\tau_0)`$. As $`\psi''`$ is odd, $`|\psi''(\tau)|\le|\tau|\sup|\psi'''|`$, and

```math
|\psi'(\tau_0)|\le\Delta^2R,\qquad R:=\sup_{|\tau|\le\tau_0}|\psi'''| .
```

With $`A,D,k`$ as in Lemma 1, $`\psi'(\tau_0)=A+D+k\,(s(\alpha)+s(\beta))`$. Third derivatives of $`E_n`$ on the segment are bounded by Lemma 4(b), Lemma 5 and Lemma 8 with $`r=3`$. On the segment the ratio of the two arguments is between $`\frac12`$ and $`2`$ by (8). So

```math
R\le C\big(d^{-1/3}+e^{-1/(2d)}+d^{-2}\alpha_0^{-1}+d^{-2}\big)\le Cd^{-7/3}.
```

The coupling obeys $`|k|s(\beta)=|\partial_2E_n(\alpha,\beta)|\le e^{-1/(2d)}+Cd^{-2}n^{-2}\le Cd^4L^4`$, and the same with $`s(\alpha)`$. Also $`(\sqrt{s(\alpha)}-\sqrt{s(\beta)})^2\le C\Delta^2/\alpha_0`$. From $`|k|\sqrt{s(\alpha)s(\beta)}\lt \sqrt{AD}`$,

```math
(\sqrt A-\sqrt D)^2\le A+D-2|k|\sqrt{s(\alpha)s(\beta)}\le\psi'(\tau_0)+|k|(\sqrt{s(\alpha)}-\sqrt{s(\beta)})^2\le C\Delta^2d^{-7/3}.
```

Here the second inequality uses $`k(s(\alpha)+s(\beta))\ge-|k|(s(\alpha)+s(\beta))`$. The last one uses $`|k|/\alpha_0\le Cd^4L^4\alpha_0^{-2}\le C`$. Next,

```math
(\sqrt A+\sqrt D)^2\le2(A+D)\le2\psi'(\tau_0)+2|k|(s(\alpha)+s(\beta))\le C(\Delta^2d^{-7/3}+d^4L^4)\le Cd^4L^4,
```

since $`\Delta^2d^{-7/3}\le Cd^{22/3-7/3}L^8=Cd^5L^8`$. Multiply the two bounds:

```math
(A-D)^2\le C\Delta^2\,d^{5/3}L^4. \tag{9}
```

On the other hand, by Lemma 4(b) and second derivative bounds from Lemmas 5 and 8,

```math
A-D=e'(\alpha)-e'(\beta)+(Z^s)'(\alpha)-(Z^s)'(\beta)+\partial_1\Psi(\alpha,\beta)-\partial_1\Psi(\beta,\alpha)\ge\Big(\frac12-\frac C{d^2n\alpha_0}-e^{-1/(3d)}\Big)\Delta\ge\frac14\Delta,
```

because $`1/(d^2n\alpha_0)\le Cd^{2/3}L^2`$. With (9) this gives $`\frac1{16}\le Cd^{5/3}L^4`$, which is false for small $`d`$.

**Case B: $`\beta\lt \pi/8\lt \alpha`$.** Here $`\alpha+\beta\le5\pi/8`$. First derivatives of $`Z^s`$ at $`\alpha,\beta`$ and of $`Z^c`$ at $`(\alpha,\beta)`$ and $`(\beta,\alpha)`$ are at most $`C\eta`$. By Lemma 2 $`-\partial_1X_\infty\lt 0`$. So stability of the second margin again gives $`e'(\beta)\ge-C\eta`$.

If $`\beta\ge\pi/16`$, Lemma 4(c) gives $`e(\alpha)-e(\beta)\ge c\Delta`$. Indeed $`e'\ge\frac18`$ on $`[\beta,\min(\alpha,3\pi/8)]`$, and if $`\alpha\gt 3\pi/8`$ this part contributes at least $`\pi/32`$ while the rest is at least $`-Cd`$. On the segment from $`(\beta,\alpha)`$ to $`(\alpha,\beta)`$ both arguments are at least $`\pi/16`$ and their sum is at most $`5\pi/8`$. So by Lemmas 5 and 8 the gradient of $`\Psi`$ is $`o(1)`$ there, and so is $`(Z^s)'`$. This contradicts (7).

If $`\beta\lt \pi/16`$, then $`e'\ge-C\eta`$ on $`[\beta,\pi/16]`$ by convexity, $`e'\ge\frac18`$ on $`[\pi/16,\pi/8]`$, and $`e'\ge-Cd`$ on $`[\pi/8,\alpha]`$. So $`e(\alpha)-e(\beta)\ge\pi/128-o(1)`$. All other terms in (7) are $`o(1)`$ by Lemma 8 with $`r=0`$ and by $`I(\beta),D_0(\beta)\le Ce^{-1/(2d)}`$, $`I\le1`$, $`D_0\le\frac12`$. This contradicts (7).

**Case C: $`\beta\ge\pi/8`$.** Write $`\sigma=\pi-\alpha-\beta\gt 0`$. By Lemma 5,

```math
X_\infty(\alpha,\beta)=\tfrac12I(\alpha)I(\beta)\tilde q(\beta),\qquad I(\alpha)I(\beta)=e^{-\sigma/d}r(\alpha)r(\beta).
```

*If $`\sigma\le\frac12dL`$,* then $`\partial_1X_\infty=\frac{p(\alpha)}{2d}I(\alpha)I(\beta)\tilde q(\beta)\ge\frac cdd^{1/2}=cd^{-1/2}`$. The other terms of $`\partial_1E_n(\alpha,\beta)`$ are $`e'=O(1)`$ and, by Lemma 8(c) and (0), $`O(dL^2)`$. So $`\partial_1E_n(\alpha,\beta)\lt 0`$, against stability.

*If $`\sigma\ge\frac12dL`$,* note that $`\cos t\ge c(\pi/2-t)`$ and that the mean of $`\pi/2-t`$ over $`[\beta,\alpha]`$ is $`\sigma/2`$. Lemma 4(c) gives $`e(\alpha)-e(\beta)\ge\Delta(c\sigma-Cd)\ge c'\Delta\sigma`$. Next

```math
|X_\infty(\alpha,\beta)-X_\infty(\beta,\alpha)|=\tfrac12I(\alpha)I(\beta)|\tilde q(\beta)-\tilde q(\alpha)|\le C\sqrt d\,(\sigma+d)\Delta=o(\sigma\Delta),
```

because $`\tilde q'(t)=\frac12(\sin t\,U)'+O(d)=O(\pi/2-t+d)`$ and $`\pi/2-t\le\sigma`$ on $`[\beta,\alpha]`$. By Lemma 8(a),(b) with $`r=1`$, along the segment of constant sum, the tail differences are at most

```math
C\Delta\frac1{d^2n^2\sigma}\le C\Delta\sigma\frac{d^4L^4}{\sigma^2}\le C\Delta\sigma\,d^2L^2=o(\sigma\Delta).
```

So the right side of (7) is positive. This is a contradiction. $`\square`$

## 8. Equal margins and the upper bound

**Proposition 12.** Let $`\kappa\gt 1/(3\pi)`$. For small $`d`$ and all $`N\ge\kappa H`$ the set of $`\alpha\in[\alpha_0,\pi/2)`$ with $`\frac{d}{d\alpha}E_n(\alpha,\alpha)\gt 0`$ is an interval.

*Proof.* Write $`f(\alpha)=E_n(\alpha,\alpha)=F_n(u)`$.

*On $`[\alpha_0,\pi/8]`$,* $`f''\ge\frac12-\frac C{d^2n\alpha_0}-e^{-1/(3d)}\gt 0`$ by Lemmas 4(b), 5 and 8. So $`f'`$ changes sign at most once there, from negative to positive.

*On $`[\pi/8,\pi/2)`$* use $`u=\pi/2-\alpha\in(0,3\pi/8]`$. By (4) and Lemma 5, with $`\mathsf A(u)=e(\alpha)`$,

```math
F_\infty(u)=\mathsf A(u)-e^{-2u/d}C_0(u),\quad\mathsf A'=-\tfrac34\sin u\cos u+O(d),\quad\mathsf A''=-\tfrac34\cos2u+O(d),\quad C_0=\tfrac14U+O_{C^3}(d).
```

Fix $`u_0=\pi/12`$. On $`(0,u_0]`$, $`F_\infty''=\mathsf A''-e^{-2u/d}(4C_0/d^2-4C_0'/d+C_0'')\le-c`$. Also $`F_\infty'\ge c/d`$ on $`(0,d]`$, and $`F_\infty'\le-c`$ on $`[u_0,3\pi/8]`$. So $`F_\infty`$ has exactly one critical point $`u_*`$ in $`(0,3\pi/8]`$, a maximum. It satisfies

```math
e^{-2u_*/d}\big(2C_0/d-C_0'\big)=-\mathsf A'(u_*).
```

At $`u=(1\mp\sigma)dL`$ with fixed $`0\lt \sigma\lt 1`$ the exponential term of $`F_\infty'`$ has size $`d^{1\mp2\sigma}`$, against $`-\mathsf A'\sim\frac34dL(1\mp\sigma)`$. So $`u_*\sim dL`$. Then $`C_0(u_*)\to\frac14`$ gives $`e^{-2u_*/d}\sim\frac32d^2L`$, and

```math
F_\infty''(u)=-\Big(\frac32+o(1)\Big)L\qquad\text{uniformly for }|u-u_*|=o(d). \tag{10}
```

By Lemma 8, $`|F_n'-F_\infty'|\le C/(d^2n)=O(dL^2)`$ for $`0\lt u\le3\pi/8`$, so $`F_n'\gt 0`$ on $`(0,d]`$. For $`d\le u\le3\pi/8`$, $`|F_n'-F_\infty'|\le C/(d^2n^2u)\le Cd^3L^4`$. As $`|F_\infty'(u)|\ge c|u-u_*|`$ on $`(0,u_0]`$ and $`F_\infty'\le-c`$ on $`[u_0,3\pi/8]`$, $`F_n'`$ is positive to the left and negative to the right of the window

```math
|u-u_*|\le C_2d^3L^4=o(d).
```

In this window $`u\sim dL`$, $`S\to1`$, and Lemma 9 with (10) gives

```math
\frac{F_n''(u)}L=-\frac32+\frac{H}{2\pi N}\big(1+o(1)\big)\cos\vartheta+o(1). \tag{11}
```

The error terms of Lemma 9 are $`O(dL^2+d^2L^4+d^2L^2)`$. As $`\frac H{2\pi N}\le\frac1{2\pi\kappa}\lt \frac32`$, (11) is negative for small $`d`$, uniformly in $`N\ge\kappa H`$. So $`F_n'`$ has exactly one zero in $`(0,3\pi/8]`$, and it changes there from positive to negative as $`u`$ increases. In terms of $`\alpha`$, $`f'\gt 0`$ on $`[\pi/8,\alpha_*)`$ and $`f'\lt 0`$ on $`(\alpha_*,\pi/2)`$ for some $`\alpha_*`$. Together with the first part, the set is an interval that ends at $`\alpha_*`$. $`\square`$

**Upper bound.** Let $`\kappa\gt 1/(3\pi)`$, $`d`$ small and $`N\ge\kappa H`$. By Propositions 10 and 11 a stable equilibrium has $`\alpha=\beta\gt \alpha_0`$. For $`\alpha=\beta`$ positive definiteness of $`\mathcal M`$, tested on the vector $`(1,1)`$, gives $`\frac d{d\alpha}E_n(\alpha,\alpha)=\partial_1E_n+\partial_2E_n\gt 0`$. By Proposition 12 the function $`E_n(\alpha,\alpha)`$ is strictly increasing on the interval where this can hold. So for each $`h`$ there is at most one stable equilibrium. Therefore $`M(d)\le\kappa H`$ for small $`d`$, and $`\limsup_{d\to0}M(d)/H\le\frac1{3\pi}`$.

## 9. The lower bound

This part follows sections 18 to 20 of the note of Zhang and Cui, with a shorter selection of the threshold.

Fix $`0\lt \kappa\lt 1/(3\pi)`$. The step of $`\vartheta_N=(4N+3)u_*`$ in $`N`$ is $`4u_*\to0`$. Starting at $`\lceil\kappa H\rceil`$, at most $`\frac{2\pi}{4u_*}+1`$ steps are needed to reach an $`N`$ with $`\vartheta_N\in[0,4u_*]`$ modulo $`2\pi`$. As $`1/u_*=o(H)`$, $`N/H\to\kappa`$ and $`N\ge\kappa H`$. From now on $`n=2N`$ for this $`N`$.

**A local minimum of $`F_n`$ in $`u`$.** $`F_\infty'(u_*)=0`$ and $`\sin\vartheta_N=o(1)`$. Lemma 9 gives

```math
|F_n'(u_*)|\le\frac{o(1)}{d^3LN^2}+C\Big(\frac1{d^2N^2}+\frac1{d^4N^3}+\frac1{d^4N^3L^2}\Big)=o(L/N).
```

Here $`\frac1{d^3LN^2}\le C\frac LN`$, and the three other terms divided by $`L/N`$ are $`O(dL)`$, $`O(d^2L^3)`$ and $`O(d^2L)`$. For $`|u-u_*|\le\epsilon/N`$ the phase changes by at most $`5\epsilon`$, so (11), which holds for every fixed $`\kappa\gt 0`$, gives $`F_n''\ge L\big(-\frac32+\frac1{2\pi\kappa}\cos(5\epsilon)-o(1)\big)\ge c_\kappa L`$ if $`\epsilon`$ is small, since $`\frac1{2\pi\kappa}\gt \frac32`$. So $`F_n`$ has a strict local minimum at a point $`u_1`$ with $`|u_1-u_*|=o(1/N)`$.

**Two crossings.** By (10), $`F_\infty(u_*+\tau)\le F_\infty(u_*)-\frac L2\tau^2`$ for $`|\tau|=o(d)`$. By Lemma 8, $`|F_n-F_\infty|\le C/(d^2N^3u_*)\le C_\kappa L/N^2`$ near $`u_*`$. So there is $`K_\kappa`$ with $`F_n(u_*+K_\kappa/N)\lt F_n(u_1)`$. Take $`h`$ slightly larger than $`F_n(u_1)`$ and not one of the finitely many critical values of the analytic function $`F_n`$ on a compact interval around $`u_*`$. Then $`F_n=h`$ at a point $`u^-\lt u_1`$ close to $`u_1`$ with $`F_n'(u^-)\lt 0`$. To the right of $`u_1`$, $`F_n`$ rises above $`h`$ and has fallen below $`h`$ at $`u_*+K_\kappa/N`$. So there is $`u^+`$ with $`u_1\lt u^+\lt u_*+K_\kappa/N`$, $`F_n(u^+)=h`$ and $`F_n'(u^+)\lt 0`$. These are two equal margin equilibria at one $`h`$, at distance $`O(1/N)`$ from $`u_*`$.

**Stability.** At both, $`\partial_1E_n+\partial_2E_n=-F_n'(u)\gt 0`$. Moreover

```math
\partial_2X_\infty(\alpha,\alpha)=\tfrac12I^2\Big(\frac pd\tilde q+\tilde q'\Big)=\frac1de^{-2u/d}\Big(\frac14+o(1)\Big)\sim\frac38dL,
```

and $`|\partial_2Z^c|\le C/(d^2n^2u)\le C_\kappa d^3L^3`$. So $`\partial_2E_n\lt 0`$, and also $`\partial_1E_n-\partial_2E_n\gt 0`$. For $`\alpha=\beta`$ these two signs are exactly positive definiteness of $`\mathcal M`$. By Lemma 1 both equilibria are linearly stable.

**Temperature signs.** Let $`u`$ be one of the two margins, in latitude, and $`x=\sin t`$. Let $`T_\infty`$ and $`T_n`$ be the continuum and truncated temperatures for these equal margins, and $`Y(t)=T_\infty(\sin t)`$. Both are even in $`t`$, so take $`t\in[0,\pi/2]`$.

1. *$`T_\infty`$ is nonincreasing on $`0\le x\le1`$.* Let $`g=\frac12S(1+\mathbf 1_{|x|\lt \sin u})`$ and $`\omega=(1-x^2)\partial_xT_\infty`$. Then $`T_\infty-d^2\omega'=g`$, so $`d^2\omega''=\omega/(1-x^2)-g'`$ in the sense of measures, with $`g'\le0`$ on $`x\ge0`$, and $`\omega(0)=\omega(1)=0`$. On a component of $`\{\omega\gt 0\}`$ the continuous function $`\omega`$ would be convex with zero boundary values, which is impossible.
2. *Slope at the edge.* For $`0\le t\le u`$, with colatitude $`\theta=\pi/2-t`$, $`T_\infty=U-\frac12(B(\theta)+I(\theta))D_0(\alpha)`$. At $`\theta=\alpha`$ the derivative in $`\theta`$ is $`U'+\frac1{2d}(qBI-pI^2)\tilde q`$. By Lemma 2, $`BI\tilde q=(Up-dU')/(p+q)\to\frac12`$, and $`I^2\tilde q\to0`$. The derivative $`Y'`$ is continuous at the edge, so $`Y'(u)=-\frac1{4d}(1+o(1))`$.
3. *A window.* $`0\le T_\infty\le1`$ because the Green kernel is positive, $`0\le g\le1`$ and the constant $`1`$ solves the equation with source $`1`$. From $`(\cos t\,Y')'=d^{-2}\cos t\,(Y-g)`$, $`\cos t\,Y'`$ changes by at most $`\frac1{16d}`$ for $`|t-u|\le\frac d{16}`$. So $`Y'\le-\frac1{8d}`$ on this window for small $`d`$. It lies in $`(0,\pi/8)`$ since $`u\sim dL`$.
4. *Truncation error.* $`\sup_x|T_\infty-T_n|\le\sum_{j\gt n}w_j|C_j(\alpha)|\le Cd^{-2}n^{-3/2}\to0`$ by $`|P_j|\le1`$ and Lemma 6. On the window the derivative of the error in $`t`$ is at most $`\sum_{j\gt n}w_j|C_j(\alpha)||P_j'|\le Cd^{-2}\sum_{j\gt n}j^{-2}=O(dL^2)=o(1/d)`$.
5. *Conclusion.* $`T_n(\sin u)=h`$. On the window $`T_n`$ is strictly decreasing in $`t`$, so its signs are right there. Outside the window on $`[0,\pi/2]`$, $`T_\infty`$ differs from its edge value by at least $`\frac1{128}`$ with the right sign, by items 1 and 3, and the errors at both points tend to zero. So $`T_n\gt h`$ for $`|t|\lt u`$ and $`T_n\lt h`$ for $`|t|\gt u`$.

Both equilibria are admissible and distinct, so $`M(d)\ge N\ge\kappa H`$. Hence $`\liminf M(d)/H\ge\kappa`$ for every $`\kappa\lt \frac1{3\pi}`$. With section 8 this proves the theorem. $`\blacksquare`$

## 10. Remarks

- The proof is asymptotic and gives no explicit $`d_0(\kappa)`$. Range 1 of Proposition 10 needs $`\log(nd)`$ to exceed a constant, so the value that the proof would give is likely far smaller than any $`d`$ tested numerically.
- Propositions 10 and 11 hold for every fixed $`\kappa\gt 0`$, but $`d_0(\kappa)`$ depends on $`\kappa`$. For small $`\kappa`$ it must be small. For example, at $`\kappa\approx0.02`$ the slope $`\partial_1E_n`$ is still positive for some opposite margin at $`\alpha=0.889\,\theta_*\lt \alpha_0`$ for $`d=0.05`$, $`N=18`$, and at $`0.898\,\theta_*`$ for $`d=0.03`$, $`N=61`$. The theorem uses these propositions only for $`\kappa\gt 1/(3\pi)\approx0.106`$.
- $`M(d)`$ may exceed $`H/(3\pi)`$ at moderate $`d`$. This does not contradict the theorem, which concerns the limit. The curvature balance itself exceeds $`H/(3\pi)`$ by a factor of about $`1.30`$ at $`d=10^{-3}`$ and $`1.14`$ at $`d=10^{-10}`$.
- The corrections to the balance are of relative size $`\log L/L`$, so convergence is very slow.
- For fixed $`d`$, $`N`$ is an integer and the phase $`\vartheta`$ moves by $`4u_*`$ per step. At moderate $`d`$ the last $`N`$ with two states is therefore well below the point where the two curvatures balance. This effect vanishes as $`d\to0`$.
- Used without proof: standard facts on Legendre polynomials (generating function, recurrences, $`|P_j|\le1`$, $`|dP_j/dx|\le\lambda_j/2`$ on $`[-1,1]`$), the equation and small argument behaviour of $`K_0`$, and uniqueness for the resolvent of the Laplacian on the sphere.
