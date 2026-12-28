# The two-pulse Rydberg echo is the unique fastest common recovery

## 1. Statement

Let $`x=5529/10000`$ and $`r\in\{1,4/15\}`$. For a measurable common control $`u`$ put

```math
M_r'=r\begin{pmatrix}0&1\\-u&0\end{pmatrix}M_r,\qquad M_r(-x)=I,\qquad u=0\ \text{on}\ [-x,0],\qquad 0\le u\le 4\ \text{on}\ [0,T].
```

Recovery at $`T`$ means $`S_r(T)=I`$ for both modes, where $`S_r=M_rM_r^\top`$. Let $`T_{\min}`$ be the infimum of all recovery times.
The reference control is $`u=4`$ on $`[0,a]`$, $`u=0`$ on $`[a,a+b]`$, $`u=4`$ on $`[a+b,2a+b]`$ and $`u=0`$ on $`[2a+b,T_*]`$, with $`T_*=2a+b+x`$,
where $`(a,b)`$ is the solution of the two recovery equations next to $`(0.357316692864,\,1.125364460527)`$.

**Theorem.** $`T_{\min}=T_*`$, with $`2.39289784625628\lt T_*\lt 2.39289784625629`$. The minimum is attained, and the reference control is the
only measurable control (up to null sets) that recovers both modes at time $`T_{\min}`$.

The proof is computer assisted. Lemmas 1 to 11 below are proved by hand. Their numerical hypotheses are finitely many
inequalities, checked by `verify.py` in exact rational arithmetic (claim 1) or in outward rounded interval arithmetic (claims 2, 3, 4).
Section 10 describes the arithmetic. Floating point search is used nowhere in the proof.

**What was known.** X. Zhang and Z. Cui (materials of proposal 10960) proved $`T_{\min}\gt 2.392`$ with the barrier used in section 3, the optimality of
$`T_*`$ among controls with values 0 and 4 and at most two full pulses, and an isolation estimate around the reference. They state that the
gap between 2.392 and $`T_*`$ is not closed. Sagi, Firstenberg, Davidson and Raz (arXiv:2608.04812) proved optimality in the symmetric two-pulse
family and state that "Global minimum time over all measurable common controls remains open." The barrier matrices are the only thing
taken over here. Their positivity is checked again in exact arithmetic. New are sections 4 to 9.

**Notation.** 
```math
E=\begin{pmatrix}0&0\\1&0\end{pmatrix}
```
, 
```math
A_0=\begin{pmatrix}0&1\\0&0\end{pmatrix},
```
$`Z=\mathrm{diag}(-1,1)`$.
$`|\cdot|`$ is the Frobenius norm and $`\|\cdot\|`$ the operator norm. $`T_H=2.3928978463`$ and $`D=T_H-2.392=0.0008978463`$. Claim 4 proves
$`2.392\lt T_*\lt T_H`$.

## 2. A minimizer exists, and a switching rule

**Lemma 1 (existence).** The infimum $`T_{\min}`$ is attained.

*Proof.* The reference control recovers, so the set of recovery times is not empty. After a recovery the control $`u=1`$ keeps $`S_r=I`$, because then $`M_r`$ is
multiplied by rotations. Take recovery times $`T_n\downarrow T_{\min}`$ with controls $`u_n`$, extended by $`u_n=1`$ to a common interval $`[0,T_1]`$.
A subsequence converges weakly-* in $`L^\infty`$ to some $`u`$ with $`0\le u\le4`$. The solutions $`M_r^{(n)}`$ are bounded and uniformly Lipschitz, so a further
subsequence converges uniformly to some $`M_r`$. In the integral equation $`M_r^{(n)}(t)=I+r\int(A_0-u_nE)M_r^{(n)}`$ the product of a weakly-* and a uniformly convergent
sequence passes to the limit. So $`M_r`$ is the solution for $`u`$. Since $`T_n\to T_{\min}`$ and the convergence is uniform, $`M_r(T_{\min})M_r(T_{\min})^\top=I`$. ∎

Write the first row of $`M_r(t)`$ as $`(p_r,q_r)`$ and set $`g(t)=(p_1^2-q_1^2,\,2p_1q_1,\,p_2^2-q_2^2,\,2p_2q_2)`$, where the index 2 stands for $`r=4/15`$.

**Lemma 2 (switching rule).** Let $`u`$ be a minimizer on $`[0,T]`$, $`T=T_{\min}\gt 0`$. There is a vector $`c\ne0`$ in $`\mathbb R^4`$ such that $`\varphi(t)=c\cdot g(t)`$ satisfies
$`u=4`$ almost everywhere on $`\{\varphi\gt 0\}`$ and $`u=0`$ almost everywhere on $`\{\varphi\lt 0\}`$.

*Proof.* Let $`F_t(v)=\big((S_{11}-S_{22})/2,\,S_{12}\big)_{r}\in\mathbb R^4`$ at time $`t`$ for the control $`v`$. Since $`\det S_r=1`$ and $`S_r\gt 0`$, recovery at $`t`$ is the same as $`F_t(v)=0`$.
Let $`\mathcal C`$ be the convex set of all $`DF_T(u)[v-u]`$ with $`v`$ measurable and $`0\le v\le4`$. It contains 0.

Suppose that 0 is an interior point of $`\mathcal C`$. Choose admissible $`v_0,\dots,v_4`$ such that 0 is interior to the simplex with vertices $`d_i=DF_T(u)[v_i-u]`$.
For $`\lambda`$ in the standard simplex and $`0\lt \varepsilon\le1`$ the control $`u+\varepsilon\sum\lambda_i(v_i-u)`$ is admissible, and
$`F_T(u+\varepsilon\sum\lambda_i(v_i-u))=\varepsilon\sum\lambda_id_i+O(\varepsilon^2)`$ uniformly in $`\lambda`$. Also $`F_{T-\eta}-F_T=O(\eta)`$ uniformly on the set of controls.
Divide by $`\varepsilon`$, take first $`\varepsilon`$ and then $`\eta`$ small. In the coordinates $`y=\sum\lambda_id_i`$ this gives a continuous map $`y\mapsto y+e(y)`$ on the simplex with $`|e|`$ smaller than the distance from 0 to the
boundary of the simplex. By Brouwer's theorem, applied to $`y\mapsto-e(y)`$ on a ball around 0 inside the simplex, it has a zero. This is a recovery at time $`T-\eta\lt T_{\min}`$, a contradiction.

So 0 is not interior to $`\mathcal C`$, and there is $`c'\neq0`$ with $`c'\cdot DF_T(u)[v-u]\le0`$ for all admissible $`v`$. By variation of constants
$`\delta M_r(T)=M_r(T)X_r`$ with $`X_r=-r\int M_r^{-1}EM_r\,\delta u\,dt`$, and with $`\det M_r=1`$

```math
M_r^{-1}EM_r=\begin{pmatrix}-p_rq_r&-q_r^2\\p_r^2&p_rq_r\end{pmatrix}.
```

Then $`\delta S_r=M_r(T)(X_r+X_r^\top)M_r(T)^\top`$, where $`M_r(T)`$ is a rotation and $`X_r+X_r^\top`$ is the traceless symmetric matrix with entries
$`-r\int(-2p_rq_r)\delta u`$ on place 11 and $`-r\int(p_r^2-q_r^2)\delta u`$ on place 12. A rotation acts on traceless symmetric matrices by an invertible map. Hence $`c'\cdot DF_T(u)[\delta u]=\int c\cdot g\,\delta u\,dt`$ with
some $`c\neq0`$. So $`\int\varphi\,(v-u)\,dt\le0`$ for every admissible $`v`$. Take $`v=4`$ on $`\{\varphi\gt 0\}`$, $`v=0`$ on $`\{\varphi\lt 0\}`$ and $`v=u`$ elsewhere. The integrand is then nonnegative, so it vanishes almost everywhere. ∎

## 3. The barrier

Put $`y=(1,E_1,A_1,B_1,E_2,A_2,B_2)`$ with $`E=(S_{11}+S_{22})/2`$, $`A=(S_{11}-S_{22})/2`$, $`B=S_{12}`$ for each mode. From
$`S_{11}'=2rS_{12}`$, $`S_{12}'=r(S_{22}-uS_{11})`$, $`S_{22}'=-2ruS_{12}`$ we get $`y'=G(u)y`$ with $`G`$ affine in $`u`$. On the trajectories $`E_r^2-A_r^2-B_r^2=1`$.

The file `barrier.json` (by Zhang and Cui) contains symmetric integer $`7\times7`$ matrices. They are the Bernstein coefficients of a continuous matrix function $`P`$ on $`[0,2.392]`$ with 24 polynomial pieces of degree 5.

**Lemma 3 (barrier, claim 1).** For every admissible control and every shift $`\theta`$, the function $`t\mapsto y(t)^\top P(t-\theta)y(t)`$ is nondecreasing where it is defined.
Moreover $`y_0^\top P(0)y_0\gt w^\top P(2.392)w`$, where $`y_0`$ is the state at $`t=0`$ and $`w=(1,1,0,0,1,0,0)`$ is the recovered state. Hence $`T_{\min}\gt 2.392`$.

*Proof.* The derivative is $`y^\top(P'+G(u)^\top P+PG(u))y`$. It is affine in $`u`$, so it is enough to treat $`u=0`$ and $`u=4`$. On each piece $`P'+G^\top P+PG`$ has degree 5, and its six Bernstein coefficients are
$`C_i=\frac1\ell\big((5-i)(P_{i+1}-P_i)+i(P_i-P_{i-1})\big)+G^\top P_i+P_iG`$, where $`\ell`$ is the length of the piece. To each $`C_i`$ one may add multiples of the two diagonal forms $`E_r^2-A_r^2-B_r^2-1`$, which vanish on the
trajectories. $`P_i`$ and the multipliers are stored as integers. The 288 matrices are rational, because $`\ell`$ and $`r=4/15`$ enter. Claim 1 checks that all $`2\cdot24\cdot6=288`$ of them are positive definite (exact Gauss elimination in rationals). So the derivative is positive.
Claim 1 also checks the endpoint inequality in rationals. If a control recovered at some $`T\le2.392`$, then $`u=1`$ after $`T`$ would give $`y(2.392)=w`$, and monotonicity from 0 to 2.392 would contradict the endpoint inequality. ∎

**The function V.** For $`D\le t\le T_H`$ let $`V(t)=\big(y(t)^\top P(t-D)y(t)-w^\top P(2.392)w\big)/692523`$. (The divisor only fixes the scale.)

**Lemma 4.** Let $`u`$ be a minimizer, extended by $`u=1`$ on $`[T_{\min},T_H]`$. Then $`V(t)\le0`$ for all $`t\in[D,T_H]`$.

*Proof.* $`T_{\min}\le T_*\lt T_H`$, so $`y(T_H)=w`$ and $`V(T_H)=0`$. By Lemma 3 with $`\theta=D`$, $`V`$ is nondecreasing. ∎

So a minimizer has to pass a barrier whose total slack is only the gap $`T_H-2.392`$. The rest of the proof shows that this forces the pattern $`4,0,4,0`$.

## 4. Rearrangement and an exact gauge transformation

**Stages.** Let $`B_1=1`$ and $`B_2=1.7`$. For $`t\le B_1`$ there is one stage $`[0,t]`$, for $`B_1\lt t\le B_2`$ there are the stages $`[0,B_1],[B_1,t]`$, and for $`t\gt B_2`$ the stages $`[0,B_1],[B_1,B_2],[B_2,t]`$.
The time of a change of the number of stages is chosen a little later in the sweep (section 7). The formulas below hold for any stage ends.
On each stage $`[\alpha,\omega]`$ replace $`u`$ by the control $`\bar u`$ with the same mass $`\mu=\int_\alpha^\omega u`$ that is

- $`4`$ and then $`0`$ on stages 1 and 3, with the switch at $`z=\alpha+\mu/4`$,
- $`0`$ and then $`4`$ on stage 2, with the switch at $`z=\omega-\mu/4`$.

Let $`\tilde U(s)=\int_0^s(u-\bar u)`$ and $`w=|\tilde U|`$.

**Lemma 5.** $`\tilde U`$ vanishes at all stage ends and at $`t`$. It is $`\le0`$ on stages 1 and 3 and $`\ge0`$ on stage 2. On each stage $`w`$ is nondecreasing before the switch and nonincreasing after it, and it is Lipschitz with constant 4.
If $`W`$ is the maximum of $`w`$, then $`\int w\ge W^2/4`$ over the stage where it is attained.

*Proof.* Equal masses give the zeros. On stages 1 and 3, $`u-\bar u=u-4\le0`$ before the switch and $`u-\bar u=u\ge0`$ after it. On stage 2 the signs are reversed. This gives sign and monotonicity. $`|u-\bar u|\le4`$ gives the Lipschitz constant.
At the maximum, $`w\ge W-4|s-z|`$ on both sides, and $`w`$ reaches 0 inside the stage on both sides. So the triangle of height $`W`$ and slope 4 fits in, with area $`W^2/4`$. ∎

**Lemma 6 (gauge).** Put $`K_r=(I+r\tilde UE)M_r`$, so $`M_r=(I-r\tilde UE)K_r`$. Let $`\Phi_r`$ be the solution for $`\bar u`$ with $`\Phi_r(-x)=I`$ and $`\kappa_r=\Phi_r^{-1}K_r`$. Then

```math
\kappa_r'=X_r\kappa_r,\qquad X_r=r^2\tilde U\,\tilde Z_r-r^3\tilde U^2\tilde E_r,\qquad \tilde Z_r=\Phi_r^{-1}Z\Phi_r,\quad\tilde E_r=\Phi_r^{-1}E\Phi_r .
```

The first rows of $`M_r`$ and $`K_r`$ agree at all times. $`M_r=K_r`$ at stage ends and at $`t`$. With $`\bar S=\Phi\Phi^\top`$, $`\|\tilde Z_r\|=|\bar S_{12}|+\sqrt{1+\bar S_{12}^2}`$ and $`\|\tilde E_r\|=\bar S_{11}`$.

*Proof.* $`E^2=0`$, so $`(I-r\tilde UE)^{-1}=I+r\tilde UE`$. Insert $`M=(I-r\tilde UE)K`$ and $`u=\bar u+\tilde U'`$ into the equation. The term $`-r\tilde U'EK`$ appears on both sides, since $`E(I-r\tilde UE)=E`$. What remains is
$`K'=r(I+r\tilde UE)(A_0-\bar uE)(I-r\tilde UE)K=r\big[A_0-\bar uE+r\tilde U(EA_0-A_0E)-r^2\tilde U^2EA_0E\big]K`$. Here $`EA_0-A_0E=\mathrm{diag}(-1,1)=Z`$ and $`EA_0E=E`$. Conjugation with $`\Phi`$ gives the equation for $`\kappa`$.
$`E`$ acts only on the second row, which gives the statement on first rows. $`\tilde U=0`$ at stage ends and at $`t`$.
For 
```math
\Phi=\begin{pmatrix}a&b\\c&d\end{pmatrix}
```
 with determinant 1 we have 
```math
\tilde Z=\begin{pmatrix}-ad-bc&-2bd\\2ac&ad+bc\end{pmatrix}.
```
Its determinant is $`-1`$, so its singular values are $`\sigma\ge1`$ and $`1/\sigma`$, and
$`(\sigma-1/\sigma)^2=|\tilde Z|^2-2=2(ad+bc)^2+4b^2d^2+4a^2c^2-2`$. With $`(ad+bc)^2=1+4abcd`$ this equals $`4(ac+bd)^2=4\bar S_{12}^2`$. So $`\sigma=|\bar S_{12}|+\sqrt{1+\bar S_{12}^2}`$.

```math
\tilde E=\begin{pmatrix}-ab&-b^2\\a^2&ab\end{pmatrix}
```
 has rank one and norm $`a^2+b^2=\bar S_{11}`$. ∎

## 5. The rearrangement inequality

Fix $`t`$ and the switches $`z=(z_1,\dots,z_k)`$ of $`\bar u`$. Let $`V_{bb}(t,z)`$ be the value of $`V(t)`$ for the control $`\bar u`$. Fix a level $`L\in(0,1]`$ and put $`W=\sqrt{2L}`$ and

```math
\zeta(s)=\max_r\Big(r^2\|\tilde Z_r(s)\|+Wr^3\|\tilde E_r(s)\|\Big),\qquad \beta=\int_0^t2\zeta w\,ds .
```

The mode $`r=1`$ gives $`\zeta\ge1`$. By Lemma 5, $`\beta\ge2\int w\ge W_u^2/2`$ for the maximum $`W_u`$ of $`w`$. So $`\beta\le L`$ implies $`w\le W`$.
Let $`\Lambda_r(s)`$ be the symmetric matrix with $`dV=\mathrm{tr}(\Lambda_r(t)\,dS_r(t))`$ at the state of $`\bar u`$, pulled back by $`\Lambda_r(s)=\Psi^\top\Lambda_r(t)\Psi`$ with $`\Psi=\Phi_r(t)\Phi_r(s)^{-1}`$. Put

```math
\chi=\sum_r2r^2(\Lambda_{r,22}\bar S_{r,22}-\Lambda_{r,11}\bar S_{r,11}),\qquad \omega=-\sum_r2r^3(\Lambda_{r,12}\bar S_{r,11}+\Lambda_{r,22}\bar S_{r,12}).
```

**Lemma 7.** Let $`\beta\le L\le 1`$. Let $`c,K,g,q\ge0`$ be numbers with the following properties.

1. For each switch $`z_i`$ and each direction (left or right, up to the end of the stage), and for each $`l`$ up to the length of that part,
   $`\int(\sigma_i\chi-w_+\omega^-)\,ds\ge c\int2\zeta\,ds`$, both integrals over the part within distance $`l`$ of $`z_i`$. Here $`\sigma_i=-1,1,-1`$ on the stages 1, 2, 3, $`\omega^-=\max(-\omega,0)`$, and $`w_+(s)`$ is any upper bound of $`w(s)`$.
2. $`|k(s,s')|\le4K\zeta(s)\zeta(s')`$ for $`s\ge s'`$, where $`k`$ is the second order kernel defined in the proof.
3. There are real $`\lambda_1,\lambda_2`$ with $`|\hat\Lambda|\le g`$ and $`\|\hat Q\|\le q`$, where $`\hat\Lambda=(\Lambda_r(-x)+\lambda_rI)_r`$ and $`\hat Q`$ is the quadratic form $`Q+\sum_r\lambda_r(\delta_{r,11}\delta_{r,22}-\delta_{r,12}^2)`$ defined in the proof.

Then $`V(t)\ge V_{bb}(t,z)+f(\beta)`$ with $`f(\beta)=c\beta-\tfrac K2\beta^2-(1+\beta)\beta^3(\tfrac g3+4q)`$. The function $`f`$ is concave on $`[0,\infty)`$ and $`f(0)=0`$.

One may take $`w_+(s)=\min\big(W,\ L/\big|\int_{z_i}^s2\zeta\big|\big)`$.

*Proof.* Put $`\tilde S_r=\kappa_r\kappa_r^\top`$, so $`S_r(t)=\Phi_r(t)\tilde S_r(t)\Phi_r(t)^\top`$ and $`\tilde S_r(-x)=I`$. For a $`2\times2`$ matrix $`X`$ let $`\mathcal L_XS=XS+SX^\top`$. Then $`\tilde S'=\mathcal L_{X}\tilde S`$, and
$`\tilde S(t)=I+\sum_{n\ge1}D_n`$ with $`D_n=\int_{s_1\gt \dots\gt s_n}\mathcal L_{X(s_1)}\cdots\mathcal L_{X(s_n)}I`$. We have $`|\mathcal L_XS|\le2\|X\||S|`$ and $`\|X_r(s)\|\le\zeta(s)w(s)`$ because $`w\le W`$. The pair $`(I,I)`$ has norm 2. So
$`|D_n|\le2\beta^n/n!`$ for the pair of both modes.

$`V`$ is a quadratic polynomial in $`\delta=\tilde S(t)-I`$. Its linear part is $`\sum_r\mathrm{tr}(\Lambda_r(-x)\delta_r)`$. Let $`Q`$ be its quadratic part. So $`V=V_{bb}+\sum\mathrm{tr}(\Lambda_r(-x)\delta_r)+Q(\delta,\delta)`$.

*First order.* $`\mathrm{tr}(\Lambda(-x)\mathcal L_{X(s)}I)=\mathrm{tr}(\Lambda(s)(Y\bar S+\bar SY^\top))`$ with $`Y=r^2\tilde UZ-r^3\tilde U^2E`$ and $`\Lambda,\bar S`$ at $`s`$. Since $`Z\bar S+\bar SZ=\mathrm{diag}(-2\bar S_{11},2\bar S_{22})`$ and

```math
E\bar S+\bar SE^\top=\begin{pmatrix}0&\bar S_{11}\\\bar S_{11}&2\bar S_{12}\end{pmatrix},
```
the first order term is $`\int(\tilde U\chi+\tilde U^2\omega)=\int(w\sigma\chi+w^2\omega)\ge\int w(\sigma\chi-w_+\omega^-)`$.
On each side of $`z_i`$ the function $`w`$ is nonincreasing with the distance from $`z_i`$. It is therefore an average of indicator functions of the parts in property 1 (layer cake formula). Hence the first order term is at least $`c\int2\zeta w=c\beta`$.

*Second order.* The terms with two factors $`X`$ are $`\int_{s\gt s'}\tilde U(s)\tilde U(s')k(s,s')`$ with
$`k(s,s')=\mathrm{tr}(\Lambda(-x)\mathcal L_{x(s)}\mathcal L_{x(s')}I)+2Q(\mathcal L_{x(s)}I,\mathcal L_{x(s')}I)`$ and $`x(s)=r^2\tilde Z-r^3\tilde U(s)\tilde E`$. By property 2 their sum is at least $`-K\int_{s\gt s'}2\zeta w\,2\zeta'w'=-K\beta^2/2`$.

*Higher order.* $`\det\tilde S_r(t)=1`$, so one may add $`\sum_r\lambda_r(\det\tilde S_r-1)`$ to $`V`$ without any change. As $`\det(I+\delta)-1=\mathrm{tr}\,\delta+\delta_{11}\delta_{22}-\delta_{12}^2`$, this replaces $`\Lambda(-x)`$ and $`Q`$ by $`\hat\Lambda`$ and $`\hat Q`$.
If $`X`$ is replaced by $`\varepsilon X`$ the determinant is still 1. So the added terms vanish at each order in $`X`$ separately, and the first and second order terms are the same as before. The terms of order at least 3 are
$`\mathrm{tr}(\hat\Lambda\sum_{n\ge3}D_n)`$ and $`\sum_{m+n\ge3}\hat Q(D_m,D_n)`$. Their absolute values are at most
$`2g(e^\beta-1-\beta-\beta^2/2)`$ and $`4q((e^\beta-1)^2-\beta^2)`$. For $`0\le\beta\le1`$ the first bracket is $`\frac{\beta^3}6(1+\frac\beta4+\frac{\beta^2}{20}+\dots)\le\frac{\beta^3}6(1+\beta)`$. The second bracket is
$`\sum_{n\ge3}(2^n-2)\beta^n/n!=\beta^3\big(1+\frac7{12}\beta+\frac14\beta^2+\frac{31}{360}\beta^3+\dots\big)\le\beta^3(1+\beta)`$, because the coefficients from $`\beta^2`$ on add up to less than $`5/12`$. This gives $`f`$.

*Concavity.* $`-\beta^2`$, $`-\beta^3`$ and $`-\beta^4`$ are concave on $`[0,\infty)`$.

*The bound $`w_+`$.* $`w\le W`$ was shown above. Since $`w`$ is monotone away from $`z_i`$, $`w(s)\big|\int_{z_i}^s2\zeta\big|\le\int2\zeta w\le\beta\le L`$. ∎

**How the constants are computed** (function `margin`). Each part of property 1 is cut into 24 equal cells, outward from $`z_i`$. Let $`h_j`$ be a lower bound of $`\sigma\chi-w_+\omega^-`$ and $`\zeta_j`$ an upper bound of $`\zeta`$ on cell $`j`$. Then $`c`$ is a lower bound of the
minimum over $`j`$ of $`\sum_{i\le j}h_i/\sum_{i\le j}\zeta_i\cdot\frac12`$. This is enough for all $`l`$: for given $`c`$ the difference $`\sum_{i\lt j}(h_i-2c\zeta_i)+\theta(h_j-2c\zeta_j)`$ is affine in the used fraction $`\theta`$ of cell $`j`$, so it is nonnegative if it is so for $`\theta=0`$ and $`\theta=1`$.
(The program divides by an upper bound of $`\sum2\zeta_i`$, which gives a lower bound of the quotient only when the quotient is positive. If it is not positive, the program sets $`c=-\infty`$ and the cell is rejected.) In $`w_+`$ the integral is replaced by a lower bound from the cells strictly between $`z_i`$ and the current cell.
For $`K`$ the parts are cut into 10 cells. $`k(s,s')`$ is affine in $`\tilde U(s)`$ and in $`\tilde U(s')`$ separately, and $`\tilde U\in\sigma[0,W]`$. So the largest $`|k|`$ is attained at the four corners. The program takes the maximum over all pairs of cells with $`s`$ in the same or a later cell than $`s'`$, and divides by
a lower bound of $`4\zeta\zeta'`$ that uses only the mode $`r=1`$. $`\hat Q`$ is written in the orthonormal coordinates $`(\delta_{11},\sqrt2\delta_{12},\delta_{22})`$, and $`\|\hat Q\|`$ is bounded by $`\|(\hat Q)^8\|_\infty^{1/8}`$, with the largest absolute row sum. Any $`\lambda_r`$ is allowed. The program uses the least squares choice.
All these quantities are enclosed for all $`(t,z)`$ in a box, with Taylor expansions of order 2 (section 10).

## 6. Confinement

For $`t\in[D,T_H]`$ let $`z^t`$, $`w^t`$, $`\beta^t`$ be the quantities of sections 4 and 5 for the restriction of $`u`$ to $`[0,t]`$.

**Lemma 8.** (a) While the number of stages is fixed, the switches of the completed stages do not depend on $`t`$, and the last switch $`z_k^t`$ is nondecreasing with $`z_k^{t'}-z_k^t\le t'-t`$ for $`t\lt t'`$. $`\beta^t`$ is continuous in $`t`$.
(b) For $`D\le\tau\le t`$, $`V_{bb}(t,z)\ge V_{bb}(\tau,z\wedge\tau)`$, where $`(z\wedge\tau)_i=\min(z_i,\tau)`$.

*Proof.* (a) The last switch is $`\alpha+\frac14\int_\alpha^tu`$ or $`t-\frac14\int_\alpha^tu`$. Both grow with a rate between 0 and 1. $`w^t`$ and $`\zeta`$ depend continuously on $`t`$ and $`z^t`$, uniformly in $`s`$. (b) The control $`\bar u`$ on $`[0,\tau]`$ has the switches $`z\wedge\tau`$. Apply Lemma 3 to $`\bar u`$. ∎

The file `certificate.json` lists 539 time cells. Cell $`i`$ consists of a time interval $`[a_i,b_i]`$ with $`a_{i+1}=b_i`$, $`a_1=D`$ and last end $`T_E=1.9`$, a number $`k`$ of stages, a box $`R_i`$ and a smaller box $`R_i'`$ for $`z`$, a level $`L_i`$, and a reference time $`\tau\in[D,a_i]`$ with a number $`b\ge0`$.

**Lemma 9 (confinement, claim 2).** Let $`V(t)\le0`$ on $`[D,T_H]`$. Then at $`t=T_E=1.9`$ the control satisfies $`\beta\lt \beta_E=0.0004`$ (with $`W=\sqrt{2\cdot0.006}`$ in $`\zeta`$) and
$`z\in R_E=[0.35646,0.35841]\times[1.48085,1.48503]\times[1.83678,1.84410]`$.

*Proof.* The program checks the following.

- (i) Start. On $`[0,D]`$ we have $`w\le4D`$. So $`\beta^D\le2\zeta_{\max}\cdot4D\cdot D\lt 2.1\cdot10^{-5}\lt L_1`$. The box $`R_1`$ contains $`[0,b_1]`$.
- (ii) Gluing. For consecutive cells with the same $`k`$: $`R_{i+1}`$ contains $`R_i'`$ in the completed switches, and in the last switch it contains $`[\min R_i',\min(\max R_i'+b_{i+1}-a_{i+1},\,b_{i+1})]`$. Also $`L_{i+1}\le L_i`$.
- (iii) Reference values. $`V_{bb}(\tau,z\wedge\tau)\ge-b`$ for all $`z\in R_i`$.
- (iv) Levels. For all $`t\in[a_i,b_i]`$ and $`z\in R_i`$ the constants of Lemma 7 with $`L=L_i`$ give $`f(L_i)\gt 0`$ and $`f(L_i)\gt -V_{bb}(t,z)`$. In place of $`-V_{bb}(t,z)`$ the program also accepts $`b`$, which is an upper bound of it by (iii) and Lemma 8(b) for the switches that occur.
- (v) Boxes. $`V_{bb}(b_i,z)\gt 0`$ for all $`z\in R_i\setminus R_i'`$.
- (vi) Lower levels. When $`L_{i+1}\lt L_i`$, and at the last cell with $`\beta_E`$ in place of $`L_{i+1}`$: at $`t=b_i`$ and for all $`z\in R_i'`$ the same constants (for $`L=L_i`$, in the same computation cell) give $`f\gt -V_{bb}`$ at both $`L_{i+1}`$ and $`L_i`$.
- (vii) Changes of the number of stages at $`t=1.14`$ and $`t=1.745`$, see section 7.

Claim: for each $`i`$ and $`t\in[a_i,b_i]`$, $`z^t\in R_i`$ and $`\beta^t\lt L_i`$. For $`t=a_1`$ this is (i). Suppose it holds at $`a_i`$. By Lemma 8(a) and (ii), applied from the previous cell, $`z^t`$ stays in $`R_i`$ on the whole cell.
If $`\beta^t\lt L_i`$ failed somewhere, there would be a first $`t`$ with $`\beta^t=L_i`$ by continuity. Lemma 7 then gives $`0\ge V(t)\ge V_{bb}(t,z^t)+f(L_i)\gt 0`$ by (iv), a contradiction. At $`t=b_i`$, concavity with $`f(0)=0`$ and $`f(L_i)\gt 0`$ gives $`f(\beta)\ge0`$, so $`V_{bb}(b_i,z)\le0`$, and $`z\in R_i'`$ by (v).
If $`L_{i+1}\lt L_i`$, then (vi) and concavity give $`f\gt -V_{bb}`$ on all of $`[L_{i+1},L_i]`$, so $`\beta^{b_i}`$ is not in this interval and $`\beta^{b_i}\lt L_{i+1}`$. When $`L`$ is replaced by a smaller level, $`\zeta`$ and $`\beta`$ do not grow. So the claim holds at $`a_{i+1}`$.
Section 7 treats the changes of stages. At the last cell (v) and (vi) give the statement of the lemma. ∎

The levels are 0.01 for one stage, 0.01 and later 0.005 for two stages, and 0.006 for three stages. The increase from 0.005 to 0.006 happens only at a change of stages, where the new $`\beta`$ is estimated with the new $`\zeta`$.

## 7. Change of the number of stages

Let the number of stages grow from $`k`$ to $`k+1`$ at time $`t_*\gt B`$, where $`B=B_k`$. Before the change the last stage is $`[\alpha,t_*]`$ with switch $`z_k\lt B`$. After it there are the stages $`[\alpha,B]`$ and $`[B,t_*]`$. Primes denote the new quantities. $`L`$ and $`L'`$ are the old and the new level, $`W=\sqrt{2L}`$ and $`W'=\sqrt{2L'}`$.

**Lemma 10.** Let $`m=w(B)`$. Then $`z_k'=z_k-m/4`$ and $`z_{k+1}'=t_*-m/4`$. On $`[\alpha,B]`$ we have $`w'\le w`$, and on $`[B,t_*]`$ we have $`w'\le m`$. Moreover $`m\int_{z_k}^B2\zeta\,ds\le\beta`$.

*Proof.* Let first $`k=1`$ (order 4, 0). On $`[B,t_*]`$ $`\bar u=0`$, so $`m=-\tilde U(B)=\int_B^{t_*}u`$. The mass on $`[\alpha,B]`$ drops by $`m`$, so $`z_1'=z_1-m/4`$. The new stage has order 0, 4, so its switch is $`t_*-m/4`$.
Before $`z_1'`$ nothing changes and $`w'=w`$. For $`s\ge z_1`$, $`w'(s)=\int_s^Bu=w(s)-m`$. For $`z_1'\le s\le z_1`$, $`w'(s)=\int_s^Bu`$ and $`w(s)=\int_\alpha^s(4-u)`$, so $`w(s)-w'(s)=4(s-\alpha)-\int_\alpha^Bu=4(s-z_1')\ge0`$.
On the new stage the total mass is $`m`$ and $`w'`$ is, before the switch, $`\int_B^su\le m`$. After the switch it is nonincreasing by Lemma 5. So $`w'\le m`$. Finally $`w`$ is nonincreasing on $`[z_1,B]`$, so $`m\int_{z_1}^B2\zeta\le\int2\zeta w\le\beta`$.
For $`k=2`$ (order 0, 4) replace $`u`$ by $`4-u`$. Then the same computation applies, with $`m=\int_B^{t_*}(4-u)`$. ∎

**Use.** At $`t_*`$ the program first shows, as in (vi), that $`\beta\notin[\beta_0,L]`$, so $`\beta\lt \beta_0`$, with $`\beta_0=0.0066`$ at $`t_*=1.14`$ and $`\beta_0=0.0035`$ at $`t_*=1.745`$. Lemma 10 with a lower bound of $`\int_{z_k}^B2\zeta`$ bounds $`m`$, and so the shift $`m/4`$. It is at most 0.000836 and 0.001193, below the
stored allowances 0.0009 and 0.0015 that enter the gluing test for the box after the change. That test also uses that $`z_{k+1}'\in[t_*-m/4,t_*]`$ at the change and that it grows with rate at most 1 later. For the new $`\beta`$,

```math
\beta'\le\rho\,\beta_0+m\,(t_*-B)\,2\sup_{[B,t_*]}\zeta',\qquad \rho\ge\sup_{[0,B]}\zeta'/\zeta .
```

On $`[0,z_k']`$ the controls $`\bar u`$ and $`\bar u'`$ agree, so $`\zeta'/\zeta\le\max(1,W'/W)`$. On $`[z_k',z_k]`$ and on $`[z_k,B]`$ the program divides an upper bound of $`\zeta'`$ by a lower bound of $`\zeta`$, where both switches range over the box $`[z_k-1.01\,m/4,\,z_k]`$ of possible values, and on the first interval both pieces of the control are allowed.
The result is $`\beta'\le0.008107\lt 0.01`$ and $`\beta'\le0.004399\lt 0.006`$. So the claim in the proof of Lemma 9 holds at the start of the next cell. The program also checks $`z_k\lt B\lt t_*`$.

## 8. The switching function has exactly three zeros

Let $`u`$ be a minimizer, extended by 1 as in Lemma 4, and let $`z=(z_1,z_2,z_3)`$, $`\bar u`$, $`\Phi_r`$, $`\kappa_r`$ belong to $`t=T_E=1.9`$. By Lemma 3, $`T_{\min}\gt 2.392\gt T_E`$. By Lemma 9, $`z\in R_E`$ and $`\beta\lt \beta_E`$. Put $`\omega=\sqrt{\beta_E/4}=0.01`$. Let $`\varphi=c\cdot g`$ be the function of Lemma 2.

**Lemma 11 (claim 3).** $`u=4`$ on $`[0,z_1)`$, $`u=0`$ on $`(z_1,z_2)`$, $`u=4`$ on $`(z_2,z_3)`$ and $`u=0`$ on $`(z_3,T_{\min}]`$, almost everywhere.

*Proof.* *Step 1. $`\varphi`$ has a zero $`\zeta_i`$ in each $`[z_i-\omega,z_i+\omega]`$.* These windows lie inside the stages $`[0,1]`$, $`[1,1.7]`$, $`[1.7,1.9]`$ (checked). If $`\varphi`$ had no zero there, then by Lemma 2 $`u`$ would be constant, 0 or 4, on the window. On one side of $`z_i`$ then $`|u-\bar u|=4`$ on a length $`\omega`$. Since $`w`$ is monotone there and nonnegative,
$`w\ge4(\omega-|s-z_i|)`$ on this side, so $`\int w\ge2\omega^2`$ and $`\beta\ge2\int w\ge4\omega^2=\beta_E`$, a contradiction.

*Step 2. A formula for $`\varphi`$.* Let $`G(t)`$ be $`g`$ with the true $`M_r`$. By Step 1, $`c\cdot G(\zeta_i)=0`$ for $`i=1,2,3`$. Let $`N`$ be the vector with $`N\cdot v=\det[G(\zeta_1),G(\zeta_2),G(\zeta_3),v]`$, up to a fixed sign. If $`N\cdot G(t)\neq0`$ for some $`t`$, then the three vectors are independent and $`c=\lambda N`$ with $`\lambda\ne0`$.
To enclose $`G`$ we use Lemma 6. The first row of $`M_r(t)`$ is the first row of $`\Phi_r(t)\kappa_r(t)`$, and $`\|\kappa_r-I\|\le e^{\int\|X_r\|}-1\le e^{\beta_E/2}-1`$. The second row of $`M_r`$ is that of $`(I-r\tilde UE)\Phi_r\kappa_r`$ with $`|\tilde U|\le\sqrt{2\beta_E}`$.
The point $`\zeta_i`$ is $`z_i+e`$ with $`|e|\le\omega`$, and both signs of $`e`$ are treated separately because $`\bar u`$ jumps at $`z_i`$. For $`t\in[T_E,T_H]`$ the enclosure uses $`\bar u=u=0`$ and constant $`\kappa_r`$, which is right as long as $`u=0`$ on $`[T_E,t]`$.
From $`p_r'=r\cdot(\text{second row})`$ one gets $`g'`$ in the same way.

*Step 3. Signs.* With $`\delta=0.04\gt \omega`$ the program proves for all $`z\in R_E`$ and all errors in Step 2, with one fixed sign of $`N`$:
$`N\cdot G\gt 0.003`$ on $`[0,z_1-\delta]`$ and on $`[z_2+\delta,z_3-\delta]`$, $`N\cdot G\lt -0.003`$ on $`[z_1+\delta,z_2-\delta]`$ and on $`[z_3+\delta,T_H]`$, and $`N\cdot G'\lt -0.4`$, $`\gt 0.4`$, $`\lt -0.4`$ on the $`\delta`$-neighbourhoods of $`z_1,z_2,z_3`$. On $`[T_E,T_H]`$ this is a statement on the continuation with $`u=0`$.
So on $`[0,T_E]`$ the function $`N\cdot G`$ has exactly the zeros $`\zeta_1,\zeta_2,\zeta_3`$, and it changes sign at each of them. By Lemma 2, $`u`$ is $`4,0,4,0`$ on the four intervals of $`[0,T_E]`$ if $`\lambda\gt 0`$ and $`0,4,0,4`$ if $`\lambda\lt 0`$.

*Step 4. The sign of $`\lambda`$.* If $`\lambda\lt 0`$ then $`u=0`$ on $`[0,\zeta_1)`$ with $`\zeta_1\ge z_1-\omega\gt 0.346`$, and $`\bar u=4`$ on $`[0,z_1]`$. So $`w(s)=4s`$ on $`[0,0.346]`$ and $`\beta\ge2\int w\gt 0.47\gt \beta_E`$, a contradiction. So $`\lambda\gt 0`$.

*Step 5. After $`T_E`$.* Let $`t_1\le T_{\min}`$ be the largest time such that $`u=0`$ almost everywhere on $`[T_E,t_1]`$. On $`[T_E,t_1]`$ the enclosure of Step 2 is valid, and $`\varphi\le-0.003\lambda\lt 0`$. By continuity $`\varphi\lt 0`$ a little beyond $`t_1`$, and Lemma 2 gives $`u=0`$ there, unless $`t_1=T_{\min}`$. So $`t_1=T_{\min}`$.

*Step 6. $`\zeta_i=z_i`$.* Each stage contains exactly one $`\zeta_i`$, and $`u`$ takes there the values of $`\bar u`$ in the same order. Since the masses agree, the switches agree. ∎

## 9. End of the proof

By Lemma 11 a minimizer is given by three switches $`z\in R_E`$ and its end time $`T_{\min}\in(2.392,T_*]`$. Lemma 4 at $`t=2.392\lt T_{\min}`$ gives $`V_{bb}(2.392,z)=V(2.392)\le0`$. Claim 4 proves $`V_{bb}(2.392,z)\gt 0`$ for all $`z\in R_E\setminus X`$ with
$`X=[0.35685,0.35786]\times[1.48168,1.48391]\times[1.83859,1.84166]`$ (printed with outward rounding). So $`z\in X`$.

Let $`F(z,T)\in\mathbb R^4`$ be the pair $`((S_{11}-S_{22})/2,S_{12})`$ of both modes at time $`T`$ for the control $`4,0,4,0`$ with switches $`z`$. $`F`$ is smooth on the convex box $`X\times[2.392,T_H]`$. Claim 4 encloses its Jacobian matrix $`J`$ over this box and finds a matrix $`C`$ with $`\|I-CJ\|_\infty\le0.275\lt 1`$ for every $`J`$ in the enclosure.
For two points $`v,v'`$ of the box, $`F(v)-F(v')=\bar J(v-v')`$, where $`\bar J=\int_0^1DF(v'+\theta(v-v'))d\theta`$ lies in the enclosure, which is an interval matrix and so convex. As $`C\bar J`$ is invertible, $`F`$ is injective on the box. So $`F`$ has at most one zero there.

*The reference is a zero.* Let 
```math
R=\begin{pmatrix}0&1\\1&0\end{pmatrix}.
```
Each factor $`X(s),Y(s)`$ is a $`2\times2`$ matrix with equal diagonal entries, and for such a matrix $`RA^\top R=A`$. So a palindromic product $`M`$ also satisfies $`RM^\top R=M`$, which says $`m_{11}=m_{22}`$. If also $`m_{12}+m_{21}=0`$, then $`MM^\top`$ has the off-diagonal entry $`m_{11}(m_{21}+m_{12})=0`$ and equal
diagonal entries. As $`\det MM^\top=1`$, $`MM^\top=I`$. So recovery of $`X(x)Y(a)X(b)Y(a)X(x)`$ follows from the two equations $`m_{12}+m_{21}=0`$ in $`(a,b)`$. Claim 4 applies the interval Newton (Krawczyk) test to them on a square of half width $`10^{-25}`$, with 50 digit intervals. The Krawczyk image lies strictly inside the square, so there is exactly one solution in it. The square lies within $`10^{-11}`$ of the values in
the question. The enclosures give $`2.39289784625628\lt T_*\lt 2.39289784625629`$, $`2.392\lt T_*\lt T_H`$ and $`(a,a+b,2a+b)\in X`$.

So $`(a,a+b,2a+b,T_*)`$ and $`(z,T_{\min})`$ are zeros of $`F`$ in the same box. They are equal. Hence $`T_{\min}=T_*`$, and every minimizer is the reference control almost everywhere. ∎

(There is no circle in the use of $`T_*\lt T_H`$ in Lemma 4. It only needs the existence of the reference recovery and the bound for its time, which are proved in the last paragraph without the earlier sections.)

## 10. The arithmetic of the checker

*Claim 1* uses rational numbers only. The Krawczyk test in claim 4 uses the interval type of mpmath with 50 digits.

*Assumptions.* The double precision part uses only $`+,-,\times,/`$ and square roots, and assumes that they are rounded as IEEE 754 prescribes. No sine, cosine, exponential or power from a library enters the proof.

*Balls.* All other real quantities of claims 2 and 3, and the first two parts of claim 4, are stored as a centre and a radius in double precision. Let $`\epsilon=2^{-52}`$. A double precision operation has a relative error of at most $`\epsilon/2`$. Each sum or product gets the exact radius formula, multiplied by $`1+4\epsilon`$ or $`1+8\epsilon`$ for the rounding of the radius, plus $`\epsilon`$ times the absolute value of the new
centre, plus $`10^{-300}`$ against underflow. A division $`a/b`$ with $`b\gt 0`$ uses $`|a/b-a_c/b_c|\le(\rho_a+|a_c/b_c|\rho_b)/\min b`$. For products of $`n\times n`$ matrices the rounding error of the centre is at most $`(n+2)\epsilon\,|A||B|`$ entrywise.

*Sine and cosine.* The program computes them itself (function `sincos`), for $`|x|\le10^5`$. Put $`\eta=\epsilon/2`$. Let $`A`$ be $`\pi/2`$ rounded down to a multiple of $`2^{-32}`$ and $`B`$ the double next to $`\pi/2-A`$. The program checks with 50 digit intervals that $`|\pi/2-A-B|\lt 2^{-85}`$ and $`|B|\lt 2^{-32}`$.
Let $`k`$ be the integer next to the computed value of $`2x/\pi`$, so $`|k|\lt 2^{17}`$. The product $`kA`$ is exact (at most 50 bits). For $`k\ne0`$ both $`x`$ and $`kA`$ are multiples of $`2^{-53}`$, and their difference is below 1, so $`x-kA`$ is exact as well. For $`k=0`$ this is trivial. So $`y=(x-kA)-kB`$ differs from $`x-k\pi/2`$ by at most $`0.7855\,\eta`$ from the last subtraction, plus
less than $`10^{-3}\eta`$ from the product $`kB`$ and from the remainder of $`\pi/2`$. The program checks $`|y|\lt 0.7855`$.
Then $`\sin y=y(1+zs_1)`$ and $`\cos y=1+zc_1`$ with $`z=y^2\lt 0.6171`$, where $`s_1`$ and $`c_1`$ are the Taylor sums with ten terms, computed by the Horner rule $`q_i=a_i+zq_{i+1}`$. The series alternate with decreasing terms, so $`|q_i|\le|a_i|`$ and the truncation error is below $`10^{-20}`$.
If $`e_i`$ is the error of $`q_i`$, then to first order $`e_i\le\eta(|a_i|+|q_i|)+z(2\eta|q_{i+1}|+e_{i+1})`$, where the first $`|a_i|`$ is the rounding of the coefficient and drops out for the exact values $`1`$ and $`1/2`$.
For the sine this gives $`e_2\le0.018\eta`$, $`e_1\le0.36\eta`$, $`e_0\le1.43\eta`$, and the error of $`y(1+zs_1)`$ is at most $`0.7855\cdot1.43\eta+0.71\eta\lt 1.84\eta`$. For the cosine $`e_2\le0.09\eta`$, $`e_1\le0.61\eta`$, $`e_0\le2.0\eta`$. Terms of second order in $`\eta`$ are below $`10^{-14}\eta`$.
Together with the error of the argument the total is below $`3\eta=1.5\epsilon`$, so below $`2\epsilon`$. The other quadrants only exchange the two values and their signs. The radius of the ball is the radius of the argument plus $`8\epsilon`$, which leaves a factor of more than 4. In the comparison with 50 digit values in claim 5 the largest error is below $`\epsilon`$.

*Other functions.* The eighth root is three square roots. $`e^{\beta/2}-1`$ is replaced by the upper bound $`\beta/2+\beta^2/4`$, valid for $`0\le\beta\le2`$ because $`e^v-1\le v+v^2`$ on $`[0,1]`$.

*Taylor expansions.* A function on a box is stored by its value and gradient at the centre and an enclosure of its second derivatives over the whole box. If $`h_i`$ are the half widths, the value lies within $`\sum|\partial_if|h_i+\sum_{i\lt j}|\partial_{ij}f|h_ih_j+\frac12\sum|\partial_{ii}f|h_i^2`$ of the centre value. The product and chain rules for second derivatives use enclosures of values and gradients over the box.

*Decimals.* The levels, the thresholds and the times 1.14, 1.745 and 1.9 are stored as doubles, which differ from the printed decimals by a relative error below $`2\cdot10^{-16}`$. For the times this is covered by the padding below. The tests of $`\beta_E`$, of the thresholds $`\beta_0`$, of the lowered level and of the bounds 0.003, 0.4, 0.04 and $`2.1\cdot10^{-5}`$ are done with a relative slack of $`10^{-9}`$ on the safe side, so they hold for the printed decimals.

*Times and boxes.* Stored end points are doubles. Each box is padded by $`4\cdot10^{-15}`$. The rounding of a centre is below $`5\cdot10^{-16}`$, and the gluing test allows a deficit of $`2\cdot10^{-15}`$. The sum is below the padding. The cells of the integration variable are padded by $`2\epsilon`$ (their end points in $`[0,1]`$ have errors below $`\epsilon`$).

*Knots of $`P`$.* A time cell lies in one polynomial piece up to $`3\cdot10^{-15}`$. In the padded part, or when a knot is rounded, the true $`P`$ can belong to the next piece. Both polynomials agree at the knot. So they differ by at most the distance times $`2\sup|P'|`$. The distance is below $`10^{-14}`$, and the program adds $`2\cdot10^{-14}\max|P'|`$ entrywise to the radius of $`P`$, with the maximum over all Bernstein coefficients of $`P'`$ and all pieces. The variation of $`P''`$ on a cell is bounded by the largest Bernstein
coefficient of $`P'''`$, times the half width, with a factor 1.0001 for rounding and padding.

*Sums over cells.* The factors $`1\pm10^{-9}`$ in the computation of $`c`$, $`w_+`$ and $`m`$ cover the rounding of sums of at most 240 terms, which is below $`10^{-13}`$ relative to the sum of the absolute values. They are applied to each term by its absolute value, so cancellation does no harm. Lower bounds are multiplied by $`1-10^{-9}`$ and upper bounds by $`1+10^{-9}`$.

*What the check does not do.* It does not search. The builder of the certificate (`src/build_certificate.py`) chose the cells, and the checker proves the inequalities on them. It subdivides boxes where an enclosure is too wide, and reports FAIL if a fixed budget is exceeded.

*Claim 5* is a test and not part of the proof. For a random time cell it draws switches in the small box, moves equal masses between the two sides of each switch in at least 240 time steps, integrates both controls with separate code, and compares $`V(u)-V_{bb}`$ with the bound $`f(\beta)`$ of Lemma 7. Draws with $`u`$ outside $`[0,4]`$ or $`\beta`$ outside $`[10^{-7},L)`$ are skipped.

## 11. What is proved for which hypotheses

The theorem is for the stated numbers $`x=5529/10000`$, $`r\in\{1,4/15\}`$ and the bound $`0\le u\le4`$, for controls that are measurable and common to both modes. Other ratios, other intensities, imperfect gates or noise are not covered.
