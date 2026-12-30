# Spin coherent states minimise the negative volume of the spherical Wigner function at spin 3

## 1. Statement

Notation is that of the problem. For a unit vector $`\psi\in\mathbb C^7`$ let
$`H(\psi)=\max_{\mathbf n}|\langle 3;\mathbf n|\psi\rangle|^2`$ be the maximum of its Husimi function. Thus $`0\lt H\le 1`$, and $`H(\psi)=1`$
exactly when $`\psi`$ is a spin coherent state. Write $`\delta_0=\delta(|3\rangle)`$.

**Theorem.** For every unit vector $`\psi\in\mathbb C^7`$

```math
\delta(\psi)\ \ge\ \delta_0+\tfrac{3}{20}\,\bigl(1-H(\psi)\bigr),\qquad 0.00311284218044\lt \delta_0\lt 0.00311284218045 .
```

In particular $`\delta(\psi)\ge\delta(|3\rangle)`$ for every pure state, with equality if and only if $`\psi`$ is a spin coherent state.
The constant $`3/20`$ cannot be replaced by $`0.1595`$.

The proof is computer-assisted. Sections 2 to 6 reduce the theorem to finitely many inequalities. The program `verify.py` proves these
with rigorous error bounds (Section 7). Its floating-point choices (which region, which point) never need to be trusted, only its final inequalities.

## 2. The kernel

Index the basis by $`a=3-m\in\{0,\dots,6\}`$ and write $`\psi=\sum_a c_a|3-a\rangle`$. Let $`x=\cos\theta`$, $`C=\cos(\theta/2)`$, $`S=\sin(\theta/2)`$. With
$`|k;\mathbf n\rangle=e^{-i\varphi J_z}e^{-i\theta J_y}|k\rangle`$ we have $`\langle 3-a|k;\mathbf n\rangle=e^{-i(3-a)\varphi}d_{ak}(\theta)`$ with real $`d_{ak}`$. Hence

```math
W_\psi(x,\varphi)=\sum_{a,b}\overline{c_a}c_b\,e^{-i(b-a)\varphi}G_{ab}(x),\qquad G_{ab}=\sum_k D_k\,d_{ak}d_{bk}. \tag{1}
```

Each $`d_{ak}`$ is a sum of terms $`C^eS^g`$ with $`e+g=6`$ and $`g\equiv a+3-k \pmod 2`$. So for $`b-a`$ even, $`G_{ab}`$ is a polynomial in $`x`$ of degree at most 6.
For $`b-a`$ odd it is $`\sqrt{1-x^2}`$ times a polynomial of degree at most 5 (use $`C^2=(1+x)/2`$, $`S^2=(1-x)/2`$, $`CS=\sqrt{1-x^2}/2`$). The coefficients are
finite sums of products of rationals and square roots of rationals, by Racah's formula for the Clebsch-Gordan coefficients and Wigner's formula for $`d`$.
`verify.py` encloses them in intervals. The measure is $`d\mu=\frac{7}{4\pi}\,dx\,d\varphi`$.

For a vector $`c`$, not necessarily normalised, $`W_c`$ is defined by (1). It is homogeneous of degree 2, and so is $`\int\max(0,-W_c)\,d\mu`$.

**Lemma 1 (signed regions).** For every measurable $`S\subset S^2`$ and every $`c`$, $`\int\max(0,-W_c)\,d\mu\ \ge\ -\int_S W_c\,d\mu`$.

*Proof.* On $`S`$ we have $`\max(0,-W_c)\ge -W_c`$. Off $`S`$ we have $`\max(0,-W_c)\ge0`$. ∎

The region $`S`$ may depend on $`c`$ in any way. This is why regions chosen in floating point give valid bounds.

## 3. Normal form

**Lemma 2.** Let $`\psi`$ be a unit vector. After a rotation, a phase and possibly a complex conjugation of the coefficients, none of which changes $`\delta`$
or $`H`$, we have $`\psi=c_0\,(1,0,v_2,v_3,v_4,v_5,v_6)`$ with $`c_0\gt 0`$ and

(i) $`c_0^2=H(\psi)`$, and $`|\langle3;\mathbf n|(1,0,v)\rangle|^2\le1`$ for every $`\mathbf n`$,
(ii) $`v_2`$ real and $`v_2\ge0`$, $`\operatorname{Re}v_3\ge0`$, $`\operatorname{Im}v_3\ge0`$,
(iii) $`|v_a|^2\le\left[\binom6a(1-\tfrac a6)^{6-a}(\tfrac a6)^a\right]^{-1}`$ for $`a=2,\dots,6`$ (with $`0^0=1`$).

*Proof.* Rotations act on $`\mathbf n`$ and preserve $`d\mu`$, so $`\delta`$ and $`H`$ are invariant. Rotate so that the maximum of the Husimi function is at the north pole.
Then $`|c_0|^2=H(\psi)`$. This is positive, because the coherent states span $`\mathbb C^7`$. Choose the phase with $`c_0\gt 0`$. We have

```math
\langle3;\mathbf n|\psi\rangle=\sum_a\tbinom6a^{1/2}C^{6-a}S^a e^{i(3-a)\varphi}c_a. \tag{2}
```

For small $`\theta`$ its squared modulus is $`c_0^2+\sqrt6\,\theta\,c_0\operatorname{Re}(c_1e^{-i\varphi})+O(\theta^2)`$. The value at $`\theta=0`$ is a maximum, so the linear
term vanishes for every $`\varphi`$, and $`c_1=0`$. Put $`v_a=c_a/c_0`$. Maximality is (i).

A rotation about the $`z`$ axis by $`\alpha`$ followed by a phase multiplies $`v_a`$ by $`e^{ia\alpha}`$. Choose $`\alpha`$ so that $`v_2\ge0`$. The rotation with $`\alpha=\pi`$ keeps $`v_2`$
and changes the sign of $`v_3`$. Complex conjugation of all $`v_a`$ replaces $`W(x,\varphi)`$ by $`W(x,-\varphi)`$ by (1), and the Husimi function likewise by (2). It
preserves $`\delta`$, $`H`$, the position of the maximum and $`v_2`$, and it conjugates $`v_3`$. With these two operations $`v_3`$ can be moved to the closed first quadrant. This is (ii).

For (iii) average (i) over $`\varphi`$. All cross terms vanish, and $`\sum_a\binom6aC^{12-2a}S^{2a}|v_a|^2\le1`$ with $`v_0=1`$, $`v_1=0`$. Keep one term and take $`S^2=a/6`$. ∎

We use nine real coordinates $`u=(v_2,\operatorname{Re}v_3,\operatorname{Im}v_3,\dots,\operatorname{Re}v_6,\operatorname{Im}v_6)`$, and $`y=(1,u)\in\mathbb R^{10}`$. Let $`|u|^2=\sum_a|v_a|^2`$ and

```math
f_c(u)=\int\max(0,-W_{(1,0,v)})\,d\mu-\delta_0(1+|u|^2)-c|u|^2 . \tag{3}
```

**Lemma 3.** If $`f_c(u)\ge0`$ for every $`u`$ that satisfies (i) to (iii), then $`\delta(\psi)\ge\delta_0+c(1-H(\psi))`$ for every unit $`\psi`$. If moreover $`c\gt 0`$, then $`\delta(\psi)=\delta_0`$ only for
coherent states.

*Proof.* Normalisation gives $`c_0^2(1+|u|^2)=1`$, so $`H=1/(1+|u|^2)`$ and $`1-H=|u|^2/(1+|u|^2)`$. Homogeneity gives $`f_c(u)=(1+|u|^2)\,[\delta(\psi)-\delta_0-c(1-H)]`$.
If $`\delta(\psi)=\delta_0`$ and $`c\gt 0`$, then $`H=1`$. By the equality case of the Cauchy-Schwarz inequality $`\psi`$ is a coherent state up to a phase. ∎

By (iii), $`|v_2|,|v_4|\le1.75`$, $`|v_3|\le 229/128`$, $`|v_5|\le 101/64`$, $`|v_6|\le1`$ (exact rational comparison in `verify.py`). So $`u`$ lies in the box
$`B_{out}`$ with these half-widths, restricted by the signs in (ii). Let $`b=2^{-10}`$ and let $`B_0`$ be the box

```math
|v_2|\le b,\quad |\operatorname{Re}v_a|,|\operatorname{Im}v_a|\le b\ (a=3,4),\quad \le\tfrac{3}{16}b\ (a=5),\quad\le\tfrac3{32}b\ (a=6).
```

Section 4 treats $`B_0`$ by calculus. Sections 5 and 6 treat the rest of $`B_{out}`$ by a finite cover.

## 4. The local box

$`W_0:=G_{00}`$ is the coherent Wigner function, a polynomial in $`x`$. Interval bisection proves that it has exactly four zeros in $`[-1,1]`$, all simple,

```math
x_1\approx-0.951098,\quad x_2\approx-0.752903,\quad x_3\approx-0.437244,\quad x_4\approx-0.064466,
```

and that $`W_0\lt 0`$ exactly on $`S_0=(x_1,x_2)\cup(x_3,x_4)`$. So $`W_0'(x_i)`$ has the signs $`-,+,-,+`$. The absolute values are about $`0.0879,0.0295,0.0201,0.0182`$. Put
$`\alpha_a=-\frac72\int_{S_0}G_{aa}\,dx`$. Then $`\delta_0=\alpha_0`$. This gives the enclosure of $`\delta_0`$ in the theorem (Claim 1).

For $`c=(1,0,v)`$ split $`W_c=W_0+L+Q`$ with

```math
L=2\operatorname{Re}\sum_{a=2}^6v_ae^{-ia\varphi}G_{0a}(x),\qquad Q=\sum_{a,b\ge2}\overline{v_a}v_be^{-i(b-a)\varphi}G_{ab}(x).
```

Define $`s_i(\varphi)=-L(x_i,\varphi)/W_0'(x_i)`$. Let $`S_u`$ be the region whose section at azimuth $`\varphi`$ is $`(x_1+s_1,x_2+s_2)\cup(x_3+s_3,x_4+s_4)`$. Let $`r_a=|v_a|`$ and let $`\bar r_a`$ be the maximum
of $`r_a`$ on $`B_0`$. Then $`|s_i|\le\bar s_i:=2\sum_a\bar r_a|G_{0a}(x_i)|/|W_0'(x_i)|`$. The values are $`\bar s\le(0.00136,0.0137,0.0182,0.0264)`$. The intervals
$`[x_i-\bar s_i,x_i+\bar s_i]`$ are disjoint, ordered and contained in $`(-1,1)`$. So $`S_u`$ is a union of two intervals for each $`\varphi`$. Lemma 1 with $`S=S_u`$ gives

```math
f_c(u)\ \ge\ -\int_{S_0}W_c\,d\mu-\delta_0(1+|u|^2)-c|u|^2\ -\ \sum_i\varepsilon_i\frac{7}{4\pi}\int_0^{2\pi}\!\!\int_0^{s_i}W_c(x_i+t,\varphi)\,dt\,d\varphi, \tag{4}
```

where $`\varepsilon_i=\operatorname{sign}W_0'(x_i)`$ ($`+1`$ for a right end, $`-1`$ for a left end). Let $`\langle\cdot\rangle`$ be the mean over $`\varphi`$. Then $`\frac7{4\pi}\int d\varphi=\frac72\langle\cdot\rangle`$.

**First part of (4).** Terms with a factor $`e^{\pm iq\varphi}`$, $`q\ne0`$, average to zero, since $`S_0`$ does not depend on $`\varphi`$. So the first three terms of (4) are $`\sum_a(\alpha_a-\delta_0-c)r_a^2`$.

**Edge terms.** Fix $`i`$, drop it from the notation, and write $`z=x_i`$, $`w_1=W_0'(z)`$. By Taylor's formula

- $`W_0(z+t)=w_1t+\frac12W_0''(z)t^2+\rho_1`$, $`|\rho_1|\le\frac16A_3|t|^3`$, $`A_3=\sup|W_0'''|`$,
- $`L(z+t)=L(z)+L'(z)t+\rho_2`$, $`|\rho_2|\le\frac12A_2t^2`$, $`A_2=2\sum_a\bar r_a\sup|G_{0a}''|`$,
- $`Q(z+t)=Q(z)+\rho_3`$, $`|\rho_3|\le|t|\sum_{a,b}r_ar_b\sup|G_{ab}'|`$,

with suprema over $`|x-z|\le\bar s`$. Integrate over $`0\lt t\lt s`$ and use $`s=-L(z)/w_1`$.

*Quadratic part.* $`-\varepsilon(\frac12w_1s^2+L(z)s)=\frac{L(z)^2}{2|w_1|}`$. Since $`\langle L(z)^2\rangle=2\sum_ar_a^2G_{0a}(z)^2`$, the contribution to (4) is $`\frac72\sum_ar_a^2G_{0a}(z)^2/|w_1|`$.

*Cubic part.* This is $`-\varepsilon\frac72\langle\frac16W_0''(z)s^3+\frac12L'(z)s^2+Q(z)s\rangle`$. Write $`s=\zeta+\bar\zeta`$, $`L'(z)=\eta+\bar\eta`$ with
$`\zeta=\sum_a\zeta_ae^{-ia\varphi}`$, $`|\zeta_a|=\sigma_ar_a`$, $`\sigma_a=|G_{0a}(z)/w_1|`$, and $`\eta=\sum_a\eta_ae^{-ia\varphi}`$, $`|\eta_a|=r_a|G_{0a}'(z)|`$. Only products with total frequency zero survive the mean:

- $`\langle s^3\rangle=6\operatorname{Re}\langle\zeta^2\bar\zeta\rangle`$, so $`|\langle s^3\rangle|\le6\sum_{a+b=e}\sigma_a\sigma_b\sigma_e\,r_ar_br_e`$,
- $`\langle s^2L'\rangle=2\operatorname{Re}\langle\zeta^2\bar\eta\rangle+4\operatorname{Re}\langle\zeta\bar\zeta\eta\rangle`$, so $`|\langle s^2L'\rangle|\le\sum_{a+b=e}\bigl(2\sigma_a\sigma_b|G_{0e}'|+4\sigma_a\sigma_e|G_{0b}'|\bigr)r_ar_br_e`$,
- the diagonal part of $`Q(z)`$ does not depend on $`\varphi`$ and $`\langle s\rangle=0`$, so $`|\langle sQ\rangle|\le2\sum_{a\lt b,\ b-a\ge2}\sigma_{b-a}|G_{ab}(z)|\,r_{b-a}r_ar_b`$.

The sums run over ordered pairs $`(a,b)`$ with $`a,b\ge2`$ and $`e=a+b\le6`$. In each product $`r_ar_br_e`$ sort the indices and replace the factor of smallest index by its maximum $`\bar r`$.
This gives an off-diagonal or diagonal quadratic term in the other two.

*Quartic part.* Since $`\langle s^2\rangle=2\sum_a\sigma_a^2r_a^2`$ and $`|s|\le\bar s`$, the three remainders contribute at most

```math
\tfrac72\left[\left(\tfrac{A_3\bar s^2}{24}+\tfrac{A_2\bar s}{6}\right)2\sum_a\sigma_a^2r_a^2+\tfrac{\bar s^2}{2}\sum_{a,b}r_ar_b\sup|G_{ab}'|\right].
```

**Lemma 4.** For $`u\in B_0`$, $`f_c(u)\ge r^TE_cr`$ with $`r=(r_2,\dots,r_6)\ge0`$ and the explicit symmetric matrix $`E_c`$ collected above. For $`c=0`$ and for $`c=3/20`$ it dominates entrywise a rational
matrix that is positive definite. Hence $`f_c(u)\gt 0`$ on $`B_0\setminus\{0\}`$.

*Proof.* The bound is the sum of the parts above. `verify.py` evaluates all entries in interval arithmetic, takes lower ends and runs an exact rational $`LDL^T`$ elimination (Claim 2).
Since $`r\ge0`$, an entrywise lower bound of $`E_c`$ gives a lower bound of the form. ∎

The quadratic coefficients $`\lambda_a=\alpha_a-\delta_0+\frac72\sum_iG_{0a}(x_i)^2/|W_0'(x_i)|`$ are $`\lambda_2\in(0.15948,0.15949)`$, $`\lambda_3\in(0.31564,0.31565)`$, $`\lambda_4\in(0.45690,0.45691)`$,
$`\lambda_5\in(25.938,25.939)`$, $`\lambda_6\in(98.714,98.715)`$. Blore's Lemma 2 has the same second-order structure, without an explicit remainder. Blore's certified interval $`[0.159489,0.159490]`$ for the smallest coefficient at spin 3 agrees with $`\lambda_2`$.

## 5. Certified boxes

Divide the azimuth into 64 equal sectors with centres $`\varphi_k=2\pi(k+\frac12)/64`$. Let $`S`$ be a union of cells (sector $`k`$) $`\times`$ ($`x\in[p,q]`$) with
$`p,q\in2^{-14}\mathbb Z\cap[-1,1]`$. For such $`S`$

```math
\int_{\text{sector }k}\cos q\varphi\,d\varphi=\omega_q\cos q\varphi_k,\quad\int_{\text{sector }k}\sin q\varphi\,d\varphi=\omega_q\sin q\varphi_k,\quad\omega_q=\tfrac2q\sin\tfrac{q\pi}{64},\ \omega_0=\tfrac{2\pi}{64}.
```

The $`x`$ integrals of $`x^j`$ and $`x^j\sqrt{1-x^2}`$ have the elementary antiderivatives

```math
\tfrac{x^{j+1}}{j+1},\qquad I_0=\tfrac12\bigl(x\sqrt{1-x^2}+\arcsin x\bigr),\quad I_1=-\tfrac13(1-x^2)^{3/2},\quad I_j=\tfrac{-x^{j-1}(1-x^2)^{3/2}+(j-1)I_{j-2}}{j+2}.
```

So $`-\int_SW_c\,d\mu-\delta_0(1+|u|^2)-c|u|^2=y^TA\,y`$ with an explicit real symmetric $`10\times10`$ matrix $`A=A(S,c)`$. By Lemma 1, $`f_c(u)\ge y^TAy`$ for every $`u`$.

**Lemma 5 (quadratic form on a box).** Let $`R=\{|u_i-\mathsf c_i|\le h_i\}`$, $`u=\mathsf c+ht`$ with $`|t_i|\le1`$. Let $`f_*=y_*^TAy_*`$ with $`y_*=(1,\mathsf c)`$, $`q_i=h_i(Ay_*)_i`$ and $`M_{ij}=h_ih_jA_{ij}`$ ($`i,j=1,\dots,9`$).
Let $`\Delta\ge0`$ be diagonal with $`P=M+\Delta`$ positive definite. Then for every $`\tau\in[-1,1]^9`$, with $`\beta=q+P\tau`$,

```math
\min_{R}y^TAy\ \ge\ f_*-\operatorname{tr}\Delta+(\beta+q)\cdot\tau-2\sum_i(|\beta_i|+\beta_i\tau_i).
```

*Proof.* $`y^TAy=f_*+2q\cdot t+t^TMt\ge F(t):=f_*-\operatorname{tr}\Delta+2q\cdot t+t^TPt`$, because $`\sum\Delta_i(1-t_i^2)\ge0`$. $`F`$ is convex, so $`F(t)\ge F(\tau)+2\beta\cdot(t-\tau)`$. Here
$`F(\tau)=f_*-\operatorname{tr}\Delta+(\beta+q)\cdot\tau`$, and $`\min_t2\beta\cdot(t-\tau)=-2\sum(|\beta_i|+\beta_i\tau_i)`$. ∎

Positive definiteness of $`P`$ is proved as follows. For any real matrix $`V`$, if the symmetric matrix $`V^TPV`$ is strictly diagonally dominant with positive diagonal, it is positive definite. Then $`V`$ is invertible and $`P`$ is
positive definite. The program takes for $`V`$ approximate eigenvectors and evaluates $`V^TPV`$ with error bounds.

A *sign-region leaf* of the certificate is a box $`R`$ and a short description of $`S`$, for which Lemma 5 gives a strictly positive lower bound. Then $`f_c\gt 0`$ on $`R`$.
$`S`$ is recomputed from a stored matrix $`Y`$, as an approximation of $`\{\sum_{ij}K_{ij}Y_{ij}\lt 0\}`$, where $`W_c=\sum_{ij}K_{ij}y_iy_j`$. The choice $`Y=yy^T+\mathrm{diag}(0,h_i^2-(u_i-\mathsf c_i)^2)`$ at the
approximate minimiser of the resulting convex function of $`u`$ is close to the best region for the whole box. This is the reason for the small number of boxes. The proof does not depend on it.

**Lemma 6 (Husimi leaves).** By (2), $`\langle3;\mathbf n|(1,0,v)\rangle e^{-3i\varphi}`$ is affine in $`u`$ with real part $`\ell_1(u)`$ and imaginary part $`\ell_2(u)`$. If for one direction $`\mathbf n`$
$`\sum_{k=1,2}\max(0,|\ell_k(\mathsf c)|-\sum_ih_i|\partial_i\ell_k|)^2\gt 1`$, then no point of $`R`$ satisfies (i).

*Proof.* The left side is a lower bound of $`|\langle3;\mathbf n|(1,0,v)\rangle|^2`$ on $`R`$. ∎

## 6. The cover

A certificate file lists nested boxes $`B_0\subset B_1\subset\dots\subset B_{11}=B_{out}`$, all centred at 0 with dyadic half-widths $`B_s[i]`$. For $`s=0,\dots,10`$, $`i=1,\dots,9`$ and a sign, the *piece* $`(s,i,\pm)`$ is

```math
\pm u_i\in[B_s[i],B_{s+1}[i]],\qquad |u_j|\le B_s[j]\ (j\lt i),\qquad|u_j|\le B_{s+1}[j]\ (j\gt i),
```

with $`u_1,u_2,u_3\ge0`$ and only the sign $`+`$ for $`i\le3`$.

**Lemma 7.** The pieces cover $`\{u\in B_{out}:u_1,u_2,u_3\ge0\}\setminus B_0`$.

*Proof.* Let $`s`$ be the largest index with $`u\notin B_s`$. Then $`u\in B_{s+1}`$. Let $`i`$ be the first index with $`|u_i|\gt B_s[i]`$. Then $`u`$ lies in the piece $`(s,i,\operatorname{sign}u_i)`$. ∎

For each piece the file gives a binary tree in preorder. An inner node names a coordinate and halves the box in it. Each child is closed, so the leaves cover the piece. `verify.py` rebuilds all boxes from the tree. The half-widths $`B_s[i]`$, all centres and all
leaf half-widths are integer multiples of $`2^{-50}`$ of size at most 2. This is checked, and it makes the box arithmetic exact. Every leaf is a sign-region leaf or a Husimi leaf.

| file | $`c`$ | nodes | sign-region leaves | Husimi leaves | smallest certified bound |
|---|---|---|---|---|---|
| `cert_c0.txt` | 0 | 3183 | 1673 | 1 | $`3.10\cdot10^{-10}`$ |
| `cert_c015.txt` | 3/20 | 73373 | 35888 | 881 | $`1.02\cdot10^{-10}`$ |

The last column is the value measured in our run, rounded down. The proof needs only that every bound is positive, and this is what the program tests. The regions and eigenvectors are computed in floating point, so the last digits may differ on another machine.
The bounds are lower bounds of $`f_c`$ itself. They are small where $`u`$ is small, since $`f_c`$ is of order $`|u|^2`$.

**Proof of the theorem.** Let $`u`$ satisfy (i) to (iii). If $`u\in B_0`$, Lemma 4 gives $`f_c(u)\ge0`$. Otherwise $`u`$ lies in a leaf by Lemma 7. A Husimi leaf is impossible by (i). On a sign-region leaf $`f_c(u)\gt 0`$.
So $`f_c\ge0`$ on the whole domain for $`c=3/20`$, and Lemma 3 gives the inequality and the equality case. ∎

The certificate with $`c=0`$ alone, with Lemma 4 for $`c=0`$, proves $`\delta(\psi)\ge\delta_0`$ with equality only for coherent states. In that case $`f_0(u)\gt 0`$ unless $`u=0`$. It is a second, shorter proof of the answer to the question.

**The constant.** Let $`\psi`$ be proportional to $`|3\rangle+u|1\rangle`$ with $`u=1/1000`$. By (2), $`|\langle3;\mathbf n|(1,0,u,0,\dots)\rangle|\le C^6+\sqrt{15}\,uC^4S^2=(1-S^2)^2(1-S^2+\sqrt{15}\,uS^2)\le1`$, so $`H(\psi)=1/(1+u^2)`$. Here
$`W=G_{00}+2u\tau G_{02}+u^2G_{22}`$ with $`\tau=\cos2\varphi`$. The function $`j(\tau)=\int_{-1}^1\max(0,-W)\,dx`$ is convex in $`\tau`$, since $`W`$ is affine in $`\tau`$. So $`j`$ lies below its chords between the nodes
$`\tau_i=\cos(\pi i/96)`$. The mean of the chord function over $`\varphi`$ is elementary (put $`\tau=\cos\vartheta`$, which is uniformly distributed in $`\vartheta\in[0,\pi]`$). The values $`j(\tau_i)`$ are enclosed with isolated zeros as for $`\delta_0`$. The result is
$`(\delta(\psi)-\delta_0)/(1-H(\psi))\lt 0.1595`$ (Claim 5).

## 7. Error control in `verify.py`

1. Constants ($`D_k`$, coefficients of $`G_{ab}`$, zeros, $`\delta_0`$, Lemma 4, Claim 5, sines and cosines, Husimi coefficients) are intervals of `mpmath.iv` with 40 digits. Each arcsine value is confirmed by enclosing the sine on both sides. The matrix of Lemma 4 is tested in rational arithmetic.
2. The antiderivatives at the $`2^{15}+1`$ grid points are stored as integers $`N`$ with $`|2^{50}F-N|\le1`$, which is checked. Sums over edges are exact in 64-bit integers, and a sum with $`n`$ edges has error at most $`n2^{-50}`$. The program checks that the edges
   in each sector alternate, so that $`S`$ really is a union of cells.
3. All later array operations use pairs (midpoint, radius) in double precision. Let $`\mathsf u=2^{-53}`$. One operation has relative error at most $`\mathsf u`$. A dot product of length $`n`$ has error at most
   $`\frac{n\mathsf u}{1-n\mathsf u}\sum|x_i||y_i|`$ in any order of summation, with or without fused operations. The program uses $`2(n+4)\mathsf u`$, adds the propagated radii, multiplies the computed radius by $`1+10^{-12}`$ to cover its own rounding, and adds
   $`10^{-290}`$ for underflow. Lower and upper ends are moved outward by $`4\mathsf u`$ times the size.
4. $`\delta_0`$ enters $`A`$ with a minus sign, so an upper bound of it is used, namely the upper end of its enclosure plus $`10^{-16}`$. The diagonal of $`A`$ gets an extra radius $`10^{-16}`$ for the rounding of $`\delta_0+c`$. For $`c=3/20`$ the program uses the next double above $`3/20`$. In Lemma 4 the
   enclosures of $`\alpha_a-\delta_0`$ are two-sided.
5. The eigenvectors, the vector $`\tau`$, the diagonal $`\Delta`$ and the region $`S`$ are floating-point choices. Lemmas 1 and 5 hold for every choice.

## 8. Scope

The theorem is for pure states at spin 3, with the kernel fixed in the problem. It is not claimed for mixed states, for other kernels or for other spins. For spin $`7/2`$ the corresponding statement is false by Blore's result.
