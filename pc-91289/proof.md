# The four-copy Bell-fidelity endpoint is not attained at Schmidt number three

## 1. Statement

Notation. $`|\Phi^+\rangle=(|00\rangle+|11\rangle)/\sqrt2`$, $`\Phi=|\Phi^+\rangle\langle\Phi^+|`$, $`\rho(F)=F\Phi+(1-F)(I-\Phi)/3`$. SN is the Schmidt number across Alice : Bob, the minimum over pure decompositions of the largest Schmidt rank. $`F_B=3^{1/4}/2=0.65803700647...`$. $`F^*`$ is the largest $`F`$ with $`SN(\rho(F)^{\otimes4})\le3`$ (Lemma 2 shows that these $`F\ge1/4`$ form a closed interval).

**Theorem.**

(a) $`SN(\rho(F_B)^{\otimes4})=4`$. So the value three is not attained at the endpoint $`F_B`$.

(b) $`0.658036656\le F^*\lt 0.6580366801\lt F_B-3.263\cdot10^{-7}`$.

(c) For every orthogonal projector $`P`$ of rank three on $`(\mathbb C^2)^{\otimes4}`$, with $`A_j(P)=\sum_{wt(W)=j}|{\rm Tr}\,PW|^2`$ over the four-qubit Pauli words,

    0.4016 A_1 + 0.3778 A_2 + 0.0556 A_3 - 0.8338 A_4  <=  gamma = 12.7508678341,

while the profile required at $`F_B`$ gives a value larger than $`\gamma+0.0054`$.

Part (c) is the separating linear inequality for all rank-three projectors. In fact a stronger inequality with a nonnegative extra term is proved (Proposition 8), and the extra term gives (b).

What is computer assisted: Proposition 8 uses a stored certificate, checked by `verify.py`. The residual and the positivity of the certificate are checked in exact integer arithmetic. Two smallest singular values are bounded in double precision with proved error bounds (section 9). The lower bound in (b) uses an exact rational decomposition. The dimension 884 in Lemma 4 is computed with fractions. Everything else is proved here by hand.

## 2. Reduction to matrices

Write a vector of $`\mathbb C^{16}\otimes\mathbb C^{16}`$ as $`|X\rangle=\sum X_{ij}|i\rangle|j\rangle`$. Its Schmidt rank is the rank of $`X`$ and its norm is $`\|X\|=({\rm Tr}X^\dagger X)^{1/2}`$. For a Pauli word $`W`$ let $`\Phi_W`$ be the projector on $`|W\rangle/4`$. The 256 vectors $`|W\rangle/4`$ are an orthonormal basis, and $`\langle X|\Phi_W|X\rangle=|{\rm Tr}XW|^2/16`$ since $`W=W^\dagger`$. In this basis $`\rho(F)^{\otimes4}=\sum_W F^{4-wt(W)}((1-F)/3)^{wt(W)}\Phi_W`$, because $`|\Phi^+\rangle`$ corresponds to the identity and the other three Bell states to the other Pauli matrices. Put

```math
b_j(X)=\tfrac1{16}\sum_{wt(W)=j}|{\rm Tr}XW|^2,\qquad \tau_j(F)=\tbinom4jF^{4-j}(1-F)^j,\qquad T_j(F)=48\,\tau_j(F).
```

Then $`\sum_jb_j(X)=\|X\|^2`$ and $`\sum_j\tau_j(F)=1`$.

**Lemma 1.** $`SN(\rho(F)^{\otimes4})\le3`$ if and only if $`\tau(F)=\sum_kp_kb(X_k)`$ for finitely many $`X_k`$ of rank at most three and $`p_k\gt 0`$.

*Proof.* If $`\rho(F)^{\otimes4}=\sum_kp_k|X_k\rangle\langle X_k|`$ with ranks at most three, take the trace with $`\sum_{wt(W)=j}\Phi_W`$. The left side gives $`3^j\binom4jF^{4-j}((1-F)/3)^j=\tau_j(F)`$ and the right side gives $`\sum_kp_kb_j(X_k)`$. Conversely, let $`\tau(F)=\sum p_kb(X_k)`$ and $`\sigma=\sum p_k|X_k\rangle\langle X_k|`$. Average $`\sigma`$ over $`U\otimes\bar U`$ with $`U=u_1\otimes u_2\otimes u_3\otimes u_4`$, each $`u_q`$ from the single-qubit Clifford group, and over the 24 permutations of the four pairs. These operations are product unitaries, so Schmidt ranks do not change. They map $`|X\rangle`$ to $`|UXU^\dagger\rangle`$. Averaging over the Pauli subgroup removes all matrix elements between different $`|W\rangle`$, because two different words are distinguished by the sign with which some Pauli word commutes with them. The rest of the Clifford group permutes the three nontrivial Pauli matrices of each qubit transitively, and the permutations of the pairs act transitively on the sets of given size. The average is therefore $`\sum_j\beta_j\sum_{wt(W)=j}\Phi_W`$, and $`\beta_j3^j\binom4j=\sum_kp_kb_j(X_k)=\tau_j(F)`$. This is $`\rho(F)^{\otimes4}`$. $`\square`$

**Lemma 2.** If $`SN(\rho(F)^{\otimes4})\le3`$ and $`1/4\le F'\le F`$, then $`SN(\rho(F')^{\otimes4})\le3`$. The set of such $`F`$ is closed.

*Proof.* Apply to Alice's qubit of each pair the channel that does nothing with probability $`1-q`$ and applies a uniformly random Pauli matrix (identity included) with probability $`q`$. It maps $`\rho(F)`$ to $`\rho((1-q)F+q/4)`$. A mixture of local unitaries does not increase the Schmidt number. Closedness: the convex hull of the compact set of normalised vectors of Schmidt rank at most three is compact. $`\square`$

**Lemma 3 (Bell bound, Terhal and Horodecki).** If $`{\rm rank}X\le3`$ then $`|{\rm Tr}X|^2\le3\|X\|^2`$. Hence $`SN(\rho(F)^{\otimes4})\le3`$ implies $`16F^4\le3`$, that is $`F\le F_B`$.

*Proof.* Let $`P`$ be a projector of rank three whose range contains the range of $`X`$. Then $`{\rm Tr}X={\rm Tr}PX`$ and Cauchy-Schwarz gives $`|{\rm Tr}PX|^2\le3\|X\|^2`$. For the second part, $`b_0(X)=|{\rm Tr}X|^2/16`$ and $`\tau_0=F^4`$. $`\square`$

**The upper bound four in (a).** For two copies the same argument as in Lemma 1 applies with $`4\times4`$ matrices. The rank-two projectors $`|0\rangle\langle0|\otimes I`$ and $`(I+\sigma_x\otimes\sigma_x)/2`$ have weight profiles $`(4,4,0)`$ and $`(4,0,4)`$. At $`F=1/\sqrt2`$ the target $`8(F^2,2F(1-F),(1-F)^2)`$ equals $`(4,8\sqrt2-8,12-8\sqrt2)=(2\sqrt2-2)(4,4,0)+(3-2\sqrt2)(4,0,4)`$. Both weights are positive and their sum is one. So $`SN(\rho(1/\sqrt2)^{\otimes2})\le2`$, a fact that goes back to Terhal and Horodecki. By the argument of Lemma 2 the same holds for $`1/4\le F\le1/\sqrt2`$, in particular at $`F_B\lt 1/\sqrt2`$. Taking the tensor product of two such decompositions, $`SN(\rho(F_B)^{\otimes4})\le4`$.

The rest of the proof shows that $`SN\le3`$ fails for $`F=0.6580366801`$. By Lemma 2 it then fails for all larger $`F`$, which gives the upper bound in (b) and, with the last paragraph, (a).

## 3. The functional and the stability inequality

Fix $`c=(0,\,0.4016,\,0.3778,\,0.0556,\,-0.8338)`$ and $`\lambda=0.0175`$. For a $`16\times16`$ matrix $`Y`$ let

```math
C(Y)=\tfrac1{16}\sum_Wc_{wt(W)}{\rm Tr}(WY)\,W .
```

$`C`$ is linear and self-adjoint for $`\langle Y,Z\rangle={\rm Tr}Y^\dagger Z`$, with largest eigenvalue $`\max_jc_j=0.4016`$. Put $`g(X)=\langle X,C(X)\rangle=\sum_jc_jb_j(X)`$. For a rank-three projector $`P`$ define

```math
h(P)=\sum_jc_jA_j(P)+16\lambda\Big({\rm Tr}\,P\,C(P)^2-\tfrac13({\rm Tr}\,P\,C(P))^2\Big).
```

Let $`v(P)\ge0`$ be given by $`3v(P)^2={\rm Tr}PC(P)^2-\frac13({\rm Tr}PC(P))^2`$. The right side is $`\|PC(P)-\frac13{\rm Tr}(PC(P))P\|^2`$, so it is nonnegative. Since $`{\rm Tr}PC(P)=\frac1{16}\sum c_jA_j(P)`$, one has $`g(P/\sqrt3)=\frac1{48}\sum_jc_jA_j(P)`$ and

```math
h(P)=48\,(g(P/\sqrt3)+\lambda v(P)^2)\ \ge\ \sum_jc_jA_j(P).\tag{1}
```

**Lemma 10 (necessary condition).** Suppose $`h(P)\le\gamma`$ for all rank-three projectors $`P`$. If $`SN(\rho(F)^{\otimes4})\le3`$, then with $`\kappa=16F^4/3`$

```math
\tfrac1{48}\sum_jc_jT_j(F)\ \le\ \kappa\,\tfrac{\gamma}{48}+(1-\kappa)\big(\tfrac1\lambda+\max_jc_j\big).\tag{2}
```

*Proof.* Let $`X`$ have rank at most three and $`\|X\|=1`$. Multiply $`X`$ by a phase so that $`{\rm Tr}X\ge0`$. This changes neither $`b(X)`$ nor $`g(X)`$. Let $`P`$ be a rank-three projector whose range contains the range of $`X`$, so $`PX=X`$. Then $`\langle P/\sqrt3,X\rangle={\rm Tr}X/\sqrt3=:\cos\theta`$ with $`0\le\theta\le\pi/2`$. Hence $`X=\cos\theta\,P/\sqrt3+\sin\theta\,E`$ with $`\|E\|=1`$, $`\langle P,E\rangle=0`$ and $`PE=E`$ (if $`\sin\theta=0`$ choose any such $`E`$). Expand:

```math
g(X)=\cos^2\theta\,g(P/\sqrt3)+\tfrac{2}{\sqrt3}\sin\theta\cos\theta\,{\rm Re}\langle E,C(P)\rangle+\sin^2\theta\,g(E).
```

Because $`PE=E`$ and $`E\perp P`$, $`\langle E,C(P)\rangle=\langle E,PC(P)-\frac13{\rm Tr}(PC(P))P\rangle`$, whose modulus is at most $`\sqrt3\,v(P)`$. Also $`g(E)\le\max c_j`$, and $`2\sin\theta\cos\theta\,v\le\lambda v^2\cos^2\theta+\sin^2\theta/\lambda`$. With (1),

```math
g(X)\le\cos^2\theta\,\tfrac{h(P)}{48}+\sin^2\theta\,(\tfrac1\lambda+\max c_j)\le\cos^2\theta\,\tfrac{\gamma}{48}+\sin^2\theta\,(\tfrac1\lambda+\max c_j).
```

In a decomposition $`\tau(F)=\sum p_kb(X_k)`$ normalise the $`X_k`$, so $`\sum p_k=1`$. The average of $`\cos^2\theta_k=|{\rm Tr}X_k|^2/3=16b_0(X_k)/3`$ is $`16F^4/3=\kappa`$. The average of $`g(X_k)`$ is $`\sum c_j\tau_j(F)`$. Averaging the last inequality gives (2). $`\square`$

The scheme (support projector, concavity, monotonicity in $`F`$) is the one of Wang's three-copy theorem. The new element is the term $`\lambda v^2`$ inside the polynomial inequality. Without it one can use $`|\langle P/\sqrt3,C(E)\rangle|\le v_0`$, where $`v_0=(\max c_j-\min c_j)/2=0.6177`$. This holds because $`E\perp P`$, so a multiple of the identity may be subtracted from $`C`$. With the best multiplier, (2) becomes $`\frac1{48}\sum c_jT_j(F)\le\kappa\gamma/48+(1-\kappa)\max c_j+2v_0\sqrt{\kappa(1-\kappa)}`$. For the present $`c`$ and $`\gamma`$ this weaker condition still holds at $`F=0.65803700447`$, only $`2.0\cdot10^{-9}`$ below $`F_B`$. The program checks this with fractions. So the quadratic term improves the gap by a factor of more than 100. This remark is not used in the proof.

## 4. The function space

Let $`\mathcal G`$ be the set of rank-three projectors on $`\mathbb C^{16}`$. $`U(16)`$ acts on it by conjugation, transitively. Let $`G\subset U(16)`$ be the group generated by $`SU(2)^{\times4}`$ (acting on the four qubits) and the 24 qubit permutations. Let $`\mathcal W`$ be the complex vector space of functions on $`\mathcal G`$ that are polynomials of degree at most five in the entries of $`P`$ and are invariant under $`G`$.

**Lemma 4.** $`\dim\mathcal W\le\sum_{|\lambda|\le5,\ \ell(\lambda)\le3}\dim[\lambda,\lambda]^G=884`$. Here $`[\alpha,\beta]`$ is the irreducible representation of $`U(16)`$ with highest weight $`(\alpha_1,\alpha_2,\dots,0,\dots,-\beta_2,-\beta_1)`$.

*Proof.* Let $`\mathcal F`$ be the space of all polynomials of degree at most five on $`\mathcal G`$. Since $`{\rm Tr}P=3`$, every element of $`\mathcal F`$ is the restriction of a homogeneous polynomial of degree five on the matrices of rank at most three. The homogeneous polynomials of degree five on $`16\times16`$ matrices are, by the Cauchy identity, $`\bigoplus_{|\alpha|=5}V_\alpha\otimes V_\alpha^*`$ under $`U(16)\times U(16)`$. The summand $`\alpha`$ is spanned by matrix elements of the representation $`V_\alpha`$, extended to all matrices, and these vanish on matrices of rank at most three when $`\ell(\alpha)\gt 3`$, because $`V_\alpha(X)`$ acts on the Schur functor of the range of $`X`$. So under conjugation $`\mathcal F`$ is a quotient of $`\bigoplus_{|\alpha|=5,\ell(\alpha)\le3}V_\alpha\otimes V_\alpha^*`$. The irreducible constituents of $`V_\alpha\otimes V_\alpha^*`$ are of the form $`[\alpha',\beta']`$ with $`\alpha',\beta'\subset\alpha`$ and $`|\alpha'|=|\beta'|`$.

The irreducible representations in the space of square integrable functions on $`\mathcal G`$ are exactly the $`[\lambda,\lambda]`$ with $`\ell(\lambda)\le3`$, each with multiplicity one. This is Theorem 4.3 (with Theorem 4.2) of Roy, arXiv 0806.2317, for the Grassmannian of $`m`$-dimensional subspaces with $`m=3`$, $`n=16`$. Roy refers to Goodman and Wallach for the underlying facts and to James and Constantine for the zonal polynomials. For $`\mathcal F`$ only the upper bound is needed, and it has a short direct proof.

Each irreducible representation occurs in $`\mathcal F`$ at most once, and only if it is self-dual. This is Gelfand's lemma: let $`K`$ be the stabiliser of a point $`P_0`$. For two projectors $`P,P'`$ of equal rank there is a unitary that exchanges them (by the canonical form of two subspaces, the pair splits into blocks of size one and two, and in a block of size two two lines are exchanged by a reflection. The blocks of size one that lie in only one of the two ranges are equally many on both sides and are exchanged in pairs). Applied to $`P_0`$ and $`uP_0u^\dagger`$ this gives $`Ku^{-1}K=KuK`$ for all $`u`$. So the bi-$`K`$-invariant functions form a commutative convolution algebra, every irreducible representation $`V`$ has $`\dim V^K\le1`$, and its multiplicity in the functions on $`U(16)/K`$ is $`\dim V^K`$. The normalised spherical function satisfies $`\varphi(u)=\varphi(u^{-1})=\overline{\varphi(u)}`$. It is therefore also the spherical function of the dual representation, and $`V\cong V^*`$. Now $`[\alpha,\beta]^*=[\beta,\alpha]`$, so only $`[\lambda,\lambda]`$ occurs, with $`\ell(\lambda)\le3`$ and $`|\lambda|\le5`$.

Since $`\mathcal W=\mathcal F^G`$, the inequality follows. The dimension is the mean over $`G`$ of the character. For $`\ell(\alpha)+\ell(\beta)\le16`$ the character is (Koike, see equation (144) of arXiv 0704.2029)

```math
\chi_{[\alpha,\beta]}(g)=\sum_\nu(-1)^{|\nu|}s_{\alpha/\nu}(g)\,s_{\beta/\nu'}(g^{-1}).
```

Expand in power sums $`p_k(g)={\rm Tr}g^k`$. For $`g=(u_1\otimes u_2\otimes u_3\otimes u_4)\pi`$ and a cycle of $`\pi`$ of length $`L`$ with ordered product $`u`$ of its factors, the $`k`$-th power contributes $`({\rm tr}\,u^{k/d})^d`$ with $`d=\gcd(k,L)`$. The cycle products are independent and Haar distributed. So the mean is a finite sum of products of integrals $`\int_{SU(2)}\prod_i{\rm tr}(u^{m_i})du`$, each of which is the constant coefficient minus the coefficient of $`z^2`$ in $`\prod_i(z^{m_i}+z^{-m_i})`$. The program does this with fractions and finds 884. It also compares the character formula with Weyl's determinant formula at one group element modulo a prime, for all $`\lambda`$ used. $`\square`$

**The flip.** Let $`J=(i\sigma_y)^{\otimes4}`$, a real matrix with $`J=J^T`$, $`J^2=I`$, $`J\in SU(2)^{\times4}`$. For $`P\in\mathcal G`$ put $`\tilde P=J\bar PJ`$. This is again in $`\mathcal G`$. For $`u\in SU(2)`$, $`(i\sigma_y)\bar u(i\sigma_y)^{-1}=u`$, and $`J`$ commutes with qubit permutations, so $`\widetilde{gPg^\dagger}=g\tilde Pg^\dagger`$ for $`g\in G`$. Hence $`f\mapsto f(\tilde\cdot)`$ is an involution of $`\mathcal W`$, and $`\mathcal W=\mathcal W_+\oplus\mathcal W_-`$ (even and odd functions).

## 5. Gram matrices

For $`P=VV^\dagger`$ with $`V^\dagger V=I_3`$ let $`R=PJ`$, read as a vector of $`\mathbb C^{16}\otimes\mathbb C^{16}`$, and

```math
M(P)=P\otimes|R\rangle\langle R|\otimes|R\rangle\langle R|\quad\text{on }(\mathbb C^{16})^{\otimes5}=\bigotimes_{q=1}^4(\mathbb C^2)^{\otimes5}.
```

$`M(P)\ge0`$. Its entries are polynomials in the entries of $`P`$ of degree $`1+2+2=5`$, since $`\bar P=P^T`$. For $`U\in SU(2)^{\times4}`$, $`R(UPU^\dagger)=UPU^\dagger J=UPJU^T`$, so $`M(UPU^\dagger)=U^{\otimes5}M(P)U^{\dagger\otimes5}`$.

For each spin $`j\in\{1/2,3/2,5/2\}`$ let $`u_1,\dots,u_{m_j}`$ be the integer highest-weight vectors of $`(\mathbb C^2)^{\otimes5}`$ made by the program ($`m_j=5,4,1`$), and $`w_{s,k}=\frac1{k!}L^ku_s`$ for $`0\le k\le2j`$ with $`L`$ the total lowering operator. In a representation of spin $`j`$, $`\|\frac1{k!}L^ku\|^2=\binom{2j}k\|u\|^2`$. So $`e_k\mapsto\binom{2j}k^{-1/2}w_{s,k}`$ defines, for every $`s`$, an intertwiner from one fixed irreducible representation. For a tuple $`t=(j_1,\dots,j_4)`$ and multi-indices $`s,s'`$ put

```math
N_t(P)_{ss'}=\sum_{k_1..k_4}\prod_q\tbinom{2j_q}{k_q}^{-1}\Big\langle\bigotimes_qw_{s_q,k_q}\Big|M(P)\Big|\bigotimes_qw_{s'_q,k_q}\Big\rangle .
```

Finally let $`\mathsf N_t(P)`$, for sorted $`t`$, be the mean of $`N_t`$ over the 24 simultaneous permutations of the qubits (the entries of $`t`$, $`s`$, $`s'`$ permuted together).

**Lemma 5.** (i) $`\mathsf N_t(P)`$ is Hermitian and positive semidefinite. (ii) Its entries belong to $`\mathcal W`$. (iii) $`\mathsf N_t(\tilde P)=\overline{\mathsf N_t(P)}`$. So the entries of $`{\rm Re}\mathsf N_t`$ lie in $`\mathcal W_+`$ and those of $`{\rm Im}\mathsf N_t`$ in $`\mathcal W_-`$.

*Proof.* (i) For fixed $`k`$ the matrix is a compression of $`M(P)\ge0`$. Sums and means with positive weights stay positive. (ii) The degree was counted above. By the intertwining property the sum over $`k`$ is the trace over the irreducible representation of $`SU(2)^{\times4}`$, so conjugation of $`M`$ by $`U^{\otimes5}`$ does not change it. A qubit permutation $`\pi`$ commutes with $`J`$, so $`M(\pi P\pi^\dagger)`$ is $`M(P)`$ with the four tensor blocks permuted, and the mean over permutations is invariant. (iii) $`J\bar V`$ is an isometry with range projector $`\tilde P`$, and $`R(\tilde P)=J\bar PJJ=J(\bar PJ)J=J\,\overline{R(P)}\,J^T`$. Hence $`M(\tilde P)=J^{\otimes5}\,\overline{M(P)}\,J^{\otimes5\dagger}`$. Since $`J\in SU(2)^{\times4}`$ and all $`w_{s,k}`$ are real, (ii) gives the claim. $`\square`$

The certificate holds 38 real matrices $`B_b`$ with dyadic rational entries. Each belongs to a type $`t(b)`$. Put $`N_b(P)=B_b^T\mathsf N_{t(b)}(P)B_b`$. The $`B_b`$ need no special property. They were chosen to split the problem into small blocks of size at most 76.

**Lemma 6.** $`h\in\mathcal W_+`$.

*Proof.* $`C`$ commutes with conjugation by elements of $`G`$, because $`G`$ preserves the span of the words of each weight and acts on it orthogonally. So $`h`$ is $`G`$-invariant. $`A_j`$ has degree two, $`{\rm Tr}PC(P)^2`$ degree three and $`({\rm Tr}PC(P))^2`$ degree four. Under the flip, $`{\rm Tr}\tilde PW=(-1)^{wt(W)}{\rm Tr}PW`$ for Pauli words, since $`i\sigma_y\bar\sigma(i\sigma_y)^{-1}=-\sigma`$ for the three Pauli matrices. So $`A_j(\tilde P)=A_j(P)`$. In the same way $`C(\tilde P)=J\,\overline{C(P)}\,J`$, and the two traces of $`h`$, which are real, do not change. $`\square`$

## 6. Interpolation

The certificate holds $`n=541`$ projectors $`P_1,\dots,P_n`$. Each is given by a $`16\times3`$ matrix $`V_i`$ with entries in $`2^{-3}\mathbb Z[i]`$, and $`V_i^\dagger V_i=I`$ is checked exactly.

**Lemma 7.** If the $`541\times541`$ matrix $`\mathcal N_{ij}=\sum_b\langle{\rm Re}N_b(P_i),{\rm Re}N_b(P_j)\rangle`$ is nonsingular, and if the same matrix with Im in place of Re is nonsingular for a subset of 343 of the points, then a function $`f\in\mathcal W_+`$ with $`f(P_i)=0`$ for all $`i`$ is zero.

*Proof.* The functions $`\psi_i(P)=\sum_b\langle{\rm Im}N_b(P_i),{\rm Im}N_b(P)\rangle`$ for the 343 points lie in $`\mathcal W_-`$ by Lemma 5. A vanishing combination would be in the kernel of the second matrix. So $`\dim\mathcal W_-\ge343`$ and $`\dim\mathcal W_+\le884-343=541`$. The functions $`\varphi_i(P)=\sum_b\langle{\rm Re}N_b(P_i),{\rm Re}N_b(P)\rangle`$ lie in $`\mathcal W_+`$ and are independent for the same reason, so they are a basis. If $`f=\sum y_i\varphi_i`$ vanishes at all $`P_j`$, then $`\mathcal Ny=0`$, so $`y=0`$. $`\square`$

As a consequence $`\dim\mathcal W=884`$ exactly, $`\dim\mathcal W_+=541`$ and $`\dim\mathcal W_-=343`$.

## 7. The main inequality

**Proposition 8.** $`h(P)\le\gamma=12.7508678341`$ for every rank-three projector $`P`$.

*Proof.* The certificate holds real symmetric rational matrices $`Q_b^0`$. The program establishes the following.

1. $`Q_b^0\ge2\cdot10^{-8}I`$ for every $`b`$. This is exact: with $`2^{50}Q_b^0`$ integer and $`m=\lceil2\cdot10^{-8}\cdot2^{50}\rceil`$, all leading principal minors of the integer matrix $`2^{50}Q_b^0-mI`$ are positive (Sylvester's criterion, fraction-free elimination).
2. Let $`r_i=\gamma-h(P_i)-\sum_b\langle Q_b^0,{\rm Re}N_b(P_i)\rangle`$. These are exact rational numbers.
3. The two matrices of Lemma 7 are nonsingular, and the smallest singular value of the $`541`$-row matrix with rows $`({\rm Re}N_b(P_i))_b`$ is at least $`\sigma\gt 0.07`$.
4. $`\sum_ir_i^2\le(10^{-11}\sigma)^2`$.

Let $`y=\mathcal N^{-1}r`$ and $`Q_b=Q_b^0+\sum_iy_i{\rm Re}N_b(P_i)`$. The correction has Frobenius norm $`(r^T\mathcal N^{-1}r)^{1/2}\le\|r\|/\sigma\le10^{-11}`$, so $`Q_b\ge(2\cdot10^{-8}-10^{-11})I\gt 0`$. The function

```math
f(P)=\gamma-h(P)-\sum_b\langle Q_b,{\rm Re}N_b(P)\rangle
```

is in $`\mathcal W_+`$ by Lemmas 5 and 6, and $`f(P_i)=r_i-(\mathcal Ny)_i=0`$. By Lemma 7, $`f=0`$ on all of $`\mathcal G`$. For real symmetric $`Q_b\ge0`$, $`\langle Q_b,{\rm Re}N_b\rangle={\rm Tr}\,Q_bN_b\ge0`$ since $`N_b(P)\ge0`$. Hence $`\gamma-h(P)\ge0`$. $`\square`$

The corrected $`Q_b`$ is not printed. It exists and is positive, and this is all the proof needs.

## 8. Conclusion of the upper bound

By (1) and Proposition 8, $`\sum c_jA_j(P)\le\gamma`$. This is (c), and $`\sum_jc_jT_j(F_B)\gt \gamma+0.0054`$ is checked with a rational enclosure of $`3^{1/4}`$.

At $`F=0.6580366801`$ inequality (2) is violated. This is a comparison of rational numbers, done exactly. By Lemma 10, $`SN(\rho(F)^{\otimes4})\ge4`$ there. By Lemma 2 the same holds for every larger $`F`$. So $`F^*\lt 0.6580366801`$. $`\square`$

A direct argument for (a) alone: at $`F_B`$ one has $`\kappa=1`$, so all seeds have $`\cos\theta=1`$ and are projectors up to a phase, and (2) reads $`\sum c_jT_j(F_B)\le\gamma`$, which is false.

## 9. Error bounds used by the checker

All entries of $`V_i`$ and $`P_i`$ are integers after scaling by $`2^3`$ and $`2^4`$ at most. Before the last scaling the arrays $`V\otimes R\otimes R`$ have entries of modulus at most $`2^{11}`$. The rows of the integer matrix of the $`w_{s,k}`$ have $`\ell^1`$ norm at most 24, so after four transforms, and in every partial sum, the numbers are below $`2^{11}\cdot24^4\lt 2^{30}`$. The Gram sums are bounded, including all partial sums of absolute values, by the largest diagonal entry (Cauchy-Schwarz). The program asserts that 48 times the largest diagonal entry is below $`2^{53}`$. So the double precision computation of $`\mathsf N_t(P_i)`$, up to a common known factor, is exact integer arithmetic. The integers $`{\rm Tr}P W`$ are at most $`48`$ in modulus, and the entries in the computation of $`{\rm Tr}PD_jD_k`$ stay below $`2^{46}`$, so $`h(P_i)`$ is exact too. The sums in $`r_i`$ are done with integers split into short limbs, every partial sum below $`2^{63}`$. So the $`r_i`$ are exact.

The entries of $`B_b`$ and $`2^{50}Q_b^0`$ are integers below $`2^{53}`$ up to a power of two (asserted by the program), so their conversion to double precision is exact.

Rounded arithmetic is used only for the two smallest singular values of Lemma 7. Let $`u=2^{-53}`$ and $`\gamma_m=mu/(1-mu)`$. IEEE double precision with rounding to nearest is assumed, and matrix products computed from the usual sums of products, in any order and with or without fused operations.

**Products.** In a computed inner product with $`m`$ terms each term $`x_iy_i`$ is multiplied by at most $`m`$ factors $`1+\delta`$ with $`|\delta|\le u`$. So the error is at most $`\gamma_m\sum|x_i||y_i|`$, and $`|fl(XY)-XY|\le\gamma_m|X||Y|`$ entrywise with $`m`$ the inner dimension. The Frobenius error of $`B^T\mathsf NB`$ is therefore at most $`\gamma_{2S+8}\|B\|_F^2\|\mathsf N\|_F`$, with $`S`$ the size of $`\mathsf N`$ and the scaling included. The square root of the sum of the squares over all points is an upper bound $`\varepsilon`$ for the perturbation of every singular value of the matrix of rows. For the row matrix $`Y`$ the error of $`fl(YY^T)`$ is at most $`\gamma_m\|Y\|_F^2`$.

**Lemma 9.** Let $`A`$ be symmetric of size $`n`$ and let the Cholesky factorisation of $`A`$ in floating point run to completion. Then $`\lambda_{\min}(A)\ge-\frac{\gamma_{n+1}}{1-\gamma_{n+1}}{\rm Tr}A`$, up to a term for underflow that is far below $`10^{-290}`$ for the sizes here.

*Reference and proof.* This is bound I in section 3 of Rump, Verification of positive definiteness, BIT 46 (2006) 433-452, together with Theorem 2.3 there. Rump attributes it in essence to Demmel (LAPACK Working Note 14) and to Higham, Accuracy and Stability of Numerical Algorithms. The argument is short. The computed factor satisfies $`\hat R^T\hat R=A+\Delta`$ with $`|\Delta|\le\gamma_{n+1}|\hat R^T||\hat R|`$. So $`\|\Delta\|\le\gamma_{n+1}\|\hat R\|_F^2=\gamma_{n+1}{\rm Tr}(A+\Delta)`$. The diagonal of the same bound gives $`{\rm Tr}(A+\Delta)\le{\rm Tr}A/(1-\gamma_{n+1})`$. Since $`A+\Delta\ge0`$, the claim follows. $`\square`$

The program does not call a library for this step. It runs the textbook factorisation with single elementwise operations, to which the lemma applies directly. The lemma is applied to $`A-sI`$ with $`s=0.006`$ and $`s=0.003`$, and the rounding of the subtraction is added. From a lower bound $`\mu`$ of the smallest eigenvalue of $`YY^T`$ one gets $`\sqrt\mu-\varepsilon`$ as lower bound of the smallest singular value of the exact row matrix. The total error is more than 500 times smaller than the shifts.

## 10. The lower bound

`lower_bound.json` holds five pairs of $`16\times3`$ Gaussian integer matrices $`L_k,R_k`$. $`X_k=L_kR_k^\dagger`$ has rank at most three. The program computes the rational vectors $`b(X_k)`$ exactly, solves the $`5\times5`$ system $`\sum_kp_kb(X_k)=\tau(0.658036656)`$ in fractions and finds $`p_k\gt 0`$ for all $`k`$. By Lemma 1, $`SN(\rho(0.658036656)^{\otimes4})\le3`$, so $`F^*\ge0.658036656`$. $`\square`$

## 11. Remarks

* A numerical maximisation of $`h`$ over projectors gives 12.750598, so $`\gamma`$ is close to optimal for this $`c`$ and $`\lambda`$. A numerical search over all rank-three $`X`$ gives $`F^*\approx0.6580366562`$. Both statements are numerical and are not used.
* The certificate has degree five in $`P`$. The relaxations of degree two to four that were tried were too weak.
* Open: the exact value of $`F^*`$ inside the interval of length less than $`2.5\cdot10^{-8}`$ in (b).
