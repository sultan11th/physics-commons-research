# A second controller-field contact strictly helps: full proof

## 1. Setting and result

**Convention for $`k`$.** The problem writes the contacts as $`\sqrt k`$ times the operators, and so does this text. The source arXiv:1606.06507 has the dissipator $`-k\mathcal K(A)=2k\,\mathcal D[A]`$, which means contacts $`\sqrt{2k}`$. So the $`k`$ of the source is half the $`k`$ used here. This only rescales $`k`$.

**The open question in the source** (Section VI.2): "The fact that (a) and (b) given the same performance suggests that the addition of the interaction given by $`M`$ in (b) may not provide any additional power for the control process, at least when the dynamics of the auxiliary is unconstrained. This too may be a question worth pursuing in future work."

**Units and notation.** $`R=\gamma(2n_T+1)`$, $`p=n_T/(2n_T+1)`$, $`\zeta=1/(2n_T+1)`$, so $`0\lt \zeta\lt 1`$ and $`1-\zeta=2p`$. Time is measured in units of $`1/R`$, so $`R=1`$ and the coupling is $`\varepsilon=k/R`$. The bath jumps are $`\sqrt{(1+\zeta)/2}\,\sigma_-`$ and $`\sqrt{(1-\zeta)/2}\,\sigma_+`$. The excited state is $`\sigma_z=+1`$. For a vector $`v\in\mathbb R^3`$ write $`v\cdot\sigma=\sum v_j\sigma_j`$. The subscript $`\perp`$ means the $`x,y`$ part. $`\|\cdot\|`$ is the operator norm, $`\|\cdot\|_1`$ the trace norm.

**Circuit (a).** The field meets S, C, S. After the phases are moved so that the last contact has phase 0, the contacts are

```math
L_1=\sqrt\varepsilon\,e^{i\Theta}A,\qquad L_2=\sqrt\varepsilon\,(C'+iC_q),\qquad L_3=\sqrt\varepsilon\,B .
```

(The factor $`e^{-i\varphi}`$ in the first auxiliary contact cancels the phase $`\varphi`$ between it and the second target contact. $`\Theta`$ is the total phase between the two target contacts.) The cascade rule gives the total jump $`L=L_1+L_2+L_3`$ and the Hamiltonian $`\frac1{2i}\sum_{j\gt i}(L_j^\dagger L_i-L_i^\dagger L_j)`$. C also has a Hamiltonian $`H_C`$ and Lindblad operators $`N_1,\dots,N_r`$, all arbitrary.

**Circuit (b).** There is a fourth contact $`L_4=M`$ on C, arbitrary.

**What is allowed.** $`A,B,C_q`$ are Hermitian with spread at most 2. $`C'`$ is Hermitian and unconstrained.

- *Basic auxiliaries.* C has any finite dimension. All operators and $`\Theta`$ may depend piecewise continuously on time. No norm of $`C',H_C,N_i`$ enters any bound. S may also have any Hamiltonian $`H_S(t)`$. The problem gives none, and the lower bound holds with or without one.
- *Limits.* An infinite-dimensional auxiliary is allowed if on every interval $`[0,T]`$ the reduced state of S is the limit of reduced states of S for basic auxiliaries with the same $`\varepsilon,\zeta`$. This includes every separable auxiliary with bounded piecewise norm-continuous coefficients and finitely many Lindblad operators (Lemma 8 in Section 9). For unbounded coefficients this approximation property is the hypothesis.

$`P_a`$ is the infimum of the excited population over all stationary states of all allowed circuits (a). $`P_b`$ is the same for circuit (b). $`P_b\le P_a`$ is trivial ($`M=0`$).

**Theorem 1 (every circuit without M).** Let $`0\lt \varepsilon\le4\cdot10^{-6}`$. For every allowed circuit (a) and every initial state, the excited population $`P(t)`$ of S satisfies

```math
\liminf_{T\to\infty}\frac1T\int_0^TP\,dt\ \ge\ p-4p\,\varepsilon-8\sqrt{2/\pi}\ p\,\varepsilon^{3/2}-\varepsilon^2\Big(516\ln\tfrac1\varepsilon+49(2n_T+1)+142\Big).
```

In particular $`P_a`$ is at least the right side.

**Theorem 2 (one qubit with M).** Let $`0\lt \varepsilon\le10^{-4}`$. Take $`A=\sigma_x`$, $`B=\sigma_y`$, $`\Theta=\pi/2`$, C a qubit with $`C'=0`$, $`C_q=\sigma_y`$, $`H_C=0`$, no Lindblad operator, and $`M=\sigma_-`$ (this is $`\sqrt R\,\sigma_-`$ in the original units). Then the stationary excited population is unique and is at most $`p-4p\,\varepsilon-8p\,\varepsilon^{3/2}+12\,\varepsilon^2`$.

**Corollary (the answer is yes).** For every $`\gamma\gt 0`$ and $`n_T\gt 0`$ there is $`k_0\gt 0`$ such that $`P_b\lt P_a`$ for all $`0\lt k\lt k_0`$. It is enough that $`\varepsilon=k/R\le4\cdot10^{-6}`$ and

```math
\sqrt\varepsilon\,\Big(516\ln\tfrac1\varepsilon+49(2n_T+1)+154\Big)\lt 8\Big(1-\sqrt{2/\pi}\Big)p. \tag{1}
```

For $`n_T=1`$ this holds for all $`k/R\le10^{-9}`$.

*Proof of the Corollary.* Subtract the two theorems. The difference is at least $`8(1-\sqrt{2/\pi})p\varepsilon^{3/2}-\varepsilon^2(516\ln(1/\varepsilon)+49(2n_T+1)+154)`$, which is positive by (1). The left side of (1) tends to 0 as $`\varepsilon\to0`$. It is increasing for $`\varepsilon\lt e^{-2}`$, because $`\frac{d}{d\varepsilon}\sqrt\varepsilon\ln\frac1\varepsilon=\varepsilon^{-1/2}(\frac12\ln\frac1\varepsilon-1)\gt 0`$ there. So (1) at one $`\varepsilon`$ gives (1) at all smaller ones. The case $`n_T=1`$, $`\varepsilon=10^{-9}`$ is checked with rational bounds in the program. $`\square`$

**Idea.** B couples S to one quadrature $`Y`$ of the field. $`C'`$ couples C to the same quadrature. So, up to higher order, C learns only a classical record of $`Y`$. The useful correlation is then at most $`E|x|=\sqrt{2/\pi}\,(E x^2)^{1/2}`$ for a Gaussian $`x`$. With M, a qubit absorbs the emitted photon mode coherently after B has used the field, and reaches $`(Ex^2)^{1/2}`$.

## 2. Reduction to traceless operators, and the equation of S

**Trace parts.** Let $`L_j\to L_j+c_j`$ with numbers $`c_j`$, and $`c=\sum c_j`$. From the definition, $`\mathcal D[L+c]\rho=\mathcal D[L]\rho-i[\tfrac i2(c^*L-cL^\dagger),\rho]`$. The cascade Hamiltonian changes by terms $`c_j^*L_i`$, $`c_iL_j^\dagger`$ and their adjoints, and a constant. All these are linear in one contact. So trace parts of $`A,B,C_q`$ only add a Hamiltonian $`G_S+G_C`$, with $`G_S`$ on S and $`G_C`$ on C. We absorb $`G_C`$ in $`H_C`$ and $`G_S`$ in $`H_S`$. From now on

```math
A=a\cdot\sigma,\quad B=b\cdot\sigma,\quad |a|,|b|\le1,\qquad \|C_q\|\le1,\qquad H_S=h(t)\cdot\sigma\ \text{ with arbitrary real } h(t).
```

(For $`C_q`$ with spread at most 2, subtract the midpoint of its spectrum.)

**Lemma 1.** Let $`s=\langle\sigma\rangle`$ and $`q_j=\langle\sigma_jC_q\rangle`$. Then

```math
\dot s=-\tfrac12s_\perp-(s_z+\zeta)e_z+2h\times s+F,
```

```math
F=2\varepsilon\big[a(a\cdot s)-|a|^2s+b(b\cdot s)-|b|^2s\big]+4\varepsilon\cos\Theta\,[a(b\cdot s)-(a\cdot b)s]-4\varepsilon\sin\Theta\ a\times b+4\varepsilon\,b\times q .
```

*Proof.* Let $`X`$ act on S. In the Heisenberg equation the terms with $`L_2`$ are as follows. The dissipator of $`L`$ gives $`\frac12L_2[(L_1+L_3)^\dagger,X]-\frac12L_2^\dagger[L_1+L_3,X]`$. The cascade Hamiltonian gives $`\frac12L_2^\dagger[L_1,X]-\frac12L_2[L_1^\dagger,X]+\frac12L_2[L_3^\dagger,X]-\frac12L_2^\dagger[L_3,X]`$. The sum is $`L_2[L_3^\dagger,X]-L_2^\dagger[L_3,X]=2i\varepsilon C_q[B,X]`$, since $`L_3=\sqrt\varepsilon B`$ is Hermitian. This is the action of the Hamiltonian $`2\varepsilon BC_q`$. It gives $`4\varepsilon\,b\times q`$. The operator $`C'`$ has dropped out.

The rest is the dissipator of $`u\cdot\sigma`$ with $`u=\sqrt\varepsilon(e^{i\Theta}a+b)`$ and the Hamiltonian $`\frac{\varepsilon}{2i}(e^{i\Theta}BA-e^{-i\Theta}AB)=\varepsilon\cos\Theta\,(b\times a)\cdot\sigma+`$ const. For a complex vector $`u`$ the dissipator gives $`\dot s=-2|u|^2s+2\,\mathrm{Re}\,[u^*(u\cdot s)]+2i\,u\times u^*`$. Here $`2i\,u\times u^*=-4\varepsilon\sin\Theta\,a\times b`$. The Hamiltonian gives $`2\varepsilon\cos\Theta(b\times a)\times s=2\varepsilon\cos\Theta[a(b\cdot s)-b(a\cdot s)]`$. Adding gives $`F`$. The bath terms are standard. $`\square`$

**Sizes.** $`|q|\le1`$, because $`|n\cdot q|=|\langle(n\cdot\sigma)C_q\rangle|\le1`$ for each unit vector $`n`$. Also $`|a(a\cdot s)-|a|^2s|\le|s|`$ and $`|a(b\cdot s)-(a\cdot b)s|=|b\times(s\times a)|\le|s|`$. Hence

```math
|F|\le4\varepsilon(1+|\cos\Theta|+|\sin\Theta|+1)\le4(2+\sqrt2)\varepsilon\le14\varepsilon .\tag{2}
```

The part of $`F`$ that is linear in $`s`$ has norm at most $`8\varepsilon|s|`$.

## 3. An energy identity that removes the drive

Put $`\delta=s+\zeta e_z`$ and $`y=\delta_z=s_z+\zeta`$. So $`P=\frac12(1+s_z)=p+y/2`$. Since $`s\cdot(h\times s)=0`$,

```math
\tfrac{d}{dt}\tfrac12|s|^2=-\tfrac12|\delta_\perp|^2-y^2+\zeta y+s\cdot F .
```

Let $`\mathcal A_T[f]=\frac1T\int_0^Tf\,dt`$. Use $`s\cdot F=-\zeta F_z+\delta\cdot F`$, $`|s|\le1`$ and $`\frac12|\delta_\perp|^2+y^2\ge\frac12|\delta|^2`$. With $`D=(\mathcal A_T|\delta|^2)^{1/2}`$, (2) gives

```math
\zeta\mathcal A_T[y]\ \ge\ \zeta\mathcal A_T[F_z]+\tfrac12D^2-14\varepsilon D-\tfrac1{2T}.\tag{3}
```

No bound on $`h`$ was used.

Next replace $`s`$ by $`-\zeta e_z`$ in the linear part of $`F_z`$. The cost is at most $`8\varepsilon|\delta|`$. Let

```math
Q=\tfrac\zeta2(|a_\perp|^2+|b_\perp|^2)+\zeta\cos\Theta\ a_\perp\!\cdot b_\perp-\sin\Theta\,(a\times b)_z+1-\zeta .
```

Then

```math
F_z\ge-4\varepsilon(1-\zeta)+4\varepsilon Q-4\varepsilon|b_\perp||q_m|-8\varepsilon|\delta|,\tag{4}
```

where $`m(t)`$ is a horizontal unit vector orthogonal to $`b_\perp(t)`$ and $`q_m=m\cdot q`$.

**Lemma 2.** $`Q\ge0`$.

*Proof.* Let $`\alpha=|a_\perp|`$, $`\beta=|b_\perp|`$. Then
$`Q=\frac\zeta2(\alpha-\beta)^2+(1-\zeta)(1-\alpha\beta)+[\alpha\beta+\zeta\cos\Theta\,a_\perp\!\cdot b_\perp-\sin\Theta(a\times b)_z]`$. By Cauchy-Schwarz and $`(a_\perp\!\cdot b_\perp)^2+(a\times b)_z^2=\alpha^2\beta^2`$, the last two terms are at most $`(\zeta^2\cos^2\Theta+\sin^2\Theta)^{1/2}\alpha\beta\le\alpha\beta`$ in size. $`\square`$

It remains to bound $`q_m`$ to order $`\sqrt\varepsilon`$ with error $`O(\varepsilon\ln\frac1\varepsilon)`$.

## 4. Stochastic form, and exact removal of $`C'`$

Write $`L=\sqrt\varepsilon C'+\ell`$ with $`\ell=\sqrt\varepsilon(e^{i\Theta}A+B+iC_q)`$, so $`\|\ell\|\le3\sqrt\varepsilon`$.

Let $`Y,W_1,W_2,\dots`$ be independent real Wiener processes. Let $`J_1,J_2`$ be the bath jumps. Let the vector $`\psi`$ solve the linear equation

```math
d\psi=\Big[-iH_{tot}-\tfrac12L^\dagger L-\tfrac12\sum J_i^\dagger J_i-\tfrac12\sum N_i^\dagger N_i\Big]\psi\,dt+\sum J_i\psi\,dW_i+\sum N_i\psi\,dW_i'-iL\psi\,dY .
```

By Itô's rule $`\rho=E|\psi\rangle\langle\psi|`$ solves the master equation of circuit (a), and $`E\|\psi\|^2`$ is conserved. (The $`N_i`$ use their own Wiener processes $`W_i'`$.) At a starting time $`r_0`$ we take $`\psi_{r_0}`$ random, independent of the later noise, with $`E|\psi\rangle\langle\psi|=\rho_{r_0}`$.

**Lemma 3.** Let $`u`$ solve $`du=(-\frac\varepsilon2C'^2dt-i\sqrt\varepsilon C'dY)u`$, $`u_{r_0}=1`$. Then $`u`$ is unitary, acts on C, and depends only on the path of $`Y`$. Put $`\psi=u\varphi`$ and $`\hat Z=u^\dagger Zu`$. Then

```math
d\varphi=\mathcal G\varphi+\big[-i\hat K-\tfrac12\hat\ell^\dagger\hat\ell\big]\varphi\,dt-i\hat\ell\varphi\,dY,
```

```math
\mathcal G\varphi=\Big[-iH_S-i\hat H_C'-\tfrac12\sum J_i^\dagger J_i-\tfrac12\sum\hat N_i^\dagger\hat N_i\Big]\varphi\,dt+\sum J_i\varphi\,dW_i+\sum\hat N_i\varphi\,dW_i',
```

with $`H_C'=H_C-\frac\varepsilon2(C'C_q+C_qC')`$ and $`K=\varepsilon[-\cos\Theta\,AC_q+\cos\Theta\,(b\times a)\cdot\sigma+BC_q]`$, up to a real constant in the Hamiltonian. So $`\|K\|\le3\varepsilon`$.

*Proof.* Itô's rule gives $`d(u^\dagger u)=u^\dagger(-\varepsilon C'^2+\varepsilon C'^2)u\,dt=0`$, so $`u`$ is unitary (finite dimension). Compute $`d(u\varphi)=du\,\varphi+u\,d\varphi+du\,d\varphi`$. The $`dY`$ terms agree with those of $`\psi`$. The drift agrees if

```math
-iH_{tot}-\tfrac12L^\dagger L=-\tfrac\varepsilon2C'^2-\sqrt\varepsilon C'\ell-i(H_S+H_C'+K)-\tfrac12\ell^\dagger\ell .
```

Here $`-\frac12L^\dagger L=-\frac\varepsilon2C'^2-\frac12\ell^\dagger\ell-\frac{\sqrt\varepsilon}2(C'\ell+\ell^\dagger C')`$. So the condition is $`-iH_{tot}+\frac{\sqrt\varepsilon}2(C'\ell-\ell^\dagger C')=-i(H_S+H_C'+K)`$. Now
$`\frac{\sqrt\varepsilon}2(C'\ell-\ell^\dagger C')=i\varepsilon\sin\Theta\,AC'+\frac{i\varepsilon}2(C'C_q+C_qC')`$. The cascade Hamiltonian is $`\varepsilon\sin\Theta\,AC'+K`$ up to a constant: the pair (2,1) gives $`\varepsilon(\sin\Theta\,AC'-\cos\Theta\,AC_q)`$, the pair (3,2) gives $`\varepsilon BC_q`$ (the $`C'`$ part cancels because $`B`$ and $`C'`$ commute), and the pair (3,1) gives $`\varepsilon\cos\Theta(b\times a)\cdot\sigma`$. The terms with $`AC'`$ cancel. $`\square`$

After this step $`C'`$ appears only inside unitary conjugations of operators on C, which do not change norms.

**Facts about $`\mathcal G`$.**
(G1) The flow of $`\mathcal G`$ conserves $`E\|\varphi\|^2`$, also conditionally on $`Y`$. Its noises are independent of $`Y`$.
(G2) Conditionally on $`Y`$, $`E[|\varphi\rangle\langle\varphi|]`$ evolves from $`r`$ to $`t`$ by $`\mathcal S_{t,r}\otimes\Lambda_{t,r}`$. Here $`\mathcal S`$ is the evolution of S under bath and $`h`$ alone, which is deterministic. $`\Lambda=\Lambda^Y`$ is the evolution of C with $`\hat H_C',\hat N_i`$. Both are completely positive and trace preserving, for each path of $`Y`$.
(G3) If $`d\xi=\mathcal G\xi+f\,dt+g\,dY`$ with $`\xi_{r_0}=0`$ and $`f,g`$ adapted, then with $`\|\xi\|_{2}=(E\|\xi\|^2)^{1/2}`$

```math
\|\xi_t\|_2\le\int_{r_0}^t\|f_r\|_2dr+\Big(\int_{r_0}^t\|g_r\|_2^2dr\Big)^{1/2}.
```

Proof of (G3): split $`\xi`$ into the parts driven by $`f`$ and by $`g`$. For the $`g`$ part, Itô's rule, (G1) and the independence of $`Y`$ from the noises of $`\mathcal G`$ give $`\frac d{dt}E\|\xi\|^2=E\|g\|^2`$. For the $`f`$ part $`\frac d{dt}E\|\xi\|^2=2\,\mathrm{Re}\,E\langle\xi,f\rangle\le2\|\xi\|_2\|f\|_2`$.

**Contraction of $`\mathcal S`$.** The Bloch vector of a difference of two states obeys $`\dot v=-\frac12v_\perp-v_ze_z+2h\times v`$. So $`|v|`$ shrinks at least like $`e^{-(t-r)/2}`$, for every $`h(\cdot)`$. The same holds for the vector part of the Heisenberg evolution: $`\mathcal S^*_{t,r}(m\cdot\sigma)=v(r)\cdot\sigma+v_0(r)`$ with

```math
|v(r)|\le e^{-(t-r)/2},\qquad |v(r)|+|v_0(r)|\le1 .\tag{5}
```

The second bound holds because $`\mathcal S^*`$ is unital and positive, so $`\|v\cdot\sigma+v_0\|=|v|+|v_0|\le1`$.

## 5. Expansion on a window

Let $`\tau=2\ln(1/\varepsilon)`$ and $`x=\sqrt{\varepsilon\tau}`$. For $`\varepsilon\le4\cdot10^{-6}`$ we have $`x^2=2\varepsilon\ln(1/\varepsilon)\le10^{-4}`$, so $`x\le\frac1{100}`$. Also $`e^{-\tau/2}=\varepsilon`$. Fix $`t\ge2\tau`$ and set $`r_1=t-\tau`$, $`r_0=t-2\tau`$.

**Lemma 4.** Start the equation of Lemma 3 at some time with $`E\|\varphi\|^2=1`$ and run it for a time $`\tau`$. Let $`\varphi^0`$ be the $`\mathcal G`$ flow of the initial vector. Let $`\varphi^1`$ solve $`d\varphi^1=\mathcal G\varphi^1-i\hat\ell\varphi^0dY`$ with start 0. Put $`\varphi^2=\varphi-\varphi^0-\varphi^1`$. Then

```math
\|\varphi^1\|_2\le3x,\qquad\|\varphi-\varphi^0\|_2\le3x+\tfrac{15}2x^2,\qquad\|\varphi^2\|_2\le14x^2 .
```

*Proof.* $`\|\hat K\|+\frac12\|\hat\ell^\dagger\hat\ell\|\le3\varepsilon+\frac92\varepsilon=\frac{15}2\varepsilon`$. By (G3), $`\|\varphi^1\|_2\le3\sqrt{\varepsilon\tau}`$. The difference $`\varphi-\varphi^0`$ has sources $`[-i\hat K-\frac12\hat\ell^\dagger\hat\ell]\varphi`$ and $`-i\hat\ell\varphi`$, with $`\|\varphi\|_2=1`$. This gives the second bound, and at intermediate time $`r`$ the bound $`3\sqrt{\varepsilon r}+\frac{15}2\varepsilon r`$. $`\varphi^2`$ has sources $`[-i\hat K-\frac12\hat\ell^\dagger\hat\ell]\varphi`$ and $`-i\hat\ell(\varphi-\varphi^0)`$. So
$`\|\varphi^2\|_2\le\frac{15}2x^2+3\sqrt\varepsilon\big(\int_0^\tau(3\sqrt{\varepsilon r}+\frac{15}2\varepsilon r)^2dr\big)^{1/2}\le\frac{15}2x^2+\frac9{\sqrt2}x^2+\frac{45}{2\sqrt3}x^3\le14x^2`$. $`\square`$

Apply this on $`[r_1,t]`$, with $`u_{r_1}=1`$. Since $`q_m(t)=E\langle\varphi_t|(m\cdot\sigma)\hat C_q|\varphi_t\rangle`$,

```math
q_m(t)=q^0+q^1+\mathrm{rem},\qquad q^0=E\langle\varphi^0|(m\cdot\sigma)\hat C_q|\varphi^0\rangle,\qquad q^1=2\,\mathrm{Re}\,E\langle\varphi^0|(m\cdot\sigma)\hat C_q|\varphi^1\rangle,
```

```math
|\mathrm{rem}|\le9x^2+28x^2+84x^3+196x^4\le38x^2 .
```

**The term $`q^0`$.** By (G2), $`q^0=E\,\mathrm{Tr}[(v\cdot\sigma+v_0)\otimes\Lambda^*(\hat C_q)\,\rho_{r_1}]`$ with $`v=v(r_1)`$, $`v_0=v_0(r_1)`$. The map $`\Lambda^*`$ is unital and positive, so $`\|\Lambda^*(\hat C_q)\|\le1`$. Hence $`|q^0|\le|v|+|v_0|`$. Let $`\tilde s`$ be the Bloch vector evolved by $`\mathcal S`$ from $`s(r_1)`$. Then $`v\cdot s(r_1)+v_0=m\cdot\tilde s(t)`$. By contraction and (2), $`|\tilde s(t)-s(t)|\le14\varepsilon\tau=14x^2`$. As $`m`$ is horizontal, $`|m\cdot s(t)|\le|\delta(t)|`$. So

```math
|q^0|\le2e^{-\tau/2}+|\delta(t)|+14x^2 .\tag{6}
```

## 6. The state at $`r_1`$ is nearly a product

Let $`\rho_{th}=\frac12(1-\zeta\sigma_z)`$, $`\eta=\mathrm{Tr}_S\rho_{r_1}`$ and $`\Delta=\rho_{r_1}-\rho_{th}\otimes\eta`$.

**Lemma 5.** $`\|\Delta\|_1\le\frac{25}2x+6e^{-\tau/2}+|\delta(r_1)|`$.

*Proof.* Apply Lemma 4 on $`[r_0,r_1]`$. Let $`\rho^0=E\,u|\varphi^0\rangle\langle\varphi^0|u^\dagger`$. For $`L^2`$ unit vectors $`E\||\varphi\rangle\langle\varphi|-|\varphi^0\rangle\langle\varphi^0|\|_1\le2\|\varphi-\varphi^0\|_2`$. So $`\|\rho_{r_1}-\rho^0\|_1\le6x+15x^2\le6.15x`$. Write $`\rho_{r_0}=\frac12(1\otimes\eta_0+\sum_j\sigma_j\otimes\eta_j)`$ with $`\eta_0=\mathrm{Tr}_S\rho_{r_0}`$ and $`\|\eta_j\|_1\le1`$. Its difference to the product of its marginals is $`\frac12\sum_j\sigma_j\otimes(\eta_j-s_j\eta_0)`$, and $`\|\eta_j-s_j\eta_0\|_1\le2`$. The map $`\mathcal S`$ sends $`\sigma_j`$ to $`w_j\cdot\sigma`$ with $`|w_j|\le e^{-\tau/2}`$ and $`\|w_j\cdot\sigma\|_1=2|w_j|`$. The map on C is a contraction in trace norm. So $`\rho^0`$ is within $`\frac12\cdot3\cdot2e^{-\tau/2}\cdot2=6e^{-\tau/2}`$ of the product $`\rho_S^0\otimes\eta^0`$ of its marginals. Further $`\|\rho^0_S-\rho_S(r_1)\|_1\le14x^2`$, $`\|\rho_S(r_1)-\rho_{th}\|_1=|\delta(r_1)|`$ and $`\|\eta^0-\eta\|_1\le\|\rho^0-\rho_{r_1}\|_1\le6.15x`$. The sum is at most $`12.3x+14x^2+6e^{-\tau/2}+|\delta(r_1)|`$. $`\square`$

$`q^1`$ is a real-linear function of $`\rho_{r_1}`$ (see (7) below). For $`\rho\ge0`$ it is at most $`2\|\varphi^0\|_2\|\varphi^1\|_2\le6x\,\mathrm{Tr}\rho`$ in size. Splitting $`\Delta`$ into positive and negative parts, $`|q^1(\Delta)|\le6x\|\Delta\|_1`$.

## 7. The first-order term sees only a classical record

**Lemma 6.** Let $`\varrho_r=\mathcal S_{r,r_1}\rho_{th}`$ with Bloch vector $`s^0(r)=-\zeta e_z+\delta^0(r)`$. Put

```math
g(r)=2\,\mathrm{Re}\,\mathrm{Tr}\big[(v(r)\cdot\sigma+v_0(r))(-i\sqrt\varepsilon)(e^{i\Theta}A+B)\varrho_r\big].
```

Then $`|q^1(\rho_{th}\otimes\eta)|\le\sqrt{2/\pi}\,\big(\int_{r_1}^tg^2dr\big)^{1/2}+2x\,|\delta^0(t)|`$.

*Proof.* Let $`\kappa_t=E[|\varphi^1_t\rangle\langle\varphi^0_t|\,|\,Y]`$ (conditioning on the path of $`Y`$ up to time $`t`$). Itô's rule and the independence of $`W,W'`$ from $`Y`$ give

```math
d\kappa=(\text{generator of }\mathcal S\otimes\Lambda)\kappa\,dt-i\hat\ell\rho^0_r\,dY,\qquad\kappa_{r_1}=0,\qquad\rho^0_r=(\mathcal S\otimes\Lambda)_{r,r_1}(\rho_{r_1}),\qquad q^1=2\,\mathrm{Re}\,E\,\mathrm{Tr}[(m\cdot\sigma)\hat C_q\kappa_t].\tag{7}
```

There is no extra drift because $`\varphi^0`$ has no $`dY`$ term. For $`\rho_{r_1}=\rho_{th}\otimes\eta`$ we have $`\rho^0_r=\varrho_r\otimes\eta_r`$ with $`\eta_r=\Lambda_{r,r_1}\eta`$. The unique solution is

```math
\kappa=X\otimes\eta_r+\varrho_r\otimes\xi,\qquad dX=\mathcal L_SX\,dt-i\sqrt\varepsilon(e^{i\Theta}A+B)\varrho_rdY,\qquad d\xi=\mathcal L_\Lambda\xi\,dt+\sqrt\varepsilon\,\hat C_q\eta_rdY,
```

with zero start, where $`\mathcal L_S`$ and $`\mathcal L_\Lambda`$ are the generators of $`\mathcal S`$ and $`\Lambda`$. This is checked by the product rule, since $`\eta_r`$ and $`\varrho_r`$ have no $`dY`$ term. Therefore

```math
q^1=E\big[x_t\,\mathrm{Tr}(\hat C_q\eta_t)\big]+(m\cdot s^0(t))\ 2\,\mathrm{Re}\,E\,\mathrm{Tr}(\hat C_q\xi_t),\qquad x_t=2\,\mathrm{Re}\,\mathrm{Tr}[(m\cdot\sigma)X_t]=\int_{r_1}^tg(r)\,dY_r .
```

The function $`g`$ is deterministic, so $`x_t`$ is a centred Gaussian with variance $`\int g^2`$. For every path of $`Y`$, $`\eta_t`$ is a state, so $`|\mathrm{Tr}(\hat C_q\eta_t)|\le1`$. Hence the first term is at most $`E|x_t|=\sqrt{2/\pi}(\int g^2)^{1/2}`$. For the second term, use the vector equation on C alone with source $`\sqrt\varepsilon\hat C_q\chi^0dY`$. By (G3) the first-order vector has norm at most $`x`$, so $`|2\,\mathrm{Re}\,E\,\mathrm{Tr}(\hat C_q\xi_t)|\le2x`$. Finally $`|m\cdot s^0(t)|\le|\delta^0(t)|`$. $`\square`$

**Lemma 7.** $`g(r)=2\sqrt\varepsilon\,[c(r)\cdot v(r)+e(r)]`$, where $`|e(r)|\le4|\delta^0(r)|+|\delta^0(t)|`$ and $`|c(r)|^2\le(1-\zeta)^2+2\zeta Q(r)`$.

*Proof.* With $`\sigma_i\sigma_j=\delta_{ij}+i\epsilon_{ijk}\sigma_k`$ (all quantities at time $`r`$),

```math
\frac{g}{2\sqrt\varepsilon}=\sin\Theta\,v\cdot a+\cos\Theta\,(v\times a)\cdot s^0+(v\times b)\cdot s^0+v_0\sin\Theta\,a\cdot s^0 .
```

Insert $`s^0=-\zeta e_z+\delta^0`$. The first three $`\delta^0`$ contributions are at most $`2|\delta^0|`$ (two cross products) and $`|\delta^0|`$ (last term, $`|v_0|\le1`$). The number $`v\cdot s^0(r)+v_0(r)=m\cdot s^0(t)`$ does not depend on $`r`$. So $`v_0=\zeta v_z+m\cdot\delta^0(t)-v\cdot\delta^0(r)`$, and replacing $`v_0`$ by $`\zeta v_z`$ in $`-\zeta v_0\sin\Theta\,a_z`$ costs at most $`|\delta^0(t)|+|\delta^0(r)|`$. The remaining main part is $`c\cdot v`$ with

```math
c_\perp=\sin\Theta\,a_\perp+\zeta\cos\Theta\,Ja_\perp+\zeta Jb_\perp,\qquad c_z=(1-\zeta^2)\sin\Theta\,a_z,\qquad J(x,y)=(-y,x).
```

Use $`a_\perp\!\cdot Jb_\perp=-(a\times b)_z`$ and $`Ja_\perp\!\cdot Jb_\perp=a_\perp\!\cdot b_\perp`$, and the definition of $`Q`$:

```math
|c_\perp|^2=|a_\perp|^2(\sin^2\Theta+\zeta^2\cos^2\Theta)+\zeta^2|b_\perp|^2-2\zeta\sin\Theta(a\times b)_z+2\zeta^2\cos\Theta\,a_\perp\!\cdot b_\perp
```

```math
=(1-\zeta)^2+2\zeta Q-(1-\zeta^2)\big(1-|a_\perp|^2\sin^2\Theta\big).
```

Also $`c_z^2\le(1-\zeta^2)^2\sin^2\Theta(1-|a_\perp|^2)\le(1-\zeta^2)(1-|a_\perp|^2\sin^2\Theta)`$. Add the two. $`\square`$

**Size of $`\delta^0`$.** $`s^0`$ and $`s`$ obey the same linear equation up to $`F`$, and differ by $`|\delta(r_1)|`$ at $`r_1`$. So $`|\delta^0(r)|\le|\delta(r)|+|\delta(r_1)|+14x^2`$ on the window.

**Collecting.** Use $`\sqrt{(1-\zeta)^2+2\zeta Q}\le(1-\zeta)+\sqrt{2\zeta Q}`$, $`|v(r)|\le e^{-(t-r)/2}`$, $`\int e^{-(t-r)}dr\le1`$, the triangle inequality in $`L^2(r_1,t)`$, and $`2\sqrt{2/\pi}\le\frac85`$. For $`t\ge2\tau`$,

```math
|q_m(t)|\le2\sqrt{\tfrac2\pi}\sqrt\varepsilon\Big[(1-\zeta)+\Big(2\zeta\!\int_{r_1}^t\!Q(r)e^{-(t-r)}dr\Big)^{1/2}\Big]+\mathcal E(t),
```

```math
\mathcal E(t)=\tfrac85\sqrt\varepsilon\Big[4\Big(\int_{r_1}^t|\delta|^2dr\Big)^{1/2}+4\sqrt\tau(|\delta(r_1)|+14x^2)+\sqrt\tau(|\delta(t)|+|\delta(r_1)|+14x^2)\Big]
```

```math
\qquad+2x(|\delta(t)|+|\delta(r_1)|+14x^2)+6x\big(\tfrac{25}2x+6e^{-\tau/2}+|\delta(r_1)|\big)+2e^{-\tau/2}+|\delta(t)|+14x^2+38x^2 .
```

## 8. End of the proof of Theorem 1

Average over $`t\in[0,T]`$. For $`t\lt 2\tau`$ use $`|q_m|\le1`$, which costs at most $`2\tau/T`$. By the Cauchy-Schwarz inequality the averages of $`|\delta(t)|`$ and $`|\delta(t-\tau)|`$ are at most $`D`$, and the average of $`(\int_{r_1}^t|\delta|^2)^{1/2}`$ is at most $`\sqrt\tau D`$. So the average of $`\mathcal E`$ is at most

```math
D+(\tfrac85\cdot10+4+6)xD+127x^2+(\tfrac85\cdot70+28)x^3+(2+36x)e^{-\tau/2}\le1.26\,D+129x^2+2.4\,\varepsilon .
```

Let $`\bar Q=\mathcal A_T[Q]`$. By concavity of the square root the average of the $`Q`$ term is at most $`(2\zeta\bar Q)^{1/2}`$. Insert this in (4) and (3), with $`|b_\perp|\le1`$:

```math
\zeta\mathcal A_T[y]\ge-4\varepsilon\zeta(1-\zeta)-8\sqrt{\tfrac2\pi}\,\varepsilon^{3/2}\zeta(1-\zeta)+4\varepsilon\zeta\Big[\bar Q-2\sqrt{\tfrac2\pi}\sqrt{2\zeta\varepsilon}\sqrt{\bar Q}\Big]
```

```math
\qquad+\tfrac12D^2-(14+8\zeta+5.04\zeta)\varepsilon D-4\varepsilon\zeta(129\,\varepsilon\tau+2.4\,\varepsilon)-\frac{1}{2T}-\frac{8\varepsilon\zeta\tau}T .
```

Complete two squares. The bracket is at least $`-\frac14\cdot\frac8\pi\cdot2\zeta\varepsilon=-\frac4\pi\zeta\varepsilon`$. The $`D`$ terms are at least $`-\frac12(14+13.04\zeta)^2\varepsilon^2`$. Divide by $`2\zeta`$, use $`P=p+y/2`$, $`1-\zeta=2p`$, $`\tau=2\ln\frac1\varepsilon`$, and let $`T\to\infty`$:

```math
\liminf\mathcal A_T[P]\ge p-4p\varepsilon-8\sqrt{\tfrac2\pi}\,p\,\varepsilon^{3/2}-\varepsilon^2\Big[516\ln\tfrac1\varepsilon+\frac{(14+13.04\zeta)^2}{4\zeta}+\frac{8\zeta}\pi+4.8\Big].
```

Since $`0\lt \zeta\lt 1`$, $`\frac{(14+13.04\zeta)^2}{4\zeta}=\frac{49}\zeta+91.28+42.5104\,\zeta`$ and $`\frac{8}{\pi}\lt 2.55`$. The last three terms are at most $`\frac{49}\zeta+142`$, and $`1/\zeta=2n_T+1`$. This is Theorem 1 for basic auxiliaries. A stationary state has constant $`P`$, so $`P_a`$ obeys the same bound. $`\square`$

## 9. Infinite-dimensional auxiliaries

Before $`T\to\infty`$, Section 8 gives $`\mathcal A_T[P]\ge`$ (bound) $`-c(\varepsilon,\zeta)/T`$ for each $`T\ge2\tau`$, with $`c`$ independent of the auxiliary. This inequality passes to limits of reduced states on $`[0,T]`$ (dominated convergence, $`0\le P\le1`$). Then let $`T\to\infty`$. So Theorem 1 holds for all allowed limits.

**Lemma 8 (bounded coefficients).** Let C be separable, with bounded, piecewise norm-continuous $`C_q,C',H_C`$ and finitely many bounded, piecewise norm-continuous $`N_i`$. Then the auxiliary is an allowed limit.

*Proof.* Subtract the midpoint of the spectrum of $`C_q`$ as in Section 2, so $`\|C_q\|\le1`$. Let $`\Pi_n`$ be projections of finite rank on the space of C that increase strongly to 1. Let auxiliary number $`n`$ live on the range of $`\Pi_n`$, with every operator $`Z`$ on C replaced by $`Z_n=\Pi_nZ\Pi_n`$. Each $`Z_n`$ is piecewise continuous, $`C_{q,n}`$ and $`C'_n`$ are Hermitian, and $`\|C_{q,n}\|\le1`$. So this is a basic auxiliary with the same $`\varepsilon,\zeta`$ and the same operators on S. The start is $`\rho_n=\Pi_n\rho_0\Pi_n/\mathrm{Tr}(\Pi_n\rho_0)`$ for large $`n`$. We regard all operators as acting on the full space, with $`\Pi_n`$ as the unit of C.

*Step 1, generators.* Fix a time $`t`$. The generator $`\mathcal L(t)`$ is a finite sum of maps $`X\mapsto ZXW`$, where $`Z,W`$ are finite products of the coefficients, their adjoints, and operators on S. The generator $`\mathcal L_n(t)`$ is the same sum with the compressed factors. For each factor $`Z_n\to Z`$ and $`Z_n^\dagger\to Z^\dagger`$ strongly, with $`\|Z_n\|\le\|Z\|`$. Products of uniformly bounded, strongly convergent sequences converge strongly. If $`Z_n\to Z`$ and $`W_n^\dagger\to W^\dagger`$ strongly with uniform bounds, then $`\|Z_nXW_n-ZXW\|_1\to0`$ for each trace-class $`X`$. For $`X=|\alpha\rangle\langle\beta|`$ this is direct, since $`Z_n\alpha\to Z\alpha`$ and $`W_n^\dagger\beta\to W^\dagger\beta`$. For finite rank it follows by linearity, and for general $`X`$ by density and the uniform bounds. So $`\|\mathcal L_n(t)X-\mathcal L(t)X\|_1\to0`$. There is also a number $`g_T`$ with $`\|\mathcal L_n(t)\|,\|\mathcal L(t)\|\le g_T`$ on the trace class for all $`n`$ and all $`t\in[0,T]`$. The same convergence argument gives $`\|\rho_n-\rho_0\|_1\to0`$.

*Step 2, states.* The solution at time $`t\le T`$ is the Dyson series

```math
\rho(t)=\sum_{j\ge0}\int_{t\ge t_1\ge\dots\ge t_j\ge0}\mathcal L(t_1)\cdots\mathcal L(t_j)\rho_0\,dt_1\cdots dt_j,
```

and the same with $`\mathcal L_n,\rho_n`$ for auxiliary $`n`$. By induction on $`j`$ and Step 1, $`\mathcal L_n(t_1)\cdots\mathcal L_n(t_j)\rho_n\to\mathcal L(t_1)\cdots\mathcal L(t_j)\rho_0`$ in trace norm for fixed times. The induction step is $`\|\mathcal L_nX_n-\mathcal LX\|_1\le g_T\|X_n-X\|_1+\|(\mathcal L_n-\mathcal L)X\|_1`$. The integrands are bounded by $`g_T^j`$, so each term converges by dominated convergence. The $`j`$-th term is at most $`(g_TT)^j/j!`$ in norm, which is summable. So the series converge, and the state of auxiliary $`n`$ tends to $`\rho(t)`$ in trace norm for every $`t\in[0,T]`$. The partial trace over C is a contraction in trace norm, so the reduced states of S converge as well. $`\square`$

For unbounded coefficients we do not prove the approximation property. It is a hypothesis there. The Corollary does not need infinite dimension for its better circuit, which uses one qubit.

## 10. Proof of Theorem 2

Let $`w=\sqrt\varepsilon`$. In the Heisenberg picture the five expectations of $`1\otimes\sigma_z`$, $`\sigma_x\otimes\sigma_y`$, $`\sigma_y\otimes\sigma_x`$, $`\sigma_z\otimes1`$, $`\sigma_z\otimes\sigma_z`$ (first factor S) form a closed linear system $`\dot f=Gf+f_*`$ with

```math
G=\begin{pmatrix}-2w^2+2w-1&2w&-2w&0&0\\-2w&-2w^2-1&0&4w^2&-2w\\2w&0&-4w^2+2w-1&0&-4w^2+2w\\0&-4w^2&0&-4w^2-1&0\\-4w^2-\zeta&-2w&-4w^2+2w&2w-1&-6w^2+2w-2\end{pmatrix},\quad f_*=\begin{pmatrix}2w-1\\0\\0\\-4w^2-\zeta\\0\end{pmatrix}.
```

$`\det G=-2\,d(w,\zeta)`$, where
$`d=1-5w+(27-4\zeta)w^2-(56-8\zeta)w^3+(156-28\zeta)w^4-(216-40\zeta)w^5+(524-80\zeta)w^6-(536-96\zeta)w^7+480w^8+96w^9+192w^{10}`$.
For $`0\le w\le\frac1{100}`$ and $`0\le\zeta\le1`$ the constant term exceeds the sum of the absolute values of the others, so $`d\gt 0`$. A finite-dimensional semigroup has a stationary state. Every stationary state solves $`Gf=-f_*`$, which has one solution. So the stationary population $`P=\frac12(1+f_4)`$ is unique. Cramer's rule gives $`P=n(w,\zeta)/(2d(w,\zeta))`$ with
$`n=(1-\zeta)-5(1-\zeta)w+(23-27\zeta+4\zeta^2)w^2-(44-52\zeta+8\zeta^2)w^3+(104-100\zeta+12\zeta^2)w^4-(160-88\zeta+8\zeta^2)w^5+(364-92\zeta)w^6-(344-56\zeta)w^7+(304-16\zeta)w^8+64w^9+128w^{10}`$.

Consider $`\Gamma=24w^4d-[\,n-(1-\zeta)(1-4w^2-8w^3)d\,]`$. Note $`p=\frac12(1-\zeta)`$, so $`\Gamma\ge0`$ is equivalent to $`P\le p-4pw^2-8pw^3+12w^4`$. Expansion shows that all terms of $`\Gamma`$ below $`w^4`$ cancel, and that the coefficient of $`w^4`$ is the constant 8. The sum of the absolute values of all other coefficients, each weighted by $`(1/100)^{j-4}`$ for the power $`w^j`$, is below $`3.71`$. So $`\Gamma\ge0`$ on $`0\le w\le\frac1{100}`$, $`0\le\zeta\le1`$. The program checks the matrix, both polynomials and this expansion in exact arithmetic. $`\square`$

## 11. Scope and remarks

1. The strict gap is proved for small $`k/[\gamma(2n_T+1)]`$. The gap is small, about $`1.61\,p\,(k/R)^{3/2}`$ or more at leading order. For $`n_T=1`$ it is proved for $`k/R\le10^{-9}`$, where it is tiny: about $`4\cdot10^{-16}`$ at $`k/R=10^{-10}`$. This settles whether the infimum is ever smaller, and says nothing about practical use. Nothing is claimed at the numerical point $`\gamma=0.01k`$, $`n_T=1`$ of arXiv:1606.06507 ($`k`$ of the source, so $`k/R=200/3`$ here).
2. Theorem 1 allows time-dependent controls and any Hamiltonian of S. With time-dependent controls it bounds the long-time average of $`P`$, not the lowest value that $`P`$ takes inside a period. The circuit in Theorem 2 is constant in time and uses no Hamiltonian of S. So for the time-averaged population the conclusion also holds when both circuits may use time-dependent controls.
3. Numerical remark, not a claim. A linear filter of the record with $`C_q=\mathrm{sign}`$ of the filtered value was solved numerically (`src/filter_limit.py`). Its gain in units of $`8p\varepsilon^{3/2}`$ rises from 0.700 at $`\varepsilon=10^{-3}`$ to 0.795 at $`\varepsilon=10^{-6}`$ for $`n_T=1`$. This suggests that the constant $`\sqrt{2/\pi}=0.798`$ in Theorem 1 cannot be improved.
4. Strength of M. In the original units the better circuit has $`M=\sqrt R\,\sigma_-`$. It is larger than the bounded contacts, which scale as $`\sqrt k`$, by the factor $`(R/k)^{1/2}`$. The gain rests on M being unconstrained, as the problem states. Nothing is claimed for a bounded M.
5. Known ingredients. The sign of a quadrature acts as $`\sqrt{2/\pi}\,\sigma_x`$ on the span of zero and one photon (arXiv:1206.5734). Self-adjoint couplings admit classical-noise dilations (see arXiv:1811.11784, Theorem 27). New here are the bound for every auxiliary in the loop, the energy identity that handles all drives, the inequality of Lemma 7, and the strict separation.
