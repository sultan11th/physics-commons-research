# One repeated pulse pair is optimal for every period

## 1. Statement

Let $`0\lt \eta\lt 1`$, $`v\gt 0`$, $`s=\sqrt{1-\eta^2}`$ and

```math
A=\begin{pmatrix}\eta+iv&s\\ s&-\eta-iv\end{pmatrix},\qquad E(t)=e^{tA},\qquad z=\sqrt{1-v^2+2i\eta v},\qquad \alpha=\operatorname{Re}z ,
```

with the principal root. Let $`\alpha\lt p,q\lt 1`$. For a period with dwell times $`(a_j,b_j)_{j=1}^N`$, all positive, put $`X=\sum a_j`$, $`Y=\sum b_j`$, $`U=E(b_N)^*E(a_N)\cdots E(b_1)^*E(a_1)`$ and

```math
G_N=\frac{\log\rho(U)-pX-qY}{N},\qquad G_1^{\max}=\max_{a,b\gt 0}\{\log\rho(E(b)^*E(a))-pa-qb\}.
```

**Theorem.** For all these parameters, all $`N\ge1`$ and all positive dwell times, $`G_N\le G_1^{\max}`$.

**Addition (equality).** If a period has $`G_N=G_1^{\max}`$, then each of its dwell times can be cut at an interior point such that the following holds. For each pulse, twice the piece just before it and twice the piece just after it are the two dwell times of a maximizing pair. In particular, if the maximizing pair is unique, then the period is a repetition of that pair.

The proof uses no numerical input. It has five steps. Step 1 builds an infinite chain that is optimal among all sequences. Step 2 compares this chain with its own mirror images. Step 3 fixes a sign at every pulse by second-order optimality. Step 4 finds a symmetric point inside every dwell. Step 5 cuts the chain at these points into halves of real pairs.

## 2. Conventions and elementary facts

Write $`\bar E(t)=e^{t\bar A}`$. Since $`A^T=A`$ we have $`E(t)^*=\bar E(t)`$, and $`E(t)`$ and $`\bar E(t)`$ are complex **symmetric** matrices. Hence the transpose of a product of such factors is the product in reversed order. All transposes below are without complex conjugation. Columns are denoted $`x,y`$ and rows $`u,\omega`$.

Let $`\sigma_x,\sigma_y,\sigma_z`$ be the Pauli matrices and $`k_0=2vs\gt 0`$. Direct multiplication gives

```math
A^2=z^2I,\quad \bar A^2=\bar z^2I,\quad A\bar A=(1+v^2)I-k_0\sigma_y,\quad \bar AA=(1+v^2)I+k_0\sigma_y. \tag{2.1}
```

**Growth.** From $`E(t)=\cosh(zt)I+\frac{\sinh(zt)}{z}A`$ there is a constant $`C_0`$ with $`\|E(t)\|=\|\bar E(t)\|\le C_0e^{\alpha t}`$ for $`t\ge0`$. Here $`z\ne0`$ because $`\operatorname{Im}z^2=2\eta v\gt 0`$. Also $`\det E(t)=\det\bar E(t)=1`$.

**The maximum over pairs exists and is positive.** Put $`J(a,b)=\log\rho(\bar E(b)E(a))-pa-qb`$ on $`a,b\ge0`$. It is continuous. It is at most $`2\log C_0-(p-\alpha)a-(q-\alpha)b`$, which tends to $`-\infty`$. On the axes $`J(a,0)=(\alpha-p)a\le0`$ and $`J(0,b)=(\alpha-q)b\le0`$. For equal small times $`\rho(E(t)^*E(t))=\|E(t)\|^2`$. The Hermitian part 
```math
\begin{pmatrix}\eta&s\\s&-\eta\end{pmatrix}
```
 of $`A`$ has largest eigenvalue $`1`$, so $`\log\|E(t)\|=t+O(t^2)`$ and $`J(t,t)=(2-p-q)t+O(t^2)\gt 0`$ for small $`t\gt 0`$. Hence $`G_1^{\max}`$ is attained at positive times and $`G_1^{\max}\gt 0`$.

**Supremum over all periods.** Let $`G`$ be the supremum of $`G_N`$ over all $`N`$ and all positive dwell times. The growth bound gives $`G\le2\log C_0\lt \infty`$. Also $`G\ge G_1^{\max}\gt 0`$. We must show $`G\le G_1^{\max}`$.

**Normalized factors.** For $`t\ge0`$ define

```math
T_+(t)=e^{-pt-G/2}E(t),\qquad T_-(t)=e^{-qt-G/2}\bar E(t).
```

Call $`+`$ and $`-`$ the two *types*. Write $`E_+=E`$, $`E_-=\bar E`$, $`p_+=p`$, $`p_-=q`$. A product of such factors is *alternating* if neighbouring factors have opposite types, and *cyclically alternating* if in addition its first and last factors have opposite types. Products act from right to left, so the *first* factor is the rightmost one. We use three facts.

* (F1) If $`Z`$ is cyclically alternating, then $`\rho(Z)\le1`$. For positive dwell times this is the definition of $`G`$, since a cyclic permutation does not change $`\rho`$. For zero dwell times it follows by continuity of $`\rho`$.
* (F2) Merging: $`T_\tau(t)T_\tau(t')=e^{-G/2}T_\tau(t+t')`$.
* (F3) $`\det T_\tau(t)=e^{-2p_\tau t-G}\le e^{-G}\lt 1`$.

## 3. Step 1: an optimal infinite chain

**Lemma 1.** The set $`\mathcal S`$ of all products of one or more matrices $`F(a,b)=T_-(b)T_+(a)`$, $`a,b\ge0`$, is bounded.

*Proof.* The linear span $`\mathcal L`$ of $`\mathcal S`$ is closed under multiplication. It contains $`F(0,0)=e^{-G}I`$, all $`F(a,0)`$ and all $`F(0,b)`$, hence all $`E(a)`$ and $`\bar E(b)`$. A finite dimensional space is closed, so it contains the derivatives $`A`$ and $`\bar A`$ at $`0`$, and therefore also $`A\bar A`$. By (2.1) it contains $`I`$, $`\sigma_y`$, $`A`$, $`\bar A`$. Here $`A+\bar A=2(s\sigma_x+\eta\sigma_z)`$ and $`A-\bar A=2iv\sigma_z`$, so $`\mathcal L=M_2(\mathbb C)`$. Choose $`W_1,\dots,W_4\in\mathcal S`$ that form a basis of $`M_2(\mathbb C)`$. For $`W\in\mathcal S`$ we have $`WW_i\in\mathcal S`$, so (F1) gives $`|\operatorname{tr}(WW_i)|\le2`$. The form $`(W,W')\mapsto\operatorname{tr}(WW')`$ is nondegenerate, so these four bounds bound $`W`$. ∎

Define $`\Phi(x)=\sup\{|Wx|:W\in\mathcal S\cup\{I\}\}`$. By Lemma 1 this is a norm on $`\mathbb C^2`$, and $`\Phi(Fx)\le\Phi(x)`$ for every $`F=F(a,b)`$. Write $`\Phi(M)`$ also for the operator norm and $`\Phi^*`$ for the dual norm on rows. The set $`\mathcal F=\{F(a,b):a,b\ge0\}\cup\{0\}`$ is compact, since $`F(a,b)\to0`$ as $`a+b\to\infty`$ by the growth bound and $`p,q\gt \alpha`$.

**Lemma 2.** For every $`n\ge1`$ there are $`F_1,\dots,F_n\in\mathcal F`$ with $`\Phi(F_n\cdots F_1)=1`$.

*Proof.* The maximum $`\vartheta`$ of $`\Phi(F_n\cdots F_1)`$ over $`\mathcal F^n`$ exists and is at most $`1`$. Suppose $`\vartheta\lt 1`$. Let $`U'`$ be a product of $`N`$ factors $`F(a_j,b_j)`$ with positive times. Then $`U'^{\,nk}`$ is a product of $`kN`$ blocks of length $`n`$, so $`\Phi(U'^{\,nk})\le\vartheta^{kN}`$ and $`\rho(U')^n\le\vartheta^N`$. Since $`\log\rho(U')=N(G_N-G)`$, this says $`G_N\le G+\frac1n\log\vartheta`$ for every period. This contradicts the definition of $`G`$. ∎

**Lemma 3 (chain).** There are dwell times $`d_i\ge0`$, types $`\tau_i`$ with $`\tau_i=+`$ for even $`i`$ and $`\tau_i=-`$ for odd $`i`$, columns $`x_i`$ and rows $`u_i`$ ($`i\in\mathbb Z`$) such that, with $`A_i=T_{\tau_i}(d_i)`$,

```math
x_{i+1}=A_ix_i,\qquad u_{i+1}A_i=u_i,\qquad u_ix_i=1, \tag{3.1}
```

all $`|x_i|`$ and $`|u_i|`$ are bounded by one constant, and there are integers $`n_k\to+\infty`$ such that $`d_{i+2n_k}\to d_i`$, $`x_{i+2n_k}\to x_i`$, $`u_{i+2n_k}\to u_i`$ for every $`i`$.

*Proof.* Take Lemma 2 with length $`2n`$ and a vector $`x`$ with $`\Phi(x)=1=\Phi(F_{2n}\cdots F_1x)`$. Since no factor increases $`\Phi`$, all partial products applied to $`x`$ have $`\Phi=1`$. So no factor is $`0`$, and each factor satisfies $`\Phi(F)=1`$. By the growth bound its two dwell times then lie in a fixed interval $`[0,L]`$. Index the factors by $`-n,\dots,n-1`$ and let $`n\to\infty`$ along a diagonal subsequence. This gives a two-sided sequence $`F_i=F(a_i,b_i)`$ with $`a_i,b_i\in[0,L]`$, and vectors $`\xi_i`$ with $`\Phi(\xi_i)=1`$ and $`\xi_{i+1}=F_i\xi_i`$.

For $`n\ge1`$ choose a row $`f`$ with $`\Phi^*(f)=1`$ and $`f\xi_n=1`$. For $`i\le n`$ put $`\upsilon_i^{(n)}=fF_{n-1}\cdots F_i`$. Then $`\upsilon_i^{(n)}\xi_i=1`$, $`\upsilon^{(n)}_{i+1}F_i=\upsilon^{(n)}_i`$ and $`\Phi^*(\upsilon_i^{(n)})\le1`$. A diagonal subsequence in $`n`$ gives rows $`\upsilon_i`$, $`i\in\mathbb Z`$, with $`\upsilon_{i+1}F_i=\upsilon_i`$, $`\upsilon_i\xi_i=1`$, $`\Phi^*(\upsilon_i)\le1`$.

Let $`\Omega`$ be the set of all two-sided sequences $`(a_i,b_i,\xi_i,\upsilon_i)_{i\in\mathbb Z}`$ with $`a_i,b_i\in[0,L]`$, $`\Phi(\xi_i)=1`$, $`\Phi^*(\upsilon_i)\le1`$, $`\upsilon_i\xi_i=1`$, $`\xi_{i+1}=F(a_i,b_i)\xi_i`$ and $`\upsilon_{i+1}F(a_i,b_i)=\upsilon_i`$. In the product topology $`\Omega`$ is compact and metrizable, it is not empty, and the shift is a homeomorphism of $`\Omega`$. By Birkhoff's recurrence theorem some point of $`\Omega`$ is the limit of its own shifts by integers $`n_k\to+\infty`$. For this point put $`d_{2i}=a_i`$, $`d_{2i+1}=b_i`$, $`x_{2i}=\xi_i`$, $`x_{2i+1}=T_+(a_i)\xi_i`$, $`u_{2i}=\upsilon_i`$, $`u_{2i+1}=\upsilon_{i+1}T_-(b_i)`$. All relations follow, for example $`u_{2i+1}T_+(a_i)=\upsilon_{i+1}F(a_i,b_i)=\upsilon_i`$ and $`u_{2i+1}x_{2i+1}=\upsilon_i\xi_i=1`$. ∎

Fix this chain. It represents a sequence of pulses, and pulse $`i`$ separates the dwell $`i-1`$ from the dwell $`i`$.

**Lemma 4 (projections).** For all $`i,j\in\mathbb Z`$ the rank one matrix $`x_iu_j`$ is a limit of alternating products whose first factor has type $`\tau_j`$ and whose last factor has type $`\tau_{i-1}`$.

*Proof.* Let $`R_k=A_{i-1+2n_k}A_{i-2+2n_k}\cdots A_j`$ for large $`k`$. Its first and last types are as stated. The $`R_k`$ are bounded, because up to at most one factor at each end they belong to $`\mathcal S`$, and the factors $`T_\pm(t)`$ are bounded. Let $`R`$ be a limit point. By (3.1) $`R_kx_j=x_{i+2n_k}\to x_i`$, so $`Rx_j=x_i`$. Also $`u_{i+2n_k}R_k=u_j`$, so $`u_iR=u_j`$. By (F3) $`\det R_k\to0`$, so $`\det R=0`$. Since $`x_i\neq0`$ is in the range of $`R`$, we have $`R=x_i\ell`$ with a row $`\ell`$, and $`u_j=u_iR=(u_ix_i)\ell=\ell`$. ∎

The principle used below is this. Insert such limits into a cyclically alternating product. By (F1) and continuity the spectral radius of the result is at most $`1`$. Each pair of equal neighbouring types (cyclically) is merged by (F2) and improves the bound by the factor $`e^{-G/2}`$.

**Lemma 5.** $`d_i\gt 0`$ for every $`i`$.

*Proof.* Suppose $`d_i=0`$ and let $`\tau'`$ be the type of the neighbours. Then $`A_{i+1}A_iA_{i-1}=e^{-G/2}T_{\tau'}(d_{i+1})T_{\tau'}(d_{i-1})=e^{-G}T_{\tau'}(d_{i+1}+d_{i-1})`$. By Lemma 4 the matrix $`x_{i-1}u_{i+2}`$ is a limit of alternating products with first type $`\tau_{i+2}=\tau_i`$ and last type $`\tau_{i-2}=\tau_i`$. So $`T_{\tau'}(d_{i+1}+d_{i-1})\,x_{i-1}u_{i+2}`$ is a limit of cyclically alternating products, and its trace has modulus at most $`1`$. But the trace equals $`e^{G}u_{i+2}A_{i+1}A_iA_{i-1}x_{i-1}=e^Gu_{i+2}x_{i+2}=e^G\gt 1`$. ∎

## 4. Step 2: comparison with mirror images

On dwell $`i`$ of type $`\tau`$ put, for $`0\le t\le d_i`$,

```math
y(t)=E_\tau(t)x_i,\qquad \omega(t)=u_{i+1}E_\tau(d_i-t),\qquad Q(t)=\frac{y(t)\,\omega(t)}{\omega(t)y(t)} .
```

The number $`\omega(t)y(t)=u_{i+1}E_\tau(d_i)x_i`$ does not depend on $`t`$ and is not zero by (3.1). By (3.1) $`Q(0)=x_iu_i`$ and $`Q(d_i)=x_{i+1}u_{i+1}`$. So $`Q`$ is continuous along the whole chain. It is a projection of rank one and trace one, so

```math
Q=\tfrac12(I+n_x\sigma_x+n_y\sigma_y+n_z\sigma_z),\qquad n_x^2+n_y^2+n_z^2=1,\quad n_x,n_y,n_z\in\mathbb C .
```

Transposition changes the sign of $`n_y`$ only. Hence

```math
\frac{(y^Ty)(\omega\omega^T)}{(\omega y)^2}=\operatorname{tr}(Q^TQ)=\tfrac12(1+n_x^2-n_y^2+n_z^2)=1-n_y^2. \tag{4.1}
```

**Lemma 6.** (a) For every $`i`$, with $`\tau=\tau_i`$, and for all $`r,r'\ge0`$,

```math
\big|(x_i^TT_\tau(r)x_i)\,(u_{i+1}T_\tau(r')u_{i+1}^T)\big|\le1. \tag{4.2}
```

In particular $`|1-n_y(t)^2|\le1`$ for all $`t\in[0,d_i]`$. (b) At every pulse, $`|1-n_y^2|\le e^{-G}\lt 1`$.

*Proof.* (a) Let $`R=x_iu_{i+1}`$. By Lemma 4, $`R`$ is a limit of alternating products whose first and last types are both opposite to $`\tau`$. So is $`R^T`$, since transposition reverses the order. Therefore

```math
Z=T_\tau(r')\,R^T\,T_\tau(r)\,R
```

is a limit of cyclically alternating products, and $`|\operatorname{tr}Z|\le1`$, because $`Z`$ has rank one. The trace is $`(x_i^TT_\tau(r)x_i)(u_{i+1}T_\tau(r')u_{i+1}^T)`$, which proves (4.2).

Now take $`r=2t`$ and $`r'=2d_i-2t`$ with $`0\le t\le d_i`$. Since $`E_\tau(2t)=E_\tau(t)^TE_\tau(t)`$ and $`E_\tau(2d_i-2t)=E_\tau(d_i-t)E_\tau(d_i-t)^T`$, the product in (4.2) equals $`e^{-2p_\tau d_i-G}\,(y(t)^Ty(t))(\omega(t)\omega(t)^T)`$. On the other hand $`1=u_{i+1}A_ix_i=e^{-p_\tau d_i-G/2}\,\omega(t)y(t)`$. Dividing by the square of this and using (4.1) gives the second statement of (a).

(b) Let $`\Pi=x_iu_i`$. It is a limit of alternating products with first type $`\tau_i`$ and last type $`\tau_{i-1}`$. Then $`\Pi^T`$ has first type $`\tau_{i-1}`$ and last type $`\tau_i`$. In the cyclic product $`\Pi^T\Pi`$ equal types meet twice. Merging both gives cyclically alternating products times $`e^{-G}`$. So $`|\operatorname{tr}(\Pi^T\Pi)|\le e^{-G}`$, and by (4.1) the left side is $`|1-n_y^2|`$ at pulse $`i`$. ∎

## 5. Step 3: the sign at a pulse

**Lemma 7.** At a pulse from type $`-`$ to type $`+`$ we have $`\operatorname{Re}n_y\gt 0`$. At a pulse from type $`+`$ to type $`-`$ we have $`\operatorname{Re}n_y\lt 0`$.

*Proof.* Let $`Q=x_iu_i`$ be the projection at pulse $`i`$, and put

```math
c=\operatorname{tr}(QA),\quad c'=\operatorname{tr}(Q\bar A),\quad g=c^2-z^2,\quad g'=c'^2-\bar z^2,\quad W=1+v^2-cc'.
```

*Identity.* We claim

```math
W^2-k_0^2n_y^2=g\,g'. \tag{5.1}
```

Indeed $`c=sn_x+(\eta+iv)n_z`$ and $`c'=sn_x+(\eta-iv)n_z`$, so $`n_z=\frac{c-c'}{2iv}`$ and $`n_x=\frac{c+c'-2\eta n_z}{2s}`$. Insert these in $`n_y^2=1-n_x^2-n_z^2`$. With $`a_1=cc'`$ this gives

```math
k_0^2n_y^2=4v^2s^2-v^2(c+c'-2\eta n_z)^2+s^2(c-c')^2 .
```

Since $`2\eta vn_z=-i\eta(c-c')`$, the middle term is $`-\big(v(c+c')+i\eta(c-c')\big)^2`$. Expanding, the coefficient of $`c^2`$ is $`-(v+i\eta)^2+s^2=1-v^2-2i\eta v=\bar z^2`$, the coefficient of $`c'^2`$ is $`z^2`$, and the coefficient of $`a_1`$ is $`-2(v^2+\eta^2)-2s^2=-2(1+v^2)`$. So $`k_0^2n_y^2=4v^2s^2+\bar z^2c^2+z^2c'^2-2(1+v^2)a_1`$. On the other side $`W^2-gg'=(1+v^2)^2-|z|^4-2(1+v^2)a_1+\bar z^2c^2+z^2c'^2`$, and $`(1+v^2)^2-|z|^4=(1+v^2)^2-(1-v^2)^2-4\eta^2v^2=4v^2s^2`$. This proves (5.1).

*Second-order condition.* Let $`\tau=\tau_i`$ and $`\tau'=\tau_{i-1}`$. By Lemma 5 both dwell times at the pulse are positive. For real $`(h,h')`$ near $`0`$ put

```math
\varphi(h,h')=e^{-p_\tau h-p_{\tau'}h'}\,u_iE_\tau(h)E_{\tau'}(h')x_i .
```

By (3.1) $`\varphi(h,h')=\operatorname{tr}\big(T_\tau(d_i+h)\,T_{\tau'}(d_{i-1}+h')\,x_{i-1}u_{i+1}\big)`$. By Lemma 4, $`x_{i-1}u_{i+1}`$ is a limit of alternating products with first type $`\tau_{i+1}=\tau'`$ and last type $`\tau_{i-2}=\tau`$. So $`|\varphi|\le1`$, and $`\varphi(0,0)=1`$. The smooth function $`\log|\varphi|=\operatorname{Re}\log\varphi`$ has a local maximum at $`0`$. Its gradient vanishes, which gives

```math
\operatorname{Re}c=p,\qquad \operatorname{Re}c'=q. \tag{5.2}
```

Its Hessian is negative semidefinite. By $`A^2=z^2I`$ and $`\bar A^2=\bar z^2I`$ the diagonal entries are $`\operatorname{Re}(z^2-c^2)=-\operatorname{Re}g`$ and $`-\operatorname{Re}g'`$. By (2.1) and $`\operatorname{tr}(Q\sigma_y)=n_y`$ the mixed entry is $`\operatorname{Re}M`$ with

```math
M=\operatorname{tr}(QA\bar A)-cc'=W-k_0n_y\ \ (\tau=+),\qquad M=\operatorname{tr}(Q\bar AA)-cc'=W+k_0n_y\ \ (\tau=-).
```

Hence

```math
\operatorname{Re}g\ge0,\qquad \operatorname{Re}g'\ge0,\qquad (\operatorname{Re}M)^2\le\operatorname{Re}g\,\operatorname{Re}g'. \tag{5.3}
```

*Positivity of $`\operatorname{Re}W`$.* Write $`c=p+i\mu`$, $`c'=q+i\nu`$. Then $`\operatorname{Re}g=p^2-\mu^2-1+v^2\ge0`$, and $`p\lt 1`$ gives $`\mu^2\lt v^2`$. In the same way $`\nu^2\lt v^2`$. Note that $`p,q\gt \alpha\gt 0`$. Therefore

```math
w_1:=\operatorname{Re}W=1+v^2-pq+\mu\nu\gt 1+v^2-1-v^2=0. \tag{5.4}
```

*Conclusion.* By Lemma 6(b) $`|1-n_y^2|\lt 1`$, so $`\operatorname{Re}n_y^2\gt 0`$ and $`|\operatorname{Im}n_y|\lt |\operatorname{Re}n_y|`$. Suppose the sign of $`\operatorname{Re}n_y`$ is not the one in the Lemma. Put $`K=-k_0n_y`$ if $`\tau=+`$ and $`K=k_0n_y`$ if $`\tau=-`$. Then $`M=W+K`$, and $`K=\kappa_1+i\kappa_2`$ with $`\kappa_1\gt |\kappa_2|`$. Write $`W=w_1+iw_2`$. By (5.1) $`gg'=W^2-K^2`$. For complex numbers $`\operatorname{Re}g\operatorname{Re}g'=\frac12\operatorname{Re}(gg')+\frac12\operatorname{Re}(g\overline{g'})\le\frac12\big(\operatorname{Re}(gg')+|gg'|\big)`$. Hence

```math
\operatorname{Re}g\,\operatorname{Re}g'\le\tfrac12\big(w_1^2-w_2^2-\kappa_1^2+\kappa_2^2+|W|^2+|K|^2\big)=w_1^2+\kappa_2^2\lt (w_1+\kappa_1)^2=(\operatorname{Re}M)^2 .
```

The strict inequality uses $`w_1\gt 0`$ and $`\kappa_1\gt |\kappa_2|`$. This contradicts (5.3). ∎

## 6. Step 4: a symmetric point inside every dwell

**Lemma 8.** For every $`i`$ there is $`t_i\in(0,d_i)`$ with $`n_y(t_i)=0`$ on dwell $`i`$.

*Proof.* By Lemma 7 the continuous function $`\operatorname{Re}n_y(t)`$ has opposite strict signs at $`t=0`$ and $`t=d_i`$. So $`\operatorname{Re}n_y(t_i)=0`$ for some $`t_i\in(0,d_i)`$. Then $`n_y(t_i)=ir`$ with $`r`$ real, and Lemma 6(a) gives $`|1+r^2|\le1`$. So $`r=0`$. ∎

(The set $`|1-n^2|\le1`$ is a closed figure-eight. Its two loops lie in the two half planes and meet only at $`n=0`$.)

At $`t_i`$ the matrix $`Q(t_i)`$ is symmetric. So the row $`\omega(t_i)`$ is a nonzero multiple of $`y(t_i)^T`$. Since $`\omega(t_i)y(t_i)\ne0`$, also $`y(t_i)^Ty(t_i)\neq0`$.

## 7. Step 5: cutting the chain into halves of real pairs

With $`\tau=\tau_i`$ and $`\tau'=\tau_{i+1}`$ put

```math
y_i=e^{-p_\tau t_i}E_\tau(t_i)x_i,\qquad \theta_i=y_i^Ty_i\ne0,
```

```math
B_i=e^{-G/2-p_\tau(d_i-t_i)-p_{\tau'}t_{i+1}}\,E_{\tau'}(t_{i+1})E_\tau(d_i-t_i),\qquad z_i=u_{i+1}\,e^{-G/2-p_\tau(d_i-t_i)}E_\tau(d_i-t_i).
```

From (3.1) we get $`y_{i+1}=B_iy_i`$, $`z_{i+1}B_i=z_i`$ and $`z_iy_i=u_{i+1}A_ix_i=1`$. By Section 6 $`z_i`$ is a multiple of $`y_i^T`$, so $`z_i=y_i^T/\theta_i`$. Transposing $`z_{i+1}B_i=z_i`$ gives $`B_i^Ty_{i+1}=(\theta_{i+1}/\theta_i)\,y_i`$, that is

```math
B_i^TB_i\,y_i=\frac{\theta_{i+1}}{\theta_i}\,y_i. \tag{7.1}
```

So $`\theta_{i+1}/\theta_i`$ is an eigenvalue of $`B_i^TB_i`$. Put $`a=2(d_i-t_i)\gt 0`$ and $`b=2t_{i+1}\gt 0`$. Since $`E_\tau(a/2)E_{\tau'}(b)E_\tau(a/2)`$ has the same spectrum as $`E_{\tau'}(b)E_\tau(a)`$,

```math
\Big|\frac{\theta_{i+1}}{\theta_i}\Big|\le\rho(B_i^TB_i)=e^{-G-p_\tau a-p_{\tau'}b}\,\rho\big(E_{\tau'}(b)E_\tau(a)\big)\le e^{G_1^{\max}-G}. \tag{7.2}
```

For $`\tau=+`$ the last step is the definition of $`G_1^{\max}`$ for the pair $`(a,b)`$. For $`\tau=-`$ it is the definition for the pair $`(b,a)`$, because $`\rho(E(b)\bar E(a))=\rho(\bar E(a)E(b))`$.

Suppose $`G\gt G_1^{\max}`$. Then (7.2) gives $`|\theta_{-n}|\ge e^{n(G-G_1^{\max})}|\theta_0|\to\infty`$ as $`n\to\infty`$. But $`|\theta_i|\le|y_i|^2`$, and $`|y_i|\le C_0|x_i|`$ is bounded by Lemma 3. This is a contradiction. Hence $`G=G_1^{\max}`$, which is the Theorem. ∎

## 8. Equality

Let a period with positive dwell times $`d_0,d_1,\dots,d_{2N-1}`$ satisfy $`G_N=G_1^{\max}`$. By the Theorem $`G=G_1^{\max}`$. The normalized product $`U'=A_{2N-1}\cdots A_0`$ has $`\rho(U')=1`$ and $`|\det U'|\lt 1`$ by (F3). So it has a simple eigenvalue $`\lambda`$ with $`|\lambda|=1`$, and the other eigenvalue is smaller in modulus. Take $`x_0`$ and $`u_0`$ with $`U'x_0=\lambda x_0`$, $`u_0U'=\lambda u_0`$, $`u_0x_0=1`$. Extend $`d_i`$ with period $`2N`$ and define $`x_i,u_i`$ by (3.1). Then $`x_{i+2N}=\lambda x_i`$ and $`u_{i+2N}=\lambda^{-1}u_i`$, so they are bounded.

Lemma 4 holds for this chain up to unimodular factors. Indeed $`\lambda^{-k}U'^k\to x_0u_0`$, and for general $`i,j`$ the products $`A_{i-1+2Nk}\cdots A_j`$ satisfy $`\lambda^{-k}A_{i-1+2Nk}\cdots A_j\to x_iu_j`$ by the argument of Lemma 4. Unimodular factors do not change the modulus of a trace, which is all that was used in Sections 4 and 5. So Lemmas 6, 7 and 8 and formulas (7.1) and (7.2) hold for this chain. Lemma 5 is not needed, since the dwell times are positive by assumption.

Now $`|\theta_{i+1}/\theta_i|\le1`$ for all $`i`$. The point $`t_i`$ can be chosen with $`t_{i+2N}=t_i`$, because $`Q`$ has period $`2N`$. Then $`\theta_{i+2N}=\lambda^2\theta_i`$, so the product of these ratios over one period has modulus $`1`$. Hence every ratio has modulus $`1`$, and equality holds in (7.2) for every $`i`$. So each pair with the two dwell times $`2(d_i-t_i)`$ and $`2t_{i+1}`$ is a maximizing pair.

If the maximizing pair $`(a_*,b_*)`$ is unique, then for every dwell $`i`$ of type $`+`$ we get $`2(d_i-t_i)=a_*`$ from the pulse after it and $`2t_i=a_*`$ from the pulse before it. So $`d_i=a_*`$. In the same way $`d_i=b_*`$ for type $`-`$. The period is a repetition of $`(a_*,b_*)`$. ∎

Conversely every repetition of a maximizing pair attains the bound, since $`\rho(M^N)=\rho(M)^N`$.

## 9. Remarks

* **Where the hypotheses enter.** $`p,q\gt \alpha`$ gives compactness in Section 3. $`p,q\lt 1`$ gives $`G\gt 0`$ (Lemmas 5 and 6) and $`\operatorname{Re}W\gt 0`$ in (5.4). The symmetry $`A^T=A`$ gives the mirror images in Lemma 6.
* **What is not proved.** We do not prove that the maximizing pair is unique for all parameters. The question does not ask for it. The note that posed the question proves uniqueness for $`p=q`$, near $`p=q`$, and in its examples.
