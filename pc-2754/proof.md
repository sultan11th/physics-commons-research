# Wigner time delay for partly coupled GOE blocks: limit law, failure of the rescaled form, tail

## 0. Model, units, results

### 0.1 Model in scaled units

Fix $`m=J_{max}\ge 1`$, $`d_j=2j+1`$, $`G=\sum_{j\le m}d_j=(m+1)^2`$. All energies are multiplied by $`\rho_0`$, so block 0 has local density 1 at the
spectrum center. Block $`j`$ has size $`N_j=d_jn`$. The scaled Hamiltonian is $`H=\oplus_jA_j+V`$.

- $`A_j`$ is GOE with off-diagonal variance $`\alpha_j=n/(\pi^2d_j)`$ and diagonal variance $`2\alpha_j`$. Its density is proportional to $`\exp(-\mathrm{Tr}A_j^2/(4\alpha_j))`$. The
  semicircle radius is $`2n/\pi`$ for each block, and the local density at 0 is $`d_j`$.
- $`V`$ joins only blocks $`j`$ and $`j+1`$. The entries are independent $`N(0,s_j^2)`$ with $`s_j^2=\frac{\Omega^2}{16}\cdot\frac{1/d_j+1/d_{j+1}}{4/3}`$. In particular
  $`s_0=\Omega/4`$, which is the definition $`\Omega=(\rho_0+\rho_1)\,\mathrm{rms}`$ in the statement, since $`\rho_0+\rho_1=4\rho_0`$.
- The scaled channel vector $`\omega=\sqrt{\rho_0}\,w`$ lives in block 0 with independent $`N(0,v)`$ entries, $`v=2\kappa/\pi`$. The stated variance $`1/(2\pi\rho_0)`$ is $`\kappa=1/4`$. The proof holds
  for every $`\kappa\gt 0`$.
- $`K(e)=\frac12\omega^T(H-e)^{-1}\omega`$, which is $`-\frac12w^T(E-H)^{-1}w`$ at $`E=e/\rho_0`$. With $`S=(1+iK)/(1-iK)`$ and $`t_H=2\pi\hbar\rho_0`$,

```math
\frac{\tau}{t_H}=\frac{1}{\pi}\,\frac{K'(e)}{1+K(e)^2}.
```

"Near the spectrum center" means that $`e`$ is fixed while $`n\to\infty`$. The parameters $`m,\Omega,\kappa`$ are fixed unless said otherwise.

For an eigenpair $`(E_k,\psi_k)`$ of $`H`$ write $`p_{k,j}=|P_j\psi_k|^2`$ for its weight in block $`j`$. Put $`u(\theta)=\kappa/(\cos^2\theta+\kappa^2\sin^2\theta)`$.

### 0.2 Theorem

Let $`0\lt \Omega\lt \infty`$.

1. **Limit law.** The levels of $`H`$ near 0, marked by their block weights, converge in law as $`n\to\infty`$ to a stationary point process. Let $`\Lambda(d\vec p)`$ be the
   number of its levels per unit length with weight vector in $`d\vec p`$. Then $`\Lambda(1)=G`$ and $`\int p_0\,d\Lambda=1`$. For each fixed $`e`$ the pair $`(\arg S,\tau)`$ converges in law, and

```math
\tau/t_H\to\frac{u(\theta)}{p^*\,\chi_3^2},\qquad \mathrm{law}(p^*)=p_0\,\Lambda(d\vec p).
```

   The three factors are independent, $`\theta`$ is uniform on $`(-\pi/2,\pi/2)`$ and equals $`\arctan(K/\kappa)`$, and $`\chi^2_3`$ is chi-square with 3 degrees of freedom. With $`P_0`$ the uncoupled limit density
   (the case $`p^*=1`$), the limit density is $`P_\Omega(\tau)=E[p^*P_0(p^*\tau)]`$.
2. **Weight law.** $`\Lambda`$ has a density on the simplex that is bounded by $`C_k(\min_jp_j)^k`$ for every $`k`$. So $`p^*`$ has a bounded density on $`(0,1)`$, and all its negative moments are finite. Moreover
   $`P(|p^*-1/G|\gt \delta)\le C_\delta e^{-c_\delta\Omega^2}`$ for $`\Omega\ge1`$.
3. **No rescaling.** There is no $`c\gt 0`$ with $`P_\Omega(\tau)=P_0(\tau/c)/c`$. The number $`\Delta(\Omega)=\inf_c\sup_\tau|F_\Omega(\tau)-F_0(\tau/c)|`$, with $`F`$ the distribution functions, is positive, and
   the same distance computed at block size $`n`$ converges to $`\Delta(\Omega)`$. So the failure is not a finite-size effect.
4. **Mean and tail.** The mean of the limit law is $`Gt_H`$. The tail is $`P_\Omega(\tau)\sim T(\Omega)\,C_0\,\tau^{-5/2}`$ where $`P_0(\tau)\sim C_0\tau^{-5/2}`$ (in units of $`t_H`$, $`C_0=E[u(\theta)^{3/2}]/\sqrt{2\pi}`$) and

```math
T(\Omega)=E[(p^*)^{-3/2}]=\int p_0^{-1/2}d\Lambda,\qquad G^{3/2}\lt T(\Omega)\lt \infty .
```

   The order of limits is $`n\to\infty`$ first and $`\tau\to\infty`$ second. The statement concerns the density of the limit law. That the two limits can be exchanged is not proved.
5. **Limits of the coupling.** As $`\Omega\to0`$, $`P_\Omega\to P_0`$ weakly, but $`T(\Omega)\to\infty`$ and the mean stays $`Gt_H`$. As $`\Omega\to\infty`$, $`P_\Omega\to P_0(\cdot/G)/G`$ weakly and
   $`T(\Omega)\to G^{3/2}`$.

**What was known.** The relation between one-channel delay times and eigenfunction intensities is Eqs. (11) and (61) of Ossipov and Fyodorov, arXiv:cond-mat/0411576, derived in the
physics literature under stated assumptions. Inserting the intensity $`p_0g^2`$ gives the formula of item 1. New here are the proof for this block model, items 2, 3 and 5, and the strict tail statement in item 4.

### 0.3 Results from the literature that are used

- (T1) $`\mathrm{even}(GOE_n\cup GOE_{n+1})=GUE_n`$ for independent spectra (Forrester and Rains, arXiv:solv-int/9907008, Theorem 5.2).
- (T2) Fixed-energy universality for $`V_0+\sqrt tW`$ with $`V_0`$ deterministic and regular (Landon, Sosoe and Yau, arXiv:1609.09011, Theorem 2.2).
- (T3) The number of points of a determinantal process in a bounded set is a sum of independent Bernoulli variables (Hough, Krishnapur, Peres and Virág, arXiv:math/0503110, Theorem 7). The GUE is such a process.
- (T4) The GOE spectrum, seen at a fixed number of level spacings from the center and scaled by its local density, converges in law to a translation invariant point process Sine$`_1`$ (Valkó and Virág, arXiv:0712.2000, Theorem 1 with $`\beta=1`$).
- (T5) For a smooth function $`f`$ of independent standard Gaussians, $`\|f-Ef\|_r\le C_r\|\,|\nabla f|\,\|_r`$ for $`r\ge1`$. This is Pisier's inequality, stated as Eq. (11) in Adamczak and Wolff, arXiv:1304.1826, with $`\Phi(x)=|x|^r`$.
- (T6) For a polynomial $`Q`$ of degree $`D`$ in independent Gaussians, $`\|Q\|_4\le3^{D/2}\|Q\|_2`$ (Kane, arXiv:1204.0543, Lemma 3 with $`t=4`$). By Hölder $`\|Q\|_2\le\|Q\|_1^{1/3}\|Q\|_4^{2/3}`$, hence $`\|Q\|_2\le3^D\|Q\|_1`$.

Two elementary facts are also used.

- (E1) Let $`S`$ be a sum of independent centered variables that are bounded by 1 in modulus, with total variance $`\sigma^2`$. Then $`\|S\|_r\le C_r(1+\sigma^2)^{1/2}`$. Indeed $`e^x\le1+x+x^2`$ for $`|x|\le1`$ gives $`Ee^{\pm\theta S}\le e^{\theta^2\sigma^2}`$ for
  $`0\le\theta\le1`$. With $`\theta=(1+\sigma^2)^{-1/2}`$ we get $`Ee^{\theta|S|}\le2e`$, which bounds all moments of $`\theta|S|`$.
- (E2) Let $`f_n`$ be sums $`\sum_k\mu_{n,k}/(x_{n,k}-z)`$ with $`\mu_{n,k}\ge0`$ that converge locally uniformly on the upper half-plane to $`f`$. Then the measures $`\mu_n=\sum_k\mu_{n,k}\delta_{x_{n,k}}`$ converge vaguely to a measure $`\mu`$ with $`\mathrm{Im}f(x+iy)=by+\int\frac{y\,\mu(dx')}{(x-x')^2+y^2}`$,
  $`b\ge0`$. Indeed $`\int\mu_n(dx')/(1+x'^2)=\mathrm{Im}f_n(i)`$ is bounded, so vague limit points exist. For $`|x'|\gt R`$ the Poisson kernel at $`x+iy`$ is $`y(1+O(1/R))/(1+x'^2)`$, so the mass that escapes to infinity contributes a term $`by`$. The representation determines $`\mu`$ (Stieltjes inversion), so there is one limit point.

Notation: $`C`$ is a constant that depends on $`m,\Omega,\kappa`$ and on named parameters, never on $`n`$ or $`M`$. $`\|\cdot\|_r`$ is the $`L^r`$ norm. $`\mathcal N(I)`$ is a number of eigenvalues in $`I`$.

## 1. One GOE block

Let $`A`$ be one of the $`A_j`$, and for real $`x\ne0`$ let $`A_x=A_0-\omega\omega^T/(2x)`$.

**Lemma 1 (counts).** (a) $`E\mathcal N_A(I)\le C|I|+C`$ and $`\|\mathcal N_A(I)-E\mathcal N_A(I)\|_r\le C_r(1+|I|)^{1/2}`$ for every interval $`I`$. (b) There are $`c,\delta\gt 0`$ with $`E\mathcal N_A(-s,s)\ge cs-C`$ for $`s\le\delta n`$.
(c) For every half-line, the counts of $`A_x`$ and $`A_0`$ differ by at most 1.

*Proof.* Let $`K_N`$ be the kernel of the GUE with weight $`e^{-x^2}`$ and $`\varphi_k`$ the Hermite functions. Then $`\frac{d}{dx}K_N(x,x)=-\sqrt{2N}\varphi_N\varphi_{N-1}`$, so by Cauchy-Schwarz
$`K_N(x,x)\le\sqrt{2N}\int|\varphi_N\varphi_{N-1}|\le\sqrt{2N}`$. In our units ($`\lambda=\sqrt{2\alpha}\,x`$ with $`N=dn`$) the GUE density is at most $`\sqrt{N/\alpha}=\pi d`$. The GUE count $`\mathcal N_U`$ is a sum of
independent Bernoulli variables (T3) with mean at most $`\pi d|I|`$, so its centered $`L^r`$ norm is at most $`C_r(1+|I|)^{1/2}`$ by (E1). By (T1), $`\mathcal N_1+\mathcal N_2=2\mathcal N_U+O(1)`$, where $`\mathcal N_1,\mathcal N_2`$ are independent counts of
$`GOE_N`$ and $`GOE_{N+1}`$ with the same entry variances. By Jensen (average over $`\mathcal N_2`$), $`\|\mathcal N_1-E\mathcal N_1\|_r\le\|\mathcal N_1+\mathcal N_2-E(\mathcal N_1+\mathcal N_2)\|_r`$, which gives the second part of (a). By interlacing of $`GOE_{N+1}`$ with its minor $`GOE_N`$, $`|E\mathcal N_1-E\mathcal N_2|\le1`$, so
$`E\mathcal N_1=E\mathcal N_U+O(1)`$. This gives the first part of (a).

For (b) we need a lower bound for $`K_N(x,x)`$ near 0. First, $`\varphi_{2l}(0)^2=\frac{(2l)!}{\sqrt\pi\,4^l\,l!^2}=\frac{1+o(1)}{\pi\sqrt l}`$ and $`\varphi_{2l+1}(0)=0`$, so $`K_N(0,0)=\frac{\sqrt{2N}}\pi(1+o(1))`$. Second, let $`k\in\{N-1,N\}`$, $`q=2k+1-x^2`$ and
$`S=\varphi_k^2+\varphi_k'^2/q`$. From $`\varphi_k''=-q\varphi_k`$ we get $`S'=2x\varphi_k'^2/q^2`$, so $`|S'|\le2|x|S/q`$, and $`S(x)\le eS(0)`$ for $`|x|\le\sqrt N/2`$. As $`\varphi_k'(0)=\sqrt{2k}\,\varphi_{k-1}(0)`$, $`S(0)\le C/\sqrt N`$. So

```math
\Big|\frac d{dx}K_N(x,x)\Big|=\sqrt{2N}\,|\varphi_N\varphi_{N-1}|\le C\quad(|x|\le\sqrt N/2),\qquad\sup_{|x|\le\epsilon_N\sqrt N}\Big|\frac{K_N(x,x)}{\sqrt{2N}}-\frac1\pi\Big|\to0\ \text{ if }\epsilon_N\to0.\tag{1.1}
```

In particular $`K_N(x,x)\ge c\sqrt N`$ for $`|x|\le\delta_0\sqrt N`$. In our units this is a density of at least $`c`$ on $`|\lambda|\le\delta n`$, and (b) follows. (c) is interlacing for a rank-one
perturbation of fixed sign. $`\square`$

**Admissible spectra.** Let $`D=\oplus_jD_j`$ be random real diagonal, the $`D_j`$ independent, with entries $`\lambda_i`$. For $`M\ge1`$ call an index near if $`|\lambda_i|\le M`$ and far otherwise. Put

```math
S_{j,M}=\sum_{i\in j,\,far}\frac1{\lambda_i},\quad Q_{j,M}=\sum_{i\in j,\,far}\frac1{\lambda_i^2},\quad X^0_c(z)=\sum_{i\in c}\frac1{\lambda_i-z},
```

where $`c`$ is a class, that is, the near or the far part of a block. Call the sequence $`D=D^{(n)}`$ admissible if

- (i) the point process of the entries of $`D_j`$ converges in law to Sine$`_1`$ with density $`d_j`$,
- (ii) for each $`r`$, uniformly in $`n`$, $`M\ge1`$, $`\eta\ge1`$: $`\|S_{j,M}\|_r\le C_rM^{-1/2}`$, $`\|Q_{j,M}\|_r\le C_rM^{-1}`$, $`\|X^0_c(i\eta)\|_r\le C_r`$.

**Lemma 2.** The following are admissible: (a) the spectra of $`A_0,\dots,A_m`$, (b) the same shifted by a fixed $`e`$, (c) the same with $`A_0`$ replaced by $`A_x`$.

*Proof of (ii).* Let $`\Delta_M(s)=\mathcal N(M,s]-\mathcal N[-s,-M)`$. For an odd $`C^1`$ function $`g`$ that vanishes at infinity, $`\sum_{far}g(\lambda_i)=\int_M^\infty(-g'(s))\Delta_M(s)\,ds`$. The mean of $`\Delta_M(s)`$ is 0 for $`A_j`$ by the
symmetry $`A_j\to-A_j`$. It is bounded by $`C`$ after a shift by $`e`$, because the mean density is bounded up to the additive $`C`$ of Lemma 1(a). It changes by at most 2 in case (c). So $`\|\Delta_M(s)\|_r\le C_r(1+s)^{1/2}`$ in all cases. With $`g(s)=1/s`$ this gives
$`\|S_{j,M}\|_r\le C\int_M^\infty s^{-3/2}ds`$. With $`g(s)=s/(s^2+\eta^2)`$, $`|g'|\le1/(s^2+\eta^2)`$, and the real part of the far sum $`X^0_c(i\eta)`$ is bounded in $`L^r`$. The same formula from 0 bounds the full
real sum, hence the near one. $`Q_{j,M}`$ and the imaginary parts are sums of positive terms, bounded by summing Lemma 1(a) over unit intervals.

*Proof of (i).* (a) and (b) are (T4), since a shift by $`e`$ is a shift of the reference point by a fixed number of spacings, and the local density at 0 is $`d_j`$ by (1.1). For (c) write $`A_0=\sqrt{1-t}A'+\sqrt tA''`$ with independent copies and $`t=N^{-1/2}`$, $`N=n`$. We use units in which the semicircle
radius is 2, that is $`\lambda=(n/\pi)u`$. Let $`V_0=\sqrt{1-t}A'-\omega\omega^T/(2x)`$ in these units. It is independent of $`A''`$, and we may diagonalize it since the law of $`A''`$ is invariant.

*Regularity.* (T2) asks for $`c\le\mathrm{Im}\,m_{V_0}(E+i\eta)\le C`$ for $`|E|\le N^{-1/8}`$, $`N^{-3/4}\le\eta\le10`$, and for $`\|V_0\|\le N^{C}`$. For $`\sqrt{1-t}A'`$ consider first the mean of $`\mathrm{Im}\,m`$. Replacing $`E\mathcal N_1`$ by $`E\mathcal N_U`$ costs $`O(1/(N\eta))`$ after an integration by parts,
and the GUE part lies between two positive constants, because the GUE density is bounded above everywhere and below on a fixed interval around 0 by Lemma 1. The fluctuation at one point has $`L^r`$ norm at most $`C_r(N\eta)^{-1/2}`$ by Lemma 1(a), and a grid of $`N^C`$ points
suffices since $`m`$ is Lipschitz with constant $`\eta^{-2}`$. The rank-one term changes $`m`$ by at most $`\pi/(N\eta)\le CN^{-1/4}`$. The norm bound holds with probability tending to 1 by Markov's inequality for $`\mathrm{Tr}V_0^2`$. So there are fixed constants with $`P(V_0\text{ is regular with these constants})\to1`$. The times allowed in (T2) are
$`N^{-3/4+\sigma}\le t\le N^{-1/4-\sigma}`$, which contains $`N^{-1/2}`$.

*Local density.* Let $`m_{fc}`$ be the solution of $`m_{fc}=m_{V_0}(z')`$, $`z'=i\eta+tm_{fc}`$, in the limit $`\eta\downarrow0`$. Taking imaginary parts for $`\eta\gt 0`$ and then the limit gives $`t\cdot\frac1N\sum_i|V_i-z'|^{-2}\le1`$, so $`|m_{fc}|\le t^{-1/2}`$ and $`|z'|\le t^{1/2}=N^{-1/4}`$. Put $`y=\mathrm{Im}z'`$ and $`g=N^{-3/4}`$. The function
$`\mathrm{Im}\,m_{V_0}(x'+iy)/y`$ decreases in $`y`$, so $`y\lt g`$ would give $`1\ge t\,\mathrm{Im}\,m_{V_0}(z')/y\ge ct/g=cN^{1/4}`$, which is false for large $`N`$. So $`z'`$ lies in the regular region and $`ct\le y\le Ct`$. Now $`\mathrm{Im}\,m_{V_0}(z')`$ is a Poisson average, at a scale $`y\to0`$ around a point that tends to 0, of a counting measure whose mean has by
(1.1) a density close to $`1/\pi`$ near 0. With the fluctuation bound above, $`\mathrm{Im}\,m_{V_0}(z')\to1`$ in probability, so $`\rho_{fc,t}(0)\to1/\pi=\rho_{sc}(0)`$ in probability.

*Conditional use of (T2).* (T2) is stated for a deterministic sequence, with a constant that could depend on it. This does not matter. Fix $`k`$ and a test function $`O`$, and let $`\mathcal R_N`$ be the set of diagonal matrices of size $`N`$ that are regular with the fixed constants above. Let $`a_N`$ be the supremum over $`V\in\mathcal R_N`$ of the left side of the estimate in (T2).
Choose $`V^{(N)}\in\mathcal R_N`$ whose value is at least $`a_N/2`$ (or at least 1 if $`a_N=\infty`$). This is one deterministic regular sequence, so (T2) shows that its values tend to 0, hence $`a_N\to0`$. So the bound holds uniformly on $`\mathcal R_N`$, and it applies conditionally on $`(A',\omega)`$ on an event of probability tending to 1.

*Conclusion.* So all factorial moment measures of the spectrum of $`A_x`$ near 0, tested against smooth functions, have the same limits as those of the GOE, first conditionally on $`(A',\omega)`$ and with limits that do not depend on the condition. For the GOE these limits are the factorial moments of Sine$`_1`$, by (T4) and the uniform moment bounds of Lemma 1(a).
By (T1) and (T3) a count of Sine$`_1`$ in a bounded interval is at most $`2S+C`$ with $`S`$ a sum of independent Bernoulli variables of bounded mean, so it has exponential moments of all orders, and the factorial moments determine the law. Hence the spectrum of $`A_x`$ converges in law to Sine$`_1`$. $`\square`$

**Lemma 3 (channel vector in the eigenbasis of $`A_x`$).** Let $`\lambda_i`$ be the eigenvalues of $`A_x`$ and $`\omega_i`$ the components of $`\omega`$ in its eigenbasis. (a) Given $`(\lambda_i,|\omega_i|)_i`$ the signs of the $`\omega_i`$ are independent and
uniform. (b) For fixed $`M_0`$, given the $`\lambda_i`$, the law of $`(\omega_i)_{|\lambda_i|\le M_0}`$ approaches in total variation, in probability, the law of independent $`N(0,v_x)`$ variables, with

```math
v_x=\frac{v}{1+\kappa^2/x^2}.
```

(c) $`\sup_nP\big(\sum_{|\lambda_i|\gt M}\omega_i^2/\lambda_i^2\gt \varepsilon\big)\to0`$ as $`M\to\infty`$, for each $`\varepsilon\gt 0`$.

*Proof.* The map $`(A_0,\omega)\to(A_x,\omega)`$ has Jacobian 1 and $`\mathrm{Tr}A_0^2=\mathrm{Tr}A_x^2+\omega^TA_x\omega/x+|\omega|^4/(4x^2)`$. So, given $`A_x`$, the density of $`\omega`$ is proportional to

```math
\exp\Big(-\sum_i\omega_i^2\Big[\frac{\lambda_i}{4\alpha_0x}+\frac1{2v}\Big]-\frac{|\omega|^4}{16x^2\alpha_0}\Big).
```

This depends only on the $`\omega_i^2`$, which is (a). Let $`T`$ be the sum of $`\omega_i^2`$ over $`|\lambda_i|\gt M_0`$. Given $`T`$ and the $`\lambda_i`$, the near components have density proportional to
$`\exp(-\sum\omega_i^2[\frac{\lambda_i}{4\alpha_0x}+\frac1{2v}+\frac{T}{8x^2\alpha_0}]-\frac{(\sum\omega_i^2)^2}{16x^2\alpha_0})`$. The bracket is at least $`1/(2v)-o(1)`$ and the number of near components is tight, so the near part of $`|\omega|^2`$ is tight. Unconditionally $`|\omega|^2/n\to v`$ in
probability, hence $`T/n\to v`$. As $`\alpha_0=n/\pi^2`$, the bracket tends to $`\frac1{2v}+\frac{\pi^2v}{8x^2}=\frac1{2v}\big(1+\frac{\pi^2v^2}{4x^2}\big)=\frac1{2v}(1+\kappa^2/x^2)`$, and the quartic term tends to 0. This is (b).

(c) Let $`k(z)=\frac12\omega^T(A_0-z)^{-1}\omega`$ and $`F(z)=\omega^T(A_x-z)^{-1}\omega=2xk/(x-k)`$ (rank-one formula). Then $`\mathrm{Im}F=2x^2\mathrm{Im}k/|x-k|^2\le2x^2/\mathrm{Im}k`$. In the eigenbasis of $`A_0`$ the components of $`\omega`$ are $`N(0,v)`$, so
$`\mathrm{Im}\,k(is)\ge\frac1{4s}\sum_{|\lambda_i(A_0)|\le s}\omega_i'^2`$, which is $`v/(4s)`$ times a chi-square variable with $`\mathcal N_{A_0}(-s,s)`$ degrees of freedom. By Lemma 1 the number of degrees is at least $`c's`$ with probability at least $`1-C/s`$, and then the chi-square variable is at least
$`c's/2`$ with probability at least $`1-e^{-cs}`$, for $`C\le s\le\delta n`$. So with probability at least $`1-C/M`$, $`\mathrm{Im}\,k(is)\ge c''`$ at all dyadic multiples $`s=2^lM\le\delta n`$. On this event
$`\sum_{|\lambda_i|\le s}\omega_i^2\le2s\,\mathrm{Im}F(is)\le Cs`$ (with $`\lambda_i,\omega_i`$ for $`A_x`$), and summing over dyadic shells bounds the sum over $`M\lt |\lambda_i|\le\delta n/2`$ by $`C\sum_l(2^lM)^{-1}\le C/M`$. The rest is at most
$`|\omega|^2/(\delta n/2)^2`$, which tends to 0. If $`\delta n/2\le M`$, the whole sum is at most $`|\omega|^2/M^2`$, which is $`O(n/M^2)=O(1/M)`$ in probability. $`\square`$

## 2. Resolvent bounds for coupled blocks

Let $`D`$ be deterministic diagonal with near and far classes, and $`H=D+V`$ where the entries $`V_{ab}=V_{ba}`$, $`a,b`$ in adjacent blocks, are independent $`N(0,s_{ab}^2)`$. Here $`s_{ab}`$ depends only on the classes of $`a`$ and $`b`$, and
$`s_{ab}\le s_*`$. $`E_V`$ is the expectation over $`V`$. $`G(z)=(H-z)^{-1}`$, $`X_c(z)=\mathrm{Tr}P_cG(z)`$, $`\eta=\mathrm{Im}z`$. We use the Ward identity $`\sum_b|G_{ab}|^2=\mathrm{Im}G_{aa}/\eta`$, so $`\|P_cG\|_{HS}^2=\mathrm{Im}X_c/\eta`$. Let

```math
\eta_*=\min\{2^k:k\ge0,\ 2^k\ge c_1(1+\textstyle\sum_c|X_c^0(i2^k)|)\}.
```

It is a function of $`D`$. For admissible $`D`$, $`P(\eta_*\gt 2^k)\le P(1+\sum_c|X^0_c(i2^k)|\gt 2^k/c_1)\le C_r2^{-kr}`$ for each $`r`$, so all moments of $`\eta_*`$ are bounded uniformly in $`n`$ and $`M`$.

**Lemma 4.** For a suitable $`c_1(s_*)`$, for each compact $`Z\subset\{\mathrm{Im}z\gt 0\}`$ and each $`r`$: $`E_V|X_c(z)|^r\le C(1+\eta_*)^{2r}`$ for $`z\in Z`$.

*Proof.* Let $`H_t=D+\sqrt tV`$, $`0\le t\le1`$. For smooth $`f`$, $`\frac{d}{dt}E_Vf(H_t)=\frac12\sum_{\{a,b\}}s_{ab}^2E_V\partial_{ab}^2f`$, where $`\partial_{ab}`$ changes $`H_{ab}=H_{ba}`$. With $`Y=GP_cG`$,

```math
\partial_{ab}X_c=-2Y_{ab},\qquad\partial^2_{ab}X_c=2(G_{aa}Y_{bb}+G_{bb}Y_{aa}+2G_{ab}Y_{ab}).\tag{2.1}
```

By the Ward identity $`\sum_a|Y_{aa}|\le\mathrm{Im}X_c/\eta`$ and $`\|Y\|_{HS}\le\mathrm{Im}X_c/\eta`$. Summing (2.1) over pairs of classes, at $`z=i\eta`$ with $`\eta\ge1`$,

```math
\Big|\frac{d}{dt}E_VX_c\Big|\le\frac C\eta E_V\Big[\mathrm{Im}X_c\Big(\sum_{c'}|X_{c'}|+\big(\sum_{c'}\mathrm{Im}X_{c'}/\eta\big)^{1/2}\Big)\Big]\le\frac C\eta E_V\Big(1+\sum_{c'}|X_{c'}|\Big)^2 .
```

By (2.1) and $`\|GP_cG\|_{HS}\le\eta^{-1}\|P_cG\|_{HS}`$ the squared gradient of $`X_c`$ is at most $`C\eta^{-3}\mathrm{Im}X_c`$. By (T5) with $`r=2`$, $`E_V|X_c-E_VX_c|^2\le C\eta^{-3}E_V\mathrm{Im}X_c`$. So $`y(t)=\sum_c|E_VX_c(i\eta)|`$ satisfies
$`|E_VX_c(t)-X_c^0|\le C\eta^{-1}\int_0^t(1+y)^2`$, and $`1+y(t)\le2(1+y(0))`$ if $`\eta\ge c_1(1+y(0))`$ with $`c_1`$ large (compare with $`u'=au^2`$, $`au(0)\le1/2`$). This holds at $`\eta=\eta_*`$. The inequality (T5) gives
$`\|X_c\|_r\le|E_VX_c|+C_r\eta^{-3/2}\|\mathrm{Im}X_c\|_{r/2}^{1/2}`$, hence $`\|X_c(i\eta_*)\|_r\le C_r(1+\eta_*)`$ (these norms are finite, since $`|X_c|\le(\sum N_j)/\eta`$).

For $`z\in Z`$: $`\eta\,\mathrm{Im}X_c(i\eta)`$ is nondecreasing in $`\eta`$, so $`\mathrm{Im}X_c(z)\le C\,\mathrm{Im}X_c(i)\le C\eta_*\mathrm{Im}X_c(i\eta_*)`$. By Cauchy-Schwarz
$`|X_c(z)-X_c(i\eta_*)|\le|z-i\eta_*|(\mathrm{Im}X_c(z)\,\mathrm{Im}X_c(i\eta_*)/(\eta\,\eta_*))^{1/2}\le C(1+\eta_*)\mathrm{Im}X_c(i\eta_*)`$. $`\square`$

The number of levels in a bounded window $`W`$ is at most $`C\sum_c\mathrm{Im}X_c(i)`$. So for admissible $`D`$ all moments of $`\mathcal N_H(W)`$ are bounded uniformly in $`n`$.

**Lemma 5 (rows).** For $`z\in Z`$ and $`\lambda_i\ne0`$: $`E_V|G_{ii}(z)-1/\lambda_i|\le C(1+\eta_*)^4/\lambda_i^2`$. In particular $`E_V\mathrm{Im}G_{ii}(z)\le C(1+\eta_*)^4/\lambda_i^2`$.

*Proof.* Let $`G^{(i)}`$ be the resolvent without row and column $`i`$, and $`h`$ the removed row. Then $`G_{ii}=(\lambda_i-z-\Sigma)^{-1}`$ with $`\Sigma=h^TG^{(i)}h`$. From $`G_{ab}-G^{(i)}_{ab}=G_{ai}G_{ib}/G_{ii}`$ and the Ward identity,
$`|X_c-X_c^{(i)}|\le2/\eta`$. As $`h`$ is independent of $`G^{(i)}`$, $`E_V|\Sigma|^2\le CE_V\sum_c(|X_c^{(i)}|^2+\mathrm{Im}X^{(i)}_c/\eta)\le C(1+\eta_*)^4`$. Now
$`|G_{ii}-1/\lambda_i|=|z+\Sigma||G_{ii}|/|\lambda_i|`$. If $`|z+\Sigma|\le|\lambda_i|/2`$ this is at most $`2|z+\Sigma|/\lambda_i^2`$. Otherwise it is at most $`|z+\Sigma|/(\eta|\lambda_i|)\le2|z+\Sigma|^2/(\eta\lambda_i^2)`$. Take expectations. $`1/\lambda_i`$ is real, which
gives the last claim. $`\square`$

**Lemma 6 (cutoff).** Let $`D`$ be admissible, $`H=D+V`$ with the variances $`s_j^2`$, and let $`H^{(M)}`$ be $`H`$ with all entries between near and far indices set to 0. Fix $`M_0`$ and a random vector $`q`$, supported on indices of block 0 with $`|\lambda_i|\le M_0`$, independent of
$`V`$ given $`D`$, with bounded moments of $`|q|`$. Put $`J_q(z)=q^TG(z)q`$. Let $`\Theta`$ be a smooth function, bounded with its first two derivatives, of the real and imaginary parts of finitely many values $`X_j(z_a),J_q(z_a)`$, with $`X_j=\mathrm{Tr}P_jG`$ for whole blocks. Then
$`|E\Theta(H)-E\Theta(H^{(M)})|\le C_\Theta M^{-1/4}`$ for all $`n`$ and $`M\ge M_0`$. The far part $`\mathrm{Tr}P_{j,far}G`$ has $`L^1`$ norm at most $`CM^{-1/2}`$ for both matrices.

*Proof.* *Step 1, the far traces.* Multiply the near-far entries by $`\sqrt t`$, $`t\in[0,1]`$, and call the matrix $`H_t`$, so $`H_1=H`$ and $`H_0=H^{(M)}`$. Since $`\eta_*`$ depends on $`D`$ only and the variances stay below $`s_*^2`$, Lemmas 4 and 5 hold for every $`t`$ with the same constants. Put
$`\delta=\sum_{j,a}|X_{j,far}(z_a)|`$. Summing Lemma 5 over the far indices of block $`j`$ gives $`E_V|X_{j,far}(z_a)|\le|S_{j,M}|+C(1+\eta_*)^4Q_{j,M}`$. By (ii), Cauchy-Schwarz and the moments of $`\eta_*`$, $`E\delta\le CM^{-1/2}`$. This proves the last claim.

*Step 2, the derivative in $`t`$.* Let $`F_\alpha`$ run over the finitely many values $`X_j(z_a),J_q(z_a)`$. The interpolation formula of Lemma 4 and the chain rule, with the derivatives of $`\Theta`$ bounded, give

```math
\Big|\frac d{dt}E\Theta(H_t)\Big|\le C_\Theta E\Big[\sum_\alpha\sum_{c,c'}\Big|\sum_{a\in c,\,b\in c'}\partial^2_{ab}F_\alpha\Big|+\sum_\alpha\sum_{c,c'}\sum_{a\in c,\,b\in c'}|\partial_{ab}F_\alpha|^2\Big].\tag{2.2}
```

Here $`c`$ is the near class of a block and $`c'`$ the far class of an adjacent block, and $`s_{ab}`$ is constant on $`c\times c'`$. Products of derivatives of two different $`F_\alpha`$ were split by $`2|uv|\le|u|^2+|v|^2`$.

*Step 3, the terms.* Let $`\Xi=1+|q|^2+\sum_{c,a}|X_c(z_a)|`$, with the sum over all near and far classes. Then $`\delta\le C\Xi`$. Fix $`z=z_a`$, $`\eta=\mathrm{Im}z`$, and constants may depend on $`\eta`$. We use three bounds, all from the Ward identity: $`\|P_{c'}G\|_{HS}^2=\mathrm{Im}X_{c'}/\eta\le C\delta`$, $`\|P_cG\|^2_{HS}\le C\Xi`$, and $`\|G\|\le1/\eta`$.

For $`F=X_j`$ put $`Y=GP_jG`$. By (2.1) the second derivative gives three sums.
- $`|\sum_{a,b}G_{aa}Y_{bb}|=|X_c|\,|\sum_{b\in c'}Y_{bb}|\le\Xi\,\|P_{c'}G\|_{HS}^2\le C\Xi\delta`$, since $`|Y_{bb}|\le\sum_k|G_{bk}|^2`$.
- $`|\sum_{a,b}G_{bb}Y_{aa}|=|X_{c'}|\,|\sum_{a\in c}Y_{aa}|\le\delta\,\|P_cG\|^2_{HS}\le C\Xi\delta`$.
- $`|\sum_{a,b}G_{ab}Y_{ab}|\le\|P_{c'}G\|_{HS}\|Y\|_{HS}\le C\delta^{1/2}\,\eta^{-1}\|P_jG\|_{HS}\le C\delta^{1/2}\Xi^{1/2}`$.

The first derivatives give $`\sum_{a,b}4|Y_{ab}|^2\le4\|GP_jGP_{c'}\|_{HS}^2\le4\eta^{-2}\|GP_{c'}\|_{HS}^2\le C\delta`$.

For $`F=J_q`$ put $`g=Gq`$. Then $`\partial_{ab}J_q=-2g_ag_b`$ and $`\partial_{ab}^2J_q=2(G_{aa}g_b^2+G_{bb}g_a^2+2G_{ab}g_ag_b)`$. We have $`|g|^2\le|q|^2/\eta^2\le C\Xi`$ and $`\sum_{b\in c'}|g_b|^2=|P_{c'}Gq|^2\le|q|^2\|P_{c'}G\|_{HS}^2\le C\Xi\delta`$.
- $`|\sum_{a,b}G_{aa}g_b^2|\le|X_c|\sum_{b\in c'}|g_b|^2\le C\Xi^2\delta`$.
- $`|\sum_{a,b}G_{bb}g_a^2|\le|X_{c'}|\,|g|^2\le C\Xi\delta`$.
- $`|\sum_{a,b}G_{ab}g_ag_b|\le\|P_{c'}G\|_{HS}\,|g|\,(\sum_{b\in c'}|g_b|^2)^{1/2}\le C\delta^{1/2}\,\Xi^{1/2}\,(\Xi\delta)^{1/2}=C\Xi\delta`$.

The first derivatives give $`4\sum_{a,b}|g_a|^2|g_b|^2\le C\Xi\cdot\Xi\delta=C\Xi^2\delta`$.

*Step 4, the end.* Since $`\Xi\ge1`$ and $`\delta\le C\Xi`$, every term is at most $`C\Xi^3\delta^{1/2}`$. All moments of $`\Xi`$ are bounded uniformly in $`n,M,t`$ by Lemma 4, the moments of $`\eta_*`$ and those of $`|q|`$. So (2.2) is at most $`C(E\Xi^6)^{1/2}(E\delta)^{1/2}\le CM^{-1/4}`$. Integrate over $`t\in[0,1]`$. $`\square`$

**Proposition 7 (limit and universality).** Let $`D`$ be admissible. Suppose that, given $`D`$, $`q=q^{(n)}`$ has components on $`\{i\in\text{block }0,\ |\lambda_i|\le M_0\}`$ whose joint law approaches that of independent $`N(0,v')`$ variables, in total variation and in probability. Then the random analytic functions
$`(X_0,\dots,X_m,J_q)`$ converge in law, locally uniformly on the upper half-plane. The limit law depends only on $`m,\Omega,M_0,v'`$, not on the admissible sequence.

*Proof.* *Step 1, Gaussian $`q`$.* The functions $`\Theta`$ of Lemma 6 are bounded. Replacing the conditional law of $`q`$ by that of independent $`N(0,v')`$ variables changes $`E\Theta`$ by at most $`\|\Theta\|_\infty`$ times the mean total variation distance, which tends to 0. So we may take $`q`$ exactly Gaussian. Its norm has bounded moments because the number of
indices with $`|\lambda_i|\le M_0`$ does.

*Step 2, reduction to a finite matrix.* Fix $`M\ge M_0`$. In $`H^{(M)}`$ near and far indices do not interact. The vector $`q`$ is supported on near indices, so $`J_q`$ depends only on the near part. $`X_j`$ is the sum of the near trace and the far trace, and by Lemma 6 the far trace has $`L^1`$ norm at most $`CM^{-1/2}`$. As $`\Theta`$ is Lipschitz,

```math
|E\Theta(H)-E\Theta_M(D\cap[-M,M])|\le CM^{-1/4}\quad\text{for all }n,\tag{2.3}
```

where $`\Theta_M(\cdot)`$ is defined for $`m+1`$ finite sets of points in $`[-M,M]`$: form the matrix with these points on the diagonal and independent Gaussian couplings of the given variances between adjacent blocks, add an independent Gaussian vector on the points of block 0 in $`[-M_0,M_0]`$, and take the mean of $`\Theta`$ over the Gaussians. The order of the points does not
matter since the Gaussians are exchangeable. $`\Theta_M`$ is bounded, and it is continuous for the vague topology at every configuration without points at $`\pm M,\pm M_0`$: near such a configuration the number of points is constant and the matrix depends continuously on them.

*Step 3, the limit.* The $`D_j`$ are independent and converge in law to Sine$`_1`$ processes by (i), which almost surely have no point at $`\pm M,\pm M_0`$ (they are stationary). So $`E\Theta_M(D\cap[-M,M])\to\ell_M(\Theta)`$ as $`n\to\infty`$, and $`\ell_M(\Theta)`$ is the same for all admissible sequences. By (2.3) the upper and lower limits of $`E\Theta(H)`$ differ from
$`\ell_M(\Theta)`$ by at most $`CM^{-1/4}`$. Let $`M\to\infty`$. So $`E\Theta(H)`$ converges, and its limit $`\lim_M\ell_M(\Theta)`$ is universal.

*Step 4, convergence of functions.* By Lemma 4, $`E|X_j(z)|`$ is bounded uniformly in $`n`$ and $`z\in Z`$, and $`|J_q(z)|\le|q|^2/\mathrm{Im}z`$. For analytic functions, bounded means on compact sets give tightness in the topology of locally uniform convergence (mean value property and Montel's theorem). By step 3 the joint laws of the values at finitely many points converge, and
these determine the law of an analytic function. $`\square`$

**Consequences.** Let $`\nu_j^n=\sum_kp_{k,j}\delta_{E_k}`$, $`N^n=\sum_j\nu^n_j=\sum_k\delta_{E_k}`$, and let $`\nu_\omega^n=\sum_k(\omega\cdot\psi_k)^2\delta_{E_k}`$ be the spectral measure of $`\omega`$. For real $`x\ne0`$ let $`H_x=H-\omega\omega^T/(2x)`$, with $`N^{x,n}`$ and $`\nu^{x,n}_\omega`$ its
level and spectral measures (of the same vector $`\omega`$).

(A) $`(\nu^n_j)_j,N^n,\nu^n_\omega,K_n`$ converge jointly in law to a limit $`(\nu_j)_j,N,\nu_\omega,K_\infty`$, and the limit law is invariant under shifts of the energy.

(B) $`(N^{x,n},\nu_\omega^{x,n})`$ converges in law to the law of $`(N,\,c_x\nu_\omega)`$ with $`c_x=(1+\kappa^2/x^2)^{-1}`$.

*Proof.* In the eigenbases of the blocks, $`V`$ keeps its law and stays independent of the spectra and of $`\omega`$. (A) Split $`\omega=q+\omega_F`$ at $`M_0`$. Given $`H`$, $`\omega`$ has independent $`N(0,v)`$ components, and
$`\omega_F^TG\omega_F`$ has mean $`v\,\mathrm{Tr}P_{0,far}G`$ and variance at most $`C\|P_{far}G\|^2_{HS}`$, while $`E|q^TG\omega_F|^2\le C\,\|P_{far}G\|_{HS}^2`$. By Lemma 6 with $`M=M_0`$ these are small in probability, uniformly in $`n`$, when $`M_0`$ is large. So $`K_n=\frac12J_q+`$small and
Proposition 7 gives the convergence. The boundary measures are $`\nu_j`$ and $`\nu_\omega`$. A shift by $`e`$ is Lemma 2(b).

(B) $`H_x`$ in the eigenbases is $`D^x+V`$ with $`D^x`$ as in Lemma 2(c), and $`V`$ is independent of $`(D^x,\omega)`$. Split $`\omega=q+\omega_F`$ in the eigenbasis of $`A_x`$. By Lemma 3(b) and Proposition 7 the limit of $`(N^{x,n},\nu_q^{x,n})`$ is that of $`(N^n,c_x\nu_q^n)`$, for each $`M_0`$. For
$`f\ge0`$ with compact support, $`\int fd\nu_w=|f^{1/2}(H_x)w|^2`$, so by the triangle inequality $`\sqrt{\int fd\nu_\omega}`$ and $`\sqrt{\int fd\nu_q}`$ differ by at most $`\sqrt{\int fd\nu_{\omega_F}}`$. By Lemma 3(a) and Lemma 5, the expectation of $`\int fd\nu_{\omega_F}`$ over the signs and $`V`$ is at most
$`C\sum_{far}\omega_i^2E_V\mathrm{Im}G_{ii}(i)\le C(1+\eta_*)^4\sum_{far}\omega_i^2/\lambda_i^2`$. This is small in probability, uniformly in $`n`$, for large $`M_0`$ by Lemma 3(c). In (A) the same holds. Let $`M_0\to\infty`$. $`\square`$

(C) Almost surely $`N`$ has at least one atom.

*Proof.* Let $`X=\sum_jX_j`$ be the full trace and $`X^0`$ its value without coupling, both at finite $`n`$. *No mass escapes.* Let $`\mathcal A_R`$ be the event that $`2^l\ge c_1(1+\sum_c|X_c^0(i2^l)|)`$ for all $`l`$ with $`2^l\ge R`$. It depends on $`D`$ only, and by (ii) $`P(\mathcal A_R^c)\le C/R`$. On $`\mathcal A_R`$ the proof of Lemma 4 applies at each $`\eta=2^l\ge R`$
and gives $`\sum_c|E_VX_c(i\eta)|\le2(1+\sum_c|X_c^0(i\eta)|)`$. As $`\mathcal N_H(-\eta,\eta)\le2\eta\,\mathrm{Im}X(i\eta)`$, we get $`E[\mathcal N_H(-\eta,\eta)1_{\mathcal A_R}]\le C\eta`$, and summing over dyadic shells $`E[1_{\mathcal A_R}\sum_{|E_k|\gt R}E_k^{-2}]\le C/R`$. So the
constant $`b`$ of (E2) is 0 for the limit $`X_\infty`$ of $`X`$, that is $`\mathrm{Im}X_\infty(i\eta)=\sum_{E\in N}\frac{\eta N(\{E\})}{E^2+\eta^2}`$.
*The trace is not small.* On $`\mathcal A_R`$ and for dyadic $`\eta\ge R`$ the same proof gives $`|E_VX(i\eta)-X^0(i\eta)|\le\frac C\eta(1+\sum_c|X^0_c(i\eta)|)^2`$ and $`E_V|X-E_VX|^2\le C\eta^{-3}(1+\sum_c|X_c^0(i\eta)|)`$. With the bounded moments of $`X^0_c(i\eta)`$ this shows that $`X(i\eta)-X^0(i\eta)\to0`$ in probability as $`\eta\to\infty`$, uniformly in $`n`$. And
$`\mathrm{Im}X^0(i\eta)\ge\mathcal N_D(-\eta,\eta)/(2\eta)`$, which by Lemma 1 is at least $`c/4`$ with probability at least $`1-C/\eta`$, for $`C\le\eta\le\delta n`$. So $`P(\mathrm{Im}X_\infty(i\eta)\ge c/8)\to1`$ as $`\eta\to\infty`$. If $`N`$ had no atom, $`\mathrm{Im}X_\infty`$ would vanish. So this has probability 0. $`\square`$

$`N`$ is integer valued and locally finite. $`\nu_\omega`$ and $`\nu_j`$ are carried by its atoms, so $`K_\infty`$ extends to a meromorphic function on a neighborhood of the real line, real on the line, nondecreasing between its poles. (By (C) and Lemma 11 below $`\nu_\omega\ne0`$ almost surely, so $`K_\infty`$ is not constant and is strictly increasing between its poles.) By stationarity a fixed $`e`$ is almost surely not an atom of $`N`$. Hence
$`(K_n(e),K_n'(e))\to(K_\infty(e),K_\infty'(e))`$ in law, for each fixed $`e`$.

## 3. The law of the block weights

**Lemma 8 (exact intensity).** Let $`\rho_n(E,\vec p)`$ be the density, with respect to $`dE`$ and Lebesgue measure on the simplex, of the expected number of levels of $`H`$ at $`E`$ with weights $`\vec p`$. Put $`r_j=\sqrt{p_{j+1}/p_j}`$ for $`0\le j\lt m`$, and in block $`j`$, for row $`i`$,

```math
T_{j,i}=r_{j-1}^{-1}V_{j-1}(1,i)+r_jV_j(i,1),
```

where $`V_j`$ is the coupling matrix between blocks $`j`$ and $`j+1`$ and terms with index outside $`0..m-1`$ are absent. Then

```math
\rho_n(E,\vec p)=c_n\,p_0^{-1}\prod_jp_j^{-1}\ E\big[w\,|\det M'|\big],\quad w=\exp\Big(-\sum_j\Big[\sum_{i\ge2}\frac{T_{j,i}^2}{2\alpha_j}+\frac{(E-T_{j,1})^2}{4\alpha_j}\Big]\Big).
```

Here $`M'`$ is $`H-E`$ without the row and column $`(0,1)`$ (first index of block 0), with the entries $`A_j(i,1)`$, $`i\ge2`$, replaced by $`-T_{j,i}`$ and $`A_j(1,1)-E`$ replaced by $`-T_{j,1}`$. The other entries keep their law.

*Proof.* For $`f`$ continuous with compact support in the open set where all $`P_j\psi\ne0`$, consider $`\Phi_H(\psi,E)=H\psi-E\psi`$ on $`S^{N-1}\times\mathbb R`$, $`N=\sum N_j`$. Its Jacobian at a zero is $`|\det((H-E)|_{\psi^\perp})|`$. The change of variables formula gives for almost every $`H`$

```math
\sum_{zeros}f=\lim_{\varepsilon\to0}|B_\varepsilon|^{-1}\int f\,|\mathrm{Jac}\,\Phi_H|\,1(|\Phi_H|\lt \varepsilon)\,d\psi dE .
```

The integral on the right is an average over $`y\in B_\varepsilon`$ of a weighted number of solutions of $`\Phi_H=y`$. By Sard's theorem and Bezout's theorem this number is at most $`2^{N+1}`$ for almost every $`y`$, so dominated convergence allows the expectation over $`H`$ inside the limit.
$`H\psi`$ is a nondegenerate Gaussian vector, with density bounded and continuous on the support of $`f`$. So the expected sum is $`\int f\,\varphi_\psi\,E[|\det((H-E)|_{\psi^\perp})|\,|\,H\psi=E\psi]`$, where $`\varphi_\psi`$ is the density of $`H\psi`$ at $`E\psi`$.
Write $`\psi=\oplus\sqrt{p_j}a_j`$ with unit vectors $`a_j`$. The measure $`d\psi`$ is a constant times $`\prod p_j^{N_j/2-1}d\vec p\prod da_j`$. By rotation invariance in each block take $`a_j`$ to be the first basis vector. Given $`V`$, the equations $`H\psi=E\psi`$ read
$`A_j(i,1)=-T_{j,i}`$ for $`i\ge2`$ and $`A_j(1,1)=E-T_{j,1}`$, and the density of $`H\psi`$ given $`V`$ is $`\prod_jp_j^{-N_j/2}`$ times a constant times $`w`$. The powers of $`p_j`$ combine to $`p_j^{-1}`$. Finally, for a symmetric matrix $`M`$ with $`M\psi=0`$, the adjugate is
$`\det(M|_{\psi^\perp})\psi\psi^T`$, so $`\det(M|_{\psi^\perp})=\det M'/p_0`$. $`\square`$

**Lemma 9 (bound).** Let $`\tau_j^2=r_{j-1}^{-2}s_{j-1}^2+r_j^2s_j^2`$ and let $`B`$ be a compact box in $`(0,\infty)^m`$ with nonempty interior. For $`n\ge n_0(B)`$ and $`|E|\le1`$,

```math
\rho_n(E,\vec p)\le C_B\,\rho_n(E)\,\prod_j(r_j+r_j^{-1})^{C}\,\prod_j\Big(1+\frac{2\tau_j^2}{\alpha_j}\Big)^{-(N_j-1)/4},\qquad\rho_n(E)=\int\rho_n(E,\vec p)d\vec p .
```

*Proof.* Let $`\mathcal V`$ be the set of variables $`V_{j-1}(1,i),V_j(i,1)`$, $`i\ge1`$. In $`M'`$ the variables $`\mathcal V`$ and the coefficients $`r_j^{\pm1}`$ occur only in rows and columns $`(j,1)`$, $`j\ge1`$, or $`\mathcal V`$ enters through them. By the Laplace expansion $`\det M'`$ is a polynomial of degree at most $`2m`$ in $`\mathcal V`$, and a Laurent
polynomial of degree at most $`2m`$ in each $`r_j`$. Let $`\Phi(r)=E|\det M'|`$, with $`V`$ having its original law and no weight $`w`$.

*Upper bound.* The $`T_{j,i}`$ with $`i\ge2`$ are independent with variance $`\tau_j^2`$ (each variable of $`\mathcal V`$ with $`i\ge2`$ occurs in exactly one of them). Drop the terms with $`i=1`$ in $`w`$. By Cauchy-Schwarz over $`\mathcal V`$ and hypercontractivity (T6),

```math
E[w|\det M'|]\le\prod_j\big(E e^{-T_{j,2}^2/\alpha_j}\big)^{(N_j-1)/2}\cdot3^{2m}\,\Phi(r)=3^{2m}\prod_j\Big(1+\frac{2\tau_j^2}{\alpha_j}\Big)^{-(N_j-1)/4}\Phi(r).
```

*Lower bound on $`B`$.* Let $`\mathcal G`$ be the event $`\sum_{i\ge2}T_{j,i}^2\le2N_j\tau_j^2`$ and $`|T_{j,1}|\le n^{1/4}`$ for all $`j`$. On it $`w\ge c_B`$. By Cauchy-Schwarz and hypercontractivity $`E[|\det M'|1_{\mathcal G^c}]\le3^{2m}P(\mathcal G^c)^{1/2}\Phi(r)`$, which is at most $`\Phi(r)/2`$ for large $`n`$. So
$`E[w|\det M'|]\ge\frac12c_B\Phi(r)`$ on $`B`$.

*Comparison.* For Laurent polynomials $`L`$ of bounded degree in $`m`$ variables, equivalence of norms on a finite-dimensional space gives $`|L(r)|\le C_B\prod_j(r_j+r_j^{-1})^{C}|B|^{-1}\int_B|L|`$ for every $`r\in(0,\infty)^m`$. Apply this for each realization to $`\det M'`$ and take expectations. So
$`\Phi(r)\le C_B\prod(r_j+r_j^{-1})^C\int_B\Phi`$, and $`c_n\int_B\Phi\le C_B\int_{r\in B}\rho_n(E,\vec p)d\vec p\le C_B\rho_n(E)`$, because the Jacobian between $`r`$ and $`\vec p`$ and the powers of $`p_j`$ are bounded above and below on $`B`$. The powers of $`p_j`$ outside $`B`$ are
bounded by powers of $`r_j+r_j^{-1}`$. $`\square`$

**Corollary 10.** (a) For every $`k`$ there is $`C_k`$ with $`\rho_n(E,\vec p)\le C_k\rho_n(E)(\min_jp_j)^k`$ for $`n\ge n_k`$, $`|E|\le1`$. (b) Let

```math
\mathcal Q(r)=\sum_j\frac{N_j\tau_j^2}{2\alpha_j}=\frac{\pi^2}2\sum_{j\lt m}s_j^2\big(d_j^2r_j^2+d_{j+1}^2r_j^{-2}\big).
```

Let $`r_j^\circ=(d_{j+1}/d_j)^{1/2}`$ and $`x_j=\log(r_j/r_j^\circ)`$. The minimum of $`\mathcal Q`$ is at $`x=0`$, that is $`p_j=d_j/G`$, and

```math
\mathcal Q-\mathcal Q_{min}=\frac{\pi^2}2\sum_{j\lt m}s_j^2\big(d_jr_j-d_{j+1}/r_j\big)^2=2\pi^2\sum_{j\lt m}s_j^2d_jd_{j+1}\sinh^2x_j .\tag{3.1}
```

There are constants $`C,c_0\gt 0`$ that depend only on $`m`$, such that for every $`\Omega\ge1`$ each weak limit, as $`n\to\infty`$, of the normalized weight law $`\rho_n(E,\vec p)d\vec p/\rho_n(E)`$ has a density with respect to $`dx=\prod dx_j`$ of at most

```math
C\,\Omega^{C}\prod_{j\lt m}(\cosh x_j)^C\exp\Big(-c_0\Omega^2\sum_{j\lt m}\sinh^2x_j\Big).\tag{3.2}
```

*Proof.* (a) If $`\min p_j=\delta`$, then some $`r_j`$ or $`1/r_j`$ is at least $`((m+1)\delta)^{-1/(2m)}`$, since the largest weight is at least $`1/(m+1)`$ and at most $`m`$ ratios join the two indices. As $`\tau_j^2/\alpha_j`$ is $`\pi^2d_j\tau_j^2/n`$, the last product of Lemma 9 is at most $`C_l(\sum_j\tau_j^2)^{-l}`$ for every $`l`$ and $`n\ge n_l`$, and $`\sum_j\tau_j^2\ge c\max_j(r_j^2,r_j^{-2})`$.

(b) Formula (3.1) is $`a^2+b^2-2ab=(a-b)^2`$ with $`a=d_jr_j=(d_jd_{j+1})^{1/2}e^{x_j}`$ and $`b=d_{j+1}/r_j=(d_jd_{j+1})^{1/2}e^{-x_j}`$. Write $`s_j=\sigma_j\Omega`$, where $`\sigma_j^2=\frac3{64}(1/d_j+1/d_{j+1})`$ depends only on $`j`$. In this proof $`C,c`$ denote constants that depend only on $`m`$, while $`n_0`$ and $`o(1)`$ may depend on $`\Omega`$, which is fixed when
$`n\to\infty`$. $`\Phi`$ is the function of the proof of Lemma 9, written in the variable $`x`$.

*Upper bound.* The first step of the proof of Lemma 9 is an inequality with the constant $`3^{2m}`$, whatever the variances are:

```math
\rho_n(E,\vec p)\le 3^{2m}c_n\,p_0^{-1}\prod_jp_j^{-1}\,\Pi_n(r)\,\Phi(x),\qquad\Pi_n(r)=\prod_j\Big(1+\frac{2\tau_j^2}{\alpha_j}\Big)^{-(N_j-1)/4}.
```

As $`\tau_j^2/\alpha_j=O(1/n)`$, $`\Pi_n(r)\to e^{-\mathcal Q(r)}`$ locally uniformly in $`r\in(0,\infty)^m`$. By the proof of (a), $`\Pi_n(r)\le C_{l,\Omega}\prod_j(r_j+r_j^{-1})^{-l}`$ for every $`l`$ and $`n\ge n_l`$, which allows dominated convergence below.

*Lower bound on a small box.* Let $`B_\Omega=\{|x_j|\le1/\Omega,\ j\lt m\}`$. There $`\sinh^2x_j\le2\Omega^{-2}`$, so by (3.1) $`\mathcal Q\le\mathcal Q_{min}+C`$, because $`s_j^2=\sigma_j^2\Omega^2`$. Let $`\mathcal G_n`$ be the event that for all $`j`$, $`|\sum_{i\ge2}T_{j,i}^2-(N_j-1)\tau_j^2|\le n^{2/3}\tau_j^2`$ and $`|T_{j,1}|\le n^{1/4}`$. The sum has variance
$`2(N_j-1)\tau_j^4`$ and $`T_{j,1}`$ has variance $`\tau_j^2`$, so $`P(\mathcal G_n^c)\to0`$ uniformly on $`B_\Omega`$ by Chebyshev's inequality. On $`\mathcal G_n`$,

```math
w\ge\exp\Big(-\sum_j\Big[\frac{(N_j-1)\tau_j^2+n^{2/3}\tau_j^2}{2\alpha_j}+\frac{(1+n^{1/4})^2}{4\alpha_j}\Big]\Big)=e^{-\mathcal Q(r)-o(1)},
```

uniformly on $`B_\Omega`$ and for $`|E|\le1`$, since $`\alpha_j`$ is of order $`n`$. As in Lemma 9, $`E[|\det M'|1_{\mathcal G_n^c}]\le3^{2m}P(\mathcal G_n^c)^{1/2}\Phi\le\frac12\Phi`$ for $`n\ge n_0`$. So $`E[w|\det M'|]\ge\frac13e^{-\mathcal Q(r)}\Phi\ge c\,e^{-\mathcal Q_{min}}\Phi`$ on $`B_\Omega`$. The map $`x\to\vec p`$ does not depend on $`\Omega`$, and on
$`\{|x_j|\le1\}`$ its Jacobian and the $`p_j`$ lie between positive constants that depend only on $`m`$. Integrating Lemma 8 over $`B_\Omega`$,

```math
\rho_n(E)\ge c\,c_n\,e^{-\mathcal Q_{min}}\int_{B_\Omega}\Phi\,dx .
```

*Comparison of $`\Phi`$ with its mean over the box.* Let $`P`$ be a polynomial of degree at most $`D`$ in one variable $`y`$, and $`I=[e^{-1/\Omega},e^{1/\Omega}]`$. Its half-length $`h=\sinh(1/\Omega)`$ satisfies $`h\ge1/\Omega`$. By equivalence of norms on polynomials of degree $`D`$ on $`[-1,1]`$ and scaling, $`\sup_I|P|\le C_Dh^{-1}\int_I|P|dy`$. By the growth bound for Chebyshev polynomials,
$`|P(y)|\le(2(1+|y-y_0|/h))^D\sup_I|P|`$ for real $`y`$, with $`y_0`$ the center of $`I`$. Hence $`|P(y)|\le C_D\Omega^{D+1}(1+y)^D\int_I|P|dy`$ for $`y\gt 0`$. A Laurent polynomial $`L`$ of degree at most $`2m`$ in $`y`$ and $`y^{-1}`$ is $`y^{-2m}P`$ with $`D=4m`$. On $`I`$ the variable $`y=e^{x}`$ lies in $`[e^{-1},e]`$. So

```math
|L(e^{x})|\le C\,\Omega^{4m+1}(\cosh x)^{2m}\int_{|x'|\le1/\Omega}|L(e^{x'})|dx',
```

because $`(1+y)^{4m}y^{-2m}=(y^{1/2}+y^{-1/2})^{4m}\le C(\cosh x)^{2m}`$. Apply this to $`\det M'`$, realization by realization, in the variables $`x_0,\dots,x_{m-1}`$ one after the other. The degree in each variable is at most $`2m`$, and the constants do not depend on the realization, on $`n`$ or on $`\Omega`$. Taking expectations,

```math
\Phi(x)\le C\,\Omega^{C}\prod_{j\lt m}(\cosh x_j)^{2m}\int_{B_\Omega}\Phi\,dx'.
```

*Conclusion.* The three estimates give, for $`|E|\le1`$ and $`n\ge n_0(\Omega)`$,

```math
\frac{\rho_n(E,\vec p)}{\rho_n(E)}\le C\,\Omega^C\,p_0^{-1}\prod_jp_j^{-1}\prod_{j\lt m}(\cosh x_j)^{2m}\ \Pi_n(r)\,e^{\mathcal Q_{min}} .
```

The factors $`c_n`$ and $`\int_{B_\Omega}\Phi`$ have cancelled. The powers of $`p_j^{-1}`$ are at most powers of $`\prod\cosh x_j`$, up to constants, and the Jacobian $`|d\vec p/dx|`$ is bounded. By dominated convergence every weak limit has a density in $`x`$ of at most $`C\Omega^C\prod(\cosh x_j)^Ce^{-(\mathcal Q-\mathcal Q_{min})}`$. By (3.1) this is (3.2) with
$`c_0=2\pi^2\min_j\sigma_j^2d_jd_{j+1}`$. $`\square`$

For $`m=1`$ the exponent is $`\mathcal Q=\frac{\pi^2\Omega^2}{32}\big(\frac{1-p_0}{p_0}+\frac{9p_0}{1-p_0}\big)`$.

## 4. The limit levels are simple

**Lemma 11.** Almost surely every atom $`E`$ of $`N`$ has $`N(\{E\})=1`$, $`\nu_0(\{E\})\gt 0`$ and $`\nu_\omega(\{E\})\gt 0`$.

*Proof.* Let $`W=[-1,1]`$. By stationarity it is enough to treat atoms in the interior of $`W`$.

*Step 1, every atom has mass in $`\nu_\omega`$ and $`\nu_0`$.* At finite $`n`$, given $`H`$, $`\omega\cdot\psi_k`$ is $`N(0,vp_{k,0})`$. If $`(\omega\cdot\psi_k)^2\lt \delta`$, then $`p_{k,0}\lt \sqrt\delta`$ or $`vg_k^2\lt \sqrt\delta`$, where $`g_k=\omega\cdot\psi_k/\sqrt{vp_{k,0}}`$ is standard normal given $`H`$. By Corollary 10(a) with $`k=0`$ and the bounded mean of
$`N^n(W)`$, for $`n\ge n_0`$,

```math
P(\exists k:E_k\in W,\ (\omega\cdot\psi_k)^2\lt \delta)\le E\#\{k:E_k\in W,\,p_{k,0}\lt \sqrt\delta\}+C\,P(vg^2\lt \sqrt\delta)\le C\delta^{1/4}.
```

Use a probability space on which the convergence in (A) is almost sure. Suppose the limit has an atom $`E`$ of $`N`$ in the interior of $`W`$ with $`\nu_\omega(\{E\})\lt \delta/2`$. Choose an open interval $`I\ni E`$ in $`W`$ whose end points are not atoms of $`N`$ and with $`\nu_\omega(I)\lt \delta/2`$. Then $`N^n(I)\to N(I)\ge1`$ and $`\nu^n_\omega(I)\to\nu_\omega(I)`$, so for
large $`n`$ some level in $`I`$ has $`(\omega\cdot\psi_k)^2\lt \delta`$. By Fatou's lemma the probability of this event is at most $`C\delta^{1/4}`$. Let $`\delta\to0`$. So almost surely every atom of $`N`$ has $`\nu_\omega(\{E\})\gt 0`$. The same argument with $`p_{k,0}`$ in place of $`(\omega\cdot\psi_k)^2`$ gives $`\nu_0(\{E\})\gt 0`$.

*Step 2, a common space for $`H`$ and $`H_x`$.* Fix a real $`x\ne0`$. $`H`$ and $`H_x`$ are functions of the same $`(A,\omega,V)`$. By (A) and (B) the objects of $`H`$ and of $`H_x`$ each converge in law, so together they are tight. Along a subsequence they converge jointly in law, and by Skorokhod's theorem almost surely on some probability space. Write
$`(N,\nu_\omega,K_\infty)`$ and $`(N^x,\nu^x_\omega)`$ for the limits. The pair $`(N^x,\nu^x_\omega)`$ has the law of $`(N,c_x\nu_\omega)`$ by (B). So step 1 also shows that almost surely every atom of $`N^x`$ has positive $`\nu_\omega^x`$ mass.

*Step 3, a double level of $`N`$ is an atom of $`N^x`$.* Suppose $`N(\{E\})\ge2`$ for some $`E`$ in the interior of $`W`$. At finite $`n`$ the levels of $`H`$ are almost surely simple and all $`\omega\cdot\psi_k\ne0`$. So there are consecutive levels $`E_k\lt E_{k+1}`$ of $`H`$ that both tend to $`E`$. Between them $`K_n=\frac12\sum_l(\omega\cdot\psi_l)^2/(E_l-e)`$ increases from
$`-\infty`$ to $`\infty`$, so $`K_n(e_n)=x`$ for some $`e_n`$ with $`E_k\lt e_n\lt E_{k+1}`$. By $`\det(H_x-e)=\det(H-e)(1-K_n(e)/x)`$, $`e_n`$ is a level of $`H_x`$. As $`e_n\to E`$, $`N^x(\{E\})\ge1`$.

*Step 4, this atom has no mass in $`\nu_\omega^x`$.* The spectral function of $`H_x`$ at $`\omega`$ is $`f_n=2xK_n/(x-K_n)`$ by the rank-one formula. On the upper half-plane $`\mathrm{Im}K_\infty\gt 0`$, because $`\nu_\omega\neq0`$ by (C) and step 1. So $`f_n\to f=2xK_\infty/(x-K_\infty)`$ locally uniformly, and by (E2) $`\nu^x_\omega`$ is the measure of $`f`$. By step 1, $`K_\infty`$ has a pole at $`E`$.
Hence $`f(E+iy)\to-2x`$ as $`y\downarrow0`$, and $`\nu^x_\omega(\{E\})=\lim_{y\downarrow0}y\,\mathrm{Im}f(E+iy)=0`$.

Steps 3 and 4 contradict the last sentence of step 2, unless double levels have probability 0. $`\square`$

So each atom $`E`$ of $`N`$ is the limit of exactly one level, and its weights $`p_j(E)=\nu_j(\{E\})`$ are the limits of the weights of this level. By stationarity there is a finite measure $`\Lambda`$ on the simplex with $`E\sum_{E\in N}\chi(E)f(\vec p(E))=\int\chi\int fd\Lambda`$. The second moments of $`N^n(W)`$ are bounded, so
expectations pass to the limit, $`\Lambda`$ is the limit of the averaged intensities of Section 3, and Corollary 10 holds for $`\Lambda`$. At finite $`n`$, $`(\omega\cdot\psi_k)^2`$ given $`H`$ is $`vp_{k,0}g^2`$. Hence, for bounded continuous $`f`$,

```math
E\sum_{E\in N}\chi(E)f(\nu_\omega(\{E\}))=\int\chi\int\Lambda(d\vec p)\,E_gf(vp_0g^2).\tag{4.1}
```

## 5. Proof of the theorem

**Item 1.** Let $`F\ge0`$ be bounded and continuous on $`\mathbb R\times(0,\infty)`$. On $`W=[0,1]`$, $`K_\infty`$ is smooth and strictly increasing between finitely many poles, by (C) and Lemma 11, so

```math
E\int_WF(K_\infty,K'_\infty)\,de=\int dx\ E\sum_{e\in W:K_\infty(e)=x}\frac{F(x,K_\infty'(e))}{K'_\infty(e)} .
```

For $`x\ne0`$ the points with $`K_\infty(e)=x`$ are the poles of $`2xK_\infty/(x-K_\infty)`$, and the measure of this function has mass $`2x^2/K_\infty'(e)`$ there. By (B) and Lemma 11 (steps 2 and 4) this measure has the law of $`c_x\nu_\omega`$. So with $`h_x(\mu)=F(x,2x^2/\mu)\,\mu/(2x^2)`$ and (4.1) (extended by monotone convergence to unbounded $`f\ge0`$)
the inner expectation is $`\int\Lambda(d\vec p)E_gh_x(c_xvp_0g^2)`$. As $`c_xv/(2x^2)=\frac{\kappa}{\pi(x^2+\kappa^2)}`$, the total is

```math
\int dx\,\frac{\kappa}{\pi(x^2+\kappa^2)}\int\Lambda(d\vec p)\,p_0\ E_g\Big[g^2F\Big(x,\frac{\pi(x^2+\kappa^2)}{\kappa\,p_0g^2}\Big)\Big].\tag{5.1}
```

With $`F=1`$ the left side is 1, so $`\int p_0d\Lambda=1`$ and $`p_0\Lambda(d\vec p)`$ is a probability law. The weight $`g^2`$ turns the chi-square law with 1 degree of freedom into the one with 3. By stationarity the left side is $`EF(K_\infty(e),K_\infty'(e))`$ for every fixed $`e`$. So $`K_\infty=\kappa\tan\theta`$ with $`\theta`$ uniform, and
$`K'_\infty=\pi(x^2+\kappa^2)/(\kappa p^*\chi_3^2)`$ with $`x=K_\infty`$ and independent factors. Then

```math
\frac{K'_\infty}{\pi(1+K_\infty^2)}=\frac{1}{p^*\chi_3^2}\cdot\frac{\kappa(1+\tan^2\theta)}{1+\kappa^2\tan^2\theta}=\frac{u(\theta)}{p^*\chi_3^2}.
```

The case without coupling is the same proof with $`H=A_0`$ and $`p_0=1`$, so $`P_0`$ is the law of $`u/\chi^2_3`$, and $`P_\Omega(\tau)=E[p^*P_0(p^*\tau)]`$.

*Total density.* Put the channel vector into block $`j`$ instead of block 0. Lemma 3 then holds with $`\kappa_j=\pi d_jv/2`$, since $`N_j/\alpha_j=\pi^2d_j^2`$. The rest of the proof is unchanged (Corollary 10 bounds all weights), and $`c_xv/(2x^2)`$ becomes $`\frac{\kappa_j}{\pi d_j(x^2+\kappa_j^2)}`$. With $`F=1`$ this gives
$`\int p_jd\Lambda=d_j`$. Summing over $`j`$, $`\Lambda(1)=G`$. $`\square`$

**Item 2.** The bound on the density of $`\Lambda`$ is Corollary 10(a). Integration over the other weights gives a bounded density of $`p_0`$, and a factor $`p_0`$ gives that of $`p^*`$. It remains to show the concentration. By Corollary 10(b), $`\Lambda/G`$ has a density in $`x`$ bounded by (3.2). Outside a $`\delta`$-neighborhood of
$`(d_j/G)_j`$ some $`|x_j|`$ is at least $`\epsilon=\epsilon(\delta,m)\gt 0`$, so $`S=\sum_j\sinh^2x_j\ge\sinh^2\epsilon`$. For $`\Omega\ge1`$ we split $`e^{-c_0\Omega^2S}\le e^{-\frac12c_0\Omega^2\sinh^2\epsilon}\,e^{-\frac12c_0S}`$. The integral of $`\prod(\cosh x_j)^Ce^{-c_0S/2}`$ is finite and does not depend on $`\Omega`$, and $`\Omega^C`$ is absorbed by the first factor.
So the mass is at most $`C_\delta e^{-c_\delta\Omega^2}`$. As $`p_0\le1`$, the law $`p_0\Lambda`$ of $`p^*`$ satisfies the same bound, up to the factor $`G`$. $`\square`$

**Item 3.** Suppose $`P_\Omega=P_0(\cdot/c)/c`$. Let $`\phi_0(s)=Ee^{is\log\tau_0}`$ with $`\tau_0`$ of law $`P_0`$, and $`\phi_*(s)=Ee^{-is\log p^*}`$. Then $`\phi_0(s)\phi_*(s)=\phi_0(s)c^{is}`$. As $`\phi_0\ne0`$ near $`s=0`$, $`|\phi_*(s)|=1`$ near 0, so $`p^*`$ is constant. This contradicts its bounded density. The map $`c\to\sup_\tau|F_\Omega(\tau)-F_0(\tau/c)|`$ is
continuous, positive, and tends to 1 as $`c\to0`$ and $`c\to\infty`$. So its infimum $`\Delta(\Omega)`$ is attained and positive. The laws at block size $`n`$, with and without coupling, converge weakly to laws with continuous distribution functions, hence uniformly in the sup distance, which is invariant under a common rescaling. So the finite-$`n`$ infimum converges to
$`\Delta(\Omega)`$. $`\square`$

**Item 4.** $`E[u]E[1/\chi_3^2]=1`$, because $`\frac1\pi\int_{-\pi/2}^{\pi/2}u\,d\theta=1`$ and $`E[1/\chi^2_3]=1`$. And $`E[1/p^*]=\Lambda(1)=G`$. So the mean is $`Gt_H`$. The chi-square density $`x^{1/2}e^{-x/2}/\sqrt{2\pi}`$ gives

```math
t^{5/2}P_0(t)=\frac{1}{\sqrt{2\pi}}E\big[u^{3/2}e^{-u/(2t)}\big],
```

which increases to $`C_0`$ as $`t\to\infty`$. So $`t^{5/2}P_\Omega(t)=E[(p^*)^{-3/2}(y^{5/2}P_0(y))|_{y=p^*t}]`$ increases to $`C_0E[(p^*)^{-3/2}]`$, which is finite by item 2. By the strict Jensen inequality $`E[(p^*)^{-3/2}]\gt (E[1/p^*])^{3/2}=G^{3/2}`$, since $`p^*`$ is not constant. $`\square`$

**Item 5.** *Small coupling.* Let $`\Omega\le1`$ and $`H_t=D+\sqrt tV`$. As in the proof of Lemma 6, now with all pairs $`a,b`$ and with $`q=\omega`$, $`\frac{d}{dt}E\Theta`$, for $`\Theta`$ a function of finitely many values of $`X_0,\dots,X_m,K_n`$, is at most $`Cs_*^2`$ times an expectation of a polynomial in the $`|X_c|`$ and $`\mathrm{Im}K_n`$ (here $`|G\omega|^2=2\mathrm{Im}K_n/\eta`$ replaces the bound by $`|q|^2`$). These moments are bounded
uniformly in $`n`$ and $`\Omega\le1`$ by Lemma 4 and the Gaussian law of $`\omega`$ given $`H`$. So $`E\Theta`$ at coupling $`\Omega`$ and at coupling 0 differ by at most $`C\Omega^2`$, uniformly in $`n`$, and
this passes to the limit $`n\to\infty`$. Hence, as $`\Omega\to0`$, $`(N,\nu_\omega,K_\infty)`$ converges in law to its counterpart for uncoupled blocks. There $`N`$ is the union of the levels of all blocks, and a fixed $`e`$ is almost surely not one of them. As $`N`$ is integer valued, the
probability that some level, of whatever weight, lies within $`\epsilon`$ of $`e`$ has a limit superior that tends to 0 with $`\epsilon`$. Away from all levels $`K_\infty`$ is analytic near $`e`$, and convergence in the upper half-plane extends to $`e`$, together with the derivative. So $`(K_\infty(e),K_\infty'(e))`$ converges
in law to the uncoupled pair, and $`P_\Omega\to P_0`$ weakly. (The joint convergence with $`N`$ is needed here: levels of the other blocks have small mass in $`\nu_\omega`$ and are not seen by $`K_\infty`$ in the upper half-plane.) With the notation of item 3, $`\phi_*(s)\to1`$ for $`s`$ near 0, so $`p^*\to1`$ in probability. The mean is $`G`$ for all $`\Omega\gt 0`$, so
$`E[1_{p^*\lt 1/2}/p^*]\to G-1`$. By Hölder $`E[1_{p^*\lt 1/2}/p^*]\le T(\Omega)^{2/3}P(p^*\lt \frac12)^{1/3}`$. The left side has a positive limit and the last factor tends to 0, so $`T(\Omega)\to\infty`$.

*Large coupling.* By item 2, $`p^*\to1/G`$ in probability, so $`P_\Omega\to P_0(\cdot/G)/G`$ weakly. The same splitting, with the extra factor $`p_0^{-1}\le C\prod(\cosh x_j)^{C}`$, shows that $`\int p_0^{-1}d\Lambda`$ over the complement of a neighborhood of $`(d_j/G)_j`$ is at most $`C_\delta e^{-c_\delta\Omega^2}`$. So $`p_0^{-1/2}`$ is uniformly integrable under $`\Lambda/G`$ for $`\Omega\ge1`$, and $`T(\Omega)=\int p_0^{-1/2}d\Lambda\to G\cdot G^{1/2}`$. $`\square`$

## 6. Remarks that are not part of the theorem

These come from formal expansions and are compared with simulation in `README.md`. They are not proved.

- **Small coupling, $`m=1`$.** To first order a level of block 1 at energy $`E`$ has $`p_0\approx s_0^2\sum_ig_i^2/(\lambda_i-E)^2`$ with $`\lambda_i`$ the levels of block 0. By item 1 without coupling, the sum has the law of $`\pi^2(1+c^2)/\chi_3^2`$ with $`c`$ a standard Cauchy variable. So the mean of its power $`-1/2`$ is
  $`\frac1\pi\cdot\frac2\pi\cdot\sqrt{8/\pi}`$. With three such levels per unit length, $`T(\Omega)\approx\frac{24}{\pi^2}\sqrt{\frac8\pi}\,\frac1\Omega\approx\frac{3.881}\Omega`$.
- **Large coupling, $`m=1`$.** The Gaussian approximation of $`e^{-\mathcal Q}`$ at its minimum gives the relative variance $`3/(\pi^2\Omega^2)`$ for $`p_0`$.
- **Block size.** The coupling widens the spectrum. First-order perturbation of the vector Dyson equation changes the local density of block 0 by the factor $`f=1-\frac{3\pi^2\Omega^2}{32\,n}`$, with $`n`$ the size of block 0 (the same for all $`J_{max}\ge1`$). To this order $`t_H`$ becomes $`ft_H`$ and $`\kappa`$ becomes $`f\kappa`$. So the
  asymptotic regime needs $`n\gg\Omega^2`$.
