# Proof: second order bias of sequential ABOBA for three-dimensional DPD, uniformly in the friction

## 0. Result and notation

Write $`h`$ for the step $`\Delta t`$. The setting is that of the problem: $`N=25`$ particles of unit mass on $`\mathbb T_L^3`$ with $`L^3=25/3`$, $`r_c=1`$, $`\beta=1`$, $`a=25`$, $`\lambda=1/2`$, $`\sum q_i=0`$, $`\sum p_i=0`$. The friction $`\gamma\ge1`$ is arbitrary.

**Theorem.** There are $`h_*\gt 0`$ and $`C\lt \infty`$, depending only on the fixed data ($`N,L,r_c,a,\lambda,\beta`$), such that for every $`\gamma\ge 1`$ and every $`0\lt h\le h_*`$ the ABOBA chain has exactly one invariant probability measure $`\mu=\mu_{\gamma,h}`$ on $`\mathcal E_{N,L}`$, and

```math
\|\mu-\mu_\beta\|_{TV}\le C h^2 .
```

In particular $`|\mu(\psi)-\mu_\beta(\psi)|\le 2C\|\psi\|_\infty h^2`$ for every bounded measurable $`\psi`$ on phase space, hence for every $`\psi\in C^\infty(\mathcal T_{N,L})`$.

So the answer to the question is **Yes**, with $`\Delta t^*=\min(h_*,\Delta t_0)`$ and $`C_\psi=2C\|\psi\|_\infty`$. The existence hypothesis is not needed for $`h\le h_*`$. The constants are not computed.

**Conventions.** $`C,c\gt 0`$ are constants that depend only on the fixed data and on auxiliary parameters that are fixed once in the text. They never depend on $`\gamma`$, $`h`$ or the functions involved, and they change from line to line. "For small $`h`$" means $`h\le h_0`$ with such a constant $`h_0\le1`$. All $`L^2`$ norms, scalar products and adjoints are in $`L^2(\mu_\beta)`$.

- $`m=(i,j)`$, $`i\lt j`$, runs over the 300 pairs. $`r_m=q_i-q_j`$, $`v_m=p_i-p_j`$, $`b_m=b(|r_m|)`$ (minimum image), $`0\le b_m\le1`$.
- $`\phi(r)=a\,b(|r|)`$, extended $`L`$-periodically. It is $`C^\infty`$ because $`L/2\gt 1`$. $`U=\sum_m\phi(r_m)`$, $`F_i=-\partial_{q_i}U`$, $`|F|\le C`$.
- $`\mathcal P=\{p:\sum p_i=0\}`$, of dimension 72. $`E_m\subset\mathcal P`$ is the 3-dimensional space of vectors $`x`$ with $`x_i=-x_j`$ and all other components zero. $`\Pi_m`$ is the orthogonal projection on $`E_m`$, so $`|\Pi_mp|^2=|v_m|^2/2`$. Under $`\mu_\beta`$, given $`q`$, $`p`$ is a standard Gaussian on $`\mathcal P`$. So $`v_m\sim\mathcal N(0,2I_3)`$, independent of $`q`$ and of $`(I-\Pi_m)p`$. $`\mathbb E_mf`$ is the conditional expectation of $`f`$ given $`q`$ and $`(I-\Pi_m)p`$.
- $`\kappa=\gamma h`$ and $`M=\min(h^{-2},\gamma/h)`$. For $`h\le1`$ and $`\gamma\ge1`$ we have $`M\ge h^{-1}`$.
- $`\varepsilon=1/20`$, $`\delta=1/2`$.
- For a map $`V`$ and a function $`f`$ write $`Vf=f\circ V`$.

**Property (b).** Every derivative of $`b(|\cdot|)`$ satisfies $`|\partial^kb|\le C_{k,\varepsilon'}b^{1-\varepsilon'}`$ for each $`\varepsilon'\gt 0`$, because with $`\varrho=1-|r|^2`$ it is a polynomial in $`r`$ and $`1/\varrho`$ times $`e^{1-1/\varrho}`$. For the same reason $`\sqrt b`$ is $`C^\infty`$.

**An active pair always exists.** Let $`r`$ be the smallest pair distance. The 25 open balls of radius $`r/2`$ are disjoint in the torus (note $`r\le L`$ is no restriction, as $`r\gt 1`$ would give the same contradiction with $`r`$ replaced by 1), so $`25\cdot\frac{\pi}{6}r^3\le L^3=\frac{25}3`$ and $`r\le(2/\pi)^{1/3}\lt 0.8603`$. So every configuration has a pair with $`b_m\ge b(0.8603)\gt 0.057`$. (1)

## 1. The chain seen at midpoints

Let $`V=B(h/2)A(h)B(h/2)`$, that is $`V(q,p)=(q',p')`$ with $`q'=q+hp+\frac{h^2}2F(q)`$ and $`p'=p+\frac h2(F(q)+F(q'))`$. $`V`$ preserves Lebesgue measure, and $`V^{-1}=\mathcal RV\mathcal R`$ with $`\mathcal R(q,p)=(q,-p)`$. Let $`S=A(h/2)B(h/2)`$ be the map "first $`B`$, then $`A`$", $`S(q,p)=(q+\frac h2p_1,p_1)`$, $`p_1=p+\frac h2F(q)`$.

Let $`O_m`$ be the Markov operator of the exact pair update of pair $`m`$, and $`O=O_{m_1}O_{m_2}\cdots O_{m_{300}}`$ in lexicographic order. As an operator on functions, the first pair stands on the left. One step of ABOBA is $`A(h/2)`$, $`B(h/2)`$, the noise, then $`S`$. If $`z`$ is the state just before the noise, the next such state is $`V(z^*)`$, where $`z^*`$ is the state after the noise. So the chain of these states has the transition operator

```math
P=OV,\qquad Pf(z)=\mathbb E f(V(z^*)).
```

Let $`\mu`$ be invariant for ABOBA, and let $`\mu'`$ be its image under $`A(h/2)`$ followed by $`B(h/2)`$. Then $`\mu'P=\mu'`$. The noise followed by $`S`$ maps $`\mu'`$ to $`\mu`$. Also $`B(h/2)A(h/2)`$ maps $`\mu`$ to $`\mu'`$ and is invertible with inverse $`S'=A(-h/2)B(-h/2)`$, so $`\mu=S'_\#\mu'`$. This gives a bijection between the invariant probability measures of the two chains.

**Lemma 1.** $`\|S'_\#\mu_\beta-\mu_\beta\|_{TV}\le Ch^2`$. So $`\|\mu-\mu_\beta\|_{TV}\le\|\mu'-\mu_\beta\|_{TV}+Ch^2`$.

*Proof.* $`S'`$ preserves Lebesgue measure, so $`S'_\#\mu_\beta`$ has density $`\exp(H-H\circ S'^{-1})`$ relative to $`\mu_\beta`$. $`S'^{-1}`$ is $`A(h/2)`$ then $`B(h/2)`$: $`q_1=q+\frac h2p`$, $`p_1=p+\frac h2F(q_1)`$. The kinetic energy changes by $`\frac h2p\cdot F(q_1)+O(h^2)`$ and the potential energy by $`-\frac h2p\cdot F(q_1)+O(h^2|p|^2)`$. So $`|H\circ S'^{-1}-H|\le Ch^2(1+|p|^2)`$, and it is also at most $`Ch(1+|p|)`$. With $`|e^x-1|\le|x|e^{|x|}`$ the $`L^1(\mu_\beta)`$ norm of the density minus 1 is at most $`Ch^2`$. $`\square`$

It remains to show, for small $`h`$ and all $`\gamma\ge1`$: $`P`$ has exactly one invariant probability $`\mu'`$, and $`\|\mu'-\mu_\beta\|_{TV}\le Ch^2`$.

## 2. The local energy error

Let $`\theta(z)=H(Vz)-H(z)`$ and $`\theta'(z)=\theta(V^{-1}z)=H(z)-H(V^{-1}z)`$. Since $`V`$ preserves volume,

```math
\int \Psi(Vz)e^{-\theta(z)}d\mu_\beta=\int\Psi\,d\mu_\beta,\qquad \int Vf\,d\mu_\beta=\int fe^{\theta'}d\mu_\beta. \quad(2)
```

**Lemma 2.** Let $`x=q`$, $`y=q'`$, let $`x_m,y_m`$ be the pair vectors ($`y_m=x_m+d_m`$, $`d_m`$ the real displacement), $`d_m=h(v_m+\frac h2(F_i-F_j)(x))`$.

(a) Exactly, $`\theta=\sum_me_m+\frac{h^2}8(|F(y)|^2-|F(x)|^2)`$ with $`e_m=\phi(y_m)-\phi(x_m)-\frac12(\nabla\phi(x_m)+\nabla\phi(y_m))\cdot d_m`$.

(b) $`\theta=h^3w+R_1`$ with $`|R_1|\le Ch^4(1+|p|)^4`$, $`w=\sum_mw_m`$,

```math
w_m=-\tfrac1{12}D^3\phi(r_m)[v_m,v_m,v_m]-\tfrac14(F_i-F_j)\cdot D^2\phi(r_m)v_m .
```

So $`w_m`$ is odd in $`v_m`$ when $`q`$ and $`(I-\Pi_m)p`$ are fixed, $`\mathbb E_mw_m=0`$, and $`|w_m|\le Cb_m^{1/2}(1+|v_m|^3)`$.

(c) Let $`\omega(s)=\min(s,s^3)+h^3+h^2\min(1,s)`$ and $`g(z)=\sum_mb_m^{1-\varepsilon}\omega(h|v_m|)`$. Then $`|\theta(z)|\le C_1(g(z)+g(Vz))`$.

*Proof.* (a) $`\frac12|p'|^2-\frac12|p|^2=\frac h2p\cdot(F(x)+F(y))+\frac{h^2}8|F(x)+F(y)|^2`$, and $`hp=(y-x)-\frac{h^2}2F(x)`$. Hence this equals $`\frac12(F(x)+F(y))\cdot(y-x)-\frac{h^2}4(|F(x)|^2+F(x)\cdot F(y))+\frac{h^2}8|F(x)+F(y)|^2=\frac12(F(x)+F(y))\cdot(y-x)+\frac{h^2}8(|F(y)|^2-|F(x)|^2)`$. Finally $`F(x)\cdot(y-x)=-\sum_m\nabla\phi(x_m)\cdot d_m`$, and the same at $`y`$.

(b) The trapezoidal rule gives $`e_m=-\frac1{12}D^3\phi(x_m)[d_m,d_m,d_m]+O(|d_m|^4)`$, and $`d_m=hv_m+O(h^2)`$. Also $`|F(y)|^2-|F(x)|^2=2hF(x)\cdot DF(x)[p]+O(h^2(1+|p|)^2)`$ and $`F\cdot DF[p]=-\sum_m(F_i-F_j)\cdot D^2\phi(r_m)v_m`$. The bound on $`w_m`$ is property (b).

(c) Let $`\ell=|d_m|`$ and $`B=\max(b(x_m),b(y_m))`$. First, $`|e_m|\le C(1+\ell)B^{1-\varepsilon/2}`$ by property (b), as only end point values enter. (3)
If $`\ell\ge0.01`$ this is at most $`C\min(\ell,\ell^3)B^{1-\varepsilon}`$. Let $`\ell\lt 0.01`$. Since $`1.01\lt L/2`$, all points of the segment that lie in the support of $`\phi`$ lie in the same ball. On the segment $`r(t)=x_m+td_m`$, measured from the centre of that ball, $`\varrho(t)=1-|r(t)|^2=(1-t)\varrho(0)+t\varrho(1)+t(1-t)\ell^2`$. Let $`\varrho_*=\max(\varrho(0),\varrho(1))`$. If $`\varrho_*\le0`$ then $`e_m=0`$. If $`0\lt \varrho_*\le\ell`$ then $`B\le e^{1-1/\ell}`$ and (3) gives $`|e_m|\le CB^{1-\varepsilon}B^{\varepsilon/2}\le C\ell^3B^{1-\varepsilon}`$. If $`\varrho_*\gt \ell`$ then $`1/\varrho_*-1/(\varrho_*+\ell^2/4)\le\frac14`$, so $`b\le e^{1/4}B`$ on the segment, and the remainder form of the trapezoidal rule gives $`|e_m|\le C\ell^3\sup|D^3\phi|\le C\ell^3B^{1-\varepsilon}`$. In all cases $`|e_m|\le C\min(\ell,\ell^3)B^{1-\varepsilon}`$. In the same way $`|\nabla\phi(y_m)-\nabla\phi(x_m)|\le C\min(1,\ell)B^{1-\varepsilon}`$, so the last term in (a) is at most $`Ch^2\sum_m\min(1,\ell_m)B_m^{1-\varepsilon}`$.
Now $`|\ell_m-h|v_m||\le Ch^2`$, and $`h|v_m(Vz)|`$ differs from $`h|v_m(z)|`$ by at most $`Ch^2`$. If $`s`$ is one of these two numbers and $`s\ge h`$, then $`\ell_m\le Cs`$. If $`s\lt h`$, then $`\ell_m\le Ch`$. So $`\min(\ell_m,\ell_m^3)+h^2\min(1,\ell_m)\le C\omega(s)`$ for both choices of $`s`$. $`\square`$

Since $`\omega(s)\le 2s+2h^2`$, there is $`C_2`$ such that with

```math
\Theta(z)=C_2\sum_mb_m^{1-\varepsilon}(h|v_m|+h^2),\qquad|\theta(z)|\le\Theta(z)+\Theta(Vz). \quad(4)
```

**Lemma 3.** $`\|e^{\theta'}-1-h^3w\|\le Ch^4`$ and $`\|e^{\theta'}-1\|\le Ch^3`$, $`\int|\theta|d\mu_\beta\le Ch^3`$.

*Proof.* $`V^{-1}z=z+O(h(1+|p|))`$, so by Lemma 2(b) $`\theta'=h^3w+O(h^4(1+|p|)^4)`$. By (4) $`|\theta'|\le Ch(1+|p|)`$. Use $`|e^x-1-x|\le x^2e^{|x|}`$ and Gaussian moments. $`\square`$

## 3. Gaussian estimates on the momentum fibres

Fix $`q`$. All operators in this section act on $`L^2(\mathcal P,\text{standard Gaussian})`$ and then fibrewise on $`L^2(\mu_\beta)`$. The update of pair $`m`$ is the Mehler operator $`O_mf(p)=\mathbb Ef(A_mp+(I-A_m^2)^{1/2}\xi)`$, where $`A_m=I`$ on $`E_m^\perp`$, and on $`E_m`$ the matrix $`A_m`$ has the eigenvalue $`e^{-\tau_\parallel h}`$ (once) and $`e^{-\tau_\perp h}`$ (twice), $`\tau_\perp=\gamma b_m`$, $`\tau_\parallel=\gamma b_m(1+r_m^2)`$. So $`0\le A_m\le I`$ and $`0\le O_m\le I`$ is self-adjoint. In terms of the number operators, $`O_m=\exp(-h(\tau_\parallel N_\parallel+\tau_\perp N_\perp))\le e^{-\kappa b_mN_m}`$, where $`N_m=-\Delta+x\cdot\nabla`$ acts in $`x=\Pi_mp\in E_m\cong\mathbb R^3`$, $`|x|^2=|v_m|^2/2`$. The operators commute because $`N_\parallel`$ and $`N_\perp`$ act on orthogonal directions. Set

```math
t_m=\min(1,\kappa b_m)\ \ge\ \min(1,\kappa)b_m .
```

**Lemma 4.** Let $`D(f)=\|f\|^2-\|Of\|^2`$. Then
(a) $`\sum_m\langle(I-O_m)f,f\rangle\le CD(f)`$ and $`\sum_m\langle(I-O_m)Of,Of\rangle\le CD(f)`$.
(b) If $`A=A_{m_{300}}\cdots A_{m_1}`$ is the matrix of $`O`$, that is $`Of(p)=\mathbb Ef(Ap+\Sigma\xi)`$ with $`\Sigma\Sigma^T=I-AA^T`$, then $`I-A^TA\ge c\sum_mt_m\Pi_m`$ and $`I-AA^T\ge c\sum_mt_m\Pi_m`$.

*Proof.* (a) Write $`O=T_1\cdots T_{300}`$, $`u_{300}=f`$, $`u_{j-1}=T_ju_j`$, so $`u_0=Of`$. For a self-adjoint $`0\le T\le I`$ we have $`I-T^2\ge I-T\ge(I-T)^2`$. So $`D(f)=\sum_j(\|u_j\|^2-\|T_ju_j\|^2)\ge\sum_j\langle(I-T_j)u_j,u_j\rangle\ge\sum_j\|u_j-u_{j-1}\|^2`$. Hence $`\|u_i-u_j\|\le\sqrt{300D}`$ for all $`i,j`$, and $`\|(I-T_j)^{1/2}u_i\|\le\|(I-T_j)^{1/2}u_j\|+\|u_i-u_j\|\le(1+\sqrt{300})\sqrt D`$. Take $`i=300`$ and $`i=0`$ and sum over $`j`$.
(b) The same argument for the matrices $`A_m`$, in both orders, gives $`I-A^TA\ge c\sum_m(I-A_m)`$, and $`I-A_m\ge(1-e^{-\kappa b_m})\Pi_m\ge(1-e^{-1})t_m\Pi_m`$. $`\square`$

**Lemma 5.** For every pair $`m`$ and $`f\in L^2(\mu_\beta)`$, with $`f_m^\perp=f-\mathbb E_mf`$,
(a) $`\int t_m(f_m^\perp)^2d\mu_\beta\le C\langle(I-O_m)f,f\rangle`$,
(b) $`\int\min(1,t_m|v_m|^2)(f_m^\perp)^2d\mu_\beta\le C\langle(I-O_m)f,f\rangle`$.
(c) For $`\eta\in(0,1]`$ let $`g^\eta=\sum_mb_m^{1-\varepsilon}\omega(h|v_m|)\mathbf 1\{b_m^{1-\varepsilon}h|v_m|\le\eta\}`$. If $`h\le h_0(\eta)`$ then

```math
\int g^\eta f^2d\mu_\beta\le C\eta\sum_m\langle(I-O_m)f,f\rangle+Ch^{3-\delta}\|f\|^2 ,
```

with $`C`$ independent of $`\eta`$.

*Proof.* $`O_mf-f=O_mf_m^\perp-f_m^\perp`$ and $`\langle(I-O_m)f,f\rangle=\langle(I-O_m)f_m^\perp,f_m^\perp\rangle\ge\langle(1-e^{-\tau N})f_m^\perp,f_m^\perp\rangle`$ with $`\tau=\kappa b_m`$, $`N=N_m`$. (a) $`N\ge1`$ on functions with $`\mathbb E_mf=0`$. (b) $`N`$ is unitarily equivalent to $`-\Delta+|x|^2/4-3/2`$ by a multiplication operator, so $`N+\frac32\ge|x|^2/4`$ as quadratic forms. Let $`Y=\tau|x|^2/4`$. The function $`s/(1+s)`$ is operator monotone and subadditive on $`[0,\infty)`$, so $`\frac Y{1+Y}\le\frac{\tau N+3\tau/2}{1+\tau N+3\tau/2}\le\frac{\tau N}{1+\tau N}+\min(1,\tfrac{3\tau}2)`$. Also $`\frac s{1+s}\le\min(1,s)\le2(1-e^{-s})`$. With (a) this gives (b), because $`\frac Y{1+Y}\ge c\min(1,\tau|v_m|^2)`$.
(c) Consider one term $`g_m`$. Where $`|v_m|\le h^{-\delta/3}`$, $`\omega(h|v_m|)\le3h^{3-\delta}`$. Let $`|v_m|\gt h^{-\delta/3}`$ and split $`f=\mathbb E_mf+f_m^\perp`$. Since $`g_m\le\eta+2h^2\le3`$ and $`v_m`$ is independent of $`\mathbb E_mf`$, the first part contributes at most $`CP(|v_m|\gt h^{-\delta/3})\|f\|^2\le Ch^3\|f\|^2`$. For the second part we show $`g_m\le C\eta\min(1,t_m|v_m|^2)+Ch^3`$ and use (b). If $`t_m|v_m|^2\ge1`$, then $`g_m\le\eta+2h^2\le2\eta`$. Otherwise $`hb_m|v_m|^2\lt 1`$, because $`t_m\ge\min(1,hb_m)=hb_m`$. Now $`s=h|v_m|\ge h`$, so $`\omega(s)\le2s^2+h^3`$ and $`\omega(s)\le3s`$. If $`b_m^\varepsilon\ge h^{1/2}`$, then $`g_m\le2b_m^{1-\varepsilon}h^2|v_m|^2+h^3\le2h^{1/2}\,hb_m|v_m|^2+h^3\le2h^{1/2}t_m|v_m|^2+h^3`$. If $`b_m^\varepsilon\lt h^{1/2}`$, then $`g_m\le3b_m^{1-\varepsilon}h(hb_m)^{-1/2}=3h^{1/2}b_m^{1/2-\varepsilon}\le3h^{1/2+(1/2-\varepsilon)/(2\varepsilon)}=3h^5`$. $`\square`$

**Lemma 6.** Let $`\ell=\sum_m\ell_m`$, $`\ell'=\sum_m\ell'_m`$ with $`\ell_m,\ell'_m\in E_m`$, both zero when $`b_m=0`$. Then multiplication by $`e^{\ell'\cdot p}`$, then $`O`$, then multiplication by $`e^{\ell\cdot p}`$ is bounded on $`L^2(\mathcal P)`$ with norm at most $`\exp\big(C\sum_m(|\ell_m|^2+|\ell_m'|^2)/t_m\big)`$.

*Proof.* Let $`E=\sum_{b_m\gt 0}E_m`$. $`A`$ is the identity on $`E^\perp`$ and maps $`E`$ to $`E`$, and by Lemma 4(b) $`I-G`$, $`G=A^TA`$, and $`I-G'`$, $`G'=AA^T`$, are invertible on $`E`$. We have $`O(e^{\alpha\cdot p})=\exp(A^T\alpha\cdot p+\frac12(|\alpha|^2-|A^T\alpha|^2))`$ and $`O^*(e^{\alpha\cdot p})=\exp(A\alpha\cdot p+\frac12(|\alpha|^2-|A\alpha|^2))`$. For a positive operator $`T`$ and positive functions $`u,u'`$ with $`Tu'\le K_1u`$, $`T^*u\le K_2u'`$, the Schur test gives $`\|T\|\le\sqrt{K_1K_2}`$. Take $`T=e^{\ell\cdot p}Oe^{\ell'\cdot p}`$, $`u=e^{\alpha\cdot p}`$, $`u'=e^{\alpha'\cdot p}`$ and put $`x=\ell+\alpha`$, $`x'=\ell'+\alpha'`$. The conditions hold with equality if $`\alpha=\ell+A^Tx'`$, $`\alpha'=\ell'+Ax`$, that is $`x=2\ell+A^Tx'`$, $`x'=2\ell'+Ax`$, so $`x=(I-G)^{-1}(2\ell+2A^T\ell')`$ and $`x'=(I-G')^{-1}(2\ell'+2A\ell)`$. Then $`\log\|T\|\le\frac14[x\cdot(I-G)x+x'\cdot(I-G')x']`$. By $`|a+b|^2\le2|a|^2+2|b|^2`$ in the norm of $`(I-G)^{-1}`$ and by $`A(I-G)^{-1}A^T=(I-G')^{-1}-I`$ the first term in the bracket is at most $`8[\ell\cdot(I-G)^{-1}\ell+\ell'\cdot(I-G')^{-1}\ell']`$, and the second one is bounded in the same way. So $`\log\|T\|\le4[\ell\cdot(I-G)^{-1}\ell+\ell'\cdot(I-G')^{-1}\ell']`$. Finally $`\ell\cdot(I-G)^{-1}\ell=\sup_{y\in E}(2\ell\cdot y-y\cdot(I-G)y)\le\sup_y\sum_m(2\ell_m\cdot\Pi_my-ct_m|\Pi_my|^2)\le\sum_m|\ell_m|^2/(ct_m)`$, and the same for $`\ell'`$. $`\square`$

Let $`\chi^c=\chi^c_\eta`$ be the indicator of the set where $`b_m^{1-\varepsilon}h|v_m|\gt \eta`$ for at least one $`m`$, and $`\chi=1-\chi^c`$.

**Lemma 7.** For $`\eta\in(0,1]`$ and $`h\le h_0(\eta)`$, with $`\tau_h=e^{-c_\eta/h}`$:
$`\|e^{2\Theta}Oe^{2\Theta}\|\le C`$, $`\ \|\chi^ce^{2\Theta}Oe^{2\Theta}\|\le\tau_h`$, $`\ \|e^{2\Theta}Oe^{2\Theta}\chi^c\|\le\tau_h`$, $`\ \|\chi^ce^{2\Theta}\|_{L^2(\mu_\beta)}\le\tau_h`$.

*Proof.* For $`\lambda\ge0`$, $`e^{\lambda|v_m|}\le\sum_{\sigma\in\{\pm1\}^3}e^{\lambda\sigma\cdot v_m}`$, and $`\sigma\cdot v_m=\ell\cdot p`$ with $`\ell\in E_m`$, $`|\ell|=\sqrt6`$. So $`e^{2\Theta}`$ is at most $`C`$ times a sum of $`8^{300}`$ exponentials $`e^{\ell\cdot p}`$ with $`|\ell_m|\le Chb_m^{1-\varepsilon}`$. As $`\gamma\ge1`$, $`t_m\ge hb_m`$, and $`|\ell_m|^2/t_m\le Chb_m^{1-2\varepsilon}\le Ch`$. Lemma 6 gives the first bound. On the set $`\{b_{m}^{1-\varepsilon}h|v_{m}|\gt \eta\}`$ we have $`1\le e^{s(|v_m|-\varrho)}`$ with $`\varrho=\eta/(hb_m^{1-\varepsilon})`$ and any $`s\ge0`$ that may depend on $`q`$. Take $`s=c't_m\varrho`$. By Lemma 6 the norm of the corresponding operator is at most $`C\exp(C s^2/t_m+Ch-s\varrho)\le C\exp(-c''t_m\varrho^2)`$ for a small fixed $`c'`$, and $`t_m\varrho^2\ge hb_m\eta^2h^{-2}b_m^{-2+2\varepsilon}\ge\eta^2/h`$. Sum over $`m`$. The argument for $`\chi^c`$ on the right is the same. The last bound follows from $`|v_m|\ge\eta/h`$ on the support of the $`m`$-th indicator. $`\square`$

On the support of $`\chi^c`$ there is $`m`$ with $`\min(1,hb_m)|v_m|^2\ge\eta^2h^{-1}b_m^{-1+2\varepsilon}\ge1`$ for small $`h`$. So by Lemma 5(b) with $`\gamma=1`$ and the last bound of Lemma 7, writing $`O_m^1`$ for $`O_m`$ with $`\gamma=1`$,

```math
\|\chi^cf\|^2\le C\sum_m\langle(I-O_m^1)f,f\rangle+C\tau_h\|f\|^2. \quad(5)
```

(Split $`f=\mathbb E_mf+f_m^\perp`$ on the $`m`$-th set. For the first part use that $`v_m`$ is independent of $`\mathbb E_mf`$ given $`q`$.)

## 4. The auxiliary chain

Let $`a(z)=\min(1,e^{-\theta(z)})`$. The auxiliary chain moves by $`V`$, is killed with probability $`1-a`$, and has a noise step $`\mathcal N`$ with friction of order one. It does not depend on $`\gamma`$. Fix $`p_1\in(0,1/108]`$ and $`\Lambda_0\ge1`$ (chosen in Section 8). Let $`\mathsf M(v)=(4\pi)^{-3/2}e^{-|v|^2/4}`$ be the law of $`v_m`$. The jump operator of pair $`m`$ is

```math
C_mf=f+\int\kappa_m(v_m,v')\big(f(v')-f(v_m)\big)dv',\quad \kappa_m(v,v')=p_1\frac{\min(1,hb_m(\Lambda_0+s))}{(\Lambda_0+s)^3}\min\Big(1,\frac{\mathsf M(v')}{\mathsf M(v)}\Big),\ \ s=\max(|v|,|v'|),
```

where $`f(v')`$ means that $`v_m`$ is replaced by $`v'`$ and $`q`$, $`(I-\Pi_m)p`$ are kept. Set

```math
\mathcal N=\frac1{600}\sum_m(O_m^1+C_m),\qquad \widetilde P=\mathcal N\,a\,V,\quad \widetilde Pf(z)=\mathcal N(a\cdot f\circ V)(z).
```

**Lemma 8.** (a) The total jump rate $`\int\kappa_m(v,v')dv'`$ is at most $`27p_1\min(1,hb_m(\Lambda_0+|v|))\le1/4`$. The kernel is reversible for $`\mathsf M`$. $`\mathcal N`$ is a self-adjoint Markov operator with $`0\le\mathcal N\le I`$.
(b) $`I-O_m^1\le600(I-\mathcal N)`$ and $`I-\mathcal N\le C\sum_m(I-O_m^1)`$ for small $`h`$.
(c) $`I-O_m^1\le I-O_m\le\gamma(I-O_m^1)`$.
(d) $`\widetilde P`$ and $`\widetilde P^*`$ are contractions of $`L^2(\mu_\beta)`$, positive, with $`\widetilde P1\le1`$ and $`\widetilde P^*1\le1`$.

*Proof.* (a) $`\mathsf M(v)\kappa_m(v,v')`$ is symmetric. The part $`|v'|\le|v|`$ gives at most $`p_1\frac{4\pi}3\min(1,hb_m(\Lambda_0+|v|))`$. For $`|v'|\gt |v|`$ the function $`\min(1,hb_mx)/x`$ is decreasing, so this part is at most $`p_1\frac{\min(1,hb_m(\Lambda_0+|v|))}{\Lambda_0+|v|}\int_{|v|}^\infty\frac{4\pi s^2}{(\Lambda_0+s)^2}e^{-(s^2-|v|^2)/4}ds\le4\pi\sqrt\pi\,p_1\min(1,hb_m(\Lambda_0+|v|))`$. The sum of the constants is $`\frac{4\pi}3+4\pi^{3/2}\lt 27`$. A reversible jump operator with total rate at most $`1/4`$ satisfies $`0\le I-C_m\le\frac12`$.
(b) The first bound holds since all terms of $`I-\mathcal N`$ are nonnegative. For the second, $`\langle(I-C_m)f,f\rangle=\langle(I-C_m)f_m^\perp,f_m^\perp\rangle\le2\int(\text{rate})(f_m^\perp)^2\le C\int\min(1,hb_m(\Lambda_0+|v_m|))(f_m^\perp)^2`$, and $`\min(1,hb_m(\Lambda_0+|v|))\le(\Lambda_0+1)hb_m+\min(1,hb_m|v|^2)`$. Use Lemma 5(a),(b) with $`\gamma=1`$, where $`t_m=hb_m`$.
(c) $`O_m=(O_m^1)^\gamma`$ in the functional calculus, and $`1-e^{-s}\le1-e^{-\gamma s}\le\gamma(1-e^{-s})`$ for $`s\ge0`$, $`\gamma\ge1`$.
(d) With $`\widehat Wf=e^{-\theta/2}Vf`$, which is unitary by (2), $`aVf=ae^{\theta/2}\widehat Wf`$ and $`ae^{\theta/2}=e^{-|\theta|/2}\le1`$. $`\widetilde P1\le1`$ is clear. $`(aV)^*f=\min(1,e^{\theta'})f\circ V^{-1}`$ by (2), so $`\widetilde P^*1=(aV)^*\mathcal N1\le1`$. $`\square`$

**Proposition 9 (gap of the auxiliary chain).** $`p_1`$, $`\Lambda_0`$ can be fixed such that the following holds. There are $`T\lt \infty`$ and $`\rho\lt 1`$ such that for small $`h`$, $`n=\lceil T/h\rceil`$, and every $`f\in L^2(\mu_\beta)`$ with $`\int fd\mu_\beta=0`$: $`\ |\langle f,\widetilde P^{*n}f\rangle|\le\rho\|f\|^2`$.

The proof is in Section 8. From now on $`p_1,\Lambda_0,T,\rho`$ are fixed, and $`n\le Ch^{-1}`$.

## 5. The main estimate: comparison of all frictions with friction one

Let $`\mathcal H=\{f:\|f\|_{\mathcal H}=\|e^\Theta f\|\lt \infty\}`$. By (4), $`|Pf|\le O\big(e^{\Theta/2}\widehat W(e^{\Theta/2}|f|)\big)`$, (6)
since $`|Vf|=e^{\theta/2}|\widehat Wf|`$ and $`e^{\Theta(Vz)/2}|\widehat Wf|(z)=\widehat W(e^{\Theta/2}|f|)(z)`$. So by Lemma 7 $`P`$ is bounded on $`\mathcal H`$, with norm at most a constant $`C_0`$, for small $`h`$ and all $`\gamma\ge1`$. Fix $`\alpha_0=C_0+1`$.

**Proposition 10.** Let $`f\in\mathcal H`$, $`\int fd\mu_\beta=0`$, $`0\le\alpha\le\alpha_0`$, $`\varphi=(1+\alpha)f-Pf`$. Let $`\eta`$ be a certain fixed constant and $`\varphi_c=\|\chi^c_\eta e^\Theta\varphi\|`$. For small $`h`$ and all $`\gamma\ge1`$:
(a) $`\|f\|\le CM(\|\varphi\|+\varphi_c)`$, and $`\|f\|_{\mathcal H}\le C\|f\|+2\varphi_c`$.
(b) $`\sum_m\langle(I-O_m)f,f\rangle\le CM(\|\varphi\|+\varphi_c)^2`$.

*Proof.* Write $`\mathsf N=\|f\|`$.

*Step 1, tails.* From $`(1+\alpha)f=\varphi+Pf`$, (6) and Lemma 7, $`\|\chi^ce^\Theta f\|\le\varphi_c+\tau_h\|f\|_{\mathcal H}`$. On the support of $`\chi`$ we have $`\Theta\le C`$. So $`\|f\|_{\mathcal H}\le C\mathsf N+\|\chi^ce^\Theta f\|`$, and for small $`h`$

```math
\|f\|_{\mathcal H}\le C\mathsf N+2\varphi_c,\qquad\|\chi^ce^\Theta f\|\le\rho_0:=C(\varphi_c+\tau_h\mathsf N).
```

*Step 2, decomposition.* Let $`k=\widehat Wf`$, $`\|k\|=\mathsf N`$. Let $`\mathcal K=\{z:\chi(z)=\chi(Vz)=1\}`$. On $`\mathcal K`$, $`|\theta|\le C(\eta+h^2)\le1`$ by (4), if $`\eta`$ is small and then $`h`$ is small. Put $`u=\mathbf 1_{\mathcal K}e^{\theta/2}k`$ and $`k_c=\mathbf 1_{\mathcal K^c}k`$. Then $`Pf=Ou+r`$ with $`r=O(e^{\theta/2}k_c)`$. Since $`\mathcal K^c\subset\{\chi^c(z)=1\}\cup\{\chi^c(Vz)=1\}`$, (6) and Lemma 7 give $`\|r\|\le\tau_h\|f\|_{\mathcal H}+C\|\chi^ce^\Theta f\|\le C\rho_0`$. We enlarge $`\rho_0`$ by a constant so that $`\|r\|\le\rho_0`$. Let $`D=\|u\|^2-\|Ou\|^2\ge0`$.

*Step 3, energy estimate.* On $`\mathcal K`$, $`e^\theta\le1+2|\theta|`$, so by Lemma 2(c)

```math
\|u\|^2\le\|\mathbf 1_{\mathcal K}k\|^2+2C_1\int_{\mathcal K}g(z)k^2d\mu_\beta+2C_1\int_{\mathcal K}g(Vz)k^2d\mu_\beta .
```

On $`\mathcal K`$, $`g(z)=g^\eta(z)`$, $`g(Vz)=g^\eta(Vz)`$ and $`k^2\le e\,u^2`$. By Lemmas 5(c) and 4(a) the first integral is at most $`C\eta D+Ch^{3-\delta}\mathsf N^2`$. By (2) the second one is at most $`\int g^\eta f^2d\mu_\beta\le C\eta\sum_m\langle(I-O_m)f,f\rangle+Ch^{3-\delta}\mathsf N^2`$. From $`(1+\alpha)f=\varphi+Ou+r`$ and Lemma 4(a),

```math
\sum_m\langle(I-O_m)f,f\rangle\le C(D+\|\varphi\|^2+\rho_0^2). \quad(7)
```

Further $`\|Pf\|^2\le(\|Ou\|+\rho_0)^2\le\|u\|^2-D+C\mathsf N\rho_0+\rho_0^2`$ and $`\|\mathbf 1_{\mathcal K}k\|^2=\mathsf N^2-\|k_c\|^2`$. Now fix $`\eta`$ so small that all terms $`C\eta D`$ together are at most $`D/2`$. Since $`\|Pf\|^2=\|(1+\alpha)f-\varphi\|^2\ge(1+\alpha)^2\mathsf N^2-2(1+\alpha)\mathsf N\|\varphi\|`$, we get

```math
D+\|k_c\|^2+\alpha\mathsf N^2\le C\Xi,\qquad\Xi:=\mathsf N(\|\varphi\|+\rho_0)+h^{3-\delta}\mathsf N^2+\|\varphi\|^2+\rho_0^2. \quad(8)
```

The same computation shows

```math
\int_{\mathcal K}|\theta|k^2d\mu_\beta\le C\Xi. \quad(9)
```

*Step 4, duality with the auxiliary chain.* Let $`f_j=\widetilde P^{*j}f`$ and $`\mathcal G=\sum_{j\lt n}f_j`$. Then $`f=(I-\widetilde P^*)\mathcal G+f_n`$, and by Proposition 9

```math
(1-\rho)\mathsf N^2\le\langle(I-\widetilde P)f,\mathcal G\rangle. \quad(10)
```

By Lemma 8(d) $`\|\mathcal G\|\le n\mathsf N`$. Moreover $`\|f_{j+1}\|=\|(aV)^*\mathcal Nf_j\|\le\|\mathcal Nf_j\|`$ and $`\mathcal N^2\le\mathcal N`$, so $`\sum_{j\lt n}\langle(I-\mathcal N)f_j,f_j\rangle\le\sum_{j\lt n}(\|f_j\|^2-\|\mathcal Nf_j\|^2)\le\mathsf N^2`$. By the Cauchy inequality for the form of $`I-\mathcal N`$,

```math
\langle(I-\mathcal N)\mathcal G,\mathcal G\rangle\le n\mathsf N^2. \quad(11)
```

With Lemma 8(b),(c): $`\langle(I-O_m)\mathcal G,\mathcal G\rangle\le\min(\|\mathcal G\|^2,600\gamma\langle(I-\mathcal N)\mathcal G,\mathcal G\rangle)\le CM\mathsf N^2`$. (12)

*Step 5, the terms.* We have $`f=\varphi-\alpha f+Ou+r`$ and $`aVf=ae^{\theta/2}k=au+ae^{\theta/2}k_c`$. Hence

```math
(I-\widetilde P)f=(\varphi-\alpha f+r)-(I-O)u+(I-\mathcal N)u+\mathcal N(1-a)u-\mathcal N(ae^{\theta/2}k_c).
```

Pair each term with $`\mathcal G`$.

T1: $`|\langle\varphi-\alpha f+r,\mathcal G\rangle|\le Ch^{-1}\mathsf N(\|\varphi\|+\rho_0)+Ch^{-1}\alpha\mathsf N^2\le Ch^{-1}\mathsf N(\|\varphi\|+\rho_0)+CM\Xi`$, by (8) and $`h^{-1}\le M`$.

T2: with $`u_j`$ as in the proof of Lemma 4 for $`f`$ replaced by $`u`$, $`(I-O)u=\sum_j(I-T_j)u_j`$ and $`\sum_j\langle(I-T_j)u_j,u_j\rangle\le D`$. By Cauchy and (12), $`|\langle(I-O)u,\mathcal G\rangle|\le C\sqrt D\sqrt M\mathsf N\le C\sqrt{M\Xi}\,\mathsf N`$.

T3: by Lemma 8(b),(c) and Lemma 4(a) $`\langle(I-\mathcal N)u,u\rangle\le CD`$. With (11), $`|\langle(I-\mathcal N)u,\mathcal G\rangle|\le C\sqrt D\sqrt n\,\mathsf N\le C\sqrt{M\Xi}\,\mathsf N`$.

T4: on $`\mathcal K`$, $`0\le1-a\le|\theta|\le C_1(g^\eta(z)+g^\eta(Vz))`$. So $`|\langle(1-a)u,\mathcal N\mathcal G\rangle|\le(\int_{\mathcal K}|\theta|u^2)^{1/2}(\int_{\mathcal K}|\theta|(\mathcal N\mathcal G)^2)^{1/2}`$. The first factor is at most $`C\sqrt\Xi`$ by (9). For the second factor, first, by Lemma 5(c) with $`\gamma=1`$, Lemma 8(b) and (11), using that $`\mathcal N`$ commutes with $`I-\mathcal N`$ and $`\mathcal N\le I`$,

```math
\int g^\eta(\mathcal N\mathcal G)^2\le C\langle(I-\mathcal N)\mathcal N\mathcal G,\mathcal N\mathcal G\rangle+Ch^{3-\delta}\|\mathcal G\|^2\le C(n+h^{3-\delta}n^2)\mathsf N^2\le Ch^{-1}\mathsf N^2 .
```

Second, $`\widetilde P^*\mathcal G(Vz)=e^{\theta(z)}(a\mathcal N\mathcal G)(z)`$, so on $`\mathcal K`$, where $`|\theta|\le1`$, $`(\mathcal N\mathcal G)^2(z)\le C e^{-\theta(z)}(\widetilde P^*\mathcal G)^2(Vz)`$, and by (2) $`\int_{\mathcal K}g^\eta(Vz)(\mathcal N\mathcal G)^2\le C\int g^\eta(\widetilde P^*\mathcal G)^2`$. As $`\widetilde P^*\mathcal G=\mathcal G-f+f_n`$ and $`g^\eta\le C`$, this is at most $`C\int g^\eta\mathcal G^2+C\mathsf N^2\le Ch^{-1}\mathsf N^2`$, by the same argument as before. So T4 is at most $`C\sqrt\Xi h^{-1/2}\mathsf N\le C\sqrt{M\Xi}\,\mathsf N`$.

T5: $`ae^{\theta/2}\le1`$. The part of $`k_c`$ on $`\{\chi^c(Vz)=1\}`$ has norm at most $`\|\chi^cf\|\le\rho_0`$ and contributes at most $`Ch^{-1}\rho_0\mathsf N`$. The part on $`\{\chi^c(z)=1\}`$ contributes at most $`\|k_c\|\,\|\chi^c\mathcal N\mathcal G\|`$, and by (5), Lemma 8(b) and (11) $`\|\chi^c\mathcal N\mathcal G\|^2\le C(n+\tau_hn^2)\mathsf N^2\le Ch^{-1}\mathsf N^2`$. With (8) the contribution is at most $`C\sqrt{M\Xi}\,\mathsf N`$.

*Step 6, conclusion.* By (10), $`\mathsf N^2\le C[h^{-1}\mathsf N(\|\varphi\|+\rho_0)+\sqrt{M\Xi}\,\mathsf N+M\Xi]`$, hence $`\mathsf N^2\le C[h^{-2}(\|\varphi\|+\rho_0)^2+M\Xi]`$. Let $`\Phi=\|\varphi\|+\varphi_c`$. Then $`\rho_0\le C(\Phi+\tau_h\mathsf N)`$ and

```math
M\Xi\le CM\mathsf N\Phi+CM\tau_h\mathsf N^2+Mh^{3-\delta}\mathsf N^2+CM\Phi^2 .
```

As $`M\le h^{-2}`$, the terms with $`\tau_h`$ and $`h^{3-\delta}`$ are absorbed for small $`h`$. As $`h^{-1}\le M`$, $`\mathsf N^2\le C[M^2\Phi^2+M\mathsf N\Phi]`$, so $`\mathsf N\le CM\Phi`$. This is (a). Then $`\Xi\le CM\Phi^2+h^{3-\delta}CM^2\Phi^2+C\Phi^2\le CM\Phi^2`$, and (b) follows from (7) and (8). $`\square`$

## 6. An invariant measure with a density, and its bias

**Lemma 11.** For small $`h`$ and all $`\gamma\ge1`$ there is a probability density $`G\ge0`$ relative to $`\mu_\beta`$ with $`e^{-\Theta}G\in L^2(\mu_\beta)`$ such that $`L(\psi)=\int\psi Gd\mu_\beta`$ satisfies $`L(P\psi)=L(\psi)`$ for $`\psi\in\mathcal H`$. For each $`\psi\in\mathcal H`$ there is $`f\in\mathcal H`$ with $`\int fd\mu_\beta=0`$ and $`f-Pf=\psi-L(\psi)`$.

*Proof.* $`P1=1`$, so $`P`$ acts on $`X=\mathcal H/\mathbb R`$. Let $`0\le\alpha\le\alpha_0`$, let $`f\in\mathcal H`$ have mean zero and $`\varphi=(1+\alpha)f-Pf`$. Let $`c\in\mathbb R`$ and $`\varphi_1=\varphi-c`$. As $`O`$ preserves $`\mu_\beta`$, (2) gives $`\int\varphi d\mu_\beta=-\int f(e^{\theta'}-1)d\mu_\beta`$, which is at most $`Ch^3\|f\|`$ by Lemma 3. So $`|c|\le\|\varphi_1\|+Ch^3\|f\|`$. Proposition 10(a) gives $`\|f\|\le CM(\|\varphi_1\|_{\mathcal H}+h^3\|f\|)`$, and since $`Mh^3\le h`$, $`\|f\|\le CM\|\varphi_1\|_{\mathcal H}`$ and $`\|f\|_{\mathcal H}\le CM\|\varphi_1\|_{\mathcal H}`$. Taking the infimum over $`c`$, $`\|(1+\alpha-P)[f]\|_X\ge c_h\|[f]\|_X`$ with $`c_h\gt 0`$ independent of $`\alpha\in[0,\alpha_0]`$. At $`\alpha=\alpha_0`$ the operator $`1+\alpha-P`$ is invertible on $`X`$ by the Neumann series. By the method of continuity it is invertible on $`X`$ for all $`\alpha\in[0,\alpha_0]`$, with inverse bounded by $`c_h^{-1}`$, and also for $`\alpha\gt \alpha_0`$.

So for $`\psi\in\mathcal H`$ there are a unique mean zero $`f\in\mathcal H`$ and a unique constant, called $`-L(\psi)`$, with $`f-Pf=\psi-L(\psi)`$. $`L`$ is linear and bounded on $`\mathcal H`$, $`L(1)=1`$, and $`L(\psi-P\psi)=0`$ because $`\psi-P\psi=(I-P)\psi`$.

*Positivity.* For $`\alpha\gt 0`$ the operator $`1+\alpha-P`$ is invertible on $`X`$ and on the constants, so it is invertible on $`\mathcal H`$. Let $`R_\alpha`$ be its inverse. $`R_\alpha\ge0`$ for $`\alpha\gt \alpha_0`$ by the Neumann series. The set of $`\alpha\gt 0`$ with $`R_\alpha\ge0`$ is closed in $`(0,\infty)`$, and if it contains $`\alpha`$ it contains all slightly smaller $`\alpha'`$, because $`R_{\alpha'}=\sum_{j\ge0}(\alpha-\alpha')^jR_\alpha^{j+1}`$. So $`R_\alpha\ge0`$ for all $`\alpha\gt 0`$. For $`\psi\in\mathcal H`$ write $`R_\alpha\psi=\Psi_\alpha+e_\alpha`$ with $`\Psi_\alpha`$ of mean zero and $`e_\alpha`$ constant. $`\Psi_\alpha`$ is bounded in $`\mathcal H`$ as $`\alpha\to0`$, and $`\alpha e_\alpha=\psi-(1+\alpha)\Psi_\alpha+P\Psi_\alpha`$ is bounded. So $`\alpha R_\alpha`$ stays bounded. With $`f`$ from above, $`(1+\alpha-P)f=\psi-L(\psi)+\alpha f`$ gives $`\alpha R_\alpha\psi=\alpha f+L(\psi)-\alpha(\alpha R_\alpha f)\to L(\psi)`$. Hence $`L\ge0`$. By the Riesz theorem $`L(\psi)=\int\psi Gd\mu_\beta`$ with $`e^{-\Theta}G\in L^2(\mu_\beta)`$, $`G\ge0`$, $`\int Gd\mu_\beta=1`$. $`\square`$

**Proposition 12.** For small $`h`$, all $`\gamma\ge1`$ and all bounded measurable $`\psi`$: $`|L(\psi)-\int\psi d\mu_\beta|\le C\|\psi\|_\infty h^2`$.

*Proof.* Let $`\|\psi\|_\infty\le1`$, and let $`f`$ be as in Lemma 11, $`\varphi=\psi-L(\psi)`$. Then $`|\varphi|\le2`$ and $`\varphi_c\le2\tau_h`$ by Lemma 7. Proposition 10 with $`\alpha=0`$ gives

```math
\|f\|\le CM,\qquad\sum_m\langle(I-O_m)f,f\rangle\le CM .
```

Integrate $`f-Pf=\psi-L(\psi)`$ against $`\mu_\beta`$ and use (2) and Lemma 3:

```math
L(\psi)-\int\psi d\mu_\beta=\int(Pf-f)d\mu_\beta=\int f(e^{\theta'}-1)d\mu_\beta=h^3\sum_m\langle f,w_m\rangle+O(h^4\|f\|).
```

The last term is at most $`Ch^4M\le Ch^2`$. For the main term, $`\mathbb E_mw_m=0`$ and $`|w_m|\le Cb_m^{1/2}(1+|v_m|^3)`$ by Lemma 2(b), so with Lemma 5(a) and $`t_m\ge\min(1,\kappa)b_m`$

```math
|\langle f,w_m\rangle|=|\langle f-\mathbb E_mf,w_m\rangle|\le C\|b_m^{1/2}(f-\mathbb E_mf)\|\le C\Big(\frac{\langle(I-O_m)f,f\rangle}{\min(1,\kappa)}\Big)^{1/2}\le C\Big(\frac M{\min(1,\kappa)}\Big)^{1/2}.
```

If $`\kappa=\gamma h\le1`$, then $`M=\gamma/h`$ and $`M/\kappa=h^{-2}`$. If $`\kappa\ge1`$, then $`M=h^{-2}`$. In both cases the main term is at most $`Ch^3\cdot h^{-1}=Ch^2`$. $`\square`$

## 7. Uniqueness for fixed parameters, and end of the proof of the Theorem

**Lemma 13.** For every $`\gamma\ge1`$ and every $`h\gt 0`$, $`P`$ has at most one invariant probability measure.

*Proof.* Let $`S(q)`$ be the span of the $`E_m`$ with $`b_m\gt 0`$. If the active pairs define the graph $`\Gamma(q)`$ on the particles, $`S(q)`$ is the set of $`x\in\mathcal P`$ whose sum over each connected component of $`\Gamma(q)`$ vanishes. By Section 3 the noise maps $`p`$ to $`p^*=Ap+\Sigma\xi`$ with $`Ap\in p+S(q)`$, $`\Sigma\Sigma^T=I-AA^T`$, and this matrix is positive definite on $`S(q)`$ by Lemma 4(b). So $`p^*`$ has a positive continuous density on $`p+S(q)`$.

*From any $`z`$ a connected configuration is reached with positive probability.* Let $`\mathcal C`$ be a component with $`m\ge2`$ particles. It exists by (1). Let $`k\notin\mathcal C`$. The next positions are $`q'_l=q_l+hp^*_l+\frac{h^2}2F_l(q)`$. Consider the choice $`p^*=p`$ outside $`\mathcal C`$. It fixes $`q'_k`$. The forces inside $`\mathcal C`$ add up to zero and there are no others on $`\mathcal C`$, so $`\sum_{\mathcal C}q'_l=\sum_{\mathcal C}(q_l+hp_l)=:s`$ is fixed mod $`L`$. The solutions $`x`$ of $`mx\equiv s`$ mod $`L`$ form a shifted grid of spacing $`L/m`$, so there is one with $`|x-q'_k|\le\frac{\sqrt3}2\frac Lm\le\frac{\sqrt3L}4\lt 0.8780`$. There is $`p^*\in p+S(q)`$ with $`q'_l\equiv x`$ for all $`l\in\mathcal C`$: take any real displacements with these end points, their sum differs from the required one by a vector of $`L\mathbb Z^3`$, which is added to one of them. For $`p^*`$ in a neighbourhood of this choice in $`p+S(q)`$, all particles of $`\mathcal C\cup\{k\}`$ are in one component of $`\Gamma(q')`$. So with positive probability this component grows by at least one particle, and after at most 23 steps $`\Gamma`$ is connected with positive probability.

*Density.* Let $`q_0`$ be connected. Then $`p_0^*`$ has a positive continuous density on $`\mathcal P`$, so $`q_1=q_0+hp_0^*+\frac{h^2}2F(q_0)`$ has a density bounded below on $`\{\max_l|q_{1,l}|\lt 1/4\}`$ with $`p_1`$ in a bounded set. There all pairs are active, so given $`(q_1,p_1)`$, $`p_1^*`$ has a density bounded below on $`\{|p|\lt 1\}`$. The state after the second step is $`V(q_1,p_1^*)`$. As $`V`$ is a volume preserving diffeomorphism, its law has a density bounded below on the open set $`\mathcal O=V(\{\max|q_l|\lt 1/4\}\times\{|p|\lt 1\})`$, which does not depend on $`z`$.

So $`\sum_j2^{-j}P^j(z,\cdot)\ge\epsilon(z)\,\mathrm{Leb}|_{\mathcal O}`$ with $`\epsilon(z)\gt 0`$ for every $`z`$, where $`\epsilon(z)`$ is the essential infimum on $`\mathcal O`$ of the density of the absolutely continuous part, a measurable function of $`z`$. Every invariant probability $`\nu`$ satisfies $`\nu\ge(\int\epsilon d\nu)\mathrm{Leb}|_{\mathcal O}`$. If there were two different invariant probabilities, the normalised positive and negative parts of their difference would be two mutually singular invariant probabilities, and both would dominate a positive multiple of $`\mathrm{Leb}|_{\mathcal O}`$. This is a contradiction. $`\square`$

**Proof of the Theorem.** By Lemma 11 $`\mu'=G\mu_\beta`$ is an invariant probability of $`P`$, by Lemma 13 it is the only one. Proposition 12 gives $`\|\mu'-\mu_\beta\|_{TV}\le Ch^2`$. By the bijection of Section 1 the ABOBA chain has exactly one invariant probability $`\mu`$, and Lemma 1 gives $`\|\mu-\mu_\beta\|_{TV}\le Ch^2`$. $`\square`$

It remains to prove Proposition 9.

## 8. Proof of Proposition 9

### 8.1 Reduction to drift and minorization

Let $`W(q,p)=1+|p|^2`$ and $`\mathsf A=\widetilde P^n`$.

**Lemma 14.** Suppose that for small $`h`$, with constants $`\lambda\lt 1`$, $`B`$, $`c`$ and for each $`R`$ a constant $`c_R\gt 0`$ and a fixed ball $`\mathcal B`$ around $`(0,0)`$,
(i) $`\mathsf AW\le\lambda W+B`$ and $`\mathsf A^*W\le\lambda W+B`$,
(ii) $`\mathsf A(z,dw)\ge c_R\mathbf 1_{\mathcal B}(w)\mu_\beta(dw)`$ for $`|p|\le R`$.
Then $`\|\mathsf A^*f\|^2\le(1-c)\|f\|^2`$ if $`\int fd\mu_\beta=0`$, and Proposition 9 follows.

*Proof.* Let $`Q=\mathsf A\mathsf A^*`$, a self-adjoint positive operator with a symmetric sub-Markov kernel, $`\|\mathsf A^*f\|^2=\langle f,Qf\rangle`$. By (i) and $`\mathsf A1\le1`$, $`QW\le\lambda^2W+2B`$. So with $`\lambda'=(1+\lambda^2)/2`$ there is $`R`$ with $`QW\le\lambda'W`$ outside $`K=\{|p|\le R\}`$, and $`QW\le CW`$ on $`K`$. By (ii) $`Q(z,dz')\ge c_R^2\mu_\beta(\mathcal B)\mu_\beta(dz')`$ for $`z,z'\in K`$. Also $`1-\widetilde P1=\mathcal N(1-a)`$, so by Lemma 3 $`\int(1-\mathsf A1)d\mu_\beta\le n\int(1-a)d\mu_\beta\le n\int|\theta|d\mu_\beta\le Ch^2`$. The same holds for $`\mathsf A^*`$ because $`\int\mathsf A^*1=\int\mathsf A1`$. So $`\int(1-Q1)d\mu_\beta=\int(1-\mathsf A1)+\int\mathsf A(1-\mathsf A^*1)\le Ch^2`$.
Let $`\int f=0`$ and $`\mathcal D=\langle f,(I-Q)f\rangle=\frac12\iint(f(z)-f(z'))^2Q(z,dz')\mu_\beta(dz)+\int f^2(1-Q1)d\mu_\beta`$. Let $`m`$ be the mean of $`f`$ over $`K`$ and $`\tilde f=f-m`$. Then $`\langle\tilde f,(I-Q)\tilde f\rangle\le2\mathcal D+Cm^2h^2`$. From $`|\tilde f(z)\tilde f(z')|\le\frac12(\tilde f(z)^2\frac{W(z')}{W(z)}+\tilde f(z')^2\frac{W(z)}{W(z')})`$ and symmetry, $`\langle\tilde f,Q\tilde f\rangle\le\int\tilde f^2\frac{QW}Wd\mu_\beta`$. So

```math
(1-\lambda')\int_{K^c}\tilde f^2d\mu_\beta\le2\mathcal D+Cm^2h^2+C\int_K\tilde f^2d\mu_\beta,
```

and $`\int_K\tilde f^2=\frac1{2\mu_\beta(K)}\iint_{K\times K}(f(z)-f(z'))^2d\mu_\beta d\mu_\beta\le C\mathcal D`$. Hence $`\|\tilde f\|^2\le C\mathcal D+Cm^2h^2`$. As $`\int f=0`$, $`m^2=(\int\tilde f)^2\le\|\tilde f\|^2`$ and $`\|f\|\le\|\tilde f\|`$. So $`\|f\|^2\le C\mathcal D`$ for small $`h`$, which is the claim. By Cauchy $`|\langle f,\mathsf A^*f\rangle|\le\sqrt{1-c}\,\|f\|^2`$. $`\square`$

We take $`T=3`$, $`n=\lceil3/h\rceil`$. For (i) we may drop the killing: on nonnegative functions $`\widetilde P\le\mathcal NV`$ and $`\widetilde P^*=(aV)^*\mathcal N\le V^{-1}\mathcal N`$, where $`V^{-1}f=f\circ V^{-1}`$. Since $`V^{-1}=\mathcal RV\mathcal R`$, $`\mathcal N`$ commutes with $`\mathcal R`$, and $`W\circ\mathcal R=W`$, we have $`\mathsf A^*W\le\mathcal R(V\mathcal N)^nW=\mathcal RV(\mathcal NV)^{n-1}\mathcal NW`$. Moreover $`\mathcal NW\le W+C`$ (see (13)) and $`W(Vz)\le(1+Ch)W(z)`$. So (i) follows for small $`h`$ from

**Lemma 15 (drift).** $`p_1`$ and $`\Lambda_0`$ can be chosen such that for small $`h`$ and all integers $`n'`$ with $`2\le n'h\le4`$: $`(\mathcal NV)^{n'}W\le\lambda W+B`$, with $`\lambda\lt 1`$.

### 8.2 The unkilled auxiliary process and its energy

Let $`(q_j,p_j)`$, $`j\ge0`$, be the chain with transition operator $`\mathcal NV`$. One step is a noise step and then $`V`$. In the noise step one of the 600 operators $`O_m^1`$ ("type O") and $`C_m`$ ("type C") is chosen, each with probability $`1/600`$. In a type C step a jump $`v_m\to v'`$ occurs with probability $`\int\kappa_m(v_m,v')dv'`$.

*Energy.* $`V`$ changes $`|p|`$ by at most $`Ch`$. A type O step replaces $`v`$ by $`\bar v=A_mv+\sqrt2(I-A_m^2)^{1/2}\xi`$ with $`I-A_m^2\le Ch`$, so $`|\bar v|^2-|v|^2\le2\sqrt2\,A_mv\cdot(I-A_m^2)^{1/2}\xi+Ch|\xi|^2`$. For the jumps, the expected gain is at most

```math
\int_{|v'|\gt |v|}\tfrac{|v'|^2-|v|^2}2\kappa_mdv'\le Cp_1\frac{\min(1,hb_m(\Lambda_0+|v|))}{\Lambda_0+|v|}\int_{|v|}^\infty(s^2-|v|^2)e^{-(s^2-|v|^2)/4}ds\le Ch,
```

because the last integral is bounded uniformly in $`v`$ (substitute $`x=s^2-|v|^2`$ when $`|v|\ge1`$). So

```math
E(|p_{j+1}|^2\,|\,\text{past})\le|p_j|^2+Ch(1+|p_j|),\quad(13)
```

and $`|p_j|^2\le|p_0|^2+(\text{martingale})+(\text{increasing part with mean increments}\le Ch(1+|p_j|))`$, where the martingale has conditional variance at most $`Ch(1+|p_j|^2)`$ per step. Here the martingale collects only the centred noise terms $`\sqrt2A_mv\cdot(I-A_m^2)^{1/2}\xi`$ of the type O steps. The increasing part collects the terms $`Ch|\xi|^2`$, the changes by $`V`$ and the gains of the jumps with $`|v'|\gt |v|`$. The losses of the jumps with $`|v'|\lt |v|`$, which have a large variance, are dropped, and this is allowed because (14) is an upper bound. By Doob's inequality, for $`jh\le4`$,

```math
X:=\sup_{j\le4/h}(|p_j|^2-|p_0|^2)_+\quad\text{satisfies}\quad E X\le C(1+|p_0|).\quad(14)
```

*What has to be shown.* Let $`\mathcal S=\{\exists j\le2/h:|p_j|^2\le(1-c_6)|p_0|^2\}`$. Suppose that

```math
P(\mathcal S)\ge c_7\gt 0\quad\text{for all starting points with }|p_0|\ge R_1.\quad(15)
```

On $`\mathcal S`$ apply (13) from the first such time on. On the complement use $`|p_{n'}|^2\le|p_0|^2+X`$. This gives $`E|p_{n'}|^2\le|p_0|^2-c_6P(\mathcal S)|p_0|^2+C(1+|p_0|)\le(1-c_6c_7)|p_0|^2+C(1+|p_0|)`$ for $`|p_0|\ge R_1`$, which proves Lemma 15. So we prove (15).

### 8.3 Climbing in relative speed

*Constants.* $`C_0=64L`$, $`K_1=300`$, $`p_1=(448\,C_0K_1)^{-1}`$, and then $`\Lambda_0`$ large, depending on these numbers. The constants $`c`$ in this subsection may depend on $`\Lambda_0`$ if this is indicated by $`c(\Lambda_0)`$.

*Lower bounds for jumps.* If $`|v|\ge\Lambda_0`$, the part $`|v'|\le|v|`$ of the jump kernel gives

```math
\int\kappa_m(v,v')dv'\ge p_1\min(1,hb_m|v|)\tfrac{4\pi}3\Big(\tfrac{|v|}{\Lambda_0+|v|}\Big)^3\ge\tfrac\pi6p_1\min(1,hb_m|v|).\quad(16)
```

Let $`\sigma=\max(|v|,\Lambda_0)`$. Given that a jump from $`v`$ occurs, the density of $`v'`$ is at least $`c(\Lambda_0)\sigma^{-3}`$ on $`\{|v'|\le\sigma\}`$. (17)
Indeed $`\kappa_m\ge p_1\min(1,hb_m(\Lambda_0+|v|))(2\sigma)^{-3}e^{-\Lambda_0^2/4}`$ there, and the total rate is bounded by Lemma 8(a).

Consider a jump of a pair $`(i,j)`$ at some noise step. Let $`p^-`$ be the momenta just before it, $`\sigma=\max(|v_{ij}^-|,\Lambda_0)`$, and $`R^-=\max_m|v_m^-|`$. Call $`\sigma`$ the level of the jump. We say that a *climb* occurs after this jump if the next jump of the process, by a pair $`m`$, happens within the next $`\mathsf m:=\lceil C_0/(h\sigma)\rceil`$ noise steps, $`|v_m|\gt K_1\sigma`$ just before it, and until then all single-particle momenta have stayed within $`\sigma/20`$ of their values just after the first jump.

**Lemma 16.** If $`R^-\gt 3K_1\sigma`$, the conditional probability of a climb, given the past before the jump and given that the jump of $`(i,j)`$ occurs, is at least $`c(\Lambda_0)\gt 0`$.

*Proof.* *Choice of the target.* Let $`\bar P=(p^-_i+p^-_j)/2`$. Some pair $`(k,k')`$ has $`|v^-_{kk'}|\gt 3K_1\sigma`$, so one of them, say $`k`$, has $`|p^-_k-\bar P|\gt \frac32K_1\sigma`$. As $`|p_i^--\bar P|\le\sigma/2`$, $`k\ne i,j`$. After the jump $`p_i=\bar P+v'/2`$, $`p_j=\bar P-v'/2`$, and all other momenta are unchanged. Let $`q`$ be the configuration at the jump and $`p^+`$ the momenta after it. The straight lines $`\hat q_l(s)=q_l+shp_l^+`$, $`s=1,\dots,\mathsf m`$, are the predicted positions. Let $`J=\{s:\mathsf m/2\le s\le\mathsf m\}`$. For $`s\in J`$ and $`v'`$ uniform in $`\{|v'|\le\sigma\}`$, $`\hat q_i(s)-\hat q_k(s)`$ is a constant plus a uniform vector in a ball of radius $`sh\sigma/2\ge C_0/4=16L`$. The probability that it is within $`1/4`$ of $`L\mathbb Z^3`$ is at least a number $`c_4\gt 0`$, uniformly in the constant and in the radius $`\ge16L`$. By Fubini, with $`v'`$ uniform, the fraction of $`s\in J`$ with $`|\hat q_i(s)-\hat q_k(s)|_{\mathbb T}\le1/4`$ has mean at least $`c_4`$, so it is at least $`c_4/2`$ with probability at least $`c_4/2`$. Let $`\mathcal U`$ be the set of these $`v'`$. By (17) $`v'\in\mathcal U`$ with probability at least $`c(\Lambda_0)c_4`$. Fix $`v'\in\mathcal U`$.

*The process without jumps.* Let $`P^\circ`$ be the law of the process from now on in which all jumps are suppressed, that is $`C_m`$ is replaced by $`I`$. Before noise step $`s`$ let $`\mathsf a_s`$ be the conditional probability in the true process that a jump occurs at step $`s`$ by a pair with $`|v_m|\gt K_1\sigma`$ (fast pair), and $`\mathsf b_s`$ the same for the other pairs (slow pairs). They are functions of the state. By Lemma 8(a) $`\mathsf a_s+\mathsf b_s\le\frac12\cdot27p_1\le\frac18`$. In the true process the weight of a path up to step $`s`$ without a jump, relative to $`P^\circ`$, is at least $`\prod_{l\lt s}(1-2\mathsf a_l-2\mathsf b_l)\ge\exp(-4\sum_{l\lt s}(\mathsf a_l+\mathsf b_l))`$, for the following reason. Only the type C steps, of total probability $`\frac12`$, lose mass. Under $`P^\circ`$ a type C step leaves $`q`$ and $`p`$ unchanged in the noise step, so its pair, which is uniform among the 300 pairs, is independent of the rest of the path. A type C step at step $`l`$ with pair $`m`$ has the no-jump weight $`1-\mathsf r_m`$, where $`\mathsf r_m`$ is the jump rate of $`m`$ at the current state. The average over the pair is $`1-\frac1{300}\sum_m\mathsf r_m=1-2(\mathsf a_l+\mathsf b_l)`$, because $`\mathsf a_l+\mathsf b_l=\frac1{600}\sum_m\mathsf r_m`$. A type O step has weight $`1`$, which is larger. The last inequality uses $`1-x\ge e^{-2x}`$ for $`0\le x\le\frac14`$. The slow pairs satisfy

```math
\sum_{s\le\mathsf m}\mathsf b_s\le\mathsf m\cdot\tfrac12\cdot27p_1\min(1,h(\Lambda_0+K_1\sigma))\le14p_1\mathsf m\min(1,2K_1h\sigma)\le56p_1C_0K_1=\tfrac18,\quad(18)
```

because either $`\mathsf m=1`$, or $`\mathsf m\le2C_0/(h\sigma)`$.
Let $`c_2\gt 0`$ be a constant, fixed below, with $`c_2\le\frac{\pi p_1}{3600}`$, and let $`s_*`$ be the first $`s`$ with $`\sum_{l\le s}\mathsf a_l\ge c_2`$. Let $`\mathcal G_s`$ be the event that before step $`s`$ every single-particle momentum is within $`\sigma/20`$ of $`p^+`$. The probability of a climb is at least $`E^\circ\big[\sum_{s\le\mathsf m}\mathbf 1_{\mathcal G_s}\mathsf a_s\prod_{l\lt s}(1-2\mathsf a_l-2\mathsf b_l)\big]`$, and since $`\sum_{l\lt s}\mathsf a_l\lt c_2`$ for $`s\le s_*`$ and $`\mathcal G_s`$ decreases in $`s`$, this is at least

```math
e^{-4(c_2+1/8)}\,c_2\,P^\circ(s_*\le\mathsf m\text{ and }\mathcal G_{s_*}).\quad(19)
```

It remains to bound this $`P^\circ`$ probability from below. Set $`\eta_3=1/(4K_1)`$.

*Case 1: $`h\sigma\ge\eta_3`$.* Then $`\mathsf m\le C_0/\eta_3+1`$, a constant. With $`P^\circ`$ probability at least $`2^{-\mathsf m}`$ all steps of the window are of type C. Then the momenta change only by the forces, by at most $`C\mathsf mh\le\sigma/20`$, and the positions differ from the predicted ones by at most $`C(\mathsf mh)^2\le1/16`$ for small $`h`$.

*Case 2: $`h\sigma\lt \eta_3`$.* Then $`\mathsf m\ge2`$ and $`\mathsf mh\le2C_0/\sigma\le2C_0/\Lambda_0`$. A type O step of pair $`m`$ changes the two momenta by at most $`\min(1,2hb_m)|v_m|`$ (deterministic part), plus a centred noise with variance at most $`Ch`$. Consider the steps $`s\lt s_*`$. For slow pairs $`|v_m|\le K_1\sigma`$, and the expected sum of the deterministic parts is at most $`C\mathsf mhK_1\sigma\le C C_0K_1`$. For a fast pair at a step $`s\lt s_*`$ we have $`hb_m|v_m|\le1`$, since otherwise $`\mathsf a_s\ge\frac1{600}\cdot\frac\pi6p_1\ge c_2`$ by (16). So by (16) $`2hb_m|v_m|\le\frac{C}{p_1}\int\kappa_m(v_m,v')dv'`$, and the expected sum of the deterministic parts is at most $`\frac C{p_1}\sum_{s\lt s_*}\mathsf a_s\le Cc_2/p_1\le C`$. Hence the expected total of all deterministic parts before $`s_*`$ is at most a number $`I_0`$ that depends on $`C_0,K_1`$ and not on $`\Lambda_0`$. By the inequalities of Markov and Doob, with $`P^\circ`$ probability at least $`\frac12`$ the momenta stay before step $`\min(s_*,\mathsf m+1)`$ within $`I_1=8I_0+C`$ of $`p^+`$. This includes the change by the forces, which is at most $`C\mathsf mh`$. For $`\Lambda_0\ge20I_1`$ this is at most $`\sigma/20`$, and the positions differ from the predicted ones by at most $`\mathsf mh(I_1+C\mathsf m h)\le1/16`$, for $`\Lambda_0`$ large and $`h`$ small.

In both cases let $`\mathcal G`$ be the event described. On $`\mathcal G`$ we have $`s_*\le\mathsf m`$. Suppose not. The pair $`\{i,k\}`$ has $`|v_{ik}|\ge\frac32K_1\sigma-\frac\sigma2-\frac\sigma{10}\gt K_1\sigma`$ during the window, so it is fast. For at least $`\frac{c_4}2|J|`$ of the $`s\in J`$ the distance of $`i`$ and $`k`$ is at most $`\frac14+\frac18\lt \frac12`$ and $`b\ge b(\frac12)\gt 0.7`$. So by (16)

```math
\sum_{s\le\mathsf m}\mathsf a_s\ge\max\Big(1,\frac{c_4}2|J|\Big)\frac{\pi p_1}{3600}\min(1,0.7hK_1\sigma).
```

If $`\mathsf m=1`$, then $`h\sigma\ge C_0`$ and the right side is at least $`\pi p_1/3600`$. If $`\mathsf m\ge2`$, then $`|J|\ge\mathsf m/2\ge C_0/(2h\sigma)`$ and $`h\sigma\lt C_0`$, and the right side is at least $`\frac{\pi p_1}{3600}\cdot\frac{c_4}{2}\min(\frac12,0.35\,C_0K_1)=\frac{\pi p_1c_4}{14400}`$. Choose $`c_2=\frac{\pi p_1c_4}{20000}`$. Then the sum exceeds $`c_2`$, a contradiction. So the probability in (19) is at least $`\min(\frac12,2^{-C_0/\eta_3-2})`$. $`\square`$

*At most 24 climbs in a row.* Consider jumps number $`0,1,2,\dots`$ with levels $`\sigma_0,\sigma_1,\dots`$, each jump $`l+1`$ being the end of a climb after jump $`l`$. Then $`\sigma_{l+1}\gt K_1\sigma_l`$. Let $`p^{(l)}`$ be the momenta just before jump $`l`$, and let $`\Gamma_l`$ be the graph on the 25 particles with an edge where $`|p^{(l)}_x-p^{(l)}_y|\le s_l:=K_1\sigma_l/100=3\sigma_l`$. From $`p^{(l)}`$ to $`p^{(l+1)}`$ each particle momentum changes by at most $`\sigma_l+\sigma_l/20`$ (for the pair of the jump, $`|v'-v|/2\le\sigma_l`$, since we use only jumps with $`|v'|\le\sigma_l`$), so an edge of $`\Gamma_l`$ has length at most $`3\sigma_l+2.1\sigma_l\le2s_l`$ in $`p^{(l+1)}`$. As $`2s_l\le s_{l+1}`$, $`\Gamma_l\subset\Gamma_{l+1}`$. The pair of jump $`l+1`$ is an edge of $`\Gamma_{l+1}`$, because $`\sigma_{l+1}\le s_{l+1}`$. If its two particles were in one component of $`\Gamma_l`$, a path of at most 24 edges would give $`\sigma_{l+1}\le48s_l=144\sigma_l\lt K_1\sigma_l`$, a contradiction. So $`\Gamma_{l+1}`$ has fewer components than $`\Gamma_l`$, and at most 24 climbs are possible.

*Proof of (15).* Let $`|p_0|\ge R_1`$, $`R_1`$ large. By (1), in every configuration a pair with $`b_m\gt 0.057`$ exists, and its total jump rate is at least $`c(\Lambda_0)h`$, by the part $`|v'|\le\max(|v_m|,\Lambda_0)`$ of the kernel. So a first jump occurs up to time $`1`$ (noise step $`\lceil1/h\rceil`$) with probability at least $`c(\Lambda_0)`$. After each jump there are two possibilities.
- $`R^-\gt 3K_1\sigma`$. By Lemma 16 a climb follows with probability at least $`c(\Lambda_0)`$. (In the proof only $`v'`$ with $`|v'|\le\sigma`$ were used.)
- $`R^-\le3K_1\sigma`$. Suppose $`\mathcal S`$ has not occurred so far. Then $`|p^-|^2\ge\frac12|p_0|^2`$. As $`\sum p_i=0`$, $`|p|^2=\frac1{25}\sum_m|v_m|^2\le12(\max_m|v_m|)^2`$, so $`R^-\ge|p_0|/5\gt 3K_1\Lambda_0`$ and $`\sigma=|v_{ij}^-|\ge R^-/(3K_1)`$. By (17), given the jump, $`|v'|\le\frac12|v_{ij}^-|`$ with probability at least $`c(\Lambda_0)`$. Then $`|p|^2`$ decreases by $`\frac12(|v|^2-|v'|^2)\ge\frac38|v|^2\ge2c_6|p^-|^2`$ with $`c_6=\frac1{576K_1^2}`$. Hence just after the jump $`|p|^2\le(1-2c_6)(|p_0|^2+X)`$, and after the next $`V`$ it is at most $`(1-c_6)|p_0|^2`$ if $`X\le\frac{c_6}2|p_0|^2`$ and $`R_1`$ is large.

At most 24 climbs are possible, so with probability at least $`c(\Lambda_0)^{26}`$ either $`\mathcal S`$ occurs or the second case with $`|v'|\le\frac12|v|`$ is reached. The time used is at most $`1+h+25(C_0/\Lambda_0+2h)\le2`$ for $`\Lambda_0`$ large and $`h`$ small. By (14) $`P(X\gt \frac{c_6}2|p_0|^2)\le C/|p_0|`$. So $`P(\mathcal S)\ge c(\Lambda_0)^{26}-C/R_1\gt 0`$ for $`R_1`$ large. This proves (15) and Lemma 15. $`\square`$

Now $`p_1`$ and $`\Lambda_0`$ are fixed.

### 8.4 Minorization

**Lemma 17.** For every $`R`$ there is $`c_R\gt 0`$ such that for small $`h`$ (depending on $`R`$) $`\widetilde P^n(z,dw)\ge c_R\mathbf 1_{\mathcal B}(w)dw`$ for all $`z`$ with $`|p|\le R`$, where $`\mathcal B=\{|(q,p)|\le\frac1{10}\}`$ is a ball around $`(0,0)`$.

In Lemma 14 only one value of $`R`$ is needed, so $`h_0`$ remains a constant. As $`\mu_\beta`$ has a bounded density, Lemma 17 gives (ii), and Proposition 9 is proved.

*Proof.* Let $`\tau\in(0,1/60)`$ be a number that will be small, depending on $`R`$. Constants $`C,c`$ below do not depend on $`\tau`$, $`R`$, $`h`$, $`C_R`$ may depend on $`R`$, and $`c(\tau),C(\tau)`$ may depend on $`\tau`$ and $`R`$. "For small $`\tau`$" may depend on $`R`$, and "for small $`h`$" may depend on $`\tau`$ and $`R`$. $`P^\circ`$, $`E^\circ`$ refer to the process in which jumps that are not prescribed are suppressed, so at all other noise steps $`C_m`$ is replaced by $`I`$.

*Waiting.* Let $`n_2`$ be the number of steps of the construction below, $`n_2h\le1`$. During the first $`n-n_2`$ steps ask for no jump. For the process without jumps $`E^\circ\sup_j|p_j|^2\le C(1+R^2)`$, so $`\sup|p_j|\le R'`$ with $`P^\circ`$ probability at least $`\frac12`$, for some $`R'=R'(R)`$. On this event the weight of having no jump is at least $`c(R)`$, by the bound $`27p_1h(\Lambda_0+2R')`$ for the rates, and the probability to survive the killing is at least $`\exp(-\sum|\theta|)\ge\exp(-C_Rh^3n)`$ by Lemma 2(b). So it suffices to treat $`z`$ with $`|p|\le R'`$ and the last $`n_2`$ steps. We write $`R`$ for $`R'`$.

*Blocks.* A block consists of 24 slots of $`\lceil\tau^2/(24h)\rceil`$ steps each, and a travel period of $`\lceil\tau/h\rceil`$ steps. The construction consists of the blocks $`0,1,\dots,25`$, with a travel period after each of the blocks $`0,\dots,24`$. So $`n_2`$ does not depend on $`z`$, and $`n_2h\le25\tau+26\tau^2+1000h\le1`$. In a block we use a group $`\mathcal C`$ of $`m\le25`$ particles that is connected through pairs with distance $`\le0.9`$, and a spanning tree of such pairs. Exactly one jump is prescribed in each of the first $`m-1`$ slots, at one of the steps of the slot. The pairs of the jumps are the tree edges in an order of successive removal of leaves. A jump of the edge $`(l,l')`$, $`l`$ the leaf, with $`v'=2\pi_l-(p_l+p_{l'})`$ gives the leaf the momentum $`\pi_l`$ and the particle $`l'`$ the momentum $`p_l+p_{l'}-\pi_l`$. After its jump a leaf takes no part in later jumps of the block. The last remaining particle is the root. It ends with the total momentum of the group minus the other momenta. Let $`J`$ be the total number of prescribed jumps. It is a fixed number.

*Weights.* Fix the steps $`s_1\lt \dots\lt s_J`$ of the prescribed jumps, with pairs $`m_1,\dots,m_J`$. In the blocks 0 to 23 these pairs and the target momenta may depend on the state at the start of the block. In the blocks 24 and 25 the tree is the fixed star in which all particles are joined to particle 25, which is the root, and the order of the jumps is $`l=1,\dots,24`$. So there the pairs do not depend on $`\alpha,\beta`$. Consider only paths with $`|p|\le C_6/\tau`$ at all steps ($`C_6`$ is a constant that is fixed at the end of the proof) and with the pairs of all prescribed jumps at distance $`\le0.95`$ when they jump. We expand $`\widetilde P^{n_2}=(\mathcal N aV)^{n_2}`$ and keep, at step $`s_k`$, only the jump part of $`\frac1{600}C_{m_k}`$, and at the other steps only the type O part and the no-jump part of type C.
- At step $`s_k`$ the density in $`v'`$ is $`\frac1{600}\kappa_{m_k}(v,v')`$. Here $`|v|,|v'|\le C(\tau)`$ and $`b_{m_k}\ge b(0.95)\gt 0`$, so by the definition of $`\kappa_m`$ it is at least $`c(\tau)h`$.
- At any other step a type C operator has the no-jump weight $`1-\int\kappa_m(v,v')dv'\ge1-27p_1h(\Lambda_0+2C_6/\tau)\ge e^{-C(\tau)h}`$ relative to $`P^\circ`$, by Lemma 8(a). The product over at most $`n_2`$ steps is at least $`e^{-C(\tau)}`$.
- The product of the factors $`a`$ is at least $`\exp(-\sum|\theta|)\ge\exp(-C(\tau)h^3n_2)\ge\frac12`$ for small $`h`$, by Lemma 2(b).
- The number of choices of $`(s_1,\dots,s_J)`$ is at least $`(\tau^2/(24h))^J`$.
- Given the past, $`dv'=8\,d\pi_l`$.

The powers $`h^J`$ and $`h^{-J}`$ cancel. The targets are as follows. In the blocks $`s\le23`$ the target of the leaf $`l`$ is $`\pi_l=d_l/\tau+\bar p+\zeta'_l`$ with $`|\zeta'_l|\le\frac1{25}`$, where $`d_l`$ and $`\bar p`$ are defined below from the state at the start of the block. In block 24 it is $`\alpha_l/\tau`$, and in block 25 it is $`\beta_l`$, for $`l`$ different from the root, with $`\alpha,\beta\in\mathcal P`$. The change of variables to $`(\zeta',\alpha,\beta)`$ has a Jacobian that is a constant, at least $`c`$. With $`\zeta=(\alpha,\beta)`$ and $`\mathcal Z=\{|\alpha|\le\frac18,|\beta|\le\frac18\}\subset\mathcal P\times\mathcal P\cong\mathbb R^{144}`$ we get for each Borel set $`\mathcal A`$

```math
\widetilde P^{n_2}(z,\mathcal A)\ge c(\tau)\inf_{s_1,\dots,s_J}\int d\zeta'\int_{\mathcal Z}d\zeta\,E^\circ\big[\mathbf 1_{\mathcal G}\mathbf 1_{\mathcal A}(\Psi(\zeta))\big],\quad(20)
```

where $`\Psi(\zeta)`$ is the final state and $`\mathcal G`$ is any event on which the paths for all $`\zeta\in\mathcal Z`$ satisfy the two conditions above. It remains to find such an event with $`P^\circ(\mathcal G)\ge\frac12`$ on which $`\Psi`$ is close to the identity.

*Blocks 0 to 23: gathering.* A type O step of pair $`m`$ changes $`p`$ by $`-h\mathsf d_m(q)p`$ plus a centred noise term $`\sqrt h\,\mathsf s_m(q)\xi`$, with $`|\mathsf d_m|,|\mathsf s_m|\le C`$. Let $`N_j`$ be the sum of the noise terms up to step $`j`$. By Doob's inequality $`E^\circ\sup_j|N_j|^2\le Cn_2h\le C\tau`$. Let $`\mathcal G_1`$ be the event that $`|N_j|\le\frac12`$ for all $`j`$ up to the end of the travel period after block 23. Then $`P^\circ(\mathcal G_1)\ge\frac34`$ for small $`\tau`$. The rest of this paragraph is deterministic on $`\mathcal G_1`$. As long as $`|p|\le C_4/\tau`$, the friction and the forces change $`p`$ in total by at most $`Cn_2h(C_4/\tau+1)\le C\,C_4`$. So

(D) between prescribed jumps, and over the whole construction for particles that take part in no jump, each momentum changes by at most $`C\,C_4+1`$.

Let $`\mathcal C_0`$ be an active pair at distance $`\lt 0.8603`$. For $`0\le s\le22`$ let $`\mathcal C_s`$ have $`m=s+2`$ members, let $`k_s\notin\mathcal C_s`$ be any other particle, and $`\mathcal C_{s+1}=\mathcal C_s\cup\{k_s\}`$. Particles outside $`\mathcal C_s`$ have taken part in no jump before the end of block $`s`$ and its travel period. By (D) their momenta are at most $`R+C\,C_4+1`$, so in the time $`26\tau`$ they move by at most $`C_R\tau`$. The total momentum of $`\mathcal C_s`$ is minus the sum of the outside momenta, so it is at most $`C_R`$ at all times. Consider the start of block $`s`$. Let $`\bar p`$ be the mean momentum of $`\mathcal C_s`$, $`|\bar p|\le C_R`$. As in Lemma 13 there is $`x_s`$ with $`mx_s\equiv\sum_{\mathcal C_s}q_l`$ and $`|x_s-q_{k_s}|\lt 0.8780`$. There are real vectors $`d_l`$, $`l\in\mathcal C_s`$, with $`q_l+d_l\equiv x_s`$, $`\sum d_l=0`$, $`|d_l|\le C`$: take the shortest ones and subtract their sum, a bounded vector of $`L\mathbb Z^3`$, from one of them. We choose $`k_s,x_s,d_l`$ by a fixed measurable rule. The leaf targets are at most $`C/\tau+C_R`$. Each jump replaces the momentum of $`l'`$ by $`p_l+p_{l'}-\pi_l`$, so after at most 24 jumps all momenta are at most $`C/\tau+C_R`$. We fix $`C_4`$ as twice the constant $`C`$ in this bound. Then for small $`\tau`$ all momenta stay below $`C_4/\tau`$, as assumed.

During the block the particles move by at most $`C_4\tau^2/\tau+C(\tau)h\le C\tau`$. So the pairs of the tree stay at distance $`\le0.95`$. At the end of the block each leaf has the momentum $`d_l/\tau+O(C_R)`$ by (D). The root has the total momentum minus the others, which is also $`d_l/\tau+O(C_R)`$ because $`\sum d_l=0`$. After the travel period the members of $`\mathcal C_s`$ are at $`q_l+d_l+O(C_R\tau)\equiv x_s+O(C_R\tau)`$, and $`k_s`$ is at its old place up to $`C_R\tau`$. For small $`\tau`$ all pairs of $`\mathcal C_{s+1}`$ that contain $`k_s`$, and all pairs in $`\mathcal C_s`$, have distance $`\le0.9`$. So $`\mathcal C_{s+1}`$ is connected in the required sense. In block 23 the group is $`\mathcal C_{23}`$, all 25 particles, and the target point is $`0`$, which is allowed since $`25\cdot0\equiv\sum q_l=0`$. So after the travel period that follows block 23

```math
|q_l|\le C_R\tau\ \text{ for all }l,\qquad|p|\le C_4/\tau.\quad(21)
```

*Blocks 24 and 25: equations.* We start at a state that satisfies (21), condition on the past and on $`\zeta'`$, and let $`\zeta`$ vary with the noise $`\xi`$ and the types of the steps fixed. Let $`n_3`$ be the number of steps, $`n_3h\le\tau+2\tau^2+Ch\le2\tau`$. The $`q_l`$ are now real vectors near $`0`$, and $`q\in\mathcal P`$. Put $`\tilde h=h/\tau`$, $`\pi=\tau p`$, $`Y=(q,\pi)`$. Then $`n_3\tilde h\le2`$ and $`|Y|\le C`$ at the start. $`V`$ reads $`q'=q+\tilde h\pi+\frac12\tilde h^2\tau^2F(q)`$, $`\pi'=\pi+\frac12\tilde h\tau^2(F(q)+F(q'))`$. On $`E_m`$, $`A_m=\exp(-hX_m)`$ with $`X_m=b_m(I+r_mr_m^T)`$, so a type O step of pair $`m`$ reads

```math
\pi'=\pi-\tilde h\tau\,\mathsf d_m(q)\pi+\tau\sqrt{\tilde h\tau}\,\mathsf s_m(q)\xi,\qquad\mathsf d_m=\tfrac{I-A_m}h,\quad\mathsf s_m=\Big(\tfrac{I-A_m^2}h\Big)^{1/2}.
```

All $`q`$-derivatives of $`\mathsf d_m`$ and $`\mathsf s_m`$ are bounded uniformly in $`h\le1`$. For $`\mathsf s_m`$ this holds because $`(I-e^{-2hX_m})/(hb_m)=2\int_0^1(I+r_mr_m^T)e^{-2uhX_m}du`$ is a smooth function of $`q`$, bounded from above and below by positive constants on $`E_m`$, so its square root is smooth, and $`\sqrt{b_m}`$ is smooth by property (b). A prescribed jump reads $`\pi_l'=e_l`$, $`\pi'_{l'}=\pi_l+\pi_{l'}-e_l`$, with $`e_l=\alpha_l`$ in block 24 and $`e_l=\tau\beta_l`$ in block 25.

Let $`\rho:\mathcal P\to\mathcal P`$ be smooth and bounded with bounded derivatives, $`\rho(\pi)=\pi`$ for $`|\pi|\le C_5`$. In the friction term replace $`\mathsf d_m(q)\pi`$ by $`\mathsf d_m(q)\rho(\pi)`$. Let $`Y`$ from now on be the path of the modified equations. It equals the original path as long as $`|\pi|\le C_5`$. Let $`Y^0`$ be the path with the same start, the same jumps and the same $`\zeta`$, but with $`F=0`$ and without type O steps. Let $`S(q,\pi)=(q+\tilde h\pi,\pi)`$ and let $`J_j`$ be the linear part of the jump at step $`j`$, $`J_j=I`$ if there is none. The terms with $`e_l`$ are the same for $`Y`$ and $`Y^0`$. So $`\mathcal E=Y-Y^0`$ satisfies $`\mathcal E_0=0`$ and

```math
\mathcal E_{j+1}=SJ_j\mathcal E_j+\delta_j,\qquad\delta_j=\tilde h\tau\,\mathsf a_j(Y_j,\zeta)+\tau\sqrt{\tilde h\tau}\,S\sigma_j(Y_j)\xi_j+\tilde h\tau^2\mathsf b_j(Y_j,\zeta,\tilde\xi_j).\quad(22)
```

Here $`\mathsf a_j`$ is the friction term followed by $`S`$, $`\sigma_j`$ is the coefficient $`\mathsf s_m`$ or $`0`$, and $`\mathsf b_j`$ is the force term of $`V`$, a function of the state after the noise step, which is $`J_jY_j`$ plus the terms with $`e_l`$, $`\tilde h\tau\mathsf d_m\rho`$ and $`\tilde\xi_j=\tau\sqrt{\tilde h\tau}\,\sigma_j(Y_j)\xi_j`$. The functions $`\mathsf a_j,\sigma_j`$ are bounded with bounded derivatives of every order in $`(Y,\zeta)`$. The derivatives of $`\mathsf b_j`$ in $`(Y,\zeta)`$ are bounded by powers of $`1+|\xi_j|`$, and $`\xi_j`$ is a standard Gaussian vector independent of $`Y_j`$ and of all its $`\zeta`$-derivatives.

*Moment bound.* We claim that for $`|k|\le80`$ and every $`\mathsf p\ge2`$

```math
\sup_{\zeta\in\mathcal Z}E^\circ\sup_{j\le n_3}|\partial^k_\zeta\mathcal E_j|^{\mathsf p}\le C_{\mathsf p}\tau^{\mathsf p},\quad(23)
```

uniformly in $`h`$, in the steps of the jumps, in $`\zeta'`$ and in the starting state (21).

First, propagation. Between two consecutive jumps the powers of $`S`$ are $`S^i(q,\pi)=(q+i\tilde h\pi,\pi)`$ with $`i\tilde h\le2`$. If $`j_0`$ is the step after a jump and $`D_j=\sum_{j_0\le i\lt j}\partial^k\delta_i`$, then the $`\pi`$-part of $`\partial^k\mathcal E_j`$ is that of $`\partial^k\mathcal E_{j_0}+D_j`$, and the $`q`$-part is that of $`\partial^k\mathcal E_{j_0}+D_j`$ plus $`\tilde h`$ times the sum of the previous $`\pi`$-parts. So $`|\partial^k\mathcal E_j|\le3(|\partial^k\mathcal E_{j_0}|+\sup_{i\le j}|D_i|)`$ in this interval. A jump multiplies by at most $`\|SJ_j\|\le C`$. There are 48 jumps in the two blocks, hence

```math
\sup_{i\le j}|\partial^k\mathcal E_i|\le C\sup_{i\le j}\Big|\sum_{i'\lt i}\partial^k\delta_{i'}\Big|.
```

Second, the sums. $`Y^0`$ is an affine function of $`\zeta`$ with coefficients at most $`C`$. So $`|Y^0|\le C`$, $`|\partial_\zeta Y^0|\le C`$, and higher derivatives vanish. We use induction on $`|k|`$. By the chain rule, $`\partial^k`$ of $`\mathsf a_j(Y_j,\zeta)`$ or $`\sigma_j(Y_j)`$ is a bounded coefficient times $`\partial^kY_j`$ (absent for $`k=0`$) plus a bounded polynomial in the derivatives $`\partial^{k'}Y_j`$ with $`|k'|\lt |k|`$, $`k'\ne0`$. For $`\mathsf b_j`$ the same holds with coefficients that are bounded by powers of $`1+|\xi_j|`$. By the induction hypothesis and Hölder's inequality the polynomials have all moments bounded by constants. Let $`\Phi_j=E^\circ\sup_{i\le j}|\partial^k\mathcal E_i|^{\mathsf p}`$. It is finite, because $`n_3`$ is finite. As $`\xi_j`$ is independent of $`\partial^kY_j`$, the terms $`\partial^k\mathsf a_j,\partial^k\sigma_j,\partial^k\mathsf b_j`$ have $`\mathsf p`$-th moments at most $`C(1+\Phi_j)`$.
- Friction and forces: by Hölder's inequality $`E^\circ\sup_{i\le j}|\sum_{i'\lt i}\tilde h\tau\,\partial^k\mathsf a_{i'}|^{\mathsf p}\le(\tilde h\tau)^{\mathsf p}j^{\mathsf p-1}\sum_{i\lt j}C(1+\Phi_i)\le C\tau^{\mathsf p}\,\tilde h\sum_{i\lt j}(1+\Phi_i)`$, because $`j\tilde h\le2`$. The terms with $`\mathsf b`$ have the extra factor $`\tau^{\mathsf p}`$.
- Noise: the sums $`\sum\tau\sqrt{\tilde h\tau}\,S\partial^k\sigma_{i}\xi_{i}`$ are martingales. By the Burkholder inequality and Hölder's inequality the $`\mathsf p`$-th moment of the supremum is at most $`C\tau^{\mathsf p}(\tilde h\tau)^{\mathsf p/2}j^{\mathsf p/2-1}\sum_{i\lt j}C(1+\Phi_i)\le C\tau^{3\mathsf p/2}\,\tilde h\sum_{i\lt j}(1+\Phi_i)`$.

Together $`\Phi_j\le C\tau^{\mathsf p}\tilde h\sum_{i\lt j}(1+\Phi_i)`$, and the discrete Gronwall inequality with $`n_3\tilde h\le2`$ gives $`\Phi_{n_3}\le C\tau^{\mathsf p}`$. This proves (23).

*The final momentum.* In block 25 we need $`p=\pi/\tau`$ and not only $`\pi`$. Let $`l`$ be a leaf with its jump at step $`j_l`$ of block 25. Just after the jump $`p_l=\beta_l`$ exactly, and $`l`$ takes part in no later jump. So the final momentum is $`\beta_l+\sum_{i\gt j_l}(\delta_i)^\pi_l/\tau`$, where $`(\cdot)^\pi_l`$ is the $`\pi`$-component of particle $`l`$ (up to the rest of step $`j_l`$, which is of the same form). The number of these steps is at most $`\tau^2/h+24`$, so for small $`h`$ it is at most $`2\tau/\tilde h`$. By (23) the $`\partial^k\mathsf a_i,\partial^k\sigma_i,\partial^k\mathsf b_i`$ have bounded moments. The estimates above, divided by $`\tau`$ and with $`j\le2\tau/\tilde h`$, give for the $`\mathsf p`$-th moments of the three sums at most

```math
C(\tilde h\cdot\tau/\tilde h)^{\mathsf p}+C(\tilde h\tau\cdot\tau/\tilde h)^{\mathsf p/2}+C(\tilde h\tau\cdot\tau/\tilde h)^{\mathsf p}\le C\tau^{\mathsf p}.
```

So $`E^\circ|\partial^k_\zeta(p_l-\beta_l)|^{\mathsf p}\le C\tau^{\mathsf p}`$ at the final time for every leaf, and the same for the root, because $`\sum p_l=\sum\beta_l=0`$. (24)

*The free path.* $`Y^0`$ at the final time has $`q^0=\alpha+O(\tau)`$ in $`C^1(\mathcal Z)`$, with constants that depend on $`R`$. Indeed, by (21) the start is $`q=O(C_R\tau)`$. During block 24 the momenta $`\pi^0`$ are bounded with bounded $`\zeta`$-derivatives, and the scaled duration is at most $`\tau+Ch/\tau`$. After the last jump of the block $`\pi^0_l=\alpha_l`$ for all $`l`$, also for the root because $`\sum\pi^0_l=0`$. The scaled duration of the travel period lies in $`[1,1+\tilde h]`$. In block 25 again $`\pi^0`$ is bounded and the scaled duration is at most $`\tau+Ch/\tau`$.

*End of the proof.* The Sobolev embedding $`H^{80}(\mathcal Z)\subset C^1(\mathcal Z)`$ holds because $`80\gt \frac{144}2+1`$. With (23), (24) for $`\mathsf p=2`$ and the free path we get

```math
E^\circ\sup_{j\le n_3}\|Y_j-Y_j^0\|^2_{C^1(\mathcal Z)}\le C\tau^2,\qquad E^\circ\|\Psi-\mathrm{id}\|^2_{C^1(\mathcal Z)}\le C_R\tau^2 .
```

$`|Y^0|`$ is bounded on $`\mathcal Z`$ by a constant that depends only on $`C_4`$. This was used for $`|Y^0|\le C`$ above. We take $`C_5`$ equal to this constant plus 1, and $`C_6=\max(C_4,C_5)`$. By Chebyshev's inequality, for small $`\tau`$ there is an event $`\mathcal G_2`$ of conditional probability at least $`\frac34`$ on which $`\sup_j\|Y_j-Y_j^0\|_{C^1(\mathcal Z)}\le\frac1{100}`$ and $`\|\Psi-\mathrm{id}\|_{C^1(\mathcal Z)}\le\frac1{100}`$. On it $`|\pi|\le C_5`$ for all $`\zeta\in\mathcal Z`$, so $`Y`$ is the path of the original equations. Also $`|p|\le C_6/\tau`$. In block 24 all $`|q_l|\le\frac1{100}+C_R\tau`$, and in block 25 all $`|q_l|\le\frac18+\frac1{50}+C_R\tau`$, so all pairs are at distance $`\le0.9`$ in both blocks. So $`\mathcal G=\mathcal G_1\cap\mathcal G_2`$ has the required properties, and $`P^\circ(\mathcal G)\ge\frac34\cdot\frac34\gt \frac12`$.

On $`\mathcal G`$ the map $`\Psi`$ is defined on the convex set $`\mathcal Z`$ and $`\Psi-\mathrm{id}`$ has Lipschitz constant at most $`\frac1{100}`$. So $`\Psi`$ is injective and $`|\det D\Psi|\le2^{144}`$. For $`|y|\le\frac1{10}`$ the map $`x\mapsto x-\Psi(x)+y`$ sends $`\mathcal Z`$ to the ball of radius $`\frac1{10}+\frac1{100}\lt \frac18`$, which is a subset of $`\mathcal Z`$, and is a contraction, so $`y\in\Psi(\mathcal Z)`$. Hence $`\int_{\mathcal Z}\mathbf 1_{\mathcal A}(\Psi(\zeta))d\zeta\ge2^{-144}|\mathcal A\cap\{|y|\le\frac1{10}\}|`$. With (20) this gives $`\widetilde P^{n_2}(z,\mathcal A)\ge c_R|\mathcal A\cap\{|(q,p)|\le\frac1{10}\}|`$, where $`\tau`$ is now fixed as a function of $`R`$, and with the waiting period the lemma follows. $`\square`$

## 9. Remarks

1. What was used of the data: the friction and the potential have the same smooth cutoff function $`b`$ (Lemma 2(b),(c)), every configuration has an active pair with $`b_m`$ bounded below, $`L/2\gt 1`$, and $`\frac{\sqrt3}4L\lt 1`$ for the gathering of particles.
2. The proof covers every order of the pair sweep. Only the products of the $`O_m`$ enter, through Lemma 4.
3. The constants $`h_*`$ and $`C`$ are not computed. The bounds of Section 8 are far from optimal, and the proof gives no practical step size.
4. Rates of convergence to equilibrium are not claimed. Proposition 10 bounds the inverse of $`I-P`$ on mean zero functions by $`CM`$, $`M=\min(h^{-2},\gamma/h)`$, in the stated norms.
