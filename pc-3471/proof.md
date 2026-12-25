# The moduli equations and the rod signature of the unbalanced L(n,1) black lens

## 0. Setting and results

Notation is that of the problem entry (from arXiv:2012.00381, Section 2.1). The integer is $`n`$, the real parameters are $`(a,b,u,v,d,p,q)`$, $`h=1-ua-vb`$, the endpoints are $`z_1=0`$, $`z_2=h`$, $`z_3=h+d`$, and

```math
A=b+na,\quad B_0=n+b(u-nv),\quad T=u-np,
```

```math
\Delta=(1-ua)(1-a(u-nv))-Ap+[2nd-ub+(n^2-1)q]B_0 .
```

The four equations are $`E_1=E_2=E_3=E_4=0`$ with

```math
E_1=a-u+ub(v-p)-(d+nq)T,\qquad E_2=b+p-(1-ua)(v-p)+qT,
```

```math
E_3=p\Delta-d(A-B_0T),\qquad E_4=q\Delta+B_0d^2 .
```

"Residue conditions" are the six signs in the entry: $`w_1`$ at $`z_1`$ negative, $`w_2`$ at $`z_1`$ negative, $`w_2`$ at $`z_2`$ positive, $`w_3`$ at $`z_2`$ positive, $`w_3`$ at $`z_3`$ negative, $`w_4`$ at $`z_3`$ positive. "Admissible" means $`h\gt 0`$, $`d\gt 0`$ and the residue conditions. "Full signature" means $`w_1,w_3,w_4\gt 0`$ and $`w_2\lt 0`$ on the whole open rods.

**Theorem 1 (exact form of part (i)).**
(a) If $`F_1=F_1^T`$ then $`E_1=E_2=E_3=E_4=0`$. No sign condition is needed.
(b) Suppose $`h\gt 0`$, $`d\gt 0`$ and $`E_1=E_2=E_3=E_4=0`$. No sign condition is needed. Then either $`F_1=F_1^T`$, or $`n\ne0`$ and

```math
d+nq=0,\qquad u(u-np)=1,\qquad h+pA=0. \tag{X}
```

The proof shows that $`\Delta\ne0`$ follows from the hypotheses of (b). For admissible data even $`\Delta\gt 0`$, because the residue of $`w_3`$ at $`z_2`$ is $`\Delta/(2hd)`$.

**Theorem 2 (signs, symmetric case, any rod list with one horizon).** If $`F_1=F_1^T`$, the residue conditions hold and the mass coefficient is not negative, then the full signature conditions hold. This is proved for every finite list of rods with exactly one horizon rod and arbitrary axis vectors (precise statement in Section 2). For the lens the mass coefficient equals 1.

**Theorem 3 (signs, branch (X)).** Admissible solutions of the four equations on branch (X) satisfy the full signature conditions.

**Theorem 4 (where branch (X) lives).** Branch (X) has no admissible point when $`n^2\le27/4`$, and it has admissible points for every integer $`n`$ with $`n^2\gt 27/4`$. For integers the condition is $`|n|\ge3`$. At every admissible point of it $`F_1\neq F_1^T`$.

**Corollary 5 (answer).**
Part (i). Under the length and residue conditions, symmetry of $`F_1`$ always implies the four equations. The converse is true for $`|n|\le2`$ and false for every $`|n|\ge3`$. It stays false for every $`|n|\ge3`$ when the residue conditions are replaced by the full signature conditions.
Part (ii). The length and residue conditions with the four equations imply $`w_1,w_3,w_4\gt 0`$ and $`w_2\lt 0`$ on the whole open rods, for every integer $`n`$, whether or not $`F_1`$ is symmetric.

*Proof of the corollary.* Theorem 1(b) splits admissible solutions into the symmetric ones and those on (X). Part (ii) is Theorem 2 with Theorem 3. Part (i) is Theorem 1(a) with Theorem 4, and the last sentence of (i) uses Theorem 3. $`\square`$

**What was known before.** All of the following is in the public repository 5d-vacuum-black-holes of J. Brofos (November 2026).
* The note notes/exceptions-nonzero.md has an exact $`n=3`$ point that satisfies the four equations and the six residue signs with $`F_1\ne F_1^T`$. So the bare failure of (i) is known. It also has branch (X), the rational chart used in Section 3, and the range: no admissible points on (X) for $`|n|=1,2`$ and a family for every $`|n|\ge3`$. It states endpoint signs only. In fact its $`n=3`$ point also has the full signature (Remark 3).
* The note notes/inverse-symmetry-lower-gauges.md proves a different exact criterion for symmetry, for arbitrary rod lists. It replaces two of the four equations by two horizon equations. Remark 4 compares it with Theorem 1.
* The note notes/residues.md lists the equivalence of the four equations with symmetry and the interior signs as open.

New here are Theorem 1, Theorem 2, Theorem 3, and the statement that no admissible point of (X) is symmetric. Also new is the proof that every admissible point of (X) has the full signature, so that (i) fails in the full signature form for every $`|n|\ge3`$. The range in Theorem 4 is not new. The proof given here is a single argument for $`0\lt n^2\le27/4`$. The idea to study pairings of rows attached to different rods comes from another note there (notes/general-index-form.md), where it is used to bound the horizon index.

**Convenient basis.** Put $`S=\mathrm{diag}(\sqrt2,1,1)`$ and $`\hat F_1=SF_1S`$. This removes every $`\sqrt2`$ from the formulas. It replaces $`C^{-1}`$ by $`\mathrm{diag}(-2,1,-1)`$, the columns by $`2(x,y)`$, $`w_2`$ by $`2w_2`$, and it does not change symmetry. The checker verifies this exactly.

## 1. Proof of Theorem 1

Let $`Y=8k(k-z_2)(k-z_3)(\hat F_1-\hat F_1^T)`$. It is an antisymmetric matrix of polynomials in $`k`$. Expansion shows that its entries have seven coefficients in all: $`k^2,k,1`$ in entry (12), $`k,1`$ in (13), $`k,1`$ in (23). Write $`Y_{ij}^{(r)}`$ for the coefficient of $`k^r`$, and set

```math
\beta=Y_{13}^{(0)},\quad \gamma=Y_{23}^{(1)},\quad m=d+nq,\quad \sigma=u+(u-nv)m,\quad E_{34}=pB_0d+q(A-B_0T).
```

**Lemma 1.** The following hold as polynomial identities in $`a,b,u,v,d,p,q,n`$.
1. $`Y_{12}^{(2)}=-16E_1`$ and $`Y_{13}^{(1)}=8E_2`$.
2. $`\Delta E_{34}=B_0d\,E_3+(A-B_0T)E_4`$.
3. $`Y_{12}^{(1)}\equiv-16E_{34}`$ modulo $`E_1`$.
4. Modulo the ideal generated by $`E_1,E_2,E_{34}`$:

```math
8E_3\equiv\beta-T\gamma,\qquad 8E_4\equiv\gamma-\sigma\beta,
```

```math
Y_{12}^{(0)}\equiv2(ub-nm)\beta,\qquad Y_{23}^{(0)}\equiv-h\gamma-\sigma\beta,
```

```math
8bE_4\equiv-mB_0\beta,\qquad 8bdE_3\equiv m(A-B_0T)\beta .
```

*Proof.* Items 1 and 2 are direct expansions. For the rest note that $`T`$ does not contain $`a`$, so $`E_1=0`$ is the explicit formula $`a=u-ub(v-p)+mT`$. Substitute it. Each congruence in item 4 becomes an identity "difference $`=cE_2+c'E_{34}`$" between polynomials in $`b,u,v,d,p,q,n`$. The cofactors $`c,c'`$ are in `certificates.json`. For example $`c'=8n`$ in the first one. The checker rebuilds $`\hat F_1`$ from the definitions and expands both sides exactly. $`\square`$

*Proof of (a).* If $`F_1`$ is symmetric then $`Y=0`$. Item 1 gives $`E_1=E_2=0`$, item 3 gives $`E_{34}=0`$, and $`\beta=\gamma=0`$ in item 4 gives $`E_3=E_4=0`$. $`\square`$

*Proof of (b).* First, $`\Delta\neq0`$. Suppose $`\Delta=0`$. Then $`E_4=0`$ reads $`B_0d^2=0`$, so $`B_0=0`$, and $`E_3=0`$ reads $`d(A-B_0T)=0`$, so $`A=0`$. Directly from the definitions,

```math
uA+nh=u(b+na)+n(1-ua-vb)=n+b(u-nv)=B_0. \tag{2}
```

So $`nh=0`$, hence $`n=0`$, and then $`b=A-na=0`$. With $`n=b=0`$ we have $`B_0=A=0`$ and $`h=1-ua`$, so $`\Delta=(1-ua)^2=h^2\gt 0`$, a contradiction.

Since $`\Delta\ne0`$, item 2 gives $`E_{34}=0`$. So all congruences of item 4 are equalities at our point, and

```math
\beta=T\gamma,\qquad \gamma=\sigma\beta,\qquad mB_0\beta=0,\qquad m(A-B_0T)\beta=0. \tag{1}
```

If $`\beta=0`$, then $`\gamma=0`$, and all seven coefficients vanish by items 1, 3, 4. Then $`F_1`$ is symmetric.

Let $`\beta\neq0`$. Then (1) gives $`\gamma\ne0`$ and $`\sigma T=1`$.

*Case $`m\neq0`$.* Then $`B_0=0`$ and $`A=B_0T=0`$. By (2), $`nh=0`$ and $`n=0`$. Then $`b=A=0`$. From $`E_3=E_4=0`$ and $`\Delta\ne0`$ we get $`p=q=0`$. Now $`E_2=0`$ reads $`(1-ua)v=0`$. Here $`1-ua=h\gt 0`$, so $`v=0`$. Further $`T=u`$, $`m=d`$, $`\sigma=u(1+d)`$, and $`E_1=0`$ reads $`a=u(1+d)`$. Hence $`h=1-ua=1-u^2(1+d)=1-\sigma T=0`$, a contradiction.

*Case $`m=0`$.* Then $`nq=-d\ne0`$, so $`n\ne0`$. Now $`\sigma=u`$ and $`\sigma T=1`$ is $`u(u-np)=1`$. In particular $`u\neq0`$ and $`np=u-1/u`$. Multiply $`E_{34}=0`$ by $`n/d`$ and use $`nq=-d`$. This gives $`npB_0=A-B_0T`$, so $`A=B_0(np+T)=uB_0`$. With (2) this is $`A=u(uA+nh)`$, that is $`(1-u^2)A=nuh`$. The right side is not zero, so $`u^2\neq1`$. Therefore $`pA=-(1-u^2)A/(nu)=-h`$. This is (X). $`\square`$

## 2. Proof of Theorem 2

**Setting.** Let $`N\ge2`$, let $`z_1\lt \dots\lt z_N`$, and let rod $`a`$ be $`(z_{a-1},z_a)`$ for $`a=1,\dots,N+1`$ with $`z_0=-\infty`$, $`z_{N+1}=\infty`$. Exactly one rod $`c`$ with $`2\le c\le N`$ is the horizon. All others are axis rods. Let $`L_a`$ be invertible real matrices, $`e_i`$ the unit columns, and $`s_a=e_3^TL_a^{-1}`$. Assume
* $`L_ae_1=e_1`$ for each axis rod (so $`s_ae_1=0`$), $`L_1=I`$, $`s_{N+1}=(0,1,0)`$, and $`s_ce_1=1`$.

With arbitrary real columns $`c_a(z_j)`$ at the endpoints of rod $`a`$ put

```math
X_a(z,k)=L_a\begin{pmatrix}-I_2&c_a(z)\\0&2(k-z)\end{pmatrix}L_a^{-1},\quad P_j=X_j(z_j,k)^{-1}X_{j+1}(z_j,k),\quad C=\mathrm{diag}(-1,1,-1),
```

```math
F_a=-(P_1\cdots P_{a-1})^{-1}C^{-1}(P_a\cdots P_N)^T,\qquad w_a=s_aF_as_a^T .
```

For an axis rod require the residue of $`w_a`$ to be positive at $`z_{a-1}`$ (if $`a\gt 1`$) and negative at $`z_a`$ (if $`a\le N`$). For the horizon require the opposite signs.

The lens is the case $`N=3`$, $`c=2`$. The matrices $`L_1,\dots,L_4`$ of the entry satisfy the assumptions. For any other list an axis rod with vector $`(m_1,m_2)`$ has $`s_a=(0,m_1,m_2)`$, with the convention that the lens rod $`D`$ of vector $`(n,1)`$ has $`s_3=(0,n,1)`$.

**Mass coefficient.** Lemma 2(d) shows $`(F_1)_{11}=1+\mu/k+O(k^{-2})`$ for a real number $`\mu`$, which we call the mass coefficient. For the lens the checker verifies $`\mu=1`$ as an exact identity for all parameters. This is the mass normalization $`M=3\pi/4`$ of the entry. So the hypothesis $`\mu\ge0`$ below holds automatically for the lens.

**Theorem 2.** If $`F_1=F_1^T`$, $`\mu\ge0`$ and the residue conditions hold, then $`w_a\gt 0`$ on every open axis rod and $`w_c\lt 0`$ on the open horizon rod.

**Lemma 2.** (a) $`\det P_j=1`$, and $`P_j`$, $`P_j^{-1}`$ have no pole except a simple one at $`z_j`$, with residue of rank at most one. (b) $`\det F_1=-1`$.
(c) For $`a\lt b`$, as $`k\to\infty`$, $`P_a\cdots P_{b-1}=X_a(z_a,k)^{-1}\,(I+O(1/k))\,X_b(z_{b-1},k)`$.
(d) $`(F_1)_{11}=1+\mu/k+O(k^{-2})`$ for a real $`\mu`$. If $`F_1`$ is symmetric then $`(F_{N+1})_{11}=1-\mu/k+O(k^{-2})`$.
(e) Every $`w_a`$ tends to 0 as $`k\to\infty`$. Symmetry of $`F_1`$ is not needed for this.

*Proof.* Note $`X_a=-I+L_a\binom{c_a}{2(k-z)+1}s_a`$, $`\det X_a=2(k-z)`$, and

```math
X_a(z,k)^{-1}=L_a\begin{pmatrix}-I_2&c_a/(2(k-z))\\0&1/(2(k-z))\end{pmatrix}L_a^{-1},\qquad s_aX_a(z,k)^{-1}=\frac{s_a}{2(k-z)} . \tag{3}
```

(a) Both determinants in $`P_j`$ are $`2(k-z_j)`$, so they cancel. By (3), $`X_a(z,k)^{-1}`$ has a simple pole at $`k=z`$ with residue $`\frac12L_a\binom{c_a}{1}s_a`$, which has rank one. The other factor of $`P_j`$, and of $`P_j^{-1}`$, is a polynomial in $`k`$. So the residue is a product of a rank one matrix and another matrix, and it has rank at most one.
(b) $`\det F_1=\det(-C^{-1})=-\det C=-1`$, where $`\det C=1`$.
(c) In the product, the factors with equal rod index combine to $`X_j(z_{j-1},k)X_j(z_j,k)^{-1}`$ for $`a\lt j\lt b`$. By (3) this is

```math
L_j\begin{pmatrix}I_2&(c_j(z_{j-1})-c_j(z_j))/(2(k-z_j))\\0&(k-z_{j-1})/(k-z_j)\end{pmatrix}L_j^{-1}=I+O(1/k).
```

(d) Put $`P=P_1\cdots P_N`$. For an axis rod $`X_ae_1=-e_1`$. As $`C^{-1}e_1=-e_1`$, we have $`(F_1)_{11}=e_1^TPe_1`$. By (c) and (3), $`e_1^TX_1(z_1)^{-1}=(-1,0,O(1/k))`$, so $`(F_1)_{11}=(-1,0,O(1/k))(I+O(1/k))(-e_1)=1+O(1/k)`$. This is rational in $`k`$, so $`\mu`$ exists.

Now let $`F_1`$ be symmetric. We have $`F_{N+1}=-P^{-1}C^{-1}`$, so $`(F_{N+1})_{11}=(P^{-1})_{11}`$, and

```math
1=P_{11}(P^{-1})_{11}+P_{12}(P^{-1})_{21}+P_{13}(P^{-1})_{31}.
```

By (c), $`P^{-1}e_1=X_{N+1}(z_N)^{-1}(I+O(1/k))X_1(z_1)e_1=-X_{N+1}(z_N)^{-1}(I+O(1/k))e_1`$. The matrix $`X_{N+1}^{-1}`$ is bounded and maps $`e_1`$ to $`-e_1`$. So $`(P^{-1})_{21}`$ and $`(P^{-1})_{31}`$ are $`O(1/k)`$. Since $`s_{N+1}e_3=0`$ we have $`X_{N+1}e_3=-e_3`$, and $`P_{13}=-(-1,0,O(1/k))(I+O(1/k))e_3=O(1/k)`$. In the same way $`P_{21}=O(1/k)`$. Symmetry of $`F_1^T=-PC^{-1}`$ gives $`P_{12}=-P_{21}=O(1/k)`$. So $`(P^{-1})_{11}=(1+O(k^{-2}))/(1+\mu/k+O(k^{-2}))`$, which proves the claim.
(e) Put $`\ell_a=s_a(P_1\cdots P_{a-1})^{-1}`$. For $`a\gt 1`$, by (c) and (3), $`\ell_a=\frac{1}{2(k-z_{a-1})}s_a(I+O(1/k))X_1(z_1,k)`$. In $`X_1`$ only the third column grows, linearly. So $`\ell_a=(O(1/k),O(1/k),O(1))`$. This also holds for $`\ell_1=e_3^T`$. Similarly, for $`a\le N`$, $`r_a=s_aP_a\cdots P_N=\frac{1}{2(k-z_a)}s_a(I+O(1/k))X_{N+1}(z_N,k)`$, where only the second column of $`X_{N+1}`$ grows. So $`r_a=(O(1/k),O(1),O(1/k))`$, and this also holds for $`r_{N+1}=s_{N+1}`$. As $`w_a=-\ell_aC^{-1}r_a^T`$, we get $`w_a=O(1/k)`$. $`\square`$

From now on let $`F_1`$ be symmetric. Then every $`F_a`$ is symmetric, because

```math
F_{a}=(P_b\cdots P_{a-1})^{-1}F_b\,(P_b\cdots P_{a-1})^{-T}\qquad(b\lt a). \tag{4}
```

**Lemma 3 (residues of all $`F_a`$).** Let $`1\le a\le N+1`$ and $`1\le j\le N`$. The rod $`a`$ may be an axis rod or the horizon. The residue of $`F_a`$ at $`z_j`$ is $`\rho\,\zeta\zeta^T`$ with a real column $`\zeta\ne0`$ and a real number $`\rho\neq0`$ of the following sign.
* If $`j\le a-1`$, then $`\rho\gt 0`$ when rod $`j+1`$ is an axis rod, and $`\rho\lt 0`$ when rod $`j+1`$ is the horizon.
* If $`j\ge a`$, then $`\rho\lt 0`$ when rod $`j`$ is an axis rod, and $`\rho\gt 0`$ when rod $`j`$ is the horizon.

Consequently, for every rod $`a`$,

```math
\mathrm{res}_{z_j}w_a=\rho\,(s_a\zeta)^2\ \text{ is zero or has the sign of }\rho. \tag{4a}
```

*Proof.* Let $`j\le a-1`$. The product $`(P_1\cdots P_{j})^{-1}`$ in $`F_{j+1}`$ has at $`z_j`$ only the pole of $`P_j^{-1}`$, and the other factor of $`F_{j+1}`$ is regular there. So the residue of $`F_{j+1}`$ at $`z_j`$ is symmetric of rank at most one. It has the form $`\rho\,\eta\eta^T`$, and $`s_{j+1}(\rho\eta\eta^T)s_{j+1}^T`$ is the residue of $`w_{j+1}`$ at its left endpoint. The residue conditions say that it is not zero and fix its sign. So $`\eta\ne0`$, and $`\rho\neq0`$ has that sign. By (4), $`F_a=MF_{j+1}M^T`$ with $`M=(P_{j+1}\cdots P_{a-1})^{-1}`$. This $`M`$ is regular at $`z_j`$ and has determinant 1. So the residue of $`F_a`$ at $`z_j`$ is $`\rho\,(M\eta)(M\eta)^T`$ with $`M\eta\neq0`$. For $`j\ge a`$ the same argument applies to $`F_j`$, whose only singular factor at $`z_j`$ is $`P_j^T`$, with $`M=P_a\cdots P_{j-1}`$. Finally $`w_a=s_aF_as_a^T`$ gives (4a). $`\square`$

**Step 1. Axis rods left of the horizon.** Define positive numbers $`U_j`$ ($`j\lt c`$) and $`H`$ by: the residue of $`w_j`$ at $`z_j`$ is $`-U_j/2`$ and the residue of $`w_c`$ at $`z_c`$ is $`H/2`$. For $`c\lt j\le N`$ let $`-U_j/2`$ again be the residue of $`w_j`$ at $`z_j`$. By Lemma 3 the residue of $`F_j`$ at $`z_j`$ is $`-\frac{U_j}2\eta_j\eta_j^T`$ (for $`j=c`$, $`\frac H2\eta_c\eta_c^T`$) with the normalization $`s_j\eta_j=1`$. Put $`y_j=(P_1\cdots P_{j-1})(z_j)\,\eta_j`$. By (4) the residue of $`F_1`$ at $`z_j`$ is $`-\frac{U_j}2y_jy_j^T`$ (for $`j=c`$, $`\frac H2y_cy_c^T`$), and $`\ell_j(z_j)y_j=1`$. Let $`\tau_j=e_1^Ty_j`$ and, for $`a\le j`$, $`\alpha_{aj}=\ell_a(z_j)y_j`$. This is well defined, because $`\ell_a`$ has poles only at $`z_1,\dots,z_{a-1}`$. Note $`\alpha_{aa}=1`$.

Consider $`K_a=\ell_aF_1e_1`$. Since $`F_1=F_1^T=-P_1\cdots P_NC^{-1}`$ and $`C^{-1}e_1=-e_1`$,

```math
K_a=s_aP_a\cdots P_Ne_1. \tag{5}
```

If neither rod $`j`$ nor rod $`j+1`$ is the horizon, then $`P_je_1=e_1`$, because $`X e_1=-e_1`$ for axis rods.

* *Rods right of the horizon.* For $`c\lt j\le N`$, (5) gives $`K_j=s_je_1=0`$. The residue of $`K_j`$ at $`z_j`$ is $`-\frac{U_j}2\cdot1\cdot\tau_j`$. So $`\tau_j=0`$ for $`j\gt c`$.
* *The horizon.* By (3), $`K_c=s_cP_ce_1=\frac{1}{2(k-z_c)}s_cX_{c+1}(z_c,k)e_1=-\frac{1}{2(k-z_c)}`$. The residue is $`\frac H2\tau_c`$. So $`\tau_c=-1/H`$.
* *Rods left of the horizon.* Let $`a\lt c`$. By (5) and Lemma 2(c), $`K_a=\frac{1}{2(k-z_a)}s_a(I+O(1/k))X_{N+1}(z_N,k)e_1=-\frac{1}{2(k-z_a)}(s_ae_1+O(1/k))=O(k^{-2})`$. By (5) its poles are among $`z_a,\dots,z_N`$, and they are simple, so its residues add up to zero. The residue at $`z_j`$ is $`-\frac{U_j}2\alpha_{aj}\tau_j`$, or $`\frac H2\alpha_{ac}\tau_c=-\frac12\alpha_{ac}`$ at $`z_c`$, and zero for $`j\gt c`$. Hence

```math
\alpha_{ac}=-\sum_{j=a}^{c-1}U_j\tau_j\alpha_{aj}. \tag{6}
```

* *The (11) entry.* By Lemma 2(d) the residues of $`(F_1)_{11}`$ add up to $`\mu`$. They are $`-\frac{U_j}2\tau_j^2`$ for $`j\lt c`$, $`\frac H2\tau_c^2=\frac1{2H}`$ at $`z_c`$, and zero for $`j\gt c`$. Hence

```math
\sum_{j\lt c}U_j\tau_j^2=\frac1H-2\mu . \tag{7}
```

Let $`S_a=\sum_{j=a}^{c-1}U_j\alpha_{aj}^2`$. Then $`S_a\ge U_a\gt 0`$. By (6), the Cauchy–Schwarz inequality and (7),

```math
H\alpha_{ac}^2\le H\Big(\frac1H-2\mu\Big)S_a=(1-2\mu H)S_a\le S_a. \tag{8}
```

By Lemma 2(e) and since all poles are simple, $`w_a`$ is the sum of its polar parts. Here $`w_a=\ell_aF_1\ell_a^T`$ has the residue $`-\frac{U_j}2\alpha_{aj}^2`$ at $`z_j`$ for $`a\le j\lt c`$ and $`\frac H2\alpha_{ac}^2`$ at $`z_c`$. Take $`k`$ in the open rod $`a`$. By (4a) the poles $`z_j`$ with $`j\lt a`$ contribute terms $`\ge0`$, because rods $`j+1\le a`$ are axis rods and $`k\gt z_j`$. The poles $`z_j`$ with $`j\gt c`$ also contribute terms $`\ge0`$, because rod $`j`$ is an axis rod and $`k\lt z_j`$. Therefore

```math
2w_a(k)\ \ge\ \sum_{j=a}^{c-1}\frac{U_j\alpha_{aj}^2}{z_j-k}-\frac{H\alpha_{ac}^2}{z_c-k}\ \gt \ \frac{S_a-H\alpha_{ac}^2}{z_c-k}\ \ge\ 0 .
```

The strict inequality holds because $`0\lt z_j-k\lt z_c-k`$ and $`S_a\gt 0`$.

**Step 2. Axis rods right of the horizon.** The argument is the same, read from the right end. Let $`G=F_{N+1}=-(P_1\cdots P_N)^{-1}C^{-1}`$, $`r_a=s_aP_a\cdots P_N`$ (so $`r_{N+1}=s_{N+1}`$). Then $`w_a=r_aGr_a^T`$. For $`j\neq c-1`$ let $`V_j/2\gt 0`$ be the residue of $`w_{j+1}`$ at $`z_j`$, and let $`-H_-/2\lt 0`$ be the residue of $`w_c`$ at $`z_{c-1}`$. As before the residue of $`G`$ at $`z_j`$ is $`\frac{V_j}2y'_jy_j'^T`$, or $`-\frac{H_-}2y'_{c-1}y_{c-1}'^T`$, with $`r_{j+1}(z_j)y'_j=1`$. Let $`\tau'_j=e_1^Ty'_j`$ and $`\alpha'_{aj}=r_a(z_j)y'_j`$ for $`j\le a-1`$. Directly from the definition of $`G`$,

```math
K'_a:=r_aGe_1=-s_a(P_1\cdots P_{a-1})^{-1}C^{-1}e_1=s_a(P_1\cdots P_{a-1})^{-1}e_1 .
```

* For $`j+1\lt c`$: $`K'_{j+1}=s_{j+1}e_1=0`$, so $`\tau'_j=0`$.
* For the horizon: $`K'_c=s_cP_{c-1}^{-1}e_1=s_cX_c(z_{c-1})^{-1}X_{c-1}(z_{c-1})e_1=-\frac1{2(k-z_{c-1})}`$, so $`\tau'_{c-1}=1/H_-`$.
* For $`a\gt c`$: Lemma 2(c) and (3) give $`K'_a=\frac1{2(k-z_{a-1})}s_a(I+O(1/k))X_1(z_1,k)e_1=O(k^{-2})`$. So the residues add up to zero: $`\alpha'_{a,c-1}=\sum_{j=c}^{a-1}V_j\tau'_j\alpha'_{aj}`$.
* The residues of $`G_{11}`$ add up to $`-\mu`$ by Lemma 2(d): $`\sum_{j\ge c}V_j\tau_j'^2=\frac1{H_-}-2\mu`$.

So $`H_-\alpha_{a,c-1}'^2\le S'_a:=\sum_{j=c}^{a-1}V_j\alpha_{aj}'^2`$, and $`S'_a\ge V_{a-1}\gt 0`$. For $`k`$ in the open rod $`a\gt c`$ the poles $`z_j`$ with $`j\ge a`$ and those with $`j\lt c-1`$ contribute terms $`\ge0`$ by (4a). For $`c\le j\le a-1`$ we have $`0\lt k-z_j\lt k-z_{c-1}`$. Hence

```math
2w_a(k)\ge\sum_{j=c}^{a-1}\frac{V_j\alpha_{aj}'^2}{k-z_j}-\frac{H_-\alpha_{a,c-1}'^2}{k-z_{c-1}}\gt \frac{S'_a-H_-\alpha_{a,c-1}'^2}{k-z_{c-1}}\ge0 .
```

**Step 3. The horizon rod.** On $`(z_{c-1},z_c)`$ the matrix $`F_1`$ has no pole and determinant $`-1`$. So its signature is constant there. By Lemma 3 with $`a=1`$, the residue of $`F_1`$ at $`z_{c-1}`$ is $`-\frac{U_{c-1}}2y_{c-1}y_{c-1}^T`$, of rank one and negative. So for $`k\downarrow z_{c-1}`$ one eigenvalue of $`F_1`$ tends to $`-\infty`$.

From $`F_1=-P_1\cdots P_NC^{-1}`$ we get $`F_1^{-1}=-C(P_1\cdots P_N)^{-1}=CF_{N+1}C`$. By Lemma 3 with $`a=N+1`$, the residue of $`F_{N+1}`$ at $`z_{c-1}`$ is $`-\frac{H_-}2y'y'^T`$ with $`y'=y'_{c-1}\ne0`$, of rank one and negative. So one eigenvalue of $`F_1^{-1}`$ also tends to $`-\infty`$, which means that an eigenvalue of $`F_1`$ tends to 0 from below. This is a second negative eigenvalue. As $`\det F_1=-1\lt 0`$, the third eigenvalue is negative too. So $`F_1`$ is negative definite on the whole open rod. There $`w_c=\ell_cF_1\ell_c^T`$ with $`\ell_c=s_c(P_1\cdots P_{c-1})^{-1}`$ finite and nonzero, so $`w_c\lt 0`$. $`\square`$

**Exact check of the sum rules for the lens.** The proof above is by hand. For the lens ($`N=3`$, $`c=2`$) its central ingredients are also polynomial identities in all parameters, without any assumption, and the checker expands them exactly.
* The residues of $`F_1`$ and $`F_4`$ at $`z_1,z_2,z_3`$ have rank at most one.
* $`(F_1)_{11}`$ and $`(F_1)_{13}`$ have no pole at $`z_3`$, and $`(F_1)_{13}`$, $`(F_1)_{31}`$, $`(F_4)_{12}`$, $`(F_4)_{21}`$ are $`O(k^{-2})`$. This is rule (6) for $`a=1`$ and its mirror for $`a=4`$.
* $`(F_1)_{11}=1+1/k+O(k^{-2})`$ and $`(F_4)_{11}=1-1/k+O(k^{-2})`$. This is the mass term in rule (7) and its mirror.
* $`\mathrm{res}_{z_2}w_2\cdot\mathrm{res}_{z_2}(F_1)_{11}=\frac14+R`$ and $`\mathrm{res}_{z_1}w_2\cdot\mathrm{res}_{z_1}(F_4)_{11}=\frac14+R'`$, where $`R`$ is linear in the entries of $`F_1-F_1^T`$ and $`R'`$ is linear in those of $`F_4-F_4^T`$. If $`F_1`$ is symmetric then $`R=R'=0`$, which is $`\tau_c=-1/H`$ and its mirror.

For symmetric admissible lens data (7) gives $`U_1\tau_1^2=1/H-2`$, so $`2\,\mathrm{res}_{z_2}w_2=H\le\frac12`$, and in the same way $`H_-\le\frac12`$. The checker confirms both bounds exactly at 36 static points, where equality holds in some cases, and in floating point at 300 further solutions.

## 3. Proof of Theorem 3

**The chart.** Let an admissible solution on (X) be given. The residue formulas used below are rational identities on (X) and are verified exactly by the checker. Put

```math
W=u^2,\quad w=1-W,\quad \nu=\frac hw,\quad B=-\frac{ub}n,\quad Q=W\nu,\quad L=h+d .
```

First, $`w\ne0`$ because $`(1-u^2)A=nuh\neq0`$ was shown in Section 1. So $`A=nu\nu`$, and $`B_0=A/u=n\nu`$. Then

```math
a=\frac{A-b}n=u\nu+\frac Bu,\quad ua=Q+B,\quad vb=1-h-ua=1-\nu-B,\quad p=\frac{W-1}{nu},\quad q=-\frac dn .
```

This division by $`u`$ and $`n`$ is allowed. Next we need $`b\neq0`$. For all parameters the checker gives the numerator of $`w_4`$ at $`z_3`$, and with $`d+nq=0`$ it reduces to

```math
2\,\mathrm{res}_{z_3}w_4=\frac{bqu}{dL}=-\frac{ub}{nL}=\frac BL . \tag{9a}
```

The residue condition gives $`B\gt 0`$. So $`b\ne0`$ and $`v=(1-\nu-B)/b`$. All data are now rational functions of $`(u,n,\nu,B)`$ and $`d`$. Solving $`E_2=0`$ for $`d`$ (with $`T=1/u`$ and $`q=-d/n`$) gives

```math
d=(1-Q)\Big(\frac{W(1-\nu)}B-2\Big)-(n^2-1)B. \tag{10}
```

Conversely, with (10) all of $`E_1,\dots,E_4`$ vanish identically and $`\Delta=n^2\nu d`$. The remaining residues used here are

```math
2\,\mathrm{res}_{z_2}w_3=\frac{n^2}w,\qquad 2\,\mathrm{res}_{z_1}w_1=-\frac{(1-Q)(Bw+WL)}{QwL}. \tag{9b}
```

The first one gives $`w\gt 0`$, so $`0\lt W\lt 1`$. Then $`\nu=h/w\gt 0`$ and $`Q\gt 0`$. The second one gives $`Q\lt 1`$. As $`d\gt 0`$, $`B\gt 0`$, $`Q\lt 1`$ and $`n^2\geq1`$, (10) forces $`W(1-\nu)/B\gt 2`$. So $`0\lt \nu\lt 1`$, and with

```math
D=1-\nu\in(0,1),\qquad e=\frac B{WD}\in(0,\tfrac12)
```

we can write $`d=(1-Q)(1-2e)/e-(n^2-1)eWD`$.

The sums of the doubled residues of $`w_1,\dots,w_4`$ are $`-1`$, $`(u^2-v^2)/2`$, $`n^2-1`$, $`1`$. These are twice the leading coefficients of the numerators, and they hold for all parameters. By Lemma 2(e), whose proof does not use symmetry, each $`w_i`$ is the sum of its three polar parts.

**Rod L.** Let $`g(k)=2w_1(k)\,k(k-z_2)(k-z_3)`$. This is a quadratic with leading coefficient $`-1`$. It has $`g(0)=2\,\mathrm{res}_{z_1}w_1\cdot z_2z_3\lt 0`$. Its derivative at 0 is

```math
g'(0)=h+(1-Q-B)+d\gt 0,
```

because $`B\lt \frac12W(1-\nu)\lt 1-W\nu=1-Q`$. So for $`k\lt 0`$, $`g(k)=-k^2+g'(0)k+g(0)\lt 0`$. The product $`k(k-z_2)(k-z_3)`$ is negative there, so $`w_1\gt 0`$.

**Rod D.** Write $`2w_3=\frac{\lambda}{k-z_2}+\frac{\epsilon}{k-z_1}+\frac{U}{z_3-k}`$. The residue conditions give $`\lambda,U\gt 0`$, and $`\lambda+\epsilon-U=n^2-1\ge0`$. So $`\lambda+\epsilon\gt 0`$. For $`k\in(z_2,z_3)`$: if $`\epsilon\ge0`$ all terms are nonnegative and two are positive. If $`\epsilon\lt 0`$ then $`\frac{\epsilon}{k-z_1}\gt \frac{\epsilon}{k-z_2}`$, so $`2w_3\gt \frac{\lambda+\epsilon}{k-z_2}\gt 0`$.

**Rod R.** The doubled residues of $`w_4`$ at $`z_1,z_2,z_3`$ are $`-\kappa=-\frac{Bw+WL}{wL}\lt 0`$, $`\frac1w\gt 0`$, $`\frac BL\gt 0`$, with sum 1. Let $`k\gt z_3`$. If $`\kappa\le\frac1w`$ then $`\frac1{w(k-z_2)}\gt \frac{\kappa}{k-z_1}`$ and $`w_4\gt 0`$. If $`\kappa\gt \frac1w`$ then

```math
2w_4\gt \frac{B/L}{k-z_3}+\frac{1/w-\kappa}{k-z_2}\ge\frac{B/L+1/w-\kappa}{k-z_3}=\frac1{k-z_3}\gt 0 .
```

**Rod H.** Let the doubled residues of $`w_2`$ be $`-R_1,R_2,R_3`$ at $`z_1,z_2,z_3`$. The residue conditions give $`R_1,R_2\gt 0`$. On $`(z_1,z_2)`$

```math
2w_2=-\frac{R_1}{k-z_1}-\frac{R_2}{z_2-k}-\frac{R_3}{z_3-k},
```

so it is enough to show $`R_3\gt 0`$. The exact formula is

```math
R_3=-\frac{(Wd+w)J}{2Bn^2WdL},
```

```math
\frac J{WD}=(n^2-1)BeW+e(1+W-2WQ)-(1+\nu-2Q)-d(1-2eW).
```

By $`d\gt 0`$ and (10), $`(n^2-1)Be\lt (1-Q)(1-2e)`$. Also $`d(1-2eW)\gt 0`$. So $`J/(WD)\lt -\Lambda(e)`$ with

```math
\Lambda(e)=(1+\nu-2Q)-e(1+W-2WQ)-(1-Q)(1-2e)W .
```

$`\Lambda`$ is affine in $`e`$, with $`\Lambda(0)=w+\nu w^2\gt 0`$ and $`\Lambda(\frac12)=\frac12w(1+2\nu w)\gt 0`$. So $`\Lambda\gt 0`$ on $`[0,\frac12]`$, $`J\lt 0`$ and $`R_3\gt 0`$. $`\square`$

## 4. Proof of Theorem 4

We use the chart of Section 3 and set $`s=(1-e)^2`$, $`X=n^2e^2`$, $`y=W(X-s)`$, $`U=Dy/w`$. In these variables $`d\,e=w(1-2e)-Dy`$, so $`d\gt 0`$ is equivalent to

```math
U\lt 1-2e. \tag{11}
```

The remaining exact formula is $`2\,\mathrm{res}_{z_2}w_2=-\Phi/(2e^3n^2W\nu d)`$, where

```math
\frac{\Phi}w=se-y(1-2e-U)+D^2y-Ue(1-e)+w\big[s(2-2e-D)-U(2-2e+e^2)\big]. \tag{12}
```

So the residue condition on $`w_2`$ at $`z_2`$ is $`\Phi\lt 0`$.

**No admissible points for $`n^2\le27/4`$.** We show $`\Phi\gt 0`$ when (11) holds and $`n\neq0`$, $`n^2\le\frac{27}4`$. (For $`n=0`$ there is no branch (X).) From

```math
4(1-e)^3-27e^2(1-2e)=(2-5e)^2(1+2e)\ge0
```

we get $`X(1-2e)\le(1-e)^3`$, that is

```math
y\le y_{\max}:=\frac{(1-w)se}{1-2e}. \tag{13}
```

*Case $`y\lt 0`$.* Then $`U\lt 0`$. In (12) the terms $`se`$, $`-y(1-2e-U)`$ (here $`1-2e-U\gt 0`$), $`-Ue(1-e)`$ and $`ws(2-2e-D)`$ are positive, where $`2-2e\gt 1\gt D`$. The two terms left are $`D^2y-wU(2-2e+e^2)=D|y|(2-2e+e^2-D)\gt 0`$, because $`2-2e+e^2=1+(1-e)^2\gt 1\gt D`$. So $`\Phi\gt 0`$.

*Case $`y\ge0`$.* Then $`0\le U\lt 1-2e`$. In (12) use $`D^2y=DwU`$, and replace $`y`$ in the term $`-y(1-2e-U)`$ by $`y_{\max}`$. This does not increase the right side. With

```math
se-y_{\max}(1-2e-U)=wse+\frac{(1-w)seU}{1-2e},\qquad \frac{se}{1-2e}-e(1-e)=\frac{e^2(1-e)}{1-2e}
```

we obtain after division by $`w`$

```math
\frac{\Phi}{w^2}\ge s(2-e-D)+DU-U\Big(2-2e+e^2+\frac{se}{1-2e}\Big)+\frac Uw\cdot\frac{e^2(1-e)}{1-2e}.
```

By (13), $`U=Dy/w\le D\big(\frac1w-1\big)\frac{se}{1-2e}`$, so $`\frac1w\ge1+\frac{U(1-2e)}{Dse}`$. Insert this in the last term. Since $`\frac{se-e^2(1-e)}{1-2e}=e(1-e)`$, we get

```math
\frac{\Phi}{w^2}\ \ge\ (2-e-D)(s-U)+\frac{U^2e}{D(1-e)}\ \gt \ 0,
```

because $`D\lt 1\lt 2-e`$ and $`U\lt 1-2e\lt (1-e)^2=s`$. So $`\Phi\gt 0`$ in both cases, and no admissible point exists.

**Admissible points for every $`n^2\gt 27/4`$.** Integers with this property have $`n^2\ge9`$. Take

```math
u=\tfrac{39}{40},\qquad e=\tfrac25,\qquad D=\tfrac1{100n^2}. \tag{14}
```

All parameters are then rational numbers. Write $`n^2=9+r`$. The quantities $`h`$, $`d`$ and the six residues (with the required sign) are quotients of two polynomials in $`r`$ with all coefficients of one sign and nonzero constant terms. The checker expands them exactly. So all of them are positive for all $`r\ge0`$. For $`n=3`$ the point is

```math
(a,b,u,v,d,p,q)=\Big(\tfrac{19487}{20000},-\tfrac{13}{10000},\tfrac{39}{40},-\tfrac{2479}{4680},\tfrac{34937}{1600000},-\tfrac{79}{4680},-\tfrac{34937}{4800000}\Big),\quad h=\tfrac{71021}{1440000}.
```

**$`F_1`$ is never symmetric there.** On the chart the coefficient $`\beta`$ of Section 1 is

```math
\beta=-\frac{8D^2W^3w}{B^2nu^3}\,\theta,\qquad \theta=wt(t-De)+De(1-e)\,[\,t(1-w)+we\,],\qquad t=1-e-U .
```

By (11), $`t\gt e\gt De\gt 0`$. So $`\theta\gt 0`$, $`\beta\ne0`$, and $`F_1\neq F_1^T`$ at every admissible point of (X). $`\square`$

## 5. Remarks

1. The exact replacement of the conjectured equivalence is this. For admissible data, $`F_1=F_1^T`$ if and only if the four equations hold and (X) fails. This combines Theorem 1 with the last part of Theorem 4.
2. Points on (X) are not black hole solutions, because the integrability condition $`F_1=F_1^T`$ fails there. They are counterexamples to the algebraic statement. The four equations alone therefore do not guarantee a vacuum solution for $`|n|\ge3`$, and symmetry of $`F_1`$ has to be imposed separately.
3. The full signature version of the conjecture is not true either for $`|n|\ge3`$, by Theorem 3 and Theorem 4. The public $`n=3`$ point of J. Brofos also has the full signature. That note states the endpoint signs only. The checker verifies the whole-rod signs of this point exactly.
4. *Comparison with the public lower-gauge criterion.* The same repository (notes/inverse-symmetry-lower-gauges.md) proves another exact criterion for symmetry, for arbitrary rod lists with normalized exterior potentials and zero potentials at the lower ends of the finite rods. There, symmetry holds if and only if on every finite rod, the horizon included, two entries of the residue of $`L_a^{-1}F_aL_a^{-T}`$ at the lower end vanish, namely the entries (3,1) and (3,2). For the lens these are four equations, two for rod $`D`$ and two for rod $`H`$. The checker shows that, after clearing denominators, the two for rod $`D`$ are exactly $`-8E_3=0`$ and $`-8E_4=0`$. The two for rod $`H`$ are different from $`E_1=0`$ and $`E_2=0`$. By Lemma 1 the latter are the conditions that the leading coefficients of $`Y`$ at large $`k`$ vanish. At the $`n=3`$ point of Section 4 all four $`E_i`$ vanish, while both horizon equations fail. So the public criterion repairs the equivalence by replacing two of the four equations. Theorem 1 keeps the four equations of the problem and says exactly when they are not enough. Neither statement contains the other.
5. Conical balance is not used anywhere, and nothing is claimed about it. Several horizons are not covered by Theorem 2. The place where the proof uses a single horizon is the use of (6) and (7), where only one residue of positive sign occurs.
