# Closed-form Lax operator of the double golden chain: statement and proof

Reference for the model: arXiv:2405.15848, Section 7.2, called [CLP] below. Reference for the elliptic face weights: P. Kakashvili and E. Ardonne, arXiv:1110.0719, eq. (18), called [KA] below (the weights go back to Andrews, Baxter and Forrester, "ABF").

## 0. Conventions

- P is an up spin, N is a down spin. A string is *allowed* if it has no two adjacent N. $`V_n`$ is the span of the allowed open strings of length $`n`$. The periodic space with $`L`$ sites is spanned by allowed strings whose last and first letters are not both N.
- The checked Lax operator is $`\check L_{1234}=\mathcal P_{34}\mathcal P_{24}\mathcal P_{14}\,L_{123,4}`$, so $`L_{abc,j}=\mathcal P_{aj}\mathcal P_{bj}\mathcal P_{cj}\check L_{abcj}`$. It acts on $`V_4`$. The entry `out<in` is its matrix element. Letters 1 and 4 never change.
- $`t(u)=\mathrm{tr}_{abc}[\Pi L_{abc,L}(u)\cdots\Pi L_{abc,1}(u)]`$, where $`\Pi=\Pi_{ab}\Pi_{bc}`$ is the open blockade projector.
- $`h(x)=\vartheta_1(x,q)`$ with nome $`q=e^{i\pi\tau}`$, $`\mathrm{Im}\,\tau\gt 0`$. $`\lambda=\pi/5`$, $`\sigma=\pi/2`$, $`\alpha=\pi/10`$, $`h_1=h(\lambda)`$, $`h_2=h(2\lambda)`$, $`c_k=h(k\alpha)`$.
- Facts used: $`h`$ is odd, $`h(x+\pi)=-h(x)`$, $`h(x+\pi\tau)=-q^{-1}e^{-2ix}h(x)`$, and $`h`$ vanishes exactly on $`\pi\mathbb Z+\pi\tau\mathbb Z`$, with simple zeros. Hence $`h(3\lambda)=h(2\lambda)`$ and $`h(4\lambda)=h(\lambda)`$.

**How $`t(u)`$ reduces to $`\check L`$ on allowed strings.** $`L`$ maps $`(a,b,c,j)`$ to auxiliary output $`(b',c',j)`$ and physical output $`a`$. The input auxiliary string of each factor is allowed, because the previous factor ends with $`\Pi`$ (cyclically for the first one). If $`c=j=N`$ then the output contains $`c'=N`$ next to $`j=N`$ (in the ansatz below $`c`$ is not changed when $`j=N`$), and $`\Pi`$ kills it. So only allowed inputs $`(a,b,c,j)`$ contribute, and on them $`\check L`$ gives allowed outputs. In particular $`t(u)`$ maps the periodic blockade space to itself.

## 1. The result

Let

```math
D(u,z)=\frac{(2uz^2-z^2+1)(uz^6-3uz^4-uz^2+u+z^4-z^2)(2u^2z^6-8u^2z^4-2u^2z^2-uz^6+5uz^4-3uz^2-u-z^4+z^2)}{z^4(z^2-1)^3},
```

and $`s=\sqrt{D(u,z)}`$ with $`s=1`$ at $`u=0`$ (note $`D(0,z)=1`$). Put $`Q=u^2z^6-4u^2z^4-u^2z^2-uz^6+5uz^4-3uz^2-u-z^4+2z^2-1`$.

The non-zero entries of $`\check L(u)`$ are:

| entry | value |
|---|---|
| `PPPP<PPPP` | $`1+u\left(z^2-1+\frac{2z^2}{1-z^2}\right)`$ |
| `PPPP<PPNP` | $`zu`$ |
| `PPNP<PNPP` | $`u`$ |
| `PPNP<PPNP`, `NPPP<NPPP`, `NPNP<NPNP`, `NPPN<NPPN` | $`1`$ |
| `PPNP<PPPP` | $`\dfrac{-(z^2-1)(uz^6-3uz^4-uz^2+u+z^4-z^2)+z^2(z^2-1)^2s}{2zQ}`$ |
| `PNPP<PPPP` | $`\dfrac{-(2uz^2-z^2+1)(uz^6-3uz^4-uz^2-u+z^4-z^2)-z^2(z^2-1)^2s}{2z(z^4-1)}`$ |
| `PNPP<PPNP` | $`\dfrac{(2uz^2-z^2+1)(uz^6-3uz^4-uz^2-u+z^4-z^2)+z^2(z^2-1)^2s}{2(z^4-1)}`$ |
| `PPPP<PNPP` | $`\dfrac{-(2u^2z^8-8u^2z^6-2u^2z^4-uz^8+6uz^6-4uz^4-u-z^6+2z^4-z^2)-z^2(z^2-1)^2s}{2z(z^4-1)}`$ |
| `PNPP<PNPP` | $`\dfrac{(2uz^2-z^2+1)(uz^6-4uz^4-uz^2+z^4-2z^2-1)(uz^6-3uz^4-uz^2+u+z^4-z^2)}{2z^2(z^2-1)^2(z^2+1)}+\dfrac{uz^8-3uz^6-uz^4-uz^2+z^6-z^4+z^2-1}{2(z^4-1)}\,s`$ |
| `PPPN<PPPN` | $`-\dfrac{uz^4-4uz^2+u+z^2-2}{2}-\dfrac{z^2(z^2-1)}{2(2uz^2-z^2+1)}\,s`$ |
| `PNPN<PPPN` | $`\dfrac{A_4-z^2(z^2-1)(uz^4-2uz^2-u+z^2-1)s}{2zQ}`$ |
| `PPPN<PNPN` | $`\dfrac{A_8}{2z(z^4-1)}+\dfrac{z(z^2-1)^2(uz^2+1)}{2(z^2+1)(2uz^2-z^2+1)}\,s`$ |
| `PNPN<PNPN` | $`\dfrac{A_9}{2z^2(z^2-1)^2}-\dfrac{z^2-1}{2}\,s`$ |

with
- $`A_4=-2u^3z^6+8u^3z^4+2u^3z^2+u^2z^{10}-5u^2z^8+6u^2z^6-4u^2z^4+5u^2z^2+u^2+2uz^8-7uz^6+5uz^4-uz^2+u+z^6-2z^4+z^2`$,
- $`A_8=u^2z^{10}-6u^2z^8+6u^2z^6+6u^2z^4+u^2z^2+2uz^8-8uz^6+3uz^4+2uz^2+u+z^6-2z^4+z^2`$,
- $`A_9=-4u^2z^8+14u^2z^6-2u^2z^2+uz^{10}-3uz^8-6uz^6+8uz^4+uz^2-u+z^8-z^6-z^4+z^2`$.

A machine-readable copy is `lax_entries.json` (pairs $`A,B`$ with entry $`A+Bs`$).

**Theorem.** Let $`z\in\mathbb C`$ with $`z(z^4-1)\neq0`$. (For real $`z`$ this only excludes $`0,\pm1`$, the poles of the density.)

1. $`\check L(0)=1`$, $`\check L'(0)=h`$, and $`\check L-1-uh`$ is a combination of the nine operators of the ansatz [CLP, (154)]. The coefficients of $`u^k`$ are the unique solution of the linear conditions [CLP, (153)] at every order. In particular they are the coefficients for $`k=2,\dots,10`$ of that paper.
2. $`[t(u),t(v)]=0`$ on the periodic blockade space for every length $`L\ge1`$ and all $`u,v`$ where the entries are finite, with any choice of the two square roots.
3. Assume also $`(z^4-4z^2-1)(z^4+z^2-1)\ne0`$. Then $`\mathcal C_z:\ s^2=D(u,z)`$ has genus 1, and the entries of $`L`$ are elliptic functions of the uniformizing variable $`x`$ of $`\mathcal C_z`$. With $`X_i(x)`$ the ABF face operators for $`r=5`$ (Section 2) there is an explicit gauge transformation with

```math
\check L(u(x))=\frac1g\,B_3\,X_2(x-\tfrac\pi2)X_3(x)X_2(\tfrac\pi2)\,B_2^{-1}.
```

4. The parametrization is explicit:

```math
z^2=\frac{c_1^2c_4^3}{c_2^3c_3^2},\qquad \frac{1-u/u_0}{1-u/u_1}=\left[\frac{\vartheta_1(2x-\frac{2\pi}5,q^2)\,\vartheta_4(\frac{2\pi}5,q^2)}{\vartheta_4(2x-\frac{2\pi}5,q^2)\,\vartheta_1(\frac{2\pi}5,q^2)}\right]^2,\qquad s=\frac{u'(x)}{u'(0)},
```

with $`u_0=\frac{z^2-1}{2z^2}`$, $`u_1=\frac{z^2-z^4}{z^6-3z^4-z^2+1}`$ and $`u'(0)=-\frac{c_5\,\vartheta_1'(0,q)}{c_3c_4}`$. So $`u(x)`$ is the inverse of the elliptic integral $`\int_0^u du/\sqrt{D(u,z)}=u'(0)\,x`$.

So the answer to the question "what class of functions" is: algebraic functions of $`u`$ in $`\mathbb Q(z)(u)[\sqrt{D}]`$ with $`D`$ quartic in $`u`$, that is, elliptic functions. At the critical couplings $`z^2=\varphi^3`$ and $`z^2=\varphi^{-1}`$ they degenerate to rational functions of an exponential of the uniformizing variable (explicit formulas in Section 7). For real $`z^2\gt 1`$ the $`\tau`$ in parts 3 and 4 is not purely imaginary. Section 7 gives the equivalent picture with a real nome and another half-period shift.

## 2. The face operators

For an interior site $`i`$ of an open allowed string let $`X_i(x)`$ act on letter $`i`$, with letters $`i\pm1`$ as controls:

- controls P,P: matrix 
```math
\begin{pmatrix}h(2\lambda+x)/h_2& h(x)/\sqrt{h_1h_2}\\ h(x)/\sqrt{h_1h_2}&h(2\lambda-x)/h_2\end{pmatrix}
```
 in the basis (P,N),
- controls N,P or P,N (letter $`i`$ is P): the scalar $`h(\lambda-x)/h_1`$,
- controls N,N (letter $`i`$ is P): the scalar $`h(\lambda+x)/h_1`$.

These are the ABF weights [KA, (18)] with $`r=5`$ and $`2\eta=\lambda`$ (there the function is $`H\Theta`$, which is proportional to $`\vartheta_1`$ with nome equal to the square root of theirs, and the shift $`K`$ is $`\pi/2`$ here) for heights $`1,2,3,4`$ with 1, 4 read as N and 2, 3 read as P. The weights are invariant under height reflection, so no heights are needed, and chains of odd length are covered.

**Lemma 1.** (a) $`X_i(0)=1`$, $`X_i(x+\pi)=-X_i(x)`$, and $`X_i(a)X_i(-a)=\rho(a)`$ with $`\rho(a)=h(\lambda-a)h(\lambda+a)/h_1^2`$. (b) $`X_i(a)X_{i+1}(a+b)X_i(b)=X_{i+1}(b)X_i(a+b)X_{i+1}(a)`$. (c) $`X_i(a)X_j(b)=X_j(b)X_i(a)`$ for $`|i-j|\ge2`$.

*Proof.* (c) is clear, since each operator reads only the neighbours of its site. The first two statements of (a) follow from $`h(x+\pi)=-h(x)`$. The inversion is immediate for N,P and N,N controls. For P,P controls the off-diagonal entries of the product cancel. The diagonal entries are $`f(a)=h(2\lambda+a)h(2\lambda-a)/h_2^2-h(a)^2/(h_1h_2)`$. The functions $`f`$, $`\rho`$ and $`h(a)^2`$ are entire, even, and have the same multipliers ($`1`$ under $`a\to a+\pi`$ and $`q^{-2}e^{-4ia}`$ under $`a\to a+\pi\tau`$). So $`f-\rho`$ has two zeros modulo periods. It is even and $`f(0)=\rho(0)=1`$, so it has a double zero at $`0`$ and $`f-\rho=C\,h(a)^2`$. At $`a=\lambda`$ we have $`f(\lambda)=h_2h_1/h_2^2-h_1/h_2=0=\rho(\lambda)`$, so $`C=0`$.

(b) It is enough to consider $`V_4`$ and $`i=2`$. Let $`\omega=e^{2\pi i/5}`$. Under $`a\to a+\pi\tau`$ an entry of $`X(a)`$ is multiplied by $`-q^{-1}e^{-2ia}\omega^F`$ with $`F=-2`$ for P→P and $`F=2`$ for N→N (controls P,P), $`F=0`$ for a flip, $`F=1`$ for controls N,P or P,N, and $`F=-1`$ for controls N,N. Lift an allowed string to heights with neighbours differing by one. Then $`F\equiv\frac14(A^2+C^2-B^2-B'^2)+\frac12 \pmod 5`$, where $`A,C`$ are the control heights and $`B\to B'`$ is the change of the middle height. (Check: $`A=C=2`$ gives $`-2,2,0`$ for $`B=B'=3`$, $`B=B'=1`$, $`B\ne B'`$. $`A=C=1,B=2`$ gives $`-1`$. $`\{A,C\}=\{1,3\},B=2`$ gives $`1`$. The reflected heights $`5-A`$ give the same values modulo 5.) On the left side of (b), for a path $`(x_1,x_2,x_3,x_4)\to(x_1,x_2'',x_3',x_4)`$ with intermediate $`x_2'`$, only $`X_2(a)`$ and $`X_3(a+b)`$ depend on $`a`$. Their exponents add up to $`\frac14(x_1^2+x_4^2-x_3^2-x_2''^2)+1`$. On the right side only $`X_3(a)`$ and $`X_2(a+b)`$ depend on $`a`$, with intermediate $`x_3'`$, and the sum is again $`\frac14(x_1^2+x_4^2-x_3^2-x_2''^2)+1`$. So every term of a fixed entry of the difference $`\Delta(a,b)`$ of the two sides has the same multipliers in $`a`$, namely $`1`$ and $`q^{-2}e^{-2ia-2i(a+b)}\omega^{F}`$ with $`F`$ depending on the entry only. A non-zero entire function with these multipliers has two zeros modulo periods, and their sum is fixed by the multiplier. Now $`\Delta(0,b)=0`$ because $`X(0)=1`$, and $`\Delta(-b,b)=0`$ because both sides equal $`\rho(b)`$. For generic $`b`$ these are two different zeros, so $`\Delta`$ is a multiple of $`h(a)h(a+b)`$ (if $`\omega^F\neq1`$ the sum of the zeros does not fit and $`\Delta=0`$). The same argument in $`b`$ gives a multiple of $`h(b)h(a+b)`$. Hence $`\Delta=C\,h(a)h(b)h(a+b)`$ with a constant matrix $`C`$. Put $`a=b=\lambda`$. The entries of $`X(\lambda)`$ and $`X(2\lambda)`$ depend only on $`\kappa=\sqrt{h_1/h_2}`$: for $`X(\lambda)`$ they are 
```math
\begin{pmatrix}1&\kappa\\\kappa&\kappa^2\end{pmatrix},
```
$`0`$ and $`\kappa^{-2}`$, and for $`X(2\lambda)`$ they are 
```math
\begin{pmatrix}\kappa^2&\kappa^{-1}\\\kappa^{-1}&0\end{pmatrix},
```
$`-1`$ and $`\kappa^{-2}`$. Multiplying the $`8\times8`$ matrices gives $`\Delta(\lambda,\lambda)=0`$ for every $`\kappa`$ (done with a free symbol in `verify.py`, claim 3). Since $`h_1^2h_2\ne0`$, $`C=0`$. ∎

## 3. Commuting transfer matrices for every length

Let $`\Lambda_i(x)=X_i(x-\sigma)X_{i+1}(x)X_i(\sigma)`$ with $`\sigma=\pi/2`$. It changes letters $`i,i+1`$ and has controls $`i-1,i+2`$. Write $`\Lambda_{1234}=\Lambda_2`$, $`\Lambda_{3456}=\Lambda_4`$, $`\Lambda_{4567}=\Lambda_5`$. Let

```math
K_i(d)=X_i(d-\sigma)X_{i-1}(d)X_{i+1}(d)X_i(d+\sigma).
```

**Lemma 2 (GLL relation with explicit G).** On $`V_6`$, with $`d=x-y`$: $`\ K_4(d)\,\Lambda_{1234}(x)\Lambda_{3456}(y)=\Lambda_{1234}(y)\Lambda_{3456}(x)\,K_3(d)`$.

The operator $`K_i(d)`$ has the form of the composite R-matrix [KA, (21)] at $`\phi=\pi/2`$, with elliptic weights. It is not new. New is that it intertwines the one-site operator $`\Lambda_i`$, which needs step 2 below.

*Proof.* This is [CLP, (86)] with $`\check G_{12345}=K_3`$. Step 1:

```math
K_4(d)X_2(x-\sigma)X_3(x)X_4(y-\sigma)X_5(y)=X_2(y-\sigma)X_3(y)X_4(x-\sigma)X_5(x)K_3(d).\quad(*)
```

Use Lemma 1 (b), (c) in this order. $`X_4(d+\sigma)`$ passes $`X_2(x-\sigma)`$, and $`X_4(d+\sigma)X_3(x)X_4(y-\sigma)=X_3(y-\sigma)X_4(x)X_3(d+\sigma)`$. After commuting distant factors the left side is

```math
X_4(d-\sigma)\,[X_3(d)X_2(x-\sigma)X_3(y-\sigma)]\,[X_5(d)X_4(x)X_5(y)]\,X_3(d+\sigma).
```

The brackets equal $`X_2(y-\sigma)X_3(x-\sigma)X_2(d)`$ and $`X_4(y)X_5(x)X_4(d)`$. $`X_2(d)`$ passes $`X_4(y)X_5(x)`$, and $`X_4(d-\sigma)`$ passes $`X_2(y-\sigma)`$. Then $`X_4(d-\sigma)X_3(x-\sigma)X_4(y)=X_3(y)X_4(x-\sigma)X_3(d-\sigma)`$, and $`X_3(d-\sigma)`$ passes $`X_5(x)`$. The result is the right side of $`(*)`$.

Step 2: $`S K_3(d)=K_3(d)S`$ for $`S=X_2(\sigma)X_4(\sigma)`$. Here $`2\sigma=\pi`$, so $`X(w+2\sigma)=-X(w)`$. Then

```math
\begin{aligned}
SK_3(d)&=-X_4(\sigma)[X_2(\sigma)X_3(d+\sigma)X_2(d)]X_4(d)X_3(d+\sigma)\\
&=-X_4(\sigma)X_3(d)X_2(d+\sigma)X_3(\sigma)X_4(d)X_3(d+\sigma)\\
&=X_4(\sigma)X_3(d)X_2(d+\sigma)[X_3(\sigma)X_4(d+2\sigma)X_3(d+\sigma)]\\
&=X_4(\sigma)X_3(d)X_2(d+\sigma)X_4(d+\sigma)X_3(d+2\sigma)X_4(\sigma)\\
&=[X_4(\sigma)X_3(d+2\sigma)X_4(d+\sigma)]X_2(d+\sigma)X_3(d)X_4(\sigma)\\
&=X_3(d+\sigma)X_4(d+2\sigma)[X_3(\sigma)X_2(d+\sigma)X_3(d)]X_4(\sigma)\\
&=X_3(d+\sigma)X_4(d+2\sigma)X_2(d)X_3(d+\sigma)X_2(\sigma)X_4(\sigma)\\
&=X_3(d-\sigma)X_4(d)X_2(d)X_3(d+\sigma)\,S=K_3(d)S .
\end{aligned}
```

Step 3: since $`X_2(\sigma)`$ commutes with $`X_4,X_5`$, the product $`\Lambda_{1234}(x)\Lambda_{3456}(y)`$ equals $`X_2(x-\sigma)X_3(x)X_4(y-\sigma)X_5(y)S`$. Multiply $`(*)`$ by $`S`$ from the right and use step 2. ∎

**Proposition 3.** Let $`t_0(x)`$ be the transfer matrix built from $`\Lambda_{1234}(x)`$. Then $`[t_0(x),t_0(y)]=0`$ for all $`x,y`$ and all $`L\ge1`$.

*Proof.* Take $`x,y`$ generic. Then $`\Lambda(x),\Lambda(y),K_3(d)`$ are invertible by Lemma 1 (a), since $`\rho(\sigma)=-(c_3/c_2)^2\ne0`$. Define on $`V_6`$

```math
R_{123456}=\Lambda_{3456}(x)K_3(d)\Lambda_{3456}(y)^{-1}=\Lambda_{1234}(y)^{-1}K_4(d)\Lambda_{1234}(x),
```

where the two forms agree by Lemma 2. $`R`$ is invertible and does not change letters 1 and 6. On $`V_7`$ use the second form for $`R_{1\ldots6}`$ and the first form for the shifted operator $`R_{2\ldots7}=\Lambda_{4567}(x)K_4(d)\Lambda_{4567}(y)^{-1}`$. Since $`\Lambda_{1234}`$ and $`\Lambda_{4567}`$ share only the control letter 4, they commute, and

```math
R_{2\ldots7}\Lambda_{1234}(x)\Lambda_{4567}(y)=\Lambda_{4567}(x)K_4(d)\Lambda_{1234}(x)=\Lambda_{1234}(y)\Lambda_{4567}(x)R_{1\ldots6}.\quad(**)
```

Consider $`t_0(x)t_0(y)`$. The pair of auxiliary strings $`(A,B)`$ and the incoming physical letter $`k`$ form a string $`A_1A_2A_3B_1B_2B_3k`$. One lattice step applies $`\Lambda_{4567}(y)`$ and then $`\Lambda_{1234}(x)`$, emits letter 1 as physical output, and keeps letters 2 to 7 as the new pair. This is a matrix $`M^{o,k}(x,y)`$. Strings with $`A_3=B_1=N`$ or $`B_3=k=N`$ have weight zero, so the trace can be taken over $`V_6`$. In the same way $`t_0(y)t_0(x)`$ is the trace of the product of the matrices $`M^{o,k}(y,x)`$. Since $`R`$ does not change its first and last letters, $`(**)`$ says $`R\,M^{o,k}(x,y)=M^{o,k}(y,x)\,R`$ on $`V_6`$ for all letters $`o,k`$. So $`\mathrm{tr}\prod M^{o_n,k_n}(x,y)=\mathrm{tr}\prod M^{o_n,k_n}(y,x)`$ by cyclicity. Both sides are continuous in $`x,y`$, so the statement holds for all $`x,y`$. ∎

If $`\sigma`$ is not a half period, step 2 fails and the $`t_0`$ do not commute in general (negative control in claim 3).

## 4. From theta quotients to the curve $`\mathcal C_z`$

Let $`d`$ be a parameter, $`\kappa_d=d-(d-1)^2=-(d^2-3d+1)`$, and

```math
E_d:\ Y^2+a_1XY+a_3Y=X^3+a_2X^2,
```

```math
a_1=\kappa_d-d(d-1)(2d-1),\quad a_2=-d^3(d-1)(2d-1),\quad a_3=\kappa_da_2 .
```

This is a rescaling of the Tate normal form of a curve with a point of order 10. `verify.py` checks with exact algebra that $`P=(0,0)`$ satisfies $`9P=-P`$, and that the discriminant of $`E_d`$ has only the factors $`d,\ d-1,\ 2d-1,\ d^2-3d+1,\ 4d^2-2d-1`$. Call $`d`$ *good* if none of these vanishes. Let $`m_j=X(jP)`$. Define
- $`W_1=1`$, $`W_2=-a_3`$, $`W_{j+1}W_{j-1}=-W_j^2m_j`$,
- for a point $`Q=(X,Y)`$ of $`E_d`$: $`h_0=h_1=1`$ and $`h_{j+1}h_{j-1}=-h_j^2\,X(Q-jP)`$ for all $`j\in\mathbb Z`$.

The $`W_j`$, $`1\le j\le9`$, have no zeros or poles at good $`d`$ (checked). $`W_j`$ is the $`j`$-th division value of $`P`$, so $`P`$ has exact order 10 for every good $`d`$.

**Lemma 4 (dictionary).** Let $`d`$ be good. There are $`\tau`$ with $`\mathrm{Im}\,\tau\gt 0`$ and an isomorphism $`\mathbb C/(\pi\mathbb Z+\pi\tau\mathbb Z)\to E_d(\mathbb C)`$ with $`\alpha=\pi/10\mapsto P`$. If $`x\mapsto Q`$ then for all $`k`$

```math
h(x-k\alpha)=a\,b^k\,c^{k^2}h_k(Q),\qquad c_k=h(k\alpha)=a_0\,c^{k^2}W_k\ (1\le k\le9),
```

where $`c`$ and $`a_0`$ do not depend on $`x`$, and $`a,b`$ do not depend on $`k`$. Moreover $`c^{20}=W_4/W_6`$ and $`b^{10}=-h_{-5}/h_5`$.

*Proof.* Write $`E_d(\mathbb C)=\mathbb C/\Lambda`$ and $`P=\omega/10`$ with $`\omega\in\Lambda`$. Because $`P`$ has exact order 10, $`\omega`$ can be changed by an element of $`10\Lambda`$ so that it is primitive. (Its coordinates $`(m,n)`$ satisfy $`\gcd(m,n,10)=1`$, and such a pair is congruent modulo 10 to a coprime pair.) Complete $`\omega`$ to a basis and rescale it to $`\pi`$. The second basis vector is $`\pi\tau`$, and its sign can be chosen so that $`\mathrm{Im}\,\tau\gt 0`$. The classical identities

```math
h(u+v)h(u-v)h'(0)^2=h(u)^2h(v)^2(\wp(v)-\wp(u)),\qquad h(2u)h'(0)^3=-\wp'(u)h(u)^4
```

hold for $`h=\vartheta_1`$, because the Gaussian factors between $`\vartheta_1`$ and the Weierstrass $`\sigma`$-function cancel. There is a constant $`\mu`$ with $`\wp=\mu^2X+\mathrm{const}`$ and $`\wp'=\mu^3(2Y+a_1X+a_3)`$. Put $`c=c_1\mu/h'(0)`$. The first identity with $`u=x-j\alpha`$, $`v=\alpha`$ and $`X(P)=0`$ gives $`H_{j+1}H_{j-1}=-c^2H_j^2X(Q-jP)`$ for $`H_j=h(x-j\alpha)`$. The sequence $`a\,b^kc^{k^2}h_k`$ satisfies the same recursion, and $`a,b`$ are fixed by $`k=0,1`$. The same identity gives $`c_{j+1}c_{j-1}=-c^2c_j^2m_j`$. The second identity at $`u=\alpha`$ gives $`c_2=-a_3c_1c^3`$. With $`a_0=c_1/c`$ this is $`c_k=a_0c^{k^2}W_k`$. Finally $`c_6=c_4`$ gives $`c^{20}=W_4/W_6`$, and $`h(x-5\alpha)=-h(x+5\alpha)`$ gives $`b^{10}=-h_{-5}/h_5`$. ∎

By $`h(x+\pi)=-h(x)`$ all entries of $`X(x),X(x-\sigma),X(\sigma)`$ are expressed by $`H_k`$ with $`-5\le k\le5`$ and $`c_k`$, for example $`h(\lambda-x)/h_1=-H_2/c_2`$ and $`h(\lambda-(x-\sigma))/h_1=H_{-3}/c_2`$. Only the flips contain a square root. Put $`w=\sqrt{h_1h_2}/a_0`$, so $`w^2=c^{20}W_2W_4=W_2W_4^2/W_6`$. After conjugation with $`w^{\#N}`$ and division by the common factor $`a/a_0`$, every entry is (rational function on $`E_d`$)$`\,\cdot b^ic^j`$. Such expressions can be added when $`i\equiv i'\pmod{10}`$ and $`j\equiv j'\pmod{20}`$. The program keeps track of $`(i,j)`$ and stops if this is violated.

## 5. The gauge transformation

Write $`n_-(x)=h(\lambda-x)/h_1`$, $`n_+(x)=h(\lambda+x)/h_1`$, let $`M(x)`$ be the $`2\times2`$ block of $`X(x)`$, and let

```math
C(x)=\begin{pmatrix}n_-(\sigma)^{-1}&\\&n_+(\sigma)^{-1}\end{pmatrix}M(x)^{-1}\begin{pmatrix}n_-(x-\sigma)^{-1}&\\&n_+(x-\sigma)^{-1}\end{pmatrix},\qquad e(x)=\frac1{n_-(\sigma)n_-(x)n_-(x-\sigma)} .
```

(The rows and columns of $`M`$ and $`C`$ are in the order P, N.) For functions $`y,g`$ of $`x`$ let $`B_i`$ be the operator that acts on letter $`i`$ with controls $`i\pm1`$ by
- $`g\,\mathrm{diag}(1,y)\,C`$ for controls P,P,
- $`1`$ for (N,P), $`\ g\,e`$ for (P,N), $`\ y`$ for (N,N).

Let $`T`$ be the matrix $`B_3\Lambda_{1234}(x)B_2^{-1}`$ for $`y=g=1`$. Denote $`\beta_1=e\,T_{PPNP,PPNP}`$, $`\beta_2=e\,T_{PPPP,PPNP}`$, $`\beta_3=T_{PPNP,PNPP}`$, $`\beta_4=T_{PPPP,PPPP}`$ (first index out, second index in), and set

```math
y=\frac e{\beta_1}\Big(\beta_4-\beta_3\big(z^2-1+\tfrac{2z^2}{1-z^2}\big)\Big),\qquad g=\frac{y\beta_1}e,\qquad u=\frac{\beta_3}g .
```

At $`x=0`$ one has $`\Lambda_{1234}(0)=X_2(-\sigma)X_2(\sigma)=\rho(\sigma)`$, $`C(0)=e(0)=1/\rho(\sigma)`$, hence $`\beta_1=1`$, $`\beta_3=0`$, $`\beta_4=\rho(\sigma)`$, $`y=1`$, $`g=\rho(\sigma)`$, $`u=0`$. So $`\beta_1,y,g`$ are not identically zero, for every $`\tau`$.

**Proposition 5.** Let $`d`$ be good and $`z^2=2d-1`$. For a suitable choice of the sign of $`\sqrt{h_1h_2}`$,

```math
\check L\big(u(x)\big)=\tfrac1g\,B_3\,\Lambda_{1234}(x)\,B_2^{-1},
```

where $`\check L`$ is the closed form of Section 1 and $`s=s(x)`$ is a meromorphic function with $`s^2=D(u(x),z)`$ and $`s(0)=1`$.

*Proof.* By Lemma 4 this is an identity between rational functions on $`E_d`$ over $`\mathbb Q(d)`$. `verify.py` (claim 4) carries it out in the field $`\mathbb Q(d)(X)[Y]`$ with exact arithmetic:
1. $`\nu=\beta_2/(\beta_3e)`$, computed in the gauge conjugated by $`w^{\#N}`$, is a function of $`d`$ only, and $`\nu^2w^2=2d-1`$. So $`z=\nu w`$ for one choice of the sign of $`w`$.
2. $`s`$ is defined by the entry `PPPN<PPPN` of the claimed identity. Then $`s^2=D(u,z)`$ is checked.
3. All 64 entries of $`g\,\check L(u,s)\,B_2=B_3\Lambda_{1234}(x)`$ are checked, with $`\check L`$ conjugated by $`(z/\nu)^{\#N}=w^{\#N}`$.

The identities hold over $`\mathbb Q(d)`$. For a fixed good $`d`$ both sides are meromorphic in $`(x,\tau)`$, and no denominator vanishes identically in $`x`$ by the values at $`x=0`$. So the identities hold for every good $`d`$. At $`x=0`$ the right side is $`1`$, and the entry `PPPN<PPPN` at $`u=0`$ is $`1-\frac{z^2}2+\frac{z^2}2s`$, so $`s(0)=1`$. ∎

In terms of $`t=z^2`$ the bad values of $`d`$ are $`t=-1,\ 1,\ 0`$, $`t^2-4t-1=0`$ and $`t^2+t-1=0`$, together with $`t=\infty`$. So every $`z`$ allowed in part 3 of the Theorem is covered.

**Proof of part 2 of the Theorem.** Regard $`B`$ as a matrix on the five allowed auxiliary strings. $`B_2`$ acts on the auxiliary input (letters 1,2,3) and $`B_3`$ on the auxiliary output (letters 2,3,4). So Proposition 5 is a similarity transformation in the auxiliary space, and $`t(u(x))=g(x)^{-L}t_0(x)`$. By Proposition 3 the $`t(u(x))`$ commute. The map $`x\mapsto(u(x),s(x))`$ is a non-constant holomorphic map between compact Riemann surfaces, so it is onto $`\mathcal C_z`$, and all $`u,v`$ and both signs of each root are reached. This proves the claim for $`z`$ as in part 3. The entries of $`t(u)`$ are continuous in $`(z,u,s)`$ where they are finite, so the claim extends to the points with $`(z^4-4z^2-1)(z^4+z^2-1)=0`$. ∎

## 6. Ansatz, Taylor coefficients, uniqueness

Expanding the closed form at $`u=0`$ (claim 1) gives $`\check L(0)=1`$ and $`\check L'(0)=h`$. The entries outside the nine operators of [CLP, (154)] are exactly linear in $`u`$. The $`u^2`$ coefficients agree with [CLP, (155)] as rational functions of $`z`$. (In (154) the operator of $`a_6`$ is printed equal to that of $`a_2`$. The values in (155) fit $`a_6`$ on $`P_1\sigma^+_2P_3P_4`$.)

**Lemma 6.** For $`z\ne0,\pm1`$ the linear map $`O\mapsto[Q_2,\sum_jO_{j,j+1,j+2,j+3}]`$ from the span of the nine operators to operators on the periodic chain with 6 sites is injective.

*Proof.* Its matrix has entries in $`\mathbb Z[z]`$ after multiplication by $`z^2(z^2-1)`$. The greatest common divisor of a set of its $`9\times9`$ minors has only the irreducible factors $`z,z-1,z+1`$ (exact computation, claim 1). So for every other $`z`$ some minor is not zero. ∎

**Proof of part 1.** By part 2, $`t(0)^{-1}t'(0)=Q_2`$ commutes with $`t(u)`$ (for $`L\ge4`$, where $`t(0)`$ is the translation and $`t'(0)=t(0)\sum_jh_{j,j+1,j+2,j+3}`$). So the Taylor coefficients of the closed form satisfy [CLP, (153)] at all orders. At order $`u^k`$ the unknown $`O_k`$ enters $`t(u)`$ only through $`t(0)\sum_j(O_k)_{j,j+1,j+2,j+3}`$. The other terms contain lower orders only. $`Q_2`$ commutes with $`t(0)`$, so the difference of two solutions at order $`k`$ with the same lower orders lies in the kernel of the map of Lemma 6. Hence the solution is unique at each order, by induction. ∎

The coefficients for $`k=0,\dots,10`$ are in `taylor_coefficients.json`. [CLP] prints only $`k=2`$ and says that $`k=2,\dots,10`$ were computed. For $`k\ge3`$ the agreement rests on the uniqueness, not on a comparison of numbers. As an extra test, claim 1 checks $`[Q_2,t(u)]=O(u^{11})`$ in rational arithmetic at $`z=3,\ 5/7,\ -11/4`$.

## 7. The function class

```math
\mathrm{disc}_u D=\frac{256\,(z^2+1)^5(z^4-4z^2-1)(z^4+z^2-1)^2}{z^4(z^2-1)^7}\quad\text{(claim 5)}.
```

As a binary quartic (a root at $`u=\infty`$ is allowed) $`D`$ has four distinct roots when this is not zero, so $`\mathcal C_z`$ is a smooth curve of genus 1. This includes the couplings with $`z^6-3z^4-z^2+1=0`$, where $`D`$ is a cubic. A curve of genus 1 has no non-constant map from the Riemann sphere (Riemann-Hurwitz). So $`(u,s)`$ cannot be parametrized by rational functions, nor by rational functions of an exponential. The entries generate the field $`\mathbb C(u,s)`$, because $`u`$ is an entry and `PNPN<PNPN` contains $`s`$ with a non-zero coefficient. So for real $`z\ne0,\pm1,\pm\varphi^{3/2},\pm\varphi^{-1/2}`$ the class is elliptic and not smaller.

At $`z^2=\varphi^{-1}`$, $`D`$ has one double root and two simple roots. At $`z^2=\varphi^3`$, $`D`$ has degree 2 with simple roots, so the double root is at $`u=\infty`$ (claim 5). In both cases $`s^2=D`$ is a rational curve with one node, and removing the node gives the multiplicative group. The entries are then rational functions of an exponential of the uniformizing variable $`\int du/s`$. Explicitly:
- At $`z^2=\varphi^3`$: $`D=1-(\sqrt5-1)u-\frac{5+\sqrt5}2u^2`$, and $`u=\big(1-\tfrac1{\sqrt5}\big)\big(\sin\theta-\sin\tfrac\pi{10}\big)`$, $`s=\cos\theta/\cos\tfrac\pi{10}`$. The point $`u=0`$, $`s=1`$ is $`\theta=\frac\pi{10}`$.
- At $`z^2=\varphi^{-1}`$: with $`S=\sin^2v/\sin^2\frac{2\pi}5`$, $`\ u=\dfrac{S-1}{1+\sqrt5-\sqrt5\,S}`$, $`\ s=-\dfrac{\sin2v}{\sin\frac{4\pi}5\,(1+\sqrt5-\sqrt5\,S)^2}`$. The point $`u=0`$, $`s=1`$ is $`v=-\frac{2\pi}5`$. This is the limit $`q\to0`$ of part 4 of the Theorem with $`v=2x-\frac{2\pi}5`$.

In both cases $`s^2=D(u,z)`$ is an identity over $`\mathbb Q(\sqrt5)`$ (claim 5). These are the two critical couplings of [CLP].

**The formulas of part 4.**
- $`z^2`$: by Lemma 4, $`c_1^2c_4^3/(c_2^3c_3^2)=c^{20}W_4^3/(W_2^3W_3^2)`$, and this equals $`2d-1`$ (exact check, claim 6).
- $`u(x)`$: the norms of $`u-u_0`$ and $`u-u_1`$ from $`\mathbb Q(d)(E_d)`$ to $`\mathbb Q(d)(X)`$ are computed exactly. The zeros of $`u-u_0`$ are $`2(2P)+2(7P)`$, so $`u`$ has degree 4 on $`E_d`$. $`7P=2P+5P`$ corresponds to $`x=\pi/5+\pi/2`$. The zeros of $`u-u_1`$ are also two double points. By Proposition 5 the point $`x`$ enters $`\check L`$ only through $`(u,s)`$, and $`s`$ is odd and $`u`$ is even under $`x\to\frac{2\pi}5-x`$, with $`u(x+\frac\pi2)=u(x)`$. (Reason: $`\mathcal C_z`$ has genus 1 and $`u`$ has degree 2 on it, so $`E_d\to\mathcal C_z`$ is an unramified map of degree 2. It identifies the two zeros $`2P`$ and $`7P`$ of $`u-u_0`$, since both have $`s=0`$. So its kernel is generated by $`5P`$, that is $`\pi/2`$. The involution $`s\to-s`$ of $`\mathcal C_z`$ has a quotient of genus 0, so it has the form $`x\to\mathrm{const}-x`$, and it fixes $`x=\pi/5`$ because $`s=0`$ there.) So $`\mathcal C_z=\mathbb C/(\frac\pi2\mathbb Z+\pi\tau\mathbb Z)`$ and the four roots of $`D`$ are the values of $`u`$ at $`\frac\pi5+\{0,\frac\pi4,\frac{\pi\tau}2,\frac\pi4+\frac{\pi\tau}2\}`$. The value at $`\frac\pi5+\frac{\pi\tau}2`$ is $`u`$ at $`2P+T`$, where $`T`$ and $`T+5P`$ are the two 2-torsion points of $`E_d`$ other than $`5P`$. Both give the same value, so this value lies in $`\mathbb Q(d)`$. It is a root of $`D`$ different from $`u_0`$, and the quadratic factor of $`D`$ is irreducible over $`\mathbb Q(d)`$, because its discriminant in $`u`$ is $`(z^2-1)(z^2+1)^3(z^4-4z^2-1)`$, which is not a square in $`\mathbb Q(z^2)`$. So the value is $`u_1`$. The function $`\big[\vartheta_1(2x-\frac{2\pi}5,q^2)/\vartheta_4(2x-\frac{2\pi}5,q^2)\big]^2`$ has periods $`\frac\pi2`$ and $`\pi\tau`$, a double zero at $`\frac\pi5`$ and a double pole at $`\frac\pi5+\frac{\pi\tau}2`$. So it is proportional to $`(u-u_0)/(u-u_1)`$, and $`u(0)=0`$ fixes the constant.
- $`s(x)`$: $`dx`$ is a holomorphic differential on $`\mathcal C_z`$, and so is $`du/s`$. The space of these is one-dimensional, so $`du/dx=\mathrm{const}\cdot s`$, and $`s(0)=1`$ gives $`s=u'(x)/u'(0)`$.
- $`u'(0)`$: $`u`$ is the entry `PPNP<PNPP`. The gauge operators change only one letter and do not contribute to this double flip at first order in $`x`$. So $`u'(0)`$ is this entry of $`\rho(\sigma)^{-1}X_2(-\sigma)X_3'(0)X_2(\sigma)`$, which is $`\rho(\sigma)^{-1}\cdot\frac{h(\sigma)}{\sqrt{h_1h_2}}\cdot\frac{h'(0)}{\sqrt{h_1h_2}}\cdot\frac{h(\lambda+\sigma)}{h_1}`$ with $`\rho(\sigma)=-h(\lambda+\sigma)^2/h_1^2`$. Since $`h(\sigma)=c_5`$, $`h(\lambda+\sigma)=c_7=c_3`$, $`h_1=c_2`$, $`h_2=c_4`$, this is $`-c_5h'(0)/(c_3c_4)`$.

**Range of the nome for real $`z`$.** This paragraph is not used in the Theorem. It uses the standard fact that every pair $`(\mathbb C/\Lambda,P)`$ with $`P`$ of exact order 10 has the form $`(E_d,P)`$ of Section 4 for exactly one good $`d`$. Let $`\tau=it`$ with $`t\gt 0`$ and $`\Lambda=\pi\mathbb Z+\pi\tau\mathbb Z`$, so the nome is real. The following points satisfy $`2P\equiv\lambda=\frac\pi5`$ and $`5P\equiv\sigma'`$, where $`\sigma'`$ is one of the three half periods:

| $`P`$ | shift $`\sigma'`$ | range of $`z^2=2d-1`$ |
|---|---|---|
| $`\frac\pi{10}`$ | $`\frac\pi2`$ | in $`(\varphi^{-1},1)`$ |
| $`\frac\pi{10}+\frac{\pi\tau}2`$ | $`\frac{\pi(1+\tau)}2`$ | in $`(1,\varphi^3)`$ |
| $`\frac\pi{10}+\frac{\pi(1+\tau)}2`$ | $`\frac{\pi\tau}2`$ | in $`(\varphi^3,\infty)`$ |

For $`\tau=\frac12+it`$, that is imaginary $`q`$, and $`P=\frac\pi{10}`$ the value lies in $`(0,\varphi^{-1})`$. Reason: in all four cases complex conjugation maps $`\Lambda`$ to itself and $`P`$ to $`P`$ modulo $`\Lambda`$. So $`d`$ is real. It depends continuously on $`t`$ and is never bad, so $`z^2`$ stays between two neighbouring bad values $`0,\varphi^{-1},1,\varphi^3,\infty`$. One sample value in each case decides which interval it is. The program computes four samples per case (claim 6), and they are monotone in $`t`$ and approach the ends of the intervals. That each interval is filled is seen numerically here and is not proved.

So with the shift $`\frac\pi2`$ of the Theorem, real and imaginary $`q`$ give only $`0\lt z^2\lt 1`$. For $`z^2\gt 1`$ the $`\tau`$ of the Theorem is the modular image that moves $`P`$ to $`\frac\pi{10}`$: $`\tau'=\frac{\tau}{5\tau+1}`$ in the second row and $`\tau'=\frac{\tau+1}{5\tau+6}`$ in the third. It is complex and can be close to the real axis. Two examples are $`\tau\approx0.18614+0.05079i`$ for $`z\approx1.68082`$ and $`\tau\approx0.17572+0.01483i`$ for $`z\approx2.63669`$ (other representatives of the same couplings exist).

Claim 6 also compares all these formulas with the closed form at complex nomes with 40-digit arithmetic. ∎

## 8. What is known before and what is new

- [CLP] found the model, computed the series to order 10 and printed order 2. It states: "While we computed the Lax operator of this model perturbatively, we were not able to compute it analytically to all orders in the spectral parameter. Identifying the function class which appears in the Lax operator would lead to a deeper understanding of the model."
- The elliptic weights $`X_i`$ and their Yang-Baxter equation are due to Andrews, Baxter and Forrester. [KA] built composite models from them with an alternating shift by the half period $`K`$ (here $`\frac\pi2`$) and a real nome $`0\le p\le1`$, $`p=q^2`$. In our relation between $`z`$ and $`q`$ this range corresponds to $`\varphi^{-1}\le z^2\lt 1`$ only. Their composite R-matrix [KA, (21)] at $`\phi=\pi/2`$ is our operator $`G=K_3`$. They wrote the resulting range-4 anyon chain at the critical point only. This is the closest earlier result.
- New here: the closed form in the normalization of [CLP], its commutation and uniqueness, the identification of the double golden chain at every generic coupling with the $`r=5`$ ABF weights at shift $`\pi/2`$ by an explicit gauge transformation, the one-site form $`X_2(x-\frac\pi2)X_3(x)X_2(\frac\pi2)`$ (valid for odd lengths too) together with the proof that the known composite R-matrix is its intertwiner, and the formulas for $`z`$ and $`u`$.

The entries depend on the normalization of the ansatz. Another gauge or another spectral parameter changes them.
