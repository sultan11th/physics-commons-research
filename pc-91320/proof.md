# One spacing cutoff for perfect reflection by two cracks in floating ice

## 1. Statement

Notation of the question. For $`m\ge 0`$ and $`d\gt 0`$ put $`c=1/(5+m)`$, $`f_m(s)=\dfrac{1+m-ms}{s^5+ms-1-m}`$,

```math
K(x)=\frac1\pi\,\mathrm{PV}\!\int_0^\infty f_m(s)\cos(sx)\,ds,\qquad G(x)=K(x)+c\sin x,\qquad a_1=-d/2,\ a_2=d/2,
```

and $`v(x)=\sum_j[P_jG(x-a_j)+Q_jG'(x-a_j)]`$ with real $`P_j,Q_j`$. The value $`m`$ is counted at spacing $`d`$ if some choice has $`v(a_j)=v'(a_j)=0`$ for $`j=1,2`$ and $`\sum_j(P_j+iQ_j)e^{-ia_j}\neq0`$. $`N(d)`$ is the number of distinct counted $`m\ge0`$.

**Theorem.** There is exactly one $`d_*\gt 0`$ with $`N(d)=2`$ for $`0\lt d\lt d_*`$, $`N(d_*)=1`$ and $`N(d)=0`$ for $`d\gt d_*`$. Moreover

* $`0.10827090577\le d_*\le 0.10827090580`$, and the single counted value at $`d_*`$ lies in $`[0.03597625,\,0.03597627]`$,
* every counted $`m`$, at every spacing, satisfies $`0\lt m\lt 0.0394`$.

The proof is computer assisted. Sections 2 to 6 reduce the theorem to finitely many strict inequalities on boxes. The program `verify.py` proves these inequalities in interval arithmetic with outward rounding. The boxes come from `certificate.json`, which stores subdivision trees. The program replays the trees and does not search.

Credit. The determinant with its parity split, the two dark tests, the series of $`K`$ in powers of $`x`$ and $`\log x`$, the convexity idea for $`d\to0`$, and a local certificate of the fold are due to the note of Zhang and Cui (see `sources.md`). They are proved again here so that the text is complete. New are the global statements.

The numbers in the theorem are exact decimals. The program tests them through intervals that contain the decimal, or through a double that lies on the safe side of it. The constants $`0.11`$, $`0.107`$, $`0.001`$, $`0.841`$, $`0.01`$ only separate regions of the proof. They denote the double precision numbers nearest to them. Regions that meet share the same number, so no gap occurs, and the theorem does not depend on their last digit.

## 2. Reduction to a determinant

$`f_m=O(s^{-4})`$, so $`K`$ is even and $`C^2`$. Put $`A=K(0)`$, $`B=K''(0)`$, $`p=K(d)`$, $`q=K'(d)`$, $`r=K''(d)`$, $`u=\cos(d/2)`$, $`w=\sin(d/2)`$.

**Lemma 1.** The four conditions $`v(a_1)=v'(a_1)=v(a_2)=v'(a_2)=0`$ on $`(P_1,Q_1,P_2,Q_2)`$ have determinant

```math
Z=R_+R_-+4c^2L_+L_-,
```

```math
R_+=(A+p)(r-B)-q^2,\quad R_-=(A-p)(-B-r)-q^2,
```

```math
L_+=(r-B)u^2+2quw+(A+p)w^2,\quad L_-=(-B-r)w^2+2quw+(A-p)u^2 .
```

*Proof.* $`G(0)=A`$, $`G'(0)=c`$, $`G''(0)=B`$, $`G(\pm d)=p\pm c\sin d`$, $`G'(\pm d)=\pm q+c\cos d`$, $`G''(\pm d)=r\mp c\sin d`$. The matrix with rows $`v(a_1),v'(a_1),v(a_2),v'(a_2)`$ is

```math
\begin{pmatrix}A&c&p-c\sin d&-q+c\cos d\\ c&B&-q+c\cos d&r+c\sin d\\ p+c\sin d&q+c\cos d&A&c\\ q+c\cos d&r-c\sin d&c&B\end{pmatrix}.
```

With $`\sin d=2uw`$, $`\cos d=u^2-w^2`$ the formula is a polynomial identity modulo $`u^2+w^2=1`$. Claim 1 of the program checks it with exact algebra, for the version with the extra scale factor $`k`$ used in Section 4 ($`k=1`$ is the present case). $`\square`$

**Lemma 2 (dark tests).** If $`Z(m,d)\ne0`$ then $`m`$ is not counted. If $`Z(m,d)=0`$ and

```math
D_1:=-(A+p)w-qu\ne0,\qquad D_2:=qu-(B+r)w\ne0,
```

then $`m`$ is counted.

*Proof.* If $`Z\neq0`$ only the zero vector satisfies the conditions, and its incident amplitude is zero. Let $`Z=0`$ and take a real nonzero null vector. Suppose $`\sum_j(P_j+iQ_j)e^{-ia_j}=0`$. Then $`\sum_j[P_j\sin(x-a_j)+Q_j\cos(x-a_j)]=\mathrm{Im}\,(e^{ix}\sum_j(P_j+iQ_j)e^{-ia_j})=0`$ for all $`x`$, so the sine part of $`G`$ drops out and the vector solves the same conditions with $`K`$ in place of $`G`$. The reflection $`x\to-x`$ maps $`(P_1,Q_1,P_2,Q_2)`$ to $`(P_2,-Q_2,P_1,-Q_1)`$. It preserves the conditions for the even kernel $`K`$, and it maps the amplitude to its complex conjugate because $`a_2=-a_1`$. So the even and the odd part of the vector are also null vectors with zero amplitude, and one of them is nonzero.

Even part: $`(P_2,Q_2)=(P,Q)`$ and $`(P_1,Q_1)=(P,-Q)`$. The amplitude is $`2(Pu+Qw)`$, so $`(P,Q)`$ is a nonzero multiple of $`(-w,u)`$. The condition $`v(a_2)=0`$ reads $`(A+p)P-qQ=0`$, that is $`D_1=0`$.

Odd part: $`(P_2,Q_2)=(P,Q)`$ and $`(P_1,Q_1)=(-P,Q)`$. The amplitude is $`2i(Qu-Pw)`$, so $`(P,Q)`$ is a nonzero multiple of $`(u,w)`$. The condition $`v'(a_2)=0`$ reads $`-qP+(B+r)Q=0`$, that is $`D_2=0`$.

Both cases contradict the hypothesis, so the amplitude of the null vector is not zero. $`\square`$

## 3. Two formulas for the kernel

**Scaling.** Put $`k=(1+m)^{-1/4}\in(0,1]`$, $`a=1-k^4`$ and $`x=d/k`$. With $`s=t/k`$ one finds $`f_m(t/k)=\dfrac{k-at}{t^5+at-k}`$, because $`(1+m)k^4=1`$ and $`mk^4=a`$. Hence $`K(d)=k^{-1}K_s(x)`$, where $`K_s`$ is the kernel with symbol $`(k-at)/(t^5+at-k)`$, pole at $`t=k`$ and residue $`c_s=k^5/(1+4k^4)`$ there. The determinant in the new unit of length is $`Z_s=k^8Z`$, since the entries of the matrix scale as $`k^{-1-i-j}`$ with $`i,j\in\{0,1\}`$ the derivative orders of row and column. So $`Z`$ and $`Z_s`$ have the same sign.

Both charts have the symbol $`f=(\kappa-at)/(t^5+at-\kappa)`$ with real root $`k`$.

* Chart 1: $`a=m`$, $`\kappa=1+m`$, $`k=1`$, used for $`0\le m\le1.3`$.
* Chart 2: $`a=1-k^4`$, $`\kappa=k`$, used for $`0\lt k\le1`$.

From here on $`K,A,B,c,Z`$ refer to the chart in use, and $`x`$ is the spacing in its units.

**Roots.** In both charts $`t^5+at-\kappa`$ has the simple real root $`k`$, one root $`z_1`$ in the open first quadrant, one root $`z_2`$ in the open second quadrant, and the conjugates. The program proves this for all parameters. It covers the parameter range by 4096 intervals. On each it takes a fixed point $`\tilde z`$ and uses the fact that a polynomial $`D`$ of degree 5 has a root within $`5|D(\tilde z)/D'(\tilde z)|`$ of $`\tilde z`$ (since $`|D'/D|\le\sum_j|\tilde z-z_j|^{-1}`$). The two discs, their conjugates and the real root are shown to be disjoint, with real part above $`0.05`$ or below $`-0.05`$ and imaginary part above $`0.4`$ in the upper discs. So the five roots are distinct, each disc holds exactly one, and the roots are smooth functions of the parameter.

For a root $`z`$ put $`w_z=z^5/(5z^4+a)`$. This is the residue of $`f`$ at $`z`$, because $`\kappa-az=z^5`$. Put $`\ell_z=\log(-z)`$ (principal value) for $`z\ne k`$, $`\ell_k=\log k`$, and

```math
P_n=\sum_zw_zz^n,\qquad L_n=\sum_zw_zz^n\ell_z .
```

Both are real and satisfy $`X_{n+5}=\kappa X_n-aX_{n+1}`$. Expanding $`f=\sum_zw_z/(t-z)=\sum_nP_nt^{-n-1}`$ at infinity gives $`P_0=P_1=P_2=0`$, $`P_3=-a`$, $`P_4=\kappa`$.

**Lemma 3 (small $`x`$).** For $`x\gt 0`$, with $`H_n=\sum_{j\le n}1/j`$ and Euler's constant $`\gamma`$, for $`i=0,1,2`$,

```math
K^{(i)}(x)=[i=0]\,A+B\frac{x^{2-i}}{(2-i)!}+\sum_{n\ge3}\frac{x^{n-i}}{(n-i)!}\,\epsilon_{n,i},
```

```math
\epsilon_{n,i}=\frac{(-1)^{n/2}}{\pi}\big[(H_{n-i}-\gamma-\log x)P_n-L_n\big]\ (n\text{ even}),\qquad \epsilon_{n,i}=\tfrac12(-1)^{(n+1)/2}P_n\ (n\text{ odd}),
```

and $`A=-L_0/\pi`$, $`B=L_2/\pi`$.

*Proof.* For $`s\gt 0`$ and $`z\notin[0,\infty)`$ we have $`\int_0^\infty e^{-st}(t-z)^{-1}dt=e^{-sz}E_1(-sz)`$. The classical expansion $`e^{\zeta}E_1(\zeta)=\sum_n\frac{\zeta^n}{n!}(H_n-\gamma-\log\zeta)`$ with $`\zeta=-sz`$ and $`\log(-sz)=\log s+\log(-z)`$ gives $`\sum_n\frac{(-sz)^n}{n!}(H_n-\gamma-\log s-\ell_z)`$. For $`z=k`$ the principal value is the mean of the limits from above and below, where $`\log(-z)`$ tends to $`\log k\mp i\pi`$, so the same formula holds with $`\ell_k=\log k`$. Multiply by $`w_z`$ and sum:

```math
\mathrm{PV}\!\int_0^\infty f(t)e^{-st}dt=\sum_n\frac{(-s)^n}{n!}\big[(H_n-\gamma-\log s)P_n-L_n\big].
```

Both sides are analytic in $`\mathrm{Re}\,s\gt 0`$, so the identity holds there with the principal logarithm. Let $`s\to-ix`$. The left side tends to $`\mathrm{PV}\int f(t)e^{itx}dt`$, because $`f=O(t^{-4})`$ at infinity and because near the pole $`f`$ is $`w_k/(t-k)`$ plus a bounded function while $`e^{-st}`$ is smooth uniformly in $`s`$. On the right $`(-s)^n\to(ix)^n`$ and $`\log s\to\log x-i\pi/2`$. Take the real part and divide by $`\pi`$. For even $`n`$ this gives the stated coefficient, and for odd $`n`$ it gives $`\mathrm{Re}(i^{n+1})P_n/2=(-1)^{(n+1)/2}P_n/2`$. The terms $`n=0,2`$ have $`P_n=0`$ and give $`A`$ and $`Bx^2/2`$, and $`n=1`$ vanishes. The series and its derivatives converge locally uniformly for $`x\gt 0`$, and $`\frac{d}{dx}\big[\frac{x^j}{j!}(H_j-\log x)\big]=\frac{x^{j-1}}{(j-1)!}(H_{j-1}-\log x)`$ for $`j\ge1`$. All terms with $`n\ge3`$ tend to zero for $`x\to0`$ and $`i\le2`$, so $`A=K(0)`$ and $`B=K''(0)`$ by continuity. $`\square`$

**Lemma 4 (large $`x`$).** For $`x\gt 0`$

```math
K(x)=-c\sin(kx)+\mathrm{Re}\big(2iw_1e^{iz_1x}\big)+I(x),\qquad I(x)=\frac1\pi\int_0^\infty\frac{\kappa\,t^5e^{-tx}}{(t^5+at)^2+\kappa^2}\,dt ,
```

where $`w_1=w_{z_1}`$ and $`c=w_k`$.

*Proof.* Turn the contour of $`\mathrm{PV}\int_0^\infty f(t)e^{itx}dt`$ to the positive imaginary axis. The arc at infinity gives nothing as $`f=O(t^{-4})`$. On the imaginary axis $`t=is`$ the denominator is $`i(s^5+as)-\kappa\ne0`$. The pole $`z_1`$ contributes $`2\pi iw_1e^{iz_1x}`$ and the pole $`k`$ on the contour contributes $`\pi iw_ke^{ikx}`$. So $`\pi K(x)=\mathrm{Re}(2\pi iw_1e^{iz_1x})-\pi w_k\sin kx-\int_0^\infty\mathrm{Im}f(is)e^{-sx}ds`$. Since $`f(is)=-1+\dfrac{is^5}{i(s^5+as)-\kappa}`$, we get $`\mathrm{Im}f(is)=-\dfrac{\kappa s^5}{(s^5+as)^2+\kappa^2}`$. $`\square`$

The functions $`I`$, $`-I'`$, $`I''`$ are positive and decreasing in $`x`$. They are bounded above and below by sums over a fixed partition of $`[0,6]`$ in $`t`$, using that $`t^5`$ and $`t^5+at`$ increase. In the first cell the bound $`\kappa t^5/((at)^2+\kappa^2)\le t^4/(2a)`$ is used when the parameter box touches $`k=0`$. On $`t\ge6`$ the integrand is at most $`\kappa t^{j-5}e^{-tx}`$ for the $`j`$-th moment, so the rest is at most $`6^{j-5}e^{-6x}/x`$.

## 4. The cancelled form of the determinant

Write

```math
K=A+\tfrac12Bx^2+x^3F_0,\quad K'=Bx+x^2F_1,\quad K''=B+xF_2,\quad S=2(F_0-F_1)+\tfrac12F_2 .
```

By Lemma 3, $`F_i=\sum_{n\ge3}x^{n-3}\epsilon_{n,i}/(n-i)!`$. Let $`\mathcal N\gt 0`$ be any number, $`\hat F_i=F_i/\mathcal N`$, $`\hat S=S/\mathcal N`$, $`\rho=x/\mathcal N`$, $`y=kx`$, and let $`U_2,V_2,W_2,T`$ be the entire even functions of $`y`$ given by

```math
\cos^2\tfrac y2=1+y^2U_2,\quad \frac{\sin^2(y/2)}{y^2}=\tfrac14+y^2V_2,\quad \frac{\sin(y/2)\cos(y/2)}{y}=\tfrac12+y^2W_2,\quad 2\sin\tfrac y2-y\cos\tfrac y2=y^3T .
```

**Lemma 5.** With $`\Lambda=2A+\frac12Bx^2+x^3F_0`$ and $`Q=B+xF_1`$,

```math
\frac{Z}{x^4\mathcal N^2}=\hat R_+\hat R_-+4c^2k^2\hat L_+\hat L_-,
```

```math
\hat R_+=\Lambda\hat F_2-\rho Q^2,\qquad \hat R_-=B\hat S+x\mathcal N(\hat F_0\hat F_2-\hat F_1^2),
```

```math
\hat L_+=\hat F_2\cos^2\tfrac y2+\rho k^2\Big[2Q\big(\tfrac12+y^2W_2\big)+k^2\Lambda\big(\tfrac14+y^2V_2\big)\Big],
```

```math
\hat L_-=-\tfrac12\hat S+y^2\big(2\hat F_1W_2-\hat F_2V_2-\hat F_0U_2\big)-\tfrac12\rho Bk^4x^2T^2 .
```

In chart 1 also $`D_1/d=-\Lambda\dfrac{\sin(d/2)}d-Q\cos\tfrac d2`$ and $`\dfrac{D_2}{d^2\mathcal N}=\hat F_1\cos\tfrac d2-\hat F_2\dfrac{\sin(d/2)}d-\rho BT`$.

*Proof.* The first four are polynomial identities after inserting the definitions. Claim 1 checks them with exact algebra. The key point is $`S`$: the terms of $`R_-`$ and $`L_-`$ in which the large terms cancel combine to $`S`$. The formula for $`D_1`$ is the definition. For $`D_2=qu-(B+r)w`$ insert $`q=Bd+d^2F_1`$ and $`r=B+dF_2`$. The $`B`$ terms give $`-B(2w-du)=-Bd^3T`$. $`\square`$

In $`S`$ the logarithm of the term $`n=4`$ has the factor $`\frac2{4!}-\frac2{3!}+\frac1{2\cdot2!}=0`$. The program stores this zero exactly, so the logarithm really cancels in $`S`$ at leading order.

The program evaluates $`\hat F_i`$ from $`\alpha=a/\mathcal N`$, $`\lambda=x\log(1/x)/\mathcal N`$ and $`\rho`$. The term $`n=3`$ is $`-\alpha/12,-\alpha/4,-\alpha/2`$ for $`i=0,1,2`$ and $`\alpha/12`$ for $`S`$. For even $`n\ge4`$ the bracket is $`\lambda P_n+\rho[(H_{n-i}-\gamma)P_n-L_n]`$. Five choices are used.

| form | $`\mathcal N`$ | variables | $`\alpha`$ | $`\lambda`$ | $`\rho`$ |
|---|---|---|---|---|---|
| $`W=Z/d^6`$ | $`d`$ | $`b=m/d`$, $`d`$ | $`b`$ | $`\log(1/d)`$ | $`1`$ |
| $`\hat W=Z/(d^6H^2)`$ | $`dH`$ | $`\beta=m/(dH)`$, $`\nu=1/H`$, $`\eta=dH`$ | $`\beta`$ | $`1-3\nu`$ | $`\nu`$ |
| $`Z/(d^4m^2)`$ | $`m`$ | $`m`$, $`\zeta=dH/m`$, $`\nu`$ | $`1`$ | $`\zeta(1-3\nu)`$ | $`\zeta\nu`$ |
| $`Z/d^4`$ | $`1`$ | $`m`$, $`d`$ | $`m`$ | $`d\log(1/d)`$ | $`d`$ |
| $`Z_s/x^4`$ | $`1`$ | $`k`$, $`x`$ (and $`\tau=x\log(1/x)`$) | $`a`$ | $`\tau`$ | $`x`$ |

Here $`H=\log(1/d)+3`$. In the second and third row everything is a convergent expression in the listed variables, which stay in a bounded set as $`d\to0`$. So the limit $`d\to0`$ is covered by finitely many boxes that contain $`\nu=0`$ and $`\eta=0`$, with the variables treated as independent. No separate asymptotic argument is needed.

**Lemma 6 (tails of the series).** Let the sums for $`\hat F_i,\hat S`$ stop before $`n=n_0\ge8`$, let $`x\le X\le4`$. The omitted part, and its derivatives used by the program (first and second in the first variable, first in the second variable), are at most

```math
\sum_{n\ge n_0}200\,M\,2^nX^{n-6}\frac{(n+2)^2}{(n-2)!},\qquad M=12 .
```

*Proof.* For a function $`g`$ of the parameter ($`m`$ or $`k`$) put $`\|g\|=|g|+|g'|+\frac12|g''|`$. This is submultiplicative. In chart 1 with $`m\le1.3`$ we have $`\|\kappa\|+2\|a\|\le3.3+4.6\lt 32`$. In chart 2, $`\|a\|=1-k^4+4k^3+6k^2\le10`$ and $`\|\kappa\|\le2`$, so $`\|\kappa\|+2\|a\|\le22\lt 32`$. Hence, if $`\|X_n\|\le M2^n`$ for $`n\le4`$, the recurrence gives $`\|X_{n+5}\|\le M2^n(\|\kappa\|+2\|a\|)\le M2^{n+5}`$ for all $`n`$. For $`L_n`$ the start is checked from the tables (Section 5). For $`P_n`$ it follows from $`\|a\|/8\le1.25`$ and $`\|\kappa\|/16\le1`$.

The factors $`1/(n-i)!`$, and their combination in $`S`$, are at most $`2.5/(n-2)!`$, and with the harmonic numbers at most $`2.5H_n/(n-2)!`$. Also $`H_n+\gamma+1\le n+2`$ and $`2.5/\pi\lt 1`$. So a term and its first derivative in the first variable are at most $`M2^nx^{n-4}(n+2)(|\lambda|+\rho)/(n-2)!`$, and the second derivative is at most twice this. The derivative of the parameter with respect to the first variable is at most 1 in every form, and $`\lambda,\rho`$ do not depend on it wherever that derivative is used. For the second variable, $`x\,|\partial_xm|=m\le1.3`$ in the first form and the parameter does not depend on $`x`$ otherwise, so the derivative is at most

```math
M2^nx^{n-5}\frac{n+2}{(n-2)!}\big[(n-2.7)(|\lambda|+\rho)+x|\lambda_x|+x|\rho_x|\big].
```

It remains to check that $`x^2(|\lambda|+\rho)`$ (doubled where the second derivative is used) and $`x(|\lambda|+\rho+x|\lambda_x|+x|\rho_x|)`$ are at most 200. For the first form $`x\le0.11`$, and the four products $`x\log(1/x)`$, $`x`$, $`x\cdot x|\lambda_x|=x`$ and $`0`$ are below $`0.25`$. For the last two forms $`x\le4`$, $`|\lambda|\le5.6`$, $`\rho\le4`$, $`x|\lambda_x|\le9.6`$ and $`x|\rho_x|\le4`$, so the two quantities are at most $`154`$ and $`93`$. In the other forms $`|\lambda|\le1.54`$, $`\rho\le1`$ and $`x\le0.2`$. $`\square`$

The program chooses $`n_0`$ so that the sum is below $`0.5\cdot10^{-14}`$ (terms up to $`n=78`$ are summed, later terms fall by more than a factor 5 each) and widens every component by $`10^{-14}`$. The four trigonometric series are summed with 16 terms for $`y^2\le16`$. The first omitted term and its derivatives are below $`2\cdot10^{-18}`$, and $`10^{-15}`$ is added.

## 5. Enclosures

**Arithmetic.** An interval is a pair of doubles. After every operation both ends move outward by one floating point neighbour, which is rigorous since IEEE operations are correctly rounded. A comparison with an undefined value counts as a failure. The library functions exp, log, sin, cos and arctan are not trusted. The exponential is summed as a series after scaling. For the logarithm the library value $`y`$ is only a guess, corrected through $`\frac{e}{1+e}\le\log(1+e)\le e`$ with $`e=t e^{-y}-1`$. Sine and cosine are Taylor sums for $`|t|\le10`$. The argument of a complex number is a guess $`\theta`$ corrected through $`|\arctan q|\le|q|`$ after rotation by $`-\theta`$.

**Tables of $`L_n`$.** On the middle point $`c_j`$ of each of 4096 parameter cells the program encloses $`L_n,L_n',L_n''`$ ($`n\le4`$) with truncated Taylor arithmetic applied to the roots. On each whole cell it encloses $`L_n'''`$. Let $`M_3`$ be the largest value of $`|L_n'''|/6`$. The table is used only for parameters inside its proven range. An interval end below zero, which can come only from outward rounding at $`m=0`$ or $`k=0`$, is cut off at zero, and any other argument outside the range stops the program. Taylor's formula at $`c_j`$ gives, with $`t`$ the distance to $`c_j`$, errors at most $`M_3|t|^3`$, $`3M_3t^2`$ and $`6M_3|t|`$ for $`L_n`$, $`L_n'`$, $`L_n''`$. In chart 2 the real root adds $`k^{5+n}\log k/(1+4k^4)`$, whose third derivative stays bounded as $`k\to0`$. The bound $`-1/e\le k\log k\le0`$ is used on the cell at $`0`$.

**Certificate.** A tree is a list of digits, one for each box: leaf, halve the first variable, halve the second variable, or outside the region. The program rejects a tree with a wrong length, an unknown digit or an open branch, tests every leaf, and checks that every box marked as outside really lies outside the region.

**Boxes.** To prove that a function is positive on a box the program uses either its interval value on the box or the mean value form: the lower bound at the midpoint minus the sum of the half widths times the bounds of the partial derivatives on the box. Partial derivatives come from forward differentiation of the formulas of Lemma 5.

**Large $`x`$.** Write $`K=-c\sin kx+e_0`$, $`K'=-ck\cos kx+e_1`$, $`K''=ck^2\sin kx+e_2`$ with $`e_0,e_1,e_2`$ enclosed by Lemma 4. The matrix of Lemma 1 becomes 
```math
\begin{pmatrix}\mathcal M&\mathcal U\\\mathcal E&\mathcal M\end{pmatrix}
```
 with

```math
\mathcal M=\begin{pmatrix}A&ck\\ck&B\end{pmatrix},\ \mathcal E=\begin{pmatrix}e_0&e_1\\e_1&e_2\end{pmatrix},\ \mathcal U=\begin{pmatrix}e_0-2c\sin kx&2ck\cos kx-e_1\\2ck\cos kx-e_1&e_2+2ck^2\sin kx\end{pmatrix}.
```

Let $`\Delta=c^2k^2-AB=-\det\mathcal M`$. If $`\Delta\gt 0`$ then

```math
Z=-\Delta\det\big(\mathcal M+\Delta^{-1}\mathcal E\,\mathrm{adj}(\mathcal M)\,\mathcal U\big).
```

The program shows $`\Delta\gt 0`$ and that the last determinant is negative. For all $`x\ge10`$ at once it uses $`|\sin|,|\cos|\le1`$, the bound $`2|w_1||z_1|^je^{-10\,\mathrm{Im}z_1}`$ for the exponential part and $`0\le|I^{(j)}(x)|\le|I^{(j)}(10)|`$.

## 6. The inequalities and the end of the proof

Take $`0.001=d_0\lt d_1\lt \dots\lt d_{27}=0.11`$ with $`d_j=0.001\cdot1.2^j`$ for $`j\le25`$ and $`d_{26}=0.107`$. For $`d\in[d_j,d_{j+1}]`$ let $`b_j`$ be the stored number close to $`0.65(\log(1/d_j)+3)`$, and put $`\bar b=b_j`$ there. For $`d\le0.001`$ put $`\bar b=0.65H`$. At a common end of two intervals either value may be used. The *strip* is the set $`0\lt d\le0.11`$, $`0\le m\le d\,\bar b`$.

The program proves the following.

* **(I1)** On the strip, $`\partial_b^2W\gt 0.0019`$ for $`d\ge0.001`$ and $`\partial_\beta^2\hat W\gt 0.0019`$ for $`d\le0.001`$ (these are the same quantity, since $`W=H^2\hat W`$ and $`b=H\beta`$). Also $`D_1/d\gt 0`$ and $`D_2/(d^2\mathcal N)\lt 0`$ on the strip.
* **(I2)** $`W(0,d)\gt 0`$ for $`0\lt d\le0.11`$. For $`d\le0.001`$ the quantity $`W(0,d)/H`$ is bounded below by a positive number, uniformly in $`d`$. Here $`S`$ is summed separately with $`d\log(1/d)\le\eta`$, because it has no leading logarithm.
* **(I3)** For $`0\lt d\le0.107`$ there is $`b\in(0,\bar b)`$ with $`W(b,d)\lt 0`$. For $`d\le0.001`$ this $`b`$ is $`0.15H`$. Above it is constant on each of 16 intervals listed in the certificate.
* **(I4)** $`Z\gt 0`$ for $`0\lt d\le0.11`$ and $`d\,\bar b\le m\le1`$.
* **(I5)** $`Z\gt 0`$ in chart 2 for $`x\ge0.01`$, except on boxes that lie in $`\{k\ge0.841,\ kx\lt 0.11\}`$. $`Z\gt 0`$ also for $`0\lt k\le0.841`$, $`0\lt x\le0.01`$. The series of Lemma 3 is used for $`x\le4`$ and Lemma 4 for $`x\ge4`$.
* **(I6)** For $`d\in[0.107,0.11]`$: $`\partial_bW(0,d)\lt 0`$, $`\partial_bW(\bar b,d)\gt 0`$, and $`\partial_dW\gt 4.3\cdot10^{-5}`$ at every point of the strip with $`\partial_bW=0`$.
* **(I7)** $`W(b_c,d^-)\lt 0`$ and $`W(b_c,d^+)-\dfrac{(\partial_bW(b_c,d^+))^2}{2\cdot0.0019}\gt 0`$ with $`d^-=0.10827090577`$, $`d^+=0.10827090580`$, $`b_c=0.33227967`$. The program uses the certified lower bound of $`\partial_b^2W`$ on the last interval in place of $`0.0019`$, which is larger. The two values are of the order $`5\cdot10^{-15}`$, so the program also requires them to exceed the width of their enclosures (below $`2.3\cdot10^{-15}`$). For $`d\in[d^-,d^+]`$, $`\partial_bW\lt 0`$ at $`m=0.03597625`$ and $`\partial_bW\gt 0`$ at $`m=0.03597627`$.
* **(I8)** $`Z\gt 0`$ for $`0.0394\le m\le0.41`$, $`0.001\le d\le0.11`$.

*All zeros lie in the strip.* Let $`Z(m,d)=0`$. If $`d\ge0.11`$, then $`x=d/k\ge0.11`$ and $`kx=d`$ is not below $`0.11`$, so (I5) excludes the zero. If $`d\lt 0.11`$ and $`m\ge1`$, then $`k\le2^{-1/4}\lt 0.841`$ and (I5) excludes it, for $`x\ge0.01`$ and for $`x\le0.01`$. So $`d\lt 0.11`$ and $`m\lt 1`$, and (I4) gives $`m\lt d\,\bar b`$. In particular $`N(d)=0`$ for $`d\ge0.11`$.

*Zeros in the strip are counted values and conversely.* By (I1) both dark tests are nonzero on the strip. Lemma 2 shows that the counted $`m`$ are exactly the zeros of $`W(\cdot,d)`$ in $`[0,\bar b]`$.

*The case $`0\lt d\le0.107`$.* $`W(\cdot,d)`$ is strictly convex on $`[0,\bar b]`$ by (I1), positive at both ends by (I2) and (I4), and negative somewhere by (I3). So it has exactly two zeros and $`N(d)=2`$.

*The case $`0.107\le d\le0.11`$.* Let $`g(d)=\min_{0\le b\le\bar b}W(b,d)`$. By (I1) and the first two parts of (I6) the minimum is attained at one interior point $`b(d)`$ with $`\partial_bW(b(d),d)=0`$. As $`\partial_b^2W\gt 0`$, the implicit function theorem shows that $`b(d)`$ is continuously differentiable, and $`g'(d)=\partial_dW(b(d),d)\gt 0`$ by (I6). By (I3) $`g(0.107)\lt 0`$, and $`g(0.11)\gt 0`$ because there are no zeros at $`d=0.11`$ and $`W\gt 0`$ at the ends. So $`g`$ has exactly one zero $`d_*`$, with $`g\lt 0`$ before and $`g\gt 0`$ after. By strict convexity and the positive end values, $`W(\cdot,d)`$ has two zeros for $`d\lt d_*`$, one zero $`b(d_*)`$ for $`d=d_*`$ and none for $`d\gt d_*`$.

Together with the first case and with $`N(d)=0`$ for $`d\ge0.11`$ this proves the count.

*Location.* (I7) gives $`g(d^-)\lt 0`$. Taylor's formula with $`\partial_b^2W\ge\mu`$ gives $`W(b,d^+)\ge W(b_c,d^+)-(\partial_bW(b_c,d^+))^2/(2\mu)\gt 0`$ for all $`b`$ in the strip, so $`g(d^+)\gt 0`$. Hence $`d^-\lt d_*\lt d^+`$. The last part of (I7) and convexity place $`d_*b(d_*)`$ between $`0.03597625`$ and $`0.03597627`$.

*Bound for $`m`$.* Let $`m`$ be counted at $`d`$. Then $`m\gt 0`$ by (I2). For $`d\le0.001`$ we have $`m\le0.65\,dH\le0.65\cdot0.001\cdot(\log1000+3)\lt 0.0394`$, since $`dH`$ increases in $`d`$. For $`0.001\le d\lt 0.11`$ we have $`m\le d\,\bar b\lt 0.41`$, and (I8) gives $`m\lt 0.0394`$. $`\blacksquare`$

## 7. What is checked by program and what is not

The program proves the polynomial identities of Lemmas 1 and 5 and the inequalities (I1) to (I8). Lemmas 2 to 6 and the deduction above are written proofs. The program also compares its enclosures with an evaluation that shares no formula with them except the roots: the full four by four determinant, built from exponential integrals with 100 digits, at random points of the certified boxes. The exponential integral formula is compared with the principal value integral of the question at three points. At $`d^-`$ and $`d^+`$ the evaluation with 100 digits gives $`W(b_c,d^-)\approx-6.18\cdot10^{-15}`$ and $`W(b_c,d^+)\approx5.34\cdot10^{-15}`$, inside the enclosures and with the signs used in (I7).

Lemmas 3, 4 and 6 are proved by hand, and the padding $`10^{-14}`$ rests on Lemma 6. Two tests support them. The omitted terms of $`F_0,F_1,F_2,S`$ (80 terms after the cut) and their first derivatives, computed with 60 digits at 18 parameter points in both charts, are at most $`3\cdot10^{-27}`$. The full series of Lemma 3 and the exponential integral form of the kernel agree within $`10^{-50}`$ at $`x=4`$ for three values of $`k`$. All these comparisons are tests, not part of the proof.
