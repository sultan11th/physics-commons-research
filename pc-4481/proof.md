# Temperature at the zero-temperature spin-glass fixed point in a field

## 0. Setting, inputs and answer

**Model.** Ising spins on a finite connected graph with $`N`$ sites, energy $`E(\sigma)=-\sum_{(kl)}J_{kl}\sigma_k\sigma_l-\sum_kH_k\sigma_k`$, temperature $`T`$. The graph may be a piece of $`Z^D`$, one realization of the M-layer graph (coordination $`2D`$), or anything else. Two cases are covered, the same two as in the source paper (arXiv:2502.21089).

- (G) Independent Gaussian fields of variance $`\Delta^2\gt 0`$ at every site, any couplings with $`|J_{kl}|\le K`$ independent of the fields. The bimodal case $`J_{kl}=\pm1`$ is included.
- (U) Independent centred Gaussian couplings of variance $`\sigma_J^2\gt 0`$ and any fixed fields, for example a uniform field.

$`E[\cdot]`$ is the disorder average (on the M-layer graph it includes the average over rewirings). $`\langle\cdot\rangle`$ is the thermal average. For sites $`i\ne j`$ put $`c_{ij}=\langle\sigma_i\sigma_j\rangle-\langle\sigma_i\rangle\langle\sigma_j\rangle`$.

**Effective triplet.** The marginal law of $`(\sigma_i,\sigma_j)`$ is proportional to $`\exp[(u\sigma_i+u'\sigma_j+J\sigma_i\sigma_j)/T]`$. This defines $`(u,u',J)`$ at every $`T\gt 0`$. At $`T=0`$ the triplet is defined by the four constrained ground-state energies, as in the source paper. We write $`u=H_i+v_i`$ and $`u'=H_j+v_j`$. Then $`v_i,v_j,J`$ do not depend on $`H_i,H_j`$. Values at $`T=0`$ carry the index 0.

**The two sectors at $`T=0`$.** Define $`M_0(i,j)=P(J_0\neq0)`$ and $`M_1(i,j)=E|J_0|`$. Eq. 5 of the source splits the law of the triplet into $`P_1(u)P_1(u')\delta(J)+P^{dis}\delta(J)+P^{con}`$. Integrating the coefficient of $`\delta(J)`$ over $`u,u'`$ gives $`1+\int\int P^{dis}=P(J_0=0)`$. Hence, exactly,

```math
M_0=-\int\int P^{dis}\,du\,du'=\int\int\int P^{con}\,du\,du'\,dJ .
```

So $`M_0`$ is the disconnected sector of the question. The connected function at zero excitation energy, $`P_2(i,j|0)`$, is obtained from $`P^{con}`$ by the integral over $`|u|\lt |J|`$, $`|u'|\lt |J|`$, $`u+u'\mathrm{sgn}J=0`$. Under the factorized law (Eqs. 6 and 7 of the source) it is proportional to $`E|J_0|=M_1`$.

**Input (S), the fixed point that the question starts from.** At the $`T=0`$ critical point, for large $`r=|x_i-x_j|`$, $`M_0\asymp r^{-(D-4+\bar\eta)}`$ and $`M_1\asymp r^{-(D-2+\eta)}`$, where $`\asymp`$ means equal up to constant factors. Off criticality the same laws hold up to $`r\sim\xi`$. These are the definitions of $`\eta`$ and $`\bar\eta`$ in Eqs. 7, 10, 12 and 20 of the source, written for the field-integrated quantities $`M_0,M_1`$. For bounded couplings in case (G) the two versions have the same exponents by the two-sided bounds (5) of Section 6. In case (U) the identification uses the factorized form of Eq. 7. The published one-loop values are $`\eta=-\epsilon/16`$, $`\bar\eta=3\epsilon/16`$, $`\nu=1/2+\epsilon/16`$. With $`\theta=2+\eta-\bar\eta`$,

```math
M_0/M_1\asymp r^{\theta},\qquad\text{so } E\big[|J_0|\,\big|\,J_0\ne0\big]\asymp r^{-\theta}. \tag{0}
```

The stronger input (S') is Eq. 7 itself: the law of $`J_0\neq0`$ at distance $`r`$ has the density $`r^{-(D-4+\bar\eta)+\theta}\phi(|J|r^{\theta})`$. It is used only where it is named.

**Answer.**
1. Temperature is relevant at this fixed point, with $`y_T=\theta`$. The leading value 2 is computed here in the critical sector. The published $`T=0`$ exponents then give $`\theta=2-\epsilon/4+O(\epsilon^2)`$.
2. The $`T\gt 0`$ critical branch near the endpoint is not in the basin of the fixed point. It follows it up to a length of order $`T^{-1/\theta}`$. For small $`\epsilon`$ it then goes to the Gaussian fixed point of the finite-temperature theory.
3. $`\nu,\eta,\theta,\bar\eta`$ are recovered from connected replica functions in the window $`r,\xi\ll T^{-1/\theta}`$ (Sections 6 and 7).

**Status of the statements.** Theorems 1 to 4 are proved without scaling assumptions, except part (d) of Theorem 2, which uses (S'). Answers 1 and 2 are a one-loop calculation in the M-layer expansion, that is at leading order in $`\epsilon`$, at the same level of rigour as the fixed point itself. Section 5 says which input each part uses. The matching at the length $`T^{-1/\theta}`$ in Answer 2 is a crossover argument and not a proof.

## 1. Exact identity at every temperature

Let $`a_q=\int\mathrm{sech}^{2q}(y)dy`$, so $`a_1=2`$, $`a_2=4/3`$, $`a_3=16/15`$, $`a_4=32/35`$. For $`a\ge0`$ and integer $`q\ge1`$ let

```math
s_a(z)=\frac{\sinh a}{\cosh a+\cosh z},\qquad F_q(a)=\frac12\int_{-\infty}^{\infty}s_a(z)^q\,dz .
```

Let $`H_n=1+1/2+\dots+1/n`$ and $`H_0=0`$.

**Lemma 1.** With $`\hat u(y)=\mathrm{artanh}(\tanh(J/T)\tanh y)`$,

```math
c_{ij}=\mathrm{sech}^2\!\big(u/T+\hat u(u'/T)\big)\ \hat u'(u'/T),\qquad \hat u'(y)=\mathrm{sgn}(J)\,s_{2|J|/T}(2y).
```

*Proof.* Summing over $`\sigma_j`$ gives $`\langle\sigma_i\rangle=\tanh(u/T+\hat u(u'/T))`$. Since $`c_{ij}=T\,\partial\langle\sigma_i\rangle/\partial u'`$, the first formula follows. Next, $`\hat u(y)=\frac12\ln[\cosh(y+J/T)/\cosh(y-J/T)]`$. Its derivative is $`\frac12[\tanh(y+J/T)-\tanh(y-J/T)]=\sinh(2J/T)/[\cosh(2J/T)+\cosh(2y)]`$. ∎

**Lemma 2 (identity).** For every sample, every $`T\gt 0`$ and every $`q\ge1`$,

```math
\int\int du\,du'\,c_{ij}^q=a_q\,T^2\,\mathrm{sgn}(J)^q\,F_q(2|J|/T).
```

The integral can be performed physically, by adding probe fields at $`i`$ and $`j`$ and integrating over them. They shift $`u,u'`$ and leave $`J`$ unchanged.

*Proof.* Integrate over $`u`$ first at fixed $`u'`$. Lemma 1 gives $`T a_q\hat u'(u'/T)^q`$. Then put $`y=u'/T`$ and $`z=2y`$. ∎

**Lemma 3 (the functions $`F_q`$).**
(a) $`F_1(a)=a`$, $`F_2(a)=a\coth a-1`$, and $`F_{q+1}=\coth(a)F_q-F_q'/q`$.
(b) $`F_q(a)=a-H_{q-1}+o(1)`$ as $`a\to\infty`$, and $`F_q(0)=0`$.
(c) $`0\le F_1-F_q\le q-1`$, and $`F_q`$ is increasing in $`a`$.
(d) $`\min(1,j^2)\le F_2(2j)`$ for all $`j\ge0`$.
(e) For $`z\ge0`$: $`s_a(z)\le4e^{-(z-a)}`$ if $`z\ge a`$, and $`1-s_a(z)\le4e^{-(a-z)}`$ if $`z\le a`$.

*Proof.* (a) Put $`a=2|J|/T`$ and $`J\gt 0`$. Then $`F_1(a)=\frac12\int\hat u'(z/2)dz=\hat u(\infty)-\hat u(-\infty)=2J/T=a`$. Differentiation gives $`\partial_as_a=(1+\cosh a\cosh z)/(\cosh a+\cosh z)^2`$. Insert $`\cosh z=\sinh a/s_a-\cosh a`$ to get $`\partial_as_a=s_a\coth a-s_a^2`$. Hence $`F_q'=q(\coth a\,F_q-F_{q+1})`$. The case $`q=1`$ gives $`F_2`$.
(e) For $`z\ge a`$, $`s_a\le\sinh a/\cosh z\le e^{a-z}`$. For $`0\le z\le a`$, $`1-s_a=(e^{-a}+\cosh z)/(\cosh a+\cosh z)\le2e^{-a}(e^{-a}+e^z)\le4e^{z-a}`$.
(c) Since $`0\le s\lt 1`$, $`0\le s-s^q=s(1-s^{q-1})\le(q-1)s(1-s)`$. So $`0\le F_1-F_q\le(q-1)(F_1-F_2)=(q-1)(1+a-a\coth a)\le q-1`$. Monotonicity holds because $`\partial_as_a\gt 0`$.
(b) $`F_q(0)=0`$ since $`s_0=0`$. By (e), $`s_a(a+w)\to1/(1+e^{w})`$ with an integrable bound. So $`F_1-F_q=\int_0^\infty(s-s^q)dz\to\int_{-\infty}^\infty(p-p^q)dw`$ with $`p=1/(1+e^w)`$, $`dw=-dp/[p(1-p)]`$. This is $`\int_0^1\frac{1-p^{q-1}}{1-p}dp=H_{q-1}`$.
(d) $`F_2`$ is increasing. The partial fraction series of $`\coth`$ gives $`F_2(a)/a^2=\sum_{k\ge1}2/(a^2+k^2\pi^2)`$, which decreases in $`a`$. For $`j\le1`$ this gives $`F_2(2j)\ge4j^2\cdot F_2(2)/4=F_2(2)j^2`$, and $`F_2(2)=2\coth2-1\gt 1`$. For $`j\ge1`$, $`F_2(2j)\ge F_2(2)\gt 1`$. ∎

## 2. First order in temperature on any finite graph

If the graph is not connected, the statements below apply to the component of $`i`$ and $`j`$. If $`i`$ and $`j`$ lie in different components, then $`c_{ij}=0`$ and $`J=0`$ and both sides vanish.

**Lemma 4 (thermal change of the triplet).** In cases (G) and (U) there is a constant $`C_N`$, depending on $`N`$ and the disorder law, with $`E|J-J_0|\le C_NT^2`$ and $`E|v_i-v_{i,0}|\le C_NT^2`$. Almost surely $`(J-J_0)/T\to0`$ and $`(v_i-v_{i,0})/T\to0`$ as $`T\to0`$. Also $`|J|\le S_i`$ and $`|v_i|\le S_i`$ for all $`T\ge0`$, where $`S_i=\sum_k|J_{ik}|`$.

*Proof.* Remove $`H_i,H_j`$. For $`a,b=\pm1`$ let $`F_{ab}(T)`$ be the free energy with $`\sigma_i=a,\sigma_j=b`$ fixed. Then $`J=-\frac14(F_{++}-F_{+-}-F_{-+}+F_{--})`$ and $`v_i=-\frac14(F_{++}+F_{+-}-F_{-+}-F_{--})`$. So both changes are at most $`\frac14\sum_{ab}|F_{ab}(T)-F_{ab}(0)|`$. With $`X_{ab}=\sum e^{-(E-E^{min}_{ab})/T}`$ over the configurations other than the constrained ground state, $`0\le F_{ab}(0)-F_{ab}(T)=T\ln(1+X_{ab})\le TX_{ab}`$. Moreover $`X_{ab}\le\sum e^{-|E_\sigma-E_{\sigma'}|/T}`$ over all pairs of configurations in the sector.
Two configurations of one sector differ on a nonempty set $`A`$ that contains neither $`i`$ nor $`j`$. In case (G) their energy difference contains $`2\sum_{k\in A}H_k\sigma_k`$, which is Gaussian with standard deviation at least $`2\Delta`$. In case (U) it contains $`2\sum J_{kl}\sigma_k\sigma_l`$ over the edges between $`A`$ and its complement. There is at least one such edge because the graph is connected. So the standard deviation is at least $`2\sigma_J`$. In both cases the difference has a density bounded by a constant $`g`$, and $`E\,e^{-|E_\sigma-E_{\sigma'}|/T}\le2gT`$. Summing over the finitely many pairs gives the $`T^2`$ bounds. Almost surely all gaps are positive, so $`X_{ab}\to0`$, which gives the almost sure statement.
Flipping $`\sigma_i`$ changes every energy by at most $`2S_i`$ (without $`H_i`$). So $`|F_{+b}-F_{-b}|\le2S_i`$, and the last bounds follow. ∎

Let $`K_q(T)=E\big|\int\int du\,du'c_{ij}^q\big|=a_qT^2E\,F_q(2|J|/T)`$. For even $`q`$ the modulus is not needed.

**Theorem 1.** In cases (G) and (U), for every finite connected graph, all $`i\ne j`$ and all $`q\ge1`$,

```math
\frac{K_q(T)}{2a_qT}=M_1-\frac T2H_{q-1}M_0+o(T)\qquad(T\to0).
```

*Proof.* By Lemma 2 the left side is $`\frac T2E[F_q(2|J|/T)]=E|J|-\frac T2E[(F_1-F_q)(2|J|/T)]`$. The first term is $`M_1+O(T^2)`$ by Lemma 4. In the second term the integrand is bounded by $`q-1`$. If $`J_0\ne0`$ then $`|J|/T\to\infty`$ and the integrand tends to $`H_{q-1}`$. If $`J_0=0`$ then $`J/T\to0`$ by Lemma 4 and it tends to 0. Dominated convergence gives $`H_{q-1}P(J_0\ne0)`$. ∎

**Corollary 1.** (a) The term of first order in $`T`$ of every normalized connected moment is exactly $`-\frac12H_{q-1}`$ times the $`T=0`$ disconnected sector.
(b) For $`q=1`$ there is no linear term.
(c) The ratio $`\rho(T)=\frac{K_4/a_4}{K_2/a_2}`$ equals 1 at $`T=0^+`$ on every graph, at every distance and every field strength, and

```math
-\partial_T\rho\,\big|_{T=0^+}=\frac5{12}\,\frac{M_0}{M_1}. \tag{1}
```

*Proof.* $`H_3-H_1=5/6`$. Divide the two expansions of Theorem 1. ∎

**What Theorem 1 does and does not show.** By (1) and the input (0) below the splitting of the moments grows as $`T r^\theta`$. This is exact information on how $`T`$ acts on the whole family $`q=1,2,3,\dots`$. It is not yet a proof that temperature is relevant. Theorem 1 holds for any couplings in case (G), so it holds for the random-field Ising model (RFIM), where temperature is accepted to be irrelevant. On a tree the $`\pm J`$ spin glass in a symmetric random field and the RFIM are even the same model by a gauge transformation (arXiv:1308.2037, Sec. VI). There $`T`$ splits off the moments $`q\ge2`$ from the critical one, $`q=1`$. The ratio of a non-critical moment to the critical one may depend on $`Tr^\theta`$ without any effect on the critical behaviour. So the question has to be decided in the critical sector of the spin glass, $`q=2`$, and by the loops. This is done in Sections 3 to 5.

**Order of limits.** In Theorem 1 the graph is fixed and $`T\to0`$. The remainder $`o(T)`$ is not uniform in $`r`$. It is small only for $`Tr^\theta\ll1`$. On a chain, where $`r^2\sim L`$, the full crossover at $`TL`$ of order one is computed in Section 4.

## 3. The critical sector: two parallel connections

Loops enter through sites that are joined by more than one path. Let $`A`$ and $`B`$ be two independent random graphs that share only the sites $`i`$ and $`j`$. The fields at $`i`$ and $`j`$ are treated as probe fields. For fixed $`\sigma_i,\sigma_j`$ the free energies of $`A`$ and $`B`$ add. So at every $`T`$

```math
J=J_A+J_B .
```

The critical function of the spin glass at $`T\gt 0`$ is the replicon function, $`q=2`$. Its normalized form is $`X(A)=K_2(A)/(2a_2T)=\frac T2E\,F_2(2|J_A|/T)`$, which tends to $`E|J_A|`$ as $`T\to0`$. The interaction of the two connections is

```math
V_T(A,B)=X(A)+X(B)-X(A\cup B).
```

This is the loop part. It is what remains after the two single connections are subtracted. We assume that the sign of $`J_B`$ (or of $`J_A`$) is symmetric and independent of its modulus and of the other connection. This holds for symmetric couplings with symmetric fields in case (G), and for case (U), because a change of sign of all couplings at $`j`$ inside $`B`$ leaves the law unchanged.

**Theorem 2.** (a) For all $`a,b\ge0`$ let $`S(a,b)=\frac12[F_2(a+b)+F_2(|a-b|)]-F_2(a)-F_2(b)`$. Then

```math
0\le-S(a,b)\le\tfrac65F_2(a)F_2(b),\qquad -S(a,b)\le\min(a,b),
```

and the constant $`6/5`$ is the best possible.
(b) At every $`T\gt 0`$, for all independent $`A,B`$ as above,

```math
0\le V_T(A,B)\le\min\Big\{\frac{12}{5T}X(A)X(B),\ E\min(|J_A|,|J_B|)\Big\}. \tag{2}
```

(c) On finite graphs, $`V_T(A,B)\to V_0(A,B)=E\min(|J_{A,0}|,|J_{B,0}|)`$ as $`T\to0`$.
(d) Under (S'), for two connections between sites at distance $`r`$, $`V_0(A,B)/(X_0(A)X_0(B))\asymp r^{\theta}`$.
(e) In the critical sector of the RFIM, which is $`q=1`$ with $`J_A,J_B\ge0`$, the same quantity is zero at every $`T`$.

*Proof.* (a) The partial fractions of $`\coth`$ give $`F_2(a)=\sum_{k\ge1}\varphi_k(a)`$ with $`\varphi_k(a)=2a^2/(a^2+k^2\pi^2)`$. Put $`x=a^2/(k\pi)^2`$, $`y=b^2/(k\pi)^2`$, $`p=xy`$, $`s=1+x+y`$. Then $`\varphi_k(a)=2x/(1+x)`$. The contribution of $`k`$ to $`-S`$ is

```math
2\Big[1-\frac1{1+x}-\frac1{1+y}+\frac{s}{s^2-4p}\Big]=\frac{2p}{s+p}\Big[1+\frac{s+4}{s^2-4p}\Big].
```

For the first form use $`\frac1{1+(\sqrt x+\sqrt y)^2}+\frac1{1+(\sqrt x-\sqrt y)^2}=\frac{2s}{s^2-4p}`$. For the second use $`(p-1)(s^2-4p)+s(s+p)=p(s^2-4p+s+4)`$ and $`(1+x)(1+y)=s+p`$. Now $`s^2-4p=1+2(x+y)+(x-y)^2\ge2s-1\gt 0`$. So the contribution is nonnegative. Since $`(s+4)/(2s-1)\le5`$ for $`s\ge1`$, it is at most $`12p/(s+p)=3\varphi_k(a)\varphi_k(b)`$. Hence $`-S\le3\sum_k\varphi_k(a)\varphi_k(b)`$.
Let $`w_k(a)=\varphi_k(a)/F_2(a)`$, which is a probability distribution on $`k`$, proportional to $`1/(a^2+k^2\pi^2)`$. Each $`w_k(a)`$ decreases in $`k`$. For $`a'\gt a`$ the ratio $`w_k(a')/w_k(a)`$ increases in $`k`$, so $`w(a')`$ is stochastically larger than $`w(a)`$. Therefore $`\sum_kw_k(a)w_k(b)`$ decreases in $`a`$ and in $`b`$. Its supremum is the limit $`a,b\to0`$, where $`w_k=6/(\pi^2k^2)`$ and the sum is $`\frac{36}{\pi^4}\cdot\frac{\pi^4}{90}=\frac25`$. This gives $`-S\le3\cdot\frac25F_2(a)F_2(b)`$. For $`a,b\to0`$, $`F_2(a)=a^2/3-a^4/45+\dots`$ gives $`-S=\frac2{15}a^2b^2+\dots`$ and $`F_2F_2=\frac19a^2b^2+\dots`$, with ratio $`6/5`$.
For the last bound let $`a\ge b`$. $`F_2''(a)=2\,\mathrm{csch}^2(a)F_2(a)\ge0`$, so $`F_2`$ is convex and $`F_2(a)\le\frac12[F_2(a+b)+F_2(a-b)]`$. So $`-S\le F_2(b)\le F_1(b)=b`$.
(b) With the sign average, $`V_T=\frac T2E[-S(2|J_A|/T,2|J_B|/T)]`$. Insert (a) and use independence, $`\frac T2\cdot\frac65\cdot(\frac2T)^2=\frac{12}{5T}`$.
(c) $`\frac T2F_2(2x/T)\to x`$ locally uniformly in $`x\ge0`$, and $`|a|+|b|-\frac12(|a+b|+|a-b|)=\min(|a|,|b|)`$. Use Lemma 4 and dominated convergence with the bound $`\min(|J_A|,|J_B|)\le S_i`$.
(d) For the density of (S'), $`E\min(|J_A|,|J_B|)\propto r^{-2(D-4+\bar\eta)}r^{-\theta}`$ and $`E|J_A|\,E|J_B|\propto r^{-2(D-4+\bar\eta)}r^{-2\theta}`$.
(e) $`F_1(a)=a`$ is linear, so $`F_1(a+b)-F_1(a)-F_1(b)=0`$. ∎

**Reading.** At $`T=0`$ the loop part of the critical function, measured in units of the critical functions of its two arms, grows as $`r^\theta`$. This growth moves the upper critical dimension from 6 to 8 and produces the fixed point below 8. At any $`T\gt 0`$ it is cut off at $`12/(5T)`$. The cut is reached at $`r\sim T^{-1/\theta}`$. Unlike the splitting of Section 2, this concerns only the critical replicon function, and it is absent for the critical function of the RFIM.

## 4. The crossover function at tree level

**Lemma 5 (moment eigenvalues).** Consider a long chain with unit couplings $`|J|=1`$ and independent total side fields with a symmetric, smooth, positive density $`Q`$. Let $`\lambda`$ be the top eigenvalue and $`\psi`$ the eigenvector of the symmetric kernel $`Q(v-u)`$ on $`[-1,1]`$. Then the functions $`K_q`$ of the chain decay as $`\lambda_q^L`$ with

```math
\lambda_q=\lambda\big(1-\tfrac{aT}2H_{q-1}+O(T^2)\big),\qquad a=\frac{\psi(1)^2+\psi(-1)^2}{\int\psi^2}.
```

*Proof.* By Lemma 1 the field integral of $`c^q`$ along a chain is a product of $`q`$-th powers of the responses $`\hat u'`$. So $`K_q`$ is given by the powers of the operator $`(\mathcal T_q\phi)(u)=\int dh\,Q(h-u)\,\hat u'(h)^q\,\phi(\hat u(h))`$, where here $`\hat u(h)`$ and $`\hat u'(h)`$ are taken in the units of the fields. At $`T=0`$ the response is 1 for $`|h|\lt 1`$ and 0 otherwise, and $`\hat u(h)=h`$ inside. So $`\mathcal T_q`$ is the kernel $`Q`$ on $`[-1,1]`$ for every $`q`$. At small $`T`$ the response differs from the step only near $`h=\pm1`$, and $`\int(\hat u'^q-1_{|h|\lt 1})dh=TF_q(2/T)-2=-TH_{q-1}`$ up to exponentially small terms, half at each edge, by Lemma 3. First-order perturbation theory for the simple top eigenvalue gives $`\delta\lambda_q=-\frac T2H_{q-1}\sum_\pm\psi(\pm1)\int Q(\pm1-u)\psi(u)du/\int\psi^2`$, and $`\int Q(\pm1-u)\psi(u)du=\lambda\psi(\pm1)`$. ∎

On the Bethe lattice the density $`Q`$ also depends on $`T`$, but only at order $`T^2`$, because $`\hat u`$ changes by an amount of order $`T`$ on intervals of width of order $`T`$.

At $`T=0`$ the law of $`J`$ on a chain of length $`L`$ is, for large $`L`$, $`c\,\lambda^La^2L^2e^{-aL|J|}`$ for the nonzero part (Eq. 6 of the source in Fourier space, and Eq. 88 of arXiv:1308.2037, where $`a`$ is called $`\rho`$). So $`X_0=c\lambda^L`$, $`M_0/M_1=aL`$, and by Theorem 2(c)

```math
\frac{V_0}{X_0(A)X_0(B)}=\frac{aL_AL_B}{L_A+L_B}. \tag{3}
```

With $`r^2\sim L`$ this is $`r^{\theta}`$ with $`\theta=2`$. At $`T\gt 0`$ write $`R=V_T/(X(A)X(B))`$. By (2), $`R\le12/(5T)`$. By (3), $`R`$ starts as $`aL_AL_B/(L_A+L_B)`$. In the scaling limit $`T\to0`$, $`L\to\infty`$ the lengths and $`T`$ enter through $`J/T`$ with $`J\sim1/(aL)`$, so $`TR`$ is expected to be a function of $`aTL_A`$ and $`aTL_B`$. We do not prove this. It is supported by the numbers below, and it is not needed: the argument of Section 5 uses only the proved bound (2) and the $`T=0`$ limit (3). The check program computes $`TR`$. It starts with slope $`a/2`$ for equal arms (slope 0.2997 measured at $`T=0`$, and $`a/2=0.2976`$ from the formula of Lemma 5), and it saturates at the value $`12/5`$. The approach to a function of $`TL`$ has corrections of order $`T`$ (equal arms at $`TL=4`$: 1.263, 1.185, 1.147 for $`T=0.1,0.05,0.025`$, and unequal arms $`L/4`$ and $`L`$ at $`TL=8`$: 1.155, 1.016, 0.950 for $`T=0.2,0.1,0.05`$). The temperature enters the critical sector through $`TL=T\xi^2`$, which grows. So $`y_T=2`$ at leading order.

The plateau is exactly $`12/5`$ because for $`aTL\gg1`$ all $`J`$ are small against $`T`$ in the modes that survive, and there $`-S/(F_2F_2)\to6/5`$.

## 5. One loop at $`T\gt 0`$, the eigenvalue and the basin

Measure $`J`$ and $`T`$ in units in which $`a=1`$. In the one-loop calculation of the source only one diagram contributes to $`\chi_2`$: two cubic vertices joined by two arms. At $`T\gt 0`$ it is obtained in the same way, with the arms of Section 4. The legs factor out. After integration over the field at a site between two connections, $`\int dg\,F_q(2|J_{12}(g)|/T)=T\,F_q(2|J_1|/T)F_q(2|J_2|/T)`$, which follows from Lemma 1 and the chain rule for responses. The density of the vertex fields may be taken at zero, because all effective couplings are of order $`1/L`$ and $`T`$ is small. These are the approximations of Eq. 6 of the source. The part of the law of an arm with $`J=0`$ cancels the connected mass, as in Eq. 5, and $`S(a,0)=0`$. So for each $`q`$ the normalized function $`\hat\chi_q`$ satisfies

```math
\hat\chi_q(k)^{-1}=k^2+m_{0,q}^2+\frac g{2(4\pi)^{D/2}}\int\!\!\int dL_AdL_B\,\frac{V^{(q)}(L_A,L_B)}{(L_A+L_B)^{D/2}}\,e^{-k^2L_AL_B/(L_A+L_B)},\quad m_{0,q}^2=t+\tfrac T2H_{q-1}, \tag{4}
```

where $`V^{(q)}`$ is the quantity of Section 3 with $`F_q`$ in place of $`F_2`$.

**Check 1, $`T=0`$.** $`V=e^{-m^2(L_A+L_B)}L_AL_B/(L_A+L_B)`$. With $`m=1/\xi`$ defined from the $`k^2`$ term, $`\chi_2=m^{-2}(1+\frac u2(4\pi)^{-D/2}I_4)`$ with $`I_4=\int\int L_A^2L_B^2(L_A+L_B)^{-D/2-2}e^{-(L_A+L_B)}=\frac1{30}\Gamma(\frac\epsilon2)`$ and $`u=gm^{D-8}`$. This is Eq. 28 of the source.

**Check 2, first order in $`T`$.** By Theorem 1 and Lemma 4, applied to the arms, $`V^{(q)}=V_0-\frac T2H_{q-1}L_AL_Be^{-t(L_A+L_B)}+o(T)`$. So the coefficient of $`-\frac T2H_{q-1}`$ in $`\hat\chi_q(0)`$ is $`\hat\chi^2[1-\frac g2(4\pi)^{-D/2}\int\int L_AL_B(L_A+L_B)^{-D/2}e^{-t(L_A+L_B)}]`$. The integral gives $`I_2=\frac1{12}\Gamma(\frac\epsilon2)`$, and the result is $`m^{-4}(1+u(4\pi)^{-D/2}(I_4-I_2))`$. This is the published one-loop disconnected susceptibility (Eq. 30), as Theorem 1 requires. So (4) is a calculation at $`T\gt 0`$ that reproduces two independent published results. The check program also integrates (4) numerically at $`D=7`$ with the arms of the $`T=0`$ law: the $`k^2`$ term at $`T=0`$ gives $`I_4`$, and the term linear in $`T`$ gives $`2I_2`$ for $`q=2`$ and $`q=4`$.

**Eigenvalue to first order in $`\epsilon`$.** By Check 2 the relative size of the thermal term is $`T\,m^{-2}(1+u(4\pi)^{-D/2}(\frac12I_4-I_2))=T\,m^{-2}(1-\frac u{15}(4\pi)^{-D/2}\Gamma(\frac\epsilon2))`$. Here $`u\propto(m^2)^{-\epsilon/2}`$, $`\frac\epsilon2\Gamma(\frac\epsilon2)\to1`$, and $`\lambda_c=\frac{15}8(4\pi)^4\epsilon`$. The logarithmic derivative with respect to $`m^2`$ at the fixed point is $`-1+\frac1{15}\cdot\frac{15}8\epsilon=-1+\frac\epsilon8`$. So the renormalized temperature is $`T\xi^{2-\epsilon/4}`$. To all orders its exponent is $`\theta=2+\eta-\bar\eta`$ by Theorem 1 and (0), with the same factor $`H_{q-1}`$ for all $`q`$. So $`T`$ is a single scaling perturbation with this exponent. The term $`-\epsilon/4`$ is thus a consequence of the published $`T=0`$ results (Eqs. 28 and 30), carried over to $`T\gt 0`$ by Theorem 1. It is not an independent calculation in the critical sector.

**It acts on the critical sector.** In (4) with $`q=2`$ write $`V=e^{-m^2(L_A+L_B)}R`$, with $`m^2=t+\frac T2`$ the replicon mass. $`R`$ does not depend on $`t`$. So a shift of the critical field is already absorbed in $`m`$, and what remains is the change of $`R`$ from (3) to at most $`12/(5T)`$. Let $`Q=\partial\ln\chi_2/\partial\ln m^2`$, which is $`-1+\eta/2`$ at a fixed point. From (4),

```math
T=0:\quad Q+1=-\frac{g\,\Gamma(5-\frac D2)}{60(4\pi)^{D/2}}\,m^{D-8},\qquad T\gt 0,\ 6\lt D\lt 8:\quad|Q+1|\le\frac{g\,\Gamma(4-\frac D2)}{5(4\pi)^{D/2}}\,\frac{m^{D-6}}T .
```

(The second line uses $`\int\int L_AL_B(L_A+L_B)^{-D/2}m^2e^{-m^2(L_A+L_B)}=\frac16\Gamma(4-\frac D2)m^{D-6}`$.) At $`T=0`$ the loop grows as $`\xi^{8-D}`$ and is stopped only by the fixed point, where $`Q+1=-\epsilon/32`$, that is $`\eta=-\epsilon/16`$. At $`T\gt 0`$ it decays as $`\xi^{-(D-6)}`$ once $`T\xi^2\gg1`$. So an arbitrarily small $`T`$ changes the critical function itself at large scale. Temperature is relevant at the fixed point, with positive eigenvalue for small $`\epsilon`$.

**Inputs for the value.** The sign and the leading value 2 follow from Theorem 2 and the one-loop formula (4). The one-loop formula does not fix the $`O(\epsilon)`$ term in the critical sector, for the reason given in the next paragraph. The correction $`-\epsilon/4`$ is $`\theta`$ from the published $`T=0`$ exponents, which enters through the splitting of the moments (Theorem 1). That the argument of the crossover function in the critical sector is the same variable $`T\xi^\theta`$ beyond leading order follows from Theorem 2(d) and (2) for arms that contain loops, and this uses (S'), the scaling law of $`J`$ at $`T=0`$. No scaling assumption at $`T\gt 0`$ is made.

**First order at fixed $`\xi`$.** At one loop the term linear in $`T`$ of $`R`$ cancels: $`(1-\frac T2(L_A+L_B))e^{\frac T2(L_A+L_B)}=1+O(T^2)`$. This reflects $`1/\nu=\theta`$ at order $`\epsilon`$: in the function $`q=2`$ alone the linear term looks like a shift of the critical field. The dependence on $`T\xi^\theta`$ is then seen in the full function $`R`$ and not in its first derivative.

**The basin.** Take a critical branch $`H_c(T)`$ that ends at the $`T=0`$ critical point. For $`T\xi^\theta\ll1`$ the loop is that of the $`T=0`$ theory and the flow is near the fixed point. At $`\xi_T\sim T^{-1/\theta}`$ the coupling of the critical sector is still of order $`\epsilon`$. Beyond $`\xi_T`$ the loop is bounded by the ordinary cubic bubble with coupling $`\frac{12}{5T}g`$, by (2). For $`6\lt D\lt 8`$ this is irrelevant, and the dimensionless strength decays as $`(\xi/\xi_T)^{-(D-6)}`$ from a value of order $`\epsilon`$. So for small $`\epsilon`$ the branch flows to the Gaussian fixed point of the finite-temperature theory, with $`\nu=1/2`$, $`\eta=0`$. This fixed point is known to be stable for $`D\gt 6`$ with a finite basin (arXiv:1102.1675). Every point of the branch with $`T\gt 0`$ near the endpoint leaves the $`T=0`$ fixed point. Only the endpoint is in its basin. So the nearby branch is **not** in the same basin.

The matching at $`\xi_T`$ is heuristic. The flow is followed by the $`T=0`$ theory below $`\xi_T`$ and by the bound (2) above it, and the region around $`\xi_T`$ is not controlled beyond this bound. Three things are not done. The size of the Gaussian basin is not compared quantitatively with a coupling of order $`\epsilon`$. The other cubic couplings of the finite-temperature theory are not computed. The diagrams of $`\chi_3`$ at $`T\gt 0`$ are not computed. That the branch leaves the $`T=0`$ fixed point rests on the growth of $`T\xi^\theta`$ and the bound (2). That it arrives at the Gaussian fixed point rests also on this matching.

**Comparison with the RFIM.** There the splitting of the non-critical moments also depends on $`T\xi^\theta`$, but by Theorem 2(e) the loop part of the critical sector $`q=1`$ that is considered here vanishes at all $`T`$, and Lemma 5 gives $`\lambda_1=\lambda+O(T^2)`$. The mechanism that makes $`T`$ relevant in the spin glass is absent. This agrees with the accepted irrelevance of temperature in the RFIM. We do not compute its eigenvalue $`-\theta`$ here. One warning is needed. Formula (4) takes the density of the vertex fields as constant, which drops terms of relative order $`T`$. The zero found for $`q=1`$ is a statement about the kept term only. It does not mean that the RFIM has no one-loop correction: its known one-loop term comes from the dropped pieces.

**Crossover exponent.** $`\nu\theta=(\frac12+\frac\epsilon{16})(2-\frac\epsilon4)=1+O(\epsilon^2)`$. The $`T=0`$ behaviour is seen for $`t\gg T^{1/(\nu\theta)}`$.

**What is not covered.** The flow argument is perturbative in $`\epsilon`$, as is the fixed point. For $`D\le6`$ the bound (2) still removes the $`T=0`$ growth, but the finite-temperature cubic coupling is then itself relevant and the destination is unknown. The existence of a $`T\gt 0`$ transition is not shown.

## 6. Finite-temperature functions that tend to the two sectors

Case (G). Let $`p`$ be the Gaussian density of $`H_k`$ and $`\varphi(u,u')=p(u-v_{i,0})\,p(u'-v_{j,0})`$. Define $`W_{ij}=\frac34E[c_{ij}^2]-\frac{35}{32}E[c_{ij}^4]`$, $`\hat M_0=\frac{12}5W_{ij}/T^2`$, $`\hat M_1=\frac34E[c_{ij}^2]/T`$, and the $`T=0`$ quantities

```math
P_2(i,j|0)=E\int_{-|J_0|}^{|J_0|}\varphi(-\mathrm{sgn}(J_0)w,w)\,dw,\qquad N_0(i,j)=E\big[1_{J_0\neq0}\{\varphi(-J_0,|J_0|)+\varphi(J_0,-|J_0|)\}\big].
```

$`P_2(i,j|0)`$ is the source's connected function: the density in $`\Delta E`$ at $`\Delta E=0^+`$ for $`i`$ and $`j`$ to be in one soft cluster. $`N_0`$ is the $`P^{con}`$ mass, taken at the two corners of the region where the cluster exists. If all $`|J_{kl}|=1`$ and the coordination is at most $`z`$, then $`|J_0|,|v|\le z`$ by Lemma 4, and therefore

```math
2p(2z)^2M_1\le P_2\le2p(0)^2M_1,\qquad 2p(2z)^2M_0\le N_0\le2p(0)^2M_0 .\tag{5}
```

So $`P_2`$ and $`N_0`$ have the exponents of $`M_1`$ and $`M_0`$, with no factorization assumption.

**Theorem 3.** In case (G) on any finite connected graph, for even $`q\ge2`$,

```math
\frac{E[c_{ij}^q]}{a_qT}=P_2(i,j|0)-\frac T2H_{q-1}N_0(i,j)+o(T).
```

In particular $`\hat M_1\to P_2(i,j|0)`$ and $`\hat M_0\to N_0(i,j)`$ as $`T\to0`$.

*Proof.* $`H_i,H_j`$ are independent of $`(v_i,v_j,J)`$. So $`E[c^q]=E\int\int\varphi_T(u,u')c^qdu\,du'`$ with $`\varphi_T(u,u')=p(u-v_i)p(u'-v_j)`$. Write $`\beta(u')=s_{2|J|/T}(2u'/T)`$ and $`U_T(u')=T\hat u(u'/T)`$. By Lemma 1, with $`u=Ty-U_T(u')`$, the inner integral is $`T\beta^q\int\mathrm{sech}^{2q}(y)\varphi_T(Ty-U_T,u')dy`$. Expand in $`Ty`$. The first-order term vanishes because the kernel is even. The second-order term is at most $`C T^2`$. So the inner integral is $`T\beta^q[a_q g(u')+O(T^2)]`$ with $`g(u')=\varphi_T(-U_T(u'),u')`$. Since $`\int\beta^qdu'=TF_q(2|J|/T)\le2|J|`$ is bounded,

```math
\frac{E[c^q]}{a_qT}=E\int\beta g\,du'-E\int(\beta-\beta^q)g\,du'+O(T^2).
```

*Edge bound.* By Lemma 3(e), $`|\beta-1_{|u'|\lt |J|}|\le4e^{-2||u'|-|J||/T}`$. Hence $`\int|\beta-1_{|u'|\lt |J|}|\,||u'|-|J||\,du'\le4\cdot4\cdot(T/2)^2=4T^2`$. Also $`|g(x)-g(y)|\le C|x-y|`$, because $`|U_T'|=\beta\le1`$.
*First term.* By evenness and $`F_1(a)=a`$, $`\int_0^\infty(\beta-1_{u'\lt |J|})du'=0`$, and the same on the negative side. So $`g`$ may be replaced by $`g-g(\pm|J|)`$, and $`\int\beta g=\int_{-|J|}^{|J|}g+O(T^2)`$. For $`|u'|\le|J|`$, $`|U_T(u')-\mathrm{sgn}(J)u'|\le\int_0^{|u'|}(1-\beta)\le2Te^{-2(|J|-|u'|)/T}`$, whose integral is at most $`2T^2`$. So $`\int\beta g=\int_{-|J|}^{|J|}\varphi_T(-\mathrm{sgn}(J)w,w)dw+O(T^2)`$ with a uniform constant. This expression is Lipschitz in $`(J,v_i,v_j)`$, also across $`J=0`$, because $`J`$ is bounded in case (G) and $`\varphi`$ and its gradient are bounded. By Lemma 4 its average is $`P_2(i,j|0)+O(T^2)`$.
*Second term.* $`0\le\beta-\beta^q\le(q-1)\min(\beta,1-\beta)`$ is concentrated at the two edges in the same way. So the integral is $`\frac T2(F_1-F_q)(2|J|/T)\,[g(|J|)+g(-|J|)]+O(T^2)`$. Here $`(F_1-F_q)\le q-1`$, and $`|U_T(\pm|J|)\mp J|\le2T`$. If $`J_0\neq0`$ the factor tends to $`H_{q-1}`$ and $`g(\pm|J|)\to\varphi(\mp J_0,\pm|J_0|)`$. If $`J_0=0`$ the factor tends to 0. Dominated convergence gives $`\frac T2H_{q-1}N_0+o(T)`$.
The two limits follow with $`H_3-H_1=5/6`$: $`W/T=\frac T2\cdot\frac56N_0+o(T)`$. ∎

**Theorem 4 (three and more sites).** In case (G), for distinct sites $`i,j,k`$ on a finite connected graph,

```math
\lim_{T\to0}\frac{E[c_{ij}c_{jk}c_{ki}]}{a_3T}=P_3(i,j,k|0),
```

where $`P_3(i,j,k|0)`$ is the density in $`\Delta E`$ at $`0^+`$ for the three sites to be in one soft cluster. The same holds for a cycle of $`q`$ sites with $`a_q`$ and $`P_q`$.

*Proof.* Fix everything except $`H_i`$. Let $`\langle\cdot\rangle_\pm`$ be the average with $`\sigma_i=\pm1`$, $`R_j=(\langle\sigma_j\rangle_+-\langle\sigma_j\rangle_-)/2`$, and $`w`$ half the free-energy difference of the two sectors, so that $`m_i=\langle\sigma_i\rangle=\tanh((H_i+w)/T)`$. None of $`R_j,R_k,w`$ depends on $`H_i`$. Then $`c_{ij}=(1-m_i^2)R_j`$, $`c_{ki}=(1-m_i^2)R_k`$ and $`c_{jk}=\frac{1+m_i}2C_++\frac{1-m_i}2C_-+(1-m_i^2)R_jR_k`$, where $`C_\pm`$ is the covariance of $`\sigma_j,\sigma_k`$ at $`\sigma_i=\pm1`$. With $`y=(H_i+w)/T`$ the average over $`H_i`$ is $`T\int dy\,p(Ty-w)\,\mathrm{sech}^4(y)R_jR_kc_{jk}`$, and the integrand is at most $`p(0)\,\mathrm{sech}^4y`$. As $`T\to0`$, almost surely the constrained ground states are unique. So $`C_\pm\to0`$, $`w\to w_0`$, and $`R_j,R_k`$ tend to values in $`\{0,\pm1\}`$, nonzero exactly when $`j`$ and $`k`$ flip with $`i`$. By dominated convergence the average divided by $`T`$ tends to $`a_3E[p(-w_0)1\{j,k\text{ flip with }i\}]`$. At $`T=0`$ the excitation energy of $`i`$ is $`2|H_i+w_0|`$. So the last average is the density in $`\Delta E`$ at $`0^+`$, namely $`P_3(i,j,k|0)`$. For a cycle of $`q`$ sites the same steps give $`\mathrm{sech}^4(y)\,\mathrm{sech}^{2(q-2)}(y)=\mathrm{sech}^{2q}(y)`$, and every $`R`$ appears squared. ∎

**Case (U): uniform field and Gaussian couplings.** Here the averages are taken with a probe field. Theorem 1 covers this case and gives $`K_2/(2a_2T)\to M_1`$ and $`\frac65(K_2/a_2-K_4/a_4)/T^2\to M_0`$. For three sites add one probe field $`h`$ at $`i`$ and integrate over it. The proof of Theorem 4 gives

```math
\lim_{T\to0}\frac1{a_3T}E\int dh\,c_{ij}c_{jk}c_{ki}=P(j\text{ and }k\text{ flip when }\sigma_i\text{ is reversed}).
```

The only change is that $`\int dh\,p`$ is replaced by $`\int dh`$, and that the constrained ground states are almost surely unique by the argument of Lemma 4 for sets that do not contain $`i`$. So the dictionary below holds for the uniform-field model with these probe averages. For plain averages without probe fields it is proved only in case (G). Bimodal couplings in a uniform field are not covered by either case.

**Proposition 1 (limit of use of the estimators).** At every $`T\gt 0`$, $`\hat M_0/\hat M_1\le12/(5T)`$.

*Proof.* $`E[c^4]\ge0`$ gives $`W\le\frac34E[c^2]`$. ∎

So $`\hat M_0`$ can follow the disconnected sector only for $`r^\theta\lesssim1/T`$. This is a statement about the estimators. It holds for the RFIM too, and it is not used as an argument about the basin.

## 7. Dictionary

All sums run over the sites other than $`i`$. Write $`\chi_2(T)=\sum_jE[c_{ij}^2]`$ (the replicon susceptibility), $`\chi_3(T)=\sum_{jk}E[c_{ij}c_{jk}c_{ki}]`$ and $`\chi_W(T)=\sum_jW_{ij}`$.

| finite-$`T`$ combination | limit $`T\to0`$ | scaling in the window | gives |
|---|---|---|---|
| $`\chi_2/(a_2T)`$ and its correlation length | $`\sum_jP_2`$ | $`\xi^{2-\eta}`$, $`\xi\sim t^{-\nu}`$ | $`\nu,\eta`$ |
| $`\frac{12}5\chi_W/T^2`$ | $`\sum_jN_0`$ | $`\xi^{4-\bar\eta}`$ | $`\bar\eta`$ directly |
| $`\chi_W/(T\chi_2)`$ | ratio of the sectors | $`\xi^{\theta}`$ | $`\theta`$, without hyperscaling |
| $`T\chi_3^2/\chi_2^3`$ | $`T=0`$ ratio times a constant | $`\xi^{D-\theta}`$ for $`D\lt 8`$ | $`\theta`$ again, with the hyperscaling relation (Eqs. 15 to 19 of the source, which proposes this ratio) |
| $`\xi^{-D}\chi_W\chi_3^2/\chi_2^4`$ | renormalized coupling, Eq. 21 of the source | constant | test of the fixed point |

**What is proved and what is input.** The limits are Theorems 3 and 4, at fixed finite size. The scaling column is the $`T=0`$ scaling of the source. $`\bar\eta`$ is tested by $`\bar\eta=2+\eta-\theta`$ with the three exponents measured separately. All powers of $`T`$ cancel in the last row.

**Window.** The exponents can be read for $`\xi,L\ll T^{-1/\theta}`$, that is for $`t\gg T^{1/(\nu\theta)}`$, or from data taken at fixed $`TL^\theta`$. The size of the window follows from Sections 2 and 5. That all corrections form one function of $`T\xi^\theta`$ is the usual scaling hypothesis beyond the orders computed here. For $`\xi\to\infty`$ at fixed $`T\gt 0`$ these combinations do not give the $`T=0`$ exponents. For small $`\epsilon`$ they give the Gaussian ones. This differs from the expectation in the source that $`\nu`$, $`\eta`$ and $`\chi_3^2/\chi_2^3`$ measured on the $`T\gt 0`$ line have the $`T=0`$ exponents.

**Parameter-free test.** At small $`TL^\theta`$ the deviations of $`E[c^2]/(a_2T)`$ and $`E[c^4]/(a_4T)`$ from their common limit are in the ratio $`H_1:H_3=6:11`$ (Theorem 3).

**Number of replicas.** $`c^2`$ needs at most 4 replicas, $`c_{ij}c_{jk}c_{ki}`$ at most 6, and $`c^4`$ at most 8.

## 8. Relation to earlier work

- arXiv:2502.21089 gives the $`T=0`$ fixed point and states as "common folklore" that $`\theta\gt 0`$ makes temperature irrelevant. It says that "Apparently there are no finite temperature correlations that tend to the disconnected zero-temperature correlations". Theorem 3 gives one.
- arXiv:2602.03488 (Sec. V) calls it "a crucial point" whether the fixed point is attractive on the finite-temperature critical line.
- arXiv:2103.17080 asks if temperature is irrelevant. Its supplement shows that the three eigenvalues merge at $`T=0`$, that only the replicon is critical at $`T\gt 0`$, that the limits do not commute, and that the $`T\gt 0`$ loop of the highly connected model has the usual form. It contains the constants 2, 8/3, 46/15, which are integrals of the same kind as $`H_{q-1}`$. It gives no eigenvalue for $`T`$ and no crossover at small $`T`$.
- arXiv:1308.2037 treats the RFIM on the Bethe lattice. It has the $`T=0`$ law of the effective coupling on a chain (Eqs. 87 and 88), the number of pairs with nonzero coupling that is linear in the distance (Eq. 91), the spectrum of moments at $`T\gt 0`$, and the gauge map to the $`\pm J`$ spin glass in a field. So the tree-level input (3) and the linear growth of $`M_0/M_1`$ are known from there. We found no expansion of the moment spectrum in $`T`$ with harmonic numbers, no field-integrated identity and no loop term in the parts read.
- arXiv:1102.1675 gives the stability and the finite basin of the Gaussian fixed point for $`D\gt 6`$.
- Public issue #6108 assumed that energies grow and wrote $`y_T=-\theta`$.
- Public issue #7540 noted $`\xi_T\sim T^{-1/\theta}`$ as a heuristic estimate for a thermal window, and kept $`y_T\lt 0`$ as an assumption.
- Public issue #18661 gave the first finite-temperature estimator of the disconnected density, from the product of the four pair probabilities minus one-site terms. It isolates $`J_0=0`$. The function $`W`$ isolates $`J_0\neq0`$, uses connected functions only and needs no subtraction of one-site terms. That issue states that it does not settle the relevance of temperature or the basin.
- New here: Lemma 2, Theorem 1, Theorem 2 with the sharp constant, the one-loop formula (4) at $`T\gt 0`$, the sign and value of $`y_T`$ and the exit from the basin, and the function $`W`$.
