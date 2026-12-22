# A certified second-order Trotter bound for ordered CSA/DF sums

## 1. Setting and statement

$N$ spatial orbitals, $\eta$ electrons with $1\le\eta\le 2N-1$, and $\mathcal H_\eta$ the whole $\eta$-electron sector. $E(X)=\sum_{pq}X_{pq}E_{pq}$ with $E_{pq}=\sum_\sigma a^\dagger_{p\sigma}a_{q\sigma}$. All norms are operator norms on $\mathcal H_\eta$. Fragments are $H_m=\alpha^\top n+\frac12 n^\top\beta n$ with $n_j=E(u_ju_j^\top)$, where $u_j$ are the columns of a real orthogonal $U_m$ and $\beta$ is real symmetric. The $n_j$ of one fragment commute and have values 0, 1, 2. The order is $H_1,\dots,H_M$, with half steps for $m<M$ and a full step for $M$. $B_a=\sum_{b>a}H_b$ and $H_{sim}=\sum_mH_m$. (The program counts fragments from 0.)

For self-adjoint $O$ let $h(O)=\min_c\|O-c\|$, half the spectral range. Then $\|[O,Z]\|\le2h(O)\|Z\|$ for every $Z$, because a scalar shift does not change the commutator.

Constants: $\nu=\eta/N$, $v=2\eta-(\eta\bmod2)-\eta^2/N$, $C_0=\eta(N+2-\eta/2)-\eta^2/N$.

**Theorem.** The number $A'$ defined in Section 5 satisfies, for every real $t$ and every positive integer $r$,
$$\|e^{-itH_{sim}}-S_2(t/r)^r\|_{\mathcal H_\eta}\le A'|t|^3/r^2 .$$
It is computed with $O(M(K+m))$ dense symmetric eigenvalue or singular value problems of size $O(N^2)$, where $K=O(N^2)$ and $m\le N$ are chosen numbers of modes. This is polynomial in $N$, $M$, the input length and the working precision. The computed number is a valid upper bound at any working precision (Section 6). The precision only changes the size of the added error terms.

## 2. Reduction to double commutators (known)

**Lemma 1** (Childs, Su, Tran, Wiebe, Zhu, arXiv:1912.08854, Proposition 16 in the arXiv HTML text, cited as Proposition 10 in the problem statement). The statement of the theorem holds with
$$A'\ \text{replaced by}\ \sum_{a<M}\Big(\tfrac1{12}\|[B_a,[B_a,H_a]]\|+\tfrac1{24}\|[H_a,[H_a,B_a]]\|\Big).$$
That proposition is for one step. The $r$-step form follows because $\|x^r-y^r\|\le r\|x-y\|$ for unitary $x,y$, and $r(|t|/r)^3=|t|^3/r^2$. All operators conserve particle number, so the proposition applies to their restrictions to $\mathcal H_\eta$. Negative $t$ follows by replacing every $H_m$ by $-H_m$.

It remains to bound the two norms for each $a$. Fix $a$ and write $H=H_a$, $B=B_a$.

## 3. Bounds for one-body and two-body operators

**Lemma 2 (one-body range).** Let $X$ be Hermitian $N\times N$ with eigenvalues $x_1\ge\dots\ge x_N$. The largest eigenvalue of $E(X)$ on $\mathcal H_\eta$ is $\mathrm{hi}(x)=2\sum_{j\le k}x_j+(\eta\bmod2)x_{k+1}$ with $k=\lfloor\eta/2\rfloor$, and the smallest is $-\mathrm{hi}(-x)$.
*Proof.* A unitary change of orbitals gives $E(X)=\sum_jx_jn_j$ with commuting $n_j\in\{0,1,2\}$ and $\sum_jn_j=\eta$. All such occupation vectors occur. The maximum of the linear form fills the largest values first. $\square$

**Lemma 3 (norm of a traceless unit mode).** If $X$ is Hermitian, $\mathrm{tr}X=0$ and $\|X\|_F\le1$, then $E(X)^2\le v$.
*Proof.* In the eigenbasis $E(X)=\sum_jx_jy_j$ with $y_j=n_j-\nu$, since $\sum x_j=0$. By Cauchy-Schwarz $E(X)^2\le\sum_jy_j^2=\sum_jn_j^2-\eta^2/N$. Under $n_j\in\{0,1,2\}$ and $\sum n_j=\eta$, $\sum n_j^2=\eta+2\#\{j:n_j=2\}\le\eta+2\lfloor\eta/2\rfloor=2\eta-(\eta\bmod2)$. $\square$

**Lemma 4 (total weight).** Let $X_\mu$ be an orthonormal basis of the traceless Hermitian $N\times N$ matrices (trace inner product). Then $\sum_\mu E(X_\mu)^2\le C_0$.
*Proof.* Adding $I/\sqrt N$ gives an orthonormal basis of all Hermitian matrices, and $\sum E(X)^2$ over it equals $\sum_{pq}E_{pq}E_{qp}$, because this expression does not depend on the orthonormal basis. The added element contributes $\eta^2/N$. The anticommutation rules give $\sum_{pq}E_{pq}E_{qp}=(N+2)\hat N-\sum_{\sigma\tau}S_{\sigma\tau}S_{\tau\sigma}$ with $S_{\sigma\tau}=\sum_pa^\dagger_{p\sigma}a_{p\tau}$. To see this, use $\sum_qa_{q\sigma}a^\dagger_{q\tau}=N\delta_{\sigma\tau}-\sum_qa^\dagger_{q\tau}a_{q\sigma}$, which gives $N\hat N$ and a remainder $-\sum a^\dagger_{p\sigma}a^\dagger_{q\tau}a_{q\sigma}a_{p\tau}$. Then use $a^\dagger_{q\tau}a_{q\sigma}a_{p\tau}=a_{p\tau}a^\dagger_{q\tau}a_{q\sigma}-\delta_{pq}a_{q\sigma}$. The delta term sums to $2\hat N$ over the two values of $\tau$. Finally $\sum_{\sigma\tau}S_{\sigma\tau}S_{\tau\sigma}=\hat N^2/2+2\mathbf S^2\ge\hat N^2/2$. $\square$

**Lemma 5 (capped Ky Fan bound).** Let $X_\mu$ be as in Lemma 4, $W$ real symmetric, and $O=\frac12\sum_{\mu\nu}W_{\mu\nu}E(X_\mu)E(X_\nu)$. Suppose $W=\sum_k\lambda_kq_kq_k^\top+R$ with real vectors $q_k$ (not assumed orthonormal), let $\delta\ge\|\sum_kq_kq_k^\top\|-1$ with $\delta\ge0$, $L_k=\sum_\mu(q_k)_\mu X_\mu$, and let $c_k\ge\|E(L_k)\|^2$. Define $\mathrm{LP}(\lambda,c,\tau)=\max\{\sum_k\lambda_kx_k:0\le x_k\le c_k,\ \sum_kx_k\le\tau\}$. With $\tau=(1+\delta)C_0$, every unit vector $\psi\in\mathcal H_\eta$ satisfies
$$-\tfrac12\mathrm{LP}(-\lambda,c,\tau)-\tfrac12C_0\|R\|_F\le\langle\psi,O\psi\rangle\le\tfrac12\mathrm{LP}(\lambda,c,\tau)+\tfrac12C_0\|R\|_F .$$
*Proof.* Let $\Gamma_{\mu\nu}=\mathrm{Re}\langle E(X_\mu)\psi,E(X_\nu)\psi\rangle$. It is positive semidefinite with trace at most $C_0$ by Lemma 4. As $W$ is symmetric, $\langle O\rangle=\frac12\mathrm{tr}(W\Gamma)$. Put $x_k=q_k^\top\Gamma q_k=\|E(L_k)\psi\|^2$. Then $0\le x_k\le c_k$ and $\sum_kx_k=\mathrm{tr}(\Gamma\sum q_kq_k^\top)\le(1+\delta)C_0$. So $x$ is feasible for the linear program. The rest is $|\mathrm{tr}(R\Gamma)|\le\|R\|\,\mathrm{tr}\Gamma\le\|R\|_FC_0$. $\square$

The linear program is solved by filling the largest positive $\lambda_k$ first. By Lemma 3, $c_k=v\|q_k\|^2$ is always allowed. With only these caps the lemma is the Ky Fan bound of the problem statement. The caps from Lemma 2 for the individual $L_k$ make it smaller.

*Two uses.* (i) $W$ on symmetric real $X_s$ gives a half range $\frac14[\mathrm{LP}(\lambda)+\mathrm{LP}(-\lambda)]$ plus the residual term. (ii) Let $X_s$ be symmetric real and $Y_c$ antisymmetric real, orthonormal, so that $iY_c$ is Hermitian. For $D=\frac12\sum_{sc}C_{sc}\{E(X_s),E(Y_c)\}$ the operator $iD$ has the form of Lemma 5 with $W=\begin{pmatrix}0&C\\C^\top&0\end{pmatrix}$ in the basis $\{X_s,iY_c\}$. If $C=\sum_j\sigma_ju_jw_j^\top+R$, then $W=\sum_j\sigma_j(z_j^+z_j^{+\top}-z_j^-z_j^{-\top})$ plus the residual, with $z_j^\pm=(u_j,\pm w_j)/\sqrt2$. The modes $z_j^\pm$ belong to complex conjugate matrices, which have equal spectra, so they share one cap $c_j$. Hence $\|D\|\le\frac12\mathrm{LP}(\sigma,c,\tau)+C_0\|R\|_F$, using $\frac12\sqrt2\le1$ for the residual.

## 4. Commutators

**Lemma 6 (form of a tail).** On $\mathcal H_\eta$, $B=\mathrm{const}+E(T)+\frac12\sum_{st}W_{st}E(X_s)E(X_t)$ with $T$ traceless symmetric and $W$ symmetric over an orthonormal basis $X_s$ of traceless real symmetric matrices.
*Proof.* Put $y_j=n_j-\nu=E(u_ju_j^\top-I/N)$, valid on $\mathcal H_\eta$. Then $H_m=\mathrm{const}+(\alpha+\nu\beta\mathbf 1)^\top y+\frac12y^\top\beta y$. Expand each $u_ju_j^\top-I/N$ in the basis and sum over $m$. $\square$

**Lemma 7 (derivation rule).** For real symmetric $G$ and $B$ as above, $[E(G),B]=\frac12\sum_{sc}C_{sc}\{E(X_s),E(Y_c)\}+E([G,T])$, where $\sum_cC_{sc}Y_c=[G,\sum_tW_{st}X_t]$. For real symmetric $L$ and $D=\frac12\sum C_{sc}\{E(X_s),E(Y_c)\}+E(t)$ with $t$ antisymmetric,
$$[E(L),D]=\tfrac12\sum_{sc}C_{sc}\big(\{E([L,X_s]),E(Y_c)\}+\{E(X_s),E([L,Y_c])\}\big)+E([L,t]).$$
The first part is a form on products of two antisymmetric elements, the second on products of two symmetric elements.
*Proof.* $[E(A),E(B)]=E([A,B])$ and the product rule. The commutator of two symmetric matrices is antisymmetric and that of a symmetric and an antisymmetric matrix is symmetric. All commutators are traceless. $\square$

So $[E(L),D]$ is self-adjoint. In the basis $\{X_s,iY_c\}$ its matrix has two diagonal blocks and no coupling block, and Lemma 5 bounds its norm by one linear program over the modes of both blocks with one common total $\tau$, plus $\|E([L,t])\|$ from Lemma 2. Call the resulting bound $\mathcal N(L,D)\ge\|[E(L),D]\|$. Likewise write $d(G)\ge\|[E(G),B]\|$ for the bound from use (ii) plus $\|E([G,T])\|$.

**Lemma 8 (modes of a fragment).** Let $g_i,\mu_i$ be approximate eigenpairs of the projected $\beta$ in the fragment basis, let $c_i$ be the centre and $h_i$ the half range of $g_i^\top y$ on occupation vectors, and $\Lambda=\alpha+\nu\beta\mathbf1+\sum_i\mu_ic_ig_i$. Then
$$H=\mathrm{const}+\Lambda^\top y+\sum_{i\le m}\tfrac{\mu_i}2\hat G_i^2+R,\qquad\hat G_i=g_i^\top y-c_i,\quad\|\hat G_i\|\le h_i,$$
where $R=\sum_{i>m}\frac{\mu_i}2\hat G_i^2$ plus the decomposition residual. A half range $h_R$ of $R$ follows by expanding the squares and using $\sum_i(g_i^\top y)^2\le(1+\delta)v$ with the individual caps, as in Lemma 5, plus Lemma 2 for the linear part.
*Proof.* $(g^\top y)^2=\hat G^2+2cg^\top y-c^2$. The bound on $\sum_i(g_i^\top y)^2$ is $\|\sum g_ig_i^\top\|\,|y|^2$ with $|y|^2\le v$ from the proof of Lemma 3. The residual form $\frac12y^\top Ey$ has absolute value at most $\frac12v\|E\|_F$. $\square$

The same argument with $m=0$ and the linear part $\alpha+\nu\beta\mathbf1$ gives a bound $h_H\ge h(H)$.

**Lemma 9 (single commutator).** With $G_i=U\mathrm{diag}(g_i)U^\top$, $G_\Lambda=U\mathrm{diag}(\Lambda)U^\top$ and any $h_B\ge h(B)$,
$$\|[H,B]\|\le b:=\min\Big(2h_Hh_B,\ \sum_{i\le m}|\mu_i|h_id(G_i)+d(G_\Lambda)+2h_Rh_B\Big).$$
*Proof.* $[\hat G^2,B]=\{\hat G,[\hat G,B]\}$ and $[\hat G_i,B]=[E(G_i),B]$. For the rest $\|[R,B]\|\le2h(R)h(B)$. $\square$

**Lemma 10 (direct double commutator with the tail).** Let $D=[E(G),B]$ and let $W=\sum_k\lambda_kq_kq_k^\top+R_W$ be as in Lemma 5, with $L_k$ the matrix of $q_k$, and $\hat c_k$, $\ell_k$ the centre and half range of $E(L_k)$. For every $K$,
$$\|[B,D]\|\le p(G):=\sum_{k\le K}|\lambda_k|\ell_k\,\mathcal N(L_k,D)+\mathcal N(\tau_K,D)+2h_{>K}\,d(G),\qquad\tau_K=T+\sum_{k\le K}\lambda_k\hat c_kL_k,$$
where $h_{>K}$ is the half range bound of Lemma 5 for the modes $k>K$ and the residual. Also $\|[B,D]\|\le2h_Bd(G)$.
*Proof.* Up to a constant, $B=E(\tau_K)+\sum_{k\le K}\frac{\lambda_k}2(E(L_k)-\hat c_k)^2+B_{>K}$. For each square, $[\hat L^2,D]=\{\hat L,[\hat L,D]\}$ and $[\hat L,D]=[E(L),D]$, so its norm is at most $2\ell_k\mathcal N(L_k,D)$. $\square$

This is the step that gains. The split bound charges $2h(\frac{\lambda}2\hat L^2)\|D\|$, up to $\frac{|\lambda|}2\ell^2\|D\|$, for one mode. The direct bound charges $|\lambda|\ell\|[L,D]\|$. The operator $D$ is a two-body operator, so $\|[L,D]\|$ is governed by differences of a few eigenvalues of $L$ and not by the many-electron norm $\ell$.

**Lemma 11 (leading term of a fragment).** Choose a leading part. If $m\ge1$ it is $H'=\frac{\mu_1}2\hat G_1^2$ with $G=G_1$. If $\beta=0$ it is $H'=\Lambda^\top y$ with $G=G_\Lambda$. Let $H''=H-H'$, let $\rho$ be the second argument of the minimum in Lemma 9 without the leading summand, so $\|[H'',B]\|\le\rho$, and let $b'$ be the leading summand. Then
$$\|[B,[B,H]]\|\le x'+2h_B\rho,\qquad\|[H,[H,B]]\|\le y'+2h(H')\rho+2h(H'')(b'+\rho),$$
with $x'=|\mu_1|(h_1p(G)+d(G)^2)$ and $y'=\mu_1^2h_1^2\mathcal N(G,D)$ in the first case, and $x'=p(G)$, $y'=\mathcal N(G,D)$ in the second. Here $D=[E(G),B]$. The half ranges are bounded by $h(\frac{\mu_i}2\hat G_i^2)\le|\mu_i|h_i^2/4$, by the half range of $\Lambda^\top y$, and by $h_R$, and add up over the parts.
*Proof.* For the first case, up to sign, $[B,[B,\hat G^2]]=\{\hat G,[B,[B,\hat G]]\}+2[B,\hat G]^2$, whose norm is at most $2h_1p(G)+2d(G)^2$. Also $[H',Z]=\frac{\mu_1}2\{\hat G,[\hat G,Z]\}$ applied twice gives $\frac{\mu_1^2}4\{\hat G,\{\hat G,[\hat G,[\hat G,B]]\}\}$, because $\hat G$ commutes with itself. Its norm is at most $\mu_1^2h_1^2\mathcal N(G,D)$. The second case is immediate. The remaining terms of $[H'+H'',[H'+H'',B]]$ and of $[B,[B,H'']]$ are bounded by $\|[O,Z]\|\le2h(O)\|Z\|$. $\square$

**Lemma 12 (half range of a tail).** $h(B_a)\le h_{B_a}$, the smaller of $h_{B_{a+1}}+h_{H_{a+1}}$ and the bound of Lemma 5, use (i), for $W$ plus the half range of $E(T)$. *Proof.* $h$ is subadditive. $\square$ The second option is evaluated for a chosen subset of $a$.

## 5. Definition of $A'$

$$A'=\sum_{a<M}\Big(\frac{x_a}{12}+\frac{y_a}{24}\Big),$$
where $x_a$ is the smaller of $2h_{B_a}b_a$ and the first bound of Lemma 11, and $y_a$ is the smaller of $2h_{H_a}b_a$ and the second one. Lemma 11 is used for the first $L_2$ fragments, the mode-resolved part of Lemma 9 for the first $L_1$, and $b_a=2h_{H_a}h_{B_a}$ for the others. Every choice of $L_1,L_2,K,m$ gives a valid bound. The theorem follows from Lemmas 1 and 6 to 12. The number of decompositions is $O(K+m)$ per fragment and each has size $O(N^2)$, which gives the stated cost. $\square$

## 6. Rounding

The program works in IEEE double precision and assumes the standard model for sums and matrix products (any summation order, no overflow or underflow). It does not trust the eigenvalue, singular value or linear solvers.

1. *Matrices.* Each matrix is stored as a floating-point array with a bound on the Frobenius distance to the exact matrix. Products and sums propagate it by $\|AB-\tilde A\tilde B\|\le\|\tilde A\|r_B+r_A\|\tilde B\|+r_Ar_B$ plus $\gamma\|\tilde A\|\|\tilde B\|$, with $\gamma=4(n+4)2^{-53}$, which is above the usual $n2^{-53}/(1-n2^{-53})$ and its complex version.
2. *Orbitals.* With $k=K/Q$, the exact $U$ solves $U(I+k)=S(I-k)$. As $k$ is skew, $\|(I+k)x\|\ge\|x\|$, so a computed $\tilde U$ satisfies $\|\tilde U-U\|_F\le\|\tilde U(I+k)-S(I-k)\|_F$. This residual is evaluated with its own rounding bound.
3. *Decompositions.* Lemma 5 is stated for any vectors $q_k$. The program computes $\|W-\sum\lambda_kq_kq_k^\top\|_F$ and the orthogonality defect $\delta$, adds rounding bounds and the radius of $W$, and uses them as $R$ and $\delta$. So a bad decomposition only makes the bound larger.
4. *Eigenvalues of $N\times N$ matrices.* From a computed $X\approx V\mathrm{diag}(e)V^*$, each eigenvalue error is at most $\|X-V\mathrm{diag}(e)V^*\|_F+\|V^*V-I\|_F\max|e|$ (Weyl and Ostrowski). An error $\epsilon$ in all eigenvalues changes the values in Lemma 2 by at most $2\eta\epsilon$, which is added.
5. *Scalars.* They are sums and products of nonnegative numbers with fewer than $10^6$ operations, so the relative rounding error is below $10^{-9}$. Each is multiplied by $1+10^{-9}$. The one difference of two such numbers ($\rho$ in Lemma 11) gets an extra $10^{-13}$ times the larger number. Differences inside Lemma 2 get an extra $10^{-14}\sum|x_j|$.

**Robustness.** This is an error analysis under the standard floating-point model, not interval arithmetic with directed rounding. The last printed digit of $A'$ depends on that model. As a test, all rounding allowances were multiplied by 16 and by 1024 (option `--pad`). The bounds became 435.72, 397.30 and 5336.13 for a factor 16, and 436.18, 397.74 and 5344.35 for a factor 1024 (files #14, #19, #20). The change is below 0.2 percent, while the margin to $A/2$ is a factor above 5. The logs are in `runs/`.

The largest tail radius in the runs was below $5\cdot10^{-9}$ in Frobenius norm.

## 7. Results on public files

$A$ is the lower endpoint printed in the public QArena report of the same file. It was not recomputed, because the verifier source needs an account. The report pages of all five files were opened again on 2026-12-22 and agree with the values used. The reports do not print a version label. The public version history of the board says that version 2 of 13 December 2026 is current and that it changed only the runner file `run_one.py`, which "cannot alter any verdict or score here". So acceptance does not depend on which of the two versions ran. $A'$ is rounded up and the factor $A/A'$ is rounded down.

| File | Cell | Fragments | Score $R$ | $A$ | $A'$ | $A/A'$ |
|---|---|---|---|---|---|---|
| #14 | Fe4S4, 36 orbitals | 316 | 5,985,276,570 | 9584.92 | 435.71 | 21.9 |
| #19 | Fe4S4, 36 orbitals | 226 | 3,298,228,880 | 5542.87 | 397.29 | 13.9 |
| #20 | FeMoco, 54 orbitals | 526 | 57,417,586,356 | 54836.62 | 5336.01 | 10.2 |
| #21 | P450, 58 orbitals | 631 | 89,800,537,716 | 70116.00 | 28815.17 | 2.4 |
| #22 | Ru XVIII, 56 orbitals | 576 | 36,016,726,720 | 15441.07 | 2538.59 | 6.0 |

The first three rows are checked by `verify.py`. The last two are supplementary. The same program checks them with the option `--supplement` once the two files are downloaded, and its output is in `runs/supplement.log`. File #21 has an odd electron number, so the closed-shell argument for a nonzero commutator below is not applied to it.

**Nonzero commutator.** Let $\Phi$ be a closed-shell determinant in the orbitals of the first fragment and $\Phi_i^x=E_{xi}\Phi/\sqrt2$. $\Phi$ and $\Phi_i^x$ are eigenvectors of $H_1$ with energies $e,e'$, so $|\langle\Phi|[H_1,B_1]|\Phi_i^x\rangle|=|e-e'|\,|\langle\Phi|B_1|\Phi_i^x\rangle|$. The last factor is $\sqrt2|F_{ix}|$ with $F_{ov}=T_{ov}+\sum_k\lambda_k[2\mathrm{tr}(L_{k,oo})L_{k,ov}+\frac12L_{k,ov}L_{k,vv}-\frac12L_{k,oo}L_{k,ov}]$ by the Slater rules (o occupied, v empty). The program finds an entry that gives $\|[H_1,B_1]\|\ge0.14$ for #14 and #19 and $\ge0.23$ for #20, after subtracting a margin of $10^{-5}(1+\text{value})$ for rounding, which is far above the radii of item 6.1. On small systems this value is compared with the exact norm.

**Steps at the stated budget.** With the reported upper residual $\epsilon$ and $\delta=0.0016$ at $t=1$, $r'=\lceil\sqrt{A'/(\delta-\epsilon)}\rceil$ steps suffice. For #19 this gives $r'=515$ and $515\cdot1{,}716{,}040=883{,}760{,}600$ rotations, below $10^9$. The count per step is recomputed from the file with the formula of the problem statement. This is a rigorous statement about the circuit, given the reported residual. It is not a v2 score, because v2 fixes its own coefficient $A$. The primary question of the problem is therefore not decided.

## 8. What is known and what is new

Known: Lemma 1, the half range step, the sector norm of one-body operators and commutator bounds for factorized Hamiltonians (arXiv:2107.07238 and arXiv:2210.10189), and the Ky Fan bound with $v$ and $C_0$ (problem statement). New, as far as the search found: the capped form in Lemma 5 applied to commutators of modes with whole tails, the direct double-commutator bound of Lemmas 10 and 11 for general ordered CSA/DF sums, and the certified values in Section 7.

The closest earlier result is arXiv:2107.07238. Its Section III gives a first-order bound for a general factorized Hamiltonian. Its Appendix C derives second-order bounds for a split into one one-body term and one factorized term, with the triangle inequality over all modes and pairs of modes. Its Appendix D applies these formulas to the three plane-wave dual decompositions of its main text. Here there are many ordered fragments. The commutator of a fragment mode with the whole tail is kept as one two-body operator, and its norm is bounded by one linear program, so the sum over tail modes inside that commutator costs no triangle inequality.
