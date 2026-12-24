# The Mel'nikov-Meshkov escape time as a theorem

All constants $`C, c \gt  0`$ depend only on $`U`$, on the exit level $`y`$ and on the bound $`G`$ of (0.2), unless more is said. They may change from line to line. "For small $`\epsilon`$" means for $`0\lt \epsilon\le\epsilon_1`$, where $`\epsilon_1`$ depends on the quantities that were fixed before. $`1\{\cdot\}`$ is an indicator. Euclidean norms on $`\mathbb R^2`$ are written $`|z|`$.

## 0. Setting and results

The process $`Z_t=(q_t,p_t)`$ solves

```math
dq=p\,dt,\qquad dp=(-U'(q)-\gamma p)\,dt+\sqrt{2\gamma\epsilon}\,dB .\tag{0.1}
```

Its generator is $`L=p\,\partial_q-U'(q)\partial_p-\gamma p\,\partial_p+\gamma\epsilon\,\partial_p^2`$. Write $`H=\frac12p^2+U(q)`$, $`z_m=(q_m,0)`$, $`z_b=(q_b,0)`$, $`U_m=U(q_m)`$, $`\Delta U=E_b-U_m`$, $`I=I(E_b)`$, and

```math
g=g(\epsilon)=\gamma(\epsilon)/\epsilon,\qquad x(z)=\frac{H(z)-E_b}{\epsilon}.
```

Throughout, $`\gamma=\gamma(\epsilon)`$ and

```math
0\lt g(\epsilon)\le G\lt \infty .\tag{0.2}
```

No lower bound on $`g`$ is used unless it is stated.

**Hypotheses (single well).** $`U\in C^\infty(\mathbb R)`$. There are $`q_m\lt q_b`$ with $`U'\lt 0`$ on $`(-\infty,q_m)`$, $`U'\gt 0`$ on $`(q_m,q_b)`$, $`U'(q_b)=0`$, $`\omega_0^2=U''(q_m)\gt 0`$, $`\omega_b^2=-U''(q_b)\gt 0`$. There are $`R,c_1\gt 0`$ with $`U'\le-c_1`$ on $`(-\infty,-R]`$. The number $`\eta\gt 0`$ satisfies $`U'\lt 0`$ on $`(q_b,q_b+\eta]`$. $`q_-\lt q_m`$ is the point with $`U(q_-)=E_b=U(q_b)`$, and $`I=2\int_{q_-}^{q_b}\sqrt{2(E_b-U)}\,dq`$. $`\tau^\epsilon_\eta=\inf\{t\ge0:q_t\ge q_b+\eta\}`$.

For $`\delta\gt 0`$ let $`A(\delta)=\exp\big(\frac1{2\pi}\int_{\mathbb R}\frac{\ln(1-e^{-\delta(\lambda^2+1/4)})}{\lambda^2+1/4}d\lambda\big)`$.

**Theorem A (the Task).** If $`\gamma(\epsilon)I/\epsilon\to\delta\in(0,\infty)`$, then $`E_{z_m}[\tau^\epsilon_\eta]\lt \infty`$ for all small $`\epsilon`$ and

```math
\lim_{\epsilon\to0}e^{-\Delta U/\epsilon}E_{z_m}[\tau^\epsilon_\eta]=\frac{2\pi}{\omega_0A(\delta)} .
```

**Theorem B (Kramers' low-friction law in the joint limit).** If $`\gamma(\epsilon)\gt 0`$ and $`\gamma(\epsilon)/\epsilon\to0`$, at any rate, then $`E_{z_m}[\tau^\epsilon_\eta]\lt \infty`$ for all small $`\epsilon`$ and

```math
\lim_{\epsilon\to0}\frac{\gamma(\epsilon)}{\epsilon}e^{-\Delta U/\epsilon}E_{z_m}[\tau^\epsilon_\eta]=\frac{2\pi}{\omega_0I}.
```

**Theorem C (symmetric double well).** Let $`U\in C^\infty(\mathbb R)`$ be even with exactly three critical points $`-q_m\lt 0\lt q_m`$, all nondegenerate, minima at $`\pm q_m`$, and $`U'\ge c_1\gt 0`$ on $`[R,\infty)`$. Let $`E_b=U(0)`$, $`\omega_0^2=U''(q_m)`$, let $`I`$ be the action of one lobe, and let $`r_*\gt 0`$ be such that the closed ball $`\beta`$ of radius $`r_*`$ around $`(q_m,0)`$ lies in $`\{q\gt 0,H\lt E_b\}`$. If $`\gamma(\epsilon)I/\epsilon\to\delta\in(0,\infty)`$, then the hitting time $`\sigma_\beta`$ of $`\beta`$ satisfies

```math
\lim_{\epsilon\to0}e^{-\Delta U/\epsilon}E_{(-q_m,0)}[\sigma_\beta]=\frac{2\pi}{\omega_0}\,\frac{A(2\delta)}{A(\delta)^2}.
```

**Conventions.** Fix $`\hat\eta\gt \eta`$ with $`U'\lt 0`$ on $`(q_b,q_b+\hat\eta]`$. This is possible because $`U'(q_b+\eta)\lt 0`$. For $`y\in(q_b,q_b+\hat\eta]`$ put $`D_y=\{q\lt y\}`$ and $`\tau_y=\inf\{t\ge0:q_t\ge y\}`$. The path up to $`\tau_y`$ depends only on $`U`$ on $`(-\infty,y]`$. So we may and do change $`U`$ on $`(q_b+\hat\eta,\infty)`$ such that it is smooth on $`\mathbb R`$ and $`U'=1`$ on $`[q_b+\hat\eta+1,\infty)`$. After this change $`U`$ satisfies, in the single and in the double well,

```math
U'\le-c\ \text{ for } q\le-R',\qquad U'\ge c\ \text{ for } q\ge R'\tag{0.3}
```

with some $`c,R'\gt 0`$. Hence $`U`$ is bounded below, $`LH=\gamma(\epsilon-p^2)\le\gamma\epsilon`$, the solution of (0.1) exists for all times, and $`E_z[H(Z_{t\wedge T})]\le H(z)+\gamma\epsilon t`$ for every stopping time $`T`$. Let $`\mu(dz)=e^{-H/\epsilon}dq\,dp`$ and $`N=\mu(\mathbb R^2)`$, which is finite by (0.3). Let $`\mathcal R(q,p)=(q,-p)`$. Then $`\mu`$ is $`\mathcal R`$-invariant. $`P_t`$ denotes the semigroup.

**Plan.** Section 1 gives an exact identity. It reduces the mean exit time to an integral of the probability that a particle which enters from outside is captured. Section 2 has the uniform estimates for small $`\epsilon`$. Section 3 follows the path through finitely many loops, saddle included. Section 4 solves the limiting random walk. Sections 5, 6 and 7 prove Theorems A, B and C.

## 1. Time reversal and the exact trapping identity

**Lemma 1 (reversal).** Let $`U`$ satisfy (0.3). For bounded measurable $`f_1,f_2`$ and $`t\ge0`$,

```math
\int (P_tf_1)\,(f_2\circ\mathcal R)\,d\mu=\int f_1\,\big((P_tf_2)\circ\mathcal R\big)\,d\mu .\tag{1.1}
```

Hence $`\mu/N`$ is invariant, and the stationary two-sided process $`(Z_t)_{t\in\mathbb R}`$ with this one-time law has the same law as $`(\mathcal RZ_{-t})_{t\in\mathbb R}`$.

*Proof.* Step 1. Assume first that $`U'`$ and all its derivatives are bounded. Let $`f_1,f_2\in C_c^\infty`$. The noise is additive. So the derivatives of $`z\mapsto Z^z_t`$ solve linear ordinary differential equations with bounded coefficients along each path, and for $`t\le t_0`$ the first two derivatives are bounded by a constant. Hence $`u_t=P_tf_1`$ and $`v_t=P_tf_2`$ are $`C^2`$ with derivatives up to order two bounded on $`[0,t_0]`$, they are continuous in $`t`$ with these derivatives, and Itô's formula with the semigroup property gives $`\partial_tu_t=Lu_t`$ and $`\partial_tv_t=Lv_t`$. For $`C^2`$ functions $`u,v`$ with bounded derivatives up to order two,

```math
\int(Lu)(v\circ\mathcal R)\,d\mu=\int u\,((Lv)\circ\mathcal R)\,d\mu .\tag{1.2}
```

To see this, let $`X=p\partial_q-U'\partial_p`$. It is divergence free and $`XH=0`$, so $`\int(Xu)w\,d\mu=-\int u\,Xw\,d\mu`$. Also $`X(v\circ\mathcal R)=-(Xv)\circ\mathcal R`$. The remaining part $`\gamma\epsilon\,e^{p^2/2\epsilon}\partial_p(e^{-p^2/2\epsilon}\partial_p\,\cdot)`$ is symmetric in $`L^2(\mu)`$ and commutes with $`\mathcal R`$. All boundary terms vanish because $`e^{-H/\epsilon}`$ decays exponentially, while the other factors grow at most linearly. By (1.2) the function $`s\mapsto\int u_s\,(v_{t-s}\circ\mathcal R)\,d\mu`$ has derivative zero on $`[0,t]`$. (Differentiation under the integral is allowed because $`|Lu_s|+|Lv_s|\le C(1+|p|)`$.) Its values at $`s=t`$ and $`s=0`$ give (1.1).

Step 2. For general $`U`$ let $`U_n=U`$ on $`[-n,n]`$ and let $`U_n'`$ be equal to $`U'`$ on $`[-n,n]`$, to $`-c`$ on $`(-\infty,-n-1]`$, to $`c`$ on $`[n+1,\infty)`$, and a smooth convex combination of $`U'`$ and $`\mp c`$ in between. Then all derivatives of $`U_n'`$ are bounded, and for $`n\gt R'`$ we have $`U_n(q)\ge c|q|-C`$ with $`C`$ independent of $`n`$. So $`e^{-H_n/\epsilon}\to e^{-H/\epsilon}`$ with an integrable majorant. The solutions for $`U_n`$ and $`U`$ with the same noise coincide until $`|q|`$ exceeds $`n`$, and the probability that this happens before time $`t`$ tends to 0 because the limit process does not explode. So $`P^{(n)}_tf\to P_tf`$ pointwise and boundedly for $`f \in C_c^\infty`$, and (1.1) passes to the limit. Since $`\mu`$ is finite, (1.1) extends to bounded measurable functions by a monotone class argument.

Step 3. With $`f_1=1`$, (1.1) and the $`\mathcal R`$-invariance of $`\mu`$ show that $`\mu`$ is invariant. Equation (1.1) says $`\mu(dz)P_t(z,dz')=\mu(dz')P_t(\mathcal Rz',\mathcal R\,dz)`$ as measures on $`\mathbb R^2\times\mathbb R^2`$. Applying this successively to $`\mu(dz_0)P_{t_1}(z_0,dz_1)\cdots P_{t_k}(z_{k-1},dz_k)`$ gives the equality of the finite-dimensional distributions of $`Z`$ and $`\mathcal RZ_{-\cdot}`$. Paths are continuous, so the laws agree. $`\square`$

**Relation to known identities.** Proposition 2 below is an identity of a known type. In the literature on metastability such identities are called Hill relations. They express a mean transition time by the entrance law of the stationary process and a probability of success. Lelièvre, Ramil and Reygner (arXiv:2206.13264, Section 1.2 and Theorem 2.12) prove the Hill relation for Langevin dynamics, and their Section 2.5.3 gives the stationary entrance law with density proportional to $`|p\cdot n|e^{-H/\epsilon}`$. Lee, Ramil and Seo (arXiv:2503.12610, Propositions 2.8 and 2.9) prove a related identity with a capacity. We use the trapping form, with a Gibbs integral of the capture probability on one side and the explicit flux $`J_y`$ on the other. We give a full proof because this form is what the limit needs. We do not claim that the type of identity is new.

**Setting of the identity.** Let $`B\subset\{q\lt q_b\}`$ be compact, $`\mathcal R`$-invariant and with nonempty interior. For $`y\in(q_b,q_b+\hat\eta]`$ and $`z\in D_y`$ let

```math
h_y(z)=P_z(\sigma_B\lt \tau_y),\qquad w_y(z)=E_z[\tau_y],
```

where $`\sigma_B`$ is the hitting time of $`B`$. For $`p\gt 0`$ let $`h_y(y,-p)=P_{(y,-p)}(\sigma_B\lt \tau_y^+)`$ with $`\tau^+_y=\inf\{t\gt 0:q_t\ge y\}`$. This time is positive because the path enters $`D_y`$ at once.

**Proposition 2 (trapping identity).** Fix $`\epsilon`$ and $`\gamma`$ and assume $`w_{q_b+\hat\eta}\lt \infty`$ on $`D_{q_b+\hat\eta}`$. For Lebesgue-almost every $`y\in(q_b,q_b+\hat\eta)`$ there is a probability measure $`\nu_y`$ on $`\partial B`$ such that for every bounded measurable $`\varphi`$ on $`D_y`$ with $`\varphi(q,p)=\varphi(q,-p)`$,

```math
J_y\int\nu_y(dz)\,E_z\Big[\int_0^{\tau_y}\varphi(Z_t)\,dt\Big]=\int_{D_y}h_y\,\varphi\,d\mu,\qquad J_y=\int_0^\infty p\,e^{-H(y,p)/\epsilon}\,h_y(y,-p)\,dp\in(0,\infty).\tag{1.3}
```

*Proof.* Work with the stationary two-sided process $`Z`$.

(a) *Good levels.* The path $`t\mapsto q_t`$ is $`C^1`$ with derivative $`p_t`$. By Sard's theorem in one dimension, for almost every $`y`$ no time $`t`$ has $`q_t=y`$ and $`p_t=0`$. By Fubini's theorem, for almost every $`y`$ this holds almost surely. For such $`y`$ the zeros of $`q-y`$ are isolated, so they are locally finite in time.

(b) *Flux.* For a $`C^1`$ function $`q`$ on $`[0,1]`$, a Borel function $`\Gamma\ge0`$ on $`[0,1)`$ and a Borel function $`\psi\ge0`$, the area formula gives

```math
\int_0^1\Gamma(t)|q'(t)|\psi(q_t)\,dt=\int\psi(y)\sum_{t\in[0,1),\,q_t=y}\Gamma(t)\,dy .
```

Take $`\Gamma(t)=1`$ if $`p_t\lt 0`$ and the path after time $`t`$ hits $`B`$ before it returns to $`\{q\ge q_t\}`$, and $`\Gamma(t)=0`$ otherwise. This is a jointly measurable functional of the time and the path. Take expectations. By the Markov property the left side becomes $`N^{-1}\int\int_{p\lt 0}|p|\,\psi(q)\,h_q(q,p)\,e^{-H/\epsilon}\,dp\,dq`$. Since $`\psi`$ is arbitrary, for almost every $`y`$ the expected number of times $`t\in[0,1)`$ with $`q_t=y`$ and $`\Gamma(t)=1`$ equals $`J_y/N`$.

Fix a level $`y`$ that is good in the sense of (a) and (b).

(c) *Visits.* A visit is a connected component of $`\{t:q_t\lt y\}`$. Since $`w_y\le w_{q_b+\hat\eta}\lt \infty`$, almost surely every visit that contains a rational time has a finite right end. By Lemma 1 it also has a finite left end. So all visits are bounded intervals $`(a,b)`$. By (a), $`p_a\lt 0`$. A visit is captured if $`Z_t\in B`$ for some $`t\in(a,b)`$. Then let $`\sigma`$ be the first such time. It exists because $`B`$ is closed and has positive distance to $`\{q\ge y\}`$, and $`Z_\sigma\in\partial B`$. Captured visits correspond one to one to the times $`a`$ counted in (b). Let $`(a_i,\sigma_i,b_i)_i`$ be the captured visits. They are locally finite because of the positive distance between $`B`$ and $`\{q\ge y\}`$.

(d) *Mass transport.* The law of the family $`(a_i,\sigma_i,b_i)_i`$ is invariant under time shifts. Hence

```math
E\#\{i:a_i\in[0,1)\}=\sum_{k\in\mathbb Z}E\#\{i:a_i\in[0,1),\sigma_i\in[k,k+1)\}=\sum_kE\#\{i:a_i\in[-k,1-k),\sigma_i\in[0,1)\}=E\#\{i:\sigma_i\in[0,1)\}.
```

Call this number $`\Lambda`$. By (b), $`\Lambda=J_y/N\lt \infty`$. In the same way, for bounded measurable $`\varphi\ge0`$,

```math
E\sum_i\int_{[\sigma_i,b_i)\cap[0,1)}\varphi(Z_t)dt=\sum_{k\ge0}E\sum_i1\{\sigma_i\in[0,1)\}\int_{[\sigma_i,b_i)\cap[k,k+1)}\varphi(Z_t)\,dt=E\sum_i1\{\sigma_i\in[0,1)\}\int_{\sigma_i}^{b_i}\varphi(Z_t)\,dt .\tag{1.4}
```

(e) *Left side of (1.4).* Say that the path is trapped at time $`t`$ if $`t\in[\sigma_i,b_i)`$ for some $`i`$. By stationarity the left side of (1.4) is $`E[\varphi(Z_0)1\{\text{trapped at }0\}]`$. The path is trapped at time 0 if and only if $`Z_0\in D_y`$ and the reversed path $`\mathcal RZ_{-t}`$, $`t\ge0`$, hits $`B`$ before it leaves $`D_y`$. Here we used that $`B`$ and $`D_y`$ are $`\mathcal R`$-invariant. By Lemma 1 the reversed path has the law of $`Z`$. So the left side is $`N^{-1}\int_{D_y}(\varphi\circ\mathcal R)\,h_y\,d\mu=N^{-1}\int_{D_y}\varphi\,h_y\,d\mu`$.

(f) *Right side of (1.4).* Let $`\mathcal F_t`$ be the completed $`\sigma`$-field generated by $`(Z_s)_{-\infty\lt s\le t}`$, made right-continuous. It contains the past before time 0. With respect to $`(\mathcal F_t)_{t\ge0}`$ the process $`(Z_t)_{t\ge0}`$ is a strong Markov process with semigroup $`P_t`$. This holds because the transition probabilities depend only on the present state and $`P_t`$ maps bounded continuous functions to continuous functions.

*The stopping times.* Let $`\mathcal T_0`$ be the event that $`Z_0\in D_y`$ and that the visit containing time 0 has already met $`B`$, that is, there is $`s\lt 0`$ with $`Z_s\in B`$ and $`q_{s'}\lt y`$ for all $`s'\in[s,0]`$. This event is in $`\mathcal F_0`$. If $`\mathcal T_0`$ holds, then the first capture time of this visit is negative, so the visit must not be counted. In this case let $`\theta_0=\inf\{t\ge0:q_t\ge y\}`$. Otherwise let $`\theta_0=0`$. For $`n\ge1`$ define recursively

```math
\varsigma_n=\inf\{t\ge\theta_{n-1}:Z_t\in B\},\qquad\theta_n=\inf\{t\ge\varsigma_n:q_t\ge y\}.
```

These are hitting times of closed sets by a continuous process after a stopping time, so they are stopping times.

*They enumerate the captures.* At time $`\theta_{n-1}`$ the path is at the end of a captured visit, or $`n=1`$ and $`\mathcal T_0`$ does not hold. In both cases the current visit, if there is one, has not met $`B`$ before. So $`\varsigma_n`$ is the first time in $`B`$ of the visit that contains it, and it is one of the $`\sigma_i`$. Between $`\varsigma_n`$ and $`\theta_n`$ the path stays in the same visit, so no further $`\sigma_i`$ occurs there, and $`\theta_n`$ is the right end $`b_i`$ of this visit. So $`\{\sigma_i:\sigma_i\ge0\}=\{\varsigma_n:n\ge1,\varsigma_n\lt \infty\}`$, and $`b_i-\sigma_i=\theta_n-\varsigma_n`$ when $`\sigma_i=\varsigma_n`$.

*Strong Markov property.* Since $`\{\varsigma_n\lt 1\}\in\mathcal F_{\varsigma_n}`$, the right side of (1.4) equals

```math
\sum_{n\ge1}E\Big[1\{\varsigma_n\lt 1\}\int_{\varsigma_n}^{\theta_n}\varphi(Z_t)dt\Big]=\sum_{n\ge1}E\Big[1\{\varsigma_n\lt 1\}\,\mathcal W(Z_{\varsigma_n})\Big]=\Lambda\int\nu_y(dz)\,\mathcal W(z),\qquad\mathcal W(z)=E_z\int_0^{\tau_y}\varphi(Z_t)dt,
```

with $`\nu_y(S)=\Lambda^{-1}\sum_nP(\varsigma_n\lt 1,Z_{\varsigma_n}\in S)`$. By (d) this is a probability measure, because $`\sum_nP(\varsigma_n\lt 1)=\Lambda`$. Here $`\Lambda\gt 0`$, because for $`\varphi=1`$ the left side of (1.4) is at least $`\mu(B)/N\gt 0`$.

(g) Since $`\varphi`$ is even in $`p`$, (1.4) is now (1.3) for $`\varphi\ge0`$. For $`\varphi=1`$ both sides are finite, because $`\mu`$ is finite. So bounded $`\varphi`$ of any sign follow by linearity. $`\square`$

Note that $`J_y`$ does not change if $`H`$ is computed with the modified potential, because $`H(y,p)`$ and $`h_y`$ only see $`U`$ on $`(-\infty,y]`$. The number $`N`$ has cancelled.

## 2. Uniform estimates

In this section $`y\in(q_b,q_b+\hat\eta]`$ is fixed and $`D=D_y`$, $`\tau=\tau_y`$. Let $`\hat H=H-\inf_{D}U\ge0`$ on $`D`$. For $`C_1\gt 0`$ let

```math
B=\{z:q\lt q_b,\ H(z)\le U_m+C_1\epsilon\},\qquad O=\partial B=\{q\lt q_b,\ H=U_m+C_1\epsilon\}.
```

The constant $`C_1`$ depends only on $`U,y,G`$ and is chosen in Lemma 5. For small $`\epsilon`$ the set $`B`$ is a compact topological disc around $`z_m`$ of diameter at most $`C\sqrt\epsilon`$, it is $`\mathcal R`$-invariant, and $`O`$ is one closed orbit of the Hamiltonian flow.

For a function $`\Phi=e^\phi`$ we use $`L\Phi=\Phi\,(L\phi+\gamma\epsilon\,\phi_p^2)`$. We also use, for a smooth function $`\chi`$ of $`q`$,

```math
L(\chi p)=\chi'p^2-\chi U'-\gamma\chi p,\qquad L\,x=g(\epsilon-p^2).\tag{2.1}
```

**Lemma 3 (inner estimate).** There are $`L_0,C`$ such that for small $`\epsilon`$, every $`z`$ with $`q\lt q_b`$ and $`x(z)\le-L_0`$, and every $`t\gt 0`$, the time $`T=\inf\{s:x(Z_s)\ge-L_0\}`$ satisfies

```math
P_z(T\le t)\le C\big(e^{x(z)/2}+\gamma t\,e^{-\Delta U/(2\epsilon)}\big),\tag{2.2}
```

and $`q_s\lt q_b`$ for all $`s\le T`$.

*Proof.* For $`s\le T`$ we have $`H(Z_s)\lt E_b`$, so $`q_s\ne q_b`$, and by continuity $`q_s\in(q_-,q_b)`$. Let $`K=\max(1,\sup_{[q_-,q_b]}|U''|)`$, $`a=g/(8K)`$ and $`\phi=\frac x2+a\,U'(q)\,p`$. By (2.1)

```math
L\phi+\gamma\epsilon\phi_p^2=\frac\gamma2-\frac{g}{2}p^2+a(U''p^2-U'^2-\gamma U'p)+\gamma\epsilon\Big(\frac{p}{2\epsilon}+aU'\Big)^2=\frac\gamma2-\Big(\frac g4-aU''\Big)p^2-a(1-a\gamma\epsilon)U'^2 .
```

The terms with $`U'p`$ cancel. For small $`\epsilon`$ this is at most $`\frac\gamma2-\frac{g}{16K}(p^2+U'^2)`$. It is $`\le0`$ if $`p^2+U'(q)^2\ge8K\epsilon`$. Let $`z'`$ be a point with $`q\in(q_-,q_b)`$, $`x(z')\le-L_0`$ and $`p^2+U'^2\lt 8K\epsilon`$. For small $`\epsilon`$, $`U'(q)^2\lt 8K\epsilon`$ forces $`q`$ to be close to $`q_m`$ or to $`q_b`$, since $`U'(q_-)\neq0`$. Suppose $`q`$ is close to $`q_b`$. Then $`E_b-U(q)\le\omega_b^2(q_b-q)^2`$ and $`U'(q)^2\ge\frac14\omega_b^4(q_b-q)^2`$. Since $`E_b-U(q)\ge E_b-H(z')\ge L_0\epsilon`$, this gives $`U'(q)^2\ge\frac14\omega_b^2L_0\epsilon`$. For $`L_0=32K/\omega_b^2`$ this contradicts $`U'^2\lt 8K\epsilon`$. So $`q`$ is close to $`q_m`$, and $`H(z')\le U_m+C\epsilon`$. As $`aU'p`$ is bounded on the region, $`\Phi=e^\phi\le Ce^{-\Delta U/(2\epsilon)}`$ there. Hence $`L\Phi\le C\gamma e^{-\Delta U/(2\epsilon)}`$ on the whole region. The region is bounded, so Itô's formula gives $`E_z\Phi(Z_{t\wedge T})\le\Phi(z)+C\gamma te^{-\Delta U/(2\epsilon)}`$. On $`\{T\le t\}`$ we have $`\Phi(Z_T)\ge e^{-L_0/2-C}`$. $`\square`$

**Lemma 4 (outer estimate).** After $`L_0`$ is enlarged if necessary, the following holds for small $`\epsilon`$. If $`q_b\lt q\lt y`$ and $`x(z)\le-L_0`$, then

```math
P_z(\text{the path hits }\{q=q_b\}\text{ before }\tau)\le Ce^{2x(z)} .\tag{2.3}
```

The same bound holds for $`z=(y,-p)`$ with $`p\gt 0`$, $`x(z)\le-L_0`$, and $`\tau_y^+`$ in place of $`\tau`$. In particular $`h_y(z)\le Ce^{2x(z)}`$ for these $`z`$.

*Proof.* Let $`\xi=q-q_b`$, $`f=\xi p`$, $`A_0=4G+2`$ and $`\phi=2x-A_0f`$. By (2.1)

```math
L\phi+\gamma\epsilon\phi_p^2=2\gamma-2gp^2-A_0(p^2-\xi U'-\gamma f)+4gp^2-4A_0\gamma f+\gamma\epsilon A_0^2\xi^2
```

```math
=2\gamma-(A_0-2g)p^2-A_0\xi|U'|-3A_0\gamma f+\gamma\epsilon A_0^2\xi^2
```

for $`\xi\in(0,y-q_b]`$, where $`U'\lt 0`$. There $`\xi|U'|\ge c_3\xi^2`$ and $`A_0-2g\ge2`$. Also $`3A_0\gamma|f|\le p^2+\frac94A_0^2\gamma^2\xi^2`$. So for small $`\epsilon`$ the expression is at most $`2\gamma-p^2-\frac12A_0c_3\xi^2`$. While $`x\le-L_0`$ we have $`L_0\epsilon\le E_b-U(q)\le\frac12K_1\xi^2`$ with $`K_1=\sup_{[q_b,y]}|U''|`$, so $`\xi^2\ge2L_0\epsilon/K_1`$. If $`L_0\ge2GK_1/(A_0c_3)`$, the expression is $`\le0`$. So $`\Phi=e^\phi`$ is a supermartingale up to the first time at which $`x\ge-L_0`$ or $`q\ge y`$. Before that time $`H\lt E_b`$, so $`q\neq q_b`$, and the region is bounded, so $`f`$ is bounded. To hit $`\{q=q_b\}`$ the path must first reach $`x\ge-L_0`$, where $`\Phi\ge e^{-2L_0-C}`$. So the probability is at most $`e^{2L_0+C}\Phi(z)\le Ce^{2x(z)}`$. For $`z=(y,-p)`$ start the argument at a small positive time and let it tend to 0. The last statement holds because $`B\subset\{q\lt q_b\}`$. $`\square`$

**Lemma 5 (mean time to reach $`B`$ or to exit).** There are $`C_1`$ and $`C`$ such that for small $`\epsilon`$ and all $`z\in D`$

```math
E_z[\sigma_B\wedge\tau]\le\frac{C(1+\hat H(z))}{\gamma\epsilon} .\tag{2.4}
```

No lower bound on $`\gamma`$ is needed.

*Proof.* We construct a function $`\Psi_1\ge-C`$ on $`D`$ with $`\Psi_1\le C(1+\hat H)`$ and $`L\Psi_1\le-\gamma\epsilon`$ on $`D\setminus B`$. Then Itô's formula, localisation and Fatou's lemma applied to $`\Psi_1+C\ge0`$ give (2.4). There are three parts.

*Part 1. A corrected energy.* Fix $`R_1\gt 0`$ with $`-R_1\lt \min(-R,q_-)`$. Let $`\chi`$ be smooth on $`(-\infty,q_b+\hat\eta]`$, equal to $`U'`$ on $`[-R_1,\infty)`$, equal to $`-1`$ on $`(-\infty,-R_1-1]`$, and a convex combination of $`U'`$ and $`-1`$ in between. Then $`\chi`$ and $`\chi'`$ are bounded, $`\chi U'\ge0`$ on $`(-\infty,y]`$, and

```math
\chi(q)U'(q)\ge c\min(1,(q-q_m)^2,(q-q_b)^2).
```

Choose $`a\in(0,1]`$ with $`a\sup|\chi'|\le\frac14`$ and let $`V=H+a\gamma\chi(q)p`$. By (2.1), and by $`a\gamma|\chi p|\le\frac14p^2+a^2\gamma^2\chi^2`$, for small $`\epsilon`$

```math
LV=\gamma(\epsilon-p^2)+a\gamma(\chi'p^2-\chi U'-\gamma\chi p)\le\gamma\big[2\epsilon-\tfrac12p^2-a\chi U'\big].
```

*Part 2. A concave function of the energy.* Let $`C_2\ge1`$ and $`c_4\in(0,\frac12)`$. Let $`\tilde\zeta`$ be a continuous even function with $`0\le\tilde\zeta\le1`$, $`\tilde\zeta=1`$ on $`[-\frac12,\frac12]`$ and $`\tilde\zeta=0`$ outside $`[-1,1]`$. Let $`S\in C^2(\mathbb R)`$ be defined by $`S(E_b)=S'(E_b)=0`$ and

```math
S''(e)=-C_2\,\ell(e),\qquad \ell(e)=\tilde\zeta\Big(\frac{e-E_b}{c_4}\Big)\ln\frac1{\gamma\epsilon+(e-E_b)^2}\ \ge0
```

for small $`\epsilon`$. Since $`\int_{-c_4}^{c_4}\ln(s^{-2})\,ds\to0`$ as $`c_4\to0`$, we can choose $`c_4`$ depending on $`C_2`$ with $`|S'|\le\frac18`$ everywhere. Then

```math
L(S(H))=\gamma(\epsilon-p^2)S'+\gamma\epsilon p^2S''\le\gamma\big[\tfrac18\epsilon+\tfrac18p^2-C_2\epsilon p^2\ell(H)\big].
```

Together, on $`D`$,

```math
L(V+S(H))\le\gamma\big[3\epsilon-\tfrac14p^2-a\chi U'-C_2\epsilon p^2\ell(H)\big]\le\gamma\big[3\epsilon-c_5\min(1,|z-z_m|^2,|z-z_b|^2)-C_2\epsilon p^2\ell(H)\big].\tag{2.5}
```

*Part 3. The saddle.* Write $`\xi=q-q_b`$. Since $`E_b-U(q)=\xi^2k(\xi)`$ with $`k`$ smooth and positive near 0, the function $`\psi_0(q)=-\xi\sqrt{2k(\xi)}`$ is smooth for $`|\xi|\le r_1`$. It satisfies $`\frac12\psi_0^2=E_b-U`$, hence $`\psi_0\psi_0'=-U'`$, and $`\psi_0'(q_b)=-\omega_b`$. Let $`u=p-\psi_0(q)`$. Then

```math
Lu=-U'-\gamma p-p\psi_0'=\psi_0\psi_0'-p\psi_0'-\gamma p=(-\psi_0'-\gamma)u-\gamma \psi_0 .\tag{2.6}
```

Let $`M^2=4/\omega_b`$ and $`F=\ln(M^2\gamma\epsilon+u^2)`$. With $`\varrho=u^2/(M^2\gamma\epsilon)`$,

```math
LF=\frac{2u\,Lu}{M^2\gamma\epsilon+u^2}+2\gamma\epsilon\frac{M^2\gamma\epsilon-u^2}{(M^2\gamma\epsilon+u^2)^2}=\frac{2(-\psi_0'-\gamma)\varrho}{1+\varrho}+\frac2{M^2}\frac{1-\varrho}{(1+\varrho)^2}-\frac{2\gamma u\psi_0}{M^2\gamma\epsilon+u^2}.
```

For $`|z-z_b|\le r`$ with $`r`$ small and for small $`\epsilon`$ we have $`-\psi_0'-\gamma\ge\frac12\omega_b`$. The last term is at most $`\gamma|\psi_0|/(M\sqrt{\gamma\epsilon})\le C\sqrt G\,r`$ in absolute value. The first two terms together are at least

```math
\frac{\omega_b\varrho(1+\varrho)+\frac12\omega_b(1-\varrho)}{(1+\varrho)^2}=\frac{\omega_b(\frac12+\frac12\varrho+\varrho^2)}{(1+\varrho)^2}\ge\frac{\omega_b}4 .
```

So $`LF\ge\omega_b/8`$ on $`\{|z-z_b|\le r\}`$ if $`r`$ is small. Fix such an $`r\le1`$, small enough that also $`|p+\psi_0(q)|\le1`$ on this ball and $`r\lt \frac12(q_b-q_m)`$. Let $`\varkappa`$ be a smooth function with $`\varkappa=1`$ on $`|z-z_b|\le r/2`$, $`\varkappa=0`$ on $`|z-z_b|\ge r`$ and $`0\le\varkappa\le1`$. Let $`k_0=40/\omega_b`$ and

```math
\Psi_1=V+S(H)-k_0\gamma\epsilon\,\varkappa F .
```

*Check of $`L\Psi_1\le-\gamma\epsilon`$.*

(i) $`|z-z_b|\le r/2`$. By (2.5) and $`LF\ge\omega_b/8`$, $`L\Psi_1\le3\gamma\epsilon-5\gamma\epsilon=-2\gamma\epsilon`$.

(ii) $`r/2\le|z-z_b|\le r`$. Here

```math
-L(\varkappa F)=-\varkappa LF-F\,L\varkappa-2\gamma\epsilon\,\varkappa_pF_p\le C_r|F|+C_r\gamma\epsilon/\sqrt{\gamma\epsilon},
```

because $`|F_p|=2|u|/(M^2\gamma\epsilon+u^2)\le1/(M\sqrt{\gamma\epsilon})`$. So for small $`\epsilon`$

```math
L\Psi_1\le\gamma\big[4\epsilon-c_5r^2/4+C_rk_0\epsilon|F|-C_2\epsilon p^2\ell(H)\big].\tag{2.7}
```

We have $`H-E_b=\frac12p^2-\frac12\psi_0^2=\frac12u(p+\psi_0)`$, so $`|H-E_b|\le|u|`$. Hence $`M^2\gamma\epsilon+u^2\ge c\,(\gamma\epsilon+(H-E_b)^2)`$ and

```math
|F|\le C+\ln^+\frac1{\gamma\epsilon+(H-E_b)^2} .
```

On the part of the annulus with $`u=0`$ we have $`p=\psi_0(q)`$ and $`|z-z_b|\ge r/2`$, so $`|p|\ge c_r`$ there for some $`c_r\gt 0`$. By continuity there is $`u_1\gt 0`$, depending on $`r`$ and $`c_4`$, with $`u_1\le c_4/2`$ and $`|p|\ge c_r/2`$ whenever $`|u|\le u_1`$. If $`|u|\le u_1`$, then $`|H-E_b|\le c_4/2`$ and $`\ell(H)=\ln\frac1{\gamma\epsilon+(H-E_b)^2}`$. So $`C_rk_0|F|-C_2p^2\ell(H)\le C`$ as soon as $`C_2c_r^2/4\ge C_rk_0`$. This fixes $`C_2`$, then $`c_4`$, then $`u_1`$. If $`|u|\gt u_1`$, then $`|F|\le C`$. In both cases the bracket in (2.7) is at most $`C\epsilon-c_5r^2/4\le-\epsilon`$ for small $`\epsilon`$.

(iii) $`|z-z_b|\ge r`$ and $`z\in D\setminus B`$. Then $`L\Psi_1\le\gamma[3\epsilon-c_5\min(1,r^2,|z-z_m|^2)]`$. If $`|z-z_m|`$ is small, then $`C_1\epsilon\lt H(z)-U_m\le C|z-z_m|^2`$. So for $`C_1`$ large, and then small $`\epsilon`$, the bracket is at most $`-\epsilon`$.

*Bounds on $`\Psi_1`$.* We have $`|S(H)|\le\frac18|H-E_b|`$, $`a\gamma|\chi p|\le C\gamma|p|`$ and $`\gamma\epsilon|\varkappa F|\le C\gamma\epsilon\ln(1/(\gamma\epsilon))+C\le C`$. Since $`H\ge\frac12p^2+\inf_DU`$, this gives $`-C\le\Psi_1\le C(1+\hat H)`$. $`\square`$

**Lemma 6.** For small $`\epsilon`$:

(i) $`w_y(z)\le C_\epsilon(1+\hat H(z))\lt \infty`$ for all $`z\in D`$, where $`C_\epsilon`$ may depend on $`\epsilon`$ and $`\gamma`$.

(ii) (no return from depth) For $`q\lt q_b`$ and $`x(z)\le-L_0`$

```math
1-h_y(z)=P_z(\tau\lt \sigma_B)\le Ce^{x(z)/2}+\rho(\epsilon),\qquad\rho(\epsilon)=\frac{C}{\epsilon}e^{-\Delta U/(4\epsilon)}\to0 .\tag{2.8}
```

*Proof.* (i) *Step 1.* We show $`\kappa_\epsilon=\inf_{z\in B}P_z(\tau\le1)\gt 0`$. For $`z=(q,p)\in B`$ let $`\hat q`$ be the cubic polynomial on $`[0,1]`$ with $`\hat q(0)=q`$, $`\hat q'(0)=p`$, $`\hat q(1)=y+1`$, $`\hat q'(1)=0`$. Let $`\hat u=\hat q''+U'(\hat q)+\gamma\hat q'`$. The functions $`\hat u`$ are bounded in $`C^1[0,1]`$ uniformly in $`z\in B`$. Let $`s=\sqrt{2\gamma\epsilon}`$. Let $`\tilde P`$ be a measure under which $`\tilde B`$ is a Brownian motion and $`Z`$ solves (0.1) from $`z`$ with $`B`$ replaced by $`\tilde B`$ and with the extra term $`\hat u\,dt`$ in $`dp`$. The difference $`Y=Z-(\hat q,\hat q')`$ solves $`Y_q'=Y_p`$, $`dY_p=-(U'(\hat q+Y_q)-U'(\hat q))dt-\gamma Y_pdt+s\,d\tilde B`$ with $`Y_0=0`$. The function $`U'`$ is only locally Lipschitz, so we localise. The curves $`\hat q`$ with $`z\in B`$ stay in one compact interval. Let $`\mathcal K_0`$ be the closed neighbourhood of this interval of radius 1, let $`\Lambda_0`$ be a Lipschitz constant of $`U'`$ on $`\mathcal K_0`$, and let $`T_Y\le1`$ be the first time with $`|Y|=1`$, or $`T_Y=1`$ if there is none. Up to $`T_Y`$ the positions $`\hat q`$ and $`\hat q+Y_q`$ are in $`\mathcal K_0`$. So on $`\{\sup_{[0,1]}|\tilde B|\le b\}`$ Gronwall's lemma, used up to $`T_Y`$ for $`(Y_q,Y_p-s\tilde B)`$, gives $`|Y|\le C'sb`$ on $`[0,T_Y]`$ with $`C'`$ depending only on $`\Lambda_0`$ and $`\gamma`$. Choose $`b`$ with $`C'sb\lt 1`$. Then $`|Y|=1`$ is not reached, so $`T_Y=1`$ and $`|Y|\lt 1`$ on $`[0,1]`$. Hence $`q_1\gt y`$, so $`\tau\le1`$. By Girsanov's theorem $`P_z(\tau\le1)\ge\tilde E[1\{\sup|\tilde B|\le b\}\exp(-\int_0^1\frac{\hat u}{s}d\tilde B-\frac12\int_0^1\frac{\hat u^2}{s^2}dt)]`$. After integration by parts $`|\int_0^1\hat u\,d\tilde B|\le Cb`$ on the event. So the right side is at least a positive number that does not depend on $`z\in B`$.

*Step 2.* For $`n\ge1`$ let $`m_n=\sup_{z\in B}E_z[\tau\wedge n]\le n`$. By (2.4) and the strong Markov property $`E_z[\tau\wedge n]\le C(1+\hat H(z))/(\gamma\epsilon)+m_n`$ for all $`z\in D`$. For $`z\in B`$ the Markov property at time 1 gives

```math
E_z[\tau\wedge n]\le1+E_z\big[1\{\tau\gt 1\}\big(C(1+\hat H(Z_1))/(\gamma\epsilon)+m_n\big)\big]\le1+\frac{C}{\gamma\epsilon}+(1-\kappa_\epsilon)m_n .
```

So $`m_n\le\kappa_\epsilon^{-1}(1+C/(\gamma\epsilon))`$ for all $`n`$. Let $`n\to\infty`$.

(ii) Let $`t=\gamma^{-1}e^{\Delta U/(4\epsilon)}`$ and let $`T`$ be as in Lemma 3. Since $`q_s\lt q_b`$ up to $`T`$, the event $`\tau\lt \sigma_B`$ implies $`T\le t`$ or $`\sigma_B\wedge\tau\gt t`$. The first has probability at most $`C(e^{x(z)/2}+e^{-\Delta U/(4\epsilon)})`$ by Lemma 3. The second has probability at most $`C/(\gamma\epsilon t)=C\epsilon^{-1}e^{-\Delta U/(4\epsilon)}`$ by (2.4) and Markov's inequality, since $`\hat H(z)\le C`$. $`\square`$

**Lemma 7 (the mass of the trapped set).** As $`\epsilon\to0`$,

```math
\int_{D}h_y\,d\mu=(1+o(1))\frac{2\pi\epsilon}{\omega_0}e^{-U_m/\epsilon} .
```

*Proof.* Laplace's method gives $`\mu(q\lt q_b)=\sqrt{2\pi\epsilon}\int_{-\infty}^{q_b}e^{-U/\epsilon}dq=(1+o(1))\frac{2\pi\epsilon}{\omega_0}e^{-U_m/\epsilon}`$. The left tail is negligible because $`U'\le-c_1`$ far to the left. This is an upper bound for the part $`q\lt q_b`$. By Laplace's method the set $`\{q\lt q_b,H\le E_b-\frac12\Delta U\}`$ has the same mass up to a factor $`1+o(1)`$, and $`h_y\to1`$ uniformly on it by (2.8). This is the lower bound. For $`q_b\le q\lt y`$ and $`x\le-L_0`$, Lemma 4 gives $`h_ye^{-H/\epsilon}\le Ce^{2x}e^{-x}e^{-E_b/\epsilon}\le Ce^{-E_b/\epsilon}`$, and the region is bounded. For $`q_b\le q\lt y`$ and $`x\gt -L_0`$ let $`m=E_b-U(q)-L_0\epsilon`$. If $`m\le0`$, then $`\int e^{-H/\epsilon}dp\le e^{L_0}e^{-E_b/\epsilon}\sqrt{2\pi\epsilon}`$. If $`m\gt 0`$, substitute $`\frac12p^2=m+s`$. Then $`\int1\{x\gt -L_0\}e^{-H/\epsilon}dp\le2e^{L_0-E_b/\epsilon}\int_0^\infty e^{-s/\epsilon}(2s)^{-1/2}ds\le C\sqrt\epsilon\,e^{-E_b/\epsilon}`$. So the part $`q\ge q_b`$ contributes at most $`Ce^{-E_b/\epsilon}`$, which is $`o(\epsilon e^{-U_m/\epsilon})`$. $`\square`$

**Lemma 8 (the starting point).** Let $`w=w_y`$. There is $`o(1)\to0`$ such that for small $`\epsilon`$

```math
\sup_Ow-\inf_Ow\le o(1)\sup_Ow+\frac{C}{\gamma\epsilon},\qquad \inf_Ow\le w(z_m)\le\sup_Ow+\frac C\gamma .\tag{2.9}
```

Consequently, if $`\nu_\epsilon`$ are probability measures on $`O`$ with $`\gamma\epsilon\int w\,d\nu_\epsilon\to\infty`$, then $`w(z_m)/\int w\,d\nu_\epsilon\to1`$.

*Proof.* Let $`\mathcal N`$ be a closed ball around $`z_m`$ of fixed radius that lies in $`\{q\lt q_b,H\lt E_b\}`$, and $`\bar w=\sup_{\mathcal N}w`$.

*Step 1. The exit time from $`B`$.* By (2.1) and the formula for $`Le^\phi`$, $`L\,e^{(H-U_m)/\epsilon}=\gamma e^{(H-U_m)/\epsilon}\ge\gamma`$. So for $`z\in B`$ and $`\sigma_O`$ the hitting time of $`O`$, $`\gamma E_z[\sigma_O\wedge t]\le e^{C_1}`$ and hence $`E_z\sigma_O\le e^{C_1}/\gamma`$. This gives the bounds for $`w(z_m)`$ in (2.9). Together with (2.4) it gives

```math
\bar w\le\sup_Ow+\frac{C}{\gamma\epsilon}.\tag{2.10}
```

*Step 2. Two nearby starting points.* Let $`\bar R\ge1`$. Claim: for $`z_1\in\mathbb R^2`$ and $`z'\in O`$ with $`|z_1-z'|\le\bar R\sqrt{\gamma\epsilon}`$,

```math
w(z_1)\le w(z')+\epsilon^{-1/3}+o_{\bar R}(1)\,\bar w,\tag{2.11}
```

uniformly in $`z_1,z'`$. Let $`t=\epsilon^{-1/3}`$ and $`\Delta=(\Delta_q,\Delta_p)=z'-z_1`$. Let $`\lambda(s)`$ solve $`\lambda''=-\omega_0^2\lambda`$, $`\lambda(0)=\Delta_q`$, $`\lambda'(0)=\Delta_p+2\Delta_q/t`$, and let $`\zeta(s)=(1-s/t)^2\lambda(s)`$. Then $`\zeta(0)=\Delta_q`$, $`\zeta'(0)=\Delta_p`$, $`\zeta(t)=\zeta'(t)=0`$ and $`|\zeta|+|\zeta'|\le C|\Delta|`$. Let $`Z=(q,p)`$ solve (0.1) from $`z_1`$ under $`P`$. Let $`T_1`$ be the first time with $`|Z-z_m|\ge\epsilon^{1/3}`$. Let $`Z'=(q+\zeta,p+\zeta')`$. It starts at $`z'`$ and satisfies $`dq'=p'ds`$ and

```math
dp'=(-U'(q')-\gamma p')ds+\sqrt{2\gamma\epsilon}\,dB+v\,ds,\qquad v=\zeta''+U'(q+\zeta)-U'(q)+\gamma\zeta' .
```

Since $`\zeta''+\omega_0^2\zeta=\frac2{t^2}\lambda-\frac4t(1-\frac st)\lambda'`$ and $`|U'(q+\zeta)-U'(q)-\omega_0^2\zeta|\le C(|q-q_m|+|\zeta|)|\zeta|`$, for $`s\lt T_1`$ we get $`|v|\le C|\Delta|(t^{-1}+\epsilon^{1/3}+\gamma)`$. Let $`\beta_s=1\{s\lt T_1\}v_s/\sqrt{2\gamma\epsilon}`$. Then

```math
\int_0^t\beta^2ds\le C\frac{|\Delta|^2}{\gamma\epsilon}\,t\,\big(t^{-2}+\epsilon^{2/3}+\gamma^2\big)\le C\bar R^2\big(\epsilon^{1/3}+\epsilon^{1/3}+\gamma^2\epsilon^{-1/3}\big)=o_{\bar R}(1).
```

By Girsanov's theorem there is a measure $`P'`$ on the $`\sigma`$-field of the paths up to time $`t`$ under which $`B'_s=B_s+\int_0^s\beta`$ is a Brownian motion. The relative entropy of $`P`$ with respect to $`P'`$ is $`\frac12E\int_0^t\beta^2`$, so by Pinsker's inequality the total variation distance of $`P`$ and $`P'`$ is $`o_{\bar R}(1)`$. Under $`P'`$ the process $`Z'`$ stopped at $`T_1\wedge t`$ is the solution of (0.1) from $`z'`$ stopped at a stopping time that comes before it leaves $`D`$. So $`E'[w(Z'_{t\wedge T_1})]\le w(z')`$ by the strong Markov property. On $`\{T_1\gt t\}`$ we have $`Z_t=Z'_t\in\mathcal N`$. Next, $`P(T_1\le t)\to0`$ uniformly. Indeed $`H-U_m\ge0`$ near $`z_m`$, $`E[H(Z_{t\wedge T_1})-U_m]\le C_{\bar R}\epsilon+\gamma\epsilon t`$, and $`H-U_m\ge c\epsilon^{2/3}`$ at time $`T_1`$. So $`P(T_1\le t)\le C_{\bar R}\epsilon^{1/3}`$. Therefore

```math
w(z_1)=E[t\wedge T_1]+E[w(Z_{t\wedge T_1})]\le t+E[w(Z_t)1\{T_1\gt t\}]+P(T_1\le t)\bar w\le t+E'[w(Z'_t)1\{T_1\gt t\}]+o_{\bar R}(1)\bar w .
```

This proves (2.11).

*Step 3. Along the orbit.* Let $`z,z'\in O`$. Let $`\Phi_s`$ be the flow of $`\dot q=p,\dot p=-U'(q)`$. The orbit $`O`$ has a period bounded by $`C`$, so $`z'=\Phi_sz`$ with $`0\le s\le C`$. As long as $`Z`$ is in the compact set $`\mathcal N`$, the function $`U'`$ is Lipschitz with a fixed constant along both paths. So on $`\{\sup_{[0,C]}|B|\le R'\}`$ Gronwall's lemma, used up to the exit from $`\mathcal N`$, gives $`|Z_{s'}-\Phi_{s'}z|\le C(\sqrt{\gamma\epsilon}R'+\gamma\sqrt\epsilon)\le C(R'+1)\sqrt{\gamma\epsilon}`$ under $`P_z`$ for all $`s'\le s`$ up to this exit. For small $`\epsilon`$ the right side is smaller than the distance of $`O`$ to the complement of $`\mathcal N`$, so the exit does not happen before time $`s`$. So for each $`\eta'\gt 0`$ there is $`\bar R`$ such that for small $`\epsilon`$, with probability at least $`1-\eta'`$, $`Z`$ stays in $`\mathcal N`$ up to time $`s`$ and $`|Z_s-z'|\le\bar R\sqrt{\gamma\epsilon}`$. Stop at $`s`$ or at the exit from $`\mathcal N`$, whichever is first. With (2.11), $`w(z)\le C+w(z')+\epsilon^{-1/3}+(\eta'+o_{\bar R}(1))\bar w`$. Let $`\epsilon\to0`$ and then $`\eta'\to0`$. Since $`z,z'`$ are arbitrary, $`\sup_Ow-\inf_Ow\le o(1)\bar w+C\epsilon^{-1/3}`$. As $`\epsilon^{-1/3}\le C/(\gamma\epsilon)`$, (2.10) gives (2.9).

*Consequence.* $`\sup_Ow\ge\int w\,d\nu_\epsilon`$, so $`1/(\gamma\epsilon)=o(\sup_Ow)`$. By (2.9) $`\inf_Ow=(1-o(1))\sup_Ow`$. The numbers $`w(z_m)`$ and $`\int w\,d\nu_\epsilon`$ both lie between $`\inf_Ow`$ and $`(1+o(1))\sup_Ow`$. $`\square`$

## 3. The path over finitely many loops

**The energy as a time-changed Brownian motion.** By Itô's formula $`dx=\gamma\,dt-g\,p^2dt+\sqrt{2g}\,p\,dB`$. Let

```math
\vartheta_t=2g\int_0^tp_s^2ds .
```

This is the quadratic variation of the martingale $`\sqrt{2g}\int p\,dB`$. By the theorem of Dambis, Dubins and Schwarz there is, on a possibly enlarged probability space, a Brownian motion $`W`$ with

```math
x(Z_t)=x(Z_0)+\gamma t+Y(\vartheta_t),\qquad Y(s)=W(s)-\tfrac s2 .\tag{3.1}
```

This is exact. The law of $`Y`$ does not depend on $`\epsilon`$. On a piece of the path on which $`p`$ has a constant sign, the clock $`\vartheta`$ increases by $`2g\int|p|\,dq`$, which is $`2g`$ times an area.

**Time horizon and noise event.** Let $`\theta_\epsilon=\epsilon^{-3/4}`$. For $`r\gt 0`$ let $`\mathcal G_\epsilon`$ be the event that

```math
\sup_{t\le\theta_\epsilon}\sqrt{2\gamma\epsilon}\,|B_t|\le\epsilon^{1/2}\quad\text{and}\quad\sup_{t\le\theta_\epsilon}\sqrt{2\gamma\epsilon}\,\Big|\int_0^t1\{|q_s-q_b|\le r\}(q_s-q_b)dB_s\Big|\le\epsilon^{1/2}.
```

By Doob's inequality $`P(\mathcal G_\epsilon^c)\le C\gamma\epsilon\theta_\epsilon/\epsilon\le CG\epsilon^{1/4}\to0`$, uniformly in the starting point. For $`t\le\theta_\epsilon`$ we have $`\gamma t\le G\epsilon^{1/4}`$.

**Lemma 9 (three moves).** There are $`r_0`$ and $`C_*`$, depending only on $`U,y,G`$, such that the following holds for $`0\lt r\le r_0`$, $`K\ge1`$, $`\kappa\in(0,1)`$ and $`\epsilon\le\epsilon(r,K,\kappa)`$. Consider a path in $`\mathcal G_\epsilon`$ and a time interval $`[t_1,t_2]\subset[0,\theta_\epsilon]`$ with $`t_2\le\tau_y^+`$ on which $`|x(Z_t)|\le K+1`$. Here $`\tau_y^+=\inf\{t\gt 0:q_t\ge y\}`$ as in Section 1, so that a path may start on $`\{q=y\}`$ with $`p\lt 0`$. For a start in $`D_y`$ it is the same as $`\tau_y`$. All statements hold as long as the time is in $`[t_1,t_2]`$.

(M1) *Fast leg.* Let $`\mathcal J=[q_-+r,q_b-r]`$ or $`\mathcal J=[q_b+r,y]`$. If $`q_{t_1}\in\mathcal J`$, then $`p`$ keeps its sign and $`q`$ is monotone until the path leaves $`\mathcal J`$ at the end point in the direction of $`p`$. This takes at most a time $`C_r`$. The clock increases by $`2g\int\sqrt{2(E_b-U)}\,dq`$ over the traversed interval, up to an error $`g\,o(1)`$, where $`o(1)\to0`$ as $`\epsilon\to0`$ for fixed $`r,K`$.

(M2) *Left turn.* If $`q_{t_1}\le q_-+r`$, then the path leaves $`\{q\le q_-+r\}`$ within a time $`C_*`$, with $`p\gt 0`$. The clock increases by at most $`C_*gr^{3/2}`$.

(M3) *Saddle.* Suppose $`|q_{t_1}-q_b|\le r`$. Until the path leaves $`\{|q-q_b|\le r\}`$, the clock increases by at most $`C_*gr^2`$. Suppose also that $`x(Z_t)\ge\kappa`$ during this stay. Then $`p\ne0`$, $`q`$ is monotone, and the path leaves within a time $`C_*r/\sqrt{\epsilon\kappa}`$ in the direction of $`p`$. Suppose instead that $`x(Z_t)\le-\kappa`$ during this stay. Then $`q\ne q_b`$, and the path leaves within a time $`C_*r/\sqrt{\epsilon\kappa}`$ on the side where it was at time $`t_1`$, moving away from $`q_b`$.

*Proof.* On the interval $`p^2=2(E_b-U(q)+\epsilon x)`$ with $`|\epsilon x|\le(K+1)\epsilon`$.

(M1) On $`\mathcal J`$, $`E_b-U\ge c_r\gt 0`$. So $`p^2\ge c_r`$ for small $`\epsilon`$. Hence $`p`$ has no zero and $`q`$ moves with speed at least $`\sqrt{c_r}`$. The clock increases by $`2g\int|p|dq`$, where $`|p|=\sqrt{2(E_b-U(q))+O((K+1)\epsilon)}`$ uniformly.

(M2) For $`r\le r_0`$ we have $`U'\le-c_6\lt 0`$ on $`[q_--r_0,q_-+r_0]`$. Since $`U(q)\le E_b+(K+1)\epsilon`$, $`q\ge q_--C(K+1)\epsilon`$. So $`p^2\le C_*r`$ for small $`\epsilon`$. On $`\mathcal G_\epsilon`$ and for $`s\in[t_1,t]`$ with the path still in $`\{q\le q_-+r\}`$, $`p_t-p_{t_1}\ge\int_{t_1}^t(c_6-\gamma|p|)ds-2\epsilon^{1/2}\ge\frac{c_6}2(t-t_1)-2\epsilon^{1/2}`$. As $`|p_t-p_{t_1}|\le2\sqrt{C_*r}`$, the stay is not longer than $`C\sqrt r`$. At the exit $`q=q_-+r`$ and $`p\ge0`$. There $`p^2\ge c_r`$, so $`p\gt 0`$. The clock increases by at most $`2g\cdot C_*r\cdot C\sqrt r`$.

(M3) For small $`r_0`$ and $`\xi=q-q_b`$ with $`|\xi|\le r_0`$ we have $`c\xi^2\le E_b-U(q)\le C\xi^2`$ and $`\xi U'(q)\le-c\xi^2`$. So $`|p|\le C_*r`$ for small $`\epsilon`$. By Itô's formula $`d(\xi p)=[p^2-\xi U'-\gamma\xi p]dt+\sqrt{2\gamma\epsilon}\,\xi\,dB`$. On $`\mathcal G_\epsilon`$, for $`t`$ in the stay,

```math
\int_{t_1}^tp^2ds\le\xi_tp_t-\xi_{t_1}p_{t_1}+\int_{t_1}^t\xi U'ds+\gamma\int_{t_1}^t|\xi p|ds+2\epsilon^{1/2}\le2C_*r^2+C_*r^2\gamma\theta_\epsilon+2\epsilon^{1/2}\le3C_*r^2 .\tag{3.2}
```

This is the clock bound, after $`C_*`$ is renamed. It holds whatever the length of the stay is.

If $`x\ge\kappa`$, then $`p^2\ge2\epsilon\kappa`$ because $`E_b\ge U(q)`$ on the stay. So $`p`$ has no zero and $`|\dot q|\ge\sqrt{2\epsilon\kappa}`$. The stay is not longer than $`2r/\sqrt{2\epsilon\kappa}`$.

If $`x\le-\kappa`$, then $`E_b-U(q)\ge\epsilon\kappa`$, so $`|\xi|\ge c\sqrt{\epsilon\kappa}`$ and $`q`$ stays on one side of $`q_b`$. On the left side $`U'(q)\ge c|\xi|\ge c\sqrt{\epsilon\kappa}`$. Therefore, for $`t`$ in the stay, $`p_t-p_{t_1}\le-(c\sqrt{\epsilon\kappa}-C\gamma r)(t-t_1)+2\epsilon^{1/2}\le-\frac c2\sqrt{\epsilon\kappa}(t-t_1)+2\epsilon^{1/2}`$. Since $`|p|\le C_*r`$, the stay is not longer than $`C(r+\epsilon^{1/2})/\sqrt{\epsilon\kappa}`$. The path leaves at $`q=q_b-r`$ with $`p\le0`$, and there $`p^2\ge c_r`$, so $`p\lt 0`$. The right side is symmetric. $`\square`$

Now let $`g(\epsilon)\to g_0=\delta/I\in(0,\infty)`$. Put $`a_y=\int_{q_b}^y\sqrt{2(E_b-U)}dq`$ and

```math
s_0=2g_0a_y,\qquad s_n=s_0+2n\delta,\qquad S_n=x+Y(s_n)\quad(n\ge0).
```

Under $`P`$ the increments $`S_n-S_{n-1}`$, $`n\ge1`$, are independent $`N(-\delta,2\delta)`$ variables, and $`S_0-x`$ is an independent $`N(-\frac{s_0}2,s_0)`$ variable.

**Proposition 10 (capture probability).** For $`x\in\mathbb R`$ let $`z_\epsilon=(y,-\sqrt{2(E_b-U(y)+\epsilon x)})`$, which is defined for small $`\epsilon`$. Recall that $`h_y(z_\epsilon)=P_{z_\epsilon}(\sigma_B\lt \tau_y^+)`$, because $`z_\epsilon\in\{q=y\}`$. Then

```math
\lim_{\epsilon\to0}h_y(z_\epsilon)=\mathcal P_y(x):=P(S_0\gt 0,\ S_n\lt 0\text{ for all }n\ge1).
```

*Proof.* Fix $`\bar N\ge1`$. For $`K\ge1`$, $`\kappa,b\in(0,1)`$ let $`\mathcal E=\mathcal E(K,\kappa,b)`$ be the event that

```math
\sup_{0\le s\le s_{\bar N}+1}|x+Y(s)|\le K,\qquad|S_n|\ge3\kappa\ (0\le n\le\bar N),\qquad|Y(s)-Y(s_n)|\le\kappa\ \text{ for }|s-s_n|\le b,\ 0\le n\le\bar N .
```

Its probability does not depend on $`\epsilon`$. It is as close to 1 as we like if first $`K`$ is large and $`\kappa`$ is small, and then $`b`$ is small, because the $`S_n`$ have continuous distributions. Given these, choose $`r`$ so small that

```math
(\bar N+2)\,(C_*+C)\,2G\,(r^2+r^{3/2})\le b/4,\tag{3.3}
```

where $`C`$ is such that $`\int_{|q-q_b|\le r}\sqrt{2|E_b-U|}dq+\int_{q_-}^{q_-+r}\sqrt{2(E_b-U)}dq\le C(r^2+r^{3/2})`$. Then let $`\epsilon`$ be small. We follow a path in $`\mathcal E\cap\mathcal G_\epsilon`$ started at $`z_\epsilon`$, up to the first time $`t_*`$ at which $`t=\theta_\epsilon`$, or $`\vartheta_t=s_{\bar N}+1`$, or $`t=\tau_y^+`$. In this proof the exit is always the time $`\tau_y^+`$. Up to $`t_*`$, (3.1) gives $`|x(Z_t)|\le K+1`$, so Lemma 9 applies.

The path starts at $`q=y`$ with $`p\lt 0`$. By (M1) it reaches $`q_b+r`$. By (3.3) the clock is then within $`b/2`$ of $`s_0`$, for small $`\epsilon`$. Then the 0-th stay near the saddle begins.

*Induction.* Suppose that the $`n`$-th stay, $`0\le n\le\bar N`$, begins at a clock value within $`b/2`$ of $`s_n`$. By (M3) and (3.3) the clock stays within $`b`$ of $`s_n`$ during the stay. By (3.1) and the definition of $`\mathcal E`$, $`|x(Z_t)-S_n|\le\kappa+\gamma t\le2\kappa`$ during the stay. So $`|x(Z_t)|\ge\kappa`$, and $`x(Z_t)`$ has the sign of $`S_n`$ during the whole stay. Now (M3) decides what happens.

- If $`S_n\gt 0`$, the path crosses to the other side of the saddle.
- If $`S_n\lt 0`$, the path returns to the side from which it came.

If the path leaves the stay to the right, it has $`p\gt 0`$, and by (M1) it reaches $`y`$. It exits, and it has not hit $`B`$, because $`|x|\le K+1`$ up to then. If it leaves to the left, it has $`p\lt 0`$. By (M1), (M2), (M1) it goes to $`q_-+r`$, turns, and comes back to $`q_b-r`$. The next stay begins. The clock has increased since the beginning of the $`n`$-th stay by $`2g\cdot2\int_{q_-+r}^{q_b-r}\sqrt{2(E_b-U)}dq`$ plus the errors of (M1), (M2) and (M3). Since $`2g_0I=2\delta`$, the sum of all errors up to the beginning of stay $`n+1`$ is at most $`b/4+o(1)\le b/2`$ by (3.3). So the induction hypothesis holds for $`n+1`$.

The total time of these at most $`\bar N+1`$ stays and the legs between them is at most $`C_{r,\bar N}+C(\bar N+1)r/\sqrt{\epsilon\kappa}`$, which is smaller than $`\theta_\epsilon=\epsilon^{-3/4}`$ for small $`\epsilon`$. The clock stays below $`s_{\bar N}+1`$. So $`t_*`$ is not reached before the exit or before the end of the $`\bar N`$-th stay.

*Result.* On $`\mathcal E\cap\mathcal G_\epsilon`$ there are two cases.

(1) $`S_0\lt 0`$, or $`S_0\gt 0`$ and $`S_n\gt 0`$ for some $`1\le n\le\bar N`$. Then the path exits before it hits $`B`$.

(2) $`S_0\gt 0`$ and $`S_1,\dots,S_{\bar N}\lt 0`$. Then at the end $`T_{\bar N}`$ of the $`\bar N`$-th stay the path has not exited, $`q=q_b-r`$ and $`|x(Z_{T_{\bar N}})-S_{\bar N}|\le2\kappa`$.

The time $`T_{\bar N}`$ can be taken as a stopping time. The 0-th stay begins at the first hitting of $`q_b+r`$, stay $`n`$ begins at the first hitting of $`q_b-r`$ after the first visit to $`q_m`$ after the end of stay $`n-1`$, and a stay ends when $`|q-q_b|\ge r`$ holds again.

*Limits.* Case (1) gives $`\limsup_\epsilon h_y(z_\epsilon)\le P(S_0\gt 0,S_1\lt 0,\dots,S_{\bar N}\lt 0)+P(\mathcal E^c)`$. For the lower bound let $`L\ge L_0`$. By the strong Markov property at $`T_{\bar N}`$ and (2.8),

```math
\liminf_{\epsilon\to0}h_y(z_\epsilon)\ge P(S_0\gt 0,S_1\lt 0,\dots,S_{\bar N}\lt 0,S_{\bar N}\le-L-2)-P(\mathcal E^c)-Ce^{-L/2}.
```

First let $`P(\mathcal E^c)\to0`$ through the choice of $`K,\kappa,b`$. Then let $`\bar N\to\infty`$. Since $`S_{\bar N}\to-\infty`$ almost surely, both bounds become $`\mathcal P_y(x)`$, up to $`Ce^{-L/2}`$. Let $`L\to\infty`$. $`\square`$

**Remark (the thermal gain at the saddle).** In perturbation theory along the separatrix the thermal energy gain diverges, because the separatrix takes infinite time (Pollak and Ankerhold, arXiv:1304.1933). Here this is the term $`\gamma t`$ in (3.1). On the event considered the total time is at most $`\epsilon^{-3/4}`$, so $`\gamma t\le G\epsilon^{1/4}`$ in units of $`k_BT`$. The loss and the fluctuation enter only through $`\int p^2dt`$, and (3.2) bounds the saddle part of it by $`3C_*r^2`$ whatever the transit time is.

## 4. The limiting random walk

Let $`X_1,X_2,\dots`$ be independent $`N(-\delta,2\delta)`$ variables, $`T_n=X_1+\dots+X_n`$ and $`S_n=x+T_n`$. Let $`N_+=\#\{n\ge1:S_n\gt 0\}`$, which is almost surely finite. For $`\varsigma\in[-1,1)`$ let $`v(x)=E_x[\varsigma^{N_+}]`$ with $`0^0=1`$. Let $`p_n(\delta)=P(T_n\gt 0)=\frac12\mathrm{erfc}(\frac12\sqrt{n\delta})`$.

**Lemma 11.** For $`\delta\gt 0`$ and $`\varsigma\in[-1,1)`$

```math
\int_0^\infty e^{-x}\,E_x[\varsigma^{N_+}]\,dx=\exp\Big(-2\sum_{n\ge1}\frac{1-\varsigma^n}n\,p_n(\delta)\Big),\qquad A(\delta)=\exp\Big(-2\sum_{n\ge1}\frac{p_n(\delta)}n\Big).
```

In particular

```math
\int_0^\infty e^{-x}P_x(S_n\lt 0\ \forall n\ge1)\,dx=A(\delta),\qquad\int_0^\infty e^{-x}E_x[(-1)^{N_+}]\,dx=\frac{A(\delta)^2}{A(2\delta)} .
```

*Proof.* *Step 1. An equation for transforms.* Let $`\varphi(s)=E[e^{sX_1}]=e^{-\delta s(1-s)}`$. On the strip $`\Sigma=\{0\lt \mathrm{Re}\,s\lt 1\}`$, with $`s=\sigma+i\lambda`$, $`|\varphi(s)|=e^{-\delta(\sigma(1-\sigma)+\lambda^2)}\lt 1`$. Since $`\varphi(1)=1`$, $`e^{T_n}`$ is a martingale and $`P(\sup_{n\ge1}T_n\ge a)\le e^{-a}`$ for $`a\gt 0`$. So $`0\le1-v(x)\le2P_x(N_+\ge1)\le2e^x`$ for $`x\lt 0`$. Let $`k(x)=(1-v(x))1\{x\lt 0\}`$, $`v_+=v1\{x\gt 0\}`$, and for a function $`f`$ let $`\hat f(s)=\int e^{-sx}f(x)dx`$. Then $`\hat v_+`$ is analytic on $`\mathrm{Re}\,s\gt 0`$ and $`\hat k`$ is analytic on $`\mathrm{Re}\,s\lt 1`$. The first step of the walk gives $`v(x)=E[\varsigma v_+(x+X)]+E[1\{x+X\lt 0\}]-E[k(x+X)]`$ for all $`x`$, where $`X=X_1`$. For $`x\lt 0`$ the left side is $`1-k(x)`$ and for $`x\gt 0`$ it is $`v_+(x)`$. Hence, for $`x\ne0`$,

```math
v_+(x)-\varsigma E v_+(x+X)+\big(1\{x\lt 0\}-P(x+X\lt 0)\big)-\big(k(x)-Ek(x+X)\big)=0 .
```

For $`s\in\Sigma`$ each term is integrable against $`e^{-sx}`$, and $`\int e^{-sx}Ef(x+X)dx=\varphi(s)\hat f(s)`$. The third term has transform $`E\int e^{-sx}(1\{x\lt 0\}-1\{x\lt -X\})dx=E[(e^{sX}-1)/s]=(\varphi(s)-1)/s`$. So on $`\Sigma`$

```math
(1-\varsigma\varphi(s))\,\hat v_+(s)=(1-\varphi(s))\Big(\frac1s+\hat k(s)\Big).\tag{4.1}
```

*Step 2. Factorisation.* On $`\Sigma`$, $`1-\varsigma\varphi=\exp(-\sum_n\varsigma^n\varphi^n/n)`$ and $`\varphi(s)^n=\alpha_n(s)+\beta_n(s)`$ with $`\alpha_n(s)=E[e^{sT_n}1\{T_n\gt 0\}]`$ and $`\beta_n(s)=E[e^{sT_n}1\{T_n\lt 0\}]`$. We have $`|\alpha_n(s)|\le E[e^{T_n/2}]=e^{-n\delta/4}`$ for $`\mathrm{Re}\,s\le\frac12`$, and $`|\alpha_n(s)|\le\varphi(\sigma)^n`$ for $`\frac12\le\sigma\lt 1`$. Similarly $`|\beta_n(s)|\le e^{-n\delta/4}`$ for $`\mathrm{Re}\,s\ge\frac12`$ and $`|\beta_n(s)|\le\varphi(\sigma)^n`$ for $`0\lt \sigma\le\frac12`$. So

```math
\mathcal A_\varsigma(s)=\exp\Big(-\sum_n\frac{\varsigma^n}n\alpha_n(s)\Big),\qquad\mathcal B_\varsigma(s)=\exp\Big(-\sum_n\frac{\varsigma^n}n\beta_n(s)\Big)
```

are analytic without zeros on $`\mathrm{Re}\,s\lt 1`$ and on $`\mathrm{Re}\,s\gt 0`$. They are bounded above and away from 0 on $`\mathrm{Re}\,s\le\frac12`$ and on $`\mathrm{Re}\,s\ge\frac12`$ respectively. This includes $`\varsigma=1`$. On $`\Sigma`$, $`1-\varsigma\varphi=\mathcal A_\varsigma\mathcal B_\varsigma`$. So (4.1) becomes

```math
\frac{\mathcal B_\varsigma(s)}{\mathcal B_1(s)}\hat v_+(s)=\frac{\mathcal A_1(s)}{\mathcal A_\varsigma(s)}\Big(\frac1s+\hat k(s)\Big)\qquad(s\in\Sigma).\tag{4.2}
```

*Step 3. Liouville.* The left side of (4.2) is analytic on $`\mathrm{Re}\,s\gt 0`$. The right side is analytic on $`\mathrm{Re}\,s\lt 1`$ except for a simple pole at 0 with residue $`c_0=\mathcal A_1(0)/\mathcal A_\varsigma(0)`$. Together they define a function $`\mathcal K(s)`$ on $`\mathbb C\setminus\{0\}`$, and $`\mathcal K(s)-c_0/s`$ is entire. For $`\mathrm{Re}\,s\ge\frac12`$ it is bounded because $`|\hat v_+(s)|\le1/\mathrm{Re}\,s\le2`$. For $`\mathrm{Re}\,s\le\frac12`$ and $`|s|\ge1`$ it is bounded because $`|\hat k(s)|\le2/(1-\mathrm{Re}\,s)\le4`$. So it is constant. For real $`s\to+\infty`$, $`\hat v_+(s)\le1/s\to0`$, so the constant is 0. At $`s=1`$ this gives

```math
\hat v_+(1)=\frac{\mathcal A_1(0)\,\mathcal B_1(1)}{\mathcal A_\varsigma(0)\,\mathcal B_\varsigma(1)} .
```

Now $`\alpha_n(0)=p_n`$. Under the tilted law with density $`e^{T_n}`$ the variable $`T_n`$ is $`N(n\delta,2n\delta)`$. So $`\beta_n(1)=P(N(n\delta,2n\delta)\lt 0)=p_n`$. This gives the first formula.

*Step 4. The function $`A`$.* For $`a\gt 0`$ let $`\Gamma(a)=\int_{\mathbb R}\frac{e^{-a(\lambda^2+1/4)}}{\lambda^2+1/4}d\lambda`$. Then $`\Gamma(0+)=2\pi`$ and $`\Gamma'(a)=-e^{-a/4}\sqrt{\pi/a}`$. The function $`2\pi\,\mathrm{erfc}(\frac12\sqrt a)`$ has the same value at $`0`$ and the same derivative. So $`\Gamma(a)=2\pi\,\mathrm{erfc}(\frac12\sqrt a)`$. Expand the logarithm in $`A(\delta)`$. All terms have one sign, so the sum and the integral can be exchanged, and $`\ln A(\delta)=-\sum_n\frac1{2\pi n}\Gamma(n\delta)=-\sum_n\frac1n\mathrm{erfc}(\frac12\sqrt{n\delta})=-2\sum_np_n(\delta)/n`$.

*Step 5. Special cases.* $`\varsigma=0`$ gives $`A(\delta)`$. For $`\varsigma=-1`$ the exponent is $`-2\sum_n\frac{p_n}n+2\sum_n\frac{(-1)^np_n}n`$. Since $`\sum_n\frac{(-1)^n p_n(\delta)}n=-\sum_n\frac{p_n(\delta)}n+\sum_m\frac{p_{2m}(\delta)}m`$ and $`p_{2m}(\delta)=p_m(2\delta)`$, the exponent equals $`2\ln A(\delta)-\ln A(2\delta)`$. $`\square`$

## 5. Proof of Theorem A

Let $`\gamma I/\epsilon\to\delta`$, and let $`\epsilon_j\to0`$ be any sequence. Finiteness of the mean for small $`\epsilon`$ is Lemma 6 (i) with $`y=q_b+\eta`$. By Proposition 2 the set of levels $`y`$ at which (1.3) fails for some $`\epsilon_j`$ is a null set. The hypothesis of Proposition 2 holds by Lemma 6 (i) with $`y=q_b+\hat\eta`$. Fix a level $`y\in(q_b,q_b+\hat\eta)`$ outside this null set. Take $`B`$ and $`O`$ from Section 2. Then (1.3) with $`\varphi=1`$ is

```math
J_y\int w_y\,d\nu_y=\int_{D_y}h_y\,d\mu\qquad(\epsilon=\epsilon_j).\tag{5.1}
```

*The flux.* Substitute $`p\,dp=\epsilon\,dx`$ at $`q=y`$. Then

```math
J_y=\epsilon e^{-E_b/\epsilon}\int_{x\gt -(E_b-U(y))/\epsilon}e^{-x}\,h_y\big(y,-\sqrt{2(E_b-U(y)+\epsilon x)}\big)\,dx .
```

By Proposition 10 the integrand converges for every $`x\in\mathbb R`$ to $`e^{-x}\mathcal P_y(x)`$. It is at most $`e^{-x}`$ for $`x\gt -L_0`$, and at most $`Ce^{x}`$ for $`x\le-L_0`$ by Lemma 4. By dominated convergence

```math
J_y=\epsilon e^{-E_b/\epsilon}\Big(\int_{\mathbb R}e^{-x}\mathcal P_y(x)\,dx+o(1)\Big).
```

Let $`\xi_0=S_0-x`$, which is $`N(-\frac{s_0}2,s_0)`$ and independent of the later steps. Let $`\mathcal P(x')=1\{x'\gt 0\}P_{x'}(S_n\lt 0\ \forall n\ge1)`$ for the walk of Section 4. Then $`\mathcal P_y(x)=E\mathcal P(x+\xi_0)`$, and by Fubini's theorem $`\int e^{-x}\mathcal P_y(x)dx=E[e^{\xi_0}]\int e^{-x'}\mathcal P(x')dx'=\int_0^\infty e^{-x'}\mathcal P(x')dx'`$, since $`E[e^{\xi_0}]=1`$. By Lemma 11 this is $`A(\delta)`$.

*Conclusion.* By (5.1) and Lemma 7, $`\int w_yd\nu_y=(1+o(1))\frac{2\pi}{\omega_0A(\delta)}e^{\Delta U/\epsilon}`$. This is much larger than $`1/(\gamma\epsilon)\le C\epsilon^{-2}`$. The measure $`\nu_y`$ lives on $`O=\partial B`$. By Lemma 8, $`e^{-\Delta U/\epsilon}w_y(z_m)\to\frac{2\pi}{\omega_0A(\delta)}`$ along $`\epsilon_j`$.

*The level $`q_b+\eta`$.* Choose $`y'\lt q_b+\eta\lt y''`$, both in $`(q_b,q_b+\hat\eta)`$ and outside the null set. Then $`w_{y'}(z_m)\le E_{z_m}[\tau^\epsilon_\eta]\le w_{y''}(z_m)`$. The outer terms, multiplied by $`e^{-\Delta U/\epsilon}`$, have the same limit. The sequence $`\epsilon_j`$ was arbitrary. $`\square`$

**Corollary.** For every $`c\gt 0`$ the same limit holds for $`E_z[\tau^\epsilon_\eta]`$, uniformly over the starting points $`z`$ with $`q\le q_b`$ and $`H(z)\le E_b-c`$. Indeed $`h_y(z)\inf_Ow_y\le w_y(z)\le C/(\gamma\epsilon)+\sup_Ow_y`$, and $`h_y\to1`$ uniformly there by (2.8).

## 6. Proof of Theorem B

Now $`g=\gamma/\epsilon\to0`$ at any rate. Section 2 and Lemma 9 hold as they stand, because their constants do not depend on a lower bound for $`g`$.

**Lemma 12 (one loop).** Fix $`y`$, $`0\lt \kappa\lt 1`$ and $`K\ge\kappa`$. Uniformly over $`z\in D_y`$ with $`x(z)\in[\kappa,K]`$, the probability that $`\tau_y\lt \sigma_B`$ and $`\sup_{t\le\tau_y}|x(Z_t)-x(z)|\le\kappa/2`$ tends to 1 as $`\epsilon\to0`$.

*Proof.* Let $`b\in(0,1)`$. Consider the event $`\mathcal G_\epsilon\cap\{\sup_{s\le b}|Y(s)|\le\kappa/4\}`$. Its probability tends to 1 if first $`\epsilon\to0`$ and then $`b\to0`$. Fix $`r\le r_0`$. Follow the path up to the first time $`t_*`$ at which $`t=\theta_\epsilon`$ or $`\vartheta_t=b`$ or $`t=\tau_y`$. Up to $`t_*`$ we have $`|x(Z_t)-x(z)|\le\kappa/4+\gamma t\le\kappa/2`$ by (3.1), so $`x(Z_t)\ge\kappa/2`$. By Lemma 9, used with $`\kappa/2`$ and $`K+1`$, the path has only the following moves. While $`p\gt 0`$ and $`q\ge q_-+r`$, it moves to the right through the saddle region up to $`y`$. While $`p\lt 0`$ and $`q\ge q_-+r`$, it moves to the left up to $`q_-+r`$. Below $`q_-+r`$ it turns and comes back with $`p\gt 0`$. Every region is passed at most twice. The total time is at most $`C_r+C/\sqrt{\epsilon\kappa}\lt \theta_\epsilon`$. The clock increases by at most $`Cg`$, which is smaller than $`b`$ for small $`\epsilon`$. So $`q`$ reaches $`y`$ at time $`t_*`$. Before that $`H\gt E_b`$, so $`B`$ is not hit. $`\square`$

*Proof of Theorem B.* Take $`\epsilon_j`$ and a good level $`y`$ as in Section 5. Let $`\varpi`$ be a smooth nonincreasing function on $`\mathbb R`$ with $`\varpi=1`$ on $`(-\infty,1]`$ and $`\varpi=0`$ on $`[2,\infty)`$. Let $`\mathcal F(x)=\int_{-\infty}^xe^s\varpi(s)ds`$. Then $`0\le\mathcal F\le e^2`$ and $`\mathcal F(x)=e^x`$ for $`x\le1`$. By Itô's formula

```math
L[\mathcal F(x(z))]=\frac\gamma\epsilon(\epsilon-p^2)\mathcal F'+\frac{\gamma p^2}\epsilon\mathcal F''=\gamma e^x\Big[\varpi(x)+\frac{p^2}\epsilon\varpi'(x)\Big].
```

This is a bounded function on $`D_y`$ for each $`\epsilon`$, and it is even in $`p`$. Since $`E_z\tau_y\lt \infty`$, $`E_z\mathcal F(x(Z_\tau))-\mathcal F(x(z))=E_z\int_0^\tau L[\mathcal F(x)](Z_t)dt`$ for $`z\in O`$. Integrate against $`\nu_y`$, multiply by $`J_y`$ and use (1.3). Since $`e^xe^{-H/\epsilon}=e^{-E_b/\epsilon}`$, this gives

```math
J_y\Big(\int\nu_y(dz)E_z\mathcal F(x(Z_\tau))-e^{C_1-\Delta U/\epsilon}\Big)=\gamma e^{-E_b/\epsilon}\int_{D_y}h_y(z)\Big[\varpi(x(z))+\frac{p^2}\epsilon\varpi'(x(z))\Big]dq\,dp .\tag{6.1}
```

*Right side of (6.1).* The set $`\{z\in D_y:x(z)\le2\}`$ is contained in a bounded set that does not depend on $`\epsilon\le1`$. For $`q\lt q_b`$ and $`H\lt E_b`$, $`h_y(z)\to1`$ by (2.8), because $`x(z)\to-\infty`$. For $`q_b\lt q\lt y`$ and $`H\lt E_b`$, $`h_y(z)\to0`$ by Lemma 4. A point with $`H\gt E_b`$ has $`x(z)\gt 2`$ for small $`\epsilon`$, and $`\{H=E_b\}`$ is a null set. So $`\int h_y\varpi(x)dqdp\to|\{q\lt q_b,H\lt E_b\}|=I`$ by dominated convergence. For the second term, for fixed $`q`$ the substitution $`p\,dp=\epsilon\,dx`$ gives $`\int\frac{p^2}\epsilon1\{1\le x\le2\}dp\le2\int_1^2|p|\,dx\le C`$. By Lemma 12, $`h_y\to0`$ uniformly on $`\{z\in D_y:1\le x(z)\le2\}`$. So the second term tends to 0. The integral on the right of (6.1) tends to $`I`$.

*Left side of (6.1).* We show $`E_z\mathcal F(x(Z_\tau))\to1`$ uniformly for $`z\in O`$. Let $`\kappa\in(0,1)`$ and let $`T'`$ be the first time with $`x(Z_t)\ge\kappa/2`$. By the strong Markov property and Lemma 12 with $`\kappa/2`$ in place of $`\kappa`$, the probability that $`T'\lt \tau`$ and that $`x(Z_t)\ge\kappa`$ for some $`t\in[T',\tau]`$ tends to 0. So with probability tending to 1, $`x(Z_t)\lt \kappa`$ for all $`t\le\tau`$. Hence $`\limsup\sup_{z \in O} E_z\mathcal F(x(Z_\tau))\le e^\kappa`$. For the lower bound let $`T_b`$ be the first time with $`q=q_b`$. It satisfies $`T_b\le\tau`$, and $`x(Z_{T_b})\ge0`$ because $`U(q_b)=E_b`$. Let $`T''\ge T_b`$ be the first time after $`T_b`$ with $`x\ge1`$. For $`x\le1`$, $`L[\mathcal F(x)]=\gamma e^x\ge0`$. So $`E_z\mathcal F(x(Z_{\tau\wedge T''}))\ge E_z\mathcal F(x(Z_{T_b}))\ge1`$. As $`P_z(T''\lt \tau)\to0`$ uniformly and $`0\le\mathcal F\le e^2`$, $`\liminf\inf_{z \in O} E_z\mathcal F(x(Z_\tau))\ge1`$. Let $`\kappa\to0`$.

*Conclusion.* So $`J_y=(1+o(1))\gamma I\,e^{-E_b/\epsilon}`$. By (1.3) with $`\varphi=1`$ and Lemma 7, $`\int w_yd\nu_y=(1+o(1))\frac{2\pi\epsilon}{\omega_0\gamma I}e^{\Delta U/\epsilon}`$. Then $`\gamma\epsilon\int w_yd\nu_y\to\infty`$, so Lemma 8 gives the same asymptotics for $`w_y(z_m)`$. The passage to the level $`q_b+\eta`$ is as in Section 5. Finiteness is Lemma 6 (i). $`\square`$

## 7. Proof of Theorem C

Now $`U`$ is the even double well and $`q_b=0`$. The state space is $`\mathbb R^2`$. Let

```math
B_\pm=\{\pm q\gt 0,\ H\le U_m+C_1\epsilon\},\qquad O_\pm=\partial B_\pm,\qquad\pi(z)=P_z(\sigma_{B_+}\lt \sigma_{B_-}).
```

**7.1 The estimates of Section 2.** (a) *Lemma 3* holds in each well, with the same proof. Before $`T`$ the path does not leave the half plane in which it started.

(b) *Lemma 5* becomes $`E_z[\sigma_{B_+}\wedge\sigma_{B_-}]\le C(1+\hat H(z))/(\gamma\epsilon)`$ for all $`z\in\mathbb R^2`$, with $`\hat H=H-\inf U`$. In the proof take $`\chi=U'`$ on $`[-R_1,R_1]`$, $`\chi=-1`$ to the left of $`-R_1-1`$, $`\chi=1`$ to the right of $`R_1+1`$ and convex combinations in between. Then $`\chi U'\ge c\min(1,(q-q_m)^2,(q+q_m)^2,q^2)`$. In (2.5) the minimum contains both $`|z\mp z_m|^2`$. Parts 2 and 3 concern only the energy near $`E_b`$ and a neighbourhood of the saddle, and do not change.

(c) *Finite means.* $`w_+(z):=E_z\sigma_{B_+}\le C_\epsilon(1+\hat H(z))`$. The proof is that of Lemma 6 (i), with $`\tau`$ replaced by $`\sigma_{B_+}`$, $`B`$ by $`B_-`$ and the control path steered from $`z\in B_-`$ to the interior point $`(q_m,0)`$ of $`B_+`$ in unit time. Here $`b`$ is chosen so small that $`C'sb`$ is also smaller than the distance from $`(q_m,0)`$ to the complement of $`B_+`$, which is positive for fixed $`\epsilon`$. By symmetry $`E_z\sigma_{B_-}\lt \infty`$.

(d) *No return.* For $`q\lt 0`$ and $`x(z)\le-L_0`$, $`\pi(z)\le Ce^{x(z)/2}+\rho(\epsilon)`$. For $`q\gt 0`$ and $`x(z)\le-L_0`$, $`1-\pi(z)\le Ce^{x(z)/2}+\rho(\epsilon)`$. The proof is that of Lemma 6 (ii), with (b) in place of (2.4).

(e) *Lemma 8* holds for $`w=w_+`$, $`O=O_-`$ and the starting point $`(-q_m,0)`$. The proof uses only the behaviour near the bottom of the well, (b), and the strong Markov property.

**7.2 The identity.** Let $`Z`$ be the stationary two-sided process with law $`\mu/N`$. By (c) and Lemma 1 it almost surely visits $`B_+`$ and $`B_-`$ at arbitrarily large positive and negative times. Say that the state at time $`t`$ is $`+`$ or $`-`$ according to which of $`B_+,B_-`$ was visited last up to time $`t`$. The state changes from $`+`$ to $`-`$ at times $`\sigma_i`$ and from $`-`$ to $`+`$ at times $`\sigma_i'`$, and these times are locally finite. The law of $`Z`$ is invariant under $`z\mapsto-z`$, because $`U`$ is even and Brownian motion is symmetric. So the state is $`-`$ at time 0 with probability $`\frac12`$. Let $`\Lambda`$ be the expected number of $`\sigma_i`$ in $`[0,1)`$. As in (d) and (f) of the proof of Proposition 2 there is a probability measure $`\nu`$ on $`O_-`$ with

```math
\Lambda\int w_+\,d\nu=\tfrac12 .\tag{7.1}
```

*Signed crossings.* Let $`0\lt y\lt q_m/2`$ be a level such that almost surely no time has $`q_t=y`$ and $`p_t=0`$. Almost every $`y`$ has this property. Let $`\epsilon`$ be small enough that $`B_+\subset\{q\gt q_m/2\}`$. During a time interval $`[\sigma'_j,\sigma_i)`$ in which the state is $`+`$, the path goes from $`q\gt y`$ to $`q\lt 0`$. So the number of downcrossings of $`y`$ minus the number of upcrossings in this interval is 1. The expected number of all crossings of $`y`$ in $`[0,1)`$ is $`N^{-1}\int|p|e^{-H(y,p)/\epsilon}dp\lt \infty`$ for almost every $`y`$, by the area formula. So mass transport applies to the signed count, and $`\Lambda`$ equals the expected number of downcrossings minus upcrossings of $`y`$ in $`[0,1)`$ at times when the state is $`+`$. By Lemma 1, for $`z\notin B_+\cup B_-`$, the probability that the state at time 0 is $`+`$, given $`Z_0=z`$, is $`\pi(\mathcal Rz)`$. The area formula, used as in (b) of the proof of Proposition 2 for downcrossings and upcrossings separately, gives for almost every $`y\in(0,q_m/2)`$

```math
N\Lambda=\int_0^\infty p\,e^{-H(y,p)/\epsilon}\big[\pi(y,p)-\pi(y,-p)\big]dp .\tag{7.2}
```

**7.3 The limit of the flux.** For each $`\epsilon`$ choose $`y=y_\epsilon\in(0,\epsilon)`$ such that (7.2) holds. Then $`0\le(E_b-U(y_\epsilon))/\epsilon\le C\epsilon`$. With $`p\,dp=\epsilon\,dx`$ and $`p_\epsilon(x)=\sqrt{2(E_b-U(y_\epsilon)+\epsilon x)}`$,

```math
N\Lambda=\epsilon e^{-E_b/\epsilon}\int_{x\gt -(E_b-U(y_\epsilon))/\epsilon}e^{-x}\big[\pi(y_\epsilon,p_\epsilon(x))-\pi(y_\epsilon,-p_\epsilon(x))\big]dx .\tag{7.3}
```

The integrand is bounded by $`e^{-x}`$ and lives on $`x\ge-C\epsilon`$.

**Lemma 13.** Let $`x\gt 0`$ and let $`N_+`$ be as in Section 4 for the walk started at $`x`$. Then $`\pi(y_\epsilon,p_\epsilon(x))\to P_x(N_+\text{ is even})`$ and $`\pi(y_\epsilon,-p_\epsilon(x))\to P_x(N_+\text{ is odd})`$.

*Proof.* We repeat the proof of Proposition 10 with $`s_0=0`$, that is $`s_n=2n\delta`$ and $`S_n=x+Y(s_n)`$, $`S_0=x\gt 0`$. On $`\mathcal E\cap\mathcal G_\epsilon`$ the path starts inside the 0-th stay. Lemma 9 holds with $`\mathcal J=[q_-+r,-r]`$ and its mirror image, with the left turn and its mirror image, and without a level $`y`$. Here $`|x(Z_t)|\le K+1`$ keeps the path in a bounded set. In the 0-th stay $`x(Z_t)\ge\kappa`$, so by (M3) the path leaves to the right if $`p\gt 0`$ at the start, and to the left if $`p\lt 0`$. After that it makes loops in the right or in the left well. Both wells have the same action $`I`$. So the $`n`$-th stay, $`1\le n\le\bar N`$, begins at a clock value within $`b/2`$ of $`s_n`$. In stay $`n`$ the path changes the side if $`S_n\gt 0`$ and keeps the side if $`S_n\lt 0`$. So after stay $`\bar N`$ the path is on the side where it was after stay 0 if and only if $`\#\{1\le n\le\bar N:S_n\gt 0\}`$ is even. It has visited neither $`B_+`$ nor $`B_-`$, and $`|x(Z)-S_{\bar N}|\le2\kappa`$. If $`S_{\bar N}\le-L-2`$, then by 7.1 (d) the path visits the ball in the well where it is before the other ball, up to a probability $`Ce^{-L/2}+\rho(\epsilon)`$. Let $`\epsilon\to0`$, then $`P(\mathcal E^c)\to0`$, then $`\bar N\to\infty`$, then $`L\to\infty`$. Here $`P(S_{\bar N}\le-L-2)\to1`$, and $`\#\{1\le n\le\bar N:S_n\gt 0\}=N_+`$ with probability tending to 1. $`\square`$

By (7.3), dominated convergence, Lemma 13 and Lemma 11 with $`\varsigma=-1`$,

```math
N\Lambda=\epsilon e^{-E_b/\epsilon}\Big(\int_0^\infty e^{-x}E_x[(-1)^{N_+}]dx+o(1)\Big)=\epsilon e^{-E_b/\epsilon}\Big(\frac{A(\delta)^2}{A(2\delta)}+o(1)\Big).
```

By Laplace's method $`N=(1+o(1))\frac{4\pi\epsilon}{\omega_0}e^{-U_m/\epsilon}`$. So (7.1) gives $`\int w_+d\nu=\frac{N}{2N\Lambda}=(1+o(1))\frac{2\pi}{\omega_0}\frac{A(2\delta)}{A(\delta)^2}e^{\Delta U/\epsilon}`$. By 7.1 (e), $`w_+(-q_m,0)`$ has the same asymptotics.

**7.4 The target of fixed size.** For small $`\epsilon`$, $`B_+\subset\beta`$, so $`\sigma_\beta\le\sigma_{B_+}`$. By the strong Markov property

```math
0\le w_+(-q_m,0)-E_{(-q_m,0)}[\sigma_\beta]\le\sup_{\beta}w_+\le\sup_{z\in\beta}E_z[\sigma_{B_+}\wedge\sigma_{B_-}]+\sup_{z\in\beta}(1-\pi(z))\,\sup_{O_-}w_+ .
```

On $`\beta`$ we have $`q\gt 0`$ and $`H\le E_b-c`$. So by 7.1 (b) and (d) the right side is at most $`C/(\gamma\epsilon)+o(1)\sup_{O_-}w_+`$. By 7.1 (e), $`\sup_{O_-}w_+=(1+o(1))w_+(-q_m,0)`$. So $`E_{(-q_m,0)}[\sigma_\beta]=(1+o(1))w_+(-q_m,0)`$. $`\square`$

## 8. The error terms, and what is not quantified

The proofs name every error and show that it vanishes. In units of $`k_BT`$ the main ones are as follows.

- *Thermal gain.* The term $`\gamma t`$ in (3.1) is at most $`G\epsilon^{1/4}`$ up to the time horizon $`\epsilon^{-3/4}`$.
- *Noise event.* $`P(\mathcal G_\epsilon^c)\le CG\epsilon^{1/4}`$.
- *Saddle.* One stay in $`\{|q-q_b|\le r\}`$ has $`\int p^2dt\le3C_*r^2`$ by (3.2), so it moves the clock by at most $`6GC_*r^2`$. A left turn moves it by at most $`C_*Gr^{3/2}`$.
- *Return from depth.* At most $`Ce^{x/2}+\rho(\epsilon)`$ with $`\rho(\epsilon)=C\epsilon^{-1}e^{-\Delta U/(4\epsilon)}`$, by (2.8).
- *Tails of the flux integral.* The part $`x\le-L`$ with $`L\ge L_0`$ is at most $`Ce^{-L}`$ by Lemma 4, and the part $`x\ge L`$ is at most $`e^{-L}`$.
- *Starting point.* At most $`o(1)\sup_Ow+C/(\gamma\epsilon)`$, by (2.9). The coupling has relative entropy at most $`C\bar R^2(2\epsilon^{1/3}+\gamma^2\epsilon^{-1/3})`$.

**The final convergence is qualitative.** The auxiliary parameters $`K,\kappa,b,r,\bar N,L,\bar R`$ are sent to their limits after $`\epsilon\to0`$, and we did not optimise them jointly with $`\epsilon`$. So the theorems state limits without a rate, and we give no explicit bound for the total relative error as a function of $`\epsilon`$.

## 9. What is new and what is not

The formula of Theorem A is due to Mel'nikov and Meshkov (1986) and is not new. Here it is proved as a limit theorem. The closest rigorous result that we know is Lee, Ramil and Seo, arXiv:2503.12610, Theorem 2.6. It treats a fixed friction coefficient, which corresponds to $`\delta=\infty`$. Proposition 2 is of the type of the Hill relation, which Lelièvre, Ramil and Reygner prove for Langevin dynamics (arXiv:2206.13264, Theorem 2.12). Propositions 2.8 and 2.9 of Lee, Ramil and Seo contain a related identity, with a capacity in the place of the explicit flux integral $`J_y`$. The type of the identity is not new. The factorisation in Lemma 11 is the classical Wiener-Hopf method.

The hypotheses used are exactly those of the question. Not treated are potentials with a degenerate saddle or minimum, more than one degree of freedom, a friction with $`\gamma/\epsilon\to\infty`$ and $`\gamma\to0`$, and rates of convergence.
