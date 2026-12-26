# Which driven emitters beat linear interferometric sensitivity: statements and proofs

Notation used throughout. $`\|X\|_1`$ is the trace norm. $`\|X\|`$ without index is the operator norm for operators such as $`L`$.
$`X\circ Y=(XY+YX)/2`$. "State" means density matrix. "Invariant" means $`LV\subseteq V`$. $`W(M)=\{\langle x|M|x\rangle:|x|=1\}`$ is the
numerical range, and $`L|_V`$ is the restriction of $`L`$ to an invariant subspace $`V`$. Zero subspaces are never counted as subspaces.

## 0. Setting, formula and results

### 0.1 Setting

One emitter lives on $`\mathbb C^d`$ and obeys

$`\dot\rho=\mathcal L_t\rho=-i[H(t),\rho]+L\rho L^\dagger-\tfrac12\{L^\dagger L,\rho\},`$

with $`H(t)`$ Hermitian and integrable on bounded intervals. No bound on $`H`$ is assumed anywhere. $`E(t,s)`$ is the propagator, a completely
positive trace preserving (CPTP) map, and $`E^\dagger`$ is its adjoint. The output field $`a(t)`$ of the emitter starts in vacuum. Two
identical copies, with fields $`a`$ and $`b`$, feed the interferometer. The interferometer is $`R_\varphi=e^{-i\varphi G}`$ up to the sign of
$`\varphi`$, with $`G=i\int_0^T(a^\dagger b-b^\dagger a)dt`$.

The initial state $`\rho_i`$ is the same for both emitters. If it is mixed we purify it, which only raises the QFI. At time $`T`$ either the
emitters are kept (the state is the joint pure state $`\Omega`$ of emitters and light), or each emitter is projected with the same
projector $`P_f`$. Tracing out the emitters without projection only lowers the QFI, so all upper bounds hold for that case too. We allow any
$`0\le P_f\le 1`$ in Section 1. Let $`P_t=E^\dagger(T,t)P_f`$ and $`N^2=\mathrm{Tr}P_t\rho_t`$, which does not depend on $`t`$. $`N^2`$ is the success
probability of one emitter. The case $`P_f=1`$ is the case without projection. The question is about the light after the projection on a final state. The case without projection is a tool here, and we always say which case is meant.

### 0.2 The formula

$`\bar n=\int_0^T\mathrm{Tr}(L^\dagger P_tL\rho_t)dt/N^2`$ is the mean photon number of one emitter. For $`t\gt s`$ put
$`C^\chi=\mathrm{Tr}(P_tLE(t,s)(L\rho_s))/N^2=\langle a_ta_s\rangle`$ and $`C^g=\mathrm{Tr}(L^\dagger P_tE(t,s)(L\rho_s))/N^2=\langle a_t^\dagger a_s\rangle`$. Then

$`\mathrm{QFI}=8(\bar n+Q_2),\qquad Q_2=2\int_0^Tdt\int_0^tds K(t,s),\qquad K=|C^g|^2-|C^\chi|^2.\qquad(0.1)`$

This is formula (12) of arXiv:2504.05111. Derivation: the state is pure, so $`\mathrm{QFI}=4\mathrm{Var}G`$. The two copies are identical, so
$`\langle G\rangle=0`$. Expanding $`\langle G^2\rangle`$ into products of one-copy correlators gives
$`2\int\int(|\langle a_t^\dagger a_s\rangle|^2-|\langle a_ta_s\rangle|^2)dtds+2\bar n`$, where $`2\bar n`$ comes from the commutators.

For a joint state $`\Psi`$ of one emitter and its light at time $`T`$ we have $`a(t)\Psi=U(T,t)L\Psi(t)`$, where $`\Psi(t)`$ is the joint state at time $`t`$ and $`U(T,t)`$ the unitary joint evolution. So $`\|a(t)\Psi\|\le\|L\|`$ for a unit vector $`\Psi`$. This is used in Sections 2, 3 and 6.

**Determinant form.** Take $`P_f=1`$. Write $`f_t(X)=\mathrm{Tr}(LX)`$ and $`L\rho_s=A+iB`$ with $`A,B`$ Hermitian. Then $`C^\chi=f(EA)+if(EB)`$ and
$`C^g=\overline{f(EA)}+i\overline{f(EB)}`$, so

$`K(t,s)=4\,\mathrm{Im}\big(\overline{f_t(EA)}f_t(EB)\big)=:\kappa_t(EA,EB),\qquad\kappa_t(X,Y)=4\,\mathrm{Im}(\overline{f_t(X)}f_t(Y)).\qquad(0.2)`$

$`\kappa_t`$ is real bilinear and antisymmetric on Hermitian operators, and $`|\kappa_t(X,Y)|\le4\|L\|^2\|X\|_1\|Y\|_1`$. $`K`$ does not change when $`L\rho_s`$ is
multiplied by a phase $`e^{i\theta_s}`$, because $`(A,B)`$ is then rotated and a $`2\times2`$ determinant is invariant. It also does not change when
$`f_t`$ is multiplied by a phase. So we may choose $`\theta_s`$ such that $`e^{i\theta_s}L\rho_s=A_s+iB_s`$ with $`\mathrm{Tr}B_s=0`$ and
$`\alpha_s:=\mathrm{Tr}A_s=|\mathrm{Tr}L\rho_s|\ge0`$. We always do this.

### 0.3 The block condition

**Condition (N).** There are orthogonal invariant subspaces $`V_1\perp V_2`$ of $`L`$ and numbers $`z_i\in W(L|_{V_i})`$ with
$`\mathrm{Im}(z_1\bar z_2)\neq0`$.

If one of the two blocks is dark ($`L|_{V_2}=0`$), the pair does not satisfy (N).

### 0.4 Results

Two quantities must be kept apart. Let $`q_L(T)=q_L(T,p_0)`$ be the supremum of the QFI of the light at time $`T`$ over all $`H`$, all initial states and all final projections with success probability of the pair at least $`p_0\gt 0`$. This is the
quantity of the question. Let $`\hat q_L(T)`$ be the supremum over all $`H`$ and all initial states of the QFI of the joint pure state with the emitters kept (no projection). By Lemma 0.1 below $`q_L(T,p_0)\le\hat q_L(T)/p_0`$. All upper bounds hold for both.

1. **Theorem 1.** If $`L=|a\rangle\langle b|`$ has rank one (in particular $`L=\sqrt\gamma|g\rangle\langle e|`$ with any number of non-radiating levels), then
   $`\mathrm{QFI}\le8(9+8\sqrt2)\bar n\le163\,\bar n`$ for every $`H(t)`$, every $`T`$, every initial state and every final $`P_f`$.
2. **Theorem 2.** If (N) holds there are $`p_*(L)\gt 0`$ and $`c\gt 0`$ with $`q_L(T,p_0)\ge cT^2`$ for all $`p_0\le p_*(L)`$ and $`T\ge1`$, and $`\hat q_L(T)\ge cT^2`$. If (N) fails, there is $`\eta(L)\gt 0`$ with $`\hat q_L(T)\le C_LT^{2-\eta(L)}`$ and
   $`q_L(T,p_0)\le C_LT^{2-\eta(L)}/p_0`$ for every $`p_0\gt 0`$. So quadratic growth for some $`p_0\gt 0`$ is equivalent to (N), and there is a gap below it for each $`L`$.
3. **Theorem 3.** For each $`k\ge2`$ there is an $`L`$ on $`2k`$ levels for which (N) fails, $`\hat q_L(T)\ge0.4\,(512\,T)^{-1/k}T^2`$ for $`T\ge\max(22,4^k/512)`$, and $`q_L(T,p_0)\ge0.4\,(2^{15}T)^{-1/k}T^2`$ for $`p_0\le0.16`$ and $`T\ge T_k`$. So growth
   $`T^{2-1/k}`$ between linear and quadratic occurs in the setting of the question, first $`T^{3/2}`$ on four levels.
4. **Theorem 4.** If $`L`$ is a phase times a Hermitian operator, or if $`L`$ has no two orthogonal invariant subspaces, then $`\hat q_L(T)\le C_LT`$ and $`q_L(T,p_0)\le C_LT/p_0`$.
5. **Theorem 5.** Let $`d\le3`$. If (N) fails, then $`\hat q_L(T)\le C_LT`$ and $`q_L(T,p_0)\le C_LT/p_0`$. If (N) holds, then $`q_L(T,p_0)\ge cT^2`$ for $`p_0\le p_*(L)`$. So for at most three levels
   the QFI can grow faster than linearly if and only if (N) holds.

6. **Theorem 6.** Let $`L=M\oplus0`$ with one non-radiating level and an invertible radiating block $`M`$ on $`\mathbb C^n`$ without two orthogonal eigenvectors. Then (N) fails.
   For $`n\le3`$, $`q_L(T,p_0)\le C_LT/p_0`$. For $`n\ge3`$, $`q_L(T,p_0)\le C_LT^{2-2/(n-1)}/p_0`$. For $`n\ge4`$ and $`M`$ outside a null set, a pulsed drive and a pure final state give
   $`q_L(T,p_0)\ge c\,(T/\log T)^{2-2/(n-1)}`$ for every $`p_0\lt \frac14`$. The same bounds hold for $`\hat q_L`$ (without $`p_0`$). So for such $`L`$ the growth exponent is $`\max(1,2-\frac2{n-1})`$ for both quantities, with a possible logarithm: linear for $`n\le3`$, then $`\frac43,\frac32,\frac85,\dots`$

What stays open: for $`d\ge4`$, a criterion that separates linear from superlinear growth among the $`L`$ that fail (N), have two orthogonal
invariant subspaces, have rank at least two and are not a phase times a Hermitian operator. Theorem 6 determines the growth exponent up to a logarithm for a family of such $`L`$ (one non-radiating level, radiating block outside a null set), and both answers occur in it.

### 0.5 Two general lemmas

**Lemma 0.1 (transfer).** Let $`\Omega`$ be the joint pure state without projection, $`\Pi=P_f\otimes P_f\otimes1`$ with a projector $`P_f`$, and $`p=\|\Pi\Omega\|^2`$. Then
$`\mathrm{QFI}(\Pi\Omega/\sqrt p)\le\mathrm{QFI}(\Omega)/p`$.

*Proof.* $`G`$ acts on the light only, so $`\Pi`$ commutes with $`G`$. Let $`g=\langle\Omega|G|\Omega\rangle`$ and $`Z=(G-g)^2\ge0`$. The variance is the minimum of the
second moment over the centre, so
$`\mathrm{Var}_{\Pi\Omega/\sqrt p}(G)\le\langle\Pi\Omega|Z|\Pi\Omega\rangle/p=\|\Pi(G-g)\Omega\|^2/p\le\|(G-g)\Omega\|^2/p=\mathrm{Var}_\Omega(G)/p`$. Both states are pure, so
$`\mathrm{QFI}=4\mathrm{Var}`$. ∎

So an upper bound without projection gives the same bound with projection, up to the factor $`1/p_0`$. Without projection
$`\bar n\le\|L\|^2T`$. In Sections 2, 4 and 5 every upper bound is therefore proved for $`P_f=1`$ only.

**Lemma 0.2 (variance from two branches).** Let $`\Phi_1,\Phi_2`$ be vectors in (one emitter) ⊗ (its field), $`\Phi=\Phi_1+\Phi_2\ne0`$, and
$`A_{ij}(t)=\langle\Phi_i|a(t)|\Phi_j\rangle`$. The normalised state $`\Omega=\Phi\otimes\Phi/\|\Phi\|^2`$ satisfies

$`\mathrm{QFI}(\Omega)\ge\dfrac{4|I|^2}{2\|\Phi_1\|^2\|\Phi_2\|^2\|\Phi\|^4},\qquad I=2i\int_0^T\big(\overline{c_1'}c_2-c_1\overline{c_2'}\big)dt,`$

where $`c_i=\langle\Phi_i|a|\Phi\rangle`$ and $`c_i'=\langle\Phi|a|\Phi_i\rangle`$. If $`A_{12}=A_{21}=0`$ then $`|I|=4|\int\mathrm{Im}(A_{11}\overline{A_{22}})dt|`$.

*Proof.* Let $`\Theta=\Phi_1\otimes\Phi_2-\Phi_2\otimes\Phi_1`$. It is antisymmetric under exchange of the copies and $`\Omega`$ is symmetric, so $`\Theta\perp\Omega`$. For a unit vector
$`\hat\Theta\perp\Omega`$ we have $`\mathrm{Var}_\Omega G=\|(G-g)\Omega\|^2\ge|\langle\hat\Theta|G|\Omega\rangle|^2`$. Next $`\|\Theta\|^2=2\|\Phi_1\|^2\|\Phi_2\|^2-2|\langle\Phi_1|\Phi_2\rangle|^2\le2\|\Phi_1\|^2\|\Phi_2\|^2`$. $`G`$ is
antisymmetric under exchange, so $`\langle\Theta|G|\Phi\otimes\Phi\rangle=2\langle\Phi_1\otimes\Phi_2|G|\Phi\otimes\Phi\rangle`$. With
$`\langle\Phi_1|a^\dagger|\Phi\rangle=\overline{c_1'}`$ and $`\langle\Phi_2|b^\dagger|\Phi\rangle=\overline{c_2'}`$ this equals $`2i\int(\overline{c_1'}c_2-c_1\overline{c_2'})dt=I`$. If the cross terms vanish, $`c_i=c_i'=A_{ii}`$ and
$`I=2i\int(\overline{A_{11}}A_{22}-A_{11}\overline{A_{22}})dt=4\int\mathrm{Im}(A_{11}\overline{A_{22}})dt`$. ∎

**Corollary 0.3 (lower bound from two trajectories).** Let $`P_f=1`$, let $`H`$ be any drive and $`\psi_1\perp\psi_2`$ unit vectors of the emitter. Put $`x_i(t)=\mathrm{Tr}LE(t,0)(\psi_i\psi_i^\dagger)`$. There is a phase $`\theta`$ such that the initial state $`(\psi_1+e^{i\theta}\psi_2)/\sqrt2`$ gives

$`\mathrm{QFI}\ge8\Big(\int_0^T\mathrm{Im}(x_1\overline{x_2})dt\Big)^2.`$

*Proof.* Let $`\Psi_i`$ be the joint state that starts from $`\psi_i`$ and let $`A_{ij}`$ belong to $`\Psi_1,\Psi_2`$, so $`A_{ii}=x_i`$. The joint evolution is unitary, so $`\Psi_1\perp\Psi_2`$. Use Lemma 0.2 with $`\Phi_1=\Psi_1`$, $`\Phi_2=e^{i\theta}\Psi_2`$. Then $`c_1=A_{11}+e^{i\theta}A_{12}`$, $`c_1'=A_{11}+e^{-i\theta}A_{21}`$,
$`c_2=A_{22}+e^{-i\theta}A_{21}`$, $`c_2'=A_{22}+e^{i\theta}A_{12}`$. The $`\theta`$-average of $`\overline{c_1'}c_2-c_1\overline{c_2'}`$ is $`\overline{A_{11}}A_{22}-A_{11}\overline{A_{22}}+|A_{21}|^2-|A_{12}|^2`$, with imaginary part $`-2\mathrm{Im}(A_{11}\overline{A_{22}})`$. So some $`\theta`$ has
$`|I|\ge4|\int\mathrm{Im}(x_1\overline{x_2})dt|`$. Here $`\|\Phi_i\|=1`$ and $`\|\Phi\|^2=2`$, and Lemma 0.2 gives $`\mathrm{QFI}\ge4|I|^2/8`$. ∎

### 0.6 Relaxed controls

Let $`U_t`$ solve $`\dot U=-iHU`$, $`U_0=1`$. In the frame of $`U_t`$ the Hamiltonian disappears and $`L`$ becomes $`L_t=U_t^\dagger LU_t`$, a measurable path
in the compact orbit $`\mathcal O(L)=\{U^\dagger LU\}`$. $`K`$, traces and norms do not change. So all statements about arbitrary $`H`$ are statements about
arbitrary measurable paths in a compact set. A *relaxed control* on $`[0,\ell]`$ is a measurable family $`\mu_t`$ of probability measures on
$`\mathcal O(L)`$, with evolution $`\dot X=\int\mathcal D_M(X)d\mu_t(M)`$, $`\mathcal D_M(X)=MXM^\dagger-\frac12\{M^\dagger M,X\}`$. It is CPTP. The set of relaxed controls on
$`[0,\ell]`$ is compact and metrisable in the weak-* topology (Young measures). The generator is bounded and depends linearly and weak-* continuously on $`\mu`$, so the
propagator depends continuously on $`\mu`$, uniformly in $`t\in[0,\ell]`$. Consequently $`\int\int\psi_t(M,X_t)d\mu_t(M)dt`$ is continuous for every continuous $`\psi`$.
"For a.e. $`M`$" below means for almost every $`t`$ and $`\mu_t`$-almost every $`M`$.

**Lemma 0.4 (supports).** Let $`\sigma_t\ge0`$ evolve under a relaxed control. (a) The rank of $`\sigma_t`$ does not decrease. (b) On an interval where the rank is
constant, $`S_t=\mathrm{supp}\,\sigma_t`$ is invariant under a.e. $`M`$. (c) On such an interval there is an absolutely continuous unitary path $`W_t`$ with $`W_tS_0=S_t`$. After
conjugation with $`W_t`$ the support is a fixed space $`S`$, and operators supported on $`S`$ evolve by
$`\dot X=-i[h_t,X]+\int(mXm^\dagger-\frac12\{m^\dagger m,X\})d\mu_t`$, where $`m`$ is the restriction of the conjugated $`M`$ to $`S`$ and $`h_t`$ is Hermitian and integrable.

*Proof.* (a) Let $`V`$ be the solution of $`\dot V=-\frac12\int M^\dagger Md\mu_t\,V`$. It is invertible and $`\sigma_t\ge V\sigma_sV^\dagger`$ (drop the jump terms in the Dyson series). (b)
$`\sigma_t`$ is absolutely continuous (Lipschitz) and has constant rank, so on compact subintervals its nonzero eigenvalues stay away from zero and the projector $`Q_t`$ onto $`\ker\sigma_t`$ is
Lipschitz. From $`\sigma Q=0`$ we get $`\dot\sigma Q=-\sigma\dot Q`$, so $`Q\dot\sigma Q=0`$. The left side is $`\int QM\sigma M^\dagger Q\,d\mu_t`$, a sum of positive terms. So $`QM\sigma^{1/2}=0`$ for a.e. $`M`$, which is
$`MS_t\subseteq S_t`$. (c) Take $`\dot W=[\dot Q,Q]W`$ (Kato), which transports $`\mathrm{ran}(1-Q)`$. In the new frame an anti-Hermitian drift is added. The total drift
$`k=-\frac12\int M^\dagger M-ih'`$ must map $`S`$ into $`S`$, because the jumps do and $`\mathcal B(S)`$ contains the evolving full rank operator $`\sigma`$ (the block $`(1-P_S)k\sigma`$ of $`\dot\sigma`$ vanishes and $`\sigma`$ is
invertible on $`S`$). $`M S\subseteq S`$ gives $`P_SM^\dagger MP_S=m^\dagger m`$. So the restricted drift is $`-\frac12\int m^\dagger m-ih`$ with $`h=P_Sh'P_S`$. ∎

**Lemma 0.5 (lossless trace norm).** Let $`X_t`$ be Hermitian with $`\mathrm{Tr}X_t=0`$ under a relaxed control on $`[0,\ell]`$ and $`\|X_t\|_1=\|X_0\|_1\neq0`$ for all $`t`$. Then the positive
and negative parts evolve separately, $`X_t^\pm=E(t,s)X_s^\pm`$, and have orthogonal supports. There is an interval $`[\ell-\delta,\ell]`$ on which both ranks are constant, and there the two
supports are invariant under a.e. $`M`$.

*Proof.* $`\|E X_s^+-EX_s^-\|_1=\|X_s\|_1=\mathrm{Tr}EX_s^++\mathrm{Tr}EX_s^-`$. Two positive operators $`P,N`$ with $`\|P-N\|_1=\mathrm{Tr}P+\mathrm{Tr}N`$ have orthogonal supports: with $`S=\mathrm{sgn}(P-N)`$ we get
$`\mathrm{Tr}(1-S)P+\mathrm{Tr}(1+S)N=0`$, so $`S=1`$ on $`\mathrm{supp}P`$ and $`S=-1`$ on $`\mathrm{supp}N`$. Hence $`EX_s^\pm`$ are the parts of $`X_t`$. Ranks are integers, do not decrease
(Lemma 0.4a) and are lower semicontinuous. So they are constant on some interval $`[\ell-\delta,\ell]`$ (a jump at $`\ell`$ itself would contradict lower semicontinuity).
Lemma 0.4b applies. ∎

## 1. Rank one jump operators: a linear bound for every drive

**Theorem 1.** Let $`L=|a'\rangle\langle b'|`$ (any two vectors) on $`\mathbb C^d`$. For every $`H`$, $`T`$, $`\rho_i`$ and $`0\le P_f\le1`$ with $`\mathrm{Tr}P_f\rho_T\gt 0`$:
$`|Q_2|\le(8+8\sqrt2)\bar n`$ and $`\mathrm{QFI}\le8(9+8\sqrt2)\bar n`$. Here $`\bar n\le\|L\|^2T/N^2`$.

*Proof.*

**Step 0 (regularisation).** Replace $`\rho_i`$ by $`(1-\varepsilon)\rho_i+\varepsilon1/d`$ and $`P_f`$ by $`(1-\varepsilon)P_f+\varepsilon1`$. For fixed $`T`$ and $`H`$ both sides are continuous at $`\varepsilon=0`$ because $`N^2\gt 0`$. So we
assume $`\rho_t\gt 0`$ (Lemma 0.4a) and $`P_t\ge\varepsilon`$. For $`P_f`$ that is no projector, (0.1) serves as the definition of $`Q_2`$.

**Step 1 (removing the projection).** Put $`\sigma_t=P_t^{1/2}\rho_tP_t^{1/2}/N^2`$, $`\tilde L_t=P_t^{1/2}LP_t^{-1/2}`$ and $`\tilde E(t,s)(X)=P_t^{1/2}E(t,s)(P_s^{-1/2}XP_s^{-1/2})P_t^{1/2}`$. $`\tilde E`$ is completely positive and
$`\mathrm{Tr}\tilde E(X)=\mathrm{Tr}P_tE(\cdot)=\mathrm{Tr}P_sP_s^{-1/2}XP_s^{-1/2}=\mathrm{Tr}X`$. Its generator has the form $`kX+Xk^\dagger+\tilde LX\tilde L^\dagger`$, and trace preservation forces $`k+k^\dagger=-\tilde L^\dagger\tilde L`$. So it is a
Lindblad generator with jump operator $`\tilde L_t`$ and some Hamiltonian. Moreover $`\sigma_t=\tilde E\sigma_s`$, $`\mathrm{Tr}\sigma=1`$, and direct substitution gives
$`C^\chi=\mathrm{Tr}(\tilde L_t\tilde E(\tilde L_s\sigma_s))`$, $`C^g=\mathrm{Tr}(\tilde L_t^\dagger\tilde E(\tilde L_s\sigma_s))`$ and $`\mathrm{Tr}\tilde L^\dagger\tilde L\sigma=\mathrm{Tr}L^\dagger P_tL\rho_t/N^2`$. So we have the problem without projection for the
time dependent jump operator $`\tilde L_t`$, which still has rank one. We drop the tildes and write $`L_t=|a\rangle\langle b|`$ with $`|a|=1`$, and $`n(t)=\langle b|\sigma|b\rangle`$, $`\int_0^Tn\,dt=\bar n`$. As in 0.2 we multiply $`L_s\sigma_s`$ and $`f_t`$ by phases
such that $`\langle b|\sigma|a\rangle=\mathrm{Tr}L\sigma\geq0`$ at all times (absorb the phase in $`b`$). Then $`L_s\sigma_s=A_s+iB_s`$, $`\mathrm{Tr}B_s=0`$, and (0.2) holds with $`f(X)=\langle b|X|a\rangle`$.

**Step 2 (the metric).** For Hermitian $`X`$ let $`Y`$ be the unique Hermitian solution of $`X=\sigma\circ Y`$. Put $`\langle X,X'\rangle_\sigma=\mathrm{Tr}XY'`$, a real inner product, $`\|X\|_\sigma^2=\mathrm{Tr}\sigma Y^2`$. Along the evolution

$`\frac{d}{dt}\|X_t\|_\sigma^2=-D_t(X_t),\qquad D(X)=\mathrm{Tr}\,\sigma\,[L,Y]^\dagger[L,Y].\qquad(1.1)`$

Indeed $`\|X\|_\sigma^2=\mathrm{Tr}\sigma Y^2`$ and $`\dot X=\dot\sigma\circ Y+\sigma\circ\dot Y`$ give $`\frac{d}{dt}\mathrm{Tr}\sigma Y^2=2\mathrm{Tr}\dot XY-\mathrm{Tr}\dot\sigma Y^2`$. With the adjoint generator $`\mathcal L^\dagger`$ this is
$`\mathrm{Tr}\sigma(\mathcal L^\dagger(Y)Y+Y\mathcal L^\dagger(Y)-\mathcal L^\dagger(Y^2))`$, and the bracket equals $`-[L,Y]^\dagger[L,Y]`$ (the Hamiltonian part is a derivation and cancels).

**Step 3 (rank one inequalities).** Let $`y=\langle a|Y|a\rangle\in\mathbb R`$ and $`c=Ya-ya\perp a`$. Then $`[L,Y]=|a\rangle\langle(Y-y)b|-|c\rangle\langle b|`$. Since $`a\perp c`$,

$`D(X)=p+q,\qquad p=\|\sigma^{1/2}(Y-y)b\|^2,\qquad q=|c|^2n.`$

Let $`w=\langle b|\sigma|c\rangle`$ and $`w'=\langle(Y-y)b|\sigma|a\rangle`$. Since $`\sigma\le1`$, $`|w|\le\sqrt n\|\sigma^{1/2}c\|\le\sqrt q`$ and $`|w'|\le\sqrt p`$. We compute the following three functionals.

- $`\langle A,X\rangle_\sigma+i\langle B,X\rangle_\sigma=\mathrm{Tr}(L\sigma Y)=\langle b|\sigma Y|a\rangle=y\langle b|\sigma|a\rangle+w`$. The first term is real. So $`|\langle B,X\rangle_\sigma|=|\mathrm{Im}\,w|\le\sqrt{D(X)}`$.
- $`f(X)=\frac12\langle b|\sigma Y+Y\sigma|a\rangle=y\langle b|\sigma|a\rangle+\frac12(w+w')`$. So $`f_2:=\mathrm{Im}f`$ obeys $`|f_2(X)|\le\frac12(\sqrt p+\sqrt q)\le\sqrt{D(X)/2}`$.
- $`f_1:=\mathrm{Re}f=\langle A,\cdot\rangle_\sigma+g_1`$ with $`g_1(X)=\frac12\mathrm{Re}(w'-w)`$, so $`|g_1(X)|\le\sqrt{D(X)/2}`$.

Also $`\|A\|_\sigma,\|B\|_\sigma\le\sqrt n`$: for Hermitian $`Y`$, $`\mathrm{Tr}(L\sigma Y)=\langle Y\sigma^{1/2}|L\sigma^{1/2}\rangle_{HS}`$ has modulus at most $`\|X\|_\sigma(\mathrm{Tr}L^\dagger L\sigma)^{1/2}`$, and $`\mathrm{Tr}L^\dagger L\sigma=n`$.

**Step 4 (two-copy energy).** Let $`z_t=\int_0^t(E(t,s)\otimes E(t,s))(A_s\otimes B_s-B_s\otimes A_s)ds`$, an antisymmetric tensor on two copies of the space of Hermitian operators, with the product inner product. By (0.2) and
$`K=4(f_1(A)f_2(B)-f_1(B)f_2(A))`$,

$`Q_2=8\int_0^T(f_1\otimes f_2)(z_t)dt.`$

Let $`\mathbb D(z)`$ be the quadratic form $`D\otimes\|\cdot\|^2_\sigma+\|\cdot\|_\sigma^2\otimes D`$. By (1.1) and antisymmetry $`\frac d{dt}\|z\|^2=-\mathbb D(z)+4\langle A\otimes B,z\rangle`$. Apply $`\langle A,\cdot\rangle`$ to the first factor and $`\langle B,\cdot\rangle`$ to the second. By Step 3
$`|\langle A\otimes B,z\rangle|\le\|A\|_\sigma\cdot((\|\cdot\|_\sigma^2\otimes D)(z))^{1/2}\le\sqrt n\sqrt{\mathbb D(z)/2}`$, because the two halves of $`\mathbb D`$ are equal on antisymmetric tensors. (For functionals $`u,v`$ with $`|u|\le\|\cdot\|`$ and $`|v|^2\le D`$ the bound
$`|(u\otimes v)(z)|^2\le(\|\cdot\|^2\otimes D)(z)`$ follows by writing $`z`$ in an orthonormal basis of the first factor and Cauchy–Schwarz.) From $`4\sqrt{n\mathbb D/2}\le\frac12\mathbb D+4n`$ and $`z_0=0`$:

$`\int_0^T\mathbb D(z_t)dt\le8\bar n.\qquad(1.2)`$

**Step 5 (output).** Split $`f_1=\langle A,\cdot\rangle+g_1`$.

First part: $`|(\langle A,\cdot\rangle\otimes f_2)(z)|\le\sqrt n\,(\frac12\cdot\frac12\mathbb D(z))^{1/2}=\frac12\sqrt{n\mathbb D(z)}`$. By Cauchy–Schwarz and (1.2) the time integral is at most $`\frac12\sqrt{\bar n\cdot8\bar n}=\sqrt2\,\bar n`$.

Second part: $`|(g_1\otimes f_2)(z_t)|\le\int_0^tds\,2\cdot\frac12\sqrt{D_t(E A_s)D_t(EB_s)}`$. For fixed $`s`$, (1.1) gives $`\int_s^TD_t(EA_s)dt\le\|A_s\|_\sigma^2\le n(s)`$ and the same for $`B_s`$. By Cauchy–Schwarz in $`t`$ the time integral of the second part is at most
$`\int_0^Tn(s)ds=\bar n`$.

So $`|Q_2|\le8(\sqrt2+1)\bar n`$ and $`\mathrm{QFI}=8(\bar n+Q_2)\le8(9+8\sqrt2)\bar n`$. The numerical value of $`8(9+8\sqrt2)`$ is below $`162.51`$. ∎

Remarks. The constant is not sharp. In a numerical search over piecewise constant drives for $`|g\rangle\langle e|`$ with at most one non-radiating level the largest value of $`\mathrm{QFI}/\bar n`$ was $`17.6`$ (`src/rank_one_search.py`), about nine times below $`162.51`$. A test of the final inequality on drives can therefore not detect a moderate error in the constant. For this reason the program also computes the intermediate quantities of Steps 4 and 5 along trajectories: the identity $`Q_2=8\int(f_1\otimes f_2)(z_t)dt`$, the energy balance before (1.2), and the ratio of each integral to its bound.

The bound needs no lower bound on the success probability when it is written with the photon number of the projected state. The dimension $`d`$, the number of non-radiating levels and the couplings do not enter. Rank one is used only in Step 3. For higher rank the
inequality $`|\mathrm{Im}\langle\cdot\rangle|\le C\sqrt D`$ fails, and by Theorems 2 and 3 no such bound can hold in general.

## 2. Quadratic growth is equivalent to condition (N)

**Theorem 2.** (a) If (N) holds there are a constant $`H`$ and $`c\gt 0`$ such that for every $`T\ge1`$ suitable initial states give $`\mathrm{QFI}\ge cT^2`$ without projection. With a suitable
pure final state the projected QFI is also at least $`cT^2`$ and the success probability of the pair is at least a constant $`p_*(L)\gt 0`$. The photon number is at least $`cT`$. So with projection the statement is for $`p_0\le p_*(L)`$, and we do not claim it for larger $`p_0`$.
(b) If (N) fails, there are $`\eta\in(0,1]`$ and $`C`$, depending only on $`L`$, with $`\mathrm{QFI}\le CT^{2-\eta}`$ without projection and $`\le CT^{2-\eta}/p`$ with projection of success probability $`p`$ (of the pair), for all $`T\ge1`$, all $`H`$ and all initial states.

### 2.1 Stationary amplitudes of a non-Hermitian block

For a matrix $`M`$ on $`\mathbb C^n`$ call $`\alpha=\mathrm{Tr}M\tau`$ a *stationary amplitude* of $`M`$ if $`\tau`$ is a state with $`-i[h,\tau]+M\tau M^\dagger-\frac12\{M^\dagger M,\tau\}=0`$ for some Hermitian $`h`$.

**Lemma 2.1.** If every stationary amplitude of $`M`$ is real, then $`M`$ is Hermitian.

*Proof.* Let $`V`$ be an $`M`$-invariant subspace and $`\tau`$ stationary for $`M|_V`$ with Hamiltonian $`h_V`$. Choose $`h`$ on $`\mathbb C^n`$ with $`V`$-block $`h_V`$ and $`(1-P_V)hP_V=\frac i2(1-P_V)M^\dagger MP_V`$. Then the drift $`-ih-\frac12M^\dagger M`$ maps $`V`$ to $`V`$, and $`P_VM^\dagger MP_V=(M|_V)^\dagger M|_V`$. So $`\tau`$ is
stationary for $`M`$ too. So we may pass to invariant subspaces.

*Eigenvectors.* If $`Mv=zv`$, $`|v|=1`$, then on $`V=\mathbb Cv`$ the state $`vv^\dagger`$ is stationary with amplitude $`z`$. So all eigenvalues of $`M`$ are real.

*Triangular form.* Take a Schur basis, so $`M`$ is upper triangular with real diagonal. If $`M`$ is not Hermitian it is not diagonal. Let $`k`$ be the smallest index such that the leading $`k\times k`$ block is not diagonal, and pass to the span of the first $`k`$ vectors. So
$`Me_i=\kappa_ie_i`$ for $`i\lt k`$ and $`Me_k=\mu e_k+\sum_{i\lt k}c_ie_i`$ with $`\kappa_i,\mu`$ real and $`c\ne0`$. In each eigenspace of the diagonal part on $`e_1,\dots,e_{k-1}`$ rotate the basis such that at most one $`c_i`$ is nonzero. The span of $`e_k`$ and the $`e_i`$ with $`c_i\neq0`$ is
invariant. Pass to it. Now all $`c_i\ne0`$ and the $`\kappa_i`$ are distinct. Rename so that $`i=1,\dots,r`$, and write $`e_0`$ for $`e_k`$.

*Rotation.* Let $`s_i\gt 0`$, $`\beta_i=\mathrm i\,s_i\bar c_i`$ and $`Z=\sum_i(\beta_i|e_0\rangle\langle e_i|-\bar\beta_i|e_i\rangle\langle e_0|)`$, anti-Hermitian. Let $`M'=e^{-\varepsilon Z}Me^{\varepsilon Z}=M+\varepsilon[M,Z]+O(\varepsilon^2)`$. Its entries in the basis $`(e_0,e_i)`$ are
$`M'_{ii}=\kappa_i+\varepsilon c_i\beta_i+O(\varepsilon^2)=\kappa_i+\mathrm i\varepsilon s_i|c_i|^2+O(\varepsilon^2)`$, $`M'_{0i}=\varepsilon(\mu-\kappa_i)\beta_i+O(\varepsilon^2)`$, $`M'_{ij}=\varepsilon c_i\beta_j+O(\varepsilon^2)`$ for $`i\ne j`$, $`M'_{i0}=c_i+O(\varepsilon)`$ and $`M'_{00}=\mu+O(\varepsilon)`$.

*Stationary state.* Look for $`\tau'=\mathrm{diag}(p_0,p_1,\dots,p_r)`$. The diagonal of $`M'\tau'M'^\dagger-\frac12\{M'^\dagger M',\tau'\}`$ vanishes if and only if $`p`$ is stationary for the Markov chain with rates $`|M'_{nm}|^2`$ from $`m`$ to $`n\neq m`$. Let $`p(\varepsilon)`$ be a stationary law. The balance at $`0`$ reads
$`p_0\sum_i|M'_{i0}|^2=\sum_i|M'_{0i}|^2p_i`$, so $`p_0=O(\varepsilon^2)`$. Put $`p_0=\varepsilon^2\pi`$ and $`y_i=|\beta_i|^2p_i`$. Dividing the balance at $`i`$ by $`\varepsilon^2`$ and letting $`\varepsilon\to0`$ along a subsequence gives

$`|c_i|^2\Big(\pi+\sum_{j\ne i}y_j\Big)=y_i\Big(\sum_{j\neq i}|c_j|^2+(\mu-\kappa_i)^2\Big),\qquad i=1,\dots,r.`$

These are the balance equations of a chain on $`\{0,1,\dots,r\}`$ with weights $`(\pi,y)`$, rates $`|c_i|^2`$ from every $`j\ne i`$ to $`i`$ and rates $`(\mu-\kappa_i)^2`$ from $`i`$ to $`0`$ (the balance at $`0`$ is $`\pi\sum|c_i|^2=\sum(\mu-\kappa_i)^2y_i`$). All sites $`1,\dots,r`$ communicate and are
reached from $`0`$. So the solution is unique up to a factor, and $`y_i\gt 0`$ for all $`i\geq1`$. It does not depend on $`s`$. Hence $`p(\varepsilon)`$ converges, with $`p_0\to0`$ and $`p_i\to C_s\,y_i/(s_i^2|c_i|^2)\gt 0`$. Choose the $`s_i`$ such that these limits are distinct. For small $`\varepsilon`$ all entries of $`p(\varepsilon)`$ are then distinct
and an off-diagonal Hermitian $`h`$ with $`-i[h,\tau']=`$ minus the off-diagonal part of $`M'\tau'M'^\dagger-\frac12\{M'^\dagger M',\tau'\}`$ exists, since $`[h,\tau']_{nm}=h_{nm}(p_m-p_n)`$ and the right side is Hermitian. So $`\tau'`$ is stationary and
$`\mathrm{Im\,Tr}M'\tau'=\varepsilon\sum_ip_is_i|c_i|^2+O(\varepsilon^2)\gt 0`$ for small $`\varepsilon`$. Rotating back gives a stationary amplitude of $`M`$ that is not real. This is a contradiction, so $`M`$ is Hermitian. ∎

**Lemma 2.2.** If $`V_1,V_2`$ satisfy (N), there are stationary amplitudes $`\alpha_i`$ of $`M_i=L|_{V_i}`$ with $`\mathrm{Im}(\alpha_1\bar\alpha_2)\ne0`$.

*Proof.* Suppose not. $`M_1,M_2\neq0`$ by (N). A nonzero $`M_i`$ has a nonzero stationary amplitude, because otherwise Lemma 2.1 applied to $`e^{i\theta}M_i`$ for all $`\theta`$ would make every $`e^{i\theta}M_i`$ Hermitian. Take $`\alpha_2\ne0`$ for $`M_2`$ and multiply $`L`$ by a phase such that $`\alpha_2\gt 0`$. All stationary amplitudes of $`M_1`$ are then real, so $`M_1`$ is
Hermitian. $`M_1`$ has a nonzero real stationary amplitude, so $`M_2`$ is Hermitian by the same argument. Then both numerical ranges are real, against (N). ∎

### 2.2 Proof of (a)

Take $`\alpha_i,\tau_i,h_i`$ from Lemma 2.2 and let $`J=\mathrm{Im}(\alpha_1\bar\alpha_2)\ne0`$. Let $`V_0=(V_1\oplus V_2)^\perp`$. Define $`H`$ by the diagonal blocks $`h_1,h_2,0`$, by $`P_0HP_i=\frac i2P_0L^\dagger LP_i`$ (and adjoints) and by $`P_1HP_2=0`$. Since $`\langle Lv_2|Lv_1\rangle=0`$ for $`v_i\in V_i`$, the drift $`-iH-\frac12L^\dagger L`$ maps
each $`V_i`$ to itself. So for an initial vector $`\psi_i\in V_i`$ the joint emitter and field state $`\Psi_i`$ stays in $`V_i\otimes`$ field, and its reduced state obeys the block equation with $`(h_i,M_i)`$.

Write $`\tau_i=\sum_mq^{(i)}_m|m_i\rangle\langle m_i|`$ (eigenvectors) and let $`x^{(i)}_m(t)=\mathrm{Tr}LE(t,0)|m_i\rangle\langle m_i|`$. Then $`\sum_mq_m^{(i)}x_m^{(i)}(t)=\alpha_i`$ for all $`t`$. So $`\sum_{m,m'}q^{(1)}_mq^{(2)}_{m'}\int_0^T\mathrm{Im}(x^{(1)}_m\overline{x^{(2)}_{m'}})dt=JT`$, and some pair $`(m,m')`$ satisfies
$`|\int_0^T\mathrm{Im}(x^{(1)}_m\overline{x^{(2)}_{m'}})dt|\ge|J|T`$. Corollary 0.3 with $`\psi_1=|m_1\rangle`$, $`\psi_2=|m'_2\rangle`$ gives

$`\mathrm{QFI}\ge8J^2T^2.\qquad(2.1)`$

*With projection.* Let $`e`$ run over an orthonormal basis of $`V_1`$ and $`e'`$ over one of $`V_2`$. Put $`\Phi_1^e=\langle e|\Psi_1\rangle`$, $`\Phi_2^{e'}=\langle e'|\Psi_2\rangle`$ (field vectors). Then $`\sum_{e}\langle\Phi_1^e|a|\Phi_1^e\rangle=x^{(1)}_m`$ and likewise for $`2`$. So for some pair $`(e,e')`$ the number
$`J'=\int\mathrm{Im}(A_{11}\overline{A_{22}})dt`$ formed with $`\Phi_1^e,\Phi_2^{e'}`$ satisfies $`|J'|\ge|J|T/d^2`$. Project on $`f_\theta=(e+e^{i\theta}e')/\sqrt2`$. The projected field vector is proportional to $`\Phi=\Phi_1^e+e^{-i\theta}\Phi_2^{e'}`$, and $`e^{-i\theta}\Phi_2`$ takes the role of $`\Phi_2`$ in Lemma 0.2.
The integrand of $`I`$ is $`\overline{c_1'}c_2-c_1\overline{c_2'}`$ with $`c_1=A_{11}+e^{-i\theta}A_{12}`$, $`c_1'=A_{11}+e^{i\theta}A_{21}`$, $`c_2=A_{22}+e^{i\theta}A_{21}`$, $`c_2'=A_{22}+e^{-i\theta}A_{12}`$. The $`\theta`$-average of $`\overline{c_1'}c_2-c_1\overline{c_2'}`$ is
$`\overline{A_{11}}A_{22}+|A_{21}|^2-A_{11}\overline{A_{22}}-|A_{12}|^2`$, whose imaginary part is $`-2\mathrm{Im}(A_{11}\overline{A_{22}})`$. So for some $`\theta`$ we have $`|I|\ge4|J'|\ge4|J|T/d^2`$.

All norms $`\|\Phi_i\|`$ are at most $`1`$ and $`\|\Phi\|\le2`$, so Lemma 0.2 gives $`\mathrm{QFI}\ge4|I|^2/32\ge2J^2T^2/d^4`$. The success probability of one emitter is $`\|\Phi\|^2/4`$. It is bounded below: $`|c_i|,|c_i'|`$ are matrix elements between $`\Phi`$ and $`\Phi_i`$, and
(with $`\|a(t)\Psi_i\|\le\|L\|`$ from 0.2) $`|\langle\Phi|a|\Phi_1\rangle|\le\|\Phi\|\,\|a\Psi_1\|\le\|\Phi\|\|L\|`$, $`|\langle\Phi_1|a|\Phi\rangle|\le\|a\Phi\|\le2\|L\|`$. So $`|I|\le8T\|\Phi\|\|L\|^2`$ and $`\|\Phi\|\ge|J|/(2d^2\|L\|^2)`$.

*Photon number.* Without projection the flux in state $`\rho`$ is $`\mathrm{Tr}L^\dagger L\rho\ge\frac12|x^{(1)}|^2`$ and $`\int|x^{(1)}_mx^{(2)}_{m'}|dt\ge|J|T`$, so $`\bar n\ge J^2T/(2\|L\|^2)`$ by Cauchy–Schwarz. With projection, $`|\int\langle\cdot\rangle|`$ is treated in the same way:
$`|I|\le2\int(|c_1'||c_2|+|c_1||c_2'|)dt`$ with $`|c_2|,|c_1|\le\|a\Phi\|`$ and $`|c_i'|\le2\|L\|`$ gives $`\int\|a\Phi\|dt\ge|I|/(8\|L\|)`$, so $`\int\|a\Phi\|^2dt\ge cT`$. ∎

### 2.3 Proof of (b)

By Lemma 0.1 it is enough to treat $`P_f=1`$, and $`\bar n\le\|L\|^2T`$. So we have to bound $`Q_2`$. We work in the frame of 0.6 with $`L_t\in\mathcal O(L)`$.

**The metric.** Let $`\sigma`$ be a state, $`\tau=\sigma^{1/2}`$, $`Z\ge1`$ and $`X`$ Hermitian with $`-Z\sigma\le X\le Z\sigma`$. Then $`X=\tau R\tau`$ with $`R=R^\dagger`$, $`\|R\|\le Z`$. In an eigenbasis $`\sigma=\mathrm{diag}(p_i)`$ let $`Y_{ij}=2X_{ij}/(p_i+p_j)`$ if $`p_ip_j\gt 0`$ and $`Y_{ij}=0`$ otherwise. $`Y`$ is Hermitian and $`X=\sigma\circ Y`$. Put

$`a=Y\tau,\qquad a_{ij}=g(p_i,p_j)R_{ij},\quad g(p,p')=\frac{2\sqrt p\,p'}{p+p'},\qquad\|X\|_\sigma^2:=\mathrm{Tr}\sigma Y^2=\|a\|_2^2.`$

Since $`0\le g(p,p')\le\min(2\sqrt p,\sqrt{p'})`$, $`g`$ is continuous on $`[0,1]^2`$ with $`g=0`$ if $`pp'=0`$. So $`a`$ is a continuous function of $`(\sigma,R)`$ for all Hermitian $`R`$ with $`\|R\|\le Z`$, and $`\|a\|_2^2\le\sum_{ij}p_j|R_{ij}|^2\le Z^2`$. Also $`\mathrm{ran}\,a\subseteq\mathrm{ran}\,\sigma`$ and $`X=\frac12(a\tau+\tau a^\dagger)`$.

**Lemma 2.3 (loss identity).** Let $`E(X)=\sum_rW_rXW_r^\dagger`$ be trace preserving (sum or integral), $`\sigma'=E\sigma`$, $`X'=EX`$, and let $`Y'`$ belong to $`(\sigma',X')`$. Then $`-Z\sigma'\le X'\le Z\sigma'`$ and

$`\sum_r\|W_rY\tau-Y'W_r\tau\|_2^2=\|X\|_\sigma^2-\|X'\|_{\sigma'}^2.`$

*Proof.* The first claim is positivity of $`E`$. Expand the square. $`\sum_r\|W_rY\tau\|_2^2=\mathrm{Tr}E(Y\sigma Y)=\mathrm{Tr}\sigma Y^2`$. $`\sum_r\|Y'W_r\tau\|_2^2=\mathrm{Tr}Y'^2\sigma'=\|X'\|^2_{\sigma'}`$. The cross term is
$`-2\mathrm{Re}\sum_r\mathrm{Tr}Y'W_rY\sigma W_r^\dagger=-\mathrm{Tr}Y'E(Y\sigma+\sigma Y)=-2\mathrm{Tr}Y'X'=-2\|X'\|^2_{\sigma'}`$. ∎

**The static function.** Let $`\mathcal K`$ be the set of triples $`(\sigma,R_A,R_B)`$ with a state $`\sigma`$ and Hermitian $`R_A,R_B`$ of norm at most $`Z`$. It is compact and semialgebraic. To a triple belong $`\tau`$, $`A=\tau R_A\tau`$, $`B=\tau R_B\tau`$, the matrices $`a,b`$ as above, and

$`\kappa=4\mathrm{Im}(\overline{\mathrm{Tr}LA}\,\mathrm{Tr}LB),\qquad\mathcal S=\sum_{c\in\{a,b\}}\sum_{i,j=0}^d\big\|(L^j\tau)^\dagger L^ic-(L^jc)^\dagger L^i\tau\big\|_2.`$

Both are continuous on $`\mathcal K`$. They are semialgebraic, because $`\tau,a,b`$ are defined from $`(\sigma,R_A,R_B)`$ by polynomial equations and inequalities with quantifiers over real variables (a unitary matrix that diagonalises $`\sigma`$, and the eigenvalues), which the Tarski–Seidenberg theorem removes.

**Lemma 2.4.** If (N) fails, then $`\kappa=0`$ at every point of $`\mathcal K`$ with $`\mathcal S=0`$.

*Proof.* Let $`S_0`$ be the span of the ranges of $`L^i\tau`$, $`0\le i\le d-1`$. By Cayley–Hamilton it is the smallest $`L`$-invariant subspace that contains $`\mathrm{ran}\,\sigma`$. Let $`c=a`$ or $`b`$. Define $`Y_c`$ on $`S_0`$ by $`\sum_{i\le d}L^i\tau\xi_i\mapsto\sum_{i\le d}L^ic\,\xi_i`$. The values lie in $`S_0`$ because $`\mathrm{ran}\,c\subseteq\mathrm{ran}\,\tau`$.
It is well defined: if $`\sum_iL^i\tau\xi_i=0`$, then $`\mathcal S=0`$ gives $`\langle L^j\tau\zeta|\sum_iL^ic\xi_i\rangle=\langle L^jc\zeta|\sum_iL^i\tau\xi_i\rangle=0`$ for all $`j\le d`$ and $`\zeta`$, so the vector $`\sum_iL^ic\xi_i\in S_0`$ is orthogonal to $`S_0`$ and vanishes. In the same way $`\mathcal S=0`$ says that $`Y_c`$ is Hermitian. For $`i\le d-1`$ we have
$`Y_cL(L^i\tau\xi)=L^{i+1}c\xi=LY_c(L^i\tau\xi)`$. These vectors span $`S_0`$, so $`Y_c`$ commutes with $`m=L|_{S_0}`$. Finally $`c=Y_c\tau`$, so $`A=\frac12(a\tau+\tau a^\dagger)=\sigma\circ Y_a`$ and $`B=\sigma\circ Y_b`$.

Let $`\mathcal Y`$ be the $`*`$-algebra generated by $`1,Y_a,Y_b`$ on $`S_0`$. $`m`$ commutes with $`\mathcal Y`$, since the generators are Hermitian. Let $`1=e_1+\dots+e_r`$ be a decomposition into minimal orthogonal projections of $`\mathcal Y`$. The subspaces $`e_jS_0`$ are invariant under $`L`$ and mutually orthogonal.

*Case 1: $`me_j\neq0`$ for at least two $`j`$, say $`1`$ and $`2`$.* Take $`0\ne z\in W(m|_{e_2S_0})`$. Failure of (N) gives $`W(m|_{e_jS_0})\subset\mathbb Rz`$ for all $`j\neq2`$. In particular $`W(m|_{e_1S_0})`$ contains a nonzero element of $`\mathbb Rz`$, so also $`W(m|_{e_2S_0})\subset\mathbb Rz`$. An operator with real numerical range is Hermitian, so $`m=e^{i\theta}k`$ with $`k`$ Hermitian. Then
$`\mathrm{Tr}LA,\mathrm{Tr}LB\in e^{i\theta}\mathbb R`$ and $`\kappa=0`$.

*Case 2: $`me_j=0`$ for all $`j\ge2`$.* $`m`$ commutes with $`Y_a`$, so $`\mathrm{Tr}LA=\frac12\mathrm{Tr}\sigma(Y_am+mY_a)=\mathrm{Tr}\sigma Y_am`$. We have $`m=me_1=e_1m`$ and $`(1-e_1)Y_ae_1m=(1-e_1)Y_am=(1-e_1)mY_a=0`$. By minimality $`e_1Y_ae_1=y_ae_1`$ with $`y_a`$ real. So $`\mathrm{Tr}LA=y_a\mathrm{Tr}\sigma m`$ and $`\mathrm{Tr}LB=y_b\mathrm{Tr}\sigma m`$. Again $`\kappa=0`$. ∎

By the Łojasiewicz inequality for continuous semialgebraic functions on a closed and bounded semialgebraic set (stated for example in the abstract of arXiv:2211.10034) and Lemma 2.4 there are $`\eta_0\in(0,1]`$ and $`C`$, depending only on $`L`$ and $`Z`$, with

$`|\kappa|\le C\,\mathcal S^{\eta_0}\quad\text{on }\mathcal K.\qquad(2.2)`$

If $`L`$ is replaced by $`U^\dagger LU`$, both sides stay the same after conjugation of the triple with $`U`$. So (2.2) holds with the same constants for every operator in $`\mathcal O(L)`$.

**Lemma 2.5 (one window).** Let (N) fail. There are $`\eta_1\gt 0`$ and $`C`$, depending only on $`L`$ and $`Z`$, such that for every control on $`[0,1]`$ and all trajectories $`\sigma_t,A_t,B_t`$ with $`-Z\sigma_t\le A_t,B_t\le Z\sigma_t`$

$`\int_0^1|\kappa_t(A_t,B_t)|dt\le C\,l^{\eta_1},\qquad l=\mathcal J(0)-\mathcal J(1),\quad\mathcal J(t)=\|A_t\|_{\sigma_t}^2+\|B_t\|_{\sigma_t}^2.`$

*Proof.* By Lemma 2.3 $`\mathcal J`$ is nonincreasing, and $`\mathcal J\le2Z^2`$. We prove the bound with $`l`$ replaced by any $`l'\ge l`$, $`0\lt l'\le2Z^2+1`$ (this covers $`l=0`$), and write $`l`$ for $`l'`$. Let $`0\lt \delta\le1`$. Divide $`[0,1]`$ into intervals of length at most $`\delta`$ and $`\mathcal O(L)`$ into at most $`C\delta^{-D}`$ Borel sets of diameter at most $`\delta`$, where $`D=2d^2`$. This gives at most $`C\delta^{-D-1}`$
measurable cells $`\mathcal T\subseteq[0,1]`$. Let $`\mu\in(0,1)`$. For $`t\in\mathcal T`$ let $`m(t)`$ be the measure of $`\{s\in\mathcal T:s\gt t\}`$. The $`t\in\mathcal T`$ with $`m(t)\le\mu`$ form a set of measure at most $`\mu`$. Together these exceptional times have measure at most $`C\delta^{-D-1}\mu`$, and $`|\kappa_t|\le C`$ there.

Let $`t\in\mathcal T`$ with $`m(t)\gt \mu`$ and let $`s_*`$ be the right end of the interval of $`\mathcal T`$. The Dyson expansion of $`E(s_*,t)`$ has the Kraus operators $`Z_0=V(s_*,t)`$ and $`Z_i(s_1,\dots,s_i)=V(s_*,s_i)L_{s_i}V(s_i,s_{i-1})\cdots L_{s_1}V(s_1,t)`$, $`t\lt s_1\lt \dots\lt s_i\lt s_*`$, where $`V`$ is the no-jump propagator. Apply Lemma 2.3 to $`A`$ and $`B`$ and add. The total is at most $`l`$. For
$`1\le i\le d`$ the simplex $`\{s_1\lt \dots\lt s_i\}`$ in $`\{s\in\mathcal T:s\gt t\}`$ has measure $`m(t)^i/i!\ge\mu^d/d!`$. So for each $`i\le d`$ there is a choice of times in $`\mathcal T`$ such that for $`c=a_t,b_t`$ and the corresponding $`Y'_c`$ at time $`s_*`$

$`Z_ic=Y_c'Z_i\tau_t+\mathcal E_{i,c},\qquad\|\mathcal E_{i,c}\|_2\le\epsilon:=(d!\,l\,\mu^{-d})^{1/2}.`$

(For $`i=0`$ no choice is needed.) $`Y_c'`$ is Hermitian, so $`(Z_j\tau)^\dagger Y_c'Z_i\tau=(Y_c'Z_j\tau)^\dagger Z_i\tau`$ and hence $`\|(Z_j\tau)^\dagger Z_ic-(Z_jc)^\dagger Z_i\tau\|_2\le C\epsilon`$ for $`0\le i,j\le d`$. This relation does not contain $`Y_c'`$, which may be large. All times lie in an interval of length $`\delta`$ and all $`L_{s}`$ in it are within $`\delta`$ of $`L_t`$. So
$`\|Z_i-L_t^i\|\le C\delta`$, and $`\|\tau\|_2,\|c\|_2\le Z`$. Therefore $`\mathcal S\le C(\epsilon+\delta)`$ for the triple at time $`t`$ and the operator $`L_t`$, and by (2.2) $`|\kappa_t(A_t,B_t)|\le C(\epsilon+\delta)^{\eta_0}`$. In total

$`\int_0^1|\kappa_t|dt\le C\delta^{-D-1}\mu+C\big((l\mu^{-d})^{1/2}+\delta\big)^{\eta_0}.`$

Take $`\mu=\frac12\delta^{D+2}`$ and $`\delta=c\,l^{\beta}`$ with $`\beta=(2+d(D+2))^{-1}`$ and $`c`$ so small that $`\delta\le1`$. Then $`(l\mu^{-d})^{1/2}\le C\delta`$, and the bound is $`C\delta^{\eta_0}\le Cl^{\beta\eta_0}`$. So $`\eta_1=\beta\eta_0`$. ∎

**Conclusion.** Fix $`s\in[0,T]`$. Let $`A,B`$ be the parts of $`e^{i\theta_s}L\rho_s`$, $`Z_s=\mathrm{Tr}(\rho_s+|A|+|B|)`$ and $`Z=1+2\|L\|`$. Then $`1\le Z_s\le Z`$. Put $`\sigma=(\rho_s+|A|+|B|)/Z_s`$, so $`-Z\sigma\le A,B\le Z\sigma`$. Evolve $`\sigma,A,B`$ from time $`s`$ on. Then $`K(t,s)=\kappa_t(A_t,B_t)`$. Divide $`[s,T]`$ into unit windows and a rest
of length below $`1`$. The losses $`l_k`$ of $`\mathcal J`$ in the windows have sum at most $`2Z^2`$. By Lemma 2.5 and Hölder's inequality

$`\int_s^T|K(t,s)|dt\le C+C\sum_{k\le T}l_k^{\eta_1}\le C+CT^{1-\eta_1}(2Z^2)^{\eta_1}\le CT^{1-\eta_1}\qquad(T\ge1).`$

Integration over $`s`$ gives $`|Q_2|\le2\int_0^T\int_s^T|K|dtds\le CT^{2-\eta_1}`$, uniformly in $`H`$ and $`\rho_i`$. With $`\mathrm{QFI}=8(\bar n+Q_2)`$ this proves (b) with $`\eta=\eta_1`$ (we may take $`\eta_1\le1`$). ∎

The exponent from this proof is far from optimal. By Theorem 3 no $`\eta`$ works for all $`L`$, because $`\eta(L)\le\frac1k`$ for the operator with chains of length $`k`$.

## 3. Growth between linear and quadratic without condition (N)

**The operator.** Let $`k\ge2`$ and let $`w_0,\dots,w_{k-1},x_0,\dots,x_{k-1}`$ be a basis of $`\mathbb C^{2k}`$ of unit vectors that are mutually orthogonal except $`\langle w_1|x_0\rangle=\langle w_0|x_1\rangle=\frac12`$. (The Gram matrix is a direct sum of $`1`$'s and two blocks with rows $`(1,\frac12),(\frac12,1)`$. It is positive definite.) Let
$`Lw_j=w_{j-1}`$, $`Lx_j=x_j+x_{j-1}`$, with $`w_{-1}=x_{-1}=0`$.

**Theorem 3.** (N) fails for $`L`$. For every $`T\ge\max(22,4^k/512)`$ there is a constant $`H=H_T`$ and an initial state such that without projection
$`\mathrm{QFI}\ge\frac4{\pi^2}(512\,T)^{-1/k}T^2`$, and $`\bar n\geq0.2\,T`$. With projection on a suitable pure final state
$`\mathrm{QFI}\ge\frac4{\pi^2}(2^{15}T)^{-1/k}T^2`$ for $`T\geq T_k`$, with success probability of each emitter at least $`0.4`$ and photon number at least $`c_kT`$. The number $`T_k`$ is not made explicit.

These bounds describe the growth for large $`T`$ and are far from sharp at small $`T`$. For $`k=2`$ and $`T=22`$ the first one is $`1.8`$, below the trivial part $`8\bar n`$ of the QFI. With $`\bar n`$ near $`T/2`$ it exceeds $`8\bar n`$ only for $`T`$ above about $`5\cdot10^4`$.

*Proof.* **(N) fails.** $`L`$ has the eigenvalues $`0`$ and $`1`$ with one Jordan chain each. An invariant subspace is the sum of its intersections with the two generalised eigenspaces, so it is $`A_i\oplus B_j`$ with $`A_i=\mathrm{span}(w_0..w_{i-1})`$, $`B_j=\mathrm{span}(x_0..x_{j-1})`$. Two orthogonal ones cannot share $`w_0`$ or $`x_0`$, so they are $`A_i`$ and $`B_j`$ with $`i,j\ge1`$. If $`i\ge2`$ then
$`\langle w_1|x_0\rangle\ne0`$, and if $`j\ge2`$ then $`\langle w_0|x_1\rangle\neq0`$. So $`i=j=1`$, with numerical ranges $`\{0\}`$ and $`\{1\}`$, and $`\mathrm{Im}(0\cdot1)=0`$.

**Two almost invariant orthogonal vectors.** Let $`0\lt \varepsilon\le\frac12`$, $`\lambda=i\varepsilon`$, $`v=\sum_j\lambda^jw_j`$, $`u=\sum_j\lambda^jx_j`$. Then $`|v|^2=|u|^2=\nu:=\sum_{j\lt k}\varepsilon^{2j}`$ and $`\langle v|u\rangle=\frac12(\bar\lambda+\lambda)=0`$. Moreover $`Lv=\lambda v-\lambda^kw_{k-1}`$ and $`Lu=(1+\lambda)u-\lambda^kx_{k-1}`$. Let $`\hat v=v/\sqrt\nu`$, $`\hat u=u/\sqrt\nu`$,
$`\alpha_v=\langle\hat v|L\hat v\rangle`$, $`\alpha_u=\langle\hat u|L\hat u\rangle`$, $`r_v=(L-\alpha_v)\hat v\perp\hat v`$, $`r_u=(L-\alpha_u)\hat u\perp\hat u`$. A direct computation gives

$`\alpha_v=ih,\quad\alpha_u=1+ih,\quad h=\varepsilon(1-\varepsilon^{2k-2}/\nu)\ge\tfrac34\varepsilon,\quad\|r_v\|,\|r_u\|\le\varepsilon^k/\sqrt\nu\leq\varepsilon^k.\qquad(3.1)`$

Here $`r_v=-\frac{\lambda^k}{\sqrt\nu}(w_{k-1}-\hat v\langle\hat v|w_{k-1}\rangle)`$ and $`r_u=-\frac{\lambda^k}{\sqrt\nu}(x_{k-1}-\hat u\langle\hat u|x_{k-1}\rangle)`$.

**The Hamiltonian.** We want a Hermitian $`H`$ with

$`(-iH-\tfrac12L^\dagger L)\hat v\in-\bar\alpha_vr_v+\mathbb C\hat v,\qquad(-iH-\tfrac12L^\dagger L)\hat u\in-\bar\alpha_ur_u+\mathbb C\hat u.\qquad(3.2)`$

This prescribes the columns $`H\hat v`$ and $`H\hat u`$ up to the diagonal entries. A Hermitian $`H`$ exists if and only if the two prescriptions agree on the entry between $`\hat u`$ and $`\hat v`$. With $`X=\langle L\hat u|L\hat v\rangle`$, $`P=\langle\hat u|r_v\rangle`$, $`Q=\langle r_u|\hat v\rangle`$ the first gives $`\langle\hat u|H\hat v\rangle=i(\frac12X-\bar\alpha_vP)`$, the second gives
$`\overline{\langle\hat v|H\hat u\rangle}=-i(\frac12X-\alpha_uQ)`$. They agree if and only if $`X=\bar\alpha_vP+\alpha_uQ`$. Since $`X=\bar\alpha_uP+\alpha_vQ+\langle r_u|r_v\rangle`$ and $`\alpha_u-\alpha_v=1`$, this is

$`P-Q+\langle r_u|r_v\rangle=0.\qquad(3.3)`$

For $`k\ge3`$ the vectors $`w_{k-1}`$ and $`x_{k-1}`$ are orthogonal to each other, $`w_{k-1}\perp u`$ and $`x_{k-1}\perp v`$. So all three terms vanish. For $`k=2`$: $`\langle u|w_1\rangle=\frac12=\langle x_1|v\rangle`$ and $`\lambda^2=-\varepsilon^2`$, so $`P=\frac{\varepsilon^2}{2\nu}=Q`$. And $`\langle r_u|r_v\rangle`$ is a multiple of
$`\langle x_1|w_1\rangle-\langle x_1|\hat v\rangle\langle\hat v|w_1\rangle-\langle x_1|\hat u\rangle\langle\hat u|w_1\rangle+\langle x_1|\hat u\rangle\langle\hat u|\hat v\rangle\langle\hat v|w_1\rangle=0-\frac{\bar\lambda}{2\nu}-\frac{\lambda}{2\nu}+0=0`$. So (3.3) holds for every $`k\ge2`$ and $`H`$ exists. The remaining entries of $`H`$ are set to zero.

**Branches stay close to coherent light.** For $`\alpha\in\mathbb C`$ the pair $`(L-\alpha,\ H+\frac i2(\bar\alpha L-\alpha L^\dagger))`$ describes the same dynamics after the field is displaced by the constant amplitude $`\alpha`$. Its no-jump generator is $`k_\alpha=-iH-\frac12L^\dagger L+\bar\alpha L-\frac12|\alpha|^2`$. By (3.2),
$`k_{\alpha_v}\hat v=\zeta\hat v`$, and taking the real part of $`\langle\hat v|\cdot|\hat v\rangle`$ gives $`\mathrm{Re}\zeta=-\frac12\|L\hat v\|^2+\frac12|\alpha_v|^2=-\frac12\|r_v\|^2`$. So the joint state $`\Psi_v`$ that starts in $`\hat v`$ has overlap $`e^{-\|r_v\|^2T/2}`$ in modulus with
$`\hat v\otimes|\alpha_v\rangle`$, where $`|\alpha\rangle`$ is the coherent state with constant amplitude $`\alpha`$ on $`[0,T]`$. Let $`\hat\Psi_v`$ be this vector times the phase that makes the overlap positive. Then $`\|\Psi_v-\hat\Psi_v\|^2=2-2e^{-\|r_v\|^2T/2}\le\varepsilon^{2k}T`$. The same holds for $`u`$.

Start in $`(\hat v+\hat u)/\sqrt2`$. The joint state $`\Psi=(\Psi_v+\Psi_u)/\sqrt2`$ satisfies $`\|\Psi-\hat\Psi\|\le\sqrt2\,\varepsilon^k\sqrt T`$ with $`\hat\Psi=(\hat\Psi_v+\hat\Psi_u)/\sqrt2`$, and two copies satisfy $`\|\Psi^{\otimes2}-\hat\Psi^{\otimes2}\|\le2\sqrt2\,\varepsilon^k\sqrt T`$.

**Fidelity.** Let $`F=\langle\Psi^{\otimes2}|R_\varphi|\Psi^{\otimes2}\rangle`$ and $`\hat F`$ the same with $`\hat\Psi`$. Then $`|F-\hat F|\le4\sqrt2\,\varepsilon^k\sqrt T`$. Choose $`\varepsilon^{2k}T=1/512`$, so $`|F-\hat F|\le\frac14`$. This $`\varepsilon`$ is at most $`\frac12`$ because $`512T\ge4^k`$. For coherent light with constant amplitudes $`\beta,\gamma`$ in the two ports

$`\langle\beta,\gamma|R_\varphi|\beta,\gamma\rangle=\exp\big(-T(|\beta|^2+|\gamma|^2)(1-\cos\varphi)+2iT\sin\varphi\,\mathrm{Im}(\bar\beta\gamma)\big).`$

In $`\hat F`$ the four emitter products $`\hat v\hat v,\hat v\hat u,\hat u\hat v,\hat u\hat u`$ are orthogonal, and $`\mathrm{Im}(\bar\alpha_v\alpha_u)=-h`$. With $`x=e^{-|\alpha_v|^2T(1-\cos\varphi)}`$ and $`y=e^{-|\alpha_u|^2T(1-\cos\varphi)}`$ we get $`\hat F=\frac14(x^2+y^2+2xy\cos(2Th\sin\varphi))`$. Take $`\varphi\in(0,\frac\pi2]`$ with $`\sin\varphi=\frac\pi{2Th}`$. This is possible if
$`2Th\ge\pi`$. We have $`2Th\ge\frac32T(512T)^{-1/(2k)}\ge\frac32T(512T)^{-1/4}\ge\pi`$ for $`T\ge22`$ (at $`T=22`$ the middle expression is $`3.2`$ and it increases). Then $`\hat F=\frac14(x-y)^2\in[0,\frac14]`$ and $`|F|\le\frac12`$.

For a pure state family $`e^{-i\varphi G}\Omega`$ one has $`\arccos|\langle\Omega|e^{-i\varphi G}\Omega\rangle|\le\varphi\sqrt{\mathrm{Var}G}=\frac\varphi2\sqrt{\mathrm{QFI}}`$ (Mandelstam–Tamm). So $`\frac\pi3\le\frac\varphi2\sqrt{\mathrm{QFI}}`$. With $`\varphi\le\frac\pi2\sin\varphi=\frac{\pi^2}{4Th}`$,

$`\mathrm{QFI}\ge\frac{64}{9\pi^2}h^2T^2\ge\frac{64}{9\pi^2}\cdot\frac9{16}\varepsilon^2T^2=\frac4{\pi^2}(512T)^{-1/k}T^2.`$

**Photon number.** $`\|L\|\le2\sqrt3`$: in the orthonormal coordinates $`L=G^{1/2}JG^{-1/2}`$ with the Gram matrix $`G`$ (eigenvalues between $`\frac12`$ and $`\frac32`$) and a matrix $`J`$ of norm at most $`2`$. Next, $`\|L\hat\Psi\|\ge\sqrt{1/2}`$ at every time $`t\le T`$. The two branches are not exactly orthogonal, so there is a cross term: with $`\|L\hat v\|\ge|\alpha_v|=h`$ and $`\|L\hat u\|\ge|\alpha_u|=\sqrt{1+h^2}`$,

$`\|L\hat\Psi\|^2\ge\tfrac12(1+2h^2)-|\langle L\hat u|L\hat v\rangle|\,|\langle\alpha_u|\alpha_v\rangle|,\qquad|\langle\alpha_u|\alpha_v\rangle|=e^{-t/2}\le1.`$

By (3.3) and the formula for $`X`$ above it, $`\langle L\hat u|L\hat v\rangle=X=\bar\alpha_vP+\alpha_uQ`$. For $`k\ge3`$ we have $`P=Q=0`$, so $`X=0`$. For $`k=2`$ we have $`P=Q=\frac{\varepsilon^2}{2\nu}`$, so $`X=P(\bar\alpha_v+\alpha_u)=P(-ih+1+ih)=\frac{\varepsilon^2}{2\nu}\le\frac12\varepsilon^2`$. By (3.1) $`h^2\ge\frac9{16}\varepsilon^2`$, so the cross term is smaller than $`h^2`$ and $`\|L\hat\Psi\|^2\ge\frac12`$.

Also $`\|\Psi-\hat\Psi\|\le\sqrt{2/512}=\frac1{16}`$ at all times up to $`T`$ (the bound is monotone in time). So the flux is at least
$`(0.707-0.217)^2\ge0.24`$, and $`\bar n\ge0.2\,T`$.

**With projection.** Project both emitters on $`f=(e^{i\vartheta_v}\hat v+e^{i\vartheta_u}\hat u)/\sqrt2`$ with any phases. The ideal projected field vector is $`\frac12(|\alpha_v\rangle+e^{i\vartheta}|\alpha_u\rangle)`$ with overlap $`|\langle\alpha_v|\alpha_u\rangle|=e^{-T/2}`$. Choose $`\varepsilon^{2k}T=2^{-15}`$. The true projected vector differs by at most $`\sqrt2\cdot2^{-7.5}=2^{-7}`$, so for $`T\geq22`$ the norm of the
projected vector is at least $`0.69`$ and the success probability is at least $`0.4`$. After normalisation two copies differ by at most $`2\cdot2\cdot2^{-7}/0.7\lt 0.05`$, so the fidelities differ by less than $`0.1`$. The ideal fidelity is the $`\hat F`$ above up to normalisation $`1+O(e^{-T/2})`$ and up to at most twelve cross terms. A cross term is an overlap of $`R_\varphi|\beta,\gamma\rangle`$ with $`|\beta',\gamma'\rangle`$ where
$`|(\beta,\gamma)-(\beta',\gamma')|\ge1`$. Its modulus is $`\exp(-\frac T2|\mathcal R_\varphi(\beta,\gamma)-(\beta',\gamma')|^2)\le e^{-T/8}`$ as soon as $`\varphi\cdot|(\beta,\gamma)|\le\frac12`$. Now $`\varphi\le\pi^2/(4Th)\to0`$ as $`T\to\infty`$. So $`|F|\le\frac12`$ for $`T\ge T_k`$, and the same argument gives
$`\mathrm{QFI}\ge\frac4{\pi^2}(2^{15}T)^{-1/k}T^2`$. The photon number stays proportional to $`T`$: $`a(t)\Psi=U(T,t)L\Psi(t)`$ differs from $`a(t)\hat\Psi`$ by at most
$`2\|L\|2^{-7}+\varepsilon^k\lt 0.1`$ in norm for large $`T`$, and the ideal projected vector has $`\|a(t)\hat\Phi\|\ge\frac12(|\alpha_u|-|\alpha_v|)\ge0.4`$ for large $`T`$. ∎

**Direct values at moderate $`T`$.** The proved bound is far below the QFI of this drive. The table gives the QFI of the same operator and the same constant Hamiltonian, computed numerically from (0.1) (`src/chain_moderate_T.py`, output in `runs/`). The projected values are for $`f=(\hat v+\hat u)/\sqrt2`$, where the pair succeeds with probability $`0.249`$ to $`0.250`$. The choice $`\varepsilon^{2k}T=1/512`$ is the one of the proof. The choice $`1/10`$ gives larger values and is not covered by the proof.

| $`k`$ | $`\varepsilon^{2k}T`$ | $`T`$ | $`\mathrm{QFI}/T`$, no projection | $`\mathrm{QFI}/T`$, projected | $`8\bar n/T`$, no projection |
|---|---|---|---|---|---|
| 2 | 1/512 | 125 | 7.91 | 7.91 | 4.06 |
| 2 | 1/512 | 500 | 11.87 | 11.87 | 4.03 |
| 2 | 1/512 | 2000 | 19.77 | 19.77 | 4.02 |
| 2 | 1/512 | 8000 | 35.59 | 35.59 | 4.01 |
| 2 | 1/10 | 125 | 30.06 | 30.04 | 4.42 |
| 2 | 1/10 | 500 | 57.51 | 57.51 | 4.22 |
| 2 | 1/10 | 2000 | 112.59 | 112.59 | 4.11 |
| 2 | 1/10 | 8000 | 222.77 | 222.77 | 4.06 |
| 3 | 1/512 | 125 | 29.11 | not computed | 4.20 |
| 3 | 1/512 | 500 | 67.04 | not computed | 4.13 |
| 3 | 1/512 | 2000 | 162.70 | not computed | 4.08 |
| 3 | 1/512 | 8000 | 403.82 | not computed | 4.05 |
| 3 | 1/10 | 125 | 93.27 | not computed | 4.74 |
| 3 | 1/10 | 500 | 230.83 | not computed | 4.47 |
| 3 | 1/10 | 2000 | 577.67 | not computed | 4.29 |
| 3 | 1/10 | 8000 | 1451.63 | not computed | 4.19 |

For $`\varepsilon^{2k}T=1/10`$ the last factor of two or four in $`T`$ gives the local growth exponents $`1.49`$ for $`k=2`$ (from $`T=4000`$ to $`8000`$) and $`1.66`$ for $`k=3`$ (from $`T=2000`$ to $`8000`$), close to $`2-\frac1k`$. These numbers illustrate the theorem and are not part of its proof.

The drive in Theorem 3 is constant in time but depends on the final time $`T`$. That matches the question, where $`H(t)`$ is chosen for each emission time. Theorem 2 (a) uses one $`H`$ for all $`T`$.
By Theorem 2 (b) the growth in Theorem 3 cannot be improved to $`T^2`$ for any fixed $`k`$.

## 4. Two classes with linear growth in every dimension

**Theorem 4.** Let $`L=e^{i\theta}k`$ with $`k`$ Hermitian, or let $`L`$ have no two orthogonal invariant subspaces. Then $`\mathrm{QFI}\le C_LT`$ without projection and $`\le C_LT/p`$ with projection of success probability $`p`$ (of the pair), for every $`H`$. In the first case $`C_L=8\|L\|^2`$.

*Proof.* By Lemma 0.1 take $`P_f=1`$. *First case.* $`\mathrm{Tr}LX\in e^{i\theta}\mathbb R`$ for Hermitian $`X`$, so $`\kappa_t=0`$ by (0.2), $`Q_2=0`$ and $`\mathrm{QFI}=8\bar n\le8\|L\|^2T`$.

*Second case.* We claim that there is $`q\lt 1`$ with $`\|E(t+1,t)X\|_1\le q\|X\|_1`$ for all traceless Hermitian $`X`$, all $`t`$ and all $`H`$. The left side is a continuous function on the compact set of pairs (relaxed control on $`[0,1]`$, $`X`$ with $`\|X\|_1=1`$, $`\mathrm{Tr}X=0`$). If the maximum were $`1`$, a maximiser would be lossless and Lemma 0.5 would give two orthogonal
invariant subspaces of some $`M\in\mathcal O(L)`$, so also of $`L`$. This proves the claim. Since $`\mathrm{Tr}B_s=0`$, $`\|E(t,s)B_s\|_1\le q^{t-s-1}\|B_s\|_1`$, and (0.2) gives $`|K(t,s)|\le C_Lq^{t-s}`$. So $`|Q_2|\le C_LT`$. ∎

The second case is known for bounded $`H`$: the contraction is Theorem 7 of arXiv:2602.16067 and the step from contraction to a linear QFI is in arXiv:2504.05111. We include the short proof because it also covers unbounded $`H`$ and prepares Section 5. The bound with projection through Lemma 0.1 is elementary.

## 5. At most three levels: complete answer

**Theorem 5.** Let $`d\le3`$. If (N) holds, $`\mathrm{QFI}\ge cT^2`$ is reached (Theorem 2 (a)). If (N) fails, there is $`C_L`$ with $`\mathrm{QFI}\le C_LT`$ without projection and $`\le C_LT/p`$ with projection, for every $`H`$, every initial state and every $`T\ge1`$.

### 5.1 Reduction to two families

Let (N) fail. If $`L`$ has no two orthogonal invariant subspaces, Theorem 4 applies. Otherwise each of the two contains an eigenvector, so there are orthonormal eigenvectors $`v_1,v_2`$ with eigenvalues $`a,b`$ and $`\mathrm{Im}(a\bar b)=0`$. A global phase of $`L`$ changes nothing, so let $`a,b`$ be real.

$`d=1`$: $`L`$ is a number, $`B_s=0`$, $`Q_2=0`$. $`d=2`$: $`L=\mathrm{diag}(a,b)`$ is Hermitian, Theorem 4. $`d=3`$: with a unit vector $`w\perp v_1,v_2`$

```math
L=\begin{pmatrix}a&0&c\\0&b&d'\\0&0&\mu\end{pmatrix}.
```

- $`a=b=0`$: $`L`$ has rank at most one. Theorem 1 and $`\bar n\le\|L\|^2T`$ (or $`L=0`$).
- $`a=b\ne0`$: rotate $`v_1,v_2`$ such that $`d'=0`$. Then $`\mathbb Cv_2`$ and $`\mathrm{span}(v_1,w)`$ are orthogonal and invariant. Since (N) fails and $`b\neq0`$ is real, the numerical range of $`L|_{\mathrm{span}(v_1,w)}`$ is real. So $`L`$ is Hermitian, Theorem 4.
- $`a\ne b`$, $`c=d'=0`$: one of $`a,b`$ is nonzero, and with $`\mathbb Cw`$ failure of (N) gives $`\mu`$ real. $`L`$ is Hermitian, Theorem 4.
- $`a\neq b`$, exactly one of $`c,d'`$ is zero. By symmetry $`d'=0\neq c`$. Then $`L=M\oplus b`$ with 
```math
M=\begin{pmatrix}a&c\\0&\mu\end{pmatrix}
```
 not normal. If $`b\ne0`$, failure of (N) makes $`W(M)`$ real and $`M`$ Hermitian, impossible. So $`b=0`$ and $`a\neq0`$. If $`\mu=0`$, $`L`$ has rank one, Theorem 1. If $`\mu\ne0`$ we have
  **Family I** with $`n=2`$.
- $`a\ne b`$, $`c\ne0`$, $`d'\neq0`$: **Family II.**

**Family I** is defined for every $`n\ge2`$: $`L=M\oplus0`$ on $`\Pi\oplus\ell`$ with $`\dim\Pi=n`$, $`\dim\ell=1`$, $`M`$ invertible on $`\Pi`$ and without two orthogonal eigenvectors. Then $`M`$ has no two orthogonal invariant subspaces, since each would contain an eigenvector. The dark line is $`\ell=\ker L`$. For $`n=2`$ a matrix that is
not normal has no two orthogonal eigenvectors. Sections 5.2, 5.3 and 5.5 are written for Family I with any $`n`$ and for Family II, because Theorem 6 uses them again.

**Orthogonal invariant pairs.** *Family I.* An invariant subspace is the sum of its intersections with the generalised eigenspaces for $`0`$ and for the nonzero eigenvalues, which are $`\ell`$ and $`\Pi`$. $`M`$ has no two orthogonal invariant subspaces. So every orthogonal invariant pair consists of $`\ell`$ and a subspace of $`\Pi`$.

*Family II.* If $`\mu\ne a,b`$, the third eigenvector is $`(\frac c{\mu-a},\frac{d'}{\mu-b},1)`$, not orthogonal to $`v_1`$ or $`v_2`$. If $`\mu\in\{a,b\}`$ there are only the two eigenlines $`\mathbb Cv_1,\mathbb Cv_2`$. A pair line and plane is impossible: the plane contains an eigenvector orthogonal to the line, so the line is $`\mathbb Cv_1`$ or $`\mathbb Cv_2`$, but
$`v_1^\perp=\mathrm{span}(v_2,w)`$ is not invariant since $`c\neq0`$, and $`v_2^\perp`$ is not since $`d'\ne0`$. So $`(\mathbb Cv_1,\mathbb Cv_2)`$ is the only orthogonal invariant pair.

All of this holds for every $`M'\in\mathcal O(L)`$, with the rotated spaces. From now on $`L`$ belongs to Family I or II, and $`C`$ denotes constants that depend only on $`L`$. We work with $`P_f=1`$ and in the frame of 0.6, so $`L_t\in\mathcal O(L)`$. We drop the index $`t`$ of $`L_t`$ when no confusion is possible.

### 5.2 Two contraction lemmas

**Lemma 5.1.** For every $`\eta\gt 0`$ there are an integer $`m\ge1`$ and $`\Lambda_0\gt 0`$ such that the following holds for every control on $`[0,m]`$, all states $`\sigma_1,\sigma_2`$ and every Hermitian $`S_m`$ with $`-1\le S_m\le1`$. Let $`S_t=E^\dagger(m,t)S_m`$. If $`\mathrm{Tr}(1-S_0)\sigma_1+\mathrm{Tr}(1+S_0)\sigma_2\le2\Lambda_0`$, then every Hermitian $`F`$ with $`\mathrm{Tr}F=0`$ and $`\mathrm{Tr}S_0F=0`$ satisfies
$`\|E(m,0)F\|_1\le\eta\|F\|_1`$.

*Proof.* Suppose it fails for some $`\eta`$ and all $`m=n`$, $`\Lambda_0=1/n`$. So there are $`F_n`$, $`\|F_n\|_1=1`$, with $`\|E(n,0)F_n\|_1\gt \eta`$. The trace norm is nonincreasing, so on one of the $`n`$ unit intervals it drops by at most $`1/n`$. Shift this interval to $`[0,1]`$. The quantities $`\mathrm{Tr}F_t`$, $`\mathrm{Tr}S_tF_t`$, $`\mathrm{Tr}(1-S_t)\sigma_1(t)`$ and $`\mathrm{Tr}(1+S_t)\sigma_2(t)`$ do
not depend on $`t`$. Pass to a limit of controls, of $`F`$, $`\sigma_i`$ at time $`0`$ and of $`S`$ at time $`1`$. In the limit $`F_t`$ is lossless with norm in $`[\eta,1]`$, $`\mathrm{Tr}F=\mathrm{Tr}S_tF_t=0`$, $`S_t=1`$ on $`\mathrm{supp}\,\sigma_1(t)`$ and $`S_t=-1`$ on $`\mathrm{supp}\,\sigma_2(t)`$. Choose a final interval on which the ranks of $`F^\pm_t,\sigma_1(t),\sigma_2(t)`$ are constant. By Lemmas 0.4 and 0.5
their supports are invariant under a.e. $`M`$, and $`\mathrm{supp}\,\sigma_1\perp\mathrm{supp}\,\sigma_2`$, $`\mathrm{supp}F^+\perp\mathrm{supp}F^-`$.

*Family II.* Fix a time and an $`M`$ as above. Both pairs of supports are the pair of lines $`(\mathbb Cv_1,\mathbb Cv_2)`$ of $`M`$. So $`F=\pm f(\sigma_1-\sigma_2)`$ with $`f=\|F\|_1/2\gt 0`$, and $`\mathrm{Tr}SF=\pm2f\ne0`$, a contradiction.

*Family I.* One of $`\sigma_1,\sigma_2`$ is the projector on the dark line $`\ker M`$, and so is one of $`F^\pm`$ up to the factor $`f`$. Say $`\sigma_2`$ is dark (the other case is the same with $`-S`$). Then $`F=\pm f(\tau-\sigma_2)`$ with a state $`\tau`$ supported in $`\Pi`$. $`0=\mathrm{Tr}SF=\pm f(\mathrm{Tr}S\tau+1)`$, so $`S=-1`$ on $`\mathrm{supp}\,\tau`$. Since $`S=1`$ on $`\mathrm{supp}\,\sigma_1`$, the invariant subspaces
$`\mathrm{supp}\,\tau`$ and $`\mathrm{supp}\,\sigma_1`$ of $`\Pi`$ are orthogonal. This is impossible. ∎

**Lemma 5.2.** On the antisymmetric square $`\Lambda`$ of the real space of traceless Hermitian operators use the norm $`\nu(z)=\inf\sum_i\|X_i\|_1\|Y_i\|_1`$ over $`z=\sum X_i\wedge Y_i`$, $`X\wedge Y=X\otimes Y-Y\otimes X`$. There is $`q\lt 1`$ with $`\nu((E\otimes E)(z))\le q\,\nu(z)`$ for $`E=E(t+1,t)`$ and every control.

*Proof.* It is enough to bound $`\nu(EX\wedge EY)`$ for $`\|X\|_1=\|Y\|_1=1`$. This is a continuous function on a compact set (with relaxed controls), so it is enough that it is always below $`1`$. $`\nu(EX\wedge EY)\le\|EX\|_1\|EY\|_1`$, so we may assume that $`X`$ and $`Y`$ are both lossless on $`[0,1]`$. Take a final interval where all ranks are constant and an $`M`$ for which all supports are invariant.

*Family II.* $`EX`$ and $`EY`$ are both $`\pm\frac12(v_1v_1^\dagger-v_2v_2^\dagger)`$ with the eigenvectors of $`M`$, so $`EX\wedge EY=0`$.

*Family I.* $`EX=\pm\frac12(\tau-\ell)`$, $`EY=\pm\frac12(\tau'-\ell)`$ where $`\ell`$ is the projector on $`\ker M`$ and $`\tau,\tau'`$ are states in $`\Pi`$. Then $`EX\wedge EY=\pm\frac14(\tau-\ell)\wedge(\tau'-\tau)`$, so $`\nu\le\frac14\cdot2\cdot\|\tau'-\tau\|_1`$. This is below $`1`$ unless $`\tau\perp\tau'`$. But the supports of $`\tau`$ and $`\tau'`$ are invariant subspaces of $`\Pi`$, so they are not orthogonal. ∎

### 5.3 Reduction to one trajectory

Write $`A_s=\alpha_s\rho_s+A_s^0`$ with $`\mathrm{Tr}A_s^0=0`$. $`B_s`$ is traceless. By (0.2)

$`Q_2=2\int_0^T\kappa_t(\rho_t,\Xi_t)dt+2\int_0^T\kappa_t(\Upsilon_t)dt,\quad\Xi_t=\int_0^t\alpha_sE(t,s)B_sds,\quad\Upsilon_t=\int_0^tE(t,s)A_s^0\wedge E(t,s)B_sds,`$

where $`\kappa_t(X\wedge Y):=\kappa_t(X,Y)`$ is well defined because $`\kappa_t`$ is antisymmetric. By Lemma 5.2 $`\nu(\Upsilon_t)\le C`$, and $`|\kappa_t(z)|\le C\nu(z)`$. So the second term is at most $`CT`$ in modulus. It remains to show

$`\int_0^T|\kappa_t(\rho_t,\Xi_t)|dt\le CT.\qquad(5.1)`$

### 5.4 The key estimate

Let $`\sigma_1,\sigma_2`$ be states at time $`t_0`$, and let $`S_t`$, $`t_0\le t\le t_2`$, be evolved backwards from $`S_{t_2}`$ with $`-1\le S_{t_2}\le1`$. Put $`\sigma_i(t)=E(t,t_0)\sigma_i`$ and
$`2\lambda=\mathrm{Tr}(1-S_t)\sigma_1(t)+\mathrm{Tr}(1+S_t)\sigma_2(t)`$, which does not depend on $`t`$. Two consequences are used below.

(i) $`\|(1-S_t)\sigma_1(t)^{1/2}\|_2^2\le2\mathrm{Tr}(1-S_t)\sigma_1(t)\le4\lambda`$ because $`(1-S)^2\le2(1-S)`$. In the same way $`\|(1+S_t)\sigma_2(t)^{1/2}\|_2^2\le4\lambda`$.

(ii) $`\frac d{dt}\mathrm{Tr}\sigma_1S^2=\mathrm{Tr}\sigma_1[L,S]^\dagger[L,S]`$. So $`\int_{t_0}^{t_2}\mathrm{Tr}\sigma_1[L,S]^\dagger[L,S]dt\le1-\mathrm{Tr}\sigma_1S_{t_0}^2\le2\mathrm{Tr}\sigma_1(1-S_{t_0})\leq4\lambda`$, because $`1-S^2\le2(1-S)`$. The same holds for $`\sigma_2`$ with $`1-S^2\le2(1+S)`$.

**Lemma 5.3.** There is $`C`$ such that for $`t_1\ge t_0`$ with $`t_1+1\le t_2`$: $`\int_{t_0}^{t_1}|\kappa_t(\sigma_1(t),\sigma_2(t))|dt\le C(1+t_1-t_0)\sqrt\lambda`$.

This holds in Family I with $`n=2`$ and in Family II. (Section 6 proves a version with another exponent for Family I with $`n\ge3`$.)

*Proof.* Fix $`t`$ and write $`\sigma_1(t)=\sum p_i\chi_i\chi_i^\dagger`$, $`\sigma_2(t)=\sum q_j\omega_j\omega_j^\dagger`$ with unit vectors. For unit vectors $`\chi,\omega`$ put
$`e_\chi=\|(1-S)\chi\|+\|(1-S)L\chi\|`$, $`e_\omega=\|(1+S)\omega\|+\|(1+S)L\omega\|`$, $`e=e_\chi+e_\omega`$ and $`\kappa(\chi,\omega)=4\mathrm{Im}(\overline{\langle\chi|L\chi\rangle}\langle\omega|L\omega\rangle)`$. We show

$`|\kappa(\chi,\omega)|\le Ce.\qquad(5.2)`$

This is enough: $`(1-S)L\chi=L(1-S)\chi+[L,S]\chi`$, so $`\sum_ip_ie_{\chi_i}^2\le C(\|(1-S)\sigma_1^{1/2}\|_2^2+\mathrm{Tr}\sigma_1[L,S]^\dagger[L,S])`$ and the same for $`\omega`$. By Cauchy–Schwarz and (i), (ii)
$`\int|\kappa_t(\sigma_1,\sigma_2)|dt\le C\int\sum p_iq_j(e_{\chi_i}+e_{\omega_j})dt\le C(1+t_1-t_0)\sqrt\lambda`$.

*Overlaps.* For any vectors $`2\langle y|x\rangle=\langle(1+S)y|x\rangle+\langle y|(1-S)x\rangle`$. So $`\langle\omega|\chi\rangle,\langle\omega|L\chi\rangle,\langle L\omega|\chi\rangle,\langle L\omega|L\chi\rangle`$ are all at most $`Ce`$ in modulus.

*Family I, $`n=2`$.* Write $`\chi=x+\xi v`$, $`\omega=y+\eta v`$ with $`x,y\in\Pi`$ and $`v`$ spanning $`\ker L`$. Then $`\langle\chi|L\chi\rangle=\langle x|Mx\rangle`$, $`\langle\omega|L\omega\rangle=\langle y|My\rangle`$, and the last three overlaps are $`\langle y|Mx\rangle,\langle My|x\rangle,\langle My|Mx\rangle`$. For unit vectors $`\hat x,\hat y\in\Pi`$ the sum
$`|\langle\hat y|M\hat x\rangle|+|\langle M\hat y|\hat x\rangle|+|\langle M\hat y|M\hat x\rangle|`$ is bounded below by some $`c_0\gt 0`$. By compactness it is enough that it does not vanish. If it vanishes, $`\hat y`$ and $`M\hat y`$ are both orthogonal to $`M\hat x\ne0`$ in the plane $`\Pi`$, so $`M\hat y=\beta\hat y`$ with $`\beta\neq0`$ ($`M`$ is invertible). In the same way $`M\hat x=\beta'\hat x`$, $`\beta'\ne0`$. Then $`\hat x\perp\hat y`$ are
orthogonal eigenvectors, impossible. So $`c_0|x||y|\le Ce`$, and $`|\kappa(\chi,\omega)|\le4\|M\|^2|x|^2|y|^2\le Ce`$. This is (5.2).

*Family II.* Here we use that $`S_t`$ comes from a later time.

Claim: there is $`c_1\gt 0`$ such that for every control on $`[t,t+1]`$, every $`S_{t+1}`$ with $`-1\le S_{t+1}\le1`$ and all orthonormal bases $`(\chi,\omega,r)`$ of $`\mathbb C^3`$ we have
$`\|(1-S_t)\chi\|+\|(1+S_t)\omega\|+\min(\|(1-S_t)r\|,\|(1+S_t)r\|)\ge c_1`$. By compactness with relaxed controls it is enough that the left side is never zero. Suppose it is zero with $`S_tr=r`$ (the case $`S_tr=-r`$ is the same with $`-S`$). Then $`X=\frac12(\chi\chi^\dagger+rr^\dagger)-\omega\omega^\dagger`$ satisfies
$`\mathrm{Tr}S_{t+1}E(t+1,t)X=\mathrm{Tr}S_tX=2=\|X\|_1`$. So $`X`$ is lossless on $`[t,t+1]`$. The ranks of its parts are $`2`$ and $`1`$, they do not decrease, and the supports stay orthogonal in $`\mathbb C^3`$, so they are constant. By Lemma 0.4 some $`M\in\mathcal O(L)`$ has an orthogonal invariant pair of a plane and a line, impossible in Family II. This proves the claim.

If $`e\ge e_0`$ for a fixed $`e_0\gt 0`$, (5.2) is trivial. So let $`e`$ be small. Replace $`\omega`$ by the normalisation of $`\omega-\langle\chi|\omega\rangle\chi`$. This changes $`\omega`$ by at most $`Ce`$, so $`\kappa(\chi,\omega)`$ and $`e`$ change by at most $`Ce`$, and it is enough to treat orthonormal $`\chi,\omega`$. Let $`r`$ complete the basis. For $`e`$ small the claim gives
$`\|(1-S)r\|\ge c_1/2`$ and $`\|(1+S)r\|\ge c_1/2`$. Write $`L\chi=\alpha\chi+z\omega+\gamma r`$ with $`|z|=|\langle\omega|L\chi\rangle|\le Ce`$. Then $`|\gamma|\|(1-S)r\|\le\|(1-S)L\chi\|+C\|(1-S)\chi\|+C|z|\le Ce`$, so $`|\gamma|\le Ce`$. In the same way $`L\omega=\beta\omega+O(e)`$. So

$`\|(L-\alpha)\chi\|+\|(L-\beta)\omega\|\le Ce,\quad\chi\perp\omega,\quad\alpha=\langle\chi|L\chi\rangle,\ \beta=\langle\omega|L\omega\rangle.\qquad(5.3)`$

We show $`|\mathrm{Im}\,\alpha|+|\mathrm{Im}\beta|\le Ce`$, which implies (5.2). A sequence of solutions of (5.3) with $`e\to0`$ has limits that are orthogonal eigenvectors. So for small $`e`$ the pair $`(\chi,\omega)`$ is close to $`(v_1,v_2)`$ or $`(v_2,v_1)`$ up to phases, by 5.1. The roles of $`(a,c)`$ and $`(b,d')`$ are symmetric, so let $`\chi=(x_1,x_2,x_3)`$ be close to $`v_1`$ and $`\omega=(y_1,y_2,y_3)`$ close to $`v_2`$. In components
of the basis $`(v_1,v_2,w)`$ of the current $`L_t`$

$`(a-\alpha)x_1+cx_3=O(e),\quad(b-\alpha)x_2+d'x_3=O(e),\quad(\mu-\alpha)x_3=O(e),`$

$`(a-\beta)y_1+cy_3=O(e),\quad(b-\beta)y_2+d'y_3=O(e),\quad(\mu-\beta)y_3=O(e),`$

with $`\alpha\to a`$, $`\beta\to b`$, $`|x_1|,|y_2|\ge\frac12`$.

If $`\mu\neq a,b`$: $`x_3=O(e)`$ and $`y_3=O(e)`$, so $`\alpha=a+O(e)`$, $`\beta=b+O(e)`$. Since $`a,b`$ are real this is the claim.

If $`\mu=a\ne b`$: $`y_3=O(e)`$, so $`\beta=b+O(e)`$ and $`(a-\beta)y_1=O(e)`$ gives $`y_1=O(e)`$. Then $`0=\langle\omega|\chi\rangle=\bar y_2x_2+O(e)`$, so $`x_2=O(e)`$. The second equation gives $`d'x_3=O(e)`$, so $`x_3=O(e)`$ since $`d'\ne0`$, and $`\alpha=a+O(e)`$. If $`\mu=b\neq a`$ the same argument with exchanged roles works ($`x_3=O(e)`$, $`x_2=O(e)`$, $`y_1=O(e)`$, $`cy_3=O(e)`$). ∎

### 5.5 The energy argument

We write the argument for a general exponent, because Section 6 needs it. Let $`p\ge2`$ and suppose that Lemma 5.3 holds with $`\lambda^{1/p}`$ in place of $`\sqrt\lambda`$. For Theorem 5 we have $`p=2`$. Put $`\theta=\frac{p-2}{p-1}\in[0,1)`$.

Apply Lemma 5.1 with $`\eta=\frac1{16}`$. This fixes $`m\ge1`$ and $`\Lambda_0\leq\frac18`$. Let $`t_k=km`$. Extend the drive by $`H=0`$ beyond $`T`$, so that everything is defined for all $`k`$. With the numbers $`N_k`$ defined below we prove for all $`n`$

$`\int_0^{nm}|\kappa_t(\rho_t,\Xi_t)|dt\le C\sum_{k\le n}(1+N_k^\theta).\qquad(5.13)`$

For $`p=2`$ the right side is $`C(n+1)`$ up to a factor, which gives (5.1).

**Quantities.** $`\Xi_k:=\Xi_{t_k}`$ is traceless Hermitian. $`N_k=\|\Xi_k\|_1`$, so $`N_k\le Ck`$ and $`|N_{k+1}-N_k|`$ is bounded above by $`N_{k+1}\le N_k+C`$. If $`N_k\gt 0`$ let $`\Xi_k=\frac{N_k}2(\sigma_1^k-\sigma_2^k)`$ with orthogonal states. If $`N_k=0`$ take any two orthogonal states. For $`t\ge t_k`$ let $`\sigma_i^k(t)=E(t,t_k)\sigma_i^k`$. We omit the index $`k`$ when it is clear.
$`S^k`$ is $`\mathrm{sgn}\,\Xi_{k+1}`$ at time $`t_{k+1}`$ (with $`\mathrm{sgn}\,0=1`$, so $`(S^k)^2=1`$), and $`S^k_t`$ is its backward evolution. Let

$`l_k=N_k-\mathrm{Tr}S^k_{t_k}\Xi_k\ge0,\quad\Lambda_k=l_k/N_k\ (\Lambda_k:=1\text{ if }N_k=0),\quad\phi_k=\min_{p,q\in\mathbb R}\|\rho_{t_k}-p\sigma_1^k-q\sigma_2^k\|_1\le1,`$

$`I_k=\int_{t_k}^{t_{k+1}}\alpha_s\mathrm{Tr}(S^k_sB_s)ds,\quad I_k'=\int_{t_k}^{t_{k+1}}\alpha_s\mathrm{Tr}(S^{k+1}_sB_s)ds,\quad r_k=N_k-\|E(t_{k+2},t_k)\Xi_k\|_1\geq0.`$

Here $`S_s^{k+1}`$ is evolved backwards from $`t_{k+2}`$ to $`s`$. Since $`\Xi_{k+1}=E\Xi_k+\int\alpha E B`$,

$`N_{k+1}=\mathrm{Tr}S^k\Xi_{k+1}=N_k-l_k+I_k,\qquad(5.4)`$

$`r_k\le l_k+l_{k+1}+|I_k|+|I_k'|=:u_k.\qquad(5.5)`$

For (5.5): $`\|E(t_{k+2},t_k)\Xi_k\|_1\ge\mathrm{Tr}S^{k+1}_{t_k}\Xi_k=\mathrm{Tr}S^{k+1}_{t_{k+1}}\Xi_{k+1}-I'_k=N_{k+1}-l_{k+1}-I_k'`$, and insert (5.4). The same line shows that the loss of $`\Xi_k`$ measured with $`S^{k+1}`$, $`l_k':=N_k-\mathrm{Tr}S^{k+1}_{t_k}\Xi_k`$, is at most $`u_k`$.

**Step 1 (amplitudes in a window).** Let $`\rho_{t_k}=p\sigma_1+q\sigma_2+F`$ with minimal $`\|F\|_1=\phi_k`$. Since $`\sigma_1\perp\sigma_2`$, $`|p|+|q|\le1+\phi_k\le2`$, and $`p+q=1-\mathrm{Tr}F=1+O(\phi_k)`$. For $`t\in[t_k,t_{k+1}]`$ we have $`\rho_t=p\sigma_1(t)+q\sigma_2(t)+F_t`$ with $`\|F_t\|_1\le\phi_k`$ and $`\Xi_t=\frac{N_k}2(\sigma_1(t)-\sigma_2(t))+O(1)`$. By antisymmetry
$`\kappa_t(p\sigma_1+q\sigma_2,\sigma_1-\sigma_2)=-(p+q)\kappa_t(\sigma_1,\sigma_2)`$. Let $`\Gamma_k=\int_{t_k}^{t_{k+1}}|\kappa_t(\sigma_1(t),\sigma_2(t))|dt`$. Then

$`\int_{t_k}^{t_{k+1}}|\kappa_t(\rho_t,\Xi_t)|dt\le CN_k(\Gamma_k+\phi_k)+C.\qquad(5.6)`$

*Input.* $`\alpha_s\mathrm{Tr}S B_s=\mathrm{Im}(\overline{f_s(\rho_s)}\,\mathrm{Tr}(SL\rho_s))`$, because $`e^{i\theta_s}f_s(\rho_s)=\alpha_s`$ is real and $`\mathrm{Tr}(Se^{i\theta_s}L\rho_s)=\mathrm{Tr}SA_s+i\mathrm{Tr}SB_s`$. Let $`S`$ be $`S^k_s`$ or $`S^{k+1}_s`$ and let $`\lambda`$ be its loss as in 5.4 with $`\sigma_i=\sigma_i^k`$, $`t_0=t_k`$. So $`\lambda=l_k/N_k`$ or $`l'_k/N_k`$ for $`N_k\gt 0`$. By (i) and Cauchy–Schwarz for the Hilbert–Schmidt product,
$`|\mathrm{Tr}((S-1)L\sigma_1)|=|\langle(S-1)\sigma_1^{1/2},L\sigma_1^{1/2}\rangle_{HS}|\le2\sqrt\lambda\|L\|`$ and $`|\mathrm{Tr}((S+1)L\sigma_2)|\le2\sqrt\lambda\|L\|`$. With $`f_i=f_s(\sigma_i(s))`$ this gives $`f_s(\rho_s)=pf_1+qf_2+O(\phi_k)`$ and
$`\mathrm{Tr}SL\rho_s=pf_1-qf_2+O(\sqrt\lambda+\phi_k)`$. Since $`\mathrm{Im}((p\bar f_1+q\bar f_2)(pf_1-qf_2))=2pq\,\mathrm{Im}(\bar f_2f_1)`$, which is a bounded multiple of $`\kappa_s(\sigma_1,\sigma_2)`$, we get

$`|I_k|\le C(\sqrt{l_k/N_k}+\phi_k+\Gamma_k),\qquad|I'_k|\le C(\sqrt{l'_k/N_k}+\phi_k+\Gamma_k)\qquad(N_k\gt 0).`$

*The bound for $`\Gamma_k`$.* Use Lemma 5.3 with $`t_0=t_k`$, $`t_1=t_{k+1}`$, $`t_2=t_{k+2}`$ and $`S_{t_2}=\mathrm{sgn}(E(t_{k+2},t_k)\Xi_k)`$. Then $`\lambda=r_k/N_k`$ and $`t_1+1\le t_2`$, so $`\Gamma_k\le C(r_k/N_k)^{1/p}`$. We have $`l_k,l_k',r_k\le u_k`$. If $`u_k\le N_k`$ then $`\sqrt{u_k/N_k}\le(u_k/N_k)^{1/p}`$, and if $`u_k\gt N_k`$ the next bound is trivial because its left side is bounded. So

$`|I_k|+|I_k'|+\Gamma_k\le C\big((u_k/N_k)^{1/p}+\phi_k\big)\qquad(N_k\gt 0).\qquad(5.7)`$

After multiplication by $`N_k`$ the resulting inequality $`N_k(|I_k|+|I'_k|+\Gamma_k)\le C(N_k^{1-2/p}(N_ku_k)^{1/p}+N_k\phi_k)`$ also holds for $`N_k=0`$. By Young's inequality with the exponents $`p`$ and $`\frac p{p-1}`$, for every $`\delta\gt 0`$

$`N_k(|I_k|+|I'_k|+\Gamma_k)\le\delta N_ku_k+C_\delta(1+N_k^\theta)+CN_k\phi_k.\qquad(5.7')`$

**Step 2 (distance to the span).** We show

$`\phi_{k+1}\le\tfrac14\phi_k+C\sqrt{\Lambda_k}+C\min(1,1/N_k).\qquad(5.8)`$

If $`\Lambda_k\ge\Lambda_0`$ or $`N_k\le1`$ this is trivial because $`\phi_{k+1}\le1`$. So let $`\Lambda_k\lt \Lambda_0\le\frac18`$ and $`N_k\gt 1`$. Let $`S=S^k_{t_k}`$, $`s_i=\mathrm{Tr}S\sigma_i`$. The loss is $`\lambda=\Lambda_k`$, so $`s_1\ge\frac34`$, $`s_2\le-\frac34`$. With $`F`$ from Step 1 choose $`\delta_1+\delta_2=\mathrm{Tr}F`$, $`s_1\delta_1+s_2\delta_2=\mathrm{Tr}SF`$. Then
$`|\delta_i|\le2\phi_k/(s_1-s_2)\le\frac43\phi_k`$, and $`F'=F-\delta_1\sigma_1-\delta_2\sigma_2`$ has $`\mathrm{Tr}F'=\mathrm{Tr}SF'=0`$, $`\|F'\|_1\le4\phi_k`$. By Lemma 5.1 $`\|E(t_{k+1},t_k)F'\|_1\le\frac14\phi_k`$. So $`\rho_{t_{k+1}}`$ has distance at most $`\frac14\phi_k`$ from the span of $`E\sigma_1,E\sigma_2`$, with bounded coefficients.
It remains to compare $`E\sigma_i`$ with $`\sigma_i^{k+1}`$. Let $`P_\pm=(1\pm S^k)/2`$ at time $`t_{k+1}`$, two projectors. $`\mathrm{Tr}P_-E\sigma_1\le\Lambda_k`$ and $`\mathrm{Tr}P_+E\sigma_2\le\Lambda_k`$. For a state $`\tau`$ and a projector $`P`$, $`\|\tau-P\tau P\|_1\le2\sqrt{\mathrm{Tr}(1-P)\tau}`$. So
$`P_+(E\Xi_k)P_+=\frac{N_k}2E\sigma_1+O(N_k\sqrt{\Lambda_k})`$. On the other hand $`P_+\Xi_{k+1}P_+=\Xi_{k+1}^+=\frac{N_{k+1}}2\sigma_1^{k+1}`$ and $`\Xi_{k+1}=E\Xi_k+O(1)`$. Hence $`\frac{N_{k+1}}2\sigma_1^{k+1}=\frac{N_k}2E\sigma_1+O(N_k\sqrt{\Lambda_k}+1)`$. Traces give
$`N_{k+1}=N_k+O(N_k\sqrt{\Lambda_k}+1)`$, so $`\|\sigma_1^{k+1}-E\sigma_1\|_1\le C(\sqrt{\Lambda_k}+1/N_k)`$ if $`N_{k+1}\gt 0`$. If $`N_{k+1}=0`$ the trace identity gives $`\sqrt{\Lambda_k}+1/N_k\ge c\gt 0`$ and the bound is trivial. The same holds for $`\sigma_2`$. This proves (5.8).

**Step 3 (sum of $`N_k\phi_k`$).** Iterating (5.8): $`\phi_k\le4^{-k}+C\sum_{i\lt k}4^{-(k-1-i)}(\sqrt{\Lambda_i}+\min(1,1/N_i))`$. Since $`N_k\le N_i+C(k-i)`$, $`\Lambda_i\le2`$ and $`N_i\sqrt{\Lambda_i}=\sqrt{N_il_i}`$, we get $`N_k\phi_k\le C\sum_{i\lt k}4^{-(k-i)}(\sqrt{N_il_i}+1+k-i)+C`$ and

$`\sum_{k\lt n}N_k\phi_k\le C\sum_{k\lt n}\sqrt{N_kl_k}+Cn.\qquad(5.9)`$

**Step 4 (closing the estimate).** All $`|I_k|,|I_k'|\le C`$. By (5.4) and $`N_{k+1}\ge0`$, $`l_k\le N_k+C`$. We claim

$`N_{k+1}^2\le N_k^2-\tfrac12N_kl_k+2N_k|I_k|+C.\qquad(5.10)`$

If $`l_k\le N_k`$, then $`(N_k-l_k+I_k)^2\le(N_k-l_k)^2+2N_k|I_k|+C`$ and $`(N_k-l_k)^2\le N_k^2-N_kl_k`$. If $`l_k\gt N_k`$, then $`N_{k+1}\le|I_k|\le C`$, while $`N_k^2-\frac12N_kl_k\ge\frac12N_k^2-CN_k\ge-C`$. This proves (5.10). Let $`X_n=\sum_{k\le n}N_kl_k`$. Let $`D_n=\sum_{k\lt n}(1+N_k^\theta)\ge n`$. Since $`N_0=0`$, summing (5.10) over $`k\lt n`$ and using (5.7'), (5.9) and $`\sqrt x\le\delta x+\frac1{4\delta}`$ gives for every $`\delta\gt 0`$

$`X_{n-1}\le\delta\sum_{k\lt n}N_ku_k+\delta X_{n-1}+C_\delta D_n.\qquad(5.11)`$

Next, $`N_ku_k=N_k(l_k+l_{k+1})+N_k(|I_k|+|I_k'|)`$ and (5.7') with $`\delta=\frac12`$ give $`N_ku_k\le2N_k(l_k+l_{k+1})+C(1+N_k^\theta)+CN_k\phi_k`$. From $`l_k\le N_k+C`$ we get $`l_k^2\le N_kl_k+Cl_k\le N_kl_k+\frac12l_k^2+C`$, so $`l_k^2\le2N_kl_k+C`$. With $`N_k=N_{k+1}+l_k-I_k`$,
$`N_kl_{k+1}\le N_{k+1}l_{k+1}+l_kl_{k+1}+Cl_{k+1}\le C(N_kl_k+N_{k+1}l_{k+1}+1)`$. With (5.9) and $`\sqrt x\le1+x`$ this gives

$`\sum_{k\lt n}N_ku_k\le C(X_n+D_n).\qquad(5.12)`$

Insert this into (5.11) with a small $`\delta`$: $`X_{n-1}\le\frac12X_n+C'D_n`$ for all $`n\ge1`$. Also $`X_n\le Cn^3`$, because $`l_k\le2N_k\le Ck`$. Iterating, $`X_n\le C'\sum_{j\ge0}2^{-j}D_{n+1+j}+\lim_{J\to\infty}2^{-J}X_{n+J}`$ and the limit is $`0`$. Since $`N_{n+i}\le N_n+Ci`$ and $`\theta\lt 1`$ we have
$`N_{n+i}^\theta\le N_n^\theta+C(1+i)`$, so $`D_{n+1+j}\le D_{n}+C(1+j)^2(1+N_n^\theta)`$. Hence $`X_n\le CD_{n+1}`$.

By (5.6), (5.7') with $`\delta=1`$, (5.9) and (5.12) $`\int_0^{nm}|\kappa_t(\rho_t,\Xi_t)|dt\le C\sum_{k\lt n}(N_k\Gamma_k+N_k\phi_k)+Cn\le C(X_n+D_n)\le CD_{n+1}`$. This is (5.13).

For $`p=2`$ it proves (5.1), so $`|Q_2|\le CT`$ and $`\mathrm{QFI}\le C_LT`$ without projection. Lemma 0.1 gives the statement with projection. ∎

Remark. The constants of Section 5 come from compactness and are not explicit. The proof of (5.13) uses only Lemma 5.1 and Lemma 5.3 (with the exponent $`1/p`$). Lemma 5.2 is used in 5.3.

## 6. One non-radiating level and a generic radiating block: growth exponents up to a logarithm

**Theorem 6.** Let $`L=M\oplus0`$ belong to Family I (one non-radiating level, $`M`$ invertible on $`\mathbb C^n`$ without two orthogonal eigenvectors). Then (N) fails. Let $`T\ge1`$.

(a) If $`n\le3`$, then $`\mathrm{QFI}\le C_LT`$. If $`n\ge3`$, then $`\mathrm{QFI}\le C_LT^{2-2/(n-1)}`$. Both hold for all $`H`$ and all initial states without projection, and with an additional factor $`1/p`$ for a projection with success probability $`p`$ of the pair.

(b) Let $`n\ge3`$ and suppose $`M`$ has an eigenvector $`u`$, $`Mu=bu`$, $`|u|=1`$, and there is a unit vector $`\chi\in\mathbb C^n`$ with

$`\chi\perp(M^\dagger)^iu\quad(0\le i\le n-2),\qquad J_0=\mathrm{Im}(\langle\chi|M\chi\rangle\bar b)\neq0.\qquad(6.1)`$

Then there is $`c\gt 0`$ such that for all large $`T`$ some drive, initial state and pure final state $`f`$ give $`\mathrm{QFI}\ge c\,(T/\log T)^{2-2/(n-1)}`$ for the light after projection of both emitters on $`f`$. The success probability of the pair tends to $`\frac14`$ as $`T\to\infty`$ and the mean photon number is at least $`cT`$. The same bound holds without projection.

(c) For every $`n\ge3`$ all matrices $`M`$ outside a set of measure zero satisfy the hypotheses of the theorem and of (b).

(N) fails by 5.1: in every orthogonal invariant pair one member is the dark line.

For $`n=1`$ the operator $`L`$ is a multiple of a projector, Theorem 4. So for one non-radiating level and a generic radiating block of $`n`$ levels the growth exponent, with or without projection, is $`1,1,1,\frac43,\frac32,\frac85,\dots`$ for $`n=1,2,3,4,5,6,\dots`$, and it tends to $`2`$. In (b) further non-radiating levels may be added, since the
construction does not use them. The upper bound (a) is proved for one non-radiating level only. For $`n\ge3`$ we put $`\mathsf p=n-1\ge2`$.

### 6.1 Two lemmas for the upper bound

$`n=2`$ is contained in Theorem 5. Let $`n\ge3`$. We replace Lemma 5.3. One jump is no longer enough to see that two branches are incompatible, and we use up to $`\mathsf p`$ jumps.

**Lemma 6.1 (static).** Let $`n\ge3`$. There is $`c_0\gt 0`$ such that for all unit vectors $`x,y\in\Pi`$

$`\sum_{(i,j)\in\mathcal I}|\langle M^ix|M^jy\rangle|\ge c_0,\qquad\mathcal I=\{(1,0),(0,1)\}\cup\{1,\dots,n-1\}^2.`$

*Proof.* By compactness it is enough that the sum is never zero. Let it be zero. Let $`K_x=\mathrm{span}\{M^ix:i\ge0\}`$ and $`K_y`$ be the cyclic subspaces. They are invariant, and $`MK_x=K_x`$ because $`M`$ is invertible.
*Case 1: $`\dim K_x\le n-1`$ and $`\dim K_y\le n-1`$.* With $`r=\dim K_x`$ the vectors $`x,\dots,M^{r-1}x`$ are a basis of $`K_x`$, so $`Mx,\dots,M^rx`$ are a basis of $`MK_x=K_x`$, and $`r\le n-1`$. The same holds for $`y`$. So the pairs with $`i,j\ge1`$ give $`K_x\perp K_y`$, a contradiction.
*Case 2: $`\dim K_x=n`$.* Then $`Mx,\dots,M^{n-1}x`$ are linearly independent and span a hyperplane. $`My`$ and $`M^2y`$ are orthogonal to it (here $`n-1\ge2`$ is used), so $`M^2y=aMy`$. $`M`$ is invertible, so $`My=ay`$ with $`a\ne0`$. Now $`(0,1)`$ gives $`x\perp My`$, so $`x\perp y`$, and $`M^ix\perp My`$ gives $`M^ix\perp y`$ for $`1\le i\le n-1`$. So $`K_x\perp y`$, impossible since $`K_x=\Pi`$.
The case $`\dim K_y=n`$ is the same with exchanged roles. ∎

**Lemma 6.2.** In Family I with $`n\ge3`$, in the setting of 5.4 and for all $`t_0\le t_1\le t_2`$: $`\int_{t_0}^{t_1}|\kappa_t(\sigma_1(t),\sigma_2(t))|dt\le C(1+t_1-t_0)\lambda^{1/\mathsf p}`$.

*Proof.* Let $`V(t',t)`$ be the no-jump propagator in the frame of 0.6, $`\partial_{t'}V=-\frac12L_{t'}^\dagger L_{t'}V`$. So $`\|V\|\le1`$ and $`\|V(t',t)-1\|\le C(t'-t)`$. For $`s_1\lt \dots\lt s_i`$ put $`Z_i=L_{s_i}V(s_i,s_{i-1})L_{s_{i-1}}\cdots V(s_2,s_1)L_{s_1}`$. Decompose the evolution on $`[t_0,t']`$ by the times of the last $`i`$ jumps.
All terms are positive, so for $`k=1,2`$ and every $`i\ge1`$

$`\sigma_k(t')\ge\int_{t_0\lt s_1\lt \dots\lt s_i\lt t'}V(t',s_i)Z_i\,\sigma_k(s_1)Z_i^\dagger V(t',s_i)^\dagger ds_1\cdots ds_i.\qquad(6.2)`$

*Step 1.* Let $`t=s_1\lt s_2\lt \dots\lt s_{\mathsf p}`$ with $`s_{\mathsf p}-s_1\le\delta`$ and $`\|L_{s_i}-L_t\|\le\delta`$ for all $`i`$. For $`1\le i\le m\le\mathsf p`$ put $`Z_{i,m}=V(s_m,s_i)Z_i`$. Let $`\chi,\omega`$ be unit vectors and $`x,y`$ their projections to $`\Pi_t=(\ker L_t)^\perp`$. We claim that for a fixed small $`\delta`$

$`|x||y|\le C\,\mathcal E,\qquad\mathcal E=|\langle L_t\chi|\omega\rangle|+|\langle\chi|L_t\omega\rangle|+\sum_{i,j=1}^{\mathsf p}|\langle Z_{i,m}\chi|Z_{j,m}\omega\rangle|,\quad m=\max(i,j).\qquad(6.3)`$

Note $`L_t\chi=M_tx`$ and $`L_t\omega=M_ty`$ lie in $`\Pi_t`$. So the first two terms are exactly the terms $`(1,0)`$ and $`(0,1)`$ of Lemma 6.1 for the matrix $`M_t`$. Every $`Z_{i,m}`$ has the factor $`L_{s_1}=L_t`$ on the right, so the other terms are bilinear in $`M_tx`$ and $`M_ty`$. Replace in them every $`V`$ by $`1`$ and every $`L_{s_i}`$ by $`L_t`$. This costs at most
$`C\delta|x||y|`$, and they become $`|\langle M_t^ix|M_t^jy\rangle|`$. By Lemma 6.1 (applied to $`x/|x|,y/|y|`$) $`c_0|x||y|\le\mathcal E+C\delta|x||y|`$. With $`\delta\le c_0/(2C)`$ this is (6.3). We also take $`\delta\le1`$.

*Step 2.* For vectors $`z_1,z_2`$ and a time $`s`$: $`2|\langle z_2|z_1\rangle|\le\|(1+S_s)z_2\|\|z_1\|+\|z_2\|\|(1-S_s)z_1\|`$. Use $`s=t`$ for the first two terms of $`\mathcal E`$ and $`s=s_m`$ for the others. Let $`\sigma_1(t)=\sum p_i\chi_i\chi_i^\dagger`$, $`\sigma_2(t)=\sum q_j\omega_j\omega_j^\dagger`$, let $`x_i,y_j`$ be the projections to $`\Pi_t`$, and
$`h(t)=\sum p_iq_j|x_i|^2|y_j|^2\le1`$. Then $`|\kappa_t(\sigma_1(t),\sigma_2(t))|\le4\|M\|^2h(t)`$, since $`\langle\chi|L_t\chi\rangle=\langle x|M_tx\rangle`$. Squaring (6.3) and averaging gives

$`h(t)\le C(a(t)^2+b(s_1,\dots,s_{\mathsf p})^2),\quad t=s_1,\qquad(6.4)`$

$`a(t)^2=\|(1-S_t)\sigma_1^{1/2}\|_2^2+\|(1-S_t)L_t\sigma_1^{1/2}\|_2^2+\|(1+S_t)\sigma_2^{1/2}\|_2^2+\|(1+S_t)L_t\sigma_2^{1/2}\|_2^2,`$

$`b^2=\sum_{1\le i\le m\le\mathsf p}\big(\|(1-S_{s_m})Z_{i,m}\sigma_1(t)^{1/2}\|_2^2+\|(1+S_{s_m})Z_{i,m}\sigma_2(t)^{1/2}\|_2^2\big).`$

By (i), (ii) of 5.4 and $`(1-S)L=L(1-S)+[L,S]`$, $`\int_{t_0}^{t_1}a^2dt\le C(1+t_1-t_0)\lambda`$. Let $`\Delta=\{t_0\lt s_1\lt \dots\lt s_{\mathsf p}\lt t_1,\ s_{\mathsf p}-s_1\le\delta\}`$. We claim

$`\int_\Delta b^2ds_1\cdots ds_{\mathsf p}\le C(1+t_1-t_0)\lambda.\qquad(6.5)`$

Fix a term of $`b^2`$ with $`\sigma_1`$ (the terms with $`\sigma_2`$ are the same). If $`i\lt m`$, fix $`s_m`$ and integrate over $`s_1,\dots,s_i`$. By (6.2) with $`t'=s_m`$ and by (i) the result is at most $`\mathrm{Tr}(1-S_{s_m})^2\sigma_1(s_m)\le4\lambda`$. If $`i=m\ge2`$, then $`Z_{m,m}=L_{s_m}V(s_m,s_{m-1})Z_{m-1}`$. Write
$`(1-S_{s_m})L_{s_m}=L_{s_m}(1-S_{s_m})+[L_{s_m},S_{s_m}]`$, fix $`s_m`$ and integrate over $`s_1,\dots,s_{m-1}`$. By (6.2) with $`i=m-1`$ the result is at most $`8\|L\|^2\lambda+2\mathrm{Tr}\sigma_1(s_m)[L_{s_m},S_{s_m}]^\dagger[L_{s_m},S_{s_m}]`$. If $`i=m=1`$ the term is part of $`a(t)^2`$. Now integrate over $`s_m`$, using (ii) for the commutator. The remaining variables lie in intervals of
length at most $`\delta\le1`$ and give factors at most $`1`$. This proves (6.5).

*Step 3.* Divide $`[t_0,t_1]`$ into intervals of length at most $`\delta`$ and the compact set $`\mathcal O(L)`$ into finitely many Borel sets of diameter at most $`\delta`$. This divides $`[t_0,t_1]`$ into at most $`C(1+t_1-t_0)`$ measurable cells $`\mathcal T`$ such that (6.4) holds for all $`s_1\lt \dots\lt s_{\mathsf p}`$ in the same cell. Let $`\mu=\lambda^{1/\mathsf p}`$ if $`\lambda\gt 0`$. If $`\lambda=0`$, then $`a=b=0`$ almost everywhere, and the argument below works with every $`\mu\gt 0`$ and gives $`h=0`$ almost everywhere. For $`t\in\mathcal T`$ let $`m(t)`$ be the measure of $`\{t'\in\mathcal T:t'\gt t\}`$. The set of $`t\in\mathcal T`$ with $`m(t)\le\mu`$ has measure at most $`\mu`$, and $`h\le1`$ there. For the other $`t`$ the set of $`(s_2,\dots,s_{\mathsf p})\in\mathcal T^{\mathsf p-1}`$ with
$`t\lt s_2\lt \dots\lt s_{\mathsf p}`$ has measure $`m(t)^{\mathsf p-1}/(\mathsf p-1)!\ge\mu^{\mathsf p-1}/(\mathsf p-1)!`$. Average (6.4) over this set and integrate over $`t`$:

$`\int_{\mathcal T}h\,dt\le\mu+C\int_{\mathcal T}a^2dt+C\mu^{-(\mathsf p-1)}\int_{\mathcal T^{\mathsf p},s_1\lt \dots\lt s_{\mathsf p}}b^2ds.`$

Sum over the cells and use (6.5) and $`\lambda\le2`$: $`\int_{t_0}^{t_1}h\,dt\le C(1+t_1-t_0)(\lambda^{1/\mathsf p}+\lambda+\lambda^{1-(\mathsf p-1)/\mathsf p})\le C(1+t_1-t_0)\lambda^{1/\mathsf p}`$. ∎

### 6.2 Proof of (a)

**Lemma 6.3.** Let $`\mathrm{QFI}(t)`$ be the QFI at time $`t`$ for the same drive and initial state, without projection. Then $`\|\Xi_t\|_1\le\frac14\sqrt{\mathrm{QFI}(t)}`$.

*Proof.* Let $`A`$ be a Hermitian emitter operator with $`\|A\|\le1`$, $`\Psi`$ the joint state of one emitter and its light at time $`t`$, $`\Omega=\Psi\otimes\Psi`$ and $`G`$ the generator for $`[0,t]`$. $`A`$ commutes with the fields. With $`z_s=\langle\Psi|Aa_s|\Psi\rangle=\mathrm{Tr}AE(t,s)(L\rho_s)`$ and $`l_s=\langle\Psi|a_s|\Psi\rangle=\mathrm{Tr}L\rho_s`$ we get
$`\langle\Omega|(A\otimes1)G|\Omega\rangle=i\int_0^t(\bar z_sl_s-z_s\bar l_s)ds=2\int_0^t\mathrm{Im}(z_s\bar l_s)ds.`$
With the phases of 0.2, $`e^{i\theta_s}l_s=\alpha_s`$ and $`e^{i\theta_s}z_s=\mathrm{Tr}AE(t,s)(A_s+iB_s)`$. So the value is $`2\mathrm{Tr}A\Xi_t`$. By Cauchy–Schwarz $`2|\mathrm{Tr}A\Xi_t|\le\|G\Omega\|=\frac12\sqrt{\mathrm{QFI}(t)}`$, because $`\langle G\rangle=0`$. Take the supremum over $`A`$. ∎

Let $`n\ge3`$. Lemma 6.2 is Lemma 5.3 with the exponent $`1/\mathsf p`$. Lemmas 5.1 and 5.2 hold for Family I with every $`n`$. So 5.3 and (5.13) hold with $`p=\mathsf p`$ and $`\theta=\frac{\mathsf p-2}{\mathsf p-1}`$. Let $`W=\max(1,\max_{t\le T}\mathrm{QFI}(t))`$. For $`t\le T`$ let $`n_t`$ be the smallest integer with $`n_tm\ge t`$. Then $`N_k\le\frac14\sqrt W`$ for $`k\lt n_t`$ by Lemma 6.3, and
$`N_{n_t}\le N_{n_t-1}+C`$. So (5.13), 5.3 and (0.1) give $`\mathrm{QFI}(t)\le C(1+t)+C\sum_{k\le n_t}(1+N_k^\theta)\le CTW^{\theta/2}`$ for all $`t\le T`$, $`T\ge1`$. Hence $`W\le CTW^{\theta/2}`$ and

$`W\le CT^{2/(2-\theta)},\qquad\frac2{2-\theta}=\frac{2(\mathsf p-1)}{\mathsf p}=2-\frac2{n-1}.`$

For $`n=3`$ the exponent is $`1`$. Lemma 0.1 adds the projection. ∎

### 6.3 Proof of (b)

Let $`v`$ span the dark line. $`Lu=bu`$, $`b\ne0`$. Extend $`\chi`$ to $`\mathbb C^{n+1}`$ by $`0`$. By (6.1) $`\langle u|L^i\chi\rangle=0`$ for $`0\le i\le\mathsf p-1`$. The drive is periodic. A cycle has four parts. The two instantaneous unitaries are limits of short strong pulses. For fixed $`T`$ the QFI is continuous in the path $`L_t`$ of 0.6 in the $`L^1`$ sense, so strong pulses of finite height reach the same bound up to any chosen factor below $`1`$.

*Burst Hamiltonian.* Let $`A_i=\mathrm{span}(\chi,L\chi,\dots,L^i\chi)`$. For $`i\le\mathsf p-1`$ we have $`A_i\perp u`$. If $`A_i=A_{i-1}`$ for some $`1\le i\le\mathsf p-1`$, then $`A_{i-1}`$ is an invariant subspace of $`M`$ orthogonal to the invariant line $`\mathbb Cu`$, a contradiction. So $`\dim A_i=i+1`$, and there is an orthonormal basis $`e_0=\chi,e_1,\dots,e_{\mathsf p-1},e_{\mathsf p}=u`$ of $`\mathbb C^n`$ with
$`A_i=\mathrm{span}(e_0,\dots,e_i)`$ for $`i\le\mathsf p-1`$. In this basis $`L_{ab}=0`$ for $`a\gt b+1`$. Let $`R=L^\dagger L`$ and let $`H_b`$ be the Hermitian matrix with $`H_b v=0`$, zero diagonal, and

$`-i(H_b)_{ab}=\tfrac12R_{ab}`$ for $`a\gt b`$ if $`b=0`$ or $`a\gt b+1`$, except for $`a=\mathsf p`$, $`\qquad-i(H_b)_{a\mathsf p}=\tfrac12R_{a\mathsf p}`$ for $`a\lt \mathsf p`$,

and $`(H_b)_{b+1,b}=0`$ for $`1\le b\le\mathsf p-2`$. The other entries follow from $`H_b=H_b^\dagger`$. Let $`k=-iH_b-\frac12R`$. Then $`k_{a\mathsf p}=0`$ for $`a\lt \mathsf p`$, so $`ku=k_uu`$. Since $`-iH_b`$ is anti-Hermitian, $`k_{\mathsf pa}=-\frac12\overline{R_{a\mathsf p}}-\frac12R_{\mathsf pa}=-R_{\mathsf pa}=-\langle Lu|Le_a\rangle=-\bar b\langle u|Le_a\rangle`$. This is $`0`$ for
$`a\le\mathsf p-2`$, because $`Le_a\in A_{a+1}\perp u`$. So $`k_{ab}=0`$ for all $`a\gt b+1`$, and $`k_{a0}=0`$ for all $`a\gt 0`$. We have shown

$`k\chi=k_\chi\chi,\qquad ku=k_uu,\qquad LA_i\subseteq A_{i+1},\quad kA_i\subseteq A_{i+1}\quad(0\le i\le\mathsf p-2).\qquad(6.6)`$

*Burst.* Use $`H_b`$ for a time $`m\in(0,1)`$. $`uu^\dagger`$ is stationary during the burst.

*Swap.* The unitary $`W_1`$ exchanges $`u`$ and $`v`$ and fixes the orthogonal complement. It maps $`u^\perp`$ onto $`\mathbb C^n`$.

*Recycling.* For a time $`\tau`$ use $`H_0=\frac i2(1-uu^\dagger)Ruu^\dagger+h.c.`$ It acts on $`\mathbb C^n`$ and makes $`uu^\dagger`$ stationary. $`v`$ is stationary too. $`M`$ has no two orthogonal invariant subspaces, so by the proof of Theorem 4 the dynamics on $`\mathbb C^n`$ contracts traceless operators like $`Ce^{-\gamma\tau}`$. An operator $`|x\rangle\langle v|`$ with $`x\in\mathbb C^n`$ evolves by the drift alone, and
$`\frac d{dt}|x|^2=-|Mx|^2\le-s^2|x|^2`$ with the smallest singular value $`s\gt 0`$ of $`M`$. With a smaller $`\gamma`$ every state $`\rho`$ is mapped to $`q\,uu^\dagger+(1-q)vv^\dagger+O(e^{-\gamma\tau})`$ with $`q=1-\langle v|\rho|v\rangle`$.

*Return.* A unitary $`W_2`$ with $`W_2u=\chi`$, $`W_2v=u`$.

So one cycle maps a state $`\rho`$ to $`q'\chi\chi^\dagger+(1-q')uu^\dagger+O(\eta)`$ with $`q'=1-\langle u|E_b\rho|u\rangle`$, where $`E_b`$ is the burst map and $`\eta=Ce^{-\gamma\tau}`$.

**Loss per cycle.** Let $`\delta_m=\langle u|E_b(\chi\chi^\dagger)|u\rangle`$. We show $`\delta_m\le Cm^{\mathsf p}`$. Expand $`E_b(\chi\chi^\dagger)`$ in the number $`j`$ of jumps, with vectors $`w_j=e^{k(m-s_j)}L\cdots e^{k(s_2-s_1)}Le^{ks_1}\chi`$. Expand the exponentials. A product of $`j`$ factors $`L`$ and $`q`$ factors $`k`$ applied to $`\chi`$ lies in $`A_{j+q}`$ if $`j+q\le\mathsf p-1`$, by (6.6), so it is
orthogonal to $`u`$. The terms with $`q`$ factors $`k`$ have size $`O(m^q)`$. So $`|\langle u|w_j\rangle|\le Cm^{\mathsf p-j}`$ for $`j\le\mathsf p`$. The simplex of jump times has volume $`m^j/j!`$, so the terms $`j\le\mathsf p`$ contribute $`O(m^{j+2(\mathsf p-j)})=O(m^{\mathsf p})`$. The terms $`j\gt \mathsf p`$ have total weight at most $`\sum_{j\gt \mathsf p}(\|L\|^2m)^j/j!=O(m^{\mathsf p+1})`$. This proves the claim.

**Two trajectories.** Start in $`\psi_1=\chi`$ and $`\psi_2=u`$ and let $`\rho_i^k`$ be the state at the start of cycle $`k`$. Then $`\rho_i^k=p_i^k\chi\chi^\dagger+(1-p_i^k)uu^\dagger+O(\eta)`$ with $`p_1^0=1`$, $`p_2^0=0`$ and $`p_i^{k+1}=(1-\delta_m)p_i^k+O(\eta)`$, because $`\langle u|E_buu^\dagger|u\rangle=1`$. So $`p_1^k\ge1-k\delta_m-Ck\eta`$ and $`0\leq p_2^k\le Ck\eta`$ (up to $`O(\eta)`$).
Let $`\alpha_\chi(t),\alpha_u(t)`$ be the amplitudes $`\mathrm{Tr}L\rho_t`$ within a cycle that starts in $`\chi`$ or $`u`$. Then $`x_i=p_i\alpha_\chi+(1-p_i)\alpha_u+O(\eta)`$ and

$`\mathrm{Im}(x_1\overline{x_2})=(p_1-p_2)\,\mathrm{Im}(\alpha_\chi\overline{\alpha_u})+O(\eta).`$

During the burst $`\alpha_u=b`$ and $`\alpha_\chi(t)=\langle\chi|M\chi\rangle+O(t)`$. After the swap the second trajectory sits in the dark state $`v`$, so $`\alpha_u=0`$ exactly. So $`\int_{\rm cycle}\mathrm{Im}(\alpha_\chi\overline{\alpha_u})dt=mJ_0+O(m^2)`$.

Take $`\tau`$ between $`\frac{\mathsf p+1}\gamma\log\frac1m`$ and twice this value, so $`\eta\le Cm^{\mathsf p+1}`$. Run $`n_c=\lfloor c_1m^{-\mathsf p}\rfloor`$ cycles with $`c_1`$ so small that $`n_c\delta_m\le\frac14`$. For small $`m`$ then $`p_1^k-p_2^k\ge\frac12`$ for all $`k\le n_c`$, and

$`\Big|\int_0^{T}\mathrm{Im}(x_1\overline{x_2})dt\Big|\ge\tfrac12n_c(m|J_0|-Cm^2)-Cn_c(m+\tau)m^{\mathsf p+1}\ge\tfrac14n_cm|J_0|,\qquad T=n_c(m+\tau).`$

*Choice of $`m`$ for given $`T`$.* Let $`\tau_0(m)=\frac{\mathsf p+1}\gamma\log\frac1m`$. For large $`T`$ let $`m`$ solve $`c_1m^{-\mathsf p}(m+\tau_0(m))=T`$ (the left side is continuous and decreasing for small $`m`$), let $`n_c=\lfloor c_1m^{-\mathsf p}\rfloor`$ and use the recycling time $`\tau=T/n_c-m`$. Then $`\tau\ge\tau_0(m)`$, so $`\eta\le Cm^{\mathsf p+1}`$ still holds,
$`\tau\le2\tau_0(m)`$ for small $`m`$, and exactly $`n_c`$ cycles fill $`[0,T]`$. $`T`$ is between constant multiples of $`m^{-\mathsf p}\log\frac1m`$, so $`\frac1m\ge c(T/\log T)^{1/\mathsf p}`$.

*Without projection.* Let $`J=\int_0^T\mathrm{Im}(x_1\overline{x_2})dt`$, so $`|J|\ge\frac14n_cm|J_0|\ge cm^{1-\mathsf p}`$. By Corollary 0.3 $`\mathrm{QFI}\ge8J^2\ge cm^{-2(\mathsf p-1)}\ge c(T/\log T)^{2(\mathsf p-1)/\mathsf p}`$. The exponent is $`2-\frac2{n-1}`$.

**With projection.** Project both emitters at time $`T`$, after the last return step, on $`f=(\chi+u)/\sqrt2`$. Let $`\mathcal C`$ be the map of one cycle. For every state $`\rho`$ we have $`\mathcal C\rho=q'\chi\chi^\dagger+(1-q')uu^\dagger+O(\eta)`$, so $`\mathrm{Tr}ff^\dagger\mathcal C\rho=\frac12+O(\eta)`$, uniformly in $`\rho`$. This means $`\|\mathcal C^\dagger(ff^\dagger)-\frac12\|\le C\eta`$.
Backward evolution is unital and contracts the operator norm. So with $`P_t=E^\dagger(T,t)ff^\dagger`$

$`\|P_t-\tfrac12\|\le C\eta\quad\text{for all }t\le T-(m+\tau).\qquad(6.8)`$

*Success probability.* For every initial state one emitter succeeds with probability $`\mathrm{Tr}P_0\rho_0=\frac12+O(\eta)`$, so the pair succeeds with probability $`\frac14+O(\eta)`$.

*QFI.* Let $`\Psi_i`$ be the joint state at time $`T`$ that starts from $`\psi_i`$, and let $`\Phi_i=\langle f|\Psi_i\rangle`$ (field vectors), $`A_{ij}(t)=\langle\Phi_i|a(t)|\Phi_j\rangle`$. Then $`A_{ii}(t)=\mathrm{Tr}P_tL\rho_i(t)`$ with $`\rho_i(t)=E(t,0)\psi_i\psi_i^\dagger`$. By (6.8) $`A_{ii}=\frac12x_i+O(\eta)`$ before the last cycle. In the last cycle, of length $`m+\tau`$, all quantities are bounded. So
$`J':=\int_0^T\mathrm{Im}(A_{11}\overline{A_{22}})dt=\tfrac14J+O(T\eta+m+\tau)=\tfrac14J+O(\log\tfrac1m)=\tfrac14J(1+o(1)),`$
because $`T\eta=O(m\log\frac1m)`$ and $`|J|\ge cm^{1-\mathsf p}`$ with $`\mathsf p\ge2`$. Start in $`(\psi_1+e^{i\theta}\psi_2)/\sqrt2`$. The projected field vector is proportional to $`\Phi=\Phi_1+e^{i\theta}\Phi_2`$. The average over $`\theta`$ in the proof of Corollary 0.3 uses only the definition of the $`A_{ij}`$, so some $`\theta`$ has $`|I|\ge4|J'|`$ in Lemma 0.2.
Here $`\|\Phi_i\|^2=\mathrm{Tr}P_0\psi_i\psi_i^\dagger=\frac12+O(\eta)`$, and $`\|\Phi\|^2`$ is twice the success probability of one emitter, so $`\|\Phi\|^2=1+O(\eta)`$. Lemma 0.2 gives

$`\mathrm{QFI}\ge\frac{4\cdot16J'^2}{2\cdot\frac14}(1+O(\eta))=128J'^2(1+O(\eta))=8J^2(1+o(1)).\qquad(6.9)`$

This is the same lower bound as without projection, so $`\mathrm{QFI}\ge c(T/\log T)^{2-2/(n-1)}`$ for the projected light. For fixed $`T`$ the projected QFI is also continuous in the path $`L_t`$ in the $`L^1`$ sense, because the success probability is not zero. So pulses of finite height suffice here too.

**Photon number.** The flux of the superposition is $`\frac12\sum_i\mathrm{Tr}L^\dagger L\rho_i(t)+\mathrm{Re}(e^{i\theta}\mathrm{Tr}L^\dagger LE(t,0)(\psi_2\psi_1^\dagger))`$ with $`\rho_i(t)=E(t,0)\psi_i\psi_i^\dagger`$. By linearity one cycle maps the traceless operator $`u\chi^\dagger`$ to $`g(\chi\chi^\dagger-uu^\dagger)+O(\eta)`$ with
$`g=-\langle u|E_b(u\chi^\dagger)|u\rangle`$. In the jump expansion the left vector stays a multiple of $`u`$ and the right vector is $`w_j`$, so $`|g|\le C\sum_{j\le\mathsf p}m^jm^{\mathsf p-j}+O(m^{\mathsf p+1})=O(m^{\mathsf p})`$. Later cycles keep this form with coefficient $`O(m^{\mathsf p})+O(k\eta)`$ for $`k\le n_c`$, which is $`O(m)`$. So after the first cycle the cross term in the flux is $`O(m)`$ at all times. During recycling $`\alpha_\chi\to b`$ exponentially and $`x_1=p_1\alpha_\chi+O(\eta)`$ with $`p_1\ge\frac12`$, so $`|x_1|\ge\frac14|b|`$ except for a bounded time per cycle. Since $`\mathrm{Tr}L^\dagger L\rho_1\ge|x_1|^2`$ and $`\tau\to\infty`$ as $`m\to0`$, $`\bar n\ge cT`$ without projection. With projection the photon number is $`\int_0^T\mathrm{Tr}(L^\dagger P_tL\rho_t)dt/\mathrm{Tr}P_0\rho_0`$. By (6.8) and $`\mathrm{Tr}P_0\rho_0=\frac12+O(\eta)`$ this is at least $`(1-C\eta)`$ times the photon number without projection up to the last cycle, so it is at least $`cT`$ too. ∎

### 6.4 Proof of (c)

A matrix with a chosen eigenvector line $`\mathbb Cu`$ is described by $`u`$, $`b`$, a vector $`c\perp u`$ and a matrix $`N`$ on $`u^\perp`$: $`M=buu^\dagger+uc^\dagger+N`$. These data form a connected real analytic manifold $`\mathcal X`$ (a vector bundle over projective space), and $`(u,b,c,N)\mapsto M`$ is a local diffeomorphism with finite fibres where the eigenvalues of $`M`$ are simple. Fix $`f\in\mathbb C^n`$. Let $`D`$ be the Gram
determinant of the $`n-1`$ vectors $`(M^\dagger)^iu`$, $`0\le i\le n-2`$, and $`\chi'=D\cdot(f-\text{projection of }f\text{ to their span})`$. $`\chi'`$ is a polynomial in the entries of $`M,M^\dagger,uu^\dagger`$ by Cramer's rule. If $`\varphi_1(M,u)=\mathrm{Im}(\langle\chi'|M\chi'\rangle\bar b)\ne0`$, then $`\chi=\chi'/|\chi'|`$ satisfies (6.1). $`\varphi_1`$ is real analytic on $`\mathcal X`$. So its zero set is a null set unless $`\varphi_1`$ vanishes identically. Let $`M_n`$
be the matrix with diagonal $`(i,\lambda_2,\dots,\lambda_{n-1},1)`$, entries $`1`$ directly below the diagonal and zeros elsewhere, where $`\lambda_j`$ are distinct real numbers different from $`0`$ and $`1`$. For $`n=4`$ and $`\lambda=(\frac12,-\frac12)`$

```math
M_4=\begin{pmatrix}i&0&0&0\\1&\frac12&0&0\\0&1&-\frac12&0\\0&0&1&1\end{pmatrix},\qquad u=e_4,\ b=1.\qquad(6.7)
```

In general $`M_ne_n=e_n`$, so $`u=e_n`$ and $`b=1`$. $`M_n^\dagger e_j`$ is $`e_{j-1}`$ plus a multiple of $`e_j`$ for $`j\ge2`$, so the vectors $`(M_n^\dagger)^iu`$, $`0\le i\le n-2`$, span the same space as $`e_2,\dots,e_n`$. With $`f=e_1`$ we get $`\chi'=De_1`$, $`D\neq0`$ and $`\varphi_1=D^2\neq0`$. So (6.1) holds outside a null set. The conditions $`\det M\ne0`$ and simple eigenvalues fail only on null sets. On the set of simple eigenvalues the overlap of two chosen eigenvectors is real analytic in the same way,
and it is not identically zero: a matrix with diagonal $`\lambda_1\gt \dots\gt \lambda_n\gt 0`$, entries $`1`$ directly below the diagonal and zeros elsewhere has eigenvectors with components $`v_j(k)=\prod_{l=j+1}^k(\lambda_j-\lambda_l)^{-1}\gt 0`$ for $`k\ge j`$ and $`0`$ for $`k\lt j`$, so all overlaps are positive. (The pairs $`(M,\{\text{two eigenlines}\})`$ with simple eigenvalues again form a connected manifold.) ∎

For $`M_4`$ and $`M_5`$ (with $`\lambda=(\frac12,-\frac12)`$ and $`(\frac12,-\frac12,2)`$) no two eigenvectors are orthogonal and (6.1), (6.6) hold (exact checks in the program). Numerically $`\delta_m/m^{n-1}`$ tends to $`1/(n-1)!`$ for these matrices. The projected QFI of the pulsed drive was also computed
directly, from the overlap $`\langle\Omega|R_\varphi|\Omega\rangle`$ of the projected pair state for small $`\varphi`$. It agrees with the QFI without projection to three digits or more, the pair succeeds with probability $`0.250`$, and $`\mathrm{QFI}\cdot m^{2(n-2)}`$ approaches a constant for $`n=4`$ and $`n=5`$, as (6.9) predicts.

## 7. What stays open and how this relates to earlier work

For $`d\ge4`$ the theorems above decide the question for all $`L`$ with (N) (growth $`T^2`$), for $`L`$ of rank one, for phases times Hermitian operators and for all $`L`$ without two orthogonal invariant subspaces (linear). The last class is generic, because a generic $`L`$ has $`d`$ eigenvectors no two of which are orthogonal. For the remaining $`L`$
with $`d\ge4`$ we know that the growth is at most $`T^{2-\eta(L)}`$ with some $`\eta(L)\gt 0`$, that it can be superlinear (Theorems 3 and 6, both also with projection) and that it can be linear (Theorem 1 with several non-radiating levels, Theorem 6 with $`n=3`$). We have no general criterion that separates the two. In particular
we do not know the growth exponent for a radiating block of rank at least two together with two or more non-radiating levels, except in the cases of Theorem 4. Theorem 6 shows that a general criterion cannot be
read off from the types of the orthogonal invariant pairs, because these are the same for $`n=3`$ and $`n=4`$. The logarithm in Theorem 6 (b) comes from the recycling time. We do not know whether it can be removed.

Closest earlier results. arXiv:2504.05111 derives (0.1), proves the linear bound when the emitter dynamics is contractive, gives examples with quadratic growth and reports numerical evidence for a linear law for $`|g\rangle\langle e|`$ with dark levels. It states that a rigorous treatment of the role of the level structure remains open. arXiv:2602.16067 characterises the operators whose dynamics is
contractive for every drive. An emitter $`|g\rangle\langle e|`$ with a non-radiating level is not in that class, because two orthogonal dark states are invariant. New here are Theorem 1, both directions of Theorem 2, the intermediate growth of Theorem 3, the complete answer for $`d\le3`$ in Theorem 5 and the growth exponents $`2-\frac2{n-1}`$ of Theorem 6 (up to a logarithm, for one non-radiating level and a radiating block outside a null set).
