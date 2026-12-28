# Displacement concentration for mixed Gaussian probes: two copies, low noise, and a gap bound

## 0. Statement

The setting is that of the problem. $`\nu\gt 1`$, $`v\in\mathbb R^2`$, $`H\ne0`$ is real symmetric $`2\times2`$, $`K=(\nu I+M)^{-1}`$, and

```math
F_m(\nu,v,H)=\sup_M\{2v_m^TKv_m+\tfrac12\mathrm{Tr}[(KH_m)^2]\},\qquad C=F_1(\nu,0,H).
```

Write $`\mathrm{RHS}_m=(m-1)C+F_1(\nu,\sqrt m\,v,H)`$. The question is whether $`F_m=\mathrm{RHS}_m`$.

Let $`h_+,h_-`$ be the eigenvalues of $`H`$ and let $`\theta`$ be the angle between $`v`$ and an eigenvector of $`H`$. If $`v=0`$, put $`\theta=0`$ and let $`w`$ in Section 1 be that eigenvector.

- **Theorem 1.** $`F_2=\mathrm{RHS}_2`$ for every $`\nu\gt 1`$, every $`v`$ and every $`H`$.
- **Corollary 1.** For every $`m`$, a measurement whose $`K`$ is block diagonal in some real orthogonal basis of output modes, with blocks of at most two modes, never exceeds $`\mathrm{RHS}_m`$.
- **Theorem 2.** $`F_m=\mathrm{RHS}_m`$ for every $`m\ge2`$, every $`v`$ and every $`H`$, if $`1\lt \nu\le\sqrt3`$.
- **Theorem 3.** For every $`m\ge2`$ and every model, $`0\le F_m-\mathrm{RHS}_m\le \sin^2(2\theta)\,(h_+-h_-)^2/(8\nu^2)`$.
- **Theorem 4.** An exact identity for the coupling norm (Section 5), which gives Theorem 3.

**Open.** Theorems 1 and 2 do not reach $`m\ge3`$ with $`\nu\gt \sqrt3`$. In that range equality is known from earlier public work in special families only: $`v`$ an eigenvector of $`H`$, $`H`$ of rank one, $`v_\perp^THv_\perp=0`$, $`\mathrm{Tr}H=0`$ with $`\nu\le2`$, and $`m|v|^2`$ above an explicit threshold (see `README.md`). The other models with $`m\ge3`$ and $`\nu\gt \sqrt3`$ stay open. This is why the result is partial.

Notation. $`c=1/(\nu^2-1)`$, so $`c^2\nu^2-c^2=c`$. 
```math
\varepsilon=\begin{pmatrix}0&1\\-1&0\end{pmatrix}
```
 and $`\Omega=I_m\otimes\varepsilon`$. For a $`2\times2`$ matrix $`A`$, $`\mathrm{adj}A`$ is the adjugate. It is linear in $`A`$, and $`\mathrm{adj}A=-\varepsilon A^T\varepsilon`$. $`\mathcal Q(K)=\frac12\mathrm{Tr}[(KH_m)^2]`$.

## 1. Preliminaries

**Lemma 1 (pure seeds suffice).** The supremum may be restricted to pure $`M`$.

*Proof.* A pure seed is a symmetric $`M_0\gt 0`$ with $`M_0\Omega M_0=\Omega`$. Let $`M\gt 0`$ with $`M+i\Omega\ge0`$. Put $`B=M^{-1/2}\Omega M^{-1/2}`$. It is real, antisymmetric and invertible, and $`I+iB\ge0`$. The eigenvalues of $`iB`$ are real and come in pairs $`\pm\beta`$, so all $`|\beta|\le1`$ and $`|B|=(-B^2)^{1/2}`$ satisfies $`0\lt |B|\le I`$. Put $`M_0=M^{1/2}|B|M^{1/2}`$, so $`0\lt M_0\le M`$. From $`\Omega^{-1}=-\Omega`$ we get $`M^{1/2}\Omega M^{1/2}=-B^{-1}`$. As $`|B|`$ commutes with $`B`$, $`M_0\Omega M_0=-M^{1/2}|B|^2B^{-1}M^{1/2}=M^{1/2}BM^{1/2}=\Omega`$. So $`M_0`$ is pure, and with $`K_0=(\nu+M_0)^{-1}`$ we have $`0\le K\le K_0`$. Then $`v_m^TKv_m\le v_m^TK_0v_m`$. Since $`H_mKH_m\ge0`$ and $`H_mK_0H_m\ge0`$, $`\mathrm{Tr}(KH_mKH_m)\le\mathrm{Tr}(K_0H_mKH_m)=\mathrm{Tr}(KH_mK_0H_m)\le\mathrm{Tr}(K_0H_mK_0H_m)`$. ∎

**Normal form.** *Let $`S\gt 0`$ be real symmetric with $`S\Omega S=\Omega`$. Then $`S=O\,\mathrm{diag}(s_1,1/s_1,\dots,s_m,1/s_m)\,O^T`$ with $`0\lt s_l\le1`$ and $`O`$ orthogonal with $`O\Omega=\Omega O`$. So $`O`$ is also symplectic.*

*Proof.* If $`Sx=sx`$, then $`s\,S\Omega x=S\Omega Sx=\Omega x`$, so $`\Omega x`$ is an eigenvector for $`1/s`$. For each eigenvalue $`s\lt 1`$ take an orthonormal basis of its eigenspace. The vectors $`-\Omega x`$ are then an orthonormal basis of the eigenspace of $`1/s`$. The eigenspace of $`s=1`$ is invariant under $`\Omega`$. In it choose a unit vector $`x`$, add $`-\Omega x`$, which is orthogonal to $`x`$ because $`\Omega`$ is antisymmetric, and continue in the orthogonal complement of the two, which is again invariant. Let $`O`$ have the columns $`x_1,-\Omega x_1,x_2,-\Omega x_2,\dots`$ They are orthonormal. The basis vectors satisfy $`\Omega e_{2l-1}=-e_{2l}`$ and $`\Omega e_{2l}=e_{2l-1}`$, so $`O\Omega e_{2l-1}=\Omega x_l=\Omega Oe_{2l-1}`$ and $`O\Omega e_{2l}=x_l=\Omega Oe_{2l}`$. ∎

**The compact set $`\mathcal K_m`$.** By the normal form, a pure $`M`$ is $`O\,\mathrm{diag}(z_l,1/z_l)\,O^T`$ with $`0\lt z_l\le1`$. Then

```math
K=O\,\mathrm{diag}(a_l,b_l)\,O^T,\quad a_l=\frac1{\nu+z_l},\quad b_l=\frac{z_l}{1+\nu z_l}.\tag{1}
```

Let $`\mathcal K_m`$ be the set of all matrices (1) with $`0\le z_l\le1`$. It is compact, and the matrices with all $`z_l\gt 0`$ are dense in it. The objective is continuous, so $`F_m`$ is the maximum of the objective over $`\mathcal K_m`$. The value $`z_l=0`$ is ideal homodyne detection. Note $`0\le b_l\le a_l\le1/\nu`$, so $`0\le K\le1/\nu`$.

**Lemma 2.** A real symmetric $`K`$ belongs to $`\mathcal K_m`$ if and only if $`K\ge0`$, $`W=c\nu-K\gt 0`$ and $`W\Omega W=c^2\Omega`$.

*Proof.* From (1), $`c\nu-a_l=c\,\frac{1+\nu z_l}{\nu+z_l}=:c\,y_l`$ and $`c\nu-b_l=c\,\frac{\nu+z_l}{1+\nu z_l}=c/y_l`$. So $`W/c`$ is positive, symmetric and symplectic. Conversely, if $`W/c`$ has these properties, then the normal form gives $`W/c=O\,\mathrm{diag}(y_l,1/y_l)O^T`$ with $`0\lt y_l\le1`$. $`K\ge0`$ means $`1/y_l\le\nu`$. The map $`z\mapsto(1+\nu z)/(\nu+z)`$ is increasing from $`1/\nu`$ to $`1`$ on $`[0,1]`$, so $`y_l`$ comes from some $`z_l\in[0,1]`$. ∎

**One mode.** For $`2\times2`$ matrices $`w\varepsilon w=\det(w)\,\varepsilon`$ when $`w=w^T`$. So $`k\in\mathcal K_1`$ if and only if $`k=k^T\ge0`$, $`c\nu-k\gt 0`$ and $`\det(c\nu-k)=c^2`$. The last condition reads

```math
\det k=c\nu\,\mathrm{Tr}\,k-c.\tag{2}
```

If $`c\nu-k\gt 0`$ and (2) hold, then

```math
k\ge0\iff c\nu\,\mathrm{Tr}\,k-c\ge0\iff \mathrm{Tr}\,k\ge1/\nu.\tag{3}
```

Indeed $`k\ge0`$ gives $`\det k\ge0`$. Conversely $`\mathrm{Tr}\,k\ge1/\nu`$ gives $`\det k\ge0`$ and $`\mathrm{Tr}\,k\gt 0`$. We call $`k`$ *pure* if $`c\nu-k\gt 0`$ and (2) hold, whether or not $`k\ge0`$.

**Lemma 3 (atoms).** Let $`K\in\mathcal K_m`$ be as in (1). For every output mode $`j`$ there are weights $`t_{jl}\ge0`$ and matrices $`k_{jl}\in\mathcal K_1`$ with eigenvalues $`a_l,b_l`$ such that $`\sum_lt_{jl}=1`$, $`\sum_jt_{jl}=1`$, and

```math
K_{jj}=\sum_lt_{jl}k_{jl},\qquad (K^2)_{jj}=\sum_lt_{jl}k_{jl}^2 .
```

*Proof.* $`O`$ commutes with $`\Omega`$, so each $`2\times2`$ block of $`O`$ commutes with $`\varepsilon`$. So block $`(j,l)`$ is $`|U_{jl}|R(\varphi_{jl})`$ with $`R`$ a rotation and a complex number $`U_{jl}`$ of phase $`\varphi_{jl}`$, and the matrix $`U`$ is unitary because $`O`$ is orthogonal. Put $`t_{jl}=|U_{jl}|^2`$ and $`k_{jl}=R(\varphi_{jl})\mathrm{diag}(a_l,b_l)R(\varphi_{jl})^T`$. The formula for $`K^2`$ is the same computation with $`a_l^2,b_l^2`$. ∎

**Bright and dark outputs.** $`R\otimes I_2`$ with $`R`$ real orthogonal maps $`\mathcal K_m`$ to itself and preserves $`\mathcal Q`$. As in the problem statement we move $`v_m`$ to $`(\sqrt m\,v,0,\dots,0)`$. Put $`\omega^2=2m|v|^2`$ and $`w=v/|v|`$. The objective is

```math
J(K)=\omega^2\,w^TK_{11}w+\mathcal Q(K).
```

For one mode put $`J_1(k)=\omega^2w^Tkw+\frac12\mathrm{Tr}(kHkH)`$. Then $`F_1(\nu,\sqrt m\,v,H)=\max_{\mathcal K_1}J_1=:F`$ and $`C=\max_{\mathcal K_1}\mathcal Q`$. Direct sums of one-mode elements lie in $`\mathcal K_m`$, so $`F_m\ge\mathrm{RHS}_m`$ always.

## 2. Two modes: proof of Theorem 1

We prove more. Let $`L_1,L_2,H_1,H_2`$ be arbitrary real symmetric $`2\times2`$ matrices and put

```math
J_i(k)=\mathrm{Tr}(L_ik)+\tfrac12\mathrm{Tr}(kH_ikH_i),\qquad J(K)=\mathrm{Tr}[(L_1\oplus L_2)K]+\tfrac12\mathrm{Tr}[(K(H_1\oplus H_2))^2].
```

**Theorem 1'.** For every $`K\in\mathcal K_2`$, $`J(K)\le\max_{\mathcal K_1}J_1+\max_{\mathcal K_1}J_2`$.

Theorem 1 is the case $`H_1=H_2=H`$, $`L_1=\omega^2ww^T`$, $`L_2=0`$, $`m=2`$.

Two hypotheses matter. Both modes have the same $`\nu`$, and the linear part $`L_1\oplus L_2`$ has no cross term between the modes. The second one holds for the question after the real rotation of Section 1, which puts the whole mean on one mode. It fails for unrotated copies with $`v\ne0`$, and there joint measurements can beat separate ones (`verify.py` prints two examples).

Write 
```math
K=\begin{pmatrix}k&Y\\Y^T&r\end{pmatrix},
```
$`w_1=c\nu-k`$, $`w_2=c\nu-r`$. Expanding,

```math
J(K)=J_1(k)+J_2(r)+X,\qquad X=\mathrm{Tr}(X_0H_1),\quad X_0=YH_2Y^T.\tag{4}
```

**Step 1 (purity).** The blocks of $`W\Omega W=c^2\Omega`$ are $`w_1\varepsilon w_1+Y\varepsilon Y^T=c^2\varepsilon`$, $`Y^T\varepsilon Y+w_2\varepsilon w_2=c^2\varepsilon`$ and $`w_1\varepsilon Y+Y\varepsilon w_2=0`$. Put $`g=-\det Y`$. Then

```math
\det w_1=\det w_2=c^2+g.\tag{5}
```

By the normal form $`W/c=O\,\mathrm{diag}(y_l,1/y_l)O^T`$ with $`O\Omega=\Omega O`$, and each block 
```math
\begin{pmatrix}y_l&i\\-i&1/y_l\end{pmatrix}
```
 is positive semidefinite. So $`W+ic\Omega\ge0`$ and $`w_1+ic\varepsilon\ge0`$, which gives $`\det w_1\ge c^2`$, that is $`g\ge0`$.

*Case $`g=0`$.* Then $`w_1+ic\varepsilon\ge0`$ has determinant $`\det w_1-c^2=0`$ and a null vector $`\eta\in\mathbb C^2`$. The vector $`\eta`$ is not proportional to a real vector, since for real $`\eta`$ the real part would give $`w_1\eta=0`$. Since $`W+ic\Omega\ge0`$ and its first block annihilates $`\eta`$, the off-diagonal block also does, so $`Y^T\eta=0`$. Taking complex conjugates, $`Y^T\bar\eta=0`$. As $`\eta,\bar\eta`$ are independent, $`Y=0`$. Then $`k,r\in\mathcal K_1`$ by Lemma 2 and $`J(K)=J_1(k)+J_2(r)`$. Done.

*Case $`g\gt 0`$.* From now on $`g\gt 0`$, so $`Y`$ is invertible. The third block equation gives $`w_2=\varepsilon Y^{-1}w_1\varepsilon Y`$. With $`Y^{-1}=-\mathrm{adj}(Y)/g=\varepsilon Y^T\varepsilon/g`$ this becomes

```math
w_2=\tfrac1g\,Y^T\mathrm{adj}(w_1)\,Y.\tag{6}
```

**Step 2 (decoupled candidates).** Let $`n`$ be real symmetric with $`\det n=-g`$. The equation $`\det(w_1-\tau n)=c^2`$ reads $`g\tau^2+\beta\tau-g=0`$ with $`\beta=\mathrm{Tr}(\mathrm{adj}(w_1)n)`$. It has two roots $`\tau_+\gt 0\gt -\tau_-`$ with $`\tau_+\tau_-=1`$. Between them $`\det(w_1-\tau n)\ge c^2\gt 0`$, and $`w_1\gt 0`$ at $`\tau=0`$, so $`w_1-\tau n\gt 0`$ on the closed interval. So

```math
k_\pm=k\pm\tau_\pm n
```

are pure. For a root $`\tau`$ and $`k'=k+\tau n`$ put

```math
r(k')=r+Y^T(k'-k)^{-1}Y=r+\tau^{-1}Y^Tn^{-1}Y .
```

By (6) and $`n^{-1}=-\mathrm{adj}(n)/g`$, $`c\nu-r(k')=\frac1gY^T\mathrm{adj}(w_1+\tau^{-1}n)Y`$. The number $`-1/\tau`$ is the other root, so $`w_1+\tau^{-1}n`$ is positive with determinant $`c^2`$. So $`c\nu-r(k')`$ is positive with determinant $`g^{-2}(\det Y)^2c^2=c^2`$, and $`r(k')`$ is pure.

**Step 3 (average gains).** Let $`p_+=\tau_-/(\tau_++\tau_-)`$ and $`p_-=\tau_+/(\tau_++\tau_-)`$. Then $`p_+\tau_+-p_-\tau_-=0`$ and $`p_+\tau_+^2+p_-\tau_-^2=\tau_+\tau_-=1`$. So

```math
p_+J_1(k_+)+p_-J_1(k_-)=J_1(k)+G_1(n),\qquad G_1(n)=\tfrac12\mathrm{Tr}(nH_1nH_1).\tag{7}
```

The displacements of $`r`$ are $`\tau_+^{-1}=\tau_-`$ and $`-\tau_-^{-1}=-\tau_+`$ times $`Y^Tn^{-1}Y`$. With the exchanged weights $`p_-\tau_--p_+\tau_+=0`$ and $`p_-\tau_-^2+p_+\tau_+^2=1`$, so

```math
p_-J_2(r(k_+))+p_+J_2(r(k_-))=J_2(r)+G_2(n),\qquad G_2(n)=\tfrac12\mathrm{Tr}(n^{-1}X_0n^{-1}X_0).\tag{8}
```

**Step 4 (which candidates are physical).** Define two affine functions of a symmetric matrix $`x`$. With $`\Sigma=k-Yr^{-1}Y^T`$ (we show $`r\gt 0`$ below), let

```math
t(x)=c\nu\,\mathrm{Tr}\,x-c,\qquad f(x)=c\nu\,\mathrm{Tr}\,x-c-\mathrm{Tr}(\mathrm{adj}(\Sigma)x)+\det\Sigma .
```

For pure $`x`$, $`t(x)=\det x`$ and $`f(x)=\det(x-\Sigma)`$ by (2).

(a) *$`t(k)\ge0`$, $`\mathrm{Tr}\,r\ge1/\nu`$, $`\det r\ge g`$, $`r\gt 0`$.* By Lemma 3, $`k`$ and $`r`$ are convex combinations of elements of $`\mathcal K_1`$, which have trace at least $`1/\nu`$. So $`t(k)\ge0`$ and $`\mathrm{Tr}\,r\ge1/\nu`$. By (5), $`c^2\nu^2-c\nu\,\mathrm{Tr}\,r+\det r=c^2+g`$, so $`\det r=c\nu\,\mathrm{Tr}\,r-c+g\ge g\gt 0`$.

(b) *$`f(k)\le0`$.* In the same way $`c\nu\,\mathrm{Tr}\,k-c=\det k-g`$. So $`f(k)=\det(k-\Sigma)-g=\det(Yr^{-1}Y^T)-g=g^2/\det r-g\le0`$ by (a).

(c) *For $`k'=k+\tau n`$ as in Step 2, $`k'\ge0\iff t(k')\ge0`$, and $`r(k')\ge0\iff f(k')\le0`$.* The first is (3). For the second, compute the determinant of $`K-(k'\oplus0)`$ with both Schur complements: $`\det(k-k')\det r(k')=\det r\,\det(\Sigma-k')`$. Here $`\det(k-k')=-g\tau^2\lt 0`$. So $`\det r(k')\ge0`$ if and only if $`f(k')=\det(k'-\Sigma)\le0`$. As $`r(k')`$ is pure, (2) and (3) show $`r(k')\ge0\iff\det r(k')\ge0`$.

(d) *Let $`k'`$ be pure. If $`f(k')\ge0`$, then $`t(k')\ge0`$. If $`f(k')\gt 0`$, then $`t(k')\gt 0`$.* Note $`0\le\Sigma\le k`$, since $`\Sigma`$ is a Schur complement of $`K\ge0`$. If $`\det(k'-\Sigma)\ge0`$, then $`k'-\Sigma`$ is semidefinite. If $`k'\ge\Sigma`$, then $`k'\ge0`$ and $`t(k')=\det k'\ge0`$, and if $`\det(k'-\Sigma)\gt 0`$, then $`k'\gt \Sigma\ge0`$ and $`t(k')\gt 0`$. If $`k'\le\Sigma\le k`$, then $`c\nu-k'\ge w_1\gt 0`$ and $`\det(c\nu-k')\ge\det w_1=c^2+g\gt c^2`$, which contradicts purity.

**Step 5 (a good plane).** Let $`t'(n)=c\nu\,\mathrm{Tr}\,n`$ and $`f'(n)=\mathrm{Tr}((c\nu-\mathrm{adj}\Sigma)n)`$ be the linear parts. Define a plane $`\mathcal P=\{n:\mathrm{Tr}(Un)=0\}`$ by

```math
U=c\nu\,I\ \text{ if }t(k)=0,\qquad U=t(k)\,(c\nu-\mathrm{adj}\Sigma)+|f(k)|\,c\nu\,I\ \text{ if }t(k)\gt 0 .
```

$`U`$ is positive definite, because the eigenvalues of $`\mathrm{adj}\Sigma`$ are those of $`\Sigma\le k\le1/\nu`$, and $`1/\nu\lt c\nu`$.

*Claim. For every $`n\in\mathcal P`$ with $`\det n=-g`$, the four matrices $`k_\pm,r(k_\pm)`$ lie in $`\mathcal K_1`$.* Let $`k'`$ be $`k_+`$ or $`k_-`$. By Step 2 and (c) we need $`t(k')\ge0`$ and $`f(k')\le0`$.
If $`t(k)=0`$, then $`t(k')=0`$ on the plane, and $`f(k')\gt 0`$ is impossible by (d).
If $`t(k)\gt 0`$, then $`\mathrm{Tr}(Un)=t(k)f'(n)-f(k)t'(n)=0`$ gives $`t(k)f(k')=f(k)t(k')`$. If $`f(k)=0`$, then $`f(k')=0`$ and $`t(k')\ge0`$ by (d). If $`f(k)\lt 0`$, then $`f(k')`$ and $`t(k')`$ have opposite signs or both vanish. The case $`t(k')\lt 0\lt f(k')`$ is impossible by (d). So $`t(k')\ge0\ge f(k')`$.

By (7), (8) and the claim, for **all** $`n,\tilde n\in\mathcal P`$ with $`\det n=\det\tilde n=-g`$,

```math
\max_{\mathcal K_1}J_1\ge J_1(k)+G_1(n),\qquad\max_{\mathcal K_1}J_2\ge J_2(r)+G_2(\tilde n).\tag{9}
```

**Step 6 (the gains pay for the coupling).** On real symmetric $`2\times2`$ matrices let $`\langle A,B\rangle=\mathrm{Tr}(\mathrm{adj}(A)B)`$. This is a symmetric form with $`\langle A,A\rangle=2\det A`$, of signature $`(1,2)`$, and $`\langle\mathrm{adj}A,\mathrm{adj}B\rangle=\langle A,B\rangle`$. Let $`E=\mathrm{adj}U/\sqrt{\det U}`$, so $`\det E=1`$ and $`\mathcal P=\{n:\langle E,n\rangle=0\}`$. As $`E`$ is positive for the form, the form is negative definite on $`\mathcal P`$. So $`n\cdot n'=-\frac12\langle n,n'\rangle`$ is an inner product on $`\mathcal P`$ with $`n\cdot n=-\det n`$.
Write $`\mathrm{adj}A=\alpha E+A'`$ with $`A'\in\mathcal P`$. Then $`\det A=\alpha^2-|A'|^2`$. Put $`\|A\|^2=\alpha^2+|A'|^2`$. For two matrices, $`\langle A,B\rangle=2(\alpha\beta-A'\cdot B')`$, so $`|\langle A,B\rangle|\le2\|A\|\|B\|`$.

For $`n\in\mathcal P`$ with $`|n|^2=g`$, $`\mathrm{Tr}(nA)=\langle n,\mathrm{adj}A\rangle=-2\,n\cdot A'`$. For $`2\times2`$ matrices $`\mathrm{Tr}(M^2)=(\mathrm{Tr}M)^2-2\det M`$. So

```math
\max_nG_1(n)=\max_n\{\tfrac12(\mathrm{Tr}\,nH_1)^2+g\det H_1\}=2g|H_1'|^2+g\det H_1=g\|H_1\|^2 .
```

Let $`\tilde X=\mathrm{adj}X_0`$. With $`n^{-1}=-\mathrm{adj}(n)/g`$ and $`\mathrm{Tr}(\mathrm{adj}(n)X_0)=\mathrm{Tr}(n\tilde X)`$,

```math
\max_nG_2(n)=\frac1{g^2}\max_n\{\tfrac12(\mathrm{Tr}\,n\tilde X)^2+g\det\tilde X\}=\frac1g\|\tilde X\|^2 .
```

Finally $`X=\mathrm{Tr}(X_0H_1)=\langle\tilde X,H_1\rangle\le2\|\tilde X\|\|H_1\|\le g\|H_1\|^2+\|\tilde X\|^2/g`$. Add the two inequalities (9) at their maximisers and use (4):

```math
\max J_1+\max J_2\ge J_1(k)+J_2(r)+g\|H_1\|^2+\|\tilde X\|^2/g\ge J(K).\qquad∎
```

**Proof of Corollary 1.** Let $`o\in\mathbb R^m`$ be the unit vector of the bright output in the basis in which $`K=\oplus_bK_b`$. Let $`o_b`$ be its part in block $`b`$ and $`\pi_b=|o_b|^2`$, so $`\sum_b\pi_b=1`$. A rotation inside block $`b`$ puts $`o_b`$ on the first mode of the block, so the block contributes at most $`(m_b-1)C+\Phi(\pi_b\omega^2)`$, where $`m_b\in\{1,2\}`$ is its size and $`\Phi(s)=\max_{k\in\mathcal K_1}\{s\,w^Tkw+\mathcal Q(k)\}`$. For $`m_b=2`$ this is Theorem 1'. $`\Phi`$ is a maximum of affine functions, so it is convex and $`\Phi(\pi\omega^2)\le\pi F+(1-\pi)C`$. The sum over $`b`$ is at most $`(m-1)C+F`$. ∎

**Why the proof stops at two modes.** If the second block has more than one mode, then $`f(k)=\det(Yr^{-1}Y^T)-g`$ can be positive, and then Step 5 fails. `verify.py` prints an example.

## 3. A bound for every number of modes

Rotate the phase space so that $`H=\mathrm{diag}(h_+,h_-)`$ with $`h_+^2\ge h_-^2`$, by naming the eigenvalues suitably. Put $`P=h_+^2`$, $`q=h_-^2`$ and $`h=\frac12(h_+-h_-)^2`$. Let $`A,Z,B`$ be the $`m\times m`$ matrices $`A_{ij}=(K_{ij})_{11}`$, $`Z_{ij}=(K_{ij})_{12}`$, $`B_{ij}=(K_{ij})_{22}`$. Here $`A,B`$ are symmetric. For one mode write 
```math
k=\begin{pmatrix}p&y\\y&\mu\end{pmatrix}
```
.

**Lemma 4.** $`\mathcal Q(K)=\sum_{j,l}t_{jl}\Phi_H(k_{jl})-h\|Z\|^2`$, where $`\Phi_H(k)=\frac12\mathrm{Tr}(H^2k^2)`$ and $`\|\cdot\|`$ is the Hilbert-Schmidt norm.

*Proof.* Directly, $`\mathcal Q(K)=\frac12P\,\mathrm{Tr}A^2+\frac12q\,\mathrm{Tr}B^2+h_+h_-\|Z\|^2`$. Also $`\frac12\mathrm{Tr}(H_m^2K^2)=\frac12P(\mathrm{Tr}A^2+\|Z\|^2)+\frac12q(\mathrm{Tr}B^2+\|Z\|^2)`$. The difference is $`\frac12(h_+-h_-)^2\|Z\|^2`$. Now use Lemma 3 for $`K^2`$. ∎

For one mode this reads $`\Phi_H(k)=\mathcal Q(k)+hy^2`$. Put $`C_l=\frac12(Pa_l^2+qb_l^2)`$. This is $`\mathcal Q`$ of the one-mode element $`\mathrm{diag}(a_l,b_l)`$, so $`C_l\le C`$. Since $`P\ge q`$ and $`a_l\ge b_l`$, $`\Phi_H(k_{jl})\le C_l`$. Also $`\mathcal Q(k)\le\Phi_H(k)\le\frac12(Pa^2+qb^2)`$ for every $`k\in\mathcal K_1`$ with eigenvalues $`a\ge b`$. So $`C=\max_{0\le z\le1}\frac12(Pa^2+qb^2)`$.

Let $`t_l=t_{1l}`$ and $`k_l=k_{1l}`$ be the atoms of the bright output, with entries $`p_l,y_l,\mu_l`$, and let bars and $`\mathrm{Var},\mathrm{Cov}`$ refer to the weights $`t_l`$. Use $`\Phi_H(k_{jl})\le C_l`$ for $`j\ge2`$ and $`\sum_{j\ge2}t_{jl}=1-t_l`$. With $`\gamma_l=C-C_l\ge0`$ and $`\sum_l(1-t_l)=m-1`$,

```math
J(K)\le(m-1)C-\sum_l(1-t_l)\gamma_l+\sum_lt_l\{\Phi_H(k_l)+\omega^2w^Tk_lw\}-h\|Z\|^2.\tag{10}
```

**Relation to #11452.** Keep from $`\|Z\|^2`$ only the diagonal entry $`Z_{11}^2=\bar y^2`$ of the bright output. Then (10) is the same inequality as (3) of public issue #11452 on this problem, which was posted while this work was in progress. We found (10) independently. To compare term by term, write $`h_\pm=t\pm\tau`$, $`a_l=a'_l+b'_l`$, $`b_l=a'_l-b'_l`$, let $`\psi_l/2`$ be the angle of the atom $`k_l`$, let $`\phi`$ be the angle of $`v`$ and $`\omega^2=2r^2`$. Here $`t,\tau,a',b',\psi,\phi,r`$ are the quantities $`t,\tau,a,b,\psi,\varphi,r`$ of #11452. Then
- $`C_l=(t^2+\tau^2)(a_l'^2+b_l'^2)+4t\tau a'_lb'_l`$, which is $`d(b_l)`$ there,
- $`\Phi_H(k_l)-C_l=-4t\tau a'_lb'_l(1-\cos\psi_l)`$ and $`\omega^2w^Tk_lw=2r^2[a'_l+b'_l\cos(\psi_l-2\phi)]`$, which add up to $`\ell`$ there,
- $`h\bar y^2=2\tau^2(\sum_lt_lb'_l\sin\psi_l)^2`$, which is the last term there.

The right side of (10) with $`\bar y^2`$ in place of $`\|Z\|^2`$ is $`\sum_lC_l+\sum_lt_l\{\Phi_H(k_l)-C_l+\omega^2w^Tk_lw\}-h\bar y^2`$, and this is the bound in (3) of #11452.

## 4. Low noise: proof of Theorem 2

Let $`1\lt \nu\le\sqrt3`$. Use $`\|Z\|^2\ge Z_{11}^2=\bar y^2`$ in (10). It remains to show

```math
\sum_lt_l\{\Phi_H(k_l)+\omega^2w^Tk_lw\}-\sum_l(1-t_l)\gamma_l-h\bar y^2\le F.\tag{11}
```

**One-mode formulas.** Let $`\kappa=\frac12\mathrm{Tr}\,k`$. By (2), $`p\mu-y^2=2c\nu\kappa-c`$. So

```math
(k^2)_{11}=p^2+y^2=p^2+p\mu-(p\mu-y^2)=2\kappa(p-c\nu)+c,\tag{12}
```

```math
\mathrm{Tr}\,k^2=4\kappa^2-2\det k=4\kappa^2-4c\nu\kappa+2c=:G(\kappa).\tag{13}
```

On $`\mathcal K_1`$, $`\kappa`$ runs through $`[\kappa_0,\kappa_1]`$ with $`\kappa_0=\frac1{2\nu}`$ and $`\kappa_1=\frac1{\nu+1}`$, and $`G(\kappa_0)=1/\nu^2`$. (By (2), $`\kappa^2-\det k=(c\nu-\kappa)^2-c^2\ge0`$, so $`\kappa\le c\nu-c=\kappa_1`$.)

**A comparison measure.** Let $`\bar k=\sum t_lk_l=K_{11}`$, with $`\bar\kappa=\frac12\mathrm{Tr}\,\bar k`$, and $`\bar x=\frac12(\bar p-\bar\mu)`$. As in Step 1 of Section 2 (the argument there for $`w_1`$ holds for a diagonal block of any $`W`$), $`\det(c\nu-\bar k)\ge c^2`$, that is $`\bar x^2+\bar y^2\le(c\nu-\bar\kappa)^2-c^2`$. So $`x_*=\sqrt{(c\nu-\bar\kappa)^2-c^2-\bar y^2}\ge|\bar x|`$. The two matrices $`k^\pm`$ with half trace $`\bar\kappa`$, off-diagonal entry $`\bar y`$ and $`\frac12(p-\mu)=\pm x_*`$ are pure, have trace at least $`1/\nu`$, and so lie in $`\mathcal K_1`$. Some convex combination $`\mathbb E'`$ of them has mean $`\bar k`$. So

```math
F\ge\mathbb E'J_1=\omega^2w^T\bar kw+\mathbb E'\Phi_H-h\bar y^2 .
```

So (11) follows from

```math
\mathbb E'\Phi_H\ge\sum_lt_l\Phi_H(k_l)-\sum_l(1-t_l)\gamma_l.\tag{14}
```

**Splitting.** $`G`$ is convex, so its maximum on $`[\kappa_0,\kappa_1]`$ is at an end. $`G(\kappa_1)=2/(\nu+1)^2\le1/\nu^2`$ because $`\nu\le\sqrt3\lt 1+\sqrt2`$. So $`a_l^2+b_l^2\le1/\nu^2`$. With $`q\le P`$ this gives $`C_l\le\frac12q/\nu^2+\frac12(P-q)a_l^2\le P/(2\nu^2)`$, with equality at $`z=0`$. So $`C=P/(2\nu^2)`$ and

```math
\gamma_l=\tfrac q2\{\nu^{-2}-G(\kappa_l)\}+\tfrac{P-q}2\{\nu^{-2}-a_l^2\},\qquad\Phi_H(k)=\tfrac q2\mathrm{Tr}\,k^2+\tfrac{P-q}2(k^2)_{11}.
```

So (14) follows from two inequalities that do not contain $`H`$:

```math
G(\bar\kappa)\ge\sum_lt_lG(\kappa_l)-\sum_l(1-t_l)\{\nu^{-2}-G(\kappa_l)\},\tag{15}
```

```math
\mathbb E'(k^2)_{11}\ge\sum_lt_l(k_l^2)_{11}-\sum_l(1-t_l)\{\nu^{-2}-a_l^2\}.\tag{16}
```

*Proof of (15).* With $`D(\kappa)=\nu^{-2}-G(\kappa)\ge0`$, (15) reads $`D(\bar\kappa)\le\sum_lD(\kappa_l)`$, since $`\sum_lt_l=1`$. We have $`G'(\kappa)=8\kappa-4c\nu\le8\kappa_1-4c\nu`$, and this is at most $`0`$ if and only if $`2(\nu-1)\le\nu`$, that is $`\nu\le2`$. So $`D`$ is nondecreasing and $`D(\bar\kappa)\le D(\max_l\kappa_l)\le\sum_lD(\kappa_l)`$.

*Proof of (16).* By (12) and $`\mathbb E'p=\bar p`$, $`\mathbb E'(k^2)_{11}-\sum t_l(k_l^2)_{11}=2\bar\kappa\bar p-2\sum t_l\kappa_lp_l=-2\,\mathrm{Cov}(\kappa,p)`$. So (16) is

```math
2\,\mathrm{Cov}(\kappa,p)\le\sum_l(1-t_l)\{\nu^{-2}-a_l^2\}.\tag{17}
```

Here $`2\,\mathrm{Cov}(\kappa,p)=\sum_{l\lt l'}2t_lt_{l'}(\kappa_l-\kappa_{l'})(p_l-p_{l'})`$. Take a pair and name its members so that $`\kappa_l\le\kappa_{l'}`$. Then $`0\le\kappa_{l'}-\kappa_l\le T_{l'}:=\kappa_{l'}-\kappa_0`$, and $`p_{l'}-p_l\le a_{l'}`$ because $`0\le p_l`$ and $`p_{l'}\le a_{l'}`$. So the pair contributes at most $`2t_lt_{l'}T_{l'}a_{l'}`$. We show below that

```math
2T_la_l\le\nu^{-2}-a_l^2\quad\text{for every }l.\tag{18}
```

Then the left side of (17) is at most $`\sum_{l'}t_{l'}\{\nu^{-2}-a_{l'}^2\}\sum_{l\ne l'}t_l=\sum_{l'}t_{l'}(1-t_{l'})\{\nu^{-2}-a_{l'}^2\}`$, which is at most the right side.

*Proof of (18).* Apply (12) to $`\mathrm{diag}(a,b)`$ and insert $`\kappa=\kappa_0+T`$. This gives $`a^2=\frac a\nu-2T(c\nu-a)`$. If $`a=1/\nu`$, then $`T=0`$, because $`c\nu\gt 1/\nu`$, and (18) holds with equality. If $`a\lt 1/\nu`$, then $`2Ta=\frac{a^2(1/\nu-a)}{c\nu-a}`$, and (18) is equivalent to $`a^2\le(c\nu-a)(1/\nu+a)`$. With $`s=\nu a\in(0,1)`$ and $`\sigma=c\nu^2=\nu^2/(\nu^2-1)`$ this is $`\sigma\ge s+\frac{s^2}{1+s}`$. The right side is increasing in $`s`$ and equals $`\frac32`$ at $`s=1`$. And $`\sigma\ge\frac32`$ if and only if $`\nu^2\le3`$. ∎

## 5. An exact identity and the gap bound: Theorems 3 and 4

Let $`w=(\cos\theta,\sin\theta)`$ in the eigenbasis of $`H`$ and let $`\tilde w=(\cos\theta,-\sin\theta)`$ be its reflection. For one mode put $`\alpha=w^Tkw`$ and $`\rho=\tilde w^Tk\tilde w`$. Let $`A_w`$ be the $`m\times m`$ matrix with entries $`w^TK_{ij}w`$. For output $`j`$ let $`\mathbb E_j`$ and $`\mathrm{Cov}_j`$ refer to the weights $`t_{jl}`$ and atoms $`k_{jl}`$.

**Theorem 4.** If $`K\in\mathcal K_m`$ and $`A_w`$ is diagonal, then $`\|Z\|^2=\sum_j\{\mathbb E_jy^2+\mathrm{Cov}_j(\alpha,\rho)\}`$. Equivalently $`\mathcal Q(K)=\sum_j\{\mathbb E_j\mathcal Q(k)-h\,\mathrm{Cov}_j(\alpha,\rho)\}`$.

*Proof.* Write $`C_\theta=\cos\theta`$, $`S_\theta=\sin\theta`$ and $`Z=Z_s+Z_a`$ with symmetric and antisymmetric parts, so $`\|Z\|^2=\|Z_s\|^2+\|Z_a\|^2`$ and $`\mathrm{Tr}Z^2=\|Z_s\|^2-\|Z_a\|^2`$. Let $`\mathcal Y=\sum_j\mathbb E_jy^2`$.

First, $`\alpha\rho=(C_\theta^2p+S_\theta^2\mu)^2-4C_\theta^2S_\theta^2y^2`$. By (2), $`p\mu=y^2+c\nu(p+\mu)-c`$. So

```math
\alpha\rho=C_\theta^4p^2+S_\theta^4\mu^2-2C_\theta^2S_\theta^2y^2+2C_\theta^2S_\theta^2(c\nu(p+\mu)-c).
```

By Lemma 3, $`\sum_j\mathbb E_j(p^2+y^2)=\mathrm{Tr}A^2+\|Z\|^2`$, $`\sum_j\mathbb E_j(\mu^2+y^2)=\mathrm{Tr}B^2+\|Z\|^2`$ and $`\sum_j\mathbb E_j(p+\mu)=\mathrm{Tr}K`$. As $`C_\theta^4+S_\theta^4+2C_\theta^2S_\theta^2=1`$,

```math
\sum_j\mathbb E_j(\alpha\rho)=C_\theta^4\mathrm{Tr}A^2+S_\theta^4\mathrm{Tr}B^2+(C_\theta^4+S_\theta^4)\|Z\|^2-\mathcal Y+2C_\theta^2S_\theta^2(c\nu\mathrm{Tr}K-mc).
```

Second, $`\mathbb E_j\alpha=(A_w)_{jj}`$ and $`\mathbb E_j\rho=(A_{\tilde w})_{jj}`$, where $`A_{w}=C_\theta^2A+S_\theta^2B+2C_\theta S_\theta Z_s`$ and $`A_{\tilde w}=C_\theta^2A+S_\theta^2B-2C_\theta S_\theta Z_s`$. As $`A_w`$ is diagonal,

```math
\sum_j\mathbb E_j\alpha\,\mathbb E_j\rho=\mathrm{Tr}(A_wA_{\tilde w})=C_\theta^4\mathrm{Tr}A^2+S_\theta^4\mathrm{Tr}B^2+2C_\theta^2S_\theta^2\mathrm{Tr}(AB)-4C_\theta^2S_\theta^2\|Z_s\|^2.
```

Third, the off-diagonal phase-space block of $`W\Omega W=c^2\Omega`$ is $`(c\nu-A)(c\nu-B)-Z^2=c^2`$. Its trace gives $`\mathrm{Tr}(AB)=\mathrm{Tr}Z^2+c\nu\mathrm{Tr}K-mc`$. Subtracting,

```math
\sum_j\mathrm{Cov}_j(\alpha,\rho)=(C_\theta^4+S_\theta^4)\|Z\|^2-\mathcal Y-2C_\theta^2S_\theta^2(\|Z_s\|^2-\|Z_a\|^2)+4C_\theta^2S_\theta^2\|Z_s\|^2=\|Z\|^2-\mathcal Y.
```

The second form follows from Lemma 4 and $`\Phi_H(k)=\mathcal Q(k)+hy^2`$. ∎

**Proof of Theorem 3.** The lower bound was shown in Section 1. Let $`K\in\mathcal K_m`$. Choose a real orthonormal basis of outputs in which $`A_w`$ is diagonal with eigenvalues $`\lambda_j`$. If $`o`$ is the bright unit vector in this basis, then $`J(K)=\omega^2\sum_jo_j^2\lambda_j+\mathcal Q(K)\le\omega^2\max_j\lambda_j+\mathcal Q(K)`$. Number the outputs so that $`\lambda_1`$ is the largest. The derivation of (10) applies in this basis with $`w^TK_{11}w=\lambda_1`$, so the right side of (10) bounds $`J(K)`$.

With $`u=\cos^2\!\theta\,p+\sin^2\!\theta\,\mu`$ we have $`\alpha=u+\sin(2\theta)y`$ and $`\rho=u-\sin(2\theta)y`$, so $`\mathrm{Cov}_j(\alpha,\rho)=\mathrm{Var}_ju-\sin^2(2\theta)\mathrm{Var}_jy`$ and

```math
\mathbb E_jy^2+\mathrm{Cov}_j(\alpha,\rho)=(\mathbb E_jy)^2+\cos^2(2\theta)\mathrm{Var}_jy+\mathrm{Var}_ju\ge0.
```

Keep only $`j=1`$ in Theorem 4 and insert it into (10). Drop the terms with $`\gamma_l\ge0`$ and use $`\Phi_H(k_l)-hy_l^2=\mathcal Q(k_l)`$:

```math
J(K)\le(m-1)C+\sum_lt_lJ_1(k_l)-h\,\mathrm{Var}\,u+h\sin^2(2\theta)\mathrm{Var}\,y\le(m-1)C+F+h\sin^2(2\theta)\mathrm{Var}\,y.
```

Since $`|y_l|\le\frac12(a_l-b_l)\le\frac1{2\nu}`$, $`\mathrm{Var}\,y\le\frac1{4\nu^2}`$. With $`h=\frac12(h_+-h_-)^2`$ the claim follows. ∎

If $`v`$ is an eigenvector of $`H`$, then $`\sin2\theta=0`$ and Theorem 3 gives $`F_m=\mathrm{RHS}_m`$ for all $`m`$. This case was known (see `README.md`).
