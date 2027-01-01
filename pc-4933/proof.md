# The constraint group is the Pontryagin dual of the planon quotient

## 0. Statement

Notation. $`T\cong\mathbb Z^3`$ is the translation group, written multiplicatively. $`n\ge 1`$ kills all sectors. $`R=\mathbb Z_n[T]`$. A hat denotes $`\hat X=\mathrm{Hom}(X,\mathbb Z_n)`$ for a group $`X`$ killed by $`n`$. This is the Pontryagin dual of $`X`$, and it is an exact functor because $`\mathbb Z_n`$ is self-injective. For a Laurent polynomial $`r`$, $`[r]_0`$ is its coefficient at the identity of $`T`$. $`S^1=\sum_aS_a`$, so $`\mathcal W_1=S/S^1`$.

**Planon-modular data.** $`S`$ is a finitely generated $`R`$-module.

- (P0) $`S`$ has no nonzero finite submodule. This is the absence of fully mobile sectors: the translates of $`x`$ span a finite group exactly when a finite-index subgroup of $`T`$ fixes $`x`$.
- (P1) An orientation $`a`$ is a rank-2 subgroup $`T^a\subset T`$ with $`T/T^a`$ torsion free. $`S_a`$ is the set of $`x\in S`$ fixed by some finite-index subgroup of $`T^a`$. It is a submodule. $`A`$ is the set of $`a`$ with $`S_a\ne0`$.
- (P2) For $`a\in A`$ there is a bilinear form $`\langle\cdot,\cdot\rangle_a:S_a\times S\to\mathbb Z_n`$ with $`\langle tp,tx\rangle_a=\langle p,x\rangle_a`$ for $`t\in T`$. It is local: if $`t\notin T^a`$, then $`\langle t^kp,x\rangle_a=0`$ for all $`|k|`$ large enough.
- (P3) $`K_a=\{x:\langle S_a,x\rangle_a=0\}`$, $`Q_a=S/K_a`$, $`Q=\bigoplus_aQ_a`$, and $`\pi=(\pi_a):S\to Q`$ is injective (planon-modularity).

These are the data of arXiv 2412.14320, Sec. II and Def. A.12. The symmetry of the forms is not needed here. The form descends to $`S_a\times Q_a`$. Reversing the normal of orientation $`a`$ changes the sign of $`\langle\cdot,\cdot\rangle_a`$ and changes none of $`S_a,K_a,Q_a,C,\mathcal W_1`$.

**The constraint.** Take $`g\in T`$ outside all $`T^a`$ and $`N\ge1`$, and put $`u=g^N-1`$. Orient all forms with normals that have positive component along $`g`$. For $`p=\sum_ap_a\in S^1`$ and $`x\in S`$ define the finite sum

```math
b_N(p,x)=\sum_a\sum_{k\in\mathbb Z}\langle g^{kN}p_a,x\rangle_a .
```

It is the phase seen by $`x`$ when the periodic stack $`\{g^{kN}p\}_k`$ of planons is moved around it.

> **(D)** For $`p\in S^1`$: $`b_N(p,x)=0`$ for all $`x\in S`$ if and only if $`p\in uS`$.

In words: a periodic stack of planon composites detects nothing exactly when it telescopes, $`p=g^Ny-y`$, so that the stack is no excitation at all.

**Theorem 1.** Let (P0) to (P3) hold. Then $`C`$ and $`\mathcal W_1`$ are finite. Choose $`g\notin\bigcup_aT^a`$ and $`N`$ such that $`g^N`$ acts trivially on $`C`$ and $`\mathcal W_1`$. If (D) holds for this $`(g,N)`$, then

```math
\chi:\mathcal W_1\to\mathrm{Hom}(C,\mathbb Z_n),\qquad \chi_x(q)=\sum_a\sum_{k}\langle g^{kN}(ux)_a,q_a\rangle_a
```

is an isomorphism, where $`ux=\sum_a(ux)_a`$ with $`(ux)_a\in S_a`$. Hence $`C\cong\mathcal W_1`$ as abelian groups.

**Theorem 2.** (D) holds for every $`g\notin\bigcup_aT^a`$ and every $`N\ge1`$ if the system obeys the excitation-detector principle, as made precise in Section 3.

**Theorem 3 (Pauli codes, no physical input).** Let $`H`$ be a translation-invariant Pauli stabilizer Hamiltonian in three dimensions with any finite abelian on-site Pauli group and a unique ground state in infinite space. Suppose it has no nontrivial fully mobile sectors and is planon-modular. Then (D) holds, and $`\mathrm{Hom}(C,\mathbb Q/\mathbb Z)\cong\mathcal W_1`$.

**Proposition 4 (the constraint is needed).** For every $`n\ge2`$ there are data with (P0) to (P3) and $`C\cong\mathbb Z_n^2`$, $`\mathcal W_1\cong\mathbb Z_n`$. They violate (D), so by Theorem 2 no system that obeys the excitation-detector principle has these data.

**What is assumed for a general Hamiltonian.** The result is unconditional for Pauli stabilizer Hamiltonians and conditional for all others. Theorem 1 alone says little, because (D) is an equivalence that is close to the duality itself. The content is in Theorems 2 and 3, that is in Lemmas 5 and 6, which derive (D). For a general gapped Hamiltonian, sectors and braiding are defined only at the physical level, so some constraint must be taken from physics. The constraint used is (D). It follows from either of two standard ones.

- The excitation-detector principle (Theorem 2). It was proposed for general gapped matter in arXiv 2506.21773, Sec. 3, where the general discussion is called heuristic. It is a conjectured principle there and not a theorem. In the same way arXiv 2610.40596 states as Conjecture 1.1 that a braided fusion theory is physical if and only if it is nondegenerate.
- Modularity in two dimensions. Periodic boundary conditions along $`g^N`$ make the system two-dimensional. Its point-like sectors are those of $`S`$ modulo transport around the circle, which is the group $`S/uS`$. Suppose that it is an anyon theory with a nondegenerate bilinear braiding $`b`$ which on planons is the periodised braiding $`b_N`$. Then (D) holds. Indeed $`p\in uS`$ has zero class, so $`b_N(p,\cdot)=0`$. Conversely $`b_N(p,S)=0`$ means that the class of $`p`$ is transparent, so it is zero and $`p\in uS`$. This is needed for one $`(g,N)`$ as in Theorem 1 only.

For Pauli codes neither is assumed. Both the duality and (D) are proved.

## 1. Elementary facts

**Lemma 1.** Let (P0) to (P3) hold.

(a) If $`x\in S`$ is fixed by some $`t\notin T^a`$, then $`\pi_a(x)=0`$.
(b) $`\pi_b(S_a)=0`$ for $`b\neq a`$, and $`\pi_a`$ is injective on $`S_a`$. So $`S_a\subset Q_a`$, the sum $`S^1=\bigoplus_aS_a`$ is direct, and $`A`$ is finite.
(c) For $`g\notin T^a`$ and $`N\ge1`$, $`g^N-1`$ is injective on $`Q_a`$. If $`g\notin\bigcup_aT^a`$, then $`u`$ is injective on $`Q`$ and on $`S`$.
(d) $`Q_a/S_a`$, $`C`$ and $`\mathcal W_1`$ are finite, and $`|C|\,|\mathcal W_1|=\prod_a|Q_a/S_a|`$.

*Proof.* (a) For $`p\in S_a`$ and all $`k`$, $`\langle p,x\rangle_a=\langle p,t^kx\rangle_a=\langle t^{-k}p,x\rangle_a`$, which is $`0`$ for large $`k`$.

(b) Let $`p\in S_a`$ and $`b\ne a`$. Two distinct planes $`T^a\neq T^b`$ meet in rank at most 1, so a finite-index subgroup of $`T^a`$ that fixes $`p`$ contains an element outside $`T^b`$. By (a), $`\pi_b(p)=0`$. If also $`\pi_a(p)=0`$, then $`\pi(p)=0`$ and $`p=0`$. If $`\sum_ap_a=0`$, apply $`\pi_a`$ to get $`\pi_a(p_a)=0`$, so $`p_a=0`$. An infinite set $`A`$ would give an infinite strictly increasing chain of submodules $`S_{a_1}\subset S_{a_1}\oplus S_{a_2}\subset\cdots`$ in the Noetherian module $`S`$, which is impossible.

(c) Let $`q=\pi_a(x)`$ and $`g^Nq=q`$. Then $`\langle p,x\rangle_a=\langle p,g^{kN}x\rangle_a=\langle g^{-kN}p,x\rangle_a`$ for all $`k`$ and $`p\in S_a`$. Here $`g^{N}\notin T^a`$ because $`T/T^a`$ is torsion free. By locality the value is $`0`$, so $`q=0`$. The rest follows from the injectivity of $`\pi`$.

(d) $`S_a`$ is finitely generated, so a finite-index subgroup $`T_a\subset T^a`$ fixes all of $`S_a`$. By invariance of the form $`T_a`$ fixes $`Q_a`$. For $`b\in A`$, $`b\neq a`$, choose $`t_b\in T_b\setminus T^a`$, and let $`r=\prod_{b\ne a}(t_b-1)`$ (so $`r=1`$ if $`A=\{a\}`$). Let $`x\in S`$. Then $`\pi_b(rx)=0`$ for $`b\neq a`$, because $`T_b`$ fixes $`Q_b`$. So $`\pi(rx)=r\pi_a(x)\in Q_a`$ is fixed by $`T_a`$. Since $`\pi`$ is injective, $`T_a`$ fixes $`rx`$, so $`rx\in S_a`$. Hence $`rQ_a\subset S_a`$. Thus $`Q_a/S_a`$ is a finitely generated $`\mathbb Z_n[T/T_a]`$-module killed by $`r`$. Choose $`s\in T`$ that generates $`T/T^a\cong\mathbb Z`$. The image of $`\langle s\rangle`$ has finite index in $`T/T_a`$, so $`Q_a/S_a`$ is finitely generated over $`\mathbb Z_n[s^{\pm1}]`$. Replace each $`t_b`$ by a power that lies in $`s^{m_b}T_a`$. Then $`m_b\ne0`$, and $`Q_a/S_a`$ is killed by $`\prod_b(s^{m_b}-1)`$. Up to a unit this is a monic polynomial in $`s`$ with invertible constant term, and its quotient ring $`\mathbb Z_n[s^{\pm1}]/\prod_b(s^{m_b}-1)`$ is finite. So $`Q_a/S_a`$ is finite.

$`C=Q/\pi(S)`$ is a quotient of $`\bigoplus_aQ_a/S_a`$. The map $`\mathcal W_1\to\bigoplus_aQ_a/S_a`$ induced by $`\pi`$ is injective: if $`\pi_a(x)=\pi_a(p_a)`$ with $`p_a\in S_a`$ for all $`a`$, then $`x=\sum_ap_a`$ by (b) and the injectivity of $`\pi`$. Its cokernel is $`C`$. This gives finiteness and the order formula. ∎

## 2. Proof of Theorem 1

Since $`C`$ and $`\mathcal W_1`$ are finite and $`A`$ is finite, $`(g,N)`$ as in the theorem exist. By the choice of $`N`$, $`uQ\subset\pi(S)`$ and $`uS\subset S^1`$.

**Step 1.** Let $`b(p,q)=\sum_k\langle g^{kN}p,q\rangle_a`$ for $`p\in S_a`$, $`q\in Q_a`$. Replacing $`p`$ by $`g^Np`$ or $`q`$ by $`g^Nq`$ only shifts the sum. So $`b`$ induces $`B_a:S_a/uS_a\to\mathrm{Hom}(Q_a/uQ_a,\mathbb Z_n)`$.

$`B_a`$ is injective. Let $`b(p,Q_a)=0`$. Then $`b_N(p,S)=0`$, and (D) gives $`p=us`$ with $`s\in S`$. For $`t\in T_a`$, $`u(t-1)s=(t-1)p=0`$, so $`(t-1)s=0`$ by Lemma 1(c). Hence $`s\in S_a`$ and $`p\in uS_a`$.

$`B_a`$ is bijective. $`Q_a/uQ_a`$ is finite, because it is finitely generated over the group ring of the finite group $`T/\langle T_a,g^N\rangle`$. As $`u`$ is injective on $`Q_a`$, $`[uQ_a:uS_a]=[Q_a:S_a]`$. Therefore

```math
[Q_a:uQ_a]\,[uQ_a:uS_a]=[Q_a:uS_a]=[Q_a:S_a]\,[S_a:uS_a]
```

gives $`|Q_a/uQ_a|=|S_a/uS_a|`$. An injective map between finite sets of equal size is bijective.

**Step 2.** $`\hat C`$ is the group of $`\psi\in\hat Q`$ with $`\psi\circ\pi=0`$. Such $`\psi`$ vanishes on $`uQ\subset\pi(S)`$, so $`\psi=(\psi_a)`$ with $`\psi_a\in\mathrm{Hom}(Q_a/uQ_a,\mathbb Z_n)`$. By Step 1, $`\psi_a=b(p_a,\cdot)`$ for a unique $`p_a\in S_a/uS_a`$. With $`p=\sum_ap_a`$ the condition $`\psi\circ\pi=0`$ reads $`b_N(p,S)=0`$. By (D) this means $`p\in uS`$. So

```math
\hat C\ \cong\ \{p\in S^1/uS^1:\ p\in uS\}\ =\ uS/uS^1\ \cong\ S/S^1=\mathcal W_1,
```

where $`uS\subset S^1`$ was used, and the last map is division by the injective $`u`$. Followed backwards, the isomorphism sends $`x`$ to $`\psi=\chi_x`$. A finite abelian group is isomorphic to its dual. ∎

**Remarks.** (i) $`N`$ may be replaced by a multiple $`mN`$ without changing $`\chi`$, since $`(g^{mN}-1)x=\sum_{j\lt m}g^{jN}ux`$. (ii) $`\chi_{tx}(tq)=\chi_x(q)`$, so $`C`$ is the dual of $`\mathcal W_1`$ also as a $`T`$-module. (iii) With Lemma 1(d), $`\prod_a|Q_a/S_a|=|\mathcal W_1|^2`$. So the left side must be a perfect square in every realizable theory. (iv) For the $`\mathbb Z_n`$ X-cube model, $`Q_a/S_a\cong\mathbb Z_n^2`$ for three orientations, and $`|\mathcal W_1|=n^3`$.

## 3. The excitation-detector principle and Theorem 2

Let $`\hat R=\mathrm{Hom}(R,\mathbb Z_n)`$, written as formal series $`\sum_{t\in T}c_tt`$ with arbitrary $`c_t\in\mathbb Z_n`$ (the series is the map $`t\mapsto c_{t^{-1}}`$).

**Presentations.** Consider an exact sequence of finitely generated $`R`$-modules

```math
0\to L\xrightarrow{}P\xrightarrow{\partial}E\to S\to0\tag{1}
```

of one of two kinds.

- (F) $`P`$ and $`E`$ are free.
- (C) (Pauli codes, Section 4) $`P=P_0[T]`$ for a finite group $`P_0`$ killed by $`n`$, and $`E=\overline{\mathrm{Hom}_R(L,R)}`$, where the bar means that $`t`$ acts as $`t^{-1}`$.

Every $`S`$ has a presentation (F). In a physical reading $`E`$ are excitation patterns, $`P`$ are local operators and $`L`$ are local operators that create nothing.

The module of detectors is $`\mathcal D=\ker(L\otimes_R\hat R\to P\otimes_R\hat R)`$: infinite locally finite products of elements of $`L`$ that cancel everywhere, hence operators supported at infinity. In case (F), $`\mathcal D=\mathrm{Tor}_2^R(S,\hat R)`$, which depends on $`S`$ only. This is the detection module of arXiv 2610.40596, Sec. 8.1.

For $`f\in\mathrm{Hom}_R(L,R)`$ and $`\delta=\sum l\otimes\sum_tc_tt`$ put $`f[\delta]=\sum\sum_tc_t\,[f(tl)]_0`$, a finite sum. If $`f`$ extends to $`P`$, then $`f[\delta]=0`$ for $`\delta\in\mathcal D`$.

**Detector of a planon.** Let $`p\in S_a`$, let $`(t_1,t_2)`$ be an oriented basis of a finite-index subgroup $`T'_a\subset T^a`$ that fixes $`p`$, and let $`e\in E`$ represent $`p`$. There are $`v_1,v_2\in P`$ with $`(t_i-1)e=\partial v_i`$. Here $`v_i`$ is the operator that moves the planon by $`t_i`$. The element

```math
\ell=(t_2-1)v_1-(t_1-1)v_2\tag{2}
```

satisfies $`\partial\ell=0`$, so $`\ell\in L`$. It moves the planon around one cell. Put $`\delta_p=\ell\otimes\sum_{t\in T'_a}t`$. Its image in $`P\otimes\hat R`$ is $`0`$, because $`(t_i-1)\sum_{t\in T_a'}t=0`$. So $`\delta_p\in\mathcal D`$. Cut off at a large finite region, it is the operator that moves $`p`$ around the boundary of that region.

**Lemma 2.** $`\delta_p`$ depends only on $`p`$ and the orientation of $`T^a`$. It is additive in $`p`$, and $`\delta_{tp}=t\delta_p`$.

*Proof.* Changing $`e`$ to $`e+\partial w`$ changes $`v_i`$ by $`(t_i-1)w`$, and $`\ell`$ does not change. Changing $`v_i`$ by $`l_i\in L`$ changes $`\ell`$ by $`(t_2-1)l_1-(t_1-1)l_2`$, which vanishes after tensoring with $`\sum t`$. Now change the basis. For $`(t_1t_2,t_2)`$ one may take $`v_1'=t_2v_1+v_2`$, $`v_2'=v_2`$, and then $`\ell'=(t_2-1)(t_2v_1+v_2)-(t_1t_2-1)v_2=t_2\ell`$. For $`(t_2,t_1^{-1})`$ one may take $`v_1'=v_2`$, $`v_2'=-t_1^{-1}v_1`$, and then $`\ell'=(t_1^{-1}-1)v_2+(t_2-1)t_1^{-1}v_1=t_1^{-1}\ell`$. For $`(t_1^m,t_2)`$ with $`m\ge1`$ one may take $`v_1'=(1+t_1+\dots+t_1^{m-1})v_1`$, and then $`\ell'=(1+\dots+t_1^{m-1})\ell`$. In each case $`\ell'\otimes\sum_{t\in T''}t=\ell\otimes\sum_{t\in T'_a}t`$, with $`T''`$ the subgroup spanned by the new basis. The first two moves generate $`SL_2(\mathbb Z)`$. By the Smith form, a matrix with positive determinant is $`UDV`$ with $`U,V\in SL_2(\mathbb Z)`$ and $`D`$ diagonal with positive entries. So an oriented basis of a finite-index subgroup is reached from $`(t_1,t_2)`$ by such moves, where the multiplication of the second basis vector is conjugate to the third move by the rotation. Any two finite-index subgroups contain a common one. Additivity and equivariance are clear with a common subgroup $`T'_a`$. ∎

**The principle.** Mutual statistics is a bilinear pairing $`\theta:\mathcal D\times S\to\mathbb Z_n`$ of detectors with excitations, invariant under $`T`$ and local, which means that

```math
\theta(\delta,x)=\varphi_x[\delta]\quad\text{for some }\varphi_x\in\mathrm{Hom}_R(L,R).\tag{3}
```

The eigenvalue of a detector on a bounded excitation is thus read off from a finite part of the detector. The planon braiding is the eigenvalue of the planon loop at infinity:

```math
\langle p,x\rangle_a=\theta(\delta_p,x).\tag{4}
```

> **(EDP)** If $`\delta\in\mathcal D`$ and $`\theta(\delta,x)=0`$ for all $`x\in S`$, then $`\delta=0`$.

This is the half "every nontrivial detector detects something" of the excitation-detector principle. For braided fusion complexes with point-like excitations, the pairing of arXiv 2610.40596, Sec. 8.2 has the form (3), and Theorem 8.17 there says that the principle is equivalent to nondegeneracy when the infinite-space ground state is unique.

**Lemma 3.** $`\mathrm{Ext}^i_R(X,R)=0`$ for $`i\ge4`$ and every finitely generated $`R`$-module $`X`$. If $`X`$ has no nonzero finite submodule, also $`\mathrm{Ext}^3_R(X,R)=0`$.

*Proof.* Let $`B=\mathbb Z[T]`$, so $`R=B/nB`$ and $`n`$ is a nonzerodivisor on $`B`$. We may assume $`n\ge2`$.

*Change of rings.* For $`R`$-modules $`X`$ there are natural isomorphisms $`\mathrm{Ext}^i_R(X,R)\cong\mathrm{Ext}^{i+1}_B(X,B)`$, $`i\ge0`$ (a theorem of Rees). To see this, note that $`\mathrm{Hom}_B(X,B)=0`$, since $`nX=0`$ and $`B`$ has no $`n`$-torsion. So the functors $`X\mapsto\mathrm{Ext}^{i+1}_B(X,B)`$ form a cohomological $`\delta`$-functor on $`R`$-modules that starts at $`i=0`$. Since $`n`$ acts as zero on $`\mathrm{Ext}^1_B(X,B)`$, the sequence $`0\to B\xrightarrow{n}B\to R\to0`$ gives $`\mathrm{Hom}_R(X,R)\cong\mathrm{Ext}^1_B(X,B)`$. For free $`X`$ and $`i\ge1`$ we have $`\mathrm{Ext}^{i+1}_B(X,B)=0`$, because $`R`$ has a free resolution of length 1 over $`B`$. So this $`\delta`$-functor vanishes on free modules in positive degrees, as $`\mathrm{Ext}^i_R(\cdot,R)`$ does. Hence both are universal, and they agree in degree 0.

*Regularity.* Let $`\mathfrak m`$ be a maximal ideal of $`B`$. The field $`B/\mathfrak m`$ is finite, because $`B`$ is a finitely generated ring. So $`\mathfrak m`$ contains a prime $`p`$. A maximal ideal of $`\mathbb F_p[x,y,z]`$ is generated by three polynomials $`f_1(x)`$, $`f_2(x,y)`$, $`f_3(x,y,z)`$, where $`f_j`$ is monic in its last variable. Together with $`p`$ they form a regular sequence that generates $`\mathfrak mB_{\mathfrak m}`$. So $`B_{\mathfrak m}`$ is a regular local ring of dimension 4, and its global dimension is 4 (Stacks project, Tag 00OC).

Since $`X`$ is finitely generated and $`B`$ is Noetherian, $`\mathrm{Ext}`$ commutes with localisation. So $`\mathrm{Ext}^{j}_B(X,B)=0`$ for $`j\ge5`$, and the first claim follows. For $`i=3`$ it suffices to show $`\mathrm{Ext}^4_{B_{\mathfrak m}}(X_{\mathfrak m},B_{\mathfrak m})=0`$ for every maximal ideal $`\mathfrak m`$. Assume $`X_{\mathfrak m}\neq0`$. If $`X_{\mathfrak m}`$ had depth 0, then $`\mathfrak m`$ would be an associated prime of $`X`$, and $`X`$ would contain a copy of $`B/\mathfrak m`$. This is a finite field, so that is excluded. So the depth is at least 1, and by the Auslander-Buchsbaum formula (Stacks project, Tag 090V) the projective dimension of $`X_{\mathfrak m}`$ is at most $`4-1=3`$. ∎

**Lemma 4.** In (1), if $`S`$ satisfies (P0), then $`\mathrm{Ext}^i_R(L,R)=0`$ for $`i\ge1`$.

*Proof.* $`\mathrm{Ext}^i_R(P,R)=0`$ for $`i\ge1`$. This is clear for free $`P`$. For $`P=P_0\otimes_{\mathbb Z_n}R`$ it equals $`\mathrm{Ext}^i_{\mathbb Z_n}(P_0,\mathbb Z_n)\otimes R=0`$ by flat base change and because $`\mathbb Z_n`$ is self-injective. Let $`M=\partial P\cong P/L`$. Then $`\mathrm{Ext}^i(L,R)\cong\mathrm{Ext}^{i+1}(M,R)`$ for $`i\ge1`$. From $`0\to M\to E\to S\to0`$ we get the exact sequence $`\mathrm{Ext}^{i+1}(E,R)\to\mathrm{Ext}^{i+1}(M,R)\to\mathrm{Ext}^{i+2}(S,R)`$. The last term is $`0`$ for $`i\ge1`$ by Lemma 3.

It remains to see $`\mathrm{Ext}^{j}(E,R)=0`$ for $`j\ge2`$. In case (F) this is clear. In case (C) take $`G_1\to G_0\to L\to0`$ with $`G_i`$ free of finite rank. Dualising gives $`0\to\mathrm{Hom}(L,R)\to G_0^*\to G_1^*\to Z\to0`$ for some $`Z`$. So $`\mathrm{Ext}^j(\mathrm{Hom}(L,R),R)\cong\mathrm{Ext}^{j+2}(Z,R)`$ for $`j\ge1`$, and this is $`0`$ for $`j\ge2`$ by Lemma 3. The bar is an automorphism of $`R`$ and does not affect vanishing. ∎

**Lemma 5.** Let $`T'\subset T`$ have finite index and basis $`(g',h_1,h_2)`$, and let $`I=(g'-1,h_1-1,h_2-1)\subset R`$. Under (P0) the map

```math
L/IL\to L\otimes_R\hat R,\qquad l\mapsto l\otimes\textstyle\sum_{\tau\in T'}\tau
```

is injective.

*Proof.* For a finitely generated $`L`$ and any $`R`$-module $`M`$ the natural map $`L\otimes_R\mathrm{Hom}(M,\mathbb Z_n)\to\mathrm{Hom}(\mathrm{Hom}_R(L,M),\mathbb Z_n)`$, $`l\otimes\varphi\mapsto(f\mapsto\varphi(f(l)))`$, is an isomorphism. It is one for $`L=R`$, hence for free $`L`$ of finite rank, and both sides are right exact in $`L`$. Apply it to the projection $`R\to R/I=\mathbb Z_n[T/T']`$. The module $`\mathrm{Hom}(R/I,\mathbb Z_n)`$ consists of the functions on the finite group $`T/T'`$. It is free over $`R/I`$ with generator the delta function at the identity, and the image of this generator in $`\hat R`$ is $`\sum_{\tau\in T'}\tau`$. So the map of the lemma is the $`\mathbb Z_n`$-dual of $`\mathrm{Hom}_R(L,R)\to\mathrm{Hom}_R(L,R/I)`$. It is injective if this last map is onto.

Let $`R_1=R/(g'-1)`$ and $`R_2=R_1/(h_1-1)`$, so $`R/I=R_2/(h_2-1)`$. The three elements form a regular sequence, because $`h_1`$ has infinite order in $`T/\langle g'\rangle`$ and $`h_2`$ has infinite order in $`T/\langle g',h_1\rangle`$. The sequences $`0\to R\to R\to R_1\to0`$, $`0\to R_1\to R_1\to R_2\to0`$ and $`0\to R_2\to R_2\to R/I\to0`$ together with Lemma 4 give $`\mathrm{Ext}^i_R(L,R_1)=0`$ and then $`\mathrm{Ext}^i_R(L,R_2)=0`$ for all $`i\ge1`$. Therefore each of $`\mathrm{Hom}(L,R)\to\mathrm{Hom}(L,R_1)\to\mathrm{Hom}(L,R_2)\to\mathrm{Hom}(L,R/I)`$ is onto. ∎

**Lemma 6.** Let (P0) to (P3) hold, $`g\notin\bigcup_aT^a`$, $`N\geq1`$, $`u=g^N-1`$, and $`p=\sum_ap_a\in S^1`$. Let $`\Delta_p=\sum_a\sum_kg^{kN}\delta_{p_a}`$. Then $`\Delta_p=0`$ if and only if $`p\in uS`$.

*Proof.* Choose common translations first. Let $`T_a\subset T^a`$ be a finite-index subgroup that fixes $`S_a`$. Since $`T_a\cap\langle g\rangle=1`$, $`T_a`$ maps injectively onto a finite-index subgroup of $`\bar T=T/\langle g^N\rangle`$, which has rank 2. Let $`\bar H`$ be a free subgroup of rank 2 and finite index in $`\bar T`$ that lies in all these images, with basis $`(\bar h_1,\bar h_2)`$. There are unique $`t_{a,i}\in T_a`$ over $`\bar h_i`$. Fix $`h_i\in T`$ over $`\bar h_i`$, and let $`T'=\langle g^N,h_1,h_2\rangle`$. It has finite index in $`T`$, and $`T'=\langle g^N,t_{a,1},t_{a,2}\rangle`$ for every $`a`$. The bases $`(t_{a,1},t_{a,2})`$ all have the same orientation relative to $`g`$, because they agree modulo $`g^N`$. After exchanging $`\bar h_1,\bar h_2`$ if needed, this is the orientation fixed in Section 0.

Let $`e_a\in E`$ represent $`p_a`$, $`(t_{a,i}-1)e_a=\partial v_{a,i}`$, and let $`\ell_a`$ be given by (2). Put $`e=\sum_ae_a`$, $`v_i=\sum_av_{a,i}`$ and $`\ell=\sum_a\ell_a\in L`$. Since $`T'`$ is the disjoint union of the cosets $`g^{kN}\langle t_{a,1},t_{a,2}\rangle`$,

```math
\Delta_p=\ell\otimes\sum_{\tau\in T'}\tau .\tag{5}
```

By Lemma 5 with $`g'=g^N`$, $`\Delta_p=0`$ if and only if $`\ell\in IL`$. We show that $`\ell\in IL`$ if and only if $`p\in uS`$.

Write a bar for reduction modulo $`u`$. In $`E/uE`$ and $`P/uP`$ we have $`t_{a,i}=h_i`$, so

```math
(h_i-1)\bar e=\partial\bar v_i,\qquad \bar\ell=(h_2-1)\bar v_1-(h_1-1)\bar v_2 .\tag{6}
```

Four facts are used.

1. $`u`$ is injective on $`E`$, and $`h_1-1`$ is injective on $`E/uE`$. For free $`E`$ this is clear. For $`E=\overline{\mathrm{Hom}_R(L,R)}`$, $`u`$ and $`\bar u`$ differ by a unit and a sign, $`E/uE`$ embeds in $`\mathrm{Hom}_R(L,R/u)`$, and $`h_1-1`$ is injective on $`R/u`$.
2. $`P/uP=P_0[\bar T]`$ (with $`P_0`$ free over $`\mathbb Z_n`$ in case (F)) is a direct sum of copies of $`P_0[\bar H]`$. So if $`(h_2-1)x=(h_1-1)y`$ in $`P/uP`$, then $`x=(h_1-1)w`$ and $`y=(h_2-1)w`$ for some $`w`$. Indeed $`h_2-1`$ is injective on $`P_0[\bar H]/(h_1-1)`$, which gives $`w`$ with $`x=(h_1-1)w`$, and $`h_1-1`$ is injective on $`P_0[\bar H]`$, which gives $`y=(h_2-1)w`$.
3. $`L\cap uP=uL`$, because $`P/L\cong\partial P\subset E`$ and $`u`$ is injective on $`E`$.
4. The kernel of $`P/uP\to E/uE`$ is the image of $`L`$. Let $`v\in P`$ with $`\partial v=ue'`$. The class of $`e'`$ in $`S`$ is killed by $`u`$, so it is $`0`$ by Lemma 1(c). So $`e'=\partial v'`$, and $`v-uv'\in L`$.

*If $`\ell\in IL`$.* Write $`\ell=ul_0+(h_2-1)l_1-(h_1-1)l_2`$ with $`l_j\in L`$. By (6), $`(h_2-1)(\bar v_1-\bar l_1)=(h_1-1)(\bar v_2-\bar l_2)`$. By fact 2 there is $`w\in P`$ with $`\bar v_i-\bar l_i=(h_i-1)\bar w`$. Apply $`\partial`$: $`(h_1-1)\bar e=(h_1-1)\partial\bar w`$. By fact 1, $`\bar e=\partial\bar w`$. So $`e-\partial w\in uE`$, and $`p\in uS`$.

*If $`p\in uS`$.* Then $`e=\partial w+ue'`$ for some $`w\in P`$, $`e'\in E`$, so $`\bar e=\partial\bar w`$. By (6), $`\bar v_i-(h_i-1)\bar w`$ lies in the kernel of $`P/uP\to E/uE`$. By fact 4 it equals $`\bar l_i`$ with $`l_i\in L`$. Then $`\bar\ell=(h_2-1)\bar l_1-(h_1-1)\bar l_2`$ in $`P/uP`$. So $`\ell-(h_2-1)l_1+(h_1-1)l_2\in L\cap uP=uL`$ by fact 3, and $`\ell\in IL`$. ∎

**Proof of Theorem 2.** Let (3), (4) and (EDP) hold. By (3) and (4), $`b_N(p,x)=\sum_a\sum_k\theta(g^{kN}\delta_{p_a},x)=\varphi_x[\Delta_p]=\theta(\Delta_p,x)`$, where only finitely many terms are nonzero. If $`b_N(p,S)=0`$, then $`\Delta_p=0`$ by (EDP), and $`p\in uS`$ by Lemma 6. If $`p\in uS`$, then $`\Delta_p=0`$ by Lemma 6, and $`b_N(p,S)=0`$. This is (D). ∎

## 4. Pauli stabilizer codes: proof of Theorem 3

**Relation to the setting of the question.** arXiv 2412.14320, Sec. V, works with exact codes. There the module $`G`$ of stabilizer generators is free, the excitation patterns are $`E=G`$ (identified with its dual), $`S`$ is the cokernel of the excitation map, and the code is exact: a local Pauli operator that creates nothing is a product of stabilizers. This is the case of (C) in which $`L\cong G`$ is free. So Theorem 3 covers that setting and is more general. Exactness is the condition $`L=L^\perp`$ below, which is the uniqueness of the infinite-space ground state. It is not an extra restriction on the class of fracton orders. arXiv 2506.21773, Sec. 3, assumes a unique ground state in infinite space and states that this holds for topological and fracton orders. The well-known degeneracy comes from periodic or other nontrivial boundary conditions.

**Comparison with a parallel result.** Public issue #17750 (Qingyun Qian, 2027-01-01, partial result) appeared after the proof here was finished and before it was posted. It proves the same isomorphism for sector modules $`S`$ over $`R=\mathbb Z_n[\mathbb Z^3]`$ with $`\mathrm{Ext}^2_R(S,R)\cong\overline S`$ and $`\mathrm{Ext}^3_R(S,R)=0`$. This includes exact Pauli codes with one qudit dimension whose stabilizer generators have no local relations. So for these codes, among them the setting of arXiv 2412.14320, Sec. V, that issue was public first. Its method is different (Ext duality instead of periodic planon stacks). Not contained in it are Pauli codes with relations between the generators or with mixed qudit dimensions, the derivation for general Hamiltonians from the excitation-detector principle, the explicit pairing by braiding, and the abstract counterexample. Its abstract theorem needs no braiding form, and in this respect it is not contained in the theorems here. Nothing from it is used.

**Setting.** $`P_0`$ is the finite abelian group of Pauli operators of one unit cell modulo phases, $`n`$ is its exponent, and $`\lambda_0:P_0\times P_0\to\mathbb Z_n`$ is the commutator form. It is alternating and perfect. Different sites may have different qudit dimensions. $`P=P_0[T]`$ is the module of local Pauli operators, and $`\lambda(v,w)\in\mathbb Z_n`$ is the sum of the commutators over all cells. $`L\subset P`$ is the module of stabilizers (finite products of Hamiltonian terms). The terms commute, so $`L\subset L^\perp`$, where $`L^\perp`$ is the set of $`v`$ with $`\lambda(L,v)=0`$. Uniqueness of the infinite-space ground state means $`L=L^\perp`$: if a local Pauli operator $`v`$ commutes with $`L`$ and is not in $`L`$, then the stabilizer conditions leave the expectation value of $`v`$ free, and the ground state is not unique.

**Excitations.** A state with finitely many violated terms defines a homomorphism $`\chi:L\to\mathbb Z_n`$ that vanishes on all but finitely many translates of the generators of $`L`$. Such $`\chi`$ are exactly the maps $`\chi=[f(\cdot)]_0`$ with $`f\in\mathrm{Hom}_R(L,R)`$, where $`f(l)=\sum_t\chi(t^{-1}l)\,t`$. Translation of the excitation by $`t`$ replaces $`f`$ by $`t^{-1}f`$. So the module of excitations is $`E=\overline{\mathrm{Hom}_R(L,R)}`$. A local operator $`v\in P`$ creates $`\partial v=\lambda(\cdot,v)`$. Sectors are excitations modulo local operators, $`S=E/\partial P`$. The kernel of $`\partial`$ is $`L^\perp=L`$. This is the exact sequence (1), case (C). $`S`$ is finitely generated and killed by $`n`$.

**Braiding.** For a planon $`p`$ and an excitation $`f`$ representing $`x`$, the phase of moving $`p`$ around a large region that contains the support of $`f`$ is the value of $`f`$ on the product of the cell loops $`t\ell`$ in this region, by (2). So $`\langle p,x\rangle_a=\sum_{t\in T'_a}[f(t\ell)]_0=f[\delta_p]`$. This is (4) with $`\theta(\delta,x)=f[\delta]`$ and $`\varphi_x=f`$. It depends only on $`x`$: for $`f=\partial w`$, $`f[\delta]`$ is the commutator of $`w`$ with the image of $`\delta`$ in $`P\otimes\hat R`$, which is $`0`$. The form is bilinear and $`T`$-invariant. It is local, because for given $`l`$ and $`f`$ only finitely many $`t`$ have $`[f(tl)]_0\neq0`$. So (P2) holds. (P0) and (P3) are hypotheses of Theorem 3.

**(EDP) holds.** Let $`\delta\in\mathcal D`$ with $`f[\delta]=0`$ for all $`f\in\mathrm{Hom}_R(L,R)`$. The isomorphism $`L\otimes_R\hat R\cong\mathrm{Hom}(\mathrm{Hom}_R(L,R),\mathbb Z_n)`$ from the proof of Lemma 5 (with $`M=R`$) sends $`\delta`$ to the map $`f\mapsto f[\delta]`$. So $`\delta=0`$.

Lemmas 2 to 6 cover case (C). So the proof of Theorem 2 applies and gives (D), and Theorem 1 gives $`\hat C\cong\mathcal W_1`$. ∎

## 5. What the isomorphism says

An element $`\psi`$ of $`\hat C`$ is a linear constraint on plane charges that every excitation obeys. By Step 2 each such constraint is measured by a periodic array of planon loops, one family for each orientation. By (D) the planons of one period fuse to $`g^Nx-x`$ for a sector $`x`$, and so the array as a whole is empty. The sector $`x`$ is determined modulo planons. So constraints are labelled by sectors modulo planons. For the X-cube model, $`x`$ a fracton gives the constraint that the three lineon charges sum to zero. The differences of two lineon types give the constraints that the three fracton plane charges agree.

**Relation to classical gluing.** The abstract core is the gluing theory of lattices. If $`\Lambda`$ is a unimodular lattice and $`N\subset\Lambda`$ has finite index, then $`N^*/\Lambda`$ is the dual of $`\Lambda/N`$. Here $`S`$, $`S^1`$ and $`Q`$ play the roles of $`\Lambda`$, $`N`$ and $`N^*`$. For a lattice with a primitive sublattice and its orthogonal complement this is a result of Nikulin, stated as Lemma 2.3 in arXiv 2503.21511. What has to be proved here is that $`S`$ behaves as unimodular and $`Q_a`$ as the dual of $`S_a`$, over $`\mathbb Z_n[T]`$ and for restricted mobility. The glued family of the next section is the finite form of the classical statement.

## 6. Proposition 4 and the glued family

Let $`T^1,\dots,T^k`$ be distinct planes for which some $`g\in T`$ maps to a generator $`t`$ of $`T/T^a\cong\mathbb Z`$ for every $`a`$. Examples are the three coordinate planes with $`g=(1,1,1)`$, and these together with the plane normal to $`(1,1,-1)`$. Let $`G_a=\mathbb Z_n^2`$ with elements $`(f,h)`$ and the perfect form $`\omega((f,h),(f',h'))=fh'-hf'`$. Let $`W\subset G=\bigoplus_aG_a`$ be a subgroup with $`W\cap G_a=0`$ for all $`a`$. Put

```math
S=\Big\{(q_a)\in\bigoplus_aG_a[t^{\pm1}]:\ (q_a(1))_a\in W\Big\}.
```

An element with $`q_a(1)=0`$ is $`q_a=(t-1)q^0_a`$ with a unique $`q^0_a=(f^0,h^0)\in G_a[t^{\pm1}]`$. For $`x_a=(f',h')`$ define, with $`i`$ counting layers,

```math
\langle q_a,x\rangle_a=\sum_i\big(f^0_i\,h'_i-h^0_i\,f'_{i+1}\big).
```

*(P0) to (P3).* $`S`$ has finite index in $`\bigoplus_aG_a[t^{\pm1}]`$, so it is finitely generated. It has no nonzero finite submodule, since a nonzero Laurent polynomial has infinitely many translates. A finite-index subgroup of $`T^a`$ contains translations that are nontrivial in $`T/T^b`$ for $`b\neq a`$, so an element that it fixes has $`q_b=0`$. Hence $`S_a=\{q_a:q_a(1)\in W\cap G_a=0\}=(t-1)G_a[t^{\pm1}]`$. The forms are bilinear, invariant and local. Since $`q^0_a`$ is arbitrary, $`\langle S_a,x\rangle_a=0`$ forces $`x_a=0`$. So $`K_a=\{x:x_a=0\}`$, and $`\pi`$ is the inclusion. The forms are also symmetric on $`S_a`$, as the definition in arXiv 2412.14320 asks. To see this, let $`(f,0)=(t-1)(f^0,0)`$ and $`(0,h)=(t-1)(0,h^0)`$, so $`f_{i+1}=f^0_i-f^0_{i+1}`$ and $`h_i=h^0_{i-1}-h^0_i`$. Then

```math
\sum_if^0_ih_i=\sum_ih^0_i(f^0_{i+1}-f^0_i)=-\sum_ih^0_if_{i+1}.
```

*The groups.* $`Q_a=\{q_a:q_a(1)\in\mathrm{pr}_aW\}`$. Evaluation at $`t=1`$ gives $`C\cong(\bigoplus_a\mathrm{pr}_aW)/W`$ and $`\mathcal W_1\cong W`$. All translations act trivially on both, so $`N=1`$ is allowed in Theorem 1.

*Condition (D) for $`(g,1)`$.* Here $`u=t-1`$ on every $`Q_a`$. For $`p=(t-1)q^0\in S^1`$, summing over all translates by $`g`$ gives $`b_1(p,x)=\sum_a\omega(q^0_a(1),x_a(1))`$. The value $`x(1)`$ runs through $`W`$. So $`b_1(p,S)=0`$ if and only if $`q^0(1)\in W^\perp`$, the annihilator of $`W`$ in $`G`$. And $`p\in uS`$ if and only if $`q^0\in S`$, that is $`q^0(1)\in W`$. Hence (D) holds if and only if $`W=W^\perp`$.

*The X-cube model* has $`W=\{(c,h_1),(c,h_2),(c,h_3):h_1+h_2+h_3=0\}`$. This is its own annihilator. Then $`\mathrm{pr}_aW=G_a`$, and $`C\cong\mathcal W_1\cong\mathbb Z_n^3`$.

*Proof of Proposition 4.* Take the three coordinate planes and $`W=\{(c,0),(c,0),(c,0)\}\cong\mathbb Z_n`$. These are the charges of the X-cube model with all fractons, and with only those combinations of lineons that are sums of planons. Then $`W\cap G_a=0`$, $`\mathrm{pr}_aW\cong\mathbb Z_n`$, $`C\cong\mathbb Z_n^3/\mathbb Z_n\cong\mathbb Z_n^2`$ and $`\mathcal W_1\cong\mathbb Z_n`$. The element $`((1,0),0,0)`$ lies in $`W^\perp`$ and not in $`W`$, so (D) fails. Concretely, the periodic stack of fracton dipoles $`p=(t-1)(1,0)`$ in the first orientation alone is a nontrivial detector that detects nothing. By Theorem 2 such data violate the excitation-detector principle. ∎

## 7. What rests on what

Theorems 1, 2, 3 and Proposition 4 are proved above. The program `verify.py` tests their statements on examples and proves none of them. In particular Lemmas 5 and 6 and the implication from (EDP) to (D) are not tested by the program. They rest on the written proof. For Hamiltonians that are not Pauli codes the isomorphism is conditional on (EDP), or on the two-dimensional modularity stated in Section 0. External facts used are the global dimension of regular local rings (Stacks project, Tag 00OC) and the Auslander-Buchsbaum formula (Tag 090V).
