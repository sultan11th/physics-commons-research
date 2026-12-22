# Two-sided bounds for the ring KPZ height at every coupling and every time

## 0. Setting and statements

**Equation.** On the ring $\mathbb T=[0,1)$, $\partial_t h=\frac12 h''-\lambda (h')^2+\xi$ with $\lambda>0$. The solution is the Itô Cole-Hopf solution
$$h=-\frac1{2\lambda}\log Z,\qquad dZ=\tfrac12 Z''dt-2\lambda Z\,dW .$$
Here $W$ is the space-time white noise with $\dot W=\xi$. It is standard that $Z$ is continuous and strictly positive for $t>0$. The equation without renormalisation fixes $h$ only up to a constant times $t$. We remove this freedom by the centring
$$m=\lambda+\lambda^3/3 ,$$
which is the mean stationary speed in the Itô convention (Lemma 5). In another convention replace $m$ by the stationary speed of that convention.

**Notation.** $a_k=2\pi^2k^2$, $w_k(v)=\sqrt{a_k^2+2a_kv}$ for $v\ge-\pi^2$, and
$$G(v)=\sum_{k\ge1}\bigl(a_k+v-w_k(v)\bigr)=\sum_{k\ge1}\frac{v^2}{a_k+v+w_k(v)} .$$
The second form shows convergence, since $a_k+v\ge a_k/2>0$ when $v\ge-\pi^2$. Write $\bar h_t=\int_0^1h(x,t)dx$. *Stationary data* means $h(x,0)=b(x)$, a standard Brownian bridge with $b(0)=0$, independent of $W$. *Flat data* means $h(x,0)=0$. Finally
$$\rho(s)=1-|s|\sqrt{\pi/8}\;e^{s^2/8}\,\mathrm{erfc}\bigl(|s|/\sqrt8\bigr).$$

**Theorem.** Let $\lambda>0$, $t>0$, $x\in\mathbb T$, and let $s$ be real with $2\lambda s\ge-\pi^2$.

1. *Spatial mean, stationary data.* $\;e^{s^2t/2}\le E\,e^{s(\bar h_t-\bar h_0-mt)}\le \exp\bigl(\tfrac{s^2t}2+t\,G(2\lambda s)\bigr)$.
2. *Height at a point, stationary data.* $\;e^{s^2t/2}\le E\,e^{s(h(x,t)-mt)}\le\exp\bigl(\tfrac{s^2t}2+\tfrac{s^2}6+t\,G(2\lambda s)\bigr)$.
3. *Height at a point, flat data.* Put $\delta_t=E\,h(x,t)-mt$. Then $0\le\delta_t\le\sqrt{\pi/8}$. For $s<0$ the upper bound of item 2 holds, with the lower bound $e^{s^2t/2-|s|\sqrt{\pi/8}}$. For $s>0$ the lower bound of item 2 holds, with the upper bound of item 2 divided by $\rho(s)$.
4. *Explicit consequences.* $G(v)\le v^2/24$ and $G(v)\le\frac{2}{3\pi}v^{3/2}$ for $v\ge0$. $G(v)\le v^2/6$ for $-\pi^2\le v\le0$. For stationary data
 $$t\le\mathrm{Var}(\bar h_t-\bar h_0)\le(1+\tfrac{\lambda^2}3)t,\qquad t\le\mathrm{Var}\,h(x,t)\le(1+\tfrac{\lambda^2}3)t+\tfrac13 .$$
 With $\sigma_+=(1+\frac{\lambda^2}3)t+\frac13$ and $\sigma_-=(1+\frac{4\lambda^2}3)t+\frac13$,
 $$P(h(x,t)-mt\ge y)\le e^{-y^2/(2\sigma_+)}\ (y\ge0),\qquad P(h(x,t)-mt\le-y)\le e^{-y^2/(2\sigma_-)}\ \bigl(0\le y\le\tfrac{\pi^2\sigma_-}{2\lambda}\bigr).$$
5. *Sharpness.* Fix $v>-\pi^2$ and $t>0$, and take stationary data. As $\lambda\to0$ with $s=v/(2\lambda)$,
 $$e^{-s^2t/2}\,E\,e^{s(\bar h_t-\bar h_0-mt)}\longrightarrow \Pi_t(v)=\prod_{k\ge1}\frac{e^{(a_k+v)t}}{\cosh(w_kt)+\frac{a_k+v}{w_k}\sinh(w_kt)},\qquad \frac1t\log\Pi_t(v)\xrightarrow[t\to\infty]{}G(v).$$
 So $G$ in item 1 cannot be replaced by a function of $v=2\lambda s$ that is smaller at any point of $(-\pi^2,\infty)$.

**Relation to the known limit.** The function $F_{EW}(v)=\frac12\sum_{k\ge1}\frac{B_{2k-2}}{k!(k-1)!}v^k$ of arXiv:2401.15016, eq. (14), equals $\frac v2+G(v)$ (Lemma 6 for $|v|<\pi^2$). That source centres the height so that the first stationary cumulant is $\lambda$. If its stationary cumulant function $F_\lambda(s)=\lim_t\frac1t\log E\,e^{sh}$ exists, item 2 says
$$\lambda s+\frac{s^2}2\;\le\;F_\lambda(s)\;\le\;\frac{s^2}2+F_{EW}(2\lambda s)\qquad\text{for every }\lambda>0,\ s\ge-\pi^2/(2\lambda).$$
In the source, $F_\lambda(s)-s^2/2$ is only stated to approach $F_{EW}(2\lambda s)$ as $\lambda\to0$ at fixed $\lambda s$.

## 1. Published inputs

**(A)** Gubinelli and Perkowski, arXiv:1508.07764, Theorem 2.13, Appendix A and Proposition 3.15. The stationary periodic Burgers equation has a unique energy solution, given by the slope of the Cole-Hopf solution. For every controlled process the time integral of the Wick square exists as a limit over smooth cut-offs, with moment bounds that are uniform over controlled processes.

**(B)** Gubinelli and Jara, arXiv:1208.6551, Lemma 7 and Theorem 1 (case $\theta=1$). The stationary Galerkin approximations are tight, and every limit point is a controlled solution, that is, an energy solution in the sense of (A). The estimates there rest on their Lemma 2, where the forward and backward Itô formulas are added and the drift cancels exactly. So the constants do not depend on the coupling. Because the uniformity in $\lambda$ and in the cut-off matters here, Lemma 4a below proves the needed estimate directly with an explicit constant. From (B) we then use only the soft part, the identification of the limit points.

Everything else is proved below.

## 2. The Galerkin system

Let $e_{k,c}=\sqrt2\cos2\pi kx$ and $e_{k,s}=\sqrt2\sin2\pi kx$. For $N\ge1$ let $u=\sum_{k\le N}(p_ke_{k,c}+q_ke_{k,s})$ and let $\Pi_N$ be the projection on these modes. Consider
$$du=\tfrac12u''dt+b(u)dt+\partial_x\Pi_NdW,\qquad b(u)=-\lambda\Pi_N\partial_x(u^2).$$
Let $\mu$ be the standard Gaussian measure on $\mathbb R^{2N}$. The generator is $L=L_S+L_A$, where $L_S=\sum_ka_k(\partial_{p_k}^2+\partial_{q_k}^2-p_k\partial_{p_k}-q_k\partial_{q_k})$ and $L_A=b\cdot\nabla$. (The noise in mode $k$ has variance $(2\pi k)^2=2a_k$ per unit time in each real coordinate.)

**Lemma 1.** $b(u)\cdot u=0$ and $\mathrm{div}\,b=0$. Hence $\int f\,L_Af\,d\mu=0$ for every $f\in C^1$ of the closed ball $\{|u|\le R\}$ that vanishes on its boundary (integral over the ball).

*Proof.* $b\cdot u=-\lambda\int u\,\partial_x(u^2)dx=-\frac{2\lambda}3\int\partial_x(u^3)dx=0$. For a unit mode $e$, the derivative of $-\lambda\int e\,\partial_x(u^2)dx$ in the direction $e$ is $-2\lambda\int e\,\partial_x(ue)dx=2\lambda\int e'e\,u\,dx=\lambda\int(e^2)'u\,dx$. Since $e_{k,c}^2+e_{k,s}^2=2$ is constant, the sum over the two modes of each $k$ is zero. Now $\int f\,b\cdot\nabla f\,d\mu=\frac12\int b\cdot\nabla(f^2)d\mu$. Integrate by parts over the ball. The boundary term vanishes, and $\mathrm{div}(b\,e^{-|u|^2/2})=(\mathrm{div}\,b-b\cdot u)e^{-|u|^2/2}=0$. $\square$

The solution does not explode: by Lemma 1 and Itô's formula, $d|u|^2=(-2\sum_ka_k(p_k^2+q_k^2)+4\sum_ka_k)dt+dM$, so $E|u_{t\wedge\tau}|^2\le|u_0|^2+4t\sum_{k\le N}a_k$ for the exit time $\tau$ from any ball. The measure $\mu$ is invariant, since $L_S^*1=0$ and $L_A^*1=0$ in $L^2(\mu)$ by Lemma 1 (this is also in (B)).

**Lemma 2 (form bound).** Let $v_k$ be real with $v_k\ge-a_k/2$ and $W(u)=-\sum_{k\le N}\frac{v_k}2(p_k^2+q_k^2-2)$. For $f\in C^1$ of a closed ball, vanishing on its boundary,
$$-\int\sum_ka_k\bigl((\partial_{p_k}f)^2+(\partial_{q_k}f)^2\bigr)d\mu+\int Wf^2d\mu\le\Lambda\int f^2d\mu,\qquad\Lambda=\sum_{k\le N}\Bigl(a_k+v_k-\sqrt{a_k^2+2a_kv_k}\Bigr).$$

*Proof.* Put $r_k=\sqrt{1+2v_k/a_k}\ge0$, $\kappa_k=(r_k-1)/2$ and $\psi=\exp(-\sum_k\kappa_k(p_k^2+q_k^2)/2)>0$. For one coordinate, $(\partial_p^2-p\partial_p)e^{-\kappa p^2/2}=((\kappa^2+\kappa)p^2-\kappa)e^{-\kappa p^2/2}$. Since $\kappa_k^2+\kappa_k=(r_k^2-1)/4=v_k/(2a_k)$, the terms in $p^2$ cancel and
$$(L_S+W)\psi=\sum_k(v_k-2a_k\kappa_k)\,\psi=\sum_k(a_k+v_k-a_kr_k)\,\psi=\Lambda\psi .$$
Write $f=g\psi$ with $g\in C^1$ vanishing on the boundary. With $D(\cdot)$ the weighted squared gradient, $D(g\psi)=\psi^2D(g)+D(\psi,g^2\psi)$, where $D(\cdot,\cdot)$ is the bilinear form. Integration by parts gives $\int D(\psi,g^2\psi)d\mu=-\int g^2\psi L_S\psi\,d\mu$. So the left side equals $\int g^2\psi(L_S+W)\psi\,d\mu-\int\psi^2D(g)d\mu\le\Lambda\int f^2d\mu$. $\square$

**Proposition 3.** With $W,\Lambda$ as in Lemma 2, for all measurable $\varphi_0,\varphi_1\ge0$ on $\mathbb R^{2N}$ and all $t\ge0$, for the stationary Galerkin process,
$$E\Bigl[\varphi_0(u_0)\,e^{\int_0^tW(u_r)dr}\,\varphi_1(u_t)\Bigr]\le e^{\Lambda t}\,\|\varphi_0\|_{L^2(\mu)}\|\varphi_1\|_{L^2(\mu)} .$$

*Proof.* Let $\tau_R$ be the exit time from the ball $|u|<R$. First take $\varphi_1\in C_c^\infty$ of that ball. The function $f(r,u)=E_u[e^{\int_0^rW}\varphi_1(u_r)1_{\tau_R>r}]$ is the classical solution of $\partial_rf=(L+W)f$ in the ball with zero boundary values and initial value $\varphi_1$. The coefficients are polynomials, $L$ is uniformly elliptic on the ball, and the data are compatible, so $f$ is smooth up to the boundary. By Lemmas 1 and 2,
$$\frac{d}{dr}\int f^2d\mu=2\int f(L_S+L_A+W)f\,d\mu\le2\Lambda\int f^2d\mu ,$$
so $\|f(t,\cdot)\|_{L^2(\mu)}\le e^{\Lambda t}\|\varphi_1\|_{L^2(\mu)}$. Cauchy-Schwarz with $\varphi_0$ gives the claim with the extra factor $1_{\tau_R>t}$. By density in $L^2$ and Fatou's lemma it extends to all $\varphi_1\ge0$ in $L^2(\mu)$ supported in the ball (approximate $\varphi_1$ in $L^2(\mu)$ by nonnegative $C_c^\infty$ functions that also converge $\mu$-almost everywhere, and note that $u_t$ has law $\mu$). Let $R\to\infty$ with $\varphi_11_{|u|<R}$. Monotone convergence applies because $\tau_R\to\infty$. $\square$

This is Wu's bound for non-reversible Feynman-Kac semigroups (quoted in arXiv:math/0603021, introduction, for bounded potentials). The proof is included because $W$ is unbounded.

## 3. Removing the cut-off

For the Galerkin process $u^N$ and $M\le N$ put $V^{N,M}_t=\int_0^t\sum_{k\le M}(p_k^2+q_k^2-2)dr$ and $V^N_t=V^{N,N}_t$. Let $\varepsilon_M=\sum_{k>M}1/a_k\le\frac1{2\pi^2M}$.

**Lemma 4.** Let $|c_k|\le1$ with $c_k=0$ for $k\le M$, and $D=\int_0^t\sum_{k\le N}c_k(p_k^2+q_k^2-2)dr$ for $u^N$. Then $E\,D^2\le2(e^{8t\varepsilon_M}-1)$, uniformly in $N$ and $\lambda$.

*Proof.* Use Proposition 3 with $\varphi_0=\varphi_1=1$ and $v_k=\mp2c_k$. The condition $|v_k|\le a_k/2$ holds since $a_k\ge2\pi^2>4$. Each term of $\Lambda$ is $v_k^2/(a_k+v_k+w_k)\le v_k^2/(a_k/2)\le8/a_k$. So $E\,e^{\pm D}\le e^{8t\varepsilon_M}$. Finally $D^2\le e^D+e^{-D}-2$. $\square$

**Lemma 4a (uniform estimate for the nonlinearity).** Let $e$ be one of the unit modes, of frequency $l\ge1$, and let $D_{s,t}=\int_s^t\int_0^1(u^N_r)^2e\,dx\,dr$ for the stationary Galerkin process at coupling $\lambda$. Then
$$E\,D_{s,t}^2\le\tfrac{32}3(t-s),\qquad E\,D_{s,t}^4\le C(t-s)^2,$$
with a numerical constant $C$. If only the products of modes in which at least one frequency exceeds $M$ are kept in $(u^N)^2$, then $E\,D_{s,t}^2\le128\,\varepsilon_M(t-s)$. All bounds are uniform in $\lambda\ge0$, $N$ and $l$.

*Proof.* Write $x_i$ for the coordinates of $u^N$, $k_i$ for their frequencies and $a_i=a_{k_i}$. The integrand is $q=\sum_{ij}C_{ij}x_ix_j$ with $C_{ij}=\int e_ie_je\,dx$ symmetric, $|C_{ij}|\le\sqrt2$, and $C_{ij}=0$ unless $|k_i-k_j|=l$ or $k_i+k_j=l$. The diagonal blocks give $\int(e_{k,c}^2+e_{k,s}^2)e\,dx=0$, so $\int q\,d\mu=0$. Put $H=\sum_{ij}\frac{C_{ij}}{a_i+a_j}x_ix_j$. Since $L_S(x_ix_j)=-(a_i+a_j)x_ix_j+2a_i\delta_{ij}$ and $\sum_iC_{ii}=0$, we get $L_SH=-q$. The process has generator $L_S+L_A$. The time-reversed stationary process has generator $L_S-L_A$, the adjoint in $L^2(\mu)$ by Lemma 1. Add the Itô formulas for $H$ along the process on $[s,t]$ and along its reversal. The boundary terms cancel and so do the terms $\pm L_AH$. This leaves $D_{s,t}=\frac12(\mathcal M+\hat{\mathcal M})$, where $\mathcal M$ and $\hat{\mathcal M}$ are values at the final time of martingales with bracket $\int2\sum_ia_i(\partial_iH)^2dr$. All moments are finite because $H$ is a polynomial and the process is Gaussian at each time. Now
$$\int\sum_ia_i(\partial_iH)^2d\mu=4\sum_{ij}\frac{a_iC_{ij}^2}{(a_i+a_j)^2}=\sum_{ij}\frac{2C_{ij}^2}{a_i+a_j}=:\tau ,$$
so $E\,D_{s,t}^2\le2\tau(t-s)$. For a given larger frequency $k$ there are at most $16$ pairs $(i,j)$ with $C_{ij}\ne0$ (two orders, two types for each index, at most two partner frequencies). Each contributes at most $4/a_k$. So $\tau\le64\sum_k1/a_k=\frac{16}3$, and $\tau\le64\varepsilon_M$ if only pairs with larger frequency above $M$ are kept. For the fourth moment use the Burkholder-Davis-Gundy inequality, the Cauchy-Schwarz inequality in time, and $\int Q^2d\mu\le3(\int Q\,d\mu)^2$ for a nonnegative quadratic form $Q$. $\square$

By Lemma 4a, each Fourier coefficient of the drift $\int_0^\cdot b(u^N)dr$, which is $\lambda\int_0^\cdot\int(u^N)^2e'dx\,dr$, satisfies the Kolmogorov criterion with a constant $C\lambda^4(2\pi l)^4$, uniformly in $N$. This gives tightness in a space of distributions of negative order for every fixed $\lambda$. The last bound of Lemma 4a shows that replacing the cut-off $N$ by $M$ in the drift costs an amount that vanishes as $M\to\infty$, uniformly in $N$. These are the two estimates used in the proof of Theorem 1 of (B).

**Convergence.** Let $u$ be the stationary energy solution. By (B), every subsequence of $u^N$ has a further subsequence that converges in law, in the space of continuous distribution-valued paths, to an energy solution. By (A) its law is unique. So $u^N\to u$ in law. For fixed $M$, $V^{N,M}_t$ is a continuous functional of finitely many modes, so it converges in law to the same functional $V^{(M)}_t$ of $u$, jointly with any finite set of modes at times $0$ and $t$. Lemma 4 and Fatou's lemma carry the bound of Lemma 4 over to $u$ for finitely many nonzero $c_k$. Therefore $V^{(M)}_t$ is Cauchy in $L^2$. Call the limit $V_t$. A smooth cut-off $\hat\rho(k/M)$ as in (A), with $\hat\rho$ even, $0\le\hat\rho\le1$, compactly supported and equal to one near zero, replaces $1_{k\le M}$ by $\hat\rho(k/M)^2$. The difference has $|c_k|\le1$ and $c_k=0$ for $k\le cM$, so it tends to zero in $L^2$. So $V_t$ is the Wick square integral of (A), up to the constant fixed in Lemma 5. Lemma 4 with $c_k=1_{M<k\le N}$ bounds $V^N_t-V^{N,M}_t$ in $L^2$ uniformly in $N$. Hence $V^N_t\to V_t$ in law, jointly with any finite set of modes at times $0$ and $t$. Also $E\,V_t=0$, since $E\,V^{(M)}_t=0$ and the convergence is in $L^2$.

**Lemma 5 (zero mode).** For the Itô Cole-Hopf solution with stationary data, almost surely
$$\bar h_t=\bar h_0+B_t-\lambda V_t+mt,\qquad B_t=W_t(1),\quad m=\lambda+\lambda^3/3,$$
and the Brownian motion $B$ is independent of the slope process $u=\partial_xh$ and of the initial data. In particular $B$ is independent of $V$.

*Proof.* Put $\ell=-2\lambda$ and $\hat Z_r=Z_{2r}$. Then $d\hat Z=\hat Z''dr+\sqrt2\,\ell\hat Z\,d\hat W$ with $\hat W_r=W_{2r}/\sqrt2$, which is the equation in (A). In Appendix A of 1508.07764 the function $\phi=e^{\ell g}$, where $g$ is the mean-zero primitive of $u$, satisfies
$$d\phi=\phi''dr+\sqrt2\,\ell\phi\,d\hat W+\ell^2K\phi\,dr+\ell^2\phi\,dQ-\sqrt2\,\ell\phi\,d\hat W(1)-2\ell^2\phi\,dr,$$
with $K=\ell^2/12$ (Lemma A.2) and $Q_r=-\mathcal N_r+r$ (Lemma A.3). Here $\mathcal N$ is the limit of $\int_0^r(\int(u^L)^2dx-\|\bar\rho^L\|^2)dr'$ over smooth cut-offs. Look for $\hat Z=e^X\phi$ with $dX=\sqrt2\,\ell\,d\hat W(1)+\alpha\,dr-\ell^2dQ$. The bracket of $X$ contributes $\ell^2$. The cross bracket is zero, because the noise in $\phi$ is $\sqrt2\ell(d\hat W(x)-d\hat W(1))$, which is orthogonal to $\hat W(1)$. So $\hat Z$ solves the heat equation exactly when $\ell^2K-2\ell^2+\alpha+\ell^2=0$, that is $\alpha=\ell^2-\ell^4/12$. This gives $X_r=\sqrt2\,\ell\hat W_r(1)+\ell^2\mathcal N_r-\frac{\ell^4}{12}r$. The constant $\|\bar\rho^L\|^2$ contains the mode $k=0$, which contributes $1$ and is absent from $u$. So $\mathcal N_r=\frac12V_{2r}-r$, where the factor $\frac12$ is the change of time. (The norm is the one of $L^2(\mathbb T)$. It enters through $\|\bar\rho^L_x-1\|^2_{L^2(\mathbb T)}=\|\bar\rho^L\|^2_{L^2(\mathbb T)}-1$ in the Itô correction of $\phi^L$, and by Parseval it equals $\sum_{k\in\mathbb Z}|\hat\rho(k/L)|^2$ exactly. The definition of $Q^L$ in Appendix A carries the subscript $L^2(\mathbb R)$. If $\bar\rho^L$ is replaced there by the unperiodised $\rho^L$, whose norm is taken over $\mathbb R$, the two values differ by $\sum_{j\ne0}(\rho^L*\rho^L)(j)$ by Poisson summation. This tends to zero faster than any power of $L$, because $\rho$ is a Schwartz function. So $m$ is the same.) Uniqueness for the linear equation identifies $\hat Z$ up to the initial constant. Divide by $\ell$ and put $r=t/2$:
$$\bar h_t-\bar h_0=X_{t/2}/\ell=W_t(1)-\lambda V_t+\lambda t+\tfrac{8\lambda^3}{12}\cdot\tfrac t2=B_t-\lambda V_t+\bigl(\lambda+\tfrac{\lambda^3}3\bigr)t .$$
(A) is stated for a solution on some probability space. The identity is a relation between measurable functionals of the initial data and the noise, whose joint law is fixed, so it holds on every space. For independence, $Z_t=e^{-2\lambda B_t-2\lambda^2t}Z^\circ_t$, where $Z^\circ$ solves the same equation driven by $W-B$, the noise without its spatial mean (Itô product rule, with independent driving noises). The slope $u=-\frac1{2\lambda}\partial_x\log Z^\circ$ is a functional of the initial data and of $W-B$, which are independent of $B$. $\square$

*Remark.* Only the value of the constant $m$ uses the constants of Appendix A. If one defines $m$ as the stationary speed, all bounds are unchanged. Section 8 tests the value of $m$ against exact moments, and independent Monte Carlo values of the speed are in `runs/`.

## 4. Proof of items 1 and 2

Let $g_t=h(\cdot,t)-\bar h_t$, the mean-zero primitive of $u_t$. At each time it is Gaussian with
$$\mathrm{Var}\,g_t(x)=\sum_{k\ne0}\frac1{4\pi^2k^2}=\frac1{12}.$$
Since $b(0)=0$, $\bar h_0=-g_0(0)$. By Lemma 5,
$$E\,e^{s(\bar h_t-\bar h_0-mt)}=e^{s^2t/2}E\,e^{-\lambda sV_t},\qquad E\,e^{s(h(x,t)-mt)}=e^{s^2t/2}E\,e^{-sg_0(0)-\lambda sV_t+sg_t(x)} .$$

*Lower bounds.* The exponents $-\lambda sV_t$ and $-sg_0(0)-\lambda sV_t+sg_t(x)$ have mean zero. Jensen's inequality gives $1$ as a lower bound of both expectations.

*Upper bounds.* Put $v=2\lambda s\ge-\pi^2$, so $-\lambda sV^N_t=\int_0^tW(u^N_r)dr$ with all $v_k=v$. The condition $v\ge-a_k/2$ holds for all $k$. Let $g^K$ be the part of $g$ in the modes $k\le K$. For $N\ge K$, Proposition 3 with $\varphi_0=e^{-sg_0^K(0)}$ and $\varphi_1=e^{sg_t^K(x)}$ gives
$$E\,e^{-sg^K_0(0)-\lambda sV^N_t+sg^K_t(x)}\le e^{tG(v)}\bigl(E\,e^{-2sg_0^K(0)}\bigr)^{1/2}\bigl(E\,e^{2sg_t^K(x)}\bigr)^{1/2}\le e^{tG(v)+s^2/12+s^2/12},$$
since every term of $G$ is nonnegative and each variance is at most $1/12$. Let $N\to\infty$ with the joint convergence in law of Section 3 and Fatou's lemma, then $K\to\infty$ along a subsequence with $g^K\to g$ almost surely and Fatou's lemma again. This is item 2. Taking $\varphi_0=\varphi_1=1$ gives item 1. $\square$

## 5. Proof of item 3

Let $\mathcal K(x,y)\ge0$ be the propagator of the linear equation from time $0$ to $t$. It depends only on $W$. Let $h^f$ and $h^b$ be the solutions with flat and stationary data and the same noise. Then
$$e^{-2\lambda h^f}=\int\mathcal K(x,y)dy,\qquad e^{-2\lambda h^b}=\int\mathcal K(x,y)e^{-2\lambda b(y)}dy .$$
Let $\langle b\rangle$ be the average of $b$ with weight $\mathcal K(x,y)/\int\mathcal K(x,y')dy'$. Bounding $b$ by its extrema, and Jensen's inequality for the exponential, give
$$h^f+\min b\le h^b\le h^f+\max b,\qquad h^b\le h^f+\langle b\rangle. \tag{1}$$
The bridge $b$ is independent of $W$ and $E\,b(y)=0$. So $E[\langle b\rangle\,|\,W]=0$. The variables $\max b$ and $-\min b$ both have the law of $M$ with $P(M>r)=e^{-2r^2}$ (reflection principle). Hence $E\,M=\sqrt{\pi/8}$, and by parts $E\,e^{-|s|M}=1-|s|\int_0^\infty e^{-|s|r-2r^2}dr=\rho(s)$.

*Mean.* $E\,h^b=mt$ by Section 4. Taking means in (1) gives $mt\le E\,h^f$ and $mt\ge E\,h^f-\sqrt{\pi/8}$, which is $0\le\delta_t\le\sqrt{\pi/8}$. (By (1), $h^f$ is integrable.)

*Lower bounds.* By the factorisation in Lemma 5, which holds for any initial data, $h^f=B_t+h^{f,\circ}$ with $h^{f,\circ}$ independent of $B_t$ and of the same mean. Jensen's inequality gives $E\,e^{s(h^f-mt)}\ge e^{s^2t/2+s\delta_t}$. This is at least $e^{s^2t/2}$ for $s>0$, and at least $e^{s^2t/2-|s|\sqrt{\pi/8}}$ for $s<0$.

*Upper bound, $s<0$.* By (1), $e^{sh^b}\ge e^{sh^f}e^{s\langle b\rangle}$. Condition on $W$ and use Jensen's inequality with $E[\langle b\rangle|W]=0$. This gives $E\,e^{sh^b}\ge E\,e^{sh^f}$, and item 2 applies.

*Upper bound, $s>0$.* By (1), $e^{sh^b}\ge e^{sh^f}e^{s\min b}$. By independence $E\,e^{sh^b}\ge\rho(s)E\,e^{sh^f}$, and item 2 applies. $\square$

*Remark.* For a bounded initial profile $f$ the same argument gives $h^f_{\rm flat}+\min f\le h\le h^f_{\rm flat}+\max f$, so item 3 extends with the extra factors $e^{s\max f}$ or $e^{s\min f}$.

## 6. Proof of item 4

**Lemma 6.** (i) $G(v)\le v^2/24$ and $G(v)\le\frac2{3\pi}v^{3/2}$ for $v\ge0$. (ii) $G(v)\le v^2/6$ for $-\pi^2\le v\le0$. (iii) For $|v|<\pi^2$, $\frac v2+G(v)=F_{EW}(v)$. (iv) Each term $\frac{v^2}{a_k+v+w_k}$ lies between $\frac{v^2}{2a_k+2|v|}$ and $\frac{v^2}{2a_k}(1+\frac{2|v|}{a_k})$ for $k\ge2$ and $-\pi^2\le v\le 0$, and also for $v\ge0$ and $k\ge1$.

*Proof.* (i) For $v\ge0$ we have $w_k\ge a_k$, so each term is at most $v^2/(2a_k)$, and $\sum_k\frac1{2a_k}=\frac1{4\pi^2}\zeta(2)=\frac1{24}$. Also the term is a decreasing function of $k$, because $a+v+\sqrt{a^2+2av}$ increases with $a$. So the sum is at most $\int_0^\infty$ of the term in $k$. Put $a=2\pi^2k^2=vz^2$, so $dk=\frac{\sqrt v}{\pi\sqrt2}dz$. The integral is $\frac{v^{3/2}}{\pi\sqrt2}\int_0^\infty(z^2+1-z\sqrt{z^2+2})dz$. The primitive is $\frac{z^3}3+z-\frac13(z^2+2)^{3/2}$, which tends to $0$ at infinity and equals $-\frac{2\sqrt2}3$ at $0$. This gives $\frac{2}{3\pi}v^{3/2}$.
(ii) Here $a_k+v\ge a_k/2$ and $w_k\ge0$, so each term is at most $2v^2/a_k$, and $\sum_k1/a_k=\frac1{12}$.
(iii) For $|v|<\pi^2$ expand $\sqrt{1+2v/a_k}$, whose series converges absolutely because $2|v|/a_k<1$. The terms of order $0$ and $1$ cancel. So $G(v)=-\sum_{j\ge2}\binom{1/2}j2^jv^j\sum_ka_k^{1-j}$ with $\sum_ka_k^{1-j}=\zeta(2j-2)/(2\pi^2)^{j-1}$. Use $\zeta(2j-2)=(-1)^j\frac{B_{2j-2}(2\pi)^{2j-2}}{2(2j-2)!}$ and $\binom{1/2}j=(-1)^{j-1}\frac{(2j-2)!}{2^{2j-1}j!(j-1)!}$. The coefficient of $v^j$ is $\frac{(2j-2)!}{2^{2j-1}j!(j-1)!}\cdot2^j\cdot\frac{2^{2j-2}\pi^{2j-2}B_{2j-2}}{2(2j-2)!\,2^{j-1}\pi^{2j-2}}=\frac{B_{2j-2}}{2\,j!(j-1)!}$. The term $j=1$ of $F_{EW}$ is $\frac v2$.
(iv) By the arithmetic-geometric mean, $w_k=\sqrt{a_k(a_k+2v)}\le a_k+v$. So the denominator is at most $2(a_k+v)\le2a_k+2|v|$. If $v\ge0$ the denominator is at least $2a_k$. If $v\le0$ and $k\ge2$, put $q=|v|/a_k\le\frac18$. The denominator is $a_k(1-q+\sqrt{1-2q})$. We have $\sqrt{1-2q}\ge1-q-q^2$, because $(1-q-q^2)^2=1-2q-q^2+2q^3+q^4\le1-2q$ for $0\le q\le\frac14$. So the denominator is at least $a_k(2-2q-q^2)$, and $(2-2q-q^2)(1+2q)=2+q(2-5q-2q^2)\ge2$ for $0\le q\le\frac18$. $\square$

*Variances.* Let $Y=\bar h_t-\bar h_0-mt$, which has mean zero. For small $s$ of either sign, $s^2\,\mathrm{Var}\,Y\le E\,e^{sY}+E\,e^{-sY}-2$. By item 1 and $G(v)=\frac{v^2}{24}+O(v^3)$, the right side is at most $s^2t+\frac{(2\lambda s)^2t}{12}+O(s^3)=s^2t(1+\frac{\lambda^2}3)+O(s^3)$. Let $s\to0$. For the height at a point, item 2 adds $\frac{s^2}3$. The lower bounds hold because the independent summand $B_t$ has variance $t$.

*Tails.* For $s>0$, items 2 and (i) give $\log E\,e^{s(h-mt)}\le\frac{s^2}2\sigma_+$. Markov's inequality with $s=y/\sigma_+$ gives the first tail bound. For $s=-q$ with $0<q\le\frac{\pi^2}{2\lambda}$, items 2 and (ii) give $\log E\,e^{-q(h-mt)}\le\frac{q^2}2\bigl(t+\frac13+\frac{4\lambda^2t}3\bigr)=\frac{q^2}2\sigma_-$. Take $q=y/\sigma_-$, which is allowed when $y\le\frac{\pi^2\sigma_-}{2\lambda}$. $\square$

## 7. Proof of item 5

*Limit of the slope process.* Let $u^\lambda$ be the stationary slope at coupling $\lambda$ and $u^0$ the stationary Ornstein-Uhlenbeck process, $\lambda=0$. For a fixed real mode with coordinate $p$ and rate $a$, $dp=-ap\,dr+dA_r+\sqrt{2a}\,d\beta$, where $A$ is $\lambda$ times the time integral of a fixed Fourier coefficient of $-\partial_x(u^2)$. By Lemma 4a and Fatou's lemma, $E\,A_r^2\le\frac{32}3(2\pi l)^2\lambda^2r$ for $r\le t$, where $l$ is the frequency of the mode. Solve the linear equation: $p_r=p^0_r+A_r-a\int_0^re^{-a(r-q)}A_qdq$ with $p^0_r=e^{-ar}p_0+\sqrt{2a}\int_0^re^{-a(r-q)}d\beta_q$, whose law does not depend on $\lambda$. Hence $E\int_0^t(p_r-p^0_r)^2dr\to0$ as $\lambda\to0$. The functional $V^{(M)}_t$ is a continuous function of finitely many modes in the norm of $L^2([0,t])$. So $V^{(M),\lambda}_t\to V^{(M),0}_t$ in law for each $M$. Lemma 4, passed to the limit $N\to\infty$ as in Section 3, bounds $V^\lambda_t-V^{(M),\lambda}_t$ in $L^2$ uniformly in $\lambda$. Therefore $V^\lambda_t\to V^0_t$ in law.

*Uniform integrability.* By Lemma 5 the quantity in item 5 is $E\,e^{-\frac v2V^\lambda_t}$. Choose $p>1$ with $pv>-\pi^2$. Item 1 gives $E\,(e^{-\frac v2V^\lambda_t})^p\le e^{tG(pv)}$ for all $\lambda$. So the expectations converge to $E\,e^{-\frac v2V^0_t}$.

*The product.* Under $u^0$ the modes are independent. Take one real coordinate with rate $a$ and $v\ge0$. The function $f(r,p)=e^{\varphi(r)-\alpha(r)p^2}$ solves $\partial_rf=a(\partial_p^2-p\partial_p)f-\frac v2(p^2-1)f$, $f(0,\cdot)=1$, when
$$\alpha'=\tfrac v2-2a\alpha-4a\alpha^2,\qquad\varphi'=\tfrac v2-2a\alpha,\qquad\alpha(0)=\varphi(0)=0 .$$
With $\alpha=\frac{z'}{4az}$ this is $z''+2az'-2avz=0$, $z(0)=1$, $z'(0)=0$. Let $w=\sqrt{a^2+2av}$. The solution is $z=e^{-ar}(\cosh wr+\frac aw\sinh wr)>0$, with $z'=e^{-ar}\frac{2av}w\sinh wr$, and $e^{\varphi}=e^{vr/2}z^{-1/2}$. For $v\ge0$ we have $\alpha\ge0$, so $f$ is bounded and the Feynman-Kac formula applies. Averaging over $p\sim N(0,1)$ gives
$$\frac{e^{\varphi}}{\sqrt{1+2\alpha}}=e^{vt/2}\Bigl(z+\frac{z'}{2a}\Bigr)^{-1/2}=e^{(a+v)t/2}\Bigl(\cosh wt+\frac{a+v}w\sinh wt\Bigr)^{-1/2}.$$
The two real coordinates of mode $k$ give the $k$-th factor of $\Pi_t(v)$ for $v\ge0$. For $-\pi^2<v<0$, Proposition 3 with $\lambda=0$ shows that the expectation is finite on $(-\pi^2,\infty)$, so it is analytic in $v$ for $\mathrm{Re}\,v>-\pi^2$. The factor is an even function of $w$, and its denominator is positive for real $v>-\pi^2$ since $a+v>0$ and $w>0$. So it is analytic near $(-\pi^2,\infty)$, and the two sides agree there. Finally $V^{(M),0}_t\to V^0_t$ in $L^2$ with the same uniform integrability, so the product over $k\le M$ converges to $E\,e^{-\frac v2V^0_t}=\Pi_t(v)$.

*Growth rate.* The $k$-th factor $F_k(t)$ satisfies $F_k(t)\le e^{t(a_k+v-w_k)}$ by Proposition 3 for a single mode. Also $\cosh wt+\frac{a+v}w\sinh wt\le e^{wt}\max(1,\frac{a+v}w)=e^{wt}\frac{a+v}w$, because $w\le a+v$. So
$$tG(v)-\sum_k\log\frac{a_k+v}{w_k}\le\log\Pi_t(v)\le tG(v).$$
The sum converges, since $\frac{(a_k+v)^2}{w_k^2}=1+\frac{v^2}{w_k^2}$. Divide by $t$. If item 1 held for all $\lambda$ and $t$ with some $\tilde G(2\lambda s)$ in place of $G(2\lambda s)$, then $\log\Pi_t(v)\le t\,\tilde G(v)$ for all $t$, and so $G(v)\le\tilde G(v)$. $\square$

## 8. Exact-moment tests of the continuum statement

Two moments of $Z$ are known exactly at every $\lambda$ and $t$. They test the continuum inequality and the value of $m$ together. `verify.py` evaluates them.

*First moment.* $E\,Z$ solves the heat equation. For flat data $E\,Z=1$, so at $s=-2\lambda$ the exact value is $\log E\,e^{s(h-mt)}=2\lambda mt=2\lambda^2t+\frac{2\lambda^4}3t$. Items 2 and 3 apply when $4\lambda^2\le\pi^2$. The upper bound has rate $2\lambda^2+G(-4\lambda^2)$. For $v\le0$ we have $w_k\le a_k+v\le a_k$, so $G(v)\ge\sum_k\frac{v^2}{2a_k}=\frac{v^2}{24}$, and this gives $G(-4\lambda^2)\ge\frac{2\lambda^4}3$. So the exact rate respects the bound, with equality at order $\lambda^4$. For stationary data $E\,Z(x,t)=\int p_t(x-y)e^{2\lambda^2y(1-y)}dy$, with $p_t$ the heat kernel of the ring.

*Second moment, flat data.* $w(r,t)=E\,Z(x,t)Z(x+r,t)$ solves $\partial_tw=w''+4\lambda^2\delta(r)w$ with $w(r,0)=1$ (the two-body problem). The even eigenfunctions are $\cosh(\kappa(r-\frac12))$ with $\kappa\tanh\frac\kappa2=2\lambda^2$ and $\cos(q_n(r-\frac12))$ with $q_n\tan\frac{q_n}2=-2\lambda^2$, $q_n\in((2n-1)\pi,2n\pi)$, $n\ge1$. Hence
$$E\,Z(x,t)^2=\frac{\frac{\sinh\kappa}{\kappa}}{\frac12+\frac{\sinh\kappa}{2\kappa}}e^{\kappa^2t}+\sum_{n\ge1}\frac{\frac{\sin q_n}{q_n}}{\frac12+\frac{\sin q_n}{2q_n}}e^{-q_n^2t}.$$
This is $E\,e^{sh}$ at $s=-4\lambda$. Item 3 applies when $8\lambda^2\le\pi^2$.

## 9. What is new and what stays open

- The result is a partial one and is built from known ingredients. The lower bounds are Jensen's inequality. The upper bound is a form estimate of known type with an explicit ground state.
- The closest earlier results are these. Wu's general bound (quoted in arXiv:math/0603021) gives the abstract inequality behind Proposition 3. Exponential integrability of additive functionals of controlled processes is in arXiv:1208.6551, Lemma 3, without a sharp rate. The function $F_{EW}$ comes from the current cumulants of the weakly asymmetric exclusion process, arXiv:0902.0570, eqs. (9) and (10), where $\varphi=2F_{EW}$. Its role as the limit $\lambda\to0$ for the ring KPZ equation at large time is in arXiv:2401.15016, eq. (14). The product for flat data in the weak-noise limit is in arXiv:2208.08413, eq. (417), by a path-integral calculation. The stationary product of item 5 is a variation of it.
- For large $\lambda$ the variance bound of item 4 is weaker in order than a known one. Dunlap, Gu and Komorowski, arXiv:2111.03650, Theorems 1.1 and 4.1, prove for stationary data on a torus of length $L$ that the variance grows at a rate of order $L^{-1/2}$, with constants that are not explicit. In our units $L=4\lambda^2$, and this is a rate of order $\lambda$. Our upper rate $1+\lambda^2/3$ is explicit and exact to order $\lambda^2$ at small $\lambda$, but it is of order $\lambda^2$ at large $\lambda$.
- New, as far as our search shows: the inequality with explicit constants at every coupling and every time, for the height at a point, for stationary and flat data, with a proof for the continuum equation.
- Public issue #5155 gives, for flat data, a convergent sequence of finite Gaussian integrals for the distribution function. It has no closed inequality of this type. The two results do not imply each other.
- Open: a closed formula for the law at finite $\lambda$ and $t$. Also open: narrow-wedge data, and $s<-\pi^2/(2\lambda)$. Bounds that are sharp for large $\lambda$ are also open.
