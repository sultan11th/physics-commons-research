# One release and one rotation per cycle is asymptotically optimal

## 1. Question and result

Modes $`j=1,2`$, coordinates $`(x_j,\dot x_j/j)`$, one measurable control $`0\le u(t)\le1`$ for both modes,

```math
\dot M_j=j\begin{pmatrix}0&1\\-u&0\end{pmatrix}M_j,\qquad M_j(0)=I .
```

$`T(R)`$ is the infimum of the durations $`\tau`$ for which some control gives $`M_j(\tau)M_j(\tau)^\top=\mathrm{diag}(R^2,R^{-2})`$ for both $`j`$. For $`s,t\gt 0`$ let $`L_j(s,t)=\mathrm{arcosh}\max\{1,|\cos jt-\frac12 js\sin jt|\}`$ and $`B=\sup_{s,t\gt 0}\min\{L_1,L_2\}/(s+t)`$.

**Theorem.** $`\lim_{R\to\infty}\log R/T(R)=B`$. More precisely there is a constant $`K`$ such that for all $`R\ge1`$

```math
\frac{\log R-0.585}{B}\ \le\ T(R)\ \le\ \frac{\log R}{B}+K .
```

The supremum $`B`$ is attained at a pair $`(S,T)`$ with $`3.92539280386\lt S\lt 3.92539280387`$, $`1.98241738417\lt T\lt 1.98241738418`$, and $`0.24117773292012\lt B\lt 0.24117773292013`$.

So the answer to the question is yes. The lower bound for $`T(R)`$ holds for all measurable controls. No assumption on the number of switchings, on their spacing, or on the absence of singular arcs is made.

**Method.** The upper bound for the rate comes from one bounded function $`\bar V`$ on the torus of pairs of directions. Along every trajectory, a weighted sum of the two logarithmic growths plus $`\bar V`$ increases at rate at most $`B`$. The function is explicit. Near the optimal cycle it is given by closed formulas that are exact on the cycle. Elsewhere it is a cubic spline with rational coefficients (file `certificate.json`). The inequalities are checked in outward rounded interval arithmetic by `verify.py`. Sections 2 to 9 prove everything else.

**What rests on the computer.** The strict numerical inequalities listed in Lemmas 2 and 4 to 9, and the rank in Lemma 11. In the printout of `verify.py` they carry the labels L1 to L8 or the names quoted below.

## 2. Growth on the torus of directions

Let $`X_j=(x_j,v_j)\ne0`$ solve $`\dot X_j=j(v_j,-ux_j)`$. Write $`x_j=r_j\cos\theta_j`$, $`v_j=r_j\sin\theta_j`$. Then

```math
\dot\theta_j=-j(\sin^2\theta_j+u\cos^2\theta_j),\qquad (\log r_j)^{\cdot}=j(1-u)\sin\theta_j\cos\theta_j. \tag{2.1}
```

Only $`\theta_j`$ mod $`\pi`$ matters, so the state is a point of $`\mathbb T=(\mathbb R/\pi\mathbb Z)^2`$. Fix a weight $`w\in(0,1)`$, $`w_1=w`$, $`w_2=1-w`$, and put $`G=w_1\log r_1+w_2\log r_2`$. Everything in (2.1) is affine in $`u`$. Call $`u=0`$ *off* and $`u=1`$ *on*.

For a $`C^1`$ function $`F`$ near a point of $`\mathbb T`$ and a number $`B`$ define the two residuals

```math
H_0[F]=\big(\dot G+\dot F\big)_{u=0}-B,\qquad H_1[F]=\big(\dot G+\dot F\big)_{u=1}-B,
```

that is

```math
H_0[F]=w_1\sin\theta_1\cos\theta_1+2w_2\sin\theta_2\cos\theta_2-\sin^2\theta_1\,\partial_1F-2\sin^2\theta_2\,\partial_2F-B,\qquad H_1[F]=-\partial_1F-2\partial_2F-B .
```

For a general $`u`$ the derivative of $`G+F-Bt`$ along a trajectory is $`(1-u)H_0[F]+uH_1[F]`$. If both residuals are $`\le0`$ it is $`\le0`$ for every admissible $`u`$.

**Coordinates.** Let $`z_j=\cot\theta_j`$. On an off arc $`\dot z_j=j`$ and $`v_j`$ is constant. On an on arc $`\dot\theta_j=-j`$, $`\dot z_j=j(1+z_j^2)`$ and $`r_j`$ is constant. Hence

```math
c=z_2-2z_1\ \text{is constant on off arcs},\qquad e=\theta_2-2\theta_1\ \text{is constant on on arcs}.
```

Also $`\dot z_1=1+uz_1^2\ge1`$ for all $`u`$, and $`\dot\theta_1\lt 0`$ whenever $`\sin\theta_1\neq0`$. Let $`\Lambda(\theta)=w_1\log|\sin\theta_1|+w_2\log|\sin\theta_2|`$. On an off arc $`\dot G=-\dot\Lambda`$, because $`v_j=r_j\sin\theta_j`$ is constant.

**Lemma 1 (two exact families).** Let $`h`$ and $`k`$ be $`C^1`$ functions of one variable.

(a) $`F=Bz_1+h(c)+\Lambda`$ satisfies $`H_0[F]=0`$ and $`H_1[F]=S_0(z\mid h'(c))`$, where

```math
S_0(z\mid\eta)=Bz_1^2-w_1z_1-2w_2z_2+2\eta(z_2^2-z_1^2).
```

(b) $`F=-B\theta_1+k(e)`$ satisfies $`H_1[F]=0`$ and $`H_0[F]=S_1(\theta\mid k'(e))`$, where

```math
S_1(\theta\mid\kappa)=w_1\sin\theta_1\cos\theta_1+2w_2\sin\theta_2\cos\theta_2-B\cos^2\theta_1+2\kappa(\sin^2\theta_1-\sin^2\theta_2).
```

*Proof.* (a) Off: $`\dot G+\dot F=-\dot\Lambda+B+\dot\Lambda=B`$. On: $`\dot G=0`$, $`\dot z_1=1+z_1^2`$, $`\dot c=2(1+z_2^2)-2(1+z_1^2)`$ and $`\dot\Lambda=-w_1z_1-2w_2z_2`$. The sum minus $`B`$ is $`S_0`$. (b) On: $`\dot G=0`$, $`\dot F=B`$. Off: $`\dot\theta_1=-\sin^2\theta_1`$, $`\dot e=2\sin^2\theta_1-2\sin^2\theta_2`$, so $`\dot G+\dot F-B`$ equals $`w_1\sin\theta_1\cos\theta_1+2w_2\sin\theta_2\cos\theta_2+B\sin^2\theta_1-B+2k'(\sin^2\theta_1-\sin^2\theta_2)`$, which is $`S_1`$. $`\square`$

## 3. The candidate cycle

For $`c_*\in[0.39,0.41]`$ put $`y=\sqrt{1-c_*^2}`$, $`T=\arccos(-c_*)`$, $`d=\frac{2c_*^2+1}{4c_*-1}`$, $`S=2(d-c_*)/y`$, $`\mu=\sqrt{d^2-1}`$, $`B_*=\mathrm{arcosh}(d)/(S+T)`$. The half traces of the two cycle matrices 
```math
C_j=\mathrm{Rot}(jT)\begin{pmatrix}1&jS\\0&1\end{pmatrix},
```
with 
```math
\mathrm{Rot}(\phi)=\begin{pmatrix}\cos\phi&\sin\phi\\-\sin\phi&\cos\phi\end{pmatrix},
```
are

```math
\cos T-\tfrac S2\sin T=-c_*-(d-c_*)=-d,\qquad \cos2T-S\sin2T=2c_*^2-1+4c_*(d-c_*)=d,
```

the last equality being the definition of $`d`$. So $`L_1=L_2=\mathrm{arcosh}\,d=B_*(S+T)`$. Differentiating the half traces gives at $`(S,T)`$

```math
\partial_sL_1=\frac{y}{2\mu},\quad \partial_sL_2=\frac{2c_*y}{\mu},\quad \partial_tL_1=\frac{y-Sc_*/2}{\mu},\quad \partial_tL_2=\frac{4c_*y-2S(2c_*^2-1)}{\mu}.
```

Choose $`w=(\partial_sL_2-B_*)/(\partial_sL_2-\partial_sL_1)`$, so $`w\,\partial_sL_1+(1-w)\partial_sL_2=B_*`$, and let $`\Gamma(c_*)=w\,\partial_tL_1+(1-w)\partial_tL_2-B_*`$.

**Lemma 2 (computer).** $`\Gamma`$ changes sign on an interval of length below $`10^{-35}`$ inside $`[0.39,0.41]`$. With a root $`c_*`$ in it, the bounds for $`S,T,B_*`$ of the theorem hold and $`0.94888344274\lt w\lt 0.94888344275`$. (Claim 1. $`\Gamma`$ is continuous there because $`4c_*\gt 1`$ and $`d\gt 1`$.)

Fix this root. From here on $`B`$ in the residuals means $`B_*`$. Section 9 shows $`B_*=B`$. We have

```math
w\,\partial_sL_1+w_2\,\partial_sL_2=B_*,\qquad w\,\partial_tL_1+w_2\,\partial_tL_2=B_* .\tag{3.1}
```

**The closed orbit.** Let $`X_j^a`$ be an eigenvector of $`C_j`$ for the eigenvalue $`\lambda_j`$ of larger modulus, $`\lambda_1=-(d+\mu)`$, $`\lambda_2=d+\mu`$. The second row of $`C_jX=\lambda_jX`$ gives $`z_j^a=\cot jT-jS-\lambda_j/\sin jT`$. Off for time $`S`$ leads to $`z^b=z^a+(S,2S)`$, so

```math
z_1^b=\frac{d+\mu-c_*}{y},\qquad z_2^b=\frac{d+\mu+1-2c_*^2}{2c_*y}.
```

Put $`\theta_j^b=\mathrm{arccot}\,z_j^b\in(0,\pi)`$ and $`\theta_j^a=\theta_j^b-jT`$. On for time $`T`$ leads from $`b`$ back to $`a`$ on $`\mathbb T`$. Let $`c_0`$ be the value of $`c`$ on the off arc and $`e_0=\theta_2^b-2\theta_1^b`$ the value of $`e`$ on the on arc.

**Lemma 3 (identities on the orbit).** There are unique numbers $`\eta_0,\kappa_0`$ with

```math
S_0(z^a\mid\eta_0)=S_0(z^b\mid\eta_0)=0,\qquad S_1(\theta^a\mid\kappa_0)=S_1(\theta^b\mid\kappa_0)=0,
```

and $`\Lambda(\theta^a)-\Lambda(\theta^b)=B_*(S+T)`$.

*Proof.* Let $`P_j^a`$ be the left eigenvector (a row), $`P_j^aC_j=\lambda_jP_j^a`$, $`P_j^aX_j^a=1`$. Since $`\partial\lambda_j=P_j^a(\partial C_j)X_j^a`$ and $`L_j=\log|\lambda_j|`$, and with 
```math
E=\begin{pmatrix}0&1\\0&0\end{pmatrix}
```
, 
```math
J=\begin{pmatrix}0&1\\-1&0\end{pmatrix},
```
$`\partial_sC_j=C_j\,jE`$, $`\partial_tC_j=jJC_j`$, we get

```math
\partial_sL_j=j\,P_j^aEX_j^a,\qquad\partial_tL_j=j\,P_j^aJX_j^a .
```

Let $`X^b_j=\Sigma_jX^a_j`$, $`P^b_j=P^a_j\Sigma_j^{-1}`$ with 
```math
\Sigma_j=\begin{pmatrix}1&jS\\0&1\end{pmatrix}.
```
As $`\Sigma_j`$ commutes with $`E`$, $`P^b_jEX^b_j=P^a_jEX^a_j`$. From $`P^a_j\mathrm{Rot}(jT)\Sigma_j=\lambda_jP^a_j`$ we have $`P_j^b=\lambda_j^{-1}P_j^a\mathrm{Rot}(jT)`$, and from $`\mathrm{Rot}(jT)X^b_j=\lambda_jX^a_j`$ and the fact that $`J`$ commutes with rotations, $`P^b_jJX^b_j=P^a_jJX^a_j`$. Hence by (3.1), at both points $`a`$ and $`b`$,

```math
\sum_jw_jj\,P_jEX_j=B_*,\qquad\sum_jw_jj\,P_jJX_j=B_*.\tag{3.2}
```

Write $`P_j=(p_j,q_j)`$ and scale $`X_j=(z_j,1)`$ (allowed, the pairings are invariant under $`X\to\alpha X`$, $`P\to P/\alpha`$). Then $`p_jz_j+q_j=1`$, $`P_jEX_j=p_j`$ and $`P_jJX_j=p_j-q_jz_j=p_j(1+z_j^2)-z_j`$. The number $`p_j`$ in this scaling is the same at $`a`$ and $`b`$. Put $`\eta_0=w_2p_2`$. The first relation gives $`w_1p_1=B_*-2\eta_0`$, and the second becomes $`(B_*-2\eta_0)(1+z_1^2)+2\eta_0(1+z_2^2)-w_1z_1-2w_2z_2=B_*`$, which is $`S_0(z\mid\eta_0)=0`$.

Now scale $`X_j=(\cos\theta_j,\sin\theta_j)`$ and write $`P_j=X_j^\top+\rho_jX_j^{\perp\top}`$ with $`X_j^\perp=(-\sin\theta_j,\cos\theta_j)`$. As $`JX_j=-X_j^\perp`$, $`P_jJX_j=-\rho_j`$, the same at $`a`$ and $`b`$. Also $`P_jEX_j=\sin\theta_j\cos\theta_j-\rho_j\sin^2\theta_j`$. Put $`\kappa_0=w_2\rho_2`$. The second relation in (3.2) gives $`w_1\rho_1=-B_*-2\kappa_0`$, and the first becomes $`w_1\sin\theta_1\cos\theta_1+2w_2\sin\theta_2\cos\theta_2+(B_*+2\kappa_0)\sin^2\theta_1-2\kappa_0\sin^2\theta_2=B_*`$, which is $`S_1(\theta\mid\kappa_0)=0`$.

Uniqueness holds because $`z_1^b\lt z_2^b`$, both positive, so the coefficients of $`\eta`$ and $`\kappa`$ at $`b`$ do not vanish. Finally $`v_j`$ is constant on the off arc and $`r_j`$ on the on arc, so over one cycle $`\log|\lambda_j|=\log|\sin\theta^a_j/\sin\theta_j^b|`$. The weighted sum is $`B_*(S+T)`$. $`\square`$

The checker computes $`\eta_0,\kappa_0`$ from the equations at $`b`$. Their values are near $`0.00957116`$ and $`-0.08880104`$. It also confirms that the residuals at $`a`$ and the closure defect are enclosed by intervals of length below $`10^{-27}`$ that contain $`0`$.

## 4. The two linear potentials and the two switching curves

Define, with $`\Lambda_b=\Lambda(\theta^b)`$,

```math
V_0=B(z_1-z_1^b)+\eta_0(c-c_0)+\Lambda-\Lambda_b,\qquad V_1=-B(\theta_1-\theta_1^b)+\kappa_0(e-e_0).
```

$`V_0`$ is a function on $`(0,\pi)^2`$. $`V_1`$ is a function of the lifted angles. By Lemma 1, $`H_0[V_0]=0`$, $`H_1[V_0]=S_0(z\mid\eta_0)`$, $`H_1[V_1]=0`$, $`H_0[V_1]=S_1(\theta\mid\kappa_0)`$. Also $`V_0(b)=V_1(b)=0`$, and by Lemma 3

```math
V_0(a)=-BS+B(S+T)=BT=V_1(a).\tag{4.1}
```

Constants of the tube: $`\ell_0=0.6`$ (a value of $`z_1`$), $`\ell_1=0.14`$ and $`\beta=0.34`$ (values of $`\theta_1`$), and $`\varrho=0.1`$, each meaning the double nearest to it. *Strip a* is $`|\theta_1-\theta_1^a|\le\varrho`$ (lifted angle), *strip b* is $`\ell_1\le\theta_1\le\beta`$. Let $`E_A=[-0.55,0.45]`$ and $`C_B=[-2.5,3]`$.

**Lemma 4 (curve $`\Gamma_a`$, computer: L1, L2).** (i) For $`e-e_0\in E_A`$ and $`\theta_1`$ in strip a, $`\partial_{\theta_1}S_1(\theta_1,e+2\theta_1\mid\kappa_0)\lt 0`$, and $`S_1`$ is positive at the lower and negative at the upper end of the strip. So $`S_1(\cdot,e\mid\kappa_0)`$ has exactly one zero $`\alpha(e)`$ in the strip, $`\alpha`$ is $`C^1`$, $`S_1\gt 0`$ below and $`S_1\lt 0`$ above it. (ii) For $`|e-e_0|\le0.4`$ and $`\theta_1`$ between the upper end of strip a and $`\ell_1`$, $`S_1(\theta\mid\kappa_0)\lt 0`$.

Let $`\Gamma_a=\{(\alpha(e),e):e-e_0\in E_A\}`$. By Lemma 3 it contains $`a`$, at $`e=e_0`$.

**Lemma 5 (curve $`\Gamma_b`$, computer: L3).** $`B+6\eta_0\gt 0`$. For $`c-c_0\in C_B`$ the function $`z_1\mapsto S_0(z_1,c+2z_1\mid\eta_0)`$ is a parabola with leading coefficient $`B+6\eta_0`$, negative at $`z_1=\ell_0`$ and at $`\cot\beta`$ and positive at $`\cot\ell_1`$. So it has exactly one zero $`\zeta(c)\gt \ell_0`$, it is $`\le0`$ on $`[\ell_0,\zeta(c)]`$ and positive beyond, and the zero lies in strip b.

(The leading coefficient is $`B+2\eta_0(4-1)`$.) Let $`\Gamma_b=\{z_1=\zeta(c):c-c_0\in C_B\}`$. It contains $`b`$, at $`c=c_0`$.

## 5. Matching across the switching curves

$`V_0`$ and $`V_1`$ agree at $`a`$ and $`b`$ but not along $`\Gamma_a`$ and $`\Gamma_b`$. With $`V_1`$ before and $`V_0`$ after a common switching line through $`a`$, the signs $`S_1\le0`$ before and $`S_0\le0`$ after hold only on one side of $`a`$. We therefore correct $`V_0`$ just after $`\Gamma_a`$ and $`V_1`$ just after $`\Gamma_b`$ by functions of one variable.

**Lemma 6 (computer: L4, L5, L6, L7).**
(i) On $`\Gamma_a`$: $`z_2^2\gt z_1^2`$, $`c`$ is strictly decreasing in $`e`$, and $`S_0(z\mid\eta_0)`$ has the sign of $`e-e_0`$.
(ii) On $`\Gamma_b`$: $`\sin^2\theta_1\gt \sin^2\theta_2`$, $`e`$ is strictly decreasing in $`c`$, and $`S_1(\theta\mid\kappa_0)`$ has the sign of $`c-c_0`$.
(iii) At a point of $`\Gamma_a`$ put $`\hat\eta=-S_0(z\mid0)/(2(z_2^2-z_1^2))`$. Then $`B+6\hat\eta\gt 0`$, $`z_1\lt \ell_0`$, and $`S_0(\ell_0,c+2\ell_0\mid\hat\eta)\lt 0`$ with the $`c`$ of this point.
(iv) At a point of $`\Gamma_b`$ put $`\hat\kappa=-S_1(\theta\mid0)/(2(\sin^2\theta_1-\sin^2\theta_2))`$. Then $`\partial_{\theta_1}S_1(\theta_1,e+2\theta_1\mid\hat\kappa)\gt 0`$ for $`\theta_1`$ between $`\ell_1`$ and the point, with the $`e`$ of this point.

In (i) and (ii) the sign at the centre cannot be tested by enclosures, because the function vanishes there. The checker proves that the derivative along the curve is positive for $`|e-e_0|\le0.2`$ (respectively $`|c-c_0|\le1`$), which with the exact zero of Lemma 3 gives the sign there, and tests the sign directly on the rest.

By (i) $`\Gamma_a`$ is also a graph over $`c`$. Let $`\gamma_0(c)`$ be the value of $`V_1-V_0`$ at the point of $`\Gamma_a`$ with this $`c`$ (with $`V_0`$ evaluated at the angles mod $`\pi`$ in $`(0,\pi)`$). Likewise by (ii) let $`\gamma_1(e)`$ be the value of $`V_0-V_1`$ at the point of $`\Gamma_b`$ with this $`e`$. Put

```math
\hat V_0=V_0+\gamma_0(c),\qquad\hat V_1=V_1+\gamma_1(e).
```

**Lemma 7.** (i) $`\gamma_0`$ is $`C^1`$ and $`\eta_0+\gamma_0'(c)=\hat\eta`$ at the point of $`\Gamma_a`$ with this $`c`$. (ii) $`\gamma_1`$ is $`C^1`$ and $`\kappa_0+\gamma_1'(e)=\hat\kappa`$ at the point of $`\Gamma_b`$ with this $`e`$. (iii) $`\gamma_0(c_0)=0`$ and $`\gamma_0`$ is increasing in $`|c-c_0|`$ on each side. $`\gamma_1(e_0)=0`$ and $`\gamma_1`$ is increasing in $`|e-e_0|`$ on each side. In particular $`\gamma_0,\gamma_1\ge0`$. (iv) $`\hat V_0=V_1`$ on $`\Gamma_a`$ and $`\hat V_1=V_0`$ on $`\Gamma_b`$.

*Proof.* (iv) is the definition. (i) At a point $`x\in\Gamma_a`$ we have $`H_1[V_1]=0`$ and $`H_0[V_1]=S_1(x\mid\kappa_0)=0`$. Let $`F=V_0+(\hat\eta-\eta_0)(c-c(x))`$. By Lemma 1, $`H_0[F]=0`$, and $`H_1[F]=S_0(x\mid\hat\eta)=0`$ at $`x`$ by the choice of $`\hat\eta`$. The residuals $`H_0,H_1`$ determine the gradient of a function when the velocities of the two flows are independent. In the coordinates $`z`$ these are $`(1,2)`$ and $`(1+z_1^2,2(1+z_2^2))`$ with determinant $`2(z_2^2-z_1^2)\neq0`$. So $`\nabla V_1=\nabla F`$ at $`x`$, that is $`\nabla(V_1-V_0)=(\hat\eta-\eta_0)\nabla c`$. Taking the derivative of $`\gamma_0(c)=V_1-V_0`$ along $`\Gamma_a`$ and dividing by the derivative of $`c`$, which is not zero, gives $`\gamma_0'=\hat\eta-\eta_0`$. (ii) is the same with the roles exchanged. The determinant is again nonzero because $`\sin^2\theta_1\ne\sin^2\theta_2`$ means $`z_1^2\neq z_2^2`$, and $`\nabla(V_0-V_1)=(\hat\kappa-\kappa_0)\nabla e`$.
(iii) $`\gamma_0(c_0)=0`$ and $`\gamma_1(e_0)=0`$ by (4.1) and $`V_0(b)=V_1(b)`$. Since $`S_0(z\mid\eta_0)=S_0(z\mid\hat\eta)+2(\eta_0-\hat\eta)(z_2^2-z_1^2)`$, on $`\Gamma_a`$

```math
\gamma_0'=\hat\eta-\eta_0=-\frac{S_0(z\mid\eta_0)}{2(z_2^2-z_1^2)},
```

which has the sign of $`-(e-e_0)`$, that is of $`c-c_0`$. On $`\Gamma_b`$, $`\gamma_1'=-S_1(\theta\mid\kappa_0)/(2(\sin^2\theta_1-\sin^2\theta_2))`$ has the sign of $`-(c-c_0)`$, that is of $`e-e_0`$. $`\square`$

**The tube.** Let $`\mathrm{cl}(x)=\min(1,\max(0,x))`$, $`\sigma_0=\mathrm{cl}((z_1-z_1^a)/S)`$, $`\sigma_1=\mathrm{cl}((\theta_1^b-\theta_1)/T)`$. With the numbers `off` $`=(o_1,o_2,o_3,o_4)`$ and `on` $`=(n_1,n_2)`$ of the certificate (again the nearest doubles), the *off range* at $`z_1`$ is $`-(o_1+(o_2-o_1)\sigma_0)\le c-c_0\le o_3+(o_4-o_3)\sigma_0`$ and the *on range* at $`\theta_1`$ is $`|e-e_0|\le n_1+(n_2-n_1)\sigma_1`$. Both widen monotonically along the arcs ($`o_1\le o_2`$, $`o_3\le o_4`$, $`n_1\le n_2`$). They lie inside the ranges where Lemmas 4 to 7 apply (computer: `slab ranges`). The four closed pieces and their potentials are

| piece | set | potential $`V_{(i)}`$ |
|---|---|---|
| $`P_1`$ | $`e`$ in the on range, $`\alpha(e)\le\theta_1\le\ell_1`$ | $`V_1`$ |
| $`P_2`$ | $`c`$ in the off range, $`z_1`$ from $`\Gamma_a`$ to $`\ell_0`$ | $`\hat V_0`$ |
| $`P_3`$ | $`c`$ in the off range, $`\ell_0\le z_1\le\zeta(c)`$ | $`V_0`$ |
| $`P_4`$ | $`e`$ in the on range, $`\theta_1`$ from $`\ell_1`$ to $`\Gamma_b`$ | $`\hat V_1`$ |

They are closed subsets of $`\mathbb T`$. The lift used in $`P_1,P_4`$ is unique, because $`\theta_1`$ runs over an interval shorter than $`\pi`$ there, and so does $`e`$.

**Corollary.** $`H_0[V_{(i)}]\le0`$ and $`H_1[V_{(i)}]\le0`$ on $`P_i`$ for $`i=1,\dots,4`$.

*Proof.* One of the residuals is $`0`$ by Lemma 1. $`P_1`$: $`S_1(\cdot\mid\kappa_0)\le0`$ by Lemma 4. $`P_3`$: $`S_0(\cdot\mid\eta_0)\le0`$ by Lemma 5. $`P_2`$: for fixed $`c`$ the function $`z_1\mapsto S_0(z_1,c+2z_1\mid\hat\eta)`$ is a parabola with positive leading coefficient $`B+6\hat\eta`$. It is $`0`$ on $`\Gamma_a`$ by the choice of $`\hat\eta`$ and negative at $`\ell_0`$. By convexity it is $`\le0`$ between. By Lemma 7 (i) this function is $`H_1[\hat V_0]`$. $`P_4`$: for fixed $`e`$, $`S_1(\cdot\mid\hat\kappa)=H_0[\hat V_1]`$ is $`0`$ on $`\Gamma_b`$ and increasing in $`\theta_1`$ up to $`\Gamma_b`$. So it is $`\le0`$ below. $`\square`$

## 6. The zones where both descriptions meet

Let *zone a* be the set of points with $`e`$ in the on range, $`c`$ in the off range and $`a_-\le\theta_1\le a_+`$, where $`a_+`$ is an upper bound of $`\alpha`$ over the on range and $`a_-`$ is a lower bound of $`\theta_1`$ on the part of $`\Gamma_a`$ with $`c`$ in the off range. Let *zone b* be the set of points with $`e`$ in the on range, $`c`$ in the off range and $`b_-\le\theta_1\le b_+`$, where $`b_+`$ is an upper bound of $`\theta_1`$ on the part of $`\Gamma_b`$ with $`c`$ in the off range and $`b_-`$ a lower bound of $`\theta_1`$ on the part of $`\Gamma_b`$ with $`e`$ in the on range.

**Computer (L8).** The zones lie inside the strips. On $`\Gamma_a`$ the function $`S_1(\cdot\mid\kappa_0)`$ has a positive derivative along the off flow. On $`\Gamma_b`$ the function $`S_0(\cdot\mid\eta_0)`$ has a positive derivative along the on flow. For $`\theta_1\in[a_-,a_+]`$ and $`c`$ in the off range, $`|z_2|\gt |z_1|`$. For $`\theta_1\in[b_-,b_+]`$ and $`e`$ in the on range, $`0\lt \theta_2\lt \theta_1`$.

**Lemma 8a.** Let $`Q`$ be a point of strip a (respectively strip b) with $`e`$ in the on range and $`c`$ in the off range. Then $`Q\in P_1\cup P_2`$ (respectively $`Q\in P_3\cup P_4`$).

*Proof.* Strip a. If $`\theta_1(Q)\gt a_+`$ then $`\theta_1(Q)\gt \alpha(e_Q)`$ and $`Q\in P_1`$. If $`\theta_1(Q)\lt a_-`$ then $`Q`$ lies after $`\Gamma_a`$ on its off line and $`Q\in P_2`$ (strip a lies in $`0\lt z_1\lt 0.3\lt \ell_0`$, because $`z_1^a\lt 0.1741`$ and $`\tan(\arctan0.1741+0.1)\lt 0.3`$). Let $`Q`$ be in zone a. If $`S_1(Q\mid\kappa_0)\le0`$ then $`\theta_1(Q)\ge\alpha(e_Q)`$ by Lemma 4 and $`Q\in P_1`$. Let $`S_1(Q\mid\kappa_0)\gt 0`$ and suppose $`Q\notin P_2`$. Then $`Q`$ lies strictly before the point $`x`$ of $`\Gamma_a`$ on the off line $`c=c_Q`$. On the segment from $`Q`$ to $`x`$ we have $`\theta_1\in[a_-,a_+]`$ and $`c`$ in the off range, so $`\sin^2\theta_1\gt \sin^2\theta_2`$, and $`e`$ increases since $`\dot e=2(\sin^2\theta_1-\sin^2\theta_2)`$. Both end values of $`e-e_0`$ are in $`E_A`$, so all are. By Lemma 4 the zeros of $`S_1`$ on the segment are points of $`\Gamma_a`$ with $`c=c_Q`$, and by Lemma 6 (i) there is only $`x`$. So $`S_1\gt 0`$ on the segment before $`x`$. But $`S_1(x)=0`$ with positive derivative along the flow makes $`S_1\lt 0`$ just before $`x`$. Contradiction.

Strip b. If $`\theta_1(Q)\gt b_+`$ then $`z_1(Q)\lt \zeta(c_Q)`$ and $`Q\in P_3`$ (strip b lies in $`z_1\gt \ell_0`$ by L3). If $`\theta_1(Q)\lt b_-`$ then $`Q\in P_4`$. Let $`Q`$ be in zone b. If $`S_0(Q\mid\eta_0)\le0`$ then $`z_1(Q)\le\zeta(c_Q)`$ by Lemma 5 and $`Q\in P_3`$. Let $`S_0(Q\mid\eta_0)\gt 0`$ and suppose $`Q\notin P_4`$. Then on the on line $`e=e_Q`$ the point $`Q`$ lies strictly before the point $`x`$ of $`\Gamma_b`$. On the segment $`\theta_1\in[b_-,b_+]`$, so $`0\lt \theta_2\lt \theta_1`$, $`z_2\gt z_1\gt 0`$, and $`c`$ increases since $`\dot c=2(z_2^2-z_1^2)`$. Both end values of $`c-c_0`$ are in $`C_B`$, so all are. The zeros of $`S_0`$ on the segment are points of $`\Gamma_b`$ with $`e=e_Q`$, hence only $`x`$ by Lemma 6 (ii). So $`S_0\gt 0`$ before $`x`$, which contradicts $`S_0(x)=0`$ with positive derivative. $`\square`$

## 7. The spline and the covering of the torus

The certificate contains a periodic bicubic spline $`W`$ on $`\mathbb T`$: knots $`k/4096`$ in the variables $`u_j=\theta_j/\pi`$ and B-spline coefficients that are integers divided by $`2^{36}`$. All data are exact dyadic numbers. $`W`$ is $`C^2`$.

Call a boundary point of a piece *shared* if it lies on $`z_1=\ell_0`$ with $`c`$ in the interior of the off range (between $`P_2`$ and $`P_3`$), on $`\theta_1=\ell_1`$ with $`e`$ in the interior of the on range (between $`P_4`$ and $`P_1`$), or on $`\Gamma_a`$ or $`\Gamma_b`$ with $`e`$ in the interior of the on range and $`c`$ in the interior of the off range. The other boundary points are the lateral edges with their end points and the remaining parts of $`\Gamma_a`$, $`\Gamma_b`$.

**Lemma 8 (computer, Claim 3).** $`V_{(i)}\lt W`$ at every boundary point of $`P_i`$ that is not shared.

*How it is checked.* Each edge is cut into 60000 parameter boxes, each curve into 40000. On the lateral edges of $`P_2`$ the function $`\gamma_0(c)`$ is bounded by its value at a table point of $`\Gamma_a`$ with $`c`$ farther from $`c_0`$. This is an upper bound by Lemma 7 (iii). The same is done for $`\gamma_1`$ on $`P_4`$. On $`\Gamma_a`$ both $`V_1`$ and $`\hat V_0`$ equal $`V_1`$, on $`\Gamma_b`$ both $`V_0`$ and $`\hat V_1`$ equal $`V_0`$. The end points of the computed curves are outside both ranges, so by monotonicity no part of an edge is missed.

**Lemma 9 (computer, Claim 4).** $`\mathbb T`$ is covered by finitely many closed rectangles, each of one of two types.
Type 1: $`H_0[W]\lt 0`$ and $`H_1[W]\lt 0`$ on the rectangle.
Type 2: every point $`Q`$ of the rectangle lies in some piece $`P_i`$ with $`V_{(i)}(Q)\gt W(Q)`$.

*How it is checked.* Type 1 uses the second order Taylor bound at the centre $`m`$ of a rectangle with half widths $`r_1,r_2`$,

```math
H\le H(m)+|\partial_1H(m)|r_1+|\partial_2H(m)|r_2+\tfrac12(K_{11}r_1^2+2K_{12}r_1r_2+K_{22}r_2^2).
```

Each rectangle belongs to one knot rectangle, which contains its centre and on which $`W`$ is a polynomial. The bound is used for the points of the rectangle inside this knot rectangle, so the segment from the centre stays in it. (The enlargement of Section 10 can stick out by a rounding error. The part outside is covered by the neighbour.) With $`W_{ab}`$ the supremum of $`|\partial_1^a\partial_2^bW|`$ on the knot rectangle, direct differentiation gives for $`H_1`$ the constants $`K_{11}=W_{30}+2W_{21}`$, $`K_{12}=W_{21}+2W_{12}`$, $`K_{22}=W_{12}+2W_{03}`$ and for $`H_0`$

```math
K_{11}=2w_1+2W_{10}+2W_{20}+W_{30}+2W_{21},\quad K_{12}=3W_{11}+W_{21}+2W_{12},\quad K_{22}=4w_2+W_{12}+4W_{01}+4W_{02}+2W_{03}.
```

The numbers $`W_{ab}`$ are bounded by the largest active coefficient of the differentiated spline, since B-splines are nonnegative with sum 1.
Type 2 is accepted in four cases. (1) $`c`$ in the off range, $`\theta_1`$ (mod $`\pi`$) between $`b_+`$ and $`a_-`$, and $`V_0\gt W`$. Then the rectangle is in $`P_2\cup P_3`$, and $`\hat V_0\ge V_0`$. (2) $`e`$ in the on range, $`\theta_1`$ between $`a_+`$ and $`b_-`$ (lifted), and $`V_1\gt W`$. Then it is in $`P_4\cup P_1`$, and $`\hat V_1\ge V_1`$. (3), (4) the rectangle is in strip a or strip b, $`e`$ is in the on range, $`c`$ in the off range, and both $`V_0\gt W`$ and $`V_1\gt W`$. Then Lemma 8a applies. The inequalities $`V_j\gt W`$ use the mean value theorem with the gradient enclosed on the whole rectangle. Rectangles that are not accepted are divided into four. After five divisions none is left (476708 rectangles examined).

## 8. The potential $`\bar V`$ and the upper bound for the rate

Define $`\bar V(x)=\max\big(\{W(x)\}\cup\{V_{(i)}(x):x\in P_i\}\big)`$ on $`\mathbb T`$. It is bounded, and (computer, Claim 4) $`\sup\bar V-\inf\bar V\lt 0.585`$.

**$`\bar V`$ is not continuous.** It can jump across the segments $`z_1=\ell_0`$ and $`\theta_1=\ell_1`$ inside the tube, where the potential changes from $`\hat V_0`$ to $`V_0\le\hat V_0`$ and from $`\hat V_1`$ to $`V_1\le\hat V_1`$. This is harmless. For every control $`z_1`$ is strictly increasing and $`\theta_1`$ strictly decreasing at these segments, so a trajectory crosses each of them in one direction only, and in that direction $`\bar V`$ can only drop. The argument below needs that $`\bar V`$ is bounded and that $`\Phi`$ does not increase. It does not need continuity.

**Lemma 10.** Along every trajectory of (2.1) with measurable $`u\in[0,1]`$, $`\Phi(t)=\bar V(\theta(t))+G(t)-B_*t`$ is nonincreasing.

*Proof.* It is enough to show that each time $`t_0`$ has a neighbourhood in which $`\Phi`$ is nonincreasing, by compactness of time intervals. Let $`x=\theta(t_0)`$. Write $`\Phi_F(t)=F(\theta(t))+G(t)-B_*t`$ for a function $`F`$. Trajectories are Lipschitz.

*Case A: $`V_{(i)}(x)\lt W(x)`$ for all $`i`$ with $`x\in P_i`$.* The pieces are closed and the potentials continuous on them. So near $`x`$ all $`V_{(i)}\lt W`$ where defined, $`\bar V=W`$, and no point near $`x`$ is of the kind described in type 2. By Lemma 9 both residuals of $`W`$ are negative near $`x`$. So $`\dot\Phi\le0`$ almost everywhere near $`t_0`$ and $`\Phi=\Phi_W`$ is Lipschitz.

*Case B: $`V_{(i)}(x)\ge W(x)`$ for some $`i`$ with $`x\in P_i`$.* Let $`I_x`$ be the set of these $`i`$. By Lemma 8, $`x`$ is an interior point or a shared boundary point of $`P_i`$ for each $`i\in I_x`$. If it is shared, add to $`I_x`$ the neighbour of $`P_i`$ named in the definition of shared, which also contains $`x`$ as a shared boundary point. Pieces outside $`I_x`$ have $`V_{(i)}\lt W`$ near $`x`$ and play no role there. Let $`U(y)=\max\{V_{(i)}(y):y\in P_i,\,i\in I_x\}`$. The cases below show that $`U`$ is defined in a full neighbourhood of $`x`$ and that $`\Phi_U`$ is nonincreasing near $`t_0`$.

If $`x`$ is an interior point of $`P_i`$, then $`\Phi_{V_{(i)}}`$ is Lipschitz with derivative $`\le0`$ near $`t_0`$ by the corollary in Section 5.

If $`x`$ is on the line $`z_1=\ell_0`$ between $`P_2`$ and $`P_3`$, then $`z_1`$ is strictly increasing along the trajectory, so the trajectory is in $`P_2`$ before $`t_0`$ and in $`P_3`$ after $`t_0`$. On each side the corollary applies. At $`t_0`$ the potential passes from $`\hat V_0`$ to $`V_0\le\hat V_0`$, and $`U(x)=\hat V_0(x)`$. So the function $`\Phi`$ formed with this pair is nonincreasing. On the line $`\theta_1=\ell_1`$ between $`P_4`$ and $`P_1`$ the same holds, since $`\theta_1`$ is strictly decreasing there and $`V_1\le\hat V_1`$.

If $`x\in\Gamma_a`$ is shared, then near $`x`$ the pieces $`P_1`$ and $`P_2`$ cover a neighbourhood by Lemma 8a. (The zone inequality $`|z_2|\gt |z_1|`$ and the strip condition are strict, so they hold in a neighbourhood too.) Near $`x`$ the piece $`P_1`$ is the side $`S_1(\cdot\mid\kappa_0)\le0`$ of $`\Gamma_a`$ by Lemma 4, and $`P_2`$ is the side entered by the off flow, on which $`S_1\ge0`$ because of the positive derivative in L8. So $`P_1\cap P_2=\Gamma_a`$ near $`x`$. Both potentials are $`C^1`$ in a full neighbourhood of $`x`$ and agree on $`\Gamma_a`$ by Lemma 7 (iv). Hence the function $`U_a`$ equal to $`V_1`$ on $`P_1`$ and $`\hat V_0`$ on $`P_2`$ is Lipschitz near $`x`$. At almost every time $`t`$ with $`\theta(t)\in P_1`$ that is a density point of such times, the derivatives of $`U_a\circ\theta`$ and $`V_1\circ\theta`$ agree, and the same for $`P_2`$. By the corollary $`\Phi_{U_a}`$ has derivative $`\le0`$ almost everywhere. For $`x\in\Gamma_b`$ shared, the same argument works with $`P_3`$ (side $`S_0(\cdot\mid\eta_0)\le0`$ by Lemma 5), $`P_4`$ (side entered by the on flow, $`S_0\ge0`$) and $`V_0=\hat V_1`$ on $`\Gamma_b`$.

If $`I_x`$ contains several interior pieces or pairs of these kinds, $`\Phi_U`$ is the maximum of the functions just treated. A maximum of nonincreasing functions is nonincreasing.

Now $`\bar V=\max(W,U)`$ near $`x`$, so $`\Phi=\max(\Phi_W,\Phi_U)`$ near $`t_0`$. At times with $`\Phi_W\ge\Phi_U`$ the point $`\theta(t)`$ has no piece with $`V_{(i)}\gt W`$, so by Lemma 9 it is in a rectangle of type 1, and the derivative of $`\Phi_W`$, where it exists, is $`\le0`$. Suppose $`t_1\lt t_2`$ near $`t_0`$ and $`\Phi(t_2)\gt \Phi(t_1)`$. Since $`\Phi_U(t_2)\le\Phi_U(t_1)\le\Phi(t_1)`$, we have $`\Phi(t_2)=\Phi_W(t_2)`$. Let $`s`$ be the last time in $`[t_1,t_2]`$ with $`\Phi_W(s)\le\Phi(t_1)`$. It exists because $`\Phi_W(t_1)\le\Phi(t_1)`$, and $`\Phi_W(s)=\Phi(t_1)`$, $`s\lt t_2`$. On $`(s,t_2]`$ we have $`\Phi_W\gt \Phi(t_1)\ge\Phi_U`$, so $`\Phi_W`$ has derivative $`\le0`$ almost everywhere there and $`\Phi_W(t_2)\le\Phi_W(s)=\Phi(t_1)`$. Contradiction. $`\square`$

**Proposition.** If a control of duration $`\tau`$ gives $`M_jM_j^\top=\mathrm{diag}(R^2,R^{-2})`$ for both $`j`$, then $`\log R\le B_*\tau+0.585`$. For all $`s,t\gt 0`$, $`wL_1(s,t)+(1-w)L_2(s,t)\le B_*(s+t)`$. In particular $`B\le B_*`$.

*Proof.* $`M_j=\mathrm{diag}(R,R^{-1})O_j`$ with $`O_j`$ orthogonal. Start at $`X_j=O_j^\top(1,0)^\top`$, a unit vector. Then $`M_jX_j=(R,0)^\top`$ and $`G`$ grows by $`w\log R+(1-w)\log R=\log R`$. Lemma 10 gives $`\log R\le B_*\tau+\sup\bar V-\inf\bar V`$. For the second statement repeat the pair $`n`$ times. If $`L_j\gt 0`$ start in the expanding eigendirection of mode $`j`$, which gives $`\log r_j`$ growth $`nL_j`$. If $`L_j=0`$ the matrix of mode $`j`$ has spectral radius 1. Choose for $`X_j`$ a real eigenvector if there is one, with growth $`0`$. Otherwise the matrix is conjugate to a rotation and the growth of $`\log r_j`$ is bounded below uniformly in $`n`$. So $`n(wL_1+(1-w)L_2)\le nB_*(s+t)+O(1)`$. Divide by $`n`$. Finally $`\min(L_1,L_2)\le wL_1+(1-w)L_2`$. $`\square`$

## 9. The lower bound for the rate and the end of the proof

**Lemma 11.** For every compact $`\mathcal K\subset G=SL_2(\mathbb R)^2`$ there is a time $`K_{\mathcal K}`$ such that every element of $`\mathcal K`$ is $`(M_1(\tau),M_2(\tau))`$ for a control with values in $`\{1,\frac14\}`$ and some $`\tau\le K_{\mathcal K}`$.

*Proof.* The generators are $`A_u=(E-uE^\top,\,2(E-uE^\top))`$. For $`u=1`$ and $`u=\frac14`$ the mode frequencies are $`\sqrt u,2\sqrt u`$, so $`t\mapsto\exp(tA_u)`$ has period $`2\pi/\sqrt u\le4\pi`$. Therefore $`\exp(tA_u)`$ with $`t\lt 0`$ is also reached, in time at most $`4\pi`$. So the reachable set $`\mathcal R`$ is the subgroup generated by the two one-parameter groups. The Lie algebra generated by $`A_1,A_{1/4}`$ is all of $`\mathfrak{sl}_2\times\mathfrak{sl}_2`$. The checker computes the rank 6 in exact arithmetic (Claim 5). By hand: it contains $`(E,2E)`$ and $`(E^\top,2E^\top)`$, hence with $`H=[E,E^\top]`$ the element $`(H,4H)`$, hence $`(E,8E)`$ and $`(E^\top,8E^\top)`$, hence each component separately.
Let $`\mathfrak v`$ be the span of all $`\mathrm{Ad}_g A_u`$, $`g\in\mathcal R`$, $`u\in\{1,\frac14\}`$. It is invariant under $`\mathrm{Ad}_{\exp(tA_u)}`$ for all $`t`$, so by differentiation under $`[A_u,\cdot]`$. It contains $`A_1,A_{1/4}`$. So it contains the Lie algebra they generate and has dimension 6. Choose a basis $`\mathrm{Ad}_{g_i}A_{u_i}`$, $`i=1,\dots,6`$. The map $`(t_1,\dots,t_6)\mapsto\prod_ig_i\exp(t_iA_{u_i})g_i^{-1}`$ has invertible derivative at $`0`$, so its image for $`|t_i|\le1`$ contains a neighbourhood $`N`$ of the identity, and every element of $`N`$ is reached within a fixed time. So $`\mathcal R`$ is an open subgroup of the connected group $`G`$, that is $`\mathcal R=G`$. The open sets $`gN`$, $`g\in G`$, cover $`\mathcal K`$. Finitely many suffice, and each $`g`$ is reached in finite time. $`\square`$

**Proposition.** There is $`K`$ with $`T(R)\le\log R/B_*+K`$ for all $`R\ge1`$.

*Proof.* Let $`q=B_*(S+T)=\log|\lambda_j|`$, the same for both modes. There are $`Q_j\in SL_2(\mathbb R)`$ with $`C_j=\epsilon_jQ_j\,\mathrm{diag}(e^q,e^{-q})Q_j^{-1}`$, $`\epsilon_1=-1`$, $`\epsilon_2=1`$. For $`R\ge1`$ let $`n=\lfloor\log R/q\rfloor`$ and $`r=Re^{-nq}\in[1,e^q)`$. Use a control that realizes $`(Q_1,Q_2)`$, then $`n`$ candidate cycles, then a control that realizes $`(\mathrm{diag}(r,r^{-1})Q_j^{-1})_{j=1,2}`$. The product is $`\mathrm{diag}(r,r^{-1})Q_j^{-1}C_j^nQ_j=\epsilon_j^n\,\mathrm{diag}(R,R^{-1})`$, which has $`MM^\top=\mathrm{diag}(R^2,R^{-2})`$ in both modes. The first and last elements stay in a compact subset of $`G`$ for all $`R`$. By Lemma 11 they cost at most a fixed time $`K`$ together. The total is at most $`n(S+T)+K\le\log R/B_*+K`$. $`\square`$

*Proof of the theorem.* The cycle $`(S,T)`$ has $`L_1=L_2=B_*(S+T)`$, so $`B\ge B_*`$. With Section 8, $`B=B_*`$ and the supremum is attained at $`(S,T)`$. The two propositions give the two bounds for $`T(R)`$. Divide by $`\log R`$ and let $`R\to\infty`$. $`\square`$

## 10. Arithmetic of the checker

*Basic operations.* Each sum, difference, product and quotient of doubles is moved outward by one unit in the last place with `nextafter`. IEEE arithmetic rounds to nearest, so the true value is enclosed.

*Sine and cosine.* For a double $`m`$ with $`|m|\le8`$ the nested form $`1-\frac{m^2}{n(n+1)}(1-\cdots)`$ of the Taylor series is evaluated in intervals from the innermost factor outward, over 24 levels. The factor left out is an alternating series with decreasing terms and first term 1, because $`m^2\le64\lt 49\cdot50`$. So it lies in $`[0,1]`$. An interval with centre $`m`$ and radius $`r`$ gets the enclosure at $`m`$ widened by $`r`$, since both functions have Lipschitz constant 1.

*Logarithm.* $`x=2^km`$ with $`0.7071\le m\lt 1.4143`$ and $`\log m=2t\sum_{i\ge0}t^{2i}/(2i+1)`$, $`t=(m-1)/(m+1)`$, $`|t|\lt 0.1716`$. The tail from $`i=15`$ on, divided by $`t^{30}`$, is at most $`\frac1{31(1-t^2)}\lt 0.04`$ and nonnegative.

*Arc tangent.* With $`y`$ the library value, $`\arctan x-y=\arctan\tau`$, $`\tau=\frac{x\cos y-\sin y}{\cos y+x\sin y}`$, and $`|\arctan\tau|\le|\tau|`$. The first identity needs $`|\arctan x-y|\lt \pi/2`$. The program tests this for every value it uses. It requires $`|y|\le2`$ and a positive lower bound for $`\cos y+x\sin y=\cos(\arctan x-y)/\cos(\arctan x)`$, and stops with an error otherwise. The first condition gives $`|\arctan x-y|\lt \pi/2+2\lt 3\pi/2`$, and the second then leaves only $`|\arctan x-y|\lt \pi/2`$. Nothing else is assumed about the library value.

*Constants.* All constants come from interval arithmetic with 60 digits (mpmath), rounded outward to doubles.

*Curves.* $`\alpha(e)`$ and $`\zeta(c)`$ are enclosed for each parameter box by interval Newton steps. The start interval is the strip for $`\alpha`$ (Lemma 4) and an interval with a verified sign change for $`\zeta`$. The derivative is enclosed on the hull of the current interval and the centre.

*Rectangles.* A rectangle in the variables $`u_j`$ has a rounded centre. The rounding error of the centre is at most $`3\cdot10^{-16}`$ (at most two roundings of numbers below 1 and one relative error of a number below $`0.04`$). The half width is enlarged by $`4\cdot10^{-16}`$ at every level. In the evaluation of $`W`$ on edge boxes the reduction mod 1 has an error below $`2\cdot10^{-16}`$, hence below $`7\cdot10^{-16}`$ in $`\theta`$. The allowance is $`10^{-15}`$.

## 11. What is new and what was known

The question, the candidate pair, its weight, the existence of the limit and the inequality for all words with off times at least $`1`$ and on times at least $`13/8`$ are due to the authors of the question (Zhang and Cui, `proof.md` of the repository two-mode-trap-expansion, commit 174bfedf). They state "We do not resolve the boxed equality." Their arguments are not used here. Sections 2 to 9 are self-contained. New are the inequality for all controls, hence the equality asked for, and the sharper form $`T(R)=\log R/B+O(1)`$. The use of a periodic function on directions for one mode is in their Section 8. Their Section 17 names a bounded function on the pair of projective angles, satisfying a pointwise inequality for $`u=0`$ and $`u=1`$, as one option to certify a positive answer, and adds "No such certificate is asserted here." The function $`\bar V`$ is a certificate of this kind. It differs from their example, a continuously differentiable function, because it is only piecewise smooth and has the downward jumps described in Section 8 above. That critical subsolutions which are strict away from the optimal set exist for convex Hamiltonians on compact manifolds is a theorem of Fathi and Siconolfi, improved by Bernard (arXiv:math/0512018). It motivated the search for $`W`$. It is not used in the proof, and its hypotheses (a Tonelli Hamiltonian) are not satisfied here.
