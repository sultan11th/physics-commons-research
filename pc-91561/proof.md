# Exact simulation between complementary marginals does not force a positive trace-preserving map

Answer to the question: **No.** An explicit unit vector on $`\mathbb C^4\otimes\mathbb C^2\otimes\mathbb C^4`$ satisfies the hypothesis for every finite measurement on $`E`$, and no positive trace-preserving (PTP) map $`Q`$ satisfies $`(Q\otimes\mathrm{id}_B)(\rho_{AB})=\rho_{EB}`$.

## 1. The state

$`B=\mathbb C^2`$ with basis $`|0\rangle,|1\rangle`$. $`A=\mathbb C^4`$ has the orthonormal basis $`e_0=|00\rangle`$, $`e_1=\psi_+=(|01\rangle+|10\rangle)/\sqrt2`$, $`e_2=|11\rangle`$, $`e_3`$. The first three span $`\mathrm{Sym}^2(\mathbb C^2)`$, and $`e_3`$ is a flag. $`E=E_1\oplus E_2`$ with $`E_1=E_2=\mathbb C^2`$. For $`0\lt p\lt 1`$ let $`V=\sqrt p\,V_1+\sqrt{1-p}\,V_2: B\to A\otimes E`$ with

- $`V_1|0\rangle=\sqrt{2/3}\,e_0|1\rangle_{E_1}-\sqrt{1/3}\,e_1|0\rangle_{E_1}`$ and $`V_1|1\rangle=\sqrt{1/3}\,e_1|1\rangle_{E_1}-\sqrt{2/3}\,e_2|0\rangle_{E_1}`$,
- $`V_2|t\rangle=e_3|t\rangle_{E_2}`$,

```math
|\Psi_p\rangle=\tfrac1{\sqrt2}\sum_{t=0,1}V|t\rangle\otimes|t\rangle_B .
```

$`V_1`$ is, up to a local unitary, the isometry of the optimal $`1\to2`$ qubit cloner. $`V_1`$ and $`V_2`$ are isometries with orthogonal ranges, so $`V`$ is an isometry and $`\Psi_p`$ is a unit vector. With $`E`$ numbered $`0,1`$ (for $`E_1`$) and $`2,3`$ (for $`E_2`$), the case $`p=3/4`$ reads, in the order $`A,E,B`$,

```math
\Psi_{3/4}=\tfrac12|0,1,0\rangle-\tfrac1{\sqrt8}|1,0,0\rangle+\tfrac1{\sqrt8}|1,1,1\rangle-\tfrac12|2,0,1\rangle+\tfrac1{\sqrt8}|3,2,0\rangle+\tfrac1{\sqrt8}|3,3,1\rangle .
```

Notation. $`N_A(H)=\mathrm{Tr}_E VHV^\dagger`$ and $`N_E(H)=\mathrm{Tr}_A VHV^\dagger`$. A star denotes the trace adjoint. For a real unit vector $`n`$, $`\hat n=|n\rangle\langle n|=(I+n\cdot\sigma)/2`$ is the qubit state with Bloch vector $`n`$. $`J_k`$ is the restriction of $`(\sigma_k\otimes I+I\otimes\sigma_k)/2`$ to $`\mathrm{Sym}^2`$. So $`n\cdot J`$ has eigenvectors $`|nn\rangle`$, $`\psi_n`$, $`|{-n},{-n}\rangle`$ with eigenvalues $`1,0,-1`$. Operators on $`A`$ that are block diagonal are written $`X\oplus y`$ with $`X`$ on $`\mathrm{Sym}^2`$ and $`y`$ a number. $`F_1,F_2`$ denote the diagonal $`2\times2`$ blocks of an operator $`F`$ on $`E`$.

**Lemma 0 (translation to channels).** $`\rho_{AB}=\frac12\sum_{t,t'}N_A(|t\rangle\langle t'|)\otimes|t\rangle\langle t'|`$, and the same with $`E`$. Hence:

(a) $`\mathrm{Tr}_A[(M\otimes I)\rho_{AB}]=\frac12N_A^*(M)^T`$ and $`\mathrm{Tr}_E[(F\otimes I)\rho_{EB}]=\frac12N_E^*(F)^T`$. So $`(M_x)`$ simulates $`(F_x)`$ iff $`N_A^*(M_x)=N_E^*(F_x)`$ for all $`x`$.

(b) $`\mathrm{Tr}[(Q\otimes\mathrm{id})(\rho_{AB})\,(F\otimes H^T)]=\frac12\mathrm{Tr}[F\,Q(N_A(H))]`$ for every linear $`Q`$.

*Proof.* The formula for $`\rho_{AB}`$ is the definition of $`\Psi_p`$. For (a), the coefficient of $`|t\rangle\langle t'|`$ is $`\frac12\mathrm{Tr}[M N_A(|t\rangle\langle t'|)]=\frac12\langle t'|N_A^*(M)|t\rangle`$. For (b), $`\mathrm{Tr}[|t\rangle\langle t'|H^T]=\langle t|H|t'\rangle`$, and the sum over $`t,t'`$ gives $`N_A(H)`$. ∎

**Lemma 1 (adjoint maps).** For all $`X`$, $`y`$, unit $`n`$, $`w\in\mathbb C^2`$ and all $`F`$:

1. $`N_A^*(M)`$ depends only on the diagonal blocks $`X,y`$ of $`M`$, and equals $`p\,N_{1A}^*(X)+(1-p)\,y\,I`$, where $`N_{1A}^*(I)=I`$, $`N_{1A}^*(|ww\rangle\langle ww|)=\frac23\|w\|^2|w\rangle\langle w|`$ and $`N_{1A}^*(n\cdot J)=\frac23n\cdot\sigma`$.
2. $`N_E^*(F)=p\,N_{1E}^*(F_1)+(1-p)F_2`$, where $`N_{1E}^*\big(\frac12(tI+v\cdot\sigma)\big)=\frac12\big(tI-\frac13v\cdot\sigma\big)`$.
3. $`N_A(I)=\frac{2p}3I_{\mathrm{Sym}^2}\oplus2(1-p)`$ and $`N_A(n\cdot\sigma)=\frac{2p}3\,n\cdot J\oplus0`$. In particular $`N_A(\hat n)=\frac p3(I+n\cdot J)\oplus(1-p)`$.

*Proof.* The two branches have orthogonal supports on $`A`$ and on $`E`$. A cross term $`V_1^\dagger(M\otimes I_E)V_2`$ vanishes because $`E_1\perp E_2`$, and $`V_1^\dagger(I_A\otimes F)V_2`$ vanishes because $`\mathrm{Sym}^2\perp e_3`$. The $`V_2`$ parts are $`V_2^\dagger(y\otimes I)V_2=yI`$ and $`V_2^\dagger(I\otimes F)V_2=F_2`$.

For $`V_1`$: $`\langle\psi_+|ww\rangle=\sqrt2\,w_0w_1`$. So $`V_1^\dagger(|ww\rangle|0\rangle)=-\sqrt{2/3}\,w_1w`$ and $`V_1^\dagger(|ww\rangle|1\rangle)=\sqrt{2/3}\,w_0w`$. Summing the two projectors gives $`\frac23\|w\|^2|w\rangle\langle w|`$. Since $`n\cdot J=|nn\rangle\langle nn|-|{-n},{-n}\rangle\langle{-n},{-n}|`$, we get $`N_{1A}^*(n\cdot J)=\frac23(\hat n-\widehat{-n})=\frac23n\cdot\sigma`$.

For $`N_{1E}`$: direct reduction gives $`N_{1E}(|0\rangle\langle0|)=\mathrm{diag}(\frac13,\frac23)`$, $`N_{1E}(|1\rangle\langle1|)=\mathrm{diag}(\frac23,\frac13)`$ and $`N_{1E}(|0\rangle\langle1|)=-\frac13|0\rangle\langle1|`$. This is $`N_{1E}(I)=I`$ and $`N_{1E}(\sigma_k)=-\frac13\sigma_k`$, a self-adjoint map.

For 3: direct reduction gives $`N_{1A}(|0\rangle\langle0|)=\mathrm{diag}(\frac23,\frac13,0)`$, $`N_{1A}(|1\rangle\langle1|)=\mathrm{diag}(0,\frac13,\frac23)`$ and $`N_{1A}(|0\rangle\langle1|)=\frac{\sqrt2}3(|e_0\rangle\langle e_1|+|e_1\rangle\langle e_2|)=\frac13(J_x+iJ_y)`$. So $`N_{1A}(I)=\frac23I`$ and $`N_{1A}(\sigma_k)=\frac23J_k`$. The flag entry is $`(1-p)\mathrm{Tr}H`$, and there are no entries between $`\mathrm{Sym}^2`$ and $`e_3`$ because $`E_1\perp E_2`$. ∎

Throughout, $`\kappa=\dfrac{3(1-p)}{2p}`$, that is $`\frac23p\kappa=1-p`$. Then $`\kappa\le\frac12`$ iff $`p\ge\frac34`$.

## 2. Every measurement on E is simulated when p >= 3/4

**Theorem 1.** Let $`\frac34\le p\lt 1`$. For every finite measurement $`(F_x)`$ on $`E`$ there is a measurement $`(M_x)`$ on $`A`$ with $`\mathrm{Tr}_E[(F_x\otimes I)\rho_{EB}]=\mathrm{Tr}_A[(M_x\otimes I)\rho_{AB}]`$ for each $`x`$.

*Proof.* Let $`F_{1,x},F_{2,x}`$ be the diagonal blocks of $`F_x`$. They are positive, with $`\sum_xF_{1,x}=\sum_xF_{2,x}=I`$. Write $`F_{1,x}=\frac12(t_xI+v_x\cdot\sigma)`$ with $`t_x\ge0`$, $`|v_x|\le t_x`$. Then $`\sum_xt_x=2`$ and $`\sum_xv_x=0`$. Choose a decomposition $`F_{2,x}=\sum_jl_{xj}|u_{xj}\rangle\langle u_{xj}|`$ with unit vectors $`u_{xj}`$ and $`l_{xj}\gt 0`$ (an empty sum if $`F_{2,x}=0`$). Put

```math
S_x=\sum_jl_{xj}|u_{xj}u_{xj}\rangle\langle u_{xj}u_{xj}|,\qquad S=\sum_xS_x .
```

*Two facts about $`S`$.* First, $`|uu\rangle\langle uu|\le|u\rangle\langle u|\otimes I`$ on $`\mathbb C^2\otimes\mathbb C^2`$, so $`S\le\sum_xF_{2,x}\otimes I=I`$. Hence $`0\le S\le I`$ on $`\mathrm{Sym}^2`$. Second, Lemma 1 gives $`N_{1A}^*(S_x)=\frac23F_{2,x}`$ and $`N_{1A}^*(S)=\frac23I`$.

*The simulator.* Let $`M_x=X_x\oplus y_x`$ with

```math
X_x=\kappa S_x+\tfrac{t_x}2(I-\kappa S)-\tfrac14v_x\cdot J,\qquad y_x=\tfrac{t_x}2 .
```

*Normalisation.* $`\sum_xX_x=\kappa S+(I-\kappa S)-0=I`$ and $`\sum_xy_x=1`$.

*Positivity.* The eigenvalues of $`v_x\cdot J`$ are $`0,\pm|v_x|`$, so $`\frac{t_x}2I-\frac14v_x\cdot J\ge\frac{t_x}4I`$. Since $`\kappa\le\frac12`$ and $`S\le I`$, $`\frac{t_x}2\kappa S\le\frac{t_x}4I`$. So $`X_x\ge\kappa S_x\ge0`$. Also $`y_x\ge0`$. If $`t_x=0`$ then $`v_x=0`$ and $`X_x=\kappa S_x`$, which is covered.

*Matching.* By Lemma 1,

```math
N_A^*(M_x)=\tfrac23p\kappa F_{2,x}+p\tfrac{t_x}2I-\tfrac{t_x}2\cdot\tfrac23p\kappa I-\tfrac p6v_x\cdot\sigma+(1-p)\tfrac{t_x}2I .
```

Because $`\frac23p\kappa=1-p`$, the third and the fifth term cancel. What remains is $`(1-p)F_{2,x}+\frac p2(t_xI-\frac13v_x\cdot\sigma)=N_E^*(F_x)`$. Lemma 0(a) finishes the proof. ∎

The operator $`S_x`$ depends on $`F_{2,x}`$ in a nonlinear way ($`|u\rangle\langle u|\mapsto|uu\rangle\langle uu|`$). This is the reason why no common positive map arises.

**Theorem 2 (the bound on $`p`$ is sharp in this family).** Let $`0\lt p\lt \frac34`$. Then the four-outcome measurement

```math
F_1=0\oplus|0\rangle\langle0|,\quad F_2=0\oplus|1\rangle\langle1|,\quad F_3=|0\rangle\langle0|\oplus0,\quad F_4=|1\rangle\langle1|\oplus0
```

on $`E_1\oplus E_2`$ is not simulated by any measurement on $`A`$.

*Proof.* Suppose $`(M_x)`$ simulates it. Write $`m_i^{(x)}=\langle e_i|M_x|e_i\rangle\ge0`$. By Lemma 1(3), for every $`M`$,

```math
\langle0|N_A^*(M)|0\rangle=\tfrac p3(2m_0+m_1)+(1-p)m_3,\qquad\langle1|N_A^*(M)|1\rangle=\tfrac p3(m_1+2m_2)+(1-p)m_3 .
```

For $`x=1`$ the values must be $`1-p`$ and $`0`$. The second forces $`m_1=m_2=m_3=0`$, and then the first gives $`m_0^{(1)}=\kappa`$. In the same way $`m_2^{(2)}=\kappa`$. For $`x=3`$ the two values are those of $`pN_{1E}^*(|0\rangle\langle0|)`$, namely $`\frac p3`$ and $`\frac{2p}3`$. Their difference gives $`\frac{2p}3(m_2^{(3)}-m_0^{(3)})=\frac p3`$, so $`m_2^{(3)}\ge\frac12`$. Since $`\sum_xM_x=I`$, $`\kappa+\frac12\le m_2^{(2)}+m_2^{(3)}\le1`$. So $`\kappa\le\frac12`$, that is $`p\ge\frac34`$, a contradiction. ∎

## 3. No positive trace-preserving map exists

Let $`P`$ be the projector onto $`E_2\otimes B`$ and $`\Phi`$ the projector onto $`\frac1{\sqrt2}\sum_t|t\rangle_{E_2}|t\rangle_B`$. Let $`\mathcal N=\{\pm x,\pm y,\pm z\}`$ and, for $`n\in\mathcal N`$,

```math
\tau_n=p\,|{-n},{-n}\rangle\langle{-n},{-n}|\oplus(1-p)\quad\text{on }A,
```

which is a state.

**Lemma 2.** For every complex-linear $`Q:\mathcal L(A)\to\mathcal L(E)`$, with $`\omega=(Q\otimes\mathrm{id}_B)(\rho_{AB})`$,

```math
\tfrac34\mathrm{Tr}[\omega P]-\langle\Phi\rangle_\omega=\frac16\sum_{n\in\mathcal N}\mathrm{Tr}\big[(0\oplus\hat n)\,Q(\tau_n)\big],\qquad\langle\Phi\rangle_\omega=\mathrm{Tr}[\omega\Phi].
```

*Proof.* On $`E_2\otimes B`$, $`\Phi=\frac14(I+\sum_k\sigma_k\otimes\sigma_k^T)`$. The average over $`\mathcal N`$ of $`n_k`$ is $`0`$ and that of $`n_kn_l`$ is $`\frac13\delta_{kl}`$. Therefore

```math
\frac16\sum_{n\in\mathcal N}\hat n\otimes\big(I-\tfrac32n\cdot\sigma\big)^T=\tfrac12I-\tfrac14\sum_k\sigma_k\otimes\sigma_k^T=\tfrac34I-\Phi .
```

By Lemma 0(b) the left side of the claim is $`\frac16\sum_n\mathrm{Tr}[(0\oplus\hat n)Q(\frac12N_A(I-\frac32n\cdot\sigma))]`$. By Lemma 1(3), $`\frac12N_A(I-\frac32n\cdot\sigma)=p(\frac13I-\frac12n\cdot J)\oplus(1-p)`$. The difference to $`\tau_n`$ is $`pR_n\oplus0`$ with

```math
R_n=|{-n},{-n}\rangle\langle{-n},{-n}|-\tfrac13I+\tfrac12n\cdot J=\tfrac12(n\cdot J)^2-\tfrac13I ,
```

as one sees on the eigenvectors of $`n\cdot J`$ (both sides have eigenvalues $`\frac16,-\frac13,\frac16`$). So $`R_n=R_{-n}`$, and in $`\sum_n\hat n\otimes R_n`$ the terms odd in $`n`$ cancel. It remains $`\frac12I\otimes\sum_nR_n`$, and $`\frac16\sum_nR_n=\frac16(J_x^2+J_y^2+J_z^2)-\frac13I=0`$, because $`J^2=2I`$ on spin 1. Hence replacing $`\frac12N_A(I-\frac32n\cdot\sigma)`$ by $`\tau_n`$ does not change the sum. ∎

**Theorem 3.** Let $`0\lt p\lt 1`$. Every positive linear map $`Q:\mathcal L(A)\to\mathcal L(E)`$ satisfies

```math
\langle\Phi\rangle_\omega\le\tfrac34\mathrm{Tr}[\omega P],\qquad\omega=(Q\otimes\mathrm{id}_B)(\rho_{AB}),
```

while $`\langle\Phi\rangle_{\rho_{EB}}=\mathrm{Tr}[\rho_{EB}P]=1-p\gt 0`$. So no positive map, trace-preserving or not, sends $`\rho_{AB}`$ to $`\rho_{EB}`$. If $`Q`$ is also trace preserving, then

```math
\tfrac12\|(Q\otimes\mathrm{id}_B)(\rho_{AB})-\rho_{EB}\|_1\ge\tfrac{1-p}4 .
```

*Proof.* If $`Q`$ is positive, every term on the right of Lemma 2 is nonnegative. The restriction of $`\rho_{EB}`$ to $`E_2\otimes B`$ is $`(1-p)\Phi`$, because the flag $`e_3`$ carries exactly $`\sqrt{1-p}`$ times the unit vector that defines $`\Phi`$. This gives the first two statements.

For the last one let $`T=\Phi-\frac34P+\frac34I`$ on $`E\otimes B`$. Its eigenvalues are $`1`$ (once), $`0`$ (three times) and $`\frac34`$ (four times), so $`0\le T\le I`$. The operator $`\delta=\rho_{EB}-\omega`$ is Hermitian with trace zero, so $`\frac12\|\delta\|_1\ge\mathrm{Tr}[\delta T]=\mathrm{Tr}[\delta(\Phi-\frac34P)]\ge\frac{1-p}4-0`$. ∎

*A second short argument for the exclusion.* If $`Q`$ is positive with $`Q\circ N_A=N_E`$, let $`X_n\oplus y_n`$ be the diagonal blocks of $`Q^*(0\oplus\hat n)`$. Then $`pN_{1A}^*(X_n)+(1-p)y_nI=(1-p)\hat n`$. The expectation in $`|{-n}\rangle`$ gives $`y_n=0`$ and, by Lemma 1(3), $`X_n\perp|{-n},{-n}\rangle,\psi_n`$. So $`X_n=\kappa|nn\rangle\langle nn|`$. By linearity $`X_n+X_{-n}`$ does not depend on $`n`$. For $`n=z`$ its expectation in $`\psi_+`$ is $`0`$, for $`n=x`$ it is $`\kappa\gt 0`$, since $`\psi_+=(|{+}{+}\rangle-|{-}{-}\rangle)/\sqrt2`$. This is a contradiction.

## 4. The distance is exact

**Theorem 4.** For $`\frac23\le p\lt 1`$,

```math
\min_{Q\ \mathrm{PTP}}\tfrac12\|(Q\otimes\mathrm{id}_B)(\rho_{AB})-\rho_{EB}\|_1=\tfrac{1-p}4 .
```

*Proof.* The lower bound is Theorem 3. For the upper bound let $`a=\frac{1-p}{2p}`$, so $`0\lt a\le\frac14`$ exactly when $`\frac23\le p\lt 1`$. For $`F`$ on $`E`$ with blocks $`F_i=\frac12(t_iI+v_i\cdot\sigma)`$ define

```math
Q_0^*(F)=\Big[a(t_2I+v_2\cdot J)+(\tfrac12-a)t_1I-\tfrac14v_1\cdot J\Big]\oplus\tfrac{t_1}2 .
```

It is linear and $`Q_0^*(I)=I`$ (there $`t_1=t_2=2`$, $`v_1=v_2=0`$). If $`F\ge0`$, then $`|v_i|\le t_i`$. So the bracket is at least $`a(t_2-|v_2|)+(\frac12-a)t_1-\frac14|v_1|\ge(\frac14-a)t_1\ge0`$. So $`Q_0^*`$ is positive and unital, and its trace adjoint $`Q_0`$ is PTP. By Lemma 1,

```math
N_A^*(Q_0^*(F))=pa\big(t_2I+\tfrac23v_2\cdot\sigma\big)+p(\tfrac12-a)t_1I-\tfrac p6v_1\cdot\sigma+\tfrac{1-p}2t_1I=\tfrac{1-p}2\big(t_2I+\tfrac23v_2\cdot\sigma\big)+pN_{1E}^*(F_1),
```

where $`pa=\frac{1-p}2`$ was used. So $`(Q_0\otimes\mathrm{id})(\rho_{AB})`$ agrees with $`\rho_{EB}`$ on $`E_1\otimes B`$ and has no entries between $`E_1`$ and $`E_2`$. On $`E_2\otimes B`$ it equals $`(1-p)`$ times $`\frac14(I+\frac23\sum_k\sigma_k\otimes\sigma_k^T)=\frac34\Phi+\frac1{12}(P-\Phi)`$. The difference to $`\rho_{EB}`$ is $`(1-p)[\frac1{12}(P-\Phi)-\frac14\Phi]`$, whose positive and negative parts both have trace $`\frac{1-p}4`$. ∎

## 5. Conclusion

For $`\frac34\le p\lt 1`$ the pure state $`\Psi_p`$ satisfies the hypothesis of the question (Theorem 1), and no PTP map exists (Theorem 3). The answer is **no**. In this family simulation holds exactly for $`p\ge\frac34`$. At $`p=\frac34`$ every PTP map misses $`\rho_{EB}`$ by trace distance at least $`\frac1{16}`$, and $`\frac1{16}`$ is attained.

At the excluded end $`p=1`$ the flag branch disappears, $`a=0`$, and $`Q_0`$ is an exact PTP conversion. So the bound $`\frac{1-p}4`$ tends to zero as it must.

What is not claimed: that the dimensions $`4,2,4`$ are minimal, the exact distance for $`p\lt \frac23`$, or anything about states outside this family.

*Relation to a public partial result.* Public issue #15885 (posted 2026-12-31, partial result) proves that simulation gives a completely positive conversion for a special class of states. In equation (1) of its solution file the isometry has the form

```math
W|0\rangle=\sum_{i=1,2}\sqrt{p_i}\,|a_i\rangle|e_i\rangle,\qquad Wx=\sum_{i=1,2}(L_ix\otimes e_i+a_i\otimes R_ix),
```

with orthonormal $`a_1,a_2`$ on $`A`$, orthonormal $`e_1,e_2`$ on $`E`$ and $`p_i\gt 0`$. The states $`\Psi_p`$ with $`0\lt p\lt 1`$ are not in this class. The range of $`W`$ contains the vector $`W|0\rangle`$, which has Schmidt rank 2 between $`A`$ and $`E`$. The range of $`V`$ contains no unit vector of Schmidt rank 2: by Lemma 1(3), $`N_A(\hat n)`$ has the eigenvalues $`\frac{2p}3,\frac p3,0,1-p`$ for every $`n`$, so $`V|n\rangle`$ has Schmidt rank 3. The range of the isometry is the support of $`\rho_{AE}`$, and the Schmidt rank does not depend on the choice of local bases or of the purification on $`B`$. So the two results do not conflict. Nothing from that issue is used here.
