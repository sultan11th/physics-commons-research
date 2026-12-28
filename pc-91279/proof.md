# The late returns of two opposite neutrino beams have an Airy profile

## 0. Statement

**Model.** Two spins of length n/2, Hamiltonian $`J_B^z-J_A^z+\frac2n J_A\cdot J_B`$, start $`m_A=-n/2`$, $`m_B=n/2`$. On the states $`|k\rangle`$ with $`m_A=-n/2+k`$, $`m_B=n/2-k`$ the first term is $`n-2k`$, the term $`\frac2n J_A^zJ_B^z`$ is $`-\frac2n(\frac n2-k)^2=-\frac n2+2k-\frac{2k^2}n`$, and $`\frac1n(J_A^+J_B^-+J_A^-J_B^+)`$ has the entry $`\frac1n\sqrt{(n-k)(k+1)}\sqrt{(k+1)(n-k)}=(k+1)(1-k/n)`$ between k and k+1. After subtracting n/2 this is the matrix of the question,

```math
(H_n)_{kk}=-2k^2/n,\qquad (H_n)_{k,k+1}=(k+1)(1-k/n),\qquad 0\le k\le n .
```

$`p_n(t)=|\langle0|e^{-itH_n}|0\rangle|^2`$, $`L_n=\log(8n)`$, $`m=\lfloor\log n\rfloor`$, $`b=\gamma_E+\log2`$, $`d=(7\zeta(3)/4)^{1/3}`$.

**Functions.** For real E put

```math
\rho(E)=\frac1{2\cosh(\pi E/2)},\quad \varphi(E)=-E\log2+2\arg\Gamma\big(\tfrac{1-iE}2\big),\quad h(E)=L_nE+\varphi(E),\quad \varpi=2-\pi,
```

with the continuous argument that vanishes at E=0. Let $`\psi_0`$ be the digamma function and

```math
\psi(E)=b-\varphi'(E)=\gamma_E+2\log2+\operatorname{Re}\psi_0\big(\tfrac{1+iE}2\big)=\sum_{k\ge0}\frac{(E/2)^2}{u_k(u_k^2+(E/2)^2)},\quad u_k=k+\tfrac12. \tag{0.1}
```

The series is the standard partial fraction series of the digamma function together with $`\psi_0(1/2)=-\gamma_E-2\log 2`$.

**Theorem A (spectral measure at the start state).** There are $`c\gt 0`$, $`c_0\gt 0`$, C and $`n_0`$ such that the following holds for $`n\ge n_0`$. For each integer j with $`2\pi j-n\varpi\in h([-c_0\log n,c_0\log n])`$ let $`e_j`$ be the unique solution in that interval of

```math
h(e_j)+n\varpi=2\pi j,\qquad\text{and let}\qquad w_j=\frac{2\pi\rho(e_j)}{h'(e_j)} .
```

Then for every bounded Lipschitz function $`g:\mathbb R\to\mathbb C`$

```math
\Big|\langle0|g(H_n)|0\rangle-\sum_j w_j\,g(e_j)\Big|\le C n^{-c}\big(\|g\|_\infty+\mathrm{Lip}(g)\big).
```

In particular the return amplitude equals $`\sum_jw_je^{-ite_j}`$ up to $`Cn^{-c/2}`$ for all $`|t|\le n^{c/2}`$.

**Theorem B (answer to the question: the limit is true).** For every S there is C with

```math
\sup_{|s|\le S}\Big|m^{2/3}p_n\big(m(L_n+b)+d\,m^{1/3}s\big)-(\pi/d)^2\mathrm{Ai}(s)^2\Big|\le C\,m^{-1/6}\qquad(n\ge n_0(S)).
```

**Theorem C (the order $`m^{-1/6}`$ is sharp, on every interval and for every large n).** For $`q\ge1`$ let $`\varepsilon_q\gt 0`$ be the unique solution of $`\psi(\varepsilon_q)=q`$ and $`K_q=\rho(\varepsilon_q)^2/\psi'(\varepsilon_q)`$. Let $`\mathrm{err}_n(s)`$ be the difference in Theorem B. For every bounded interval I of positive length

```math
m^{1/3}\int_I\mathrm{err}_n(s)^2ds=\frac{16\pi^3}{d^2}\Big(\sum_{q\ge1}\cos^2(2qn)\,K_q\Big)\int_I\mathrm{Ai}(s)^2ds+o(1)\qquad(n\to\infty),
```

and the bracket is at least $`K_2\gt 0.00218`$ for every n. Hence $`\liminf_n m^{1/6}\sup_I|\mathrm{err}_n|\gt 0`$.

**What was known.** The proposal text of this problem proves the limit at a fixed number of returns, the Airy law of the iterated limit, and that the simultaneous limit follows from a spectral approximation that it states as "not established here". The treatment of the nonzero harmonics in Section 6 follows the same idea as that text (Poisson summation, integration by parts, van der Corput). New here are Theorem A, the simultaneous limit, the rate, and Theorem C.

**Conventions.** C and c denote positive absolute constants that may change from line to line. E is complex with

```math
E\in\mathcal S_n=\{|\operatorname{Re}E|\le\log n,\ |\operatorname{Im}E|\le1/\log n\},\qquad a=E/2,
```

unless it is said to be real. n is large. The notation $`X\lesssim Y`$ means $`|X|\le (\log n)^{C}e^{C(1+|E|)}\,Y`$. For a function G of E write $`G^*(E)=\overline{G(\bar E)}`$, which is analytic in E if G is. For $`E\in\mathcal S_n`$ and $`n^{-1}\le x\le n`$ the powers $`|x^{\pm iE}|`$ are at most $`e`$. This is used without mention.

## 1. Exact reduction to a real Schrodinger equation

On the circle $`z=e^{i\theta}`$ let $`D=-i\,d/d\theta`$ and

```math
\hat H=z(D+1)(1-D/n)+z^{-1}D(1-(D-1)/n)-2D^2/n .
```

**Lemma 1.** Let u be a $`C^2`$ function on the circle with Fourier coefficients $`\hat u_k`$ and let P keep the coefficients $`0\le k\le n`$. Then $`(H_n-E)Pu=P(\hat H-E)u`$.

*Proof.* With $`a_k=(k+1)(1-k/n)`$ one has $`(\hat Hu)^\wedge_k=a_{k-1}\hat u_{k-1}+a_k\hat u_{k+1}-\frac{2k^2}n\hat u_k`$, since $`z(D+1)(1-D/n)z^{k-1}=k(1-\frac{k-1}n)z^k`$ and $`z^{-1}D(1-\frac{D-1}n)z^{k+1}=(k+1)(1-\frac kn)z^k`$. As $`a_{-1}=a_n=0`$, the coefficients $`0\le k\le n`$ of $`\hat Hu`$ involve only $`\hat u_0,\dots,\hat u_n`$ and give the matrix $`H_n`$. ∎

Put $`T=\tan(\theta/2)\in\mathbb R`$. Then $`z=\frac{1+iT}{1-iT}`$ and $`d\theta=\frac{2dT}{1+T^2}`$. The point $`z=-1`$ is $`T=\infty`$. Write $`'`$ for d/dT. Let

```math
\kappa(T)=\frac{T^2-1}{T^2+1},\qquad \omega(T)=\tfrac n2(\theta-T),\qquad \omega'=-\tfrac n2\kappa,
```

```math
Q(T)=\frac{n^2\kappa^2}4+\frac{n(1-T^2)}{(1+T^2)^2}-\frac{nE}{1+T^2}. \tag{1.1}
```

**Lemma 2.** (a) In the variable T

```math
\hat H-E=\frac{1+T^2}n\,\partial_T^2-i(1-T^2)\partial_T+z-E . \tag{1.2}
```

(b) For every $`C^2`$ function f

```math
(\hat H-E)\big[e^{i\omega}f\big]=\frac{1+T^2}n\,e^{i\omega}\,(f''+Qf). \tag{1.3}
```

(c) Let $`F(z)=(1-iz)^{(-1+iE)/2}(1+iz)^{(-1-iE)/2}`$ with the branches equal to 1 at z=0. Then on the circle, away from $`z=\pm i`$,

```math
-i(1-T^2)F'+(z-E)F=0,\qquad f_s:=e^{-i\omega}F\ \text{ satisfies }\ f_s''+Qf_s=e^{-i\omega}F''. \tag{1.4}
```

*Proof.* (a) $`D=-\frac i2(1+T^2)\partial_T`$, so $`D^2=-\frac14(1+T^2)^2\partial_T^2-\frac12T(1+T^2)\partial_T`$. Collecting terms, $`\hat H=-\frac1n(z+2+z^{-1})D^2+\big(z+z^{-1}-\frac1n(z-z^{-1})\big)D+z`$. Here $`z+2+z^{-1}=\frac4{1+T^2}`$, $`z+z^{-1}=\frac{2(1-T^2)}{1+T^2}`$, $`z-z^{-1}=\frac{4iT}{1+T^2}`$. The first term is $`\frac{1+T^2}n\partial_T^2+\frac{2T}n\partial_T`$, the second is $`-i(1-T^2)\partial_T-\frac{2T}n\partial_T`$. The sum is (1.2).

(b) $`e^{-i\omega}\partial_Te^{i\omega}=\partial_T+i\omega'`$ and $`e^{-i\omega}\partial_T^2e^{i\omega}=\partial_T^2+2i\omega'\partial_T+i\omega''-\omega'^2`$. Since $`1-T^2=\frac{2}{n}(1+T^2)\omega'`$, the first order terms cancel, and the potential is $`\frac{1+T^2}n`$ times $`i\omega''-\omega'^2+2\omega'^2+\frac{n(z-E)}{1+T^2}`$. Now $`i\omega''=-\frac{2inT}{(1+T^2)^2}`$ and $`\frac{nz}{1+T^2}=\frac{n(1+iT)^2}{(1+T^2)^2}=\frac{n(1-T^2)}{(1+T^2)^2}+\frac{2inT}{(1+T^2)^2}`$. The imaginary parts cancel and Q remains.

(c) $`1-iz=\frac{(1-i)(1+T)}{1-iT}`$ and $`1+iz=\frac{(1+i)(1-T)}{1-iT}`$, so F is a constant times $`(1-iT)(1+T)^{(-1+iE)/2}(1-T)^{(-1-iE)/2}`$ on each interval, and

```math
\frac{F'}F=\frac{-i}{1-iT}+\frac{T+iE}{1-T^2}=\frac{i(E-z)}{1-T^2},
```

because $`T(1-iT)-i(1-T^2)=T-i=-i(1+iT)`$. This is the first identity. Then (1.2) gives $`(\hat H-E)F=\frac{1+T^2}nF''`$, and (1.3) with $`f=f_s`$ gives the second. ∎

The potential Q is real for real E, so $`\overline{f_s}`$ is a second approximate solution. Q is also even in T.

**Explicit form of F.** The disc $`|z|\lt 1`$ is the half plane Im T>0, and z=0 is T=i. Continuing from there to the real axis,

```math
F=\frac{e^{\pi E/4}}{\sqrt2}(1-iT)(1-T^2)^{-1/2}\Big(\frac{1+T}{1-T}\Big)^{iE/2}\ (|T|\lt 1),\quad F=\frac{ie^{-\pi E/4}}{\sqrt2}(1-iT)(T^2-1)^{-1/2}\Big(\frac{T+1}{T-1}\Big)^{iE/2}\ (T\gt 1). \tag{1.5}
```

For $`|T|\lt 1`$ the constant is $`(1-i)^{(-1+iE)/2}(1+i)^{(-1-iE)/2}=2^{-1/2}e^{\pi E/4}`$. Passing T=1 through the upper half plane turns 1-T into $`(T-1)e^{-i\pi}`$, so $`(1-T)^{(-1-iE)/2}=(T-1)^{(-1-iE)/2}\,i\,e^{-\pi E/2}`$. F is analytic at $`z=-1`$. For real E its Taylor coefficients at z=0 are real, because $`\overline{F(\bar z)}=F(z)`$. Hence $`\overline{F(-T)}=F(T)`$ on the circle. Moreover F(z=0)=1, and $`|F|\lesssim|1-|T||^{-1/2}`$ for $`|T|\le 2`$ is integrable on the circle, so the mean value of F over the circle is 1.

For $`1\lt |T|\le2`$ or $`|T|\lt 1`$, (1.5) gives $`|F''|\lesssim|1-|T||^{-5/2}`$. For $`T\ge2`$ write $`\tau=1/T`$. Since the exponents in (1.5) add up to -1, F is a constant times $`(\tau-i)(1+\tau)^{(-1+iE)/2}(1-\tau)^{(-1-iE)/2}`$, and $`F''=\tau^4F_{\tau\tau}+2\tau^3F_\tau`$ gives $`|F''|\lesssim T^{-3}`$.

## 2. The model at the turning points

Let U be the parabolic cylinder function (DLMF Section 12.2) and

```math
V(\xi)=U(ia,\xi e^{-i\pi/4}),\qquad V''+\big(\tfrac{\xi^2}4-a\big)V=0,\qquad v_+(\xi)=e^{i\xi^2/4}\big(e^{i\pi/4}/\xi\big)^{\frac12+ia}\ (\xi\gt 0).
```

**Lemma 3.** For $`E\in\mathcal S_n`$, all with factors $`\le Ce^{C|E|}`$ only:
(a) for $`\xi\ge1`$: $`V=v_+(1+O(e^{C|E|}\xi^{-2}))`$ and $`V'=\frac{i\xi}2v_+(1+O(e^{C|E|}\xi^{-2}))`$.
(b) for all real $`\xi`$: $`V(-\xi)=\frac{\sqrt{2\pi}\,e^{\pi a/2+i\pi/4}}{\Gamma(\frac12+ia)}V^*(\xi)-ie^{\pi a}V(\xi)`$, where $`V^*(\xi)=U(-ia,\xi e^{i\pi/4})`$.
(c) for real $`\xi`$ with $`|\xi|\le n`$: $`|V(\xi)|\le Ce^{C|E|}(1+|\xi|)^{-1/2}`$. For real E this holds for all real $`\xi`$.

*Proof.* Put $`s=\frac12+ia`$, so $`\operatorname{Re}s\in[\frac14,\frac34]`$ for n large. DLMF 12.5.1 is

```math
V(\xi)=\frac{e^{i\xi^2/4}}{\Gamma(s)}J_s(\xi),\qquad J_s(\xi)=\int_0^\infty t^{s-1}e^{-t^2/2-\xi e^{-i\pi/4}t}dt .
```

Let $`\xi\ge1`$. In the sector $`0\le\arg t\le\pi/4`$ one has $`|e^{-t^2/2}|\le1`$ and $`|e^{-\xi e^{-i\pi/4}t}|\le e^{-\xi|t|/\sqrt2}`$, so the path can be turned to $`t=e^{i\pi/4}r`$ and

```math
J_s(\xi)=e^{i\pi s/4}\int_0^\infty r^{s-1}e^{-\xi r}e^{-ir^2/2}dr=e^{i\pi s/4}\big(\Gamma(s)\xi^{-s}+R\big),\qquad|R|\le\tfrac12\Gamma(\operatorname{Re}s+2)\,\xi^{-\operatorname{Re}s-2},
```

by $`|e^{-ir^2/2}-1|\le r^2/2`$. As $`1/|\Gamma(s)|\le Ce^{C|a|}`$, this is the first part of (a). The same bound for s+1 gives $`|J_{s+1}|\le Ce^{C|a|}\xi^{-\operatorname{Re}s-1}`$. Differentiating, $`V'=\frac{i\xi}2V-e^{-i\pi/4}\frac{e^{i\xi^2/4}}{\Gamma(s)}J_{s+1}`$, and the second part follows. (b) is DLMF 12.2.19 with the lower sign, parameter ia and argument $`-\xi e^{-i\pi/4}`$. (c) For $`|\xi|\le1`$ use the integral with $`|e^{-t^2/2-\xi e^{-i\pi/4}t}|\le e^{-t^2/2+t}`$. For $`1\le\xi\le n`$ use (a) and $`|\xi^{-\frac12-ia}|=\xi^{-\frac12+\operatorname{Im}a}`$, where $`\xi^{|\operatorname{Im}a|}\le n^{1/(2\log n)}=e^{1/2}`$. This factor is why the range is limited for complex E, and it is 1 for real E. For $`-n\le\xi\le-1`$ use (b) and the same bounds for V and $`V^*`$. ∎

Below, V is only used for $`|\xi|\le2\sqrt nX=2n^{1/10}`$, so the range in (c) is no restriction.

## 3. The glued mode on the half line

Let $`X=n^{-2/5}`$. Define for $`E\in\mathcal S_n`$

```math
\gamma(E)=\frac{\sqrt{2\pi}\,e^{-\pi E/4}\,e^{in(1-\pi/2)}(4n)^{iE/2}}{\Gamma(\frac{1+iE}2)},\qquad \mathcal C=i\,e^{-i\pi/8-\pi a/4}\,2^{-\frac12+ia}\,e^{i\nu_0}\,n^{\frac14+\frac{ia}2},\quad \nu_0=\tfrac n2(1-\tfrac\pi2)-\tfrac\pi4,
```

```math
G_{\rm out}=f_s\ (T\gt 1),\qquad G_{\rm in}=f_s+\gamma f_s^*\ (0\le T\lt 1),\qquad G_{\rm mid}=\mathcal C\,V(\sqrt n(T-1)).
```

Let $`\chi`$ be smooth and even, $`\chi(y)=0`$ for $`|y|\le1`$, $`\chi(y)=1`$ for $`|y|\ge2`$. With $`x=T-1`$ set

```math
g=G_{\rm mid}+\chi(x/X)(G_\bullet-G_{\rm mid}),\qquad G_\bullet=G_{\rm out}\ (x\gt 0),\quad G_\bullet=G_{\rm in}\ (x\lt 0),\qquad r=g''+Qg .
```

All these functions are analytic in E for fixed T.

**Lemma 4 (matching).** For $`X\le|x|\le2X`$: $`|G_\bullet-G_{\rm mid}|\lesssim n^{-1/5}X^{-1/2}`$ and $`|G_\bullet'-G_{\rm mid}'|\lesssim n^{-1/5}\,nX\,X^{-1/2}`$.

*Proof.* Since $`\kappa(1)=0`$, $`\kappa'(1)=1`$, one has $`-\omega=\frac n2(1-\frac\pi2)+\frac n2\int_1^T\kappa=\frac n2(1-\frac\pi2)+\frac{nx^2}4+O(n|x|^3)`$. Also $`1-iT=\sqrt2e^{-i\pi/4}(1+O(x))`$, $`|T^2-1|^{-1/2}=|2x|^{-1/2}(1+O(x))`$ and $`|\frac{T+1}{T-1}|^{ia}=(2/|x|)^{ia}(1+O(|E||x|e^{|E||x|}))`$. By (1.5), with $`y=|x|`$ and relative errors $`\lesssim nX^3+X\le2n^{-1/5}`$,

```math
x\gt 0:\ f_s\approx ie^{-\pi a/2}2^{-1/2}e^{i\nu_0}y^{-1/2}(2/y)^{ia}e^{iny^2/4},\qquad x\lt 0:\ f_s\approx e^{\pi a/2}2^{-1/2}e^{i\nu_0}y^{-1/2}(2/y)^{ia}e^{iny^2/4},
```

and for x<0, $`f_s^*\approx e^{\pi a/2}2^{-1/2}e^{-i\nu_0}y^{-1/2}(2/y)^{-ia}e^{-iny^2/4}`$.

Let $`\xi=\sqrt n\,y\ge\sqrt nX=n^{1/10}`$, so $`\xi^{-2}\le n^{-1/5}`$. As $`(e^{i\pi/4})^{\frac12+ia}=e^{i\pi/8-\pi a/4}`$, the function $`\mathcal C'v_+(\xi)`$ with $`\mathcal C'=ie^{-i\pi/8+\pi a/4-\pi a/2}2^{-\frac12+ia}e^{i\nu_0}n^{\frac14+\frac{ia}2}`$ is exactly the expression for x>0, and $`\mathcal C'=\mathcal C`$. So Lemma 3(a) gives the claim for x>0.

For x<0 use Lemma 3(b). The term $`-ie^{\pi a}\mathcal Cv_+(\xi)`$ is $`-ie^{\pi a}`$ times the expression for x>0, which is the expression for $`f_s`$, x<0. For the other term, $`v_+^*(\xi)=e^{-i\xi^2/4}\xi^{-\frac12+ia}e^{-i\pi/8-\pi a/4}`$, and

```math
\mathcal C\,\frac{\sqrt{2\pi}e^{\pi a/2+i\pi/4}}{\Gamma(\frac12+ia)}v_+^*(\xi)=i\,\frac{\sqrt{2\pi}}{\Gamma(\frac12+ia)}2^{-\frac12+ia}e^{i\nu_0}n^{ia}\,y^{-\frac12+ia}e^{-iny^2/4},
```

since the exponents $`-\frac{i\pi}8-\frac{\pi a}4+\frac{\pi a}2+\frac{i\pi}4-\frac{i\pi}8-\frac{\pi a}4`$ add up to 0. This equals $`\gamma`$ times the expression for $`f_s^*`$ if $`\gamma=i\,e^{2i\nu_0}(4n)^{ia}e^{-\pi a/2}\sqrt{2\pi}/\Gamma(\frac12+ia)`$, and $`ie^{2i\nu_0}=e^{in(1-\pi/2)}`$. So $`\gamma`$ is as defined. The coefficients have size $`\lesssim1`$, which proves the first bound.

*Derivatives of $`G_\bullet`$.* From $`f_s=e^{-i\omega}F`$, $`-\omega'=\frac n2\kappa`$ and $`\frac{F'}F=\frac{-i}{1-iT}+\frac{T+iE}{1-T^2}=O(\frac{1+|E|}{|x|})`$, with $`\kappa=x+O(x^2)`$ and $`\frac1{nX^2}=n^{-1/5}`$,

```math
f_s'=\tfrac{inx}2f_s\,(1+\epsilon_1),\qquad (f_s^*)'=-\tfrac{inx}2f_s^*\,(1+\epsilon_2),\qquad|\epsilon_1|+|\epsilon_2|\lesssim X+\tfrac1{nX^2}\lesssim n^{-1/5}. \tag{3.1}
```

*Derivatives of $`G_{\rm mid}`$.* For x>0, Lemma 3(a) with $`\xi=\sqrt nx`$ gives $`G_{\rm mid}'=\sqrt n\,\mathcal CV'(\xi)=\frac{inx}2\mathcal Cv_+(\xi)(1+O(e^{C|E|}\xi^{-2}))`$. Its leading term is $`\frac{inx}2`$ times the leading term of $`f_s`$, as in (3.1).
For x<0 put $`\xi=\sqrt n\,y=-\sqrt n\,x`$ and $`\beta=\sqrt{2\pi}e^{\pi a/2+i\pi/4}/\Gamma(\frac12+ia)`$, so that $`G_{\rm mid}=\mathcal C\,[\beta V^*(\xi)-ie^{\pi a}V(\xi)]`$ by Lemma 3(b). Since $`d\xi/dT=-\sqrt n`$,

```math
G_{\rm mid}'=-\sqrt n\,\mathcal C\,\big[\beta V^{*\prime}(\xi)-ie^{\pi a}V'(\xi)\big].
```

Lemma 3(a) at the parameter $`\bar E`$, after complex conjugation, reads $`V^{*\prime}=-\frac{i\xi}2v_+^*(1+O(e^{C|E|}\xi^{-2}))`$. With $`\sqrt n\,\xi=-nx`$ this gives

```math
G_{\rm mid}'=-\tfrac{inx}2\,\mathcal C\beta v_+^*(\xi)\,(1+O(e^{C|E|}\xi^{-2}))+\tfrac{inx}2\,\big(-ie^{\pi a}\mathcal Cv_+(\xi)\big)(1+O(e^{C|E|}\xi^{-2})).
```

By the first part of the proof, $`\mathcal C\beta v_+^*`$ is the leading term of $`\gamma f_s^*`$ and $`-ie^{\pi a}\mathcal Cv_+`$ is the leading term of $`f_s`$. So the two leading terms are those of $`\gamma(f_s^*)'`$ and $`f_s'`$ in (3.1). In both cases each leading term has size $`\lesssim n|x|\,|x|^{-1/2}\lesssim nX\,X^{-1/2}`$ and all relative errors are $`\lesssim n^{-1/5}`$. This is the second bound. ∎

**Lemma 5 (residual and size).** For $`E\in\mathcal S_n`$

```math
\int_0^\infty\frac{|g|^2}{1+T^2}dT\lesssim1,\qquad \frac1{n^2}\int_0^\infty|r|^2(1+T^2)\,dT\lesssim n^{-2/5}.
```

*Proof.* By (1.5), Lemma 3(c) and $`|\mathcal C|\lesssim n^{1/4}`$, $`|g|\lesssim(|x|+n^{-1/2})^{-1/2}`$ for $`T\le2`$ and $`|g|\lesssim1`$ for $`T\ge2`$. This gives the first bound. For the second,

```math
r=(1-\chi)(G_{\rm mid}''+QG_{\rm mid})+\chi\,(G_\bullet''+QG_\bullet)+\tfrac2X\chi'\,(G_\bullet-G_{\rm mid})'+\tfrac1{X^2}\chi''\,(G_\bullet-G_{\rm mid}).
```

*Outer part.* By (1.4) and its conjugate, $`|G_\bullet''+QG_\bullet|\lesssim|F''|+|F''^*|`$. On $`|x|\ge X`$, $`T\le2`$ this contributes $`\lesssim n^{-2}\int_X^\infty y^{-5}dy\lesssim n^{-2}X^{-4}=n^{-2/5}`$. On $`T\ge2`$ it contributes $`\lesssim n^{-2}\int T^{-6}(1+T^2)dT\lesssim n^{-2}`$.
*Middle part.* $`G_{\rm mid}''+(\frac{n^2x^2}4-\frac{nE}2)G_{\rm mid}=0`$, and for $`|x|\le\frac12`$

```math
Q-\frac{n^2x^2}4+\frac{nE}2=\frac{n^2(\kappa^2-x^2)}4+\frac{n(1-T^2)}{(1+T^2)^2}-nE\Big(\frac1{1+T^2}-\frac12\Big)=O\big(n^2|x|^3+n(1+|E|)|x|\big).
```

With $`\int_{|x|\le2X}|G_{\rm mid}|^2dx\lesssim1`$ the contribution is $`\lesssim(nX^3+X)^2\lesssim n^{-2/5}`$.
*Gluing part.* By Lemma 4 it is $`\lesssim n^{-2}\,X\,\big(X^{-1}\,n^{-1/5}nXX^{-1/2}+X^{-2}n^{-1/5}X^{-1/2}\big)^2=n^{-2/5}\big(1+\frac1{nX^2}\big)^2\lesssim n^{-2/5}`$. ∎

By Cauchy's integral formula on circles of radius $`\frac1{2\log n}`$ and Minkowski's inequality, the same two bounds hold for $`\partial_Eg`$ and $`\partial_Er`$ when E is real and $`|E|\le\log n-1`$, because the radius costs only a factor $`2\log n`$.

## 4. Modes on the circle, their mean and their norm

From now on E is real, $`|E|\le\log n-1`$.

**Lemma 6.** (a) $`\arg\gamma(E)=\frac12(h(E)+n\varpi)`$ modulo $`2\pi`$ and $`|\gamma(E)|^2=1+e^{-\pi E}`$. So $`\gamma(E)`$ is real if and only if $`h(E)+n\varpi\in2\pi\mathbb Z`$.
(b) If $`\gamma(E)`$ is real, then $`g(-T):=\overline{g(T)}`$ extends g to a $`C^2`$ function on $`\mathbb R`$, and $`u=e^{i\omega}g`$ is a $`C^2`$ function on the circle with $`\hat u_k`$ real, equal to F near $`z=-1`$, and

```math
\|(\hat H-E)u\|\lesssim n^{-1/5},\qquad |\hat u_0-1|\lesssim n^{-1/5},\qquad\Big|\|u\|^2-\frac{h'(E)}{2\pi\rho(E)}\Big|\lesssim n^{-1/5},
```

with $`\|u\|^2=\frac1{2\pi}\int|u|^2d\theta=\sum|\hat u_k|^2`$.

*Proof.* (a) The argument is $`n(1-\frac\pi2)+\frac E2\log(4n)-\arg\Gamma(\frac{1+iE}2)`$, which is half of $`n(2-\pi)+E\log(8n)-E\log2+2\arg\Gamma(\frac{1-iE}2)`$. The modulus follows from $`|\Gamma(\frac{1+iE}2)|^2=\pi/\cosh(\pi E/2)`$.

(b) For real E, $`\omega`$ is odd and $`\overline{F(-T)}=F(T)`$, so $`\overline{f_s(-T)}=f_s(T)`$ on $`|T|\lt 1`$. For real $`\gamma`$ the function $`f_s+\gamma\overline{f_s}`$ on (-1,1) has the same symmetry. It coincides with g near T=0, so the extension is smooth there. For $`T\gt 1+2X`$ we have $`u=e^{i\omega}f_s=F`$, and for $`T\lt -1-2X`$ we have $`u=e^{i\omega(T)}\overline{f_s(-T)}=\overline{F(-T)}=F(T)`$. F is analytic at $`z=-1`$. The symmetry says $`\overline{u(-\theta)}=u(\theta)`$, so the $`\hat u_k`$ are real.

*Residual.* By (1.3), $`\|(\hat H-E)u\|^2=\frac1{2\pi}\int\frac{(1+T^2)^2}{n^2}|g''+Qg|^2\frac{2dT}{1+T^2}=\frac2\pi\cdot\frac1{n^2}\int_0^\infty|r|^2(1+T^2)dT`$. Use Lemma 5.

*Mean.* The mean of F is 1, so $`\hat u_0-1=\frac1{2\pi}\int(u-F)d\theta`$. By symmetry only T>0 matters. The difference vanishes for $`T\gt 1+2X`$. For $`|x|\le2X`$ both functions are $`\lesssim|x|^{-1/2}`$, which contributes $`\lesssim X^{1/2}=n^{-1/5}`$. For $`0\le T\le1-2X`$ the difference is $`\gamma e^{i\omega}\overline{f_s}=\gamma e^{2i\omega}\overline F`$. Here $`2\omega'=n\frac{1-T^2}{1+T^2}\ge n(1-T)`$, and the logarithmic derivatives of $`\omega'`$ and F are $`\lesssim(1-T)^{-1}`$. One integration by parts gives $`\lesssim\frac1{nX\cdot X^{1/2}}+\int_0^{1-2X}\frac{dT}{n(1-T)^{5/2}}\lesssim n^{-1}X^{-3/2}=n^{-2/5}`$.

*Norm.* $`\|u\|^2=\frac2\pi N`$ with $`N=\int_0^\infty\frac{|g|^2}{1+T^2}dT`$. Let a dot denote $`\partial_E`$ of the analytic family g(T,E), at the given real E. From $`g''+Qg=r`$ and $`\dot Q=-\frac n{1+T^2}`$ we get $`\dot g''+Q\dot g=\frac{ng}{1+T^2}+\dot r`$, and Q is real, so

```math
\big(\bar g\dot g'-\bar g'\dot g\big)'=\frac{n|g|^2}{1+T^2}+\bar g\dot r-\bar r\dot g . \tag{4.1}
```

By Cauchy-Schwarz with the weights $`(1+T^2)^{\mp1/2}`$, Lemma 5 and its version for the derivatives, $`\frac1n\int_0^\infty(|g||\dot r|+|r||\dot g|)dT\lesssim n^{-1/5}`$. Integrate (4.1) from 0 to $`\infty`$, take real parts and divide by n.

At infinity $`g=f_s`$, and by (1.5) $`\dot g=\lambda g`$ with $`\lambda=-\frac\pi4+\frac i2\ell`$, $`\ell=\log\frac{T+1}{T-1}\to0`$, $`\lambda'\to0`$. So $`\bar g\dot g'-\bar g'\dot g=\lambda'|g|^2+2i\lambda\operatorname{Im}(\bar gg')`$. Its real part is $`-\ell\operatorname{Im}(\bar gg')`$, because $`\lambda'`$ is imaginary. It tends to 0, because $`|g|`$ and $`|g'|`$ stay bounded for fixed n.

At T=0, (1.5) and $`-\omega'(0)=-\frac n2`$ give $`f_s(0)=M`$, $`f_s'(0)=-iM\sigma`$ with $`M=2^{-1/2}e^{\pi E/4}`$ and $`\sigma=\frac n2+1-E`$. So $`g(0)=M(1+\gamma)`$, $`g'(0)=iM\sigma(\gamma-1)`$, and $`\dot g(0)=\dot M(1+\gamma)+M\dot\gamma`$, $`\dot g'(0)=i(M\sigma)^{\textstyle\cdot}(\gamma-1)+iM\sigma\dot\gamma`$. As $`\gamma`$ is real at this E,

```math
\operatorname{Re}\big(\bar g\dot g'-\bar g'\dot g\big)(0)=-M^2\sigma(1+\gamma)\operatorname{Im}\dot\gamma-M^2\sigma(\gamma-1)\operatorname{Im}\dot\gamma=-2M^2\sigma\,\gamma\operatorname{Im}\dot\gamma .
```

By (a), $`\gamma\operatorname{Im}\dot\gamma=|\gamma|^2\frac d{dE}\arg\gamma=\frac12(1+e^{-\pi E})h'(E)`$. Therefore

```math
N=\frac{2\sigma}n\cdot\frac{e^{\pi E/2}}2\cdot\frac{(1+e^{-\pi E})h'(E)}2+\text{error}=\frac{\cosh(\pi E/2)}2h'(E)+\text{error},\qquad|\text{error}|\lesssim n^{-1/5},
```

where $`\frac{2\sigma}n=1+O(\frac{1+|E|}n)`$ was used. Finally $`\frac2\pi\cdot\frac12\cosh(\pi E/2)=\frac1{2\pi\rho(E)}`$. ∎

## 5. Proof of Theorem A

**Facts on $`\varphi`$ and $`\psi`$.** In $`|\operatorname{Im}E|\le\frac12`$ we have $`\varphi'(E)=-\log2-\frac12\big(\psi_0(\tfrac{1+iE}2)+\psi_0(\tfrac{1-iE}2)\big)`$ with arguments of real part at least 1/4. From $`\psi_0(w)=\log w+O(1/|w|)`$ and $`\psi_0^{(k)}(w)=O(|w|^{-k})`$ for $`\operatorname{Re}w\ge\frac14`$, k≥1,

```math
|\varphi'(E)|\le C+\log(1+|E|),\qquad|\varphi''(E)|\le\frac C{1+|E|},\qquad|\varphi^{(k)}(E)|\le C_k\ (k\ge2). \tag{5.1}
```

So $`\frac12\log n\le h'(E)\le2\log n`$ for real $`|E|\le\log n`$ and large n, and the $`e_j`$ are well defined.

**Choice of $`c_0`$.** The estimates of Lemma 6 hold with a factor $`(\log n)^{C_1}e^{C_1(1+|E|)}`$. Let $`c_0=\min(\frac12,\frac1{20C_1})`$ and $`A=c_0\log n`$. For $`|E|\le A`$ all three errors in Lemma 6(b) are at most $`Cn^{-1/10}`$.

**Sum of the weights.** Let $`\mathcal H(E)=h(E)+n\varpi`$. For large n there are $`A_+\in[A-1,A]`$ and $`A_-\in[-A,-A+1]`$ with $`\mathcal H(A_\pm)\in\pi+2\pi\mathbb Z`$. Let $`J=\{j:A_-\lt e_j\lt A_+\}`$. We show

```math
\sum_{j\in J}w_j=1+O(n^{-c}). \tag{5.2}
```

Integrate $`\rho(E)/(e^{i\mathcal H(E)}-1)`$ counterclockwise over the boundary of the rectangle $`A_-\le\operatorname{Re}E\le A_+`$, $`|\operatorname{Im}E|\le\frac12`$. The function $`\rho`$ is analytic there. By (5.1), $`\operatorname{Re}h'\ge\frac12\log n`$ in the rectangle, so $`\operatorname{Im}\mathcal H(x+iy)=\int_0^y\operatorname{Re}h'(x+iy')dy'`$ has the sign of y and modulus at least $`\frac{|y|}2\log n`$. Hence the poles are exactly the real points $`e_j`$, $`j\in J`$. They are simple with residue $`\rho(e_j)/(ih'(e_j))`$, and the integral is $`2\pi\sum_J\rho(e_j)/h'(e_j)=\sum_Jw_j`$. On the lower side $`|e^{i\mathcal H}|\ge n^{1/4}`$ and the integrand is $`O(n^{-1/4}|\rho|)`$. On the upper side $`|e^{i\mathcal H}|\le n^{-1/4}`$ and the integrand is $`-\rho+O(n^{-1/4}|\rho|)`$. There $`|\rho(x\pm\frac i2)|\le\sqrt2\rho(x)`$, since $`|\cosh(\frac{\pi x}2\pm\frac{i\pi}4)|^2=\cosh^2\frac{\pi x}2-\frac12\ge\frac12\cosh^2\frac{\pi x}2`$. On the vertical sides $`\operatorname{Re}\mathcal H`$ differs from $`\mathcal H(A_\pm)`$ by at most $`\sup|\varphi''|\le\frac C{1+A}\lt \frac\pi4`$, so $`\operatorname{Re}e^{i\mathcal H}\lt 0`$, the denominator has modulus at least 1, and the contribution is $`O(e^{-\pi A/2})`$. The upper side runs from right to left, so it gives $`+\int\rho(x+\frac i2)dx`$, which by Cauchy equals $`\int_{A_-}^{A_+}\rho(x)dx+O(e^{-\pi A/2})=1+O(e^{-\pi A/2})`$. This proves (5.2), because $`\int_{\mathbb R}\rho=1`$ and $`e^{-\pi A/2}=n^{-\pi c_0/2}`$.

**Approximate eigenvectors.** For $`j\in J`$ let $`u_j`$ be the function of Lemma 6 for $`E=e_j`$, and $`v_j=Pu_j/\|Pu_j\|`$. Here $`\|Pu_j\|\ge|\hat u_{j,0}|\ge\frac12`$. By Lemmas 1 and 6, $`\|(H_n-e_j)v_j\|\le Cn^{-1/10}`$. Let $`y_j=\langle v_j,e_0\rangle`$ with $`e_0=|0\rangle`$. Since $`\|Pu_j\|\le\|u_j\|`$ and $`\|u_j\|^2=w_j^{-1}(1+O(n^{-1/10}))`$,

```math
|y_j|^2=\frac{|\hat u_{j,0}|^2}{\|Pu_j\|^2}\ge w_j(1-Cn^{-1/10}). \tag{5.3}
```

Only this lower bound is needed.

*Near orthogonality.* $`(e_i-e_j)\langle v_i,v_j\rangle=\langle(e_i-H_n)v_i,v_j\rangle+\langle v_i,(H_n-e_j)v_j\rangle=O(n^{-1/10})`$, and $`|e_i-e_j|\ge\frac{2\pi}{2\log n}`$ for $`i\ne j`$. There are at most $`C\log^2n`$ indices. So the Gram matrix of the $`v_j`$ is $`1+O(n^{-c})`$ in operator norm. Let $`\Pi`$ be the projection on the span. Then $`\|\Pi e_0\|^2=\sum_J|y_j|^2+O(n^{-c})\le1`$. With (5.2) and (5.3) this gives $`\|(1-\Pi)e_0\|^2\le Cn^{-c}`$. The negative parts of $`|y_j|^2-w_j`$ sum to at most $`Cn^{-c}`$ by (5.3), and the sum of all $`|y_j|^2-w_j`$ is at most $`Cn^{-c}`$, so

```math
\sum_J\big||y_j|^2-w_j\big|\le Cn^{-c}. \tag{5.4}
```

Moreover $`\|e_0-\sum_Jy_jv_j\|\le Cn^{-c}`$ with a new c.

*Conclusion.* The spectral theorem gives $`\|(g(H_n)-g(e_j))v_j\|\le\mathrm{Lip}(g)\|(H_n-e_j)v_j\|`$. Hence $`g(H_n)\sum_Jy_jv_j=\sum_Jy_jg(e_j)v_j+O(\mathrm{Lip}(g)n^{-c})`$, and

```math
\langle e_0,g(H_n)e_0\rangle=\sum_J|y_j|^2g(e_j)+O\big((\|g\|_\infty+\mathrm{Lip}(g))n^{-c}\big).
```

Use (5.4). The $`e_j`$ with $`|e_j|\le A`$ and $`j\notin J`$ lie within distance 1 of $`\pm A`$. There are at most $`C\log n`$ of them, with $`w_j\le Ce^{-\pi A/2}`$, so they change the sum by $`O(n^{-c}\|g\|_\infty)`$. For $`g(E)=e^{-itE}`$ the Lipschitz constant is |t|. ∎

## 6. Proof of Theorem B

Fix S and let $`|s|\le S`$, $`t=m(L_n+b)+dm^{1/3}s`$. Constants may depend on S. Note $`0\le L_n-m-\log8\lt 1`$. Let $`B=c_0\log n`$ and let $`\eta`$ be smooth and even with $`\eta=1`$ on $`[-\frac12,\frac12]`$ and support in $`(-1,1)`$. Put $`G(E)=\rho(E)\eta(E/B)`$. Replacing $`w_j`$ by $`2\pi G(e_j)/h'(e_j)`$ changes $`\sum w_j`$ by $`O(n^{-c})`$, since $`\rho\le e^{-\pi B/4}`$ where $`\eta\ne1`$. By Theorem A,

```math
\langle0|e^{-itH_n}|0\rangle=\sum_j\frac{2\pi G(e_j)}{h'(e_j)}e^{-ite_j}+O(n^{-c}).
```

h is increasing on the support of G. Poisson summation in j for the smooth compactly supported function $`y\mapsto G(E)e^{-itE}/h'(E)`$, $`y=h(E)`$, at the points $`y=2\pi j-n\varpi`$ gives

```math
\sum_j\frac{2\pi G(e_j)}{h'(e_j)}e^{-ite_j}=\sum_{r\in\mathbb Z}e^{irn\varpi}I_r,\qquad I_r=\int G(E)e^{i(rh(E)-tE)}dE . \tag{6.1}
```

Let $`\Lambda(E)=\int_0^E\psi`$, which is odd. As $`\varphi(0)=0`$, $`h(E)=(L_n+b)E-\Lambda(E)`$. With r=m+q the phase in $`I_r`$ is

```math
\Psi(E)=\big(q(L_n+b)-dm^{1/3}s\big)E-(m+q)\Lambda(E),\qquad \Psi'=q(L_n+b)-dm^{1/3}s-(m+q)\psi(E). \tag{6.2}
```

G is even and $`\Psi`$ is odd, so every $`I_r`$ is real.

**Properties of $`\psi`$.** It is even, $`\psi(0)=0`$, and by (0.1), with $`y=E/2`$, $`\psi'(E)=\sum_k\frac{yu_k}{(u_k^2+y^2)^2}`$. So $`\psi`$ is strictly increasing on $`E\gt 0`$. Its derivatives are bounded by (5.1). Further

```math
\psi(E)\ge c\min(E^2,1),\qquad\psi(E)\le C+\log(1+|E|),\qquad\psi'(E)\ge\frac{cE}{1+E^2}\ (E\gt 0),\qquad\psi(E)\to\infty . \tag{6.3}
```

The first is the term k=0. The third is the term k=0 for $`y\le1`$, and for $`y\ge1`$ it is the sum over $`y\le u_k\le3y`$, which has at least $`cy`$ terms of size at least $`cy^{-2}`$. The last follows from the digamma asymptotics. At E=0, $`\psi(E)=\frac{E^2}4\sum u_k^{-3}+O(E^4)=d^3E^2+O(E^4)`$, since $`\sum_k(k+\frac12)^{-3}=7\zeta(3)`$.

**Lemma 7.** Let $`\lambda\gt 0`$, $`G_1\in C_c^2`$, and on its support $`|\Psi'|\ge\lambda`$, $`|\Psi''|+|\Psi'''|\le C_2\lambda`$. Then $`|\int G_1e^{i\Psi}|\le C(C_2)\lambda^{-2}\int(|G_1|+|G_1'|+|G_1''|)`$.
*Proof.* Integrate by parts twice. The operator $`G_1\mapsto(G_1/\Psi')'`$ produces only the factors $`1/\Psi'`$, $`\Psi''/\Psi'^2`$ and, the second time, $`\Psi'''/\Psi'^2`$ and $`\Psi''^2/\Psi'^3`$, each at most $`C/\lambda`$. ∎

**(i) Negative q.** Let $`q\le-1`$. If $`m+q\ge0`$ then $`-\Psi'\ge|q|(L_n+b)-Cm^{1/3}`$. If $`m+q\lt 0`$ then $`|m+q|\le|q|`$ and $`-\Psi'\ge|q|(L_n+b)-Cm^{1/3}-|q|(C+\log(1+B))`$. In both cases $`|\Psi'|\ge|q|m/2`$ for n large, and $`|\Psi''|+|\Psi'''|\le C(|q|+m)\le2C|q|m`$. Lemma 7 gives $`|I_{m+q}|\le C(qm)^{-2}`$ and

```math
\sum_{q\le-1}|I_{m+q}|\le Cm^{-2}.
```

**(ii) Positive q.** Put $`y_q=\frac{q(L_n+b)}{m+q}`$, so $`\Psi'=(m+q)(y_q-\psi(E))-dm^{1/3}s`$.
*Case q>m.* Then $`y_q\ge\frac12(L_n+b)\ge4\sup_{|E|\le B}\psi`$ for n large, so $`\Psi'\ge\frac12qm`$ on the support for n large, and Lemma 7 gives $`|I_{m+q}|\le C(qm)^{-2}`$.
*Case $`1\le q\le m`$.* Then $`y_q\ge\frac q2`$. Take a smooth $`\zeta`$ with $`\zeta=1`$ on $`(-\infty,\frac12]`$ and $`\zeta=0`$ on $`[\frac34,\infty)`$ and split $`G=G\zeta(\psi/y_q)+G(1-\zeta(\psi/y_q))`$. Derivatives of the cutoffs are bounded, since $`y_q\ge\frac12`$. On the support of the first part $`\Psi'\ge\frac14(m+q)y_q-Cm^{1/3}\ge\frac15qm`$, so it contributes $`O((qm)^{-2})`$. On the support of the second part $`\psi(E)\ge\frac12y_q\ge\frac q4`$, so by (6.3) $`|E|\ge c`$ and $`1+|E|\ge ce^{q/4}`$. There $`|\Psi''|=(m+q)|\psi'(E)|\ge\frac{cm}{1+|E|}`$. The van der Corput lemma for second derivatives, $`|\int_\alpha^\beta G_1e^{i\Psi}|\le8\mu^{-1/2}(\sup|G_1|+\int|G_1'|)`$ if $`|\Psi''|\ge\mu`$, on the part of the support in each interval [k,k+1] (an interval, since $`\psi`$ is increasing on E>0) and on its mirror image, gives

```math
\Big|\int G(1-\zeta)e^{i\Psi}\Big|\le Cm^{-1/2}\sum_{k\ge\max(0,ce^{q/4}-2)}(1+k)^{1/2}e^{-\pi k/2}\le Cm^{-1/2}\exp(-ce^{q/4}).
```

Together

```math
|I_{m+q}|\le Cm^{-1/2}\exp(-ce^{q/4})+C(qm)^{-2}\quad(q\ge1),\qquad\sum_{q\ge1}|I_{m+q}|\le Cm^{-1/2}. \tag{6.4}
```

**(iii) q=0.** We show

```math
I_m=\frac{\pi}{d}\,m^{-1/3}\mathrm{Ai}(s)+O(m^{-3/4}). \tag{6.5}
```

Here $`\Psi=-m\Lambda(E)-dm^{1/3}sE`$. Let $`\Psi_0=-\frac{d^3m}3E^3-dm^{1/3}sE`$. The substitution $`E=e/(dm^{1/3})`$ and $`\int_{\mathbb R}e^{-i(e^3/3+se)}de=2\pi\mathrm{Ai}(s)`$ give $`\int_{\mathbb R}\frac12e^{i\Psi_0}dE=\frac\pi dm^{-1/3}\mathrm{Ai}(s)`$ (conditionally convergent). Let $`E_0=m^{-7/24}`$ and split both integrals with $`\eta(E/(2E_0))`$ and $`1-\eta(E/(2E_0))`$.
*Inner parts.* On $`|E|\le2E_0`$, $`|G-\frac12|\le CE^2`$ and $`|\Psi-\Psi_0|\le CmE^5`$. The difference is $`O(E_0^3+mE_0^6)=O(m^{-7/8}+m^{-3/4})`$.
*Outer parts.* Use a smooth dyadic partition in $`|E|\sim\ell`$, $`\ell=2^kE_0`$. For $`\ell\le1`$, $`|\Psi'|\ge cm\ell^2-Cm^{1/3}\ge\frac c2m\ell^2`$, since $`m\ell^2\ge m^{5/12}`$, and $`|\Psi^{(k)}|\le C_km\ell^{3-k}`$ for $`k\ge2`$ (for k≥4 use $`\ell\le1`$). Each integration by parts on this piece gains a factor $`C(m\ell^3)^{-1}`$. After N of them the piece is $`O(\ell(m\ell^3)^{-N})`$. Since $`mE_0^3=m^{1/8}`$, N=8 and summation give $`O(m^{-1})`$. For $`\Psi_0`$ the same holds for all $`\ell\ge E_0`$. For $`\Psi`$ on $`|E|\ge1`$, $`|\Psi'|\ge cm`$ and the higher derivatives are $`O(m)`$, so Lemma 7 gives $`O(m^{-2})`$. This proves (6.5).

**Conclusion.** By (6.1), (i), (6.4) and (6.5),

```math
e^{-imn\varpi}\langle0|e^{-itH_n}|0\rangle=m^{-1/3}\Big[\frac\pi d\mathrm{Ai}(s)+m^{-1/6}\sum_{q\ge1}e^{iqn\varpi}R_{q}(s)+O(m^{-5/12})\Big],\quad R_q=m^{1/2}I_{m+q}\in\mathbb R, \tag{6.6}
```

uniformly for $`|s|\le S`$, and $`\sum_q|R_q|\le C`$. Taking the squared modulus and multiplying by $`m^{2/3}`$ proves Theorem B. ∎

## 7. Proof of Theorem C

By (6.6), uniformly for $`|s|\le S`$,

```math
\mathrm{err}_n(s)=2m^{-1/6}\,\frac\pi d\mathrm{Ai}(s)\sum_{q\ge1}\cos(qn\varpi)R_q(s)+O(m^{-1/3}). \tag{7.1}
```

**Asymptotics of $`R_q`$ for fixed q.** With r=m+q, $`\Psi=r(YE-\Lambda(E))`$, $`Y=Y_{q,n}(s)=\frac{q(L_n+b)-dm^{1/3}s}{m+q}=q+O_q(m^{-2/3})`$. Let $`E_Y\gt 0`$ solve $`\psi(E_Y)=Y`$. We claim

```math
R_q(s)=2\rho(\varepsilon_q)\sqrt{\frac{2\pi}{\psi'(\varepsilon_q)}}\cos\big(\Psi_q(s)-\tfrac\pi4\big)+o(1),\qquad\Psi_q(s)=\Psi(E_Y), \tag{7.2}
```

uniformly for $`|s|\le S`$. The parameters n and s enter only through r, Y and the cutoff in G, and $`G=\rho`$ on every fixed compact set for n large. All bounds below are uniform for Y in a fixed compact interval $`[q-\delta',q+\delta']`$, which contains $`Y_{q,n}(s)`$ for $`|s|\le S`$ and $`n\ge n(q,S)`$.

*Localization.* Fix $`\delta\gt 0`$ with $`3\delta\lt \varepsilon_q`$ and $`\alpha\in C_c^\infty`$ with $`\alpha=1`$ on $`[\varepsilon_q-\delta,\varepsilon_q+\delta]`$ and support in $`[\varepsilon_q-2\delta,\varepsilon_q+2\delta]`$. Choose $`\delta'`$ so small that $`|E_Y-\varepsilon_q|\le\delta/2`$ and that $`|Y-\psi(E)|\ge\delta'`$ whenever $`||E|-\varepsilon_q|\ge\delta`$. This is possible because $`\psi`$ is even, continuous, and strictly increasing on $`E\gt 0`$. Where $`1-\alpha(E)-\alpha(-E)\ne0`$ we have $`|\Psi'|=r|Y-\psi(E)|\ge\delta'r`$, while $`|\Psi''|+|\Psi'''|\le Cr`$. Lemma 7 gives $`O(m^{-2})`$ for this part.

*Change of variable.* For $`|E-\varepsilon_q|\le2\delta`$ write $`\tau=E-E_Y`$ and

```math
v=\tau\,\Theta(Y,\tau)^{1/2},\qquad\Theta(Y,\tau)=\int_0^12(1-\vartheta)\,\psi'(E_Y+\vartheta\tau)\,d\vartheta .
```

Taylor's formula gives $`YE-\Lambda(E)=YE_Y-\Lambda(E_Y)-\frac{v^2}2`$. The points $`E_Y+\vartheta\tau`$ stay in $`[\varepsilon_q-2\delta,\varepsilon_q+2\delta]\subset(0,\infty)`$, where $`\psi'`$ has a positive lower bound. $`E_Y`$ is a smooth function of Y by the implicit function theorem. So $`\Theta`$ is smooth and bounded below by a positive constant. Differentiating $`\frac{v^2}2`$ gives $`v\frac{dv}{dE}=\psi(E)-\psi(E_Y)`$, hence $`\frac{dv}{dE}\gt 0`$ for $`\tau\ne0`$, and $`\frac{dv}{dE}=\psi'(E_Y)^{1/2}\gt 0`$ at $`\tau=0`$. By compactness $`\frac{dv}{dE}`$ is bounded below by a positive constant, uniformly in Y. So $`E\mapsto v`$ is a diffeomorphism onto its image, and

```math
\int\alpha(E)G(E)e^{i\Psi}dE=e^{i\Psi_q(s)}\int g_1(v,Y)e^{-irv^2/2}dv,\qquad g_1=\frac{\alpha\rho}{dv/dE},\quad g_1(0,Y)=\frac{\rho(E_Y)}{\psi'(E_Y)^{1/2}} .
```

Here $`g_1`$ is smooth in (v,Y) and vanishes for $`|v|\ge M`$ with a fixed M, so each v-derivative is bounded uniformly in Y.

*The Gaussian integral.* Put $`g_2(v)=g_1(v,Y)-g_1(0,Y)e^{-v^2/2}`$ and $`k(v)=g_2(v)/v=\int_0^1g_2'(\vartheta v)d\vartheta`$. The function k is smooth with $`k'`$ bounded on $`|v|\le M`$, and $`k(v)=-g_1(0,Y)e^{-v^2/2}/v`$ for $`|v|\ge M`$. So $`\int|k'|dv\le C_q`$ and $`k\to0`$ at infinity, uniformly in Y. The first part of $`g_1=g_1(0)e^{-v^2/2}+vk`$ gives $`g_1(0)\sqrt{2\pi/(1+ir)}=g_1(0)\sqrt{2\pi/r}\,e^{-i\pi/4}+O(r^{-3/2})`$. The second gives $`\int vk\,e^{-irv^2/2}dv=\frac1{ir}\int k'e^{-irv^2/2}dv=O(r^{-1})`$.

*Result.* G is even and $`\Psi`$ is odd, so the part with $`\alpha(-E)`$ is the complex conjugate. Therefore

```math
R_q(s)=2\rho(E_Y)\sqrt{\frac{2\pi m}{r\,\psi'(E_Y)}}\cos\big(\Psi_q(s)-\tfrac\pi4\big)+O_q(m^{-1/2}),
```

uniformly for $`|s|\le S`$. Since $`m/r=1+O_q(m^{-1})`$ and $`E_Y=\varepsilon_q+O_q(m^{-2/3})`$, (7.2) follows.

**Phases.** $`\frac{d}{ds}\Psi_q(s)=rE_Y\frac{dY}{ds}=-dm^{1/3}E_Y`$ and $`E_Y=\varepsilon_q+O_q(m^{-2/3})`$, so

```math
\Psi_q(s)=\Psi_q(0)-dm^{1/3}\varepsilon_qs+O_q(m^{-1/3}). \tag{7.3}
```

**Mean square.** By (6.4), $`\sum_{q\gt q_0}\sup_{|s|\le S}|R_q|\to0`$ as $`q_0\to\infty`$, uniformly in large n. So it is enough to treat finitely many q. Square the sum in (7.1), multiply by $`\mathrm{Ai}^2`$ and integrate over I. By (7.2) and (7.3) the products contain $`\cos`$ of phases with frequencies $`dm^{1/3}(\varepsilon_q\pm\varepsilon_{q'})`$. These tend to infinity except for the difference with q=q', because the $`\varepsilon_q`$ are distinct and positive. By the Riemann-Lebesgue lemma, which is uniform in the constant phase shifts, only the mean $`\frac12`$ of $`\cos^2`$ in the diagonal terms survives. Thus

```math
m^{1/3}\int_I\mathrm{err}_n^2ds=\frac{4\pi^2}{d^2}\sum_{q\ge1}\cos^2(qn\varpi)\cdot\frac12\cdot\frac{4\rho(\varepsilon_q)^2\,2\pi}{\psi'(\varepsilon_q)}\int_I\mathrm{Ai}^2ds+o(1),
```

which is the stated formula, since $`\cos^2(qn(2-\pi))=\cos^2(2qn)`$ for integers q and n.

**Positivity.** Let $`x=\cos^2(2n)\in[0,1]`$. The terms q=1,2 are $`K_1x+K_2(2x-1)^2`$, with derivative $`K_1-4K_2+8K_2x`$. Numerically $`0.0399\lt K_1\lt 0.0400`$ and $`0.00218\lt K_2\lt 0.00219`$, so $`K_1\gt 4K_2`$, the function increases and is at least $`K_2`$. Here $`0.9211\lt \varepsilon_1\lt 0.9212`$ and $`2.1658\lt \varepsilon_2\lt 2.1659`$. The checker proves these four enclosures with interval arithmetic. It sums the first 1500 terms of (0.1) and of the series for $`\psi'`$ and encloses each tail between two integrals, which is valid because the terms decrease for $`u_k\ge E/2`$. It then uses that $`\psi`$ increases to enclose $`\varepsilon_q`$. Even without them the bracket is positive, because $`x`$ and $`2x-1`$ are never both 0. Its infimum over n is then positive because it is at least $`\min_{[0,1]}(K_1x+K_2(2x-1)^2)\gt 0`$. ∎

## 8. Remarks

1. Nothing is averaged and nothing is fitted. The centre $`m(L_n+b)`$, the width $`dm^{1/3}`$ and the integer m are those of the question.
2. The error is large at accessible n because $`m^{-1/6}`$ is slow. It comes from the return number m+1 and later ones, whose slow parts (energies near $`\pm\varepsilon_q`$) overlap the front of return number m.
3. Theorem A does not say that every eigenvalue in $`[-c_0\log n,c_0\log n]`$ is close to some $`e_j`$. It says that all eigenvalues that are not close carry total weight $`O(n^{-c})`$ in the start state. The constants are not optimized. The bounds of Lemma 6 grow like $`e^{C|E|}`$, so the window constant $`c_0`$ and the exponent c that the proof gives are small. This growth is also seen in tests. For the glued mode at |E| near 8 the error $`|\hat u_0-1|`$ is between 0.1 and 1.6 at n=64000 and n=512000. Theorems B and C are not affected, because energies with $`|E|\ge c_0\log n`$ carry total weight $`O(n^{-c})`$. Exact spectra suggest errors close to 1/n.
